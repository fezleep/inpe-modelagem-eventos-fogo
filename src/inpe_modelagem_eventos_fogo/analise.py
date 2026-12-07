"""Comparação mensal em uma janela do Pantanal, ao norte da sede de Corumbá."""
from hashlib import file_digest
from pathlib import Path
from urllib.request import urlretrieve

import geopandas as gpd
import pandas as pd
from shapely import STRtree, box, union_all

BASE = "https://dataserver-coids.inpe.br/queimadas/queimadas/"
FONTES = {
    "focos/csv/mensal/Brasil/focos_mensal_br_202408.csv":
        "a240957e39a7dd6e0d996529b1babf063dfe396845625cc37561a659bda74b0a",
    "area_queimada/colecao2/shp/2024_08_01_aq1km_V6.zip":
        "66766be8a654b5a17dc89588422cb7f84e9bc4b14b1d2338c52398711d37f670",
}
LIMITES = (-57.65, -19.00, -57.25, -18.60)
UTM = 32721


def obter():
    pasta = Path("data")
    pasta.mkdir(exist_ok=True)
    arquivos = []
    for caminho, esperado in FONTES.items():
        alvo = pasta / Path(caminho).name
        origem = alvo if alvo.exists() else alvo.with_suffix(".part")
        if origem != alvo:
            urlretrieve(BASE + caminho, origem)
        with origem.open("rb") as entrada:
            if file_digest(entrada, "sha256").hexdigest() != esperado:
                raise ValueError(f"Versão ou integridade divergente em {origem}")
        if origem != alvo:
            origem.replace(alvo)
        arquivos.append(alvo)
    return arquivos


def projetar(camada):
    if camada.crs is None:
        raise ValueError("Camada sem CRS")
    return camada.to_crs(UTM)


def carregar(csv, zip_aq):
    janela = gpd.GeoSeries([box(*LIMITES)], crs=4326)
    oeste, sul, leste, norte = LIMITES
    partes = []
    total = 0
    for bloco in pd.read_csv(csv, chunksize=100000):
        total += len(bloco)
        if not (bloco.lat.between(-90, 90) & bloco.lon.between(-180, 180)).all():
            raise ValueError("Coordenadas ausentes ou fora do domínio")
        if not bloco.data_hora_gmt.str.startswith("2024-08", na=False).all():
            raise ValueError("Data incompatível com agosto de 2024")
        partes.append(bloco.loc[bloco.lat.between(sul, norte) & bloco.lon.between(oeste, leste)])
    dados = pd.concat(partes).sort_values(["data_hora_gmt", "id"]).reset_index(drop=True)
    dados["hora"] = pd.to_datetime(dados.data_hora_gmt, utc=True)
    assert len(dados) and dados.id.is_unique and dados.satelite.notna().all()
    pontos = projetar(gpd.GeoDataFrame(dados, geometry=gpd.points_from_xy(dados.lon, dados.lat), crs=4326))
    aq = gpd.read_file(zip_aq)
    datas = pd.to_datetime(aq.data, format="%Y%m%d")
    assert datas.dt.to_period("M").eq(pd.Period("2024-08")).all()
    print("CSV nacional:", total, "registros. Campos:", list(bloco.columns))
    print("AQ nacional:", len(aq), "feições. Campos:", list(aq.columns), "CRS:", aq.crs,
          "datas:", datas.min().date(), datas.max().date())
    mascara = janela.to_crs(aq.crs).iloc[0]
    local = aq.loc[aq.intersects(mascara)].copy()
    print("AQ no recorte antes do corte:", len(local), "inválidas:", (~local.is_valid).sum())
    local.geometry = local.geometry.make_valid().intersection(mascara)
    local = projetar(local)
    local = local.loc[local.area > 0].copy()
    assert len(local) and local.is_valid.all() and pontos.is_valid.all()
    return pontos, local, projetar(janela).iloc[0]


def agrupar(pontos, metros, horas):
    """Componentes conexas com limites inclusivos por par."""
    if pontos.crs.to_epsg() != UTM:
        raise ValueError("Agrupamento requer UTM 21S")
    pais = list(range(len(pontos)))

    def raiz(i):
        while i != pais[i]:
            pais[i] = pais[pais[i]]
            i = pais[i]
        return i

    indice = STRtree(pontos.geometry)
    tempos = pontos.hora.tolist()
    intervalo = pd.Timedelta(hours=horas)
    for i, ponto in enumerate(pontos.geometry):
        for j in indice.query(ponto, predicate="dwithin", distance=metros):
            if j < i and abs(tempos[i] - tempos[j]) <= intervalo:
                pais[raiz(i)] = raiz(j)
    componentes = pd.Index(raiz(i) for i in range(len(pontos)))
    return pd.factorize(componentes)[0] + 1


def poligonos(pontos, grupos, janela):
    linhas = []
    for evento, g in pontos.groupby(grupos):
        forma = g.geometry.union_all().convex_hull.buffer(500).intersection(janela)
        linhas.append(dict(evento=evento, focos=len(g), inicio=g.hora.min(), fim=g.hora.max(),
                           geometry=forma))
    eventos = gpd.GeoDataFrame(linhas, crs=pontos.crs)
    assert eventos.is_valid.all() and (eventos.area > 0).all()
    return eventos


def comparar(eventos, aq):
    if eventos.crs != aq.crs or eventos.crs.to_epsg() != UTM:
        raise ValueError("A comparação requer duas camadas em UTM 21S")
    modelo, referencia = eventos.geometry.union_all(), aq.geometry.union_all()
    comum = modelo.intersection(referencia)
    uniao = union_all([modelo, referencia]).area
    return dict(eventos=len(eventos), modelo_km2=modelo.area/1e6, aq_km2=referencia.area/1e6,
                intersecao_km2=comum.area/1e6, uniao_km2=uniao/1e6,
                iou=comum.area/uniao if uniao else float("nan")), [
                    modelo.difference(referencia), referencia.difference(modelo), comum]

# Modelagem e análise de eventos de fogo
Tema 2 da seleção IC/IT do INPE. O [notebook executado](tema2.ipynb) compara agrupamentos de focos com cicatrizes mensais do AQ1km em um setor do Pantanal de Corumbá/MS. Em agosto de 2024, 194 focos formaram 20 eventos estimados. A área comum foi de 18,60 km² e a IoU foi de 0,3212.

![Concordância e divergências em Corumbá](docs/resultados/mapa.png)

Consulte a [tabela de métricas](docs/resultados/metricas.csv), os [polígonos em GeoPackage](docs/resultados/eventos.gpkg), as [decisões](docs/DECISOES.md), as [evidências](docs/EVIDENCIAS.md) e o [roteiro de apresentação](docs/ROTEIRO.md).

## Reprodução
Na raiz do repositório, execute no PowerShell com Python 3.12. O primeiro processamento baixa cerca de 360 MB de dados oficiais para data/. As execuções seguintes reutilizam os arquivos e verificam seus hashes. Para transferência manual, salve os dois arquivos indicados nas evidências em data/ com os nomes originais.

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 tema2.ipynb
~~~

O pacote analítico fica em src/. O notebook grava os produtos pequenos em docs/resultados/. O ambiente e os originais nacionais ficam fora do Git.

---

Desenvolvido por Felipe Virginio

Análise e Desenvolvimento de Sistemas · Geoprocessamento · Dados

Documentação atualizada em 7 de dezembro de 2026

Esta atualização do README contou com assistência de IA (OpenAI Codex).

**Referência bibliográfica**

VIRGINIO, Felipe. **Modelagem e análise de eventos de fogo**. GitHub, 2026. Disponível em: <https://github.com/fezleep/inpe-modelagem-eventos-fogo>. Acesso em: 7 dez. 2026.

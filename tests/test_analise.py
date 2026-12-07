import sys
import unittest
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely import Point, box

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from inpe_modelagem_eventos_fogo.analise import UTM, agrupar, comparar, poligonos, projetar


class TestAnalise(unittest.TestCase):
    def setUp(self):
        self.p = gpd.GeoDataFrame(
            {"hora": pd.to_datetime(["2024-08-01", "2024-08-02", "2024-08-03",
                                      "2024-08-05", "2024-08-05"], utc=True)},
            geometry=[Point(x, 0) for x in (0, 1000, 2000, 2000, 4000)], crs=UTM)

    def test_limites_encadeamento_e_isolados(self):
        self.assertEqual(agrupar(self.p, 1000, 24).tolist(), [1, 1, 1, 2, 3])

    def test_poligonos_pequenos(self):
        eventos = poligonos(self.p.iloc[:3], [1, 1, 2], box(-5000, -5000, 5000, 5000))
        self.assertTrue(eventos.is_valid.all())
        self.assertTrue(eventos.geom_type.eq("Polygon").all())
        self.assertAlmostEqual(eventos.area.iloc[0] - eventos.area.iloc[1], 1e6)

    def test_reprojecao(self):
        origem = gpd.GeoSeries([Point(-57, -19)], crs=4326)
        utm = projetar(origem)
        self.assertAlmostEqual(utm.x.iloc[0], 500000, places=4)
        self.assertAlmostEqual(utm.to_crs(4326).y.iloc[0], -19, places=7)

    def test_iou_sem_dupla_contagem(self):
        a = box(0, 0, 1000, 1000)
        modelo = gpd.GeoDataFrame(geometry=[a, a], crs=UTM)
        aq = gpd.GeoDataFrame(geometry=[box(500, 0, 1500, 1000)], crs=UTM)
        m, _ = comparar(modelo, aq)
        self.assertEqual(m["intersecao_km2"], 0.5)
        self.assertEqual(m["uniao_km2"], 1.5)
        self.assertAlmostEqual(m["iou"], 1/3)
        with self.assertRaises(ValueError):
            comparar(modelo, aq.to_crs(4326))

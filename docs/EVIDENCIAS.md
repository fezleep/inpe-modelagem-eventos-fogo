# Evidências de execução

Consulta e download em 07/12/2026 pelo [catálogo oficial do Programa Queimadas](https://data.inpe.br/queimadas/dados-abertos/index.html).

| Arquivo utilizado | SHA-256 |
|---|---|
| [focos_mensal_br_202408.csv](https://dataserver-coids.inpe.br/queimadas/queimadas/focos/csv/mensal/Brasil/focos_mensal_br_202408.csv) | a240957e39a7dd6e0d996529b1babf063dfe396845625cc37561a659bda74b0a |
| [2024_08_01_aq1km_V6.zip](https://dataserver-coids.inpe.br/queimadas/queimadas/area_queimada/colecao2/shp/2024_08_01_aq1km_V6.zip) | 66766be8a654b5a17dc89588422cb7f84e9bc4b14b1d2338c52398711d37f670 |

O ZIP contém 2024_08_aq1km com extensões SHP, SHX, PRJ e DBF. Todas as 36.621 feições têm o atributo data igual a 20240801, referência mensal. O PRJ informa WGS 84. Sete feições interceptaram a janela, todas válidas antes do recorte. O CSV nacional contém 2.263.154 linhas. Os 194 focos locais têm identificadores distintos, datas de 2 a 29 de agosto em UTC e nove identificadores de satélite/produto. Cinco registros METOP têm FRP ausente. Entre os demais, a FRP varia de 0,5 a 149,4.

Em Python 3.12.10, os comandos de testes e nbconvert registrados no README terminaram com código zero. Quatro testes cobrem encadeamento, limites inclusivos e isolados, polígonos de um e dois focos, transformação de coordenadas e IoU. No caso de dois quadrados de 1 km² com metade de sobreposição, duplicar o primeiro manteve interseção de 0,5 km², união de 1,5 km² e IoU de 1/3. O teste também verifica a rejeição de CRS incompatíveis.

A execução produziu 20 polígonos na configuração principal e 29 na restrita. O mapa mostra 19,44 km² exclusivos do modelo e 19,86 km² exclusivos do AQ1km. A tabela conserva a precisão de cálculo. A execução local do kernel em Windows emitiu avisos do transporte TCP e do laço de eventos do ZeroMQ e concluiu todas as células.

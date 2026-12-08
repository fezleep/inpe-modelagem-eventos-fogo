# Modelagem Espacial de Eventos de Fogo

## Demonstração no Windows

Abra `iniciar.bat` ou `demo.html` na raiz. O seletor alterna os indicadores já processados dos cenários principal e restrito de agosto de 2024. O mapa mostra sempre o cenário principal. Use + e − para ampliar ou reduzir, arraste para explorar e selecione Ajustar para recuperar a vista inicial. A página inclui a legenda, as etapas do método e os downloads do CSV e do GeoPackage. Funciona offline e dispensa Python. Se os resultados forem regenerados, revise os valores publicados na página.

*Agrupamento de focos e avaliação de concordância com cicatrizes de área queimada*

O [notebook executado](tema2.ipynb) compara os polígonos estimados a partir de focos de calor com as cicatrizes mensais do produto AQ1km em um setor do Pantanal ao norte da sede de Corumbá/MS.

## Concordância espacial em agosto de 2024

No cenário com ligações entre focos a até 2 km e 24 horas, 194 focos formaram 20 eventos estimados. Os polígonos dos eventos e as cicatrizes tiveram 18,60 km² em comum. A razão entre a área de interseção e a área de união (IoU) foi de 0,3212. A comparação se restringe ao recorte estudado. A resolução e a referência mensal das cicatrizes limitam a identificação de incêndios individuais.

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

## Referência bibliográfica

VIRGINIO, Felipe. **Modelagem Espacial de Eventos de Fogo**: Agrupamento de focos e avaliação de concordância com cicatrizes de área queimada. Jacareí, SP: GitHub, 2026. Disponível em: <https://github.com/fezleep/inpe-modelagem-eventos-fogo>. Acesso em: 7 dez. 2026.

---

Felipe Virginio\
Análise e Desenvolvimento de Sistemas | Geoprocessamento\
Jacareí – SP · 2026

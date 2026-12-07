# Roteiro técnico · cerca de 3 minutos

**0:00–0:35 · Pergunta e dados.** Abra o mapa. A pergunta é quanto da superfície estimada a partir de detecções ativas coincide com cicatrizes mensais. Mostre o setor ao norte da sede de Corumbá. O recorte tem 194 focos de agosto de 2024 e sete feições do AQ1km. Mostre no notebook a inspeção da data do shapefile e as diferenças de cobertura de FRP entre sensores.

**0:35–1:25 · Do ponto ao evento.** Mostre a célula das duas configurações. Na principal, ligamos pares a até 2 km e 24 horas. Uma sequência de ligações forma um evento estimado. Descreva como um foco isolado recebe um disco e dois focos recebem uma cápsula. Grupos maiores usam envoltória convexa com a mesma margem de 500 m. As operações usam UTM 21S.

**1:25–2:10 · Leitura do mapa.** Mostre a legenda. Roxo indica área comum, azul indica somente AQ1km e laranja indica somente modelo. Os 20 polígonos abrangem 38,04 km² após dissolução. O AQ1km ocupa 38,45 km². Apesar das áreas totais próximas, só 18,60 km² são comuns. Dividir pela união de 57,90 km² produz IoU de 0,3212.

**2:10–2:55 · Exemplos e limites.** No evento 12, de 14 de agosto, o disco está inteiramente dentro da cicatriz mensal. Já no evento 1, de 2 de agosto, o disco fica inteiramente fora. A posição de um foco, a resolução do produto e a margem escolhida influenciam esses casos. Ao reduzir os limites pela metade surgem 29 eventos e a IoU passa a 0,3208. O número de agrupamentos responde mais que a concordância global neste recorte. Conclua distinguindo estimativas de extensão, perímetros medidos e confirmação de incêndios.

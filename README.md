# A3-Industrial-Capacity: canal público de IoT industrial com dados simulados

Canal público no ThingSpeak que mostra a relação entre capacidade disponível, consumo, estado de máquina e necessidade de manutenção de um ativo industrial fictício. Serve para demonstrar, em um ecossistema de IoT, como um ativo publica seu estado e como outro software lê esse estado para decidir.

Todos os dados são inventados. Nenhum cliente, nenhuma instalação, nenhuma medição real.

## Aviso de vínculo

Este projeto não é um projeto do ThingSpeak nem da MathWorks, e não representa parceria, endosso ou vínculo com essas empresas. Os nomes aparecem apenas para indicar a plataforma usada.

Publicado pela A3 Ecossistema como exemplo técnico público.

## O que o canal publica

Seis campos, em intervalo de 15 minutos:

| Campo | Nome | Unidade | O que significa |
| --- | --- | --- | --- |
| field1 | nivel_tanque_pct | % | nível do tanque fictício |
| field2 | consumo_energia_kwh | kWh | consumo no intervalo |
| field3 | estado_maquina | 0/1/2 | 0 parada, 1 operando, 2 manutenção |
| field4 | capacidade_disponivel_pct | % | quanto do ativo ainda pode receber demanda |
| field5 | necessidade_manutencao | 0 a 100 | urgência de intervenção |
| field6 | relacao_recurso_demanda | razão | capacidade disponível dividida pela demanda prevista |

A leitura econômica está em field6: abaixo de 1 significa que a capacidade disponível não cobre a demanda prevista, ou seja, falta recurso para atender o que já está previsto.

## Estrutura

- `scripts/gerar_serie.py`: gera 24 horas de dados simulados, de forma determinística.
- `data/importacao_thingspeak.csv`: série pronta para importação em massa no canal.
- `data/serie.json`: a mesma série em JSON.
- `docs/canal.md`: título, descrição, tags e configuração do canal.
- `docs/leitura.md`: como ler os dados publicamente, sem chave.

## Como reproduzir

```bash
python3 scripts/gerar_serie.py
```

Depois, no ThingSpeak: Channel, Import Data, enviar o CSV.

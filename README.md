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

## Canal publicado

- Página pública: https://thingspeak.mathworks.com/channels/3626501
- Leitura sem chave: https://api.thingspeak.com/channels/3626501/feeds.json?results=10
- 96 amostras importadas (24 horas, de 15 em 15 minutos), conferidas na API pública: `last_entry_id` 96, 96 entradas devolvidas, ids 1 a 96, de 2026-12-21 00:00:00Z a 23:45:00Z.

### Histórico da importação

Houve duas tentativas. A primeira, com `data/importacao_thingspeak_utc.csv` (7 colunas), falhou: 0 de 96 linhas, com e-mail de erro da plataforma. A segunda, com `data/importacao_thingspeak_template.csv` no formato do modelo oficial (13 colunas), importou as 96 linhas. O arquivo que funciona é o do modelo.

## Estrutura

- `scripts/gerar_serie.py`: gera 24 horas de dados simulados, de forma determinística.
- `data/importacao_thingspeak.csv`: série pronta para importação em massa no canal.
- `data/serie.json`: a mesma série em JSON.
- `docs/canal.md`: título, descrição, tags e configuração do canal.
- `docs/leitura.md`: como ler os dados publicamente, sem chave.

## O que foi verificado

- A página do canal abre sem login (HTTP 200, título correto, gráficos presentes).
- A API devolve os dados sem chave de leitura.
- A importação das 96 linhas foi confirmada pela própria API do ThingSpeak.
- O robots.txt do ThingSpeak bloqueia subpastas como /channels/*/charts, mas não a página do canal.
- NÃO verificado: indexação pelo Google. Busca no mesmo dia não retornou o canal.

## Uso e limites da conta

A conta foi criada na camada gratuita. No cadastro, o perfil informado foi "engenheiro/cientista na indústria"; na pergunta de intenção de uso do ThingSpeak, a resposta registrada foi "projetos pessoais, não comerciais", com a observação de que se trata de demonstração técnica pública com dados simulados, não de uso comercial nem produto em produção. O ThingSpeak informa que usuários comerciais têm apenas avaliação gratuita por tempo limitado; se a A3 for usar o serviço comercialmente, será preciso licença.

## Como reproduzir

```bash
python3 scripts/gerar_serie.py
```

Depois, no ThingSpeak: Channel, Import Data, enviar o CSV.

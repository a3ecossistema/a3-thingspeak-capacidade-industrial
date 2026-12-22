# Configuração do canal

## Identificação

- Título: A3-Industrial-Capacity
- Descrição: Ativo industrial fictício publicando capacidade disponível, consumo, estado de máquina e necessidade de manutenção. Dados simulados pela A3 Ecossistema para demonstrar a relação entre recurso disponível e demanda prevista. Não representa instalação real nem parceria com o ThingSpeak ou a MathWorks.
- Tags: iot-industrial, capacidade, manutencao, energia, dados-simulados, a3-ecossistema

## Campos

1. nivel_tanque_pct
2. consumo_energia_kwh
3. estado_maquina
4. capacidade_disponivel_pct
5. necessidade_manutencao
6. relacao_recurso_demanda

## Visibilidade

Canal público, para que a leitura funcione sem chave de leitura e para que a página do canal seja acessível a qualquer pessoa.

## Frequência

Série histórica de 24 horas em intervalos de 15 minutos, importada de uma vez. O canal não fica recebendo dados novos depois da importação; é um retrato de um dia.

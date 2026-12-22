# Como ler os dados

## Sem chave

Em canal público, a leitura funciona sem chave de leitura:

```bash
curl "https://api.thingspeak.com/channels/<ID>/feeds.json?results=10"
curl "https://api.thingspeak.com/channels/<ID>/fields/6.json?results=96"
```

A página do canal também mostra os gráficos: `https://thingspeak.com/channels/<ID>`.

## Com chave

Quem quiser escrever no canal precisa da chave de escrita, que é privada e não é publicada aqui.

## Interpretação

- `relacao_recurso_demanda` menor que 1: a capacidade disponível não cobre a demanda prevista. É o sinal de que falta recurso.
- `necessidade_manutencao` acima de 70 com `estado_maquina` igual a 2: o ativo está em manutenção.
- `capacidade_disponivel_pct` caindo ao longo do dia: o ativo está sendo ocupado, e a janela para nova demanda diminui.

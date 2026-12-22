#!/usr/bin/env python3
"""Gera 24 horas de dados simulados de um ativo industrial para o ThingSpeak.

Dados 100% fictícios. Nenhuma instalação real, nenhuma medição real.

Campos do canal:
  field1  nivel_tanque_pct          nível do tanque fictício, 0 a 100
  field2  consumo_energia_kwh       consumo no intervalo, kWh
  field3  estado_maquina            0 parada, 1 operando, 2 manutenção
  field4  capacidade_disponivel_pct capacidade livre para receber demanda
  field5  necessidade_manutencao    0 a 100, quanto maior mais urgente
  field6  relacao_recurso_demanda   capacidade disponível dividida pela demanda prevista

Saídas:
  data/importacao_thingspeak.csv  para importação em massa no canal
  data/serie.json                 mesma série em JSON

Uso: python3 scripts/gerar_serie.py
"""
from __future__ import annotations

import csv
import json
import math
import os
from datetime import datetime, timedelta, timezone

INICIO = datetime(2026, 12, 21, 0, 0, tzinfo=timezone.utc)
PASSOS = 96  # 24 horas em intervalos de 15 minutos


def pseudo(indice: int, sal: int) -> float:
    """Ruído determinístico entre 0 e 1, sem biblioteca aleatória."""
    x = math.sin((indice + 1) * 12.9898 + sal * 78.233) * 43758.5453
    return x - math.floor(x)


def serie() -> list[dict]:
    linhas = []
    nivel = 62.0
    for i in range(PASSOS):
        hora = INICIO + timedelta(minutes=15 * i)
        h = hora.hour + hora.minute / 60.0
        producao = 1.0 if 6 <= h < 18 else 0.25
        consumo_kwh = round(18.0 * producao + 4.0 * pseudo(i, 1), 2)
        # nível oscila em torno de 58%: reposição automática contra o consumo
        nivel = max(12.0, min(92.0, nivel + 0.10 * (58.0 - nivel) - 0.9 * producao + 1.1 * (pseudo(i, 2) - 0.5)))
        manutencao = max(0.0, min(100.0, 18.0 + (100.0 - nivel) * 0.55 + 12.0 * pseudo(i, 3)))
        estado = 1 if 6 <= h < 22 else (2 if manutencao > 70 else 0)
        capacidade = max(0.0, min(100.0, 100.0 - nivel + 12.0 * pseudo(i, 4)))
        demanda_prevista = 55.0 + 25.0 * math.sin((h - 6) / 24 * 2 * math.pi)
        relacao = round(capacidade / max(1.0, demanda_prevista), 3)
        linhas.append({
            "created_at": hora.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "field1": round(nivel, 2),
            "field2": consumo_kwh,
            "field3": estado,
            "field4": round(capacidade, 2),
            "field5": round(manutencao, 2),
            "field6": relacao,
        })
    return linhas


def main() -> None:
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dados = serie()
    csv_path = os.path.join(raiz, "data", "importacao_thingspeak.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["created_at", "field1", "field2", "field3",
                                          "field4", "field5", "field6"])
        w.writeheader()
        w.writerows(dados)
    with open(os.path.join(raiz, "data", "serie.json"), "w", encoding="utf-8") as f:
        json.dump({"canal": "A3-Industrial-Capacity", "unidade_tempo": "15 min",
                   "total_amostras": len(dados), "dados": dados}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("amostras:", len(dados))
    print("primeira:", dados[0])
    print("ultima:", dados[-1])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Divide os quadros em blocos para os jobs em paralelo. Uso: plano.py INICIO FIM JOBS"""
import json, math, sys

inicio, fim, jobs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
if fim < inicio:
    sys.exit("erro: o último quadro é menor que o primeiro")
total = fim - inicio + 1
jobs = max(1, min(jobs, 20, total))
bloco = math.ceil(total / jobs)
itens = []
a = inicio
i = 0
while a <= fim:
    b = min(a + bloco - 1, fim)
    itens.append({"i": i, "a": a, "b": b})
    a = b + 1
    i += 1
print("matriz=" + json.dumps({"include": itens}, separators=(",", ":")))
print(f"total={total}")

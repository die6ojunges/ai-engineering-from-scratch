"""Lição 00/13, exercício 2: mediana em Python puro."""

import statistics


def median(values):
    # TODO: escreva aqui (sem usar statistics.median)
    raise NotImplementedError


if __name__ == "__main__":
    casos = [[3, 1, 2], [4, 1, 3, 2], [7], [10, 2]]
    for caso in casos:
        original = list(caso)
        obtido = median(caso)
        esperado = statistics.median(original)
        assert obtido == esperado, f"{original}: obtido {obtido}, esperado {esperado}"
        assert caso == original, f"median() alterou a entrada: {original} -> {caso}"
        print("ok", original, "->", obtido)

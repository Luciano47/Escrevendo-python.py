#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
escrevendo_python.py - Escrevendo (e aprendendo) Python na prática.

Arquivo didático: cada bloco mostra um fundamento da linguagem com um
exemplo pequeno que roda e imprime o resultado. É só executar:

    python3 escrevendo_python.py

Assuntos: variáveis e tipos, textos (strings), listas, laços,
condicionais, dicionários, funções e um mini-projeto no final.
"""

print("=" * 55)
print("1) VARIÁVEIS E TIPOS")
print("=" * 55)
nome = "Luciano"
idade = 30
altura = 1.75
programador = True
print(f"nome = {nome!r} (str) | idade = {idade} (int) | "
      f"altura = {altura} (float) | programador = {programador} (bool)")

print()
print("=" * 55)
print("2) TEXTOS (STRINGS)")
print("=" * 55)
frase = "aprendendo python"
print("original:      ", frase)
print("maiúsculas:    ", frase.upper())
print("capitalizado:  ", frase.capitalize())
print("trocando:      ", frase.replace("python", "programação"))
print("quantas letras:", len(frase.replace(" ", "")))

print()
print("=" * 55)
print("3) LISTAS")
print("=" * 55)
linguagens = ["Python", "PHP", "HTML", "CSS"]
linguagens.append("JavaScript")
print("lista:        ", linguagens)
print("primeira:     ", linguagens[0])
print("última:       ", linguagens[-1])
print("ordenada:     ", sorted(linguagens))
print("total de itens:", len(linguagens))

print()
print("=" * 55)
print("4) LAÇOS (for e while)")
print("=" * 55)
print("for - contagem:", end=" ")
for i in range(1, 6):
    print(i, end=" ")
print()
contador = 3
print("while - contagem regressiva:", end=" ")
while contador > 0:
    print(contador, end=" ")
    contador -= 1
print("vai!")

print()
print("=" * 55)
print("5) CONDICIONAIS (if / elif / else)")
print("=" * 55)
nota = 8.5
if nota >= 7:
    print(f"nota {nota}: aprovado")
elif nota >= 5:
    print(f"nota {nota}: recuperação")
else:
    print(f"nota {nota}: reprovado")

print()
print("=" * 55)
print("6) DICIONÁRIOS")
print("=" * 55)
pessoa = {"nome": "Luciano", "cidade": "Rio de Janeiro", "linguagem": "Python"}
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

print()
print("=" * 55)
print("7) FUNÇÕES")
print("=" * 55)


def saudacao(quem):
    return f"Olá, {quem}! Bons estudos."


def dobro(x):
    return x * 2


print(saudacao("Luciano"))
print("dobro de 21 =", dobro(21))

print()
print("=" * 55)
print("8) MINI-PROJETO: RESUMO DE UMA TURMA")
print("=" * 55)
notas = [7.5, 9.0, 5.5, 8.0, 6.5]
media = sum(notas) / len(notas)
print("notas:  ", notas)
print(f"média da turma: {media:.1f}")
print("maior nota:", max(notas), "| menor nota:", min(notas))
print("aprovados (>= 7):", sum(1 for n in notas if n >= 7), "de", len(notas))

print()
print("Fim! Agora é sua vez: mude os valores e rode de novo. :)")

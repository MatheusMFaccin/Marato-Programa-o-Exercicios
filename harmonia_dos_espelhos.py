palavra = input()

soma = 0

for letra in palavra:
    posicao = ord(letra) - ord("a") + 1
    soma += (posicao-27)*(-1)

print(soma)
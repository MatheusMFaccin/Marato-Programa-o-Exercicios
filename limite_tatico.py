def somaValores(lista, maior_valor,n):
    respostas = []
    teve_resposta = False
    metade = maior_valor//2
    if metade in lista:
        idx = lista.index(metade)
    else:
        for i in range(n):
            if lista[i] > metade:
                idx = i
                break
            
    diferenca = lista[-2]-(maior_valor+lista[0])
    menor_valor = maior_valor+lista[0]
    for i in range(len(lista)):
        for j in range(i+1, len(lista)):
            teste = lista[i]+lista[j]
            for k in range(n-1,-1,-1):
                if k != i and k != j:
                    maior_valor = lista[k]
                    break
            if maior_valor < teste:
                return teste 
    
    return menor_valor

    
n = int(input())
teste = []

lista = list(map(int, input().split(" ")))
lista.sort()
maior_valor = lista[-1]
if maior_valor > lista[-2]:
    print(maior_valor)
else:
    print(somaValores(lista, maior_valor, n))
        

    



class C:
    
    def acha_combinacao(lista, n, dict_A_B, list_inteiros_B):
        combinacoes = list_inteiros_B
        for i in range(n):
            for j in range(i+1, n):
                print(lista[i], lista[j])
                if lista[i]<lista[j]:
                    print("passou")
                    combinacoes.append(dict_A_B[lista[i]]+dict_A_B[lista[j]])
        return sorted(combinacoes, reverse=True)
    
    def mostra_combinacao(combinacoes, k):
        for i in range(k):
            if i < len(combinacoes)-1:
                print(combinacoes[i])  
            else:
                print(-1)
                  
        
        




n, k = map(int, input().split())

list_inteiros_A = list(map(int, input().split()))
list_inteiros_B = list(map(int, input().split()))

dict_A_B = {x:y for x,y in zip(list_inteiros_A, list_inteiros_B)}

C.mostra_combinacao(C.acha_combinacao(list_inteiros_A, n, dict_A_B, list_inteiros_B), k)


n = int(input())
k = int("".join(input().split()))

tempo_total = k -(n-1)

tempo_fala = tempo_total//n

print(int(tempo_fala))
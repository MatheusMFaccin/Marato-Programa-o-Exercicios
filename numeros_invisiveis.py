n = int(input())
res = ""
while n > 0:
    n, rem = divmod(n - 1, 9)
    res = str(rem + 1) + res
print(res)

s1 = input().split()
s2 = input().split()
ket_qua = sorted(set(s1) - set(s2))
print(*ket_qua)
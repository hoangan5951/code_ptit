import sys


def so_dep(num):
    s = str(num)
    if s != s[::-1]:
        return False
    if '6' not in s:
        return False
    tong = sum(int(x) for x in s)
    
    return tong % 10 == 8
    
input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])
ket_qua = []

for i in range(min(a,b),max(a,b)):
    if so_dep(i):
        ket_qua.append(i)
print(*ket_qua)
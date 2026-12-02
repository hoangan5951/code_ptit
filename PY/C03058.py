import math
import sys

ket_qua = [1] * 101
for i in range(2, 101):
    ket_qua[i] = ket_qua[i - 1] * i // math.gcd(ket_qua[i - 1], i)

input_data = sys.stdin.read().split()

for x in input_data[1:int(input_data[0]) + 1]:
    print(ket_qua[int(x)])
    
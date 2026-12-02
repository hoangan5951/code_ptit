import sys

input_data = sys.stdin.read().splitlines()
T = int(input_data[0])
idx = 1

for _ in range(T):
    s1 = input_data[idx].split()
    s2 = input_data[idx + 1].split()
    ket_qua = sorted(set(s1) - set(s2))
    print(*ket_qua)
    idx += 2
    
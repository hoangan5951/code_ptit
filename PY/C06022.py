import sys

input_data = sys.stdin.read().splitlines()
T = int(input_data[0])
idx = 1

for i in range(1, T + 1):
    s1 = input_data[idx].split()
    s2 = input_data[idx + 1].strip()
    ket_qua = [x for x in s1 if x.lower() != s2.lower()]
    print(f'Test {i}: {" ".join(ket_qua)}')
    idx += 2
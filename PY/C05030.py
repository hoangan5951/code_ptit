import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for _ in range(T):
    n, m = int(input_data[idx]), int(input_data[idx + 1])
    idx += 2
    bang = input_data[idx:idx+n]
    idx += n
    cot = list(zip(*bang))
    cot_1 = [x.count('1') for x in cot]
    cot_2 = [x.count('2') for x in cot]
    ket_qua = 0
    
    for row in bang:
        r1 = row.count('1')
        r2 = row.count('2')
        if r1 and r2:
            ket_qua += r2 * sum(c2 for ch, c2 in zip(row, cot_2) if ch == '1')
            ket_qua += r1 * sum(c1 for ch, c1 in zip(row, cot_1) if ch == '2')
    print(ket_qua)
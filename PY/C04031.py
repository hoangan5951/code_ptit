import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1
for t in range(T):
    n = int(input_data[idx])
    day = list(map(int, input_data[idx + 1 : idx + 1 + n]))
    idx += 1 + n
    
    day_tong = []
    day_chay = [day[0]]
    for x in day[1:]:
        if x > day_chay[-1]:
            day_chay.append(x)
        else:
            day_tong.append(day_chay)
            day_chay = [x]
    day_tong.append(day_chay)
    
    max_len = max(len(ket_qua) for ket_qua in day_tong)
    print(f'Test {t + 1}:')
    print(max_len)
    for ket_qua in day_tong:
        if len(ket_qua) == max_len:
            print(*ket_qua)
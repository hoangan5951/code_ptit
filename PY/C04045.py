import sys

input_data = [line.strip() for line in sys.stdin if line.strip()]

T = int(input_data[0])
for i in range(1, T + 1):
    day = input_data[i].split()
    n = len(day)
    chan = sum(1 for x in day if int(x) % 2 == 0)
    if (n % 2 == 0 and chan > n - chan) or (n % 2 == 1 and n - chan > chan):
        print('YES')
    else:
        print('NO')
import sys


def so_uu_the(s):
    if not s.isdigit() or s[0] == '0':
        return 'INVALID'
    so_chan = sum(1 for c in s if c in '02468')
    so_le = len(s) - so_chan
    if (len(s) % 2 == 0 and so_chan > so_le) or (len(s) % 2 == 1 and so_le > so_chan):
        return 'YES'
    return 'NO'

input_data = sys.stdin.read().split()
T = int(input_data[0])
for i in range(1, T + 1):
    s = input_data[i]
    ket_qua = so_uu_the(s)
    print(ket_qua)
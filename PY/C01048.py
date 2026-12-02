import sys

input_data = sys.stdin.read().split()

if input_data:
    N = int(input_data[0])
    chan = 0
    le = 0
    for so in str(N):
        if int(so) % 2 == 0:
            chan += 1
        else:
            le += 1
    print(le,chan)
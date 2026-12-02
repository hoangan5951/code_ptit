import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1,T+1):
    N = int(input_data[i])
    chan = 0
    le = 0
    for so in str(N):
        if int(so) % 2 == 0:
            chan += 1
        else:
            le += 1
    print(le,chan)
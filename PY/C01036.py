import sys

N = sys.stdin.read().strip()
if N:
    tich = 1
    for d in N:
        tich = tich * int(d)
    print(tich)
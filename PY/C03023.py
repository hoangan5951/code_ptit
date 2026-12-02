import sys


def sinh_so_thuan_nghich(N):
    so_thuan_nghich = set()
    k = '9'
    for i in range(1, 88):
        s = str(i)
        
        chan = int(s + s[::-1])
        if chan <= N and k not in str(chan):
            so_thuan_nghich.add(chan)
        
        le = int(s + s[:-1][::-1])
        if le <= N and k not in str(le):
            so_thuan_nghich.add(le)
    so_thuan_nghich = sorted(so_thuan_nghich)
    return so_thuan_nghich

input_data = sys.stdin.read().split()

N = int(input_data[0])

thuan_nghich = sinh_so_thuan_nghich(N)
thuan_nghich.remove(1)
print(*thuan_nghich)
print(len(thuan_nghich))
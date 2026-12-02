import sys

input_data = sys.stdin.read().split()

def solve():
    N = input_data[0]

    so_nguyen_to = {'2','3','5','7'}
    dem = {}

    for so in N:
        if so in so_nguyen_to:
            if so not in dem:
                dem[so] = 1
            else:
                dem[so] += 1

    for chu_so, so_lan in dem.items():
        print(f'{chu_so} {so_lan}')
        
solve()
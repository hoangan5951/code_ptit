import sys

input_data = sys.stdin.read().split()

if input_data:
    
    n = int(input_data[0])
    day_so = [int(x) for x in input_data[1:n+1]]
    thong_ke = {}
    
    for so in day_so:
        thong_ke[so] = thong_ke.get(so, 0) + 1
    
    for so, so_lan in thong_ke.items():
        print(f"{so} {so_lan}")
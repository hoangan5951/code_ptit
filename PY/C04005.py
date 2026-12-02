import sys

input_data = sys.stdin.read().split()

if input_data:
    T = int(input_data[0])
    idx = 1
    for _ in range(T):
        if idx < len(input_data):
            n = int(input_data[idx])
            idx += 1
            day_so = [int(x) for x in input_data[idx:idx+n]]
            idx += n
            
            # enumerate lấy số thứ tự vào i
            vi_tri = [i for i, x in enumerate(day_so) if x == max(day_so)]
            
            print(max(day_so))
            print(*vi_tri)
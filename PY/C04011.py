import sys

input_data = sys.stdin.read().split()

if input_data:
    T = int(input_data[0])
    i = 1
    for _ in range(T):
        if i < len(input_data):
            n = int(input_data[i])
            i += 1
            day_so = [int(x) for x in input_data[i:i+n]]
            i += n
            dem = 0
            max = -1
            
            for so in day_so:
                if so >= max:
                    dem += 1
                    max = so
            
            print(dem)
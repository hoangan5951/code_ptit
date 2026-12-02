import sys

input_data = sys.stdin.read().split()
i = 0

while i + 7 < len(input_data):
    
    x1, y1, x2, y2 = map(int, input_data[i:i+4])
    x3, y3, x4, y4 = map(int, input_data[i+4:i+8])
    
    min_x = min(x1,x2,x3,x4)
    max_x = max(x1,x2,x3,x4)
    
    min_y = min(y1,y2,y3,y4)
    max_y = max(y1,y2,y3,y4)
    
    chieu_rong = max_x - min_x
    chieu_dai = max_y - min_y
    
    canh = max(chieu_dai, chieu_rong)
    
    print(canh*canh)
    
    i += 8
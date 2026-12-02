from collections import Counter

input_data = input().lower().split()
dem = Counter(input_data)

for chuoi, so_luong in dem.items():
    print(chuoi, so_luong)
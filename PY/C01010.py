import sys

input_data = sys.stdin.read().split()

so_ngay = int(input_data[0])
nam = so_ngay // 365
ngay_du_sau_nam = so_ngay % 365
tuan = ngay_du_sau_nam // 7
ngay = ngay_du_sau_nam % 7
print(f"{nam} {tuan} {ngay}")
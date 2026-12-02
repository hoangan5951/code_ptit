import sys

input_data = sys.stdin.read().rstrip('\r\n')

chu_cai = sum(c.isalpha() for c in input_data)
so = sum(c.isdigit() for c in input_data)
ky_tu_khac = len(input_data) - chu_cai - so

print(chu_cai,so,ky_tu_khac)
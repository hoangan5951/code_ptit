import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])

if a > b:
    a, b = b, a

def tim_so_strong(a, b):
    so_strong = [1, 2, 145, 40585]
    ket_qua = []

    for i in so_strong:
        if i <= b and i >= a:
            ket_qua.append(i)
    return ket_qua

so = tim_so_strong(a, b)
print(*so)
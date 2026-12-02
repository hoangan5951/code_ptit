import sys

input_data = sys.stdin.read().split()

n = int(input_data[0])

def tim_so_strong(n):
    so_strong = [1, 2, 145, 40585]
    ket_qua = []

    for i in so_strong:
        if i <= n:
            ket_qua.append(i)
    return ket_qua

so = tim_so_strong(n)
print(*so)
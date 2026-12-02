import sys

input_data = sys.stdin.read().split()

if input_data:
    N = input_data[0]
    if len(N) == 1:
        ket_qua = int(N)
    else:
        n = N[-1] + N[1:-1] + N[0] # Ghép lại danh sách mới
        ket_qua = int(n)
    print(ket_qua)
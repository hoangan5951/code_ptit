cao = int(input())
val = 1

for i in range(1, cao + 1):
    ket_qua = [str(val + j) for j in range(i)]
    val += i 
    if i % 2 == 0:
        ket_qua = ket_qua[::-1]
    print(*ket_qua)
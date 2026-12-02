cao = int(input())

for i in range(1, cao + 1):
    ket_qua = ''
    val = i
    step = cao - 1
    for j in range(i ):
        ket_qua += str(val) + ' '
        val += step
        step -= 1
    print(ket_qua)
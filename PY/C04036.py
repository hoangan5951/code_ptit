import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T+1):
    menh_gia = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
    tien = int(input_data[i])
    so_to_tien = 0 
    tien_doi = []
    while tien > 0:
        for j in menh_gia:
            if int(j) <= tien:
                tien_doi.append(int(j))
        so_to_tien+=1
        tien -= int(tien_doi[-1])
    print(so_to_tien)
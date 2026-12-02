chieu_cao = int(input())
for i in range(chieu_cao):
    row = [chr(ord("A") + i + j * chieu_cao - j * (j + 1) // 2) for j in range(i + 1)]
    print(*row)
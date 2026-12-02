chieu_cao = int(input())
idx = 0
for i in range(chieu_cao):
    row = [chr(ord("a") + idx + j) for j in range(i + 1)]
    idx += 1 + i
    if i % 2 == 1:
        row.reverse()
    print(*row)
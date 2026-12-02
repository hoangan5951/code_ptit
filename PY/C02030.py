chieu_cao = int(input())
for i in range(chieu_cao):
    row = ''.join(chr(64 + 2 * j) for j in range(i + 1))
    print(row + row[:-1][::-1])
chieu_cao = int(input())
row = ''.join(chr(ord("A") + 2 * j) for j in range(chieu_cao))
for i in range(chieu_cao):
    print(row[i:])
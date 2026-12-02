chieu_cao = int(input())
for i in range(chieu_cao):
    print(''.join(chr(64 + chieu_cao - 1 - i + j) for j in range(chieu_cao - i)))
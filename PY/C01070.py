import sys


def check():
    if a * a != S:
        return False
    if all(a in rect for rect in r) and sum(w + h - a for w, h in r) == a:
        return True
    for i in range(3):
        if a in r[i]:
            h1 = r[i][0] + r[i][1] - a
            rem = [r[j] for j in range(3) if j != i]
            if (all((a - h1) in rect for rect in rem) and sum(w + h - (a - h1) for w, h in rem) == a):
                return True
    return False

input_data = list(map(int, sys.stdin.read().split()))
r = [input_data[0], input_data[1]], [input_data[2], input_data[3]], [input_data[4], input_data[5]]
S = sum(w * h for w, h in r)
a = int(S ** 0.5)

print("YES" if check() else "NO")

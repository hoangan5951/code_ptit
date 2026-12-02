import sys


def bien_so_dep(s):
    if all(s[i] < s[i +1] for i in range(4)):
        return True
    if s[0] == s[1] == s[2] and s[3] == s[4]:
        return True
    if set(s).issubset(set({'6','8'})):
        return True
    return False
    
input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 2

for i in range(T):
    bien_so = input_data[idx]
    bien_so = bien_so.replace(".", "")
    if bien_so_dep(bien_so):
        print("YES")
    else:
        print("NO")
    idx += 2
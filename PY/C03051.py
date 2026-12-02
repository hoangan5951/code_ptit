import math
import sys

Max = 10**6
is_prime = [True] * (Max + 1)
is_prime[0] = is_prime[1] = False

for i in range(2, int(math.sqrt(Max)) + 1):
    if is_prime[i]:
        is_prime[i * i:Max + 1:i] = [False] * ((Max - i * i) // i + 1)
        
pref = [0] * (Max + 1)
for i in range(1, Max + 1):
    pref[i] = pref[i - 1] + is_prime[i]
    
input_data = sys.stdin.read().split()
idx = 1
for i in range(int(input_data[0])):
    L = int(input_data[idx])
    R = int(input_data[idx + 1])
    a = int(math.sqrt(L))
    b = int(math.sqrt(R))
    idx += 2
    print(max(0, pref[b] - pref[a - 1]))
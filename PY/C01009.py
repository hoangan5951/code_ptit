import sys

input_data = int(sys.stdin.read().strip())
C = int(input_data)
F = (9/5) * C + 32
print(f"{F:.2f}")
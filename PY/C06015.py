import sys

lines = [line.strip() for line in sys.stdin if line.strip()]

for dong in lines[1:]:
    ten = dong.split()
    print(' '.join(ten[1:]).title(), ten[0].upper(), sep=', ')
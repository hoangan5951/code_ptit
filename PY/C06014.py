import sys

lines = [line.strip() for line in sys.stdin if line.strip()]

for dong in lines[1:]:
    print(' '.join(dong.split()).title())
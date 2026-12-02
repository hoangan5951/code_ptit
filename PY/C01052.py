import math
import sys


def tim_uoc_chan(n):
    if n % 2 != 0:
        return 0
    
    dem = 0
    gioi_han = math.isqrt(n)
    
    for i in range(1, gioi_han + 1):
        if n % i == 0:
            if i % 2 == 0:
                dem += 1
            uoc_doi_xung = n // i
            if uoc_doi_xung != i and uoc_doi_xung % 2 == 0:
                dem += 1
    return dem

input_data = sys.stdin.read().split()

if input_data:
    T = int(input_data[0])
    for i in range(1, T+1):
        if i < len(input_data):
            n = int(input_data[i])
            print(tim_uoc_chan(n))
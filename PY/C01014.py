import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])
if a==0 and b==0:
    print("Vo so nghiem")
elif a==0 and b!=0:
    print("Vo nghiem")
else:
    x = -b/a
    print(f"{x:.2f}")
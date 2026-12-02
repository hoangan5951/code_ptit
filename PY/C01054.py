import sys
from array import array


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    # Map toàn bộ testcase sang int (Bỏ qua phần tử đầu tiên là T)
    nums = list(map(int, input_data[1:]))
    if not nums:
        print(0)
        return
        
    # THỦ THUẬT: Chỉ sàng đến số lớn nhất có trong input, không sàng đến 2 triệu!
    MAX = max(nums)
    if MAX < 2:
        print(0)
        return
        
    spf = array('i', range(MAX + 1))
    limit = int(MAX ** 0.5) + 1
    for i in range(2, limit):
        if spf[i] == i:
            for j in range(i * i, MAX + 1, i):
                if spf[j] == j:
                    spf[j] = i
                    
    sum_pf = array('i', [0] * (MAX + 1))
    for i in range(2, MAX + 1):
        p = spf[i]
        sum_pf[i] = p + sum_pf[i // p]
        
    # Tính tổng trực tiếp bằng C-level loop
    print(sum(sum_pf[n] for n in nums))

if __name__ == '__main__':
    solve()
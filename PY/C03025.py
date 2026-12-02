import bisect
import sys


# Hàm kiểm tra nguyên tố tối ưu (bước nhảy 6)
def is_prime(n):
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

danh_sach = []

# Thuật toán DFS (Đệ quy) sinh toàn bộ số không quá 9 chữ số
def dfs(u, tong):
    # Nếu tổng chữ số là nguyên tố và bản thân u là nguyên tố -> Lưu lại
    if is_prime(tong) and is_prime(u):
        danh_sach.append(u)
        
    # Ghép thêm các chữ số 2, 3, 5, 7 vào đuôi
    for d in (2, 3, 5, 7):
        next_u = u * 10 + d
        # Giới hạn tuyệt đối 9 chữ số (999.999.999)
        if next_u <= 999999999:
            dfs(next_u, tong + d)

def solve():
    # BƯỚC 1: Sinh vô điều kiện toàn bộ số thuần nguyên tố trước khi đọc input
    for d in (2, 3, 5, 7):
        dfs(d, d)
    danh_sach.sort() # Sắp xếp để chặt nhị phân
    
    # BƯỚC 2: Xử lý bộ test
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    T = int(input_data[0])
    out = []
    
    idx = 1
    for _ in range(T):
        if idx + 1 < len(input_data):
            a = int(input_data[idx])
            b = int(input_data[idx + 1])
            
            # Đề phòng a > b
            if a > b:
                a, b = b, a
                
            # Đếm thần tốc bằng chặt nhị phân O(log N)
            left = bisect.bisect_left(danh_sach, a)
            right = bisect.bisect_right(danh_sach, b)
            out.append(str(right - left))
            idx += 2
            
    if out:
        sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()
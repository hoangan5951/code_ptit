import bisect
import sys
from collections import deque


def sinh_so_giam():
    ket_qua = []
    # Khởi tạo hàng đợi với các số từ 1 đến 9
    q = deque(range(1, 10))
    
    while q:
        u = q.popleft()
        ket_qua.append(u)
        
        # Lấy ra chữ số tận cùng của số hiện tại
        chu_so_cuoi = u % 10
        
        # Ghép thêm các chữ số bé hơn HẲN chữ số cuối cùng để đảm bảo tính giảm dần
        for d in range(chu_so_cuoi):
            so_moi = u * 10 + d
            q.append(so_moi)
            
    # Sắp xếp mảng lại để chuẩn bị cho tìm kiếm nhị phân
    ket_qua.sort()
    return ket_qua

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    # Sinh toàn bộ 1022 số giảm sẵn vào bộ nhớ
    danh_sach = sinh_so_giam()
    
    T = int(input_data[0])
    idx = 1
    out = []
    
    for _ in range(T):
        if idx + 1 < len(input_data):
            a = int(input_data[idx])
            b = int(input_data[idx + 1])
            
            if a > b:
                a, b = b, a
                
            # Chặt nhị phân: Tìm đoạn [a, b] trong mảng danh_sach
            left = bisect.bisect_left(danh_sach, a)
            right = bisect.bisect_right(danh_sach, b)
            
            out.append(str(right - left))
            idx += 2
            
    if out:
        sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()
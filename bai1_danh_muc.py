#=================================
# VÍ ĐIỆN TỬ GHI NHẬN TỔNG TÀI SẢN
#=================================

# Khai báo danh sách 
tai_san = [150000000, 162000000, 158000000, 170000000, 175000000, 180000000]
# Tiến hành sử dụng hàm built-in

# Tổng số tháng theo dõi 
tong_so_thang = sum(tai_san)
# Giá trị tài sản trung bình hàng tháng 
gia_tri_ts_tb = sum(tai_san) / len(tai_san)
# Tìm tháng có tài sản cao nhất
ts_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(ts_cao_nhat) + 1
# Tính mức tăng trưởng ts 
tang_truong = tai_san[-1] - tai_san[0]

# In kết quả
print("=" * 45)
print("===VÍ ĐIỆN TỬ THEO DÕI TIÊU DÙNG HÀNG THÁNG")
print("=" * 45)
print(f"Tổng số tháng theo dõi: {tong_so_thang}")
print(f"Giá trị trung bình hàng tháng: {gia_tri_ts_tb:.0f}")
print(f"Tháng có tài sản cao nhất là tháng: {thang_cao_nhat} với giá trị là: {ts_cao_nhat}")
print(f"Mức tăng trưởng của tài sản từ tháng 1 -> tháng 6: {tang_truong:.0f}")
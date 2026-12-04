#===========================
# SỬA LỖI HỆ THỐNG GIAO DỊCH
#===========================

# Nhận dữ liệu danh sách cần sửa lỗi
vnm_prices = [68000, 68500, 0, 69000, 70000]

# Tiến hành sửa lỗi
vnm_prices[2] = 68200
vnm_prices[3] = 69500
vnm_prices[4] = 71000
print(vnm_prices) # In danh sách đã được sửa lỗi
# Đặt ngưỡng giá mục tiêu và tiến hành kiểm tra giá phiên
gia_muc_tieu = 70000
gia_phien_cuoi = vnm_prices[-1] # Trích xuất phiên giao dịch cuối cùng 
# Vòng lặp kiểm tra gia phiên giao dịch
if gia_phien_cuoi >= gia_muc_tieu:
    print("[CẢNH BÁO!]: Giá đạt mục tiêu chốt lời.")
else:
    print("Tiếp tục nắm giữ!")
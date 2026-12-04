# Nhận dữ liệu danh sách
vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

# Tiến hành trích xuất phiên giao dịch 
phien_dau = vic_prices[0:4]
phien_cuoi = vic_prices[-4:]
phien_chan = vic_prices[0:10:2]
# Tính giá trị trung bình của mười phiên giao dịch 
gia_tri_tb_10 = sum(vic_prices)/len(vic_prices)
print(f"Giá trị trung bình của 10 phiên giao dịch: {gia_tri_tb_10:.0f} VNĐ")
# Tính giá trị trung bình của 4 phiên giao dịch giao dịch gần nhất 
gia_tri_tb_4 = sum(phien_cuoi)/len(phien_cuoi)

# In kết quả các phiên giao dịch
print("=" * 35)
print("===DỮ LIỆU CHUỖI THỜI GIAN GIAO DỊCH===")
print("=" * 35)
print(f"Trích 4 phiên giao dịch đầu tiên: {phien_dau}")
print(f"Trích 4 phiên giao dịch gần nhất: {phien_cuoi}")
print(f"Trích các phiên giao dịch chẵn: {phien_chan}")
print(f"Giá trị trung bình của 4 phiên giao dịch gần nhất: {gia_tri_tb_4}")
# Tiến hành so sánh 2 giá trị trung bình
if gia_tri_tb_4 > gia_tri_tb_10:
    print("Giá trị trung bình của 4 giao dịch gần nhất lớn hơn giá trị trung bình của 10 phiên giao dịch")
else:
    print("Giá trị trung bình của 4 giao dịch gần nhất nhỏ hơn giá trị trung bình của 10 phiên giao dịch")  
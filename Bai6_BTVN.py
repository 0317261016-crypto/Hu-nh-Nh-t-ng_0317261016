# Nhận dữ liệu đầu vào
atm_db = {
    "112233": {"pin": "1234", "balance": 5000000}, 
    "998877": {"pin": "0000", "balance": 150000}
}

# Khởi tạo vòng lặp 
while True:
    so_tk = input("Quý khách vui lòng nhập số tài khoản: ").strip()
    if so_tk not in atm_db:
        print("Số tài khoản không tồn tại! Vui lòng nhập lại")
        continue
    else:
        print("Vui lòng đợi xác nhận.......Đã nhập chính xác!")
        break
ma_pin_goc = atm_db[so_tk]["pin"]
while True:
    ma_pin = input("Quý khách vui lòng nhập mã pin để sử dụng dịch vụ: ").strip()
    if ma_pin != ma_pin_goc:
        print(f"[LỖI] Mã pin không chính xác ")
        continue
    else:
        print("Đăng nhập thành công!")
        break
# Kiểm tra số dư hiện tại
so_du = atm_db[so_tk]["balance"]
print(f"Số dư hiện tại của bạn là: {so_du:.0f} VNĐ")
# Tiến hành kiểm tra điều kiện để rút tiền
so_tien_rut = float(input("Nhập số tiền cần rút: "))
if so_tien_rut <= 0:
    print("[LỖI] Số tiền rút phải lớn hơn 0: ")
elif so_tien_rut % 50000 != 0:
    print("[LỖI] Số tiền phải là bội số của 50000")
elif so_tien_rut <= so_du:
    print("[LỖI] Số dư không đủ")
else:
    so_du -= so_tien_rut

# Tiến hành in biên lai mới 
print("=" * 30)
print("====BIÊN LAI GIAO DỊCH===")
print("=" * 30)
print(f"Số tài khoản: {so_tk}")
print(f"Số tiền đã rút: {so_tien_rut}")
print(f"Số dư hiện tại sau khi rút: {so_du}")
print("Trang thái: GIAO DỊCH THÀNH CÔNG! ")


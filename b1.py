tong_hoa_don = int(input("Nhập tổng tiền hóa đơn ban đầu:"))
if tong_hoa_don >= 500000:
    sale = tong_hoa_don * 0.1
else:
    sale = 0

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá:{sale} VNĐ")
print(f"Tổng tiền khách phải trả:{tong_hoa_don - sale} VNĐ")
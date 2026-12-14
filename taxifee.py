km = float(input("Nhập số km đã đi: "))

if km < 0:
    print("Số km không hợp lệ")
else:
    if km <= 10:
        tong_tien = km * 12000
    else:
        tong_tien = 10 * 12000 + (km - 10) * 10000

    print(f"Tổng tiền: {tong_tien:,.0f} VNĐ")

    if tong_tien > 200000:
        print("Khuyến mãi: giảm 10%")
        tong_tien = tong_tien * 0.9
        print(f"Tiền sau giảm: {tong_tien:,.0f} VNĐ")
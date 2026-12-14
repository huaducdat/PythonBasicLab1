sach = {
    "Python cơ bản": 3,
    "Phân tích dữ liệu": 2,
    "Trí tuệ nhân tạo": 1
}

ten_sach = input("Nhập tên sách muốn mượn: ").strip()

if ten_sach in sach:
    if sach[ten_sach] > 0:
        sach[ten_sach] -= 1
        print("Mượn thành công")
    else:
        print("Sách đã hết")
else:
    print("Không tìm thấy sách")

print("\nDanh sách sách sau khi cập nhật:")

for ten, so_luong in sach.items():
    print(f"{ten}: {so_luong} quyển")
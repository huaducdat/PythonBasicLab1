nhiet_do = []

for i in range(7):
    temp = float(input(f"Nhập nhiệt độ ngày {i + 1}: "))
    nhiet_do.append(temp)

cao_nhat = max(nhiet_do)
thap_nhat = min(nhiet_do)
trung_binh = sum(nhiet_do) / len(nhiet_do)

so_ngay_nong = 0

for temp in nhiet_do:
    if temp > 30:
        so_ngay_nong += 1

print("\nKết quả thống kê:")
print(f"Nhiệt độ cao nhất: {cao_nhat}°C")
print(f"Nhiệt độ thấp nhất: {thap_nhat}°C")
print(f"Nhiệt độ trung bình: {trung_binh:.2f}°C")
print(f"Số ngày trên 30°C: {so_ngay_nong} ngày")
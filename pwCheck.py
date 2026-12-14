def kiem_tra_mat_khau(pw):
    co_chu_hoa = False
    co_chu_so = False

    if len(pw) < 8:
        return False

    for ky_tu in pw:
        if ky_tu.isupper():
            co_chu_hoa = True

        if ky_tu.isdigit():
            co_chu_so = True

    return co_chu_hoa and co_chu_so


mat_khau = input("Nhập mật khẩu: ")

if kiem_tra_mat_khau(mat_khau):
    print("Mật khẩu mạnh")
else:
    print("Mật khẩu yếu")
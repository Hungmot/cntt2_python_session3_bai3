for i in range(1, 4):
    ma_nv = input(f"Nhập mã nhân viên {i}: ").strip()
    ho_ten = input("Nhập họ và tên: ").strip()
    phong_ban = input("Nhập phòng ban: ").strip()
    if ma_nv == "" or ho_ten == "":
        print("Cảnh báo: Dữ liệu không hợp lệ, hồ sơ không được tạo.")
        continue
    print("\n--- Hồ sơ Nhân sự Điện tử ---")
    print(f"Mã nhân viên: {ma_nv}")
    print(f"Họ và tên: {ho_ten}")
    print(f"Phòng ban: {phong_ban}")
    print("-----------------------------\n")
print("Hoàn tất nhập 3 nhân sự.")

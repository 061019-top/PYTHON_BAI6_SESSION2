ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi = float(input("Nhập chi phí khám: "))

nam_hien_tai = 2026 

if ten == "" or nam_sinh < 1900 or nam_sinh > nam_hien_tai or ngay_benh < 0 or nhiet_do < 30 or nhiet_do > 45 or chi_phi <= 0:
    print("\nLỗi: Dữ liệu không hợp lệ. Vui lòng kiểm tra lại")
else:
    tuoi = nam_hien_tai - nam_sinh
    phu_phi = chi_phi * 0.1
    tong_chi_phi = chi_phi + phu_phi

    if nhiet_do > 38 and ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    if tinh_trang == "Nguy hiểm":
        if tuoi > 60:
            uu_tien = "Cấp cứu"
        else:
            uu_tien = "Ưu tiên cao"
    else:
        uu_tien = "Bình thường"

    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")
    print(f"Tên: {ten}")
    print(f"Tuổi: {tuoi}")
    print(f"Nhiệt độ: {nhiet_do} °C")
    print(f"Số ngày bệnh: {ngay_benh}")
    print()
    print(f"Tình trạng: {tinh_trang}")
    print(f"Mức độ ưu tiên: {uu_tien}")
    print()
    print(f"Tổng chi phí: {tong_chi_phi} VND")
    print(f"Mức chi phí: {muc_chi_phi}")
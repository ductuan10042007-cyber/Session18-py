students = []


def tinh_dtb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(dtb):
    if dtb < 5:
        return "Yeu"
    elif dtb < 7:
        return "Trung binh"
    elif dtb < 8:
        return "Kha"
    else:
        return "Gioi"


def nhap_diem(mon):
    while True:
        diem = input(f"Nhap diem {mon}: ")

        if diem.replace(".", "", 1).isdigit():
            diem = float(diem)

            if 0 <= diem <= 10:
                return diem

        print("Diem phai nam trong khoang 0 - 10!")


def hien_thi_danh_sach():
    if len(students) == 0:
        print("Danh sach sinh vien rong!")
        return

    print("-" * 90)
    print(
        f"{'Ma SV':<10}{'Ho ten':<25}{'Toan':<8}{'Ly':<8}{'Hoa':<8}{'DTB':<8}{'Xep loai'}"
    )
    print("-" * 90)

    for sv in students:
        print(
            f"{sv['ma']:<10}"
            f"{sv['ten']:<25}"
            f"{sv['toan']:<8}"
            f"{sv['ly']:<8}"
            f"{sv['hoa']:<8}"
            f"{sv['dtb']:<8}"
            f"{sv['xep_loai']}"
        )


def them_sinh_vien():
    while True:
        ma = input("Nhap ma sinh vien: ").strip()

        if ma == "":
            print("Ma sinh vien khong duoc rong!")
            continue

        trung = False

        for sv in students:
            if sv["ma"] == ma:
                trung = True
                break

        if trung:
            print("Ma sinh vien da ton tai!")
        else:
            break

    while True:
        ten = input("Nhap ho ten sinh vien: ").strip()

        if ten != "":
            break

        print("Ten sinh vien khong duoc rong!")

    toan = nhap_diem("Toan")
    ly = nhap_diem("Ly")
    hoa = nhap_diem("Hoa")

    dtb = tinh_dtb(toan, ly, hoa)
    hoc_luc = xep_loai(dtb)

    sv = {
        "ma": ma,
        "ten": ten,
        "toan": toan,
        "ly": ly,
        "hoa": hoa,
        "dtb": dtb,
        "xep_loai": hoc_luc
    }

    students.append(sv)

    print("Them sinh vien thanh cong!")


def cap_nhat_sinh_vien():
    if len(students) == 0:
        print("Danh sach sinh vien rong!")
        return

    ma = input("Nhap ma sinh vien can cap nhat: ")

    for sv in students:
        if sv["ma"] == ma:
            print("Nhap diem moi:")

            sv["toan"] = nhap_diem("Toan")
            sv["ly"] = nhap_diem("Ly")
            sv["hoa"] = nhap_diem("Hoa")

            sv["dtb"] = tinh_dtb(
                sv["toan"],
                sv["ly"],
                sv["hoa"]
            )

            sv["xep_loai"] = xep_loai(sv["dtb"])

            print("Cap nhat thanh cong!")
            return

    print("Khong tim thay sinh vien!")


def xoa_sinh_vien():
    if len(students) == 0:
        print("Danh sach sinh vien rong!")
        return

    ma = input("Nhap ma sinh vien can xoa: ")

    for sv in students:
        if sv["ma"] == ma:
            xac_nhan = input(
                "Ban co chac muon xoa? (y/n): "
            ).lower()

            if xac_nhan == "y":
                students.remove(sv)
                print("Xoa thanh cong!")
            else:
                print("Da huy xoa!")

            return

    print("Khong tim thay sinh vien!")


def tim_theo_ma():
    ma = input("Nhap ma sinh vien: ")

    for sv in students:
        if sv["ma"] == ma:
            print("-" * 90)
            print(
                f"{sv['ma']} | "
                f"{sv['ten']} | "
                f"{sv['toan']} | "
                f"{sv['ly']} | "
                f"{sv['hoa']} | "
                f"{sv['dtb']} | "
                f"{sv['xep_loai']}"
            )
            return

    print("Khong tim thay sinh vien!")


def tim_theo_ten():
    ten = input("Nhap ten can tim: ").lower()

    found = False

    for sv in students:
        if ten in sv["ten"].lower():
            if not found:
                print("-" * 90)

            found = True

            print(
                f"{sv['ma']} | "
                f"{sv['ten']} | "
                f"{sv['toan']} | "
                f"{sv['ly']} | "
                f"{sv['hoa']} | "
                f"{sv['dtb']} | "
                f"{sv['xep_loai']}"
            )

    if not found:
        print("Khong tim thay sinh vien!")


def tim_kiem_sinh_vien():
    if len(students) == 0:
        print("Danh sach sinh vien rong!")
        return

    print("1. Tim theo ma")
    print("2. Tim theo ten")

    chon = input("Nhap lua chon: ")

    if chon == "1":
        tim_theo_ma()
    elif chon == "2":
        tim_theo_ten()
    else:
        print("Lua chon khong hop le!")


def thong_ke_hoc_luc():
    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0

    for sv in students:
        if sv["xep_loai"] == "Gioi":
            gioi += 1
        elif sv["xep_loai"] == "Kha":
            kha += 1
        elif sv["xep_loai"] == "Trung binh":
            trung_binh += 1
        else:
            yeu += 1

    print("\n===== THONG KE HOC LUC =====")
    print("Gioi:", gioi)
    print("Kha:", kha)
    print("Trung binh:", trung_binh)
    print("Yeu:", yeu)


def phan_loai_hoc_luc():
    for sv in students:
        sv["xep_loai"] = xep_loai(sv["dtb"])

    print("Da phan loai lai toan bo sinh vien!")


while True:
    print("\n========== MENU ==========")
    print("1. Hien thi danh sach sinh vien")
    print("2. Them sinh vien")
    print("3. Cap nhat ket qua hoc tap")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Thong ke diem trung binh")
    print("7. Phan loai hoc luc")
    print("8. Thoat")

    lua_chon = input("Nhap lua chon: ")

    if lua_chon == "1":
        hien_thi_danh_sach()

    elif lua_chon == "2":
        them_sinh_vien()

    elif lua_chon == "3":
        cap_nhat_sinh_vien()

    elif lua_chon == "4":
        xoa_sinh_vien()

    elif lua_chon == "5":
        tim_kiem_sinh_vien()

    elif lua_chon == "6":
        thong_ke_hoc_luc()

    elif lua_chon == "7":
        phan_loai_hoc_luc()

    elif lua_chon == "8":
        print("Thoat chuong trinh!")
        break

    else:
        print("Lua chon khong hop le!")
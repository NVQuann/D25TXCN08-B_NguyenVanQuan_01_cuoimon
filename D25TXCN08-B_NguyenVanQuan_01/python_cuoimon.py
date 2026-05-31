import json
import os

DATA_FILE = "data.json"
danh_sach = []

# Tinh diem va danh hieu 
def tinh_diem_danh_hieu(ct):
    ct["diem_thanh_tich"] = ct["ban_thang"] * 2 + ct["kien_tao"]
    if ct["diem_thanh_tich"] > 40:
        ct["danh_hieu"] = "Vang"
    elif ct["diem_thanh_tich"] > 20:
        ct["danh_hieu"] = "Bac"
    else:
        ct["danh_hieu"] = "Dong"

# Doc / Ghi file 
def doc_du_lieu():
    global danh_sach
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            danh_sach = json.load(f)
        for ct in danh_sach:
            tinh_diem_danh_hieu(ct)
    else:
        danh_sach = [
            {"ma_ct": "CR7",  "ten_ct": "Ronaldo", "so_tran": 20, "ban_thang": 15, "kien_tao": 5,  "diem_thanh_tich": 0, "danh_hieu": ""},
            {"ma_ct": "M10",  "ten_ct": "Messi",   "so_tran": 18, "ban_thang": 12, "kien_tao": 10, "diem_thanh_tich": 0, "danh_hieu": ""},
            {"ma_ct": "MB7",  "ten_ct": "Mbappe",  "so_tran": 15, "ban_thang": 9,  "kien_tao": 4,  "diem_thanh_tich": 0, "danh_hieu": ""},
            {"ma_ct": "NM9",  "ten_ct": "Neymar",  "so_tran": 10, "ban_thang": 4,  "kien_tao": 6,  "diem_thanh_tich": 0, "danh_hieu": ""},
            {"ma_ct": "LM11", "ten_ct": "Leroy",   "so_tran": 12, "ban_thang": 2,  "kien_tao": 3,  "diem_thanh_tich": 0, "danh_hieu": ""},
        ]
        for ct in danh_sach:
            tinh_diem_danh_hieu(ct)
        ghi_du_lieu()

def ghi_du_lieu():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(danh_sach, f, ensure_ascii=False, indent=2)

# Tim cau thu theo ma 
def tim_theo_ma(ma):
    for ct in danh_sach:
        if ct["ma_ct"].upper() == ma.upper():
            return ct
    return None

def nhap_so(prompt):
    while True:
        try:
            gia_tri = int(input(prompt))
            if gia_tri < 0:
                print("Loi: Gia tri phai >= 0!")
            else:
                return gia_tri
        except ValueError:
            print("Loi: Vui long nhap so nguyen!")

# In thong tin 1 cau thu 
def in_cau_thu(ct):
    print("  Ma CT       :", ct["ma_ct"])
    print("  Ten CT      :", ct["ten_ct"])
    print("  So tran     :", ct["so_tran"])
    print("  Ban thang   :", ct["ban_thang"])
    print("  Kien tao    :", ct["kien_tao"])
    print("  Diem TT     :", ct["diem_thanh_tich"])
    print("  Danh hieu   :", ct["danh_hieu"])
    print("  ----------------------------")

# danh sach dang bang
def in_bang(ds):
    print(f"{'Ma CT':<8} {'Ten CT':<12} {'So tran':<9} {'Ban thang':<11} {'Kien tao':<10} {'Diem TT':<9} {'Danh hieu'}")
    print("-" * 70)
    for ct in ds:
        print(f"{ct['ma_ct']:<8} {ct['ten_ct']:<12} {ct['so_tran']:<9} {ct['ban_thang']:<11} {ct['kien_tao']:<10} {ct['diem_thanh_tich']:<9} {ct['danh_hieu']}")
    print("-" * 70)

# Menu chinh 
def in_menu():
    print()
    print("============================")
    print("  QUAN LY CAU THU BONG DA")
    print("============================")
    print("  1. Hien thi danh sach")
    print("  2. Them moi cau thu")
    print("  3. Cap nhat thong tin")
    print("  4. Xoa cau thu")
    print("  5. Tim kiem cau thu")
    print("  6. Sap xep danh sach")
    print("  7. Thong ke theo danh hieu")
    print("  8. So luong theo danh hieu")
    print("  9. Cau thu nhieu/it danh hieu nhat")
    print("  10. Thoat")
    print("============================")

# Chuc nang 1
def hien_thi():
    print()
    print("=== DANH SACH CAU THU ===")
    if len(danh_sach) == 0:
        print("  Danh sach trong!")
        return
    in_bang(danh_sach)
    print("Tong so:", len(danh_sach), "cau thu")

# Chuc nang 2
def them_moi():
    print()
    print("=== THEM MOI CAU THU ===")

    ma = input("Nhap Ma CT: ").strip().upper()
    if ma == "":
        print("Loi: Ma khong duoc de trong!")
        return
    if tim_theo_ma(ma) is not None:
        print("Loi: Ma", ma, "da ton tai!")
        return

    ten = input("Nhap Ten CT: ").strip()
    if ten == "":
        print("Loi: Ten khong duoc de trong!")
        return

    so_tran   = nhap_so("Nhap So tran: ")
    ban_thang = nhap_so("Nhap Ban thang: ")
    kien_tao  = nhap_so("Nhap Kien tao: ")

    ct_moi = {
        "ma_ct": ma,
        "ten_ct": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": 0,
        "danh_hieu": ""
    }
    tinh_diem_danh_hieu(ct_moi)
    danh_sach.append(ct_moi)
    ghi_du_lieu()

    print("Da them thanh cong!")
    print("Diem thanh tich:", ct_moi["diem_thanh_tich"])
    print("Danh hieu:", ct_moi["danh_hieu"])

# Chuc nang 3
def cap_nhat():
    print()
    print("=== CAP NHAT THONG TIN ===")

    ma = input("Nhap Ma CT can cap nhat: ").strip().upper()
    ct = tim_theo_ma(ma)
    if ct is None:
        print("Loi: Khong tim thay ma", ma)
        return

    print("Dang cap nhat:", ct["ten_ct"])
    print("Ban thang hien tai:", ct["ban_thang"])
    print("Kien tao hien tai :", ct["kien_tao"])

    ban_thang = nhap_so("Nhap Ban thang moi: ")
    kien_tao  = nhap_so("Nhap Kien tao moi: ")

    ct["ban_thang"] = ban_thang
    ct["kien_tao"] = kien_tao
    tinh_diem_danh_hieu(ct)
    ghi_du_lieu()

    print("Cap nhat thanh cong!")
    print("Diem moi:", ct["diem_thanh_tich"])
    print("Danh hieu moi:", ct["danh_hieu"])

# Chuc nang 4
def xoa():
    print()
    print("=== XOA CAU THU ===")

    ma = input("Nhap Ma CT can xoa: ").strip().upper()
    ct = tim_theo_ma(ma)
    if ct is None:
        print("Loi: Khong tim thay ma", ma)
        return

    print("Tim thay:", ct["ten_ct"], "(", ct["ma_ct"], ")")
    xac_nhan = input("Ban co chac muon xoa? (y/n): ").strip().lower()
    if xac_nhan == "y":
        danh_sach.remove(ct)
        ghi_du_lieu()
        print("Da xoa cau thu", ct["ten_ct"])
    else:
        print("Huy xoa.")

# Chuc nang 5
def tim_kiem():
    print()
    print("=== TIM KIEM CAU THU ===")

    tu_khoa = input("Nhap Ten hoac Ma CT: ").strip().lower()
    ket_qua = []
    for ct in danh_sach:
        if tu_khoa in ct["ten_ct"].lower() or tu_khoa == ct["ma_ct"].lower():
            ket_qua.append(ct)

    print("Ket qua tim kiem:")
    if len(ket_qua) == 0:
        print("  Khong tim thay.")
    else:
        for ct in ket_qua:
            in_cau_thu(ct)

# Chuc nang 6
def sap_xep():
    print()
    print("=== SAP XEP DANH SACH ===")
    print("  1. Theo Diem thanh tich (giam dan)")
    print("  2. Theo Ban thang (giam dan)")

    chon = input("Chon: ").strip()
    if chon == "1":
        ds_sap_xep = sorted(danh_sach, key=lambda x: x["diem_thanh_tich"], reverse=True)
        print("Danh sach sap xep theo Diem thanh tich:")
    elif chon == "2":
        ds_sap_xep = sorted(danh_sach, key=lambda x: x["ban_thang"], reverse=True)
        print("Danh sach sap xep theo Ban thang:")
    else:
        print("Lua chon khong hop le!")
        return

    in_bang(ds_sap_xep)

# Chuc nang 7
def thong_ke_danh_hieu():
    print()
    print("=== THONG KE THEO DANH HIEU ===")

    print("\n-- Danh hieu VANG (Diem > 40) --")
    dem = 0
    for ct in danh_sach:
        if ct["danh_hieu"] == "Vang":
            in_cau_thu(ct)
            dem += 1
    if dem == 0:
        print("  Khong co cau thu nao.")

    print("\n-- Danh hieu BAC (Diem > 20) --")
    dem = 0
    for ct in danh_sach:
        if ct["danh_hieu"] == "Bac":
            in_cau_thu(ct)
            dem += 1
    if dem == 0:
        print("  Khong co cau thu nao.")

    print("\n-- Danh hieu DONG (Con lai) --")
    dem = 0
    for ct in danh_sach:
        if ct["danh_hieu"] == "Dong":
            in_cau_thu(ct)
            dem += 1
    if dem == 0:
        print("  Khong co cau thu nao.")

# Chuc nang 8:
def so_luong_danh_hieu():
    print()
    print("=== SO LUONG THEO DANH HIEU ===")

    so_vang = 0
    so_bac = 0
    so_dong = 0
    for ct in danh_sach:
        if ct["danh_hieu"] == "Vang":
            so_vang += 1
        elif ct["danh_hieu"] == "Bac":
            so_bac += 1
        elif ct["danh_hieu"] == "Dong":
            so_dong += 1

    print("  Vang :", so_vang, "cau thu")
    print("  Bac  :", so_bac, "cau thu")
    print("  Dong :", so_dong, "cau thu")
    print("  Tong :", len(danh_sach), "cau thu")

# Chuc nang 9:
def nhieu_it_danh_hieu():
    print()
    print("=== CAU THU NHIEU / IT DANH HIEU NHAT ===")

    if len(danh_sach) == 0:
        print("  Danh sach trong!")
        return

    print("Cau thu co nhieu danh hieu nhat (Vang):")
    dem = 0
    for ct in danh_sach:
        if ct["danh_hieu"] == "Vang":
            in_cau_thu(ct)
            dem += 1
    if dem == 0:
        print("  Khong co cau thu nao dat danh hieu Vang.")

    print("Cau thu co it danh hieu nhat (Dong):")
    dem = 0
    for ct in danh_sach:
        if ct["danh_hieu"] == "Dong":
            in_cau_thu(ct)
            dem += 1
    if dem == 0:
        print("  Khong co cau thu nao dat danh hieu Dong.")


doc_du_lieu()

while True:
    in_menu()
    lua_chon = input("Chon chuc nang (1-10): ").strip()

    if lua_chon == "1":
        hien_thi()
    elif lua_chon == "2":
        them_moi()
    elif lua_chon == "3":
        cap_nhat()
    elif lua_chon == "4":
        xoa()
    elif lua_chon == "5":
        tim_kiem()
    elif lua_chon == "6":
        sap_xep()
    elif lua_chon == "7":
        thong_ke_danh_hieu()
    elif lua_chon == "8":
        so_luong_danh_hieu()
    elif lua_chon == "9":
        nhieu_it_danh_hieu()
    elif lua_chon == "10":
        print("Tam biet!")
        break
    else:
        print("Lua chon khong hop le! Vui long chon lai.")

    input("\nNhan Enter de tiep tuc...")
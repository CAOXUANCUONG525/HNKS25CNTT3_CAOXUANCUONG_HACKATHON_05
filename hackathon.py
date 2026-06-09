danh_sach_cv =[ {'ma_cv :TS001', 'ten_cv:Thiet ke giao dien App','ten_nv:Nguyen Van A','ngay_ht:10','ngay_tt:12'}]
def tinh_chi_so_cl(ngay_tt,ngay_dk):
    return round(ngay_tt - ngay_dk) 

def nhap_ma_cv(is_update=False):
    while True:
        ma = input("Nhap ma cong viec: ").strip().upper()
        if not ma:
            print("LOI: Ma cong viec khong duoc de trong!")
            continue
        
        if not is_update:
            trung = False
            for sv in danh_sach_cv:
                if ["ma_cv"] == ma:
                    trung = True
                    break
            if trung:
                print("LOI: Ma cong  da ton tai trong he thong!")
                continue
        return ma

def ten_cv():
    while True:
        ten_cv = input("Nhap ten cong viec ").strip().upper()
        if not ten_cv :
            print("LOI:ten cong viec khong dươc de trong !")
            continue
def ten_nv():
    while True:
        ten_nv = input("nhap ten nhan vien").strip().upper()
        if not ten_nv :
            print("LOI:ten nhan vien khong dươc de trong !")
            continue
def ngay_dk():
    while True:
        ngay_dk= input ("nhap ngay du kien ")
        if not ngay_dk:
            print

def ngay_ht():


def hien_thi_danh_sach():
    print("\n" + "="*85)
    print(f"{'Ma CV':<10} | {'ten cv':<25} | {'ten nv':<25} | {'ngay ht':<6} | {'ngay tt':<6} | ")
    print("-" * 85)
    for cv in danh_sach_cv:
        print(f"{['ma_cv']:<10} | {['ten_cv']:<25} |{['ten_nv']:<25}| {['ngay_ht']:<6.1f} | {['ngay_tt']:<6.1f} | ")
    print("="*85)
def them_cong_viec():
    print("\n--- Them Cong viec moi ---")
    ma_cv = nhap_ma_cv(is_update=False)
    ten = ten_cv()
    ten= ten_nv()
    ngay= ngay_dk()
    ngay = ngay_ht()
    cong_viec_moi = {
        "ma_cv": ma_cv,
        "ten_nv": ten_nv,
        "ten_cv": ten_cv,
        "ngay_tt": ngay_ht,
        "ngay_dk": ngay_dk
        "chi_so":tinh_chi_so_cl
    }
    danh_sach_cv.append(them_cong_viec)
    print(f" Da them thanh cong sinh vien {ten_nv} ({ma_cv}).")

def cap_nhat_cong_viec():
    print("\n--- CAP NHAT CONG VIEC ---")
    if not danh_sach_cv:
        print("THONG BAO:Khong tim thay nhan vien.")
        return
        
    ma_tim = input("Nhap ma nhan vien de cap nhat: ").strip().upper()
    
    nv_can_sua = None
    for nv in danh_sach_nv:
        if sv["ma_nv"] == ma_tim:
            nv_can_sua = nv
            break
            
    if nv_can_sua:
        print(f"TIM THAY: Nhan vien {nv_can_sua['ho_ten']}. Tien hanhn nhap ten moi:")
        
        print(f" Cap nhat diem thanh cong cho sinh vien {sv_can_sua['ho_ten']}.")
    else:
        print(f"LOI: Khong tim thay sinh vien co ma '{ma_tim}' trong he thong!")

def xoa_sinh_vien():
    if not danh_sach_nv:
        print("THong bao:khong tim thay nhan vien de xoa")
        return
    ma_nv = input("Nhap ma nhan vien can xoa").strip().upper()
    nv_can_xoa= None
    for nv in danh_sach_nv:
        if nv["ma_sv"] == ma_nv:
            nv_can_xoa = nv
            break
    if nv_can_xoa:
        print(f"CANH BAO: Ban dang yeu cau xoa nhan vien: {nv_can_xoa['ho_ten']} ({nv_can_xoa['ma_nv']})")
        xac_nhan = input("Ban co chac chan muon xoa? (Nhap 'Y' de xoa, phim bat ky de huy): ").strip().upper()
        if xac_nhan == 'Y':
            danh_sach_nv.remove(nv_can_xoa)
            print(" Da xoa nhan vien khoi he thong thanh cong.")
        else:
            print("THONG BAO: Da huy thao tac xoa.")
    else:
        print(f"LOI: Khong tim thay nhan vien co ma '{ma_nv}' trong he thong!")
def tim_kiem_cong_viec():
    print("\n--- TIM KIEM cong viec ---")
    tu_khoa = input("Nhap Ma cv (chinh xac) hoac Ten cong viec (gan dung) can tim: ").strip().upper()
    ket_qua = []
    for sv in danh_sach_cv:
        if cv"ma_cv"] == tu_khoa or tu_khoa in sv["ho_ten"]:
            ket_qua.append(cv)   
    if ket_qua:
        print(f"\nTim thay {len(ket_qua)} sinh vien phu hop:")
    else:
        print(f"THONG BAO: Không tim thay")
def main():
    while True:
        choice = input("""============= QUAN LY CONG VIEC  =============
    1.  HIỂN THỊ DANH SÁCH CÔNG VIỆC
    2.  THÊM CÔNG VIỆC MỚI 
    3.  CẬP NHẬT TIẾN ĐỘ THỰC TẾ
    4.  XÓA CÔNG VIỆC KHỎI DỰ ÁN
    5.  TÌM KIẾM CÔNG VIỆC
    6.  THỐNG KÊ TRẠNG THÁI TIẾN ĐỘ
    7.  THOÁT CHƯƠNG TRÌNH                
    ================================================
    Chọn chức năng (1-7):""")
        match choice:
            case '1':
                hien_thi_danh_sach()
            case '2':
                them_cong_viec()
            case '3':
                pass
            case '4':
                pass
            case '5':
                pass
            case '6':
                pass
            case '7':
                print("Thoát chương trình!!!")
                break
            case _:
                print("lựa chọn không hợp lệ")

main()

    
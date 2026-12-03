import csv
from pathlib import Path


def doc_du_lieu(duong_dan_file):
    """Đọc danh sách sinh viên từ file CSV và kiểm tra tính hợp lệ của điểm."""
    file_path = Path(duong_dan_file)
    if not file_path.exists():
        raise FileNotFoundError(f"Khong tim thay tep du lieu: {file_path}")

    danh_sach = []
    with open(file_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for dong in reader:
            ma_sv = (dong.get("ma_sv") or "").strip()
            ho_ten = (dong.get("ho_ten") or "").strip()
            try:
                diem_python = float(dong["diem_python"])
                diem_csdl = float(dong["diem_cSDL"])
            except (KeyError, TypeError, ValueError):
                raise ValueError(f"Du lieu diem khong hop le cho sinh vien: {ma_sv or 'khong ro'}")

            if not (0.0 <= diem_python <= 10.0) or not (0.0 <= diem_csdl <= 10.0):
                raise ValueError(
                    f"Diem nam ngoai khoang [0, 10] o sinh vien {ma_sv}: "
                    f"Python={diem_python}, CSDL={diem_csdl}"
                )

            danh_sach.append({
                "ma_sv": ma_sv,
                "ho_ten": ho_ten,
                "diem_python": diem_python,
                "diem_csdl": diem_csdl,
            })

    return danh_sach


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Tính điểm trung bình: (Điểm Python + Điểm CSDL) / 2."""
    return round((diem_python + diem_csdl) / 2, 2)


def xep_loai(diem_tb):
    """Xếp loại học lực theo thang điểm 10."""
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


def tim_diem_cao_nhat(danh_sach_ket_qua):
    """Tìm sinh viên có điểm trung bình cao nhất."""
    if not danh_sach_ket_qua:
        return None
    return max(danh_sach_ket_qua, key=lambda sv: sv["diem_tb"])


def ghi_bao_cao(danh_sach_ket_qua, sv_cao_nhat, duong_dan_bao_cao):
    """Ghi báo cáo thống kê ra tệp kết quả."""
    bao_cao_path = Path(duong_dan_bao_cao)
    bao_cao_path.parent.mkdir(parents=True, exist_ok=True)

    tong_sv = len(danh_sach_ket_qua)
    diem_cao_nhat = sv_cao_nhat["diem_tb"] if sv_cao_nhat else 0.0

    with open(bao_cao_path, mode="w", encoding="utf-8") as f:
        f.write("BAO CAO KET QUA HOC TAP SINH VIEN\n")
        f.write("==================================\n")
        f.write(f"Tong so sinh vien: {tong_sv}\n")
        f.write(f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}\n")
        if sv_cao_nhat:
            f.write(
                f"Sinh vien dat ket qua cao nhat: {sv_cao_nhat['ma_sv']} - "
                f"{sv_cao_nhat['ho_ten']} ({sv_cao_nhat['diem_tb']:.2f}, {sv_cao_nhat['xep_loai']})\n"
            )


def main():
    base_dir = Path(__file__).resolve().parent.parent
    duong_dan_csv = base_dir / "data" / "sinhvien.csv"
    duong_dan_bao_cao = base_dir / "result" / "baocao.txt"

    try:
        danh_sach_sv = doc_du_lieu(duong_dan_csv)
    except (FileNotFoundError, ValueError) as e:
        print(f"Loi: {e}")
        return

    if not danh_sach_sv:
        print("Thong bao: Tep du lieu sinh vien rong.")
        return

    ket_qua = []
    print(f"{'Ma SV':<8} | {'Ho ten':<16} | {'Python':<6} | {'CSDL':<6} | {'DTB':<6} | {'Xep loai'}")
    print("-" * 68)

    for sv in danh_sach_sv:
        dtb = tinh_diem_trung_binh(sv["diem_python"], sv["diem_csdl"])
        loai = xep_loai(dtb)
        item = {**sv, "diem_tb": dtb, "xep_loai": loai}
        ket_qua.append(item)
        print(
            f"{sv['ma_sv']:<8} | {sv['ho_ten']:<16} | "
            f"{sv['diem_python']:<6.1f} | {sv['diem_csdl']:<6.1f} | "
            f"{dtb:<6.2f} | {loai}"
        )

    sv_cao_nhat = tim_diem_cao_nhat(ket_qua)
    print("\n--- SINH VIEN CO DIEM TRUNG BINH CAO NHAT ---")
    if sv_cao_nhat:
        print(
            f"{sv_cao_nhat['ma_sv']} - {sv_cao_nhat['ho_ten']} | "
            f"DTB: {sv_cao_nhat['diem_tb']:.2f} | Xep loai: {sv_cao_nhat['xep_loai']}"
        )

    ghi_bao_cao(ket_qua, sv_cao_nhat, duong_dan_bao_cao)
    print(f"\nDa luu bao cao tai: {duong_dan_bao_cao}")


if __name__ == "__main__":
    main()

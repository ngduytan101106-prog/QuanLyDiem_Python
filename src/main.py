import csv
from pathlib import Path

# Xác định thư mục gốc dự án để chạy được từ nhiều vị trí khác nhau.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "sinhvien.csv"
REPORT_FILE = PROJECT_ROOT / "result" / "baocao.txt"


def doc_du_lieu(duong_dan=DATA_FILE):
    """Đọc danh sách sinh viên từ CSV và kiểm tra dữ liệu điểm."""
    sinh_vien = []
    try:
        with open(duong_dan, "r", encoding="utf-8-sig", newline="") as tep:
            reader = csv.DictReader(tep)
            cot_can_co = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}
            if not reader.fieldnames or not cot_can_co.issubset(set(reader.fieldnames)):
                raise ValueError("Tệp CSV thiếu cột dữ liệu bắt buộc.")

            for so_dong, dong in enumerate(reader, start=2):
                try:
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_cSDL"])
                except (TypeError, ValueError):
                    raise ValueError(f"Điểm không hợp lệ tại dòng {so_dong}.")

                if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                    raise ValueError(f"Điểm phải nằm trong khoảng 0 đến 10 (dòng {so_dong}).")

                sinh_vien.append({
                    "ma_sv": dong["ma_sv"].strip(),
                    "ho_ten": dong["ho_ten"].strip(),
                    "diem_python": diem_python,
                    "diem_cSDL": diem_csdl,
                })
    except FileNotFoundError:
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {duong_dan}")

    return sinh_vien


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Tính điểm trung bình của hai môn."""
    return (float(diem_python) + float(diem_csdl)) / 2


def xep_loai(diem_trung_binh):
    """Xếp loại theo thang điểm quy định trong đề."""
    if diem_trung_binh >= 8.0:
        return "Giỏi"
    if diem_trung_binh >= 6.5:
        return "Khá"
    if diem_trung_binh >= 5.0:
        return "Trung bình"
    return "Yếu"


def tao_bao_cao(danh_sach):
    """Tạo nội dung báo cáo tổng hợp."""
    if not danh_sach:
        return "Không có dữ liệu sinh viên.\n"

    ket_qua = []
    for sv in danh_sach:
        dtb = tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        ket_qua.append((sv, dtb))

    diem_cao_nhat = max(dtb for _, dtb in ket_qua)
    sinh_vien_cao_nhat = [sv["ho_ten"] for sv, dtb in ket_qua if dtb == diem_cao_nhat]

    dong = [
        f"Tong so sinh vien: {len(danh_sach)}",
        f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}",
        "Sinh vien dat ket qua cao nhat: " + ", ".join(sinh_vien_cao_nhat),
    ]
    return "\n".join(dong) + "\n"


def main():
    try:
        danh_sach = doc_du_lieu()
    except (FileNotFoundError, ValueError) as loi:
        print(f"Lỗi dữ liệu: {loi}")
        return

    if not danh_sach:
        print("Tệp dữ liệu chưa có sinh viên.")
        return

    print("=" * 100)
    print(f"{'Mã SV':<10}{'Họ tên':<20}{'Điểm Python':>14}{'Điểm CSDL':>12}{'Điểm TB':>12}{'Xếp loại':>16}")
    print("-" * 100)

    bang_diem = []
    for sv in danh_sach:
        dtb = tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        loai = xep_loai(dtb)
        bang_diem.append((sv, dtb))
        print(f"{sv['ma_sv']:<10}{sv['ho_ten']:<20}{sv['diem_python']:>14.2f}{sv['diem_cSDL']:>12.2f}{dtb:>12.2f}{loai:>16}")

    diem_cao_nhat = max(dtb for _, dtb in bang_diem)
    print("-" * 100)
    print(f"Điểm trung bình cao nhất: {diem_cao_nhat:.2f}")
    print("Sinh viên đạt điểm cao nhất:")
    for sv, dtb in bang_diem:
        if dtb == diem_cao_nhat:
            print(f"- {sv['ma_sv']} - {sv['ho_ten']}")

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text(tao_bao_cao(danh_sach), encoding="utf-8")
    print(f"\nĐã lưu báo cáo tại: {REPORT_FILE.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()

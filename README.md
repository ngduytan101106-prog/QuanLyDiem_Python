# QuanLyDiem_Python

Ứng dụng Python đọc danh sách sinh viên từ tệp CSV, tính điểm trung bình hai môn, xếp loại và tìm sinh viên có điểm trung bình cao nhất.

## Yêu cầu môi trường
- Ubuntu/Linux hoặc WSL2
- Python 3

## Cấu trúc dự án
```text
QuanLyDiem_Python/
├── data/sinhvien.csv
├── src/main.py
├── tests/test_main.py
├── result/baocao.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Định dạng dữ liệu đầu vào
Tệp `data/sinhvien.csv` có dòng tiêu đề:
`ma_sv,ho_ten,diem_python,diem_cSDL`

Mỗi sinh viên gồm mã sinh viên, họ tên và điểm hai môn trong khoảng 0 đến 10.

## Cách chạy chương trình
Tại thư mục gốc dự án, chạy:
```bash
python3 src/main.py
```

Chương trình hiển thị bảng điểm, điểm trung bình, xếp loại và sinh viên có điểm trung bình cao nhất; đồng thời lưu báo cáo vào `result/baocao.txt`.

## Cách chạy kiểm thử
```bash
python3 -m unittest discover -s tests -v
```

## Quy tắc xếp loại
- Giỏi: từ 8,0 trở lên
- Khá: từ 6,5 đến dưới 8,0
- Trung bình: từ 5,0 đến dưới 6,5
- Yếu: dưới 5,0

## Thông tin tác giả
- Họ tên: [Điền họ tên]
- Mã sinh viên: [Điền mã sinh viên]
- Lớp: [Điền lớp]

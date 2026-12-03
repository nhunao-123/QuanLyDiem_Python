# QuanLyDiem_Python

Ứng dụng quản lý điểm học tập sinh viên bằng Python 3 trên môi trường Linux/Ubuntu, đọc dữ liệu từ tệp CSV, tính điểm trung bình, xếp loại, tìm sinh viên điểm cao nhất và xuất báo cáo thống kê.

## Yêu cầu môi trường
* Hệ điều hành: Linux / Ubuntu (hoặc WSL2)
* Ngôn ngữ: Python 3
* Quản lý phiên bản: Git và GitHub

## Cấu trúc thư mục dự án
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── result/
│   └── baocao.txt
├── README.md
├── LICENSE
└── .gitignore

## Định dạng dữ liệu đầu vào
Tệp `data/sinhvien.csv` sử dụng dấu phẩy phân tách với các cột:
`ma_sv,ho_ten,diem_python,diem_cSDL` (điểm nằm trong khoảng từ `0` đến `10`).

## Hướng dẫn chạy chương trình và kiểm thử
Chạy kiểm thử tự động:
python3 -m unittest discover -s tests

Chạy chương trình chính và xuất báo cáo:
python3 src/main.py

## Ví dụ kết quả
* Hiển thị bảng điểm và xếp loại học lực (`Gioi`, `Kha`, `Trung binh`, `Yeu`) trên terminal.
* Xuất báo cáo tổng số sinh viên, điểm trung bình cao nhất và sinh viên đạt kết quả cao nhất vào `result/baocao.txt`.

## Thông tin tác giả
* Họ và tên: Nguyễn Hữu Bảo
* Mã sinh viên: 2400260
* Trường: Đại học Công nghiệp Việt – Hung (VIU)

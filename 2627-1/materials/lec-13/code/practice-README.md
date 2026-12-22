# Thực hành 13 — Sắp xếp ngoài bộ nhớ và kết nối

Mã do học phần viết, chạy lại các thuật toán và ví dụ của ghi chú Bài 13 trên một đĩa mô phỏng có bộ đếm khối. Dữ kiện lấy từ Silberschatz và cộng sự (2019): mười hai bản ghi của Hình 15.4, hai quan hệ của Hình 15.8, bảng sinh viên và bảng đăng ký học (§15.5), các bài 15.1 và 15.3.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`copy`, `heapq`, `random`, `sys`).
- Không cần cài thêm gói, không cần mạng. Gói tự chứa: `dem_khoi.py` là bản chép lớp `Dia` của gói Bài 12, thêm phần đếm cho lần ghi.
- Đĩa là mô phỏng: chương trình đếm lần truyền và lần định vị theo mô hình chi phí của ghi chú, không đo thời gian thật.

## Bản đồ tệp

| Tệp | Nội dung |
|---|---|
| `dem_khoi.py` | Lớp `Dia`: khối đánh số, đếm lần truyền, lần định vị, lần ghi; `thoi_gian()` tính $b\,t_T+S\,t_S$ với $t_S=4$ ms, $t_T=0{,}1$ ms; `tao_tep`, `doc_tep` |
| `sap_xep_ngoai.py` | Sắp xếp–trộn ngoài bộ nhớ có tham số $b_b$; chọn thay thế |
| `ket_noi.py` | Kết nối vòng lặp lồng, theo khối, dùng chỉ mục, trộn, băm, băm lai |
| `chi_phi.py` | Công thức chi phí của Định lý 13.10, Mệnh đề 13.13, 13.22, 13.26, 13.28, 13.32, 13.35 và phân hoạch đệ quy |
| `check_practice.py` | Kiểm tra tự chạy: tái tạo mọi con số và mọi vết của ghi chú, các Bài tập 13.1, 13.2, 13.3, 13.5 và bài 15.3 của sách |

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| SẮP-XẾP-NGOÀI, TẠO-ĐOẠN | `sap_xep_ngoai`, `tao_doan` | `sap_xep_ngoai.py` |
| MỘT-LƯỢT-TRỘN, TRỘN-NHIỀU-ĐƯỜNG, ĐỌC-LÔ | `mot_luot_tron`, `tron_nhieu_duong`, `doc_lo` | `sap_xep_ngoai.py` |
| CHỌN-THAY-THẾ | `chon_thay_the` | `sap_xep_ngoai.py` |
| VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | `heapq.heapify`, `heapq.heappop`, `heapq.heappush` | thư viện chuẩn |
| VÒNG-LẶP-LỒNG | `vong_lap_long` | `ket_noi.py` |
| KẾT-NỐI-THEO-KHỐI, NẠP-NHÓM, GHÉP-KHỐI | `ket_noi_theo_khoi`, `nap_nhom`, `ghep_khoi` | `ket_noi.py` |
| KẾT-NỐI-DÙNG-CHỈ-MỤC | `ket_noi_dung_chi_muc` | `ket_noi.py` |
| KẾT-NỐI-TRỘN, LẤY-NHÓM | `ket_noi_tron`, `lay_nhom` | `ket_noi.py` |
| KẾT-NỐI-BĂM, PHÂN-HOẠCH, DỰNG, DÒ | `ket_noi_bam`, `phan_hoach`, `dung`, `do` | `ket_noi.py` |
| PHÂN-HOẠCH-LAI | `phan_hoach_lai`, `ket_noi_bam_lai` | `ket_noi.py` |

## Quy ước

- Mỗi khối là một danh sách bản ghi; tệp là danh sách số hiệu khối. Mỗi lần ghi khối là một lần truyền, như một lần đọc; đọc hay ghi ở khối liền sau vị trí đầu đọc không tốn định vị.
- Khóa sắp xếp của mười hai bản ghi Hình 15.4 là cặp (chữ cái, số), so theo chữ cái trước.
- Thuộc tính kết nối là thành phần đầu của mỗi bản ghi; bản ghi ghép nối $t_r$ với $t_s$ bỏ thành phần đầu.
- Chỉ mục trên $s$ là từ điển Python, thay cho B+-Tree hay chỉ mục băm; thời gian một lần tra $c_s$ truyền vào dưới dạng tham số.
- Bảng băm của bước dựng là từ điển Python; hàm băm của nó khác hàm phân hoạch $h$.
- Kết nối băm trong mô phỏng dùng $b_b=1$: mỗi phân hoạch có một vùng khối liền nhau riêng, mỗi lần ghi một khối ra tốn một lần định vị, và bước dựng, dò đọc mỗi phân hoạch với một lần định vị; công thức của `chi_phi.py` dùng $b_b$ tùy ý.
- Khi số khối của một đoạn không chia hết cho $b_b$, lô cuối của đoạn ngắn hơn và mô phỏng đếm nhiều lần định vị hơn công thức của Mệnh đề 13.13; bảng của Ví dụ 13.7 ghi số đếm cho $b_b=2,4,6,8$.
- Lượt cuối của sắp xếp không ghi kết quả ra đĩa, như mọi công thức chi phí của ghi chú.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-13/code`:

```bash
python3 check_practice.py          # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q       # chỉ in dòng kết luận
python3 sap_xep_ngoai.py           # vết sắp xếp và chọn thay thế trên mười hai bản ghi của Hình 15.4
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục của ghi chú rồi dòng `Mọi phép kiểm của Bài 13 đều đạt.` Các số được kiểm:

- Mục 1: $41\,000$ ms; vòng lặp lồng $220\,410$, $141\,640$, $58$ ms; Bài tập 13.1.
- Mục 2: Hình 15.4 có 4 đoạn, 2 lượt, 60 lần truyền, 44 lần định vị; bảng đăng ký học $M=3$: $6\,800$, $6\,268$, $25\,752$ ms; $M=25$: $1\,200$, $432$, $1\,848$ ms (mô phỏng và công thức); Bài tập 13.2.
- Mục 3: bảng $b_b$ của Ví dụ 13.7 (công thức cho $b_b=1,5$, số đếm $642$, $350$, $388$, $412$ cho $b_b=2,4,6,8$); chọn thay thế cho đoạn dài 6, 4, 2; đầu vào tăng dần cho 1 đoạn, giảm dần cho 4 đoạn; Bài tập 13.3 (7, 3, 2); khoảng 67 đoạn, 7 lượt, $6\,000$ lần truyền khi đoạn dài trung bình $2M$ với $M=3$.
- Mục 4: Hình 15.8 với $M=4$: 10 lần truyền, 4 lần định vị, 5 bản ghi kết quả; Ví dụ 13.10.
- Mục 5: Ví dụ 13.11–13.17 (dùng chỉ mục $123\,410$ và $61\,910$ ms; trộn thẳng vào kết nối $1\,500$ lần truyền, $540$ lần định vị, $2\,310$ ms); Bài tập 13.5 ($1\,100$ lần truyền).
- Mục 6: Bảng 1, Ví dụ 13.18, bài 15.3 của sách với $M=30$.

## Phép kiểm ngẫu nhiên

Mệnh đề 13.15 (a), (b) được kiểm trên 200 dãy ngẫu nhiên: mọi đoạn của chọn thay thế đã sắp, mọi đoạn trừ đoạn cuối có ít nhất $m$ bản ghi, các đoạn chứa đúng các bản ghi đầu vào. Sắp xếp bảng đăng ký học được kiểm bằng cách so kết quả với `sorted`.

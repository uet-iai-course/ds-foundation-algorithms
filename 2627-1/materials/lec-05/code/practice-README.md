# Thực hành 05 — Shingle, Jaccard và chữ ký MinHash

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 05. Dữ liệu lấy từ Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (MMDS), Chương 3: bốn tập đặc trưng (Hình 3.2), hai câu “touch down” và “touchdown” (Ví dụ 3.4), câu tin về Sudzo (Ví dụ 3.5), ma trận sáu hàng (Hình 3.6); chuỗi `abcdabd`, chuỗi có ký tự xuống dòng và tám hàng chia hai nhóm do ghi chú dựng.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`collections`, `fractions`, `itertools`, `math`, `random`, `re`, `sys`, `zlib`).
- Không cần cài thêm gói, không cần mạng. Gói tự chứa: bảy hàm MapReduce trong `mapreduce_chu_ky.py` chép nguyên văn từ gói Bài 02.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | Bốn tập đặc trưng, ma trận đặc trưng, biểu diễn theo hàng, các hoán vị và hàm băm hàng của ghi chú; ba tập trên tám hàng; ma trận Hình 3.6; các câu của Ví dụ 05.5, 05.19 | mọi mục |
| `bo_dem.py` | Bộ đếm `BoDem` và các đối tượng đếm: `ChuoiDem` (cắt cửa sổ, ký tự đọc), `TapDem` (kiểm tra thuộc tập), `SoDem` (phép so), `dem_ham` (số lần gọi hàm băm) | Mục 2, 4, 5 |
| `shingle.py` | Tạo tập shingle, chuẩn hóa khoảng trắng, tạo tập mã; Jaccard bằng phân số; Jaccard của đa tập, shingle theo từ dừng | Mục 1, 2, 3, Đọc thêm |
| `minhash.py` | MinHash, chữ ký theo hoán vị, ước lượng Jaccard; đếm trên mọi hoán vị; phân phối chính xác của ước lượng | Mục 4 |
| `quet_hang.py` | Cập nhật hàng, tính chữ ký bằng quét hàng, chữ ký theo nhóm hàng, ước lượng bỏ tọa độ vô cực; $\mathrm{SIG}$ theo định nghĩa, vết từng lượt, kiểm tra song ánh; chữ ký chia nhóm theo giá trị băm và kỳ vọng của ước lượng trên mọi song ánh | Mục 5 |
| `mapreduce_chu_ky.py` | Mô phỏng MapReduce của Bài 02; các hàm Map, Reduce cho chữ ký khi ma trận chia theo hàng; đếm cặp trung gian | Mục 5.2, Bài tập 05.17, 05.22 |
| `check_practice.py` | Kiểm tra tự chạy: tái tạo mọi con số, bảng và vết của ghi chú, các Bài tập 05.1–05.6, câu hỏi tự kiểm tra, tình huống và các bài của tệp bài tập, kể cả hai bài thực hành 05.21, 05.22 | mọi mục |

Mười hàm của các khối mã trong ghi chú (`tao_tap_shingle`, `chuan_hoa_khoang_trang`, `tao_tap_ma`, `minhash`, `chu_ky_hoan_vi`, `uoc_luong_jaccard`, `cap_nhat_hang`, `tinh_chu_ky`, `tinh_chu_ky_theo_nhom`, `uoc_luong_bo_vo_cuc`) được chép nguyên văn; các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| TẠO-TẬP-SHINGLE (Thuật toán 05.5) | `tao_tap_shingle` | `shingle.py` |
| CHUẨN-HÓA-KHOẢNG-TRẮNG, TẠO-TẬP-MÃ (Thuật toán 05.8) | `chuan_hoa_khoang_trang`, `tao_tap_ma` | `shingle.py` |
| MINHASH, CHỮ-KÝ-HOÁN-VỊ, ƯỚC-LƯỢNG-JACCARD (Thuật toán 05.14) | `minhash`, `chu_ky_hoan_vi`, `uoc_luong_jaccard` | `minhash.py` |
| CẬP-NHẬT-HÀNG, TÍNH-CHỮ-KÝ (Thuật toán 05.23) | `cap_nhat_hang`, `tinh_chu_ky` | `quet_hang.py` |
| TÍNH-CHỮ-KÝ-THEO-NHÓM, ƯỚC-LƯỢNG-BỎ-VÔ-CỰC (Thuật toán 05.29) | `tinh_chu_ky_theo_nhom`, `uoc_luong_bo_vo_cuc` | `quet_hang.py` |

## Quy ước

- Mã hàng $r$ đếm từ 0. Cột (tập) và tọa độ của chữ ký đếm từ 0 trong mã: cột $c$ của ghi chú là cột `c - 1`, nhóm $i$ là nhóm `i - 1`.
- Biểu diễn theo hàng là danh sách các cặp `(r, K)`, `K` là danh sách cột có ô 1 ở hàng `r`; `hang_bon_tap()` trả `[(0, [0, 3]), (1, [2]), (2, [1, 3]), (3, [0, 2, 3]), (4, [2])]`.
- Hoán vị là danh sách phần tử; hàm băm hàng là hàm Python nhận `r`; `math.inf` đóng vai $+\infty$.
- `jaccard` và `uoc_luong_phan_so` trả `Fraction` để so đúng với số của ghi chú; `uoc_luong_jaccard` và `uoc_luong_bo_vo_cuc` của ghi chú trả số thực. `uoc_luong_bo_vo_cuc` trả `None` khi không tọa độ nào có giá trị hữu hạn.
- Bộ đếm theo mô hình chi phí của ghi chú. Các bản `..._co_dem` chạy đúng hàm của ghi chú trên dữ liệu bọc bộ đếm, nên thân hàm không đổi: `tao_tap_shingle_co_dem` đếm cửa sổ và ký tự đọc, `chu_ky_hoan_vi_co_dem` đếm phép kiểm tra thuộc tập, `tinh_chu_ky_co_dem` và `tinh_chu_ky_theo_nhom_co_dem` đếm ô khởi tạo, phép băm và phép so của bước giữ giá trị nhỏ hơn.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-05/code`:

```bash
python3 check_practice.py      # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q   # chỉ in dòng kết luận
python3 shingle.py             # Ví dụ 05.1, 05.4, 05.5, 05.6; tài liệu 50 000 ký tự
python3 minhash.py             # Ví dụ 05.11, 05.12; phương sai với hai hoán vị độc lập
python3 quet_hang.py           # Ví dụ 05.14, 05.15, 05.17
python3 mapreduce_chu_ky.py    # chữ ký của bốn tập bằng MapReduce, có và không Combine
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 05 đều đạt.` Các số được kiểm:

- Tiên quyết: Jaccard $1/3$; $499\,999\,500\,000$ cặp, khoảng $5{,}79$ ngày; $\operatorname{Var}(I)=2/9$.
- Mục 1: Ví dụ 05.1 cho $4/5$, $0$, $3/7$, $1/4$; Ví dụ 05.2 với $n=256$: $5\cdot10^{16}$ phép so (khoảng 579 ngày) và $1{,}28\cdot10^{14}$ phép so (khoảng $1{,}48$ ngày), $1\,024$ byte mỗi chữ ký; $49\,995\,000$ cặp và tỷ số $19{,}96$ của câu hỏi tự kiểm tra.
- Mục 2: $w=6$ và năm shingle; Ví dụ 05.3; Mệnh đề 05.4 trên 3 000 chuỗi ngẫu nhiên, kể cả cận cho hai phép thay và cho phép chèn một ký tự; bảng của Ví dụ 05.4 với 6 lượt cắt và 12 ký tự đọc; $49\,992$ lượt và $449\,928$ ký tự; Bài tập 05.1; Jaccard $4/7$ khi chèn một ký tự.
- Mục 3: chuẩn hóa nâng Jaccard từ $1/3$ lên $1$; Ví dụ 05.5 cho $0$ và $1/41\approx0{,}024$; Nhận xét 05.7; Ví dụ 05.6 cho $\{1,6,8\}$ và $\{1,6,10,11,12\}$; Ví dụ 05.7; Mệnh đề 05.9 (a) trên 500 cặp tập, (b) bằng cách đếm trên mọi hàm $g$; $1{,}16$ cặp trùng mã; $199\,968$ byte; Bài tập 05.2; câu hỏi tự kiểm tra, kể cả $m\approx92\,682$.
- Mục 4: Jaccard sáu cặp; ma trận đặc trưng, $L=9$; Ví dụ 05.9–05.11 với 15 phép kiểm tra thuộc tập; phép đếm $10\cdot4\cdot2=80$ của Ví dụ 05.12; Bổ đề 05.15 và Định lý 05.16 trên mọi cặp tập con của vũ trụ năm phần tử, 120 hoán vị; số hoán vị trùng $0, 30, 80, 0, 40, 24$; kỳ vọng và phương sai chính xác của ước lượng với $n=1,2,3,5$; Ví dụ 05.13 với $n=256$ ($1/1\,152$, $0{,}029$, cận $1/32$); Bài tập 05.3, 05.4 ($556$ và $625$); $2^{42}$ byte cho 256 hoán vị tường minh.
- Mục 5: Ví dụ 05.14; vết của Ví dụ 05.15 và $\mathrm{SIG}$; 18 phép so; Mệnh đề 05.24 và Hệ quả 05.25 trên 300 ma trận ngẫu nhiên, mọi thứ tự hàng và cách chia hai khối; khởi tạo bằng 0 cho ước lượng 1; 36 và 56 thao tác của Ví dụ 05.16; Mệnh đề 05.27 với $R\le30$ và $R=2^8$; Nhận xét 05.28 ($13/20$, $7/20$); số nguyên tố $p$ của Spark; chi phí với $n=256$; Ví dụ 05.17; Mệnh đề 05.30 (b), (c); bảng kỳ vọng $1/3$, $1/6$, $1/2$ khi chia nhóm theo mã hàng; Mệnh đề 05.31 bằng vét cạn $8!$ song ánh ($1/2$, $1/5$, $1/2$) và $6!$ song ánh trên tập ngẫu nhiên; Bài tập 05.5, 05.6; câu hỏi tự kiểm tra (74 và 54 thao tác, $\alpha\in\{1,5\}$, chữ ký $(\infty,6)$).
- Đọc thêm: Ví dụ 05.18 và Ví dụ 05.19 (chín shingle theo từ dừng).
- Tình huống 05.1 ($1\,024$ byte, cận $0{,}031$, $1/195$), Tình huống 05.2 và câu hỏi ôn cuối chương.
- Tệp bài tập: Bài tập 05.7, 05.9, 05.12–05.15, 05.17 và 05.20 (cặp $S=\{0,4,5\}$, $T=\{0,6\}$: trung bình hai nửa $1/2>1/4$); hai bài thực hành 05.21 ($\mathrm{SIG}$ của Hình 3.6, bộ đếm `băm: 18, phép so: 27, khởi tạo: 12`, `đọc ô: 24`, tổng 57 và 81 thao tác) và 05.22 (cùng $\mathrm{SIG}$ với Ví dụ 05.15; 18 cặp trung gian không Combine, 14 cặp với Combine, 14 cặp với Map theo khối).

## Nhiệm vụ thực hành

Hai bài thực hành của tệp bài tập Bài 05 chạy gói này từ thư mục `code`:

1. Bài tập 05.21: chữ ký của ma trận Hình 3.6 bằng `bieu_dien_theo_hang`, `tinh_chu_ky_co_dem` và `hang_tu_ma_tran_co_dem`; so ma trận $\mathrm{SIG}$ với Bài tập 05.14(a) và các số đếm với Mệnh đề 05.26.
2. Bài tập 05.22: chữ ký của bốn tập đặc trưng bằng `cong_viec_mapreduce` với `map_theo_hang` hoặc `map_chu_ky` và `reduce_min`; đếm số cặp trung gian bằng `so_cap_trung_gian` khi có và khi không có Combine.

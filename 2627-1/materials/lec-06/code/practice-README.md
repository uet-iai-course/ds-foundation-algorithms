# Thực hành 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 06. Dữ liệu lấy từ Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (MMDS), Chương 3: bốn tập đặc trưng (Hình 3.2), năm cột chữ ký (Hình 3.7), hai véc-tơ $(3,4,5,6)$, $(4,3,2,1)$ và ba pháp tuyến (§3.7.3), ba điểm của Bài 3.7.5; bốn hàng chữ ký và bảng mười sáu hàm do ghi chú dựng.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`ast`, `collections`, `fractions`, `inspect`, `itertools`, `math`, `random`, `re`, `sys`).
- Không cần cài thêm gói, không cần mạng. Gói tự chứa: ba hàm `cap_nhat_hang`, `tinh_chu_ky`, `minhash` trong `du_lieu.py` chép nguyên văn từ gói Bài 05.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | Bốn tập đặc trưng, bốn hàm băm hàng và chữ ký bốn hàng tính lại bằng TÍNH-CHỮ-KÝ; năm cột của khối ba hàng; hai véc-tơ, ba pháp tuyến, ba điểm; bảng trùng của mười sáu hàm | mọi mục |
| `bo_dem.py` | Bộ đếm `BoDem` và các đối tượng đếm: `HangDem` (ô chữ ký được đọc), `TapDem` (lần tính Jaccard), `SoDem` (phép nhân, phép cộng), `dem_ham` (lần tính một hàm của họ) | Mục 2, 4, 5 |
| `phan_dai.py` | Phân dải và xác minh; Jaccard bằng phân số; $P_{b,r}(s)$ và xác suất bỏ sót; vết từng lượt chèn; bản có bộ đếm; hai biến thể sai của bảng thùng (bỏ chỉ số dải, chỉ so mã băm) | Mục 2 |
| `chon_tham_so.py` | Ngưỡng một nửa, chọn số dải, đường xác suất; xấp xỉ $(1/b)^{1/r}$; bảng chạy tay; lựa chọn theo xấp xỉ và lựa chọn chỉ xét $s_{1/2}\le t$; $\mathbb E[K]$, $\mathbb E[Q]$ | Mục 3 |
| `ho_nhay_cam.py` | Tạo ứng viên theo họ, hai phép ghép; các độ đo $L_q$, góc, Hamming, Jaccard; họ MinHash rút từ hoán vị; họ rút lần lượt từ một danh sách hàm; hai thứ tự ghép trên bảng 0/1; bộ tham số sau ghép; khoảng cách chỉnh sửa và dãy con chung dài nhất | Mục 4, Đọc thêm |
| `ba_ho.py` | Họ chọn tọa độ, chữ ký dấu, ước lượng góc, họ chiếu có dịch; bản đếm phép nhân; pháp tuyến tọa độ $\pm1$ và tích vô hướng chỉ cộng, trừ; xác suất chung thùng chính xác theo độ dịch; xác suất chung thùng trong mặt phẳng bằng tích phân số | Mục 5, Tình huống 06.3 |
| `mo_phong.py` | Tần suất trên nhiều lần rút ngẫu nhiên đặt cạnh xác suất của ghi chú: $P_{2,2}(2/3)$, xác suất cùng dấu, chung thùng với $\rho=a/2$ và $\rho=2a$, họ chọn tọa độ ghép đồng thời bậc 2 | Mục 2, 4, 5 |
| `check_practice.py` | Kiểm tra tự chạy: so thân hàm với khối mã của ghi chú, tái tạo mọi con số, bảng và vết của ghi chú, các bài tập cuối mục, câu hỏi tự kiểm tra, tình huống, câu hỏi ôn cuối chương và các bài có số của tệp bài tập | mọi mục |

Mười bảy hàm của mười khối mã trong ghi chú được chép nguyên văn: `khoa_dai`, `lap_thung`, `phat_cap`, `xac_minh`, `phan_dai_va_xac_minh` (Mục 2.2); `nguong_mot_nua`, `chon_so_dai`, `duong_xac_suat` (Mục 3.2); `rut_ham`, `khoa_ho`, `tao_ung_vien_theo_ho`, `ghep_dong_thoi`, `ghep_it_nhat_mot` (Mục 4.3); `ho_chon_toa_do` (Mục 5.1); `chu_ky_dau`, `uoc_luong_goc` (Mục 5.2); `ho_chieu_co_dich` (Mục 5.3). Các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| PHÂN-DẢI-VÀ-XÁC-MINH, KHÓA-DẢI, LẬP-THÙNG, PHÁT-CẶP, XÁC-MINH (Thuật toán 06.6) | `phan_dai_va_xac_minh`, `khoa_dai`, `lap_thung`, `phat_cap`, `xac_minh` | `phan_dai.py` |
| CHỌN-SỐ-DẢI, NGƯỠNG-MỘT-NỬA (Thuật toán 06.13) | `chon_so_dai`, `nguong_mot_nua` | `chon_tham_so.py` |
| TẠO-ỨNG-VIÊN-THEO-HỌ, RÚT-HÀM, KHÓA-HỌ (Thuật toán 06.23) | `tao_ung_vien_theo_ho`, `rut_ham`, `khoa_ho` | `ho_nhay_cam.py` |
| CHỮ-KÝ-DẤU, ƯỚC-LƯỢNG-GÓC (Thuật toán 06.31) | `chu_ky_dau`, `uoc_luong_goc` | `ba_ho.py` |

## Quy ước

- Hàng chữ ký, cột (tập hay điểm) và dải đếm từ 0 trong mã: cột $c$ của ghi chú là cột `c - 1`, nên cặp `(0, 3)` của mã là cặp $(1,4)$ của ghi chú. Vết của `vet_lap_thung` in dải và cột theo cách đếm của ghi chú.
- Ma trận chữ ký là danh sách $n$ hàng, mỗi hàng $C$ giá trị; khóa dải là `(j, z)` với `z` là `tuple`.
- Một họ hàm băm được truyền vào `tao_ung_vien_theo_ho` dưới dạng hàm `rut()` không đối số; mỗi lần gọi trả một hàm mới của họ. Với hàm rút nhận tham số, bọc bằng `lambda`, chẳng hạn `lambda: ho_chon_toa_do(5, rng)` hay `lambda: ho_chieu_co_dich(1.0, 2, rng)`.
- `jaccard`, `d_jaccard`, `xac_suat_thanh_ung_vien` và `ky_vong_K_Q` nhận `Fraction` và trả phân số đúng, để so với các phân số của ghi chú.
- Bộ đếm theo mô hình chi phí của ghi chú. Các bản `..._co_dem` chạy đúng hàm của ghi chú trên dữ liệu bọc bộ đếm, nên thân hàm không đổi: `phan_dai_va_xac_minh_co_dem` đếm ô chữ ký được đọc, lượt chèn thùng (số ô đọc chia $r$), lượt phát cặp và lần tính Jaccard; `tao_ung_vien_theo_ho_co_dem` đếm lần tính hàm; `chu_ky_dau_co_dem` đếm phép nhân và phép cộng (hàm `sum` cộng từ số 0 khởi đầu, nên mỗi tích vô hướng tính $D$ phép cộng).
- Mô phỏng dùng hạt giống cố định; `check_practice.py` chấp nhận tần suất lệch khỏi xác suất không quá năm độ lệch chuẩn.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-06/code`:

```bash
python3 check_practice.py      # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q   # chỉ in dòng kết luận
python3 phan_dai.py            # vết Ví dụ 06.4; số đếm với (b, r) = (2, 2) và (4, 1)
python3 chon_tham_so.py        # Ví dụ 06.7, 06.8, 06.9
python3 ho_nhay_cam.py         # Ví dụ 06.10, 06.11, 06.13, 06.17
python3 ba_ho.py               # Ví dụ 06.15, 06.16; 16 pháp tuyến ±1; Định lý 06.34
python3 mo_phong.py            # tần suất so với xác suất
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 06 đều đạt.` Các số được kiểm:

- Khối mã: 17 hàm của mười khối `python fold` trong `../lecture-note.md` trùng thân với gói; ba hàm chép từ gói Bài 05 trùng thân với gói đó.
- Mở đầu, tiên quyết: $499\,999\,500\,000$ cặp; câu hỏi ôn nhanh $2/3$, $5$, $1$.
- Mục 1: $1{,}28\cdot10^{14}$ phép so, $1{,}48$ ngày; Ví dụ 06.1 (sáu Jaccard, $R_{1/2}=\{(1,4)\}$, hai hàng chữ ký, $\widehat s=1$); Ví dụ 06.2 ($40$, $9{,}274$, $5{,}477$, $0{,}7875$, $38{,}05^\circ$, $6$, $10$); câu hỏi tự kiểm tra.
- Mục 2: $0{,}32768$, $0{,}00243$, tỷ số $134{,}8$; Mệnh đề 06.4 và Định lý 06.8 bằng vét cạn trên mọi cặp hoán vị của vũ trụ năm phần tử; Ví dụ 06.3; chữ ký và vết của Ví dụ 06.4 ($Q=K=1$); Ví dụ 06.5 ($0{,}000356$, $2\,809$); Ví dụ 06.6 (8 lượt chèn, 16 ô đọc, một lần tính Jaccard); Bài tập 06.1 ($Q=8$, $K=4$), 06.2; câu hỏi tự kiểm tra (bỏ chỉ số dải, va chạm mã băm, $3{,}56$ cặp).
- Mục 3: Ví dụ 06.7; Mệnh đề 06.12 với mọi $b,r\le30$; Ví dụ 06.8 (bảng sáu ước, $(4,3)$; xấp xỉ chọn $(6,2)$); Ví dụ 06.9 ($2\,369/1\,800$, $1{,}1007$, $29/5$, $3{,}0641$); kho một triệu tài liệu ($1{,}9998\cdot10^{-4}$, $10^8$ ứng viên giả, $2{,}8$ giờ); Nhận xét 06.15 ($\widehat s=1/2$ so với $s=1/4$); Bài tập 06.3, 06.4; câu hỏi tự kiểm tra.
- Mục 4: Ví dụ 06.10, 06.11; Mệnh đề 06.17 bằng vét cạn; Ví dụ 06.12 (chạy tay TẠO-ỨNG-VIÊN-THEO-HỌ trên bốn véc-tơ bit: $Q=K=4$, $\widehat R=\{(1,3),(1,4)\}$); Ví dụ 06.13 (quyết định của hai thứ tự ghép, bảng tám số); Nhận xét 06.25 (TẠO-ỨNG-VIÊN-THEO-HỌ với bốn hàng MinHash cho cùng kết quả với PHÂN-DẢI-VÀ-XÁC-MINH; $0{,}9991285$, $4{,}1\cdot10^{-7}$); Bài tập 06.5, 06.6; câu hỏi tự kiểm tra.
- Mục 5: Ví dụ 06.14 và Mệnh đề 06.28 trên mọi cặp véc-tơ 5 bit; Ví dụ 06.15 (chữ ký $(+,+,-)$, $(+,-,+)$, $120^\circ$, 12 phép nhân); Ví dụ 06.16; Bổ đề 06.33 tính chính xác theo độ dịch; Định lý 06.34 bằng tích phân theo góc; Bài tập 06.7–06.10; câu hỏi tự kiểm tra.
- Đọc thêm: Ví dụ 06.17 và Mệnh đề 06.38 trên 300 cặp chuỗi ngẫu nhiên.
- Tình huống 06.1, 06.2, 06.3 ($45^\circ$ với 16 pháp tuyến $\pm1$) và câu hỏi ôn cuối chương.
- Tệp bài tập: Bài tập 06.12, 06.15–06.17, 06.19, 06.20, 06.25, 06.28, 06.29 và hai bài thực hành 06.30 (bảng in ra, $(10,3)$, $(20,6)$, $(50,5)$), 06.31 (ba chữ ký, hai vị trí đổi mỗi chữ ký khi $\operatorname{sign}(0)=-1$).
- Mô phỏng: năm cặp tần suất và xác suất.

## Nhiệm vụ thực hành

Hai bài thực hành của tệp bài tập Bài 06 chạy gói này từ thư mục `code`:

1. Bài tập 06.30 (MMDS Bài 3.4.1 và 3.4.2): với ba cấu hình $(r,b)=(3,10)$, $(6,20)$, $(5,50)$, tính lại bảng $P_{b,r}(s)$ của Bài tập 06.15 bằng `duong_xac_suat`, hai cột $s_{1/2}$ và $(1/b)^{1/r}$ của Bài tập 06.16 bằng `nguong_mot_nua` và `xap_xi_nguong`, rồi chạy `chon_so_dai(b * r, xap_xi_nguong(b, r))`. Lời gọi cuối trả lại đúng cấu hình ban đầu: $(10,3)$, $(20,6)$, $(50,5)$.
2. Bài tập 06.31 (MMDS Bài 3.7.3): tính ba chữ ký dấu với mười sáu pháp tuyến $\pm1$ bằng `phap_tuyen_pm1(4)`, `chu_ky_dau` và `uoc_luong_goc` (góc ước lượng $67{,}5^\circ$, $112{,}5^\circ$, $157{,}5^\circ$), rồi đổi quy ước thành $\operatorname{sign}(0)=-1$. Mỗi chữ ký đổi đúng hai vị trí, số vị trí khác dấu của mỗi cặp và ba góc ước lượng không đổi.

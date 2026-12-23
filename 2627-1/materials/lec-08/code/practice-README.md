# Thực hành 08 — Dòng dữ liệu: lấy mẫu theo khóa và bộ lọc Bloom

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 08: thuật toán dòng một lượt, mẫu theo khóa, ngưỡng giảm dần dưới ngân sách, lấy mẫu hồ chứa, bộ lọc Bloom, xác suất dương giả, chọn số hàm băm và định cỡ mảng bit. Dữ liệu là các ví dụ nhỏ của ghi chú (dòng tám số, năm bộ của An, Bình, Chi, dòng bảy phần tử, mảng 11 bit với $S=\{25,159,585\}$) và bài toán lọc thư $n=8\cdot10^9$ bit, $m=10^9$ địa chỉ, chỉ dùng trong các công thức.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`ast`, `collections`, `contextlib`, `fractions`, `inspect`, `itertools`, `math`, `random`, `re`).
- Không cần cài thêm gói, không cần mạng.
- Chi phí là số đếm theo mô hình của ghi chú (phép băm, phép ghi, phép đọc bit, phép rút), không phải thời gian đo trên máy.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | dòng tám số của Ví dụ 08.1; năm bộ và mã An 7, Bình 4, Chi 1; dòng `a x c y z k c`; tập 11 bit và dòng truy vấn 118, 29, 159 | mọi mục |
| `bo_dem.py` | bộ đếm `BoDem`; `ham_dem` (phép băm), `MangDem` (đọc bit, ghi bit), `BoSinhDem` (phép rút) | Mục 2–4 |
| `mo_hinh_dong.py` | KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI, GIÁ-TRỊ-LỚN-NHẤT; vết hai hàng $M$, $T$; bộ đệm vòng 24 ô; phương sai của Bài tập 08.1 | Mục 1 |
| `lay_mau_theo_khoa.py` | TRÍCH-KHÓA, SO-NGƯỠNG, LẤY-MẪU-THEO-KHÓA, họ `h_omega`; lấy mẫu từng bộ; số đếm kỳ vọng của Mệnh đề 08.6 bằng liệt kê; bảng nhãn của Ví dụ 08.5; bản có bộ đếm | Mục 1.4, 2 |
| `nguong_giam_dan.py` | HẠ-NGƯỠNG, LẤY-MẪU-NGƯỠNG-GIẢM; vết từng bộ; xác suất có mặt theo thứ tự giá trị băm; bản có bộ đếm | Mục 3.1 |
| `ho_chua.py` | NẠP-HỒ, RÚT-VỊ-TRÍ, HỒ-CHỨA, `BoSinhCoDinh`; vết Ví dụ 08.10; liệt kê mọi dãy số rút; số lần ghi kỳ vọng và hai cận; bản có bộ đếm; mô phỏng có hạt giống | Mục 3.2–3.4 |
| `bloom.py` | BĂM-K, ĐẶT-BIT, XÂY-BLOOM, ĐỌC-BIT, KIỂM-TRA-BLOOM, `h1_le`, `h2_chan`; mảng sau từng khóa; gỡ khóa bằng cách xóa bit; bản có bộ đếm | Mục 4.3, 4.4 |
| `chon_k.py` | `p_xap_xi`, CHỌN-K, ĐỊNH-CỠ-BLOOM; mật độ $q$; cận trên của Mệnh đề 08.27(c); $p_{FP}$ đúng bằng quy hoạch động và bằng liệt kê; mô phỏng có hạt giống | Mục 4.4, 5 |
| `check_practice.py` | kiểm tra tự chạy: so thân hàm với khối mã của ghi chú, chạy lại các khối mã, tái tạo mọi con số, bảng và vết của ghi chú, các bài tập cuối mục, câu hỏi tự kiểm tra, tình huống, câu hỏi ôn cuối chương và ba bài thực hành của tệp bài tập | mọi mục |

Hai mươi ba hàm và lớp `BoSinhCoDinh` của bảy khối mã trong ghi chú được chép nguyên văn: `khoi_tao`, `cap_nhat`, `tra_loi`, `gia_tri_lon_nhat` (Mục 1.2); `trich_khoa`, `so_nguong`, `lay_mau_theo_khoa`, `h_omega` (Mục 2.3); `ha_nguong`, `lay_mau_nguong_giam` (Mục 3.1); `nap_ho`, `rut_vi_tri`, `ho_chua`, `BoSinhCoDinh` (Mục 3.3); `bam_k`, `dat_bit`, `xay_bloom`, `doc_bit`, `kiem_tra_bloom`, `h1_le`, `h2_chan` (Mục 4.3); `p_xap_xi`, `chon_k`, `dinh_co_bloom` (Mục 5.3). Các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT, KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI (Thuật toán 08.2) | `gia_tri_lon_nhat`, `khoi_tao`, `cap_nhat`, `tra_loi` | `mo_hinh_dong.py` |
| LẤY-MẪU-THEO-KHÓA, TRÍCH-KHÓA, SO-NGƯỠNG (Thuật toán 08.9) | `lay_mau_theo_khoa`, `trich_khoa`, `so_nguong` | `lay_mau_theo_khoa.py` |
| lấy mẫu từng bộ (Mục 1.4, Mệnh đề 08.6) | `lay_mau_tung_bo` | `lay_mau_theo_khoa.py` |
| LẤY-MẪU-NGƯỠNG-GIẢM, HẠ-NGƯỠNG (Thuật toán 08.13) | `lay_mau_nguong_giam`, `ha_nguong` | `nguong_giam_dan.py` |
| HỒ-CHỨA, NẠP-HỒ, RÚT-VỊ-TRÍ (Thuật toán 08.16) | `ho_chua`, `nap_ho`, `rut_vi_tri` | `ho_chua.py` |
| XÂY-BLOOM, BĂM-K, ĐẶT-BIT (Thuật toán 08.23) | `xay_bloom`, `bam_k`, `dat_bit` | `bloom.py` |
| KIỂM-TRA-BLOOM, ĐỌC-BIT (Thuật toán 08.24) | `kiem_tra_bloom`, `doc_bit` | `bloom.py` |
| ĐỊNH-CỠ-BLOOM, CHỌN-K (Thuật toán 08.32, Hệ quả 08.29) | `dinh_co_bloom`, `chon_k` | `chon_k.py` |

## Quy ước

- Bộ là bộ ba `(người dùng, truy vấn, thời điểm)`; khóa là người dùng. Hàm băm là tham số, chọn một lần trước khi gọi: `h_omega(3)` cho $h(\text{An})=0$, $h(\text{Bình})=7$, $h(\text{Chi})=4$.
- Ô $j$ của hồ chứa là `W[j - 1]`; `BoSinhCoDinh` trả lần lượt các số cho trước để chạy lại một vết.
- Mảng bit là danh sách `B[0..n-1]`; `chuoi(B)` viết nó thành `10100101010` như ghi chú. `ham` là danh sách $h_1,\ldots,h_k$.
- $p_{FP}$ đúng của Mệnh đề 08.27(a) được tính bằng `Fraction` từ phân phối số bit 1 sau $km$ phi tiêu; với $n=8\cdot10^9$ chỉ dùng hai cận, tính bằng `math.log1p` và `math.expm1`.
- Các phép kiểm ngẫu nhiên dùng hạt giống cố định; tần suất mô phỏng được chấp nhận khi lệch khỏi xác suất không quá năm độ lệch chuẩn.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-08/code`:

```bash
python3 check_practice.py                          # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q                       # chỉ in dòng kết luận
python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN      # so thân hàm với một bản ghi chú khác
python3 mo_hinh_dong.py                            # Ví dụ 08.2; Bài tập 08.1
python3 lay_mau_theo_khoa.py                       # Ví dụ 08.5, 08.6; Mệnh đề 08.6
python3 nguong_giam_dan.py                         # Ví dụ 08.8; Bài tập 08.5; bảng sáu thứ tự
python3 ho_chua.py                                 # Ví dụ 08.10, 08.11
python3 bloom.py                                   # Ví dụ 08.12, 08.13; Bài tập 08.6
python3 chon_k.py                                  # bảng p(k); Ví dụ 08.16; Tình huống 08.2
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 08 đều đạt.` Các số được kiểm:

- Khối mã: 23 hàm và một lớp của bảy khối `python fold` trong `../lecture-note.md` trùng thân với gói; bảy khối chạy nối tiếp, và mọi chú thích cuối khối khớp (hàng $M$ và giá trị 7; 3, 4, 5 bộ; ba bộ của An với $\tau=3$; `['z', 'c']`; `10100101010`; loại, cho qua, cho qua; $k=6$; $(10^{10},7)$, $(9,6)$, $(5,3)$).
- Mục 1: $3\,456\,000$ byte; Ví dụ 08.1, 08.2; bộ đệm vòng 24 ô ($24+3$ từ, 4 phép, số thứ ba mất từ $r=27$); Bài tập 08.1 ($303/64$); câu hỏi tự kiểm tra ($4{,}5$ và $3{,}5$).
- Mục 2: Mệnh đề 08.6 bằng liệt kê và mô phỏng ($1/29$); Ví dụ 08.3, 08.5, 08.6; bảng $h_\omega$; Mệnh đề 08.10 và Hệ quả 08.12 trên mười hàm; Ví dụ 08.7; Bài tập 08.2, 08.3; câu hỏi tự kiểm tra.
- Mục 3: Ví dụ 08.8; Mệnh đề 08.14 trên dòng ngẫu nhiên; bảng sáu thứ tự (An $1/3$, Bình và Chi $1/2$); Ví dụ 08.9 ($0{,}31744$; $0{,}58$); Ví dụ 08.10; Định lý 08.17, Mệnh đề 08.18, 08.19 bằng liệt kê và mô phỏng; Ví dụ 08.11 ($1\,020{,}5$; $1\,020{,}0$; $1\,021{,}0$); Bài tập 08.4 ($0{,}347$; $6{,}6\cdot10^{-11}$), 08.5; câu hỏi tự kiểm tra.
- Mục 4: phép đếm $1{,}3\cdot10^{11}$; Ví dụ 08.12, 08.13; Định lý 08.25 trên bộ lọc ngẫu nhiên và ba ví dụ vi phạm giả thiết; Ví dụ 08.14; Bổ đề 08.26 và Mệnh đề 08.27 (a)–(c) trên các mảng nhỏ; Ví dụ 08.15, 08.16 ($0{,}1768\le0{,}1897\le0{,}1951$); Bài tập 08.6; câu hỏi tự kiểm tra.
- Mục 5: bảng $p(k)$; Định lý 08.28; CHỌN-K và ĐỊNH-CỠ-BLOOM so với tìm vét cạn; Ví dụ 08.17, 08.18; Nhận xét 08.30, 08.33; Bài tập 08.7; câu hỏi tự kiểm tra.
- Tình huống 08.1–08.3 và câu hỏi ôn cuối chương 4.
- Tệp bài tập: ba bài thực hành 08.16 (5 040 kết cục; tần suất với `random.Random(8)`), 08.17 (mười hàng; `6 6`), 08.18 ($49/256$, $225/4096$; hai dòng ba số).

Cận dưới và cận trên in trong ghi chú được kiểm theo chiều làm tròn: cận dưới không lớn hơn, cận trên không nhỏ hơn giá trị tính lại.

## Nhiệm vụ thực hành

Ba bài thực hành của tệp bài tập Bài 08 chạy gói này từ thư mục `code`. Bài tập 08.18 yêu cầu người học tự viết hai hàm `p_chia`, `p_chia_liet_ke`; gói không có hai hàm này, chỉ `check_practice.py` có bản của lời giải để kiểm số.

| Bài tập | Tệp, hàm | Việc | Kết quả mong đợi |
|---|---|---|---|
| 08.16 | `du_lieu.dong_bay_phan_tu`, `ho_chua.liet_ke_ho_chua`, `ho_chua.ho_chua` | liệt kê mọi dãy số rút với $s=1$ trên vị trí 1 đến 7; chạy `ho_chua(dong, 1, rng)` $70\,000$ lần với `rng = random.Random(8)` | $5\,040$ kết cục; `c` $2/7$, năm từ còn lại $1/7$; tần suất `{'a': 0.1405, 'c': 0.2868, 'k': 0.1419, 'x': 0.1444, 'y': 0.1431, 'z': 0.1433}` |
| 08.17 | `chon_k.p_mu`, `chon_k.mat_do_q`, `chon_k.can_tren`, `chon_k.chon_k` | $p(k)$, $q^k$ và cận trên của Mệnh đề 08.27(c) với $n=8\cdot10^9$, $m=10^9$, $k=1,\ldots,10$; $k$ cho $p(k)$ nhỏ nhất | bảng mười dòng, hàng 6: `0.021577 0.021577 0.021611`; `6 6` |
| 08.18 | người học viết `p_chia`, `p_chia_liet_ke`; `chon_k.mat_do_q`, `chon_k.p_fp_chinh_xac` | $p_{\parallel}$, xác suất dương giả của mảng chia phần, bằng công thức và bằng liệt kê; $q^k$, $p_{FP}$, $p_{\parallel}$ với $(n,m,k)=(8,2,2)$ và $(16,2,2)$ | $49/256$ và $225/4096$; `8 0.171246 0.177765 0.191406`, `16 0.051767 0.052873 0.054932` |

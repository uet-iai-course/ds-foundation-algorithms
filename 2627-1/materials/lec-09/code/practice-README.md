# Thực hành 09 — Dòng dữ liệu: đếm, mômen và cửa sổ

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 09: thuật toán Flajolet–Martin, gộp ước lượng bằng trung bình nhóm và trung vị, biến AMS, phác thảo Count-Min, thuật toán DGIM và thuật toán phần tử phổ biến trên cửa sổ suy giảm mũ. Dữ liệu là các ví dụ nhỏ của ghi chú: dòng mười lăm phần tử a, b, c, b, d, a, c, d, a, b, d, c, a, a, b (Leskovec và cộng sự 2020, Ví dụ 4.7), sáu hàm băm 5 bit, bảng Count-Min $2\times3$, hai mươi lăm bit của Hình 4.2 trong cùng sách và đồ thị bảy đỉnh của Tình huống 09.1.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`ast`, `collections`, `contextlib`, `fractions`, `hashlib`, `inspect`, `itertools`, `math`, `random`, `re`).
- Không cần cài thêm gói, không cần mạng.
- Chi phí là số đếm theo mô hình của ghi chú (phép băm, ô được cộng, phép so, lượt gộp, số thùng, số điểm), không phải thời gian đo trên máy.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | dòng mười lăm phần tử; sáu hàm băm $h^{(1)},\ldots,h^{(6)}$; hai hàm của bảng Count-Min; hai mươi lăm bit và sáu thùng của Ví dụ 09.10; bốn thùng của Bài tập 09.5; đồ thị bảy đỉnh và giá trị băm của Tình huống 09.1; chín ước lượng của Bài tập 09.3 | mọi mục |
| `bo_dem.py` | bộ đếm `BoDem`; `ham_dem` bọc một hàm băm để đếm phép băm | Mục 2–5 |
| `bam.py` | hàm băm theo mô hình băm lý tưởng; hàm băm `hashlib.blake2b` có hạt giống; hàm rút đều vào $\{0,\ldots,m-1\}$; liệt kê mọi hàm từ một tập nhỏ | Mục 2, 3 |
| `flajolet_martin.py` | ĐỘ-DÀI-ĐUÔI, lớp `FlajoletMartin`; TRUNG-BÌNH-NHÓM, TRUNG-VỊ, GỘP-ƯỚC-LƯỢNG; vết Ví dụ 09.5; phân phối đúng của $R$ bằng công thức và bằng liệt kê; $\mathbb E[2^R]$; bản có bộ đếm; mô phỏng; mẹo trung vị; số đỉnh lân cận | Mục 2, 3.1, Tình huống 09.1 |
| `ams.py` | TĂNG-ĐẾM, MỞ-BIẾN, ƯỚC-LƯỢNG-AMS, AMS-BIẾT-ĐỘ-DÀI; tần suất, mômen, $v_i$; vết Ví dụ 09.8; kỳ vọng và phương sai đúng; bản có bộ đếm; mô phỏng; vị trí chọn trong $r_0$ phần tử đầu | Mục 1.1, 3.2, Tình huống 09.2 |
| `count_min.py` | lớp `CountMin`; `dinh_co(kappa, eps, delta)`; vết Ví dụ 09.9; bản có bộ đếm; nhiễu $Z_j$; xác suất đúng trên họ mọi hàm; mô phỏng | Mục 3.3 |
| `dgim.py` | lớp `DGIM`; kiểm sáu quy tắc của Định nghĩa 09.30; lớp `DGIMDem` có bộ đếm; bộ nhớ theo Mệnh đề 09.33; mô phỏng sai số; lớp `DGIMOmega` của Nhận xét 09.41 | Mục 4, Đọc thêm |
| `suy_giam.py` | NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG, PHẦN-TỬ-PHỔ-BIẾN; tổng có trọng số theo định nghĩa và theo truy hồi; điểm thật; vết Ví dụ 09.15; bản có bộ đếm | Mục 5 |
| `check_practice.py` | kiểm tra tự chạy: so thân hàm với khối mã của ghi chú, chạy lại các khối mã, tái tạo mọi con số, bảng và vết của ghi chú, các bài tập cuối mục, câu hỏi tự kiểm tra, tình huống, câu hỏi ôn cuối chương, các lời giải của tệp bài tập và năm nhiệm vụ thực hành | mọi mục |

Mười hai hàm và ba lớp của sáu khối mã trong ghi chú được chép nguyên văn: `do_dai_duoi`, `FlajoletMartin` (Mục 2.2); `trung_binh_nhom`, `trung_vi`, `gop_uoc_luong` (Mục 3.1); `tang_dem`, `mo_bien`, `uoc_luong_ams`, `ams_biet_do_dai` (Mục 3.2); `CountMin` (Mục 3.3); `DGIM` (Mục 4.3); `nhan_suy_giam`, `cong_diem`, `xoa_duoi_nguong`, `phan_tu_pho_bien` (Mục 5). Các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm hoặc phương thức | Tệp |
|---|---|---|
| FLAJOLET-MARTIN, KHỞI-TẠO-FM, CẬP-NHẬT-FM, ƯỚC-LƯỢNG-FM (Thuật toán 09.9) | `FlajoletMartin`, `.khoi_tao`, `.cap_nhat`, `.uoc_luong` | `flajolet_martin.py` |
| ĐỘ-DÀI-ĐUÔI (Thuật toán 09.9) | `do_dai_duoi` | `flajolet_martin.py` |
| GỘP-ƯỚC-LƯỢNG, TRUNG-BÌNH-NHÓM, TRUNG-VỊ (Thuật toán 09.14) | `gop_uoc_luong`, `trung_binh_nhom`, `trung_vi` | `flajolet_martin.py` |
| AMS-BIẾT-ĐỘ-DÀI, TĂNG-ĐẾM, MỞ-BIẾN, ƯỚC-LƯỢNG-AMS (Thuật toán 09.18) | `ams_biet_do_dai`, `tang_dem`, `mo_bien`, `uoc_luong_ams` | `ams.py` |
| COUNT-MIN, KHỞI-TẠO-CM, CẬP-NHẬT-CM, TRUY-VẤN-CM (Thuật toán 09.24) | `CountMin`, `.__init__`, `.cap_nhat`, `.truy_van` | `count_min.py` |
| CẬP-NHẬT-DGIM, XÓA-THÙNG-HẾT-HẠN, THÊM-THÙNG, GỘP-DÂY-CHUYỀN, TRUY-VẤN-DGIM (Thuật toán 09.31) | `DGIM.cap_nhat`, `.xoa_thung_het_han`, `.them_thung`, `.gop_day_chuyen`, `.truy_van` | `dgim.py` |
| PHẦN-TỬ-PHỔ-BIẾN, NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG (Thuật toán 09.38) | `phan_tu_pho_bien`, `nhan_suy_giam`, `cong_diem`, `xoa_duoi_nguong` | `suy_giam.py` |

## Quy ước

- Giá trị băm là số nguyên $L$ bit; trong `du_lieu.py` sáu hàm băm 5 bit viết dạng chuỗi bit, bit cao bên trái, và `ham_so` đổi bảng chuỗi thành hàm trả số nguyên. `R = -1` là trạng thái dòng rỗng.
- Vị trí trong dòng đánh số từ 1 như ghi chú; hàng của Count-Min đánh số từ 0.
- Thùng DGIM là cặp `[cỡ, mốc phải]`, danh sách từ cũ sang mới. Trong `du_lieu.py` thùng viết dạng (cỡ, $r$ trừ mốc phải); `trang_thai_dgim` đổi sang mốc phải tại một vị trí $r$ cụ thể. Ví dụ 09.10 dùng $r=25$.
- `kiem_sau_quy_tac` cần cả dãy bit đã đọc. Đầu trái của thùng không được lưu, nên quy tắc 2 và 3 được kiểm qua số bit 1 giữa hai mốc phải liền nhau.
- Xác suất đúng dùng `Fraction`; xác suất với $d$ lớn tính bằng `math.log1p` và `math.expm1`.
- Nhận xét 09.21 (biến AMS khi chưa biết độ dài dòng) chỉ được kiểm trong `check_practice.py`: kỳ vọng của trung bình các biến bằng $F_2$ của tiền tố, liệt kê mọi dãy số rút.
- Các phép kiểm ngẫu nhiên dùng hạt giống cố định; tần suất mô phỏng được chấp nhận khi lệch khỏi xác suất không quá năm độ lệch chuẩn.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-09/code`:

```bash
python3 check_practice.py                          # mọi phép kiểm, in kết quả từng mục (khoảng 20 giây)
python3 check_practice.py -q                       # chỉ in dòng kết luận
python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN      # so thân hàm với một bản ghi chú khác
python3 flajolet_martin.py                         # Ví dụ 09.5, 09.6, 09.7
python3 ams.py                                     # Ví dụ 09.1, 09.8; Định lý 09.19; Tình huống 09.2
python3 count_min.py                               # Ví dụ 09.9; Bài tập 09.4
python3 dgim.py                                    # Ví dụ 09.10, 09.11, 09.12; Mệnh đề 09.33
python3 suy_giam.py                                # Ví dụ 09.13, 09.14, 09.15
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 09 đều đạt.` Các số được kiểm:

- Khối mã: 12 hàm và 3 lớp của sáu khối `python fold` trong `../lecture-note.md` trùng thân với gói; sáu khối chạy nối tiếp và bảy dòng in khớp chú thích (`4`; `5.0`; `([75, 45, 45], 55.0)`; `[8, 4, 3, 3]`; `6.0`; trạng thái thùng sau bit 1 mới; `{'a': 0.75, 'b': 1}`).
- Mở đầu, tiên quyết: $2^{32}$ bit bằng 512 MiB; câu hỏi ôn nhanh (30 bit; $2/5$ bằng liệt kê hồ chứa; $1/2$).
- Mục 1: Ví dụ 09.1 ($F_0=4$, $f_{\mathrm a}=5$, $F_2=59$), 09.2 ($910$, $8\,110$), 09.3 (`100001001000110`; 3, 3, 2); Bài tập 09.1; câu hỏi tự kiểm tra.
- Mục 2: Bổ đề 09.8 bằng liệt kê; Ví dụ 09.4, 09.5; Mệnh đề 09.10 trên dòng ngẫu nhiên; công thức $\Pr[R<\ell]=(1-2^{-\ell})^d$ bằng liệt kê và ba cận của Định lý 09.11 trên một lưới $d$, $\lambda$; Ví dụ 09.6 ($0{,}25$; $0{,}135$; $0{,}615$; $0{,}217$; $0{,}020$; $0{,}763$) và mô phỏng; các số trên hình $\Pr[R\ge\ell]$; Bài tập 09.2; câu hỏi tự kiểm tra ($0{,}998$).
- Mục 3.1: Mệnh đề 09.13 ($L/2+1$; 33); 28%; Ví dụ 09.7 (4, 5, 10; 5; $6{,}33$); Bổ đề 09.15 so với xác suất nhị thức đúng; Hệ quả 09.16 ($0{,}216$; $0{,}1433$; $0{,}573$; $0{,}0029$; 147 bit) và mô phỏng; Bài tập 09.3 ($11{,}1$; $14/3$; 4; $0{,}047$; $q=25$).
- Mục 3.2: Ví dụ 09.8; Định lý 09.19 và Hệ quả 09.20 trên 300 dòng ngẫu nhiên; phương sai $1\,304$; mô phỏng; Nhận xét 09.21 bằng liệt kê; câu hỏi tự kiểm tra (103).
- Mục 3.3: Ví dụ 09.9; Bổ đề 09.25, 09.26 ($10/3$); Định lý 09.27 bằng liệt kê và mô phỏng; hai hàng dùng chung hàm băm (8, 4, 3, 8); Nhận xét 09.28; Bài tập 09.4 ($2\,000$; 7; $14\,000$).
- Mục 4: Mệnh đề 09.29 trên mọi cặp cửa sổ với $N=4,5$; Ví dụ 09.10, 09.11, 09.12 (6 so với 5); Định lý 09.32, 09.34, Mệnh đề 09.33, 09.35 trên mọi dòng 12 bit với $N=3,\ldots,6$ và trên mô phỏng; $2\,130$ bit, 266 byte; Bài tập 09.5; câu hỏi tự kiểm tra (5); $26{,}6$ GB.
- Mục 5: Ví dụ 09.13 ($6{,}51$), 09.14 ($12\,577/16\,384$; $8\,453/8\,192$), 09.15; Mệnh đề 09.37; Định lý 09.39 trên mọi dòng dài 8 trên ba phần tử; một phần tử có $D_r(u)\ge\theta$ bị xóa ($c=0{,}1$, $\theta=1/2$); Nhận xét 09.40; Bài tập 09.6; câu hỏi tự kiểm tra.
- Đọc thêm: Nhận xét 09.41 với $\omega=3,\ldots,6$ trên mô phỏng.
- Tình huống 09.1 (1, 3, 5, 7 đỉnh; ước lượng 2, 2, 4, 8), 09.2 (93; 58%); câu hỏi ôn cuối chương ($0{,}0625$; $0{,}000\,34$; $0{,}937$).
- Tệp bài tập: năm khối mã của mục Thực hành in đúng các dòng ghi trong lời giải; Bài tập 09.7 ($F_2=21$, $F_3=51$), 09.8 (ba bảng; 1, 16, 16), 09.9, 09.10 (189, 459), 09.11 (3 và 3; 10 và 9), 09.12 (ba lượt gộp; thùng cỡ 16 khi có thùng cỡ 8 cũ hơn), 09.13 (4 cách chia, một biểu diễn), 09.14, 09.15 (hai công thức với mọi $1\le d\le r\le12$; 910, $8\,110$, 57, 147), 09.16 (bảng đuôi nhị thức; $q=17$), 09.17–09.21.

## Nhiệm vụ thực hành

Năm bài thực hành của tệp bài tập chạy gói này từ thư mục `code`. Lời giải mỗi bài có một khối mã và các dòng nó in; `check_practice.py` chạy lại từng khối và so từng dòng.

| Bài tập | Tệp, hàm | Việc | Kết quả mong đợi |
|---|---|---|---|
| 09.17 | `flajolet_martin.do_dai_duoi`, `flajolet_martin.chay_fm` | độ dài đuôi và ước lượng trên dòng $3,1,4,1,5,9,2,6,5$ dưới $2x+1$, $3x+7$, $4x \bmod 32$; đếm ước lượng trên mọi $(\alpha,\beta)\in\{0,\ldots,31\}^2$, tách $\alpha$ chẵn và lẻ | ước lượng 1, 16, 16; chẵn `{1: 256, 2: 64, 4: 16, 8: 36, 16: 49, 32: 91}`, lẻ `{4: 128, 8: 160, 16: 112, 32: 112}` |
| 09.18 | `flajolet_martin.xs_trung_vi_ngoai`, `flajolet_martin.can_meo_trung_vi` | xác suất trung vị ra ngoài và cận $1{,}6^{q/2}$ với $\eta=0{,}4$, $q=1,3,\ldots,19$; $q$ lẻ nhỏ nhất cho xác suất không quá $0{,}2$ | `17 0.1989 54.3`; vòng lặp dừng ở 17 |
| 09.19 | `ams.hau_to`, `ams.ams_biet_do_dai`, `ams.momen`, `ams.ky_vong_ams`, `ams.phuong_sai_ams` | bộ đếm, ước lượng $9(2v-1)$ và trung bình trên dòng $3,1,4,1,3,4,2,1,2$; $F_p$ và kỳ vọng với $p=2,3$; phương sai | `[2, 3, 2, 2, 1, 1, 2, 1, 1]`; trung bình `21.0`; `2 21 21`, `3 51 51`; `144` |
| 09.20 | `count_min.dinh_co`, `count_min.CountMin`, `count_min.xs_vuot`, `du_lieu.DONG_15` | $m$, $t$, ngưỡng với $\kappa=1$, $\varepsilon=2/3$, $\delta=1/4$; Count-Min với mọi bộ hàm hằng; xác suất trên họ mọi hàm | `3 2 10`; `[15, 15, 15, 15] 1`; `1/729` |
| 09.21 | `dgim.tu_trang_thai`, `dgim.dem_that`, `dgim.DGIMDem`, `du_lieu.BIT_25`, `du_lieu.THUNG_VI_DU_09_10` | truy vấn $k=5$, $k=15$ trên trạng thái của Ví dụ 09.10; tỷ số nhỏ nhất và lớn nhất trên $k=2,\ldots,25$; ba bit 1 sau Ví dụ 09.11 | `5 3.0 3`, `15 10.0 9`, `0 0.5 1.2308`; thùng cuối `[[8, 3], [8, 17], [4, 24], [2, 27], [1, 28], [1, 29]]`; 3 lượt gộp |

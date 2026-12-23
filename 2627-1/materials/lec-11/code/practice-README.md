# Thực hành 11 — Nén bằng từ điển và nén mất dữ liệu

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 11: nén cửa sổ trượt LZ77 với chép tuần tự, từ điển cụm LZ78 trên cây từ điển, từ điển nạp sẵn LZW với nhánh mã chưa có, nén ảnh theo khối $8\times8$ (DCT, lượng tử hóa, thứ tự zigzag, mã loạt–biên độ), DCT bằng hai tích ma trận và chọn hệ số chất lượng theo ngưỡng sai số. Dữ liệu là các ví dụ nhỏ của ghi chú: chuỗi `aacaacabcabaaac`, chuỗi `aabaacabcabcb`, chuỗi `␣WED␣WE␣WEE␣WEB␣WET`; khối $8\times8$ của CHEETAH.GS; bảng số byte và sai số RMS của CHEETAH.GS, CLOWN.GS ở tám hệ số chất lượng (Nelson và Gailly 1996, Chương 9, Chương 11). Ảnh dùng để chạy cả đường ống nén được sinh bằng mã (`anh_mau`), không đọc tệp ngoài.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`ast`, `collections`, `contextlib`, `inspect`, `io`, `math`, `random`, `re`).
- Không cần cài thêm gói, không cần mạng.
- Chi phí là số đếm theo mô hình của ghi chú (phép so hai ký tự, phép tra con, phép tra cụm, phép nhân số thực, số bit), không phải thời gian đo trên máy.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | ba chuỗi mẫu; khối CHEETAH.GS và hàng tái tạo của nó; bảng số đo của Ví dụ 11.2 (`BANG_NG`); `anh_mau` sinh ảnh xám từ vài sóng cosine chậm cộng nhiễu | mọi mục |
| `bo_dem.py` | bộ đếm `BoDem`; `dem_trong_mo_dun` đếm số lần gọi một hàm của mô-đun mà không sửa thân hàm; số `SoDem` đếm mỗi phép nhân nó tham gia | Mục 3, 4, 5 |
| `lz77.py` | TÌM-KHỚP-DÀI-NHẤT, MÃ-HÓA-LZ77, CHÉP-TUẦN-TỰ, GIẢI-MÃ-LZ77; kiểm một bộ ba theo Định nghĩa 11.5; các phép so của một lượt tìm khớp; bộ mã hóa có bộ đếm phép so; phép chép khối; số bit một bộ ba; bộ mã hóa không tham lam | Mục 2, 3, 6 |
| `lz78.py` | `tao_tu_dien`, TRA-CON, THÊM-NÚT, ĐỌC-CỤM, MÃ-HÓA-LZ78, GIẢI-MÃ-LZ78; vết từng lượt mã hóa; các mục của từ điển; số bit một cặp; bộ đếm phép tra con và phép thêm nút | Mục 3.1 |
| `lzw.py` | MÃ-HÓA-LZW, GIẢI-MÃ-LZW; hai bản có vết từng lượt (mục thêm, nhánh mã đã có hay chưa có, số phép tra cụm); bộ giải mã thiếu nhánh mã chưa có; số bit của dòng mã | Mục 3.2, 3.3 |
| `nen_khoi.py` | PHẦN-TỬ-T, LÀM-TRÒN, DỊCH-MỨC, DCT-KHỐI, IDCT-KHỐI, LƯỢNG-TỬ, GIẢI-LƯỢNG-TỬ, CỘNG-128-LÀM-TRÒN-CẮT, hằng `ZIGZAG`, GHI-LOẠT, GHI-HỆ-SỐ, ĐỌC-HỆ-SỐ; ma trận $Q$, cận $\beta(q)$; lượng tử cắt cụt; dãy zigzag và khối dựng từ một dãy; số bit một mã số; sai số RMS; NÉN-ẢNH, GIẢI-NÉN-ẢNH, ĐO-SAI-SỐ cho cả ảnh | Mục 4 |
| `bien_doi_ma_tran.py` | NHÂN-MA-TRẬN, hằng `T`, `T_CHUYEN_VI`, DCT-MA-TRẬN, IDCT-MA-TRẬN; số phép nhân của một lần biến đổi | Mục 5.1 |
| `chon_q.py` | CHỌN-HỆ-SỐ; $q_\beta$; chọn $q$ trên bảng số đo của Ví dụ 11.2 với số lần thử; chọn $q$ trên một ảnh với đường ống của `nen_khoi.py` và DCT dạng ma trận | Mục 5.2 |
| `check_practice.py` | kiểm tra tự chạy: so thân hàm với khối mã của ghi chú, chạy lại các khối mã và các lời gọi mẫu ghi trong văn bản, tái tạo mọi con số, bảng và vết của ghi chú, các bài tập cuối mục, câu hỏi tự kiểm tra, tình huống, câu hỏi ôn cuối chương | mọi mục |

Hai mươi bảy hàm và ba hằng của mười sáu khối mã trong ghi chú được chép nguyên văn: `tim_khop_dai_nhat`, `ma_hoa_lz77`, `chep_tuan_tu`, `giai_ma_lz77` (Mục 2.3); `tao_tu_dien`, `tra_con`, `them_nut`, `doc_cum`, `ma_hoa_lz78`, `giai_ma_lz78` (Mục 3.1); `ma_hoa_lzw`, `giai_ma_lzw` (Mục 3.2); `phan_tu_T`, `lam_tron`, `dich_muc`, `dct_khoi`, `idct_khoi`, `luong_tu`, `giai_luong_tu`, `cong_128_lam_tron_cat`, `ZIGZAG`, `ghi_loat`, `ghi_he_so`, `doc_he_so` (Mục 4.3); `nhan_ma_tran`, `T`, `T_CHUYEN_VI`, `dct_ma_tran`, `idct_ma_tran` (Mục 5.1); `chon_he_so` (Mục 5.2). Các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| MÃ-HÓA-LZ77, TÌM-KHỚP-DÀI-NHẤT (Thuật toán 11.6) | `ma_hoa_lz77`, `tim_khop_dai_nhat` | `lz77.py` |
| GIẢI-MÃ-LZ77, CHÉP-TUẦN-TỰ (Thuật toán 11.7) | `giai_ma_lz77`, `chep_tuan_tu` | `lz77.py` |
| MÃ-HÓA-LZ78, GIẢI-MÃ-LZ78, TRA-CON, THÊM-NÚT, ĐỌC-CỤM (Thuật toán 11.12) | `ma_hoa_lz78`, `giai_ma_lz78`, `tra_con`, `them_nut`, `doc_cum`; từ điển rỗng tạo bằng `tao_tu_dien` | `lz78.py` |
| MÃ-HÓA-LZW, TRA-CỤM, THÊM-MỤC (Thuật toán 11.16) | `ma_hoa_lzw`; TRA-CỤM là `D.get((w, c))`, THÊM-MỤC là `D[(w, c)] = next_code` trong thân hàm | `lzw.py` |
| GIẢI-MÃ-LZW (Thuật toán 11.17) | `giai_ma_lzw` | `lzw.py` |
| DỊCH-MỨC, DCT-KHỐI, IDCT-KHỐI (Định nghĩa 11.23, Thuật toán 11.27) | `dich_muc`, `dct_khoi`, `idct_khoi`; phần tử $T_{u\xi}$ là `phan_tu_T(u, xi)` | `nen_khoi.py` |
| LƯỢNG-TỬ, GIẢI-LƯỢNG-TỬ, $\operatorname{round}$ (Định nghĩa 11.25) | `luong_tu`, `giai_luong_tu`, `lam_tron` | `nen_khoi.py` |
| GHI-HỆ-SỐ, ĐỌC-HỆ-SỐ, mã loạt, CỘNG-128-LÀM-TRÒN-CẮT (Định nghĩa 11.26, Thuật toán 11.27) | `ghi_he_so`, `doc_he_so`, `ghi_loat`, `cong_128_lam_tron_cat` | `nen_khoi.py` |
| NÉN-ẢNH, GIẢI-NÉN-ẢNH (Thuật toán 11.27) | `nen_anh`, `giai_nen_anh` (phần thêm của gói; tham số `dct`, `idct` chọn dạng biến đổi) | `nen_khoi.py` |
| NHÂN-MA-TRẬN, DCT-MA-TRẬN, IDCT-MA-TRẬN (Thuật toán 11.32) | `nhan_ma_tran`, `dct_ma_tran`, `idct_ma_tran` | `bien_doi_ma_tran.py` |
| CHỌN-HỆ-SỐ (Thuật toán 11.34) | `chon_he_so` | `chon_q.py` |
| ĐO-SAI-SỐ (Thuật toán 11.34) | `do_sai_so` (phần thêm của gói) | `nen_khoi.py` |

## Quy ước

- Chuỗi Python đánh chỉ số từ 0: ký tự $x_{p+1}$ của ghi chú là `x[p]`. Dấu cách `␣` của ghi chú là ký tự `" "`.
- Bộ ba LZ77 là `(d, l, c)`, cặp LZ78 là `(i, c)` với `c` có thể là `"EOS"`; mã LZW là số nguyên, mã 0–255 là giá trị byte.
- Khối và ma trận là danh sách 8 hàng, đánh chỉ số từ 0, hàng trước cột; ảnh là danh sách hàng, hai cạnh là bội của 8.
- Chuỗi bit là chuỗi ký tự `0`, `1`, bit cao bên trái. Dòng nén của `nen_anh` là bộ `(q, m_h, m_w, chuỗi bit)`; số bit của dòng là độ dài chuỗi bit, chưa kể ba số đầu.
- `lam_tron` làm tròn phần lẻ $\tfrac12$ xa số 0, khác `round` của Python.
- Phép nhân được đếm bằng cách cho khối đầu vào gồm các số `SoDem`; các phép nhân giữa hai phần tử của $T$ không được đếm, như trong mô hình của Mệnh đề 11.30 và 11.33.
- Các phép kiểm ngẫu nhiên dùng hạt giống cố định.
- Kết quả in ra dùng dấu chấm thập phân.

## Nhiệm vụ thực hành

Năm bài thực hành của tệp bài tập chạy gói này từ thư mục `code`. Lời giải mỗi bài có một khối mã và các dòng nó in; `check_practice.py` chạy lại từng khối và so từng dòng.

| Bài tập | Tệp, hàm | Việc | Kết quả mong đợi |
|---|---|---|---|
| 11.13 | `lz77.vet_tim_khop`, `lz77.dem_phep_so`, `lz77.giai_ma_lz77`, `lz77.chep_tuan_tu`, `lz77.chep_khoi`, `du_lieu.CHUOI_LZ77` | độ khớp của mọi khoảng lùi tại $p=8$ và $p=12$; hai bộ ba cuối, phép so của hai lượt cuối và tổng; chép $(2,9,\mathrm e)$ sau `abcd` theo hai cách | `8 [(1, 0), (2, 0), (3, 3), (4, 0), (5, 0), (6, 2)]`; `12 [(1, 2), (2, 0), (3, 1), (4, 0), (5, 0), (6, 1)]`; `[(3, 3, 'a'), (1, 2, 'c')] [(8, 11, 3), (12, 9, 2)] 29`; `True`; `abcdcdcdcdcdce abcdcd 2` |
| 11.14 | hàm `ma_hoa_lzss`, `giai_ma_lzss` viết trong bài; `du_lieu.CHUOI_LZ77` | LZSS với $W=6$, $L=4$, ngưỡng 3; số mục mỗi dạng và số bit; giải mã lại | mười mục từ `(1, 'a')` tới `(1, 'c')`; `2 8 86`; `True` |
| 11.15 | `lz78.vet_lz78`, `lz78.tu_dien_sau`, `lz78.cac_muc`, `lz78.doc_cum`, `du_lieu.CHUOI_TU_DIEN` | các lượt mã hóa từ $x_7$; các mục của từ điển; đường từ nút 6 lên gốc | bảy hàng từ `a 0 1 None None 1` tới `b 5 None (5, 'b') (6, 'abcb') 0`; `{1: 'a', 2: 'ab', 3: 'aa', 4: 'c', 5: 'abc', 6: 'abcb'}`; `[6, 5, 2, 1] abcb` |
| 11.16 | `lzw.vet_ma_hoa_lzw`, `lzw.vet_giai_ma_lzw`, `lzw.ma_hoa_lzw`, `du_lieu.CHUOI_LZ77` | dãy mã và vị trí các cụm phát; số lần đi nhánh mã chưa có; đếm mọi chuỗi trên $\{\mathrm a,\mathrm b\}$ dài 1 tới 8 theo hai tính chất (có đoạn $\chi S\chi S\chi$, có mã chưa có) | `[97, 97, 99, 256, 258, 98, 260, 256, 257]`; chín vị trí từ `(1, 'a')` tới `(14, 'ac')`; `True 0`; `True [((False, False), 110), ((True, False), 104), ((True, True), 296)]` |
| 11.17 | `bien_doi_ma_tran.so_phep_nhan`, `bien_doi_ma_tran.dct_ma_tran`, `nen_khoi.dct_khoi`, `nen_khoi.dich_muc`, `nen_khoi.luong_tu`, `nen_khoi.beta`, `du_lieu.KHOI_CHEETAH` | phép nhân của hai dạng DCT trên khối CHEETAH.GS; số hệ số khác 0 trên mỗi đường chéo với $q=2$; bốn số phép nhân và hai tỷ lệ của Bài tập 11.12(c) | `8192 1024`; `[1, 2, 3, 4, 2, 4, 6, 3, 2, 1, 1, 1, 0, 0, 0] 30 9.1`; `8192000000 33280000 8192000 1024000`; `1000 32.5 64000 2560` |

Ngoài năm khối mã, `kiem_tep_bai_tap` của `check_practice.py` kiểm các số trong lời giải của Bài tập 11.7–11.12: chín phép gán của $(2,9,\mathrm e)$; lịch sử, vùng nhìn trước, cận $g$, hai bảng $\ell(d)$ và số phép so từng khoảng lùi; bảng các con trỏ của LZSS và 86 bit; vết LZ78 từ $x_7$, cây từ điển và hai bước giải mã; hai bảng LZW với $\texttt{next\_code}=254+t$; các số phép nhân của Bài tập 11.12(c), kể cả số phép nhân $m(m_{\mathrm h}+m_{\mathrm w})$ đếm trên một ảnh nhỏ.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-11/code`:

```bash
python3 check_practice.py                          # mọi phép kiểm, in kết quả từng mục (khoảng 3 giây)
python3 check_practice.py -q                       # chỉ in dòng kết luận
python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN      # so thân hàm với một bản ghi chú khác
python3 lz77.py                                    # Ví dụ 11.3, 11.4; bảng W = 2, W = 6 của Mục 3
python3 lz78.py                                    # Ví dụ 11.5; 13 phép tra con, 72 bit
python3 lzw.py                                     # Ví dụ 11.6, 11.7; Bài tập 11.3
python3 nen_khoi.py                                # Ví dụ 11.8, 11.9; beta(1), beta(2), beta(3)
python3 bien_doi_ma_tran.py                        # Ví dụ 11.10; 8192 và 1024 phép nhân
python3 chon_q.py                                  # Ví dụ 11.11; chọn q trên một ảnh mẫu
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi nhóm phép kiểm rồi dòng `Mọi phép kiểm của Bài 11 đều đạt.` Các số được kiểm:

- Khối mã: 27 hàm và 3 hằng của mười sáu khối `python fold` trong `../lecture-note.md` trùng thân với gói; mười sáu khối chạy nối tiếp không in gì; các lời gọi mẫu ghi trong văn bản cho đúng kết quả (năm bộ ba của `aacaacabcabaaac`; sáu cặp và mười mã của `aabaacabcabcb`; `"abababa"`; 40 mã, bộ đếm loạt 9, 205 bit, ĐỌC-HỆ-SỐ trả lại $\hat F$; $F_{00}=186$).
- Câu hỏi ôn nhanh: 3 bit; 255; 512 phép nhân.
- Mục 1: hàng 8 điểm ($136$; $\sqrt{17}\approx4{,}12$); Ví dụ 11.1 (120 bit; a 9, c 4, b 2; `aac` 4 bit hai lần); dải 8 hàng $2\,560$ điểm, $4\,\%$; Ví dụ 11.2 ($3{,}48$; $2{,}30$; $0{,}64$ bpp; $5{,}5$ và $4{,}0$ lần); Bài tập 11.1; câu hỏi tự kiểm tra (RMS 2 và 2; $R=8$).
- Mục 2: 6 bit so với 32; Bổ đề 11.4 (`aacaaca`; chép khối sai); bộ ba $(3,4,\mathrm b)$ hợp lệ tại $p=3$, $(3,4,\mathrm a)$ tại $p=2$ không hợp lệ; Ví dụ 11.3 (bảng ba khoảng lùi); Ví dụ 11.4; Định lý 11.8 trên 3 000 chuỗi ngẫu nhiên, cả với bộ mã hóa không tham lam; bộ ba có $d=0$ hoặc $d>p$ với $\ell\ge1$ bị báo hỏng; Mệnh đề 11.9 (8 bộ ba cho 100 chữ A; chuỗi không lặp cho $\tau=n$ và $\sum_{p=0}^{n-2}\min(W,p)$ phép so; 29 phép so, 70 bit, $1{,}75$, 3 ký tự); Bài tập 11.2 (24, 34 bit; 3 và $4{,}25$; $1\,024$ và 16 lần); câu hỏi tự kiểm tra (`abababab`).
- Mục 3: bảng LZ77 với $W=2$, $W=6$ (120 và 70 bit); Ví dụ 11.5 (sáu hàng; cây 1 = a, 2 = ab, 3 = aa, 4 = c); 13 phép tra con, 72 bit, 21 bit và $2{,}625$; Định lý 11.13 trên 3 000 chuỗi; cặp `EOS`; mã chưa có bị báo hỏng; Ví dụ 11.6 (hai bảng); Ví dụ 11.7 (nhánh mã chưa có ở mã 258; `ababa` ở vị trí 3–7); Mệnh đề 11.18 và Định lý 11.19 trên 3 000 chuỗi; $1{,}125$ và $1{,}5$; Bài tập 11.3 (12 mã, 11 mục, 108 bit so với 152); câu hỏi tự kiểm tra (`aaaa`).
- Mục 4: $T$ trực chuẩn, $T'$ không có $\gamma$; hệ số trong $[-1\,024;1\,023]$; Ví dụ 11.8 (9 680; 1 488; 186; ma trận $F$ làm tròn; $43\,372$; $79{,}8\,\%$; $84{,}9\,\%$; $4{,}6\,\%$); ví dụ $q=2$ của Định nghĩa 11.25 và khoảng $(-22{,}5;-17{,}5]$; ba ví dụ mã của Định nghĩa 11.26; Ví dụ 11.9 ($\hat F$; 30 số khác 0; dãy zigzag; vị trí 55; bảng mã 10, 7, 41, 6, 135, 6 bit; 139 + 66 = 205 bit; $3{,}20$ bpp; 199 bit và 10 loạt theo hàng; hàng 0 của $\tilde F$ và $\tilde P$; $4{,}18$; $4{,}21$; lệch 11); Mệnh đề 11.28 (nửa bước; mọi $\lvert h\rvert\le512$; dãy nhiều khối, kể cả khối toàn 0, với bộ đếm loạt mang sang khối sau); Định lý 11.29 ($4{,}78$; $9{,}10$; $13{,}41$; cận trên các khối của ảnh mẫu); Mệnh đề 11.30 ($8\,192$ phép nhân đếm được); Nhận xét 11.31; Bài tập 11.4; câu hỏi tự kiểm tra ($7/14$).
- Mục 5: Ví dụ 11.10 (tổng tám hàng; cột 0 của $B$; 186; lệch dưới $10^{-13}$); Mệnh đề 11.33 ($1\,024$ phép nhân đếm được); Ví dụ 11.11 ($q=4$ sau 5 lần thử, $q=5$ sau 4 lần; $20\,367$, $21\,405$, $1\,038$, $4{,}8\,\%$); Bài tập 11.5 (7 và 5 lần thử; $28\,041$; $32\,610$; $4\,569$; $16{,}3\,\%$; $5{,}28$ và $9{,}60$); CHỌN-HỆ-SỐ trên ảnh mẫu với $\varepsilon=8$, và $q_\beta$ đạt ngưỡng; câu hỏi tự kiểm tra (sai số không đơn điệu; $131\,072$ và $8\,192$); $16\,384\,000$ so với $131\,072\,000$.
- Mục 6: Ví dụ 11.12 (70, 72, 90 bit; $2{,}6$; $2{,}17$; $1{,}3$; Huffman 20 bit; mọi khoảng lùi $\le5$).
- Tệp bài tập: năm khối mã của mục Thực hành in đúng các dòng ghi trong lời giải; các số của Bài tập 11.7–11.12 (xem Nhiệm vụ thực hành).
- Tình huống 11.1 ($11{,}7$ MB; $1{,}6\cdot10^{10}$), 11.2 ($96\,000$ byte; $72\,000$ byte, $12{,}5\,\%$; $2{,}6\cdot10^8$ phép so); câu hỏi ôn cuối chương (`abcabcabcd`; $1{,}5$; $Q_{00}=2$, $Q_{77}=16$, $5\,856$, $4{,}78$, $5{,}28$).

Trên ảnh mẫu, DCT-KHỐI và DCT-MA-TRẬN cho cùng $\hat F$ trừ một ô có $F_{uv}/Q_{uv}$ đúng bằng $k+\tfrac12$: sai số dấu phẩy động của hai cách tính đẩy thương về hai phía của điểm làm tròn.

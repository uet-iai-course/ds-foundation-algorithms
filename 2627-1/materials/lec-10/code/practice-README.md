# Thực hành 10 — Nén dữ liệu không mất thông tin

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 10: dựng mã tiền tố từ bộ độ dài, thuật toán Huffman tĩnh, Huffman thích nghi với phép tăng–đổi, ký hiệu thoát, co và dựng lại, mã số học với số thực chính xác và mã số học với thanh ghi $R$ bit. Dữ liệu là các ví dụ nhỏ của ghi chú: thông điệp A–E với số đếm 15, 7, 6, 6, 5; cây chín nút của Ví dụ 10.11; mô hình mười ký hiệu của BILL GATES (Nelson và Gailly 1996, tr. 97); bảy chữ A và `EOS`; mô hình nguyên a 1, b 2, c 7 của Ví dụ 10.20.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`ast`, `collections`, `contextlib`, `fractions`, `heapq`, `inspect`, `itertools`, `math`, `random`, `re`).
- Không cần cài thêm gói, không cần mạng.
- Chi phí là số đếm theo mô hình của ghi chú (phép heap, lượt của CẬP-NHẬT-CÂY, lượt chuẩn hóa, số bit), không phải thời gian đo trên máy.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | số đếm A–E và danh sách đánh số lá E, D, C, B, A; mã của Ví dụ 10.3, mã Shannon–Fano, mã a, b, c, d; cây của Ví dụ 10.11 và 10.14; mô hình BILL GATES, bảy chữ A và `EOS`, mô hình nguyên của Ví dụ 10.20; `mo_hinh_so_thuc`, `mo_hinh_nguyen` tính $F(s)$, $G(s)$, $N$ | mọi mục |
| `bo_dem.py` | bộ đếm `BoDem`; `dem_trong_mo_dun` đếm số lần gọi một hàm của mô-đun mà không sửa thân hàm | Mục 2, 3 |
| `huffman.py` | VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO, GHÉP, ĐỘ-SÂU-LÁ, DỰNG-MÃ, HUFFMAN; tổng Kraft, khoảng mã, lượng tin, entropy, chi phí; giải mã tiền tố, mọi cách đọc một dòng bit; độ dài Shannon; mã Shannon–Fano; vết các lượt của Ví dụ 10.8; bản có bộ đếm phép heap; mọi cây đầy đủ, mọi cây Huffman khi phá hòa tùy ý, chi phí tối ưu bằng vét cạn | Mục 1, 2 |
| `huffman_thich_nghi.py` | lớp `Cay`; NÚT-CUỐI-KHỐI, ĐỔI-NÚT, CẬP-NHẬT-CÂY, `ma_tu`, THÊM-LÁ, MÃ-HÓA-THÍCH-NGHI, GIẢI-MÃ-THÍCH-NGHI; kiểm tính chất anh em trên danh sách vị trí; vết một lần CẬP-NHẬT-CÂY; dựng cây theo thứ tự lấy ra khỏi heap; CO-VÀ-DỰNG-LẠI; bộ mã và bộ giải mã có bước co; mọi lần chạy Huffman; tính chất anh em trên cây không có danh sách; bộ giải mã thiếu phép đổi; số Fibonacci | Mục 3, Đọc thêm, Tình huống 10.3 |
| `ma_so_hoc.py` | THU-HẸP, CHỌN-ĐIỂM, MÃ-HÓA-SỐ-HỌC, TÌM-KÝ-HIỆU, GIẢI-MÃ-SỐ-HỌC; khoảng chuỗi sau từng ký hiệu; các giá trị $\zeta$ của bộ giải mã; bộ giải mã dừng sau $n$ ký hiệu; chuỗi bit ngắn nhất có khoảng mã nằm trong khoảng chuỗi | Mục 4 |
| `ma_so_nguyen.py` | hằng `R`, `Q`; THU-HẸP-NGUYÊN, PHÁT-BIT, CHUẨN-HÓA, KẾT-THÚC-DÒNG, MÃ-HÓA-NGUYÊN, TÌM-SỐ-ĐẾM, GIẢI-MÃ-NGUYÊN; `thanh_ghi` đổi số bit $R$ trong một khối `with`; trường hợp chuẩn hóa của một trạng thái; vết của Ví dụ 10.20; cận của Mệnh đề 10.41; bộ mã năm chữ số thập phân của Ví dụ 10.19 | Mục 5, Tình huống 10.1 |
| `check_practice.py` | kiểm tra tự chạy: so thân hàm với khối mã của ghi chú, chạy lại các khối mã và các ví dụ trong chú thích, tái tạo mọi con số, bảng và vết của ghi chú, các bài tập cuối mục, câu hỏi tự kiểm tra, tình huống, câu hỏi ôn cuối chương | mọi mục |

Hai mươi sáu hàm, một lớp và hai hằng của chín khối mã trong ghi chú được chép nguyên văn: `vun_heap`, `lay_dinh`, `day_vao`, `ghep`, `do_sau_la`, `dung_ma`, `huffman` (Mục 2.2); `Cay`, `nut_cuoi_khoi`, `doi_nut`, `cap_nhat_cay`, `ma_tu` (Mục 3.2); `them_la`, `ma_hoa_thich_nghi`, `giai_ma_thich_nghi` (Mục 3.3); `thu_hep`, `chon_diem`, `ma_hoa_so_hoc`, `tim_ky_hieu`, `giai_ma_so_hoc` (Mục 4.2); `R`, `Q`, `thu_hep_nguyen`, `phat_bit`, `chuan_hoa`, `ket_thuc_dong`, `ma_hoa_nguyen`, `tim_so_dem`, `giai_ma_nguyen` (Mục 5.2). Các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| DỰNG-MÃ (Định lý 10.11(b), Thuật toán 10.14) | `dung_ma` | `huffman.py` |
| HUFFMAN, VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO, GHÉP, ĐỘ-SÂU-LÁ (Thuật toán 10.14) | `huffman`, `vun_heap`, `lay_dinh`, `day_vao`, `ghep`, `do_sau_la` | `huffman.py` |
| CẬP-NHẬT-CÂY, NÚT-CUỐI-KHỐI, ĐỔI-NÚT (Thuật toán 10.23) | `cap_nhat_cay`, `nut_cuoi_khoi`, `doi_nut` | `huffman_thich_nghi.py` |
| THÊM-LÁ (Thuật toán 10.26) | `them_la` | `huffman_thich_nghi.py` |
| CO-VÀ-DỰNG-LẠI (Thuật toán 10.26) | `co_va_dung_lai` (phần thêm của gói) | `huffman_thich_nghi.py` |
| MÃ-HÓA-THÍCH-NGHI, GIẢI-MÃ-THÍCH-NGHI (Thuật toán 10.26) | `ma_hoa_thich_nghi`, `giai_ma_thich_nghi` (bỏ qua bước co); `ma_hoa_thich_nghi_co`, `giai_ma_thich_nghi_co` (đủ các bước, ngưỡng `W_max`) | `huffman_thich_nghi.py` |
| THU-HẸP, CHỌN-ĐIỂM, MÃ-HÓA-SỐ-HỌC, TÌM-KÝ-HIỆU, GIẢI-MÃ-SỐ-HỌC (Thuật toán 10.32) | `thu_hep`, `chon_diem`, `ma_hoa_so_hoc`, `tim_ky_hieu`, `giai_ma_so_hoc` | `ma_so_hoc.py` |
| THU-HẸP-NGUYÊN, PHÁT-BIT, CHUẨN-HÓA, KẾT-THÚC-DÒNG, MÃ-HÓA-NGUYÊN (Thuật toán 10.37) | `thu_hep_nguyen`, `phat_bit`, `chuan_hoa`, `ket_thuc_dong`, `ma_hoa_nguyen` | `ma_so_nguyen.py` |
| TÌM-SỐ-ĐẾM, GIẢI-MÃ-NGUYÊN (Thuật toán 10.37) | `tim_so_dem`, `giai_ma_nguyen` | `ma_so_nguyen.py` |

## Quy ước

- Chuỗi bit là chuỗi ký tự `0`, `1`, bit cao bên trái. Ký hiệu là chuỗi; khoảng trắng của BILL GATES viết `" "`.
- Cây thích nghi lưu theo vị trí: chỉ số 0 ứng với #1, chỉ số cuối là gốc. Trong mỗi cặp anh em, nút ở chỉ số chẵn (vị trí lẻ) nhận bit 1 (Ví dụ 10.11).
- `danh_sach(cay)` ghi tên nút trong là cặp tên hai con; con là nút trong được ghi bằng vị trí `#j`.
- Thứ tự ký hiệu của mô hình là thứ tự khóa của từ điển `p`, `F`, `G`, `f`.
- Mã số học với số thực dùng `Fraction`, nên mọi khoảng và mọi giá trị $\zeta$ là số đúng.
- `R`, `Q` là hằng của `ma_so_nguyen.py` như trong ghi chú; `with thanh_ghi(6): ...` cho các hàm của ghi chú chạy với $R=6$, rồi trả lại $R=16$.
- Các phép kiểm ngẫu nhiên dùng hạt giống cố định.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-10/code`:

```bash
python3 check_practice.py                          # mọi phép kiểm, in kết quả từng mục (khoảng 15 giây)
python3 check_practice.py -q                       # chỉ in dòng kết luận
python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN      # so thân hàm với một bản ghi chú khác
python3 huffman.py                                 # Mục 1.1; Ví dụ 10.3, 10.4, 10.6, 10.7, 10.8; Shannon-Fano
python3 huffman_thich_nghi.py                      # Ví dụ 10.11 đến 10.15; câu hỏi tự kiểm tra Mục 3
python3 ma_so_hoc.py                               # Ví dụ 10.16, 10.17, 10.18
python3 ma_so_nguyen.py                            # Ví dụ 10.19, 10.20
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 10 đều đạt.` Các số được kiểm:

- Khối mã: 26 hàm, 1 lớp và 2 hằng của chín khối `python fold` trong `../lecture-note.md` trùng thân với gói; chín khối chạy nối tiếp không in gì, và 7 ví dụ trong chú thích cho đúng kết quả ghi (mã Huffman A–E; trọng số sau bốn lần tăng A; `'a'`; `'011101'` và chiều ngược; `'011001'` và `'cbb'`).
- Câu hỏi ôn nhanh: 3 bit; heap còn 4 phần tử; $-3$; 14.
- Mục 1: Ví dụ 10.1 (312, 117 bit; 38%); `1011` đọc thành aba, ad, ca; Mệnh đề 10.2 ($2^n-1$ chuỗi ngắn hơn; 8 và 7); Ví dụ 10.2 ($6{,}64$; $0{,}074$); Ví dụ 10.3 (ACBE); bảng 117, 102, 89, 87; Ví dụ 10.4 ($I(s)$, $f_sI(s)$; $85{,}25$; $2{,}186$); Ví dụ 10.5 ($4{,}386$; 8 bit); Bài tập 10.1; câu hỏi tự kiểm tra (6 bit); bộ độ dài $(1,1,2)$.
- Mục 2.1: Mệnh đề 10.9 trên mã A–E; mã `0`, `01`; Định lý 10.11 trên mọi bộ độ dài tăng với $k\le6$, độ dài $\le5$; Ví dụ 10.6 (bốn tổng Kraft; bảng $z_i$, từ mã, khoảng mã; `11`); mã a, b, c, d; Định lý 10.12, 10.13 trên 300 bảng số đếm; trường hợp dấu bằng; mã `0`, `01`, `10`, `11` ($1{,}5$; $1{,}75$; $1{,}25$); Ví dụ 10.7 (102 bit; $124{,}25$).
- Mục 2.2: Shannon–Fano (22 và 17; 89 bit); Ví dụ 10.8 (bốn lượt của bảng; $z$; 87 bit); khóa thiếu số thứ tự báo `TypeError`.
- Mục 2.3: Ví dụ 10.9 (107; $\Delta=20$); Định lý 10.18 và Hệ quả 10.19 bằng vét cạn, với mọi cách phá hòa; Ví dụ 10.10 ($2{,}231$; $3{,}186$; $1{,}75$); Mệnh đề 10.20 với $k=257$ (513 LẤY-ĐỈNH, 256 ĐẨY-VÀO); Bài tập 10.2, 10.3, 10.4 (89; $83{,}69$; $5{,}3$); câu hỏi tự kiểm tra; $65\,280$ và $1\,305\,600$ byte.
- Mục 3.1: Ví dụ 10.11; Định lý 10.22 trên mọi cây với $k'\le6$ lá; cây A1 | (B2 | (C2, D2)) (17 so với 14).
- Mục 3.2: Ví dụ 10.12, 10.13 (từng lượt của hai bảng; danh sách sau mỗi lần tăng; độ dài từ mã); bất biến (I3) giữa chừng; Bổ đề 10.24 và Định lý 10.25 trên mọi lần chạy Huffman với tối đa năm lá trọng số 1–4 và trên dãy ngẫu nhiên có lá mới nặng 0.
- Mục 3.3: Ví dụ 10.14, 10.15; cây $1,1,3,3,6$ co làm tròn lên; Bài tập 10.5; phép co giữ `ESCAPE`, `EOS` và lá nặng 0; Mệnh đề 10.27 trên 300 thông điệp, có và không có bước co; Mệnh đề 10.28 (số lượt của CẬP-NHẬT-CÂY; gốc sau khi co; $16\,513$; $16\,255$); câu hỏi tự kiểm tra (`1` `01100001` `1`); $0{,}469$ và $0{,}531$.
- Mục 4: Ví dụ 10.16 (mười hàng $a_t$, $w_t$; $31{,}22$ bit); Mệnh đề 10.31 với $n\le4$; Ví dụ 10.17 ($\lambda=6$; $29{,}08$; `011101`; tám giá trị $\zeta$); BILL GATES (33 bit; $\zeta=0$); Mệnh đề 10.33 trên 63 thông điệp có `EOS`; Ví dụ 10.18; Định lý 10.34 trên 300 thông điệp; Hệ quả 10.35 bằng kỳ vọng đúng với $n\le6$; Bài tập 10.6 (bbc); câu hỏi tự kiểm tra; 20 ký hiệu vượt 64 bit.
- Mục 5: Ví dụ 10.19 (mười hàng; $0{,}25721677520$); tràn dưới ($43\,449$, $38\,100$); Ví dụ 10.20 (bảy hàng; `011001`; hai ký hiệu đầu của bộ giải mã); Bổ đề 10.38 ($0{,}38398$; $0{,}41198$); Bổ đề 10.39 và điểm của KẾT-THÚC-DÒNG trên mọi trạng thái dừng với $R=6$; Mệnh đề 10.40 trên mọi thông điệp dài tới 5 với $R=6$; Mệnh đề 10.40 và cận của Mệnh đề 10.41 trên 1 500 thông điệp ngẫu nhiên với $R=16$; ví dụ $1\,000$ chữ a ($12\,415$; $0{,}585$; $13\,002$; $12\,501$); câu hỏi tự kiểm tra; Bài tập 10.7; $15{,}5$ bit.
- Đọc thêm: số Fibonacci; sáu lá $1,1,1,2,3,5$; Nhận xét 10.43 trên mọi cây Huffman nhỏ; từ mã dài tới 21 bit.
- Tình huống 10.1 ($22{,}81$ bit; $\lambda=24$; bộ mã nguyên với $R=16$), 10.3 (chữ A thứ ba bị đọc thành D); câu hỏi ôn cuối chương ($1{,}5$; 20 bit so với $1{,}48$ bit).

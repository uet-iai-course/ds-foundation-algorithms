# Thực hành 04 — PageRank theo chủ đề, liên kết rác và HITS

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 04. Các đồ thị lấy từ Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (MMDS), Chương 5: đồ thị bốn trang (Hình 5.1, Hình 5.15), đồ thị năm trang (Hình 5.18), chuỗi trang (Hình 5.9); đồ thị bảy trang (đồ thị bốn trang gắn một cụm thao túng) và đồ thị hai liên kết rời nhau do ghi chú dựng.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`fractions`, `math`, `random`, `sys`).
- Không cần cài thêm gói, không cần mạng. Gói tự chứa: `ham_bai_03.py` là bản chép các hàm của gói Bài 03 mà Bài 04 gọi lại.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `do_thi.py` | Các đồ thị của ghi chú, mỗi đồ thị là từ điển trang → danh sách đích; ma trận kề $L$ | mọi mục |
| `ham_bai_03.py` | Các hàm của Bài 03: chia điểm, đo thay đổi, phép lặp lũy thừa, tổng nút cụt, PageRank; bộ đếm phép toán `DemPhepToan`, `SoDem` | Kiến thức tiên quyết |
| `pagerank_chu_de.py` | PageRank theo chủ đề; phân phối đều trên một tập; trả lời truy vấn bằng các véc-tơ chủ đề | Mục 2, 3 |
| `lien_ket_rac.py` | TrustRank, khối lượng rác; công thức đóng của Mệnh đề 04.12, Hệ quả 04.13, Mệnh đề 04.17 | Mục 4, 5 |
| `hits.py` | Hai lượt của HITS, chuẩn hóa theo giá trị lớn nhất, độ thay đổi, vòng lặp HITS | Mục 6 |
| `diem_co_dinh.py` | Điểm cố định chính xác bằng khử Gauss trên phân số: PageRank theo chủ đề với bù nút cụt theo $u$ hay theo $v$, PageRank với $\beta=1$ | Mục 1–5 |
| `hits_sinh_vien.py` | Khung để sinh viên tự viết `luot_trung_tam` | Thực hành |
| `check_practice.py` | Kiểm tra tự chạy: tái tạo mọi con số, bảng và vết của ghi chú, các Bài tập 04.1–04.5, câu hỏi tự kiểm tra và tình huống | mọi mục |

Chín hàm của các khối mã trong ghi chú (`mot_vong_theo_chu_de`, `pagerank_theo_chu_de`, `trustrank`, `khoi_luong_rac`, `luot_uy_tin`, `luot_trung_tam`, `chuan_hoa_max`, `do_thay_doi_max`, `hits`) được chép nguyên văn; sáu hàm của `ham_bai_03.py` chép nguyên văn từ gói Bài 03; các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| TỔNG-NÚT-CỤT, MỘT-VÒNG, ĐỘ-THAY-ĐỔI, PAGERANK (Bài 03) | `tong_nut_cut`, `mot_vong`, `do_thay_doi`, `pagerank` | `ham_bai_03.py` |
| PAGERANK-THEO-CHỦ-ĐỀ, MỘT-VÒNG-THEO-CHỦ-ĐỀ | `pagerank_theo_chu_de`, `mot_vong_theo_chu_de` | `pagerank_chu_de.py` |
| TRẢ-LỜI-TRUY-VẤN | `tra_loi_truy_van` | `pagerank_chu_de.py` |
| TRUSTRANK | `trustrank` | `lien_ket_rac.py` |
| KHỐI-LƯỢNG-RÁC | `khoi_luong_rac` | `lien_ket_rac.py` |
| HITS, LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM | `hits`, `luot_uy_tin`, `luot_trung_tam` | `hits.py` |
| CHUẨN-HÓA-MAX, ĐỘ-THAY-ĐỔI-MAX | `chuan_hoa_max`, `do_thay_doi_max` | `hits.py` |

## Quy ước

- Phân phối dịch chuyển `v` là từ điển có mặt mọi trang, kể cả trang có trọng số 0; `phan_phoi_deu(G, S, mot)` lập $v_S$.
- Kiểu số theo dữ liệu vào: truyền `beta`, các trọng số của `v` và tham số `mot` kiểu `Fraction` để có số đúng như ghi chú, kiểu `float` để chạy nhanh. Một từ điển điểm chứa số nguyên Python sẽ cho số thực sau phép chia đầu tiên, vì `1 / 2` của Python là `0.5`.
- `pagerank_theo_chu_de` bắt đầu từ `v`, như Thuật toán 04.4; `pagerank` của Bài 03 bắt đầu từ phân phối đều.
- `hits` cần đồ thị có ít nhất một liên kết; trên đồ thị không có liên kết, `chuan_hoa_max` chia cho 0 và Python báo `ZeroDivisionError`.
- Bộ đếm phép toán: bọc điểm, $\beta$ và số một bằng `SoDem(giá trị, DemPhepToan())`; mỗi phép cộng, trừ, nhân, chia, trị tuyệt đối và so sánh được ghi theo tên hàm đang chạy, nên thân các hàm của ghi chú không đổi.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-04/code`:

```bash
python3 check_practice.py              # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q           # chỉ in dòng kết luận
python3 check_practice.py --sinh-vien  # kiểm luot_trung_tam trong hits_sinh_vien.py
python3 pagerank_chu_de.py             # Ví dụ 04.4 bằng phân số, số vòng của bản số thực; Ví dụ 04.7
python3 lien_ket_rac.py                # PageRank, TrustRank và khối lượng rác trên đồ thị bảy trang
python3 hits.py                        # Ví dụ 04.13 bằng phân số; số vòng trên đồ thị năm trang và bốn trang
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 04 đều đạt.` Các số được kiểm:

- Tiên quyết: điểm của A sau một vòng PageRank là $7/20$; $r^*=(9/28,19/84,19/84,19/84)$ và 86 vòng.
- Mục 1 (cùng Mục 4.1, 6.1): $F_{v_S}(u)_{\mathrm A}=1/2$ với $S=\{\mathrm A\}$; $r^*_v=(9/35,59/210,19/105,59/210)$ với $S=\{\mathrm B,\mathrm D\}$; $F_v(v)$ có tổng 2 khi $v=(0,1,0,1)$; PageRank của đồ thị bảy trang, $x=38/1015$, $y=9/29$, $p=31/203$, Mệnh đề 04.12 trên các cụm $m=1,\dots,4$; ba số hạng $190/1827$, $8/63$, $5/63$; $400/111$ và $17/37$; Y có $13/63$ khi dịch chuyển đều (Mệnh đề 04.12 với $x=0$) và $988/8235$ khi C cụt; điểm HITS chưa chuẩn hóa $(6,3,1,4,0)$, rồi 6, 29, 139.
- Mục 2: bảng của Ví dụ 04.4, $\Delta_t=4/5,4/25,8/125,16/625$, hàm trả $(r^3,3)$; 8 vòng với $\tau=10^{-3}$ và 21 vòng với $\tau=10^{-8}$ ở bản số thực, và 20, 22, 23 vòng với $v=u$, $S=\{\mathrm A\}$, $S=\{\mathrm C\}$; tính co và hai cận sai số của Định lý 04.6 trên 30 đồ thị ngẫu nhiên; cận $16/25$ so với sai số thật $8/175$; Bài tập 04.1.
- Chi phí: số phép toán đếm được trong một vòng của PageRank theo chủ đề, của HITS và của phép ghép.
- Mục 3: tính tuyến tính trên 25 đồ thị ngẫu nhiên; Ví dụ 04.6 với hai quy tắc bù nút cụt; Ví dụ 04.7, Bài tập 04.2; $2{,}06\cdot10^{13}$ phép toán, $31\,000$ và $15\,500$ phép toán mỗi truy vấn.
- Mục 4: bảng và giới hạn của Ví dụ 04.10, $\Delta_3=176/1875$; `trustrank(G, T, Fraction(4, 5), 0, 3)` cho Y bằng $26/375$, bản số thực dừng sau 74 vòng; $x_\rho=38/725$, $y_\rho=38/261$ với mọi $m$; với $T=\{\mathrm A\}$, $\mathrm P_1$ dương lần đầu sau 3 vòng với $16/375$; Bài tập 04.3.
- Mục 5: bảng của Ví dụ 04.12; $\sum_ir_is_i=0$ trên 25 đồ thị ngẫu nhiên; các số của Nhận xét 04.22; Bài tập 04.4; $s_{\mathrm Y}=22/243$ và $s=1/15$ ở A, C khi $T=\{\mathrm B,\mathrm D,\mathrm Y\}$; chi phí $2{,}50\cdot10^{12}$, $4{,}99\cdot10^{12}$, $3{,}79\cdot10^{12}$.
- Mục 6: bảng của Ví dụ 04.13, $\Delta=1$ rồi $23/174$, 7 vòng ở bản số thực; $h^t=N\big((LL^{\mathsf T})^t\mathbf 1\big)$; $\lambda_1=(5+\sqrt{21})/2$, $h^*$, $a^*$ của Ví dụ 04.14; sai số $0{,}167$, $0{,}056$, $0{,}023$ và tỷ số $0{,}42$; các véc-tơ riêng của $\nu=2,1,0$; Ví dụ 04.15; Bài tập 04.5; câu hỏi tự kiểm tra (bỏ $\mathrm C\to\mathrm E$, thêm $\mathrm E\to\mathrm A$, $h^2$ từ $(LL^{\mathsf T})^2\mathbf 1$).
- Đọc thêm: $\kappa\approx0{,}4174$, $\eta\approx0{,}7242$, 9 vòng; thành phần vuông góc sau 9 vòng khoảng $1{,}1\cdot10^{-4}$.
- Tình huống 04.1–04.3 và câu hỏi ôn cuối chương.
- Bài tập 04.6–04.9 của `exercises.md`: $y=67/1015$, $p=279/1015$ (04.6); $y=317/1421$, $p=279/1421$, các hệ số $460/171$ và $17/57$ (04.7); $y=335/2843$, $p=279/2843$ (04.8); $h^t=(1,2^{-t},\dots,2^{-t},0)$ và $a^t=(1,1,2^{-(t-1)},\dots,2^{-(t-1)})$ trên chuỗi có khuyên (04.9).
- Bài tập 04.10, 04.11: các số của mục sau.

## Bài tập thực hành

Hai bài thực hành của `exercises.md` dùng gói này; chạy từ thư mục `code`.

**Bài tập 04.10** (viết lượt trung tâm và chạy HITS).

- (a) Viết thân hàm `luot_trung_tam` trong `hits_sinh_vien.py` theo LƯỢT-TRUNG-TÂM của Thuật toán 04.24, rồi chạy `python3 check_practice.py --sinh-vien`. Chương trình so hàm của bạn với hàm của `hits.py` trên bốn đồ thị, chạy HITS với hàm đó và in `luot_trung_tam đạt; HITS trên đồ thị bốn trang dừng sau 10 vòng với tau = 0.001`.
- (b) `hits(do_thi_bon_trang(), 1e-3, 100, 1.0)` trả 10 vòng, $h$ in thành `A=1.0000, B=0.3928, C=0.1033, D=0.7105` và $a$ thành `A=0.2907, B=1.0000, C=1.0000, D=0.8148`; với năm chữ số, hiệu lớn nhất với giới hạn của Bài tập 04.5 là $0{,}39275-0{,}39194=0{,}00081$ ở B của $h$ và $0{,}29074-0{,}28917=0{,}00157$ ở A của $a$.
- (c) `hits(chuoi_co_khuyen(n), 1e-3, 100, 1.0)` với $n=1,\dots,5$ dừng sau 1, 2, 10, 10, 10 vòng; với $n\ge3$, các trang giữa có $h=2^{-10}\approx0{,}0010$ và $a=2^{-9}\approx0{,}0020$.

**Bài tập 04.11** (khối lượng rác bằng gói mã), với `khoi_luong_rac(G, T, 0.8, 1e-12, 1000, 1.0)`.

- (a) Đồ thị bốn trang, $T=\{\mathrm B\}$: `A=0.162, B=-0.582, C=0.302, D=0.050`, đúng các phân số của Bài tập 04.4 tới ba chữ số.
- (b) Đồ thị bảy trang, hai chữ số: với $T=\{\mathrm B,\mathrm D\}$, `A=-0.40, B=-1.47, C=-0.40, D=-1.47, Y=0.53, P1=0.62, P2=0.62`; với $T=\{\mathrm C\}$, `A=-0.20, B=0.41, C=-1.73, D=0.41, Y=0.09, P1=0.26, P2=0.26`.
- (c) Với $T=\{\mathrm C\}$, $x_\rho=74/725$ và $y_\rho=74/261$; tổng $\sum_ir^*_is_i$ bằng 0.

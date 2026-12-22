# Thực hành 03 — PageRank: mô hình và tính toán

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 03. Các đồ thị lấy từ Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (MMDS), Chương 5: đồ thị bốn trang (Hình 5.1), biến thể C cụt (Hình 5.3), biến thể bẫy C (Hình 5.6), hai mức nút cụt (Hình 5.4), Hình 5.7 (bài 5.1.1, 5.1.2), nhóm trang liên kết đôi một và trang đích chung của Bài tập 03.2 (bài 5.1.3, Hình 5.8), chuỗi trang của Bài tập 03.4, 03.5 (bài 5.2.4, 5.1.6, Hình 5.9). Đồ thị đường ba trang là đồ thị của Ví dụ 03.7 trong ghi chú.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`fractions`, `itertools`, `math`, `random`, `sys`).
- Không cần cài thêm gói, không cần mạng, không cần cụm máy: MapReduce được mô phỏng trên một máy.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `do_thi.py` | Các đồ thị của ghi chú, mỗi đồ thị là từ điển trang → danh sách đích | mọi mục |
| `lap_luy_thua.py` | Phép lặp lũy thừa, bù nút cụt, PageRank có bước dịch chuyển; bộ đếm phép toán `DemPhepToan`, `SoDem` | Mục 2, 3 |
| `mot_vong_mapreduce.py` | Một vòng MapReduce trên danh sách liên kết ra, chia $k^2$ khối, gộp theo hàng khối; bộ đếm byte `DemByte` | Mục 4, 5 |
| `diem_co_dinh.py` | Điểm cố định chính xác bằng khử Gauss trên phân số, công thức không bù, loại nút cụt đệ quy | Mục 3.3, Đọc thêm |
| `check_practice.py` | Kiểm tra tự chạy: tái tạo mọi con số, bảng và vết của ghi chú, các Bài tập 03.1–03.5 và câu hỏi tự kiểm tra | mọi mục |

Mười một hàm của các khối mã trong ghi chú (`mot_vong`, `do_thay_doi`, `lap_luy_thua`, `tong_nut_cut`, `mot_vong_bu`, `mot_vong_dich_chuyen`, `pagerank`, `map_lien_ket`, `combine_cong`, `reduce_hoan_tat`, `mot_vong_mapreduce`) được chép nguyên văn; các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI | `lap_luy_thua`, `mot_vong`, `do_thay_doi` | `lap_luy_thua.py` |
| TỔNG-NÚT-CỤT, MỘT-VÒNG-BÙ | `tong_nut_cut`, `mot_vong_bu` | `lap_luy_thua.py` |
| PAGERANK, MỘT-VÒNG-DỊCH-CHUYỂN | `pagerank`, `mot_vong_dich_chuyen` | `lap_luy_thua.py` |
| MỘT-VÒNG-MAPREDUCE, MAP-LIÊN-KẾT, REDUCE-HOÀN-TẤT; Combine cộng | `mot_vong_mapreduce`, `map_lien_ket`, `reduce_hoan_tat`, `combine_cong` | `mot_vong_mapreduce.py` |
| MỘT-VÒNG-THEO-KHỐI, MAP-KHỐI; biểu diễn khối | `mot_vong_theo_khoi`, `map_khoi`, `chia_khoi` | `mot_vong_mapreduce.py` |
| MỘT-VÒNG-THEO-HÀNG-KHỐI | `mot_vong_theo_hang_khoi` | `mot_vong_mapreduce.py` |
| LOẠI-NÚT-CỤT | `loai_nut_cut` | `diem_co_dinh.py` |

## Quy ước

- Tham số `mot` của `lap_luy_thua` và `pagerank` chọn kiểu số: `Fraction(1)` (mặc định) cho số học chính xác, `1.0` cho số thực dấu phẩy động. Truyền $\beta$ dưới dạng `Fraction(4, 5)` khi muốn kết quả chính xác.
- Bộ đếm phép toán: bọc điểm, $\beta$ và số một bằng `SoDem(giá trị, DemPhepToan())`; mỗi phép cộng, trừ, nhân, chia, trị tuyệt đối được ghi theo tên hàm đang chạy, nên thân các hàm của ghi chú không đổi.
- Mô hình byte (Mệnh đề 03.19, 03.24): 8 byte mỗi điểm, 4 byte mỗi mã trang hay bậc ra, 12 byte mỗi cặp trung gian; mã nguồn của một bản ghi trong danh sách liên kết ra suy từ thứ tự bản ghi, còn bản ghi khối ghi cả mã nguồn và bậc. Bộ nhớ một tác vụ không kể bộ đệm $B_{\text{buf}}$.
- Trong `DemByte.theo_khoi`, cả $k^2$ tác vụ đều đọc đoạn $r_b$, kể cả tác vụ của khối rỗng, như công thức $I=S_{\text{blocks}}+8kn$.
- Các đoạn trang truyền vào dưới dạng danh sách $k$ danh sách trang, rời nhau và phủ mọi trang.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-03/code`:

```bash
python3 check_practice.py          # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q       # chỉ in dòng kết luận
python3 lap_luy_thua.py            # Ví dụ 03.6 bằng phân số; số vòng của PageRank trên bốn đồ thị
python3 mot_vong_mapreduce.py      # Ví dụ 03.13-03.16: điểm, số cặp, I, H, bộ nhớ, số cạnh mỗi tác vụ
python3 mot_vong_mapreduce.py 4    # như trên, chia bốn trang thành k = 4 đoạn
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 03 đều đạt.` Các số được kiểm:

- Mục 1: $d=(3,2,1,2)$; một vòng từ $u$ cho $(3/8,5/24,5/24,5/24)$; ghi thẳng vào $r$ theo thứ tự A, B, C, D cho tổng $9/8$; $8\cdot10^{18}$ và $1{,}6\cdot10^{10}$ byte.
- Mục 2: ma trận $M_0$ của Ví dụ 03.5; ghi thẳng theo thứ tự D, C, B, A cho tổng $83/96$; $\Delta_t=2^{-(t+2)}$; dừng sau 9 vòng với $\tau=10^{-3}$, $r^9_{\mathrm A}=683/2048$, sai số $1/3072$; mỗi vòng $m=8$ phép cộng qua cạnh và $n=4$ phép trừ; tổng $19/48$ ở biến thể C cụt, $205/288$ ở bẫy C, $\Delta_t=2/3$ trên đồ thị đường; Bài tập 03.1.
- Mục 3: bù nút cụt $3/16$, $13/64$, $51/256$ và giới hạn $(1/5,4/15,4/15,4/15)$; $7/20$, $13/60$; $\tau=0{,}1$ trả $(r^2,2)$; bảng ba đồ thị của Ví dụ 03.10; số vòng của bản số thực với $\beta=0{,}8$, $\tau=10^{-8}$: 20 (bốn trang), 12 (C cụt), 34 (bẫy C), 81 (đường); 21 vòng với $\tau=2{,}5\cdot10^{-9}$; tính co và cận sai số trên 40 đồ thị ngẫu nhiên; $r^*=(9/28,19/84,19/84,19/84)$, $4/175\le8/25$; 86, 118, 138 vòng; Bài tập 03.2.
- Mục 4: $S_{\text{dense}}=128$, $S_{\text{adj}}=48$ byte; các cặp của Ví dụ 03.13 trước và sau Combine; 8 cặp (12 khi không có Combine); $I=112$, $H=144$ và $96$ byte; bốn tác vụ cho $I=176$, $H=144$; Combine áp cả hàm hoàn tất cho tổng $6/5$.
- Mục 5: bốn khối của Ví dụ 03.15, $R=7$, $S_{\text{blocks}}=88$, $I=152$, $H=96$ byte; số cạnh mỗi khối 2, 2, 3, 1; $T_{\text{map}}=3c_e$ trên bốn máy, $4c_e$ trên hai máy; $k=5$; hàng khối cho $H=48$ byte và hai cặp $(\mathrm C,13/60)$, $(\mathrm D,13/60)$ của tác vụ hàng khối 2; Bài tập 03.3, 03.4.
- Đọc thêm: thứ tự xóa $(\mathrm E,\mathrm C)$ và điểm khôi phục của Ví dụ 03.17; Bài tập 03.5; $\sigma=18/37$ của Mệnh đề 03.32.
- Tình huống và câu hỏi ôn cuối chương: $\tau\approx1{,}76\cdot10^{-9}$, 118 vòng, $r^2=(41/300,53/300,51/100,53/300)$ trên bẫy C, $1{,}66\cdot10^{12}$ byte.

## Bài tập thực hành

Bài tập 03.11 và 03.12 trong `exercises.md` dùng gói này:

- Bài tập 03.11: `hinh_5_7()`, `do_thi_duong_ba_trang()` của `do_thi.py`; `mot_vong`, `mot_vong_dich_chuyen`, `lap_luy_thua`, `pagerank` của `lap_luy_thua.py`, với `mot=1.0` cho bản số thực;
- Bài tập 03.12: `chia_khoi` của `mot_vong_mapreduce.py` trên `bien_the_c_cut()`, và lệnh `python3 mot_vong_mapreduce.py k` với $k=1,2,4$.

Các đoạn mã của hai bài chạy từ thư mục `2627-1/materials/lec-03/code`.

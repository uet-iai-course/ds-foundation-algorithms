# Thực hành 02 — Mô hình tính toán MapReduce

Mã do học phần viết, chạy lại các thuật toán và ví dụ của ghi chú Bài 02 trên một máy. Mỗi tác vụ Map hay Reduce là một lần gọi hàm, chạy tuần tự; bộ đếm ghi lượng dữ liệu theo Định nghĩa 02.2 và Định nghĩa 02.33, không đo thời gian. Các hàm trùng tên và trùng thân với các khối mã của ghi chú.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn. Không cần cài thêm gói, không cần mạng.
- `mapper.py` và `reducer.py` là bản chép của bộ mã `examples/lec-02/hadoop-compose/`; bộ mã đó dựng một cụm Hadoop nhỏ bằng Docker và chạy cùng hai tệp (xem `examples/lec-02/hadoop-compose/README.md`). Gói này chạy chúng bằng ống lệnh trên một máy, không cần Hadoop.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `mapreduce_mo_phong.py` | thủ tục khung và bốn hàm con, Combine; lớp `BoDem`, hàm `cong_viec_co_bo_dem` | 2.3, 3.1 |
| `dem_tu.py` | đếm từ, trung bình cộng bằng trạng thái tổng–số lượng; vết chạy của Ví dụ 02.6, 02.8, 02.9, 02.10 | 2, 3 |
| `ma_tran_vec_to.py` | nhân ma trận–véc-tơ theo hàng và theo dải; Ví dụ 02.11–02.13 | 4, 5 |
| `nhan_ma_tran.py` | nhân hai ma trận bằng một công việc, theo nhóm hàng và nhóm cột, bằng hai công việc; Ví dụ 02.14–02.17 | 6, 7 |
| `mapper.py`, `reducer.py` | hàm Map và hàm Reduce cho Hadoop Streaming; `reducer.py` dùng làm cả Combine | Nhận xét 02.12, 02.26 |
| `check_practice.py` | kiểm tra tự chạy: tái tạo mọi con số của ghi chú | mọi mục |

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| CÔNG-VIỆC-MAPREDUCE, CHIA-ĐẦU-VÀO, CHẠY-MAP, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE | `cong_viec_mapreduce`, `chia_dau_vao`, `chay_map`, `phan_phoi_va_nhom`, `chay_reduce` | `mapreduce_mo_phong.py` |
| CHẠY-MAP-CÓ-COMBINE | `chay_map_co_combine` | `mapreduce_mo_phong.py` |
| MAP-ĐẾM-TỪ, REDUCE-CỘNG | `map_dem_tu`, `reduce_cong` | `dem_tu.py` |
| MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH | `map_trang_thai`, `combine_trang_thai`, `reduce_trung_binh` | `dem_tu.py` |
| NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH | `nhan_ma_tran_vec_to`, `map_tich` | `ma_tran_vec_to.py` |
| NHÂN-THEO-DẢI, CHIA-DẢI | `nhan_theo_dai`, `chia_dai` | `ma_tran_vec_to.py` |
| NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC, MAP-NHÂN-BẢN, REDUCE-TÍCH-VÔ-HƯỚNG | `nhan_ma_tran_mot_cong_viec`, `map_nhan_ban`, `reduce_tich_vo_huong` | `nhan_ma_tran.py` |
| NHÂN-MA-TRẬN-THEO-NHÓM, MAP-THEO-NHÓM, REDUCE-KHỐI | `nhan_ma_tran_theo_nhom`, `map_theo_nhom`, `reduce_khoi` | `nhan_ma_tran.py` |
| NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC, MAP-KHỐI-VUÔNG, REDUCE-TỔNG-BỘ-PHẬN | `nhan_ma_tran_hai_cong_viec`, `map_khoi_vuong`, `reduce_tong_bo_phan` | `nhan_ma_tran.py` |

## Quy ước

- Một dãy cặp là một `list` các `tuple` `(khóa, giá trị)`; chỉ số hàng, cột và nhóm bắt đầu từ 1, số hiệu tác vụ Reduce bắt đầu từ 0.
- `h_mac_dinh` lấy CRC-32 của khóa rồi lấy dư cho $r$, nên cho cùng kết quả ở mọi lần chạy; các ví dụ cần $h$ cụ thể dùng `h_theo_bang`.
- Bộ đếm của `cong_viec_co_bo_dem` và các hàm `do_…`: `I` là tổng đầu vào các tác vụ Map, `so_cap_map` là số cặp Map phát trước Combine, `H` là số cặp gửi tới các tác vụ Reduce, `q` là độ dài lớn nhất của một danh sách $L_\kappa$, `C = I + H`.
- Đếm từ tính mỗi từ của văn bản là một bản ghi đầu vào. Nhân ma trận–véc-tơ tính thêm $N$ (hay $N/\beta$ khi chia dải) thành phần của $v$ cho mỗi tác vụ Map có ít nhất một bản ghi.
- `nhan_ma_tran_hai_cong_viec` và `do_hai_cong_viec` không dùng Combine ở công việc 2, đúng giả thiết của Mệnh đề 02.41; `do_hai_cong_viec(..., combine2=True)` thêm Combine là REDUCE-CỘNG ở công việc 2.
- Số in ra dùng dấu chấm thập phân của Python (`2.5`), còn ghi chú viết $2{,}5$.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-02/code`:

```bash
python3 check_practice.py          # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q       # chỉ in dòng kết luận
python3 dem_tu.py                  # vết chạy đếm từ và trung bình cộng, kèm bộ đếm
python3 ma_tran_vec_to.py          # nhân ma trận–véc-tơ: kết quả, I, H
python3 nhan_ma_tran.py            # ba thuật toán nhân hai ma trận: H, q
printf 'mèo chó mèo\nchó chim\n' | python3 mapper.py | sort | python3 reducer.py
```

Ống lệnh cuối làm việc của Hadoop Streaming trên một máy: `sort` thay cho bước *phân phối và nhóm*, và in `chim 1`, `chó 2`, `mèo 2`, mỗi dòng một cặp cách nhau bằng ký tự tab.

`check_practice.py` cũng so thân từng hàm của gói với các khối ```` ```python fold ```` trong `../lecture-note.md`; tùy chọn `--ghi-chu ĐƯỜNG-DẪN` so với một tệp ghi chú khác.

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục của ghi chú rồi dòng `Mọi phép kiểm của Bài 02 đều đạt.` Các số được kiểm:

- Mục 1: 400 TB, khoảng 132 và 154 ngày trên một máy, $3{,}2$ giờ trên 1000 máy; $15\,625$ khối; $y=(9,8,9,11)$; $AB$ của Ví dụ 02.4.
- Mục 2: vết chạy của Ví dụ 02.6, $I=H=5$, $C=10$; ba đầu ra sai khi bỏ một giả thiết của Mệnh đề 02.13; $T_P$ của Ví dụ 02.7 (15, 8, 6, 8, 15), $S_4=2{,}5$; Bài tập 02.1.
- Mục 3: Ví dụ 02.8 ($H$ từ 5 xuống 4), Ví dụ 02.9 (trung bình cục bộ cho 6), Ví dụ 02.10 ($(15,3)$ cho 5, $H=2=m$), Mệnh đề 02.22; ba bộ đếm 5, 4, 3 của `mapper.py`, `reducer.py`.
- Mục 4: Ví dụ 02.11, 02.12 ($I=32$; $H=16$, có Combine 8); nhóm của cột 4 (tổng 16, khác $y_4=11$); Bài tập 02.2.
- Mục 5: Ví dụ 02.13 ($I=24$); Bài tập 02.3 ($C=40$); $\beta=4$: $I=20$, $H=16$; $\beta\ge125$.
- Mục 6: Ví dụ 02.14 ($H=16$, $q=4$); Mệnh đề 02.36 tại $N=3$, $N=4$; $\rho$ của đếm từ (1 hay $5/2$) và của Thuật toán 02.27 ($\rho=1$, $q=4$); Bài tập 02.4.
- Mục 7: Ví dụ 02.15 ($H=64$, $q=16$), Ví dụ 02.16 ($16+8$ cặp, $q=2$), hai công việc tại $N=4$ ($64+32=96$ cặp, $q=8$), bảng của Ví dụ 02.17; $C$ đủ của hai cách (160 và 160; $4{,}2\cdot10^7$ so với $2{,}02\cdot10^8$); ba thuật toán tại $N=12$.
- Tình huống 02.1, 02.2.

## Phép kiểm ngẫu nhiên

Trên 200 bộ dữ liệu ngẫu nhiên, đếm từ có và không có Combine được so với `collections.Counter`, kèm $I$, $H$ theo Mệnh đề 02.15 và 02.22(a); ba thuật toán nhân hai ma trận và hai thuật toán nhân ma trận–véc-tơ được so với phép nhân trực tiếp.

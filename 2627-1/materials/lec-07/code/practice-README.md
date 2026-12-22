# Thực hành 07 — Chỉ mục hàng xóm gần đúng

Mã do học phần viết, chạy lại các thuật toán và mọi ví dụ có số của ghi chú Bài 07: quét đầy đủ với cấu trúc heap, tìm kiếm chùm trên đồ thị lân cận, đồ thị thế giới nhỏ phân tầng (HNSW), lượng tử hóa tích (PQ) với bảng tra và tệp đảo trên phần dư (IVF-PQ). Dữ liệu là các ví dụ nhỏ do ghi chú dựng (năm điểm, đồ thị bảy đỉnh, mười hai điểm trên đường thẳng, hai đoạn hai chiều, mười sáu điểm và bốn tâm thô) và kho mười tỷ véc-tơ 3072 chiều của Stanford BIODS 271, bài 12, tr.17, chỉ dùng trong các công thức chi phí.

## Môi trường

- Python 3.10 trở lên, chỉ thư viện chuẩn (`ast`, `collections`, `contextlib`, `fractions`, `heapq`, `inspect`, `itertools`, `math`, `random`, `re`).
- Không cần cài thêm gói, không cần mạng, không dùng `numpy` hay Faiss.
- Chi phí là số đếm theo mô hình của ghi chú (phép đo khoảng cách, phép tra bảng, thao tác heap), không phải thời gian đo trên máy.

## Bản đồ tệp

| Tệp | Nội dung | Mục của ghi chú |
|---|---|---|
| `du_lieu.py` | Năm điểm của Ví dụ 07.1; đồ thị bảy đỉnh e, a, b, s, t, u, z; đồ thị bốn đỉnh của Bài tập 07.4; mười hai điểm và ba đồ thị của Ví dụ 07.8; chỉ mục ba tầng của Ví dụ 07.9; ba tâm, hai đoạn, bảng $3\times4$; mười sáu điểm và bốn tâm thô; bốn ứng viên của Ví dụ 07.23 | mọi mục |
| `bo_dem.py` | Bộ đếm `BoDem` và các cách đếm không đổi thân hàm: `kc_dem` (phép đo qua hàm khoảng cách), `MathDem` (phép đo qua `math.dist`), `HeapqDem` (thao tác heap), `BangDem` (phép tra), `va` (tạm thay tên toàn cục của một mô-đun) | Mục 1–5 |
| `quet_day_du.py` | GIỮ-K-NHỎ-NHẤT, QUÉT-ĐẦY-ĐỦ; độ thu hồi bằng phân số; vết heap từng vòng; bản có bộ đếm; tập trả theo tập đã đo; biến thể sai so bằng `<=` | Mục 1, 2.1 |
| `do_thi.py` | TÌM-TRÊN-TẦNG; đi tham lam; kiểm cực tiểu cục bộ; vết từng lượt; bản có bộ đếm; đồ thị ngẫu nhiên | Mục 2 |
| `hnsw.py` | RÚT-TẦNG, CHỌN-LÁNG-GIỀNG, CẮT-BẬC, TÌM-HNSW, CHÈN-HNSW, `duong`; dựng chỉ mục bằng chèn lần lượt; bản có bộ đếm; bản ghi tập đỉnh đã đo ở mỗi tầng; CHỌN-ĐA-DẠNG | Mục 3, Đọc thêm |
| `pq.py` | `binh_phuong`, MÃ-HÓA-PQ, LẬP-BẢNG-TRA, CHẤM-MÃ, QUÉT-MÃ-PQ; mã lượng tử hóa véc-tơ; điểm tái dựng; số bit của mã; vết chấm mã; bản có bộ đếm; k-means nhỏ | Mục 4 |
| `ivf_pq.py` | CHỌN-DANH-SÁCH, TÌM-IVF-PQ; gán danh sách đảo; mã hóa phần dư; vết chấm từng danh sách; bản có bộ đếm | Mục 5 |
| `uoc_tinh.py` | Công thức chi phí và bộ nhớ trên kho mười tỷ véc-tơ: quét đầy đủ, phân phối tầng, bộ nhớ đồ thị phân tầng, cỡ mã PQ, chi phí tệp đảo, bảng chọn chỉ mục | Mục 1, 3, 4, 5, 6, Tình huống |
| `check_practice.py` | Kiểm tra tự chạy: so thân hàm với khối mã của ghi chú, chạy lại các khối mã, tái tạo mọi con số, bảng và vết của ghi chú, các bài tập cuối mục, câu hỏi tự kiểm tra, tình huống, câu hỏi ôn cuối chương và ba bài thực hành của tệp bài tập | mọi mục |

Mười sáu hàm của sáu khối mã trong ghi chú được chép nguyên văn: `giu_k_nho_nhat`, `quet_day_du` (Mục 1.1); `tim_tren_tang` (Mục 2.3); `tim_hnsw`, `duong` (Mục 3.2); `rut_tang`, `chon_lang_gieng`, `cat_bac`, `chen_hnsw` (Mục 3.3); `binh_phuong`, `ma_hoa_pq`, `lap_bang_tra`, `cham_ma`, `quet_ma_pq` (Mục 4.4); `chon_danh_sach`, `tim_ivf_pq` (Mục 5.3). Các hàm còn lại là phần thêm của gói.

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| QUÉT-ĐẦY-ĐỦ, GIỮ-K-NHỎ-NHẤT (Thuật toán 07.2) | `quet_day_du`, `giu_k_nho_nhat` | `quet_day_du.py` |
| TÌM-TRÊN-TẦNG (Thuật toán 07.8) | `tim_tren_tang` | `do_thi.py` |
| TÌM-HNSW (Thuật toán 07.13) | `tim_hnsw` | `hnsw.py` |
| CHÈN-HNSW, RÚT-TẦNG, CHỌN-LÁNG-GIỀNG, CẮT-BẬC (Thuật toán 07.16) | `chen_hnsw`, `rut_tang`, `chon_lang_gieng`, `cat_bac` | `hnsw.py` |
| QUÉT-MÃ-PQ, LẬP-BẢNG-TRA, CHẤM-MÃ, MÃ-HÓA-PQ (Thuật toán 07.27) | `quet_ma_pq`, `lap_bang_tra`, `cham_ma`, `ma_hoa_pq` | `pq.py` |
| TÌM-IVF-PQ, CHỌN-DANH-SÁCH (Thuật toán 07.32) | `tim_ivf_pq`, `chon_danh_sach` | `ivf_pq.py` |
| CHỌN-ĐA-DẠNG (Thuật toán 07.36) | `chon_da_dang` | `hnsw.py` |

## Quy ước

- Chỉ số trong mã đếm từ 0: $y_1$ của Ví dụ 07.1 là chỉ số 0, các đỉnh e, a, b, s, t, u, z là 0, …, 6, điểm $s$ và $a_i$ của đường thẳng là đỉnh 0 và $i$. Ở Mục 5, mã định danh đếm từ 1 như ghi chú ($y_8$ là mã định danh 8).
- Heap cực đại lưu cặp $(-\delta,-i)$ trong `heapq`; mọi kết quả trả về là danh sách cặp (khoảng cách, chỉ số) sắp tăng dần. Ở Mục 4 và 5, khoảng cách trả về là bình phương.
- Tham số `M_td` của `cat_bac` là $M'$ của CẮT-BẬC, `ef_c` của `chen_hnsw` là $ef_c$ của CHÈN-HNSW; phần dư $e(y)=y-\mu_i$ của Mục 5 được tính bằng `hieu(y, tam[i])`.
- Đồ thị là từ điển: `G[v]` là danh sách láng giềng của đỉnh `v`; `kc(q, v)` trả khoảng cách từ `q` tới đỉnh `v`. Chỉ mục phân tầng là từ điển `cm` với `cm['Y']`, `cm['G'][h]`, `cm['vao']`.
- `bo_ma[j]` là danh sách tâm con của đoạn `j`. Ví dụ 07.21 dùng một bộ mã một đoạn chứa đúng mười sáu phần dư, nên mã tái dựng đúng và giá trị chấm là bình phương khoảng cách đúng.
- Bộ đếm theo mô hình chi phí của ghi chú. Các bản `..._co_dem` chạy đúng hàm của ghi chú, chỉ tạm thay `math`, `heapq`, hàm khoảng cách hoặc bảng tra bằng bản có đếm, nên thân hàm không đổi.
- Các phép kiểm ngẫu nhiên dùng hạt giống cố định. Phân phối tầng được kiểm trên một lưới đều 200 000 giá trị $U$ và bằng 100 000 lần gọi `rut_tang`; tần suất được chấp nhận khi lệch khỏi xác suất không quá năm độ lệch chuẩn.
- Kết quả in ra dùng dấu chấm thập phân.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-07/code`:

```bash
python3 check_practice.py      # mọi phép kiểm, in kết quả từng mục
python3 check_practice.py -q   # chỉ in dòng kết luận
python3 quet_day_du.py         # Ví dụ 07.1, 07.2; bảng vết heap
python3 do_thi.py              # Ví dụ 07.5; vết tìm kiếm chùm với ef = 1, 2, 3
python3 hnsw.py                # Ví dụ 07.8, 07.9, 07.11, 07.23
python3 pq.py                  # Ví dụ 07.13, 07.14, 07.16, 07.17
python3 ivf_pq.py              # Ví dụ 07.19, 07.21; Bài tập 07.9
python3 uoc_tinh.py            # số liệu kho mười tỷ véc-tơ
```

## Kết quả mong đợi

`check_practice.py` in một dòng cho mỗi mục rồi dòng `Mọi phép kiểm của Bài 07 đều đạt.` Các số được kiểm:

- Khối mã: 16 hàm của sáu khối `python fold` trong `../lecture-note.md` trùng thân với gói; sáu khối chạy nối tiếp in sáu dòng khớp chú thích trong ghi chú.
- Mở đầu, tiên quyết: $3{,}072\cdot10^{13}$ phép nhân cộng; câu hỏi ôn nhanh ($12\,288$ byte; $3{,}0$ rời heap, gốc mới $2{,}5$; $\mathbb E[X]=1$).
- Mục 1: $30{,}72$ s, $122{,}88$ TB, $3072$ và $20{,}48$ lần; Ví dụ 07.1, 07.2 ($2/3$); bảng vết heap năm vòng (5 phép đo, 3 lần chèn, 2 lần thay gốc); Mệnh đề 07.3 trên dữ liệu ngẫu nhiên có khoảng cách bằng nhau; Ví dụ 07.3 ($3{,}26\cdot10^6$, $0{,}033\%$), 07.4 (600 byte); Bài tập 07.1, 07.2; câu hỏi tự kiểm tra.
- Mục 2: Mệnh đề 07.4; Ví dụ 07.5 (dừng ở b sau 4 phép đo); Mệnh đề 07.7; bảng vết bảy lượt của Ví dụ 07.6; Ví dụ 07.7 (dừng ở lượt 4); 4, 4, 7 phép đo với $ef=1,2,3$; Mệnh đề 07.9, Hệ quả 07.10 và trường hợp biên của Thuật toán 07.8 trên 500 đồ thị ngẫu nhiên; Bài tập 07.3, 07.4; câu hỏi tự kiểm tra.
- Mục 3: Ví dụ 07.8 (6, 3, 6 bước); Ví dụ 07.9 (đường đi ở hai tầng trên, vết tầng 0, $3+4+5=12$ phép đo so với 9 của tìm kiếm chùm và 8 của đi tham lam trên tầng 0); đường thẳng $N=2^n$ điểm với tầng $h$ gồm các bội của $2^h$ (mỗi tầng trên nhiều nhất một bước và bốn phép đo, tổng không quá $4\log_2N$); Hệ quả 07.14 và bậc tối đa của Mệnh đề 07.18 trên chỉ mục dựng bằng `chen_hnsw`; Mệnh đề 07.15; Ví dụ 07.10; Ví dụ 07.11 (tập $W$, đỉnh mở và đỉnh đo ở mỗi tầng, cạnh mới, bậc); Nhận xét 07.17; Ví dụ 07.12 ($33{,}07$; $264{,}5$; $12\,552{,}5$ byte; $125{,}5$ TB; $97{,}9\%$); Nhận xét 07.19 ($52{,}8$; $388{,}1$); Bài tập 07.5 ($64{,}43$ và $61{,}23$ GB; $51{,}2$ GB véc-tơ, ngưỡng 32 mã định danh), 07.6; câu hỏi tự kiểm tra (TÌM-HNSW với $q=2{,}4$ trả $\{a_2,a_3\}$ sau 11 phép đo).
- Mục 4: Mệnh đề 07.20; Ví dụ 07.13, 07.14; Mệnh đề 07.24 (a) bằng vét cạn trên tập tích; Ví dụ 07.15; Mệnh đề 07.26 và Ví dụ 07.16 ($0{,}31$; $0{,}5568$; $0{,}2646$; $0{,}2922\le0{,}4243$); Ví dụ 07.17 (8 lần tra, $y_1$ và $y_3$); Mệnh đề 07.28; Ví dụ 07.18; Bài tập 07.7, 07.8; câu hỏi tự kiểm tra; hai điều kiện Lloyd của Nhận xét 07.22 với `kmeans_nho`.
- Mục 5: Ví dụ 07.19, 07.20 ($1{,}25$ và $31{,}25$); Mệnh đề 07.31; Ví dụ 07.21 (vết hai danh sách, 8 lần chấm, độ thu hồi 1); Mệnh đề 07.33 (a) với bộ mã học bằng k-means; Ví dụ 07.22 ($3{,}63$ ms; $5{,}2$ TB; $1{,}23$ GB); Bài tập 07.9 ($3/4$, $5/6$, $1$), 07.10; câu hỏi tự kiểm tra.
- Mục 6: bảng chọn chỉ mục; Bài tập 07.11 ($m=256$; $2{,}64$ TB; $2{,}0$ ms); câu hỏi tự kiểm tra ($b\le964$).
- Đọc thêm: Ví dụ 07.23 (CHỌN-ĐA-DẠNG chọn $\{v_1,v_4\}$).
- Tình huống 07.1, 07.2 ($8{,}15$ so với $2{,}44$, gấp $3{,}34$ lần; $31{,}74$; $4\,202$; $2{,}38$ lần; bất đẳng thức $\sum_i|L_i|^2/N\ge N/k_c$ trên cỡ danh sách ngẫu nhiên) và câu hỏi ôn cuối chương.
- Tệp bài tập: ba bài thực hành 07.17 (bảng $F$, $k_c$ tốt nhất, ranh giới $1\,092$; $17\,476$; $279\,620$), 07.18 (bốn điểm tái dựng; $0{,}18$; $13{,}78$; $7{,}38$; $6{,}58$), 07.19 (bảng bốn giá trị $\mathit{nprobe}$; $8+36\,\mathit{nprobe}$ phép tính).

## Nhiệm vụ thực hành

Ba bài thực hành của tệp bài tập Bài 07 chạy gói này từ thư mục `code`. Bài tập 07.12–07.16 chạy sổ thực hành Princeton COS 597A với NumPy và Faiss, không dùng gói này.

| Bài tập | Tệp, hàm | Việc | Kết quả mong đợi |
|---|---|---|---|
| 07.17 | `uoc_tinh.ivf_pq` | $F(k_c)=$ `chon`$/D+$ `n_c` với $\mathit{nprobe}=15$, $D=64$, $k_c\in\{64,256,1024,4096\}$, $N=2^{10},\ldots,2^{24}$ | $k_c$ tốt nhất: 64 ($2^{10}$), 256 ($2^{11}$–$2^{14}$), 1024 ($2^{15}$–$2^{18}$), 4096 ($2^{19}$–$2^{24}$); tại $2^{20}$: $245\,824$; $61\,696$; $16\,384$; $7\,936$ |
| 07.18 | `du_lieu.hai_doan`, `pq.binh_phuong`, `pq.ma_hoa_pq` | ghép tâm con của bốn mã; bình phương khoảng cách từ $x$ | $(0;2\,|\,3;0)$, $(2;0\,|\,0;0)$, $(0;2\,|\,0;0)$, $(2;0\,|\,3;0)$; $0{,}18$; $13{,}78$; $7{,}38$; $6{,}58$; mã $(0,1)$ |
| 07.19 | `du_lieu.muoi_sau_diem`, `ivf_pq.hieu`, `ivf_pq.ma_vq`, `ivf_pq.lap_tep_dao`, `ivf_pq.tim_ivf_pq_co_dem` | $K=3$, $\mathit{nprobe}=1,\ldots,4$; $\operatorname{recall@}1$, $\operatorname{recall@}3$; bốn số đếm | $\{y_8,y_7,y_5\}$ rồi $\{y_8,y_3,y_7\}$; $\operatorname{recall@}3$: $2/3$, 1, 1, 1; số đếm $(4,n,4n,4n)$ với $n=\mathit{nprobe}$; tổng $8+36n$ phép tính |

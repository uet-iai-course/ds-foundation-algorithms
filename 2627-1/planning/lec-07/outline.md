# Bài 07: Chỉ mục hàng xóm gần đúng — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 07 (còn trong git). Ghi chú cũ `materials/lec-07/lecture-note.md` (24 989 từ `wc -w`; 24 894 từ phần chữ, 93 từ khối mã; 1 800 dòng), `exercises.md` (2 383 từ, Bài tập 07.15–07.19) và deck `lecture-07-chi-muc-hang-xom-gan-dung.html` là nguồn nội dung đã qua rà soát 2026-10/11; bản dựng lại giữ nội dung đúng và các sửa toán đã khóa trong `review-log.md` (mục "Sai khác nguồn" và các quyết định đứng), đổi thứ tự, độ dài, văn phong theo quy định mới. Bài 07 chưa có gói mã: gói `materials/lec-07/code/` viết mới (mục 10).
>
> Căn cứ: yêu cầu người dùng 2026-12-23 (NT-DSFA-16); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-16 a–g, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md` BT1–BT13; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `sources/source.md` (dòng 436 tình huống "Tìm hàng xóm gần cho vector biểu diễn trong một kho lớn | Duyệt tuyến tính cho mỗi truy vấn không đáp ứng yêu cầu thời gian; cần đánh đổi độ chính xác, bộ nhớ và độ trễ"; dòng 456 đầu ra "So sánh LSH, HNSW và PQ theo chất lượng kết quả, thời gian truy vấn, thời gian xây dựng và bộ nhớ", tiên quyết "Bài 5–6; vector, độ đo khoảng cách và đồ thị cơ bản"; dòng 360: BIODS chỉ cho bối cảnh, Princeton COS 597A cho cơ chế và bài tập, bài báo gốc cho mã giả và giả thiết); `sources/reference-slides/README.md` hàng 7; mẫu `planning/lec-13/outline.md`; dàn ý đã duyệt `planning/lec-06/outline.md` (số hiệu Bài 06 mới, §7.3).
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2). Viết tắt nguồn: **HNSW-paper** = Malkov, Yashunin, *Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs*, IEEE TPAMI 42(4), 2020; arXiv 1603.09320 v4, tệp `sources/papers/ann/hnsw-malkov-yashunin.pdf` (13 trang PDF; Alg. 1–2 tr. PDF 4, Alg. 3–5 tr. PDF 5, §4.1 tham số tr. PDF 5–7, §4.2.3 bộ nhớ tr. PDF 8). **PQ-paper** = Jégou, Douze, Schmid, *Product quantization for nearest neighbor search*, IEEE TPAMI 33(1), 2011, tr. 117–128, tệp `sources/papers/ann/product-quantization-jegou-douze-schmid.pdf` (§II.A VQ và điều kiện Lloyd tr. PDF 3, §II.B PQ tr. PDF 4, §III.A ADC/SDC tr. PDF 5, §IV IVFADC tr. PDF 7–8; trang in = trang PDF + 116). **P8** = Princeton COS 597A, Class 8 *Quantization* (Liberty và Douze), `sources/reference-slides/princeton-vector-search/class-08-quantization.pdf` (61 trang; tr.8 định nghĩa VQ, tr.10 Lloyd, tr.21–22 tệp đảo và bài "find optimal k", tr.25–27 bất đối xứng, bảng tra, tr.30–33 PQ, tr.54–56 IVFPQ). **NB8** = sổ thực hành `class-08-runbook-for-students.ipynb` (157 ô; số ô đếm từ 0; ô 2 dữ liệu tổng hợp $d=64$, $10^6$ huấn luyện, $10^4$ kho, 100 truy vấn; ô 6 k-means 4096 tâm; ô 35 `nprobe = 13`; ô 38 "106 distances on average per query (out of 10000)"; ô 50 chi phí theo cỡ kho; ô 96 TODO tái dựng véc-tơ 123; ô 98–99 ngân sách 6 byte; ô 148–155 IVFPQ; đã đọc bằng `python -I` 2026-12-23). **P9** = Class 9 *Graph indexes* (Simhadri), `class-09-graph-indexes.pdf` (68 trang; tr.8 tham lam, tr.9 tìm kiếm chùm, tr.14–21 NSW/HNSW). **BIODS** = Stanford BIODS 271, L12 *Approximate Nearest Neighbor*, `stanford-biods271/L12-approximate-nearest-neighbor.pdf` (36 trang; tr.17 $N=10^{10}$, $D=3072$; tr.18 danh mục IVF, IVF_PQ, HNSW). **CLRS** = Cormen và cộng sự, *Introduction to Algorithms* 4e, §6.5 (hàng đợi ưu tiên). Trang của các tệp PDF trên là trang PDF (đã trích bằng `pdftotext -layout` vào `scratchpad/lec07/src/`).
>
> **Số hiệu Bài 06** ghi theo dàn ý đã duyệt `planning/lec-06/outline.md` §7.3, kèm dấu **(theo dàn ý Bài 06)** ở lần đầu mỗi đoạn; người soạn `grep` dấu này và đối chiếu với ghi chú Bài 06 mới trước khi nộp. Bài 01 không dựng lại: số hiệu giữ (Định nghĩa 01.2, 01.8, Mệnh đề 01.16, Định nghĩa 01.17 đã đối chiếu dòng 160, 368, 723, 761 của ghi chú Bài 01). Không ghi chú nào khác dẫn số hiệu Bài 07 (`grep` 2026-12-23), nên đổi số không làm hỏng dẫn chiếu ngoài. Mọi con số đánh dấu [tính lại ✓] đã được tính lại bằng `scratchpad/lec07/chk-so.py` (2026-12-23); số chữ cũ bằng `chk-dem.py`; người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16). Các chứng minh cũ dùng nhãn "**Bước k (…)**" (Mệnh đề 07.13, 07.21 cũ…) đổi thành nhãn nội dung ("**Khởi tạo.** **Duy trì.** **Kết thúc.**").

## 0. Tóm tắt quyết định

- **Hai bài toán** (khớp hai thừa số chi phí của Mệnh đề 07.7 cũ: số véc-tơ phải đo và giá mỗi véc-tơ; mỗi bài toán có đầu vào, đầu ra, giới hạn riêng):
  - **Bài toán 1 (ít phép đo):** kho $N$ véc-tơ $D$ chiều đặt đủ trong bộ nhớ, truy vấn $q$, số $K$; trả $K$ điểm với độ thu hồi tại $K$ cao trong khi chỉ tính khoảng cách tới một phần rất nhỏ của kho. Giới hạn: ngân sách thời gian mỗi truy vấn; bộ nhớ không ràng buộc ngoài kho và chỉ mục.
  - **Bài toán 2 (ít byte):** như bài toán 1, thêm ngân sách bộ nhớ nhỏ hơn nhiều $4ND$ byte: không giữ được véc-tơ gốc trong bộ nhớ, nên khoảng cách chỉ ước lượng được từ một dạng nén.
  - Lý do hai bài toán, không một: đầu vào khác (véc-tơ gốc đo được chính xác so với chỉ có mã nén), nguồn thiếu khác (chỉ "chưa đo" so với "chưa đo" cộng "xếp sai vì ước lượng"; Mệnh đề 07.4 và 07.20 mới), thuật toán khác. Lý do không ba: LSH (bài toán thứ ba khả dĩ: chỉ mục theo hàm băm) đã là Bài 06; Bài 07 chỉ đặt nó vào bảng so sánh Mục 6 bằng dẫn số, không lặp nội dung.
- **Thuật toán chính** (vòng đầy đủ bước 5–8):
  - Bài toán 1: **tìm kiếm chùm trên đồ thị lân cận** `TÌM-TRÊN-TẦNG` (SEARCH-LAYER, HNSW-paper Alg. 2; P9 tr.9; Thuật toán 07.12 cũ). Lý do: là lõi mà mọi chỉ mục đồ thị gọi (HNSW gọi nó ở mọi tầng, kể cả khi chèn); có tính đúng chứng minh được bằng bất biến trên phần đã duyệt (Mệnh đề 07.13 cũ); có trường hợp riêng $ef=1$ là đi tham lam, nên ý tưởng đi tham lam và cực tiểu cục bộ là phần dẫn của chính thuật toán. HNSW không làm thuật toán chính vì không có bảo đảm số phép đo chung (chỉ có dưới giả thiết lý tưởng, Mệnh đề 07.21 cũ; quyết định review-log cũ "không khẳng định $O(\log N)$ phổ quát").
  - Bài toán 2: **lượng tử hóa tích và quét mã bằng bảng tra khoảng cách bất đối xứng** `QUÉT-MÃ-PQ` (PQ-paper §II.B, §III.A; P8 tr.27–33; Thuật toán 07.32 cũ). Lý do: là cách nén duy nhất của nguồn cho phép chấm một mã bằng $m$ phép tra bảng; có hai mệnh đề chứng minh được (tách theo đoạn, cận sai số); `LẬP-BẢNG-TRA` và `CHẤM-MÃ` được tệp đảo dùng lại.
- **Chuỗi cải tiến** (bước 9; vòng rút gọn: ý tưởng, mã giả hoặc định nghĩa, ví dụ, kết quả, chi phí; giới hạn có số của bước trước mở bước sau):
  1. Bài toán 1, Mục 3: **đồ thị thế giới nhỏ phân tầng (HNSW)**: truy vấn `TÌM-HNSW` (Alg. 5), phân phối tầng, chèn `CHÈN-HNSW` (Alg. 1, chọn láng giềng đơn giản Alg. 3), bộ nhớ. Giới hạn mở: trên đồ thị chỉ có cạnh ngắn, đi tham lam từ $s$ tới truy vấn $q=6{,}4$ trên mười hai điểm của một đường thẳng cần 6 bước; thêm ba cạnh dài $s$–$p_4$, $p_4$–$p_8$, $p_8$–$p_{11}$ còn 3 bước [tính lại ✓]; số bước trên cạnh ngắn tăng theo khoảng cách từ điểm vào.
  2. Bài toán 2, Mục 5: **tệp đảo kết hợp lượng tử hóa tích (IVF-PQ)** `TÌM-IVF-PQ` (PQ-paper §IV; P8 tr.21–22, 54–56). Giới hạn mở: quét đủ mã PQ của kho mười tỷ véc-tơ ($m=512$) cần $5{,}12\cdot10^{12}$ phép tra, $5{,}12$ s ở $10^{12}$ phép/s, gấp 512 lần ngân sách 10 ms [tính lại ✓].
  - Nối hai bài toán: bộ nhớ kỳ vọng của HNSW cho kho mười tỷ véc-tơ là $\approx125{,}5$ TB, trong đó véc-tơ gốc chiếm $97{,}9\%$ [tính lại ✓] (Ví dụ 07.12 mới): cải tiến đồ thị không giảm được phần lớn bộ nhớ, đó là chỗ bài toán 2 bắt đầu.
- **Thuật toán và kết quả phụ:**
  - quét đầy đủ với cấu trúc heap $K$ phần tử `QUÉT-ĐẦY-ĐỦ` (Thuật toán 07.2 mới, vòng rút gọn ở Mục 1): mốc chính xác và chi phí $30{,}72$ s; thủ tục con `GIỮ-K-NHỎ-NHẤT` dùng lại ở cả bốn thuật toán sau (GC29);
  - mã hóa VQ chỉ còn là công thức trong Định nghĩa 07.21 mới (Thuật toán 07.25 cũ bỏ thành khối riêng); học bộ mã bằng k-means chỉ là Nhận xét 07.22 (không chứng minh, P8 tr.10);
  - vùng đọc thêm gập (GC-DSFA-15): Mệnh đề 07.35 (số phép đo của HNSW dưới ba giả thiết lý tưởng; phác thảo chứng minh) và Thuật toán 07.36 (chọn láng giềng theo quy tắc đa dạng, HNSW-paper Alg. 4) với Ví dụ 07.23.
- **Ví dụ xuyên suốt** (giữ ví dụ cũ, VP-DSFA-6; mỗi lần dùng lại trả lời một câu hỏi mới):
  - **kho mười tỷ véc-tơ** (BIODS tr.17: $N=10^{10}$, $D=3072$, số thực 4 byte; giả định học phần: $10^{12}$ phép tính/s, ngân sách 10 ms mỗi truy vấn, 6 TB bộ nhớ): quy mô ở Mục 1, giới hạn mở Mục 3 → 4 → 5, câu trả lời "Vấn đề trung tâm" ở Tổng kết và Tình huống 07.1;
  - **năm điểm** (khoảng cách $2{,}5;\ 1{,}2;\ 3{,}0;\ 0{,}8;\ 1{,}7$; $K=3$; $\mathcal N_3=\{4,2,5\}$) cho định nghĩa, độ thu hồi, quét đầy đủ;
  - **đồ thị bảy đỉnh** ($e{:}9,\ a{:}7,\ b{:}5,\ s{:}8,\ t{:}4,\ u{:}2,\ z{:}1$; cạnh $e$–$a$, $a$–$b$, $e$–$s$, $s$–$t$, $t$–$u$, $u$–$z$) cho Mục 2;
  - **mười hai điểm trên một đường thẳng** ($s=0$, $p_i=i$, $q=6{,}4$) cho Mục 3;
  - **hai đoạn bốn chiều** (bộ mã con $\{(0;2),(2;0)\}$ và $\{(0;0),(3;0)\}$; $x=(0{,}2;1{,}8\,|\,2{,}7;0{,}1)$; $q=(0{,}1;1{,}9\,|\,2{,}5;0{,}2)$) cho Mục 4;
  - **mười sáu điểm, bốn danh sách** (tâm $(2;2),(8;2),(2;8),(8;8)$; $q=(6;3{,}5)$) cho Mục 5.
- **Độ dài dự kiến:** ghi chú $\approx15\,600$ từ `wc -w` không kể khối mã (mục 7.2; nhắm 12 000–16 000), giảm từ 24 894; khối mã gập $\approx220$ dòng tính riêng; `exercises.md` $\approx2\,300$ từ (không tính vào ghi chú).
- **Số trang deck dự kiến:** 71 trang giảng (trần 72) + 11 trang recitation (trần 14), sáu mạch (mục 4.3).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

- **Tên bài:** "Bài 07 — Chỉ mục hàng xóm gần đúng". Tiếng Việt toàn phần theo VP-DSFA-10, trùng tên thẻ Bài 7 trên `index.html` và tên tệp deck (giữ, NT-DSFA-16 g). Chữ viết tắt HNSW, PQ, IVF-PQ không vào tiêu đề bài; chỉ trong tiêu đề mục kèm tên tiếng Việt (mục 4.1; lý do giữ chữ viết tắt ở bảng thuật ngữ mục 5).
- **Câu hỏi trung tâm (một ý, chỉ dùng từ sinh viên đã có, VP25):** "Làm thế nào để tìm nhanh các véc-tơ gần một véc-tơ truy vấn trong một kho quá lớn để so với từng véc-tơ?" ("véc-tơ", "kho", "gần", "truy vấn" có từ Bài 01; không dùng "chỉ mục", "đồ thị lân cận", "lượng tử hóa").
- **Luận điểm bìa (NT11, ≤ 22 âm tiết, không `<br>`):** "Chấp nhận thiếu vài hàng xóm để đo ít véc-tơ và lưu ít byte." (15 âm tiết; "hàng xóm" có từ Định nghĩa 01.2; cơ chế nằm ở ghi chú diễn giả của bìa).
- **Đối tượng của đoạn dẫn (GC-DSFA-2, ba đến năm):** độ thu hồi tại $K$ và chỉ mục hàng xóm; đồ thị lân cận và tìm kiếm chùm; đồ thị thế giới nhỏ phân tầng; lượng tử hóa tích và bảng tra khoảng cách; tệp đảo trên phần dư. Đoạn dẫn không có bản đồ chủ đề. Hình cấu trúc chương H1 (`note-cau-truc-chuong-07.svg`, sửa nhãn theo hai bài toán) đặt ở đầu Mục 1, không ở đoạn dẫn.

## 2. Hai bài toán (bước 1–4)

Mục 1 mở bằng kết quả bài trước có số hiệu (kinh nghiệm Bài 02–06): "Định nghĩa 01.2 và Mệnh đề 01.16: tìm đúng $K$ hàng xóm cần đo khoảng cách tới mọi điểm; với kho mười tỷ véc-tơ $3072$ chiều, đó là $ND=3{,}072\cdot10^{13}$ phép nhân cộng, $30{,}72$ s ở $10^{12}$ phép/s, và kho chiếm $122{,}88$ TB ở 4 byte mỗi số [tính lại ✓]", rồi hình H1 (kho → hai đòn bẩy: "đo ít véc-tơ" (Mục 2–3), "lưu ít byte" (Mục 4–5) → chọn chỉ mục (Mục 6)). Không lặp Định nghĩa 01.2, 01.17 (chỉ dẫn số; Bài 01 viết $n,k,\mathbf y$, Bài 07 viết $N,K,q$ như Bài 01 dòng 68 đã báo trước).

### 2.1 Khung chung của hai bài toán (Mục 1.1)

- **Ví dụ 07.1 (Năm điểm và ba hàng xóm; giữ Ví dụ 07.1 cũ):** khoảng cách tới $q$ của $y_1..y_5$: $2{,}5;\ 1{,}2;\ 3{,}0;\ 0{,}8;\ 1{,}7$; $K=3$; $\mathcal N_3(q)=\{y_4,y_2,y_5\}$ [tính lại ✓].
- **Định nghĩa 07.1 (Tìm đúng, tìm gần đúng, chỉ mục hàng xóm; độ thu hồi trung bình; gộp Định nghĩa 07.1 và phần "trung bình" của 07.4 cũ):** tìm đúng trả $\mathcal N_K(q)$; tìm gần đúng trả $K$ chỉ số phân biệt $\widehat{\mathcal N}_K(q)$, chất lượng đo bằng độ thu hồi tại $K$ của Định nghĩa 01.17 (nhắc lại, không định nghĩa lại) và trung bình trên một tập truy vấn; chỉ mục hàng xóm là cấu trúc dựng một lần trên kho, trả lời mọi truy vấn. Độ thu hồi theo hạng $R$ của PQ-paper (recall@R) và của Faiss: một câu trong phần chữ, không thành khối (bỏ Nhận xét 07.5 cũ).
- **Ví dụ 07.2 (giữ Ví dụ 07.2 cũ):** chỉ mục trả $\{y_4,y_5,y_1\}$: độ thu hồi tại 3 bằng $2/3$ [tính lại ✓].
- **Thuật toán 07.2 (Quét đầy đủ với cấu trúc heap $K$ phần tử; Thuật toán 07.2 cũ; vòng rút gọn)** `QUÉT-ĐẦY-ĐỦ(Y, q, K)` gọi `GIỮ-K-NHỎ-NHẤT(H, y, δ, K)`; vết trên năm điểm: sau $y_3$ heap giữ $\{1,2,3\}$, gốc $y_3$; $y_4$ thay $y_3$; $y_5$ thay $y_1$; kết quả $\{2,4,5\}$ [tính lại ✓]. "Đống" của bản cũ đổi thành "cấu trúc heap" (VP-DSFA-9).
- **Mệnh đề 07.3 (Tính đúng và chi phí của quét đầy đủ; Mệnh đề 07.3 cũ):** trả đúng $\mathcal N_K(q)$; $\Theta(ND)$ phép tính khoảng cách cộng $O(N\log K)$ thao tác heap; bộ nhớ phụ $O(K)$. Chứng minh rút gọn bằng bất biến "sau $t$ điểm, $H$ giữ $\min(t,K)$ điểm gần nhất trong $t$ điểm đầu" (≈ 120 từ, thay 287 từ cũ; bỏ danh sách phản ví dụ).

### 2.2 Bài toán 1: tìm hàng xóm gần đúng với ít phép đo (Mục 1.2)

- **Đầu vào:** kho $Y=\{y_1,\dots,y_N\}\subset\mathbb R^D$ đặt trong bộ nhớ; khoảng cách Euclid $d$ (Định nghĩa 06.16 (theo dàn ý Bài 06), $q=2$); truy vấn $q$; $K\le N$; được dựng trước một chỉ mục.
- **Đầu ra:** $K$ chỉ số phân biệt $\widehat{\mathcal N}_K(q)$ với độ thu hồi trung bình cao trên tập truy vấn.
- **Giới hạn:** thời gian mỗi truy vấn; số véc-tơ được đo $n_c\ll N$; bộ nhớ chỉ mục không ràng buộc trong bài toán này.
- **Ví dụ có số (bước 2; Ví dụ 07.3 mới, từ đoạn mở đầu Mục 1 cũ):** kho mười tỷ véc-tơ, ngân sách 10 ms ở $10^{12}$ phép/s: $10^{10}$ phép, mỗi phép đo cần $D=3072$ phép nhân cộng, nên $n_c\le3{,}26\cdot10^6$, tức $0{,}033\%$ của kho [tính lại ✓: $3\,255\,208$].
- **Ứng dụng (bước 3), bảng U1** (kiểm bằng WebFetch 2026-12-23; chỉ mô tả đúng điều tài liệu nói, không số hiệu năng):

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| Faiss `IndexHNSWFlat` | chỉ mục đồ thị phân tầng, giữ véc-tơ gốc trong một chỉ mục phẳng; tham số `M` (số láng giềng), `efConstruction` (độ sâu duyệt khi thêm), `efSearch` (độ sâu duyệt khi tìm); bảng của wiki ghi tìm kiếm không vét cạn và bộ nhớ $4d + x\cdot M\cdot2\cdot4$ byte mỗi véc-tơ | https://github.com/facebookresearch/faiss/wiki/Faiss-indexes |
| hnswlib | cài đặt HNSW chỉ gồm tệp tiêu đề C++ có giao diện Python; chèn tăng dần, xóa bằng đánh dấu; `ef` điều khiển đánh đổi thời gian truy vấn và độ chính xác, phải lớn hơn $k$ | https://github.com/nmslib/hnswlib |
| pgvector (PostgreSQL) | mặc định tìm đúng ("perfect recall"); chỉ mục HNSW đổi một phần độ thu hồi lấy tốc độ; `m` mặc định 16, `ef_construction` 64, `hnsw.ef_search` 40 | https://github.com/pgvector/pgvector |
| Elasticsearch `dense_vector` | `index_options` loại `hnsw` cho tìm kNN gần đúng ("sacrifices result accuracy for improved speed"); `m` mặc định 16, `ef_construction` 100 | https://www.elastic.co/guide/en/elasticsearch/reference/current/dense-vector.html |
| Milvus `HNSW` | đồ thị nhiều tầng; `M`, `efConstruction`, `ef`; tài liệu ghi tốn nhiều bộ nhớ | https://milvus.io/docs/hnsw.md |

  Trong ghi chú: bảng ba hàng (Faiss, hnswlib, pgvector) ở Mục 1.2; Elasticsearch, Milvus chỉ trong Nhận xét 07.19 nếu còn ngân sách chữ. Không viết "dùng trong sản xuất" hay số người dùng.

### 2.3 Bài toán 2: tìm hàng xóm gần đúng trong ngân sách bộ nhớ (Mục 1.3)

- **Đầu vào:** như bài toán 1, thêm ngân sách $S$ byte cho chỉ mục trong bộ nhớ với $S\ll4ND$; véc-tơ gốc (nếu giữ) chỉ ở bộ nhớ ngoài.
- **Đầu ra:** như bài toán 1.
- **Giới hạn:** $S/N$ byte mỗi véc-tơ; thời gian mỗi truy vấn; khoảng cách chỉ tính được từ dạng nén.
- **Ví dụ có số (Ví dụ 07.4 mới):** 6 TB cho $10^{10}$ véc-tơ: $600$ byte mỗi véc-tơ so với $4D=12\,288$ byte của véc-tơ gốc, phải nén ít nhất $20{,}48$ lần [tính lại ✓].
- **Ứng dụng, bảng U2:**

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| Faiss `IndexPQ` | mã $\lceil M\cdot nbits/8\rceil$ byte mỗi véc-tơ; $d$ chia hết cho số đoạn $M$; so sánh trên miền nén | https://github.com/facebookresearch/faiss/wiki/Faiss-indexes |
| Faiss `IndexIVFPQ` | tệp đảo `nlist` ô, mở `nprobe` danh sách lúc truy vấn; phần tử của danh sách là mã nén kèm mã định danh ($\lceil M\cdot nbits/8\rceil+8$ byte); ví dụ wiki nén 64 số thực 32 bit còn 8 byte (hệ số 32) và cảnh báo khoảng cách trả về là xấp xỉ | https://github.com/facebookresearch/faiss/wiki/Faiss-indexes ; https://github.com/facebookresearch/faiss/wiki/Lower-memory-footprint |
| Faiss `IndexIVFFlat` | `nprobe = nlist` cho cùng kết quả với quét đủ; thời gian tăng xấp xỉ tuyến tính theo `nprobe` | https://github.com/facebookresearch/faiss/wiki/Faster-search |
| Milvus `IVF_PQ` | k-means chia `nlist` cụm, mở `nprobe` cụm; PQ với `m` đoạn, `nbits` bit mỗi mã con; từ $D\times32$ bit còn $m\times nbits$ bit | https://milvus.io/docs/ivf-pq.md |

  Trang Milvus không nói mã hóa phần dư: ghi chú không gán điều đó cho Milvus; phần dư chỉ dẫn PQ-paper §IV.A. BIODS tr.18 chỉ liệt kê tên IVF, IVF_PQ, HNSW: không dùng làm nguồn cơ chế. Bỏ câu BIODS "mất 20–30% độ chính xác" (quyết định review-log cũ). ScaNN, DiskANN: không đưa vào bảng (không kiểm tài liệu; DiskANN chỉ một dòng ở Đọc thêm với P9 tr.22, 35–39 nếu cần).

### 2.4 Tính chất của bài toán (bước 4; đặt ở đầu mục thuật toán chính, không ở Mục 1)

- **Bài toán 1, đầu Mục 2: Mệnh đề 07.4 mới (Chỉ điểm đã đo mới được trả; tách từ Mệnh đề 07.7 cũ (a), (b)):** cho một phương pháp chỉ tính khoảng cách đúng tới tập $V\subseteq Y$, $|V|=n_c$, rồi trả $K$ điểm gần nhất của $V$ (cùng quy tắc phá hòa). Khi đó (a) chi phí ít nhất $n_c$ phép đo, $n_cD$ phép nhân cộng; (b) $\widehat{\mathcal N}_K(q)\cap\mathcal N_K(q)=V\cap\mathcal N_K(q)$, nên $\operatorname{recall@}K(q)=|V\cap\mathcal N_K(q)|/K$. Chứng minh: (b) chiều "⊆" hiển nhiên; chiều "⊇": $y\in V\cap\mathcal N_K(q)$ có ít hơn $K$ điểm của $Y$ (nên của $V$) đứng trước, nên nằm trong $K$ điểm đầu của $V$. Số: năm điểm, $V=\{y_1,y_3,y_4,y_5\}$ cho kết quả $\{y_4,y_5,y_1\}$, độ thu hồi $2/3$ = Ví dụ 07.2 [tính lại ✓]. Ý nghĩa cho thuật toán: với khoảng cách đúng, việc duy nhất là chọn $V$ nhỏ mà chứa nhiều hàng xóm thật.
- **Bài toán 2, đầu Mục 4: Mệnh đề 07.20 mới (Sai số khoảng cách và thứ tự khi thay điểm bằng điểm tái dựng; gộp Mệnh đề 07.31 cũ (ADC) và 07.7(c) cũ):** với điểm tái dựng $\hat y$ của $y$: (a) $|d(q,y)-d(q,\hat y)|\le d(y,\hat y)$ (bất đẳng thức tam giác, Định nghĩa 06.2 (theo dàn ý Bài 06)); (b) nếu mọi $y$ có $d(y,\hat y)\le\varepsilon$ và $d_{(K+1)}-d_{(K)}>2\varepsilon$ (khoảng cách thật thứ $K$ và $K+1$) thì $K$ điểm nhỏ nhất theo $d(q,\hat y)$ là đúng $\mathcal N_K(q)$. Chứng minh (b): với $y\in\mathcal N_K$, $z\notin\mathcal N_K$: $d(q,\hat y)\le d_{(K)}+\varepsilon<d_{(K+1)}-\varepsilon\le d(q,\hat z)$. Số: hai đoạn bốn chiều, $|0{,}5568-0{,}2646|=0{,}2922\le\sqrt{0{,}18}=0{,}4243$ [tính lại ✓]. Phần SDC của Mệnh đề 07.31 cũ (cận $\|q-\hat q\|+\|y-\hat y\|$) bỏ khỏi thân (Q3).

## 3. Thuật toán (bước 5–9)

Thủ tục con dùng chung tên giữa mã giả, chạy tay, chứng minh và mã Python (GC29). Bảng tên đủ ở mục 10.

### 3.1 Thuật toán phụ: `QUÉT-ĐẦY-ĐỦ` (Mục 1; vòng rút gọn)

- **Vai:** mốc chính xác của cả bài; cho thủ tục con `GIỮ-K-NHỎ-NHẤT` (heap cực đại cỡ $K$; CLRS §6.5).
- **Mã giả (≤ 10 dòng):** với mỗi $i$: $\delta\gets d(q,y_i)$; `GIỮ-K-NHỎ-NHẤT(H, i, δ, K)` (nếu $|H|<K$ thì chèn; ngược lại nếu $\delta$ nhỏ hơn khóa gốc thì thay gốc); cuối cùng trả $H$ sắp tăng.
- **Kết quả:** Mệnh đề 07.3 (mục 2.1). Chi phí: tốt nhất = xấu nhất $\Theta(ND)$ cho khoảng cách; thao tác heap $O(N\log K)$ xấu nhất.

### 3.2 Thuật toán chính bài toán 1: `TÌM-TRÊN-TẦNG` (Mục 2; vòng đầy đủ)

- **Ý tưởng (bước 5):** đồ thị lân cận (Định nghĩa 07.5 mới = 07.8 cũ: mỗi điểm nối với một số điểm gần; bộ nhớ $N(4D+s_{id}g)$) cho phép đi từ điểm vào sang láng giềng gần $q$ hơn. Đi tham lam (P9 tr.8) mô tả bằng lời và Ví dụ 07.5 mới (= Ví dụ 07.3 cũ: $e\to a\to b$, dừng ở $b$ khoảng cách 5 sau 4 phép đo, trong khi $z$ có khoảng cách 1 [tính lại ✓]); Định nghĩa 07.6 (cực tiểu cục bộ; = 07.10 cũ); Mệnh đề 07.7 (đi tham lam dừng ở một cực tiểu cục bộ sau nhiều nhất $N-1$ bước; = 07.11 cũ; chứng minh bằng khoảng cách giảm ngặt, ≈ 80 từ). Thuật toán 07.9 cũ (mã giả tham lam) bỏ: tham lam là `TÌM-TRÊN-TẦNG` với $ef=1$ (Hệ quả 07.10). Ý tưởng chùm: giữ $ef$ điểm tốt nhất đã thấy và mở rộng chúng, để thoát cực tiểu cục bộ "tương tự quét đầy đủ giữ $K$ điểm tốt nhất, nhưng chỉ đo láng giềng của điểm đang mở".
- **Mã giả (bước 6; Thuật toán 07.8 mới = 07.12 cũ; HNSW-paper Alg. 2) `TÌM-TRÊN-TẦNG(q, ep, ef, G)`:** tập đã thấy $V\gets ep$; ứng viên $C\gets ep$; kết quả $W\gets ep$; lặp khi $C\ne\varnothing$: **Lấy ứng viên.** $c\gets$ phần tử gần $q$ nhất của $C$, bỏ khỏi $C$; **Kiểm dừng.** nếu $d(q,c)>d(q,f)$ với $f$ xa nhất của $W$ thì dừng; **Mở rộng.** với mỗi láng giềng $e$ của $c$ chưa có trong $V$: thêm vào $V$; tính lại $f$; nếu $|W|<ef$ hoặc $d(q,e)<d(q,f)$ thì thêm $e$ vào $C$ và gọi `GIỮ-K-NHỎ-NHẤT(W, e, d(q,e), ef)`; trả $W$. Giữ quyết định review-log cũ: tính lại $f$ trong vòng láng giềng. ≤ 16 dòng, một khung listing (NT-DSFA-14 "Mật độ trang listing").
- **Chạy tay ngay sau mã giả (Ví dụ 07.6 mới = 07.4 cũ):** $ep=\{e\}$, $ef=3$ trên đồ thị bảy đỉnh: mở lần lượt $e,a,b,s,t,u,z$; 7 phép đo; trả $W=\{z,u,t\}$ [tính lại ✓]. Bảng một hàng mỗi lần **Lấy ứng viên** (cột $g$, $C$, $W$, $f$); hình `search-layer-trang-thai.svg`.
- **Cài đặt (bước 7):** khối ```python fold``` `tim_tren_tang` (≈ 25 dòng, `heapq` hai heap) chép nguyên văn từ `do_thi.py`, bản không bộ đếm.
- **Đánh giá (bước 8):**
  - **Mệnh đề 07.9 (Tính đúng và chi phí của `TÌM-TRÊN-TẦNG`; = 07.13 cũ, thêm phần chi phí):** khi dừng, $W$ gồm $\min(ef,|V|)$ điểm gần $q$ nhất trong $V$ (các điểm đã đo), và mọi điểm của $W$ đã được lấy ra và mở rộng (điểm dừng $c$ xa hơn mọi điểm của $W$ nên không thuộc $W$); số phép đo bằng $|V|\le$ tổng bậc của các điểm đã mở cộng $|ep|$; số lần lặp $\le|V|$. Chứng minh bằng bất biến (**Khởi tạo.** **Duy trì.** **Kết thúc.**; ≈ 220 từ thay 326). Không khẳng định $W$ chứa $\mathcal N_{ef}(q)$: chỉ đúng trên phần đã duyệt (quyết định review-log cũ).
  - **Hệ quả 07.10 ($ef=1$ là đi tham lam; = 07.14 cũ):** chứng minh ≤ 80 từ (thay 229).
  - **Trường hợp biên** (một đoạn có nhãn "**Trường hợp biên.**"): $ef=2$ dừng sớm với $W=\{b,a\}$ sau 4 phép đo (Ví dụ 07.7 mới = 07.5 cũ [tính lại ✓]); $ef\ge$ cỡ thành phần liên thông chứa $ep$: duyệt hết thành phần đó, trả đúng trong thành phần; đồ thị không liên thông: điểm ở thành phần khác không bao giờ được đo (Mệnh đề 07.4 cho độ thu hồi); khoảng cách bằng nhau: phá hòa theo chỉ số (như mã Python).
  - **Chi phí theo trường hợp:** tốt nhất $1+\deg(ep)$ phép đo (dừng ngay sau lần mở đầu); xấu nhất $|V|=$ cỡ thành phần liên thông (ví dụ đường thẳng: $\Theta(N)$); thao tác heap $O(|V|\log|V|)$. Không có cận trung bình chung (ghi rõ).
  - **Nhận xét 07.11 (Trong thực hành; = 07.15 cũ, rút còn ≈ 80 từ):** $ef$ ≥ $K$ (hnswlib: "ef should always be > k"), $ef$ lớn tăng độ thu hồi và thời gian (pgvector); P9 tr.9 chỉ ghi kích thước kho mỗi máy, không dùng số đó.
- **Giới hạn mở Mục 3:** đường thẳng mười hai điểm (mục 0).

### 3.3 Cải tiến bài toán 1: HNSW (Mục 3; vòng rút gọn)

- **Ý tưởng:** cạnh dài rút ngắn đường đi (Ví dụ 07.8 mới = 07.6 cũ: 6 bước → 3 bước; riêng cạnh $p_4$–$p_8$ vẫn 6 bước vì $s$ không nối $p_4$ [tính lại ✓]); tầng trên thưa giữ cạnh dài như danh sách nhảy (HNSW-paper §3, tr. PDF 3: "similarity to the skip list structure"); một câu so sánh: "tương tự danh sách nhảy, nhưng mỗi tầng là đồ thị lân cận thay vì danh sách sắp xếp".
- **Định nghĩa 07.12 (Đồ thị thế giới nhỏ phân tầng; = 07.16 cũ):** dãy tầng $Y_0=Y\supseteq Y_1\supseteq\dots\supseteq Y_L$, mỗi tầng một đồ thị lân cận, điểm vào ở tầng cao nhất.
- **Thuật toán 07.13 (Truy vấn HNSW; = 07.17 cũ; HNSW-paper Alg. 5) `TÌM-HNSW(q, K, ef)`:** từ tầng $L$ xuống tầng 1 gọi `TÌM-TRÊN-TẦNG` với $ef=1$, lấy kết quả làm điểm vào tầng dưới; ở tầng 0 gọi với $ef$; trả $K$ điểm gần nhất của $W$. Chạy tay (Ví dụ 07.9 mới = 07.7 cũ): $Y_2=\{s,p_4,p_8\}$ dừng ở $p_8$ sau 2 bước; $Y_1=\{s,p_2,\dots,p_{10}\}$ tới $p_6$ sau 1 bước; tầng 0 với $ef=3$: $W=\{p_6,p_7,p_5\}$, khoảng cách $0{,}4;\ 0{,}6;\ 1{,}4$ [tính lại ✓].
- **Hệ quả 07.14 (Tính đúng trên tầng 0; = 07.18 cũ):** kết quả là $K$ điểm gần nhất trong các điểm tầng 0 đã đo (Mệnh đề 07.9 với $ep$ từ tầng 1).
- **Mệnh đề 07.15 (Phân phối tầng; = 07.19 cũ):** $\ell=\lfloor-\ln U\cdot m_L\rfloor$, $\rho=\exp(-1/m_L)$: $\Pr[\ell\ge h]=\rho^h$; số điểm kỳ vọng ở tầng $\ge h$ là $N\rho^h$; $\mathbb E[\ell]=\rho/(1-\rho)$. Ví dụ 07.10 (= 07.8 cũ): $m_L=1/\ln16$, $\rho=1/16$: $N\rho^h$ = $6{,}25\cdot10^8$, $3{,}91\cdot10^7$, $2{,}44\cdot10^6$ với $h=1,2,3$; $2{,}33$ ở $h=8$, $0{,}146$ ở $h=9$; $\log_{16}10^{10}=8{,}30$; $\mathbb E[\ell]=1/15$ [tính lại ✓]. Sai lệch nguồn: HNSW-paper §4.2.1 viết $p=\exp(-m_L)$; đúng là $\rho=e^{-1/m_L}$ (chỉ ở review-log, không vào ghi chú).
- **Thuật toán 07.16 (Chèn một điểm; = 07.20 cũ; HNSW-paper Alg. 1 với Alg. 3) `CHÈN-HNSW(x, M, M_max, M_max0, efConstruction, m_L)`:** `RÚT-TẦNG` cho $\ell$; từ tầng trên cùng tới $\ell+1$: `TÌM-TRÊN-TẦNG` với $ef=1$; từ $\min(L,\ell)$ xuống 0: `TÌM-TRÊN-TẦNG` với $efConstruction$, `CHỌN-LÁNG-GIỀNG` ($M$ điểm gần nhất), nối hai chiều, `CẮT-BẬC` láng giềng vượt $M_{\max}$ ($M_{\max0}$ ở tầng 0); nếu $\ell>L$ đổi điểm vào. Có thể hai khung listing (≤ 20 dòng mỗi thủ tục). Chạy tay (Ví dụ 07.11 = 07.9 cũ): $x=2{,}6$, $\ell=1$, $M=2$, $efConstruction=3$: tầng 2 đi tới $p_4$; tầng 1 $W=\{p_2,p_4,s\}$, nối $x$–$p_2$, $x$–$p_4$; tầng 0 $W=\{p_3,p_2,p_4\}$, nối $x$–$p_3$, $x$–$p_2$ [tính lại ✓].
- **Nhận xét 07.17 (mới; thay Mệnh đề 07.21 cũ trong thân): HNSW không có bảo đảm chung về độ thu hồi hay số phép đo.** Bảo đảm duy nhất là Hệ quả 07.14; HNSW-paper gọi "logarithmic complexity scaling" dưới giả thiết về dữ liệu (§3, tr. PDF 3), học phần chỉ chứng minh dưới ba giả thiết lý tưởng ở Mệnh đề 07.35 (đọc thêm). Độ thu hồi thực tế đo trên tập truy vấn (Định nghĩa 07.1).
- **Mệnh đề 07.18 (Bộ nhớ kỳ vọng; = 07.22 cũ):** $N(4D+s_{id}B)$ byte với $B=M_{\max0}+M_{\max}\rho/(1-\rho)$. Ví dụ 07.12 (= 07.10 cũ): $M=16$, $M_{\max0}=32$, $s_{id}=8$: $B\approx33{,}07$, $264{,}5$ byte liên kết, $12\,552{,}5$ byte mỗi điểm, $\approx125{,}5$ TB, véc-tơ gốc $97{,}9\%$ [tính lại ✓] → giới hạn mở bài toán 2. $s_{id}=8$ vì $N=10^{10}>2^{32}=4{,}29\cdot10^9$ [tính lại ✓].
- **Nhận xét 07.19 (Trong thực hành: ba tham số; = 07.23 cũ, ≈ 100 từ):** $M$ (HNSW-paper §4.1: khoảng 5–48 ở §4.1, 6–48 ở §4.2.3: ghi chú viết "khoảng 6–48" và chỉ dẫn một nguồn), liên kết $\approx53$–$388$ byte mỗi điểm với $s_{id}=4$ [tính lại ✓: $52{,}8$; $388{,}1$] (sửa con số "60–450" của nguồn, chỉ ở review-log); $efConstruction$; $ef$. Mặc định của pgvector, Elasticsearch (bảng U1).
- **Chi phí theo trường hợp:** chèn = một truy vấn với $efConstruction$ cộng cắt bậc; không có cận xấu nhất tốt hơn $\Theta(N)$ phép đo mỗi tầng (đường thẳng), chỉ có cận kỳ vọng dưới giả thiết của đọc thêm.

### 3.4 Thuật toán chính bài toán 2: `QUÉT-MÃ-PQ` (Mục 4; vòng đầy đủ)

- **Tính chất mở mục:** Mệnh đề 07.20 (mục 2.4).
- **Ý tưởng (bước 5):**
  - lượng tử hóa véc-tơ: thay $y$ bằng tâm gần nhất $q_{\mathcal C}(y)$ của một bộ mã $\mathcal C$ gồm $k$ tâm; lưu chỉ số tâm, $\lceil\log_2k\rceil$ bit (Ví dụ 07.13 = 07.11 cũ: ba tâm $(0;0),(2;0),(0;2)$, $x=(1{,}7;0{,}4)$: bình phương khoảng cách $3{,}05;\ 0{,}25;\ 5{,}45$, mã 1, sai số $0{,}25$ [tính lại ✓]); **Định nghĩa 07.21** (VQ; = 07.24 cũ, mã hóa là công thức $\arg\min$, không thành thuật toán riêng); **Nhận xét 07.22** (học bộ mã bằng k-means; hai điều kiện Lloyd; PQ-paper §II.A, P8 tr.10; = 07.26 cũ, ≈ 90 từ);
  - giới hạn VQ: mã 64 bit cần $2^{64}$ tâm, chỉ riêng bộ mã ($D=128$) đã $\approx9{,}4\cdot10^{21}$ byte [tính lại ✓] (một câu; Ví dụ 07.12 cũ bỏ thành khối);
  - chia véc-tơ thành $m$ đoạn, mỗi đoạn một bộ mã con $k^*$ tâm: "tương tự VQ, nhưng mã là bộ $m$ chỉ số" (**Định nghĩa 07.23**, PQ; = 07.27 cũ); Ví dụ 07.14 (= 07.13 cũ): bình phương khoảng cách đoạn 1 tới hai tâm $0{,}08;\ 6{,}48$, đoạn 2 $7{,}3;\ 0{,}1$; mã $(0,1)$, $\hat x=(0;2\,|\,3;0)$, sai số $0{,}18=0{,}08+0{,}10$ [tính lại ✓];
  - **Mệnh đề 07.24** (= 07.28 cũ): mã hóa tách theo đoạn; $\hat y$ là điểm gần $y$ nhất trong tập tích; mã $m\log_2k^*$ bit; $(k^*)^m$ điểm tái dựng với $k^*D$ số trong bộ mã; mã hóa $\Theta(k^*D)$. Chứng minh ≈ 110 từ (bỏ phản ví dụ). Ví dụ 07.15 (nửa sau 07.14 cũ): kho mười tỷ, $m=512$ đoạn 6 chiều, $k^*=256$: mã 512 byte, kho mã $5{,}12$ TB, nhỏ hơn 24 lần; bộ mã $256\cdot3072\cdot4\approx3{,}15$ MB [tính lại ✓];
  - khoảng cách bất đối xứng: giữ $q$ nguyên, chỉ $y$ nén; **Định nghĩa 07.25** (ADC; SDC một câu: cả $q$ cũng lượng tử hóa, PQ-paper §III.A, P8 tr.26); **Mệnh đề 07.26** (= 07.30 cũ): $\widetilde d(q,y)^2=\sum_j T[j,i_j]$ với $T[j,i]=\|q^{(j)}-c_{j,i}\|^2$ (công thức trung tâm: nhãn số hạng NT31 ở deck); Ví dụ 07.16 (= 07.15 cũ): $T=\begin{pmatrix}0{,}02&7{,}22\\6{,}29&0{,}29\end{pmatrix}$, mã $(0,1)$: $0{,}02+0{,}29=0{,}31$ so với bình phương thật $0{,}07$; kiểm Mệnh đề 07.20: $0{,}2922\le0{,}4243$ [tính lại ✓].
- **Mã giả (Thuật toán 07.27 = 07.32 cũ; PQ-paper §III.A; P8 tr.27) `QUÉT-MÃ-PQ(q, codes, 𝒞_1..𝒞_m, K)`:** `LẬP-BẢNG-TRA(q, 𝒞_1..𝒞_m)` → $T$ cỡ $m\times k^*$; với mỗi mã $i$: $\delta\gets$ `CHẤM-MÃ(T, code_i)`; `GIỮ-K-NHỎ-NHẤT(H, i, δ, K)`; trả $H$. Mã hóa kho dùng `MÃ-HÓA-PQ` (một khung riêng ≤ 8 dòng).
- **Chạy tay ngay sau mã giả (Ví dụ 07.17 mới, học phần dựng trên bảng $T$ của Ví dụ 07.16):** bốn mã $(0,1),(1,0),(0,0),(1,1)$: điểm $0{,}31;\ 13{,}51;\ 6{,}31;\ 7{,}51$; $K=2$ trả mã thứ nhất và thứ ba; 8 phép tra bảng sau 4 phép tính bảng con [tính lại ✓].
- **Cài đặt:** ```python fold``` `ma_hoa_pq`, `lap_bang_tra`, `cham_ma`, `quet_ma_pq` (≈ 30 dòng) chép từ `pq.py`.
- **Đánh giá:**
  - **Mệnh đề 07.28 (Tính đúng và chi phí của `QUÉT-MÃ-PQ`; mới, gom bảng chi phí 07.32 cũ):** trả đúng $K$ mã nhỏ nhất theo $\widetilde d$ (Mệnh đề 07.26 + Mệnh đề 07.3 áp cho dãy điểm $\delta_i$); chi phí $k^*D$ phép nhân cộng lập bảng, $mN$ phép tra và cộng, $O(N\log K)$ thao tác heap; bộ nhớ $N\lceil m\log_2k^*/8\rceil$ byte mã cộng $4k^*D$ byte bộ mã. Tốt nhất = xấu nhất cho phần tra bảng (quét đủ).
  - Kết hợp Mệnh đề 07.20(b): độ thu hồi bằng 1 khi khe $d_{(K+1)}-d_{(K)}$ lớn hơn hai lần sai số tái dựng lớn nhất; ngược lại có thể xếp sai (Ví dụ 07.16: điểm ước lượng $0{,}557$ so với thật $0{,}265$).
  - **Trường hợp biên:** $m=1$ là VQ; $k^*=1$ mọi mã như nhau (P8 tr.33 viết "k=1 → binary encoding"; đúng ra mã nhị phân là $k^*=2$: chỉ ghi ở review-log); $D$ không chia hết cho $m$ (Faiss đòi chia hết, bảng U2); khoảng cách hòa: phá hòa theo chỉ số.
  - **Ví dụ 07.18 (= 07.16 cũ):** quét đủ kho mười tỷ: $5{,}12\cdot10^{12}$ phép tra, $5{,}12$ s so với $30{,}72$ s của quét đầy đủ, vẫn gấp 512 lần 10 ms [tính lại ✓] → giới hạn mở Mục 5.
  - **Nhận xét 07.29 (Trong thực hành; = 07.33 cũ):** Faiss `IndexPQ` ($nbits\in\{8,12,16\}$ theo wiki, mã $\lceil M\,nbits/8\rceil$ byte); xếp hạng lại bằng véc-tơ gốc ở bộ nhớ ngoài nếu có; đánh đổi $k^*$ và $m$ ở cùng số byte (NB8 ô 98–99, chuyển thành bài tập `exercises.md`).

### 3.5 Cải tiến bài toán 2: IVF-PQ (Mục 5; vòng rút gọn)

- **Ý tưởng:** chỉ quét mã của các điểm gần $q$; chọn chúng bằng một VQ thô $k_c$ tâm (Ví dụ 07.19 = 07.17 cũ: mười sáu điểm, bốn danh sách $L_0..L_3$; bình phương khoảng cách $q$ tới bốn tâm $18{,}25;\ 6{,}25;\ 36{,}25;\ 24{,}25$; mở $L_1$ thì đo 4 điểm, trả $\{y_8,y_7,y_5\}$, thiếu $y_3$ (gần thứ hai, bình phương $2{,}34$, thuộc $L_0$ vì cách $\mu_0$ $9{,}49$ so với $\mu_1$ $15{,}49$); độ thu hồi tại 3 bằng $2/3$ [tính lại ✓]); "tương tự Bài 06 chỉ xét ứng viên cùng thùng, nhưng thùng là ô của một bộ mã và được mở theo khoảng cách tới tâm".
- **Định nghĩa 07.30 (Tệp đảo; $nprobe$; = 07.34 cũ).**
- **Mệnh đề 07.31 (Phần dư; = 07.35 cũ, rút):** với $y\in L_i$, $r(y)=y-\mu_i$, $\tilde q_i=q-\mu_i$: $\|q-y\|=\|\tilde q_i-r(y)\|$; mã hóa PQ phần dư cho $\hat y=\mu_i+\hat r$ và sai số $\|y-\hat y\|=\|r-\hat r\|$, nên Mệnh đề 07.20 vẫn áp. Ví dụ 07.20 (= 07.18 cũ): $r(y_8)=(-1{,}5;0{,}5)$, $\tilde q_1=(-2;1{,}5)$, bình phương $1{,}25$ = khoảng cách thật; dùng nhầm truy vấn dư của $\mu_0$: $31{,}25$ [tính lại ✓]. Giữ quyết định review-log cũ: truy vấn dư tính lại cho từng danh sách mở.
- **Mã giả (Thuật toán 07.32 = 07.36 cũ; PQ-paper §IV.C; P8 tr.54–55) `TÌM-IVF-PQ(q, K, nprobe)`:** `CHỌN-DANH-SÁCH(q, μ, nprobe)` (dùng `GIỮ-K-NHỎ-NHẤT` với $nprobe$); với mỗi danh sách mở $i$: $\tilde q_i\gets q-\mu_i$; $T\gets$ `LẬP-BẢNG-TRA`$(\tilde q_i,\dots)$; với mỗi mã trong $L_i$: `CHẤM-MÃ`, `GIỮ-K-NHỎ-NHẤT`. Chạy tay (Ví dụ 07.21 = 07.19 cũ; giả thiết mã tái dựng đúng phần dư, $\widetilde d=d$): $K=3$, $nprobe=2$, mở $L_1$, $L_0$; 8 lần chấm; trả $\{y_8,y_3,y_7\}$, độ thu hồi 1 [tính lại ✓]; với $nprobe=1$ trở lại $2/3$.
- **Mệnh đề 07.33 (Tính đúng và chi phí; = 07.37 cũ):** (a) trả $K$ mã nhỏ nhất theo $\widetilde d$ trong các danh sách mở; chi phí $k_cD+nprobe\cdot k^*D+m\sum_{i\text{ mở}}|L_i|$ cộng heap; (b) danh sách cân bằng: phần quét $\approx nprobe\cdot N/k_c$ mã. Ví dụ 07.22 (= 07.20 cũ): $k_c=10^5$, $nprobe=64$, $m=512$: $3{,}072\cdot10^8+5{,}03\cdot10^7+3{,}277\cdot10^9\approx3{,}63\cdot10^9$ phép, $\approx3{,}6$ ms; quét $0{,}064\%$ kho; bộ nhớ $(512+8)\cdot10^{10}=5{,}2$ TB, tâm thô $1{,}23$ GB [tính lại ✓]. Câu về tốc độ đọc bộ nhớ $0{,}92$ TB/s của bản cũ bỏ (mô hình học phần không có băng thông).
- **Trường hợp biên:** $nprobe=k_c$ cho cùng kết quả với `QUÉT-MÃ-PQ` trên phần dư (Faiss Faster-search ghi điều tương tự cho `IndexIVFFlat`); danh sách rỗng; danh sách lệch: Mệnh đề 07.33(b) sai, Tình huống 07.2.
- **Nhận xét 07.34 (Trong thực hành; = 07.38 cũ, rút):** $k_c$ tối ưu khi cố định $nprobe$ (bài P8 tr.22, ở `exercises.md`); Faiss `IndexIVFPQ` cộng 8 byte định danh; xếp hạng lại.
- **Chi phí theo trường hợp:** xấu nhất (mọi điểm dồn vào danh sách mở) bằng quét đủ PQ cộng $k_cD$; tốt nhất $k_cD+nprobe\cdot k^*D$ (danh sách rỗng); trung bình chỉ dưới giả thiết cân bằng.

## 4. Bố cục ghi chú và ánh xạ sang mạch trang chiếu

### 4.1 Cấu trúc chương (GC-DSFA-2, GC-DSFA-16; `note-topic-id` giữ số cũ khi nội dung tương ứng, GC-DSFA-4)

| Phần | Tiêu đề trong ghi chú | `note-topic-id` | Mạch |
|---|---|---|---|
| đoạn dẫn, mục tiêu, tiên quyết, ký hiệu | (không đánh số) | — | 1 |
| `## 1.` | Hai bài toán hàng xóm gần đúng | `lec-07-topic-01` | 1 |
| `## 2.` | Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận | `lec-07-topic-02` | 2 |
| `## 3.` | Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW) | `lec-07-topic-03` | 3 |
| `## 4.` | Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách | `lec-07-topic-04` | 4 |
| `## 5.` | Cải tiến: tệp đảo trên phần dư (IVF-PQ) | `lec-07-topic-05` | 5 |
| `## 6.` | Chọn chỉ mục theo ngân sách thời gian và bộ nhớ | `lec-07-topic-06` | 6 |
| `## Đọc thêm: Số phép đo của HNSW và chọn láng giềng đa dạng` | gập (`<!-- note-collapsed -->`, GC-DSFA-15) | `lec-07-topic-07` | — |
| `## Tình huống áp dụng` | Tình huống 07.1, 07.2 | `lec-07-topic-08` | 6 |
| `## Tóm tắt chương` | 5–8 gạch đầu dòng + "**Câu hỏi ôn cuối chương.**" (GC-DSFA-14) | — | 6 |
| `## Bài tập củng cố` | một dòng dẫn `exercises.md` | — | recitation |
| `## Tài liệu tham khảo` | | — | 6 |

Tiêu đề mục chứa chữ viết tắt chỉ trong ngoặc sau tên tiếng Việt (VP-DSFA-10). Không còn đoạn "Ứng dụng trong các bài sau và hệ thống" (điều hướng, trái VP; Faiss, ScaNN, DiskANN, Bài 12, Bài 14 của bản cũ bỏ).

### 4.2 Khối theo mục (thứ tự NT-DSFA-14; "Bước" như phần đầu tệp)

**Mục 1** (≈ 2 200 từ). `### 1.1 Từ tìm đúng tới tìm gần đúng` (mở bằng Định nghĩa 01.2, Mệnh đề 01.16, số $30{,}72$ s và $122{,}88$ TB; hình H1; Ví dụ 07.1; Định nghĩa 07.1; Ví dụ 07.2; Thuật toán 07.2; Mệnh đề 07.3 + chứng minh) → `### 1.2 Bài toán ít phép đo` (đặc tả; Ví dụ 07.3; bảng ứng dụng U1, ba hàng) → `### 1.3 Bài toán ít byte` (đặc tả; Ví dụ 07.4; bảng U2, ba hàng) → "**Câu hỏi tự kiểm tra.**" (3 câu, đáp án gập) → Bài tập 07.1, 07.2. Giới hạn cuối mục (một câu có số): $n_c\le3{,}26\cdot10^6$ và $600$ byte mỗi véc-tơ.

**Mục 2** (≈ 2 700 từ). `### 2.1 Chỉ điểm đã đo mới được trả` (Mệnh đề 07.4 + chứng minh) → `### 2.2 Đồ thị lân cận và đi tham lam` (Định nghĩa 07.5; Ví dụ 07.5, hình `do-thi-vi-du.svg`, `do-thi-tham-lam.svg`; Định nghĩa 07.6; Mệnh đề 07.7 + chứng minh; hình `cuc-tieu-cuc-bo.svg`) → `### 2.3 Thuật toán tìm kiếm chùm` (ý tưởng; Thuật toán 07.8; Ví dụ 07.6 chạy tay; khối mã gập) → `### 2.4 Tính đúng và chi phí` (Mệnh đề 07.9 + chứng minh; Hệ quả 07.10 + chứng minh; **Trường hợp biên.** với Ví dụ 07.7; chi phí theo trường hợp) → Nhận xét 07.11 (Trong thực hành) → "**Câu hỏi tự kiểm tra.**" → Bài tập 07.3, 07.4. Giới hạn cuối mục: 6 bước trên mười hai điểm.

**Mục 3** (≈ 2 500 từ). `### 3.1 Cạnh dài và các tầng` (Ví dụ 07.8, `canh-dai-mot-chieu.svg`; Định nghĩa 07.12, `do-thi-nhieu-tang.svg`) → `### 3.2 Truy vấn` (Thuật toán 07.13; Ví dụ 07.9; Hệ quả 07.14) → `### 3.3 Phân phối tầng và chèn` (Mệnh đề 07.15 + chứng minh; Ví dụ 07.10; Thuật toán 07.16; Ví dụ 07.11, `chen-vi-du.svg`; khối mã gập) → `### 3.4 Bảo đảm và bộ nhớ` (Nhận xét 07.17; Mệnh đề 07.18 + chứng minh; Ví dụ 07.12) → Nhận xét 07.19 (Trong thực hành) → "**Câu hỏi tự kiểm tra.**" → Bài tập 07.5, 07.6. Giới hạn cuối mục: $125{,}5$ TB, véc-tơ gốc $97{,}9\%$.

**Mục 4** (≈ 2 600 từ). `### 4.1 Sai số khi thay điểm bằng điểm tái dựng` (Mệnh đề 07.20 + chứng minh) → `### 4.2 Lượng tử hóa véc-tơ và lượng tử hóa tích` (Ví dụ 07.13, `luong-tu-hoa-vec-to.svg`; Định nghĩa 07.21; Nhận xét 07.22; câu $2^{64}$; Định nghĩa 07.23, `pq-tach-doan.svg`; Ví dụ 07.14, `pq-vi-du.svg`; Mệnh đề 07.24 + chứng minh; Ví dụ 07.15) → `### 4.3 Khoảng cách bất đối xứng và bảng tra` (Định nghĩa 07.25; Mệnh đề 07.26 + chứng minh; Ví dụ 07.16, `pq-vi-du-adc.svg`) → `### 4.4 Quét mã bằng bảng tra` (Thuật toán 07.27; Ví dụ 07.17; khối mã gập; Mệnh đề 07.28 + chứng minh; **Trường hợp biên.**; Ví dụ 07.18) → Nhận xét 07.29 (Trong thực hành) → "**Câu hỏi tự kiểm tra.**" (có câu cỡ mã tập GIST, từ Bài tập 07.10 cũ) → Bài tập 07.7, 07.8. Giới hạn cuối mục: $5{,}12$ s.

**Mục 5** (≈ 1 900 từ). `### 5.1 Tệp đảo` (Ví dụ 07.19, `tep-dao.svg`; Định nghĩa 07.30) → `### 5.2 Mã hóa phần dư` (Mệnh đề 07.31 + chứng minh; Ví dụ 07.20, `tep-dao-du.svg`) → `### 5.3 Truy vấn IVF-PQ` (Thuật toán 07.32; Ví dụ 07.21; khối mã gập; Mệnh đề 07.33 + chứng minh; Ví dụ 07.22; **Trường hợp biên.**) → Nhận xét 07.34 (Trong thực hành) → "**Câu hỏi tự kiểm tra.**" (có câu một tỷ véc-tơ $k_c=32\,000$, từ Bài tập 07.12 cũ) → Bài tập 07.9, 07.10.

**Mục 6** (≈ 450 từ). Bảng so sánh bốn chỉ mục cho kho mười tỷ véc-tơ (cột: phép đo hoặc phép tra mỗi truy vấn, byte mỗi véc-tơ, bảo đảm, nguồn thiếu): quét đầy đủ ($3{,}072\cdot10^{13}$ phép; $12\,288$ B; đúng), băm nhạy cảm cục bộ (chỉ dẫn Thuật toán 06.23, Mệnh đề 06.24 (theo dàn ý Bài 06): bảo đảm xác suất theo họ $(d_1,d_2,p_1,p_2)$, không tính lại), HNSW ($12\,552{,}5$ B; không bảo đảm chung), quét PQ ($512$ B; $5{,}12\cdot10^{12}$ phép tra), IVF-PQ ($520$ B; $\approx3{,}63\cdot10^9$ phép). Một đoạn chọn chỉ mục theo hai ngân sách (thay Nhận xét 07.6 cũ "bốn trục"). "**Câu hỏi tự kiểm tra.**" (2 câu) → Bài tập 07.11. Bài tập 07.3 cũ (chọn A/B theo $\tau$, $T_{\max}$) bỏ: trùng mục tiêu 6 với Bài tập 07.11.

**Đọc thêm (gập; ≈ 700 từ):** Mệnh đề 07.35 (= 07.21 cũ: dưới (i) tầng độc lập với vị trí, (ii) mỗi tầng là đồ thị Delaunay, (iii) bậc trung bình bị chặn: $\mathbb E[\text{số tầng}]\le\lceil\log_{1/\rho}N\rceil+\rho/(1-\rho)$, kỳ vọng $\le1/\rho$ bước mỗi tầng; phác thảo chứng minh ≈ 200 từ; ô Voronoi và đồ thị Delaunay định nghĩa ngay trong khối); Thuật toán 07.36 (= 07.39 cũ) và Ví dụ 07.23 (= 07.21 cũ: $x=(0;0)$, bốn ứng viên, chọn $\{v_1,v_4\}$; khoảng cách $2{,}022;\ 2{,}751;\ 2{,}474;\ 3{,}041$; $d(v_2,v_1)=0{,}849<2{,}751$, $d(v_3,v_1)=0{,}985<2{,}474$, $d(v_4,v_1)=5{,}004>3{,}041$ [tính lại ✓]; hình `note-lan-can-da-dang.svg`).

**Tình huống** (GC-DSFA-11, GC-DSFA-12; nhãn tối đa bốn: **Bài toán và dữ liệu.** **Kiểm giả thiết.** **Áp dụng.** **Diễn giải.**): Tình huống 07.1 (kho mười tỷ véc-tơ trong 6 TB và 10 ms: chỉ IVF-PQ thỏa cả hai, $5{,}2$ TB và $\approx3{,}6$ ms dưới giả thiết danh sách cân bằng; giả thiết thỏa theo cách dựng của học phần) và Tình huống 07.2 (giả thiết **không thỏa**: NB8 ô 2–38, $10^4$ véc-tơ, $k_c=4096$, $nprobe=13$: dự đoán $31{,}7$ khoảng cách, đo 106, gấp $3{,}34$; cộng $4096$ khoảng cách chọn tâm: $4\,202$, chỉ ít hơn quét đủ $2{,}38$ lần [tính lại ✓]).

**Tóm tắt** (GC-DSFA-14): 6 gạch đầu dòng (hai bài toán; Mệnh đề 07.4; tìm kiếm chùm và tính đúng trên phần đã duyệt; HNSW: tầng, bộ nhớ, không bảo đảm chung; PQ + ADC: tra bảng và cận sai số; IVF-PQ: chi phí theo $nprobe$, giả thiết cân bằng) + "**Câu hỏi ôn cuối chương.**" (4 câu, đáp án gập). Bỏ đoạn "Giả thiết hay bị bỏ quên" và phần văn xuôi cũ.

### 4.3 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch"; mạch 1 không có trang tiêu đề mạch)

| Mạch | Tiêu đề mạch (danh từ, khác trang nội dung đầu) | Mục ghi chú | Nội dung chính | "Câu hỏi:" NT33 (đáp trên mặt trang) | Hình (mục 13) | Trang | Phút |
|---|---|---|---|---|---|---|---|
| 1 | (không trang tiêu đề mạch) | mở đầu, 1 | bìa; tiên quyết và quy ước; mục tiêu; nội dung; vấn đề trung tâm; năm điểm và độ thu hồi; quét đầy đủ (mã giả + chi phí $30{,}72$ s); bài toán 1 ($n_c\le3{,}26\cdot10^6$) + U1; bài toán 2 (600 B) + U2 | trắc nghiệm: ngân sách 10 ms ở $10^{12}$ phép/s cho đo tối đa bao nhiêu véc-tơ 3072 chiều ($10^4$; $3{,}26\cdot10^6$; $10^{10}$; $3{,}26\cdot10^9$)? Đáp: $3{,}26\cdot10^6$ | H1, H2 | 10 | 15 |
| 2 | Tìm kiếm chùm trên đồ thị lân cận | 2 | Mệnh đề 07.4; đồ thị bảy đỉnh; đi tham lam và cực tiểu cục bộ; mã giả `TÌM-TRÊN-TẦNG`; chạy tay $ef=3$ (fragment, hai trang); tính đúng (trần 50); ý tưởng chứng minh; $ef=2$ và trường hợp biên; chi phí; giới hạn (6 bước) | kết quả cụ thể: với $ef=2$ từ $e$, $W$ khi dừng ($\{b,a\}$, 4 phép đo) | H3, H4, H5, H6 | 14 | 26 |
| 3 | Đồ thị thế giới nhỏ phân tầng | 3 | cạnh dài (6 → 3 bước); định nghĩa tầng; mã giả `TÌM-HNSW`; chạy tay ba tầng; phân phối tầng (nhãn số hạng NT31) và kho mười tỷ; mã giả `CHÈN-HNSW` (hai trang); chạy tay chèn $x=2{,}6$ (fragment); không bảo đảm chung; bộ nhớ $125{,}5$ TB (giới hạn) | trắc nghiệm: với $m_L=1/\ln16$, kho $10^{10}$, số điểm kỳ vọng có tầng $\ge2$ ($6{,}25\cdot10^8$; $3{,}9\cdot10^7$; $2{,}4\cdot10^6$; $1{,}6\cdot10^5$)? Đáp: $3{,}9\cdot10^7$ | H7, H8, H9 | 14 | 25 |
| 4 | Lượng tử hóa tích và bảng tra khoảng cách | 4 | cận sai số (Mệnh đề 07.20); ba tâm; giới hạn $2^{64}$; định nghĩa PQ; hai đoạn; cỡ mã và kho $5{,}12$ TB; ADC (nhãn số hạng NT31) và bảng $T$; mã giả `QUÉT-MÃ-PQ`; chạy tay bốn mã (fragment); tính đúng và chi phí; $5{,}12$ s (giới hạn) | trắc nghiệm: ước lượng ADC của mã $(0,1)$ là $0{,}557$, khoảng cách thật $0{,}265$; sai số được chặn bởi ($\|q-\hat q\|$; $\|x-\hat x\|=0{,}424$; $\|q-x\|$; không chặn được)? Đáp: $0{,}424$ | H10, H11, H12, H13 | 14 | 25 |
| 5 | Tệp đảo trên phần dư | 5 | bốn danh sách và $y_3$ bị thiếu; định nghĩa tệp đảo; phần dư ($1{,}25$ so với $31{,}25$); mã giả `TÌM-IVF-PQ`; chạy tay $nprobe=2$ (fragment); chi phí và kho mười tỷ ($3{,}6$ ms, $5{,}2$ TB); trường hợp biên | kết quả cụ thể: độ thu hồi tại 3 với $nprobe=1$ ($2/3$) và $nprobe=2$ (1) | H14, H15 | 11 | 19 |
| 6 | Tổng kết | 6, tình huống, tóm tắt | bảng kết quả; bảng thuật toán (`Thuật toán | Đầu vào | Bảo đảm | Chi phí`); so sánh chỉ mục cho kho mười tỷ; vấn đề trung tâm (trả lời có điều kiện); tình huống danh sách lệch (106 so với $31{,}7$); câu hỏi tự kiểm tra (fragment); tài liệu tham khảo; một dòng nối Bài 08 theo `source.md` | — | H16 | 8 | 10 |
| R | Bài tập trên lớp | `exercises.md` | trang tiêu đề; quy ước sổ NB8; 5 bài (mục 11.3), mỗi bài 1–2 trang | — | `thuc-hanh-du-lieu.svg` | 11 | 60 |

Tổng: $10+14+14+14+11+8=71$ trang giảng ≤ 72; 11 trang recitation ≤ 14; 120 phút + 60 phút. Mỗi mạch nội dung có ít nhất một hình (NT29). Trang listing: mã giả ≤ 20 dòng mỗi thủ tục, ≤ 2 cột × 14 dòng; `CHÈN-HNSW` tách hai trang; "Tính đúng" trần 50 (NT-DSFA-14).

## 5. Bảng thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10; tiếng Anh trong ngoặc ở lần đầu)

Thống nhất với ghi chú Bài 01 (hàng xóm gần nhất, độ thu hồi tại $k$, xác minh ứng viên), dàn ý Bài 06 mới (băm nhạy cảm cục bộ, họ $(d_1,d_2,p_1,p_2)$-nhạy cảm, độ đo khoảng cách) và bảng thuật ngữ của dàn ý Bài 07 cũ (giữ mọi mục còn dùng).

| Tiếng Việt | Tiếng Anh | Giữ tiếng Anh? | Ghi chú |
|---|---|---|---|
| tìm đúng; tìm gần đúng | exact / approximate nearest neighbor search (ANN) | không | |
| chỉ mục hàng xóm | vector index | không | |
| độ thu hồi tại $K$; độ thu hồi trung bình | recall@K; mean recall | ký hiệu $\operatorname{recall@}K$ | Định nghĩa 01.17 |
| xếp hạng lại | re-ranking | không | |
| véc-tơ nhúng; truy hồi ngữ nghĩa | embedding; semantic retrieval | không | chỉ ở đoạn mở Mục 1 |
| cấu trúc heap | heap | "heap" là tên cấu trúc (VP-DSFA-9) | không dùng "đống" |
| đồ thị lân cận; chỉ mục đồ thị | proximity graph; graph index | không | |
| tập điểm vào; điểm vào | entry points; entry point | không | $ep$ là tập, mỗi phần tử là một điểm vào (biên tập v1, 2026-12-23) |
| đi tham lam | greedy search (greedy routing) | không | |
| cực tiểu cục bộ | local minimum | không | |
| tìm kiếm chùm; bề rộng chùm $ef$; bề rộng chùm khi chèn $ef_c$ | beam search; beam width ($ef$, `efSearch`); `efConstruction` | ký hiệu $ef$, $ef_c$; tên tham số thư viện viết dạng mã | biên tập v1: một tên "bề rộng chùm" |
| đồ thị thế giới nhỏ phân tầng | hierarchical navigable small world (HNSW) | giữ chữ viết tắt "HNSW" | tên tham số và lớp ở mọi thư viện (bảng U1); tên tiếng Việt đứng trước |
| tầng; tầng cao nhất; hệ số tầng $m_L$ | layer; top layer; level normalization $m_L$ | không | |
| ô Voronoi; đồ thị Delaunay | Voronoi cell; Delaunay graph | tên riêng | chỉ ở đọc thêm |
| lượng tử hóa véc-tơ | vector quantization (VQ) | chữ viết tắt chỉ trong ngoặc | |
| bộ mã; tâm; điểm tái dựng | codebook; centroid; reconstruction | không | |
| sai số tái dựng (bình phương) | (squared) reconstruction error / MSE | không | |
| điều kiện Lloyd; k-means | Lloyd conditions; k-means | tên riêng, tên thuật toán | định nghĩa ngắn (gán, cập nhật) ở Nhận xét 07.22 (biên tập v1) |
| băm nhạy cảm cục bộ; nhóm; thùng | locality-sensitive hashing (LSH); band; bucket | chữ viết tắt trong ngoặc lần đầu (tiên quyết), sau đó tên tiếng Việt | thuật ngữ Bài 06 (biên tập v1) |
| lượng tử hóa tích; bộ mã con; đoạn | product quantization (PQ); sub-codebook; subvector | giữ chữ viết tắt "PQ" | tên lớp Faiss `IndexPQ`, Milvus `IVF_PQ` |
| khoảng cách bất đối xứng / đối xứng | asymmetric / symmetric distance computation (ADC / SDC) | chữ viết tắt trong ngoặc lần đầu; thân bài dùng "khoảng cách bất đối xứng" | |
| bảng tra (khoảng cách) | lookup table | không | |
| lượng tử hóa thô; tâm thô | coarse quantizer; coarse centroid | không | |
| tệp đảo; danh sách đảo | inverted file (IVF); inverted list | giữ "IVF" trong "IVF-PQ" | tên chỉ mục ở Faiss, Milvus |
| số danh sách mở $nprobe$ | nprobe | ký hiệu như Faiss | |
| phần dư; truy vấn dư | residual; residual query | không | |
| danh sách cân bằng / lệch | balanced / unbalanced lists | không | |

Không dùng: "đáp án", "vector" ngoài ngoặc (VP-DSFA-3), "đống", "phân bố" (VP-DSFA-8, dùng "phân phối"), "mã đa nghĩa" (polysemous codes, bỏ khỏi bài), "candidate"/"beam" trong chữ thường. "Thiếu" (hàng xóm thật không có trong kết quả) giữ quy ước của dàn ý cũ; "bỏ sót" để dành cho cặp của Bài 01, 06.

## 6. Mục tiêu, tiên quyết, ký hiệu

### 6.1 Mục tiêu học tập (GC16: tối đa sáu; một dòng, động từ + đối tượng; dạng ngắn ≤ 12 âm tiết cho deck)

| # | Mục tiêu (ghi chú) | Dạng ngắn (deck) | Mục | Bài tập |
|---|---|---|---|---|
| 1 | Phát biểu hai bài toán hàng xóm gần đúng và tính độ thu hồi tại $K$ | Phát biểu bài toán, tính độ thu hồi | 1 | 07.1, 07.2; tệp: 07.16, 07.19 |
| 2 | Chạy tay tìm kiếm chùm trên đồ thị lân cận và nêu điều nó bảo đảm | Chạy tay tìm kiếm chùm | 2 | 07.3, 07.4 |
| 3 | Chạy truy vấn và chèn trên đồ thị phân tầng, tính phân phối tầng và bộ nhớ | Truy vấn, chèn trên đồ thị phân tầng | 3 | 07.5, 07.6 |
| 4 | Mã hóa bằng lượng tử hóa tích và chấm mã bằng bảng tra | Mã hóa PQ, chấm mã bằng bảng tra | 4 | 07.7, 07.8; tệp: 07.12, 07.14, 07.15, 07.18 |
| 5 | Chạy truy vấn tệp đảo trên phần dư và ước lượng chi phí theo $nprobe$ | Truy vấn IVF-PQ, ước lượng chi phí | 5 | 07.9, 07.10; tệp: 07.13, 07.16, 07.17, 07.19 |
| 6 | Chọn chỉ mục cho một ngân sách thời gian và bộ nhớ | Chọn chỉ mục theo ngân sách | 6, tình huống | 07.11; tệp: 07.13, 07.15, 07.16, 07.17 |

Dạng ngắn đếm âm tiết: 8, 5, 8, 9, 8, 6 (≤ 12). Mỗi mục tiêu có bài tập (BT-DSFA-7); mục tiêu 2, 3 chỉ có bài trong ghi chú vì P8, P9 và NB8 không có bài tập về đồ thị lân cận (review-log cũ); bảng mục tiêu của `exercises.md` ghi "—". Cập nhật 2026-12-23 theo `exercises.md` đã duyệt (07.12–07.19; "tệp:" là bài trong `exercises.md`).

### 6.2 Khái niệm cốt lõi (GC9, GC18; ví dụ và phản ví dụ đặt cạnh phát biểu)

| # | Khái niệm | Ví dụ | Phản ví dụ |
|---|---|---|---|
| K1 | độ thu hồi tại $K$ trên phần đã đo (Mệnh đề 07.4) | $V=\{y_1,y_3,y_4,y_5\}$: $2/3$ | trả 3 điểm gần nhất của $V$ vẫn thiếu $y_2$ dù khoảng cách đo đúng |
| K2 | tìm kiếm chùm và bất biến trên phần đã duyệt | $ef=3$ trả $\{z,u,t\}$ | $ef=2$ dừng ở $\{b,a\}$: đúng trên $V$, sai trên cả đồ thị |
| K3 | khoảng cách bất đối xứng qua bảng tra | $0{,}02+0{,}29=0{,}31$ | SDC lượng tử cả $q$ (sai số hai phía) |
| K4 | phần dư so với tâm thô | $1{,}25$ = khoảng cách thật | truy vấn dư của danh sách khác: $31{,}25$ |

### 6.3 Tiên quyết (bảng `Nhóm | Số hiệu | Phát biểu lại | Dùng ở`; kết thúc bằng "**Câu hỏi ôn nhanh.**" 3 câu)

| Nhóm | Số hiệu | Phát biểu lại (một câu) | Dùng ở |
|---|---|---|---|
| Bài 01 | Định nghĩa 01.2 | $k$ hàng xóm gần nhất chính xác | Mục 1 |
| Bài 01 | Mệnh đề 01.16 | xác minh ứng viên bằng khoảng cách gốc | Mục 1, nhận xét xếp hạng lại |
| Bài 01 | Định nghĩa 01.17 | độ thu hồi tại $k$ | Mục 1–5 |
| Bài 06 | Định nghĩa 06.2, 06.16 (theo dàn ý Bài 06) | tiên đề độ đo (bất đẳng thức tam giác); khoảng cách Euclid $L_2$ | Mệnh đề 07.20, mọi ví dụ |
| Bài 06 | Thuật toán 06.23, Mệnh đề 06.24 (theo dàn ý Bài 06) | tạo ứng viên theo họ nhạy cảm và bộ tham số sau ghép | chỉ ở bảng Mục 6 |
| cấu trúc dữ liệu | CLRS §6.5 | heap cực đại: chèn, thay gốc $O(\log K)$ | Thuật toán 07.2, mọi thuật toán sau |
| đồ thị | (học phần Toán rời rạc) | đồ thị vô hướng, láng giềng, thành phần liên thông | Mục 2–3 |
| xác suất | Bài 05, 06 | biến ngẫu nhiên đều, kỳ vọng, phân phối hình học | Mệnh đề 07.15 |

Không còn dẫn Định nghĩa 01.8 (chỉ mục băm) trừ một câu ở Mục 6; Định nghĩa 06.14, 06.22, Mệnh đề 06.26, Nhận xét 06.27, Định lý 06.36 của bản cũ đổi theo bảng §7.3 của dàn ý Bài 06 (06.2/06.16, 06.20, 06.24, 06.25, 06.34) và chỉ giữ hai dòng trên. Không lặp phân dải, họ $(d_1,d_2,p_1,p_2)$ hay cách dựng họ.

### 6.4 Ký hiệu (GC7: mỗi ký hiệu một nghĩa trong cả chương; bảng ≤ 20 dòng, bỏ bảng đối chiếu với bài báo và Faiss của bản cũ, giữ một câu "Faiss viết $M$ cho số đoạn")

> Biên tập v1 (2026-12-23, quyết định gộp 10, 11): câu "Faiss viết $M$…" bỏ (GC17); tên tham số thư viện viết dạng mã kèm ký hiệu của chương ở hai bảng ứng dụng Mục 1. Đổi ký hiệu: điểm trên đường thẳng $p_i\to a_i$ (chữ $p_1$ dành cho LSH; hình ghi chú `note-canh-dai-mot-chieu`, `note-do-thi-nhieu-tang`, `note-chen-vi-du`); phần dư $r(y)\to e(y)$, $\hat r\to\hat e$ (chữ $r$ dành cho LSH; hình `note-tep-dao-du`); $efConstruction\to ef_c$; bậc tối đa $g$ và $C_{\deg}\to\Delta$; $M_\text{tđ}\to M'$; tập chọn của Thuật toán 07.36 $R\to\Gamma$; thêm vào bảng $c$, $\prec$, $\delta$, $\Delta$, $M'$ và một dòng $b$, $r$, $d_1$, $p_1$ của Bài 06. Số dòng bảng: 20 (trên 15, GC-DSFA-5; lý do: chương có hai bài toán, bốn cấu trúc chỉ mục).
>
> Biên tập lượt 2 (2026-12-23, kiểm lại chính xác N5, sư phạm M10): ứng viên đang mở của Thuật toán 07.8 đổi $c\to g$ (chữ $c$ dành cho tâm $c_i$, $c_{j,i}$; khối mã `tim_tren_tang` đổi `dc, c` thành `dg, g`, gói mã cần đồng bộ); chứng minh Mệnh đề 07.35 đổi $H\to h_0$ (chữ $H$ dành cho heap); chứng minh Mệnh đề 07.15 viết $\exp(-h/m_L)$ thay $e^{-h/m_L}$ (chữ $e$ dành cho phần dư). Điểm gốc $s$ của đường thẳng giữ nguyên (chữ nghiêng, khác đỉnh $\mathrm s$). DiskANN (Mục 6): đồ thị và véc-tơ gốc trên SSD, bộ nhớ trong chỉ giữ mã nén khoảng 32 byte (P9 tr.35); thay quyết định gộp 17.

| Ký hiệu | Nghĩa | Ký hiệu | Nghĩa |
|---|---|---|---|
| $Y$, $y_i$, $N$, $D$ | kho, véc-tơ thứ $i$, số véc-tơ, số chiều | $q$, $K$ | truy vấn, số hàng xóm |
| $d(\cdot,\cdot)$ | khoảng cách Euclid | $\mathcal N_K(q)$, $\widehat{\mathcal N}_K(q)$ | tập đúng, tập trả |
| $n_c$, $V$ | số véc-tơ được đo, tập đã đo | $H$ | heap cỡ $K$ |
| $G$, $ep$, $ef$ | đồ thị, điểm vào, bề rộng chùm | $C$, $W$, $f$ | ứng viên, kết quả, điểm xa nhất của $W$ |
| $L$, $\ell$, $h$, $m_L$, $\rho$ | tầng cao nhất, tầng của một điểm, chỉ số tầng, hệ số tầng, $\exp(-1/m_L)$ | $M$, $M_{\max}$, $M_{\max0}$ | số láng giềng khi chèn, bậc tối đa tầng $\ge1$, tầng 0 |
| $efConstruction$, $s_{id}$, $B$ | bề rộng chùm khi chèn, byte mỗi mã định danh, số liên kết trung bình | $\mathcal C$, $k$, $c_i$ | bộ mã VQ, số tâm, tâm |
| $m$, $k^*$, $y^{(j)}$, $\mathcal C_j$, $c_{j,i}$ | số đoạn, số tâm mỗi đoạn, đoạn $j$ của $y$ (PQ-paper viết $u_j(y)$; đổi vì $u$ là tên đỉnh ở Mục 2), bộ mã con, tâm con | $\hat y$, $T[j,i]$, $\widetilde d$ | điểm tái dựng, bảng tra, khoảng cách bất đối xứng |
| $k_c$, $\mu_i$, $L_i$, $nprobe$ | số tâm thô, tâm thô, danh sách đảo, số danh sách mở | $r(y)$, $\tilde q_i$ | phần dư, truy vấn dư |

Xung đột đã tránh: $L$ (tầng cao nhất) và $L_i$ (danh sách đảo) khác dạng có chỉ số: người soạn kiểm chỗ nào cũng phân biệt được, nếu không đổi danh sách thành $\mathcal L_i$ (rủi ro R4). $C$ (ứng viên) và $\mathcal C$ (bộ mã) khác kiểu chữ, theo HNSW-paper và PQ-paper. $k$ (số tâm VQ) khác $K$; $m$ (đoạn) khác $M$, $m_L$.

## 7. Đối chiếu cũ → mới và ngân sách độ dài

### 7.1 Khối của ghi chú cũ (số chữ đo bằng `chk-dem.py`, phần chữ, không kể mã)

| Khối cũ (chữ) | Quyết định | Mới | Vì sao an toàn khi bớt |
|---|---|---|---|
| đoạn dẫn (131), mục tiêu (191) | viết lại | đoạn dẫn, 6 mục tiêu | GC-DSFA-2 |
| tiên quyết (489) | rút | bảng mục 6.3 (≈ 250) | số Bài 06 theo dàn ý mới |
| bảng ký hiệu + quy ước + bảng đối chiếu bài báo/Faiss (1 023) | rút | bảng mục 6.4 (≈ 350) | đối chiếu chỉ một câu; tên tham số thư viện ở bảng U1, U2 |
| đoạn mở Mục 1 (BIODS) + hình | giữ, rút | mở Mục 1.1 | |
| Ví dụ 07.1 (186) | giữ | Ví dụ 07.1 | |
| Định nghĩa 07.1 (146) | giữ, gộp phần trung bình của 07.4 | Định nghĩa 07.1 | |
| Thuật toán 07.2 (251), Mệnh đề 07.3 (116) + chứng minh (287) | giữ, rút chứng minh | Thuật toán 07.2, Mệnh đề 07.3 | bất biến đủ; phản ví dụ bỏ |
| "Trong thực hành" in đậm (gt bằng `faiss.knn`) | bỏ | — | GC-DSFA-13; NB8 ô 16–20 ở recitation |
| Định nghĩa 07.4 (80) | bỏ | dẫn Định nghĩa 01.17 | Bài 01 đã định nghĩa đúng khái niệm |
| Ví dụ 07.2 (103) | giữ | Ví dụ 07.2 | |
| Nhận xét 07.5 recall@R (128) | thành một câu | trong Định nghĩa 07.1 | không mục tiêu nào cần |
| Nhận xét 07.6 bốn trục (141) | chuyển | bảng Mục 6 | |
| Mệnh đề 07.7 (175) + chứng minh (194) | tách | Mệnh đề 07.4 (Mục 2), 07.20 (Mục 4) | hai tính chất, mỗi bài toán một |
| bảng LSH/đồ thị/PQ/IVF-PQ ở 1.3; "Trong thực hành" xếp hạng lại | chuyển | Mục 6; Nhận xét 07.29 | |
| Bài tập 07.1, 07.2 | giữ | Bài tập 07.1, 07.2 | |
| Bài tập 07.3 | bỏ | — | trùng mục tiêu 6 với Bài tập 07.11 |
| Định nghĩa 07.8 (112) | giữ | Định nghĩa 07.5 | |
| Ví dụ 07.3 (184) | giữ | Ví dụ 07.5 | |
| Thuật toán 07.9 tham lam (150) | bỏ khối | mô tả bằng lời + Hệ quả 07.10 | tham lam = `TÌM-TRÊN-TẦNG` với $ef=1$ |
| Định nghĩa 07.10, Mệnh đề 07.11 (+136) | giữ, rút chứng minh | Định nghĩa 07.6, Mệnh đề 07.7 | |
| Ví dụ 07.4 (298) | giữ (bảng thay văn xuôi) | Ví dụ 07.6 | |
| Thuật toán 07.12 (315), Mệnh đề 07.13 (120) + chứng minh (326) | giữ, rút; thêm chi phí | Thuật toán 07.8, Mệnh đề 07.9 | |
| Hệ quả 07.14 (91) + chứng minh (229) | giữ, rút chứng minh | Hệ quả 07.10 | |
| Ví dụ 07.5 (139) | giữ | Ví dụ 07.7 (trường hợp biên) | |
| Nhận xét 07.15 (118) | rút | Nhận xét 07.11 | |
| Bài tập 07.4, 07.5 | giữ | Bài tập 07.3, 07.4 | |
| Ví dụ 07.6 (192), Định nghĩa 07.16 (87), Ví dụ 07.7 (137), Thuật toán 07.17 (152), Hệ quả 07.18 (74+51) | giữ | Ví dụ 07.8, Định nghĩa 07.12, Ví dụ 07.9, Thuật toán 07.13, Hệ quả 07.14 | |
| Mệnh đề 07.19 (86+145), Ví dụ 07.8 (114) | giữ | Mệnh đề 07.15, Ví dụ 07.10 | |
| Ví dụ 07.9 (185), Thuật toán 07.20 (318) | giữ | Ví dụ 07.11, Thuật toán 07.16 | đổi thứ tự: mã giả trước, chạy tay ngay sau |
| Mệnh đề 07.21 (216) + phác thảo (238) | chuyển | đọc thêm, Mệnh đề 07.35 | giả thiết lý tưởng, không gắn mục tiêu; thân bài giữ Nhận xét 07.17 |
| Mệnh đề 07.22 (112+55), Ví dụ 07.10 (71) | giữ | Mệnh đề 07.18, Ví dụ 07.12 | |
| Nhận xét 07.23 (152) | rút | Nhận xét 07.19 | |
| Bài tập 07.6, 07.7 | giữ | Bài tập 07.5, 07.6 | |
| Ví dụ 07.11 (85), Định nghĩa 07.24 (96) | giữ | Ví dụ 07.13, Định nghĩa 07.21 | |
| Thuật toán 07.25 (90) | bỏ khối | công thức trong Định nghĩa 07.21 | |
| Nhận xét 07.26 (118) | rút | Nhận xét 07.22 | |
| Ví dụ 07.12 (73) | thành một câu | Mục 4.2 | |
| Định nghĩa 07.27, Ví dụ 07.13, Mệnh đề 07.28 (+139) | giữ, rút chứng minh | Định nghĩa 07.23, Ví dụ 07.14, Mệnh đề 07.24 | |
| "Trong thực hành" in đậm ($k^*$ và $m$) | chuyển | Nhận xét 07.29, bài tập NB8 ô 98–99 | GC-DSFA-13 |
| Ví dụ 07.14 (150) | rút nửa sau | Ví dụ 07.15 | nửa đầu (VQ 64 bit) đã ở câu $2^{64}$ |
| Ví dụ 07.15, Định nghĩa 07.29, Mệnh đề 07.30 | giữ | Ví dụ 07.16, Định nghĩa 07.25, Mệnh đề 07.26 | |
| Mệnh đề 07.31 (98+71) | chuyển phần ADC, bỏ phần SDC | Mệnh đề 07.20 | Q3 |
| Thuật toán 07.32 (191) | giữ, tách cost thành mệnh đề | Thuật toán 07.27, Mệnh đề 07.28; thêm Ví dụ 07.17 | |
| Ví dụ 07.16 (116), Nhận xét 07.33 (82) | giữ | Ví dụ 07.18, Nhận xét 07.29 | |
| Bài tập 07.8, 07.9 | giữ | Bài tập 07.7, 07.8 | |
| Bài tập 07.10 (GIST) | thành câu tự kiểm tra | Mục 4 | |
| Ví dụ 07.17, Định nghĩa 07.34, Ví dụ 07.18, Mệnh đề 07.35 | giữ, rút chứng minh | Ví dụ 07.19, Định nghĩa 07.30, Ví dụ 07.20, Mệnh đề 07.31 | |
| Thuật toán 07.36 (258), Ví dụ 07.19, Mệnh đề 07.37, Ví dụ 07.20 (138) | giữ; bỏ câu băng thông | Thuật toán 07.32, Ví dụ 07.21, Mệnh đề 07.33, Ví dụ 07.22 | |
| Nhận xét 07.38 (99) | rút | Nhận xét 07.34 | |
| Bài tập 07.11, 07.13 | giữ | Bài tập 07.9, 07.10 | |
| Bài tập 07.12 | thành câu tự kiểm tra | Mục 5 | |
| Mục 6 bảng (≈ 400) + Bài tập 07.14 | giữ, thêm cột nguồn thiếu | Mục 6 + Bài tập 07.11 | |
| Đọc thêm Thuật toán 07.39, Ví dụ 07.21 (191) | giữ | Thuật toán 07.36, Ví dụ 07.23 | |
| Tình huống 07.1 (318), 07.2 (278) | giữ, rút về bốn nhãn | Tình huống 07.1, 07.2 | |
| "Ứng dụng trong các bài sau và hệ thống" (≈ 170) | bỏ | — | điều hướng; hệ thống đã ở U1, U2 |
| Tóm tắt (790) | viết lại | 6 gạch đầu dòng + 4 câu ôn (≈ 450) | GC-DSFA-14 |
| tài liệu tham khảo (342) | giữ, thêm URL tài liệu thư viện, ngày truy cập 2026-12-23 | | |

### 7.2 Ngân sách chữ (`wc -w`, không kể khối mã; trần cứng 16 000 cho kế hoạch, 20 000 cho quy định)

| Phần | Cũ | Mới (dự kiến) |
|---|---|---|
| đoạn dẫn, mục tiêu, tiên quyết, ký hiệu | 1 834 | 1 200 |
| Mục 1 | 4 498 | 2 200 |
| Mục 2 | 4 726 | 2 700 |
| Mục 3 | 4 249 | 2 500 |
| Mục 4 | 3 812 | 2 600 |
| Mục 5 | 2 830 | 1 900 |
| Mục 6 | 605 | 450 |
| Đọc thêm | 409 | 700 |
| Tình huống | 765 | 550 |
| Tóm tắt, câu ôn | 790 | 450 |
| Bài tập củng cố, tài liệu | 376 | 350 |
| **Tổng** | **24 894** | **15 600** |

Trong mỗi mục, bài tập cuối mục kèm gợi ý và lời giải chiếm ≈ 450 từ (11 bài, ≈ 2 500 từ, so với 2 583 cũ cho 14 bài) và "Câu hỏi tự kiểm tra" ≈ 120 từ. Nếu bản nháp vượt 16 000: cắt theo thứ tự (1) Nhận xét 07.19 bỏ Elasticsearch, Milvus; (2) chứng minh Hệ quả 07.10 còn một câu; (3) Ví dụ 07.15 về một dòng; (4) đọc thêm bỏ phác thảo chứng minh.

### 7.3 Bảng số hiệu cũ → mới (cho Bài 08–14 và deck)

> Biên tập v1 (2026-12-23): không thêm, bỏ hay đổi số khối nào (Định nghĩa, Mệnh đề, Thuật toán, Hệ quả, Nhận xét 07.1–07.36; Ví dụ 07.1–07.23; Bài tập 07.1–07.11; Tình huống 07.1–07.2). Số liệu không đổi; chỉ đổi cách ghi: 125,5 TB, 12 553 byte là cận trên kỳ vọng ("tối đa"), 97,9% là cận dưới ("ít nhất"); Bài tập 07.5 (a) kết luận "Mệnh đề 07.18 không bảo đảm vừa 64 GB", (b) 61,23 GB.

Định nghĩa 07.1 → 07.1; Thuật toán 07.2 → 07.2; Mệnh đề 07.3 → 07.3; Định nghĩa 07.4 → bỏ (Định nghĩa 01.17); Mệnh đề 07.7 → 07.4 + 07.20; Định nghĩa 07.8 → 07.5; Thuật toán 07.9 → bỏ; Định nghĩa 07.10 → 07.6; Mệnh đề 07.11 → 07.7; Thuật toán 07.12 → 07.8; Mệnh đề 07.13 → 07.9; Hệ quả 07.14 → 07.10; Nhận xét 07.15 → 07.11; Định nghĩa 07.16 → 07.12; Thuật toán 07.17 → 07.13; Hệ quả 07.18 → 07.14; Mệnh đề 07.19 → 07.15; Thuật toán 07.20 → 07.16; Mệnh đề 07.21 → 07.35 (đọc thêm); Mệnh đề 07.22 → 07.18; Nhận xét 07.23 → 07.19; Định nghĩa 07.24 → 07.21; Thuật toán 07.25 → bỏ; Nhận xét 07.26 → 07.22; Định nghĩa 07.27 → 07.23; Mệnh đề 07.28 → 07.24; Định nghĩa 07.29 → 07.25; Mệnh đề 07.30 → 07.26; Mệnh đề 07.31 → 07.20 (phần ADC); Thuật toán 07.32 → 07.27 (+ Mệnh đề 07.28 mới); Nhận xét 07.33 → 07.29; Định nghĩa 07.34 → 07.30; Mệnh đề 07.35 → 07.31; Thuật toán 07.36 → 07.32; Mệnh đề 07.37 → 07.33; Nhận xét 07.38 → 07.34; Thuật toán 07.39 → 07.36. Mới: Mệnh đề 07.4, 07.20, 07.28; Nhận xét 07.17. Ví dụ: 07.1, 07.2 giữ; 07.3, 07.4, 07.17 mới; cũ 07.3–07.11 → 07.5–07.13; cũ 07.12 → bỏ (một câu); cũ 07.13–07.15 → 07.14–07.16; cũ 07.16–07.21 → 07.18–07.23. Bài tập cũ 07.15–07.19 (`exercises.md`) → 07.12–07.16. Không bài nào khác dẫn số Bài 07 (`grep` 2026-12-23).

## 8. Nguồn theo mục và lỗi nguồn

### 8.1 Nguồn theo mục (trang PDF; đã đối chiếu bằng văn bản trích 2026-12-23)

| Mục | Nguồn chính | Nguồn phụ |
|---|---|---|
| 1 | Bài 01 (Định nghĩa 01.2, 01.17, Mệnh đề 01.16); BIODS tr.17 (quy mô) | CLRS §6.5 (heap); PQ-paper §V (recall@R, một câu) |
| 2 | HNSW-paper Alg. 2 (tr. PDF 4); P9 tr.8 (tham lam), tr.9 (tìm kiếm chùm) | hnswlib, pgvector (Nhận xét 07.11) |
| 3 | HNSW-paper §3 (tr. PDF 3), Alg. 1, 3, 5 (tr. PDF 4–5), §4.1 (tr. PDF 5–7), §4.2.3 (tr. PDF 8); P9 tr.17–19 | Faiss wiki, pgvector, Elasticsearch (Nhận xét 07.19) |
| 4 | PQ-paper §II.A–B (tr. PDF 3–4), §III.A (tr. PDF 5); P8 tr.8, 10, 24–27, 30–33 | Faiss wiki `IndexPQ` (Nhận xét 07.29) |
| 5 | PQ-paper §IV.A–C (tr. PDF 7–8); P8 tr.21–22, 54–55 | Faiss Faster-search, Lower-memory-footprint; Milvus IVF_PQ |
| 6 | tổng hợp Mục 1–5; Bài 06 (Thuật toán 06.23, Mệnh đề 06.24 theo dàn ý Bài 06) | `sources/source.md` dòng 456 |
| đọc thêm | HNSW-paper §3 (Delaunay, tr. PDF 2–3), Alg. 4 (tr. PDF 5) | P9 tr.14–16 |
| tình huống | BIODS tr.17 + giả định học phần (07.1); NB8 ô 2, 6, 27–28, 35, 38 (07.2) | |

Mọi con số do học phần dựng (năm điểm, đồ thị bảy đỉnh, đường thẳng, $x=2{,}6$, ba tâm, hai đoạn, bốn mã, mười sáu điểm, bốn ứng viên đa dạng, $10^{12}$ phép/s, 10 ms, 6 TB, $k_c=10^5$, $nprobe=64$, $M=16$, $s_{id}$) không ghi nguồn trong thân bài (GC25); chỉ số liệu chép từ nguồn (BIODS $N$, $D$; NB8 106 khoảng cách) mang trích dẫn trong thân.

### 8.2 Lỗi và sai lệch của nguồn (tính lại; chỉ ghi ở `review-log.md`, không vào ghi chú)

| Nguồn | Chỗ | Nguồn viết | Đúng | Kiểm |
|---|---|---|---|---|
| HNSW-paper | §4.2.1 | xác suất lên tầng $p=\exp(-m_L)$ | $\rho=e^{-1/m_L}$ (từ $\ell=\lfloor-\ln U\,m_L\rfloor$); cận bước mỗi tầng $1/\rho$ | [tính lại ✓] |
| HNSW-paper | §4.2.2 | $\mathbb E[l+1]=1+m_L$ | bỏ qua phần nguyên; đúng $1+\rho/(1-\rho)$ | [tính lại ✓: $m_L=1/\ln16$ cho $1{,}0667$, không phải $1{,}3607$] |
| HNSW-paper | §4.2.3 | "60–450 bytes", 302 B với $(M_{\max0}+m_LM_{\max})$ | 53–388 B với $s_{id}=4$; 264,5 B ở $M=16$, $s_{id}=8$ | [tính lại ✓] |
| HNSW-paper | §4.1 so với §4.2.3 | $M$ "5–48" và "6–48" | ghi chú dùng một khoảng có dẫn mục | — |
| P8 | tr.33 | "k=1 → binary encoding" | mã nhị phân ứng với $k^*=2$ | — |
| BIODS | bìa L12 | tiêu đề *Improving LLM Performance* | chỉ dùng tr.17–18 làm bối cảnh | — |

## 9. Tình huống và nhầm lẫn

### 9.1 Tình huống áp dụng (GC-DSFA-12: ≥ 2, một tình huống giả thiết không thỏa)

- **Tình huống 07.1 (Truy hồi ngữ nghĩa trên kho mười tỷ véc-tơ, 6 TB và 10 ms):** quét đầy đủ $30{,}72$ s, $122{,}88$ TB; HNSW $\approx125{,}5$ TB; quét PQ $5{,}12$ s, $5{,}12$ TB; IVF-PQ $\approx3{,}6$ ms, $5{,}2$ TB [tính lại ✓]. Giả thiết: danh sách cân bằng, $10^{12}$ phép/s; kết luận có điều kiện, độ thu hồi phải đo.
- **Tình huống 07.2 (Danh sách lệch trên dữ liệu tổng hợp; NB8):** giả thiết cân bằng của Mệnh đề 07.33(b) **không thỏa** ($10^4/4096\approx2{,}44$ không nguyên; danh sách được mở chứa trung bình $106/13\approx8{,}15$ véc-tơ). Dự đoán $31{,}7$, đo 106 ($\times3{,}34$); tổng $4\,202$ khoảng cách, chỉ ít hơn quét đủ $2{,}38$ lần [tính lại ✓]. Diễn giải: Mệnh đề 07.33(a) vẫn đúng; (b) phải đo cỡ danh sách trước khi dùng.

### 9.2 Nhầm lẫn có nguồn (GC11; mỗi nhầm lẫn đặt cạnh khái niệm, ≤ 2 câu)

| Nhầm lẫn | Nguồn ghi nhận | Đặt ở |
|---|---|---|
| đặt bề rộng chùm nhỏ hơn số kết quả cần trả | hnswlib README: "ef should always be > k" | Nhận xét 07.11 |
| coi khoảng cách do chỉ mục nén trả về là khoảng cách thật (khoảng cách tới chính mình khác 0) | Faiss wiki Lower-memory-footprint: "the distances that are returned … are also approximations" | Ví dụ 07.16 |
| dùng $nprobe\cdot N/k_c$ khi danh sách lệch | NB8 ô 38 (106 so với dự đoán) | Tình huống 07.2 |
| coi "logarithmic complexity scaling" của HNSW là bảo đảm cho mọi dữ liệu | HNSW-paper tóm tắt và §3 nêu điều kiện dữ liệu; quyết định review-log cũ | Nhận xét 07.17 |
| hiểu $nprobe$ là số điểm được đo | Faiss Faster-search: "the number of cells … that are visited" | Định nghĩa 07.30 |

## 10. Gói mã `materials/lec-07/code/` (NT-DSFA-14 bước 7, NT-DSFA-16 e)

**Quyết định: viết mới** (Bài 07 chưa có gói). Khuôn: gói Bài 06 mới (`BoDem`, `check_practice.py`, `practice-README.md`): docstring tiếng Việt, "Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn" (`heapq`, `math`, `random`, `fractions`), tên biến ASCII, dấu chấm thập phân trong đầu ra (ngoại lệ VP-DSFA-4), hạt giống cố định. Không dùng `numpy`, Faiss (Faiss chỉ trong sổ NB8 của recitation).

| Tệp | Hàm (trùng tên thủ tục trong mã giả) | Bộ đếm (`BoDem`) | Dùng ở |
|---|---|---|---|
| `bo_dem.py` | lớp `BoDem`: `phep_do`, `phep_tra`, `thao_tac_heap` | — | mọi tệp |
| `quet_day_du.py` | `khoang_cach(x, y)`, `giu_k_nho_nhat(H, i, delta, K)`, `quet_day_du(Y, q, K)`, `do_thu_hoi(tra, dung)` | phép đo, heap; kiểm 5 phép đo, kết quả $\{2,4,5\}$ | Mục 1 |
| `do_thi.py` | `tim_tren_tang(q, ep, ef, G, kc)` (tham lam = `ef=1`), `la_cuc_tieu_cuc_bo(G, v, kc)` | phép đo; kiểm 4 / 4 / 7 phép đo với $ef=1,2,3$ | Mục 2 |
| `hnsw.py` | `rut_tang(m_L, rng)`, `chon_lang_gieng(W, M, kc)`, `cat_bac(G, v, M_max, kc)`, `chen_hnsw(...)`, `tim_hnsw(q, K, ef)`, `bo_nho_ky_vong(N, D, M, s_id, m_L)` | phép đo; kiểm vết chèn $x=2{,}6$ và ba tầng | Mục 3 |
| `pq.py` | `ma_hoa_pq(y, bo_ma)`, `tai_dung(ma, bo_ma)`, `lap_bang_tra(q, bo_ma)`, `cham_ma(T, ma)`, `quet_ma_pq(q, cac_ma, bo_ma, K)`, `kmeans_nho(diem, k, so_vong)` | phép tra; kiểm $T$, $0{,}31$, bốn mã | Mục 4 |
| `ivf_pq.py` | `chon_danh_sach(q, tam, nprobe)`, `lap_tep_dao(Y, tam)`, `tim_ivf_pq(q, K, nprobe, ...)` | phép đo tới tâm, phép tra; kiểm $nprobe=1,2,3$ | Mục 5 |
| `uoc_tinh.py` | `chi_phi_quet_day_du`, `chi_phi_quet_pq`, `chi_phi_ivf_pq`, `phan_phoi_tang` (kho mười tỷ) | — | Mục 1, 3, 4, 5, Tình huống 07.1 |
| `du_lieu.py` | `nam_diem()`, `do_thi_bay_dinh()`, `muoi_hai_diem()`, `hai_doan()`, `muoi_sau_diem()`, `bon_ung_vien()` | — | mọi tệp |
| `check_practice.py` | kiểm mọi con số của ghi chú (danh sách dưới) | — | — |
| `practice-README.md` | môi trường, bản đồ tệp, bảng "Thủ tục | Hàm | Tệp", lệnh chạy, kết quả mong đợi | — | — |

`check_practice.py` kiểm (đã tính lại ✓ trong `chk-so.py`): $30{,}72$ s, $122{,}88$ TB, $3\,255\,208$, $600$ B, $20{,}48$; vết heap năm điểm; tham lam từ $e$ (dừng $b$, 4) và từ $s$ (tới $z$, 5); chùm $ef=1,2,3$; đồ thị $u,v,w,z$ ($ef=2$: $W=\{v,u\}$, $ef=3$: $\{z,v,u\}$); đường thẳng 6/3/6 bước; ba tầng; chèn $x=2{,}6$; $N\rho^k$; $8{,}30$; $1/15$; $B=33{,}07$, $264{,}5$, $12\,552{,}5$, $125{,}5$ TB, $97{,}9\%$; Bài tập 07.5 ($64{,}43$ GB, $61{,}24$ GB); Bài tập 07.6 ($2{,}5\cdot10^5$, $6{,}25\cdot10^4$, $976{,}6$, $k=10$, $1/3$); $52{,}8$ và $388{,}1$ B; VQ $3{,}05/0{,}25/5{,}45$ và $2{,}61/4{,}21/0{,}61$; PQ $0{,}08/6{,}48/7{,}3/0{,}1$; $T$; $0{,}31$, $0{,}07$, $0{,}2922\le0{,}4243$; bốn mã; bảng Bài tập 07.8 ($3{,}6$; $0{,}8$); GIST ($8$ B, $245\,760$, 480); $5{,}12$ TB, 24 lần, $3{,}15$ MB, $5{,}12$ s; mười sáu điểm (gán, $y_3$, khoảng cách); phần dư $1{,}25$/$31{,}25$; độ thu hồi $3/4$, $5/6$, $1$ (Bài tập 07.9) và $2/3$, $1$ (ví dụ); $3{,}63\cdot10^9$, $5{,}2$ TB, $1{,}23$ GB; Bài tập 07.11 ($m\le292\Rightarrow256$, $2{,}64$ TB, $\approx2{,}0$ ms); câu ôn một tỷ ($5\cdot10^5$, $4\cdot10^6$, $2\,000$); NB8 $31{,}7$, $\times3{,}34$, $4\,202$, $2{,}38$; đa dạng $\{v_1,v_4\}$.

Khối mã trong ghi chú (gập, mỗi khối ≤ 30 dòng, chép nguyên văn từ tệp, bản rút không bộ đếm): Mục 1 `giu_k_nho_nhat`, `quet_day_du`; Mục 2 `tim_tren_tang`; Mục 3 `rut_tang`, `chen_hnsw` (rút), `tim_hnsw`; Mục 4 `ma_hoa_pq`, `lap_bang_tra`, `cham_ma`, `quet_ma_pq`; Mục 5 `chon_danh_sach`, `tim_ivf_pq`.

Bảng thủ tục ↔ hàm: `QUÉT-ĐẦY-ĐỦ` ↔ `quet_day_du`; `GIỮ-K-NHỎ-NHẤT` ↔ `giu_k_nho_nhat`; `TÌM-TRÊN-TẦNG` ↔ `tim_tren_tang`; `TÌM-HNSW` ↔ `tim_hnsw`; `CHÈN-HNSW` ↔ `chen_hnsw`; `RÚT-TẦNG` ↔ `rut_tang`; `CHỌN-LÁNG-GIỀNG` ↔ `chon_lang_gieng`; `CẮT-BẬC` ↔ `cat_bac`; `MÃ-HÓA-PQ` ↔ `ma_hoa_pq`; `LẬP-BẢNG-TRA` ↔ `lap_bang_tra`; `CHẤM-MÃ` ↔ `cham_ma`; `QUÉT-MÃ-PQ` ↔ `quet_ma_pq`; `CHỌN-DANH-SÁCH` ↔ `chon_danh_sach`; `TÌM-IVF-PQ` ↔ `tim_ivf_pq`; đọc thêm `CHỌN-ĐA-DẠNG` ↔ `chon_da_dang` (trong `hnsw.py`).

## 11. Bài tập (BT-DSFA-1–11)

### 11.1 Bài tập cuối mục trong ghi chú (học phần dựng; BT-DSFA-1 chỉ ràng buộc `exercises.md`; mỗi bài một `hint`, một `solution` chia "**Câu (a).**…" kết bằng "**Kiểm tra lại.**", BT-DSFA-5)

| Mới | Cũ | Mục | Mức | Nội dung, số kiểm | Mục tiêu |
|---|---|---|---|---|---|
| 07.1 | 07.1 | 1 | tính toán | $10^{13}$ phép/s: $3{,}072$ s, gấp $307{,}2$ lần; $n_c\le3{,}26\cdot10^7$ [tính lại ✓] | 1 |
| 07.2 | 07.2 | 1 | nhận biết | độ thu hồi $2/5$; trung bình $0{,}9$, tỷ lệ đủ $0{,}9$ | 1 |
| 07.3 | 07.4 | 2 | tính toán | tham lam từ $s$: tới $z$, 5 phép đo [tính lại ✓] | 2 |
| 07.4 | 07.5 | 2 | tính toán | đồ thị $u{:}8,v{:}6,w{:}9,z{:}2$: $ef=2$ hai thứ tự duyệt (cùng $W=\{v,u\}$ vì điều kiện thêm so với $f$ tính lại), $ef=3$ tới $z$ [tính lại ✓; người soạn kiểm lại lời giải cũ phần (b) theo mã giả mới] | 2 |
| 07.5 | 07.6 | 3 | tính toán | $10^8$, $D=128$: $s_{id}=4$; $M=16$: $64{,}43$ GB > 64; $M=12$: $61{,}24$ GB [tính lại ✓] | 3 |
| 07.6 | 07.7 | 3 | tính toán | $m_L=1/\ln4$: $\rho=1/4$; $2{,}5\cdot10^5$, $6{,}25\cdot10^4$, $976{,}6$; tầng $h=10$ đầu tiên có kỳ vọng < 1; $\mathbb E[\ell]=1/3$ [tính lại ✓] | 3 |
| 07.7 | 07.8 | 4 | tính toán | $y=(0{,}6;1{,}5)$: $2{,}61;\ 4{,}21;\ 0{,}61$; mã 2, sai số $0{,}61$ [tính lại ✓] | 4 |
| 07.8 | 07.9 | 4 | tính toán | bảng $3\times4$: mã $(2,0,3)$ cho $3{,}6$; nhỏ nhất $(2,1,3)$ cho $0{,}8$ [tính lại ✓] | 4 |
| 07.9 | 07.11 | 5 | tính toán | độ thu hồi $3/4$, $5/6$, $1$ [tính lại ✓] | 5 |
| 07.10 | 07.13 | 5 | vận dụng | chẩn đoán: $6/10$; 3 chưa đo (Mệnh đề 07.4), 1 xếp sai (Mệnh đề 07.20); xếp hạng lại 20 ứng viên: $7/10$; tăng $nprobe$ | 5 |
| 07.11 | 07.14 | 6 | vận dụng | 3 TB: $m=256$, $2{,}64$ TB, $\approx2{,}0\cdot10^9$ phép, $\approx2{,}0$ ms [tính lại ✓] | 6 |

Mỗi mục nội dung có ít nhất một bài tính toán (BT-DSFA-7). Bài tập 07.3, 07.10, 07.12 cũ: bỏ hoặc thành câu tự kiểm tra (mục 7.1).

### 11.2 `exercises.md` (BT-DSFA-2: chỉ Princeton COS 597A; khung BT-DSFA-4; không tự dựng; mọi chỗ chỉnh ghi ở review-log theo BT-DSFA-6)

| Mới | Cũ (2026-11) | Nguồn (đã kiểm trong tệp 2026-12-23) | Mức | Câu làm ở nhà | Mục tiêu |
|---|---|---|---|---|---|
| 07.12 | 07.17 | NB8 ô 82–95, ô 6–9, ô 89 (cỡ mã PQ $4\times8$, so với VQ 4096 tâm) | nhận biết | (c): MSE ô 88, ô 9 | 4 |
| 07.13 | 07.16 | P8 tr.22 ("Exercise: find optimal k as a function of n for fixed nprobe"); NB8 ô 49–50; hàm chi phí $F(k_c)$, $\lambda=\mathit{nprobe}\cdot N$ | tính toán | — | 5, 6 |
| 07.14 | 07.15 | NB8 ô 83–97, nhiệm vụ ô 96 ("reconstruct vector no 123 -- TODO") | tính toán | (c): chạy ô 97 | 4 |
| 07.15 | 07.18 | NB8 ô 98–99 (ngân sách 6 byte, $m=4,8,16$); P8 tr.32–33 | vận dụng | (c): MSE, thời gian ô 99 | 4, 6 |
| 07.16 | 07.19 | NB8 ô 148–155 (`IVF200,PQ16x8np`, $\mathit{nprobe}=2,5,10,20,50$) | vận dụng | (d): `nok`, thời gian ô 155 | 1, 5, 6 |
| 07.17 | — | P8 tr.22; NB8 ô 50; gói `uoc_tinh.ivf_pq` | Thực hành | — | 5, 6 |
| 07.18 | — | NB8 ô 87–97 (nhiệm vụ ô 96) trên dữ liệu Ví dụ 07.14; gói `pq` | Thực hành | — | 4 |
| 07.19 | — | NB8 ô 155; P8 tr.21–22, trên dữ liệu Ví dụ 07.19; gói `ivf_pq.tim_ivf_pq_co_dem` | Thực hành | — | 1, 5 |

Cập nhật 2026-12-23 theo `exercises.md` đã duyệt (hai vòng rà chính xác, sư phạm–mạch): 07.12 ↔ 07.14 đổi chỗ so với bản nháp để đề sau không lộ lời giải đề trước, theo thứ tự ô của sổ. Khung BT-DSFA-4: ba mức rồi `## Thực hành` (07.17–07.19 chạy gói `materials/lec-07/code/`, liên kết `code.zip`, `practice-README.md`; dữ liệu ví dụ của ghi chú cho 07.18, 07.19, tiền lệ Bài tập 13.15). Câu cần số đo Faiss ghi "(Làm ở nhà)" ở đầu câu; lời giải nêu cách đọc kết quả và điều kiểm được, không ghi số đo cố định. Bảng chỉnh nguồn từng chỗ (BT-DSFA-6) ở `review-log.md`. Không có bài nguồn cho mục tiêu 2, 3 (P8, P9, NB8 không có bài tập về đồ thị lân cận): độ phủ do Bài tập 07.3–07.6 trong ghi chú.

### 11.3 Bài tập trên lớp (recitation, 11 trang, 60 phút)

Chỉ các câu tính được của 07.12–07.16; câu "(Làm ở nhà)" (07.12 (c), 07.14 (c), 07.15 (c), 07.16 (d)) chỉ nêu một dòng trên trang đề, không giải trên lớp. Trang tiêu đề; một trang quy ước NB8 (dữ liệu ô 2, tập đúng ô 21, `nok/100` $=\overline{\operatorname{recall@}1}$ theo Định nghĩa 07.1 với $K=1$); 07.12 (a)(b) (1 trang); 07.13 (a)–(c) (2 trang: đề + lời giải $k_c^{\mathrm{opt}}=\sqrt{\mathit{nprobe}\cdot N}$ từ $F(k_c)=k_c+\mathit{nprobe}\cdot N/k_c$, khoảng nguyên $\le1\,092$; $1\,093$–$17\,476$; $17\,477$–$279\,620$; $\ge279\,621$); 07.14 (a)(b) (2 trang); 07.15 (a)(b) (2 trang); 07.16 (a)–(c) (2 trang). Mỗi trang ghi số bài, ô hoặc trang nguồn ở mặt trang (CLAUDE.md "Recitation exercises"). Bài tổng hợp của mạch Tổng kết (NT-DSFA-10, không trùng recitation): 07.17 hoặc 07.19; bảng "Bài tập về nhà" ghi 07.12–07.16 "(trên lớp)".

## 12. Câu hỏi mở cho điều phối viên (mỗi câu có phương án đề xuất)

- **Q1. Thuật toán chính bài toán 1.** Đề xuất: `TÌM-TRÊN-TẦNG` (có bất biến chứng minh được) làm chính, HNSW làm cải tiến. Phương án khác: HNSW làm chính (bản cũ dành cả Mục 3), tìm kiếm chùm thành thủ tục con: mất mệnh đề tính đúng cho thuật toán chính vì HNSW không có bảo đảm chung.
- **Q2. Mệnh đề 07.21 cũ ($O(\log N)$ dưới giả thiết lý tưởng) vào đọc thêm.** Đề xuất: vào đọc thêm (giả thiết Delaunay không thỏa trong thực tế, không mục tiêu nào cần); thân bài giữ Nhận xét 07.17. Phương án khác: giữ trong thân (+ ≈ 450 từ, một trang "Ý tưởng chứng minh" ở mạch 3, mạch vượt 14 trang).
- **Q3. Bỏ khoảng cách đối xứng (SDC) khỏi phần kết quả.** Đề xuất: chỉ một câu trong Định nghĩa 07.25; bỏ cận SDC của Mệnh đề 07.31 cũ. Phương án khác: giữ cận SDC (+ ≈ 120 từ), vì NB8 ô 64 có phần "symmetric".
- **Q4. Hai tính chất bài toán thay Mệnh đề 07.7 cũ.** Đề xuất: tách thành Mệnh đề 07.4 (đầu Mục 2) và 07.20 (đầu Mục 4), thêm phần (b) về khe $2\varepsilon$ (mới, chứng minh 3 dòng). Phương án khác: giữ Mệnh đề 07.7 nguyên ở Mục 1 (trái bài học "tính chất đặt đầu mục thuật toán chính").
- **Q5. Bài toán 1 dùng kho mười tỷ véc-tơ "chưa xét bộ nhớ".** Đề xuất: dùng cùng quy mô BIODS cho cả hai bài toán (một ví dụ xuyên suốt; bộ nhớ $125{,}5$ TB của HNSW chính là giới hạn mở bài toán 2). Phương án khác: bài toán 1 dùng kho $10^8$ véc-tơ $128$ chiều (dữ kiện Bài tập 07.5): vừa bộ nhớ thật nhưng thêm một quy mô thứ hai.
- **Q6. Ví dụ chạy tay mới "bốn mã" cho `QUÉT-MÃ-PQ`.** Đề xuất: thêm (bản cũ không có chạy tay sau mã giả, trái NT-DSFA-14). Phương án khác: chạy tay trên một mã duy nhất của Ví dụ 07.16 (không thấy được vai của heap).
- **Q7. Mục 6 riêng hay gộp vào tóm tắt.** Đề xuất: giữ Mục 6 ngắn (≈ 450 từ, bảng và Bài tập 07.11), ánh xạ vào mạch Tổng kết như Bài 12, 13. Phương án khác: bảng vào Tình huống 07.1, bỏ Mục 6 (− ≈ 250 từ).
- **Q8. Mô tả thẻ Bài 7 trên `index.html`** ("Tìm kiếm trên đồ thị HNSW, lượng tử hóa tích (PQ) và tệp đảo IVF-PQ; …, kèm bài tập từ sổ thực hành Princeton") vẫn đúng nội dung; đề xuất không sửa trong đợt này (planner không ghi `index.html`).
- **Q9. Nguồn ngoài giáo trình** (Faiss wiki, hnswlib, pgvector, Elasticsearch, Milvus) chỉ ở bảng U1, U2 và các khối "Trong thực hành". Đề xuất: giữ, không số hiệu năng; tài liệu tham khảo ghi URL và ngày truy cập 2026-12-23; giá trị mặc định của tham số chỉ ghi khi trích đúng tài liệu.

## 13. Hình SVG (NT29, NT30; nhãn ≤ 5 âm tiết, đo phông thật — bài học Bài 13; bộ sinh `tools/courses/ds-foundation-algorithms/2627-1/img/lec-07/generate_svg.py`, `generate_note_svg.py`)

| Mã | Tệp | Quyết định | Dùng ở |
|---|---|---|---|
| H1 | `note-cau-truc-chuong-07.svg` | sửa nhãn: hai bài toán, bốn chỉ mục, Mục 6 | ghi chú Mục 1, deck "Nội dung" |
| H2 | `do-thu-hoi.svg` | giữ (năm điểm, tập trả và tập đúng) | Mục 1 |
| — | `truy-hoi-ngu-nghia.svg` | bỏ khỏi ghi chú (một câu đủ); deck có thể giữ ở bìa ghi chú diễn giả | — |
| H3 | `do-thi-vi-du.svg`, `do-thi-tham-lam.svg` | giữ | Mục 2 |
| H4 | `cuc-tieu-cuc-bo.svg` | giữ | Mục 2 |
| H5 | `search-layer-trang-thai.svg`, `do-thi-chum.svg` | sửa nhãn `SEARCH-LAYER` → `TÌM-TRÊN-TẦNG` | Mục 2 |
| H6 | `do-thi-ef2.svg` | giữ | trường hợp biên |
| H7 | `canh-dai-mot-chieu.svg` | giữ | Mục 3 |
| H8 | `do-thi-nhieu-tang.svg` (`-gon` cho deck) | giữ | Mục 3 |
| H9 | `chen-vi-du.svg` | giữ | Mục 3 |
| H10 | `sai-so-tai-dung.svg` | **mới**: tam giác $q$, $y$, $\hat y$ và khe $2\varepsilon$ | Mệnh đề 07.20 |
| H11 | `luong-tu-hoa-vec-to.svg`, `pq-tach-doan.svg` | giữ | Mục 4 |
| H12 | `pq-vi-du.svg`, `pq-vi-du-adc.svg` | giữ; ký hiệu đoạn đổi theo mục 6.4 | Mục 4 |
| H13 | `quet-bang-tra.svg` | **mới**: bảng $T$ và bốn mã, ô được tra tô đậm | Ví dụ 07.17 |
| H14 | `tep-dao.svg`, `tep-dao-o.svg` | giữ | Mục 5 |
| H15 | `tep-dao-du.svg` | giữ | Mục 5 |
| H16 | `bon-chi-muc-kho-mo-dau.svg` | sửa: thêm cột nguồn thiếu | Mục 6, Tổng kết |
| — | `note-lan-can-da-dang.svg` (`lan-can-da-dang.svg` deck) | giữ | đọc thêm |
| — | `thuc-hanh-du-lieu.svg` | giữ | recitation |

## 14. Rủi ro

- **R1. Vượt 16 000 chữ:** bản cũ dài vì lời giải bài tập và phản ví dụ sau mỗi mệnh đề; bảng 7.2 cho thứ tự cắt. Người soạn đo bằng `note_checks.py` sau mỗi mục.
- **R2. Khẳng định quá về HNSW hay thư viện:** chỉ mô tả điều tài liệu ghi (mục 2.2, 2.3); không "nhanh hơn", "chuẩn công nghiệp", không so cận trên như giá trị thật (bài học brief chung).
- **R3. Số hiệu Bài 06 đổi:** dấu "(theo dàn ý Bài 06)"; kiểm lại với ghi chú Bài 06 mới khi nó được duyệt.
- **R4. Ký hiệu trùng (GC7):** $L$/$L_i$; đỉnh $e$ với hằng số $e$ (viết $\rho=\exp(-1/m_L)$); đỉnh $u$ với đoạn của véc-tơ (đoạn viết $y^{(j)}$, $q^{(j)}$, không dùng $u_j(\cdot)$ của PQ-paper); chỉ số tầng viết $h$ (không dùng $k$ như bản cũ); $p_1,\dots,p_{11}$ (điểm trên đường thẳng) không gặp $p_1,p_2$ của họ nhạy cảm vì Mục 6 chỉ dẫn số Bài 06.
- **R5. Mã giả `CHÈN-HNSW` dài:** tách hai trang listing, giữ một thủ tục (không thêm tên thủ tục mới, GC29).
- **R6. Bài tập 07.4 cũ (b):** lời giải cũ viết theo mã giả cũ; người soạn và vai rà toán chạy lại bằng `do_thi.py` với điều kiện thêm có $f$ tính lại.
- **R7. Faiss wiki đổi nội dung:** ghi ngày truy cập; chỉ trích câu đã thấy 2026-12-23.

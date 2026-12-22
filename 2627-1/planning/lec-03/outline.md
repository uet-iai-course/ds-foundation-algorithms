# Bài 03: PageRank: mô hình và tính toán — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 03 (bản cũ, gồm bản đồ chủ đề 2026-11-11 và các lượt sửa deck, còn trong git). Ghi chú cũ `materials/lec-03/lecture-note.md` (23 884 từ `wc -w`, trong đó 23 589 từ phần chữ và 283 từ khối mã), `exercises.md`, gói `materials/lec-03/code/` và deck `lecture-03-pagerank-mo-hinh-va-tinh-toan.html` (82 trang) là nguồn nội dung đã qua rà soát 2026-11; bản dựng lại giữ nội dung đúng của chúng và đổi thứ tự, độ dài, văn phong theo quy định mới.
>
> Căn cứ: yêu cầu người dùng 2026-12-23 (NT-DSFA-16); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-16 a–g, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md` BT1–BT13; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `sources/source.md` (dòng Bài 3: "Lập phương trình PageRank, xử lý nút cụt và tính lặp PageRank trên đồ thị nhỏ trước khi mở rộng", MMDS 3e Chương 5, §5.1–5.2; "dùng lại MapReduce từ buổi 2"); `sources/reference-slides/README.md` hàng 3; mẫu `planning/lec-13/outline.md`.
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2 gộp). Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), Chương 5, tệp `sources/textbooks/mmds-3e-ch05-link-analysis.pdf` (38 trang PDF; "tr. X" là trang in 175–212); **SL-MMDS** = trang chiếu chính thức Chương 5 phần 1, `sources/reference-slides/mmds/ch05-linkanalysis1.pdf`, số trang chiếu in ở góc; **CS246** = `sources/reference-slides/stanford-cs246/09-pagerank.pdf` (cùng nội dung SL-MMDS, lệch số trang khoảng +3). Số hiệu Bài 02 ghi theo ghi chú Bài 02 **hiện tại**, kèm dấu **[B02 cũ]**: Bài 02 đang được lập kế hoạch dựng lại song song; người soạn đổi sang số hiệu mới khi Bài 02 mới xong (tìm "[B02 cũ]" trong tệp này). Mọi con số đánh dấu [tính lại ✓] đã được tính lại bằng phân số đúng trong `scratchpad/lec03/calc/check.py`, `check2.py`; người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16).

## 0. Tóm tắt quyết định

- **Hai bài toán.**
  - Bài toán 1 (xếp hạng): từ cấu trúc liên kết của một đồ thị web, tính cho mỗi trang một điểm sao cho các điểm là một phân phối và điểm của mỗi trang bằng tổng phần điểm nó nhận từ các trang trỏ tới (MMDS §5.1.1–5.1.2).
  - Bài toán 2 (tính trên đồ thị lớn): tính một vòng của phép cập nhật điểm khi đồ thị có $n=10^9$ trang, $m\approx10^{10}$ liên kết, ma trận và véc-tơ không vừa bộ nhớ một máy (MMDS §5.2).
  - Lý do tách hai bài toán: `source.md` ghi Bài 03 "tính lặp PageRank trên đồ thị nhỏ trước khi mở rộng" và "dùng lại MapReduce từ buổi 2"; hai bài toán có giới hạn tài nguyên khác nhau (bài toán 1: số vòng và tính hội tụ; bài toán 2: bộ nhớ một tác vụ và dữ liệu qua mạng), nên mỗi bài toán có chuỗi thuật toán riêng. Bài toán 2 dùng lại phép cập nhật của bài toán 1 (giống quan hệ kết nối trộn ↔ sắp xếp ngoài ở Bài 13).
- **Thuật toán chính.**
  - Bài toán 1: **phép lặp lũy thừa** (power iteration) $r\leftarrow M_0r$ trên mô hình người lướt ngẫu nhiên, vòng đầy đủ bước 5–8 ở mạch 2. Lý do: đây là thuật toán gốc của MMDS §5.1.2 (tr.179–180, Ví dụ 5.2) và của SL-MMDS tr.25–37; nó có bất biến rõ ($r^t=M_0^tu$), chi phí $2n+m$ mỗi vòng, và giới hạn có số mở đúng hai cải tiến mà MMDS §5.1.4–5.1.5 và SL-MMDS tr.38–47 trình bày.
  - Bài toán 2: **một vòng PageRank bằng MapReduce trên danh sách liên kết ra** (MMDS §5.2.1–5.2.2: Thuật toán 02.18 [B02 cũ] với ma trận viết theo bậc ra và đích, hàm hoàn tất, cặp khởi tạo, pha tổng nút cụt), vòng đầy đủ ở mạch 4. Lý do: đây là bước đầu tiên dùng lại Bài 02 (`source.md`), có chứng minh tính đúng và chi phí đếm được, và giới hạn của nó (mỗi tác vụ giữ cả véc-tơ, $16n$ byte) là điều MMDS §5.2.3 dùng để mở cách chia khối.
  - Khác gợi ý của điều phối viên ("thuật toán chính lặp lũy thừa trên mô hình có dịch chuyển"): dàn ý đặt phép lặp **không** dịch chuyển làm thuật toán chính và đưa bù nút cụt, bước dịch chuyển vào mạch cải tiến, vì (a) MMDS và SL-MMDS trình bày đúng thứ tự này, (b) chuỗi giới hạn có số rất rõ (tổng điểm $19/48$ sau ba vòng; bẫy hút $205/288$; dao động với $\Delta_t=2/3$ mãi mãi), (c) listing của cải tiến chỉ thay hàm con MỘT-VÒNG, đúng cách "gọi lại hàm con" của NT-DSFA-14 bước 6. Phương án theo gợi ý gốc ghi ở câu hỏi mở Q1.
- **Chuỗi cải tiến** (bước 9; mỗi cải tiến một vòng ngắn: ý tưởng, mã giả, chạy tay, đánh giá; giới hạn có số của bước trước mở bước sau):
  - Bài toán 1 (mạch 3): phép lặp lũy thừa làm mất điểm ở nút cụt (biến thể C cụt: tổng $1\to3/4\to13/24\to19/48$) → **bù nút cụt** (người lướt ở nút cụt dịch chuyển đều; $\bar M=M_0+u\mathbf 1_{\mathcal D}^{\mathsf T}$; giữ tổng 1) nhưng bẫy vẫn hút điểm và đồ thị đường A⇄B⇄C vẫn dao động → **bước dịch chuyển** với xác suất $1-\beta$ (đánh thuế; ánh xạ $F$), có định lý co, cận sai số và ngưỡng dừng.
  - Bài toán 2 (mạch 5): MapReduce trên danh sách liên kết ra cần $16n=1{,}6\cdot10^{10}$ byte mỗi tác vụ để vừa đọc $r$ vừa gộp bằng Combine; chia dải dọc gây đọc ghi lặp → **chia khối $k^2$ có Combine** (MMDS §5.2.3–5.2.4), bộ nhớ $16n/k$, nhưng các cặp cùng khóa từ $k$ khối của một hàng khối chỉ gặp nhau ở Reduce ($H$ tới $12kn=6\cdot10^{10}$ byte với $k=5$) và cần $k^2$ tác vụ → **một tác vụ cho mỗi hàng khối** (MMDS §5.2.5; SL-MMDS tr.58–59 cho bản một máy), $H=12n$, $k$ tác vụ.
- **Thuật toán phụ:** loại nút cụt đệ quy và khôi phục điểm (MMDS §5.1.4) vào vùng đọc thêm, như quyết định Q4 của bản cũ (2026-11-11); công thức đánh thuế không bù và chuẩn hóa lại (SL-MMDS tr.51) cũng vào đọc thêm.
- **Ví dụ xuyên suốt** (giữ của ghi chú cũ, VP-DSFA-6): "đồ thị bốn trang" A, B, C, D của MMDS Hình 5.1 cùng hai biến thể "C cụt" (Hình 5.3) và "bẫy C" (Hình 5.6); thêm "đồ thị đường ba trang" A⇄B⇄C (mới, cho giới hạn dao động); "đồ thị một tỷ trang" ($n=10^9$, $m\approx10^{10}$; SL-MMDS tr.48, MMDS §5.2.1 tr.190) cho bài toán 2 và Tình huống 03.1.
- **Độ dài:** phần chữ khoảng 15 900 từ `wc -w` (nhắm 12 000–16 000, trần 20 000); khối mã khoảng 170 dòng, tính riêng (mục 7.1, 10).
- **Trang chiếu:** dự kiến 70 trang giảng (trần 72, NT-DSFA-16 a) và 12 trang recitation (trần 14); sáu mạch nội dung theo NT-DSFA-14 (mục 4.3).
- **Gói mã:** viết lại toàn bộ `materials/lec-03/code/` theo NT-DSFA-16 e (hàm trùng tên hàm con, bộ đếm phép toán và byte, kiểm bằng phân số đúng); `pagerank.py` cũ bỏ (mục 10).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

- Tiêu đề cấp một: `# Bài 03 — PageRank: mô hình và tính toán` (giữ tên trong `source.md` và trên `index.html`; "PageRank" là tên riêng, giữ theo bảng thuật ngữ mục 5; phần còn lại tiếng Việt, VP-DSFA-10). Tên tệp deck, ghi chú, bài tập giữ (NT-DSFA-16 g).
- Câu hỏi trung tâm (một câu, một ý, chỉ dùng từ sinh viên có trước bài, VP25; `no-ai-slop` Edit khi đưa vào ghi chú):

  > Làm thế nào tính cho mỗi trang web một điểm quan trọng chỉ từ các liên kết giữa các trang, khi đồ thị có một tỷ trang?

  "Nút cụt", "dịch chuyển", "ma trận liên kết" là từ mới của bài nên không vào câu hỏi. Số liệu ($8\cdot10^{18}$ byte, $10^{10}$ liên kết) đi vào đoạn mở Mục 1.
- Danh sách đối tượng của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu):
  - quy tắc chia điểm: mỗi trang chia đều điểm của nó cho các trang nó trỏ tới;
  - phép lặp lũy thừa: lặp quy tắc chia điểm từ điểm đều tới khi điểm thôi đổi;
  - hai sửa đổi để phép lặp hội tụ trên mọi đồ thị: bù điểm của trang không có liên kết ra, và bước dịch chuyển tới một trang ngẫu nhiên;
  - cách tính một vòng trên cụm máy: danh sách liên kết ra, MapReduce, chia khối và gộp theo hàng khối.
- Luận điểm bìa đề xuất (NT11, 17 âm tiết, storyboard chốt): "Mỗi trang chia điểm cho các trang nó trỏ tới, lặp lại tới khi điểm không đổi." Điều kiện ($\beta<1$, bù nút cụt) vào ghi chú diễn giả.

## 2. Hai bài toán (bước 1–4)

### 2.1 Bài toán 1: xếp hạng trang theo liên kết

- **Đầu vào:** đồ thị có hướng hữu hạn $G=(V,E)$, $n=\lvert V\rvert$ trang, $m=\lvert E\rvert$ liên kết; bậc ra $d_j$ (MMDS §5.1.2, tr.177–178).
- **Đầu ra:** véc-tơ $r\ge0$, $\sum_ir_i=1$, thỏa $r_i=\sum_{j\to i}r_j/d_j$ (PageRank theo MMDS tr.179; khi đồ thị có nút cụt hay bẫy, đầu ra được định nghĩa lại bằng ánh xạ $F$ ở mạch 3); thứ tự trang theo điểm giảm dần.
- **Giới hạn tài nguyên:** đồ thị và hai véc-tơ vừa bộ nhớ một máy ($16n$ byte cho hai véc-tơ, $4(n+m)$ byte cho danh sách kề); đại lượng cần nhỏ là số vòng và số phép toán mỗi vòng. Giải hệ bằng khử Gauss tốn thời gian bậc ba theo $n$ (MMDS hộp "Solving Linear Equations", tr.180), $10^{27}$ phép toán khi $n=10^9$ [tính lại ✓], nên chỉ dùng cho đồ thị bốn trang.
- **Ví dụ (bước 2), có số:**
  - Đồ thị bốn trang: $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm A$; $\mathrm D\to\mathrm B,\mathrm C$; $d=(3,2,1,2)$, $m=8$ (MMDS Hình 5.1, tr.178).
  - Cách thô 1, đếm liên kết vào: mỗi trang 2 liên kết vào, bốn trang đồng hạng $1/4$; cụm thao túng một triệu trang trỏ vào một trang nâng được số đếm (MMDS hộp "Simplified PageRank Doesn't Work", tr.177).
  - Quy tắc chia điểm một vòng từ $u$: $(3/8,5/24,5/24,5/24)$, A đứng đầu [tính lại ✓]; phi ví dụ của tính đồng bộ: tính lần lượt và dùng ngay điểm mới cho B, C, D mỗi trang $1/4$ và tổng $9/8$ [tính lại ✓].
- **Ứng dụng thực tế (bước 3):** bảng U1 ở mục 2.3.
- **Tính chất (bước 4; đặt ở Mục 1.2 của ghi chú, kèm chứng minh):**
  - (T1) vòng chia điểm là phép nhân với ma trận liên kết $M_0$ (Mệnh đề 03.4, chứng minh đầy đủ); PageRank là véc-tơ riêng ứng với trị riêng 1, chuẩn hóa tổng 1 (MMDS tr.179);
  - (T2) cột của trang có liên kết ra có tổng 1, cột của nút cụt toàn 0: $M_0$ dưới ngẫu nhiên, ngẫu nhiên theo cột khi và chỉ khi không có nút cụt (suy từ Định nghĩa 03.3; một dòng chứng minh);
  - (T3) nhân với ma trận ngẫu nhiên theo cột biến phân phối thành phân phối (Mệnh đề 03.4(b));
  - (T4) web thật có nút cụt và bẫy liên kết (MMDS §5.1.3 tr.181–182; chi tiết cấu trúc nơ thắt chuyển sang Tình huống 03.2).

### 2.2 Bài toán 2: tính một vòng trên đồ thị lớn

- **Đầu vào:** danh sách liên kết ra của $G$ trên hệ thống tệp phân tán; véc-tơ điểm $r$ trên đĩa; $n=10^9$, $m\approx10^{10}$ (trung bình 10 liên kết ra mỗi trang, MMDS §5.2.1 tr.190); $P$ máy; mỗi tác vụ được tối đa $B_{\max}$ byte bộ nhớ.
- **Đầu ra:** véc-tơ $z=M_0r$, tức $z_i=\sum_{j\to i}r_j/d_j$ cho mọi $i$, rồi điểm mới $\beta z_i+((1-\beta)+\beta\delta)/n$ (phần sau chỉ là hàm hoàn tất áp lên từng $z_i$; ở Mục 1 bài toán phát biểu cho $z$, phần chung thêm vào khi $F$ đã có ở Mục 3).
- **Giới hạn tài nguyên:** bộ nhớ một tác vụ $B_{\max}<16n$; dữ liệu đầu vào Map $I$, đầu vào Reduce $H$ và byte qua mạng $Q$ (Định nghĩa 02.33 [B02 cũ]); thời gian pha Map (Định nghĩa 02.30 [B02 cũ]).
- **Ví dụ (bước 2):** ma trận đặc của một tỷ trang $8\cdot10^{18}$ byte (cách thô); hai véc-tơ $r$ và kết quả $1{,}6\cdot10^{10}$ byte; danh sách liên kết ra $4(n+m)=4{,}4\cdot10^{10}$ byte, gấp $5{,}5$ lần một véc-tơ $8\cdot10^9$ byte [tính lại ✓]. MMDS (§5.2.2, tr.191) cho rằng véc-tơ "nhiều khả năng không vừa bộ nhớ chính" (trích có dẫn, GC25).
- **Ứng dụng thực tế (bước 3):** bảng U2 ở mục 2.3.
- **Tính chất (bước 4; Mục 4.1 của ghi chú):**
  - (S1) $M_0$ rất thưa: $10^{10}/10^{18}=10^{-8}$ số ô khác 0 [tính lại ✓];
  - (S2) mọi phần tử khác 0 của cột $j$ bằng $1/d_j$, nên cột viết được bằng $d_j$ và danh sách đích: $S_{\text{adj}}=4(n+m)$ byte (MMDS §5.2.1; Mệnh đề 03.19, chứng minh đếm);
  - (S3) một vòng là bài toán nhân ma trận–véc-tơ của Định nghĩa 02.17 [B02 cũ] với khóa là trang đích, cộng một hàm hoàn tất; Reduce có dạng $\phi(\bigoplus L_i)$ với $\oplus=+$, nên Combine giữ kết quả (Mệnh đề 02.15 [B02 cũ]);
  - (S4) nút cụt không có cạnh nào nên không xuất hiện trong phép nhân, nhưng điểm của nó cần cho $\delta$; trang không có liên kết vào không nhận cặp nào nên cần cặp khởi tạo (Nhận xét 02.20 [B02 cũ]).

### 2.3 Ứng dụng thực tế (bước 3; mỗi nhận định có nguồn; không số liệu hiệu năng)

Nguồn web đã kiểm bằng WebFetch ngày 2026-12-23 (đánh dấu "đã kiểm"); "cần kiểm" là nguồn người soạn phải đối chiếu trước khi dùng. Trong ghi chú, U1, U2 nằm ở đoạn ứng dụng của Mục 1.1 và 1.3; U3–U5 rải theo mục, mỗi mục tối đa một khối "Trong thực hành" (GC-DSFA-13). Trích dẫn tại chỗ theo GC25; trên deck nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo" (NT-DSFA-8, NT-DSFA-14 bước 3).

**U1. Bài toán 1: xếp hạng trang theo liên kết**

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| Google Search | PageRank là một hệ thống xếp hạng lõi của Google từ khi ra đời; "cách PageRank hoạt động đã thay đổi nhiều" và vẫn là một phần của các hệ thống xếp hạng lõi | `https://developers.google.com/search/docs/appearance/ranking-systems-guide`, mục "Link analysis systems and PageRank" (đã kiểm) |
| Máy tìm kiếm (mô tả chung) | chỉ xét trang chứa các từ của truy vấn; PageRank là một thành phần quan trọng của điểm, cạnh vị trí xuất hiện của từ | MMDS §5.1.6, tr.187 |
| Máy tìm kiếm Google nguyên mẫu | PageRank dùng để sắp kết quả tìm kiếm | Brin, Page (1998), "The anatomy of a large-scale hypertextual Web search engine", *Computer Networks and ISDN Systems* 30, §2.1 (cần kiểm trang) |
| NetworkX (thư viện Python) | hàm `pagerank` tính bằng phép lặp lũy thừa trong bộ nhớ, `alpha=0.85`, dừng khi sai số dưới `len(G) * tol`, `max_iter=100` | `https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.link_analysis.pagerank_alg.pagerank.html` (đã kiểm) |
| Neo4j Graph Data Science | thủ tục PageRank trên đồ thị trong CSDL đồ thị; `dampingFactor` 0,85, `maxIterations` 20, `tolerance` $10^{-7}$; tài liệu nêu nút cụt và bẫy liên kết | `https://neo4j.com/docs/graph-data-science/current/algorithms/page-rank/` (đã kiểm) |

**U2. Bài toán 2: tính trên đồ thị lớn**

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| MapReduce (mô hình của Bài 02) | mỗi vòng PageRank là một phép nhân ma trận–véc-tơ, khoảng 50 lần cho một lần tính | MMDS §5.2, tr.189 |
| Apache Spark GraphX | PageRank phân tán có hai bản: "tĩnh" chạy số vòng cố định, "động" chạy tới khi điểm đổi ít hơn một dung sai; `pageRank(tol, resetProb = 0.15)` | `https://spark.apache.org/docs/latest/graphx-programming-guide.html#pagerank` (đã kiểm) |
| Pregel (hệ thống xử lý đồ thị của Google) | PageRank là ví dụ mở đầu của mô hình tính theo đỉnh, mỗi siêu bước một vòng | Malewicz và cộng sự (2010), "Pregel: A System for Large-Scale Graph Processing", SIGMOD, §5.1 (cần kiểm: trang ACM trả 403) |

**U3. Phép lặp lũy thừa và bù nút cụt** (Nhận xét 03.9, Mục 2)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| NetworkX | trị riêng tính bằng phép lặp lũy thừa, "không bảo đảm hội tụ"; vượt `max_iter` thì báo lỗi `PowerIterationFailedConvergence` | trang NetworkX ở U1 (đã kiểm) |
| NetworkX | mặc định nút không có cạnh ra được gán cạnh ra theo véc-tơ cá nhân hóa, đều nếu không chỉ định: đúng phép bù nút cụt | trang NetworkX ở U1 (đã kiểm) |

**U4. Bước dịch chuyển và ngưỡng dừng** (Nhận xét 03.17, Mục 3)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| NetworkX, Neo4j GDS | hệ số đi theo liên kết mặc định 0,85 (`alpha`, `dampingFactor`) | U1 (đã kiểm) |
| Spark GraphX | xác suất dịch chuyển `resetProb = 0.15`; bản động dừng theo dung sai, bản tĩnh theo số vòng | U2 (đã kiểm) |
| (nguồn mô hình) | $\beta$ thường chọn 0,8–0,9 | MMDS §5.1.5, tr.186 |

**U5. Chia khối và gộp theo hàng khối** (Mục 5)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| MapReduce | $k^2$ tác vụ Map, mỗi tác vụ một khối và một dải véc-tơ, Combine tại Map | MMDS §5.2.3, tr.191–192 |
| một máy với đĩa | đọc ma trận một lần và véc-tơ $k$ lần; giữ $1/k$ của hai véc-tơ trong bộ nhớ | MMDS §5.2.5, tr.194; SL-MMDS tr.57–59 (chi phí mỗi vòng $\lvert M\rvert(1+\varepsilon)+(k+1)\lvert r\rvert$) |

Không có nhận định nào về tốc độ hay quy mô cụ thể của Google, Spark, Neo4j ngoài các tham số mặc định đã kiểm.

## 3. Thuật toán (bước 5–9)

Quy ước chung: tên hàm con trong mã giả viết HOA-NỐI-GẠCH; hàm Python cùng tên không dấu, chữ thường, gạch dưới (GC29, NT-DSFA-16 e). Mỗi listing ≤ 20 dòng (NT-DSFA-14 "Mật độ trang listing"). Ký hiệu: $u=\mathbf 1/n$; $\mathcal D$ tập nút cụt; $\delta(r)=\sum_{j\in\mathcal D}r_j$; $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$; $\tau$ ngưỡng dừng; $K$ số vòng tối đa. Chi phí trên một máy đếm bằng số phép cộng–chia–so sánh trên số thực (mô hình Định nghĩa 01.13 [B01]); chi phí trên cụm đếm bằng byte $I$, $H$ và thời gian pha Map (Định nghĩa 02.30, 02.33 [B02 cũ]).

### 3.1 Thuật toán chính bài toán 1: phép lặp lũy thừa (vòng đầy đủ, mạch 2, Mục 2)

- **Vai:** chính. **Nguồn:** MMDS §5.1.2, tr.179–180, Ví dụ 5.2; SL-MMDS tr.25–33 (power iteration, random walk, stationary distribution). CS246 tr.28–36 tương đương; chọn MMDS.
- **Ý tưởng (bước 5):** điểm PageRank là điểm không đổi qua một vòng chia điểm; bắt đầu từ điểm đều $u$ và lặp vòng chia điểm tới khi độ thay đổi dưới $\tau$. Diễn giải người lướt ngẫu nhiên: $r^t_i$ là xác suất người lướt ở trang $i$ sau $t$ bước nếu bắt đầu ở một trang chọn đều (MMDS tr.179). So với cách giải hệ: không lập ma trận, mỗi vòng duyệt các cạnh một lần.
- **Mã giả (bước 6; ~14 dòng):**
  - `LẶP-LŨY-THỪA(G, τ, K)`: $r\leftarrow u$; lặp $t=0,\dots,K-1$: $r'\leftarrow$ `MỘT-VÒNG(G, r)`; $\Delta\leftarrow$ `ĐỘ-THAY-ĐỔI(r, r')`; $r\leftarrow r'$; nếu $\Delta\le\tau$ trả $(r,t+1)$; hết vòng trả $(r,K)$.
  - `MỘT-VÒNG(G, r)`: $r'\leftarrow0$; với mỗi trang $j$ có $d_j>0$, với mỗi đích $i$: $r'_i\leftarrow r'_i+r_j/d_j$; trả $r'$.
  - `ĐỘ-THAY-ĐỔI(r, r')`: trả $\sum_i\lvert r'_i-r_i\rvert$.
  - Nhãn bước dùng chung (GC29): **[khởi tạo] [chia điểm] [đo thay đổi] [dừng]**; các nhãn này lặp lại trong chạy tay, bất biến và hàm Python.
- **Chạy tay (ngay sau mã giả; đồ thị bốn trang; bảng một hàng mỗi vòng):**

  | $t$ | $r^t_{\mathrm A}$ | $r^t_{\mathrm B}=r^t_{\mathrm C}=r^t_{\mathrm D}$ | $\Delta_{t-1}$ |
  |---|---|---|---|
  | 0 | $1/4$ | $1/4$ | — |
  | 1 | $3/8$ | $5/24$ | $1/4$ |
  | 2 | $5/16$ | $11/48$ | $1/8$ |
  | 3 | $11/32$ | $7/32$ | $1/16$ |

  $\Delta_t=2^{-(t+2)}$; với $\tau=10^{-3}$ dừng sau 9 vòng, $r^9=(683,455,455,455)/2048$, sai số $\lVert r^9-r^*\rVert_1=1/3072$, $r^*=(1/3,2/9,2/9,2/9)$ [tính lại ✓]. Dạng phân số của bảng là số của Ví dụ 03.6 cũ.
- **Cài đặt (bước 7):** ghi chú: ba hàm `lap_luy_thua`, `mot_vong`, `do_thay_doi` trong một khối ```python gập (≈ 30 dòng, mục 10); deck: chỉ các điểm cần chú ý (đọc $r$ cũ, ghi $r'$ mới: cập nhật đồng bộ; nút cụt bị bỏ qua trong vòng lặp cạnh; dùng `Fraction` để kiểm số tay). Một khối "Trong thực hành" (Nhận xét 03.9): NetworkX dùng phép lặp lũy thừa và báo lỗi khi vượt `max_iter` (U3).
- **Đánh giá (bước 8):**
  - Bất biến (nhãn [chia điểm]): sau $t$ vòng $r=M_0^tu$; trong một vòng, sau khi đã xử lý tập cạnh $E'$, $r'_i=\sum_{(j,i)\in E'}r_j/d_j$ (giữ bất biến cạnh của Mệnh đề 03.11 cũ). Chứng minh quy nạp, đầy đủ.
  - Tính đúng có điều kiện: nếu $\Delta=0$ thì $r$ là điểm cố định; nếu không có nút cụt thì mỗi $r^t$ là phân phối (Mệnh đề 03.4(b)).
  - Hội tụ: MMDS tr.179 phát biểu không chứng minh rằng phân phối của người lướt tiến tới giới hạn khi đồ thị liên thông mạnh và không có nút cụt (dẫn tại chỗ, GC25). **Lỗi nguồn cần ghi:** phát biểu thiếu điều kiện không tuần hoàn; đồ thị đường ba trang là phản ví dụ (mục 8.2). Ghi chú phát biểu đúng: "dãy hội tụ trên đồ thị bốn trang; trên đồ thị đường ba trang thì không", không phát biểu định lý Markov tổng quát.
  - Chi phí mỗi vòng: [chia điểm] $n$ phép gán và $m$ phép chia–cộng; [đo thay đổi] $n$ phép trừ–cộng; tổng $2n+m$; bộ nhớ hai véc-tơ $16n$ byte cộng danh sách kề $4(n+m)$ [tính lại ✓]. (Mục 3: $4n+m$.)
  - **Giới hạn có số mở mạch 3 (ba phản ví dụ, mỗi phản ví dụ một dòng số):**
    - biến thể C cụt: tổng điểm $1\to3/4\to13/24\to19/48$, tiến về 0 [tính lại ✓];
    - biến thể bẫy C: $r^3=(7/96,31/288,205/288,31/288)$, tiến tới $(0,0,1,0)$ [tính lại ✓];
    - đồ thị đường ba trang ($\mathrm A\to\mathrm B$; $\mathrm B\to\mathrm A,\mathrm C$; $\mathrm C\to\mathrm B$; liên thông mạnh, không nút cụt): $u\to(1/6,2/3,1/6)\to(1/3,1/3,1/3)\to\cdots$, $\Delta_t=2/3$ với mọi $t$, không bao giờ dừng [tính lại ✓]; điểm cố định $(1/4,1/2,1/4)$ tồn tại nhưng phép lặp không tới.

### 3.2 Cải tiến 1 bài toán 1: bù nút cụt (vòng ngắn, mạch 3, Mục 3.1)

- **Giới hạn mở:** tổng điểm $19/48$ sau ba vòng trên biến thể C cụt.
- **Ý tưởng:** người lướt ở nút cụt chọn đều một trang bất kỳ (SL-MMDS tr.43: "always teleporting when there is nowhere else to go"); ma trận $\bar M=M_0+u\mathbf 1_{\mathcal D}^{\mathsf T}$ ngẫu nhiên theo cột. So với cách loại nút cụt của MMDS §5.1.4 (đọc thêm): không đổi đồ thị, không cần bước khôi phục.
- **Mã giả:** chỉ thay hàm con: `MỘT-VÒNG-BÙ(G, r)`: $\delta\leftarrow$ `TỔNG-NÚT-CỤT(G, r)`; $r'\leftarrow$ `MỘT-VÒNG(G, r)`; với mỗi $i$: $r'_i\leftarrow r'_i+\delta/n$. `TỔNG-NÚT-CỤT` cộng $r_j$ trên $j\in\mathcal D$. `LẶP-LŨY-THỪA` gọi lại nguyên văn với hàm con mới (NT-DSFA-14 bước 6, "gọi lại hàm con").
- **Chạy tay (biến thể C cụt):** $\delta^0=1/4$; $r^1=(3/16,13/48,13/48,13/48)$, $r^2=(13/64,17/64,17/64,17/64)$, $r^3=(51/256,205/768,\dots)$; tổng luôn bằng 1; $\Delta_t=1/8,1/32,1/128,\dots$; điểm cố định $(1/5,4/15,4/15,4/15)$ [tính lại ✓].
- **Đánh giá:** $\bar M$ ngẫu nhiên theo cột nên mỗi vòng giữ tổng 1 (một dòng chứng minh từ Mệnh đề 03.4(b)); chi phí $4n+m$ mỗi vòng: tổng nút cụt $n$, `MỘT-VÒNG` $n+m$, cộng phần bù $n$, đo thay đổi $n$ [đếm theo mã giả; bản cũ ghi $3n+m$ vì khởi tạo $r'$ bằng phần chung, bỏ bước cộng riêng; cả hai là $O(n+m)$; chọn $4n+m$ để khớp mã giả gọi lại hàm con].
- **Giới hạn có số mở cải tiến 2:** biến thể bẫy C không có nút cụt nên phép bù không đổi gì: vẫn $205/288\to1$ ở C; đồ thị đường ba trang vẫn dao động với $\Delta_t=2/3$ [tính lại ✓].

### 3.3 Cải tiến 2 bài toán 1: bước dịch chuyển (vòng ngắn có chứng minh đầy đủ, mạch 3, Mục 3.2–3.3)

- **Giới hạn mở:** hai phản ví dụ ở trên.
- **Ý tưởng:** ở mỗi bước, với xác suất $\beta$ người lướt đi theo phép bù nút cụt, với xác suất $1-\beta$ dịch chuyển tới một trang chọn đều (MMDS §5.1.5 "taxation", tr.185–186; SL-MMDS tr.42–47 "teleport", "Google matrix"). Ánh xạ $F(r)=\beta\bar Mr+(1-\beta)u=\beta M_0r+\dfrac{(1-\beta)+\beta\delta(r)}n\mathbf 1$ (Mệnh đề ba dạng của bản cũ, rút còn hai dạng: dạng ma trận và dạng "phần chung").
- **Mã giả:** `MỘT-VÒNG-DỊCH-CHUYỂN(G, r, β)`: $\delta\leftarrow$ `TỔNG-NÚT-CỤT(G, r)`; $z\leftarrow$ `MỘT-VÒNG(G, r)`; $c\leftarrow((1-\beta)+\beta\delta)/n$; với mỗi $i$: $r'_i\leftarrow\beta z_i+c$. Thuật toán đầy đủ `PAGERANK(G, β, τ, K)` = `LẶP-LŨY-THỪA` với hàm con này (Thuật toán 03.13; bảng chi phí $4n+m$ như phép bù, thay $3n+m$ của Thuật toán 03.10 cũ).
- **Chạy tay ($\beta=4/5$):**
  - đồ thị bốn trang: $r^1=(7/20,13/60,13/60,13/60)$, $r^2=(31,23,23,23)/100$; $\Delta_0=1/5$, $\Delta_1=2/25$ [tính lại ✓];
  - biến thể bẫy C: $r^1=(3/20,13/60,5/12,13/60)$, $r^2=(41/300,53/300,51/100,53/300)$; điểm cố định $(15,19,95,19)/148$, mọi trang dương [tính lại ✓];
  - đồ thị đường ba trang: điểm cố định $(7/27,13/27,7/27)$; bản số thực dừng sau 81 vòng với $\tau=10^{-8}$ [tính lại ✓].
  - biến thể C cụt (ví dụ tự kiểm hoặc ghi chú diễn giả): $r^1=(1/5,4/15,4/15,4/15)$, điểm cố định $(5/24,19/72,19/72,19/72)$ [tính lại ✓].
- **Đánh giá (Mục 3.3; chứng minh đầy đủ, giữ của bản cũ):**
  - Mệnh đề giữ tổng (03.13 cũ); Bổ đề không giãn $\ell_1$ (03.14 cũ); Định lý co: $\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1$, điểm cố định duy nhất là phân phối, $\lVert r^t-r^*\rVert_1\le2\beta^t$ (03.15 cũ); Hệ quả $\lVert r^{t+1}-r^*\rVert_1\le\beta\Delta_t/(1-\beta)$ (03.16 cũ).
  - Ví dụ số: bốn trang, $r^*=(9/28,19/84,19/84,19/84)$; sai số của $r^2$ là $4/175\le4\Delta_1=8/25$; cận $2\beta^t\le10^{-8}$ cần $t\ge\ln(2\cdot10^8)/\ln(5/4)=85{,}66$, tức 86 vòng; với $\beta=0{,}85$ là 118 vòng [tính lại ✓]. Lưu ý (bài học Bài 12–13): 86 là số vòng **đủ** theo cận trên, không phải số vòng thật; bản số thực dừng sau 20 vòng theo $\Delta_t\le10^{-8}$ — không viết "nhanh hơn" từ so sánh cận.
  - Chi phí $4n+m$ mỗi vòng, bộ nhớ $16n$ byte cộng danh sách kề.
  - Nhận xét "Trong thực hành" (Nhận xét 03.17): $\beta=0{,}85$ là mặc định của NetworkX, Neo4j, Spark (U4).
- **Giới hạn có số mở bài toán 2 (câu nối sang mạch 4, ở cuối Mục 3):** với $n=10^9$, bộ nhớ $16n=1{,}6\cdot10^{10}$ byte cho hai véc-tơ và $4{,}4\cdot10^{10}$ byte danh sách kề cho mỗi vòng trong 86 vòng; một máy không giữ được.

### 3.4 Thuật toán chính bài toán 2: một vòng MapReduce trên danh sách liên kết ra (vòng đầy đủ, mạch 4, Mục 4)

- **Vai:** chính. **Nguồn:** MMDS §5.2.1–5.2.2, tr.190–191, Ví dụ 5.7, Hình 5.11; dùng lại Thuật toán 02.18 và Mệnh đề 02.19 [B02 cũ] (nhân ma trận–véc-tơ khi véc-tơ vừa bộ nhớ). SL-MMDS tr.53 (mã hóa thưa, 40 GB) cho số liệu quy mô.
- **Ý tưởng (bước 5):** cột $j$ của $M_0$ viết bằng $(d_j;\ \text{danh sách đích})$; mỗi trang nguồn gửi $r_j/d_j$ cho từng đích, khóa là trang đích; Reduce cộng rồi áp hàm hoàn tất $\phi(z)=\beta z+c$. Tương tự Thuật toán 02.18, khác ở: phần tử ma trận suy ra từ bậc ra; có cặp khởi tạo $(i,0)$ cho trang không có liên kết vào; $\delta$ tính trước công việc.
- **Mã giả (bước 6; ~18 dòng, tách hai trang listing trên deck nếu vượt 14 dòng/cột):**
  - `MỘT-VÒNG-MAPREDUCE(L, r, β)`: $\delta\leftarrow$ `TỔNG-NÚT-CỤT(L, r)`; $c\leftarrow((1-\beta)+\beta\delta)/n$; chạy một công việc với `MAP-LIÊN-KẾT`, Combine cộng, `REDUCE-HOÀN-TẤT`.
  - `MAP-LIÊN-KẾT(j, d_j, đích)`: phát $(j,0)$; với mỗi đích $i$: phát $(i,r_j/d_j)$.
  - `REDUCE-HOÀN-TẤT(i, L_i)`: $z\leftarrow\sum L_i$; trả $(i,\beta z+c)$.
  - Nhãn dùng chung: **[tổng nút cụt] [phát cặp] [gộp] [hoàn tất]**.
- **Chạy tay (đồ thị bốn trang, hai tác vụ Map: A, B | C, D; $\beta=4/5$, $r=u$, $\delta=0$, $c=1/20$):** cặp của tác vụ 1: $(\mathrm A,0),(\mathrm B,1/12),(\mathrm C,1/12),(\mathrm D,1/12),(\mathrm B,0),(\mathrm A,1/8),(\mathrm D,1/8)$; tác vụ 2: $(\mathrm C,0),(\mathrm A,1/4),(\mathrm D,0),(\mathrm B,1/8),(\mathrm C,1/8)$. Reduce A: $[0,1/8,1/4]\to3/8\to7/20$; B: $[0,1/12,1/8]\to5/24\to13/60$; C, D cùng $13/60$ [tính lại ✓]. Trùng $r^1$ của Mục 3.
- **Cài đặt (bước 7):** ghi chú: mô phỏng một máy `map_lien_ket`, `combine_cong`, `reduce_hoan_tat`, `mot_vong_mapreduce` (≈ 25 dòng, gập); deck: điểm cần chú ý (bậc ra là bậc toàn cục; cặp khởi tạo; $\delta$ tính trước; Combine chỉ cộng, không áp $\phi$). "Trong thực hành" (Nhận xét 03.22): Spark GraphX có bản tĩnh và bản động (U2).
- **Đánh giá (bước 8):**
  - Tính đúng (Mệnh đề 03.23; chứng minh đầy đủ từ Mệnh đề 02.11, 02.15 [B02 cũ]): với mọi $i$, Reduce nhận đúng các giá trị $r_j/d_j$ của các cạnh $(j,i)$ cùng một số 0, nên trả $F(r)_i$; Combine giữ kết quả vì phép cộng kết hợp, giao hoán và $\phi$ chỉ áp ở Reduce.
  - Chi phí (Mệnh đề 03.24, chứng minh bằng đếm; mô hình byte: điểm 8 byte, mã trang và bậc ra 4 byte, cặp trung gian 12 byte):
    - bộ nhớ một tác vụ: $8n$ cho $r$ (không Combine, cộng bộ đệm $B_{\text{buf}}$), $16n$ khi Combine giữ một tổng cho mỗi trang đích;
    - $I=S_{\text{adj}}+8nP_{\text{Map}}$ ($P_{\text{Map}}$ số tác vụ Map, mỗi tác vụ đọc cả $r$): bốn trang, hai tác vụ: $48+64=112$ byte;
    - $H=12(m+n)$ không Combine (m cặp cạnh, n cặp khởi tạo): $144$ byte; có Combine $H=12q$, $q$ số cặp (tác vụ, khóa) phân biệt, kể cả cặp khởi tạo được gộp cùng: $q=4+4=8$, $H=96$ byte [tính lại ✓, `bytes.py`]. Đổi quy ước so với bản cũ: bản cũ để cặp khởi tạo ngoài Combine, $H=12(q'+n)$ với $q'=7$, $H=132$; quy ước mới đơn giản hơn vì `MAP-LIÊN-KẾT` tự phát cặp khởi tạo. Người soạn ghi rõ quy ước trong Mệnh đề 03.24.
  - **Giới hạn có số mở mạch 5:** $n=10^9$: một tác vụ cần $8\cdot10^9$ byte chỉ để giữ $r$ và $1{,}6\cdot10^{10}$ byte khi có Combine; với giả định $B_{\max}=4\cdot10^9$ byte mỗi tác vụ (giả định của bài, ghi rõ trên trang) thì không vừa; $H=12(m+n)=1{,}32\cdot10^{11}$ byte [tính lại ✓]. Chia $M_0$ thành dải dọc để mỗi tác vụ chỉ cần một đoạn $r$ thì mỗi tác vụ vẫn cần cả véc-tơ kết quả cho Combine, gây đọc ghi lặp (MMDS §5.2.3, tr.191–192).

### 3.5 Cải tiến 1 bài toán 2: chia khối $k^2$ có Combine (vòng ngắn, mạch 5, Mục 5.1)

- **Giới hạn mở:** mỗi tác vụ cần $16n=1{,}6\cdot10^{10}$ byte $>B_{\max}$.
- **Ý tưởng:** chia trang thành $k$ đoạn; khối $M_{IJ}$ gồm các cạnh từ đoạn nguồn $J$ tới đoạn đích $I$; tác vụ của khối $(I,J)$ chỉ đọc đoạn $r_J$ và chỉ gộp cho đoạn đích $I$, nên giữ $2\cdot8n/k$ byte (MMDS §5.2.3–5.2.4, tr.191–194, Hình 5.12–5.14, Ví dụ 5.8). Mỗi khối lưu bậc ra **toàn cục** của nguồn, số đích trong khối và danh sách đích (MMDS tr.193).
- **Mã giả:** `MỘT-VÒNG-THEO-KHỐI(khối, r, β)`: như `MỘT-VÒNG-MAPREDUCE`, thay `MAP-LIÊN-KẾT` bằng `MAP-KHỐI(I, J, M_{IJ}, r_J)` phát cặp cho đích trong đoạn $I$ (và cặp khởi tạo khi $I=J$); Combine và `REDUCE-HOÀN-TẤT` gọi lại.
- **Chạy tay ($k=2$, đoạn {A, B} và {C, D}):** $R=7$ bản ghi (khối, nguồn), $S_{\text{blocks}}=8R+4m=88$ byte; sau Combine bốn khối phát: $M_{11}$: $(\mathrm A,1/8)$, $(\mathrm B,1/12)$ (gộp cặp khởi tạo A, B); $M_{21}$: $(\mathrm C,1/12)$, $(\mathrm D,1/12+1/8=5/24)$; $M_{12}$: $(\mathrm A,1/4)$, $(\mathrm B,1/8)$; $M_{22}$: $(\mathrm C,1/8)$, $(\mathrm D,0)$; Reduce B: $1/12+1/8=5/24\to13/60$; $q=8$ [tính lại ✓]. Số cạnh mỗi khối $M_{11},M_{21},M_{12},M_{22}$: $2,3,2,1$.
- **Đánh giá:** tính đúng (Mệnh đề 03.27: mọi cạnh nằm trong đúng một khối, bậc ra toàn cục, nên tập giá trị đến mỗi khóa không đổi so với Mục 4); chi phí (cùng Mệnh đề 03.27): $B_{\text{task}}=16n/k+B_{\text{buf}}$; $I=S_{\text{blocks}}+8kn$ ($k^2$ tác vụ, mỗi tác vụ đọc $8n/k$): bốn trang $88+64=152$; $H=12q$, bốn trang $q=8$, $H=96$ (không đổi so với Mục 4 ở ví dụ nhỏ); thời gian pha Map $T_{\text{map}}\ge\max(W/P,w_{\max})$ (chứng minh trong Mệnh đề 03.27, dùng Định nghĩa 02.30 và mức tăng tốc Định nghĩa 02.39 [B02 cũ]): bốn máy, $w_{\max}=3c_e$, $W=8c_e$, mức tăng tốc tối đa $8/3$ [tính lại ✓]. Quy mô: $k\ge16n/(B_{\max}-B_{\text{buf}})=4{,}10$ nên $k=5$ với $B_{\text{buf}}=10^8$ (giả định); $S_{\text{blocks}}\le8\min(kn,m)+4m=8\cdot10^{10}$; $I\le1{,}2\cdot10^{11}$; $H\le12kn=6\cdot10^{10}$ byte [tính lại ✓].
- **Giới hạn có số mở cải tiến 2:** $k^2=25$ tác vụ; mỗi trang đích nhận tới $k$ tổng bộ phận từ $k$ khối của hàng khối, gặp nhau chỉ ở Reduce: $H$ tới $12kn$, gấp $k$ lần $12n$.

### 3.6 Cải tiến 2 bài toán 2: một tác vụ cho mỗi hàng khối (vòng ngắn, mạch 5, Mục 5.2)

- **Giới hạn mở:** $H$ tới $12kn$ và $k^2$ tác vụ.
- **Ý tưởng:** giao cả hàng khối $I$ (các khối $M_{I1},\dots,M_{Ik}$) cho một tác vụ Map; tác vụ giữ đoạn kết quả $z_I$ ($8n/k$ byte), đọc lần lượt các đoạn $r_J$ ($8n/k$ byte mỗi lúc), gộp xong toàn bộ trong tác vụ, áp hàm hoàn tất; Reduce chỉ ghép các đoạn (MMDS §5.2.5, tr.193–194). Tương tự kết nối vòng lặp lồng theo khối của Bài 13: giữ một đoạn kết quả, quét đoạn véc-tơ (SL-MMDS tr.57 "similar to nested-loop join"; nối dọc giữa các bài theo NT-DSFA-14, chỉ là một dòng "Tương tự …, khác ở …").
- **Mã giả:** `MỘT-VÒNG-THEO-HÀNG-KHỐI(hàng, r, β)`: với mỗi $I$ (một tác vụ): $z_I\leftarrow0$; với $J=1..k$: đọc $r_J$; với mỗi bản ghi của $M_{IJ}$: cộng vào $z_I$; phát $(i,\beta z_i+c)$ cho mọi $i$ trong đoạn $I$. Gọi lại `TỔNG-NÚT-CỤT`.
- **Chạy tay ($k=2$):** tác vụ hàng 1 (đích A, B) đọc $r_{\{A,B\}}$ rồi $r_{\{C,D\}}$: $z_{\mathrm A}=1/8+1/4=3/8$, $z_{\mathrm B}=1/12+1/8=5/24$; phát $(\mathrm A,7/20)$, $(\mathrm B,13/60)$ [tính lại ✓]. Số cạnh hai hàng khối: $4$ và $4$.
- **Đánh giá:** tính đúng (gộp đầy đủ trong tác vụ tương đương Reduce của Mục 4); chi phí: $B_{\text{task}}=16n/k+B_{\text{buf}}$ (không đổi), $I=S_{\text{blocks}}+8kn$ (không đổi: 152), $H=12n=48$ byte trên bốn trang, $1{,}2\cdot10^{10}$ byte ở quy mô (so với $\le6\cdot10^{10}$), $k$ tác vụ thay cho $k^2$; $T_{\text{map}}=4c_e$ trên hai máy so với $3c_e$ trên bốn máy [tính lại ✓]. Đánh đổi nêu bằng số, không kết luận "tốt hơn" chung: ít song song hơn, $w_{\max}$ lớn hơn.
- **Nhận xét (một máy, có nguồn):** cùng cách chia dùng được trên một máy có đĩa: đọc ma trận một lần, véc-tơ $k$ lần (MMDS tr.194); SL-MMDS tr.59 cho chi phí mỗi vòng $\lvert M\rvert(1+\varepsilon)+(k+1)\lvert r\rvert$. Đưa vào ghi chú diễn giả và đọc thêm; xem Q3.

### 3.7 Thuật toán phụ (đọc thêm, GC-DSFA-15)

- **Loại nút cụt đệ quy và khôi phục điểm** (Thuật toán 03.31 cũ; MMDS §5.1.4, tr.183–185, Ví dụ 5.4, Hình 5.4–5.5): giữ nguyên nội dung đã rà soát, rút gọn; Ví dụ: C và E cùng $13/54$, tổng $40/27>1$ (người soạn tính lại). Bài tập kèm: MMDS 5.1.6 (Bài tập 03.5 cũ).
- **Công thức đánh thuế không bù rồi chuẩn hóa** (Mệnh đề 03.17 cũ; SL-MMDS tr.51): biến thể C cụt, $\sigma=18/37$, sau chuẩn hóa trùng $(5/24,19/72,19/72,19/72)$ (người soạn tính lại).
- **Cấu trúc nơ thắt** (MMDS §5.1.3, Hình 5.2): một đoạn và hình `note-no-that-web.svg`; số liệu dùng ở Tình huống 03.2.

## 4. Bố cục ghi chú và ánh xạ sang mạch trang chiếu

### 4.1 Đề mục `##`/`###` (GC-DSFA-2, GC-DSFA-16)

| `##`/`###` | Nội dung (bước NT-DSFA-14) | `note-topic-id` | Mạch |
|---|---|---|---|
| Mở đầu, Mục tiêu, Tiên quyết (kết thúc "Câu hỏi ôn nhanh."), Bảng ký hiệu | câu hỏi trung tâm, bốn đối tượng | — | 1 |
| **1. Xếp hạng trang web và tính trên đồ thị lớn** | đoạn mở có số ($10^9$ trang, $8\cdot10^{18}$ byte) | lec-03-topic-01 | 1 |
| 1.1 Bài toán xếp hạng trang theo liên kết | bước 1–3 bài toán 1: đồ thị web, đếm liên kết vào, quy tắc chia điểm một vòng, ứng dụng U1 | lec-03-topic-02 | 1 |
| 1.2 Vòng chia điểm là phép nhân với ma trận liên kết | bước 4 bài toán 1: $M_0$, Mệnh đề 03.4, nút cụt, bẫy liên kết (định nghĩa) | lec-03-topic-03 | 1 (định nghĩa), 2 (dùng) |
| 1.3 Bài toán tính một vòng trên đồ thị lớn | bước 1–3 bài toán 2: dữ liệu, giới hạn bộ nhớ, ứng dụng U2 | lec-03-topic-04 | 1 |
| **2. Xếp hạng trang: phép lặp lũy thừa** | bước 5–8 | lec-03-topic-05 | 2 |
| 2.1 Ý tưởng và mã giả | người lướt ngẫu nhiên; Thuật toán 03.6 + chạy tay | lec-03-topic-06 | 2 |
| 2.2 Cài đặt | hàm Python gập; Nhận xét trong thực hành | lec-03-topic-07 | 2 |
| 2.3 Tính đúng, hội tụ và chi phí | bất biến, Mệnh đề, chi phí $2n+m$, ba phản ví dụ có số | lec-03-topic-08 | 2 |
| **3. Bù nút cụt và bước dịch chuyển** | bước 9 bài toán 1 | lec-03-topic-09 | 3 |
| 3.1 Bù nút cụt | vòng ngắn | lec-03-topic-10 | 3 |
| 3.2 Bước dịch chuyển | ý tưởng, $F$, Thuật toán 03.13, chạy tay | lec-03-topic-11 | 3 |
| 3.3 Hội tụ và ngưỡng dừng | Mệnh đề giữ tổng, Bổ đề, Định lý co, Hệ quả, ví dụ 86 vòng, chi phí | lec-03-topic-12 | 3 |
| **4. Tính trên đồ thị lớn: một vòng MapReduce** | bước 4–8 bài toán 2 | lec-03-topic-13 | 4 |
| 4.1 Tính chất: ma trận thưa và danh sách liên kết ra | S1–S4 | lec-03-topic-14 | 4 |
| 4.2 Một vòng bằng một công việc MapReduce | ý tưởng, Thuật toán 03.21, chạy tay hai tác vụ | lec-03-topic-15 | 4 |
| 4.3 Cài đặt | hàm Python gập; Nhận xét Spark | lec-03-topic-16 | 4 |
| 4.4 Tính đúng và chi phí | Mệnh đề 03.23–03.24, giới hạn có số | lec-03-topic-17 | 4 |
| **5. Chia khối và gộp theo hàng khối** | bước 9 bài toán 2 | lec-03-topic-18 | 5 |
| 5.1 Chia ma trận thành $k^2$ khối | vòng ngắn | lec-03-topic-19 | 5 |
| 5.2 Một tác vụ cho mỗi hàng khối | vòng ngắn | lec-03-topic-20 | 5 |
| Đọc thêm (vùng gập): loại nút cụt đệ quy; đánh thuế không bù; cấu trúc nơ thắt | 3.7 | lec-03-topic-21 | — |
| Tình huống áp dụng (03.1 một tỷ trang; 03.2 phép lặp lũy thừa trên cấu trúc nơ thắt, giả thiết bị vi phạm) | GC-DSFA-12 | lec-03-topic-22 | 6 (nhắc số) |
| Tóm tắt chương (5–8 gạch đầu dòng + câu hỏi ôn cuối chương) | GC-DSFA-14 | lec-03-topic-23 | 6 |
| Bài tập củng cố (một dòng trỏ `exercises.md`), Hướng dẫn đọc thêm và tài liệu tham khảo | | — | 6 |

Mỗi `##` từ 1 tới 5 có một khối "**Câu hỏi tự kiểm tra.**" với lời giải gập (GC27); bài tập cuối mục (mục 11.1) đặt trước khối tự kiểm tra. Mục 2 và Mục 4 là hai vòng đầy đủ; Mục 3 và Mục 5 là chuỗi cải tiến, mỗi cải tiến "giới hạn có số → ý tưởng → mã giả (gọi lại hàm con) → chạy tay → đánh giá".

### 4.2 Đánh số kết quả dự kiến (GC19: một bộ đếm chung cho định nghĩa, mệnh đề, bổ đề, định lý, hệ quả, thuật toán, nhận xét; bộ đếm riêng cho Ví dụ, Bài tập, Tình huống, như ghi chú cũ)

- Mục 1: Ví dụ 03.1 (bốn trang), Định nghĩa 03.1 (đồ thị web, bài toán xếp hạng), Ví dụ 03.2 (đếm liên kết vào), Định nghĩa 03.2 (vòng chia điểm đồng bộ), Ví dụ 03.3 (một vòng), Định nghĩa 03.3 (ma trận liên kết), Ví dụ 03.4 ($M_0$ bốn trang), Mệnh đề 03.4 (vòng $=M_0r$; giữ phân phối khi không có nút cụt), Định nghĩa 03.5 (nút cụt, bẫy liên kết), Ví dụ 03.5 (ma trận đặc một tỷ trang).
- Mục 2: Thuật toán 03.6 (LẶP-LŨY-THỪA), Ví dụ 03.6 (chạy tay), Định nghĩa 03.7 (điểm cố định), Mệnh đề 03.8 (bất biến và tính đúng), Nhận xét 03.9 (trong thực hành), Ví dụ 03.7 (ba phản ví dụ), Bài tập 03.1.
- Mục 3: Định nghĩa 03.10 (ma trận bù $\bar M$), Ví dụ 03.8, Định nghĩa 03.11 (ánh xạ $F$), Ví dụ 03.9–03.10, Mệnh đề 03.12 (hai dạng của $F$, giữ tổng), Thuật toán 03.13 (PAGERANK), Bổ đề 03.14, Định lý 03.15, Hệ quả 03.16, Ví dụ 03.11 (86 vòng), Nhận xét 03.17, Bài tập 03.2.
- Mục 4: Định nghĩa 03.18 (danh sách liên kết ra), Ví dụ 03.12, Mệnh đề 03.19 ($S_{\text{dense}}$, $S_{\text{adj}}$), Định nghĩa 03.20 (cặp khởi tạo, hàm hoàn tất), Thuật toán 03.21, Ví dụ 03.13 (hai tác vụ), Nhận xét 03.22, Mệnh đề 03.23 (tính đúng), Mệnh đề 03.24 (chi phí), Ví dụ 03.14 (byte bốn trang).
- Mục 5: Định nghĩa 03.25 (khối), Thuật toán 03.26, Ví dụ 03.15, Mệnh đề 03.27 (tính đúng và chi phí khối), Thuật toán 03.28 (hàng khối), Ví dụ 03.16, Mệnh đề 03.29, Nhận xét 03.30, Bài tập 03.3, 03.4.
- Đọc thêm: Thuật toán 03.31, Ví dụ 03.17, Mệnh đề 03.32, Bài tập 03.5. Tình huống 03.1, 03.2 (bộ đếm riêng, GC-DSFA-11).
- Số hiệu ở mục 2–4 của tệp này khớp danh sách trên; người soạn có thể đổi nếu giữ đúng bộ đếm. Bảng đối chiếu số cũ → mới ở mục 7.2 để sửa tham chiếu của Bài 04.

### 4.3 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch", NT-DSFA-16 a–d)

Mạch 1 giới thiệu cả hai bài toán (bước 1–3); mỗi bài toán một mạch "tên bài toán + thuật toán chính" và một mạch cải tiến; mạch cuối "Tổng kết"; recitation sau Tổng kết. Sáu mạch, trong giới hạn 5–7 của `CLAUDE.md` và ≤ 8 của NT-DSFA-16 d. Số trang dự kiến; storyboard chốt.

| Mạch | Tiêu đề mạch (danh từ, khác trang nội dung đầu) | Mục ghi chú | Nội dung chính (bước) | "Câu hỏi:" NT33 (đáp trên mặt trang) | Hình (mục 13) | Trang | Phút |
|---|---|---|---|---|---|---|---|
| 1 | Xếp hạng trang web và tính trên đồ thị lớn | mở đầu, 1.1–1.3 | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; bốn trang, đếm liên kết vào và cụm thao túng, quy tắc chia điểm một vòng, ứng dụng; một tỷ trang, ma trận đặc $8\cdot10^{18}$ byte, ứng dụng | trắc nghiệm: chia điểm cho bậc vào hay bậc ra? (nhầm lẫn có nguồn, mục 9.2) | H1, H2, H3 | 12 | 15 |
| 2 | Xếp hạng trang: phép lặp lũy thừa | 1.2, 2 | $M_0$ và Mệnh đề 03.4; người lướt ngẫu nhiên; mã giả; chạy tay ba vòng (fragment); điểm cần chú ý khi cài đặt; bất biến; chi phí $2n+m$; ba phản ví dụ có số | kết quả cụ thể: tổng điểm sau một vòng trên biến thể C cụt ($3/4$) | H4, H5, H6 | 13 | 22 |
| 3 | Bù nút cụt và bước dịch chuyển | 3 | bù nút cụt (ý tưởng, hàm con thay thế, chạy tay, giới hạn); bước dịch chuyển ($F$ có nhãn số hạng NT31, mã giả, chạy tay bốn trang và bẫy C); Định lý co, ý tưởng chứng minh; cận sai số, 86 vòng; mặc định 0,85 | trắc nghiệm: phép bù có sửa được bẫy C không? | H7, H8, H9 | 14 | 28 |
| 4 | Tính trên đồ thị lớn: một vòng MapReduce | 4 | thưa $10^{-8}$; danh sách liên kết ra; ý tưởng (so với Thuật toán 02.18); mã giả; chạy tay hai tác vụ (fragment); điểm cần chú ý; tính đúng; byte $I$, $H$; giới hạn $16n$ | kết quả cụ thể: Reduce của A nhận danh sách nào | H10, H11 | 13 | 22 |
| 5 | Chia khối và gộp theo hàng khối | 5 | $k^2$ khối (hình lưới, chạy tay $M_{21}$, chi phí, giới hạn $H$ tới $12kn$); hàng khối (ý tưởng, mã giả, chạy tay, bảng so sánh ba cách theo $B_{\text{task}}$, $I$, $H$, số tác vụ, $w_{\max}$) | trắc nghiệm: cách nào có $H=12n$? | H12, H13 | 11 | 25 |
| 6 | Tổng kết | tóm tắt, tình huống | bảng kết quả; bảng thuật toán; vấn đề trung tâm (trả lời có điều kiện, nhắc số một tỷ trang); câu hỏi tự kiểm tra (fragment); tài liệu tham khảo; nối sang Bài 04 | — | — | 7 | 8 |
| R | Bài tập (recitation) | `exercises.md` | MMDS 5.1.1, 5.1.2, 5.2.1, 5.2.2 (mục 11.4) | — | H14 | 12 | 60 |

Tổng 70 trang giảng (trần 72) + 12 trang recitation (trần 14); 120 phút giảng (thời lượng chỉ ở storyboard, NT27). Ngân sách sát trần: mạch 3 là mạch dài nhất; nếu storyboard vượt, chuyển ví dụ biến thể C cụt có dịch chuyển sang ghi chú diễn giả trước khi cắt nội dung khác. Mỗi mạch nội dung có ít nhất một hình (NT29) và đúng một ví dụ tính được từng bước (NT23): mạch 2 bảng chạy tay bốn trang; mạch 3 chạy tay bẫy C có dịch chuyển; mạch 4 hai tác vụ; mạch 5 khối $M_{21}$ và hàng khối 1 (cùng một ví dụ bốn trang, hai câu hỏi).

## 5. Bảng thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10; tiếng Anh trong ngoặc ở lần đầu)

| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| PageRank | PageRank | tên riêng, giữ nguyên |
| đồ thị web | web graph | |
| bậc ra, bậc vào | out-degree, in-degree | |
| quy tắc chia điểm, vòng chia điểm | (diễn giải "links as votes", SL-MMDS tr.16) | thuật ngữ của học phần |
| thư rác theo từ; cụm thao túng | term spam; spam farm | giữ của bản cũ; chi tiết ở Bài 04 |
| người lướt ngẫu nhiên | random surfer | |
| ma trận liên kết | transition matrix | giữ của bản cũ; Bài 04 dùng cùng tên |
| phép lặp lũy thừa | power iteration | thay "phép lặp thô" của bản cũ khi nói về thuật toán; bỏ "lặp thô" |
| điểm cố định | fixed point | Bài 04 dùng "điểm cố định" |
| phân phối dừng | stationary distribution | chỉ một lần, khi diễn giải người lướt |
| nút cụt | dead end | |
| bẫy liên kết | spider trap | giữ của bản cũ và Bài 04; "bẫy nhện" của bản giao việc chỉ ghi ở đây |
| ma trận ngẫu nhiên theo cột; dưới ngẫu nhiên | column-stochastic; substochastic | |
| bù nút cụt | (SL-MMDS tr.43 "teleport from dead ends") | thuật ngữ của học phần |
| bước dịch chuyển; phân phối dịch chuyển | teleport; teleport distribution | **đổi** từ "bước nhảy", "phân phối nhảy" của bản cũ để thống nhất với Bài 04 (Q2) |
| đánh thuế | taxation | MMDS §5.1.5; nhắc một lần |
| hệ số đi theo liên kết $\beta$ | damping factor | tên tham số trong NetworkX, Neo4j |
| ánh xạ co | contraction mapping | |
| độ thay đổi $\Delta_t$; ngưỡng dừng $\tau$ | (change in $\ell_1$ norm); tolerance | |
| cấu trúc nơ thắt | bowtie structure | đọc thêm và Tình huống 03.2 |
| thành phần liên thông mạnh | strongly connected component (SCC) | |
| danh sách liên kết ra | out-link list (MMDS: "list of destinations") | |
| ma trận thưa | sparse matrix | |
| cặp khởi tạo; hàm hoàn tất | (initial pair); (finishing function) | thuật ngữ của học phần |
| hàm Combine | combiner | tên hàm giữ tiếng Anh như Bài 02 |
| khối; dải; hàng khối | block; stripe; row of blocks | |
| đọc ghi lặp | thrashing | |
| pha chuyển dữ liệu trung gian | shuffle | theo Bài 02 |
| nhóm trang liên kết đôi một | clique | Bài tập 03.2 |
| chỉ mục ngược | inverted index | MMDS §5.1.6, một lần |

Nhất quán với các bài khác: "véc-tơ" (VP-DSFA-1), dấu phẩy thập phân $0{,}85$ (VP-DSFA-4; trừ mã và đầu ra chương trình), "phân phối". Kiểm "dịch chuyển" và "bẫy liên kết" trong ghi chú Bài 04 hiện tại (đã dùng, mục 1 của Bài 04).

## 6. Mục tiêu, tiên quyết, ký hiệu

### 6.1 Mục tiêu (động từ + đối tượng, ≤ 12 âm tiết, NT34; mỗi mục tiêu một trang chiếu và một bài tập, mục 11.3)

| # | Mục tiêu | Mục | Mạch |
|---|---|---|---|
| M1 | Lập ma trận liên kết của đồ thị web | 1.2 | 2 |
| M2 | Chạy tay phép lặp lũy thừa | 2.1 | 2 |
| M3 | Chỉ ra hậu quả của nút cụt và bẫy | 2.3 | 2 |
| M4 | Tính PageRank có bước dịch chuyển | 3.2 | 3 |
| M5 | Chọn số vòng từ định lý co | 3.3 | 3 |
| M6 | Viết một vòng PageRank bằng MapReduce | 4.2 | 4 |
| M7 | Tính bộ nhớ và byte khi chia khối | 4.4, 5 | 4, 5 |

### 6.2 Tiên quyết (có số hiệu; [B02 cũ] = số của ghi chú Bài 02 hiện tại, cập nhật khi Bài 02 dựng lại xong)

| Kiến thức | Nguồn | Dùng ở |
|---|---|---|
| Mô hình chi phí (đếm phép toán, bộ nhớ) | Định nghĩa 01.13 | 2.3, 3.3 |
| Chứng minh tính đúng bằng bất biến vòng lặp | Mệnh đề 01.12 (mẫu chứng minh) | 2.3 |
| Hàm phân phối và nhóm theo khóa | Định nghĩa 02.8 [B02 cũ] | 4.2 |
| Một công việc MapReduce và tính đúng | Thuật toán 02.10, Mệnh đề 02.11 [B02 cũ] | 4.2, 4.4 |
| Hàm Combine và điều kiện giữ kết quả | Định nghĩa 02.14, Ví dụ 02.5, Mệnh đề 02.15 [B02 cũ] | 4.2, 4.4, 5.1 |
| Nhân ma trận–véc-tơ bằng MapReduce | Định nghĩa 02.17, Thuật toán 02.18, Mệnh đề 02.19, Nhận xét 02.20 [B02 cũ] | 4 |
| Véc-tơ không vừa bộ nhớ: chia dải | Tình huống 02.3 [B02 cũ] | 4.4, 5.1 |
| Thời gian một pha; chi phí truyền thông $I$, $H$; mức tăng tốc | Định nghĩa 02.30, 02.33, 02.39 [B02 cũ] | 4.4, 5 |
| Đồ thị có hướng, bậc, liên thông mạnh | Toán rời rạc (không số hiệu) | 1, 2 |
| Nhân ma trận–véc-tơ, chuẩn $\ell_1$, phân phối xác suất rời rạc | Đại số tuyến tính, xác suất cơ bản | 1.2, 3.3 |

Bỏ khỏi tiên quyết so với bản cũ: Mệnh đề 02.38 (cận truyền qua đường nối dùng chung; Bài 03 không dùng $Q/b_{\text{eff}}$ nữa, xem mục 7). "**Câu hỏi ôn nhanh.**" (3 câu, đáp gập): một Map của nhân ma trận–véc-tơ phát cặp gì; điều kiện để Combine giữ kết quả; $\lVert(1/2,-1/4,-1/4)\rVert_1$.

### 6.3 Bảng ký hiệu (GC7; ≤ 12 dòng; rút từ 981 từ còn ≈ 450)

| Ký hiệu | Nghĩa | Miền |
|---|---|---|
| $G=(V,E)$; $n$; $m$ | đồ thị web; số trang; số liên kết | $n,m$ nguyên dương |
| $d_j$; $\mathcal D$ | bậc ra của trang $j$; tập nút cụt ($d_j=0$) | |
| $M_0$; $\bar M$ | ma trận liên kết; ma trận bù nút cụt | $n\times n$, không âm |
| $r^t$; $r^*$; $u$ | véc-tơ điểm sau $t$ vòng; điểm cố định; điểm đều $\mathbf 1/n$ | phân phối trên $V$ |
| $\beta$; $F$ | hệ số đi theo liên kết; ánh xạ một vòng có dịch chuyển | $0<\beta<1$ |
| $\delta(r)$; $c$ | tổng điểm trên nút cụt; phần chung $((1-\beta)+\beta\delta)/n$ | |
| $\Delta_t$; $\tau$; $K$ | độ thay đổi $\lVert r^{t+1}-r^t\rVert_1$; ngưỡng dừng; số vòng tối đa | |
| $z$ | tổng các phần điểm nhận được, $z=M_0r$ | |
| $k$; $M_{IJ}$; $R$ | số đoạn trang; khối từ đoạn nguồn $J$ tới đoạn đích $I$; số bản ghi (khối, nguồn) | |
| $S_{\text{dense}}$, $S_{\text{adj}}$, $S_{\text{blocks}}$ | byte lưu ma trận đặc, danh sách liên kết ra, các khối | byte |
| $I$; $H$; $q$; $B_{\text{task}}$, $B_{\max}$, $B_{\text{buf}}$ | đầu vào Map; đầu vào Reduce; số cặp sau Combine; bộ nhớ một tác vụ, giới hạn, bộ đệm | byte |
| $P$; $W$; $w_{\max}$; $c_e$; $T_{\text{map}}$ | số máy; tổng việc pha Map; việc của tác vụ nặng nhất; thời gian một cạnh; thời gian pha Map | giây |

Bỏ so với bản cũ: $Q$, $b_{\text{eff}}$ (không dùng), $s$ (tổng rò, chỉ ở đọc thêm), $I_n$, $\ell$ (Bài 04 dùng $\ell$ cho số cạnh; Bài 03 dùng $m$ — ghi rủi ro R5).

## 7. Đối chiếu cũ → mới và ngân sách độ dài

### 7.1 Ngân sách theo mục (`wc -w`, không kể khối mã; GC30, NT-DSFA-16 b)

| Phần | Cũ (ước lượng theo khối, ±50) | Mới (trần) | Cách giảm |
|---|---:|---:|---|
| Mở đầu, mục tiêu, tiên quyết, ký hiệu | 1 803 | 1 150 | ký hiệu 981 → 450 (mục 6.3); tiên quyết chỉ tên kết quả + một dòng nội dung |
| 1 (1.1–1.3) | 2 108 | 2 300 | thêm 1.3 (bài toán 2, ≈ 400); 1.1 bỏ đoạn lịch sử máy tìm kiếm dài, giữ hộp thư rác một đoạn |
| 2 | 3 952 (2.1, 2.2, nửa 2.5) | 2 700 | bỏ các đoạn "Bỏ giả thiết" (GC28); cấu trúc nơ thắt chuyển sang Tình huống 03.2 và đọc thêm; cài đặt thành khối mã gập |
| 3 | 4 550 (2.3, 2.4, nửa 2.5) | 3 400 | ba dạng của $F$ còn hai; bỏ Nhận xét 03.18 cũ; giữ đủ bốn chứng minh |
| 4 | 4 418 (3.1–3.3 trừ khối, 4.1–4.3 phần chung) | 2 300 | một mã giả thay hai bản (danh sách và khối); bỏ $Q$, $b_{\text{eff}}$ |
| 5 | 2 300 (3.3 phần khối, 4.2–4.4) | 2 000 | gộp ba mệnh đề chi phí thành một cho mỗi cải tiến |
| Đọc thêm | 1 194 | 600 | giữ Thuật toán loại nút cụt và Ví dụ 5.4; công thức chuẩn hóa một đoạn |
| 5 cũ (thực hành) | 1 299 | 0 | chia vào 2.2, 3.2, 4.3 (cài đặt) và `practice-README.md` |
| Tình huống | 902 | 700 | hai tình huống, bỏ đoạn "Ứng dụng trong các bài sau" (nhắc Bài 14 không còn) |
| Tóm tắt | 868 | 450 | 6–7 gạch đầu dòng + câu hỏi ôn cuối chương (GC-DSFA-14) |
| Bài tập củng cố, tham khảo | 352 | 330 | |
| **Tổng** | **23 589** | **≈ 15 930** | |

Câu hỏi tự kiểm tra (5 khối × ≈ 200) và bài tập cuối mục đã tính trong từng mục. Khối mã ≈ 170 dòng (mục 10), không tính.

### 7.2 Đối chiếu khối cũ → mới (giữ số mới | rút gọn | đọc thêm | bỏ, kèm lý do an toàn)

| Khối cũ | Quyết định | Số mới | Lý do |
|---|---|---|---|
| Ví dụ 03.1 (ma trận đặc $8\cdot10^{18}$) | giữ, chuyển sang 1.3 | Ví dụ 03.5 | ví dụ của bài toán 2 |
| Định nghĩa 03.1; Ví dụ 03.2–03.4; Định nghĩa 03.2 | giữ | Ví dụ 03.1, Định nghĩa 03.1, Ví dụ 03.2, Định nghĩa 03.2, Ví dụ 03.3 | bước 1–2; hai nhầm lẫn có số giữ một (cập nhật tại chỗ, tổng $9/8$) |
| Định nghĩa 03.3, Ví dụ 03.5, Mệnh đề 03.4 | giữ | Định nghĩa 03.3, Ví dụ 03.4, Mệnh đề 03.4 | tính chất bài toán 1 |
| Định nghĩa 03.5 (lặp thô, điểm cố định) | tách: thuật toán thành Thuật toán 03.6; điểm cố định thành Định nghĩa 03.7 | 03.6, 03.7 | thuật toán chính cần mã giả có hàm con |
| Ví dụ 03.6 (lặp thô ba vòng) | giữ, thêm cột $\Delta$ và dừng ở $\tau=10^{-3}$ | Ví dụ 03.6 | chạy tay ngay sau mã giả |
| Bài tập 03.1 (MMDS 5.1.5) | giữ | Bài tập 03.1 | |
| Cấu trúc nơ thắt (đoạn + hình) | rút gọn, đọc thêm + Tình huống 03.2 | — | không phục vụ mục tiêu nào trực tiếp |
| Định nghĩa 03.6, 03.7 (nút cụt, bẫy) | gộp | Định nghĩa 03.5 | tính chất bài toán (T2, T4) |
| Ví dụ 03.7, 03.8 (C cụt, bẫy C, lặp thô) | gộp, thêm đồ thị đường | Ví dụ 03.7 | giới hạn có số của thuật toán chính |
| Định nghĩa 03.8 ($F$) | tách: $\bar M$ (Định nghĩa 03.10) và $F$ (Định nghĩa 03.11) | 03.10, 03.11 | hai cải tiến lần lượt |
| Ví dụ 03.9, 03.10, 03.11 | giữ (03.9 bốn trang, 03.11 bẫy C); 03.10 (C cụt có dịch chuyển) thành câu tự kiểm tra | Ví dụ 03.9, 03.10 | NT23 một ví dụ đầy đủ mỗi mạch; số vẫn trong ghi chú |
| Mệnh đề 03.9 (ba dạng) | rút còn hai dạng; dạng "rò rồi bù" (SL-MMDS tr.52) thành một câu trong chứng minh | Mệnh đề 03.12 | |
| Thuật toán 03.10 (PageRank lặp) + bảng chi phí | giữ, viết lại theo hàm con | Thuật toán 03.13 | |
| Ví dụ 03.12 ($\Delta_0$, $\Delta_1$) | gộp vào Ví dụ 03.9 | — | cùng số |
| Mệnh đề 03.11 (tính đúng, bất biến cạnh) | chuyển lên thuật toán chính | Mệnh đề 03.8 | bất biến thuộc vòng chia điểm |
| Nhận xét 03.12 (trong thực hành) | giữ, viết lại theo U3 | Nhận xét 03.9 | |
| Mệnh đề 03.13, Bổ đề 03.14, Định lý 03.15, Hệ quả 03.16 | giữ nguyên chứng minh | 03.12 (giữ tổng gộp), 03.14, 03.15, 03.16 | Bài 04 dùng; chỉ đổi số |
| Ví dụ 03.13 (86 vòng) | giữ | Ví dụ 03.11 | |
| Mệnh đề 03.17 (không bù rồi chuẩn hóa) | đọc thêm | Mệnh đề 03.32 | không phục vụ mục tiêu; số $18/37$ giữ |
| Nhận xét 03.18 | bỏ | — | lặp nội dung Mệnh đề 03.17 |
| Bài tập 03.2 (tự dựng, hai trang) | bỏ; thay bằng MMDS 5.1.3 | Bài tập 03.2 | BT-DSFA-1 (chỉ bài từ giáo trình); hiện tượng dao động đã ở Ví dụ 03.7 |
| Các đoạn "Bỏ giả thiết …" (nhiều) | bỏ phần lớn; giữ hai phản ví dụ có số trong Ví dụ 03.7 và Tình huống 03.2 | — | GC28 (không câu cố định sau mỗi kết quả) |
| Định nghĩa 03.19, Ví dụ 03.14 | giữ | Định nghĩa 03.18, Ví dụ 03.12 | |
| Ví dụ 03.15 (Map/Reduce tới A, $7/20$) | mở rộng thành chạy tay hai tác vụ | Ví dụ 03.13 | |
| Nhận xét 03.20 (đọc ghi lặp) | gộp vào giới hạn của Mục 4.4 | — | |
| Định nghĩa 03.21, Ví dụ 03.16–03.18, Thuật toán 03.22, Mệnh đề 03.23 | giữ, rút gọn | Định nghĩa 03.25, Ví dụ 03.15, Thuật toán 03.26, Mệnh đề 03.27 | |
| Nhận xét 03.24 | gộp vào Nhận xét 03.30 | — | |
| Bài tập 03.3, 03.4 (MMDS 5.2.3, 5.2.4) | giữ | Bài tập 03.3, 03.4 | |
| Định nghĩa 03.25, Mệnh đề 03.26–03.27 | gộp vào Mệnh đề 03.19, 03.24, 03.27 | — | |
| Mệnh đề 03.28 ($H$, $Q\le H$) | giữ phần $H$; bỏ $Q$, $b_{\text{eff}}$ | trong 03.24, 03.27 | $Q$ không mở bước nào |
| Ví dụ 03.21 ($H$ 144 → 132) | đổi quy ước: 144 → 96 → 48 | Ví dụ 03.14, 03.16 | mục 3.4 |
| Mệnh đề 03.29, Ví dụ 03.22 ($T_{\text{map}}$) | giữ | trong 03.27, 03.29; Ví dụ 03.15–03.16 | dùng so sánh khối và hàng khối |
| Nhận xét 03.30 | bỏ | — | |
| Bài tập 03.5 (MMDS 5.1.6), Thuật toán 03.31, Ví dụ 03.23, Nhận xét 03.32 | đọc thêm | Bài tập 03.5, Thuật toán 03.31, Ví dụ 03.17 | Nhận xét 03.32 bỏ |
| Mục 5 cũ: mã `step`, Nhận xét 03.33, Ví dụ 03.24, Bài tập 03.6 | chia vào mục cài đặt; Bài tập 03.6 (tự dựng) bỏ | — | gói mã mới (mục 10); bài thực hành vào `practice-README.md`, không là bài tập (Q10 cũ) |
| Tình huống 03.1, 03.2 | giữ, cập nhật số | Tình huống 03.1, 03.2 | |

**Tham chiếu ngoài phải sửa khi dựng lại Bài 04:** ghi chú Bài 04 dẫn 03.1, 03.3, 03.5–03.11, 03.13–03.16, 03.18, 03.19, 03.22, Tình huống 03.1 theo số cũ. Bảng trên cho số mới; điều phối viên chuyển bảng này cho người lập kế hoạch Bài 04 (R4).

## 8. Nguồn theo mục và lỗi nguồn

### 8.1 Nguồn theo mục (MMDS: trang in; đã đối chiếu với tệp PDF trích ra)

| Mục | MMDS 3e Ch.5 | SL-MMDS (trang chiếu) | Ghi chú |
|---|---|---|---|
| 1.1 | §5.1.1 tr.176–177 (thư rác theo từ, hộp cụm thao túng tr.177); §5.1.2 tr.177–178, Hình 5.1 | tr.16–19 (liên kết như phiếu bầu) | CS246 tr.19–22 tương đương; chọn MMDS |
| 1.2 | §5.1.2 tr.178–179, Ví dụ 5.1; hộp "Solving Linear Equations" tr.180; §5.1.3 tr.181–182, Hình 5.2 | tr.20–23 (phương trình luồng, ma trận ngẫu nhiên theo cột) | |
| 1.3 | §5.2 tr.189 ("khoảng 50 lần"); §5.2.1 tr.190 | tr.48 ($N=10^9$, $10^{18}$ ô) | |
| 2 | §5.1.2 tr.179–180, Ví dụ 5.2; tr.179 (50–75 vòng cho Web; điều kiện Markov) | tr.25–33 (lặp lũy thừa, người lướt, phân phối dừng); tr.38–41 (nút cụt, bẫy) | |
| 3.1 | §5.1.4 tr.182–183, Ví dụ 5.3, Hình 5.3 | tr.43 (dịch chuyển từ nút cụt với xác suất 1) | |
| 3.2 | §5.1.5 tr.185–187, Ví dụ 5.5–5.6, Hình 5.6; công thức đánh thuế tr.186 | tr.42 (dịch chuyển), tr.44–47 (ma trận Google), tr.49–52 (thuật toán đầy đủ, phần rò $S$) | công thức $F$ theo SL-MMDS tr.52, không theo MMDS tr.186 (8.2 b) |
| 3.3 | — (định lý co là chứng minh của học phần, chứng minh đầy đủ nên không cần dẫn) | tr.33 (phân phối dừng duy nhất, phát biểu) | |
| 4 | §5.2.1 tr.190, Ví dụ 5.7, Hình 5.11; §5.2.2 tr.191 | tr.53 (mã hóa thưa), tr.54–55 (cập nhật cơ bản) | Bài 02 làm tiên quyết |
| 5.1 | §5.2.3 tr.191–192, Hình 5.12; §5.2.4 tr.192–194, Hình 5.13–5.14, Ví dụ 5.8 | tr.57 (cập nhật theo khối) | |
| 5.2 | §5.2.5 tr.193–194 | tr.58–59 (cập nhật theo dải khối) | |
| Đọc thêm | §5.1.4 tr.183–185, Ví dụ 5.4, Hình 5.4–5.5 | tr.51 | |
| Ứng dụng | mục 2.3 (U1–U5) | | |
| Bài tập | §5.1.7 tr.187–189; §5.2.6 tr.195 | | mục 11 |

### 8.2 Lỗi và điểm lệch của nguồn (đã tính lại; ghi vào `review-log.md` khi soạn)

- (a) **Điều kiện hội tụ thiếu** (MMDS tr.179): sách nói phân phối người lướt tiến tới giới hạn khi đồ thị liên thông mạnh và không có nút cụt. Đồ thị đường ba trang A⇄B⇄C thỏa cả hai điều kiện nhưng $u\to(1/6,2/3,1/6)\to(1/3,1/3,1/3)\to\cdots$ không hội tụ [tính lại ✓] (thiếu điều kiện không tuần hoàn). Ghi chú không chép phát biểu của sách; dùng phản ví dụ làm giới hạn của thuật toán chính. Sửa an toàn vì kết luận của bài (cần bước dịch chuyển) không đổi.
- (b) **Đánh thuế không bù nút cụt** (MMDS tr.186): $v'=\beta Mv+(1-\beta)e/n$ làm rò điểm khi có nút cụt (sách tự ghi ở tr.186–187). Học phần dùng $F$ có bù (SL-MMDS tr.52), nên đáp án của MMDS 5.1.3 (có nút cụt $X$) theo $F$ khác với mô hình không bù: Bài tập 03.2 ghi rõ "theo Định nghĩa 03.11". Kết quả theo $F$: $p=N/(N^2+N+\beta)$, $x=(N+\beta)/(N^2+N+\beta)$ [tính lại ✓ bằng lặp số với $(N,\beta)=(4;0{,}8),(3;0{,}85),(2;1)$].
- (c) Ví dụ 5.5 (tr.185–186) cho dãy bẫy $(1/4,3/24,5/48,21/288)$ ở A, $(1/4,11/24,29/48,205/288)$ ở C: khớp số của ta [tính lại ✓].
- (d) Đọc Hình 5.7: các cạnh $\mathrm a\to\mathrm a,\mathrm b,\mathrm c$; $\mathrm b\to\mathrm a,\mathrm c$; $\mathrm c\to\mathrm b,\mathrm c$ (`review-log.md` cũ dòng 140 đã sửa cách đọc); 5.1.1: $(3,4,6)/13$; 5.1.2: $(21,25,35)/81$ [tính lại ✓].
- (e) "Slightly more than 4 bytes per nonzero" (MMDS tr.190) là ước lượng; học phần dùng mô hình $4(n+m)$ byte đếm được (Mệnh đề 03.19), không trích con số của sách như số đo.
- (f) SL-MMDS tr.48 ghi $N=1$ tỷ và "$10^{18}$" ô; byte $8\cdot10^{18}$ là phép nhân của học phần với 8 byte mỗi số [tính lại ✓].

## 9. Tình huống và nhầm lẫn

### 9.1 Tình huống áp dụng (GC-DSFA-12: ≥ 2, một tình huống có giả thiết bị vi phạm)

- **Tình huống 03.1 (Xếp hạng một tỷ trang trên cụm máy)**, giả thiết thỏa. Dữ liệu: $n=10^9$ (SL-MMDS tr.48), trung bình 10 liên kết ra (MMDS tr.190), $m\approx10^{10}$; $\beta=0{,}85$; giả định $B_{\max}=4\cdot10^9$, $B_{\text{buf}}=10^8$ byte mỗi tác vụ. Số [tính lại ✓]: $S_{\text{dense}}=8\cdot10^{18}$; $S_{\text{adj}}=4{,}4\cdot10^{10}$; $16n=1{,}6\cdot10^{10}>B_{\max}$; $k=\lceil16n/(B_{\max}-B_{\text{buf}})\rceil=\lceil4{,}10\rceil=5$; $S_{\text{blocks}}\le8\cdot10^{10}$; $I\le1{,}2\cdot10^{11}$; $H=12n=1{,}2\cdot10^{10}$ với hàng khối so với $\le6\cdot10^{10}$ với $k^2$ khối và $1{,}32\cdot10^{11}$ không Combine; cận $2\beta^t\le10^{-8}$ cần 118 vòng với $\beta=0{,}85$ (86 với $0{,}8$); MMDS tr.179 ghi 50–75 vòng đủ cho Web (dẫn, GC25). Giới hạn: $T_{\text{map}}$ phụ thuộc $w_{\max}$ của hàng khối nặng nhất.
- **Tình huống 03.2 (Phép lặp lũy thừa trên cấu trúc nơ thắt)**, giả thiết bị vi phạm: thuật toán chính (không dịch chuyển) chạy trên đồ thị có nút cụt và thành phần ra; hậu quả có số trên bốn trang (tổng $19/48$; bẫy $205/288$) và theo MMDS §5.1.3 tr.182; cách sửa: Thuật toán 03.13 với $\beta=4/5$, điểm cố định $(5/24,19/72,19/72,19/72)$ và $(15,19,95,19)/148$ [tính lại ✓].

### 9.2 Nhầm lẫn có nguồn (GC11; mỗi nhầm lẫn một phản ví dụ số)

| Nhầm lẫn | Nguồn | Phản ví dụ |
|---|---|---|
| chia điểm theo bậc vào thay cho bậc ra | ghi chú cũ, Định nghĩa 03.2 (đã rà soát 2026-11); SL-MMDS tr.17 "each link's vote is proportional to the importance of its source page" | bốn trang: mọi trang có bậc vào 2, nên cả bốn trang nhận $1/4$, trùng cách đếm liên kết vào; A mất vị trí đầu ($3/8$) [tính lại ✓] |
| cập nhật tại chỗ (dùng ngay điểm mới) | ghi chú cũ, Định nghĩa 03.2 | A $3/8$; B, C, D mỗi trang $1/4$; tổng $9/8$ [tính lại ✓] |
| "lặp đủ lâu thì luôn hội tụ" | MMDS tr.179 (mục 8.2 a) | đồ thị đường ba trang, $\Delta_t=2/3$ mãi mãi |
| "bù nút cụt sửa được mọi vấn đề" | SL-MMDS tr.43 tách hai vấn đề | bẫy C với phép bù: vẫn $205/288\to1$ |
| "86 vòng là số vòng cần" | bài học Bài 12–13 (cận trên ≠ số đo) | bản số thực dừng sau 20 vòng với $\tau=10^{-8}$ |
| Combine áp cả hàm hoàn tất | Mệnh đề 02.15 [B02 cũ] (điều kiện $\phi(\bigoplus)$) | hai tác vụ cùng áp $\phi$ cho A: $3/20+1/4=2/5$ thay cho $7/20$ (thừa một phần chung $c=1/20$) [tính lại ✓] |

## 10. Gói mã `materials/lec-03/code/` (NT-DSFA-14 bước 7, NT-DSFA-16 e)

**Quyết định: viết lại toàn bộ.** `pagerank.py` cũ (hàm `step`, `pagerank(adj, beta=0.8, tol=1e-8, max_iter=100)`, ba biến thể, xuất JSON) không đạt NT-DSFA-16 e: tên tiếng Anh không trùng hàm con, không có bộ đếm, không có phần MapReduce. Giữ lại từ bản cũ: ba đồ thị mẫu và các kết quả số (20, 12, 34 vòng) để `check_practice.py` kiểm. Xóa `__pycache__/` khỏi thư mục (không theo dõi bằng git; người soạn kiểm `.gitignore`). Khuôn: gói Bài 13 (`dem_khoi.py`, `check_practice.py`, `practice-README.md`): docstring tiếng Việt, "Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn", dấu chấm thập phân trong đầu ra chương trình (ngoại lệ VP-DSFA-4).

| Tệp | Hàm (trùng tên hàm con trong mã giả) | Bộ đếm | Dùng ở |
|---|---|---|---|
| `do_thi.py` | `do_thi_bon_trang()`, `bien_the_c_cut()`, `bien_the_bay_c()`, `do_thi_duong_ba_trang()`, `hinh_5_7()`; mỗi hàm trả `dict` trang → danh sách đích | — | mọi tệp |
| `lap_luy_thua.py` | `mot_vong(G, r)`, `do_thay_doi(r, r_moi)`, `lap_luy_thua(G, tau, K, mot_vong=mot_vong)`, `tong_nut_cut(G, r)`, `mot_vong_bu(G, r)`, `mot_vong_dich_chuyen(G, r, beta)`, `pagerank(G, beta, tau, K)` | lớp `DemPhepToan` đếm phép chia–cộng trên cạnh và phép trên đỉnh; kiểm $2n+m$ và $4n+m$ mỗi vòng | Mục 2, 3 |
| `mot_vong_mapreduce.py` | `map_lien_ket(j, d_j, dich, r)`, `combine_cong(cap)`, `reduce_hoan_tat(i, L, beta, c)`, `mot_vong_mapreduce(G, r, beta, cac_tac_vu, combine=True)`, `chia_khoi(G, k)`, `map_khoi(...)`, `mot_vong_theo_khoi(G, r, beta, k)`, `mot_vong_theo_hang_khoi(G, r, beta, k)` | lớp `DemByte`: $I$, $H$, $q$, $B_{\text{task}}$ lớn nhất, số cạnh mỗi tác vụ ($w_{\max}/c_e$) với 8 byte mỗi điểm, 4 byte mỗi mã trang hay bậc ra, 12 byte mỗi cặp | Mục 4, 5 |
| `check_practice.py` | assert mọi con số của ghi chú bằng `Fraction` (đúng) và `float` (số vòng) | — | — |
| `practice-README.md` | môi trường, bản đồ tệp, bảng "tên thủ tục trong mã giả ↔ tên hàm", quy ước byte, lệnh chạy, kết quả mong đợi, hai nhiệm vụ thực hành | — | — |

`check_practice.py` kiểm (tất cả đã tính lại ✓ trong scratchpad): lặp lũy thừa bốn trang $r^1..r^3$, $\Delta_t=2^{-(t+2)}$, dừng sau 9 vòng ở $\tau=10^{-3}$; ba phản ví dụ (tổng $19/48$; $205/288$; $\Delta_t=2/3$); phép bù $r^1=(3/16,13/48,\dots)$, điểm cố định $(1/5,4/15,\dots)$; dịch chuyển $7/20$, $13/60$, $(31,23,23,23)/100$, bẫy $(15,19,95,19)/148$, đường $(7,13,7)/27$; $4/175\le8/25$; số vòng float 20, 12, 34, 81 với $\beta=0{,}8$, $\tau=10^{-8}$; byte bốn trang $S_{\text{dense}}=128$, $S_{\text{adj}}=48$, $S_{\text{blocks}}=88$, $R=7$; $I=112$ (hai tác vụ), $152$ (khối và hàng khối); $H=144$ (không Combine), $96$ (Combine, hai tác vụ và $k=2$ khối), $48$ (hàng khối); số cạnh mỗi khối $(2,3,2,1)$, mỗi hàng khối $(4,4)$; MMDS 5.1.1, 5.1.2 trên Hình 5.7.

Khối mã trong ghi chú (gập, mỗi khối ≤ 30 dòng): Mục 2.2 `mot_vong`, `do_thay_doi`, `lap_luy_thua`; Mục 3.2 `tong_nut_cut`, `mot_vong_dich_chuyen`; Mục 4.3 `map_lien_ket`, `reduce_hoan_tat`, `mot_vong_mapreduce` (bản rút, không bộ đếm). Hàm trong ghi chú chép nguyên văn từ tệp, không đổi tên.

Nhiệm vụ thực hành (trong `practice-README.md`, không là bài tập, theo Q10 cũ): (1) chạy `pagerank` trên `do_thi_duong_ba_trang` với $\beta=1$ và $\beta=0{,}8$, ghi số vòng; (2) đổi $k$ trong `mot_vong_theo_khoi` và ghi $I$, $H$, $B_{\text{task}}$.

## 11. Bài tập (BT-DSFA-1–11; chỉ bài của MMDS; 5.1.4 (!!) loại như bản cũ)

### 11.1 Bài tập cuối mục (trong ghi chú)

| Số | MMDS | Mục | Trang | Ghi chú |
|---|---|---|---|---|
| Bài tập 03.1 | 5.1.5 (!) | 2 | tr.188 | quy nạp: thành phần 2–4 bằng nhau trong $M_0^nv$; phục vụ bất biến |
| Bài tập 03.2 | 5.1.3 (!) | 3 | tr.188 | chuyển từ `exercises.md` (Bài tập 03.11 cũ) thay bài tự dựng; nêu rõ dùng $F$ có bù (8.2 b) |
| Bài tập 03.3 | 5.2.3 | 5 | tr.195 | khối cạnh 2 của Hình 5.3 |
| Bài tập 03.4 | 5.2.4 | 5 | tr.195 | chuỗi nút cụt, theo $k$ |
| Bài tập 03.5 | 5.1.6 | đọc thêm | tr.189 | chuỗi nút cụt, Hình 5.9 |

### 11.2 `exercises.md` (khuôn Bài 10)

| Số | MMDS | Trang | Mức |
|---|---|---|---|
| Bài tập 03.6 | 5.2.2 (a) Hình 5.4, (b) Hình 5.7 | tr.195 | củng cố |
| Bài tập 03.7 | 5.1.1 | tr.187–188 | tính toán |
| Bài tập 03.8 | 5.1.2 | tr.188 | tính toán |
| Bài tập 03.9 | 5.2.1 | tr.195 | tính toán (ngưỡng $\rho<1/(2\lceil\log_2n\rceil)$; $n=4$: $\rho<1/4$; $n=10^9$: $1/60$ [tính lại ✓]) |
| Bài tập 03.10 | 5.1.7 | tr.189 | đọc thêm (cây nút cụt, Hình 5.10) |

Bài tự dựng 03.2 và 03.6 cũ bỏ. Lời giải cũ của 5.1.1, 5.1.2, 5.1.3, 5.2.1, 5.2.2 đã rà soát; người soạn giữ, đổi số tham chiếu theo mục 4.2 và đổi "bước nhảy" → "bước dịch chuyển".

### 11.3 Mục tiêu → bài tập (BT-DSFA-7)

| Mục tiêu | Bài tập |
|---|---|
| M1 ma trận liên kết | 03.7, 03.6 |
| M2 chạy tay lặp lũy thừa | 03.1, 03.7 |
| M3 nút cụt, bẫy | 03.5, 03.10 (đọc thêm); câu tự kiểm tra Mục 2 |
| M4 PageRank có dịch chuyển | 03.8, 03.2 |
| M5 số vòng từ định lý co | câu tự kiểm tra Mục 3 (không có bài MMDS tương ứng; xem Q4) |
| M6 một vòng MapReduce | 03.6, 03.9 |
| M7 bộ nhớ, byte khi chia khối | 03.3, 03.4 |

### 11.4 Recitation (6–14 trang)

Giữ bốn bài của bản cũ: 03.6 (5.2.2), 03.7 (5.1.1), 03.8 (5.1.2), 03.9 (5.2.1); 12 trang (trang tiêu đề + đề, gợi ý, lời giải cho mỗi bài). Ghi số bài, mục, trang trong storyboard và ghi chú diễn giả. Hình H14: Hình 5.7 vẽ lại (`do-thi-bai-tap-5-7.svg` có sẵn).

## 12. Câu hỏi mở (gửi điều phối viên; mỗi câu kèm phương án đề xuất)

- **Q1. Thuật toán chính của bài toán 1.** (A, đề xuất) phép lặp lũy thừa không dịch chuyển là thuật toán chính; bù nút cụt và bước dịch chuyển là hai cải tiến (mạch 3), Định lý co nằm ở đánh giá cải tiến 2. Lý do: thứ tự MMDS §5.1.2→5.1.4→5.1.5 và SL-MMDS tr.25→43→47; giới hạn có số ở mỗi bước; listing cải tiến chỉ thay hàm con. (B) theo gợi ý ban đầu: thuật toán chính là `PAGERANK` có dịch chuyển; nút cụt, bẫy là tính chất (bước 4); mạch cải tiến của bài toán 1 chỉ còn ngưỡng dừng theo Hệ quả và cách loại nút cụt — mạch đó mỏng và không có giới hạn có số mở nó. Chọn A, trừ khi tác giả đã muốn B.
- **Q2. Thuật ngữ teleport.** (A, đề xuất) "bước dịch chuyển", "phân phối dịch chuyển", như ghi chú Bài 04 hiện tại; ghi "bước nhảy" của bản cũ ở bảng thuật ngữ đã thay. (B) giữ "bước nhảy" và sửa Bài 04. A ít sửa hơn.
- **Q3. Chi phí một máy của SL-MMDS tr.54–59** ($2\lvert r\rvert+\lvert M\rvert$, $k\lvert M\rvert+(k+1)\lvert r\rvert$, $\lvert M\rvert(1+\varepsilon)+(k+1)\lvert r\rvert$). Quyết định Q4 cũ (2026-11-11) đã bỏ. (A, đề xuất) một câu có nguồn trong Nhận xét 03.30 (đọc ma trận một lần, véc-tơ $k$ lần, MMDS tr.194) và công thức ở ghi chú diễn giả; không thêm mệnh đề. (B) thêm một mệnh đề chi phí một máy (≈ 300 từ, 1 trang chiếu).
- **Q4. Mục tiêu M5 không có bài MMDS.** (A, đề xuất) phủ bằng câu tự kiểm tra Mục 3 và một câu hỏi ở Tổng kết; giữ BT-DSFA-1 (không bài tự dựng). (B) giữ Bài tập 03.2 tự dựng cũ (ngưỡng trên hai trang) như ngoại lệ ghi log.
- **Q5. Quy ước đếm $H$.** (A, đề xuất) `MAP-LIÊN-KẾT` phát cặp khởi tạo và Combine gộp chúng: $H$ = 144 → 96 → 48 trên bốn trang. (B) giữ quy ước cũ (cặp khởi tạo ngoài Combine, 144 → 132). A cho chuỗi cải tiến số rõ hơn và mã giả gọn hơn.
- **Q6. Số hiệu Bài 02.** Bài 02 dựng lại song song. (A, đề xuất) người soạn Bài 03 viết với dấu [B02 cũ] và thay bằng số mới trong một lượt cuối, sau khi ghi chú Bài 02 mới được duyệt và trước khi đẩy Bài 03; điều phối viên gửi bảng số cũ → mới của Bài 02. (B) Bài 03 chờ Bài 02 xong mới bắt đầu soạn.
- **Q7. Tham chiếu của Bài 04 tới số cũ của Bài 03.** (A, đề xuất) chấp nhận lệch tạm thời giữa lúc đẩy Bài 03 và lúc dựng lại Bài 04 (cùng đợt), ghi `review-log.md`; chuyển bảng 7.2 cho người lập kế hoạch Bài 04. (B) sửa ngay các số hiệu trong ghi chú Bài 04 đang công khai (lượt sửa nhỏ, chỉ số hiệu) khi đẩy Bài 03.
- **Q8. Giả định bộ nhớ một tác vụ.** (A, đề xuất) $B_{\max}=4\cdot10^9$ byte, $B_{\text{buf}}=10^8$, ghi rõ "giả định" trên trang và trong Tình huống 03.1 (cho $k=5$). (B) để $k$ dạng chữ, không chọn số.

## 13. Hình SVG (NT29, NT30; nhãn ≤ 5 âm tiết, đo phông thật — bài học Bài 13)

Bộ sinh hình: `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-03/`; hình có sẵn trong `2627-1/img/lec-03/` dùng lại khi đúng số mới, sửa nhãn khi đổi thuật ngữ ("nhảy" → "dịch chuyển").

| # | Hình | Dùng ở | Có sẵn |
|---|---|---|---|
| H1 | đồ thị bốn trang, bậc ra trên nút | 1.1; mạch 1 | `graph-pages.svg` |
| H2 | đếm liên kết vào và cụm thao túng | 1.1; mạch 1 | `graph-inlinks.svg` (sửa) |
| H3 | thang byte: ma trận đặc, danh sách liên kết ra, hai véc-tơ (thang log) | 1.3; mạch 1 | `intro-scale.svg`, `large-problem.svg` (sửa số) |
| H4 | một vòng chia điểm trên cạnh | 1.2, 2.1 | `graph-distribute.svg`, `model-one-round.svg` |
| H5 | trạng thái $r^t$ qua ba vòng (cột theo vòng, phần thay đổi tô đậm) | 2.1; mạch 2 | mới |
| H6 | ba phản ví dụ: C cụt (rò), bẫy C (hút), đường ba trang (dao động) | 2.3; mạch 2 | `nut-cut-va-bay-nhen.svg` + phần mới cho đồ thị đường |
| H7 | phép bù nút cụt: điểm của C chia đều | 3.1; mạch 3 | `model-dead-redistribute.svg` |
| H8 | bước dịch chuyển: hai nhánh $\beta$ và $1-\beta$ | 3.2; mạch 3 | `model-teleport.svg` |
| H9 | co theo $\ell_1$: khoảng cách giảm theo $\beta^t$ | 3.3; mạch 3 | `visual-contraction.svg` |
| H10 | danh sách liên kết ra của bốn trang (bảng nguồn, bậc, đích) | 4.1; mạch 4 | mới (hoặc bảng HTML) |
| H11 | một vòng MapReduce hai tác vụ: cặp phát ra, nhóm theo khóa, Reduce | 4.2; mạch 4 | `luong-pagerank-mapreduce.svg`, `rlarge-round-pipeline.svg` (sửa theo quy ước $H$ mới) |
| H12 | lưới $k^2$ khối, đoạn $r_J$ vào, đoạn đích ra | 5.1; mạch 5 | `rlarge-blocks-grid.svg`, `four-blocks-data.svg` |
| H13 | hàng khối: một tác vụ quét $r_1..r_k$, giữ $z_I$ | 5.2; mạch 5 | mới |
| H14 | Hình 5.7 (bài tập) | recitation | `do-thi-bai-tap-5-7.svg` |

Hình không còn dùng (`cost-*.svg`, `practice-flow.svg`, `summary-question.svg`, `note-cau-truc-chuong-03.svg` …): người soạn kiểm tham chiếu rồi đề xuất xóa trong commit của deck.

## 14. Rủi ro

| # | Rủi ro | Cách xử lý |
|---|---|---|
| R1 | deck sát trần 72 | storyboard đếm trước; cắt theo thứ tự ở mục 4.3 |
| R2 | ghi chú vượt 16 000 từ (mục 3 nhiều chứng minh) | ngân sách mục 7.1; `note_checks.py` sau mỗi mục; đẩy phần dư vào đọc thêm, không cắt chứng minh |
| R3 | số hiệu Bài 02 đổi | dấu [B02 cũ], Q6 |
| R4 | Bài 04 dẫn số cũ | bảng 7.2, Q7 |
| R5 | Bài 04 dùng $\ell$ cho số cạnh, Bài 03 dùng $m$ | ghi cho người lập kế hoạch Bài 04; Bài 03 giữ $m$ như MMDS và Bài 02 |
| R6 | đổi quy ước $H$ làm lệch số cũ (132) | Q5; mọi số mới trong `check_practice.py` |
| R7 | viết "nhanh hơn" từ cận trên (86 vòng) | ghi rõ "đủ theo cận"; so với số vòng chạy thật (mục 9.2) |
| R8 | chép phát biểu hội tụ thiếu điều kiện của MMDS | mục 8.2 a; vai rà toán kiểm |
| R9 | nguồn ứng dụng chưa kiểm (Brin–Page, Pregel) | người soạn mở bản PDF hoặc bỏ dòng; không nêu số hiệu năng |
| R10 | $B_{\max}$ là giả định, bị đọc như số đo | nhãn "giả định" (Q8) |
| R11 | nhãn hình tràn ở 390 px (bài học Bài 13) | đo phông thật khi sinh hình |
| R12 | một phiên khác đang sửa Bài 12–13 | không chạm tệp Bài 12, 13, `lecture-course.css`, `index.html`, `NGUYEN-TAC-*.md` |
| R13 | fragment dùng ngoài chạy tay và Tổng kết | NT-DSFA-16 c: chỉ chạy tay (mạch 2, 4) và câu hỏi tự kiểm tra |
| R14 | trộn "lặp thô", "bước nhảy" của bản cũ vào bản mới | tìm và thay toàn văn trước khi rà soát |

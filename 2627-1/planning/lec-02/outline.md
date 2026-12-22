# Bài 02: Mô hình tính toán MapReduce — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 02 (bản cũ, gồm lịch sử dựng deck 2026-09 → 2026-11, còn trong git). Ghi chú cũ `materials/lec-02/lecture-note.md` (29 186 chữ), `exercises.md`, deck `lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` và `storyboard.md` cũ là nguồn nội dung đã qua rà soát 2026-11, được dùng lại theo bảng ánh xạ ở mục 7.
>
> Căn cứ: yêu cầu người dùng 2026-12-23 (NT-DSFA-16); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-16, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md` BT1–BT13; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `AGENTS.md` mục "Tham số trang chiếu của học phần"; `sources/source.md` (Bài 2: "Mô tả mô hình MapReduce, thiết kế các bước map/reduce và phân tích chi phí truyền thông ở mức nguồn yêu cầu"; "tách nền tảng tính toán phân tán khỏi PageRank để dùng lại ở các bài sau"); `sources/reference-slides/README.md` hàng 2; mẫu tổ chức `planning/lec-13/outline.md`; các quyết định cũ còn hiệu lực trong `planning/lec-02/review-log.md` (mục 6 của tệp này).
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2 gộp). Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), tệp `sources/textbooks/mmds-3e-ch02-mapreduce.pdf`; "tr. X" là trang in, trang PDF = X − 19 (đã kiểm: PDF 3 = tr. 22, PDF 13 = tr. 32). **SlMMDS** = trang chiếu Chương 2 của các tác giả MMDS, `sources/reference-slides/mmds/ch02-mapreduce.pdf` (48 trang). **CS246** = Stanford CS246 `01-intro.pdf` (70 trang). **DG04** = Dean, Ghemawat, "MapReduce: Simplified Data Processing on Large Clusters", OSDI 2004, bản PDF của Google Research (`https://static.googleusercontent.com/media/research.google.com/en//archive/mapreduce-osdi04.pdf`, 13 trang; trang ghi ở chân trang "To appear in OSDI 2004 · k"). Mọi con số trong tệp đã tính lại (đánh dấu [tính lại ✓]) bằng Python trong `scratchpad/lec02/plan/`; người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16).

## 0. Tóm tắt quyết định

- **Ba bài toán** (NT-DSFA-16 d: ba bài toán thì ba cặp mạch, tổng tám mạch kể cả mở đầu và Tổng kết):
  1. **Gộp theo khóa trên dữ liệu chia cho nhiều máy**, đại diện là **đếm từ**: tính, cho mỗi từ, số lần xuất hiện trong một kho văn bản nằm trên nhiều máy.
  2. **Nhân ma trận–véc-tơ** $y=Av$ khi các bản ghi $(i,j,a_{ij})$ của $A$ nằm trên nhiều máy.
  3. **Nhân hai ma trận** $AB$ khi cả hai ma trận nằm trên nhiều máy.

  Lý do chọn ba bài toán này: đó là ba nhóm thuật toán MMDS Chương 2 trình bày đủ (§2.2 đếm từ; §2.3.1–2.3.2 ma trận–véc-tơ; §2.3.9–2.3.10 và §2.6.7 nhân ma trận), ba nhóm cùng dùng một quy tắc thiết kế ("khóa là thành phần của đầu ra mà các đóng góp phải gặp nhau") nhưng ở ba mức nhân bản đầu vào khác nhau (mỗi bản ghi phát một cặp; véc-tơ được đọc lại ở mỗi tác vụ; mỗi phần tử phát $N$ cặp). Bài toán 3 cho phần "phân tích chi phí truyền thông" của chuẩn đầu ra trong `source.md` một đối tượng có công thức đóng (tỷ lệ nhân bản, kích thước reducer, MMDS §2.6) thay vì chỉ một phép cộng $I+H$. Bài toán 2 là nền mà Bài 03 dùng lại cho PageRank (`sources/source.md`: "dùng lại MapReduce từ buổi 2"). Phép toán quan hệ (§2.3.3–2.3.8, §2.5.3) không vào bài: giữ quyết định 2026-09 và 2026-11-11 ("Không đưa đại số quan hệ/CSDL vào bài"; "Bỏ 2.3.3, 2.3.4"), vì GC-DSFA-1 không mặc định sinh viên đã học cơ sở dữ liệu và phép kết nối được định nghĩa ở Bài 13.

- **Thuật toán chính** (vòng đầy đủ bước 5–8):
  - Bài toán 1: **công việc MapReduce cho đếm từ** (Map phát $(w,1)$ → phân phối theo $h$ và nhóm theo khóa → Reduce cộng). Lý do: là thuật toán mẫu của MMDS §2.2 (Ví dụ 2.1–2.2), của DG04 §2.1 và của tài liệu Hadoop (WordCount v1.0); thủ tục khung CÔNG-VIỆC-MAPREDUCE dựng ở đây được bài toán 2 và 3 gọi lại; có định lý tính đúng chứng minh đầy đủ và phép đếm chi phí truyền thông.
  - Bài toán 2: **nhân ma trận–véc-tơ với khóa theo chỉ số hàng**, véc-tơ $v$ nạp một lần vào bộ nhớ mỗi tác vụ Map (MMDS §2.3.1). Lý do: thuật toán duy nhất của sách cho trường hợp $v$ vừa bộ nhớ; tính đúng suy từ tính đúng của bài toán 1.
  - Bài toán 3: **nhân hai ma trận bằng một công việc với khóa theo ô kết quả $(i,k)$** (MMDS §2.3.10). Lý do: cùng quy tắc chọn khóa với hai bài toán trước (khóa là thành phần của đầu ra), một công việc nên đi được vòng đầy đủ, và là điểm cực của họ thuật toán một công việc (MMDS Ví dụ 2.17: tỷ lệ nhân bản lớn nhất $N$, kích thước reducer nhỏ nhất $2N$) từ đó hai cải tiến đi ra. Thuật toán hai công việc của §2.3.9 không chọn làm chính vì MMDS §2.6.7 trình bày nó như một cải tiến về truyền thông, dạng khối vuông.

- **Chuỗi cải tiến** (bước 9; mỗi cải tiến vòng rút gọn: ý tưởng, mã giả, ví dụ chạy tay hoặc ví dụ chi phí, độ phức tạp; giới hạn có số của bước trước mở bước sau):
  - Bài toán 1 (Mục 3): công việc đếm từ gửi một cặp cho mỗi lần xuất hiện, $H=\sum_i\ell_i$ (hai văn bản: 5 cặp; trên kho web mỗi tác vụ Map phát "hàng trăm hoặc hàng nghìn" cặp (the, 1), DG04 §4.3, tr. 6) → **gộp cục bộ bằng hàm Combine** (5 → 4 cặp) → Combine dùng thẳng hàm Reduce của trung bình cộng cho kết quả sai ($6\ne5$ trên dãy 2, 4, 9) → **trạng thái tổng–số lượng và hàm hoàn tất** (Reduce $=\phi(\bigoplus L)$).
  - Bài toán 2 (Mục 5): mỗi tác vụ Map giữ cả $v$ trong bộ nhớ; với $N\approx10^{12}$ (MMDS tr. 31) và giả sử 8 byte mỗi thành phần, $v$ chiếm 8 TB → **chia dải dọc** (MMDS §2.3.2, Hình 2.4): mỗi tác vụ chỉ giữ đoạn $N/\beta$ của $v$; giả sử bộ nhớ 64 GB thì $\beta\ge125$ [tính lại ✓].
  - Bài toán 3 (Mục 7): thuật toán một công việc nhân bản mỗi phần tử $N$ lần, $H=2N^3$ ($N=1000$: $2\cdot10^9$ cặp so với $2\cdot10^6$ phần tử đầu vào) → **nhóm hàng và nhóm cột** (một công việc, $g$ nhóm; MMDS §2.6.7, Hình 2.11): $\rho=g$, $q=2N^2/g$, $H=4N^4/q$; $N=1000$, $q=2\cdot10^4$: $H=2\cdot10^8$ → **hai công việc với khối vuông** (MMDS §2.3.9 tổng quát hóa ở §2.6.7, Hình 2.12): $H=3\sqrt2N^3/\sqrt q$; cùng $q=2\cdot10^4$: $3\cdot10^7$ [tính lại ✓].

- **Thuật toán phụ** (vòng rút gọn): CHẠY-MAP-CÓ-COMBINE (thay CHẠY-MAP); thuật toán trung bình cộng; chia dải; nhóm hàng–nhóm cột; hai công việc với khối vuông. Cận dưới $\rho\ge2N^2/q$ cho mọi thuật toán nhân ma trận một công việc: phát biểu có dẫn nguồn (MMDS §2.6.7, tr. 70–71) kèm ba ý của chứng minh, không chứng minh đầy đủ (GC22, GC25); phép biến đổi đại số cuối là Bài tập 02.6 (MMDS Bài 2.6.2(b)).

- **Ví dụ xuyên suốt** (giữ ví dụ cũ, VP-DSFA-6, gọi bằng tên đối tượng):
  - "kho web" (hơn 20 tỷ trang, khoảng 20 KB mỗi trang, đọc 30–35 MB/s; SlMMDS tr. 4): 400 TB, khoảng 132 ngày trên một máy [tính lại ✓].
  - "hai văn bản" $d_1=$ "mèo chó mèo", $d_2=$ "chó chim": 5 cặp Map, 4 cặp sau Combine, 3 cặp đầu ra.
  - "dãy 2, 4, 9" (trung bình 5; chia sớm cho 6).
  - "ma trận $4\times4$" $A$ của ví dụ cũ, $v=(1,2,3,4)$, $y=(9,8,9,11)$, bốn khối con $2\times2$.
  - mới: "hai ma trận $2\times2$" $A=\begin{psmallmatrix}1&2\\3&4\end{psmallmatrix}$, $B=\begin{psmallmatrix}5&6\\7&8\end{psmallmatrix}$, $AB=\begin{psmallmatrix}19&22\\43&50\end{psmallmatrix}$ [tính lại ✓]; ví dụ chi phí $N=4$ và $N=1000$.
- **Thực hành Hadoop với Docker Compose** (Mục 5 cũ, 1 341 chữ, và phần thực hành của deck cũ): **giữ dưới dạng cài đặt và gói thực hành**, không còn là mục hay mạch riêng. Lý do: NT-DSFA-14 bước 7 đặt cài đặt trong mạch của thuật toán và cấm đoạn mã trên trang chiếu; NT-DSFA-16 (e) yêu cầu gói `materials/lec-02/code/` bằng Python. Cụ thể: (i) ghi chú Mục 2.3 có các hàm Python mô phỏng một công việc (khối ```` ```python fold ````) và một khối `::: remark Nhận xét 02.12 (Trong thực hành)` giới thiệu Hadoop Streaming, `mapper.py`, `reducer.py` (hai khối mã ngắn, tính riêng khỏi độ dài) và hai bộ đếm Map output records = 5, Reduce output records = 3; (ii) bộ đếm Combine output records = 4 vào Nhận xét (Trong thực hành) của Mục 3; (iii) các lệnh Docker Compose chỉ còn trong `examples/lec-02/hadoop-compose/README.md` (không đổi bộ mã, đã kiểm runtime 2026-09), ghi chú dẫn một liên kết; (iv) deck: một trang "Thực hành" trong mạch 2 (điểm cần lưu ý, bảng ba bộ đếm, không mã); (v) `exercises.md` có `## Thực hành` gồm nhiệm vụ chạy gói Python, tùy chọn chạy cụm Hadoop (BT-DSFA-9).
- **Hệ thống thực thi** (phần đọc thêm cũ, 4 766 chữ): rút còn khoảng 800 chữ trong `## Đọc thêm: Hệ thống thực thi và phục hồi khi máy hỏng` (gập, GC-DSFA-15), không khối đánh số mới; không vào deck.
- **Chi phí** (Mục 4 cũ, 5 085 chữ): chia vào phần đánh giá của từng thuật toán (GC-DSFA-16): định nghĩa chi phí truyền thông tổng quát ở Mục 1.1 (là "giới hạn tài nguyên" của cả ba bài toán); $C=I+H$, thời gian pha, mức tăng tốc ở Mục 2.4; $H$ có Combine ở Mục 3; $I$ của nhân ma trận–véc-tơ và chia dải ở Mục 4–5; $\rho$, $q$ ở Mục 6–7. Bỏ mô hình băng thông–độ trễ $\lambda+Q/B$ và cận $Q/B$ (Mục 4.4 cũ): nguồn bổ sung của nó (Cornell CS5220) đã bị loại ngày 2026-11-11, không có trong `sources/`, và không gắn mục tiêu nào (R3).
- **Độ dài ghi chú**: phần chữ khoảng 15 500 từ `wc -w` (nhắm 12 000–16 000, trần 20 000); khối mã khoảng 220 dòng, tính riêng (mục 10).
- **Trang chiếu**: khoảng 69 trang giảng (trần 72) và 10 trang recitation (trần 14), tám mạch (mục 4.3).
- **Tên bài**: giữ "Mô hình tính toán MapReduce" (tiêu đề ghi chú cũ và bìa deck cũ); tên tệp deck, ghi chú, bài tập giữ (NT-DSFA-16 g); `index.html` không đổi tên hiển thị.

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

### 1.1 Tên bài (dòng đi vào ghi chú)

- Tiêu đề cấp một: `# Bài 02 — Mô hình tính toán MapReduce`. "MapReduce" là tên riêng của mô hình và của khung phần mềm (DG04; MMDS Chương 2), giữ theo VP-DSFA-10 (mục 5); phần còn lại tiếng Việt. `source.md` ghi "MapReduce và ngăn xếp xử lý dữ liệu lớn"; không dùng vì "ngăn xếp" (software stack) dễ lẫn với cấu trúc ngăn xếp mà sinh viên năm hai đã học, và tên tệp deck vẫn giữ chữ đó.

### 1.2 Câu hỏi trung tâm (một câu, một ý, chỉ từ sinh viên có trước bài, VP25; `no-ai-slop` Edit)

> Khi dữ liệu nằm rải trên hàng nghìn máy, làm thế nào tính đúng các tổng theo từng từ hay từng ô của một tích ma trận mà chuyển ít dữ liệu giữa các máy nhất?

Phương án ngắn cho trang "Vấn đề trung tâm" của deck (NT11, storyboard chốt): "Tính tổng theo từng từ, từng ô của tích ma trận trên nhiều máy: phải chuyển bao nhiêu dữ liệu?". Số liệu (400 TB, 132 ngày) vào đoạn mở Mục 1, không vào câu hỏi. "Khóa", "Map", "Reduce" là từ mới của bài nên câu hỏi không dùng.

### 1.3 Đối tượng chính của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu)

- cụm máy và hệ thống tệp phân tán, nơi dữ liệu được chia khối và nhân bản;
- công việc MapReduce: hàm Map phát cặp khóa–giá trị, hệ thống nhóm các cặp theo khóa, hàm Reduce gộp từng nhóm;
- gộp cục bộ bằng hàm Combine và trạng thái gộp như cặp tổng–số lượng;
- nhân ma trận với véc-tơ theo hàng, và chia dải khi véc-tơ không vừa bộ nhớ;
- nhân hai ma trận: một công việc, nhóm hàng–nhóm cột, hai công việc, so bằng tỷ lệ nhân bản và kích thước reducer.

## 2. Ba bài toán (bước 1–4)

Giới hạn tài nguyên chung (Mục 1.1 của ghi chú, Định nghĩa 02.1, 02.2): dữ liệu nằm trên một cụm máy, không máy nào giữ được toàn bộ; đại lượng đánh giá chính là **chi phí truyền thông** (tổng kích thước đầu vào của mọi tác vụ, MMDS §2.5.1, tr. 53–54), cùng **thời gian thực** (wall-clock, MMDS §2.5.2, tr. 55–56) và bộ nhớ của mỗi tác vụ. Ba lý do MMDS nêu để đếm truyền thông (tr. 54) đi vào ghi chú dưới dạng danh sách ba dòng.

### 2.1 Bài toán 1: gộp theo khóa — đếm từ

- **Bài toán** (Định nghĩa 02.3, giữ Định nghĩa 02.5 cũ): đầu vào $n\ge0$ văn bản đã tách từ $d_i=(w_{i1},\ldots,w_{i\ell_i})$ nằm trên nhiều máy; đầu ra đúng một cặp $(w,c(w))$ cho mỗi từ $w\in\mathcal W$, với $c(w)=\sum_ic_i(w)$, không quy định thứ tự; giới hạn: kho lớn hơn đĩa của một máy, chi phí truyền thông và thời gian thực.
- **Ví dụ** (bước 2): "hai văn bản" cho (mèo, 2), (chó, 2), (chim, 1) (VD 02.2); kho web: $2\cdot10^{10}\cdot2\cdot10^4=4\cdot10^{14}$ byte; một máy đọc ở 35 MB/s mất $1{,}14\cdot10^7$ giây, khoảng 132 ngày (154 ngày ở 30 MB/s); 1000 máy đọc song song phần của mình mất khoảng $3{,}2$ giờ (VD 02.1) [tính lại ✓]. Cách làm trên một máy: `words(doc.txt) | sort | uniq -c` (SlMMDS tr. 13), dẫn tới ý tưởng ở Mục 2.
- **Ứng dụng thực tế** (bước 3; bảng U1, mục 2.4 dưới đây).
- **Tính chất** (bước 4, Mục 2.1 của ghi chú):
  - $c(w)$ là tổng các đóng góp $c_i(w)$, và các đóng góp của một từ nằm ở nhiều máy: không máy nào tự tính được $c(\text{chó})=2$ trên hai văn bản;
  - phép cộng kết hợp và giao hoán, nên tính tổng bộ phận ở từng máy rồi gộp cho cùng kết quả, miễn mỗi phần tử góp đúng một lần (Bổ đề 02.7, chứng minh đầy đủ; giữ Bổ đề 02.2 cũ);
  - các tổng của hai từ khác nhau không phụ thuộc nhau, nên có thể tính trên hai máy khác nhau.

### 2.2 Bài toán 2: nhân ma trận–véc-tơ

- **Bài toán** (Định nghĩa 02.4, giữ Định nghĩa 02.17 cũ, đổi cấp $q$ thành $N$, mục 6.3): đầu vào ma trận $A\in\mathbb R^{N\times N}$ lưu thành $n$ bản ghi $(i,j,a_{ij})$, mỗi tọa độ nhiều nhất một bản ghi; véc-tơ $v\in\mathbb R^N$; đầu ra $N$ cặp $(i,y_i)$, $y_i=\sum_ja_{ij}v_j$ (MMDS §2.3.1, tr. 31). Ghi chú cũ đòi đủ $N^2$ bản ghi kể cả số 0; dựng lại cho phép ma trận thưa (chỉ lưu phần tử khác 0) và nêu quy ước hàng vắng mặt cho $y_i=0$ ngay trong định nghĩa, vì ứng dụng thật (PageRank, MMDS chú thích 3) là ma trận thưa và Bài 03 dùng đúng dạng đó (Nhận xét 03.20 cũ). Giới hạn: như bài toán 1, thêm bộ nhớ của mỗi tác vụ Map.
- **Ví dụ** (bước 2): "ma trận $4\times4$" (VD 02.3): $A$ hàng 1: $1,2,0,1$; hàng 2: $0,1,2,0$; hàng 3: $2,0,1,1$; hàng 4: $1,1,0,2$; $v=(1,2,3,4)$; $y=(9,8,9,11)$ [tính lại ✓]. Quy mô: $N$ cỡ $10^{12}$, trung bình 10–15 phần tử khác 0 mỗi hàng; ma trận đặc cạnh $10^{12}$ có $10^{24}$ phần tử, không lưu được (MMDS tr. 31, chú thích 3).
- **Ứng dụng** (bảng U2).
- **Tính chất** (Mục 4.1 của ghi chú): $y_i$ là tổng theo hàng $i$, nên là một phép gộp theo khóa $i$ của bài toán 1 (Bổ đề 02.7 áp được); mỗi số hạng $a_{ij}v_j$ cần đúng một thành phần $v_j$; mọi bản ghi cùng dùng một véc-tơ $v$, nên một tác vụ đọc $v$ một lần là đủ cho mọi bản ghi của nó (MMDS tr. 31). Không có khối kết quả mới ở bước 4.

### 2.3 Bài toán 3: nhân hai ma trận

- **Bài toán** (Định nghĩa 02.5, mới): đầu vào $A,B\in\mathbb R^{N\times N}$ lưu thành bản ghi $(i,j,a_{ij})$ và $(j,k,b_{jk})$; đầu ra $N^2$ cặp $((i,k),(AB)_{ik})$, $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ (MMDS §2.3.9, tr. 38). MMDS viết $M$, $N$, $P=MN$; ghi chú dùng $A$, $B$ vì $m$ là số tác vụ Map, $N$ là cấp ma trận, $P$ là số máy (mục 6.3). Bài toán xét ma trận đặc vuông như MMDS §2.6.7 để các công thức chi phí có dạng đóng; ma trận chữ nhật và thưa chỉ nêu một câu. Giới hạn: như bài toán 1, thêm **kích thước reducer** (số giá trị một reducer nhận, vừa bộ nhớ một máy).
- **Ví dụ** (bước 2): "hai ma trận $2\times2$" (VD 02.4): $(AB)_{11}=1\cdot5+2\cdot7=19$, $(AB)_{12}=1\cdot6+2\cdot8=22$, $(AB)_{21}=3\cdot5+4\cdot7=43$, $(AB)_{22}=3\cdot6+4\cdot8=50$ [tính lại ✓]. Câu nêu đặc điểm: phần tử $a_{11}=1$ có mặt trong hai ô $(AB)_{11}$, $(AB)_{12}$, khác bài toán 2 nơi mỗi bản ghi góp vào đúng một thành phần.
- **Ứng dụng** (bảng U3).
- **Tính chất** (Mục 6.1 của ghi chú): mỗi $a_{ij}$ góp vào $N$ ô của hàng $i$, mỗi $b_{jk}$ góp vào $N$ ô của cột $k$; một reducer tính được ô $(i,k)$ chỉ khi nhận đủ hàng $i$ của $A$ và cột $k$ của $B$ (MMDS tr. 71, ý (1) của cận dưới); **Định nghĩa 02.33** (Kích thước reducer $q$, tỷ lệ nhân bản $\rho$; MMDS §2.6.1, tr. 61): $q$ là cận trên số giá trị trong danh sách của một khóa, $\rho$ là số cặp mọi tác vụ Map phát chia cho số phần tử đầu vào. Ví dụ và phi ví dụ của khái niệm trọng tâm K4 ở mục 3.2.

### 2.4 Ứng dụng thực tế (bước 3; bảng `hệ thống | vai trò của thuật toán | nguồn`)

Nguồn trang web đã được tác tử lập kế hoạch đọc ngày 2026-12-23 (WebFetch; câu trích ghi trong cột "Đã kiểm"). Không số liệu hiệu năng. Trong ghi chú, U1–U3 là đoạn ứng dụng của Mục 1.2–1.4 (dạng danh sách ngắn hoặc bảng ≤ 4 hàng), U4–U6 rải vào khối "Trong thực hành" của mục tương ứng (mỗi mục `##` tối đa một, GC14). Trích dẫn tại chỗ theo GC25 (kết quả, số liệu của nguồn).

**U1. Bài toán 1: gộp theo khóa, đếm từ**

| Hệ thống / ứng dụng | Vai trò của thuật toán | Nguồn | Đã kiểm |
|---|---|---|---|
| Google, thống kê nhật ký truy cập | Map đọc nhật ký yêu cầu trang, phát (URL, 1); Reduce cộng theo URL: đếm tần suất truy cập mỗi URL | DG04 §2.3, tr. 2 ("Count of URL Access Frequency") | ✓ |
| Google, lập chỉ mục tìm kiếm web | Map phát (từ, mã tài liệu), Reduce gom danh sách mã tài liệu của mỗi từ (chỉ mục đảo); hệ thống lập chỉ mục cho tìm kiếm web được viết lại thành chuỗi 5–10 công việc MapReduce trên hơn 20 TB tài liệu | DG04 §2.3 tr. 3 ("Inverted Index"); §6.1 tr. 10 | ✓ |
| Apache Hadoop MapReduce | WordCount là ví dụ đầu tiên của tài liệu chính thức; bộ phân hoạch mặc định `HashPartitioner` băm khóa để chọn tác vụ Reduce; tác vụ Reduce có ba pha shuffle, sort, reduce | `https://hadoop.apache.org/docs/current/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html`, mục "Example: WordCount v1.0", "Partitioner", "Reducer" | ✓ |
| Apache Spark | `reduceByKey` đếm số lần mỗi dòng xuất hiện trong tệp; shuffle gom mọi giá trị cùng khóa từ mọi phân vùng | `https://spark.apache.org/docs/latest/rdd-programming-guide.html`, mục "Working with Key-Value Pairs", "Shuffle operations" | ✓ |
| Thu thập web, dịch máy thống kê | tổng kích thước trang theo máy chủ; đếm mọi dãy năm từ | SlMMDS tr. 34–35; CS246 tr. 62–63 | tình huống TH 02.1, 02.2 |

**U2. Bài toán 2: nhân ma trận–véc-tơ**

| Hệ thống / ứng dụng | Vai trò | Nguồn | Đã kiểm |
|---|---|---|---|
| Google, xếp hạng trang PageRank | bản cài đặt MapReduce đầu tiên của Google được tạo để thực hiện các phép nhân ma trận–véc-tơ rất lớn của PageRank; ma trận cấp cỡ $10^{12}$, 10–15 phần tử khác 0 mỗi hàng | MMDS §2.3, tr. 31; chú thích 3 | ✓ (sách) |
| Apache Spark MLlib | `CoordinateMatrix` lưu ma trận phân tán thành các bộ $(i,j,\text{giá trị})$, đúng dạng bản ghi của Định nghĩa 02.4 | `https://spark.apache.org/docs/latest/mllib-data-types.html`, mục "CoordinateMatrix" | ✓ |

**U3. Bài toán 3: nhân hai ma trận**

| Hệ thống / ứng dụng | Vai trò | Nguồn | Đã kiểm |
|---|---|---|---|
| Apache Spark MLlib | `BlockMatrix` lưu ma trận phân tán thành các khối $((i,j),\text{ma trận con})$ và có phép `multiply` với một `BlockMatrix` khác: nhân hai ma trận phân tán theo khối | trang mllib-data-types như trên, mục "BlockMatrix" | ✓ (không nêu cách Spark chia công việc bên trong) |
| Ma trận thưa lớn | ma trận lưu thành bộ ba $(i,j,v)$, bỏ phần tử 0; dạng lưu này hợp với ma trận lớn | MMDS §2.3.9, tr. 38 | ✓ (sách) |

**U4. Combine và trạng thái gộp** (Nhận xét (Trong thực hành) của Mục 3)

| Hệ thống | Vai trò | Nguồn | Đã kiểm |
|---|---|---|---|
| Google MapReduce | hàm Combine gộp một phần dữ liệu trên máy chạy tác vụ Map trước khi gửi qua mạng; thường cùng mã với Reduce; tần suất từ theo luật Zipf nên mỗi tác vụ Map phát hàng trăm hoặc hàng nghìn cặp (the, 1) | DG04 §4.3, tr. 6 | ✓ |
| Apache Hadoop | WordCount khai báo combiner (cùng lớp với Reducer), đầu ra của mỗi tác vụ Map đi qua combiner để gộp cục bộ | MapReduce Tutorial, "Walk-through" của WordCount v1.0 | ✓ |
| Apache Spark | với gộp theo khóa như tổng hay trung bình, tài liệu khuyên dùng `reduceByKey` hoặc `aggregateByKey` thay cho `groupByKey`; hai phép này dựng cấu trúc gộp ở phía map | RDD Programming Guide, bảng Transformations (`groupByKey`, ghi chú) và "Performance Impact" | ✓ |

**U5. Hadoop Streaming** (Nhận xét (Trong thực hành) của Mục 2): Map và Reduce viết bằng chương trình đọc đầu vào chuẩn, in đầu ra chuẩn; Hadoop sắp các dòng cùng khóa liền nhau trước Reduce. Nguồn: `https://hadoop.apache.org/docs/r3.4.2/hadoop-streaming/HadoopStreaming.html` (đã dùng 2026-11; giữ); bộ mã `examples/lec-02/hadoop-compose/`.

**U6. Chia dải, nhóm, khối**: không có tài liệu chính thức của hệ thống nào nêu dùng chia dải dọc; chỉ dẫn MMDS §2.3.2 và §2.6.7. Hàng `BlockMatrix` của U3 là ứng dụng thực của ý chia khối (ghi chú không khẳng định Spark dùng thuật toán khối vuông của Mục 7).

## 3. Thuật toán (bước 5–9): vai, ý tưởng, hàm con, chạy tay, bất biến, kết quả, chi phí

### 3.1 Bảng thuật toán và giới hạn nối các bước

| Bài toán | Thuật toán | Vai | Giới hạn mở bước sau (có số) |
|---|---|---|---|
| 1 | gom cả kho về một máy, `words \| sort \| uniq -c` | cách làm thô, Mục 1.2 | kho web 400 TB: khoảng 132 ngày chỉ để đọc trên một máy [tính lại ✓] |
| 1 | công việc MapReduce cho đếm từ (Thuật toán 02.11) | chính, vòng đầy đủ | mỗi lần xuất hiện một cặp: $H=\sum_i\ell_i$; hai văn bản 5 cặp, 80 byte nếu giả sử 16 byte mỗi cặp; DG04 §4.3: hàng nghìn cặp (the, 1) mỗi tác vụ Map |
| 1 | Combine (Thuật toán 02.20) | cải tiến 1, vòng rút gọn | $H$ còn $\sum_j\lvert\mathcal W(X_j)\rvert$: 4 cặp, 64 byte; nhưng Combine chỉ đúng khi Reduce có dạng gộp kết hợp, giao hoán: trung bình 2, 4, 9 chia sớm cho 6 thay cho 5 |
| 1 | trạng thái tổng–số lượng (Thuật toán 02.24) | cải tiến 2, vòng rút gọn | (kết mục 3) mọi thiết kế đến đây cho mỗi bản ghi góp vào đúng một khóa |
| 2 | nhân ma trận–véc-tơ, khóa hàng (Thuật toán 02.27) | chính, vòng đầy đủ | mỗi tác vụ Map giữ cả $v$: $N\approx10^{12}$, 8 byte mỗi thành phần (giả sử) cho 8 TB mỗi tác vụ; $I=n+mN$ |
| 2 | chia dải dọc (Thuật toán 02.31) | cải tiến, vòng rút gọn | (kết mục 5) đầu ra $y$ là $N$ cặp chưa chia theo dải |
| 3 | một công việc, khóa ô $(i,k)$ (Thuật toán 02.34) | chính, vòng đầy đủ | $\rho=N$: $N=1000$ cho $H=2\cdot10^9$ cặp từ $2\cdot10^6$ phần tử [tính lại ✓] |
| 3 | nhóm hàng và nhóm cột (Thuật toán 02.37) | cải tiến 1 | $\rho=2N^2/q$ là nhỏ nhất cho mọi thuật toán một công việc (Nhận xét 02.39); $q=2\cdot10^4$: $H=2\cdot10^8$ |
| 3 | hai công việc, khối vuông (Thuật toán 02.40) | cải tiến 2 | cùng $q=2\cdot10^4$: $H=3\cdot10^7$; đổi lại hai công việc và một tệp trung gian $gN^2$ giá trị |

Mọi số của bảng [tính lại ✓]: $4\cdot10^{14}/3{,}5\cdot10^7/86\,400=132{,}3$; $5\cdot16=80$, $4\cdot16=64$; $8\cdot10^{12}/6{,}4\cdot10^{10}=125$; $2\cdot1000^3=2\cdot10^9$; $g=100$: $100\cdot2\cdot10^6=2\cdot10^8$, $q=2\cdot10^6/100=2\cdot10^4$; $g=10$: $2\cdot10\cdot10^6+10\cdot10^6=3\cdot10^7$, $3\sqrt2\cdot10^9/\sqrt{2\cdot10^4}=3\cdot10^7$; $4N^4/q=4\cdot10^{12}/(2\cdot10^4)=2\cdot10^8$.

### 3.2 Khái niệm trọng tâm (GC18, GC9) và mục tiêu tương ứng

Bốn khái niệm trọng tâm; mỗi khái niệm đủ bước bắt buộc của GC18 (vấn đề, trực quan, định nghĩa với ví dụ và phi ví dụ vi phạm đúng một điều kiện, ví dụ có lời giải), ví dụ đặt sát phát biểu (GC10). Khái niệm khác (cụm máy, hệ thống tệp phân tán, hàm phân phối, chi phí truyền thông, thời gian pha, mức tăng tốc, chia dải, nhóm hàng, khối vuông) có định nghĩa và một ví dụ tại chỗ dùng.

| Khái niệm | Mục tiêu | Vấn đề | Định nghĩa; ví dụ; phi ví dụ vi phạm đúng một điều kiện | Kết quả |
|---|---|---|---|---|
| **K1. Phép gộp kết hợp, giao hoán** (Mục 2.1) | 2 | không máy nào tự tính được $c(\text{chó})=2$ | Định nghĩa 02.6; ví dụ: cộng sáu số 2, 4, 9, 1, 3, 5 trên ba máy, tổng bộ phận 3, 7, 14, gộp 24 (VD 02.5) [tính lại ✓]; phi ví dụ (giao hoán, không kết hợp): trung bình hai số $\mathrm{tb}(\mathrm{tb}(2,4),9)=6$, $\mathrm{tb}(2,\mathrm{tb}(4,9))=4{,}25$, trung bình đúng 5 [tính lại ✓] | Bổ đề 02.7 |
| **K2. Nhóm theo khóa và công việc MapReduce** (Mục 2.2–2.4) | 1, 2 | đóng góp của "chó" nằm ở hai máy | Định nghĩa 02.8–02.10, Thuật toán 02.11; ví dụ: vết chạy hai văn bản (VD 02.6); phi ví dụ ($h$ không phải hàm): hai cặp (chó, 1) tới hai tác vụ Reduce, đầu ra có hai cặp (chó, 1) thay cho (chó, 2) | Mệnh đề 02.13, Hệ quả 02.14 |
| **K3. Hàm Combine và trạng thái gộp** (Mục 3) | 2, 4 | $H=5$ cặp, trong đó hai cặp (mèo, 1) cùng một tác vụ | Định nghĩa 02.19, 02.23; ví dụ: trạng thái $(6,2)\oplus(9,1)=(15,3)$, $\mu=5$ (VD 02.9); phi ví dụ (trạng thái không đủ): Combine phát trung bình cục bộ 3 và 9, Reduce cho 6 | Mệnh đề 02.21, 02.22, Hệ quả 02.25 |
| **K4. Tỷ lệ nhân bản và kích thước reducer** (Mục 6–7) | 5 | nhân hai ma trận một công việc gửi $2N^3$ cặp | Định nghĩa 02.33; ví dụ: hai ma trận $2\times2$, mỗi phần tử phát 2 cặp, $\rho=2$, mỗi reducer nhận $q=4$ giá trị (VD 02.13); phi ví dụ (reducer không nhận đủ hàng $i$ và cột $k$): gửi $a_{ij}$ chỉ tới khóa $(i,j)$ và $b_{jk}$ chỉ tới khóa $(j,k)$; khi đó $\rho=1$ nhưng reducer $(1,1)$ chỉ có $a_{11}=1$, $b_{11}=5$ và trả 5 thay cho 19 [tính lại ✓] | Mệnh đề 02.36, 02.38, 02.41; Nhận xét 02.39 |

Câu hỏi về lý do một bước trong chứng minh trọng tâm (GC27): bước "đổi thứ tự" của Bổ đề 02.7 dùng tính chất nào (giao hoán); bước "mỗi khóa đúng một nhóm" của Mệnh đề 02.13 dùng giả thiết nào ($h$ là hàm); bước "một lần gọi Combine giữ bất biến" của Mệnh đề 02.21 dùng gì (Bổ đề 02.7(b)(c), Combine giữ khóa và kiểu).

### 3.3 Từng thuật toán

Quy ước listing (GC-DSFA-9, GC29, NT-DSFA-14 "Mật độ trang listing"): giả mã là các bước đánh số bằng câu tiếng Việt và công thức; hàm con viết hoa có gạch nối; mỗi thủ tục có tên ≤ 20 dòng; nhãn bước dùng chung giữa giả mã, bảng vết và chứng minh. Hàm Python trùng tên hàm con, không dấu, chữ thường, gạch dưới (mục 10).

**Thuật toán 02.11 (Đếm từ bằng một công việc MapReduce)** — chính, bài toán 1.
- Ý tưởng (một đoạn, "tương tự … nhưng khác ở …"): tương tự `words | sort | uniq -c` trên một máy (SlMMDS tr. 13), nhưng bước tách chạy song song trên từng phần của kho, bước sắp xếp trở thành phép nhóm theo khóa do hệ thống làm qua mạng, và bước đếm chạy song song theo khóa (MMDS §2.2, tr. 25).
- Hàm con và số dòng dự kiến: CÔNG-VIỆC-MAPREDUCE($X$, MAP, REDUCE, $m$, $r$, $h$) gọi CHIA-ĐẦU-VÀO (chia $X$ theo vị trí thành $m$ phần), CHẠY-MAP (mỗi tác vụ $j$ gọi MAP trên từng cặp của $X_j$, nối thành $Z_j$), PHÂN-PHỐI-VÀ-NHÓM (gửi mỗi cặp $(k,x)$ tới tác vụ $h(k)$, tạo $(k,L_k)$), CHẠY-REDUCE (mỗi tác vụ $z$ gọi REDUCE một lần cho mỗi khóa của nó): 8 + 3 + 4 + 6 + 4 dòng. Hàm của người dùng: MAP-ĐẾM-TỪ($i,d_i$): phát $(w_{ij},1)$ cho $j=1..\ell_i$ (2 dòng); REDUCE-CỘNG($k,L$): tổng rồi phát $(k,\text{tổng})$ (4 dòng; dùng lại ở Thuật toán 02.27, 02.40).
- Nhãn bước chung: chia đầu vào; chạy Map; phân phối và nhóm; chạy Reduce.
- Chạy tay ngay sau khối (VD 02.6): "hai văn bản", $m=2$, $r=2$; bảng vết cột theo tên hàm con: CHẠY-MAP phát 5 cặp; PHÂN-PHỐI-VÀ-NHÓM: $L_{\text{mèo}}=[1,1]$, $L_{\text{chó}}=[1,1]$, $L_{\text{chim}}=[1]$ (giá trị $h$ cụ thể do người soạn chọn và ghi "Giả sử $h(\text{mèo})=h(\text{chim})=0$, $h(\text{chó})=1$"); CHẠY-REDUCE: (mèo, 2), (chó, 2), (chim, 1) [tính lại ✓].
- Bất biến và kết quả (Mục 2.4): Mệnh đề 02.13 (Tính đúng của một công việc; giữ Mệnh đề 02.11 cũ): giả thiết chia theo vị trí, Map/Reduce xác định và dừng, Reduce không phụ thuộc thứ tự danh sách, $h$ là hàm; kết luận: mỗi khóa phân biệt của $Z$ đúng một lần gọi Reduce với $L_k$ chứa mọi giá trị đi cùng $k$; **chứng minh đầy đủ**, bốn ý theo nhãn bước chung, kèm phi ví dụ cho từng giả thiết (giữ danh sách cũ, rút gọn). Hệ quả 02.14 (Tính đúng của đếm từ): $\lvert L_w\rvert=c(w)$, chứng minh đầy đủ.
- Chi phí (Mục 2.4): Mệnh đề 02.15 (Chi phí truyền thông của đếm từ): $I$ = kích thước kho, $H=\sum_i\ell_i$ cặp, $C=I+H$ (MMDS §2.5.1; đầu ra cuối không tính, tr. 54–55; quy ước $I+2H+O$ của SlMMDS tr. 39 và CS246 tr. 68 mà Bài 01 đã dẫn: một câu nối, không bảng); chứng minh đếm. Định nghĩa 02.16 (thời gian một pha $T_{\text{pha}}=\max_ut_u$, thời gian công việc $T_P$ là tổng thời gian các pha nối tiếp, mức tăng tốc $S_P=T_1/T_P$; MMDS §2.5.2 cho "thời gian thực"). VD 02.7: cộng 16 số trên 4 máy: 15 phép cộng trên mọi máy; $T_4=3\tau+3\tau=6\tau$, $T_1=15\tau$, $S_4=2{,}5$ [tính lại ✓]. Mệnh đề 02.17 (Cộng $n$ số trên $P$ máy, $P$ chia hết $n$): tổng số phép cộng $n-1$ không đổi; $T_P=(n/P+P-2)\tau$, nhỏ nhất khi $P=\sqrt n$ (khi $\sqrt n$ nguyên), $n=16$: $P=4$, $6\tau$ [tính lại ✓]; gộp Mệnh đề 02.29, 02.31 và Hệ quả 02.32 cũ, chứng minh đầy đủ ngắn (AM–GM hoặc xét hiệu). Nhận xét 02.18 (Lệch tải; giữ ý Nhận xét 02.13 cũ và Nhận xét 02.36 cũ): thời gian pha Reduce là tải của máy chậm nhất; với đếm từ, $\lvert L_w\rvert=c(w)$ chênh nhiều giữa từ phổ biến và từ hiếm; giao nhiều khóa cho một tác vụ, dùng nhiều tác vụ hơn số máy (MMDS hộp tr. 28); $C$ nhỏ không suy ra $T_P$ nhỏ (MMDS tr. 55–56).
- Trường hợp biên thật: văn bản rỗng không phát cặp; mọi văn bản rỗng cho đầu ra rỗng.

**Thuật toán 02.20 (Công việc có Combine)** — cải tiến 1 của bài toán 1, vòng rút gọn.
- Ý tưởng: tác vụ Map gộp các cặp cùng khóa của chính nó trước khi gửi; tương tự Reduce nhưng khác ở chỗ chỉ thấy dữ liệu của một tác vụ Map, phát cặp trung gian cùng khóa và cùng kiểu, và có thể được hệ thống gọi không lần, một lần hay nhiều lần (MMDS §2.2.4, tr. 27–28; DG04 §4.3).
- Giả mã: CHẠY-MAP-CÓ-COMBINE thay CHẠY-MAP trong CÔNG-VIỆC-MAPREDUCE: sau khi tác vụ $j$ có $Z_j$, với mỗi khóa $k$ của $Z_j$, thay các cặp của $k$ bằng COMBINE($k$, danh sách giá trị của $k$ trong $Z_j$) (5 dòng, chỉ dòng đổi). COMBINE của đếm từ chính là REDUCE-CỘNG.
- Chạy tay (VD 02.8): tác vụ 1: (mèo, 1), (chó, 1), (mèo, 1) → (mèo, 2), (chó, 1); tác vụ 2 không đổi; $H$: 5 → 4 cặp; giả sử 16 byte mỗi cặp: 80 → 64 byte, giảm 20% [tính lại ✓]; đầu ra không đổi.
- Kết quả: Mệnh đề 02.21 (Combine giữ nguyên kết quả; giữ Mệnh đề 02.15 cũ): giả thiết $V_2=E$, $\oplus$ kết hợp giao hoán, Reduce $=(k,\phi(\bigoplus L))$, Combine phát đúng một cặp $(k,\bigoplus L)$; **chứng minh đầy đủ** bằng bất biến "$\bigoplus M_k=\bigoplus L_k$" trên danh sách chờ gửi (khởi tạo, duy trì, kết thúc), dùng Bổ đề 02.7. Mệnh đề 02.22 (Lượng dữ liệu trung gian có Combine; giữ Mệnh đề 02.35(b)(c) cũ): Combine gọi một lần mỗi khóa mỗi tác vụ cho $H=\sum_j\lvert\mathcal W(X_j)\rvert$; mọi cách gọi cho $\sum_j\lvert\mathcal W(X_j)\rvert\le H\le\sum_i\ell_i$; chứng minh đếm.
- Phi ví dụ cho giả thiết của Mệnh đề 02.21 (rút từ danh sách năm phản ví dụ cũ, giữ ba): bỏ kết hợp (trung bình hai số); Reduce không có dạng $\phi(\bigoplus L)$ (Reduce đếm độ dài danh sách: mèo cho 1 thay cho 2); Combine đổi kiểu.

**Thuật toán 02.24 (Trung bình cộng bằng trạng thái tổng–số lượng)** — cải tiến 2 của bài toán 1, vòng rút gọn.
- Ý tưởng: giá trị trung gian là trạng thái nhỏ nhất đủ để gộp hai nhóm rời nhau bằng phép kết hợp, giao hoán; phép chia chỉ làm một lần ở Reduce (hàm hoàn tất $\phi(s,\kappa)=s/\kappa$).
- Giả mã: MAP-TRẠNG-THÁI($a_i$): phát $(k_0,(a_i,1))$; COMBINE-TRẠNG-THÁI($k_0,L$): phát $(k_0,\bigoplus L)$; REDUCE-TRUNG-BÌNH($k_0,L$): $(s^\ast,\kappa^\ast)=\bigoplus L$, phát $(k_0,s^\ast/\kappa^\ast)$; gọi CÔNG-VIỆC-MAPREDUCE với CHẠY-MAP-CÓ-COMBINE (6 dòng).
- Chạy tay (VD 02.9): tác vụ 1 giữ $[2,4]$ → $(6,2)$, tác vụ 2 giữ $[9]$ → $(9,1)$; Reduce $(15,3)$, $\mu=5$; chia sớm cho 3 và 9, trung bình 6 [tính lại ✓].
- Kết quả: Hệ quả 02.25 (Tính đúng của trung bình cộng; Mệnh đề 02.26 cũ hạ thành hệ quả của Mệnh đề 02.21 với $E=\mathbb R\times\mathbb N_{\ge1}$, $\phi(s,\kappa)=s/\kappa$; chứng minh hai đoạn). Chi phí: $n$ lần phát, $2(n-1)$ phép cộng, một phép chia; $H$ không quá số tác vụ Map khi Combine gọi một lần mỗi tác vụ.
- Trường hợp biên thật: $n=0$ không có nhóm, trung bình không xác định (quyết định cũ: không trả 0, `outline.md` cũ mục "Lỗi từ reader đã bác").
- Cài đặt: khối `python fold` của `map_trang_thai`, `combine_trang_thai`, `reduce_trung_binh`. Nhận xét 02.26 (Trong thực hành; một khối cho cả Mục 3, GC-DSFA-13): Hadoop khai báo Combine bằng `setCombinerClass` và có thể gọi nó không lần, một lần hay nhiều lần; bộ đếm Combine output records = 4 trên hai văn bản; Spark `reduceByKey` gộp ở phía map, `aggregateByKey` nhận trạng thái khác kiểu giá trị như $(s,\kappa)$ (U4).

**Thuật toán 02.27 (Nhân ma trận–véc-tơ)** — chính, bài toán 2.
- Ý tưởng: tương tự đếm từ, nhưng khóa là chỉ số hàng $i$ và giá trị là tích $a_{ij}v_j$; mỗi tác vụ Map đọc $v$ vào bộ nhớ một lần (MMDS §2.3.1, tr. 31).
- Giả mã: NHÂN-MA-TRẬN-VÉC-TƠ gọi CÔNG-VIỆC-MAPREDUCE (có Combine) với MAP-TÍCH (bước đầu tác vụ: đọc $v$; mỗi bản ghi $(i,j,a_{ij})$: phát $(i,a_{ij}v_j)$; 4 dòng), COMBINE = REDUCE = REDUCE-CỘNG; bước cuối điền $y_i=0$ cho hàng vắng mặt (ma trận thưa).
- Chạy tay (VD 02.10, giữ VD 02.6 cũ): bốn khối con $A_{11},A_{12},A_{21},A_{22}$ là bốn phần; Map phát 16 cặp, Combine còn 8: $(1,5),(2,2)$; $(1,4),(2,6)$; $(3,2),(4,3)$; $(3,7),(4,8)$; Reduce: $L_1=[5,4]$, $L_2=[2,6]$, $L_3=[2,7]$, $L_4=[3,8]$, $y=(9,8,9,11)$ [tính lại ✓].
- Kết quả: Mệnh đề 02.29 (Tính đúng; giữ Mệnh đề 02.19 cũ): hệ quả của Mệnh đề 02.13 và 02.21, chứng minh ba ý; phi ví dụ khóa cột: nhóm cột 1 là $[1,0,2,1]$, tổng 4, không có trong $y$ [tính lại ✓]. Mệnh đề 02.30 (Chi phí): $I=n+mN$ (bản ghi cộng $v$ đọc ở mỗi tác vụ), $H=n$ không Combine, bằng tổng số hàng phân biệt của mỗi phần khi có Combine; bộ nhớ mỗi tác vụ Map $N$ thành phần; $n$ phép nhân. VD 02.11: $I=16+4\cdot4=32$, $H=16\to8$ [tính lại ✓].
- Cài đặt (trước phần đánh giá): khối `python fold` của `map_tich`, `nhan_ma_tran_vec_to`. Nhận xét 02.28 (Trong thực hành; giữ ý Nhận xét 02.20 cũ): ma trận lưu phần tử khác 0, hàng vắng mặt khỏi đầu ra và Bài 03 thêm cặp khởi tạo $(i,0)$ (Nhận xét 03.20 cũ dựa vào đây); `CoordinateMatrix` của Spark lưu đúng dạng bản ghi này (U2); cộng số thực dấu phẩy động theo thứ tự khác có thể lệch ở chữ số cuối (giả thiết "phép toán số học chính xác" của Định nghĩa 02.4).
- Trường hợp biên thật: hàng toàn số 0 không có bản ghi, không có nhóm; quy ước $y_i=0$.

**Thuật toán 02.31 (Chia dải dọc)** — cải tiến của bài toán 2, vòng rút gọn.
- Ý tưởng: chia $A$ thành $\beta$ dải dọc cùng bề rộng và $v$ thành $\beta$ đoạn; dải $t$ chỉ nhân với đoạn $t$; mỗi tác vụ Map nhận một phần của một dải và chỉ đoạn tương ứng của $v$; Map và Reduce giữ nguyên (MMDS §2.3.2, tr. 32, Hình 2.4).
- Giả mã: CHIA-DẢI($A$, $v$, $\beta$) gán bản ghi $(i,j,a_{ij})$ vào dải $\lceil j\beta/N\rceil$; NHÂN-THEO-DẢI gọi CÔNG-VIỆC-MAPREDUCE với các phần lấy trong từng dải, MAP-TÍCH đọc đoạn $v^{(t)}$ (5 dòng).
- Chạy tay (VD 02.12): ma trận $4\times4$, $\beta=2$: dải 1 gồm $A_{11},A_{21}$, dải 2 gồm $A_{12},A_{22}$; mỗi tác vụ đọc 2 thành phần của $v$; các cặp Map phát và $y$ không đổi so với VD 02.10; $I=16+4\cdot2=24$ so với 32 [tính lại ✓]. Quy mô: giả sử 8 byte mỗi thành phần, $N=10^{12}$, bộ nhớ 64 GB mỗi máy: cần $\beta\ge8\cdot10^{12}/6{,}4\cdot10^{10}=125$ [tính lại ✓].
- Kết quả: Mệnh đề 02.32 (Chi phí của chia dải): $I=n+mN/\beta$, $H$ như Mệnh đề 02.30, bộ nhớ $N/\beta$; tính đúng một câu (mỗi bản ghi vẫn phát đúng cặp của Thuật toán 02.27). Chứng minh đếm.

**Thuật toán 02.34 (Nhân hai ma trận bằng một công việc)** — chính, bài toán 3.
- Ý tưởng: tương tự nhân ma trận–véc-tơ (khóa là ô của đầu ra), nhưng mỗi phần tử góp vào $N$ ô nên được phát $N$ lần; reducer $(i,k)$ ghép các giá trị cùng $j$ (MMDS §2.3.10, tr. 39–40).
- Giả mã: NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC gọi CÔNG-VIỆC-MAPREDUCE với MAP-NHÂN-BẢN ($a_{ij}$: phát $((i,k),(A,j,a_{ij}))$ với $k=1..N$; $b_{jk}$: phát $((i,k),(B,j,b_{jk}))$ với $i=1..N$; 4 dòng) và REDUCE-TÍCH-VÔ-HƯỚNG (tách giá trị của $A$ và của $B$, xếp theo $j$, cộng $a_{ij}b_{jk}$ trên các $j$ có cả hai; 5 dòng). Không Combine (khóa của một tác vụ Map hiếm lặp với cùng $j$; giá trị không cộng được trước khi ghép).
- Chạy tay (VD 02.13): hai ma trận $2\times2$; Map phát $2N^3=16$ cặp; reducer $(1,1)$: $A$: $(1,1),(2,2)$, $B$: $(1,5),(2,7)$ theo dạng $(j,\text{giá trị})$; $1\cdot5+2\cdot7=19$; tương tự 22, 43, 50 [tính lại ✓]. Bảng vết 4 hàng (một hàng một khóa), cột theo tên hàm con.
- Kết quả: Mệnh đề 02.35 (Tính đúng): hệ quả của Mệnh đề 02.13; chứng minh: danh sách của $(i,k)$ chứa đúng hàng $i$ của $A$ và cột $k$ của $B$. Mệnh đề 02.36 (Chi phí; MMDS Ví dụ 2.17, tr. 61–62): $\rho=N$, $q=2N$, $H=2N^3$, $I=2N^2$, $N^3$ phép nhân; chứng minh đếm. VD 02.14: $N=1000$: $H=2\cdot10^9$, $I=2\cdot10^6$ [tính lại ✓].

**Thuật toán 02.37 (Nhóm hàng và nhóm cột)** — cải tiến 1 của bài toán 3, vòng rút gọn.
- Ý tưởng: chia hàng của $A$ thành $g$ nhóm, cột của $B$ thành $g$ nhóm, mỗi nhóm $N/g$; khóa là cặp (nhóm hàng, nhóm cột); reducer tính một khối $(N/g)\times(N/g)$ của $AB$ (MMDS §2.6.7, tr. 69–70, Hình 2.11).
- Giả mã: MAP-THEO-NHÓM ($a_{ij}$ ở nhóm hàng $I$: phát $((I,K),(A,i,j,a_{ij}))$ với mọi nhóm cột $K$; tương tự $b_{jk}$; 4 dòng); REDUCE-KHỐI gọi REDUCE-TÍCH-VÔ-HƯỚNG cho mỗi $(i,k)$ của khối (3 dòng).
- Ví dụ chi phí (VD 02.15; chạy tay ở mức đếm cặp, như VD 13.7 của Bài 13): $N=4$, $g=2$: $\rho=2$, $q=16$, $H=2\cdot2\cdot16=64$ so với 128 của Thuật toán 02.34 [tính lại ✓]; $N=1000$, $g=100$: $q=2\cdot10^4$, $H=2\cdot10^8$ [tính lại ✓].
- Kết quả: Mệnh đề 02.38 (Chi phí): $\rho=g$, $q=2N^2/g$, nên $\rho q=2N^2$ và $H=2gN^2=4N^4/q$; chứng minh đếm. Nhận xét 02.39 (Cận dưới cho một công việc): mọi thuật toán một công việc có $\rho\ge2N^2/q$; phát biểu có dẫn MMDS §2.6.7, tr. 70–71, kèm ba ý: phần hàng hay cột không đủ là vô ích; reducer nhận $q$ giá trị phủ nhiều nhất $q^2/(4N^2)$ ô; cộng trên các reducer phải phủ $N^2$ ô. Phép biến đổi cuối là Bài tập 02.6. Hệ quả cho sinh viên: nhóm hàng–nhóm cột đạt cận dưới, nên muốn giảm $H$ thêm phải dùng hơn một công việc.

**Thuật toán 02.40 (Hai công việc với khối vuông)** — cải tiến 2 của bài toán 3, vòng rút gọn.
- Ý tưởng: chia cả hàng và cột của hai ma trận thành $g$ nhóm, mỗi ma trận thành $g^2$ khối vuông; công việc 1: reducer $(I,J,K)$ nhân khối $(I,J)$ của $A$ với khối $(J,K)$ của $B$, phát tổng bộ phận $x_{iJk}=\sum_{j\in J}a_{ij}b_{jk}$; công việc 2: cộng các $x_{iJk}$ theo $J$, chính là bài toán 1 với khóa $(i,k)$ (MMDS §2.6.7, tr. 71–73, Hình 2.12; §2.3.9 là trường hợp mỗi reducer của công việc 1 ứng với một $j$).
- Giả mã: NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC gọi CÔNG-VIỆC-MAPREDUCE hai lần: lần 1 với MAP-KHỐI-VUÔNG (4 dòng) và REDUCE-TỔNG-BỘ-PHẬN (4 dòng), lần 2 với Map đồng nhất và REDUCE-CỘNG (gọi lại từ Thuật toán 02.11).
- Chạy tay (VD 02.16): hai ma trận $2\times2$, $g=2$ (mỗi khối một phần tử): công việc 1 có 8 reducer $(i,j,k)$ cho tích 5, 14, 6, 16, 15, 28, 18, 32; công việc 2: $(1,1)$: $5+14=19$; $(1,2)$: $6+16=22$; $(2,1)$: $15+28=43$; $(2,2)$: $18+32=50$ [tính lại ✓]. Lưu ý cho người soạn: với $N=2$ thuật toán này gửi $16+8=24$ cặp, nhiều hơn 16 của Thuật toán 02.34; so sánh chỉ có nghĩa khi cùng $q$, ở VD 02.17.
- Kết quả: Mệnh đề 02.41 (Chi phí): công việc 1 $\rho=g$, $q=2N^2/g^2$, $H_1=2gN^2$; công việc 2 $H_2=gN^2$; tổng $3gN^2=3\sqrt2N^3/\sqrt q$ (MMDS tr. 73); chứng minh đếm. VD 02.17: $N=4$, $q=8$: hai công việc $g=2$ cho $64+32=96$; một công việc với $q=8=2N$ chỉ có Thuật toán 02.34, 128 cặp [tính lại ✓]; $N=1000$, $q=2\cdot10^4$: $g=10$, $2\cdot10^7+10^7=3\cdot10^7$ so với $2\cdot10^8$ [tính lại ✓]. Câu kết có nguồn: khi $q$ gần $2N$ thuật toán hai công việc ít truyền hơn cỡ $\sqrt N$ lần; cả hai cùng $N^3$ phép nhân (MMDS tr. 73). Không viết "nhanh hơn" về thời gian (kinh nghiệm Bài 12–13 (2)): chỉ so $H$ bằng số chính xác.
- Câu một dòng (không khối): MMDS nêu chia thành hình chữ nhật cạnh gấp đôi cho hằng số 4 thay cho $3\sqrt2\approx4{,}24$ (tr. 73); không chứng minh, có thể bỏ khi chật.

## 4. Bố cục ghi chú và mạch trang chiếu

### 4.1 Các mục `##` (GC-DSFA-2, GC-DSFA-16; mỗi mục ≤ 4 mục `###`, GC30)

| Phần ghi chú | `note-topic-id` | Nội dung (bước NT-DSFA-14) | Mạch |
|---|---|---|---|
| đoạn dẫn, `## Mục tiêu học tập`, `## Kiến thức tiên quyết` (kết bằng **Câu hỏi ôn nhanh.**), `## Bảng ký hiệu` | — | GC16, GC7 | 1 (trang bìa → vấn đề trung tâm) |
| `## 1. Ba bài toán trên dữ liệu nằm ở nhiều máy`: 1.1 Cụm máy, hệ thống tệp phân tán và chi phí truyền thông; 1.2 Đếm từ; 1.3 Nhân ma trận–véc-tơ; 1.4 Nhân hai ma trận | `lec-02-topic-01` | bước 1–3 của ba bài toán; Định nghĩa 02.1–02.5, VD 02.1–02.4, U1–U3 | 1 |
| `## 2. Đếm từ bằng một công việc MapReduce`: 2.1 Gộp các tổng bộ phận; 2.2 Hàm Map, nhóm theo khóa, hàm Reduce; 2.3 Cài đặt một công việc; 2.4 Tính đúng và chi phí | `lec-02-topic-02` | bước 4–8 bài toán 1; Định nghĩa 02.6–02.10, Bổ đề 02.7, Thuật toán 02.11, NX 02.12 (Trong thực hành), MĐ 02.13–02.17, HQ 02.14, NX 02.18; BT 02.1 | 2 |
| `## 3. Gộp cục bộ: hàm Combine và trạng thái gộp`: 3.1 Hàm Combine; 3.2 Trung bình cộng và trạng thái tổng–số lượng | `lec-02-topic-03` | bước 9 bài toán 1 (hai cải tiến); Định nghĩa 02.19, 02.23, Thuật toán 02.20, 02.24, MĐ 02.21, 02.22, HQ 02.25, NX 02.26 (Trong thực hành); BT 02.2 | 3 |
| `## 4. Nhân ma trận–véc-tơ theo hàng`: 4.1 Tính chất và thuật toán; 4.2 Tính đúng và chi phí | `lec-02-topic-04` | bước 4–8 bài toán 2; Thuật toán 02.27, NX 02.28 (Trong thực hành), MĐ 02.29, 02.30; BT 02.3 | 4 |
| `## 5. Chia dải khi véc-tơ không vừa bộ nhớ` (không mục con) | `lec-02-topic-05` | bước 9 bài toán 2; Thuật toán 02.31, MĐ 02.32; BT 02.4 | 5 |
| `## 6. Nhân hai ma trận bằng một công việc`: 6.1 Tỷ lệ nhân bản và kích thước reducer; 6.2 Thuật toán và chạy tay; 6.3 Tính đúng và chi phí | `lec-02-topic-06` | bước 4–8 bài toán 3; Định nghĩa 02.33, Thuật toán 02.34, MĐ 02.35, 02.36; BT 02.5 | 6 |
| `## 7. Giảm truyền thông khi nhân hai ma trận`: 7.1 Nhóm hàng và nhóm cột; 7.2 Hai công việc với khối vuông | `lec-02-topic-07` | bước 9 bài toán 3; Thuật toán 02.37, 02.40, MĐ 02.38, 02.41, NX 02.39; BT 02.6 | 7 |
| `<!-- note-collapsed -->` `## Đọc thêm: Hệ thống thực thi và phục hồi khi máy hỏng` | `lec-02-topic-08` | không khối đánh số; mục 4.2 dưới đây | — (không lên deck) |
| `## Tình huống áp dụng và ứng dụng` | `lec-02-topic-09` | TH 02.1–02.3 (mục 9) | 8 (một trang) |
| `## Tóm tắt chương` (6 gạch đầu dòng + **Câu hỏi ôn cuối chương.**) | `lec-02-topic-10` | GC-DSFA-14; bảng quy tắc chọn khóa và trạng thái (NX 02.27 cũ) thành một gạch đầu dòng | 8 |
| `## Bài tập củng cố` (một dòng dẫn `exercises.md`) | — | BT-DSFA | recitation |
| `## Hướng dẫn đọc thêm và tài liệu tham khảo` | — | ghi công `http://www.mmds.org` | 8 |

Bài tập cuối mục trong ghi chú theo mẫu Bài 01 (Bài tập 01.1–01.9 nằm trong ghi chú): mỗi mục `##` 2–7 có một bài tập sách đánh số 02.1–02.6 (mục 11); `exercises.md` đánh số tiếp từ 02.7. Mỗi mục `##` 1–7 kết bằng **Câu hỏi tự kiểm tra.** (2–3 câu, lời giải gập, GC27), rồi một đến hai câu nêu giới hạn có số mở mục sau (GC15; cột cuối bảng 3.1). Câu hỏi tự kiểm tra dự kiến:
- Mục 1: vì sao chi phí truyền thông không tính đầu ra cuối của công việc (MMDS tr. 54–55); kho web trên 1000 máy cần khoảng bao lâu chỉ để đọc [3,2 giờ].
- Mục 2: giả thiết nào của Mệnh đề 02.13 bị vi phạm khi $h$ phụ thuộc thời điểm phát; với 16 số trên 2 máy, $T_2$ bằng bao nhiêu [$(8-1+1)\tau=8\tau$, tính lại ✓].
- Mục 3: Combine của trung bình cộng phát gì; hàm lớn nhất có cần trạng thái không [không: $\max$ kết hợp, giao hoán, $\phi$ đồng nhất].
- Mục 4: $I$ khi $m=8$ tác vụ trên ma trận $4\times4$ đặc [$16+8\cdot4=48$ ✓]; vì sao khóa cột không cho $y$.
- Mục 5: $\beta$ tối thiểu khi bộ nhớ 32 GB với cùng giả thiết [250 ✓]; chia dải có làm giảm $H$ không [không].
- Mục 6: $\rho$ và $q$ của Thuật toán 02.34 khi $N=3$ [3; 6]; số cặp Map phát [54 ✓].
- Mục 7: với $N=1000$, $q=2\cdot10^4$, $g$ của nhóm hàng là bao nhiêu [100]; của khối vuông [10]; vì sao so sánh phải cùng $q$.

### 4.2 Vùng đọc thêm (GC-DSFA-15; khoảng 800 chữ, văn xuôi và danh sách, không khối đánh số, không chứng minh)

`### Thực thi một công việc`: chương trình chính, tiến trình điều phối và tiến trình thực thi; Map ghi đĩa cục bộ, Reduce đọc qua mạng (MMDS §2.2.5, tr. 28–29, Hình 2.3; DG04 §3.1, tr. 3–4). `### Phục hồi khi máy hỏng`: máy chạy Map hỏng thì mọi tác vụ Map của nó chạy lại, kể cả tác vụ đã xong; máy chạy Reduce hỏng thì chỉ tác vụ chưa xong chạy lại; điều này cần tính chặn (đầu ra chỉ công bố khi tác vụ xong) và Map, Reduce xác định (MMDS §2.2.6, tr. 30; §2.4.1, tr. 43; DG04 §3.3, tr. 4–5); nối với Nhận xét 01.3. `### Luồng công việc và Spark`: chuỗi công việc như hai công việc của Mục 7.2 dựng thành đồ thị có hướng không chu trình; Spark giữ tập dữ liệu trung gian trong bộ nhớ và dựng lại phần mất từ dòng dõi (MMDS §2.4.1–2.4.3, tr. 42–48; CS246 tr. 50–60). Bỏ: Định nghĩa 02.40, 02.42, 02.45, Mệnh đề 02.41, 02.43 và chứng minh, Ví dụ 02.20–02.22 cũ (không mục tiêu nào dùng; GC-DSFA-6, GC30). Bài tập MMDS 2.4.1 không vào `exercises.md` (mục 12, Q2).

### 4.3 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch", NT-DSFA-16 (a)(c)(d))

| Mạch | Tên (cụm danh từ) | Loại | Đầu vào | Đầu ra cho mạch sau | Trang dự kiến |
|---|---|---|---|---|---|
| 1 | Ba bài toán trên dữ liệu nằm ở nhiều máy | giới thiệu | Bài 01: bài toán dữ liệu, lượt quét, hàm băm | ba bài toán, chi phí truyền thông, kho web và ba ví dụ nhỏ | 10 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm có fragment; cụm máy; chi phí truyền thông; ba bài toán, mỗi bài một trang có ứng dụng) |
| 2 | Đếm từ bằng MapReduce | thuật toán | đếm từ, hai văn bản | thủ tục CÔNG-VIỆC-MAPREDUCE, tính đúng, $C=I+H$, $T_P$ | 13 (tiêu đề; tính chất ×2; Map, nhóm, Reduce; listing ×2; chạy tay ×2 fragment; thực hành; tính đúng ×2; chi phí và thời gian ×1; câu hỏi) |
| 3 | Gộp cục bộ | cải tiến | $H=5$ cặp | Combine, trạng thái $(s,\kappa)$; quy tắc "giá trị là trạng thái gộp được" | 10 (tiêu đề; giới hạn; Combine ý tưởng + listing; chạy tay; tính đúng; $H$ có Combine; trung bình sai; trạng thái + listing; chạy tay; câu hỏi) |
| 4 | Nhân ma trận–véc-tơ | thuật toán | gộp theo khóa | khóa hàng, $I=n+mN$, $y=(9,8,9,11)$ | 8 |
| 5 | Chia dải | cải tiến | $v$ 8 TB | $I=n+mN/\beta$, $\beta\ge125$ | 6 |
| 6 | Nhân hai ma trận | thuật toán | khóa là ô của đầu ra | $\rho=N$, $q=2N$, $H=2N^3$; Định nghĩa 02.33 | 8 |
| 7 | Giảm truyền thông khi nhân ma trận | cải tiến | $H=2\cdot10^9$ | $\rho q=2N^2$; cận dưới; hai công việc $3\cdot10^7$ | 9 |
| 8 | Tổng kết | tổng kết | mọi mạch | bảng kết quả, bảng thuật toán, vấn đề trung tâm (fragment), tình huống, câu hỏi, tài liệu | 5 |
| — | Bài tập trên lớp | recitation (dọc) | `exercises.md` | — | 10 |

Tổng 69 trang giảng (trần 72), 10 trang recitation (trần 14). Mạch 5 mỏng (6 trang) nhưng giữ riêng để đúng khuôn "mỗi bài toán hai mạch" (NT-DSFA-14); phương án gộp ở mục 12, Q5. Trang "Thực hành" của mạch 2 không có mã: bảng ba bộ đếm của Hadoop (5, 4, 3) và một dòng chỉ gói thực hành (NT-DSFA-14 bước 7). Trang chiếu mỗi listing ≤ 20 dòng một thủ tục, ≤ 2 cột × 14 dòng; CÔNG-VIỆC-MAPREDUCE với bốn hàm con chia hai trang. Câu hỏi mỗi mạch (NT33): mạch 2 "Có bao nhiêu lần gọi Reduce trên hai văn bản?" [3]; mạch 3 "Combine phát trung bình cục bộ cho kết quả nào trên 2, 4, 9?" [6]; mạch 4 "Khóa cột cho gì?"; mạch 5 "$\beta=2$ giảm $I$ còn bao nhiêu?" [24]; mạch 6 "$N=3$: bao nhiêu cặp?" [54]; mạch 7 lựa chọn nhiều phương án: hai công việc ít truyền hơn khi nào (cùng $q$, $q$ gần $2N$).

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10)

| Tiếng Việt | Tên tiếng Anh | Giữ tiếng Anh? | Ghi chú |
|---|---|---|---|
| MapReduce | MapReduce | giữ: tên riêng mô hình và khung phần mềm | thống nhất Bài 03–13 (lec-12 outline dòng 233); không viết "Map-Reduce" |
| hàm Map; hàm Reduce; hàm Combine | Map function; Reduce function; combiner | giữ "Map", "Reduce", "Combine": tên hàm của mô hình và API | "tác vụ Map", "tác vụ Reduce" cho task; Combine thay cho "combiner" |
| reducer | reducer | giữ: MMDS §2.2.4 phân biệt reducer (một khóa với danh sách của nó) và tác vụ Reduce; tiếng Việt không có tên ngắn | định nghĩa tại Định nghĩa 02.9; dùng ở "kích thước reducer" (Định nghĩa 02.33) |
| cụm máy | computing cluster | không | Định nghĩa 02.1 |
| nút tính toán; tủ máy; bộ chuyển mạch | compute node; rack; switch | không | Mục 1.1 |
| hệ thống tệp phân tán | distributed file system (DFS) | không; HDFS là tên phần mềm | Định nghĩa 02.1 |
| khối; bản sao | chunk; replica | không | Định nghĩa 02.1 |
| cặp khóa–giá trị | key-value pair | không | Định nghĩa 02.8 |
| phát (một cặp) | emit | không | Định nghĩa 02.8 |
| hàm phân phối | partitioning function, partitioner | không | Định nghĩa 02.10 |
| nhóm theo khóa | group by key | không | Định nghĩa 02.10 |
| chuyển dữ liệu trung gian | shuffle | không; "shuffle" chỉ xuất hiện khi dẫn tên pha của Hadoop | Định nghĩa 02.10, NX 02.12 |
| công việc; tác vụ | job; task | không | Định nghĩa 02.8 |
| chi phí truyền thông | communication cost | không | Định nghĩa 02.2 |
| thời gian thực | wall-clock time | không | Định nghĩa 02.16 |
| mức tăng tốc | speedup | không | Định nghĩa 02.16 |
| lệch tải | skew | không | Nhận xét 02.18 |
| phép gộp kết hợp, giao hoán | associative, commutative operation | không | Định nghĩa 02.6 |
| trạng thái gộp; hàm hoàn tất | aggregation state; finalizer (không có tên trong nguồn) | không | Định nghĩa 02.23 |
| chia dải dọc; dải | stripe | không | Thuật toán 02.31 |
| kích thước reducer | reducer size | không | Định nghĩa 02.33 |
| tỷ lệ nhân bản | replication rate | không | Định nghĩa 02.33 |
| nhóm hàng; nhóm cột | group of rows; group of columns | không | Thuật toán 02.37 |
| khối vuông | square block | không | Thuật toán 02.40 |
| cận dưới | lower bound | không | Nhận xét 02.39 |
| tính chặn | blocking property | không | chỉ ở Đọc thêm |
| tiến trình điều phối; tiến trình thực thi | Master; Worker | không | chỉ ở Đọc thêm |
| dòng dõi | lineage | không | chỉ ở Đọc thêm |
| Hadoop, HDFS, YARN, Spark, Hadoop Streaming, Docker Compose | — | tên phần mềm | chỉ trong khối "Trong thực hành", ứng dụng, Đọc thêm |

## 6. Mục tiêu, kiến thức tiên quyết, ký hiệu

### 6.1 Mục tiêu học tập (GC-DSFA-2: mỗi mục ghi mục của chương; dạng ngắn ≤ 12 âm tiết cho deck, NT34)

| # | Mục tiêu (ghi chú) | Dạng ngắn (deck) | Mức | Mục | Trang chiếu đáp ứng (storyboard chốt) | Bài tập |
|---|---|---|---|---|---|---|
| 1 | Mô tả cụm máy, công việc MapReduce và lập vết một công việc trên dữ liệu nhỏ | Lập vết một công việc MapReduce | hiểu, áp dụng | Mục 1, 2 | mạch 2 chạy tay | 02.7, 02.10, 02.11 |
| 2 | Chứng minh tính đúng của một công việc và của hàm Combine từ tính kết hợp, giao hoán | Chứng minh tính đúng có Combine | phân tích | Mục 2, 3 | mạch 2, 3 tính đúng | 02.8 |
| 3 | Tính chi phí truyền thông, thời gian pha và mức tăng tốc của một công việc | Tính chi phí truyền thông và thời gian | áp dụng | Mục 1, 2, 4, 5 | mạch 2 chi phí; mạch 4, 5 | 02.1, 02.4, 02.12 |
| 4 | Thiết kế Map, Combine, Reduce với trạng thái gộp cho thống kê theo khóa | Thiết kế trạng thái gộp cho Combine | áp dụng, đánh giá | Mục 3 | mạch 3 trạng thái | 02.2, 02.7, 02.8, 02.10, 02.11 |
| 5 | Thiết kế công việc nhân ma trận–véc-tơ theo hàng, theo dải và tính $I$, $H$, bộ nhớ | Nhân ma trận–véc-tơ theo hàng, theo dải | áp dụng | Mục 4, 5 | mạch 4, 5 | 02.3, 02.4, 02.12 |
| 6 | So sánh ba thuật toán nhân hai ma trận bằng tỷ lệ nhân bản và kích thước reducer | So sánh ba cách nhân hai ma trận | phân tích, đánh giá | Mục 6, 7 | mạch 6, 7 | 02.5, 02.6, 02.9, 02.13 |

Số bài tập theo mục 11.3. Mỗi mục tiêu có ít nhất một bài tính hoặc chứng minh (BT-DSFA-7).

### 6.2 Kiến thức tiên quyết (phát biểu lại, GC16; số hiệu đã kiểm trong `materials/lec-01/lecture-note.md`)

| Nhóm | Số hiệu | Phát biểu lại | Dùng ở |
|---|---|---|---|
| Bài 01 | Định nghĩa 01.1 | bài toán dữ liệu: miền đầu vào, quan hệ đầu vào–đầu ra, ngân sách tài nguyên; thuật toán đúng khi dừng và trả đầu ra được chấp nhận trên mọi đầu vào hợp lệ | Định nghĩa 02.3–02.5 |
| Bài 01 | Định nghĩa 01.4, Mệnh đề 01.5 | khối, lần truyền khối, lượt quét; lượt quét tệp $F$ khối tốn $F$ lần truyền khối | VD 02.1, Định nghĩa 02.1 |
| Bài 01 | Định nghĩa 01.8 | hàm băm đưa mỗi khóa về một thùng đánh số từ 0; mọi bản ghi cùng khóa cùng thùng | Định nghĩa 02.10 |
| Bài 01 | Định nghĩa 01.13 | mô hình chi phí: khối lượng tính, bộ nhớ, đọc ghi, dữ liệu mạng là các đại lượng riêng | Định nghĩa 02.2, 02.16 |
| Bài 01 | Nhận xét 01.3 | nhiều máy thì máy hỏng hằng ngày (khoảng 1000 máy mỗi ngày trên một triệu máy) | Mục 1.1, Đọc thêm |
| Bài 01 | khối "Trong thực hành" sau Mệnh đề 01.15 | chi phí truyền thông theo CS246: đầu vào + 2 × trung gian + đầu ra | Định nghĩa 02.2 (một câu nối với quy ước $I+H$ của MMDS) |
| Bài 01 | Mệnh đề 01.12 | chứng minh tính đúng bằng bất biến vòng lặp: khởi tạo, duy trì, kết thúc | MĐ 02.13, 02.21 |
| Toán | — | tích ma trận–véc-tơ $y_i=\sum_ja_{ij}v_j$; tích hai ma trận $(AB)_{ik}=\sum_ja_{ij}b_{jk}$; bất đẳng thức AM–GM hai số | Mục 4–7; MĐ 02.17 |

**Câu hỏi ôn nhanh** (lời giải gập): (1) tệp 1 TB, khối 64 MB: bao nhiêu lần truyền khối cho một lượt quét [15 625, tính lại ✓: $10^{12}/6{,}4\cdot10^7$]; (2) $(AB)_{21}$ với hai ma trận $2\times2$ của VD 02.4 [43]; (3) hàm $h(k)=k \bmod 3$ đưa các khóa 4, 7, 9 vào thùng nào [1, 1, 0].

### 6.3 Bảng ký hiệu (GC7; mỗi chữ một nghĩa trong cả chương)

Thay đổi so với ghi chú cũ: cấp ma trận $q\to N$ (để $q$ là kích thước reducer theo MMDS §2.6.1); thêm $B$ (ma trận thứ hai; bỏ $B$ băng thông cùng mô hình $\lambda+Q/B$), $\beta$, $\rho$, $g$, $G$; bỏ $Q$, $B$ (băng thông), $\lambda$, $T_{\text{truyền}}$, $W_P$ (gộp vào câu trong Mệnh đề 02.17), $O$ (chỉ nêu trong câu nối với Bài 01); khóa chung cố định đổi tên $g\to k_0$ vì $g$ là số nhóm.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $n$ | số bản ghi đầu vào của bài toán đang xét (văn bản, số, phần tử ma trận được lưu) | số nguyên $\ge0$ |
| $d_i$; $\ell_i$ | văn bản thứ $i$; số từ của $d_i$, tính cả từ lặp | dãy từ; số nguyên $\ge0$ |
| $w$; $c_i(w)$; $c(w)$ | một từ; số lần $w$ có trong $d_i$; trong cả kho | từ; số nguyên $\ge0$ |
| $\mathcal W$; $\mathcal W(X_j)$ | tập từ của kho; tập từ phân biệt của phần $X_j$ | tập hữu hạn |
| $(k,x)$; $K_\ell,V_\ell$ ($\ell=1,2,3$) | cặp khóa–giá trị; miền khóa, giá trị của đầu vào, trung gian, đầu ra | tập |
| $X$; $X_1,\ldots,X_m$; $Z$; $Y$ | dãy cặp đầu vào; các phần; dãy cặp trung gian; dãy cặp đầu ra | dãy |
| $m$; $r$ | số tác vụ Map; số tác vụ Reduce | số nguyên $\ge1$ |
| $h$; $L_k$ | hàm phân phối; danh sách giá trị của khóa $k$ | $K_2\to\{0,\ldots,r-1\}$; dãy trên $V_2$ |
| $\oplus$; $E$; $\phi$ | phép gộp kết hợp, giao hoán; miền của nó; hàm hoàn tất | $E\times E\to E$; tập; $E\to V_3$ |
| $k_0$; $a_1,\ldots,a_n$; $\mu$; $(s,\kappa)$ | khóa chung cố định; dãy số; trung bình cộng; trạng thái tổng–số lượng | nhãn; $\mathbb R$; $\mathbb R$; $\mathbb R\times\mathbb N_{\ge1}$ |
| $N$ | cấp của ma trận vuông | số nguyên $\ge1$ |
| $A=(a_{ij})$; $B=(b_{jk})$; $v$; $y$ | ma trận; ma trận thứ hai; véc-tơ; $y=Av$ | $\mathbb R^{N\times N}$; $\mathbb R^N$ |
| $\beta$; $v^{(t)}$ | số dải; đoạn thứ $t$ của $v$ | số nguyên, $\beta\mid N$; $\mathbb R^{N/\beta}$ |
| $q$; $\rho$ | kích thước reducer; tỷ lệ nhân bản | số nguyên; số thực $\ge1$ |
| $g$; $G$ | số nhóm hàng (cột); kích thước nhóm $G=N/g$ | số nguyên, $g\mid N$ |
| $P$; $u$; $t_u$; $\tau$ | số máy; chỉ số máy; thời gian của máy $u$ trong một pha; thời gian một phép cộng | số nguyên; giây |
| $T_{\text{pha}}$; $T_P$; $S_P$ | thời gian một pha; cả công việc trên $P$ máy; mức tăng tốc $T_1/T_P$ | giây; số thực dương |
| $I$; $H$; $C$ | tổng đầu vào các tác vụ Map; tổng đầu vào các tác vụ Reduce; $C=I+H$ | byte hoặc số bản ghi |

Quy ước đọc giữ của ghi chú cũ: dấu phẩy thập phân, đơn vị thập phân KB/MB/TB, tên đối tượng chữ đứng, văn bản ví dụ trong ngoặc kép; bỏ dòng "MMDS viết ma trận $M$…" (VP18, câu xuất xứ) và dòng viết tắt nguồn (chuyển xuống tài liệu tham khảo). Chữ $j$ là chỉ số cột trong Mục 4–7 và chỉ số tác vụ Map trong Mục 2–3; hai nghĩa không gặp nhau trong một mục (người soạn kiểm).

## 7. Ánh xạ cũ → mới, ngân sách độ dài, hình

### 7.1 Ánh xạ từng khối của ghi chú cũ (số chữ cũ đo bằng `wc -w` theo mục)

Quyết định: **giữ** (chép, sửa văn phong theo VP-DSFA-8–10 và VP25), **rút** (giữ ý, viết gọn), **đọc thêm** (vào vùng gập), **bỏ** (có lý do). Văn bản đã qua rà soát 2026-11 nên người soạn dùng lại câu chữ khi có thể (bài học Bài 12–13: sửa gọn, không viết lại cái đã đúng).

| Khối cũ | Số mới | Quyết định | Lý do |
|---|---|---|---|
| Mục tiêu (243), tiên quyết (370), ký hiệu (750) | mục 6 | rút | mục tiêu đổi theo ba bài toán; ký hiệu bỏ băng thông, đổi $q\to N$ |
| Mục 1.1 (321): VD 02.1 kho web | VD 02.1, Mục 1.1 | giữ | giới hạn tài nguyên của cả ba bài toán; số liệu SlMMDS tr. 4 |
| Mục 1.2 (1 225): VD 02.2 cộng sáu số, Đn 02.1, BĐ 02.2 và chứng minh, phản ví dụ | VD 02.5, Đn 02.6, BĐ 02.7 (Mục 2.1) | giữ, chuyển | thành "tính chất của bài toán" (bước 4) của bài toán 1; phản ví dụ giữ ba (trừ, trung bình hai số, bản sao thừa cho 26), bỏ "phần tử đầu" |
| Mục 1.3 (989): Đn 02.3 cụm máy, HDFS, hình `hdfs-racks.svg`, NX 02.4 khi nào không dùng DFS | Đn 02.1 (Mục 1.1) | rút còn khoảng 350 chữ | NX 02.4 bỏ (không mục tiêu nào dùng; một câu vào Đọc thêm) |
| Mục 2.1 (416): VD 02.3 hai văn bản, Đn 02.5 bài toán đếm từ | VD 02.2, Đn 02.3 (Mục 1.2) | giữ | bước 1–2 |
| Mục 2.2 (1 371): Đn 02.6–02.8, VD 02.4 vết | Đn 02.8–02.10, VD 02.6 | giữ, chuyển VD sau Thuật toán | NT-DSFA-14: chạy tay ngay sau listing |
| Mục 2.3 (2 048): TT 02.9, TT 02.10, hình `note-luong-mapreduce.svg`, `note-phan-phoi-h.svg` | Thuật toán 02.11 (một khối có hàm con) | rút còn khoảng 900 chữ | gộp hai thuật toán; tên hàm con viết hoa |
| Mục 2.4 (2 393): MĐ 02.11, HQ 02.12, NX 02.13 lệch tải, Đn 02.14, VD 02.5, MĐ 02.15, NX 02.16, BT 02.1 | MĐ 02.13, HQ 02.14, NX 02.18 (Mục 2.4); Đn 02.19, VD 02.8, MĐ 02.21 (Mục 3.1); BT 02.2 | giữ, chia | Combine thành cải tiến (bước 9), không còn trong mục mô hình |
| Mục 3.1 (1 456): Đn 02.17, TT 02.18, VD 02.6, MĐ 02.19, NX 02.20 | Đn 02.4, Thuật toán 02.27, VD 02.3, 02.10, MĐ 02.29, NX 02.28 | giữ, rút còn khoảng 1 100 | bài toán 2 |
| Mục 3.2 (1 659): đếm từ phân biệt, Đn 02.21, TT 02.22 hai công việc, VD 02.7, MĐ 02.23, BT 02.2 (= MMDS 2.3.6) | — ; MMDS 2.3.1(c)(d), 2.3.6 vào `exercises.md` | bỏ khỏi ghi chú | không thuộc ba bài toán; giữ dưới dạng bài tập sách; ý "chuỗi hai công việc" có lại ở Thuật toán 02.40 |
| Mục 3.3 (1 719): Đn 02.24, TT 02.25, VD 02.8, MĐ 02.26, VD 02.9, NX 02.27 bảng quy tắc | Đn 02.23, Thuật toán 02.24, VD 02.9, HQ 02.25 (Mục 3.2); bảng quy tắc thành một gạch tóm tắt | giữ, rút còn khoảng 1 000 | VD 02.9 cũ (trung bình số từ mỗi trang) bỏ: lặp VD 02.8 |
| Mục 4.1 (583): Đn 02.28 (tác vụ, máy), MĐ 02.29 | Đn 02.16, MĐ 02.17 | gộp | phần thời gian của đánh giá Thuật toán 02.11 |
| Mục 4.2 (1 242): Đn 02.30, VD 02.10–02.13, MĐ 02.31, HQ 02.32 | Đn 02.16, VD 02.7, MĐ 02.17 | rút còn khoảng 600 | bốn ví dụ thành một |
| Mục 4.3 (1 302): Đn 02.33 $C=I+H$, VD 02.14, NX 02.34 quy ước $I+2H+O$, MĐ 02.35, VD 02.15, NX 02.36 | Đn 02.2 (Mục 1.1), MĐ 02.15, MĐ 02.22, VD 02.8 | giữ, chia | $C$ là giới hạn tài nguyên (Mục 1.1); $H$ có Combine ở Mục 3 |
| Mục 4.4 (684): Đn 02.37 băng thông, VD 02.16, MĐ 02.38 cận $Q/B$, VD 02.17 | — | bỏ | nguồn bổ sung (Cornell) bị loại 2026-11-11, không có trong `sources/`; không mục tiêu nào; mục 12, Q3 |
| Mục 4.5 (1 189): Đn 02.39 mức tăng tốc, VD 02.18–02.19, BT 02.3 (= MMDS 2.5.1(a)(c)) | Đn 02.16, VD 02.7; BT 02.1 (2.5.1(c)), BT 02.4 (2.5.1(a)) | rút | |
| Đọc thêm (4 766): Đn 02.40, VD 02.20, MĐ 02.41, Đn 02.42, MĐ 02.43, VD 02.21, NX 02.44, Đn 02.45, VD 02.22, BT 02.4 (= MMDS 2.4.1) | `## Đọc thêm` khoảng 800 chữ | rút mạnh | mục 4.2 |
| Mục 5 Hadoop (1 341): mã `mapper.py`, `reducer.py`, NX 02.46, VD 02.23, ba hình `lab-*.svg` | NX 02.12 (Trong thực hành), NX 02.26; README của bộ mã | rút còn khoảng 350 chữ | mục 0 |
| Tình huống (1 112): TH 02.1 kích thước theo máy chủ, TH 02.2 dãy năm từ, TH 02.3 chia dải | TH 02.1, TH 02.2 giữ; TH 02.3 cũ thành Mục 5 | giữ hai, thay một | TH 02.3 mới có giả thiết bị vi phạm (mục 9) |
| Tóm tắt (917), tài liệu (359) | `## Tóm tắt chương`, tài liệu | viết lại 6 gạch, giữ tài liệu | GC-DSFA-14; bỏ IIR, Cornell (2026-11-11) |
| — | Mục 6, Mục 7 (Định nghĩa 02.33, Thuật toán 02.34, 02.37, 02.40, MĐ 02.35, 02.36, 02.38, 02.41, NX 02.39, VD 02.4, 02.13–02.17) | mới, khoảng 2 700 chữ | bài toán 3 (mục 0) |

Bảng số hiệu cũ → mới cho các bài khác (để điều phối viên sửa dẫn chiếu sau khi ghi chú mới được duyệt; mục 12, Q1):

| Cũ | Mới | Nơi dẫn |
|---|---|---|
| Đn 02.1 (gộp kết hợp, giao hoán) | Đn 02.6 | lec-05 `exercises.md`:329, 345 |
| BĐ 02.2 | BĐ 02.7 | lec-05 `exercises.md` |
| Đn 02.6 (Map) | Đn 02.8 | lec-05, lec-12 `exercises.md`:593–628 |
| Đn 02.7 (Reduce) | Đn 02.9 | lec-05 `exercises.md` |
| Đn 02.8 (hàm phân phối) | Đn 02.10 | lec-12 `exercises.md`; lec-13 `outline.md`:160, 597 |
| TT 02.10 (một công việc) | Thuật toán 02.11 | lec-03 ghi chú |
| MĐ 02.11 | MĐ 02.13 | lec-03 |
| Đn 02.14 (Combine) | Đn 02.19 | lec-03, lec-05 |
| VD 02.5 (Combine đếm từ) | VD 02.8 | lec-03 |
| MĐ 02.15 | MĐ 02.21 | lec-03, lec-05 |
| Đn 02.17; TT 02.18; MĐ 02.19; NX 02.20 | Đn 02.4; Thuật toán 02.27; MĐ 02.29; NX 02.28 | lec-03 |
| TH 02.3 (chia dải) | Thuật toán 02.31, MĐ 02.32 | lec-03 |
| Đn 02.30 (thời gian pha); Đn 02.39 (mức tăng tốc) | Đn 02.16 | lec-03 |
| Đn 02.33 ($C=I+H$) | Đn 02.2 (định nghĩa), MĐ 02.15 (đếm từ) | lec-03 |
| MĐ 02.38 (cận $Q/B$) | không còn | lec-03 (Bài 03 dựng lại tiếp theo; dùng MMDS §2.5 trực tiếp) |

### 7.2 Ngân sách độ dài (`wc -w`, phần chữ; khối mã tính riêng, GC-DSFA-16)

| Phần | Chữ | Ghi chú |
|---|---:|---|
| Đoạn dẫn, mục tiêu, tiên quyết, câu hỏi ôn nhanh, ký hiệu | 1 300 | |
| Mục 1 | 1 900 | 1.1: 700; 1.2–1.4: 400 mỗi mục, kèm ứng dụng |
| Mục 2 | 3 300 | 2.1: 700; 2.2: 800; 2.3: 350; 2.4: 1 450 |
| Mục 3 | 2 100 | 3.1: 1 100; 3.2: 1 000 |
| Mục 4 | 1 300 | |
| Mục 5 | 700 | |
| Mục 6 | 1 400 | |
| Mục 7 | 1 300 | 7.1: 650; 7.2: 650 |
| Đọc thêm | 800 | |
| Tình huống áp dụng | 700 | ba tình huống |
| Tóm tắt, câu hỏi ôn cuối chương, tài liệu | 700 | |
| **Tổng phần chữ** | **15 500** | nhắm 12 000–16 000, trần 20 000; mỗi bài tập cuối mục tính trong mục của nó |
| Khối mã (`python fold`, `mapper.py`, `reducer.py`) | khoảng 220 dòng | không tính (mục 10) |

### 7.3 Hình SVG (NT29: mỗi mạch nội dung có hình; bộ sinh ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-02/`)

Đo chữ trong hình ở cỡ hiển thị thật (bài học Bài 12–13). Giữ và sửa chữ: `hdfs-racks.svg` (Mục 1.1, mạch 1), `note-cong-sau-so.svg` (Mục 2.1, mạch 2), `note-luong-mapreduce.svg` và `note-phan-phoi-h.svg` (Mục 2.2, mạch 2; nhãn đổi theo tên hàm con), `note-combine-dem-tu.svg` (Mục 3.1, mạch 3), `note-trang-thai-tong-so-luong.svg` (Mục 3.2, mạch 3), `note-ma-tran-khoi.svg` (Mục 4, mạch 4), `lab-counters.svg` (NX 02.12, trang thực hành mạch 2). Mới: `note-chia-dai.svg` (Mục 5, mạch 5: ma trận $4\times4$ chia hai dải, đoạn $v$ tương ứng); `note-nhan-ma-tran-mot-cong-viec.svg` (Mục 6, mạch 6: phần tử $a_{11}$ tới hai reducer $(1,1)$, $(1,2)$; reducer $(1,1)$ nhận hàng 1 và cột 1); `note-nhom-hang-cot.svg` (Mục 7.1, mạch 7: MMDS Hình 2.11 vẽ lại, $N=4$, $g=2$); `note-khoi-vuong.svg` (Mục 7.2, mạch 7: MMDS Hình 2.12 vẽ lại); `note-so-sanh-nhan-ma-tran.svg` (Tổng kết: $H$ theo $q$ của ba thuật toán tại $N=1000$, trục log, ba điểm số ở $q=2\cdot10^4$). Bỏ khỏi ghi chú: `note-cau-truc-chuong-02.svg` (bản đồ chủ đề, quy định cũ không đặt trong ghi chú), `note-hai-cong-viec.svg` (đếm từ phân biệt), `lab-cluster.svg`, `lab-streaming.svg` (chuyển vào README bộ mã nếu cần), `sys-*.svg`, `cost-*.svg` của deck cũ (deck dựng lại dùng hình mới hoặc sửa từ đó). Tệp cũ không xóa khỏi `img/lec-02/` trong bước soạn (điều phối viên quyết định khi dọn).

## 8. Nguồn theo mục (trang in) và lỗi in của sách

| Mục | Nguồn chính (trang in) | Nguồn phụ |
|---|---|---|
| 1.1 | MMDS §2.1.1–2.1.2, tr. 22–25; §2.5.1, tr. 53–55 | SlMMDS tr. 4–5, 10–11; CS246 tr. 67–68 (quy ước $I+2H+O$); Bài 01 NX 01.3 |
| 1.2 | MMDS §2.2.1 Ví dụ 2.1, tr. 25; §2.2.4 Ví dụ 2.2, tr. 27 | SlMMDS tr. 13; DG04 §2.1, §2.3, §6.1; Hadoop Tutorial |
| 1.3 | MMDS §2.3.1, tr. 31, chú thích 3 | Spark MLlib CoordinateMatrix |
| 1.4 | MMDS §2.3.9, tr. 38 | Spark MLlib BlockMatrix |
| 2.1 | MMDS §2.2.4, tr. 27–28 (Reduce kết hợp, giao hoán) | |
| 2.2–2.3 | MMDS §2.2.1–2.2.4, tr. 25–28, Hình 2.2 | DG04 §2.1, tr. 2; §4.1 (hàm phân phối mặc định băm), tr. 6; Hadoop Tutorial (HashPartitioner; ba pha của Reducer); Hadoop Streaming |
| 2.4 | MMDS §2.2.4 hộp "Reducers, Reduce Tasks, Compute Nodes, and Skew", tr. 28; §2.5.1–2.5.2, tr. 53–56 | SlMMDS tr. 38–40; CLRS 4e §2.1 (bất biến) |
| 3.1 | MMDS §2.2.4 "Combiners", tr. 27–28 | DG04 §4.3, tr. 6; Hadoop Tutorial WordCount v1.0; SlMMDS tr. 30–31 |
| 3.2 | MMDS Bài 2.3.1(b), tr. 40 (đề bài, không lời giải) | Spark RDD Guide (`aggregateByKey`) |
| 4 | MMDS §2.3.1, tr. 30–31 | |
| 5 | MMDS §2.3.2, tr. 32, Hình 2.4 | |
| 6 | MMDS §2.3.10, tr. 39–40; §2.6.1 Ví dụ 2.17, tr. 61–62 | |
| 7 | MMDS §2.3.9, tr. 38–39; §2.6.7, tr. 69–73, Hình 2.11, 2.12 | |
| Đọc thêm | MMDS §2.2.5–2.2.6, tr. 28–30; §2.4.1–2.4.3, tr. 42–48 | DG04 §3.1–3.3, tr. 3–5; CS246 tr. 50–60 |
| Tình huống | SlMMDS tr. 34–35; CS246 tr. 62–63; MMDS §1.3.6, tr. 15–16 | |

Trang in đã kiểm bằng `pdftotext` (chân trang "2.6. COMPLEXITY THEORY FOR MAPREDUCE 71", "… 73"); trang PDF = trang in − 19.

**Lỗi in và chỗ cần lưu ý trong MMDS Chương 2** (không phát hiện lỗi số; ghi vào `review-log.md` khi soạn):
- §2.6.7 (tr. 72–73) gọi "total communication" của một công việc là số cặp Map → Reduce ($2gn^2$, $gn^2$), tức $H$, không tính đầu vào $I$ như định nghĩa §2.5.1; ghi chú nêu rõ ở Mệnh đề 02.38, 02.41 rằng so sánh dùng $H$ (một câu, không câu xuất xứ).
- §2.6.7 dùng $g$ vừa cho số nhóm vừa cho hàm $g(q)$ (số đầu ra một reducer phủ, tr. 71); MMDS dùng $r$ vừa cho tỷ lệ nhân bản (§2.6.1) vừa cho số hàng (Bài 2.3.2); ghi chú dùng $\rho$ cho tỷ lệ nhân bản, không đặt tên cho $g(q)$.
- §2.6.7 giả sử tác vụ Map của công việc 2 chạy trên máy chạy Reduce của công việc 1 nên giữa hai công việc không truyền (tr. 73); ghi chú giữ giả thiết này trong Mệnh đề 02.41.
- Đã tính lại: $q=2Nk$ với $k$ hàng và $k$ cột phủ $k^2=q^2/(4N^2)$ ô; $g=N\sqrt{2/q}$; $2gN^2=2\sqrt2N^3/\sqrt q$; $gN^2=\sqrt2N^3/\sqrt q$; tổng $3\sqrt2N^3/\sqrt q$; một công việc $2N^2\cdot2N^2/q=4N^4/q$ [tính lại ✓]; $3\sqrt2=4{,}243$ (sách ghi 4.24).

## 9. Tình huống áp dụng (GC-DSFA-12) và nhầm lẫn có nguồn (GC11)

### 9.1 Tình huống (≥ 2; một tình huống có giả thiết bị vi phạm thật; ≤ 4 nhãn mỗi tình huống)

- **Tình huống 02.1 (Tổng kích thước trang theo máy chủ)** — giữ TH 02.1 cũ. Nguồn: SlMMDS tr. 34; CS246 tr. 62. Bản ghi (URL, kích thước), khóa là tên máy chủ của URL; Map phát (máy chủ, kích thước), Combine và Reduce cộng (Thuật toán 02.20). Dữ liệu cũ: a.vn 40, b.vn 25, a.vn 15, c.vn 0 → (a.vn, 55), (b.vn, 25), (c.vn, 0) [tính lại ✓]. Nhãn: Bài toán. Thiết kế. Tính. Kiểm tra lại.
- **Tình huống 02.2 (Đếm mọi dãy năm từ)** — giữ TH 02.2 cũ. Nguồn: CS246 tr. 41, 63. Khóa là dãy năm từ liên tiếp; văn bản $\ell_i\ge5$ từ phát $\ell_i-4$ cặp; Combine như đếm từ. Ví dụ số: văn bản 1000 từ phát 996 cặp [tính lại ✓]. Điểm khác đếm từ: số khóa phân biệt lớn hơn nhiều nên Combine giảm ít hơn (một câu, không số liệu không nguồn).
- **Tình huống 02.3 (Nhân ma trận–véc-tơ khi số liên kết vào theo luật lũy thừa)** — mới, **giả thiết bị vi phạm**. Ma trận của đồ thị web: hàng $i$ có phần tử khác 0 tại cột $j$ khi trang $j$ liên kết tới trang $i$, nên số phần tử khác 0 của hàng $i$ là số liên kết vào trang $i$; số liên kết vào theo luật lũy thừa với số mũ khoảng 2,1 (MMDS §1.3.6, tr. 15–16). Giả thiết bị vi phạm: Mệnh đề 02.17 và phép chia đều của Nhận xét 02.18 coi tải các reducer gần bằng nhau; với Thuật toán 02.27 không Combine, reducer của hàng $i$ nhận đúng số liên kết vào của trang $i$ giá trị. Tính (số giả sử, ghi "Giả sử"): một trang có $10^7$ liên kết vào, trung bình 15 mỗi hàng (MMDS tr. 31 chú thích 3: 10–15), $m=1000$ tác vụ Map: reducer của trang đó nhận $10^7$ giá trị, gấp khoảng $6{,}7\cdot10^5$ lần trung bình; có Combine (Thuật toán 02.20) nhận nhiều nhất $m=1000$ giá trị [tính lại ✓: $10^7/15=666\,667$]. Nhãn: Bài toán. Giả thiết bị vi phạm. Tính. Cách sửa. Số mũ 2,1 là của phân phối số liên kết vào; không suy ra số liên kết vào lớn nhất từ nó (số $10^7$ là giả sử).

### 9.2 Nhầm lẫn thường gặp có nguồn (đặt cạnh khối liên quan, không thành mục riêng)

| Nhầm lẫn | Đặt ở | Nguồn nêu điều đúng |
|---|---|---|
| Luôn dùng hàm Reduce làm Combine được | sau Mệnh đề 02.21 (phi ví dụ trung bình) | MMDS §2.2.4, tr. 27 (Reduce kết hợp, giao hoán mới dùng làm combiner); DG04 §4.3, tr. 6 ("typically") |
| `groupByKey` rồi cộng cũng như `reduceByKey` | NX 02.26 (Trong thực hành) | Spark RDD Guide, ghi chú của `groupByKey` |
| Chi phí truyền thông tính cả đầu ra cuối | Định nghĩa 02.2 | MMDS §2.5.1, tr. 54–55; quy ước khác của CS246 tr. 68 |
| Chi phí truyền thông nhỏ thì thời gian thực nhỏ | Nhận xét 02.18 | MMDS §2.5.2, tr. 55–56 |
| Nhiều reducer, reducer nhỏ luôn tốt hơn | Định nghĩa 02.33 | MMDS §2.6.1, tr. 61 (giảm $q$ tăng song song nhưng tăng $\rho$, tức tăng truyền thông) |
| Một công việc luôn rẻ hơn hai công việc | Mệnh đề 02.41 | MMDS §2.6.7, tr. 73; chú thích 6, tr. 39 |

## 10. Gói mã `materials/lec-02/code/` (NT-DSFA-16 (e), GC-DSFA-16, BT-DSFA-9)

Quy ước (như đề xuất của Bài 13 cho câu hỏi mở mục 7 của `NGUYEN-TAC-HOC-PHAN.md`): Python ≥ 3.10, chỉ thư viện chuẩn, tên hàm trùng tên hàm con của giả mã (chữ thường, không dấu, gạch dưới), chú thích tiếng Việt, số in ra dùng dấu chấm của Python (ghi trong README). Mô phỏng tuần tự một công việc trên một máy, có bộ đếm: số cặp Map phát, $I$, $H$ (số cặp tới Reduce), số lần gọi Reduce, kích thước danh sách lớn nhất (để thấy $q$ và lệch tải).

| Tệp | Hàm (trùng tên hàm con) | Khối mã trong ghi chú (`python fold`, 10–30 dòng) |
|---|---|---|
| `mapreduce_mo_phong.py` | `chia_dau_vao`, `chay_map`, `chay_map_co_combine`, `phan_phoi_va_nhom`, `chay_reduce`, `cong_viec_mapreduce` | Mục 2.3 (khoảng 30 dòng); Mục 3.1 `chay_map_co_combine` (khoảng 12) |
| `dem_tu.py` | `map_dem_tu`, `reduce_cong`, `map_trang_thai`, `combine_trang_thai`, `reduce_trung_binh` | Mục 2.3 (khoảng 8); Mục 3.2 (khoảng 14) |
| `ma_tran_vec_to.py` | `map_tich`, `nhan_ma_tran_vec_to`, `chia_dai`, `nhan_theo_dai` | Mục 4.1 (khoảng 15); Mục 5 (khoảng 12) |
| `nhan_ma_tran.py` | `map_nhan_ban`, `reduce_tich_vo_huong`, `nhan_ma_tran_mot_cong_viec`, `map_theo_nhom`, `reduce_khoi`, `nhan_ma_tran_theo_nhom`, `map_khoi_vuong`, `reduce_tong_bo_phan`, `nhan_ma_tran_hai_cong_viec` | Mục 6.2 (khoảng 20); Mục 7.1 (khoảng 12); Mục 7.2 (khoảng 25) |
| `check_practice.py` | khẳng định (`assert`) mọi số của các ví dụ: hai văn bản → 3 cặp, 5 → 4 cặp; trung bình 5; $y=(9,8,9,11)$, $I=32$, 24; $AB$ của VD 02.4; $H$ tại $N=4$: 128, 64, 96; tại $N=2$: 16, 24 | — |
| `README.md` | cách chạy, bảng hàm ↔ thuật toán, liên kết bộ Hadoop | — |

Mã Hadoop Streaming trong ghi chú: `mapper.py` và `reducer.py` của `examples/lec-02/hadoop-compose/` (giữ nguyên tệp; trích trong NX 02.12, khoảng 25 dòng). Bộ `examples/lec-02/hadoop-compose/` và `hadoop-compose.zip` không đổi. Tổng mã trong ghi chú khoảng 220 dòng.

## 11. Bài tập (BT-DSFA-1–11; nguồn duy nhất MMDS Chương 2; không lời giải chính thức, người soạn tự viết và vai rà toán kiểm)

### 11.1 Bài tập cuối mục trong ghi chú (mỗi mục `##` 2–7 một bài)

| Số | Mục | Bài sách (mục, trang) | Ghi chú phát biểu lại (GC3) | Lời giải ngắn để kiểm |
|---|---|---|---|---|
| 02.1 | 2 | MMDS 2.5.1(c), §2.5.4, tr. 59 (thuật toán gộp nhóm §2.3.8, tr. 38) | phát biểu lại một câu: tệp bản ghi $(a,b)$; với mỗi $a$ áp một phép gộp lên danh sách các $b$; không dùng tên phép toán quan hệ | $C=\lvert R\rvert+\lvert R\rvert$ (không Combine); đầu ra không tính |
| 02.2 | 3 | MMDS 2.2.1(a)–(c), §2.2.7, tr. 30 | giữ ba ý | (a) có lệch đáng kể (Zipf); (b) 10 tác vụ: lệch giảm nhiều; 10 000 tác vụ: lệch còn đáng kể; (c) Combine giới hạn mỗi khóa ≤ 100 giá trị, lệch nhỏ |
| 02.3 | 4 | MMDS 2.3.2, §2.3.11, tr. 40 | ma trận $N_1\times N_2$ ($r$, $c$ của sách đổi tên vì $r$ là số tác vụ Reduce) | $v\in\mathbb R^{N_2}$, khóa $i\in\{1..N_1\}$, Map và Reduce như cũ |
| 02.4 | 5 | MMDS 2.5.1(a), tr. 59 | | $I=n+mN/\beta$ (mỗi tác vụ Map đọc một phần của một dải và đoạn $v$ tương ứng), $H=n$ |
| 02.5 | 6 | MMDS 2.5.1(d), tr. 59 | | $I=2N^2$, $H=2N^3$, $C=2N^2+2N^3$ |
| 02.6 | 7 | MMDS 2.6.2(b), §2.6.8, tr. 74 | | từ $\sum q_i^2\ge4N^4$ và $q_i\le q$: $q\sum q_i\ge4N^4$; $\rho=\sum q_i/(2N^2)\ge2N^2/q$ |

Mục 1 không có bài tập sách (mục giới thiệu ba bài toán); câu hỏi tự kiểm tra của Mục 1 có một bài tính.

### 11.2 `exercises.md` (đánh số tiếp; cấu trúc theo Bài 13: mức nhận biết, mức tính toán hoặc chứng minh, mức vận dụng, Thực hành)

| Số | Mức | Bài sách (trang) | Mục, mục tiêu | Ghi chú |
|---|---|---|---|---|
| 02.7 | nhận biết | MMDS 2.3.1(a), tr. 40 (số nguyên lớn nhất) | 2–3; 1, 4 | recitation |
| 02.8 | tính toán hoặc chứng minh | MMDS 2.3.6, tr. 41 (loại bản trùng kết hợp, giao hoán) | 2–3; 2, 4 | phát biểu lại "loại bản trùng" là phép trên tập (một câu); recitation |
| 02.9 | tính toán hoặc chứng minh | MMDS 2.6.2(a), tr. 74 | 7; 6 | dùng hai ý đầu của Nhận xét 02.39 |
| 02.10 | vận dụng | MMDS 2.3.1(c)(d), tr. 40 (tập số không lặp; số số phân biệt) | 2–3; 1, 4 | (d) một hoặc hai công việc; recitation |
| 02.11 | Thực hành | MMDS 2.3.1(a)(c)(d), tr. 40, chạy bằng `cong_viec_mapreduce` | 2–3; 1, 4 | đo $H$ có và không Combine; tùy chọn: chạy trên cụm Hadoop của `examples/lec-02/hadoop-compose/` |
| 02.12 | Thực hành | MMDS 2.5.1(a)(d), tr. 59, đo bằng bộ đếm | 4–6; 3, 5, 6 | so $I$, $H$ đo được với công thức tại $N=4$, $\beta=2$ |
| 02.13 | Thực hành | MMDS 2.5.1(d) và §2.6.7, tr. 59, 69–73 | 6–7; 6 | ba thuật toán nhân ma trận tại $N=12$: một công việc $H=3456$; nhóm $g=3$: $\rho=3$, $q=96$, $H=864$; khối vuông $g=3$: $q=32$, $H=864+432=1296$; một công việc cùng $q=32$ không có (cần $q\ge2N=24$, $\rho\ge2N^2/q=9$, $H\ge2592$) [tính lại ✓] |

Không dùng: MMDS 2.3.1(b) (trung bình cộng; Thuật toán 02.24 đã giải trọn; mục 12, Q6); 2.4.1 (thời gian kỳ vọng khi tác vụ hỏng; thuộc Đọc thêm; mục 12, Q2); 2.3.3–2.3.5, 2.5.1(b), 2.5.2 (phép toán quan hệ). Bài trộn và bài dùng lại kết quả bài trước (BT9): 02.12 (trộn Mục 4–6); dùng lại Bài 01: câu hỏi ôn cuối chương nối Mệnh đề 01.5 (lượt quét) với $I$ của Thuật toán 02.27.

### 11.3 Bản đồ mục tiêu → bài tập (BT-DSFA-7)

| Mục tiêu | Bài |
|---|---|
| 1 lập vết | 02.7, 02.10, 02.11 |
| 2 chứng minh tính đúng | 02.8 (và chứng minh của Mệnh đề 02.13, 02.21 trong câu hỏi tự kiểm tra) |
| 3 chi phí, thời gian | 02.1, 02.4, 02.12 |
| 4 trạng thái gộp | 02.2, 02.7, 02.8, 02.10, 02.11 |
| 5 ma trận–véc-tơ | 02.3, 02.4, 02.12 |
| 6 nhân hai ma trận | 02.5, 02.6, 02.9, 02.13 |

### 11.4 Recitation (10 trang, BT-DSFA-11; bài lấy từ `exercises.md`)

Trang tiêu đề; Bài tập 02.7 (đề, lời giải: Map phát $(k_0,x)$, Combine và Reduce lấy max; vết trên dãy nhỏ do người soạn chọn từ đề); Bài tập 02.8 (đề, hai trang chứng minh kết hợp và giao hoán của hợp tập); Bài tập 02.10 (đề, (c) khóa là chính số nguyên, (d) hai công việc hoặc khóa chung với tập, một trang so chi phí). 1 + 3 + 3 + 3 = 10 trang. Bảng "Bài tập về nhà" của Tổng kết ghi ba bài này "(trên lớp)".

## 12. Câu hỏi mở cho điều phối viên (mỗi câu có phương án đề xuất)

- **Q1. Số hiệu đổi làm hỏng dẫn chiếu ở bài khác** (lec-05 `exercises.md`:329, 345; lec-12 `exercises.md`:593–628; lec-13 `outline.md`:160, 597; lec-03 ghi chú nhiều chỗ). Đề xuất: không sửa trong đợt Bài 02 (lec-12, lec-13 đang có phiên khác); sau khi ghi chú 02 mới được duyệt, điều phối viên sửa theo bảng 7.1 trong một lượt nhỏ cho lec-05, lec-12, lec-13; lec-03 sửa khi dựng lại Bài 03.
- **Q2. MMDS Bài 2.4.1** (cũ là Bài tập 02.4 trong Đọc thêm). Đề xuất: bỏ khỏi bài tập (không mục tiêu nào; nội dung hỏng–chạy lại chỉ còn ở Đọc thêm). Phương án khác: đưa vào `exercises.md` mức vận dụng, ghi "dùng phần Đọc thêm".
- **Q3. Bỏ mô hình băng thông $\lambda+Q/B$ và cận $Q/B$** (Mục 4.4 cũ; ghi chú Bài 03 cũ dẫn MĐ 02.38). Đề xuất: bỏ; Bài 03 khi dựng lại dùng $C$ và thời gian thực theo MMDS §2.5. Phương án khác: giữ một nhận xét ngắn không đánh số trong Đọc thêm.
- **Q4. U2 của `lec-13/outline.md` dẫn "MMDS §2.3.7 … Bài 02" cho kết nối bằng MapReduce**, nhưng Bài 02 mới (như bản cũ) không có phép kết nối. Đề xuất: lec-13 sửa dẫn chiếu thành "MMDS §2.3.7" (không nhắc Bài 02) ở lượt Q1; Bài 02 không thêm phép kết nối (GC-DSFA-1, quyết định 2026-11-11).
- **Q5. Mạch 5 (chia dải) mỏng, 6 trang.** Đề xuất: giữ riêng để đúng khuôn NT-DSFA-14 và để Bài 03 dẫn một mạch. Phương án khác: gộp vào mạch 4 (bảy mạch, khoảng 67 trang).
- **Q6. MMDS Bài 2.3.1(b) (trung bình cộng)** trùng Thuật toán 02.24. Đề xuất: không đưa vào `exercises.md`. Phương án khác: giữ ở mức nhận biết, lời giải dẫn Thuật toán 02.24.
- **Q7. Quy ước gói mã** (câu hỏi mở mục 7 của `NGUYEN-TAC-HOC-PHAN.md`). Đề xuất: theo mục 10 (giống đề xuất Bài 13), điều phối viên ghi thành quyết định khi chốt Bài 13.
- **Q8. Tên bài khác `source.md`** ("MapReduce và ngăn xếp xử lý dữ liệu lớn"). Đề xuất: giữ "Mô hình tính toán MapReduce" (tên cũ trên `index.html`, deck, ghi chú), không đổi `source.md`.

# Bài 04: PageRank theo chủ đề, liên kết rác và HITS — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 04 (bản 2026-09-27 cùng các lượt sửa deck 2026-11-13, còn trong git). Ghi chú cũ `materials/lec-04/lecture-note.md` (24 384 từ `wc -w`, trong đó 185 từ khối mã), `exercises.md` (3 297 từ), gói `materials/lec-04/code/` và deck `lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` (72 trang) là nguồn nội dung đã qua rà soát 2026-11; bản dựng lại giữ nội dung đúng của chúng và đổi thứ tự, độ dài, văn phong theo quy định mới.
>
> Căn cứ: yêu cầu người dùng 2026-12-23 (NT-DSFA-16); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-15, NT-DSFA-16 a–g, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md` BT1–BT13; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `sources/source.md` (dòng Bài 4: "So sánh Topic-Sensitive PageRank, cơ chế xử lý link spam và HITS theo mục tiêu xếp hạng", tiên quyết "Bài 3 và ký hiệu PageRank đã thống nhất", MMDS 3e Chương 5 §5.3–5.5; tình huống "Một điểm PageRank toàn cục không phản ánh mọi ngữ cảnh truy vấn và có thể bị thao túng"); `sources/reference-slides/README.md` hàng 4; mẫu `planning/lec-13/outline.md` và dàn ý mới `planning/lec-03/outline.md` (đã duyệt 2026-12-23).
>
> Người lập: tác tử lập kế hoạch. Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), Chương 5, tệp `sources/textbooks/mmds-3e-ch05-link-analysis.pdf` ("tr. X" là trang in; §5.3 tr.195–199, §5.4 tr.199–204, §5.5 tr.204–208); **SL-MMDS2** = trang chiếu chính thức Chương 5 phần 2, `sources/reference-slides/mmds/ch05-linkanalysis2.pdf` (61 trang, số in ở góc); **CS246** = `sources/reference-slides/stanford-cs246/10-spam.pdf` (73 trang). So sánh cụm: chủ đề (SL-MMDS2 tr.5–11 ≡ CS246 tr.6–14), liên kết rác (SL-MMDS2 tr.22–36 ≡ CS246 tr.42–55), TrustRank và khối lượng rác (SL-MMDS2 tr.37–45 ≡ CS246 tr.56–65), HITS (SL-MMDS2 tr.47–60; CS246 10-spam không có HITS): nội dung trùng, chọn MMDS theo quy tắc học phần; CS246 chỉ dùng cho hai dòng ứng dụng (Pixie tr.20–37, Twitter tr.38–41), ghi `review-log.md`.
>
> **Số hiệu Bài 03** ghi theo dàn ý mới `planning/lec-03/outline.md` §4.2 và §7.2, kèm dấu **[B03 mới]**: ghi chú Bài 03 mới đang được soạn song song; người soạn Bài 04 đối chiếu lại với ghi chú Bài 03 đã duyệt trước khi đẩy (tìm "[B03 mới]"). Không dẫn Nhận xét 03.18 cũ (bản mới bỏ). Mọi con số đánh dấu [tính lại ✓] đã được tính lại bằng phân số đúng trong `scratchpad/lec04/calc/check.py`, `hits.py`, `farm.py`, `dang.py` (2026-12-23); người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16).

## 0. Tóm tắt quyết định

- **Ba bài toán** (giữ ba nhóm nội dung của `source.md` và MMDS §5.3, §5.4, §5.5; mỗi nhóm có đầu vào, đầu ra và giới hạn riêng):
  - Bài toán 1 (xếp hạng theo chủ đề): cho đồ thị web và một tập trang thuộc chủ đề (hay một phân phối trên các trang), tính điểm quan trọng **đối với chủ đề đó** (MMDS §5.3.1, tr.195–196).
  - Bài toán 2 (phát hiện liên kết rác): cho đồ thị web có thể chứa cụm trang dựng để thổi phồng PageRank và một tập nhỏ trang đã được người kiểm là tốt, tính cho mỗi trang một điểm để xếp các trang theo mức nghi vấn (MMDS §5.4, tr.199–203).
  - Bài toán 3 (hai vai trò): tính cho mỗi trang hai điểm, mức là nguồn thông tin tốt và mức trỏ tới nguồn tốt, điểm này xác định điểm kia (MMDS §5.5.1, tr.204–205).
  - Lý do ba bài toán thay cho một: ba đầu ra khác nhau (một véc-tơ theo chủ đề; một thứ tự nghi vấn; hai véc-tơ), ba giới hạn tài nguyên khác nhau (số véc-tơ phải lưu; số trang người kiểm được; hai lượt duyệt cạnh và hai véc-tơ mỗi vòng). Bài toán 2 dùng lại thuật toán của bài toán 1 với một phân phối dịch chuyển khác, nên mạch 4 ngắn hơn ở phần mã giả và dài hơn ở phần tính chất (phân tích cụm thao túng).
- **Thuật toán chính** (vòng đầy đủ bước 5–8):
  - Bài toán 1: **PageRank theo chủ đề** (topic-sensitive PageRank): phép lặp của Thuật toán 03.12 [B03 mới] với phân phối dịch chuyển $v$ đều trên tập chủ đề $S$ thay cho $u$ (MMDS §5.3.2, tr.196–197, Ví dụ 5.10). Lý do: đúng thuật toán của MMDS và SL-MMDS2 tr.8–10; listing chỉ thay một hàm con của Bài 03 (gọi lại `TỔNG-NÚT-CỤT`, `MỘT-VÒNG`, `ĐỘ-THAY-ĐỔI`), định lý co của Bài 03 áp dụng nguyên văn cho mọi $v$, và giới hạn của nó (mỗi phân phối một lần tính đầy đủ) có số rõ để mở cải tiến.
  - Bài toán 2: **TrustRank** = PageRank theo chủ đề với tập dịch chuyển là tập tin cậy $T$ (MMDS §5.4.4, tr.202–203; SL-MMDS2 tr.38–40). Lý do: MMDS trình bày TrustRank là cách thứ nhất chống liên kết rác và khối lượng rác là bước xây trên nó; phần đánh giá có một kết quả mới, đáng giá (Mệnh đề: TrustRank của trang đích không tăng theo số trang hỗ trợ $m$), chứng minh trực tiếp từ phân tích cụm thao túng ở bước 4.
  - Bài toán 3: **HITS** (phép lặp xen kẽ hai lượt cập nhật, chuẩn hóa theo giá trị lớn nhất; MMDS §5.5.2, tr.205–208, Ví dụ 5.15). Lý do: thuật toán duy nhất của MMDS cho bài toán; có hàm con rõ, chạy tay được hai vòng trên đồ thị năm trang của MMDS Hình 5.18, có định lý giới hạn chứng minh được ở trình độ năm 2.
- **Chuỗi cải tiến** (bước 9; vòng ngắn: giới hạn có số → ý tưởng → mã giả gọi lại hàm con → chạy tay → đánh giá):
  - Bài toán 1 (mạch 3): mỗi truy vấn hay mỗi người dùng một phân phối riêng thì mỗi lần cần một lần lặp đầy đủ, $86\cdot(4n+\ell)\approx1{,}2\cdot10^{12}$ phép toán với $n=10^9$, $\ell=10^{10}$, $\beta=4/5$ (số vòng đủ theo cận của Hệ quả 03.16 [B03 mới]), hoặc $8\cdot10^{18}$ byte nếu lưu một véc-tơ cho mỗi người trong $10^9$ người dùng → **ghép các véc-tơ chủ đề tính trước** (MMDS §5.3.3, tr.197–198: tính trước $k$ véc-tơ, ghép theo trọng số chủ đề của truy vấn; SL-MMDS2 tr.11): Mệnh đề tuyến tính theo phân phối dịch chuyển làm phép ghép **đúng**, không xấp xỉ; truy vấn tốn $\Theta(kc)$ cho $c$ trang ứng viên. [tính lại ✓: $86\cdot1{,}4\cdot10^{10}=1{,}204\cdot10^{12}$; $16$ chủ đề lưu $16\cdot8\cdot10^9=1{,}28\cdot10^{11}$ byte.]
  - Bài toán 2 (mạch 5): xếp theo ngưỡng TrustRank đánh dấu nhầm trang tốt ở xa tập tin cậy: trên đồ thị bảy trang với $T=\{\mathrm B,\mathrm D\}$, trang tốt C ($0{,}131$) và A ($0{,}1448$) có TrustRank thấp hơn trang đích Y của cụm ($0{,}1456$), nên mọi ngưỡng bắt được Y đều bắt A và C [tính lại ✓] → **khối lượng rác** $s_i=1-\rho_i/r_i$ (MMDS §5.4.5, tr.203; SL-MMDS2 tr.44–45): so TrustRank với PageRank của **chính trang đó**; trên cùng đồ thị $s_{\mathrm Y}=43/81\approx0{,}53$, $s_{\mathrm P}=863/1395\approx0{,}62$, còn A, C có $s=-0{,}4$, B, D có $s\approx-1{,}47$ [tính lại ✓].
  - Bài toán 3: **không có mạch cải tiến** (MMDS §5.5 không trình bày cải tiến; định lý tốc độ hội tụ của bản cũ, Định lý 04.25 cũ, vào vùng đọc thêm). Câu hỏi mở Q6.
- **Thuật toán phụ:** tính hệ số khuếch đại của cụm thao túng (công thức đóng, không lặp); hai cách chọn tập hạt giống (MMDS §5.4.4 tr.202–203, một đoạn); HITS theo truy vấn (MMDS §5.5 tr.204, một câu trong "Trong thực hành").
- **Ví dụ xuyên suốt** (giữ của ghi chú cũ, VP-DSFA-6; gọi theo đối tượng, không theo mã):
  - "đồ thị bốn trang" A, B, C, D (MMDS Hình 5.1, tr.178; cùng đồ thị của Bài 03) với tập chủ đề $S=\{\mathrm B,\mathrm D\}$ (MMDS Hình 5.15, Ví dụ 5.10), $\beta=4/5$;
  - "đồ thị bảy trang": đồ thị bốn trang có thêm cạnh $\mathrm C\to\mathrm Y$ và cụm thao túng Y (trang đích), P1, P2 (trang hỗ trợ); ghi chú cũ đã dựng và rà soát (Ví dụ 04.6 cũ);
  - "đồ thị năm trang" A–E của MMDS Hình 5.18 (tr.206) cho HITS.
- **Độ dài:** phần chữ khoảng 15 500 từ `wc -w` (nhắm 12 000–16 000, trần 20 000); khối mã khoảng 120 dòng, tính riêng (mục 7.1, 10).
- **Trang chiếu:** dự kiến 68 trang giảng (trần 72, NT-DSFA-16 a) và 12 trang recitation (trần 14); bảy mạch: giới thiệu, ba mạch thuật toán chính, hai mạch cải tiến, Tổng kết (mục 4.3; ≤ 8 theo NT-DSFA-16 d).
- **Gói mã:** viết lại toàn bộ `materials/lec-04/code/` theo NT-DSFA-16 e (hàm trùng tên hàm con, bộ đếm phép toán, kiểm bằng phân số đúng); giữ ba đồ thị mẫu và các con số đã kiểm; thay `hits_student.py` bằng `hits_sinh_vien.py` cho nhiệm vụ thực hành trong `exercises.md` `## Thực hành` (BT-DSFA-9) (mục 10).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

- Tiêu đề cấp một: `# Bài 04 — PageRank theo chủ đề, liên kết rác và HITS` (giữ tên trên `index.html` và tên tệp, NT-DSFA-16 g). "PageRank", "HITS", "TrustRank" là tên riêng của thuật toán, giữ nguyên (mục 5); phần còn lại tiếng Việt (VP-DSFA-10).
- Câu hỏi trung tâm (một câu, một ý, chỉ dùng từ sinh viên có sau Bài 03, VP25; `no-ai-slop` Edit khi đưa vào ghi chú):

  > Khi một điểm PageRank chung cho mọi trang là chưa đủ, làm thế nào xếp hạng trang theo chủ đề, chống trang dựng liên kết giả và tách hai vai trò của một trang?

  Câu dài (≈ 35 âm tiết) vì ba bài toán; phương án gọn cho đoạn mở (storyboard chọn): "Làm thế nào dùng liên kết để xếp hạng trang theo chủ đề, chống thao túng và tách hai vai trò của trang?" "Trang uy tín", "khối lượng rác", "tập tin cậy" là từ mới nên không vào câu hỏi. Số liệu ($16$ chủ đề, $10^9$ trang, hệ số khuếch đại $3{,}6$) đi vào đoạn mở Mục 1.
- Danh sách đối tượng của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu):
  - dịch chuyển về một tập trang thuộc chủ đề thay cho mọi trang;
  - ghép các véc-tơ chủ đề tính trước khi trả lời một truy vấn;
  - cụm trang dựng để thổi phồng điểm của một trang đích, và điểm tin cậy lan từ các trang đã kiểm;
  - so điểm tin cậy với PageRank của chính trang để tìm trang có điểm đến từ thư rác;
  - hai điểm của mỗi trang, điểm này tính từ điểm kia.
- Luận điểm bìa đề xuất (NT11, ≤ 22 âm tiết, storyboard chốt): "Đổi nơi dịch chuyển hay tách hai vai trò cho ba cách xếp hạng mới." (16 âm tiết). Điều kiện (cùng $\beta$, bù nút cụt theo $u$, giả thiết cách ly gần đúng) vào ghi chú diễn giả.

## 2. Ba bài toán (bước 1–4)

### 2.1 Bài toán 1: xếp hạng theo chủ đề

- **Đầu vào:** đồ thị web $G=(V,E)$, $n=\lvert V\rvert$, $\ell=\lvert E\rvert$ (quy ước ký hiệu ở mục 6.3, Q3); hệ số đi theo liên kết $\beta\in(0,1)$; tập chủ đề $S\subseteq V$, $S\neq\emptyset$, hay tổng quát một phân phối dịch chuyển $v$ trên $V$.
- **Đầu ra:** véc-tơ $r^*_v$ là điểm cố định duy nhất của $F_v(r)=\beta M_0r+\beta\,\delta(r)\,u+(1-\beta)v$ (phần điểm nút cụt bù đều theo $u$ như Bài 03; dịch chuyển theo $v$); thứ tự trang theo $r^*_v$.
- **Giới hạn tài nguyên:** một véc-tơ tốn $8n$ byte và một lần lặp đầy đủ; không thể tính một véc-tơ cho mỗi người dùng hay mỗi truy vấn: $10^9$ người dùng × $8\cdot10^9$ byte $=8\cdot10^{18}$ byte [tính lại ✓]; số chủ đề $k$ nhỏ (MMDS dùng 16 chủ đề cấp một của danh mục DMOZ, §5.3.3 tr.197; SL-MMDS2 tr.11): $16\cdot8\cdot10^9=1{,}28\cdot10^{11}$ byte; bản cũ so $8\cdot10^{18}$ với $2{,}56\cdot10^{11}$ byte (gấp đôi, người soạn kiểm lý do: có thể tính cả véc-tơ làm việc) được tỷ số $3{,}125\cdot10^7$ [tính lại ✓ phép chia; nên dùng một quy ước rõ, đề xuất so $8\cdot10^{18}$ với $1{,}28\cdot10^{11}$: $6{,}25\cdot10^7$].
- **Ví dụ (bước 2), có số:** đồ thị bốn trang, $S=\{\mathrm B,\mathrm D\}$, $v=(0,1/2,0,1/2)$, $\beta=4/5$; PageRank chung $r^*_u=(9/28,19/84,19/84,19/84)$ (Ví dụ 03.11 [B03 mới]) đặt A đầu; theo chủ đề $r^*_v=(9/35,59/210,19/105,59/210)$ đặt B, D đầu (MMDS Ví dụ 5.10, tr.197) [tính lại ✓]. Câu truy vấn mơ hồ "jaguar" (MMDS tr.195) hay "Trojan" (SL-MMDS2 tr.7) dẫn nhu cầu; dùng một ví dụ, ghi chú chọn MMDS.
- **Ứng dụng thực tế (bước 3):** bảng U1 ở mục 2.4.
- **Tính chất (bước 4; Mục 1.1 của ghi chú, kèm chứng minh ngắn):**
  - (T1) $F_v$ giữ phân phối khi $v$ là phân phối (một dòng từ đoạn sau Định nghĩa 03.10: cột của $\bar M$ có tổng 1, $\sum_i v_i=1$);
  - (T2) khi không có nút cụt nào tới được từ $S$, trang không tới được từ $S$ có điểm 0 (tập $U$ các trang tới được từ $S$ nhận toàn bộ phần dịch chuyển và không có cạnh ra khỏi $U$, nên $F_v$ giữ tổng trên $U$ bằng 1; chứng minh ba dòng). Ví dụ: đồ thị bảy trang bỏ cạnh $\mathrm C\to\mathrm Y$, $S=\{\mathrm B,\mathrm D\}$: Y, P1, P2 có điểm 0, bốn trang đầu giữ $(9/35,59/210,19/105,59/210)$ [suy từ (T2) và Ví dụ 5.10 ✓]. Đây là cơ sở của giả thiết cách ly gần đúng ở bài toán 2; phản ví dụ khi có nút cụt: phần bù theo $u$ đưa điểm tới mọi trang (Q7);
  - (T3) chỉ phần dịch chuyển đổi theo chủ đề: $M_0$, nút cụt và $\beta$ dùng chung cho mọi chủ đề, nên dữ liệu đồ thị lưu một lần.

### 2.2 Bài toán 2: phát hiện liên kết rác

- **Đầu vào:** đồ thị web $G$, $\beta$; một tập nhỏ $T\subseteq V$ các trang người kiểm đã xác nhận là tốt (tập tin cậy; MMDS §5.4.4 tr.202; SL-MMDS2 tr.38–39); PageRank chung $r$ của Bài 03.
- **Đầu ra:** một điểm cho mỗi trang (TrustRank $\rho$; rồi khối lượng rác $s$) và thứ tự rà soát: trang nghi vấn nhất đứng đầu.
- **Giới hạn tài nguyên:** người kiểm chỉ xem được một số ít trang (SL-MMDS2 tr.38: "expensive task, so we must make seed set as small as possible"); người dựng cụm điều khiển mọi trang trong cụm và thêm được bao nhiêu trang hỗ trợ cũng được, nhưng chỉ thêm được liên kết từ trang ngoài cụm qua các trang cho phép người dùng đăng nội dung (MMDS §5.4.1 tr.199–200: ba vùng trang).
- **Ví dụ (bước 2), có số:** đồ thị bảy trang: đồ thị bốn trang, thêm $\mathrm C\to\mathrm Y$ (một bình luận trên trang C), $\mathrm Y\to\mathrm P_1,\mathrm P_2$, $\mathrm P_1,\mathrm P_2\to\mathrm Y$; $\beta=4/5$; PageRank $r^*=(3/29,19/203,19/203,19/203,9/29,31/203,31/203)$: trang đích Y có $9/29\approx0{,}310$, cao nhất đồ thị, gấp $3$ lần A ($3/29$) [tính lại ✓].
- **Ứng dụng thực tế (bước 3):** bảng U2 ở mục 2.4.
- **Tính chất (bước 4; Mục 4.1 của ghi chú, chứng minh đầy đủ, giữ của bản cũ):**
  - (S1) Định nghĩa cụm thao túng (trang đích, $m$ trang hỗ trợ, phần đóng góp từ ngoài $x$, $b=(1-\beta)/n$; MMDS §5.4.2 tr.200–201, Hình 5.16).
  - (S2) Mệnh đề điểm trang đích: $p=\beta y/m+b$, $y=x+\beta mp+b$, nên $y=\dfrac{x+\beta mb+b}{1-\beta^2}$ (Mệnh đề 04.10 cũ, chứng minh đầy đủ). Đồ thị bảy trang: $x=\tfrac45\cdot\tfrac12\cdot r^*_{\mathrm C}=38/1015$, $b=1/35$, $m=2$: $y=9/29$, $p=31/203$ [tính lại ✓].
  - (S3) Hệ quả hệ số khuếch đại: $y=\dfrac{x}{1-\beta^2}+\dfrac{\beta}{1+\beta}\cdot\dfrac mn+\dfrac{1}{n(1+\beta)}$; với $\beta=0{,}85$: $1/(1-\beta^2)=400/111\approx3{,}60$, $\beta/(1+\beta)=17/37\approx0{,}46$ (MMDS Ví dụ 5.11 tr.201 cho $3{,}6$ và $0{,}46$ và bỏ số hạng cuối; mục 8.2 b). Đồ thị bảy trang: ba số hạng $190/1827$, $8/63$, $5/63$ [tính lại ✓]; $10^6$ trang hỗ trợ trong $10^9$ trang cho trang đích phần $\approx0{,}46\cdot10^{-3}$, gấp $\approx4{,}6\cdot10^5$ điểm trung bình $10^{-9}$ [tính lại ✓].
  - (S4) Cụm không nhận được điểm từ trang ngoài cụm nếu trang ngoài cụm không trỏ tới nó: cơ sở của giả thiết cách ly gần đúng (trang tốt hiếm khi trỏ tới trang rác; SL-MMDS2 tr.38) dùng ở thuật toán chính.

### 2.3 Bài toán 3: xếp hạng theo hai vai trò

- **Đầu vào:** đồ thị $G$ (toàn bộ hay đồ thị con của các trang liên quan tới một truy vấn, MMDS §5.5 tr.204); ma trận kề $L$, $L_{ij}=1$ khi $i\to j$.
- **Đầu ra:** hai véc-tơ không âm: điểm uy tín $a$ (authority) và điểm trung tâm $h$ (hub), thỏa $a\propto L^{\mathsf T}h$, $h\propto La$ (MMDS §5.5.1–5.5.2, tr.204–205).
- **Giới hạn tài nguyên:** mỗi vòng đọc danh sách cạnh hai lần (theo chiều xuôi và chiều ngược); bộ nhớ $L$ và $L^{\mathsf T}$ dạng danh sách cộng hai véc-tơ; số vòng.
- **Ví dụ (bước 2):** trang khoa của một trường liệt kê các môn học (trang trung tâm) và trang các môn học (trang uy tín) (MMDS Ví dụ 5.13, tr.204); đồ thị năm trang (MMDS Hình 5.18): PageRank không phân biệt được hai vai trò; con số: một vòng HITS cho $a^1=(1/2,1,1,1,1/2)$, $h^1=(1,1/2,1/6,2/3,0)$ [tính lại ✓]: B, C, D là trang uy tín, A là trang trung tâm.
- **Ứng dụng thực tế (bước 3):** bảng U3 ở mục 2.4.
- **Tính chất (bước 4; Mục 6.1 của ghi chú):**
  - (H1) hai phương trình định nghĩa có dạng ma trận $a=\mu L^{\mathsf T}h$, $h=\lambda La$; thế vào nhau: $h\propto LL^{\mathsf T}h$, $a\propto L^{\mathsf T}La$ (SL-MMDS2 tr.58; MMDS tr.205);
  - (H2) $L$ chỉ có 0, 1: khác $M_0$ của PageRank ở chỗ không chia cho bậc ra (Nhận xét 04.18 cũ: $M_0^{\mathsf T}$ khác $L$; số $M_0\mathbf 1$ không là $\mathbf 1$) — giữ một câu và một con số;
  - (H3) không chuẩn hóa thì giá trị tăng không giới hạn: từ $h^0=\mathbf 1$ trên đồ thị năm trang, $h_{\mathrm A}=6,29,139$ sau ba vòng; $a^3=(12,49,49,41,1)$, $h^3=(139,53,1,98,0)$ [tính lại ✓]; chia cho phần tử lớn nhất cho đúng $a^3$, $h^3$ đã chuẩn hóa của mục 3.5, nên chuẩn hóa chỉ đổi thang đo, không đổi hướng (MMDS tr.205).

### 2.4 Ứng dụng thực tế (bước 3; mỗi nhận định có nguồn; không số liệu hiệu năng)

Nguồn web đã kiểm bằng WebFetch ngày 2026-12-23 (đánh dấu "đã kiểm"); "cần kiểm" là nguồn người soạn phải đối chiếu trước khi dùng hoặc bỏ dòng. Trong ghi chú, U1–U3 nằm ở đoạn ứng dụng của Mục 1.1–1.3; mỗi `##` tối đa một khối "Trong thực hành" (GC-DSFA-13). Trích dẫn tại chỗ theo GC25; trên deck nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo".

**U1. Bài toán 1: xếp hạng theo chủ đề** (Mục 1.1; "Trong thực hành" Mục 2 và Mục 3)

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| Máy tìm kiếm (mô tả của giáo trình) | tính trước một véc-tơ cho mỗi chủ đề trong 16 chủ đề cấp một của danh mục DMOZ; chọn chủ đề theo lựa chọn của người dùng, theo phân loại câu truy vấn hay theo ngữ cảnh (trang đang xem, lịch sử truy vấn, dấu trang) | MMDS §5.3.3, tr.197–198; SL-MMDS2 tr.11 |
| NetworkX (thư viện Python) | hàm `pagerank` nhận tham số `personalization` (từ điển nút → trọng số), "mặc định là phân phối đều"; tham số `dangling` mặc định gán cạnh ra của nút cụt **theo véc-tơ cá nhân hóa** — khác quy tắc bù theo $u$ của học phần (Nhận xét "Trong thực hành" Mục 3, phản ví dụ tuyến tính mục 3.2) | `https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.link_analysis.pagerank_alg.pagerank.html` (đã kiểm) |
| Neo4j Graph Data Science | "Personalized PageRank" lệch về tập `sourceNodes`; tài liệu nêu nó "thường là một phần của hệ gợi ý"; `dampingFactor` 0,85 | `https://neo4j.com/docs/graph-data-science/current/algorithms/page-rank/` (đã kiểm) |
| Twitter, dịch vụ gợi ý tài khoản nên theo dõi (WTF) | bước đầu tính "vòng tin cậy" của một người dùng bằng một phép đi bộ ngẫu nhiên lấy người đó làm tâm, "tương tự PageRank cá nhân hóa", có xác suất quay về điểm xuất phát | Gupta, Goel, Lin, Sharma, Wang, Zadeh (2013), "WTF: The Who to Follow Service at Twitter", WWW 2013, §5.1 (đã kiểm, bản `https://web.stanford.edu/~rezab/papers/wtf_overview.pdf`); CS246 tr.38–41 |
| Pinterest, hệ gợi ý Pixie | nhiều phép đi bộ ngẫu nhiên ngắn có khởi động lại từ các ghim của truy vấn, đếm số lần ghé mỗi ghim; thời gian phụ thuộc tổng số bước, không phụ thuộc kích thước đồ thị | Eksombatchai và cộng sự (2018), "Pixie: A System for Recommending 3+ Billion Items to 200+ Million Users in Real-Time", WWW 2018, §3.1, Thuật toán 1 (đã kiểm); CS246 tr.20–37 |

Không dùng số người dùng, số ghim hay độ trễ của Pixie, WTF trong chữ sinh viên đọc (tên bài báo chứa số; chỉ ghi ở tài liệu tham khảo).

**U2. Bài toán 2: phát hiện liên kết rác** (Mục 1.2; "Trong thực hành" Mục 4 và Mục 5)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| Google Search, chính sách thư rác | "liên kết rác" là việc tạo liên kết tới hay từ một trang chủ yếu để thao túng thứ hạng tìm kiếm; ví dụ: mua bán liên kết, trao đổi liên kết quá mức, tạo liên kết tự động, bình luận diễn đàn chứa liên kết tối ưu hóa | `https://developers.google.com/search/docs/essentials/spam-policies`, mục "Link spam" (đã kiểm) |
| Google Search, đánh dấu liên kết ra | đề nghị gắn giá trị `ugc` cho liên kết trong nội dung người dùng tạo như bình luận, bài diễn đàn: đúng loại "trang cho phép người dùng đăng nội dung" của MMDS §5.4.1 | `https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links` (đã kiểm) |
| Máy tìm kiếm (mô tả của giáo trình) | hai hướng: tìm cấu trúc cụm thao túng (cuộc đua không hồi kết với người dựng cụm), hay sửa định nghĩa điểm để tự hạ điểm trang rác: TrustRank và khối lượng rác | MMDS §5.4.3, tr.202 |
| TrustRank (bài báo gốc) | lan điểm tin cậy từ tập hạt giống người kiểm | Gyöngyi, Garcia-Molina, Pedersen (2004), "Combating Web Spam with TrustRank", VLDB 2004, tr.576–587 (MMDS tài liệu [4]; cần kiểm trang nếu dẫn nội dung ngoài MMDS) |
| Khối lượng rác (bài báo gốc) | ước lượng phần PageRank đến từ trang rác | Gyöngyi, Berkhin, Garcia-Molina, Pedersen (2006), "Link Spam Detection Based on Mass Estimation", VLDB 2006, tr.439–450 (MMDS tài liệu [3]; cần kiểm) |

Câu MMDS tr.203 "nhiều khả năng các máy tìm kiếm ngày nay làm việc này thường xuyên, nên PageRank ta biết thực ra là một dạng TrustRank" là phỏng đoán của sách: nếu dùng, dẫn tại chỗ như nhận định của MMDS (GC25), không viết thành sự thật (mục 8.2 d).

**U3. Bài toán 3: hai vai trò** (Mục 1.3; "Trong thực hành" Mục 6)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| NetworkX | hàm `hits` tính bằng phép lặp lũy thừa, "không bảo đảm hội tụ"; `max_iter=100`, `tol=1e-08`, `nstart`; `normalized=True` chuẩn hóa theo **tổng** (khác chuẩn hóa theo giá trị lớn nhất của MMDS; cùng hướng véc-tơ) | `https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.link_analysis.hits_alg.hits.html` (đã kiểm) |
| Neo4j Graph Data Science | thủ tục HITS: điểm uy tín "ước lượng tầm quan trọng của nút", điểm trung tâm "ước lượng giá trị các quan hệ của nút tới nút khác"; `hitsIterations` mặc định 20; cần chỉ mục cạnh ngược | `https://neo4j.com/docs/graph-data-science/current/algorithms/hits/` (đã kiểm) |
| Twitter WTF | bước thứ hai dùng SALSA, "cùng họ thuật toán đi bộ ngẫu nhiên với PageRank và HITS", trên đồ thị hai phía: bên trái là các tài khoản trong vòng tin cậy (vai trung tâm), bên phải là các tài khoản họ theo dõi (vai uy tín); xếp bên phải làm gợi ý | Gupta và cộng sự (2013), §5.2 (đã kiểm) |
| HITS theo truy vấn | thiết kế gốc chạy cùng lúc xử lý truy vấn, chỉ trên các trang trả về | MMDS §5.5, tr.204; Kleinberg (1999), "Authoritative Sources in a Hyperlinked Environment", *J. ACM* 46(5), 604–632 |

Câu MMDS tr.204 về máy tìm kiếm Ask là phỏng đoán ("there is reason to believe"): không dùng (mục 8.2 d).

## 3. Thuật toán (bước 5–9)

Quy ước chung: tên hàm con trong mã giả viết HOA-NỐI-GẠCH; hàm Python cùng tên không dấu, chữ thường, gạch dưới (GC29, NT-DSFA-16 e). Mỗi listing ≤ 20 dòng (NT-DSFA-14 "Mật độ trang listing"). Gọi lại nguyên văn các hàm con của Bài 03: `TỔNG-NÚT-CỤT(G, r)`, `MỘT-VÒNG(G, r)` (trả $z=M_0r$), `ĐỘ-THAY-ĐỔI(r, r')` (chuẩn $\ell_1$) [B03 mới: Thuật toán 03.6, Định nghĩa 03.10, Thuật toán 03.12]. Chi phí đếm bằng số phép cộng–nhân–chia–so sánh trên số thực (mô hình Định nghĩa 01.13).

### 3.1 Thuật toán chính bài toán 1: PageRank theo chủ đề (vòng đầy đủ, mạch 2, Mục 2)

- **Vai:** chính. **Nguồn:** MMDS §5.3.2, tr.196–197, Ví dụ 5.10, Hình 5.15; SL-MMDS2 tr.8–10 (CS246 tr.8–13 tương đương; chọn MMDS).
- **Ý tưởng (bước 5):** người lướt ngẫu nhiên của Bài 03, khi dịch chuyển, chỉ tới một trang của $S$ (chọn đều trong $S$); trang gần $S$ theo liên kết được thăm nhiều hơn. Tương tự Thuật toán 03.12 [B03 mới], khác ở một số hạng: $(1-\beta)v$ thay cho $(1-\beta)u$; phần bù nút cụt vẫn chia đều theo $u$ (giữ quy ước của Bài 03; MMDS không có nút cụt trong ví dụ nên không quy định, mục 8.2 c).
- **Công thức (ghi chú: Định nghĩa; deck: nhãn số hạng NT31):** $F_v(r)=\underbrace{\beta M_0r}_{(1)}+\underbrace{\beta\delta(r)u}_{(2)}+\underbrace{(1-\beta)v}_{(3)}$: (1) đi theo liên kết, (2) bù nút cụt, (3) dịch chuyển về chủ đề. Màu `\tA`…`\tC` giữ cho ba đại lượng trong cả deck (NT32).
- **Mã giả (bước 6; ~16 dòng, hai thủ tục):**
  - `PAGERANK-THEO-CHỦ-ĐỀ(G, β, v, τ, K)`: $r\leftarrow v$ (điểm đầu theo MMDS Ví dụ 5.10; định lý co cho phép mọi điểm đầu là phân phối); lặp $t=0,\dots,K-1$: $r'\leftarrow$ `MỘT-VÒNG-THEO-CHỦ-ĐỀ(G, r, β, v)`; $\Delta\leftarrow$ `ĐỘ-THAY-ĐỔI(r, r')`; $r\leftarrow r'$; nếu $\Delta\le\tau$ trả $(r,t+1)$; hết vòng trả $(r,K)$.
  - `MỘT-VÒNG-THEO-CHỦ-ĐỀ(G, r, β, v)`: $\delta\leftarrow$ `TỔNG-NÚT-CỤT(G, r)`; $z\leftarrow$ `MỘT-VÒNG(G, r)`; với mỗi $i$: $r'_i\leftarrow\beta z_i+\beta\delta/n+(1-\beta)v_i$; trả $r'$.
  - Nhãn bước dùng chung (GC29): **[khởi tạo] [chia điểm] [bù và dịch chuyển] [đo thay đổi] [dừng]**.
- **Chạy tay (ngay sau mã giả; đồ thị bốn trang, $S=\{\mathrm B,\mathrm D\}$, $\beta=4/5$; bảng một hàng mỗi vòng; khớp MMDS Ví dụ 5.10 nhân mẫu số):**

  | $t$ | $r^t$ | $\Delta_{t}=\lVert r^{t+1}-r^t\rVert_1$ |
  |---|---|---|
  | 0 | $(0,1/2,0,1/2)$ | $4/5$ |
  | 1 | $(1/5,3/10,1/5,3/10)$ | $4/25$ |
  | 2 | $(7/25,41/150,13/75,41/150)$ | $8/125$ |
  | 3 | $(31/125,71/250,23/125,71/250)$ | $16/625$ |

  Điểm cố định $r^*_v=(9/35,59/210,19/105,59/210)$ [tính lại ✓]; MMDS ghi các vòng $(2,3,2,3)/10$, $(42,41,26,41)/150$, $(62,71,46,71)/250$ và giới hạn $(54,59,38,59)/210$: khớp [tính lại ✓]. Bản số thực dừng sau 8 vòng với $\tau=10^{-3}$, 21 vòng với $\tau=10^{-8}$ [tính lại ✓]. $r^4=(163/625,1049/3750,337/1875,1049/3750)$ (cho câu tự kiểm tra).
- **Cài đặt (bước 7):** ghi chú: hàm `mot_vong_theo_chu_de`, `pagerank_theo_chu_de` (≈ 25 dòng, gập), gọi `tong_nut_cut`, `mot_vong`, `do_thay_doi` chép từ gói Bài 03 (mục 10); deck: điểm cần chú ý (phần bù theo $u$, phần dịch chuyển theo $v$; $v$ lưu thưa khi $\lvert S\rvert\ll n$; dùng `Fraction` để kiểm số tay).
- **Đánh giá (bước 8):**
  - Bất biến và tính đúng (Mệnh đề; chứng minh từ Mệnh đề 03.13 [B03 mới]): sau mỗi vòng $r$ là phân phối; nếu $\Delta=0$ thì $r=r^*_v$.
  - Hội tụ (Định lý; chứng minh nén: $F_v(x)-F_v(y)=\beta\bar M(x-y)$ không chứa $v$, nên Bổ đề 03.14 và Định lý 03.15 [B03 mới] áp dụng nguyên văn): $F_v$ co với hệ số $\beta$, điểm cố định duy nhất, $\lVert r^t-r^*_v\rVert_1\le2\beta^t$, $\lVert r^{t+1}-r^*_v\rVert_1\le\beta\Delta_t/(1-\beta)$ (Định lý 04.5 cũ). Ví dụ: $\Delta_1=4/25$ cho cận $16/25$ của sai số $r^2$; sai số thật $8/175$, nhỏ hơn cận 14 lần [tính lại ✓]. Không viết "hội tụ nhanh hơn" từ cận (bài học Bài 12–13).
  - Chi phí mỗi vòng: [bù và dịch chuyển] gồm tổng nút cụt $n$, `MỘT-VÒNG` $n+\ell$, cộng ba số hạng $n$; [đo thay đổi] $n$: tổng $4n+\ell$, khớp $4n+m$ của Thuật toán 03.12 [B03 mới] (bản cũ ghi $3n+\ell$, Q7); bộ nhớ $16n$ byte hai véc-tơ cộng $8\lvert S\rvert$ cho $v$ thưa, cộng danh sách kề. (v2: tách *phần bù* và *dịch chuyển*, mỗi vòng $5n+\ell$; xem Q7)
  - **Giới hạn có số mở mạch 3:** truy vấn "jaguar" của người dùng quan tâm thể thao cần một $v$ khác; tính lại cho mỗi truy vấn: $86(4n+\ell)\approx1{,}2\cdot10^{12}$ phép toán ($n=10^9$, $\ell=10^{10}$, 86 vòng đủ theo cận với $\beta=4/5$, Ví dụ 03.11 [B03 mới]); lưu mỗi người dùng một véc-tơ: $8\cdot10^{18}$ byte [tính lại ✓].
- **Phản ví dụ giữ (một, có số; GC28 bỏ phần còn lại):** $v=(0,1,0,1)$ không phải phân phối: tổng điểm sau một vòng từ $v$ là 2 (Mệnh đề 04.4 cũ). Hai phản ví dụ "cập nhật tại chỗ" và "không bù" của bản cũ bỏ (đã có ở Bài 03).

### 3.2 Cải tiến bài toán 1: ghép các véc-tơ chủ đề tính trước (vòng ngắn, mạch 3, Mục 3)

- **Giới hạn mở:** $1{,}2\cdot10^{12}$ phép toán cho mỗi truy vấn hay $8\cdot10^{18}$ byte cho mỗi người dùng (mục 3.1).
- **Ý tưởng:** tính trước $k$ véc-tơ $r^*_{v_1},\dots,r^*_{v_k}$ cho $k$ chủ đề (16 chủ đề DMOZ); khi truy vấn đến, xác định trọng số chủ đề $w$ (lựa chọn của người dùng, phân loại truy vấn, ngữ cảnh) và trả $\sum_kw_kr^*_{v_k}$ cho các trang ứng viên (MMDS §5.3.3, tr.197–198, bốn bước; §5.3.4, tr.199: "trộn các véc-tơ theo tỷ lệ"; SL-MMDS2 tr.11). Câu hỏi then chốt: phép trộn này có đúng là PageRank theo chủ đề của phân phối $\sum_kw_kv_k$ không. Có, khi mọi véc-tơ dùng cùng $\beta$ và cùng quy tắc bù theo $u$.
- **Kết quả nền (Mệnh đề tuyến tính, chứng minh đầy đủ ba dòng; Mệnh đề 04.6 cũ):** với $w_k\ge0$, $\sum_kw_k=1$: $r^*_{\sum_kw_kv_k}=\sum_kw_kr^*_{v_k}$. Chứng minh: $F_v(r)=\beta\bar Mr+(1-\beta)v$ tuyến tính theo cặp $(r,v)$ và $\bar M$ không phụ thuộc $v$; áp $F_{\sum w_kv_k}$ vào $\sum w_kr^*_{v_k}$ được chính nó; điểm cố định duy nhất (Định lý của mục 3.1).
- **Phản ví dụ giữ (một, có số):** bù nút cụt theo $v$ (mặc định của NetworkX, U1): đồ thị bốn trang có C là nút cụt (biến thể C cụt của Bài 03), $\beta=1/2$, $v_{\mathrm A}=(1,0,0,0)$, $v_{\mathrm C}=(0,0,1,0)$: trung bình hai véc-tơ cho A điểm $3/10$, tính trực tiếp với $v=(1/2,0,1/2,0)$ cho $18/47$; với bù theo $u$ hai cách cùng cho $(1/3,5/36,7/18,5/36)$ [tính lại ✓ `dang.py`]. Phản ví dụ khác $\beta$ của bản cũ ($39/140$ so với $42/140$) bỏ khỏi thân bài; người soạn có thể đưa vào câu tự kiểm tra sau khi tính lại.
- **Mã giả:** `TRẢ-LỜI-TRUY-VẤN(R, w, C)`: với mỗi trang ứng viên $i\in C$: $s_i\leftarrow\sum_kw_kR[k][i]$; trả các trang của $C$ theo $s$ giảm dần. Pha tính trước: với mỗi chủ đề $k$: $R[k]\leftarrow$ `PAGERANK-THEO-CHỦ-ĐỀ(G, β, v_k, τ, K)` (gọi lại nguyên văn).
- **Chạy tay (đồ thị bốn trang; hai chủ đề tính trước $S_1=\{\mathrm C\}$ và $S_2=\{\mathrm B,\mathrm D\}$, $\beta=4/5$):** $R[1]=(12/35,16/105,37/105,16/105)$, $R[2]=(9/35,59/210,19/105,59/210)$; truy vấn có $w=(1/2,1/2)$: $s=(3/10,13/60,4/15,13/60)$; giải trực tiếp với $v=(0,1/4,1/2,1/4)$ cho cùng kết quả [tính lại ✓ `combo.py`]. Thứ tự A, C, B = D: khác cả hai véc-tơ thành phần (C đứng đầu ở $R[1]$, B, D đứng đầu ở $R[2]$). Số phép toán truy vấn: $c(2k-1)=4\cdot3=12$ với $c=4$, $k=2$.
- **Đánh giá:** tính đúng = Mệnh đề tuyến tính; chi phí (Mệnh đề 04.7 cũ, đếm): tính trước $k\cdot K\cdot(5n+\ell)$, với $k=16$, $K=86$: $16\cdot86\cdot1{,}5\cdot10^{10}\approx2{,}06\cdot10^{13}$ phép toán, làm một lần (v2: phần dịch chuyển $(1-\beta)v_i$ thêm $n$ phép mỗi vòng); bộ nhớ $8kn=1{,}28\cdot10^{11}$ byte; mỗi truy vấn $c(2k-1)$ phép toán, $\Theta(kc)$, không phụ thuộc $n$.
- **Giới hạn còn lại (một câu, không mở mạch mới):** chỉ trả lời được phân phối nằm trong bao lồi của $k$ véc-tơ chủ đề; sở thích hẹp hơn chủ đề (một trang, một người) cần phép đi bộ ngẫu nhiên riêng — các hệ Pixie, WTF ở U1 làm như vậy; câu hỏi mở Q2 (Monte Carlo).
- "Trong thực hành" Mục 3 (Nhận xét): MMDS bốn bước và ba cách chọn chủ đề cho truy vấn; NetworkX `personalization` và `dangling` (U1); một câu: phân loại trang theo từ đặc trưng (MMDS §5.3.4) cần độ đo tương đồng của tập từ — không trỏ tới bài sau (GC-DSFA-16, không câu điều hướng).

### 3.3 Thuật toán chính bài toán 2: TrustRank (vòng đầy đủ, mạch 4, Mục 4)

- **Vai:** chính. **Nguồn:** MMDS §5.4.4, tr.202–203; SL-MMDS2 tr.38–43 (giả thiết cách ly gần đúng tr.38; ngưỡng tr.39; "tin cậy giảm theo khoảng cách" và "tin cậy chia theo cạnh ra" tr.41; hai cân nhắc chọn tập hạt giống tr.42). CS246 tr.56–61 tương đương; chọn MMDS.
- **Tính chất mở thuật toán (bước 4, mục 2.2 S1–S4):** cụm thao túng nhân phần đóng góp từ ngoài với $1/(1-\beta^2)$ và cộng phần tỷ lệ với $m/n$; phần sau do **dịch chuyển đều** đưa vào $m$ trang hỗ trợ. Nếu dịch chuyển chỉ về các trang tốt, phần sau biến mất.
- **Ý tưởng (bước 5):** chọn tập hạt giống, người kiểm giữ lại các trang tốt thành tập tin cậy $T$; chạy PageRank theo chủ đề với $v_T$ đều trên $T$; điểm $\rho$ (TrustRank) lan từ $T$ theo liên kết, giảm theo khoảng cách và chia theo bậc ra (SL-MMDS2 tr.41). Giả thiết cách ly gần đúng: trang tốt hiếm khi trỏ tới trang rác (MMDS tr.202; SL-MMDS2 tr.38). Hai cách chọn hạt giống (MMDS tr.202–203): người kiểm xem các trang PageRank cao nhất; hoặc chọn miền có kiểm soát thành viên (`.edu`, `.gov`, `.mil` và miền tương ứng của các nước).
- **Mã giả (bước 6; ~8 dòng):** `TRUSTRANK(G, T, β, τ, K)`: với mỗi $i$: $v_i\leftarrow1/\lvert T\rvert$ nếu $i\in T$, ngược lại $0$; trả `PAGERANK-THEO-CHỦ-ĐỀ(G, β, v, τ, K)`. Nhãn dùng chung: **[tập tin cậy] [lan tin cậy]**. Một listing ngắn; phần trang dành cho tính chất (S2, S3) và đánh giá.
- **Chạy tay (đồ thị bảy trang, $T=\{\mathrm B,\mathrm D\}$, $\beta=4/5$, thứ tự A, B, C, D, Y, P1, P2; bắt đầu từ $v_T$):**

  | $t$ | $\rho^t$ | $\Delta_{t-1}$ |
  |---|---|---|
  | 0 | $(0,1/2,0,1/2,0,0,0)$ | — |
  | 1 | $(1/5,3/10,1/5,3/10,0,0,0)$ | $4/5$ |
  | 2 | $(1/5,41/150,13/75,41/150,2/25,0,0)$ | $4/25$ |
  | 3 | $(67/375,197/750,61/375,197/750,26/375,4/125,4/125)$ | $16/125$ |

  Tin cậy tới Y sau hai bước (qua C), tới P1, P2 sau ba bước [tính lại ✓ `farm.py`]. Điểm cố định $\rho=(21/145,67/290,19/145,67/290,38/261,76/1305,76/1305)\approx(0{,}145;\,0{,}231;\,0{,}131;\,0{,}231;\,0{,}146;\,0{,}058;\,0{,}058)$ [tính lại ✓]. So với PageRank: Y từ $0{,}310$ (đứng đầu) xuống $0{,}146$.
- **Cài đặt (bước 7):** hàm `trustrank` (≈ 8 dòng) gọi `pagerank_theo_chu_de`; deck: điểm cần chú ý ($v_T$ lưu thưa; dùng cùng $\beta$ với PageRank để so ở mạch 5).
- **Đánh giá (bước 8):**
  - Tính đúng và hội tụ: hệ quả trực tiếp của mục 3.1 (một dòng).
  - **Mệnh đề mới (TrustRank của trang đích; chứng minh đầy đủ, nâng từ Bài tập 04.7(b) cũ):** giả thiết như Mệnh đề cụm thao túng, thêm: $T$ không chứa trang nào của cụm. Khi đó phần dịch chuyển vào trang đích và trang hỗ trợ bằng 0, nên $y_\rho=x_\rho/(1-\beta^2)$, $p_\rho=\beta y_\rho/m$; $y_\rho$ **không tăng theo $m$**. Đồ thị bảy trang: $x_\rho=\tfrac45\cdot\tfrac12\cdot\rho_{\mathrm C}=38/725$, $y_\rho=(38/725)/(9/25)=38/261$, $p_\rho=76/1305$: trùng điểm cố định [tính lại ✓].
  - Ý nghĩa bằng số: PageRank của Y gồm ba phần $190/1827+8/63+5/63$, trong đó $8/63+5/63=13/63\approx0{,}206$ đến từ dịch chuyển đều vào cụm; TrustRank xóa đúng phần này [tính lại ✓: $190/1827+13/63=9/29$].
  - Chi phí: như PageRank theo chủ đề, $4n+\ell$ mỗi vòng, cộng công người kiểm cho $\lvert T\rvert$ trang.
  - **Giới hạn có số mở mạch 5:** xếp theo ngưỡng TrustRank (SL-MMDS2 tr.39, "giải pháp 1"): thứ tự tăng dần P1 = P2 ($0{,}058$) < C ($0{,}131$) < A ($0{,}145$) < Y ($0{,}146$) < B = D ($0{,}231$); ngưỡng nào bắt được Y cũng bắt A và C, hai trang tốt ở xa $T$ hơn [tính lại ✓]. Nguyên nhân: TrustRank thấp có hai lý do khác nhau, "ở xa $T$" và "là rác"; điểm một mình không tách được hai lý do.
- **Tình huống giả thiết bị vi phạm** (Tình huống 04.3, mục 9.1): $T$ chứa trang C có ô bình luận; MMDS tr.202 nói trang như vậy không được coi là tin cậy.

### 3.4 Cải tiến bài toán 2: khối lượng rác (vòng ngắn, mạch 5, Mục 5)

- **Giới hạn mở:** A, C bị bắt cùng Y khi dùng ngưỡng TrustRank.
- **Ý tưởng:** đo phần PageRank của một trang **không** đến từ tập tin cậy: $s_i=(r_i-\rho_i)/r_i=1-\rho_i/r_i$, với $r$ là PageRank đều và $\rho$ là TrustRank, cùng $\beta$ (MMDS §5.4.5, tr.203; SL-MMDS2 tr.44–45). Trang có $s_i$ gần 1 có điểm chủ yếu từ nơi tập tin cậy không tới: nghi vấn; $s_i$ âm: trang nhận nhiều tin cậy hơn mức trung bình. So với TrustRank: chia cho PageRank của chính trang nên khử được yếu tố "ở xa".
- **Mã giả (~8 dòng):** `KHỐI-LƯỢNG-RÁC(G, T, β, τ, K)`: $r\leftarrow$ `PAGERANK-THEO-CHỦ-ĐỀ(G, β, u, τ, K)`; $\rho\leftarrow$ `TRUSTRANK(G, T, β, τ, K)`; với mỗi $i$: $s_i\leftarrow1-\rho_i/r_i$; trả $s$. ($r_i>0$ vì $\beta<1$, dịch chuyển đều.) Nhãn: **[PageRank] [TrustRank] [so sánh]**.
- **Chạy tay (đồ thị bảy trang, $T=\{\mathrm B,\mathrm D\}$, $\beta=4/5$; bảng một hàng mỗi trang: $r_i$, $\rho_i$, $s_i$):** $s=(-2/5,\,-279/190,\,-2/5,\,-279/190,\,43/81,\,863/1395,\,863/1395)\approx(-0{,}40;\,-1{,}47;\,-0{,}40;\,-1{,}47;\,0{,}53;\,0{,}62;\,0{,}62)$ [tính lại ✓]. Ngưỡng $s>0$ bắt đúng Y, P1, P2; A, C có $s<0$.
- **Đánh giá:**
  - Tính chất: $\sum_ir_is_i=\sum_i(r_i-\rho_i)=0$ (hai phân phối), nên khối lượng rác không thể dương ở mọi trang (một dòng) [tính lại ✓].
  - Cùng $\beta$ là điều kiện: MMDS Ví dụ 5.12 (Hình 5.17) dùng PageRank $\beta=1$ của Ví dụ 5.2 làm nền với TrustRank $\beta=4/5$, cho $0{,}229$, $-0{,}264$, $0{,}186$; cùng $\beta=4/5$ cho $(1/5,-23/95,1/5,-23/95)$ trên đồ thị bốn trang, $T=\{\mathrm B,\mathrm D\}$ (mục 8.2 a) [tính lại ✓]. Giữ một câu và một con số; chi tiết vào lời giải Bài tập 04.4.
  - Chi phí: hai lần PageRank theo chủ đề và $n$ phép chia: $2K(4n+\ell)+n$.
  - Giới hạn còn lại (một câu): $s$ phụ thuộc $T$; tập tin cậy chỉ chứa trang gần cụm hay chứa trang có ô bình luận làm sai thứ tự (Tình huống 04.2, 04.3).
- "Trong thực hành" Mục 5: Google đề nghị đánh dấu liên kết trong nội dung người dùng bằng `ugc` (U2) — đúng loại trang mà giả thiết cách ly gần đúng phải loại khỏi $T$.

### 3.5 Thuật toán chính bài toán 3: HITS (vòng đầy đủ, mạch 6, Mục 6)

- **Vai:** chính. **Nguồn:** MMDS §5.5.2, tr.205–208, Ví dụ 5.14–5.15, Hình 5.18–5.20; SL-MMDS2 tr.47–60 (tr.55 thuật toán, tr.56–58 dạng véc-tơ và trị riêng, tr.60 so sánh PageRank–HITS). CS246 10-spam không có HITS; chọn MMDS.
- **Ý tưởng (bước 5):** điểm uy tín của trang là tổng điểm trung tâm của các trang trỏ tới nó; điểm trung tâm của trang là tổng điểm uy tín của các trang nó trỏ tới; lặp hai lượt xen kẽ, sau mỗi lượt chia cho phần tử lớn nhất (MMDS tr.205). Tương tự phép lặp lũy thừa của Bài 03, khác ở ba chỗ: hai véc-tơ thay cho một; liên kết không chia cho bậc ra (ma trận $L$ thay cho $M_0$); chuẩn hóa theo giá trị lớn nhất thay cho giữ tổng 1. Một câu từ SL-MMDS2 tr.60: PageRank đánh giá một liên kết từ $u$ theo liên kết **vào** $u$; HITS đánh giá theo các liên kết **ra** khác của $u$.
- **Mã giả (bước 6; ~18 dòng; deck: thủ tục chính một trang, bốn hàm con một trang):**
  - `HITS(G, τ, K)`: $h\leftarrow\mathbf 1$; lặp $t=0,\dots,K-1$: $a\leftarrow$ `CHUẨN-HÓA-MAX(LƯỢT-UY-TÍN(G, h))`; $h'\leftarrow$ `CHUẨN-HÓA-MAX(LƯỢT-TRUNG-TÂM(G, a))`; $\Delta\leftarrow$ `ĐỘ-THAY-ĐỔI-MAX(h, h')`; $h\leftarrow h'$; nếu $\Delta\le\tau$ trả $(h,a,t+1)$; hết vòng trả $(h,a,K)$.
  - `LƯỢT-UY-TÍN(G, h)`: $a\leftarrow0$; với mỗi cạnh $i\to j$: $a_j\leftarrow a_j+h_i$; trả $a$.
  - `LƯỢT-TRUNG-TÂM(G, a)`: $h\leftarrow0$; với mỗi cạnh $i\to j$: $h_i\leftarrow h_i+a_j$; trả $h$.
  - `CHUẨN-HÓA-MAX(z)`: $M\leftarrow\max_iz_i$; trả $z/M$ (cần $M>0$).
  - `ĐỘ-THAY-ĐỔI-MAX(h, h')`: trả $\max_i\lvert h'_i-h_i\rvert$.
  - Nhãn dùng chung: **[lượt uy tín] [lượt trung tâm] [chuẩn hóa] [đo thay đổi] [dừng]**. Cả hai lượt duyệt cùng một danh sách cạnh, không cần lập $L^{\mathsf T}$ riêng (khác Neo4j, U3).
- **Chạy tay (đồ thị năm trang: $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm E$; $\mathrm D\to\mathrm B,\mathrm C$; E là nút cụt; MMDS Hình 5.18, Ví dụ 5.15; bảng hai vòng, mỗi lượt một hàng):**

  | Lượt | trước chuẩn hóa | sau chuẩn hóa |
  |---|---|---|
  | uy tín, vòng 1 | $(1,2,2,2,1)$ | $a^1=(1/2,1,1,1,1/2)$ |
  | trung tâm, vòng 1 | $(3,3/2,1/2,2,0)$ | $h^1=(1,1/2,1/6,2/3,0)$ |
  | uy tín, vòng 2 | $(1/2,5/3,5/3,3/2,1/6)$ | $a^2=(3/10,1,1,9/10,1/10)$ |
  | trung tâm, vòng 2 | $(29/10,6/5,1/10,2,0)$ | $h^2=(1,12/29,1/29,20/29,0)$ |

  $\Delta_0=1$, $\Delta_1=23/174\approx0{,}13$; $a^3=(12/49,1,1,41/49,1/49)$, $h^3=(1,53/139,1/139,98/139,0)$ [tính lại ✓ `hits.py`, `hnonorm.py`]. Bản số thực dừng sau 7 vòng với $\tau=10^{-3}$ [tính lại ✓]. Nút cụt E không cản phép lặp (MMDS Ví dụ 5.14, một câu).
- **Cài đặt (bước 7):** hàm `luot_uy_tin`, `luot_trung_tam`, `chuan_hoa_max`, `do_thay_doi_max`, `hits` (≈ 30 dòng, gập); deck: điểm cần chú ý (khởi tạo $h=\mathbf 1$, không khởi tạo $a=0$ như gói cũ; thứ tự lượt uy tín trước; dùng $a$ vừa chuẩn hóa cho lượt trung tâm).
- **Đánh giá (bước 8; giữ chứng minh của bản cũ, rút gọn):**
  - Mệnh đề chuẩn hóa xác định (04.20 cũ): nếu $G$ có ít nhất một cạnh thì mọi phép chia trong `CHUẨN-HÓA-MAX` có $M>0$ (từ $h^0=\mathbf 1$ và quy nạp: mỗi lượt có ít nhất một phần tử dương). Bỏ hai phản ví dụ, giữ một câu "đồ thị không cạnh".
  - Bổ đề hướng (04.21 cũ): $h^t=N\big((LL^{\mathsf T})^th^0\big)$, $a^t=N\big(L^{\mathsf T}h^{t-1}\big)$, với $N(z)=z/\max_iz_i$; chứng minh quy nạp: chuẩn hóa chỉ nhân với số dương, đổi thứ tự với phép nhân ma trận.
  - Định lý giới hạn (04.22 cũ; chứng minh đầy đủ bằng khai triển theo véc-tơ riêng của ma trận đối xứng $LL^{\mathsf T}$; nguồn đối chiếu Blum, Hopcroft, Kannan, *Foundations of Data Science*, §3.7 tr.51–52): nếu trị riêng lớn nhất $\lambda_1$ của $LL^{\mathsf T}$ đơn và $h^0=\mathbf 1$ có thành phần khác 0 theo véc-tơ riêng $\psi_1$ (đúng khi $\psi_1\ge0$, $\psi_1\ne0$) thì $h^t\to N(\psi_1)$, $a^t\to N(L^{\mathsf T}\psi_1)$. Đồ thị năm trang: $\lambda_1=(5+\sqrt{21})/2\approx4{,}7913$ (nghiệm của $\nu^2-5\nu+1=0$; các trị riêng khác $2,1,(5-\sqrt{21})/2,0$); $h^*=(1,(\sqrt{21}-1)/10,0,(\sqrt{21}-1)/5,0)\approx(1;\,0{,}358;\,0;\,0{,}717;\,0)$; $a^*\approx(0{,}209;\,1;\,1;\,0{,}791;\,0)$ [tính lại ✓]. MMDS tr.207–208 cho cùng giới hạn ($h$: $1;0{,}3583;0;0{,}7165;0$; $a$: $0{,}2087;1;1;0{,}7913;0$) và cùng phương trình $\nu^2-5\nu+1=0$ qua $LL^{\mathsf T}$ (khớp ✓); Hình 5.20 là hai vòng đầu, khớp bảng chạy tay.
  - Phản ví dụ giữ (một): $\lambda_1$ không đơn: hai thành phần rời nhau cùng cấu trúc ($LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$): giới hạn phụ thuộc $h^0$ (Định lý 04.22 cũ).
  - Chi phí mỗi vòng: hai lượt $2(n+\ell)$, hai chuẩn hóa $4n$, đo thay đổi $2n$: $8n+2\ell$ [đếm theo mã giả]; bộ nhớ ba véc-tơ $24n$ byte cộng danh sách cạnh. So với một vòng PageRank $4n+\ell$: gấp đôi.
  - Sai số theo vòng trên đồ thị năm trang (khoảng cách max tới $h^*$): $0{,}167$; $0{,}056$; $0{,}023$ sau vòng 1, 2, 3; tỷ số gần $\lambda_2/\lambda_1=5-\sqrt{21}\approx0{,}417$ [tính lại ✓] — một câu dẫn sang vùng đọc thêm.
- **Không có mạch cải tiến** (Q6). Giới hạn ghi ở Tổng kết bằng một dòng: hội tụ chậm khi $\lambda_2/\lambda_1$ gần 1; giới hạn không duy nhất khi $\lambda_1$ bội.
- "Trong thực hành" Mục 6 (Nhận xét): HITS theo truy vấn (MMDS tr.204); NetworkX chuẩn hóa theo tổng, cùng hướng (U3); SALSA của Twitter dùng hai vai trò trên đồ thị hai phía (U3).

### 3.6 Thuật toán và kết quả phụ (đọc thêm, GC-DSFA-15)

- **Tốc độ hội tụ của HITS** (Định lý 04.25 cũ, Blum–Hopcroft–Kannan Định lý 3.11; Ví dụ 04.14 cũ: $\kappa=\lambda_2/\lambda_1=5-\sqrt{21}\approx0{,}4174$, 9 vòng): giữ nguyên nội dung đã rà soát, rút còn ≈ 450 từ; người soạn tính lại $\eta\approx0{,}7242$ và số vòng.
- **Ba biến thể cụm thao túng** (MMDS Bài 5.4.1): **không** đưa vào thân bài (đã là bài tập 04.6, 04.7 trong `exercises.md`); bản cũ có đoạn "bỏ điều kiện" với hệ số $3{,}60\to\approx1{,}57$: bỏ (GC28).
- **Hai cân nhắc khi chọn tập hạt giống** (SL-MMDS2 tr.42: ít trang để người kiểm, đủ để mọi trang tốt tới được bằng đường ngắn): một câu trong Mục 4, không vào đọc thêm.

## 4. Bố cục ghi chú và ánh xạ sang mạch trang chiếu

### 4.1 Đề mục `##`/`###` (GC-DSFA-2, GC-DSFA-16; ≤ 4 `###` mỗi `##`, GC30)

| `##`/`###` | Nội dung (bước NT-DSFA-14) | `note-topic-id` | Mạch |
|---|---|---|---|
| Mở đầu, Mục tiêu, Tiên quyết (kết thúc "Câu hỏi ôn nhanh."), Bảng ký hiệu | câu hỏi trung tâm, năm đối tượng | — | 1 |
| **1. Ba bài toán xếp hạng liên kết** | đoạn mở theo GC-DSFA-3: kết quả Bài 03 (Định lý 03.15(b), Ví dụ 03.11), ba trường hợp có số, hình cấu trúc chương và câu đọc hình | lec-04-topic-01 | 1 |
| 1.1 Xếp hạng theo chủ đề | bài toán 1 (bước 1–3): bài toán, Ví dụ 04.1, Định nghĩa 04.1 ($F_v$, PageRank theo chủ đề), kiểm $r^*_v$ trên bốn trang, ứng dụng | lec-04-topic-02 | 1 |
| 1.2 Liên kết rác và cụm thao túng | bài toán 2 (bước 1–3): ba vùng trang, bài toán, Ví dụ 04.2 (đồ thị bảy trang), Định nghĩa 04.2 (cụm thao túng, dạng đơn giản), ứng dụng | lec-04-topic-03 | 1 |
| 1.3 Hai vai trò của một trang | bài toán 3 (bước 1–3): trang danh mục–môn học, bài toán, Ví dụ 04.3 (đồ thị năm trang), ứng dụng | lec-04-topic-04 | 1 |
| **2. Xếp hạng theo chủ đề: PageRank theo chủ đề** | bước 4–8 bài toán 1 | lec-04-topic-05 | 2 |
| 2.1 Tính chất của bài toán xếp hạng theo chủ đề | Mệnh đề 04.3 ($F_v$ giữ phân phối) | lec-04-topic-06 | 2 |
| 2.2 Ý tưởng và mã giả | người lướt dịch chuyển về $S$; Thuật toán 04.4 + Ví dụ 04.4 (chạy tay) | lec-04-topic-07 | 2 |
| 2.3 Cài đặt | hàm Python gập | lec-04-topic-08 | 2 |
| 2.4 Tính đúng, hội tụ và chi phí | Mệnh đề 04.5, Định lý 04.6, Ví dụ 04.5, Mệnh đề 04.7 (chi phí $5n+\ell$), Bài tập 04.1 | lec-04-topic-09 | 2 |
| **3. Ghép các véc-tơ chủ đề tính trước** | bước 9 bài toán 1 (vòng ngắn) | lec-04-topic-10 | 3 |
| 3.1 Tính tuyến tính theo phân phối dịch chuyển | Mệnh đề 04.8, Ví dụ 04.6 (phản ví dụ bù theo $v$) | lec-04-topic-11 | 3 |
| 3.2 Tính trước và trả lời truy vấn | Thuật toán 04.9, Ví dụ 04.7, Mệnh đề 04.10, Nhận xét 04.11, Bài tập 04.2 | lec-04-topic-12 | 3 |
| **4. Phát hiện liên kết rác: TrustRank** | bước 4–8 bài toán 2 | lec-04-topic-13 | 4 |
| 4.1 Tính chất của cụm thao túng | Mệnh đề 04.12 (trang đích), Hệ quả 04.13 (khuếch đại), Ví dụ 04.8, Mệnh đề 04.14 (trang không tới được), Ví dụ 04.9 | lec-04-topic-14 | 4 |
| 4.2 Tập tin cậy và giả thiết cách ly gần đúng | tập hạt giống, Định nghĩa 04.15, giả thiết cách ly | lec-04-topic-15 | 4 |
| 4.3 Thuật toán và chạy tay | Thuật toán 04.16, Ví dụ 04.10 (bảy trang), hàm Python gập | lec-04-topic-16 | 4 |
| 4.4 TrustRank của cụm thao túng | Mệnh đề 04.17, Ví dụ 04.11, giới hạn ngưỡng, Nhận xét 04.18, Bài tập 04.3 | lec-04-topic-17 | 4 |
| **5. Khối lượng rác** | bước 9 bài toán 2 (vòng ngắn; không `###`): Định nghĩa 04.19, Thuật toán 04.20, Ví dụ 04.12, Mệnh đề 04.21, Nhận xét 04.22, Bài tập 04.4 | lec-04-topic-18 | 5 |
| **6. Xếp hạng theo hai vai trò: HITS** | bước 4–8 bài toán 3 | lec-04-topic-19 | 6 |
| 6.1 Ma trận kề và chuẩn hóa | Định nghĩa 04.23 ($L$, $N$, hai vai trò), so với $M_0$, ba vòng không chuẩn hóa | lec-04-topic-20 | 6 |
| 6.2 Ý tưởng và mã giả | hai lượt, chuẩn hóa max; Thuật toán 04.24 + Ví dụ 04.13 (hai vòng) | lec-04-topic-21 | 6 |
| 6.3 Cài đặt | hàm Python gập, Nhận xét 04.25 | lec-04-topic-22 | 6 |
| 6.4 Tính đúng, giới hạn và chi phí | Mệnh đề 04.26, Bổ đề 04.27, Định lý 04.28, Ví dụ 04.14, 04.15, Mệnh đề 04.29 ($8n+2\ell$), Bài tập 04.5 | lec-04-topic-23 | 6 |
| Đọc thêm (vùng gập): tốc độ hội tụ của HITS | Định lý 04.30, Ví dụ 04.16 | lec-04-topic-24 | — |
| Tình huống áp dụng (04.1 mười sáu chủ đề; 04.2 khối lượng rác trên đồ thị bảy trang với hai tập tin cậy; 04.3 tập tin cậy chứa trang có ô bình luận, giả thiết bị vi phạm) | GC-DSFA-12 | lec-04-topic-25 | 7 (nhắc số) |
| Tóm tắt chương (bảy gạch đầu dòng, bảng so sánh năm thuật toán, câu hỏi ôn cuối chương) | GC-DSFA-14 | lec-04-topic-26 | 7 |
| Bài tập củng cố (một dòng trỏ `exercises.md`), Hướng dẫn đọc thêm và tài liệu tham khảo (ghi công `http://www.mmds.org`) | | — | 7 |

Mỗi `##` từ 1 tới 6 có một khối "**Câu hỏi tự kiểm tra.**" với lời giải gập (GC27); bài tập cuối mục (mục 11.1) đặt trước khối tự kiểm tra. Mục 1 chỉ có bài toán, ví dụ và ứng dụng của ba bài toán; tính chất của mỗi bài toán mở đầu mục thuật toán chính (2.1, 4.1, 6.1). Mục 2, 4, 6 là ba vòng đầy đủ; Mục 3 và Mục 5 là vòng ngắn "giới hạn có số → ý tưởng → mã giả (gọi lại hàm con) → chạy tay → đánh giá". Bảng so sánh cũ (Mục 6 cũ, 1 323 từ) rút thành một bảng trong Tóm tắt.

### 4.2 Đánh số kết quả dự kiến (GC19: một bộ đếm chung cho định nghĩa, mệnh đề, bổ đề, định lý, hệ quả, thuật toán, nhận xét; bộ đếm riêng cho Ví dụ, Bài tập, Tình huống)

Số hiệu theo ghi chú v2 (2026-12-23):

- Mục 1: Ví dụ 04.1 (một véc-tơ mỗi người dùng), Định nghĩa 04.1 (phân phối dịch chuyển, $F_v$, PageRank theo chủ đề); Ví dụ 04.2 (đồ thị bảy trang), Định nghĩa 04.2 (cụm thao túng, dạng đơn giản); Ví dụ 04.3 (đồ thị năm trang, một cặp lượt không chuẩn hóa).
- Mục 2: Mệnh đề 04.3 ($F_v$ giữ phân phối; 2.1), Thuật toán 04.4 (PAGERANK-THEO-CHỦ-ĐỀ), Ví dụ 04.4 (chạy tay), Mệnh đề 04.5 (tính đúng), Định lý 04.6 (co, cận sai số), Ví dụ 04.5 ($16/25$ và $8/175$), Mệnh đề 04.7 (chi phí $5n+\ell$), Bài tập 04.1.
- Mục 3: Mệnh đề 04.8 (tuyến tính), Ví dụ 04.6 (phản ví dụ bù theo $v$), Thuật toán 04.9 (TRẢ-LỜI-TRUY-VẤN), Ví dụ 04.7 (hai chủ đề), Mệnh đề 04.10 (chi phí), Nhận xét 04.11 (trong thực hành), Bài tập 04.2.
- Mục 4: Mệnh đề 04.12 (điểm trang đích; 4.1), Hệ quả 04.13 (hệ số khuếch đại), Ví dụ 04.8 ($\beta=0{,}85$; $10^6$ trang hỗ trợ), Mệnh đề 04.14 (trang không tới được từ tập dịch chuyển), Ví dụ 04.9 (bỏ cạnh $\mathrm C\to\mathrm Y$), Định nghĩa 04.15 (tập tin cậy, TrustRank), Thuật toán 04.16 (TRUSTRANK), Ví dụ 04.10 (chạy tay bảy trang), Mệnh đề 04.17 (TrustRank của trang đích), Ví dụ 04.11 (hai cách tính điểm của Y), Nhận xét 04.18 (trong thực hành), Bài tập 04.3.
- Mục 5: Định nghĩa 04.19 (khối lượng rác), Thuật toán 04.20 (KHỐI-LƯỢNG-RÁC), Ví dụ 04.12 (chạy tay), Mệnh đề 04.21 ($\sum_ir^*_is_i=0$), Nhận xét 04.22 (cùng $\beta$), Bài tập 04.4.
- Mục 6: Định nghĩa 04.23 (ma trận kề, chuẩn hóa, hai vai trò; 6.1), Thuật toán 04.24 (HITS), Ví dụ 04.13 (chạy tay), Nhận xét 04.25 (trong thực hành), Mệnh đề 04.26 (chuẩn hóa xác định), Bổ đề 04.27 (hướng), Định lý 04.28 (giới hạn), Ví dụ 04.14 (trị riêng đồ thị năm trang), Ví dụ 04.15 ($\lambda_1$ bội), Mệnh đề 04.29 (chi phí), Bài tập 04.5.
- Đọc thêm: Định lý 04.30, Ví dụ 04.16. Tình huống 04.1–04.3 (bộ đếm riêng, GC-DSFA-11).
- Mục 3 của tệp này ghi số theo kế hoạch v1 (trước khi chuyển tính chất sang 2.1, 4.1, 6.1); số đúng là danh sách trên.

### 4.3 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch", NT-DSFA-16 a–d)

Mạch 1 giới thiệu cả ba bài toán (bước 1–3); bài toán 1 và 2 mỗi bài toán một mạch "tên bài toán + thuật toán chính" và một mạch cải tiến; bài toán 3 một mạch; mạch cuối "Tổng kết"; recitation sau Tổng kết. Bảy mạch (NT-DSFA-16 d: ≤ 8; `CLAUDE.md` 5–7). Số trang dự kiến; storyboard chốt.

| Mạch | Tiêu đề mạch (danh từ, khác trang nội dung đầu) | Mục ghi chú | Nội dung chính (bước) | "Câu hỏi:" NT33 (đáp trên mặt trang) | Hình (mục 13) | Trang | Phút |
|---|---|---|---|---|---|---|---|
| 1 | Ba bài toán xếp hạng liên kết | mở đầu, 1.1–1.3 (bước 1–3) | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; hai thứ hạng trên bốn trang, ứng dụng; đồ thị bảy trang (Y đứng đầu), ứng dụng; hai vai trò trên năm trang, ứng dụng | trắc nghiệm: trang nào đứng đầu PageRank trên đồ thị bảy trang (A, B, Y, P1)? | H1, H2, H3 | 10 | 14 |
| 2 | Xếp hạng theo chủ đề: PageRank theo chủ đề | 2 (2.1 tính chất) | $F_v$ có nhãn ba số hạng; người lướt dịch chuyển về $S$; mã giả; chạy tay (fragment); điểm cần chú ý; tính đúng và Định lý co (ý tưởng chứng minh: $v$ triệt tiêu trong hiệu); cận $16/25$ và sai số $8/175$; chi phí $5n+\ell$; giới hạn có số | kết quả cụ thể: tổng điểm sau một vòng từ $v=(0,1,0,1)$ (2, không phải phân phối) | H4, H5 | 12 | 20 |
| 3 | Ghép các véc-tơ chủ đề tính trước | 3 | giới hạn $1{,}2\cdot10^{12}$; ý tưởng; Mệnh đề tuyến tính; phản ví dụ bù theo $v$; mã giả; chạy tay $w=(1/2,1/2)$; chi phí tính trước và truy vấn | trắc nghiệm: ghép hai véc-tơ tính với $\beta$ khác nhau có cho PageRank theo chủ đề của phân phối ghép không? | H6 | 7 | 12 |
| 4 | Chống liên kết rác: TrustRank | 4 (4.1 tính chất) | cụm thao túng (hình), Mệnh đề trang đích, hệ số $3{,}6$ và $0{,}46$; ý tưởng tin cậy và cách ly gần đúng; mã giả; chạy tay ba vòng (fragment); Mệnh đề TrustRank của trang đích; ba phần của $y$; giới hạn ngưỡng | kết quả cụ thể: $y_\rho$ khi tăng $m$ từ 2 lên 2000 (không đổi) | H7, H8, H9 | 13 | 26 |
| 5 | Khối lượng rác | 5 | giới hạn mở (A, C dưới Y); ý tưởng $s=1-\rho/r$; mã giả; bảng $r,\rho,s$; tổng có trọng số bằng 0; cùng $\beta$ | trắc nghiệm: ngưỡng $s>0$ bắt những trang nào? | H10 | 7 | 12 |
| 6 | Hai vai trò của trang: HITS | 6 (6.1 ma trận kề, chuẩn hóa) | hai vai trò (hình), $L$ và hai phương trình; so với PageRank; mã giả hai trang; chạy tay hai vòng (fragment); điểm cần chú ý; Bổ đề hướng, Định lý giới hạn (ý tưởng chứng minh), trị riêng $4{,}79$; chi phí $8n+2\ell$ | kết quả cụ thể: điểm trung tâm của E (0, vì E không trỏ tới đâu) | H11, H12, H13 | 13 | 28 |
| 7 | Tổng kết | tóm tắt, tình huống | bảng kết quả; bảng thuật toán (cột: thuật toán, đầu vào, bảo đảm, chi phí); vấn đề trung tâm (trả lời có điều kiện, nhắc 16 chủ đề và hệ số $3{,}6$); câu hỏi tự kiểm tra (fragment); tài liệu tham khảo; nối sang Bài 05 một dòng | — | — | 6 | 8 |
| R | Bài tập (recitation) | `exercises.md` | MMDS 5.4.1 (a, c), 5.4.1 (b), 5.5.2 (mục 11.4) | — | H14, H15 | 12 | 60 |

Tổng 68 trang giảng (trần 72) + 12 trang recitation (trần 14). Mỗi mạch nội dung có ít nhất một hình (NT29) và đúng một ví dụ tính được từng bước (NT23): mạch 2 bảng bốn vòng trên đồ thị bốn trang; mạch 3 ghép hai chủ đề; mạch 4 TrustRank ba vòng trên đồ thị bảy trang; mạch 5 bảng $r,\rho,s$ cùng đồ thị; mạch 6 hai vòng HITS trên đồ thị năm trang. Mạch 1 chỉ dùng kết quả một dòng (không chạy tay). Nếu storyboard vượt 72: chuyển phản ví dụ bù theo $v$ (mạch 3) và ví dụ $10^6$ trang hỗ trợ (mạch 4) sang ghi chú diễn giả trước khi cắt nội dung khác.

## 5. Bảng thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10; tiếng Anh trong ngoặc ở lần đầu)

| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| PageRank, TrustRank, HITS | PageRank, TrustRank, HITS (hyperlink-induced topic search) | tên riêng của thuật toán, giữ nguyên (VP-DSFA-10: tên riêng không dịch) |
| PageRank theo chủ đề | topic-sensitive PageRank | giữ của bản cũ |
| phân phối dịch chuyển; tập dịch chuyển, tập chủ đề | teleport distribution; teleport set | thống nhất với "bước dịch chuyển" của Bài 03 mới |
| hệ số đi theo liên kết $\beta$ | damping factor | như Bài 03 |
| PageRank cá nhân hóa | personalized PageRank | chỉ ở ứng dụng (U1) |
| đi bộ ngẫu nhiên có khởi động lại | random walk with restarts | chỉ ở ứng dụng (U1) |
| danh mục DMOZ | Open Directory (DMOZ) | MMDS tr.197 |
| truy vấn; trang ứng viên | query; candidate page | |
| liên kết rác; thư rác theo từ | link spam; term spam | "thư rác theo từ" như Bài 03 |
| cụm thao túng | spam farm | giữ của bản cũ (13 lần, đã rà soát); Bài 03 mới ghi "trại thư rác" một lần (Q8) |
| trang đích; trang hỗ trợ | target page; supporting page | |
| trang không thể tác động; trang có thể tác động; trang của người dựng cụm | inaccessible pages; accessible pages; own pages | MMDS §5.4.1 |
| hệ số khuếch đại | (amplification factor) | thuật ngữ của học phần cho $1/(1-\beta^2)$ |
| tập hạt giống; tập tin cậy | seed set; trusted set | |
| giả thiết cách ly gần đúng | approximate isolation | SL-MMDS2 tr.38 |
| khối lượng rác | spam mass | |
| trang uy tín; điểm uy tín | authority; authority score | giữ của bản cũ; gói mã cũ ghi "điểm thẩm quyền": bỏ |
| trang trung tâm; điểm trung tâm | hub; hubbiness | giữ của bản cũ |
| ma trận kề | adjacency matrix (MMDS: link matrix $L$) | phân biệt với "ma trận liên kết" $M_0$ của Bài 03 |
| chuẩn hóa theo giá trị lớn nhất | scaling by the largest component | |
| trị riêng lớn nhất; véc-tơ riêng chính | largest eigenvalue; principal eigenvector | |
| nút cụt; bẫy liên kết; bù nút cụt; ma trận liên kết; điểm cố định; phép lặp lũy thừa; ánh xạ co | dead end; spider trap; …; transition matrix; fixed point; power iteration; contraction mapping | dùng lại của Bài 03 mới, không định nghĩa lại |

Nhất quán: "véc-tơ" (VP-DSFA-1), dấu phẩy thập phân $0{,}85$ (VP-DSFA-4; trừ mã và đầu ra chương trình), "phân phối" (VP-DSFA-8). Không dùng "bước nhảy", "lặp thô" (đã bỏ ở Bài 03 mới).

## 6. Mục tiêu, tiên quyết, ký hiệu

### 6.1 Mục tiêu (động từ + đối tượng, ≤ 12 âm tiết, NT34; mỗi mục tiêu một trang chiếu và một bài tập, mục 11.3)

| # | Mục tiêu | Mục | Mạch |
|---|---|---|---|
| M1 | Tính PageRank theo một tập chủ đề | 2 | 2 |
| M2 | Ghép véc-tơ chủ đề cho một truy vấn | 3 | 3 |
| M3 | Tính điểm trang đích của cụm thao túng | 4.1 | 4 |
| M4 | Tính TrustRank từ một tập tin cậy | 4 | 4 |
| M5 | Tính khối lượng rác và chọn trang nghi vấn | 5 | 5 |
| M6 | Chạy tay hai vòng HITS | 6.2 | 6 |
| M7 | Chọn phương pháp theo đầu ra cần có | Tóm tắt | 7 |

(Số âm tiết: 8, 9, 8, 8, 10, 6, 8.)

### 6.2 Tiên quyết (có số hiệu; [B03 mới] = số theo dàn ý Bài 03 mới, kiểm lại với ghi chú Bài 03 đã duyệt)

| Kiến thức | Nguồn | Dùng ở |
|---|---|---|
| Đồ thị web, bậc ra, ma trận liên kết $M_0$, vòng chia điểm là $M_0r$ | Định nghĩa 03.1, 03.3; Mệnh đề 03.4 [B03 mới] | 1.1, 1.3 |
| Nút cụt, bẫy liên kết | Định nghĩa 03.5 [B03 mới] | 1.1, 2 |
| Phép lặp lũy thừa; hàm con `MỘT-VÒNG`, `ĐỘ-THAY-ĐỔI` | Thuật toán 03.6 [B03 mới] | 2.1, 6.1 |
| Bù nút cụt $\bar M$; hàm con `TỔNG-NÚT-CỤT` | Định nghĩa 03.10 [B03 mới] | 1.1, 2.1 |
| Ánh xạ $F$, hai dạng, giữ tổng | Định nghĩa 03.11, Mệnh đề 03.13 [B03 mới] | 1.1, 2.3 |
| Thuật toán PAGERANK, chi phí $4n+m$ mỗi vòng | Thuật toán 03.12 [B03 mới] | 2 |
| Không giãn $\ell_1$, định lý co, cận sai số theo $\Delta_t$ | Bổ đề 03.14, Định lý 03.15, Hệ quả 03.16 [B03 mới] | 2.3, 3.1 |
| PageRank của đồ thị bốn trang với $\beta=4/5$; 86 vòng đủ theo cận | Ví dụ 03.11 [B03 mới] | 1.1, 2.3 |
| Thư rác theo từ, đếm liên kết vào bị thao túng | Mục 1.1 của Bài 03 mới (Ví dụ 03.2 [B03 mới]) | 1.2 |
| Mô hình chi phí (đếm phép toán, bộ nhớ) | Định nghĩa 01.13 | 2.3, 3.2, 6.3 |
| Chứng minh bằng bất biến vòng lặp | Mệnh đề 01.12 (mẫu chứng minh) | 2.3, 6.3 |
| Trị riêng, véc-tơ riêng của ma trận đối xứng thực; khai triển theo cơ sở trực chuẩn | Đại số tuyến tính (không số hiệu) | 6.3 |

"**Câu hỏi ôn nhanh.**" (3 câu, đáp gập): một vòng $F$ trên đồ thị bốn trang từ $u$ với $\beta=4/5$ cho điểm A bằng bao nhiêu ($7/20$, Thuật toán 03.12 [B03 mới]); trong $F(x)-F(y)$, số hạng nào triệt tiêu; trị riêng của $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ ($3$ và $1$).

### 6.3 Bảng ký hiệu (GC7; ≤ 12 dòng; rút từ 865 từ còn ≈ 400)

| Ký hiệu | Nghĩa | Miền |
|---|---|---|
| $G=(V,E)$; $n$; $\ell$ | đồ thị web; số trang; số liên kết | nguyên dương |
| $M_0$; $\bar M$; $u$; $\delta(r)$ | như Bài 03: ma trận liên kết; ma trận bù nút cụt; phân phối đều; tổng điểm nút cụt | |
| $\beta$; $S$; $v$; $F_v$; $r^*_v$ | hệ số đi theo liên kết; tập chủ đề; phân phối dịch chuyển; ánh xạ một vòng; điểm cố định | $0<\beta<1$; $v$ phân phối |
| $\Delta_t$; $\tau$; $K$ | độ thay đổi; ngưỡng dừng; số vòng tối đa | |
| $k$; $w$; $C$ | số chủ đề tính trước; trọng số chủ đề của truy vấn; tập trang ứng viên | $w$ phân phối trên $k$ chủ đề |
| $x$; $y$; $p$; $m$; $b$ | phần đóng góp từ ngoài vào trang đích; điểm trang đích; điểm một trang hỗ trợ; số trang hỗ trợ; $(1-\beta)/n$ | |
| $T$; $v_T$; $\rho$ | tập tin cậy; phân phối đều trên $T$; TrustRank | |
| $r$; $s$ | PageRank (dịch chuyển đều); khối lượng rác $s_i=1-\rho_i/r_i$ | $s_i\le1$ |
| $L$; $a$; $h$; $N$ | ma trận kề; điểm uy tín; điểm trung tâm; chuẩn hóa theo giá trị lớn nhất | $L\in\{0,1\}^{n\times n}$ |
| $\lambda_1$, $\lambda_2$; $\psi_1$ | hai trị riêng lớn nhất của $LL^{\mathsf T}$; véc-tơ riêng chính | |

Quy ước: $\ell$ là số liên kết vì $m$ dành cho số trang hỗ trợ theo MMDS §5.4.2; Bài 03 viết số liên kết là $m$ — một dòng "Quy ước:" ở đầu bảng (Q3). $k$ ở Bài 03 là số đoạn trang khi chia khối; ở bài này là số chủ đề (không dùng chung trong một bài).

## 7. Đối chiếu cũ → mới và ngân sách độ dài

### 7.1 Ngân sách theo mục (`wc -w`, không kể khối mã; GC30, NT-DSFA-16 b)

| Phần | Cũ (đếm theo đề mục) | Mới (trần) | Cách giảm |
|---|---:|---:|---|
| Mở đầu, mục tiêu, tiên quyết, ký hiệu | 1 877 | 1 100 | tiên quyết 676 → 350 (chỉ tên kết quả + dòng nội dung); ký hiệu 865 → 400 |
| 1 (1.1–1.3) | 1 013 | 2 000 | thêm phần tính chất của bài toán 2 (cụm thao túng, lấy từ Mục 3 cũ) và bài toán 3 (lấy từ 5.1 cũ); bỏ hình cấu trúc chương |
| 2 | 3 735 (2.1–2.3) | 2 500 | bỏ các đoạn "Bỏ giả thiết" (GC28); chứng minh định lý co nén vì dùng lại Bài 03 |
| 3 | 2 541 (2.4–2.5) | 1 300 | một phản ví dụ; Mệnh đề chi phí rút |
| 4 | 3 821 (Mục 3 cũ + 4.1) | 2 600 | phần cụm thao túng chuyển sang 1.2 (≈ 900 trong 2 000 của Mục 1); bỏ ba biến thể "bỏ điều kiện"; thêm Mệnh đề TrustRank trang đích (≈ 250) |
| 5 | 1 363 | 1 200 | đổi ví dụ sang đồ thị bảy trang; Nhận xét cùng $\beta$ rút còn một đoạn |
| 6 | 4 984 (5.1–5.4) | 2 700 | phần bài toán chuyển sang 1.3; bỏ phản ví dụ chuẩn hóa; giữ đủ chứng minh định lý giới hạn |
| Đọc thêm | 611 | 450 | |
| So sánh (Mục 6 cũ) | 1 323 | 0 | thành bảng trong Tóm tắt |
| Tình huống | 1 499 | 800 | ba tình huống ngắn; bỏ "Ứng dụng trong các bài sau" (nhắc Bài 14 không còn) |
| Tóm tắt | 942 | 550 | 6–8 gạch đầu dòng, bảng so sánh, câu hỏi ôn cuối chương |
| Bài tập củng cố, tham khảo | 368 | 300 | |
| **Tổng** | **24 217** (thân đề mục, kể cả khối mã; `wc -w` cả tệp 24 384) | **≈ 15 500** | |

Câu hỏi tự kiểm tra (6 khối × ≈ 150) và bài tập cuối mục (5 × ≈ 250, lời giải gập) đã tính trong từng mục. Khối mã ≈ 120 dòng (mục 10), không tính. Dư ≈ 500 từ so với 16 000 để người soạn dùng khi chứng minh dài hơn dự kiến.

### 7.2 Đối chiếu khối cũ → mới (giữ số mới | rút gọn | đọc thêm | bỏ, kèm lý do an toàn)

| Khối cũ | Quyết định | Số mới | Lý do |
|---|---|---|---|
| Mục 1 cũ: ba nhu cầu, Ví dụ 04.1 (lưu theo người dùng $8\cdot10^{18}$; 16 chủ đề; tỷ số $3{,}125\cdot10^7$) | giữ số, chuyển vào đoạn mở và Ví dụ 04.1 mới | Ví dụ 04.1 | bước 2 bài toán 1 |
| Hình `luu-vector-theo-chu-de.svg`, `note-cau-truc-chuong-04.svg` | giữ hình thứ nhất (H3); bỏ hình cấu trúc chương | — | bản đồ chủ đề không vào ghi chú (tệp nhớ "No topic map in notes") |
| Bài tập 04.1 cũ (tự dựng, Mục 1) | bỏ | — | BT-DSFA-1; số liệu đã ở Ví dụ 04.1 |
| Ví dụ 04.2 cũ ($r^1$), Định nghĩa 04.1 cũ ($F_v$), Ví dụ 04.3 cũ ($r^2,r^3,r^*$), Nhận xét 04.2 cũ (ba véc-tơ) | Định nghĩa giữ; hai ví dụ gộp thành chạy tay; Nhận xét bỏ | Định nghĩa 04.1, Ví dụ 04.4 | chạy tay ngay sau mã giả (NT-DSFA-14 bước 6) |
| Thuật toán 04.3 cũ (6 bước, $3n+\ell$) + mã giả chữ | viết lại theo hàm con của Bài 03; chi phí $5n+\ell$ (v2) | Thuật toán 04.4, Mệnh đề 04.7 | GC29; Q7 |
| Mệnh đề 04.4 cũ (tính đúng) + ba phản ví dụ | giữ mệnh đề; giữ phản ví dụ $v=(0,1,0,1)$; bỏ "tại chỗ" và "không bù" | Mệnh đề 04.5 | GC28; hai phản ví dụ đã có ở Bài 03 |
| Định lý 04.5 cũ + hai phản ví dụ ($v(r)=r$; $\beta=1$) | giữ định lý, chứng minh nén; bỏ hai phản ví dụ | Định lý 04.6 | phản ví dụ $\beta=1$ đã có ở Bài 03 (đồ thị đường ba trang); $v(r)=r$ ngoài mục tiêu |
| Ví dụ 04.4 cũ ($16/25$, $8/175$) | giữ | Ví dụ 04.5 | |
| Ví dụ 04.5 cũ ($w=(1/3,2/3)$ trên $\{\mathrm A,\mathrm C\}$, $\{\mathrm B,\mathrm D\}$) | thay bằng $w=(1/2,1/2)$ trên $\{\mathrm C\}$, $\{\mathrm B,\mathrm D\}$ | Ví dụ 04.7 | ví dụ cũ dùng $r^*$ của $\{\mathrm A,\mathrm C\}$, chính là đáp số MMDS 5.3.1(b) — nay là Bài tập 04.2 |
| Mệnh đề 04.6 cũ (tuyến tính) + phản ví dụ khác $\beta$ và bù theo $v$ | giữ mệnh đề; giữ phản ví dụ bù theo $v$ (gắn NetworkX) | Mệnh đề 04.8, Ví dụ 04.6 | phản ví dụ có ý nghĩa thực hành |
| Mệnh đề 04.7 cũ (tiền tính, truy vấn) + `tien-tinh-va-truy-van.svg` | giữ, rút | Mệnh đề 04.10, H6 | |
| Nhận xét 04.8 cũ (trong thực hành) | giữ, viết lại theo U1 | Nhận xét 04.11 | |
| Bài tập 04.2, 04.3 cũ (tự dựng) | bỏ; $r^4$ và $S=\{\mathrm C\}$ dùng ở câu tự kiểm tra và Ví dụ 04.9 | — | BT-DSFA-1 |
| Mục 3 cũ: ba vùng trang, Ví dụ 04.6 cũ (bảy trang), Định nghĩa 04.9 cũ, Mệnh đề 04.10 cũ, Ví dụ 04.7 cũ, Hệ quả 04.11 cũ | chuyển sang 1.2 làm tính chất của bài toán 2 | Ví dụ 04.2, Định nghĩa 04.2, Mệnh đề 04.12, Hệ quả 04.13, Ví dụ 04.8 | NT-DSFA-14 bước 4 |
| Hai nhầm lẫn về $x$ ($x=38/1015$) | giữ một, vào khối tự kiểm tra Mục 4 | — | GC11 cần nguồn: MMDS tr.201 định nghĩa $x$ (mục 9.2) |
| Ba biến thể "bỏ điều kiện" của Hệ quả 04.11 cũ (hệ số $3{,}60\to1{,}57$) | bỏ | — | GC28; biến thể của MMDS 5.4.1 là Bài tập 04.6, 04.7 |
| Nhận xét 04.12 cũ (hai hướng, $10^6$ trang hỗ trợ) | số $10^6$ vào Ví dụ 04.3; hai hướng vào đoạn ý tưởng Mục 4 | — | |
| Bài tập 04.4 cũ ($\beta=0{,}9$; tự dựng) | bỏ | — | BT-DSFA-1 |
| Định nghĩa 04.13 cũ (tập hạt giống, tập tin cậy, cách ly) + `tap-tin-cay.svg` | giữ | Định nghĩa 04.15, H8 | |
| Ví dụ 04.8 cũ (TrustRank trên đồ thị bốn trang, $T=\{\mathrm B,\mathrm D\}$) | đổi sang đồ thị bảy trang | Ví dụ 04.10 | trên bốn trang không có trang rác nên TrustRank không cho thấy tác dụng; ngưỡng mở giới hạn chỉ thấy trên bảy trang |
| Ví dụ 04.9, 04.10 cũ (khối lượng rác bốn trang) | đổi sang bảy trang; giữ số bốn trang $(1/5,-23/95,1/5,-23/95)$ trong Nhận xét cùng $\beta$ | Ví dụ 04.12, Nhận xét 04.22 | như trên |
| Định nghĩa 04.14 cũ | giữ | Định nghĩa 04.19 | |
| Nhận xét 04.15 cũ (nền $\beta=1$: $8/35$, $-37/140$, $13/70$) | giữ một câu | Nhận xét 04.22 | lỗi trộn $\beta$ của MMDS Ví dụ 5.12 (8.2 a) |
| Nhận xét 04.16 cũ ("PageRank thực ra là TrustRank") | bỏ khỏi thân bài, hoặc một câu dẫn như nhận định của MMDS | — | phỏng đoán của nguồn (8.2 d) |
| Bài tập 04.5 cũ ($T=\{\mathrm C\}$, tự dựng) | bỏ | — | BT-DSFA-1; thay bằng MMDS 5.4.2 (Bài tập 04.3, 04.4) |
| 5.1 cũ: Ví dụ 04.11 cũ, Định nghĩa 04.17 cũ, Ví dụ 04.12 cũ, Nhận xét 04.18 cũ ($L^{\mathsf T}$ so với $M_0$) | bài toán và định nghĩa chuyển sang 1.3; hai ví dụ gộp thành chạy tay; Nhận xét thành một câu | Ví dụ 04.3, Định nghĩa 04.23, Ví dụ 04.13 | |
| Thuật toán 04.19 cũ ($8n+2\ell$), Mệnh đề 04.20 cũ + phản ví dụ | viết lại theo hàm con; giữ mệnh đề; bỏ phản ví dụ | Thuật toán 04.24, Mệnh đề 04.26 | GC28 |
| Bổ đề 04.21, Định lý 04.22, Ví dụ 04.13 cũ, phản ví dụ hai thành phần | giữ | Bổ đề 04.27, Định lý 04.28, Ví dụ 04.14, 04.15 | |
| Mệnh đề 04.23 cũ (chi phí), Nhận xét 04.24 cũ | giữ; Nhận xét bỏ câu "MapReduce qua Thuật toán 03.22" (số cũ của Bài 03) hoặc đổi sang Thuật toán 03.21 [B03 mới] | Mệnh đề 04.29, Nhận xét 04.25 | |
| Bài tập 04.6 cũ ($a^3$, tự dựng) | bỏ; $a^3$, $h^3$ vào câu tự kiểm tra | — | BT-DSFA-1 |
| Đọc thêm: Định lý 04.25, Ví dụ 04.14 cũ | giữ | Định lý 04.30, Ví dụ 04.16 | |
| Mục 6 cũ (so sánh) + Bài tập 04.7 cũ | bảng vào Tóm tắt; 04.7 (d) (HITS một vòng trên bảy trang) vào câu ôn cuối chương; 04.7 (b) thành Mệnh đề 04.18 | Mệnh đề 04.17 | BT-DSFA-1: bài trộn không có trong MMDS thì vào câu hỏi ôn cuối chương |
| Tình huống 04.1, 04.2, 04.3 + `note-g4-cum-tin-cay.svg` | giữ ba tình huống, rút; cập nhật số chi phí ($5n+\ell$, v2) | Tình huống 04.1–04.3 | GC-DSFA-12 |
| "Ứng dụng trong các bài sau" (nhắc Bài 05, Bài 14) | bỏ | — | Bài 14 không còn; GC-DSFA-16 cấm câu điều hướng |
| Tóm tắt cũ (đoạn dài + danh sách) | viết lại 6–8 gạch đầu dòng | — | GC-DSFA-14 |

**Tham chiếu ngoài:** ghi chú cũ dẫn Bài 03 theo số cũ (03.1, 03.3, 03.5–03.11, 03.13–03.16, 03.18, 03.19, 03.22, Tình huống 03.1); bản mới dẫn theo mục 6.2. Kiểm các bài sau có dẫn số Bài 04 không (`grep -rn "04\.[0-9]" materials/lec-0[5-9] materials/lec-1*`): người soạn chạy và báo điều phối viên trước khi đẩy (R4).

## 8. Nguồn theo mục và lỗi nguồn

### 8.1 Nguồn theo mục (MMDS: trang in; đã đối chiếu với tệp PDF trích ra)

| Mục | MMDS 3e Ch.5 | SL-MMDS2 (trang chiếu) | Ghi chú |
|---|---|---|---|
| 1.1 | §5.3.1 tr.195–196 (jaguar; người dùng và chủ đề; Ví dụ 5.9); §5.3.2 tr.196 (tập dịch chuyển) | tr.5 (giới hạn PageRank chung), tr.7–8 | CS246 tr.6–9 tương đương; chọn MMDS |
| 1.2 | §5.4.1 tr.199–200 (ba vùng trang, Hình 5.16); §5.4.2 tr.200–201 (Ví dụ 5.11) | tr.22–35 (thư rác; cụm, tr.31–35) | CS246 tr.42–55 |
| 1.3 | §5.5 tr.204; §5.5.1 tr.204–205 (Ví dụ 5.13) | tr.47–48 | CS246 không có |
| 2 | §5.3.2 tr.196–197, Ví dụ 5.10, Hình 5.15 | tr.8–10 (tr.10 có bảng số với $S=\{1\}$ và các $\beta$, không dùng) | |
| 3 | §5.3.3 tr.197–198 (bốn bước, 16 chủ đề); §5.3.4 tr.198–199 (trộn véc-tơ theo tỷ lệ) | tr.11 | Mệnh đề tuyến tính là chứng minh của học phần |
| 4 | §5.4.3 tr.202 (hai hướng); §5.4.4 tr.202–203 (TrustRank, hai cách chọn) | tr.37–43 | CS246 tr.56–61 |
| 5 | §5.4.5 tr.203, Ví dụ 5.12, Hình 5.17 | tr.44–45 | CS246 tr.62–65 |
| 6 | §5.5.2 tr.205–208, Ví dụ 5.14–5.15, Hình 5.18–5.20 | tr.49–60 | định lý giới hạn: Blum, Hopcroft, Kannan, *Foundations of Data Science*, §3.7, tr.51–52 (như bản cũ) |
| Đọc thêm | — | — | Blum, Hopcroft, Kannan, Định lý 3.11 (như bản cũ) |
| Ứng dụng | mục 2.4 (U1–U3) | | |
| Bài tập | §5.3.5 tr.199; §5.4.6 tr.203–204; §5.5.3 tr.208 | | mục 11 |

### 8.2 Lỗi và điểm lệch của nguồn (đã tính lại; ghi vào `review-log.md` khi soạn)

- (a) **Trộn hai giá trị $\beta$** (MMDS Ví dụ 5.12, Hình 5.17, tr.203): khối lượng rác dùng PageRank của Ví dụ 5.2 ($\beta=1$, $(3/9,2/9,2/9,2/9)$) với TrustRank $\beta=4/5$ của Ví dụ 5.10, cho $0{,}229$; $-0{,}264$; $0{,}186$; $-0{,}264$; khớp $8/35$, $-37/140$, $13/70$ [tính lại ✓]. Cùng $\beta=4/5$: $(1/5,-23/95,1/5,-23/95)$ [tính lại ✓]. Học phần dùng cùng $\beta$ (điều kiện để $\sum r_is_i=0$ và để $s$ đo đúng phần điểm không từ $T$); Nhận xét 04.23 ghi một câu. Gói mã cũ tính khối lượng rác với nền $\beta=1$: sửa (mục 10).
- (b) **Bỏ số hạng dịch chuyển vào trang đích** (MMDS §5.4.2, tr.201): sách viết $y=x/(1-\beta^2)+c\,m/n$, $c=\beta/(1+\beta)$, bỏ $1/(n(1+\beta))$ vì nhỏ. Ghi chú giữ nghiệm chính xác (Hệ quả 04.5) và nói rõ số hạng bị bỏ; trên đồ thị bảy trang số hạng đó là $5/63\approx0{,}079$, không nhỏ vì $n=7$ [tính lại ✓].
- (c) **Quy tắc nút cụt khi dịch chuyển theo chủ đề**: MMDS §5.3.2 không nêu (ví dụ không có nút cụt). Học phần bù theo $u$ (giữ quy ước Bài 03, giữ tính tuyến tính); NetworkX mặc định bù theo véc-tơ cá nhân hóa (U1). Ghi trong Định nghĩa 04.1 như một lựa chọn, kèm phản ví dụ tuyến tính (Ví dụ 04.8).
- (d) **Nhận định phỏng đoán:** MMDS tr.203 "PageRank ta biết thực ra là một dạng TrustRank" và tr.204 về máy tìm kiếm Ask: không viết thành sự thật; câu thứ nhất nếu giữ thì dẫn tại chỗ (GC25), câu thứ hai bỏ.
- (e) **Hình 5.15 và Hình 5.1:** cùng đồ thị bốn trang; Ví dụ 5.10 tr.197 cho dãy $(0/2,1/2,0/2,1/2)$, $(2/10,3/10,2/10,3/10)$, $(42/150,41/150,26/150,41/150)$, $(62/250,71/250,46/250,71/250)$, …, $(54/210,59/210,38/210,59/210)$: khớp [tính lại ✓].
- (f) **Ví dụ 5.15, Hình 5.20, tr.207–208:** hai vòng đầu và giới hạn khớp số của học phần [tính lại ✓]; MMDS chia cột 2 cho 2 và cột 4 cho 3 như bảng chạy tay.

## 9. Tình huống và nhầm lẫn

### 9.1 Tình huống áp dụng (GC-DSFA-12: ≥ 2, một tình huống có giả thiết bị vi phạm)

- **Tình huống 04.1 (Mười sáu véc-tơ chủ đề cho một tỷ trang)**, giả thiết thỏa. Dữ liệu: $n=10^9$, $\ell=10^{10}$, $k=16$, $\beta=4/5$, 86 vòng đủ theo cận. Số [tính lại ✓]: tính trước $16\cdot86\cdot(4n+\ell)=1{,}93\cdot10^{13}$ phép toán; bộ nhớ $1{,}28\cdot10^{11}$ byte; truy vấn trên $\lvert C\rvert=1000$ trang ứng viên: $1000\cdot31=31\,000$ phép toán. So sánh: một vòng HITS $8n+2\ell=2{,}8\cdot10^{10}$, 86 vòng $2{,}41\cdot10^{12}$; một vòng tính trước 16 chủ đề gấp 8 lần một vòng HITS [tính lại ✓]. Bản cũ dùng $3n+\ell$ và "1376 công việc MapReduce" ($16\cdot86$): giữ con số 1376 nếu nhắc MapReduce, ghi rõ mỗi vòng một công việc theo Bài 03.
- **Tình huống 04.2 (Khối lượng rác với hai tập tin cậy)**, giả thiết thỏa, so sánh: đồ thị bảy trang, $T=\{\mathrm B,\mathrm D\}$ và $T=\{\mathrm B,\mathrm C,\mathrm D\}$: $s_{\mathrm Y}=43/81\approx0{,}53$ và $31/81\approx0{,}38$; trang tốt luôn âm ($-0{,}33$; $-0{,}84$) [tính lại ✓]. Thêm trang vào $T$ làm giảm $s$ của trang đích nhưng không đổi dấu.
- **Tình huống 04.3 (Tập tin cậy chứa trang có ô bình luận)**, giả thiết cách ly gần đúng bị vi phạm: $T=\{\mathrm C\}$, C trỏ tới Y qua một bình luận: $\rho_{\mathrm Y}=74/261\approx0{,}284$, cao nhất đồ thị, trên cả C ($37/145\approx0{,}255$); $s_{\mathrm Y}=7/81\approx0{,}09$, $s_{\mathrm P}=359/1395\approx0{,}26$, trong khi $s_{\mathrm B}=s_{\mathrm D}=39/95\approx0{,}41$: trang tốt B, D đứng đầu thứ tự nghi vấn, trên cả trang đích và trang hỗ trợ [tính lại ✓]. Cách sửa: loại trang có nội dung người dùng khỏi $T$ (MMDS tr.202; Google `ugc`, U2).

### 9.2 Nhầm lẫn có nguồn (GC11; mỗi nhầm lẫn một phản ví dụ số)

| Nhầm lẫn | Nguồn | Phản ví dụ |
|---|---|---|
| $x$ là PageRank của các trang trỏ vào trang đích, không nhân $\beta$ và không chia bậc ra | MMDS tr.201 định nghĩa $x$ là phần đóng góp "từ các trang ngoài cụm"; ghi chú cũ, hai nhầm lẫn đã rà soát | đồ thị bảy trang: $x=\tfrac45\cdot\tfrac12\cdot\tfrac{19}{203}=38/1015$, không phải $19/203$ [tính lại ✓] |
| TrustRank thấp nghĩa là rác | SL-MMDS2 tr.39 ("giải pháp 1": ngưỡng) và tr.44 (vì sao cần khối lượng rác) | A ($0{,}145$), C ($0{,}131$) dưới Y ($0{,}146$) [tính lại ✓] |
| khối lượng rác tính với PageRank và TrustRank khác $\beta$ | MMDS Ví dụ 5.12 (8.2 a) | $8/35$ so với $1/5$ ở A [tính lại ✓] |
| ghép véc-tơ chủ đề luôn đúng | NetworkX `dangling` mặc định (U1) | $3/10$ so với $18/47$ [tính lại ✓] |
| điểm uy tín và điểm trung tâm cùng một thứ tự | MMDS Ví dụ 5.13 (hai vai trò khác nhau) | đồ thị năm trang: A trung tâm cao nhất ($1$) nhưng uy tín thấp ($0{,}21$) [tính lại ✓] |
| HITS luôn có một giới hạn duy nhất | NetworkX: "không bảo đảm hội tụ" (U3) | $LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$: giới hạn phụ thuộc $h^0$ |

## 10. Gói mã `materials/lec-04/code/` (NT-DSFA-14 bước 7, NT-DSFA-16 e)

**Quyết định: viết lại toàn bộ.** `link_analysis.py` cũ (363 dòng; `topic_step`, `topic_pagerank`, `spam_mass`, `hits_step`, `hits`, xuất JSON) không đạt NT-DSFA-16 e: tên tiếng Anh không trùng hàm con, không có bộ đếm phép toán; `spam_mass` dùng nền $\beta=1$ trái Định nghĩa 04.19 (8.2 a); `hits` khởi tạo $a=0$ trái thứ tự lượt của MMDS; `practice-README.md` dùng "điểm thẩm quyền". Giữ lại: ba đồ thị mẫu và các con số đã kiểm (10 vòng cho MMDS 5.5.1 với $\tau=10^{-3}$). Xóa `__pycache__/` khỏi thư mục (không theo dõi bằng git; người soạn kiểm `.gitignore`). Khuôn: gói Bài 13 và gói Bài 03 mới (đang viết song song): docstring tiếng Việt, "Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn", dấu chấm thập phân trong đầu ra chương trình (ngoại lệ VP-DSFA-4). Ba hàm của Bài 03 (`tong_nut_cut`, `mot_vong`, `do_thay_doi`) chép vào gói này với cùng tên và cùng chữ ký như gói Bài 03 mới (mỗi gói tự chạy được); người soạn đối chiếu khi gói Bài 03 xong (R5).

| Tệp | Hàm (trùng tên hàm con trong mã giả) | Bộ đếm | Dùng ở |
|---|---|---|---|
| `do_thi.py` | `do_thi_bon_trang()`, `bien_the_c_cut()`, `do_thi_bay_trang(co_canh_c_y=True)`, `do_thi_nam_trang()`, `chuoi_co_khuyen(n)`; mỗi hàm trả `dict` trang → danh sách đích | — | mọi tệp |
| `pagerank_chu_de.py` | `tong_nut_cut(G, r)`, `mot_vong(G, r)`, `do_thay_doi(r, r_moi)`, `mot_vong_theo_chu_de(G, r, beta, v)`, `pagerank_theo_chu_de(G, beta, v, tau, K)`, `tra_loi_truy_van(R, w, C)` | lớp `DemPhepToan`: kiểm $4n+\ell$ mỗi vòng; $\lvert C\rvert(2k-1)$ mỗi truy vấn | Mục 2, 3 |
| `lien_ket_rac.py` | `trustrank(G, T, beta, tau, K)`, `khoi_luong_rac(G, T, beta, tau, K)`, `diem_trang_dich(x, m, n, beta)` (nghiệm đóng của Mệnh đề 04.12) | — | Mục 1.2, 4, 5 |
| `hits.py` | `luot_uy_tin(G, h)`, `luot_trung_tam(G, a)`, `chuan_hoa_max(z)`, `do_thay_doi_max(h, h_moi)`, `hits(G, tau, K)` | `DemPhepToan`: kiểm $8n+2\ell$ mỗi vòng | Mục 6 |
| `hits_sinh_vien.py` | khung `luot_trung_tam` để sinh viên viết (thay `hits_student.py`) | — | Bài tập 04.9 |
| `check_practice.py` | kiểm mọi con số của ghi chú bằng `Fraction` (đúng) và `float` (số vòng); `--sinh-vien` kiểm bài của sinh viên | — | — |
| `practice-README.md` | môi trường, bản đồ tệp, bảng "thủ tục trong mã giả ↔ hàm", lệnh chạy, kết quả mong đợi | — | — |

`check_practice.py` kiểm (tất cả đã tính lại ✓ trong scratchpad): $r^0..r^4$ và $r^*_v$ của Ví dụ 5.10; $\Delta_0..\Delta_3=4/5,4/25,8/125,16/625$; số vòng float 8 ($\tau=10^{-3}$) và 21 ($\tau=10^{-8}$); MMDS 5.3.1 (a) $(3/7,4/21,4/21,4/21)$, (b) $(27/70,6/35,19/70,6/35)$ và bằng trung bình (a) với $S=\{\mathrm C\}$; ghép $w=(1/2,1/2)$: $(3/10,13/60,4/15,13/60)$; phản ví dụ bù theo $v$: $3/10$ so với $18/47$; đồ thị bảy trang: $r^*$, $x=38/1015$, $y=9/29$, $p=31/203$, ba số hạng $190/1827,8/63,5/63$; TrustRank $\rho^1..\rho^3$, $\rho$, $x_\rho=38/725$, $y_\rho=38/261$; $s$ với ba tập tin cậy (mục 9.1); MMDS 5.4.2: $\rho=(66/245,263/735,116/735,158/735)$, $s=(17/105,-387/665,201/665,33/665)$; MMDS 5.4.1 trên đồ thị bảy trang: $y=67/1015$ (a), $335/2843$ (b), $317/1421$ (c); HITS đồ thị năm trang $a^1..a^3$, $h^1..h^3$, 7 vòng; MMDS 5.5.1: hai vòng, 10 vòng; chuỗi 5.5.2 với $n=2,3,5$; hệ số $400/111$, $17/37$.

Khối mã trong ghi chú (gập, mỗi khối ≤ 30 dòng): Mục 2.2 `mot_vong_theo_chu_de`, `pagerank_theo_chu_de`; Mục 4.2 `trustrank` (và `khoi_luong_rac` trong Mục 5, ≤ 10 dòng); Mục 6.2 `luot_uy_tin`, `luot_trung_tam`, `chuan_hoa_max`, `hits`. Hàm trong ghi chú chép nguyên văn từ tệp, bản rút không bộ đếm.

## 11. Bài tập (BT-DSFA-1–11; chỉ bài của MMDS §5.3.5, §5.4.6, §5.5.3)

### 11.1 Bài tập cuối mục (trong ghi chú)

| Số | MMDS | Mục | Trang | Đáp số [tính lại ✓] |
|---|---|---|---|---|
| Bài tập 04.1 | 5.3.1 (a) | 2 | tr.199 | $S=\{\mathrm A\}$: $(3/7,4/21,4/21,4/21)$ |
| Bài tập 04.2 | 5.3.1 (b) | 3 | tr.199 | $S=\{\mathrm A,\mathrm C\}$: $(27/70,6/35,19/70,6/35)$, giải bằng Mệnh đề 04.8 từ Bài tập 04.1 và $R[1]$ của Ví dụ 04.7; kiểm tra lại bằng lặp |
| Bài tập 04.3 | 5.4.2 (a) | 4 | tr.204 | $T=\{\mathrm B\}$, $\beta=4/5$: $\rho=(66/245,263/735,116/735,158/735)$ |
| Bài tập 04.4 | 5.4.2 (b) | 5 | tr.204 | cùng $\beta=4/5$: $s=(17/105,-387/665,201/665,33/665)$; ghi rõ "PageRank cùng $\beta$" (BT-DSFA-6: nêu quy ước, không đổi nhiệm vụ) |
| Bài tập 04.5 | 5.5.1 | 6 | tr.208 | hai vòng: $a^1=(1,1,1,1)$, $h^1=(1,2/3,1/3,2/3)$, $a^2=(3/5,1,1,1)$, $h^2=(1,8/15,1/5,2/3)$; giới hạn $h^*\approx(1;0{,}392;0{,}103;0{,}711)$, $a^*\approx(0{,}289;1;1;0{,}814)$; đa thức đặc trưng $\nu^4-8\nu^3+17\nu^2-8\nu$ |

Thay bảy bài tự dựng 04.1–04.7 cũ (BT-DSFA-1). Lời giải cũ của 5.3.1, 5.4.2, 5.5.1 (Bài tập 04.9, 04.11, 04.8 + 04.12 cũ trong `exercises.md`) đã rà soát; người soạn chuyển vào ghi chú, đổi số tham chiếu.

### 11.2 `exercises.md` (khuôn Bài 10; BT-DSFA-4)

| Số | MMDS | Trang | Mức | Ghi chú |
|---|---|---|---|---|
| Bài tập 04.6 | 5.4.1 (a), (c) | tr.203–204 | tính toán (trên lớp) | Bài tập 04.10 cũ, giữ lời giải; $y=x+b$ (a); $y=\frac{(2-\beta)(x+b)+\beta mb}{(1-\beta)(2+\beta)}$ (c); kiểm tra lại trên đồ thị bảy trang $67/1015$, $317/1421$ |
| Bài tập 04.7 | 5.4.1 (b) | tr.203–204 | tính toán (trên lớp) | Bài tập 04.14 cũ; $y=\frac{(x+b)(n-\beta m)+\beta mb}{n-\beta m-\beta^2}$; kiểm tra lại $335/2843$ |
| Bài tập 04.8 | 5.5.2 (!) | tr.208 (Hình 5.9 tr.189) | vận dụng (trên lớp) | Bài tập 04.13 cũ; $h^*=(1,0,\dots,0)$, $a^*=(1,1,0,\dots,0)$ với $n\ge2$; $n=1$: $h=a=(1)$ |
| Bài tập 04.9 | Thực hành | — | thực hành | viết `luot_trung_tam` trong `hits_sinh_vien.py`, chạy `check_practice.py --sinh-vien` (BT-DSFA-9) |
| Bài tập 04.10 | Thực hành | — | thực hành | chạy `khoi_luong_rac` trên đồ thị bảy trang với $T=\{\mathrm B,\mathrm D\}$ và $T=\{\mathrm C\}$, so thứ tự nghi vấn (số ở Tình huống 04.2–04.3) |

Mức nhận biết: MMDS không có bài nhận biết cho §5.3–5.5; mục `## Mức nhận biết` ghi một dòng trỏ câu hỏi tự kiểm tra của ghi chú (như Bài 03; BT-DSFA-4). MMDS 5.4.3 (!) không đưa (Q5).

### 11.3 Mục tiêu → bài tập (BT-DSFA-7)

| Mục tiêu | Bài tập |
|---|---|
| M1 PageRank theo chủ đề | 04.1 |
| M2 ghép véc-tơ chủ đề | 04.2 |
| M3 điểm trang đích của cụm | 04.6, 04.7 |
| M4 TrustRank | 04.3 |
| M5 khối lượng rác | 04.4, 04.10 |
| M6 HITS | 04.5, 04.8, 04.9 |
| M7 chọn phương pháp | câu hỏi ôn cuối chương (không có bài MMDS; ghi lý do trong `review-log.md`, BT-DSFA-1; Q9) |

Mỗi `##` nội dung có ít nhất một bài tính toán: Mục 1 qua 04.6–04.7 (cụm thao túng ở 1.2) và câu tự kiểm tra; Mục 2–6 có bài cuối mục.

### 11.4 Recitation (6–14 trang)

Ba bài của bản cũ, bỏ 5.3.1 (nay là bài cuối mục): 04.6 (5.4.1 a, c; 5 trang), 04.7 (5.4.1 b; 3 trang), 04.8 (5.5.2; 3 trang) + trang tiêu đề = 12 trang. Ghi số bài, mục, trang trong storyboard và ghi chú diễn giả; lời giải trùng `exercises.md` (BT-DSFA-11). Hình H14, H15 có sẵn.

## 12. Câu hỏi mở (gửi điều phối viên; mỗi câu kèm phương án đề xuất)

- **Q1. Ba bài toán, bảy mạch.** (A, đề xuất) ba bài toán, bảy mạch như mục 4.3. (B) hai bài toán: "xếp hạng có điều chỉnh" (chủ đề, TrustRank, khối lượng rác thành chuỗi cải tiến của PageRank theo chủ đề) và HITS; sáu mạch. B làm mất phần tính chất của liên kết rác (cụm thao túng không phải giới hạn của PageRank theo chủ đề) nên chuỗi cải tiến không có giới hạn có số tự nhiên. Chọn A.
- **Q2. Đi bộ ngẫu nhiên có khởi động lại kiểu Monte Carlo (Pixie, CS246 tr.20–37) làm cải tiến thứ hai của bài toán 1.** (A, đề xuất) chỉ là dòng ứng dụng U1; không thêm mạch: MMDS không có, nằm ngoài `source.md`, cần thêm xác suất (ước lượng số lần ghé) chưa có trong học phần. (B) thêm một vòng ngắn trong Mục 3 (≈ 700 từ, 5 trang), vượt ngân sách trang.
- **Q3. Ký hiệu số liên kết.** (A, đề xuất) giữ $\ell$ như bản cũ, một dòng "Quy ước:" ở bảng ký hiệu và trang tiên quyết, vì $m$ là số trang hỗ trợ trong MMDS §5.4.2 và trong mọi công thức của cụm thao túng. (B) dùng $m$ như Bài 03 và đổi số trang hỗ trợ thành $q$ — lệch MMDS, đổi nhiều công thức đã rà soát.
- **Q4. Số hiệu Bài 03.** (A, đề xuất) dẫn theo dàn ý Bài 03 mới với dấu [B03 mới]; người soạn Bài 04 đối chiếu với ghi chú Bài 03 đã duyệt trong lượt cuối, trước khi đẩy; điều phối viên gửi bảng số cuối cùng của Bài 03. (B) Bài 04 chờ ghi chú Bài 03 được duyệt mới bắt đầu soạn.
- **Q5. MMDS 5.4.3 (!) (nối hai cụm thao túng).** (A, đề xuất) không đưa, như quyết định cũ (`review-log.md` cũ dòng 779): bài mở, không có đáp số duy nhất, lời giải đòi phân tích ngoài Mệnh đề 04.4. (B) đưa vào mức vận dụng với lời giải tính trên hai cụm đối xứng.
- **Q6. HITS không có mạch cải tiến.** (A, đề xuất) chấp nhận: MMDS §5.5 không có cải tiến; tốc độ hội tụ vào đọc thêm; Tổng kết ghi giới hạn một dòng. (B) thêm "HITS theo truy vấn" làm cải tiến — MMDS chỉ có một câu (tr.204), không đủ cho một vòng có mã giả và đánh giá.
- **Q7. Chi phí một vòng.** (Đã chốt ở v2: $5n+\ell$, nhiều hơn $4n+\ell$ của Thuật toán 03.12 đúng $n$ phép cho phần dịch chuyển $(1-\beta)v_i$; tính trước 16 chủ đề $\approx2{,}06\cdot10^{13}$.) (A, đề xuất ban đầu) đếm lại theo mã giả gọi hàm con: $4n+\ell$ (khớp $4n+m$ của Bài 03 mới), thay $3n+\ell$ của bản cũ; số Tình huống 04.1 đổi theo ($1{,}93\cdot10^{13}$ thay $1{,}79\cdot10^{13}$). (B) giữ $3n+\ell$ (khởi tạo bằng phần chung) — lệch Bài 03.
- **Q8. "Cụm thao túng" hay "trại thư rác".** Bài 03 mới ghi "trại thư rác (spam farm)" một lần (hộp MMDS tr.177), Bài 04 cũ dùng "cụm thao túng" 13 lần. (A, đề xuất) Bài 04 giữ "cụm thao túng"; điều phối viên báo người soạn Bài 03 dùng "cụm thao túng" ở chỗ duy nhất đó. (B) Bài 04 đổi sang "trại thư rác".
- **Q9. Mục tiêu M7 không có bài MMDS.** (A, đề xuất) phủ bằng câu hỏi ôn cuối chương và câu hỏi ở Tổng kết; ghi lý do (BT-DSFA-1). (B) bỏ M7 — nhưng `source.md` ghi chuẩn đầu ra của bài là "so sánh … theo mục tiêu xếp hạng".
- **Q10. Đổi ví dụ của TrustRank và khối lượng rác từ đồ thị bốn trang sang đồ thị bảy trang.** (A, đề xuất) đổi: trên bốn trang không có trang rác, nên ví dụ không cho thấy TrustRank hạ trang đích và không mở được giới hạn ngưỡng; đồ thị bốn trang còn ở Bài tập 04.3–04.4 (MMDS 5.4.2) và Nhận xét 04.23. (B) giữ bốn trang như bản cũ và MMDS Ví dụ 5.12.
- **Q11. Điểm đầu của PAGERANK-THEO-CHỦ-ĐỀ.** (A, đề xuất) $r\leftarrow v$ như MMDS Ví dụ 5.10 (bảng chạy tay khớp sách); một câu: định lý co cho cùng giới hạn từ mọi phân phối. (B) $r\leftarrow u$ như `LẶP-LŨY-THỪA` của Bài 03, gọi lại nguyên văn thủ tục ngoài; bảng chạy tay lệch sách ($r^1=(3/10,4/15,1/6,4/15)$ [tính lại ✓]).

## 13. Hình SVG (NT29, NT30; nhãn ≤ 5 âm tiết, đo phông thật — bài học Bài 13)

Bộ sinh hình: `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-04/`; hình có sẵn trong `2627-1/img/lec-04/` dùng lại khi đúng số mới và thuật ngữ mới.

| # | Hình | Dùng ở | Có sẵn |
|---|---|---|---|
| H1 | đồ thị bốn trang, tập chủ đề $\{\mathrm B,\mathrm D\}$ tô đậm | 1.1; mạch 1, 2 | `hinh-5-15.svg` |
| H2 | đồ thị bảy trang (cụm Y, P1, P2, cạnh bình luận C → Y) | 1.2; mạch 1, 4 | `note-g4-cum-thao-tung.svg`, `g7-cum-thao-tung.svg` (chọn một) |
| H3 | lưu theo người dùng so với theo chủ đề (thang byte) | 3 (đầu mục); mạch 1, 3 | `luu-vector-theo-chu-de.svg` |
| H4 | hai nhánh: đi theo liên kết ($\beta$), dịch chuyển về $S$ ($1-\beta$) | 1.1; mạch 2 | `hai-nhanh-di-chuyen.svg` |
| H5 | $r^t$ qua bốn vòng trên đồ thị bốn trang (cột theo vòng, phần đổi tô đậm) | 2.2; mạch 2 | `note-pr-chu-de-cac-vong.svg` |
| H6 | tính trước $k$ véc-tơ, truy vấn ghép theo $w$ | 3.2; mạch 3 | `tien-tinh-va-truy-van.svg` |
| H7 | cụm thao túng tổng quát và luồng điểm trong cụm | 1.2 (ba vùng), 4.1 (luồng điểm); mạch 4 | `hinh-5-16-cum-thao-tung.svg`, `luong-hang-trong-cum.svg` |
| H8 | tin cậy lan từ $T$ trên đồ thị bảy trang (độ đậm theo $\rho$) | 4; mạch 4 | `note-g4-cum-tin-cay.svg` (sửa theo số mới), `tap-tin-cay.svg` |
| H9 | trục số TrustRank của bảy trang, vạch ngưỡng qua Y bắt A, C | 4.4; mạch 4 | `note-trustrank-truc-so.svg` |
| H10 | $r$, $\rho$, $s$ trên đồ thị bảy trang | 5; mạch 5 | `g7-khoi-luong-rac.svg` (kiểm số) |
| H11 | hai vai trò: trang trung tâm trỏ tới trang uy tín | 1.3; mạch 1, 6 | `cap-vai-tro-hits.svg` |
| H12 | đồ thị năm trang | 1.3, 6; mạch 6 | `hinh-5-18.svg` |
| H13 | hai lượt cập nhật trên một trang (đóng góp vào, đóng góp ra) | 6.2; mạch 6 | `dong-gop-hits.svg` (hiện không được dùng; kiểm nội dung) |
| H14 | ba biến thể trang hỗ trợ | recitation, `exercises.md` | `ho-tro-tu-khuyen.svg`, `ho-tro-khuyen-va-dich.svg`, `note-ho-tro-nut-cut.svg` |
| H15 | chuỗi có khuyên (Hình 5.9) | recitation, `exercises.md` | `chuoi-co-khuyen.svg` |

Hình cấu trúc chương `note-cau-truc-chuong-04.svg` vẽ lại ở v2 (ba cột bài toán → thuật toán chính → cải tiến) và dùng ở Mục 1. Hình không còn dùng (`hinh-5-15-tin-cay.svg` nếu H8 thay, `diem-mot-ho-tro.svg`, `hai-nhom-canh-noi-bo.svg`, `hinh-5-1-trung-tinh.svg`, `hinh-5-18-kiem-tra.svg`, `tong-vector-chu-de.svg`): `hinh-5-1-kiem-tra.svg` và `hinh-5-1-trung-tinh.svg` đang được `exercises.md` cũ dùng — người soạn kiểm tham chiếu (có thể dùng cho Bài tập 04.5) rồi đề xuất xóa trong commit của deck.

## 14. Rủi ro

| # | Rủi ro | Cách xử lý |
|---|---|---|
| R1 | deck sát trần 72 (mạch 4 và 6 dài) | storyboard đếm trước; cắt theo thứ tự ở mục 4.3 |
| R2 | ghi chú vượt 16 000 từ (Mục 6 nhiều chứng minh) | ngân sách mục 7.1; `note_checks.py` sau mỗi mục; đẩy phần dư vào đọc thêm, không cắt chứng minh |
| R3 | số hiệu Bài 03 đổi khi ghi chú Bài 03 mới được duyệt | dấu [B03 mới], Q4 |
| R4 | bài sau dẫn số cũ của Bài 04 | `grep` mục 7.2; báo điều phối viên |
| R5 | tên, chữ ký hàm của gói Bài 03 mới khác dự kiến | chép sau khi gói Bài 03 xong; `check_practice.py` hai gói cùng số |
| R6 | viết "hội tụ nhanh" từ cận ($16/25$ so với $8/175$; 86 vòng so với 21 vòng) | ghi "đủ theo cận"; so với số vòng chạy thật |
| R7 | chép công thức bỏ số hạng của MMDS §5.4.2 thành nghiệm đúng | 8.2 b; vai rà toán kiểm Hệ quả 04.5 |
| R8 | trộn $\beta$ khi tính khối lượng rác (theo MMDS Ví dụ 5.12 hay gói mã cũ) | 8.2 a; `check_practice.py` |
| R9 | nguồn ứng dụng chưa kiểm (hai bài báo VLDB) hay số liệu hiệu năng lọt vào (tên bài báo Pixie) | chỉ dẫn ở tài liệu tham khảo; không nêu số hiệu năng |
| R10 | trích phỏng đoán của MMDS (Ask; "PageRank là TrustRank") như sự thật | 8.2 d |
| R11 | nhãn hình tràn ở 390 px (bài học Bài 13) | đo phông thật khi sinh hình |
| R12 | một phiên khác đang sửa Bài 12–13; Bài 03 đang soạn song song | không chạm tệp Bài 03, 12, 13, `lecture-course.css`, `index.html`, `NGUYEN-TAC-*.md` |
| R13 | fragment ngoài chạy tay và Tổng kết | NT-DSFA-16 c: chỉ chạy tay (mạch 2, 4, 6) và câu hỏi tự kiểm tra |
| R14 | câu điều hướng sang Bài 05 (phân loại chủ đề bằng tương đồng tập từ) | một câu nêu nhu cầu, không nhắc bài sau (GC-DSFA-16); trang Tổng kết có một dòng nối Bài 05 theo `source.md` |

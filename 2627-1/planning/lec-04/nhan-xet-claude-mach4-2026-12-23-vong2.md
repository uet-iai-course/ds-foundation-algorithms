# Nhận xét của Claude CLI (thay Codex): mạch 4 "Phát hiện liên kết rác: TrustRank", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 12 trang (lec04-s04-00, lec04-s04-01, lec04-s04-02, lec04-s04-03, lec04-s04-04, lec04-s04-05, lec04-s04-06, lec04-s04-07, lec04-s04-08, lec04-s04-09, lec04-s04-10, lec04-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Phát hiện liên kết rác: TrustRank" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s04-00, lec04-s04-01, lec04-s04-02, lec04-s04-03, lec04-s04-04, lec04-s04-05, lec04-s04-06, lec04-s04-07, lec04-s04-08, lec04-s04-09, lec04-s04-10, lec04-s04-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 4 "Phát hiện liên kết rác: TrustRank" (bản sau chỉnh sửa)

## Tóm tắt

Bản này gần như chưa sửa theo nhận xét lần trước. Trong 11 đề xuất, chỉ có một phần nhỏ của đề xuất 3 được thực hiện: lec04-s04-02 nay ghi nguồn của x là $x=\tfrac45\cdot\tfrac12 r^*_{\mathrm C}$, $m=2$, $n=7$. Các đề xuất còn lại chưa được làm. Trong đó có những chỗ đáng sửa nhất:
- chứng minh và hai kịch bản lẫn nhau ở lec04-s04-03;
- bước tạo "thứ tự rà soát" trong mã giả lec04-s04-05;
- con số 0,120 không kiểm được ở lec04-s04-07;
- ký hiệu $x_\rho$, $b_{\mathrm Y}$ chưa định nghĩa ở lec04-s04-09;
- ngưỡng 0,16 không rõ nguồn gốc ở lec04-s04-10.

Mọi đề xuất cũ đều sửa trong trang, không cần thêm trang, nên ngân sách trang không cản việc sửa. Phần khung của mạch vẫn tốt:
- phân tích cụm có đủ số liệu và đúng;
- bảng chạy tay hiện dần đúng chuẩn;
- hình "mất (2), (3)" nối được phân tích cụm với ý tưởng TrustRank.

Tôi đã kiểm lại các con số trên trang và thấy đều đúng:
- hàng 2, hàng 3 và các giá trị Δ trong bảng chạy tay;
- $38/1015\cdot25/9+8/63+5/63=9/29$;
- $x_\rho=38/725$, $y_\rho=38/261$;
- tổng các giá trị TrustRank bằng 1;
- con số 0,120: tôi tự giải lại cho trường hợp C cụt, được $\rho_{\mathrm C}\approx0{,}145$, rồi $y=\tfrac{52}{63}\rho_{\mathrm C}\approx0{,}120$.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, chỉ một bình luận trên trang C và hai trang hỗ trợ đã đưa Y lên đầu PageRank (0,310, gấp 3 lần A). Phần này tìm hiểu cụm nâng điểm Y bằng cách nào:
- một phần điểm từ ngoài vào bị nhân lên qua vòng Y → P → Y;
- khoảng hai phần ba điểm của Y lại đến từ dịch chuyển rơi vào cụm.

Vì vậy phần này đổi nơi dịch chuyển: người lướt chỉ nhảy về các trang đã có người kiểm (tập T), và điểm thu được là TrustRank. Mạch đi theo thứ tự sau:
1. Phân tích cụm (lec04-s04-01, -02).
2. Tính chất "trang không tới được thì có điểm 0" (-03).
3. TrustRank: định nghĩa, mã giả, chạy tay, cài đặt, đánh giá (-04 → -08).
4. Kết quả: Y rơi từ 0,310 xuống 0,146, nhưng ngưỡng nào bắt được Y cũng bắt nhầm A và C (-09, -10). Hạn chế này mở đường cho mạch sau.

### 2. Các phương pháp và thuật toán

**a) Phân tích cụm dạng đơn giản (lec04-s04-01, -02)**
- *Ý tưởng:* viết phương trình điểm cho trang đích và các trang hỗ trợ, rồi giải ra y để biết điểm của Y đến từ đâu.
- *Kể bằng lời:*
  - Y nhận ba dòng điểm: từ trang ngoài (C), từ các trang hỗ trợ trả về, và phần dịch chuyển của chính nó.
  - Mỗi trang hỗ trợ nhận một phần điểm của Y cộng phần dịch chuyển của nó, rồi trả hết về Y.
  - Điểm đi một vòng Y → P → Y thì còn lại 0,64. Cộng dồn các vòng, điểm từ ngoài được nhân 25/9.
  - Phần dịch chuyển rơi vào trang hỗ trợ tăng theo số trang hỗ trợ. Vì vậy dựng càng nhiều trang hỗ trợ thì Y càng cao.
- *Vì sao giải được vấn đề:* phân tích này chỉ ra chỗ cần đánh. Thanh ở -02 cho thấy 0,206 trên 0,310 điểm của Y là dịch chuyển.
- *Khác trước:* mạch 1 chỉ kiểm một hàng của phương trình điểm cố định. Ở đây có công thức đóng cho y theo x, m, n.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-02) Bước đi từ $(x+\beta mb+b)/(1-\beta^2)$ về dạng ba số hạng. Phải tự thấy $b/(1-\beta)=1/n$ thì mới ra $\frac{\beta}{1+\beta}\cdot\frac mn$ và $\frac1{n(1+\beta)}$.
  - (lec04-s04-02) Giá trị $r^*_{\mathrm C}=19/203$: trang ghi công thức của x nhưng không ghi số này. Sinh viên phải nhớ lại lec04-s01-09. Đây là chỗ đã khá hơn bản trước.

**b) Tính chất "không tới được từ nơi dịch chuyển thì có điểm 0" (lec04-s04-03)**
- *Ý tưởng:* điểm chỉ nằm ở những nơi người lướt tới được, tính từ chỗ họ nhảy về.
- *Kể bằng lời:* người lướt chỉ nhảy về B, D thì chỉ đi lại trong vùng A, B, C, D. Vùng này không có lối ra, nên toàn bộ điểm nằm trong vùng. Y, P₁, P₂ được 0.
- *Vì sao giải được vấn đề:* nếu cụm không có cửa vào từ vùng tin cậy thì cụm không có điểm nào.
- **Không rút ra được từ trang chiếu (lec04-s04-03):**
  - Lý do vùng "giữ trọn tổng 1". Trang chỉ có một câu "không lối ra và nhận mọi dịch chuyển", không có phép cân bằng điểm.
  - Ý nghĩa thẻ "dịch chuyển đều: 0,206" gắn trên Y, ngay cạnh nhãn "điểm 0". Hình đặt hai kịch bản lên cùng một nút mà không ghi kịch bản nào là PageRank thường. Sinh viên dễ hiểu là Y vẫn có 0,206.

**c) TrustRank (lec04-s04-04 → -08)**
- *Ý tưởng:* chạy lại đúng PageRank theo chủ đề, với tập chủ đề là T, các trang tốt đã có người kiểm.
- *Kể bằng lời từng bước:*
  1. Mỗi trang trong T nhận phần nhảy bằng 1 chia số trang của T; các trang khác nhận 0.
  2. Điểm ban đầu bằng chính phân phối đó: B, D mỗi trang 1/2.
  3. Mỗi vòng, mỗi trang chia 4/5 điểm của mình đều cho các trang nó trỏ tới. Riêng B, D được cộng thêm 1/10.
  4. Đo tổng thay đổi và dừng khi nhỏ hơn τ (ví dụ dừng ở vòng 74).
  5. Trên hình, "tin cậy" đi xa thêm một liên kết mỗi vòng: vòng 1 tới A, C; vòng 2 tới Y; vòng 3 tới P₁, P₂.
- *Vì sao giải được vấn đề:* cụm không nhận dịch chuyển nên mất số hạng (2) và (3) (hình ở -04). Y chỉ còn nhận điểm qua một cửa là C → Y. Thêm trang hỗ trợ không còn tác dụng.
- *Khác trước:* so với PageRank, chỉ khác nơi dịch chuyển. So với PageRank theo chủ đề, thuật toán giống hệt và gọi lại nguyên hàm. Chỉ khác cách chọn tập (kiểm tay) và mục đích sử dụng.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-05) Từ điểm ρ đi tới "phát hiện" như thế nào. Mã giả chỉ trả ρ; không có bước nào xếp thứ tự rà soát hay đánh dấu, dù lec04-s01-08 đã hứa đầu ra "thứ tự rà soát".
  - (lec04-s04-07) Con số "Y vẫn được 0,120" không có phép tính nào đi kèm. Trang cũng không nói rằng bỏ thêm C → A là để biến C thành nút cụt.
  - (lec04-s04-08) "Tập hạt giống (seed set)" không được nói là chính T. Trang cũng không cho biết người kiểm phải xem bao nhiêu trang.
  - (lec04-s04-08) Lý do ví dụ cần 74 vòng, gần mức xấu nhất 86, trong khi đồ thị bốn trang ở mạch 2 chỉ cần 20–23 vòng.

**d) Đánh dấu theo ngưỡng (lec04-s04-09, -10)**
- *Ý tưởng:* trang có TrustRank thấp thì bị nghi.
- *Kể bằng lời:* xếp các trang lên trục điểm, kẻ vạch ngưỡng; trang bên trái vạch bị đánh dấu. Y (0,146) và A (0,145) sát nhau, nên vạch nào bắt được Y cũng bắt A, C.
- **Không rút ra được từ trang chiếu (lec04-s04-10):**
  - Ngưỡng 0,16 lấy từ đâu.
  - "Một số không tách được" là những trang nào.
  - Lời giải (b) ("xin liên kết D → Y") phá giả thiết nào ở -04.

### 3. Các công thức chính

- **$x=\sum_{j\in J}\beta r^*_j/d_j$ (-01):** mỗi trang ngoài trỏ vào Y gửi cho Y 4/5 điểm của nó, chia đều theo số liên kết ra. Cộng lại được điểm từ ngoài vào Y. Đọc được từ mũi tên x trên hình.
- **$p=\beta y/m+b$, $y=x+\beta mp+b$ (-01):**
  - mỗi trang hỗ trợ nhận một phần m của 4/5 điểm Y, cộng phần dịch chuyển b;
  - Y nhận điểm từ ngoài, cộng 4/5 điểm của cả m trang hỗ trợ, cộng b.
  - Đọc được từ nhãn trên cạnh và mũi tên chấm.
- **$y=x+\beta^2y+\beta mb+b$ và $y=(\dots)/(1-\beta^2)$ (-01):**
  - $\beta^2 y$ là phần điểm của Y đi vòng qua P rồi quay về (nhãn "giữ β² = 0,64");
  - chuyển vế thì mẫu số là 1 − β².
  - Bước thế p vào không được viết ra, nhưng đoán được.
- **Dạng ba số hạng (-02):**
  - (1) điểm từ ngoài nhân hệ số khuếch đại, $x+\beta^2x+\beta^4x+\dots$; trên thanh là các khúc 0,037, 0,024, …;
  - (2) dịch chuyển vào trang hỗ trợ rồi chảy về Y, tăng theo m;
  - (3) dịch chuyển rơi thẳng vào Y.
  - Số liệu 0,104 + 0,127 + 0,079 = 0,310 khớp với mạch 1.
  - Riêng bước đại số tạo ra (2), (3) thì **không rút ra được từ trang chiếu (lec04-s04-02)**.
- **$\rho=r^*_{v_T}$ và $(v_T)_i$ (-04):** TrustRank là điểm cố định khi người lướt chỉ nhảy về T; mỗi trang tin cậy nhận phần nhảy như nhau.
- **$n+K(5n+\ell)$; $16n$ byte (-08):** n phép toán để lập phân phối tin cậy, cộng K vòng của PageRank theo chủ đề. Rút ra được nhờ mạch 2.
- **$y_\rho=x_\rho/(1-\beta^2)$ (-09):**
  - số hạng (2), (3) bị gạch vì cụm không nhận dịch chuyển; còn lại điểm từ ngoài nhân 25/9.
  - Ý nghĩa của $x_\rho$ và $b_{\mathrm Y}=b_{\mathrm P_k}=0$ thì **không rút ra được từ trang chiếu (lec04-s04-09)**: chưa được định nghĩa, và trước đó b là một số chung cho mọi trang.
- **$x_\rho=38/725>x=38/1015$ (-09):**
  - phép so sánh đọc được;
  - ý nghĩa của nó (TrustRank không chặn cửa C → Y, thậm chí cửa này chuyển nhiều hơn) thì **không rút ra được từ trang chiếu (lec04-s04-09)**.

---

## Đối chiếu với nhận xét lần trước

| # | Đề xuất | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Chứng minh một dòng; tách hai kịch bản trên Y | -03 | **Chưa làm** | Câu và thẻ "dịch chuyển đều: 0,206" giữ nguyên |
| 2 | Mã giả: hàm lập phân phối có tên; bước ĐÁNH-DẤU / thứ tự rà soát | -05 | **Chưa làm** | Mã giả giữ nguyên 6 dòng |
| 3 | Nối nguồn của x; ghi $b/(1-\beta)=1/n$; thanh hiện dần | -02 | **Làm một phần** | Đã ghi $x=\frac45\cdot\frac12r^*_{\mathrm C}$, m = 2, n = 7: đúng hướng, nhưng thiếu giá trị 19/203. Chưa có bước $b/(1-\beta)$. Không có lượt bấm nào |
| 4 | Viết bước thế $\beta m p=\beta^2y+\beta mb$ | -01 | Chưa làm | Ảnh hưởng nhỏ |
| 5 | Hình nút cụt, phép tính 0,120, lựa chọn thiết kế, cách chọn T | -07 | **Chưa làm** | Trang vẫn chỉ có hai gạch đầu dòng, hơn nửa trang trống |
| 6 | Bất biến ba vế; số vòng gồm cả trung bình; người kiểm theo \|T\| | -08 | **Chưa làm** | "xem tập hạt giống (seed set)" vẫn không nối với T |
| 7 | Định nghĩa $x_\rho$, $b_{\mathrm Y}$; nêu hệ quả của $x<x_\rho$; tiêu đề "Đánh giá" | -09 | Chưa làm | |
| 8 | Nêu nguồn gốc ngưỡng; nối lời giải (b) với giả thiết cách ly | -10 | Chưa làm | |
| 9 | Một ô tính mẫu trong bảng chạy tay | -06 | Chưa làm | Nhãn "×4/5·1/2" trên cạnh C → Y đã có sẵn, chỉ cần nối với một ô |
| 10 | Câu "Ý tưởng" bằng chữ | -04 | Chưa làm | |
| 11 | Bài tập có hình thu nhỏ và gợi ý kiểm | -11 | Chưa làm | Trang vẫn trơ |

Đánh giá chung: mức thực hiện rất thấp, khoảng 0,5/11. Phần đã làm ở -02 là phần dễ nhất. Các chỗ sinh viên không tự kể lại được nằm ở -03, -05, -07, -09, -10 và vẫn còn nguyên.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ | lec04-s01-08, -09; -00 nhắc lại | Đạt. Nhưng đầu ra "thứ tự rà soát" không được thực hiện ở đâu trong mạch |
| Ứng dụng | lec04-s01-12 | Đạt, chỉ nêu một lần |
| Tính chất (có chứng minh) | -01, -02 giải đủ; -03 chỉ có mệnh đề | **Lệch:** -03 thiếu chứng minh |
| Ý tưởng | -04, viết dưới dạng "Định nghĩa" | Lệch nhẹ: ý tưởng chỉ nằm trong hình ("mất (2), (3)"), không có câu "Ý tưởng" |
| Mã giả | -05 | **Lệch:** có gọi lại PAGERANK-THEO-CHỦ-ĐỀ (tốt), nhưng thiếu bước tạo đầu ra đã hứa. Bước lập $v_T$ chưa có tên hàm (nhẹ) |
| Chạy tay ngay sau, hiện dần | -06, sáu lượt bấm | Đạt |
| Cài đặt | -07 | Mỏng: hai ý, không hình; số 0,120 không kiểm được; không có ý chọn T |
| Đánh giá | -08 | **Lệch:** bất biến thiếu "cách giữ" (thiếu vế kết thúc); thiếu trường hợp trung bình ("ví dụ 74" không phải trung bình); không giải thích vì sao 74 vòng |
| Đánh giá chất lượng | -09, -10 | Lệch vị trí: mệnh đề bảo đảm nằm sau trang "Đánh giá" như một mục mới, không gắn nhãn là phần của đánh giá |
| Cải tiến | mạch 5, -10 làm cầu nối | Đạt (ngoài phạm vi chấm) |
| Bài tập cuối mạch | -11 | Đạt về vị trí; trang trơ |

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

Đề xuất 1–5 là các đề xuất cũ chưa làm, xếp lại theo mức cần sửa. Đề xuất 6 và 7 có thêm ý mới.

**1. lec04-s04-03: chứng minh một dòng, tách hai kịch bản**
- Dưới mệnh đề, thay câu hiện có bằng: "Gọi R là tổng điểm của vùng. Vùng không lối ra, không nút cụt nên giữ βR; mọi dịch chuyển (1 − β) rơi vào vùng. Vậy R = βR + (1 − β), suy ra R = 1, và ngoài vùng còn 0."
- Đổi thẻ trên Y thành hai dòng có nhãn kịch bản:
  - "PageRank, bỏ C → Y: Y = 0,206 (= (2) + (3), x = 0)";
  - "Dịch chuyển về B, D: Y = 0".
- Cho dòng thứ hai hiện ở lượt bấm sau. Sinh viên sẽ thấy đúng điều mạch cần: đổi nơi dịch chuyển xóa phần 0,206.

**2. lec04-s04-05: mã giả cho ra đầu ra đã hứa**
- Thêm hai dòng cuối:
  - "▷ rà soát";
  - "trả (ρ, các trang xếp theo ρ tăng dần)".
- Nếu muốn có hàm con, đặt tên THỨ-TỰ-RÀ-SOÁT(ρ).
- Điểm mạnh về sư phạm: thứ tự này trên ví dụ là P₁, P₂ (0,058) → C (0,131) → A (0,145) → Y (0,146) → B, D. Người kiểm phải xem hai trang tốt C, A **trước** Y. Đây là bằng chứng trực quan cho hạn chế ở -10, và nó đến từ chính đầu ra của thuật toán.
- Không cần thêm trang: khối mã còn chỗ.

**3. lec04-s04-07: cài đặt có hình, có số kiểm được**
- Trang còn trống hơn nửa. Thêm hình nhỏ đồ thị bảy trang:
  - cạnh C → Y và C → A gạch bỏ, C viền nét đứt, nhãn "cụt";
  - từ C có các mũi tên chấm rải đều "$\beta\rho_{\mathrm C}/7$" vào cả bảy trang, tô đậm ba mũi tên vào Y, P₁, P₂.
- Dưới hình viết, theo đúng khung của -01 (thay b bằng $\beta\rho_{\mathrm C}/7$, x = 0): "$y=\frac{2\beta^2+\beta}{7(1-\beta^2)}\rho_{\mathrm C}=\frac{52}{63}\rho_{\mathrm C}\approx\frac{52}{63}\cdot0{,}145\approx0{,}120$". Tôi đã kiểm: $\rho_{\mathrm C}\approx0{,}145$ trong biến thể này.
- Thêm một câu về lựa chọn thiết kế: "Bù theo $v_T$ thì Y = 0, nhưng phải sửa hàm; bài giữ bù chia đều để gọi lại nguyên hàm và ghép được (mạch 3)."
- Thêm ý chọn T: lấy trang có PageRank cao rồi kiểm tay, hoặc lấy miền do tổ chức tin cậy quản lý.

**4. lec04-s04-09: định nghĩa ký hiệu, nói hệ quả**
- Thêm "$x_\rho$: như x, thay $r^*$ bằng ρ".
- Thêm "$b_{\mathrm Y}=b_{\mathrm P_k}=0$ vì $v_T$ bằng 0 trên cụm".
- Cạnh dấu "<" thêm nhãn: "cửa C → Y không bị chặn, còn chuyển nhiều hơn; TrustRank chỉ xóa phần cụm tự tạo".
- Đổi tiêu đề thành "Đánh giá chất lượng: TrustRank của trang đích" để khớp bước đánh giá.

**5. lec04-s04-10: ngưỡng có nguồn gốc**
- Thay "ngưỡng 0,16" bằng "mọi ngưỡng trên 0,146 (bắt Y) đều trên 0,145 (A)". Nếu giữ 0,16 thì ghi rõ "một ngưỡng minh họa".
- Ở lời giải (b), thêm "D ∈ T trỏ vào cụm: phá giả thiết cách ly gần đúng (-04)".
- Thông điệp "ngưỡng bắt nhầm A, C" xuất hiện lại gần nguyên văn ở lec04-s05-01 và trục trên của lec04-s05-05. Nên để -10 chỉ nêu ngắn ("sát nhau") và nhường phần trục số chi tiết cho mạch 5.

**6. lec04-s04-08: đánh giá đủ ba mặt, giải thích số 74 (có ý mới)**
- Bất biến viết đủ ba vế: khởi tạo $\rho^0=v_T$; duy trì $F_{v_T}$ giữ phân phối (lec04-s02-02); kết thúc $\Delta\le\tau$ cho sai số $\le4\tau$ (lec04-s02-08).
- Hàng "Số vòng" ghi: tốt nhất 1; xấu nhất 86; bảy trang 74; bốn trang 20–23.
- Kèm lý do số vòng lớn, có thể tự kiểm:
  - cụm Y ↔ P₁, P₂ không có lối ra và đi theo hai bước luân phiên (Y sang P, P về Y), nên sai số trong cụm chỉ giảm đúng β mỗi vòng, tức là tốc độ xấu nhất;
  - bảng -06 đã cho thấy điều này: $\Delta_2/\Delta_1=\frac{16/125}{4/25}=\frac45=\beta$.
  - Nên ghi tỷ số này thành nhãn nhỏ cạnh cột Δ ở -06 và dẫn lại ở -08.
- Đổi hàng "Người kiểm" thành "|T| trang (tập T, seed set); không phụ thuộc m". Đây là điểm mạnh so với lec04-s01-08 ("người kiểm xem ít trang; cụm lớn tùy ý").

**7. lec04-s04-06: một ô tính mẫu**
- Nối nhãn "×4/5·1/2" trên cạnh C → Y với ô Y hàng 2 bằng một chú thích: "$Y^2=\frac45\cdot\frac12\cdot C^1=\frac45\cdot\frac12\cdot\frac15=\frac2{25}$".
- Đổi "một liên kết mỗi vòng" thành "tin cậy đi xa thêm một liên kết mỗi vòng: A, C → Y → P".
- Tùy chọn: ghi "B = C + 1/10 ở mọi vòng" để sinh viên tự kiểm bảng.

**8. lec04-s04-02: hoàn tất đề xuất cũ**
- Bổ sung giá trị: "$r^*_{\mathrm C}=19/203$ (lec04-s01-09)".
- Dưới nhãn (2), (3) ghi nhỏ: "$b/(1-\beta)=1/n$".
- Cho thanh hiện dần theo bốn lượt bấm:
  1. đoạn (1) và các khúc "giữ β²";
  2. đoạn (2), nhãn "tăng theo m";
  3. đoạn (3) và ngoặc "dịch chuyển: 0,206";
  4. thanh A.

**9. lec04-s04-04: câu ý tưởng**
- Thêm: "Ý tưởng: chỉ nhảy về T, nên cụm mất (2) 0,127 và (3) 0,079; chỉ còn cửa C → Y." Ghi số cạnh hai ô mẫu gạch ngang để nối thẳng với thanh ở -02.

**10. lec04-s04-01: bước thế**
- Thêm một dòng tô màu: "$\beta m\,p=\beta m(\beta y/m+b)=\beta^2y+\beta mb$". Dòng này giải thích nhãn "giữ β² = 0,64".

**11. lec04-s04-11: bài tập có hình**
- Thêm hình thu nhỏ đồ thị bốn trang, B viền đôi, $v_T=(0,1,0,0)$.
- Thêm gợi ý kiểm: tổng bằng 1; so với $S=\{\mathrm B,\mathrm D\}$ ở lec04-s02-01.
- Thêm ghi chú: kết quả dùng lại ở Bài tập 04.4.

---

## Ngân sách trang (NT-DSFA-16)

- Đếm theo `cac-mach-khac.md` (tính cả trang tựa lec04-s01-01 và trang tài liệu tham khảo lec04-s07-07), phần giảng mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang**, đúng bằng trần. Nhận xét trước đếm 71, có lẽ vì tính mạch 7 là 7 trang. Dù tính theo cách nào thì cũng gần như không còn chỗ.
- Mọi đề xuất ở trên đều **sửa trong trang**; mạch 4 giữ 12 trang, net 0. Các trang -07, -08, -11 đang trống nhiều nên đủ chỗ cho hình và chữ thêm vào.
- Nếu tác giả muốn có riêng một trang (ví dụ trang "chọn T"), cách lấy chỗ là **gộp lec04-s04-09 và lec04-s04-10** thành một trang có lượt bấm, như lec04-s05-04:
  - lượt đầu: mệnh đề và câu hỏi;
  - lượt sau: lời giải và trục số, thay vào chỗ ô câu hỏi.
- Phần trục ngưỡng của -10 vốn trùng với lec04-s05-01 và lec04-s05-05, nên gộp như trên mất ít nội dung.

---

## Chấm điểm

Điểm gần như giữ nguyên so với lần trước, vì nội dung trang gần như không đổi. Ba tiêu chí có điều kiện ở dưới 9 vì mục Kể lại còn nhiều chỗ "không rút ra được từ trang chiếu":
- Ý đồ của mạch, Hiểu trực quan thuật toán: thiếu ở -03, -05, -07, -10;
- Liên kết ví dụ–toán: ý 3 thiếu ở -02 và -09.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

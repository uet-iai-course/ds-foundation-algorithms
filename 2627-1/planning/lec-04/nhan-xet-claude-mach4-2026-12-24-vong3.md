# Nhận xét của Claude CLI (thay Codex): mạch 4 "Phát hiện liên kết rác: TrustRank", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 12 trang (lec04-s04-00, lec04-s04-01, lec04-s04-02, lec04-s04-03, lec04-s04-04, lec04-s04-05, lec04-s04-06, lec04-s04-07, lec04-s04-08, lec04-s04-09, lec04-s04-10, lec04-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét mạch 4 "Phát hiện liên kết rác: TrustRank" (bản sau chỉnh sửa, vòng 3)

## Tóm tắt

Bản này có sửa, nhưng ít. Trong 11 đề xuất của lần trước:
- **Làm xong 1 đề xuất:** #10, lec04-s04-01 đã có dòng thế $\beta m p=\beta^2y+\beta m b$.
- **Làm một phần 3 đề xuất:**
  - #1, lec04-s04-03: đã bỏ thẻ "dịch chuyển đều: 0,206" gây hiểu lầm, nhưng vẫn chưa có chứng minh.
  - #7, lec04-s04-09: đã bỏ ký hiệu $b_{\mathrm Y}$ chưa định nghĩa. Nay có mũi tên "Y, P$_k\notin T$" và hai phép tính $x_\rho$, $x$ đặt song song, nên sinh viên tự suy ra được nghĩa của $x_\rho$. Nhưng trang vẫn chưa nói hệ quả của $x<x_\rho$.
  - #3, lec04-s04-02: như vòng trước. Nay giá trị $19/203$ hiện ở -09, nhưng -02 vẫn chưa có.
- **Chưa làm 7 đề xuất:** #2 (-05), #5 (-07), #6 (-08), #8 (-10), #9 (-06), #10 cũ/9 mới (-04), #11 (-11).

Mức thực hiện khoảng **2,5/11**. Bốn chỗ sinh viên không tự kể lại được vẫn còn nguyên:
- đầu ra "thứ tự rà soát" đã hứa ở lec04-s01-08 nhưng không có ở đâu trong mạch (-05, -10);
- con số 0,120 ở -07 không kiểm được;
- ngưỡng 0,16 ở -10 không có nguồn gốc;
- trang đánh giá -08 còn thiếu.

Tôi đã kiểm lại các con số trên trang và thấy đều đúng:
- Hàng 1–3 của bảng -06, ví dụ $C^2=\frac45(\frac13\cdot\frac15+\frac12\cdot\frac3{10})=\frac{13}{75}$. Các giá trị $\Delta$ cũng đúng: $\frac45,\frac4{25},\frac{16}{125}$.
- Phép cộng ở -02: $\frac{190}{1827}+\frac{377}{1827}=\frac{567}{1827}=\frac9{29}$.
- Ở -09: $\rho_{\mathrm C}=19/145$, $y_\rho=38/261$.
- Con số 0,120 ở -07: tôi tự giải biến thể C cụt, được $\rho_{\mathrm C}\approx0{,}1454$. Mỗi trang nhận phần bù $e=\beta\rho_{\mathrm C}/7\approx0{,}0166$; cụm giữ $12\rho_{\mathrm C}/7\approx0{,}249$; $y=\frac{52}{63}\rho_{\mathrm C}\approx0{,}120$. Tổng các trang bằng 1.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, một bình luận trên trang C cộng hai trang hỗ trợ đã đẩy Y lên đầu PageRank (0,310). Phần này mổ xẻ cụm và thấy hai nguồn điểm. Thứ nhất, điểm từ ngoài vào bị nhân 25/9 qua vòng Y → P → Y. Thứ hai, khoảng hai phần ba điểm của Y (0,206) là dịch chuyển rơi vào cụm, và phần này tăng khi có thêm trang hỗ trợ.

Phần này đi theo thứ tự sau:
1. Phân tích cụm (-01, -02).
2. Tính chất: trang không tới được từ nơi dịch chuyển thì có điểm 0 (-03).
3. TrustRank: chỉ cho người lướt nhảy về các trang đã kiểm. Gồm định nghĩa, mã giả, chạy tay, cài đặt, đánh giá (-04 → -08).
4. Kết quả: Y giảm từ 0,310 xuống 0,146 và chỉ tăng được bằng cách xin liên kết từ trang tin cậy. Nhưng ngưỡng nào bắt được Y cũng bắt nhầm A, C (-09, -10).

### 2. Các phương pháp và thuật toán

**a) Phân tích cụm dạng đơn giản (lec04-s04-01, -02)**
- *Ý tưởng:* viết phương trình điểm cho Y và các trang hỗ trợ, giải ra y để biết điểm của Y đến từ đâu.
- *Kể bằng lời:*
  - Y nhận ba dòng điểm: từ trang ngoài (C qua mũi tên x), từ các trang hỗ trợ trả về, và phần dịch chuyển b của chính nó.
  - Mỗi trang hỗ trợ nhận một phần m của 4/5 điểm Y, cộng b, rồi gửi hết 4/5 về Y.
  - Điểm đi một vòng Y → P → Y còn lại 0,64. Dòng thế mới ở -01 cho thấy rõ $\beta m p$ tách thành $\beta^2 y$ (phần quay về) và $\beta m b$ (dịch chuyển của trang hỗ trợ).
  - Chuyển vế, mẫu số là $1-\beta^2$. Cộng dồn các vòng, điểm từ ngoài được nhân 25/9: 0,037 rồi 0,024, rồi nhỏ dần.
- *Vì sao giải được vấn đề:* thanh ở -02 cho thấy 0,206 trên 0,310 điểm của Y là dịch chuyển, và phần (2) tăng theo m. Đó là chỗ cần đánh.
- *Khác trước:* mạch 1 chỉ kiểm một hàng của phương trình. Ở đây có công thức đóng cho y theo x, m, n.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-02) Bước đi từ $\frac{x+\beta mb+b}{1-\beta^2}$ sang hai số hạng $\frac{\beta}{1+\beta}\cdot\frac mn$ và $\frac1{n(1+\beta)}$. Phải tự thấy $b/(1-\beta)=1/n$.
  - (lec04-s04-02) Giá trị $r^*_{\mathrm C}=19/203$: trang chỉ ghi $x=\frac45\cdot\frac12r^*_{\mathrm C}$. Đến -09 mới thấy số này.

**b) Tính chất "không tới được từ nơi dịch chuyển thì có điểm 0" (lec04-s04-03)**
- *Ý tưởng:* điểm chỉ nằm ở nơi người lướt tới được, tính từ chỗ họ nhảy về.
- *Kể bằng lời:* giả sử bỏ C → Y. Người lướt nhảy về B, D thì chỉ đi lại trong vùng A, B, C, D. Vùng này không có lối ra, nên Y, P₁, P₂ được 0. Bản này đã bỏ thẻ 0,206, nên hình không còn gây hiểu lầm.
- *Vì sao giải được vấn đề:* nếu cụm không có cửa vào từ vùng tin cậy thì cụm trắng điểm.
- **Không rút ra được từ trang chiếu (lec04-s04-03):**
  - Vì sao vùng "giữ trọn tổng 1". Câu "Không lối ra, nhận mọi dịch chuyển" là ý của chứng minh nhưng thiếu bước cân bằng $R=\beta R+(1-\beta)$.
  - Vì sao mệnh đề cần giả thiết "không có nút cụt". Mặt trang không nối giả thiết này với hiện tượng ở -07.

**c) TrustRank (lec04-s04-04 → -08)**
- *Ý tưởng:* chạy đúng PageRank theo chủ đề, với tập chủ đề là T, các trang đã có người kiểm.
- *Kể bằng lời từng bước:*
  1. Mỗi trang trong T nhận phần nhảy bằng 1 chia số trang của T; các trang khác nhận 0.
  2. Bắt đầu từ chính phân phối đó: B, D mỗi trang 1/2.
  3. Mỗi vòng, mỗi trang chia 4/5 điểm của mình đều cho các trang nó trỏ tới. B, D được cộng thêm 1/10.
  4. Đo tổng thay đổi, dừng khi nhỏ hơn τ (ví dụ dừng ở vòng 74).
  5. Trên hình, "tin cậy" lan thêm một liên kết mỗi vòng: vòng 1 tới A, C; vòng 2 tới Y; vòng 3 tới P₁, P₂.
- *Vì sao giải được vấn đề:* cụm không nhận dịch chuyển nên mất (2) và (3) (hai ô mẫu gạch ngang ở -04). Y chỉ còn cửa C → Y.
- *Khác trước:* thuật toán giống hệt PageRank theo chủ đề và gọi lại nguyên hàm. Chỉ khác cách chọn tập (kiểm tay) và mục đích. Khi $T=V$ thì ra PageRank của Bài 03.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-05) Từ ρ đến "phát hiện" thế nào. Mã giả chỉ trả ρ; không có bước tạo "thứ tự rà soát" như lec04-s01-08 đã hứa.
  - (lec04-s04-07) "Y vẫn được 0,120" không có phép tính, không có hình. Trang không nói bỏ C → A là để C thành nút cụt, cũng không nói đây là trường hợp phá giả thiết của mệnh đề ở -03.
  - (lec04-s04-08) "Tập hạt giống (seed set)" là gì; nó có phải chính T không. Người kiểm phải xem bao nhiêu trang.
  - (lec04-s04-08) Vì sao ví dụ cần 74 vòng, gần mức xấu nhất 86, trong khi đồ thị bốn trang ở lec04-s02-09 chỉ cần 20–23 vòng.

**d) Đánh dấu theo ngưỡng TrustRank (lec04-s04-09, -10)**
- *Ý tưởng:* trang có TrustRank thấp thì bị nghi.
- *Kể bằng lời:*
  - Với T ngoài cụm, công thức của y mất hai số hạng dịch chuyển, chỉ còn điểm từ ngoài nhân 25/9.
  - Thêm trang hỗ trợ không giúp gì; chỉ xin liên kết từ D mới tăng được.
  - Trên trục số, Y (0,146) sát A (0,145), nên vạch bắt được Y cũng bắt A, C.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-10) Ngưỡng 0,16 lấy từ đâu.
  - (lec04-s04-10) "Một số không tách được" là những trang nào.
  - (lec04-s04-10) Lời giải (b) phá giả thiết "cách ly gần đúng" ở -04 thế nào.
  - (lec04-s04-09) Vì sao $x_\rho>x$, tức là TrustRank lại làm cửa C → Y chuyển *nhiều hơn*. Sinh viên dễ thắc mắc: "TrustRank phạt cụm mà cửa vào lại rộng ra?"

### 3. Các công thức chính

- **$x=\sum_{j\in J}\beta r^*_j/d_j$ (-01):** mỗi trang ngoài trỏ vào Y gửi 4/5 điểm của nó, chia theo số liên kết ra; cộng lại là điểm từ ngoài vào Y. Đọc được từ mũi tên x.
- **$p=\beta y/m+b$; $y=x+\beta mp+b$ (-01):** đọc được từ nhãn βy/m, βp trên cạnh và mũi tên chấm b.
- **$\beta m p=\beta^2y+\beta mb$ (-01, mới):**
  - $\beta^2y$ là phần điểm của Y đi vòng qua P rồi quay về, khớp nhãn "giữ β² = 0,64";
  - $\beta mb$ là dịch chuyển rơi vào m trang hỗ trợ rồi chảy về Y.
  - Đã rút ra được; vòng trước chưa được.
- **$y=(x+\beta mb+b)/(1-\beta^2)$ (-01):** mẫu số $1-\beta^2$ là do điểm quay vòng. Rút ra được.
- **Dạng ba số hạng (-02):**
  - (1) điểm từ ngoài nhân hệ số khuếch đại, $x+\beta^2x+\dots$, ứng với các khúc 0,037, 0,024, … trên thanh;
  - (2) dịch chuyển vào trang hỗ trợ, tăng theo m;
  - (3) dịch chuyển vào đích.
  - 0,104 + 0,127 + 0,079 = 0,310 khớp với mạch 1.
  - Riêng bước đại số tạo ra (2), (3) thì **không rút ra được từ trang chiếu (lec04-s04-02)**.
- **$\rho=r^*_{v_T}$, $(v_T)_i$ (-04):** TrustRank là PageRank theo chủ đề với S = T. Rút ra được nhờ mạch 2.
- **$n+K(5n+\ell)$; $16n$ byte (-08):** thêm n phép toán để lập $v_T$, rồi K vòng như mạch 2. Rút ra được.
- **$y_\rho=x_\rho/(1-\beta^2)$ (-09):** hai số hạng bị gạch vì "Y, P$_k\notin T$", tức cụm không nhận dịch chuyển; còn lại điểm từ ngoài nhân 25/9. Rút ra được.
- **$x_\rho=\frac45\cdot\frac12\cdot\rho_{\mathrm C}$ đặt cạnh $x=\frac45\cdot\frac12\cdot r^*_{\mathrm C}$ (-09):** nhờ đặt song song, đọc được $x_\rho$ là "như x, thay PageRank bằng TrustRank". Phép so sánh $x<x_\rho$ đọc được. Ý nghĩa của nó và tỷ số 7/5 (sẽ là "yếu tố khoảng cách" ở mạch 5) thì **không rút ra được từ trang chiếu (lec04-s04-09)**.

---

## Đối chiếu với nhận xét lần trước

| # | Đề xuất | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Chứng minh một dòng; tách hai kịch bản trên Y | -03 | **Làm một phần** | Đã bỏ thẻ 0,206, nên hết nhầm hai kịch bản. Cách này đơn giản hơn đề xuất và chấp nhận được. Vẫn chưa có dòng cân bằng $R=\beta R+(1-\beta)$ |
| 2 | Mã giả cho ra "thứ tự rà soát" | -05 | **Chưa làm** | Đây là chỗ hổng nặng nhất về đầu ra |
| 3 | Giá trị 19/203; ghi $b/(1-\beta)=1/n$; thanh hiện dần | -02 | Như vòng trước (một phần) | 19/203 nay hiện ở -09, chưa có ở -02. Chưa có lượt bấm |
| 4 | Dòng thế $\beta mp$ | -01 | **Đã làm** | Tốt; khớp nhãn "giữ β²" |
| 5 | Hình nút cụt, phép tính 0,120, chọn T | -07 | **Chưa làm** | Trang vẫn hai gạch đầu dòng, hơn nửa trang trống |
| 6 | Bất biến ba vế; số vòng trung bình; người kiểm theo \|T\| | -08 | **Chưa làm** | |
| 7 | Định nghĩa $x_\rho$, $b_{\mathrm Y}$; hệ quả của $x<x_\rho$; đổi tiêu đề | -09 | **Làm một phần** | Bỏ $b_{\mathrm Y}$, thêm "Y, P$_k\notin T$" và hai phép tính song song: tốt. Còn thiếu hệ quả và tiêu đề |
| 8 | Nguồn gốc ngưỡng; nối (b) với giả thiết cách ly | -10 | **Chưa làm** | |
| 9 | Một ô tính mẫu trong bảng | -06 | Chưa làm | |
| 10 | Câu "Ý tưởng" | -04 | Chưa làm | |
| 11 | Bài tập có hình, gợi ý kiểm | -11 | Chưa làm | |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ | lec04-s01-08, -09 | Đạt. Nhưng đầu ra "thứ tự rà soát" vẫn không được thực hiện ở bước nào của mạch 4 |
| Ứng dụng | lec04-s01-12 | Đạt; mạch 4 không lặp lại |
| Tính chất (có chứng minh) | -01, -02 giải đủ; -03 | -01 nay đủ bước thế. **Lệch:** -03 có mệnh đề nhưng chứng minh chỉ là một cụm từ |
| Ý tưởng | -04 | Lệch nhẹ: viết dưới dạng "Định nghĩa", ý tưởng nằm trong tiêu đề và hình "mất (2), (3)", không có câu "Ý tưởng" |
| Mã giả | -05 | **Lệch:** gọi lại PAGERANK-THEO-CHỦ-ĐỀ là tốt, nhưng thiếu bước tạo đầu ra đã hứa; bước lập $v_T$ chưa có tên (nhẹ) |
| Chạy tay ngay sau, hiện dần | -06 | Đạt: sáu lượt bấm, các lớp hình đi cùng hàng bảng |
| Cài đặt | -07 | **Mỏng:** hai ý, không hình; số 0,120 không kiểm được; thiếu ý chọn T |
| Đánh giá | -08 | **Lệch:** bất biến thiếu vế kết thúc; thiếu trường hợp trung bình; "ví dụ 74" không có lý do |
| Đánh giá chất lượng | -09, -10 | **Lệch vị trí:** mệnh đề và chứng minh nằm sau trang "Đánh giá" như một mục mới. Nên gắn nhãn là phần đánh giá: bảo đảm đầu ra "điểm cụm không nâng được" |
| Cải tiến | mạch 5; -10 làm cầu nối | Đạt về cấu trúc. -10 và lec04-s05-01, lec04-s05-05 lặp cùng một trục ngưỡng 0,16 (ba lần) |
| Bài tập cuối mạch | -11 | Đúng vị trí; trang trơ |

Về vòng đầy đủ hay rút gọn: TrustRank thực chất là lời gọi lại PageRank theo chủ đề. Giữ vòng đầy đủ là hợp lý vì nó là thuật toán chính của bài toán thứ hai. Nhưng trang -07 và -08 hiện quá mỏng cho một vòng đầy đủ.

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

**1. lec04-s04-05 (và -06, -10): thực hiện đầu ra "thứ tự rà soát"**
- Thêm hàm con riêng, đặt dưới khối mã: `THỨ-TỰ-RÀ-SOÁT(ρ): trả các trang xếp theo ρ tăng dần ▷ ít tin cậy lên trước`. Không sửa giá trị trả của TRUSTRANK, nên lời gọi `(ρ, ·) ← TRUSTRANK(...)` ở lec04-s05-03 vẫn đúng. Sửa "Đầu ra" thành "ρ, số vòng; thứ tự rà soát".
- Ở -06, thêm lượt bấm 7 dưới bảng: "thứ tự rà soát: P₁, P₂ (0,058) → C (0,131) → A (0,145) → Y (0,146) → B, D". Tô C, A viền cam.
- Lợi ích sư phạm: sinh viên thấy ngay từ đầu ra của thuật toán rằng người kiểm phải xem hai trang tốt C, A **trước** Y. Đó chính là hạn chế ở -10, và -10 có thể dẫn lại thứ tự này thay vì ngưỡng 0,16.
- Ở -08 thêm một dòng "xếp thứ tự: $n\log n$".

**2. lec04-s04-07: nối với -03, có hình và số kiểm được**
- Hình nhỏ, dùng lại đồ thị -03:
  - C → Y gạch bỏ như ở -03, thêm C → A gạch bỏ; C viền nét đứt, nhãn "cụt";
  - từ C có bảy mũi tên chấm mảnh "+βρ_C/7 ≈ 0,017" tới mọi trang; ba mũi tên vào Y, P₁, P₂ tô đậm, nhãn "rò vào cụm".
- Dưới hình, theo đúng khung -01 (x = 0, b thay bằng $\beta\rho_{\mathrm C}/7$):
  - "$y=\frac{(2\beta+1)\beta}{7(1-\beta^2)}\rho_{\mathrm C}=\frac{52}{63}\rho_{\mathrm C}\approx\frac{52}{63}\cdot0{,}145\approx0{,}120$".
  - Tôi đã kiểm: $\rho_{\mathrm C}\approx0{,}1454$ và cụm giữ 0,249.
- Một câu nối: "Phá giả thiết *không nút cụt* của -03: không còn cửa nào từ T vào cụm mà Y vẫn 0,120 thay vì 0."
- Một câu về thiết kế: "Bù theo $v_T$ thì Y = 0, nhưng phải sửa hàm; bài giữ bù chia đều để gọi lại nguyên hàm."
- Một ý chọn T: lấy trang PageRank cao rồi kiểm tay; hoặc lấy miền do tổ chức tin cậy quản lý (.gov, .edu).

**3. lec04-s04-03: một dòng chứng minh**
- Thay câu thứ hai bằng: "R = tổng điểm của vùng. Không lối ra, không nút cụt: vùng giữ βR; mọi dịch chuyển 1 − β rơi vào vùng. R = βR + (1 − β) ⇒ R = 1; ngoài vùng còn 0."
- Gắn nhãn nhỏ "giả thiết không nút cụt: xem -07" để chuẩn bị cho phản ví dụ.

**4. lec04-s04-09: nói hệ quả của $x<x_\rho$ bằng hình**
- Thêm hai thanh nhỏ dùng lại thanh của -02:
  - "PageRank Y: 0,310 = (1) 0,104 + dịch chuyển 0,206";
  - "TrustRank Y: 0,146 = 0,104 × 7/5", với đoạn 0,206 gạch bỏ.
- Nhãn: "C gần T: $\rho_{\mathrm C}/r^*_{\mathrm C}=7/5$, cửa C → Y chuyển nhiều hơn; TrustRank chỉ xóa phần cụm tự tạo." Đã kiểm: $0{,}104\cdot1{,}4\approx0{,}146$, và $x_\rho/x=1015/725=7/5$.
- Tỷ số 7/5 xuất hiện lại ở lec04-s05-04 ($\rho_{\mathrm A}/r^*_{\mathrm A}=\rho_{\mathrm C}/r^*_{\mathrm C}=7/5$). Nhãn này gieo sẵn "yếu tố khoảng cách" cho mạch 5.
- Đổi tiêu đề thành "Đánh giá chất lượng: TrustRank của trang đích" để hết lệch trình tự.

**5. lec04-s04-10: ngưỡng có nguồn gốc, bớt lặp với mạch 5**
- Thay "ngưỡng 0,16" bằng "ngưỡng bắt Y phải > 0,146, nên cũng > 0,145 (A) và 0,131 (C)". Nếu giữ 0,16 thì ghi "ngưỡng minh họa".
- Lời giải (b): thêm "D ∈ T trỏ vào cụm: phá cách ly gần đúng (-04)".
- "Một số không tách được" đổi thành "A, C: trang tốt ngoài T, xa T".
- Trục số này lặp gần nguyên ở lec04-s05-01 và trục trên của lec04-s05-05. Nên rút -10 về thứ tự rà soát (đề xuất 1) cộng ngoặc "sát nhau", và nhường trục chi tiết cho mạch 5.

**6. lec04-s04-08: đánh giá đủ**
- Bất biến ghi đủ ba vế:
  - khởi tạo $\rho^0=v_T$;
  - duy trì: $F_{v_T}$ giữ phân phối (lec04-s02-02);
  - kết thúc: $\Delta\le\tau$ cho sai số $\le4\tau$ (lec04-s02-08).
- Hàng "Số vòng": tốt nhất 1; xấu nhất 86; trung bình (đo) bốn trang 20–23, bảy trang 74.
- Lý do của 74: cụm Y ↔ P đi luân phiên hai bước, không lối ra, nên sai số trong cụm chỉ giảm đúng β mỗi vòng. Bảng -06 đã cho thấy $\Delta_3/\Delta_2=\frac{16/125}{4/25}=\frac45=\beta$. Ghi tỷ số này cạnh cột Δ ở -06 và dẫn lại ở đây.
- "Người kiểm: |T| trang (tập hạt giống = T); không phụ thuộc m". Câu này trả lời đúng lời hứa "người kiểm xem ít trang; cụm lớn tùy ý" ở lec04-s01-08.

**7. lec04-s04-02: hoàn tất đề xuất cũ**
- Ghi "$r^*_{\mathrm C}=19/203$" trong ngoặc số liệu.
- Ghi nhỏ "$b/(1-\beta)=1/n$" dưới (2), (3).
- Cho thanh hiện dần theo bốn lượt bấm: (1) cùng các khúc "giữ β²", rồi (2), rồi (3) cùng ngoặc 0,206, rồi thanh A.

**8. lec04-s04-06: một ô tính mẫu**
- Nối nhãn "×4/5·1/2" trên C → Y với ô Y hàng 2: "$Y^2=\frac45\cdot\frac12\cdot C^1=\frac2{25}$".
- Đổi "một liên kết mỗi vòng" thành "tin cậy đi thêm một liên kết mỗi vòng".
- Đổi "tập tin cậy: $\rho^0=v_T$" thành "khởi tạo: $\rho^0=v_T$". Đồng thời đổi chú thích mã giả "▷ tập tin cậy" ở -05 thành "▷ phân phối tin cậy".

**9. lec04-s04-04: câu ý tưởng**
- Thêm: "Ý tưởng: chỉ nhảy về T, nên cụm mất (2) 0,127 và (3) 0,079; chỉ còn cửa C → Y." Đặt số cạnh hai ô mẫu gạch ngang.

**10. lec04-s04-11: bài tập có hình**
- Thêm hình thu nhỏ đồ thị bốn trang, B viền đôi, $v_T=(0,1,0,0)$.
- Gợi ý kiểm: tổng bằng 1; so với $S=\{\mathrm B,\mathrm D\}$ ở lec04-s02-01.

---

## Ngân sách trang (NT-DSFA-16)

- Phần giảng đang đúng trần 72 trang. Mọi đề xuất trên đều **sửa trong trang**; mạch 4 giữ 12 trang, thay đổi ròng là 0.
- Các trang -05, -07, -08, -11 còn trống từ một phần ba đến hơn nửa trang, đủ chỗ cho phần thêm.
- Nếu muốn một trang riêng cho "chọn T và nút cụt", lấy chỗ bằng cách **gộp -09 và -10** thành một trang có lượt bấm:
  - lượt đầu: mệnh đề và câu hỏi;
  - lượt sau: lời giải và thứ tự rà soát, thay vào chỗ ô câu hỏi.
- Trục ngưỡng của -10 đã có ở lec04-s05-05, nên gộp như trên mất rất ít nội dung.

---

## Chấm điểm

So với vòng trước, có ba cải thiện: -01 đã đủ bước thế, -03 hết nhầm hai kịch bản, -09 có ký hiệu sạch và đọc được nghĩa của $x_\rho$. Vì vậy "Hiểu trực quan thuật toán" và "Cân bằng trực giác–chứng minh" tăng nửa điểm.

Ba tiêu chí có điều kiện vẫn dưới 9, vì mục Kể lại còn chỗ "không rút ra được từ trang chiếu":
- Ý đồ của mạch và Hiểu trực quan thuật toán: thiếu ở -03, -05, -07, -08, -10;
- Liên kết ví dụ–toán: ý 3 thiếu ở -02 và -09.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

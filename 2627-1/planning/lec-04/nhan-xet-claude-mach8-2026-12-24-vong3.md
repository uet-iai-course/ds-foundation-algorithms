# Nhận xét của Claude CLI (thay Codex): mạch 8 "Bài tập trên lớp", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 12 trang (lec04-s08-00, lec04-s08-01, lec04-s08-02, lec04-s08-03, lec04-s08-04, lec04-s08-05, lec04-s08-06, lec04-s08-07, lec04-s08-08, lec04-s08-09, lec04-s08-10, lec04-s08-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach8-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 8) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/8

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s08-00, lec04-s08-01, lec04-s08-02, lec04-s08-03, lec04-s08-04, lec04-s08-05, lec04-s08-06, lec04-s08-07, lec04-s08-08, lec04-s08-09, lec04-s08-10, lec04-s08-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s08-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 8 «Bài tập trên lớp» sau chỉnh sửa (lec04-s08-00 … lec04-s08-11)

**Tóm tắt.** Lần này đề xuất quan trọng nhất của lần trước đã được làm: đại lượng chung q, «phần của y quay về y», nay có tên ở lec04-s08-04. lec04-s08-08 có bảng q và 1/(1−q) cho cả bốn cụm. Hình nút cụt ở lec04-s08-07 đã vẽ lại khớp phương trình. Bảng chạy tay HITS ở lec04-s08-10 có thêm hàng h⁰ và hàng La¹ trước khi chia. Lec04-s07-02 nay ghi «(Bài tập 04.8)» bên cạnh kết quả «P cụt: ≈ 1».

Vẫn còn ba chỗ khiến sinh viên chưa tự kể lại được:
- Trang mở (lec04-s08-00) chưa nói vì sao phải xét các biến thể của cụm. Phần cụm thao túng cũng chưa có câu kết trả lời câu hỏi đó.
- Trang chỉ cho giá trị của q, không cho cách nghĩ ra q. Vì sao β²/(2−β) mà không phải β²/2? q = β²/(n−βm) từ đâu ra?
- Toàn mạch chỉ lec04-s08-10 có lượt bấm. β = 0,85 vẫn lệch với β = 4/5 của cả bài.

---

## Kể lại như sinh viên

*(Em đã học mạch 1–7 và chỉ đọc mặt trang.)*

### 1. Ý đồ của phần này

Mạch này gồm bốn bài tập.
- Ba bài đầu đổi cách trang hỗ trợ của cụm thao túng trỏ ra: chỉ trỏ về chính nó; trỏ về chính nó và về đích; không có liên kết ra. Mỗi bài tính hệ số của x và so với 3,60 của dạng đơn giản. Kết quả gom lại ở lec04-s08-08: hệ số luôn bằng 1/(1−q), q là phần điểm của y đi ra rồi quay về y. Trả về càng ít thì q càng nhỏ, hệ số càng gần 1.
- Bài cuối chạy HITS trên một chuỗi có khuyên. Bài này kiểm điều kiện «λ₁ đơn» của Định lý 04.28, và cho thấy các trang giữa có liên kết mà vẫn về 0.

Phần này đi từ cụm dạng đơn giản (mạch 4) sang HITS (mạch 6).

- **Vì sao** phải xét các biến thể của cụm, và kết quả có ích cho ai (người dựng cụm, hay TrustRank ở lec04-s04-09): **không rút ra được từ trang chiếu (lec04-s08-00, lec04-s08-08)**. Em chỉ đoán được rằng dạng đơn giản là mạnh nhất.
- Vì sao bài HITS nằm chung mạch với ba bài cụm: chỉ có từ khóa «điều kiện hội tụ của HITS» ở lec04-s08-00. Không có câu nối nào.

### 2. Từng phương pháp

Mạch không có thuật toán mới. Ba bài đầu cùng một cách làm: viết phương trình điểm cố định cho y và một trang p đại diện, rồi giải. Bài cuối chạy lại HITS của lec04-s06-04.

**Bài 04.6, chỉ khuyên (lec04-s08-01, -02)**
- *Ý tưởng:* trang hỗ trợ giữ điểm qua khuyên và không trả gì về đích.
- *Các bước:* y chỉ nhận x và b. Mỗi p nhận βy/m từ y, nhận lại βp qua khuyên, cộng b. Giải ra p.
- *Vì sao giải được:* không có đường về y nên q = 0 và hệ số bằng 1. Hình có mũi tên gạch chéo «không quay về».
- *Khác dạng đơn giản:* mất cạnh p → y.
- *Còn thiếu:*
  - Mẫu 1−β của p nghĩa là gì («khuyên giữ lại β mỗi vòng, cộng dồn») và p lớn đến đâu: **không rút ra được từ trang chiếu (lec04-s08-02)**.
  - «q = 0» xuất hiện ở đây, nhưng đến lec04-s08-04 q mới được định nghĩa. Lần đầu đọc, em không biết q là gì.

**Bài 04.7, khuyên và về đích (lec04-s08-03 … -05)**
- *Ý tưởng:* mỗi p trả một nửa về đích và giữ một nửa qua khuyên.
- *Các bước:* viết hai phương trình. Từ phương trình của p, rút phần «các p trả về y» theo y; hệ số của y trong phần này là q. Thế vào phương trình của y.
- *Vì sao giải được:* chỉ một phần quay về, nên q nhỏ hơn β² và hệ số là 2,69 < 3,60.
- *Còn thiếu:* vì sao q = β²/(2−β) chứ không phải β²/2. Câu «nhỏ hơn β² vì chỉ trả về nửa» làm em tưởng q = β²/2. Nửa ở lại qua khuyên sau đó lại trả về một nửa, cứ thế mãi; trang không nói điều này. **Không rút ra được từ trang chiếu (lec04-s08-04).**

**Bài 04.8, không liên kết ra (lec04-s08-06 … -08)**
- *Ý tưởng:* các p là nút cụt, điểm của chúng rải đều cho n trang. y chỉ lấy lại phần 1/n, các p lấy lại phần m/n.
- *Các bước:*
  1. Đặt tổng nút cụt δ = mp.
  2. Hình mới cho thấy y nhận 1/n, các p nhận m/n, n−m−1 trang khác nhận phần còn lại.
  3. Khử p, chứng minh mẫu số dương, chặn hệ số, cho n → ∞.
- *Vì sao giải được:* Web rất lớn nên q ≈ 0 và y ≈ x.
- *Còn thiếu:*
  - q = β²/(n−βm) chỉ có trong bảng ở lec04-s08-08. Không trang nào suy ra nó, cũng không giải thích vì sao nó là «phần quay về». **Không rút ra được từ trang chiếu (lec04-s08-07, -08).**
  - Bất đẳng thức m ≤ n−1 được dùng ở bước nào trong chuỗi chặn của lec04-s08-08: trang không chỉ ra.
  - Nhãn «βp/n mỗi trang» trên hình lệch với số hạng βmp/n trong phương trình. Em phải tự hiểu là «m trang p, mỗi trang gửi βp/n».

**Một ý chung cho cả ba cụm (lec04-s08-08)**
- Kể được: hệ số = 1/(1−q). Bảng xếp q giảm dần: 3,60 > 2,69 > ≈1 > 1.
- Không kể được: vì sao «quay về» cho hệ số 1/(1−q). Lec04-s04-02 có x + β²x + β⁴x + …, nhưng trang này không nhắc lại. Câu kết «vậy kẻ dựng cụm chọn dạng nào, TrustRank cần xét dạng nào» cũng không có.

**Bài 04.9, HITS trên chuỗi có khuyên (lec04-s08-09 … -11)**
- *Ý tưởng:* trang 1 có 2 đích, mỗi trang giữa có 1 đích, không hai trang nào chung đích. Vì vậy mỗi vòng, điểm trung tâm của trang 1 gấp đôi so với trang giữa.
- *Các bước (kể được từ bảng ở lec04-s08-10):*
  1. Lượt uy tín: trang j nhận h của trang j−1.
  2. Lượt trung tâm: trang 1 cộng a₁ + a₂ = 2; trang giữa lấy a của trang sau, bằng 1; trang n bằng 0. Hàng La¹ = 2, 1, 1, 0 cho thấy rõ.
  3. Chia cho 2: trang giữa còn 1/2, rồi 1/4, rồi 1/8.
  4. Công thức h^t = (1, 2^−t, …, 0) khái quát bảng.
- *Vì sao:* LLᵀ là ma trận chéo (2, 1, …, 1, 0), và nhãn «2 đích, 1 đích, 0 đích» ở lec04-s08-09 chính là đường chéo đó. Trị riêng lớn nhất là 2 và đơn, nên giới hạn là e₁.
- *Khác ví dụ năm trang ở lec04-s06-05:* có công thức đóng theo t, và tốc độ 2^−t đúng bằng (λ₂/λ₁)^t.
- *Còn thiếu:*
  - a₁ = 1 vì trang 1 nhận h₁ qua khuyên. Nhãn «trang j nhận h_(j−1)» không áp được cho j = 1.
  - Bảng có h³ mà không có a³.
  - Không có tên hàm con LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM, CHUẨN-HÓA-MAX.
  - «Trị riêng của ma trận chéo = phần tử chéo» chỉ ngầm hiểu (lec04-s08-11).
  - Quy luật dùng được cho đồ thị khác («không có dịch chuyển, nên trang không thuộc hướng λ₁ về 0»): **không rút ra được từ trang chiếu (lec04-s08-11)**.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại được | Chỗ thiếu |
|---|---|---|
| p = βy/m + βp + b; y = x + b (lec04-s08-02) | Có. Nhãn βy/m, βp, b trên hình khớp từng số hạng. | — |
| p = (β(x+b)/m + b)/(1−β) (lec04-s08-02) | Đọc được là bước giải. | Mẫu 1−β, «giữ β mỗi vòng, cộng dồn»: **không rút ra được (lec04-s08-02)**. |
| Dạng đơn giản (1)(2)(3) (lec04-s08-03) | Có chú thích «từ ngoài, vào hỗ trợ, vào đích». | — |
| p = βy/m + βp/2 + b; y = x + βmp/2 + b (lec04-s08-04) | Có. Nhãn βp/2 trên khuyên và trên cạnh về đích khớp. | — |
| βmp/2 = q·y + βmb/(2−β) (lec04-s08-04) | Có ngoặc «q: phần của y quay về y». | Vì sao mẫu là 2−β: **không rút ra được (lec04-s08-04)**. |
| y theo (1)(2)(3) (lec04-s08-04) | Có ngoặc số. | Không có chú thích chữ; phải lật về lec04-s08-03. |
| Bảng hệ số của x và m/n (lec04-s08-05) | Đọc được. | Không có cột q; trùng một phần với bảng ở lec04-s08-08. |
| p, y với βmp/n (lec04-s08-07) | Có. Hình mới: «y nhận 1/n», «các p: m/n». | Nhãn «βp/n mỗi trang» lệch với βmp/n. |
| y = (n−βm)/(n−βm−β²)·x + … (lec04-s08-07) | Đọc được là kết quả khử p. | «Khử p» gói trong một câu; không có bước trung gian dạng q·y như ở lec04-s08-04. |
| Mẫu số dương (lec04-s08-07) | Có; dùng m ≤ n−1. | — |
| Chuỗi chặn → 1 (lec04-s08-08) | «1 cộng một phần nhỏ, tiến về 1.» | Chỗ dùng m ≤ n−1 không được chỉ ra; cận khác cận ở lec04-s08-07. |
| Hệ số = 1/(1−q) và bảng q (lec04-s08-08) | Đọc được giá trị q của bốn cụm. | Vì sao «quay về q» cho 1/(1−q) không được nói; q = β²/(n−βm) **không rút ra được (lec04-s08-08)**. |
| LLᵀ = diag(2, 1, …, 1, 0) (lec04-s08-10) | Có: «(i, k) đếm đích chung», kết hợp với nhãn số đích ở lec04-s08-09. | — |
| a^t, h^t và bảng n = 4 (lec04-s08-10) | Có: h⁰, a¹, La¹, h¹, … | Thiếu nhãn khuyên cho trang 1 và hàng a³. |
| h^t = (1, 2^−t, …, 0) (lec04-s08-10) | Có, khái quát từ bảng. | — |
| Bảng λ₁, λ₂, h*, a* (lec04-s08-11) | Đọc được; «Kết luận» nối 2^−t với trang giữa. | Trị riêng lấy từ đường chéo chỉ ngầm hiểu. |

**Kết luận phần kể lại:** phần HITS kể lại gần đủ. Phần cụm thao túng nay có một khung chung (1/(1−q)), nhưng còn bốn chỗ không rút ra được: lec04-s08-00 (vì sao), lec04-s08-02 (mẫu 1−β), lec04-s08-04 (mẫu 2−β), lec04-s08-08 (q của nút cụt). Ba chỗ sau cùng một gốc: trang chưa cho cách *tính* q bằng trực giác.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Gọi tên q, phần quay về | lec04-s08-04, -08 | **Đã làm, khá tốt** | Có ngoặc q và câu «Trực quan» ở lec04-s08-04; có bảng q ở lec04-s08-08. Nhưng câu «nhỏ hơn β² vì chỉ trả về nửa» dễ dẫn tới q = β²/2. Thiếu dòng lời β·(β/2)/(1−β/2). |
| Bước trung gian q cho nút cụt | lec04-s08-07 | **Chưa làm** | q = β²/(n−βm) chỉ có trong bảng. |
| Dòng kết trả lời lec04-s08-00 | lec04-s08-08 | **Làm một phần** | Đã có «Hệ số của x là 1/(1−q)». Chưa có hệ quả: dạng đơn giản mạnh nhất, nên TrustRank (lec04-s04-09) chỉ cần xét nó. |
| Vẽ lại hình nút cụt | lec04-s08-07 | **Đã làm, tốt** | Có ô «rải cho n trang» và ba nhánh «y nhận 1/n», «các p: m/n», «n−m−1 trang, còn lại»; đường nét đứt từ cả ba p. Còn hai chỗ: mũi tên «các p» chỉ vào một p; nhãn βp/n lệch βmp/n. |
| Hàng h⁰ và hàng trước khi chia | lec04-s08-10 | **Đã làm** | Có h⁰ và La¹, nhưng chỉ ở vòng 1. |
| Tên hàm con, nhãn khuyên, cột h₁ : h₂ | lec04-s08-10 | **Chưa làm** | |
| Ghi «(Bài tập 04.8)» cạnh «P cụt ≈ 1» ở mạch 7 | lec04-s07-02 | **Đã làm** | Hết lỗi dùng kết quả trước khi suy ra. |
| Bốn sơ đồ nhỏ và dòng «vì sao» ở trang mở | lec04-s08-00 | **Chưa làm** | |
| Khung «Nhắc lại» ở bài đầu | lec04-s08-01 | **Chưa làm** | |
| Tô mẫu 1−β, số trên đồ thị bảy trang, q = 0 | lec04-s08-02 | **Làm một phần** | Chỉ thêm «q = 0», và nay thành viện dẫn tới trước. |
| Tách cung y → p và p → y | lec04-s08-03, -04 | **Chưa làm** | Hai họ cung vẫn chụm ở y. |
| Chú thích chữ cho (1)(2)(3) | lec04-s08-04 | **Chưa làm** | |
| Bỏ lec04-s08-05, gộp bảng | lec04-s08-05 | **Chưa làm** | Nay có hai bảng so sánh cụm, khác cột nhau. |
| Chỉ chỗ dùng m ≤ n−1 | lec04-s08-08 | **Chưa làm** | |
| Lượt bấm cho các trang lời giải | toàn mạch | **Chưa làm** | Vẫn chỉ lec04-s08-10. |
| Trị riêng = phần tử chéo; quy luật cho HITS | lec04-s08-11 | **Làm một phần** | «Kết luận» nối được 2^−t với trang giữa; chưa có quy luật chung. |
| Thống nhất β = 4/5, hoặc giải thích | lec04-s08-01, -05, -08 | **Chưa làm** | |

---

## Vấn đề mới phát sinh

1. **lec04-s08-02: «q = 0» đứng trước định nghĩa q** (định nghĩa ở lec04-s08-04). Có hai cách sửa: ghi «(không phần nào quay về y)», hoặc đưa định nghĩa q lên khung nhắc lại ở lec04-s08-01.
2. **lec04-s08-04: «chỉ trả về nửa» gợi sai q = β²/2.** Cần nói phần ở lại cũng trả về dần (xem mục tiếp theo).
3. **Hai bảng so sánh cụm:** lec04-s08-05 có cột m/n nhưng không có q; lec04-s08-08 có q nhưng không có m/n. Sinh viên không biết bảng nào là bảng chính.
4. **Hai cận khác nhau cho cùng một mẫu số** n − βm − β²: m(1−β) + (1−β²) ở lec04-s08-07 và (1−β)(n+β) ở lec04-s08-08. Cả hai đúng, nhưng chỉ cần một.
5. **lec04-s08-08: câu «n lớn thì q → 0»** đứng ngay sau câu chung về q, nên đọc như áp cho mọi cụm. Nên ghi «(cụm không liên kết ra)».

---

## Những chỗ cần sửa trước hết

1. **Cho một quy tắc tính q chung cho cả bốn cụm** (lec04-s08-02, -04, -07, -08). Mỗi cụm có hai con số: phần p trả **về** y mỗi bước, và phần p **ở lại** chính nó mỗi bước. Phần ở lại quay vòng rồi lại trả về, nên:

   > q = β · về / (1 − ở lại)

   | Cụm | về | ở lại | q | 1/(1−q), β = 0,85 | β = 4/5 |
   |---|---|---|---|---|---|
   | dạng đơn giản | β | 0 | β² | 3,60 | 25/9 ≈ 2,78 |
   | khuyên và về đích | β/2 | β/2 | β²/(2−β) | 2,69 | 15/7 ≈ 2,14 |
   | không liên kết ra | β/n | βm/n | β²/(n−βm) | ≈ 1 | ≈ 1 |
   | chỉ khuyên | 0 | β | 0 | 1 | 1 |

   Tôi đã kiểm cả bốn hàng; chúng khớp với công thức trên trang. Quy tắc này giải luôn ba chỗ «không rút ra được»:
   - Mẫu 2−β ở lec04-s08-04: 1 − β/2 = (2−β)/2.
   - q của nút cụt ở lec04-s08-08.
   - Mẫu 1−β của p ở lec04-s08-02: «ở lại» = β nên p nhân 1/(1−β).
2. **Thêm dòng «vì sao» ở lec04-s08-00 và dòng kết ở lec04-s08-08**, ví dụ:
   > Hệ số = 1/(1−q). Giữ lại qua khuyên hay rải ra cả Web đều làm q nhỏ đi; dạng đơn giản, trả hết về đích, cho q lớn nhất. Vì vậy TrustRank (lec04-s04-09) chỉ cần chặn dạng đơn giản.
3. **Gộp hai bảng, bỏ lec04-s08-05.** Bảng ở lec04-s08-08 có các cột «về · ở lại · q · 1/(1−q)»; các hàng hiện dần theo q giảm.
4. **Thống nhất β**, ít nhất bằng một cột β = 4/5 nối với 25/9 ở lec04-s04-02. Hoặc ghi nửa dòng «β = 0,85 như MMDS» ở lec04-s08-01.
5. **Thêm lượt bấm cho các trang lời giải** lec04-s08-02, -04, -07, -08, -11 theo thứ tự (a) → (b) → (c) → trực quan.

---

## Đối chiếu trình tự NT-DSFA-14

| Chỗ lệch | Trang | Ghi chú |
|---|---|---|
| Bài tập tách khỏi mạch nội dung, đặt sau Tổng kết | toàn mạch | Bài 04.6–04.8 thuộc mạch 4, bài 04.9 thuộc mạch 6. Lỗi dùng kết quả trước khi chứng minh đã được giảm, vì lec04-s07-02 ghi «(Bài tập 04.8)». Chấp nhận được nếu coi mạch 8 là phần luyện tập. |
| Mạch thiếu bước mở «vì sao» | lec04-s08-00 | Mạch bài tập vẫn cần nêu bài toán trước. Hiện chỉ có dòng từ khóa. |
| Số liệu không hiện dần theo lượt bấm | lec04-s08-02, -04, -05, -07, -08, -11 | Trong mỗi trang lời giải, (a)(b)(c), bảng và câu trực quan hiện cùng lúc. |
| Phần cụm thiếu bước kết | lec04-s08-08 | Có công thức chung, chưa có hệ quả. Phần HITS thì có «Kết luận» (lec04-s08-11). |
| Ví dụ chạy tay gắn với mã giả | lec04-s08-10 | Đã chạy tay bằng số rồi mới khái quát, đúng trình tự. Chưa gọi tên hàm con của lec04-s06-04, nên chưa nối được với mã giả. |
| Bảng lặp | lec04-s08-05, -08 | Xem «Vấn đề mới», ý 3. |
| Ứng dụng | — | Đúng quy tắc: không nêu lại (đã nêu ở lec04-s01-12). |
| Cài đặt không có mã | — | Đúng quy tắc. |
| Thuật toán chính, phụ | — | Không áp dụng: mạch không có thuật toán mới. |

---

## Góp ý theo trang

**lec04-s08-00**
- Thay dòng từ khóa bằng bốn sơ đồ nhỏ cùng cỡ. Mỗi sơ đồ gồm y, một p, cạnh y → p, và cách p trỏ ra; nhãn: «trả hết», «trả nửa», «rải đều», «giữ lại».
- Thêm dòng: *«Kẻ dựng cụm chọn cách nối nào để thổi điểm mạnh nhất? Từ đó TrustRank cần chặn cách nào? Cuối mạch: kiểm điều kiện hội tụ của HITS trên một chuỗi.»*

**lec04-s08-01**
- Thêm khung nhắc lại nhỏ: hình thu nhỏ của lec04-s04-01 với nhãn «vòng y → p → y giữ β²», dòng y = x/(1−β²) + …, và định nghĩa «q = phần của y quay về y; dạng đơn giản q = β²».
- Thêm nửa dòng về β: «β = 0,85 như MMDS; với β = 4/5 của bài: 25/9 ≈ 2,78».

**lec04-s08-02**
- Đặt ngoặc dưới mẫu 1−β, ghi «ở lại = β mỗi vòng, cộng dồn: 1 + β + β² + …».
- Thêm một dòng số trên đồ thị bảy trang (β = 4/5, m = 2): **Y = 0,066, mỗi P = 0,275**, so với A = 0,103. Điểm dồn vào P, nhưng Y, trang kẻ dựng cụm muốn đẩy lên, mất hết.
- Đổi «(q = 0)» thành «(không phần nào quay về y)» nếu chưa định nghĩa q ở lec04-s08-01.

**lec04-s08-03**
- Cho cung y → p đi thẳng, cung p → y cong vòng phía dưới, để hai họ cung không chụm ở y.

**lec04-s08-04**
- Thay câu «Trực quan» bằng:
  > q: phần của y quay về y. Từ y, β sang các p. Mỗi vòng, p trả β/2 về y và giữ β/2. Phần giữ lại lại trả tiếp, nên q = β·(β/2)/(1 − β/2) = β²/(2−β), lớn hơn β²/2.
- Thêm chú thích chữ cho (1)(2)(3) như ở lec04-s08-03.
- Thêm ba lượt bấm: (a) → bước q → y.

**lec04-s08-05 — bỏ.** Bảng chuyển sang lec04-s08-08 (xem mục ngân sách).

**lec04-s08-07**
- Sửa nhãn trên chùm nét đứt thành «tổng βmp, mỗi trang nhận βmp/n».
- Cho mũi tên «các p: m/n» tách thành ba mũi tên ngắn, mỗi mũi tên vào một p.
- Thay câu «Khử p; vế phải có …» bằng bước trung gian giống lec04-s08-04: βmp/n = β²/(n−βm)·y + βmb/(n−βm), với ngoặc **q** và dòng lời «về = β/n, ở lại = βm/n».
- Chọn một cận cho mẫu số và dùng nó cho cả lec04-s08-08.

**lec04-s08-08**
- Ở chuỗi chặn, gắn ngoặc «m ≤ n−1 ⇒ n − βm − β² ≥ (1−β)(n+β)».
- Thêm một dòng «y = x + q·y + c ⇒ y = (x + c)/(1−q)», nhắc lec04-s04-02.
- Mở rộng bảng: thêm cột «về», «ở lại», thêm cột β = 4/5 (hoặc ghi chú); các hàng hiện dần.
- Thêm dòng kết như ở «Những chỗ cần sửa trước hết», ý 2.
- Đổi «n lớn thì q → 0» thành «không liên kết ra: n lớn thì q → 0».

**lec04-s08-09**
- Thêm chú thích nhỏ dưới các nhãn «2 đích, 1 đích, 0 đích»: «= đường chéo của LLᵀ».

**lec04-s08-10**
- Sửa nhãn trên thành «trang 1 nhận h₁ qua khuyên; trang j nhận h_(j−1)».
- Thêm hàng a³ = 1, 1, 1/4, 1/4 (và La² = 2, 1/2, 1/2, 0 nếu đủ chỗ), để có thể kiểm h³.
- Ghi tên hàm con ở lề trái: LƯỢT-UY-TÍN + CHUẨN-HÓA-MAX (hàng a), LƯỢT-TRUNG-TÂM (hàng La), CHUẨN-HÓA-MAX (hàng h).

**lec04-s08-11**
- Trước bảng, ghi «ma trận chéo: trị riêng = phần tử chéo; λ₁ = 2 (trang 1), λ₂ = 1 (trang giữa)».
- Thêm câu quy luật sau «Kết luận»:
  > HITS không có dịch chuyển: trang không nằm trên hướng của λ₁ về 0 dù có liên kết, như h_C = 1/6, 1/29, 1/139 ở lec04-s06-06. PageRank có sàn (1−β)/n.
- Thêm lượt bấm cho từng hàng n = 1, 2, ≥ 3.

---

## Hình đề xuất

**H1, «Về và ở lại»**: đặt ở lec04-s08-08, thay bảng hiện có.
- Một hàng bốn ô nhỏ, mỗi ô là một cụm thu gọn gồm y và một p.
  - Cạnh y → p màu xanh đậm, nhãn β.
  - Từ p, cạnh về y màu xanh lục, nhãn **về**.
  - Khuyên ở p, nhãn **ở lại**. Ở cụm nút cụt, khuyên thay bằng mũi tên nét đứt vào ô «n trang».
- Số liệu dưới từng ô:
  - Dạng đơn giản: về β, ở lại 0, q = 0,72, hệ số 3,60 (β = 4/5: 2,78).
  - Khuyên và về đích: về β/2, ở lại β/2, q = 0,63, hệ số 2,69 (2,14).
  - Không liên kết ra: về β/n, ở lại βm/n, q ≈ 7·10⁻¹⁰, hệ số ≈ 1.
  - Chỉ khuyên: về 0, ở lại β, q = 0, hệ số 1.
- Trên đầu hàng ô, một khung công thức: **q = β · về / (1 − ở lại)**, **hệ số = 1/(1−q)**.
- Bốn ô hiện dần theo lượt bấm, theo thứ tự q giảm. Lượt cuối hiện dòng kết: «Dạng đơn giản cho q lớn nhất, nên TrustRank chỉ cần chặn dạng này.»
- Phần chặn (c) của bài 04.8 giữ ở nửa trên trang.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang**, đúng bằng trần. Mạch 8 không được lấy thêm chỗ.

| Thao tác | Thay đổi |
|---|---|
| Bỏ lec04-s08-05; bảng vào H1 ở lec04-s08-08 | −1 |
| Các sửa ở lec04-s08-00, -01, -02, -04, -07, -10, -11 (trên trang có sẵn, dùng lượt bấm) | 0 |
| **Tổng** | **−1 (còn 11 trang)** |

Nếu H1 và phần chặn không vừa một trang, dùng trang vừa bớt cho H1 riêng. Khi đó tổng là 0.

---

## Kiểm tra số liệu

Tôi đã tính lại; **mọi số trên trang đều đúng**:
- 400/111, 460/171, 17/37, 17/57; 2 − β − β² = (1−β)(2+β); q = β²/(2−β) ≈ 0,628.
- Bài 04.8: b(n−βm) + βmb = 1−β; hai cận mẫu số; 1 + 7,2·10⁻¹⁰ với n = 10⁹, m = 10⁶; (n−βm)/(n−βm−β²) = 1/(1 − β²/(n−βm)).
- Bảng n = 4: h⁰, a¹, La¹ = (2, 1, 1, 0), h¹ = (1, ½, ½, 0), a² = (1, 1, ½, ½), h² = (1, ¼, ¼, 0), h³ = (1, ⅛, ⅛, 0). Công thức h^t, a^t đúng với mọi t ≥ 1.
- Bảng n = 1, 2, ≥ 3 ở lec04-s08-11.
- Quy tắc q = β·về/(1−ở lại) cho đúng cả bốn giá trị q trong bảng ở lec04-s08-08. Nó cũng cho đúng mẫu 1−β của p ở bài 04.6 và mẫu 1−β/2 ở bài 04.7.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

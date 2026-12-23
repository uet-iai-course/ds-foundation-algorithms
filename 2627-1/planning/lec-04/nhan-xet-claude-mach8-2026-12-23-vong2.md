# Nhận xét của Claude CLI (thay Codex): mạch 8 "Bài tập trên lớp", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 12 trang (lec04-s08-00, lec04-s08-01, lec04-s08-02, lec04-s08-03, lec04-s08-04, lec04-s08-05, lec04-s08-06, lec04-s08-07, lec04-s08-08, lec04-s08-09, lec04-s08-10, lec04-s08-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach8-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Tóm tắt.** Lần sửa này làm tốt phần HITS: lec04-s08-10 nay có bảng chạy tay hiện dần theo lượt bấm, và viện dẫn đã khớp với mạch 6. lec04-s08-02 thêm được một câu trực quan. Ba vấn đề lớn của phần cụm thao túng vẫn còn nguyên:
- chưa có một trực giác chung cho cả bốn cụm;
- chưa có câu kết trả lời câu hỏi đầu mạch;
- hình nút cụt ở lec04-s08-07 vẫn không khớp phương trình.

Vì vậy điểm chỉ tăng ở các tiêu chí gắn với HITS.

---

## Kể lại như sinh viên

*(Tôi đã học mạch 1–7 và chỉ đọc mặt trang.)*

### 1. Ý đồ của phần này

Phần này có bốn bài tập. Ba bài đầu đổi cách trang hỗ trợ của cụm thao túng trỏ ra: chỉ trỏ về chính nó, trỏ về chính nó và về trang đích, hoặc không có liên kết ra. Với mỗi cách, em tính hệ số của x (điểm từ ngoài vào) và so với 1/(1−β²) của dạng đơn giản ở mạch 4. Bài cuối chạy HITS trên một chuỗi có khuyên ở trang 1 để thấy HITS dồn điểm về trang 1. Phần này đi từ mạch 4 (cụm thao túng) sang mạch 6 (HITS), kết thúc bằng bảng ở lec04-s08-08 và bảng ở lec04-s08-11.

- **Vì sao** phải xét các biến thể của cụm, và ai cần biết điều đó (người dựng cụm hay người chống rác): **không rút ra được từ trang chiếu (lec04-s08-00)**.
- **Câu trả lời chung** cho câu dẫn «cách trang hỗ trợ trỏ ra quyết định hệ số khuếch đại» là *quyết định thế nào*. **Không rút ra được từ trang chiếu (lec04-s08-08)**. Em chỉ tự sắp được 3,60 > 2,69 > ≈1 ≥ 1 từ bảng, không có câu nào nói ra quy luật.

### 2. Từng phương pháp

Phần này không có thuật toán mới. Ba bài đầu cùng một cách làm: viết phương trình điểm cố định cho trang đích y và một trang hỗ trợ đại diện p, rồi giải hệ hai ẩn. Bài cuối chạy lại HITS của mạch 6.

**Bài 04.6, chỉ khuyên (lec04-s08-01, -02)**
- *Ý tưởng:* trang hỗ trợ giữ lại điểm của mình qua khuyên, không trả gì về đích.
- *Các bước:* trang đích chỉ nhận x và b. Trang hỗ trợ nhận một phần m của điểm đích, nhận lại phần của chính nó qua khuyên, cộng b. Vì thế y = x + b.
- *Vì sao giải được:* không có đường quay về y nên không có vòng khuếch đại, hệ số bằng 1.
- *Khác dạng đơn giản:* mất cạnh p → y (hình có mũi tên gạch chéo, nhãn «không quay về»).
- *Mới so với lần trước:* dòng «Trực quan. Không trả về đích: điểm dồn ở trang hỗ trợ» trả lời được câu «điểm đi đâu».
- *Vẫn thiếu:* dồn nhiều đến mức nào. Mẫu 1−β trong nghiệm của p có nghĩa là «khuyên cộng dồn mãi», và p có thể vượt cả Y của dạng đơn giản. **Không rút ra được từ trang chiếu (lec04-s08-02)**.

**Bài 04.7, khuyên và về đích (lec04-s08-03 … -05)**
- *Ý tưởng:* mỗi trang hỗ trợ trả một nửa về đích, giữ một nửa qua khuyên.
- *Các bước:* viết hai phương trình. Từ phương trình của p, rút phần «các p trả về y» theo y. Thế vào phương trình của y, rồi đưa về ba số hạng như dạng đơn giản.
- *Kết quả:* hệ số 2,69, nằm giữa 1 và 3,60.
- **Không rút ra được từ trang chiếu (lec04-s08-04):** vì sao trả về một nửa lại cho đúng 2,69. Hệ số β²/(2−β) ở bước trung gian là «phần điểm y gửi đi rồi quay lại y», nhưng trang không gọi tên nó. Câu «Trực quan» chỉ tả cách nối, không tả vòng quay về.

**Bài 04.8, không liên kết ra (lec04-s08-06 … -08)**
- *Ý tưởng:* trang hỗ trợ là nút cụt, điểm của chúng bị chia đều cho n trang, nên y chỉ lấy lại 1/n.
- *Các bước:* tổng nút cụt là δ = mp. Khử p, chứng minh mẫu số dương, chặn hệ số rồi cho n → ∞.
- *Vì sao giải được:* Web lớn thì phần quay về gần 0, nên y ≈ x.
- **Không rút ra được từ trang chiếu (lec04-s08-07):** số hạng βmp/n trong phương trình *của p*. Hình chỉ có mũi tên từ ô «n trang» về y, không có mũi tên về các p. Ô «n trang» lại đứng tách khỏi cụm, như thể y và các p không thuộc n trang. Nhãn «βmp/n mỗi trang» đặt trên mũi tên đi ra từ *một* p, nên dễ đọc thành «một p gửi βmp/n».
- **Chỉ rút ra được một phần (lec04-s08-08):** bước nào dùng m ≤ n−1 để có cận 1 + β²/((1−β)(n+β)). Trang ghi điều kiện ở đầu dòng nhưng không chỉ chỗ dùng.

**Bài 04.9, HITS trên chuỗi có khuyên (lec04-s08-09 … -11)**
- *Ý tưởng:* trang 1 có 2 đích, mỗi trang giữa có 1 đích, không hai trang nào chung đích. Vì vậy mỗi vòng điểm trung tâm của trang 1 gấp đôi so với các trang giữa.
- *Các bước (kể được nhờ bảng mới ở lec04-s08-10):*
  1. Lượt uy tín: trang j nhận h của trang j−1; trang 1 nhận h₁ qua khuyên (đọc từ hình).
  2. Lượt trung tâm: trang 1 cộng a₁ + a₂ = 2; trang giữa lấy a của trang sau, bằng 1; trang n bằng 0.
  3. Chia cho 2, nên trang giữa còn 1/2, rồi 1/4, rồi 1/8.
  4. Công thức tổng quát h^t = (1, 2^−t, …, 2^−t, 0) chỉ là khái quát của bảng này.
- *Vì sao:* ma trận LL^T là ma trận chéo (2, 1, …, 1, 0). Lặp lũy thừa giữ lại hướng của trị riêng 2 là e₁, nên giới hạn dồn hết về trang 1 với vai trung tâm và về hai đích của nó với vai uy tín.
- *Khác ví dụ năm trang ở mạch 6:* có công thức đóng theo t, và tốc độ 2^−t đúng bằng (λ₂/λ₁)^t.
- *Vẫn thiếu:*
  - Bảng không có hàng h⁰ và không có hàng «trước khi chia», nên «÷2» phải tự đoán ra.
  - «Trị riêng của ma trận chéo là phần tử chéo» chỉ được ngầm hiểu (lec04-s08-11).
  - Một quy luật dùng được cho đồ thị khác. Ví dụ: «HITS không có dịch chuyển, nên trang thua λ₁ sẽ bị xóa về 0 ở giới hạn». **Không rút ra được từ trang chiếu (lec04-s08-11)**.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại được từ mặt trang | Chỗ thiếu |
|---|---|---|
| p = βy/m + βp + b; y = x + b (lec04-s08-02) | Nhãn βy/m, βp, b trên hình khớp từng số hạng; y chỉ có x và b. | Mẫu 1−β («khuyên cộng dồn») không được gọi tên. |
| Dạng đơn giản (1)(2)(3) (lec04-s08-03) | Có chú thích: từ ngoài, vào hỗ trợ, vào đích. | — |
| p = βy/m + βp/2 + b; y = x + βmp/2 + b (lec04-s08-04) | Nhãn βp/2 trên khuyên và trên cạnh về đích khớp phương trình. | — |
| βmp/2 = β²/(2−β)·y + … (lec04-s08-04) | Đọc được là bước thế. | Nghĩa «phần điểm của y quay về y» **không rút ra được (lec04-s08-04)**. |
| y theo (1)(2)(3) (lec04-s08-04) | Có ngoặc (1)(2)(3). | Chú thích chữ của ngoặc chỉ có ở trang trước. |
| Bảng hệ số của x và của m/n (lec04-s08-05) | Đọc được: về đích càng ít thì cả hai hệ số càng nhỏ. | Không có câu rút ra quy luật. |
| p, y với βmp/n (lec04-s08-07) | Phần y nhận («chỉ phần 1/n») khớp hình. | Phần các p nhận lại **không có trên hình (lec04-s08-07)**. |
| (n−βm)/(n−βm−β²) và cận (lec04-s08-08) | «1 cộng một phần nhỏ, tiến về 1». | Chỗ dùng m ≤ n−1 không được chỉ ra. |
| LL^T = diag(2, 1, …, 1, 0) (lec04-s08-10) | Phần tử (i,k) đếm đích chung; nhãn «2 đích, 1 đích, 0 đích» ở lec04-s08-09 chính là đường chéo. | Hai trang không nói ra mối nối này. |
| a^t = N(Lᵀh^(t−1)), h^t = N(La^t) và bảng n = 4 (lec04-s08-10) | **Kể được**: nhãn «trang j nhận h_(j−1)», ô «h₁ = a₁ + a₂, rồi ÷2», các hàng a¹ … h³. | Trang 1 nhận qua khuyên chưa được ghi; thiếu h⁰ và hàng trước khi chia. |
| λ₁, λ₂, (λ₂/λ₁)^t (lec04-s08-11) | Đọc được tốc độ 2^−t. | Chưa nối «2^−t chính là phần tử giữa của h^t ở (b)». |

**Kết luận phần kể lại:** phần HITS (bài 04.9) nay kể lại được gần đủ. Phần cụm thao túng (bài 04.6–04.8) vẫn còn ba chỗ «không rút ra được» quan trọng: lec04-s08-00, lec04-s08-04 và lec04-s08-07.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Chạy tay HITS n = 4, có lượt bấm, có cách tính a^t | lec04-s08-10 | **Đã làm, tốt** | Bảng a¹, h¹, a², h², h³ hiện dần; a màu cam, h màu xanh, khớp màu với nhãn «trang j nhận h_(j−1)». Đặt ngay trên trang lời giải nên không tốn trang. Còn thiếu: hàng h⁰, hàng trước khi chia, chưa ghi «trang 1 nhận h₁ qua khuyên», chưa ghi tên hàm con của mạch 6. |
| Sửa viện dẫn «Bổ đề 04.27», «Định lý 04.28» | lec04-s08-10, -11 | **Đã làm** | lec04-s08-10 ghi «bất biến của HITS», khớp chữ «Bất biến» ở lec04-s06-08. «Định lý 04.28» nay có trên lec04-s06-09. |
| Nói ra rằng điểm dồn sang trang hỗ trợ | lec04-s08-02 | **Làm một phần** | Đã có câu «Trực quan». Chưa có số (Y = 0,066, mỗi P = 0,275 trên đồ thị bảy trang), chưa tô mẫu 1−β. |
| Tách cung y→p và p→y | lec04-s08-03, -04 | **Làm một phần** | Đã tách màu (xanh đậm và xanh lục), chỉ ghi nhãn một cặp. Hai họ cung vẫn cong và chụm sát y nên khó thấy chiều. |
| Một trực giác chung: hệ số = 1/(1−q), q là phần quay về | lec04-s08-04, -07, -08 | **Chưa làm** | Đây là chỗ thiếu lớn nhất của mạch. |
| Trả lời câu hỏi của lec04-s08-00 bằng một dòng kết | lec04-s08-08 | **Chưa làm** | Mới có «Với n lớn, y ≈ x», chỉ là kết của riêng bài 04.8. |
| Bốn hình nhỏ và dòng «vì sao» ở trang mở | lec04-s08-00 | **Chưa làm** | Vẫn chỉ có dòng từ khóa. |
| Khung «Nhắc lại» dạng đơn giản ở bài đầu | lec04-s08-01 | **Chưa làm** | Chỉ có 1/(1−β²) trong câu (c); khung nhắc lại vẫn nằm ở lec04-s08-03. |
| Chú thích chữ cho ngoặc (1)(2)(3) | lec04-s08-04 | **Chưa làm** | |
| Vẽ lại hình nút cụt | lec04-s08-07 | **Chưa làm** | Vẫn thiếu mũi tên về các p; ô «n trang» vẫn tách khỏi cụm. |
| Bỏ lec04-s08-05, gộp bảng vào lec04-s08-08 | lec04-s08-05 | **Chưa làm** | Bảng vẫn để trống hai phần ba trang và lặp lại ở lec04-s08-08. |
| Lượt bấm cho các trang lời giải | toàn mạch | **Làm một phần** | Chỉ lec04-s08-10 có lượt bấm. |
| Câu kết có quy luật cho HITS | lec04-s08-11 | **Chưa làm** | |
| Thống nhất β (cả bài dùng 4/5, mạch này dùng 0,85) | lec04-s08-01, -03, -05, -08 | **Chưa làm** | Sinh viên vẫn không đặt được 3,60 cạnh 25/9 ≈ 2,78 đã học ở lec04-s04-02. |

---

## Những chỗ cần sửa trước hết

1. **Gọi tên q, «phần điểm y gửi đi rồi quay lại y»** (lec04-s08-04, -07, -08). Sinh viên đã thấy q = β² ở lec04-s04-01 (nhãn «giữ β² = 0,64») và ở lec04-s04-02 (x + β²x + β⁴x + …). Cả bốn cụm nói được bằng cùng một đại lượng:

   | Cụm | q | Hệ số của x = 1/(1−q) | β = 4/5 | β = 0,85 |
   |---|---|---|---|---|
   | dạng đơn giản | β² | 1/(1−β²) | 25/9 ≈ 2,78 | 400/111 ≈ 3,60 |
   | khuyên và về đích | β·β/(2−β) | (2−β)/((1−β)(2+β)) | 15/7 ≈ 2,14 | 460/171 ≈ 2,69 |
   | không liên kết ra | β²/(n−βm) | (n−βm)/(n−βm−β²) | ≈ 1 + 6,4·10⁻¹⁰ | ≈ 1 + 7,2·10⁻¹⁰ |
   | chỉ khuyên | 0 | 1 | 1 | 1 |

   Các hệ số trên trùng đúng với công thức trên trang (tôi đã kiểm lại). Hệ số β²/(2−β) ở lec04-s08-04 *chính là q*; chỉ cần đặt nhãn cho nó.
2. **Dòng kết trả lời lec04-s08-00** (đặt ở lec04-s08-08):
   > Hệ số = 1/(1−q). Giữ lại qua khuyên hay rải ra cả Web đều làm q nhỏ đi. Kẻ dựng cụm thổi điểm mạnh nhất khi trang hỗ trợ chỉ trỏ về đích, tức dạng đơn giản. Vì vậy TrustRank (lec04-s04-09) chỉ cần xét dạng đơn giản.
3. **Vẽ lại hình nút cụt cho khớp phương trình của p** (lec04-s08-07).
4. **Thống nhất β = 4/5**, hoặc thêm nửa dòng giải thích vì sao đổi (lec04-s08-01).
5. **Hoàn chỉnh bảng chạy tay HITS** (lec04-s08-10): thêm h⁰, hàng trước khi chia, và tên hàm con.

---

## Đối chiếu trình tự NT-DSFA-14

| Chỗ lệch | Trang | Ghi chú |
|---|---|---|
| Bài tập tách khỏi mạch nội dung, đặt sau Tổng kết | toàn mạch | Bài 04.6–04.8 thuộc mạch 4, bài 04.9 thuộc mạch 6, nhưng cả bốn đặt sau mạch 7. Hệ quả cụ thể: lec04-s07-02 đã dùng kết quả «P cụt: hệ số ≈ 1» trước khi bài 04.8 suy ra nó, tức kết quả được dùng trước khi chứng minh. Nếu giữ mạch riêng thì nên ghi «(Bài tập 04.8)» bên cạnh kết quả đó ở mạch 7. |
| Số liệu và hình không hiện dần theo lượt bấm | lec04-s08-02, -04, -05, -07, -08, -11 | Chỉ lec04-s08-10 có lượt bấm. Tách trang câu hỏi và trang lời giải đã tránh lộ đáp án. Nhưng bên trong mỗi trang lời giải, (a)(b)(c) và bảng hiện cùng một lúc. |
| Thiếu bước kết của phần cụm thao túng | lec04-s08-08 | Phần HITS có «Kết luận» (lec04-s08-11), phần cụm thì không. |
| Ví dụ chạy tay | lec04-s08-10 | **Nay đã đúng trình tự**: chạy tay bằng số, rồi mới khái quát ra công thức đóng. |
| Bảng lặp lại | lec04-s08-05, -08 | Bảng ở lec04-s08-05 là tập con của bảng ở lec04-s08-08. |
| Ứng dụng | — | Đúng quy tắc: không nêu lại (đã nêu ở lec04-s01-12). |
| Cài đặt không có mã | — | Đúng quy tắc. |
| Thuật toán chính và phụ | — | Không áp dụng: mạch bài tập, không có thuật toán mới. |

---

## Góp ý theo trang

**lec04-s08-00**
- Thay dòng từ khóa bằng bốn sơ đồ nhỏ cùng cỡ, mỗi sơ đồ gồm y và 2 trang p, ghi chú một chữ: «trả hết» (dạng đơn giản), «trả nửa», «rải đều», «giữ lại».
- Thêm dòng «vì sao»: *Kẻ dựng cụm chọn cách nối; cách nào thổi điểm mạnh nhất quyết định TrustRank phải chặn trường hợp nào.*

**lec04-s08-01**
- Thêm khung nhắc lại nhỏ gồm hình thu nhỏ cụm của lec04-s04-01 với nhãn «vòng y → p → y giữ β²» và dòng y = x/(1−β²) + …. Nếu đổi sang β = 4/5 thì ghi «25/9 ≈ 2,78 (mạch 4)».

**lec04-s08-02**
- Tô màu mẫu 1−β, chú thích «khuyên giữ lại β mỗi vòng, cộng dồn: trang hỗ trợ thành bẫy».
- Thêm một dòng số trên đồ thị bảy trang (β = 4/5, m = 2): **Y = 0,066, mỗi P = 0,275**, cao hơn A = 0,103.
- Ghi «q = 0» ngay ở câu (c).

**lec04-s08-03**
- Cho cung y → p đi thẳng, cung p → y cong ra phía dưới, để hai họ cung không chụm ở y.

**lec04-s08-04**
- Thêm chú thích chữ cho (1)(2)(3), như ở lec04-s08-03.
- Ngay dưới dòng βmp/2 = …, đặt ngoặc dưới β²/(2−β) với nhãn **«q: phần của y quay về y»**, kèm một dòng lời:
  > Từ y, phần β sang các p. Mỗi vòng, β/2 về y và β/2 ở lại rồi chia tiếp, nên phần về y là β/(2−β).
- Cho phần lời giải hiện theo ba lượt bấm: (a), rồi bước trung gian, rồi y.

**lec04-s08-05 — bỏ** (xem mục ngân sách); bảng chuyển sang lec04-s08-08.

**lec04-s08-07**
- Vẽ lại hình nút cụt:
  - Một vùng nền nhạt «cả Web: n trang» bao cả y, ba trang p và một ô «n − m − 1 trang khác».
  - Từ **cả ba** p có các mũi tên chấm ngắn tỏa đều.
  - Ba nhãn: «y nhận 1/n», «các p nhận lại m/n», «còn lại ra ngoài cụm».
  - Nhãn «βmp/n mỗi trang» đặt trên chùm tỏa chung, không đặt trên một cạnh.
- Thêm bước trung gian giống lec04-s08-04: βmp/n = β²/(n−βm)·y + …, kèm nhãn **q = β²/(n−βm)**.
- Viết «Khử p» thành hai dòng tính thay vì gói trong câu «vế phải có …».

**lec04-s08-08**
- Gắn ngoặc vào chỗ chặn: «m ≤ n−1 ⇒ n − βm − β² ≥ (1−β)(n+β)».
- Thêm một dòng cho Web nhỏ: n = 7, m = 2, β = 4/5 cho hệ số ≈ 1,13 (= 5,4/4,76). Nút cụt chỉ mất khuếch đại vì n rất lớn.
- Bảng chung bốn hàng, cột «q · hệ số của x · hệ số của m/n», hàng hiện dần theo q giảm.
- Thêm dòng kết ở mục «Những chỗ cần sửa trước hết», ý 2.

**lec04-s08-09**
- Thêm chú thích nhỏ «số đích = phần tử chéo của LLᵀ» để nối sang lec04-s08-10.

**lec04-s08-10**
- Thêm hàng **h⁰ = 1, 1, 1, 1** ở đầu bảng.
- Mỗi lượt trung tâm thêm một hàng mờ trước khi chia: **La¹ = 2, 1, 1, 0**, rồi ÷2. Cách chia hàng này khớp với lec04-s06-05.
- Ghi tên hàm con của lec04-s06-04 ở lề trái các hàng: LƯỢT-UY-TÍN (hàng a), LƯỢT-TRUNG-TÂM rồi CHUẨN-HÓA-MAX (hàng h).
- Sửa nhãn trên thành «trang 1 nhận h₁ qua khuyên; trang j nhận h_(j−1)».
- Thêm cột «h₁ : h₂» với các giá trị 2 : 1 → 4 : 1 → 8 : 1, chú thích «×2 mỗi vòng = λ₁/λ₂».

**lec04-s08-11**
- Nối hai trang: ở cột «hội tụ», ghi «2^−t: đúng bằng trang giữa của h^t ở (b)».
- Ghi «ma trận chéo: trị riêng = phần tử chéo» trước khi điền λ₁, λ₂.
- Thay «Kết luận» bằng một quy luật:
  > HITS nhân mỗi hướng theo trị riêng của nó. Sau khi chia cho số lớn nhất, mọi trang không nằm trên hướng của λ₁ về 0, dù có liên kết; giống h_C = 1/6, 1/29, 1/139 ở lec04-s06-06. PageRank thì có sàn (1−β)/n nhờ dịch chuyển.

---

## Hình đề xuất

**H1, «Một con số cho bốn cụm: q»** (đặt vào chỗ của lec04-s08-05):
- *Bên trái*, một vòng y → p → y vẽ bốn lần cạnh nhau, mỗi lần một cách nối:
  - dạng đơn giản: «đi β, về hết β»;
  - khuyên và về đích: «về β/2, ở lại β/2 rồi lặp»;
  - không liên kết ra: «rải ra n trang, y nhận 1/n»;
  - chỉ khuyên: «không về».

  Dưới mỗi vòng ghi q với β = 4/5: 0,64 · 0,53 · ≈ 6·10⁻¹⁰ · 0.
- *Bên phải*, ba thanh dọc cho đồ thị bảy trang (β = 4/5, m = 2, x = 38/1015), cùng chiều cao 0,616 là tổng điểm của cụm. Mỗi thanh chia đoạn y (đậm) và đoạn 2p (nhạt):

  | Cụm | y | 2p |
  |---|---|---|
  | dạng đơn giản | 0,310 | 0,306 |
  | khuyên và về đích | 0,223 | 0,393 |
  | chỉ khuyên | 0,066 | 0,550 |

  Có vạch nét đứt «A = 0,103: trang tốt cao nhất».
- *Chú thích:* «Cách nối không đổi tổng điểm của cụm, chỉ đổi phần dồn về Y.»
- Các vòng và các thanh hiện dần theo lượt bấm.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`:
- Mạch 1–7 hiện có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang**, đúng bằng trần.
- Mạch 8 có 12 trang. Không thể lấy thêm chỗ từ phần giảng, nên mọi đề xuất phải không làm tăng số trang của mạch 8.

| Thao tác | Thay đổi |
|---|---|
| Bỏ lec04-s08-05, chuyển bảng (thêm cột q và cột m/n) sang lec04-s08-08 | −1 |
| Thêm H1 «Một con số cho bốn cụm» sau lec04-s08-08 | +1 |
| Các sửa ở lec04-s08-00, -01, -02, -04, -07, -10, -11 (trên trang có sẵn, dùng lượt bấm) | 0 |
| **Tổng** | **0 (vẫn 12 trang)** |

Nếu muốn bớt thêm, có thể gộp lec04-s08-01 vào lec04-s08-02: phần lời giải và nhãn trên hình hiện theo lượt bấm, được −1. Cách này giống lec04-s01-09, trang đã gộp câu hỏi với lời giải.

---

## Kiểm tra số liệu

Tôi đã tính lại các số trên trang; **tất cả đều đúng**:
- 400/111, 460/171, 17/37, 17/57, và 2 − β − β² = (1−β)(2+β).
- Bước thế ở lec04-s08-04.
- Lời giải bài 04.8: b(n−βm) + βmb = bn = 1−β, bất đẳng thức mẫu số dương, cận (1−β)(n+β), và 7,2·10⁻¹⁰.
- Bảng chạy tay n = 4: a¹ = (1,1,1,1), h¹ = (1, ½, ½, 0), a² = (1, 1, ½, ½), h² = (1, ¼, ¼, 0), h³ = (1, ⅛, ⅛, 0).
- Công thức h^t, a^t với mọi t ≥ 1.
- Bảng n = 1, 2, ≥ 3 ở lec04-s08-11.

Chỉ còn một điểm lệch quy ước: β = 0,85 trong mạch này, trong khi cả bài dùng β = 4/5.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7 |

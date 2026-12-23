# Nhận xét của Claude CLI (thay Codex): mạch 5 "Khối lượng rác", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 8 trang (lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03, lec04-s05-04, lec04-s05-05, lec04-s05-06, lec04-s05-07).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Khối lượng rác" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/5

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03, lec04-s05-04, lec04-s05-05, lec04-s05-06, lec04-s05-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 5 — Khối lượng rác (lec04-s05-00 … lec04-s05-07)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 8 trang, cộng những gì đã học ở mạch 1–4.)*

### 1. Ý đồ của phần này

Ở mạch 4, TrustRank cho cụm Y, P₁, P₂ điểm thấp. Nhưng ngưỡng 0,16 bắt luôn hai trang tốt A, C (lec04-s05-01), nên người kiểm sẽ mất công rà nhầm trang tốt. Phần này muốn tách hai lý do khiến TrustRank thấp: trang vốn ít điểm, hay điểm của trang do cụm tự thổi lên. Cách làm là so TrustRank với PageRank của chính trang. Mạch đi theo thứ tự: biểu đồ hai cột, định nghĩa s = 1 − ρ/r*, thuật toán gọi lại hai hàm có sẵn, chạy trên đồ thị bảy trang (ngưỡng s > 0 bắt đúng cụm), tính chất Σ r*s = 0, trường hợp chọn T sai (T = {C}), rồi bài tập.

**Không rút ra được từ trang chiếu (lec04-s05-00, lec04-s05-01):** câu "TrustRank thấp vì trang ở xa T" và "bỏ được yếu tố khoảng cách". Biểu đồ không cho thấy khoảng cách nào. Thực ra A, C chỉ cách T một bước, còn Y cách hai bước mà TrustRank lại cao hơn C. Đến lec04-s05-06, B, D ở xa C thì bị nghi nhất, tức là khoảng cách *không* bị khử. Hai trang này mâu thuẫn nhau.

### 2. Phương pháp: KHỐI-LƯỢNG-RÁC

- **Ý tưởng (một câu):** đo xem bao nhiêu phần PageRank của một trang *không* được tập tin cậy "bảo chứng".
- **Các bước, kể bằng lời:**
  1. Tính PageRank thường của mọi trang.
  2. Tính TrustRank với cùng β, chỉ dịch chuyển về các trang trong T.
  3. Với mỗi trang, lấy TrustRank chia PageRank, rồi lấy 1 trừ kết quả đó.
  4. Trang có s lớn thì đáng nghi. Trang có s âm là trang được T "cho thêm".
- **Vì sao giải được vấn đề:** A, C có PageRank thấp và TrustRank cũng thấp, nên tỷ số không nhỏ, s âm và không bị bắt. Y có PageRank cao nhưng TrustRank thấp, nên khoảng hở lớn và s dương.
- **Khác TrustRank ở đâu:** không nhìn mức điểm tuyệt đối mà nhìn tỷ lệ so với chính trang. Đổi lại phải chạy hai lần phép lặp thay vì một.

**Những chỗ không rút ra được từ trang chiếu:**
- **Vì sao khoảng hở của Y lớn** (lec04-s05-01, lec04-s05-02). Trang chỉ ghi "không đến từ T". Không trang nào nối lại với phân rã điểm của Y ở mạch 4: 0,104 từ ngoài, 0,127 + 0,079 từ dịch chuyển vào cụm. Vì vậy sinh viên không thấy được rằng thêm trang hỗ trợ sẽ đẩy s_Y lên.
- **Dùng ngưỡng nào** (lec04-s05-02, lec04-s05-04, lec04-s05-05). lec04-s05-02 nói "s gần 1: nghi vấn", nhưng ví dụ chỉ có 0,53 và 0,62, không giá trị nào gần 1. lec04-s05-04 và tiêu đề lec04-s05-05 dùng ngưỡng s > 0, còn thân lec04-s05-05 lại nói s > 0 luôn bắt được ai đó, có thể là trang tốt.
- **"Cách ly gần đúng" cụ thể là gì** (lec04-s05-06). Cạnh C → Y có ở cả hai trường hợp. Vậy vì sao T = {B, D} thì thỏa, còn T = {C} thì vi phạm?
- **Vì sao B, D thành "nghi nhất" khi T = {C}** (lec04-s05-06). Trang chỉ khẳng định kết quả, không có ρ mới của B, D và không có lý do.
- **24n byte gồm những gì** (lec04-s05-03).

### 3. Các công thức chính

- **s_i = (r*_i − ρ_i)/r*_i** (lec04-s05-02):
  - Tử số (1) là phần PageRank mà TrustRank không giải thích được. Dương nghĩa là trang có điểm không đến từ T; âm nghĩa là trang được T cho thêm.
  - Mẫu số (2) là toàn bộ PageRank. Chia cho nó để được tỷ lệ, nhờ đó so được trang lớn với trang nhỏ.
  - Dạng 1 − ρ/r*: ρ/r* cho biết TrustRank bằng bao nhiêu lần PageRank.
  - Kể lại được. *Riêng vì sao gọi là "khối lượng" thì không rút ra được từ trang chiếu (lec04-s05-02).*
- **s_Y = 43/81 ≈ 0,53** (lec04-s05-02): hơn nửa PageRank của Y không do T bảo chứng. 38/261 và 9/29 là ρ_Y và r*_Y đã gặp ở mạch 4. Kể lại được.
- **ρ_A/r*_A = 7/5** (lec04-s05-04): A nhận TrustRank gấp 1,4 lần PageRank, nên s_A = −0,4. Kể lại được.
- **K(4n+ℓ) + K(5n+ℓ) + n + n** (lec04-s05-03): ba khối là PageRank, TrustRank (kể cả lập v_T) và phép so sánh. Kể lại được.
- **Mệnh đề s_i ≤ 1, Σ r*_i s_i = 0** (lec04-s05-05):
  - s ≤ 1 vì ρ không âm. *Điều kiện r*_i > 0 cần cho phép chia và cho hệ quả "luôn có trang s > 0" thì không rút ra được từ trang chiếu.*
  - Σ r*s = 0 vì cộng các tử số được 1 − 1. *Ý nghĩa của tổng có trọng số r* thì không rút ra được từ trang chiếu:* phần cụm được thổi thêm bằng đúng phần T dồn cho trang tốt. Trang chỉ dùng hệ quả của nó.

---

## Nhận xét từng trang

| Mã trang | Điểm tốt | Vấn đề |
|---|---|---|
| lec04-s05-00 | Câu dẫn nêu đúng xung đột. | "ở xa T" là cách đóng khung sai so với ví dụ (xem trên). |
| lec04-s05-01 | Biểu đồ cột đôi rất tốt. Khoảng hở được gắn nhãn "không đến từ T" và "nhận thêm từ T". | (a) "bỏ được yếu tố khoảng cách" không kiểm được trên hình, lại bị lec04-s05-06 bác bỏ. (b) Nhãn "s > 0" trên Y dùng s trước khi s được định nghĩa, và làm lộ đáp án câu hỏi ở lec04-s05-04. (c) Không có lượt bấm: mọi số hiện cùng lúc. (d) Cột PageRank của Y chưa tách ba phần như ở mạch 4, nên chưa thấy *phần nào* bị TrustRank xóa. |
| lec04-s05-02 | Công thức có ngoặc chú thích. Có ví dụ số ngay dưới, và s_P₁ để trống cho sinh viên tự tính. | "s gần 1: nghi vấn" không có ví dụ nào minh họa. Dòng tính đúng 43/81 lặp lại giá trị 0,53 mà không thêm hiểu biết. |
| lec04-s05-03 | Mã giả gọi lại PAGERANK và TRUSTRANK theo tên. Chú thích ▷ trùng tên hàng bảng ở trang ví dụ. Có trường hợp biên T = V. | "Đầu vào: như TrustRank" bắt sinh viên lần ngược hai bước (TrustRank → PageRank theo chủ đề). Đầu ra chỉ là véc-tơ s, trong khi bài toán ở lec04-s01-08 yêu cầu *thứ tự rà soát*. "24n byte" lệch với lec04-s04-08 ("16n, cộng v_T"): đỉnh bộ nhớ là r* (8n) + ρ, ρ′ (16n) + v_T. Câu "phép toán, tối đa" bị cụt. |
| lec04-s05-04 | Bảng ba hàng hiện theo ba bước của mã giả, đúng tinh thần chạy tay. Có câu hỏi trắc nghiệm. | Không có hình đồ thị, nên quy tắc "số liệu và hình hiện dần" chỉ thực hiện một nửa. Hàng 1–2 đã có đủ trên lec04-s05-01, nên lượt bấm 1–2 không mang thông tin mới. Câu hỏi dùng ngưỡng s > 0, đúng điều mà lec04-s05-05 cảnh báo. |
| lec04-s05-05 | Hình hai trục ngược chiều ("càng nghi" cùng chỉ sang trái) với các đoạn nối bắt chéo là hình đắt nhất của mạch. Chứng minh ngắn, đủ. | Tiêu đề "s > 0 tách đúng cụm" mâu thuẫn với dòng thân "luôn có trang s_i > 0, có thể là trang tốt". Thiếu lý do r*_i > 0. Σ r*s = 0 chưa được minh họa bằng số của chính ví dụ. |
| lec04-s05-06 | Phản ví dụ tốt, hai lớp s cũ/s mới trên cùng đồ thị. Bài học "trang có bình luận không vào T" khớp với ứng dụng đã nêu ở lec04-s01-12 mà không lặp lại ứng dụng. | Không giải thích vì sao s_Y tụt từ 0,53 xuống 0,09 và B, D lên 0,41. "Giả thiết: cách ly gần đúng" chưa nói rõ *trang nào* không được trỏ vào cụm. Nhãn "tin cậy qua A" nằm sát cạnh mảnh B → A, trong khi dòng tin cậy là các cạnh đậm A → B, A → D, nên dễ đọc ngược. Khung "vẫn bắt, yếu" mơ hồ: với ngưỡng s > 0, B, D cũng bị bắt và đứng *trước* cụm. |
| lec04-s05-07 | Bài tập tốt: đồ thị bốn trang *không có cụm*, nên kiểm đúng Mệnh đề. | Không nhắc dùng ρ của Bài tập 04.3, nên sinh viên phải tự nhận ra. Không gợi ý rằng "trang nghi vấn" có thể là "không trang nào". |

---

## Đối chiếu trình tự NT-DSFA-14

Theo bản đồ ở lec04-s07-03, khối lượng rác là **cải tiến** của TrustRank, nên đi **vòng rút gọn**: ý tưởng → mã giả → độ phức tạp, rồi bài tập cuối mạch.

| Bước | Trang hiện có | Đánh giá |
|---|---|---|
| Bài toán (điểm yếu của thuật toán trước) | lec04-s05-00, lec04-s05-01 | Có. Cách đóng khung "khoảng cách" lệch với số liệu. |
| Ví dụ | lec04-s05-01 | Có. |
| Ứng dụng | không có | Đúng quy định (chỉ nêu một lần ở lec04-s01-12). |
| Ý tưởng | lec04-s05-01 (câu 2), lec04-s05-02 | **Lệch nhẹ:** ý tưởng được nêu bằng công thức. Thiếu một câu bằng lời ("tỷ lệ PageRank không do T bảo chứng"), và thiếu cầu nối với cơ chế khuếch đại ở mạch 4. |
| Mã giả, hàm con có tên | lec04-s05-03 | Có. **Lệch:** đầu ra thiếu bước xếp thứ tự rà soát mà bài toán yêu cầu. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec04-s05-04 | Có, đúng vị trí. **Lệch:** không có hình hiện dần. Số liệu đã lộ hết từ lec04-s05-01 và lec04-s05-02. |
| Độ phức tạp | lec04-s05-03 | Có, nhưng **đặt trước ví dụ chạy tay**, chen giữa mã giả và ví dụ. Có thời gian và bộ nhớ. Không nêu được rằng r* dùng chung cho mọi T. |
| Tính chất (có chứng minh) | lec04-s05-05 | **Lệch vị trí:** tính chất đứng *sau* ví dụ dùng ngưỡng s > 0, trong khi chính tính chất này cho thấy ngưỡng đó luôn bắt ai đó. Với vòng rút gọn, có thể giữ nó như "bảo đảm đầu ra" thuộc phần đánh giá, nhưng phải đưa về trước, hoặc ví dụ phải đổi sang dùng thứ tự rà soát. |
| Cài đặt | không có | Vòng rút gọn không bắt buộc. Tuy vậy có một bẫy thật cần một dòng (xem đề xuất 3). |
| Giả thiết / trường hợp xấu | lec04-s05-06 | Có, đóng vai trường hợp xấu nhất về chất lượng. Thiếu lời giải thích cơ chế. |
| Bài tập cuối mạch | lec04-s05-07 | Có. |

---

## Đề xuất (theo thứ tự ưu tiên)

Đề xuất 1–2 sửa đúng những chỗ "không rút ra được" ở trên. Đề xuất 3–7 chỉnh trình tự và trực quan.

### Đề xuất 1. Sửa cách đóng khung "khoảng cách" (lec04-s05-00, lec04-s05-01)

- **lec04-s05-00:** đổi thành "TrustRank thấp vì trang vốn ít điểm, hay vì điểm của trang do cụm thổi lên; so với PageRank của chính trang để tách hai lý do."
- **lec04-s05-01:** đổi dòng 2 thành "Chia cho PageRank của chính trang: hỏi phần điểm nào có T bảo chứng." Bỏ nhãn "s > 0" trên Y.
- **Hình lec04-s05-01, hiện dần theo bốn lượt bấm:**
  1. Chỉ cột PageRank. Cột Y **tách ba khúc** đúng như hình lec04-s04-02: gạch chéo 0,104 "từ ngoài", chấm 0,127 "dịch chuyển vào hỗ trợ", nền nhạt 0,079 "dịch chuyển vào đích".
  2. Hiện cột TrustRank.
  3. Tô khoảng hở: phần PageRank vượt TrustRank tô đỏ (Y 0,164; P₁, P₂ mỗi trang 0,095), phần TrustRank vượt PageRank tô xanh (B, D mỗi trang 0,137; A 0,042; C 0,037).
  4. Đường ngưỡng 0,16 và một dải dưới trục: "rà theo TrustRank tăng dần: P₁, P₂, **C, A**, Y, …". C và A viền đỏ, nhãn "2 trang tốt rà trước Y".
- **Tác dụng:** sinh viên tự thấy hai khúc dịch chuyển của Y (≈ 2/3 cột) là phần TrustRank xóa đi. Đó chính là lý do s_Y dương.

### Đề xuất 2. Thêm cầu nối định lượng với mạch 4 (lec04-s05-02)

Thay dòng tính đúng "1 − (38/261)/(9/29) = 43/81" (trùng với 0,53 ngay bên trái) bằng phân rã sau. Nó suy trực tiếp từ y_ρ = x_ρ/(1−β²) và x_ρ/x = ρ_C/r*_C, vì C là trang ngoài duy nhất trỏ vào Y:

> s_Y = 1 − (ρ_C / r*_C) × (phần "từ ngoài" của r*_Y / r*_Y) = 1 − 1,4 × 0,335 ≈ 0,53

Mỗi thừa số có một ngoặc chú thích:
- "cửa vào được tin bao nhiêu" (1,4 là đúng tỷ số của C ở lec04-s05-04);
- "bao nhiêu phần điểm của Y đến từ ngoài cụm" (0,104/0,310).

Thêm một dòng **Trực quan**: "Thêm trang hỗ trợ chỉ làm to mẫu số r*_Y, nên s_Y → 1." Dòng này cho câu "s gần 1: nghi vấn" một lý do mà sinh viên tự kể lại được.

Cũng nên đặt tên tử số r*_i − ρ_i là **khối lượng tuyệt đối** để giải thích chữ "khối lượng". s là khối lượng tương đối.

### Đề xuất 3. Làm mã giả khớp đầu ra của bài toán và thêm lưu ý cài đặt (lec04-s05-03)

- **Đầu vào:** liệt kê thẳng "G, T ≠ ∅, β, τ, K".
- **Mã giả:** thêm dòng cuối "trả các trang theo s giảm dần ▷ thứ tự rà soát", vì lec04-s01-08 nêu đầu ra là thứ tự rà soát. Chi phí cộng thêm O(n log n).
- **Chi phí:** sửa thành "Tối đa K(9n+2ℓ)+2n phép toán, cộng n log n nếu xếp; bộ nhớ 24n byte cộng v_T (r*, ρ, ρ′)". Thêm vế "r* không phụ thuộc T". Đây là gợi ý, chưa lộ đáp án câu tự kiểm tra ở lec04-s07-05.
- **Một dòng "Lưu ý cài đặt"** (không phải đoạn mã): trang có PageRank nhỏ thì s không đáng tin. Với τ = 10⁻⁸, sai số L1 tới 4τ (lec04-s02-08), trong khi trên Web r*_i chỉ cỡ (1−β)/n = 2·10⁻¹⁰. Vì vậy chỉ xét s ở trang có r* đủ lớn, như Gyöngyi và cộng sự (2006), tài liệu đã có trong danh mục.

### Đề xuất 4. Ví dụ chạy tay có hình hiện dần (lec04-s05-04)

- **Hình:** thêm bên phải bảng một đồ thị bảy trang thu nhỏ, cùng bố cục với lec04-s05-06. Ba lượt bấm khớp ba hàng bảng:
  1. Dưới mỗi đỉnh một cột xám r*.
  2. Thêm cột gạch ρ cạnh mỗi cột xám.
  3. Tô đỉnh theo s: đỏ đậm P₁, P₂ (0,62); đỏ Y (0,53); xanh A, C (−0,40); xanh đậm B, D (−1,47).
- **Câu hỏi:** đổi thành "Rà theo s giảm dần: bao nhiêu trang tốt bị rà trước khi rà xong cụm? (a) 0; (b) 1; (c) 2". So với 2 trang khi rà theo TrustRank (đề xuất 1). Đáp án (a). Câu hỏi về thứ tự rà soát tránh được mâu thuẫn ngưỡng và khớp đầu ra của bài toán.

### Đề xuất 5. Sửa mâu thuẫn và minh họa bảo toàn (lec04-s05-05)

- **Tiêu đề:** "Ở đây s > 0 tách đúng cụm, nhưng s > 0 luôn bắt ít nhất một trang".
- **Chứng minh:** thêm "r*_i ≥ (1−β)/n > 0 nhờ dịch chuyển đều".
- **Hình:** giữ hình hai trục. Thêm một dải nhỏ phía trên, gồm hai thanh nằm ngang dài bằng nhau:
  - thanh đỏ "khoảng hở dương: Y 0,164 + P₁, P₂ 0,190 = 0,354";
  - thanh xanh "khoảng hở âm: B, D 0,275 + A 0,041 + C 0,037 = 0,354";
  - nhãn: "TrustRank dồn cho trang tốt đúng bằng phần cụm bị xóa". Đây là ý nghĩa bằng lời của Σ r*s = 0.

### Đề xuất 6. Giải thích phản ví dụ bằng chính phân rã ở đề xuất 2 (lec04-s05-06)

- **Dòng 1:** "Giả thiết cách ly gần đúng: trang trong T và trang sát T không trỏ vào cụm. T = {C} vi phạm vì C trỏ thẳng vào Y."
- **Dòng 2:** thay bằng hai phép tính:
  - "Cửa C giờ được tin gấp ρ_C/r*_C = 2,73 lần, nên s_Y = 1 − 2,73 × 0,335 ≈ 0,09".
  - "B, D cách C hai bước, ρ_B = 0,055 < r*_B = 0,094, nên s_B = 0,41".
  - Hai con số này nối thẳng với lec04-s05-02, cho thấy cùng một công thức giải thích cả lúc đúng lẫn lúc sai.
- **Hình:** dời nhãn "tin cậy qua A" lên cạnh đậm A → B. Đổi khung "vẫn bắt, yếu" thành "xếp theo s: B, D (0,41) đứng trước P₁, P₂ (0,26), Y (0,09)".

### Đề xuất 7. Bài tập (lec04-s05-07)

Thêm hai dòng: "Dùng ρ của Bài tập 04.3." và "Đồ thị không có cụm: trang nào có s > 0? Có nên rà không?".

Theo tính của tôi: s ≈ (A 0,16; B −0,58; C 0,30; D 0,05). Ba trang có s > 0 dù không có rác, và không trang nào gần 1. Đây đúng là thông điệp của Mệnh đề.

---

## Ngân sách trang (NT-DSFA-16)

Tôi đếm phần giảng (mạch 1–7, kể trang tiêu đề mạch) hiện có 71 trang, dưới trần 72. **Các đề xuất trên không thêm trang nào:** mọi thay đổi đặt trên 8 trang hiện có. Hai trang có thể chật là lec04-s05-02 và lec04-s05-05:
- ở lec04-s05-02, phân rã s_Y *thay* dòng 43/81 nên không thêm diện tích;
- ở lec04-s05-05, dải bảo toàn thay cho dòng chữ "s ≠ 0 thì luôn có trang…", vì hình đã nói thay câu đó.

Nếu sau này cần một trang riêng cho lưu ý cài đặt, nên gộp lec04-s05-05 vào cuối lec04-s05-04 dưới dạng lượt bấm 5 (hình hai trục thay bảng) để giữ nguyên 71.

## Kiểm tra số liệu

Tôi đã tự tính lại, mọi số trên trang đều đúng:
- r*, ρ của đồ thị bảy trang có tổng bằng 1.
- s_A = s_C = −2/5, s_Y = 43/81, s_P ≈ 0,62, s_B ≈ −1,47.
- Σ r*s = 0 (0,354 − 0,354).
- Với T = {C}: ρ = (A 0,124; B, D 0,055; C 0,255; Y 0,284; P 0,113), cho đúng các giá trị s mới trên lec04-s05-06.
- Chi phí K(9n+2ℓ)+2n khớp lec04-s01-02 và lec04-s04-08.

Chỉ có con số bộ nhớ là thiếu "cộng v_T" (đề xuất 3).

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

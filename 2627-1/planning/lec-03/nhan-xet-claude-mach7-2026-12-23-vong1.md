# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `2615e9b` cộng thay đổi chưa commit; 11 trang (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 5,5; Trực quan hóa 4,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 5,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/7

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Mình đã đọc xong 11 ảnh trang, `mach.md` và `cac-mach-khac.md`, và đã tính lại mọi số liệu trên các trang. Báo cáo ở dưới.

# Mạch 7 (Bài tập trên lớp): nhận xét

## Kể lại như sinh viên

### 1. Ý đồ của phần này
Mạch này cho mình tự làm lại những gì đã học trên hai đồ thị nhỏ của sách: đồ thị (a) có năm trang và đồ thị (b) có ba trang. Mình lập danh sách liên kết ra và tính dung lượng, chạy phép lặp không có dịch chuyển, so hai cách lưu ma trận thưa, rồi tính PageRank với β = 0,8 và đem sai số thật so với các cận đã học. Trang lec03-s07-00 nói đủ ý "luyện tập". Có hai điều mình không rút ra được từ trang chiếu:
- Mỗi bài luyện mục nào. Chỉ đến trang lec03-s06-07 của mạch trước mình mới biết 03.7 thuộc mục 2, 03.9 thuộc mục 3, 03.6 và 03.8 thuộc mục 4.
- Vì sao bài 03.8 về lưu bit lại chen vào giữa hai bài PageRank trên cùng đồ thị (b) (lec03-s07-06, s07-07).

### 2. Từng phương pháp

**a) Danh sách liên kết ra và dung lượng (lec03-s07-01, s07-02)**
- *Ý tưởng:* mỗi trang nguồn ghi một dòng gồm tên, bậc ra và các đích.
- *Cách làm:* nhìn mũi tên đi ra của từng trang, đếm số mũi tên, liệt kê các đích. Trang không có mũi tên ra (E) vẫn có một dòng với bậc 0.
- *Vì sao giải được vấn đề:* chỉ lưu cạnh nên nhỏ hơn ma trận đặc.
- *Chỗ trang chưa đủ:* trang chỉ cho đáp số 200/52 và 72/40. **Không rút ra được từ trang chiếu (lec03-s07-02):** các con số này tính từ công thức nào, m bằng bao nhiêu (8 và 7), khuyên có được tính là cạnh không, và vì sao phải giữ dòng của E.

**b) Phép lặp lũy thừa không có dịch chuyển (lec03-s07-03, s07-04)**
- *Ý tưởng:* bắt đầu từ điểm đều 1/3 cho mỗi trang, mỗi vòng mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
- *Cách làm:* lập ma trận M₀, nhân với véc-tơ điểm hai lần, rồi đo tổng độ lệch giữa hai vòng liên tiếp.
- *Kết quả:* Δ giảm từ 2/9 xuống 5/54.
- *Chỗ trang chưa đủ:*
  - Ma trận M₀ ở lec03-s07-04 không ghi nhãn hàng và cột. Mình phải tự nhớ rằng cột là trang nguồn.
  - Dòng r_b ở t = 1 và dòng r_c ở t = 2 chỉ ghi đáp số, không có các số hạng cộng lại.
  - **Không rút ra được từ trang chiếu (lec03-s07-03 → s07-05):** vì sao trên đồ thị (b) phép lặp hội tụ được, trong khi mạch 2 vừa cho thấy ba đồ thị làm nó hỏng.

**c) Giải trực tiếp r = M₀r (lec03-s07-05)**
- *Ý tưởng:* điểm cố định là điểm mà một vòng chia điểm giữ nguyên, nên viết phương trình cho từng hàng và giải.
- *Cách làm:* hàng a cho r_b theo r_a, hàng b cho r_c theo r_a, điều kiện tổng bằng 1 cho r_a, cuối cùng thay vào hàng c để kiểm.
- *Khác phép lặp ở đâu:* ra đáp số đúng ngay, không cần chạy vòng nào.
- *Chỗ gây nhầm:* "Phương trình a" là phương trình của *hàng* a, nhưng chữ "a" cũng là tên câu hỏi trong tiêu đề "LỜI GIẢI (C)". Trang chưa so r² với r* (25/108 ≈ 0,231 và 3/13 ≈ 0,231), nên mình không thấy được là phép lặp đã gần tới đích.

**d) Ngưỡng lưu thưa (lec03-s07-06, s07-07)**
- *Ý tưởng:* liệt kê vị trí các số 1 chỉ có lợi khi có ít số 1.
- *Cách làm:* so số bit của hai cách và chia cả hai vế cho n².
- *Chỗ trang chưa đủ:*
  - ρ và m không được định nghĩa trên trang. Mình đoán m là số phần tử 1 và ρ = m/n².
  - **Không rút ra được từ trang chiếu (lec03-s07-07):** bài này đếm bit, còn S_dense và S_adj ở bài 03.6 đếm byte theo một mô hình khác (số thực 8 byte, mã trang 4 byte). Trang không nói hai mô hình này khác nhau.
  - Trang không nói đồ thị bốn trang có ρ = 1/2, lớn hơn ngưỡng 1/4, tức là với đồ thị này cách 1 lại rẻ hơn.

**e) PageRank với β = 0,8 (lec03-s07-08 → s07-10)**
- *Ý tưởng:* mỗi bước, người lướt đi theo liên kết với xác suất 0,8 và nhảy tới một trang bất kỳ với xác suất 0,2. Vì thế mỗi trang luôn nhận thêm 1/15.
- *Cách làm:*
  - Câu (b): lấy M₀u của bài 03.7, nhân 4/5 rồi cộng 1/15.
  - Câu (a): giải hệ hai phương trình.
- *Khác bài 03.7 ở đâu:* điểm bị kéo về gần 1/3.
- **Không rút ra được từ trang chiếu (lec03-s07-09):** hai phương trình "11r_a − 6r_b = 1" và "2r_a + 21r_b = 7" từ đâu ra. Trang không viết phương trình gốc r = 0,8·M₀r + 1/15, và không nói phương trình thứ hai đã thay r_c = 1 − r_a − r_b.
- **Không rút ra được từ trang chiếu (lec03-s07-10):**
  - Số 4 trong "cận hệ quả: 4·8/45" chính là β/(1−β).
  - Mỗi cận nói gì. Trang chỉ ghi "cả hai lớn hơn".
  - Tỷ số co thật là 24/80 = 0,3, nhỏ hơn nhiều so với β = 0,8. Cận hệ quả là 288/405, còn lớn hơn cả khoảng cách ban đầu 80/405, nên ở vòng đầu cận này không có ích gì.
- **Không rút ra được từ trang chiếu (lec03-s07-08):** câu (d) và (e) hỏi gì. Trang chỉ ghi "tự làm".

### 3. Công thức chính, kể bằng lời

| Công thức | Kể lại | Thiếu gì |
|---|---|---|
| M₀ (lec03-s07-04) | Cột j là phần điểm trang j gửi đi, mỗi đích nhận 1/d_j. | Không có nhãn hàng và cột trên trang, mình kể được là nhờ lec03-s02-01. |
| r^{t+1} = M₀r^t, bảng t = 1, 2 | Điểm mới của một trang là tổng các phần nhận từ những trang trỏ tới nó. | Hai ô chỉ có đáp số, không có số hạng. |
| Δ₀, Δ₁ | Tổng độ lệch tuyệt đối giữa hai vòng, dùng để biết đã thôi đổi hay chưa. | Đủ. |
| r = M₀r, tổng bằng 1 | Mỗi hàng nói điểm của một trang bằng phần nó nhận được. Điều kiện tổng bằng 1 chọn ra một nghiệm. | Không nói vì sao nghiệm duy nhất. |
| S_dense, S_adj (lec03-s07-02) | — | Chỉ có đáp số, **không rút ra được từ trang chiếu**. |
| 2m⌈log₂n⌉ < n² ⇔ ρ < 1/(2⌈log₂n⌉) (lec03-s07-07) | Vế trái: mỗi số 1 tốn hai mã vị trí. Vế phải: mỗi ô tốn một bit. | Thiếu định nghĩa ρ = m/n². |
| r¹ = 4/5·M₀u + 1/15 (lec03-s07-10) | 4/5 là phần đi theo liên kết, 1/15 là phần dịch chuyển chia đều cho ba trang. | Kể được, nhưng không nối với MỘT-VÒNG-DỊCH-CHUYỂN hay công thức c = ((1−β)+βδ)/n. |
| Cận co β‖r⁰−r*‖ và cận hệ quả β/(1−β)·Δ₀ | — | Không viết dạng tổng quát trên trang, nên **không rút ra được** mỗi thừa số đo gì. |

## Kiểm tra số liệu
Mọi số trên trang đều đúng: M₀, r¹, r², Δ₀ = 2/9, Δ₁ = 5/54, r* = (3,4,6)/13, ngưỡng 1/4 và 1/60, r* = (21,25,35)/81, r¹ = (13,13,19)/45, Δ₀ = 8/45, 16/81, 24/405, 64/405, 288/405. Chỉ có một điểm nhỏ: 21/81 có thể rút gọn thành 7/27. Nên giữ mẫu 81 cho dễ so, nhưng ghi chú một câu.

## Lệch trình tự NT-DSFA-14

1. **Bài tập không nằm cuối mạch của nó.** Quy tắc đặt bài tập ở cuối mạch, nhưng 03.7 thuộc mục 2, 03.9(a)–(c) thuộc mục 3, còn 03.6 và 03.8 thuộc mục 4 (theo lec03-s06-07). Cả bốn bài bị dồn sang mạch 7.
2. **Mạch 7 đứng sau Tổng kết và Tài liệu tham khảo** (lec03-s06-07). Sinh viên luyện tập sau khi bài đã khép lại.
3. **Thứ tự bên trong mạch không theo thứ tự bài giảng.** Thứ tự hiện tại là 03.6 (mục 4), 03.7 (mục 2), 03.8 (mục 4), 03.9 (mục 3). Bài 03.8 chen giữa hai bài cùng dùng đồ thị (b), trong khi 03.9 dùng lại M₀u và r* của 03.7.
4. **Lời giải không hiện dần.** Toàn mạch không có lượt bấm nào. Lời giải 03.7(b) và 03.9(b) thực chất là ví dụ chạy tay, nên phải hiện từng dòng như lec03-s02-06 và lec03-s03-08.
5. **Lời giải không gọi tên hàm con trong mã giả.** Chúng không nhắc tới LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI, hay MỘT-VÒNG-DỊCH-CHUYỂN với các bước δ, z, c.
6. **Thiếu một dòng nối với tính chất.** Lời giải 03.7(c) không dẫn kết luận hội tụ ở lec03-s02-11: liên thông mạnh, không nút cụt, khuyên làm ước chung độ dài chu trình bằng 1.
7. **Những chỗ đã đúng quy tắc:** không lặp lại ứng dụng, không có đoạn mã, không có thuật toán mới nên không cần đi vòng đầy đủ.

## Đề xuất (ghi theo mã trang)

**Sắp xếp lại (không đổi số trang)**
- **Cách ưu tiên:** đưa 03.7 (lec03-s07-03…05) về cuối mạch 2, 03.9 (lec03-s07-08…10) về cuối mạch 3, 03.6 và 03.8 (lec03-s07-01, 02, 06, 07) về cuối mạch 4, rồi bỏ trang mở mạch lec03-s07-00. Số trang giảm 1.
- **Nếu muốn giữ mạch 7:** đặt mạch 7 trước Tổng kết, theo thứ tự 03.7 → 03.9 → 03.6 → 03.8. Ghi nhãn "ôn mục 2/3/4" trên tiêu đề từng bài, và đổi lời dẫn ở lec03-s07-00 thành "đi lại mục 2 → 3 → 4 trên hai đồ thị của sách".

**Thống nhất nhãn**
- Đề bài đang đánh số 1, 2, 3 (lec03-s07-03, s07-08), còn lời giải dùng (a), (b), (c). Tiêu đề viết hoa còn biến chúng thành "(A), (B)", trùng với tên trang và với phương án trắc nghiệm.
- Đề xuất dùng "câu 1, 2, 3" ở cả đề lẫn lời giải, và đổi "Phương trình a" thành "Hàng a của r = M₀r" (lec03-s07-05).

**Làm trực quan từng trang**

*lec03-s07-02*
- Thêm hai dòng công thức: S_dense = 8n² = 8·5² = 200 và S_adj = 4(n + m) = 4(5 + 8) = 52, có ghi rõ m = 8 (đếm cột "Đích").
- Tô đậm dòng E với nhãn "bản ghi nút cụt vẫn giữ, xem lec03-s04-07".
- Ghi chú ở bảng (b): "khuyên a→a và c→c tính là cạnh và tính vào bậc ra, m = 7".

*lec03-s07-04*
- Viết M₀ dạng bảng có nhãn: cột là nguồn a, b, c, hàng là đích, giống lec03-s02-01.
- Thêm hình đồ thị (b), trên mỗi cạnh ghi phần điểm mang theo:
  - vòng 1: từ a là 1/9, từ b là 1/6, từ c là 1/6;
  - vòng 2: từ a là 5/54, từ b là 5/36, từ c là 2/9.
- Hiện theo lượt bấm: bấm 1 là các cạnh vòng 1, bấm 2 là dòng t = 1, bấm 3 là Δ₀, sau đó tương tự cho vòng 2. Điền đủ số hạng cho r_b ở t = 1 (1/9 + 1/6) và r_c ở t = 2 (5/54 + 5/36 + 2/9).

*lec03-s07-05*
- Thêm một dòng: "đồ thị (b) liên thông mạnh, không nút cụt, có khuyên nên ước chung độ dài chu trình bằng 1, vì vậy phép lặp hội tụ (lec03-s02-11)".
- Thêm biểu đồ cột nhỏ, mỗi trang bốn cột r⁰, r¹, r², r*, có đường nét đứt ở mức 3/13, 4/13 và 6/13. Kèm nhãn "Δ: 2/9 → 5/54, sau hai vòng r_a lệch r* chưa tới 0,001".

*lec03-s07-07*
- Định nghĩa ngay trên trang: m là số phần tử 1, ρ = m/n².
- Thêm hình lưới 4×4 lấy lại từ lec03-s01-12, 8 ô tô đen. Cách 1 tốn 16 bit, cách 2 tốn 2·8·2 = 32 bit. Kết luận: ρ = 1/2 lớn hơn ngưỡng 1/4 nên với đồ thị này cách 1 thắng.
- Thêm thanh log cho n = 10⁹: cách 1 tốn 10¹⁸ bit, cách 2 tốn 6·10¹¹ bit, chênh khoảng 1,7·10⁶ lần.
- Ghi chú: bài 03.6 đếm byte và không lưu giá trị, khác mô hình đếm bit ở bài này.

*lec03-s07-09*
- Viết hàng a của phương trình gốc: r_a = 4/5·(r_a/3 + r_b/2) + 1/15. Nhân 15 được 11r_a − 6r_b = 1.
- Viết hàng b sau khi thay r_c = 1 − r_a − r_b: ra 2r_a + 21r_b = 7.
- Thêm biểu đồ cột ghép đôi, mỗi trang hai cột: không dịch chuyển (3/13, 4/13, 6/13) và có dịch chuyển (21/81, 25/81, 35/81), với đường nét đứt ở mức 1/3. Mũi tên chỉ hướng các cột bị kéo về 1/3.

*lec03-s07-10*
- Viết r¹ theo ba bước của MỘT-VÒNG-DỊCH-CHUYỂN: δ = 0, z = M₀u, c = (1 − 0,8)/3 = 1/15, rồi r¹ = βz + c.
- Viết dạng tổng quát của hai cận trước khi thay số: β‖r⁰ − r*‖₁ và β/(1−β)·Δ₀ với β/(1−β) = 4.
- Thêm biểu đồ thanh có cùng mẫu số 405: ‖r⁰ − r*‖ = 80, ‖r¹ − r*‖ = 24, cận co = 64, cận hệ quả = 288.
- Thêm kết luận: tỷ số co thật là 0,3, nhỏ hơn β = 0,8. Cận hệ quả lỏng nhưng tính được mà không cần biết r*, nên dùng làm ngưỡng dừng.

*lec03-s07-08*
- Ghi một dòng cho biết câu (d) và (e) hỏi gì, hoặc bỏ dòng "tự làm" và để bảng bài tập về nhà đảm nhận.

**Trần 72 trang**
- Mạch 1–6 hiện có 71 trang. Mạch 7 có 11 trang, nên nếu tính cả mạch 7 thì tổng là 82.
- Các đề xuất trên chỉ thêm hình và dòng chữ vào trang có sẵn, không thêm trang mới.
- Có thể tiết kiệm thêm trang:
  - gộp lec03-s07-06 vào lec03-s07-07: đề ở trên, lời giải hiện theo lượt bấm, bớt 1 trang;
  - gộp lec03-s07-01 vào lec03-s07-02: hai đồ thị thu nhỏ bên trái, bảng hiện theo lượt bấm, bớt 1 trang;
  - bỏ lec03-s07-00 nếu đưa bài tập về các mạch, bớt 1 trang.
- Nếu muốn tách lec03-s07-10 thành hai trang, (b) và (c) có biểu đồ, thì dùng một trong các trang vừa tiết kiệm.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 5,5 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 5,5 |

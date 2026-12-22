# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 7 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 6,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 4: "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (lec12-s04-00 … lec12-s04-06)

## Kể lại như sinh viên

*Tôi là sinh viên đã học mạch 1–3 và chỉ đọc chữ và hình trên 7 trang này.*

### 1. Ý đồ của phần này

Mạch 1 (s01-09) đã nêu bài toán 2: truy vấn có nhiều điều kiện, mỗi điều kiện có một chỉ mục và trả về một tập định danh. Nếu lấy tập của một điều kiện rồi đọc từng bản ghi để kiểm điều kiện kia ("lọc sau"), ta phải đọc nhiều khối. Nếu lấy giao các tập định danh trước, ta chỉ đọc khối chứa phần giao (s04-03: lọc sau đọc khối 1, 3, 4, giao trước chỉ đọc khối 4). Phần này đi từ các tính chất của bài toán (s04-01), qua thuật toán TRỘN hai danh sách đã xếp (s04-02) và một ví dụ chạy tay (s04-03), tới cài đặt, tính đúng, chi phí (s04-04, s04-05) và bài tập (s04-06).

Có hai chỗ tôi không rút ra được từ trang chiếu:
- Đầu vào và đầu ra của bài toán không có trên các trang của mạch này. Tôi phải nhớ lại s01-09. Dòng phụ đề ở s04-00 viết luôn cách giải ("xếp tăng rồi trộn") vào phần phát biểu bài toán.
- Tôi không biết vì sao trang tính chất có đúng "năm tính chất", cũng không biết mỗi tính chất dẫn tới quyết định gì (s04-01). Ba dòng "định danh liên tiếp", "số giá trị", "phủ định" không được dùng ở bất kỳ trang nào sau đó của mạch này.

### 2. Các phương pháp và thuật toán

**(a) Lọc sau** (chỉ có tên ở s04-01 và s04-03)
- Ý tưởng: tôi đoán là dùng chỉ mục của một điều kiện, đọc mọi khối chứa các bản ghi tìm được, rồi kiểm điều kiện còn lại trong bộ nhớ.
- Các bước, chi phí và lý do nó tốn hơn giao trước: **không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-03)**. Trang chỉ ghi "khối 1, 3, 4". Tôi phải tự tra định danh 1, 7, 11 sang khối 1, 3, 4 nhờ nhãn "khối" trong hình ở s04-03. Bảng s04-01 đứng trước hình nên ở trang đó tôi chưa tra được.

**(b) TRỘN(L₁, L₂, ⊙) — giao, hợp, hiệu bằng hai con trỏ** (s04-02, s04-03)
- Ý tưởng: hai danh sách đều tăng, nên so hai phần tử đang đứng đầu. Số nhỏ hơn chắc chắn không có ở danh sách kia. Xuất hay không là tùy phép toán, rồi tiến con trỏ của số đó.
- Các bước, kể bằng lời:
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Khi cả hai danh sách còn phần tử, so hai phần tử đang trỏ.
     - Nếu bằng nhau, phần tử có ở cả hai danh sách: phép giao và phép hợp xuất nó, phép hiệu thì không. Tiến cả hai con trỏ.
     - Nếu phần tử bên L₁ nhỏ hơn, nó chỉ có ở L₁: phép hợp và phép hiệu xuất nó. Tiến con trỏ L₁.
     - Nếu phần tử bên L₂ nhỏ hơn, nó chỉ có ở L₂: chỉ phép hợp xuất. Tiến con trỏ L₂.
  3. Khi một danh sách đã hết, phần còn lại của danh sách kia chỉ có ở một bên. Phép hợp và phép hiệu xuất phần còn lại của L₁, chỉ phép hợp xuất phần còn lại của L₂.

  Bảng dấu ✓ bên phải s04-02 tóm tắt rất rõ điều này.
- Vì sao nó giải được bài toán: kết quả phép giao chính là tập định danh thỏa cả hai điều kiện, nên chỉ cần đọc khối của các định danh đó (ở ví dụ là định danh 11, khối 4).
- Vì sao "số nhỏ hơn không có ở danh sách kia": trang chỉ khẳng định (s04-02) và ghi "nhỏ hơn: không ở bên kia" (s04-05). Lập luận cho điều này, tức là cả những phần tử *đã đi qua* của danh sách kia cũng nhỏ hơn số này, **không rút ra được từ trang chiếu (lec12-s04-02, lec12-s04-05)**.
- Khác phương pháp trước ở đâu: lọc sau đọc khối của mọi bản ghi thỏa *một* điều kiện. TRỘN làm việc trên các danh sách định danh, chưa đọc bản ghi nào, và chỉ đọc khối của phần kết quả.
- Những gì xảy ra trước và sau TRỘN trong toàn bộ quy trình đều **không rút ra được từ trang chiếu (lec12-s04-02)**. Trang không cho biết lấy danh sách từ chỉ mục thế nào, xếp lại khi nào (s04-01 có xếp [2, 11, 4] thành [2, 4, 11] nhưng mã giả không có bước xếp), và đọc khối kết quả ra sao.

**(c) Hàng bit cho tập định danh** (dòng "định danh liên tiếp" ở s04-01)
- Tôi đoán 010000001000 là cách viết tập {2, 9} thành 12 bit, bit thứ 2 và thứ 9 bằng 1. Nó dùng để làm gì, và khi nào tốt hơn TRỘN, thì **không rút ra được từ trang chiếu (lec12-s04-01)**.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương (Wu 90 000, Brandt 92 000, Einstein 95 000), không theo thứ tự định danh. Vì vậy phải xếp lại thì mới trộn được. | Trang không nêu ánh xạ định danh → lương. Chi phí của bước xếp và lúc nào cần xếp (chỉ mục khoảng thì cần, chỉ mục bằng thì có thể không): **không rút ra được (lec12-s04-01)**. |
| Bất biến: "đã xét phần tử < min(L₁[i], L₂[j])" (s04-05) | Mọi số nhỏ hơn số bé nhất trong hai số đang trỏ đều đã được xử lý. | "Đã xét" nghĩa là gì: đã xuất đúng chưa? Không có bước khởi tạo. Vì sao "nhỏ hơn" thì "không ở bên kia": **không rút ra được (lec12-s04-05)**. |
| Phép so: "min tới \|L₁\|+\|L₂\|−1" (s04-05) | Mỗi lần so tiến ít nhất một con trỏ, nên số lần so không vượt tổng độ dài trừ một. Ví dụ 3 + 3 − 1 = 5 khớp với "5 phép so" ở s04-03. | "min" là min của cái gì (tôi đoán là min(\|L₁\|, \|L₂\|))? Khi nào xảy ra tốt nhất, khi nào xấu nhất? Vì sao trừ 1? Ví dụ có phải trường hợp xấu nhất không? **Không rút ra được (lec12-s04-05)**. |
| 2t_S + (b₁ + b₂)t_T; b₁ = b₂ = 1: 2·4 + 2·0,1 = 8,2 ms (s04-05) | (1) màu lam: hai lần định vị, mỗi danh sách một lần. (2) màu cam: truyền b₁ + b₂ khối. | b₁, b₂ đo gì? Tôi đoán là số khối của mỗi danh sách định danh, nhưng trang không định nghĩa. Vì sao chỉ hai lần định vị? Chi phí đọc khối kết quả (khối 4) có được tính không? So với lọc sau thì thế nào? **Không rút ra được (lec12-s04-05)**. |
| 010000001000 (s04-01) | Hàng bit của {2, 9}. | Vai trò của nó trong mạch này: **không rút ra được (lec12-s04-01)**. |

## Những chỗ cần sửa trước hết

1. **s04-05:** b₁, b₂ chưa định nghĩa. "min" chưa nói là min của gì. Thiếu bước khởi tạo bất biến và lý do của "nhỏ hơn: không ở bên kia". Không có so sánh chi phí giữa giao trước và lọc sau, dù đó chính là động cơ của cả mạch.
2. **s04-01:** năm tính chất chỉ là các cụm từ, không có hệ quả. Ví dụ mới (Comp. Sci., lương ≥ 90 000) xuất hiện trước khi có hình nối định danh với khối và lương.
3. **s04-02:** thiếu thuật toán chính của bài toán 2 (tra chỉ mục → xếp → TRỘN → đọc khối). TRỘN thực ra chỉ là hàm con.
4. **s04-01, s04-03:** "lọc sau" chỉ có tên, không có các bước và chi phí.
5. **s04-04:** các dòng "DemSoSanh", "tron từ 0" không giải thích được điều gì.

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Một dòng phụ đề, trộn lẫn bài toán với cách giải ("xếp tăng rồi trộn"). | **Lệch:** không nhắc lại Đầu vào/Đầu ra của s01-09; phát biểu lời giải trước khi có bài toán. |
| Ví dụ | s04-01 (dòng tiêu đề bảng) | Ví dụ mới Comp. Sci. [1, 7, 11] và lương [2, 11, 4] nằm trong bảng tính chất, không có hình. | **Lệch:** không có trang ví dụ của bài toán. Không dùng lại lưới 12 ô ở s01-09 mà sinh viên đã quen. |
| Ứng dụng thực tế | s04-00 (chỉ có từ khóa) | "hệ CSDL, máy tìm kiếm". | **Lệch:** không có trang hay dòng nào nói vai trò của phép trộn trong hệ thật (bộ tối ưu chọn giao chỉ mục; máy tìm kiếm giao danh sách đảo khi truy vấn có VÀ). Bảng s01-10 có nói nhưng ở mạch 1. |
| Tính chất (có chứng minh) | s04-01 | 5 dòng cụm từ. | **Lệch:** không có lập luận nào (ví dụ: vì sao giao trước không bao giờ đọc nhiều khối hơn lọc sau). 3/5 tính chất phục vụ mạch 5 nhưng không ghi như vậy. |
| Ý tưởng | s04-02 (phụ đề) | Một câu nằm trên trang mã giả. | **Lệch:** không có hình ý tưởng tách riêng. Lý do của khẳng định "số nhỏ hơn không có ở bên kia" bị bỏ qua. |
| Mã giả đầy đủ, hàm con có tên, gọi lại | s04-02 | TRỘN đầy đủ, có bảng ✓. | **Lệch:** không có hàm chính CHỌN-HỘI gọi TRA-CHỈ-MỤC, XẾP, TRỘN, ĐỌC-KHỐI. Bước xếp ở s04-01 không có trong mã giả. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s04-03 | Đúng vị trí, 6 lượt bấm, có câu hỏi trắc nghiệm. | Đạt. Hạn chế: không vẽ con trỏ i, j; không có bảng trạng thái từng bước; ý nghĩa truy vấn hiệu chưa nói rõ (xem dưới). |
| Cài đặt | s04-04 | Bảng 5 dòng. | **Lệch nhẹ:** chỉ có từ khóa, không có đoạn mã, không nói rủi ro cụ thể của từng điểm. |
| Đánh giá | s04-05 | Bất biến (duy trì, kết thúc), số phép so, thời gian vào–ra. | **Lệch:** thiếu khởi tạo; thiếu điều kiện cho tốt nhất/xấu nhất; thiếu trung bình; thiếu bộ nhớ; thiếu chi phí xếp và chi phí đọc khối kết quả; b₁, b₂ chưa định nghĩa. |
| Cải tiến | — | Không có. | **Lệch:** không có trang cải tiến. Hai danh sách lệch kích thước (3 so với 5 000) hay nhiều danh sách đều không được bàn. Cải tiến bằng bitmap nằm ở mạch 5 nhưng mạch này không trỏ sang. |
| Bài tập cuối mạch | s04-06 | Có (TRỘN với phần tử trùng; Bài tập 12.16). | Lệch nhẹ: tiêu đề "phép chọn có phủ định" không khớp câu hỏi đầu (phần tử trùng). |
| Thuật toán phụ (vòng rút gọn) | — | "Lọc sau" là phương án đối chứng nhưng chỉ có tên. | **Lệch:** lọc sau cần vòng rút gọn (ý tưởng, mã giả, chi phí) để thấy giao trước thắng ở đâu. |

## Góp ý theo trang

### lec12-s04-00 — trang mở mạch
- **Vấn đề:** phụ đề trộn bài toán với lời giải.
- **Đề xuất:** viết lại phụ đề thành: "Bài toán 2 (s01-09): mỗi điều kiện cho một danh sách định danh; tính giao, hợp, hiệu với ít phép so và ít khối đọc nhất." Thêm dòng câu hỏi dẫn: "Comp. Sci. có 3 người, lương ≥ 90 000 có 3 người: phải đọc mấy khối để biết ai thỏa cả hai?"

### Trang mới chèn sau s04-00 — "Ví dụ và vai trò: giao trước, đọc sau"
Hình đề xuất:
- Dùng lại lưới 12 ô của s01-09 (tên giảng viên, vạch chia khối 1–4). Thêm hàng lương dưới tên: 2: 90, 4: 95, 11: 92 (nghìn) và các ô còn lại.
- Hàng "Comp. Sci." tô ô 1, 7, 11. Hàng "lương ≥ 90 000" tô ô 2, 4, 11, kèm mũi tên nhỏ ghi thứ tự chỉ mục trả về là 2 → 11 → 4 (theo lương). Ô 11 Brandt viền đậm.
- Bên phải là hai thanh thời gian cùng tỉ lệ, cùng màu với mạch 1 (định vị lam, truyền cam):
  - Lọc sau: 1 khối danh sách + 3 khối bản ghi rời (1, 3, 4) = 4 × 4,1 = 16,4 ms.
  - Giao trước: 2 khối danh sách + 1 khối bản ghi (4) = 3 × 4,1 = 12,3 ms.
  - Chú thích nhỏ: nếu đọc liền khối 3 và 4 thì lọc sau giảm một lần định vị. Chú thích này giữ đúng mô hình đọc liền/đọc rời đã dạy ở s01-06.
- Dòng ứng dụng: "Bộ tối ưu truy vấn chọn giữa lọc sau và giao chỉ mục theo ước lượng số khớp; máy tìm kiếm tính truy vấn `a AND b` bằng giao hai danh sách đảo (mạch 5)."

### lec12-s04-01 — năm tính chất
**Vấn đề:**
- Chỉ có cụm từ, không có hệ quả.
- Ba dòng cuối thuộc mạch 5.
- Dòng "xếp theo định danh" là điều ta phải *tạo ra*, không phải tính chất có sẵn của bài toán.
- Dòng "hội khớp ít" không có chứng minh.

**Đề xuất:** thêm cột **"Hệ quả, dùng ở"** và hiện dần từng dòng:

| Tính chất | Ví dụ | Hệ quả, dùng ở |
|---|---|---|
| danh sách xếp được theo định danh | [2, 11, 4] → [2, 4, 11] | so một lượt bằng hai con trỏ (TRỘN); chỉ mục khoảng trả theo giá trị nên phải XẾP, tốn thêm m log m |
| hội khớp ít | \|L₁ ∩ L₂\| = 1 ≤ 3 | giao trước không bao giờ đọc nhiều khối hơn lọc sau. Lý do một dòng: mỗi định danh của phần giao đều thuộc L₁, nên tập khối của phần giao nằm trong tập khối của L₁ |
| định danh liên tiếp 1..n_r | {2, 9} → 010000001000 | hàng bit, phép AND theo từ máy (mạch 5) |
| số giá trị | 7 khoa; rất nhiều từ khóa | ít giá trị: bitmap; nhiều giá trị: danh sách đảo (mạch 5) |
| phủ định | ¬φ = (mọi định danh còn tồn tại) ∖ L(φ) | TRỘN(E, L, ∖) hoặc KHÔNG trên bitmap; dùng ở bài tập s04-06 |

Có thể tách thành hai trang: "dùng ngay" (2 dòng đầu) và "dùng ở mạch 5" (3 dòng sau).

### Trang mới chèn trước s04-02 — "Ý tưởng: hai con trỏ quét trên trục định danh"
- **Hình:** trục số 1..12, vạch chia khối 1–4. Chấm của L₁ (1, 7, 11) nằm trên trục, chấm của L₂ (2, 4, 11) nằm dưới trục. Một vạch dọc nét đứt đặt tại min(L₁[i], L₂[j]) và trượt dần sang phải. Mọi chấm bên trái vạch đã được xử lý và tô xám.
- **Khung lập luận** tại bước đầu (L₁[i] = 1, L₂[j] = 2): "mọi số còn lại của L₂ ≥ 2 > 1 (vì L₂ tăng); mọi số L₂ đã bỏ qua đều nằm bên trái vạch, nên < 1. Vậy 1 không có trong L₂."
- Câu ý tưởng: "Số nhỏ hơn không thể chờ gặp bản sao ở phía trước, vì phía trước toàn số lớn hơn. Xử lý nó ngay rồi bỏ qua."
- Hình này cũng mở đường cho mạch 5: trục định danh chính là lưới bit.

### lec12-s04-02 — mã giả
- **Vấn đề:** TRỘN được trình bày như lời giải trọn vẹn, nhưng thật ra là hàm con.
- **Đề xuất:** thêm khung bên cạnh (hoặc trang riêng) chứa hàm chính và vòng rút gọn của thuật toán phụ:

```
CHỌN-HỘI(φ₁, φ₂)
  L₁ ← TRA-CHỈ-MỤC(φ₁); L₂ ← TRA-CHỈ-MỤC(φ₂)
  nếu Lₖ theo thứ tự giá trị: XẾP(Lₖ)   ▷ chỉ mục khoảng
  R ← TRỘN(L₁, L₂, ∩)
  với mỗi khối chứa định danh của R, tăng dần:   ▷ R tăng ⇒ khối tăng
    đọc khối; xuất bản ghi
LỌC-SAU(φ₁, φ₂)   ▷ thuật toán phụ, đối chứng
  L₁ ← TRA-CHỈ-MỤC(φ₁)
  với mỗi u ∈ L₁: đọc khối của u; nếu bản ghi thỏa φ₂: xuất
```

Thêm một dòng nhận xét: "R đã xếp tăng nên các khối được đọc theo thứ tự trên đĩa. Đây là lợi ích phụ của việc xếp theo định danh."

### lec12-s04-03 — ví dụ chạy tay
Điểm mạnh: ví dụ đặt ngay sau mã giả; có câu hỏi trắc nghiệm với các phương án nhiễu tốt ({2, 4} là L₂ ∖ L₁, {1, 2, 4, 7} là hiệu đối xứng); một lần chạy cho cả ba phép toán; có mũi tên tới "khối 4".

Đề xuất:
1. **Nói rõ nghĩa truy vấn hiệu.** Tiêu đề trang là "và", nhưng câu hỏi lại hỏi ∖. Thêm dòng: "∖ ứng với truy vấn: Comp. Sci. **và không** lương ≥ 90 000, tức là Comp. Sci. lương dưới 90 000." Như vậy đáp án {1, 7} có nghĩa: Srinivasan và Katz.
2. **Vẽ con trỏ.** Mỗi lượt bấm vẽ một tam giác "i" trên ô L₁ và một tam giác "j" dưới ô L₂ đang so. Ô đã vượt qua chuyển xám ngay trong lượt bấm đó. Nhãn "đã vượt qua" hiện đang nổi lơ lửng, khó biết chỉ vào ô nào.
3. **Bảng trạng thái hiện dần** thay cột chữ bên phải:

   | # | i | j | so | ∩ | ∖ | ∪ |
   |---|---|---|---|---|---|---|
   | 1 | 1 | 2 | < | | 1 | 1 |
   | 2 | 7 | 2 | > | | | 2 |
   | 3 | 7 | 4 | > | | | 4 |
   | 4 | 7 | 11 | < | | 7 | 7 |
   | 5 | 11 | 11 | = | 11 | | 11 |

   Như vậy dải ∪ có nội dung cụ thể, không chỉ ghi "cả ba vùng".
4. **Nối với chi phí.** Dòng cuối ghi "5 = 3 + 3 − 1: ví dụ này là trường hợp xấu nhất (hai danh sách xen kẽ tới phần tử cuối)". Thêm một lượt bấm phụ cho trường hợp tốt nhất: TRỘN([1, 7, 11], [1, 7, 11], ∩) chỉ cần 3 phép so.

### lec12-s04-04 — cài đặt
- **Vấn đề:** chỉ có từ khóa. "DemSoSanh" không biết là lớp, biến hay hàm. "tron từ 0" có hai từ đặt sai chỗ.
- **Đề xuất:** đặt đoạn mã Python khoảng 15 dòng bên trái, bảng lưu ý bên phải, mỗi dòng của bảng chỉ vào dòng mã tương ứng:
  - chỉ số từ 0 → điều kiện lặp `i < len(L1)`, không phải `≤`;
  - một vòng lặp có hai phép so trong mã (`==` rồi `<`) nhưng chỉ tính **một** phép so ba ngả. Đây là lý do cần bộ đếm riêng để khớp số 5 ở s04-03;
  - phần còn lại `L1[i:]` chỉ áp dụng cho ∪ và ∖;
  - phép ∖ không đối xứng, thứ tự đối số quan trọng;
  - kiểm đầu vào tăng nghiêm ngặt (`all(a < b for a, b in zip(L, L[1:]))`), nối với bài tập phần tử trùng ở s04-06.

### lec12-s04-05 — tính đúng và chi phí
**Bất biến:** viết đủ ba bước, tách lượt bấm.
- *Khởi tạo:* i = j = 1, chưa xuất gì, không có số nào nhỏ hơn min.
- *Duy trì:* trước mỗi vòng, (a) mọi số < m = min(L₁[i], L₂[j]) đã xét xong, (b) đã xuất đúng các số < m thuộc L₁ ⊙ L₂. Trường hợp "nhỏ hơn" cần ghi đủ lý do: "L₂[j..] > L₁[i] vì L₂ tăng; L₂[..j−1] < L₁[i] vì đã bị vượt qua."
- *Kết thúc:* một danh sách hết; phần còn lại của danh sách kia không có ở bên đã hết.

**Hình số phép so ("lưới đường đi"):**
- Trục ngang là L₁, trục dọc là L₂. Mỗi phép so là một bước: sang phải (i tiến), lên trên (j tiến) hoặc chéo (bằng nhau). Đường đi dừng khi chạm một mép lưới.
- Vẽ đường của ví dụ: phải, lên, lên, phải, chéo, tổng 5 bước.
- Vẽ đường xấu nhất: bậc thang dài \|L₁\| + \|L₂\| − 1, trừ 1 vì bước cuối đưa một danh sách tới mép.
- Vẽ đường tốt nhất: min(\|L₁\|, \|L₂\|) bước, xảy ra khi toàn chéo, hoặc khi danh sách ngắn nằm trọn bên trái danh sách dài.
- Hình này trả lời câu hỏi tự kiểm tra ở s06-04 ("3 + 3 định danh: so ít nhất, nhiều nhất?").

**Trung bình (tùy chọn):** hai danh sách rời nhau, xen ngẫu nhiên, độ dài n và m: kỳ vọng số phép so là n + m − n/(m+1) − m/(n+1). Với n = m = 3: 6 − 0,75 − 0,75 = 4,5.

**Công thức thời gian:**
- Định nghĩa: "b₁, b₂: số khối của mỗi danh sách định danh; mỗi danh sách nằm liền nên định vị một lần."
- Viết đủ: 2t_S + (b₁ + b₂)t_T + (số khối của R)(t_S + t_T), cộng thêm chi phí XẾP nếu cần.
- Số liệu: 8,2 + 4,1 = 12,3 ms, so với lọc sau 16,4 ms, khớp với hai thanh thời gian ở trang ví dụ đề xuất.

**Bộ nhớ:** thêm dòng "mỗi danh sách chỉ cần một khối đệm cộng một khối ra, nên danh sách lớn hơn bộ nhớ vẫn trộn được". Đây đúng là chủ đề "ngoài bộ nhớ" của bài.

### Trang mới — cải tiến (vòng rút gọn)
- **Danh sách lệch:** khi \|S\| ≪ \|L\|, tìm nhị phân từng phần tử của S trong L (dùng lại công cụ của mạch 2), mỗi lần chỉ tìm trong phần còn lại của L.
  - Mã giả 4 dòng: GIAO-LỆCH(S, L) với mỗi u ∈ S: nếu TÌM-NHỊ-PHÂN(L[lo..], u) thấy thì xuất u, rồi dời lo.
  - Chi phí: \|S\|·(⌊log₂\|L\|⌋ + 1). Ví dụ \|S\| = 3, \|L\| = 5 000: 3 · 13 = 39 phép so, so với tới 5 002 của TRỘN.
- **Nhiều điều kiện:** giao từ danh sách ngắn nhất, vì kết quả trung gian chỉ nhỏ đi.
- **Mũi tên sang mạch 5:** "Danh sách dài cả hai phía (5 000 + 5 000) thì sao? → bitmap: 313 phép AND."

### lec12-s04-06 — bài tập
- Đổi tiêu đề thành "Bài tập: giả thiết của TRỘN và phép chọn có phủ định".
- Câu phần tử trùng: thêm gợi ý "chạy tay, đếm số lần 2 xuất hiện trong kết quả; bất biến ở s04-05 hỏng ở bước nào?". Đáp án mong đợi: 2 bị xuất hai lần, kết quả không còn tăng nghiêm ngặt.
- Bài 12.16: thêm dòng nối với dòng "phủ định" ở s04-01: "¬φ = E ∖ L(φ); với khoảng: ¬(A < v) = (A ≥ v), dùng TÌM-KHOẢNG của mạch 2."

## Đề xuất thứ tự trang của mạch

1. s04-00: mở mạch, phụ đề nêu bài toán.
2. **Mới:** ví dụ và vai trò (lưới 12 ô, hai thanh 16,4 / 12,3 ms, ứng dụng).
3. s04-01: tính chất có cột hệ quả và lập luận "giao ⊆ L₁".
4. **Mới:** ý tưởng (trục định danh, vạch quét).
5. s04-02: TRỘN, cộng CHỌN-HỘI và LỌC-SAU.
6. s04-03: chạy tay có con trỏ và bảng trạng thái.
7. s04-04: cài đặt có đoạn mã.
8. s04-05: bất biến đủ ba bước, lưới đường đi, chi phí đầy đủ, bộ nhớ.
9. **Mới:** cải tiến (danh sách lệch, nhiều danh sách → bitmap ở mạch 5).
10. s04-06: bài tập.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

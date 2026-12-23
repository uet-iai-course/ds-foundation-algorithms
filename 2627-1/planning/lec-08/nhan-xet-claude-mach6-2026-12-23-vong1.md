# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 7 trang (lec08-s06-00, lec08-s06-01, lec08-s06-02, lec08-s06-03, lec08-s06-04, lec08-s06-05, lec08-s06-06).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 4,5; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/6

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec08-s06-00, lec08-s06-01, lec08-s06-02, lec08-s06-03, lec08-s06-04, lec08-s06-05, lec08-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 6, Tổng kết (lec08-s06-00 … lec08-s06-06)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên đã học mạch 1–5 và chỉ đọc 7 trang này.*

### 1. Ý đồ của phần này

Bài 08 có hai bài toán trên dòng dữ liệu chỉ đọc được một lần: đo tỷ lệ lặp truy vấn (bài toán lấy mẫu) và lọc thư theo danh sách địa chỉ (bài toán thành viên). Dữ liệu lớn hơn bộ nhớ từ 20 lần trở lên, nên phải chọn chỉ giữ một phần. Câu hỏi quyết định giữ gì: giữ trọn từng khóa, giữ từng bộ, hay chỉ giữ bit. Mỗi lựa chọn chỉ đúng khi giữ được các giả thiết của nó (lec08-s06-00, s06-01). Phần này đi từ vấn đề trung tâm (s06-01) sang hai bảng tổng kết (s06-02 cho lấy mẫu, s06-03 cho Bloom), áp dụng vào ba yêu cầu mới (s06-04), rồi đến câu hỏi tự kiểm tra và tài liệu (s06-05, s06-06).

- **Kể lại được:** vấn đề và hướng đi.
- **Chưa kể lại được:**
  - s06-00 hứa có "khuôn ba thủ tục" (khởi tạo, cập nhật, trả lời), nhưng không trang nào của mạch trình bày lại nội dung này.
  - s06-00 nói có ba loại trạng thái ("trọn khóa, từng bộ hay chỉ bit"), nhưng hình ở s06-01 chỉ có hai cột. Vị trí của hồ chứa trong "vấn đề trung tâm": **không rút ra được từ trang chiếu (lec08-s06-01)**.

### 2. Từng phương pháp

**Lấy mẫu từng bộ** (s06-02, dòng đầu)
- *Ý tưởng:* giữ mỗi bộ độc lập với xác suất η.
- *Từng bước:* mỗi bộ đến thì tung đồng xu, ngửa thì giữ.
- *Vì sao sai:* trang chỉ ghi "lệch: An 1/29 thay 1/2". Vì sao lệch (cặp "đồ thị" bị tách nên trông như gõ một lần) và con số 1/29 từ đâu ra: **không rút ra được từ trang chiếu (lec08-s06-02)**.

**LẤY-MẪU-THEO-KHÓA**
- *Ý tưởng:* quyết định theo khóa chứ không theo bộ.
- *Từng bước:* trích khóa, băm khóa, nếu giá trị băm nhỏ hơn a thì ghi bộ vào mẫu.
- *Vì sao giải được:* hàm băm cố định nên mọi bộ của cùng một khóa nhận cùng một kết quả; mẫu chứa trọn khóa nên đo đúng tỷ lệ lặp của những người có mặt. Ý này suy được từ hai ô "h cố định" và "trọn khóa".
- *Khác cách trước:* xét khóa, không xét bộ.
- *Giới hạn:* cỡ mẫu tăng theo r. Trang có gạch chân "cỡ tăng theo r", nhưng không ghi kho bị vượt khi nào.

**LẤY-MẪU-NGƯỠNG-GIẢM**
- *Ý tưởng:* hạ ngưỡng khi mẫu vượt kho.
- *Từng bước:* giữ bộ nếu giá trị băm không vượt τ. Nếu mẫu vượt G thì bỏ mọi bộ có giá trị băm lớn nhất và hạ τ xuống ngay dưới giá trị đó.
- *Vì sao vẫn trọn khóa:* vì bỏ theo giá trị băm. Ý này suy được.
- *Khác cách trước:* cỡ mẫu bị chặn bởi G.
- *Chưa kể lại được:*
  - Vì sao "khóa nhiều bộ dễ bị bỏ": **không rút ra được từ trang chiếu (lec08-s06-02)**, vì thiếu hình ảnh "khóa lớn đẩy mẫu vượt kho" của s03-07.
  - Vì sao chi phí là O(log G) (cần chỉ mục có thứ tự, và đây là chi phí khấu hao): **không rút ra được (lec08-s06-02)**.
  - Ô "Giả thiết không được bỏ" của dòng này để trống, nên sinh viên không biết là "không có giả thiết" hay "như dòng trên".

**HỒ-CHỨA**
- *Ý tưởng:* một số rút ngẫu nhiên vừa quyết định có nhận bộ mới không, vừa quyết định thay ô nào.
- *Từng bước:* s bộ đầu nạp thẳng vào hồ. Từ bộ thứ s+1, rút j đều trong 1…r; nếu j ≤ s thì thay ô j. Cách ghi "rút j ≤ r, j ≤ s" dễ đọc nhầm thành hai điều kiện.
- *Vì sao mỗi bộ có mặt với xác suất s/r:* **không rút ra được (lec08-s06-02)**.
- *Khác ngưỡng giảm:* j rút mới, không băm từ khóa, nên không trọn khóa. Ý này đọc được.

**XÂY-BLOOM / KIỂM-TRA-BLOOM** (s06-03)
- *Ý tưởng:* mỗi khóa bật k bit; khóa hỏi có cả k bit đều là 1 thì cho qua.
- *Không âm giả:* vì bit không bao giờ bị xóa. Ý này suy được từ ô "không xóa bit".
- *Vì sao có dương giả:* các bit 1 do khóa khác bật. Trang không nói thẳng, nhưng suy được một phần.
- *Chỗ rối:* ô "Bảo đảm: p(k) ≤ p_FP" là một **cận dưới**, sinh viên dễ hiểu nhầm thành lời bảo đảm. Chỗ này rối ngay trên trang lec08-s06-03.

**CHỌN-K**
- *Ý tưởng:* chỉ cần so hai số nguyên kề k*.
- *Vì sao đủ:* vì p giảm rồi tăng. Ý này đọc được.
- *Vì sao p giảm rồi tăng:* chỉ đoán được từ hai chú thích "(1) mật độ bit 1" và "(2) số bit thử". Sinh viên cần trang ghi thêm: thêm hàm băm thì thêm một bit phải thử, nhưng mảng cũng đầy hơn.

**ĐỊNH-CỠ-BLOOM**
- *Từng bước:* làm tròn β* lên, chọn k, kiểm lại.
- *Kiểm lại trượt thì làm gì* (tăng β thêm 1): **không rút ra được (lec08-s06-03)**.
- *Ô "p_FP: cận trên":* không đọc được ý nghĩa (lec08-s06-03).

### 3. Từng công thức chính

**𝔼 = ηr, 𝔼 = ar/b** (s06-02)
- r là số bộ đã đọc; η hoặc a/b là xác suất giữ mỗi bộ hay mỗi khóa.
- Kết quả là cỡ mẫu kỳ vọng. Kể lại được.
- Ký hiệu "𝔼 = ηr · O(1)" xuống dòng ngay sau dấu "·", nên dễ đọc thành phép nhân.

**s/r** (s06-02): xác suất có mặt của mỗi bộ. Đọc được ý nghĩa, không đọc được lý do.

**p(k) = (1 − e^{−k/β})^k** (s06-03)
- (1) là mật độ bit 1, (2) là số bit thử. Lũy thừa nghĩa là cả k bit thử đều trúng bit 1. Kể lại được.
- Vì sao mật độ bit 1 có dạng 1 − e^{−k/β} (k·m phi tiêu ném vào n bit, mỗi khóa β bit): **không rút ra được (lec08-s06-03)**.
- Quan hệ giữa p(k) và p_FP thật (p(k) là cận dưới, cận trên cộng thêm k/(2√n)): **không rút ra được (lec08-s06-03)**.

**k* = β ln 2: (1) = 1/2**: tại k*, nửa mảng là bit 1. Kể lại được.

**β\* = ln(1/p₀)/(ln 2)²**
- Không có chú thích thành phần. Hai ý sau: **không rút ra được từ trang chiếu (lec08-s06-03)**:
  - log₂(1/p₀) là số bit phải thử, mỗi bit lọt với xác suất 1/2;
  - 1/ln 2 là số bit mảng cần cho mỗi bit thử.
- Mạch 5 (s05-04) có chú thích hai thành phần này; trang tổng kết bỏ mất.

**Các phép tính ở s06-04**
- Làm theo từng bước được, các số đều đúng (ln 20/(ln 2)² ≈ 6,24; p(4) ≈ 0,0359; p(5) ≈ 0,0347).
- Thiếu bước kiểm cận trên mà chính s06-03 đòi ("p_FP: cận trên").

**Con số 21 600 ở s06-01**
- 21 600 = 10⁶ × p(6) ≈ 10⁶ × 0,0216, và 10⁶ thư lạ đo trong khoảng thời gian nào: **không rút ra được (lec08-s06-01)**. Con số 10⁶ chưa xuất hiện ở mạch nào trước.
- "3·10⁹ bộ" thiếu đơn vị thời gian ("mỗi tháng", theo s03-01). Vì vậy "1/30 số người" chỉ đúng tại cuối tháng đầu, mà trang không nói.

**Tóm lại:** sinh viên kể lại được *cái gì* (mỗi thuật toán làm gì, bảo đảm gì). Họ **không** kể lại được *vì sao* ở bốn chỗ: vì sao lấy mẫu từng bộ lệch, vì sao mỗi bộ có mặt trong hồ với xác suất s/r, vì sao khóa nhiều bộ dễ bị bỏ, và β* gồm những gì. Đây là những chỗ cần sửa trước.

---

## Nhận xét theo trang

| Trang | Điểm được | Vấn đề |
|---|---|---|
| lec08-s06-00 | Câu dẫn "câu hỏi quyết định phải giữ gì" gom được cả bài. | Từ khóa "khuôn ba thủ tục" không được trang nào trong mạch giữ lời. |
| lec08-s06-01 | Gọi lại đúng "vấn đề trung tâm" của s01-05; đặt hai bài toán cạnh nhau. | (a) Hình không theo tỷ lệ. "Mẫu" và "mảng" là hai ô dọc nhỏ như cục pin, không thấy được 1/30 hay 1/20. Các chấm tròn (đặc, đứt nét, viền) không mã hóa gì: 10⁶ và 21 600 chênh nhau khoảng 46 lần nhưng hai chấm cùng cỡ. (b) Thiếu cột "từng bộ / hồ chứa". (c) Cột trái không có "giá phải trả" (khóa nhiều bộ dễ bị bỏ), trong khi cột phải có (21 600 lần tra đĩa), nên hai cột không đối xứng. (d) 21 600, 10⁶ và 3·10⁹ không có nguồn hoặc đơn vị. (e) Nửa trang bỏ trắng. |
| lec08-s06-02 | Bảng đi đúng chuỗi "vấn đề → cải tiến": từng bộ → theo khóa → ngưỡng giảm → hồ chứa. Có cột "Giả thiết không được bỏ", rất có giá trị. | (a) Mã hóa hình không có chú giải: khung liền, khung đứt nét, gạch cam dưới "cỡ tăng theo r" và "vượt G", vạch đậm trước HỒ-CHỨA. Sinh viên không biết gạch cam nghĩa là "vấn đề dòng trên → cách sửa dòng dưới". (b) Cột "Trạng thái" trộn cỡ mẫu với thời gian mỗi bộ, lại xuống dòng sau "·". (c) Ô giả thiết của ngưỡng giảm để trống; thiếu "chỉ mục có thứ tự" và chữ "khấu hao". (d) Ký hiệu mới c_max, trong khi mạch 3 dùng c. (e) Không có cột bất biến, không có trường hợp xấu nhất (theo khóa: r bộ). (f) Không có hình thu nhỏ nào nhắc lại hình đã dạy. |
| lec08-s06-03 | Công thức p(k) có chú thích (1), (2). Câu "k* = β ln 2: (1) = 1/2" nối hai ý rất gọn. | (a) "Bảo đảm: p(k) ≤ p_FP" là cận dưới mà đặt trong cột bảo đảm, dễ gây hiểu nhầm. (b) "Phi tiêu" nằm chung ô với "không xóa bit", trộn giả thiết của tính đúng với giả thiết của phép đếm dương giả. (c) Cột "Chi phí" chứa ví dụ ("β = 8: k = 6", "p₀ = 0,01: 10 bit, k = 7") thay cho chi phí. (d) ĐỊNH-CỠ không ghi "trượt thì β ← β + 1". "p_FP: cận trên" khó hiểu. (e) β* không có chú thích thành phần. (f) Khung xanh quanh ô CHỌN-K và gạch cam dưới "làm tròn lên" không được giải thích. |
| lec08-s06-04 | Trang tốt nhất của mạch: buộc sinh viên đi từ yêu cầu đến khóa, cấu trúc và tham số. Có lượt bấm, số đúng. | (a) Dòng 1 và 2 chỉ đưa đáp án, không nói vì sao không chọn cách khác (vì sao không dùng hồ chứa cho số người mỗi truy vấn; vì sao không lấy mẫu theo khóa cho trung vị). (b) Dòng 3 thiếu bước kiểm cận trên: p_FP ≤ 0,0347 + 5/(2√(7·10⁶)) ≈ 0,0356 ≤ 0,05. (c) Dòng 1 có "truy vấn nhiều người dễ bị bỏ" nhưng không nói hệ quả cho ước lượng. |
| lec08-s06-05 | Câu 1 và câu 2 chạm đúng hai tính chất cốt lõi. | (a) Không có lời giải theo lượt bấm, trong khi các trang bài tập khác của bài đều có. (b) Câu 3 (bất biến của GIÁ-TRỊ-LỚN-NHẤT) đã được viết nguyên văn ở s01-09 nên kiểm tra rất ít. Không câu nào hỏi về ngưỡng giảm hay định cỡ Bloom, hai chỗ yếu nhất ở phần kể lại. |
| lec08-s06-06 | Đủ thông tin. Ứng dụng chỉ xuất hiện dưới dạng tài liệu, không nhắc lại, đúng quy tắc. | Không có. |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 6 là mạch tổng kết, không giới thiệu thuật toán mới, nên không phải đi lại đủ vòng. Nhưng bảng tổng kết nên phản chiếu đủ các tầng của vòng: bài toán, ý tưởng, mã giả, tính chất, đánh giá, cải tiến. Các chỗ lệch:

1. **Thiếu tầng "đánh giá: bất biến và cách giữ"** (lec08-s06-02, s06-03). Mỗi thuật toán chính đều đã có trang tính đúng với bất biến (s02-10, s03-05, s04-08, s05-07), nhưng bảng tổng kết không có cột này.
2. **Thiếu tốt nhất / xấu nhất / trung bình** (lec08-s06-02, s06-03):
   - Theo khóa: chỉ có kỳ vọng ar/b, thiếu trường hợp xấu nhất r (s02-11).
   - Ngưỡng giảm: không ghi O(log G) là chi phí khấu hao.
   - Hồ chứa: thiếu số lần ghi kỳ vọng s(1 + ln(r/s)).
   - Bloom: thiếu "loại ở lượt i" so với "cho qua tốn đủ k phép" (s04-07), và chi phí xây km.
3. **Ý tưởng và tính chất bị thay bằng kết luận trần** (lec08-s06-02). "Lệch 1/29", "s/r mỗi bộ" và "khóa nhiều bộ dễ bị bỏ" được nêu như sự kiện, không kèm một dòng lý do. Phần kể lại vì thế hỏng.
4. **Chuỗi cải tiến có nhưng ngầm** (lec08-s06-02). Từng bộ → theo khóa → ngưỡng giảm là chuỗi "cải tiến, lặp lại từ ý tưởng", nhưng chỉ được mã hóa bằng gạch cam và khung không có chú giải.
5. **Tính chất đặt sai cột** (lec08-s06-03). "p(k) ≤ p_FP" là tính chất của một xấp xỉ, không phải bảo đảm. Phần đánh giá của ĐỊNH-CỠ (bất biến "mọi β nhỏ hơn đều không đạt", và vì sao vòng lặp dừng) vắng mặt.
6. **Ví dụ không nối lại** (lec08-s06-02, s06-03). Bảng hầu như không gọi lại ví dụ chạy tay đã dạy: ω = 3, năm bộ An/Bình/Chi, hồ hai ô, mảng 11 bit. Trình tự yêu cầu ví dụ đi liền với mã giả, nên tổng kết nên gợi lại đúng các ví dụ đó.
7. **Bài tập cuối mạch thiếu lời giải** (lec08-s06-05), lệch với khuôn "Câu hỏi … ⟨bấm⟩ Lời giải" mà cả bài đang dùng.
8. **Lời hứa ở trang mở mạch không được giữ** (lec08-s06-00): "khuôn ba thủ tục".
9. **Những chỗ tuân thủ:** ứng dụng không bị nhắc lại (chỉ có tài liệu ở s06-06); không có mã nguồn trên trang chiếu; thuật toán phụ (hồ chứa) và cải tiến (CHỌN-K, ĐỊNH-CỠ) chỉ chiếm một dòng bảng, hợp với vòng rút gọn.

---

## Trần 72 trang (NT-DSFA-16)

Đếm phần giảng (mạch 1–6): 15 + 13 + 15 + 13 + 9 + 7 = **72 trang, đúng bằng trần**. Mạch 7 (11 trang) là bài tập trên lớp. Vì vậy mọi đề xuất dưới đây **không thêm trang**: hoặc làm lại trong trang cũ, hoặc nói rõ trang nào được gộp. Số trang của mạch 6 giữ nguyên là 7.

---

## Đề xuất

### Ưu tiên 1: sửa những chỗ sinh viên không kể lại được

**lec08-s06-02: bảng có "vì sao" và nhắc lại hình đã dạy.** Làm lại trong trang cũ.

- **Thêm cột đầu "Hình nhớ"**, mỗi dòng một hình thu nhỏ khoảng 1,5 cm, cắt từ hình đã dạy:
  - *Từng bộ:* cây giữ/bỏ hai tầng của s02-01, chỉ giữ hai lá "một lần" tô nền, nhãn "18/100 trông không lặp".
  - *Theo khóa:* mười ô thùng của s02-06, ngoặc a = 5, nhãn "cùng khóa, cùng thùng".
  - *Ngưỡng giảm:* trục thùng với vạch τ dời trái và cột bị gạch chéo (s03-02), nhãn "bỏ trọn giá trị băm lớn nhất".
  - *Hồ chứa:* năm ô j của s03-09, hai ô tô màu "nhận 2/5", nhãn "j không nhìn hồ".
- **Đổi cột "Bảo đảm, giới hạn" thành "Bảo đảm, vì sao"**, mỗi ô một mệnh đề lý do:
  - từng bộ: "cặp bị tách (18/100) lấn cặp giữ đủ (1/100), nên 1/29 thay 1/2";
  - theo khóa: "h cố định: cùng khóa cùng kết quả so; mỗi khóa a/b";
  - ngưỡng giảm: "khóa nhiều bộ làm mẫu vượt G, và có thể chính nó mang giá trị băm lớn nhất nên bị bỏ";
  - hồ chứa: "mỗi lượt, một bộ đang có mặt ở lại với xác suất 1 − 1/(r+1), nên s/r".
- **Tách cột "Trạng thái" thành "Cỡ mẫu" và "Thời gian mỗi bộ".** Ghi "O(log G) khấu hao" và thêm "xấu nhất r" cho theo khóa.
- **Điền ô giả thiết của ngưỡng giảm:** "h cố định, đều; chỉ mục có thứ tự".
- **Thay gạch cam và khung bằng mũi tên lề trái có nhãn**, hiện theo lượt bấm, mỗi lượt một dòng:
  - "lệch vì tách cặp → quyết định theo khóa";
  - "cỡ tăng theo r → hạ ngưỡng";
  - "câu hỏi theo bộ → rút j".

  Như vậy chuỗi cải tiến hiện lên rõ ràng.
- **Đổi c_max thành c** cho thống nhất với mạch 3. Viết "rút j đều trong {1,…,r}; j ≤ s thì thay W[j]".

**lec08-s06-03: tách tính đúng khỏi tỷ lệ dương giả, chú thích β\*.** Làm lại trong trang cũ.

- **Hai cột giả thiết:**
  - "Cho tính đúng (không âm giả)": không xóa bit, cùng hᵢ và cùng mảng, hàm tất định, xây xong trước khi hỏi;
  - "Cho số dương giả": phi tiêu.
- **Cột "Bảo đảm" của XÂY/KIỂM-TRA** ghi: "không âm giả; dương giả ≈ p(k), kẹp giữa p(k) và p(k) + k/(2√n)".
- **Dòng ĐỊNH-CỠ:**
  - Việc: "làm tròn lên → chọn k → kiểm; trượt thì β ← β + 1";
  - Bảo đảm: "β nguyên nhỏ nhất đạt; kiểm cả cận trên của p_FP".
- **Đổi cột "Chi phí" thành "Chi phí · ví dụ"** và tách rõ hai phần:
  - xây: km phép băm; hỏi: tối đa k phép băm, gặp bit 0 thì dừng; CHỌN-K và mỗi vòng ĐỊNH-CỠ: O(1);
  - ví dụ: β = 8 thì k = 6; p₀ = 0,01 thì β = 10, k = 7.
- **Thêm chú thích dưới β\***, như ở s05-04: ngoặc (3) dưới log₂(1/p₀) "số bit thử, mỗi bit lọt 1/2", ngoặc (4) dưới 1/ln 2 "bit mảng cho mỗi bit thử". Viết lại thành β* = log₂(1/p₀) · (1/ln 2), rồi mới đến dạng ln(1/p₀)/(ln 2)².
- **Thêm chú thích cho (1):** "1 − e^{−k/β}: tỷ lệ bit bị trúng sau k·m phi tiêu vào n = βm bit".
- **Hình nhỏ bên phải công thức:** đường cong chữ U của p(k) với β = 8 (lấy từ s05-01). Chấm tô tại k = 6, vạch đứng k* ≈ 5,5. Dưới trục là một mảng 16 ô với 8 ô tô, nhãn "nửa mảng là 1". Một hình đủ để sinh viên kể lại "thêm bit thử thì p giảm, mảng đầy thêm thì p tăng".

**lec08-s06-01: hình theo tỷ lệ, ba cột, có giá phải trả.** Làm lại trong trang cũ, dùng phần trắng ở nửa dưới.

- **Ba cột** khớp với câu ở s06-00:
  - *Trọn khóa* (tỷ lệ lặp, ngưỡng giảm);
  - *Từng bộ* (trung vị, hồ chứa);
  - *Chỉ bit* (lọc thư, Bloom).
- **Mỗi cột có ba tầng:**
  1. **Dữ liệu và trạng thái.** Hai thanh ngang trên thang log, hoặc hai thanh thẳng có ký hiệu ngắt trục, kèm nhãn tỷ số:
     - trọn khóa: "3·10⁹ bộ mỗi tháng" và "G = 10⁸", nhãn "÷30";
     - từng bộ: "r bộ" và "s ô";
     - chỉ bit: "20 GB" và "1 GB", nhãn "÷20".
  2. **Đổi lại được gì:**
     - trọn khóa: "ai có mặt đo đúng";
     - từng bộ: "mỗi bộ có mặt với s/r";
     - chỉ bit: "không loại nhầm".
  3. **Giá phải trả**, tô cùng màu đỏ sẫm ở cả ba cột:
     - trọn khóa: "khóa nhiều bộ dễ bị bỏ";
     - từng bộ: "không trọn khóa";
     - chỉ bit: "10⁶ thư lạ × p(6) ≈ 0,0216 → 21 600 lần tra đĩa". Thay hai chấm tròn bằng hai thanh có độ dài tỷ lệ, hoặc một ô 1 000 chấm trong đó tô 22 chấm.
- **Ghi rõ** "1/30 số người: xấp xỉ, sau tháng đầu" và nguồn của 10⁶ (ví dụ: "10⁶ thư lạ mỗi ngày").

### Ưu tiên 2: biến s06-04 thành cây quyết định (không thêm trang)

**lec08-s06-04: một cây quyết định, ba yêu cầu là ba đường đi.**

- **Bên trái là cây:**
  - Gốc: "Câu hỏi về đơn vị nào?"
  - Nhánh "khóa": tiếp "Kho cố định?"; *không* → LẤY-MẪU-THEO-KHÓA; *có* → NGƯỠNG-GIẢM.
  - Nhánh "bộ" → HỒ-CHỨA.
  - Nhánh "thuộc tập S?" → BLOOM → ĐỊNH-CỠ (làm tròn lên → CHỌN-K → kiểm lại → trượt thì β + 1).
- **Bên phải là bảng ba yêu cầu như hiện nay.** Mỗi lượt bấm tô một đường đi trên cây, đồng thời hiện lời giải.
- **Thêm cột "Vì sao không":**
  - yêu cầu 1: "hồ chứa tách bộ của một truy vấn";
  - yêu cầu 2: "mẫu theo khóa nghiêng về người gõ nhiều; câu hỏi tính trên bộ".
- **Dòng 3** thêm lượt bấm thứ 6: "cận trên: 0,0347 + 5/(2√(7·10⁶)) ≈ 0,0356 ≤ 0,05: đạt". Khớp với yêu cầu "p_FP: cận trên" của s06-03.
- Nếu trang chật, rút "lời giải" của dòng 3 về ba dòng như hiện nay. Cây chiếm khoảng 40% bề ngang.

Cây này giữ được lời hứa "câu hỏi quyết định phải giữ gì" ở s06-00 bằng hình, và là công cụ sinh viên mang theo sang mạch 7.

### Ưu tiên 3: câu hỏi tự kiểm tra có lời giải

**lec08-s06-05.** Giữ ba câu, mỗi câu có lời giải hiện theo lượt bấm, kèm tên kết quả đã dùng:

1. **Câu 1 (giữ):** "Cho qua: chưa chắc thuộc S, phải tra đĩa. Loại: chắc chắn không thuộc S (Định lý 08.25)."
2. **Câu 2 (giữ):** "Hồ chứa chọn theo bộ: An có 10 bộ thì Pr[U = 10] ≈ 6,6·10⁻¹¹ (Bài tập 08.4), nên không trọn khóa."
3. **Câu 3 (thay câu bất biến GIÁ-TRỊ-LỚN-NHẤT):** "Vì sao HẠ-NGƯỠNG bỏ mọi bộ có giá trị băm c, chứ không bỏ một bộ?" Lời giải: "Bỏ một bộ thì khóa bị cắt, mất trọn khóa; bất biến W = {h ≤ τ} cần khoảng (c, τ] trống (s03-05)."

Câu này kiểm đúng chỗ yếu nhất ở phần kể lại. Bất biến của GIÁ-TRỊ-LỚN-NHẤT có thể chuyển thành một dòng ở cột "Bất biến" của s06-02, nếu thêm dòng "khuôn" vào đầu bảng.

### Ưu tiên 4: giữ lời hứa "khuôn ba thủ tục"

Có hai cách, chọn một:

- **Cách 1:** ở s06-02 và s06-03, đặt nhóm tiêu đề phía trên các cột "Khởi tạo · Cập nhật · Trả lời" (ví dụ: W ← ∅, τ ← b − 1 | so ngưỡng, hạ ngưỡng | tính trên W). Mọi thuật toán sẽ được đọc theo cùng khuôn của s01-08.
- **Cách 2:** bỏ "khuôn ba thủ tục" khỏi dòng từ khóa ở s06-00.

Cách 1 tốt hơn vì nối mạch 6 về mạch 1.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 7 |

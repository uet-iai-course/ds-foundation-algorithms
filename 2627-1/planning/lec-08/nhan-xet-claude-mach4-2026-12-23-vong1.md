# Nhận xét của Claude CLI (thay Codex): mạch 4 "Lọc thành viên: bộ lọc Bloom", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec08-s04-00, lec08-s04-01, lec08-s04-02, lec08-s04-03, lec08-s04-04, lec08-s04-05, lec08-s04-06, lec08-s04-07, lec08-s04-08, lec08-s04-09, lec08-s04-10, lec08-s04-11, lec08-s04-12).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Lọc thành viên: bộ lọc Bloom" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/4

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec08-s04-00, lec08-s04-01, lec08-s04-02, lec08-s04-03, lec08-s04-04, lec08-s04-05, lec08-s04-06, lec08-s04-07, lec08-s04-08, lec08-s04-09, lec08-s04-10, lec08-s04-11, lec08-s04-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 4 — Lọc thành viên: bộ lọc Bloom (lec08-s04-00 … lec08-s04-12)

Mạch 4 có trình tự tốt. Mạch mở bằng lập luận đếm cho thấy 8 bit cho mỗi địa chỉ thì không thể lưu đúng tập S. Sau đó đến định nghĩa, mã giả và hai ví dụ chạy tay trên cùng mảng 11 bit, rồi chứng minh không âm giả và ba mức của xác suất dương giả. Ví dụ 11 bit được dùng xuyên suốt, nên hình và số liệu khớp nhau. Có bốn chỗ hổng chính:

- Mặt trang không giải thích vì sao dùng **nhiều** hàm băm.
- Trang phân tích xác suất dày ý nhưng thiếu lời giải thích cho hình.
- Chi phí nằm lẫn trong trang cài đặt, và chưa nêu trường hợp trung bình.
- Mạch không có bước cải tiến nào, dù bài tập cuối mạch đã cho thấy chỗ yếu "không xóa được".

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Cần lọc thư theo danh sách cho phép S gồm 10⁹ địa chỉ, nhưng chỉ có 1 GB, tức 8 bit cho mỗi địa chỉ. Số danh sách S có thể có lớn hơn số trạng thái của 1 GB, nên hai danh sách khác nhau buộc phải dùng chung một trạng thái, và bộ lọc nào cũng có lúc trả lời sai. Vì vậy ta chọn phía được phép sai: không bao giờ loại nhầm thư hợp lệ (âm giả), còn cho qua nhầm (dương giả) thì chấp nhận, vì chỉ tốn một lần tra đĩa. Phần này đi từ "buộc phải sai" → bộ lọc Bloom (định nghĩa, mã giả, ví dụ xây và kiểm tra) → chứng minh không âm giả → ước lượng tỷ lệ dương giả → bài tập cho thấy xóa bit thì hỏng.

- **Không rút ra được từ trang chiếu (lec08-s04-01):** con số 2^{1,3·10¹¹} từ đâu ra, và nó nghĩa là gì theo đơn vị "bit mỗi địa chỉ". Trang không nói rằng muốn lưu đúng S thì cần khoảng 131 bit cho mỗi địa chỉ, trong khi ta chỉ có 8.
- **Không rút ra được từ trang chiếu (lec08-s04-00, lec08-s04-03):** từ khóa "nhiều hàm băm" có trên trang tiêu đề, nhưng không trang nào nói **vì sao** dùng nhiều hàm băm lại tốt hơn một.

### 2. Các phương pháp và thuật toán

**(a) Bộ lọc Bloom — xây mảng (XÂY-BLOOM)**
- *Ý tưởng một câu:* mỗi khóa hợp lệ để lại dấu vết là k bit bật lên trong một mảng bit chung.
- *Từng bước:* bắt đầu với mảng toàn 0. Với mỗi địa chỉ trong danh sách, tính k vị trí bằng k hàm băm và bật các bit đó lên 1. Bit đã là 1 thì vẫn là 1; ở ví dụ lec08-s04-05, bit 7 dùng chung cho 159 và 585.
- *Vì sao giải được vấn đề:* bộ nhớ chỉ là n bit, không phụ thuộc độ dài địa chỉ.
- *Khác cách trước:* mạch 2 và mạch 3 giữ lại bản ghi, còn ở đây chỉ giữ bit. So với lưu nguyên S (160 bit mỗi địa chỉ), cách này tốn ít hơn 20 lần.

**(b) Bộ lọc Bloom — kiểm tra (KIỂM-TRA-BLOOM)**
- *Ý tưởng một câu:* khóa lạ chỉ lọt khi cả k bit của nó đều là 1.
- *Từng bước:* tính k vị trí của địa chỉ hỏi và đọc lần lượt. Gặp một bit 0 thì dừng và loại ngay. Đọc hết mà toàn 1 thì cho qua.
- *Vì sao giải được vấn đề:* địa chỉ hợp lệ đã bật đủ k bit của mình, và bit không bao giờ bị tắt, nên nó luôn được cho qua (không âm giả). Địa chỉ lạ có thể lọt nếu các bit của nó tình cờ đã bị khóa khác bật, như 29 ở lec08-s04-06.
- *Khác cách trước:* trang lec08-s04-03 có nêu trường hợp k = 1 (lọt ≤ 1/8). Nhưng **mặt trang không cho biết vì sao k > 1 tốt hơn**: thêm một bit phải kiểm tra thì khóa lạ khó lọt hơn, đổi lại mảng đầy hơn. Chỉ ở cuối lec08-s04-11 mới có hai con số k = 1: 11,75% và k = 2: 4,9%, và trang không rút ra kết luận nào từ đó. → **không rút ra được từ trang chiếu (lec08-s04-03, lec08-s04-11)**.

**(c) Hàm băm trong ví dụ** (lec08-s04-05): ghép các chữ số nhị phân ở vị trí lẻ thành h₁, ở vị trí chẵn thành h₂, rồi lấy dư cho 11. Với 25, ô phóng to cho đủ thông tin để kể lại. Với 159 và 585, trang chỉ ghi kết quả (7, 0) và (9, 7). Sinh viên phải tự tính 1011₂ = 11 ≡ 0 và 10010₂ = 18 ≡ 7. Bước "lấy dư" không hiện ra trên hình.

**(d) Mô hình phi tiêu** (lec08-s04-09): coi km phép băm như km phi tiêu ném đều và độc lập vào n ô; ô nào trúng thì thành bit 1. Hình 6 phi tiêu trúng 5 ô (trùng ở ô 7) kể lại được. **Không rút ra được từ trang chiếu (lec08-s04-09):** vì sao được thay hàm băm cố định của ví dụ bằng phi tiêu ngẫu nhiên.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| C(N, m) ≳ 2^{1,3·10¹¹} > 2ⁿ (lec08-s04-01) | (1) là số cách chọn danh sách S gồm m địa chỉ trong N địa chỉ có thể; (2) là số nội dung khác nhau của n bit. (1) lớn hơn (2), nên có hai danh sách dùng chung một nội dung bộ nhớ. Với y nằm trong S mà không nằm trong S′, câu trả lời sai cho một trong hai danh sách. | Cách ra 1,3·10¹¹ (≈ m·log₂(N/m)) và ý nghĩa "≈131 bit/địa chỉ" — **lec08-s04-01** |
| k = 1: lọt ≤ 1/8 (lec08-s04-03) | m khóa bật nhiều nhất m bit trên 8m bit, nên tối đa 1/8 mảng là bit 1; khóa lạ băm đều nên lọt ≤ 1/8. | Trang này không nhắc lại n = 8m; phải nhớ từ lec08-s04-01 |
| Bảng chi phí: xây km băm, n + km đọc/ghi; loại ở lượt i: i; cho qua: k (lec08-s04-07) | Xây: mỗi khóa k lần băm; xóa trắng n bit rồi ghi km lần. Kiểm tra dừng ở bit 0 đầu tiên. | Trung bình bao nhiêu phép cho một khóa lạ — **lec08-s04-07** |
| Pr[B[c]=0] = (1−1/n)^{km}, q = 1 − … (lec08-s04-09) | (1) là xác suất một phi tiêu tránh ô c; (2) là số phi tiêu. Ô c còn 0 khi mọi phi tiêu đều tránh nó. q là xác suất ô c thành 1, tức mật độ bit 1 kỳ vọng. | E[X] = n·q không được viết ra; sinh viên phải tự nhận ra 4,79 = 11 × 0,4355 |
| p(k) ≤ q^k ≤ p_FP = E[(X/n)^k] (lec08-s04-10) | (3): với một mảng có X bit 1, mỗi vị trí của khóa lạ trúng bit 1 với xác suất X/n, nên lọt với (X/n)^k; lấy trung bình trên mọi mảng. (2): lọt trên một mảng "có đúng mật độ q". (1): thay (1−1/n)^{km} bằng e^{−km/n} cho gọn. | Hai nhãn "mảng trung bình" và "trung bình mảng" gần như trùng chữ, dễ lẫn. Vì sao chấm rỗng trung bình đúng bằng q², các xác suất 5%, 29%, 47%, 19% từ đâu ra, và vì sao cần dạng mũ (để chỉ phụ thuộc n/m, dùng ở mạch 5) — **lec08-s04-10** |
| Jensen, dạng mũ, Var X ≤ n/4, p_FP ≤ q^k + k/(2√n) (lec08-s04-11) | Hàm (X/n)^k lồi, nên trung bình của nó ≥ giá trị tại trung bình; 1 − 1/n ≤ e^{−1/n}. | Vì sao Var X ≤ n/4, và vì sao từ phương sai suy ra được số hạng k/(2√n) — **lec08-s04-11** |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-13, s01-14, s01-15) | Đúng quy tắc: ứng dụng (Cassandra, RocksDB) chỉ nêu một lần ở mạch 1, mạch 4 không lặp lại. |
| Tính chất bài toán (có chứng minh) | lec08-s04-01, lec08-s04-02 | Đúng chỗ. **Lệch nhỏ:** hai trang này lặp nội dung "loại nhầm mất thư / cho qua nhầm tra đĩa" đã có ở lec08-s04-00, s01-13 và s01-14. Sơ đồ luồng ở lec08-s04-01 gần trùng hình ở s01-13. |
| Ý tưởng | lec08-s04-03 | Có, nhưng **thiếu lý do dùng nhiều hàm băm**. Hình minh họa dùng k = 3 trong khi ví dụ dùng k = 2. |
| Mã giả (hàm con có tên, gọi lại) | lec08-s04-04 | Đạt: các hàm con BĂM-K, ĐẶT-BIT, ĐỌC-BIT đều có tên và được gọi lại. Bất biến được nêu ngay ở trang mã giả; theo trình tự thì bất biến thuộc phần đánh giá, nhưng ở đây chấp nhận được vì lec08-s04-08 dùng lại nó. Chưa nối với khuôn ba thủ tục (khởi tạo, cập nhật, trả lời) của mạch 1. |
| Ví dụ chạy tay ngay sau, hiện dần | lec08-s04-05, lec08-s04-06 | Đạt về vị trí và cách hiện dần. **Lệch:** ở lec08-s04-06, câu hỏi về 29 hiện ngay từ đầu, nhưng lượt bấm 2 của hình đã hiện "cho qua ✗" (dương giả) trước khi đến lời giải ở bấm 4. Đáp án lộ trước khi sinh viên kịp nghĩ. |
| Cài đặt (điểm cần lưu ý, không có mã) | lec08-s04-07 | **Lệch:** trang này chủ yếu là bảng chi phí, vốn thuộc phần đánh giá. Điểm cài đặt chỉ có một dòng "gặp bit 0 thì không băm tiếp", và dòng này đã nằm sẵn trong mã giả. Thiếu các điểm thật sự của cài đặt (xem đề xuất). |
| Đánh giá: bất biến và cách giữ | lec08-s04-08 | Đạt. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec08-s04-07 | **Lệch:** nằm trước tính đúng và chưa gắn nhãn tốt nhất / xấu nhất. **Thiếu hẳn trường hợp trung bình** (số phép đọc kỳ vọng với một khóa lạ). |
| Đánh giá: xác suất dương giả | lec08-s04-09 → lec08-s04-11 | Đủ, chặt chẽ. **Lệch về trọng tâm:** kết luận "k = 2 giảm dương giả hơn một nửa" bị đặt ở dòng gần cuối lec08-s04-11. |
| Cải tiến (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | — | **Thiếu.** lec08-s04-12 cho thấy xóa bit gây âm giả nhưng không có cải tiến nào trả lời chỗ yếu đó. Mạch 5 (chọn k và cỡ mảng) chỉ là chỉnh tham số, không phải cải tiến thuật toán. |
| Bài tập cuối mạch | lec08-s04-12 | Có và chọn tốt. **Lệch nhỏ:** lời giải không có dấu ⟨bấm⟩, nên hiện cùng lúc với câu hỏi. |

---

## Đề xuất theo trang

**Ngân sách trang.** Phần giảng hiện có 15 + 13 + 15 + 13 + 9 + 7 = **72 trang** (mạch 1–6), đúng bằng trần NT-DSFA-16. Vì vậy mỗi trang thêm vào phải đi kèm một trang gộp hoặc bỏ. Các đề xuất dưới đây có tổng thay đổi bằng 0.

### lec08-s04-01 + lec08-s04-02 → gộp thành một trang (−1 trang)
- **Hình mới thay sơ đồ luồng** (vì sơ đồ này lặp s01-13): hình "chuồng bồ câu".
  - Cột trái là đám mây "các danh sách S có thể: ≈ 2^{1,3·10¹¹}"; cột phải là hộp hẹp hơn "nội dung 1 GB: 2^{8·10⁹}".
  - Hai mũi tên từ S và S′ cùng đổ vào một ô trạng thái.
  - Bên dưới, địa chỉ y ∈ S \ S′ đi vào ô đó, ra một câu trả lời duy nhất; ghi chú "đúng với S thì sai với S′".
- **Thêm một dòng diễn giải con số:** "Lưu đúng S cần ≈ log₂C(N, m)/m ≈ 131 bit mỗi địa chỉ; ta có 8 bit."
- **Đặt bảng âm giả / dương giả của lec08-s04-02 ở nửa dưới trang**, nối với kết luận "Loại phải luôn đúng; cho qua được sai".

### lec08-s04-03 — bổ sung lý do dùng nhiều hàm băm (không thêm trang)
- Thêm một dòng ngay dưới dòng k = 1: "k bit thử: khóa lạ phải trúng cả k bit 1, lọt ≈ (mật độ)^k; nhưng k càng lớn thì mảng càng đầy. Lọc thư: k = 1 → 11,75%; k = 2 → 4,9% (lec08-s04-11); chọn k tốt nhất ở mạch 5."
- Có thể thêm một hình nhỏ hai thanh: "k = 1: mật độ 0,12, lọt 0,12" và "k = 2: mật độ 0,22, lọt 0,22² ≈ 0,049", để thấy mật độ tăng nhưng lũy thừa kéo xác suất lọt xuống.
- Nên đổi hình minh họa sang k = 2 cho khớp với ví dụ ở lec08-s04-05 và lec08-s04-06; hoặc ghi rõ "hình: k = 3".

### lec08-s04-04 — nối với khuôn chung
Thêm chú thích một dòng: "Khuôn mạch 1: khởi tạo = B ← 0; cập nhật = ĐẶT-BIT cho mỗi v; trả lời = KIỂM-TRA-BLOOM". Như vậy sinh viên thấy Bloom là một thuật toán dòng theo đúng khuôn đã học.

### lec08-s04-05 — hiện bước "lấy dư"
- Mỗi lượt bấm hiện một dòng vết chạy:
  - 159 = 10011111₂ → lẻ 0111₂ = 7, chẵn 1011₂ = 11 ≡ 0 → bật bit 7, 0
  - 585 → lẻ 01001₂ = 9, chẵn 10010₂ = 18 ≡ 7 → bật bit 9; bit 7 đã là 1
- Nên chuyển phần này thành bảng vết chạy giống s01-09: cột khóa | nhị phân | h₁ | h₂ | mảng B sau bước. Cột cuối hiện chuỗi 11 bit thay đổi qua từng lượt.

### lec08-s04-06 — không lộ đáp án
- Lượt 2 chỉ hiện hai ô đọc (bit 7, bit 2), chưa hiện "cho qua ✗". Kết luận và nhãn "dương giả" chỉ hiện ở bấm 4, cùng với lời giải.
- Ở hàng 118, vẽ ô bit 5 màu xám với nhãn "không đọc", để thấy cơ chế dừng sớm.
- Thêm nhãn "bit 2: 25", bên cạnh nhãn "bit 7: 159, 585" đã có.
- Thêm một chú thích nối với s01-14: "đầu ra đúng của 29: loại → bộ lọc cho qua → tra đĩa sửa".

### lec08-s04-07 — tách cài đặt khỏi chi phí (không đổi số trang)
- **Trang này chỉ còn điểm cài đặt:**
  1. Mảng bit đóng gói 8 bit một byte: 8·10⁹ bit = 1 GB. Vị trí c ứng với byte c/8, bit c mod 8.
  2. Tạo k hàm từ hai hàm băm: hᵢ = h₁ + i·h₂ mod n.
  3. Hạt giống chung cho mọi máy, như đã học ở s02-09.
  4. Không bao giờ xóa bit; danh sách đổi thì xây lại.
  5. Xây xong mới nhận truy vấn.
- **Chuyển bảng chi phí sang nửa dưới lec08-s04-08** (trang đó còn nhiều chỗ trống). Đổi bảng thành ba dòng có nhãn:
  - **Tốt nhất:** 1 phép băm và 1 phép đọc (bit 0 ngay lần đầu).
  - **Xấu nhất:** k phép (mọi y ∈ S, và mọi dương giả).
  - **Trung bình với khóa lạ:** ≈ 1 + q + … + q^{k−1} ≤ 1/(1−q). Ví dụ 11 bit: q = 0,4355 → ≈ 1,44 phép. Lọc thư với k = 2: ≈ 1,22 phép.
  - **Bộ nhớ:** n bit, không phụ thuộc độ dài khóa.

### lec08-s04-09 — viết rõ hai điều
- E[X] = n·q = 11 · 0,4355 ≈ 4,79, so với mảng ví dụ có X = 5.
- Một dòng giải thích vì sao dùng mô hình phi tiêu: hàm băm tốt "trông như" ném đều. Mô hình này là giả thiết về hàm băm, không phải tính chất của ví dụ.

### lec08-s04-10 — đổi nhãn và hiện dần hình
- **Đổi nhãn:** (2) "lọt trên mảng có đúng mật độ q"; (3) "trung bình lọt trên mọi mảng có thể".
- **Hiện dần qua 4 lượt bấm:**
  1. Đường cong (X/11)².
  2. Bốn chấm đặc, cỡ theo Pr[X].
  3. Tiếp tuyến tại E[X] cùng các chấm rỗng, chú thích: "tiếp tuyến là đường thẳng: trung bình chấm rỗng = giá trị tại E[X] = q²".
  4. Ô phóng to với chú thích: "đường cong lồi nằm trên tiếp tuyến → trung bình chấm đặc p_FP ≥ q²".
- Ghi nguồn của các xác suất 5%, 29%, 47%, 19%: "số cách 6 phi tiêu phủ đúng X ô trong 11, chia cho 11⁶".
- Thêm một dòng nêu lý do cần dạng mũ: "p(k) chỉ phụ thuộc k và n/m → dùng để định cỡ ở mạch 5".

### lec08-s04-11 — đưa kết luận lên trước
- Đặt hai dòng số liệu thật lên đầu trang kèm một câu kết luận: "k = 1: 11,75% (dưới 1/8 ở lec08-s04-03); k = 2: 4,9%: thêm một hàm băm giảm hơn một nửa."
- Bốn bước chứng minh hiện dần sau đó.
- Bước 4 thêm một nửa câu: "mỗi bit là biến 0/1 nên có phương sai ≤ 1/4, và các bit tương quan âm; (X/n)^k đổi chậm (hệ số ≤ k) nên sai lệch ≤ k·√(Var X)/n".

### lec08-s04-12 — hiện lời giải sau một lượt bấm
- Lời giải hiện ở ⟨bấm 1⟩.
- Thêm hình hai mảng trước và sau khi gỡ 159. Ô 7 bị gạch, kèm nhãn "585 cũng cần bit 7".
- Lời giải (c) kết thúc bằng câu dẫn sang cải tiến: "muốn gỡ được khóa thì phải biết bao nhiêu khóa đã bật ô đó".

### Trang mới: Cải tiến — bộ lọc Bloom đếm (+1 trang, bù bằng trang đã gộp ở lec08-s04-01/02)
Trang theo vòng rút gọn:
- **Ý tưởng:** thay mỗi bit bằng một bộ đếm 4 bit.
- **Mã giả:** THÊM tăng k bộ đếm; GỠ giảm k bộ đếm; KIỂM-TRA đọc từng bộ đếm, gặp 0 thì loại.
- **Ví dụ trên chính mảng 11 ô:** ô 7 có giá trị 2; gỡ 159 → ô 7 còn 1, 585 vẫn được cho qua.
- **Độ phức tạp:** vẫn k phép mỗi thao tác, nhưng bộ nhớ gấp 4. Với 1 GB thì chỉ còn 2 bộ đếm cho mỗi địa chỉ, nên dương giả tăng mạnh. Đây chính là cái giá phải trả để gỡ được khóa.
- Đặt trang này ngay sau lec08-s04-11 và trước bài tập; hoặc đặt sau bài tập, như lời giải mở rộng của câu (c).

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |

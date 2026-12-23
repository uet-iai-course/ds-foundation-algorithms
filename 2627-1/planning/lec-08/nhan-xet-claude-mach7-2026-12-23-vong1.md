# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 11 trang (lec08-s07-00, lec08-s07-01, lec08-s07-02, lec08-s07-03, lec08-s07-04, lec08-s07-05, lec08-s07-06, lec08-s07-07, lec08-s07-08, lec08-s07-09, lec08-s07-10).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 6,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/7

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec08-s07-00, lec08-s07-01, lec08-s07-02, lec08-s07-03, lec08-s07-04, lec08-s07-05, lec08-s07-06, lec08-s07-07, lec08-s07-08, lec08-s07-09, lec08-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 7 «Bài tập trên lớp» (lec08-s07-00 … lec08-s07-10)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên lần đầu học phần, chỉ đọc 11 trang chiếu, có nhớ các mạch 1–6.)*

### 1. Ý đồ của phần này

Phần này là năm bài luyện cho ba quyết định khi chỉ được đọc dòng một lần: giữ bộ nào (chọn khóa để mẫu trọn đơn vị), nhận phần tử mới với xác suất nào (hồ chứa một ô, có hoặc không có trọng số), và khóa lạ lọt qua bộ lọc Bloom với xác suất bao nhiêu (so sánh ba với bốn hàm băm, mảng chung với mảng chia). Thứ tự bài đi theo thứ tự các mạch đã học: mẫu theo khóa (mạch 2), hồ chứa (mạch 3), Bloom và định cỡ (mạch 4–5). Phần này rút ra được từ lec08-s07-00. Tuy vậy, trang không nói bài nào nối với mạch nào, cũng không có câu chốt cuối mạch. Từ lec08-s07-10 tôi không biết năm bài cùng dạy điều gì.

### 2. Từng phương pháp

**(A) Chọn khóa lấy mẫu, bài 08.15 (lec08-s07-01, -02)**
- *Ý tưởng một câu:* khóa phải là đơn vị mà câu hỏi cần đủ mọi bộ của nó.
- *Từng bước:* với mỗi câu hỏi, tôi xem nó tính trên học phần hay trên sinh viên. Sau đó lấy mã của đơn vị ấy, ghép thêm mã trường, vì hình trên lec08-s07-01 cho thấy CS101 và SV 123 trùng mã giữa hai trường.
- *Vì sao giải được:* mẫu theo khóa giữ đủ mọi bộ của khóa (mạch 2), nên thống kê tính trên đơn vị ấy đúng.
- *Khác phương pháp trước:* đây là vận dụng mạch 2 cho khóa nhiều thành phần.
- *Chỗ không rút ra được từ trang chiếu:*
  - Bảng «CS101 CS102 CS103 / Điểm 4 4 3» là điểm của ai? Tôi phải đoán đó là một sinh viên học ba học phần (lec08-s07-02).
  - Câu hỏi đánh số 1, 2, 3 (lec08-s07-01), lời giải lại gọi (a), (b), (c) (lec08-s07-02).
  - Vì sao không lấy khóa `university` cho câu (a) «mỗi trường»?
  - Khóa sinh viên làm hỏng câu (c) ra sao? Chỉ có ví dụ phản chứng cho (b).

**(B) Chọn một từ theo số lần xuất hiện, bài 08.9 (lec08-s07-03, -04)**
- *Ý tưởng một câu:* dùng HỒ-CHỨA với một ô, tức chọn một **vị trí** đều. Từ nào xuất hiện nhiều thì chiếm nhiều vị trí, nên được chọn nhiều hơn.
- *Từng bước:* khi từ thứ r đến, tung đồng xu nhận với xác suất 1/r. Nếu nhận thì thay từ đang giữ bằng từ mới, không thì bỏ.
- *Vì sao giải được:* mỗi vị trí cuối cùng được giữ với xác suất 1/r. Từ w có f_w vị trí nên được chọn với xác suất f_w/r. Bảng kiểm tra với chuỗi a, x, c, y, z, k, c (đã gặp ở lec08-s03-08) cho thấy c được chọn với xác suất 2/7.
- *Khác trước:* đây là HỒ-CHỨA với s = 1, không có gì mới về thuật toán. Cái mới là cách đọc kết quả: đều theo vị trí thì tỷ lệ theo tần suất.
- *Không rút ra được từ trang chiếu:* cột «Vé» toàn số 1 nghĩa là gì (lec08-s07-04)? Khái niệm vé chỉ được giải thích ở trang sau (lec08-s07-06).

**(C) Chọn theo bình phương giá trị, bài 08.10 (lec08-s07-05, -06)**
- *Ý tưởng một câu:* như 08.9, nhưng phần tử x_i cầm x_i² vé thay vì 1 vé. Rút đều một vé trong tổng số vé thì xác suất tỷ lệ với số vé.
- *Từng bước:* giữ tổng số vé V. Khi x_r đến, cộng x_r² vào V, rồi rút một số đều từ 1 tới V. Nếu số rút nằm trong phần vé của x_r thì ghi nhớ vị trí r và giá trị x_r, không thì giữ nguyên.
- *Vì sao giải được:* phần tử mới được nhận đúng theo tỷ lệ vé của nó trong tổng vé hiện có. Phần tử cũ không bị thay ở mỗi bước với tỷ lệ «tổng vé cũ / tổng vé mới». Nhân dồn lại thì chỉ còn vé của nó chia tổng vé cuối.
- *Khác 08.9:* 08.9 là trường hợp mọi phần tử một vé; dòng «x_i = 1 ∀i» trên trang có nói điều này.
- *Không rút ra được từ trang chiếu (lec08-s07-06):*
  - Mã giả không tăng r, nên tôi không rõ r đến từ đâu.
  - Không có vết chạy của mã giả: V, J, I sau từng bước với dòng 1, 5, 2. Bảng chỉ cho xác suất, không cho thấy thuật toán chạy ra sao.
  - Không thấy chữ nào nói tích «rút gọn dây chuyền». Tôi tự thấy được khi nhìn kỹ, nhưng trang không chỉ ra.
  - «O(1) mỗi phần tử» đứng sau «Bộ nhớ», nên tôi không rõ đó là thời gian hay bộ nhớ.

**(D) Kẹp xác suất dương giả cho ba và bốn hàm băm, bài 08.12 (lec08-s07-07, -08)**
- *Ý tưởng một câu:* p(k) chỉ là cận dưới. Muốn khẳng định bốn hàm băm tốt hơn ba thì cận trên của k = 4 phải nằm dưới cận dưới của k = 3.
- *Từng bước:* tính p(3), p(4); cộng sai số k/(2√n) để có cận trên; thấy hai khoảng rời nhau, cách nhau 6,6·10⁻³, lớn hơn nhiều so với độ rộng khoảng.
- *Vì sao giải được:* hai khoảng không chồng lên nhau nên thứ tự của p_FP chắc chắn.
- *Khác trước:* mạch 5 chỉ so p(k); ở đây so p_FP thật bằng cách kẹp hai phía.
- *Không rút ra được từ trang chiếu (lec08-s07-08):*
  - Vì sao (1 − e^{−km/(n−1)})^k là cận trên của q^k? Nhãn «(2) n−1 thay n» không giải thích. Mạch 4 (lec08-s04-11) chỉ cho chiều ngược lại, q ≥ 1 − e^{−km/n}.
  - Dòng «Nhắc lại: p giảm khi k < k*» được dùng vào việc gì? Lập luận cuối không dựa vào nó.

**(E) Bloom chia mảng, bài 08.14 (lec08-s07-09, -10)**
- *Ý tưởng một câu:* chia n bit thành k mảng con, hàm băm thứ i chỉ đặt và đọc bit trong mảng con i.
- *Từng bước:* khởi tạo k mảng con toàn 0. Khi xây, mỗi khóa bật một bit trong mỗi mảng con. Khi kiểm tra, khóa y được cho qua nếu cả k bit nó trỏ tới đều là 1.
- *Vì sao giải được:* xác suất một bit trong mảng con còn 0 là (1 − k/n)^m; khóa lạ lọt khi trúng bit 1 ở cả k mảng con.
- *Khác Bloom thường:* các phi tiêu của cùng một khóa không bao giờ trúng nhau. Hình bên trái có «trùng ô», bên phải không.
- *Không rút ra được từ trang chiếu (lec08-s07-10):*
  - Vì sao ở hàng «chia» dương giả **bằng đúng** q^k, còn ở hàng «chung» dương giả lớn hơn q^k? Chữ «mảng con độc lập» có trên trang, nhưng không câu nào nối nó với Jensen ở lec08-s04-10.
  - Vì sao (1−1/n)^{km} ≥ (1−k/n)^m luôn đúng? Hiện bất đẳng thức đứng chung dòng với «n = 8, m = 2, k = 2», nên trông như chỉ đúng cho bộ số ấy.
  - Hai hàng «lọc thư» dùng k bằng bao nhiêu? Tôi phải tự khớp 0,02397 với p(4) ở trang trước.
  - Tại sao người ta muốn chia mảng, nếu kết luận là «gần bằng»?

### 3. Từng công thức chính

| Trang | Công thức | Kể lại bằng lời | Rút ra được? |
|---|---|---|---|
| lec08-s07-04 | «ở lại bước ℓ: 1 − 1/ℓ», «f_w/r» | Ở bước ℓ, từ đang giữ chỉ bị thay khi từ mới được nhận (1/ℓ), nên ở lại với phần còn lại. Mỗi vị trí cuối cùng được giữ với 1/r; cộng f_w vị trí của w. | Được, nhờ bảng; riêng cột «Vé» thì không. |
| lec08-s07-04 | Pr[c] = 1/7 + 1/7 | Hai cách để c được chọn (vị trí 3 hoặc 7) loại trừ nhau, nên cộng. | Được, dù trang không nói «loại trừ nhau». |
| lec08-s07-06 | Pr[I=i] = (x_i²/V_i)·∏ V_{ℓ−1}/V_ℓ = x_i²/V_r | Thừa số đầu: lúc x_i đến, nó được nhận theo phần vé của nó. Mỗi thừa số trong tích: ở bước sau, vé cũ chiếm phần V_{ℓ−1}/V_ℓ nên ô giữ nguyên với tỷ lệ ấy. Tích rút gọn còn V_i/V_r. | Được một phần. Không có ngoặc chú thích (1), (2) như các mạch trước, không nói rút gọn dây chuyền. |
| lec08-s07-08 | p(k) ≤ p_FP ≤ (1−e^{−km/(n−1)})^k + k/(2√n) | (1) cận dưới đã học; (3) phần trả thêm vì số bit 1 thật lệch khỏi trung bình (lec08-s04-11). | (2) **không rút ra được từ trang chiếu** (lec08-s07-08): không biết vì sao thay n bằng n−1 lại cho cận trên. |
| lec08-s07-10 | p_∥ = [1 − (1−k/n)^m]^k | Một mảng con có n/k bit, nhận m phi tiêu; bit còn 0 với (1−k/n)^m; khóa lạ phải trúng 1 ở cả k mảng con. | Được. Riêng chuyện vì sao đây là đẳng thức chứ không chỉ là cận thì **không rút ra được** (lec08-s07-10). |
| lec08-s07-10 | (1−1/n)^{km} ≥ (1−k/n)^m | Mảng chung có nhiều bit 0 hơn, vì phi tiêu trùng ô nhiều hơn. | Ý nghĩa rút ra được nhờ hình lec08-s07-09. Lý do bất đẳng thức đúng (Bernoulli: (1−1/n)^k ≥ 1−k/n) thì **không rút ra được** (lec08-s07-10). |

**Các chỗ cần sửa trước hết:**
- lec08-s07-08, (2): vì sao thay n bằng n−1 lại cho cận trên.
- lec08-s07-10: vì sao «chia» có dương giả bằng đúng q^k còn «chung» thì không; k của hàng lọc thư.
- lec08-s07-06: không có vết chạy mã giả, thiếu bước tăng r.
- lec08-s07-04: cột «Vé» chưa được giải thích.
- lec08-s07-01/-02: đánh số câu không khớp; không rõ bảng điểm của ai.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 7 là mạch bài tập, nên khuôn đủ vòng không áp cho từng bài. Tuy vậy có hai bài thực chất đưa vào một **thuật toán mới**: 08.10 (hồ chứa có trọng số) và 08.14 (Bloom chia mảng). Hai bài này phải đi vòng rút gọn: ý tưởng → mã giả → độ phức tạp, cùng với luật «ví dụ chạy tay ngay sau mã giả, hiện dần theo lượt bấm». Các chỗ lệch:

1. **Không có lượt bấm nào trong cả mạch** (mach.md không có ⟨bấm k⟩). Bảng kiểm tra ở lec08-s07-04, -06, -08, -10 hiện cùng lúc. Lời giải trên một trang cũng hiện một lần, sinh viên không có lúc dừng để tự đoán.
2. **08.10 (lec08-s07-06):**
   - Ví dụ đặt **sau** phần tính đúng, không ngay sau mã giả.
   - «Ví dụ» là bảng xác suất, không phải vết chạy của mã giả (V, J, I từng bước).
   - Mã giả không có tên thủ tục, không có Đầu vào/Đầu ra, thiếu `r ← r + 1`. Mã giả HỒ-CHỨA ở lec08-s03-10 có đủ các thứ này.
   - Không nêu bất biến («sau bước r, Pr[I=i] = x_i²/V_r»), dù chứng minh mạch 3 (lec08-s03-12) đi theo đúng dạng quy nạp ấy.
   - Có gọi lại hàm con RÚT-VỊ-TRÍ; đây là điểm tốt.
3. **08.14 (lec08-s07-09):**
   - Mã giả ba dòng KHỞI TẠO/XÂY/KIỂM-TRA không viết theo dạng thủ tục có tên, cũng không gọi lại BĂM-K, ĐẶT-BIT, ĐỌC-BIT của lec08-s04-04.
   - Bộ nhớ (vẫn n bit) không được nêu.
   - Hình không có số liệu để chạy tay, dù lời giải lại dùng đúng cấu hình của hình (n = 8, m = 2, k = 2) mà không nói ra.
   - Thiếu «ý tưởng/động cơ»: vì sao muốn chia mảng.
4. **08.9 (lec08-s07-04):** có thuật toán, tính đúng, bộ nhớ, kiểm tra; ổn. Thiếu thời gian mỗi phần tử. Không dẫn tên «Định lý 08.17 với s = 1», nên dòng «ở lại bước ℓ: 1−1/ℓ» bị tách khỏi chứng minh đã học.
5. **08.12 (lec08-s07-08):** dòng «Nhắc lại: p giảm khi k < k*» đứng ở vị trí tiền đề nhưng không được dùng. Bước then chốt, cận trên q ≤ 1 − e^{−km/(n−1)}, là kết quả mới nhưng không có chứng minh hay lý do.
6. **Ứng dụng:** mạch 7 không nhắc lại ứng dụng, đúng quy tắc «nêu một lần ở mạch 1». Đề xuất ở 08.14 bên dưới chỉ nêu động cơ về thuật toán, không phải ứng dụng hệ thống.
7. **Quy ước trình bày lệch với mạch 1–6:** công thức trong mạch 7 không có ngoặc chú thích (1), (2) và không có dòng «Trực quan.». Hai thứ này có ở gần như mọi trang công thức của mạch 2–5.

---

## Góp ý theo trang

### lec08-s07-00
- Ổn. Nên ghi mạch nguồn cạnh mỗi nhánh: «giữ bộ nào (mạch 2) · nhận với xác suất nào (mạch 3) · lọt bao nhiêu (mạch 4–5)». Sinh viên sẽ biết cần mở lại trang nào.

### lec08-s07-01
- Đổi đánh số «1. 2. 3.» thành «(a) (b) (c)» cho khớp lời giải ở lec08-s07-02.
- Hình hai trường tốt: nó trả lời trước câu «vì sao phải ghép mã trường». Nên thêm nhãn dưới nét đứt: «khóa chỉ courseID: hai học phần gộp làm một».

### lec08-s07-02
- Đặt chú thích cho bảng nhỏ: **«Điểm của SV 123 (U1) ở ba học phần; khóa học phần giữ CS103»**.
- Thêm ví dụ phản chứng cho (c), cùng khổ bảng: học phần CS101 có 4 sinh viên, 2 người đạt A (đúng nửa, nên học phần này thỏa (c)). Khóa sinh viên chỉ giữ, chẳng hạn, 1 trong 4 bộ, nên tỷ lệ A trên mẫu là 0 hoặc 1, không phải 1/2.
- Thêm một dòng: «khóa `university` cho (a): giữ 1/20 số trường, nên hầu hết trường vắng, mà (a) hỏi *mỗi* trường».
- Lượt bấm: bấm 1 bảng khóa; bấm 2 ví dụ hỏng (b); bấm 3 ví dụ hỏng (c).
- Khoảng trắng phía trên trang hiện rất lớn, đủ chỗ cho các phần trên.

### lec08-s07-03 (trang câu hỏi gần như trống)
- Dùng chỗ trống cho một hình dự đoán. Vẽ dải 7 ô a x c y z k c, vị trí 1…7, như lec08-s03-08; hai ô c tô cùng màu.
- Nhãn: «f_c = 2, r = 7: cần Pr[c] = 2/7». Thêm câu gợi: «Chỉ giữ một ô: thuật toán nào đã học chọn mỗi *vị trí* cùng xác suất?»
- Không thêm trang.

### lec08-s07-04
- Dòng ý tưởng ở đầu lời giải: «chọn vị trí đều (Định lý 08.17, s = 1), nên từ w được chọn theo f_w vị trí của nó».
- Đổi tiêu đề cột «Vé» thành «Vé (mỗi vị trí 1)», để 08.10 nối được vào.
- Thêm ngoặc chú thích cho tích ở hàng x₃: (1) nhận ở bước 3 là 1/3; (2) không bị thay ở bước 4…7 là 3/4·4/5·5/6·6/7. Chèn chữ «rút gọn dây chuyền».
- Lượt bấm: bấm 1 hàng x₃, ô nọ sang ô kia; bấm 2 hàng x₇; bấm 3 dòng Pr[c].
- Thêm «thời gian O(1) mỗi từ».

### lec08-s07-05 và lec08-s07-06: tái bố trí, giữ nguyên 2 trang

**lec08-s07-05 = câu hỏi + ý tưởng + mã giả**
- Rút câu hỏi còn hai dòng.
- *Hình dải vé:* một dải 30 ô vé. Ô 1 màu xanh (x₁ = 1, 1 vé), 25 ô màu cam (x₂ = 5), 4 ô màu lục (x₃ = 2). Mũi tên «rút đều một vé trong V = 30». Dưới dải, dòng nhỏ: «08.9: mỗi phần tử 1 vé».
- *Mã giả có tên:*
  - `HỒ-CHỨA-TRỌNG-SỐ(x₁, x₂, …)`, Đầu vào: dòng số trong {1..d}; Đầu ra: (I, y).
  - Thân thủ tục: `r ← r + 1`; `V ← CỘNG-VÉ(V, xᵣ)`; `J ← RÚT-VỊ-TRÍ(V)`; `nếu J ≤ xᵣ²: (I, y) ← (r, xᵣ)`.
  - Ghi chú: «bước 1 luôn nhận vì V = x₁²».
- Dời dòng «x_i = 1 ∀i: V_ℓ = ℓ» sang đây, làm cầu nối từ 08.9.

**lec08-s07-06 = vết chạy + tính đúng**
- *Vết chạy hiện theo lượt bấm*, ngay đầu trang. Các cột: r, xᵣ, xᵣ², V, J, nhận?, I. Số J để minh họa:

  | r | xᵣ | xᵣ² | V | J | nhận? | I |
  |---|---|---|---|---|---|---|
  | 1 | 1 | 1 | 1 | 1 | ≤ 1: nhận | 1 |
  | 2 | 5 | 25 | 26 | 13 | ≤ 25: nhận | 2 |
  | 3 | 2 | 4 | 30 | 27 | > 4: bỏ | 2 |

- Sau đó (bấm 4…) mới hiện công thức Pr[I=i], kèm ngoặc chú thích: (1) nhận khi đến: x_i²/V_i; (2) không bị thay ở bước ℓ: V_{ℓ−1}/V_ℓ. Thêm chữ «rút gọn dây chuyền: V_i/V_r».
- Thêm bất biến: «sau bước r: Pr[I = i] = x_i²/V_r»; nối với lec08-s03-12.
- Bảng xác suất giữ nguyên, hiện từng hàng; thêm dòng «tổng 30/30 = 1».
- Tách rõ: «Bộ nhớ: 4 từ (V ≤ r·d²)»; «Thời gian: O(1) mỗi phần tử».

### lec08-s07-07 (trang câu hỏi trống)
- Dùng lại hình p(k) của lec08-s05-01 (β = 8), đánh dấu k = 3, k = 4 và k = 6.
- Câu gợi: «p(4) < p(3); nhưng p chỉ là **cận dưới** của p_FP (lec08-s04-10). Đã đủ kết luận chưa?» Câu này đưa ý đồ thật của bài lên trước lời giải.

### lec08-s07-08
- Bỏ dòng «Nhắc lại: p giảm khi k < k*», vì câu gợi ở lec08-s07-07 đã thay.
- Viết rõ bước (2) bằng một dòng: «q = 1 − (1−1/n)^{km} ≤ 1 − e^{−km/(n−1)} vì 1 − 1/n ≥ e^{−1/(n−1)}; ghép với lec08-s04-11: p_FP ≤ q^k + k/(2√n)». Nhãn (2) đổi thành «cận trên của q^k».
- *Hình trục số thay dòng «0,03057 − 0,02400 ≈ …»:* trục ngang 0,020 → 0,032.
  - Hai vạch mảnh: k = 4 ở [0,02396; 0,02400], k = 3 ở [0,03057; 0,03060].
  - Độ rộng mỗi vạch ghi «≤ 4·10⁻⁵»; khoảng hở giữa hai vạch ghi «6,6·10⁻³».
  - Chú thích: «hai khoảng rời nhau, nên thứ tự chắc chắn».
- Lượt bấm: bấm 1 hàng k = 3 và vạch của nó; bấm 2 hàng k = 4 và vạch; bấm 3 kết luận.
- Dòng «Trực quan.»: «Sai số của cận nhỏ hơn khoảng cách 300 lần».

### lec08-s07-09
- Thêm nửa dòng động cơ (ý tưởng, không phải ứng dụng): «mỗi hàm băm một vùng riêng: k lần ghi/đọc không đụng nhau, xây song song được; đổi lại, mỗi vùng nhỏ hơn».
- Ghi trên hình: «n = 8, m = 2, k = 2 (dùng ở lời giải)». Đếm số bit 1 dưới mỗi mảng: «một mảng: 3 bit 1 (trùng ô)», «hai mảng con: 4 bit 1».
- Mã giả viết theo thủ tục có tên, gọi lại hàm con của lec08-s04-04:
  - `XÂY-BLOOM-CHIA(S; n, h₁..hₖ)`: với mỗi v, với i = 1..k: `ĐẶT-BIT(Bᵢ, hᵢ(v))`.
  - `KIỂM-TRA-BLOOM-CHIA(y)`: gặp `ĐỌC-BIT(Bᵢ, hᵢ(y)) = 0` thì trả «loại».
  - Ghi «Bộ nhớ: n bit như cũ; ≤ k băm, ≤ k đọc».

### lec08-s07-10
- Tách thành ba dòng:
  1. p_∥ = [1 − (1−k/n)^m]^k, ngoặc chú thích (1) «mật độ bit 1 trong một mảng con», (2) «k mảng con đều phải trúng bit 1».
  2. «(1−1/n)^k ≥ 1 − k/n (Bernoulli), nên (1−1/n)^{km} ≥ (1−k/n)^m: mảng chung nhiều bit 0 hơn». Đưa «n = 8, m = 2, k = 2» xuống dòng riêng.
  3. «Chia: mảng con độc lập, nên dương giả **bằng đúng** q^k. Chung: Jensen (lec08-s04-10), nên dương giả ≥ q^k.»
- Bảng: đổi nhãn hàng thành «lọc thư, k = 4». Thêm cột «dương giả − q^k (khoảng Jensen)»: chung n = 8 là 0,0066; chia là 0.
- *Hình cột chồng nhỏ* cho n = 8:
  - Cột «chung»: phần q^k = 0,1712, chồng thêm khoảng Jensen 0,0066, tổng 0,1778.
  - Cột «chia»: 0,1914, không có phần chồng.
  - Nhãn: «hiệu ứng 1, mật độ: chung thắng; hiệu ứng 2, Jensen: chia thắng; n nhỏ: hiệu ứng 1 lớn hơn; lọc thư: cả hai gần 0».
- Lượt bấm: từng hàng của bảng, rồi kết luận.
- Cuối trang thêm một dòng chốt cả mạch: «Ba quyết định: khóa = đơn vị câu hỏi; xác suất nhận = phần vé; lọt = mật độ bit 1 mũ k, kẹp hai phía».

### Ngân sách trang (NT-DSFA-16)

Mạch 1–6 hiện có 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, đúng trần phần giảng. Mạch 7 giữ nguyên **11 trang**: mọi đề xuất trên đều dùng chỗ trống có sẵn hoặc sắp lại trong cùng trang.
- Hình dự đoán đặt vào hai trang câu hỏi đang trống lec08-s07-03 và lec08-s07-07.
- Ý tưởng và mã giả 08.10 dồn về lec08-s07-05; vết chạy chiếm chỗ của dòng «x_i = 1» đã dời đi ở lec08-s07-06.
- Trục số ở lec08-s07-08 thay dòng hiệu số.

Vì vậy không thêm trang nào và không phải gộp hay bỏ trang nào.

---

## Chấm điểm

Mục «Kể lại» còn các chỗ «không rút ra được» ở lec08-s07-06, -08 và -10, nên ba tiêu chí bị giới hạn không đạt mức 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

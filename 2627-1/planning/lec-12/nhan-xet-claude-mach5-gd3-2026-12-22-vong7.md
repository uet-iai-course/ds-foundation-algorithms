# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-03a, lec12-s05-03b, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong6.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục bitmap và chỉ mục đảo" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-03a, lec12-s05-03b, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 5: Chỉ mục bitmap và chỉ mục đảo (lec12-s05-00 → lec12-s05-07)

## Tóm tắt

Tôi đã đọc 10 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

**Đã sửa trong vòng này:**
- **Ví dụ k = 2 (ưu tiên 1 lần trước):** lec12-s05-06 và lec12-s05-04 nay dùng base = [2, 4].
  - k = 2 lọc ra {1, 2}. Ô 3 và ô 4 tô mờ, có nhãn "< 2: bỏ". Dòng chữ ghi k = 3 cho rỗng, k = 1 cho cả bốn.
  - Số phép so vẫn là 2 + 3 = 5 và khớp với hình.
  - lec12-s05-04 đã đồng bộ: thêm thẻ 4 "base", và data OR base = [1, 2, 4]. lec12-s07-08b ở mạch 7 cũng đã đồng bộ.
  - Đây là lỗi nặng nhất của lần trước, nay đã hết.
- **Hình điểm hòa vốn (lec12-s05-03b):** đường TRỘN 2m − 1 cắt đường AND 313 tại m = 157. Vùng m ≤ 156 tô nhạt, ghi "TRỘN". Lần đầu sinh viên thấy được *khi nào* bitmap thua.
- **Trang cài đặt riêng (lec12-s05-03a):** có ba dòng lưu ý. Phép so 8,2 ms nay có đối thủ là danh sách, 10 ms.

**Chưa sửa:**
- lec12-s05-00, s05-01, s05-02, s05-03, s05-05, s05-07 giống hệt bản trước.
- Vì vậy vẫn còn nguyên:
  - mâu thuẫn 10 000 / 9 999;
  - phần bài toán, ứng dụng, tính chất ở lec12-s05-01;
  - ý tưởng đứng sau mã giả;
  - thiếu ĐẾM;
  - nhãn "bỏ VÀ E: 9";
  - cách giữ bất biến của TRỘN-ĐẾM.
- Bảng tính đúng ở lec12-s05-03b vẫn thiếu khởi tạo và chưa có lý do cho bước duy trì.

**Lỗi mới do phần vừa thêm:**
- Hình hòa vốn ghi "64m < n_r" trước khi trang nào cho biết số 64 từ đâu ra.
- Số "10 khối" của danh sách ở lec12-s05-03a không suy ra được, vì trang không cho kích thước khối.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 10 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh đã xếp, và TRỘN tính giao, hợp, hiệu. Trên takes, hai danh sách 5 000 phần tử làm TRỘN tốn khoảng 10 000 phép so (lec12-s05-00, s05-01). Phần này đổi cách lưu: mỗi giá trị thành một hàng bit, bản ghi j ở cột j. Khi đó giao, hợp, bù chỉ là AND, OR, NOT trên từng từ máy, luôn 313 phép (lec12-s05-02 → s05-03b).

Đồ thị hòa vốn cho thấy khi mỗi danh sách có dưới khoảng 156 định danh thì TRỘN lại rẻ hơn. Từ đó mạch sang chỉ mục đảo cho từ khóa hiếm (lec12-s05-04). Cuối mạch, TRỘN được mở rộng để tìm định danh nằm trong ít nhất k của q danh sách (lec12-s05-05, s05-06).

**Không rút ra được từ trang chiếu:**
- **lec12-s05-01:**
  - Hai điều kiện trên takes là gì.
  - Đầu ra là *số* bản ghi hay *tập* bản ghi.
  - Hệ thật nào dùng bitmap, để làm gì. Trang chỉ có nhãn góc "phân tích dữ liệu".
- **lec12-s05-00, s05-01 so với s05-03b:** TRỘN tốn 10 000 hay 9 999 phép so.
- **lec12-s05-00:** vì sao "ít giá trị" thì hợp với bitmap.
- **lec12-s05-05:** k = 1 (HOẶC) dở ở chỗ nào, và ai cần "ít nhất k".

### 2. Từng phương pháp

**a) Chỉ mục bitmap (lec12-s05-01)**
- *Ý tưởng:* mỗi giá trị có một hàng bit. Ô j bật khi bản ghi j còn tồn tại và mang giá trị đó.
- *Từng bước:* đi qua 12 giảng viên. Ở hàng Finance, ghi 1 tại cột 2 (Wu) và cột 9 (Singh), các ô khác ghi 0. Làm tương tự với hàng "= 80 000". Muốn giao hai tập thì AND theo cột: chỉ còn ô 9, tức Singh ở khối 3.
- *Vì sao giải được vấn đề:* cùng một cột là cùng một bản ghi, nên không cần so định danh.
- *Khác TRỘN ở đâu:* TRỘN lưu và so các định danh khớp. Bitmap lưu một bit cho *mọi* bản ghi.
- **Không rút ra được (lec12-s05-01):**
  - Định nghĩa nói "mỗi giá trị a", nhưng hình có hàng "theo khoảng lương".
  - Nhãn "đúng một bit 1" và cột 4 viền đậm dùng để làm gì.
  - Vì sao định nghĩa có chữ "tồn tại".

**b) VÀ, HOẶC (lec12-s05-02, s05-03)**
- *Ý tưởng:* cắt hàng bit thành từng từ w bit; một lệnh máy xử lý w bản ghi cùng lúc.
- *Từng bước:* AND từ 1 của X với từ 1 của Y rồi ghi vào Z, sang từ 2, cứ thế tới từ cuối. HOẶC làm y hệt với OR.
- Hình lec12-s05-03 cho thấy rõ: HOẶC rồi VÀ, mỗi phép một lượt, ra ba ô 4, 6, 11.
- **Không rút ra được:**
  - Từ hàng Z làm sao ra "3 bản ghi": mã giả không có bước đếm bit 1 (lec12-s05-02, s05-03).
  - Nhãn ghi "12 bit: 1 từ máy" trong khi w = 32. Phần còn lại của từ ra sao (lec12-s05-03)?

**c) KHÔNG (lec12-s05-02, s05-03)**
- *Từng bước:* đảo mọi bit, AND với E để bỏ bản ghi đã xóa, nếu có B_null thì AND thêm phần bù của nó.
- Hình cho thấy lý do cần E: ô 4 đã xóa bị "bù thành 1"; AND với E thì còn 8 bit.
- **Không rút ra được:**
  - Vì sao bản ghi giá trị rỗng thì "không trả" (lec12-s05-02).
  - Nhãn "bỏ VÀ E: 9" đọc được hai nghĩa (lec12-s05-03).
  - Dòng "KHÔNG" ở lec12-s05-03a không có bước B_null, lệch với mã giả.

**d) Cài đặt và chi phí đọc đĩa (lec12-s05-03a)**
- Sinh viên kể được:
  - w = 32 bit, nên 10 000 bit chia thành 313 từ;
  - đọc hai bitmap mất hai lần đọc rời, 8,2 ms;
  - đọc hai danh sách mất hai lần định vị cộng 20 lát truyền, 10 ms.
- **Không rút ra được (lec12-s05-03a):**
  - Vì sao 1 250 byte là "1 khối", và vì sao danh sách 5 000 định danh chiếm 10 khối. Trang và các mạch trước chưa cho kích thước khối tính bằng byte.
  - Ở lec12-s04-05, TRỘN với b₁ = b₂ = 1 cũng ra 8,2 ms. Sinh viên không biết takes khác ví dụ đó ở đâu.

**e) Tính đúng và điểm hòa vốn (lec12-s05-03b)**
- Sinh viên kể được:
  - phép AND tốn ⌈n_r/w⌉ phép trong mọi trường hợp;
  - TRỘN tốn theo số khớp, nên với m nhỏ thì đường TRỘN nằm dưới;
  - hai đường cắt nhau ở m = 157.
- **Không rút ra được (lec12-s05-03b):**
  - "t từ đầu của Z đúng" là đúng theo nghĩa nào. Không có bước khởi tạo.
  - Vì sao "chỉ ghi Z[t]" thì đủ để Z[t] đúng.
  - m là số định danh *mỗi* danh sách hay tổng hai danh sách. Hình ghi "m: số định danh", còn công thức 2m − 1 ngầm định hai danh sách cùng dài m.
  - "64m < n_r" trong vùng tô có liên quan gì tới số phép so. Số 64 chưa xuất hiện ở trang nào trước.
  - KHÔNG cho đúng tập cần tìm thì không có chứng minh.

**f) Chỉ mục đảo (lec12-s05-04)**
- *Ý tưởng:* mỗi từ khóa giữ danh sách tăng các tài liệu chứa nó.
- *Từng bước:* tra q từ, mỗi danh sách một lần định vị, rồi TRỘN với ∩, ∪ hoặc ∖.
- *Vì sao giải được:* từ hiếm (10³ trong 10⁶ tài liệu) chỉ cần thanh 64 000 bit thay vì 10⁶ bit. Hình hai thanh nói rõ điều này.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 ở đâu ra.
  - Dòng takes "320 000 > 10⁴" kết luận gì.
  - Một truy vấn tốn bao nhiêu ms.
  - Danh sách đảo chính là vị trí các bit 1 của bitmap, tức là cải tiến cho trường hợp thưa.

**g) TRỘN-ĐẾM, TRỘN-LẦN-LƯỢT (lec12-s05-05, s05-06)**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D; mỗi định danh mang theo số danh sách chứa nó.
- *Từng bước:*
  1. D lấy data: ô 1 và ô 2, mỗi ô một chấm.
  2. Trộn với clean (2 phép so): ô 1 thành hai chấm, thêm ô 3 một chấm.
  3. Trộn với base (3 phép so): ô 2 thành hai chấm, thêm ô 4.
  4. Giữ các ô có ≥ 2 chấm, ra {1, 2}.
- Ví dụ nay kể trọn vẹn và có lọc thật.
- **Không rút ra được:**
  - Vì sao nhánh "chỉ ở L" được gán số lần 1 (lec12-s05-05).
  - k = 1 dở ở chỗ nào (lec12-s05-05).
  - Câu "L(x₁) nằm trong D suốt q − 1 lần trộn" dẫn tới đâu, và 16,5T là nhiều hay ít (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| 5 000 + 5 000 = 10 000 (s05-01) | Tổng độ dài hai danh sách, coi là số phép so của TRỘN | Lệch với 9 999 ở s05-03b: **không rút ra được (s05-01)** |
| B_a[j] = 1 (s05-01) | Ô j của hàng a bật khi bản ghi j tồn tại và có giá trị a | Hàng "theo khoảng" nằm ngoài định nghĩa |
| (n_A + 1)·n_r bit (s05-02) | Mỗi giá trị một hàng n_r bit, cộng hàng E | Có B_null thì cần thêm một hàng: **không rút ra được (s05-02)** |
| X = từ 1 … từ ⌈n_r/w⌉ (s05-02) | Cắt hàng bit thành các từ máy | Bit đệm ở từ cuối: **không rút ra được (s05-02, s05-03, s05-03a)** |
| w = 32; ⌈n_r/w⌉ = 313 (s05-03a) | Số lệnh máy cho một phép toán | — |
| 2·(4 + 0,1) = 8,2 < 2·(4 + 10·0,1) = 10 ms (s05-03a) | (1) hai bitmap, mỗi bitmap một lần đọc rời; (2) hai danh sách, mỗi danh sách 1 định vị và 10 lát truyền | Vì sao 1 khối và 10 khối: **không rút ra được (s05-03a)** |
| TRỘN 2m − 1, AND 313, cắt tại 157 (s05-03b) | Ít khớp thì TRỘN rẻ hơn; từ 157 trở lên thì AND rẻ hơn | m đo gì; vì sao có "64m < n_r": **không rút ra được (s05-03b)** |
| ⌈10 000/32⌉ = 313 ≪ 9 999 (s05-03b) | (1) số lệnh AND; (2) số phép so tối đa của TRỘN | Điểm takes (m = 5 000) nằm ngoài hình |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách gọn hơn bitmap khi m nhỏ | Vì sao 64; dòng takes thiếu kết luận: **không rút ra được (s05-04)** |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Trộn một lần, mỗi danh sách định vị một lần | Không quy ra ms |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn thứ i xử lý tới i phần q của T, rồi cộng cấp số | Chú thích (1) chỉ nói D dài tới (i − 1)T/q. Phần "+ T/q của L[i]" sinh viên phải tự suy |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận trên 10; thực tế 5 phép so, khớp với hình (2 và 3 phép so) | 16,5T so với gì; có cách nào tốt hơn: **không rút ra được (s05-06)** |

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất (ưu tiên lần trước) | Trạng thái | Nhận xét |
|---|---|---|
| 1. s05-06: base = [2, 4] và sửa đồng bộ | **Đã làm, tốt** | Hình lọc rõ "≥ 2: xuất / < 2: bỏ". s05-04 và s07-08b đã khớp |
| 1. s05-06: viết đủ chú thích (1) | Chưa | Vẫn chỉ "D tới (i − 1)T/q" |
| 1. s05-06: viết nốt câu "Trực quan" | Chưa | Câu vẫn bỏ lửng, không trỏ tới heap |
| 1. s05-06: hình bậc thang | Chưa | |
| 2. s05-03b: hình điểm hòa vốn | **Đã làm, khá** | Rõ, đúng số (2·157 − 1 = 313). Ba điểm cần sửa: m chưa định nghĩa; nhãn "64m < n_r" đến trước định nghĩa; trục dọc ghi "phép so" cho cả AND |
| 2. s05-03b: hai chi phí 8,2 ms và 10 ms, giả định khối 4 KB | **Một nửa** | Có công thức 8,2 < 10 ở trang mới s05-03a. Không có giả định kích thước khối. Không có thanh thời gian kiểu s04-00b |
| 2. s05-03b: tách trang cài đặt | **Đã làm, mỏng** | s05-03a đứng đúng chỗ trong trình tự, nhưng chỉ có 3 dòng. Thiếu vị trí bit, bit đệm, popcount, cách xóa |
| 2. s05-03b: bảng tính đúng đủ bốn dòng, tính đúng của KHÔNG | Chưa | Vẫn thiếu khởi tạo; duy trì chưa có lý do; KHÔNG chưa được chứng minh |
| 2. Thêm B_null vào dòng KHÔNG | Chưa | s05-03a lặp lại đúng thiếu sót cũ: "bù, rồi VÀ với E" |
| 3. s05-00, s05-01: bài toán, ứng dụng, tính chất, đồng bộ 9 999 | Chưa | Hai trang giữ nguyên |
| 4. s05-05: "HOẶC trả quá nhiều", máy tìm kiếm, ba nhánh bất biến | Chưa | Trang giữ nguyên |
| 5. s05-02, s05-03: ĐẾM; ý tưởng lên trước mã giả; bit đệm; nhãn; tiêu đề | Chưa | Hai trang giữ nguyên |
| 6. s05-04: số 64, "danh sách = vị trí bit 1", TRUY-VẤN-ĐẢO, công thức ms | Chưa | Chỉ phần ví dụ base được đồng bộ |
| 7. s05-07: đổi câu hỏi, thêm câu cho chỉ mục đảo, trỏ tới mạch 7 | Chưa | |

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính là phép toán trên bitmap. Hai thuật toán phụ là truy vấn trên chỉ mục đảo và TRỘN-LẦN-LƯỢT.

### Thuật toán chính: phép toán trên bitmap

| Bước | Trang | Trạng thái | Chỗ lệch |
|---|---|---|---|
| Bài toán | s05-01 | **Ngầm** | "Nhắc lại: TRỘN" thay cho đầu vào, đầu ra |
| Ví dụ | s05-01 | Có | Finance AND "= 80 000" ra Singh |
| Ứng dụng | s05-01 | **Thiếu** | Chỉ có nhãn góc. lec12-s01-10 đã có "phân tích dữ liệu: đếm bản ghi thỏa" nhưng không được nhắc |
| Tính chất (có chứng minh) | s05-01 | **Thiếu** | "đúng một bit 1" chỉ là nhãn. Ba tính chất ở lec12-s04-01 (định danh liên tiếp, số giá trị, phủ định) không được dùng |
| Ý tưởng | s05-02 | **Sai thứ tự** | "Trực quan" đứng sau mã giả |
| Mã giả, hàm con, gọi lại | s05-02 | Có, thiếu | KHÔNG gọi lại VÀ là tốt. Thiếu ĐẾM, trong khi ví dụ hỏi "mấy bản ghi" |
| Chạy tay ngay sau mã giả, hiện dần | s05-03 | **Tốt** | 7 lượt bấm, có trước và sau xóa |
| Cài đặt | s05-03a | **Mới, đúng chỗ, mỏng** | Dòng "KHÔNG" thiếu B_null. Công thức ms là phần đánh giá đặt ở trang cài đặt (chấp nhận được, nhưng nên ghi rõ) |
| Bất biến và cách giữ | s05-03b | **Một nửa** | Thiếu khởi tạo; duy trì chưa có lý do; KHÔNG chưa chứng minh |
| Thời gian; tốt nhất, xấu nhất, trung bình | s05-03b | Có | "mọi trường hợp"; hình hòa vốn tốt. Chưa nói KHÔNG tốn 2–3 lượt |
| Bộ nhớ | s05-02 | Sai chỗ | Không có ở trang đánh giá |
| Cải tiến | s05-03b → s05-04 | **Có cầu nối, chưa nói ra** | Vùng tô "m ≤ 156: TRỘN" dẫn tự nhiên sang chỉ mục đảo, nhưng s05-04 không gọi đó là cải tiến cho bitmap thưa |
| Bài tập cuối mạch | s05-07 | Có | Đúng chỗ, nhưng chỉ phủ bitmap |

### Thuật toán phụ 1: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Ý tưởng | Có (s05-04) | Chưa nối với bitmap ("vị trí các bit 1") |
| Mã giả | Một phần (s05-04) | Chỉ có ba lời gọi TRỘN; thiếu bước tra từ và đọc danh sách |
| Độ phức tạp | Một phần (s05-04) | Thiếu q·t_S + Σb_i·t_T, trong khi lec12-s06-01a và lec12-s06-02 dùng đúng công thức này |

### Thuật toán phụ 2: TRỘN-LẦN-LƯỢT (vòng rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Bài toán | Có (s05-05) | |
| Ứng dụng | **Thiếu** (s05-05) | Máy tìm kiếm "2 trong 3 từ khóa" chỉ có ở lec12-s01-10 |
| Mã giả | Tốt (s05-05) | |
| Ví dụ chạy tay | **Tốt** (s05-06) | Đã sửa |
| Bất biến | Một phần (s05-05) | Mới có lý do cho một nhánh trong ba |
| Độ phức tạp | Có (s05-06) | **Lệch thứ tự hiện:** "Trực quan" hiện ở lượt bấm 6, *sau* công thức ở lượt bấm 5 |
| Cải tiến | **Thiếu** (s05-06) | Không trỏ tới heap ở lec12-s07-09. Ví dụ dùng q = 32, mà ở đó heap (≤ 17T, bảng lec12-s07-09b) không rẻ hơn 16,5T. Con số này vô tình làm cải tiến trông vô ích |

---

## Vấn đề còn lại

- **V1 (s05-00, s05-01 so với s05-03b): 10 000 khác 9 999.** lec12-s04-05b ghi "tới 9 999". Sinh viên gặp hai số cho cùng một đại lượng trong cùng một mạch.
- **V2 (s05-03b): nhãn "64m < n_r" dùng trước khi định nghĩa.** Hai ngưỡng trùng nhau là có lý do:
  - thời gian: 2m < n_r/w với w = 32, tương đương 64m < n_r;
  - bộ nhớ: m định danh × 64 bit < n_r bit.

  Đây là điều đáng nói ra, nhưng trang không nói. Sinh viên chỉ thấy một bất đẳng thức lạ.
- **V3 (s05-03b): trục ngang "m: số định danh" mơ hồ.** Hình cần ghi "mỗi danh sách, |L₁| = |L₂| = m". Đường TRỘN là ca xấu nhất, nhưng nhãn không nói. Trục dọc ghi "phép so" cho cả AND.
- **V4 (s05-03a): "1 khối", "10 khối" không suy ra được.** Thêm vào đó, 10 ms của TRỘN ở đây lệch với 8,2 ms ở lec12-s04-05 (b₁ = b₂ = 1) và ở lec12-s06-02 (TRỘN 8,2 ms) mà không có lời giải thích. Kết luận cũng chưa nói ra: về I/O hai cách gần nhau (8,2 so với 10); bitmap hơn chủ yếu ở CPU (313 so với 9 999).
- **V5 (s05-03a, s05-02): dòng KHÔNG thiếu B_null; bộ nhớ chưa tính B_null.**
- **V6 (s05-03b): bảng tính đúng chưa đủ.** Thiếu khởi tạo; chưa định nghĩa "đúng"; chưa có lý do cho bước duy trì; chưa chứng minh KHÔNG.
- **V7 (s05-06): "Trực quan" đứng sau công thức, bỏ lửng, và q = 32 không cho thấy nhu cầu cải tiến.**
- **V8 (s05-06):** ở lần trộn với base, hai vòng số (1) và (2) gần như chồng lên nhau, khó thấy đoạn nối nào so cặp nào.

---

## Đề xuất theo trang

### lec12-s05-00
- Sửa thành "TRỘN tốn tới 9 999 phép so".
- Dòng phụ nên kèm lý do:
  > ít giá trị → hàng bit dày → bitmap · từ khóa hiếm → hàng bit gần toàn 0 → danh sách đảo · ít nhất k trong q

### lec12-s05-01
- Thay "Nhắc lại" bằng **Bài toán**:
  > takes, n_r = 10 000; hai điều kiện, mỗi điều kiện 5 000 định danh. Đầu ra: số bản ghi thỏa. TRỘN: tới 5 000 + 5 000 − 1 = 9 999 phép so.
- **Ứng dụng** (một dòng, trỏ tới lec12-s01-10):
  > Hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị: chỉ đếm bit 1, không đọc bản ghi.
- **Tính chất.** Đổi nhãn "đúng một bit 1" thành câu:
  > Mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính (cột 4).

  Thêm một dòng về hàng "theo khoảng": "mỗi khoảng giá trị cũng là một 'giá trị'".

### lec12-s05-02
- Đưa câu "Trực quan" lên trước mã giả, viết thành **Ý tưởng**:
  > Bit j của mọi bitmap là cùng bản ghi j: một lệnh AND trên từ máy xử lý w bản ghi.
- Thêm hàm con `ĐẾM(Z)`: cộng số bit 1 (popcount) của từng từ.
- Sửa dòng bộ nhớ:
  > (n_A + 1)·n_r bit; có B_null: (n_A + 2)·n_r bit.

### lec12-s05-03
- Đổi tiêu đề thành "Ví dụ: hai câu hỏi, ba phép toán".
- Ghi lời giải dạng "ĐẾM(VÀ) = 3" và "ĐẾM(KHÔNG) = 8".
- Đổi nhãn "bỏ VÀ E: 9" thành "không VÀ E: 9, sai vì đếm cả bản ghi 4".
- **Bit đệm:**
  - đổi nhãn góc thành "12 bit + 20 bit đệm = 1 từ (w = 32)";
  - sau cột 12, vẽ 2–3 ô xám mờ;
  - ở hàng BÙ, các ô đệm thành 1; ở hàng KHÔNG, chúng về 0 vì E có 0 ở phần đệm.

  Như vậy E có hai vai trò, và cả hai đều nhìn thấy được trên hình.

### lec12-s05-03a
- **Bổ sung bảng cài đặt:**
  - *vị trí:* bit j nằm ở từ ⌈j/w⌉;
  - *từ cuối:* 313·32 = 10 016, tức 16 bit đệm. Phần đệm của E luôn bằng 0;
  - *đếm:* popcount từng từ;
  - *xóa bản ghi j:* tắt bit j của E;
  - *KHÔNG:* bù, VÀ E, rồi VÀ bù B_null.
- **Dòng "trên đĩa" ghi giả thiết và phép tính:**
  > khối 4 KB (giả định) · bitmap 10 000 bit = 1 250 byte → 1 khối · danh sách 5 000 × 8 byte = 40 000 byte → 10 khối
- **Thay công thức bằng hai thanh thời gian cùng tỉ lệ**, kiểu lec12-s04-00b:
  - bitmap: hai đoạn 4 ms (lam) + 0,1 ms (cam), tổng 8,2 ms;
  - danh sách: hai đoạn 4 ms, mỗi đoạn kèm 10 lát 0,1 ms, tổng 10 ms.
- **Câu chốt:**
  > Đọc đĩa gần nhau; bitmap thắng chủ yếu ở CPU: 313 AND so với 9 999 phép so.

  Thêm một dòng nhỏ: "lec12-s04-05: danh sách 1 khối; takes: 10 khối".

### lec12-s05-03b
- **Bảng tính đúng đủ bốn dòng:**
  - *khởi tạo:* t = 0, chưa có từ nào;
  - *bất biến:* Z[1..t] = X[1..t] AND Y[1..t];
  - *duy trì:* vòng t chỉ đọc X[t], Y[t] và chỉ ghi Z[t]; các bit trong một từ độc lập với nhau;
  - *KHÔNG:* bit j = 1 ⇔ bản ghi j tồn tại (nhờ E), không rỗng (nhờ bù B_null), và không thỏa X (nhờ bù).
- **Chi phí và bộ nhớ:** thêm "KHÔNG: 2–3 lượt ⌈n_r/w⌉" và "bộ nhớ (n_A + 1)·n_r bit".
- **Sửa hình hòa vốn:**
  - trục ngang: "m: định danh mỗi danh sách (|L₁| = |L₂| = m)";
  - trục dọc: "số phép (so hoặc AND)";
  - nhãn đường cam: "TRỘN, xấu nhất: 2m − 1";
  - mũi tên ở mép phải: "takes: m = 5 000 → 9 999".
- **Nhãn vùng tô** đổi thành:
  > m ≤ 156: TRỘN rẻ hơn · 2m < n_r/32 ⇔ 64m < n_r: cũng là lúc danh sách gọn hơn bitmap (trang sau)

  Như vậy nhãn trở thành cầu nối có lý do sang lec12-s05-04.

### lec12-s05-04
- Ngay sau "64m < n_r", ghi "(mỗi định danh 64 bit = 8 byte)". Cuối dòng takes ghi "→ takes: bitmap gọn hơn 32 lần".
- **Thêm cặp thanh cho takes**, đặt cạnh cặp thanh từ hiếm: bitmap 10⁴ bit, danh sách 320 000 bit. Sinh viên thấy được cả hai phía của ngưỡng.
- **Nêu vai cải tiến:**
  - thêm hàng nhỏ "bitmap của clean: 1 0 1 0" và mũi tên "chỉ giữ vị trí bit 1" chỉ tới [1, 3];
  - câu chốt: "danh sách đảo = bitmap thưa chỉ ghi vị trí bit 1 (vùng tô ở lec12-s05-03b)".
- **Thêm TRUY-VẤN-ĐẢO:**
  1. tra từ điển cho q từ;
  2. đọc mỗi danh sách liền, một lần định vị;
  3. TRỘN.

  Kèm chi phí q·t_S + Σb_i·t_T. Ví dụ q = 2, b_i = 1 cho 8,2 ms. Đây là chỗ dựa cho lec12-s06-02.

### lec12-s05-05
- **Ứng dụng và hai vế:**
  > Máy tìm kiếm, 3 từ: k = 3 là VÀ, dễ rỗng; k = 1 là HOẶC, trả cả tài liệu chỉ chứa một từ; k = 2 là mức giữa.
- **Cách giữ bất biến, đặt cạnh dòng bất biến:**
  - *khởi tạo:* i = 1, mỗi định danh của L[1] có số lần 1;
  - *bằng nhau:* +1, vì L[i] tăng nghiêm ngặt;
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên;
  - *chỉ ở L:* u không có trong D, tức không có trong L[1..i−1]; số lần là 1.

### lec12-s05-06
- **Đổi thứ tự hiện:** "Trực quan" ở lượt bấm 5, công thức ở lượt bấm 6. Viết lại câu cho trọn:
  > D lớn dần; lần i trộn lại mọi thứ đã gom, nên L(x₁) bị so lại q − 1 lần, và tổng là nửa tam giác.
- **Chú thích (1):**
  > lần i: |D| + |L[i]| ≤ (i − 1)T/q + T/q = iT/q.
- **Hình bậc thang:**
  - q − 1 thanh ngang dài 2T/q, 3T/q, …, T, xếp thành nửa tam giác;
  - với ví dụ: hai thanh dài 4 và 6, phần đã dùng thật (2 và 3) tô đậm.
- **Thay "q = 32: ≈ 16,5T" bằng q = 1 000:**
  > q = 1 000: ≈ 500T, trong khi đọc mỗi định danh một lần chỉ cần T. Cải tiến: heap, ≤ 29T (Bài 12.15, lec12-s07-09).
- Giãn hai vòng số (1) và (2) ở lần trộn với base, để mỗi đoạn nối chỉ rõ cặp được so.

### lec12-s05-07
- Câu (a): "Vì sao E = HOẶC của mọi bitmap giá trị? Dùng tính chất 'đúng một bit 1' ở lec12-s05-01."
- Câu (b): "Có giá trị rỗng thì (a) bỏ sót bản ghi nào; sửa bằng B_null."
- Thêm câu nhanh: "Từ khóa có trong 5 000 của 10⁶ tài liệu: bitmap hay danh sách đảo?"
- Thêm dòng trỏ tới 12.13 và 12.15 ở mạch 7.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-00, s05-01:** đồng bộ 9 999; bài toán, ứng dụng, câu tính chất. Đây là hai trang chưa được động tới qua nhiều vòng.
2. **lec12-s05-03b:**
   - bảng tính đúng đủ bốn dòng, kèm tính đúng của KHÔNG;
   - sửa nhãn hình hòa vốn: m, "xấu nhất", lý do của 64m < n_r, mũi tên takes.
3. **lec12-s05-03a:** giả định khối 4 KB, các phép tính 1 250 byte và 40 000 byte, hai thanh thời gian, câu chốt CPU; thêm B_null, bit đệm, popcount.
4. **lec12-s05-06:** "Trực quan" lên trước công thức; chú thích (1); q = 1 000 kèm trỏ tới heap; hình bậc thang.
5. **lec12-s05-02, s05-03:** ý tưởng lên trước mã giả; ĐẾM; bit đệm; nhãn "bỏ VÀ E"; tiêu đề.
6. **lec12-s05-05:** ứng dụng máy tìm kiếm; đủ ba nhánh giữ bất biến.
7. **lec12-s05-04:** số 64; "danh sách = vị trí bit 1"; TRUY-VẤN-ĐẢO kèm ms; cặp thanh cho takes.
8. **lec12-s05-07:** đổi câu hỏi; thêm câu cho chỉ mục đảo; trỏ tới mạch 7.

---

## Chấm điểm

Vòng này sửa đúng hai mục ưu tiên nặng nhất.
- Ví dụ k = 2 nay lọc thật. Sinh viên kể lại trọn TRỘN-LẦN-LƯỢT từ hình.
- Hình hòa vốn trả lời câu "khi nào bitmap thua" và mở đường sang chỉ mục đảo.

Trang cài đặt riêng giúp trình tự gần NT-DSFA-14 hơn. Nhưng sáu trang còn lại không đổi, và hai thứ vừa thêm lại sinh chỗ hổng mới: "64m < n_r" chưa có định nghĩa, "1 khối / 10 khối" không suy ra được.

- **"Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên:** mục Kể lại còn chỗ "không rút ra được" ở s05-01 (bài toán, ứng dụng), s05-03b (m, 64), s05-04 (64) và s05-06 (16,5T).
- **"Liên kết ví dụ–toán" chưa thể từ 9 trở lên:** ý 3 còn hổng ở số 64, kích thước khối, ý nghĩa của m và q = 32.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

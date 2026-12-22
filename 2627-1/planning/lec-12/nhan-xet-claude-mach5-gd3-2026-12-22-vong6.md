# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 9 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-03b, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 9 trang của phần này, đúng thứ tự trình chiếu (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-03b, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 5: Chỉ mục bitmap và chỉ mục đảo (lec12-s05-00 → lec12-s05-07)

## Tóm tắt

Tôi đã đọc 9 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

**Những gì đã sửa** (đều là sửa nhỏ, nằm trên hai trang):
- **lec12-s05-03b:**
  - Số (2) nay là 9 999 = 5 000 + 5 000 − 1. Trang không còn tự mâu thuẫn (M1).
  - Số (3) có nguồn: "mỗi bitmap 1 250 byte: 1 khối" (M2, mới một phần).
  - Có thêm dòng "duy trì: vòng t chỉ ghi Z[t]".
- **lec12-s05-05:**
  - Có dòng "k = q: VÀ, dễ rỗng; k = 1: HOẶC".
  - Nhánh "bằng nhau" của TRỘN-ĐẾM có chú thích "L chứa u nhiều nhất một lần".

**Những gì chưa sửa:**
- Ba mục ưu tiên cao nhất của lần trước vẫn còn nguyên:
  - ví dụ k = 2 ở lec12-s05-06 không lọc được định danh nào;
  - lec12-s05-01 vẫn chưa có bài toán, ứng dụng, tính chất;
  - lec12-s05-03b chưa có điểm hòa vốn, chưa chứng minh KHÔNG đúng, chưa có cài đặt.
- Các trang lec12-s05-00, s05-01, s05-02, s05-03, s05-04, s05-06, s05-07 giống bản trước, chỉ có thể đổi chữ ở một nhãn.

**Hệ quả của việc sửa nửa chừng:** lỗi 10 000 / 9 999 không còn nằm trong một trang nhưng chuyển sang giữa các trang. lec12-s05-00 và lec12-s05-01 vẫn ghi "10 000", lec12-s05-03b ghi "9 999".

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 9 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh đã xếp, và TRỘN tính giao, hợp, hiệu. Trên takes, hai danh sách 5 000 phần tử làm TRỘN tốn khoảng 10 000 phép so (lec12-s05-00, lec12-s05-01).

Phần này đổi cách lưu: mỗi tập định danh thành một hàng bit, bản ghi j ở cột j. Khi đó giao, hợp, bù chỉ là AND, OR, NOT trên từng từ máy, tốn 313 phép bất kể khớp bao nhiêu (lec12-s05-02 → lec12-s05-03b). Khi từ khóa hiếm, hàng bit gần như toàn 0, nên ta lại lưu danh sách (chỉ mục đảo) và dùng TRỘN (lec12-s05-04). Cuối mạch, TRỘN được mở rộng để tìm định danh nằm trong ít nhất k của q danh sách (lec12-s05-05, lec12-s05-06).

**Không rút ra được từ trang chiếu:**
- **Bài toán cụ thể (lec12-s05-01):** hai điều kiện trên takes là gì, mỗi điều kiện vì sao trả 5 000 định danh, và đầu ra là *số* bản ghi hay *tập* bản ghi.
- **Ứng dụng (lec12-s05-01):** hệ thật nào dùng bitmap, để làm gì. Trang chỉ có nhãn góc "phân tích dữ liệu".
- **Lý do chọn bitmap (lec12-s05-00):** vì sao "ít giá trị" thì hợp với bitmap. Sinh viên phải tự ghép với "64m < n_r" ở lec12-s05-04.
- **Vì sao cần "ít nhất k" (lec12-s05-05):** trang nói k = q dễ rỗng, nhưng không nói k = 1 (HOẶC) dở ở chỗ nào. Trang cũng không có ứng dụng máy tìm kiếm.
- **TRỘN tốn bao nhiêu phép so:** 10 000 (lec12-s05-00, lec12-s05-01) hay 9 999 (lec12-s05-03b)?

### 2. Từng phương pháp

**a) Chỉ mục bitmap (lec12-s05-01)**
- *Ý tưởng:* mỗi giá trị có một hàng bit; ô j bật khi bản ghi j còn tồn tại và mang giá trị đó.
- *Cách dựng:* đi qua 12 giảng viên. Ở hàng Finance, ghi 1 tại cột 2 (Wu) và cột 9 (Singh), các ô khác ghi 0. Làm như vậy với hàng "= 80 000".
- *Vì sao giải được:* cùng một cột là cùng một bản ghi, nên giao hai tập là AND theo cột. Finance AND "= 80 000" chỉ còn ô 9, tức Singh ở khối 3.
- *Khác TRỘN:* TRỘN lưu và so các định danh khớp; bitmap lưu một bit cho mọi bản ghi và không cần so.
- **Không rút ra được (lec12-s05-01):**
  - Định nghĩa nói "mỗi giá trị a", nhưng hình có hàng "theo khoảng lương".
  - Nhãn "đúng một bit 1" và cột 4 viền đậm để làm gì. Thật ra đây là tính chất dùng cho Bài 12.4.
  - Vì sao định nghĩa có chữ "tồn tại". Chỉ tới lec12-s05-03 sinh viên mới thấy lý do.

**b) VÀ, HOẶC (lec12-s05-02, s05-03, s05-03b)**
- *Ý tưởng:* cắt hàng bit thành từng từ w bit; một lệnh máy xử lý w bản ghi cùng lúc.
- *Từng bước:* AND từ 1 của X với từ 1 của Y và ghi vào Z, rồi từ 2, cứ thế tới từ ⌈n_r/w⌉. HOẶC làm y hệt với OR.
- *Vì sao giải được:* số phép bằng số từ, "mọi trường hợp". Trên takes là 313 ≪ 9 999 (lec12-s05-03b).
- *Khác TRỘN:* chi phí theo n_r/w, còn TRỘN "theo dữ liệu".
- **Không rút ra được:**
  - Khi nào TRỘN lại rẻ hơn: trang không có điểm hòa vốn (lec12-s05-03b).
  - Từ hàng Z làm sao ra "mấy bản ghi": mã giả không có bước đếm bit 1 (lec12-s05-02, lec12-s05-03).
  - "1 250 byte: 1 khối": một khối bao nhiêu byte thì trang và các mạch trước chưa cho (lec12-s05-03b).
  - 8,2 ms bằng đúng chi phí TRỘN với b₁ = b₂ = 1 ở lec12-s04-05. Vậy về thời gian đọc, bitmap hơn ở đâu (lec12-s05-03b)?
  - Trang này lấy w = 32, nhưng lec12-s05-04 lại tính mỗi định danh 64 bit.

**c) KHÔNG (lec12-s05-02, s05-03)**
- *Từng bước:* đảo mọi bit, AND với E để bỏ bản ghi đã xóa, rồi nếu có B_null thì AND thêm phần bù của nó.
- *Vì sao cần E:* hình lec12-s05-03 cho thấy rõ. Ô 4 đã xóa bị "bù thành 1", BÙ có 9 bit 1, AND với E còn 8.
- **Không rút ra được:**
  - Vì sao bản ghi rỗng thì "không trả" (lec12-s05-02).
  - Dòng "KHÔNG" ở lec12-s05-03b bỏ bước B_null, nên lệch với mã giả.
  - Nhãn "12 bit: 1 từ máy" trong khi w = 32: 20 bit thừa sau khi bù thành 1 thì xử lý thế nào (lec12-s05-03).
  - Nhãn "bỏ VÀ E: 9" đọc được hai nghĩa (lec12-s05-03).
  - Vì sao KHÔNG cho đúng tập cần tìm: trang không chứng minh (lec12-s05-03b).

**d) Tính đúng của phép bitmap (lec12-s05-03b)**
- Sinh viên kể được "vòng t chỉ ghi Z[t]".
- **Không rút ra được (lec12-s05-03b):**
  - "t từ đầu của Z đúng" là đúng theo nghĩa nào.
  - Vì sao chỉ ghi Z[t] lại đủ để Z[t] đúng. Lý do là vòng t chỉ đọc X[t], Y[t], và các bit trong một từ độc lập với nhau.
  - Bước khởi tạo.

**e) Chỉ mục đảo (lec12-s05-04)**
- *Ý tưởng:* mỗi từ khóa giữ danh sách tăng các tài liệu chứa nó.
- *Từng bước:* tra q từ, mỗi danh sách tốn một lần định vị, rồi TRỘN với ∩, ∪ hoặc ∖.
- *Vì sao giải được:* từ hiếm (10³ trong 10⁶ tài liệu) chỉ cần 64 000 bit thay vì 10⁶ bit.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 ở đâu ra.
  - Dòng takes "320 000 > 10⁴" kết luận gì.
  - Một truy vấn tốn bao nhiêu ms.
  - Danh sách đảo chính là vị trí các bit 1 của bitmap: trang không nói, nên sinh viên không thấy đây là cải tiến của bitmap cho trường hợp thưa.

**f) TRỘN-ĐẾM, TRỘN-LẦN-LƯỢT (lec12-s05-05, s05-06)**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D; mỗi định danh mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy danh sách đầu, mỗi định danh số lần 1.
  2. TRỘN-ĐẾM D với danh sách kế: có ở cả hai thì cộng 1; chỉ ở danh sách mới thì số lần 1; chỉ ở D thì giữ nguyên.
  3. Xuất các định danh có số lần ≥ k.
- *Vì sao đúng:* có câu bất biến. Nhánh "bằng nhau" nay có lý do ("L chứa u nhiều nhất một lần").
- **Không rút ra được:**
  - Vì sao nhánh "chỉ ở L" được gán số lần 1 (lec12-s05-05).
  - "Ít nhất 2" lọc được gì: ví dụ cho k = 2 và k = 1 cùng xuất cả ba định danh (lec12-s05-06).
  - Câu "L(x₁) nằm trong D suốt q − 1 lần trộn" dẫn tới kết luận gì: có cách nào tốt hơn không (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| 5 000 + 5 000 = 10 000 (s05-01) | Số phép so tối đa của TRỘN là tổng hai độ dài | Hai điều kiện nào; lệch với 9 999 ở s05-03b: **không rút ra được (s05-01)** |
| B_a[j] = 1 (s05-01) | Ô j hàng a bật khi bản ghi j tồn tại và có giá trị a | Hàng "theo khoảng" nằm ngoài định nghĩa |
| (n_A + 1)·n_r bit (s05-02) | Mỗi giá trị một hàng n_r bit, cộng hàng E | Có B_null thì +2: **không rút ra được (s05-02)** |
| X = từ 1 … từ ⌈n_r/w⌉ (s05-02) | Cắt hàng bit thành các từ máy | Bit đệm ở từ cuối: **không rút ra được (s05-02, s05-03)** |
| ⌈10 000/32⌉ = 313 ≪ 9 999 (s05-03b) | (1) số lệnh AND, như nhau mọi lúc; (2) số phép so tối đa của TRỘN, nay đã khớp dòng phía trên | Điểm hòa vốn; ca khớp ít: **không rút ra được (s05-03b)** |
| 2·4,1 = 8,2 ms; 1 250 byte: 1 khối (s05-03b) | Đọc 2 bitmap, mỗi bitmap vừa 1 khối, một lần đọc rời | Khối bao nhiêu byte; TRỘN tốn bao nhiêu ms để so: **không rút ra được (s05-03b)** |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách gọn hơn bitmap khi số khớp m nhỏ | Vì sao 64; dòng takes thiếu kết luận: **không rút ra được (s05-04)** |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Trộn một lần, mỗi danh sách định vị một lần | Không quy ra ms |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn i: D dài tới (i − 1)T/q, cộng danh sách mới, rồi cộng cấp số | Phần "+ T/q của L[i]" phải tự suy |
| 4 + 6 = 10 ≥ 5; q = 32: ≈ 16,5T (s05-06) | Cận trên 10, đếm thật được 5; với 32 từ thì khoảng 16,5 lần T | Vì sao cận lỏng gấp đôi; 16,5T so với gì: **không rút ra được (s05-06)** |

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất (trang, ưu tiên) | Trạng thái | Nhận xét |
|---|---|---|
| s05-03b: M1, dùng 9 999 (ưu tiên 1) | **Làm trên s05-03b, chưa đồng bộ** | s05-00 và s05-01 vẫn ghi 10 000, nên mâu thuẫn chuyển sang giữa các trang |
| s05-03b: M2, nguồn của 8,2 ms và 10 ms của TRỘN (ưu tiên 1) | **Một nửa** | Có "1 250 byte: 1 khối", nhưng không nêu kích thước khối và không có thanh TRỘN 10 ms. Sinh viên vẫn thấy 8,2 ms = 8,2 ms ở lec12-s04-05 |
| s05-03b: khởi tạo, duy trì (ưu tiên 1) | **Một phần** | Có dòng duy trì nhưng chỉ nói "chỉ ghi Z[t]", chưa nói vì sao Z[t] đúng. Vẫn thiếu khởi tạo, và "đúng" vẫn chưa định nghĩa |
| s05-03b: tính đúng của KHÔNG; hình điểm hòa vốn; tách trang cài đặt (ưu tiên 1) | Chưa | Dòng "KHÔNG" còn bỏ bước B_null |
| s05-06: base = [2, 4]; (1); "Trực quan"; hình bậc thang (ưu tiên 2) | Chưa | Đây là lỗi nặng nhất còn lại |
| s05-01: bài toán, ứng dụng, tính chất, hình TRỘN cạnh hàng bit (ưu tiên 3) | Chưa | Nhãn hiện là "đúng một bit 1", vẫn chỉ là nhãn, chưa thành câu tính chất |
| s05-05: VÀ/HOẶC, máy tìm kiếm (ưu tiên 4) | **Làm một phần, tốt** | Có "k = q: VÀ, dễ rỗng; k = 1: HOẶC". Thiếu vế "HOẶC trả quá nhiều" và ứng dụng |
| s05-05: cách giữ bất biến (ưu tiên 4) | **Một phần** | Mới có lý do cho nhánh "bằng nhau"; thiếu nhánh "chỉ ở L" và khởi tạo |
| s05-02, s05-03: ĐẾM, ý tưởng trước mã giả, bit đệm, nhãn, tiêu đề (ưu tiên 5) | Chưa | Tiêu đề vẫn "Ba truy vấn" cho hai câu hỏi |
| s05-04: số 64, danh sách = vị trí bit 1, TRUY-VẤN-ĐẢO, ms (ưu tiên 6) | Chưa | |
| s05-07: chuyển lên, đổi câu hỏi (ưu tiên 7) | Chưa | Xem chỗ đính chính bên dưới: theo NT-DSFA-14, vị trí hiện tại là đúng |
| s05-00: dòng phụ có lý do | Chưa | |

**Đính chính đề xuất lần trước:** NT-DSFA-14 đặt bài tập *cuối mạch*, nên lec12-s05-07 đang đứng đúng chỗ. Không nên chuyển lên. Thay vào đó nên làm hai việc:
- thêm một câu cho chỉ mục đảo và cho "k trong q";
- thêm dòng trỏ tới 12.13 và 12.15 ở mạch 7.

---

## Đối chiếu trình tự NT-DSFA-14

Tôi coi phép toán trên bitmap là thuật toán chính. Truy vấn chỉ mục đảo và TRỘN-LẦN-LƯỢT là thuật toán phụ (cải tiến bằng heap nằm ở lec12-s07-09).

### Thuật toán chính: phép toán trên bitmap

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | **Ngầm** | s05-01 | Chỉ có "Nhắc lại: TRỘN"; thiếu đầu vào, đầu ra |
| Ví dụ | Có | s05-01 | Finance ∧ "= 80 000" → Singh |
| Ứng dụng | **Thiếu** | s05-01 | Chỉ có nhãn góc; lec12-s01-10 đã có "đếm bản ghi thỏa" nhưng không được nhắc |
| Tính chất (có chứng minh) | **Thiếu** | s05-01 | Ba tính chất ở lec12-s04-01 (định danh liên tiếp, số giá trị, phủ định) không được nhắc; "đúng một bit 1" chỉ là nhãn |
| Ý tưởng | **Lệch thứ tự** | s05-02 | Câu "Trực quan" đứng *sau* mã giả |
| Mã giả, hàm con, gọi lại | Có, thiếu | s05-02 | KHÔNG gọi lại VÀ là tốt. Thiếu ĐẾM, nên không trả lời được "mấy bản ghi" |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | **Tốt** | s05-03 | 7 lượt bấm, có trước và sau xóa |
| Cài đặt | **Rất mỏng** | s05-03b | Chỉ một dòng "w bit một từ máy". Mạch 2, 3, 4 đều có trang cài đặt riêng (s02-13, s03-08, s04-04) |
| Bất biến và cách giữ | **Một nửa** | s05-03b | Thiếu khởi tạo; duy trì chưa có lý do; KHÔNG chưa được chứng minh |
| Thời gian; tốt nhất, xấu nhất, trung bình | Có | s05-03b | "mọi trường hợp". Riêng KHÔNG tốn 2–3 lượt, trang chưa nói |
| Bộ nhớ | Sai chỗ | s05-02 | Không nhắc lại ở trang đánh giá |
| Cải tiến | **Thiếu vai** | s05-04 | Chỉ mục đảo không được giới thiệu là cải tiến cho bitmap thưa |
| Bài tập cuối mạch | Có | s05-07 | Đúng chỗ, nhưng chỉ phủ bitmap |

### Thuật toán phụ 1: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Ý tưởng | Có (s05-04) | Không nối với bitmap |
| Mã giả | Một phần (s05-04) | Chỉ có ba lời gọi TRỘN; thiếu thủ tục tra từ, đọc danh sách |
| Độ phức tạp | Một phần (s05-04) | Thiếu q·t_S + Σb_i·t_T, trong khi bảng tổng kết lec12-s06-02 dùng đúng công thức này |

### Thuật toán phụ 2: TRỘN-LẦN-LƯỢT (vòng rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Bài toán, ứng dụng | Có bài toán; **thiếu ứng dụng** (s05-05) | Máy tìm kiếm chỉ có ở lec12-s01-10 |
| Ý tưởng | Ở tiêu đề (s05-05) | Chấp nhận được |
| Mã giả | Tốt (s05-05) | TRỘN-ĐẾM có tên, được gọi lại |
| Ví dụ chạy tay | **Hình tốt, số liệu hỏng** (s05-06) | k = 2 không lọc được gì |
| Bất biến | Một phần (s05-05) | Có lý do một nhánh, thiếu hai nhánh |
| Độ phức tạp | Một phần (s05-06) | Chỉ có trường hợp các danh sách cùng dài; câu "Trực quan" bỏ lửng, không trỏ tới heap ở lec12-s07-09 |

---

## Vấn đề còn lại

- **V1 (lec12-s05-00, lec12-s05-01 và lec12-s05-03b): 10 000 khác 9 999.** Câu hỏi tự kiểm tra ở lec12-s06-04 cũng ghi 9 999. Nên sửa hai trang đầu thành "tới 9 999", hoặc "≈ 10 000 (9 999)".
- **V2 (lec12-s05-03b): "1 khối" thiếu giả thiết, và 8,2 ms chưa có đối thủ.** Số liệu để so đã có sẵn ở lec12-s05-04 nhưng đặt rời: danh sách 5 000 định danh là 64·5 000 = 320 000 bit = 40 000 byte, còn bitmap là 10 000 bit = 1 250 byte. Chỉ cần ghi giả định "khối 4 KB" là sinh viên tự tính được:
  - bitmap: 1 khối, 8,2 ms;
  - danh sách: 10 khối liền, 2·4 + 20·0,1 = 10 ms.
- **V3 (lec12-s05-03b): chỉ thấy một phía của điểm hòa vốn.** Takes với |L₁| + |L₂| = n_r là ca có lợi nhất cho bitmap. Thiếu ca khớp ít, ví dụ 100 + 100: TRỘN 199 < 313.
- **V4 (lec12-s05-03b): dòng "KHÔNG: bù, rồi VÀ với E" bỏ bước B_null** so với mã giả ở lec12-s05-02.
- **V5 (lec12-s05-05 → lec12-s05-06): phần mở đầu vừa sửa lại làm lộ lỗi ví dụ.** lec12-s05-05 nay nói k = q dễ rỗng, k = 1 là HOẶC, ngụ ý k ở giữa mới đáng dùng. Thế mà ngay trang sau, k = 2 cho cùng kết quả với k = 1.
- **V6 (lec12-s05-03b và lec12-s05-04): w = 32 nhưng định danh 64 bit.** Vẫn chưa giải thích.

---

## Đề xuất theo trang

### lec12-s05-00
- Sửa thành "TRỘN tốn tới 9 999 phép so".
- Dòng phụ nên có lý do:
  > ít giá trị → bitmap dày bit 1 · từ khóa hiếm → bitmap gần toàn 0 → danh sách đảo · ít nhất k trong q

### lec12-s05-01
1. Thay "Nhắc lại" bằng **Bài toán**:
   > takes, n_r = 10 000; hai điều kiện, mỗi điều kiện 5 000 định danh. Đầu ra: số bản ghi thỏa (hoặc tập). TRỘN: tới 9 999 phép so.
2. **Ứng dụng** (một dòng, nối với lec12-s01-10):
   > Hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị: chỉ đếm bit 1, không đọc bản ghi.
3. **Tính chất.** Nhắc lại ba tính chất ở lec12-s04-01, mỗi tính chất kèm lựa chọn thiết kế mà nó dẫn tới:
   - định danh liên tiếp → bản ghi j ở cột j;
   - ít giá trị → ít bitmap;
   - phủ định → cần E.

   Đổi nhãn "đúng một bit 1" thành câu:
   > Mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính (cột 4).
4. **Hình đề xuất, 3 lượt bấm:**
   - *lượt 1:* hai danh sách [2, 9] và [9, 12] vẽ kiểu lec12-s04-03, có 2 vòng tròn phép so: 2 với 9, rồi 9 với 9;
   - *lượt 2:* hai hàng 12 bit như hiện nay;
   - *lượt 3:* khung bao 12 cột ghi "1 phép AND".

   Câu chốt dưới hình:
   > TRỘN: số phép theo số khớp; AND: số phép theo n_r/w.

### lec12-s05-02
- Đưa câu ý tưởng lên *trước* mã giả:
  > Ý tưởng. Bit j của mọi bitmap là cùng bản ghi j: một lệnh AND trên từ máy xử lý w bản ghi.
- Thêm hàm con `ĐẾM(Z)`: cộng số bit 1 (popcount) của từng từ.
- Sửa dòng bộ nhớ:
  > (n_A + 1)·n_r bit; có B_null thì (n_A + 2)·n_r.

### lec12-s05-03
- Đổi tiêu đề thành "Ví dụ: hai câu hỏi, ba phép toán".
- Ghi lời giải dạng "ĐẾM(VÀ) = 3" và "ĐẾM(KHÔNG) = 8".
- Đổi nhãn "bỏ VÀ E: 9" thành "không VÀ E: 9 — sai, đếm cả bản ghi 4".
- **Bit đệm:**
  - sau cột 12, vẽ 3 ô xám mờ, ghi "… 20 bit đệm (w = 32)";
  - ở hàng BÙ, các ô đệm thành 1; ở hàng KHÔNG, chúng về 0 vì E có 0 ở phần đệm.

  Như vậy E có hai vai trò nhìn thấy được.

### lec12-s05-03b (sửa trước nhất trong phần bitmap)
- **Bảng tính đúng**, đủ bốn dòng:
  - *khởi tạo:* t = 0, chưa từ nào;
  - *bất biến:* Z[1..t] = X[1..t] AND Y[1..t];
  - *duy trì:* vòng t chỉ đọc X[t], Y[t] và chỉ ghi Z[t]; các bit trong một từ độc lập;
  - *KHÔNG:* bit j = 1 ⇔ bản ghi j tồn tại (nhờ E), không rỗng (nhờ bù B_null), không thỏa X (nhờ bù).
- Thêm dòng bộ nhớ, và ghi rõ KHÔNG tốn 2–3 lượt ⌈n_r/w⌉.
- **Hình điểm hòa vốn:**
  - trục ngang |L₁| + |L₂| từ 0 tới 10 000, trục dọc là số phép;
  - đường TRỘN chéo lên; đường bitmap nằm ngang ở 313;
  - hai vùng ghi "TRỘN rẻ hơn" và "bitmap rẻ hơn";
  - chấm takes ở 9 999, chấm "100 + 100 → 199".
- **Hai thanh ms**, cùng kiểu lec12-s01-08:
  - bitmap: 8,2 ms, ghi "1 250 byte ≤ khối 4 KB (giả định)";
  - TRỘN: 10 ms, ghi "5 000 × 8 byte = 40 000 byte ≈ 10 khối".
- Lưu ý cài đặt (tách thành trang riêng nếu được):
  - bit j ở từ ⌈j/w⌉;
  - phần đệm của E luôn bằng 0;
  - đếm bằng popcount;
  - xóa bản ghi j thì tắt bit j ở E.

### lec12-s05-04
- Ngay sau "64m < n_r", ghi "(mỗi định danh 64 bit)". Cuối dòng takes ghi "→ takes: bitmap gọn hơn".
- **Nêu vai cải tiến:**
  - thêm hàng nhỏ "bitmap của clean: 1 0 1", mũi tên "chỉ giữ vị trí bit 1" chỉ tới [1, 3];
  - câu chốt: "danh sách đảo = bitmap chỉ ghi vị trí bit 1".
- Thêm thủ tục `TRUY-VẤN-ĐẢO`:
  1. tra từ điển;
  2. đọc mỗi danh sách liền, 1 định vị;
  3. TRỘN.

  Kèm công thức q·t_S + Σb_i·t_T, để lec12-s06-02 có chỗ dựa.

### lec12-s05-05
- Viết đủ hai vế, kèm ứng dụng:
  > Máy tìm kiếm, 3 từ: k = 3 là VÀ, dễ rỗng; k = 1 là HOẶC, trả quá nhiều; tài liệu chứa 2 trong 3 từ vẫn đáng trả.
- Đặt cách giữ bất biến ngay cạnh dòng bất biến, đủ ba nhánh:
  - *bằng nhau:* +1, vì L[i] tăng nghiêm ngặt (đã có);
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên;
  - *chỉ ở L:* u không có trong D, nên không có trong L[1..i−1]; số lần là 1.

### lec12-s05-06 (sửa trước nhất trong cả mạch)
- **Đổi base thành [2, 4].**
  - Trộn với clean vẫn 2 phép so.
  - Trộn với base: so 1–2, 2–2, 3–4, rồi chép 4; vẫn 3 phép so. T = 6 và dòng "10 ≥ 5" giữ nguyên.
  - Kết quả: **k = 2 → {1, 2}**; ô 3 và ô 4 mỗi ô một chấm, tô mờ, nhãn "< 2: bỏ"; k = 1 → {1, 2, 3, 4}; k = 3 → ∅.
- Sửa đồng bộ:
  - lec12-s05-04: thẻ 3 "clean", thêm thẻ 4 "base", "data OR base = [1, 2, 4]";
  - lec12-s07-08 và lec12-s07-09b.
- Chú thích (1):
  > Lần i so tới |D| + |L[i]| ≤ (i − 1)T/q + T/q = iT/q.
- **Hình bậc thang:** q − 1 thanh ngang dài 2T/q, 3T/q, …, T, tạo thành một nửa tam giác. Với ví dụ là hai thanh dài 4 và 6, trong mỗi thanh tô đậm phần đã dùng thật (2 và 3). Sinh viên thấy được cả công thức lẫn lý do cận lỏng gấp đôi.
- Viết nốt câu "Trực quan":
  > → L(x₁) bị so lại q − 1 lần; q = 32: ≈ 16,5T. Cải tiến: heap, O(T log q), Bài 12.15 (lec12-s07-09).

### lec12-s05-07
- Giữ vị trí cuối mạch.
- Câu (a): "Vì sao E = HOẶC của mọi bitmap giá trị? Dùng tính chất một bit 1 mỗi bản ghi."
- Câu (b): "Có giá trị rỗng thì (a) thiếu bản ghi nào; sửa bằng B_null."
- Thêm câu nhanh: "Từ có trong 5 000 của 10⁶ tài liệu: bitmap hay danh sách?"
- Thêm dòng trỏ tới 12.13 và 12.15 ở mạch 7.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-06:** base = [2, 4] và sửa đồng bộ; viết rõ (1); viết nốt "Trực quan"; hình bậc thang.
2. **lec12-s05-03b:**
   - bảng tính đúng đủ bốn dòng và tính đúng của KHÔNG;
   - hình điểm hòa vốn;
   - hai thanh 8,2 ms và 10 ms, có giả định khối 4 KB;
   - thêm B_null vào dòng KHÔNG.
3. **lec12-s05-01, lec12-s05-00:** bài toán, ứng dụng, tính chất, hình TRỘN cạnh AND; đồng bộ 9 999.
4. **lec12-s05-05:** "HOẶC trả quá nhiều" kèm máy tìm kiếm; hai nhánh còn lại của cách giữ bất biến.
5. **lec12-s05-02, lec12-s05-03:** ĐẾM; ý tưởng lên trước mã giả; bit đệm; nhãn "bỏ VÀ E"; tiêu đề.
6. **lec12-s05-04:** số 64; danh sách = vị trí bit 1; TRUY-VẤN-ĐẢO và công thức ms.
7. **lec12-s05-07:** đổi câu hỏi; thêm câu cho chỉ mục đảo; trỏ tới mạch 7.

---

## Chấm điểm

Bản sửa bỏ được mâu thuẫn ngay trong lec12-s05-03b và cho số 8,2 ms một nguồn, nên "Liên kết ví dụ–toán" tăng nửa điểm. Các bước khác (dòng duy trì, VÀ/HOẶC, lý do của một nhánh TRỘN-ĐẾM) có hướng đúng nhưng còn nửa chừng. Ba mục ưu tiên lớn nhất (ví dụ k = 2, bài toán và ứng dụng ở lec12-s05-01, tính đúng của KHÔNG) chưa sửa, nên các tiêu chí khác giữ nguyên.

"Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên, vì mục Kể lại còn nhiều chỗ "không rút ra được" ở lec12-s05-01, s05-03b, s05-04 và s05-06. "Liên kết ví dụ–toán" cũng chưa thể từ 9 trở lên, vì ý 3 còn hổng ở số 64, kích thước khối và q = 32.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 8 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 5: Chỉ mục bitmap và chỉ mục đảo (lec12-s05-00 → lec12-s05-07)

## Tóm tắt

Bản sửa làm tốt ba đề xuất về hình và mã giả:
- hàm con `TRỘN-ĐẾM` có tên (lec12-s05-05);
- danh sách D vẽ thành ba hàng xếp chồng, mỗi hàng ghi số phép so (lec12-s05-06);
- ví dụ bitmap chia hai vùng "trước xóa" và "sau xóa" (lec12-s05-03).

Bản sửa cũng thêm vài chi tiết đúng hướng: số khối mỗi bitmap, chú thích vào/ra cho `VÀ`, số hạng "−1" trong số phép so, và một phép so dung lượng trên takes.

Phần lớn đề xuất về **ý đồ, ứng dụng, tính chất, cài đặt, đánh giá và cải tiến** chưa được thực hiện. Trang lec12-s05-01 gần như giữ nguyên. Trang lec12-s05-04 vẫn dồn quá nhiều việc. Trang lec12-s05-07 không đổi. Lần đọc này còn thấy ba lỗi mới:
- ví dụ k = 2 cho cùng kết quả với k = 1, nên không cho thấy "ít nhất k" lọc được gì;
- nhãn "xấu nhất" gắn cho trường hợp các danh sách cùng dài là sai;
- hàng "KHÔNG" trong hình không khớp với mã giả `KHÔNG`.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 8 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh đã xếp, và TRỘN tìm giao, hợp, hiệu. Trên takes, hai danh sách 5 000 phần tử tốn tới 10 000 phép so (lec12-s05-00, lec12-s05-01). Phần này viết mỗi tập định danh thành một hàng bit, mỗi bản ghi một ô. Khi đó phép giao, phép hợp làm theo từng từ máy, chỉ tốn 313 phép AND, và mỗi bitmap chỉ chiếm 1 khối (lec12-s05-02). Với từ khóa hiếm, hàng bit gần như toàn 0, nên ta lưu danh sách đảo và quay lại dùng TRỘN (lec12-s05-04). Cuối cùng là bài toán "ít nhất k trong q từ khóa", giải bằng cách trộn lần lượt và cộng dồn số lần (lec12-s05-05, lec12-s05-06).

**Không rút ra được từ trang chiếu:**
- Hai điều kiện nào trên takes mỗi điều kiện khớp 5 000 bản ghi (lec12-s05-01).
- Hệ "phân tích dữ liệu" dùng phép toán này để làm gì. Trang chỉ có nhãn góc, không nói là để đếm bản ghi thỏa nhiều điều kiện (lec12-s05-01).
- Vì sao "ít giá trị" lại hợp với bitmap. Trang không nói rằng thuộc tính ít giá trị thì mỗi bitmap có nhiều bit 1. Sinh viên phải tự ghép dòng phụ ở lec12-s05-00 với điều kiện 64m < n_r ở lec12-s05-04.
- Vì sao máy tìm kiếm cần "ít nhất k". Câu "k = q: quá ít; k = 1: quá nhiều" không nói k = q là VÀ, k = 1 là HOẶC, cũng không nói "quá ít" hại ở chỗ nào (lec12-s05-05). Mạch 7 (lec12-s07-08) lại có câu rõ hơn: "k = q: VÀ, quá ít; k = 1: HOẶC, quá nhiều".

### 2. Từng phương pháp

**a) Chỉ mục bitmap (cấu trúc), lec12-s05-01**
- *Ý tưởng:* mỗi giá trị của thuộc tính có một hàng bit. Ô j bằng 1 khi bản ghi j còn tồn tại và có giá trị đó.
- *Cách dựng:* duyệt 12 giảng viên. Ở hàng Finance, ghi 1 tại cột 2 (Wu) và cột 9 (Singh), các cột khác ghi 0.
- *Vì sao giải được vấn đề:* bản ghi j luôn nằm ở cột j. Vì vậy giao hai tập là AND theo cột, không cần so từng cặp định danh.
- *Khác TRỘN:* TRỘN chỉ lưu các định danh khớp. Bitmap lưu một bit cho mọi bản ghi.
- **Không rút ra được (lec12-s05-01):**
  - Định nghĩa nói "mỗi giá trị a", nhưng hình có hàng "theo khoảng lương". Trang không nói bitmap có thể dựng theo khoảng.
  - Nhãn "mỗi cột một bit 1" nói điều gì và dùng vào việc gì.

**b) VÀ, HOẶC, lec12-s05-02**
- *Ý tưởng:* cắt hàng bit thành các từ máy w bit. Mỗi phép AND hoặc OR của máy xử lý w bản ghi cùng lúc.
- *Từng bước:* AND từ thứ nhất của X với từ thứ nhất của Y, ghi vào Z. Làm tiếp cho từ thứ hai, cho tới từ thứ ⌈n_r/w⌉. HOẶC làm y như vậy với OR.
- *Vì sao giải được:* số phép chỉ phụ thuộc số từ, không phụ thuộc số bản ghi khớp. Với takes là 313 phép, và mỗi bitmap vừa một khối.
- **Không rút ra được (lec12-s05-02):**
  - Khi nào TRỘN rẻ hơn, tức điểm hòa vốn.
  - Đếm số bit 1 của Z thế nào, trong khi ví dụ hỏi "mấy bản ghi?".
  - Đi từ Z tới định danh và tới khối cần đọc thế nào.
  - Ký hiệu X[t] chỉ *từ* thứ t, còn B_a[j] ở trang trước chỉ *bit* thứ j. Cùng một kiểu ngoặc mà nghĩa khác nhau.

**c) KHÔNG, lec12-s05-02 và lec12-s05-03**
- *Từng bước:* đảo từng bit của X. Sau đó AND với bitmap tồn tại E để bỏ bản ghi đã xóa. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao cần E:* lec12-s05-03 cho thấy rõ. Bản ghi 4 đã xóa, đảo xong thành 1. Nếu bỏ bước AND với E thì đếm ra 9 thay vì 8.
- **Không rút ra được:**
  - Vì sao bản ghi có giá trị rỗng "không trả" (lec12-s05-02).
  - Nhãn "12 bit: 1 từ máy" ở lec12-s05-03 đặt ra câu hỏi: 20 bit thừa của từ 32 bit, đảo xong cũng thành 1, thì xử lý ra sao.

**d) Chỉ mục đảo và truy vấn, lec12-s05-04**
- *Ý tưởng:* mỗi từ khóa giữ một danh sách tài liệu chứa nó, xếp tăng.
- *Từng bước:* tra q từ, mỗi danh sách tốn một lần định vị. Sau đó TRỘN với ∩ cho AND, ∪ cho OR, ∖ cho AND NOT.
- *Vì sao giải được:* với từ hiếm (10³ trong 10⁶ tài liệu), danh sách cần 64 000 bit, còn bitmap cần 10⁶ bit. Trên takes (m = 5 000) thì ngược lại, bitmap gọn hơn.
- *Khác bitmap:* chỉ lưu vị trí khớp, và quay lại dùng TRỘN.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 ở đâu ra.
  - "Tra" là tra trong cấu trúc nào.
  - Thời gian của một truy vấn tính bằng ms.

**e) TRỘN-ĐẾM và TRỘN-LẦN-LƯỢT, lec12-s05-05 và lec12-s05-06**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D. Mỗi định danh trong D mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy danh sách đầu, mỗi định danh có số lần 1.
  2. TRỘN-ĐẾM D với danh sách kế. Định danh có ở cả hai thì số lần cộng 1. Định danh chỉ có ở danh sách mới thì số lần là 1. Định danh chỉ có ở D thì giữ nguyên.
  3. Sau danh sách cuối, xuất các định danh có số lần ≥ k.
- *Vì sao đúng:* có bất biến "sau lần i, số lần của u là số danh sách trong L[1..i] chứa u". Lý do bước "bằng nhau" chỉ cộng 1 nằm trong chú thích "L chứa u nhiều nhất một lần". Trang không có lập luận ba nhánh đặt cạnh bất biến.
- *Khác TRỘN:* mỗi định danh mang thêm bộ đếm, và q danh sách được gộp theo từng cặp.
- **Không rút ra được:**
  - Ví dụ không cho thấy "ít nhất 2" khác "ít nhất 1" ở chỗ nào: k = 2 và k = 1 đều ra cả ba định danh (lec12-s05-06).
  - Có cách nào tốt hơn hay không (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| B_a[j] = 1 (s05-01) | Ô j của hàng a bật khi bản ghi j còn tồn tại và có giá trị a | — |
| 5 000 + 5 000 = 10 000 (s05-01) | TRỘN so nhiều nhất bằng tổng độ dài hai danh sách | Điều kiện nào cho ra 5 000: **không rút ra được (s05-01)**. Lệch với "−1" ở s05-04, nên đúng ra là 9 999 |
| (n_A + 1)·n_r bit (s05-02) | n_A hàng, mỗi hàng n_r bit, cộng thêm một hàng | "+1" là E, và có B_null thì thành +2: **không rút ra được chắc chắn (s05-02)** |
| X = các từ 1…⌈n_r/w⌉ (s05-02) | Hàng bit cắt thành các từ w bit | Phần đệm của từ cuối: **không rút ra được (s05-02)** |
| ⌈10 000/32⌉ = 313 ≪ 10 000 (s05-02) | (1) số phép AND, như nhau với mọi đầu vào. (2) số phép so tối đa của TRỘN | Hai đơn vị khác nhau. Chưa tính đếm bit và lấy định danh |
| ⌈10 000/(8·4096)⌉ = 1 (s05-02) | Mỗi bitmap vừa một khối | 8 là số bit một byte, 4096 là số byte một khối: **không rút ra được (s05-02)**. Không mạch nào trước đó cho kích thước khối tính bằng byte. Hệ quả "VÀ đọc 2 khối, 8,2 ms" cũng không được viết ra |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách m định danh gọn hơn hàng n_r bit khi m nhỏ | Vì sao là 64: **không rút ra được (s05-04)**. Dòng takes không ghi kết luận "bitmap gọn hơn" |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Trộn một lần, mỗi danh sách định vị một lần | Thời gian tính bằng ms không có |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn thứ i, D dài (i−1)T/q cộng L[i] dài T/q, rồi cộng theo cấp số | Giả thiết "rời nhau" không được nói ra. Nhãn "xấu nhất" sai (xem lec12-s05-06 bên dưới) |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận 10, thực tế 5 phép so. Với 32 từ, mỗi định danh bị so khoảng 16 lần | Vì sao chọn q = 32, và kết luận rút ra là gì: **không rút ra được (s05-06)** |

---

## Các đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s05-00 | Câu dẫn hai vế | **Một phần** | Đã có "ít giá trị: bitmap · từ khóa hiếm: danh sách đảo". Chưa nêu tiêu chí chọn (mật độ bit 1) |
| s05-01 | Nêu hai điều kiện cụ thể cho 5 000 | Chưa | |
| s05-01 | Thêm "bitmap theo khoảng" | Chưa | Hàng "theo khoảng lương" vẫn mâu thuẫn với "mỗi giá trị a" |
| s05-01 | Đổi "mỗi cột một bit 1" thành Tính chất và viền một cột | Chưa | |
| s05-01 | Thêm dòng ứng dụng | Chưa | Vẫn chỉ có nhãn góc |
| s05-01 | Hình TRỘN đặt cạnh hàng bit | Chưa | |
| s05-02 | Thêm vào/ra | **Một phần** | Có chú thích "vào: X, Y dài nᵣ bit; ra: Z" trong `VÀ`. Tốt |
| s05-02 | Thêm `ĐẾM`, `LẤY-ĐỊNH-DANH`, `BÙ` | Chưa | |
| s05-02 | Giải thích "+1" và cho số ví dụ | **Một phần** | Thêm (3) "khối mỗi bitmap = 1", đi được nửa đường tới số "2 khối" ở lec12-s06-01. Nhưng 4096 không được giải thích và "+1" vẫn chưa rõ |
| s05-02 | Hình điểm hòa vốn | Chưa | |
| s05-02 | Chuyển phần đánh giá ra sau ví dụ | Chưa | |
| s05-03 | Sửa tiêu đề "ba truy vấn" | Chưa | |
| s05-03 | Lời giải hiện ở lượt bấm riêng | **Một phần** | Lời giải đã ở lượt bấm 1 và 3. Vẫn nằm cùng dòng câu hỏi, không ghi `ĐẾM(...) = 3` |
| s05-03 | Hai khung trước/sau xóa | **Đã làm, tốt** | Có vạch đứt, nhãn "trước xóa"/"sau xóa" và hàng E mới. Còn sót: bốn hàng đầu vào vẫn bị gạch tại chỗ |
| s05-03 | Vẽ bit đệm | Chưa | |
| Trang mới | Cài đặt và đánh giá bitmap | Chưa | |
| s05-04 | Giải thích 64 | Chưa | |
| s05-04 | Trình bày như cải tiến cho bitmap thưa; quy tắc n_A > 64 | Chưa | Có thêm dòng takes m = 5 000, cho thấy bitmap gọn hơn trên takes. Hữu ích |
| s05-04 | Tách trang, thêm công thức thời gian | Chưa | Sửa đúng "−1" |
| s05-05 | Ứng dụng và ví dụ mở đầu | Chưa | |
| s05-05 | Hàm con `TRỘN-ĐẾM` | **Đã làm, tốt** | Ba nhánh khớp ba trường hợp, `TRỘN-LẦN-LƯỢT` gọi lại hàm này |
| s05-05 | Cách giữ bất biến | **Một phần** | Lý do then chốt nằm trong chú thích mã, chưa thành lập luận |
| s05-06 | D thành ba hàng | **Đã làm, tốt** | Ảnh cuối giữ được lịch sử, mỗi hàng có số phép so, phép so đánh số đúng |
| s05-06 | Nói rõ giả thiết xấu nhất, hình bậc thang, tốt nhất, bộ nhớ | **Một phần, sai** | Có chữ "(xấu nhất)" nhưng gắn sai chỗ. Chưa có các mục còn lại |
| s05-06 | Trỏ tới cải tiến bằng heap | Chưa | |
| s05-07 | Gợi ý nối với tính chất; thêm câu về chỉ mục đảo | Chưa | Trang không đổi |

Khoảng 4 trên 26 đề xuất được làm trọn, 7 đề xuất làm một phần. Các sửa đổi tập trung vào hình và mã giả. Phần mở bài và phần đánh giá gần như chưa được đụng tới.

---

## Đối chiếu trình tự NT-DSFA-14

### Thuật toán chính 1: phép toán trên bitmap

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | Ngầm | s05-01 | Chỉ có "Nhắc lại: TRỘN". Không có đầu vào, đầu ra của bài toán |
| Ví dụ | Có | s05-01 | Finance ∧ = 80 000 → Singh, khối 3 |
| Ứng dụng | **Thiếu** | s05-01 | Chỉ có nhãn góc "phân tích dữ liệu" |
| Tính chất (có chứng minh) | **Thiếu** | s05-01 | "mỗi cột một bit 1" chỉ là nhãn, không phát biểu, không chứng minh |
| Ý tưởng | Có | s05-01 | |
| Mã giả có hàm con, gọi lại | Có, thiếu | s05-02 | `KHÔNG` gọi lại `VÀ`, tốt. Thiếu `ĐẾM`. "bù" chưa có tên |
| Ví dụ chạy tay ngay sau mã giả | **Lệch** | s05-03 | Phần đánh giá (313, 1 khối) chen giữa mã giả và ví dụ |
| Hiện dần theo lượt bấm | Có | s05-03 | |
| Cài đặt | **Thiếu hẳn** | — | Mạch 2, 3, 4 đều có trang cài đặt |
| Bất biến và cách giữ | **Thiếu** | — | |
| Thời gian, bộ nhớ; tốt nhất/xấu nhất/trung bình | Một phần | s05-02 | Không nói "mọi trường hợp như nhau". Không có thời gian tính bằng ms |
| Cải tiến | **Thiếu** | s05-04 | Chỉ mục đảo không được đặt vào vai cải tiến khi bitmap thưa |
| Bài tập | Có, sai chỗ | s05-07 | Nằm sau hai thuật toán khác |

### Thuật toán phụ: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Ý tưởng | Có | s05-04 | |
| Mã giả | Một phần | s05-04 | Chỉ có ba lời gọi TRỘN, thiếu bước tra từ và đọc danh sách |
| Độ phức tạp | Một phần | s05-04 | Có số phép so và số lần định vị. Thiếu q·t_S + Σb_i·t_T, công thức mà lec12-s06-02 dùng |

### Thuật toán chính 2: TRỘN-LẦN-LƯỢT

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | Có | s05-05 | |
| Ví dụ trước mã giả | **Thiếu** | — | |
| Ứng dụng | **Thiếu** | — | lec12-s01-10 có "máy tìm kiếm · 2 trong 3 từ khóa" nhưng không được nhắc lại |
| Tính chất | **Thiếu** | — | "Danh sách tăng nghiêm ngặt nên chứa u nhiều nhất một lần" chỉ nằm trong chú thích |
| Ý tưởng, mã giả | Có, tốt | s05-05 | |
| Ví dụ chạy tay ngay sau, hiện dần | Có, tốt | s05-06 | Nhưng ví dụ không phân biệt k = 2 với k = 1 |
| Cài đặt | **Thiếu** | — | |
| Bất biến và cách giữ | Một nửa | s05-05 | |
| Thời gian, bộ nhớ; tốt nhất/xấu nhất | Một phần, sai nhãn | s05-06 | |
| Cải tiến | **Thiếu** | — | Heap nằm ở lec12-s07-09 mà không được trỏ tới |
| Bài tập | **Thiếu** | s05-07 | |

---

## Vấn đề còn lại và đề xuất theo trang

### lec12-s05-00
- Dòng phụ đã có hai vế. Nên thêm **lý do chọn**: "ít giá trị → mỗi bitmap nhiều bit 1 → bitmap; từ khóa hiếm → bitmap gần toàn 0 → danh sách". Câu này chính là trục của cả mạch.
- *Nit:* "tới 10 000 phép so" lệch với "|L₁| + |L₂| − 1" ở lec12-s05-04. Có thể ghi "≈ 10 000".

### lec12-s05-01 (trang cần sửa trước nhất)

Trang này gần như giữ nguyên, trong khi nó gánh ba bước bài toán, ứng dụng và tính chất. Đề xuất cụ thể:

1. Đổi "Nhắc lại" thành bài toán có số liệu thật: "takes: semester = Fall (≈ 5 000) và grade ∈ {A, A−} (≈ 5 000, giả định): TRỘN ≤ 9 999 phép so". Nên chọn semester vì lec12-s06-04 sẽ hỏi lại thuộc tính này.
2. Thêm **Ứng dụng:** "hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị; chỉ cần đếm bit 1, không đọc bản ghi".
3. Thêm một câu: "bitmap theo khoảng: mỗi khoảng giá trị một bitmap". Câu này khớp với bài 12.13 ở lec12-s07-06.
4. Đổi nhãn "mỗi cột một bit 1" thành **Tính chất:** "mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính". Viền đậm cột 4 (0 ở hàng < 80 000, 1 ở hàng ≥ 80 000). Sinh viên sẽ dùng tính chất này ở bài lec12-s05-07.
5. **Hình đề xuất, 3 lượt bấm:**
   1. Bên trái, hai danh sách [2, 9] và [9, 12] với 3 vòng tròn số phép so, cùng kiểu hình ở lec12-s04-03.
   2. Bên phải, cùng hai tập viết thành hai hàng 12 bit.
   3. Một khung bao cả 12 cột, ghi "1 phép AND". Ô 9 viền đậm.

   Sinh viên tự thấy "3 phép so so với 1 phép AND". Đây là ý của cả mạch, thu nhỏ trên 12 bản ghi.

### lec12-s05-02
- **Số 4096 rơi từ trên trời xuống.** Ghi "khối 4 KB = 8·4096 bit". Sau đó viết hệ quả:

  > VÀ trên takes đọc 2 khối: 2(t_S + t_T) = 8,2 ms. Danh sách 5 000 định danh × 64 bit = 320 000 bit ≈ 10 khối, nên TRỘN đọc 2·4 + 20·0,1 = 10 ms.

  Như vậy bitmap thắng cả về số phép CPU lẫn số khối đọc. Đây cũng là nguồn của số "313 AND · 2 khối" ở lec12-s06-01.
- Ghi rõ "(n_A + 1)·n_r: n_A bitmap giá trị + 1 bitmap E (thêm 1 nếu có B_null)". Ví dụ: lương theo 2 khoảng tốn 3·12 = 36 bit.
- Phân biệt ký hiệu: B_a[j] là bit, X[t] là từ. Có thể viết "từ_X[t]" hoặc thêm chú thích "X[t]: từ thứ t".
- Thêm `BÙ(X)`, `ĐẾM(Z)` (cộng số bit 1 của từng từ) và `LẤY-ĐỊNH-DANH(Z)` (j = (t−1)·w + vị trí bit; khối ⌈j/f_r⌉). Ví dụ ở lec12-s05-03 hỏi "mấy bản ghi?" nên cần `ĐẾM`.
- Câu "khớp ít hay nhiều" vẫn chưa dẫn tới kết luận nào. Thêm **hình điểm hòa vốn**:
  - Trục ngang: |L₁| + |L₂| từ 0 tới 10 000.
  - Đường TRỘN chéo lên. Đường bitmap nằm ngang ở 313.
  - Hai đường cắt nhau ở khoảng 313. Vùng trái ghi "TRỘN rẻ hơn", vùng phải ghi "bitmap rẻ hơn".

  Hình này dẫn thẳng sang lec12-s05-04.
- Chuyển hàng công thức 313, (3) và hình điểm hòa vốn sang một trang đánh giá đặt sau lec12-s05-03.

### lec12-s05-03
- Tiêu đề vẫn ghi "ba truy vấn" trong khi trang chỉ có hai. Đổi thành "Ví dụ: hai truy vấn và một phản ví dụ".
- **Mới:** hàng đặt tên "KHÔNG" chỉ là bước bù. Theo mã giả, `KHÔNG` gồm bù rồi VÀ với E. Đề xuất đổi tên hàng thành "BÙ(Comp. Sci.)", hàng cuối thành "KHÔNG = BÙ VÀ E". Như vậy tên hàng khớp từng dòng mã giả.
- Bốn hàng đầu vào vẫn bị gạch bit 4 ngay tại chỗ, trong khi hàng VÀ "trước xóa" vẫn giữ bit 4 = 1. Ở ảnh cuối, sinh viên khó biết hàng VÀ được tính từ dữ liệu nào. Đề xuất: giữ nguyên các hàng đầu vào, và ở vùng "sau xóa" vẽ lại riêng hàng Comp. Sci. (bit 4 vẫn 0) cùng E mới.
- Lời giải nên ghi "ĐẾM(VÀ) = 3" và hiện sau khi hàng VÀ đã hiện. Cần kiểm thứ tự lượt bấm giữa chữ và 6 lớp hình: lời giải ở lượt bấm 1 có thể hiện trước khi hàng HOẶC/VÀ xuất hiện.
- Vẽ 20 ô xám mờ sau cột 12, ghi "bit đệm":
  - ở hàng BÙ, các ô này thành 1;
  - ở hàng VÀ với E, chúng về 0 vì E có 0 ở phần đệm.

  Khi đó E có hai vai trò nhìn thấy được.

### Trang mới sau lec12-s05-03: "Cài đặt và đánh giá phép toán bitmap"
- **Bảng "Điểm | Lưu ý"**, cùng mẫu với lec12-s04-04:
  - gói bit vào từ 64 bit;
  - bit j nằm ở từ ⌈j/w⌉;
  - bit đệm của E luôn bằng 0;
  - xóa bản ghi thì xóa bit ở E và ở bitmap giá trị;
  - đếm bằng popcount.
- **Bất biến:** "sau t vòng, Z[1..t] bằng X op Y trên t·w bit đầu". Với KHÔNG: "bit j = 1 ⇔ bản ghi j tồn tại, không rỗng, không thỏa X".
- **Chi phí:** tốt nhất = xấu nhất = trung bình = ⌈n_r/w⌉ phép; 2 khối; (n_A + 1)·n_r bit. Đặt cạnh TRỘN: min tới |L₁| + |L₂| − 1 phép so.

### lec12-s05-04
- Ghi "mỗi định danh là số nguyên 64 bit" ngay sau "64m < n_r". Sau dòng takes, ghi kết luận "takes: bitmap gọn hơn".
- Đặt chỉ mục đảo vào vai **cải tiến khi bitmap thưa**. Thêm một hàng nhỏ: bitmap của clean là `1 0 1`, mũi tên "giữ vị trí bit 1" dẫn tới [1, 3]. Câu chốt: danh sách đảo là bitmap chỉ ghi các vị trí bit 1.
- Thêm quy tắc cho cả thuộc tính: tổng danh sách 64·n_r bit, tổng bitmap n_A·n_r bit, nên danh sách gọn hơn khi n_A > 64. Câu này trả lời trực tiếp dòng phụ của lec12-s05-00.
- Tách trang. Trang thứ hai là thủ tục `TRUY-VẤN-ĐẢO(x₁, x₂, ⊙)`: tra từ điển, đọc mỗi danh sách liền (1 định vị), rồi TRỘN, kèm công thức q·t_S + Σb_i·t_T. Ví dụ: 2 danh sách, mỗi danh sách 1 khối, mất 8,2 ms.

### lec12-s05-05
- Thêm **ứng dụng và ví dụ mở đầu**, dùng lại câu của lec12-s07-08: "máy tìm kiếm, 3 từ: k = 3 là VÀ, trả rỗng; k = 1 là HOẶC, trả mọi tài liệu; tài liệu chứa 2 trong 3 từ vẫn đáng trả".
- Đặt **cách giữ bất biến** cạnh dòng bất biến, ba dòng ứng với ba nhánh:
  - *khởi tạo:* đúng với i = 1;
  - *bằng nhau:* L[i] chứa u đúng một lần, nên cộng 1;
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên. *Chỉ ở L:* L[1..i−1] không chứa u, nên số lần là 1.

### lec12-s05-06
- **Ví dụ k = 2 không phân biệt được với k = 1 (lỗi mới).** Với data [1, 2], clean [1, 3], base [2, 3], mỗi định danh nằm đúng trong 2 danh sách, nên "≥ 2: xuất cả ba" trùng với HOẶC. Sinh viên không thấy "ít nhất k" lọc được gì.
  - **Đề xuất:** đổi base thành [2, 4], tức tài liệu 3 chỉ còn "clean" và có thêm tài liệu 4 chỉ chứa "base".
  - Kết quả: k = 3 cho ∅, k = 2 cho {1, 2}, k = 1 cho {1, 2, 3, 4}.
  - T = 6 và số phép so 2 + 3 = 5 giữ nguyên, vì lần hai so 1–2, 2–2, 3–4 rồi chép phần còn lại 4. Dòng "10 ≥ 5" vì vậy không đổi.
  - Cần sửa đồng bộ thẻ tài liệu và dòng "data OR base = [1, 2, 4]" ở lec12-s05-04, cùng lời giải ở lec12-s07-08 và lec12-s07-09b.
- **Nhãn "xấu nhất" sai bản chất (lỗi mới).** Lần trộn thứ i tốn tới ℓ₁ + … + ℓᵢ phép so. Nếu danh sách đầu chiếm gần hết T, mỗi lần trộn tốn ≈ T, tổng ≈ (q−1)·T. Với q = 32, con số này là 31T, lớn hơn 16,5T. Chính dòng "Trực quan. L(x₁) nằm trong D suốt q − 1 lần trộn" của trang cũng chỉ về trường hợp này.
  - **Đề xuất:** ghi "(1) các danh sách cùng dài T/q và rời nhau". Thêm một dòng "xấu nhất: danh sách đầu dài gần T, tốn ≈ (q−1)·T".
  - Cải tiến rẻ đầu tiên: **trộn từ danh sách ngắn nhất**. Cải tiến thứ hai: heap.
- Thêm **tốt nhất**: các danh sách trùng nhau, D giữ độ dài T/q, tổng ≈ 2T. Thêm **bộ nhớ**: D tới T định danh kèm bộ đếm.
- Thêm **hình bậc thang**: q − 1 thanh ngang dài 2T/q, 3T/q, …, T. Diện tích nửa tam giác ≈ qT/2 giúp sinh viên thấy công thức mà không cần cộng cấp số.
- Giải thích vì sao lấy q = 32, ví dụ "truy vấn dài, 32 từ". Thêm dòng **Cải tiến:** "trộn q danh sách một lượt bằng heap: O(T·log q); q = 32 cho ≈ 5T, so với 16,5T (Bài 12.15, lec12-s07-09)".

### lec12-s05-07
- Trang không đổi. Mã giả `KHÔNG` ở lec12-s05-02 vẫn dùng B_null, nên câu (b) lộ một phần đáp án.
- Đề xuất:
  - thêm gợi ý "dùng tính chất ở lec12-s05-01";
  - thêm một câu nhanh về chọn cấu trúc: "từ có trong 5 000 của 10⁶ tài liệu: lưu bitmap hay danh sách?";
  - thêm dòng trỏ tới Bài 12.13, 12.15 ở mạch 7.
- Nếu giữ thứ tự hiện tại, bài bitmap nằm sau hai thuật toán khác. Nên đặt nó ngay sau trang đánh giá bitmap.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-01:** bài toán có số liệu, ứng dụng, tính chất "một bit 1 mỗi cột", hình TRỘN cạnh hàng bit. Đây là các chỗ "không rút ra được" ở mục 1.
2. **lec12-s05-06:** đổi base thành [2, 4] và sửa nhãn "xấu nhất".
3. **lec12-s05-02:** giải thích 4096, 64 và "+1", viết ra "2 khối, 8,2 ms"; thêm `ĐẾM`; đưa phần đánh giá ra sau ví dụ.
4. Trang **Cài đặt và đánh giá bitmap**, có bất biến.
5. **lec12-s05-04:** trình bày như cải tiến khi thưa; công thức thời gian.
6. **lec12-s05-05:** ứng dụng và cách giữ bất biến; **lec12-s05-03:** tên hàng BÙ/KHÔNG, bit đệm.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |

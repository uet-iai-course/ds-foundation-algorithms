# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 8 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Lần này chỉ hai trang được sửa, và cả hai đều sửa đúng chỗ:

- **lec12-s05-03:**
  - Tên hàng giờ khớp từng dòng mã giả: "BÙ(Comp. Sci.)" rồi "KHÔNG: BÙ VÀ E".
  - Bốn hàng đầu vào giữ nguyên, không còn bị gạch bit 4 tại chỗ. Vùng "sau xóa" vẽ riêng hàng E mới.
  - Lời giải hiện ở lượt bấm 3 và 7, tức là sau khi các hàng tương ứng đã hiện.
- **lec12-s05-06:** đã bỏ nhãn "(xấu nhất)" gắn sai. Chú thích (1) giờ ghi đúng giả thiết "danh sách cùng dài T/q".

Tuy vậy, sáu trang còn lại giữ nguyên: lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-04, lec12-s05-05 và lec12-s05-07. Cả hai mục ưu tiên cao nhất của lần trước chưa được làm:

1. Trang lec12-s05-01 vẫn thiếu bài toán có số liệu, ứng dụng, tính chất và hình TRỘN đặt cạnh hàng bit.
2. Ví dụ k = 2 ở lec12-s05-06 vẫn cho cùng kết quả với k = 1. Hơn nữa, dòng "k = 3: không định danh nào; k = 1: cả ba" trên chính trang đó khiến sinh viên thấy ngay rằng "ít nhất 2" chẳng lọc được gì.

Khoảng 2,5 trên 33 đề xuất được làm thêm trong vòng này. Các khung đánh giá, cài đặt và cải tiến vẫn trống.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 8 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh đã xếp, và TRỘN tìm giao, hợp, hiệu. Trên takes, hai danh sách 5 000 phần tử tốn tới 10 000 phép so (lec12-s05-00, lec12-s05-01).

Phần này đổi cách lưu: viết mỗi tập định danh thành một hàng bit, mỗi bản ghi một ô. Khi đó giao, hợp, bù làm theo từng từ máy: 313 phép AND, mỗi bitmap vừa 1 khối (lec12-s05-02, lec12-s05-03). Với từ khóa hiếm thì hàng bit gần như toàn 0, nên ta lưu danh sách đảo và quay lại dùng TRỘN (lec12-s05-04). Cuối mạch, TRỘN được mở rộng thành "ít nhất k trong q từ khóa" bằng cách trộn lần lượt và cộng dồn số lần (lec12-s05-05, lec12-s05-06).

**Không rút ra được từ trang chiếu:**
- Hai điều kiện nào trên takes mỗi điều kiện khớp 5 000 bản ghi (lec12-s05-01).
- Hệ "phân tích dữ liệu" dùng bitmap để làm gì. Trang chỉ có nhãn góc, trong khi mạch 1 (lec12-s01-10) đã nói "đếm bản ghi thỏa" mà trang này không nhắc lại (lec12-s05-01).
- Vì sao "ít giá trị" thì hợp bitmap. Dòng phụ lec12-s05-00 chỉ là khẩu hiệu. Sinh viên phải tự ghép nó với điều kiện 64m < n_r ở lec12-s05-04 mới hiểu được rằng ít giá trị nghĩa là mỗi bitmap có nhiều bit 1.
- Vì sao máy tìm kiếm cần "ít nhất k". Câu "k = q: quá ít; k = 1: quá nhiều" không nói k = q chính là VÀ, k = 1 chính là HOẶC (lec12-s05-05).

### 2. Từng phương pháp

**a) Chỉ mục bitmap (cấu trúc), lec12-s05-01**
- *Ý tưởng:* mỗi giá trị của thuộc tính có một hàng bit. Ô j bằng 1 khi bản ghi j còn tồn tại và có giá trị đó.
- *Cách dựng:* đi qua 12 giảng viên. Ở hàng Finance, ghi 1 tại cột 2 (Wu) và cột 9 (Singh), các ô khác ghi 0.
- *Vì sao giải được vấn đề:* bản ghi j luôn nằm ở cột j, nên giao hai tập là AND theo cột, không phải so từng cặp định danh. Hình cho thấy Finance AND "= 80 000" ra cột 9, tức Singh, khối 3.
- *Khác TRỘN:* TRỘN chỉ lưu định danh khớp; bitmap lưu một bit cho mọi bản ghi.
- **Không rút ra được (lec12-s05-01):**
  - Định nghĩa ghi "mỗi giá trị a", nhưng hình lại có hàng "theo khoảng lương". Trang không nói bitmap có thể dựng theo khoảng.
  - Nhãn "mỗi cột một bit 1" phát biểu điều gì và dùng vào việc gì.

**b) VÀ, HOẶC, lec12-s05-02**
- *Ý tưởng:* cắt hàng bit thành các từ máy w bit. Một phép AND hay OR của máy xử lý w bản ghi cùng lúc.
- *Từng bước:* AND từ thứ nhất của X với từ thứ nhất của Y, ghi vào Z; làm tiếp với từ thứ hai, và cứ thế tới từ cuối. HOẶC làm y hệt nhưng dùng OR.
- *Vì sao giải được:* số phép chỉ phụ thuộc số từ, không phụ thuộc số bản ghi khớp. Trên takes là 313 phép.
- **Không rút ra được (lec12-s05-02):**
  - Khi nào TRỘN lại rẻ hơn. "Khớp ít hay nhiều" không dẫn tới kết luận nào.
  - Từ Z làm sao ra câu trả lời "mấy bản ghi?" (đếm bit 1), và làm sao ra định danh hay khối cần đọc.
  - X[t] là *từ* thứ t, còn B_a[j] ở trang trước là *bit* thứ j. Cùng một kiểu ngoặc mà nghĩa khác nhau.

**c) KHÔNG, lec12-s05-02 và lec12-s05-03**
- *Từng bước:* đảo mọi bit của X, rồi AND với bitmap tồn tại E để bỏ bản ghi đã xóa. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao cần E:* bản sửa làm điều này rất rõ. Hàng BÙ(Comp. Sci.) có 9 bit 1, trong đó ô 4 (đã xóa) "bù thành 1". Hàng "KHÔNG: BÙ VÀ E" còn 8. Mỗi hàng có nhãn "1 phép". Sinh viên có thể dò từng dòng mã giả trên từng hàng hình.
- **Không rút ra được:**
  - Vì sao bản ghi có giá trị rỗng thì "không trả" (lec12-s05-02).
  - Nhãn "12 bit: 1 từ máy" (lec12-s05-03) đặt ra câu hỏi: với w = 32 thì 20 bit thừa sau BÙ cũng thành 1, vậy xử lý thế nào.
  - Khi xóa bản ghi 4, các bitmap giá trị (Physics, ≥ 80 000) có bị xóa bit 4 không.

**d) Chỉ mục đảo và truy vấn, lec12-s05-04**
- *Ý tưởng:* mỗi từ khóa giữ danh sách các tài liệu chứa nó, xếp tăng.
- *Từng bước:* tra q từ, mỗi danh sách tốn một lần định vị; rồi TRỘN với ∩, ∪ hoặc ∖.
- *Vì sao giải được:* với từ hiếm (10³ trong 10⁶ tài liệu), danh sách tốn 64 000 bit, còn bitmap tốn 10⁶ bit.
- *Khác bitmap:* chỉ lưu vị trí khớp, và quay lại dùng TRỘN.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 từ đâu ra.
  - Dòng takes (320 000 > 10⁴) kết luận điều gì.
  - Thời gian một truy vấn, tính bằng ms.

**e) TRỘN-ĐẾM và TRỘN-LẦN-LƯỢT, lec12-s05-05 và lec12-s05-06**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D. Mỗi định danh mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy danh sách đầu, mỗi định danh số lần 1.
  2. TRỘN-ĐẾM D với danh sách kế: có ở cả hai thì cộng 1; chỉ ở danh sách mới thì số lần là 1; chỉ ở D thì giữ nguyên.
  3. Sau danh sách cuối, xuất các định danh có số lần ≥ k.
- *Vì sao đúng:* trang có bất biến, nhưng không có lập luận vì sao ba nhánh giữ được nó.
- **Không rút ra được:**
  - "Ít nhất 2" khác "ít nhất 1" ở chỗ nào. Trong ví dụ, cả hai đều ra cả ba định danh (lec12-s05-06).
  - Câu "L(x₁) nằm trong D suốt q − 1 lần trộn" kết luận được gì: thứ tự trộn có quan trọng không, có cách nào tốt hơn không (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| B_a[j] = 1 (s05-01) | Ô j của hàng a bật khi bản ghi j còn tồn tại và có giá trị a | — |
| 5 000 + 5 000 = 10 000 (s05-01) | TRỘN so nhiều nhất bằng tổng độ dài hai danh sách | Điều kiện nào cho ra 5 000: **không rút ra được (s05-01)**. Lệch với "−1" ở s05-04 (đúng ra là 9 999) |
| (n_A + 1)·n_r bit (s05-02) | n_A hàng giá trị, mỗi hàng n_r bit, cộng thêm một hàng | "+1" là E: **không rút ra được chắc chắn (s05-02)**. Có B_null thì thành +2 |
| X = từ 1 … từ ⌈n_r/w⌉ (s05-02) | Hàng bit cắt thành các từ w bit | Phần đệm của từ cuối: **không rút ra được (s05-02, s05-03)** |
| ⌈10 000/32⌉ = 313 ≪ 10 000 (s05-02) | (1) số phép AND, như nhau với mọi đầu vào; (2) số phép so tối đa của TRỘN | Chưa tính bước đếm bit; chưa có điểm hòa vốn |
| ⌈10 000/(8·4096)⌉ = 1 (s05-02) | Mỗi bitmap vừa một khối | 8 bit/byte, 4096 byte/khối: **không rút ra được (s05-02)**. Mạch 1 chỉ cho f_r = 25 bản ghi/khối. Hệ quả "VÀ đọc 2 khối, 8,2 ms" không được viết ra |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách m định danh gọn hơn hàng n_r bit khi m nhỏ | Vì sao 64: **không rút ra được (s05-04)**. Dòng takes thiếu kết luận "bitmap gọn hơn" |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Trộn một lần; mỗi danh sách định vị một lần | Không có thời gian bằng ms |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn thứ i: D tới (i−1)T/q, cộng danh sách mới T/q, rồi cộng cấp số | Phần "+T/q của L[i]" phải tự suy. Trường hợp danh sách không đều không có |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận 10, thực đếm 5. Với 32 từ, mỗi định danh bị so khoảng 16 lần | Vì sao chọn q = 32, và 16,5T là nhiều hay ít: **không rút ra được (s05-06)** |

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s05-00 | Lý do chọn (mật độ bit 1) trong dòng phụ | Chưa | |
| s05-00 | "≈ 10 000" thay "tới 10 000" | Chưa | |
| s05-01 | Bài toán có số liệu (hai điều kiện 5 000) | Chưa | Ưu tiên 1 lần trước |
| s05-01 | Dòng ứng dụng | Chưa | |
| s05-01 | Câu "bitmap theo khoảng" | Chưa | |
| s05-01 | Tính chất "mỗi bản ghi đúng một bit 1", viền cột 4 | Chưa | |
| s05-01 | Hình TRỘN cạnh hàng bit (3 lượt bấm) | Chưa | |
| s05-02 | Giải thích 4096, viết hệ quả 2 khối / 8,2 ms | Chưa | |
| s05-02 | Giải thích "+1", ví dụ 36 bit | Chưa | |
| s05-02 | Phân biệt X[t] (từ) với B_a[j] (bit) | Chưa | |
| s05-02 | Thêm BÙ, ĐẾM, LẤY-ĐỊNH-DANH | Chưa | |
| s05-02 | Hình điểm hòa vốn | Chưa | |
| s05-02 | Chuyển phần đánh giá ra sau ví dụ | Chưa | |
| s05-03 | Sửa tiêu đề "ba truy vấn" | Chưa | Trang có hai câu hỏi |
| s05-03 | Tên hàng BÙ / KHÔNG = BÙ VÀ E | **Đã làm, tốt** | Mỗi hàng ứng với một dòng mã giả, kèm "1 phép" |
| s05-03 | Giữ nguyên hàng đầu vào | **Đã làm, tốt** | Ảnh cuối không còn mâu thuẫn |
| s05-03 | Lời giải sau hình; ghi ĐẾM(VÀ) = 3 | **Một phần** | Thứ tự lượt bấm đã đúng (3, 7). Chưa ghi ĐẾM |
| s05-03 | Vẽ bit đệm | Chưa | |
| Trang mới | Cài đặt và đánh giá bitmap | Chưa | |
| s05-04 | Giải thích 64, kết luận dòng takes | Chưa | |
| s05-04 | Đặt chỉ mục đảo vào vai cải tiến khi bitmap thưa | Chưa | |
| s05-04 | Quy tắc n_A > 64 | Chưa | |
| s05-04 | Tách trang, thêm TRUY-VẤN-ĐẢO và công thức thời gian | Chưa | |
| s05-05 | Ứng dụng: k = q là VÀ, k = 1 là HOẶC | Chưa | Mạch 7 (lec12-s07-08) đã có đúng câu này |
| s05-05 | Cách giữ bất biến theo ba nhánh | Chưa | |
| s05-06 | Đổi base thành [2, 4] | Chưa | Ưu tiên 2 lần trước |
| s05-06 | Sửa nhãn "xấu nhất" | **Một phần** | Bỏ được nhãn sai. Chưa có giả thiết đầy đủ, chưa có trường hợp xấu nhất thật |
| s05-06 | Trộn từ danh sách ngắn nhất | Chưa | |
| s05-06 | Tốt nhất, bộ nhớ | Chưa | |
| s05-06 | Hình bậc thang | Chưa | |
| s05-06 | Lý do q = 32, trỏ tới heap (12.15) | Chưa | |
| s05-07 | Gợi ý tính chất, câu chọn cấu trúc, trỏ 12.13 / 12.15 | Chưa | |
| s05-07 | Đặt bài tập bitmap sau trang đánh giá bitmap | Chưa | |

---

## Đối chiếu trình tự NT-DSFA-14

Tôi coi phép toán bitmap là **thuật toán chính 1**, TRỘN-LẦN-LƯỢT là **thuật toán chính 2** (có bài toán, mã giả, ví dụ và chi phí riêng), và truy vấn trên chỉ mục đảo là **thuật toán phụ**.

### Thuật toán chính 1: phép toán trên bitmap

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | Ngầm | s05-01 | Chỉ có "Nhắc lại: TRỘN hai điều kiện". Không có đầu vào, đầu ra |
| Ví dụ | Có | s05-01 | Finance ∧ = 80 000 → Singh, khối 3 |
| Ứng dụng | **Thiếu** | s05-01 | Chỉ có nhãn góc "phân tích dữ liệu" |
| Tính chất (có chứng minh) | **Thiếu** | s05-01 | "mỗi cột một bit 1" chỉ là nhãn |
| Ý tưởng | Có | s05-01, s05-02 | |
| Mã giả có hàm con, gọi lại | Có, còn thiếu | s05-02 | KHÔNG gọi lại VÀ, tốt. Thiếu ĐẾM; "bù" chưa thành hàm |
| Ví dụ chạy tay ngay sau mã giả | **Lệch** | s05-03 | Phần đánh giá (313, 1 khối) chen giữa mã giả và ví dụ |
| Hiện dần theo lượt bấm | Có, tốt | s05-03 | Thứ tự lượt bấm đã khớp với lời giải |
| Cài đặt | **Thiếu hẳn** | — | Mạch 2, 3, 4 đều có trang cài đặt |
| Bất biến và cách giữ | **Thiếu** | — | |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | Một phần | s05-02 | Không nói "mọi trường hợp như nhau"; không có ms |
| Cải tiến | **Thiếu vai** | s05-04 | Chỉ mục đảo không được giới thiệu như cải tiến khi bitmap thưa |
| Bài tập | Có, sai chỗ | s05-07 | Nằm sau cả hai thuật toán khác |

### Thuật toán phụ: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Ý tưởng | Có | s05-04 | |
| Mã giả | Một phần | s05-04 | Chỉ có ba lời gọi TRỘN, thiếu bước tra từ điển và đọc danh sách |
| Độ phức tạp | Một phần | s05-04 | Thiếu q·t_S + Σb_i·t_T, trong khi lec12-s06-02 dùng công thức này |

### Thuật toán chính 2: TRỘN-LẦN-LƯỢT

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | Có | s05-05 | |
| Ví dụ trước mã giả | **Thiếu** | — | |
| Ứng dụng | **Thiếu** | — | lec12-s01-10 có "máy tìm kiếm · 2 trong 3 từ khóa" nhưng trang này không nhắc |
| Tính chất | **Thiếu** | — | "L chứa u nhiều nhất một lần" chỉ nằm trong chú thích mã |
| Ý tưởng, mã giả | Có, tốt | s05-05 | |
| Ví dụ chạy tay ngay sau, hiện dần | Có, hình tốt | s05-06 | **Ví dụ không phân biệt k = 2 với k = 1** |
| Cài đặt | **Thiếu** | — | |
| Bất biến và cách giữ | Một nửa | s05-05 | Có bất biến, không có cách giữ |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất | Một phần | s05-06 | Chỉ có trường hợp các danh sách cùng dài. Không có xấu nhất thật, tốt nhất, bộ nhớ |
| Cải tiến | **Thiếu** | — | Câu "Trực quan" chỉ ra chỗ yếu nhưng không dẫn tới cải tiến. Heap ở lec12-s07-09 không được trỏ tới |
| Bài tập | **Thiếu** | s05-07 | |

---

## Vấn đề còn lại và đề xuất theo trang

### lec12-s05-00
- Thêm lý do vào dòng phụ, dạng: "ít giá trị → mỗi bitmap nhiều bit 1 → bitmap; từ khóa hiếm → bitmap gần toàn 0 → danh sách". Mạch 4 (lec12-s04-01) đã có dòng "số giá trị: 7 khoa; rất nhiều từ khóa", nên chỉ cần nối tiếp ý đó.

### lec12-s05-01 (vẫn là trang cần sửa trước nhất)
1. **Bài toán:** đổi "Nhắc lại" thành: "takes: semester = Fall (≈ 5 000) và grade ∈ {A, A−} (≈ 5 000, giả định); đầu ra: số bản ghi thỏa. TRỘN: ≤ 9 999 phép so." Thuộc tính semester được lec12-s06-04 hỏi lại.
2. **Ứng dụng:** "hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị; chỉ đếm bit 1, không đọc bản ghi". Câu này nối với lec12-s01-10.
3. **Bitmap theo khoảng:** thêm một dòng "mỗi khoảng giá trị một bitmap", để hàng "theo khoảng lương" không mâu thuẫn với định nghĩa. Bài 12.13 (lec12-s07-06) cần đúng ý này.
4. **Tính chất:** đổi nhãn "mỗi cột một bit 1" thành "Tính chất: mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính". Viền đậm cột 4 ở hai hàng lương (0 / 1). Bài lec12-s05-07 cần tính chất này.
5. **Hình đề xuất, 3 lượt bấm:**
   - *Lượt 1, trái:* [2, 9] và [9, 12] với 3 vòng tròn phép so, cùng kiểu hình ở lec12-s04-03.
   - *Lượt 2, phải:* cùng hai tập viết thành hai hàng 12 bit, như hình hiện có.
   - *Lượt 3:* một khung bao cả 12 cột, ghi "1 phép AND", ô 9 viền đậm.

   Câu chốt dưới hình: "3 phép so ↔ 1 phép AND; trên takes: 9 999 ↔ 313". Đây là toàn bộ ý của mạch, thu nhỏ trên 12 bản ghi.

### lec12-s05-02
- Ghi "khối 4 KB = 8·4096 bit (giả định)". Viết hệ quả ngay dưới: "VÀ trên takes: đọc 2 bitmap = 2 khối, 2·4,1 = 8,2 ms". Đây chính là nguồn của "313 AND" ở lec12-s06-01.
- Ghi "(n_A + 1): n_A bitmap giá trị + E; có B_null thì + 2". Ví dụ: lương 2 khoảng, 12 bản ghi: 3·12 = 36 bit.
- Thêm hai hàm con có tên:
  - `BÙ(X)`;
  - `ĐẾM(Z)`: cộng số bit 1 của từng từ.

  Ví dụ ở lec12-s05-03 hỏi "mấy bản ghi?", mà mã giả chưa có bước nào trả lời câu này.
- Đổi chú thích thành "X[t]: từ máy thứ t (w bit)".
- Thay "khớp ít hay nhiều" bằng một kết luận: "bitmap: luôn ⌈n_r/w⌉ phép; TRỘN: tới |L₁| + |L₂| − 1. TRỘN rẻ hơn khi |L₁| + |L₂| < 313".
- Kèm một hình nhỏ:
  - trục ngang |L₁| + |L₂| từ 0 tới 10 000;
  - đường TRỘN chéo lên, đường bitmap nằm ngang ở 313;
  - hai vùng hai bên giao điểm ghi "TRỘN rẻ hơn" / "bitmap rẻ hơn".
- Chuyển hàng công thức (1)–(3) sang trang đánh giá đặt sau lec12-s05-03.

### lec12-s05-03 (đã tốt hơn rõ)
- Đổi tiêu đề "ba truy vấn" thành "hai câu hỏi, ba phép toán".
- Ghi lời giải dạng "ĐẾM(VÀ) = 3" và "ĐẾM(KHÔNG) = 8", để nối với hàm `ĐẾM` đề xuất ở trên.
- **Bit đệm:**
  - Vẽ thêm 4 ô xám mờ sau cột 12, ghi "… 20 bit đệm (w = 32)".
  - Ở hàng BÙ, các ô này thành 1. Ở hàng KHÔNG, chúng về 0 vì E có 0 ở phần đệm.
  - Như vậy E có hai vai trò nhìn thấy được: bỏ bản ghi đã xóa và bỏ bit đệm. Câu hỏi do nhãn "12 bit: 1 từ máy" đặt ra cũng có lời giải.
- Thêm một dòng nhỏ ở vùng "sau xóa": "xóa bản ghi: xóa bit j ở E và ở bitmap giá trị của nó". Dòng này cũng là điểm cài đặt.

### Trang mới sau lec12-s05-03: "Cài đặt và đánh giá phép toán bitmap"
- **Bảng "Điểm | Lưu ý"**, cùng mẫu với lec12-s04-04:
  - gói bit vào từ 64 bit;
  - bit j nằm ở từ ⌈j/w⌉;
  - bit đệm của E luôn 0;
  - xóa bản ghi thì cập nhật cả E;
  - đếm bằng popcount.
- **Bất biến:**
  - VÀ: "sau t vòng, Z[1..t] = X AND Y trên t·w bit đầu".
  - KHÔNG: "bit j = 1 ⇔ bản ghi j tồn tại, không rỗng, không thỏa X".
- **Chi phí:**
  - tốt nhất = xấu nhất = trung bình = ⌈n_r/w⌉ phép; 2 khối; (n_A + 1)·n_r bit;
  - đặt cạnh TRỘN: từ min(|L₁|, |L₂|) tới |L₁| + |L₂| − 1 phép so.

### lec12-s05-04
- Ngay sau "64m < n_r", ghi "mỗi định danh lưu bằng số nguyên 64 bit". Cuối dòng takes ghi "→ takes: bitmap gọn hơn".
- Giới thiệu chỉ mục đảo như **cải tiến khi bitmap thưa**:
  - thêm một hàng nhỏ "bitmap của clean: 1 0 1", mũi tên "giữ vị trí bit 1" chỉ tới [1, 3];
  - câu chốt: "danh sách đảo = bitmap chỉ ghi các vị trí bit 1".
- Thêm quy tắc cho cả thuộc tính: "danh sách: 64·n_r bit; bitmap: n_A·n_r bit; danh sách gọn hơn khi n_A > 64". Quy tắc này trả lời trực tiếp dòng phụ ở lec12-s05-00.
- Tách trang. Trang thứ hai là thủ tục `TRUY-VẤN-ĐẢO(x₁, x₂, ⊙)` gồm: tra từ điển, đọc mỗi danh sách liền (1 định vị), rồi TRỘN. Kèm công thức q·t_S + Σb_i·t_T, ví dụ "2 danh sách 1 khối: 8,2 ms". lec12-s06-02 dùng đúng công thức này.

### lec12-s05-05
- Đổi dòng thứ ba thành: "máy tìm kiếm, 3 từ: k = 3 là VÀ, có thể trả rỗng; k = 1 là HOẶC, trả quá nhiều; tài liệu chứa 2 trong 3 từ vẫn đáng trả". Mạch 7 (lec12-s07-08) đã có câu này. Đặt câu này ở mạch 5 thì sinh viên gặp nó đúng lúc.
- Đặt **cách giữ bất biến** cạnh dòng bất biến, ba ý ứng với ba nhánh:
  - *khởi tạo:* đúng với i = 1;
  - *bằng nhau:* L[i] tăng nghiêm ngặt nên chứa u đúng một lần, do đó cộng 1;
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên. *Chỉ ở L:* L[1..i−1] không chứa u, nên số lần là 1.

### lec12-s05-06
- **Đổi ví dụ để k = 2 lọc được (ưu tiên cao nhất).**
  - Đổi base thành [2, 4]. Lần trộn hai khi đó so 1–2, 2–2, 3–4, rồi chép 4 với số lần 1, nên vẫn tốn 3 phép so. T = 6 và dòng "10 ≥ 5" giữ nguyên.
  - Kết quả mới:
    - k = 3: ∅;
    - **k = 2: {1, 2}**, ô 3 và ô 4 một chấm, tô mờ, nhãn "< 2: bỏ";
    - k = 1: {1, 2, 3, 4}.
  - Cần sửa đồng bộ các trang khác:
    - lec12-s05-04: thẻ tài liệu 3 chỉ còn "clean", thêm thẻ 4 "base", và "data OR base = [1, 2, 4]";
    - lec12-s07-08 và hình heap ở lec12-s07-09b.
- **Viết rõ (1):** "(1) danh sách cùng dài T/q: lần i so tới |D| + |L[i]| ≤ (i−1)T/q + T/q = iT/q". Sinh viên sẽ thấy số hạng iT/q từ đâu ra.
- **Nối câu "Trực quan" vào kết luận.** Hiện câu này đứng một mình. Đề xuất:
  - *Xấu nhất:* danh sách đầu dài gần T thì mỗi lần trộn tốn ≈ T, tổng ≈ (q − 1)·T. Với q = 32, con số này là 31T, so với 16,5T khi các danh sách cùng dài.
  - *Cải tiến rẻ:* trộn từ danh sách ngắn nhất.
  - *Tốt nhất:* các danh sách trùng nhau, D giữ độ dài T/q, tổng ≈ 2T.
  - *Bộ nhớ:* D tới T cặp (định danh, số lần).
- **Hình bậc thang** (một lượt bấm): q − 1 thanh ngang dài 2T/q, 3T/q, …, T xếp chồng. Nửa tam giác có diện tích ≈ qT/2. Với hình này, sinh viên thấy công thức mà không cần cộng cấp số.
- **Lý do chọn q = 32** và dòng **Cải tiến:** "truy vấn 32 từ: 16,5T. Trộn q danh sách một lượt bằng heap: O(T log q) (Bài 12.15, lec12-s07-09)".

### lec12-s05-07
- Thêm gợi ý: "dùng tính chất mỗi bản ghi một bit 1 (lec12-s05-01)". Mã giả KHÔNG ở lec12-s05-02 đã dùng B_null, nên câu (b) lộ một phần đáp án. Gợi ý này giúp câu (a) không bị đoán mò.
- Thêm một câu nhanh về chỉ mục đảo: "từ có trong 5 000 của 10⁶ tài liệu: bitmap hay danh sách?". Thêm dòng trỏ tới 12.13 và 12.15 ở mạch 7.
- Nên đặt bài này ngay sau trang đánh giá bitmap, trước lec12-s05-04.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-06:** đổi base thành [2, 4], để "ít nhất k" lọc được. Sửa đồng bộ lec12-s05-04 và mạch 7. Viết rõ (1); nối câu "Trực quan" với xấu nhất và cải tiến.
2. **lec12-s05-01:** bài toán có số liệu, ứng dụng, tính chất "một bit 1 mỗi bản ghi", hình TRỘN cạnh hàng bit.
3. **lec12-s05-05:** k = q là VÀ, k = 1 là HOẶC; cách giữ bất biến.
4. **lec12-s05-02:** giải thích 4096 và "+1"; ghi 2 khối / 8,2 ms; thêm `ĐẾM`; điểm hòa vốn; đưa phần đánh giá ra sau ví dụ.
5. **Trang mới "Cài đặt và đánh giá bitmap"**, có bất biến.
6. **lec12-s05-04:** số 64; vai cải tiến khi thưa; công thức thời gian.
7. **lec12-s05-03:** tiêu đề, `ĐẾM`, bit đệm. **lec12-s05-07:** gợi ý và vị trí.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7 |

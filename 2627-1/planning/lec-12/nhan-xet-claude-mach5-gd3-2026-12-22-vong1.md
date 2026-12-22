# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 8 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục bitmap và chỉ mục đảo" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/5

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
# Báo cáo góp ý: Mạch 5 — Chỉ mục bitmap và chỉ mục đảo (lec12-s05-00 → lec12-s05-07)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 8 trang, cộng với những gì các mạch trước đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh, và TRỘN tìm phần giao hoặc phần hợp. Trên bảng takes, nếu mỗi điều kiện khớp 5 000 bản ghi thì TRỘN tốn khoảng 10 000 phép so (lec12-s05-00, lec12-s05-01). Phần này đổi mỗi tập định danh thành một hàng bit, mỗi bản ghi một bit. Khi đó phép giao và phép hợp làm theo từng từ máy, chỉ tốn 313 phép AND (lec12-s05-02). Khi chỉ có ít bản ghi khớp, như với từ khóa hiếm, hàng bit gồm gần toàn số 0 nên phí chỗ. Lúc đó ta lưu danh sách đảo và dùng lại TRỘN (lec12-s05-04). Mạch kết thúc bằng bài toán của máy tìm kiếm: tìm tài liệu chứa ít nhất k trong q từ khóa (lec12-s05-05, lec12-s05-06).

**Không rút ra được từ trang chiếu:**
- Hai điều kiện cụ thể nào trên takes khớp 5 000 bản ghi mỗi điều kiện (lec12-s05-01).
- Vì sao phân tích dữ liệu cần phép toán này. Trang chỉ có nhãn góc "phân tích dữ liệu", không nói hệ thống dùng nó để đếm bản ghi thỏa điều kiện (lec12-s05-01).
- Vì sao máy tìm kiếm cần "ít nhất k trong q" (lec12-s05-05). Trang chỉ nói "k = q: quá ít; k = 1: quá nhiều".

### 2. Từng phương pháp

**a) Chỉ mục bitmap (cấu trúc)**
- *Ý tưởng:* mỗi giá trị của thuộc tính có một hàng bit. Bit thứ j bằng 1 khi bản ghi j tồn tại và có giá trị đó.
- *Cách dựng:* duyệt 12 giảng viên. Với hàng Finance, ghi 1 ở cột của Wu (2) và Singh (9), các cột còn lại ghi 0.
- *Vì sao giải được vấn đề:* tập định danh trở thành một dãy bit cùng độ dài, bản ghi j luôn nằm ở cột j. Giao hai tập chỉ còn là AND từng cột, không phải so từng cặp định danh.
- *Khác TRỘN:* TRỘN chỉ lưu và duyệt các định danh khớp. Bitmap lưu một bit cho *mọi* bản ghi, kể cả bản ghi không khớp.
- *Chỗ chưa rõ:* hình có hàng "< 80 000" và "≥ 80 000" ghi "theo khoảng lương", trong khi định nghĩa nói "mỗi giá trị a một bitmap". Trang không nói bitmap có thể dựng theo khoảng giá trị. Nhãn "mỗi cột một bit 1" nghĩa là gì và dùng vào việc gì cũng không được giải thích. **Không rút ra được từ trang chiếu (lec12-s05-01).**

**b) VÀ, HOẶC trên bitmap**
- *Ý tưởng:* cắt hàng bit thành các từ máy w bit. Mỗi phép AND hoặc OR của máy xử lý cùng lúc w bản ghi.
- *Từng bước:* lấy từ thứ nhất của X và từ thứ nhất của Y, AND với nhau, ghi vào từ thứ nhất của Z. Làm tiếp cho từ thứ hai, cho đến từ cuối. HOẶC làm y như vậy nhưng dùng OR.
- *Vì sao giải được:* số phép toán chỉ phụ thuộc số từ là ⌈n_r/w⌉, không phụ thuộc số bản ghi khớp. Với takes và w = 32, số phép là 313.
- *Khác TRỘN:* TRỘN so từng cặp định danh, chi phí tăng theo độ dài danh sách. Bitmap có chi phí cố định.
- *Không rút ra được từ trang chiếu (lec12-s05-02):*
  - Khi nào TRỘN lại rẻ hơn, tức điểm hòa vốn.
  - Đếm số bit 1 trong Z thế nào. Ví dụ hỏi "mấy bản ghi?" nhưng không có thủ tục đếm.
  - Đi từ Z tới định danh và tới khối cần đọc thế nào. Ở lec12-s05-03 tôi chỉ suy ra được khối = ⌈j/3⌉ nhờ nhìn hình.

**c) KHÔNG trên bitmap**
- *Từng bước:* đảo từng bit của X, rồi AND với bitmap tồn tại E để bỏ các bản ghi đã xóa. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao cần E:* lec12-s05-03 cho thấy rõ. Bản ghi 4 đã xóa có bit 0 ở mọi hàng. Đảo xong nó thành 1 ("đã xóa, bù thành 1"), nên phải AND với E để loại nó. Nếu bỏ bước này, kết quả là 9 thay vì 8.
- **Không rút ra được từ trang chiếu (lec12-s05-02):**
  - Vì sao bản ghi có giá trị rỗng "không trả" khi lấy phủ định.
  - Bit đệm của từ cuối: 12 bit nằm trong một từ 32 bit, đảo xong 20 bit thừa cũng thành 1.

**d) Chỉ mục đảo**
- *Ý tưởng:* mỗi từ khóa có một danh sách định danh tài liệu chứa nó, xếp tăng dần.
- *Từng bước truy vấn:* tra hai từ khóa, mỗi danh sách cần một lần định vị. Sau đó TRỘN với ∩ cho AND, ∪ cho OR, ∖ cho AND NOT.
- *Vì sao giải được:* với từ hiếm, danh sách ngắn hơn hàng bit rất nhiều (64 000 bit so với 10⁶ bit).
- *Khác bitmap:* chỉ lưu bản ghi khớp, và quay lại dùng TRỘN.
- **Không rút ra được từ trang chiếu (lec12-s05-04):**
  - Số 64 ở đâu ra, tức mỗi định danh lưu bằng 64 bit.
  - "Tra" là tra trong cấu trúc nào (bộ từ điển từ khóa).
  - Vì sao một danh sách chỉ cần một lần định vị (danh sách nằm trên các khối liền nhau).
  - Công thức thời gian của truy vấn. Công thức "q lần tra + q·t_S + Σ b_i·t_T" chỉ xuất hiện ở lec12-s06-02.

**e) TRỘN-LẦN-LƯỢT (ít nhất k trong q)**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D. Mỗi định danh trong D mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy danh sách đầu, mỗi định danh có số lần 1.
  2. Trộn D với danh sách kế. Định danh có ở cả hai thì số lần cộng 1. Định danh chỉ có ở danh sách mới thì số lần 1. Định danh chỉ có ở D thì giữ nguyên.
  3. Sau danh sách cuối, xuất những định danh có số lần ≥ k.
- *Vì sao đúng:* bất biến nói sau lần thứ i, số lần của u bằng số danh sách trong L[1..i] chứa u. Trang không nói vì sao bước trộn giữ được bất biến này.
- *Khác TRỘN:* TRỘN gốc chỉ xuất định danh. Ở đây mỗi định danh mang thêm bộ đếm, và trộn q danh sách theo từng cặp.
- *Điểm yếu:* danh sách đầu nằm trong D suốt q − 1 lần trộn, nên chi phí tăng theo q (với q = 32 là khoảng 16,5T).
- *Không rút ra được từ trang chiếu:* có cách nào tốt hơn. Cách dùng heap chỉ xuất hiện ở lec12-s07-09.

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| B_a[j] = 1 (s05-01) | Cột j của hàng a bật khi bản ghi j còn và có giá trị a | — |
| 5 000 + 5 000 = 10 000 (s05-01) | Hai danh sách dài 5 000. TRỘN tốn nhiều nhất bằng tổng độ dài | 5 000 đến từ điều kiện nào: **không rút ra được (s05-01)** |
| (n_A + 1)·n_r bit (s05-02) | n_A hàng, mỗi hàng n_r bit, cộng thêm một hàng | "+1" là E hay hàng gì khác, và có B_null thì thành +2: **không rút ra được chắc chắn (s05-02)**. Không có số ví dụ |
| X = các khối x₁…x_w, …, ⌈n_r/w⌉ khối (s05-02) | Hàng bit cắt thành các từ w bit, từ cuối có thể thiếu | Từ cuối thiếu thì phần đệm xử lý ra sao: **không rút ra được (s05-02)** |
| ⌈10 000/32⌉ = 313 ≪ 10 000 (s05-02) | (1) số phép AND, như nhau với mọi đầu vào. (2) số phép so tối đa của TRỘN | Hai đơn vị khác nhau (phép từ máy và phép so). Chưa tính đọc bitmap từ đĩa ("2 khối" ở lec12-s06-01) và chưa tính lấy định danh ra từ Z: **không rút ra được (s05-02)** |
| 64m < n_r (s05-04) | Danh sách m định danh gọn hơn hàng n_r bit | Vì sao là 64: **không rút ra được (s05-04)** |
| ≤ \|L₁\| + \|L₂\| phép so, 2 lần định vị (s05-04) | Một lần trộn, mỗi danh sách một lần định vị | Vì sao chỉ 1 định vị cho mỗi danh sách: tôi phải tự suy ra |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn thứ i, D dài tới (i−1)T/q và L[i] dài T/q, cộng lại theo cấp số cộng | Giả thiết mọi danh sách dài bằng nhau và rời nhau (trường hợp xấu nhất) không được nói ra. Không có trường hợp tốt nhất và bộ nhớ: **không rút ra được (s05-06)** |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận trên 10, thực tế 5 phép so. Với 32 từ, mỗi định danh bị so khoảng 16 lần | Rút ra kết luận gì từ 16,5T (cần cải tiến) thì trang không nói |

---

## Đối chiếu trình tự NT-DSFA-14

### Thuật toán chính 1: phép toán trên bitmap (phải đi đủ vòng)

| Bước | Có? | Trang | Ghi chú |
|---|---|---|---|
| Bài toán | Ngầm | s05-01 | Chỉ có "Nhắc lại: TRỘN". Không phát biểu lại đầu vào, đầu ra |
| Ví dụ | Có | s05-01 | Finance ∧ = 80 000 → Singh, khối 3. Tốt |
| Ứng dụng thực tế | **Thiếu** | s05-01 | Chỉ có nhãn "phân tích dữ liệu" |
| Tính chất | **Thiếu** | — | Các tính chất ở lec12-s04-01 (định danh liên tiếp, ít giá trị, phủ định) không được nhắc lại. Nhãn "mỗi cột một bit 1" là một tính chất nhưng không được nêu và không được chứng minh |
| Ý tưởng | Có | s05-01 | Tiêu đề và định nghĩa |
| Mã giả | Có, thiếu | s05-02 | Có hàm con có tên, KHÔNG gọi lại VÀ. Thiếu đầu vào, đầu ra. Thiếu ĐẾM và LẤY-ĐỊNH-DANH. Phép "bù" dùng mà không đặt tên |
| Ví dụ chạy tay ngay sau mã giả | **Lệch** | s05-03 | Giữa mã giả và ví dụ là phần đánh giá (313 ≪ 10 000, dung lượng) cùng ở s05-02 |
| Cài đặt | **Thiếu hẳn** | — | Các mạch 2, 3, 4 đều có trang "Cài đặt…", mạch 5 không có |
| Đánh giá: bất biến | **Thiếu** | — | Không có bất biến của vòng VÀ, không có lập luận đúng cho KHÔNG |
| Đánh giá: thời gian, bộ nhớ | Có một phần | s05-02 | Có số phép AND và số bit. Không có I/O (số khối đọc). Không nói rõ tốt nhất = xấu nhất = trung bình |
| Cải tiến | **Thiếu, hoặc lẫn** | s05-04 | Chỉ mục đảo đúng ra là cải tiến cho bitmap thưa nhưng không được trình bày như vậy. Không có điểm hòa vốn thời gian |
| Bài tập cuối mạch | Có | s05-07 | Câu (b) bị lộ đáp án một phần vì mã giả KHÔNG ở s05-02 đã dùng B_null |

### Thuật toán phụ: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Có? | Trang | Ghi chú |
|---|---|---|---|
| Ý tưởng | Có | s05-04 | |
| Mã giả | Có một phần | s05-04 | Ba lời gọi TRỘN. Không có thủ tục đầy đủ "tra từ → định vị → đọc → trộn" |
| Độ phức tạp | Có một phần | s05-04 | Có số phép so và số lần định vị. Không có công thức thời gian, công thức này lần đầu xuất hiện ở lec12-s06-02 |

### Thuật toán chính 2: TRỘN-LẦN-LƯỢT

| Bước | Có? | Trang | Ghi chú |
|---|---|---|---|
| Bài toán | Có | s05-05 | Có đầu vào, đầu ra |
| Ví dụ trước mã giả | Thiếu | — | Chỉ có câu "k = q quá ít, k = 1 quá nhiều", không có số liệu |
| Ứng dụng | **Thiếu** | — | Máy tìm kiếm xếp hạng tài liệu khớp "đủ vài từ khóa" (lec12-s01-10) không được nhắc lại |
| Tính chất | Thiếu | — | |
| Ý tưởng | Có | s05-05 | Tiêu đề "cộng dồn số lần bằng TRỘN" |
| Mã giả | Có, lệch | s05-05 | Gọi TRỘN(D, L[i], ∪) nhưng hành vi đếm chỉ nằm trong chú thích. TRỘN ở mạch 4 không mang bộ đếm. Nên tách thành một hàm con có tên |
| Ví dụ chạy tay ngay sau | Có | s05-06 | Hiện dần theo lượt bấm. Tốt |
| Cài đặt | **Thiếu** | — | |
| Bất biến và cách giữ | Một nửa | s05-05 | Có phát biểu, không có cách giữ |
| Thời gian, bộ nhớ, tốt/xấu/trung bình | Một phần | s05-06 | Chỉ có cận xấu nhất, và không ghi rõ đó là xấu nhất. Không có tốt nhất, không có bộ nhớ |
| Cải tiến | **Thiếu** | — | Cách dùng heap nằm ở lec12-s07-09, mạch này không trỏ tới |
| Bài tập | Thiếu | s05-07 | Bài tập cuối mạch chỉ về bitmap |

### Các lệch khác về trình tự

1. **lec12-s05-07 đặt bài tập bitmap sau toàn bộ phần chỉ mục đảo và k-trong-q.** Bài này nên nằm ngay sau phần đánh giá bitmap, hoặc trang cuối nên có thêm một câu về chỉ mục đảo.
2. **lec12-s05-04 dồn năm việc vào một trang:** định nghĩa, hình, so sánh dung lượng, ba truy vấn và chi phí. Vì vậy ý tưởng → mã giả → ví dụ → độ phức tạp không tách được thành các bước.
3. **Tổng kết dùng số liệu mà mạch 5 không tạo ra:** "313 AND · 2 khối" (lec12-s06-01) và "q lần tra + q·t_S + Σ b_i·t_T" (lec12-s06-02).

---

## Vấn đề và đề xuất theo trang

### lec12-s05-00
- **Vấn đề:** câu dẫn tốt và có số liệu. Nhưng cụm "ít giá trị, từ khóa" không cho biết đây là hai trường hợp đối lập quyết định chọn cấu trúc nào.
- **Đề xuất:** viết thành hai vế: "thuộc tính ít giá trị → bitmap; từ khóa nhiều giá trị, mỗi từ hiếm → danh sách đảo". Câu này là trục của cả mạch.

### lec12-s05-01
- **Vấn đề 1:** nhắc lại "5 000 + 5 000" nhưng không nói đó là hai điều kiện nào.
  - **Đề xuất:** nêu hai điều kiện cụ thể trên takes (ghi rõ là giả định nếu cần), mỗi điều kiện khớp khoảng một nửa bảng. Nên chọn thuộc tính ít giá trị như semester để khớp với câu hỏi tự kiểm tra ở lec12-s06-04.
- **Vấn đề 2:** định nghĩa nói "mỗi giá trị", nhưng hình có hàng "theo khoảng lương".
  - **Đề xuất:** thêm một dòng: "bitmap theo khoảng (bin): mỗi khoảng giá trị một bitmap", đúng với bài 12.13 ở mạch 7.
- **Vấn đề 3:** nhãn "mỗi cột một bit 1" là tính chất quan trọng nhưng không được nói ra. Nó dẫn tới E = HOẶC của mọi bitmap, chính là bài tập ở lec12-s05-07.
  - **Đề xuất:** đổi nhãn thành **Tính chất:** "mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính". Viền đậm một cột (ví dụ cột 4: 0 ở hàng < 80 000, 1 ở hàng ≥ 80 000).
- **Vấn đề 4:** chưa có phần ứng dụng.
  - **Đề xuất:** thêm một dòng "Ứng dụng: hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị (khoa, học kỳ, điểm chữ); đếm bit 1, không cần đọc bản ghi".
- **Hình đề xuất (hiện dần, 3 lượt):**
  1. Hai danh sách [2, 9] và [9, 12] được TRỘN, có 3 vòng tròn số phép so như hình ở lec12-s04-03.
  2. Cùng hai tập viết thành hai hàng 12 bit, đặt ngay dưới.
  3. Một khung bao trùm cả 12 cột, ghi "1 phép AND trên 1 từ máy". Ô 9 viền đậm, nhãn "Singh · khối 3".

  Đặt hai cách cạnh nhau như vậy, sinh viên tự thấy "3 phép so so với 1 phép AND".

### lec12-s05-02
- **Vấn đề 1:** mã giả thiếu đầu vào, đầu ra và thiếu ĐẾM.
  - **Đề xuất:** thêm "Đầu vào: bitmap X, Y gồm ⌈n_r/w⌉ từ; E. Đầu ra: bitmap Z". Thêm hai hàm con:
    - `ĐẾM(Z)`: cộng số bit 1 của từng từ (popcount).
    - `LẤY-ĐỊNH-DANH(Z)`: với mỗi từ khác 0, xuất j = (t−1)·w + vị trí bit; khối cần đọc là ⌈j/f_r⌉.

    Đặt tên `BÙ(X)` thay cho "bù".
- **Vấn đề 2:** "(n_A + 1)·n_r" không nói "+1" là gì và không có số ví dụ.
  - **Đề xuất:** ghi "n_A bitmap giá trị + 1 bitmap E (+1 nữa nếu có B_null)". Ví dụ: lương theo 2 khoảng là 3·12 = 36 bit. Với takes, 10 000 bit ≈ 1 250 byte, vừa một khối, nên một phép VÀ chỉ đọc 2 khối. Đây là số "2 khối" mà lec12-s06-01 dùng.
- **Vấn đề 3:** "khớp ít hay nhiều" đúng nhưng không dẫn tới kết luận nào.
  - **Đề xuất:** thêm hình điểm hòa vốn.
    - Trục ngang: |L₁| + |L₂| từ 0 tới 10 000.
    - Trục dọc: số phép toán.
    - Đường TRỘN chéo lên. Đường bitmap nằm ngang ở 313.
    - Hai đường cắt nhau ở khoảng 313. Vùng trái ghi "khớp ít: TRỘN rẻ hơn", vùng phải ghi "bitmap rẻ hơn".

    Hình này dẫn thẳng sang chỉ mục đảo ở lec12-s05-04.
- **Vấn đề 4:** phần đánh giá (313 ≪ 10 000) đứng trước ví dụ chạy tay.
  - **Đề xuất:** chuyển công thức 313 và hình điểm hòa vốn sang một trang "Đánh giá" đặt sau lec12-s05-03.

### lec12-s05-03
- **Vấn đề 1:** tiêu đề ghi "ba truy vấn" nhưng trang chỉ có hai câu hỏi. Dòng "bỏ VÀ với E: 9" là phản ví dụ, không phải truy vấn thứ ba.
  - **Đề xuất:** đổi tiêu đề thành "hai truy vấn và một phản ví dụ", hoặc thêm truy vấn thứ ba thật (ví dụ HOẶC trên lương).
- **Vấn đề 2:** lời giải "3" hiện ngay lượt bấm 2, cùng dòng với câu hỏi.
  - **Đề xuất:** để một lượt bấm trống cho sinh viên tự tính. Lời giải ghi cả `ĐẾM(VÀ) = 3`.
- **Vấn đề 3:** ở trạng thái cuối, các vạch gạch "xóa bản ghi 4" chồng lên đúng những hàng đã dùng cho truy vấn 1, trong khi hàng VÀ vẫn còn bit 4 = 1. Xem lại (hoặc in ra) sẽ khó hiểu.
  - **Đề xuất:** tách thành hai khung "trước xóa" (truy vấn 1) và "sau xóa" (truy vấn 2). Hoặc tách thành hai trang.
- **Vấn đề 4:** đã có nhãn "12 bit: 1 từ máy" nhưng bỏ lỡ chỗ dạy bit đệm.
  - **Đề xuất:** vẽ thêm 20 ô xám mờ sau cột 12, ghi "bit đệm". Ở hàng KHÔNG, các ô này thành 1. Ở hàng "VÀ với E", chúng về 0 vì E có 0 ở phần đệm. Khi đó E có hai vai trò thấy được bằng mắt: bỏ bản ghi đã xóa và bỏ bit đệm.

### Trang mới, đặt sau lec12-s05-03: "Cài đặt và đánh giá phép toán bitmap"
- **Bảng "Điểm | Lưu ý"**, theo cùng mẫu với lec12-s02-13, lec12-s03-08, lec12-s04-04:
  - gói bit vào từ 64 bit;
  - bit j nằm ở từ ⌈j/w⌉;
  - bit đệm của từ cuối luôn bằng 0 trong E;
  - xóa bản ghi thì xóa bit ở E (và ở bitmap giá trị);
  - đếm bằng popcount.
- **Bất biến:** sau t vòng, Z[1..t] bằng X op Y trên t·w bit đầu. Với KHÔNG: bit j của Z bằng 1 khi và chỉ khi bản ghi j tồn tại, không rỗng và không thỏa X.
- **Bảng chi phí:** tốt nhất = xấu nhất = trung bình = ⌈n_r/w⌉ phép. Đọc 2 khối. Bộ nhớ (n_A + 1)·n_r bit. Cột so sánh với TRỘN: từ min tới |L₁| + |L₂| − 1 phép so.

### lec12-s05-04
- **Vấn đề 1:** "64" không được giải thích.
  - **Đề xuất:** ghi "mỗi định danh lưu bằng số nguyên 64 bit".
- **Vấn đề 2:** chỉ mục đảo xuất hiện như một cấu trúc riêng, không nối với bitmap.
  - **Đề xuất:** trình bày như **cải tiến khi bitmap thưa**. Hình mở đầu: hàng bit của "clean" trên 3 tài liệu là 1 0 1, mũi tên "giữ vị trí bit 1" dẫn tới danh sách [1, 3]. Câu chốt: danh sách đảo là bitmap chỉ ghi lại các vị trí bit 1.
- **Vấn đề 3:** thiếu quy tắc chọn ở mức cả thuộc tính.
  - **Đề xuất:** thêm dòng: "một thuộc tính, mỗi bản ghi một giá trị: tổng danh sách 64·n_r bit, tổng bitmap n_A·n_r bit, nên danh sách gọn hơn khi n_A > 64". Câu này trả lời trực tiếp vế "ít giá trị và từ khóa" ở lec12-s05-00.
- **Vấn đề 4:** trang quá dày và không có công thức thời gian.
  - **Đề xuất:** tách thành hai trang.
    - Trang 1: định nghĩa, hình đọc ngược, so dung lượng.
    - Trang 2: thủ tục `TRUY-VẤN-ĐẢO(x₁, x₂, ⊙)` gồm TRA(x₁), TRA(x₂) trong từ điển từ khóa, đọc mỗi danh sách liền (1 định vị), rồi TRỘN. Kèm công thức q lần tra + q·t_S + Σ b_i·t_T, đúng công thức mà lec12-s06-02 dùng.

### lec12-s05-05
- **Vấn đề 1:** chưa có ứng dụng và chưa có ví dụ mở đầu.
  - **Đề xuất:** một dòng "máy tìm kiếm: người dùng gõ 3 từ; tài liệu chứa 2 trong 3 từ vẫn đáng trả, AND bỏ sót, OR trả quá nhiều". Dùng luôn data, clean, base để cho thấy AND trả rỗng còn OR trả cả 3 tài liệu.
- **Vấn đề 2:** TRỘN có đếm chỉ được mô tả bằng chú thích.
  - **Đề xuất:** viết hàm con `TRỘN-ĐẾM(D, L)` với ba nhánh tương ứng ba dòng chú thích. TRỘN-LẦN-LƯỢT gọi lại hàm này.
- **Vấn đề 3:** bất biến thiếu cách giữ.
  - **Đề xuất:** thêm ba dòng: khởi tạo đúng với i = 1; mỗi danh sách chứa u nhiều nhất một lần nên "bằng nhau" cộng đúng 1; "chỉ ở D" thì L[i] không chứa u nên giữ nguyên.

### lec12-s05-06
- **Vấn đề 1:** hàng D bị ghi đè qua các lượt bấm, nên ảnh cuối chỉ còn một hàng D với 6 vòng tròn đánh số chồng lên nhau.
  - **Đề xuất:** vẽ D thành ba hàng xếp chồng: "sau khởi tạo", "sau clean", "sau base". Mỗi hàng ghi số phép so ở lần đó. Ảnh cuối khi đó vẫn giữ được lịch sử.
- **Vấn đề 2:** công thức Σ không nói giả thiết.
  - **Đề xuất:** ghi "**xấu nhất**: các danh sách dài bằng nhau T/q và rời nhau, nên D tăng mỗi lần thêm T/q". Thêm **hình bậc thang**: q − 1 thanh ngang dài 2T/q, 3T/q, …, T. Phần diện tích tam giác chính là ≈ qT/2.
  - Thêm **tốt nhất**: các danh sách trùng nhau, D giữ độ dài T/q, tổng ≈ 2T.
  - Thêm **bộ nhớ**: D tới T định danh kèm bộ đếm.
- **Vấn đề 3:** 16,5T là tín hiệu cần cải tiến nhưng trang không nói.
  - **Đề xuất:** thêm dòng "**Cải tiến:** trộn q danh sách một lượt bằng heap, mỗi định danh qua heap một lần, O(T·log q); q = 32: ≈ 5T so với 16,5T (Bài 12.15, mạch 7)". Đây là vòng rút gọn: ý tưởng, mã giả, độ phức tạp, có thể làm hẳn một trang.

### lec12-s05-07
- **Vấn đề:** mã giả KHÔNG ở s05-02 đã dùng B_null, nên câu (b) lộ đáp án một phần. Trang cũng không có bài nào về chỉ mục đảo.
- **Đề xuất:**
  - Gợi ý nối với "mỗi cột một bit 1" của s05-01.
  - Thêm một câu nhanh: "từ khóa có trong 5 000 của 10⁶ tài liệu: lưu bitmap hay danh sách? 64·5 000 = 320 000 < 10⁶".

---

## Trình tự đề xuất cho cả mạch

1. **s05-00:** câu dẫn hai vế (ít giá trị → bitmap; từ hiếm → danh sách đảo).
2. **Bài toán, ứng dụng, tính chất:** nhắc lại bài toán 2 với hai điều kiện cụ thể trên takes. Ứng dụng: đếm trong phân tích dữ liệu. Ba tính chất: định danh liên tiếp; mỗi bản ghi một bit 1 mỗi thuộc tính; phủ định phải loại bản ghi đã xóa.
3. **Ý tưởng và định nghĩa:** hình TRỘN đặt cạnh hàng bit (s05-01 sửa).
4. **Mã giả:** VÀ, HOẶC, BÙ, KHÔNG, ĐẾM, LẤY-ĐỊNH-DANH.
5. **Ví dụ chạy tay:** s05-03 sửa, có bit đệm và hai khung trước/sau xóa.
6. **Cài đặt và đánh giá:** bất biến; chi phí tốt/xấu/trung bình; 2 khối; dung lượng; hình điểm hòa vốn.
7. **Cải tiến khi thưa: chỉ mục đảo:** vị trí bit 1 → danh sách; 64m < n_r; n_A > 64.
8. **Truy vấn trên chỉ mục đảo (vòng rút gọn):** thủ tục và công thức thời gian.
9. **k trong q:** bài toán, ứng dụng, mã giả với TRỘN-ĐẾM, bất biến và cách giữ.
10. **Ví dụ k = 2:** ba hàng D, hình bậc thang, tốt nhất và xấu nhất, trỏ tới cải tiến bằng heap.
11. **Bài tập:** 12.4 và một câu nhanh về chọn cấu trúc.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 8 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong3.md`.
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
Tôi đã đọc xong 8 ảnh, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo đầy đủ ở dưới.

# Nhận xét bản sửa mạch 5: Chỉ mục bitmap và chỉ mục đảo (lec12-s05-00 → lec12-s05-07)

## Tóm tắt

**Tôi không thấy thay đổi nào so với bản đã nhận xét lần trước.** Tôi so từng trang trong 8 ảnh và `mach.md` với mô tả trong `nhan-xet-truoc.md`. Nội dung, số liệu, mã giả và thứ tự lượt bấm đều trùng khớp:

- lec12-s05-01 vẫn mở bằng "Nhắc lại: TRỘN hai điều kiện", chưa có bài toán, ứng dụng hay tính chất.
- lec12-s05-03 vẫn có tiêu đề "Ba truy vấn bitmap", dù trang chỉ có hai câu hỏi.
- lec12-s05-05 vẫn ghi "k = q: quá ít; k = 1: quá nhiều".
- lec12-s05-06 vẫn dùng base = [2, 3], nên k = 2 và k = 1 cho cùng kết quả.
- Mạch 7 (lec12-s07-08, lec12-s07-09b) cũng chưa đổi số liệu.

Hai điểm đã được ghi nhận ở vòng trước vẫn còn và vẫn tốt:
- lec12-s05-03: tên hàng khớp mã giả; hàng đầu vào giữ nguyên.
- lec12-s05-06: đã bỏ nhãn "xấu nhất" gắn sai.

Cả 31 đề xuất còn mở của lần trước, kể cả hai mục ưu tiên cao nhất, vẫn chưa được thực hiện. **Nếu tác giả đã sửa thật thì nên kiểm lại: có thể ảnh và `mach.md` được xuất từ bản build cũ.**

Vì vậy báo cáo này không chép lại toàn bộ nhận xét cũ. Tôi viết lại mục Kể lại như sinh viên, nêu thêm năm vấn đề vòng trước chưa nêu, và gói các đề xuất thành **câu chữ cụ thể có thể dán thẳng lên trang**, xếp theo mức tác động.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 8 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh đã xếp, và TRỘN tìm giao, hợp, hiệu. Với hai danh sách 5 000 phần tử trên takes, TRỘN tốn tới 10 000 phép so (lec12-s05-00, lec12-s05-01).

Phần này đổi cách lưu: mỗi tập định danh thành một hàng bit, mỗi bản ghi một ô. Giao, hợp, bù khi đó làm theo từng từ máy: 313 phép AND, mỗi bitmap vừa một khối (lec12-s05-02, lec12-s05-03). Với từ khóa hiếm, hàng bit gần như toàn 0, nên ta lưu danh sách đảo và quay về TRỘN (lec12-s05-04). Cuối mạch, TRỘN được mở rộng thành "ít nhất k trong q từ khóa" (lec12-s05-05, lec12-s05-06).

**Không rút ra được từ trang chiếu:**
- Hai điều kiện nào trên takes, mỗi điều kiện khớp 5 000 bản ghi; đầu ra là danh sách định danh hay số bản ghi (lec12-s05-01).
- Hệ thật nào dùng bitmap, và dùng để làm gì. Trên trang chỉ có nhãn góc "phân tích dữ liệu" (lec12-s05-01).
- Vì sao "ít giá trị" thì hợp với bitmap (lec12-s05-00). Muốn hiểu, sinh viên phải tự ghép với 64m < n_r ở lec12-s05-04.
- Vì sao máy tìm kiếm cần "ít nhất k". Trang không nói k = q chính là VÀ và k = 1 chính là HOẶC (lec12-s05-05).

### 2. Từng phương pháp

**a) Chỉ mục bitmap, lec12-s05-01**
- *Ý tưởng:* mỗi giá trị có một hàng bit. Ô j bật khi bản ghi j còn tồn tại và mang giá trị đó.
- *Cách dựng:* đi qua 12 giảng viên. Ở hàng Finance, ghi 1 tại cột 2 (Wu) và cột 9 (Singh); các ô khác ghi 0.
- *Vì sao giải được vấn đề:* bản ghi j luôn ở cột j, nên giao hai tập là AND theo cột. Finance AND "= 80 000" bật đúng ô 9, tức Singh, khối 3.
- *Khác TRỘN:* TRỘN chỉ lưu định danh khớp; bitmap lưu một bit cho mọi bản ghi.
- **Không rút ra được (lec12-s05-01):**
  - Trên hình có hàng "theo khoảng lương", nhưng định nghĩa chỉ nói "mỗi giá trị a".
  - Nhãn "mỗi cột một bit 1" phát biểu điều gì, và dùng vào việc gì.

**b) VÀ, HOẶC, lec12-s05-02**
- *Ý tưởng:* cắt hàng bit thành các từ w bit. Một lệnh máy xử lý w bản ghi cùng lúc.
- *Từng bước:* AND từ 1 của X với từ 1 của Y và ghi vào Z, rồi tới từ 2, và cứ thế tới từ cuối. HOẶC làm y hệt với OR.
- *Vì sao giải được:* số phép chỉ phụ thuộc số từ (313), không phụ thuộc số bản ghi khớp.
- **Không rút ra được (lec12-s05-02):**
  - Khi nào TRỘN lại rẻ hơn bitmap. Câu "khớp ít hay nhiều" không dẫn tới kết luận nào.
  - Từ Z làm sao ra "mấy bản ghi" (đếm bit 1) và ra khối cần đọc.
  - X[t] là *từ* thứ t, còn B_a[j] ở trang trước là *bit* thứ j, cùng một kiểu ngoặc.

**c) KHÔNG, lec12-s05-02 và lec12-s05-03**
- *Từng bước:* đảo mọi bit của X, rồi AND với E để bỏ bản ghi đã xóa. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao cần E:* hình ở lec12-s05-03 cho thấy rất rõ. BÙ(Comp. Sci.) có 9 bit 1, trong đó ô 4 (đã xóa) "bù thành 1". Sau khi AND với E còn 8.
- **Không rút ra được:**
  - Vì sao bản ghi có giá trị rỗng thì "không trả" (lec12-s05-02).
  - Nhãn "12 bit: 1 từ máy" (lec12-s05-03): với w = 32, 20 bit thừa sau BÙ cũng thành 1, xử lý thế nào?
  - Nhãn "bỏ VÀ E: 9" đọc được hai nghĩa (xem vấn đề mới N1).

**d) Chỉ mục đảo, lec12-s05-04**
- *Ý tưởng:* mỗi từ khóa giữ danh sách tài liệu chứa nó, xếp tăng.
- *Từng bước:* tra q từ, mỗi danh sách tốn một lần định vị, rồi TRỘN với ∩, ∪ hoặc ∖.
- *Vì sao giải được:* từ hiếm (10³ trong 10⁶ tài liệu) chỉ cần 64 000 bit, so với 10⁶ bit của bitmap.
- *Khác bitmap:* chỉ lưu vị trí khớp, quay lại dùng TRỘN.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 từ đâu ra.
  - Dòng takes "320 000 > 10⁴" kết luận điều gì.
  - Truy vấn tốn bao nhiêu ms.
  - Chỉ mục đảo là *cải tiến* của bitmap hay một cấu trúc khác hẳn.

**e) TRỘN-ĐẾM và TRỘN-LẦN-LƯỢT, lec12-s05-05 và lec12-s05-06**
- *Ý tưởng:* trộn từng danh sách vào một danh sách tích lũy D; mỗi định danh mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy danh sách đầu, mỗi định danh số lần 1.
  2. TRỘN-ĐẾM D với danh sách kế: có ở cả hai thì cộng 1; chỉ ở danh sách mới thì số lần là 1; chỉ ở D thì giữ nguyên.
  3. Cuối cùng xuất các định danh có số lần ≥ k.
- *Vì sao đúng:* trang có câu bất biến, nhưng **không có lập luận vì sao ba nhánh giữ được nó** (lec12-s05-05).
- **Không rút ra được:**
  - "Ít nhất 2" lọc được gì. Trong ví dụ, k = 2 và k = 1 đều ra cả ba định danh (lec12-s05-06).
  - Câu "L(x₁) nằm trong D suốt q − 1 lần trộn" dẫn tới kết luận gì: thứ tự trộn có quan trọng không, có cách nào tốt hơn không (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| B_a[j] = 1 (s05-01) | Ô j của hàng a bật khi bản ghi j còn và có giá trị a | Hàng "theo khoảng" nằm ngoài định nghĩa |
| 5 000 + 5 000 = 10 000 (s05-01) | Số phép so tối đa của TRỘN bằng tổng hai độ dài | Hai điều kiện nào: **không rút ra được (s05-01)**. Lệch với "−1" ở s05-04 |
| (n_A + 1)·n_r bit (s05-02) | Mỗi giá trị một hàng n_r bit, cộng một hàng | "+1" là E: chỉ đoán được (**s05-02**). Có B_null thì thành +2 |
| X = từ 1 … từ ⌈n_r/w⌉ (s05-02) | Cắt hàng bit thành các từ máy | Bit đệm ở từ cuối: **không rút ra được (s05-02, s05-03)** |
| ⌈10 000/32⌉ = 313 ≪ 10 000 (s05-02) | (1) số lệnh AND, như nhau mọi lúc; (2) số phép so tối đa của TRỘN | Thiếu bước đếm bit; thiếu điểm hòa vốn |
| ⌈10 000/(8·4096)⌉ = 1 (s05-02) | Mỗi bitmap vừa một khối | "8 bit/byte, khối 4 096 byte": **không rút ra được (s05-02)**. Thiếu hệ quả bằng ms |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách gọn hơn khi số khớp m nhỏ | Vì sao 64: **không rút ra được (s05-04)**. Dòng takes thiếu kết luận |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Trộn một lần, mỗi danh sách định vị một lần | Không có ms |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần i: D dài tới (i − 1)T/q, cộng danh sách mới T/q, rồi cộng cấp số | "+T/q của L[i]" phải tự suy |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận trên là 10, đếm thật được 5. Với 32 từ, khoảng 16,5 lần T | Vì sao chọn q = 32, và 16,5T nhiều hay ít: **không rút ra được (s05-06)** |

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Nhóm đề xuất (trang) | Số mục | Trạng thái |
|---|---|---|
| Lý do chọn trong dòng phụ (s05-00) | 2 | Chưa |
| Bài toán có số liệu, ứng dụng, bitmap theo khoảng, tính chất, hình TRỘN cạnh hàng bit (s05-01): **ưu tiên 2** | 5 | Chưa |
| 4096 và ms, "+1", X[t], BÙ/ĐẾM, điểm hòa vốn, chuyển phần đánh giá (s05-02) | 6 | Chưa |
| Tiêu đề, ĐẾM trong lời giải, bit đệm, dòng "xóa bản ghi" (s05-03) | 4 | Chưa. Tên hàng và giữ hàng đầu vào đã làm từ vòng trước |
| Trang mới "Cài đặt và đánh giá bitmap" | 1 | Chưa |
| Số 64, vai cải tiến, quy tắc n_A > 64, TRUY-VẤN-ĐẢO và công thức ms (s05-04) | 4 | Chưa |
| k = q là VÀ, k = 1 là HOẶC; cách giữ bất biến (s05-05) | 2 | Chưa |
| base = [2, 4] (**ưu tiên 1**); viết rõ (1); xấu nhất, tốt nhất, bộ nhớ; hình bậc thang; trỏ tới heap (s05-06) | 6 | Chưa. Chỉ có "bỏ nhãn xấu nhất" đã làm từ vòng trước |
| Gợi ý bài tập; vị trí bài tập (s05-07) | 2 | Chưa |

---

## Đối chiếu trình tự NT-DSFA-14

Tôi coi phép toán bitmap là **thuật toán chính 1**, TRỘN-LẦN-LƯỢT là **thuật toán chính 2**, và truy vấn trên chỉ mục đảo là **thuật toán phụ**.

### Thuật toán chính 1: phép toán trên bitmap

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | Ngầm | s05-01 | Chỉ có "Nhắc lại"; không có đầu vào, đầu ra |
| Ví dụ | Có | s05-01 | Finance ∧ = 80 000 → Singh |
| Ứng dụng | **Thiếu** | s05-01 | Chỉ có nhãn góc |
| Tính chất (có chứng minh) | **Thiếu** | s05-01 | "mỗi cột một bit 1" chỉ là nhãn |
| Ý tưởng | Có | s05-01, s05-02 | |
| Mã giả có hàm con, gọi lại | Có, thiếu | s05-02 | KHÔNG gọi lại VÀ, tốt. Thiếu ĐẾM và BÙ thành hàm |
| Ví dụ chạy tay ngay sau mã giả | **Lệch** | s05-02 → s05-03 | Phần đánh giá (313, 1 khối) chen giữa mã giả và ví dụ |
| Hiện dần theo lượt bấm | Tốt | s05-03 | |
| Cài đặt | **Thiếu** | — | Mạch 2, 3, 4 đều có trang cài đặt |
| Bất biến và cách giữ | **Thiếu** | — | |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | Một phần | s05-02 | Không nói "mọi trường hợp như nhau"; không có ms |
| Cải tiến | **Thiếu vai** | s05-04 | Chỉ mục đảo không được giới thiệu là cải tiến khi bitmap thưa |
| Bài tập | Sai chỗ | s05-07 | Nằm sau cả hai thuật toán kia |

### Thuật toán phụ: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Ý tưởng | Có (s05-04) | |
| Mã giả | Một phần (s05-04) | Chỉ có ba lời gọi TRỘN; thiếu bước tra từ điển và đọc danh sách |
| Độ phức tạp | Một phần (s05-04) | Thiếu q·t_S + Σb_i·t_T, trong khi bảng tổng kết lec12-s06-02 dùng chính công thức này |

### Thuật toán chính 2: TRỘN-LẦN-LƯỢT

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Bài toán | Có (s05-05) | |
| Ví dụ trước mã giả | **Thiếu** | |
| Ứng dụng | **Thiếu** | lec12-s01-10 có "máy tìm kiếm · 2 trong 3 từ khóa" nhưng trang này không nhắc |
| Tính chất | **Thiếu** | "L chứa u nhiều nhất một lần" chỉ nằm trong chú thích mã |
| Ý tưởng, mã giả | Tốt (s05-05) | |
| Ví dụ chạy tay, hiện dần | Hình tốt, **ví dụ hỏng** (s05-06) | k = 2 không lọc được gì |
| Cài đặt | **Thiếu** | |
| Bất biến và cách giữ | Một nửa (s05-05) | Có bất biến, không có cách giữ |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất | Một phần (s05-06) | Chỉ có trường hợp các danh sách cùng dài |
| Cải tiến | **Thiếu** | Câu "Trực quan" chỉ ra chỗ yếu rồi bỏ lửng; không trỏ tới heap (lec12-s07-09) |
| Bài tập | **Thiếu** | 12.15 nằm ở mạch 7, không được trỏ tới |

---

## Vấn đề mới (vòng trước chưa nêu)

- **N1 (lec12-s05-03):** nhãn "bỏ VÀ E: 9" đọc được hai nghĩa: "bỏ (bản ghi) nhờ VÀ E" hoặc "nếu bỏ bước VÀ E thì ra 9". Nên đổi thành "không VÀ E: 9, sai (đếm cả bản ghi 4)".
- **N2 (lec12-s05-01 và lec12-s05-03):** định nghĩa nói B_a[j] = 1 chỉ khi bản ghi j *tồn tại*. Thế nhưng sau khi xóa bản ghi 4, hai hàng Physics và ≥ 80 000 ở lec12-s05-03 vẫn có bit 4 = 1, vì vùng "sau xóa" không vẽ lại chúng. Sinh viên đọc kỹ sẽ thấy mâu thuẫn. Có hai cách sửa:
  - thêm dòng "xóa bản ghi j: tắt bit j ở E và ở bitmap giá trị của nó";
  - hoặc vẽ mờ hai hàng đó trong vùng "sau xóa", với bit 4 = 0.
- **N3 (lec12-s05-07):** định nghĩa ở lec12-s05-01 ("tồn tại *và* có A = a") cộng dòng B_null trong mã giả lec12-s05-02 gần như cho sẵn đáp án Bài 12.4. Bài tập nên hỏi theo hướng "vì sao" (xem đề xuất ở dưới) để còn việc cho sinh viên làm.
- **N4 (lec12-s05-02):** đã giả định định danh 64 bit (s05-04) và khối 4 KB (s05-02) thì có sẵn số để so I/O, nhưng trang chưa tính. Mỗi danh sách 5 000 định danh tốn 40 000 byte, tức 10 khối. Khi đó:
  - TRỘN đọc 2·4 + 20·0,1 = **10 ms**;
  - bitmap đọc 2·4 + 2·0,1 = **8,2 ms**.

  Chỉ một dòng này đã trả lời "bitmap thắng ở đâu" bằng đúng đơn vị ms mà mạch 1–4 dùng.
- **N5 (lec12-s05-06):** ngay trên trang đã thấy cận "10 ≥ 5" lỏng gấp đôi. Đếm theo đúng ≤ |D| + |L| − 1 thì được 3 + 4 = 7. Nên ghi "cận thô, bỏ −1 và lấy |D| lớn nhất" để sinh viên khỏi tưởng tính sai.

---

## Đề xuất theo trang (câu chữ cụ thể)

### lec12-s05-00
Thay dòng phụ bằng:

> ít giá trị → mỗi bitmap nhiều bit 1 → bitmap · từ khóa hiếm → bitmap gần toàn 0 → danh sách đảo · ít nhất k trong q

### lec12-s05-01 (sửa trước nhất trong phần bitmap)
1. **Bài toán:** thay "Nhắc lại" bằng
   > **Bài toán.** takes: semester = Fall (≈ 5 000) và grade ∈ {A, A−} (≈ 5 000, giả định). Đầu ra: số bản ghi thỏa. TRỘN: tới 9 999 phép so.
2. **Ứng dụng**, một dòng:
   > Hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị: chỉ đếm bit 1, không đọc bản ghi.

   Câu này nối với lec12-s01-10.
3. **Bitmap theo khoảng:** thêm "mỗi khoảng giá trị cũng có thể có một bitmap" ngay trước hàng "theo khoảng lương". Bài 12.13 (lec12-s07-06) cần đúng ý này.
4. **Tính chất:** thay nhãn "mỗi cột một bit 1" bằng
   > **Tính chất.** Mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính.

   Viền đậm cột 4 ở hai hàng lương (0 và 1) để minh họa.
5. **Hình đề xuất, 3 lượt bấm:**
   - *Lượt 1, bên trái:* [2, 9] và [9, 12] nối bằng 3 vòng tròn phép so, cùng kiểu hình ở lec12-s04-03.
   - *Lượt 2, bên phải:* hai hàng 12 bit như hình hiện có.
   - *Lượt 3:* một khung bao 12 cột, ghi "1 phép AND".

   Câu chốt dưới hình: "3 phép so ↔ 1 phép AND; trên takes: 9 999 ↔ 313".

### lec12-s05-02
- Thêm hai hàm con:
  - `BÙ(X)`;
  - `ĐẾM(Z)`: cộng số bit 1 (popcount) của từng từ.

  Ví dụ ở lec12-s05-03 hỏi "mấy bản ghi?", nên mã giả cần có bước trả lời câu này.
- Đổi chú thích thành "X[t]: từ máy thứ t (w bit), khác B_a[j]: bit thứ j".
- Ghi "(n_A + 1): n_A bitmap giá trị + E; có B_null thì + 2".
- Thay câu "Trực quan" bằng kết luận có điểm hòa vốn:
  > Bitmap luôn ⌈n_r/w⌉ = 313 phép; TRỘN tới |L₁| + |L₂| − 1. TRỘN rẻ hơn khi |L₁| + |L₂| ≤ 313.

  Kèm hình nhỏ: trục ngang |L₁| + |L₂| từ 0 tới 10 000; đường TRỘN chéo lên; đường bitmap nằm ngang ở 313; hai vùng ghi "TRỘN rẻ hơn" và "bitmap rẻ hơn".
- Chuyển hàng công thức (1)–(3) sang trang đánh giá đặt sau lec12-s05-03, ghi rõ "khối 4 KB = 8·4 096 bit (giả định)", và thêm dòng N4 (10 ms và 8,2 ms).

### lec12-s05-03
- Đổi tiêu đề thành "Ví dụ: hai câu hỏi, ba phép toán".
- Ghi lời giải dạng "ĐẾM(VÀ) = 3" và "ĐẾM(KHÔNG) = 8".
- Sửa nhãn theo N1.
- Thêm dòng "xóa bản ghi j: tắt bit j ở E và ở bitmap giá trị" (N2).
- **Bit đệm:**
  - vẽ 4 ô xám mờ sau cột 12, ghi "… 20 bit đệm (w = 32)";
  - ở hàng BÙ, các ô đệm thành 1;
  - ở hàng KHÔNG, chúng về 0 vì E luôn có 0 ở phần đệm.

  Như vậy E có hai vai trò nhìn thấy được: bỏ bản ghi đã xóa và bỏ bit đệm.

### Trang mới sau lec12-s05-03: "Cài đặt và đánh giá phép toán bitmap"
- **Bảng "Điểm | Lưu ý"**, cùng mẫu với lec12-s04-04:
  - gói bit vào từ 64 bit;
  - bit j nằm ở từ ⌈j/w⌉;
  - bit đệm của E luôn 0;
  - xóa bản ghi thì tắt bit ở cả E;
  - đếm bằng popcount.
- **Bất biến:**
  - VÀ: "sau t vòng, Z[1..t] = X AND Y trên t·w bit đầu";
  - KHÔNG: "bit j = 1 ⇔ bản ghi j tồn tại, không rỗng, không thỏa X".
- **Chi phí:**
  - tốt nhất = xấu nhất = trung bình = ⌈n_r/w⌉ phép;
  - 2 khối, 8,2 ms;
  - bộ nhớ (n_A + 1)·n_r bit;
  - đặt cạnh TRỘN: từ min(|L₁|, |L₂|) tới |L₁| + |L₂| − 1 phép so.
- **Bài tập 12.4** (chuyển lên từ s05-07) đặt ngay sau trang này.

### lec12-s05-04
- Ngay sau "64m < n_r", ghi "(mỗi định danh 64 bit)". Cuối dòng takes ghi "→ takes: bitmap gọn hơn".
- **Vai cải tiến khi bitmap thưa:**
  - thêm hàng nhỏ "bitmap của clean: 1 0 1", mũi tên "chỉ giữ vị trí bit 1" chỉ tới [1, 3];
  - câu chốt: "danh sách đảo = bitmap chỉ ghi các vị trí bit 1".
- Thêm quy tắc cho cả thuộc tính: "danh sách 64·n_r bit, bitmap n_A·n_r bit: danh sách gọn hơn khi n_A > 64".
- Thêm thủ tục `TRUY-VẤN-ĐẢO(x₁, x₂, ⊙)` gồm ba bước: tra từ điển, đọc mỗi danh sách liền (1 định vị), rồi TRỘN. Kèm công thức q·t_S + Σb_i·t_T và ví dụ "2 danh sách 1 khối: 8,2 ms". Nếu trang chật thì tách làm hai trang.

### lec12-s05-05
- Thay dòng "k = q: quá ít; k = 1: quá nhiều" bằng:
  > Máy tìm kiếm, 3 từ: k = 3 là VÀ, dễ trả rỗng; k = 1 là HOẶC, trả quá nhiều; tài liệu chứa 2 trong 3 từ vẫn đáng trả.

  Mạch 7 (lec12-s07-08) đã có câu này; đặt ở đây thì sinh viên gặp đúng lúc.
- Đặt **cách giữ bất biến** cạnh dòng bất biến, theo ba nhánh:
  - *khởi tạo:* đúng với i = 1;
  - *bằng nhau:* L[i] tăng nghiêm ngặt nên chứa u đúng một lần, do đó cộng 1;
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên;
  - *chỉ ở L:* L[1..i−1] không chứa u, nên số lần là 1.

### lec12-s05-06 (ưu tiên số 1)
- **Đổi base thành [2, 4].** Tôi đã chạy lại tay:
  - lần trộn 2 so 1–2, 2–2, 3–4, rồi chép 4 với số lần 1: vẫn 3 phép so;
  - T = 6, và dòng "10 ≥ 5" giữ nguyên.
- Kết quả mới:
  - k = 3: ∅;
  - **k = 2: {1, 2}**; ô 3 và ô 4 một chấm, tô mờ, nhãn "< 2: bỏ";
  - k = 1: {1, 2, 3, 4}.
- Sửa đồng bộ các trang khác:
  - lec12-s05-04: thẻ 3 chỉ còn "clean", thêm thẻ 4 "base", và "data OR base = [1, 2, 4]";
  - lec12-s07-08 và hình heap ở lec12-s07-09b.
- Viết rõ chú thích (1):
  > Lần i so tới |D| + |L[i]| ≤ (i − 1)T/q + T/q = iT/q (cận thô).
- **Nối câu "Trực quan" vào kết luận:**
  - *Xấu nhất:* L[1] dài gần T thì tổng ≈ (q − 1)T; với q = 32 là 31T, so với 16,5T khi các danh sách cùng dài.
  - *Cải tiến rẻ:* trộn từ danh sách ngắn nhất.
  - *Tốt nhất:* các danh sách trùng nhau, tổng ≈ 2T.
  - *Bộ nhớ:* D tới T cặp (định danh, số lần).
  - *Cải tiến:* heap, O(T log q), Bài 12.15 (lec12-s07-09).
- **Hình bậc thang (một lượt bấm):** q − 1 thanh ngang dài 2T/q, 3T/q, …, T xếp chồng; nửa tam giác có diện tích ≈ qT/2. Sinh viên thấy được công thức mà không cần cộng cấp số.

### lec12-s05-07
- Đổi câu (a) thành:
  > Vì sao E = HOẶC của mọi bitmap giá trị? Dùng tính chất "một bit 1 mỗi bản ghi" (lec12-s05-01).
- Đổi câu (b) thành:
  > Có giá trị rỗng thì công thức (a) thiếu bản ghi nào; sửa bằng B_null.
- Thêm một câu nhanh: "từ có trong 5 000 của 10⁶ tài liệu: bitmap hay danh sách?". Thêm dòng trỏ tới 12.13 và 12.15 ở mạch 7.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-06:** base = [2, 4], sửa đồng bộ lec12-s05-04 và mạch 7; viết rõ (1); nối câu "Trực quan" với xấu nhất và cải tiến (heap).
2. **lec12-s05-01:** bài toán có số liệu, ứng dụng, tính chất "một bit 1 mỗi bản ghi", hình TRỘN cạnh hàng bit.
3. **lec12-s05-05:** k = q là VÀ, k = 1 là HOẶC; cách giữ bất biến.
4. **lec12-s05-02:** BÙ và ĐẾM; X[t]; "+1"; điểm hòa vốn; chuyển phần đánh giá ra sau ví dụ, kèm 10 ms và 8,2 ms (N4).
5. **Trang mới "Cài đặt và đánh giá bitmap"**, rồi chuyển bài 12.4 lên ngay sau.
6. **lec12-s05-04:** số 64; vai cải tiến khi bitmap thưa; TRUY-VẤN-ĐẢO và công thức ms.
7. **lec12-s05-03:** tiêu đề, ĐẾM, N1, N2, bit đệm. **lec12-s05-07:** đổi câu hỏi theo N3.

---

## Chấm điểm

Nội dung trang không đổi so với vòng trước, nên điểm giữ nguyên. Hai tiêu chí "Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên: còn nhiều chỗ "không rút ra được từ trang chiếu", nhất là ở lec12-s05-01, lec12-s05-02 và lec12-s05-06. "Liên kết ví dụ–toán" cũng chưa thể từ 9 trở lên vì ý 3 còn hổng ở các số 4096, 64 và q = 32.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7 |

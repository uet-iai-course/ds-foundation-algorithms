# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-03a, lec12-s05-03b, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong7.md`.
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

**Vòng này chỉ có hai thay đổi nhìn thấy trên trang:**
1. **lec12-s05-01:** dòng nhắc lại đổi thành 5 000 + 5 000 − 1 = 9 999, khớp với lec12-s05-03b.
2. **lec12-s05-02:** câu "Trực quan" chuyển lên đầu trang, đứng trước phần khai triển X và mã giả.

**Tám trang còn lại giống hệt bản trước:** lec12-s05-00, s05-03, s05-03a, s05-03b, s05-04, s05-05, s05-06, s05-07. Gần như mọi mục trong 8 ưu tiên lần trước chưa được làm.

**Hai điểm mới cần biết:**
- **Hai số 10 000 và 9 999 nay nằm sát nhau.** lec12-s05-00 vẫn ghi "TRỘN tốn tới 10 000 phép so", trang ngay sau ghi 9 999. Trước đây hai số cách nhau vài trang, nay sinh viên thấy chúng liền nhau. Gốc của số 10 000 là lec12-s04-05b ("Kết luận: … TRỘN tới 10 000"), và lec12-s06-04 lặp lại số này.
- **Nhãn trục ngang lec12-s05-03b chưa sửa trên hình.** Mô tả hình trong `mach.md` ghi "số định danh mỗi danh sách", nhưng ảnh vẫn chỉ có "m: số định danh". Sinh viên chỉ thấy ảnh, nên phần sửa này chưa tới được họ.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 10 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 dạy TRỘN: lấy giao, hợp, hiệu của hai danh sách định danh đã xếp. Trên takes, hai danh sách 5 000 phần tử tốn tới 9 999 phép so. Mạch này viết mỗi tập định danh thành một hàng bit, cột j là bản ghi j. Giao, hợp, bù khi đó thành AND, OR, NOT trên từng từ máy: luôn 313 lệnh, khớp ít hay nhiều cũng vậy.

Khi khớp ít (dưới khoảng 156 định danh mỗi danh sách, hoặc từ khóa hiếm), hàng bit vừa tốn chỗ vừa chậm hơn TRỘN. Mạch quay về danh sách, gọi là chỉ mục đảo, rồi mở rộng TRỘN cho câu hỏi "ít nhất k trong q từ khóa".

**Không rút ra được từ trang chiếu:**
- **lec12-s05-00 so với lec12-s05-01:** TRỘN tốn 10 000 hay 9 999 phép so.
- **lec12-s05-01, bài toán chưa rõ:**
  - "Hai điều kiện" trên takes là những điều kiện nào.
  - Đầu ra là *số* bản ghi hay *tập* bản ghi.
  - Vì sao bài toán chuyển từ takes, 10 000 bản ghi, sang hình 12 giảng viên mà không có câu nối.
- **lec12-s05-01, ứng dụng:** hệ thật nào dùng bitmap, để làm gì. Trang chỉ có nhãn góc "phân tích dữ liệu".
- **lec12-s05-00:** vì sao "ít giá trị" thì hợp với bitmap, và vì sao "từ khóa hiếm" thì hợp với danh sách.
- **lec12-s05-05:** ai cần "ít nhất k trong q", và k = 1 (HOẶC) dở ở chỗ nào.

### 2. Từng phương pháp

**a) Chỉ mục bitmap (lec12-s05-01)**
- *Ý tưởng:* mỗi giá trị có một hàng bit. Ô j bật khi bản ghi j còn tồn tại và mang giá trị đó.
- *Từng bước:* đi qua 12 giảng viên. Hàng Finance bật ô 2 (Wu) và ô 9 (Singh). Hàng "= 80 000" bật ô 9 và ô 12. AND theo cột thì chỉ còn ô 9: Singh, khối 3.
- *Vì sao giải được vấn đề:* cùng một cột là cùng một bản ghi, nên không phải so định danh nào.
- *Khác TRỘN ở đâu:* TRỘN chỉ lưu các định danh khớp; bitmap lưu một bit cho *mọi* bản ghi.
- **Không rút ra được (lec12-s05-01):**
  - Định nghĩa nói "mỗi giá trị a", nhưng hai hàng dưới lại theo *khoảng* lương.
  - Nhãn "đúng một bit 1" và cột 4 viền đậm muốn nói tính chất gì, dùng vào đâu.
  - Vì sao định nghĩa phải có chữ "tồn tại".

**b) VÀ, HOẶC (lec12-s05-02, lec12-s05-03)**
- *Ý tưởng (câu "Trực quan" mới):* một phép toán xử lý w bit.
- *Từng bước:* AND từ 1 của X với từ 1 của Y, ghi vào Z; sang từ 2; cứ thế tới từ cuối. HOẶC làm y hệt với OR.
- Hình lec12-s05-03 cho thấy rõ: HOẶC một phép, rồi VÀ một phép, ra ba ô 4, 6, 11.
- **Không rút ra được:**
  - Cụm "khớp ít hay nhiều" ở lec12-s05-02 thiếu động từ. Phải đoán là "dù khớp ít hay nhiều, chi phí vẫn vậy".
  - Câu "Trực quan" chỉ nói về *chi phí*. Nó không nói vì sao AND theo cột cho đúng phép giao: cột j của mọi bitmap là cùng bản ghi j.
  - Từ hàng Z làm sao ra "3 bản ghi": mã giả không có bước đếm bit 1 (lec12-s05-02, s05-03).
  - Nhãn ghi "12 bit: 1 từ máy" trong khi w = 32 (lec12-s05-03). Sinh viên không biết 20 bit còn lại của từ ra sao.

**c) KHÔNG (lec12-s05-02, lec12-s05-03)**
- *Từng bước:* đảo mọi bit; AND với E để bỏ bản ghi đã xóa; nếu có B_null thì AND thêm phần bù của B_null.
- Hình cho thấy vì sao cần E: ô 4 đã xóa bị "bù thành 1"; AND với E thì còn 8 bit 1.
- **Không rút ra được:**
  - Vì sao bản ghi có giá trị rỗng thì "không trả" (lec12-s05-02).
  - Nhãn "bỏ VÀ E: 9" đọc được hai nghĩa: "bỏ bước VÀ E thì ra 9" hay "đã bỏ 9" (lec12-s05-03).
  - Dòng "KHÔNG" ở lec12-s05-03a không có bước B_null, lệch với mã giả.

**d) Cài đặt và chi phí đọc đĩa (lec12-s05-03a)**
- Sinh viên kể được:
  - w = 32 bit, nên 10 000 bit chia thành 313 từ;
  - đọc hai bitmap là hai lần đọc rời, 8,2 ms;
  - đọc hai danh sách là hai lần định vị cộng 20 lát truyền, 10 ms.
- **Không rút ra được (lec12-s05-03a):**
  - Vì sao 1 250 byte là "1 khối", và vì sao 5 000 định danh chiếm 10 khối. Chưa trang nào cho kích thước khối hay kích thước một định danh.
  - Kết luận rút ra là gì. Về đọc đĩa, 8,2 và 10 ms gần nhau, nên chỗ bitmap thắng thật nằm ở đâu?

**e) Tính đúng và điểm hòa vốn (lec12-s05-03b)**
- Sinh viên kể được:
  - AND tốn ⌈n_r/w⌉ lệnh trong mọi trường hợp;
  - TRỘN tốn theo dữ liệu, nên với m nhỏ thì đường TRỘN nằm dưới;
  - hai đường cắt nhau tại m = 157.
- **Không rút ra được (lec12-s05-03b):**
  - "t từ đầu của Z đúng" là đúng theo nghĩa nào. Bảng không có bước khởi tạo.
  - Vì sao "chỉ ghi Z[t]" là đủ để Z[t] đúng.
  - m là số định danh *mỗi* danh sách hay tổng hai danh sách. Trục ghi "m: số định danh", nhưng 2m − 1 ngầm định hai danh sách cùng dài m.
  - Đường TRỘN là ca xấu nhất hay ca thường.
  - So một "phép so" với một "phép AND" có công bằng không.
  - Số 64 trong "64m < n_r" từ đâu ra. Chưa trang nào trước nhắc tới 64.
  - KHÔNG cho đúng tập cần tìm: không có chứng minh.

**f) Chỉ mục đảo (lec12-s05-04)**
- *Ý tưởng:* mỗi từ khóa giữ một danh sách tăng các tài liệu chứa nó.
- *Từng bước:* tra q từ, đọc mỗi danh sách bằng một lần định vị, rồi TRỘN với ∩, ∪ hoặc ∖.
- *Vì sao giải được:* từ hiếm (có trong 10³ của 10⁶ tài liệu) chỉ cần thanh 64 000 bit thay vì 10⁶ bit. Hai thanh cùng tỉ lệ cho thấy rõ điều này.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 ở đâu ra (mỗi định danh 8 byte?).
  - Dòng takes "320 000 > 10⁴" kết luận gì.
  - Một truy vấn tốn bao nhiêu ms. lec12-s06-02 sau này dùng q·t_S + Σb_i·t_T như đã học.
  - Danh sách đảo chính là vị trí các bit 1 của bitmap, tức là cách cải tiến bitmap khi bitmap thưa.

**g) TRỘN-ĐẾM, TRỘN-LẦN-LƯỢT (lec12-s05-05, lec12-s05-06)**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D. Mỗi định danh mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy data: ô 1 và ô 2, mỗi ô một chấm.
  2. Trộn với clean, 2 phép so: ô 1 thành hai chấm, thêm ô 3 một chấm.
  3. Trộn với base, 3 phép so: ô 2 thành hai chấm, thêm ô 4.
  4. Giữ các ô có từ 2 chấm trở lên: {1, 2}.
- *Khác TRỘN thường:* TRỘN thường xuất hoặc bỏ một định danh. Ở đây định danh nào cũng được giữ, kèm một số đếm.
- **Không rút ra được:**
  - Vì sao nhánh "chỉ ở L" được gán số lần 1, và nhánh "chỉ ở D" giữ nguyên là đúng (lec12-s05-05).
  - Câu "L(x₁) nằm trong D suốt q − 1 lần trộn" dẫn tới kết luận gì (lec12-s05-06). Câu này lại hiện *sau* công thức.
  - 16,5T là nhiều hay ít, và có cách nào tốt hơn (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| 5 000 + 5 000 − 1 = 9 999 (s05-01) | Hai danh sách 5 000; mỗi phép so đẩy ít nhất một con trỏ; phép so cuối làm cạn một danh sách | Trang trước ghi 10 000. Hai điều kiện là gì: **không rút ra được (s05-00, s05-01)** |
| B_a[j] = 1 (s05-01) | Ô j của hàng a bật khi bản ghi j tồn tại và có giá trị a | Hàng "theo khoảng" nằm ngoài định nghĩa |
| X = từ 1 … từ ⌈n_r/w⌉ (s05-02) | Cắt hàng bit thành các từ máy w bit | Từ cuối thiếu bit thì làm sao: **không rút ra được (s05-02, s05-03, s05-03a)** |
| (n_A + 1)·n_r bit (s05-02) | Mỗi giá trị một hàng n_r bit, cộng hàng E | Có B_null thì cần thêm một hàng: **không rút ra được (s05-02)** |
| w = 32; ⌈n_r/w⌉ = 313 (s05-03a) | Số lệnh máy cho một phép toán trên takes | — |
| 2·(4 + 0,1) = 8,2 < 2·(4 + 10·0,1) = 10 ms (s05-03a) | (1) hai bitmap, mỗi bitmap một lần đọc rời; (2) hai danh sách, mỗi danh sách 1 định vị cộng 10 lát truyền | Vì sao 1 khối và 10 khối; kết luận là gì: **không rút ra được (s05-03a)** |
| TRỘN 2m − 1, AND 313, cắt tại 157 (s05-03b) | Ít khớp thì TRỘN rẻ hơn; từ 157 trở lên thì AND rẻ hơn | m đo gì; ca nào; vì sao có "64m < n_r": **không rút ra được (s05-03b)** |
| ⌈10 000/32⌉ = 313 ≪ 9 999 (s05-03b) | (1) số lệnh AND; (2) số phép so tối đa của TRỘN | Điểm takes (m = 5 000) nằm ngoài hình |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách gọn hơn bitmap khi m nhỏ | Vì sao 64; dòng takes thiếu kết luận: **không rút ra được (s05-04)** |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Một lần TRỘN; mỗi danh sách định vị một lần | Không quy ra ms |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn thứ i xử lý tới i phần q của T; cộng lại thành tổng cấp số | Chú thích (1) chỉ nói "D tới (i − 1)T/q". Phần "+ T/q của L[i]" sinh viên phải tự suy |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận trên 10, thực tế 5 phép so, khớp với hình (2 và 3) | 16,5T so với gì: **không rút ra được (s05-06)** |

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 1. s05-00, s05-01: đồng bộ 9 999 | **Một nửa** | s05-01 đã đúng; s05-00 vẫn ghi 10 000, nên hai số nay nằm ở hai trang liền nhau |
| 1. s05-01: bài toán (đầu vào, đầu ra), ứng dụng, câu tính chất | Chưa | Vẫn "Nhắc lại", vẫn chỉ có nhãn góc và nhãn "đúng một bit 1" |
| 2. s05-03b: bảng tính đúng đủ bốn dòng, tính đúng của KHÔNG | Chưa | |
| 2. s05-03b: nhãn m, "xấu nhất", lý do 64m < n_r, mũi tên takes | Chưa trên hình | `mach.md` mô tả "mỗi danh sách", nhưng ảnh chưa có |
| 3. s05-03a: khối 4 KB, phép tính byte, thanh thời gian, câu chốt CPU, B_null, bit đệm, popcount | Chưa | Trang giữ nguyên |
| 4. s05-06: "Trực quan" lên trước công thức, chú thích (1), q = 1 000 và heap, hình bậc thang | Chưa | |
| 5. s05-02: ý tưởng lên trước mã giả | **Đã làm, yếu** | Câu đã lên đầu, nhưng vẫn mang nhãn "Trực quan" chứ không phải "Ý tưởng"; chỉ nói chi phí, không nói vì sao đúng; cụm "khớp ít hay nhiều" cụt |
| 5. s05-02, s05-03: ĐẾM, bit đệm, nhãn "bỏ VÀ E", tiêu đề | Chưa | |
| 6. s05-05: ứng dụng máy tìm kiếm, ba nhánh giữ bất biến | Chưa | |
| 7. s05-04: số 64, "danh sách = vị trí bit 1", TRUY-VẤN-ĐẢO kèm ms, cặp thanh cho takes | Chưa | |
| 8. s05-07: đổi câu hỏi, câu cho chỉ mục đảo, trỏ tới mạch 7 | Chưa | |

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính là phép toán trên bitmap. Hai thuật toán phụ là truy vấn trên chỉ mục đảo và TRỘN-LẦN-LƯỢT.

### Thuật toán chính: phép toán trên bitmap

| Bước | Trang | Trạng thái | Chỗ lệch |
|---|---|---|---|
| Bài toán | s05-01 | **Ngầm** | "Nhắc lại: TRỘN" đứng thay đầu vào, đầu ra. Không nêu hai điều kiện |
| Ví dụ | s05-01 | Có | Finance AND "= 80 000" ra Singh. Ví dụ dùng bảng giảng viên, bài toán dùng takes, giữa hai thứ không có câu nối |
| Ứng dụng thực tế | s05-01 | **Thiếu** | Chỉ có nhãn góc. lec12-s01-10 đã có "phân tích dữ liệu – bitmap – đếm bản ghi thỏa" nhưng trang không nhắc |
| Tính chất (có chứng minh) | s05-01 | **Thiếu** | "Đúng một bit 1" chỉ là nhãn, không có lời. Tính chất "định danh liên tiếp" và "số giá trị" ở lec12-s04-01 không được gọi lại |
| Ý tưởng | s05-02 | **Đã lên trước mã giả, nội dung yếu** | Thiếu ý "cùng cột = cùng bản ghi". Nhãn vẫn là "Trực quan" |
| Mã giả, hàm con, gọi lại | s05-02 | Có, thiếu | KHÔNG gọi lại VÀ là tốt. Thiếu ĐẾM, trong khi ví dụ hỏi "mấy bản ghi" |
| Chạy tay ngay sau mã giả, hiện dần | s05-03 | **Tốt** | 7 lượt bấm, có trước và sau khi xóa |
| Cài đặt | s05-03a | Đúng chỗ, mỏng | Thiếu bit đệm, popcount, cách xóa, B_null. Công thức ms là phần *đánh giá* nhưng đặt ở trang cài đặt |
| Bất biến và cách giữ | s05-03b | **Một nửa** | Thiếu khởi tạo; duy trì chưa có lý do; KHÔNG chưa chứng minh |
| Thời gian: tốt nhất, xấu nhất, trung bình | s05-03b | Có cho AND | Chưa nói KHÔNG tốn 2–3 lượt. Hình chỉ vẽ TRỘN xấu nhất, không có TRỘN tốt nhất (m, theo lec12-s04-05) |
| Bộ nhớ | s05-02 | **Sai chỗ** | Đặt ở trang mã giả, không có ở trang đánh giá |
| Cải tiến | s05-03b → s05-04 | **Có cầu nối, chưa nói ra** | s05-04 không gọi danh sách đảo là cải tiến cho bitmap thưa |
| Bài tập cuối mạch | s05-07 | Có | Đúng chỗ nhưng chỉ phủ bitmap |

Tiêu đề lec12-s05-03b là "Tính đúng", nhưng nửa trang là chi phí. Nên đổi thành "Đánh giá: tính đúng và chi phí".

### Thuật toán phụ 1: truy vấn trên chỉ mục đảo (vòng rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Ý tưởng | Có (s05-04) | Chưa nối với bitmap ("vị trí các bit 1") |
| Mã giả | Một phần (s05-04) | Chỉ có ba lời gọi TRỘN; thiếu bước tra từ và đọc danh sách |
| Độ phức tạp | Một phần (s05-04) | Thiếu q·t_S + Σb_i·t_T, công thức mà lec12-s06-01a và s06-02 dùng như đã học |

### Thuật toán phụ 2: TRỘN-LẦN-LƯỢT (vòng rút gọn, đang được làm kỹ hơn mức rút gọn)

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Bài toán | Có (s05-05) | |
| Ứng dụng | **Thiếu** (s05-05) | "Máy tìm kiếm: 2 trong 3 từ khóa" chỉ có ở lec12-s01-10 |
| Mã giả | Tốt (s05-05) | |
| Ví dụ chạy tay | Tốt (s05-06) | Hai vòng số (1), (2) ở lần trộn với base gần như chồng lên nhau |
| Bất biến | Một phần (s05-05) | Có lý do cho một nhánh trong ba |
| Ý tưởng chi phí và độ phức tạp | **Lệch thứ tự hiện** (s05-06) | "Trực quan" hiện ở lượt bấm 6, *sau* công thức ở lượt bấm 5 |
| Cải tiến | **Thiếu** (s05-06) | Không trỏ tới heap ở mạch 7. q = 32 lại là chỗ heap gần như không hơn (≤ 17T so với 16,5T, lec12-s07-09b) |

---

## Vấn đề còn lại, xếp theo mức nặng

1. **V1 (s05-00 so với s05-01): 10 000 rồi 9 999 trên hai trang liền nhau.** Đây là mâu thuẫn đầu tiên sinh viên gặp trong mạch.
2. **V2 (s05-01): bài toán và ứng dụng không có trên trang.** Phần "Ý đồ" của sinh viên phải dựa vào trang tiêu đề.
3. **V3 (s05-03b): đánh giá chưa đủ.**
   - Bảng bất biến thiếu khởi tạo và lý do duy trì; KHÔNG chưa chứng minh.
   - Trên hình: m chưa định nghĩa, ca xấu nhất không ghi; "64m < n_r" xuất hiện trước khi được định nghĩa.
4. **V4 (s05-04): số 64 không có nguồn, chi phí truy vấn không quy ra ms.** Phần sau (lec12-s06-02) lại dùng q·t_S + Σb_i·t_T như đã dạy.
5. **V5 (s05-03a): "1 khối", "10 khối" không suy ra được, thiếu câu chốt.** Ngoài ra, KHÔNG thiếu bước B_null.
6. **V6 (s05-02, s05-03): thiếu ĐẾM; bit đệm không được nói.**
   - Ví dụ dùng 12 bit, trong khi một từ có 32 bit.
   - Nhãn "bỏ VÀ E: 9" đọc được hai nghĩa.
7. **V7 (s05-06): thứ tự hiện của "Trực quan" và lựa chọn q = 32.** Câu "Trực quan" hiện sau công thức và còn bỏ lửng. q = 32 làm cải tiến bằng heap trông vô ích.
8. **V8 (s05-05): thiếu ứng dụng và ba nhánh giữ bất biến.**
9. **V9 (s05-07): bài tập chỉ phủ bitmap.**

---

## Đề xuất theo trang

### lec12-s05-00
- Sửa thành "TRỘN tốn tới 9 999 phép so". Nên báo tác giả đồng bộ luôn lec12-s04-05b và lec12-s06-04, cả hai đang ghi "tới 10 000".
- Dòng phụ nên kèm lý do, mỗi vế một mũi tên:
  > ít giá trị → hàng bit dày → bitmap · từ khóa hiếm → hàng bit gần toàn 0 → danh sách đảo · ít nhất k trong q

### lec12-s05-01
- **Thay "Nhắc lại" bằng "Bài toán":**
  > Đầu vào: takes, n_r = 10 000; hai điều kiện trên cột ít giá trị, mỗi điều kiện 5 000 định danh. Đầu ra: số bản ghi thỏa (hoặc tập định danh). TRỘN: tới 5 000 + 5 000 − 1 = 9 999 phép so.

  Nên chọn hai điều kiện cụ thể. lec12-s06-04 đã gọi semester, grade là cột ít giá trị.
- **Câu nối sang hình:** "Thu nhỏ: bảng giảng viên, 12 bản ghi (lec12-s01-09)."
- **Ứng dụng, một dòng trỏ tới lec12-s01-10:**
  > Hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị: chỉ đếm bit 1, không đọc bản ghi.
- **Tính chất.** Đổi nhãn "đúng một bit 1" thành câu:
  > Mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính (cột 4: Einstein chỉ ở hàng ≥ 80 000).

  Thêm nửa dòng: "mỗi khoảng giá trị cũng là một 'giá trị'".

### lec12-s05-02
- **Đổi nhãn "Trực quan" thành "Ý tưởng" và viết trọn câu:**
  > Cột j của mọi bitmap là cùng bản ghi j, nên giao, hợp, bù là AND, OR, NOT theo cột. Một lệnh máy làm w cột một lúc, dù khớp ít hay nhiều.
- **Hình nhỏ thay cho công thức X:**
  - hai dải X, Y thẳng cột, mỗi dải chia thành ô "từ 1", "từ 2", …, "từ ⌈n_r/w⌉";
  - một ngoặc đứng nối từ 1 của X với từ 1 của Y, ghi "1 lệnh AND = w bản ghi";
  - từ cuối có phần đuôi xám, ghi "đệm".
- **Thêm hàm con ĐẾM:**
  ```
  ĐẾM(Z)   ▷ số bản ghi thỏa
    trả tổng popcount(Z[t]), t ← 1..⌈nᵣ/w⌉
  ```
- **Thêm chú thích cho dòng B_null:** "▷ rỗng: so với a là 'chưa biết', không trả".
- **Bộ nhớ:** đưa dòng này sang trang đánh giá (s05-03b), và thêm "có B_null: (n_A + 2)·n_r bit".

### lec12-s05-03
- Đổi tiêu đề thành "Ví dụ: hai câu hỏi, ba phép toán".
- Thêm cột phải "ĐẾM": hàng VÀ ghi **3**, hàng KHÔNG ghi **8**. Lời giải viết thành "ĐẾM(VÀ) = 3", "ĐẾM(KHÔNG) = 8".
- Đổi nhãn "bỏ VÀ E: 9" thành "không VÀ E: 9, sai vì đếm cả bản ghi 4".
- **Bit đệm:**
  - đổi nhãn góc thành "12 bit + 20 bit đệm = 1 từ (w = 32)";
  - sau cột 12, vẽ 2–3 ô xám mờ;
  - ở hàng BÙ, các ô đệm bật thành 1; ở hàng KHÔNG, chúng về 0 vì phần đệm của E là 0.

  Như vậy E có hai vai trò, cả hai đều thấy được trên hình.

### lec12-s05-03a
- **Bảng cài đặt bổ sung:**
  - *vị trí:* bit j nằm ở từ ⌈j/w⌉;
  - *từ cuối:* 313·32 = 10 016, tức 16 bit đệm; phần đệm của E bằng 0;
  - *đếm:* popcount từng từ;
  - *xóa bản ghi j:* tắt bit j của E;
  - *KHÔNG:* bù, VÀ E, VÀ bù B_null.
- **Dòng "trên đĩa" ghi giả thiết:**
  > khối 4 KB (giả định) · bitmap 10 000 bit = 1 250 byte → 1 khối · danh sách 5 000 × 8 byte = 40 000 byte → 10 khối

  Dòng này cũng cho sinh viên nguồn của số 64 dùng ở trang sau.
- **Thay công thức bằng hai thanh thời gian cùng tỉ lệ**, kiểu lec12-s04-00b:
  - bitmap: hai đoạn, mỗi đoạn 4 ms định vị (lam) + 0,1 ms truyền (cam), tổng 8,2 ms;
  - danh sách: hai đoạn, mỗi đoạn 4 ms + 10 lát 0,1 ms, tổng 10 ms.
- **Câu chốt:**
  > Đọc đĩa gần nhau (8,2 so với 10 ms); bitmap thắng chủ yếu ở CPU: 313 AND so với 9 999 phép so.

### lec12-s05-03b
- Đổi tiêu đề thành "Đánh giá: tính đúng và chi phí".
- **Bảng đủ dòng:**
  - *khởi tạo:* t = 0, chưa có từ nào;
  - *bất biến:* Z[1..t] = X[1..t] AND Y[1..t];
  - *duy trì:* vòng t chỉ đọc X[t], Y[t] và chỉ ghi Z[t]; bit j chỉ phụ thuộc bit j, vì cùng cột là cùng bản ghi;
  - *KHÔNG:* bit j = 1 ⇔ bản ghi j tồn tại (nhờ E), không rỗng (nhờ bù B_null), và không thỏa X (nhờ bù);
  - *chi phí:* VÀ, HOẶC một lượt; KHÔNG 2–3 lượt ⌈n_r/w⌉;
  - *bộ nhớ:* (n_A + 1)·n_r bit.
- **Sửa hình hòa vốn (sửa trên ảnh, không chỉ trong mô tả):**
  - trục ngang: "m: định danh mỗi danh sách (|L₁| = |L₂| = m)";
  - trục dọc: "số phép (so hoặc AND, coi cùng giá)";
  - đường cam: "TRỘN, xấu nhất: 2m − 1";
  - thêm đường cam đứt "TRỘN, tốt nhất: m", cắt đường AND ở m = 313. Hình khi đó cho cả khoảng tốt nhất–xấu nhất như NT-DSFA-14 yêu cầu;
  - mũi tên ở mép phải: "takes: m = 5 000 → 9 999".
- **Nhãn vùng tô đổi thành:**
  > m ≤ 156: TRỘN rẻ hơn · 2m < n_r/32 ⇔ 64m < n_r: cũng là lúc danh sách gọn hơn bitmap (trang sau)

  Như vậy số 64 có nguồn, và nhãn trở thành cầu nối sang lec12-s05-04.

### lec12-s05-04
- Ngay sau "64m < n_r", ghi "(mỗi định danh 64 bit = 8 byte)". Cuối dòng takes ghi "→ takes: bitmap gọn hơn 32 lần".
- **Thêm cặp thanh cho takes**, cạnh cặp thanh từ hiếm: bitmap 10⁴ bit, danh sách 320 000 bit. Sinh viên thấy được cả hai phía của ngưỡng.
- **Nêu vai trò cải tiến:**
  - thêm hàng nhỏ "bitmap của clean: 1 0 1 0" và mũi tên "chỉ giữ vị trí bit 1" chỉ tới [1, 3];
  - câu chốt: "danh sách đảo = bitmap thưa chỉ ghi vị trí bit 1".
- **Thêm TRUY-VẤN-ĐẢO,** thay cho nhãn lơ lửng "q từ: q lần tra, q định vị":
  ```
  TRUY-VẤN-ĐẢO(x₁..x_q, ⊙)
    với mỗi xᵢ: tra từ điển, đọc L(xᵢ)   ▷ 1 định vị + bᵢ khối
    trả TRỘN(L(x₁), L(x₂), ⊙) …
  ```
  Kèm chi phí q·t_S + Σb_i·t_T; ví dụ q = 2, b_i = 1 cho 8,2 ms. Đây là chỗ dựa cho lec12-s06-02.

### lec12-s05-05
- **Ứng dụng và hai vế, thay dòng "k = q: VÀ, dễ rỗng; k = 1: HOẶC":**
  > Máy tìm kiếm, 3 từ (lec12-s01-10): k = 3 là VÀ, dễ rỗng; k = 1 là HOẶC, trả cả tài liệu chỉ chứa một từ; k = 2 là mức giữa.
- **Cách giữ bất biến, đặt cạnh dòng bất biến:**
  - *khởi tạo:* i = 1, mỗi định danh của L[1] có số lần 1;
  - *bằng nhau:* +1, vì L[i] tăng nghiêm ngặt nên chứa u đúng một lần;
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên;
  - *chỉ ở L:* u không có trong D, tức không có trong L[1..i−1], nên số lần là 1.

### lec12-s05-06
- **Đổi thứ tự hiện:** "Trực quan" ở lượt bấm 5, công thức ở lượt bấm 6. Viết câu cho trọn:
  > D lớn dần; lần i trộn lại mọi thứ đã gom, nên L(x₁) bị đi qua q − 1 lần, và tổng là nửa tam giác.
- **Chú thích (1):**
  > lần i: |D| + |L[i]| ≤ (i − 1)T/q + T/q = iT/q.
- **Hình bậc thang:**
  - q − 1 thanh ngang dài 2T/q, 3T/q, …, T, xếp thành nửa tam giác;
  - với ví dụ: hai thanh dài 4 và 6, phần dùng thật (2 và 3 phép so) tô đậm.
- **Thay "q = 32: ≈ 16,5T" bằng q = 1 000:**
  > q = 1 000: ≈ 500T, trong khi đọc mỗi định danh một lần chỉ cần T. Cải tiến: heap, ≤ 29T (Bài 12.15, mạch 7).

  Con số này khớp với câu mở đầu mạch 7.
- Giãn hai vòng số (1) và (2) ở lần trộn với base, để mỗi đoạn nối chỉ rõ cặp được so.

### lec12-s05-07
- **Câu (a):** "Vì sao E = HOẶC của mọi bitmap giá trị? Dùng tính chất 'đúng một bit 1' ở lec12-s05-01."
- **Câu (b):** "Có giá trị rỗng thì cách (a) bỏ sót bản ghi nào? Sửa bằng B_null."
- **Thêm câu nhanh cho chỉ mục đảo:** "Từ khóa có trong 5 000 của 10⁶ tài liệu: bitmap hay danh sách đảo? Dùng 64m < n_r."
- Thêm dòng trỏ tới Bài tập 12.13 và 12.15 ở mạch 7.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-00, s05-01:** sửa 10 000 thành 9 999; thêm bài toán (hai điều kiện, đầu ra), ứng dụng, câu tính chất. Hai trang này gần như chưa được động tới qua nhiều vòng.
2. **lec12-s05-03b:** bảng đánh giá đủ dòng, kèm tính đúng của KHÔNG; sửa nhãn hình *trên ảnh* (m, xấu nhất, tốt nhất, lý do 64m < n_r, mũi tên takes).
3. **lec12-s05-04:** nguồn của số 64; "danh sách = vị trí bit 1"; TRUY-VẤN-ĐẢO kèm q·t_S + Σb_i·t_T.
4. **lec12-s05-03a:** giả thiết khối 4 KB và các phép tính byte; hai thanh thời gian; câu chốt CPU; B_null, bit đệm, popcount.
5. **lec12-s05-02, s05-03:** viết lại câu ý tưởng; thêm ĐẾM; bit đệm; sửa nhãn "bỏ VÀ E".
6. **lec12-s05-06:** "Trực quan" lên trước công thức; chú thích (1); q = 1 000 và trỏ tới heap; hình bậc thang.
7. **lec12-s05-05:** ứng dụng máy tìm kiếm; đủ ba nhánh giữ bất biến.
8. **lec12-s05-07:** đổi câu hỏi; thêm câu cho chỉ mục đảo; trỏ tới mạch 7.

---

## Chấm điểm

Vòng này chỉ sửa hai chỗ nhỏ:
- s05-01 nay đúng 9 999, nhưng s05-00 ngay trước vẫn ghi 10 000.
- Ý tưởng ở s05-02 đã lên trước mã giả, nhưng câu vẫn mang nhãn "Trực quan", chỉ nói chi phí và còn cụt.

Các hình mạnh vẫn giữ: lưới bit s05-01 và s05-03, hình hòa vốn s05-03b, hai thanh ở s05-04, bảng chấm đếm s05-06. Các chỗ "không rút ra được" trong mục Kể lại gần như còn nguyên. Vì vậy điểm giữ như lần trước:
- **"Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên.** Mục Kể lại còn hổng ở s05-00/s05-01 (số phép so, bài toán, ứng dụng), s05-03b (m, 64), s05-04 (64, ms) và s05-06 (16,5T).
- **"Liên kết ví dụ–toán" chưa thể từ 9 trở lên.** Ý 3 còn hổng ở số 64, kích thước khối, ý nghĩa của m và q = 32.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

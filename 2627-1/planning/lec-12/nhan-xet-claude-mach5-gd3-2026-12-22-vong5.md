# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 9 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-03b, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-gd3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Đã đọc 9 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

**Đã sửa:**
- **Thêm trang mới lec12-s05-03b "Tính đúng: phép toán trên bitmap".** Phần đánh giá (313 ≪ 10 000, 8,2 ms) được chuyển khỏi trang mã giả lec12-s05-02 sang trang này, đặt sau ví dụ chạy tay. Nhờ vậy phần bitmap đi đúng trình tự mã giả → ví dụ → đánh giá. Trang cũng có hai ý mới: "chi phí ⌈n_r/w⌉, mọi trường hợp" và dòng TRỘN "theo dữ liệu" đặt cạnh để so.
- lec12-s05-02 ghi rõ "+1: bitmap tồn tại".

**Chưa sửa:** sáu trang còn lại (s05-00, s05-01, s05-03, s05-04, s05-05, s05-06, s05-07) giống hệt bản trước. Cả hai mục ưu tiên cao nhất vẫn để nguyên:
- ví dụ k = 2 ở lec12-s05-06 không lọc được định danh nào;
- lec12-s05-01 chưa có bài toán, ứng dụng, tính chất.

**Lỗi mới do bản sửa gây ra:**
- Trang lec12-s05-03b tự mâu thuẫn: dòng "TRỘN … tới |L₁| + |L₂| − 1" đứng ngay trên con số "10 000 = TRỘN tối đa".
- Dòng giải thích "mỗi bitmap vừa một khối" bị bỏ, nên số 8,2 ms giờ không có nguồn và không có đối thủ để so.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 9 trang, cộng những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 4, mỗi điều kiện trả về một danh sách định danh đã xếp, và TRỘN tính giao, hợp, hiệu. Trên takes, với hai danh sách 5 000 phần tử, TRỘN tốn tới 10 000 phép so (lec12-s05-00, lec12-s05-01).

Phần này đổi cách lưu một tập: thành một hàng bit, bản ghi j ở cột j. Khi đó giao, hợp, bù làm theo từng từ máy, chỉ tốn 313 phép, dù khớp ít hay nhiều (lec12-s05-02 → lec12-s05-03b). Với từ khóa hiếm thì hàng bit gần như toàn 0, nên ta lưu danh sách vị trí, gọi là chỉ mục đảo, và lại dùng TRỘN (lec12-s05-04). Cuối mạch, TRỘN được mở rộng để tìm tài liệu chứa "ít nhất k trong q" từ khóa (lec12-s05-05, lec12-s05-06).

**Không rút ra được từ trang chiếu:**
- Vì sao "ít giá trị" thì hợp với bitmap (lec12-s05-00). Muốn hiểu, sinh viên phải tự ghép với 64m < n_r ở lec12-s05-04.
- Hai điều kiện trên takes là gì, đầu ra cần là danh sách hay số bản ghi (lec12-s05-01).
- Hệ thật nào dùng bitmap, để làm gì. Trên trang chỉ có nhãn góc "phân tích dữ liệu" (lec12-s05-01).
- Vì sao người ta cần "ít nhất k" (lec12-s05-05).

### 2. Từng phương pháp

**a) Chỉ mục bitmap (lec12-s05-01)**
- *Ý tưởng:* mỗi giá trị có một hàng bit; ô j bật khi bản ghi j còn tồn tại và mang giá trị đó.
- *Cách dựng:* đi qua 12 giảng viên. Ở hàng Finance, ghi 1 tại cột 2 (Wu) và cột 9 (Singh); các ô khác ghi 0.
- *Vì sao giải được:* bản ghi j luôn ở cột j, nên giao hai tập là AND theo từng cột. Finance AND "= 80 000" chỉ bật ô 9, tức Singh, ở khối 3.
- *Khác TRỘN:* TRỘN chỉ lưu định danh khớp; bitmap lưu một bit cho mọi bản ghi.
- **Không rút ra được (lec12-s05-01):**
  - Định nghĩa nói "mỗi giá trị a", nhưng hình lại có hàng "theo khoảng lương".
  - Nhãn "mỗi cột một bit 1" dùng vào việc gì (thật ra là chìa khóa của Bài 12.4).

**b) VÀ, HOẶC (lec12-s05-02, lec12-s05-03b)**
- *Ý tưởng:* cắt hàng bit thành các từ w bit; một lệnh máy xử lý w bản ghi cùng lúc.
- *Từng bước:* AND từ 1 của X với từ 1 của Y và ghi vào Z, rồi tới từ 2, cứ thế tới từ ⌈n_r/w⌉. HOẶC làm y hệt với OR.
- *Vì sao giải được:* số phép chỉ phụ thuộc số từ, không phụ thuộc số bản ghi khớp: "⌈n_r/w⌉, mọi trường hợp". TRỘN thì "theo dữ liệu" (lec12-s05-03b). **Bản sửa giúp kể được ý này.**
- **Không rút ra được:**
  - Khi nào TRỘN lại rẻ hơn bitmap: trang không có điểm hòa vốn (lec12-s05-03b).
  - Từ hàng Z làm sao ra "mấy bản ghi" (phải đếm bit 1): mã giả không có bước này (lec12-s05-02, lec12-s05-03).
  - Vì sao đọc mỗi bitmap chỉ tốn một lần đọc 4,1 ms, và TRỘN tốn bao nhiêu ms để so (lec12-s05-03b).

**c) KHÔNG (lec12-s05-02, lec12-s05-03)**
- *Từng bước:* đảo mọi bit của X, rồi AND với E để bỏ bản ghi đã xóa. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao cần E:* hình ở lec12-s05-03 cho thấy rõ. Ô 4 đã xóa bị "bù thành 1", BÙ(Comp. Sci.) có 9 bit 1; AND với E thì còn 8.
- **Không rút ra được:**
  - Vì sao bản ghi rỗng thì "không trả" (lec12-s05-02).
  - Nhãn "12 bit: 1 từ máy" trong khi w = 32: 20 bit thừa sau BÙ thành 1, xử lý thế nào (lec12-s05-03).
  - Nhãn "bỏ VÀ E: 9" đọc được hai nghĩa (lec12-s05-03).
  - Đã xóa bản ghi 4 nhưng hàng Physics và ≥ 80 000 vẫn có bit 4 = 1, trái với định nghĩa "tồn tại và có A = a" (lec12-s05-01 và lec12-s05-03).

**d) Chỉ mục đảo (lec12-s05-04)**
- *Ý tưởng:* mỗi từ khóa giữ danh sách tăng các tài liệu chứa nó.
- *Từng bước:* tra q từ, mỗi danh sách tốn một lần định vị, rồi TRỘN với ∩, ∪ hoặc ∖.
- *Vì sao giải được:* từ hiếm (10³ trong 10⁶ tài liệu) chỉ cần 64 000 bit thay vì 10⁶ bit.
- **Không rút ra được (lec12-s05-04):**
  - Số 64 từ đâu ra.
  - Dòng takes "320 000 > 10⁴" kết luận điều gì.
  - Một truy vấn tốn bao nhiêu ms.
  - Danh sách đảo liên quan thế nào với bitmap: thật ra nó chỉ là vị trí các bit 1.

**e) TRỘN-ĐẾM và TRỘN-LẦN-LƯỢT (lec12-s05-05, lec12-s05-06)**
- *Ý tưởng:* trộn lần lượt từng danh sách vào một danh sách tích lũy D; mỗi định danh mang theo số danh sách đã chứa nó.
- *Từng bước:*
  1. D lấy danh sách đầu, mỗi định danh số lần 1.
  2. TRỘN-ĐẾM D với danh sách kế: có ở cả hai thì cộng 1; chỉ ở danh sách mới thì số lần 1; chỉ ở D thì giữ nguyên.
  3. Cuối cùng xuất các định danh có số lần ≥ k.
- *Vì sao đúng:* trang có câu bất biến, **nhưng không giải thích ba nhánh giữ bất biến thế nào** (lec12-s05-05).
- **Không rút ra được:**
  - "Ít nhất 2" lọc được gì: trong ví dụ, k = 2 và k = 1 đều xuất cả ba định danh (lec12-s05-06).
  - Câu "L(x₁) nằm trong D suốt q − 1 lần trộn" dẫn tới kết luận gì: thứ tự trộn có quan trọng không, có cách nào tốt hơn không (lec12-s05-06).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| B_a[j] = 1 (s05-01) | Ô j của hàng a bật khi bản ghi j còn tồn tại và có giá trị a | Hàng "theo khoảng" nằm ngoài định nghĩa |
| 5 000 + 5 000 = 10 000 (s05-01) | Số phép so tối đa của TRỘN là tổng hai độ dài | Hai điều kiện nào: **không rút ra được (s05-01)**. Lệch với "−1" ở s05-03b và s05-04 |
| (n_A + 1)·n_r bit (s05-02) | Mỗi giá trị một hàng n_r bit, cộng hàng E | Có B_null thì là +2: **không rút ra được (s05-02)** |
| X = từ 1 … từ ⌈n_r/w⌉ (s05-02) | Cắt hàng bit thành các từ máy | Bit đệm ở từ cuối: **không rút ra được (s05-02, s05-03)** |
| ⌈10 000/32⌉ = 313 ≪ 10 000 (s05-03b) | (1) số lệnh AND, như nhau mọi lúc; (2) số phép so tối đa của TRỘN | (2) trái với dòng "\|L₁\| + \|L₂\| − 1" ngay phía trên; điểm hòa vốn: **không rút ra được (s05-03b)** |
| 2·4,1 = 8,2 ms (s05-03b) | Đọc 2 bitmap, mỗi bitmap một lần đọc rời | Vì sao mỗi bitmap vừa một khối; TRỘN tốn bao nhiêu ms: **không rút ra được (s05-03b)** |
| 64m < n_r; 320 000 > 10⁴; 64 000 < 10⁶ (s05-04) | Danh sách gọn hơn bitmap khi số khớp m nhỏ | Vì sao 64; dòng takes thiếu kết luận: **không rút ra được (s05-04)** |
| ≤ \|L₁\| + \|L₂\| − 1 phép so, 2 lần định vị (s05-04) | Trộn một lần, mỗi danh sách định vị một lần | Không quy ra ms |
| Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q (s05-06) | Lần trộn i: D dài tới (i − 1)T/q, cộng danh sách mới T/q, rồi cộng cấp số | Phần "+T/q của L[i]" sinh viên phải tự suy |
| 4 + 6 = 10 ≥ 2 + 3 = 5; q = 32: ≈ 16,5T (s05-06) | Cận trên 10, đếm thật được 5; với 32 từ thì khoảng 16,5 lần T | Vì sao cận lỏng gấp đôi; 16,5T nhiều hay ít: **không rút ra được (s05-06)** |

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất (trang, mức ưu tiên lần trước) | Trạng thái | Nhận xét |
|---|---|---|
| s05-06: base = [2, 4]; viết rõ (1); nối "Trực quan" với xấu nhất và heap; hình bậc thang (**ưu tiên 1**) | Chưa | Ví dụ k = 2 vẫn không phân biệt được với k = 1 |
| s05-01: bài toán, ứng dụng, tính chất, hình TRỘN cạnh hàng bit (**ưu tiên 2**) | Chưa | |
| s05-05: k = q là VÀ, k = 1 là HOẶC; cách giữ bất biến (ưu tiên 3) | Chưa | lec12-s07-08 đã có đúng câu này; chỉ cần chép sang |
| s05-02: **chuyển phần đánh giá ra sau ví dụ** (ưu tiên 4) | **Đã làm, tốt** | Trình tự mã giả → ví dụ → đánh giá nay đúng |
| s05-02: "+1" | Làm một phần | Đã ghi "+1: bitmap tồn tại"; chưa nói có B_null thì +2 |
| s05-02: hàm con BÙ và ĐẾM; điểm hòa vốn | Chưa | Câu "khớp ít hay nhiều" ở s05-02 nay tách rời khỏi phần kết luận nó dẫn tới ở s05-03b |
| s05-02: X[t] khác B_a[j] | Gần đủ | Có chú thích "▷ từ máy thứ t"; chưa nói rõ khác B_a[j] là bit |
| N4: 10 ms (TRỘN) và 8,2 ms (bitmap) | **Một nửa** | Chỉ có 8,2 ms. Dòng "⌈10 000/(8·4096)⌉ = 1" bị xóa, nên 8,2 ms mất nguồn (xem M2) |
| Trang mới "Cài đặt và đánh giá bitmap" (ưu tiên 5) | **Một phần**, thành lec12-s05-03b | Xem đánh giá chi tiết ngay dưới bảng |
| Chuyển Bài 12.4 lên ngay sau trang đánh giá | Chưa | Vẫn ở lec12-s05-07, sau cả chỉ mục đảo và TRỘN-LẦN-LƯỢT |
| s05-04: số 64, vai cải tiến, TRUY-VẤN-ĐẢO, công thức ms (ưu tiên 6) | Chưa | |
| s05-03: tiêu đề, ĐẾM, N1, N2, bit đệm; s05-07 theo N3 (ưu tiên 7) | Chưa | Tiêu đề vẫn "Ba truy vấn" cho hai câu hỏi |
| s05-00: dòng phụ có lý do | Chưa | |

**Trang mới lec12-s05-03b làm tốt đến đâu:**
- *Tốt:*
  - Đặt đúng chỗ, sau ví dụ chạy tay.
  - Dùng bảng giống lec12-s04-05, nên sinh viên nhận ra ngay đây là trang tính đúng.
  - Dòng "mọi trường hợp" trả lời gọn câu hỏi tốt nhất/xấu nhất/trung bình.
  - Dòng TRỘN "theo dữ liệu" đặt cạnh tạo được phép so sánh.
- *Chưa tốt:*
  1. **Bất biến "t từ đầu của Z đúng" không nói "đúng" là gì.** Trang có "kết thúc" nhưng thiếu "khởi tạo" và "duy trì", trong khi lec12-s04-05 có đủ.
  2. **Phần khó nhất không được chứng minh: tính đúng của KHÔNG.** Cần lý do để bit j = 1 khi và chỉ khi bản ghi j tồn tại, không rỗng và không thỏa X.
  3. **Dòng "cài đặt" chỉ tóm tắt lại thuật toán**, không phải lưu ý cài đặt. Chưa có: vị trí bit j trong từ ⌈j/w⌉, bit đệm, đếm bit 1 (popcount), xóa thì tắt bit ở E.
  4. **Bộ nhớ không có trên trang này** (còn ở s05-02).
  5. Tiêu đề "Tính đúng" không khớp nội dung: trang có cả cài đặt lẫn chi phí.

---

## Đối chiếu trình tự NT-DSFA-14

Phép toán bitmap là thuật toán chính. Truy vấn trên chỉ mục đảo là thuật toán phụ. TRỘN-LẦN-LƯỢT có thể coi là thuật toán phụ, vì cải tiến bằng heap (K-TRONG-Q) đã nằm ở mạch 7; tôi khuyên coi như vậy và chấm theo vòng rút gọn, kèm ghi chú.

### Thuật toán chính: phép toán trên bitmap

| Bước | Trạng thái | Trang | Chỗ lệch |
|---|---|---|---|
| Bài toán | Ngầm | s05-01 | Chỉ có "Nhắc lại: TRỘN"; không có đầu vào, đầu ra |
| Ví dụ | Có | s05-01 | Finance ∧ = 80 000 → Singh |
| Ứng dụng | **Thiếu** | s05-01 | Chỉ có nhãn góc "phân tích dữ liệu" |
| Tính chất (có chứng minh) | **Thiếu** | s05-01 | lec12-s04-01 đã có ba tính chất cần dùng (định danh liên tiếp, số giá trị, phủ định) mà trang không nhắc. "Mỗi cột một bit 1" chỉ là nhãn |
| Ý tưởng | Có | s05-01, s05-02 | "Trực quan" nằm sau mã giả; nên đặt trước |
| Mã giả, hàm con, gọi lại | Có, thiếu | s05-02 | KHÔNG gọi lại VÀ, tốt. Thiếu ĐẾM nên không trả lời được "mấy bản ghi" |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | **Tốt** | s05-03 | 7 lượt bấm |
| Cài đặt | **Rất mỏng** | s05-03b | Chỉ một dòng tóm tắt |
| Bất biến và cách giữ | **Một nửa** | s05-03b | Có bất biến, không có duy trì; KHÔNG chưa được chứng minh |
| Thời gian; tốt nhất, xấu nhất, trung bình | **Có** | s05-03b | "mọi trường hợp" |
| Bộ nhớ | Có, sai chỗ | s05-02 | Nên nhắc lại ở trang đánh giá |
| Cải tiến | **Thiếu vai** | s05-04 | Chỉ mục đảo không được giới thiệu là cải tiến cho bitmap thưa |
| Bài tập | **Sai chỗ** | s05-07 | Bài 12.4 về bitmap lại nằm sau hai thuật toán kia |

### Thuật toán phụ 1: truy vấn trên chỉ mục đảo

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Ý tưởng | Có (s05-04) | Không nối với bitmap |
| Mã giả | Một phần (s05-04) | Chỉ có ba lời gọi TRỘN; không có thủ tục tra từ điển, đọc danh sách |
| Độ phức tạp | Một phần (s05-04) | Thiếu q·t_S + Σb_i·t_T, trong khi bảng tổng kết lec12-s06-02 dùng chính công thức này |

### Thuật toán phụ 2: TRỘN-LẦN-LƯỢT

| Bước | Trạng thái | Chỗ lệch |
|---|---|---|
| Ý tưởng | Chỉ có ở tiêu đề (s05-05) | Thiếu một câu ý tưởng và câu ứng dụng (máy tìm kiếm) |
| Mã giả | Tốt (s05-05) | Hàm con TRỘN-ĐẾM có tên, được gọi lại |
| Ví dụ chạy tay | **Hình tốt, số liệu hỏng** (s05-06) | k = 2 không lọc được gì |
| Bất biến | Một nửa (s05-05) | Không có cách giữ |
| Độ phức tạp | Một phần (s05-06) | Chỉ có trường hợp các danh sách cùng dài; câu "Trực quan" bỏ lửng, không trỏ tới heap (lec12-s07-09) |

---

## Vấn đề mới

- **M1 (lec12-s05-03b): trang tự mâu thuẫn.** Dòng "TRỘN: tới |L₁| + |L₂| − 1" cho 9 999, nhưng ngay dưới, số (2) "TRỘN tối đa" lại là 10 000. Câu hỏi tự kiểm tra ở lec12-s06-04 cũng ghi 9 999.
  - Sửa: dùng 9 999 ở lec12-s05-03b, lec12-s05-01 và lec12-s05-00, hoặc ghi "≈ 10 000" kèm "(9 999)".
- **M2 (lec12-s05-03b): số 8,2 ms mất nguồn và mất đối thủ.**
  - Dòng "1 khối mỗi bitmap" đã bị xóa khỏi s05-02, nên sinh viên không biết vì sao đọc mỗi bitmap chỉ một lần 4,1 ms.
  - Nguy hơn: ở lec12-s04-05, sinh viên đã thấy TRỘN với b₁ = b₂ = 1 cũng tốn đúng 8,2 ms. Họ sẽ kết luận "về I/O, bitmap không hơn TRỘN".
  - Cần dòng so sánh: bitmap 10 000 bit = 1 250 byte, vừa 1 khối, nên 8,2 ms. Danh sách 5 000 định danh × 8 byte = 40 000 byte, khoảng 10 khối 4 KB, nên 2·4 + 20·0,1 = 10 ms.
- **M3 (lec12-s05-01, lec12-s05-03b): trùng số dễ hiểu sai.** Với |L₁| + |L₂| = n_r = 10 000, sinh viên dễ hiểu bitmap thắng vì "n_r/w < n_r". Bài học đúng là: bitmap tỉ lệ với n_r/w, TRỘN tỉ lệ với số khớp. Takes lại là trường hợp có lợi nhất cho bitmap. Cần thêm một ca khớp ít, chẳng hạn 100 + 100: TRỘN 199 < 313, để sinh viên thấy cả hai phía của điểm hòa vốn.
- **M4 (lec12-s05-02): câu "Trực quan. … khớp ít hay nhiều" bị bỏ lửng.** Phần kết luận nó dẫn tới (313, "mọi trường hợp") đã sang trang sau. Nên chuyển câu này sang lec12-s05-03b, đặt cạnh dòng chi phí, hoặc viết hẳn thành ý tưởng trước mã giả.
- **M5 (lec12-s05-03b và lec12-s05-04): độ dài từ không nhất quán.** Trang này dùng w = 32 nhưng s05-04 giả định định danh 64 bit, nên sinh viên sẽ hỏi máy 32 hay 64 bit. Nên ghi "w = 32 (giả định; máy 64 bit: 157 phép)", hoặc giữ 313 vì mạch 6 dùng số này, kèm một dòng giải thích.
- **Đính chính nhận xét lần trước:** TRỘN([2, 9], [9, 12], ∩) chỉ tốn **2** phép so (2 với 9, rồi 9 với 9), không phải 3 như hình đề xuất lần trước; cận trên là 3.

---

## Đề xuất theo trang

### lec12-s05-00
Thay dòng phụ bằng:
> ít giá trị → mỗi bitmap dày bit 1 → bitmap · từ khóa hiếm → bitmap gần toàn 0 → danh sách đảo · ít nhất k trong q

### lec12-s05-01 (sửa trước nhất trong phần bitmap)
1. **Bài toán**, thay cho "Nhắc lại":
   > **Bài toán.** takes, n_r = 10 000: hai điều kiện, mỗi điều kiện ≈ 5 000 định danh. Đầu ra: số bản ghi thỏa (hoặc tập định danh). TRỘN: tới 9 999 phép so.
2. **Ứng dụng**, một dòng nối với lec12-s01-10:
   > Hệ phân tích dữ liệu đếm bản ghi thỏa nhiều điều kiện trên cột ít giá trị: chỉ đếm bit 1, không đọc bản ghi.
3. **Tính chất, nhắc lại từ lec12-s04-01.** Mỗi tính chất ứng với một lựa chọn thiết kế:
   - *định danh liên tiếp* → bản ghi j nằm ở cột j;
   - *ít giá trị* → ít bitmap;
   - *phủ định cần mọi định danh còn tồn tại* → cần E.

   Đổi nhãn "mỗi cột một bit 1" thành câu tính chất:
   > Mỗi bản ghi còn tồn tại có đúng một bit 1 trong các bitmap của một thuộc tính.

   Viền đậm cột 4 ở hai hàng lương để minh họa.
4. Thêm "mỗi khoảng giá trị cũng có thể có một bitmap" ngay trước hàng "theo khoảng lương".
5. **Hình đề xuất, 3 lượt bấm:**
   - *Lượt 1, bên trái:* hai danh sách [2, 9] và [9, 12], vẽ cùng kiểu lec12-s04-03, với 2 vòng tròn phép so: (1) 2 với 9, (2) 9 với 9.
   - *Lượt 2, bên phải:* hai hàng 12 bit như hình hiện có.
   - *Lượt 3:* một khung bao cả 12 cột, ghi "1 phép AND".

   Câu chốt dưới hình: "TRỘN: số phép theo số khớp; AND: số phép theo n_r/w".

### lec12-s05-02
- Đưa câu ý tưởng lên trước mã giả:
  > Ý tưởng. Bit j của mọi bitmap ứng với cùng bản ghi j: một lệnh AND trên từ máy xử lý w bản ghi cùng lúc.
- Thêm hàm con `ĐẾM(Z)`: cộng số bit 1 (popcount) của từng từ. Đây là bước trả lời câu "mấy bản ghi?" ở lec12-s05-03.
- Sửa dòng bộ nhớ: "(n_A + 1)·n_r bit: n_A bitmap giá trị + E; có B_null thì + 2".

### lec12-s05-03
- Đổi tiêu đề thành "Ví dụ: hai câu hỏi, ba phép toán".
- Ghi lời giải dạng "ĐẾM(VÀ) = 3" và "ĐẾM(KHÔNG) = 8".
- Đổi nhãn "bỏ VÀ E: 9" thành "không VÀ E: 9, sai (đếm cả bản ghi 4)".
- Thêm dòng "xóa bản ghi j: tắt bit j ở E và ở bitmap giá trị của nó". Hoặc vẽ mờ hai hàng Physics và ≥ 80 000 trong vùng "sau xóa", với bit 4 = 0.
- **Bit đệm:**
  - sau cột 12, vẽ 3–4 ô xám mờ, ghi "… 20 bit đệm (w = 32)";
  - ở hàng BÙ, các ô đệm thành 1;
  - ở hàng KHÔNG, chúng về 0, vì E có 0 ở phần đệm.

  Như vậy E có hai vai trò nhìn thấy được.

### lec12-s05-03b (sửa ngay, vì lỗi M1 và M2 mới phát sinh)
Nên tách thành hai trang, đúng mẫu mạch 4 (lec12-s04-04 cho cài đặt, lec12-s04-05 cho tính đúng).

**Trang "Cài đặt phép toán bitmap"**, bảng "Điểm | Lưu ý":
- gói bit: bit j ở từ ⌈j/w⌉, vị trí (j − 1) mod w;
- bit đệm: n_r không chia hết cho w thì phần đệm của E luôn bằng 0;
- đếm: popcount từng từ;
- xóa bản ghi j: tắt bit j ở E.

**Trang "Tính đúng và chi phí"**, bảng:
- *khởi tạo:* t = 0, chưa có từ nào;
- *duy trì:* vòng t chỉ đọc X[t], Y[t] và chỉ ghi Z[t]; các bit trong một từ độc lập với nhau;
- *bất biến:* sau t vòng, Z[1..t] = X[1..t] AND Y[1..t], tức t·w bit đầu;
- *KHÔNG:* bit j = 1 ⇔ bản ghi j tồn tại (nhờ E), không rỗng (nhờ bù B_null), không thỏa (nhờ bù X);
- *chi phí:* ⌈n_r/w⌉ phép; tốt nhất = xấu nhất = trung bình; bộ nhớ (n_A + 1)·n_r bit;
- *TRỘN:* từ min(|L₁|, |L₂|) tới |L₁| + |L₂| − 1 phép so.

**Hai hình nhỏ:**
1. *Điểm hòa vốn.*
   - Trục ngang |L₁| + |L₂| từ 0 tới 10 000; trục dọc là số phép.
   - Đường TRỘN chéo lên; đường bitmap nằm ngang ở 313; hai đường cắt nhau ở 314.
   - Hai vùng ghi "TRỘN rẻ hơn" và "bitmap rẻ hơn".
   - Chấm takes ở 9 999; chấm "100 + 100 → 199" ở vùng TRỘN.
2. *Hai thanh ms*, cùng kiểu lec12-s01-08:
   - bitmap: 2 định vị + 2 truyền = 8,2 ms, ghi "10 000 bit = 1 250 byte: 1 khối";
   - TRỘN: 2 định vị + 20 truyền = 10 ms, ghi "5 000 × 8 byte ≈ 10 khối 4 KB (giả định)".

**Bài tập 12.4** đặt ngay sau hai trang này.

### lec12-s05-04
- Ngay sau "64m < n_r", ghi "(mỗi định danh 64 bit)". Cuối dòng takes ghi "→ takes: bitmap gọn hơn".
- **Nêu rõ vai cải tiến:**
  - thêm hàng nhỏ "bitmap của clean: 1 0 1", mũi tên "chỉ giữ vị trí bit 1" chỉ tới [1, 3];
  - câu chốt: "danh sách đảo = bitmap chỉ ghi vị trí các bit 1".
- Thêm thủ tục `TRUY-VẤN-ĐẢO(x₁, x₂, ⊙)` gồm ba bước: tra từ điển, đọc mỗi danh sách liền (1 định vị), rồi TRỘN. Kèm công thức q·t_S + Σb_i·t_T, và ví dụ "2 danh sách, mỗi danh sách 1 khối: 8,2 ms". Công thức này để mạch 6 có chỗ dựa.

### lec12-s05-05
- Thay dòng "k = q: quá ít; k = 1: quá nhiều" bằng (chép từ lec12-s07-08, thêm ứng dụng):
  > Máy tìm kiếm, 3 từ: k = 3 là VÀ, dễ trả rỗng; k = 1 là HOẶC, trả quá nhiều; tài liệu chứa 2 trong 3 từ vẫn đáng trả.
- Đặt **cách giữ bất biến** ngay cạnh dòng bất biến:
  - *khởi tạo:* đúng với i = 1;
  - *bằng nhau:* L[i] tăng nghiêm ngặt nên chứa u đúng một lần, do đó cộng 1;
  - *chỉ ở D:* L[i] không chứa u, nên giữ nguyên;
  - *chỉ ở L:* L[1..i−1] không chứa u, nên số lần là 1.

### lec12-s05-06 (ưu tiên số 1)
- **Đổi base thành [2, 4].** Chạy lại tay:
  - lần trộn với base: so 1–2, 2–2, 3–4, rồi chép 4 với số lần 1; vẫn 3 phép so, T = 6, dòng "10 ≥ 5" giữ nguyên;
  - kết quả: **k = 2 → {1, 2}**; ô 3 và ô 4 mỗi ô một chấm, tô mờ, nhãn "< 2: bỏ"; k = 1 → {1, 2, 3, 4}; k = 3 → ∅.
- Sửa đồng bộ các trang khác:
  - lec12-s05-04: thẻ 3 chỉ còn "clean", thêm thẻ 4 "base", và "data OR base = [1, 2, 4]";
  - lec12-s07-08 và lec12-s07-09b.
- Viết rõ chú thích (1):
  > Lần i so tới |D| + |L[i]| ≤ (i − 1)T/q + T/q = iT/q (cận thô, bỏ −1).
- **Hình bậc thang, một lượt bấm:**
  - q − 1 thanh ngang dài 2T/q, 3T/q, …, T, xếp chồng thành nửa tam giác có diện tích ≈ qT/2;
  - với q = 3, T = 6: hai thanh dài 4 và 6, trong mỗi thanh tô đậm phần thật đã dùng (2 và 3).

  Sinh viên nhìn thấy cả công thức lẫn lý do cận lỏng gấp đôi.
- **Viết nốt câu "Trực quan":**
  > → L(x₁) bị so lại q − 1 lần. Xấu nhất: L[1] dài ≈ T thì ≈ (q − 1)T, với q = 32 là 31T. Tốt nhất: các danh sách trùng nhau, ≈ 2T. Bộ nhớ: D tới T cặp. Cải tiến: heap, O(T log q), Bài 12.15 (lec12-s07-09).

### lec12-s05-07
- Câu (a):
  > Vì sao E = HOẶC của mọi bitmap giá trị? Dùng tính chất "một bit 1 mỗi bản ghi".
- Câu (b):
  > Có giá trị rỗng thì công thức (a) thiếu bản ghi nào; sửa bằng B_null.
- Thêm một câu hỏi nhanh: "từ có trong 5 000 của 10⁶ tài liệu: bitmap hay danh sách?". Thêm dòng trỏ tới 12.13 và 12.15 ở mạch 7.

---

## Thứ tự ưu tiên sửa

1. **lec12-s05-03b:** sửa M1 (9 999) và M2 (10 ms so với 8,2 ms, có nguồn 1 khối); thêm khởi tạo, duy trì, tính đúng của KHÔNG; hình điểm hòa vốn; tách trang cài đặt.
2. **lec12-s05-06:** base = [2, 4], sửa đồng bộ s05-04 và mạch 7; viết rõ (1); viết nốt "Trực quan"; hình bậc thang.
3. **lec12-s05-01:** bài toán, ứng dụng, tính chất nhắc từ lec12-s04-01; hình TRỘN cạnh hàng bit.
4. **lec12-s05-05:** VÀ/HOẶC, máy tìm kiếm; cách giữ bất biến.
5. **lec12-s05-02, lec12-s05-03:** ĐẾM, ý tưởng đưa lên trước mã giả, bit đệm, nhãn N1 và N2, tiêu đề.
6. **lec12-s05-04:** số 64; danh sách = vị trí bit 1; TRUY-VẤN-ĐẢO và công thức ms.
7. **lec12-s05-07:** chuyển lên sau trang đánh giá bitmap; đổi câu hỏi.

---

## Chấm điểm

Trang lec12-s05-03b sửa được trình tự cho thuật toán chính và bổ sung bất biến cùng chi phí "mọi trường hợp". Vì vậy ba tiêu chí Mạch dẫn dắt, Cân bằng trực giác–chứng minh, Từ lý thuyết đến thuật toán tăng nửa điểm. Các tiêu chí khác giữ nguyên, vì:
- các mục ưu tiên 1–3 chưa sửa;
- trang mới thêm mâu thuẫn 9 999/10 000 và làm số 8,2 ms mất nguồn.

"Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên, vì còn nhiều chỗ "không rút ra được" ở lec12-s05-01, lec12-s05-03b và lec12-s05-06. "Liên kết ví dụ–toán" cũng chưa thể từ 9 trở lên, vì ý 3 còn hổng ở số 64, số 8,2 ms và q = 32.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

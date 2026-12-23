# Nhận xét của Claude CLI (thay Codex): mạch 4 "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 13 trang (lec09-s04-00, lec09-s04-01, lec09-s04-02, lec09-s04-03, lec09-s04-04, lec09-s04-05, lec09-s04-06, lec09-s04-07, lec09-s04-08, lec09-s04-09, lec09-s04-10, lec09-s04-11, lec09-s04-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec09-s04-00, lec09-s04-01, lec09-s04-02, lec09-s04-03, lec09-s04-04, lec09-s04-05, lec09-s04-06, lec09-s04-07, lec09-s04-08, lec09-s04-09, lec09-s04-10, lec09-s04-11, lec09-s04-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 4: Đếm bit 1 trong cửa sổ trượt bằng thuật toán DGIM (lec09-s04-00 … lec09-s04-12)

## Tóm tắt

So với mô tả trong `nhan-xet-truoc.md`, bản sửa **gần như giữ nguyên**:

- Một đề xuất đã làm rõ ràng và làm tốt: trang mở đầu nay có số liệu (mục 11).
- Một đề xuất làm được một phần: dòng ký hiệu μ ở lec09-s04-10 (mục 12).
- Mười đề xuất còn lại chưa thấy trên mặt trang.

Vì vậy những chỗ sinh viên không tự kể lại được vẫn còn nguyên:

- Không biết vì sao cỡ thùng gấp đôi và mỗi cỡ có 1–2 thùng.
- Gộp dây chuyền nhiều tầng và xóa thùng hết hạn chưa từng được chạy tay.
- Bất biến chỉ chứng minh quy tắc 4, trong khi định lý hứa giữ cả sáu quy tắc.
- Không có bước cải tiến.
- Lời giải bài tập hiện ngay cùng câu hỏi.

Đọc kỹ lần này, tôi thấy thêm ba chỗ mới:

- Mã giả dùng **một** danh sách, còn trang cài đặt nói **mỗi cỡ một danh sách** (lec09-s04-04 và lec09-s04-07).
- Khung cửa sổ ở lec09-s04-05 không trượt.
- Ví dụ truy vấn (lec09-s04-06) quay về thời điểm r sau khi ví dụ cập nhật đã sang r+1.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 13 trang, cùng những gì đã học ở mạch 1–3.)*

### 1. Ý đồ của phần này

Bài toán đã đặt ở mạch 1 (lec09-s01-11): cho một dòng bit và cửa sổ N bit, với mọi k ≤ N phải trả lời trong k vị trí cuối có bao nhiêu bit 1. Đếm đúng với 10⁹ yêu cầu cuối tốn 125 MB (lec09-s01-05). Trang mở đầu (lec09-s04-00) hứa: DGIM nhớ không quá 2 130 bit và sai không quá một nửa đáp số.

Mạch đi theo thứ tự:

1. Chứng minh đếm đúng bằng thuật toán tất định cần N bit (s04-01).
2. Gom bit 1 vào các thùng, thùng gần nhỏ, thùng xa lớn (s04-02, s04-03).
3. Mã giả cập nhật và truy vấn (s04-04).
4. Chạy tay một lần cập nhật và một lần truy vấn (s04-05, s04-06).
5. Cài đặt (s04-07), giữ quy tắc (s04-08), chi phí (s04-09).
6. Cận sai 50% (s04-10, s04-11), rồi bài tập (s04-12).

Phần ý đồ này kể lại được. Còn hai chỗ phải tự nối:

- "125 MB của cửa sổ" ứng với N = 10⁹: phải nhớ lại lec09-s01-05, vì trang s04-00 không ghi N.
- Ý "sai **chắc chắn** không quá 50%", điểm khác Flajolet–Martin và Count-Min, chỉ lộ ra ở chữ "Tất định" trong định lý ở lec09-s04-10.

### 2. Các phương pháp và thuật toán

**(a) Lập luận cận dưới (lec09-s04-01)**
- *Ý tưởng:* nhớ dưới N bit thì có ít trạng thái hơn số cửa sổ, nên hai cửa sổ khác nhau bị nhớ thành cùng một trạng thái.
- *Từng bước:* 1001 và 0101 cùng trạng thái σ. Thêm một bit 0 vào cả hai, được 0010 và 1010, vẫn cùng trạng thái σ′, nên thuật toán trả cùng một đáp số. Đáp số thật lại lệch nhau 1, nên một trong hai đáp số sai.
- *Khác trước:* cùng kiểu chuồng bồ câu như lec09-s02-02.
- **Không rút ra được từ trang chiếu (lec09-s04-01):**
  - 1001 và 0101 khác nhau ở **hai** vị trí, 3 và 4. Trang chỉ đánh dấu ν = 3 mà không nói đó là vị trí khác nhau *gần hiện tại nhất*.
  - Trong trường hợp tổng quát phải thêm N − ν bit 0. Trang không nói.
  - Vì sao lệch *đúng* 1: bit khác ở vị trí 4 rơi khỏi cửa sổ, còn các bit mới hơn ν thì giống nhau. Mũi tên trong hình chỉ cho thấy bit bị đẩy sang trái.
  - Hai đáp số thật (y₄ = 1 và y₄ = 2) không được ghi.

**(b) Biểu diễn bằng thùng (lec09-s04-02, lec09-s04-03)**
- *Ý tưởng:* không nhớ từng bit 1 mà nhớ nhóm bit 1. Mỗi nhóm ghi cỡ (số bit 1) và mốc phải (vị trí bit 1 mới nhất). Cỡ là lũy thừa của 2 và không giảm khi đi về quá khứ.
- *Vì sao giải được vấn đề:* chỉ cần vài chục thùng. Đoạn hỏi cắt ngang tối đa một thùng, nên chỉ thùng đó gây sai.
- *Khác s04-01:* bỏ vị trí các bit 1 bên trong thùng.
- **Không rút ra được từ trang chiếu:**
  - **Vì sao cỡ phải gấp đôi dần và mỗi cỡ có 1–2 thùng** (lec09-s04-02, lec09-s04-03). Lý do ("phần cộng đủ ít nhất gấp đôi phần đoán") chỉ xuất hiện ở dòng Trực quan của lec09-s04-11, tức sau 9 trang.
  - **N của ví dụ** (lec09-s04-02). Khung có "…" và "+6 bit 1": sáu bit này còn trong cửa sổ không? Thùng (8, r−22) có hợp lệ không?
  - Quy tắc 2 "mọi bit 1 có thùng": có tính cả bit đã rời cửa sổ không?
  - Quy tắc nào được dùng ở đâu (lec09-s04-03). Trang chỉ liệt kê.

**(c) CẬP-NHẬT-DGIM (lec09-s04-04, lec09-s04-05)**
- *Ý tưởng:* mỗi bit 1 thêm một thùng cỡ 1. Cỡ nào có ba thùng thì gộp hai thùng cũ nhất thành một thùng cỡ gấp đôi, và lặp lại lên các cỡ trên.
- *Từng bước:*
  1. Tăng r.
  2. Nếu thùng cũ nhất có mốc rơi ra khỏi cửa sổ thì xóa nó.
  3. Nếu bit là 1 thì thêm thùng (1, r).
  4. Cỡ 1 có ba thùng thì gộp hai thùng cũ nhất, lấy mốc của thùng mới hơn.
  5. Lặp lại với cỡ 2, cỡ 4, … cho đến khi gặp một cỡ có không quá hai thùng.
- *Vì sao gộp hai thùng cũ nhất:* gộp hai thùng mới nhất phá quy tắc 6 (lec09-s04-05).
- **Không rút ra được từ trang chiếu:**
  - Câu "như cộng 1 vào số nhị phân" (lec09-s04-04). Số nhị phân nhớ khi một chữ số lên 2, còn ở đây nhớ khi lên **3**. Trang không có hình nào nối hai điều này.
  - **Gộp nhiều tầng và xóa hết hạn**: ví dụ ở lec09-s04-05 chỉ gộp một tầng và không xóa thùng nào. Hai bước này chỉ có trong mã giả.
  - Khung ở lec09-s04-05 có 26 ô: ô r−24 vẫn nằm trong khung khi đã sang r+1, nên sinh viên không thấy cửa sổ trượt.

**(d) TRUY-VẤN-DGIM (lec09-s04-04, lec09-s04-06)**
- *Ý tưởng:* các thùng nằm trọn trong đoạn hỏi được cộng đủ. Thùng bị vạch k cắt ngang chỉ biết mốc phải, nên đoán nửa cỡ của nó.
- *Từng bước:*
  1. Tìm thùng cũ nhất có mốc trong k vị trí cuối (thùng biên).
  2. Cộng cỡ các thùng mới hơn nó.
  3. Cộng thêm nửa cỡ thùng biên.
- Với k = 10: T = 4, ŷ = 6, y = 5.
- Phần này **kể lại được** hoàn toàn. Hình ghi rõ "ngoài", "1 tới 4 bit", và các ô bên trong thùng biên vẽ nét đứt.

**(e) Tính đúng của cập nhật (lec09-s04-08)**
- *Ý tưởng:* sau khi thêm một thùng, chỉ cỡ đang xét có thể thừa một thùng. Mỗi lượt gộp đẩy chỗ thừa lên cỡ gấp đôi.
- **Không rút ra được từ trang chiếu (lec09-s04-08):**
  - Vì sao các cỡ trên 2^χ vẫn có 1–2 thùng.
  - Vì sao quy tắc 1, 2, 3, 5, 6 được giữ.
  - Bước xóa hết hạn có phá quy tắc nào không.
  - "0–2 thùng" khi khởi tạo ứng với trường hợp nào.

  Tiêu đề hứa "giữ sáu quy tắc" nhưng trang chỉ đếm số thùng mỗi cỡ.

**(f) Cận sai 50% (lec09-s04-10, lec09-s04-11)**
- *Ý tưởng:* sai số chỉ đến từ thùng biên, sai không quá nửa thùng biên. Các thùng mới hơn có đủ mọi cỡ nhỏ hơn, nên đáp số thật ít nhất bằng cỡ thùng biên.
- Phần lớn kể lại được. Còn hai chỗ vướng:
  - Hình ở lec09-s04-10 không ghi cỡ lên các ô thùng mới hơn.
  - Ngoặc "đoán 2^(μ−1)" nằm dưới phần thùng biên ở **ngoài** đoạn hỏi, dễ khiến sinh viên hiểu rằng phần đoán là phần ngoài.

**(g) Cài đặt (lec09-s04-07)**
- **Không rút ra được từ trang chiếu (lec09-s04-07):**
  - Mốc lưu theo modulo N thì so "hết hạn" và "τ ≥ r−k+1" thế nào.
  - "Mỗi cỡ một danh sách" mâu thuẫn với mã giả, nơi chỉ có **một** danh sách ("thêm (1, r) vào cuối danh sách").
  - Vì sao mỗi bước hết hạn tối đa một thùng.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Trạng thái |
|---|---|---|
| ŷₖ = T + \|b*\|/2 (s04-06) | T: tổng cỡ các thùng nằm trọn trong đoạn hỏi. \|b*\|/2: thùng biên có 1 tới \|b*\| bit trong đoạn, không biết bao nhiêu, nên lấy nửa. | Kể được |
| ½yₖ ≤ ŷₖ ≤ 3/2·yₖ (s04-10) | Ước lượng không lệch quá nửa đáp số thật về mỗi phía, chắc chắn. yₖ = 0 thì trả đúng 0. | Kể được |
| yₖ = T + π, ŷₖ = T + 2^(μ−1) (s04-11) | Thật và đoán chỉ khác ở phần thùng biên: π bit thật so với 2^(μ−1) bit đoán. | Kể được |
| T ≥ 2^μ − 1 (s04-11) | Các thùng mới hơn có ít nhất một thùng mỗi cỡ 1, 2, …, 2^(μ−1). | **Một phần.** Trang chỉ ghi "quy tắc 4, 6", còn các ô trong hình ở s04-10 không ghi cỡ. |
| \|ŷ − y\| = \|2^(μ−1) − π\| ≤ 2^(μ−1) ≤ ½y (s04-11) | π nằm giữa 1 và 2^μ, nên sai không quá nửa thùng biên. Thùng biên lại không lớn hơn đáp số thật. | Kể được |
| Bất biến "dưới 2^χ: 1–2; tại 2^χ: 1–3" (s04-08) | χ là cỡ đang gộp; chỉ cỡ này có thể thừa. | **Một phần** (xem 2e) |
| Số thùng ≤ 2(⌊log₂N⌋+1) (s04-09) | Có ⌊log₂N⌋+1 cỡ, mỗi cỡ tối đa 2 thùng. | **Không rút ra được từ trang chiếu (lec09-s04-09):** vì sao cỡ ≤ N |
| Bit mỗi thùng ⌈log₂N⌉ + ⌈log₂(⌊log₂N⌋+1)⌉ (s04-09) | Mốc lưu modulo N; cỡ chỉ lưu số mũ. | Một phần. Cách so sánh mốc sau khi lấy modulo không có trên trang (s04-07). |
| 60·35 + 30 = 2 130 (s04-09) | 60 thùng, mỗi thùng 35 bit, thêm r mod N. | Kể được |
| Gộp khấu hao 1 (s04-09) | Mỗi bit 1 thêm một thùng, mỗi lượt gộp bớt một thùng. | Kể được, nhưng bước cuối "nên tổng số lượt gộp ≤ số bit 1" phải tự suy. |

---

## Đề xuất lần trước: đã thực hiện đến đâu

| # | Đề xuất | Trên mặt trang hiện tại | Đánh giá |
|---|---|---|---|
| 1 | Lý do của quy tắc; ghi N = 25; cột "dùng ở đâu" (s04-02, s04-03) | Không đổi. s04-03 vẫn trống nửa dưới; quy tắc 2 và 4 giữ lời cũ. | Chưa làm |
| 2 | Ví dụ ba bit 1: xóa hết hạn, gộp ba tầng, bảng số thùng mỗi cỡ (s04-05) | Vẫn một bit, gộp một tầng | Chưa làm |
| 3 | Hoàn chỉnh cận dưới (s04-01) | Có mũi tên cho thấy bit bị đẩy ra mép trái. Chưa có "gần nhất", N − ν, hai giá trị y₄, "rơi khỏi cửa sổ". | Chưa làm (chỉ có mũi tên) |
| 4 | Chứng minh đủ sáu quy tắc (s04-08) | Không đổi | Chưa làm |
| 5 | Gộp s04-10 và s04-11; sửa hình; thêm ví dụ ước lượng thiếu | Vẫn hai trang; ngoặc "đoán" vẫn nằm dưới phần ngoài; chỉ có ví dụ ước lượng thừa | Chưa làm |
| 6 | Trang cải tiến ρ thùng mỗi cỡ | Không có | Chưa làm |
| 7 | Mã giả: hàm chính, hàm con của truy vấn, sửa dòng đầu vào (s04-04) | Không đổi | Chưa làm |
| 8 | Đổi bài tập, thêm lượt bấm cho lời giải (s04-12) | Không đổi; `mach.md` không có ⟨bấm⟩ nào | Chưa làm |
| 9 | Cài đặt rõ hơn, có hình (s04-07) | Không đổi | Chưa làm |
| 10 | Chi phí: vì sao cỡ ≤ N, so với 125 MB, ghi rõ tốt nhất/xấu nhất/trung bình (s04-09) | Không đổi | Chưa làm |
| 11 | Trang mở đầu có số liệu (s04-00) | "Không quá 2 130 bit thay cho 125 MB của cửa sổ, sai không quá một nửa đáp số." | **Đã làm, tốt.** Còn thiếu chữ "chắc chắn". Hai đơn vị bit và MB khó so; nên ghi "2 130 bit ≈ 266 byte thay cho 10⁹ bit = 125 MB". |
| 12 | Thống nhất ký hiệu | s04-10 có dòng "Ký hiệu: \|b*\| = 2^μ". Vẫn dùng đủ năm chữ j, χ, μ, ν, π. | Một phần |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Chỗ lệch |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | lec09-s01-11, s01-12, s01-13 | Đúng; ứng dụng chỉ nêu một lần, ở mạch 1 |
| Tính chất của bài toán, có chứng minh | lec09-s04-01 | Đúng chỗ. Chứng minh thiếu bước chọn ν và số bit 0 cần thêm. |
| Ý tưởng | lec09-s04-02, s04-03 | **Thiếu lý do thiết kế**: lý do chỉ có ở lec09-s04-11 (đánh giá), tức nằm sau 9 trang. Sáu quy tắc không gắn với mục đích. |
| Mã giả đầy đủ, hàm con có tên, có lời gọi | lec09-s04-04 | **Lệch:** (1) không có hàm chính `DGIM(x₁, x₂, …; N)` như FLAJOLET-MARTIN (lec09-s02-05) và COUNT-MIN (lec09-s03-13); (2) "tìm thùng biên" và "cộng thùng" chỉ là chú thích, không phải hàm con; (3) k là tham số của truy vấn nhưng nằm trong "Đầu vào" của dòng; (4) mã giả dùng một danh sách, mâu thuẫn với s04-07. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần theo lượt bấm | lec09-s04-05, s04-06 | Đúng vị trí, có lượt bấm. **Lệch nội dung:** chưa chạy XÓA-THÙNG-HẾT-HẠN; GỘP-DÂY-CHUYỀN chỉ một tầng. Ví dụ truy vấn quay về thời điểm r sau khi ví dụ cập nhật đã sang r+1. |
| Cài đặt (điểm lưu ý, không có mã) | lec09-s04-07 | Đúng loại trang. Ba dòng quá cô đọng, một dòng mâu thuẫn với mã giả. |
| Đánh giá: bất biến; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec09-s04-08 … s04-11 | Bất biến chưa đủ. Bảng chi phí không ghi nhãn "tốt nhất / xấu nhất / trung bình". Về sai số, có trường hợp thừa nhất và thiếu nhất (s04-10) nhưng chỉ có ví dụ thừa. s04-10 và s04-11 lặp nhau (cùng câu "đoán sai ≤ 2^(μ−1), còn y ≥ 2^μ"). Hai trang chứng minh hiện hết một lần, không có lượt bấm. |
| **Cải tiến (vòng rút gọn)** | **Không có** | **Lệch lớn nhất, vẫn còn** |
| Bài tập cuối mạch | lec09-s04-12 | Lời giải hiện cùng câu hỏi; không ghi N nên không rõ có thùng nào hết hạn không. Nội dung gần trùng Bài tập 09.12 (lec09-s07-12, s07-13). |

## Trần trang NT-DSFA-16

Phần giảng hiện có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang**, đúng bằng trần. Mạch 4 phải giữ **13 trang**. Phương án:

| Thay đổi | Số trang |
|---|---|
| Gộp lec09-s04-07 (cài đặt) vào lec09-s04-09 thành "Cài đặt và chi phí", như mạch 2 đã làm ở lec09-s02-07 | −1 |
| Gộp lec09-s04-10 và lec09-s04-11 thành một trang có lượt bấm | −1 |
| Thêm trang ví dụ "gộp dây chuyền và hết hạn" ngay sau ví dụ cập nhật | +1 |
| Thêm trang cải tiến "ρ thùng mỗi cỡ" | +1 |
| **Mạch 4 sau sửa** | **13** |

---

## Vấn đề và đề xuất, theo thứ tự ưu tiên

### Ưu tiên 1: những chỗ sinh viên không tự kể lại được

**1. Đưa lý do thiết kế lên trang ý tưởng (lec09-s04-02, lec09-s04-03), không thêm trang**

- **lec09-s04-02:**
  - Ghi "cửa sổ N = 25: vị trí r−24 … r".
  - Thêm một câu: "Truy vấn cắt tối đa một thùng, gọi là thùng biên, và chỉ thùng này gây sai. Muốn sai ≤ nửa đáp số thì thùng biên không được lớn hơn phần cộng đủ, nên các thùng gấp đôi dần về quá khứ."
  - Dưới hình, ghi số thùng mỗi cỡ: cỡ 1 có 2 thùng, cỡ 2 có 1, cỡ 4 có 2, cỡ 8 có 1.
- **lec09-s04-03:**
  - Dùng nửa dưới đang trống để thêm cột **"dùng ở đâu"**:
    - (1) π ≥ 1.
    - (2) T không bỏ sót bit nào.
    - (3) Không đếm đôi.
    - (4) Ít thùng; T ≥ 2^μ − 1.
    - (5) Gộp hai thùng ra đúng cỡ kế tiếp; chỉ có log N cỡ.
    - (6) Cỡ nhỏ nằm phía mới.
  - Sửa lời hai quy tắc: (2) "mọi bit 1 **trong cửa sổ** có thùng"; (4) "mỗi cỡ 1, 2, 4, … tới cỡ lớn nhất có 1 hoặc 2 thùng".

**2. Chạy tay đủ cập nhật: thêm một trang ví dụ sau lec09-s04-05 (bù bằng phương án trần trang)**

*Câu hỏi:* N = 25; bit 1 đến ở r+2, r+3 (tiếp theo trạng thái ở r+1). Ở r+3 có thùng nào bị xóa, và có bao nhiêu tầng gộp?

*Hình:*
- Dải bit có khung cửa sổ 25 ô trượt theo r. Các ô rời khung tô xám.
- Bên phải là **bảng đếm số thùng mỗi cỡ**: bốn cột 1 | 2 | 4 | 8. Chữ số đang bằng 3 tô đỏ, có mũi tên "nhớ" sang cột bên phải.

*Lượt bấm:*

| Bấm | Bước | Bảng đếm cỡ 1/2/4/8 | Các thùng (cũ → mới) |
|---|---|---|---|
| 1 | r+2: không hết hạn; thêm (1, r+2) | 2, 2, 2, 1 | (8,r−22), (4,r−14), (4,r−8), (2,r−4), (2,r−1), (1,r+1), (1,r+2) |
| 2 | r+3: mốc r−22 ≤ (r+3) − 25: **xóa (8, r−22)**, gạch đỏ | 2, 2, 2, 0 | … |
| 3 | Thêm (1, r+3) | **3**, 2, 2, 0 | |
| 4 | Gộp → (2, r+2) | 1, **3**, 2, 0 | |
| 5 | Gộp → (4, r−1) | 1, 1, **3**, 0 | |
| 6 | Gộp → (8, r−8); dừng | 1, 1, 1, 1 | **(8,r−8), (4,r−1), (2,r+2), (1,r+3)** |

*Kiểm tra:* tổng cỡ 15, đúng bằng số bit 1 trong r−21 … r+3 (12 bit cũ và 3 bit mới).

Nên sửa luôn câu dẫn ở lec09-s04-04 để khớp với bảng đếm: "Như đếm nhị phân, nhưng mỗi chữ số được bằng 1 hoặc 2. Khi một chữ số lên 3 thì gộp hai thùng thành một thùng cỡ gấp đôi, tổng không đổi: 3·2^χ = 2^χ + 2^(χ+1)."

Cũng ở lec09-s04-05, cho khung cửa sổ trượt: ở r+1, ô r−24 ra khỏi khung.

**3. Hoàn chỉnh mã giả (lec09-s04-04), không thêm trang**

- Bỏ ba chú thích trùng tên hàm ("▷ xóa thùng hết hạn", "▷ thêm thùng", "▷ gộp dây chuyền").
- Thêm hàm chính: `DGIM(x₁, x₂, …; N)`, gồm "khi xᵣ đến: CẬP-NHẬT-DGIM(xᵣ)" và "khi được hỏi k: trả TRUY-VẤN-DGIM(k)".
- Tách hai hàm con của truy vấn: TÌM-THÙNG-BIÊN(k) và CỘNG-THÙNG(b*).
- Sửa dòng đầu vào thành "dòng bit, N; truy vấn k ≤ N".
- Thống nhất cấu trúc dữ liệu với lec09-s04-07: hoặc viết "danh sách xếp cũ → mới" ở cả hai trang, hoặc nói rõ ở s04-07 rằng "mỗi cỡ một danh sách" là cách cài đặt cùng danh sách đó.

**4. Hoàn chỉnh cận dưới (lec09-s04-01), không thêm trang**

- Ghi ngay trên hình:
  - "ν: vị trí khác nhau **gần hiện tại nhất**".
  - Ở cột vị trí 4: "cũng khác, nhưng sẽ rơi ra".
  - "Thêm N − ν = 1 bit 0".
- Ghi dưới hai cửa sổ cuối: 0010 có y₄ = 1, 1010 có y₄ = 2.
- Thêm một câu: "Các bit mới hơn ν giống nhau, nên y_N lệch đúng 1."

**5. Chứng minh đủ định lý (lec09-s04-08), không thêm trang**

- Dùng lại bảng đếm ở bước r+3 (mục 2), cho χ chạy 0 → 1 → 2 → 3 theo các cột.
- Thêm các dòng:
  - *Khởi tạo:* trước khi thêm, cỡ 1 có 1–2 thùng, hoặc 0 thùng khi danh sách rỗng.
  - *Các cỡ trên 2^χ:* chưa bị đụng tới, nên vẫn 1–2 thùng.
  - *Quy tắc 5, 6:* gộp hai thùng 2^χ cho đúng cỡ 2^(χ+1); gộp hai thùng cũ nhất thì không có thùng lớn đứng gần hơn thùng nhỏ.
  - *Quy tắc 1–3:* thùng mới lấy mốc là một bit 1; hai thùng gộp liền nhau nên không chồng nhau, không bỏ sót.
  - *Xóa hết hạn:* chỉ bỏ thùng cũ nhất, tức thùng lớn nhất, nên các quy tắc 4 và 6 vẫn giữ.

### Ưu tiên 2: trình tự, trần trang, cải tiến

**6. Gộp lec09-s04-10 và lec09-s04-11 thành một trang có lượt bấm (−1 trang)**

- Bấm 0: định lý.
- Bấm 1: hình.
  - Ghi cỡ 2^(μ−1), …, 2, 1 lên các ô thùng mới hơn, kèm chú thích "mỗi cỡ ≥ 1 thùng: quy tắc 4, 6".
  - Đặt ngoặc "đoán 2^(μ−1) = nửa của 2^μ" lên **cả** thùng biên.
  - Đặt ngoặc "π thật, 1 ≤ π ≤ 2^μ" lên phần nằm trong đoạn hỏi.
- Bấm 2: yₖ = T + π, ŷₖ = T + 2^(μ−1).
- Bấm 3: chuỗi bất đẳng thức T + π ≥ 2^μ, rồi |ŷ − y| ≤ 2^(μ−1) ≤ ½y.
- Bấm 4: hai số liệu cho hai phía của cận.
  - Thừa: k = 10 ở thời điểm r, T = 4, π = 1, sai +1.
  - Thiếu: k = 10 ở thời điểm r+3, T = 3, π = 3, sai −1.
- Dòng Trực quan "phần cộng đủ ít nhất gấp đôi phần đoán, trừ một" giữ lại ở đây, và đã được báo trước ở s04-02 (mục 1).

**7. Gộp cài đặt vào chi phí (lec09-s04-07 vào lec09-s04-09, −1 trang)**

Thêm cột "cài đặt" vào bảng chi phí:

| Đại lượng | Cận | N = 10⁹ | Cài đặt |
|---|---|---|---|
| số thùng | 2(⌊log₂N⌋+1) | 60 | Thùng cũ nhất cỡ 2^J có mốc trong cửa sổ. Các thùng mới hơn có đủ cỡ 1, …, 2^(J−1) trong N − 1 ô, nên 2^J − 1 ≤ N − 1. |
| bit mỗi thùng | … | 30 + 5 | Mốc lưu modulo N. Mỗi bước tối đa một mốc rời cửa sổ (các mốc khác nhau, biên lùi 1 ô), nên điều kiện hết hạn là "mốc ≡ r mod N". Tuổi của thùng là (r − mốc) mod N. |
| tốt nhất | O(1) | | Bit 0, hoặc bit 1 không gây gộp |
| xấu nhất | ⌊log₂N⌋+1 lượt gộp | 30 | Khi mọi cỡ đều có 2 thùng |
| trung bình (khấu hao) | 1 lượt gộp | 1 | Mỗi bit 1 thêm một thùng, mỗi lượt gộp bớt một, nên tổng số lượt gộp ≤ số bit 1 |

Thêm một dòng so sánh: "đếm đúng: 10⁹ bit = 125 MB, gấp khoảng 469 nghìn lần".

**8. Trang cải tiến "ρ thùng mỗi cỡ: đổi bộ nhớ lấy độ chính xác" (+1 trang, vòng rút gọn)**

- *Ý tưởng:* mỗi cỡ giữ ρ−1 tới ρ thùng; cỡ lớn nhất giữ 1 tới ρ. Với ρ = 2 ta có lại DGIM gốc.
- *Mã giả:* chỉ sửa hai chỗ.
  - GỘP-DÂY-CHUYỀN: "trong khi có **ρ+1** thùng cỡ 2^χ".
  - TRUY-VẤN: nếu |b*| = 1 thì cộng 1, vì thùng cỡ 1 nằm trọn trong đoạn hỏi.
- *Độ phức tạp:* tối đa ρ(⌊log₂N⌋+1) thùng; gộp khấu hao vẫn 1 lượt mỗi bit 1; truy vấn O(ρ log N).
- *Sai số:* y ≥ (ρ−1)(2^μ − 1) + 1, nên sai tương đối ≤ 1/ρ.
- *Số liệu với N = 10⁹, ρ = 4:* 120 thùng, 120·35 + 30 = 4 230 bit, sai ≤ 25%.

**9. Bài tập (lec09-s04-12)**

Thay bằng bài nối tiếp ví dụ ở mục 2, để luyện cả hết hạn, truy vấn và trường hợp ước lượng thiếu:

- *Câu hỏi:* N = 25; ở thời điểm r+3 các thùng là (8,r−8), (4,r−1), (2,r+2), (1,r+3). Tính ŷ₁₀ và y₁₀, rồi kiểm cận 50%.
- *Lời giải, hiện theo lượt bấm:*
  - Thùng biên là (4, r−1). T = 2 + 1 = 3, nên ŷ₁₀ = 5.
  - y₁₀ = 6, gồm các bit 1 ở r−4, r−2, r−1, r+1, r+2, r+3. Ước lượng thiếu 1.
  - 5 nằm trong [3; 9].

Nếu giữ bài cũ, ít nhất phải đặt lời giải sau lượt bấm và ghi "không thùng nào hết hạn".

### Ưu tiên 3: chỉnh nhỏ

**10.** lec09-s04-06:
- Ghi "tại thời điểm r, trước bit r+1" ở tiêu đề hoặc hình. Cách khác: đặt trang này trước lec09-s04-05, vì nó dùng nguyên trạng thái của s04-02.
- Ghi thêm "π = 1" dưới ô r−8 để nối sang chứng minh.

**11.** lec09-s04-00: "≤ 2 130 bit (≈ 266 byte) thay cho 10⁹ bit = 125 MB, sai **chắc chắn** không quá một nửa đáp số."

**12.** Ký hiệu:
- Dùng j cho mọi số mũ cỡ, kể cả biến χ trong vòng gộp.
- Đổi ν ở lec09-s04-01 thành một chữ La-tinh như i, vì sinh viên đã gặp quá nhiều chữ Hy Lạp.
- Giữ μ và π, kèm dòng ký hiệu như hiện nay.

---

## Chấm điểm

Ý đồ của mạch tăng nhẹ nhờ trang mở đầu có số liệu. Các tiêu chí còn lại giữ nguyên, vì những chỗ không rút ra được từ trang chiếu chưa được sửa.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

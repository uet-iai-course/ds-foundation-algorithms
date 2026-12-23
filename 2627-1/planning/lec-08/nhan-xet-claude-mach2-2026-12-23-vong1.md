# Nhận xét của Claude CLI (thay Codex): mạch 2 "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec08-s02-00, lec08-s02-01, lec08-s02-02, lec08-s02-03, lec08-s02-04, lec08-s02-05, lec08-s02-06, lec08-s02-07, lec08-s02-08, lec08-s02-09, lec08-s02-10, lec08-s02-11, lec08-s02-12).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/2

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec08-s02-00, lec08-s02-01, lec08-s02-02, lec08-s02-03, lec08-s02-04, lec08-s02-05, lec08-s02-06, lec08-s02-07, lec08-s02-08, lec08-s02-09, lec08-s02-10, lec08-s02-11, lec08-s02-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 2, "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa" (lec08-s02-00 … lec08-s02-12)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này. Tôi chỉ đọc mặt trang của 13 ảnh và nhớ những gì mạch 1 đã dạy: An, năm bộ, tỷ lệ lặp 1/2, khóa κ(x), tỷ lệ a/b, "ngoài mẫu vài từ".*

### 1. Ý đồ của phần này

Ta muốn đo tỷ lệ lặp truy vấn của từng người dùng trên một dòng chỉ đọc một lần, và chỉ được giữ khoảng 1/10 dữ liệu. Nếu tung đồng xu cho từng bộ, các cặp "gõ hai lần" bị tách ra, nên mẫu báo 1/29 thay vì 1/2. Mạch này đi từ chỗ chỉ ra lỗi đó (lec08-s02-01, s02-02), sang ý tưởng chỉ quyết định theo khóa (s02-03). Tiếp theo là cách làm bằng bảng nhãn: đúng nhưng tốn bộ nhớ (s02-04). Rồi đến hàm băm có hạt giống, thay được bảng (s02-05). Sau đó là định nghĩa mẫu, mã giả, ví dụ chạy tay, cài đặt, tính đúng và chi phí (s02-06 … s02-11), và cuối cùng là bài tập (s02-12).

Phần này tôi kể lại được. Chỉ có một chỗ hổng: vế trái trong Mệnh đề 08.6 là đại lượng gì thì không rút ra được từ trang chiếu (lec08-s02-02, xem ý 3).

### 2. Các phương pháp và thuật toán

**(a) Lấy mẫu từng bộ (cách ngây thơ), trang s02-01 và s02-02**
- *Ý tưởng:* mỗi bộ đến thì tung đồng xu riêng, giữ với xác suất η.
- *Các bước:* bộ đến, tung đồng xu, ra "giữ" thì ghi vào mẫu, không thì bỏ. Hai lần "đồ thị" của An được tung riêng, nên có thể giữ một lần, bỏ một lần.
- *Vì sao hỏng:* một cặp bị tách trông như truy vấn chỉ gõ một lần, nên tỷ lệ lặp trên mẫu bị kéo xuống.
- *Chỗ hổng:*
  - Trang s02-01 dùng η mà không viết η = 1/10. Tôi phải tự ghép từ câu "xác suất 1/10".
  - Cây chỉ vẽ cặp "đồ thị". Truy vấn "đệ quy" của An không có trên cây, trong khi số hạng (2) "0,1" ở s02-02 lại đến từ nó. Vì sao mẫu số có 0,1 thì không rút ra được từ trang chiếu (lec08-s02-01).

**(b) Bảng nhãn, trang s02-04**
- *Ý tưởng:* gặp người mới thì rút một số từ 0 đến 9 rồi ghi vào bảng. Gặp lại người cũ thì tra bảng, nên mọi bộ của một người có cùng nhãn.
- *Vì sao đúng:* quyết định gắn với người, không gắn với bộ.
- *Vì sao bỏ:* 10⁸ người nhân 16 byte là 1,6·10⁹ byte.
- *Chỗ hổng:*
  - "Vượt bộ nhớ" so với hạn mức nào thì không rút ra được từ trang chiếu (lec08-s02-04). Tôi phải tự nhớ "ngoài mẫu, vài từ" ở s01-11.
  - Vì sao mỗi hàng tốn 16 byte, và 10⁸ người lấy từ đâu, đều không có trên trang.

**(c) Hàm băm h_ω, trang s02-05**
- *Ý tưởng:* chỉ rút một số ω cho cả dòng, rồi tính lại nhãn bằng công thức thay vì lưu bảng.
- *Các bước:* rút ω một lần. Bộ của người u đến thì tính (u + ω) mod 10 ra số thùng. Cùng người thì cùng thùng.
- *Khác bảng:* chỉ lưu một số thay cho 10⁸ hàng.
- *Chỗ hổng:*
  - Vì sao cách này "ngẫu nhiên như bảng" thì trang không nói. Lý do là mỗi hàng của bảng đi qua đủ các thùng 0 đến 9, mỗi thùng đúng một lần. Tôi phải tự nhìn ra (lec08-s02-05).
  - Cột "ω = 3 (bảng nhãn)" trùng đúng bảng s02-04 (An 0, Bình 7, Chi 4), nhưng trang không nói rõ điều đó.
  - Các ô viền đậm (ô có giá trị 0) không có chú thích.
  - Khác biệt quan trọng thì không rút ra được từ trang chiếu (lec08-s02-05). Với bảng, mỗi người rút số riêng. Với h_ω, một ω quyết định nhãn của mọi người cùng lúc, nên nhãn của các người phụ thuộc nhau.

**(d) LẤY-MẪU-THEO-KHÓA (thuật toán chính), trang s02-06 … s02-11**
- *Ý tưởng:* giữ bộ khi và chỉ khi thùng của khóa nhỏ hơn ngưỡng a.
- *Các bước:* lúc đầu mẫu rỗng. Mỗi bộ đến thì lấy khóa (người dùng), tính thùng h(khóa), so với a. Nhỏ hơn thì ghi vào mẫu, không thì bỏ. Khi có truy vấn thì tính trên mẫu.
- *Vì sao giải được:* cùng khóa thì cùng thùng, nên cùng kết quả so. Mỗi người có mặt đủ cả ba bộ hoặc vắng hẳn. Mỗi khóa có mặt với xác suất a/b.
- *Khác (a):* tính ngẫu nhiên nằm ở phép chọn h, không nằm ở từng bộ.
- *Khác (b):* không có bảng.
- *Chỗ hổng:*
  - "Tính trên W" là tính gì để ra tỷ lệ lặp thì không rút ra được từ trang chiếu (lec08-s02-07). Ở trang s02-08, câu "An lặp 1/2" không kiểm được, vì bảng không có cột truy vấn (đồ thị, lọc, đệ quy…).
  - Nếu gộp cả An và Chi trong W₅ thì tôi sẽ tính ra 1/3. Vậy truy vấn trả tỷ lệ của từng người hay tỷ lệ gộp? Trang không nói (lec08-s02-08).
  - Bước rút ω không có trong mã giả. Nó chỉ nằm ở dòng "Đầu vào" (lec08-s02-07).

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| Mệnh đề 08.6 (s02-02) | (1) η²μ₂: những truy vấn gõ hai lần mà giữ được cả hai lần, mẫu thấy là "lặp". (2) ημ₁: truy vấn gõ một lần, được giữ. (3) 2η(1−η)μ₂: cặp chỉ còn một lần, mẫu tưởng là "không lặp". Tử số là phần thấy lặp, mẫu số là mọi truy vấn thấy được. Chia cả tử và mẫu cho η ra dạng gọn, rồi so với μ₂/(μ₁+μ₂). Dòng cuối là chứng minh: bất đẳng thức tương đương với (1−η)(μ₁+2μ₂) > 0, luôn đúng. | Vế trái là "tỷ lệ lặp đo trên mẫu" theo nghĩa nào? Đó là tỷ số của hai kỳ vọng, không phải xác suất cho riêng An. Trang không ghi tên đại lượng, và Mệnh đề không có câu kết luận bằng lời (lec08-s02-02). Trang cũng không nói "μ₁ = μ₂ = 1 chính là An". |
| h_ω(u) = (u+ω) mod 10 (s02-05) | u là mã người, ω là hạt giống rút một lần, kết quả là số thùng. | Vì sao rút ω đều thì mỗi người rơi vào mỗi thùng với xác suất 1/10 (lec08-s02-05). |
| W_r = {xᵢ : i ≤ r, h(κ(xᵢ)) < a} (s02-06) | (1) thùng của khóa. (2) a thùng đầu được giữ, trên tổng b thùng. Mẫu là mọi bộ đã đọc có khóa rơi vào a thùng đầu. | Trang không ghi b = 10. Hình dùng ω = 9, còn ví dụ s02-08 dùng ω = 3. |
| Pr[h(κ) < a] = Σ Pr[h(κ) = c] = a/b (s02-10) | Cộng a thùng được giữ, mỗi thùng 1/b. Bảng ω cho thấy An dưới 3 ở đúng 3 trên 10 cột. | Đủ. |
| E[\|W_r\|] = ar/b (s02-11) | r bộ, mỗi bộ có mặt với a/b, cộng lại. Bảng cho \|W₅\| theo từng ω. | Trang không cho thấy trung bình hàng (2+1+1+4+3+3+4+4+1+2)/10 = 2,5 khớp với công thức. "Không cần độc lập" là độc lập giữa cái gì thì không rút ra được từ trang chiếu (lec08-s02-11). |
| Bài tập (s02-12) | Khóa (người dùng, thời điểm) thì mỗi khóa chỉ có một bộ, nên quay về lấy mẫu từng bộ, ra lại 1/29. | Giả thiết "băm độc lập" khác với họ h_ω vừa học, nơi các khóa phụ thuộc nhau. Trang không nói sự khác biệt này. |

**Tóm lại:** tôi kể được ý đồ và cách thuật toán chạy. Sáu chỗ phải tự suy hoặc phải nhớ từ mạch 1: ý nghĩa vế trái của Mệnh đề 08.6, nguồn của số hạng "đệ quy", vì sao h_ω thay được bảng, cách TRẢ-LỜI tính ra tỷ lệ lặp, khớp trung bình 2,5 với bảng, và nghĩa của "không cần độc lập".

---

## Đối chiếu trình tự tác giả (NT-DSFA-14)

| Bước chuẩn | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-11, s01-12, s01-15 (mạch 1) | Đúng quy tắc: ứng dụng chỉ nêu một lần ở mạch 1, mạch 2 không lặp lại. Nhưng ví dụ 1/29 xuất hiện ở sáu trang: s01-02, s01-12, s02-00, s02-01, s02-02, s02-12. |
| Tính chất của bài toán (có chứng minh) | s02-01, s02-02, s02-03 | Có chứng minh Mệnh đề 08.6. **Lệch:** Mệnh đề không có phát biểu bằng lời. Tính chất "quyết định chỉ nhìn khóa thì mẫu trọn khóa" (s02-03) được khẳng định mà chưa chứng minh; chứng minh chỉ có ở s02-10 qua ý "Trọn khóa". |
| Ý tưởng | s02-03, s02-04, s02-05 | **Lệch:** s02-05 chèn câu hỏi "An được giữ với xác suất nào", vốn là nội dung của bước đánh giá. Lời giải lại nằm ở trang định nghĩa s02-06, rồi bảng đó lặp lại ở s02-10. Mạch 1 thì đặt lời giải trên cùng trang, hiện theo lượt bấm (s01-12). |
| Thuật toán phụ (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | s02-01 (từng bộ), s02-04 (bảng nhãn) | **Lệch:** cả hai đều thiếu mã giả. Lấy mẫu từng bộ còn thiếu độ phức tạp (O(1) mỗi bộ, E\|W\| = ηr chỉ xuất hiện ở tổng kết s06-02). |
| Mã giả đầy đủ, hàm con có tên | s02-07 | Có TRÍCH-KHÓA và SO-NGƯỠNG. **Lệch:** bước rút ω (chọn h) không có trong mã giả. Bước trả lời không có hàm con ("tính trên W"). Mã giả không theo khuôn KHỞI-TẠO / CẬP-NHẬT / TRẢ-LỜI mà s01-08 gọi là "khuôn chung của bài". |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s02-08 | Đúng vị trí, có lượt bấm. **Lệch:** không có hình. Tiêu đề hứa "ba ngưỡng" nhưng a = 1 và a = 8 chỉ hiện chung một dòng chữ ở lượt bấm 6. Không có cột truy vấn để kiểm câu trả lời. |
| Cài đặt (không có mã) | s02-09 | Đúng quy tắc. Nhưng trang chỉ có ba gạch đầu dòng, không có ví dụ nào. |
| Đánh giá: bất biến và cách giữ | s02-10 | Có. Bước quy nạp viết rất gọn. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s02-11 | **Lệch:** chỉ có bộ nhớ trung bình (ar/b) và xấu nhất (r). Thiếu trường hợp tốt nhất. Không có câu nào nói thời gian O(1) mỗi bộ trong mọi trường hợp. |
| Cải tiến | (mạch 3) | Mạch 3 làm phần cải tiến (ngưỡng giảm dần), chấp nhận được. Nhưng cuối s02-11 không có câu nối kiểu "mẫu tăng tuyến tính theo r, vượt kho". |
| Bài tập cuối mạch | s02-12 | Có. **Lệch về nội dung:** bài tập không luyện thuật toán chính. Lời giải và cả số liệu (μ₁ = μ₂ = 10 ra 1/29) đã có sẵn ở s01-02. |

---

## Vấn đề và đề xuất theo trang

**lec08-s02-01: cây lấy mẫu từng bộ**
- Viết rõ "η = 1/10" ở câu đầu trang.
- Thêm nhánh cho "đệ quy": giữ với η = 10/100, thấy một lần, đúng là không lặp. Thêm một dòng mã giả và chi phí của cách từng bộ: "giữ xᵣ nếu số rút từ {0..9} bằng 0; O(1) mỗi bộ; E|W| = ηr". Như vậy thuật toán phụ có đủ vòng rút gọn.
- Thay dòng cuối (đang lặp lại số ở các lá) bằng hình **"100 người như An"**. Hình là một thanh ngang chia 29 ô: 1 ô xanh đậm "cặp giữ đủ: thấy lặp", 10 ô xám "đệ quy được giữ", 18 ô vàng "cặp bị tách: trông không lặp". Chú thích: "Trong 100 người như An, mẫu thấy 29 truy vấn, chỉ 1 truy vấn lặp: 1/29". Hình này giải thích luôn vì sao 1/29 là tỷ số hai kỳ vọng chứ không phải xác suất của riêng An.

**lec08-s02-02: Mệnh đề 08.6**
- Thêm phát biểu bằng lời: "Tỷ lệ lặp đo trên mẫu (kỳ vọng số truy vấn thấy lặp chia kỳ vọng số truy vấn thấy) luôn nhỏ hơn tỷ lệ thật."
- Tô ba underbrace (1), (2), (3) đúng ba màu của thanh 1 : 10 : 18 ở s02-01. Ghi "μ₁ = μ₂ = 1: một người như An" bên cạnh dòng số.
- Ghi nhãn "Chứng minh:" trước dòng tương đương cuối trang. Hiện tại trang không cho biết dòng đó dùng để làm gì.

**lec08-s02-03: chỉ nhìn khóa**
- Trang hiện chỉ có bảng chữ. Hai dòng "người gõ" và "lần gõ lại" mơ hồ.
- Đổi thành bảng ba cột "Câu hỏi | Đơn vị phải đủ bộ | Khóa", ví dụ:
  - "số người gõ mỗi truy vấn | mỗi truy vấn | truy vấn";
  - "số lần một người gõ lại cùng truy vấn | mỗi cặp | (người dùng, truy vấn)".
- Thêm hình: năm bộ của s01-11 tô màu theo người, đi qua một "cổng" chỉ đọc khóa. Ba bộ của An cùng tô xanh, cùng một mũi tên giữ hoặc bỏ. Chú thích: "quyết định là hàm của khóa, không phải của bộ."

**lec08-s02-04: bảng nhãn**
- Thêm hai thanh so sánh: "bảng: 1,6·10⁹ byte" và "cho phép ngoài mẫu: vài từ (s01-11)".
- Giải thích 16 byte (mã người 8 byte cộng nhãn và căn lề) và nguồn của 10⁸ người.
- Thêm hai dòng mã giả: "nếu u chưa có trong T: T[u] ← rút {0..9}; giữ nếu T[u] = 0", kèm "bộ nhớ O(số người)".

**lec08-s02-05: h_ω**
- Sửa đầu bảng bị vỡ ("ω = 3 (bảng nhãn)" đang xuống bốn dòng): thu hẹp cột "Người", chuyển "(bảng nhãn)" thành chú thích dưới bảng.
- Thêm hai câu:
  - "Mỗi hàng đi qua 0 đến 9 đúng một lần, nên rút ω đều thì mỗi người rơi vào mỗi thùng với 1/10, như khi rút riêng."
  - "Khác bảng: một ω quyết định nhãn của mọi người. Cột ω = 3 chính là bảng ở s02-04."
- Chú thích ô viền đậm: "thùng 0, nhãn giữ".
- Lời giải hiện bằng lượt bấm ngay trên trang này, rồi bỏ dòng "Lời giải" ở s02-06.

**lec08-s02-06: định nghĩa W_r**
- Đổi hình sang ω = 3, khớp với h₃ của ví dụ: An ở thùng 0, Chi ở 4, Bình ở 7. Khi đó:
  - a = 1 chỉ giữ An (3 bộ);
  - a = 5 giữ An và Chi (4 bộ);
  - a = 8 giữ cả ba (5 bộ).

  Ba con số này đúng là kết quả ở s02-08, nên sinh viên thấy hình và ví dụ là một.
- Ghi "b = 10" và đánh số "Định nghĩa 08.x" cho nhất quán với 08.1, 08.15, 08.22 ở các mạch khác.

**lec08-s02-07: mã giả**
- Thêm khởi tạo: "ω ← rút đều {0..b−1}; h ← h_ω ▷ chọn hàm băm". Đây là nơi duy nhất có tính ngẫu nhiên, hiện lại không có trong mã giả.
- Thay dòng "tính trên W" bằng hàm con TRẢ-LỜI(W). Với mỗi người trong W: số truy vấn gõ hai lần chia số truy vấn khác nhau. Nói rõ sẽ báo theo từng người hay lấy trung bình trên các người có mặt.
- Ghi chú ánh xạ sang khuôn ba thủ tục của s01-08: KHỞI-TẠO, CẬP-NHẬT (gồm TRÍCH-KHÓA và SO-NGƯỠNG), TRẢ-LỜI.

**lec08-s02-08: ví dụ chạy tay**
- Thêm cột "Truy vấn" (đồ thị, lọc, đệ quy, đồ thị, lọc) để kiểm được "An lặp 1/2".
- Đặt tên cột theo bước của mã giả: TRÍCH-KHÓA, h(κ), SO-NGƯỠNG, W.
- Thêm cột a = 1 và a = 8, hiện ở lượt bấm 6 và 7. Có như vậy tiêu đề "ba ngưỡng" mới đúng.
- Thêm dải mười thùng (h₃) phía trên bảng. Mỗi lượt bấm, một bộ rơi vào thùng của khóa, vạch a = 5 tô xanh phần giữ. Hình và số cùng hiện dần.
- Lượt bấm cuối hiện TRẢ-LỜI cho từng người: An 1/2 (đúng), Chi 0/1.

**lec08-s02-09: cài đặt**
- Minh họa ý "đổi hạt giống giữa tháng" bằng bảng nhỏ, a = 3: ω = 3 cho r ≤ 2, ω = 6 cho r ≥ 3. An ở r = 1 rơi vào thùng 0 nên được giữ. Ở r = 3 và r = 4, An rơi vào thùng 3 nên bị bỏ. W chỉ còn bộ 1, và tỷ lệ lặp của An trên mẫu thành 0. Đây đúng là lỗi của s02-01 quay lại.
- Thêm hai lưu ý:
  - h_ω chỉ để minh họa. Thực tế dùng hàm băm 64 bit có hạt giống và so h(κ) < a·2⁶⁴/b.
  - "Băm cả cặp" nghĩa là ghép hai thành phần có dấu phân cách rồi băm một lần, không băm riêng rồi cộng.
- Giải thích "chung mọi máy": nhiều máy chia nhau dòng, cùng ω thì cùng quyết định cho một khóa, nên mẫu ghép lại vẫn trọn khóa.

**lec08-s02-10: tính đúng**
- Viết bất biến thành "sau khi đọc xᵣ, W = W_r". Thêm bước quy nạp: W_r = W_{r−1} ∪ {xᵣ nếu h(κ(xᵣ)) < a}, đúng là việc bước ghi vào mẫu làm.
- Bảng hàng An nên trỏ lại s02-05 ("hàng An ở s02-05") thay vì lặp lại câu hỏi và lời giải.

**lec08-s02-11: chi phí**
- Thêm dòng tính trung bình hàng: (2+1+1+4+3+3+4+4+1+2)/10 = 25/10 = 2,5.
- Giải thích "không cần độc lập": với h_ω, một ω quyết định cả ba người, tức các khóa phụ thuộc nhau, vậy mà trung bình vẫn đúng ar/b.
- Thêm một dòng: "Thời gian: O(1) mỗi bộ trong mọi trường hợp. Bộ nhớ: tốt nhất 0, trung bình ar/b, xấu nhất r." Sau đó thêm câu nối "cỡ mẫu tăng theo r, vượt kho: mạch 3".
- Câu trực quan "có An: 3–4 bộ" nên nói thẳng ý nghĩa: cỡ mẫu dao động mạnh vì đơn vị lấy mẫu là khóa nặng nhẹ khác nhau.

**lec08-s02-12: bài tập**
- Giữ câu hiện tại làm ý (a), bỏ trùng số với s01-02 bằng cách đổi sang μ₁ = 20, μ₂ = 10, ra 1/49.
- Thêm ý (b) luyện thuật toán chính: với h₃ và a = 3, tính W₅ và tỷ lệ lặp của An; sau đó đổi sang ω = 6 từ r = 3, tính lại. Đáp án: W = {1}, tỷ lệ lặp của An là 0.
- Nêu rõ "băm độc lập giữa các khóa" là giả thiết mạnh hơn họ h_ω.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng gồm mạch 1 đến mạch 6 có 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, tức đã chạm trần. Vì vậy mọi đề xuất trên đều sửa tại chỗ, **không thêm trang**:

- Hình "100 người như An" thay dòng chữ cuối s02-01, vì dòng đó lặp lại số ở các lá cây.
- Hình "cổng khóa" và bảng ba cột thay bảng chữ hiện tại của s02-03.
- Mã giả hai dòng của bảng nhãn đặt vào s02-04. Trang đang còn trống phía dưới.
- Lời giải câu hỏi ω chuyển từ s02-06 về s02-05, hiện theo lượt bấm. Phần trống ở s02-06 dùng cho chú thích b = 10.
- Ví dụ đổi hạt giống đặt vào s02-09. Trang đang chỉ có ba gạch đầu dòng.
- Dải thùng động đặt vào s02-08, phía trên bảng. Cần thu nhỏ dòng chữ ở lượt bấm 6.

Nếu tác giả muốn tách hình "100 người như An" thành một trang riêng, thì phải gộp s02-03 vào s02-04: một trang "Ý tưởng: quyết định theo khóa; cách thứ nhất: bảng nhãn". Bảng thống kê–khóa thu thành một dòng.

## Thứ tự ưu tiên sửa

1. **s02-07 và s02-08:** đưa bước rút ω vào mã giả, định nghĩa TRẢ-LỜI, thêm cột truy vấn. Không có các chỗ này thì sinh viên không tự chạy lại được ví dụ.
2. **s02-01 và s02-02:** thêm nhánh "đệ quy", hình 1 : 10 : 18, phát biểu bằng lời của Mệnh đề 08.6.
3. **s02-05:** câu "mỗi hàng đi qua đủ 10 thùng" và "một ω cho mọi người".
4. **s02-06:** đổi hình sang ω = 3.
5. **s02-11:** trung bình 2,5 khớp bảng, các trường hợp tốt nhất, xấu nhất, trung bình, câu nối sang mạch 3.
6. **s02-12:** thêm ý luyện thuật toán chính.

## Điểm

"Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9, vì mục Kể lại như sinh viên còn sáu chỗ không rút ra được từ trang chiếu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

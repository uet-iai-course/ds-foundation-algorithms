# Nhận xét của Claude CLI (thay Codex): mạch 2 "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec08-s02-00, lec08-s02-01, lec08-s02-02, lec08-s02-03, lec08-s02-04, lec08-s02-05, lec08-s02-06, lec08-s02-07, lec08-s02-08, lec08-s02-09, lec08-s02-10, lec08-s02-11, lec08-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Báo cáo góp ý (bản sau chỉnh sửa): Mạch 2, "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa" (lec08-s02-00 … lec08-s02-12)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này. Tôi chỉ đọc mặt 13 trang và nhớ những gì mạch 1 đã dạy: năm bộ của An, Bình, Chi (s01-11), tỷ lệ lặp 1/2 của An, khuôn KHỞI-TẠO / CẬP-NHẬT / TRẢ-LỜI (s01-08), và ràng buộc "ngoài mẫu, vài từ".*

### 1. Ý đồ của phần này

Ta muốn đo tỷ lệ lặp truy vấn của từng người trên một dòng chỉ đọc một lần, và chỉ giữ khoảng 1/10 dữ liệu. Nếu giữ từng bộ một cách độc lập, cặp "đồ thị" của An bị tách, nên mẫu báo 1/29 thay vì 1/2 (s02-00, s02-01, s02-02). Phần này đi từ lỗi đó sang ý tưởng quyết định theo khóa (s02-03). Cách thứ nhất là bảng nhãn: đúng nhưng tốn 1,6·10⁹ byte (s02-04). Cách thứ hai là hàm băm có một hạt giống ω, thay được bảng (s02-05). Sau đó là định nghĩa, mã giả, chạy tay, cài đặt, tính đúng, chi phí và bài tập (s02-06 … s02-12).

Phần ý đồ tôi kể lại được trọn từ mặt trang. Câu "không phải vài từ" ở s02-04 nay cho tôi biết bảng vượt hạn mức nào.

### 2. Các phương pháp và thuật toán

**(a) Lấy mẫu từng bộ (s02-01, s02-02)**
- *Ý tưởng:* mỗi bộ tung một đồng xu riêng, giữ với xác suất 1/10.
- *Các bước:* bộ đến thì tung đồng xu; ra "giữ" thì ghi vào mẫu, không thì bỏ. Hai lần "đồ thị" của An được tung riêng. Cây cho bốn khả năng: thấy hai lần (1/100), thấy một lần (hai lá, tổng 18/100, trông như không lặp), vắng (81/100). "Đệ quy" gõ một lần, thấy với 1/10.
- *Vì sao hỏng:* cặp bị tách vẫn được đếm như một truy vấn thấy được, nhưng không được đếm là truy vấn lặp. Vì thế tỷ lệ trên mẫu bị kéo xuống.
- *Chỗ còn vướng:*
  - Các nút của cây không ghi là bộ nào (bộ 1 hay bộ 4). Ký hiệu η xuất hiện trên cây mà trang không viết "η = 1/10". Tôi đoán ra được, nên đây chỉ là chỗ vướng nhỏ.
  - Chỗ bước từ ba con số 1/100, 18/100, 1/10 lên con số 1/29 thì **không rút ra được từ trang chiếu (lec08-s02-01)**. Trang không nói 1/29 là tỷ số giữa "số truy vấn thấy lặp" và "số truy vấn thấy được", tính trung bình qua nhiều lần chạy.

**(b) Bảng nhãn (s02-04), thuật toán phụ**
- *Ý tưởng:* người mới thì rút một số trong 0..9 và ghi vào bảng; người cũ thì tra bảng. Nhờ vậy mọi bộ của một người có cùng nhãn.
- *Vì sao đúng:* quyết định gắn với người, không gắn với bộ.
- *Vì sao bỏ:* 10⁸ người, mỗi hàng 16 byte, ra 1,6·10⁹ byte, trong khi chỉ được phép vài từ.
- *Chỗ còn vướng:* 16 byte gồm những gì, và 10⁸ người lấy từ đâu, đều không có trên trang. Chi tiết này không cản việc hiểu.

**(c) Hàm băm h_ω (s02-05)**
- *Ý tưởng:* chỉ rút một số ω cho cả dòng, rồi tính lại nhãn bằng (u + ω) mod 10.
- *Các bước:* rút ω một lần. Bộ của người u đến thì tính thùng. Cùng người thì cùng thùng.
- *Khác bảng:* chỉ lưu một số. Cột "ω = 3 (bảng nhãn)" trùng đúng bảng ở s02-04.
- *Chỗ còn vướng:*
  - Câu "Mỗi hàng: đủ 0–9" là manh mối. Nhưng kết luận "vì thế mỗi người được giữ với 1/10, như khi rút riêng" thì **không rút ra được từ trang chiếu (lec08-s02-05)**: tôi phải tự suy thêm một bước.
  - Các ô viền đậm (ô có giá trị 0) không có chú thích.
  - Cụm "An cùng thùng" khó hiểu: cùng thùng với ai?
  - Một ω quyết định nhãn của mọi người cùng lúc. Trang này không nói điều đó; mãi đến s02-11 mới có chữ "phụ thuộc".

**(d) LẤY-MẪU-THEO-KHÓA (thuật toán chính, s02-06 … s02-11)**
- *Ý tưởng:* giữ bộ khi và chỉ khi thùng của khóa nhỏ hơn ngưỡng a.
- *Các bước:* lúc đầu mẫu rỗng. Mỗi bộ đến thì trích khóa, tính thùng, so với a. Nhỏ hơn thì ghi vào mẫu, không thì bỏ. Khi có truy vấn thì tính tỷ lệ lặp riêng từng người trên mẫu. Ý "riêng từng người" nay đã ghi ở dòng Đầu ra của s02-07.
- *Vì sao giải được:* h cố định, nên cùng khóa thì cùng kết quả so. Vì thế An có đủ ba bộ hoặc vắng hẳn. Mỗi khóa có mặt với xác suất a/b.
- *Khác (a):* tính ngẫu nhiên nằm ở phép chọn h, không nằm ở từng bộ. *Khác (b):* không cần bảng.
- *Chỗ còn vướng:*
  - Câu "An lặp 1/2" ở s02-08 **không kiểm được từ trang chiếu (lec08-s02-08)**: bảng không có cột truy vấn, nên tôi phải lật lại s01-11.
  - Hình ở s02-06 dùng ω = 9, khi đó a = 5 giữ Chi và Bình. Ví dụ ở s02-08 dùng h₃, khi đó a = 5 giữ An và Chi. Cùng một "a = 5" mà ra hai mẫu khác nhau, và trang không giải thích. Tôi bị rối ở đây.
  - Bước rút ω không có trong mã giả; nó chỉ nằm ở dòng "Đầu vào".
  - Các ô viền đứt quanh số 0 ở s02-08 không có chú thích.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời (chỉ từ mặt trang) | Chỗ không rút ra được |
|---|---|---|
| Mệnh đề 08.6 (s02-02) | Đây là số đếm kỳ vọng trên mẫu. (1) η²μ₂: cặp được giữ đủ, mẫu thấy là lặp; số hạng này nằm ở cả tử và mẫu. (2) ημ₁: truy vấn đơn được giữ. (3) 2η(1−η)μ₂: cặp bị tách; số hạng này chỉ nằm ở mẫu số. Chia tử và mẫu cho η thì ra dạng gọn, rồi so với μ₂/(μ₁+μ₂). Dòng số: η = 1/10 cho 0,01/(0,01+0,1+0,18) = 1/29. Dòng cuối là một phép biến đổi tương đương. | Vế trái là "tỷ lệ lặp đo trên mẫu", vế phải là "tỷ lệ thật": trang không gọi tên hai vế. Mệnh đề không có câu kết luận bằng lời. Dòng cuối là chứng minh, nhưng không có nhãn nào báo điều đó. Trang cũng không nói "μ₁ = μ₂ = 1 chính là An" (lec08-s02-02). |
| h_ω(u) = (u+ω) mod 10 (s02-05) | u là mã người, ω là hạt giống rút đều một lần, kết quả là số thùng. | Vì sao rút ω đều thì mỗi người vào mỗi thùng với 1/10. Trang chỉ gợi ý, không nói thẳng (lec08-s02-05). |
| W_r = {xᵢ : i ≤ r, h(κ(xᵢ)) < a} (s02-06) | Mẫu là các bộ đã đọc có thùng của khóa (1) nằm trong a thùng đầu (2), trên tổng b thùng. Tăng a thì chỉ thêm khóa. | Đủ. Riêng b = 10 chỉ thấy qua mười ô của hình. |
| Pr_h[h(κ) < a] = Σ Pr_h[h(κ) = c] = a/b (s02-10) | Cộng a thùng giữ, mỗi thùng 1/b. Hàng An có ba ô dưới 3 trong mười ô, ra 3/10. | Giả thiết "h(κ) đều" được dùng, nhưng trang không trỏ lại lý do "mỗi hàng đủ 0–9" ở s02-05. |
| E_h\|W_r\| = ar/b (s02-11) | r bộ, mỗi bộ có mặt với a/b, cộng lại. 5·5/10 = 2,5, đúng bằng trung bình hàng (2+1+…+2)/10. Xấu nhất là r. | "Phụ thuộc vẫn cộng": vì sao cộng được thì trang không nêu tên lý do (tuyến tính của kỳ vọng) (lec08-s02-11). |
| Bài tập 08.2 (s02-12) | Mỗi bộ có một khóa riêng, nên quay về lấy mẫu từng bộ với η = 0,1, ra 1/29. | Đủ. Nhưng kết quả trùng s02-02, và "băm độc lập" khác họ h_ω vừa học. |

**Tóm lại:** so với bản trước, đã bớt ba chỗ hổng: nguồn của số hạng "đệ quy", hạn mức bộ nhớ của bảng, và việc khớp 2,5 với bảng. Còn năm chỗ phải tự suy:
1. bước từ ba con số 1/100, 18/100, 1/10 lên con số 1/29, cùng tên của hai vế trong Mệnh đề 08.6;
2. vì sao rút ω đều cho mỗi người xác suất 1/10;
3. câu "An lặp 1/2" không kiểm được trên s02-08;
4. ω = 9 ở s02-06 lệch với h₃ ở s02-08;
5. vì sao "phụ thuộc vẫn cộng".

---

## Đề xuất của lần trước đã được thực hiện đến đâu

Tôi đối chiếu bản hiện tại với những gì nhận xét trước mô tả là còn thiếu.

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Nêu nguồn của số hạng "đệ quy" | s02-01 | **Đã làm, một phần** | Thêm dòng "'Đệ quy' gõ một lần: thấy với 1/10". Tốt, nhưng dòng này chỉ là chữ, không nằm trên cây. |
| Thêm ô "An thật: 1/2" | s02-01 | **Đã làm** (mục mới) | Tạo điểm so sánh với 1/29. |
| Ghi rõ η = 1/10 | s02-01 | Chưa | Câu đầu vẫn là "xác suất 1/10", còn cây dùng η. |
| Hình thanh 1 : 10 : 18 ("100 người như An") | s02-01 | Chưa | Đây là chỗ hổng lớn nhất còn lại của phần mở. |
| Phát biểu Mệnh đề 08.6 bằng lời, nhãn "Chứng minh:", ghi "μ₁ = μ₂ = 1 là An" | s02-02 | **Một phần nhỏ** | Thêm cụm "Số đếm kỳ vọng trên mẫu". Vẫn chưa gọi tên hai vế, chưa có nhãn chứng minh. |
| Bảng ba cột và hình "cổng khóa" | s02-03 | Chưa | Trang vẫn chỉ có bảng chữ, hai dòng "người gõ", "lần gõ lại" vẫn mơ hồ. |
| So bảng với "vài từ" | s02-04 | **Đã làm** | Câu "không phải vài từ" ngắn và đúng chỗ. |
| Giải thích 16 byte và 10⁸ người; hai dòng mã giả cho bảng | s02-04 | Chưa | |
| Thêm câu "mỗi hàng đi qua đủ 10 thùng" | s02-05 | **Đã làm, quá gọn** | Câu "Mỗi hàng: đủ 0–9" đúng hướng nhưng chưa nói ra kết luận 1/10. Cụm "An cùng thùng" khó hiểu. |
| Sửa đầu bảng bị vỡ, chú thích ô viền, hiện lời giải ngay trên trang | s02-05 | Chưa | Ô "ω = 3 (bảng nhãn)" vẫn xuống bốn dòng. Lời giải vẫn nằm ở s02-06. |
| Đổi hình sang ω = 3, ghi b = 10, đánh số định nghĩa | s02-06 | Chưa | Lệch giữa s02-06 và s02-08 vẫn còn. |
| Đưa bước rút ω vào mã giả, thêm hàm con TRẢ-LỜI | s02-07 | **Một phần** | Đầu ra nay ghi "tỷ lệ lặp tính riêng từng người". Mã giả vẫn chỉ có "tính trên W" và chưa có bước rút ω. |
| Thêm cột truy vấn, cột a = 1 và a = 8, dải thùng hiện dần | s02-08 | Chưa | Có thêm ô viền đứt quanh h = 0 của An, nhưng không có chú thích. |
| Ví dụ đổi hạt giống, hàm băm 64 bit, nghĩa của "băm cả cặp" | s02-09 | Chưa | Trang vẫn chỉ có ba gạch đầu dòng, hai phần ba trang để trống. |
| Viết bất biến thành "sau khi đọc xᵣ, W = W_r", thêm bước quy nạp | s02-10 | Chưa | |
| Thêm dòng trung bình 2,5 | s02-11 | **Đã làm tốt** | Dòng (2+1+…+2)/10 đặt ngay dưới ar/b. Hàng An ✓ ở ω = 3…7 khớp a/b = 5/10. Đây là liên kết ví dụ–toán tốt nhất của mạch. |
| Đủ ba trường hợp tốt nhất, xấu nhất, trung bình; thời gian O(1) | s02-11 | **Một phần** | Có "xấu nhất r". Chưa có tốt nhất, chưa ghi O(1). |
| Giải thích "không cần độc lập" | s02-11 | **Một phần** | Đổi thành "bộ cùng khóa phụ thuộc vẫn cộng", đúng hơn nhưng chưa nêu lý do. |
| Bài tập luyện thuật toán chính | s02-12 | Chưa | Bài tập vẫn ra 1/29, chỉ nhân μ₁ và μ₂ lên 10 lần. |

**Lưu ý sửa sai cho nhận xét trước:** đề xuất "μ₁ = 20, μ₂ = 10 ra 1/49" bị tính sai. Đúng là 0,1·10 / (20 + 1,9·10) = 1/39.

**Đánh giá chung:** các sửa đổi đều đúng hướng nhưng nhỏ, chủ yếu thêm một dòng chữ. Bốn ưu tiên đầu của lần trước gần như chưa đụng tới: mã giả và chạy tay ở s02-07, s02-08; hình 1 : 10 : 18 ở s02-01; câu kết luận ở s02-05; ω = 3 ở s02-06.

---

## Đối chiếu trình tự tác giả (NT-DSFA-14)

| Bước chuẩn | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-11, s01-12, s01-15 | Đúng quy tắc: ứng dụng chỉ nêu ở mạch 1, mạch 2 không lặp lại. |
| Tính chất của bài toán (có chứng minh) | s02-01, s02-02, s02-03 | Ví dụ đi trước mệnh đề, đúng thứ tự. **Lệch:** dòng chứng minh không có nhãn và Mệnh đề không có kết luận bằng lời (s02-02). Tính chất "quyết định chỉ nhìn khóa thì trọn khóa" chỉ được khẳng định ở s02-03; lý lẽ một dòng của nó nằm ở s02-10, ý 2. |
| Ý tưởng | s02-03 → s02-04 → s02-05 | Đúng tinh thần "lặp lại từ ý tưởng": khóa → bảng → hàm băm. **Lệch:** tiêu đề s02-04 đã báo trước "hàm băm tính lại nhãn" trong khi nội dung nằm ở s02-05. Lời giải câu hỏi của s02-05 lại nằm ở trang định nghĩa s02-06. |
| Thuật toán phụ (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | s02-01 (từng bộ), s02-04 (bảng) | **Lệch:** cả hai đều thiếu mã giả. Cách từng bộ còn thiếu độ phức tạp (O(1) mỗi bộ, E\|W\| = ηr). |
| Mã giả đủ bước, hàm con có tên | s02-07 | Có TRÍCH-KHÓA và SO-NGƯỠNG, đều được mạch 3 gọi lại, tốt. **Lệch:** bước chọn h (rút ω) không có trong mã giả. Bước trả lời không có hàm con. Mã giả không ánh xạ sang khuôn ba thủ tục của s01-08. |
| Ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần | s02-08 | Đúng vị trí, số liệu hiện theo lượt bấm. **Lệch:** không có hình. Tiêu đề "ba ngưỡng" nhưng bảng chỉ có cột a = 5. Không có cột truy vấn. |
| Cài đặt (không có mã) | s02-09 | Đúng quy tắc, nhưng mỏng: không có ví dụ cho ý "đổi hạt giống". |
| Đánh giá: bất biến và cách giữ | s02-10 | Có. Bước quy nạp chỉ ngầm trong ý 1. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s02-11 | **Lệch:** thiếu trường hợp tốt nhất; thời gian không viết dưới dạng O(1). |
| Cải tiến | (mạch 3) | Chấp nhận được, vì s03-01 mở bằng "tỷ lệ cố định làm mẫu vượt kho". Cuối s02-11 nên có một câu nối. |
| Bài tập cuối mạch | s02-12 | Đúng vị trí. **Lệch về nội dung:** không luyện thuật toán chính, và đáp số trùng s02-02. |

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây đều sửa tại chỗ, không thêm trang.

**lec08-s02-01: chỗ hổng ý 1**
- Ghi nhãn nút: gốc là "bộ 1 'đồ thị'", hai nút giữa là "bộ 4 'đồ thị'". Câu đầu trang sửa thành "giữ độc lập, η = 1/10".
- Thay hai dòng chữ cuối trang (đang lặp lại số ở các lá) bằng **thanh 29 ô**:
  - 1 ô xanh đậm: "cặp giữ đủ: thấy lặp";
  - 10 ô xám: "đệ quy được giữ";
  - 18 ô vàng, cùng màu với hai lá "một lần": "cặp bị tách: trông không lặp".
- Chú thích của thanh: "Chạy 100 lần (hay 100 người như An): mẫu thấy trung bình 29 truy vấn, chỉ 1 lặp, ra 1/29, so với 1/2 thật."

Hình này cho thấy 1/29 là tỷ số giữa hai số đếm kỳ vọng, và nối thẳng sang ba underbrace ở s02-02.

**lec08-s02-02**
- Tô (1), (2), (3) đúng ba màu của thanh ở s02-01.
- Ghi chú dưới hai vế: vế trái "tỷ lệ lặp đo trên mẫu", vế phải "tỷ lệ thật".
- Thêm một câu kết luận: "Với mọi η < 1, mẫu luôn báo thấp hơn thật."
- Dòng số ghi rõ "μ₁ = μ₂ = 1: An (đệ quy một lần, đồ thị hai lần)".
- Đặt nhãn "Chứng minh (nhân chéo, các mẫu số dương):" trước dòng cuối.
- Sửa dòng Trực quan thành: "Cặp tách vào mẫu số, không vào tử số."

**lec08-s02-03**
- Thêm một dòng lý lẽ: "Quyết định là hàm của κ(x), nên hai bộ cùng khóa nhận cùng quyết định." Đây là chứng minh của tính chất ngay tại trang nêu tính chất.
- Đổi bảng thành ba cột "Câu hỏi | Đơn vị phải đủ bộ | Khóa":
  - "số người gõ mỗi truy vấn | truy vấn | truy vấn";
  - "số lần một người gõ lại một truy vấn | cặp | (người dùng, truy vấn)".
- Phần trống phía dưới đặt hình năm bộ của s01-11 tô màu theo người, đi qua một "cổng" chỉ đọc khóa. Ba bộ của An có cùng một mũi tên giữ hoặc bỏ.

**lec08-s02-04**
- Thêm hai dòng mã giả cho thuật toán phụ: "nếu u chưa có trong T: T[u] ← rút {0..9}; giữ nếu T[u] = 0", kèm "bộ nhớ O(số người)".
- Ghi "16 byte = mã người 8 byte + nhãn, căn lề".
- Đổi tiêu đề thành "Bảng nhãn đúng nhưng vượt bộ nhớ" và để "hàm băm" cho s02-05.

**lec08-s02-05: chỗ hổng chính về trực quan**
- Sửa đầu bảng:
  - đưa "ω" thành nhãn hàng tiêu đề (ô góc ghi "ω →"), các cột chỉ ghi 0…9;
  - tô nền cột 3 và ghi dưới bảng "cột 3 = bảng nhãn ở s02-04".
- Thay câu "Mỗi hàng: đủ 0–9; một cột: một ω, An cùng thùng" bằng hai câu:
  - "Mỗi cột là một bảng nhãn; rút ω đều tức là rút một trong 10 bảng."
  - "Mỗi hàng có đúng một ô 0 (ô viền), nên mỗi người được giữ với 1/10, như khi rút riêng."
- Hiện lời giải bằng lượt bấm ngay trên trang: tô ba ô 0, 1, 2 của hàng An ở ω = 3, 4, 5, ra 3/10. Sau đó bỏ dòng "Lời giải" ở s02-06.

**lec08-s02-06**
- Đổi hình sang ω = 3: An ở thùng 0, Chi ở 4, Bình ở 7. Khi đó:
  - a = 1 chỉ giữ An (3 bộ);
  - a = 5 giữ An và Chi (4 bộ);
  - a = 8 giữ cả ba (5 bộ).

  Ba con số này khớp đúng dòng cuối của s02-08.
- Ghi "b = 10" và đánh số "Định nghĩa 08.x".

**lec08-s02-07**
- Thêm vào phần khởi tạo dòng "h ← CHỌN-HÀM-BĂM() ▷ rút ω đều, một lần". Đây là nơi duy nhất có tính ngẫu nhiên.
- Thay "tính trên W" bằng "trả TRẢ-LỜI(W)", với TRẢ-LỜI(W) là: "mỗi người u có bộ trong W: số truy vấn của u gõ ≥ 2 lần / số truy vấn phân biệt của u".
- Ghi chú ánh xạ sang khuôn của s01-08: KHỞI-TẠO, CẬP-NHẬT (gồm TRÍCH-KHÓA và SO-NGƯỠNG), TRẢ-LỜI.

**lec08-s02-08**
- Thêm cột "Truy vấn": đồ thị, lọc, đệ quy, đồ thị, lọc.
- Chú thích ô viền đứt: "ba bộ của An: cùng thùng 0".
- Lượt bấm cuối hiện TRẢ-LỜI: An có 1 trong 2 truy vấn phân biệt được gõ lại, ra 1/2 ✓; Chi 0/1.
- Hoặc thêm cột a = 1 và a = 8 (hiện ở lượt bấm 6, 7), hoặc đổi tiêu đề thành "Ví dụ: chạy tay với a = 5".
- Nếu còn chỗ, đặt phía trên bảng một dải mười thùng của h₃ với vạch a = 5. Mỗi lượt bấm, một "thẻ bộ" rơi vào thùng của khóa: thẻ được giữ tô xanh, thẻ bị bỏ tô xám.

**lec08-s02-09** (trang đang trống hai phần ba)
- Thêm bảng nhỏ minh họa "đổi hạt giống giữa tháng", với a = 3:

  | Bộ | Hạt giống | Thùng của An | Kết quả |
  |---|---|---|---|
  | r = 1 | ω = 3 | 0 | giữ |
  | r = 3, r = 4 | ω = 6 | 3 | bỏ |

  Mẫu chỉ còn bộ 1, nên tỷ lệ lặp của An thành 0. Đây đúng là lỗi của s02-01 quay lại.
- Thêm hai lưu ý:
  - h_ω chỉ để minh họa; thực tế dùng hàm băm 64 bit có hạt giống.
  - "Băm cả cặp" nghĩa là ghép các thành phần có dấu phân cách rồi băm một lần.

**lec08-s02-10**
- Viết bất biến thành "sau khi đọc xᵣ, W = W_r", kèm bước quy nạp W_r = W_{r−1} ∪ ({xᵣ} nếu h(κ(xᵣ)) < a).
- Thêm trỏ lại: "h(κ) đều vì hàng của κ đi qua đủ 0..9 khi ω chạy (s02-05)".

**lec08-s02-11**
- Đổi cụm "phụ thuộc vẫn cộng" thành "tuyến tính của kỳ vọng: cộng được dù các bộ phụ thuộc".
- Thêm dòng: "Thời gian O(1) mỗi bộ; bộ nhớ: tốt nhất 0, trung bình ar/b, xấu nhất r."
- Sửa dòng Trực quan thành: "An có mặt ở 5/10 cột = a/b; cỡ mẫu dao động vì khóa nặng (An 3 bộ)."
- Thêm câu nối: "cỡ tăng tuyến tính theo r, nên rồi sẽ vượt kho: mạch 3".

**lec08-s02-12**
- Giữ ý (a) nhưng đổi số liệu: μ₁ = 20, μ₂ = 10, ra **1/39**.
- Thêm ý (b) luyện thuật toán chính: "h_ω, a = 2: lập hàng |W₅| theo ω; kiểm E = ar/b; ω nào cho mẫu rỗng?"
  - Đáp án: |W₅| = 1, 0, 0, 3, 3, 0, 1, 1, 0, 1 theo ω = 0…9.
  - Trung bình 10/10 = 1 = 2·5/10.
  - Mẫu rỗng ở ω = 1, 2, 5, 8. Đây là ví dụ sống cho trường hợp tốt nhất bằng 0.
- Nói rõ "băm độc lập giữa các khóa" là giả thiết khác với họ h_ω.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng có 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, đã chạm trần. Vì vậy mọi đề xuất trên đều đặt vào chỗ trống sẵn có:
- thanh 29 ô thay hai dòng chữ cuối s02-01;
- hình cổng khóa đặt vào phần trống của s02-03;
- hai dòng mã giả bảng nhãn đặt dưới bảng ở s02-04;
- lời giải ω chuyển về s02-05; chỗ trống ở s02-06 dùng cho "b = 10";
- ví dụ đổi hạt giống đặt vào s02-09.

Nếu tác giả muốn tách dải thùng động của s02-08 thành một trang riêng, thì phải **gộp s02-03 vào s02-04** thành một trang "Ý tưởng: quyết định theo khóa; cách thứ nhất: bảng nhãn", trong đó bảng thống kê–khóa thu thành một dòng.

## Thứ tự ưu tiên sửa

1. **s02-05:** câu "mỗi cột là một bảng nhãn; mỗi hàng đúng một ô 0, nên 1/10", sửa đầu bảng, lời giải hiện trên trang.
2. **s02-07, s02-08:** CHỌN-HÀM-BĂM và TRẢ-LỜI trong mã giả; cột truy vấn; chú thích ô viền đứt.
3. **s02-01, s02-02:** thanh 1 : 10 : 18; gọi tên hai vế, câu kết luận và nhãn chứng minh của Mệnh đề 08.6.
4. **s02-06:** đổi hình sang ω = 3.
5. **s02-11, s02-12:** tốt nhất, O(1), tuyến tính của kỳ vọng; bài tập (b) với a = 2.
6. **s02-09, s02-03, s02-04:** ví dụ đổi hạt giống; lý lẽ trọn khóa; mã giả bảng nhãn.

## Điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9, vì mục Kể lại còn chỗ không rút ra được từ trang chiếu ở s02-01, s02-05 và s02-08. "Liên kết ví dụ–toán" chưa đạt 9, vì ý 3 còn vướng ở s02-02 và s02-11. Ba chỗ đã sửa (đệ quy, vài từ, trung bình 2,5) giúp nâng nhẹ một số tiêu chí.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

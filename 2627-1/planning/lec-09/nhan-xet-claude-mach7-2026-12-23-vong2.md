# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 14 trang (lec09-s07-00, lec09-s07-01, lec09-s07-02, lec09-s07-03, lec09-s07-04, lec09-s07-05, lec09-s07-06, lec09-s07-07, lec09-s07-08, lec09-s07-09, lec09-s07-10, lec09-s07-11, lec09-s07-12, lec09-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec09-s07-00, lec09-s07-01, lec09-s07-02, lec09-s07-03, lec09-s07-04, lec09-s07-05, lec09-s07-06, lec09-s07-07, lec09-s07-08, lec09-s07-09, lec09-s07-10, lec09-s07-11, lec09-s07-12, lec09-s07-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý (bản sau chỉnh sửa): mạch 7 «Bài tập trên lớp» (lec09-s07-00 → lec09-s07-13)

Tôi đã đọc 14 ảnh và kiểm lại mọi đáp số trên trang. Các phần đã kiểm gồm: tần suất, F₂ = 21 và F₃ = 51; ΔF₂ và hình 13 → 17; F₂ lớn nhất và nhỏ nhất cho (100, 11) và (15, 4); 27 giá trị băm và đuôi; 9 bộ đếm AMS; hai truy vấn DGIM (3 so với 3, 10 so với 9); chuỗi gộp ở r+2 và cả câu (b). **Tất cả đều đúng.** Bản này đã sửa được phần lớn những chỗ trước đây sinh viên không kể lại được. Còn bốn việc chính: trang chưa có lượt bấm nào, nguồn của trạng thái ở 09.12 chưa rõ, còn thiếu vài bài học rút ra (hàm băm (c), độ dao động của AMS, DGIM đoán thiếu), và các dòng ví dụ của bài chưa được nối với nhau.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 14 trang, cùng những gì mạch 1–6 đã dạy.)*

### 1. Ý đồ của phần này

Đây là buổi luyện tập cuối bài: tự tay chạy lại các thuật toán đã học trên dòng nhỏ, rồi so đáp số với bảo đảm đã chứng minh. Dòng phụ ở lec09-s07-00 cho biết mỗi nhóm bài kiểm một điều: «hai cực của mômen · băm lý tưởng · AMS không chệch · cận 50% của DGIM». Phần này đi từ mômen (tính trực tiếp, rồi tìm cực trị của F₂) sang Flajolet–Martin, AMS, rồi truy vấn và cập nhật DGIM.

Chỗ còn vướng: trang ghi «bốn thuật toán», trong khi mục đầu tiên («hai cực của mômen») không phải thuật toán. Tôi không chắc bốn thuật toán là FM, AMS, truy vấn DGIM, cập nhật DGIM hay là gì khác. Tôi cũng không biết vì sao Count-Min và phần tử phổ biến vắng mặt. Hai điều này *không rút ra được từ trang chiếu (lec09-s07-00)*.

### 2. Từng phương pháp

**(i) Tính mômen trực tiếp và kiểm bằng lưới cặp (s07-01, s07-02)**
- *Ý tưởng:* đếm số lần mỗi phần tử xuất hiện, lũy thừa lên rồi cộng.
- *Các bước:* phần tử 1 xuất hiện 3 lần, ba phần tử còn lại mỗi phần tử 2 lần. Bình phương rồi cộng được 21, lập phương rồi cộng được 51. Để kiểm, vẽ lưới 9×9 các cặp vị trí. Ô được tô khi hai vị trí mang cùng phần tử. Ô tô gom thành một khối 3×3 và ba khối 2×2, tổng diện tích 9 + 4 + 4 + 4 = 21. Đường chéo có 9 ô, ứng với một vị trí đi với chính nó. 12 ô còn lại là cặp hai vị trí khác nhau.
- *Vì sao đúng:* F₂ đếm số cặp vị trí có thứ tự mang cùng phần tử, nên bằng tổng diện tích các khối vuông.
- *Khác trước:* đây là bài khởi động; lưới cặp là cách nhìn mới cho F₂.
- Chỗ vướng:
  - «số bất ngờ (surprise number)» là tên thứ ba của F₂. Mạch 1 gọi nó là «tổng bình phương số lần (mức dồn)». Vì sao gọi là «bất ngờ» thì *không rút ra được (lec09-s07-01)*.
  - Trên lưới, giá trị phần tử (1–4) và số vị trí (1–9) đều là số. Lưới cũng không có tên trục. Lần đầu nhìn, tôi lẫn «2, 4, 8» là phần tử hay vị trí (s07-02).

**(ii) Chuyển một lần xuất hiện để tìm F₂ cực trị (s07-04, s07-05)**
- *Ý tưởng:* chuyển một lần xuất hiện từ phần tử này sang phần tử kia, xem F₂ tăng hay giảm.
- *Các bước:* hình hai hình vuông cho thấy cạnh 3 và 2 thành cạnh 4 và 1 thì diện tích tăng 4 (dồn), làm ngược lại thì giảm 4 (san). Vậy F₂ lớn nhất khi dồn hết phần lặp vào một phần tử, các phần tử khác giữ 1 lần. F₂ nhỏ nhất khi các tần suất lệch nhau tối đa 1.
- *Vì sao đúng:* ở cực đại không còn phép dồn nào làm tăng, ở cực tiểu không còn phép san nào làm giảm.
- *Khác trước:* bài trước tính một dòng cụ thể; bài này xét mọi dòng có cùng r và d.
- Chỗ vướng:
  - Bước «vì ΔF₂ > 0 khi chuyển sang phần tử đông hơn hoặc đông bằng, nên cực đại có tối đa một phần tử lặp» không có trên trang. Tôi phải tự suy từ hình.
  - Trang không nói mỗi phần tử phải giữ ít nhất 1 lần. Tôi chỉ đoán được qua «(2) mỗi phần tử khác 1 lần».
  - «Dòng đều 910, dòng lệch 8 110» thì tôi nhận ra là hai dòng của mạch 1. Nhưng (15, 4) chính là dòng mười lăm phần tử có F₂ = 59. Dòng chín số ở s07-01 có r = 9, d = 4, các tần suất 3, 2, 2, 2, nên đạt đúng cực tiểu. Cả hai điều này *không rút ra được từ trang chiếu (lec09-s07-05)*.

**(iii) Flajolet–Martin dưới ba hàm băm (s07-06, s07-07)**
- *Ý tưởng:* băm từng phần tử, giữ đuôi 0 dài nhất R, báo 2^R.
- *Các bước:* viết h(x) thành 5 bit và gạch các bit 0 cuối. Phần tử lặp (khung nét đứt) cho cùng đuôi. Lấy đuôi dài nhất: (a) R = 0, (b) và (c) R = 4. Có d = 7, khoảng chấp nhận là (1,75; 28). Ước lượng 1 nằm ngoài, 16 nằm trong.
- *Vì sao (a) hỏng:* 2x+1 luôn lẻ nên mọi đuôi bằng 0, báo 1 bất kể dòng.
- *Khác trước:* đây là ước lượng ngẫu nhiên đầu tiên trong mạch, lần đầu so với một khoảng có xác suất.
- Chỗ vướng:
  - Bảng ghi (c) «16, trong» và «mọi đuôi ≥ 2». Vậy hàm (c) tốt hay xấu? Trang không nói. Tôi dễ kết luận (b) và (c) tốt như nhau. Điều này *không rút ra được (lec09-s07-07)*. Thực ra 4x mod 32 luôn báo ít nhất 4, kể cả khi d = 1, giống ví dụ 2x mod 32 ở s02-03.
  - Trang cũng không nói vì sao 3x+7 «đủ tốt». Lý do: 3 lẻ nên hàm hoán vị 32 giá trị.
  - Một lần chạy với một hàm cố định thì không kiểm được một bảo đảm xác suất. Trang không nói điều này.

**(iv) AMS ở mọi vị trí (s07-08, s07-09)**
- *Ý tưởng:* đặt một biến AMS ở mỗi vị trí. Vì vị trí được chọn đều, trung bình 9 ước lượng chính là kỳ vọng.
- *Các bước:* ở mỗi vị trí, đếm số lần phần tử đó còn xuất hiện từ đây về sau, được v. Đổi thành 2v − 1, nhân 9. Cộng các giá trị 2v − 1 được 21 = F₂.
- *Vì sao đúng:* 2v − 1 gồm 1 cặp (i, i) và 2(v − 1) cặp với các lần xuất hiện sau. Gom theo phần tử, 5 + 3 + 1 = 9 và 3 + 1 = 4, đúng các khối của lưới s07-02.
- *Khác trước:* bài này dùng lại dòng của bài mômen, nên có đáp số đúng để so, và nối thẳng về lưới cặp.
- Chỗ vướng: lời giải nhảy từ «trung bình chín ước lượng» sang «Σ(2vᵢ − 1) = 21». Phép tính 189/9 = 21 không có trên trang. Bài học «không biến nào báo 21; ước lượng chạy từ 9 tới 45» cũng không có. Tôi kể lại được thuật toán, nhưng không rút ra được vì sao mạch 3 phải lấy trung bình nhiều biến.

**(v) Truy vấn DGIM (s07-10, s07-11)**
- *Ý tưởng:* cộng đủ các thùng nằm trọn trong đoạn hỏi, còn thùng bị vạch cắt (thùng biên) thì lấy một nửa.
- *Các bước:* kẻ vạch trước k vị trí cuối. Thùng biên là thùng cũ nhất có mốc nằm trong đoạn. Cộng cỡ các thùng mới hơn được T. Báo T + |b*|/2.
  - k = 5: 2 + 1 = 3, đúng bằng 3.
  - k = 15: 8 + 2 = 10, thật là 9, thừa 1.
  - Cả hai đều nằm trong [½y, 3/2·y].
- *Vì sao đúng:* chỉ thùng biên gây sai. Thuật toán đoán nửa thùng, trong khi phần thật π của thùng nằm từ 1 tới cỡ thùng.
- *Khác trước:* cửa sổ trượt thay vì toàn dòng; thuật toán tất định.
- Đoạn này kể lại được đầy đủ. Còn thiếu một trường hợp đoán thiếu: cả hai câu đều có π = 1, nên chỉ thấy đoán thừa.

**(vi) Cập nhật DGIM: thêm thùng, gộp dây chuyền (s07-12, s07-13)**
- *Ý tưởng:* mỗi bit 1 thêm một thùng cỡ 1. Khi một cỡ có ba thùng thì gộp hai thùng cũ nhất, lấy mốc của thùng mới hơn, rồi kiểm tiếp cỡ lớn hơn.
- *Các bước:*
  - r+1: chỉ thêm thùng.
  - r+2: gộp ba lượt, 1+1 → 2, 2+2 → 4, 4+4 → 8, dừng vì cỡ 8 còn hai thùng.
  - r+3: lại chỉ thêm thùng.
  - Câu (b): có sẵn một thùng cỡ 8 cũ hơn, nên gộp thêm một lượt thành thùng cỡ 16.
- *Vì sao đúng:* trang nhắc lại quy tắc gộp hai thùng cũ nhất, kèm tên hàm con THÊM-THÙNG và GỘP-DÂY-CHUYỀN.
- Chỗ vướng:
  - «các thùng sau cập nhật của **Ví dụ 09.11**». Trên mạch 4 không có trang nào mang số «Ví dụ 09.11». Trang ngay trước lại là «**Bài tập** 09.11» (truy vấn, không phải cập nhật). Trạng thái này đến từ đâu (thực ra là kết quả của s04-05, đánh số lại r) *không rút ra được (lec09-s07-12)*.
  - Ở (b), dây chuyền dừng ở cỡ 16 chỉ khi cỡ 16 chưa có hai thùng. Trang không nêu giả thiết này (lec09-s07-12, s07-13).
  - «các thùng từ mốc r − 23» đọc thành «bắt đầu từ» cũng được.

### 3. Công thức chính, kể bằng lời

| Công thức (trang) | Kể lại |
|---|---|
| F_p = Σ f_u^p (s07-01) | Mỗi phần tử góp số lần xuất hiện lũy thừa p; cộng hết. |
| F₂ = 3² + 3·2² = 21; F₃ = 3³ + 3·2³ = 51 (s07-02) | Phần tử 1 góp 3²; ba phần tử còn lại mỗi phần tử 2². Lưới cho thấy mỗi số hạng là diện tích một khối. |
| ΔF₂ = 2(f_u′ − f_u) + 2 (s07-04) | Độ thay đổi khi chuyển một lần từ u sang u′. Hình cho thấy +4 khi dồn sang phần tử đông, −4 khi san ngược. Dấu của nó quyết định nên dồn hay nên san. |
| F₂^max = (r−d+1)² + (d−1) (s07-04) | (1) phần tử đông ôm r − d + 1 lần, góp bình phương; (2) d − 1 phần tử còn lại mỗi phần tử góp 1. |
| F₂^min = Q′(Q+1)² + (d−Q′)Q² (s07-05) | Chia r lần đều cho d phần tử: Q′ phần tử nhận Q + 1 lần, số còn lại nhận Q lần. |
| 2^R ∈ (d/4, 4d) với xác suất ≥ 0,615 (s07-06) | Với băm lý tưởng, 2^R lệch không quá 4 lần với xác suất ít nhất 0,615. Bài dùng nó làm khoảng so. |
| r(2v_I − 1) (s07-08) | Đếm hậu tố v, đổi thành số lẻ 2v − 1, nhân r để bù xác suất chọn 1/r. |
| 2vᵢ − 1 = 1 + 2(vᵢ − 1) (s07-09) | 1 cặp (i, i) cộng 2 cặp có thứ tự cho mỗi lần xuất hiện về sau. Cộng mọi vị trí được đúng số ô tô của lưới. |
| ŷ_k = T + \|b*\|/2; y_k = T + π (s07-10, s07-11) | T là các thùng mới hơn, cộng đủ; \|b*\|/2 là phần đoán; π là phần thật của thùng biên. Sai = \|b*\|/2 − π. |
| [½y_k, 3/2·y_k] (s07-11) | Khoảng mà cận 50% bảo đảm; dùng để kiểm đáp số. |

Ý 3 kể được đầy đủ từ mặt trang. Đây là tiến bộ rõ so với bản trước: lần trước λ = 4, T, b* và ký hiệu (3) đều chưa có nghĩa trên trang.

**Các chỗ «không rút ra được» còn lại, cần sửa trước:**
- s07-00: «bốn thuật toán» là những gì; vì sao vắng Count-Min.
- s07-01: «số bất ngờ».
- s07-05: (15, 4) và (9, 4) là các dòng đã gặp.
- s07-07: hàm (c) tốt hay xấu.
- s07-09: bài học về độ dao động.
- s07-12: «Ví dụ 09.11», giả thiết về cỡ 16.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước (trang) | Trạng thái | Đánh giá |
|---|---|---|
| s07-00: nêu bảo đảm mà mỗi bài kiểm | **Đã làm một phần.** Có dòng «hai cực của mômen · băm lý tưởng · AMS không chệch · cận 50% của DGIM» | Tốt, ngắn. Còn «bốn thuật toán» lệch với dòng phụ; chưa ghi dữ liệu dùng chung (dòng chín số cho 09.7 và 09.9; cửa sổ 25 bit cho 09.11 và 09.12); chưa trỏ Count-Min về s03-17, s05-07 |
| s07-01: bỏ hoặc chú thích «số bất ngờ»; dải 9 ô tô màu | **Chưa làm** | Chỉ thêm tiếng Anh, không giải nghĩa |
| s07-02: lưới 9×9 thay «9 + 6 + 3·2» | **Đã làm, tốt** | Đây là chỉnh sửa giá trị nhất của bản này: khối, đường chéo, chú thích 9 ô và 12 ô, «9+4+4+4 = 21 = F₂». Còn thiếu tên trục «vị trí i / vị trí i′». Ô mẫu cho «i ≠ i′» mang màu cam của phần tử 1, trong khi ô ngoài chéo có bốn màu |
| s07-04: hình hai hình vuông, dồn và san | **Đã làm, tốt** | 3, 2 → 4, 1, +4 và −4, khớp công thức. Chưa có chú thích «mỗi phần tử giữ ≥ 1 lần» |
| s07-05: nối (100, 11) với s01-09; thêm (15, 4) → 59 và hàng (9, 4) | **Một phần** | «dòng đều 910, dòng lệch 8 110: hai cực» đã nối được với hình mạch 1. Chưa có 59, chưa có hàng (9, 4). Đây là cơ hội nối hai dòng ví dụ chạy xuyên bài, đang bị bỏ phí |
| s07-06: nhắc lại định lý λ = 4, 0,615 | **Đã làm, tốt** | — |
| s07-07: chú giải ký hiệu; bảng kết luận trong hay ngoài; bài học về (c) | **Phần lớn đã làm** | Có chú giải «Ô: băm · đuôi; gạch: bit đuôi; nét đứt: lặp», có bảng Hàm / R / 2^R / Vì sao, ghi «ngoài, trong». Còn thiếu bài học «(c) trong nhưng là hàm xấu» và lý do (b) đủ tốt. Cột «Vì sao» của (b) chỉ cho biết phần tử nào đạt R (3·3+7 = 16), chưa nói vì sao hàm tốt |
| s07-09: tô màu theo phần tử, biểu đồ chấm 9 ước lượng | **Một phần** | Thêm phân tích 2v − 1 = 1 + 2(v − 1) với chú thích cặp, nối được về lưới: tốt. Bảng phụ vẫn còn; chưa có biểu đồ chấm và bài học về độ dao động |
| s07-10: «Nhắc lại» kèm định nghĩa b*, T | **Đã làm, tốt** | Thêm «+6 bit 1» trên phần «…»: tốt |
| s07-11: π thay «(3) phần thật»; cột sai; diễn giải; câu k = 13; nhãn «thùng biên» cho hàng (a) | **Một phần** | Đã có π, cột «sai», cột khoảng. Chưa có câu k = 13 (đoán thiếu), chưa có dòng Diễn giải. Hàng (a) chỉ ghi «1 trong 2», chưa có nhãn «thùng biên» |
| s07-12: ghi nguồn trạng thái; dải bit; giả thiết cho (b) | **Một phần** | Có «Nhắc lại» quy tắc gộp. Nguồn trạng thái lại thành «Ví dụ 09.11», nhãn không có trên trang nào và trùng số với Bài tập 09.11. Chưa có dải bit, chưa có giả thiết cho (b) |
| s07-13: sửa «từ mốc»; kiểm tra (b); diễn giải; thanh ghi số thùng | **Một phần** | Bảng có tên hàm con THÊM-THÙNG, GỘP-DÂY-CHUYỀN và «dừng»: tốt. Ba ý còn lại chưa làm |
| Mọi trang: hiện dần theo lượt bấm | **Chưa làm** | `mach.md` vẫn không có ⟨bấm k⟩ nào |
| Trang câu hỏi: thêm câu đoán nhanh | **Chưa làm** | Ưu tiên thấp |

---

## Kiểm trình tự NT-DSFA-14

Mạch 7 là mạch bài tập nên không đi vòng «bài toán → … → cải tiến». Tôi kiểm các quy tắc vẫn áp dụng.

| Quy tắc | Hiện trạng | Đánh giá |
|---|---|---|
| Ứng dụng nêu một lần ở mạch 1 | Mạch 7 không nhắc ứng dụng | Đúng |
| Không có mã trên trang | Không có mã | Đúng |
| Gọi lại hàm con có tên | ĐỘ-DÀI-ĐUÔI (s07-07), TRUY-VẤN-DGIM (s07-11), THÊM-THÙNG và GỘP-DÂY-CHUYỀN (s07-13) | Đúng; tốt hơn bản trước. AMS (s07-09) chưa gọi MỞ-BIẾN và TĂNG-ĐẾM, lệch nhẹ |
| Số liệu và hình hiện dần theo lượt bấm | 14 trang, không có lượt bấm nào. Tách trang câu hỏi và trang lời giải đã giúp sinh viên đoán trước. Nhưng các bảng chạy tay (s07-07, s07-09, s07-11, s07-13) vẫn hiện một lần | **Lệch, chưa sửa** |
| Mỗi bài: Nhắc lại → Câu hỏi → Lời giải → Kiểm tra hoặc Diễn giải | Nhắc lại có ở s07-01, s07-06, s07-08, s07-10, s07-12. Kiểm tra hoặc Diễn giải có ở s07-02, s07-05, s07-09, s07-13. **s07-07 và s07-11 không có dòng rút ra bài học**; s07-13 chỉ kiểm (a) | Lệch nhẹ |
| Thứ tự theo bài giảng | Mômen (mạch 1) → FM (mạch 2) → AMS (mạch 3) → truy vấn DGIM → cập nhật DGIM. Mạch 4 đi cập nhật (s04-05) trước truy vấn (s04-06) | Chấp nhận được vì có mạch thời gian: truy vấn ở r, cập nhật s04-05, rồi ba bit 1 ở 09.12. Nhưng mạch thời gian này chưa được ghi trên trang, và nhãn «Ví dụ 09.11» làm nó rối thêm |
| Ranh giới mạch 6 → 7 | s06-06 đã nêu «Về nhà…» và «Bài 10…» trước khi vào bài tập trên lớp | Ngoài phạm vi chấm. Chỉ ghi nhận: s07-00 có thể thêm một dòng «trước khi về nhà» để sinh viên không tưởng bài đã hết |

---

## Vấn đề còn lại và đề xuất theo trang

### Ưu tiên 1: lấp những chỗ «không rút ra được»

**lec09-s07-00.** Sửa câu chính thành «Chạy tay FM, AMS, truy vấn và cập nhật DGIM; tính mômen đúng để có đáp số so.» Thêm một dòng nhỏ: «dòng chín số dùng cho 09.7, 09.15, 09.9; cửa sổ 25 bit của s04-02 dùng cho 09.11, 09.12. Count-Min, phần tử phổ biến: s03-17, s05-07.»

**lec09-s07-01.** Chọn một trong hai cách:
- bỏ «số bất ngờ (surprise number)»;
- hoặc viết «F₂, mức dồn ở mạch 1 (sách gọi là số bất ngờ)».

**lec09-s07-05.** Thêm cột «dòng đã gặp» vào bảng (c), và thêm một hàng:
- (100, 11): «hai dòng của mạch 1: dòng đều đạt min, dòng lệch đạt max».
- (15, 4): «dòng mười lăm phần tử: F₂ = 59, sát cực tiểu 57».
- **Hàng mới (9, 4):** Q = 2, Q′ = 1; max 6² + 3 = 39; min 9 + 3·4 = 21. Ghi chú «dòng 09.7 đạt đúng cực tiểu». Sinh viên vừa tính 21 ở s07-02 sẽ thấy ngay ý nghĩa của con số đó.

Dòng «Diễn giải» hiện tại có thể bỏ, vì cột mới đã nói thay. Thêm vào hình s07-04 chú thích «mỗi phần tử giữ ≥ 1 lần để còn d phân biệt».

**lec09-s07-07.** Đổi cột «Vì sao» và thêm một dòng «Diễn giải»:

| Hàm | R | 2^R | Vì sao |
|---|---|---|---|
| (a) 2x+1 | 0 | 1, ngoài | luôn lẻ: báo 1 với mọi dòng |
| (b) 3x+7 | 4 | 16, trong | 3 lẻ: hoán vị 32 giá trị, gần băm lý tưởng; đuôi 4 ở x = 3 |
| (c) 4x | 4 | 16, trong | mọi đuôi ≥ 2: báo ≥ 4 dù d = 1, như 2x mod 32 (s02-03) |

Dòng Diễn giải: «(c) rơi vào khoảng nhờ may. Bảo đảm 0,615 nói về hàm rút ngẫu nhiên, một lần chạy không kiểm được.»

**lec09-s07-12.**
- Thay «cập nhật của Ví dụ 09.11» bằng «cửa sổ s07-10 sau bit 1 mới ở s04-05, đánh số lại r».
- Câu (b): thêm «thùng cỡ 8 cũ hơn là (8, τ₀); cỡ 16 chưa có thùng nào».
- Dùng khoảng trắng dưới hai gạch đầu dòng để đặt lại dải 25 bit có khung thùng (hình s07-10 dịch một ô), thêm ba ô r+1, r+2, r+3 ghi «1».

**lec09-s07-13.**
- Sửa «các thùng từ mốc r − 23» thành «thùng mới lấy mốc r − 23 của thùng mới hơn; danh sách từ thùng này về sau:».
- Thêm «(b) tổng cỡ 29 thành 32».
- Thêm «Diễn giải: mỗi lượt gộp như một lần nhớ trong phép cộng nhị phân (s04-04); dây chuyền dừng ở cỡ đầu tiên còn ≤ 2 thùng».

### Ưu tiên 2: bài học còn thiếu và trực quan hóa

**lec09-s07-09: nối AMS với lưới bằng hình móc.** Thay bảng phụ góc phải bằng hình khối 3×3 của phần tử 1, mượn từ s07-02, chia thành ba hình chữ L lồng nhau:
- hình L ngoài cùng, ứng với vị trí 2 (v = 3), có 5 ô;
- hình L giữa, ứng với vị trí 4, có 3 ô;
- ô góc, ứng với vị trí 8, có 1 ô.

Chú thích: «2v − 1 = số ô trên hàng và cột của i trong khối, tính từ đường chéo; 5 + 3 + 1 = 3²». Hình này nối luôn công thức 1 + 3 + … + (2f − 1) = f² ở s03-07 với lưới cặp. Ba khối 2×2 chỉ cần ghi «3 + 1 = 4».

Ngay dưới bảng chính, thêm **biểu đồ chấm 9 ước lượng** trên trục số: 4 chấm ở 9, 4 chấm ở 27, 1 chấm ở 45, vạch đứng ở trung bình 21. Chú thích: «trung bình 189/9 = 21 = F₂; không biến nào báo 21; lệch chuẩn 12, khoảng 57% của F₂: vì thế phải lấy trung bình nhiều biến (s03-09)».

**lec09-s07-11.**
- Thêm hàng (c) k = 13: b* = (4, r−8), T = 4, ŷ = 6; π = 4 (bit 1 ở r−12, r−11, r−10, r−8), y = 8; sai −2; khoảng [4; 12]. Đây là trường hợp **đoán thiếu**, hiện cả hai câu đều đoán thừa.
- Thêm dòng «Diễn giải: sai = \|b*\|/2 − π; thừa nhiều nhất khi π = 1, thiếu nhiều nhất khi π = \|b*\| (s04-10)».
- Chỗ trống lấy từ công thức có ngoặc dưới đầu trang, vì công thức này đã có ở «Nhắc lại» s07-10.
- Gắn nhãn «thùng biên» cho hàng (a) của hình.

**lec09-s07-02.** Thêm tên trục «vị trí i» (hàng) và «vị trí i′» (cột). Đổi nhãn nhóm «x = 1» thành «phần tử 1». Đổi chú thích thành «ô tô không chấm: i ≠ i′, 12 ô», với ô mẫu trung tính.

**lec09-s07-13.** Thêm một thanh ghi nhỏ «số thùng mỗi cỡ 1 · 2 · 4 · 8 (· 16)» cạnh cột «Các cỡ»:
- bắt đầu: 1 · 2 · 2 · 1
- r+1: 2 · 2 · 2 · 1
- r+2: các lần nhớ 3 → 1, 3 → 1, 3 → 1, kết thúc 1 · 1 · 1 · 2
- r+3: 2 · 1 · 1 · 2

Mỗi lần nhớ vẽ một mũi tên cong.

### Ưu tiên 3: hiện dần theo lượt bấm (không tốn trang)

- **s07-02:** bảng f_u → F₂, F₃ → đường chéo của lưới → các khối.
- **s07-07:** từng hàng băm (a), (b), (c) → bảng kết luận → diễn giải.
- **s07-09:** hàng vᵢ → 2vᵢ − 1 → ước lượng → hình móc → biểu đồ chấm.
- **s07-11:** hàng (a) cùng hình hàng (a) → (b) → (c).
- **s07-13:** mỗi bước một lượt; hàng r+2 hiện từng lượt gộp.

---

## Ngân sách trang (NT-DSFA-16)

Mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = 72 trang, đúng bằng trần. **Mọi đề xuất trên đều sửa trong trang hiện có, số trang tăng thêm là 0:**
- s07-05: cột và hàng mới thay cho dòng Diễn giải.
- s07-09: hình móc chiếm chỗ bảng phụ; biểu đồ chấm dùng khoảng của dòng «Kiểm tra», vì hình móc đã thay phép kiểm này.
- s07-11: hàng k = 13 và dòng diễn giải chiếm chỗ công thức có ngoặc lặp lại.
- s07-12: dải bit đặt trên khoảng trắng sẵn có.

Nếu tác giả muốn một trang hình riêng cho chuỗi gộp DGIM, nên gộp s07-03 vào s07-04 (đề 09.15 ở đầu trang, lời giải hiện ở lượt bấm 1). Trang s07-03 hiện còn nhiều khoảng trắng. Cách này giữ mạch ở 14 trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,0 |

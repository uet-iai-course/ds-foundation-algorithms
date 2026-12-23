# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 14 trang (lec08-s07-00, lec08-s07-01, lec08-s07-02, lec08-s07-03, lec08-s07-04, lec08-s07-05, lec08-s07-06, lec08-s07-07, lec08-s07-08, lec08-s07-09, lec08-s07-10, lec08-s07-11, lec08-s07-12, lec08-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec08-s07-00, lec08-s07-01, lec08-s07-02, lec08-s07-03, lec08-s07-04, lec08-s07-05, lec08-s07-06, lec08-s07-07, lec08-s07-08, lec08-s07-09, lec08-s07-10, lec08-s07-11, lec08-s07-12, lec08-s07-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 7 «Bài tập trên lớp» (lec08-s07-00 … lec08-s07-13)

**Tóm tắt.** Bản sửa thực hiện khoảng hai phần ba đề xuất lần trước:
- Đánh số câu đã khớp giữa đề và lời giải.
- Có hình vé cho 08.9 và 08.10, có vết chạy theo lượt bấm, mã giả có tên thủ tục.
- Công thức có ngoặc chú thích (1), (2), có bất biến và dòng «Trực quan.».

Còn hai nhóm việc:
- **Hai lỗi mới do chính phần sửa sinh ra.**
  - Lượt rút J = 27 trong vết chạy mâu thuẫn với dải vé vẽ cùng trang (lec08-s07-07).
  - Hình «trùng ô» gợi trực giác ngược với kết luận của bài 08.14 (lec08-s07-11).
- **Phần so sánh của 08.14 vẫn chưa kể lại được.** Hai bất đẳng thức đều cho «≥ q^k» nên không so được hai cách với nhau. Số 0,1778 không rõ từ đâu ra (lec08-s07-13).

Mạch cũng tăng từ 11 lên 14 trang mà không nêu trang nào được gộp hay bỏ. Trong khi đó hai trang câu hỏi (lec08-s07-05, lec08-s07-08) gần như trống.

---

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên lần đầu học phần, chỉ đọc 14 trang chiếu, có nhớ các mạch 1–6.)*

### 1. Ý đồ của phần này

Phần này là năm bài luyện cho ba quyết định khi dòng chỉ đọc được một lần:
- giữ bộ nào: chọn khóa để mẫu chứa trọn đơn vị mà câu hỏi cần;
- nhận phần tử mới với xác suất nào: hồ một ô, có hoặc không có trọng số;
- khóa lạ lọt qua bộ lọc Bloom bao nhiêu: ba hay bốn hàm băm, mảng chung hay mảng chia.

Điều này rút ra được từ lec08-s07-00. Thứ tự bài khớp thứ tự mạch 2 → 3 → 4–5, nhưng trang không nói bài nào ôn mạch nào. Mạch dừng ở bảng so sánh lec08-s07-13, không có câu chốt. Vì vậy tôi không rút ra được từ trang chiếu năm bài cùng dạy điều gì (lec08-s07-13).

### 2. Từng phương pháp

**(A) Chọn khóa lấy mẫu, 08.15 (lec08-s07-01, lec08-s07-02)**
- *Ý tưởng:* khóa là đơn vị mà câu hỏi cần đủ mọi bộ, ghép thêm mã trường.
- *Từng bước:*
  - Với mỗi câu, tôi xem nó tính trên học phần hay trên sinh viên.
  - Tôi lấy mã đơn vị đó. Hình hai trường cho thấy CS101 và SV 123 trùng mã giữa U1 và U2, nên phải ghép `university`.
- *Vì sao đúng:* mẫu theo khóa giữ trọn khóa (lec08-s02-03).
- *Khác trước:* vận dụng «khóa nhiều thành phần: băm cả cặp» của lec08-s02-09.
- *Rút ra được:* bảng «Sinh viên 123 của U1» cho thấy khóa học phần làm hỏng câu 2. Chỉ CS103 vào mẫu nên trung bình là 3, dưới 3,5, trong khi thật là 3,67.
- *Không rút ra được từ trang chiếu (lec08-s07-02):*
  - Vì sao khóa sinh viên làm hỏng câu 3.
  - Vì sao không lấy khóa `university` cho câu 1.
  - Trang chỉ có phản ví dụ cho một trong ba câu.

**(B) Chọn một từ theo số lần xuất hiện, 08.9 (lec08-s07-03, lec08-s07-04)**
- *Ý tưởng:* mỗi vị trí là một vé. Hồ một ô chọn đều một vé, nên từ chiếm nhiều vé được chọn nhiều hơn.
- *Từng bước:*
  - Đọc từ thứ r, nhận nó với xác suất 1/r rồi thay từ đang giữ.
  - Không nhận thì giữ nguyên.
- *Vì sao đúng:* theo Định lý 08.17 với s = 1, mỗi vị trí còn lại với 1/r. Từ w có f_w vị trí nên được chọn với f_w/r. Bảng kiểm tra cho c (vị trí 3 và 7) ra 1/7 + 1/7 = 2/7.
- *Khác trước:* không có thuật toán mới. Cái mới là cách đọc «đều theo vị trí thì tỷ lệ theo tần suất».
- *Rút ra được một phần (lec08-s07-04):*
  - Các ô xám 3/4, 4/5, 5/6, 6/7 không có nhãn. Tôi phải tự nhớ lec08-s03-12 để hiểu đó là «không bị thay ở bước ℓ: 1 − 1/ℓ».
  - Trang không nói tích này rút gọn dây chuyền còn 1/7.

**(C) Chọn theo bình phương giá trị, 08.10 (lec08-s07-05 … lec08-s07-07)**
- *Ý tưởng:* như 08.9, nhưng x_i cầm x_i² vé.
- *Từng bước:*
  - Cộng vé của phần tử mới vào tổng V, rồi rút đều một số J trong 1..V.
  - Nếu J rơi vào phần vé của phần tử mới thì ghi nhớ vị trí và giá trị của nó, không thì giữ nguyên.
- *Vì sao đúng:* lúc đến, phần tử được nhận theo phần vé của nó. Ở mỗi bước sau, nó ở lại với tỷ lệ «vé cũ / vé mới». Nhân dồn lại còn x_i²/V_r. Bảng trên dòng 1, 5, 2 cho 1/30, 25/30, 4/30, tổng bằng 1.
- *Khác 08.9:* 08.9 là trường hợp mọi x_i = 1; dòng «Trực quan.» có nói điều này.
- *Không rút ra được từ trang chiếu:*
  - **Lượt r = 3 (lec08-s07-07).** Dải vé đặt 4 vé của x₃ ở cuối, tức vé 27–30. Bảng ghi J = 27 mà «không» nhận. Đặt J = 27 lên dải thì nó trúng vé xanh lục của x₃. Tôi chỉ hiểu khi đọc kỹ mã giả `J ≤ xᵣ²`, tức vé của phần tử mới là các số **đầu** dãy. Trang không nói quy ước này.
  - «O(1) mỗi phần tử» đứng sau «Bộ nhớ», nên tôi không rõ đó là thời gian hay bộ nhớ (lec08-s07-06).

**(D) Ba và bốn hàm băm, 08.12 (lec08-s07-08 … lec08-s07-10)**
- *Ý tưởng:* p(k) chỉ là cận dưới. Kẹp p_FP hai phía; nếu cận trên của k = 4 nằm dưới cận dưới của k = 3 thì bốn chắc chắn tốt hơn ba.
- *Từng bước:*
  - Tính p(3), p(4) làm cận dưới.
  - Cộng k/(2√n) để có cận trên.
  - Thấy 0,02400 < 0,03057.
- *Vì sao đúng:* hai khoảng rời nhau. Hình cho thấy chúng cách nhau 0,0066, trong khi mỗi khoảng rộng dưới 0,00003.
- *Khác trước:* lec08-s04-11 đã kẹp cho k = 1, 2. Ở đây kẹp để **so sánh** hai giá trị k.
- *Không rút ra được từ trang chiếu:*
  - lec08-s07-08: đề chỉ hỏi «tính», không hỏi «so sánh». Trang so sánh lec08-s07-10 trả lời một câu chưa được đặt ra.
  - lec08-s07-09: cột cận trên trong bảng dùng p(k) + k/(2√n), không dùng (2). Trang không nói (2) ≈ p(k) khi n lớn.
  - lec08-s07-10: nhãn «khoảng rộng < 0,00003» nằm trôi cạnh vạch k*, không gắn vào khoảng nào. Khoảng của k = 4 in trên lec08-s07-09 là [0,02396; 0,02400], rộng 0,00004, lớn hơn con số trên nhãn.

**(E) Bloom chia mảng, 08.14 (lec08-s07-11 … lec08-s07-13)**
- *Ý tưởng:* hàm băm thứ i chỉ ghi và đọc trong mảng con thứ i, cỡ n/k.
- *Từng bước:*
  - Khởi tạo k mảng con toàn 0.
  - Mỗi khóa bật một bit trong mỗi mảng con.
  - Khi kiểm tra, gặp bit 0 ở mảng con nào thì loại.
- *Vì sao p_∥ có dạng ấy:* một mảng con nhận m phi tiêu. Khóa lạ phải trúng bit 1 ở cả k mảng con, và các mảng con độc lập.
- *Không rút ra được từ trang chiếu:*
  - lec08-s07-11: không biết vì sao người ta muốn chia mảng (động cơ).
  - lec08-s07-11: hình «trùng ô» tô đỏ gợi rằng trùng ô là xấu và chia mảng tránh được nó, tức chia tốt hơn. Kết luận ở lec08-s07-13 lại là «n = 8: chung tốt hơn». Trang không nói trùng ô làm **ít bit 1 hơn**, nên khóa lạ khó lọt hơn. Cái trùng ô trong hình là giữa hai khóa khác nhau (h₂ của v và h₁ của w). Mảng chia vẫn có kiểu trùng này giữa h₁(v) và h₁(w), thậm chí dễ hơn vì mảng con nhỏ hơn. Kiểu trùng ô duy nhất mà mảng chia loại bỏ là hai phi tiêu **của cùng một khóa**.
  - lec08-s07-13: hai dòng «p_∥ ≥ q^k» và «p_FP ≥ q^k» đều chỉ so với q^k, nên không so được chia với chung. Kết luận chỉ dựa vào bảng.
  - lec08-s07-13: số 0,1778 (dương giả chính xác của mảng chung với n = 8) không có nguồn trên trang.
  - lec08-s07-13: cột «q» ở hàng «chia» là mật độ trong mảng con, khác q của lec08-s04-09.
  - lec08-s07-09, lec08-s07-13: «Mệnh đề 08.27» không xuất hiện trên trang nào của mạch 4. Tôi không tra lại được.

### 3. Từng công thức chính

| Trang | Công thức | Kể lại bằng lời | Rút ra được? |
|---|---|---|---|
| lec08-s07-04 | Pr[c] = (1/3·3/4⋯6/7) + 1/7 = 2/7 | (1): c ở vị trí 3 được nhận rồi sống sót qua bốn bước. (2): c ở vị trí 7 được nhận ở bước cuối. Hai cách loại trừ nhau nên cộng. | Phần lớn. Ý nghĩa của các thừa số «ở lại» không ghi trên trang. |
| lec08-s07-06 | Pr[I=i] = (x_i²/V_i)·∏ V_{ℓ−1}/V_ℓ = x_i²/V_r | (1): phần vé của x_i khi nó đến. (2): ở mỗi bước sau, ô giữ nguyên với tỷ lệ «vé cũ / vé mới». Tích rút gọn còn x_i²/V_r. | Được, nhờ ngoặc chú thích và hàng đầu bảng lec08-s07-07 (1·1/26·26/30). |
| lec08-s07-09 | p(k) ≤ p_FP ≤ (1−e^{−km/(n−1)})^k + k/(2√n) | (1): xấp xỉ chuẩn, là cận dưới (lec08-s05-01). (2): chặn trên của q^k nhờ 1 − 1/n ≥ e^{−1/(n−1)}. (3): phần trả thêm vì X/n lệch khỏi q. | Phần lớn. Bước «nên q ≤ 1 − e^{−km/(n−1)}» để sinh viên tự suy. Bảng không dùng đúng (2). |
| lec08-s07-12 | p_∥ = [1 − (1−k/n)^m]^k | (1): một bit của mảng con còn 0 sau m phi tiêu. (2): mũ k vì cả k mảng con độc lập phải cùng trúng bit 1. | Được. Vì sao «độc lập» làm cho công thức **đúng bằng**, không chỉ là cận, thì **không rút ra được** (lec08-s07-12). |
| lec08-s07-13 | (1−1/n)^{km} ≥ (1−k/n)^m ⇒ p_∥ ≥ q^k | Mảng chung còn nhiều bit 0 hơn mảng chia (Bernoulli). Mật độ của mảng chia cao hơn nên p_∥ ≥ q^k. | Ý nghĩa thì được. Dùng nó để so với p_FP của mảng chung thì **không rút ra được** (lec08-s07-13). |

**Các chỗ cần sửa trước hết:**
1. lec08-s07-07: J = 27 mâu thuẫn với dải vé.
2. lec08-s07-11 và lec08-s07-13: trực giác «trùng ô» và logic so sánh hai cách.
3. lec08-s07-13: nguồn của 0,1778; «Mệnh đề 08.27» không tra được.
4. lec08-s07-10: nhãn «khoảng rộng» trôi, con số không khớp bảng.
5. lec08-s07-02: phản ví dụ cho câu 1 và câu 3.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trang hiện tại | Trạng thái | Đánh giá |
|---|---|---|---|
| Ghi mạch nguồn cạnh ba nhánh | lec08-s07-00 | Chưa làm | Trang vẫn không nói bài nào ôn mạch nào. |
| Khớp đánh số câu | lec08-s07-01, -02 | **Làm tốt** | Đề và lời giải đều dùng 1, 2, 3; bảng ghi «1, 3 / 2». |
| Nhãn hình hai trường | lec08-s07-01 | Làm tốt | «hai học phần», «hai sinh viên», «Mã chỉ duy nhất trong trường». |
| Chú thích bảng điểm | lec08-s07-02 | **Làm tốt** | «Sinh viên 123 của U1»; hàng «Mẫu» có viền ô ✓ và ô 3. |
| Phản ví dụ cho câu 3, lý do bỏ khóa `university` cho câu 1, lượt bấm | lec08-s07-02 | Chưa làm | Nửa trên trang vẫn trống. |
| Hình dự đoán trên trang câu hỏi 08.9 | lec08-s07-03 | **Làm tốt, hơn đề xuất** | Dải 7 ô a x c y z k c với «1 vé» dưới mỗi ô: đưa khái niệm vé lên sớm, làm cầu sang 08.10. |
| Dòng ý tưởng dẫn Định lý 08.17, s = 1 | lec08-s07-04 | Làm tốt | |
| Ngoặc chú thích và lượt bấm cho bảng kiểm tra | lec08-s07-04 | Làm, còn thiếu | Ngoặc chỉ ghi «vị trí 3», «vị trí 7». Các ô xám «ở lại» không có nhãn; không có chữ «rút gọn dây chuyền». |
| Mã giả 08.10 có tên, có `r ← r + 1` | lec08-s07-06 | Làm tốt | Thiếu Đầu vào/Đầu ra và ghi chú «bước 1 luôn nhận». |
| Vết chạy V, J, I theo lượt bấm | lec08-s07-07 | Làm, nhưng **sinh lỗi mới** | Xem lỗi 1 bên dưới. |
| Ngoặc chú thích, bất biến cho Pr[I=i] | lec08-s07-06 | **Làm tốt** | |
| Tách rõ bộ nhớ và thời gian | lec08-s07-06 | Làm một phần | Bộ nhớ đã thành O(log r + log d) bit, nhưng «O(1) mỗi phần tử» vẫn không nói là thời gian. |
| Đặt hình p(k) và câu gợi «p chỉ là cận dưới, đủ chưa?» lên trang câu hỏi 08.12 | lec08-s07-08 | Làm khác | Hình p(k) thành trang mới lec08-s07-10, đặt sau lời giải. Trang câu hỏi vẫn trống, câu gợi không có. |
| Giải thích bước (2) | lec08-s07-09 | Làm một phần | Có bất đẳng thức then chốt, thiếu bước «nên q ≤ …». |
| Bỏ dòng «Nhắc lại» | lec08-s07-09 | Làm | Chuyển thành dòng «Trực quan.» ở lec08-s07-10. |
| Trục số hai khoảng rời nhau | lec08-s07-10 | Làm khác | Đường p(k) với khoảng cách 0,0066 thì tốt. Không vẽ khoảng; nhãn «khoảng rộng» trôi. |
| Động cơ chia mảng | lec08-s07-11 | Chưa làm | |
| Ghi n = 8, m = 2, k = 2 trên hình | lec08-s07-11 | Làm tốt | Không đếm số bit 1 dưới mỗi mảng. |
| Mã giả có tên, gọi ĐẶT-BIT/ĐỌC-BIT; nêu bộ nhớ | lec08-s07-12 | **Làm tốt** | |
| Tách Bernoulli khỏi bộ số n = 8 | lec08-s07-12, -13 | Làm tốt | Bernoulli giờ viết tổng quát; số liệu n = 8 sang lec08-s07-12. |
| Nhãn «lọc thư, k = 4» | lec08-s07-13 | Làm | |
| Dòng «chia: bằng đúng q^k; chung: Jensen ≥ q^k», cột «khoảng Jensen», hình cột chồng hai hiệu ứng | lec08-s07-13 | Chưa làm | Đây là lý do chính khiến phần so sánh không kể lại được. |
| Lượt bấm cho bảng so sánh, câu chốt cả mạch | lec08-s07-13 | Chưa làm | |
| Không thêm trang | cả mạch | Không theo | Mạch tăng từ 11 lên 14 trang, không nêu trang nào được gộp hay bỏ. |

---

## Lỗi mới phát sinh trong bản sửa

1. **lec08-s07-07, dải vé và lượt r = 3 mâu thuẫn.**
   - Mã giả nhận khi `J ≤ xᵣ²`, tức vé của phần tử mới là các số đầu, theo quy ước «j ≤ s» của lec08-s03-09.
   - Dải vé lại xếp 4 vé của x₃ ở cuối, vé 27–30. J = 27 trên dải trúng vé của x₃, nhưng bảng ghi «không».
   - **Sửa (khuyến nghị):** đổi điều kiện thành `nếu J > V − xᵣ²`, kèm ghi chú «vé của phần tử mới nối vào cuối dải», và chọn J = 1, 13, 20.
     - r = 1: 1 > 0, nhận.
     - r = 2: 13 > 1, nhận; vé 13 nằm trong 25 vé của x₂ (vé 2–26).
     - r = 3: 20 ≤ 26, bỏ; vé 20 vẫn thuộc x₂.
   - Dải và bảng khi đó khớp nhau, và công thức bất biến không đổi.
   - Cách khác: giữ `J ≤ xᵣ²` và đổi J ở r = 3 thành 15. Khi đó phải ghi trên hình «vé 1..xᵣ² dành cho phần tử mới», và dải lúc ấy không còn là hình của lượt rút nữa.
   - Mỗi lượt bấm nên hiện thêm một mũi tên «J» trên dải đang dài ra: dài 1, rồi 26, rồi 30.

2. **lec08-s07-11, hình «trùng ô» gợi trực giác sai.**
   - Cặp trùng trong hình là h₂(v) = h₁(w), giữa hai khóa khác nhau. Mảng chia vẫn có trùng giữa hai khóa, chỉ dời sang cặp h₁(v), h₁(w), với xác suất k/n thay vì 1/n. Tính kỳ vọng, số lần trùng giữa hai khóa khác nhau là như nhau ở hai cách.
   - Phần khác biệt duy nhất là trùng giữa **hai phi tiêu của cùng một khóa**.
   - Chữ đỏ «trùng ô» còn ngầm nói «xấu», trong khi chính trùng ô làm mảng chung ít bit 1 hơn và thắng ở n = 8.
   - **Sửa:**
     - Vẽ lại bên trái với h₁(v) = h₂(v), nhãn «hai phi tiêu của v trùng ô: chỉ mảng chung có».
     - Dưới mỗi mảng ghi «3 bit 1» và «4 bit 1», kèm «ít bit 1 hơn: khóa lạ khó lọt hơn».
     - Đổi màu nhãn «trùng ô» sang trung tính.

3. **lec08-s07-10 và lec08-s07-09, độ rộng khoảng không khớp.** Nhãn ghi «< 0,00003», nhưng khoảng k = 4 in ra rộng 0,00004 do làm tròn ra ngoài. Nên ghi «≈ k/(2√n) ≤ 2,3·10⁻⁵» và đặt nhãn ở một ô phóng to quanh k = 3 và k = 4 (xem góp ý theo trang).

4. **lec08-s07-09 và lec08-s07-13, «Mệnh đề 08.27» không tra được.** Mạch 4 không có trang nào mang số này. Nên thay bằng «(lec08-s04-10, -11)», hoặc gắn số mệnh đề lên lec08-s04-10 (việc này thuộc mạch 4).

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 7 là mạch bài tập. Hai bài đưa vào thuật toán mới là 08.10 (hồ có trọng số) và 08.14 (Bloom chia mảng). Hai bài này phải đi vòng rút gọn: ý tưởng → mã giả → ví dụ chạy tay ngay sau mã giả → độ phức tạp. Các chỗ lệch:

1. **08.10:**
   - *Ví dụ (dải vé) đứng sau mã giả và bất biến.* Hiện tại: bài toán (lec08-s07-05, trống) → ý tưởng, mã giả, bất biến, bộ nhớ (lec08-s07-06) → dải vé, vết chạy (lec08-s07-07).
   - Theo trình tự: ví dụ ngay sau bài toán; chạy tay ngay sau mã giả, **trước** bất biến.
   - Thiếu Đầu vào/Đầu ra; thời gian không tách khỏi bộ nhớ.
   - Thiếu một ý cài đặt đáng nêu (không cần mã): V tăng tới r·d², nên phải dùng số nguyên đủ rộng, và RÚT-VỊ-TRÍ phải đều trên miền lớn.
2. **08.14:**
   - Thiếu ý tưởng/động cơ trước mã giả (lec08-s07-11, lec08-s07-12).
   - Hình ví dụ đứng trước mã giả là đúng chỗ. Bước «đánh giá» (so với mảng chung) thiếu lập luận nối, như đã nêu.
   - lec08-s07-12 và lec08-s07-13 không có lượt bấm.
3. **08.12:** không phải thuật toán. Trang lec08-s07-10 trả lời câu «so sánh» mà đề lec08-s07-08 không hỏi, nên bài toán và lời giải lệch nhau.
4. **08.15:** lời giải lec08-s07-02 hiện một lần, không có lượt bấm, nên sinh viên không có lúc tự đoán khóa.
5. **08.9:** đúng trình tự: ví dụ ở lec08-s07-03, lời giải, tính đúng, kiểm tra hiện dần ở lec08-s07-04.
6. **Ứng dụng:** mạch 7 không nhắc lại ứng dụng hệ thống, đúng quy tắc «nêu một lần ở mạch 1». Đề xuất động cơ cho 08.14 bên dưới là lý do về thuật toán, không phải ứng dụng.
7. **Không có đoạn mã trên trang:** đạt, chỉ có mã giả.
8. **Bài tập cuối mạch:** cả mạch là bài tập, nhưng thiếu câu chốt nối năm bài về ba quyết định ở lec08-s07-00.

---

## Góp ý theo trang

**lec08-s07-00**
- Ghi mạch nguồn sau mỗi nhánh: «giữ bộ nào (mạch 2) · nhận với xác suất nào (mạch 3) · lọt bao nhiêu (mạch 4–5)».

**lec08-s07-02** (nửa trên trống)
- Bấm 1: bảng khóa.
- Bấm 2: ví dụ hỏng câu 2 (đã có).
- Bấm 3: bảng nhỏ cho câu 3. Học phần CS101 của U1 có 4 sinh viên, 2 người đạt A. Khóa sinh viên chỉ giữ, chẳng hạn, 1 trong 4 bộ, nên tỷ lệ A trên mẫu là 0 hoặc 1 thay vì 1/2.
- Thêm một dòng: «khóa `university`: chỉ 1/20 số trường có mặt, mà câu 1 hỏi *mỗi* trường».

**lec08-s07-04**
- Ghi nhãn cho các ô xám: «ở lại: 1 − 1/r».
- Đổi chú thích ngoặc (1) thành «vị trí 3: nhận 1/3, rồi ở lại; tích rút gọn còn 1/7».

**lec08-s07-05 … lec08-s07-07: sắp lại 08.10, giữ 3 trang**
- **lec08-s07-05:** câu hỏi, cộng với dải vé 1 + 25 + 4 = 30 chuyển từ lec08-s07-07 lên, làm *ví dụ* của bài toán. Nhãn «rút đều một vé trong V = 30; 08.9: mỗi phần tử 1 vé».
- **lec08-s07-06:** ý tưởng «xᵢ có xᵢ² vé», mã giả bên trái (điều kiện sửa theo lỗi 1), vết chạy bên phải hiện theo lượt bấm. Cột: r, xᵣ², V, J, nhận?, I. Ngay sau đó, mỗi lượt bấm hiện mũi tên J trên dải thu nhỏ.
- **lec08-s07-07:** bất biến với ngoặc (1), (2) (chuyển từ lec08-s07-06); cột «Pr cuối», tách khỏi vết chạy bằng tiêu đề «mọi lần chạy»; «Tổng 1»; «Thời gian: O(1) mỗi phần tử; Bộ nhớ: O(log r + log d) bit (V ≤ r·d²)»; dòng «Trực quan.».

**lec08-s07-08 và lec08-s07-10: gộp làm một trang**
- Trang câu hỏi lec08-s07-08 thêm câu 3: «Bốn hàm băm có *chắc chắn* tốt hơn ba không, khi p(k) chỉ là cận dưới của p_FP?»
- Đặt hình p(k) của lec08-s07-10 vào chỗ trống, chỉ hiện đường cong và hai chấm k = 3, k = 4. Câu gợi này đưa ý đồ thật của bài lên trước lời giải.
- Trên lec08-s07-09:
  - Thêm nửa dòng sau nhãn (2): «nên q ≤ 1 − e^{−km/(n−1)}; với n = 8·10⁹ thì (2) ≈ p(k)».
  - Thêm bấm 3 là kết luận: «câu 3: cận trên k = 4 là 0,02400 < 0,03057, cận dưới k = 3: chắc chắn», cộng dòng «Trực quan. 4 < k* ≈ 5,5 (Định lý 08.28); k = 6 còn tốt hơn: 0,0216».
  - Nếu muốn giữ hình hai khoảng: thêm vào bảng một ô phóng to nhỏ. Trục 0,0239 → 0,0307 với hai đoạn ngắn [0,02396; 0,02400] và [0,03057; 0,03060], khoảng hở ghi «0,0066 ≈ 300 lần độ rộng».
- Bỏ lec08-s07-10.

**lec08-s07-11**
- Thêm nửa dòng động cơ: «mỗi hàm băm một vùng riêng: k lần ghi/đọc không đụng nhau, làm song song được; mỗi hàm chỉ cần băm vào n/k ô».
- Vẽ lại hình theo lỗi 2.

**lec08-s07-12**
- Bấm 1: mã giả. Bấm 2: công thức. Bấm 3: số liệu n = 8.
- Nhãn (2) đổi thành «k mảng con độc lập: xác suất lọt là tích, không cần kỳ vọng của lũy thừa, nên **đúng bằng**».

**lec08-s07-13**
- Thay dòng «Mảng chung: p_FP ≥ q^k (Mệnh đề 08.27)» bằng: «Hai hiệu ứng ngược chiều: (i) mật độ: chia nhiều bit 1 hơn, chia thua; (ii) Jensen: chung có khoảng p_FP − q^k > 0 (lec08-s04-10), chia không có, chia thắng».
- Bảng:
  - Đổi tiêu đề «q» thành «mật độ bit 1».
  - Thêm cột hẹp «khoảng Jensen» với các giá trị: chung n = 8 là 0,0066; chia là 0; lọc thư ≤ 3·10⁻⁵ và 0.
  - Ghi chú dưới bảng: «0,1778: tính đủ các trường hợp 4 phi tiêu vào 8 ô, E[(X/8)²]».
  - Mỗi lượt bấm hiện một hàng.
- Kết luận có số: «n = 8: (i) 0,0202 > (ii) 0,0066, chung thắng; lọc thư: cả hai ≈ 0, gần bằng».
- Nếu còn chỗ, thêm câu chốt mạch: «khóa = đơn vị câu hỏi · xác suất nhận = phần vé · lọt = mật độ bit 1 mũ k, kẹp hai phía». Nếu không còn chỗ, đặt câu này ở chân lec08-s07-00 dưới dạng câu hỏi định hướng.

---

## Ngân sách trang (NT-DSFA-16)

Mạch 1–6 vẫn là 72 trang, đúng trần phần giảng. Bản sửa nâng mạch 7 từ 11 lên 14 trang (thêm lec08-s07-07, lec08-s07-10, lec08-s07-13) mà không nêu trang nào được gộp hay bỏ. Nếu trần 72 trang chỉ tính phần giảng thì đây không phải vi phạm, nhưng có hai trang câu hỏi gần trống.

Theo đề xuất ở trên:
- **Bỏ lec08-s07-10.** Hình p(k) chuyển lên trang câu hỏi lec08-s07-08; kết luận thành bấm 3 của lec08-s07-09.
- 08.10 giữ 3 trang, chỉ sắp lại. Dải vé chuyển lên trang câu hỏi lec08-s07-05; bất biến chuyển sang lec08-s07-07.
- Các phần thêm khác dùng chỗ trống có sẵn ở lec08-s07-02 và lec08-s07-11, hoặc thay dòng cũ ở lec08-s07-13.

Mạch 7 còn **13 trang**, không đề xuất trang mới nào.

---

## Chấm điểm

Mục Kể lại còn các chỗ «không rút ra được từ trang chiếu» ở lec08-s07-02, -07, -10, -11, -12 và -13. Vì vậy «Ý đồ của mạch», «Hiểu trực quan thuật toán» và «Liên kết ví dụ–toán» chưa đủ điều kiện từ 9 trở lên. So với lần trước, điểm tăng nhờ hình vé, vết chạy, ngoặc chú thích và mã giả có tên. Điểm bị giữ lại vì hai lỗi trực giác mới (lec08-s07-07, lec08-s07-11) và phần so sánh của 08.14 còn thiếu lập luận nối.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

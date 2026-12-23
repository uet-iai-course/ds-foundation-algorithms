# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 14 trang (lec09-s07-00, lec09-s07-01, lec09-s07-02, lec09-s07-03, lec09-s07-04, lec09-s07-05, lec09-s07-06, lec09-s07-07, lec09-s07-08, lec09-s07-09, lec09-s07-10, lec09-s07-11, lec09-s07-12, lec09-s07-13).
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/7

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
# Báo cáo góp ý — Mạch 7 «Bài tập trên lớp» (lec09-s07-00 → lec09-s07-13)

Tôi đã kiểm lại mọi đáp số trên trang: tần suất, F₂ và F₃, F₂ lớn nhất và nhỏ nhất, 27 giá trị băm, 9 bộ đếm AMS, hai truy vấn DGIM và chuỗi gộp thùng. Tất cả đều đúng. Các vấn đề dưới đây nằm ở cách trình bày, không nằm ở đáp số.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 14 trang, cùng những gì mạch 1–6 đã dạy.)*

### 1. Ý đồ của phần này

Đây là buổi luyện tập. Trước hết tôi tính đúng vài đại lượng: F₂ và F₃ của một dòng 9 số, và F₂ lớn nhất, nhỏ nhất có thể khi biết r và d. Sau đó tôi tự chạy tay ba thuật toán gần đúng đã học (Flajolet–Martin, AMS, DGIM) trên dòng nhỏ và so với đáp số đúng. Phần này đi từ định nghĩa mômen, qua giới hạn của F₂, rồi lần lượt đến FM, AMS, truy vấn DGIM và cập nhật DGIM.

**Vì sao phải làm các bài này** (mỗi bài kiểm điều gì, nối với bảo đảm nào đã chứng minh): *không rút ra được từ trang chiếu (lec09-s07-00)*. Trang mở đầu chỉ nói *làm gì* («tính đáp số đúng, rồi chạy tay… và so»), không nói *để thấy điều gì*.

### 2. Từng phương pháp

**(i) Tính mômen trực tiếp và kiểm bằng đếm cặp (s07-01, s07-02)**
- *Ý tưởng:* đếm số lần mỗi phần tử xuất hiện, lũy thừa lên rồi cộng.
- *Các bước:* lập bảng tần suất (phần tử 1 xuất hiện 3 lần, các phần tử khác 2 lần), bình phương hoặc lập phương từng tần suất, cộng lại được 21 và 51. Để kiểm tra, đếm các cặp vị trí có thứ tự mang cùng phần tử: 9 cặp một vị trí với chính nó, cộng các cặp hai vị trí khác nhau, cũng ra 21.
- *Vì sao đúng:* đây chính là định nghĩa F_p.
- *Khác trước:* không khác; đây là bài khởi động.
- Chỗ chưa kể lại được: *số hạng «6 + 3·2» ứng với phần tử nào thì không rút ra được từ trang chiếu (lec09-s07-02)*. Cả hai số hạng đều bằng 6, và trang không ghi số nào thuộc phần tử nào. Cụm «số bất ngờ» F₂ chưa từng xuất hiện ở mạch 1–6: *nghĩa của tên gọi không rút ra được (lec09-s07-01)*.

**(ii) Lập luận «chuyển một lần xuất hiện» để tìm F₂ cực trị (s07-04, s07-05)**
- *Ý tưởng:* chuyển một lần xuất hiện từ phần tử này sang phần tử kia rồi xem F₂ tăng hay giảm.
- *Các bước:* chuyển sang phần tử đông hơn hoặc đông bằng thì F₂ tăng. Chuyển từ phần tử đông hơn ít nhất 2 sang phần tử thưa hơn thì F₂ giảm. Vì vậy F₂ lớn nhất khi dồn hết phần lặp vào một phần tử, còn mỗi phần tử khác giữ đúng 1 lần. F₂ nhỏ nhất khi các tần suất chênh nhau không quá 1.
- *Vì sao đúng:* ở cực đại thì không còn phép chuyển nào làm tăng, ở cực tiểu thì không còn phép chuyển nào làm giảm.
- *Khác trước:* bài trước tính một dòng cụ thể; bài này xét mọi dòng có cùng r và d.
- Chỗ chưa kể lại được: trang không nói mỗi phần tử phải giữ ít nhất 1 lần để dòng vẫn có đủ d phần tử phân biệt. Tôi chỉ đoán được điều này qua chú thích «(2) mỗi phần tử khác 1 lần». «Hai dòng một trăm phần tử là hai cực» nói đến dòng nào: *không rút ra được từ lec09-s07-05*. Trang không dẫn về Ví dụ lec09-s01-09.

**(iii) Flajolet–Martin dưới ba hàm băm (s07-06, s07-07)**
- *Ý tưởng:* băm từng phần tử, giữ đuôi 0 dài nhất R, báo 2^R.
- *Các bước:* viết h(x) thành 5 bit, đếm số bit 0 ở cuối, lấy lớn nhất trên cả dòng. Hàm (a) cho R = 0, hàm (b) và (c) đều cho R = 4. Ước lượng tương ứng là 1, 16, 16, trong khi d = 7.
- *Vì sao (a) và (c) hỏng:* 2x+1 luôn lẻ nên đuôi luôn bằng 0; 4x luôn chia hết cho 4 nên đuôi luôn ít nhất 2.
- *Khác trước:* đây là thuật toán gần đúng đầu tiên trong mạch, và lần đầu so ước lượng với giá trị thật.
- Chỗ chưa kể lại được: *vì sao so với khoảng (d/4, 4d), tức λ = 4 lấy từ đâu, không rút ra được từ lec09-s07-07*. *Kết luận ước lượng nào đạt, ước lượng nào không, cũng không có trên trang (lec09-s07-07)*: trang không ghi «1 nằm ngoài, 16 nằm trong». Ký hiệu «00111·0», phần gạch chân và khung nét đứt quanh hai cột x = 1 và x = 5 đều không có chú giải.

**(iv) AMS ở mọi vị trí (s07-08, s07-09)**
- *Ý tưởng:* đặt một biến AMS ở mỗi vị trí. Vì vị trí được chọn đều, trung bình của 9 ước lượng chính là kỳ vọng.
- *Các bước:* ở mỗi vị trí, đếm số lần phần tử đó còn xuất hiện từ đây về sau (tính cả vị trí đang xét), được v. Ước lượng là 9·(2v − 1). Cộng các giá trị 2v − 1 được 21, đúng bằng F₂.
- *Vì sao đúng:* các vị trí của cùng một phần tử cho 5, 3, 1 hoặc 3, 1, cộng lại đúng bằng bình phương tần suất. Mỗi giá trị 2v − 1 cũng là số cặp: 1 cặp vị trí với chính nó, cộng 2 cặp cho mỗi lần xuất hiện về sau.
- *Khác trước:* bài này dùng lại dòng của bài mômen, nên có ngay đáp số đúng để so. Cách đếm cặp ở s07-02 cũng xuất hiện lại.
- Đoạn này kể lại được đầy đủ. Trang chỉ thiếu một bài học: 9 ước lượng dao động từ 9 đến 45 và không ước lượng nào bằng 21.

**(v) Truy vấn DGIM (s07-10, s07-11)**
- *Ý tưởng:* cộng đủ cỡ các thùng nằm trọn trong đoạn hỏi, còn thùng bị vạch cắt thì lấy một nửa.
- *Các bước:* kẻ vạch trước vị trí r − k + 1. Thùng bị cắt là thùng biên (tô xanh). Cộng cỡ các thùng mới hơn được T. Đáp số là T + cỡ thùng biên / 2. Với k = 5 được 3, đúng bằng giá trị thật 3. Với k = 15 được 10, giá trị thật là 9; cả hai đều nằm trong khoảng [½y, 3/2·y].
- *Vì sao đúng:* chỉ thùng biên gây sai, và phần sai không quá nửa thùng biên.
- *Khác trước:* đây là cửa sổ trượt, không còn là toàn dòng; thuật toán tất định, không dùng xác suất.
- Chỗ chưa kể lại được: ở lec09-s07-10, T và b* chưa được định nghĩa trên trang. *Quy tắc chọn b* (thùng cũ nhất có mốc ≥ r − k + 1) không rút ra được từ lec09-s07-10 và lec09-s07-11*; tôi chỉ đoán được qua hình. Chú thích «(3) phần thật của b*» không gắn với số hạng nào trong công thức, và «phần thật» dễ bị đọc thành phần thực của số phức.

**(vi) Cập nhật DGIM: thêm thùng, gộp dây chuyền (s07-12, s07-13)**
- *Ý tưởng:* mỗi bit 1 thêm một thùng cỡ 1. Khi một cỡ có ba thùng thì gộp hai thùng cũ nhất thành một thùng cỡ gấp đôi, lấy mốc của thùng mới hơn, rồi kiểm tiếp cỡ lớn hơn.
- *Các bước:* tại r+1 chỉ thêm thùng. Tại r+2 phải gộp ba lượt (1+1→2, 2+2→4, 4+4→8) và dừng khi cỡ 8 chỉ còn hai thùng. Tại r+3 lại chỉ thêm thùng. Ở câu (b), nếu có sẵn một thùng cỡ 8 cũ hơn thì phải gộp thêm một lượt, thành thùng cỡ 16.
- *Vì sao đúng:* trang không nói. *Lý do gộp hai thùng cũ nhất (giữ cỡ không giảm về quá khứ) và lý do dây chuyền chắc chắn dừng không rút ra được từ lec09-s07-12 và lec09-s07-13*.
- *Khác trước:* bài này thay đổi trạng thái, không còn là truy vấn. *Trạng thái xuất phát từ đâu (đó chính là kết quả của Ví dụ lec09-s04-05 sau khi đánh số lại r) không rút ra được*; cụm «sau một bit 1 mới» không nói rõ điều này. «Từ mốc r − 23» ở câu (b) đọc thành «bắt đầu từ» cũng được.

### 3. Công thức chính, kể bằng lời

| Công thức (trang) | Kể lại |
|---|---|
| F_p = Σ f_u^p (s07-01) | Mỗi phần tử góp số lần xuất hiện của nó lũy thừa p; cộng hết. Bậc càng cao thì phần tử lặp nhiều càng chiếm phần lớn. |
| 9 + (6 + 3·2) = 21 (s07-02) | 9 cặp vị trí với chính nó cộng các cặp hai vị trí khác nhau. *Số hạng nào thuộc phần tử nào: không rút ra được (s07-02).* |
| ΔF₂ = 2(f_u′ − f_u) + 2 (s07-04) | Độ thay đổi của F₂ khi chuyển một lần từ u sang u′. Nó dương nếu u′ đông bằng hoặc đông hơn, âm nếu u đông hơn ít nhất 2. Kết quả này cho biết nên dồn hay nên san. |
| F₂^max = (r−d+1)² + (d−1) (s07-04) | Một phần tử ôm r − d + 1 lần, góp bình phương của số đó; d − 1 phần tử còn lại mỗi phần tử 1 lần. |
| F₂^min = Q′(Q+1)² + (d−Q′)Q², Q = ⌊r/d⌋, Q′ = r − Qd (s07-05) | Chia đều r lần cho d phần tử: Q′ phần tử nhận thêm 1 lần, số còn lại nhận Q lần. |
| (d/4, 4d) (s07-07) | Khoảng chấp nhận được của 2^R. *Hệ số 4 lấy từ đâu và xác suất rơi vào khoảng là bao nhiêu: không rút ra được (s07-07).* |
| r(2v_I − 1) (s07-08) | Bộ đếm hậu tố v, đổi thành số lẻ 2v − 1, rồi nhân r để bù xác suất chọn 1/r. |
| 2v_i − 1 = 1 + 2(v_i − 1) (s07-09) | 1 cặp vị trí với chính nó, cộng 2 cặp có thứ tự cho mỗi lần xuất hiện về sau. Cộng trên mọi vị trí được đúng số cặp cùng phần tử, tức F₂. |
| ŷ_k = T + \|b*\|/2 (s07-10, s07-11) | Cộng đủ các thùng mới hơn, đoán nửa thùng biên. *Ở s07-10 các ký hiệu chưa có nghĩa.* |
| y_k = T + (3) (s07-11) | Giá trị thật bằng các thùng mới hơn cộng số bit 1 của thùng biên nằm trong đoạn hỏi. *Ký hiệu (3) không gắn với công thức nào.* |
| [½y_k, 3/2·y_k] (s07-11) | Khoảng mà cận 50% bảo đảm; dùng để kiểm đáp số. |

**Các chỗ «không rút ra được» cần sửa trước:** s07-00 (vì sao làm các bài này); s07-01 (số bất ngờ); s07-02 («6 + 3·2»); s07-05 («hai cực» là dòng nào); s07-07 (λ = 4, kết luận đạt hay không, chú giải ký hiệu); s07-10 và s07-11 (T, b*, quy tắc chọn b*, ký hiệu (3)); s07-12 và s07-13 (trạng thái xuất phát, lý do gộp hai thùng cũ nhất, câu chữ «từ mốc»).

---

## Kiểm trình tự NT-DSFA-14

Mạch 7 là mạch bài tập nên không có vòng «bài toán → … → cải tiến». Tôi chỉ kiểm những quy tắc vẫn áp dụng được.

| Quy tắc | Hiện trạng | Đánh giá |
|---|---|---|
| Ứng dụng nêu một lần, ở mạch 1 | Mạch 7 không nhắc ứng dụng | Đúng quy tắc |
| Không có mã trên trang chiếu | Không có mã | Đúng quy tắc |
| Số liệu và hình hiện dần theo lượt bấm | **Cả 14 trang không có lượt bấm nào** (`mach.md` không có ⟨bấm k⟩). Bảng chạy tay ở s07-07, s07-09, s07-11 và s07-13 hiện hết trong một lần | **Lệch.** Đây là lệch chính. Với bài tập trên lớp, việc hiện dần càng cần, để sinh viên đoán trước khi xem lời giải |
| Mỗi bài: câu hỏi → lời giải → kiểm tra hoặc diễn giải | s07-02, s07-05, s07-07, s07-09, s07-13 đều có «Kiểm tra» hoặc «Diễn giải». s07-11 không có dòng nào rút ra bài học | Lệch nhẹ ở s07-11 (s07-13 có «Kiểm tra» nhưng thiếu «Diễn giải») |
| Trang câu hỏi có «Nhắc lại» | s07-01, s07-06, s07-08, s07-12 có. **s07-10 đặt công thức trơ, không ghi «Nhắc lại», không định nghĩa ký hiệu.** s07-06 nhắc lại định nghĩa đuôi nhưng thiếu định lý ngưỡng mà lời giải dùng đến | Lệch |
| Thứ tự theo bài giảng | Mạch 1 → FM → AMS → DGIM truy vấn → DGIM cập nhật. Mã giả và mạch 4 đi theo thứ tự cập nhật (s04-05) rồi mới truy vấn (s04-06) | Lệch nhẹ nhưng **có lý do theo thời gian**: cửa sổ s04-02 được truy vấn (s07-10), nhận một bit 1 (s04-05), rồi nhận thêm ba bit 1 (s07-12). Nên giữ thứ tự này nhưng ghi rõ mạch thời gian trên trang |
| Phạm vi | Không có bài về Count-Min, mẹo trung vị hay cửa sổ suy giảm | Chấp nhận được, vì s03-17 và s05-07 đã là bài tập cuối mạch. Nên ghi điều này lên s07-00 |

---

## Vấn đề và đề xuất theo trang

Các đề xuất xếp theo mức ưu tiên: làm cho sinh viên tự kể lại được trước, rồi mới đến làm cho trực quan hơn.

### Ưu tiên 1: lấp những chỗ «không rút ra được»

**lec09-s07-00. Thiếu «vì sao».** Thêm một dòng nêu bảo đảm mà mỗi bài kiểm, ví dụ: «Mỗi bài kiểm một bảo đảm: F₂ nằm giữa hai cực · FM cần băm lý tưởng · AMS không chệch · DGIM sai ≤ 50% và giữ sáu quy tắc. Count-Min, phần tử phổ biến: xem s03-17, s05-07.» Nên thêm một dòng nữa về dữ liệu dùng chung: «dòng chín số dùng cho 09.7 và 09.9; cửa sổ 25 bit dùng cho 09.11 và 09.12».

**lec09-s07-01.** Bỏ cụm «số bất ngờ», hoặc chú thích một lần: «số bất ngờ (surprise number), tên khác của F₂». Thêm một dải 9 ô dưới dòng 3, 1, 4, 1, 3, 4, 2, 1, 2, tô 4 màu theo phần tử. Nhìn dải này sinh viên đếm được tần suất mà không cần bảng. Dải và màu này dùng lại ở s07-09.

**lec09-s07-02.** Thay biểu thức «9 + 6 + 3·2» bằng **lưới 9×9 các cặp (i, i′)**, với hàng và cột xếp theo phần tử (các vị trí của 1, rồi của 2, 3, 4). Ô được tô khi i và i′ cùng phần tử. Lưới hiện ra một khối 3×3 và ba khối 2×2: diện tích các khối là 9 + 4 + 4 + 4 = 21. Đường chéo (9 ô) ứng với i = i′, phần ngoài chéo (12 ô) ứng với i ≠ i′. Chú thích: «F₂ = diện tích các khối vuông», nối thẳng về hình vuông diện tích ở s01-09. Lưới này cũng sẽ giải thích s07-09: hàng i, tính từ đường chéo sang phải trong khối, nhân 2 rồi trừ 1.

**lec09-s07-05.** Viết lại «Diễn giải: hai dòng một trăm phần tử là hai cực» thành «(100, 11) chính là hai dòng của Ví dụ lec09-s01-09: dòng đều đạt min 910, dòng lệch đạt max 8 110». Thêm vào bảng (c) một cột «dòng đã gặp» để nối hai dòng chạy xuyên bài:
- (15, 4): dòng mười lăm phần tử có F₂ = 59, nằm trong [57; 147] và sát cực tiểu.
- Thêm hàng (9, 4): Q = 2, Q′ = 1, F₂^max = 6² + 3 = 39, F₂^min = 9 + 3·4 = 21. **Dòng chín số của s07-01 đạt đúng cực tiểu.** Sinh viên vừa tính 21 ở s07-02 sẽ thấy ngay ý nghĩa của con số này.

**lec09-s07-06. Phần «Nhắc lại» thiếu định lý mà lời giải dùng.** Thêm: «băm lý tưởng, λ = 4: 2^R ∈ (d/4, 4d) với xác suất ≥ 0,615 (s02-09, s02-11)». Thêm vào câu hỏi ý (d): «so với d thật».

**lec09-s07-07.**
- Thêm chú giải một dòng: «giá trị băm · độ dài đuôi; gạch chân: các bit 0 cuối; khung nét đứt: phần tử lặp, cùng băm nên cùng đuôi (s02-12)».
- Thay dòng lời giải gộp «R = 0, 4, 4; …» bằng **bảng kết luận** hiện từng hàng theo lượt bấm:

| Hàm | R | 2^R | Trong (1,75; 28)? | Vì sao |
|---|---|---|---|---|
| 2x+1 | 0 | 1 | không | luôn lẻ: báo 1 với mọi dòng |
| 3x+7 | 4 | 16 | có | 3 lẻ nên là hoán vị của 32 giá trị |
| 4x | 4 | 16 | có, nhưng nhờ may | luôn có ≥ 2 bit 0 cuối: dòng chỉ một phần tử vẫn báo ≥ 4, như 2x mod 32 ở s02-03 |

Hàng cuối cho thấy một ước lượng rơi vào khoảng chưa chứng tỏ hàm băm tốt. Hiện trang không nói ra điều này.

**lec09-s07-10.** Đổi công thức trơ thành «Nhắc lại: ŷ_k = T + |b*|/2; b*: thùng cũ nhất có mốc ≥ r − k + 1; T: tổng cỡ các thùng mới hơn b*». Giữ màu xanh lục cho |b*|.

**lec09-s07-11.**
- Thay «(3) phần thật của b*» bằng ký hiệu π đã dùng ở s04-11, có ngoặc dưới trong công thức y_k = T + π và chú thích «π: số bit 1 của b* nằm trong k vị trí cuối».
- Thêm cột «sai = |b*|/2 − π»: (a) 1 − 1 = 0; (b) 2 − 1 = +1.
- Thêm dòng «Diễn giải: sai chỉ do thùng biên; π = 1 thừa nhiều nhất, π = |b*| thiếu nhiều nhất (s04-10)».
- Hai câu (a) và (b) đều có π = 1, nên chưa có trường hợp *thiếu*. Đề xuất thêm câu (c) **k = 13**: b* = (4, r−8), T = 4, ŷ = 6; π = 4 (các bit ở r−12, r−11, r−10, r−8), y = 8; sai −2, vẫn trong [4; 12]. Chỉ cần thêm một hàng bảng; trên hình có thể thêm vạch «k = 13» vào hàng (b), tô đậm thùng (4, r−8).
- Ghi nhãn «thùng biên» cho cả hàng (a), không chỉ hàng (b).
- Hiện theo lượt bấm: hàng (a), rồi (b), rồi (c).

**lec09-s07-12.** Ghi rõ nguồn của trạng thái: «cửa sổ của s07-10 sau bit 1 ở Ví dụ lec09-s04-05, đánh số lại r». Tôi đã kiểm: dịch r đi 1 thì (8, r−22), (4, r−14), (4, r−8), (2, r−4), (2, r−1), (1, r+1) trùng đúng danh sách trên trang. Đặt lại dải 25 bit có khung thùng (dùng lại hình s07-10, dịch một ô), thêm ba ô trống r+1, r+2, r+3 ghi «1». Ở câu (b), ghi giả thiết: «thùng cỡ 8 cũ hơn là (8, τ₀); không có thùng cỡ 16».

**lec09-s07-13.**
- Sửa «từ mốc r − 23» thành «thùng mới lấy mốc r − 23, mốc của thùng mới hơn trong hai thùng được gộp».
- Thêm kiểm tra cho (b): «tổng cỡ 29 thành 32».
- Thêm «Diễn giải: mỗi lượt gộp là một lần nhớ; dây chuyền dừng ở cỡ đầu tiên còn ≤ 2 thùng».

### Ưu tiên 2: trực quan hóa và hiện dần

**lec09-s07-04.** Thêm hình nhỏ cùng phong cách hình vuông ở s01-09: hai hình vuông cạnh 2 và 3 (diện tích 4 + 9 = 13). Chuyển một ô từ hình nhỏ sang hình lớn được cạnh 1 và 4 (diện tích 1 + 16 = 17), tức tăng 4 = 2(3 − 2) + 2. Chiều ngược lại giảm. Chú thích: «mỗi phần tử giữ ≥ 1 lần để còn d phân biệt».

**lec09-s07-09.**
- Bỏ bảng phụ ở góc phải dưới. Thay bằng cách tô màu các cột của bảng chính theo phần tử (màu của s07-01) và ghi tổng theo màu: 5+3+1 = 9, 3+1 = 4, …
- Phần chỗ trống còn lại dành cho **biểu đồ chấm 9 ước lượng** trên trục số: 4 chấm ở 9, 4 chấm ở 27, 1 chấm ở 45, vạch đứng ở trung bình 21. Chú thích: «không biến nào báo 21; trung bình 189/9 = 21; lệch chuẩn 12, tức 57% của F₂. Vì thế mạch 3 lấy trung bình nhiều biến (s03-09: 61%)». Tôi đã tính: E[X²] = 5 265/9 = 585, phương sai 585 − 441 = 144.
- Hiện theo lượt bấm: hàng v_i, rồi 2v_i − 1, rồi ước lượng, rồi biểu đồ chấm.

**lec09-s07-13.** Thay cột «Các cỡ» bằng **thanh ghi số thùng mỗi cỡ**, giống phép cộng nhị phân mà s04-04 đã gợi. Bốn cột cỡ 1, 2, 4, 8 (thêm cỡ 16 cho câu b), mỗi hàng ghi số thùng:
- bắt đầu: 1, 2, 2, 1
- r+1: 2, 2, 2, 1
- r+2: 3 → 1 nhớ sang cỡ 2 → 3 → 1 nhớ sang cỡ 4 → 3 → 1 nhớ sang cỡ 8 → 2, dừng. Mỗi lần nhớ vẽ một mũi tên cong.
- r+3: 2, 1, 1, 2
- (b): cỡ 8 thành 3 → 1 nhớ sang cỡ 16.

Hiện mỗi hàng ở một lượt bấm, trong đó hàng r+2 hiện từng lần nhớ.

**Mọi trang câu hỏi (s07-01, s07-03, s07-06, s07-08, s07-10, s07-12).** Thêm một câu đoán nhanh như mạch 2–5 đã làm, ví dụ:
- s07-06: «Hàm nào báo 1 dù d = 7?»
- s07-08: «Có biến nào báo đúng 21 không?»
- s07-12: «Tại r+2 gộp mấy lượt: 1, 2 hay 3?»

---

## Ngân sách trang (NT-DSFA-16)

Mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang, đúng bằng trần**. Mạch 7 có 14 trang. Nếu mạch 7 cũng tính vào phần giảng thì tổng đã vượt trần. Cách nào cũng vậy, **mọi đề xuất trên đều sửa ngay trong trang hiện có, số trang tăng thêm là 0**:
- Lưới 9×9 thay biểu thức cặp (s07-02).
- Biểu đồ chấm chiếm chỗ của bảng phụ (s07-09).
- Thanh ghi thay cột «Các cỡ» (s07-13).
- Câu (k = 13) chỉ là một hàng bảng (s07-11).
- Dải bit đặt trên s07-12, thay khoảng trắng dưới các gạch đầu dòng.

Nếu tác giả vẫn muốn một trang hình riêng cho chuỗi gộp DGIM, cần **gộp s07-03 vào s07-04**: đề 09.15 đặt ở đầu trang, lời giải hiện ở lượt bấm 1. Như vậy câu hỏi vẫn đi trước lời giải, và tổng số trang của mạch giữ ở 14.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,0 |

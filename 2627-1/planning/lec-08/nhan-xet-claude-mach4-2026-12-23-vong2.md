# Nhận xét của Claude CLI (thay Codex): mạch 4 "Lọc thành viên: bộ lọc Bloom", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec08-s04-00, lec08-s04-01, lec08-s04-02, lec08-s04-03, lec08-s04-04, lec08-s04-05, lec08-s04-06, lec08-s04-07, lec08-s04-08, lec08-s04-09, lec08-s04-10, lec08-s04-11, lec08-s04-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Lọc thành viên: bộ lọc Bloom" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec08-s04-00, lec08-s04-01, lec08-s04-02, lec08-s04-03, lec08-s04-04, lec08-s04-05, lec08-s04-06, lec08-s04-07, lec08-s04-08, lec08-s04-09, lec08-s04-10, lec08-s04-11, lec08-s04-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: Mạch 4 — Lọc thành viên: bộ lọc Bloom (lec08-s04-00 … lec08-s04-12)

**Tóm tắt.** So với nhận xét trước, bản này sửa rất ít.

- **Thay đổi đáng kể nhất ở lec08-s04-01.** Bất đẳng thức đếm giờ viết thành 2^{130m} > 2^{8m}. Nhìn số mũ, sinh viên đọc được ngay: muốn lưu đúng S thì cần cỡ 130 bit mỗi địa chỉ, mà ta chỉ có 8.
- **lec08-s04-11 có thêm câu kết luận** "p(k) đủ để định cỡ", nhưng đây là một kết luận khác với kết luận đã đề nghị.
- **10/12 đề xuất trước chưa được thực hiện.** Còn thiếu: lý do dùng nhiều hàm băm, bước lấy dư trong ví dụ, đáp án bị lộ ở lec08-s04-06, việc tách cài đặt khỏi chi phí, trường hợp trung bình, hiện dần hình ở lec08-s04-10, ẩn lời giải bài tập và trang cải tiến.
- **Ngoài ra có một lỗi mới.** Mã giả ở lec08-s04-04 mâu thuẫn với dòng lưu ý và bảng chi phí ở lec08-s04-07.
- **Số trang** vẫn 13, tổng phần giảng vẫn 72 (15 + 13 + 15 + 13 + 9 + 7).

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1 đã có bài toán lọc thư: danh sách cho phép S gồm m = 10⁹ địa chỉ, mỗi địa chỉ 160 bit, nhưng chỉ có 1 GB = 8·10⁹ bit, tức 8 bit cho mỗi địa chỉ. Trang lec08-s04-01 đếm: số danh sách S có thể có ít nhất 2^{130m}, còn 1 GB chỉ có 2^{8m} trạng thái. Vậy hai danh sách khác nhau phải dùng chung một trạng thái, và với địa chỉ thuộc danh sách này mà không thuộc danh sách kia, bộ lọc trả lời sai cho một trong hai. Vì phải sai ở đâu đó, ta chọn phía sai: không bao giờ loại thư hợp lệ, chấp nhận cho qua nhầm vì đĩa sửa được. Mạch đi theo thứ tự:

1. "Buộc phải sai";
2. bộ lọc Bloom: định nghĩa, mã giả, ví dụ trên mảng 11 bit;
3. chi phí;
4. chứng minh không âm giả;
5. tính xác suất dương giả bằng mô hình phi tiêu;
6. bài tập cho thấy xóa bit làm hỏng bảo đảm.

Những chỗ chưa kể lại được:

- **lec08-s04-01 (nhẹ hơn bản trước):** con số 130 = log₂(2^160/10⁹) ≈ 160 − 30 không có trên trang. Sinh viên quen 10³ ≈ 2¹⁰ tự suy ra được. Câu "130 bit mỗi địa chỉ, ta có 8" phải tự rút ra từ số mũ. Bất đẳng thức C(N, m) ≥ (N/m)^m cũng không có một chữ giải thích. Ký hiệu n chưa được gọi tên ("số bit") trên trang.
- **Không rút ra được từ trang chiếu (lec08-s04-00, lec08-s04-03):** trang tiêu đề có từ khóa "nhiều hàm băm", nhưng không trang nào cho biết vì sao k > 1 tốt hơn k = 1.

### 2. Các phương pháp và thuật toán

**(a) XÂY-BLOOM (lec08-s04-04, lec08-s04-05)**
- *Ý tưởng một câu:* mỗi địa chỉ hợp lệ để lại dấu vết là k bit bật lên trong một mảng chung.
- *Từng bước:* mảng bắt đầu toàn 0. Với mỗi địa chỉ, tính k vị trí bằng k hàm băm rồi bật các bit đó. Bit đã là 1 thì giữ nguyên. Ví dụ: ba khóa 25, 159, 585 chỉ bật 5 bit thay vì 6, vì 159 và 585 cùng dùng bit 7.
- *Vì sao giải được vấn đề:* bộ nhớ là n bit, không phụ thuộc độ dài địa chỉ.
- *Khác cách trước:* mạch 2 và 3 giữ lại bản ghi (mẫu); ở đây chỉ giữ bit, và sai số là sai một phía chứ không phải sai do lấy mẫu.

**(b) KIỂM-TRA-BLOOM (lec08-s04-04, lec08-s04-06)**
- *Ý tưởng:* khóa lạ chỉ lọt khi cả k bit của nó đều là 1.
- *Từng bước:* lần lượt đọc k vị trí của địa chỉ hỏi. Gặp bit 0 thì dừng và loại. Đọc hết mà toàn 1 thì cho qua. Ví dụ: 118 gặp bit 3 = 0 nên bị loại. 29 đọc bit 7 và bit 2, cả hai là 1 do khóa khác bật, nên lọt (dương giả). 159 được cho qua đúng.
- *Vì sao không âm giả (lec08-s04-08):* lúc xây, địa chỉ hợp lệ đã bật đủ k bit của mình; bit không bao giờ bị tắt; lúc hỏi lại đọc đúng các bit đó.
- **Không rút ra được từ trang chiếu (lec08-s04-03, lec08-s04-11):** vì sao dùng k > 1. Trang lec08-s04-03 chỉ nói "k > 1: cả k bit 1". Trang lec08-s04-11 có hai con số 11,75% (k = 1) và 4,89% (k = 2) nhưng không bình luận. Mặt trang không nói đến sự đánh đổi: khóa lạ phải trúng nhiều bit 1 hơn, nhưng mảng cũng đầy hơn.

**(c) Hàm băm của ví dụ (lec08-s04-05, lec08-s04-06)**
- *Cách làm:* ghép các chữ số nhị phân ở vị trí lẻ thành h₁, ở vị trí chẵn thành h₂, rồi lấy dư cho 11.
- *Kể lại được:* với 25, ô phóng to cho đủ chữ số và vị trí để tự ghép thành 5 và 2. Riêng trên ảnh không có dòng "101₂ = 5, 10₂ = 2".
- **Không rút ra được từ trang chiếu (lec08-s04-05):** vì sao h₂(159) = 0 và h₂(585) = 7. Đây chính là hai chỗ phép lấy dư có tác dụng (1011₂ = 11 → 0; 10010₂ = 18 → 7), nhưng trang chỉ ghi kết quả.
- **Không rút ra được từ trang chiếu (lec08-s04-06):** 118 và 29 không có dạng nhị phân, nên không tự kiểm được (3, 5) và (7, 2).

**(d) Mô hình phi tiêu (lec08-s04-09)**
- *Ý tưởng:* coi km lần băm là km phi tiêu ném đều, độc lập vào n ô; ô nào trúng thì thành bit 1.
- *Kể lại được:* hình 6 phi tiêu trúng 5 ô (trùng bit 7). Mảng ví dụ có X = 5, gần E[X] ≈ 4,79.
- **Không rút ra được từ trang chiếu (lec08-s04-09):** vì sao được thay hàm băm cố định bằng phi tiêu ngẫu nhiên. Trang không nói đây là một giả thiết về hàm băm.

**(e) Ba mức của xác suất dương giả (lec08-s04-10, lec08-s04-11)**
- *Ý tưởng:* tính xác suất lọt trên một mảng "có mật độ trung bình" sẽ ra thấp hơn xác suất lọt thật, vì hàm lũy thừa lồi.
- *Kể lại được:* các chấm đặc nằm trên đường cong, cao hơn các chấm rỗng trên tiếp tuyến. Ô phóng to cho thấy p_FP ≈ 0,195 cao hơn q² ≈ 0,190.
- **Không rút ra được từ trang chiếu (lec08-s04-10):** vì sao trung bình các chấm rỗng đúng bằng q², và các tỷ lệ 5%, 29%, 47%, 19% lấy từ đâu.

**(f) Gỡ khóa bằng cách xóa bit (lec08-s04-12)**
- *Kể lại được:* xóa bit 7 và bit 0 thì 585 mất bit 7, thành âm giả. Bài tập vi phạm giả thiết (1) của Định lý 08.25.
- **Không rút ra được từ trang chiếu:** cách nào gỡ được khóa. Mạch không có cải tiến.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| C(N, m) ≥ (N/m)^m ≈ 2^{130m} > 2ⁿ = 2^{8m} (lec08-s04-01) | (1) đếm số cách chọn S (m địa chỉ trong N = 2¹⁶⁰). (2) đếm số nội dung khác nhau của n bit nhớ. Số mũ chia cho m là số bit mỗi địa chỉ: cần 130, có 8. Vì (1) > (2), hai tập dùng chung một trạng thái, nên có một câu trả lời sai. | Vì sao C(N, m) ≥ (N/m)^m; 130 = 160 − log₂10⁹; n chưa được gọi tên. **lec08-s04-01** (nhẹ) |
| k = 1: bit 1 ≤ 1/8, lọt ≤ 1/8 (lec08-s04-03) | m khóa bật nhiều nhất m bit trong 8m, nên tối đa 1/8 mảng là bit 1. Vị trí của khóa lạ rơi đều, nên trúng bit 1 với xác suất ≤ 1/8. | Trang không nhắc lại n = 8m. Với k > 1 không có con số nào nên không thấy được lợi ích. **lec08-s04-03** |
| Bảng chi phí: xây km, n + km; loại ở lượt i: i; cho qua: k (lec08-s04-07) | Xây: xóa trắng n bit, rồi mỗi khóa băm và ghi k lần. Kiểm tra dừng ở bit 0 đầu tiên. | Trung bình bao nhiêu phép cho một khóa lạ. Vì sao loại ở lượt i chỉ tốn i phép băm, trong khi BĂM-K ở mã giả trả cả k giá trị. **lec08-s04-07** |
| Pr[B[c] = 0] = (1 − 1/n)^{km}, q = 1 − … (lec08-s04-09) | (1) là xác suất một phi tiêu tránh ô c. (2) là số phi tiêu. Ô c còn 0 khi mọi phi tiêu đều tránh nó. q là xác suất ô c thành 1. | E[X] = n·q không được viết ra (4,79 = 11 × 0,4355 phải tự nhân). q là "mật độ bit 1" chỉ được gợi qua tiêu đề. **lec08-s04-09** |
| p(k) ≤ q^k ≤ p_FP = E[(X/n)^k] (lec08-s04-10) | (3): cố định một mảng có X bit 1, mỗi vị trí của khóa lạ trúng bit 1 với X/n, nên lọt với (X/n)^k; lấy trung bình trên mọi mảng. (2): lọt trên một mảng có mật độ đúng bằng q. (1): thay (1 − 1/n)^{km} bằng e^{−km/n}. | Nhãn "mảng trung bình" và "trung bình mảng" gần trùng chữ. Không có nguồn của 5/29/47/19%. Điểm E[X] không có nhãn trên hình. Vì sao trung bình chấm rỗng bằng q². Vì sao cần dạng mũ: dòng cuối lec08-s04-11 chỉ nói "đủ để định cỡ". **lec08-s04-10** |
| Jensen; 1 − 1/n ≤ e^{−1/n}; Var X ≤ n/4 ⇒ p_FP ≤ q^k + k/(2√n) (lec08-s04-11) | Hàm lồi nên trung bình của hàm ≥ hàm của trung bình. Mỗi phi tiêu tránh ô c với xác suất không quá e^{−1/n}. | Vì sao Var X ≤ n/4, và từ phương sai suy ra k/(2√n) bằng cách nào. Với k = 1 thì p_FP = q đúng bằng, nhưng trang lại ghi một khoảng. **lec08-s04-11** |

**Kết luận mục Kể lại.** Ý 1 gần đủ. Ý 2 thiếu hai mắt xích: lý do dùng nhiều hàm băm và cách tính hàm băm ví dụ. Ý 3 không làm đầy đủ được ở lec08-s04-10 và lec08-s04-11.

---

## Đối chiếu với nhận xét trước

| # | Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|---|
| 1 | Gộp lec08-s04-01 với lec08-s04-02; hình "chuồng bồ câu" thay sơ đồ luồng | **Chưa** | lec08-s04-02 vẫn là một trang chỉ có bảng hai hàng, hai phần ba trang trống. Sơ đồ luồng ở lec08-s04-01 vẫn lặp hình ở s01-13. |
| 2 | Diễn giải con số đếm thành "bit mỗi địa chỉ" (lec08-s04-01) | **Một phần, tốt** | Dạng 2^{130m} > 2^{8m} hay hơn đề xuất cũ, vì ý so sánh nằm ngay trong số mũ. Còn thiếu một dòng chữ "≈ 130 bit mỗi địa chỉ; ta có 8" và bước 160 − 30. |
| 3 | Lý do dùng nhiều hàm băm; hình k = 3 lệch với ví dụ k = 2 (lec08-s04-03) | **Chưa** | Dòng "k > 1: cả k bit 1" chỉ nhắc lại định nghĩa. Hình vẫn dùng k = 3 và không ghi chú. |
| 4 | Nối mã giả với khuôn ba thủ tục của mạch 1 (lec08-s04-04) | **Chưa** | |
| 5 | Hiện bước lấy dư / bảng vết chạy (lec08-s04-05) | **Chưa** | |
| 6 | Không lộ đáp án; ô "không đọc"; nhãn "bit 2: 25"; nối với s01-14 (lec08-s04-06) | **Chưa** | Lớp hình thứ hai vẫn hiện "cho qua ✗" trước câu hỏi và trước lời giải ở bấm 4. |
| 7 | Tách cài đặt khỏi chi phí; gắn nhãn tốt nhất / xấu nhất / trung bình (lec08-s04-07) | **Chưa** | Tiêu đề trang ghi đúng là "Cài đặt và chi phí", nhưng vẫn không có điểm cài đặt thật nào. |
| 8 | Viết E[X] = n·q; nói rõ mô hình phi tiêu là giả thiết (lec08-s04-09) | **Chưa** | Tiêu đề "cần mật độ bit 1" có nêu được động cơ, đây là điểm tốt. |
| 9 | Đổi nhãn (2)/(3), hiện dần hình, ghi nguồn các %, lý do dùng dạng mũ (lec08-s04-10) | **Chưa** | Trang không có lượt bấm nào. Nhãn giữ nguyên. |
| 10 | Đưa kết luận về k lên đầu; giải thích Var X (lec08-s04-11) | **Một phần, lệch ý** | Đã có câu kết luận cuối trang, nhưng nói về độ khít của hai cận ("p(k) đủ để định cỡ"), không phải "thêm một hàm băm giảm dương giả hơn hai lần". Bước 4 vẫn không giải thích. |
| 11 | Ẩn lời giải sau một lượt bấm; hình trước và sau khi gỡ; câu dẫn sang cải tiến (lec08-s04-12) | **Chưa** | |
| 12 | Trang cải tiến: bộ lọc Bloom đếm (bù bằng trang gộp ở #1) | **Chưa** | |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-13, s01-14, s01-15 | Đúng quy tắc. Ứng dụng (Cassandra, RocksDB: "vắng thì không đọc tệp") chỉ nêu một lần ở mạch 1; mạch 4 không lặp lại. |
| Tính chất bài toán (có chứng minh) | lec08-s04-01, lec08-s04-02 | Đúng chỗ, phần chứng minh đếm đã rõ hơn. **Lệch:** ý "loại nhầm mất thư, cho qua nhầm tra đĩa" xuất hiện ba lần liền: phụ đề lec08-s04-00, sơ đồ cùng dòng cuối của lec08-s04-01, và bảng ở lec08-s04-02. Sơ đồ lặp s01-13. lec08-s04-02 chiếm cả một trang cho hai hàng bảng. |
| Ý tưởng | lec08-s04-03 | Có, nhưng **thiếu lý do của k > 1**, và hình k = 3 lệch với ví dụ k = 2. |
| Mã giả (hàm con có tên, gọi lại) | lec08-s04-04 | Đạt về hình thức: BĂM-K, ĐẶT-BIT, ĐỌC-BIT đều có tên và được gọi lại. **Lệch mới:** BĂM-K trả cả danh sách h₁(y), …, h_k(y), tức là băm đủ k lần trước khi đọc bit nào. Điều này mâu thuẫn với "gặp bit 0 thì không băm tiếp" và cột "loại ở lượt i: i phép băm" ở lec08-s04-07. Bất biến đặt ngay ở trang mã giả; chấp nhận được vì lec08-s04-08 dùng lại. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec08-s04-05, lec08-s04-06 | Đúng vị trí, hiện dần theo bốn lượt. **Lệch:** lec08-s04-06 lộ đáp án ở lượt 2. Ví dụ thiếu bước lấy dư (lec08-s04-05) và dạng nhị phân của 118, 29 (lec08-s04-06). |
| Cài đặt (điểm cần lưu ý, không có mã) | lec08-s04-07 | **Lệch:** trang này thực chất là bảng chi phí, phần việc của bước đánh giá. Điểm cài đặt duy nhất trùng với mã giả và lại mâu thuẫn với nó. |
| Đánh giá: bất biến và cách giữ | lec08-s04-08 | Đạt. **Lệch thứ tự:** chi phí (lec08-s04-07) đứng trước tính đúng. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec08-s04-07 | **Thiếu nhãn** tốt nhất / xấu nhất. **Thiếu hẳn trường hợp trung bình** cho khóa lạ. |
| Đánh giá: xác suất dương giả | lec08-s04-09 → lec08-s04-11 | Đủ và chặt chẽ. **Lệch:** chuỗi bất đẳng thức không có nhãn mệnh đề, trong khi mạch 7 (s07-09, s07-13) trích "Mệnh đề 08.27". Hai trang không hiện dần. Kết luận về k không được rút ra. |
| Cải tiến (vòng rút gọn) | — | **Thiếu.** Chỗ yếu "không gỡ được khóa" đã lộ ra ở bài tập nhưng không có cải tiến. Mạch 5 chỉ chỉnh tham số. |
| Bài tập cuối mạch | lec08-s04-12 | Chọn bài tốt. **Lệch:** lời giải hiện cùng lúc với câu hỏi. |

---

## Vấn đề mới phát hiện ở bản này

1. **Mã giả mâu thuẫn với lưu ý cài đặt (lec08-s04-04 ↔ lec08-s04-07).** "với c trong BĂM-K(y)", với BĂM-K(v) trả h₁(v), …, h_k(v), nghĩa là băm đủ k lần rồi mới đọc. Sinh viên đối chiếu bảng chi phí sẽ hỏi: sao loại ở lượt 1 lại chỉ tốn 1 phép băm?
2. **Nhãn mệnh đề bị thiếu (lec08-s04-10).** Mạch 7 trích "Mệnh đề 08.27" hai lần, nhưng không trang nào của mạch 4 mang nhãn này.
3. **Trường hợp k = 1 bị che (lec08-s04-11).** Với k = 1, (X/n) là hàm bậc nhất nên p_FP = E[X/n] = q **đúng bằng**. Jensen chỉ cho chênh lệch từ k ≥ 2. Ghi khoảng [0,117503; 0,117509] làm mất một ví dụ rất trực quan về vai trò của độ lồi.
4. **Chú giải mẫu gạch chỉ có ở lec08-s04-05.** Sang lec08-s04-06, các ô gạch không còn chú giải "gạch nào là khóa nào". Ô "bit 2" của 25 vì thế không đọc ra được.

---

## Đề xuất theo trang

**Ngân sách trang:** gộp lec08-s04-02 vào lec08-s04-01 (−1), thêm một trang cải tiến (+1). Mạch 4 vẫn 13 trang, phần giảng vẫn 72.

### lec08-s04-01 nhận thêm nội dung của lec08-s04-02 (bỏ lec08-s04-02, −1 trang)
- Giữ công thức. Thêm nhãn "n: số bit" cạnh n = 8·10⁹.
- Thêm một dòng chữ: "log₂(N/m) = 160 − log₂10⁹ ≈ 160 − 30 = 130: lưu đúng S cần ≈ 130 bit mỗi địa chỉ; ta có 8."
- **Thay sơ đồ luồng** (lặp s01-13) bằng bảng hai hàng âm giả / dương giả của lec08-s04-02. Giữ cột "Sửa được?" và hai ô viền đậm. Bảng mang đủ thông tin của sơ đồ, lại có tên gọi âm giả / dương giả.
- Giữ dòng cuối "Loại phải luôn đúng; cho qua được sai".

### lec08-s04-03 — lý do dùng nhiều hàm băm, chỉ cần số học (không thêm trang)
Thay dòng "k = 1: …; k > 1: cả k bit 1" bằng một bảng nhỏ bốn cột, hiện theo từng hàng. Giả thiết: k vị trí của khóa lạ đều và độc lập.

| k | bit 1 tối đa | mật độ ≤ | lọt ≤ |
|---|---|---|---|
| 1 | m | 1/8 | 0,125 |
| 2 | 2m | 1/4 | 1/16 ≈ 0,063 |
| 3 | 3m | 3/8 | ≈ 0,053 |
| 4 | 4m | 1/2 | ≈ 0,063 |

Thêm câu chốt: "Thêm hàm băm: phải trúng thêm một bit 1 (lọt giảm), nhưng mảng đầy hơn (lọt tăng); k tốt nhất: mạch 5."

Cận này đúng với mọi mảng, không cần mô hình phi tiêu. Nó cho sinh viên thấy trước dáng "giảm rồi tăng" của s05-01. Hình: ghi "hình: k = 3", hoặc vẽ lại với k = 2 cho khớp ví dụ.

### lec08-s04-04 — sửa mâu thuẫn và nối với khuôn chung
- Thay BĂM-K bằng **BĂM(v, i): trả h_i(v)**. XÂY-BLOOM gọi `với i = 1..k: ĐẶT-BIT(B, BĂM(v, i))`. KIỂM-TRA-BLOOM gọi `với i = 1..k: nếu ĐỌC-BIT(B, BĂM(y, i)) = 0: trả "loại"`. Hàm con vẫn có tên và được gọi lại; việc dừng sớm nằm ngay trong mã giả.
- Thêm một dòng chú thích: "Khuôn mạch 1: khởi tạo B ← 0; cập nhật = ĐẶT-BIT cho mỗi v ∈ S; trả lời = KIỂM-TRA-BLOOM."

### lec08-s04-05 — hiện bước lấy dư
Mỗi lượt bấm thêm một dòng vết dưới mảng:
- Lượt 1: "25: lẻ 101₂ = 5, chẵn 10₂ = 2". Ghi kết quả này cả vào ô phóng to.
- Lượt 2: "159 = 1001 1111₂: lẻ 0111₂ = 7; chẵn 1011₂ = 11 → **11 mod 11 = 0**".
- Lượt 3: "585: lẻ 01001₂ = 9; chẵn 10010₂ = 18 → **18 mod 11 = 7**: bit 7 đã là 1".

Hai phép lấy dư nên tô màu để sinh viên thấy bước "lấy dư cho 11" thật sự có tác dụng.

### lec08-s04-06 — không lộ đáp án, tự kiểm được hàm băm
- Đổi thứ tự hỏi thành **118 → 159 → 29**, để câu đố (dương giả) nằm ở cuối:
  - Lượt 1: "118 = 1110110₂ → (3, 5)". Bit 3 = 0, ô bit 5 tô xám kèm nhãn "không đọc", rồi "loại ✓".
  - Lượt 2: "159 → (7, 0)", cho qua ✓.
  - Lượt 3: "29 = 11101₂ → (7, 2)". Chỉ hiện hai ô bit 1 với nhãn "bit 7: 159, 585; bit 2: 25". **Chưa** hiện kết quả. Câu hỏi hiện ở lượt này.
  - Lượt 4: "cho qua ✗: dương giả", lời giải, và một dòng nối với s01-14: "đầu ra đúng: loại; đĩa sửa".
- Lặp lại chú giải mẫu gạch (25 / 159 / 585) ở góc trang.

### lec08-s04-07 — chỉ giữ điểm cài đặt (không đổi số trang)
1. Mảng bit đóng gói 8 bit một byte: vị trí c nằm ở byte ⌊c/8⌋, bit c mod 8. Như vậy 8·10⁹ bit = đúng 1 GB.
2. Sinh k hàm từ hai hàm băm: h_i = h₁ + i·h₂ mod n. Chỉ cần băm khóa hai lần.
3. Hạt giống của hàm băm chọn một lần, dùng chung cho mọi máy (như s02-09). Đổi hạt giống thì phải xây lại.
4. Không xóa bit. Danh sách đổi thì xây mảng mới ở nền rồi tráo vào, hoặc dùng bộ lọc đếm (trang cải tiến).
5. Xây xong mới nhận truy vấn.

Bảng chi phí chuyển sang lec08-s04-08.

### lec08-s04-08 — tính đúng, rồi chi phí
- Nửa trên: giữ định lý và hai bước chứng minh.
- Nửa dưới (trang đang trống) đặt bảng chi phí có nhãn:
  - **Tốt nhất:** 1 phép băm, 1 phép đọc (bit 0 ngay lượt đầu).
  - **Xấu nhất:** k phép. Trường hợp này xảy ra với mọi y ∈ S và mọi dương giả.
  - **Xây:** km phép băm; n + km phép đọc, ghi.
  - **Bộ nhớ:** n bit, không phụ thuộc độ dài khóa.
- Đặt bảng sau định lý thì thứ tự khớp với "bất biến → thời gian, bộ nhớ".

### lec08-s04-09 — viết rõ E[X] và trường hợp trung bình
- Dòng số liệu sửa thành: "n = 11, km = 6: q ≈ 0,4355; **E[X] = n·q** ≈ 4,79 (mảng ví dụ: X = 5); khóa lạ đọc trung bình ≈ 1 + q ≈ 1,44 bit (k = 2); lọc thư, k = 2: ≈ 1,22." Thế là đủ hàng "trung bình" của phần đánh giá.
- Thêm vào dòng "Mô hình": "giả thiết về hàm băm: hàm băm tốt coi như ném đều; mảng ví dụ là một lần ném".

### lec08-s04-10 — đổi nhãn, gắn tên mệnh đề, hiện dần
- Gắn nhãn **Mệnh đề 08.27** cho chuỗi bất đẳng thức.
- Đổi nhãn:
  - (1) "dạng mũ: chỉ phụ thuộc k và n/m (định cỡ ở mạch 5)";
  - (2) "lọt trên một mảng có mật độ đúng bằng q";
  - (3) "lọt trung bình trên mọi mảng".
- Hiện hình qua bốn lượt bấm:
  1. Đường cong (X/11)².
  2. Bốn chấm đặc, cỡ theo Pr[X], kèm một dòng nguồn: "X = 6: 6 phi tiêu vào 6 ô khác nhau: 11·10·9·8·7·6/11⁶ ≈ 19%".
  3. Tiếp tuyến tại điểm có nhãn **E[X] ≈ 4,79** cùng các chấm rỗng, chú thích: "đường thẳng: trung bình chấm rỗng = giá trị tại E[X] = q²".
  4. Ô phóng to, chú thích: "đường cong nằm trên tiếp tuyến → trung bình chấm đặc p_FP ≥ q²". Kèm dòng kiểm: "0,05·(3/11)² + 0,29·(4/11)² + 0,47·(5/11)² + 0,19·(6/11)² ≈ 0,195".

### lec08-s04-11 — kết luận lên đầu, hiện dần bốn bước
- Dòng đầu trang: "Lọc thư: k = 1: p_FP = q ≈ 11,75% (đúng bằng: X/n bậc nhất, Jensen không chênh); k = 2: ≈ 4,89%: thêm một hàm băm, dương giả giảm hơn hai lần."
- Bốn bước hiện theo bốn lượt bấm. Bước 4 thêm nửa câu: "mỗi bit 0/1 có phương sai ≤ 1/4, các bit tương quan âm nên Var X ≤ n/4; (X/n)^k có độ dốc ≤ k nên |p_FP − q^k| ≤ k·√(Var X)/n ≤ k/(2√n)."
- Giữ dòng cuối "Hai cận cách nhau 1,1·10⁻⁵: p(k) đủ để định cỡ".

### Trang mới (đặt sau lec08-s04-11, trước bài tập): Cải tiến — bộ lọc Bloom đếm (+1 trang)
Trang đi theo vòng rút gọn:
- **Động cơ:** danh sách cho phép thay đổi (địa chỉ bị thu hồi), nhưng xóa bit vi phạm giả thiết (1) của Định lý 08.25.
- **Ý tưởng:** mỗi ô là một bộ đếm 4 bit, ghi số lần ô được đặt. Ô "là 1" khi bộ đếm > 0.
- **Mã giả:**
  - THÊM(v): với i = 1..k, C[BĂM(v, i)] += 1;
  - GỠ(v), chỉ gọi khi v ∈ S: với i = 1..k, C[BĂM(v, i)] −= 1;
  - KIỂM-TRA: gặp C = 0 thì loại.
- **Bất biến:** C[c] = số cặp (v, i), v trong S hiện tại, có BĂM(v, i) = c. Nhờ vậy vẫn không có âm giả sau khi gỡ.
- **Hình:** 11 bộ đếm sau khi xây ba khóa: 1 0 1 0 0 1 0 **2** 0 1 0. Ô 7 bằng 2, chú thích "159, 585".
- **Độ phức tạp:** mỗi thao tác ≤ k phép; bộ nhớ gấp 4. Với 1 GB thì chỉ còn 2·10⁹ bộ đếm, 2 bộ đếm mỗi địa chỉ, nên p(1) = 1 − e^{−1/2} ≈ 39%, so với 4,9% của Bloom thường với k = 2. Đó là giá phải trả để gỡ được khóa.

### lec08-s04-12 — bài tập so sánh hai cách gỡ
- Giữ (a), (b), (c). Thêm câu (d): "Trên bộ lọc đếm, gỡ 159: bộ đếm mới? 585, 29?" Lời giải (d): ô 7 còn 1, ô 0 về 0; 585 vẫn cho qua; 29 vẫn cho qua (dương giả không mất đi).
- Lời giải hiện sau một lượt bấm.
- Thêm hình hai mảng: trước và sau khi xóa bit 7, 0. Ô 7 bị gạch, nhãn "585 cũng cần bit 7".

---

## Chấm điểm

Lý do chấm: mục Kể lại như sinh viên chưa đầy đủ. Còn thiếu lý do của k > 1 (lec08-s04-03), bước lấy dư (lec08-s04-05) và nguồn gốc các số ở lec08-s04-10, lec08-s04-11. Vì vậy hai tiêu chí đầu và "Liên kết ví dụ–toán" không thể từ 9 trở lên.

- **Ý đồ của mạch** nhích lên nhờ lec08-s04-01.
- **Từ lý thuyết đến thuật toán** giảm nhẹ vì mâu thuẫn BĂM-K và vì trang cài đặt vẫn không có điểm cài đặt thật.
- **Các tiêu chí còn lại** giữ nguyên, vì phần lớn đề xuất chưa được thực hiện.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

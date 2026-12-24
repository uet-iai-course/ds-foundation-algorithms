# Nhận xét của Claude CLI (thay Codex): mạch 4 "Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad`; 12 trang (lec03-s04-00, lec03-s04-01, lec03-s04-02, lec03-s04-03, lec03-s04-04, lec03-s04-05, lec03-s04-06, lec03-s04-07, lec03-s04-08, lec03-s04-09, lec03-s04-10, lec03-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tính trên đồ thị lớn: một vòng MapReduce" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec03-s04-00, lec03-s04-01, lec03-s04-02, lec03-s04-03, lec03-s04-04, lec03-s04-05, lec03-s04-06, lec03-s04-07, lec03-s04-08, lec03-s04-09, lec03-s04-10, lec03-s04-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 4 «Tính trên đồ thị lớn: một vòng MapReduce» (lec03-s04-00 … s04-11): nhận xét bản sau chỉnh sửa (vòng 3)

## Tóm tắt

**Vòng này sửa ít.** Đối chiếu với `nhan-xet-truoc.md`, chỉ có bốn chỗ thay đổi, cả bốn đều là sửa chữ:
- s04-09: dòng Mô hình nay định nghĩa B_buf là «bộ đệm đọc». Lỗi «B_buf chưa định nghĩa» đã hết.
- s04-07, hàng «bậc ra toàn đồ thị»: chữ đổi thành «chia cạnh A: bậc 2, 1; tổng 6/5». Rõ hơn «bậc 1 và 2» của bản trước, nhưng vẫn không nói khi nào cạnh của A bị chia.
- s04-07, hàng «mỗi vòng một công việc»: chữ đổi thành «vòng ngoài đo Δ, dừng». Sinh viên biết Δ thuộc vòng ngoài, nhưng chưa biết vòng ngoài ở đâu và tốn bao nhiêu.
- s04-07, hàng nút cụt: có dạng bản ghi «giữ (j, 0, [ ])», nên biết phải giữ gì.

**Có một chỗ lùi.** Ở s04-09, định nghĩa q nay chỉ còn «khóa phân biệt». Bản trước có thêm «cộng qua tác vụ». Đọc theo nghĩa mới, hai tác vụ trên bốn trang chỉ có 4 khóa phân biệt, tức 48 byte. Thế nhưng bảng ngay dưới ghi «96 (2)».

**Vẫn chưa sửa:**
- Mâu thuẫn giữa «δ: một lượt đọc L» (s04-04) và I ở s04-09: I không tính lượt đọc này.
- Hàng φ ở s04-07: số 1/4 tình cờ bằng φ(1/4), và trang không nói «c bị cộng hai lần».
- Không có trang tính chất «cộng ở đâu cũng được, hoàn tất một lần».
- Không có ví dụ nào cho thấy cặp khởi tạo cứu một trang.
- Bất biến vẫn ở dạng trạng thái cuối.
- Chi phí thiếu số phép toán và thiếu tên các trường hợp tốt nhất, xấu nhất.
- s04-10: vạch B_max vẫn cắt qua thanh H.
- s04-11 chưa có mã bài tập.

Những chỗ còn lại phần lớn là chỗ «thiếu một hình hoặc một ví dụ», không phải «thiếu một câu». Chính vì vậy vòng sửa chữ này không đụng tới chúng.

**Ngân sách trang:** 13 + 13 + 14 + 12 + 12 + 8 = 72 trang, đúng bằng trần. Thêm trang nào cũng phải gộp hoặc bỏ một trang khác.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 3 em đã có PageRank: mỗi vòng, mỗi trang lấy tổng phần điểm nhận theo liên kết, nhân β rồi cộng phần chung c. Với một tỷ trang và mười tỷ liên kết, s01-12 và s01-13 cho thấy ma trận không lưu nổi, còn hai véc-tơ (16n byte) đã vượt B_max. Vì vậy mỗi vòng phải chạy thành một công việc MapReduce.

Phần này đi theo thứ tự:
1. lưu đồ thị gọn bằng danh sách liên kết ra;
2. sửa phép nhân ma trận–véc-tơ của Bài 02 ở ba điểm;
3. viết mã giả và chạy tay trên bốn trang;
4. xem các lưu ý cài đặt, tính đúng và số byte;
5. thấy rằng với một tỷ trang, một tác vụ vẫn không giữ nổi r cùng mảng tổng. Đây là lý do cần mạch 5.

**Chỗ hở:**
- Chữ «tạm thời» ở s04-04 không nói tạm bỏ ràng buộc nào, cũng không nói đến đâu thì trả lại. Em chỉ nối được nhờ nhớ vạch B_max ở s01-13 và đọc tiêu đề s04-10.
- Hình thang byte ở s04-02 không có vạch B_max, nên nhãn «giả thiết: giữ cả r» không cho em thấy đó là một giả thiết *sai*.
- Phần này không nhắc lại bài toán. Trang đầu tiên vào thẳng định nghĩa, nên em phải tự nhớ s01-12.

### 2. Các phương pháp và thuật toán

**a) Danh sách liên kết ra** (s04-01, s04-02)
- **Ý tưởng:** không lưu ma trận. Mỗi trang nguồn chỉ ghi bậc ra và danh sách đích; ô khác 0 của cột suy ra được, bằng 1 chia bậc ra.
- **Cách làm:** mỗi nguồn một dòng (A, 3, B, C, D), xếp theo thứ tự nguồn. Dòng của A cho biết cột A của M₀ có ba ô 1/3.
- **Vì sao giải được:** 4,4·10¹⁰ byte so với 8·10¹⁸ byte. Danh sách lại chia nhỏ được và đọc dần được (nhãn «L: chia, đọc dần»).
- **Khác Bài 02:** Bài 02 đọc từng bộ ba (i, j, giá trị); ở đây đọc cả dòng của một nguồn.
- **Còn hở:**
  - Tên L chỉ xuất hiện trong nhãn hình ở s04-02, không có trong định nghĩa ở s04-01.
  - Vì sao mã nguồn không tốn byte: chú thích «mã nguồn theo thứ tự» quá gọn, em phải đoán.

**b) MỘT-VÒNG-MAPREDUCE** (s04-03 → s04-06)
- **Ý tưởng:** chia điểm tại nguồn, cộng tại đích; mỗi đích được hoàn tất đúng một lần bằng βz + c.
- **Các bước:**
  1. Trước Map, đọc L một lượt để cộng điểm các nút cụt (δ), rồi tính phần chung c.
  2. Mỗi tác vụ Map đọc một phần L. Với mỗi nguồn, nó phát cặp (nguồn, 0), rồi phát cho mỗi đích một cặp mang điểm nguồn chia bậc ra.
  3. Combine cộng các cặp cùng khóa trong một tác vụ.
  4. Hệ thống gom các cặp theo khóa.
  5. Reduce của mỗi trang cộng các giá trị thành z, rồi trả βz + c.
- **Vì sao giải được:** không ai giữ ma trận; L được đọc dần; kết quả 7/20 và 13/60 trùng r¹ ở s03-08.
- **Khác Thuật toán 02.27** (theo bảng ở s04-03):
  - đọc bản ghi của nguồn thay vì từng phần tử;
  - Reduce làm thêm bước hoàn tất;
  - phát cặp khởi tạo thay vì điền hàng vắng.
- Các nhãn chú thích trong mã giả («tổng nút cụt», «phát cặp», «gộp», «hoàn tất») trùng với nhãn trên hình s04-05 và s04-06 và với các hàng ở s04-08. Nhờ vậy em dò được mỗi phần hình ứng với bước nào. Đây là điểm tốt.
- **Còn hở:**
  - *Cặp khởi tạo.* Em kể được bằng lời: «trang không ai trỏ tới thì không có cặp nào mang khóa của nó, Reduce không chạy, trang biến mất». Nhưng trong ví dụ mọi trang đều có liên kết vào, bỏ (A, 0) thì kết quả vẫn y nguyên. Cặp khởi tạo làm việc ở đâu: **không rút ra được từ trang chiếu** (s04-03, s04-05).
  - *Vòng ngoài.* s04-07 nói «vòng ngoài đo Δ, dừng». Nhưng vòng ngoài là PAGERANK của s03-07 với dòng 3 được thay, và Δ cần đọc cả r cũ lẫn r mới (16n byte, vượt B_max nếu giữ trong bộ nhớ): **không rút ra được từ trang chiếu** (s04-04, s04-07).
  - *Chi phí của δ.* s04-04 ghi «δ: một lượt đọc L». Công thức I ở s04-09 chỉ có S_adj + 8n·P_Map. Lượt đọc này tính vào đâu: **không rút ra được từ trang chiếu** (s04-04, s04-09).

**c) Combine** (dòng 5 của s04-04; s04-05, s04-07, s04-08, s04-09)
- **Ý tưởng:** cộng sẵn các cặp cùng khóa trong một tác vụ để gửi ít cặp hơn.
- **Hiệu quả:** 12 cặp còn 8 cặp (144 byte còn 96 byte), đổi lại phải giữ thêm mảng tổng 8n.
- **Vì sao đúng:** đến s04-08 em mới đọc được «kết hợp, giao hoán: tổng giữ». Trước mã giả không có ý tưởng hay điều kiện đúng của Combine.
- **Vì sao không được áp βz + c trong Combine** (s04-07, «A nhận 3/20 + 1/4 = 2/5»):
  - Em đoán được 3/20 = 4/5·1/8 + 1/20.
  - Nhưng em đọc «1/4» là giá trị thô do tác vụ 2 gửi, không nhận ra đó là 4/5·1/4 + 1/20, tình cờ cũng bằng 1/4.
  - Trang không ghi đáp số đúng 7/20 bên cạnh, cũng không nói 2/5 − 7/20 = 1/20, tức c bị cộng hai lần.
  - Sai ở đâu: **không rút ra được từ trang chiếu** (s04-07).

**d) Các lưu ý cài đặt khác** (s04-07)
- **Bậc ra toàn đồ thị** («chia cạnh A: bậc 2, 1; tổng 6/5»):
  - Em tự dựng được: A ghi bậc 2 cho hai đích và bậc 1 cho một đích, nên gửi tổng 1/2 thay vì 1/4, và tổng điểm thành 6/5.
  - Nhưng khi nào và vì sao bản ghi của A bị chia: **không rút ra được từ trang chiếu** (s04-07). Mạch 5 (s05-03) lại nói rất rõ: «ghi 1: A gửi B gấp ba».
- **Bản ghi nút cụt:**
  - Em tính lại được c = 1/20 thay vì 1/10 nhờ s03-06.
  - Vì sao bản ghi của nút cụt có thể bị thiếu thì trang không nói. Lý do là danh sách thường lập từ danh sách cạnh, mà nút cụt không có cạnh ra.

**e) Dải dọc** (nhắc lại Bài 02, s04-10)
- Tác vụ 1 trong ví dụ chỉ cần r_A, r_B nhưng vẫn phải giữ tổng cho cả 4 trang, tức 8n > B_max.
- Vì vậy phải chia cả r lẫn các tổng. Phần này em kể lại được đầy đủ, và hình nối đúng với ví dụ hai tác vụ.

### 3. Các công thức chính

- **Bản ghi (j, d_j, [i₁ … i_{d_j}]):** là cột j của M₀ viết gọn, mỗi ô 1/d_j. Kể được.
- **S_dense = 8n²:** mỗi ô 8 byte. Kể được.
- **S_adj = 4(n + m):** (1) n bậc, (2) m mã đích, mỗi số 4 byte. Vì sao mã nguồn không tốn byte thì chỉ đoán được (s04-02).
- **c = ((1 − β) + βδ)/n:** phần chung, gồm dịch chuyển và bù nút cụt. Trang chỉ ghi «phần chung», em phải nhớ lại s03-06 và s03-07. Chấp nhận được.
- **φ(z) = βz + c:** z là tổng phần nhận theo liên kết; nhân β vì chỉ đi theo liên kết với xác suất β; cộng phần chung. Kể được.
- **I = S_adj + 8n·P_Map:** (1) đọc L một lần, (2) mỗi tác vụ đọc cả r. Kể được, nhưng mâu thuẫn với «δ: một lượt đọc L» ở s04-04. Với bốn trang, I = 112 thì trang không ghi, trong khi s05-10 dùng con số này.
- **B_task = 8n + B_buf, 16n + B_buf:** 8n là r, 16n là r cộng mảng tổng, B_buf là bộ đệm đọc. Nay kể được.
- **H = 12(n + m):**
  - 12 byte là «cặp 12 byte» (s04-09).
  - n + m là n cặp khởi tạo cộng m cạnh. Em tự suy từ 7 + 5 = 12 = 4 + 8 ở s04-06; trang không viết ra.
- **H = 12q, n ≤ q ≤ n + m:**
  - Với «q: khóa phân biệt», em hiểu q = 4 với bốn trang. Khi đó «96 (2 tác vụ)» không khớp.
  - Em chỉ giải được bằng cách đếm 4 + 4 = 8 cặp ở s04-06. Nghĩa «cộng qua các tác vụ» **không rút ra được từ trang chiếu** (s04-09, lùi so với bản trước).
- **Bất biến «tổng giá trị khóa i qua mọi tác vụ bằng (M₀r)_i»:**
  - Kể được ba bước: phát cặp thì tổng là 0 cộng các r_j/d_j; gộp thì tổng không đổi; hoàn tất thì ra F(r)_i.
  - Vì sao có đúng n cặp ra (đủ bản ghi, nên mỗi i có (i, 0), nên có đủ n khóa) thì trang không nối thành câu (s04-08).
- **8n > B_max:** 8·10⁹ > 4·10⁹. Kể được.

**Các chỗ cần sửa trước hết:**
1. s04-07: hàng φ (số 1/4 tình cờ, thiếu đáp số đúng, thiếu «c cộng hai lần») và tình huống «chia cạnh A».
2. s04-04 và s04-09: δ cần một lượt đọc mà I không tính; q mất nghĩa «cộng qua tác vụ».
3. s04-03 và s04-05: chưa có ví dụ nào cho thấy cặp khởi tạo cứu một trang.
4. Trước s04-04: chưa có tính chất «cộng ở đâu cũng được, hoàn tất một lần», là nền cho Combine và cho lỗi φ.
5. s04-04: chưa nối với vòng ngoài PAGERANK.

---

## Đối chiếu với nhận xét trước

| # | Đề xuất lần trước | Trạng thái | Thực hiện tốt đến đâu |
|---|---|---|---|
| 1 | s04-07: hình «làm sai → hậu quả», đường tính 2/5 và 6/5, ô bỏ cặp khởi tạo, thay dòng «mỗi vòng» | **Một phần nhỏ** | Hàng 2 thành «chia cạnh A: bậc 2, 1», rõ hơn, nhưng thiếu tình huống. Hàng 4 thành «vòng ngoài đo Δ, dừng», có hướng nhưng chưa trỏ về PAGERANK và chưa nêu chi phí. Hàng φ giữ nguyên: số 1/4 vẫn tình cờ, không có 7/20, không có «c hai lần». Vẫn là bảng chữ, không có hình. |
| 2 | s04-03, s04-05: cho thấy cặp khởi tạo cứu trang | **Chưa** | Vẫn chỉ có lời. |
| 3 | Trang tính chất «cộng ở đâu cũng được, hoàn tất một lần» | **Chưa** | |
| 4 | s04-04: nói rõ giả thiết tạm, đổi L_i, đưa β và c vào tham số, đặt tên Combine, sửa mâu thuẫn δ và I | **Chưa** | Mã giả và các dòng đầu trang giữ nguyên. |
| 5 | s04-05, s04-06: nhãn dòng mã giả, «12 = n + m» | **Chưa** (bù lại một phần) | Không có số dòng, nhưng các nhãn bước dùng chung với chú thích ▷ của mã giả nên vẫn dò được. Chưa có «12 = n + m». |
| 6 | s04-08: cột ví dụ khóa A, lý do «đúng n cặp» | **Chưa** | |
| 7 | s04-09: B_buf, I = 112, phép toán, tốt nhất và xấu nhất | **Một phần, kèm một chỗ lùi** | B_buf nay được định nghĩa (tốt). Định nghĩa q bị rút còn «khóa phân biệt», mất «cộng qua tác vụ», nên mâu thuẫn với «96 (2)». Chưa có I = 112, chưa có phép toán, chưa có tên các trường hợp. |
| 8 | s04-02 và s04-10: vạch B_max đặt đúng chỗ | **Chưa** | s04-02 vẫn không có vạch. Ở s04-10 vạch vẫn cắt qua thanh H. |
| 9 | Gộp s04-01 với s04-02, đặt tên L trong định nghĩa | **Chưa** | |
| 10 | Mã bài tập ở s04-11 | **Chưa** | Các mạch 2, 3, 5 ghi «Bài tập 03.1/03.2/03.3». Hàng «4» của s06-07 không có mã nào trỏ tới s04-11. |

**Đánh giá chung:** sửa đúng một lỗi đã chỉ (B_buf) và làm rõ thêm hai dòng chữ ở s04-07. Đổi lại sinh ra một lỗi mới (q). Năm chỗ ưu tiên của vòng trước vẫn còn nguyên.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán | (s01-12) | **Lệch nhỏ:** không nhắc lại bài toán. Ràng buộc B_max bị nới ở s04-04 mà không nói nới gì, đến đâu thì trả lại. |
| Ví dụ | (s01-13), s04-01 | Đạt. |
| Ứng dụng | (mạch 1) | Đạt, không lặp lại. |
| Tính chất (có chứng minh) | s04-02 | **Lệch:** chỉ có tính chất của *cách lưu*. Thiếu tính chất của *phép tính*: «F(r)_i = β·(tổng phần nhận) + c; phần tổng cộng được ở đâu và nhóm thế nào cũng được; ×β, +c làm đúng một lần». Tính chất này chỉ lộ ra muộn, dưới dạng lỗi ở s04-07 và một dòng ở s04-08. |
| Ý tưởng | s04-03 | Tốt: bảng ba điểm khác so với 02.27; hình «chia tại nguồn, cộng tại đích». **Lệch:** Combine không có bước ý tưởng. |
| Mã giả | s04-04 | Hàm con có tên; có gọi lại TỔNG-NÚT-CỤT. **Lệch nhỏ:** Combine không phải hàm có tên; REDUCE-HOÀN-TẤT dùng β và c không có trong tham số; L_i trùng ký hiệu với L; không gọi lại vòng ngoài PAGERANK theo mẫu câu «… giữ nguyên; bước chia điểm gọi …» của s03-02. |
| Ví dụ chạy tay ngay sau, hiện dần | s04-05, s04-06 | Đạt về vị trí và lượt bấm, nhãn bước khớp mã giả. **Lưu ý:** nếu hàng «gộp» hiện trước lượt bấm của lời giải thì hình trả lời trước câu hỏi trắc nghiệm. |
| Cài đặt (không có mã) | s04-07 | Không có mã, đạt. Nhưng các lưu ý chưa có đường tính và chưa có hình. |
| Đánh giá: bất biến | s04-08 | **Lệch:** bất biến ở dạng trạng thái cuối, không có «khởi tạo, duy trì, kết thúc» như s02-08 và s05-09. Không nối với số liệu của ví dụ. |
| Đánh giá: thời gian, bộ nhớ, các trường hợp | s04-09 | **Lệch:** có byte và bộ nhớ. Thiếu số phép toán, thời gian Map, tên tốt nhất, xấu nhất, trung bình, chi phí lượt δ. s05-10 và s06-05 lại dùng các số và tên này. |
| Cải tiến | Combine; s04-10 → mạch 5 | Combine chưa đi đủ vòng rút gọn: có mã giả một dòng và có độ phức tạp, nhưng thiếu ý tưởng. s04-10 chuyển sang mạch 5 tốt. |
| Bài tập cuối mạch | s04-11 | Đúng vị trí, nội dung tốt (đúng là trường hợp xấu nhất của H). Thiếu mã bài tập. |

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### 1. s04-07: đổi bảng thành bốn ô hình «làm sai → hậu quả → đúng»
Nền của mỗi ô là sơ đồ hai tác vụ của s04-05, thu nhỏ. Mỗi ô ghi tên giả thiết bị vi phạm của Mệnh đề ở s04-08, để hai trang nối với nhau.

- **Ô 1, «Combine chỉ cộng»:**
  - Tác vụ 1 gửi φ(1/8) = 4/5·1/8 + 1/20 = **3/20**.
  - Tác vụ 2 gửi φ(1/4) = 4/5·1/4 + 1/20 = **1/4**, kèm nhãn nhỏ «tình cờ bằng giá trị thô».
  - Reduce A: 3/20 + 1/4 = 2/5 = **7/20 + 1/20**. Tô đỏ «c bị cộng hai lần».
  - Thẻ đúng bên cạnh: «chỉ cộng: 1/8 + 1/4 = 3/8 → 7/20».
- **Ô 2, «bậc toàn đồ thị»:**
  - Tình huống: L chia theo byte, bản ghi dài của A bị cắt thành (A, 2, [B, C]) ở tác vụ 1 và (A, 1, [D]) ở tác vụ 2.
  - B, C nhận 1/8, D nhận 1/4 thay vì 1/12. A gửi tổng 1/2 thay vì 1/4.
  - Tổng điểm 4/5·5/4 + 4·1/20 = **6/5**.
  - Dùng cùng kiểu câu với s05-03 («ghi 1: A gửi B gấp ba»).
- **Ô 3, «đủ bản ghi»:**
  - Biến thể C cụt. L lập từ danh sách cạnh, nên C không có dòng nào.
  - δ đọc được 0 thay vì 1/4, nên c = 1/20 thay vì 1/10.
  - Tổng điểm 3/5 + 1/5 = **4/5**. Đặt song song với 6/5 của ô 2: một lỗi làm thừa điểm, một lỗi làm mất điểm.
- **Ô 4, vòng ngoài:**
  - «PAGERANK (s03-07) giữ nguyên; dòng 3 gọi MỘT-VÒNG-MAPREDUCE.»
  - «r mới ghi ra đĩa; Δ: một lượt đọc song song r cũ và r mới theo thứ tự trang, không giữ 16n trong bộ nhớ.»

### 2. s04-09 và s04-04: sửa q, sửa mâu thuẫn giữa δ và I
- **Sửa q (lỗi mới):** «q: số khóa phân biệt trong từng tác vụ, cộng qua các tác vụ». Có thể thêm vào ô «96 (2)»: «q = 4 + 4».
- **Xử lý δ mà không phải sửa mạch 5:**
  - Đổi chú thích (1)(2) thành «I của công việc MapReduce».
  - Thêm một dòng: «lượt δ ngoài I: thêm S_adj + 8n byte đọc (hoặc 8n nếu lập sẵn danh sách nút cụt)».
  - Như vậy s04-04 và s04-09 khớp nhau, còn số 112 và 152 ở s05-10 giữ nguyên.
- **s04-04:**
  - Sửa giả thiết thành «tạm thời mỗi tác vụ giữ cả r, bỏ qua B_max < 16n (s01-12); s04-10 trả lại».
  - Đổi L_i thành V_i.
  - Viết REDUCE-HOÀN-TẤT(i, V_i, β, c).
  - Đặt tên Combine là GỘP-CÙNG-KHÓA.

### 3. Tính chất «cộng ở đâu cũng được, hoàn tất một lần»
Đây là trang mới, chèn trước s04-03; ngân sách xem mục cuối.

- **Trên:** công thức F(u)_A = 4/5·(1/8 + 1/4) + 1/20 của s03-06, chia bằng ngoặc dưới:
  - «tổng phần nhận: nhóm thế nào cũng được»;
  - «×β, +c: đúng một lần, ở cuối».
- **Dưới:** ba hàng thẻ cho cùng khóa A:
  - tất cả ở Reduce: 0 + 1/8 + 1/4 = 3/8;
  - theo tác vụ: (0 + 1/8) + 1/4 = 3/8, nhãn «đây là Combine»;
  - hoàn tất từng nhóm: φ(1/8) + φ(1/4) = 2/5, dấu sai, nhãn «c lặp».
- **Mệnh đề một dòng:** phép cộng kết hợp và giao hoán nên gộp sớm vẫn giữ tổng; φ thì không, vì φ(a) + φ(b) = φ(a + b) + c.
- Sau đó ô 1 của s04-07 và hàng «gộp» của s04-08 chỉ cần trỏ về trang này.

### 4. s04-03 và s04-05: cho thấy cặp khởi tạo cứu một trang
- **s04-03:** ở góc dưới phải, thêm hộp mờ «nếu có trang E, không ai trỏ tới E»:
  - Map chỉ phát (E, 0); Reduce E được z = 0 và trả (E, c).
  - Nhãn đỏ: «không có (E, 0) → không có khóa E → E mất khỏi r mới, tổng < 1».
  - Dùng ký hiệu c, không dùng số cụ thể, để khỏi đổi n của ví dụ chính.
- **s04-05:** thêm vào lời giải một vế cho mỗi đáp án nhiễu:
  - «(B): khi không Combine»;
  - «(C): Combine không thấy cặp của tác vụ khác»;
  - «(D): c chỉ cộng ở Reduce».
  - Như vậy lỗi φ được gieo sớm, trước s04-07.
- Kiểm thứ tự lượt bấm: hàng «gộp» nên hiện cùng lượt với lời giải.

### 5. s04-08: bất biến dạng duy trì, nối với ví dụ
- Đổi cột «Bước» thành «khởi tạo (sau phát cặp) / duy trì (gộp, gom) / kết thúc (hoàn tất)», cùng dạng với s02-08 và s05-09.
- Thêm cột «khóa A»:
  - 0 + 1/8 + 1/4 = 3/8;
  - (0 + 1/8) + 1/4 = 3/8;
  - 4/5·3/8 + 1/20 = 7/20.
  - Ghi chú: «3/8 = (M₀u)_A, s02-02».
- Thêm vào hàng đầu: «đủ bản ghi ⇒ mỗi i có (i, 0) ⇒ đúng n khóa ⇒ n cặp ra».

### 6. s04-09: bổ sung để khớp với mạch 5 và mạch 6
- Thêm «bốn trang, I = 48 + 8·4·2 = 112».
- Đặt tên các trường hợp của H khi có Combine:
  - **tốt nhất** 12n, khi mỗi khóa nằm trong một tác vụ (P_Map = 1);
  - **xấu nhất** 12(n + m), khi không tác vụ nào có khóa lặp (chính là bài tập s04-11);
  - **trung bình:** tùy cách chia L.
- Thêm «phép toán: cỡ n + m mỗi vòng, như 4n + m của s03-07; thời gian Map: phần L nặng nhất».
- Nếu chật, chuyển dòng «Trực quan» thành chú thích nhỏ ngay dưới ô 16n + B_buf.

### 7. s04-06
- Đổi dòng cuối thành «Không Combine: 7 + 5 = 12 = n + m (4 cặp khởi tạo + 8 cạnh); có Combine: 4 + 4 = 8 = q».
- Dòng này nối thẳng sang s04-09.

### 8. s04-02 và s04-10: vạch B_max
- **s04-02:** thêm vạch nét đứt B_max = 4·10⁹ vào thang byte. Thanh r vượt vạch, nhãn đổi thành «giả thiết tạm: giữ cả r, xem s04-10».
- **s04-10:**
  - Cắt vạch B_max dừng ở vạch ngăn ngang.
  - Đặt thanh H trên một trục riêng, tiêu đề «byte qua mạng, không so với B_max».
  - Đổi nhãn «có Combine» thành «bộ nhớ có Combine: 16n».

### 9. s04-01 gộp với s04-02
Gộp lại để có chỗ cho trang tính chất ở mục 3.

- **Trái:** bảng liên kết ra, định nghĩa ghi rõ «danh sách L». Mũi tên từ dòng A tới cột A của M₀ (ba ô 1/3).
- **Phải:** S_dense, S_adj, với chú thích «mã nguồn không lưu: bản ghi xếp theo thứ tự nguồn», cùng thang byte thu gọn có vạch B_max như mục 8.

### 10. s04-11
- Gắn mã «Bài tập 03.x» và thêm mã đó vào hàng «4» ở s06-07.
- Có thể thêm gợi ý: «không có khuyên: các khóa trong một bản ghi đều khác nhau».

---

## Ngân sách trang (NT-DSFA-16)

Cả bài hiện có 72 trang (13 + 13 + 14 + 12 + 12 + 8), đúng bằng trần.

- **Thêm 1 trang:** trang tính chất (mục 3).
- **Bớt 1 trang:** gộp s04-01 với s04-02 (mục 9).
- **Kết quả:** mạch 4 vẫn 12 trang, cả bài vẫn 72 trang. Mọi góp ý còn lại sửa ngay trên trang hiện có.
- **Nếu tác giả không muốn gộp:** đưa mệnh đề một dòng của mục 3 lên đầu s04-03, thu nhỏ hình bên dưới. Đặt hàng thẻ «hoàn tất từng nhóm → c lặp» vào ô 1 của s04-07. Cách này không thêm trang, nhưng tính chất vẫn đến sau ý tưởng.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

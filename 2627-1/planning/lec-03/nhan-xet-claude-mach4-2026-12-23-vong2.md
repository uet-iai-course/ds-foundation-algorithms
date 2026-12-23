# Nhận xét của Claude CLI (thay Codex): mạch 4 "Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec03-s04-00, lec03-s04-01, lec03-s04-02, lec03-s04-03, lec03-s04-04, lec03-s04-05, lec03-s04-06, lec03-s04-07, lec03-s04-08, lec03-s04-09, lec03-s04-10, lec03-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong1.md`.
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
# Mạch 4 «Tính trên đồ thị lớn: một vòng MapReduce» (lec03-s04-00 … s04-11): nhận xét bản sau chỉnh sửa

## Tóm tắt

- **Đã sửa:** phần lớn các chỗ *thiếu chữ* mà lần trước chỉ ra:
  - nghĩa của q, cùng nhãn «48 (1 tác vụ), 96 (2)»;
  - φ được định nghĩa ngay trên trang;
  - giả thiết giữ cả r được ghi là «tạm thời»;
  - lý do của cặp khởi tạo;
  - nơi tính δ.
- **Chưa sửa:** gần như mọi đề xuất về *cấu trúc và hình*:
  - trang tính chất «cộng ở đâu cũng được, hoàn tất một lần»;
  - hình «làm sai → hậu quả» cho trang cài đặt;
  - ví dụ một trang không ai trỏ tới;
  - gắn số dòng mã giả vào ví dụ chạy tay;
  - bất biến ở dạng duy trì;
  - chi phí có phép toán và các trường hợp tốt nhất, xấu nhất;
  - gộp s04-01 với s04-02;
  - đánh số bài tập.
- **Lỗi mới hoặc lộ rõ hơn sau khi sửa:**
  - s04-04 nay ghi «δ: một lượt đọc L trước Map», nhưng công thức I ở s04-09 không tính lượt đọc này.
  - B_buf xuất hiện ở s04-09 mà chưa được định nghĩa.
  - Ở s04-07, số 1/4 tình cờ bằng φ(1/4), nên sinh viên đọc sai phản ví dụ.
  - Mạch 5 và mạch 6 dùng các số liệu được coi là của mạch 4 mà mặt trang mạch 4 không có: I = 112, «tốt nhất H = 12n, xấu nhất 12(n+m)», «tác vụ nặng nhất: phần L nặng nhất».
- **Ngân sách trang:** mạch 1 nay có 13 trang, nên cả bài là 13 + 13 + 14 + 12 + 12 + 8 = **72 trang, đúng bằng trần**. Thêm trang nào cũng phải gộp hoặc bỏ một trang khác.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Web có một tỷ trang và mười tỷ liên kết. Ở mạch 3 em đã biết một vòng PageRank là «cộng phần điểm nhận theo liên kết, nhân β, cộng phần chung c». Ở mạch 1 (s01-12), bài toán đặt ra là một tác vụ giữ ít hơn 16n byte. Vì vậy mỗi vòng phải chạy thành một công việc MapReduce.

Phần này đi theo thứ tự sau:
- lưu đồ thị gọn bằng danh sách liên kết ra;
- sửa phép nhân ma trận–véc-tơ của Bài 02 ở ba điểm;
- viết mã giả và chạy tay trên bốn trang;
- xem các lỗi cài đặt, tính đúng và số byte;
- cuối cùng thấy rằng với một tỷ trang, một tác vụ không giữ nổi r, mà chia r theo dải dọc vẫn chưa đủ. Đây là lý do cần mạch 5.

Chỗ còn hở (s04-02, s04-04). Chữ «tạm thời» ở s04-04 cho em biết đây là giả thiết tạm. Nhưng trang không nói nó tạm bỏ ràng buộc nào của bài toán, và đến trang nào thì trả lại. Hình thang byte ở s04-02 cũng không vẽ vạch B_max, nên em không thấy ngay rằng riêng r (8·10⁹ byte) đã vượt B_max. Đến s04-10 em mới thấy.

### 2. Các phương pháp và thuật toán

**a) Danh sách liên kết ra** (s04-01, s04-02)
- **Ý tưởng:** không lưu ma trận, mỗi trang nguồn chỉ ghi bậc ra và các trang đích.
- **Cách làm:** mỗi nguồn là một dòng, gồm bậc ra và danh sách đích. Ô khác 0 của cột tương ứng trong M₀ suy ra được, bằng 1 chia bậc ra.
- **Vì sao giải được:** 4,4·10¹⁰ byte so với 8·10¹⁸ byte. Danh sách lại chia nhỏ được và đọc dần được.
- **Khác Bài 02:** Bài 02 đọc từng bộ ba (i, j, giá trị). Ở đây đọc cả một dòng của nguồn.
- **Còn hở:**
  - Vì sao mã nguồn j không tốn byte. Chú thích «mã nguồn theo thứ tự» quá gọn, em phải đoán (s04-02).
  - Tên L chỉ xuất hiện trong nhãn hình ở s04-02, chưa có trong định nghĩa ở s04-01.

**b) MỘT-VÒNG-MAPREDUCE** (s04-03 → s04-06)
- **Ý tưởng:** chia điểm tại nguồn, cộng tại đích. Mỗi đích được hoàn tất đúng một lần bằng βz + c.
- **Các bước:**
  1. Trước Map, đọc L một lượt để cộng điểm các nút cụt (δ), rồi tính phần chung c.
  2. Mỗi tác vụ Map đọc một phần L. Với mỗi nguồn, nó phát cặp (nguồn, 0), rồi phát cho mỗi đích một cặp mang điểm nguồn chia bậc ra.
  3. Combine cộng sẵn các cặp cùng khóa trong một tác vụ.
  4. Hệ thống gom các cặp theo khóa.
  5. Reduce của mỗi trang cộng các giá trị được z, rồi trả βz + c.
- **Vì sao giải được:** không ai giữ ma trận, L được đọc dần, và kết quả 7/20, 13/60 trùng r¹ ở s03-08.
- **Khác Thuật toán 02.27:**
  - đọc bản ghi của nguồn thay vì từng phần tử;
  - Reduce làm thêm bước hoàn tất;
  - phát cặp khởi tạo thay vì điền hàng vắng.
- **Còn hở:**
  - *Cặp khởi tạo.* Từ dòng «trang không liên kết vào nhận c» và nhãn «luôn tới Reduce» ở s04-03, em suy ra được bằng lời: không ai trỏ tới thì không có cặp nào mang khóa đó, Reduce không chạy, và trang biến mất. Nhưng trong ví dụ mọi trang đều có liên kết vào. Bỏ (A, 0) thì A vẫn nhận 1/8 và 1/4. Vì vậy em chưa *thấy* cặp khởi tạo làm việc ở đâu (s04-03, s04-05).
  - *Vòng lặp ngoài và Δ.* Mỗi vòng là một công việc, nhưng ai gọi các vòng, và Δ (để dừng như mạch 2, mạch 3) được tính ở đâu: **không rút ra được từ trang chiếu** (s04-04, s04-07, dòng «mỗi vòng: một công việc, ghi r»).
  - *Chi phí của δ.* s04-04 nói δ cần một lượt đọc L. Thế mà công thức I ở s04-09 chỉ có S_adj + 8n·P_Map. Em không biết lượt đọc này được tính vào đâu: **không rút ra được từ trang chiếu** (s04-04, s04-09).

**c) Combine** (dòng 5 của s04-04; s04-05, s04-07, s04-08, s04-09)
- **Ý tưởng:** cộng sẵn các cặp cùng khóa trong tác vụ để gửi ít cặp hơn.
- **Hiệu quả:** 12 cặp còn 8 cặp; 144 byte còn 48 hoặc 96 byte. Đổi lại phải giữ thêm mảng tổng, bộ nhớ từ 8n lên 16n.
- **Vì sao đúng:** đến s04-08 em mới đọc được «kết hợp, giao hoán: tổng giữ». Trước mã giả không có ý tưởng hay điều kiện đúng của Combine.
- **Vì sao không được áp βz + c trong Combine:**
  - Ở s04-07, em tính lại được 3/20 = 4/5·1/8 + 1/20.
  - Nhưng em đọc số «1/4» là giá trị thô do tác vụ 2 gửi. Em không nhận ra đó là 4/5·1/4 + 1/20, tình cờ cũng bằng 1/4.
  - Trang cũng không nói sai ở đâu: 2/5 − 7/20 = 1/20, tức c bị cộng hai lần.
  - **Không rút ra được từ trang chiếu** (s04-07).

**d) Ba lỗi cài đặt còn lại** (s04-07)
- **Bậc ra toàn đồ thị.** Câu «bậc 1 và 2: A gửi 1/2; tổng 6/5»: em không biết khi nào bản ghi của A bị tách thành bậc 1 và bậc 2, cũng không biết tách thế nào. **Không rút ra được từ trang chiếu** (s04-07).
- **Bản ghi nút cụt.** Em tính lại được «c = 1/20 thay 1/10» nhờ s03-06 (δ = 1/4). Nhưng vì sao bản ghi nút cụt lại có thể bị thiếu thì trang không nói.

**e) Dải dọc** (nhắc lại Bài 02, s04-10)
- Dải dọc chỉ chia r, nên mỗi tác vụ vẫn phải giữ tổng của mọi trang, tức 8n > B_max.
- Vậy phải chia cả r lẫn các tổng. Phần này em kể lại được đầy đủ.

### 3. Các công thức chính

- **Bản ghi (j, d_j, [i₁ … i_{d_j}]):** là cột j của M₀ viết gọn. Kể được.
- **S_dense = 8n²:** mỗi ô 8 byte. Kể được.
- **S_adj = 4(n + m):** (1) n bậc ra, (2) m mã đích, mỗi số 4 byte. Vì sao mã nguồn không tốn byte thì chỉ đoán được (s04-02).
- **c = ((1 − β) + βδ)/n:** phần chung, gồm dịch chuyển và bù nút cụt. Trang chỉ chú thích «phần chung», em phải nhớ lại s03-06. Chấp nhận được.
- **φ(z) = βz + c:**
  - z là tổng các phần điểm đi theo liên kết vào;
  - nhân β vì chỉ đi theo liên kết với xác suất β;
  - cộng c là phần chung.
  - Nay đã định nghĩa trên s04-07. Kể được.
- **I = S_adj + 8n·P_Map:** (1) đọc L một lần, (2) mỗi tác vụ đọc cả r. Kể được, nhưng không khớp với «δ: một lượt đọc L» ở s04-04.
- **B_task = 8n + B_buf và 16n + B_buf:**
  - 8n là r, 16n là r cộng mảng tổng. Kể được.
  - **B_buf là gì thì không rút ra được từ trang chiếu** (s04-09). Ký hiệu này chỉ được định nghĩa ở mạch 5 (s05-05).
- **H = 12(n + m):**
  - 12 byte = 4 byte khóa + 8 byte giá trị, em tự ghép từ mô hình ở s04-02.
  - n + m = n cặp khởi tạo + m cạnh, em tự đếm từ 7 = 2 + 5 và 5 = 2 + 3 ở s04-06.
  - Trang không viết ra, nhưng suy được.
- **H = 12q, n ≤ q ≤ n + m:** nay kể được. q là tổng qua các tác vụ của số khóa khác nhau trong mỗi tác vụ. Ví dụ: 1 tác vụ thì q = 4 (48 byte), 2 tác vụ thì q = 8 (96 byte).
- **Bất biến «tổng giá trị khóa i qua mọi tác vụ bằng (M₀r)_i»:**
  - Kể được ba bước: phát cặp thì tổng là 0 cộng các r_j/d_j; gộp thì tổng không đổi; hoàn tất thì ra F(r)_i.
  - Vì sao có đúng n cặp ra (mỗi trang có bản ghi, nên có (i, 0), nên có khóa i) thì trang không nối thành câu.
- **8n > B_max:** 8·10⁹ > 4·10⁹. Kể được.

**Các chỗ cần sửa trước hết** (theo mức cản trở việc kể lại):
1. s04-07: phản ví dụ φ (số 1/4 tình cờ, chưa nói «c bị cộng hai lần») và tình huống «bậc 1 và 2».
2. s04-04 và s04-09: δ một lượt đọc L mà I không tính; B_buf chưa định nghĩa.
3. s04-04: vòng lặp ngoài và chỗ tính Δ.
4. s04-03 và s04-05: chưa có ví dụ nào cho thấy cặp khởi tạo cứu một trang.
5. Trước s04-04: ý tưởng và điều kiện đúng của Combine (tính chất «cộng ở đâu cũng được, hoàn tất một lần»).

---

## Đối chiếu với nhận xét trước

| # | Đề xuất lần trước | Trạng thái | Thực hiện tốt đến đâu |
|---|---|---|---|
| 1 | s04-07: định nghĩa φ, có đường tính cho 2/5 và 6/5, thêm ô «bỏ cặp khởi tạo» | **Một phần** | φ được định nghĩa ngay trong ô (gọn, đủ). Vẫn là bảng chữ: không có đường tính, không nói «c cộng hai lần». Số 1/4 tình cờ bằng φ(1/4) làm phản ví dụ khó đọc. «bậc 1 và 2» vẫn không có tình huống. Ô bỏ cặp khởi tạo chưa có. |
| 2 | s04-03, s04-05: cho thấy vì sao cần cặp khởi tạo | **Một phần** | Ô Lý do đổi thành «trang không liên kết vào nhận c», hình có nhãn «luôn tới Reduce». Đủ để kể bằng lời, nhưng chưa có trang nào (E) cho thấy trường hợp đó. |
| 3 | Thêm trang tính chất «tổng theo đích rồi hoàn tất một lần» | **Chưa** | Thiếu nền cho Combine và cho lỗi φ. |
| 4 | s04-04: nói rõ giả thiết tạm, đổi L_i, truyền β và c vào hàm, đặt tên Combine, chỉ chỗ tính δ | **Một phần** | Có «tạm thời» nhưng không nói tạm bỏ ràng buộc B_max của s01-12 và trả lại ở s04-10. Có «δ: một lượt đọc L trước Map», nhưng chưa sửa I tương ứng nên sinh ra mâu thuẫn mới. L_i chưa đổi tên, β và c chưa vào tham số, Combine chưa có tên hàm. |
| 5 | s04-05, s04-06: gắn số dòng mã giả, thêm lượt bấm gom theo khóa, ghi 12 = n + m | **Gần như chưa** | Có hàng hộp «gom theo khóa» ở đầu s04-06 (tốt). Chưa có nhãn dòng mã giả, chưa có «12 = n + m». |
| 6 | s04-08: cột ví dụ khóa A, lý do «đúng n cặp» | **Chưa** | Hàng «hoàn tất» có nhắc «δ đọc mọi bản ghi bậc 0», gắn với giả thiết «đủ bản ghi». Cột ví dụ và lý do n cặp vẫn thiếu. |
| 7 | s04-09: định nghĩa lại q, ghi rõ 48 và 96, thêm I = 112, phép toán, tốt nhất và xấu nhất | **Một phần, làm tốt phần đã làm** | q («khóa phân biệt, cộng qua tác vụ») và «48 (1 tác vụ), 96 (2)» nay đúng và đủ. Thiếu I = 112 (mà s05-10 lại dùng số này), số phép toán, tên tốt nhất và xấu nhất (mà s06-05 lại dùng). |
| 8 | s04-10: tách trục bộ nhớ và trục byte qua mạng | **Một phần nhỏ** | Có vạch ngăn ngang trên hàng H, nhưng vạch B_max dọc vẫn kéo xuyên thanh H và hai đại lượng vẫn chung một trục. Tiêu đề giữ nguyên, nay chấp nhận được vì riêng r (8·10⁹) đã vượt B_max. |
| 9 | Gộp s04-01 với s04-02, đặt tên L | **Chưa** | Vì chưa thêm trang tính chất nên chưa cần gộp. Nhưng tên L vẫn chưa có trong định nghĩa. |
| 10 | Đánh số bài tập ở s04-11 | **Chưa** | Các mạch khác ghi «Bài tập 03.x». Bảng s06-07 gán 03.6, 03.8 và 03.9(d) cho mục 4, nhưng s04-11 không mang mã nào. |

**Đánh giá chung:** các sửa đổi gọn và đúng chỗ, nhưng chỉ xử lý được những chỗ «trang thiếu một câu». Những chỗ «trang thiếu một hình hay một ví dụ» thì chưa được đụng tới. Đó lại là những chỗ quyết định sinh viên có *thấy* được thuật toán hay không.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán | (s01-12) | Không nhắc lại, chấp nhận được. **Lệch nhỏ:** ràng buộc B_max bị nới ở s04-04. Chữ «tạm thời» chưa nói nới cái gì và đến đâu thì trả lại. |
| Ví dụ | (s01-13), s04-01 | Đạt. |
| Ứng dụng | (mạch 1) | Mạch 4 không lặp lại ứng dụng. **Đạt.** Ghi chú ngoài phạm vi chấm: s01-13 mang tên «Ví dụ và ứng dụng» nhưng chỉ nói về cỡ ma trận. Hệ thống thật chạy PageRank theo kiểu này chỉ còn xuất hiện ở tài liệu tham khảo (s06-07). |
| Tính chất (có chứng minh) | s04-02 | **Lệch:** chỉ có tính chất của *cách lưu*. Thiếu tính chất của *phép tính*: «F(r)_i = β·(tổng các phần nhận) + c; phần tổng cộng được ở bất kỳ đâu, theo bất kỳ cách nhóm nào; phần ×β, +c làm đúng một lần». Hiện tính chất này chỉ lộ ra muộn, dưới dạng lỗi ở s04-07 và một dòng ở s04-08. |
| Ý tưởng | s04-03 | Tốt: bảng ba điểm khác so với 02.27, hình «chia tại nguồn, cộng tại đích». **Lệch:** Combine không có bước ý tưởng. |
| Mã giả | s04-04 | Hàm con có tên, gọi lại TỔNG-NÚT-CỤT. **Lệch nhỏ:** Combine không phải hàm có tên. REDUCE-HOÀN-TẤT dùng β và c không có trong tham số. L_i trùng ký hiệu với L. Không gọi lại vòng ngoài: s03-02 và s03-07 có câu «LẶP-LŨY-THỪA giữ nguyên; chia điểm bằng …», mạch 4 không có câu tương tự. |
| Ví dụ chạy tay ngay sau, hiện dần | s04-05, s04-06 | Đạt về vị trí và lượt bấm. **Lệch nhỏ:** không ghi số dòng mã giả lên hình, nên sinh viên không dò được «cặp này do dòng nào phát». |
| Cài đặt (không có mã) | s04-07 | Không có mã, đạt. Nhưng các lưu ý chưa có đường tính và chưa có hình (xem mục 1 của góp ý). |
| Đánh giá: bất biến | s04-08 | **Lệch:** câu «bất biến» thực ra là trạng thái cuối, không có dạng «khởi tạo, duy trì, kết thúc» như s02-08 và s05-09. Không nối với số liệu của ví dụ. |
| Đánh giá: thời gian, bộ nhớ, các trường hợp | s04-09 | **Lệch:** có byte và bộ nhớ. Thiếu số phép toán, thời gian Map (phần L nặng nhất), tên tốt nhất, xấu nhất, trung bình, chi phí của δ, định nghĩa B_buf. |
| Cải tiến | Combine; s04-10 → mạch 5 | Combine là cải tiến nhưng không đi vòng rút gọn: có độ phức tạp (cột «Có Combine»), có mã giả một dòng, nhưng thiếu ý tưởng. s04-10 chuyển sang mạch 5 tốt. |
| Bài tập cuối mạch | s04-11 | Đúng vị trí. Thiếu mã bài tập. |

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### 1. s04-07: đổi bảng thành hình «làm sai → hậu quả», mỗi ô một đường tính
Dùng lại sơ đồ hai tác vụ của s04-05 làm nền, thu nhỏ thành bốn ô.

- **Ô 1, Combine áp φ:**
  - Tác vụ 1 gửi φ(1/8) = 4/5·1/8 + 1/20 = **3/20**.
  - Tác vụ 2 gửi φ(1/4) = 4/5·1/4 + 1/20 = **1/4**, kèm nhãn nhỏ «tình cờ bằng giá trị thô».
  - Reduce A cộng lại được 2/5 = 7/20 **+ 1/20**. Tô đỏ «c bị cộng hai lần».
- **Ô 2, bậc cục bộ:**
  - Tình huống: L chia theo byte, bản ghi dài của A bị cắt giữa hai phần. Tác vụ 1 nhận (A, 2, [B, C]), tác vụ 2 nhận (A, 1, [D]).
  - B, C nhận 1/8 thay 1/12; D nhận 1/4 thay 1/12. A gửi tổng 1/2 thay 1/4.
  - Tổng điểm: 4/5·5/4 + 4·1/20 = **6/5**.
- **Ô 3, thiếu bản ghi nút cụt:**
  - Biến thể C cụt. Danh sách lập từ các cạnh nên C không có dòng nào.
  - δ đọc được 0 thay 1/4, nên c = 1/20 thay 1/10.
  - Tổng điểm 3/5 + 4·1/20 = **4/5**. Ghi số này song song với 6/5 ở ô 2: một lỗi làm thừa điểm, một lỗi làm mất điểm.
- **Ô 4, thay dòng «mỗi vòng»:** «vòng sau đọc r mới từ đĩa; Δ cần một lượt so r cũ với r mới theo thứ tự trang». Dòng hiện tại không cho biết phải lưu ý điều gì.

### 2. s04-04 và s04-09: sửa mâu thuẫn δ và I, định nghĩa B_buf
- **Chọn một trong hai cách cho δ:**
  - Giữ «δ: một lượt đọc L» thì cộng S_adj + 8n vào I ở s04-09. Với bốn trang, I thành 112 + 80 = 192 byte.
  - Hoặc đổi thành «danh sách nút cụt lập một lần; mỗi vòng chỉ cộng r trên danh sách đó».
  - Nếu sửa thì sửa luôn cách tính tương ứng ở s05-02 và s05-05 cho nhất quán.
- **s04-09:** thêm vào dòng Mô hình «B_buf: bộ đệm đọc L, giả sử 10⁸ byte».
- **s04-04:**
  - Sửa giả thiết thành «tạm thời mỗi tác vụ giữ cả r, bỏ qua B_max < 16n của s01-12; s04-10 trả lại».
  - Thêm một dòng theo mẫu của s03-02: «PAGERANK giữ nguyên; chia điểm bằng MỘT-VÒNG-MAPREDUCE; Δ: một lượt so r cũ và r mới».
- **Cũng ở s04-04 (sửa nhỏ, không thêm trang):**
  - đổi L_i thành V_i;
  - viết REDUCE-HOÀN-TẤT(i, V_i, β, c);
  - đặt tên Combine là GỘP-CÙNG-KHÓA.

### 3. Trang mới «Tính chất: cộng ở đâu cũng được, hoàn tất một lần» (chèn trước s04-03)
- **Trên:** công thức F(u)_A của s03-06, chia bằng ngoặc dưới:
  - «tổng phần nhận: cộng ở bất kỳ đâu, nhóm thế nào cũng được»;
  - «×β, +c: đúng một lần, ở cuối».
- **Dưới:** ba cách nhóm cho z_A = 3/8, mỗi cách một hàng thẻ:
  - tất cả ở Reduce: 0 + 1/8 + 1/4;
  - theo tác vụ: (0 + 1/8) + 1/4, nhãn «đây là Combine»;
  - hoàn tất ở từng nhóm: 3/20 + 1/4 = 2/5, dấu sai, nhãn «c lặp».
- **Mệnh đề một dòng:** phép cộng có tính kết hợp và giao hoán nên gộp sớm vẫn giữ tổng; φ thì không, vì φ(a) + φ(b) = φ(a + b) + c.
- Khi đó ô 1 ở s04-07 và hàng «gộp» ở s04-08 chỉ cần trỏ về trang này.

### 4. s04-03: cho thấy cặp khởi tạo cứu một trang
- Ở góc dưới phải, thêm một hộp mờ «nếu có trang E chỉ trỏ tới A, không ai trỏ tới E»:
  - Map chỉ phát cho khóa E cặp (E, 0).
  - Reduce E được z = 0 và trả (E, c).
  - Nhãn «không có (E, 0): không có khóa E, mất E khỏi đầu ra».
- Hộp không ghi số cụ thể, để khỏi đổi n và c của ví dụ chính.
- Trên s04-05, cạnh cặp viền đứt, thêm chú thích nhỏ «ở đồ thị này mọi trang có liên kết vào; (i, 0) phòng trang như E».

### 5. s04-08: viết bất biến ở dạng duy trì, nối với ví dụ
- **Bất biến** (cùng dạng với s02-08):
  - «Sau khi Map xử lý tập bản ghi R′, tổng các giá trị đã phát cho khóa i, kể cả đã gộp, bằng Σ_{j∈R′, j→i} r_j/d_j.»
  - Khởi tạo: R′ = ∅.
  - Duy trì: mỗi bản ghi j cộng đúng r_j/d_j vào mỗi đích; gộp không đổi tổng.
  - Kết thúc: R′ = L cho ra (M₀r)_i.
- **Thêm cột «khóa A trong ví dụ»:** phát 0 + 1/8 + 1/4 = 3/8 → gộp 1/8 + 1/4 = 3/8 → hoàn tất 4/5·3/8 + 1/20 = 7/20. Ghi rõ 3/8 chính là (M₀u)_A ở s02-02.
- **Thêm vào hàng «phát cặp»:** «đủ bản ghi ⇒ mỗi i có (i, 0) ⇒ đúng n khóa ⇒ n cặp ra».

### 6. s04-09: bổ sung để khớp với mạch 5 và mạch 6
- Thêm dòng «bốn trang, I: 48 + 8·4·2 = 112». Số này s05-10 đang dùng mà mạch 4 chưa nêu.
- Gọi tên các trường hợp của H khi có Combine:
  - **tốt nhất** 12n, khi mỗi khóa chỉ nằm trong một tác vụ (ví dụ P_Map = 1);
  - **xấu nhất** 12(n + m), khi không tác vụ nào có khóa lặp, đúng là bài tập s04-11;
  - **trung bình:** tùy cách chia L.
  - s06-05 đang dùng đúng các tên này.
- Thêm dòng «phép toán: cỡ 4n + m như MỘT-VÒNG-DỊCH-CHUYỂN; thời gian Map: phần L nặng nhất». s05-10 dùng cụm «phần L nặng nhất».
- Nếu chật, chuyển dòng «Trực quan» thành chú thích ngay dưới ô 16n + B_buf.

### 7. s04-05 và s04-06: gắn ví dụ với mã giả
- **s04-05:**
  - cặp viền đứt ghi «MAP-LIÊN-KẾT, d.1», cặp còn lại ghi «d.2»;
  - hàng «gộp» ghi «dòng 5».
- **s04-06:**
  - cột z ghi «REDUCE-HOÀN-TẤT d.1», cột kết quả ghi «d.2»;
  - dòng cuối đổi thành «Không Combine: 7 + 5 = 12 = n + m (n cặp khởi tạo, m cạnh)», nối thẳng sang H = 12(n + m) ở s04-09.

### 8. s04-02 và s04-10: vạch B_max đặt đúng chỗ
- **s04-02:** thêm vạch nét đứt B_max = 4·10⁹ vào thang byte. Thanh «véc-tơ r 8·10⁹» khi đó vượt vạch, kèm nhãn «tạm bỏ qua đến s04-10». Chữ «tạm thời» ở s04-04 nhờ vậy có hình đi kèm.
- **s04-10:** tách thanh H thành một trục nhỏ riêng, tiêu đề «byte qua mạng, không so với B_max», và cắt vạch B_max dọc ở phía trên vạch ngăn.

### 9. s04-01 gộp với s04-02 (để có chỗ cho trang tính chất ở mục 3)
- **Bên trái:** bảng liên kết ra, định nghĩa có ghi «L». Dòng A nối bằng mũi tên tới cột A của M₀ (ba ô 1/3, lấy từ s02-01).
- **Bên phải:** S_dense, S_adj với chú thích «mã nguồn không lưu: bản ghi xếp theo thứ tự nguồn», cùng thang byte thu gọn có vạch B_max như mục 8.

### 10. s04-11
- Gắn mã «Bài tập 03.x» thống nhất với bảng ở s06-07.
- Gợi ý: «mỗi bản ghi có các khóa khác nhau khi không có khuyên; I = S_adj + 8n·4».

---

## Ngân sách trang (NT-DSFA-16)

Hiện cả bài có **72 trang**: mạch 1 có 13 (s01-01 → s01-13), mạch 2 có 13, mạch 3 có 14, mạch 4 có 12, mạch 5 có 12, mạch 6 có 8. Mạch 7 là bài tập trên lớp nên không tính. Như vậy cả bài **đang ở đúng trần**.

- **Thêm 1 trang:** «Tính chất: cộng ở đâu cũng được, hoàn tất một lần» (mục 3).
- **Bớt 1 trang:** gộp s04-01 với s04-02 (mục 9).
- **Kết quả:** mạch 4 vẫn 12 trang, cả bài vẫn 72 trang. Mọi góp ý còn lại sửa ngay trên trang hiện có.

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

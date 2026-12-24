# Nhận xét của Claude CLI (thay Codex): mạch 4 "Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 12 trang (lec03-s04-00, lec03-s04-01, lec03-s04-02, lec03-s04-03, lec03-s04-04, lec03-s04-05, lec03-s04-06, lec03-s04-07, lec03-s04-08, lec03-s04-09, lec03-s04-10, lec03-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Mạch 4 «Tính trên đồ thị lớn: một vòng MapReduce» (lec03-s04-00 … s04-11): nhận xét bản sau chỉnh sửa (vòng 4)

## Tóm tắt

**Vòng này sửa nhiều và đúng chỗ.** So với `nhan-xet-truoc.md`, có khoảng mười thay đổi. Phần lớn nhắm đúng vào các chỗ ưu tiên mà vòng trước đã chỉ ra:

- **s04-07 được làm lại thành bảng «Đúng | Sai | Hậu quả».** Bảng có thêm đường tính φ(1/8) + φ(1/4) = 3/20 + 1/4 = 2/5 = φ(3/8) + c. Dấu ngoặc dưới cho thấy φ(1/4) = 4/5·1/4 + 1/20, nên số «1/4 tình cờ» không còn gây hiểu nhầm, và vế «+ c» cho thấy c bị cộng hai lần. Dòng vòng ngoài nay ghi «PAGERANK, dòng 3 gọi MỘT-VÒNG-MAPREDUCE; r ghi ra đĩa».
- **s04-09:**
  - Định nghĩa q đã có lại «cộng qua tác vụ», nên lỗi lùi của vòng trước đã hết.
  - Chú thích (1) ghi «đọc L, ngoài lượt δ», nên s04-04 và s04-09 hết mâu thuẫn.
  - Có thêm phép tính I = 48 + 8·4·2 = 112.
  - Có hàng «H, n = 4: 144 | 48 (P_Map = 1), 96 (q = 4 + 4)».
- **s04-02:** thang byte có vạch B_max, và thanh r vượt qua vạch. Sinh viên thấy được «giữ cả r» là một giả thiết sai.
- **s04-10:** vạch B_max dừng ở một vạch ngăn, và thanh H nằm dưới vạch ngăn. Lỗi «vạch B_max cắt qua thanh H» đã hết.
- **s04-08:** có thêm dòng ví dụ cho khóa A: 0 + 1/8 + 1/4 = (0 + 1/8) + 1/4 = 3/8 = (M₀u)_A, rồi 4/5·3/8 + 1/20 = 7/20. Ba giả thiết của Mệnh đề nay khớp với ba hàng «Đúng» ở s04-07.
- **s04-04:** giả thiết nay nói rõ «bỏ qua B_max». L_i đã đổi thành V_i.
- **s04-06:** ghi «12 cặp, tức n + m; 8 cặp, tức q».
- **s04-01:** tên L đã có trong định nghĩa.

**Vẫn chưa sửa:**
- Chưa có trang tính chất «cộng ở đâu cũng được, hoàn tất một lần» đứng trước ý tưởng.
- Chưa có ví dụ nào cho thấy cặp khởi tạo cứu một trang.
- Hai hàng 2 và 3 ở s04-07 chưa có tình huống và chưa có đường tính.
- s04-09 chưa có số phép toán, thời gian Map, và chưa đặt tên «tốt nhất, xấu nhất».
- s04-11 chưa có mã bài tập.
- Combine chưa có tên hàm.
- Lời giải s04-05 chưa giải thích các đáp án nhiễu.

**Ngân sách trang:** mạch 4 vẫn 12 trang, cả bài 72 trang, đúng trần.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 3 em đã có một vòng PageRank: mỗi trang cộng phần điểm nhận theo liên kết (z), rồi lấy β·z + c. Với một tỷ trang, ma trận đặc cần 8·10¹⁸ byte. Riêng véc-tơ r đã cần 8·10⁹ byte, vượt vạch B_max ở s04-02. Vì vậy một vòng phải chạy thành công việc MapReduce trên một danh sách liên kết ra đọc dần.

Phần này đi theo thứ tự:
1. lưu đồ thị gọn bằng danh sách L;
2. sửa Thuật toán 02.27 ở ba điểm;
3. viết mã giả và chạy tay trên bốn trang, có Combine;
4. xem lỗi cài đặt, tính đúng, số byte;
5. cuối cùng trả lại ràng buộc B_max (s04-10): một tác vụ không giữ nổi cả r lẫn mảng tổng, phải chia cả hai. Đây là lý do cần mạch 5.

**Ý đồ kể được từ mặt trang.** Chỗ hở nhỏ:
- s04-04 nói «tạm thời … bỏ qua B_max» nhưng không trỏ tới s04-10, nơi ràng buộc được trả lại.
- Phần này không nhắc lại bài toán; s04-01 vào thẳng định nghĩa.

### 2. Các phương pháp và thuật toán

**a) Danh sách liên kết ra L** (s04-01, s04-02)
- **Ý tưởng:** không lưu ma trận. Mỗi nguồn chỉ ghi bậc ra và các đích; ô khác 0 của cột suy ra được, bằng 1/d_j.
- **Cách làm:** mỗi nguồn một dòng (A, 3, B, C, D).
- **Vì sao giải được:** 4,4·10¹⁰ byte so với 8·10¹⁸ byte. Danh sách lại «chia, đọc dần» được.
- **Khác 02.27:** đọc cả dòng của một nguồn thay vì từng bộ ba.
- **Còn hở:** vì sao mã nguồn không tốn byte («mã nguồn theo thứ tự»). Em đoán là bản ghi thứ j thuộc trang j, nhưng **không rút ra được từ trang chiếu** (s04-02).

**b) MỘT-VÒNG-MAPREDUCE** (s04-03 → s04-06)
- **Ý tưởng:** chia điểm tại nguồn, cộng tại đích; mỗi đích chỉ hoàn tất một lần bằng βz + c ở Reduce.
- **Các bước:**
  1. Trước Map, đọc L một lượt để cộng điểm các nút cụt, rồi tính phần chung c. Hình s04-03 có mũi tên nét đứt từ «lượt trước Map» tới bước «+1/20» của Reduce, nên em thấy c được tính trước và dùng ở cuối.
  2. Mỗi tác vụ Map đọc một phần L. Với mỗi nguồn, nó phát (nguồn, 0), rồi phát cho mỗi đích điểm nguồn chia bậc ra.
  3. Combine cộng các cặp cùng khóa trong một tác vụ.
  4. Hệ thống gom các cặp theo khóa.
  5. Reduce cộng các giá trị thành z, rồi trả βz + c.
- **Vì sao giải được:** không ai giữ ma trận; L được đọc dần; ra 7/20 và 13/60, tổng 1, trùng r¹.
- **Khác 02.27:** bảng ba hàng ở s04-03 nói rõ. Các nhãn ▷ trong mã giả («tổng nút cụt», «phát cặp», «gộp», «hoàn tất») trùng với nhãn trên hình s04-05, s04-06 và với các hàng ở s04-08, nên em dò được từng bước.
- **Cặp khởi tạo:** em kể được bằng lời nhờ hàng 3 của s04-03 («trang không liên kết vào nhận c») và nhãn «luôn tới Reduce». Nhưng trong ví dụ mọi trang đều có liên kết vào. Bỏ (i, 0) thì ví dụ vẫn ra đúng đáp số, nên em không *thấy* cặp này cứu được trang nào. Phần «thấy» **không rút ra được từ trang chiếu** (s04-03, s04-05). Ngược lại, s04-06 cho thấy cái giá của cặp khởi tạo: khóa D nhận [5/24, 0], tức một cặp 0 vẫn đi qua mạng. Đây là điểm tốt.

**c) Combine** (s04-04 dòng 5; s04-05, s04-06, s04-09, s04-10)
- **Ý tưởng:** cộng sẵn các cặp cùng khóa trong một tác vụ để gửi ít cặp hơn.
- **Hiệu quả:** 12 cặp còn 8 cặp; đổi lại phải giữ mảng tổng 8n («Combine cần mảng tổng»).
- **Vì sao đúng** (s04-08): «kết hợp, giao hoán: tổng giữ», kèm dòng ví dụ (0 + 1/8) + 1/4.
- **Vì sao không được áp φ trong Combine** (s04-07): đường tính cho thấy φ(1/8) + φ(1/4) = φ(3/8) + c, tức c bị cộng hai lần. Nay kể được.
- **Còn hở về trình tự:** tính chất này chỉ xuất hiện *sau* mã giả. Lần đầu gặp dòng 5 «Combine: cộng cùng khóa», em chưa biết vì sao được phép cộng sớm mà không được hoàn tất sớm.

**d) Lỗi cài đặt** (s04-07)
- **«cắt A: bậc 2, 1 → tổng 6/5»:**
  - Em dựng lại được: A gửi 1/8, 1/8, 1/4, tổng 1/2 thay vì 1/4. Khi đó tổng z là 5/4, và tổng điểm là 4/5·5/4 + 1/5 = 6/5.
  - Nhưng *vì sao* bản ghi của A lại bị cắt (L chia theo byte, cắt giữa bản ghi) thì **không rút ra được từ trang chiếu** (s04-07). Đầu vào ở s04-04 chỉ ghi «L chia thành P_Map phần».
- **«L từ cạnh, thiếu C → tổng 4/5»:** trong ví dụ chính C có cạnh C → A, nên lập L từ danh sách cạnh vẫn có dòng của C. Phải hiểu đây là biến thể C cụt (s02-03), nhưng trang không nói. Đồ thị nào và vì sao ra 4/5 (δ đọc được 0 thay vì 1/4, nên c = 1/20 thay vì 1/10, tổng 3/5 + 1/5): **không rút ra được từ trang chiếu** (s04-07).

**e) Vòng ngoài** (s04-07): «PAGERANK, dòng 3 gọi MỘT-VÒNG-MAPREDUCE; r ghi ra đĩa.» Nay kể được. Δ cần cả r cũ lẫn r mới và đọc từ đĩa thế nào thì trang không nói. Chỗ này nhỏ.

**f) Dải dọc** (s04-10): tác vụ 1 chỉ cần r_A, r_B nhưng vẫn phải giữ tổng cho cả 4 trang (1/8, 1/12, 1/12, 5/24, đúng các số «gộp» ở s04-05). Mảng tổng 8n > B_max, nên phải chia cả r lẫn các tổng. Kể được đầy đủ.

### 3. Các công thức chính

- **Bản ghi (j, d_j, [i₁ … i_{d_j}]):** cột j của M₀ viết gọn. Kể được.
- **S_dense = 8n²; S_adj = 4(n + m):** n số bậc và m mã đích, mỗi số 4 byte. Vì sao mã nguồn không tốn byte thì chỉ đoán được (s04-02).
- **c = ((1 − β) + βδ)/n:** phần chung, gồm dịch chuyển và bù nút cụt. Nhãn «phần chung» cùng hình s04-03 (δ = 0 → c = 1/20) đủ để kể.
- **φ(z) = βz + c:** z là tổng phần nhận theo liên kết. Nhân β để giữ phần đi theo liên kết, cộng phần chung. Kể được. Tên φ xuất hiện lần đầu ở s04-07, trong khi trang tựa đã hứa «hàm hoàn tất».
- **φ(1/8) + φ(1/4) = φ(3/8) + c:** hoàn tất từng nhóm thì c lặp. Kể được.
- **Bất biến «tổng giá trị khóa i qua mọi tác vụ = (M₀r)_i»:**
  - phát cặp: tổng là 0 cộng các r_j/d_j;
  - gộp: tổng giữ nguyên;
  - hoàn tất: ra F(r)_i;
  - ví dụ A = 3/8 → 7/20.

  Kể được. Lý do có đúng n cặp ra (đủ bản ghi, nên mỗi i có (i, 0), nên có đủ n khóa) thì trang chưa nối thành câu (s04-08).
- **I = S_adj + 8n·P_Map:** đọc L một lần, không tính lượt δ, cộng r ở mỗi tác vụ. Với bốn trang, I = 112. Kể được. Lượt δ tốn bao nhiêu thì trang không nói.
- **B_task = 8n + B_buf, 16n + B_buf:** r, hoặc r cộng mảng tổng, cộng bộ đệm. Kể được.
- **H = 12(n + m) và H = 12q, n ≤ q ≤ n + m:**
  - cặp 12 byte;
  - q là số khóa phân biệt trong từng tác vụ, cộng qua các tác vụ;
  - 48 ứng với P_Map = 1, 96 ứng với 4 + 4.

  Kể được. Hai đầu n và n + m ứng với trường hợp nào thì em phải tự suy: P_Map = 1 cho đầu n, còn đầu n + m chính là bài tập s04-11. Trang không gọi chúng là «tốt nhất, xấu nhất», trong khi s06-05 dùng các tên này.
- **Hậu quả 6/5 và 4/5** (s04-07): không có đường tính. Tình huống và đồ thị **không rút ra được từ trang chiếu** (xem 2d).
- **8n > B_max:** 8·10⁹ > 4·10⁹. Kể được.

**Các chỗ cần sửa trước hết:**
1. s04-07, hàng 2 và 3: thiếu tình huống, thiếu đồ thị, thiếu đường tính.
2. s04-03 và s04-05: chưa có ví dụ cho thấy cặp khởi tạo cứu một trang.
3. Tính chất «cộng nhóm tùy ý, hoàn tất một lần» đến sau mã giả.
4. s04-09: thiếu tên các trường hợp, số phép toán, thời gian Map.

---

## Đối chiếu với nhận xét trước

| # | Đề xuất lần trước | Trạng thái | Thực hiện tốt đến đâu |
|---|---|---|---|
| 1 | s04-07: ô «làm sai → hậu quả → đúng», đường tính 2/5, 6/5, 4/5, vòng ngoài | **Phần lớn** | Bảng ba cột «Đúng, Sai, Hậu quả» rõ hơn hẳn. Đường tính φ với ngoặc dưới giải quyết trọn vẹn lỗi «1/4 tình cờ» và cho thấy «c lặp» (= φ(3/8) + c). Dòng vòng ngoài đúng ý. **Thiếu:** tình huống «cắt A» và «biến thể C cụt», đường tính cho 6/5 và 4/5, chữ «c cộng hai lần». Vẫn chưa có hình. |
| 2 | s04-03, s04-05: cho thấy cặp khởi tạo cứu một trang | **Chưa** | Vẫn chỉ có lời («trang không liên kết vào nhận c», «luôn tới Reduce»). |
| 3 | Trang tính chất «cộng ở đâu cũng được, hoàn tất một lần» | **Chưa thành trang** | Nội dung nay có rải rác: đẳng thức φ ở s04-07, dòng A ở s04-08. Vẫn đến sau mã giả. |
| 4 | s04-04: giả thiết tạm, V_i, β và c trong tham số, tên Combine, mâu thuẫn δ và I | **Một phần** | «bỏ qua B_max» (tốt, nhưng thiếu «s04-10 trả lại»); V_i đã đổi. Mâu thuẫn δ và I đã gỡ ở phía s04-09. Chưa có β, c trong tham số REDUCE-HOÀN-TẤT; Combine chưa có tên. |
| 5 | s04-06: «12 = n + m» | **Phần lớn** | «tức n + m», «tức q». Chưa tách «4 cặp khởi tạo + 8 cạnh». |
| 6 | s04-08: cột ví dụ khóa A, lý do «đúng n cặp» | **Một phần** | Dòng ví dụ khóa A tốt, nối được với (M₀u)_A. Chưa có dạng «khởi tạo, duy trì, kết thúc» như s02-08, s05-09; chưa có lý do n cặp. |
| 7 | s04-09: q, I = 112, phép toán, tốt nhất và xấu nhất | **Phần lớn** | q đúng lại; I = 112; chú thích «ngoài lượt δ»; số liệu 48 và 96. Chưa có tên các trường hợp, chưa có phép toán, chưa có «tác vụ nặng nhất» (s05-10 dùng). |
| 8 | s04-02 và s04-10: vạch B_max | **Đã làm** | s04-02 có vạch, thanh r vượt vạch. s04-10 có vạch ngăn tách H khỏi phần bộ nhớ. Nhãn «giả thiết: giữ cả r» chưa trỏ tới s04-10. |
| 9 | Gộp s04-01 với s04-02, tên L trong định nghĩa | **Một nửa** | Tên L đã có. Chưa gộp, nên chưa có chỗ cho trang tính chất. |
| 10 | Mã bài tập ở s04-11 | **Chưa** | Mạch 2, 3, 5 đều có «Bài tập 03.x»; s04-11 vẫn không có mã, không có gợi ý. |

**Đánh giá chung:** vòng này sửa đúng các lỗi «một câu, một số»: q, I, δ, vạch B_max, đường tính φ. Phần còn lại là các chỗ «thiếu một ví dụ hoặc một trang»: cặp khởi tạo, trang tính chất, đường tính 6/5 và 4/5.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán | (s01-12) | **Lệch nhỏ:** không nhắc lại. s04-04 nay nói rõ nới B_max, nhưng không nói tới đâu thì trả lại (s04-10). |
| Ví dụ | s04-01 (đồ thị bốn trang của s01-06) | Đạt. |
| Ứng dụng | (s01-13) | Đạt, không lặp lại. |
| Tính chất (có chứng minh) | s04-02 | **Lệch:** chỉ có tính chất của *cách lưu*. Tính chất của *phép tính* («z cộng theo nhóm nào cũng được; φ áp đúng một lần vì φ(a) + φ(b) = φ(a + b) + c») chỉ lộ ra ở s04-07 và s04-08, tức sau mã giả và ví dụ. |
| Ý tưởng | s04-03 | Tốt: bảng ba điểm khác 02.27 và hình «chia tại nguồn, cộng tại đích, hoàn tất một lần». **Lệch:** Combine chưa có bước ý tưởng; tên «hàm hoàn tất φ» hứa ở trang tựa nhưng chưa xuất hiện ở đây. |
| Mã giả | s04-04 | Hàm con có tên, có gọi lại TỔNG-NÚT-CỤT. **Lệch nhỏ:** Combine chưa phải hàm có tên; REDUCE-HOÀN-TẤT dùng β, c không có trong tham số; không có câu «PAGERANK giữ nguyên, dòng 3 gọi …» kiểu s03-02, câu này nằm ở s04-07. |
| Ví dụ chạy tay ngay sau, hiện dần | s04-05, s04-06 | Đạt. **Cần kiểm:** s04-05 có ba mảnh hình hiện trước lời giải (lượt bấm 4). Nếu hàng «gộp» với ô «A 1/8», «A 1/4» và nhãn «khóa A» hiện trước lượt 4 thì hình đã lộ đáp án trước khi sinh viên chọn. |
| Cài đặt (không mã) | s04-07 | Không có mã, đạt. Hàng 1 có đường tính; hàng 2 và 3 chưa có. |
| Đánh giá: bất biến | s04-08 | Có ví dụ khóa A (mới). **Lệch nhỏ:** chưa ở dạng khởi tạo, duy trì, kết thúc như s02-08, s05-09. |
| Đánh giá: thời gian, bộ nhớ, các trường hợp | s04-09 | Có bộ nhớ, byte, số liệu bốn trang. **Lệch:** thiếu số phép toán và thời gian Map; chưa gọi tên tốt nhất (12n) và xấu nhất (12(n + m)), trong khi s06-05 dùng các tên này. |
| Cải tiến | s04-10 → mạch 5 | Tốt: trả lại B_max, chỉ ra vì sao dải dọc chưa đủ. Combine như một cải tiến thì thiếu bước ý tưởng (xem trên). |
| Bài tập cuối mạch | s04-11 | Đúng vị trí, nội dung tốt (đúng là trường hợp xấu nhất của H). Thiếu mã bài tập. |

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### 1. s04-07: thêm tình huống và đường tính cho hàng 2, 3
Giữ bảng, nhưng thêm vào cột «Sai» một cụm ngắn nói *khi nào* lỗi xảy ra, và thêm dưới bảng hai dòng tính, cùng kiểu với đường tính φ.

- **Hàng 2:**
  - Cột «Sai»: «L chia theo byte, cắt giữa bản ghi A: (A, 2, [B, C]) | (A, 1, [D])».
  - Dòng tính: «A gửi 1/8 + 1/8 + 1/4 = 1/2 thay 1/4 → Σz = 5/4 → 4/5·5/4 + 4·1/20 = 6/5».
  - Có thể dùng chung kiểu câu với s05-03 («A gửi B gấp ba»).
- **Hàng 3:**
  - Cột «Sai»: «biến thể C cụt (s02-03): L lập từ cạnh, thiếu dòng C».
  - Dòng tính: «δ đọc 0 thay 1/4 → c = 1/20 thay 1/10 → 4/5·3/4 + 4·1/20 = 4/5».
  - Nhãn nhỏ nối hai hàng: «một lỗi thừa điểm, một lỗi mất điểm».
- **Hàng 1:** thêm nhãn đỏ dưới «φ(3/8) + c»: «c cộng hai lần».
- **s04-04:** sửa Đầu vào thành «L chia thành P_Map phần, theo ranh giới bản ghi». Như vậy hàng 2 có chỗ bám.
- Nếu chật: dồn dòng «Vòng ngoài …» lên ngay dưới tiêu đề, hoặc chuyển đường tính φ sang trang tính chất (mục 3).

### 2. s04-03 và s04-05: cho thấy cặp khởi tạo cứu một trang
- **s04-03:** ở góc dưới phải, dưới hộp Reduce khóa A, thêm một hộp mờ nhỏ «giả sử có trang E, không ai trỏ tới»:
  - Map phát đúng một cặp (E, 0), viền đứt;
  - Reduce E: z = 0 → trả (E, c);
  - nhãn đỏ: «bỏ (E, 0): không có khóa E → E mất khỏi r mới, tổng < 1».

  Dùng ký hiệu c, không dùng số, để khỏi đổi n của ví dụ chính.
- **s04-05:** thêm vào lời giải một vế cho mỗi đáp án nhiễu:
  - «(B) là khi chưa Combine, như hộp Reduce ở s04-03»;
  - «(C): Combine không thấy cặp của tác vụ khác»;
  - «(D): c chỉ cộng ở Reduce, không có trong V_A».

  Vế (B) nối thẳng với hình s04-03, nơi Reduce A «chưa Combine» nhận đúng [0, 1/8, 1/4].
- Kiểm thứ tự lượt bấm: hàng «gộp» nên hiện cùng lượt với lời giải.

### 3. Tính chất «cộng nhóm tùy ý, hoàn tất một lần» trước s04-03
Đây là trang mới. Ngân sách xem mục cuối.

- **Tiêu đề:** «Cộng theo nhóm nào cũng được, hoàn tất đúng một lần».
- **Trên:** F(u)_A = 4/5·(1/8 + 1/4) + 1/20 của s03-06, chia bằng ngoặc dưới:
  - «tổng phần nhận: nhóm tùy ý»;
  - «× β, + c: một lần, ở cuối».
- **Giữa:** ba hàng thẻ cho A, không dùng từ MapReduce:
  - cộng cả: 1/8 + 1/4 = 3/8 → 7/20 ✓;
  - cộng từng nhóm rồi cộng lại: (0 + 1/8) + 1/4 = 3/8 → 7/20 ✓;
  - hoàn tất từng nhóm: φ(1/8) + φ(1/4) = 2/5 ✗, nhãn «c lặp».
- **Mệnh đề một dòng:** «phép cộng kết hợp, giao hoán: gộp sớm giữ tổng. φ(a) + φ(b) = φ(a + b) + c: không hoàn tất sớm.»
- Đặt tên «hàm hoàn tất φ» ngay tại đây, để giữ lời hứa của trang tựa.
- **Sau đó:**
  - s04-03 dẫn từ hai dòng này sang «cộng tại đích, hoàn tất ở Reduce»;
  - dòng 5 «Combine» của s04-04 có cơ sở;
  - hàng 1 ở s04-07 và hàng «gộp» ở s04-08 chỉ cần trỏ về trang này, còn chỗ trên s04-07 để làm mục 1.

### 4. s04-09: đặt tên các trường hợp, thêm phép toán và thời gian
- Đổi hàng «H, n = 4» thành hai hàng:
  - «**tốt nhất** 12n: mỗi khóa ở một tác vụ (P_Map = 1): 48»;
  - «**xấu nhất** 12(n + m): không tác vụ nào có khóa lặp (bài tập s04-11)».

  Giữ «96 (q = 4 + 4)» làm ví dụ trung gian.
- Thêm một hàng «phép toán: phát n + m cặp, cộng ≤ n + m, hoàn tất n; thời gian Map: phần L nặng nhất». Hàng này khớp với s05-10 và s06-05.
- Có thể thêm «lượt δ (ngoài I): đọc thêm S_adj + 8n».
- Nếu chật, chuyển «Trực quan. Combine cần mảng tổng» thành chú thích nhỏ ngay dưới ô 16n + B_buf.

### 5. s04-04: hoàn thiện mã giả
- Giả thiết: «… bỏ qua B_max (s04-10 trả lại)».
- Đặt tên Combine là GỘP-CÙNG-KHÓA(khóa, các giá trị), một dòng «trả (khóa, Σ x)», và gọi lại ở dòng 5.
- Viết REDUCE-HOÀN-TẤT(i, V_i, β, c) cho khớp với «chỉ Reduce mới biết c».
- Có thể thêm một dòng nhắc: «PAGERANK (s03-07) giữ nguyên; dòng 3 gọi MỘT-VÒNG-MAPREDUCE», cùng mẫu câu với s03-02. Khi đó bỏ dòng tương ứng ở s04-07 để lấy chỗ cho mục 1.

### 6. s04-08: bất biến dạng duy trì
- Đổi cột «Bước» thành «khởi tạo: sau phát cặp | duy trì: gộp, gom | kết thúc: hoàn tất», cùng dạng với s02-08 và s05-09. Ba hàng hiện có đã đúng nội dung, chỉ cần đổi nhãn.
- Thêm vào hàng khởi tạo: «đủ bản ghi ⇒ mỗi i có (i, 0) ⇒ đúng n khóa ⇒ n cặp ra».

### 7. Sửa nhỏ
- **s04-02:**
  - Đổi chú thích (1) thành «mã nguồn không lưu: bản ghi thứ j là của trang j». Câu này cũng chuẩn bị cho S_blocks = 8R + 4m ở s05-05, nơi mã nguồn phải lưu.
  - Đổi nhãn «giả thiết: giữ cả r» thành «giả thiết tạm, xem s04-10».
- **s04-06:**
  - «12 = n + m (4 cặp khởi tạo + 8 cạnh)»;
  - «trùng r¹ ở s03-08».
- **s04-10:**
  - Thêm nhãn trục «byte, thang log».
  - Thêm chữ «không so với B_max» cạnh thanh H, vì hiện chỉ có vạch ngăn.
- **s04-11:**
  - Gắn mã «Bài tập 03.x» và thêm mã đó vào hàng «4» ở s06-07.
  - Gợi ý: «không có khuyên: các khóa trong một bản ghi đều khác nhau».

---

## Ngân sách trang (NT-DSFA-16)

Cả bài hiện có 72 trang, mạch 4 có 12 trang.

- **Thêm 1 trang:** trang tính chất (mục 3).
- **Bớt 1 trang:** gộp s04-01 vào s04-02. s04-01 hiện chỉ có định nghĩa và một bảng bốn dòng.
  - Trái: bảng L thu nhỏ, mũi tên từ dòng A tới «cột A của M₀: ba ô 1/3».
  - Phải: S_dense, S_adj và thang byte có vạch B_max.
- **Kết quả:** mạch 4 vẫn 12 trang, cả bài vẫn 72 trang. Các mục 1, 2, 4–7 sửa trên trang hiện có.
- **Nếu không muốn gộp:** đặt mệnh đề một dòng của mục 3 ngay dưới bảng s04-03 («z cộng nhóm tùy ý; φ(a) + φ(b) = φ(a + b) + c nên φ một lần»), và giữ đường tính φ ở s04-07. Cách này không thêm trang, nhưng s04-07 sẽ chật hơn khi làm mục 1.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

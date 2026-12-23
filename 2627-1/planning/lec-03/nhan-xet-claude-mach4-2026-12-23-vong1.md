# Nhận xét của Claude CLI (thay Codex): mạch 4 "Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `9ecd293` cộng thay đổi chưa commit; 12 trang (lec03-s04-00, lec03-s04-01, lec03-s04-02, lec03-s04-03, lec03-s04-04, lec03-s04-05, lec03-s04-06, lec03-s04-07, lec03-s04-08, lec03-s04-09, lec03-s04-10, lec03-s04-11).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tính trên đồ thị lớn: một vòng MapReduce" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/4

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
# Mạch 4 «Tính trên đồ thị lớn: một vòng MapReduce» (lec03-s04-00 … s04-11): góp ý cách trình bày

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Web có một tỷ trang và mười tỷ liên kết. PageRank cần tới khoảng 118 vòng. Một máy không giữ nổi ma trận, nên mỗi vòng phải chạy thành một công việc MapReduce trên cụm máy.

Phần này đi theo thứ tự sau:
- cách lưu đồ thị gọn bằng danh sách liên kết ra và dung lượng của nó;
- sửa phép nhân ma trận–véc-tơ của Bài 02 ở ba điểm;
- mã giả và ví dụ bốn trang;
- các lỗi cài đặt, tính đúng, số byte;
- cuối cùng chỉ ra rằng với một tỷ trang, một tác vụ vẫn không giữ nổi véc-tơ. Đó là lý do cần mạch 5.

Chỗ chưa rút ra được (lec03-s04-00, s04-04). Bài toán ở mạch 1 (s01-11) đã nói mỗi tác vụ giữ ít hơn 16n byte. Thế mà s04-04 lại giả thiết «mỗi tác vụ giữ cả r». Trang không nói đây là bước tạm bỏ ràng buộc để viết thuật toán cho đúng trước. Đến s04-10 em mới hiểu vì sao làm vậy. Trước đó em chỉ thấy thuật toán vi phạm đề bài.

### 2. Các phương pháp và thuật toán

**a) Danh sách liên kết ra** (s04-01, s04-02)
- **Ý tưởng:** không lưu cả ma trận, mỗi trang nguồn chỉ ghi số liên kết ra và danh sách trang đích.
- **Cách làm:** mỗi nguồn là một dòng. Dòng ghi bậc ra rồi liệt kê các đích. Ô khác 0 của cột tương ứng trong ma trận suy ra được là 1 chia bậc ra.
- **Vì sao giải được:** ma trận đặc cần khoảng 8·10¹⁸ byte. Danh sách chỉ cần 4,4·10¹⁰ byte, lại chia nhỏ được và đọc dần được.
- **Khác cách trước:** Bài 02 đọc từng phần tử (i, j, giá trị). Ở đây đọc cả một dòng của nguồn.
- **Chưa rút ra được:**
  - Bản ghi có chứa j, nhưng công thức dung lượng không tính byte nào cho j. Chú thích «mã nguồn theo thứ tự» quá ngắn để em hiểu (s04-02).
  - Ký hiệu L xuất hiện ở s04-02 và s04-04 nhưng s04-01 chưa đặt tên L cho danh sách.

**b) MỘT-VÒNG-MAPREDUCE** (s04-03 → s04-06)
- **Ý tưởng:** mỗi nguồn chia điểm của mình cho các đích của nó. Hệ thống gom theo đích. Mỗi đích cộng phần nhận được rồi «hoàn tất» bằng nhân β và cộng phần chung c.
- **Các bước:**
  1. Trước khi Map, cộng điểm của các nút cụt để có δ, rồi tính phần chung c.
  2. Map đọc từng dòng của nguồn. Nó phát một cặp (chính nguồn, 0), rồi phát cho mỗi đích một cặp mang điểm nguồn chia bậc ra.
  3. Combine cộng sẵn các cặp cùng khóa ngay trong một tác vụ.
  4. Hệ thống gom các cặp theo khóa.
  5. Reduce của mỗi trang cộng các giá trị được z, rồi trả β·z + c.
- **Vì sao giải được:** không máy nào phải giữ ma trận. Danh sách được đọc dần. Kết quả bằng đúng một vòng PageRank của mạch 3, và ví dụ ra 7/20, 13/60 khớp s03-08.
- **Khác 02.27:** đọc dòng thay vì phần tử, giá trị tính từ bậc ra. Reduce làm thêm bước hoàn tất. Không điền hàng vắng sau cùng mà phát cặp khởi tạo.
- **Chưa rút ra được:**
  - *Vì sao cần cặp khởi tạo* (s04-03, s04-05, s04-08). Trang chỉ ghi «nhận c». Trong ví dụ bốn trang, trang nào cũng có liên kết vào, nên bỏ cặp (A, 0) thì A vẫn nhận được 1/8 và 1/4. Em không thấy trường hợp nào một trang biến mất khỏi đầu ra.
  - *δ được tính ở đâu và tốn bao nhiêu* (s04-03, s04-04). Hình chỉ có hộp «lượt trước Map». TỔNG-NÚT-CỤT(L, r) phải đọc L và r, nhưng s04-09 không tính lượt đọc này vào I.

**c) Combine** (dòng 5 của s04-04; s04-05, s04-06, s04-09)
- **Ý tưởng:** cộng trước các cặp cùng khóa trong một tác vụ để gửi ít cặp hơn qua mạng.
- **Kết quả:** ví dụ giảm từ 12 xuống 8 cặp. Đổi lại, mỗi tác vụ phải giữ thêm một mảng tổng, bộ nhớ từ 8n lên 16n.
- **Chưa rút ra được:**
  - Không trang nào nêu ý tưởng hay điều kiện để Combine đúng. Combine xuất hiện thẳng trong mã giả.
  - Dòng «φ chỉ ở Reduce» (s04-07) dùng ký hiệu φ mà không trang nào định nghĩa.
  - Hai con số 2/5 và 6/5 ở s04-07 em không tự tính lại được, vì trang không nói tác vụ nào gửi gì.

**d) Dải dọc** (nhắc lại Bài 02, s04-10)
- **Ý tưởng:** chia các cột để mỗi tác vụ chỉ cần một phần r.
- **Vì sao chưa đủ:** mỗi tác vụ vẫn phải giữ tổng của mọi trang đích, tức 8n byte, lớn hơn B_max. Vậy phải chia cả r lẫn các tổng, và đó là việc của mạch 5. Phần này em kể lại được.

### 3. Các công thức chính

- **Bản ghi (j, d_j, [i₁, …]):** j là nguồn, d_j là số đích, sau đó là danh sách đích. Kết hợp với «cột j của M₀: ô khác 0 bằng 1/d_j», em hiểu một bản ghi chính là một cột ma trận được viết gọn.
- **S_dense = 8n²:** mỗi ô của ma trận n×n tốn 8 byte.
- **S_adj = 4(n + m):** phần (1) là n bậc ra, mỗi bậc 4 byte. Phần (2) là m mã đích, mỗi mã 4 byte. Vì sao mã nguồn không tốn byte thì không rút ra được (s04-02).
- **c = ((1 − β) + βδ)/n:** phần chung mọi trang cùng nhận, gồm phần dịch chuyển và phần bù nút cụt. Ở mạch 4 chỉ có chú thích «phần chung». Em phải nhớ lại s03-06 và s03-07, nhưng chuyện đó chấp nhận được.
- **β·z + c:** z là tổng các phần điểm đi theo liên kết vào. Nhân β vì chỉ đi theo liên kết với xác suất β. Cộng c là phần chung.
- **I = S_adj + 8n·P_Map:** phần (1) đọc toàn bộ L một lần. Phần (2) mỗi tác vụ Map đọc cả r, 8n byte.
- **H = 12(n + m):** mỗi cặp 12 byte, chắc là 4 byte khóa cộng 8 byte giá trị, em tự suy ra. n + m cặp chắc là n cặp khởi tạo cộng m cạnh. Em suy ra được từ «7 + 5 = 12» ở s04-06, nhưng s04-09 không viết rõ.
- **H = 12q với n ≤ q ≤ n + m:** **không rút ra được (s04-09).**
  - Nếu q là «số khóa phân biệt» trên toàn đồ thị thì q luôn bằng n, mâu thuẫn với con số 96 cho hai tác vụ.
  - Phải hiểu q là tổng, qua các tác vụ, của số khóa phân biệt trong từng tác vụ. Trang không nói điều này.
  - Con số «48» trong dòng «48; 96 (2 tác vụ)» không ghi là trường hợp mấy tác vụ.
- **B_task = 8n và 16n:** 8n là giữ r. 16n là giữ r cộng mảng tổng.
- **Bất biến «tổng giá trị khóa i qua mọi tác vụ bằng (M₀r)_i»:**
  - Kể lại được: lúc phát cặp tổng là 0 cộng các r_j/d_j; lúc gộp tổng không đổi; lúc hoàn tất thì β nhân tổng cộng c ra F(r)_i.
  - Chưa rút ra được: vì sao đầu ra có đúng n cặp. Lý do là mỗi trang có bản ghi nên có cặp khởi tạo, nhưng trang không nối hai ý này.
- **8n > B_max:** mảng tổng 8·10⁹ byte vượt 4·10⁹ byte.

**Các chỗ cần sửa trước hết:**
1. Định nghĩa φ, và cách ra 2/5, 6/5 (s04-07).
2. Vai trò của cặp khởi tạo (s04-03, s04-05, s04-08).
3. Nghĩa của q và con số 48 (s04-09).
4. Giả thiết «giữ cả r» là tạm thời (s04-04).
5. δ được tính thế nào (s04-04).
6. Ý tưởng và điều kiện đúng của Combine (trước s04-04).

---

## Kiểm trình tự NT-DSFA-14

| Bước theo quy tắc | Trang | Nhận xét |
|---|---|---|
| Bài toán | (s01-11) | Không nhắc lại. Tự thân việc này chấp nhận được, nhưng ràng buộc B_max của bài toán bị **bỏ ngầm** ở s04-04. Cần một dòng nói rõ. |
| Ví dụ | (s01-12), s04-01 | Bảng bốn trang ở s04-01 đóng vai ví dụ dữ liệu. Đạt. |
| Ứng dụng | (s01-12) | Spark GraphX đã nêu một lần ở mạch 1, mạch 4 không lặp lại. **Đạt.** |
| Tính chất (có chứng minh) | s04-02 | Trang này chỉ nêu tính chất của *cách lưu* (dung lượng), và phần lớn lặp s01-12. **Lệch:** tính chất then chốt của *phép tính* không có trước phần ý tưởng: «F(r)_i = β·(tổng các phần nhận) + c; phép cộng chia nhỏ và gộp theo thứ tự nào cũng được; bước ×β, +c chỉ được làm một lần, ở cuối». Tính chất này biện minh cho cả Map/Reduce lẫn Combine. Hiện nó chỉ hiện ra muộn, dưới dạng phản ví dụ ở s04-07 và chứng minh ở s04-08. |
| Ý tưởng | s04-03 | Tốt: bảng so với 02.27 cộng hình «chia tại nguồn, cộng tại đích». **Lệch:** Combine không có ý tưởng. |
| Mã giả (hàm con có tên, gọi lại) | s04-04 | Có MAP-LIÊN-KẾT và REDUCE-HOÀN-TẤT, gọi lại TỔNG-NÚT-CỤT của mạch 3. **Lệch nhỏ:** Combine không phải hàm có tên. REDUCE-HOÀN-TẤT dùng β và c không có trong tham số. Ký hiệu L (danh sách liên kết) trùng với L_i (danh sách giá trị của khóa i). |
| Ví dụ chạy tay ngay sau, hiện dần | s04-05, s04-06 | Đạt: trang 05 có 4 trạng thái hình, trang 06 hiện từng dòng. Thiếu số dòng mã giả trên hình. Bước gom theo khóa bị cắt đôi giữa hai trang. |
| Cài đặt (không có mã) | s04-07 | Không có mã trên trang. Đạt. Nhưng φ chưa định nghĩa, và hai phản ví dụ không có đường tính. |
| Đánh giá: bất biến | s04-08 | Có bất biến và bảng ba bước. Thiếu lý do «đúng n cặp». Không nối với số liệu của ví dụ. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s04-09 | **Lệch:** có byte (I, H) và bộ nhớ, nhưng **không có số phép toán**. Không gọi tên tốt nhất, xấu nhất, trung bình. I của ví dụ bốn trang (112) không có. Lượt tính δ không được tính vào chi phí. |
| Cải tiến | s04-10 → mạch 5 | s04-10 nêu đúng giới hạn để chuyển sang mạch 5. **Lệch nhỏ:** Combine là một cải tiến nhưng bị gộp vào thuật toán chính ngay từ đầu, không đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). |
| Bài tập cuối mạch | s04-11 | Đúng vị trí. Không có mã «Bài tập 03.x» như các mạch khác. |

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### 1. s04-07: định nghĩa φ và viết đường tính cho hai phản ví dụ
- Đổi «φ» thành «hoàn tất βz + c». Hoặc thêm ở chú thích dòng 1 của REDUCE-HOÀN-TẤT (s04-04): «φ(z) = βz + c».
- Đổi bảng thành **hình ba ô «làm sai → hậu quả»**, dùng chung sơ đồ hai tác vụ của s04-05:
  - **Ô 1, Combine áp βz + c:** tác vụ 1 gửi 4/5·1/8 + 1/20 = 3/20, tác vụ 2 gửi 4/5·1/4 + 1/20 = 1/4. Reduce cộng lại được 2/5 = 7/20 + **1/20**. Tô đỏ chữ «c bị cộng hai lần».
  - **Ô 2, bậc cục bộ:** nói rõ khi nào bản ghi bị cắt, ví dụ L chia theo byte nên một trang có rất nhiều liên kết bị cắt đôi. Vẽ (A, 2, [B, C]) ở tác vụ 1 và (A, 1, [D]) ở tác vụ 2. A gửi 1/8 + 1/8 + 1/4 = 1/2 thay vì 1/4. Tổng z là 5/4, nên tổng điểm là 4/5·5/4 + 4·1/20 = 6/5.
  - **Ô 3, thiếu bản ghi nút cụt:** biến thể C cụt, δ đọc được 0 thay vì 1/4, nên c = 1/20 thay vì 1/10. Giữ nguyên số của trang hiện tại.
- Thêm **ô 4, bỏ cặp khởi tạo**, vì đây là chỗ duy nhất làm rõ vai trò của cặp này:
  - Thêm trang E chỉ trỏ tới A, tức một trang mới chưa ai trỏ tới. Lấy n = 5, r = u = 1/5, β = 4/5, nên c = 1/25.
  - Không ai gửi gì cho E. Bỏ (E, 0) thì không có khóa E, Reduce không chạy cho E, và đầu ra chỉ còn 4 cặp, tổng 24/25.
  - Có (E, 0) thì Reduce E cho z = 0, và điểm của E là c = 1/25.

### 2. s04-03 và s04-05: cho thấy vì sao cần cặp khởi tạo ngay ở phần ý tưởng
- Ô Lý do ở dòng 3 của bảng s04-03 hiện chỉ ghi «nhận c». Đổi thành: «trang không ai trỏ tới vẫn có khóa, nhận c».
- Trong hình bên phải, thêm một hộp mờ «Reduce khóa E: chỉ có (E, 0), z = 0, trả c». Đây là chỗ (A, 0) không làm được, vì A đã có liên kết vào.
- Trên s04-05, cặp viền đứt nên có chú thích nhỏ «ở đồ thị này mọi trang có liên kết vào; (i, 0) phòng trang như E».

### 3. Trang mới «Tính chất: một vòng là tổng theo đích rồi hoàn tất một lần» (chèn trước s04-03)
Đây là phần tính chất còn thiếu theo NT-DSFA-14. Nó cũng là nền cho ý tưởng của Combine.
- **Hình trên:** công thức F(r)_A của s03-06 với ngoặc dưới chia hai phần:
  - phần «tổng các phần nhận: cộng được ở bất kỳ đâu, theo bất kỳ nhóm nào»;
  - phần «×β, +c: đúng một lần, ở cuối».
- **Hình dưới:** ba cách nhóm cùng cho z_A = 3/8.
  - Tất cả ở Reduce: 0 + 1/8 + 1/4.
  - Hai tác vụ: (0 + 1/8) + 1/4. Gắn nhãn «đây là Combine».
  - Phản ví dụ: hoàn tất hai lần ra 2/5, nhãn «sai». Trang s04-07 khi đó chỉ cần trỏ về đây.
- **Mệnh đề ngắn:** cộng có tính kết hợp và giao hoán nên gộp sớm vẫn giữ tổng. βz + c thì không cộng dồn được, vì c bị lặp.

### 4. s04-04: nói rõ giả thiết tạm, đổi tên ký hiệu, chỉ chỗ tính δ
- Sửa dòng giả thiết thành: «mỗi tác vụ giữ cả r (tạm bỏ ràng buộc B_max của s01-11; s04-10 trả lại)». Có thể thêm cụm này vào dòng phụ đề của s04-00.
- Đổi L_i của REDUCE-HOÀN-TẤT thành V_i («các giá trị của khóa i») để không trùng với L.
- Truyền β và c vào hàm: REDUCE-HOÀN-TẤT(i, V_i, β, c).
- Đặt tên cho Combine: GỘP-CÙNG-KHÓA.
- Chú thích dòng 1: «δ: danh sách nút cụt lập một lần; mỗi vòng cộng r trên danh sách đó, không đọc lại L». Nếu tác giả muốn quét lại L thì phải cộng S_adj + 8n vào I ở s04-09.

### 5. s04-05 và s04-06: một sơ đồ liền mạch, gắn với mã giả
- Trên s04-05, ghi nhãn «MAP-LIÊN-KẾT d.1» cho các cặp viền đứt và «d.2» cho các cặp còn lại. Ghi «GỘP-CÙNG-KHÓA» cho hàng «gộp».
- Trên s04-06, giữ hàng hộp «gom theo khóa» và thêm **một lượt bấm trước bảng**: tám thẻ của hàng «gộp» bay vào bốn hộp Reduce, mỗi khóa một màu. Học sinh khi đó thấy được bước gom theo khóa mà không cần lật lại trang trước.
- Dòng cuối s04-06 ghi rõ: «Không Combine: 7 + 5 = 12 = n + m cặp (n cặp khởi tạo, m cạnh)». Câu này nối thẳng sang H = 12(n + m) ở s04-09.

### 6. s04-08: nối bất biến với số liệu của ví dụ
- Thêm cột thứ ba «khóa A trong ví dụ»:
  - phát cặp: 0 + 1/8 + 1/4 = 3/8;
  - gộp: 1/8 + 1/4 = 3/8;
  - hoàn tất: 4/5·3/8 + 1/20 = 7/20.
  - 3/8 chính là (M₀u)_A đã tính ở s02-02.
- Thêm vào ô «phát cặp»: «mỗi trang có bản ghi nên có (i, 0), nên có đúng n khóa và đúng n cặp ra». Câu này lấp chỗ hở của chữ «n cặp» trong mệnh đề.

### 7. s04-09: định nghĩa q đúng và bổ sung thời gian, tốt nhất, xấu nhất
- Định nghĩa lại: «q = tổng qua các tác vụ của số khóa khác nhau trong tác vụ đó».
- Dòng ví dụ bốn trang ghi rõ:
  - H: «144 | 48 (1 tác vụ); 96 (2 tác vụ)»;
  - thêm dòng «bốn trang, I = 48 + 8·4·2 = 112».
- Thêm dòng **phép toán**: Map phát n + m cặp, Reduce làm n + m phép cộng và n lần hoàn tất, δ cần |D| phép cộng. Tổng cỡ 4n + m như MỘT-VÒNG-DỊCH-CHUYỂN của mạch 3. Khác biệt nằm ở byte, không nằm ở phép toán.
- Gọi tên các trường hợp của H khi có Combine:
  - **tốt nhất** 12n, khi một khóa chỉ xuất hiện trong một tác vụ, ví dụ P_Map = 1;
  - **xấu nhất** 12(n + m), khi mỗi tác vụ không có khóa nào lặp. Đây là trường hợp của bài tập s04-11;
  - **trung bình:** giữa hai mức, phụ thuộc cách chia L.

### 8. s04-10: tách trục bộ nhớ và trục byte qua mạng
- Thanh H (1,32·10¹¹ byte qua mạng) đang nằm cùng trục với vạch B_max, và vạch nét đứt kéo xuyên qua nó. Sinh viên dễ tưởng H cũng phải nhỏ hơn B_max.
- Đề xuất: bỏ vạch B_max ở hàng H, hoặc tách thành hai trục nhỏ có tiêu đề «bộ nhớ một tác vụ» và «byte vào Reduce».
- Tiêu đề «một tác vụ không giữ nổi r» chưa khớp kết luận «mảng tổng 8n > B_max». Đổi thành «Một tỷ trang: chia r chưa đủ, mảng tổng cũng vượt B_max».

### 9. s04-01 gộp với s04-02 (tạo chỗ cho trang mới ở mục 3)
- **Bên trái:** bảng liên kết ra của s04-01, đặt tên «L» trong định nghĩa. Mỗi dòng nối bằng mũi tên tới cột tương ứng của M₀, lấy ma trận của s02-01. Dòng A viền đậm, ứng với cột A gồm ba ô 1/3.
- **Bên phải:** công thức S_dense và S_adj với chú thích. Ghi rõ «mã nguồn không lưu vì bản ghi xếp theo thứ tự nguồn». Thêm một dòng số: «một tỷ trang: 4,4·10¹⁰ so với 8·10¹⁸ byte».
- Bỏ thang log, vì s01-12 đã có thanh 8·10¹⁸ và vạch B_max.

### 10. s04-11 (nhỏ)
Đánh số bài tập cho thống nhất với các mạch khác. Có thể gợi ý: «khóa trong một bản ghi đều khác nhau khi không có khuyên».

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 71 trang: mạch 1 có 12, mạch 2 có 13, mạch 3 có 14, mạch 4 có 12, mạch 5 có 12, mạch 6 có 8. Mạch 7 là bài tập trên lớp nên không tính. Trần là 72.

- **Thêm 1 trang:** trang «Tính chất: tổng theo đích rồi hoàn tất một lần» (mục 3).
- **Bớt 1 trang:** gộp s04-01 với s04-02 (mục 9).
- **Mạch 4 vẫn 12 trang, cả bài vẫn 71 trang.** Mọi đề xuất còn lại đều sửa ngay trên trang hiện có, không thêm trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

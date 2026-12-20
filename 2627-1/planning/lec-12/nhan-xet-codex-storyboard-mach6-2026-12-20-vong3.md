# Nhận xét của Codex: storyboard mạch 6 "— Tổng kết", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach6-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard Bài 12 — Mạch 6. Tổng kết

*Rà soát bản sau chỉnh sửa, gồm 10 trang từ `lec12-s06-00` đến `lec12-s06-08`, kể cả `lec12-s06-03b`.*

## 1. Kể lại như sinh viên

Phần này chỉ dựa trên nội dung **Mặt trang** và mô tả hình dự kiến của mạch 6. Em chưa sử dụng ghi chú bài giảng, lời giảng hay nội dung các mạch trước để bổ sung những bước còn thiếu.

### 1.1. Ý đồ của phần này

Em cần biết khi nào nên dùng chỉ mục và khi nào nên quét cả bảng, vì ngay cả khi có chỉ mục, việc tìm các bản ghi phù hợp vẫn có thể chậm hơn quét. Điều này quan trọng khi hệ thống phải phục vụ 100 truy vấn mỗi giây. Phần này đi từ tổng hợp công thức, so sánh các phương pháp, chọn cấu trúc theo truy vấn đến kiểm tra bằng số liệu và vận dụng vào bài tập có phép phủ định.

*Các trang `lec12-s06-00` đến `lec12-s06-06`.*

Em hiểu mục đích chung, nhưng chưa biết những đặc điểm nào của cách lưu dữ liệu khiến cùng một chỉ mục lúc nhanh hơn, lúc chậm hơn quét. **Không rút ra được từ trang chiếu** `lec12-s06-03`, `lec12-s06-05`.

### 1.2. Các phương pháp và thuật toán

#### Quét tuyến tính — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`

- **Ý tưởng.** Đọc lần lượt dữ liệu để tìm các bản ghi thỏa điều kiện.
- **Cách chạy.** Em đọc liên tiếp các khối của tệp, kiểm tra các bản ghi và giữ lại những bản ghi phù hợp.
- **Vì sao giải được.** Xem hết dữ liệu thì không bỏ sót kết quả. Phương pháp này dùng được cho mọi điều kiện và mọi tệp.
- **Điểm đặc trưng.** Đây là phương án để so sánh với các phương pháp còn lại. Khi phần lớn bản ghi đều khớp, quét có thể là lựa chọn tốt.

Vì sao đọc liên tiếp nhiều khối có thể nhanh hơn đọc một số ít khối ở các vị trí khác nhau — **không rút ra được từ trang chiếu** `lec12-s06-02`, `lec12-s06-03`.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

- **Ý tưởng.** Tận dụng thứ tự của tệp để tìm một khóa với ít lần đọc khối.
- **Cách chạy.** Em biết tệp phải được xếp theo khóa và với 400 khối thì cần đọc tối đa 9 khối.
- **Khác quét.** Phương pháp này có thể bỏ qua nhiều khối nhưng cần tệp đã xếp.

Đọc khối nào trước, so khóa cần tìm với những giá trị nào, loại bỏ phần nào của tệp và vì sao không bỏ sót kết quả — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Tra cứu điểm trên B+-Tree — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

- **Ý tưởng.** Đi theo một đường trong cây cân bằng để tìm bản ghi mang khóa cần tìm.
- **Cách chạy.** Trong ví dụ, em đi từ gốc qua hai nút trong, đến lá rồi đọc khối chứa bản ghi. Nếu ba mức trên đã có trong bộ nhớ, em chỉ phải đọc lá và khối bản ghi từ đĩa.
- **Vì sao giải được.** Đường tìm ngắn giúp giảm số khối phải đọc. Giữ những mức trên trong bộ nhớ còn giảm được ba lần đọc nữa.
- **Khác tìm nhị phân.** Em đi qua các mức của một cây chỉ mục. Cây còn dùng được để tìm một khoảng khóa.

Quy tắc chọn nhánh tại mỗi nút và cách nhận biết khóa không tồn tại — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-03b`.

#### Tra cứu khoảng trên B+-Tree — `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`

- **Ý tưởng.** Dùng thứ tự của khóa để tìm các bản ghi thuộc một hoặc nhiều khoảng.
- **Cách chạy.** Em xác định khoảng cần lấy. Chẳng hạn, em có thể lấy các thành phố từ Brooklyn trở đi hoặc lấy hai khoảng ở hai phía của Brooklyn.
- **Khác truy vấn điểm.** Kết quả có thể gồm nhiều bản ghi. Việc sử dụng chỉ mục còn phụ thuộc vào số bản ghi khớp và việc chỉ mục có phân cụm hay không.

Tìm lá đầu tiên như thế nào, đi tiếp qua các lá ra sao, khi nào dừng và vì sao phân cụm giúp tiết kiệm thời gian — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`.

#### Chèn vào B+-Tree — `lec12-s06-01`

- **Ý tưởng.** Thêm một khóa vào cây với số lần đọc và ghi nút có giới hạn.
- **Cách chạy.** Em biết cần đọc các nút và ghi lại một số nút.
- **Khác tra cứu.** Phép chèn làm thay đổi cây.

Chèn vào đâu, xử lý nút đầy thế nào, khi nào phải tạo gốc mới và vì sao cây vẫn cân bằng — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Tìm một khóa bằng cách xác định thùng chứa nó.
- **Cách chạy.** Em tra bảng địa chỉ trong bộ nhớ rồi đọc một thùng nếu không có tràn.
- **Khác B+-Tree.** Băm có thể chỉ cần đọc một thùng. Sơ đồ đề xuất băm cho truy vấn một khóa, còn truy vấn khoảng dùng B+-Tree.

Cách biến khóa thành địa chỉ, lý do nhiều mục có thể cùng trỏ tới một thùng, cách tách thùng khi đầy và vì sao băm không thuận lợi cho tìm khoảng — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`.

#### Bitmap Index — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`

- **Ý tưởng.** Dùng các bit để kết hợp nhiều điều kiện trên những thuộc tính có ít giá trị.
- **Cách chạy.** Em biết bản ghi được đánh số liên tiếp. Khi phủ định, em phải đảo bit rồi AND với một đối tượng gọi là \(E\).
- **Khác băm.** Bitmap xử lý các điều kiện bằng bit, trong khi băm tìm tới một thùng.

Mỗi bit biểu diễn điều gì, cách ghép các điều kiện, cách đọc kết quả và vì sao phải AND với \(E\) — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`.

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Trả lời truy vấn từ khóa bằng cách kết hợp các danh sách đã xếp tăng.
- **Cách chạy.** Em lấy các danh sách liên quan đến từ khóa, trộn chúng và thu được một danh sách tăng.
- **Khác bitmap.** Phương pháp này thao tác trên danh sách thay vì các dãy bit.

Danh sách chứa những gì, phải so sánh phần tử nào, khi nào xuất một phần tử, khi nào chuyển sang phần tử kế tiếp và vì sao không bỏ sót kết quả — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

- **Ý tưởng.** Viết lại điều kiện phủ định thành các khoảng mà cây có thể tìm kiếm.
- **Cách chạy.** Với câu (a), em giữ Brooklyn và các thành phố đứng sau Brooklyn. Với câu (b), em lấy các thành phố đứng trước và đứng sau Brooklyn, loại chính Brooklyn. Sau đó em cân nhắc quét hoặc tìm những khoảng này trên cây.
- **Vì sao giải được.** Thứ tự từ điển cho phép xác định phần nào của dãy khóa thỏa điều kiện.
- **Khác các ví dụ trước.** Em phải tự chuyển điều kiện thành một hoặc hai khoảng rồi mới chọn cách truy cập dữ liệu.

Vì sao câu (b) thường nên quét, Brooklyn phải chiếm bao nhiêu khối thì nên đổi phương án và cách tính chi phí của hai khoảng — **không rút ra được từ trang chiếu** `lec12-s06-05`.

### 1.3. Các công thức chính

#### Chi phí quét — `lec12-s06-02`, `lec12-s06-03b`

\[
t_S+b_r t_T
\]

Em hiểu có một khoản thời gian chỉ tính một lần và một khoản tăng theo số khối. Đối chiếu với ví dụ, em có thể ghép 400 với số khối, 4 với khoản tính một lần và 0,1 với khoản tính cho mỗi khối. Kết quả là 44 ms cho một lượt quét.

Ý nghĩa vật lý của \(t_S\), \(t_T\) và lý do khoản thứ nhất chỉ tính một lần — **không rút ra được từ trang chiếu** `lec12-s06-02`, `lec12-s06-03b`.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\leq(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Phần thứ nhất cho biết số khối tối đa phải đọc. Em nhân số đó với thời gian đọc mỗi khối để có cận trên của thời gian tìm kiếm. Với 400 khối, em tính được tối đa 9 khối.

Vì sao lấy logarit cơ số hai, làm tròn xuống rồi cộng một và vì sao mỗi khối đều chịu cả hai khoản thời gian — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Cận chiều cao B+-Tree — `lec12-s06-01`, `lec12-s06-06`

\[
h_i\leq\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

Từ câu hỏi tự kiểm tra, em có thể suy đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là số mức. Thay bậc 6 và 20 khóa vào công thức, em có cận trên là 3 mức.

Tại sao cơ số liên quan tới một nửa bậc cây, tại sao phải làm tròn lên và số mức được đếm từ đâu đến đâu — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Truy vấn điểm và khoảng trên B+-Tree — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

\[
(h_i+1)(t_S+t_T)
\]

Nhìn đường tìm ở `lec12-s06-03b`, em hiểu cây có bốn mức, mỗi mức đọc một khối. Cộng thêm một khối chứa bản ghi, tổng cộng là năm khối. Nhân với thời gian đọc mỗi khối để có thời gian tra cứu.

\[
\leq h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\quad\text{nút}
\]

Em hiểu đây là giới hạn số nút cần đọc khi tìm khoảng, phụ thuộc vào chiều cao cây, bậc cây và số lượng kết quả khớp.

Mẫu số biểu diễn gì, số cộng một cuối cùng là nút nào và kết quả đã bao gồm các khối chứa bản ghi hay chưa — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Chèn B+-Tree — `lec12-s06-01`

\[
\text{Đọc }h_i,\qquad \text{ghi }\leq 2h_i+1\text{ nút}
\]

Em hiểu số nút đọc bằng chiều cao cây và số nút ghi tối đa bằng hai lần chiều cao cộng một.

Vì sao phải nhân hai, cộng một và những nút nào được ghi — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`

\[
2^{g-g_j}
\]

Kết quả cho biết có bao nhiêu mục trong bảng địa chỉ cùng trỏ tới thùng \(j\). Khi bảng nằm trong bộ nhớ và không tràn, chi phí tra cứu là \(t_S+t_T\), tương ứng với việc đọc một thùng.

Hai đại lượng \(g,g_j\) đo gì, vì sao lấy hiệu rồi lũy thừa hai và điều đó liên hệ thế nào với việc chỉ đọc một thùng — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\left\lceil n_r/w\right\rceil
\]

Em hiểu phép chia rồi làm tròn lên cho số phép toán cần thực hiện.

\(n_r\) và \(w\) đo gì, mỗi phép toán xử lý bao nhiêu bit, công thức áp dụng cho phép logic nào và phủ định có cần thêm phép toán hay không — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Trộn danh sách — `lec12-s06-01`, `lec12-s06-02`

\[
\leq |L_1|+|L_2|
\]

Em cộng độ dài hai danh sách để có giới hạn số lần so sánh.

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu có hai khoản chi phí ban đầu và một khoản phụ thuộc vào tổng số khối của hai danh sách khi chúng được lưu liền nhau.

Vì sao mỗi lần so sánh làm công việc còn lại giảm đi, vì sao phải tính hai lần \(t_S\) và công thức có bao gồm bước tìm danh sách theo từ khóa hay chưa — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Khi nào quét nhanh hơn chỉ mục — `lec12-s06-03`

\[
(4+m)\cdot4{,}1\leq44\iff m\leq6
\]

Em hiểu vế trái là chi phí sử dụng chỉ mục, vế phải là chi phí quét. Số bản ghi khớp tăng làm phương án dùng chỉ mục tốn thời gian hơn. Khi vượt sáu bản ghi, trang kết luận nên quét.

Vì sao có số 4, vì sao mỗi bản ghi làm tăng thêm 4,1 ms và ngưỡng sáu bản ghi chỉ đúng trong hoàn cảnh nào — **không rút ra được từ trang chiếu** `lec12-s06-03`.

#### Thời gian cho 100 truy vấn — `lec12-s06-03b`

\[
\begin{aligned}
100(4+400\cdot0{,}1)&=4\,400\\
100\cdot5(4+0{,}1)&=2\,050\\
100\cdot2(4+0{,}1)&=820<1\,000
\end{aligned}
\]

Đây là công thức em có thể kể lại rõ nhất.

- Số 100 là số truy vấn cần thực hiện trong một giây.
- Quét phải đọc 400 khối cho mỗi truy vấn.
- Cây khi đệm rỗng phải đọc năm khối, gồm bốn nút cây và một khối bản ghi.
- Giữ ba mức trên trong bộ nhớ giúp giảm số khối phải đọc xuống còn hai.
- Em nhân chi phí một truy vấn với 100 rồi so với 1 000 ms. Chỉ phương án cuối nằm trong giới hạn.

Em đã hiểu nguồn gốc các hệ số 5 và 2. Tên gọi hai thành phần thời gian 4 ms và 0,1 ms, cùng phạm vi áp dụng của kết luận về thông lượng — **không rút ra được từ trang chiếu** `lec12-s06-03b`.

---

## 2. Đánh giá việc thực hiện các đề xuất lần trước

Sau phần kể lại, tôi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md`.

**Bản sửa tiến bộ rõ rệt ở `lec12-s06-03` và `lec12-s06-03b`.** Sinh viên đã có thể tự tính được kết quả quan trọng nhất của tình huống mở đầu. Khoảng trống lớn nhất còn lại là giải thích điều gì khiến lựa chọn thay đổi khi dữ liệu hoặc bộ đệm thay đổi.

### `lec12-s06-00` — Mở bằng một quyết định cụ thể

**Thực hiện một phần.**

Dòng từ khóa mới đã đưa vào số bản ghi khớp và số khối đọc. Đây là hai đại lượng cần thiết để chuyển từ loại truy vấn sang chi phí.

Tuy nhiên, đề xuất đưa bảng 400 khối và câu hỏi lựa chọn trở lại trang mở mạch chưa được thực hiện. Câu dẫn hiện tại vẫn khá khái quát, trong khi ngay sau đó sinh viên phải đọc hai bảng công thức dày đặc.

### `lec12-s06-01` — Giải thích ý nghĩa công thức

**Thực hiện một phần nhỏ trong vòng sửa này.**

Đổi tên hàng thành “B+-Tree: điểm; khoảng” giúp nhận ra thứ tự hai công thức. Việc giữ dấu bất đẳng thức, đơn vị số nút, số phép toán và số lần so sánh là đúng.

Tuy nhiên, nhận định trong phần **Số đếm** rằng tên hàng đã cho biết ý nghĩa của hai số cộng một là quá lạc quan. Tên hàng chỉ giúp ghép công thức với loại truy vấn. Sinh viên vẫn phải tự tìm hiểu số cộng một là khối dữ liệu hay lá cuối.

Các đề xuất chưa được thực hiện gồm:

- Ghi nghĩa của \(n,N,m,g,g_j,w\).
- Phân biệt trực tiếp thời gian truy vấn điểm với số nút truy vấn khoảng.
- Giải thích cơ sở của cận số nút ghi khi chèn.
- Gắn công thức với một ví dụ đếm nút thực tế.

Hình ở `lec12-s06-03b` đã giải thích được một phần cho hàng truy vấn điểm. Hàng truy vấn khoảng vẫn thiếu minh họa tương ứng.

### `lec12-s06-02` — Nhắc lại cách thuật toán hoạt động

**Chưa thực hiện trên mặt trang.**

Storyboard ghi rõ đã chọn phương án dự phòng, giữ bảng hiện tại và chuyển các thao tác đặc trưng vào ghi chú diễn giả vì giới hạn 60 chữ.

Đây là một quyết định có lý do về bố cục. Tuy nhiên, xét từ phía sinh viên chỉ đọc trang chiếu, kết quả gần như không thay đổi so với lần trước.

Các ô “cân bằng”, “đúng từng bit”, “kết quả tăng” vẫn khó giúp người học khôi phục cách chạy thuật toán.

Phần điều kiện chi phí của băm và danh sách đảo được giữ tốt. Ba giới hạn quan trọng từng được đề nghị vẫn chưa hiện rõ:

- Chi phí truy vấn điểm của cây đang xét trường hợp tìm thấy bản ghi và đệm rỗng.
- Chi phí bitmap áp dụng cho một phép AND hoặc OR trên hai bitmap.
- Chi phí đọc hai danh sách chưa bao gồm việc tra từ điển.

### `lec12-s06-03` — Sơ đồ chọn cấu trúc và phản ví dụ

**Thực hiện tốt phần sơ đồ, thực hiện một phần phần phản ví dụ.**

Những thay đổi đáp ứng trực tiếp nhận xét lần trước:

- Một khóa có cả hai lựa chọn B+-Tree và băm.
- Băm có đủ hai nhãn về bảng trong bộ nhớ và không tràn.
- Chỉ mục đảo đã có điều kiện danh sách tăng.
- Nhánh truy vấn khoảng có điều kiện phân cụm hoặc ít kết quả.
- Có bất đẳng thức và mốc \(m\leq6\).

Sơ đồ mới nhất quán hơn với trang kế tiếp, nơi B+-Tree được sử dụng cho truy vấn điểm.

Tuy nhiên, phản ví dụ mới thể hiện kết quả đại số. Hai trường hợp sát ngưỡng 6 và 7 bản ghi chưa được thể hiện bằng hình hoặc số liệu thời gian. Các giả thiết tạo ra ngưỡng này cũng chưa xuất hiện.

Đây hiện là vấn đề chuyên môn cần sửa trước tiên.

### `lec12-s06-03b` — Giải thích kết quả 820 ms

**Thực hiện rất tốt, gần đầy đủ.**

Trang này đã tiếp thu hầu hết đề xuất cụ thể của lần trước:

- Đường tìm gồm đúng năm đối tượng, kể cả khối bản ghi.
- Có khung bộ nhớ quanh ba mức trên.
- Có hai ngoặc đếm năm khối và hai khối.
- Tên các thanh phân biệt được trạng thái bộ đệm.
- Ba công thức đều bắt đầu từ dữ kiện của mô hình.
- Màu của hai thành phần thời gian thống nhất với mạch 2.
- Thanh thời gian cùng tỷ lệ và vạch một giây cho phép kiểm tra kết luận bằng mắt.

Ba kết quả 4 400 ms, 2 050 ms và 820 ms đều đúng với Tình huống 12.1.

Đây là trang có sự kết hợp tốt nhất giữa hình, công thức và quyết định trong toàn mạch.

Phần còn thiếu chủ yếu là nêu rõ đang xét 100 truy vấn điểm và chỉ tính thời gian I/O trong mô hình đã cho.

### `lec12-s06-04`, `lec12-s06-05` — Bài tập Brooklyn

**Đã sửa cách diễn đạt kết luận, chưa thực hiện phần trực quan hóa.**

Câu (b) đã đổi từ cách diễn đạt tuyệt đối sang “quét hợp lý, trừ khi…”. Đây là cải thiện vì sinh viên nhận ra có trường hợp ngoại lệ.

Tuy nhiên:

- Chưa có hai dải khóa để biểu diễn một khoảng và hai khoảng.
- Chưa có hai phân bố dữ liệu đối lập.
- Ô “Chọn” của câu (b) vẫn ghi duy nhất “quét”.
- Chưa có căn cứ để sinh viên tự đánh giá chi phí của hai phương án.
- Đề xuất về điều kiện không có giá trị NULL chưa xuất hiện trên mặt trang.

Vấn đề chính của bài tập vẫn là sinh viên có thể nhớ đáp án nhưng khó giải thích khi nào đáp án thay đổi.

Thư mục rà soát không có `exercises.md`, nên tôi chưa kiểm tra được nguyên văn lời giải chính thức mà storyboard viện dẫn. Các nhận xét về chi phí dưới đây dựa vào `ghi-chu.md`.

### `lec12-s06-06` — Câu hỏi tự kiểm tra

**Giữ được cải thiện cũ, chưa tiếp thu thêm các đề xuất của lần trước.**

Câu đầu yêu cầu giải thích vì sao cần tối đa 9 khối. Hai câu còn lại vẫn giữ nguyên.

Các đề xuất về bản ghi bị xóa, phân biệt chiều cao với số khối đọc và kiểm tra trực tiếp năng lực lựa chọn cấu trúc chưa xuất hiện.

Điều đáng tiếc là `lec12-s06-03` và `lec12-s06-03b` hiện đã cung cấp đủ chất liệu để đặt một câu hỏi tổng hợp rất tốt.

### `lec12-s06-07`, `lec12-s06-08` — Bài tập và tài liệu

**Đáp ứng chức năng chính, chưa thay đổi đáng kể.**

`lec12-s06-07` phân nhóm bài tập theo nội dung kiến thức, ghi rõ bài đã làm trên lớp và có liên kết đến học liệu. `lec12-s06-08` có dòng nối sang Bài 13.

Đề xuất tách bài tự làm với bài trên lớp và nhóm tài liệu theo nhu cầu tra cứu chưa được thực hiện. Đây là những chỉnh sửa có mức ưu tiên thấp.

---

## 3. Những điểm cần sửa trước khi dựng trang chiếu

### 3.1. `lec12-s06-03` — Làm rõ vì sao chỉ thêm một bản ghi lại đổi lựa chọn

**Ưu tiên cao nhất.**

Câu kết luận hiện tại là:

> Chỉ mục không phân cụm, \(m>6\): quét nhanh hơn.

Sinh viên rất dễ ghi nhớ thành quy tắc chung rằng cứ có từ bảy bản ghi khớp thì nên quét.

Theo Nhận xét 12.19 của `ghi-chu.md`, ngưỡng này được tính trong một trường hợp cụ thể:

- Bảng `takes` có 400 khối.
- Cây cao bốn mức, bộ đệm ban đầu rỗng.
- Các khóa khớp nằm trên cùng một lá.
- Mỗi bản ghi khớp cần một lần đọc ngẫu nhiên riêng.
- Mỗi lần đọc ngẫu nhiên tốn 4,1 ms.
- Quét cả bảng tốn 44 ms.

Ngoài ra, hình hiện tại đặt “khớp phần lớn” trên nhánh quét, trong khi bảy bản ghi trong 10 000 bản ghi đã có thể khiến quét nhanh hơn. Hai thông tin này cần được kết nối để sinh viên hiểu rằng tỷ lệ khớp chỉ là một trong các yếu tố quyết định.

#### Hình đề xuất

Giữ sơ đồ năm nhánh ở phần trên. Đặt quét thành một phương án đối chiếu chung ở phần dưới, với nhãn “Quét 400 khối, 44 ms”.

Ngay dưới nhánh B+-Tree khoảng, bố trí hai hàng khối nhỏ:

- Hàng thứ nhất có bốn ô nút cây, tiếp theo là sáu ô dữ liệu rải rác. Ghi “6 bản ghi”, “41 ms”.
- Hàng thứ hai có cùng bốn ô nút cây và bảy ô dữ liệu rải rác. Ghi “7 bản ghi”, “45,1 ms”.
- Ô dữ liệu thứ bảy dùng viền đậm.
- Một đường chuẩn đứng đánh dấu 44 ms nếu dùng thanh thời gian thay cho các ô khối.

Dùng các nhãn ngắn “Cây 4 mức”, “Đệm rỗng”, “Một lá”, “Mỗi bản ghi một lần đọc” để xác định phạm vi ví dụ.

Có thể thay bất đẳng thức duy nhất bằng hai dòng:

\[
\begin{aligned}
m=6:\quad (4+6)\cdot4{,}1&=41<44\\
m=7:\quad (4+7)\cdot4{,}1&=45{,}1>44
\end{aligned}
\]

Câu kết luận đề xuất:

> Với dữ kiện này, từ bảy bản ghi rải rác, quét nhanh hơn.

Sinh viên sẽ nhìn thấy chi phí phát sinh từ chính bản ghi thứ bảy và tự suy ra ngưỡng lựa chọn.

### 3.2. `lec12-s06-03b` — Giữ thiết kế hiện tại, bổ sung phạm vi kết luận

Trang này chỉ cần sửa nhẹ.

#### Phân biệt hai con số 4

Ở `lec12-s06-03`, số 4 trong \(4+m\) là số nút trên đường tìm. Sang `lec12-s06-03b`, số 4 trong \(4+0{,}1\) lại là thời gian định vị tính bằng mili giây.

Đây là hai đại lượng có cùng giá trị số, rất dễ gây nhầm cho sinh viên.

Đề nghị đặt hai nhãn trên hình hoặc cạnh công thức:

- **Định vị 4 ms**, dùng màu xanh lam.
- **Truyền khối 0,1 ms**, dùng màu nâu.

Trên đường tìm, dùng hình chữ nhật khác biệt cho khối bản ghi và ghi “4 mức” cạnh phần cây. Khối bản ghi nằm ngoài ngoặc bốn mức nhưng trong ngoặc năm khối.

Cách này cũng giúp giải thích tại sao quét chỉ có một số hạng định vị, còn đọc năm khối rải rác phải trả khoản đó năm lần.

#### Giới hạn kết luận theo mô hình

Tiêu đề hiện tại có thể khiến sinh viên hiểu rằng mọi B+-Tree có bộ đệm đều đáp ứng được 100 truy vấn mỗi giây.

Có thể thay bằng:

> **100 truy vấn điểm chỉ cần 820 ms đọc đĩa**

Câu dẫn:

> Giữ ba mức trên trong bộ nhớ, mỗi truy vấn chỉ đọc lá và khối bản ghi.

Gắn nhãn “100 truy vấn điểm” hoặc “Thời gian I/O” với nhóm thanh nếu không muốn đổi tiêu đề.

Theo Định nghĩa 12.3, mô hình bỏ qua thời gian CPU và ghi kết quả. Kết luận cần phản ánh đúng phạm vi này.

### 3.3. `lec12-s06-01` — Giúp sinh viên phân biệt các đại lượng đang đếm

Bảng hiện tại có đủ kết quả quan trọng, nhưng sinh viên phải nhớ quá nhiều ký hiệu cùng lúc.

Đề nghị giữ bảy hàng và ba cột. Rút tiêu đề thành **Kết quả | Giả thiết | Đếm gì?** để dành chỗ cho nhãn giải nghĩa.

#### Truy vấn điểm và khoảng

Đây là hàng cần ưu tiên nhất. Tách nội dung thành hai dòng trong cùng ô và ghi nhãn trực tiếp:

\[
\text{Điểm:}\quad
(\underbrace{h_i}_{\text{nút cây}}+
\underbrace{1}_{\text{khối bản ghi}})(t_S+t_T)
\]

\[
\text{Khoảng:}\quad
\leq h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+
\underbrace{1}_{\text{lá cuối}}
\quad\text{nút}
\]

Cần làm nổi bật rằng kết quả thứ hai mới đếm các nút chỉ mục. Muốn lấy bản ghi còn phải tính thêm chi phí đọc dữ liệu.

Hình `lec12-s06-03b` đã minh họa rất tốt số cộng một thứ nhất. Với số cộng một thứ hai, có thể dùng lại ví dụ El Said tới Kim của mạch 3.

**Hình thu nhỏ đề xuất.** Hai nút trong dẫn xuống ba lá liên tiếp. Khoanh bốn tên El Said, Gold, Katz, Kim. Đánh dấu Mozart ở lá cuối là vị trí dừng. Phía dưới ghi “Thực tế 5 nút”, “Tối đa 6 nút”.

Sinh viên sẽ thấy một cận trên có thể lớn hơn số nút thực sự phải đọc.

#### Các hàng còn lại

- **Cận chiều cao.** Gắn \(n\) với “bậc cây”, \(N\) với “khóa ở lá”, \(h_i\) với “số mức”.
- **Chèn.** Thay nhãn chung bằng “Chèn, tách khi đầy”. Hai nút sau mỗi lần tách và khả năng tạo gốc mới giúp giải thích \(2h_i+1\).
- **Băm mở rộng.** Thay “chèn theo thuật toán” bằng lời nhắc về tiền tố chung của các mục trỏ tới thùng.
- **Bitmap.** Ghi “AND/OR từng từ máy”. Nhãn này xác định được phạm vi công thức.
- **Trộn danh sách.** Giữ đơn vị số phép so sánh.

Nếu không thể đưa toàn bộ vào giới hạn 60 chữ, ưu tiên giải thích hai công thức B+-Tree và đơn vị đo. Những nội dung này liên quan trực tiếp tới bài toán lựa chọn của mạch 6.

### 3.4. `lec12-s06-02` — Thay một phần tính chất bằng thao tác có thể hình dung

Tôi đồng ý với quyết định không thêm một trang tổng kết mới. Tuy nhiên, có thể cải thiện trực giác bằng cách thay nội dung của một số ô hiện tại.

Trong cột “Bảo đảm”, ưu tiên các cụm từ vừa mô tả thao tác vừa gợi ra lý do thuật toán có ích:

- **Quét:** “Đọc liền, xét hết”.
- **Tìm nhị phân:** “Xét giữa, bỏ nửa”.
- **B+-Tree:** “Xuống lá, lần lá kế”.
- **Băm mở rộng:** “Tiền tố chọn thùng”.
- **Bitmap:** “Ghép bit cùng vị trí”.
- **Trộn danh sách:** “So đầu, tiến con trỏ”.

Cận số khối của tìm nhị phân hiện xuất hiện cả trong cột “Bảo đảm” và cột “Chi phí”. Có thể tận dụng phần lặp này để dành chỗ cho thao tác.

Không nhất thiết thay cả sáu ô cùng lúc. Nếu phải lựa chọn, nên ưu tiên băm, bitmap và trộn danh sách vì ba phương pháp này không có đường chạy minh họa ở các trang tiếp theo của mạch 6.

#### Ba hình thu nhỏ có thể thay một phần chữ

**Băm mở rộng.** Vẽ bốn mục `00`, `01`, `10`, `11`. Hai mục đầu cùng trỏ tới thùng `0`. Đánh dấu khóa có giá trị băm bắt đầu bằng `01`. Ghi \(g=2\), \(g_j=1\) và hai mũi tên đi vào thùng.

Sinh viên thấy ngay vì sao hai mục địa chỉ có thể dùng chung một thùng mà tra cứu chỉ đọc một thùng.

**Bitmap.** Hai dãy `1010` và `0110`, đặt thẳng cột. Bên dưới là kết quả AND `0010`. Viền đậm cột thứ ba.

Sinh viên thấy hai điều kiện cùng đúng tại bản ghi nào.

**Trộn danh sách.** Dùng lại ví dụ `data` và `clean` trong ghi chú. Hai danh sách là `[1, 2]` và `[1, 3]`. Khoanh hai số 1 để xuất kết quả giao. Đánh dấu 2 nhỏ hơn 3 nên con trỏ thứ nhất tiến tiếp rồi hết danh sách.

Nếu bảng không đủ chỗ cho hình, chỉ giữ các nhãn thao tác và tận dụng hình đã có ở mạch trước. Không nên thu nhỏ cả ba ví dụ đến mức khó đọc.

#### Phân biệt đơn vị chi phí

`lec12-s06-02` đang đặt thời gian I/O và số phép toán trên từ máy trong cùng một cột.

Cần ghi rõ đơn vị ở từng hàng:

- Quét, nhị phân, cây và băm tính thời gian đọc đĩa.
- Bitmap tính số phép toán trên từ máy cho một lần AND hoặc OR.
- Trộn danh sách tính thời gian đọc hai danh sách lưu liền nhau, chưa bao gồm tra từ điển.

Sinh viên cần biết rằng không thể trực tiếp so sánh 313 phép toán bitmap với 44 ms quét bảng.

### 3.5. `lec12-s06-04`, `lec12-s06-05` — Biến bài Brooklyn thành một quyết định có căn cứ

Đây là nơi thích hợp nhất để kiểm tra sinh viên đã hiểu sơ đồ chọn cấu trúc hay mới nhớ các nhánh của sơ đồ.

#### Trang đề `lec12-s06-04`

Bổ sung một dải khóa đã xếp theo từ điển:

`Albany` · `Boston` · `Brooklyn` · `Chicago` · `Denver`

Để Brooklyn xuất hiện ở giữa dải. Có thể dùng hai bản sao giống nhau cho hai câu, chưa tô đáp án.

Bổ sung giả thiết `branch_city` không có giá trị NULL nếu sử dụng cách diễn giải theo SQL.

Câu hỏi đề xuất:

> Mỗi điều kiện giữ lại những thành phố nào? Cần tìm mấy khoảng?

Sinh viên có thể trả lời bằng cách chỉ vào hình trước khi viết biểu thức tương đương.

#### Trang lời giải `lec12-s06-05`

Dùng lại đúng dải khóa của trang đề.

- **Câu (a).** Một ngoặc liền từ Brooklyn đến Denver, bao gồm Brooklyn.
- **Câu (b).** Hai ngoặc tách biệt, một từ Albany đến Boston và một từ Chicago đến Denver. Gạch chéo Brooklyn.

Nên ghi đầy đủ biểu thức tương đương của câu (b):

\[
\texttt{branch\_city}<\text{"Brooklyn"}
\quad\lor\quad
\texttt{branch\_city}>\text{"Brooklyn"}
\]

Hiện tại, ô “hai khoảng” chỉ nêu số lượng khoảng. Sinh viên vẫn phải tự xác định hai đầu mút và việc có lấy giá trị Brooklyn hay không.

#### Minh họa vì sao cùng một điều kiện có thể dẫn đến hai lựa chọn

Dùng hai thanh ngang bằng nhau, mỗi thanh biểu diễn 1 000 chi nhánh giả định.

- **Thanh thứ nhất:** 10 chi nhánh ở Brooklyn, câu (b) giữ lại 990 chi nhánh.
- **Thanh thứ hai:** 990 chi nhánh ở Brooklyn, câu (b) giữ lại 10 chi nhánh.

Gạch chéo phần bị loại. Ghi số bản ghi giữ lại cạnh mỗi thanh.

Sau đó đặt câu hỏi:

> Các bản ghi cần lấy nằm liền nhau hay rải rác?

Hai thanh giải thích ảnh hưởng của số bản ghi khớp. Câu hỏi tiếp theo buộc sinh viên xét thêm cách bố trí dữ liệu trên đĩa.

#### Điều chỉnh kết luận lựa chọn

Ô “Chọn” của câu (b) nên đổi từ “quét” thành “thường quét” hoặc “tùy số khối”.

Theo Mệnh đề 12.17 và Nhận xét 12.19, chỉ mục không phân cụm vẫn có thể đáng cân nhắc nếu kết quả rất ít, sau khi tính chi phí tìm cả hai khoảng. Phân cụm và Brooklyn chiếm nhiều khối là một trường hợp thuận lợi cho chỉ mục, nhưng dữ kiện của đề chưa đủ để kết luận phương án tối ưu trong mọi trường hợp.

Câu chốt đề xuất:

> Điều kiện xác định khoảng cần tìm. Số khối phải đọc quyết định cách tìm.

Nếu không đủ chỗ cho cả hai dải khóa và hai thanh phân bố, ưu tiên đặt dải khóa ở `lec12-s06-04` và hai thanh phân bố ở `lec12-s06-05`, đồng thời rút phần bảng lời giải.

### 3.6. `lec12-s06-06` — Kiểm tra khả năng thay đổi quyết định khi giả thiết thay đổi

Đây là cơ hội kết nối trực tiếp hai trang đã được sửa tốt nhất.

#### Câu hỏi tổng hợp đề xuất

> Bảy bản ghi rải rác. Giữ ba mức trên trong bộ nhớ thì còn nên quét không?

Dùng lại đúng các giả thiết của `lec12-s06-03`, ngoại trừ trạng thái bộ đệm.

Khi đệm rỗng:

\[
(4+7)\cdot4{,}1=45{,}1\text{ ms}>44\text{ ms}.
\]

Khi ba mức trên đã nằm trong bộ nhớ và các khóa khớp cùng một lá:

\[
(1+7)\cdot4{,}1=32{,}8\text{ ms}<44\text{ ms}.
\]

**Cùng bảy bản ghi, chỉ thay đổi bộ đệm đã làm đảo ngược lựa chọn.**

Đây là câu hỏi có giá trị sư phạm cao vì sinh viên phải kết hợp kiến thức của hai trang, đồng thời nhận ra ngưỡng sáu bản ghi phụ thuộc vào giả thiết.

Có thể đặt câu hỏi trên ở cuối `lec12-s06-03b` hoặc thay một câu tự kiểm tra tại `lec12-s06-06`. Lời giải có thể để giảng viên chốt sau khi sinh viên trả lời.

#### Cải thiện câu hỏi bitmap

Câu hỏi hiện tại yêu cầu giải thích một ký hiệu chưa được nhắc nghĩa trong mạch 6.

Dùng ví dụ bốn bản ghi, trong đó bản ghi thứ tư đã bị xóa. Mỗi hàng là một dãy bốn ô bit:

```text
Bản ghi          1  2  3  4
Điều kiện B      1  0  0  0
Tồn tại E        1  1  1  0
NOT B            0  1  1  1
NOT B AND E      0  1  1  0
```

Đánh dấu cột thứ tư bằng nét đứt. Khoanh sự khác biệt giữa hai hàng cuối.

Câu hỏi:

> Nếu chỉ đảo bit, bản ghi đã xóa có xuất hiện trở lại không?

Hình này cung cấp trực giác về tính đúng của phép phủ định chỉ bằng bốn cột dữ liệu.

#### Cải thiện câu hỏi chiều cao

Có thể thay câu thứ hai bằng:

> Cây bậc 6, 20 khóa cao tối đa mấy mức? Tìm thấy khóa còn đọc gì?

Theo ghi chú, chiều cao tối đa là ba mức. Khi tìm thấy khóa và đệm rỗng, còn phải đọc một khối bản ghi.

Câu hỏi này kiểm tra đồng thời cận chiều cao và ý nghĩa của số cộng một trên `lec12-s06-01`.

### 3.7. `lec12-s06-00`, `lec12-s06-07`, `lec12-s06-08` — Hoàn thiện đầu và cuối mạch

**`lec12-s06-00`**

Đề nghị thay câu dẫn hiện tại bằng:

> Bảng có 400 khối. Khi nào đọc vài khối là đủ? Khi nào quét lại nhanh hơn?

Giữ các từ khóa mới. Câu hỏi cụ thể sẽ tạo lý do để sinh viên đọc hai bảng tiếp theo.

**`lec12-s06-07`**

Có thể tách danh sách thành ba cột *Mục*, *Tự làm*, *Trên lớp*. Nếu giữ hai cột, dùng kiểu chữ riêng cho các bài đã làm trên lớp để sinh viên dễ xác định phần việc còn lại.

**`lec12-s06-08`**

Giữ dòng nối sang Bài 13. Ưu tiên nhóm tài liệu theo nhu cầu tra cứu như chi phí I/O, chỉ mục trên đĩa và cây tìm kiếm. Liên kết ghi chú bài giảng nên dễ nhận ra hơn các mục sách tham khảo.

---

## 4. Phương án chỉnh sửa trong giới hạn của storyboard

Theo `storyboard-chung.md`, phần giảng đã sử dụng đủ 55 trang. Mạch 6 có 10 trang và 13 phút. Các mạch 2–5 đã trình bày thuật toán và chứng minh, nên phần tổng kết có thể tập trung vào việc giúp sinh viên nhớ lại thao tác và vận dụng kết quả.

Tôi đề nghị **giữ nguyên số trang và thời lượng**. Thứ tự ưu tiên sửa như sau.

1. **`lec12-s06-03`** — Đặt các giả thiết cạnh ngưỡng sáu bản ghi, minh họa hai trường hợp 41 ms và 45,1 ms.
2. **`lec12-s06-03b`, `lec12-s06-06`** — Gắn tên hai thành phần thời gian và đặt câu hỏi thay đổi bộ đệm để sinh viên tự đảo ngược quyết định.
3. **`lec12-s06-04`, `lec12-s06-05`** — Minh họa một khoảng, hai khoảng và ảnh hưởng của phân bố dữ liệu.
4. **`lec12-s06-01`, `lec12-s06-02`** — Thay các ô ít thông tin bằng nhãn giải nghĩa đại lượng và thao tác đặc trưng.
5. **`lec12-s06-00`, `lec12-s06-07`, `lec12-s06-08`** — Hoàn thiện câu hỏi mở mạch và cách trình bày học liệu.

Hai bảng `lec12-s06-01`, `lec12-s06-02` hiện đều đạt 60/60 chữ. Các đề xuất cho hai trang này cần thực hiện bằng cách thay thế và rút gọn nội dung. Khi chuyển trang bài tập sang bố cục có hình, cần tính lại giới hạn chữ theo NT17.

Những minh họa đề xuất đều có thể dựng tĩnh, sử dụng lại dữ kiện và kết quả của bài. Không cần bổ sung thuật toán hay chứng minh mới vào mạch tổng kết.

## 5. Kết luận và chấm điểm

Bản sửa đã khắc phục được một thiếu sót quan trọng của lần trước. Sinh viên có thể nhìn vào `lec12-s06-03b`, đếm các khối, thay số và tự giải thích vì sao 100 truy vấn chỉ cần 820 ms thời gian đọc đĩa.

Điểm cần cải thiện tiếp theo là giúp sinh viên **tự giải thích vì sao một lựa chọn đang đúng có thể trở thành sai khi thay đổi giả thiết**. Cặp ví dụ bảy bản ghi khi đệm rỗng và khi giữ ba mức trên là cách ngắn nhất để đạt mục tiêu này.

Storyboard có ghi miễn tiêu chí “Hiểu trực quan thuật toán” trong điều kiện dừng nội bộ của vòng rà soát. Tôi vẫn chấm đủ bảy tiêu chí theo yêu cầu của báo cáo này. Điểm trực giác thuật toán phản ánh khả năng tự kể lại từ riêng mặt trang mạch 6, không đánh giá thay chất lượng giảng thuật toán ở các mạch trước. Các hình cũng mới được đánh giá theo mô tả dự kiến, chưa thể kiểm tra độ dễ đọc của bản dựng thực tế.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

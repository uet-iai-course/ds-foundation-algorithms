# Nhận xét của Codex: mạch 6 "Tổng kết", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 10 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo đánh giá mạch 6 — Tổng kết

**Bài 12. Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ**

Phạm vi đánh giá gồm 10 trang từ `lec12-s06-00` đến `lec12-s06-08`. Tôi lấy ảnh chụp làm căn cứ chính, đối chiếu `mach.md` để đọc chính xác các công thức. Tệp này không có dấu `⟨bấm k⟩`, nên những trình tự bấm được mô tả dưới đây đều là đề xuất.

## 1. Kể lại như sinh viên

> Trong mục này, em đóng vai sinh viên lần đầu học, chỉ sử dụng những gì nhìn thấy trên 10 trang chiếu. Những kiến thức có thể đã được giảng ở các mạch trước nhưng không xuất hiện ở đây sẽ được đánh dấu rõ.

### 1.1. Ý đồ của phần này

Em hiểu rằng khi tìm kiếm dữ liệu trên đĩa, mình phải quyết định nên quét toàn bộ dữ liệu hay sử dụng một cấu trúc chỉ mục, vì dùng chỉ mục vẫn có thể chậm hơn quét. Phần này tổng hợp các kết quả đã học, so sánh những phương pháp tra cứu, rồi dùng ví dụ 400 khối và bài toán 100 truy vấn mỗi giây để cho thấy lựa chọn còn phụ thuộc vào số bản ghi khớp và bộ nhớ đệm. Cuối cùng, em phải vận dụng những kết quả đó vào một bài tập có điều kiện phủ định và tự kiểm tra kiến thức.

Điều em chưa giải thích được là **vì sao cùng một truy vấn, cách bố trí bản ghi trên đĩa lại có thể làm đảo ngược lựa chọn thuật toán** — không rút ra được từ trang chiếu (`lec12-s06-00`, `lec12-s06-03`).

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ tệp — `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Đọc lần lượt dữ liệu trong tệp để tìm những bản ghi thỏa điều kiện.
- **Cách chạy.** Em bắt đầu đọc tệp, đọc các khối liên tiếp, kiểm tra điều kiện và giữ lại những bản ghi phù hợp.
- **Vì sao làm được.** Vì xem toàn bộ tệp nên có thể áp dụng cho mọi điều kiện.
- **Vai trò.** Đây là phương pháp cơ sở để so sánh với các cách tra cứu khác.

Em biết đọc liên tiếp có lợi, nhưng cơ chế khiến việc đọc liên tiếp rẻ hơn nhiều lần đọc riêng lẻ thì không rút ra được từ trang chiếu (`lec12-s06-02`).

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

- **Ý tưởng.** Tận dụng việc tệp đã được sắp xếp theo khóa để tìm một giá trị mà chỉ cần đọc một số ít khối.
- **Cách chạy.** Em biết phải có tệp đã sắp xếp và có thể chỉ cần đọc tối đa 9 trong 400 khối. Việc chọn khối nào trước, so sánh với cái gì và loại bỏ những khối nào ở mỗi bước thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-02`).
- **Vì sao làm được.** Em biết thứ tự khóa là điều kiện cần, nhưng chưa kể lại được vì sao có thể bỏ qua một phần dữ liệu mà vẫn chắc chắn tìm đúng.
- **Khác quét.** Cần dữ liệu có thứ tự và có thể đọc ít khối hơn.

#### B+-Tree để tìm điểm và tìm khoảng — `lec12-s06-01` đến `lec12-s06-03b`

- **Ý tưởng.** Dùng một cây cân bằng để đi tới vị trí chứa thông tin cần tìm.
- **Cách chạy khi tìm điểm.** Theo hình ở `lec12-s06-03b`, em đi từ nút trên cùng qua hai nút trung gian, đến lá, rồi đến khối chứa bản ghi. Nếu ba mức trên đã ở trong bộ nhớ, em chỉ cần đọc lá và khối bản ghi từ đĩa.
- **Cách chạy khi tìm khoảng.** Em biết B+-Tree hỗ trợ tìm khoảng. Cách tìm đầu khoảng, chuyển sang lá tiếp theo và nhận biết lúc dừng thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-03`).
- **Vì sao làm được.** Em thấy được đường đi qua các mức, nhưng quy tắc chọn nhánh theo giá trị khóa thì không rút ra được từ trang chiếu (`lec12-s06-03b`).
- **Khác tìm nhị phân.** B+-Tree có các mức nút, hỗ trợ cả tìm điểm và tìm khoảng, đồng thời có thể tận dụng bộ nhớ đệm.

#### Chèn vào B+-Tree — `lec12-s06-01`

Em biết việc chèn cần đọc và ghi một số nút tùy thuộc chiều cao cây.

Ý tưởng duy trì cây cân bằng, cách tìm lá cần chèn, xử lý nút đầy, cập nhật nút cha và lý do có giới hạn số lần ghi đều **không rút ra được từ trang chiếu** (`lec12-s06-01`).

Em chỉ nhận ra đây là thao tác thay đổi cấu trúc dữ liệu, trong khi những phương pháp vừa xét dùng để tra cứu.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Dùng một bảng để xác định thùng dữ liệu cần tra khi biết một khóa.
- **Cách chạy.** Em hiểu rằng nếu bảng nằm trong bộ nhớ và không có tràn, em chỉ cần tra một thùng trên đĩa.
- **Vì sao làm được.** Cách biến khóa thành địa chỉ bảng, vì sao nhiều mục có thể cùng trỏ tới một thùng, cách xử lý khi thùng đầy thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-02`).
- **Khác B+-Tree.** Bảng so sánh chỉ nêu truy vấn điểm cho băm, còn B+-Tree được dùng cho cả điểm và khoảng.

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`

- **Ý tưởng.** Dùng các bit để biểu diễn kết quả của những điều kiện trên thuộc tính có ít giá trị.
- **Cách chạy.** Em biết các bản ghi cần được đánh số liên tiếp và có thể dùng phép toán trên bit để kết hợp nhiều điều kiện.
- **Vì sao làm được.** Mỗi bit ứng với cái gì, bit nào được đặt bằng 1, cách kết hợp các dãy bit rồi lấy lại bản ghi thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-02`).
- **Khác băm.** Bitmap được gợi ý cho nhiều điều kiện, trong khi băm được gợi ý cho một khóa.

Câu hỏi về phép NOT và \(E\) khiến em nhận ra còn một điều kiện quan trọng, nhưng \(E\) là gì thì không rút ra được từ trang chiếu (`lec12-s06-06`).

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Dùng các danh sách đã sắp xếp tăng để xử lý truy vấn từ khóa.
- **Cách chạy.** Em biết có hai danh sách và cần so sánh các phần tử của chúng. Cách tạo danh sách từ từ khóa, chọn phần tử để so sánh, dịch chuyển trong danh sách và xuất kết quả thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-02`).
- **Vì sao làm được.** Em chưa biết đang tìm giao hay hợp của hai danh sách, cũng chưa hiểu thứ tự tăng giúp tránh những phép so sánh nào.
- **Khác bitmap.** Một bên biểu diễn bằng danh sách tăng, bên kia biểu diễn bằng các bit.

#### Chọn phương pháp theo số bản ghi khớp — `lec12-s06-03`

- **Ý tưởng.** Tính chi phí sử dụng chỉ mục và chi phí quét, rồi chọn cách rẻ hơn.
- **Cách chạy.** Em lấy số bản ghi khớp, cộng với số mức của cây, tính thời gian đọc rồi so sánh với thời gian quét. Khi khớp 6 bản ghi thì cây nhanh hơn, khi khớp 7 bản ghi thì quét nhanh hơn.
- **Vì sao làm được.** Khi số bản ghi khớp tăng, chi phí đọc qua chỉ mục tăng, còn chi phí quét trong ví dụ giữ nguyên.
- **Khác các phương pháp trước.** Đây là cách chọn giữa những phương pháp đã có.

Vì sao mỗi bản ghi khớp lại được tính như một lần đọc đĩa riêng và trong trường hợp nào cách tính đó không còn đúng thì không rút ra được từ trang chiếu (`lec12-s06-03`).

#### Sử dụng bộ nhớ đệm — `lec12-s06-03b`

- **Ý tưởng.** Giữ những mức trên của cây trong bộ nhớ để giảm số khối phải đọc từ đĩa.
- **Cách chạy.** Em đi qua ba mức đã có sẵn trong bộ nhớ, đọc một lá từ đĩa rồi đọc khối chứa bản ghi. Làm như vậy cho 100 truy vấn.
- **Vì sao làm được.** Mỗi truy vấn giảm từ năm khối đọc xuống hai khối, nên tổng thời gian đọc đĩa giảm xuống dưới một giây.
- **Khác trước.** Vẫn sử dụng cùng một cây nhưng thay đổi nơi lưu những nút thường xuyên được truy cập.

Đây là phương pháp em kể lại được rõ nhất nhờ hình vẽ.

#### Phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

- **Ý tưởng.** Chuyển điều kiện phủ định thành các khoảng giá trị để có thể sử dụng B+-Tree.
- **Cách chạy.** Với câu (a), em lấy các thành phố từ Brooklyn trở đi, kể cả Brooklyn. Với câu (b), em lấy các thành phố đứng trước và sau Brooklyn, bỏ chính Brooklyn. Sau đó em cân nhắc quét hoặc tìm theo các khoảng này.
- **Vì sao làm được.** Các chuỗi được so sánh theo thứ tự từ điển nên có thể xác định phần nào của thứ tự thỏa điều kiện.
- **Khác trước.** Trước khi chọn phương pháp truy cập dữ liệu, em phải biến đổi điều kiện truy vấn.

Em hiểu kết quả biến đổi, nhưng chưa nhìn thấy vì sao hai khoảng trong câu (b) thường khiến quét hợp lý hơn — không rút ra được từ trang chiếu (`lec12-s06-05`).

### 1.3. Kể lại các công thức chính

#### a. Chi phí quét — `lec12-s06-02`

\[
t_S+b_r t_T
\]

Em hiểu tổng chi phí gồm một khoản tính một lần và một khoản tăng theo số khối, với điều kiện các khối nằm liền nhau.

Qua ví dụ ở `lec12-s06-03b`, em có thể đối chiếu \(b_r\) với 400 khối, \(t_S\) với 4 và \(t_T\) với 0,1. Tuy nhiên, hai đại lượng thời gian này đo những thao tác vật lý nào thì không rút ra được từ trang chiếu (`lec12-s06-02`, `lec12-s06-03b`).

Kết quả dùng làm mốc so sánh với các phương pháp khác.

#### b. Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\lfloor\log_2 b_r\rfloor+1
\]

Em hiểu đây là số khối tối đa cần đọc khi tìm trên tệp đã sắp xếp. Với 400 khối, lấy lôgarit cơ số hai, làm tròn xuống rồi cộng một thì được 9.

\[
T\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Em lấy số khối tối đa nhân với thời gian của một lần đọc để có cận trên về thời gian.

Vì sao dùng lôgarit cơ số hai, vì sao làm tròn xuống rồi cộng một thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-02`).

#### c. Chiều cao B+-Tree — `lec12-s06-01`, `lec12-s06-06`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil,
\qquad n\ge4,\quad N\ge2
\]

Từ câu hỏi tự kiểm tra, em suy đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là số mức.

Với bậc 6 và 20 khóa, em thay số vào, được cận trên là 3 mức.

Vì sao lấy nửa bậc cây làm cơ số, vì sao phải làm tròn lên và hai điều kiện về \(n,N\) có vai trò gì thì không rút ra được từ trang chiếu (`lec12-s06-01`).

#### d. Tìm điểm bằng B+-Tree — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

\[
(h_i+1)(t_S+t_T)
\]

Em hiểu \(h_i\) là số mức cần đi qua trong cây. Cộng một vì sau khi tới lá còn phải đọc khối chứa bản ghi. Nhân với thời gian đọc một khối thì được thời gian tìm điểm khi bộ đệm rỗng.

Hình cây bốn mức và năm khối ở `lec12-s06-03b` giúp em hiểu được phần cộng một.

#### e. Tìm khoảng bằng B+-Tree — `lec12-s06-01`

\[
\le h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\quad\text{nút}
\]

Em nhận ra phần đầu là chi phí đi qua cây, phần sau tăng theo số kết quả khớp.

Ý nghĩa chính xác của mẫu số, hai phép làm tròn, số cộng một, cách đếm các lá và việc có tính khối dữ liệu hay chưa thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

Em cũng chưa nối được công thức này với cách tính theo \(4+m\) ở `lec12-s06-03`.

#### f. Chèn vào B+-Tree — `lec12-s06-01`

\[
\text{đọc }h_i,\qquad \text{ghi}\le 2h_i+1\text{ nút}
\]

Em hiểu số nút cần đọc bằng số mức của cây, số nút ghi có một giới hạn phụ thuộc chiều cao.

Vì sao hệ số là hai, số cộng một ứng với nút nào và vì sao cần \(n\ge3\) thì không rút ra được từ trang chiếu (`lec12-s06-01`).

#### g. Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`

\[
2^{g-g_j}
\]

Em biết kết quả là số mục trong bảng cùng trỏ đến thùng \(j\). Ý nghĩa của \(g\), \(g_j\), vì sao phải lấy hiệu và vì sao dùng lũy thừa của hai thì không rút ra được từ trang chiếu (`lec12-s06-01`).

\[
t_S+t_T
\]

Em hiểu đây là chi phí tra một thùng nếu bảng đã ở trong bộ nhớ và không có tràn.

#### h. Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em biết kết quả đo số phép toán. Ý nghĩa của \(n_r\), \(w\), lý do chia và làm tròn lên, cũng như quan hệ giữa số phép toán này với thời gian đọc đĩa thì không rút ra được từ trang chiếu (`lec12-s06-01`, `lec12-s06-02`).

Tương tự, em chưa giải thích được vì sao sau phép NOT cần AND với \(E\) (`lec12-s06-06`).

#### i. Trộn danh sách — `lec12-s06-01`, `lec12-s06-02`

\[
\le |L_1|+|L_2|\text{ lần so}
\]

Em hiểu số lần so sánh không vượt quá tổng số phần tử của hai danh sách tăng. Vì sao mỗi lần so sánh giúp tiến gần đến lúc kết thúc thì không rút ra được từ trang chiếu (`lec12-s06-01`).

\[
2t_S+(b_1+b_2)t_T
\]

Em suy đoán hai danh sách cần hai lần bắt đầu đọc, sau đó đọc tất cả các khối của chúng. Tuy nhiên, \(b_1,b_2\) chưa được giải nghĩa trực tiếp trên trang (`lec12-s06-02`).

#### j. Ngưỡng chuyển từ chỉ mục sang quét — `lec12-s06-03`

\[
\begin{aligned}
m=6&\colon (4+6)\cdot4{,}1=41<44\\
m=7&\colon (4+7)\cdot4{,}1=45{,}1>44\\
&(4+m)\cdot4{,}1\le44\iff m\le6
\end{aligned}
\]

Em hiểu 4 là số mức cây, \(m\) là số bản ghi khớp, 4,1 là thời gian được nhân cho mỗi lần đọc và 44 là thời gian quét.

Ở 6 bản ghi, em chọn cây. Từ 7 bản ghi, em chọn quét theo mô hình của ví dụ.

Nguồn gốc của hai số 4,1 và 44 chỉ có thể đối chiếu ở trang tiếp theo. Vì sao có thể đồng nhất số bản ghi khớp với số khối dữ liệu phải đọc riêng lẻ thì không rút ra được từ trang chiếu (`lec12-s06-03`).

#### k. Khả năng đáp ứng 100 truy vấn mỗi giây — `lec12-s06-03b`

\[
\begin{aligned}
100(4+400\cdot0{,}1)&=4\,400\\
100\cdot5(4+0{,}1)&=2\,050\\
100\cdot2(4+0{,}1)&=820<1\,000\text{ ms}
\end{aligned}
\]

Em hiểu 100 là số truy vấn cần xử lý, 400 là số khối nếu quét, 5 là số khối nếu đi qua cây khi đệm rỗng, 2 là số khối nếu ba mức trên đã ở trong bộ nhớ.

Em so sánh tổng thời gian với một giây. Chỉ cách thứ ba nằm trong giới hạn.

Điều kiện để từ tổng thời gian đọc đĩa suy ra hệ thống thực sự đáp ứng 100 truy vấn mỗi giây thì không rút ra được từ trang chiếu (`lec12-s06-03b`).

#### l. Biến đổi điều kiện phủ định — `lec12-s06-04`, `lec12-s06-05`

Gọi \(x\) là tên thành phố và \(B\) là Brooklyn.

\[
\neg(x<B)\iff x\ge B
\]

Em bỏ phần đứng trước Brooklyn, giữ Brooklyn và phần đứng sau.

\[
\neg(x=B)\iff x<B\lor x>B
\]

Em bỏ đúng Brooklyn, giữ cả hai phía còn lại.

Kết quả giúp xác định cần tìm một khoảng hay hai khoảng. Đây là phần em có thể kể lại tương đối đầy đủ bằng lời từ nội dung trên trang.

---

## 2. Nhận xét tổng thể

**Mạch này làm tốt vai trò bảng tra cứu cuối bài, nhưng chưa giúp sinh viên tự dựng lại quá trình lựa chọn thuật toán.**

Điểm mạnh nhất là đã có một vấn đề thực tế đủ sức kết nối cả bài giảng. Chỉ mục có thể chậm hơn quét, và cùng một chỉ mục có thể trở nên đủ nhanh nếu thay đổi cách sử dụng bộ nhớ.

Tuy nhiên, qua phần kể lại ở trên, có ba khoảng trống lớn.

1. **Sinh viên nhớ điều kiện áp dụng nhưng không hình dung được thuật toán chạy thế nào.** Hai bảng ở `lec12-s06-01`, `lec12-s06-02` nhắc lại kết quả và giả thiết nhiều hơn cơ chế.
2. **Sinh viên thay được số nhưng chưa biết mình đang đếm gì.** Đặc biệt là sự khác nhau giữa số bản ghi, số nút chỉ mục, số khối dữ liệu, số lần đọc đĩa và số phép toán CPU.
3. **Ví dụ quan trọng nhất xuất hiện sau khi đã trình bày quá nhiều công thức.** Đến `lec12-s06-03b`, sinh viên mới có một hình đủ rõ để giải thích một phần những biểu thức đã gặp.

Với một mạch tổng kết, không cần giảng lại toàn bộ thuật toán hay chứng minh lại mọi định lý. Tuy nhiên, mỗi kết quả quan trọng nên có một hình hoặc một ví dụ nhỏ đủ để sinh viên nhớ lại **thao tác nào tạo ra từng thành phần của công thức**.

## 3. Những thay đổi nên ưu tiên

### Ưu tiên 1 — Đưa bài toán 400 khối lên đầu mạch

**Trang liên quan:** `lec12-s06-00`, `lec12-s06-03`, `lec12-s06-03b`.

Trang mở đầu hiện tại đưa ra một phát biểu đúng, nhưng khá trừu tượng. Bốn cụm từ bên dưới chưa tạo thành một quá trình suy luận.

Đề nghị giữ tiêu đề **Tổng kết**, thay phần nội dung chính bằng một câu hỏi.

> **Có B+-Tree rồi, tại sao đôi khi vẫn nên quét cả 400 khối?**

Ngay dưới câu hỏi đặt hai hình song song.

- **Bên trái — Quét.** Vẽ một lưới 20 × 20 ô đại diện cho 400 khối dữ liệu. Một đường màu xanh chạy liên tục qua các hàng.
- **Bên phải — Dùng chỉ mục.** Vẽ cây bốn mức và các mũi tên từ lá đến bảy khối nằm rải rác trên cùng một lưới dữ liệu.
- Dưới hai hình ghi cùng một yêu cầu tìm 7 bản ghi.
- Chưa hiện kết luận phương án nào nhanh hơn.

Thay bốn cụm từ rời ở cuối trang bằng một chuỗi câu hỏi có hướng đi.

**Hỏi gì? → Khớp bao nhiêu bản ghi? → Phải đọc những khối nào? → Mất bao lâu?**

Khi đó sinh viên có lý do để đọc các bảng tiếp theo và biết mình cần tìm thông tin gì trong bảng.

### Ưu tiên 2 — Làm rõ sự khác nhau giữa bản ghi khớp và khối phải đọc

**Trang liên quan:** `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`.

Đây là điểm quan trọng nhất cần sửa về mặt nhận thức.

Ở `lec12-s06-03`, sinh viên thấy \(m\) bản ghi khớp được tính thành \(m\) lần đọc. Tuy nhiên, chỉ mục không phân cụm không bảo đảm mọi bản ghi khớp đều nằm trên các khối khác nhau.

**Hình đề xuất**

Vẽ hai hàng, mỗi hàng gồm 12 khối dữ liệu, mỗi khối chứa bốn vị trí bản ghi. Cả hai hàng đều tô đúng bảy vị trí màu cam.

- Hàng trên có bảy bản ghi nằm trong hai khối kề nhau.
- Hàng dưới có bảy bản ghi nằm trong bảy khối khác nhau.
- Bên trái mỗi hàng ghi **7 bản ghi khớp**.
- Bên phải lần lượt ghi **2 khối dữ liệu** và **7 khối dữ liệu**.

Sau khi sinh viên quan sát, đưa thêm ký hiệu \(d\) là số khối dữ liệu thực sự phải đọc từ đĩa trong mô hình đơn giản của ví dụ.

\[
T_{\text{chỉ mục}}\approx (h_i+d)(t_S+t_T)
\]

Ghi ngay bên dưới những giả thiết đi kèm.

> Mỗi khối cần một lần đọc ngẫu nhiên. Đã tìm được các con trỏ cần thiết ở mức lá, chưa tính thêm chi phí duyệt các lá khác.

Tiếp theo mới xét trường hợp các bản ghi khớp nằm trên các khối riêng biệt, nghĩa là \(d=m\).

Với cây bốn mức và bảy bản ghi khớp, sinh viên sẽ nhìn thấy ngay hai khả năng.

- Hai khối dữ liệu cần đọc riêng lẻ — \(6\times4{,}1=24{,}6\) ms.
- Bảy khối dữ liệu cần đọc riêng lẻ — \(11\times4{,}1=45{,}1\) ms.

Cùng bảy bản ghi, phương án tốt hơn đã thay đổi.

Nếu các khối nằm liền nhau và được đọc tuần tự, chi phí còn có thể giảm thêm. Đây cũng là cơ hội giải thích trực giác của chỉ mục phân cụm.

**Câu chốt nên để sinh viên nhớ**

> Số bản ghi cho biết ta cần lấy bao nhiêu dữ liệu. Cách bố trí chúng quyết định ta phải đọc đĩa bao nhiêu lần.

### Ưu tiên 3 — Cho thấy từng số hạng trong mô hình I/O

**Trang liên quan:** `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`.

Hai trang `lec12-s06-03` và `lec12-s06-03b` đang dùng các số 4, 0,1, 4,1 và 44 trước khi sinh viên có một chú giải đầy đủ tại chỗ.

Đề nghị bổ sung một hình so sánh hai cách đọc bốn khối.

**Hàng thứ nhất — Bốn khối liên tiếp**

- Một đoạn xanh dài, ghi \(t_S=4\) ms, thời gian định vị đầu đọc.
- Bốn đoạn cam ngắn liên tiếp, mỗi đoạn ghi \(t_T=0{,}1\) ms, thời gian truyền một khối.
- Tổng thời gian bằng 4,4 ms.

**Hàng thứ hai — Bốn khối rải rác**

- Bốn cặp đoạn xanh và cam.
- Mỗi cặp tương ứng với một lần định vị và truyền khối.
- Tổng thời gian bằng 16,4 ms.

Dùng chung thang thời gian và giữ nguyên màu xanh, cam đã có ở `lec12-s06-03b`.

Sau đó mở rộng lên 400 khối.

\[
\underbrace{4}_{\text{định vị một lần}}
+
\underbrace{400\times0{,}1}_{\text{truyền 400 khối}}
=44\text{ ms}
\]

\[
\underbrace{4+0{,}1}_{\text{một lần đọc ngẫu nhiên}}
=4{,}1\text{ ms}
\]

Đến đây, sinh viên có thể tự xây dựng phép tính ở trang ngưỡng chuyển đổi thay vì chỉ thay số theo mẫu.

---

## 4. Góp ý cụ thể theo từng trang

### `lec12-s06-00` — Tổng kết

**Điểm tốt**

Thông điệp ngắn, có trọng tâm và nhấn mạnh đúng vai trò của giả thiết.

**Vấn đề**

Câu “Mỗi cấu trúc chỉ thay được phép quét khi giả thiết của nó đúng với loại truy vấn” dễ khiến sinh viên hiểu rằng đúng giả thiết thì nên dùng chỉ mục. Trong thực tế của chính ví dụ tiếp theo, một cấu trúc có thể áp dụng được nhưng vẫn đắt hơn quét.

**Đề xuất**

Sau câu hỏi mở đầu về 400 khối, khi kết thúc mạch hãy quay lại trang này và hiện hai câu.

> 1. Cấu trúc nào giải được truy vấn này?
> 2. Trong những cách giải được, cách nào có chi phí thấp nhất?

Hai câu tách rõ tính đúng đắn và hiệu năng, đồng thời tạo ra một quy trình ra quyết định có thể tái sử dụng.

### `lec12-s06-01` — Bảng tổng kết

**Vấn đề**

Đây là trang có mật độ kiến thức cao nhất mạch. Bảy dòng chứa nhiều loại kết quả khác nhau, từ thời gian tìm kiếm, chiều cao cây, số nút ghi đến số mục trong bảng băm và số phép toán trên bit.

Sinh viên phải nhớ trước ý nghĩa của gần như toàn bộ ký hiệu mới đọc được bảng.

Đặc biệt, dòng B+-Tree ghép công thức đo thời gian tìm điểm với công thức đếm số nút khi tìm khoảng vào cùng một ô.

**Đề xuất**

Giữ bảng này làm trang tra cứu cuối mạch. Trước đó, chia nội dung thành hai nhóm.

- **Tra cứu dữ liệu** gồm tìm nhị phân, tìm điểm, tìm khoảng, bitmap và trộn danh sách.
- **Cấu trúc và cập nhật** gồm chiều cao cây, chèn và số mục trỏ tới thùng băm.

Mỗi kết quả có một hình nhỏ giúp nhớ lại nguồn gốc công thức.

#### Hình nhớ lại tìm nhị phân

Vẽ 16 khối có khóa tăng dần. Mỗi lượt bấm khoanh khối giữa và làm mờ nửa không thể chứa khóa cần tìm.

Chú thích lần lượt cho biết số khối còn phải xét giảm từ 16 xuống 8, 4, 2 rồi 1.

Sau khi hình hoàn tất mới hiện cận lôgarit. Sinh viên nhìn thấy ngay vì sao cơ số là hai.

#### Hình nhớ lại chiều cao và phép chèn B+-Tree

Vẽ cây bậc 6, ghi chú mỗi nút trong khác gốc có ít nhất ba con, mỗi lá có ít nhất ba khóa theo quy ước đang dùng.

Lấy ví dụ 20 khóa. Vẽ một cây ba mức với hai nút con của gốc, mỗi nút có ba lá, sáu lá lần lượt chứa 3, 3, 4, 3, 3, 4 khóa.

Hình này cho thấy cận ba mức thực sự đạt được trong ví dụ.

Ở hình chèn, tô màu đường từ gốc đến lá. Khi lá đầy, tách lá thành hai, chuyển khóa phân cách lên cha và tiếp tục nếu cha cũng đầy.

Đặt ba chú thích sát hình.

- Mỗi mức đọc một nút trên đường tìm.
- Khi tách, có thể phải ghi hai nút tại một mức.
- Nếu gốc tách, có thêm gốc mới.

Khi ấy, biểu thức \(2h_i+1\) trở thành câu chuyện có thể kể lại.

#### Hình nhớ lại tìm khoảng

Vẽ một dãy lá liên kết, mỗi lá chứa một nhóm khóa tăng dần. Tô màu một khoảng bắt đầu giữa lá thứ nhất và kết thúc giữa lá cuối.

- Mũi tên dọc biểu diễn đường tìm đầu khoảng từ gốc.
- Mũi tên ngang biểu diễn lần theo các lá.
- Mũi tên xuống hàng khối dữ liệu biểu diễn việc lấy bản ghi.

Ghi rõ ba chi phí này được đếm riêng. Đặt chú thích \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu trong một lá không phải gốc theo quy ước của bài.

Hình sẽ giúp giải thích vì sao cận số nút duyệt trong chỉ mục khác với tổng số khối phải đọc để trả kết quả.

#### Hình nhớ lại băm mở rộng

Vẽ bảng gồm tám địa chỉ nhị phân từ `000` đến `111`.

Chọn minh họa bằng bit đầu. Bốn địa chỉ `000`, `001`, `010`, `011` cùng trỏ tới một thùng.

Ghi cạnh bảng \(g=3\), cạnh thùng \(g_j=1\). Tô đậm bit đầu và làm nhạt hai bit còn lại.

\[
2^{3-1}=4
\]

Sinh viên có thể tự giải thích rằng hai bit chưa bị cố định tạo ra bốn mục cùng trỏ tới thùng.

### `lec12-s06-02` — So sánh các thuật toán tra cứu

**Điểm tốt**

Đưa các phương pháp lên cùng một trang là lựa chọn phù hợp với mục đích tổng kết. Sinh viên có thể nhìn thấy nhiều phương án cho một bài toán.

**Vấn đề**

Cột “Bảo đảm” đang chứa những loại thông tin khó so sánh trực tiếp.

- “Mọi tệp” là phạm vi áp dụng.
- “Cân bằng” là tính chất cấu trúc.
- “Tra 1 thùng” là lượng công việc.
- “Tăng nghiêm ngặt” là giả thiết đầu vào.

Cột “Chi phí” cũng trộn thời gian I/O với số phép toán CPU. Sinh viên có thể hiểu nhầm rằng \(\lceil n_r/w\rceil\) có thể so sánh trực tiếp với \(t_S+t_T\).

**Đề xuất**

Thay cấu trúc bảng bằng năm cột có câu hỏi cụ thể.

**Phương pháp | Dùng khi nào? | Thao tác chính | Đọc gì từ đĩa? | Điều kiện để có lợi**

Tách phần chi phí CPU của bitmap và trộn danh sách thành một vùng riêng, ghi rõ đơn vị.

Bổ sung hai minh họa nhỏ vì đây là những phương pháp gần như mất hoàn toàn phần trực giác trong mạch tổng kết.

#### Bitmap

Dùng tám bản ghi đánh số từ 1 đến 8.

```text
Bản ghi       1 2 3 4 5 6 7 8
Điều kiện A   1 0 1 1 0 0 1 0
Điều kiện B   0 1 1 0 1 0 1 0
A AND B       0 0 1 0 0 0 1 0
```

Tô màu cột 3 và 7. Sinh viên thấy kết quả là hai bản ghi cụ thể và biết vì sao các bitmap phải dùng chung cách đánh số.

Đặt thêm một dấu ngoặc bao quanh từng nhóm bốn bit, minh họa trường hợp \(w=4\). Tám bit được xử lý trong hai nhóm, từ đó nối với công thức số phép toán.

#### Trộn danh sách của chỉ mục đảo

Dùng một truy vấn chứa hai từ khóa và cần tài liệu có cả hai từ.

```text
Từ khóa A     1   4   7   9
Từ khóa B     2   4   6   7
Kết quả           4       7
```

Đặt hai mũi tên trên hai danh sách.

- So sánh hai phần tử hiện tại.
- Nếu khác nhau, tiến ở danh sách có phần tử nhỏ hơn.
- Nếu bằng nhau, ghi nhận kết quả và tiến ở cả hai.
- Dừng khi một danh sách kết thúc.

Nhấn mạnh mỗi lần so sánh đều làm ít nhất một mũi tên tiến lên. Đây là trực giác trực tiếp của cận \(|L_1|+|L_2|\).

### `lec12-s06-03` — Vấn đề trung tâm

**Đây là trang có tiềm năng sư phạm lớn nhất, cũng là trang cần thay đổi bố cục nhiều nhất.**

Hiện tại trang vừa giải một bài toán số, vừa đưa ra sơ đồ tổng hợp năm phương pháp. Hai nội dung tranh nhau sự chú ý.

Ngoài ra, kết luận được đặt trước phép tính nên sinh viên không có cơ hội dự đoán.

#### Đề xuất tách thành hai trang

**Trang thứ nhất — Khi nào quét nhanh hơn?**

Thay ba dòng phép tính lớn bằng đồ thị.

- Trục ngang là số khối dữ liệu đọc ngẫu nhiên, từ 0 đến 12.
- Trục đứng là thời gian đọc đĩa, đơn vị ms.
- Đường ngang màu cam tại 44 ms biểu diễn quét.
- Đường xiên màu xanh bắt đầu tại 16,4 ms, mỗi khối tăng thêm 4,1 ms.
- Đánh dấu hai điểm \( (6;41) \) và \( (7;45{,}1) \).
- Kẻ đường đứt đoạn tại giao điểm khoảng 6,73.
- Tô nền nhạt hai vùng và ghi “Chọn chỉ mục”, “Chọn quét”.

Trình tự bấm đề xuất gồm năm lượt.

1. Hiện đường chi phí quét.
2. Hiện chi phí đi qua bốn mức cây.
3. Thêm từng khối dữ liệu và vẽ đường chi phí chỉ mục.
4. Đánh dấu hai trường hợp 6 và 7, dừng để sinh viên trả lời.
5. Hiện bất phương trình và kết luận.

\[
(4+d)\cdot4{,}1\le44
\iff d\le6\quad(d\text{ nguyên không âm})
\]

Sau đó mới chuyển sang trường hợp đặc biệt \(d=m\).

Ngưỡng 7 cần gắn với giả thiết của ví dụ để tránh việc sinh viên ghi nhớ thành quy tắc phổ quát.

**Trang thứ hai — Chọn cấu trúc tra cứu**

Sơ đồ hiện tại xếp “khớp nhiều, rải rác” ngang hàng với “một khóa”, “khoảng”, “nhiều điều kiện” và “từ khóa”. Trong khi đó, khớp nhiều và rải rác có thể xảy ra ở nhiều loại truy vấn.

Nên chuyển thành sơ đồ hai tầng.

- **Tầng 1 — Xác định phương pháp có thể dùng.** Một khóa dẫn tới B+-Tree hoặc băm. Khoảng dẫn tới B+-Tree. Nhiều điều kiện trên thuộc tính ít giá trị dẫn tới bitmap. Từ khóa dẫn tới chỉ mục đảo.
- **Tầng 2 — Ước lượng chi phí.** Từ mọi phương án ở tầng trên, cùng đi đến câu hỏi “Phải đọc bao nhiêu khối và chúng nằm ở đâu?”.
- **Điểm kết thúc.** So sánh với quét và chọn phương án rẻ hơn.

Cách vẽ này giúp sinh viên hiểu rằng quét luôn là một ứng viên cần xem xét.

### `lec12-s06-03b` — B+-Tree có bộ đệm đáp ứng 100 truy vấn mỗi giây

**Đây là trang trực quan tốt nhất trong mạch.**

Ba yếu tố đang phối hợp hiệu quả.

- Hình cây giải thích số 5 và số 2.
- Các thanh ngang cho phép so sánh thời gian ngay bằng mắt.
- Vạch một giây biến số liệu thành một quyết định cụ thể.

Nên giữ nguyên ý tưởng này và dùng nó làm mẫu cho những trang khác.

**Các điểm nên điều chỉnh**

1. Đổi tiêu đề ban đầu thành **“Làm thế nào để xử lý 100 truy vấn điểm trong một giây?”**. Hiện kết luận sau khi so sánh xong.
2. Ghi trực tiếp nhãn “Gốc”, “Nút trong”, “Nút trong” vào ba ô trống ở hình cây.
3. Thêm chú giải màu xanh cho định vị, màu cam cho truyền khối.
4. Đặt nhãn phương án cạnh từng dòng công thức để mắt không phải liên tục đối chiếu với biểu đồ.
5. Nêu rõ đây là 100 truy vấn điểm, mỗi truy vấn lấy một bản ghi. Điều này giúp phân biệt với bài toán nhiều bản ghi khớp ở trang trước.

Có thể thêm một dòng kết quả dưới biểu đồ.

> Giữ ba mức trên giúp tiết kiệm 300 lần đọc khối cho 100 truy vấn, tương đương 1.230 ms theo mô hình đang xét.

Kết luận nên giới hạn trong mô hình chi phí đang dùng. Với 820 ms đọc đĩa, vẫn còn 180 ms trong ngân sách một giây cho các chi phí khác nếu xử lý tuần tự. Chỉ riêng con số này chưa bảo đảm thông lượng thực tế của toàn hệ thống.

### `lec12-s06-04` — Bài tập phép chọn có phủ định

**Điểm tốt**

Bài tập phù hợp với mục đích tổng kết vì đòi hỏi kết hợp biến đổi logic, đặc điểm chỉ mục và ước lượng chi phí.

**Vấn đề**

Biểu thức phủ định đang chiếm toàn bộ trọng tâm thị giác, trong khi thao tác cần hiểu nhất là xác định những đoạn nào trên thứ tự khóa được giữ lại.

**Hình đề xuất**

Dưới hai câu hỏi, vẽ một dãy thành phố theo thứ tự từ điển.

```text
Albany   Boston   Brooklyn   Brooklyn   Chicago   Denver
```

Mỗi tên nằm trong một ô. Hai ô Brooklyn có cùng màu nền. Bên dưới mỗi ô có một mũi tên nhỏ dẫn đến vị trí bản ghi minh họa.

Yêu cầu sinh viên thực hiện lần lượt ba việc.

1. Tô những thành phố thỏa điều kiện ban đầu.
2. Đảo phần được tô để thực hiện phủ định.
3. Đếm số đoạn liên tiếp còn lại.

Ở lượt đầu chưa hiện đáp án. Hình này giúp sinh viên tự phát hiện câu (a) tạo thành một khoảng và câu (b) tạo thành hai khoảng.

Ngoài ra, nên bỏ cách đánh số kép “1. (a)” và “2. (b)” để trang gọn hơn.

### `lec12-s06-05` — Lời giải phép chọn có phủ định

**Vấn đề**

Cột “Chọn” đưa ra kết luận ngắn nhưng thiếu bước ước lượng số khối. Câu (b) còn bị xuống dòng giữa biểu thức dài, khiến việc đọc phép hoặc khó hơn.

**Đề xuất**

Thay bảng bằng hai hình trục thứ tự, dùng lại dãy thành phố ở trang trước.

- Câu (a) tô toàn bộ vùng từ Brooklyn đến cuối, dùng chấm đặc tại Brooklyn để biểu diễn việc lấy cả giá trị bằng.
- Câu (b) tô hai phía của Brooklyn, dùng vùng trắng ở các bản ghi Brooklyn.

Tiếp theo minh họa hai phân bố dữ liệu khác nhau cho câu (b).

**Trường hợp 1.** Có 100 khối, Brooklyn chỉ chiếm hai khối, những thành phố còn lại nằm trên 98 khối. Tô 98 khối cần lấy. Sinh viên dễ thấy lý do quét đáng được ưu tiên.

**Trường hợp 2.** Có 100 khối, dữ liệu phân cụm theo thành phố, Brooklyn chiếm 90 khối liên tiếp ở giữa. Chỉ còn 10 khối ở hai đầu cần lấy. Tô hai đoạn ngắn này để minh họa lợi ích tiềm năng của tìm hai khoảng.

Các con số trên là dữ liệu minh họa đề xuất, chưa có trong trang hiện tại.

Nên sửa nhận định cuối thành:

> Với câu (b), hãy ước lượng số khối chứa các thành phố khác Brooklyn. Nếu phải đọc gần hết tệp, quét thường có lợi. Nếu phần cần lấy nằm trong ít khối, tìm hai khoảng có thể rẻ hơn.

Như vậy, bài tập quay về đúng vấn đề trung tâm của mạch và tránh tạo ra một quy tắc máy móc về phép phủ định.

### `lec12-s06-06` — Câu hỏi tự kiểm tra

**Điểm tốt**

Ba câu hỏi bao phủ ba dạng kiến thức khác nhau, gồm chi phí tìm kiếm, cấu trúc cây và tính đúng đắn của phép toán bitmap.

**Vấn đề**

Trang chưa có cơ chế để sinh viên tự kiểm tra sau khi trả lời. Câu thứ ba đặc biệt khó đối với người không còn nhớ ý nghĩa của \(E\).

**Đề xuất**

Mỗi câu có một hình gợi ý và một lượt bấm hiện lời giải ngắn.

**Câu 1. Vì sao tối đa 9 khối?**

Hiện dãy số khối tối đa còn phải xét sau mỗi lần loại bỏ khoảng tìm kiếm.

\[
400\to200\to100\to50\to25\to12\to6\to3\to1
\]

Sau tám lần thu hẹp còn một khối cần kiểm tra. Tổng cộng tối đa chín lần đọc.

**Câu 2. Vì sao tối đa 3 mức?**

Hiện lại cây bậc 6 với 20 khóa đã minh họa ở trang tổng kết.

\[
h_i\le\lceil\log_3 20\rceil=3
\]

Tô màu riêng ba mức và yêu cầu sinh viên phân biệt số mức với số cạnh trên đường đi.

**Câu 3. Vì sao NOT cần AND với \(E\)?**

Giải thích \(E\) là bitmap đánh dấu những vị trí bản ghi đang tồn tại. Dùng ví dụ tám vị trí, trong đó hai vị trí đã bị xóa.

```text
Vị trí           1 2 3 4 5 6 7 8
E                1 1 0 1 1 0 1 1
A                1 0 0 1 0 0 1 0
NOT A            0 1 1 0 1 1 0 1
E AND (NOT A)    0 1 0 0 1 0 0 1
```

Tô đỏ hai bit ở vị trí 3 và 6 sau phép NOT. Khi AND với \(E\), hai bit đó biến mất. Sinh viên thấy được lỗi mà phép AND đang ngăn chặn trong mô hình này.

**Nên bổ sung một câu tự kiểm tra thứ tư**

> Cùng có bảy bản ghi khớp, một truy vấn chỉ đọc thêm hai khối dữ liệu, truy vấn kia đọc thêm bảy khối. Em chọn phương pháp nào cho từng truy vấn? Vì sao?

Đây là câu kiểm tra trực tiếp khả năng vận dụng thông điệp cốt lõi của mạch.

### `lec12-s06-07` — Bài tập về nhà

Bảng hiện tại hữu ích cho việc tra cứu số bài, nhưng sinh viên khó biết nên bắt đầu từ đâu khi chưa hiểu một nội dung.

Đề nghị giữ các nhóm bài và bổ sung một dòng mục tiêu cho từng nhóm.

- **Mô hình I/O:** Tự tính được chi phí đọc liên tiếp và đọc ngẫu nhiên.
- **B+-Tree:** Vẽ được đường tìm, xác định được các nút bị thay đổi khi chèn.
- **Băm mở rộng:** Giải thích được một thùng có bao nhiêu con trỏ.
- **Bitmap và chỉ mục đảo:** Thực hiện được phép toán trên bit và trộn hai danh sách.
- **Chọn cấu trúc:** So sánh được chi phí và nêu rõ giả thiết.

Các bài đã làm trên lớp nên dùng ký hiệu hoặc màu nền thống nhất, giúp sinh viên phân biệt nhanh với phần cần tự làm.

### `lec12-s06-08` — Tài liệu tham khảo

Hai tài liệu tham khảo đã ghi rõ ấn bản và phạm vi đọc. Tuy nhiên, danh sách số mục dài khiến sinh viên khó tìm lại đúng phần mình đang yếu.

Nên nhóm các mục tham khảo theo chủ đề, kèm nhãn ngắn về nội dung cần ôn.

Dòng giới thiệu bài 13 cũng có thể trở thành một kết nối kiến thức cụ thể hơn.

> Hôm nay, ta tìm cách giảm số khối phải đọc để lấy dữ liệu. Bài sau, khi dữ liệu lớn đến mức không thể đưa hết vào bộ nhớ, ta sẽ sắp xếp và kết nối chúng như thế nào?

Câu này giúp kết thúc bài bằng một vấn đề mới có quan hệ trực tiếp với mô hình I/O vừa học.

---

## 5. Đề xuất tổ chức lại toàn bộ mạch

Tôi đề nghị chuyển từ trình tự hiện tại, bắt đầu bằng hai bảng tổng hợp rồi mới đến ví dụ, sang trình tự **đặt vấn đề → quan sát → tính toán → khái quát → vận dụng → tự kiểm tra**.

Có thể giữ gần như toàn bộ nội dung hiện có và tổ chức thành 12 trang.

1. **Có chỉ mục rồi, vì sao vẫn phải quét?**
   Dùng tình huống 400 khối và bảy bản ghi khớp (`lec12-s06-00`, `lec12-s06-03`).

2. **Một lần đọc đĩa tốn gì?**
   Minh họa định vị và truyền khối, hình thành hai số 4,1 ms và 44 ms (`lec12-s06-02`, `lec12-s06-03b`).

3. **Bảy bản ghi nằm trên bao nhiêu khối?**
   So sánh hai cách bố trí dữ liệu (`lec12-s06-03`).

4. **Khi nào chi phí chỉ mục vượt chi phí quét?**
   Dùng đồ thị giao nhau và bất phương trình (`lec12-s06-03`).

5. **Làm thế nào đạt 100 truy vấn mỗi giây?**
   Dùng hình cây và biểu đồ thanh hiện có (`lec12-s06-03b`).

6. **Các thuật toán thực sự làm gì?**
   Dùng các hình thu nhỏ về chia đôi, đường đi trong cây, thùng băm, bitmap và hai con trỏ (`lec12-s06-01`, `lec12-s06-02`).

7. **Chọn phương pháp nào cho truy vấn mới?**
   Dùng sơ đồ lựa chọn hai tầng (`lec12-s06-03`).

8. **Bảng kết quả cần nhớ và giả thiết đi kèm.**
   Đưa bảng công thức về đúng vai trò tra cứu (`lec12-s06-01`, `lec12-s06-02`).

9. **Bài tập phủ định.**
   Sinh viên tự tô các khoảng giá trị (`lec12-s06-04`).

10. **Lời giải và lựa chọn theo phân bố dữ liệu.**
    So sánh hai trường hợp Brooklyn (`lec12-s06-05`).

11. **Tự kiểm tra.**
    Trả lời, giải thích, hiện đáp án bằng hình (`lec12-s06-06`).

12. **Bài tập, tài liệu và kết nối sang bài sau.**
    Có thể dùng hai trang hiện tại nếu muốn giữ chữ đủ lớn (`lec12-s06-07`, `lec12-s06-08`).

Nếu cần giữ đúng 10 trang, có thể kết hợp các bước 2–3 và 6–7 bằng những lượt bấm tuần tự.

## 6. Nguyên tắc trình bày nên áp dụng xuyên suốt

### Một màu có một ý nghĩa

Ở `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`, nên thống nhất màu xanh cho thời gian định vị và màu cam cho thời gian truyền khối như cách `lec12-s06-03b` đã bắt đầu sử dụng. Mọi biểu đồ cần có chú giải trực tiếp.

### Mỗi công thức phải trả lời được câu hỏi “Đang đếm cái gì?”

Ở `lec12-s06-01`, `lec12-s06-02`, ghi đơn vị ngay cạnh kết quả.

- Khối dữ liệu.
- Nút chỉ mục.
- Lần so sánh.
- Phép toán trên từ máy.
- Thời gian đọc đĩa.

Việc này đặc biệt cần thiết khi đặt nhiều thuật toán trong cùng một bảng.

### Mỗi kết quả có một hình gợi nhớ

Ở `lec12-s06-01`, `lec12-s06-02`, mỗi thuật toán chỉ cần một hình đủ nhỏ gọn để kích hoạt lại kiến thức.

- Tìm nhị phân gắn với một nửa bị loại bỏ.
- B+-Tree gắn với đường từ gốc xuống lá và chuỗi lá.
- Băm gắn với các địa chỉ cùng trỏ tới một thùng.
- Bitmap gắn với các cột bit thẳng hàng.
- Trộn danh sách gắn với hai con trỏ tiến dần.

### Cho sinh viên dự đoán trước khi hiện kết quả

Ở `lec12-s06-03`, `lec12-s06-03b`, `lec12-s06-05`, nên hiện dữ liệu và hình trước, dừng lại cho sinh viên lựa chọn, sau đó mới hiện phép tính và kết luận.

Đây là thay đổi ít tốn công nhất nhưng có thể làm tăng đáng kể mức độ tham gia của sinh viên.

## 7. Đánh giá và chấm điểm

Mạch hiện tại có ý đồ tương đối rõ, công thức phong phú và một ví dụ định lượng đáng giá. Điểm hạn chế lớn nhất là sinh viên có thể đọc lại kết quả nhưng chưa đủ thông tin để tự tái hiện cách các thuật toán hoạt động và giải thích nguồn gốc của nhiều công thức.

Nếu chỉ thực hiện ba thay đổi, tôi sẽ ưu tiên **đưa ví dụ 400 khối lên đầu, minh họa sự khác nhau giữa số bản ghi và số khối, sau đó bổ sung hình gợi nhớ cho từng thuật toán**. Ba thay đổi này trực tiếp giải quyết phần lớn những chỗ sinh viên không kể lại được ở mục 1.

Điểm dưới đây dành cho phiên bản hiện tại, xét theo chức năng của một mạch tổng kết và khả năng tự học từ mặt trang.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6 |

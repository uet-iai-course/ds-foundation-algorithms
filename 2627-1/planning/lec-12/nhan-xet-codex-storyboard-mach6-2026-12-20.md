# Nhận xét của Codex: storyboard mạch 6 "— Tổng kết", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,5; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 12 — Mạch 6. Tổng kết

*Phạm vi từ `lec12-s06-00` đến `lec12-s06-08`, gồm 9 trang, thời lượng dự kiến 12 phút.*

## 1. Kể lại như sinh viên

Phần này chỉ sử dụng nội dung **Mặt trang** và mô tả hình dự kiến. Tôi chưa dùng ghi chú bài giảng để bổ sung những điều sinh viên không nhìn thấy trên trang chiếu. Hình SVG chưa có trong thư mục rà soát nên được đánh giá theo mô tả trong storyboard.

### 1.1. Ý đồ của phần này

Em cần biết khi nào có thể dùng một cấu trúc chỉ mục để tìm dữ liệu nhanh hơn quét cả bảng. Điều này quan trọng vì với 100 truy vấn mỗi giây, quét tốn 4 400 ms, còn B+-Tree có bộ đệm chỉ tốn 820 ms. Phần này tổng hợp các công thức, so sánh những cách tra cứu, rồi cho em thử chọn cách thực hiện hai truy vấn có phủ định và tự kiểm tra kiến thức.

*Các trang `lec12-s06-00` đến `lec12-s06-06`.*

Em vẫn chưa giải thích được vì sao một cấu trúc phù hợp với loại truy vấn mà vẫn có thể chậm hơn quét. **Không rút ra được từ trang chiếu** `lec12-s06-00`, `lec12-s06-03`.

### 1.2. Các phương pháp và thuật toán

#### Quét tuyến tính — `lec12-s06-02`

- **Ý tưởng.** Có thể tìm dữ liệu thỏa bất kỳ điều kiện nào mà không cần bảng được sắp xếp.
- **Cách chạy.** Em hiểu là lần lượt xem dữ liệu trong bảng và giữ lại những bản ghi thỏa điều kiện.
- **Vì sao giải được bài toán.** Nếu xem hết bảng thì sẽ không bỏ sót bản ghi cần tìm.
- **Điều chưa rõ.** Quét đọc các khối theo thứ tự nào, vì sao chỉ phải định vị một lần, khi nào được dừng sớm — **không rút ra được từ trang chiếu** `lec12-s06-02`.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`

- **Ý tưởng.** Tận dụng việc tệp đã được xếp theo khóa để tìm một giá trị với ít lần đọc khối hơn.
- **Cách chạy.** Em biết có một giới hạn trên về số khối phải đọc. Cách chọn khối đầu tiên, so sánh với khóa nào và loại bỏ phần nào của tệp — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.
- **Vì sao và khác biệt.** Khác quét ở chỗ cần tệp đã xếp và chỉ xét truy vấn điểm. Vì sao có thể bỏ qua nhiều khối mà vẫn tìm đúng — **không rút ra được từ trang chiếu** `lec12-s06-02`.

#### B+-Tree — `lec12-s06-01` đến `lec12-s06-05`

- **Ý tưởng.** Dùng một cây cân bằng để tìm một giá trị hoặc một khoảng giá trị.
- **Cách chạy.** Em biết cây gồm các nút, mỗi nút nằm trong một khối. Em có thể dùng cây để tìm các thành phố từ Brooklyn trở đi, hoặc tìm hai khoảng nằm hai phía của Brooklyn.
- **Vì sao và khác biệt.** So với tìm nhị phân, cây còn hỗ trợ tìm khoảng và giữ được cân bằng khi chèn.
- **Điều chưa rõ.** Chọn nhánh nào, tìm đến lá nào, đọc tiếp thế nào để lấy cả khoảng, khi nào dừng, vì sao chèn vẫn giữ cân bằng và vì sao phân cụm có ích — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-05`.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Với truy vấn điểm, có thể tìm dữ liệu bằng cách tra một thùng.
- **Cách chạy.** Em cần biết phải tìm thùng nào rồi đọc thùng đó. Cách xác định thùng, xử lý khi thùng đầy và thay đổi cấu trúc khi chèn — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.
- **Vì sao và khác biệt.** Băm chỉ cần tra một thùng trong khi B+-Tree có nhiều mức. Vì sao băm tìm đúng thùng và vì sao không thích hợp để tìm khoảng — **không rút ra được từ trang chiếu** `lec12-s06-02`, `lec12-s06-03`.

#### Bitmap Index — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

- **Ý tưởng.** Dùng các bit để xử lý điều kiện trên thuộc tính có ít giá trị khác nhau.
- **Cách chạy.** Em biết các bản ghi phải được đánh số liên tiếp và có thể thực hiện phép NOT rồi AND với một đối tượng gọi là \(E\).
- **Vì sao và khác biệt.** Bitmap làm việc trên từng bit, khác với băm tra một thùng. Một bit đại diện cho cái gì, phối hợp nhiều điều kiện thế nào, từ kết quả bit tìm ra bản ghi ra sao và vì sao phải dùng \(E\) — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`.

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Trả lời truy vấn từ khóa bằng cách trộn các danh sách đã sắp tăng.
- **Cách chạy.** Em lấy các danh sách ứng với từ khóa, trộn chúng và nhận kết quả theo thứ tự tăng.
- **Vì sao và khác biệt.** Bitmap dùng bit, còn cách này dùng danh sách. Danh sách chứa gì, khi hai phần tử bằng nhau thì làm gì, khi khác nhau thì tiến bên nào, vì sao không bỏ sót kết quả — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Thực hiện phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

- **Ý tưởng.** Đổi điều kiện phủ định thành những khoảng giá trị có thể tìm bằng B+-Tree, rồi cân nhắc giữa dùng cây và quét.
- **Cách chạy.** Với câu (a), em lấy Brooklyn và tất cả thành phố đứng sau Brooklyn. Với câu (b), em lấy các thành phố đứng trước và đứng sau Brooklyn, bỏ chính Brooklyn. Em có thể quét bảng hoặc dùng cây để tìm từng khoảng.
- **Vì sao giải được bài toán.** Các khoảng vừa xác định chứa đúng những giá trị không bị điều kiện ban đầu loại bỏ.
- **Điều chưa rõ.** Vì sao câu (b) chắc chắn lấy gần cả bảng, còn câu (a) có thể lấy ít bản ghi — **không rút ra được từ trang chiếu** `lec12-s06-04`, `lec12-s06-05`. Đề bài chưa cho biết có bao nhiêu chi nhánh ở mỗi thành phố.

### 1.3. Các công thức chính

#### Chi phí đọc và quét — `lec12-s06-01`, `lec12-s06-02`

\[
b\,t_T+S\,t_S
\qquad
t_S+b_r\,t_T
\]

Em thấy chi phí đọc gồm hai khoản cộng lại. Khi quét, một khoản chỉ xuất hiện một lần, khoản còn lại tăng theo số khối của bảng.

Ý nghĩa chính xác của \(b,S,t_T,t_S\), sự khác nhau giữa \(b\) và \(b_r\), cách thay số để được 44 ms — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

\[
\lceil\log_2(b_r+1)\rceil(t_S+t_T)
\]

Em hiểu phần trước là số khối tối đa phải đọc, phần sau là chi phí mỗi lần đọc. Với 400 khối ở câu tự kiểm tra, em tính được tối đa 9 khối.

Vì sao số khối phụ thuộc vào logarit cơ số hai, vì sao hai cách viết cho cùng kết quả và mỗi lần đọc phát sinh hai khoản chi phí nào — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Chiều cao B+-Tree — `lec12-s06-01`, `lec12-s06-06`

\[
h_i\leq\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

Em đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là chiều cao. Với bậc 6 và 20 khóa, em tính được cận trên là 3 mức.

Vì sao lấy một nửa bậc cây làm cơ số, chiều cao tính từ đâu đến đâu và cận trên có phải chiều cao thực tế hay không — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Chi phí tra cứu B+-Tree — `lec12-s06-01`, `lec12-s06-02`

\[
(h_i+1)(t_S+t_T)
\]

\[
h_i+\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

Em nhận ra cây càng cao thì có thể phải đọc càng nhiều. Công thức thứ hai còn phụ thuộc vào \(m\), đại lượng được nhắc lại trong lời giải bài tập.

Công thức nào dành cho truy vấn điểm, công thức nào dành cho truy vấn khoảng, hai số \(1\) có cùng ý nghĩa không, \(m\) đếm gì và kết quả là số nút hay thời gian — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`

\[
2^{g-g_j}
\qquad
t_S+t_T
\]

Em hiểu tra một thùng có chi phí của một lần đọc. Hai đại lượng \(g,g_j\) đo gì, lũy thừa này đếm đối tượng nào và liên quan thế nào đến việc tìm đúng thùng — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em thấy có một lượng công việc được chia thành từng nhóm và nhóm cuối chưa đầy vẫn được tính.

\(n_r\) và \(w\) đo gì, kết quả đếm số phép toán hay số khối đọc, vì sao cần AND với \(E\) sau NOT — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`.

#### Trộn danh sách — `lec12-s06-01`, `lec12-s06-02`

\[
\leq |L_1|+|L_2|
\qquad
2t_S+(b_1+b_2)t_T
\]

Em hiểu một loại chi phí bị chặn bởi tổng độ dài hai danh sách. Công thức sau có hai khoản giống mô hình chi phí đọc.

Đại lượng nào đứng bên trái dấu bất đẳng thức, \(b_1,b_2\) khác độ dài danh sách thế nào, vì sao có hệ số 2 — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### So sánh 100 truy vấn — `lec12-s06-03`

Em có thể chia tổng thời gian cho 100 để biết mỗi lượt quét tốn 44 ms và mỗi lượt dùng B+-Tree có bộ đệm tốn 8,2 ms. Vì một giây có 1 000 ms, phương án thứ hai có khả năng đáp ứng được lượng truy vấn đã cho.

Vì sao B+-Tree trên hình cần 5 khối mà thời gian lại là 8,2 ms, bộ đệm đã giúp bỏ qua những lần đọc nào — **không rút ra được từ trang chiếu** `lec12-s06-03`.

---

## 2. Nhận xét tổng thể sau khi đối chiếu với bài giảng

Mạch 6 có bố cục hợp lý cho một phần tổng kết. Hai bảng tập hợp được nhiều kiến thức, bài tập phủ định có giá trị vận dụng và tình huống 100 truy vấn mỗi giây tạo được lý do thực tế cho việc học chỉ mục.

**Điểm yếu lớn nhất nằm ở khoảng cách giữa việc nhận ra công thức và việc biết dùng công thức để quyết định.**

Theo `storyboard-chung.md`, mục tiêu thứ năm yêu cầu sinh viên chọn cấu trúc và nêu được giả thiết khiến lựa chọn đó hỏng. Tuy nhiên, từ `lec12-s06-01` đến `lec12-s06-05`, sinh viên chủ yếu được nhìn thấy kết quả đã tổng hợp và phương án đã chọn. Các bước suy luận dẫn đến lựa chọn còn ít dấu vết trên mặt trang.

Có ba vấn đề cần sửa trước.

1. **`lec12-s06-01`, `lec12-s06-02` thiếu ý nghĩa của các đại lượng và thao tác được đếm.** Sinh viên có thể nhớ công thức nhưng nhầm số nút, số khối, số phép toán và thời gian.
2. **`lec12-s06-03` thiếu mắt xích giữa cấu trúc, số khối đọc và thời gian thực tế.** Đây lại là trang trả lời câu hỏi trung tâm của toàn bài.
3. **`lec12-s06-04`, `lec12-s06-05` thiếu dữ kiện để bảo vệ quyết định chọn phương án.** Sinh viên dễ học thành quy tắc máy móc rằng gặp phủ định bằng thì phải quét.

Vì các thuật toán đã được giảng ở mạch 2–5, phần tổng kết chỉ cần khôi phục mỗi thuật toán bằng một thao tác đặc trưng, một dấu hiệu trực quan và một điều kiện áp dụng. Không cần giảng lại toàn bộ giả mã hay chứng minh.

## 3. Góp ý cụ thể theo trang

### 3.1. `lec12-s06-00` — Mở bằng một quyết định cần đưa ra

Câu dẫn hiện tại cho biết giả thiết quan trọng, nhưng sinh viên chưa có tình huống cụ thể để thấy cần kiểm tra giả thiết nào.

**Đề xuất câu dẫn**

> Bảng có 400 khối. Khi nào chỉ cần đọc vài khối? Khi nào quét cả bảng lại nhanh hơn?

Dòng từ khóa có thể đổi thành:

> Loại truy vấn · số bản ghi khớp · số khối đọc · chi phí

Câu hỏi này nối trực tiếp với tình huống mở đầu Bài 12 và chuẩn bị cho bài tập Brooklyn. Sinh viên cũng có một mục đích rõ ràng khi đọc hai bảng tiếp theo.

### 3.2. `lec12-s06-01` — Biến bảng công thức thành bảng giải thích cách đếm

Đây là trang cần sửa nhiều nhất. Bảy dòng hiện tại tập hợp được các kết quả quan trọng nhưng cột công thức gần như chỉ chứa ký hiệu. Storyboard còn chủ động chuyển nghĩa của công thức sang ghi chú diễn giả, trong khi sinh viên cần dùng chính những nghĩa đó để trả lời `lec12-s06-06`.

**Đề xuất giữ bảng ba cột**, đổi tiêu đề thành `Kết quả | Điều kiện | Đếm gì?` và đặt nhãn ngắn ngay cạnh công thức trong cột cuối.

- **Chi phí đọc.** Ghi \(b\) lần truyền, \(S\) lần định vị. Dùng lại màu nâu cho thời gian truyền và màu xanh lam cho thời gian định vị như `lec12-s02-03`.
- **Tìm nhị phân.** Ghi “Mỗi vòng đọc một khối giữa”. Thống nhất một dạng công thức với `lec12-s06-02`.
- **Chiều cao cây.** Ghi \(n\) là bậc cây, \(N\) là số khóa ở lá, \(\lceil n/2\rceil\) là số con tối thiểu của nút trong khác gốc.
- **Tra cứu cây.** Tách rõ hai dòng “Điểm, ms” và “Khoảng, số nút tối đa”. Chú thích \(m\) là số bản ghi khớp.
- **Băm mở rộng.** Ghi “Số mục trỏ đến thùng \(j\)” cạnh \(2^{g-g_j}\).
- **Bitmap.** Ghi “Số phép AND hoặc OR trên từ máy”.
- **Trộn danh sách.** Viết đầy đủ “Số phép so sánh \(\leq |L_1|+|L_2|\)”.

Nếu vượt giới hạn chữ, nên tách thành hai trang bằng một trong hai trang dự phòng của storyboard chung. Có thể giữ `lec12-s06-01` cho chi phí I/O và B+-Tree, thêm `lec12-s06-01b` cho băm, bitmap và danh sách đảo.

#### Hình đề xuất cho `lec12-s06-01` — Hai số cộng một trong B+-Tree

Vẽ một cây nhỏ ba mức với ba lá nối ngang. Bên dưới là các khối dữ liệu.

- Đường tìm kiếm đi qua gốc, một nút trong và lá đầu tiên. Đặt ngoặc dọc ghi \(h_i=3\).
- Với truy vấn điểm, nối từ khóa tìm thấy xuống một khối bản ghi. Ghi “Thêm 1 khối dữ liệu”.
- Với truy vấn khoảng, đánh dấu đường đi ngang qua hai lá tiếp theo. Ghi “Đọc thêm lá”.
- Dưới hình ghi “Điểm đếm cả khối dữ liệu. Khoảng ở đây mới đếm nút chỉ mục”.

Dùng lại ví dụ tìm từ El Said tới Kim của `lec12-s03-08`. Cây có chiều cao 3, bậc 4, bốn khóa khớp. Thực tế đọc 5 nút, cận trên là 6 nút.

Hình này giúp sinh viên phân biệt **số nút thực tế, cận trên và số khối dữ liệu phải đọc thêm**.

### 3.3. `lec12-s06-02` — Cho sinh viên nhìn thấy mỗi thuật toán chạy như thế nào

Cột “Bảo đảm” hiện chứa các thông tin thuộc nhiều loại khác nhau. Chẳng hạn, “giữ cân bằng khi chèn” là tính chất cập nhật cây, “tra 1 thùng” là chi phí truy vấn, còn “đúng từng bit” chưa cho biết thao tác thực hiện.

Nên giữ cấu trúc bảng so sánh theo P4, nhưng chọn nội dung cột “Bảo đảm” gắn trực tiếp với cách tra cứu.

**Đề xuất nội dung ngắn cho sáu dòng**

- **Quét tuyến tính** — Đọc liền, kiểm từng bản ghi.
- **Tìm nhị phân** — Đọc giữa, loại một nửa.
- **B+-Tree** — Xuống lá, duyệt lá kế.
- **Băm mở rộng** — Tra tiền tố, đọc thùng.
- **Bitmap** — Ghép bit cùng vị trí.
- **Trộn danh sách** — So đầu, tiến con trỏ.

Có thể thể hiện những thao tác này bằng hình thu nhỏ đặt cạnh tên thuật toán. Mỗi hình chỉ cần vài đối tượng.

#### Hình đề xuất cho `lec12-s06-02` — Sáu cách tiếp cận dữ liệu

1. **Quét.** Bốn khối đánh số 1–4 nằm liền nhau. Một đường đi qua cả bốn khối.
2. **Nhị phân.** Cũng bốn khối đó, lần lượt khoanh khối 2, 3, 4 khi tìm mã 76766. Gạch nét mảnh các khối đã bị loại.
3. **B+-Tree.** Một đường đi từ gốc xuống lá, sau đó một đường ngang sang lá kế. Dùng nét đứt cho phần chỉ cần khi tìm khoảng.
4. **Băm.** Bốn mục `00`, `01`, `10`, `11`. Hai mục `00`, `01` cùng trỏ tới một thùng có tiền tố `0`. Khoanh đường đi của giá trị băm bắt đầu bằng `01`.
5. **Bitmap.** Hai hàng bit `010000001000` và `000000001001`. Khoanh cột 9, ghi kết quả AND là `000000001000`, tương ứng Singh.
6. **Danh sách đảo.** Hai danh sách `[1, 2]`, `[1, 3]`. Khoanh hai số 1, ghi “Xuất 1”. Sau đó đánh dấu 2 và 3, ghi “Bỏ 2” khi tìm giao.

Các hình nên dùng viền đậm, nét đứt và vị trí để phân biệt thao tác, giữ đúng quy ước màu chung của deck.

Nếu sáu hình làm bảng quá chật, có thể dùng chúng thay cho phần chữ mô tả thao tác. Không nên thu nhỏ đồng thời cả hình, công thức và chữ giải thích.

#### Sửa các điều kiện và đơn vị chi phí trên `lec12-s06-02`

Có bốn điểm quan trọng về nội dung.

- **B+-Tree.** Công thức \((h_i+1)(t_S+t_T)\) chỉ áp dụng cho truy vấn điểm tìm thấy bản ghi trong mô hình không có nút sẵn trong bộ đệm. Hiện dòng này ghi cả “điểm, khoảng”, dễ khiến sinh viên áp dụng cùng một công thức cho hai trường hợp.
- **Băm mở rộng.** Chi phí một lần đọc thùng cần bảng địa chỉ nằm trong bộ nhớ và thùng không có chuỗi tràn phải đọc tiếp.
- **Bitmap.** \(\lceil n_r/w\rceil\) là số phép toán trên từ máy cho một lần AND hoặc OR. Cần ghi đơn vị để sinh viên không so trực tiếp 313 phép toán với 44 ms.
- **Trộn danh sách.** \(2t_S+(b_1+b_2)t_T\) là thời gian đọc hai danh sách lưu liền nhau, chưa bao gồm tra từ điển. Hai danh sách tăng dần là điều kiện cho thuật toán trộn đúng, còn lưu liền nhau là điều kiện cho công thức I/O này.

Nên đặt đơn vị ngay trong từng ô của cột chi phí, chẳng hạn “ms”, “nút”, “phép toán”.

### 3.4. `lec12-s06-03` — Làm nổi bật câu trả lời của cả bài

Đây nên là trang sinh viên nhớ lâu nhất sau Bài 12.

Hình dự kiến trong `storyboard-chung.md` có ô quét 44 ms và bốn nhánh cấu trúc. Hình cung cấp bản đồ lựa chọn tốt, nhưng phần chữ lại chuyển ngay sang 820 ms mà thiếu bước giải thích bộ đệm đã thay đổi chi phí ra sao.

**Đề xuất giữ hình bốn nhánh và bổ sung một trang minh họa chi phí ngay sau nó**, ký hiệu dự kiến `lec12-s06-03b`.

#### Hình thứ nhất — Chọn theo truy vấn, `lec12-s06-03`

Ở giữa đặt câu hỏi “Cần tìm gì?”. Bốn nhánh ghi cả loại truy vấn, cấu trúc và điều kiện.

- **Một khóa hoặc một khoảng** — B+-Tree, tìm khoảng có lợi khi dữ liệu phân cụm hoặc ít bản ghi khớp.
- **Một khóa** — Băm mở rộng, bảng địa chỉ trong bộ nhớ, thùng không tràn.
- **Nhiều điều kiện** — Bitmap, thuộc tính ít giá trị.
- **Từ khóa** — Chỉ mục đảo, danh sách tăng và lưu liền nhau.

Dưới cả bốn nhánh đặt một thanh ngang riêng:

> Khớp phần lớn bảng? Hãy so với quét 44 ms.

Phần này rất quan trọng vì biến quét thành một phương án có thể được chủ động lựa chọn.

#### Hình thứ hai — Một giây có đủ không, `lec12-s06-03b`

Sử dụng đúng số liệu của Tình huống 12.1 trong `ghi-chu.md`.

Vẽ ba thanh ngang cùng thang đo, trục thời gian từ 0 đến 4 500 ms. Một đường thẳng đứng nét đứt tại 1 000 ms, ghi “Thời gian đĩa trong một giây”.

- **Quét 400 khối:** 4 400 ms.
- **B+-Tree, bộ đệm rỗng:** 2 050 ms.
- **B+-Tree, giữ ba mức trên:** 820 ms.

Cạnh thanh thứ hai và thứ ba, vẽ cùng một đường tìm trên cây gồm bốn nút và một khối bản ghi. Ở trường hợp có bộ đệm, ba nút trên nằm trong khung nét đứt ghi “RAM”, chỉ lá và khối bản ghi nằm dưới khung.

Đặt ba phép tính cạnh các thanh tương ứng:

\[
100(4+400\cdot0{,}1)=4\,400\text{ ms}
\]

\[
100\cdot5(4+0{,}1)=2\,050\text{ ms}
\]

\[
100\cdot2(4+0{,}1)=820\text{ ms}
\]

Câu kết luận nên là:

> Với 100 truy vấn điểm mỗi giây, giữ ba mức trên của cây trong bộ đệm giúp thời gian đọc đĩa còn 820 ms.

Sinh viên lúc này có thể tự kể lại vì sao chỉ dùng B+-Tree vẫn chưa đủ trong tình huống đã cho. Mốc 1 000 ms cũng làm rõ ý nghĩa thực tế của phép so sánh.

#### Bổ sung phản ví dụ trên `lec12-s06-03`

Storyboard dẫn nguồn cả Tình huống 12.2 nhưng mặt trang chưa thể hiện trường hợp lựa chọn chỉ mục thất bại.

Có thể dành một chú thích ngắn dưới nhánh B+-Tree:

> 2 000 bản ghi rải rác, đọc riêng từng bản ghi: ít nhất 8 216,4 ms. Quét: 44 ms.

Con số lấy từ Tình huống 12.2 với giả thiết mỗi lần lấy bản ghi đều phải định vị riêng. Đây là phản ví dụ mạnh để chuẩn bị cho bài tập tiếp theo.

### 3.5. `lec12-s06-04` — Để sinh viên tự nhận ra hình dạng của hai điều kiện phủ định

Bài tập được chọn tốt vì chỉ thay một phép so sánh mà cách sử dụng chỉ mục đã thay đổi.

Khó khăn hiện tại là sinh viên phải đồng thời hình dung thứ tự từ điển, phép phủ định, các khoảng khóa và chi phí dùng chỉ mục.

#### Hình đề xuất cho `lec12-s06-04`

Vẽ một dải khóa theo thứ tự từ điển, gồm các ô:

`Albany` · `Boston` · `Brooklyn` · `Chicago` · `Denver`

Bên dưới đặt hai bản sao của dải này, tương ứng câu (a) và câu (b). Chưa đánh dấu đáp án.

Đặt thêm câu hỏi:

> Mỗi điều kiện giữ lại phần nào của dãy? Cần tìm mấy khoảng?

Ở trang đề, sinh viên chỉ cần xác định vùng được giữ và đề xuất cách truy cập. Trang sau mới đưa ra kết quả.

Nên ghi ngắn giả thiết `branch_city` không có giá trị NULL để phép lấy phần bù trên dãy khóa không phát sinh trường hợp ngoài phạm vi đang xét.

### 3.6. `lec12-s06-05` — Tách tính đúng của phép biến đổi khỏi quyết định về chi phí

Đây là điểm cần sửa về lập luận chuyên môn.

Câu (b) hiện được kết luận là “hai khoảng, gần cả bảng” và chọn quét. Tuy nhiên, số lượng bản ghi thuộc Brooklyn chưa được cho. Nếu phần lớn chi nhánh nằm ở Brooklyn thì điều kiện khác Brooklyn chỉ chọn một phần nhỏ của bảng.

Tương tự, câu (a) cũng có thể chọn gần như toàn bộ bảng.

#### Hình đề xuất cho `lec12-s06-05`

Dùng lại hai dải khóa của `lec12-s06-04`.

- Câu (a) đánh dấu Brooklyn, Chicago, Denver bằng một ngoặc liền. Ghi “Một khoảng, lấy cả Brooklyn”.
- Câu (b) đánh dấu Albany, Boston bằng một ngoặc và Chicago, Denver bằng một ngoặc khác. Gạch chéo ô Brooklyn. Ghi “Hai khoảng, bỏ Brooklyn”.

Ngay dưới hình, trình bày hai cách thực hiện hợp lệ:

- (a) Quét hoặc tìm một khoảng từ Brooklyn.
- (b) Quét hoặc tìm hai khoảng nằm hai phía của Brooklyn.

Sau đó thêm hai tình huống giả định để sinh viên đánh giá chi phí, ghi rõ đây là số liệu minh họa bổ sung.

- **Trường hợp 1.** Trong 1 000 chi nhánh, 10 chi nhánh ở Brooklyn. Câu (b) lấy 990 bản ghi. Quét thường có lợi.
- **Trường hợp 2.** Trong 1 000 chi nhánh, 990 chi nhánh ở Brooklyn. Câu (b) chỉ lấy 10 bản ghi. Hai lần tìm khoảng đáng được cân nhắc.

Chỉ cần vẽ hai thanh dài bằng nhau, chia phần Brooklyn và phần còn lại theo tỷ lệ tương ứng. Dùng gạch chéo cho phần bị loại để không phụ thuộc vào màu.

**Câu kết luận đề xuất**

> Điều kiện xác định các khoảng cần tìm. Số bản ghi khớp và cách bố trí dữ liệu quyết định chi phí.

Cũng nên sửa ô “chỉ mục khi phân cụm, \(m\) nhỏ” ở câu (a). Theo Mục 5 của ghi chú, dữ liệu phân cụm giúp đọc các bản ghi liền nhau. Khi dữ liệu không phân cụm, chỉ mục vẫn có thể có lợi nếu \(m\) đủ nhỏ. Cách ghi hiện tại dễ khiến sinh viên hiểu cả hai điều kiện đều bắt buộc đồng thời.

### 3.7. `lec12-s06-06` — Tự kiểm tra khả năng giải thích

Ba câu hiện có kiểm tra tính toán và kiến thức bitmap khá tốt. Tuy nhiên, hai câu đầu có thể được trả lời bằng cách thay số mà chưa cần hiểu thuật toán, còn mục tiêu quan trọng nhất của mạch là lựa chọn cấu trúc lại chưa được kiểm tra trực tiếp.

**Đề xuất diễn đạt lại**

1. Tệp 400 khối đã xếp. Vì sao tìm nhị phân cần tối đa 9 lần đọc?
2. B+-Tree bậc 6, có 20 khóa. Cây cao tối đa bao nhiêu mức? Tìm một khóa cần đọc thêm gì?
3. Khi xóa bản ghi số 4, điều gì xảy ra nếu chỉ đảo bit mà quên AND với \(E\)?
4. Khi nào một B+-Tree có sẵn vẫn nên nhường chỗ cho quét?

Nếu giữ trần 40 từ, có thể chuyển câu thứ tư thành câu kết ở `lec12-s06-05`.

#### Hình đề xuất cho câu hỏi bitmap tại `lec12-s06-06`

Dùng bốn cột bản ghi để minh họa, cột thứ tư có dấu gạch chéo vì đã bị xóa.

```text
Số bản ghi       1  2  3  4
Điều kiện B      1  0  0  0
Tồn tại E        1  1  1  0
NOT B            0  1  1  1
NOT B AND E      0  1  1  0
```

Khoanh bit cuối của hàng `NOT B` và bit cuối của hàng kết quả.

Sinh viên có thể tự phát hiện phép đảo bit đã đưa một vị trí bị xóa trở lại kết quả. AND với \(E\) loại vị trí ấy.

**Đáp án cần đối chiếu khi dựng trang**

- Tìm nhị phân đọc tối đa 9 khối, mỗi vòng thu hẹp miền tìm kiếm.
- Chiều cao B+-Tree có cận trên 3 mức vì \(\lceil\log_3 20\rceil=3\). Khi tìm thấy khóa, cần đọc thêm một khối bản ghi nếu chưa có trong bộ đệm.
- Bitmap tồn tại loại các vị trí đã bị xóa.
- Khi nhiều bản ghi khớp nằm rải rác, chi phí đọc qua chỉ mục có thể vượt chi phí quét tuần tự.

### 3.8. `lec12-s06-07`, `lec12-s06-08` — Giúp sinh viên biết ôn lại từ đâu

**`lec12-s06-07` — Bài tập về nhà**

Bảng phân nhóm bài tập theo mục kiến thức là hợp lý. Tuy nhiên, các bài đã làm trên lớp đang nằm lẫn trong danh sách bài về nhà.

Đề xuất chia thành ba cột `Chủ đề | Tự làm | Đã làm trên lớp`. Riêng bài 12.16 nên được ghi rõ trong nhóm đã làm để sinh viên liên hệ ngay với bài tập Brooklyn.

**`lec12-s06-08` — Tài liệu tham khảo**

Giữ trang cuối và đầy đủ thông tin thư mục theo quy định chung. Có thể nhóm các chương sách theo nhu cầu tra cứu bằng nhãn ngắn như “Chi phí I/O”, “Chỉ mục”, “Cây tìm kiếm”. Đặt liên kết ghi chú Bài 12 ở vị trí dễ nhận ra nhất.

Hai trang này không cần thêm hình minh họa.

---

## 4. Phương án tổ chức lại trong 12 phút

Storyboard chung còn hai trang dự phòng trước trần 55 trang. Tôi đề xuất sử dụng cả hai cho những điểm cần diễn giải trực quan nhất, giữ nguyên các mã trang hiện có và dùng mã tạm cho trang bổ sung.

- **`lec12-s06-00` — 30 giây.** Nêu lại bài toán 400 khối và câu hỏi khi nào quét có lợi.
- **`lec12-s06-01`, `lec12-s06-01b` — 2 phút.** Khôi phục ý nghĩa công thức, phân biệt đại lượng được đếm và đơn vị.
- **`lec12-s06-02` — 1 phút 30 giây.** Nhận diện sáu cách tra cứu qua thao tác đặc trưng.
- **`lec12-s06-03`, `lec12-s06-03b` — 2 phút 30 giây.** Chọn cấu trúc, tính thời gian cho 100 truy vấn và kiểm tra giới hạn một giây.
- **`lec12-s06-04`, `lec12-s06-05` — 3 phút.** Sinh viên xác định các khoảng rồi so sánh hai phân bố dữ liệu.
- **`lec12-s06-06` — 1 phút 30 giây.** Tự kiểm tra và giải thích kết quả.
- **`lec12-s06-07`, `lec12-s06-08` — 1 phút.** Giao bài và hướng dẫn tra cứu.

Tổng cộng 11 trang trong 12 phút, đưa phần giảng toàn bài lên 55 trang. Các hình đều có thể dựng tĩnh, phù hợp với quy định không dùng fragment.

Nếu cần giữ nguyên 9 trang, ưu tiên chỉnh nội dung và đơn vị ở `lec12-s06-01`, `lec12-s06-02`, dành phần lớn diện tích `lec12-s06-03` cho hình so sánh thời gian, đồng thời giữ hai dải khoảng khóa ở `lec12-s06-04`, `lec12-s06-05`.

## 5. Kết quả mong muốn sau khi sửa

Sau mạch tổng kết, sinh viên nên có thể tự kể lại quy trình lựa chọn bằng bốn câu hỏi.

1. **`lec12-s06-00`, `lec12-s06-02` — Tôi đang tìm gì?** Một giá trị, một khoảng, nhiều điều kiện hay từ khóa?
2. **`lec12-s06-01`, `lec12-s06-02` — Cấu trúc giúp tôi bỏ qua dữ liệu nào?** Bỏ nửa tệp, chọn một nhánh, tra một thùng, ghép các bit hay tiến qua danh sách?
3. **`lec12-s06-03` — Tôi thực sự phải đọc bao nhiêu khối?** Phân biệt nút chỉ mục, khối bản ghi và dữ liệu đã có trong bộ đệm.
4. **`lec12-s06-04`, `lec12-s06-05` — Nếu giả thiết thay đổi, phương án còn có lợi không?** So chi phí với quét trước khi quyết định.

Đây cũng là cách kết nối trực giác, công thức và thuật toán mà không cần bổ sung một phần chứng minh dài vào cuối bài.

## 6. Chấm điểm storyboard hiện tại

Điểm dưới đây đánh giá bản storyboard trước khi áp dụng các đề xuất. Bố cục và phạm vi kiến thức khá tốt, nhưng khả năng tự giải thích thuật toán, đọc đúng công thức và bảo vệ quyết định chọn cấu trúc còn hạn chế.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

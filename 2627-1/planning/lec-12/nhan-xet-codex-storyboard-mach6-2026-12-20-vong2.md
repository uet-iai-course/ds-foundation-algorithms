# Nhận xét của Codex: storyboard mạch 6 "— Tổng kết", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach6-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Báo cáo rà soát storyboard Bài 12 — Mạch 6. Tổng kết

**Đánh giá bản sau chỉnh sửa, gồm 10 trang từ `lec12-s06-00` đến `lec12-s06-08`, kể cả `lec12-s06-03b`.**

## 1. Kể lại như sinh viên

Phần này chỉ sử dụng nội dung **Mặt trang** và mô tả hình dự kiến của mạch 6. Các hình được đánh giá theo mô tả trong storyboard vì chưa dựng trang chiếu.

### 1.1. Ý đồ của phần này

Em cần biết khi nào có thể dùng một cấu trúc chỉ mục để tìm dữ liệu nhanh hơn quét cả bảng. Việc lựa chọn này quan trọng vì với 100 truy vấn mỗi giây, quét mất 4 400 ms, còn B+-Tree có bộ đệm chỉ mất 820 ms. Phần này tổng hợp các công thức, so sánh các cách tra cứu, hướng dẫn chọn cấu trúc rồi cho em vận dụng vào hai truy vấn có phủ định.

*Các trang `lec12-s06-00` đến `lec12-s06-06`.*

Em vẫn chưa giải thích được vì sao chọn đúng loại chỉ mục mà chi phí đôi khi vẫn cao hơn quét. **Không rút ra được từ trang chiếu** `lec12-s06-03`, `lec12-s06-05`.

### 1.2. Các phương pháp và thuật toán

#### Quét tuyến tính — `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Xét lần lượt dữ liệu trong tệp để tìm những bản ghi thỏa điều kiện.
- **Cách chạy.** Em hiểu là lần lượt xem các bản ghi và giữ lại những bản ghi phù hợp.
- **Vì sao và khác biệt.** Xem hết dữ liệu sẽ không bỏ sót kết quả. Cách này dùng được cho mọi tệp và mọi điều kiện, đặc biệt đáng cân nhắc khi phần lớn bảng đều khớp.
- **Điều chưa rõ.** Thứ tự đọc khối, lý do quét chỉ chịu một khoản chi phí ban đầu và vì sao quét có thể nhanh hơn dùng chỉ mục — **không rút ra được từ trang chiếu** `lec12-s06-02`, `lec12-s06-03`.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

- **Ý tưởng.** Tận dụng thứ tự của tệp để tìm một giá trị với ít lần đọc khối.
- **Cách chạy.** Em biết với 400 khối thì cần đọc tối đa 9 khối. Chọn khối nào trước, so sánh với gì và loại bỏ những khối nào — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.
- **Vì sao và khác biệt.** Khác quét ở chỗ cần tệp đã xếp theo khóa. Vì sao có thể bỏ qua nhiều khối mà vẫn tìm đúng — **không rút ra được từ trang chiếu** `lec12-s06-02`.

#### Tra cứu trên B+-Tree — `lec12-s06-01` đến `lec12-s06-05`

- **Ý tưởng.** Dùng một cây cân bằng để tìm một khóa hoặc một khoảng khóa.
- **Cách chạy.** Em thấy đường tìm đi qua bốn mức. Nếu giữ ba mức trên trong bộ nhớ thì mỗi truy vấn chỉ cần đọc hai khối. Với truy vấn khoảng, em có thể lấy các thành phố từ Brooklyn trở đi hoặc tìm hai khoảng ở hai phía của Brooklyn.
- **Vì sao và khác biệt.** Cây hỗ trợ cả truy vấn điểm và khoảng. Bảng tìm nhị phân trước đó chỉ nêu truy vấn điểm.
- **Điều chưa rõ.** Cách chọn nhánh, tìm lá đầu tiên, lấy các khóa tiếp theo và xác định lúc dừng. Đặc biệt, nếu bốn mức đã có ba mức trong bộ nhớ thì khối thứ hai phải đọc là khối nào — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`.

#### Chèn vào B+-Tree — `lec12-s06-01`

- **Ý tưởng.** Thêm dữ liệu vào cây với số nút phải đọc và ghi có giới hạn.
- **Cách chạy.** Em biết có hai loại thao tác là đọc nút và ghi nút. Chèn vào đâu, xử lý nút đầy thế nào, khi nào cây cao thêm — **không rút ra được từ trang chiếu** `lec12-s06-01`.
- **Vì sao và khác biệt.** Tra cứu lấy dữ liệu có sẵn, còn chèn làm thay đổi cây. Vì sao sau khi chèn cây vẫn cân bằng — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Tìm một khóa bằng cách tra một thùng.
- **Cách chạy.** Em biết cần dùng bảng trong bộ nhớ để tìm thùng và đọc thùng đó. Cách chọn mục trong bảng, cách xử lý thùng đầy và cách mở rộng bảng — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.
- **Vì sao và khác biệt.** Băm có thể chỉ đọc một thùng, trong khi cây có nhiều mức. Vì sao tìm đúng thùng và vì sao băm không thuận lợi cho truy vấn khoảng — **không rút ra được từ trang chiếu** `lec12-s06-03`.

#### Bitmap Index — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`

- **Ý tưởng.** Dùng các bit để kết hợp nhiều điều kiện trên những thuộc tính có ít giá trị.
- **Cách chạy.** Em biết các bản ghi được đánh số liên tiếp. Khi thực hiện phủ định, em phải đảo bit rồi AND với một đối tượng gọi là \(E\).
- **Vì sao và khác biệt.** Bitmap xử lý từng bit, còn băm tìm một thùng. Mỗi bit đại diện cho gì, cách kết hợp các điều kiện, cách đọc kết quả và lý do cần \(E\) — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`.

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

- **Ý tưởng.** Trả lời truy vấn từ khóa bằng cách trộn các danh sách đã xếp tăng.
- **Cách chạy.** Em lấy danh sách ứng với từng từ khóa, trộn chúng và nhận một danh sách kết quả tăng.
- **Vì sao và khác biệt.** Bitmap dùng các bit, còn chỉ mục đảo dùng danh sách. Danh sách chứa gì, khi nào xuất một phần tử, khi nào bỏ qua và vì sao không bỏ sót kết quả — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

- **Ý tưởng.** Chuyển điều kiện phủ định thành các khoảng giá trị để có thể tra cứu bằng B+-Tree.
- **Cách chạy.** Với câu (a), em lấy Brooklyn và các thành phố đứng sau Brooklyn. Với câu (b), em lấy các thành phố đứng trước và đứng sau Brooklyn, bỏ Brooklyn. Em có thể quét bảng hoặc dùng cây để tìm từng khoảng.
- **Vì sao giải được bài toán.** Các khoảng này chứa đúng những giá trị cần giữ sau khi phủ định.
- **Điều chưa rõ.** Em được hướng dẫn ưu tiên quét ở câu (b), nhưng chưa biết Brooklyn chiếm bao nhiêu bản ghi, các bản ghi nằm ở đâu và căn cứ nào để so chi phí hai phương án — **không rút ra được từ trang chiếu** `lec12-s06-04`, `lec12-s06-05`.

Đây là phần em có thể tự kể lại đầy đủ nhất về cách biến đổi điều kiện truy vấn.

### 1.3. Các công thức chính

#### Chi phí quét — `lec12-s06-02`

\[
t_S+b_r\,t_T
\]

Em thấy có một khoản chi phí chỉ xuất hiện một lần và một khoản được nhân với số khối của bảng. Cộng hai khoản để có chi phí một lượt quét.

Ý nghĩa của \(t_S,t_T\), đơn vị của chúng và cách tính ra 44 ms — **không rút ra được từ trang chiếu** `lec12-s06-02`.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\leq(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Phần đầu cho biết số khối tối đa cần đọc. Phần sau là chi phí mỗi lần đọc. Nhân hai phần để được giới hạn trên của chi phí tìm kiếm. Với 400 khối, em tính được tối đa 9 lần đọc.

Vì sao mỗi vòng thu hẹp được miền tìm kiếm, vì sao xuất hiện logarit cơ số hai và mỗi lần đọc phải trả hai khoản nào — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Cận chiều cao B+-Tree — `lec12-s06-01`, `lec12-s06-06`

\[
h_i\leq\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

Từ câu hỏi tự kiểm tra, em đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là chiều cao. Với bậc 6 và 20 khóa, em tính được cận trên là 3 mức.

Chiều cao được đếm từ đâu đến đâu, vì sao lấy một nửa bậc cây làm cơ số và cận trên có nhất thiết đạt được hay không — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Tra cứu trên B+-Tree — `lec12-s06-01`, `lec12-s06-02`

\[
(h_i+1)(t_S+t_T)
\]

\[
\leq h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\quad\text{nút}
\]

Nhờ bảng thứ hai, em biết công thức đầu tính chi phí truy vấn điểm. Công thức sau cho biết số nút tối đa, có thêm một phần phụ thuộc vào \(m\).

Hai số cộng một có cùng ý nghĩa hay không, \(m\) đo gì, mẫu số đếm gì, công thức thứ hai đã bao gồm chi phí lấy bản ghi chưa — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Chèn vào B+-Tree — `lec12-s06-01`

\[
\text{Đọc }h_i,\qquad
\text{ghi }\leq 2h_i+1\text{ nút}
\]

Em biết số nút đọc bằng chiều cao cây và số nút ghi tối đa bằng hai lần chiều cao cộng một.

Vì sao phải nhân đôi, nút được cộng thêm là nút nào và trường hợp nào xảy ra nhiều lần ghi nhất — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`

\[
2^{g-g_j},\qquad t_S+t_T
\]

Em biết công thức thứ nhất đếm số mục cùng trỏ tới thùng \(j\). Công thức thứ hai cho biết chi phí tra một thùng khi bảng nằm trong bộ nhớ và không có tràn.

Hai đại lượng \(g,g_j\) đo gì và vì sao chênh lệch giữa chúng quyết định số mục cùng trỏ đến một thùng — **không rút ra được từ trang chiếu** `lec12-s06-01`.

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em hiểu đây là số phép toán. Dữ liệu được chia thành từng nhóm và nhóm cuối chưa đầy vẫn phải tính.

\(n_r,w\) đo gì, mỗi phép toán xử lý bao nhiêu bản ghi, công thức áp dụng cho AND, OR hay cả NOT — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Trộn danh sách — `lec12-s06-01`, `lec12-s06-02`

\[
\leq |L_1|+|L_2|\text{ lần so sánh}
\]

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu tổng độ dài hai danh sách giới hạn số lần so sánh. Khi hai danh sách được lưu liền nhau, chi phí đọc gồm hai khoản ban đầu và một khoản tỷ lệ với tổng số khối.

Vì sao mỗi phép so sánh giúp tiến thêm trong danh sách, tại sao có hệ số hai và \(b_1,b_2\) khác độ dài danh sách thế nào — **không rút ra được từ trang chiếu** `lec12-s06-01`, `lec12-s06-02`.

#### Thời gian của 100 truy vấn — `lec12-s06-03b`

\[
\begin{aligned}
100\cdot44&=4\,400\text{ ms}\\
100\cdot20{,}5&=2\,050\text{ ms}\\
100\cdot8{,}2&=820\text{ ms}<1\,000\text{ ms}
\end{aligned}
\]

Em lấy số truy vấn nhân với thời gian của từng truy vấn, rồi so kết quả với một giây. Quét và B+-Tree thông thường đều vượt thời gian cho phép. Khi giữ ba mức trên của cây trong bộ nhớ, tổng thời gian còn 820 ms nên đáp ứng được yêu cầu.

Cách suy ra ba số 44, 20,5 và 8,2 từ số khối phải đọc, vì sao giữ ba mức trên giúp giảm chi phí đúng bằng mức này — **không rút ra được từ trang chiếu** `lec12-s06-03b`.

---

## 2. Đánh giá việc thực hiện các đề xuất lần trước

Sau khi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md`, tôi đánh giá bản sửa **đã tiến bộ rõ nhất ở phần trả lời câu hỏi trung tâm và trình bày điều kiện áp dụng công thức**.

Tuy nhiên, hai vấn đề lớn của lần nhận xét trước vẫn còn. Sinh viên chưa nhìn thấy cách các thuật toán hoạt động trong hai bảng tổng kết và chưa có đủ căn cứ để tự bảo vệ lựa chọn cấu trúc trong bài tập cuối.

### `lec12-s06-00` — Mở bằng một quyết định cần đưa ra

**Chưa thực hiện.**

Lần trước đề xuất đưa bảng 400 khối trở lại ngay trang mở mạch. Bản mới giữ câu dẫn khái quát về giả thiết và loại truy vấn.

Câu dẫn đúng về định hướng, nhưng sinh viên chưa có một câu hỏi cụ thể để mang theo khi đọc hai bảng công thức tiếp theo.

### `lec12-s06-01` — Giải thích ý nghĩa của công thức

**Thực hiện một phần, có tiến bộ về độ chính xác.**

Những điểm đã làm tốt:

- Thống nhất dạng logarit của tìm nhị phân với `lec12-s06-02`.
- Bổ sung dấu bất đẳng thức cho các cận.
- Ghi rõ công thức băm đếm số mục trỏ tới thùng.
- Ghi rõ đơn vị phép toán của bitmap và số lần so sánh khi trộn danh sách.
- Bổ sung chi phí chèn B+-Tree, giúp bao quát thêm một kết quả quan trọng của bài.

Những đề xuất chưa thực hiện:

- Chưa giải thích hai số cộng một của B+-Tree.
- Chưa phân biệt trực tiếp chi phí truy vấn điểm và số nút của truy vấn khoảng ngay trong bảng.
- Chưa giải thích ý nghĩa các đại lượng \(m,n,N,g,g_j,w\).
- Chưa có hình hoặc ví dụ giúp đọc công thức bằng lời.

Đáng chú ý, phần **Chức năng** ghi rằng cột ba sẽ nêu nghĩa cạnh công thức, nhưng **Mặt trang** mới thực hiện điều này ở một số hàng.

Việc bỏ hàng chi phí đọc để dành chỗ cho chi phí chèn là lựa chọn có thể chấp nhận được. Cần khôi phục nghĩa của định vị và truyền khối trên `lec12-s06-02` hoặc `lec12-s06-03b`.

### `lec12-s06-02` — So sánh cách các thuật toán hoạt động

**Thực hiện khá tốt phần điều kiện chi phí, chưa thực hiện phần trực quan hóa thao tác.**

Bản sửa đã ghi rõ:

- Công thức B+-Tree dành cho truy vấn điểm.
- Băm cần bảng trong bộ nhớ và không tràn.
- Bitmap được tính bằng số phép toán.
- Chi phí đọc danh sách áp dụng khi lưu liền nhau.

Đây là những sửa đổi có giá trị chuyên môn.

Tuy nhiên, cả sáu thao tác đặc trưng được đề xuất lần trước đều chưa hiện diện đầy đủ. Những ô như “cân bằng”, “đúng từng bit”, “kết quả tăng” mô tả tính chất của kết quả nhưng chưa giúp sinh viên nhớ cách tạo ra kết quả đó.

### `lec12-s06-03` — Sơ đồ chọn cấu trúc

**Đã thực hiện phần lớn, còn thiếu một lựa chọn quan trọng.**

Việc thay hình chi phí bằng sơ đồ năm nhánh là hợp lý. Đặc biệt, đưa quét vào sơ đồ như một phương án có thể chủ động lựa chọn là cải thiện tốt.

Tuy nhiên:

- Nhánh “một khóa: băm” làm mất lựa chọn B+-Tree cho truy vấn điểm.
- Điều kiện “không tràn” chưa nhắc bảng địa chỉ trong bộ nhớ.
- Nhánh chỉ mục đảo chưa nhắc danh sách phải tăng theo định danh.
- Phản ví dụ về chỉ mục chậm hơn quét vẫn chưa xuất hiện.

Điểm đầu tiên còn gây vướng mắc khi chuyển sang `lec12-s06-03b`, nơi chính B+-Tree được dùng để giải quyết truy vấn một khóa.

### `lec12-s06-03b` — Dùng thanh thời gian để trả lời câu hỏi mở đầu

**Đây là đề xuất được thực hiện tốt nhất.**

Bản mới đã có đủ ba phương án, thanh ngang cùng tỷ lệ, vạch một giây, đường tìm trên cây và khung bộ nhớ quanh ba mức trên.

Sinh viên có thể nhìn thấy ngay hai kết quả quan trọng:

- Dùng B+-Tree vẫn chưa đủ để đáp ứng 100 truy vấn mỗi giây.
- Giữ ba mức trên trong bộ nhớ giúp đưa tổng thời gian xuống dưới giới hạn.

Ba kết quả số đều đúng theo Tình huống 12.1 của ghi chú.

Phần còn thiếu là bước chuyển từ số khối sang thời gian. Hình chưa mô tả rõ khối bản ghi nằm bên dưới lá và các phép tính vẫn bắt đầu từ những con số đã tính sẵn.

### `lec12-s06-04`, `lec12-s06-05` — Bài tập Brooklyn

**Đã sửa một phần lập luận, chưa thực hiện phần minh họa.**

Hai sửa đổi tốt:

- Câu (a) đã dùng “phân cụm **hay** \(m\) nhỏ”, khắc phục cách hiểu phải đồng thời thỏa cả hai điều kiện.
- Câu (b) đã bỏ khẳng định thiếu căn cứ rằng kết quả luôn gần bằng cả bảng và bổ sung trường hợp Brooklyn chiếm nhiều khối.

Tuy nhiên, hai dải khóa minh họa phép phủ định và hai phân bố dữ liệu đối lập đều chưa xuất hiện.

Câu “chỉ dùng chỉ mục khi nó phân cụm và Brooklyn chiếm nhiều khối” còn mang tính tuyệt đối. Cần xem lại phạm vi của kết luận này theo mô hình chi phí ở §5 và Nhận xét 12.19.

### `lec12-s06-06` — Câu hỏi tự kiểm tra

**Thực hiện một phần nhỏ.**

Câu đầu đã đổi thành câu hỏi “vì sao”, đúng với đề xuất lần trước. Hai câu còn lại giữ nguyên.

Sinh viên vẫn chưa được yêu cầu giải thích trực tiếp khi nào nên bỏ một chỉ mục có sẵn để chuyển sang quét. Đây lại là năng lực cốt lõi của mục tiêu học tập thứ năm.

### `lec12-s06-07`, `lec12-s06-08` — Bài tập và tài liệu

**Đã đáp ứng chức năng chính, một số đề xuất trình bày chưa thực hiện.**

- `lec12-s06-07` ghi rõ các bài trên lớp, kể cả 12.16. Việc phân nhóm theo mục kiến thức khá thuận tiện, dù chưa tách riêng hai nhóm bài.
- `lec12-s06-08` có thêm dòng nối sang Bài 13, giúp kết thúc bài tự nhiên hơn. Các mục tham khảo vẫn chưa được nhóm theo nhu cầu tra cứu.

Hai trang này có mức ưu tiên chỉnh sửa thấp.

---

## 3. Những điểm cần sửa trước khi dựng trang chiếu

### 3.1. `lec12-s06-03b` — Cho sinh viên tự tính được 820 ms

**Ưu tiên cao nhất.**

Trang mới đã cho thấy kết quả của phép so sánh rất tốt. Chỉ cần bổ sung một chi tiết hình và thay ba dòng tính là có thể hoàn chỉnh lập luận.

#### Hình đề xuất

Giữ nguyên ba thanh thời gian và vạch 1 000 ms.

Bên phải, vẽ đường tìm gồm năm đối tượng xếp dọc:

1. Gốc.
2. Nút trong.
3. Nút trong.
4. Lá.
5. Khối bản ghi.

Ba đối tượng đầu nằm trong khung nét đứt ghi “Bộ nhớ”. Lá và khối bản ghi nằm ngoài khung, có viền đậm. Khối bản ghi dùng hình chữ nhật khác hình nút cây để sinh viên nhận ra đây là dữ liệu thực sự cần lấy.

Dùng hai ngoặc dọc:

- “5 khối” bao trọn đường tìm.
- “2 khối” chỉ bao lá và khối bản ghi.

Đổi nhãn thanh thứ hai thành “Cây, đệm rỗng” và thanh thứ ba thành “Giữ ba mức”.

#### Thay ba dòng tính hiện tại

\[
\begin{aligned}
100(4+400\cdot0{,}1)&=4\,400\text{ ms}\\
100\cdot5(4+0{,}1)&=2\,050\text{ ms}\\
100\cdot2(4+0{,}1)&=820\text{ ms}
\end{aligned}
\]

Dùng lại màu xanh lam cho thời gian định vị 4 ms và màu nâu cho thời gian truyền 0,1 ms theo quy ước chung.

Câu trên mặt trang có thể đổi thành:

> Với 100 truy vấn điểm, chỉ còn phải đọc lá và khối bản ghi từ đĩa.

Nên giới hạn kết luận trong mô hình đang xét. Con số 820 ms là tổng thời gian đọc đĩa cho 100 truy vấn theo giả thiết của Tình huống 12.1. Đây chưa phải bảo đảm thông lượng của mọi hệ thống sử dụng B+-Tree có bộ đệm.

**Kết quả mong muốn:** sinh viên chỉ vào được từng khối trên hình, tự tính được ba thời gian và giải thích vì sao bộ đệm quyết định kết quả cuối cùng.

### 3.2. `lec12-s06-03` — Cho thấy cùng một loại truy vấn có nhiều lựa chọn

Sơ đồ hiện tại dễ được ghi nhớ thành năm cặp tương ứng cố định giữa truy vấn và cấu trúc.

Trong khi đó, ghi chú §5 cho phép dùng cả băm lẫn B+-Tree cho truy vấn điểm. Điều quan trọng là biết khi nào từng phương án có lợi.

#### Hình đề xuất

Giữ năm nhánh nhưng sửa nội dung:

- **Một khóa:** B+-Tree hoặc băm. Băm có nhãn “Bảng trong RAM”, “Không tràn”.
- **Một khoảng:** B+-Tree. Nhãn “Phân cụm hoặc ít khớp”.
- **Nhiều điều kiện:** Bitmap. Nhãn “Ít giá trị”.
- **Từ khóa:** Chỉ mục đảo. Nhãn “Danh sách tăng”.
- **Khớp phần lớn:** Quét. Nhãn “Đọc liên tiếp”.

Đặt quét ở vị trí có thể đối chiếu với các nhánh còn lại. Có thể dùng một thanh ngang dưới sơ đồ ghi “Quét 400 khối: 44 ms”.

#### Bổ sung phản ví dụ ngắn

Thay câu kết luận đang lặp gần nguyên văn câu dẫn của `lec12-s06-00` bằng một tình huống cụ thể:

> Khi bản ghi khớp nằm rải rác, chỉ mục có thể chậm hơn quét.

Bên dưới nhánh B+-Tree, dùng lại ví dụ của Nhận xét 12.19:

- 6 bản ghi rải rác, 41 ms.
- 7 bản ghi rải rác, 45,1 ms.
- Quét, 44 ms.

Hai con số này áp dụng cho cây cao bốn mức, các khóa khớp nằm trên một lá, mỗi bản ghi phải đọc riêng và bộ đệm ban đầu rỗng.

Đây là phản ví dụ đặc biệt hiệu quả. Chỉ thêm một bản ghi khớp đã có thể làm thay đổi lựa chọn. Sinh viên sẽ hiểu cụ thể thế nào là “\(m\) nhỏ” trong mô hình này.

### 3.3. `lec12-s06-01` — Phân biệt các đại lượng đang đếm

Tôi đề nghị giữ bảng ba cột và bảy hàng. Bản storyboard chung hiện đã dùng đủ 55 trang giảng, nên phương án thêm `lec12-s06-01b` của vòng trước không còn phù hợp.

Có thể rút gọn tiêu đề cột thành **Kết quả | Giả thiết | Đếm gì?** và dùng phần chữ tiết kiệm được để bổ sung nghĩa.

Những thay đổi quan trọng nhất:

- **Tìm nhị phân.** Gắn nhãn “đọc khối giữa” với phần logarit.
- **Cận chiều cao.** Gắn \(n\) với bậc cây, \(N\) với số khóa ở lá.
- **Tra cứu B+-Tree.** Tách hai dòng trong cùng ô, ghi “Điểm, ms” và “Khoảng, nút”. Đặt \(m\) cạnh nhãn “số khóa khớp”.
- **Chèn B+-Tree.** Giữ số nút đọc và ghi, bổ sung dấu hiệu “tách khi đầy”.
- **Băm mở rộng.** Thay “chèn theo thuật toán” bằng điều kiện có nội dung cụ thể hơn, chẳng hạn “chung tiền tố \(g_j\) bit”.
- **Bitmap.** Ghi “AND/OR trên từ máy”.
- **Trộn danh sách.** Giữ đơn vị số lần so sánh như bản mới.

#### Hai số cộng một cần được phân biệt

Theo Mệnh đề 12.17:

- Trong truy vấn điểm, số cộng một là **khối dữ liệu chứa bản ghi**.
- Trong cận số nút của truy vấn khoảng, số cộng một dành cho **lá cuối**. Chi phí lấy các bản ghi còn phải tính riêng.

Có thể tận dụng hai dòng công thức ngay trong ô bằng các nhãn ngắn đặt dưới số hạng tương ứng. Hình tại `lec12-s06-03b` sẽ minh họa trường hợp thứ nhất.

Với trường hợp thứ hai, dùng lại kết quả của `lec12-s03-08` trong một dòng thay số ngắn nếu bố cục cho phép:

\[
3+\lfloor4/2\rfloor+1=6\text{ nút tối đa}
\]

Khoảng từ El Said tới Kim thực tế đọc 5 nút. Sự khác nhau giữa 5 và 6 giúp sinh viên nhận ra ý nghĩa của cận trên.

### 3.4. `lec12-s06-02` — Khôi phục mỗi thuật toán bằng một thao tác đặc trưng

Đây vẫn là trang cần cải thiện nhiều nhất về trực giác thuật toán.

Nên giữ khung bảng bốn cột theo P4 của storyboard chung. Trong cột “Bảo đảm”, thay những mô tả quá chung bằng các cụm từ giúp sinh viên nhớ lại cách chạy.

- **Quét:** “Đọc liền, kiểm từng bản ghi”.
- **Nhị phân:** “Đọc giữa, loại một nửa”.
- **B+-Tree:** “Xuống lá, duyệt lá kế”.
- **Băm:** “Tra tiền tố, đọc thùng”.
- **Bitmap:** “Ghép bit cùng vị trí”.
- **Trộn:** “So đầu, tiến con trỏ”.

Có thể giữ các bảo đảm định lượng trong cột chi phí, nhất là cận số lần đọc của tìm nhị phân.

Nếu dùng hình thu nhỏ thay một phần chữ, ưu tiên những thao tác khó diễn đạt bằng tên thuật toán:

- **Băm:** bốn mục `00`, `01`, `10`, `11`, trong đó `00` và `01` cùng trỏ tới một thùng có tiền tố `0`. Khoanh đường đi của khóa bắt đầu bằng `01`.
- **Bitmap:** hai hàng `1010` và `0110`, khoanh cột thứ ba và ghi kết quả AND là `0010`.
- **Trộn:** hai danh sách `[1, 2]` và `[1, 3]`. Viền đậm hai số 1 để xuất kết quả, sau đó đánh dấu số 2 bị bỏ qua khi tìm giao.

Không cần đặt cả sáu hình thu nhỏ cạnh sáu công thức nếu gây chật trang.

#### Những điều kiện chi phí còn thiếu

`lec12-s06-02` nên làm rõ thêm ba điểm:

1. **B+-Tree:** công thức truy vấn điểm đang xét trường hợp tìm thấy bản ghi, các khối cần đọc chưa có trong bộ đệm.
2. **Bitmap:** số phép toán áp dụng cho một lần AND hoặc OR trên hai bitmap. Phủ định có thêm bước AND với \(E\), nên chi phí theo mô hình của bài là hai lần số phép toán này.
3. **Danh sách đảo:** công thức tính thời gian đọc hai danh sách, chưa bao gồm thời gian tra từ điển. Thứ tự tăng giúp thuật toán trộn đúng, còn lưu liền nhau giúp giảm số lần định vị.

Cần tránh để sinh viên so sánh trực tiếp 313 phép toán bitmap với 44 ms quét bảng. Hai đại lượng đo hai loại công việc khác nhau.

### 3.5. `lec12-s06-04`, `lec12-s06-05` — Để sinh viên tự quyết định phương án trong bài Brooklyn

Đây là bài tập tổng hợp tốt, nhưng bản hiện tại vẫn cho sinh viên biết đáp án lựa chọn sớm hơn căn cứ lựa chọn.

#### Trang đề `lec12-s06-04`

Bổ sung một dải khóa đã xếp:

`Albany` · `Boston` · `Brooklyn` · `Chicago` · `Denver`

Dùng hai bản sao của dải, một cho mỗi câu, chưa đánh dấu đáp án.

Đặt câu hỏi:

> Mỗi điều kiện giữ lại những thành phố nào? Cần tìm mấy khoảng?

Nên ghi rõ `branch_city` không có giá trị NULL để giới hạn bài toán trong mô hình thứ tự đang xét.

#### Trang lời giải `lec12-s06-05`

Dùng lại hai dải khóa.

- Câu (a) đặt một ngoặc liền từ Brooklyn tới Denver, gồm cả Brooklyn.
- Câu (b) đặt hai ngoặc riêng, một từ Albany tới Boston và một từ Chicago tới Denver. Gạch chéo Brooklyn.

Cách vẽ này giúp sinh viên thấy ngay vì sao một phép phủ định tạo ra một khoảng, phép còn lại tạo ra hai khoảng.

#### Bổ sung hai phân bố dữ liệu giả định

Dùng hai thanh ngang dài bằng nhau, mỗi thanh biểu diễn 1 000 chi nhánh.

- **Trường hợp thứ nhất:** Brooklyn có 10 chi nhánh. Câu (b) giữ 990 bản ghi.
- **Trường hợp thứ hai:** Brooklyn có 990 chi nhánh. Câu (b) chỉ giữ 10 bản ghi.

Gạch chéo phần Brooklyn bị loại. Ghi số bản ghi được giữ bên cạnh mỗi thanh.

Chỉ cần nhìn hai thanh, sinh viên đã có thể giải thích vì sao cùng một điều kiện phủ định lại dẫn tới hai quyết định khác nhau.

#### Sửa kết luận về lựa chọn chỉ mục

Câu hiện tại của `lec12-s06-05`:

> (b) chỉ dùng chỉ mục khi nó phân cụm và Brooklyn chiếm nhiều khối.

Cách viết này dễ khiến sinh viên hiểu phân cụm là điều kiện bắt buộc. Theo mô hình chi phí tại Mệnh đề 12.17 và Nhận xét 12.19, chỉ mục không phân cụm vẫn có thể đáng cân nhắc nếu số bản ghi cần lấy rất nhỏ, sau khi tính cả chi phí tìm hai khoảng.

Đề xuất đổi thành:

> (b) Thường quét khi nhiều bản ghi khớp. Cân nhắc hai khoảng nếu bỏ qua được phần lớn dữ liệu.

Kết luận chung cho cả hai câu:

> Điều kiện xác định khoảng cần tìm. Số bản ghi khớp và vị trí của chúng quyết định chi phí.

Thư mục rà soát không có `exercises.md`, nên tôi chưa thể kiểm tra nguyên văn lời giải chính thức của Bài tập 12.16. Đề xuất trên dựa vào mô hình chi phí trong `ghi-chu.md`.

### 3.6. `lec12-s06-06` — Kiểm tra khả năng giải thích và lựa chọn

Câu hỏi tìm nhị phân đã được cải thiện. Hai câu còn lại có thể cụ thể hơn bằng cách nhắc lại một thao tác thực tế.

Đề xuất ba câu:

1. Tệp 400 khối đã xếp. Vì sao tìm nhị phân đọc tối đa 9 khối?
2. Cây bậc 6, 20 khóa cao tối đa mấy mức? Tìm thấy khóa còn đọc gì?
3. Bản ghi 4 đã xóa. Nếu chỉ đảo bitmap thì sai ở đâu?

Có thể rút dòng dẫn để dành chỗ cho ba câu hỏi.

#### Hình đề xuất cho câu bitmap

Dùng bốn cột bản ghi, mỗi hàng bốn ô bit:

```text
Bản ghi          1  2  3  4
Điều kiện B      1  0  0  0
Tồn tại E        1  1  1  0
NOT B            0  1  1  1
NOT B AND E      0  1  1  0
```

Đánh dấu cột thứ tư bằng nét đứt và khoanh hai bit cuối khác nhau.

Sinh viên có thể tự nhìn thấy bản ghi đã xóa xuất hiện trở lại sau phép đảo bit. Phép AND với \(E\) loại vị trí đó.

#### Kiểm tra mục tiêu chọn cấu trúc

Nếu giữ trần chữ của `lec12-s06-06`, chuyển câu hỏi sau sang cuối `lec12-s06-05`:

> Khi nào có sẵn B+-Tree mà vẫn nên quét?

Đây là câu hỏi cần thiết để kiểm tra trực tiếp mục tiêu thứ năm của bài.

### 3.7. `lec12-s06-00`, `lec12-s06-07`, `lec12-s06-08` — Hoàn thiện đầu và cuối mạch

**`lec12-s06-00`**

Thay câu dẫn hiện tại bằng câu hỏi:

> Bảng có 400 khối. Khi nào đọc vài khối là đủ? Khi nào quét lại nhanh hơn?

Dòng từ khóa:

> Loại truy vấn · số bản ghi khớp · số khối đọc · chi phí

Hai câu hỏi này sẽ được trả lời lần lượt ở `lec12-s06-03b` và `lec12-s06-05`.

**`lec12-s06-07`**

Có thể tách danh sách thành ba cột `Mục | Tự làm | Trên lớp`. Nếu giữ hai cột, nên dùng định dạng chữ khác nhau cho các bài trên lớp để sinh viên nhận ra ngay những bài còn phải làm.

**`lec12-s06-08`**

Giữ dòng nối sang Bài 13. Có thể nhóm các mục tham khảo theo ba nhu cầu “Chi phí I/O”, “Chỉ mục”, “Cây tìm kiếm” và làm nổi bật liên kết ghi chú bài giảng.

---

## 4. Phương án chỉnh sửa trong giới hạn hiện tại

Storyboard chung đã sử dụng cả hai trang dự phòng và đạt đúng trần 55 trang giảng. Mạch 6 hiện có 10 trang và 13 phút, nhiều hơn một phút so với phương án được bàn ở lần nhận xét trước.

Tôi đề nghị **giữ nguyên số trang**, tập trung thay nội dung trong các trang hiện có.

- **`lec12-s06-00` — 30 giây.** Khơi lại bài toán 400 khối.
- **`lec12-s06-01` — 2 phút.** Phân biệt đơn vị, cận trên và ý nghĩa các số hạng.
- **`lec12-s06-02` — 1 phút 30 giây.** Nhắc lại thao tác đặc trưng của sáu phương pháp.
- **`lec12-s06-03` — 1 phút 30 giây.** Chọn cấu trúc và xem trường hợp chỉ mục chậm hơn quét.
- **`lec12-s06-03b` — 2 phút.** Đếm năm khối, hai khối rồi tự tính thời gian cho 100 truy vấn.
- **`lec12-s06-04`, `lec12-s06-05` — 3 phút.** Xác định khoảng và so sánh hai phân bố Brooklyn.
- **`lec12-s06-06` — 1 phút 30 giây.** Giải thích ba câu tự kiểm tra.
- **`lec12-s06-07`, `lec12-s06-08` — 1 phút.** Giao bài và hướng dẫn đọc.

Các hình đề xuất đều có thể dựng tĩnh. Khi bổ sung hình cho trang bài tập, cần thay bớt chữ và tính lại giới hạn theo NT17. Hai bảng `lec12-s06-01`, `lec12-s06-02` hiện đã đạt 60/60, nên ưu tiên thay nội dung ô và rút tiêu đề.

Nếu chỉ còn thời gian thực hiện ba chỉnh sửa, tôi sẽ chọn theo thứ tự:

1. **`lec12-s06-03b`** — Vẽ khối bản ghi và thay số từ mô hình chi phí.
2. **`lec12-s06-03`, `lec12-s06-04`, `lec12-s06-05`** — Cho thấy lựa chọn thay đổi khi số lượng và vị trí bản ghi khớp thay đổi.
3. **`lec12-s06-01`, `lec12-s06-02`** — Gắn mỗi công thức với đại lượng được đếm và mỗi thuật toán với một thao tác có thể kể bằng lời.

## 5. Kết luận và chấm điểm

Bản sửa đã giải quyết tốt hơn câu hỏi **phương án nào đáp ứng 100 truy vấn mỗi giây**. Trang `lec12-s06-03b` là cải tiến đáng giữ nhất, cả về bố cục lẫn giá trị sư phạm.

Điểm còn thiếu là khả năng để sinh viên tự đi từ truy vấn đến quyết định. Sau khi xem mạch tổng kết, sinh viên cần trả lời được bốn câu hỏi liên tiếp:

1. Tôi cần tìm một khóa, một khoảng, nhiều điều kiện hay các từ khóa?
2. Cấu trúc này giúp tôi bỏ qua phần dữ liệu nào?
3. Tôi thực sự phải đọc bao nhiêu khối từ đĩa?
4. Nếu số bản ghi khớp hoặc cách bố trí dữ liệu thay đổi, lựa chọn còn có lợi không?

Bản hiện tại trả lời khá tốt câu thứ nhất và một phần câu thứ ba. Câu thứ hai và thứ tư vẫn cần thêm minh họa và căn cứ tính toán. Vì vậy, mạch đã tiến bộ so với lần trước nhưng chưa đạt mức 9 ở các tiêu chí đòi hỏi sinh viên tự kể lại đầy đủ.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

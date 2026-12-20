# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 5 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 4,0; Mạch dẫn dắt 5,5; Trực quan hóa 4,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 4,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/1

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 5 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý Bài 12 — Mạch 1: Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

*Phạm vi đánh giá gồm 5 trang từ `lec12-s01-01` đến `lec12-s01-05`. Báo cáo dựa trên ảnh chụp được cung cấp và đối chiếu công thức với `mach.md`. Tệp này không ghi nhận lượt bấm riêng trong mạch 1.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em hiểu rằng khi dữ liệu nằm ngoài bộ nhớ, việc đọc cả bảng để tìm một bản ghi có thể mất quá nhiều thời gian, nhất là khi có nhiều yêu cầu tìm kiếm mỗi giây. Chỉ mục giúp xác định những khối cần đọc để giảm thời gian tìm kiếm. Bài học sẽ đi từ cách tính chi phí đọc dữ liệu đến các cấu trúc chỉ mục khác nhau, rồi học cách lựa chọn cấu trúc phù hợp với truy vấn.

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-05`

- **Ý tưởng:** Đọc toàn bộ bảng để tìm bản ghi cần thiết.
- **Cách chạy:** Em hiểu là phải đọc hết 400 khối của bảng `takes`. Việc kiểm tra từng bản ghi trong khối và điều kiện được phép dừng sớm thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).
- **Vì sao tìm được:** Nếu đọc hết bảng thì sẽ không bỏ sót bản ghi cần tìm. Tuy nhiên, ví dụ cho thấy cách này không đáp ứng được 100 lượt tìm mỗi giây.
- **Vai trò:** Đây là cách tìm kiếm ban đầu để so sánh với các phương pháp khác.

#### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

- **Ý tưởng:** Trên một dãy đã sắp xếp, so sánh với phần tử giữa để loại bỏ một nửa phạm vi tìm kiếm.
- **Cách chạy:** Chọn phần tử giữa, so sánh với giá trị cần tìm, bỏ nửa không cần xét rồi tiếp tục trên phần còn lại.
- **Vì sao tìm được:** Em biết dãy phải được sắp xếp và sau mỗi lần so sánh có thể bỏ một nửa. Cách xác định chính xác nửa cần giữ và điều kiện kết thúc thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).
- **Khác với quét:** Có thể bỏ qua nhiều phần tử. Tuy nhiên, khi bảng được lưu thành các khối, phải chọn khối nào, so sánh với bản ghi nào trong khối và tốn bao nhiêu lần đọc thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

- **Ý tưởng:** Dùng thông tin trong chỉ mục để biết cần đọc khối nào.
- **Cách chạy:** Tra chỉ mục, tìm khối được chỉ dẫn, rồi đọc khối đó để tìm bản ghi.
- **Vì sao hữu ích:** Nếu biết nơi cần đọc thì không phải đọc cả bảng.
- **Khác với tìm kiếm nhị phân:** Chỉ mục lưu thông tin gì, bản thân nó được tra cứu bằng cách nào và vì sao việc tra chỉ mục lại rẻ hơn tìm trực tiếp trên bảng thì **không rút ra được từ trang chiếu** (`lec12-s01-01`).

#### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết đây là một cấu trúc chỉ mục có thứ tự, hỗ trợ tìm một giá trị, tìm theo khoảng và chèn dữ liệu.

Ý tưởng tổ chức cây, cách đi từ gốc đến lá, cách tìm theo khoảng, cách chèn, lý do chỉ cần đọc ít khối và sự khác biệt với tìm kiếm nhị phân đều **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng:** Dùng hàm băm để xác định thùng tương ứng với một khóa.
- **Cách chạy:** Lấy khóa cần tìm, đưa qua hàm băm và đến thùng được xác định. Phải làm gì tiếp theo nếu thùng chứa nhiều bản ghi hoặc đã đầy thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).
- **Vì sao hữu ích:** Em hình dung có thể đi thẳng đến một thùng thay vì dò cả bảng.
- **Khác với phương pháp trước:** Băm dùng hàm để xác định nơi tìm. Sự khác biệt giữa băm tĩnh, băm mở rộng và B+-Tree, cũng như cách chèn và xử lý tràn, đều **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em chỉ biết có thể thực hiện truy vấn bằng các phép toán bitmap.

Bitmap biểu diễn thông tin gì, mỗi bit ứng với cái gì, cách kết hợp các bitmap để tìm bản ghi, vì sao cách này hiệu quả và khác với băm ở đâu đều **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Chỉ mục đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết phương pháp này có các danh sách và cần trộn chúng để trả lời truy vấn.

Mỗi danh sách chứa gì, cách tạo và trộn danh sách, vì sao kết quả trộn trả lời được truy vấn và sự khác biệt với bitmap đều **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### 1.3. Các công thức chính

#### Hàm băm \(h(v)\) — `lec12-s01-02`

- \(v\) là khóa.
- \(h\) là hàm băm.
- \(h(v)\) xác định thùng chứa khóa đó.

Em dùng kết quả để biết cần đến thùng nào. Cách tính cụ thể và quan hệ giữa thùng với khối dữ liệu **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số lần so sánh tối đa khi tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2 s\rfloor+1
\]

- \(s\) là số phần tử trong dãy.
- Logarit cơ số hai gắn với việc liên tục chia đôi phạm vi tìm kiếm.
- Dấu lấy phần nguyên dưới làm tròn xuống, sau đó cộng thêm một.
- Kết quả cho biết số lần so sánh tối đa.

Vì sao cần cộng một, trường hợp nào đạt số lần so sánh tối đa và cách chuyển số lần so sánh thành thời gian đọc dữ liệu ngoài bộ nhớ **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\ \text{ms},\qquad t_S=4\ \text{ms}
\]

- \(t_T\) là thời gian truyền một khối.
- \(t_S\) là thời gian định vị.
- Em nhận thấy định vị mất nhiều thời gian hơn truyền một khối.

Khi đọc nhiều khối liên tiếp thì cần định vị bao nhiêu lần, khi đọc các khối cách xa nhau thì tính thế nào, và cách cộng hai loại chi phí này **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số khối của bảng `takes` — `lec12-s01-02`

\[
\underbrace{10\,000}_{n_r}/
\underbrace{25}_{f_r}
=\underbrace{400}_{b_r}
\]

- \(n_r\) là tổng số bản ghi của bảng.
- \(f_r\) là số bản ghi chứa trong một khối.
- \(b_r\) là số khối chứa bảng.

Em lấy 10.000 bản ghi chia cho 25 bản ghi mỗi khối, được 400 khối. Kết quả này dùng để xác định lượng dữ liệu phải đọc nếu quét cả bảng.

Đây là công thức em có thể kể lại đầy đủ nhất trong phần mở đầu.

#### Chi phí của 100 lượt tìm kiếm — `lec12-s01-05`

\[
100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}
\]

- 100 là số lượt tìm kiếm cần thực hiện trong một giây.
- 44 có vẻ là số mili giây cần cho một lần quét bảng.
- 4.400 là tổng thời gian cần để thực hiện 100 lần quét.
- 1.000 mili giây là thời gian có trong một giây.

Em hiểu kết luận là quét bảng không đáp ứng được yêu cầu.

Tuy nhiên, **vì sao một lần quét mất đúng 44 ms** và vì sao có thể cộng thời gian của 100 lượt tìm rồi so sánh trực tiếp với một giây thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

---

## 2. Nhận xét tổng thể

**Điểm mạnh nhất của mạch là đã có một bài toán thực tế đủ sức dẫn dắt toàn bộ bài học. Điểm yếu lớn nhất là bài toán ấy xuất hiện quá muộn và bước tính quan trọng nhất lại bị bỏ qua.**

Sinh viên được giới thiệu lần lượt các ký hiệu, mục tiêu, tên cấu trúc dữ liệu và tài liệu đọc trước khi thực sự biết vì sao phải học chúng.

Trình tự hiện tại:

> Chỉ mục có ích → Nhắc kiến thức → Liệt kê mục tiêu → Liệt kê nội dung → Đặt bài toán.

Trình tự đề xuất:

> Gặp bài toán → Thử cách đơn giản → Tính chi phí và thấy giới hạn → Hình thành nhu cầu về chỉ mục → Khám phá các hướng giải quyết.

Đây là mạch mở đầu nên chưa cần dạy đầy đủ thao tác chèn cây, tách thùng hay chứng minh bất biến. Tuy vậy, sau năm trang, sinh viên nên hình dung được **một chỉ mục trông như thế nào, nó giúp bỏ qua những khối nào và vì sao điều đó đáng giá**.

Hiện tại, cả năm trang đều chưa có hình minh họa khối dữ liệu hoặc cấu trúc chỉ mục.

## 3. Những vấn đề cần sửa trước tiên

### 3.1. Làm rõ nguồn gốc của 44 ms

**Trang liên quan:** `lec12-s01-02`, `lec12-s01-05`.

Đây là điểm đứt quan trọng nhất trong mạch.

Trang 2 cho sinh viên ba dữ kiện cần thiết:

- 400 khối.
- Truyền một khối mất 0,1 ms.
- Định vị mất 4 ms.

Trang 5 sử dụng ngay kết quả 44 ms. Sinh viên phải tự tìm ra quy tắc đếm số lần định vị và truyền khối, trong khi đây chính là kiến thức nền tảng của bài học.

**Đề xuất bổ sung hình dòng thời gian trên `lec12-s01-05`.**

Vẽ một thanh ngang gồm hai phần có chiều dài tỷ lệ với thời gian:

- Đoạn màu cam chiếm khoảng 9% thanh, ghi **Định vị một lần — 4 ms**.
- Đoạn màu xanh chiếm khoảng 91% thanh, ghi **Truyền 400 khối liên tiếp — 40 ms**.
- Bên dưới có dấu ngoặc bao toàn thanh, ghi **Một lần quét — 44 ms**.

Phía trên thanh thời gian, vẽ các khối liền nhau \(B_1,B_2,B_3,\ldots,B_{400}\). Một mũi tên màu cam chỉ đến khối đầu tiên. Một mũi tên màu xanh chạy dọc toàn bộ dãy khối.

Sau khi sinh viên đã nhìn thấy hai thao tác, mới hiện công thức:

\[
\begin{aligned}
T_{\text{quét}}
&=\underbrace{1\times4}_{\text{định vị}}
+\underbrace{400\times0{,}1}_{\text{truyền khối}}\\
&=44\ \text{ms}.
\end{aligned}
\]

Ghi rõ giả thiết của ví dụ:

> Các khối nằm liên tiếp, chưa có trong bộ nhớ đệm. Một thiết bị đọc lần lượt các yêu cầu. Mỗi lượt tìm trong ví dụ này quét đủ 400 khối.

Nhờ vậy, sinh viên hiểu được cả kết quả lẫn điều kiện để kết quả có ý nghĩa.

### 3.2. Biến câu hỏi “đọc vài khối” thành một mục tiêu định lượng

**Trang liên quan:** `lec12-s01-05`.

Câu hỏi cuối trang hiện tại rất có tiềm năng:

> Cấu trúc nào chỉ đọc vài khối?

Tuy nhiên, nếu không biết “vài” là bao nhiêu, sinh viên khó đánh giá một giải pháp có đủ tốt hay không.

Từ chính số liệu đang có, nên tính thêm ngân sách thời gian trung bình cho một lượt tìm:

\[
\frac{1\,000\ \text{ms}}{100\ \text{lượt}}
=10\ \text{ms/lượt}.
\]

Trong cùng mô hình chi phí, giả sử mỗi lần đọc một khối ở vị trí rời rạc đều cần định vị lại:

- Đọc một khối mất \(4+0{,}1=4{,}1\) ms.
- Đọc hai khối mất \(8{,}2\) ms.
- Đọc ba khối mất \(12{,}3\) ms.

**Hình đề xuất:** Vẽ bốn thanh ngang có chung trục thời gian từ 0 đến 45 ms, một đường dọc nổi bật tại 10 ms.

- Quét 400 khối liên tiếp — 44 ms.
- Đọc 3 khối rời rạc — 12,3 ms.
- Đọc 2 khối rời rạc — 8,2 ms.
- Đọc 1 khối — 4,1 ms.

Các thanh vượt ngân sách mang màu cam, các thanh nằm trong ngân sách mang màu xanh.

Kết trang bằng câu hỏi:

> Nếu mỗi lần đọc đều phải định vị lại, làm thế nào tìm được bản ghi chỉ với hai lần đọc khối?

Câu hỏi này tạo ra một đích cụ thể để sinh viên tiếp tục suy nghĩ. Đồng thời, nó chuẩn bị cho một nhận xét rất quan trọng về sau: số khối đọc và số lần định vị đều ảnh hưởng đến hiệu năng.

### 3.3. Cho sinh viên nhìn thấy một chỉ mục trước khi giới thiệu tên các loại chỉ mục

**Trang liên quan:** `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05`.

Câu đề dẫn ở trang 1 đã diễn đạt đúng công dụng của chỉ mục, nhưng sinh viên chưa được nhìn thấy cơ chế thực hiện.

**Hình đề xuất trên `lec12-s01-01` hoặc phần cuối `lec12-s01-05`:**

Dùng một bảng dữ liệu thu nhỏ gồm tám khối, mỗi khối chứa 25 bản ghi. Giả sử khóa được sắp xếp tăng dần để minh họa.

- \(B_1\) chứa khóa 1–25.
- \(B_2\) chứa khóa 26–50.
- \(B_3\) chứa khóa 51–75.
- Tiếp tục đến \(B_8\) chứa khóa 176–200.

Đặt yêu cầu **Tìm bản ghi có khóa 138** ở phía trên.

Chia hình thành hai hàng:

**Hàng trên — Quét từ đầu**

Lần lượt tô sáng \(B_1,B_2,\ldots,B_6\), sau đó khoanh bản ghi 138 trong \(B_6\).

**Hàng dưới — Có chỉ mục**

Vẽ một khối chỉ mục nhỏ chứa khóa đầu tiên và địa chỉ của từng khối dữ liệu, chẳng hạn \(1\to B_1\), \(26\to B_2\), \(126\to B_6\), \(151\to B_7\).

Tô sáng hai mốc 126 và 151. Vẽ mũi tên từ mục 126 đến \(B_6\), sau đó khoanh khóa 138.

Chú thích:

> 138 nằm giữa hai mốc 126 và 151 nên chỉ cần kiểm tra khối \(B_6\).

Ghi rõ trong ví dụ thu nhỏ rằng toàn bộ chỉ mục nằm trong một khối.

Sinh viên có thể tự kể lại **đọc một khối chỉ mục, tìm địa chỉ, đọc một khối dữ liệu**. Đây cũng là một lời giải minh họa cho ngân sách hai lần đọc ở đề xuất trên.

Cần phân biệt ví dụ thu nhỏ này với bảng `takes` 400 khối. Chưa có đủ dữ kiện để khẳng định chỉ mục của bảng thực tế cũng nằm vừa một khối.

---

## 4. Góp ý cụ thể theo từng trang

### `lec12-s01-01` — Trang mở đầu

**Điểm tốt**

- Tiêu đề rõ chủ đề.
- Câu “Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng” ngắn gọn và dễ nhớ.
- Bố cục thoáng, màu sắc nhất quán.

**Điểm cần cải thiện**

Tiêu đề chiếm phần lớn sự chú ý, trong khi thông điệp quan trọng nhất được trình bày như một dòng mô tả thông thường. Phần giới thiệu học phần và đơn vị đào tạo cũng chiếm khá nhiều diện tích.

Sinh viên chưa có hình dung về “ngoài bộ nhớ”, “khối” và “đọc cả bảng”.

**Đề xuất trình bày**

- Thu nhỏ phần thông tin hành chính và đưa xuống chân trang.
- Giữ tiêu đề chính, bổ sung một câu hỏi nổi bật:

  > Muốn tìm một bản ghi trong 10.000 bản ghi, ta phải đọc bao nhiêu khối?

- Dùng khoảng trống bên phải hoặc phía dưới để minh họa một thiết bị lưu trữ chứa nhiều khối, một vùng RAM nhỏ và mũi tên chuyển từng khối vào RAM.
- Tô nổi bật một bản ghi nằm trong một khối duy nhất.

**Thông điệp sinh viên cần nhớ:** Muốn tìm một bản ghi, hệ thống phải đưa khối chứa nó vào bộ nhớ.

### `lec12-s01-02` — Tiên quyết và quy ước

**Điểm tốt**

Cách đặt dấu ngoặc dưới các số 10.000, 25 và 400 rất hiệu quả. Sinh viên nhìn thấy ngay sự tương ứng giữa dữ liệu cụ thể và ký hiệu toán học. Nên giữ cách trình bày này.

**Điểm cần cải thiện**

Trang đang ghép ba nhóm kiến thức khác nhau:

1. Mô hình lưu trữ và chi phí I/O.
2. Hàm băm và tìm kiếm nhị phân.
3. Quy ước ký hiệu của bảng dữ liệu.

Trong đó, hàng “\(s\) phần tử” đứng độc lập khiến công thức số lần so sánh có vẻ như một kiến thức riêng, dù thực chất thuộc về tìm kiếm nhị phân.

Hai đại lượng \(t_T,t_S\) xuất hiện dưới dạng số nhưng chưa gắn với thao tác vật lý cụ thể.

**Đề xuất trình bày**

Đổi tiêu đề thành **Một bảng dữ liệu được lưu và đọc như thế nào?**

Chia trang thành hai vùng:

- **Bên trái:** Hình 10.000 bản ghi được đóng thành 400 khối. Phóng to một khối, vẽ 25 ô nhỏ bên trong, ghi chú mỗi ô là một bản ghi.
- **Bên phải:** Hình hai thao tác định vị và truyền khối, gắn trực tiếp nhãn 4 ms và 0,1 ms.

Bên dưới giữ nguyên phép tính hiện tại, bổ sung công thức tổng quát khi các khối được lấp đầy tối đa:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Có thể dùng câu hỏi ngắn để giải thích dấu làm tròn lên:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Chuyển phần nhắc lại tìm kiếm nhị phân và hàm băm đến ngay trước khi sử dụng chúng, hoặc giữ dưới dạng hai hình nhỏ có ví dụ cụ thể.

**Trình tự bấm đề xuất**

1. Hiện bảng `takes` gồm 10.000 bản ghi.
2. Gom 25 bản ghi thành một khối.
3. Hiện kết quả 400 khối và ký hiệu tương ứng.
4. Minh họa định vị và truyền khối.
5. Đặt câu hỏi “Đọc hết 400 khối mất bao lâu?”.

### `lec12-s01-03` — Mục tiêu học tập

**Điểm tốt**

Các mục tiêu có động từ hành động cụ thể như tính, tra cứu, chèn, chứng minh và lựa chọn. Mục tiêu cuối về giả thiết làm phương pháp mất hiệu quả thể hiện định hướng học thuật tốt.

**Điểm cần cải thiện**

Sinh viên lần đầu học phải tiếp nhận cùng lúc nhiều thuật ngữ chưa có hình ảnh hoặc ví dụ đi kèm:

- Tra cứu điểm và khoảng.
- B+-Tree và cận chiều cao.
- Băm mở rộng và bất biến.
- Bitmap và danh sách đảo.

Cụm “nêu giả thiết làm nó hỏng” cũng hơi mơ hồ. Sinh viên có thể hiểu là thuật toán trả về kết quả sai, cấu trúc bị hỏng hoặc hiệu năng suy giảm.

**Đề xuất viết lại theo các câu hỏi sinh viên sẽ trả lời được**

1. **Đọc dữ liệu tốn bao lâu?** Tính chi phí quét và tìm kiếm nhị phân theo số lần định vị và truyền khối.
2. **Tìm một khóa hoặc một khoảng khóa bằng cách nào?** Thực hiện tra cứu, chèn trên B+-Tree và giải thích cận chiều cao.
3. **Có thể đi thẳng đến nơi chứa khóa không?** Thực hiện tra cứu, chèn bằng băm tĩnh và băm mở rộng, giải thích bất biến.
4. **Tìm các bản ghi thỏa nhiều điều kiện như thế nào?** Kết hợp bitmap và trộn danh sách đảo.
5. **Nên chọn chỉ mục nào?** So sánh chi phí và chỉ ra điều kiện khiến mỗi phương pháp mất hiệu quả.

Mỗi câu hỏi có thể đi kèm một hình nhỏ. Cây ba tầng, một dãy thùng, hai hàng bit và hai danh sách số đã đủ tạo điểm tựa thị giác.

### `lec12-s01-04` — Nội dung

**Điểm tốt**

Cấu trúc bài học đầy đủ, có tài liệu đọc trước và phân chia các chủ đề rõ ràng.

**Điểm cần cải thiện**

Trang này trùng khá nhiều thông tin với trang mục tiêu học tập. Hai danh sách dài liên tiếp làm chậm quá trình đi đến bài toán trung tâm.

Toàn bộ nội dung chính được tô màu cam với mức nhấn gần như nhau. Sinh viên khó nhận ra quan hệ giữa các phần.

**Đề xuất thay danh sách bằng sơ đồ lộ trình**

Đặt câu hỏi **Làm thế nào giảm chi phí tìm kiếm?** ở trên cùng.

Bên dưới là một ô chung:

> Đếm số lần định vị và truyền khối.

Từ ô này, chia thành ba nhánh:

- **Dữ liệu có thứ tự:** Tìm nhị phân → Chỉ mục có thứ tự → B+-Tree.
- **Tìm theo khóa chính xác:** Hàm băm → Băm tĩnh → Băm mở rộng.
- **Kết hợp điều kiện:** Bitmap → Danh sách đảo.

Các nhánh cùng dẫn đến ô cuối:

> So sánh chi phí và chọn cấu trúc phù hợp.

Đặt phần tổng kết, bài tập và tài liệu đọc trước ở dải cuối trang. Chỉ dùng màu cam để đánh dấu vị trí đang học hoặc câu hỏi trung tâm.

Sơ đồ này giúp sinh viên hiểu lý do tổ chức bài giảng thành các phần, đồng thời có thể tái sử dụng ở đầu mỗi mạch tiếp theo.

### `lec12-s01-05` — Vấn đề trung tâm

**Đây là trang nên trở thành trọng tâm của phần mở đầu.**

**Điểm tốt**

- Bài toán có ngữ cảnh cụ thể và gần gũi với sinh viên.
- Số liệu nhất quán với trang 2.
- Có yêu cầu hiệu năng rõ ràng.
- Câu hỏi cuối mở đường cho chủ đề chỉ mục.

**Điểm cần cải thiện**

- Bài toán xuất hiện sau hai trang liệt kê.
- Khung câu hỏi chứa quá nhiều thông tin trong cùng một lượt đọc.
- Thiếu phép tính từ 400 khối đến 44 ms.
- Chưa giải thích vì sao các khối “liền nhau” là một dữ kiện quan trọng.
- Chưa phân biệt quét đủ bảng với tìm khóa chính có thể dừng sớm.
- Công thức chiếm vị trí nổi bật nhưng thiếu hình ảnh giúp hiểu nguyên nhân.

**Đề xuất tổ chức thành năm lượt bấm**

1. Hiện bảng `takes` với 10.000 bản ghi, 400 khối liền nhau và yêu cầu 100 lượt tìm mỗi giây.
2. Hiện hình quét 400 khối, mời sinh viên dự đoán thời gian.
3. Hiện dòng thời gian định vị 4 ms và truyền 40 ms, kết luận 44 ms.
4. Hiện tổng thời gian 4.400 ms và một thanh ngân sách 1.000 ms để so sánh.
5. Hiện ngân sách 10 ms mỗi lượt và câu hỏi tìm kiếm bằng hai lần đọc khối.

Có thể thêm một câu hỏi dành cho lớp:

> Nếu trung bình chỉ phải quét nửa bảng vì tìm thấy khóa sớm, hệ thống đã đủ nhanh chưa?

Với giả thiết trung bình đọc 200 khối liên tiếp, sinh viên có thể tự tính:

\[
4+200\times0{,}1=24\ \text{ms}.
\]

Kết quả vẫn vượt ngân sách 10 ms. Câu hỏi này giúp củng cố nhu cầu sử dụng chỉ mục, đồng thời cho thấy kết luận phụ thuộc vào giả thiết nào.

---

## 5. Minh họa tối thiểu để sinh viên phân biệt các thuật toán

**Trang liên quan:** `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.

Không cần đưa toàn bộ thuật toán vào phần mở đầu. Có thể dùng các hình thu nhỏ, mỗi hình truyền đạt một thao tác đặc trưng. Chúng có thể lần lượt xuất hiện trên trang mục tiêu hoặc sơ đồ lộ trình.

### 5.1. Tìm kiếm nhị phân — Loại bỏ một nửa

Vẽ tám khối dữ liệu đã sắp xếp như ví dụ khóa 138 ở trên.

- Bước đầu, tô sáng \(B_4\), chứa khóa 76–100.
- Vì 138 lớn hơn 100, làm mờ bốn khối đầu.
- Tiếp theo tô sáng \(B_6\), chứa khóa 126–150.
- Khoanh khóa 138.

Sinh viên nhìn thấy ngay việc giảm phạm vi tìm kiếm và vai trò của thứ tự dữ liệu.

Để liên kết với công thức trên `lec12-s01-02`, có thể minh họa riêng trường hợp xấu nhất trên tám phần tử với dãy kích thước phạm vi \(8\to4\to2\to1\), tương ứng tối đa bốn lần so sánh.

### 5.2. B+-Tree — Đi theo các mốc phân chia

Vẽ một cây nhỏ có:

- Nút gốc chứa hai mốc 76 và 151.
- Ba nút lá tương ứng với ba miền khóa.
- Các nút lá nối với nhau bằng mũi tên ngang.

Với khóa 138, tô sáng đường từ gốc xuống lá giữa. Với truy vấn tìm khóa từ 138 đến 160, tô thêm mũi tên sang lá bên phải.

Chú thích:

> Tìm một khóa bằng cách đi xuống cây. Tìm một khoảng bằng cách đi tiếp qua các lá.

Hình này đồng thời tạo động cơ cho việc học cận chiều cao cây.

### 5.3. Băm — Tính địa chỉ thùng

Vẽ bốn thùng đánh số từ 0 đến 3. Đưa khóa 138 vào một hộp ghi “Lấy phần dư khi chia cho 4”, rồi vẽ mũi tên đến thùng 2.

Đưa thêm khóa 142 vào cùng thùng và đặt câu hỏi:

> Nếu thùng 2 đã đầy thì sao?

Hình minh họa được cả lý do băm có thể tra cứu nhanh và vấn đề dẫn đến băm mở rộng.

### 5.4. Bitmap — Kết hợp các hàng bit

Dùng sáu bản ghi đăng ký học, đánh số từ 1 đến 6. Mỗi cột trong hình tương ứng một bản ghi.

```text
Mã bản ghi       1  2  3  4  5  6

Môn CSDL         1  0  1  1  0  0
Học kỳ 1         0  1  1  1  0  1
                 ─────────────────
Thỏa cả hai      0  0  1  1  0  0
```

Tô nổi bật cột 3 và 4. Ghi chú rằng bit 1 biểu thị bản ghi thỏa điều kiện.

Sinh viên có thể tự kể lại cách xét từng cột và giữ những bản ghi thỏa cả hai điều kiện.

### 5.5. Chỉ mục đảo — Tìm phần tử chung của các danh sách

Giữ nguyên sáu bản ghi của ví dụ bitmap.

- Danh sách bản ghi học môn CSDL gồm `[1, 3, 4]`.
- Danh sách bản ghi thuộc học kỳ 1 gồm `[2, 3, 4, 6]`.

Vẽ hai con trỏ chạy trên hai danh sách đã sắp xếp. Khi hai số khác nhau, dịch con trỏ đang trỏ vào số nhỏ hơn. Khi hai số bằng nhau, giữ số đó rồi dịch cả hai con trỏ.

Kết quả là `[3, 4]`.

Đặt hình này cạnh bitmap để sinh viên thấy cùng một truy vấn có thể được giải bằng hai cách biểu diễn dữ liệu khác nhau.

---

## 6. Đề xuất sắp xếp lại toàn bộ mạch trong năm trang

Có thể giữ nguyên số lượng trang và phần lớn nội dung hiện có.

### Trang 1 — Đặt vấn đề

*Nguồn từ `lec12-s01-01` và `lec12-s01-05`.*

**Tiêu đề:** Tìm một bản ghi trong 10.000 bản ghi

Giới thiệu bảng đăng ký học, yêu cầu 100 lượt tìm mỗi giây và hình dữ liệu nằm ngoài RAM.

Kết trang bằng câu hỏi “Đọc cả bảng có kịp không?”.

### Trang 2 — Hiểu đơn vị chi phí

*Nguồn từ `lec12-s01-02`.*

**Tiêu đề:** Một lần đọc dữ liệu tốn bao lâu?

Minh họa 10.000 bản ghi, 25 bản ghi mỗi khối, 400 khối. Giải thích hai thao tác định vị và truyền khối.

### Trang 3 — Thử cách đơn giản

*Nguồn từ `lec12-s01-05`.*

**Tiêu đề:** Quét cả bảng có đáp ứng được 100 lượt tìm mỗi giây?

Cho sinh viên tính 44 ms, so sánh với ngân sách 10 ms, rồi xác định mục tiêu hai lần đọc khối rời rạc trong mô hình đang xét.

### Trang 4 — Khám phá ý tưởng chỉ mục

*Nguồn từ thông điệp của `lec12-s01-01` và phần kiến thức của `lec12-s01-02`.*

**Tiêu đề:** Làm sao biết cần đọc khối nào?

Minh họa cùng một truy vấn tìm khóa 138 bằng ba cách:

- Quét từ đầu.
- Tìm nhị phân trên các khối đã sắp xếp.
- Tra một khối chỉ mục rồi đọc khối dữ liệu.

Đặt câu hỏi tiếp nối “Nếu bản thân chỉ mục cũng quá lớn để chứa trong một khối thì sao?”.

Đây là bước chuyển tự nhiên sang chỉ mục nhiều mức và B+-Tree.

### Trang 5 — Bản đồ bài học

*Gộp `lec12-s01-03` và `lec12-s01-04`.*

**Tiêu đề:** Chọn cách tìm kiếm theo loại truy vấn

Dùng sơ đồ các nhánh chỉ mục, mỗi nhánh có một hình minh họa và một câu hỏi đặc trưng. Giữ các mục tiêu chứng minh, phân tích chi phí và tài liệu đọc trước ở mức ngắn gọn.

Sau năm trang, sinh viên có thể kể lại:

> Bảng có 400 khối. Quét hết mất 44 ms nhưng mỗi lượt tìm chỉ có ngân sách trung bình 10 ms. Ta cần một cấu trúc giúp xác định nơi chứa bản ghi mà không phải đọc quá nhiều khối. Các phần tiếp theo sẽ nghiên cứu cách tổ chức, tìm kiếm, cập nhật và so sánh những cấu trúc đó.

Đây là kết quả học tập phù hợp với một mạch mở đầu.

## 7. Thứ tự ưu tiên khi chỉnh sửa

1. **Ưu tiên cao nhất — `lec12-s01-02`, `lec12-s01-05`.** Bổ sung phép tính 44 ms, hình dòng thời gian và các giả thiết của mô hình I/O.
2. **Ưu tiên cao — `lec12-s01-01`, `lec12-s01-05`.** Đưa bài toán 100 lượt tìm mỗi giây lên đầu và minh họa một chỉ mục thực sự hoạt động.
3. **Ưu tiên cao — `lec12-s01-05`.** Chuyển yêu cầu hiệu năng thành ngân sách 10 ms mỗi lượt để sinh viên có tiêu chuẩn đánh giá thuật toán.
4. **Ưu tiên tiếp theo — `lec12-s01-03`, `lec12-s01-04`.** Gộp hai danh sách thành sơ đồ lộ trình gắn với loại truy vấn và hình minh họa.
5. **Hoàn thiện — `lec12-s01-02`, `lec12-s01-03`.** Gắn công thức với thao tác, đưa kiến thức tiên quyết đến gần nơi sử dụng và làm rõ điều kiện áp dụng của từng phương pháp.

## 8. Chấm điểm

Điểm đánh giá **bản hiện tại** trong phạm vi năm trang mở đầu. Các thuật toán mới được giới thiệu tên nên chưa cần có đầy đủ chứng minh và chi tiết cài đặt. Tuy nhiên, việc thiếu minh họa cơ chế chỉ mục, thiếu bước suy ra 44 ms và thiếu liên kết giữa các phương pháp làm hạn chế đáng kể khả năng tự học từ mặt trang.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 4,0 |
| Mạch dẫn dắt | 5,5 |
| Trực quan hóa | 4,0 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 6,0 |
| Từ lý thuyết đến thuật toán | 4,5 |

# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `16fcc8b` cộng thay đổi chưa commit; 5 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-20-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 5,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét sau chỉnh sửa — Bài 12, mạch 1
## Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

*Báo cáo dựa trên năm ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến. Trong `mach.md`, cả năm trang đều chưa có lượt bấm riêng được ghi nhận.*

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Khi dữ liệu nằm ngoài bộ nhớ, việc đọc cả bảng để tìm một bản ghi có thể mất quá nhiều thời gian. Chẳng hạn, bảng đăng ký học cần phục vụ 100 lượt tìm mỗi giây, tức là trung bình chỉ có 10 ms cho mỗi lượt, trong khi quét cả bảng mất 44 ms. Em sẽ học cách tính chi phí đọc dữ liệu, tìm hiểu những cấu trúc chỉ mục giúp giảm số khối phải đọc, rồi lựa chọn cấu trúc phù hợp với từng loại truy vấn.

## 1.2. Các phương pháp và thuật toán

### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-05`

**Ý tưởng.** Đọc lần lượt tất cả các khối của bảng để tìm bản ghi cần thiết.

Em hình dung cách thực hiện như sau.

1. Định vị đến đầu bảng.
2. Đọc lần lượt 400 khối nằm liền nhau.
3. Kiểm tra các bản ghi trong những khối đã đọc.
4. Lặp lại công việc này khi có lượt tìm mới.

Đọc hết bảng thì em không bỏ sót nơi có thể chứa bản ghi. Đây là phương pháp đầu tiên để đánh giá các phương pháp tìm kiếm khác.

Nhược điểm là mỗi lượt tìm đều phải đọc rất nhiều dữ liệu.

Đang tìm bản ghi nào, vì sao phải đọc đủ 400 khối, trường hợp nào được dừng sớm và vì sao chỉ cần định vị một lần thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

**Ý tưởng.** Tận dụng thứ tự của dữ liệu để loại bỏ một nửa phạm vi tìm kiếm sau mỗi lần so sánh.

Em hình dung cách thực hiện như sau.

1. Bắt đầu với một dãy đã sắp xếp.
2. So sánh giá trị cần tìm với phần tử ở giữa.
3. Bỏ đi một nửa dãy.
4. Tiếp tục trên phần còn lại.
5. Trong ví dụ tám phần tử, phạm vi cần xét lần lượt còn tám, bốn, hai và một phần tử. Đến phần tử cuối cùng vẫn cần so sánh.

So với quét, cách này giúp em bỏ qua nhiều phần tử mà không phải kiểm tra lần lượt từng phần tử.

Em đã hiểu hơn vì sao tám phần tử có thể cần tới bốn lần so sánh.

Tuy nhiên, quy tắc chọn nửa cần giữ, cách xử lý khi tìm thấy hoặc không tìm thấy, cách áp dụng trên các khối dữ liệu và số lần định vị tương ứng thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

**Ý tưởng.** Sử dụng một cấu trúc cho biết cần đọc khối nào để tìm bản ghi.

Em hình dung cách thực hiện như sau.

1. Tra cứu thông tin về bản ghi cần tìm trong chỉ mục.
2. Xác định khối cần đọc.
3. Đọc khối ấy để tìm bản ghi.

Cách này giúp tránh phải đọc cả bảng. Em có thông tin hướng dẫn đến nơi cần tìm.

Chỉ mục lưu thông tin gì, cách tìm địa chỉ khối từ một khóa cụ thể, bản thân việc đọc chỉ mục tốn bao nhiêu thời gian và cách này khác tìm nhị phân trực tiếp trên bảng ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-05`).

### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết B+-Tree thuộc phần chỉ mục có thứ tự, hỗ trợ tra cứu điểm, tra cứu khoảng và chèn dữ liệu. Chiều cao của cây là một đại lượng cần nghiên cứu.

Ý tưởng tổ chức cây, cách chọn đường đi, cách tìm một khoảng khóa, cách chèn, lý do chiều cao ảnh hưởng đến chi phí tìm kiếm và sự khác biệt với tìm nhị phân thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Hàm băm, băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

**Ý tưởng.** Dùng hàm băm để xác định thùng tương ứng với một khóa.

Em hình dung cách thực hiện như sau.

1. Lấy khóa cần tìm.
2. Đưa khóa qua hàm băm.
3. Đi đến thùng mà hàm băm chỉ ra.

Em hiểu rằng việc xác định thùng giúp thu hẹp nơi cần tìm. Tìm nhị phân dựa vào thứ tự và so sánh, còn băm sử dụng một hàm để xác định đích đến.

Cách tìm tiếp trong thùng, cách xử lý nhiều khóa cùng vào một thùng, cách chèn khi thùng đầy, sự khác biệt giữa băm tĩnh và băm mở rộng cũng như bất biến cần chứng minh thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`).

### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết có thể sử dụng các phép toán bitmap để trả lời truy vấn và tính chi phí thực hiện.

Một bit biểu diễn điều gì, cách kết hợp các bitmap, vì sao kết quả cho biết những bản ghi cần tìm và phương pháp này khác băm ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Chỉ mục đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết phương pháp này sử dụng các danh sách và có thao tác trộn danh sách để trả lời truy vấn.

Mỗi danh sách chứa gì, cách trộn từng bước, vì sao kết quả trộn trả lời được truy vấn và sự khác biệt với bitmap thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Phép chọn — `lec12-s01-04`

Em biết phép chọn sẽ được học cùng mô hình chi phí I/O.

Phép chọn nhận dữ liệu gì, trả về kết quả gì và có quan hệ thế nào với các cách tìm kiếm vừa nêu thì **không rút ra được từ trang chiếu** (`lec12-s01-04`).

## 1.3. Các công thức chính

### Hàm băm \(h(v)\) — `lec12-s01-02`

- \(v\) là khóa đang xét.
- \(h\) là hàm băm.
- \(h(v)\) cho biết thùng tương ứng với khóa đó.

Em sử dụng kết quả để biết cần tìm ở thùng nào.

Cách tính một giá trị băm cụ thể và quan hệ giữa một thùng với các khối dữ liệu thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Số lần so sánh tối đa khi tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2s\rfloor+1
\]

- \(s\) là số phần tử đã được sắp xếp.
- Logarit cơ số hai gắn với việc liên tục chia đôi phạm vi tìm kiếm.
- Dấu ngoặc lấy phần nguyên dưới thể hiện việc làm tròn xuống.
- Cộng thêm một để tính cả lần so sánh cuối cùng.

Ví dụ trên trang cho em thấy:

\[
s=8\colon\quad
\underset{1}{8}\to
\underset{2}{4}\to
\underset{3}{2}\to
\underset{4}{1}
\]

Em hiểu rằng sau ba lần thu hẹp phạm vi từ tám phần tử xuống một phần tử vẫn còn một phần tử cần kiểm tra. Vì vậy có thể cần tới bốn lần so sánh.

\[
\lfloor\log_2 8\rfloor+1=4.
\]

Em dùng kết quả để dự tính số lần so sánh tối đa.

Em chưa biết một ví dụ cụ thể nào khiến thuật toán phải thực hiện đủ bốn lần so sánh. Vì sao công thức đúng với số phần tử bất kỳ và một lần so sánh có tương ứng với một lần đọc khối hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\ \text{ms},\qquad t_S=4\ \text{ms}
\]

- \(t_T\) là thời gian truyền một khối.
- \(t_S\) là thời gian của một lần định vị.

Em nhận thấy một lần định vị mất thời gian bằng truyền 40 khối. Hai số này được sử dụng ở trang cuối để tính thời gian quét và số khối có thể đọc.

Định vị là thao tác gì, truyền dữ liệu từ đâu đến đâu, khi nào phải định vị lại thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

### Số khối của bảng `takes` — `lec12-s01-02`

\[
\underbrace{10\,000}_{n_r}/
\underbrace{25}_{f_r}
=\underbrace{400}_{b_r}
\]

- \(n_r\) là tổng số bản ghi trong bảng.
- \(f_r\) là số bản ghi trong một khối.
- \(b_r\) là số khối chứa bảng.

Em lấy 10.000 bản ghi chia cho 25 bản ghi mỗi khối, được 400 khối. Nếu quét toàn bộ bảng, em biết mình cần truyền 400 khối.

Đây là công thức em có thể kể lại đầy đủ nhất.

### Thời gian quét một lần — `lec12-s01-05`

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}
\]

- 400 là số khối cần truyền.
- 0,1 ms là thời gian truyền mỗi khối.
- Tổng thời gian truyền là 40 ms.
- 1 là số lần định vị.
- 4 ms là thời gian mỗi lần định vị.

Cộng hai khoản thời gian được 44 ms cho một lượt quét toàn bộ bảng.

Em thấy bảng có 400 khối liền nhau và công thức tính một lần định vị. Em đoán hai điều này có liên quan.

Quy tắc giải thích vì sao đọc liên tiếp chỉ cần định vị một lần thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

### Thời gian phục vụ 100 lượt tìm — `lec12-s01-05`

\[
100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}
\]

- 100 là số lượt tìm cần phục vụ mỗi giây.
- 44 ms là thời gian quét bảng một lần.
- 4.400 ms là tổng thời gian của 100 lần quét.
- 1.000 ms là thời gian có trong một giây.

Em kết luận rằng nếu mỗi lượt tìm đều quét hết bảng và cộng thời gian các lượt lại thì không đáp ứng được yêu cầu.

Vì sao được cộng trực tiếp thời gian của 100 lượt, các lượt có thể thực hiện đồng thời hay không và dữ liệu có được giữ lại trong bộ nhớ sau lần đọc đầu tiên hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### Thời gian có thể dành cho mỗi lượt tìm — `lec12-s01-05`

\[
1\,000/100=10\ \text{ms}
\]

Em lấy thời gian có trong một giây chia cho 100 lượt cần phục vụ. Như vậy trung bình mỗi lượt có 10 ms.

Em sử dụng con số này để so sánh với 44 ms của phương pháp quét bảng và đánh giá các phương pháp tìm kiếm tiếp theo.

### Số lần đọc có thể thực hiện — `lec12-s01-05`

\[
10/(4+0{,}1)\approx2{,}4
\]

Em hiểu từng con số như sau.

- 10 ms là thời gian trung bình có thể dành cho một lượt tìm.
- 4 ms là thời gian định vị.
- 0,1 ms là thời gian truyền một khối.
- Cộng hai khoản được 4,1 ms.
- Lấy 10 ms chia cho 4,1 ms được khoảng 2,4.

Em đoán rằng nếu mỗi lần đọc đều phải định vị rồi truyền một khối thì trong 10 ms em thực hiện được hai lần đọc trọn vẹn.

Nhưng đến đây em có một thắc mắc.

> Khi đọc 400 khối, em chỉ cộng một lần định vị. Tại sao bây giờ mỗi khối lại phải cộng thêm một lần định vị?

Con số 2,4 đang đo số khối, số lần đọc rời rạc hay một đại lượng trung bình, tại sao có thể xuất hiện phần lẻ, và trường hợp đọc ba khối liền nhau có đáp ứng yêu cầu hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

---

# 2. Đánh giá việc tiếp thu nhận xét lần trước

**Bản chỉnh sửa lần này có hai tiến bộ cụ thể.** Ví dụ tìm nhị phân đã giải thích được phần nào số cộng một trong công thức. Phép tính cuối trang đã bắt đầu chuyển ngân sách thời gian thành giới hạn số lần đọc.

Tuy nhiên, cả hai thay đổi đều chủ yếu bổ sung cách biểu diễn bằng số. Những đề xuất liên quan đến hình dung thao tác, tổ chức mạch bài và minh họa hoạt động thực tế của chỉ mục vẫn chưa được thực hiện đầy đủ.

## 2.1. Minh họa tám phần tử trong tìm nhị phân — Đã thực hiện khá tốt

**Trang `lec12-s01-02`.**

Nhận xét lần trước đề xuất bổ sung dãy phạm vi còn phải xét từ tám xuống một và đánh số các lần so sánh.

Bản hiện tại đã thực hiện đúng đề xuất này:

\[
s=8\colon\quad
\underset{1}{8}\to
\underset{2}{4}\to
\underset{3}{2}\to
\underset{4}{1},
\qquad \lfloor\log_2 8\rfloor+1=4.
\]

Đây là một chỉnh sửa có giá trị sư phạm.

- Sinh viên nhìn thấy quá trình thu hẹp phạm vi.
- Số lần chia đôi và số lần so sánh đã được phân biệt.
- Số cộng một có thể được giải thích bằng lần kiểm tra phần tử cuối cùng.
- Ví dụ số và công thức tổng quát nằm cạnh nhau.

Điểm còn thiếu là tám phần tử vẫn được biểu diễn bằng số lượng. Sinh viên chưa nhìn thấy phần tử nào được so sánh, phần nào bị loại và căn cứ để loại phần đó.

**Mức hoàn thành:** Tốt về minh họa cách đếm, một phần về trực quan thuật toán.

## 2.2. Khai thác ngân sách 10 ms — Đã thực hiện một phần

**Trang `lec12-s01-05`.**

Bản được nhận xét lần trước kết thúc phần tính toán ở:

\[
1\,000/100=10\ \text{ms}.
\]

Bản hiện tại đã bổ sung:

\[
10/(4+0{,}1)\approx2{,}4.
\]

Điểm tiến bộ là sinh viên bắt đầu thấy được quan hệ giữa yêu cầu hiệu năng và số lần đọc dữ liệu.

Chuỗi suy luận đã đi xa hơn một bước:

> Phải phục vụ 100 lượt mỗi giây → mỗi lượt có trung bình 10 ms → một lần định vị và truyền mất 4,1 ms → chỉ có thể thực hiện một số rất ít lần đọc như vậy.

Tuy nhiên, đề xuất lần trước còn bao gồm ba nội dung chưa xuất hiện.

- Phân biệt đọc các khối liền nhau với đọc các khối rời rạc.
- So sánh trực tiếp hai và ba lần đọc với ngân sách 10 ms.
- Dùng kết quả để dẫn đến một lần tra chỉ mục và một lần đọc dữ liệu.

Đặc biệt, phép tính mới đưa vào một giả thiết ngầm mà sinh viên rất dễ bỏ qua. Mỗi khối đang được tính như một lần đọc cần định vị riêng.

**Mức hoàn thành:** Đúng hướng, nhưng chưa đủ để sinh viên sử dụng kết quả một cách chính xác.

## 2.3. Minh họa định vị và truyền khối — Chưa có tiến bộ đáng kể

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Những điểm tốt từ vòng trước vẫn được giữ nguyên.

- Màu cam biểu diễn thời gian truyền.
- Màu xanh biểu diễn thời gian định vị.
- Hệ số một lần định vị được viết rõ.
- Các ký hiệu gắn trực tiếp với số liệu của ví dụ.

Các hình đã được đề xuất vẫn chưa xuất hiện.

- Một khối dữ liệu được chuyển từ thiết bị lưu trữ vào RAM.
- Dãy 400 khối liên tiếp.
- Mũi tên định vị đến khối đầu tiên.
- Mũi tên đọc liên tiếp các khối.
- Thanh thời gian phân biệt hai khoản chi phí.

Phép tính 2,4 vừa bổ sung càng làm cho việc giải thích cơ chế định vị trở nên cần thiết.

**Mức hoàn thành:** Vẫn ở mức phân biệt bằng màu sắc.

## 2.4. Làm rõ giả thiết của bài toán — Chưa thực hiện đầy đủ

**Trang `lec12-s01-05`.**

Trang đã nêu hai điều kiện quan trọng là bảng gồm 400 khối liền nhau và lượt nào cũng quét hết.

Những giả thiết còn thiếu gồm:

- Một thiết bị phục vụ lần lượt các yêu cầu.
- Mỗi lượt tìm phải đọc lại dữ liệu từ thiết bị lưu trữ.
- Chi phí đang tính chỉ bao gồm I/O.
- Đọc tiếp các khối liền nhau không cần định vị lại.
- Trong phép tính cuối, mỗi khối được đọc ở một vị trí cần định vị riêng.

Giả thiết cuối đặc biệt quan trọng vì nó quyết định cách hiểu con số 2,4.

## 2.5. Đưa vấn đề trung tâm lên đầu — Chưa thực hiện

**Trang `lec12-s01-01` đến `lec12-s01-05`.**

Trình tự vẫn giữ nguyên:

> Giới thiệu → Tiên quyết → Mục tiêu → Nội dung → Vấn đề trung tâm.

Ở `lec12-s01-02`, sinh viên đã gặp 10.000 bản ghi, 25 bản ghi mỗi khối, 400 khối, 0,1 ms và 4 ms. Sau đó phải đi qua hai trang danh sách mới biết cần sử dụng những số liệu này để làm gì.

Việc bổ sung ví dụ tìm nhị phân khiến trang tiên quyết chứa thêm một nội dung cần xử lý trước khi động cơ học tập được xác lập.

## 2.6. Minh họa một lần tra chỉ mục hoàn chỉnh — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-05`.**

Câu giới thiệu công dụng của chỉ mục vẫn ngắn gọn, dễ hiểu.

Tuy nhiên, sau năm trang, sinh viên chưa nhìn thấy:

- Một mục chỉ mục gồm khóa và địa chỉ khối.
- Một khóa cụ thể cần tìm.
- Cách lựa chọn mục chỉ mục thích hợp.
- Đường đi từ chỉ mục đến khối dữ liệu.
- Chi phí đọc bản thân chỉ mục.

Đây tiếp tục là khoảng trống lớn nhất của mạch mở đầu.

## 2.7. Gộp mục tiêu và nội dung thành sơ đồ bài học — Chưa thực hiện

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Hai danh sách vẫn tồn tại riêng biệt với nhiều nội dung lặp lại.

Các thuật ngữ B+-Tree, băm mở rộng, bitmap và danh sách đảo xuất hiện liên tiếp nhưng chưa có hình ảnh đặc trưng giúp sinh viên phân biệt chúng.

Cụm “nêu giả thiết làm nó hỏng” vẫn được giữ nguyên, chưa phân biệt trường hợp thuật toán trả lời sai với trường hợp phương pháp vẫn đúng nhưng trở nên chậm.

## 2.8. Tổ chức lượt bấm để sinh viên dự đoán — Chưa thực hiện

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Theo `mach.md`, chưa có lượt bấm riêng cho quá trình tìm nhị phân, dữ kiện bài toán, phép tính và kết luận.

Ở `lec12-s01-05`, cả bốn dòng công thức cùng xuất hiện trong một khung. Sinh viên có thể đọc ngay kết quả trước khi tự xác định số lần truyền, số lần định vị hay số lần đọc phù hợp.

---

# 3. Những vấn đề cần sửa trước hết

## 3.1. Giải quyết thắc mắc lớn nhất do phép tính 2,4 tạo ra

**Trang `lec12-s01-02`, `lec12-s01-05` — ưu tiên cao nhất.**

Hai công thức đang cùng xuất hiện trên một trang:

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}
\]

\[
10/(4+0{,}1)\approx2{,}4.
\]

Một sinh viên chú ý đến hệ số rất có thể đặt câu hỏi:

> Nếu một lần đọc khối mất 4,1 ms thì tại sao đọc 400 khối chỉ mất 44 ms? Nếu chỉ định vị một lần thì tại sao 10 ms lại chỉ đủ đọc khoảng hai khối?

Đây là một câu hỏi tốt. Nó chạm đúng nội dung cốt lõi của mô hình chi phí I/O.

### Cần bổ sung một quy tắc bằng lời

**Trang `lec12-s01-02`.**

> Trong mô hình này, mỗi lần chuyển đến một vị trí đọc mới mất 4 ms. Sau khi định vị, truyền mỗi khối liên tiếp mất thêm 0,1 ms.

Sau đó giới thiệu công thức chung:

\[
T_{\mathrm{I/O}}
=
\underbrace{N_S t_S}_{\text{định vị}}
+
\underbrace{N_T t_T}_{\text{truyền khối}}.
\]

Trong đó:

- \(N_S\) là số lần định vị.
- \(N_T\) là số khối được truyền.

Nên đặt khoản định vị trước khoản truyền để thứ tự trong công thức trùng với thứ tự thao tác trên hình.

### Hình đề xuất — Cùng đọc ba khối, mất bao lâu?

**Trang `lec12-s01-05`.**

Vẽ hai dãy khối nằm song song, cùng sử dụng màu xanh và màu cam hiện tại.

**Dãy trên — Ba khối liên tiếp.**

- Vẽ các khối \(B_{17}, B_{18}, B_{19}\) nằm cạnh nhau.
- Một mũi tên xanh đi đến \(B_{17}\), ghi “Định vị 4 ms”.
- Một mũi tên cam đi qua cả ba khối, ghi “Truyền 3 khối”.
- Bên dưới là kết quả:

\[
1\cdot4+3\cdot0{,}1=4{,}3\ \text{ms}.
\]

**Dãy dưới — Ba khối rời rạc.**

- Vẽ ba khối \(B_{17}, B_{153}, B_{389}\), có khoảng cách rõ ràng giữa chúng.
- Mỗi khối có một mũi tên xanh định vị riêng.
- Sau mỗi mũi tên xanh là một đoạn cam truyền khối.
- Bên dưới là kết quả:

\[
3\cdot4+3\cdot0{,}1=12{,}3\ \text{ms}.
\]

Đặt hai kết quả cạnh mốc 10 ms.

Sinh viên có thể tự rút ra kết luận quan trọng:

> Cùng đọc ba khối, một cách mất 4,3 ms, cách kia mất 12,3 ms. Muốn đánh giá một phương pháp tìm kiếm, em phải đếm cả số khối được truyền và số lần định vị.

Đây là trực giác cần hình thành trước khi học sâu về cấu trúc chỉ mục.

## 3.2. Biến kết quả 2,4 thành một quyết định cụ thể

**Trang `lec12-s01-05` — ưu tiên rất cao.**

Phép tính hiện tại đúng về số học trong trường hợp mỗi lần đọc một khối đều cần định vị riêng.

Tuy nhiên, kết quả 2,4 còn ba vấn đề.

1. Chưa có đơn vị hoặc chú thích.
2. Sinh viên chưa biết phải xử lý phần lẻ thế nào.
3. Chưa thấy trường hợp nào đạt hoặc vượt ngân sách.

Nên giữ phép tính nếu muốn giải thích cách tìm giới hạn, sau đó bổ sung hai phép thử trực tiếp.

\[
\begin{aligned}
2(4+0{,}1)&=8{,}2\ \text{ms}<10\ \text{ms},\\
3(4+0{,}1)&=12{,}3\ \text{ms}>10\ \text{ms}.
\end{aligned}
\]

Kết luận bằng lời:

> Nếu mỗi khối cần một lần định vị riêng, trong 10 ms ta đọc được tối đa hai khối trọn vẹn.

Cần phân biệt giới hạn này với ngân sách trung bình của nhiều truy vấn. Một số lượt có thể đọc ba khối nếu những lượt khác đủ nhanh để bù lại.

### Hình đề xuất — Phương án nào nằm trong ngân sách?

Vẽ bốn thanh thời gian ngang cùng tỷ lệ, với một đường thẳng đứng tại 10 ms.

- **Quét 400 khối liên tiếp:** 44 ms.
- **Đọc 3 khối rời rạc:** 12,3 ms.
- **Đọc 2 khối rời rạc:** 8,2 ms.
- **Đọc 3 khối liên tiếp:** 4,3 ms.

Mỗi thanh gồm các đoạn xanh biểu diễn định vị và các đoạn cam biểu diễn truyền.

Hai trường hợp đọc ba khối nên được đặt gần nhau để sinh viên nhận ra ảnh hưởng của cách bố trí dữ liệu.

Có thể bổ sung một câu hỏi thảo luận trên lớp:

> Nếu các khối đều liên tiếp thì trong 10 ms có thể đọc được bao nhiêu khối?

Trong mô hình đang xét:

\[
4+0{,}1k\le10
\quad\Longrightarrow\quad k\le60.
\]

**Hai khối rời rạc hoặc 60 khối liên tiếp** là một kết quả rất đáng nhớ. Nó cho sinh viên thấy vì sao việc bố trí dữ liệu có thể ảnh hưởng mạnh đến lựa chọn thuật toán.

## 3.3. Cho sinh viên nhìn thấy dữ liệu ngoài bộ nhớ

**Trang `lec12-s01-01`, `lec12-s01-02` — ưu tiên rất cao.**

Tên bài nhấn mạnh dữ liệu ngoài bộ nhớ. Tuy nhiên, cả năm trang chưa có hình phân biệt dữ liệu đang nằm trên thiết bị lưu trữ với dữ liệu đã được đưa vào RAM.

Sinh viên có thể biết tìm kiếm nhị phân trên mảng nhưng chưa hiểu vì sao bài này chuyển sang đếm khối.

### Hình đề xuất cho `lec12-s01-02`

Vẽ ba thành phần từ trái sang phải.

1. **Thiết bị lưu trữ** chứa bảng `takes`, biểu diễn bằng một dãy khối từ \(B_1\) đến \(B_{400}\).
2. **Đường truyền** nối thiết bị lưu trữ với RAM.
3. **RAM** chứa một khối vừa đọc, phóng to thành 25 ô nhỏ đại diện cho 25 bản ghi.

Tô nổi bật một bản ghi cần tìm trong số 25 bản ghi.

Dùng hai chú thích:

- Mũi tên xanh đi đến khối cần đọc, ghi “Định vị — 4 ms”.
- Mũi tên cam đưa cả khối vào RAM, ghi “Truyền một khối — 0,1 ms”.

Đặt dưới hình một câu:

> Muốn kiểm tra một bản ghi chưa có trong RAM, hệ thống phải đọc khối chứa bản ghi ấy.

Dưới dãy 400 khối, giữ nguyên công thức với các dấu ngoặc chú thích \(n_r,f_r,b_r\).

Khi đó, sinh viên có thể nhìn vào hình và trả lời ba câu hỏi nền tảng.

- Vì sao tìm một bản ghi lại phải đọc cả khối?
- Vì sao một lần định vị có thể đắt hơn nhiều lần truyền?
- Vì sao số lần so sánh chưa đủ để đánh giá thời gian tìm kiếm?

## 3.4. Cho sinh viên thực hiện một lần tra chỉ mục hoàn chỉnh

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05` — ưu tiên rất cao.**

Đây vẫn là đề xuất quan trọng nhất liên quan đến tên bài giảng.

Hiện tại sinh viên được biết chỉ mục giúp xác định khối cần đọc, nhưng chưa có cơ hội tự xác định một khối bằng chỉ mục.

Nên dành một trang cho thao tác này bằng cách gộp mục tiêu và nội dung.

### Hình đề xuất — Tìm đăng ký có khóa 268

Sử dụng ví dụ thu nhỏ gồm tám khối dữ liệu đã sắp xếp theo khóa. Mỗi khối chứa 25 bản ghi. Các khóa không nhất thiết liên tiếp.

Vẽ tám hình chữ nhật đặt cạnh nhau, ghi khóa nhỏ nhất của từng khối.

```text
Khối       B₁    B₂    B₃    B₄    B₅    B₆    B₇    B₈
Khóa đầu    5    36    70   102   140   172   208   250
```

Trong khối \(B_8\), vẽ một số bản ghi có khóa 250, 253, 261, 268, 275 và những bản ghi khác. Tô nổi bật khóa 268 sau khi sinh viên đã chọn khối.

Ban đầu che nội dung các khối và đặt câu hỏi:

> Làm thế nào biết đăng ký có khóa 268 nằm ở khối nào?

### Cách 1 — Quét từ đầu

Tô sáng lần lượt các khối từ \(B_1\) đến \(B_8\).

Chú thích:

> Phải đọc tám khối dữ liệu mới gặp khóa 268.

### Cách 2 — Tìm nhị phân trên các khối đã sắp xếp

Quy ước chọn khối giữa bên trái khi còn số chẵn khối và kiểm tra miền khóa của khối được đọc.

1. Đọc \(B_4\), thấy mọi khóa đều nhỏ hơn 268. Loại bốn khối đầu.
2. Đọc \(B_6\), tiếp tục loại \(B_5,B_6\).
3. Đọc \(B_7\), loại \(B_7\).
4. Đọc \(B_8\), tìm thấy khóa 268.

Làm mờ những khối bị loại sau từng bước.

Bên dưới hình giữ lại dãy vừa bổ sung ở `lec12-s01-02`:

\[
\underset{1}{8}\to
\underset{2}{4}\to
\underset{3}{2}\to
\underset{4}{1}.
\]

Sinh viên lúc này có thể chỉ vào từng số và giải thích nó đại diện cho phạm vi nào.

### Cách 3 — Tra chỉ mục

Vẽ thêm một khối chỉ mục phía trên tám khối dữ liệu. Ghi rõ tám mục chỉ mục nằm vừa trong một khối.

```text
Khóa đầu       5    36    70   102   140   172   208   250
Địa chỉ       B₁    B₂    B₃    B₄    B₅    B₆    B₇    B₈
```

Cho hiện lần lượt các thao tác.

1. Đọc khối chỉ mục vào RAM.
2. Tìm mốc khóa lớn nhất không vượt quá 268, được 250.
3. Theo địa chỉ của mục 250 đến \(B_8\).
4. Đọc \(B_8\) và kiểm tra khóa 268.

Vẽ một mũi tên từ mục 250 đến \(B_8\). Làm mờ bảy khối dữ liệu còn lại.

Ghi ngay trên hình:

> Đọc một khối chỉ mục và một khối dữ liệu.

Nếu hai khối nằm ở hai vị trí cần định vị riêng:

\[
2(4+0{,}1)=8{,}2\ \text{ms}<10\ \text{ms}.
\]

Đây chính là một cách sử dụng kết quả vừa được bổ sung trên `lec12-s01-05`.

### Hai lưu ý để ví dụ không gây hiểu nhầm

**Thứ nhất**, ví dụ tám khối dùng để minh họa cơ chế tra cứu. Nếu tám khối nằm liền nhau thì quét hết chỉ mất:

\[
4+8\cdot0{,}1=4{,}8\ \text{ms}.
\]

Trong ví dụ nhỏ này, quét tuần tự có thể nhanh hơn hai lần đọc rời rạc của chỉ mục.

Đó là một phát hiện có giá trị. Sinh viên có thể nhận ra rằng giảm số khối đọc chưa chắc đã giảm thời gian.

**Thứ hai**, cần quay lại bảng `takes` có 400 khối trước khi kết luận về yêu cầu 100 lượt mỗi giây.

Có thể bổ sung một giả thiết minh họa mới. Nếu mỗi mục chỉ mục chiếm 8 byte, một khối chứa được 4.096 byte và bỏ qua phần quản lý khối, thì 400 mục cần:

\[
400\cdot8=3\,200\ \text{byte}.
\]

Khi đó chỉ mục một mức chứa các mốc khóa của 400 khối có thể nằm vừa trong một khối. Với dữ liệu đã sắp xếp và khóa duy nhất, phương án đọc một khối chỉ mục rồi một khối dữ liệu có cơ sở cụ thể.

Kết thúc bằng câu hỏi:

> Nếu bảng tiếp tục lớn lên đến mức bản thân chỉ mục cũng không còn nằm vừa trong một khối thì phải tổ chức chỉ mục thế nào?

Đây là cách dẫn tự nhiên sang chỉ mục nhiều mức và B+-Tree.

---

# 4. Góp ý cụ thể theo từng trang

## `lec12-s01-01` — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

### Điểm tốt

Câu giới thiệu hiện tại rất đáng giữ:

> Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng.

Câu này ngắn, dễ hiểu và diễn đạt trực tiếp lợi ích của chỉ mục.

### Điểm cần sửa

Sinh viên chưa biết vì sao đọc cả bảng lại trở thành vấn đề đáng dành một bài học để giải quyết. Diện tích dành cho thông tin hành chính còn khá lớn.

### Đề xuất

Đưa tình huống ở `lec12-s01-05` lên ngay dưới tiêu đề.

> Bảng đăng ký học có 10.000 bản ghi. Mỗi giây cần thực hiện 100 lượt tìm. Đọc cả bảng có kịp không?

Thu gọn thông tin học phần xuống chân trang. Bên phải đặt hình bảng dữ liệu, một khối được đưa vào RAM và một bản ghi được tô sáng.

Giữ câu giới thiệu chỉ mục như lời gợi mở cuối trang.

Như vậy, sinh viên gặp cả vấn đề lẫn hướng giải quyết ngay từ phút đầu tiên.

## `lec12-s01-02` — Tiên quyết và quy ước

### Điểm tốt

Đây là trang tiến bộ rõ nhất về khả năng giải thích công thức trong lần chỉnh sửa này.

- Dấu ngoặc dưới gắn ký hiệu với số liệu cụ thể.
- Màu sắc của hai loại thời gian được sử dụng nhất quán.
- Công thức tìm nhị phân nằm cùng hàng với điều kiện áp dụng.
- Dãy tám phần tử giúp giải thích số cộng một.

### Điểm cần sửa

Trang đang thực hiện đồng thời ba nhiệm vụ.

1. Nhắc lại mô hình đọc khối.
2. Nhắc lại hàm băm và tìm nhị phân.
3. Giới thiệu số liệu của ví dụ xuyên suốt.

Phần quan trọng nhất cho bài toán sắp tới là định vị và truyền dữ liệu vẫn chỉ được dành một hàng ngắn.

Dãy \(8\to4\to2\to1\) cũng cần một chú thích để sinh viên biết các số phía trên và phía dưới đo hai đại lượng khác nhau.

### Đề xuất cải thiện hình tìm nhị phân

Nếu tiếp tục giữ nội dung này trên trang, thay dãy số lượng đơn thuần bằng tám ô chứa các giá trị:

```text
5    36    70    102    140    172    208    250
```

Yêu cầu tìm 250, sử dụng quy ước chọn phần tử giữa bên trái.

- Lần 1 tô sáng 102, làm mờ bốn phần tử đầu.
- Lần 2 tô sáng 172, làm mờ hai phần tử tiếp theo.
- Lần 3 tô sáng 208.
- Lần 4 tô sáng 250 và xác nhận tìm thấy.

Bên dưới mỗi trạng thái ghi số phần tử còn phải xét, lần lượt là 8, 4, 2, 1.

Dòng kết luận:

> Ba lần thu hẹp phạm vi, bốn lần so sánh. Phần tử cuối cùng vẫn phải được kiểm tra.

Cần ghi rõ đây là **số lần so sánh**. Việc chuyển sang số lần đọc khối sẽ phụ thuộc vào cách dữ liệu được lưu trữ.

Nếu cần giảm mật độ trang, nên chuyển hình này sang trang minh họa tra cứu chỉ mục và đưa hàm băm đến gần phần sử dụng.

### Đề xuất bổ sung cho phép tính số khối

Có thể đặt câu hỏi nhỏ:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Sau khi sinh viên trả lời, giới thiệu công thức tổng quát trong trường hợp các khối được lấp đầy tối đa:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Đây là cách giúp sinh viên hiểu ý nghĩa của phép chia và làm tròn trong một tình huống lưu trữ thực tế.

## `lec12-s01-03` — Mục tiêu học tập

### Điểm tốt

Các mục tiêu sử dụng những động từ cụ thể như tính, tra cứu, chèn, chứng minh và lựa chọn. Đây là những yêu cầu có thể đánh giá được sau bài học.

### Điểm cần sửa

Sinh viên lần đầu học phải tiếp nhận nhiều tên cấu trúc và yêu cầu chứng minh trước khi biết từng cấu trúc giải quyết vấn đề gì.

Một số cụm từ cần diễn đạt rõ hơn.

- “Tra cứu điểm, khoảng” có thể bổ sung ví dụ tìm một khóa và tìm các khóa trong một khoảng.
- “Chứng minh bất biến” chưa cho biết bất biến của cấu trúc nào, có vai trò gì.
- “Nêu giả thiết làm nó hỏng” dễ khiến sinh viên lẫn lộn tính đúng đắn và hiệu năng.

### Đề xuất viết lại

1. **Đọc dữ liệu tốn bao lâu?** Tính chi phí quét và tìm nhị phân từ số lần định vị và truyền khối.
2. **Tìm một khóa hoặc một khoảng khóa thế nào?** Tra cứu, chèn trên B+-Tree và chứng minh cận chiều cao.
3. **Có thể tính trực tiếp nơi cần tìm không?** Tra cứu, chèn trên băm tĩnh và băm mở rộng, giải thích và chứng minh bất biến.
4. **Tìm các bản ghi thỏa nhiều điều kiện thế nào?** Kết hợp bitmap, trộn danh sách đảo và tính chi phí.
5. **Nên chọn cấu trúc nào?** So sánh chi phí, xác định điều kiện bảo đảm tính đúng đắn và điều kiện ảnh hưởng đến hiệu năng.

Dạng câu hỏi giúp sinh viên hiểu mình cần học mỗi phương pháp để làm gì.

## `lec12-s01-04` — Nội dung

### Điểm tốt

Danh sách bao quát các phần của bài và có tài liệu đọc trước cụ thể.

### Điểm cần sửa

Sinh viên vừa đọc năm mục tiêu học tập lại tiếp tục đọc bảy đề mục có nhiều từ khóa tương tự.

Tiêu đề và cỡ chữ của trang này lớn hơn đáng kể so với các trang xung quanh. Các mục điều hướng được nhấn gần như đồng đều, khiến sinh viên khó nhận ra quan hệ giữa chúng.

### Đề xuất

Gộp với `lec12-s01-03` thành sơ đồ lựa chọn theo truy vấn.

Phía trên là câu hỏi chung:

> Muốn trả lời truy vấn này, cần đọc những khối nào và mất bao lâu?

Bên dưới chia thành ba nhánh.

- **Tìm một khóa hoặc một khoảng khóa** → Chỉ mục có thứ tự, B+-Tree.
- **Tìm chính xác một khóa bằng cách tính vị trí** → Băm tĩnh, băm mở rộng.
- **Kết hợp nhiều điều kiện** → Bitmap, chỉ mục đảo.

Ba nhánh cùng dẫn đến ô cuối:

> So sánh chi phí, kiểm tra giả thiết và lựa chọn cấu trúc.

Mỗi nhánh có một hình nhỏ thể hiện thao tác đặc trưng. Giữ tài liệu đọc trước ở chân trang và duy trì khả năng điều hướng đến từng phần bài giảng.

Nên chú thích rằng các nhánh thể hiện những hướng giải quyết tiêu biểu. Một loại truy vấn có thể được xử lý bằng nhiều cấu trúc khác nhau.

## `lec12-s01-05` — Vấn đề trung tâm

### Điểm tốt

Trang đã có đủ số liệu để hình thành một bài toán lựa chọn thuật toán có yêu cầu định lượng.

- Bảng có 400 khối liền nhau.
- Hệ thống cần phục vụ 100 lượt tìm mỗi giây.
- Quét toàn bộ mất 44 ms.
- Ngân sách trung bình là 10 ms mỗi lượt.
- Một lần định vị và truyền một khối mất 4,1 ms.

Phép tính cuối cho thấy tác giả đã tiếp thu đề xuất sử dụng ngân sách 10 ms.

### Điểm cần sửa

Bốn dòng công thức đang có hình thức gần như nhau, trong khi chúng đảm nhiệm bốn vai trò khác nhau.

- Chi phí của phương pháp hiện tại.
- Tổng nhu cầu phục vụ.
- Mục tiêu thời gian.
- Giới hạn số lần đọc theo một giả thiết cụ thể.

Sinh viên phải tự phân biệt các vai trò này.

Câu hỏi cuối vẫn là “Cấu trúc nào chỉ đọc vài khối mỗi lượt?”. Từ “vài” chưa khai thác kết quả định lượng vừa tính được.

### Đề xuất đổi tiêu đề

> **Quét cả bảng có đáp ứng được 100 lượt tìm mỗi giây?**

### Đề xuất tổ chức lượt bấm

1. **Hiện bài toán.** Bảng có 400 khối liền nhau, cần phục vụ 100 lượt tìm mỗi giây. Ghi ngắn gọn giả thiết một thiết bị phục vụ nối tiếp, mỗi lượt đọc lại dữ liệu, chỉ xét I/O.
2. **Cho sinh viên dự đoán.** Cần bao nhiêu lần định vị và bao nhiêu lần truyền để quét đủ bảng?
3. **Hiện hình dãy khối và thời gian quét.** Một lần định vị, 400 lần truyền, tổng cộng 44 ms.
4. **Hiện yêu cầu hiệu năng.** So sánh 4.400 ms với 1.000 ms, sau đó đặt **44 ms/lượt** cạnh **10 ms/lượt**.
5. **Đặt bài toán ngược.** Nếu mỗi lần đọc đều phải định vị riêng, 10 ms đủ cho hai hay ba lần đọc?
6. **Hiện kết quả.** Hai lần đọc mất 8,2 ms, ba lần đọc mất 12,3 ms. Tiếp tục cho sinh viên dự đoán chi phí của ba khối liên tiếp.

Câu hỏi kết trang nên là:

> Có thể dùng lần đọc thứ nhất để biết chính xác khối dữ liệu cần đọc ở lần thứ hai không?

Câu hỏi này tạo động cơ trực tiếp cho hình minh họa chỉ mục.

---

# 5. Trực quan hóa tối thiểu cho các phương pháp được giới thiệu

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.**

Mạch 1 là phần mở đầu. Chưa cần triển khai toàn bộ thuật toán chèn, tách nút hoặc chứng minh bất biến tại đây.

Mục tiêu phù hợp là mỗi tên phương pháp gắn với một thao tác sinh viên có thể nhìn thấy và kể lại. Các hình chi tiết hơn có thể xuất hiện ở đầu từng phần chuyên sâu.

## 5.1. B+-Tree — Chọn đường theo các mốc khóa

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Vẽ một cây nhỏ gồm:

- Nút gốc chứa hai mốc khóa 140 và 250.
- Ba nút lá tương ứng với các miền khóa dưới 140, từ 140 đến dưới 250, và từ 250 trở lên.
- Các lá nối với nhau bằng mũi tên ngang.

Với khóa 268, tô sáng đường từ gốc đến lá phải.

Với khoảng 208–268, tô sáng đường đến lá giữa rồi đi theo liên kết sang lá phải.

Chú thích:

> Tìm một khóa bằng cách đi xuống cây. Tìm một khoảng bằng cách đi tiếp qua các lá.

Nếu mỗi nút chiếm một khối, sinh viên có thể bắt đầu hình dung vì sao chiều cao cây liên quan đến số khối phải đọc.

## 5.2. Băm — Tính nơi cần tìm

**Trang `lec12-s01-02`, `lec12-s01-03`.**

Vẽ bốn thùng đánh số từ 0 đến 3.

- Đưa khóa 268 qua một hộp ghi “Lấy phần dư khi chia cho 4”.
- Vẽ mũi tên đến thùng 0.
- Đưa tiếp khóa 272 vào cùng thùng.
- Tô sáng thao tác kiểm tra khóa bên trong thùng.

Đặt câu hỏi:

> Nếu thùng 0 đã đầy thì chèn khóa tiếp theo vào đâu?

Có thể minh họa hai hướng xử lý bằng hình nhỏ bên cạnh.

- Băm tĩnh giữ số thùng chính cố định và có thể sử dụng khối tràn.
- Băm mở rộng có thể tách thùng và điều chỉnh thư mục khi cần.

Sinh viên có lý do để phân biệt hai phương pháp ngay từ lúc gặp tên.

## 5.3. Bitmap — Kết hợp điều kiện theo từng bản ghi

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Sử dụng sáu bản ghi đăng ký học, đánh số từ 1 đến 6.

```text
Mã bản ghi       1  2  3  4  5  6

Môn CSDL         1  0  1  1  0  0
Học kỳ 1         0  1  1  1  0  1
                 ─────────────────
Thỏa cả hai      0  0  1  1  0  0
```

Ghi chú mỗi cột tương ứng với một bản ghi. Bit 1 cho biết bản ghi thỏa điều kiện.

Tô nổi bật hai cột 3 và 4.

Sinh viên có thể tự thực hiện phép AND bằng cách nhìn theo từng cột và xác định hai bản ghi thỏa cả hai điều kiện.

## 5.4. Chỉ mục đảo — Tìm mã bản ghi chung giữa các danh sách

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Giữ nguyên dữ liệu của hình bitmap.

- Danh sách môn CSDL gồm `[1, 3, 4]`.
- Danh sách học kỳ 1 gồm `[2, 3, 4, 6]`.

Vẽ hai con trỏ trên hai danh sách đã sắp xếp.

1. So sánh hai mã hiện tại.
2. Nếu khác nhau, tiến con trỏ đang chỉ vào mã nhỏ hơn.
3. Nếu bằng nhau, giữ mã đó và tiến cả hai con trỏ.
4. Dừng khi một danh sách đã hết.

Kết quả thu được là `[3, 4]`.

Đặt hình này cạnh hình bitmap để sinh viên thấy cùng một truy vấn, cùng một kết quả nhưng hai cách biểu diễn và xử lý dữ liệu khác nhau.

---

# 6. Phương án sắp xếp lại trong đúng năm trang

Có thể giữ nguyên số trang, tận dụng hai cải tiến vừa thực hiện và tạo được một mạch kể chuyện hoàn chỉnh hơn.

## Trang 1 — Đọc cả bảng có kịp không?

*Nguồn từ `lec12-s01-01` và `lec12-s01-05`.*

Giới thiệu bảng đăng ký học gồm 10.000 bản ghi, yêu cầu 100 lượt tìm mỗi giây và hình một khối dữ liệu được chuyển từ thiết bị lưu trữ vào RAM.

Đặt câu hỏi về chi phí đọc cả bảng ngay từ đầu.

## Trang 2 — Một lần đọc dữ liệu tốn bao lâu?

*Nguồn từ `lec12-s01-02`.*

Giải thích 25 bản ghi mỗi khối, 400 khối, định vị 4 ms và truyền mỗi khối 0,1 ms.

Giữ phép tính có dấu ngoặc dưới. Bổ sung hình định vị và truyền dữ liệu vào RAM.

Kết thúc bằng câu hỏi:

> Đọc hết 400 khối liên tiếp cần bao nhiêu lần định vị?

## Trang 3 — Với 10 ms, đọc được bao nhiêu khối?

*Nguồn từ `lec12-s01-05`.*

Tính chi phí quét 44 ms, xác định ngân sách 10 ms mỗi lượt.

Giữ phép tính 2,4 kèm giả thiết mỗi lần đọc cần định vị riêng. Cho sinh viên so sánh hai khối rời rạc, ba khối rời rạc và ba khối liên tiếp.

Kết thúc bằng câu hỏi:

> Làm thế nào để tìm được bản ghi chỉ với hai lần đọc rời rạc?

## Trang 4 — Làm sao biết cần đọc khối nào?

*Phát triển từ `lec12-s01-01`, `lec12-s01-02` và diện tích dành được khi gộp `lec12-s01-03`, `lec12-s01-04`.*

Minh họa tìm khóa 268 trên tám khối bằng quét, tìm nhị phân và tra chỉ mục.

Đưa dãy \(8\to4\to2\to1\) vừa bổ sung vào đúng nơi sinh viên đang quan sát quá trình thu hẹp phạm vi tìm kiếm.

Cho sinh viên đếm riêng số khối chỉ mục, số khối dữ liệu và số lần định vị. Quay lại bảng 400 khối để đánh giá khả năng đáp ứng ngân sách 10 ms với giả thiết chỉ mục đủ nhỏ.

## Trang 5 — Chọn cấu trúc nào cho truy vấn?

*Gộp `lec12-s01-03` và `lec12-s01-04`.*

Đưa sơ đồ các hướng giải quyết theo loại truy vấn. Mỗi hướng có một hình nhỏ, một thao tác đặc trưng và một câu hỏi cần giải quyết.

Giữ các yêu cầu phân tích chi phí, chứng minh, lựa chọn cấu trúc và tài liệu đọc trước.

Sau năm trang, sinh viên nên có thể tự kể lại:

> Bảng có 400 khối liền nhau nên quét toàn bộ cần một lần định vị và 400 lần truyền, tổng cộng 44 ms. Mỗi lượt tìm chỉ có ngân sách trung bình 10 ms. Nếu phải định vị riêng cho từng khối, em chỉ đọc được hai khối trọn vẹn trong thời gian đó. Em có thể dùng một lần đọc để tra chỉ mục và một lần đọc để lấy dữ liệu, với điều kiện chỉ mục đủ nhỏ. Khi chỉ mục lớn hơn hoặc yêu cầu tìm kiếm thay đổi, em cần nghiên cứu những cấu trúc khác và tính lại chi phí.

Đây là mức hiểu phù hợp để kết thúc một mạch mở đầu về chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ.

---

# 7. Thứ tự ưu tiên cho lần chỉnh sửa tiếp theo

1. **`lec12-s01-02`, `lec12-s01-05` — Giải thích khi nào cần định vị lại.** Đây là điều kiện để sinh viên hiểu đúng cả công thức 44 ms lẫn phép tính 2,4 vừa bổ sung.
2. **`lec12-s01-05` — So sánh hai khối rời rạc, ba khối rời rạc và ba khối liên tiếp.** Sử dụng thanh thời gian và mốc 10 ms để biến phép tính thành quyết định.
3. **`lec12-s01-01`, `lec12-s01-05` — Minh họa một lần tra chỉ mục hoàn chỉnh.** Cho sinh viên tự tìm địa chỉ khối từ một khóa cụ thể rồi tính chi phí của chính lần tra đó.
4. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04` — Điều chỉnh trình tự.** Đưa bài toán lên đầu, gộp hai danh sách để tạo chỗ cho ví dụ.
5. **`lec12-s01-02` — Hoàn thiện hình tìm nhị phân.** Giữ cách đánh số vừa bổ sung, thêm các giá trị cụ thể và quá trình loại bỏ từng phần của dãy.
6. **`lec12-s01-03`, `lec12-s01-04` — Gắn mỗi tên cấu trúc với một thao tác trực quan.** Các chi tiết thuật toán và chứng minh có thể triển khai ở những mạch tiếp theo.

**Nếu chỉ thực hiện được một thay đổi lớn trong vòng tới, tôi đề nghị dành một trang cho sinh viên tự tra một khóa bằng chỉ mục, sau đó tự kiểm tra xem chi phí của lần tra ấy có nằm trong 10 ms hay không.** Đây là cách kết nối trực tiếp hai cải tiến mới với mục tiêu của toàn bài.

# 8. Chấm điểm

So với lần nhận xét trước, **Hiểu trực quan thuật toán** tăng từ 4,5 lên 5,5 và **Trực quan hóa** tăng từ 4,5 lên 5,0 nhờ ví dụ tám phần tử có đánh số các lần so sánh.

**Cân bằng trực giác–chứng minh** tăng từ 7,0 lên 7,5 vì số cộng một trong công thức tìm nhị phân đã có cơ sở trực giác rõ hơn. **Từ lý thuyết đến thuật toán** cũng tiến bộ nhẹ nhờ bước chuyển từ ngân sách thời gian sang số lần đọc.

**Liên kết ví dụ–toán** vẫn ở mức 8,5. Phép tính 2,4 là một bước tiến, nhưng thiếu giả thiết về định vị khiến sinh viên chưa thể giải thích đầy đủ ý nghĩa và phạm vi áp dụng của kết quả.

**Ý đồ của mạch** đã khá rõ, song phần kể lại vẫn thiếu cơ chế chọn khối và cách sử dụng ngân sách thời gian để đánh giá một phương pháp cụ thể. **Mạch dẫn dắt** chưa thay đổi đáng kể so với vòng trước.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 5,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 5,5 |

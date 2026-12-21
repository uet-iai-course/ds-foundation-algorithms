# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 5 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-21-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Báo cáo dựa trên năm ảnh chụp bản hiện tại, đối chiếu công thức và thứ tự xuất hiện với `mach.md`, sau đó đối chiếu các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến. Trong `mach.md`, cả năm trang đều chưa ghi nhận lượt bấm riêng.*

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Khi dữ liệu nằm ngoài bộ nhớ, đọc cả bảng để tìm một bản ghi có thể mất quá nhiều thời gian. Với bảng `takes`, mỗi lần quét mất 44 ms, trong khi để phục vụ 100 lượt tìm mỗi giây thì trung bình mỗi lượt chỉ có 10 ms. Em sẽ học cách tính chi phí đọc dữ liệu, tìm hiểu những cấu trúc giúp xác định khối cần đọc và lựa chọn cấu trúc phù hợp với từng loại truy vấn.

## 1.2. Các phương pháp và thuật toán

### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-05`

**Ý tưởng.** Đọc lần lượt tất cả các khối của bảng để tìm bản ghi cần thiết.

Em hình dung cách thực hiện như sau.

1. Định vị đến đầu bảng.
2. Đọc lần lượt 400 khối nằm liền nhau.
3. Kiểm tra các bản ghi trong những khối đã đọc.
4. Lặp lại công việc này khi có yêu cầu tìm kiếm mới.

Đọc hết bảng giúp em không bỏ sót vị trí có thể chứa bản ghi. Đây là cách đầu tiên để so sánh với những phương pháp tìm kiếm khác.

Nhược điểm là mỗi lượt tìm phải đọc rất nhiều dữ liệu.

Bản ghi cụ thể cần tìm là gì, vì sao phải quét hết bảng, khi nào có thể dừng sớm và vì sao đọc liên tiếp chỉ cần định vị một lần thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

**Ý tưởng.** Tận dụng thứ tự của dữ liệu để loại bỏ một nửa phạm vi tìm kiếm sau mỗi lần so sánh.

1. Bắt đầu với một dãy phần tử đã sắp xếp.
2. So sánh giá trị cần tìm với phần tử ở giữa.
3. Bỏ đi một nửa dãy.
4. Tiếp tục tìm trong phần còn lại.
5. Trong ví dụ tám phần tử, phạm vi cần xét lần lượt còn tám, bốn, hai và một phần tử. Phần tử cuối cùng vẫn cần được kiểm tra.

So với quét, cách này giúp em bỏ qua nhiều phần tử mà không cần kiểm tra lần lượt.

Em hiểu được vì sao tám phần tử có thể cần tới bốn lần so sánh.

Quy tắc chọn nửa cần giữ, cách xử lý khi tìm thấy hoặc không tìm thấy, cách áp dụng trên các khối dữ liệu và số lần định vị tương ứng thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

**Ý tưởng.** Dùng một cấu trúc cho biết cần đọc khối nào để tìm bản ghi.

Em hình dung mình sẽ thực hiện ba việc.

1. Tra thông tin về bản ghi cần tìm trong chỉ mục.
2. Xác định khối dữ liệu cần đọc.
3. Đọc khối đó để tìm bản ghi.

Cách này giúp tránh đọc cả bảng. Nếu trung bình chỉ cần đọc không quá hai khối rời thì em có khả năng đáp ứng yêu cầu thời gian ở trang cuối.

Chỉ mục chứa thông tin gì, làm thế nào tìm được địa chỉ khối từ một khóa cụ thể, đọc bản thân chỉ mục có tốn thời gian hay không và phương pháp này khác tìm nhị phân trực tiếp trên bảng ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-05`).

### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết B+-Tree thuộc phần chỉ mục có thứ tự, hỗ trợ tra cứu điểm, tra cứu khoảng và chèn dữ liệu. Chiều cao của cây là một đại lượng cần nghiên cứu.

Ý tưởng tổ chức cây, cách chọn đường đi, tìm một khoảng khóa, chèn một khóa, lý do chiều cao ảnh hưởng đến chi phí và sự khác biệt với tìm nhị phân thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Hàm băm — `lec12-s01-02`

**Ý tưởng.** Dùng hàm băm để xác định thùng tương ứng với một khóa.

1. Lấy khóa cần tìm.
2. Đưa khóa qua hàm băm.
3. Đi đến thùng mà hàm băm chỉ ra.

Việc xác định thùng giúp thu hẹp nơi cần tìm. Tìm nhị phân dựa vào thứ tự và các lần so sánh, còn băm dùng một hàm để xác định đích đến.

Cách tính thùng trong một ví dụ cụ thể, cách tìm tiếp trong thùng và cách xử lý khi nhiều khóa cùng vào một thùng thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Băm tĩnh và băm mở rộng — `lec12-s01-03`, `lec12-s01-04`

Em biết có hai phương pháp băm, đều cần học cách tra cứu và chèn dữ liệu.

Điều gì được giữ cố định trong băm tĩnh, điều gì được mở rộng trong băm mở rộng, cách chèn khi thùng đầy và bất biến cần chứng minh thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết có thể sử dụng các phép toán bitmap để trả lời truy vấn và tính chi phí.

Một bit biểu diễn điều gì, cách kết hợp các bitmap, vì sao kết quả cho biết những bản ghi cần tìm và phương pháp này khác băm ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Chỉ mục đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết phương pháp này sử dụng các danh sách và có thao tác trộn danh sách để trả lời truy vấn.

Mỗi danh sách chứa gì, cách trộn từng bước, vì sao kết quả trộn trả lời được truy vấn và sự khác biệt với bitmap thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Phép chọn — `lec12-s01-04`

Em biết phép chọn sẽ được học cùng mô hình chi phí I/O.

Phép chọn nhận dữ liệu gì, trả về kết quả gì và có quan hệ thế nào với các phương pháp tìm kiếm vừa nêu thì **không rút ra được từ trang chiếu** (`lec12-s01-04`).

## 1.3. Các công thức chính

### Hàm băm \(h(v)\) — `lec12-s01-02`

- \(v\) là khóa đang xét.
- \(h\) là hàm băm.
- \(h(v)\) cho biết thùng tương ứng với khóa đó.

Em sử dụng kết quả để xác định thùng cần tìm.

Cách tính một giá trị cụ thể và quan hệ giữa một thùng với các khối dữ liệu thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Số lần so sánh tối đa khi tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2 s\rfloor+1
\]

- \(s\) là số phần tử đã sắp xếp.
- Logarit cơ số hai gắn với việc liên tục chia đôi phạm vi tìm kiếm.
- Dấu ngoặc lấy phần nguyên dưới thể hiện việc làm tròn xuống.
- Cộng thêm một để tính cả lần kiểm tra phần tử cuối cùng.

Ví dụ trên trang cho em thấy

\[
s=8\colon\quad
\underset{1}{8}\to
\underset{2}{4}\to
\underset{3}{2}\to
\underset{4}{1},
\qquad
\lfloor\log_2 8\rfloor+1=4.
\]

Sau ba lần thu hẹp phạm vi từ tám phần tử xuống một phần tử, em vẫn còn một phần tử cần kiểm tra. Vì vậy có thể cần tới bốn lần so sánh.

Em dùng kết quả để dự tính số lần so sánh tối đa.

Một ví dụ cụ thể khiến thuật toán phải thực hiện đủ bốn lần so sánh, vì sao công thức đúng với số phần tử bất kỳ và một lần so sánh có tương ứng với một lần đọc khối hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\ \text{ms},\qquad t_S=4\ \text{ms}
\]

- \(t_T\) là thời gian truyền một khối.
- \(t_S\) là thời gian của một lần định vị.

Em nhận thấy một lần định vị mất thời gian bằng truyền 40 khối. Hai số này được dùng ở trang cuối để tính thời gian quét và số khối có thể đọc.

Định vị là thao tác gì, truyền dữ liệu từ đâu đến đâu, khi nào cần định vị lại thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

### Số khối của bảng `takes` — `lec12-s01-02`

\[
\underbrace{10\,000}_{n_r}/
\underbrace{25}_{f_r}
=\underbrace{400}_{b_r}
\]

- \(n_r\) là tổng số bản ghi trong bảng.
- \(f_r\) là số bản ghi trong một khối.
- \(b_r\) là số khối chứa bảng.

Em lấy 10.000 bản ghi chia cho 25 bản ghi mỗi khối, được 400 khối. Nếu quét toàn bộ bảng, em cần truyền 400 khối.

Đây là công thức em có thể kể lại rõ ràng nhất.

### Thời gian quét một lần — `lec12-s01-05`

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}
\]

- 400 là số khối cần truyền.
- 0,1 ms là thời gian truyền mỗi khối.
- Tổng thời gian truyền là 40 ms.
- 1 là số lần định vị.
- 4 ms là thời gian mỗi lần định vị.

Cộng hai khoản được 44 ms cho một lượt quét toàn bộ bảng.

Trang cho biết 400 khối nằm liền nhau và chỉ định vị một lần. Em hiểu đây là điều kiện của ví dụ.

Quy tắc chung để xác định số lần định vị khi cách bố trí các khối thay đổi thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

### Thời gian phục vụ 100 lượt tìm — `lec12-s01-05`

\[
100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}
\]

- 100 là số lượt tìm cần phục vụ mỗi giây.
- 44 ms là thời gian quét một lần.
- 4.400 ms là tổng thời gian của 100 lần quét.
- 1.000 ms là thời gian có trong một giây.

Em kết luận rằng nếu mỗi lượt đều quét hết bảng và cộng thời gian các lượt lại thì không đáp ứng được yêu cầu.

Vì sao có thể cộng trực tiếp thời gian của 100 lượt, các lượt có thể thực hiện đồng thời hay không và dữ liệu có được giữ trong bộ nhớ sau lần đọc đầu tiên hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### Thời gian trung bình có thể dành cho mỗi lượt — `lec12-s01-05`

\[
1\,000/100=10\ \text{ms}
\]

Em lấy thời gian có trong một giây chia cho 100 lượt cần phục vụ. Như vậy trung bình mỗi lượt có 10 ms.

Em dùng con số này để so sánh với 44 ms của phương pháp quét và đánh giá các phương pháp tiếp theo.

### Số khối rời có thể đọc — `lec12-s01-05`

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2
\]

Em hiểu từng thành phần như sau.

- 10 ms là thời gian trung bình có thể dành cho một lượt.
- 4 ms là thời gian định vị.
- 0,1 ms là thời gian truyền một khối.
- Cộng hai khoản được 4,1 ms cho một lần đọc có định vị riêng.
- Chia 10 ms cho 4,1 ms để tính số lần đọc có thể thực hiện.
- Làm tròn xuống vì cần đọc trọn vẹn từng khối.

Câu hỏi cuối cho em biết bài học muốn tìm một cấu trúc đọc trung bình không quá hai khối rời.

Tuy nhiên, em còn bốn thắc mắc.

> Tại sao đọc 400 khối chỉ cần định vị một lần, còn đọc hai khối rời lại phải định vị hai lần?

> Nếu ba khối nằm liền nhau thì có đọc kịp không?

> Nếu có lượt đọc hai khối, có lượt đọc ba khối thì số khối trung bình có thể là 2,4 hay không? Tại sao lại phải làm tròn xuống?

> Hai khối này đều là khối dữ liệu hay có một khối dùng để chứa chỉ mục?

Câu trả lời đầy đủ cho những câu hỏi trên **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-02`, `lec12-s01-05`).

---

# 2. Đánh giá việc tiếp thu nhận xét lần trước

**Bản hiện tại có một thay đổi nhỏ nhưng đáng chú ý ở `lec12-s01-05`.** Câu hỏi cuối đã bổ sung khái niệm trung bình. Đây là hướng sửa hợp lý khi xuất phát từ yêu cầu thông lượng 100 lượt mỗi giây. Tuy nhiên, phép lấy phần nguyên ngay phía trên chưa được điều chỉnh tương ứng.

Phần lớn những đề xuất về trực quan hóa, minh họa thuật toán và trình tự dẫn dắt vẫn chưa được thực hiện.

## 2.1. Phân biệt ngân sách trung bình và giới hạn từng lượt — Đã thực hiện một phần

**Trang `lec12-s01-05`.**

Theo `nhan-xet-truoc.md`, câu hỏi ở bản trước là

> Cấu trúc nào đọc không quá 2 khối rời mỗi lượt?

Bản hiện tại đã sửa thành

> Cấu trúc nào đọc trung bình không quá 2 khối rời?

Việc bổ sung từ **“trung bình”** cho thấy đã tiếp thu vấn đề được nêu ở vòng trước.

Điểm tốt là sinh viên có thể nhận ra số khối đọc được phép thay đổi giữa các lượt tìm kiếm. Điều này cũng tạo thuận lợi khi giới thiệu những phương pháp có chi phí trung bình và chi phí trường hợp xấu nhất khác nhau.

Tuy nhiên, phép tính vẫn là

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2.
\]

Phép lấy phần nguyên phù hợp khi tính số khối trọn vẹn có thể đọc trong một khoảng 10 ms cố định. Số khối **trung bình** qua nhiều lượt lại có thể là số thập phân.

**Mức hoàn thành một phần về diễn đạt, chưa hoàn thành về lập luận toán học.** Đây là vấn đề cần sửa ngay trong vòng tới.

## 2.2. Minh họa một lần tra chỉ mục hoàn chỉnh — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-05`.**

Đây là đề xuất được xếp ưu tiên cao nhất ở vòng trước.

Sau năm trang, sinh viên vẫn chưa được nhìn thấy:

- Một khóa cụ thể cần tìm.
- Một mục chỉ mục gồm khóa và địa chỉ khối.
- Cách chọn mục thích hợp.
- Đường đi từ chỉ mục đến khối dữ liệu.
- Chi phí đọc bản thân chỉ mục.
- Một phương án thực sự đạt thời gian dưới 10 ms.

Câu giới thiệu ở trang đầu rất tốt, nhưng sinh viên vẫn chưa có cơ hội kiểm chứng câu giới thiệu đó bằng một lần thực hiện thuật toán.

## 2.3. Giải thích định vị, truyền khối và quan hệ với RAM — Chưa thực hiện thêm

**Trang `lec12-s01-01`, `lec12-s01-02`, `lec12-s01-05`.**

Những điểm tốt đã có từ vòng trước được giữ nguyên:

- Phân biệt màu cam của thời gian truyền và màu xanh của thời gian định vị.
- Nêu rõ 400 khối nằm liền nhau.
- Nêu rõ trường hợp cuối xét các khối rời.

Tuy nhiên, chưa có hình thiết bị lưu trữ, RAM, mũi tên truyền khối hoặc hình so sánh các đoạn đọc liên tiếp và đọc rời.

Sinh viên có thể nhớ hai hệ số 4 và 0,1 mà chưa biết cách tự xác định phải nhân chúng với số nào trong một tình huống mới.

## 2.4. So sánh các phương án với ngân sách 10 ms — Chưa thực hiện

**Trang `lec12-s01-05`.**

Ba trường hợp được đề xuất ở vòng trước vẫn chưa xuất hiện.

- Hai khối rời mất 8,2 ms.
- Ba khối rời mất 12,3 ms.
- Ba khối liên tiếp mất 4,3 ms.

Đây là những ví dụ có giá trị trực quan cao vì sinh viên có thể tự đếm số lần định vị, tính thời gian, dự đoán kết quả và kiểm tra dự đoán.

## 2.5. Làm rõ các giả thiết của mô hình — Đã thực hiện một phần nhỏ

**Trang `lec12-s01-05`.**

Trang đã nêu bảng nằm liền nhau, mỗi lượt quét hết, trường hợp cuối xét khối rời và câu hỏi cuối xét trung bình.

Các giả thiết quan trọng còn thiếu gồm:

- Một thiết bị phục vụ các yêu cầu nối tiếp.
- Mỗi lượt phải đọc lại dữ liệu từ thiết bị lưu trữ.
- Chi phí đang xét chỉ gồm I/O.
- Mỗi khối rời trong phép tính cuối cần một lần định vị riêng.

Các giả thiết này quyết định phạm vi áp dụng của kết quả 44 ms và 10 ms.

## 2.6. Hoàn thiện minh họa tìm kiếm nhị phân — Chưa thực hiện thêm

**Trang `lec12-s01-02`.**

Dãy có đánh số lần so sánh tiếp tục được giữ nguyên.

\[
\underset{1}{8}\to
\underset{2}{4}\to
\underset{3}{2}\to
\underset{4}{1}.
\]

Đây là một cải tiến tốt đã được ghi nhận từ vòng trước.

Đề xuất bổ sung tám giá trị cụ thể, tô sáng phần tử giữa và làm mờ những phần tử bị loại vẫn chưa được thực hiện.

Sinh viên nhìn thấy số lượng phần tử còn lại, nhưng chưa nhìn thấy quyết định khiến số lượng đó giảm đi.

## 2.7. Điều chỉnh trình tự, gộp mục tiêu và nội dung — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05`.**

Trình tự vẫn là

> Giới thiệu → Tiên quyết → Mục tiêu → Nội dung → Vấn đề trung tâm.

Sinh viên gặp số liệu ở trang 2, đi qua hai danh sách rồi đến trang 5 mới biết cần dùng các số liệu đó để làm gì.

Cụm “nêu giả thiết làm nó hỏng” ở `lec12-s01-03` cũng chưa được sửa để phân biệt điều kiện bảo đảm tính đúng đắn với điều kiện ảnh hưởng đến hiệu năng.

## 2.8. Tổ chức lượt bấm để sinh viên dự đoán — Chưa thực hiện

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Theo `mach.md`, chưa có lượt bấm riêng cho quá trình tìm nhị phân, dữ kiện bài toán, phép tính và kết luận.

Ở trang cuối, sinh viên có thể đọc ngay đáp án trước khi tự xác định số lần truyền, số lần định vị hoặc số khối có thể đọc.

## 2.9. Gắn mỗi tên cấu trúc với một thao tác trực quan — Chưa thực hiện

**Trang `lec12-s01-03`, `lec12-s01-04`.**

B+-Tree, băm tĩnh, băm mở rộng, bitmap và chỉ mục đảo vẫn chủ yếu xuất hiện dưới dạng tên gọi.

Mạch mở đầu chưa cần dạy đầy đủ thuật toán chèn, tách nút hoặc chứng minh bất biến. Tuy vậy, mỗi phương pháp nên có một hình hoặc một thao tác đặc trưng để sinh viên hình thành được ý tưởng ban đầu.

---

# 3. Vấn đề cần sửa ngay — Ý nghĩa của con số hai khối

## 3.1. Trung bình có thể là số thập phân

**Trang `lec12-s01-05` — ưu tiên cao nhất về tính chính xác.**

Đây là điểm cần đặc biệt lưu ý sau lần chỉnh sửa hiện tại.

Giả sử một thiết bị phục vụ nối tiếp, mỗi khối rời cần một lần định vị riêng và chỉ xét thời gian I/O.

Thời gian đọc một khối rời là

\[
4+0{,}1=4{,}1\ \text{ms}.
\]

Với yêu cầu 100 lượt mỗi giây, ngân sách trung bình là

\[
\frac{1\,000}{100}=10\ \text{ms/lượt}.
\]

Gọi \(\overline{k}\) là số khối rời trung bình mỗi lượt. Điều kiện về thời gian là

\[
4{,}1\overline{k}\le10
\quad\Longrightarrow\quad
\overline{k}\le\frac{10}{4{,}1}
\approx2{,}439.
\]

Số khối trong từng lượt là số nguyên. Trung bình của nhiều số nguyên có thể là số thập phân.

### Một phản ví dụ sinh viên có thể tự kiểm tra

Giả sử trong 100 lượt tìm:

- 60 lượt đọc hai khối rời.
- 40 lượt đọc ba khối rời.

Số khối trung bình là

\[
\frac{60\cdot2+40\cdot3}{100}=2{,}4.
\]

Tổng thời gian I/O là

\[
60\cdot8{,}2+40\cdot12{,}3
=984\ \text{ms}<1\,000\ \text{ms}.
\]

Như vậy, trong mô hình đang xét, hệ thống vẫn đủ thời gian phục vụ 100 lượt dù trung bình mỗi lượt đọc tới 2,4 khối rời.

**Câu hỏi hiện tại hoàn toàn có thể giữ con số hai như một mục tiêu thiết kế.** Điều cần sửa là cách dẫn từ phép tính đến mục tiêu đó. Sinh viên có thể hiểu nhầm rằng yêu cầu thông lượng bắt buộc số khối trung bình phải là hai hoặc ít hơn.

## 3.2. Hai phương án sửa

**Trang `lec12-s01-05`.**

### Phương án A — Giữ phép lấy phần nguyên, bổ sung điều kiện cho từng lượt

Đây là phương án tôi khuyến nghị cho mạch mở đầu vì dễ hình dung và dễ dẫn đến một lần tra chỉ mục cụ thể.

Sau phép chia cho 100, ghi:

> Trung bình mỗi lượt có 10 ms thời gian I/O.

Tiếp theo đặt một yêu cầu thiết kế mạnh hơn:

> Ta muốn mỗi lượt tìm đều dùng không quá 10 ms I/O. Nếu mỗi khối cần định vị riêng, đọc được tối đa bao nhiêu khối?

Sau đó hiện

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2.
\]

Kết thúc bằng câu hỏi:

> Có thể dùng một lần đọc để tìm địa chỉ và một lần đọc để lấy bản ghi không?

Cách này vừa giữ được phép tính hiện tại, vừa giúp sinh viên hiểu rõ vì sao phải làm tròn xuống.

### Phương án B — Giữ mục tiêu trung bình, sửa phép tính

Nếu muốn nhấn mạnh chi phí trung bình để chuẩn bị cho phần chỉ mục băm, nên viết

\[
\overline{k}\le\frac{10}{4+0{,}1}
\approx2{,}44\ \text{khối/lượt}.
\]

Tiếp theo ghi:

> Chọn mục tiêu thiết kế trung bình không quá 2 khối rời mỗi lượt, tương ứng 8,2 ms I/O.

Kết thúc bằng câu hỏi hiện tại.

Phương án này giúp sinh viên phân biệt giới hạn suy ra từ mô hình với mục tiêu thiết kế được chủ động lựa chọn.

## 3.3. Hình đề xuất — Tại sao trung bình có thể là 2,4 khối?

**Trang `lec12-s01-05`, nếu chọn phương án B.**

Vẽ năm hàng, mỗi hàng biểu diễn một lượt tìm.

- Lượt 1 có hai ô khối.
- Lượt 2 có hai ô khối.
- Lượt 3 có hai ô khối.
- Lượt 4 có ba ô khối.
- Lượt 5 có ba ô khối.

Bên phải từng hàng ghi thời gian tương ứng 8,2 ms hoặc 12,3 ms.

Bên dưới ghi

\[
12\ \text{khối}/5\ \text{lượt}
=2{,}4\ \text{khối/lượt}.
\]

\[
49{,}2\ \text{ms}/5\ \text{lượt}
=9{,}84\ \text{ms/lượt}.
\]

Tô nổi bật hai lượt vượt 10 ms và kết quả trung bình vẫn dưới 10 ms.

Hình này cho phép sinh viên tự giải thích sự khác nhau giữa yêu cầu trung bình và yêu cầu từng lượt mà chưa cần sử dụng lý thuyết xác suất.

---

# 4. Những khoảng trống trực quan cần ưu tiên

## 4.1. Cho sinh viên nhìn thấy dữ liệu ngoài bộ nhớ

**Trang `lec12-s01-01`, `lec12-s01-02`.**

Tên bài nhấn mạnh dữ liệu ngoài bộ nhớ. Tuy nhiên, cả năm trang chưa có hình phân biệt dữ liệu nằm trên thiết bị lưu trữ với dữ liệu đã được đưa vào RAM.

Một sinh viên quen tìm kiếm trên mảng có thể chưa hiểu vì sao bài này chuyển từ đếm phép so sánh sang đếm lần đọc khối.

### Hình đề xuất

Vẽ ba thành phần từ trái sang phải.

1. **Thiết bị lưu trữ** chứa bảng `takes`, biểu diễn bằng dãy khối \(B_1,B_2,\ldots,B_{400}\).
2. **Đường truyền dữ liệu** nối thiết bị với RAM.
3. **RAM** chứa một khối vừa đọc, phóng to thành 25 ô nhỏ đại diện cho 25 bản ghi.

Tô nổi bật một bản ghi trong số 25 bản ghi.

Dùng màu hiện có của bài giảng.

- Mũi tên xanh đi đến khối cần đọc, ghi “Định vị 4 ms”.
- Mũi tên cam đưa cả khối vào RAM, ghi “Truyền một khối 0,1 ms”.

Bên dưới ghi:

> Muốn kiểm tra một bản ghi chưa có trong RAM, hệ thống phải đọc khối chứa bản ghi ấy.

Giữ nguyên phép tính có dấu ngoặc dưới \(n_r,f_r,b_r\).

Hình này giải thích đồng thời mối quan hệ giữa bản ghi, khối, bộ nhớ và chi phí I/O.

## 4.2. Giúp sinh viên tự đếm số lần định vị

**Trang `lec12-s01-02`, `lec12-s01-05` — ưu tiên rất cao.**

Hai phép tính quan trọng nhất hiện nay là

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}
\]

và

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2.
\]

Một sinh viên có thể tính đúng cả hai mà vẫn chưa hiểu vì sao hệ số của thời gian định vị thay đổi.

### Bổ sung quy tắc bằng lời

**Trang `lec12-s01-02`.**

> Trong mô hình này, bắt đầu đọc một đoạn mới mất 4 ms để định vị. Sau đó, mỗi khối được truyền liên tiếp mất thêm 0,1 ms.

Đặt công thức tổng quát ngay bên dưới.

\[
T_{\mathrm{I/O}}
=
\underbrace{N_S t_S}_{\text{định vị}}
+
\underbrace{N_T t_T}_{\text{truyền khối}}.
\]

Trong đó \(N_S\) là số lần định vị và \(N_T\) là số khối được truyền.

Nên đặt thành phần định vị trước thành phần truyền để công thức trùng với thứ tự thao tác sinh viên quan sát trên hình.

### Hình đề xuất — Cùng đọc ba khối, mất bao lâu?

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Vẽ hai dãy khối song song.

**Dãy trên gồm ba khối liên tiếp.**

- Ba hình chữ nhật ghi \(B_{17},B_{18},B_{19}\), nằm sát nhau.
- Một mũi tên xanh đi đến \(B_{17}\).
- Một mũi tên cam đi qua cả ba khối.
- Bên dưới ghi “1 lần định vị, 3 lần truyền”.

\[
1\cdot4+3\cdot0{,}1=4{,}3\ \text{ms}.
\]

**Dãy dưới gồm ba khối rời.**

- Ba hình chữ nhật ghi \(B_{17},B_{153},B_{389}\), có khoảng cách rõ ràng.
- Mỗi khối có một mũi tên xanh định vị riêng và một mũi tên cam truyền khối.
- Bên dưới ghi “3 lần định vị, 3 lần truyền”.

\[
3\cdot4+3\cdot0{,}1=12{,}3\ \text{ms}.
\]

Đặt hai kết quả cạnh mốc 10 ms.

Sinh viên có thể tự rút ra kết luận:

> Cùng đọc ba khối, một cách mất 4,3 ms, cách kia mất 12,3 ms. Muốn tính thời gian, em phải đếm cả số khối được truyền và số lần định vị.

Đây là trực giác quan trọng cần hình thành trước khi nghiên cứu các thuật toán tìm kiếm ngoài bộ nhớ.

## 4.3. Biến hai lần đọc thành một lần tra chỉ mục hoàn chỉnh

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05` — ưu tiên cao nhất về thuật toán.**

Sau khi sinh viên tính được hai lần đọc, hãy đặt câu hỏi:

> Em có hai lần đọc. Em sẽ dùng lần đọc thứ nhất để làm gì?

Đây là thời điểm thích hợp để giới thiệu ý tưởng dành một lần đọc cho thông tin giúp xác định vị trí dữ liệu.

### Hình đề xuất — Tìm đăng ký có khóa 268

Bổ sung giả thiết minh họa rằng bảng `takes` được sắp xếp tăng dần theo một mã đăng ký duy nhất. Mỗi khối dữ liệu có 25 bản ghi.

Vẽ một khối chỉ mục nằm phía trên dãy 400 khối dữ liệu. Chỉ hiển thị một số mục để hình dễ đọc.

```text
Khóa đầu     5    36    70   102   140   172   208   250   300   ...
Địa chỉ      B₁   B₂    B₃    B₄    B₅    B₆    B₇    B₈    B₉   ...
```

Bên dưới vẽ các khối dữ liệu tương ứng. Ban đầu che nội dung từng khối.

Ghi rõ quy tắc:

> Mỗi mục chỉ mục lưu khóa nhỏ nhất của một khối và địa chỉ khối đó.

### Lượt bấm 1 — Đọc chỉ mục

Đưa khối chỉ mục vào RAM. Hiện bộ đếm:

> Đã đọc 1 khối · 4,1 ms

### Lượt bấm 2 — Chọn khối dữ liệu

Tô sáng hai mốc 250 và 300.

\[
250\le268<300.
\]

Đặt câu hỏi:

> Nếu khóa 268 tồn tại, nó phải nằm trong khối nào?

Cho sinh viên chọn \(B_8\), sau đó làm mờ những khối còn lại.

Giải thích ngắn gọn rằng các khối trước \(B_8\) chứa khóa nhỏ hơn 250, còn từ \(B_9\) trở đi chứa khóa từ 300 trở lên.

Đây cũng là một lập luận về tính đúng đắn của cách tìm kiếm.

### Lượt bấm 3 — Đọc dữ liệu

Vẽ mũi tên từ mục \(250\to B_8\) đến khối \(B_8\).

Phóng to khối này, hiển thị một số khóa.

```text
250   253   261   268   275   ...
```

Tô nổi bật 268.

### Lượt bấm 4 — Kiểm tra chi phí

Ghi trực tiếp dưới hai khối đã đọc.

\[
\underbrace{4{,}1}_{\text{chỉ mục}}
+
\underbrace{4{,}1}_{\text{dữ liệu}}
=8{,}2\ \text{ms}<10\ \text{ms}.
\]

Sinh viên lúc này có thể giải thích công dụng của cả hai lần đọc và tự trả lời câu hỏi ở `lec12-s01-05`.

### Lượt bấm 5 — Kiểm tra trường hợp không tìm thấy

**Trang `lec12-s01-05`.**

Thay khóa cần tìm bằng 269. Cho biết hai khóa liên tiếp trong khối \(B_8\) là 268 và 275.

Sinh viên vẫn chọn \(B_8\), đọc khối và kết luận không có khóa 269.

Đây là một bổ sung nhỏ rất hữu ích. Sinh viên nhận ra chỉ mục giúp xác định nơi cần kiểm tra, còn việc xác nhận bản ghi tồn tại vẫn cần được thực hiện.

### Vì sao chỉ mục có thể nằm trong một khối?

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Để ví dụ có cơ sở, có thể bổ sung các giả thiết minh họa:

- Một khối chứa 4.096 byte.
- Một mục chỉ mục gồm khóa và địa chỉ chiếm 8 byte.
- Mỗi khối dữ liệu có một mục chỉ mục.
- Tạm bỏ qua phần quản lý khối.

Khi đó

\[
400\cdot8=3\,200\ \text{byte}<4\,096\ \text{byte}.
\]

Toàn bộ chỉ mục nằm vừa trong một khối.

Điều này giải thích tại sao một lần đọc chỉ mục có thể hướng dẫn sinh viên tìm trong bảng gồm 400 khối.

Kết thúc bằng câu hỏi:

> Nếu bảng lớn đến mức chính chỉ mục cũng chiếm hàng trăm khối, làm thế nào tìm nhanh trong chỉ mục?

Đây là cầu nối tự nhiên sang chỉ mục nhiều mức và B+-Tree.

---

# 5. Góp ý cụ thể theo từng trang

## `lec12-s01-01` — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

### Điểm tốt

Câu giới thiệu hiện tại rất đáng giữ.

> Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng.

Câu ngắn, dễ hiểu và nói trực tiếp lợi ích của chỉ mục.

### Điểm cần sửa

Sinh viên chưa có lý do định lượng để thấy việc đọc cả bảng là một vấn đề đáng giải quyết.

Thông tin học phần chiếm khá nhiều diện tích trong khi câu hỏi tạo động cơ xuất hiện tận trang cuối.

### Đề xuất

Đưa tình huống của `lec12-s01-05` lên ngay dưới tiêu đề.

> Bảng đăng ký học có 10.000 bản ghi. Mỗi giây cần thực hiện 100 lượt tìm. Đọc cả bảng có kịp không?

Phía dưới đặt hình thu nhỏ của bảng gồm nhiều khối với một khối được tô sáng. Thu gọn thông tin hành chính xuống chân trang.

Giữ câu giới thiệu chỉ mục như lời gợi mở sau câu hỏi.

## `lec12-s01-02` — Tiên quyết và quy ước

### Điểm tốt

- Dấu ngoặc dưới gắn ký hiệu với số liệu cụ thể.
- Màu cam và xanh được sử dụng nhất quán cho hai loại thời gian.
- Điều kiện dữ liệu đã sắp xếp nằm cạnh tìm kiếm nhị phân.
- Dãy tám phần tử giúp giải thích số cộng một.

### Điểm cần sửa

Trang đang đồng thời nhắc lại mô hình đọc khối, hàm băm, tìm nhị phân và giới thiệu số liệu xuyên suốt.

Trong đó, định vị và truyền dữ liệu là nội dung cần thiết nhất để hiểu trang cuối nhưng chỉ được dành một hàng ngắn.

Dãy \(8\to4\to2\to1\) chưa có chú thích phân biệt số phần tử còn xét với số thứ tự lần so sánh.

### Đề xuất minh họa tìm nhị phân

Dùng tám giá trị cũng xuất hiện trong hình chỉ mục đề xuất.

```text
5    36    70    102    140    172    208    250
```

Yêu cầu tìm 250, quy ước chọn phần tử giữa bên trái khi số phần tử còn lại là số chẵn.

1. Tô sáng 102. Vì 250 lớn hơn 102, làm mờ bốn phần tử đầu.
2. Tô sáng 172. Vì 250 lớn hơn 172, làm mờ hai phần tử tiếp theo.
3. Tô sáng 208 và loại phần tử này.
4. Tô sáng 250, xác nhận tìm thấy.

Bên dưới mỗi trạng thái ghi số phần tử còn xét trước lần so sánh tương ứng, lần lượt là 8, 4, 2, 1.

Đặt dòng kết luận:

> Ba lần thu hẹp phạm vi, bốn lần so sánh. Phần tử cuối cùng vẫn phải được kiểm tra.

Sau đó mới hiện công thức tổng quát.

Cần ghi rõ đây là số lần so sánh. Nếu cả tám giá trị đã nằm trong RAM thì bốn lần so sánh không làm phát sinh thêm lần đọc thiết bị lưu trữ nào.

### Đề xuất bổ sung cho phép tính số khối

Đặt câu hỏi ngắn:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Sau đó giới thiệu công thức trong trường hợp các khối được lấp đầy tối đa.

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Có thể liên hệ với `lec12-s01-05` để sinh viên hiểu ba tình huống khác nhau.

- Tính số khối cần chứa hết dữ liệu thì làm tròn lên.
- Tính số khối đọc trọn vẹn trong một khoảng thời gian cố định thì làm tròn xuống.
- Tính số khối trung bình qua nhiều lượt thì có thể giữ phần thập phân.

Đây là cơ hội tốt để xử lý chính điểm chưa chặt chẽ của lần chỉnh sửa hiện tại.

## `lec12-s01-03` — Mục tiêu học tập

### Điểm tốt

Các mục tiêu sử dụng những động từ có thể đánh giá được như tính, tra cứu, chèn, chứng minh và lựa chọn.

Mục tiêu cuối thể hiện đúng yêu cầu vận dụng kiến thức để lựa chọn cấu trúc.

### Điểm cần sửa

Sinh viên lần đầu học gặp nhiều tên cấu trúc và yêu cầu chứng minh trước khi biết chúng giải quyết vấn đề gì.

Cụm “nêu giả thiết làm nó hỏng” vẫn khá mơ hồ. Một phương pháp có thể trả lời sai khi vi phạm điều kiện áp dụng, hoặc vẫn trả lời đúng nhưng chậm hơn dự kiến.

### Đề xuất viết lại

1. **Đọc dữ liệu tốn bao lâu?** Tính chi phí quét và tìm nhị phân từ số lần định vị và truyền khối.
2. **Tìm một khóa hoặc một khoảng khóa thế nào?** Tra cứu, chèn trên B+-Tree và chứng minh cận chiều cao.
3. **Có thể tính trực tiếp nơi cần tìm không?** Tra cứu, chèn trên băm tĩnh và băm mở rộng, giải thích và chứng minh bất biến.
4. **Tìm các bản ghi thỏa nhiều điều kiện thế nào?** Kết hợp bitmap, trộn danh sách đảo và tính chi phí.
5. **Nên chọn cấu trúc nào?** So sánh chi phí, xác định điều kiện bảo đảm tính đúng đắn và điều kiện ảnh hưởng đến hiệu năng.

Cách trình bày bằng câu hỏi giúp sinh viên biết lý do cần học từng phương pháp.

## `lec12-s01-04` — Nội dung

### Điểm tốt

Danh sách bao quát các phần của bài, có tài liệu đọc trước cụ thể và có khả năng hỗ trợ điều hướng.

### Điểm cần sửa

Sinh viên vừa đọc năm mục tiêu học tập lại tiếp tục đọc bảy đề mục có nhiều từ khóa tương tự.

Tiêu đề và cỡ chữ của trang này lớn hơn đáng kể so với các trang xung quanh. Các mục điều hướng được nhấn gần như đồng đều nên quan hệ giữa những phương pháp chưa nổi bật.

### Đề xuất

Gộp với `lec12-s01-03` thành sơ đồ lựa chọn theo truy vấn.

Phía trên đặt câu hỏi chung:

> Muốn trả lời truy vấn này, cần đọc những khối nào và mất bao lâu?

Bên dưới chia thành ba nhánh.

- **Tìm một khóa hoặc một khoảng khóa** → Chỉ mục có thứ tự, B+-Tree.
- **Tìm chính xác một khóa bằng cách tính vị trí** → Băm tĩnh, băm mở rộng.
- **Kết hợp nhiều điều kiện** → Bitmap, chỉ mục đảo.

Ba nhánh cùng dẫn đến ô cuối:

> So sánh chi phí, kiểm tra giả thiết và lựa chọn cấu trúc.

Mỗi nhánh có một hình nhỏ thể hiện thao tác đặc trưng. Giữ tài liệu đọc trước ở chân trang và duy trì khả năng điều hướng đến từng phần.

Nên chú thích đây là các hướng giải quyết tiêu biểu vì một loại truy vấn có thể sử dụng nhiều cấu trúc khác nhau.

## `lec12-s01-05` — Vấn đề trung tâm

### Điểm tốt

Đây vẫn là trang có giá trị sư phạm cao nhất trong mạch.

Chuỗi số liệu đã tạo được một vấn đề cụ thể:

> 400 khối → 44 ms mỗi lượt quét → 4.400 ms cho 100 lượt → ngân sách trung bình 10 ms/lượt.

Màu của thời gian truyền và định vị được giữ nhất quán từ `lec12-s01-02`.

### Điểm cần sửa

Ngoài vấn đề làm tròn đã phân tích ở mục 3, bốn dòng công thức có hình thức gần như nhau trong khi chúng đảm nhiệm bốn vai trò khác nhau.

1. Chi phí của phương pháp hiện tại.
2. Tổng nhu cầu phục vụ.
3. Ngân sách thời gian.
4. Giới hạn số lần đọc theo một giả thiết cụ thể.

Sinh viên phải tự phân biệt các vai trò này.

### Đề xuất đổi tiêu đề

> **Quét cả bảng có đáp ứng được 100 lượt tìm mỗi giây?**

### Hình đề xuất — Phương án nào nằm trong 10 ms?

Vẽ bốn thanh thời gian ngang cùng tỷ lệ, có một đường thẳng đứng tại 10 ms.

- **Quét 400 khối liên tiếp** — 44 ms.
- **Đọc 3 khối rời** — 12,3 ms.
- **Đọc 2 khối rời** — 8,2 ms.
- **Đọc 3 khối liên tiếp** — 4,3 ms.

Mỗi thanh gồm các đoạn xanh biểu diễn định vị và các đoạn cam biểu diễn truyền.

Đặt hai trường hợp đọc ba khối gần nhau để sinh viên nhìn thấy ảnh hưởng của cách bố trí dữ liệu.

Có thể bổ sung một câu hỏi thảo luận:

> Nếu các khối đều liên tiếp thì trong 10 ms có thể đọc được bao nhiêu khối?

Trong mô hình đang xét,

\[
4+0{,}1k\le10
\quad\Longrightarrow\quad k\le60.
\]

**Hai khối rời hoặc 60 khối liên tiếp** là một kết quả rất đáng nhớ. Nó cho sinh viên thấy vì sao việc bố trí dữ liệu có thể ảnh hưởng mạnh đến lựa chọn thuật toán.

### Đề xuất tổ chức lượt bấm

Nếu chọn phương án A ở mục 3.2, có thể tổ chức như sau.

1. **Hiện bài toán.** Bảng có 400 khối liền nhau, cần phục vụ 100 lượt tìm mỗi giây. Ghi ngắn gọn giả thiết của mô hình.
2. **Cho sinh viên dự đoán.** Quét hết bảng cần bao nhiêu lần định vị và bao nhiêu lần truyền?
3. **Hiện hình và chi phí quét.** Một lần định vị, 400 lần truyền, tổng cộng 44 ms.
4. **Hiện yêu cầu hiệu năng.** So sánh 4.400 ms với 1.000 ms, sau đó đặt 44 ms/lượt cạnh ngân sách trung bình 10 ms/lượt.
5. **Đặt bài toán ngược.** Nếu dành tối đa 10 ms cho từng lượt và mỗi khối cần định vị riêng, đọc được hai hay ba khối?
6. **Hiện các thanh thời gian.** Hai khối rời mất 8,2 ms, ba khối rời mất 12,3 ms, ba khối liên tiếp mất 4,3 ms.
7. **Hiện công thức lấy phần nguyên.** Khái quát hóa kết quả sinh viên vừa dự đoán.
8. **Đặt câu hỏi dẫn sang chỉ mục.** Có thể dùng lần đọc thứ nhất để biết chính xác khối dữ liệu cần đọc ở lần thứ hai không?

Thứ tự này cho phép sinh viên hình thành trực giác trước khi nhìn thấy kết quả toán học.

---

# 6. Trực quan hóa tối thiểu cho các phương pháp được giới thiệu

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.**

Những khoảng trống trong mục **Kể lại như sinh viên** cho thấy sinh viên hiện chưa thể mô tả phần lớn các phương pháp xuất hiện trong mục tiêu học tập.

Vì đây là mạch mở đầu, mức độ phù hợp là mỗi tên phương pháp gắn với một thao tác sinh viên có thể nhìn thấy và kể lại. Các bước chèn, tách, xử lý ngoại lệ và chứng minh đầy đủ có thể dành cho những mạch chuyên sâu.

## 6.1. B+-Tree — Chọn đường theo các mốc khóa

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Vẽ một cây nhỏ gồm:

- Nút gốc chứa hai mốc khóa 140 và 250.
- Ba nút lá tương ứng với các miền khóa dưới 140, từ 140 đến dưới 250 và từ 250 trở lên.
- Các lá nối với nhau bằng mũi tên ngang.

Với khóa 268, tô sáng đường từ gốc đến lá phải.

Với khoảng 208–268, tô sáng đường đến lá giữa rồi đi theo liên kết sang lá phải.

Chú thích:

> Tìm một khóa bằng cách đi xuống cây. Tìm một khoảng bằng cách đi tiếp qua các lá.

Nếu mỗi nút chiếm một khối, sinh viên có thể bắt đầu hình dung vì sao chiều cao cây liên quan đến số khối cần đọc.

## 6.2. Băm — Tính nơi cần tìm

**Trang `lec12-s01-02`, `lec12-s01-03`.**

Vẽ bốn thùng đánh số từ 0 đến 3.

- Đưa khóa 268 qua một hộp ghi “Lấy phần dư khi chia cho 4”.
- Vẽ mũi tên đến thùng 0.
- Đưa tiếp khóa 272 vào cùng thùng.
- Tô sáng thao tác kiểm tra khóa bên trong thùng.

Đặt câu hỏi:

> Nếu thùng 0 đã đầy thì chèn khóa tiếp theo vào đâu?

Minh họa hai hướng xử lý bằng hình nhỏ bên cạnh.

- Băm tĩnh giữ số thùng chính cố định và có thể sử dụng khối tràn.
- Băm mở rộng có thể tách thùng và điều chỉnh thư mục khi cần.

Sinh viên có lý do để phân biệt hai phương pháp ngay từ lúc gặp tên.

## 6.3. Bitmap — Kết hợp điều kiện theo từng bản ghi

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

## 6.4. Chỉ mục đảo — Tìm mã bản ghi chung giữa các danh sách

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

# 7. Phương án sắp xếp lại trong đúng năm trang

Có thể giữ nguyên số trang và tận dụng những điểm tốt của bản hiện tại.

## Trang 1 — Đọc cả bảng có kịp không?

*Nguồn từ `lec12-s01-01` và `lec12-s01-05`.*

Giới thiệu bảng đăng ký học gồm 10.000 bản ghi và yêu cầu 100 lượt tìm mỗi giây.

Đặt câu hỏi về chi phí đọc cả bảng ngay dưới tiêu đề. Giữ câu giới thiệu công dụng của chỉ mục.

## Trang 2 — Một lần đọc dữ liệu tốn bao lâu?

*Nguồn từ `lec12-s01-02`.*

Giải thích 25 bản ghi mỗi khối, 400 khối, định vị 4 ms và truyền mỗi khối 0,1 ms.

Bổ sung hình thiết bị lưu trữ, dãy khối và RAM. Minh họa ba khối liên tiếp và ba khối rời.

Kết thúc bằng câu hỏi:

> Đọc hết 400 khối liên tiếp cần bao nhiêu lần định vị?

## Trang 3 — Với 10 ms, đọc được bao nhiêu khối?

*Nguồn từ `lec12-s01-05`.*

Tính chi phí quét 44 ms, xác định ngân sách trung bình 10 ms mỗi lượt.

Đặt thêm mục tiêu mỗi lượt dùng tối đa 10 ms I/O. Cho sinh viên so sánh hai khối rời, ba khối rời và ba khối liên tiếp.

Giữ phép lấy phần nguyên, kèm điều kiện mỗi lần đọc cần định vị riêng.

Kết thúc bằng câu hỏi:

> Có thể dùng một lần đọc để biết khối dữ liệu cần đọc ở lần thứ hai không?

## Trang 4 — Làm sao biết cần đọc khối nào?

*Phát triển từ `lec12-s01-01`, `lec12-s01-02` và diện tích dành được khi gộp `lec12-s01-03`, `lec12-s01-04`.*

Minh họa tìm khóa 268 bằng một khối chỉ mục và một khối dữ liệu.

Cho sinh viên tự chọn mốc khóa, lần theo địa chỉ và tính lại chi phí 8,2 ms.

Có thể sử dụng ví dụ tám mốc khóa để nhắc lại tìm nhị phân trong RAM, qua đó phân biệt số lần so sánh với số lần đọc khối.

Đặt câu hỏi dẫn sang cấu trúc nhiều mức khi chỉ mục không còn nằm vừa trong một khối.

## Trang 5 — Chọn cấu trúc nào cho truy vấn?

*Gộp `lec12-s01-03` và `lec12-s01-04`.*

Đưa sơ đồ các hướng giải quyết theo loại truy vấn. Mỗi hướng có một hình nhỏ và một thao tác đặc trưng.

Giữ các yêu cầu phân tích chi phí, chứng minh, lựa chọn cấu trúc và tài liệu đọc trước.

Sau năm trang, sinh viên nên có thể tự kể lại:

> Bảng có 400 khối liền nhau nên quét toàn bộ cần một lần định vị và 400 lần truyền, tổng cộng 44 ms. Mỗi lượt tìm có ngân sách trung bình 10 ms. Nếu muốn từng lượt nằm trong ngân sách đó và phải định vị riêng cho từng khối, em chỉ đọc được hai khối trọn vẹn. Em có thể dùng một lần đọc để tra chỉ mục và một lần đọc để lấy dữ liệu, với điều kiện chỉ mục đủ nhỏ và cho biết chính xác khối cần tìm. Khi chỉ mục lớn hơn hoặc yêu cầu tìm kiếm thay đổi, em cần nghiên cứu những cấu trúc khác và tính lại chi phí.

Đây là mức hiểu phù hợp để kết thúc một mạch mở đầu về chỉ mục và tìm kiếm ngoài bộ nhớ.

---

# 8. Thứ tự ưu tiên cho lần chỉnh sửa tiếp theo

1. **`lec12-s01-05` — Sửa quan hệ giữa trung bình và phép lấy phần nguyên.** Chọn rõ yêu cầu từng lượt hoặc yêu cầu trung bình. Đây là điểm cần sửa trước hết để bảo đảm tính chính xác toán học.
2. **`lec12-s01-01`, `lec12-s01-05` — Minh họa một lần tra chỉ mục hoàn chỉnh.** Cho sinh viên tự tìm địa chỉ khối từ khóa 268, đọc khối dữ liệu và kiểm tra kết quả 8,2 ms.
3. **`lec12-s01-02`, `lec12-s01-05` — Giải thích định vị và truyền khối.** Bổ sung hình thiết bị lưu trữ, RAM, ba khối liên tiếp và ba khối rời.
4. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04` — Điều chỉnh trình tự.** Đưa bài toán lên đầu, gộp hai danh sách để tạo chỗ cho ví dụ thuật toán.
5. **`lec12-s01-02` — Hoàn thiện hình tìm nhị phân.** Giữ cách đánh số đã có, thêm các giá trị cụ thể và quá trình loại bỏ từng phần của dãy.
6. **`lec12-s01-02`, `lec12-s01-05` — Tổ chức lượt bấm.** Cho sinh viên dự đoán trước khi hiện công thức và đáp án.
7. **`lec12-s01-03`, `lec12-s01-04` — Gắn mỗi tên cấu trúc với một thao tác trực quan.** Dành thuật toán chi tiết và chứng minh cho các mạch tiếp theo.

**Nếu chỉ có thời gian thực hiện một sửa đổi nhỏ và một sửa đổi lớn**, tôi đề nghị sửa ngay câu dẫn của phép lấy phần nguyên ở `lec12-s01-05`, sau đó dành một trang cho sinh viên sử dụng chính hai lần đọc vừa tính được.

Lần thứ nhất đọc chỉ mục, lần thứ hai đọc dữ liệu. Khi đó, sinh viên sẽ thực sự trải nghiệm ý tưởng cốt lõi của bài giảng ngay trong phần mở đầu.

---

# 9. Chấm điểm

So với vòng trước, **Liên kết ví dụ–toán** giảm từ 8,5 xuống 8,0. Việc bổ sung từ “trung bình” ở `lec12-s01-05` có động cơ hợp lý, nhưng làm lộ rõ sự thiếu thống nhất giữa đại lượng cần tính và phép lấy phần nguyên.

**Cân bằng trực giác–chứng minh** giảm từ 7,5 xuống 7,0 vì sinh viên chưa có đủ cơ sở để tự giải thích kết luận hai khối theo cách diễn đạt mới.

Các tiêu chí còn lại giữ nguyên. Ý đồ chung khá rõ, ví dụ số liệu có sức thuyết phục, nhưng khả năng tự kể lại thuật toán vẫn bị hạn chế bởi việc thiếu hình minh họa, thiếu một lần tra chỉ mục hoàn chỉnh và khoảng cách giữa lúc giới thiệu số liệu với lúc sử dụng chúng.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 5,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 6,0 |

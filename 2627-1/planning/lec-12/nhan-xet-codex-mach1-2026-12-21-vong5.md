# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fc891df`; 5 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-21-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Báo cáo dựa trên năm ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến. Trong `mach.md`, cả năm trang đều chưa ghi nhận lượt bấm riêng.*

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Khi dữ liệu nằm ngoài bộ nhớ, việc đọc cả bảng để tìm một bản ghi có thể mất quá nhiều thời gian. Chẳng hạn, bảng `takes` cần phục vụ 100 lượt tìm mỗi giây, nhưng mỗi lần quét hết bảng mất 44 ms, trong khi trung bình mỗi lượt chỉ có 10 ms. Em sẽ học cách tính chi phí đọc dữ liệu, tìm hiểu các cấu trúc chỉ mục giúp giảm số khối cần đọc, rồi lựa chọn cấu trúc phù hợp với từng loại truy vấn.

## 1.2. Các phương pháp và thuật toán

### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-05`

**Ý tưởng.** Đọc lần lượt tất cả các khối của bảng để tìm bản ghi cần thiết.

Em hình dung cách thực hiện như sau.

1. Định vị đến đầu bảng.
2. Đọc lần lượt 400 khối nằm liền nhau.
3. Kiểm tra các bản ghi trong những khối đã đọc.
4. Lặp lại công việc này khi có lượt tìm mới.

Đọc hết bảng thì em không bỏ sót nơi có thể chứa bản ghi. Đây là phương pháp đầu tiên để so sánh với các cách tìm kiếm khác.

Nhược điểm là mỗi lượt tìm đều phải đọc rất nhiều dữ liệu.

Đang tìm bản ghi nào, vì sao phải đọc hết bảng, khi nào có thể dừng sớm và vì sao đọc liên tiếp chỉ cần định vị một lần thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

**Ý tưởng.** Tận dụng thứ tự của dữ liệu để loại bỏ một nửa phạm vi tìm kiếm sau mỗi lần so sánh.

1. Bắt đầu với một dãy phần tử đã sắp xếp.
2. So sánh giá trị cần tìm với phần tử ở giữa.
3. Bỏ đi một nửa dãy.
4. Tiếp tục trên phần còn lại.
5. Trong ví dụ tám phần tử, phạm vi cần xét lần lượt còn tám, bốn, hai và một phần tử. Phần tử cuối cùng vẫn cần được kiểm tra.

So với quét, cách này giúp em bỏ qua nhiều phần tử mà không cần kiểm tra lần lượt từng phần tử.

Em hiểu được vì sao tám phần tử có thể cần tới bốn lần so sánh.

Tuy nhiên, quy tắc chọn nửa cần giữ, cách xử lý khi tìm thấy hoặc không tìm thấy, cách áp dụng trên các khối dữ liệu và số lần định vị tương ứng thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

**Ý tưởng.** Dùng một cấu trúc cho biết cần đọc khối nào để tìm bản ghi.

Em hình dung mình sẽ thực hiện ba việc.

1. Tra thông tin về bản ghi cần tìm trong chỉ mục.
2. Xác định khối cần đọc.
3. Đọc khối đó để tìm bản ghi.

Cách này có thể giúp em tránh đọc cả bảng. Nếu chỉ cần đọc không quá hai khối rời thì em có khả năng đáp ứng yêu cầu thời gian ở trang cuối.

Chỉ mục chứa thông tin gì, làm thế nào tìm được địa chỉ khối từ một khóa cụ thể, đọc bản thân chỉ mục có tốn thời gian hay không và phương pháp này khác tìm nhị phân trực tiếp trên bảng ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-05`).

### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết B+-Tree thuộc phần chỉ mục có thứ tự, hỗ trợ tra cứu điểm, tra cứu khoảng và chèn dữ liệu. Chiều cao của cây là một đại lượng cần nghiên cứu.

Ý tưởng tổ chức cây, cách chọn đường đi, tìm một khoảng khóa, chèn một khóa, lý do chiều cao ảnh hưởng đến chi phí và sự khác biệt với tìm nhị phân thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### Hàm băm, băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

**Ý tưởng.** Dùng hàm băm để xác định thùng tương ứng với một khóa.

1. Lấy khóa cần tìm.
2. Đưa khóa qua hàm băm.
3. Đi đến thùng mà hàm băm chỉ ra.

Việc xác định thùng giúp thu hẹp nơi cần tìm. Tìm nhị phân dựa vào thứ tự và các lần so sánh, còn băm dùng một hàm để xác định đích đến.

Cách tìm tiếp trong thùng, cách xử lý khi nhiều khóa cùng vào một thùng, cách chèn khi thùng đầy, sự khác biệt giữa băm tĩnh và băm mở rộng, bất biến cần chứng minh thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`).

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
- Cộng thêm một để tính cả lần so sánh cuối cùng.

Ví dụ trên trang cho em thấy:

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

### Thời gian có thể dành cho mỗi lượt — `lec12-s01-05`

\[
1\,000/100=10\ \text{ms}
\]

Em lấy thời gian có trong một giây chia cho 100 lượt cần phục vụ. Như vậy trung bình mỗi lượt có 10 ms.

Em dùng con số này để so sánh với 44 ms của phương pháp quét và đánh giá các phương pháp tiếp theo.

Liệu mọi lượt đều bắt buộc phải hoàn thành trong 10 ms hay có thể có lượt nhanh, lượt chậm thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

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

Câu hỏi cuối giúp em hiểu rằng kết quả là **hai khối rời**, và em cần tìm một cấu trúc có thể tìm bản ghi với số lần đọc ít như vậy.

Tuy nhiên, em vẫn có ba thắc mắc.

> Tại sao đọc 400 khối chỉ cần định vị một lần, còn đọc hai khối rời lại phải định vị hai lần?

> Nếu ba khối nằm liền nhau thì có đọc kịp không?

> Hai khối này đều là khối dữ liệu hay có một khối dùng để chứa chỉ mục?

Câu trả lời đầy đủ cho ba câu hỏi trên **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-02`, `lec12-s01-05`).

---

# 2. Đánh giá việc tiếp thu nhận xét lần trước

**Bản chỉnh sửa lần này đã giải quyết tốt hơn cách diễn giải kết quả phép chia ở trang cuối.** Sinh viên hiện có thể biết chính xác số khối rời cần hướng tới. Tuy nhiên, phần minh họa thao tác đọc dữ liệu và cách thực hiện một lần tra chỉ mục vẫn còn thiếu.

So với bản được mô tả trong `nhan-xet-truoc.md`, thay đổi có thể xác nhận rõ nhất tập trung ở `lec12-s01-05`. Những điểm tốt của bốn trang đầu phần lớn đã có từ vòng trước.

## 2.1. Chuyển kết quả 2,4 thành số khối nguyên — Đã thực hiện tốt

**Trang `lec12-s01-05`.**

Bản trước kết thúc phép tính bằng:

\[
10/(4+0{,}1)\approx2{,}4.
\]

Bản hiện tại đã thay bằng:

\[
\left\lfloor10/(4+0{,}1)\right\rfloor=2.
\]

Đây là một chỉnh sửa nhỏ nhưng có giá trị sư phạm rõ rệt.

- Sinh viên biết cách xử lý phần lẻ.
- Kết quả có thể dùng trực tiếp để đặt yêu cầu cho thuật toán.
- Dấu lấy phần nguyên dưới phù hợp với bài toán đếm số lần đọc trọn vẹn.
- Phép tính có một kết luận cụ thể để ghi nhớ.

**Mức hoàn thành rất tốt về mặt biểu diễn toán học.** Nên giữ thay đổi này và bổ sung một dòng giải thích vì sao phải làm tròn xuống.

## 2.2. Thay câu hỏi “vài khối” bằng yêu cầu định lượng — Đã thực hiện tốt

**Trang `lec12-s01-05`.**

Bản trước hỏi:

> Cấu trúc nào chỉ đọc vài khối mỗi lượt?

Bản hiện tại hỏi:

> Cấu trúc nào đọc không quá 2 khối rời mỗi lượt?

Câu hỏi mới tốt hơn ở ba điểm.

1. Sử dụng trực tiếp kết quả vừa tính.
2. Xác định loại khối đang xét là khối rời.
3. Đưa ra một tiêu chí có thể kiểm tra khi học các cấu trúc chỉ mục tiếp theo.

Đây là cải tiến đáng kể nhất về khả năng kết nối phép tính với mục tiêu bài học.

Điểm còn thiếu là sinh viên chưa thấy một phương án cụ thể đạt được yêu cầu này.

## 2.3. Phân biệt đọc liên tiếp và đọc rời — Đã thực hiện một phần

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Bản hiện tại đã đặt hai cách đọc trong cùng một bài toán.

- Đầu trang có “400 khối liền nhau, định vị 1 lần”.
- Cuối trang có “2 khối rời mỗi lượt”.

Việc bổ sung từ “rời” giúp giảm đáng kể nguy cơ hiểu rằng 10 ms chỉ đủ đọc hai khối trong mọi trường hợp.

Tuy nhiên, sinh viên vẫn phải tự suy ra quy tắc tính chi phí. Trang chưa giải thích trực tiếp rằng trong mô hình đang xét, mỗi lần bắt đầu một đoạn đọc mới cần định vị, còn các khối tiếp theo trong cùng đoạn có thể được truyền liên tiếp.

**Mức hoàn thành khá về thuật ngữ, còn thiếu về cơ chế.**

## 2.4. So sánh các phương án với ngân sách 10 ms — Chưa thực hiện đầy đủ

**Trang `lec12-s01-05`.**

Nhận xét trước đề xuất đặt cạnh nhau ba trường hợp.

- Hai khối rời mất 8,2 ms.
- Ba khối rời mất 12,3 ms.
- Ba khối liên tiếp mất 4,3 ms.

Cả ba phép thử vẫn chưa xuất hiện.

Phép lấy phần nguyên giúp sinh viên biết đáp án là hai. Các phép thử trên sẽ giúp sinh viên giải thích vì sao đáp án là hai và khi nào có thể đọc nhiều hơn hai khối.

## 2.5. Làm rõ giả thiết của mô hình — Đã thực hiện một phần nhỏ

**Trang `lec12-s01-05`.**

Trang đã nêu bảng nằm liền nhau, mỗi lượt quét hết và kết quả cuối áp dụng cho khối rời.

Các giả thiết còn thiếu gồm:

- Một thiết bị phục vụ lần lượt các yêu cầu.
- Mỗi lượt phải đọc lại dữ liệu từ thiết bị lưu trữ.
- Chi phí đang xét chỉ gồm I/O.
- Mỗi khối rời trong phép tính cuối cần một lần định vị riêng.
- 10 ms là ngân sách trung bình hay giới hạn đặt cho từng lượt.

Điểm cuối đặc biệt cần lưu ý vì câu hỏi mới sử dụng cụm “mỗi lượt”.

## 2.6. Minh họa tìm kiếm nhị phân — Giữ được cải tiến cũ, chưa bổ sung bước mới

**Trang `lec12-s01-02`.**

Dãy có đánh số lần so sánh vẫn được giữ nguyên:

\[
\underset{1}{8}\to
\underset{2}{4}\to
\underset{3}{2}\to
\underset{4}{1}.
\]

Đây là điểm tốt đã được ghi nhận ở vòng trước. Dãy giúp giải thích số cộng một trong công thức.

Đề xuất tiếp theo của vòng trước là cho tám giá trị cụ thể, tô sáng phần tử giữa và làm mờ những phần tử bị loại. Phần này chưa được thực hiện.

Sinh viên hiện nhìn thấy **số lượng phần tử còn lại**, nhưng chưa nhìn thấy **quyết định khiến số lượng đó giảm đi**.

## 2.7. Minh họa một lần tra chỉ mục hoàn chỉnh — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-05`.**

Sau năm trang, sinh viên vẫn chưa được nhìn thấy:

- Một khóa cụ thể cần tìm.
- Một mục chỉ mục gồm khóa và địa chỉ khối.
- Cách chọn mục thích hợp.
- Đường đi từ chỉ mục đến khối dữ liệu.
- Chi phí đọc bản thân chỉ mục.

Đây tiếp tục là khoảng trống lớn nhất của mạch mở đầu. Việc câu hỏi cuối đã xác định chính xác hai khối càng tạo điều kiện thuận lợi để bổ sung hình minh họa này.

## 2.8. Điều chỉnh trình tự và gộp hai danh sách — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05`.**

Trình tự vẫn là:

> Giới thiệu → Tiên quyết → Mục tiêu → Nội dung → Vấn đề trung tâm.

Sinh viên gặp số liệu ở trang 2, phải đi qua hai danh sách rồi mới biết ở trang 5 mình cần dùng số liệu đó để làm gì.

Hai trang mục tiêu và nội dung vẫn chứa nhiều thuật ngữ trùng nhau. Cụm “nêu giả thiết làm nó hỏng” cũng chưa được sửa để phân biệt tính đúng đắn và hiệu năng.

## 2.9. Tổ chức lượt bấm để sinh viên dự đoán — Chưa thực hiện

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Theo `mach.md`, chưa có lượt bấm riêng cho quá trình tìm nhị phân, dữ kiện bài toán, phép tính và kết luận.

Ở trang cuối, cả bốn dòng công thức và câu hỏi đều xuất hiện cùng lúc. Sinh viên có thể đọc ngay đáp án trước khi tự xác định số lần truyền, số lần định vị hoặc số khối có thể đọc.

---

# 3. Những vấn đề cần sửa trước hết

## 3.1. Giúp sinh viên hiểu vì sao hai khối rời có thể đắt hơn ba khối liền nhau

**Trang `lec12-s01-02`, `lec12-s01-05` — ưu tiên rất cao.**

Hai phép tính quan trọng nhất hiện nay là:

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}
\]

và

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2.
\]

Một sinh viên hoàn toàn có thể tính đúng cả hai mà vẫn chưa hiểu vì sao hệ số của thời gian định vị thay đổi.

Đây là trực giác quan trọng nhất cần hình thành trước khi bắt đầu học các thuật toán tìm kiếm ngoài bộ nhớ.

### Bổ sung quy tắc bằng lời

**Trang `lec12-s01-02`.**

> Trong mô hình này, bắt đầu đọc tại một vị trí mới mất 4 ms để định vị. Sau đó, mỗi khối được truyền liên tiếp mất thêm 0,1 ms.

Đặt công thức tổng quát ngay bên dưới:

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

Nên đặt thành phần định vị trước thành phần truyền để công thức trùng với thứ tự thao tác sinh viên quan sát trên hình.

### Hình đề xuất — Cùng đọc ba khối, mất bao lâu?

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Vẽ hai dãy khối nằm song song.

**Dãy trên gồm ba khối liên tiếp.**

- Ba hình chữ nhật ghi \(B_{17},B_{18},B_{19}\), nằm sát nhau.
- Một mũi tên xanh đi đến \(B_{17}\), ghi “Định vị 4 ms”.
- Một mũi tên cam đi qua cả ba khối, ghi “Truyền 3 khối”.
- Bên dưới ghi:

\[
1\cdot4+3\cdot0{,}1=4{,}3\ \text{ms}.
\]

**Dãy dưới gồm ba khối rời.**

- Ba hình chữ nhật ghi \(B_{17},B_{153},B_{389}\), có khoảng cách rõ ràng.
- Mỗi khối có một mũi tên xanh định vị riêng và một mũi tên cam truyền khối.
- Bên dưới ghi:

\[
3\cdot4+3\cdot0{,}1=12{,}3\ \text{ms}.
\]

Hai kết quả được đặt cạnh mốc 10 ms.

Sinh viên có thể tự rút ra kết luận:

> Cùng đọc ba khối, một cách mất 4,3 ms, cách kia mất 12,3 ms. Muốn tính thời gian, em phải đếm cả số khối được truyền và số lần định vị.

Đây là hình nên ưu tiên bổ sung ngay trong vòng sửa tiếp theo.

## 3.2. Phân biệt ngân sách trung bình và giới hạn từng lượt

**Trang `lec12-s01-05` — ưu tiên rất cao.**

Bản sửa mới làm xuất hiện một điểm cần diễn đạt chặt chẽ hơn.

Từ yêu cầu 100 lượt mỗi giây, trong mô hình phục vụ nối tiếp, ta tính được:

\[
\frac{1\,000}{100}=10\ \text{ms/lượt}.
\]

Đây là ngân sách I/O **trung bình**. Nếu yêu cầu mỗi lượt đều nằm trong 10 ms thì hai lần đọc rời là giới hạn phù hợp.

Tuy nhiên, yêu cầu thông lượng 100 lượt mỗi giây vẫn có thể được đáp ứng khi một số lượt đọc nhiều hơn hai khối.

Chẳng hạn, trong chính mô hình của bài:

- 80 lượt đọc hai khối rời.
- 20 lượt đọc ba khối rời.

Tổng thời gian I/O là:

\[
80\cdot8{,}2+20\cdot12{,}3
=902\ \text{ms}<1\,000\ \text{ms}.
\]

Hệ thống vẫn đủ thời gian I/O cho 100 lượt, dù có 20 lượt đọc ba khối rời.

Vì vậy, câu hỏi cuối hiện tại là một **mục tiêu thiết kế đủ mạnh**, nhưng sinh viên có thể hiểu nhầm đó là điều kiện bắt buộc suy ra từ yêu cầu thông lượng.

### Đề xuất sửa lời dẫn

**Trang `lec12-s01-05`.**

> Giả sử một thiết bị phục vụ nối tiếp, mỗi lượt phải đọc lại dữ liệu và ta chỉ xét thời gian I/O.

Sau phép chia cho 100, ghi:

> Ngân sách trung bình là 10 ms/lượt.

Trước phép lấy phần nguyên, ghi:

> Nếu muốn từng lượt đều nằm trong 10 ms và mỗi khối cần định vị riêng, ta đọc được tối đa bao nhiêu khối?

Sau đó giữ nguyên:

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2.
\]

Cách viết này giữ được sự đơn giản của ví dụ và xác định rõ phạm vi áp dụng của kết quả.

## 3.3. Biến kết quả hai khối thành một lần tra chỉ mục thực sự

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05` — ưu tiên cao nhất về thuật toán.**

Câu hỏi hiện tại đã đủ cụ thể để dẫn đến một hoạt động tương tác rất ngắn.

> Em có hai lần đọc. Em sẽ dùng lần đọc thứ nhất để làm gì?

Sinh viên có thể nghĩ rằng cả hai lần đều dùng để đọc dữ liệu. Đây là thời điểm thích hợp để giới thiệu ý tưởng dành một lần đọc cho thông tin giúp xác định vị trí dữ liệu.

### Hình đề xuất — Tìm đăng ký có khóa 268

Giả sử bổ sung cho ví dụ rằng bảng `takes` được sắp xếp theo một mã đăng ký duy nhất. Mỗi khối dữ liệu có 25 bản ghi.

Vẽ một khối chỉ mục nằm phía trên dãy 400 khối dữ liệu. Chỉ hiển thị một số mục đầu để hình dễ đọc.

```text
Khóa đầu     5    36    70   102   140   172   208   250   300   ...
Địa chỉ      B₁   B₂    B₃   B₄    B₅    B₆    B₇    B₈    B₉    ...
```

Bên dưới, vẽ các khối dữ liệu tương ứng. Ban đầu che nội dung từng khối.

Ghi rõ mỗi mục chỉ mục lưu khóa nhỏ nhất của khối và địa chỉ khối đó.

**Lượt bấm 1 — Đọc chỉ mục.**

Đưa khối chỉ mục vào RAM. Hiện bộ đếm:

> Đã đọc 1 khối · 4,1 ms

**Lượt bấm 2 — Chọn khối dữ liệu.**

Tô sáng hai mốc 250 và 300.

\[
250\le268<300.
\]

Đặt câu hỏi:

> Nếu khóa 268 tồn tại, nó phải nằm trong khối nào?

Sinh viên chọn \(B_8\). Làm mờ những khối còn lại.

**Lượt bấm 3 — Đọc dữ liệu.**

Vẽ mũi tên từ mục \(250\to B_8\) đến khối \(B_8\).

Phóng to khối này, hiển thị một số khóa:

```text
250   253   261   268   275   ...
```

Tô nổi bật 268.

**Lượt bấm 4 — Kiểm tra chi phí.**

Ghi trực tiếp dưới hai khối đã đọc:

\[
\underbrace{4{,}1}_{\text{chỉ mục}}
+
\underbrace{4{,}1}_{\text{dữ liệu}}
=8{,}2\ \text{ms}<10\ \text{ms}.
\]

Sinh viên lúc này có thể tự trả lời câu hỏi ở `lec12-s01-05` và giải thích công dụng của cả hai lần đọc.

### Làm rõ vì sao chỉ mục có thể nằm trong một khối

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Để ví dụ trên có cơ sở, có thể bổ sung giả thiết minh họa nhỏ:

- Một khối chứa 4.096 byte.
- Một mục chỉ mục gồm khóa và địa chỉ chiếm 8 byte.
- Mỗi khối dữ liệu có một mục chỉ mục.
- Tạm bỏ qua phần quản lý khối.

Khi đó:

\[
400\cdot8=3\,200\ \text{byte}<4\,096\ \text{byte}.
\]

Toàn bộ chỉ mục nằm vừa trong một khối.

Điều này giải thích tại sao một lần đọc chỉ mục có thể hướng dẫn sinh viên tìm trong bảng gồm 400 khối.

Kết thúc hình bằng câu hỏi:

> Nếu bảng lớn đến mức chỉ mục cũng chiếm hàng trăm khối, làm thế nào tìm nhanh trong chính chỉ mục?

Đây là cầu nối tự nhiên sang chỉ mục nhiều mức và B+-Tree.

## 3.4. Cho sinh viên nhìn thấy dữ liệu ngoài bộ nhớ

**Trang `lec12-s01-01`, `lec12-s01-02`.**

Tên bài nhấn mạnh dữ liệu ngoài bộ nhớ. Tuy nhiên, cả năm trang chưa có hình phân biệt dữ liệu nằm trên thiết bị lưu trữ với dữ liệu đã được đưa vào RAM.

Một sinh viên quen tìm kiếm trên mảng có thể chưa hiểu vì sao bài này chuyển từ đếm phép so sánh sang đếm lần đọc khối.

### Hình đề xuất

Vẽ ba thành phần từ trái sang phải.

1. **Thiết bị lưu trữ** chứa bảng `takes`, biểu diễn bằng một dãy khối từ \(B_1\) đến \(B_{400}\).
2. **Đường truyền** nối thiết bị với RAM.
3. **RAM** chứa một khối vừa đọc, phóng to thành 25 ô nhỏ đại diện cho 25 bản ghi.

Tô nổi bật một bản ghi trong số 25 bản ghi.

Dùng màu hiện có của bài giảng:

- Mũi tên xanh đến khối cần đọc, ghi “Định vị 4 ms”.
- Mũi tên cam đưa cả khối vào RAM, ghi “Truyền một khối 0,1 ms”.

Bên dưới ghi:

> Muốn kiểm tra một bản ghi chưa có trong RAM, hệ thống phải đọc khối chứa bản ghi ấy.

Giữ nguyên phép tính có dấu ngoặc dưới \(n_r,f_r,b_r\).

Hình này sẽ giải thích ngay mối quan hệ giữa bản ghi, khối, bộ nhớ và chi phí I/O.

---

# 4. Góp ý cụ thể theo từng trang

## `lec12-s01-01` — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

### Điểm tốt

Câu giới thiệu hiện tại rất đáng giữ:

> Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng.

Câu ngắn, dễ hiểu và nói trực tiếp lợi ích của chỉ mục.

### Điểm cần sửa

Sinh viên chưa có lý do định lượng để thấy việc đọc cả bảng là một vấn đề đáng giải quyết. Thông tin học phần chiếm khá nhiều diện tích trong khi câu hỏi tạo động cơ xuất hiện tận trang cuối.

### Đề xuất

Đưa một phần tình huống ở `lec12-s01-05` lên ngay dưới tiêu đề.

> Bảng đăng ký học có 10.000 bản ghi. Mỗi giây cần thực hiện 100 lượt tìm. Đọc cả bảng có kịp không?

Phía dưới đặt hình thu nhỏ của bảng với một khối được tô sáng. Thu gọn thông tin hành chính xuống chân trang.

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

Dãy \(8\to4\to2\to1\) cũng chưa có chú thích phân biệt số phần tử còn xét với số thứ tự lần so sánh.

### Đề xuất minh họa tìm nhị phân

Dùng tám giá trị cũng xuất hiện trong hình chỉ mục đề xuất:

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

Cần ghi rõ đây là số lần so sánh. Nếu cả tám giá trị đã nằm trong RAM thì bốn lần so sánh không làm phát sinh bốn lần đọc thiết bị lưu trữ.

### Đề xuất bổ sung cho phép tính số khối

Đặt câu hỏi ngắn:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Sau đó giới thiệu công thức trong trường hợp các khối được lấp đầy tối đa:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Có thể liên hệ với `lec12-s01-05` để sinh viên hiểu hai cách làm tròn.

- Tính số khối cần chứa hết dữ liệu thì làm tròn lên.
- Tính số khối đọc trọn vẹn trong thời gian cho phép thì làm tròn xuống.

Đây là một cơ hội tốt để củng cố ý nghĩa của ký hiệu toán học bằng tình huống cụ thể.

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

Đây là trang tiến bộ rõ nhất của lần chỉnh sửa này.

Chuỗi suy luận hiện đã tương đối hoàn chỉnh:

> 400 khối → 44 ms mỗi lượt quét → 4.400 ms cho 100 lượt → ngân sách 10 ms/lượt → tối đa hai khối rời trong 10 ms.

Màu của thời gian truyền và định vị được giữ nhất quán từ `lec12-s01-02`. Phép lấy phần nguyên và câu hỏi cuối đã liên kết trực tiếp với nhau.

### Điểm cần sửa

Bốn dòng công thức có hình thức gần như nhau, trong khi chúng đảm nhiệm bốn vai trò khác nhau.

1. Chi phí của phương pháp hiện tại.
2. Tổng nhu cầu phục vụ.
3. Ngân sách thời gian.
4. Giới hạn số lần đọc theo một giả thiết cụ thể.

Sinh viên phải tự phân biệt các vai trò này. Khung màu nổi bật giúp nhận diện bài toán nhưng chưa giúp hình dung quá trình đọc dữ liệu.

### Đề xuất đổi tiêu đề

> **Quét cả bảng có đáp ứng được 100 lượt tìm mỗi giây?**

### Hình đề xuất — Phương án nào nằm trong 10 ms?

Vẽ bốn thanh thời gian ngang cùng tỷ lệ, có một đường thẳng đứng tại 10 ms.

- **Quét 400 khối liên tiếp:** 44 ms.
- **Đọc 3 khối rời:** 12,3 ms.
- **Đọc 2 khối rời:** 8,2 ms.
- **Đọc 3 khối liên tiếp:** 4,3 ms.

Mỗi thanh gồm các đoạn xanh biểu diễn định vị và các đoạn cam biểu diễn truyền.

Đặt hai trường hợp đọc ba khối gần nhau để sinh viên nhìn thấy ảnh hưởng của cách bố trí dữ liệu.

Có thể bổ sung một câu hỏi thảo luận:

> Nếu các khối đều liên tiếp thì trong 10 ms có thể đọc được bao nhiêu khối?

Trong mô hình đang xét:

\[
4+0{,}1k\le10
\quad\Longrightarrow\quad k\le60.
\]

**Hai khối rời hoặc 60 khối liên tiếp** là một kết quả rất đáng nhớ. Nó cho sinh viên thấy vì sao việc bố trí dữ liệu có thể ảnh hưởng mạnh đến lựa chọn thuật toán.

### Đề xuất tổ chức lượt bấm

1. **Hiện bài toán.** Bảng có 400 khối liền nhau, cần phục vụ 100 lượt tìm mỗi giây. Ghi ngắn gọn giả thiết của mô hình.
2. **Cho sinh viên dự đoán.** Quét hết bảng cần bao nhiêu lần định vị và bao nhiêu lần truyền?
3. **Hiện hình và chi phí quét.** Một lần định vị, 400 lần truyền, tổng cộng 44 ms.
4. **Hiện yêu cầu hiệu năng.** So sánh 4.400 ms với 1.000 ms, sau đó đặt **44 ms/lượt** cạnh **10 ms/lượt**.
5. **Đặt bài toán ngược.** Nếu mỗi khối cần định vị riêng, 10 ms đủ cho hai hay ba khối?
6. **Hiện hai thanh thời gian.** Hai khối mất 8,2 ms, ba khối mất 12,3 ms.
7. **Hiện công thức lấy phần nguyên.** Khái quát hóa kết quả sinh viên vừa dự đoán.
8. **Đặt câu hỏi dẫn sang chỉ mục.** Có thể dùng lần đọc thứ nhất để biết chính xác khối dữ liệu cần đọc ở lần thứ hai không?

Thứ tự này cho phép sinh viên hình thành trực giác trước khi nhìn thấy kết quả toán học.

---

# 5. Trực quan hóa tối thiểu cho các phương pháp được giới thiệu

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.**

Mạch 1 là phần mở đầu. Chưa cần triển khai toàn bộ thuật toán chèn, tách nút hoặc chứng minh bất biến tại đây.

Mục tiêu phù hợp là mỗi tên phương pháp gắn với một thao tác sinh viên có thể nhìn thấy và kể lại. Các hình chi tiết hơn có thể xuất hiện ở đầu từng phần chuyên sâu.

## 5.1. B+-Tree — Chọn đường theo các mốc khóa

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

## 5.2. Băm — Tính nơi cần tìm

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

Có thể giữ nguyên số trang và tận dụng những cải tiến đã thực hiện trong hai vòng gần nhất.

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

Cho sinh viên so sánh hai khối rời, ba khối rời và ba khối liên tiếp.

Giữ phép lấy phần nguyên vừa bổ sung, kèm điều kiện mỗi lần đọc cần định vị riêng.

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

# 7. Thứ tự ưu tiên cho lần chỉnh sửa tiếp theo

1. **`lec12-s01-01`, `lec12-s01-05` — Minh họa một lần tra chỉ mục hoàn chỉnh.** Cho sinh viên tự tìm địa chỉ khối từ một khóa cụ thể, đọc khối dữ liệu và kiểm tra kết quả 8,2 ms. Đây là bước trực tiếp nhất để khai thác câu hỏi cuối vừa sửa.
2. **`lec12-s01-02`, `lec12-s01-05` — Giải thích định vị và truyền khối.** Bổ sung hình ba khối liên tiếp và ba khối rời để sinh viên tự đếm số lần định vị.
3. **`lec12-s01-05` — Làm rõ giả thiết và ý nghĩa của ngân sách 10 ms.** Phân biệt thông lượng trung bình với mục tiêu thời gian cho từng lượt. Giữ phép lấy phần nguyên hiện tại.
4. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04` — Điều chỉnh trình tự.** Đưa bài toán lên đầu, gộp hai danh sách để tạo chỗ cho ví dụ thuật toán.
5. **`lec12-s01-02` — Hoàn thiện hình tìm nhị phân.** Giữ cách đánh số đã có, thêm các giá trị cụ thể và quá trình loại bỏ từng phần của dãy.
6. **`lec12-s01-02`, `lec12-s01-05` — Tổ chức lượt bấm.** Cho sinh viên dự đoán trước khi hiện công thức và đáp án.
7. **`lec12-s01-03`, `lec12-s01-04` — Gắn mỗi tên cấu trúc với một thao tác trực quan.** Dành thuật toán chi tiết và chứng minh cho các mạch tiếp theo.

**Nếu chỉ thực hiện được một thay đổi lớn trong vòng tới, tôi đề nghị dành một trang cho sinh viên sử dụng chính hai lần đọc vừa tính được.** Lần thứ nhất đọc chỉ mục, lần thứ hai đọc dữ liệu. Khi đó, sinh viên sẽ thực sự trải nghiệm ý tưởng cốt lõi của bài giảng ngay trong phần mở đầu.

---

# 8. Chấm điểm

So với vòng trước, **Từ lý thuyết đến thuật toán** tăng từ 5,5 lên 6,0 nhờ kết quả hai khối nguyên và câu hỏi định lượng rõ ràng ở `lec12-s01-05`. Sinh viên đã có một tiêu chí cụ thể để đánh giá phương pháp tìm kiếm.

**Liên kết ví dụ–toán** giữ ở mức 8,5. Việc thay kết quả 2,4 bằng phép lấy phần nguyên là cải tiến tốt, nhưng sinh viên vẫn chưa thể tự giải thích đầy đủ quy tắc định vị và phạm vi áp dụng của giới hạn hai khối.

**Ý đồ của mạch** khá rõ nhưng còn thiếu bước minh họa cách chỉ mục giải quyết bài toán. **Hiểu trực quan thuật toán**, **Trực quan hóa** và **Mạch dẫn dắt** chưa có thay đổi đáng kể so với vòng trước.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 5,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 6,0 |

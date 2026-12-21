# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-zz-codex-frozen.html` tại `c1bf9a0` cộng thay đổi chưa commit; 6 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-21-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 6 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Bài 12, mạch 1
## Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

*Báo cáo dựa trên sáu ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi dùng `cac-mach-khac.md` để xác định vai trò của phần mở đầu trong toàn bài. Bản trực tuyến không truy cập được trong phiên này. Cả sáu trang trong `mach.md` đều chưa ghi nhận lượt bấm riêng.*

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em cần tìm một bản ghi trong bảng đăng ký học có 400 khối dữ liệu, với yêu cầu phục vụ 100 lượt tìm mỗi giây. Nếu đọc hết bảng thì mất 44 ms, trong khi trung bình mỗi lượt chỉ có 10 ms. Bài học bắt đầu bằng việc giới thiệu công dụng của chỉ mục, nhắc lại cách tính chi phí đọc dữ liệu, giới thiệu các phương pháp tìm kiếm rồi đặt câu hỏi làm thế nào để tìm được bản ghi trong thời gian cho phép.

## 1.2. Các phương pháp và thuật toán

### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

**Ý tưởng:** Biết trước khối nào cần đọc sẽ giúp em tìm bản ghi mà không phải đọc cả bảng.

Em hiểu cách làm ở mức khái quát như sau.

1. Nhận khóa của bản ghi cần tìm.
2. Dùng chỉ mục để biết khối cần đọc.
3. Đọc khối đó và tìm bản ghi.

Cách này có thể tiết kiệm thời gian vì em chỉ phải đọc một phần nhỏ của bảng.

Chỉ mục chứa thông tin gì, từ khóa làm thế nào tìm được địa chỉ khối, bản thân việc tra chỉ mục cần bao nhiêu lần đọc và làm sao biết bản ghi không tồn tại — **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-04b`, `lec12-s01-05`).

### Hàm băm — `lec12-s01-02`

**Ý tưởng:** Dùng khóa để xác định thùng chứa dữ liệu.

Em lấy khóa, đưa qua hàm băm và nhận được số hiệu thùng cần đến. Nhờ đó, em có thể thu hẹp nơi cần tìm.

Khác với việc chỉ nói rằng chỉ mục cho biết nơi cần đọc, ở đây em biết thêm rằng có thể tính nơi đó từ khóa.

Cách tính cụ thể, quan hệ giữa thùng và khối, cách tìm bản ghi trong thùng khi nhiều khóa cùng đi vào một thùng — **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

**Ý tưởng:** Trên dữ liệu đã sắp xếp, mỗi lần so sánh với phần tử giữa giúp loại bỏ khoảng một nửa phạm vi tìm kiếm.

1. Xét dãy phần tử đã sắp xếp.
2. So sánh khóa cần tìm với phần tử giữa.
3. Giữ lại phía còn có khả năng chứa khóa.
4. Lặp lại cho đến khi tìm thấy hoặc không còn phần tử để xét.

Với tám phần tử, trong trường hợp lâu nhất em lần lượt phải xét phạm vi gồm tám, bốn, hai rồi một phần tử.

Khác với hàm băm, em thu hẹp phạm vi tìm kiếm qua nhiều lần so sánh và cần dữ liệu có thứ tự.

Khi tìm trên bảng `takes`, em phải so với phần tử giữa hay đọc khối giữa, mỗi lần so sánh có cần đọc đĩa hay không, cách xác định nửa nào cần giữ khi một khối chứa nhiều bản ghi — **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-04b`

**Ý tưởng:** Đọc lần lượt toàn bộ các khối để tìm bản ghi.

1. Định vị đến đầu bảng.
2. Đọc khối đầu tiên.
3. Tiếp tục đọc các khối liền nhau.
4. Trong trường hợp minh họa, đọc hết 400 khối.

Cách này có thể tìm được bản ghi vì mọi khối đều được kiểm tra. Khác với tìm nhị phân, em không loại bỏ trước một nửa số khối.

Vì sao khi tìm theo khóa chính lại tính cả 400 khối, trường hợp nào có thể dừng sớm và thời gian quét trung bình là bao nhiêu — **không rút ra được từ trang chiếu** (`lec12-s01-04b`).

### Đọc hai khối rời và đọc 60 khối liền nhau — `lec12-s01-04b`, `lec12-s01-05`

**Ý tưởng:** Thời gian đọc phụ thuộc cả vào số khối và số lần phải định vị.

- Với hai khối rời, em định vị đến khối thứ nhất, truyền khối đó, rồi định vị lại và truyền khối thứ hai.
- Với 60 khối liền nhau, em định vị một lần rồi truyền liên tiếp 60 khối.

Cả hai cách đều nằm trong ngân sách 10 ms. Em thấy có thể đọc nhiều khối hơn đáng kể nếu các khối nằm liền nhau.

Tuy nhiên, em chưa biết **phải chọn hai khối nào hoặc đoạn 60 khối nào để chắc chắn tìm được bản ghi**. Cách biến hai phương án đọc này thành một thuật toán tìm kiếm — **không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).

### Những phương pháp được giới thiệu trong mục tiêu và nội dung

Các trang `lec12-s01-03`, `lec12-s01-04` cho em biết những gì sẽ được học tiếp theo.

- **Phép chọn.** Em đoán việc tìm một bản ghi theo khóa chính là một ví dụ. Định nghĩa phép chọn và cách xử lý khi có nhiều bản ghi thỏa điều kiện — **không rút ra được từ trang chiếu** (`lec12-s01-04`).
- **Chỉ mục có thứ tự và B+-Tree.** Em biết cây dùng để tra cứu một điểm, một khoảng và có thể chèn dữ liệu. Cách chọn nhánh, tìm bản ghi, duyệt khoảng, chèn và vai trò của chiều cao cây — **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).
- **Băm tĩnh và băm mở rộng.** Em biết cả hai sử dụng ý tưởng ánh xạ khóa vào thùng. Chúng khác nhau ở đâu, làm gì khi thùng đầy và cần duy trì bất biến nào — **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`).
- **Bitmap Index.** Em biết có thể thực hiện truy vấn bằng phép toán bitmap. Mỗi bit đại diện cho gì, cách kết hợp các điều kiện và cách lấy bản ghi kết quả — **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).
- **Chỉ mục đảo.** Em biết có thao tác trộn danh sách đảo. Danh sách chứa gì, cách trộn từng bước và sự khác biệt với bitmap — **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

## 1.3. Các công thức chính

### Hàm băm \(h(v)\) — `lec12-s01-02`

- \(v\) là khóa cần tìm.
- \(h\) là hàm băm.
- \(h(v)\) cho biết thùng tương ứng với khóa.

Em dùng kết quả để xác định nơi cần tìm. Cách tính ra một số hiệu thùng cụ thể — **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Số lần so sánh tối đa khi tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2 s\rfloor+1
\]

- \(s\) là số phần tử đã sắp xếp.
- Logarit cơ số hai liên quan đến số lần chia đôi phạm vi tìm kiếm.
- Dấu lấy phần nguyên giữ lại số nguyên không vượt quá kết quả.
- Cộng thêm một vì phần tử cuối cùng vẫn cần được kiểm tra.

Ví dụ trên trang cho em thấy:

\[
\underset{1}{8}\rightarrow
\underset{2}{4}\rightarrow
\underset{3}{2}\rightarrow
\underset{4}{1}.
\]

Có ba lần thu hẹp phạm vi và bốn lần so sánh. Em dùng kết quả để ước lượng số lần so sánh trong trường hợp xấu nhất.

Vì sao công thức vẫn đúng khi số phần tử không phải lũy thừa của hai và làm thế nào đổi số lần so sánh thành thời gian đọc dữ liệu — **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Thời gian truyền và định vị — `lec12-s01-02`, `lec12-s01-04b`

\[
t_T=0{,}1\ \text{ms},\qquad t_S=4\ \text{ms}.
\]

- \(t_T\) là thời gian truyền một khối, được tô màu cam.
- \(t_S\) là thời gian định vị, được tô màu xanh.

Từ biểu đồ ở trang 5, em hiểu rằng cần cộng thời gian của các lần định vị và thời gian truyền các khối.

Định vị cụ thể là thao tác gì, khối được truyền từ đâu đến đâu, trường hợp dữ liệu đã có trong bộ nhớ thì còn phải tính những chi phí nào — **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-04b`).

### Số khối của bảng `takes` — `lec12-s01-02`

\[
\underbrace{10\,000}_{n_r}/
\underbrace{25}_{f_r}
=\underbrace{400}_{b_r}.
\]

- \(n_r\) là tổng số bản ghi.
- \(f_r\) là số bản ghi trong một khối.
- \(b_r\) là số khối của bảng.

Em chia 10.000 bản ghi cho 25 bản ghi mỗi khối, được 400 khối. Em dùng số này để tính chi phí quét toàn bộ bảng.

Cách tính khi phép chia không hết — **không rút ra được từ trang chiếu** (`lec12-s01-02`).

### Chi phí quét toàn bộ bảng — `lec12-s01-04b`

\[
4+400\cdot0{,}1=44\ \text{ms}.
\]

Em mất 4 ms để định vị một lần. Sau đó em truyền 400 khối liền nhau, mỗi khối mất 0,1 ms, tổng thời gian truyền là 40 ms.

Cộng hai phần lại được 44 ms. Thanh thời gian vượt xa vạch 10 ms nên nếu lần nào cũng quét hết bảng thì không đáp ứng được yêu cầu.

### Ngân sách thời gian trung bình — `lec12-s01-04b`, `lec12-s01-05`

\[
1\,000/100=10\ \text{ms}.
\]

Một giây có 1.000 ms. Hệ thống phải phục vụ 100 truy vấn trong khoảng thời gian đó, nên trung bình mỗi truy vấn được sử dụng 10 ms.

Em dùng kết quả làm mốc so sánh các phương án đọc.

Vì sao có thể chia toàn bộ thời gian của một giây cho các truy vấn, hệ thống có phục vụ song song hay không và 10 ms có phải thời hạn bắt buộc của từng truy vấn hay không — **không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).

### Chi phí đọc hai khối rời — `lec12-s01-04b`, `lec12-s01-05`

\[
2(4+0{,}1)=8{,}2\ \text{ms}\le10\ \text{ms}.
\]

Mỗi khối cần một lần định vị và một lần truyền, tổng cộng 4,1 ms. Đọc hai khối như vậy mất 8,2 ms, còn dư 1,8 ms.

Em dùng kết quả này để nhận ra rằng một cách tìm kiếm chỉ cần đọc hai khối rời sẽ đáp ứng được ngân sách thời gian trong ví dụ.

### Chi phí đọc 60 khối liền nhau — `lec12-s01-04b`, `lec12-s01-05`

\[
4+60\cdot0{,}1=10\ \text{ms}\le10\ \text{ms}.
\]

Em định vị một lần mất 4 ms, còn 6 ms để truyền dữ liệu. Với mỗi khối mất 0,1 ms, em có thể truyền 60 khối.

Kết quả vừa chạm vạch 10 ms.

Em có thể tự tính ngược để kiểm tra hai con số 2 và 60. Tuy nhiên, lý do chọn hai trường hợp này để thiết kế một thuật toán tìm bản ghi và quan hệ giữa giới hạn từng lượt với yêu cầu trung bình — **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### Điều em còn thắc mắc nhất sau sáu trang

> Em đã biết đọc hai khối rời mất 8,2 ms. Nhưng nếu chỉ được đọc hai khối trong số 400 khối, làm sao em biết phải đọc hai khối nào?

Đây là câu hỏi mà em muốn bài giảng giúp em trả lời tiếp theo.

---

# 2. Đánh giá việc tiếp thu nhận xét lần trước

**Bản hiện tại có tiến bộ rõ rệt về trực quan hóa chi phí I/O và độ chính xác của lập luận toán học.** Việc bổ sung `lec12-s01-04b` và viết lại `lec12-s01-05` đã giải quyết được hai vấn đề quan trọng của bản năm trang.

Khoảng trống lớn nhất còn lại là sinh viên đã nhìn thấy chi phí của một phương án tìm kiếm tốt nhưng chưa nhìn thấy phương án đó hoạt động như thế nào.

## 2.1. Phân biệt ngân sách trung bình với giới hạn từng lượt — Đã thực hiện tốt, còn thiếu một bước giải thích

**Trang `lec12-s01-05`.**

Bản trước sử dụng phép tính

\[
\left\lfloor\frac{10}{4+0{,}1}\right\rfloor=2
\]

rồi đặt câu hỏi về số khối trung bình. Nhận xét trước đã chỉ ra rằng số khối trung bình có thể là số thập phân.

Bản hiện tại đã bỏ phép lấy phần nguyên này và viết:

> Đủ nếu mỗi truy vấn đọc tối đa 2 khối rời hay 60 khối liền nhau.

Đây là một cách sửa hợp lý. Từ **“đủ”** có ý nghĩa toán học quan trọng. Nếu từng truy vấn đều dùng không quá 10 ms I/O thì trung bình cũng không vượt quá 10 ms.

Hai bất đẳng thức phía dưới kiểm tra trực tiếp hai điều kiện đủ đó.

Điểm còn thiếu là sinh viên phải tự nhận ra chiều suy luận này. Câu hỏi cuối vẫn dùng cụm “với trung bình 10 ms”, chưa diễn đạt rõ mục tiêu là **không quá** 10 ms.

**Đánh giá:** Đã khắc phục lỗi lập luận chính của vòng trước. Cần thêm một câu chuyển để sinh viên hiểu tại sao từ yêu cầu trung bình lại xét giới hạn từng lượt.

## 2.2. Biểu đồ so sánh các phương án với ngân sách 10 ms — Đã thực hiện rất tốt

**Trang `lec12-s01-04b`.**

Đây là cải tiến có giá trị nhất của lần chỉnh sửa này.

Nhận xét trước đề nghị sử dụng các thanh thời gian cùng tỷ lệ, chia màu theo chi phí định vị và truyền, có vạch dọc tại 10 ms. Bản hiện tại đã thực hiện được cả ba.

Ba thanh biểu diễn ba tình huống rất dễ phân biệt.

- Quét toàn bộ 400 khối mất 44 ms, vượt xa ngân sách.
- Đọc hai khối rời mất 8,2 ms, nằm trong ngân sách.
- Đọc 60 khối liền nhau mất 10 ms, vừa chạm giới hạn.

Đặc biệt, hình cho thấy đọc 60 khối liền nhau chỉ lâu hơn đọc hai khối rời 1,8 ms. Đây là một kết quả có sức gợi mở lớn đối với sinh viên quen đánh giá thuật toán bằng số phần tử được truy cập.

Việc chọn 60 khối liền nhau thay cho ba khối liền nhau như đề xuất cũ cũng có ưu điểm. Sinh viên nhìn thấy ngay khả năng tận dụng hết ngân sách thời gian.

Tuy nhiên, hình chưa có cặp so sánh **cùng số khối, khác cách bố trí**. Hai trường hợp ba khối rời và ba khối liền nhau vẫn hữu ích để giải thích nguyên nhân của sự chênh lệch.

**Đánh giá:** Hoàn thành rất tốt mục tiêu so sánh thời gian. Còn có thể nâng cao khả năng giúp sinh viên tự đếm số lần định vị.

## 2.3. Tách tình huống thực tế khỏi câu hỏi trung tâm — Đã thực hiện tốt

**Trang `lec12-s01-04b`, `lec12-s01-05`.**

Bản trước tập trung nhiều phép tính với các vai trò khác nhau trên cùng một trang.

Bản hiện tại đã chia thành hai bước.

1. Giới thiệu hệ đăng ký môn học và so sánh các phương án đọc.
2. Kiểm tra hai điều kiện đủ và đặt câu hỏi lựa chọn cấu trúc.

Tên tình huống cụ thể và việc bổ sung thông tin “mỗi truy vấn tìm một bản ghi theo khóa chính” giúp sinh viên hiểu rõ hơn loại truy vấn đang xét.

Có hai điểm cần điều chỉnh.

- Vạch 10 ms xuất hiện trên `lec12-s01-04b` trước khi phép tính tạo ra con số này xuất hiện ở `lec12-s01-05`.
- Phép tính 8,2 ms được trình bày hai lần, trong khi phép tính cho thấy 100 lượt quét cần 4.400 ms đã biến mất khỏi mạch mở đầu.

**Đánh giá:** Việc tách trang là hợp lý. Cần sắp xếp lại vai trò các phép tính giữa hai trang.

## 2.4. Giải thích định vị, truyền khối và quan hệ với RAM — Đã thực hiện một phần

**Trang `lec12-s01-02`, `lec12-s01-04b`.**

Biểu đồ mới đã giúp hai đại lượng \(t_S\) và \(t_T\) có ý nghĩa trực quan hơn. Sinh viên có thể nhìn thấy chi phí định vị chiếm phần lớn thời gian khi đọc hai khối rời.

Tuy nhiên, vẫn chưa có hình thể hiện:

- Dữ liệu đang nằm ở đâu.
- Một khối gồm những gì.
- Khối được chuyển vào RAM như thế nào.
- Vì sao đọc một đoạn liên tiếp chỉ cần định vị một lần trong mô hình đang xét.

Hiện tại, sinh viên có thể đọc đúng biểu đồ nhưng chưa chắc tự vẽ được biểu đồ cho một trường hợp mới.

**Đánh giá:** Tiến bộ đáng kể về biểu diễn thời gian, chưa hoàn thành phần giải thích thao tác vật lý.

## 2.5. Làm rõ giả thiết của mô hình — Đã thực hiện một phần

**Trang `lec12-s01-04b`, `lec12-s01-05`.**

Bản hiện tại đã nêu rõ:

- Bảng gồm 400 khối liền nhau.
- Có 100 truy vấn mỗi giây.
- Mỗi truy vấn tìm một bản ghi theo khóa chính.
- Có sự khác biệt giữa đọc rời và đọc liền nhau.

Các giả thiết còn thiếu gồm:

- Một thiết bị phục vụ các yêu cầu I/O nối tiếp.
- Chỉ tính thời gian I/O.
- Các khối đang tính chi phí đều cần được đọc từ thiết bị lưu trữ.
- Trường hợp quét được minh họa là quét hết bảng.
- Mỗi đoạn đọc rời cần một lần định vị riêng.

Đây là những giả thiết cần thiết để hiểu đúng phạm vi áp dụng của các con số 44 ms, 8,2 ms và 10 ms.

## 2.6. Minh họa một lần tra chỉ mục hoàn chỉnh — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-04b`, `lec12-s01-05`.**

Đề xuất quan trọng nhất về trực giác thuật toán vẫn còn nguyên giá trị.

Bản hiện tại đã có thời gian của hai lần đọc, nhưng chưa cho thấy:

- Khóa cụ thể cần tìm.
- Nội dung một mục chỉ mục.
- Cách chọn địa chỉ khối.
- Đường đi từ chỉ mục đến dữ liệu.
- Cách xác nhận tìm thấy hoặc không tìm thấy.
- Chi phí của chính thao tác đọc chỉ mục.

Thanh 8,2 ms hiện là một phương án đọc giả định. Sinh viên chưa có bằng chứng trực quan rằng một cấu trúc dữ liệu cụ thể có thể thực hiện việc tìm kiếm bằng đúng hai lần đọc đó.

## 2.7. Hoàn thiện minh họa tìm kiếm nhị phân — Chưa thực hiện thêm

**Trang `lec12-s01-02`.**

Dãy có đánh số lần so sánh vẫn được giữ lại và có ích.

\[
\underset{1}{8}\rightarrow
\underset{2}{4}\rightarrow
\underset{3}{2}\rightarrow
\underset{4}{1}.
\]

Tám giá trị cụ thể, phần tử giữa được chọn và những phần tử bị loại vẫn chưa xuất hiện.

Sinh viên nhìn thấy số lượng phần tử giảm đi nhưng chưa nhìn thấy quyết định tạo ra sự thay đổi đó.

## 2.8. Đưa tình huống lên đầu và gộp hai danh sách — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-04b`.**

Trình tự hiện tại là:

> Giới thiệu → Tiên quyết → Mục tiêu → Nội dung → Tình huống → Vấn đề trung tâm.

Tình huống đã có một trang riêng nhưng vẫn xuất hiện sau hai danh sách dài.

Sinh viên gặp các con số 10.000, 25, 400, 4 và 0,1 ở trang 2, sau đó phải đi qua 12 mục liệt kê ở trang 3 và trang 4 mới biết cần sử dụng chúng để giải quyết vấn đề gì.

Cụm “nêu giả thiết làm nó hỏng” ở `lec12-s01-03` cũng chưa được sửa.

## 2.9. Tổ chức lượt bấm và gắn tên phương pháp với thao tác — Chưa thực hiện

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-04b`, `lec12-s01-05`.**

Theo `mach.md`, cả sáu trang đều chưa có lượt bấm riêng.

Sinh viên nhìn thấy đồng thời dữ kiện, phép tính và kết quả. Ở trang cuối, kết luận còn xuất hiện trước phần tính toán.

B+-Tree, băm tĩnh, băm mở rộng, bitmap và chỉ mục đảo vẫn chủ yếu được giới thiệu bằng tên gọi.

---

# 3. Những vấn đề cần sửa trước hết

## 3.1. Biến thanh 8,2 ms thành một lần tìm bản ghi thực sự

**Trang `lec12-s01-01`, `lec12-s01-04b`, `lec12-s01-05` — ưu tiên cao nhất.**

Sau lần chỉnh sửa này, vấn đề lớn nhất đã chuyển từ việc giải thích con số hai khối sang việc giải thích **công dụng của hai lần đọc**.

Tôi đề nghị đặt câu hỏi ngay sau khi thanh 8,2 ms xuất hiện.

> Em có thể đọc hai khối. Lần đọc thứ nhất cần cho em biết điều gì để lần đọc thứ hai lấy được bản ghi?

Sau đó cho sinh viên thực hiện một lần tra cứu cụ thể.

### Hình đề xuất — Tìm đăng ký có mã 268

Dùng bảng `takes` với 10.000 bản ghi và 400 khối như hiện tại. Bổ sung giả thiết minh họa rằng mỗi đăng ký có một mã duy nhất và dữ liệu được xếp tăng dần theo mã.

Vẽ hai tầng.

**Tầng trên là một khối chỉ mục.** Mỗi mục lưu mã nhỏ nhất của một khối dữ liệu và địa chỉ khối đó.

```text
Mã đầu khối     5    36    70   102   140   172   208   250   300   ...
Địa chỉ         B₁   B₂    B₃    B₄    B₅    B₆    B₇    B₈    B₉   ...
```

**Tầng dưới là dãy 400 khối dữ liệu.** Chỉ vẽ một số khối tiêu biểu, các khối còn lại được biểu diễn bằng dấu ba chấm.

Ghi rõ rằng trong ví dụ này, toàn bộ 400 mục chỉ mục nằm vừa trong một khối riêng và chưa có trong RAM.

### Lượt bấm 1 — Đọc chỉ mục

Đưa khối chỉ mục vào RAM.

Hiện bộ đếm:

> Đã đọc một khối · 4,1 ms

Đặt câu hỏi:

> Mã 268, nếu tồn tại, nằm ở khối nào?

### Lượt bấm 2 — Chọn khối dữ liệu

Tô sáng hai mốc 250 và 300.

\[
250\le268<300.
\]

Tô đậm địa chỉ \(B_8\) và làm mờ các khối khác.

Giải thích rằng các khối trước \(B_8\) chứa mã nhỏ hơn 250, còn từ \(B_9\) trở đi chứa mã từ 300 trở lên.

Sinh viên vừa thực hiện một bước tìm kiếm, vừa có thể tự giải thích vì sao việc loại bỏ các khối còn lại là đúng.

### Lượt bấm 3 — Đọc bản ghi

Vẽ mũi tên từ mục \(250\rightarrow B_8\) xuống khối \(B_8\).

Phóng to một phần nội dung của khối.

```text
250    253    261    268    275    ...
```

Tô nổi bật 268.

Hiện bộ đếm:

> Đã đọc hai khối · 8,2 ms

### Lượt bấm 4 — Nối thuật toán với biểu đồ thời gian

Đổi nhãn thanh “2 khối rời” trên `lec12-s01-04b` thành:

> Đọc chỉ mục → Đọc dữ liệu

Đặt phép tính ngay dưới hình.

\[
\underbrace{4{,}1}_{\text{đọc chỉ mục}}
+
\underbrace{4{,}1}_{\text{đọc dữ liệu}}
=8{,}2\ \text{ms}<10\ \text{ms}.
\]

Lúc này, từng thành phần của công thức tương ứng với một thao tác sinh viên vừa thực hiện.

### Lượt bấm 5 — Thử một khóa không tồn tại

Thay mã cần tìm bằng 269. Cho biết 268 và 275 là hai mã liên tiếp trong khối.

Sinh viên vẫn chọn \(B_8\), đọc khối và kết luận không có mã 269.

Đây là bước rất có ích để phân biệt việc xác định khối có khả năng chứa bản ghi với việc xác nhận bản ghi thực sự tồn tại.

### Vì sao 400 mục chỉ mục có thể nằm vừa trong một khối?

**Trang `lec12-s01-05`.**

Có thể ghi chú nhỏ dưới hình với các giả thiết minh họa:

- Một khối chứa 4.096 byte.
- Một mục chỉ mục chiếm 8 byte.
- Tạm bỏ qua phần quản lý khối.

\[
400\cdot8=3\,200\ \text{byte}<4\,096\ \text{byte}.
\]

Câu hỏi tiếp theo rất tự nhiên:

> Nếu chính chỉ mục cũng lớn đến mức chiếm hàng trăm khối thì tìm trong chỉ mục bằng cách nào?

Ví dụ này chuẩn bị trực tiếp cho chỉ mục thưa và chỉ mục nhiều mức ở `lec12-s03-01`. Về sau, `lec12-s06-03b` còn quay lại đúng chi phí 8,2 ms với một cấu trúc thực tế hơn, khi ba mức trên của B+-Tree đã nằm trong bộ nhớ.

Mạch mở đầu chỉ cần cho sinh viên trải nghiệm được một trường hợp đơn giản và hiểu rõ giả thiết của nó.

---

## 3.2. Đặt ngân sách thời gian trước khi so sánh các phương án

**Trang `lec12-s01-04b`, `lec12-s01-05` — ưu tiên rất cao.**

Hiện tại, sinh viên nhìn thấy vạch 10 ms và hai kết quả 44 ms, 8,2 ms ở trang 5. Sang trang 6 mới biết 10 ms đến từ đâu.

Nên tổ chức lại theo thứ tự suy luận của người giải bài toán.

### Bước 1. Xác định yêu cầu

Trên `lec12-s01-04b`, ngay dưới câu mô tả tình huống, thêm một dòng:

> Giả sử một thiết bị đọc lần lượt các yêu cầu. Ta chỉ tính thời gian I/O của các khối chưa có trong RAM.

Sau đó hỏi:

> Mỗi giây phải tìm 100 lần. Trung bình mỗi lần được sử dụng bao nhiêu thời gian đọc đĩa?

Hiện:

\[
\frac{1\,000\ \text{ms}}{100\ \text{truy vấn}}
=10\ \text{ms/truy vấn}.
\]

Bây giờ mới vẽ vạch dọc trên biểu đồ.

### Bước 2. Kiểm tra phương án quen thuộc

Đổi nhãn thanh đầu tiên thành **“Quét hết 400 khối”**.

\[
4+400\cdot0{,}1=44\ \text{ms}.
\]

Bổ sung một dòng ngắn:

\[
100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}.
\]

Phép tính này từng có ở bản trước và nên được khôi phục. Nó trực tiếp giải thích vì sao hệ thống không theo kịp yêu cầu nếu lần nào cũng quét hết bảng.

### Bước 3. Đặt bài toán ngược

> Nếu muốn từng lượt đều dùng không quá 10 ms I/O, ta đọc được bao nhiêu khối?

Cho sinh viên dự đoán trước khi hiện hai thanh còn lại.

Trình tự mới tạo thành một chuỗi suy luận rõ ràng:

> Yêu cầu phục vụ → Ngân sách thời gian → Chi phí hiện tại → Phương án cần tìm.

---

## 3.3. Làm rõ ý nghĩa của hai giới hạn 2 và 60

**Trang `lec12-s01-05` — ưu tiên cao.**

Hai phép tính hiện tại chứng minh rằng đọc hai khối rời và 60 khối liền nhau đều nằm trong ngân sách. Để sinh viên tự tìm ra hai con số này, nên bổ sung bước tính ngược.

### Trường hợp mỗi khối cần định vị riêng

\[
\begin{aligned}
2\cdot4{,}1&=8{,}2\ \text{ms}\le10\ \text{ms},\\
3\cdot4{,}1&=12{,}3\ \text{ms}>10\ \text{ms}.
\end{aligned}
\]

Sinh viên thấy ngay vì sao dừng ở hai khối.

### Trường hợp đọc một đoạn liên tiếp

\[
\underbrace{10-4}_{\text{thời gian còn lại để truyền}}
=6\ \text{ms}.
\]

\[
6/0{,}1=60\ \text{khối}.
\]

Hai cách tính này giúp sinh viên tự suy ra kết quả thay vì chỉ kiểm tra những con số được cung cấp sẵn.

### Câu chữ đề xuất cho trang cuối

> **Mục tiêu chung:** Trung bình mỗi truy vấn dùng không quá 10 ms I/O.
>
> Một cách bảo đảm mục tiêu này là thiết kế sao cho từng truy vấn đều dùng không quá 10 ms.
>
> Với ngân sách đó, ta có thể đọc tối đa hai khối rời hoặc một đoạn gồm 60 khối liên tiếp.
>
> **Câu hỏi:** Làm thế nào tìm được một bản ghi trong 400 khối với chi phí như vậy?

Cần giữ từ “một cách” để tránh khiến sinh viên hiểu hai giới hạn này là điều kiện bắt buộc đối với mọi thuật toán.

### Một phản ví dụ ngắn để kiểm tra sự hiểu biết

Nếu muốn giải thích thêm về trung bình, có thể dành một lượt bấm ở `lec12-s01-05` cho năm truy vấn lần lượt đọc:

\[
2,\quad2,\quad2,\quad3,\quad3
\]

khối rời.

Trung bình mỗi truy vấn đọc 2,4 khối và mất:

\[
2{,}4\cdot4{,}1=9{,}84\ \text{ms}.
\]

Hai truy vấn vượt 10 ms nhưng chi phí trung bình vẫn nằm trong ngân sách.

Ví dụ này chỉ cần xuất hiện khi giảng viên muốn kiểm tra cách hiểu từ “đủ”. Không cần đưa thêm vào phần trình bày chính nếu trang đã đầy.

---

# 4. Cải thiện trực giác từ dữ liệu đến chi phí I/O

## 4.1. Cho sinh viên nhìn thấy một khối dữ liệu

**Trang `lec12-s01-02`.**

Trang này đã làm tốt việc gắn ký hiệu với số liệu bằng dấu ngoặc dưới. Nên giữ nguyên phần đó và bổ sung hình giải thích ý nghĩa của một khối.

### Hình đề xuất

Vẽ ba thành phần từ trái sang phải.

1. **Thiết bị lưu trữ** chứa bảng `takes`, biểu diễn bằng dãy \(B_1,B_2,\ldots,B_{400}\).
2. **Đường truyền** từ thiết bị lưu trữ sang RAM.
3. **RAM** chứa một khối vừa được đọc, phóng to thành 25 ô nhỏ, xếp thành năm hàng và năm cột.

Tô nổi bật một bản ghi trong 25 bản ghi.

Dùng đúng màu hiện tại của bài.

- Mũi tên xanh đi đến khối cần đọc, ghi “Định vị 4 ms”.
- Mũi tên cam đưa cả khối vào RAM, ghi “Truyền một khối 0,1 ms”.

Bên dưới ghi:

> Muốn kiểm tra một bản ghi chưa có trong RAM, hệ thống cần đọc khối chứa bản ghi ấy.

Sau đó mới hiện:

\[
\underbrace{10\,000}_{\text{bản ghi}}
/
\underbrace{25}_{\text{bản ghi mỗi khối}}
=
\underbrace{400}_{\text{khối}}.
\]

Hình này giải thích đồng thời tên bài, đơn vị đọc dữ liệu và lý do phải chuyển từ đếm phép so sánh sang đếm lần đọc khối.

## 4.2. Giúp sinh viên tự xác định hệ số của thời gian định vị

**Trang `lec12-s01-02`, `lec12-s01-04b`.**

Nên thêm một quy tắc bằng lời trước khi đưa ra các phép tính.

> Trong mô hình này, bắt đầu đọc một đoạn mới mất 4 ms để định vị. Mỗi khối được truyền tiếp mất thêm 0,1 ms.

### Hình đề xuất — Cùng đọc ba khối, mất bao lâu?

Vẽ hai dãy khối song song.

**Dãy trên gồm ba khối liền nhau.**

```text
       ↓ định vị
     [ B17 ][ B18 ][ B19 ]
       └──── truyền ────┘
```

Một lần định vị, ba lần truyền.

\[
4+3\cdot0{,}1=4{,}3\ \text{ms}.
\]

**Dãy dưới gồm ba khối rời.**

```text
       ↓             ↓             ↓
     [ B17 ]       [ B153 ]      [ B389 ]
```

Ba lần định vị, ba lần truyền.

\[
3\cdot4+3\cdot0{,}1=12{,}3\ \text{ms}.
\]

Câu hỏi dành cho sinh viên:

> Cả hai cách đều đọc ba khối. Vì sao một cách kịp trong 10 ms còn cách kia thì không?

Nên đặt hình này ở `lec12-s01-02` để giữ cho biểu đồ ba thanh hiện tại ở `lec12-s01-04b` được gọn.

Mạch 2 đã có công thức tổng quát và hình so sánh 400 khối liền với 400 khối rải rác ở `lec12-s02-03`. Vì vậy, mạch mở đầu chỉ cần giúp sinh viên hình thành quy tắc đếm bằng một ví dụ nhỏ.

## 4.3. Tinh chỉnh biểu đồ mới

**Trang `lec12-s01-04b`.**

Biểu đồ hiện tại có tỷ lệ đúng và nên giữ nguyên tỷ lệ đó.

Có một hạn chế thị giác nhỏ. Trên trục 0–50 ms, phần truyền 0,1 ms của mỗi khối rời chỉ rộng khoảng hai điểm ảnh. Khi chiếu trong lớp, sinh viên có thể thấy hai đoạn xanh gần như nối liền nhau và bỏ qua hai lần truyền.

Đề xuất:

- Giữ nguyên ba thanh thời gian cùng tỷ lệ.
- Đặt phía trên thanh hai khối rời hai dấu ngoặc nhỏ, mỗi dấu ghi “4,1 ms”.
- Thêm một hình phóng to có chú thích “Một lần đọc rời”, gồm đoạn xanh 4 ms và đoạn cam 0,1 ms.
- Ghi số lần định vị và truyền bên cạnh tên mỗi thanh.
- Đổi nhãn trên vạch đứt thành “Ngân sách trung bình 10 ms/lượt”.

Như vậy, sinh viên vẫn so sánh được độ dài chính xác của các thanh và nhìn thấy cấu tạo bên trong của một lần đọc.

---

# 5. Cải thiện cách giới thiệu thuật toán

## 5.1. Cho sinh viên thực hiện bốn lần so sánh

**Trang `lec12-s01-02`.**

Dùng tám khóa cụ thể, chẳng hạn:

```text
5    36    70    102    140    172    208    250
```

Yêu cầu tìm 250. Quy ước chọn phần tử giữa bên trái khi số phần tử còn lại là số chẵn.

- **Lần 1:** Tô sáng 102. Vì 250 lớn hơn 102, làm mờ bốn phần tử đầu.
- **Lần 2:** Tô sáng 172. Loại tiếp 140 và 172.
- **Lần 3:** Tô sáng 208. Loại 208.
- **Lần 4:** Tô sáng 250. Xác nhận tìm thấy.

Dưới mỗi trạng thái ghi số phần tử còn xét **trước lần so sánh**, lần lượt là 8, 4, 2, 1.

Sau đó hiện công thức đang có.

\[
\lfloor\log_2 8\rfloor+1=4.
\]

Dòng kết luận nên được giữ trên màn hình:

> Ba lần thu hẹp phạm vi, bốn lần so sánh. Phần tử cuối cùng vẫn phải được kiểm tra.

Thêm một chú thích rất quan trọng đối với bài này.

> Nếu cả tám khóa đã nằm trong RAM, bốn lần so sánh không cần thêm lần đọc đĩa nào.

Chú thích này chuẩn bị cho sinh viên hiểu sự khác biệt giữa tìm nhị phân trong một khối đã được đọc và tìm nhị phân trên nhiều khối ở mạch 2.

## 5.2. Gắn mỗi phương pháp với một thao tác có thể nhìn thấy

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Không cần đưa toàn bộ thuật toán chèn, tách nút, xử lý tràn và chứng minh bất biến vào mạch mở đầu. Các nội dung này đã có vị trí riêng trong những mạch tiếp theo.

Tuy nhiên, sinh viên nên có một hình dung ban đầu về từng phương pháp.

### B+-Tree — Chọn đường theo các mốc khóa

Vẽ một nút gốc chứa hai mốc 140 và 250, bên dưới có ba nút lá nối với nhau.

- Tìm 268, tô sáng đường từ gốc đến lá phải.
- Tìm khoảng 208–268, tô sáng đường đến lá giữa rồi đi sang lá phải.

Chú thích:

> Tìm một khóa bằng cách đi xuống cây. Tìm một khoảng bằng cách đi tiếp qua các lá.

### Băm — Tính nơi cần tìm

Vẽ bốn thùng đánh số từ 0 đến 3.

Cho khóa 268 đi qua hộp “Lấy phần dư khi chia cho 4”, sau đó vẽ mũi tên đến thùng 0.

Đưa tiếp khóa 272 vào cùng thùng.

Đặt câu hỏi:

> Nếu thùng 0 đầy thì chèn khóa tiếp theo vào đâu?

Bên cạnh có hai hình nhỏ.

- Băm tĩnh giữ số thùng chính cố định và có thể nối thêm khối tràn.
- Băm mở rộng có thể tách thùng và điều chỉnh bảng địa chỉ.

Sinh viên sẽ hiểu ngay vấn đề khiến hai phương pháp khác nhau.

### Bitmap và chỉ mục đảo — Hai cách kết hợp điều kiện

Có thể dùng trực tiếp ví dụ ba tài liệu xuất hiện về sau ở `lec12-s05-07`.

Yêu cầu tìm tài liệu chứa cả hai từ `data` và `clean`.

**Hình bitmap:**

```text
Tài liệu     1   2   3

data         1   1   0
clean        1   0   1
             ─────────
Cả hai       1   0   0
```

Tô nổi bật cột thứ nhất.

**Hình danh sách đảo:**

```text
data       [1, 2]
clean      [1, 3]
Chung      [1]
```

Đánh dấu hai con trỏ đang chỉ số 1 và tô sáng kết quả chung.

Đặt hai hình cạnh nhau. Sinh viên nhìn thấy cùng một truy vấn và cùng một kết quả, với hai cách biểu diễn dữ liệu khác nhau.

Đây là mức trực giác phù hợp cho phần giới thiệu. Thuật toán trộn danh sách đầy đủ có thể dành cho mạch 5.

---

# 6. Góp ý về trình tự và vai trò từng trang

## `lec12-s01-01` — Đưa câu hỏi tạo động cơ lên đầu

Câu giới thiệu hiện tại rất đáng giữ.

> Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng.

Đề nghị bổ sung ngay dưới tiêu đề:

> Bảng đăng ký học có 10.000 bản ghi. Mỗi giây cần tìm 100 lần. Đọc cả bảng có kịp không?

Thu gọn thông tin hành chính xuống vùng dưới của trang.

Sinh viên sẽ có một câu hỏi cụ thể để mang theo khi đọc các ký hiệu ở trang tiếp theo.

## `lec12-s01-02` — Ưu tiên kiến thức cần dùng ngay

Trang hiện tại đồng thời giới thiệu khối, hàm băm, tìm kiếm nhị phân, ký hiệu kích thước bảng và thời gian I/O.

Nên ưu tiên ba nội dung:

1. Một khối chứa 25 bản ghi.
2. Bảng gồm 400 khối.
3. Định vị và truyền khối tốn bao nhiêu thời gian.

Phần tìm nhị phân và hàm băm có thể được giới thiệu bằng lượt bấm riêng hoặc chuyển sang trang tổng quan phương pháp.

Có thể bổ sung câu hỏi kiểm tra ngắn:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Khi các khối được lấp đầy tối đa, trừ khối cuối có thể chưa đầy:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Điều này giúp sinh viên hiểu vì sao số khối dùng để chứa dữ liệu cần được làm tròn lên.

## `lec12-s01-03` — Viết mục tiêu dưới dạng câu hỏi

Các động từ “tính”, “tra cứu”, “chèn”, “chứng minh”, “chọn” đều phù hợp và có thể đánh giá được.

Điểm khó đối với người mới học là các yêu cầu chứng minh xuất hiện khi sinh viên chưa biết cấu trúc đó hoạt động như thế nào.

Đề xuất viết lại:

1. **Đọc dữ liệu tốn bao lâu?** Tính chi phí quét và tìm nhị phân từ số lần định vị và truyền khối.
2. **Tìm một khóa hoặc một khoảng khóa thế nào?** Tra cứu, chèn trên B+-Tree và chứng minh cận chiều cao.
3. **Có thể tính trực tiếp nơi cần tìm không?** Tra cứu, chèn trên băm tĩnh và băm mở rộng, chứng minh bất biến.
4. **Kết hợp nhiều điều kiện thế nào?** Thực hiện phép toán bitmap, trộn danh sách đảo và tính chi phí.
5. **Nên chọn cấu trúc nào?** So sánh chi phí và xác định các điều kiện bảo đảm tính đúng đắn, hiệu năng.

Đặc biệt nên thay cụm “nêu giả thiết làm nó hỏng”. Một phương pháp có thể trả lời sai khi vi phạm giả thiết về thứ tự, hoặc vẫn trả lời đúng nhưng chạy chậm khi dữ liệu phân bố kém. Hai tình huống này cần được phân biệt.

## `lec12-s01-04` — Biến mục lục thành sơ đồ lựa chọn

Trang mục lục có ích cho việc điều hướng và cung cấp tài liệu đọc trước. Tuy nhiên, cỡ chữ và tiêu đề lớn hơn đáng kể so với các trang xung quanh, trong khi nội dung lặp lại nhiều tên vừa xuất hiện ở trang trước.

Đề nghị gộp hai trang `lec12-s01-03` và `lec12-s01-04` thành một sơ đồ có câu hỏi chung:

> Với truy vấn này, cần đọc những khối nào và mất bao lâu?

Bên dưới chia thành bốn nhánh.

- **Một khóa** → B+-Tree hoặc băm.
- **Một khoảng khóa** → B+-Tree.
- **Nhiều điều kiện trên thuộc tính** → Bitmap.
- **Tìm theo từ khóa** → Chỉ mục đảo.

Mỗi nhánh có một hình nhỏ thể hiện thao tác đặc trưng đã đề xuất ở mục 5.2.

Các nhánh cùng dẫn đến một ô cuối:

> Tính chi phí → Kiểm tra giả thiết → Chọn cấu trúc.

Giữ liên kết điều hướng và thông tin đọc trước ở chân trang. Ghi chú rằng đây là các hướng lựa chọn tiêu biểu.

Sơ đồ này cũng tạo sự liên kết với cây lựa chọn cấu trúc xuất hiện ở `lec12-s06-03`.

## `lec12-s01-04b` — Giữ biểu đồ, thay đổi thứ tự xuất hiện

Đây là trang nên giữ lại gần như toàn bộ thiết kế hiện tại.

Đề xuất tổ chức theo lượt bấm:

1. Hiện tình huống và giả thiết.
2. Hỏi sinh viên thời gian trung bình có thể dành cho một truy vấn.
3. Hiện phép chia và vạch 10 ms.
4. Hỏi số lần định vị và truyền khi quét hết bảng.
5. Hiện thanh 44 ms.
6. Hỏi đọc hai khối rời có kịp không.
7. Hiện thanh 8,2 ms.
8. Hỏi nếu chỉ định vị một lần thì còn truyền được bao nhiêu khối.
9. Hiện thanh 60 khối liền nhau.

Sinh viên sẽ có cơ hội dự đoán, tính toán và tự kiểm tra bằng hình.

## `lec12-s01-05` — Dành diện tích cho thuật toán

Khung màu nền hiện tại nhấn mạnh được vấn đề trung tâm, nhưng phần lớn nội dung trong khung đang nhắc lại những con số đã xuất hiện ở trang trước.

Sau khi chuyển phép tính ngân sách sang `lec12-s01-04b`, có thể dùng diện tích còn lại để minh họa hai lần đọc chỉ mục và dữ liệu.

Giữ câu hỏi cuối dưới dạng mở rộng:

> Khi chỉ mục lớn hơn một khối hoặc dữ liệu thay đổi, làm thế nào vẫn tìm được bản ghi với chi phí trung bình không quá 10 ms?

Câu hỏi này giúp sinh viên có lý do tiếp tục học các cấu trúc ở những mạch sau.

---

# 7. Phương án tổ chức lại trong đúng sáu trang

Có thể giữ nguyên số trang của bản hiện tại và phân bổ lại nội dung để tạo chỗ cho một lần thực hiện thuật toán.

### Trang 1 — Đọc cả bảng có kịp không?

*Phát triển từ `lec12-s01-01`.*

Giới thiệu bảng đăng ký học, 10.000 bản ghi và yêu cầu 100 lượt tìm mỗi giây. Giữ câu giới thiệu công dụng của chỉ mục.

### Trang 2 — Một lần đọc dữ liệu tốn bao lâu?

*Phát triển từ `lec12-s01-02`.*

Hình thiết bị lưu trữ, RAM, 25 bản ghi mỗi khối, 400 khối, thời gian định vị và truyền.

So sánh ba khối liền nhau với ba khối rời.

### Trang 3 — Với 10 ms, ta đọc được bao nhiêu khối?

*Phát triển từ `lec12-s01-04b` và phần tính toán của `lec12-s01-05`.*

Tính ngân sách trung bình, quét toàn bộ bảng, hiển thị biểu đồ ba thanh hiện tại.

Kết thúc bằng câu hỏi:

> Chỉ được đọc hai khối rời, em sẽ dùng lần đọc thứ nhất để làm gì?

### Trang 4 — Chỉ mục giúp tìm đúng khối như thế nào?

*Dùng diện tích có được khi gộp `lec12-s01-03` và `lec12-s01-04`.*

Minh họa tìm mã 268 bằng một khối chỉ mục và một khối dữ liệu. Cho sinh viên chọn mốc khóa, lần theo địa chỉ, kiểm tra bản ghi và tính lại 8,2 ms.

### Trang 5 — Từ tìm kiếm quen thuộc đến tìm kiếm trên khối

*Phát triển từ phần tiên quyết của `lec12-s01-02`.*

Minh họa tìm nhị phân trên tám giá trị cụ thể, phân biệt số lần so sánh với số lần đọc khối. Nhắc lại hàm băm bằng một ví dụ ánh xạ khóa vào thùng.

Đặt câu hỏi:

> Nếu mỗi bước tìm nhị phân đều phải đọc một khối mới thì đọc ít khối hơn có chắc nhanh hơn không?

Đây là câu hỏi dẫn trực tiếp sang nội dung của mạch 2.

### Trang 6 — Chọn cấu trúc nào cho truy vấn?

*Gộp `lec12-s01-03` và `lec12-s01-04`, giữ câu hỏi trung tâm của `lec12-s01-05`.*

Sơ đồ các hướng lựa chọn theo loại truy vấn, mỗi hướng có một thao tác minh họa. Giữ mục tiêu phân tích chi phí, chứng minh, lựa chọn cấu trúc và tài liệu đọc trước.

Kết thúc bằng việc nhắc lại câu hỏi xuyên suốt toàn bài:

> Với bảng 400 khối, cấu trúc nào đáp ứng được 100 lượt tìm mỗi giây và cần những giả thiết gì?

Sau sáu trang, sinh viên nên tự kể lại được:

> Bảng đăng ký học gồm 400 khối. Quét hết bảng mất 44 ms, trong khi mỗi lượt tìm chỉ có ngân sách trung bình 10 ms. Đọc hai khối rời mất 8,2 ms. Nếu chỉ mục đủ nhỏ và cho biết địa chỉ khối cần tìm, em có thể dùng lần đọc thứ nhất để tra địa chỉ và lần đọc thứ hai để kiểm tra bản ghi. Khi chỉ mục lớn hơn, dữ liệu thay đổi hoặc truy vấn cần nhiều bản ghi, em phải nghiên cứu các cấu trúc khác và tính lại chi phí.

Đây là mức hiểu phù hợp để kết thúc phần mở đầu.

---

# 8. Thứ tự ưu tiên cho lần chỉnh sửa tiếp theo

1. **`lec12-s01-04b`, `lec12-s01-05` — Minh họa một lần tra chỉ mục hoàn chỉnh.** Biến hai lần đọc mất 8,2 ms thành hai thao tác có mục đích cụ thể.
2. **`lec12-s01-04b`, `lec12-s01-05` — Hoàn thiện lập luận về ngân sách.** Đưa phép tính 10 ms lên trước biểu đồ, bổ sung giả thiết và phân biệt điều kiện đủ cho từng lượt với yêu cầu trung bình.
3. **`lec12-s01-02` — Giải thích khối, RAM và định vị.** Cho sinh viên tự đếm số lần định vị khi đọc ba khối liền nhau và ba khối rời.
4. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04` — Đưa tình huống lên đầu, gộp hai danh sách.** Tạo chỗ cho ví dụ thuật toán mà vẫn giữ sáu trang.
5. **`lec12-s01-02` — Minh họa quá trình tìm nhị phân.** Thêm tám giá trị cụ thể, phần tử giữa và phạm vi bị loại.
6. **`lec12-s01-02`, `lec12-s01-04b`, `lec12-s01-05` — Tổ chức lượt bấm.** Cho sinh viên dự đoán trước khi xuất hiện phép tính và kết luận.
7. **`lec12-s01-03`, `lec12-s01-04` — Gắn mỗi tên cấu trúc với một thao tác trực quan.** Dành thuật toán đầy đủ và chứng minh cho các mạch chuyên sâu.

**Nếu chỉ thực hiện một sửa đổi lớn trong vòng tới, tôi đề nghị cho sinh viên dùng chính hai lần đọc mà biểu đồ mới đã minh họa.** Đây là cách tận dụng tốt nhất thành quả của lần chỉnh sửa hiện tại.

# 9. Chấm điểm

So với lần nhận xét trước:

- **Ý đồ của mạch** giữ ở mức 8,5. Tình huống thực tế rõ hơn, nhưng sinh viên chưa tự kể lại được đầy đủ cách đi từ khóa cần tìm đến bản ghi.
- **Hiểu trực quan thuật toán** tăng từ 5,5 lên 6,5. Hai kiểu đọc đã có hình minh họa, còn thiếu đường đi qua chỉ mục.
- **Mạch dẫn dắt** tăng từ 6,5 lên 7,5. Tách tình huống và vấn đề trung tâm là cải tiến tốt, nhưng ngân sách xuất hiện trước lời giải thích và hai danh sách vẫn ngắt quãng ví dụ.
- **Trực quan hóa** tăng từ 5,0 lên 8,0. Biểu đồ mới là một cải tiến lớn, đặc biệt ở cách dùng chung trục thời gian và màu sắc.
- **Liên kết ví dụ–toán** tăng từ 8,0 lên 8,5. Các phép tính chính đã có hình tương ứng và lập luận về hai khối đã được sửa. Một số giả thiết và cách suy ra giới hạn vẫn cần giải thích.
- **Cân bằng trực giác–chứng minh** tăng từ 7,0 lên 8,0. Hai bất đẳng thức kiểm tra điều kiện đủ hợp lý, còn thiếu bước để sinh viên tự suy ra kết quả.
- **Từ lý thuyết đến thuật toán** tăng từ 6,0 lên 6,5. Sinh viên đã có mục tiêu thiết kế cụ thể nhưng chưa thực hiện được một lần tra cứu bằng chỉ mục.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 6,5 |

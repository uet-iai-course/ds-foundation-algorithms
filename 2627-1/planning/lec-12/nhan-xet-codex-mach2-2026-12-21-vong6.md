# Nhận xét của Codex: mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 6 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach2-2026-12-21-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mô hình chi phí I/O và phép chọn" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 6 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-04). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Mạch 2. Mô hình chi phí I/O và phép chọn

*Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ*

Báo cáo dựa trên sáu ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web để kiểm tra thêm. Tệp `mach.md` không có dấu ⟨bấm k⟩, nên những nhận xét về trình tự xuất hiện chỉ giới hạn ở những gì có thể xác nhận từ trạng thái cuối của mỗi trang.

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em muốn biết khi tìm một bản ghi trong bảng dữ liệu lưu trên đĩa, quét lần lượt hay tìm nhị phân sẽ nhanh hơn, vì đọc ít khối hơn vẫn có thể tốn nhiều thời gian hơn. Em học cách tính thời gian đọc dữ liệu, thử hai cách tìm trên bảng bốn khối rồi xem kết quả có thay đổi khi bảng lớn lên 400 khối hay không. Cuối cùng, em xem cách tìm nhanh hơn có đáp ứng được yêu cầu 100 lượt mỗi giây và có thể bỏ sót bản ghi trong những trường hợp nào.

*(`lec12-s02-00` đến `lec12-s02-07`)*

### 1.2. Các phương pháp và cách chúng hoạt động

#### A. Đọc liên tục và đọc rải rác — `lec12-s02-03`

**Ý tưởng.** Đọc nhiều khối liền nhau trong cùng một lượt giúp tiết kiệm thời gian định vị.

Em nhìn hai hàng khối trong hình và hiểu được hai cách đọc.

- **Đọc liên tục.** Định vị đến khối đầu tiên, đọc khối đó rồi đọc tiếp các khối bên cạnh cho đến khi đủ 400 khối.
- **Đọc rải rác.** Định vị đến một khối, đọc khối đó, rồi định vị đến khối tiếp theo. Cứ như vậy cho đến khi đọc đủ 400 khối.

Cả hai cách đều lấy được lượng dữ liệu như nhau. Cách thứ hai chậm hơn nhiều vì phải định vị 400 lần.

Tuy nhiên, định vị cụ thể là thao tác gì, một khối dữ liệu được truyền từ đâu đến đâu và khi nào nhiều khối được tính chung một lần định vị thì **không rút ra được từ trang chiếu** (`lec12-s02-03`).

#### B. Phép chọn — `lec12-s02-04`

**Ý tưởng.** Lấy tất cả bản ghi thỏa mãn một điều kiện cho trước.

Trong ví dụ này, em làm như sau.

1. Xác định điều kiện cần tìm là mã giảng viên bằng 76766.
2. Tìm bản ghi có mã đó trong bảng giảng viên.
3. Lấy bản ghi được đánh dấu ở khối 4.

Em hiểu quét tuyến tính và tìm nhị phân là hai cách thực hiện cùng một phép chọn.

Hình chỉ vẽ các mã. Bản ghi mà em thực sự nhận được gồm những gì, tại sao tìm thấy một bản ghi là có thể dừng dù phép chọn yêu cầu lấy mọi bản ghi thỏa điều kiện thì **không rút ra được từ trang chiếu** (`lec12-s02-04`) nếu em chưa biết tính duy nhất của khóa chính.

#### C. Quét tuyến tính — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Đọc lần lượt các khối từ đầu bảng và kiểm tra các bản ghi trong từng khối.

Em lần theo đường mũi tên phía trên hình.

1. Đọc khối 1, kiểm tra ba mã, chưa thấy 76766.
2. Đọc tiếp khối 2, vẫn chưa thấy.
3. Đọc khối 3, mã lớn nhất mới là 76543.
4. Đọc khối 4, gặp 76766 ngay ở bản ghi đầu tiên.

Cách này tìm được kết quả vì em lần lượt kiểm tra mọi khối cho đến nơi chứa bản ghi cần tìm. Em đọc bốn khối liên tục nên chỉ phải định vị một lần.

Nếu mã cần tìm không tồn tại, em có được dừng trước khi đọc hết bảng đã sắp xếp hay không và căn cứ vào đâu để dừng thì **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`).

#### D. Tìm nhị phân trên khối — `lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`

**Ý tưởng.** Tận dụng việc bảng đã xếp theo mã để đọc một khối ở giữa và loại bỏ những khối chắc chắn không chứa kết quả.

Em kể lại được quá trình tìm 76766.

1. Ban đầu có bốn khối. Em đọc khối 2.
2. Mã lớn nhất trong khối 2 là 33456. Mã cần tìm lớn hơn nên em bỏ khối 2 và cả khối 1 ở phía trước.
3. Còn khối 3 và khối 4. Em đọc khối 3.
4. Mã lớn nhất trong khối 3 là 76543. Mã cần tìm vẫn lớn hơn nên em bỏ khối 3.
5. Em đọc khối 4 và tìm thấy 76766.

Em hiểu vì sao được bỏ qua khối 1 dù chưa đọc nó. Bảng đã xếp tăng dần theo mã nên các mã ở khối 1 còn nhỏ hơn các mã ở khối 2.

Khác với quét tuyến tính, tìm nhị phân có thể bỏ qua những khối chưa đọc. Sau mỗi lần đọc, em phải so sánh rồi mới quyết định đọc khối nào tiếp theo.

Nhưng nếu thầy đổi mã cần tìm, em chưa chắc tự làm được. Những quy tắc sau **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`).

- Khi có hai khối giữa, em chọn khối nào?
- Nếu mã cần tìm nhỏ hơn mã đầu tiên trong khối vừa đọc thì em làm gì?
- Nếu mã cần tìm nằm giữa mã đầu và mã cuối nhưng không có trong khối thì em làm gì?
- Khi nào em được kết luận rằng mã không tồn tại?

Em còn một thắc mắc về chi phí. Ba khối mà tìm nhị phân đọc trong ví dụ cũng nằm sát nhau, lần lượt là 2, 3, 4. Em hiểu phải chờ so sánh mới biết khối tiếp theo, nhưng vì sao mỗi lần như vậy lại phải trả đủ thời gian định vị thì **không rút ra được từ trang chiếu** (`lec12-s02-03`, `lec12-s02-05`).

#### E. Hai tình huống tìm nhị phân gặp vấn đề — `lec12-s02-07`

**Tìm theo tên.** Em thấy các tên Mozart, Einstein, Katz, Crick không được xếp theo thứ tự chữ cái. Khi đọc một tên ở giữa, em không biết có thể bỏ những khối bên trái hay bên phải.

**Tìm bản ghi nằm trong khối tràn.** Em thấy mã 32222 lẽ ra thuộc khối 2, nhưng khối này đã đầy. Bản ghi được đặt ở một khối khác. Nếu chỉ kiểm tra khối 2, em sẽ báo không có dù bản ghi vẫn tồn tại.

Em hiểu được hai nguyên nhân làm cách tìm vừa học có thể thất bại. Cách tìm đúng trong từng tình huống, đặc biệt là cách biết cần kiểm tra khối tràn nào, **không rút ra được từ trang chiếu** (`lec12-s02-07`).

### 1.3. Em hiểu các công thức như thế nào?

#### Công thức 1. Tổng thời gian I/O — `lec12-s02-03`

\[
b\,t_T+S\,t_S
\]

Em hiểu thời gian đọc dữ liệu gồm hai khoản.

- \(b\) là số khối được truyền.
- \(t_T\) là thời gian truyền một khối, bằng 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian của một lần định vị, bằng 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu, được tô màu cam.
- \(S\,t_S\) là tổng thời gian định vị, được tô màu xanh.

Em cộng hai khoản để tính tổng thời gian đọc, rồi dùng kết quả để so sánh các cách đọc.

\[
\frac{4}{0{,}1}=40
\]

Một lần định vị mất thời gian bằng truyền 40 khối.

Với 400 khối liền nhau, em mất 40 ms truyền dữ liệu và 4 ms định vị.

\[
400\cdot0{,}1+1\cdot4=44\ \mathrm{ms}.
\]

Với 400 khối rải rác, em vẫn mất 40 ms truyền dữ liệu nhưng mất tới 1 600 ms định vị.

\[
400\cdot0{,}1+400\cdot4=1\,640\ \mathrm{ms}.
\]

Hai đơn giá trên là giả định riêng của ví dụ hay đặc điểm chung của mọi thiết bị lưu trữ thì **không rút ra được từ trang chiếu** (`lec12-s02-03`).

#### Công thức 2. Chi phí tìm mã 76766 — `lec12-s02-05`

Quét tuyến tính đọc bốn khối và định vị một lần.

\[
0{,}4+4=4{,}4\ \mathrm{ms}.
\]

Tìm nhị phân đọc ba khối và định vị ba lần.

\[
0{,}3+12=12{,}3\ \mathrm{ms}.
\]

Em lấy thời gian tìm nhị phân trừ thời gian quét.

\[
12{,}3-4{,}4=8-0{,}1=7{,}9\ \mathrm{ms}.
\]

Em hiểu tìm nhị phân tiết kiệm một lần truyền khối, được 0,1 ms, nhưng phải định vị thêm hai lần, mất 8 ms. Cuối cùng tìm nhị phân chậm hơn 7,9 ms.

Em phải tự ghép hai dòng phép tính với tên hai thuật toán dựa vào số khối đã đọc trên trang trước.

#### Công thức 3. Chi phí quét trong trường hợp xấu nhất — `lec12-s02-06`

Từ hai dòng đầu của bảng, em ghép được công thức

\[
T_{\text{quét}}=t_S+b_r t_T.
\]

- \(b_r\) là tổng số khối của bảng.
- Trong trường hợp xấu nhất, em phải truyền toàn bộ các khối đó.
- Vì các khối liền nhau nên em chỉ định vị một lần.

Em phân biệt được \(b_r\) và \(b\). Một số cho biết bảng lớn bao nhiêu, số còn lại cho biết thuật toán thực sự đọc bao nhiêu khối.

#### Công thức 4. Số lần đọc và thời gian tìm nhị phân — `lec12-s02-06`

\[
\text{Số lần đọc}\leq\lfloor\log_2 b_r\rfloor+1.
\]

Em hiểu hàng số phía trên cho biết số khối còn phải xét trước mỗi lần đọc. Những số nhỏ phía dưới giúp em đếm lần đọc thứ mấy.

Với bốn khối,

\[
4\to2\to1.
\]

Em đếm được ba lần đọc, đúng với ví dụ tìm 76766.

Với 400 khối,

\[
400\to200\to100\to50\to25\to12\to6\to3\to1.
\]

Em đếm được chín lần đọc.

Em cũng thấy 400 nằm giữa hai lũy thừa liên tiếp của 2.

\[
2^8=256\leq400<512=2^9.
\]

Vì vậy, lấy phần nguyên của logarithm cơ số 2 được 8, cộng thêm 1 được 9.

Nhìn dãy số, em hiểu tám lần thu hẹp đưa vùng tìm kiếm xuống còn một khối và em vẫn phải đọc khối cuối cùng đó.

Mỗi lần đọc riêng gồm một lần định vị và một lần truyền khối. Em nhân thời gian một lần đọc với số lần đọc tối đa để tính giới hạn trên của thời gian tìm.

\[
T_{\text{nhị phân}}
\leq(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Em kiểm tra được kết quả 3 và 9 bằng cách đếm. Tuy nhiên, tại sao từ 25 khối còn nhiều nhất 12 khối, vì sao luôn có thể làm tròn xuống và lập luận nào dẫn tới công thức tổng quát thì **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Công thức 5. Vì sao kết quả đổi chiều? — `lec12-s02-06`

Với bốn khối, quét nhanh hơn 7,9 ms.

Với 400 khối, quét mất

\[
400\cdot0{,}1+4=44\ \mathrm{ms}.
\]

Tìm nhị phân trong trường hợp cần chín lần đọc mất

\[
9\cdot(0{,}1+4)=36{,}9\ \mathrm{ms}.
\]

Em phải tính ngược lại để hiểu dòng cuối.

\[
36{,}9-44=32-39{,}1=-7{,}1\ \mathrm{ms}.
\]

- 32 ms là thời gian cho tám lần định vị tăng thêm.
- 39,1 ms là thời gian tiết kiệm được nhờ tránh truyền 391 khối.
- Kết quả âm cho biết tìm nhị phân nhanh hơn quét 7,1 ms khi so sánh hai trường hợp xấu nhất.

Em hiểu khi bảng lớn lên, số khối tránh đọc được có thể đủ để bù cho những lần định vị tăng thêm.

Tên `takes` chỉ bảng gì, vì sao chuyển sang bảng này và đang tìm theo khóa nào thì **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Công thức 6. Ngân sách thời gian cho mỗi lượt tìm — `lec12-s02-07`

\[
1\,000/100=10\ \mathrm{ms}.
\]

Một giây có 1 000 ms. Nếu cần thực hiện 100 lượt tìm nối tiếp trong một giây thì trung bình mỗi lượt có 10 ms.

Một lần đọc riêng mất 4,1 ms, gồm 4 ms định vị và 0,1 ms truyền khối.

\[
2\cdot4{,}1=8{,}2\ \mathrm{ms}\leq10\ \mathrm{ms}.
\]

\[
3\cdot4{,}1=12{,}3\ \mathrm{ms}>10\ \mathrm{ms}.
\]

\[
\lfloor10/4{,}1\rfloor=2.
\]

Em hiểu trong 10 ms có thể thực hiện trọn vẹn hai lần đọc riêng, còn ba lần thì vượt quá.

Tìm nhị phân trên bảng 400 khối có thể cần chín lần đọc. Nếu cả 100 lượt đều như vậy, vì các lượt nối tiếp nhau nên em cộng thời gian của chúng lại.

\[
100\cdot9\cdot4{,}1
=3\,690\ \mathrm{ms}>1\,000\ \mathrm{ms}.
\]

Em hiểu rằng trong trường hợp này, tổng thời gian đọc vượt quá một giây.

Liệu có thể có một số lượt cần ba lần đọc mà cả 100 lượt vẫn hoàn thành trong một giây hay không, và tìm nhị phân thực tế cần trung bình bao nhiêu lần đọc thì **không rút ra được từ trang chiếu** (`lec12-s02-07`).

---

## 2. Đối chiếu với các đề xuất lần trước

### 2.1. Nhận định chung

**Bản hiện tại giúp sinh viên theo dõi được lời giải mẫu khá tốt, nhưng chưa giúp sinh viên tự xây dựng lời giải cho một mã hoặc kích thước bảng khác.**

Đặc biệt, khi đối chiếu với `nhan-xet-truoc.md`, tôi không xác nhận được thay đổi đáng kể nào về nội dung mặt trang so với phiên bản mà báo cáo đó đã đánh giá.

Ba chi tiết có giá trị sư phạm sau đây đều đã được ghi nhận trong báo cáo trước.

- `lec12-s02-00` đã đặt từ “có thể” đúng vị trí trong câu mở đầu.
- `lec12-s02-06` đã giải thích dãy số biểu diễn số khối còn xét **trước mỗi lần đọc**.
- `lec12-s02-07` đã nêu điều kiện 100 lượt tìm **nối tiếp**.

Các công thức, ví dụ số, đường tìm 76766, bảng ba vòng và hình khối tràn cũng phù hợp với mô tả của phiên bản trước.

Do đó, tôi ghi nhận đây là những điểm mạnh được giữ lại. Chưa có đủ bằng chứng để tính chúng là những cải thiện mới của vòng chỉnh sửa này. Những thay đổi về hiệu ứng trình chiếu, nếu có, cần được đánh giá riêng.

### 2.2. Mở bài bằng nghịch lý — `lec12-s02-00`

**Mức thực hiện — Tốt về thông điệp, còn thiếu về trực quan.**

Câu mở đầu hiện tại rất đáng giữ.

> Tìm nhị phân có thể đọc ít khối hơn quét mà vẫn chậm hơn, vì mỗi khối đọc riêng tốn một lần định vị.

Câu này nêu được điều trái với trực giác thông thường của sinh viên đã học độ phức tạp thuật toán. Nó cũng tránh khẳng định tìm nhị phân luôn đọc ít khối hơn.

Đề xuất lần trước về việc đặt hai đường đọc ba khối và bốn khối cạnh nhau để sinh viên dự đoán vẫn chưa thấy trên trang. Dòng liệt kê từ khóa chưa tận dụng tốt diện tích của trang mở đầu.

### 2.3. Minh họa định vị và truyền khối — `lec12-s02-03`

**Mức thực hiện — Một phần, chưa thấy tiến triển so với nhận xét trước.**

Trang làm tốt những việc sau.

- Đưa ra hai đơn giá cụ thể.
- Dùng màu cam cho truyền dữ liệu, màu xanh cho định vị một cách nhất quán.
- Cho thấy cùng đọc 400 khối nhưng thời gian có thể chênh lệch rất lớn.
- Rút ra quy đổi dễ nhớ giữa một lần định vị và 40 lần truyền.

Các đề xuất còn thiếu gồm hình minh họa dữ liệu đi từ đĩa vào RAM, giải thích thao tác định vị, ghi rõ giả định của mô hình, đặt tên trực tiếp dưới hai dấu ngoặc công thức và hướng dẫn cách tự đếm số lần định vị.

Vấn đề chính vẫn là sinh viên có thể tính thời gian khi đã biết \(b,S\), nhưng chưa chắc tự xác định được hai số này từ thuật toán.

### 2.4. Cho sinh viên dự đoán và tự chạy thuật toán — `lec12-s02-04`

**Mức thực hiện — Một phần.**

Câu hỏi trắc nghiệm, bảng bốn khối và hai đường đọc trên cùng dữ liệu là nền tảng tốt cho hoạt động dự đoán.

Những đề xuất sau vẫn chưa xuất hiện rõ ràng trên mặt trang.

- Phân biệt mã, bản ghi và khối.
- Giải thích tính duy nhất của khóa chính và điều kiện dừng.
- Hiển thị hai bộ đếm số lần truyền và số lần định vị.
- Cho sinh viên thử một mã buộc thuật toán rẽ trái.
- Cho sinh viên thử một mã không tồn tại.

Ở trạng thái cuối, cả 12 mã, bản ghi cần tìm và đường đi của hai thuật toán đều hiện sẵn. Chưa thể xác nhận việc che các khối chưa đọc rồi mở dần đã được thực hiện hay chưa.

### 2.5. Biến bảng lời giải thành quá trình ra quyết định — `lec12-s02-05`

**Mức thực hiện — Một phần, chưa xử lý được khó khăn quan trọng nhất.**

Bảng ba vòng có đủ thông tin để kiểm tra đường tìm 76766. Phép trừ tách riêng thời gian định vị tăng thêm và thời gian truyền tiết kiệm được cũng rất hữu ích.

Tuy nhiên, những vấn đề được nêu lần trước vẫn còn.

- Khối đang đọc và khối vừa bị loại được thể hiện đồng thời.
- Chưa có quy tắc áp dụng cho một mã bất kỳ.
- Chưa tách giả định tính phí định vị khỏi tính chất phụ thuộc giữa các lần đọc.
- Chưa ghi tên thuật toán cạnh hai kết quả 4,4 ms và 12,3 ms.
- Chưa có hai thanh thời gian để nhìn thấy nguyên nhân chênh lệch.

Đây vẫn là trang cần ưu tiên sửa nhất.

### 2.6. Đếm số vòng và so sánh chi phí — `lec12-s02-06`

**Mức thực hiện — Khá về nội dung toán, một phần về cách dẫn dắt.**

Hai dãy chia đôi, các lũy thừa của 2 và bảng chi phí cung cấp đủ dữ liệu để sinh viên kiểm tra kết quả của hai ví dụ.

Tuy nhiên, các đề xuất sau chưa được thực hiện đầy đủ.

- Ghi nhãn cho hàng số thứ tự lần đọc.
- Giải thích bước chuyển từ 25 xuống 12.
- Dẫn từ quá trình chia đôi tới công thức logarithm.
- Tách phần đếm số vòng khỏi phần so sánh thời gian.
- Giới thiệu bảng `takes`.
- Sử dụng lại quy đổi một lần định vị bằng 40 lần truyền.
- Minh họa trực tiếp nguyên nhân đảo chiều giữa hai kết quả.

Đây là trang có mật độ thông tin cao nhất của mạch. Sinh viên phải đồng thời đọc hai dãy số, hiểu logarithm, đọc bảng chi phí và giải thích ba dòng phép tính.

### 2.7. Phân biệt giới hạn hiệu năng và tính đúng đắn — `lec12-s02-07`

**Mức thực hiện — Một phần, còn một điểm cần sửa về tính chính xác.**

Điều kiện xử lý nối tiếp đã rõ. Hình khối tràn cũng cho thấy một hậu quả dễ hiểu khi chỉ tìm trên dãy khối chính.

Tuy nhiên, câu “trung bình đủ 2 lần đọc khối rời” vẫn nhập nhằng giữa hai đại lượng.

- Số lần đọc nguyên có thể hoàn thành trong 10 ms.
- Số lần đọc trung bình cho phép trên toàn bộ 100 lượt.

Trang còn đặt ba nội dung cạnh nhau gồm tốc độ, tìm theo thuộc tính chưa sắp xếp và khối tràn. Tiêu đề “Hai giới hạn” chưa giúp sinh viên nhận ra cách phân nhóm ba nội dung này.

Đường tìm đúng khi có khối tràn và câu chuyển sang chỉ mục vẫn chưa xuất hiện.

### 2.8. Kiểm tra khả năng vận dụng — `lec12-s02-03` đến `lec12-s02-07`

**Mức thực hiện — Chưa thấy trên mặt trang.**

Ba bài kiểm tra được đề xuất lần trước vẫn chưa xuất hiện rõ ràng.

- So sánh 20 khối liên tục với hai khối đọc độc lập (`lec12-s02-03`).
- Tự tìm 12121 và 32222 (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-07`).
- Chọn thuật toán cho bảng 100 khối (`lec12-s02-06`).

Tôi vẫn đề nghị sử dụng cả ba bài vì chúng kiểm tra ba năng lực khác nhau.

---

## 3. Những vấn đề cần ưu tiên sửa

Từ mục **Kể lại như sinh viên**, có thể nhận ra ba khoảng trống quan trọng.

**Thứ nhất, sinh viên nhớ đường đi nhưng chưa học đủ quy tắc quyết định** (`lec12-s02-04`, `lec12-s02-05`).

Sinh viên có thể kể lại đường đi 2 → 3 → 4. Tuy nhiên, đường đi đó cũng phù hợp với một cách hiểu sai rất tự nhiên là bắt đầu từ giữa bảng rồi đọc lần lượt sang phải. Ví dụ hiện tại chưa buộc sinh viên phân biệt hai cách hiểu này.

**Thứ hai, sinh viên biết công thức nhưng chưa biết chuyển một cách đọc thành số lần định vị** (`lec12-s02-03`, `lec12-s02-05`).

Thắc mắc tại sao quét đọc bốn khối liền nhau chỉ định vị một lần, trong khi tìm nhị phân đọc ba khối liền nhau lại định vị ba lần, cần được giải quyết ngay trên mặt trang.

**Thứ ba, sinh viên thấy kết quả đổi chiều nhưng chưa có nguyên tắc để tự dự đoán** (`lec12-s02-06`).

Con số 40 trên trang đầu của phần nội dung đủ để giải thích toàn bộ sự đảo chiều. Hiện nay sinh viên phải tự tìm ra mối liên hệ đó sau khi thực hiện nhiều phép tính.

Hai vấn đề tiếp theo là căn cứ của công thức logarithm (`lec12-s02-06`) và sự phân biệt giữa ngân sách trung bình với giới hạn từng lượt (`lec12-s02-07`).

---

## 4. Góp ý cụ thể cho từng trang

### 4.1. `lec12-s02-00` — Biến nghịch lý thành một câu hỏi có thể dự đoán

Tôi đề nghị giữ nguyên câu mở đầu và thay dòng liệt kê từ khóa bằng một hình nhỏ.

**Câu hỏi đề xuất**

> Đọc ba khối có chắc nhanh hơn đọc bốn khối?

**Hình đề xuất**

Vẽ hai hàng, mỗi hàng có bốn khối cùng kích thước.

- Hàng trên ghi **Quét tuyến tính**, một đường liên tục đi qua khối 1, 2, 3, 4. Cuối hàng ghi “4 khối”.
- Hàng dưới ghi **Tìm nhị phân**, ba mũi tên riêng lần lượt tới khối 2, 3, 4. Cuối hàng ghi “3 khối”.
- Giữa hai kết quả đặt dấu hỏi.

Chưa cần hiện thời gian hoặc đơn giá.

Hình này tạo ra một câu hỏi cụ thể mà sinh viên có thể giữ trong đầu cho tới khi nhận được lời giải ở `lec12-s02-05`.

### 4.2. `lec12-s02-03` — Dạy cách đếm trước khi dạy cách tính

#### A. Cho nhìn thấy một lần định vị và một lần truyền

Hình 400 khối hiện tại hữu ích để so sánh độ lớn, nhưng hơi phức tạp đối với lần đầu sinh viên gặp hai thao tác này.

**Hình đề xuất**

Vẽ một vùng phía dưới ghi **Đĩa**, gồm tám khối đánh số từ 1 đến 8. Phía trên là vùng **Bộ nhớ chính (RAM)**.

Cho hiện lần lượt bốn trạng thái.

1. Vị trí đọc ban đầu ở khối 1. Khoanh khối 6 cần lấy.
2. Một mũi tên xanh đi tới khối 6, kèm nhãn **Định vị — 4 ms**.
3. Một bản sao màu cam của khối 6 đi lên RAM, kèm nhãn **Truyền một khối — 0,1 ms**.
4. Đọc tiếp khối 7 trong cùng lượt đọc liên tục. Chỉ xuất hiện thêm một mũi tên cam.

Sau đó đặt cạnh nhau ba kết quả.

- Đọc một khối mất **4,1 ms**.
- Đọc hai khối liên tục trong một yêu cầu mất **4,2 ms**.
- Đọc hai khối bằng hai yêu cầu độc lập mất **8,2 ms**.

Ba con số này trực tiếp chuẩn bị cho thắc mắc ở `lec12-s02-05`.

Đặt một dòng chú thích nổi bật ngay trên hình.

> Trong mô hình đơn giản hóa của bài, một lượt đọc liên tục chỉ định vị một lần. Mỗi yêu cầu đọc độc lập được tính một lần định vị.

#### B. Đặt tên trực tiếp vào công thức

Hai dấu ngoặc dưới công thức hiện được ghi `(1)` và `(2)`. Sinh viên phải nhìn xuống dòng khác để tra ý nghĩa.

Có thể thay bằng

\[
T_{\mathrm{I/O}}=
\underbrace{b\,t_T}_{\text{Thời gian truyền}}
+
\underbrace{S\,t_S}_{\text{Thời gian định vị}}.
\]

Giữ màu cam và xanh hiện tại.

Đặt hai đơn giá ngay phía trên công thức, dưới nhãn **Giả định dùng trong các ví dụ**.

\[
t_T=0{,}1\ \mathrm{ms},
\qquad
t_S=4\ \mathrm{ms}.
\]

#### C. Đơn giản hóa hình 400 khối

Hình hiện tại có thanh 44 ms rất ngắn, khung phóng đại nét đứt và nhiều nhãn nhỏ. Ý tưởng sử dụng cùng thang đo là tốt, nhưng sinh viên ngồi xa có thể khó nhận ra đâu là thanh gốc và đâu là phần phóng đại.

Nên dành gần hết chiều ngang cho hai hàng.

- **400 khối liên tục** — Một mũi tên định vị, 400 lần truyền. Thanh thời gian ghi 40 ms truyền và 4 ms định vị.
- **400 khối rải rác** — Nhiều mũi tên định vị, 400 lần truyền. Thanh thời gian ghi 40 ms truyền và 1 600 ms định vị.

Giữ hai thanh cùng thang đo. Nếu sử dụng hình phóng đại, ghi rõ chữ “Phóng đại” và hệ số phóng đại. Đặt nhãn của các đoạn quá ngắn ra ngoài thanh.

Kết trang bằng một câu hỏi có thể sử dụng lại ở `lec12-s02-06`.

> Nếu phải định vị thêm một lần, cần tránh truyền bao nhiêu khối mới có lợi?

Với đơn giá của bài, tránh truyền đúng 40 khối thì hòa vốn. Tránh được nhiều hơn 40 khối thì có lợi.

### 4.3. `lec12-s02-04` — Cho sinh viên tự thực hiện phép chọn

#### A. Phân biệt mã, bản ghi và khối

Câu hiện tại đặt khái niệm khóa chính và điều kiện chọn quá sát nhau.

Có thể viết lại thành

> Bảng giảng viên được xếp tăng dần theo ID. Mỗi ID là duy nhất. Mỗi khối chứa ba bản ghi.
>
> Hãy lấy bản ghi giảng viên có ID bằng 76766.

Bổ sung chú thích dưới hình.

> Hình chỉ hiển thị ID của từng bản ghi.

Khi tìm thấy kết quả, phóng to một bản ghi có các trường ID, tên và khoa. ID mang giá trị 76766, những trường chưa cần sử dụng có thể biểu diễn bằng dấu ba chấm.

Sinh viên sẽ phân biệt được ba đơn vị.

- **Mã** dùng để so sánh.
- **Bản ghi** là kết quả cần lấy.
- **Khối** là đơn vị phải đọc từ đĩa.

Đồng thời, tính duy nhất của ID giải thích vì sao tìm thấy một bản ghi là có thể dừng.

#### B. Chỉ mở khối sau khi thuật toán quyết định đọc nó

Đây là thay đổi tôi ưu tiên nhất cho trang này.

Khi tất cả 12 mã đều hiện sẵn, sinh viên có thể nhìn thấy ngay bản ghi được khoanh. Trong khi đó, phần khó của thuật toán tìm kiếm trên đĩa là quyết định phải đọc khối nào khi chưa biết nội dung của nó.

**Trình tự bấm đề xuất**

1. Hiện bốn khối đóng, chỉ có số thứ tự.
2. Hiện yêu cầu tìm 76766 và hỏi quét tuyến tính bắt đầu từ đâu.
3. Mở lần lượt bốn khối theo đường quét. Cập nhật hai bộ đếm **Đã truyền** và **Đã định vị**.
4. Đóng lại bốn khối và đưa hai bộ đếm về 0 để minh họa cách tìm thứ hai.
5. Hỏi tìm nhị phân nên mở khối nào trước.
6. Mở khối 2, khoanh mã 33456 và yêu cầu sinh viên chọn những khối có thể loại.
7. Tiếp tục với khối 3 rồi khối 4.
8. Đặt kết quả đếm của hai cách cạnh nhau và yêu cầu sinh viên dự đoán cách nào nhanh hơn.

Ở trạng thái cuối, sinh viên tự thu được hai kết quả.

- Quét có **4 lần truyền, 1 lần định vị**.
- Tìm nhị phân có **3 lần truyền, 3 lần định vị**.

Lúc này câu hỏi trắc nghiệm hiện có sẽ phát huy hiệu quả tốt hơn.

#### C. Bổ sung một lần rẽ trái

Đường tìm 2 → 3 → 4 chưa thể hiện đầy đủ đặc trưng của tìm nhị phân.

Chỉ cần thêm một câu hỏi ngắn.

> Nếu bây giờ cần tìm 12121, sau khi mở khối 2, em sẽ mở khối nào?

Cho hiện mũi tên từ khối 2 sang khối 1.

Mã 12121 nhỏ hơn mã đầu tiên của khối 2 là 22222. Vì bảng đã xếp tăng dần, có thể loại cả khối 2, 3 và 4.

Ví dụ này dùng nguyên dữ liệu hiện có và buộc sinh viên nhận ra hướng tìm phụ thuộc vào kết quả so sánh.

#### D. Cho thấy vị trí bản ghi cũng ảnh hưởng đến kết quả

Có thể hỏi thêm

> Nếu cần tìm 32343 thì cách nào nhanh hơn?

- Tìm nhị phân mở khối 2 và gặp ngay bản ghi cần tìm, mất 4,1 ms.
- Quét đọc khối 1 và khối 2, mất 4,2 ms theo mô hình của bài.

Ngay trên cùng bảng bốn khối, kết quả đã đổi chiều khi thay mã cần tìm.

Đây là cách chuẩn bị tự nhiên cho cụm **trường hợp xấu nhất** ở `lec12-s02-06`, đồng thời ngăn sinh viên học thuộc kết luận rằng quét luôn nhanh hơn trên bảng bốn khối.

### 4.4. `lec12-s02-05` — Dạy quy tắc quyết định bằng chính khối 2

#### A. Tách trạng thái trước khi đọc khỏi trạng thái sau khi so sánh

Cột “Khối còn xét” hiện dùng đồng thời chữ xám, gạch ngang, khung và chữ đậm. Ở vòng đầu, khối 2 vừa được đóng khung vừa bị gạch.

Sinh viên phải tự đoán thời điểm mà mỗi ký hiệu biểu diễn.

**Hình đề xuất**

Giữ bốn khối ở cùng vị trí qua cả ba vòng.

- Nền trắng cho khối còn có thể chứa kết quả.
- Viền xanh đậm cho khối đang đọc.
- Nền xám cho khối đã bị loại.
- Viền nổi bật cho bản ghi tìm thấy.

Ở vòng đầu, mở khối 2 với ba mã. Khoanh 33456 rồi hiện câu

> 76766 lớn hơn mọi mã trong khối 2. Vì bảng đã xếp tăng dần, khối 1 cũng không thể chứa 76766.

Sau đó mới làm mờ khối 1 và khối 2.

Tiếp tục tương tự với khối 3 và khối 4.

Nếu giữ bảng hiện tại, nên tách cột “Khối còn xét” thành **Trước khi đọc** và **Sau khi so sánh**.

#### B. Dùng một khối để minh họa bốn quyết định

Đây là bổ sung có giá trị lớn nhất đối với khả năng tự học thuật toán.

**Hình đề xuất**

Phóng to khối 2 với ba mã

\[
\boxed{22222\quad 32343\quad 33456}
\]

Phía dưới vẽ bốn hướng quyết định, mỗi hướng gắn với một mã cụ thể.

- **12121 — Đi sang trái.** Mã cần tìm nhỏ hơn 22222.
- **32343 — Trả về bản ghi.** Mã cần tìm có trong khối.
- **76766 — Đi sang phải.** Mã cần tìm lớn hơn 33456.
- **32222 — Không tìm thấy.** Mã cần tìm nằm trong khoảng của khối nhưng không xuất hiện.

Kết luận cuối cùng đúng với giả thiết toàn bộ bản ghi nằm trong dãy khối chính đã sắp xếp và chưa có khối tràn.

Sau hình này, đặt một khung quy tắc ngắn.

> **Tìm nhị phân trên các khối đã xếp tăng theo khóa chính**
>
> 1. Chọn khối giữa của vùng còn xét. Nếu có hai khối giữa, quy ước chọn khối bên trái.
> 2. Đọc khối và kiểm tra các mã trong đó.
> 3. Nếu tìm thấy, trả về bản ghi.
> 4. Nếu mã cần tìm nhỏ hơn mã đầu khối, giữ phần bên trái.
> 5. Nếu lớn hơn mã cuối khối, giữ phần bên phải.
> 6. Nếu nằm trong khoảng mã của khối nhưng không xuất hiện, kết luận không có.
> 7. Lặp lại cho đến khi tìm thấy hoặc hết khối để xét.

Hình bốn quyết định vừa hoàn thiện thuật toán, vừa chuẩn bị trực tiếp cho phản ví dụ 32222 ở `lec12-s02-07`.

#### C. Giải thích vì sao ba khối liền nhau vẫn bị tính ba lần định vị

Câu hiện tại

> Khối kế chỉ biết sau khi so, nên mỗi lần đọc định vị lại.

đã nêu được sự phụ thuộc giữa các lần đọc. Tuy nhiên, từ việc phải chờ so sánh chưa thể suy ra mọi hệ thống lưu trữ đều phải trả đủ chi phí định vị.

Cần tách hai ý.

- Thuật toán phải đọc và so sánh xong mới quyết định yêu cầu đọc tiếp theo.
- Mô hình của bài quy ước mỗi yêu cầu đọc độc lập phải trả một lần định vị.

Đề nghị viết lại thành

> Quét yêu cầu đọc liên tục từ khối 1 đến khối 4. Tìm nhị phân quyết định từng yêu cầu đọc sau khi so sánh.
>
> **Trong mô hình này, mỗi yêu cầu đọc độc lập được tính một lần định vị, kể cả khi hai khối tình cờ nằm cạnh nhau.**

#### D. Cho nhìn thấy vì sao quét nhanh hơn

Đặt tên thuật toán trực tiếp cạnh hai dòng tính toán.

\[
T_{\text{quét}}=0{,}4+4=4{,}4\ \mathrm{ms}.
\]

\[
T_{\text{nhị phân}}=0{,}3+12=12{,}3\ \mathrm{ms}.
\]

**Hình đề xuất**

Vẽ hai đường thời gian cùng thang đo.

- Quét có một đoạn xanh 4 ms, sau đó là bốn đoạn cam 0,1 ms liên tiếp.
- Tìm nhị phân có ba cặp xanh–cam, mỗi cặp dài 4,1 ms.
- Giữa các cặp đặt một hình thoi nhỏ ghi “So sánh”, biểu diễn thời điểm quyết định khối kế tiếp. Không tính thời gian CPU vào độ dài thanh I/O.

Đặt dưới hình ba dòng giải thích.

> Tiết kiệm một lần truyền, được 0,1 ms.
> Định vị thêm hai lần, mất 8 ms.
> **Tìm nhị phân chậm hơn 7,9 ms.**

Đây là thời điểm trả lời câu hỏi mở đầu ở `lec12-s02-00`.

### 4.5. `lec12-s02-06` — Tách việc đếm số vòng khỏi việc lựa chọn thuật toán

Trang hiện tại đang trả lời hai câu hỏi có độ khó riêng.

1. Vì sao 400 khối chỉ cần tối đa chín lần đọc?
2. Vì sao tìm nhị phân thua ở bốn khối nhưng thắng ở 400 khối?

Tôi đề nghị chia thành hai trang hoặc hai trạng thái thay thế nội dung hoàn toàn.

#### Phần 6A — Vì sao 400 khối chỉ cần tối đa chín lần đọc?

Bắt đầu từ ví dụ bốn khối vừa thực hiện, sau đó mới mở rộng sang 400 khối. Thứ tự hiện tại đang đặt dãy 400 khối trước.

**Hình đề xuất**

Đặt hai dãy theo thứ tự

\[
\underset{1}{4}\to
\underset{2}{2}\to
\underset{3}{\boxed{1}}.
\]

\[
\underset{1}{400}\to
\underset{2}{200}\to
\underset{3}{100}\to
\underset{4}{50}\to
\underset{5}{25}\to
\underset{6}{12}\to
\underset{7}{6}\to
\underset{8}{3}\to
\underset{9}{\boxed{1}}.
\]

Ghi trực tiếp hai nhãn bên trái.

- Hàng trên ghi **Số khối còn xét trước khi đọc**.
- Hàng dưới ghi **Lần đọc thứ mấy**.

Đặt cạnh số 1 cuối mỗi dãy một chú thích.

> Chỉ còn một khối có thể chứa kết quả. Ta vẫn phải đọc khối đó để kiểm tra.

Đây là trực giác cho số \(+1\).

**Giải thích bước 25 → 12**

Vẽ một dãy 25 ô nhỏ, gồm 12 ô bên trái, một ô giữa được tô nổi và 12 ô bên phải.

Sau khi kiểm tra khối giữa, nếu còn phải tìm tiếp thì chỉ giữ một trong hai phía. Mỗi phía có 12 khối.

Bổ sung một hình nhỏ cho trường hợp số chẵn. Với bốn khối, nếu chọn khối 2 thì bên trái còn một khối, bên phải còn hai khối. Trong trường hợp xấu nhất, giữ phía có hai khối.

Hai hình này giải thích được cả số chẵn, số lẻ và việc làm tròn xuống.

Sau đó mới tổng quát hóa.

- Sau một vòng chưa kết thúc, số khối còn xét nhiều nhất bằng một nửa, làm tròn xuống.
- Sau \(k\) vòng, số khối còn xét nhiều nhất là \(\lfloor b_r/2^k\rfloor\).
- Sau \(\lfloor\log_2 b_r\rfloor\) vòng, còn nhiều nhất một khối.
- Đọc nốt khối cuối cùng nếu cần.

Với \(b_r\geq1\), số lần đọc tối đa là

\[
\boxed{\lfloor\log_2 b_r\rfloor+1}.
\]

Khi đó phép so sánh lũy thừa đang có trên trang trở thành lời giải thích cho số vòng.

\[
2^8=256\leq400<512=2^9.
\]

Tám lần thu hẹp đưa vùng tìm kiếm xuống tối đa một khối. Lần đọc thứ chín kiểm tra khối đó.

#### Phần 6B — Khi nào tìm nhị phân có lợi?

Mở đầu bằng câu hỏi

> Bây giờ giả sử bảng có 400 khối thay vì 4 khối. Kết luận vừa rồi có còn đúng không?

Nếu tiếp tục sử dụng `takes`, cần giới thiệu ngắn gọn tên bảng và khóa đang tìm.

Nếu mục đích ở đây chỉ là thay đổi kích thước dữ liệu, có thể tiếp tục dùng bảng giảng viên giả định đã tăng lên 400 khối. Sinh viên sẽ dễ nhận ra yếu tố nào trong bài toán vừa thay đổi.

Đặt hai công thức có tên rõ ràng.

\[
T_{\text{quét, xấu nhất}}=t_S+b_r t_T.
\]

\[
T_{\text{nhị phân, xấu nhất}}
=(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Sau đó quy ước cách so sánh.

\[
\Delta T=T_{\text{nhị phân}}-T_{\text{quét}}.
\]

- \(\Delta T>0\) nghĩa là quét nhanh hơn.
- \(\Delta T<0\) nghĩa là tìm nhị phân nhanh hơn.
- \(\Delta T=0\) nghĩa là hai cách có cùng thời gian I/O.

#### Tận dụng lại con số 40

**Đây là cơ hội sư phạm lớn nhất còn bỏ ngỏ ở `lec12-s02-06`.**

Sinh viên đã biết một lần định vị tốn bằng truyền 40 khối. Có thể dùng chính kết quả này để dự đoán thuật toán nào thắng trước khi tính bằng mili giây.

**Với bảng bốn khối**

- Tìm nhị phân đọc ít hơn một khối.
- Phải định vị thêm hai lần, tương đương truyền 80 khối.
- Tiết kiệm một lần truyền nhưng phát sinh chi phí bằng 80 lần truyền.

Quét có lợi hơn.

**Với bảng 400 khối**

- Tìm nhị phân đọc ít hơn 391 khối.
- Phải định vị thêm tám lần, tương đương truyền 320 khối.
- Tiết kiệm 391 lần truyền và phát sinh chi phí bằng 320 lần truyền.

Tìm nhị phân có lợi hơn.

Sinh viên có thể dự đoán được kết quả bằng hai phép so sánh số nguyên.

\[
1<80,\qquad 391>320.
\]

**Hình đề xuất**

Vẽ hai nhóm thanh ngang. Mỗi nhóm có một thanh xanh biểu diễn thời gian định vị tăng thêm và một thanh cam biểu diễn thời gian truyền tiết kiệm được.

Nhóm bốn khối gồm

- Thanh xanh ghi **Thêm 2 lần định vị = 8 ms**.
- Thanh cam ghi **Bớt 1 lần truyền = 0,1 ms**.
- Kết luận **Quét nhanh hơn 7,9 ms**.

Nhóm 400 khối gồm

- Thanh xanh ghi **Thêm 8 lần định vị = 32 ms**.
- Thanh cam ghi **Bớt 391 lần truyền = 39,1 ms**.
- Kết luận **Tìm nhị phân nhanh hơn 7,1 ms**.

Đặt nhãn của thanh 0,1 ms ở bên ngoài. Sau khi sinh viên đã hiểu hình, mới hiện hai phép trừ đang có trên trang.

\[
8-0{,}1=7{,}9\ \mathrm{ms}.
\]

\[
32-39{,}1=-7{,}1\ \mathrm{ms}.
\]

Kết trang bằng nguyên tắc quan trọng nhất của cả mạch.

> **Tìm nhị phân có lợi khi thời gian tiết kiệm được nhờ đọc ít khối hơn lớn hơn thời gian định vị tăng thêm.**

#### Một ví dụ bổ sung để sinh viên tự tìm điểm hòa vốn

Có thể sử dụng câu hỏi này thay cho việc đưa thêm một công thức tổng quát lên trang.

> Với bảng có từ 256 đến 511 khối, tìm nhị phân cần tối đa chín lần đọc. Bảng phải có bao nhiêu khối để hai cách có cùng chi phí trong trường hợp xấu nhất?

Tìm nhị phân định vị thêm tám lần, tương đương truyền 320 khối.

Bản thân tìm nhị phân vẫn phải truyền chín khối. Vì vậy, điểm hòa vốn là

\[
320+9=329\text{ khối}.
\]

Kiểm tra lại bằng thời gian.

\[
T_{\text{quét}}=4+329\cdot0{,}1=36{,}9\ \mathrm{ms}.
\]

\[
T_{\text{nhị phân}}=9\cdot4{,}1=36{,}9\ \mathrm{ms}.
\]

Có thể cho hiện ba trường hợp cạnh nhau.

- **328 khối** — Quét nhanh hơn 0,1 ms.
- **329 khối** — Hai cách bằng nhau.
- **330 khối** — Tìm nhị phân nhanh hơn 0,1 ms.

Ví dụ này có ưu điểm là sinh viên tự tạo ra được một kết quả mới từ quy đổi 40 lần truyền. Cần ghi rõ đây là kết quả theo đơn giá và giả thiết của mô hình đang xét.

### 4.6. `lec12-s02-07` — Phân biệt tìm đủ nhanh và tìm đúng

Tôi đề nghị giữ tiêu đề “Hai giới hạn” nhưng chia nội dung thành hai câu hỏi lớn có đánh số rõ ràng.

#### A. Tìm nhị phân đã đủ nhanh chưa?

Câu hiện tại cần sửa để phân biệt ngân sách trung bình và giới hạn cho từng lượt.

Giả sử thiết bị phục vụ tuần tự và chỉ xét thời gian I/O.

Để đáp ứng 100 lượt mỗi giây, ngân sách trung bình là

\[
1\,000/100=10\ \mathrm{ms/lượt}.
\]

Với đơn giá 4,1 ms cho một lần đọc độc lập, ngân sách này tương đương

\[
10/4{,}1\approx2{,}44
\]

lần đọc trung bình mỗi lượt.

Nếu muốn **từng lượt** đều hoàn thành phần I/O trong 10 ms thì có thể thực hiện tối đa hai lần đọc độc lập.

Hai phát biểu này khác nhau.

Chẳng hạn, nếu 60 lượt cần hai lần đọc và 40 lượt cần ba lần đọc thì tổng thời gian là

\[
60\cdot8{,}2+40\cdot12{,}3
=984\ \mathrm{ms}.
\]

Hệ thống vẫn hoàn thành 100 lượt trong một giây dù 40 lượt cần ba lần đọc.

Đây là một phản ví dụ ngắn giúp sinh viên hiểu chính xác ý nghĩa của phép lấy phần nguyên.

**Cách viết đề xuất trên trang**

> Mục tiêu 100 lượt tìm nối tiếp mỗi giây cho ta ngân sách trung bình 10 ms mỗi lượt.
>
> Để bảo đảm từng lượt đều nằm trong 10 ms, ta chỉ có thể thực hiện tối đa hai lần đọc độc lập.

Giữ hai phép tính hiện tại.

\[
2\cdot4{,}1=8{,}2\leq10.
\]

\[
3\cdot4{,}1=12{,}3>10.
\]

**Hình đề xuất**

Vẽ ba thanh thời gian có chung một vạch đứng tại 10 ms.

- Thanh thứ nhất gồm hai đoạn 4,1 ms, kết thúc ở 8,2 ms.
- Thanh thứ hai gồm ba đoạn 4,1 ms, kết thúc ở 12,3 ms.
- Thanh thứ ba gồm chín đoạn 4,1 ms, kết thúc ở 36,9 ms.

Ghi nhãn lần lượt **2 lần đọc**, **3 lần đọc** và **Tìm nhị phân, xấu nhất**.

Phần bên phải vạch 10 ms được tô nền nhạt để thể hiện mức vượt ngân sách.

Sau đó mới hiện tổng thời gian khi cả 100 lượt đều cần chín lần đọc.

\[
100\cdot9\cdot4{,}1=3\,690\ \mathrm{ms}.
\]

Chốt bằng câu

> **Tìm nhị phân nhanh hơn quét trong ví dụ 400 khối nhưng chưa bảo đảm mục tiêu 100 lượt mỗi giây trong trường hợp xấu nhất.**

Câu này cũng tránh suy diễn rằng mọi tập hợp 100 lượt tìm nhị phân đều cần 3 690 ms.

#### B. Khi nào tìm nhị phân có thể trả lời sai?

Hai tình huống hiện tại vi phạm hai giả thiết khác nhau của thuật toán. Nên minh họa lần lượt.

**Tình huống 1 — Tìm theo thuộc tính chưa được sắp xếp**

Giữ bốn tên Mozart, Einstein, Katz, Crick và đặt chúng bên trong các bản ghi. Hiển thị đồng thời ID và tên để sinh viên nhận ra bảng đang xếp theo ID.

Đặt câu hỏi

> Cần tìm Mozart. Sau khi đọc khối chứa Einstein, có thể loại bỏ các khối bên trái không?

Theo thứ tự chữ cái, Mozart đứng sau Einstein. Nếu áp dụng máy móc quy tắc tìm nhị phân theo tên, sinh viên có thể quyết định đi sang phải.

Nhưng Mozart lại nằm ở khối 1 bên trái.

Cho hiện một mũi tên đi sai sang phải, làm mờ khối 1 rồi khoanh lại Mozart để chỉ ra bản ghi đã bị loại nhầm.

Kết luận

> Chỉ được loại một phía khi thứ tự lưu trữ bảo đảm phía đó không thể chứa kết quả.

Cách tìm đúng đơn giản nhất trong tình huống này là quét bảng để kiểm tra tên nếu chưa có cấu trúc hỗ trợ tìm theo tên.

**Tình huống 2 — Bản ghi nằm trong khối tràn**

Hình khối tràn hiện tại có đủ nguyên liệu cho một phản ví dụ tốt. Nên sử dụng lại mã 32222 từ phần quy tắc đã đề xuất ở `lec12-s02-05`.

Cho hiện ba trạng thái.

1. Khối 2 chứa `22222 | 32343 | 33456`. Tìm 32222 trong bảng ban đầu và kết luận không có.
2. Chèn bản ghi 32222. Vì khối 2 đầy, bản ghi được đặt sang khối tràn.
3. Tìm lại đúng mã 32222 với cùng thuật toán cũ.

Đặt hai kết quả cạnh nhau.

- Chỉ kiểm tra khối 2 → báo không có.
- Kiểm tra thêm khối tràn liên quan → tìm thấy 32222.

Nếu bổ sung mũi tên từ khối 2 tới khối tràn, cần ghi rõ đó là liên kết được lưu để thuật toán có thể lần theo. Dùng kiểu mũi tên khác với đường nét đứt mô tả quá trình chèn bản ghi.

Câu kết luận nên viết

> Khi bản ghi có thể nằm ngoài dãy khối chính đã sắp xếp, chỉ tìm nhị phân trên dãy khối chính có thể bỏ sót kết quả.

Điều đáng học ở đây là cùng một quyết định từng đúng trên bảng ban đầu có thể trở thành quyết định sai khi cách tổ chức dữ liệu thay đổi.

#### C. Tạo nhu cầu học chỉ mục

Trang hiện tại kết thúc bằng các giới hạn của phương pháp vừa học. Có thể tiến thêm một bước để tạo động cơ cho phần tiếp theo.

> **Làm thế nào biết cần mở khối nào mà không phải đọc đến chín khối để tìm đường?**

**Hình đề xuất**

Dùng lại bảng giảng viên bốn khối ở `lec12-s02-04`. Phía trên đặt một bảng tra cứu nhỏ chứa mã đầu tiên và địa chỉ của từng khối.

- 10101 → khối 1.
- 22222 → khối 2.
- 45565 → khối 3.
- 76766 → khối 4.

Đưa lại yêu cầu tìm 76766 và tô nổi đường đi từ bảng tra cứu tới khối 4.

Để cho thấy cách tra cứu còn áp dụng được với mã không nằm ở đầu khối, có thể hỏi thêm mã 83821 thuộc khối nào. Sinh viên tìm mã đầu khối lớn nhất không vượt quá 83821 và chọn khối 4.

Kết bằng câu hỏi

> Nếu bảng tra cứu nhỏ này nằm trong một khối, liệu ta có thể đọc một khối tra cứu rồi một khối dữ liệu?

Câu hỏi gắn trực tiếp với ngân sách hai lần đọc vừa học và chuẩn bị trực giác về chỉ mục. Chưa cần khẳng định cách tổ chức này giải quyết được mọi trường hợp, đặc biệt khi bảng tra cứu lớn lên hoặc dữ liệu có khối tràn.

---

## 5. Đề xuất tổ chức lại toàn mạch

Có thể giữ nguyên sáu mã trang và tổ chức mỗi trang quanh một câu hỏi mà sinh viên phải tự trả lời được.

1. **`lec12-s02-00` — Đọc ít khối hơn có chắc nhanh hơn?**
   Cho sinh viên dự đoán giữa đọc bốn khối liên tục và đọc ba khối bằng các yêu cầu riêng.

2. **`lec12-s02-03` — Đọc dữ liệu trên đĩa phải trả những chi phí nào?**
   Minh họa định vị và truyền một khối. Cho sinh viên tự đếm hai loại thao tác. Chốt quy đổi 40 lần truyền.

3. **`lec12-s02-04` — Tìm 76766 thì phải mở những khối nào?**
   Mở từng khối, để sinh viên tự quyết định hướng tìm và đếm số lần thao tác.

4. **`lec12-s02-05` — Vì sao đọc ba khối lại chậm hơn đọc bốn khối?**
   Rút ra quy tắc tìm nhị phân, thử một mã buộc phải rẽ trái và một mã không tồn tại, rồi so sánh hai thanh thời gian.

5. **`lec12-s02-06` — Khi nào tìm nhị phân có lợi?**
   Trước hết đếm số vòng và giải thích logarithm. Sau đó sử dụng quy đổi 40 lần truyền để so sánh khoản định vị tăng thêm với khoản truyền tiết kiệm được.

6. **`lec12-s02-07` — Tìm nhị phân đã đủ nhanh và đủ tin cậy chưa?**
   Xét ngân sách thời gian, kiểm tra các giả thiết về thứ tự lưu trữ và khối tràn. Kết bằng nhu cầu xây dựng chỉ mục.

Nếu có thể tăng số trang, tôi đề nghị tách `lec12-s02-03`, `lec12-s02-06` và `lec12-s02-07` thành hai trang cho mỗi nội dung.

Nếu cần giữ đúng sáu trang, có thể dùng các lượt bấm thay thế nội dung. Đặc biệt nên tránh để tất cả thành phần của những lượt bấm trước cùng tồn tại trên trạng thái cuối của `lec12-s02-06` và `lec12-s02-07`.

---

## 6. Ba câu hỏi kiểm tra khả năng tự vận dụng

Tôi đề nghị giữ ba bài kiểm tra đã nêu trong nhận xét lần trước. Có thể sử dụng chúng để đánh giá hiệu quả của vòng chỉnh sửa tiếp theo.

### Câu 1. Sinh viên có tự đếm được chi phí không? — `lec12-s02-03`

> Đọc liên tục 20 khối hay đọc độc lập hai khối rải rác nhanh hơn?

Theo mô hình của bài,

- Đọc liên tục 20 khối mất \(4+20\cdot0{,}1=6\) ms.
- Đọc độc lập hai khối mất \(2\cdot(4+0{,}1)=8{,}2\) ms.

**Đọc 20 khối nhanh hơn.**

Sinh viên cần giải thích được rằng tiết kiệm một lần định vị đủ bù cho 18 lần truyền tăng thêm.

### Câu 2. Sinh viên có tự chạy được tìm nhị phân không? — `lec12-s02-04`, `lec12-s02-05`, `lec12-s02-07`

> Trong bảng ban đầu chưa có khối tràn, hãy tìm lần lượt 12121 và 32222. Mỗi lần mở khối nào? Vì sao được phép dừng?

- Tìm 12121 → đọc khối 2 rồi khối 1.
- Tìm 32222 → đọc khối 2, nhận thấy mã nằm trong khoảng của khối nhưng không xuất hiện, kết luận không có với giả thiết ban đầu.

Sau khi chèn 32222 vào khối tràn ở `lec12-s02-07`, hỏi lại cùng câu hỏi.

Sinh viên cần giải thích được vì sao phải kiểm tra thêm khối tràn trước khi kết luận.

### Câu 3. Sinh viên có tự lựa chọn được thuật toán không? — `lec12-s02-06`

> Một bảng gồm 100 khối liền nhau, xếp theo khóa chính. Trong trường hợp xấu nhất, quét hay tìm nhị phân nhanh hơn?

Quét mất

\[
4+100\cdot0{,}1=14\ \mathrm{ms}.
\]

Tìm nhị phân cần tối đa bảy lần đọc, mất

\[
7\cdot4{,}1=28{,}7\ \mathrm{ms}.
\]

**Quét vẫn nhanh hơn.**

Có thể yêu cầu sinh viên dự đoán trước bằng quy đổi 40 lần truyền. Tìm nhị phân tránh được 93 lần truyền nhưng phải định vị thêm sáu lần, tương đương truyền 240 khối.

Câu hỏi này kiểm tra việc sinh viên có thực sự hiểu nguyên nhân đảo chiều giữa ví dụ bốn khối và 400 khối hay chỉ nhớ kết quả của hai ví dụ đó.

---

## 7. Đánh giá tổng kết

Điểm mạnh nhất của mạch là lựa chọn được một nghịch lý có giá trị giảng dạy, sau đó dùng cùng một mô hình chi phí để giải thích hai kết quả trái chiều. Các phép tính số học trên sáu trang đều nhất quán với các đơn giá được sử dụng. Cách tô màu hai thành phần chi phí cũng hỗ trợ tốt việc theo dõi công thức.

Điểm yếu lớn nhất vẫn là khoảng cách giữa **theo dõi được lời giải** và **tự thực hiện được thuật toán**. Sinh viên có thể kể lại đường tìm 76766, nhưng mặt trang chưa cung cấp đủ quy tắc để sinh viên tự xử lý đầy đủ một mã khác. Tương tự, sinh viên có thể thay số vào công thức nhưng chưa chắc tự đếm được số lần định vị.

**Nếu chỉ sửa ba việc trong vòng tiếp theo, tôi đề nghị ưu tiên**

1. Dùng khối 2 với bốn mã cần tìm 12121, 32343, 76766 và 32222 để dạy đầy đủ các quyết định của tìm nhị phân (`lec12-s02-04`, `lec12-s02-05`).
2. Minh họa định vị, truyền khối và quy ước tính phí cho mỗi yêu cầu đọc độc lập (`lec12-s02-03`, `lec12-s02-05`).
3. Tách phần đếm số vòng khỏi phần so sánh chi phí, sử dụng lại quy đổi 40 lần truyền để sinh viên tự dự đoán thuật toán nào có lợi (`lec12-s02-06`).

Ngoài ra, cần sửa cách diễn đạt về ngân sách trung bình ở `lec12-s02-07` để tránh hình thành một kết luận sai về giới hạn hai lần đọc.

### Điểm đánh giá bản hiện tại

Tôi giữ mức điểm tương ứng với báo cáo trước vì chưa xác nhận được thay đổi đáng kể về nội dung mặt trang. Ba tiêu chí có điều kiện đạt từ 9 điểm trở lên vẫn còn những khoảng trống được chỉ ra trong mục **Kể lại như sinh viên**.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7 |

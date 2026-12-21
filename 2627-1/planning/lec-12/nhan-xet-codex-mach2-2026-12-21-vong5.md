# Nhận xét của Codex: mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fc891df`; 6 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach2-2026-12-21-vong4.md`.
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

Báo cáo dựa trên sáu ảnh chụp bản hiện tại, công thức trong `mach.md` và nội dung nhận xét lần trước trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web để đối chiếu. Tệp `mach.md` không có dấu ⟨bấm k⟩ nên tôi đánh giá những gì nhìn thấy trên mặt trang ở trạng thái cuối, không suy đoán thứ tự xuất hiện của các thành phần.

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em muốn biết khi cần tìm một bản ghi trong bảng thì quét tuyến tính hay tìm nhị phân nhanh hơn, bởi vì đọc ít khối hơn vẫn có thể mất nhiều thời gian hơn nếu phải định vị nhiều lần. Phần này hướng dẫn em tính thời gian đọc dữ liệu, so sánh hai cách tìm trên bảng bốn khối rồi mở rộng lên 400 khối. Cuối cùng, em xem cách tìm nhanh hơn có đáp ứng được yêu cầu 100 lượt mỗi giây và có luôn tìm đúng bản ghi hay không.

*(lec12-s02-00 đến lec12-s02-07)*

### 1.2. Các phương pháp và cách chúng hoạt động

#### A. Đọc liên tục và đọc rải rác — `lec12-s02-03`

**Ý tưởng.** Đọc nhiều khối liền nhau trong cùng một lượt giúp tiết kiệm số lần định vị.

Em nhìn hai hàng khối trong hình và hiểu cách đọc như sau.

- **Đọc liên tục.** Định vị đến khối đầu tiên, đọc khối đó rồi đọc tiếp các khối bên cạnh cho đến khi đủ 400 khối.
- **Đọc rải rác.** Định vị đến một khối, đọc khối đó, rồi định vị đến khối tiếp theo. Trong ví dụ này, em phải làm như vậy 400 lần.

Hai cách đều lấy được 400 khối. Cách thứ nhất nhanh hơn vì chỉ phải định vị một lần.

Em thấy hình vẽ các mũi tên và thanh thời gian. Tuy nhiên, định vị cụ thể là làm gì, dữ liệu được truyền từ đâu đến đâu và điều kiện để nhiều khối được tính chung một lần định vị thì **không rút ra được từ trang chiếu** (`lec12-s02-03`).

#### B. Phép chọn — `lec12-s02-04`

**Ý tưởng.** Lấy mọi bản ghi thỏa mãn một điều kiện.

Trong ví dụ này, em làm ba việc.

1. Xác định điều kiện cần tìm là mã giảng viên bằng 76766.
2. Tìm trong bảng giảng viên bản ghi có mã đó.
3. Lấy bản ghi tìm được ở khối 4.

Em hiểu quét tuyến tính và tìm nhị phân là hai cách thực hiện cùng một phép chọn.

Trang nói ID là khóa chính, nhưng hình chỉ hiển thị các mã. Bản ghi cần trả về trông như thế nào và vì sao có thể dừng ngay khi gặp một bản ghi dù phép chọn yêu cầu lấy mọi bản ghi thỏa điều kiện thì **không rút ra được từ trang chiếu** (`lec12-s02-04`) nếu em chưa biết tính chất của khóa chính.

#### C. Quét tuyến tính — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Đọc lần lượt các khối từ đầu bảng và kiểm tra những bản ghi trong từng khối.

Em lần theo mũi tên phía trên hình.

1. Đọc khối 1, kiểm tra ba mã, chưa thấy 76766.
2. Đọc tiếp khối 2, vẫn chưa thấy.
3. Đọc khối 3, mã lớn nhất mới là 76543.
4. Đọc khối 4, gặp 76766 ngay ở bản ghi đầu tiên.

Cách này tìm được bản ghi vì em lần lượt kiểm tra các khối cho đến nơi chứa nó. Em đọc cả bốn khối liên tục nên chỉ mất một lần định vị.

Nếu tìm một mã không tồn tại, khi nào em được phép dừng trước khi đọc hết bảng thì **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`).

#### D. Tìm nhị phân trên khối — `lec12-s02-04` đến `lec12-s02-06`

**Ý tưởng.** Vì bảng đã xếp theo mã, em có thể đọc một khối giữa rồi loại bỏ những khối chắc chắn không chứa mã cần tìm.

Em kể lại được quá trình tìm 76766.

1. Ban đầu có bốn khối. Em đọc khối 2.
2. Mã lớn nhất trong khối 2 là 33456. Mã cần tìm lớn hơn nên em bỏ khối 2 và cả khối 1 ở phía trước.
3. Còn khối 3 và khối 4. Em đọc khối 3.
4. Mã lớn nhất trong khối 3 là 76543. Mã cần tìm vẫn lớn hơn nên em bỏ khối 3.
5. Em đọc khối 4 và tìm thấy 76766.

Em có thể bỏ qua khối 1 dù chưa đọc nó vì bảng đã xếp theo mã. Các mã ở khối 1 còn nhỏ hơn các mã ở khối 2.

Khác với quét, tìm nhị phân có thể bỏ qua những khối chưa đọc. Sau mỗi lần đọc, em phải so sánh rồi mới biết sẽ đọc khối nào tiếp theo.

Em theo được lời giải trên nhưng chưa chắc tự chạy được thuật toán với một mã khác. Những quy tắc sau **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`).

- Khi có hai khối giữa, quy ước chọn khối nào?
- Nếu mã cần tìm nhỏ hơn mọi mã trong khối vừa đọc thì làm gì?
- Nếu mã cần tìm nằm giữa mã đầu và mã cuối nhưng không xuất hiện trong khối thì làm gì?
- Khi nào được kết luận rằng mã không tồn tại?

Em còn một thắc mắc. Tìm nhị phân cũng đọc ba khối nằm sát nhau là 2, 3, 4. Em hiểu vì sao phải đợi so sánh, nhưng vì sao mỗi lần đợi so sánh lại phải trả đủ thời gian định vị thì **không rút ra được từ trang chiếu** (`lec12-s02-03`, `lec12-s02-05`).

#### E. Hai tình huống tìm nhị phân gặp vấn đề — `lec12-s02-07`

Em thấy hai tình huống có thể làm cách tìm vừa học không còn đáng tin cậy.

- **Tìm theo tên.** Mozart, Einstein, Katz, Crick không được xếp theo thứ tự chữ cái. Khi đọc một tên ở giữa, em không biết có thể bỏ những khối ở bên nào.
- **Bản ghi nằm trong khối tràn.** Mã 32222 lẽ ra thuộc khối 2 nhưng khối này đã đầy. Bản ghi nằm ở khối khác. Nếu chỉ tìm trong khối 2, em sẽ báo không có dù bản ghi vẫn tồn tại.

Em hiểu hậu quả của hai tình huống này. Cách tìm đúng trong từng trường hợp, đặc biệt là cách biết phải đọc khối tràn nào, **không rút ra được từ trang chiếu** (`lec12-s02-07`).

### 1.3. Em hiểu các công thức như thế nào?

#### Công thức 1. Tổng thời gian I/O — `lec12-s02-03`

\[
b\,t_T+S\,t_S
\]

Em hiểu tổng thời gian đọc dữ liệu gồm hai khoản.

- \(b\) là số khối thực sự được truyền.
- \(t_T\) là thời gian truyền một khối, bằng 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian của một lần định vị, bằng 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu, được tô màu cam.
- \(S\,t_S\) là tổng thời gian định vị, được tô màu xanh.

Em cộng hai khoản để tính thời gian đọc, sau đó dùng kết quả để so sánh các cách đọc.

\[
\frac{4}{0{,}1}=40
\]

Một lần định vị mất thời gian bằng truyền 40 khối.

Với 400 khối liền nhau, em mất 40 ms truyền dữ liệu và 4 ms định vị.

\[
400\cdot0{,}1+1\cdot4=44\ \mathrm{ms}
\]

Với 400 khối rải rác, em vẫn mất 40 ms truyền dữ liệu nhưng mất tới 1 600 ms định vị.

\[
400\cdot0{,}1+400\cdot4=1\,640\ \mathrm{ms}
\]

Em thấy số lần định vị có thể ảnh hưởng rất lớn đến tổng thời gian.

Việc các đơn giá trên là giả định riêng của ví dụ hay đặc trưng chung của thiết bị lưu trữ thì **không rút ra được từ trang chiếu** (`lec12-s02-03`).

#### Công thức 2. Chi phí tìm mã 76766 — `lec12-s02-05`

Quét tuyến tính đọc bốn khối và định vị một lần.

\[
0{,}4+4=4{,}4\ \mathrm{ms}
\]

Tìm nhị phân đọc ba khối và định vị ba lần.

\[
0{,}3+12=12{,}3\ \mathrm{ms}
\]

Em lấy thời gian tìm nhị phân trừ thời gian quét.

\[
12{,}3-4{,}4=8-0{,}1=7{,}9\ \mathrm{ms}
\]

Tìm nhị phân tiết kiệm được một lần truyền khối, tức 0,1 ms, nhưng phải định vị thêm hai lần, tức 8 ms. Cuối cùng tìm nhị phân chậm hơn 7,9 ms.

Em hiểu được phép tính này, mặc dù phải tự ghép hai dòng công thức với tên hai thuật toán.

#### Công thức 3. Chi phí quét trong trường hợp xấu nhất — `lec12-s02-06`

Từ hai dòng đầu trong bảng, em ghép được công thức

\[
T_{\text{quét}}=t_S+b_r t_T.
\]

- \(b_r\) là tổng số khối của bảng.
- Trong trường hợp xấu nhất, em phải đọc hết bảng.
- Vì các khối liền nhau nên em định vị một lần.

Em hiểu \(b_r\) và \(b\) có ý nghĩa khác nhau. Một số cho biết bảng lớn bao nhiêu, số còn lại cho biết thuật toán thực sự đọc bao nhiêu khối.

#### Công thức 4. Số vòng và chi phí tìm nhị phân — `lec12-s02-06`

\[
\text{Số lần đọc}\leq\lfloor\log_2 b_r\rfloor+1
\]

Em hiểu hàng số phía trên cho biết có bao nhiêu khối còn phải xem xét **trước mỗi lần đọc**. Những số nhỏ phía dưới cho em đếm lần đọc thứ mấy.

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
2^8=256\leq400<512=2^9
\]

Do đó, lấy phần nguyên của logarithm cơ số 2 được 8, cộng thêm 1 được 9.

Nhìn dãy số, em hiểu tám lần thu hẹp đưa vùng tìm kiếm xuống còn một khối và em vẫn phải đọc khối cuối cùng đó.

Mỗi lần đọc gồm một lần định vị và một lần truyền khối. Em nhân thời gian một lần đọc với số lần đọc tối đa để tính giới hạn trên của thời gian tìm.

\[
T_{\text{nhị phân}}
\leq(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Em kiểm tra được kết quả 3 và 9 bằng cách đếm trên hình. Tuy nhiên, lập luận tổng quát giải thích vì sao sau mỗi vòng còn nhiều nhất một nửa làm tròn xuống, từ đó suy ra công thức đúng cho mọi kích thước bảng, thì **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Công thức 5. Vì sao kết quả đổi chiều khi bảng lớn lên? — `lec12-s02-06`

Với bốn khối, quét nhanh hơn 7,9 ms.

Với 400 khối, quét mất

\[
400\cdot0{,}1+4=44\ \mathrm{ms}.
\]

Tìm nhị phân trong trường hợp phải đọc chín khối mất

\[
9\cdot(0{,}1+4)=36{,}9\ \mathrm{ms}.
\]

Em phải tự tính ngược lại để hiểu dòng cuối.

\[
36{,}9-44=32-39{,}1=-7{,}1\ \mathrm{ms}.
\]

- 32 ms là thời gian cho tám lần định vị tăng thêm.
- 39,1 ms là thời gian tiết kiệm được nhờ tránh truyền 391 khối.
- Kết quả âm nghĩa là tìm nhị phân nhanh hơn quét 7,1 ms khi so sánh hai trường hợp xấu nhất.

Em hiểu rằng khi bảng lớn lên, số khối tránh đọc được có thể đủ để bù cho những lần định vị tăng thêm.

Tên `takes` chỉ bảng gì, tại sao chuyển sang bảng này và đang tìm theo khóa nào thì **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Công thức 6. Ngân sách thời gian cho mỗi lượt tìm — `lec12-s02-07`

\[
1\,000/100=10\ \mathrm{ms}
\]

Một giây có 1 000 ms. Nếu cần thực hiện 100 lượt tìm nối tiếp trong một giây thì trung bình mỗi lượt có 10 ms.

Một lần đọc riêng mất 4,1 ms, gồm 4 ms định vị và 0,1 ms truyền khối.

\[
2\cdot4{,}1=8{,}2\ \mathrm{ms}\leq10\ \mathrm{ms}
\]

\[
3\cdot4{,}1=12{,}3\ \mathrm{ms}>10\ \mathrm{ms}
\]

\[
\lfloor 10/4{,}1\rfloor=2
\]

Em hiểu trong 10 ms có thể thực hiện trọn vẹn hai lần đọc riêng, còn ba lần thì vượt quá.

Tìm nhị phân trên bảng 400 khối có thể cần chín lần đọc. Nếu cả 100 lượt đều như vậy, vì các lượt nối tiếp nhau nên em cộng thời gian của chúng lại.

\[
100\cdot9\cdot4{,}1=3\,690\ \mathrm{ms}>1\,000\ \mathrm{ms}.
\]

Em hiểu rằng trong trường hợp này, tổng thời gian đọc cần thiết vượt quá một giây.

Tuy nhiên, liệu có thể có một số lượt đọc ba khối mà cả 100 lượt vẫn hoàn thành trong một giây hay không, và tìm nhị phân thực tế cần trung bình bao nhiêu lần đọc thì **không rút ra được từ trang chiếu** (`lec12-s02-07`).

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

### 2.1. Nhận định chung

**Bản hiện tại có những chỉnh sửa đúng hướng về độ chính xác của câu chữ và cách đọc hình. Phần hướng dẫn sinh viên tự thực hiện thuật toán vẫn là điểm yếu lớn nhất.**

Đối chiếu với nội dung và các câu được trích trong `nhan-xet-truoc.md`, tôi xác nhận được ba thay đổi đáng ghi nhận.

1. `lec12-s02-00` đã sửa vị trí từ “có thể”, tránh ngụ ý tìm nhị phân luôn đọc ít khối hơn quét.
2. `lec12-s02-06` đã bổ sung thông tin rằng số khối còn xét được đếm **trước mỗi lần đọc**.
3. `lec12-s02-07` đã bổ sung từ “nối tiếp”, làm rõ điều kiện để cộng thời gian của 100 lượt tìm.

Câu giải thích ở `lec12-s02-05` cũng được diễn đạt lại, nhưng nội dung cốt lõi đã có ở phiên bản trước.

Các thành phần như công thức quy đổi 40 lần truyền, thông tin khóa chính, bảng ba vòng tìm kiếm, hai dãy chia đôi và phép tính 8,2 ms với 12,3 ms đều đã được ghi nhận từ lần trước. Tôi xem đây là những điểm mạnh được giữ lại.

### 2.2. Mở bài bằng nghịch lý — `lec12-s02-00`

**Mức thực hiện — Tốt về diễn đạt, một phần về trực quan.**

Câu được trích trong nhận xét trước là

> Tìm nhị phân đọc ít khối hơn quét nhưng có thể chậm hơn, vì mỗi khối đọc riêng tốn một lần định vị.

Bản hiện tại viết

> Tìm nhị phân có thể đọc ít khối hơn quét mà vẫn chậm hơn, vì mỗi khối đọc riêng tốn một lần định vị.

Thay đổi nhỏ này xử lý đúng vấn đề đã được nêu. Tìm nhị phân có thể đọc nhiều khối hơn quét nếu bản ghi cần tìm nằm ngay đầu bảng.

Đề xuất sử dụng hình ba khối và bốn khối để tạo dự đoán vẫn chưa được thực hiện.

### 2.3. Minh họa định vị và truyền khối — `lec12-s02-03`

**Mức thực hiện — Một phần, chưa thấy thay đổi đáng kể.**

Trang tiếp tục làm tốt ba việc.

- Nêu trực tiếp hai đơn giá 4 ms và 0,1 ms.
- Dùng màu cam và xanh nhất quán trong công thức và hình.
- Cho thấy cùng đọc 400 khối nhưng tổng thời gian có thể khác nhau rất lớn.

Những đề xuất vẫn còn thiếu gồm

- Minh họa một khối dữ liệu được chuyển từ đĩa vào RAM.
- Giải thích thao tác định vị bằng hình.
- Ghi rõ các đơn giá là giả định của mô hình.
- Đặt tên trực tiếp dưới hai dấu ngoặc của công thức.
- Đơn giản hóa hình so sánh 400 khối.
- Giúp sinh viên tự xác định số lần định vị từ cách tổ chức yêu cầu đọc.

Sinh viên có thể tính thời gian khi đã biết \(b\) và \(S\). Khó khăn nằm ở việc tự tìm ra hai số đó.

### 2.4. Cho sinh viên dự đoán và tự chạy thuật toán — `lec12-s02-04`

**Mức thực hiện — Một phần.**

Câu hỏi trắc nghiệm, bảng bốn khối và hai đường đọc trên cùng dữ liệu là nền tảng tốt cho hoạt động dự đoán.

Các đề xuất quan trọng sau vẫn chưa thấy trên mặt trang.

- Phân biệt mã, bản ghi và khối.
- Giải thích tính duy nhất của khóa chính và điều kiện dừng.
- Hai bộ đếm số lần truyền và số lần định vị.
- Một ví dụ buộc thuật toán phải rẽ trái.
- Một ví dụ tìm không thấy.

Ở trạng thái cuối, toàn bộ 12 mã, bản ghi được khoanh và đường đi của cả hai thuật toán đều đã hiện. Tôi chưa thể xác nhận đề xuất che các khối chưa đọc rồi mở dần đã được thực hiện hay chưa.

### 2.5. Biến bảng lời giải thành quá trình ra quyết định — `lec12-s02-05`

**Mức thực hiện — Một phần, chưa giải quyết được khó khăn chính.**

Câu hiện tại

> Khối kế chỉ biết sau khi so, nên mỗi lần đọc định vị lại.

đã nhấn mạnh sự phụ thuộc giữa các lần đọc. Bảng ba vòng cũng cho phép sinh viên kiểm tra tương đối nhanh cách tìm ra mã 76766.

Các vấn đề được nêu lần trước vẫn còn.

- Khối đang đọc và khối đã bị loại được thể hiện đồng thời.
- Chưa có quy tắc tổng quát để tìm một mã bất kỳ.
- Chưa giải thích đầy đủ giả định tính một lần định vị cho mỗi yêu cầu đọc độc lập.
- Chưa ghi tên thuật toán cạnh hai kết quả 4,4 ms và 12,3 ms.
- Chưa trực quan hóa hai khoản chi phí bằng thanh thời gian.

Đây vẫn là trang cần ưu tiên sửa nhất nếu mục tiêu là giúp sinh viên tự thực hiện thuật toán.

### 2.6. Đếm số vòng và so sánh chi phí — `lec12-s02-06`

**Mức thực hiện — Có cải thiện rõ ở một chi tiết quan trọng, còn thiếu về tổ chức trình bày.**

Dòng mới

> Trực quan. Khối còn xét trước mỗi lần đọc:

đã giải quyết một phần thắc mắc được nêu lần trước.

Nhờ cụm “trước mỗi lần đọc”, sinh viên hiểu tốt hơn vì sao khi dãy kết thúc ở số 1 thì vẫn còn một lần đọc. Đây là chỉnh sửa có giá trị sư phạm thực sự.

Tuy nhiên, các đề xuất còn lại chưa được thực hiện đầy đủ.

- Chưa ghi nhãn trực tiếp cho hàng số thứ tự lần đọc.
- Chưa giải thích bước chuyển từ 25 xuống 12.
- Chưa dẫn từ quá trình chia đôi đến logarithm một cách tổng quát.
- Chưa tách phần đếm số vòng khỏi phần so sánh thời gian.
- Chưa giới thiệu `takes`.
- Chưa sử dụng lại quy đổi một lần định vị bằng 40 lần truyền.
- Chưa trực quan hóa nguyên nhân đảo chiều giữa hai kết quả.

Đây vẫn là trang có mật độ thông tin cao nhất của mạch.

### 2.7. Phân biệt giới hạn hiệu năng và tính đúng đắn — `lec12-s02-07`

**Mức thực hiện — Có cải thiện về giả thiết, chưa hoàn chỉnh về lập luận.**

Việc bổ sung từ “nối tiếp” trong câu

> `takes`: 100 lượt nối tiếp mỗi giây, trung bình đủ 2 lần đọc khối rời

đã xử lý đúng một thắc mắc của lần trước. Sinh viên có cơ sở để cộng thời gian của 100 lượt tìm.

Nhưng vẫn còn sự nhập nhằng giữa hai khái niệm.

- Số lần đọc nguyên có thể hoàn thành trong 10 ms.
- Số lần đọc trung bình cho phép trên toàn bộ 100 lượt.

Trang cũng vẫn chứa ba nội dung cạnh tranh sự chú ý gồm hiệu năng, tìm theo thuộc tính chưa sắp xếp và khối tràn.

Hình khối tràn minh họa tốt hậu quả trả lời sai. Đường tìm đúng và câu chuyển sang chỉ mục vẫn chưa xuất hiện.

### 2.8. Kiểm tra khả năng vận dụng — `lec12-s02-03` đến `lec12-s02-07`

**Mức thực hiện — Chưa thấy trên mặt trang.**

Ba bài kiểm tra được đề xuất lần trước vẫn chưa xuất hiện rõ ràng.

- So sánh 20 khối liên tục với hai khối rải rác (`lec12-s02-03`).
- Tự tìm 12121 và 32222 (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-07`).
- Chọn thuật toán cho bảng 100 khối (`lec12-s02-06`).

Tôi vẫn đề nghị giữ cả ba bài vì mỗi bài kiểm tra một năng lực khác nhau.

---

## 3. Những vấn đề cần ưu tiên sửa

Từ mục **Kể lại như sinh viên**, tôi thấy một khoảng cách khá rõ giữa khả năng theo dõi lời giải và khả năng tự giải bài mới.

Sinh viên có thể kể lại rằng thuật toán đọc khối 2, 3, 4. Tuy nhiên, nếu thay mã 76766 bằng 12121 hoặc 32222, mặt trang chưa cung cấp đầy đủ quy tắc để sinh viên tự quyết định.

Tương tự, sinh viên có thể thay số vào công thức nhưng chưa chắc tự xác định được cần trả bao nhiêu lần định vị.

Tôi đề nghị năm ưu tiên theo thứ tự sau.

1. **Dạy cách lựa chọn khối tiếp theo và điều kiện dừng** (`lec12-s02-04`, `lec12-s02-05`).
2. **Dạy cách tự đếm số lần truyền và định vị** (`lec12-s02-03`, `lec12-s02-05`).
3. **Giải thích nguyên nhân đảo chiều bằng quy đổi 40 lần truyền** (`lec12-s02-06`).
4. **Dẫn từ quá trình chia đôi đến công thức số lần đọc** (`lec12-s02-06`).
5. **Tách lập luận về hiệu năng khỏi điều kiện tìm đúng, rồi kết nối sang chỉ mục** (`lec12-s02-07`).

Hai việc đầu có ảnh hưởng lớn nhất đến khả năng tự học từ mặt trang.

---

## 4. Góp ý cụ thể cho từng trang

### 4.1. `lec12-s02-00` — Biến nghịch lý thành một câu hỏi cụ thể

Tôi đề nghị giữ nguyên câu mở đầu đã chỉnh sửa và thay dòng liệt kê từ khóa bằng một hình nhỏ.

**Câu hỏi đề xuất**

> Đọc ba khối có chắc nhanh hơn đọc bốn khối?

**Hình đề xuất**

Vẽ hai hàng, mỗi hàng có bốn khối cùng kích thước.

- Hàng trên ghi **Quét tuyến tính**, một đường liên tục đi qua khối 1, 2, 3, 4. Cuối hàng ghi “4 khối”.
- Hàng dưới ghi **Tìm nhị phân**, ba mũi tên riêng tới khối 2, 3, 4. Cuối hàng ghi “3 khối”.
- Giữa hai kết quả đặt dấu hỏi.

Chưa cần hiện thời gian.

Hình này cũng tận dụng được khoảng trống trên trang mở đầu và gắn câu hỏi với chính ví dụ mà sinh viên sắp học.

### 4.2. `lec12-s02-03` — Cho sinh viên nhìn thấy hai thao tác trước khi tính thời gian

#### A. Minh họa một lần định vị và một lần truyền

Khó khăn của sinh viên mới học là phải gán ý nghĩa cho hai loại chi phí khi chưa nhìn thấy dữ liệu được đọc như thế nào.

**Hình đề xuất**

Vẽ một vùng phía dưới ghi **Đĩa**, gồm tám khối đánh số từ 1 đến 8. Phía trên vẽ một vùng ghi **Bộ nhớ chính (RAM)**.

Cho hiện lần lượt bốn trạng thái.

1. Vị trí đọc ban đầu ở khối 1. Khoanh khối 6 cần lấy.
2. Một mũi tên xanh đi tới khối 6, kèm nhãn **Định vị — 4 ms**.
3. Một bản sao màu cam của khối 6 đi lên RAM, kèm nhãn **Truyền một khối — 0,1 ms**.
4. Đọc tiếp khối 7 trong cùng lượt đọc liên tục. Chỉ xuất hiện thêm một mũi tên cam.

Cuối hình ghi

- Đọc một khối mất **4,1 ms**.
- Đọc liên tục hai khối mất **4,2 ms**.
- Đọc hai khối bằng hai yêu cầu độc lập mất **8,2 ms**.

Ba con số nhỏ này giúp sinh viên nhận ra ngay rằng cùng đọc hai khối vẫn có thể tốn thời gian khác nhau.

Đặt một dòng chú thích nổi bật ngay trên hình.

> Trong mô hình đơn giản hóa của bài, một lượt đọc liên tục chỉ định vị một lần. Mỗi yêu cầu đọc độc lập được tính một lần định vị.

Đây sẽ là cơ sở để giải thích ví dụ ở `lec12-s02-05`.

#### B. Ghi tên trực tiếp vào công thức

Hai dấu ngoặc dưới công thức hiện được ghi `(1)` và `(2)`, sau đó sinh viên phải nhìn xuống dòng khác để tra ý nghĩa.

Có thể thay bằng

\[
T_{\mathrm{I/O}}=
\underbrace{b\,t_T}_{\text{Thời gian truyền}}
+
\underbrace{S\,t_S}_{\text{Thời gian định vị}}.
\]

Giữ màu cam và xanh như hiện nay.

Đặt hai đơn giá ngay phía trên công thức, kèm nhãn **Giả định dùng trong các ví dụ**.

\[
t_T=0{,}1\ \mathrm{ms},
\qquad t_S=4\ \mathrm{ms}.
\]

#### C. Đơn giản hóa hình so sánh 400 khối

Hình hiện tại có một thanh 44 ms rất ngắn, một khung phóng đại nét đứt và nhiều nhãn nhỏ. Ý tưởng dùng cùng thang đo là tốt, nhưng phần phóng đại hơi khó theo dõi khi ngồi xa màn chiếu.

Có thể dành gần hết chiều ngang trang cho hai hàng.

- **400 khối liên tục** — Một mũi tên định vị, 400 lần truyền. Thanh thời gian ghi 40 ms truyền và 4 ms định vị.
- **400 khối rải rác** — Nhiều mũi tên định vị, 400 lần truyền. Thanh thời gian ghi 40 ms truyền và 1 600 ms định vị.

Giữ cùng thang đo thời gian, đặt nhãn bên ngoài thanh ngắn. Dùng dấu ba chấm ở cả hai hàng để thể hiện các khối được lược bớt.

Kết trang bằng một câu hỏi sẽ được sử dụng lại ở `lec12-s02-06`.

> **Nếu phải định vị thêm một lần, cần tránh truyền bao nhiêu khối mới có lợi?**

Với đơn giá của bài, tránh truyền đúng 40 khối thì hòa vốn, tránh được nhiều hơn 40 khối thì có lợi.

### 4.3. `lec12-s02-04` — Biến hình minh họa thành một bài tập dự đoán

#### A. Phân biệt mã, bản ghi và khối

Câu hiện tại

> Phép chọn (selection) lấy mọi bản ghi thỏa điều kiện; khóa chính ID = 76766.

đặt khái niệm khóa chính và điều kiện chọn quá sát nhau.

Có thể viết lại thành

> Bảng giảng viên được xếp tăng dần theo ID. Mỗi ID là duy nhất. Mỗi khối chứa ba bản ghi.
>
> Hãy lấy bản ghi giảng viên có ID bằng 76766.

Bổ sung một chú thích dưới hình.

> Hình chỉ hiển thị ID của từng bản ghi.

Khi tìm thấy kết quả, phóng to một hàng có các trường ID, tên và khoa. ID mang giá trị 76766, những trường chưa cần sử dụng có thể biểu diễn bằng dấu ba chấm.

Sinh viên sẽ phân biệt được ba đơn vị quan trọng.

- **Mã** dùng để so sánh.
- **Bản ghi** là kết quả cần lấy.
- **Khối** là đơn vị phải đọc từ đĩa.

Đồng thời, tính duy nhất của ID giải thích vì sao có thể dừng sau khi tìm được một bản ghi.

#### B. Chỉ mở khối khi thuật toán quyết định đọc khối đó

Đây là thay đổi tôi ưu tiên nhất cho trang này.

Khi toàn bộ 12 mã đều hiện sẵn, người học có thể nhìn thấy ngay bản ghi được khoanh. Trong khi đó, công việc quan trọng nhất của thuật toán tìm kiếm trên đĩa là quyết định phải đọc khối nào khi chưa biết nội dung của nó.

**Trình tự bấm đề xuất**

1. Hiện bốn khối đóng, chỉ có số thứ tự.
2. Hiện yêu cầu tìm 76766 và hỏi quét tuyến tính bắt đầu từ đâu.
3. Mở lần lượt bốn khối theo đường quét. Cập nhật hai bộ đếm **Đã truyền** và **Đã định vị**.
4. Đóng lại bốn khối và đưa hai bộ đếm về 0 để minh họa cách tìm thứ hai.
5. Hỏi tìm nhị phân nên mở khối nào trước.
6. Mở khối 2, khoanh mã 33456 và yêu cầu sinh viên chọn những khối có thể loại.
7. Tiếp tục với khối 3 rồi khối 4.
8. Đặt kết quả đếm của hai cách cạnh nhau và yêu cầu sinh viên dự đoán cách nào nhanh hơn.

Ở trạng thái cuối, sinh viên tự thu được

- Quét có **4 lần truyền, 1 lần định vị**.
- Tìm nhị phân có **3 lần truyền, 3 lần định vị**.

Lúc này câu hỏi trắc nghiệm hiện có sẽ phát huy hiệu quả tốt hơn.

#### C. Bổ sung một lần rẽ trái

Đường tìm 2 → 3 → 4 có một nhược điểm sư phạm đặc biệt quan trọng. Sinh viên có thể hiểu nhầm tìm nhị phân là bắt đầu ở giữa rồi đọc lần lượt sang phải.

Chỉ cần thêm một câu hỏi ngắn.

> Nếu bây giờ cần tìm 12121, sau khi mở khối 2, em sẽ mở khối nào?

Cho hiện mũi tên từ khối 2 sang khối 1.

Mã 12121 nhỏ hơn mã đầu tiên của khối 2 là 22222. Vì bảng đã xếp tăng dần, có thể loại cả khối 2, 3 và 4.

Ví dụ này dùng nguyên dữ liệu hiện có và cho thấy hướng tìm phụ thuộc vào kết quả so sánh.

#### D. Làm rõ vai trò của vị trí bản ghi

Có thể hỏi thêm

> Nếu cần tìm 32343 thì cách nào nhanh hơn?

- Tìm nhị phân mở khối 2 và gặp ngay bản ghi cần tìm, mất 4,1 ms.
- Quét phải đọc khối 1 và khối 2, mất 4,2 ms theo mô hình của bài.

Như vậy, ngay trên cùng bảng bốn khối, kết quả cũng có thể đổi chiều khi thay mã cần tìm.

Đây là một bổ sung nhỏ nhưng rất hữu ích để chuẩn bị cho cụm **trường hợp xấu nhất** ở `lec12-s02-06`.

### 4.4. `lec12-s02-05` — Dạy quy tắc ra quyết định và cách tính chi phí cho từng vòng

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

Tiếp tục tương tự với khối 3 rồi khối 4.

Nếu giữ bảng hiện tại, có thể đổi cột “Khối còn xét” thành hai cột **Trước khi đọc** và **Sau khi so sánh**. Khi đó sinh viên nhìn thấy trực tiếp quá trình thu hẹp vùng tìm kiếm.

#### B. Rút ra quy tắc áp dụng cho một mã bất kỳ

Đây là phần thiếu quan trọng nhất của trang lời giải.

Sau ví dụ, nên có một khung tổng kết ngắn.

> **Tìm nhị phân trên các khối đã xếp tăng theo khóa chính**
>
> 1. Chọn khối giữa của vùng còn xét. Nếu có hai khối giữa, quy ước chọn khối bên trái.
> 2. Đọc khối và kiểm tra các mã trong đó.
> 3. Nếu tìm thấy, trả về bản ghi.
> 4. Nếu mã cần tìm nhỏ hơn mã đầu khối, giữ phần bên trái.
> 5. Nếu lớn hơn mã cuối khối, giữ phần bên phải.
> 6. Nếu nằm trong khoảng mã của khối nhưng không xuất hiện, kết luận không có.
> 7. Lặp lại cho đến khi tìm thấy hoặc hết khối để xét.

Ghi rõ quy tắc trên giả định toàn bộ bản ghi nằm trong dãy khối chính đã sắp xếp và chưa có khối tràn.

Giả thiết này sẽ được sử dụng lại ở `lec12-s02-07`.

**Hình đề xuất**

Phóng to khối 2 chứa ba mã 22222, 32343, 33456. Phía dưới vẽ bốn hướng quyết định với bốn mã cụ thể.

- **12121** — Nhỏ hơn 22222, đi sang trái.
- **32343** — Có trong khối, trả về bản ghi.
- **76766** — Lớn hơn 33456, đi sang phải.
- **32222** — Nằm trong khoảng mã nhưng không có trong khối, kết luận không tồn tại với giả thiết ban đầu.

Chỉ riêng hình này đã giúp sinh viên hiểu gần như toàn bộ quy tắc tìm nhị phân trên khối và chuẩn bị cho phản ví dụ ở trang cuối.

#### C. Giải thích chính xác vì sao ba khối liền nhau vẫn bị tính ba lần định vị

Câu hiện tại đã giải thích được sự phụ thuộc giữa các lần đọc. Tuy nhiên, cần tách hai điều.

- Thuật toán phải đọc và so sánh xong mới quyết định yêu cầu đọc tiếp theo.
- Mô hình chi phí quy ước mỗi yêu cầu đọc độc lập phải trả một lần định vị.

Việc thứ nhất chưa đủ để suy ra việc thứ hai trong mọi hệ thống lưu trữ thực tế.

Đề nghị viết lại thành

> Quét yêu cầu đọc liên tục từ khối 1 đến khối 4. Tìm nhị phân quyết định từng yêu cầu đọc sau khi so sánh.
>
> **Trong mô hình này, mỗi yêu cầu đọc độc lập được tính một lần định vị, kể cả khi hai khối tình cờ nằm cạnh nhau.**

Điểm này rất đáng làm rõ vì chính hình 2 → 3 → 4 khiến sinh viên có lý do chính đáng để thắc mắc.

#### D. Cho nhìn thấy vì sao quét nhanh hơn

Đặt tên thuật toán trực tiếp cạnh hai dòng tính toán.

\[
T_{\text{quét}}=0{,}4+4=4{,}4\ \mathrm{ms}
\]

\[
T_{\text{nhị phân}}=0{,}3+12=12{,}3\ \mathrm{ms}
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

### 4.5. `lec12-s02-06` — Tách hai câu hỏi đang cạnh tranh sự chú ý

Trang này hiện đồng thời chứa giả thiết, hai dãy chia đôi, các phép tính logarithm, một bảng chi phí và ba dòng so sánh số liệu.

Dòng chú thích mới đã giúp ích cho việc đọc dãy số. Tuy vậy, sinh viên vẫn phải học cách đếm số vòng và giải thích sự đảo chiều về hiệu năng trong cùng một màn hình.

Tôi đề nghị chia thành hai trang hoặc hai trạng thái thay thế nội dung hoàn toàn.

#### Phần 6A — Vì sao 400 khối chỉ cần tối đa chín lần đọc?

Bắt đầu từ ví dụ bốn khối vừa thực hiện, sau đó mới mở rộng sang 400 khối.

**Hình đề xuất**

Đặt dãy bốn khối trước dãy 400 khối.

\[
\underset{1}{4}\to
\underset{2}{2}\to
\underset{3}{\boxed{1}}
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
\underset{9}{\boxed{1}}
\]

Giữ nội dung chú thích đã bổ sung ở bản hiện tại và ghi rõ hai nhãn ngay bên trái dãy số.

- Hàng trên ghi **Số khối còn xét trước khi đọc**.
- Hàng dưới ghi **Lần đọc thứ mấy**.

Đặt cạnh số 1 cuối mỗi dãy một chú thích.

> Chỉ còn một khối có thể chứa kết quả. Ta vẫn phải đọc khối đó để biết có tìm thấy hay không.

Đây là trực giác cho số \(+1\).

**Giải thích bước 25 → 12**

Vẽ một dãy 25 ô nhỏ, gồm 12 ô bên trái, một ô giữa được tô nổi và 12 ô bên phải.

Sau khi kiểm tra khối giữa, nếu còn phải tìm tiếp, chỉ giữ một trong hai phía. Mỗi phía có 12 khối.

Hình này giải thích được cả việc chia đôi và việc làm tròn xuống.

Sau đó mới tổng quát hóa.

- Sau một vòng chưa tìm thấy, số khối còn xét nhiều nhất bằng một nửa, làm tròn xuống.
- Sau \(k\) vòng, số khối còn xét nhiều nhất là \(\lfloor b_r/2^k\rfloor\).
- Sau \(\lfloor\log_2 b_r\rfloor\) vòng, còn nhiều nhất một khối.
- Đọc nốt khối cuối cùng nếu cần.

Với \(b_r\geq1\), số lần đọc tối đa là

\[
\boxed{\lfloor\log_2 b_r\rfloor+1}.
\]

Khi đó phép so sánh lũy thừa đang có trên trang trở nên có ý nghĩa rõ hơn.

\[
2^8=256\leq400<512=2^9
\]

Tám lần thu hẹp đưa vùng tìm kiếm xuống tối đa một khối. Lần đọc thứ chín kiểm tra khối đó.

#### Phần 6B — Khi nào tìm nhị phân có lợi?

Mở đầu bằng câu hỏi

> Bây giờ giả sử bảng có 400 khối thay vì 4 khối. Kết luận vừa rồi có còn đúng không?

Nếu tiếp tục dùng `takes` để liên hệ với những phần khác của bài giảng, cần giới thiệu ngắn gọn tên bảng và khóa đang tìm.

Nếu mục đích duy nhất là thay đổi kích thước dữ liệu, có thể tiếp tục dùng bảng giảng viên giả định đã tăng lên 400 khối. Như vậy sinh viên chỉ phải theo dõi sự thay đổi của một yếu tố.

Đặt hai công thức có tên rõ ràng.

\[
T_{\text{quét, xấu nhất}}=t_S+b_r t_T
\]

\[
T_{\text{nhị phân, xấu nhất}}
=(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Sau đó quy ước cách so sánh.

\[
\Delta T=T_{\text{nhị phân}}-T_{\text{quét}}
\]

- \(\Delta T>0\) nghĩa là quét nhanh hơn.
- \(\Delta T<0\) nghĩa là tìm nhị phân nhanh hơn.

#### Tận dụng lại con số 40

**Đây là cơ hội sư phạm lớn nhất còn bỏ ngỏ ở `lec12-s02-06`.**

Sinh viên đã biết một lần định vị tốn bằng truyền 40 khối. Có thể dùng kết quả này để dự đoán thuật toán nào thắng trước khi tính bằng mili giây.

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

Sinh viên có thể dự đoán được kết quả bằng phép so sánh hai số nguyên rất đơn giản.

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

Giữ cùng thang đo, đặt nhãn của thanh 0,1 ms ở bên ngoài.

Sau khi sinh viên đã hiểu hình, hiện hai phép trừ đang có trên trang.

\[
8-0{,}1=7{,}9\ \mathrm{ms}
\]

\[
32-39{,}1=-7{,}1\ \mathrm{ms}
\]

Kết trang bằng nguyên tắc quan trọng nhất của cả mạch.

> **Tìm nhị phân có lợi khi thời gian tiết kiệm được nhờ đọc ít khối hơn lớn hơn thời gian định vị tăng thêm.**

Đây là kết luận sinh viên có thể mang sang một kích thước bảng mới hoặc một thiết bị có đơn giá I/O khác.

### 4.6. `lec12-s02-07` — Phân biệt khả năng đáp ứng tốc độ và khả năng tìm đúng

Tôi đề nghị giữ tiêu đề “Hai giới hạn” nhưng tổ chức trang thành hai câu hỏi lớn.

#### A. Tìm nhị phân đã đủ nhanh chưa?

Việc bổ sung từ “nối tiếp” rất hữu ích. Bước tiếp theo là phân biệt ngân sách trung bình và giới hạn cho từng lượt tìm.

Giả sử một thiết bị phục vụ tuần tự, không tận dụng bộ nhớ đệm và chỉ xét thời gian I/O.

Để đáp ứng 100 lượt mỗi giây, ngân sách trung bình là

\[
1\,000/100=10\ \mathrm{ms/lượt}.
\]

Với đơn giá 4,1 ms cho một lần đọc độc lập, ngân sách này tương đương

\[
10/4{,}1\approx2{,}44
\]

lần đọc trung bình mỗi lượt.

Nếu muốn mỗi lượt đều hoàn thành phần I/O trong 10 ms thì có thể thực hiện tối đa hai lần đọc độc lập.

Hai phát biểu này khác nhau.

Chẳng hạn, nếu 60 lượt cần hai lần đọc và 40 lượt cần ba lần đọc thì tổng thời gian là

\[
60\cdot8{,}2+40\cdot12{,}3
=984\ \mathrm{ms}.
\]

Hệ thống vẫn có thể hoàn thành 100 lượt trong một giây dù 40 lượt cần ba lần đọc.

Không nhất thiết đưa ví dụ này lên trang chính. Có thể dùng làm câu hỏi kiểm tra hoặc ghi chú giảng viên.

**Cách viết đề xuất trên trang**

> Mục tiêu 100 lượt tìm nối tiếp mỗi giây cho ta ngân sách trung bình 10 ms mỗi lượt.
>
> Để bảo đảm từng lượt đều nằm trong 10 ms, ta chỉ có thể thực hiện tối đa hai lần đọc độc lập.

Giữ hai phép tính hiện tại.

\[
2\cdot4{,}1=8{,}2\leq10
\]

\[
3\cdot4{,}1=12{,}3>10
\]

**Hình đề xuất**

Vẽ ba thanh thời gian có chung một vạch đứng tại 10 ms.

- Thanh thứ nhất gồm hai đoạn 4,1 ms, kết thúc ở 8,2 ms.
- Thanh thứ hai gồm ba đoạn 4,1 ms, kết thúc ở 12,3 ms.
- Thanh thứ ba gồm chín đoạn 4,1 ms, kết thúc ở 36,9 ms.

Ghi nhãn lần lượt **2 lần đọc**, **3 lần đọc** và **Tìm nhị phân, xấu nhất**.

Phần bên phải vạch 10 ms được tô nền nhạt để cho thấy mức vượt ngân sách.

Sau đó mới hiện tổng thời gian khi cả 100 lượt đều cần chín lần đọc.

\[
100\cdot9\cdot4{,}1=3\,690\ \mathrm{ms}
\]

Chốt bằng câu

> **Tìm nhị phân nhanh hơn quét trong ví dụ 400 khối nhưng chưa bảo đảm mục tiêu 100 lượt mỗi giây trong trường hợp xấu nhất.**

Câu này vừa chính xác vừa tạo ra nhu cầu học một phương pháp tìm kiếm tốt hơn.

#### B. Khi nào tìm nhị phân có thể trả lời sai?

Hai tình huống ở trang cuối vi phạm hai giả thiết khác nhau của thuật toán. Nên minh họa lần lượt.

**Tình huống 1 — Tìm theo thuộc tính chưa được sắp xếp**

Giữ bốn tên Mozart, Einstein, Katz, Crick và đặt chúng bên trong các bản ghi thay vì chỉ đặt dưới khối. Hiển thị đồng thời ID và tên để sinh viên nhận ra bảng đang xếp theo ID.

Đặt câu hỏi

> Cần tìm Mozart. Sau khi đọc khối chứa Einstein, có thể loại bỏ các khối bên trái không?

Theo thứ tự chữ cái, Mozart đứng sau Einstein. Nếu áp dụng máy móc quy tắc tìm nhị phân theo tên, sinh viên có thể quyết định đi sang phải.

Nhưng Mozart lại nằm ở khối 1 bên trái.

Cho hiện một mũi tên đi sai sang phải, làm mờ khối 1 rồi khoanh lại Mozart để chỉ ra bản ghi đã bị loại nhầm.

Kết luận

> Chỉ được loại một phía khi thứ tự lưu trữ bảo đảm phía đó không thể chứa kết quả.

Cách tìm đúng đơn giản nhất trong tình huống này là quét bảng để kiểm tra tên, nếu chưa có cấu trúc hỗ trợ tìm theo tên.

**Tình huống 2 — Bản ghi nằm trong khối tràn**

Hình hiện tại có đủ nguyên liệu cho một phản ví dụ rất tốt. Nên khai thác mã 32222 từ `lec12-s02-05` để tạo sự liên tục.

Cho hiện ba trạng thái.

1. Khối 2 chứa `22222 | 32343 | 33456`. Tìm 32222 trong bảng ban đầu và kết luận không có.
2. Chèn bản ghi 32222. Vì khối 2 đầy, bản ghi được đặt sang khối tràn.
3. Tìm lại đúng mã 32222 với cùng thuật toán cũ.

Đặt hai kết quả cạnh nhau.

- Chỉ kiểm tra khối 2 → báo không có.
- Kiểm tra thêm khối tràn liên quan → tìm thấy 32222.

Nếu bổ sung mũi tên từ khối 2 tới khối tràn, ghi rõ đó là liên kết được lưu để thuật toán có thể lần theo. Phân biệt mũi tên này với đường nét đứt mô tả quá trình chèn bản ghi.

Câu kết luận nên viết

> Khi bản ghi có thể nằm ngoài dãy khối chính đã sắp xếp, chỉ tìm nhị phân trên dãy khối chính có thể bỏ sót kết quả.

Cách trình bày này giúp sinh viên thấy chính xác giả thiết nào của thuật toán ban đầu đã thay đổi.

#### C. Kết nối sang chỉ mục

Trang hiện tại kết thúc bằng các giới hạn của phương pháp đang học. Có thể tiến thêm một bước để tạo động cơ cho phần tiếp theo.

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

Có thể giữ nguyên sáu mã trang và tổ chức mỗi trang quanh một câu hỏi mà sinh viên phải trả lời được.

1. **`lec12-s02-00` — Đọc ít khối hơn có chắc nhanh hơn?**
   Cho sinh viên dự đoán giữa đọc bốn khối liên tục và đọc ba khối bằng các yêu cầu riêng.

2. **`lec12-s02-03` — Đọc dữ liệu trên đĩa phải trả những chi phí nào?**
   Minh họa định vị và truyền một khối. So sánh 400 khối liền nhau với 400 khối rải rác. Chốt quy đổi 40 lần truyền.

3. **`lec12-s02-04` — Tìm 76766 thì phải mở những khối nào?**
   Mở từng khối, để sinh viên tự quyết định hướng tìm và đếm số lần thao tác.

4. **`lec12-s02-05` — Vì sao đọc ba khối lại chậm hơn đọc bốn khối?**
   Rút ra quy tắc tìm nhị phân, thử một mã buộc phải rẽ trái và một mã không tồn tại, rồi so sánh hai thanh thời gian.

5. **`lec12-s02-06` — Khi nào tìm nhị phân có lợi?**
   Trước hết đếm số vòng và giải thích logarithm. Sau đó chuyển sang hình so sánh khoản định vị tăng thêm với khoản truyền tiết kiệm được.

6. **`lec12-s02-07` — Tìm nhị phân đã đủ nhanh và đủ tin cậy chưa?**
   Xét ngân sách thời gian, kiểm tra các giả thiết về thứ tự lưu trữ và khối tràn. Kết bằng nhu cầu xây dựng chỉ mục.

Nếu có thể tăng số trang, tôi đề nghị tách `lec12-s02-03`, `lec12-s02-06` và `lec12-s02-07` thành hai trang cho mỗi nội dung.

Nếu cần giữ đúng sáu trang, có thể dùng các lượt bấm thay thế nội dung để đạt hiệu quả tương tự. Nên tránh dồn toàn bộ các thành phần của những lượt bấm lên cùng một trạng thái cuối quá dày.

---

## 6. Ba câu hỏi kiểm tra khả năng tự vận dụng

Tôi đề nghị tiếp tục sử dụng ba bài kiểm tra được nêu trong nhận xét lần trước. Chúng giúp xác định liệu sinh viên đã có thể tự xây dựng lời giải từ những gì vừa học hay chưa.

### Câu 1. Sinh viên có tự đếm được chi phí không? — `lec12-s02-03`

> Đọc liên tục 20 khối hay đọc độc lập hai khối rải rác nhanh hơn?

Theo mô hình của bài,

- Đọc liên tục 20 khối mất \(4+20\cdot0{,}1=6\) ms.
- Đọc độc lập hai khối mất \(2\cdot(4+0{,}1)=8{,}2\) ms.

**Đọc 20 khối nhanh hơn.**

Sinh viên nên giải thích được rằng tiết kiệm một lần định vị đủ bù cho 18 lần truyền tăng thêm.

### Câu 2. Sinh viên có tự chạy được tìm nhị phân không? — `lec12-s02-04`, `lec12-s02-05`, `lec12-s02-07`

> Trong bảng ban đầu chưa có khối tràn, hãy tìm lần lượt 12121 và 32222. Mỗi lần mở khối nào? Vì sao được phép dừng?

- Tìm 12121 → đọc khối 2 rồi khối 1.
- Tìm 32222 → đọc khối 2, nhận thấy mã nằm trong khoảng của khối nhưng không xuất hiện, kết luận không có với giả thiết ban đầu.

Sau khi chèn 32222 vào khối tràn ở `lec12-s02-07`, hỏi lại cùng câu hỏi.

Điểm quan trọng nhất là sinh viên giải thích được vì sao cùng một quyết định từng đúng ở bảng ban đầu lại trở thành quyết định sai sau khi cách tổ chức dữ liệu thay đổi.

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

Câu hỏi này giúp sinh viên tránh học thuộc một kết luận quá đơn giản rằng bảng nhỏ thì quét, bảng lớn thì tìm nhị phân.

---

## 7. Đánh giá tổng kết

Bản hiện tại đã xử lý đúng một số chi tiết được góp ý lần trước. Đặc biệt, cụm “trước mỗi lần đọc” ở `lec12-s02-06` giúp sinh viên hiểu rõ hơn ý nghĩa của dãy chia đôi và lần đọc cuối cùng. Từ “nối tiếp” ở `lec12-s02-07` cũng làm cho lập luận cộng thời gian chặt chẽ hơn.

Các phép tính số học đều nhất quán với mô hình chi phí đang sử dụng. Cặp ví dụ bốn khối và 400 khối vẫn là điểm mạnh nhất của mạch, đặc biệt là cách tách phần thời gian định vị tăng thêm và thời gian truyền tiết kiệm được.

Tuy nhiên, mức cải thiện chủ yếu tập trung ở cách diễn đạt. Khả năng tự thực hiện thuật toán, tự đếm chi phí và tự lựa chọn phương pháp trên dữ liệu mới chưa được hỗ trợ nhiều hơn so với bản trước.

**Nếu chỉ sửa ba việc trong vòng tiếp theo, tôi đề nghị ưu tiên**

1. Cho sinh viên tự mở khối, tự quyết định rẽ trái hoặc rẽ phải và tự xử lý trường hợp không tìm thấy (`lec12-s02-04`, `lec12-s02-05`).
2. Minh họa rõ định vị, truyền dữ liệu và quy ước tính chi phí cho mỗi yêu cầu đọc độc lập (`lec12-s02-03`, `lec12-s02-05`).
3. Tách phần đếm số vòng khỏi phần so sánh chi phí, sử dụng lại quy đổi 40 lần truyền để giải thích sự đảo chiều giữa hai thuật toán (`lec12-s02-06`).

Mạch sẽ đạt hiệu quả cao hơn khi sinh viên có thể tự trả lời ba câu hỏi mà không cần xem lại lời giải mẫu.

- Em cần đọc khối nào tiếp theo?
- Em phải trả thêm bao nhiêu thời gian cho quyết định đó?
- Trong điều kiện nào quyết định này còn đúng và có lợi?

### Điểm đánh giá bản hiện tại

Tôi ghi nhận sự cải thiện ở cách giải thích số vòng và giả thiết xử lý nối tiếp. Điểm của các tiêu chí về khả năng tự thực hiện thuật toán được giữ ở mức tương ứng với những gì sinh viên thực sự có thể kể lại từ mặt trang.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7 |

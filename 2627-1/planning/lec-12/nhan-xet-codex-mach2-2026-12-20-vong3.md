# Nhận xét của Codex: mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `13ce00c`; 6 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach2-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Báo cáo dựa trên sáu ảnh chụp bản hiện tại, các công thức trong `mach.md` và những đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web để đối chiếu. Tệp `mach.md` không có dấu ⟨bấm k⟩, nên tôi đánh giá những gì nhìn thấy ở trạng thái cuối của từng trang, không giả định về các hiệu ứng trình chiếu.

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi trên đĩa và cần biết quét tuyến tính hay tìm nhị phân sẽ nhanh hơn, vì đọc ít khối hơn vẫn có thể mất nhiều thời gian hơn nếu phải định vị nhiều lần. Phần này dạy em cách tính thời gian đọc dữ liệu, dùng nó để so sánh hai cách tìm trên bảng 4 khối và 400 khối, rồi xem tìm nhị phân có đáp ứng được yêu cầu về tốc độ và tìm đúng bản ghi hay không.

*(lec12-s02-00 → lec12-s02-07)*

### 1.2. Các phương pháp và cách chúng hoạt động

#### A. Đọc các khối liền nhau và đọc các khối rải rác — lec12-s02-03

**Ý tưởng.** Nếu có thể đọc liên tục thì em tiết kiệm được thời gian định vị.

Em nhìn hai hàng khối trên hình và hiểu như sau.

- **Đọc liền nhau.** Định vị tới khối đầu tiên, đọc khối đó rồi đọc tiếp các khối bên cạnh cho đến khi đủ 400 khối.
- **Đọc rải rác.** Định vị tới một khối, đọc khối đó, sau đó lại định vị tới khối tiếp theo. Trong ví dụ này, em phải làm như vậy 400 lần.

Cả hai cách đều đọc được cùng số khối. Cách thứ nhất nhanh hơn rất nhiều vì chỉ phải định vị một lần.

Em hiểu sự khác biệt về số lần thao tác. Tuy nhiên, định vị cụ thể là làm gì, khối dữ liệu được truyền từ đâu đến đâu và khi nào nhiều khối được tính chung một lần định vị thì **không rút ra được từ trang chiếu** (lec12-s02-03).

#### B. Phép chọn — lec12-s02-04

**Ý tưởng.** Lấy mọi bản ghi thỏa mãn một điều kiện.

Trong ví dụ này, em cần thực hiện ba việc.

1. Xác định điều kiện cần tìm là mã giảng viên bằng 76766.
2. Tìm bản ghi có mã đó trong bảng giảng viên.
3. Lấy bản ghi tìm được ở khối 4.

Trang cho biết ID là khóa chính. Em hiểu quét tuyến tính và tìm nhị phân là hai cách thực hiện cùng một phép chọn.

Tuy nhiên, hình chỉ hiển thị các mã. Bản ghi được trả về trông như thế nào, vì sao chỉ cần tìm được một bản ghi là có thể dừng và nếu điều kiện có nhiều bản ghi thỏa mãn thì cần tìm tiếp ra sao, **không rút ra được từ trang chiếu** (lec12-s02-04).

#### C. Quét tuyến tính — lec12-s02-04, lec12-s02-05

**Ý tưởng.** Đọc lần lượt các khối từ đầu bảng và kiểm tra các bản ghi trong từng khối.

Em lần theo mũi tên phía trên hình.

1. Bắt đầu ở khối 1, kiểm tra ba mã, chưa thấy 76766.
2. Đọc tiếp khối 2, vẫn chưa thấy.
3. Đọc khối 3, mã lớn nhất mới là 76543.
4. Đọc khối 4 và gặp 76766 ngay ở bản ghi đầu tiên.

Cách này tìm được bản ghi vì em lần lượt kiểm tra các khối cho đến nơi chứa nó. Trong ví dụ, em đọc bốn khối liên tiếp và chỉ định vị một lần.

Nếu tìm một mã không tồn tại, khi nào có thể dừng trước khi đọc hết bảng thì **không rút ra được từ trang chiếu** (lec12-s02-04, lec12-s02-05).

#### D. Tìm nhị phân trên khối — lec12-s02-04 đến lec12-s02-06

**Ý tưởng.** Vì bảng đã xếp theo mã, em có thể đọc một khối giữa rồi loại bỏ những khối chắc chắn không chứa mã cần tìm.

Em kể lại được quá trình tìm 76766.

1. Ban đầu có bốn khối. Em đọc khối 2.
2. Mã lớn nhất của khối 2 là 33456. Mã cần tìm lớn hơn nên em bỏ khối 2 và cả khối 1 ở phía trước.
3. Còn khối 3 và khối 4. Em đọc khối 3.
4. Mã lớn nhất của khối 3 là 76543. Mã cần tìm vẫn lớn hơn nên em bỏ khối 3.
5. Em đọc khối 4 và tìm thấy 76766.

Em được phép bỏ khối 1 dù chưa đọc nó vì bảng đã xếp theo mã. Các mã ở khối 1 còn nhỏ hơn các mã ở khối 2.

Khác với quét tuyến tính, tìm nhị phân có thể bỏ qua những khối chưa đọc. Tuy nhiên, sau mỗi lần đọc, em phải so sánh rồi mới biết sẽ đọc khối nào tiếp theo. Trang lời giải tính một lần định vị cho mỗi vòng.

Em theo được ví dụ này nhưng chưa chắc tự chạy được thuật toán với một mã khác. Những quy tắc sau **không rút ra được từ trang chiếu** (lec12-s02-04, lec12-s02-05, lec12-s02-06).

- Khi có hai khối giữa, chọn khối nào?
- Nếu mã cần tìm nhỏ hơn các mã trong khối vừa đọc thì làm gì?
- Nếu mã cần tìm nằm giữa mã đầu và mã cuối nhưng không xuất hiện trong khối thì làm gì?
- Khi nào được kết luận rằng mã không tồn tại?

Ngoài ra, em thấy tìm nhị phân cũng đọc ba khối nằm cạnh nhau là 2, 3, 4. Em hiểu vì sao phải đợi so sánh, nhưng vì sao việc đợi so sánh luôn phải trả đủ chi phí định vị lại thì **không rút ra được từ trang chiếu** (lec12-s02-03, lec12-s02-05).

#### E. Những trường hợp tìm nhị phân gặp vấn đề — lec12-s02-07

Em thấy hai tình huống có thể làm cách tìm vừa học không còn đáng tin cậy.

- **Tìm theo tên.** Mozart, Einstein, Katz, Crick không được xếp theo thứ tự chữ cái. Khi đọc một tên ở giữa, em không biết có thể bỏ những khối ở bên nào.
- **Bản ghi nằm trong khối tràn.** Mã 32222 lẽ ra thuộc khối 2 nhưng khối này đã đầy. Bản ghi nằm ở một khối khác. Nếu chỉ tìm ở khối 2, em sẽ báo không có dù bản ghi vẫn tồn tại.

Em hiểu được hậu quả của hai tình huống này. Cách tìm đúng trong từng trường hợp, đặc biệt là cách biết phải đọc khối tràn nào, **không rút ra được từ trang chiếu** (lec12-s02-07).

### 1.3. Em hiểu các công thức như thế nào?

#### Công thức 1. Tổng thời gian I/O — lec12-s02-03

\[
T_{\mathrm{I/O}}=b\,t_T+S\,t_S.
\]

Em hiểu thời gian đọc dữ liệu gồm hai khoản.

- \(b\) là số khối thực sự được truyền.
- \(t_T\) là thời gian truyền một khối, ở đây bằng 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian của một lần định vị, ở đây bằng 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu, được tô màu cam.
- \(S\,t_S\) là tổng thời gian định vị, được tô màu xanh.

Em cộng hai khoản để tính thời gian đọc, sau đó dùng kết quả để so sánh các cách đọc.

\[
\frac{4}{0{,}1}=40.
\]

Một lần định vị mất thời gian bằng truyền 40 khối.

Với 400 khối liền nhau,

\[
400\cdot0{,}1+1\cdot4=44\ \mathrm{ms}.
\]

Em mất 40 ms truyền dữ liệu và 4 ms định vị.

Với 400 khối rải rác,

\[
400\cdot0{,}1+400\cdot4=1\,640\ \mathrm{ms}.
\]

Em vẫn mất 40 ms truyền dữ liệu nhưng mất tới 1 600 ms định vị.

Em đọc được trực tiếp hai đơn giá trên trang. Việc đây là những thông số giả định cho ví dụ hay là đặc trưng chung của thiết bị lưu trữ thì **không rút ra được từ trang chiếu** (lec12-s02-03).

#### Công thức 2. Chi phí tìm mã 76766 — lec12-s02-05

Quét tuyến tính đọc bốn khối và định vị một lần.

\[
T_{\text{quét}}=0{,}4+4=4{,}4\ \mathrm{ms}.
\]

Tìm nhị phân đọc ba khối và định vị ba lần.

\[
T_{\text{nhị phân}}=0{,}3+12=12{,}3\ \mathrm{ms}.
\]

Em lấy thời gian tìm nhị phân trừ thời gian quét.

\[
12{,}3-4{,}4=8-0{,}1=7{,}9\ \mathrm{ms}.
\]

Tìm nhị phân tiết kiệm được một lần truyền khối, tức 0,1 ms, nhưng phải định vị thêm hai lần, tức 8 ms. Cuối cùng tìm nhị phân chậm hơn 7,9 ms.

Đây là phép tính em dễ liên hệ với ví dụ nhất. Em vẫn phải tự ghép hai dòng công thức với tên hai thuật toán.

#### Công thức 3. Chi phí quét trong trường hợp xấu nhất — lec12-s02-06

Từ hai dòng đầu trong bảng, em ghép được công thức

\[
T_{\text{quét}}=t_S+b_r t_T.
\]

- \(b_r\) là tổng số khối của bảng.
- Trong trường hợp xấu nhất, em phải đọc hết bảng.
- Vì các khối liền nhau nên em định vị một lần.

Em nhận ra \(b_r\) và \(b\) có ý nghĩa khác nhau. Một số cho biết bảng lớn bao nhiêu, số còn lại cho biết thuật toán thực sự đọc bao nhiêu khối.

#### Công thức 4. Số vòng và chi phí tìm nhị phân — lec12-s02-06

\[
k\leq\lfloor\log_2 b_r\rfloor+1.
\]

Em hiểu mỗi vòng đọc một khối giữa. Nếu phải tìm tiếp thì số khối còn có thể chứa kết quả nhiều nhất bằng một nửa trước đó.

Với bốn khối,

\[
4\to2\to1.
\]

Em đếm được ba lần đọc, đúng với ví dụ 76766.

Với 400 khối,

\[
400\to200\to100\to50\to25\to12\to6\to3\to1.
\]

Em đếm được chín lần đọc.

Mỗi lần đọc gồm một lần định vị và một lần truyền khối. Vì vậy, em nhân thời gian một lần đọc với số lần đọc tối đa để tính giới hạn trên của thời gian tìm.

\[
T_{\text{nhị phân}}
\leq
(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Em có thể đếm được ba và chín lần đọc trên hình. Lập luận tổng quát giải thích dấu lấy phần nguyên dưới và số \(+1\) thì **không rút ra được từ trang chiếu** (lec12-s02-06). Em cũng chưa được chỉ rõ các số phía trên mũi tên là số khối còn xét trước hay sau mỗi lần đọc.

#### Công thức 5. Vì sao kết quả đổi chiều khi bảng lớn lên? — lec12-s02-06

Với bốn khối, quét nhanh hơn 7,9 ms.

Với 400 khối, quét mất

\[
400\cdot0{,}1+4=44\ \mathrm{ms}.
\]

Tìm nhị phân trong trường hợp phải đọc chín khối mất

\[
9\cdot(0{,}1+4)=36{,}9\ \mathrm{ms}.
\]

Em phải tự tính lại để hiểu dòng cuối.

\[
36{,}9-44=32-39{,}1=-7{,}1\ \mathrm{ms}.
\]

- 32 ms là thời gian cho tám lần định vị tăng thêm.
- 39,1 ms là thời gian tiết kiệm được nhờ tránh truyền 391 khối.
- Kết quả âm nghĩa là tìm nhị phân nhanh hơn quét 7,1 ms.

Em thấy khi bảng lớn lên, số khối tránh đọc được có thể đủ để bù cho những lần định vị tăng thêm.

Tên `takes` chỉ bảng gì và tại sao chuyển sang bảng này thì **không rút ra được từ trang chiếu** (lec12-s02-06).

#### Công thức 6. Ngân sách thời gian cho mỗi lượt tìm — lec12-s02-07

\[
1\,000/100=10\ \mathrm{ms}.
\]

Một giây có 1 000 ms. Nếu cần thực hiện 100 lượt tìm trong một giây thì trung bình mỗi lượt có 10 ms.

Một lần đọc riêng mất 4,1 ms, gồm 4 ms định vị và 0,1 ms truyền khối.

\[
2\cdot4{,}1=8{,}2\leq10,
\]

\[
3\cdot4{,}1=12{,}3>10.
\]

Hai lần đọc còn nằm trong 10 ms, ba lần đọc thì vượt quá. Em hiểu vì sao bài giảng muốn giảm số lần đọc xuống còn hai.

Tìm nhị phân trên bảng 400 khối có thể cần chín lần đọc. Nếu cả 100 lượt đều như vậy,

\[
100\cdot9\cdot4{,}1
=3\,690\ \mathrm{ms}>1\,000\ \mathrm{ms}.
\]

Em hiểu rằng trong trường hợp này, tổng thời gian đọc cần thiết vượt quá một giây.

Tuy nhiên, vì sao được cộng thời gian của 100 lượt, liệu các lượt có thể được xử lý song song hay không và vì sao ngân sách trung bình 10 ms lại có nghĩa là *mỗi lượt* bắt buộc đọc tối đa hai lần thì **không rút ra được từ trang chiếu** (lec12-s02-07).

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

### Nhận định chung

**Bản hiện tại có tiến bộ về việc giải thích các con số và động cơ của một số bước tính. Khoảng trống lớn nhất vẫn là khả năng tự thực hiện thuật toán trên một ví dụ mới.**

So với những gì `nhan-xet-truoc.md` mô tả, tôi nhận thấy bốn cải tiến có ý nghĩa.

- `lec12-s02-03` đã ghi trực tiếp thời gian truyền một khối, thời gian định vị và phép quy đổi 40 lần truyền.
- `lec12-s02-04` đã đưa thông tin khóa chính vào ngay trang đặt bài toán.
- `lec12-s02-05` đã giải thích rằng phải so sánh xong mới biết khối tiếp theo.
- `lec12-s02-07` đã tính ngân sách 10 ms và đối chiếu cụ thể hai lần đọc với ba lần đọc.

Đây đều là những thay đổi đúng hướng. Đặc biệt, cải tiến ở trang cuối giúp sinh viên hiểu thêm mục tiêu thiết kế phương pháp tìm kiếm tiếp theo.

Các điểm mạnh đã được ghi nhận ở bản trước như mã màu cam–xanh, ví dụ 76766, hai dãy chia đôi và hình khối tràn vẫn được giữ lại. Tôi không tính những thành phần này là cải tiến mới.

### 2.1. Mở bài bằng nghịch lý đọc ít hơn nhưng chậm hơn — lec12-s02-00

**Mức thực hiện: Chưa thực hiện trên trang mở đầu.**

Trang vẫn giới thiệu tên chủ đề, một câu mô tả mô hình và danh sách từ khóa.

Câu hỏi so sánh hai thuật toán có xuất hiện ở `lec12-s02-03`, nên sinh viên vẫn nhận ra vấn đề cần giải quyết sau khi đi tiếp một trang.

Tuy nhiên, đề xuất sử dụng chính ví dụ bốn khối để tạo một dự đoán ngay khi bắt đầu vẫn chưa được thể hiện.

### 2.2. Giải thích định vị và truyền khối — lec12-s02-03

**Mức thực hiện: Một phần, có cải thiện rõ về liên kết ký hiệu và số liệu.**

Dòng mới

\[
t_T=0{,}1\ \mathrm{ms},\qquad
t_S=4\ \mathrm{ms},\qquad
4/0{,}1=40
\]

giải quyết được một vấn đề của bản trước. Sinh viên không còn phải suy ngược đơn giá từ hai phép tính lớn.

Tiêu đề và phép chia ở cuối hình cũng hỗ trợ nhau tốt. Con số 40 đủ nổi bật để trở thành một kết quả đáng nhớ.

Những đề xuất vẫn chưa thực hiện đầy đủ gồm

- Minh họa một khối được chuyển từ đĩa vào RAM.
- Giải thích bằng hình một lần định vị khác một lần truyền ở điểm nào.
- Ghi rõ các đơn giá là giả định của ví dụ.
- Đặt tên trực tiếp dưới hai dấu ngoặc của công thức.
- Tăng kích thước và đơn giản hóa hình so sánh 400 khối.

Sinh viên đã dễ dàng **tính chi phí khi biết số lần thao tác**, nhưng vẫn gặp khó khăn khi phải **tự đếm số lần thao tác**.

### 2.3. Cho sinh viên dự đoán và tự chạy thuật toán — lec12-s02-04

**Mức thực hiện: Một phần.**

Việc bổ sung cụm “khóa chính” ngay tại trang này là hợp lý. Nó giúp giới hạn bài toán về một trường hợp cụ thể của phép chọn.

Tuy nhiên, sinh viên lần đầu học vẫn phải tự nối kiến thức khóa chính với hai kết luận quan trọng.

- Mỗi ID xuất hiện nhiều nhất một lần.
- Khi tìm được bản ghi có ID cần tìm thì có thể dừng.

Hình đã cho thấy hai đường đọc trên cùng dữ liệu và có câu hỏi trắc nghiệm. Đây là nền tảng tốt cho một hoạt động dự đoán.

Những nội dung sau vẫn chưa thấy trên mặt trang.

- Phân biệt trực quan mã, bản ghi và khối.
- Hai bộ đếm số lần truyền và định vị.
- Ví dụ buộc thuật toán phải rẽ trái.
- Trường hợp tìm không thấy.

Ở trạng thái cuối, sinh viên nhìn thấy cả kết quả và toàn bộ đường đi. Tôi chưa thể xác nhận đề xuất che các khối chưa đọc rồi mở dần theo lượt bấm đã được thực hiện hay chưa.

### 2.4. Biến bảng lời giải thành quá trình ra quyết định — lec12-s02-05

**Mức thực hiện: Một phần, có tiến bộ về giải thích nguyên nhân phát sinh chi phí.**

Câu mới đáng ghi nhận nhất là

> Mỗi vòng chỉ biết khối kế sau khi so, nên định vị lại.

Câu này trả lời đúng một thắc mắc quan trọng của sinh viên khi quan sát đường tìm 2, 3, 4.

Tuy nhiên, câu giải thích còn thiếu một bước. Việc phải đợi kết quả so sánh giải thích tại sao các yêu cầu đọc được đưa ra lần lượt. Việc mỗi yêu cầu phải trả đủ 4 ms định vị là một giả định bổ sung của mô hình.

Bảng mô phỏng ba vòng vẫn tốt ở khả năng kiểm tra lời giải cụ thể. Các đề xuất sau chưa được thực hiện đầy đủ.

- Phân biệt trạng thái trước khi đọc và sau khi loại khối.
- Rút ra quy tắc tổng quát để chạy thuật toán.
- Đếm chi phí ngay trong từng vòng.
- Đặt tên thuật toán cạnh hai kết quả 4,4 ms và 12,3 ms.
- Trực quan hóa bằng hai thanh thời gian.

### 2.5. Tách việc đếm số vòng khỏi việc so sánh chi phí — lec12-s02-06

**Mức thực hiện: Một phần về nội dung, chưa đạt về tổ chức trình bày.**

Hai dãy chia đôi, các số thứ tự bên dưới và khung quanh số 1 vẫn là những thành phần tốt.

Cả hai kết quả nhanh hơn đều được đóng khung, giúp người học tìm được đáp án cuối cùng khá nhanh.

Nhưng phần lớn đề xuất quan trọng của lần trước vẫn còn nguyên giá trị.

- Chưa giải thích số \(+1\).
- Chưa chú thích ý nghĩa hai hàng số.
- Chưa dẫn từ quá trình chia đôi đến logarithm.
- Chưa giới thiệu `takes`.
- Chưa ghi tên thuật toán cạnh các kết quả số.
- Chưa sử dụng lại quy đổi một lần định vị bằng 40 lần truyền.
- Chưa trực quan hóa hai khoản chi phí tăng và giảm.

Đây vẫn là trang cần chỉnh sửa nhiều nhất về bố cục.

### 2.6. Phân biệt giới hạn hiệu năng và tính đúng đắn — lec12-s02-07

**Mức thực hiện: Khá tốt ở phần ngân sách thời gian, một phần ở tổ chức ý và tính chính xác của kết luận.**

Việc bổ sung ba dòng tính 10 ms, 8,2 ms và 12,3 ms là cải tiến sư phạm đáng kể nhất của bản hiện tại.

Ở bản trước, sinh viên chủ yếu nhìn thấy tổng thời gian 3 690 ms vượt quá một giây. Bản hiện tại giúp các em biết cần hướng tới bao nhiêu lần đọc.

Tuy nhiên, phát biểu “mỗi lượt tối đa 2 lần đọc” đang mạnh hơn điều có thể suy ra từ yêu cầu 100 lượt mỗi giây. Điểm này cần sửa để sinh viên không nhầm lẫn giữa ngân sách trung bình và giới hạn bắt buộc cho từng truy vấn.

Bên cạnh đó, trang vẫn cần phân nhóm rõ ba nội dung đang xuất hiện.

- Khả năng đáp ứng 100 lượt mỗi giây.
- Tìm theo thuộc tính chưa được sắp xếp.
- Bản ghi nằm ngoài dãy khối chính.

Hình khối tràn minh họa tốt việc trả lời sai nhưng chưa chỉ ra đường tìm đúng. Câu chuyển sang chỉ mục cũng chưa xuất hiện.

### 2.7. Tổ chức lại toàn mạch và kiểm tra khả năng vận dụng

**Mức thực hiện: Chưa thấy trên mặt trang.**

Sáu trang vẫn giữ cấu trúc gần như bản trước. Không nhất thiết phải tăng số trang nếu có thể dùng các lượt bấm thay thế nội dung.

Ba bài kiểm tra vận dụng được đề xuất lần trước vẫn chưa xuất hiện rõ ràng.

- So sánh 20 khối liền nhau với hai khối rải rác (`lec12-s02-03`).
- Tự tìm 12121 và 32222 (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-07`).
- Lựa chọn thuật toán cho bảng 100 khối (`lec12-s02-06`).

Đây là những bài kiểm tra ngắn, có khả năng phân biệt khá tốt giữa sinh viên hiểu cách làm và sinh viên chỉ theo được lời giải mẫu.

---

## 3. Những vấn đề cần ưu tiên sửa

Theo góc nhìn của sinh viên, tôi đề nghị ưu tiên theo thứ tự sau.

1. **Giúp sinh viên tự chạy được tìm nhị phân trên một mã bất kỳ** (`lec12-s02-04`, `lec12-s02-05`). Ví dụ duy nhất hiện nay tình cờ tạo ra đường đi rất giống quét tuần tự bắt đầu từ khối 2.
2. **Giúp sinh viên hiểu một lần định vị được tính khi nào** (`lec12-s02-03`, `lec12-s02-05`). Đây là điều kiện để tự xây dựng công thức chi phí.
3. **Giúp sinh viên tự giải thích vì sao thuật toán nhanh hơn thay đổi khi bảng lớn lên** (`lec12-s02-06`). Con số 40 đã được giới thiệu rất tốt nhưng chưa được khai thác trở lại.
4. **Sửa kết luận về hai lần đọc và làm rõ giả thiết hiệu năng** (`lec12-s02-07`). Đây là vấn đề về tính chính xác của suy luận.
5. **Giải thích trực quan nguồn gốc logarithm và số \(+1\)** (`lec12-s02-06`). Sinh viên nên đếm được số vòng trước khi phải nhớ công thức.

---

## 4. Góp ý cụ thể cho từng trang

### 4.1. lec12-s02-00 — Đặt một câu hỏi xuyên suốt mạch

Trang mở đầu hiện cho sinh viên biết mình sắp học những khái niệm gì. Có thể tận dụng khoảng trắng để tạo động lực học ngay từ đầu.

Tôi đề nghị giữ tên phần và thay dòng từ khóa bằng câu hỏi lớn.

> **Đọc ba khối có chắc nhanh hơn đọc bốn khối?**

**Hình đề xuất**

Vẽ hai hàng, mỗi hàng có bốn khối cùng kích thước.

- Hàng trên ghi **Quét tuyến tính**, một đường liên tục đi qua khối 1, 2, 3, 4. Cuối hàng ghi “4 khối”.
- Hàng dưới ghi **Tìm nhị phân**, ba mũi tên riêng tới khối 2, 3, 4. Cuối hàng ghi “3 khối”.
- Giữa hai kết quả đặt một dấu hỏi lớn.

Chưa hiển thị thời gian và chưa công bố đáp án.

Dòng dẫn phía dưới có thể viết

> Khi đọc dữ liệu trên đĩa, ta mất thời gian để đến vị trí cần đọc và để chuyển dữ liệu vào bộ nhớ.

Câu hỏi này sẽ được giải quyết ở `lec12-s02-05` rồi được xem xét lại trên bảng lớn hơn ở `lec12-s02-06`. Sinh viên có một vấn đề cụ thể để theo đuổi trong suốt mạch.

### 4.2. lec12-s02-03 — Cho nhìn thấy hai thao tác trước khi tính thời gian

#### A. Minh họa định vị và truyền một khối

Trong hình hiện tại, mũi tên xanh đi xuống các ô vuông, còn màu cam chủ yếu xuất hiện trên thanh thời gian. Sinh viên chưa nhìn thấy dữ liệu di chuyển.

**Hình đề xuất**

Vẽ một vùng phía dưới ghi **Đĩa**, gồm tám khối được đánh số từ 1 đến 8. Phía trên vẽ một vùng ghi **Bộ nhớ chính (RAM)**.

Cho hiện lần lượt.

1. Vị trí đọc ban đầu ở khối 1. Khối 6 được khoanh vì đây là khối cần lấy.
2. Một mũi tên xanh đi tới khối 6, kèm nhãn **Định vị — 4 ms**.
3. Một bản sao màu cam của khối 6 đi lên RAM, kèm nhãn **Truyền một khối — 0,1 ms**.
4. Đọc tiếp khối 7 trong cùng lượt đọc liên tục. Chỉ xuất hiện thêm một mũi tên cam.

Sau bước cuối, đặt hai con số cạnh nhau.

- Đọc một khối mất 4,1 ms.
- Đọc liên tục hai khối mất 4,2 ms.

Sinh viên sẽ thấy ngay rằng đọc thêm một khối trong cùng lượt đọc liên tục có thể rất rẻ.

Đặt một ghi chú nhỏ ngay trên hình.

> Mô hình đơn giản hóa. Các đơn giá được giả định cho ví dụ này.

#### B. Ghi tên trực tiếp vào công thức

Thay `(1)` và `(2)` cùng dòng chú thích riêng bằng

\[
T_{\mathrm{I/O}}=
\underbrace{b\,t_T}_{\text{Thời gian truyền}}
+
\underbrace{S\,t_S}_{\text{Thời gian định vị}}.
\]

Giữ màu cam và xanh như hiện nay.

Dòng đơn giá mới của bản hiện tại nên được giữ nguyên vì đã giải quyết khá tốt việc đối chiếu ký hiệu với số liệu.

#### C. Đơn giản hóa hình so sánh 400 khối

Hình hiện tại có thanh 44 ms rất ngắn, một khung phóng đại nét đứt và nhiều nhãn nhỏ. Khi trình chiếu trong giảng đường, sinh viên ở xa có thể khó nhận ra các thành phần.

Sau khi giải thích hai thao tác, nên thay hình ban đầu bằng hai hàng rộng gần hết trang.

- **400 khối liền nhau** — Một mũi tên xanh, 400 lần truyền, 1 lần định vị. Thanh thời gian ghi 40 ms truyền và 4 ms định vị.
- **400 khối rải rác** — Nhiều mũi tên xanh, 400 lần truyền, 400 lần định vị. Thanh thời gian ghi 40 ms truyền và 1 600 ms định vị.

Giữ cùng thang đo thời gian, đặt nhãn bên ngoài thanh ngắn. Có thể dùng dấu ba chấm để biểu diễn các khối được lược bớt ở cả hai hàng.

Kết trang bằng câu

> **Một lần định vị tốn thời gian bằng truyền 40 khối. Hãy nhớ con số này khi chọn thuật toán.**

### 4.3. lec12-s02-04 — Biến hình minh họa thành một bài tập dự đoán

#### A. Làm rõ đối tượng đang tìm

Câu “khóa chính ID = 76766” hiện hơi dễ khiến người mới học lẫn lộn giữa thuộc tính khóa chính và điều kiện chọn.

Có thể viết lại thành

> Bảng giảng viên được xếp tăng dần theo ID. Mỗi ID là duy nhất. Mỗi khối chứa ba bản ghi.
>
> Hãy lấy bản ghi giảng viên có ID bằng 76766.

Thêm một chú thích dưới hình.

> Hình chỉ hiển thị ID của từng bản ghi.

Khi tìm thấy kết quả, cho hiện một hình phóng to của bản ghi, chẳng hạn một hàng có các trường ID, tên, khoa, trong đó ID là 76766 và các trường chưa cần dùng được biểu diễn bằng dấu ba chấm.

Sinh viên sẽ phân biệt được ba đơn vị.

- Mã dùng để so sánh.
- Bản ghi là kết quả cần lấy.
- Khối là đơn vị phải đọc từ đĩa.

#### B. Chỉ mở nội dung khối khi thuật toán đọc khối đó

Đây là thay đổi tôi ưu tiên nhất ở trang này.

Khi toàn bộ 12 mã đều hiện sẵn, người học chỉ cần nhìn vào ô được đóng khung để tìm thấy đáp án. Hoạt động quan trọng nhất của tìm kiếm trên đĩa là quyết định phải đọc khối nào khi chưa biết nội dung của nó.

**Trình tự bấm đề xuất**

1. Hiện bốn khối đóng, chỉ có số thứ tự.
2. Hiện yêu cầu tìm 76766 và hỏi quét tuyến tính bắt đầu từ đâu.
3. Mở lần lượt bốn khối theo đường quét. Cập nhật hai bộ đếm **Đã truyền** và **Đã định vị**.
4. Đóng lại bốn khối và đưa hai bộ đếm về 0.
5. Hỏi tìm nhị phân nên mở khối nào trước.
6. Mở khối 2, khoanh 33456 và yêu cầu sinh viên chọn những khối có thể loại.
7. Tiếp tục với khối 3 rồi khối 4.
8. Đặt kết quả đếm của hai cách cạnh nhau và yêu cầu sinh viên dự đoán cách nào nhanh hơn.

Ở trạng thái cuối, sinh viên tự thu được

- Quét có 4 lần truyền và 1 lần định vị.
- Tìm nhị phân có 3 lần truyền và 3 lần định vị.

Lúc này câu hỏi trắc nghiệm hiện có sẽ phát huy hiệu quả tốt hơn.

#### C. Bổ sung ngay một lần rẽ trái

Đường tìm 2 → 3 → 4 có một nhược điểm sư phạm đáng chú ý. Sinh viên có thể nhầm tìm nhị phân với việc bắt đầu ở giữa rồi đọc lần lượt sang phải.

Chỉ cần thêm một câu hỏi ngắn.

> Nếu bây giờ cần tìm 12121, sau khi mở khối 2, em sẽ mở khối nào?

Cho hiện một mũi tên từ khối 2 sang khối 1.

Mã 12121 nhỏ hơn mã đầu tiên của khối 2 là 22222. Vì bảng đã xếp tăng dần, có thể loại cả khối 2, 3 và 4.

Ví dụ này tận dụng nguyên dữ liệu hiện có và giúp sinh viên nhận ra quyết định tiếp theo phụ thuộc vào kết quả so sánh.

### 4.4. lec12-s02-05 — Làm rõ quy tắc thuật toán và nguyên nhân phát sinh chi phí

#### A. Tách trạng thái trước khi đọc khỏi trạng thái sau khi so sánh

Cột “Khối còn xét” hiện dùng đồng thời chữ xám, gạch ngang, khung và chữ đậm. Ở vòng đầu, khối 2 vừa được đóng khung vừa bị gạch.

Sinh viên phải tự đoán thời điểm mà mỗi kiểu đánh dấu biểu diễn.

**Hình đề xuất**

Giữ bốn khối ở cùng vị trí qua cả ba vòng.

- Nền trắng cho khối còn có thể chứa kết quả.
- Viền xanh đậm cho khối đang đọc.
- Nền xám cho khối đã bị loại.
- Viền nổi bật cho bản ghi tìm thấy.

Ở vòng đầu, trước hết mở khối 2 với ba mã. Khoanh 33456 rồi hiện câu

> 76766 lớn hơn mọi mã trong khối 2. Vì bảng đã xếp tăng dần, khối 1 cũng không thể chứa 76766.

Sau đó mới làm mờ khối 1 và khối 2.

Thực hiện tương tự với khối 3 rồi khối 4.

Nếu muốn giữ bảng hiện tại, có thể đổi cột “Khối còn xét” thành hai cột **Trước khi đọc** và **Sau khi so sánh**. Khi đó, sinh viên có thể quan sát trực tiếp quá trình thu hẹp vùng tìm kiếm.

#### B. Rút ra quy tắc tìm nhị phân áp dụng cho mã bất kỳ

Đây là phần thiếu quan trọng nhất của trang lời giải.

Sau ví dụ, nên có một khung tổng kết ngắn.

> **Tìm nhị phân trên các khối đã xếp tăng theo khóa chính**
>
> 1. Chọn khối giữa của vùng còn xét. Nếu có hai khối giữa, quy ước chọn khối bên trái.
> 2. Đọc khối và kiểm tra các mã trong đó.
> 3. Nếu tìm thấy mã cần tìm, trả về bản ghi.
> 4. Nếu mã cần tìm nhỏ hơn mã đầu khối, giữ phần bên trái.
> 5. Nếu lớn hơn mã cuối khối, giữ phần bên phải.
> 6. Nếu nằm trong khoảng mã của khối nhưng không xuất hiện, kết luận không có.
> 7. Lặp lại cho đến khi tìm thấy hoặc hết khối để xét.

Ghi rõ quy tắc trên giả định toàn bộ bản ghi nằm trong dãy khối chính đã sắp xếp, chưa có khối tràn.

Giả thiết này sẽ được sử dụng lại ở `lec12-s02-07`.

#### C. Làm rõ vì sao ba khối liền nhau vẫn bị tính ba lần định vị

Câu giải thích mới của bản hiện tại nên được giữ, đồng thời bổ sung quy ước của mô hình.

> Quét yêu cầu đọc liên tục từ khối 1 đến khối 4.
>
> Tìm nhị phân phải đọc và so sánh xong mới quyết định yêu cầu đọc tiếp theo.
>
> **Trong mô hình này, mỗi yêu cầu đọc độc lập được tính một lần định vị, kể cả khi hai khối tình cờ nằm cạnh nhau.**

Có thể ghi chú thêm rằng thời gian thực tế còn phụ thuộc vào vị trí đọc, bộ nhớ đệm và khả năng đọc trước của hệ thống.

**Hình đề xuất**

Vẽ hai đường thời gian, dùng các đoạn xanh cho định vị và cam cho truyền.

- Quét có một đoạn xanh, sau đó là bốn đoạn cam liên tiếp.
- Tìm nhị phân có ba cặp xanh–cam. Giữa các cặp đặt một hình thoi nhỏ ghi “So sánh”.

Hình thoi là chi tiết rất có ích. Sinh viên sẽ nhìn thấy nơi phát sinh sự phụ thuộc giữa các lần đọc.

#### D. Cho nhìn thấy vì sao quét nhanh hơn

Đặt tên thuật toán trực tiếp cạnh hai dòng tính toán.

\[
T_{\text{quét}}=0{,}4+4=4{,}4\ \mathrm{ms}
\]

\[
T_{\text{nhị phân}}=0{,}3+12=12{,}3\ \mathrm{ms}
\]

Phía dưới dùng hai thanh thời gian cùng tỉ lệ.

- Thanh quét gồm 4 ms xanh và 0,4 ms cam.
- Thanh tìm nhị phân gồm 12 ms xanh và 0,3 ms cam.

Giữ phép trừ hiện tại và bổ sung lời giải thích.

> Tiết kiệm một lần truyền, được 0,1 ms.
> Định vị thêm hai lần, mất 8 ms.
> **Tìm nhị phân chậm hơn 7,9 ms.**

Đây cũng là thời điểm thích hợp để trả lời câu hỏi đã đặt tại `lec12-s02-00`.

### 4.5. lec12-s02-06 — Tách hai câu hỏi đang cạnh tranh sự chú ý

Trang hiện tại đồng thời chứa giả thiết, hai dãy chia đôi, hai phép tính logarithm, một bảng chi phí và ba dòng so sánh số liệu.

Sinh viên vừa phải học cách đếm số vòng, vừa phải hiểu tại sao tìm nhị phân có thể trở nên nhanh hơn. Hai mục tiêu này nên được trình bày lần lượt.

#### Phần 6A — Vì sao 400 khối chỉ cần tối đa chín lần đọc?

Bắt đầu từ ví dụ bốn khối vừa thực hiện.

**Hình đề xuất**

Đặt dãy bốn khối trước dãy 400 khối.

\[
\underset{1}{4}
\to\underset{2}{2}
\to\underset{3}{\boxed{1}}
\]

\[
\underset{1}{400}
\to\underset{2}{200}
\to\underset{3}{100}
\to\underset{4}{50}
\to\underset{5}{25}
\to\underset{6}{12}
\to\underset{7}{6}
\to\underset{8}{3}
\to\underset{9}{\boxed{1}}.
\]

Ghi rõ hai nhãn.

- Hàng trên là **Số khối còn có thể chứa kết quả trước khi đọc**.
- Hàng dưới là **Lần đọc thứ mấy**.

Đặt cạnh số 1 cuối mỗi dãy một chú thích.

> Chỉ còn một khối có thể chứa kết quả. Ta vẫn phải đọc khối đó để biết có tìm thấy hay không.

Đây chính là trực giác cho số \(+1\).

Bước tiếp theo nên giải thích tại sao 25 chuyển thành 12. Khi đọc khối giữa trong 25 khối, khối giữa đã được kiểm tra, còn 12 khối mỗi bên. Dù giữ bên nào cũng chỉ còn nhiều nhất 12 khối.

Sau đó mới tổng quát hóa.

- Sau một vòng chưa tìm thấy, số khối còn xét nhiều nhất bằng một nửa, làm tròn xuống.
- Sau \(k\) vòng, số khối còn xét nhiều nhất là \(\lfloor b_r/2^k\rfloor\).
- Sau \(\lfloor\log_2 b_r\rfloor\) vòng, còn nhiều nhất một khối.
- Đọc nốt khối cuối cùng nếu cần.

Với \(b_r\geq1\), số lần đọc tối đa là

\[
\boxed{\lfloor\log_2 b_r\rfloor+1}.
\]

Có thể thêm một kiểm tra trực quan rất ngắn với 400 khối.

\[
2^8=256\leq400<512=2^9.
\]

Tám lần thu hẹp đưa vùng tìm kiếm xuống tối đa một khối. Lần đọc thứ chín kiểm tra khối đó.

#### Phần 6B — Khi nào tìm nhị phân có lợi?

Nên mở đầu phần này bằng câu

> Bây giờ giả sử bảng có 400 khối thay vì 4 khối. Kết luận vừa rồi có còn đúng không?

Nếu cần tiếp tục dùng `takes` để liên hệ với các phần khác của bài giảng, hãy giới thiệu tên bảng và khóa đang tìm bằng một câu. Nếu mục đích duy nhất là thay đổi kích thước dữ liệu, có thể tiếp tục dùng bảng giảng viên giả định đã tăng lên 400 khối.

Đặt hai công thức có tên rõ ràng.

\[
T_{\text{quét}}=t_S+b_r t_T
\]

\[
T_{\text{nhị phân, xấu nhất}}
=(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T).
\]

Sau đó quy ước cách so sánh.

\[
\Delta T=T_{\text{nhị phân}}-T_{\text{quét}}.
\]

- \(\Delta T>0\) nghĩa là quét nhanh hơn.
- \(\Delta T<0\) nghĩa là tìm nhị phân nhanh hơn.

#### Tận dụng lại con số 40

Đây là cơ hội sư phạm lớn nhất của `lec12-s02-06`.

Sinh viên đã biết một lần định vị tốn bằng truyền 40 khối. Có thể dùng kết quả này để dự đoán thuật toán nào thắng trước khi tính bằng mili giây.

**Với bảng bốn khối**

- Tìm nhị phân đọc ít hơn một khối.
- Phải định vị thêm hai lần, tương đương truyền 80 khối.
- Tiết kiệm một lần truyền nhưng phát sinh chi phí bằng 80 lần truyền. Quét có lợi hơn.

**Với bảng 400 khối**

- Tìm nhị phân đọc ít hơn 391 khối.
- Phải định vị thêm tám lần, tương đương truyền 320 khối.
- Tiết kiệm 391 lần truyền và phát sinh chi phí bằng 320 lần truyền. Tìm nhị phân có lợi hơn.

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

Giữ cùng đơn vị và thang đo. Đặt nhãn của thanh 0,1 ms ở bên ngoài để vẫn đọc được.

Sau khi sinh viên đã hiểu hình, hiện lại hai phép trừ đang có trên trang.

\[
8-0{,}1=7{,}9\ \mathrm{ms}
\]

\[
32-39{,}1=-7{,}1\ \mathrm{ms}.
\]

Kết trang bằng nguyên tắc quan trọng nhất của cả mạch.

> **Tìm nhị phân có lợi khi thời gian tiết kiệm được nhờ đọc ít khối hơn lớn hơn thời gian định vị tăng thêm.**

Câu này giúp sinh viên lựa chọn phương pháp cho một kích thước bảng mới hoặc một thiết bị có đơn giá I/O khác.

### 4.6. lec12-s02-07 — Phân biệt khả năng đáp ứng tốc độ và khả năng tìm đúng

Tôi đề nghị giữ tiêu đề “Hai giới hạn” nhưng tổ chức trang thành hai câu hỏi.

#### A. Tìm nhị phân đã đủ nhanh chưa?

Phần ngân sách thời gian mới là một cải tiến tốt. Tuy nhiên, cần sửa câu mở đầu để tránh suy luận quá mạnh.

Từ yêu cầu 100 truy vấn mỗi giây, với một thiết bị phục vụ tuần tự, ta thu được ngân sách **trung bình** 10 ms mỗi truy vấn.

Điều đó không bắt buộc mọi truy vấn đều phải hoàn thành trong 10 ms.

Chẳng hạn, theo đúng đơn giá của bài, nếu 99 truy vấn cần hai lần đọc và một truy vấn cần chín lần đọc thì tổng thời gian là

\[
99\cdot8{,}2+36{,}9
=848{,}7\ \mathrm{ms}.
\]

Hệ thống vẫn có thể hoàn thành 100 lượt trong một giây dù có một lượt đọc tới chín lần.

Vì vậy, nên sửa nội dung thành

> Giả sử một thiết bị phục vụ tuần tự, không tận dụng bộ nhớ đệm. Để bảo đảm 100 lượt tìm mỗi giây ngay cả trong trường hợp xấu nhất, ta đặt ngân sách 10 ms cho mỗi lượt.

Sau đó giữ nguyên phép tính

\[
2\cdot4{,}1=8{,}2\leq10,
\qquad
3\cdot4{,}1=12{,}3>10.
\]

Kết luận chính xác hơn là

> Với ngân sách này, mỗi lượt có thể thực hiện tối đa hai lần đọc độc lập.

**Hình đề xuất**

Vẽ ba thanh thời gian có chung một vạch đứng tại 10 ms.

- Thanh thứ nhất gồm hai đoạn 4,1 ms, kết thúc ở 8,2 ms.
- Thanh thứ hai gồm ba đoạn 4,1 ms, kết thúc ở 12,3 ms.
- Thanh thứ ba gồm chín đoạn 4,1 ms, kết thúc ở 36,9 ms.

Ghi nhãn cho ba thanh lần lượt là **2 lần đọc**, **3 lần đọc** và **Tìm nhị phân, xấu nhất**.

Phần bên phải vạch 10 ms được tô nền nhạt để cho thấy mức vượt ngân sách.

Sau đó mới hiện tổng thời gian khi cả 100 lượt đều cần chín lần đọc.

\[
100\cdot9\cdot4{,}1=3\,690\ \mathrm{ms}.
\]

Chốt bằng câu

> Tìm nhị phân nhanh hơn quét trên bảng 400 khối nhưng chưa bảo đảm mục tiêu 100 lượt mỗi giây trong trường hợp xấu nhất.

Đây là một bước chuyển rất tự nhiên từ việc chọn thuật toán tốt hơn sang việc thiết kế thuật toán đáp ứng yêu cầu cụ thể.

#### B. Khi nào tìm nhị phân có thể trả lời sai?

Hai tình huống ở nửa dưới trang hiện vi phạm hai giả thiết khác nhau. Nên minh họa lần lượt.

**Tình huống 1 — Tìm theo thuộc tính chưa được sắp xếp**

Giữ bốn tên Mozart, Einstein, Katz, Crick và đặt chúng bên trong các bản ghi thay vì chỉ đặt dưới khối. Hiển thị đồng thời ID và tên để sinh viên nhận ra bảng đang xếp theo ID.

Đặt câu hỏi

> Cần tìm Mozart. Sau khi đọc khối chứa Einstein, có thể loại bỏ các khối bên trái không?

Theo thứ tự chữ cái, Mozart đứng sau Einstein. Nếu áp dụng máy móc quy tắc tìm nhị phân, sinh viên có thể quyết định đi sang phải.

Nhưng Mozart lại nằm ở khối 1 bên trái.

Cho hiện một mũi tên đi sai sang phải, làm mờ khối 1 rồi khoanh lại Mozart để chỉ ra bản ghi đã bị loại nhầm.

Kết luận

> Chỉ được loại một phía khi thứ tự lưu trữ bảo đảm phía đó không thể chứa kết quả.

**Tình huống 2 — Bản ghi nằm trong khối tràn**

Hình hiện tại đã có đủ nguyên liệu cho một phản ví dụ rất tốt. Nên khai thác mã 32222 từ `lec12-s02-05` để tạo sự liên tục.

Cho hiện ba trạng thái.

1. Khối 2 chứa `22222 | 32343 | 33456`. Tìm 32222 trong bảng ban đầu và kết luận không có.
2. Chèn bản ghi 32222. Vì khối 2 đầy, bản ghi được đặt sang khối tràn.
3. Tìm lại đúng mã 32222 với cùng thuật toán cũ.

Đặt hai kết quả cạnh nhau.

- Chỉ kiểm tra khối 2 → báo không có.
- Kiểm tra thêm khối tràn liên quan → tìm thấy 32222.

Nếu thêm mũi tên từ khối 2 tới khối tràn, ghi rõ đó là liên kết được lưu để thuật toán có thể lần theo. Phân biệt mũi tên này với đường nét đứt mô tả quá trình chèn bản ghi.

Câu kết luận nên viết

> Khi bản ghi có thể nằm ngoài dãy khối chính đã sắp xếp, chỉ tìm nhị phân trên dãy khối chính có thể bỏ sót kết quả.

Cách trình bày này giúp sinh viên thấy chính xác giả thiết nào của thuật toán ban đầu đã thay đổi.

#### C. Kết nối sang chỉ mục

Sau hai giới hạn, nên dành một câu cuối để tạo nhu cầu học phần tiếp theo.

> **Làm thế nào biết cần mở khối nào mà không phải đọc lần lượt chín khối để tìm đường?**

**Hình đề xuất**

Dùng lại bảng giảng viên bốn khối ở `lec12-s02-04`. Phía trên đặt một bảng tra cứu nhỏ chứa mã đầu tiên và địa chỉ của từng khối.

- 10101 → khối 1.
- 22222 → khối 2.
- 45565 → khối 3.
- 76766 → khối 4.

Đưa lại yêu cầu tìm 76766 và tô nổi đường đi từ bảng tra cứu tới khối 4.

Có thể kết bằng câu hỏi

> Nếu bảng tra cứu nhỏ này nằm trong một khối, liệu ta có thể đọc một khối tra cứu rồi một khối dữ liệu?

Câu hỏi vừa gắn với ngân sách hai lần đọc vừa chuẩn bị trực giác về chỉ mục. Chưa cần khẳng định cách tổ chức đơn giản này giải quyết được mọi trường hợp, đặc biệt khi bảng tra cứu lớn lên hoặc dữ liệu có khối tràn.

---

## 5. Đề xuất tổ chức lại mạch với ít thay đổi nhất

Có thể giữ nguyên sáu mã trang và tổ chức mỗi trang quanh một câu hỏi mà sinh viên phải trả lời được.

1. **lec12-s02-00 — Đọc ít khối hơn có chắc nhanh hơn?**
   Cho sinh viên dự đoán giữa đọc bốn khối liên tục và đọc ba khối bằng các yêu cầu riêng.

2. **lec12-s02-03 — Đọc dữ liệu trên đĩa phải trả những chi phí nào?**
   Minh họa định vị và truyền một khối. Sau đó so sánh 400 khối liền nhau với 400 khối rải rác. Chốt quy đổi 40 lần truyền.

3. **lec12-s02-04 — Tìm 76766 thì phải mở những khối nào?**
   Mở từng khối, để sinh viên tự quyết định hướng tìm và đếm số lần thao tác.

4. **lec12-s02-05 — Vì sao đọc ba khối lại chậm hơn đọc bốn khối?**
   Rút ra quy tắc tìm nhị phân, thử một mã buộc phải rẽ trái, giải thích mô hình định vị và so sánh hai thanh thời gian.

5. **lec12-s02-06 — Khi nào tìm nhị phân có lợi?**
   Trước hết đếm số vòng và giải thích logarithm. Sau đó thay nội dung bằng hình so sánh khoản định vị tăng thêm với khoản truyền tiết kiệm được.

6. **lec12-s02-07 — Tìm nhị phân đã đủ nhanh và đủ tin cậy chưa?**
   Xét ngân sách thời gian, kiểm tra các giả thiết về thứ tự lưu trữ và khối tràn. Kết bằng nhu cầu xây dựng chỉ mục.

Nếu có thể tăng số trang, tôi vẫn ưu tiên tách `lec12-s02-03` và `lec12-s02-06` thành hai trang cho mỗi nội dung. Khi đó mạch có tám trang, với mỗi trang tập trung vào một bước nhận thức tương đối rõ ràng.

---

## 6. Ba câu hỏi kiểm tra khả năng tự vận dụng

Tôi đề nghị giữ ba bài kiểm tra được đề xuất ở lần nhận xét trước. Bản hiện tại đã có đủ dữ liệu để đưa chúng vào mà không cần giới thiệu thêm kiến thức mới.

### Câu 1. Sinh viên có tự đếm được chi phí không? — lec12-s02-03

> Đọc liên tục 20 khối hay đọc độc lập hai khối rải rác nhanh hơn?

Theo mô hình của bài,

- Đọc liên tục 20 khối mất \(4+20\cdot0{,}1=6\) ms.
- Đọc độc lập hai khối mất \(2\cdot(4+0{,}1)=8{,}2\) ms.

**Đọc 20 khối nhanh hơn.**

Sinh viên nên giải thích được rằng việc tiết kiệm một lần định vị đủ bù cho 18 lần truyền tăng thêm.

### Câu 2. Sinh viên có tự chạy được tìm nhị phân không? — lec12-s02-04, lec12-s02-05, lec12-s02-07

> Trong bảng ban đầu chưa có khối tràn, hãy tìm lần lượt 12121 và 32222. Mỗi lần mở khối nào? Vì sao được phép dừng?

- Tìm 12121 → đọc khối 2 rồi khối 1.
- Tìm 32222 → đọc khối 2, nhận thấy mã nằm trong khoảng của khối nhưng không xuất hiện, kết luận không có với giả thiết ban đầu.

Sau khi chèn 32222 vào khối tràn ở `lec12-s02-07`, hỏi lại cùng câu hỏi.

Điểm quan trọng nhất là sinh viên giải thích được vì sao cùng một quyết định từng đúng ở bảng ban đầu lại trở thành quyết định sai sau khi cách tổ chức dữ liệu thay đổi.

### Câu 3. Sinh viên có tự lựa chọn được thuật toán không? — lec12-s02-06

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

Bản hiện tại đã cải thiện khả năng đọc công thức, giải thích sự phụ thuộc giữa các lần đọc và xác định mục tiêu hiệu năng. Các phép tính số học đều nhất quán với mô hình chi phí đã sử dụng. Cặp ví dụ bốn khối và 400 khối vẫn là điểm mạnh nhất của mạch.

So với lần nhận xét trước, tôi đánh giá cao hơn ở khả năng liên kết ví dụ với toán học và khả năng dẫn dắt tới yêu cầu giảm số lần đọc. Tuy nhiên, mức cải thiện về trực quan thuật toán còn hạn chế vì sinh viên chủ yếu theo dõi một đường tìm kiếm đã có sẵn.

**Nếu chỉ sửa ba việc trong vòng tiếp theo, tôi đề nghị ưu tiên**

1. Cho sinh viên tự mở khối, tự quyết định rẽ trái hoặc rẽ phải và tự xử lý trường hợp không tìm thấy (`lec12-s02-04`, `lec12-s02-05`).
2. Minh họa rõ định vị, truyền dữ liệu và quy ước tính chi phí cho mỗi yêu cầu đọc độc lập (`lec12-s02-03`, `lec12-s02-05`).
3. Dùng quy đổi 40 lần truyền để giải thích trực quan sự đảo chiều giữa hai thuật toán, đồng thời sửa kết luận về ngân sách hai lần đọc (`lec12-s02-06`, `lec12-s02-07`).

Mạch sẽ đạt hiệu quả cao hơn khi sinh viên có thể tự trả lời ba câu hỏi sau mà không cần xem lại lời giải mẫu. **Em cần đọc khối nào tiếp theo? Em phải trả thêm bao nhiêu thời gian cho quyết định đó? Khi nào quyết định này còn đúng và có lợi?**

### Điểm đánh giá bản hiện tại

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

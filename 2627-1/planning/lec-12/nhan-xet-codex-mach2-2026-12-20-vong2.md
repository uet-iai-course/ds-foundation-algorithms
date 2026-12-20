# Nhận xét của Codex: mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 6 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach2-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Báo cáo dựa trên sáu ảnh chụp bản hiện tại, công thức trong `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web để đối chiếu. Tệp `mach.md` không có dấu ⟨bấm k⟩, vì vậy tôi đánh giá trạng thái cuối của từng trang và không giả định về những hiệu ứng trình chiếu có thể đã được bổ sung.

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em cần tìm một bản ghi trong bảng dữ liệu nằm trên đĩa và muốn biết quét tuyến tính hay tìm nhị phân sẽ nhanh hơn. Đọc ít khối hơn vẫn có thể mất nhiều thời gian hơn vì mỗi lần định vị rất tốn thời gian. Phần này dạy em cách tính hai khoản chi phí, so sánh hai cách tìm trên bảng 4 khối và 400 khối, rồi xem những giới hạn của tìm nhị phân.

*(lec12-s02-00 → lec12-s02-07)*

Em hiểu vấn đề cần giải quyết trong phần này. Sau khi thấy những giới hạn ở cuối phần, phương pháp tiếp theo cần hoạt động như thế nào để khắc phục chúng thì **không rút ra được từ trang chiếu** (lec12-s02-07).

### 1.2. Các phương pháp và cách chúng hoạt động

#### A. Đọc các khối liền nhau và đọc các khối rải rác — lec12-s02-03

**Ý tưởng.** Cùng đọc một lượng dữ liệu, nếu có thể đọc liên tục thì sẽ tiết kiệm được thời gian định vị.

Em hiểu hai cách đọc trong hình như sau.

- **Đọc liền nhau.** Tìm đến khối đầu tiên, sau đó đọc lần lượt các khối tiếp theo cho đến khi đủ 400 khối.
- **Đọc rải rác.** Tìm đến một khối, đọc khối đó, rồi lại tìm đến khối tiếp theo. Trong ví dụ này, em phải thực hiện việc ấy 400 lần.

Cả hai cách đều lấy được cùng lượng dữ liệu. Cách thứ nhất nhanh hơn vì chỉ cần định vị một lần.

Tuy nhiên, nhìn các mũi tên và các ô vuông, em chưa hình dung chính xác định vị là thao tác gì, truyền khối là chuyển dữ liệu từ đâu đến đâu, và vì sao đọc tiếp khối bên cạnh lại không cần tính thêm một lần định vị. Những điều này **không rút ra được từ trang chiếu** (lec12-s02-03).

#### B. Phép chọn — lec12-s02-04

**Ý tưởng.** Lấy tất cả các bản ghi thỏa mãn một điều kiện.

Trong ví dụ này, em thực hiện như sau.

1. Xác định điều kiện cần tìm là mã giảng viên bằng 76766.
2. Tìm trong các khối của bảng giảng viên.
3. Lấy bản ghi có mã 76766, nằm trong khối 4 trên hình.

Em hiểu phép chọn là công việc cần thực hiện. Quét tuyến tính và tìm nhị phân là hai cách thực hiện công việc đó.

Hình chỉ cho em thấy các mã. Bản ghi trả về gồm những thông tin gì và vì sao tìm thấy một bản ghi là có thể dừng dù phép chọn yêu cầu lấy **mọi** bản ghi thỏa điều kiện thì **không rút ra được từ trang chiếu** (lec12-s02-04). Đến lec12-s02-06 em mới thấy giả thiết về khóa chính.

#### C. Quét tuyến tính — lec12-s02-04, lec12-s02-05

**Ý tưởng.** Đọc lần lượt các khối từ đầu bảng và kiểm tra các bản ghi trong mỗi khối.

Em lần theo đường mũi tên phía trên hình.

1. Định vị tới khối 1, đọc ba mã, chưa thấy 76766.
2. Đọc tiếp khối 2, vẫn chưa thấy.
3. Đọc khối 3, mã cuối cùng mới là 76543.
4. Đọc khối 4, gặp 76766 ngay ở bản ghi đầu tiên.

Em tìm được vì đã kiểm tra lần lượt các khối từ đầu đến vị trí chứa bản ghi cần tìm. Em đọc bốn khối nhưng chỉ định vị một lần.

Nếu cần lấy nhiều bản ghi cùng thỏa điều kiện thì phải tiếp tục đến đâu, hoặc trong trường hợp nào có thể dừng sớm khi chưa thấy mã, **không rút ra được từ trang chiếu** (lec12-s02-04, lec12-s02-05).

#### D. Tìm nhị phân trên khối — lec12-s02-04 đến lec12-s02-06

**Ý tưởng.** Nhờ bảng đã xếp theo mã, em có thể đọc một khối ở giữa rồi loại bỏ những khối chắc chắn không chứa mã cần tìm.

Em kể lại được ví dụ 76766.

1. Ban đầu có bốn khối. Em đọc khối 2.
2. Mã lớn nhất trong khối 2 là 33456. Mã cần tìm lớn hơn nên em bỏ cả khối 1 và khối 2.
3. Còn khối 3 và khối 4. Em đọc khối 3.
4. Mã lớn nhất trong khối 3 là 76543. Mã cần tìm vẫn lớn hơn nên em bỏ khối 3.
5. Chỉ còn khối 4. Em đọc khối này và tìm thấy 76766.

Em hiểu vì sao được phép bỏ khối 1 dù chưa đọc nó. Bảng đã xếp theo mã nên những mã trong khối 1 cũng nhỏ hơn mã cần tìm.

Khác với quét tuyến tính, tìm nhị phân có thể bỏ qua những khối chưa đọc. Trong ví dụ, em chỉ đọc ba khối nhưng bị tính ba lần định vị.

Em theo được lời giải này, song chưa chắc tự chạy được thuật toán với một mã khác. Những quy tắc sau **không rút ra được từ trang chiếu** (lec12-s02-04, lec12-s02-05).

- Khi có hai khối giữa, tại sao chọn khối bên trái?
- Khi nào phải chuyển sang tìm ở bên trái?
- Nếu mã cần tìm nằm giữa mã đầu và mã cuối của khối nhưng không xuất hiện trong khối thì làm gì?
- Khi nào được kết luận rằng mã không tồn tại?

Ngoài ra, em thấy đường tìm nhị phân cũng đi qua ba khối liền nhau 2, 3, 4. Trang lời giải nói mỗi vòng tính một lần định vị, nhưng lý do mô hình tính như vậy trong khi quét chỉ tính một lần thì **không rút ra được từ trang chiếu** (lec12-s02-03, lec12-s02-05).

#### E. Khi tìm nhị phân có thể thất bại — lec12-s02-07

Em thấy hai tình huống.

- **Tìm theo tên.** Các tên Mozart, Einstein, Katz, Crick không xếp theo thứ tự chữ cái. Khi đọc một tên ở giữa, em không biết có thể bỏ các khối bên nào.
- **Bản ghi nằm trong khối tràn.** Mã 32222 lẽ ra nằm trong khối 2, nhưng khối này đã đầy. Bản ghi được đặt ở khối tràn. Nếu chỉ kiểm tra khối 2, em sẽ báo không có dù bản ghi vẫn tồn tại.

Em hiểu vì sao cách tìm vừa học có thể trả lời sai. Cách tìm đúng trong những tình huống này, đặc biệt là cách biết cần kiểm tra khối tràn nào, **không rút ra được từ trang chiếu** (lec12-s02-07).

### 1.3. Em hiểu các công thức như thế nào?

#### Công thức 1. Tổng thời gian I/O — lec12-s02-03

\[
T_{\mathrm{I/O}}=b\,t_T+S\,t_S
\]

Em hiểu thời gian đọc dữ liệu gồm hai khoản.

- \(b\) là số khối thực sự được truyền.
- \(t_T\) là thời gian truyền một khối, trong ví dụ là 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian của một lần định vị, trong ví dụ là 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu, được tô màu cam.
- \(S\,t_S\) là tổng thời gian định vị, được tô màu xanh.

Em cộng hai khoản để biết tổng thời gian đọc, sau đó so sánh các cách đọc.

Vì 4 ms bằng 40 lần 0,1 ms nên một lần định vị tốn thời gian bằng truyền 40 khối.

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

Em phải suy ra hai giá trị 0,1 ms và 4 ms từ phép tính. Đây là thông số giả định của bài toán hay đặc trưng chung của thiết bị lưu trữ thì **không rút ra được từ trang chiếu** (lec12-s02-03).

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

Tìm nhị phân tiết kiệm được một lần truyền khối, tức 0,1 ms, nhưng phải trả thêm hai lần định vị, tức 8 ms. Cuối cùng tìm nhị phân chậm hơn 7,9 ms.

Đây là phép tính em thấy dễ liên hệ với ví dụ nhất. Tuy vậy, em vẫn phải tự ghép hai dòng công thức với tên hai thuật toán.

#### Công thức 3. Chi phí quét trong trường hợp xấu nhất — lec12-s02-06

Từ hai dòng đầu của bảng, em ghép được công thức

\[
T_{\text{quét}}=t_S+b_r t_T.
\]

- \(b_r\) là tổng số khối của bảng.
- Trường hợp xấu nhất, em phải đọc hết bảng.
- Các khối liền nhau nên chỉ cần định vị một lần.

Biết kích thước bảng, em tính được thời gian cần để quét toàn bộ bảng.

Em cũng nhận ra \(b_r\) và \(b\) ở trang trước có vai trò khác nhau. Một đại lượng là kích thước bảng, một đại lượng là số khối thực sự được đọc.

#### Công thức 4. Số vòng và chi phí tìm nhị phân — lec12-s02-06

\[
k\leq\lfloor\log_2 b_r\rfloor+1
\]

Em hiểu mỗi vòng đọc một khối giữa. Nếu phải tiếp tục tìm thì số khối còn có thể chứa kết quả giảm xuống nhiều nhất còn một nửa.

Với bốn khối, em thấy

\[
4\to2\to1.
\]

Có ba vị trí tương ứng với ba lần đọc trong ví dụ trước.

Với 400 khối, em thấy

\[
400\to200\to100\to50\to25\to12\to6\to3\to1.
\]

Em đếm được chín vị trí, tương ứng với tối đa chín lần đọc.

Mỗi vòng phải truyền một khối và định vị một lần. Em nhân thời gian một vòng với số vòng tối đa để được giới hạn trên của thời gian tìm.

\[
T_{\text{nhị phân}}
\leq
(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Từ hình em đếm được ba và chín lần đọc. Tuy nhiên, lập luận tổng quát giải thích dấu lấy phần nguyên dưới và số \(+1\) **không rút ra được từ trang chiếu** (lec12-s02-06). Em chưa được chỉ rõ các số phía trên mũi tên là số khối còn xét trước hay sau mỗi lần đọc.

#### Công thức 5. Vì sao kết quả đổi chiều khi bảng lớn lên? — lec12-s02-06

Với bốn khối, quét mất 4,4 ms và tìm nhị phân mất 12,3 ms. Quét nhanh hơn 7,9 ms.

Với 400 khối, quét mất

\[
400\cdot0{,}1+4=44\ \mathrm{ms}.
\]

Tìm nhị phân trong trường hợp phải đọc chín khối mất

\[
9\cdot(0{,}1+4)=36{,}9\ \mathrm{ms}.
\]

Em phải tự tính lại mới hiểu dòng cuối.

\[
32-39{,}1=-7{,}1.
\]

- 32 ms là thời gian cho tám lần định vị tăng thêm.
- 39,1 ms là thời gian tiết kiệm được nhờ tránh truyền 391 khối.
- Kết quả âm nghĩa là tìm nhị phân nhanh hơn quét 7,1 ms.

Em thấy khi bảng lớn lên, số khối tránh đọc được có thể đủ để bù cho những lần định vị tăng thêm.

Tên `takes` chỉ bảng gì, vì sao chuyển sang bảng này và quy ước lấy thời gian của thuật toán nào trừ thuật toán nào thì **không rút ra được từ trang chiếu** (lec12-s02-06) nếu chỉ nhìn riêng trang này.

#### Công thức 6. Khả năng phục vụ 100 truy vấn mỗi giây — lec12-s02-07

\[
100\cdot36{,}9=3\,690\ \mathrm{ms}>1\,000\ \mathrm{ms}.
\]

Em hiểu mỗi giây có 100 truy vấn cần xử lý. Nếu cả 100 truy vấn đều mất 36,9 ms thì tổng thời gian đọc đĩa cần đến 3 690 ms, trong khi một giây chỉ có 1 000 ms.

Em đoán hệ thống có thể không xử lý kịp.

Tuy nhiên, vì sao được cộng thời gian của các truy vấn, liệu chúng có thể thực hiện song song hay không và kết quả này cho phép kết luận điều gì về khả năng phục vụ thực tế thì **không rút ra được từ trang chiếu** (lec12-s02-07).

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

### Nhận định chung

**Bản hiện tại có ví dụ số tốt, nhưng những đề xuất quan trọng nhất của lần nhận xét trước vẫn chưa được thực hiện đầy đủ trên mặt trang.**

Điểm cần lưu ý khi đánh giá là nhiều ưu điểm hiện có, chẳng hạn màu sắc phân biệt hai thành phần chi phí, bảng mô phỏng từng vòng, phép trừ \(8-0{,}1\) và hai dãy giảm một nửa, đã được ghi nhận trong `nhan-xet-truoc.md`. Vì vậy, tôi ghi nhận chất lượng của chúng nhưng không tính toàn bộ là cải tiến mới.

Dưới đây là đối chiếu theo từng nhóm đề xuất.

### 2.1. Mở bài bằng một nghịch lý — lec12-s02-00

**Mức thực hiện: Chưa thực hiện.**

Đề xuất trước yêu cầu đặt ngay câu hỏi “Đọc ít khối hơn có chắc nhanh hơn?” và cho sinh viên dự đoán trên hai đường đọc.

Bản hiện tại vẫn mở bằng tên chủ đề, một câu mô tả mô hình và danh sách từ khóa.

Trang cho biết sắp học gì, nhưng chưa tạo được động lực tìm hiểu. Câu hỏi về hai thuật toán có xuất hiện ở lec12-s02-03, nên ý đồ không bị mất hoàn toàn. Tuy nhiên, cơ hội tạo sự tò mò ngay từ đầu vẫn còn bỏ ngỏ.

### 2.2. Giải thích định vị và truyền khối bằng thao tác cụ thể — lec12-s02-03

**Mức thực hiện: Một phần, hiệu quả còn thấp đối với người mới học.**

Những thành phần đang làm tốt gồm

- Hai trường hợp cùng đọc 400 khối.
- Mũi tên biểu diễn số lần định vị.
- Màu cam và xanh liên hệ được với công thức.
- So sánh thời gian 44 ms và 1 640 ms.

Các đề xuất sau vẫn chưa hiện diện.

- Hình mô tả dữ liệu đi từ đĩa vào RAM.
- Minh họa một lần định vị và một lần truyền.
- Ghi trực tiếp đơn giá 4 ms và 0,1 ms.
- Giải thích các thông số là giả định của mô hình.
- Thay `(1)` và `(2)` bằng tên hai thành phần ngay dưới công thức.
- Tăng kích thước hình so sánh.

Hình hiện tại giúp sinh viên **nhìn thấy sự khác nhau về chi phí**, nhưng chưa giúp các em hình dung đầy đủ nguyên nhân của sự khác nhau ấy.

### 2.3. Cho sinh viên tự dự đoán và chạy thuật toán — lec12-s02-04

**Mức thực hiện: Một phần ở câu hỏi dự đoán, chưa đạt ở khả năng tự thực hiện.**

Trang đã có câu hỏi trắc nghiệm và hai đường tìm kiếm trên cùng một bảng. Đây là cách tổ chức tốt.

Tuy nhiên, những nội dung được đề xuất lần trước vẫn thiếu trên mặt trang.

- Giả thiết ID duy nhất.
- Phân biệt mã, bản ghi và khối.
- Kết quả trả về của phép chọn.
- Ví dụ rẽ trái với mã 12121.
- Bộ đếm số lần truyền và định vị.

Ở trạng thái cuối, cả vị trí 76766 lẫn đường tìm nhị phân đều đã hiện. Tôi chưa thể xác nhận đề xuất về mở từng khối theo lượt bấm đã được thực hiện hay chưa.

### 2.4. Biến bảng lời giải thành quá trình ra quyết định — lec12-s02-05

**Mức thực hiện: Một phần, tốt ở việc theo dõi ví dụ cụ thể.**

Bảng thể hiện được ba vòng, khối được đọc, các mã trong khối và kết quả so sánh. Sinh viên có thể kiểm tra từng con số.

Trang cũng nêu rõ mô hình tính một lần định vị cho mỗi vòng tìm nhị phân. Đây là thông tin rất cần thiết, dù nhận xét trước cho thấy quy ước này đã có từ bản cũ.

Những điểm còn thiếu gồm

- Quy tắc tổng quát để rẽ trái, rẽ phải và kết luận không tìm thấy.
- Giải thích vì sao mỗi vòng được xem là một yêu cầu đọc độc lập.
- Bộ đếm chi phí đi cùng từng vòng.
- Hai thanh thời gian có tên thuật toán.
- Kết luận bằng lời về khoản tiết kiệm và khoản phát sinh.

Bảng hiện giúp sinh viên trả lời “Thuật toán vừa làm gì?”. Câu hỏi “Nếu thay mã cần tìm, em sẽ làm gì tiếp theo?” vẫn chưa được giải quyết tốt.

### 2.5. Tách việc đếm số vòng khỏi việc so sánh chi phí — lec12-s02-06

**Mức thực hiện: Một phần ở nội dung toán học, chưa thực hiện ở tổ chức trình bày.**

Hai dãy giảm một nửa, các số thứ tự bên dưới và khung quanh số 1 là những thành phần trực quan hữu ích. Các phép tính đều đúng theo mô hình đang sử dụng.

Tuy nhiên, các đề xuất quan trọng sau vẫn chưa được thể hiện.

- Tách thành hai bước trình bày độc lập.
- Giải thích tại sao còn một khối vẫn phải đọc.
- Dẫn từ việc chia đôi đến công thức logarithm.
- Giới thiệu bảng `takes`.
- Ghi tên hai thuật toán cạnh kết quả.
- Biểu diễn bằng hình hai khoản định vị tăng thêm và truyền khối tiết kiệm được.
- Sử dụng lại quy đổi một lần định vị bằng 40 lần truyền.

Đây vẫn là trang có mật độ thông tin lớn nhất và cần chỉnh sửa nhiều nhất về bố cục.

### 2.6. Phân biệt giới hạn hiệu năng và tính đúng đắn — lec12-s02-07

**Mức thực hiện: Một phần, có cải thiện về cách phát biểu.**

Câu “Khối tràn bị bỏ sót” chính xác hơn cách phát biểu “Khối tràn phá thứ tự” được nhắc tới trong nhận xét trước. Hình mã 32222 cũng minh họa được hậu quả cụ thể của việc chỉ tìm trong các khối chính.

Tuy nhiên, trang vẫn đặt ba nội dung dưới tiêu đề “Hai giới hạn” mà chưa phân nhóm rõ ràng.

- Yêu cầu 100 truy vấn mỗi giây.
- Tìm theo thuộc tính chưa được sắp xếp.
- Bản ghi nằm trong khối tràn.

Giả thiết thực hiện tuần tự, hình trục thời gian, cách tìm tiếp ở khối tràn và câu chuyển sang chỉ mục vẫn chưa xuất hiện.

### 2.7. Tổ chức lại toàn mạch và kiểm tra khả năng vận dụng

**Mức thực hiện: Chưa thấy trên mặt trang.**

Bản hiện tại vẫn gồm sáu trang theo cấu trúc cũ. Việc giữ sáu trang hoàn toàn có thể phù hợp nếu sử dụng các lượt bấm thay thế nội dung hợp lý.

Ba câu hỏi vận dụng được đề xuất lần trước vẫn chưa xuất hiện trong phần tài liệu được cung cấp.

- Đọc 20 khối liền nhau hay hai khối rải rác nhanh hơn? (lec12-s02-03)
- Tìm 12121 và 32222 thì đi qua những khối nào? (lec12-s02-04, lec12-s02-05)
- Với bảng 100 khối, thuật toán nào nhanh hơn? (lec12-s02-06)

Đây là những câu hỏi có giá trị cao vì chúng kiểm tra khả năng tự suy luận từ kiến thức vừa học.

---

## 3. Những vấn đề nên ưu tiên sửa

Theo góc nhìn của sinh viên, có ba khoảng trống quan trọng nhất trong mạch hiện tại.

1. **Chưa hình dung được thao tác đang được tính tiền** (lec12-s02-03, lec12-s02-05). Sinh viên biết thay số nhưng có thể chưa biết tự đếm số lần định vị.
2. **Chưa tự thực hiện được tìm nhị phân trên một dữ liệu mới** (lec12-s02-04, lec12-s02-05). Đường tìm duy nhất trên hình rất giống quét tuần tự bắt đầu từ khối 2.
3. **Chưa có một nguyên tắc trực quan để lựa chọn thuật toán** (lec12-s02-06). Sinh viên thấy hai kết quả trái ngược nhưng phải tự giải mã nguyên nhân từ các phép trừ.

Ba vấn đề này nên được giải quyết trước khi dành thêm công sức cho trang trí hoặc bổ sung ví dụ số mới.

## 4. Góp ý cụ thể cho từng trang

### 4.1. lec12-s02-00 — Cho sinh viên một câu hỏi để mang theo suốt mạch

Trang hiện tại có nhiều khoảng trắng có thể tận dụng. Dòng từ khóa cuối trang tương đối dài nhưng đóng góp ít cho trực giác.

Tôi đề nghị giữ tên phần và thay phần mô tả bên dưới bằng câu hỏi lớn.

> **Đọc ít khối hơn có chắc nhanh hơn?**

**Hình đề xuất**

Vẽ hai hàng cùng có bốn khối.

- Hàng trên ghi **Quét tuyến tính**, một đường liên tục đi qua cả bốn khối. Cuối hàng ghi **Đọc 4 khối**.
- Hàng dưới ghi **Tìm nhị phân**, ba mũi tên tới các khối 2, 3, 4. Cuối hàng ghi **Đọc 3 khối**.
- Đặt dấu hỏi lớn giữa hai kết quả.

Chưa cho biết thời gian.

Dòng dẫn bên dưới có thể viết

> Khi đọc dữ liệu trên đĩa, ta mất thời gian để đến vị trí cần đọc và để chuyển dữ liệu vào bộ nhớ.

Câu hỏi này sẽ được trả lời lần thứ nhất tại lec12-s02-05 và được xem xét lại tại lec12-s02-06. Như vậy, cả mạch có một vấn đề xuyên suốt.

### 4.2. lec12-s02-03 — Cho thấy hai thao tác trước khi cộng hai khoản chi phí

#### Vấn đề thứ nhất. Sinh viên chưa thấy dữ liệu di chuyển

Trong hình hiện tại, mũi tên xanh đi xuống các ô vuông, còn màu cam chủ yếu xuất hiện trên thanh thời gian. Người học chưa nhìn thấy một khối được truyền đi đâu.

**Hình đề xuất — Đọc một khối từ đĩa vào RAM**

Phía dưới vẽ tám khối trên đĩa, đánh số từ 1 đến 8. Phía trên vẽ một vùng chứa ghi **Bộ nhớ chính (RAM)**.

Cho hiện lần lượt.

1. Đầu đọc đang ở khối 1. Khối 6 được tô viền vì đây là khối cần đọc.
2. Một mũi tên xanh chạy tới khối 6, ghi **Định vị — 4 ms**.
3. Một bản sao màu cam của khối 6 đi lên RAM, ghi **Truyền một khối — 0,1 ms**.
4. Đọc tiếp khối 7 trong cùng lượt đọc liên tục, chỉ phát sinh thêm phần truyền màu cam.

Ghi chú ngắn rằng đây là mô hình đơn giản hóa với các thông số giả định.

Sau khi sinh viên đã nhìn thấy hai thao tác, mới đưa công thức

\[
T_{\mathrm{I/O}}=
\underbrace{b\,t_T}_{\text{Thời gian truyền}}
+
\underbrace{S\,t_S}_{\text{Thời gian định vị}}.
\]

Có thể bỏ một dòng chú thích riêng bằng cách ghi tên trực tiếp dưới hai dấu ngoặc.

#### Vấn đề thứ hai. Hình so sánh 400 khối đang quá nhỏ

Trên ảnh 1600 × 900, hình chiếm khoảng nửa chiều rộng trang nhưng chiều cao sử dụng khá ít. Nhãn số nhỏ, thanh 44 ms có thêm khung phóng đại và đường nét đứt, khiến sinh viên phải giải mã nhiều chi tiết cùng lúc.

Tôi đề nghị dùng hai hàng rộng hết trang sau khi đã giải thích hai thao tác.

- **400 khối liền nhau** — một mũi tên xanh, một dãy khối liên tục, ghi rõ 400 lần truyền và một lần định vị. Dưới hình ghi \(40+4=44\) ms.
- **400 khối rải rác** — nhiều mũi tên xanh, các khối cách nhau, ghi rõ 400 lần truyền và 400 lần định vị. Dưới hình ghi \(40+1\,600=1\,640\) ms.

Giữ hai thanh thời gian cùng tỉ lệ và đặt nhãn số bên ngoài thanh ngắn.

Kết trang bằng hai nhận xét.

> Cùng đọc 400 khối, thời gian có thể chênh nhau hơn 37 lần.
>
> **Một lần định vị tốn thời gian bằng truyền 40 khối.**

Nhận xét thứ hai sẽ trở thành công cụ suy luận quan trọng ở lec12-s02-06.

### 4.3. lec12-s02-04 — Để sinh viên tự quyết định khối tiếp theo

#### Làm rõ bài toán trước khi chạy thuật toán

Bổ sung ngay phía trên bốn khối.

> Bảng giảng viên được xếp tăng dần theo ID. Mỗi ID là duy nhất. Mỗi khối chứa ba bản ghi.

Ghi thêm một chú thích ngắn dưới hình.

> Hình chỉ hiển thị ID của từng bản ghi. Khi tìm thấy, trả về toàn bộ bản ghi giảng viên.

Như vậy sinh viên phân biệt được ba đơn vị quan trọng.

- **Mã** dùng để so sánh.
- **Bản ghi** là kết quả cần lấy.
- **Khối** là đơn vị phải đọc từ đĩa.

#### Thay cách quan sát lời giải bằng một hoạt động dự đoán

**Trình tự bấm đề xuất**

1. Hiện bốn khối đóng, chỉ có số thứ tự khối.
2. Hiện yêu cầu tìm 76766. Hỏi sinh viên quét tuyến tính bắt đầu từ đâu.
3. Mở từng khối theo đường quét. Cập nhật hai bộ đếm số khối đã truyền và số lần định vị.
4. Đóng lại các khối. Bắt đầu tìm nhị phân và yêu cầu chọn khối đầu tiên.
5. Mở khối 2, khoanh 33456. Hỏi những khối nào có thể loại bỏ.
6. Tiếp tục với khối 3 rồi khối 4.
7. Đặt hai bộ đếm cạnh nhau và yêu cầu dự đoán cách nào nhanh hơn.

Điểm quan trọng là **chỉ hiện nội dung những khối đã đọc**. Khi tất cả các mã đều được nhìn thấy, sinh viên có thể tìm 76766 bằng mắt mà chưa cần hiểu thuật toán.

#### Bổ sung một lần rẽ trái

Giữ nguyên 76766 để bảo toàn ví dụ chi phí. Sau đó hỏi thêm

> Nếu cần tìm 12121, sau khi đọc khối 2, em sẽ đọc khối nào?

Mã 12121 nhỏ hơn mã đầu tiên của khối 2 là 22222. Vì bảng đã xếp tăng dần, có thể bỏ khối 2, 3, 4 và chuyển sang khối 1.

Đây là thay đổi nhỏ nhưng có tác dụng lớn. Nó giúp sinh viên nhận ra đường đi của tìm nhị phân phụ thuộc vào kết quả so sánh.

### 4.4. lec12-s02-05 — Làm rõ quyết định của thuật toán và cách phát sinh chi phí

#### A. Thể hiện trạng thái trước và sau từng vòng

Cột “Khối còn xét” hiện dùng đồng thời khung, chữ đậm, gạch ngang và chữ xám. Đặc biệt ở vòng 1, khối 2 vừa được đóng khung vừa bị gạch, khiến sinh viên phải tự phân biệt trạng thái đang đọc với trạng thái đã loại.

**Hình đề xuất**

Giữ bốn khối ở cùng vị trí qua cả ba vòng.

- Nền trắng cho khối còn khả năng chứa kết quả.
- Viền xanh đậm cho khối đang đọc.
- Nền xám nhạt cho khối đã loại.
- Một màu riêng cho bản ghi tìm thấy.

Ở vòng đầu, cho hiện khối 2 với ba mã và khoanh 33456. Sau đó ghi

> Mọi mã trong khối 2 đều nhỏ hơn 76766. Vì bảng đã xếp tăng dần, khối 1 cũng không thể chứa 76766.

Lúc này mới làm mờ khối 1 và khối 2.

Thực hiện tương tự với khối 3, rồi mở khối 4 và tô nổi 76766.

Nếu muốn giữ bảng hiện tại, nên đổi cột “Khối còn xét” thành hai cột **Trước khi đọc** và **Sau khi so sánh**. Việc này giúp sinh viên hiểu mối quan hệ nhân quả giữa phép so sánh và vùng tìm kiếm mới.

#### B. Rút ra quy tắc có thể áp dụng cho mã bất kỳ

Sau ví dụ, cần một khung tổng kết đủ ngắn để sinh viên có thể kể lại.

> **Tìm nhị phân trên các khối đã xếp theo khóa**
>
> 1. Chọn khối giữa của vùng còn xét. Nếu có hai khối giữa, chọn khối bên trái.
> 2. Đọc khối và kiểm tra các mã.
> 3. Nếu thấy mã cần tìm, trả về bản ghi.
> 4. Nếu mã cần tìm nhỏ hơn mã đầu khối, giữ phần bên trái.
> 5. Nếu lớn hơn mã cuối khối, giữ phần bên phải.
> 6. Nếu nằm trong khoảng mã của khối nhưng không xuất hiện, kết luận không có, với giả thiết chưa có khối tràn và dữ liệu được sắp xếp toàn cục.
> 7. Lặp lại cho đến khi tìm thấy hoặc hết khối để xét.

Đây là phần còn thiếu quan trọng nhất để chuyển từ một ví dụ sang một thuật toán.

#### C. Giải quyết thắc mắc về ba lần định vị

Đặt hai đường đọc cạnh nhau.

- Quét đi qua khối 1, 2, 3, 4 bằng một yêu cầu đọc liên tục.
- Tìm nhị phân lần lượt yêu cầu đọc khối 2, sau khi so sánh mới yêu cầu khối 3, rồi mới quyết định đọc khối 4.

Cho hiện một dòng giải thích.

> Trong mô hình này, mỗi vòng tìm nhị phân là một yêu cầu đọc độc lập và được tính một lần định vị, kể cả khi các khối tình cờ nằm cạnh nhau.

Ghi chú thêm rằng chi phí thực tế có thể khác nếu hệ thống tận dụng được tính liên tiếp hoặc bộ nhớ đệm.

Điều này đặc biệt quan trọng vì sinh viên càng hiểu lec12-s02-03 càng có lý do để thắc mắc về phép tính ở lec12-s02-05.

#### D. Làm nổi bật nguyên nhân quét nhanh hơn

Thay hai dòng công thức không có tên thuật toán bằng hai thanh thời gian cùng tỉ lệ.

- **Quét — 4,4 ms.** Phần xanh dài 4 ms, phần cam dài 0,4 ms.
- **Tìm nhị phân — 12,3 ms.** Phần xanh dài 12 ms, phần cam dài 0,3 ms.

Bên dưới giữ phép tính \(8-0{,}1=7{,}9\), kèm ba dòng giải thích.

> Đọc ít hơn 1 khối, tiết kiệm 0,1 ms.
> Định vị thêm 2 lần, tốn 8 ms.
> **Tìm nhị phân chậm hơn 7,9 ms.**

Sinh viên có thể nhìn hình và giải thích đáp án trước khi kiểm tra lại bằng công thức.

### 4.5. lec12-s02-06 — Tách hai câu hỏi đang cạnh tranh sự chú ý

Trang này chứa hai câu hỏi lớn, mỗi câu đều đủ để làm thành một trang riêng.

- Tìm nhị phân phải đọc bao nhiêu khối?
- Khi nào đọc ít khối hơn thực sự có lợi?

Đề xuất tách từ lần nhận xét trước vẫn rất cần thiết.

#### Phần 6A — Vì sao 400 khối chỉ cần tối đa chín lần đọc?

Bắt đầu từ ví dụ nhỏ vừa chạy, sau đó mới mở rộng sang 400 khối.

**Hình đề xuất**

Vẽ hai dãy số song song. Dãy bốn khối đặt trước.

\[
4\to2\to\boxed{1}
\]

\[
400\to200\to100\to50\to25\to12\to6\to3\to\boxed{1}
\]

Ghi hai nhãn rõ ràng.

- Hàng trên mỗi dãy là **Số khối còn có thể chứa kết quả trước mỗi lần đọc**.
- Hàng dưới mỗi dãy là **Lần đọc thứ mấy**.

Đặt cạnh số 1 cuối cùng một chú thích.

> Chỉ còn một khối có thể chứa kết quả. Em vẫn phải đọc khối đó để biết kết quả.

Đây là lời giải thích trực quan cho số \(+1\).

Sau đó dẫn tới công thức bằng một lập luận ngắn.

1. Sau một vòng chưa tìm thấy, số khối còn xét nhiều nhất bằng một nửa, làm tròn xuống.
2. Sau \(k\) vòng loại bớt, còn nhiều nhất \(\lfloor b_r/2^k\rfloor\) khối.
3. Sau \(\lfloor\log_2 b_r\rfloor\) vòng như vậy, còn nhiều nhất một khối.
4. Đọc nốt khối cuối cùng nếu cần.

Với \(b_r\geq1\), số lần đọc tối đa của thuật toán đang xét là

\[
\boxed{\lfloor\log_2 b_r\rfloor+1}.
\]

Kiểm tra ngay với hai ví dụ để khép lại lập luận.

- Bốn khối cần tối đa ba lần đọc.
- 400 khối cần tối đa chín lần đọc.

Trang hiện tại đã có gần đủ nguyên liệu cho phần này. Phần cần bổ sung chủ yếu là nhãn và lời giải thích.

#### Phần 6B — Vì sao bảng lớn làm kết quả đổi chiều?

Trước khi tính toán, giới thiệu bảng `takes` bằng một câu. Nếu chỉ muốn thay đổi kích thước dữ liệu, có thể tiếp tục dùng bảng giảng viên giả định đã tăng từ bốn lên 400 khối. Cách này giúp sinh viên tập trung vào đúng yếu tố đang thay đổi.

Đặt hai công thức có tên rõ ràng.

\[
T_{\text{quét}}=t_S+b_r t_T
\]

\[
T_{\text{nhị phân, xấu nhất}}
=(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Sau đó định nghĩa một lần quy ước so sánh.

\[
\Delta T=T_{\text{nhị phân}}-T_{\text{quét}}.
\]

- \(\Delta T>0\) nghĩa là quét nhanh hơn.
- \(\Delta T<0\) nghĩa là tìm nhị phân nhanh hơn.

**Hình đề xuất — Định vị thêm và truyền ít đi**

Vẽ hai nhóm thanh ngang. Trong mỗi nhóm, thanh xanh biểu diễn thời gian định vị tăng thêm, thanh cam biểu diễn thời gian truyền tiết kiệm được.

**Nhóm thứ nhất, bảng bốn khối**

- Thanh xanh ghi **Thêm 2 lần định vị = 8 ms**.
- Thanh cam ghi **Bớt 1 lần truyền = 0,1 ms**.
- Chú thích **Quét nhanh hơn 7,9 ms**.

**Nhóm thứ hai, bảng 400 khối**

- Thanh xanh ghi **Thêm 8 lần định vị = 32 ms**.
- Thanh cam ghi **Bớt 391 lần truyền = 39,1 ms**.
- Chú thích **Tìm nhị phân nhanh hơn 7,1 ms**.

Dùng cùng thang đo thời gian, đặt nhãn bên ngoài thanh 0,1 ms để vẫn đọc được.

Hình này trực tiếp giải thích hai phép trừ đang xuất hiện ở cuối trang. Nên bổ sung đơn vị ms cho cả \(+7{,}9\) và \(-7{,}1\).

#### Tận dụng lại con số 40

Đây là cơ hội sư phạm đáng tiếc nhất mà bản hiện tại vẫn bỏ qua.

Tại lec12-s02-03, sinh viên đã biết một lần định vị tương đương truyền 40 khối. Đến đây, các em có thể dự đoán kết quả mà chưa cần nhân với mili giây.

**Với bốn khối**

- Định vị thêm hai lần, tương đương truyền 80 khối.
- Chỉ tránh được việc truyền một khối.
- Quét có lợi hơn.

**Với 400 khối**

- Định vị thêm tám lần, tương đương truyền 320 khối.
- Tránh được việc truyền 391 khối.
- Tìm nhị phân có lợi hơn.

Đây là lúc nên đưa ra kết luận quan trọng nhất của cả mạch.

> **Tìm nhị phân có lợi khi thời gian tiết kiệm được nhờ đọc ít khối hơn đủ bù cho thời gian định vị tăng thêm.**

Sinh viên nhớ được nguyên tắc này sẽ có khả năng vận dụng mô hình trên nhiều kích thước bảng và thông số thiết bị khác nhau.

### 4.6. lec12-s02-07 — Tách giới hạn về tốc độ và giới hạn về tính đúng đắn

Tôi đề nghị giữ tiêu đề “Hai giới hạn” nhưng tổ chức thành hai câu hỏi rõ ràng.

#### A. Tìm nhị phân đã đủ nhanh chưa?

Bổ sung giả thiết ngay trước phép tính.

> Giả sử một thiết bị đọc đĩa phục vụ tuần tự, không tận dụng bộ nhớ đệm và cả 100 truy vấn đều gặp trường hợp xấu nhất.

**Hình đề xuất**

Vẽ một trục thời gian dài 1 000 ms.

- Mỗi truy vấn chiếm một đoạn dài 36,9 ms.
- Xếp 27 đoạn liên tiếp, tổng cộng 996,3 ms.
- Đoạn thứ 28 vượt qua vạch một giây.
- Phía trên ghi **Mục tiêu 100 truy vấn/giây**.

Sau đó mới hiện

\[
100\cdot36{,}9=3\,690\ \mathrm{ms}.
\]

Kết luận nên giới hạn đúng trong phạm vi mô hình.

> Với các giả thiết trên, tìm nhị phân chưa bảo đảm phục vụ 100 truy vấn mỗi giây trong trường hợp xấu nhất.

Có thể dẫn thêm một bước rất hữu ích để tạo nhu cầu thiết kế thuật toán tiếp theo.

- Một giây có 1 000 ms.
- Muốn phục vụ 100 truy vấn, trung bình mỗi truy vấn có ngân sách 10 ms.
- Một lần đọc độc lập mất 4,1 ms.
- Ngân sách này chỉ đủ cho hai lần đọc độc lập nếu mỗi truy vấn dùng cùng số lần đọc.

**Làm thế nào giảm từ chín lần đọc xuống còn khoảng hai lần?**

Đây là một mục tiêu thiết kế cụ thể để dẫn sang chỉ mục.

#### B. Khi nào tìm nhị phân có thể bỏ sót kết quả?

Nên tách hình hiện tại thành hai tình huống, vì chúng vi phạm hai giả thiết khác nhau.

**Tình huống 1 — Tìm theo thuộc tính chưa được sắp xếp**

Giữ bốn tên Mozart, Einstein, Katz, Crick nhưng hiển thị rõ mỗi tên nằm trong bản ghi nào và mã tương ứng.

Đặt câu hỏi

> Cần tìm Mozart. Sau khi đọc khối chứa Einstein, có thể loại bỏ các khối bên trái không?

Mozart đứng sau Einstein theo thứ tự chữ cái nhưng lại nằm ở khối bên trái trên hình. Sinh viên sẽ thấy ngay hậu quả của việc chọn hướng dựa trên một thứ tự không tồn tại.

Chốt lại bằng câu

> Bảng xếp theo ID không bảo đảm các tên đã xếp theo thứ tự chữ cái.

**Tình huống 2 — Bản ghi nằm trong khối tràn**

Tận dụng lại đúng mã 32222 theo ba trạng thái.

1. Khối 2 chứa `22222 | 32343 | 33456` và đã đầy.
2. Chèn 32222. Vẽ một ô nét đứt giữa 22222 và 32343 rồi cho bản ghi chuyển sang khối tràn.
3. Tìm lại 32222. Hiển thị hai kết quả cạnh nhau.

   - Chỉ kiểm tra khối 2 → báo không có.
   - Kiểm tra thêm khối tràn liên quan → tìm thấy 32222.

Nếu vẽ mũi tên từ khối 2 tới khối tràn, cần ghi rõ đó là liên kết được lưu để thuật toán có thể lần theo. Trong hình hiện tại, đường nét đứt chủ yếu giải thích bản ghi đã được chuyển đi đâu, chưa cho thấy thuật toán sẽ tìm lại nó bằng cách nào.

Kết luận nên phát biểu chính xác.

> Bản ghi có thể nằm ngoài dãy khối chính đã sắp xếp. Chỉ tìm nhị phân trên dãy khối chính có thể bỏ sót kết quả.

#### C. Kết nối sang chỉ mục

Cuối lec12-s02-07, nên dành riêng một câu hỏi chuyển tiếp.

> **Có thể lưu thêm một bảng tra cứu nhỏ để biết cần đọc khối nào trước khi đọc dữ liệu không?**

Bên cạnh câu hỏi, vẽ một bảng nhỏ gồm mã đầu tiên của từng khối và mũi tên trỏ tới khối tương ứng.

- 10101 dẫn tới khối 1.
- 22222 dẫn tới khối 2.
- 45565 dẫn tới khối 3.
- 76766 dẫn tới khối 4.

Đưa lại yêu cầu tìm 76766. Sinh viên sẽ có thể hình dung một hướng giải quyết mới từ chính ví dụ quen thuộc.

Chưa cần giải thích cấu trúc chỉ mục ở đây. Chỉ cần tạo được nhu cầu và trực giác ban đầu cho phần tiếp theo.

---

## 5. Đề xuất tổ chức lại mạch với ít thay đổi nhất

Không nhất thiết phải tăng số trang. Có thể giữ sáu mã trang hiện tại và tổ chức mỗi trang quanh một câu hỏi mà sinh viên phải trả lời được.

1. **lec12-s02-00 — Đọc ít hơn có chắc nhanh hơn?**
   Cho sinh viên dự đoán giữa đọc bốn khối và ba khối.

2. **lec12-s02-03 — Đọc một khối trên đĩa gồm những việc gì?**
   Minh họa định vị và truyền khối. Sau đó thay hình bằng đối chứng 400 khối liền nhau và rải rác.

3. **lec12-s02-04 — Tìm 76766 thì phải đọc những khối nào?**
   Mở từng khối, cho sinh viên quyết định hướng tìm và tự đếm chi phí.

4. **lec12-s02-05 — Vì sao đọc ba khối lại chậm hơn đọc bốn khối?**
   Rút ra quy tắc tìm nhị phân, kiểm tra nhánh trái, giải thích quy ước định vị và so sánh hai thanh thời gian.

5. **lec12-s02-06 — Khi nào tìm nhị phân có lợi?**
   Trước hết đếm số vòng và giải thích logarithm. Sau đó thay nội dung bằng hình so sánh định vị tăng thêm với truyền khối tiết kiệm được.

6. **lec12-s02-07 — Tìm nhị phân đã đủ nhanh và đủ tin cậy chưa?**
   Xét ngân sách thời gian, điều kiện sắp xếp và khối tràn. Kết bằng nhu cầu xây dựng chỉ mục.

Nếu thuận tiện tăng số trang, tôi vẫn ưu tiên phương án tám trang đã đề xuất lần trước, bằng cách tách lec12-s02-03 và lec12-s02-06. Hai trang này đều đang phải giải thích nhiều ý quan trọng cùng lúc.

## 6. Ba câu hỏi kiểm tra sau chỉnh sửa

Tôi đề nghị dùng ba câu hỏi này làm tiêu chuẩn kiểm tra xem bản sửa tiếp theo đã đạt mục tiêu sư phạm hay chưa.

### Câu 1 — Sinh viên có tự đếm được chi phí không? (lec12-s02-03)

> Đọc liên tục 20 khối hay đọc độc lập hai khối rải rác nhanh hơn?

Theo mô hình của bài

- Đọc liên tục 20 khối mất \(4+20\cdot0{,}1=6\) ms.
- Đọc độc lập hai khối mất \(2\cdot(4+0{,}1)=8{,}2\) ms.

Nếu sinh viên trả lời được và giải thích được vì sao, các em đã hiểu vai trò của định vị.

### Câu 2 — Sinh viên có tự chạy được thuật toán không? (lec12-s02-04, lec12-s02-05, lec12-s02-07)

> Trong bảng ban đầu chưa có khối tràn, hãy tìm lần lượt 12121 và 32222. Mỗi lần đọc khối nào? Vì sao được phép dừng?

- Tìm 12121 → đọc khối 2 rồi khối 1.
- Tìm 32222 → đọc khối 2, thấy mã nằm trong khoảng của khối nhưng không xuất hiện, kết luận không có với giả thiết ban đầu.

Sau khi đưa 32222 vào khối tràn ở lec12-s02-07, hỏi lại cùng câu hỏi.

Đây là cơ hội để sinh viên nhận ra một thuật toán có thể mất tính đúng đắn khi một giả thiết về cách tổ chức dữ liệu thay đổi.

### Câu 3 — Sinh viên có tự lựa chọn được thuật toán không? (lec12-s02-06)

> Một bảng gồm 100 khối liền nhau, xếp theo khóa chính. Trong trường hợp xấu nhất, quét hay tìm nhị phân nhanh hơn?

- Quét mất \(4+100\cdot0{,}1=14\) ms.
- Tìm nhị phân cần tối đa bảy lần đọc, mất \(7\cdot4{,}1=28{,}7\) ms.

Quét vẫn nhanh hơn.

Có thể yêu cầu sinh viên giải thích bằng đơn vị quy đổi 40 lần truyền. Tìm nhị phân tránh được 93 lần truyền nhưng phải định vị thêm sáu lần, tương đương truyền 240 khối.

Câu hỏi này giúp ngăn việc học thuộc kết luận đơn giản rằng bảng nhỏ thì quét, bảng lớn thì tìm nhị phân.

---

## 7. Đánh giá tổng kết

Mạch hiện tại có nền tảng tốt về lựa chọn ví dụ. Đặc biệt, việc dùng cùng mô hình chi phí để tạo ra hai kết quả trái ngược ở bốn khối và 400 khối là một ý tưởng sư phạm đáng giữ lại. Các phép tính nhất quán, màu sắc có ý nghĩa và ví dụ khối tràn đủ cụ thể để minh họa một kết quả tìm kiếm sai.

Tuy nhiên, so với nhận xét lần trước, tôi chưa thấy đủ thay đổi trên mặt trang để nâng điểm đáng kể. Những vấn đề cốt lõi vẫn nằm ở khả năng tự thực hiện thuật toán, tự đếm chi phí và tự giải thích điều kiện lựa chọn phương pháp.

Nếu chỉ sửa ba việc trong vòng tiếp theo, tôi đề nghị ưu tiên

1. **Minh họa định vị, truyền khối và lý do tính chi phí mỗi vòng tìm nhị phân** (lec12-s02-03, lec12-s02-05).
2. **Cho sinh viên tự chạy cả nhánh trái và trường hợp không tìm thấy** (lec12-s02-04, lec12-s02-05).
3. **Dùng quy đổi 40 lần truyền để giải thích trực quan sự đảo chiều giữa hai thuật toán** (lec12-s02-06).

Khi thực hiện được ba việc này, sinh viên sẽ dễ chuyển từ việc theo dõi một lời giải có sẵn sang tự giải một bài toán tìm kiếm trên đĩa.

### Điểm đánh giá bản hiện tại

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

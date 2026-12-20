# Nhận xét của Codex: mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 6 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mô hình chi phí I/O và phép chọn" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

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
# Đánh giá mạch 2 — Mô hình chi phí I/O và phép chọn

*Góc nhìn của sinh viên lần đầu học về thuật toán trên bộ nhớ ngoài.*

Báo cáo dựa trên sáu ảnh đính kèm theo đúng thứ tự trình chiếu và công thức trong `mach.md`. Tôi không truy cập được bản web để đối chiếu. Tệp `mach.md` cũng không có dấu ⟨bấm k⟩, nên các nhận xét về trình tự xuất hiện chỉ dựa trên trạng thái cuối của trang. Các lượt bấm được đề cập bên dưới là đề xuất mới.

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em cần tìm một bản ghi trong bảng dữ liệu lưu trên đĩa và muốn biết nên quét lần lượt hay tìm nhị phân. Tìm nhị phân đọc ít khối hơn nhưng có thể chậm hơn vì mỗi lần định vị rất tốn thời gian. Phần này giới thiệu cách tính thời gian đọc đĩa, dùng nó để so sánh hai cách tìm trên bảng nhỏ và bảng lớn, rồi chỉ ra những trường hợp tìm nhị phân gặp khó khăn.

*(lec12-s02-00 → lec12-s02-07)*

Điều em chưa hiểu là vì sao cần học cách tìm kiếm khác với những thuật toán tìm kiếm đã biết khi dữ liệu nằm trong bộ nhớ, và sau khi thấy các giới hạn ở cuối phần thì cần xây dựng một phương pháp mới có đặc điểm gì. **Không rút ra được từ trang chiếu** (lec12-s02-00, lec12-s02-07).

### 1.2. Các phương pháp và cách chúng hoạt động

#### A. Phép chọn — lec12-s02-04

**Ý tưởng.** Lấy ra mọi bản ghi thỏa mãn một điều kiện.

Trong ví dụ này, em cần tìm giảng viên có mã 76766.

1. Xác định điều kiện cần tìm là mã giảng viên bằng 76766.
2. Tìm trong những khối chứa dữ liệu giảng viên.
3. Lấy bản ghi có mã tương ứng. Trong hình, bản ghi đó nằm ở khối 4.

Em hiểu phép chọn là công việc cần thực hiện. Quét tuyến tính và tìm nhị phân là hai cách để thực hiện công việc ấy.

Tuy nhiên, hình chỉ cho thấy các mã. Bản ghi đầy đủ trông như thế nào, kết quả trả về gồm những gì, và vì sao trong ví dụ này tìm thấy một bản ghi là có thể dừng, **không rút ra được từ trang chiếu** (lec12-s02-04).

#### B. Đọc các khối liền nhau và đọc các khối rải rác — lec12-s02-03

**Ý tưởng.** Nếu các khối nằm liền nhau thì chỉ cần định vị một lần rồi đọc liên tục, còn nếu chúng nằm rải rác thì có thể phải định vị nhiều lần.

Em đọc hình như sau.

- Với 400 khối liền nhau, định vị đến đầu dãy rồi đọc lần lượt hết 400 khối.
- Với 400 khối rải rác trong ví dụ, đến từng khối, định vị rồi đọc, lặp lại 400 lần.

Hai cách đều đọc cùng lượng dữ liệu. Cách thứ nhất nhanh hơn rất nhiều vì mất ít thời gian định vị hơn.

Nhưng chính xác **định vị là làm gì, truyền một khối là chuyển dữ liệu từ đâu đến đâu, tại sao có thể đọc tiếp mà không cần định vị lại**, em **không rút ra được từ trang chiếu** (lec12-s02-03).

#### C. Quét tuyến tính — lec12-s02-04, lec12-s02-05

**Ý tưởng.** Đọc lần lượt các khối từ đầu bảng cho đến khi tìm được mã cần tìm hoặc đọc hết bảng.

Theo đường mũi tên phía trên hình, em thực hiện như sau.

1. Định vị đến khối 1, đọc các mã trong khối. Chưa thấy 76766.
2. Đọc tiếp khối 2. Vẫn chưa thấy.
3. Đọc tiếp khối 3. Mã lớn nhất mới là 76543.
4. Đọc khối 4 và gặp 76766.

Cách này tìm được bản ghi vì em lần lượt đi qua tất cả những khối có thể chứa nó. Trong ví dụ, em đọc bốn khối nhưng chỉ định vị một lần.

Em có thể suy ra cách chạy từ hình, mặc dù trang lời giải không trình bày riêng từng bước quét.

Quy tắc dừng khi tìm nhiều bản ghi thỏa điều kiện, hoặc khi không tìm thấy mã, **không rút ra được từ trang chiếu** (lec12-s02-04, lec12-s02-05).

#### D. Tìm nhị phân trên khối — lec12-s02-04 đến lec12-s02-06

**Ý tưởng.** Vì bảng đã xếp theo mã, em đọc một khối ở giữa rồi dùng các mã trong đó để loại bỏ một phần những khối còn phải tìm.

Em kể lại ví dụ như sau.

1. Ban đầu còn bốn khối. Em chọn khối 2.
2. Đọc khối 2, thấy mã lớn nhất là 33456. Mã cần tìm lớn hơn nên bỏ khối 1 và khối 2.
3. Còn khối 3 và khối 4. Em chọn khối 3.
4. Mã lớn nhất trong khối 3 là 76543, vẫn nhỏ hơn mã cần tìm. Em bỏ khối 3.
5. Chỉ còn khối 4. Đọc khối này và tìm thấy 76766.

Em bỏ được các khối phía trước vì dữ liệu đã xếp theo mã. Nếu mã lớn nhất của khối đang đọc còn nhỏ hơn mã cần tìm thì các khối trước đó cũng không thể chứa mã cần tìm.

Khác với quét tuyến tính, em có thể bỏ qua những khối chưa đọc. Trong mô hình của bài, mỗi vòng tìm nhị phân lại phải tính một lần định vị.

Em vẫn chưa tự chạy được thuật toán cho mọi mã khác vì các câu hỏi sau **không rút ra được từ trang chiếu** (lec12-s02-04, lec12-s02-05).

- Khi có hai khối giữa, quy ước chọn khối nào?
- Khi nào bỏ nửa bên phải?
- Nếu mã nằm giữa mã nhỏ nhất và lớn nhất của khối nhưng không có trong khối thì làm gì?
- Khi nào kết luận không tìm thấy?
- Tại sao đọc liên tiếp các khối 2, 3, 4 trong ví dụ vẫn tính ba lần định vị?

Câu cuối được trang lời giải nêu như một quy ước của mô hình, nhưng em chưa hiểu lý do chọn quy ước đó.

#### E. Tìm kiếm khi thứ tự dữ liệu không còn phù hợp — lec12-s02-07

Em thấy hai tình huống.

- **Tìm theo tên.** Các tên Mozart, Einstein, Katz, Crick không xếp theo thứ tự chữ cái. Nhìn tên ở khối giữa, em không biết nên bỏ bên nào.
- **Có khối tràn.** Mã 32222 đáng lẽ nằm trong khối 2, nhưng khối này đã đầy. Bản ghi được đặt ở một khối khác. Nếu chỉ tìm trong khối 2 thì em có thể kết luận nhầm rằng bản ghi không tồn tại.

Em hiểu vì sao cách tìm vừa học có thể thất bại. Cách tìm đúng trong hai tình huống này, đặc biệt là cách biết phải đi đến khối tràn nào, **không rút ra được từ trang chiếu** (lec12-s02-07).

### 1.3. Em hiểu các công thức như thế nào?

#### Công thức 1. Thời gian đọc dữ liệu trên đĩa — lec12-s02-03

\[
T_{\mathrm{I/O}}=b\,t_T+S\,t_S
\]

Em hiểu tổng thời gian gồm hai khoản.

- \(b\) là số khối được truyền.
- \(t_T\) là thời gian truyền một khối, trong ví dụ là 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian của một lần định vị, trong ví dụ là 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu.
- \(S\,t_S\) là tổng thời gian định vị.

Em cộng hai khoản để biết thời gian đọc dữ liệu, rồi dùng kết quả so sánh các cách đọc.

Từ các con số trên trang, em suy ra một lần định vị mất thời gian bằng truyền 40 khối.

\[
400\cdot0{,}1+1\cdot4=44\ \mathrm{ms}
\]

Đọc liền 400 khối mất 40 ms để truyền và 4 ms để định vị.

\[
400\cdot0{,}1+400\cdot4=1\,640\ \mathrm{ms}
\]

Đọc 400 khối rải rác vẫn mất 40 ms để truyền, nhưng mất tới 1 600 ms để định vị.

Em chưa biết các giá trị 0,1 ms và 4 ms là số liệu giả định cho bài toán hay đặc trưng chung của thiết bị lưu trữ. **Không rút ra được từ trang chiếu** (lec12-s02-03).

#### Công thức 2. Chi phí tìm mã 76766 — lec12-s02-05

\[
T_{\text{quét}}=0{,}4+4=4{,}4\ \mathrm{ms}
\]

Quét đọc bốn khối và định vị một lần.

\[
T_{\text{nhị phân}}=0{,}3+12=12{,}3\ \mathrm{ms}
\]

Tìm nhị phân đọc ba khối và định vị ba lần.

\[
12{,}3-4{,}4=8-0{,}1=7{,}9\ \mathrm{ms}
\]

Tìm nhị phân tiết kiệm được thời gian truyền một khối, tức 0,1 ms, nhưng phải trả thêm hai lần định vị, tức 8 ms. Kết quả là chậm hơn 7,9 ms.

Đây là công thức em thấy dễ liên hệ với ví dụ nhất. Tuy nhiên, em phải tự ghép hai dòng tính với tên hai thuật toán vì các dòng chỉ ghi \(b\) và \(S\).

#### Công thức 3. Chi phí quét trong trường hợp xấu nhất — lec12-s02-06

\[
T_{\text{quét}}=t_S+b_r t_T
\]

Em ghép hai dòng đầu của bảng để có công thức này.

- \(b_r\) là tổng số khối của bảng đang xét.
- Trong trường hợp xấu nhất, em phải đọc hết các khối.
- Vì các khối liền nhau, em chỉ trả một lần định vị.

Biết bảng có bao nhiêu khối, em có thể tính thời gian quét toàn bộ bảng.

#### Công thức 4. Số vòng và chi phí tìm nhị phân — lec12-s02-06

\[
k\leq\lfloor\log_2 b_r\rfloor+1
\]

Em hiểu mỗi lần đọc khối giữa thì số khối còn phải xét giảm xuống nhiều nhất còn một nửa.

Với 400 khối, em nhìn dãy sau.

\[
400\to200\to100\to50\to25\to12\to6\to3\to1
\]

Em đếm được chín vị trí, tương ứng với tối đa chín lần đọc khối giữa.

\[
T_{\text{nhị phân}}
\leq
(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S)
\]

Mỗi vòng phải định vị một lần và truyền một khối. Lấy thời gian một vòng nhân với số vòng tối đa thì được giới hạn trên của thời gian tìm.

Tuy nhiên, vì sao dùng dấu lấy phần nguyên dưới, vì sao cộng thêm một, và vì sao còn một khối vẫn cần thêm một lần đọc, **không rút ra được đầy đủ từ trang chiếu** (lec12-s02-06).

#### Công thức 5. So sánh bảng 4 khối với bảng 400 khối — lec12-s02-06

Với bốn khối, quét mất 4,4 ms, tìm nhị phân mất 12,3 ms. Quét nhanh hơn.

Với 400 khối,

\[
400\cdot0{,}1+4=44\ \mathrm{ms}
\]

\[
9\cdot(0{,}1+4)=36{,}9\ \mathrm{ms}
\]

Lúc này tìm nhị phân nhanh hơn trong trường hợp xấu nhất theo mô hình đang xét.

Em phải tự tính lại mới hiểu dòng cuối.

\[
32-39{,}1=-7{,}1
\]

- 32 ms là thời gian định vị tăng thêm khi định vị chín lần thay vì một lần.
- 39,1 ms là thời gian truyền tiết kiệm được khi đọc chín khối thay vì 400 khối.
- Kết quả âm nghĩa là tìm nhị phân nhanh hơn 7,1 ms.

Tên `takes` chỉ bảng gì, vì sao chuyển từ bảng giảng viên sang bảng này, và quy ước lấy thời gian thuật toán nào trừ thuật toán nào **không rút ra được trực tiếp từ trang chiếu** (lec12-s02-06).

#### Công thức 6. Một trăm truy vấn mỗi giây — lec12-s02-07

\[
100\cdot36{,}9=3\,690\ \mathrm{ms}>1\,000\ \mathrm{ms}
\]

Em hiểu có 100 yêu cầu tìm kiếm trong một giây. Nếu mỗi yêu cầu đều mất 36,9 ms thì tổng thời gian đọc đĩa cần đến 3 690 ms, trong khi một giây chỉ có 1 000 ms.

Em đoán hệ thống có thể không xử lý kịp.

Tuy nhiên, vì sao có thể cộng thời gian của 100 truy vấn, các truy vấn có được thực hiện song song không, và đây là tình huống xấu nhất hay kết luận về tốc độ thực tế của hệ thống, **không rút ra được từ trang chiếu** (lec12-s02-07).

---

## 2. Nhận định chung sau khi thử kể lại

**Mạch có một ý tưởng sư phạm rất tốt: tìm nhị phân đọc ít dữ liệu hơn nhưng vẫn có thể chậm hơn quét tuyến tính.** Ví dụ bốn khối và 400 khối tạo được hai kết quả trái ngược, đủ sức làm thay đổi trực giác quen thuộc của sinh viên về hiệu quả thuật toán.

Điểm còn thiếu nằm ở khả năng tự thực hiện và tự giải thích của người học.

- Sinh viên tính được chi phí khi đã biết số khối và số lần định vị, nhưng chưa chắc tự đếm được hai đại lượng này trên một tình huống mới (lec12-s02-03, lec12-s02-05).
- Sinh viên theo được đường tìm mã 76766, nhưng chưa chắc tự tìm được một mã khác nằm ở nửa bên trái hoặc không tồn tại (lec12-s02-04, lec12-s02-05).
- Sinh viên thấy kết quả đổi chiều khi bảng lớn lên, nhưng chưa được dẫn dắt đủ để tự dự đoán khi nào điều đó xảy ra (lec12-s02-06).
- Sinh viên thấy tìm nhị phân có giới hạn, nhưng chưa hình dung rõ vấn đề mà cấu trúc chỉ mục sắp tới cần giải quyết (lec12-s02-07).

Nếu chỉ có thời gian sửa ba việc, tôi ưu tiên theo thứ tự sau.

1. **Cho sinh viên nhìn thấy một lần định vị và một lần truyền khối** (lec12-s02-03).
2. **Cho sinh viên tự chạy tìm nhị phân trên một ví dụ có cả rẽ trái và rẽ phải** (lec12-s02-04, lec12-s02-05).
3. **Biến phép trừ chi phí thành hình so sánh giữa thời gian tiết kiệm được và thời gian phải trả thêm** (lec12-s02-05, lec12-s02-06).

## 3. Góp ý chi tiết từng trang

### 3.1. lec12-s02-00 — Đặt ra một nghịch lý ngay từ đầu

**Điểm tốt**

Câu mở đầu đã xác định đúng hai đại lượng trung tâm của phần này. Trang thoáng, dễ đọc.

**Vấn đề**

Sinh viên chưa có lý do đủ mạnh để quan tâm đến hai đại lượng đó. Dòng liệt kê từ khóa cho biết sắp học những gì, nhưng chưa tạo ra một câu hỏi khiến sinh viên muốn tìm lời giải.

Đặc biệt, sinh viên đã học tìm nhị phân có thể mặc nhiên cho rằng tìm nhị phân luôn nhanh hơn quét.

**Đề xuất**

Đổi tiêu đề thành một câu hỏi.

> **Đọc ít khối hơn có chắc nhanh hơn?**

Bên dưới đặt một hình gồm hai đường tìm kiếm trên cùng bốn khối.

- Hàng trên ghi **Quét**, có một mũi tên đi qua cả bốn khối.
- Hàng dưới ghi **Tìm nhị phân**, có ba mũi tên đến ba khối được đọc.
- Cuối hai hàng lần lượt ghi **Đọc 4 khối** và **Đọc 3 khối**.
- Bên phải đặt một ô lớn có dấu hỏi, ghi **Cách nào xong trước?**

Chưa hiện thời gian và đáp án.

Dòng dẫn vào bài có thể viết:

> Khi dữ liệu nằm trên đĩa, ngoài thời gian đọc dữ liệu, ta còn phải trả thời gian đi đến nơi chứa dữ liệu.

Như vậy, sinh viên bước vào phần tiếp theo với một dự đoán cụ thể cần kiểm tra.

### 3.2. lec12-s02-03 — Dạy thao tác trước khi dạy công thức

**Đây là trang cần sửa nền tảng nhất.**

**Điểm tốt**

- Tỉ lệ 40 lần rất đáng nhớ.
- Hai tình huống cùng đọc 400 khối là một đối chứng tốt.
- Màu cam và xanh được sử dụng nhất quán cho hai thành phần chi phí.

**Vấn đề 1. Hai khái niệm quan trọng nhất chưa có hình giải thích**

Mũi tên xanh biểu diễn định vị, nhưng người mới học chưa biết nó đại diện cho thao tác vật lý hoặc thao tác đọc dữ liệu nào. Hình cũng chưa cho thấy khối được truyền đi đâu.

**Đề xuất hình 1 — Một lần đọc dữ liệu**

Vẽ một dãy tám khối trên đĩa, đánh số từ 1 đến 8. Phía trên là một ô ghi **Bộ nhớ chính (RAM)**, ban đầu để trống.

Cho hiện lần lượt.

1. Một đầu đọc đang ở khối 1. Khối 6 được tô viền vì đây là khối cần đọc.
2. Một mũi tên xanh đi từ vị trí hiện tại đến khối 6, kèm nhãn **Định vị đến khối cần đọc — 4 ms**.
3. Một bản sao màu cam của khối 6 đi lên ô RAM, kèm nhãn **Truyền một khối vào RAM — 0,1 ms**.
4. Khối 7 được đọc tiếp, chỉ xuất hiện phần màu cam trong mô hình đọc tuần tự.

Ghi rõ đây là mô hình đơn giản hóa với các thông số giả định của ví dụ.

Sau hình, sinh viên đã có thể tự nói:

> Muốn đọc một khối ở vị trí mới, trước hết phải đến đó, sau đó mới chuyển dữ liệu vào bộ nhớ.

Khi ấy mới đưa công thức.

\[
\underbrace{b\,t_T}_{\text{thời gian truyền}}
+
\underbrace{S\,t_S}_{\text{thời gian định vị}}
\]

Nên ghi trực tiếp tên hai thành phần dưới dấu ngoặc thay cho `(1)` và `(2)`, giúp sinh viên đỡ phải đối chiếu với chú thích ở dòng khác.

**Vấn đề 2. Hình so sánh 400 khối đang quá nhỏ so với vai trò của nó**

Hình hiện tại chứa nhiều thông tin có ích, nhưng phần biểu diễn 44 ms trên cùng thang đo với 1 640 ms rất ngắn. Khung phóng to và đường nét đứt làm sinh viên phải dành thời gian giải mã hình.

**Đề xuất hình 2 — Cùng lượng dữ liệu, khác số lần định vị**

Dùng hai hàng biểu diễn rộng hết trang.

- **Đọc liền nhau:** một mũi tên xanh, một dãy khối liền nhau, nhãn **1 lần định vị + 400 lần truyền**.
- **Đọc rải rác:** nhiều mũi tên xanh, các khối cách nhau, nhãn **400 lần định vị + 400 lần truyền**.

Ngay dưới mỗi hàng ghi hai khoản thời gian bằng chữ và số đủ lớn.

- Liền nhau: **4 ms định vị + 40 ms truyền = 44 ms**.
- Rải rác: **1 600 ms định vị + 40 ms truyền = 1 640 ms**.

Có thể giữ hai thanh thời gian cùng tỉ lệ bên dưới để thể hiện độ chênh lệch tổng thể, nhưng ghi số trực tiếp bên ngoài thanh.

Kết trang bằng một câu lớn:

> Cùng đọc 400 khối, thời gian có thể chênh nhau hơn 37 lần chỉ vì cách bố trí dữ liệu.

Tôi đề nghị tách nội dung hiện tại của lec12-s02-03 thành hai trang nếu thời lượng cho phép. Một trang giải thích thao tác, một trang so sánh chi phí.

### 3.3. lec12-s02-04 — Cho sinh viên thực sự dự đoán và thực hiện thuật toán

**Điểm tốt**

Bảng chỉ có bốn khối, mỗi khối ba mã, đủ nhỏ để sinh viên có thể tự kiểm tra bằng mắt. Việc đặt cùng hai đường tìm kiếm lên một bộ dữ liệu giúp so sánh trực tiếp.

**Vấn đề 1. Ví dụ chưa giải thích tại sao có thể dừng khi tìm thấy một bản ghi**

Trang định nghĩa phép chọn là lấy mọi bản ghi thỏa điều kiện, nhưng ví dụ tìm một mã duy nhất. Giả thiết khóa chính đến lec12-s02-06 mới xuất hiện rõ.

**Đề xuất**

Bổ sung ngay phía trên hình:

> Bảng giảng viên được xếp tăng dần theo ID. Mỗi ID là duy nhất. Mỗi khối chứa ba bản ghi.

Phía dưới hình có thể thêm một hàng kết quả minh họa, gồm ID 76766 và các trường dữ liệu còn lại của bản ghi. Nếu không muốn bổ sung dữ liệu mới, chỉ cần ghi **Trả về toàn bộ bản ghi có ID 76766**.

Cần giúp sinh viên phân biệt rõ ba đơn vị:

- Mã là giá trị dùng để so sánh.
- Bản ghi là kết quả cần lấy.
- Khối là đơn vị phải đọc từ đĩa.

**Vấn đề 2. Hình đang cho thấy toàn bộ lời giải của đường tìm kiếm**

Ở trạng thái cuối, sinh viên nhìn thấy ngay vị trí 76766 và cả ba bước của tìm nhị phân. Nếu tất cả xuất hiện cùng lúc, các em chỉ cần nhìn theo mũi tên.

**Đề xuất trình tự bấm**

1. Hiện bốn khối đóng, chỉ thấy nhãn khối 1 đến khối 4 và thông tin bảng đã sắp xếp.
2. Hiện yêu cầu tìm 76766. Hỏi sinh viên nếu quét thì bắt đầu ở đâu.
3. Mở lần lượt bốn khối theo đường quét. Cập nhật bộ đếm số khối đọc và số lần định vị.
4. Đóng lại các khối, bắt đầu tìm nhị phân. Hỏi khối nào cần đọc trước.
5. Mở khối 2, để sinh viên quyết định bỏ những khối nào.
6. Tiếp tục đến khi tìm thấy 76766.
7. Hiện hai bộ đếm cạnh nhau và yêu cầu dự đoán cách nào nhanh hơn.

Mỗi khi mở khối, chỉ cho thấy nội dung của khối đã đọc. Cách này giúp sinh viên trải nghiệm đúng sự thiếu thông tin của thuật toán khi dữ liệu còn trên đĩa.

**Vấn đề 3. Ví dụ chỉ đi về bên phải**

Đường tìm \(2\to3\to4\) khiến tìm nhị phân trông khá giống quét tuần tự bắt đầu từ khối 2.

Nên giữ mã 76766 để bảo toàn ví dụ chi phí, đồng thời thêm một câu hỏi ngắn:

> Nếu đổi mã cần tìm thành 12121, sau khi đọc khối 2 thì em sẽ đọc khối nào?

Sinh viên phải thấy 12121 nhỏ hơn mã nhỏ nhất của khối 2 là 22222, từ đó loại khối 2, 3, 4 và chuyển sang khối 1.

Chỉ cần một lượt bấm bổ sung để minh họa nhánh còn thiếu.

### 3.4. lec12-s02-05 — Biến bảng lời giải thành quá trình ra quyết định

**Điểm tốt**

Đây là một trong những trang có chất lượng nội dung tốt nhất của mạch. Có dữ liệu cụ thể, từng vòng lặp, phép so sánh và phép tính chi phí. Phép tách \(8-0{,}1\) đặc biệt có giá trị sư phạm.

**Vấn đề 1. Bảng cho biết thuật toán đã làm gì, nhưng chưa đủ để sinh viên tự chạy thuật toán**

Cột “Khối còn xét” đồng thời dùng khung, gạch ngang, chữ xám và chữ đậm. Sinh viên phải tự hiểu đâu là trạng thái trước vòng lặp, đâu là kết quả sau vòng lặp.

Đề nghị thay phần chính của bảng bằng hình từng bước, hoặc để hình chạy trước rồi mới hiện bảng tổng kết.

**Đề xuất hình — Thu hẹp vùng tìm kiếm**

Giữ nguyên vị trí bốn khối trong suốt ba vòng.

- Màu xám nhạt biểu diễn khối đã loại.
- Viền xanh đậm biểu diễn khối đang đọc.
- Nền trắng biểu diễn khối chưa đọc và còn khả năng chứa kết quả.
- Màu nổi bật riêng cho bản ghi tìm thấy.

**Vòng 1.** Đóng khung khối 2. Hiện ba mã 22222, 32343, 33456. Khoanh mã cuối cùng và ghi:

> 76766 lớn hơn mọi mã trong khối 2. Vì bảng đã xếp tăng dần, khối 1 cũng không thể chứa 76766.

Làm mờ khối 1 và khối 2.

**Vòng 2.** Đóng khung khối 3. Khoanh 76543, làm mờ khối 3.

**Vòng 3.** Đóng khung khối 4. Tô nổi 76766 và hiện kết quả.

Ở mỗi vòng, đặt cạnh hình hai bộ đếm **Đã truyền bao nhiêu khối?** và **Đã định vị bao nhiêu lần?**

**Vấn đề 2. Cần rút ra quy tắc tổng quát từ ví dụ**

Bổ sung một khung ngắn sau khi chạy xong:

> **Sau khi đọc khối giữa**
>
> - Nếu thấy mã cần tìm, trả về bản ghi.
> - Nếu mã cần tìm nhỏ hơn mã đầu khối, tìm ở bên trái.
> - Nếu lớn hơn mã cuối khối, tìm ở bên phải.
> - Nếu nằm trong khoảng mã của khối nhưng không xuất hiện, có thể kết luận không có trong tệp đã sắp xếp và không có khối tràn.
> - Nếu hết khối để xét, kết luận không tìm thấy.

Ghi thêm quy ước chọn khối giữa bên trái khi số khối còn xét là số chẵn.

Như vậy sinh viên có thể tự chạy bằng lời, sau này chuyển sang mã giả tương đối dễ dàng.

**Vấn đề 3. Mâu thuẫn trực giác về ba lần định vị**

Đây là điểm sinh viên có khả năng thắc mắc nhiều nhất khi đối chiếu lec12-s02-03 với lec12-s02-05.

Ở trang trước, các khối liền nhau chỉ cần một lần định vị. Nhưng tại đây, tìm nhị phân cũng đọc ba khối liền nhau 2, 3, 4 mà lại tính ba lần định vị.

Trang đã nêu quy ước tính một lần định vị mỗi vòng. Tuy nhiên, nên làm rõ bản chất của giả định này.

Có thể viết:

> Trong mô hình đơn giản này, quét yêu cầu đọc liên tục một dãy khối. Tìm nhị phân quyết định khối tiếp theo sau khi xem kết quả của vòng trước. Ta tính mỗi lượt đọc độc lập là một lần định vị, kể cả khi ví dụ tình cờ đi qua các khối liền nhau.

Thêm một chú thích nhỏ rằng chi phí thực tế có thể khác khi thiết bị hoặc hệ thống tận dụng được tính liên tiếp.

Nếu không làm rõ, sinh viên càng hiểu tốt trang lec12-s02-03 càng dễ nghi ngờ kết quả trang này.

**Vấn đề 4. Phép tính đúng nhưng kết luận trực quan chưa đủ nổi bật**

Thay ba dòng công thức không có tên phương pháp bằng hai thanh thời gian cùng tỉ lệ.

- **Quét — 4,4 ms:** phần xanh 4 ms, phần cam 0,4 ms.
- **Tìm nhị phân — 12,3 ms:** phần xanh 12 ms, phần cam 0,3 ms.

Bên dưới ghi:

> Đọc ít hơn 1 khối, tiết kiệm 0,1 ms.
> Định vị thêm 2 lần, tốn 8 ms.
> **Tìm nhị phân chậm hơn 7,9 ms.**

Đây nên là kết luận thị giác nổi bật nhất của trang.

### 3.5. lec12-s02-06 — Tách việc đếm số vòng khỏi việc so sánh chi phí

**Đây là trang cần sửa nhiều nhất về mật độ và mạch suy luận.**

Hiện tại trang thực hiện đồng thời nhiều nhiệm vụ:

- Nêu giả thiết mô hình.
- Giải thích sự giảm một nửa.
- Đưa ra cận logarithm.
- Tính chi phí của hai thuật toán.
- Nhắc lại ví dụ bốn khối.
- Chuyển sang bảng `takes` có 400 khối.
- Giải thích sự đảo chiều về hiệu quả.

Từng thành phần đều có ích, nhưng sinh viên phải liên tục chuyển giữa hình, bảng và công thức. Rất dễ xảy ra tình trạng hiểu phép tính cuối cùng mà bỏ qua lý do số 9 xuất hiện.

Tôi đề nghị chia thành hai trang.

#### Trang đề xuất 6A — Tìm nhị phân phải đọc bao nhiêu khối?

Bắt đầu từ đúng ví dụ vừa chạy.

> Với 4 khối, ta đã đọc các khối 2, 3, 4. Nếu có 400 khối thì phải đọc bao nhiêu khối?

Vẽ hai dãy số song song.

\[
4\to2\to1
\]

\[
400\to200\to100\to50\to25\to12\to6\to3\to1
\]

Đặt nhãn rõ ở đầu mỗi hàng:

- **Số khối còn có thể chứa kết quả trước mỗi lần đọc.**
- **Số thứ tự lần đọc khối giữa.**

Vẽ khung quanh số 1 ở cuối và chú thích:

> Biết chỉ còn một khối có thể chứa kết quả chưa có nghĩa là đã đọc khối đó.

Đây chính là cầu nối còn thiếu để giải thích số \(+1\).

Sau đó mới đưa ra lập luận ngắn.

- Mỗi lần chưa tìm thấy, số khối còn xét giảm xuống nhiều nhất còn một nửa, làm tròn xuống.
- Sau \(k\) lần loại bớt, còn nhiều nhất \(\lfloor b_r/2^k\rfloor\) khối.
- Sau \(\lfloor\log_2 b_r\rfloor\) lần loại bớt, còn nhiều nhất một khối.
- Đọc nốt khối cuối cùng nếu cần.

Từ đó kết luận, với \(b_r\geq1\),

\[
\boxed{\text{Số lần đọc tối đa}
=\lfloor\log_2 b_r\rfloor+1}
\]

Kiểm tra ngay bằng hai ví dụ.

\[
4\text{ khối}\Rightarrow3\text{ lần đọc}
\]

\[
400\text{ khối}\Rightarrow9\text{ lần đọc}
\]

Cách trình bày này giúp sinh viên tiếp nhận logarithm như kết quả của quá trình đếm vừa quan sát.

#### Trang đề xuất 6B — Vì sao bảng lớn làm kết quả đảo chiều?

Trước hết, giới thiệu bảng `takes` bằng một câu, chẳng hạn:

> Xét bảng đăng ký học phần `takes` gồm 400 khối liền nhau. Giả sử dữ liệu đã xếp theo khóa cần tìm.

Nếu mục tiêu chỉ là so sánh theo kích thước, có thể dùng luôn một bảng giảng viên giả định đã tăng từ bốn khối lên 400 khối. Cách đó giúp giữ nguyên bối cảnh và chỉ thay đổi một đại lượng.

Đưa hai công thức tổng quát lên đầu trang.

\[
T_{\text{quét}}=t_S+b_r t_T
\]

\[
T_{\text{nhị phân, xấu nhất}}
=(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Phần còn lại dành cho hình so sánh.

**Đề xuất hình — Định vị thêm và truyền ít đi**

Chia hình thành hai nửa, mỗi nửa gồm hai thanh ngang xuất phát từ cùng một vạch.

**Nửa trên: bảng 4 khối**

- Thanh xanh ghi **Tốn thêm 2 lần định vị = 8 ms**.
- Thanh cam ghi **Tiết kiệm 1 lần truyền = 0,1 ms**.
- Kết luận **Quét nhanh hơn 7,9 ms**.

**Nửa dưới: bảng 400 khối**

- Thanh xanh ghi **Tốn thêm 8 lần định vị = 32 ms**.
- Thanh cam ghi **Tiết kiệm 391 lần truyền = 39,1 ms**.
- Kết luận **Tìm nhị phân nhanh hơn 7,1 ms**.

Dùng cùng thang đo thời gian cho các thanh. Có thể ghi nhãn số bên ngoài để phần 0,1 ms vẫn đọc được.

Hình này giải thích trực tiếp vì sao hai ví dụ cho kết quả trái ngược.

**Một cơ hội sư phạm đang bị bỏ lỡ**

Trang lec12-s02-03 đã đưa ra một đơn vị quy đổi rất mạnh:

\[
1\text{ lần định vị}=40\text{ lần truyền khối}.
\]

Nên sử dụng lại đơn vị ấy ở đây.

- Với bốn khối, tìm nhị phân phải định vị thêm hai lần, tương đương đọc 80 khối, nhưng chỉ tiết kiệm được một khối.
- Với 400 khối, tìm nhị phân phải định vị thêm tám lần, tương đương đọc 320 khối, nhưng tiết kiệm được 391 khối.

Sinh viên lúc này có thể dự đoán thuật toán nào thắng mà chưa cần nhân với số mili giây.

Câu chốt nên là:

> **Tìm nhị phân có lợi khi số khối tránh đọc được đủ lớn để bù cho những lần định vị tăng thêm.**

Đây là kết luận tổng quát đáng nhớ nhất của cả mạch.

### 3.6. lec12-s02-07 — Phân biệt giới hạn về tốc độ và giới hạn về tính đúng đắn

**Điểm tốt**

Ví dụ mã 32222 ở khối tràn rất có giá trị. Sinh viên thấy cụ thể một bản ghi vẫn tồn tại nhưng thuật toán có thể trả lời sai.

**Vấn đề 1. Tiêu đề nói hai giới hạn nhưng người học nhìn thấy ba vấn đề**

Trang hiện có ba nội dung:

1. Mỗi giây cần xử lý 100 truy vấn.
2. Dữ liệu không xếp theo thuộc tính cần tìm.
3. Bản ghi có thể nằm trong khối tràn.

Nội dung thứ nhất liên quan đến hiệu năng. Hai nội dung sau liên quan đến điều kiện áp dụng và tính đúng đắn của thuật toán. Mối quan hệ giữa chúng chưa rõ.

Nên tổ chức thành hai câu hỏi.

#### Câu hỏi A. Tìm nhị phân đã đủ nhanh chưa?

Giữ ví dụ 100 truy vấn nhưng bổ sung giả thiết:

> Giả sử một thiết bị phục vụ lần lượt các yêu cầu đọc, không tận dụng bộ nhớ đệm. Mỗi truy vấn đều gặp trường hợp xấu nhất.

**Đề xuất hình**

Vẽ một trục thời gian dài 1 000 ms.

- Mỗi truy vấn là một đoạn dài 36,9 ms.
- Xếp 27 đoạn liên tiếp, tổng cộng 996,3 ms.
- Đoạn thứ 28 vượt qua vạch 1 000 ms.
- Bên cạnh ghi **Mục tiêu 100 truy vấn/giây**.

Sau đó mới xuất hiện công thức:

\[
100\cdot36{,}9=3\,690\ \mathrm{ms}.
\]

Kết luận chính xác hơn:

> Theo giả thiết trên, tìm nhị phân chưa bảo đảm phục vụ 100 truy vấn mỗi giây trong trường hợp xấu nhất.

Tránh khiến sinh viên hiểu rằng công thức trên chứng minh mọi hệ thống dùng tìm nhị phân đều không thể đạt 100 truy vấn mỗi giây.

Có thể thêm một suy luận để tạo động lực cho phần tiếp theo:

> Muốn phục vụ 100 truy vấn trong một giây, trung bình mỗi truy vấn chỉ được dùng 10 ms. Với chi phí 4,1 ms cho một lần đọc độc lập, ta chỉ đủ thời gian cho khoảng hai lần đọc như vậy.

Từ chín lần đọc xuống khoảng hai lần đọc là một mục tiêu rất cụ thể cho thiết kế chỉ mục.

#### Câu hỏi B. Khi nào không được phép loại một nửa dữ liệu?

Tách hai hình nhỏ hiện tại thành hai tình huống độc lập.

**Hình B1 — Tìm theo thuộc tính chưa sắp xếp**

Vẽ bốn khối với hai hàng thông tin trong mỗi khối, gồm mã và tên.

Giữ các tên Mozart, Einstein, Katz, Crick theo thứ tự hiện tại. Đặt câu hỏi:

> Cần tìm Mozart. Sau khi đọc khối có Einstein, có thể loại bỏ các khối bên trái hay bên phải không?

Cho sinh viên nhìn thấy Mozart nằm bên trái mặc dù đứng sau Einstein theo thứ tự chữ cái.

Sau đó chốt:

> Thứ tự theo ID không cho phép suy ra thứ tự theo tên.

Nhờ vậy sinh viên tự phát hiện vì sao phép loại nửa tệp không còn hợp lệ.

**Hình B2 — Bản ghi nằm trong khối tràn**

Cho hiện ba trạng thái.

1. Khối 2 chứa `22222 | 32343 | 33456`, không còn chỗ trống.
2. Cần chèn 32222 vào giữa 22222 và 32343. Hiện một ô nét đứt tại vị trí mong muốn, sau đó chuyển bản ghi sang khối tràn.
3. Tìm lại 32222. Tô nổi khối 2 và đặt hai kết quả cạnh nhau:
   - Chỉ kiểm tra khối 2 → báo không có.
   - Kiểm tra thêm khối tràn liên quan → tìm thấy 32222.

Nếu dùng mũi tên nối khối chính với khối tràn, nên ghi rõ đó là liên kết cần được lưu để có thể lần theo khi tìm kiếm.

Cần điều chỉnh câu “Khối tràn phá thứ tự” thành một phát biểu chính xác hơn:

> Bản ghi có thể nằm ngoài dãy khối chính đã sắp xếp. Chỉ tìm nhị phân trên dãy khối chính có thể bỏ sót kết quả.

Khối tràn vẫn có thể được quản lý để giữ thứ tự logic và tìm kiếm đúng. Điều bị ảnh hưởng ở đây là khả năng chỉ dựa vào dãy khối chính để kết luận.

#### Câu chuyển sang phần tiếp theo

Trang hiện tại dừng ở danh sách các khó khăn. Nên kết bằng câu hỏi thiết kế:

> **Có thể lưu thêm một cấu trúc nhỏ, cho biết mã cần tìm nằm ở khối nào, để giảm số lần đọc đĩa không?**

Bên cạnh câu hỏi, vẽ một bảng tra cứu nhỏ gồm các mã đại diện và mũi tên dẫn đến các khối dữ liệu.

Chưa cần giới thiệu cấu tạo chi tiết của chỉ mục. Chỉ cần sinh viên hình dung rằng có thể tìm đường đến dữ liệu trước khi đọc chính dữ liệu ấy.

## 4. Đề xuất tổ chức lại toàn bộ mạch

Tôi đề nghị giữ nguyên phần lớn dữ liệu và các con số hiện có, đồng thời chuyển từ sáu trang thành tám trang. Mỗi trang giải quyết một câu hỏi mà sinh viên có thể tự trả lời trước khi đi tiếp.

### Trang 1 — Đọc ít hơn có chắc nhanh hơn?

*Nguồn: lec12-s02-00.*

Đặt tình huống bốn khối và yêu cầu dự đoán. Chưa giải thích công thức.

### Trang 2 — Đọc một khối trên đĩa gồm những việc gì?

*Nguồn: phần đầu lec12-s02-03.*

Minh họa định vị, truyền khối vào RAM, rồi hình thành mô hình chi phí.

### Trang 3 — Vì sao cùng đọc 400 khối lại chênh nhau hơn 37 lần?

*Nguồn: phần còn lại lec12-s02-03.*

So sánh đọc liền và đọc rải rác. Chốt quy đổi một lần định vị bằng 40 lần truyền.

### Trang 4 — Tìm mã 76766 bằng hai cách

*Nguồn: lec12-s02-04.*

Sinh viên quan sát và trực tiếp quyết định khối tiếp theo. Đếm số khối truyền và số lần định vị.

### Trang 5 — Vì sao đọc ba khối lại chậm hơn đọc bốn khối?

*Nguồn: lec12-s02-05.*

Tổng kết các vòng tìm kiếm, rút ra quy tắc thuật toán, tính chi phí và so sánh hai khoản tiết kiệm, phát sinh.

### Trang 6 — Nếu bảng có 400 khối thì phải đọc bao nhiêu khối?

*Nguồn: phần đầu lec12-s02-06.*

Từ quá trình loại một nửa, đếm số vòng rồi suy ra công thức logarithm.

### Trang 7 — Khi nào tìm nhị phân bắt đầu có lợi?

*Nguồn: phần còn lại lec12-s02-06.*

Đối chiếu hai bảng bốn khối và 400 khối. Dùng đơn vị quy đổi 40 lần truyền để giải thích kết quả đổi chiều.

### Trang 8 — Tìm nhị phân đã giải quyết được hết vấn đề chưa?

*Nguồn: lec12-s02-07.*

Kiểm tra yêu cầu tốc độ, thuộc tính chưa sắp xếp và khối tràn. Dẫn sang nhu cầu xây dựng chỉ mục.

Nếu cần giữ đúng sáu trang, có thể thực hiện hai phần tách ở lec12-s02-03 và lec12-s02-06 bằng các lượt bấm thay thế nội dung trên cùng trang, tránh để toàn bộ hình và công thức tích lũy đồng thời.

## 5. Kiểm tra xem sinh viên đã thực sự hiểu chưa

Cuối mạch, nên có ba câu hỏi ngắn. Cả ba đều có thể dùng dữ liệu hiện có.

**Câu 1 — Kiểm tra mô hình chi phí (lec12-s02-03)**

> Đọc liên tục 20 khối hay đọc độc lập hai khối rải rác nhanh hơn?

Theo mô hình của bài, đọc liền 20 khối mất 6 ms, đọc hai khối rải rác với hai lần định vị mất 8,2 ms.

Sinh viên trả lời được câu này chứng tỏ đã biết phân biệt lượng dữ liệu đọc với số lần định vị.

**Câu 2 — Kiểm tra khả năng tự chạy thuật toán (lec12-s02-04, lec12-s02-05)**

> Hãy tìm mã 12121, sau đó tìm mã 32222 trong bảng ban đầu chưa có khối tràn. Mỗi lần đọc khối nào? Vì sao được phép dừng?

- Với 12121, đọc khối 2 rồi khối 1.
- Với 32222, đọc khối 2 và nhận thấy mã nằm trong khoảng của khối nhưng không xuất hiện. Với giả thiết bảng đã sắp xếp và chưa có khối tràn, có thể kết luận không tìm thấy.

Sau đó cho hiện hình khối tràn ở lec12-s02-07 và hỏi lại về mã 32222. Sinh viên sẽ thấy ngay một giả thiết thay đổi có thể làm kết luận trước đó mất hiệu lực.

**Câu 3 — Kiểm tra khả năng vận dụng mô hình (lec12-s02-06)**

> Một bảng có 100 khối liền nhau và đã xếp theo khóa chính. Trong trường hợp xấu nhất, quét hay tìm nhị phân nhanh hơn?

Quét mất 14 ms. Tìm nhị phân cần tối đa bảy lần đọc, mất 28,7 ms theo mô hình.

Câu hỏi này đặc biệt hữu ích vì ngăn sinh viên ghi nhớ máy móc rằng bảng nhỏ thì quét, bảng lớn thì tìm nhị phân. Các em phải tự tính xem số khối tiết kiệm được đã đủ bù cho số lần định vị tăng thêm hay chưa.

## 6. Đánh giá tổng kết

Mạch hiện tại có ví dụ số tốt, phép tính nhất quán và một kết quả đủ bất ngờ để tạo hứng thú. Màu sắc của hai thành phần chi phí cũng được duy trì khá tốt xuyên suốt.

Điểm hạn chế lớn nhất là khoảng cách giữa **theo dõi một lời giải có sẵn** và **tự thực hiện thuật toán trên dữ liệu mới**. Sinh viên có thể hiểu vì sao các phép tính cho ra 4,4 ms và 12,3 ms trước khi thực sự hiểu cách phát sinh số lần định vị, cách chọn khối giữa hay điều kiện cho phép loại một nửa dữ liệu.

Nếu sửa được khoảng cách đó, phần này sẽ trở thành một bài học rất tốt về cách lựa chọn thuật toán dựa trên chi phí thực tế của môi trường lưu trữ.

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

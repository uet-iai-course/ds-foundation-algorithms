# Nhận xét của Codex: storyboard mạch 2 "— Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach2-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Mô hình chi phí I/O và phép chọn", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo rà soát storyboard sau chỉnh sửa — Bài 12, Mạch 2
## Mô hình chi phí I/O và phép chọn

## 1. Kể lại như sinh viên

*Trong mục này, em chỉ sử dụng nội dung “Mặt trang” và mô tả hình dự kiến, kể cả mô tả chi tiết các hình trong mục 5 của `storyboard-chung.md`. Em chưa dùng phần “Chức năng”, “Công thức trung tâm”, nhận xét trước hay ghi chú bài giảng để bổ sung những điều chưa hiểu.*

### 1.1. Ý đồ của mạch

Em muốn biết khi tìm một bản ghi trên đĩa, quét lần lượt hay tìm nhị phân sẽ nhanh hơn, vì đọc ít khối hơn chưa chắc đã mất ít thời gian hơn. Phần này bắt đầu bằng việc so sánh hai cách đọc cùng 400 khối, sau đó thử tìm mã 76766 trên bốn khối, rồi quay lại bảng 400 khối để xem kết quả thay đổi thế nào. Cuối cùng, em thấy tìm nhị phân còn phụ thuộc vào cách sắp xếp dữ liệu và có thể bỏ sót bản ghi khi xuất hiện khối tràn.

### 1.2. Các phương pháp và thuật toán

#### Đọc tuần tự và đọc rải rác — `lec12-s02-03`

**Ý tưởng.** Cùng đọc một lượng dữ liệu, có thể tiết kiệm thời gian bằng cách giảm số lần phải định vị đầu đọc.

Em nhìn hai hàng khối và hiểu cách đọc như sau.

- **Đọc tuần tự.** Định vị tới khối đầu tiên, sau đó truyền liên tiếp các khối nằm cạnh nhau cho đến khi đọc đủ 400 khối.
- **Đọc rải rác.** Định vị tới một khối, truyền khối đó, rồi lại định vị tới khối tiếp theo. Lặp lại cho đến khi đọc đủ 400 khối.

Hai cách đều lấy được cùng lượng dữ liệu. Điểm khác biệt là cách thứ nhất chỉ định vị một lần, còn cách thứ hai phải định vị 400 lần.

Nhìn hai thanh thời gian, em thấy phần truyền dữ liệu giống nhau nhưng phần định vị chênh lệch rất lớn. Vì vậy, khi so sánh hai cách tìm kiếm, em cần đếm cả hai loại thao tác.

#### Phép chọn và quét tuyến tính — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Muốn lấy bản ghi thỏa điều kiện, có thể lần lượt kiểm tra các bản ghi trong tệp.

Trong ví dụ này, điều kiện là mã giảng viên bằng 76766.

1. Định vị tới khối 1.
2. Đọc khối 1 và kiểm tra các mã trong khối.
3. Chưa gặp mã cần tìm thì đọc tiếp khối 2, rồi khối 3.
4. Đọc khối 4, gặp mã 76766 và lấy bản ghi tương ứng.

Cách này tìm được bản ghi vì em lần lượt đi qua những nơi bản ghi có thể nằm. Nó sử dụng cách đọc tuần tự vừa học, nên chỉ cần định vị một lần.

Tuy nhiên, nếu gặp bản ghi ngay ở khối 2 thì có được dừng không, nếu nhiều bản ghi cùng thỏa điều kiện thì phải làm gì, và nếu đọc hết vẫn không gặp thì trả về gì, em **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`).

#### Tìm nhị phân trên khối — `lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`

**Ý tưởng.** Tận dụng việc các mã đã được xếp tăng dần để đọc một khối ở giữa và loại bỏ những khối chắc chắn không chứa mã cần tìm.

Em có thể chạy lại ví dụ theo bảng vết.

1. Ban đầu cả bốn khối đều có thể chứa mã 76766.
2. Đọc khối 2. Mã lớn nhất ở đây là 33456, vẫn nhỏ hơn mã cần tìm. Vì các mã đã xếp tăng dần, em loại được cả khối 1 và khối 2.
3. Còn khối 3 và khối 4. Đọc khối 3, thấy mã lớn nhất là 76543, vẫn nhỏ hơn mã cần tìm. Em loại tiếp khối 3.
4. Chỉ còn khối 4. Đọc khối này và tìm thấy 76766.

So với quét, em đã tránh đọc khối 1. Em hiểu tại sao được phép bỏ qua khối chưa đọc này, vì ngay cả mã lớn nhất của khối 2 cũng đã nhỏ hơn mã cần tìm.

Em cũng thấy số khối còn phải xét giảm từ bốn xuống hai rồi xuống một. Đó là lý do phương pháp này có thể có lợi khi tệp lớn.

Có bốn điều em chưa tự giải thích được.

- Khi có hai khối ở giữa, vì sao chọn khối bên trái?
- Nếu mã cần tìm nhỏ hơn mã đầu của khối vừa đọc thì giữ lại những khối nào?
- Nếu mã nằm giữa mã đầu và mã cuối nhưng không xuất hiện trong khối thì có phải tìm tiếp không?
- Các khối 2, 3, 4 nằm cạnh nhau, vì sao quét qua chúng không cần định vị lại, còn tìm nhị phân lại tính ba lần định vị?

Quy tắc tổng quát và lý do của những quyết định này **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`).

#### Khi tìm nhị phân không dùng được — `lec12-s02-07`

Em thấy hai tình huống.

- **Tìm theo tên.** Các khối được xếp theo mã. Nhìn các tên Mozart, Einstein, Katz, Crick, em thấy tên không tăng dần theo thứ tự khối. Đọc tên ở giữa không giúp em biết nên bỏ nửa nào, nên em phải quét.
- **Có khối tràn.** Khi tìm mã 32222, đường tìm dừng ở khối 2 và báo không có, trong khi bản ghi thực sự nằm ở khối tràn cuối tệp.

Em hiểu rằng cách sắp xếp dữ liệu có thể làm cho việc loại bỏ một phần tệp trở nên sai. Tuy nhiên, vì sao thuật toán được phép dừng ngay tại khối 2 trước khi có khối tràn, và vì sao bản ghi mới lại phải đưa ra cuối tệp, em **không rút ra được từ trang chiếu** (`lec12-s02-07`).

### 1.3. Các công thức và cách sử dụng kết quả

#### Thời gian đọc dữ liệu — `lec12-s02-03`

\[
T=b\,t_T+S\,t_S
\]

Em hiểu từng thành phần như sau.

- \(b\) là số khối được truyền.
- \(t_T\) là thời gian truyền một khối. Từ dòng thay số, em suy ra mỗi khối mất 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian một lần định vị. Từ dòng thay số, em suy ra mỗi lần mất 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu.
- \(S\,t_S\) là tổng thời gian định vị.

Em cộng hai khoản này để biết tổng thời gian đọc, sau đó so sánh các cách đọc.

**Đọc 400 khối liền nhau**

\[
400\cdot0{,}1+1\cdot4=40+4=44\ \text{ms}
\]

**Đọc 400 khối rải rác**

\[
400\cdot0{,}1+400\cdot4=40+1\,600=1\,640\ \text{ms}
\]

Cả hai đều mất 40 ms để truyền. Khoản chênh lệch đến từ định vị. Một lần định vị mất thời gian bằng 40 lần truyền một khối.

#### Chi phí tìm mã 76766 — `lec12-s02-05`

**Quét tuyến tính**

\[
b=4,\quad S=1
\]

\[
0{,}4+4=4{,}4\ \text{ms}
\]

Em truyền bốn khối, mỗi khối 0,1 ms, và định vị một lần hết 4 ms.

**Tìm nhị phân**

\[
b=3,\quad S=3
\]

\[
0{,}3+12=12{,}3\ \text{ms}
\]

Em truyền ba khối và tính ba lần định vị, tương ứng với ba vòng trong bảng vết.

**So sánh**

\[
12{,}3-4{,}4=8-0{,}1=7{,}9\ \text{ms}
\]

Tìm nhị phân tiết kiệm một lần truyền, tức 0,1 ms, nhưng phải trả thêm hai lần định vị, tức 8 ms. Cuối cùng, tìm nhị phân chậm hơn 7,9 ms.

Đây là phép tính em tự giải thích được rõ nhất trong mạch.

#### Tổng quát hóa chi phí — `lec12-s02-06`

Em hiểu \(b_r\) là tổng số khối của tệp. Nó có thể khác số khối thực sự được đọc trong một lần tìm.

Với bốn khối, trang này nhắc lại hai kết quả 4,4 ms và 12,3 ms.

Với bảng `takes` có 400 khối, em tính được thời gian quét bằng cách cộng một lần định vị với thời gian truyền 400 khối.

\[
4+400\cdot0{,}1=44\ \text{ms}
\]

Đối với tìm nhị phân, em nhìn dãy số

\[
400\to200\to100\to50\to25\to12\to6\to3\to1
\]

và hiểu rằng sau mỗi vòng, số khối còn phải xét giảm xuống nhiều nhất bằng một nửa. Có chín trạng thái cần đọc khối giữa, kể cả khi chỉ còn một khối.

Mỗi vòng tính một lần định vị và một lần truyền.

\[
9\cdot(4+0{,}1)=36{,}9\ \text{ms}
\]

Em tự tính được tìm nhị phân nhanh hơn quét 7,1 ms. Kết quả đã đảo ngược so với ví dụ bốn khối.

Tuy nhiên, mục “Mặt trang” chỉ ghi “bảng (20)”. Công thức tổng quát tính số vòng cho một tệp bất kỳ, ý nghĩa phép lấy phần nguyên và việc những thời gian trên là thời gian tối đa hay thời gian của mọi lần tìm **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Chi phí của 100 lần tìm — `lec12-s02-07`

\[
100\cdot36{,}9=3\,690\ \text{ms}
\]

Em hiểu số 100 là số lần tìm, 36,9 ms là thời gian đang được dùng cho một lần tìm, và 3 690 ms là tổng thời gian của 100 lần như vậy.

Nhưng 100 lần tìm này cần hoàn thành trong bao lâu, 3 690 ms có đáp ứng yêu cầu không, và tại sao cần tìm một phương pháp khác, em **không rút ra được từ trang chiếu** (`lec12-s02-07`).

---

## 2. Đánh giá chung sau khi đối chiếu bản sửa

**Bản sửa đã tiến bộ rõ rệt ở khả năng giúp sinh viên tự tính chi phí và giải thích sự đánh đổi giữa số lần truyền với số lần định vị. Khoảng trống lớn nhất còn lại là khả năng tự chạy thuật toán trên một mã khác với mã đã minh họa.**

Ở bản trước, sinh viên có thể nhớ rằng tìm nhị phân đọc ba khối và mất 12,3 ms. Ở bản này, sinh viên đã có thể giải thích được vì sao chênh lệch là 7,9 ms, lần theo quá trình thu hẹp phạm vi và đếm được chín vòng trên 400 khối.

Tuy nhiên, còn một phép thử rất đáng chú ý. Nếu sau khi học `lec12-s02-05`, giảng viên đổi mã cần tìm từ 76766 thành 32222 thì sinh viên có tự quyết định được thuật toán phải làm gì không?

Đó chính là kiến thức cần thiết để hiểu phản ví dụ ở `lec12-s02-07`. Hiện hai trang này chưa nối được với nhau đầy đủ.

Theo `storyboard-chung.md`, phần giảng đã có đủ 55 trang, mạch 2 có sáu trang và 15 phút. Quyết định không thêm trang `lec12-s02-05a` là hợp lý trong bối cảnh hiện tại. Các đề xuất dưới đây đều có thể thực hiện trên sáu trang đang có, không cần fragment hay thêm một trang giả mã.

## 3. Đối chiếu từng đề xuất của lần nhận xét trước

### `lec12-s02-00` — Mở bằng câu hỏi có thể kiểm chứng

**Mức độ thực hiện: Một phần, đạt phần lớn mục đích.**

- Dòng dẫn của trang tiêu đề vẫn giữ cách phát biểu mô hình chi phí.
- Câu hỏi so sánh quét và tìm nhị phân đã được đưa lên `lec12-s02-03`.
- Định nghĩa phép chọn đã xuất hiện tại `lec12-s02-04`.

Việc đặt câu hỏi ở trang nội dung đầu tiên vẫn tạo được động cơ học. Không nhất thiết phải lặp lại ở trang tiêu đề.

Điểm còn thiếu là sự liên hệ giữa câu hỏi tìm một mã và áp lực phải phục vụ nhiều truy vấn đã nêu ở `lec12-s01-05`. Có thể khắc phục ở cuối mạch.

### `lec12-s02-03` — Cho sinh viên nhìn thấy một lần định vị

**Mức độ thực hiện: Rất tốt.**

Hầu hết đề xuất quan trọng đã được tiếp thu.

- Có hai hàng vị trí khối liền nhau và rải rác.
- Có mũi tên định vị.
- Giữ hai thanh thời gian cùng tỉ lệ.
- Có khung phóng cho thanh 44 ms.
- Công thức và hai dòng thay số đã được ghi rõ trong “Mặt trang”.
- Hai thành phần chi phí có màu nhất quán.
- Tiêu đề nêu trực tiếp quan hệ giữa một lần định vị và 40 lần truyền.

Khung phóng là một cải tiến đặc biệt hữu ích. Khi hai thanh cùng tỉ lệ, thanh 44 ms chỉ dài khoảng 2,7% thanh 1 640 ms. Nếu thiếu khung phóng, sinh viên rất khó nhìn ra phần 4 ms.

Còn hai chi tiết nhỏ cần hoàn thiện là nhãn đơn giá và số lần thao tác trên từng hàng hình.

### `lec12-s02-04` — Làm rõ dữ kiện của câu hỏi dự đoán

**Mức độ thực hiện: Tốt.**

Đã thực hiện được hầu hết các đề xuất.

- Mã 76766 có mặt trong cả câu định nghĩa và hình.
- Hình cho biết tệp được xếp theo mã, có bốn khối, mỗi khối ba mã.
- Hai đường đọc được phân biệt.
- Đường tìm nhị phân được đánh số vòng.
- Các phương án trả lời đã cân đối, không kèm lời giải thích thiên về một phương án.
- Hình không tiết lộ thời gian trước khi sinh viên dự đoán.

Điểm chưa hoàn thành là cách biểu diễn sự ngắt quãng giữa các lượt đọc của tìm nhị phân. Đánh số 1–3 cho biết thứ tự đọc, nhưng chưa giải thích được vì sao phải tính ba lần định vị.

### `lec12-s02-05` — Biến bảng vết thành quá trình loại trừ

**Mức độ thực hiện: Tốt về tính toán, khá về trực giác thuật toán.**

Đã có bốn thay đổi đáng giá.

- Bỏ ba ký hiệu \(lo,hi,mid\) khỏi mặt trang.
- Thay bằng cột “Khối còn xét”.
- Giữ thứ tự và màu của hai thành phần chi phí giống `lec12-s02-03`.
- Bổ sung phép tính \(8-0{,}1=7{,}9\) ms.

Đặc biệt, cột “Khối còn xét” là một phương án thay thế hợp lý cho hình ba hàng đã đề xuất trước đây. Sinh viên dễ theo dõi trạng thái thuật toán hơn mà vẫn giữ được bảng vết.

Tuy vậy, ba ý chưa được giải quyết đầy đủ.

1. Phần bị loại chưa được thể hiện trực tiếp.
2. Lý do loại các khối chưa đọc vẫn phải tự suy luận.
3. Câu giải thích mỗi vòng đọc ở vị trí mới chưa diễn đạt rõ giả thiết tính chi phí.

### Đề xuất cũ về `lec12-s02-05a` — Quy tắc tìm kiếm trên khối

**Mức độ thực hiện: Không thêm trang theo quyết định của tác giả, nội dung cốt lõi vẫn còn thiếu.**

Tôi đồng ý với việc không thêm trang trong phiên bản hiện tại. Storyboard chung đã sử dụng hết hai trang dự phòng, đồng thời xác định tìm nhị phân là kiến thức tiên quyết.

Tuy nhiên, sinh viên biết tìm nhị phân trên mảng chưa chắc đã biết xử lý trường hợp **mã nằm trong khoảng khóa của một khối nhưng không có trong khối đó**.

Đề xuất cũ có hai phần cần tách biệt.

- Thêm một trang riêng có thể bỏ.
- Quy tắc quyết định dựa trên khoảng khóa của khối vẫn cần xuất hiện ở `lec12-s02-05` hoặc `lec12-s02-07`.

### `lec12-s02-06` — Làm cho logarithm xuất hiện từ việc đếm vòng

**Mức độ thực hiện: Khá tốt, đã thu hẹp đáng kể khoảng cách giữa ví dụ và công thức.**

Đã thực hiện được ba điểm quan trọng.

- Có dãy số từ 400 khối xuống một khối.
- Có câu giải thích mỗi vòng giữ nhiều nhất một nửa.
- Hai cặp kết quả ở bốn khối và 400 khối đã được đặt cùng trang.

Công thức tổng quát trong mục “Công thức trung tâm” đúng với Mệnh đề 12.7. Dấu \(\le\) trong cột số lần cũng là một cải tiến đúng hướng.

Tuy nhiên, sinh viên vẫn cần tự nối ba ý giữa dãy số, công thức logarithm và chi phí tối đa. Phần đảo chiều đã có đủ dữ liệu nhưng chưa được làm nổi bật bằng bố cục hay câu kết luận.

### `lec12-s02-07` — Cho thấy thuật toán thất bại như thế nào

**Mức độ thực hiện: Tốt về lựa chọn minh họa, còn thiếu giải thích nguyên nhân và câu chuyển mạch.**

Đã tiếp thu những đề xuất chính.

- Tiêu đề thống nhất thành hai giới hạn.
- Chi phí 100 lần tìm được tách thành câu dẫn.
- Các tên Mozart, Einstein, Katz, Crick minh họa trực tiếp sự khác biệt giữa thứ tự mã và thứ tự tên.
- Có hình khối tràn chứa 32222.
- Có hai nhãn đối lập “không có” và “vẫn tồn tại”.

Đây là một cải tiến lớn so với việc chỉ liệt kê các giới hạn bằng chữ.

Tuy nhiên, sinh viên đang được nhìn thấy kết quả sai của thuật toán trước khi hiểu đầy đủ quy tắc khiến thuật toán đưa ra kết quả ấy. Ngoài ra, con số 3 690 ms chưa được đặt cạnh thời gian cho phép là 1 000 ms.

---

## 4. Những điểm cần sửa trước khi dựng trang chiếu

### 4.1. `lec12-s02-03`, `lec12-s02-04`, `lec12-s02-05` — Làm rõ vì sao ba khối kề nhau vẫn được tính ba lần định vị

**Đây là vấn đề cần ưu tiên cao nhất của mạch.**

Một sinh viên chú ý nghe giảng hoàn toàn có thể lập luận như sau.

> Vừa rồi em học rằng các khối liền nhau chỉ cần định vị một lần. Bây giờ tìm nhị phân đọc đúng ba khối liền nhau là 2, 3, 4. Tại sao lại tính ba lần?

Câu hiện tại ở `lec12-s02-05` là:

> Quét xong trước, vì mỗi vòng tìm nhị phân đọc khối ở vị trí mới.

Câu này chưa giải quyết được thắc mắc. Khi quét từ khối 2 sang khối 3, đầu đọc cũng đang đọc một vị trí mới.

Đối chiếu Định nghĩa 12.3, Thuật toán 12.6 và Ví dụ 12.4 trong `ghi-chu.md`, điều cần làm rõ là quy ước tính chi phí của từng lượt đọc.

- Quét được tính như một lượt đọc liên tục.
- Mỗi vòng tìm nhị phân được tính như một lượt đọc độc lập, chịu đủ chi phí định vị và truyền.

Việc phải so sánh trước khi quyết định khối tiếp theo giải thích sự phụ thuộc giữa các vòng. Việc tính đủ chi phí định vị cho mỗi vòng là giả thiết của mô hình. Hai điều này cần được diễn đạt riêng.

**Đề xuất sửa hình `lec12-s02-04`**

Giữ bốn khối hiện tại. Bên dưới bố trí hai đường đọc thẳng hàng.

- Hàng quét có một mũi tên định vị ở đầu và một nét truyền liên tục chạy qua cả bốn khối.
- Hàng tìm nhị phân có ba mũi tên định vị riêng tới khối 2, 3, 4. Giữa các mũi tên đặt một dấu ngắt nhỏ với nhãn “so sánh”.
- Mỗi mũi tên được đánh số vòng như bản hiện tại.
- Chưa ghi thời gian để giữ nguyên câu hỏi dự đoán.

**Đề xuất thay câu mở đầu `lec12-s02-05`**

> **Quét xong trước.** Mô hình tính một lần định vị cho mỗi vòng tìm nhị phân.

Câu này ngắn hơn câu hiện tại và xác định đúng bản chất của giả thiết.

Có thể kiểm tra tầm quan trọng của việc sửa bằng một phép tính. Nếu sinh viên hiểu ba khối 2, 3, 4 được đọc liên tục với một lần định vị, em sẽ tính ra \(4+0{,}3=4{,}3\) ms và chọn tìm nhị phân. Phép tính ấy hoàn toàn nhất quán với những gì em vừa hiểu ở `lec12-s02-03`.

Do đó, nếu không nói rõ giả thiết, câu hỏi dự đoán có nguy cơ kiểm tra việc đoán quy ước của giảng viên.

### 4.2. `lec12-s02-04`, `lec12-s02-05` — Giúp sinh viên tự chạy thuật toán với một mã mới

Bảng vết hiện tại có một hạn chế về lựa chọn ví dụ. Khi tìm 76766, hai lần thu hẹp đều đi về phía phải và lần cuối tìm thấy bản ghi.

Sinh viên chưa từng nhìn thấy thao tác giữ phía trái hoặc kết luận không có.

Không cần thêm `lec12-s02-05a`. Có thể sử dụng chính khối 2 để thể hiện toàn bộ quy tắc cần thiết.

**Đề xuất điều chỉnh bảng vết ở `lec12-s02-05`**

Giữ ba hàng tương ứng ba vòng. Trong cột “Khối còn xét”, biểu diễn bốn số khối ở vị trí cố định trên cả ba hàng.

- **Vòng 1:** hiện đủ bốn số, viền đậm số 2. Sau phép so sánh, đánh dấu loại khối 1 và 2.
- **Vòng 2:** khối 1 và 2 mờ đi, viền đậm khối 3. Đánh dấu loại tiếp khối 3.
- **Vòng 3:** chỉ khối 4 còn rõ, khoanh mã 76766.

Các ô này có thể dựng ngay trong bảng HTML, không cần một SVG mới. Dùng viền và độ đậm nhạt để giữ quy ước màu cam, xanh cho hai thành phần chi phí.

Thay tiêu đề cột “So sánh” bằng **“So sánh và quyết định”**. Nội dung mỗi hàng cho biết cả kết quả so sánh và phần được giữ lại.

Điều sinh viên cần nhìn thấy là một quyết định được hình thành từ dữ liệu vừa đọc.

**Đề xuất bổ sung quy tắc bằng một dải minh họa ngắn**

Dùng khoảng mã của khối 2, với ba mã 22222, 32343, 33456.

- Bên trái đặt 12121, chú thích “giữ bên trái”.
- Bên trong khoanh 32343, chú thích “kiểm tra trong khối”.
- Bên phải đặt 76766, chú thích “giữ bên phải”.

Trường hợp 32222 nằm trong khoảng nhưng vắng mặt có thể dành cho `lec12-s02-07`.

Nếu trang quá chật, ưu tiên giữ bảng vết và chuyển toàn bộ dải minh họa khoảng khóa sang `lec12-s02-07`, thay vì thu nhỏ chữ.

**Câu diễn đạt tính đúng nên có trên mặt trang**

> Nếu mã tồn tại, nó vẫn thuộc phần được giữ lại.

Đây là ý chính của bất biến trong chứng minh Mệnh đề 12.7. Sinh viên có thể kiểm chứng ngay trên ba hàng của bảng vết mà không cần học thêm ký hiệu.

### 4.3. `lec12-s02-04`, `lec12-s02-06` — Phân biệt phép chọn tổng quát với tìm một khóa chính

Câu định nghĩa phép chọn đã được thêm, nhưng cụm “lấy bản ghi thỏa điều kiện” vẫn có thể khiến sinh viên nghĩ rằng phép chọn luôn chỉ trả về một bản ghi.

Theo Thuật toán 12.5 và 12.6, cần phân biệt hai tình huống.

- Quét tuyến tính có thể lấy mọi bản ghi thỏa một điều kiện.
- Tìm nhị phân đang xét tra một giá trị khóa chính trên tệp xếp theo khóa đó.

**Đề xuất sửa câu ở `lec12-s02-04`**

> Phép chọn lấy mọi bản ghi thỏa điều kiện. Ví dụ này tìm `ID = 76766`.

Có thể đổi nhãn “xếp theo mã” trên hình thành “xếp theo ID” và bổ sung nhãn ngắn “ID duy nhất”.

Ở `lec12-s02-06`, nên ghi rõ trường hợp quét có thể dừng sớm khi đã gặp khóa chính.

Đây cũng là cơ hội sử dụng một câu hỏi kiểm tra rất ngắn trong lúc giảng.

> Nếu đổi mã cần tìm thành 32343, cách nào nhanh hơn?

Theo cùng mô hình, quét đọc hai khối và mất 4,2 ms. Tìm nhị phân gặp ngay ở khối 2 và mất 4,1 ms.

Ví dụ này cho thấy ngay trên cùng một tệp bốn khối, kết quả so sánh cũng có thể thay đổi theo mã cần tìm. Nhờ vậy, sinh viên có lý do tự nhiên để quan tâm đến chi phí trường hợp xấu nhất ở trang tiếp theo.

### 4.4. `lec12-s02-06` — Phân biệt số vòng tối đa với số vòng thực tế

Đây là trang cần chỉnh nhiều nhất về cách tổ chức toán học.

**Điểm thứ nhất — Ghi rõ nội dung bảng trong “Mặt trang”.**

Ở `lec12-s02-03`, bản sửa đã giải quyết triệt để tình trạng công thức quan trọng chỉ xuất hiện trong mô tả thiết kế. `lec12-s02-06` vẫn còn dòng “bảng (20)”.

Nên ghi cụ thể bảng sẽ được đưa nguyên vẹn từ mục “Công thức trung tâm” lên mặt trang, bao gồm dấu \(\le\) và các cột số lần, chi phí mỗi lần, đóng góp. Như vậy người rà soát có thể xác định chắc chắn sinh viên sẽ nhìn thấy gì.

**Điểm thứ hai — Đặt giả thiết trước khi thay số.**

Câu hiện tại chỉ cho biết các khối liền nhau và xếp theo khóa. Nên thay bằng dòng ngắn hơn về mặt ý nghĩa nhưng đầy đủ hơn về điều kiện tính.

> **Trường hợp xấu nhất.** Tệp gồm \(b_r\) khối liền nhau, xếp theo khóa chính. Bộ đệm rỗng.

Khi ấy, sinh viên hiểu tại sao quét được tính với toàn bộ số khối và tại sao kết quả nhị phân là một cận trên.

**Điểm thứ ba — Giúp sinh viên nhìn thấy nguồn gốc của dấu cộng một.**

Dãy số hiện tại là một lựa chọn tốt.

\[
400\to200\to100\to50\to25\to12\to6\to3\to1
\]

Tuy nhiên, dãy này có tám mũi tên và chín số. Sinh viên rất dễ đếm thành tám vòng nếu chưa hiểu mỗi số biểu diễn trạng thái nào.

**Đề xuất trình bày**

- Đặt nhãn “Khối còn xét trước mỗi vòng” ở đầu dãy.
- Đánh số vòng từ 1 đến 9 ngay dưới các số.
- Khoanh số 1 cuối cùng, bổ sung nhãn “vẫn phải đọc”.
- Làm nổi cặp 25 và 12 để cho thấy khi số khối lẻ, khối giữa đã được đọc và bị loại khỏi phần còn lại.

Sau đó nối trực tiếp với công thức

\[
\underbrace{\lfloor\log_2 b_r\rfloor}_{\text{số lần thu hẹp tối đa}}
+
\underbrace{1}_{\text{đọc khối cuối}}
\]

Với 400 khối, sinh viên nhìn thấy tám lần thu hẹp và một lần đọc cuối cùng. Với bốn khối, em nhìn thấy hai lần thu hẹp và một lần đọc cuối cùng.

Không cần bổ sung công thức logarithm thứ hai hay một chứng minh dài.

### 4.5. `lec12-s02-05`, `lec12-s02-06` — Làm nổi bật nguyên nhân khiến kết quả đảo chiều

Bản sửa đã đặt hai cặp thời gian cùng trang. Đây là bước tiến tốt, nhưng cách ghi “4,4 và 12,3 ms” vẫn buộc sinh viên phải nhớ số nào thuộc phương pháp nào.

Điều đáng khai thác nhất là cùng một phép đánh đổi xuất hiện ở cả hai quy mô.

**Với bốn khối — `lec12-s02-05`**

- Tìm nhị phân bớt một lần truyền, tiết kiệm 0,1 ms.
- Tăng hai lần định vị, tốn thêm 8 ms.
- Chậm hơn 7,9 ms.

**Với 400 khối — `lec12-s02-06`**

- Tìm nhị phân bớt 391 lần truyền, tiết kiệm 39,1 ms.
- Tăng tám lần định vị, tốn thêm 32 ms.
- Nhanh hơn 7,1 ms.

Hai phép tính có cùng cấu trúc.

\[
\begin{aligned}
4\text{ khối}\quad &8-0{,}1=+7{,}9\ \text{ms}\\
400\text{ khối}\quad &32-39{,}1=-7{,}1\ \text{ms}
\end{aligned}
\]

Dấu ở đây biểu diễn thời gian tìm nhị phân trừ thời gian quét.

**Đây là cơ hội trực quan hóa có giá trị nhất còn chưa được khai thác trong bản sửa.** Sinh viên sẽ hiểu vì sao tệp lớn làm thay đổi phương pháp có lợi, thay vì chỉ ghi nhớ hai cặp kết quả.

**Đề xuất bố cục `lec12-s02-06`**

Dưới bảng chi phí, bố trí hai hàng so sánh với hai cột có nhãn cố định “Quét” và “Nhị phân”.

- Hàng bốn khối ghi 4,4 ms và 12,3 ms, khoanh 4,4 ms.
- Hàng 400 khối ghi 44 ms và 36,9 ms, khoanh 36,9 ms.

Nếu đủ diện tích, mỗi kết quả có một thanh ngang nhỏ, phần truyền màu cam, phần định vị màu xanh. Hai cặp thanh sử dụng cùng tỉ lệ để thể hiện sự tăng trưởng của từng thành phần.

Nếu bảng chi phí đã chiếm nhiều diện tích, chỉ cần hai hàng số có nhãn và khoanh kết quả nhỏ hơn.

**Câu chốt đề xuất**

> Tệp lớn lên, số khối quét tăng nhanh hơn số vòng tìm nhị phân.

Có thể thay dòng giải thích hiện tại bằng câu này nếu quy tắc giữ một nửa đã được thể hiện ngay trên dãy số.

### 4.6. `lec12-s02-07` — Cho thấy chính xác vì sao khối tràn làm thuật toán trả lời sai

Hình mới đã có kết quả cần quan sát. Phần còn thiếu là chuỗi nguyên nhân dẫn tới kết quả ấy.

Tôi đề xuất giữ nguyên bốn khối và khối tràn, nhưng phóng to khối 2 trong hình.

**Thành phần hình**

- Khối 2 có đủ ba bản ghi 22222, 32343, 33456.
- Đặt mã mới 32222 ở phía trên, có nét đứt chỉ vào khoảng giữa 22222 và 32343.
- Gắn nhãn “khối 2 đầy”.
- Vẽ đường đưa bản ghi mới tới khối tràn ở cuối tệp.
- Đường tìm nhị phân dừng tại khối 2 với nhãn “không có”.
- Khoanh 32222 ở khối tràn, giữ nhãn “vẫn tồn tại”.

Điểm quan trọng nhất là cho sinh viên thấy hai sự kiện.

1. Theo thứ tự mã, 32222 chỉ có thể nằm trong khối 2 nếu tệp vẫn được sắp xếp đúng.
2. Sau khi chèn vào khối tràn, giả thiết ấy không còn đúng.

Có thể dùng câu hỏi ngắn khi chỉ vào hình.

> Trước khi chèn, kiểm tra khối 2 đã đủ chưa? Sau khi chèn thì sao?

Phản ví dụ sẽ đồng thời giải thích quy tắc dừng của tìm nhị phân và điều kiện bảo đảm tính đúng.

Với giới hạn tìm theo tên, nên giữ bốn tên như bản hiện tại. Có thể thay dòng “Tệp xếp theo mã: tìm theo tên phải quét” bằng câu chính xác hơn trong phạm vi đang xét.

> Tên chưa được sắp xếp. Không thể loại nửa tệp theo tên.

Cách diễn đạt này nhấn mạnh lý do thuật toán không dùng được, đồng thời tránh tạo ấn tượng rằng tìm theo tên luôn phải quét kể cả sau khi đã học chỉ mục.

### 4.7. `lec12-s02-07` — Khép lại tình huống 100 truy vấn và mở sang chỉ mục

Dòng hiện tại

> Trên `takes`, 100 lần tìm nhị phân tốn \(100\cdot36{,}9=3\,690\) ms.

đã nối được con số với trang trước nhưng còn hai vấn đề.

- 36,9 ms là chi phí trường hợp xấu nhất.
- Thiếu mốc thời gian để sinh viên đánh giá 3 690 ms có lớn hay không.

**Đề xuất thay câu dẫn**

> Với 100 truy vấn mỗi giây, thời gian đĩa trong trường hợp xấu nhất là

\[
100\cdot36{,}9=3\,690\ \text{ms}>1\,000\ \text{ms}.
\]

Trong mô hình một đĩa phục vụ tuần tự, kết quả này cho thấy tìm nhị phân chưa bảo đảm đáp ứng tải truy vấn đã đặt ra.

Không cần thêm biểu đồ thanh thời gian ở đây, vì `lec12-s06-03b` đã dành riêng cho việc tổng hợp thời gian 100 truy vấn. Một phép so sánh với 1 000 ms là đủ cho mạch 2.

**Câu chuyển sang `lec12-s03-00` đề xuất**

> Có thể lưu riêng thông tin chỉ ra khối cần đọc không?

Có thể dùng câu này làm dòng dẫn của `lec12-s03-00` nếu `lec12-s02-07` đã hết diện tích.

Khi ấy, sinh viên bước sang mạch 3 với một nhu cầu cụ thể. Em muốn giảm số lần định vị, tìm theo thuộc tính khác và duy trì khả năng tìm kiếm sau khi dữ liệu thay đổi.

---

## 5. Một số chi tiết nhỏ nên chỉnh khi dựng

### `lec12-s02-03` — Gắn đơn giá trực tiếp với thao tác

Thay vì để sinh viên suy ra từ dòng thay số, có thể đặt hai nhãn ngắn ngay cạnh phần chú giải.

- Truyền một khối — 0,1 ms.
- Định vị một lần — 4 ms.

Trên hai hàng hình, bổ sung nhãn “1 lần định vị” và “400 lần định vị”. Dùng cùng một cách sắp thứ tự giữa công thức và khung phóng, chẳng hạn \(44=40+4\), để sinh viên dễ đối chiếu hai màu.

Tiêu đề “Một lần định vị tốn bằng 40 lần truyền” nên được giữ. Khi giảng, cần phân biệt một lần định vị mất 4 ms với một lần đọc độc lập gồm cả định vị và truyền mất 4,1 ms.

### `lec12-s02-04` — Điều chỉnh diễn giải phương án sai

Storyboard cho rằng sinh viên chọn “như nhau” vì coi \(t_S\) và \(t_T\) cùng cỡ. Đây chưa phải lời giải thích thật chính xác.

Nếu hai đơn giá bằng nhau, quét tốn năm đơn vị thao tác và tìm nhị phân tốn sáu đơn vị. Hai cách vẫn khác nhau.

Có thể thay phần ghi chú về hiểu nhầm của phương án (3) bằng:

> Sinh viên cho rằng cùng tìm một bản ghi trên cùng tệp thì thời gian đọc như nhau.

Hoặc sử dụng phương án này để phát hiện sinh viên chưa có mô hình đếm thao tác rõ ràng. Không cần sửa ba lựa chọn trên mặt trang.

### `lec12-s02-05`, `lec12-s02-06` — Giữ thứ tự hai thành phần chi phí

Ở `lec12-s02-03` và `lec12-s02-05`, công thức đi theo thứ tự truyền rồi định vị. Sang `lec12-s02-06`, dòng thay số lại viết định vị trước rồi truyền.

Về toán học, hai cách hoàn toàn tương đương. Về nhận thức, sinh viên sẽ dễ đối chiếu hơn nếu thứ tự được giữ xuyên suốt.

Có thể viết

\[
\begin{aligned}
T_{\text{quét,max}}&=400\cdot0{,}1+4=44\ \text{ms}\\
T_{\text{nhị phân,max}}&=9\cdot(0{,}1+4)=36{,}9\ \text{ms}.
\end{aligned}
\]

Giữ màu cam cho truyền và xanh cho định vị như quy ước toàn bài.

### `lec12-s02-06` — Kiểm tra mật độ thực tế khi dựng

Trang hiện có 39 từ theo cách đếm của storyboard, nhưng còn bảng bốn cột, công thức logarithm, hai dòng thay số và dãy chín số.

Khối lượng thông tin sinh viên phải xử lý lớn hơn nhiều so với số từ được đếm.

Khi dựng ở kích thước 1280 × 720, nên ưu tiên thứ tự đọc sau.

1. Dãy số khối còn xét và số vòng.
2. Bảng chi phí với công thức tổng quát.
3. Hai cặp kết quả có nhãn phương pháp.

Không nên đưa toàn bộ các phép tính bổ sung ở mục 4.5 lên mặt trang cùng lúc. Có thể sử dụng phần phân tích 391 lần truyền và tám lần định vị trong lời giảng nếu bố cục không đủ rộng.

---

## 6. Thứ tự ưu tiên cho vòng sửa tiếp theo

### Ưu tiên 1 — Để sinh viên tự giải thích được thuật toán

- `lec12-s02-04`, `lec12-s02-05` — Nêu rõ giả thiết mỗi vòng tìm nhị phân được tính như một lượt đọc độc lập.
- `lec12-s02-05`, `lec12-s02-07` — Thể hiện quy tắc so với khoảng khóa, phần bị loại và trường hợp mã thuộc khoảng nhưng không xuất hiện.
- `lec12-s02-06` — Ghi rõ trường hợp xấu nhất, phân biệt tám lần thu hẹp với chín lần đọc.

### Ưu tiên 2 — Để sinh viên giải thích được sự đảo chiều

- `lec12-s02-05`, `lec12-s02-06` — So sánh khoản tiết kiệm truyền với khoản tăng thêm do định vị ở cả hai quy mô.
- `lec12-s02-06` — Gắn nhãn phương pháp vào từng kết quả, làm nổi cách nhanh hơn.
- `lec12-s02-03` — Hoàn thiện nhãn số lần và đơn giá trên hình.

### Ưu tiên 3 — Để sinh viên hiểu vì sao cần học chỉ mục

- `lec12-s02-07` — Thể hiện vị trí lẽ ra chứa 32222 và lý do bản ghi phải vào khối tràn.
- `lec12-s02-07` — Đặt 3 690 ms cạnh 1 000 ms trong tình huống 100 truy vấn mỗi giây.
- `lec12-s02-07`, `lec12-s03-00` — Đặt câu hỏi về việc lưu thông tin chỉ ra khối cần đọc.

**Không đề xuất tăng số trang.** Ba thay đổi có giá trị nhất đều có thể thực hiện bằng cách thay câu hiện có, điều chỉnh bảng vết và bổ sung chi tiết trong các hình đã lên kế hoạch.

## 7. Chấm điểm storyboard sau chỉnh sửa

Bản sửa có tiến bộ ở cả bảy tiêu chí so với lần nhận xét trước. Điểm mạnh nhất là cặp dự đoán – kiểm chứng và việc liên kết màu sắc, phép tính với chi phí thực tế. Ba tiêu chí liên quan trực tiếp đến phần kể lại vẫn dưới 9 vì sinh viên chưa tự giải thích đầy đủ giả thiết định vị, quy tắc tìm kiếm trên khối và công thức chi phí tổng quát. Điểm trực quan hóa đánh giá thiết kế dự kiến, chưa thể xác nhận độ dễ đọc của các hình khi trình chiếu thực tế.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Codex: storyboard mạch 2 "— Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach2-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Trong mục này, em chỉ dựa vào phần “Mặt trang” và hình dự kiến, bao gồm mô tả chi tiết các hình ở mục 5 của `storyboard-chung.md`. Em chưa dùng ghi chú bài giảng, nhận xét trước hay phần giải thích quyết định thiết kế để bổ sung kiến thức.*

### 1.1. Ý đồ của mạch

Em muốn biết khi tìm một bản ghi trên đĩa, quét lần lượt hay tìm nhị phân sẽ nhanh hơn, vì đọc ít khối hơn chưa chắc đã tốn ít thời gian hơn. Em bắt đầu bằng việc tìm hiểu hai thành phần của thời gian đọc, thử tìm mã 76766 trên bảng bốn khối, rồi xem kết quả thay đổi thế nào khi bảng có 400 khối. Cuối cùng, em thấy tìm nhị phân vẫn có thể quá chậm khi phải phục vụ nhiều truy vấn và có thể trả lời sai khi dữ liệu không còn được sắp xếp đúng.

### 1.2. Các phương pháp và thuật toán

#### Đọc tuần tự và đọc rải rác — `lec12-s02-03`

**Ý tưởng.** Khi cần đọc cùng một lượng dữ liệu, có thể tiết kiệm thời gian bằng cách giảm số lần định vị đầu đọc.

**Đọc tuần tự**

1. Định vị tới khối đầu tiên.
2. Truyền khối đó.
3. Tiếp tục truyền những khối nằm liền sau nó cho tới khi đọc đủ 400 khối.

**Đọc rải rác**

1. Định vị tới khối cần đọc.
2. Truyền khối đó.
3. Định vị lại tới khối tiếp theo rồi truyền.
4. Lặp lại cho tới khi đọc đủ 400 khối.

Hai cách đều đọc đủ dữ liệu. Cách thứ nhất chỉ định vị một lần, cách thứ hai định vị 400 lần.

Nhìn hai thanh thời gian, em thấy phần thời gian truyền dữ liệu bằng nhau. Phần thời gian định vị tạo ra gần như toàn bộ sự chênh lệch.

Điều này giúp em hiểu rằng khi so sánh hai thuật toán tìm kiếm, em phải đếm cả số khối đọc và số lần định vị.

#### Phép chọn và quét tuyến tính — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Muốn lấy mọi bản ghi thỏa một điều kiện, em có thể lần lượt kiểm tra các bản ghi trong tệp.

Trong ví dụ này, em cần tìm giảng viên có mã 76766.

1. Định vị tới khối 1.
2. Đọc khối 1 và kiểm tra các mã trong khối.
3. Chưa gặp mã cần tìm thì đọc tiếp khối 2, rồi khối 3.
4. Đọc khối 4, gặp mã 76766 và lấy bản ghi tương ứng.

Cách này tìm được bản ghi vì em đi qua tất cả những nơi có thể chứa bản ghi đó. Các khối được đọc liên tục nên em chỉ phải định vị một lần.

Em cũng hiểu từ chữ “mọi” rằng nếu có nhiều bản ghi thỏa điều kiện thì phải lấy đủ những bản ghi ấy.

Tuy nhiên, nếu gặp mã ngay ở khối 2 thì em có được dừng không? Điều gì bảo đảm không còn bản ghi nào khác cùng mã ở những khối sau? Điều kiện cho phép dừng sớm **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`).

#### Tìm nhị phân trên khối — `lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`

**Ý tưởng.** Vì tệp đã xếp theo mã, em đọc một khối ở giữa để loại bỏ những khối chắc chắn không chứa mã cần tìm.

Em chạy lại ví dụ như sau.

1. Ban đầu cả bốn khối đều có thể chứa mã 76766.
2. Đọc khối 2. Mã lớn nhất trong khối là 33456, vẫn nhỏ hơn mã cần tìm. Các mã trong khối 1 còn nhỏ hơn nữa, nên em bỏ cả khối 1 và khối 2.
3. Còn khối 3 và khối 4. Đọc khối 3, thấy mã lớn nhất là 76543, vẫn nhỏ hơn mã cần tìm. Em bỏ tiếp khối 3.
4. Chỉ còn khối 4. Đọc khối này và tìm thấy 76766.

So với quét tuyến tính, em đã tránh được việc đọc khối 1. Em làm được điều đó nhờ thứ tự của các mã trong tệp.

Em cũng hiểu vì sao mô hình tính ba lần định vị mặc dù ba khối vừa đọc nằm cạnh nhau. Trang lời giải quy định mỗi vòng tìm nhị phân được tính một lần định vị. Sau khi đọc một khối, em phải so sánh rồi mới quyết định khối tiếp theo.

Tuy nhiên, nếu thầy đổi mã cần tìm thì em còn gặp ba khó khăn.

- Khi mã cần tìm nhỏ hơn mã đầu tiên của khối giữa, em phải giữ lại chính xác những khối nào?
- Khi mã nằm giữa mã nhỏ nhất và mã lớn nhất nhưng không xuất hiện trong khối, em có phải tìm tiếp ở khối khác không?
- Khi không còn khối nào để xét thì em kết luận thế nào?

Quy tắc tổng quát cho những trường hợp này **không rút ra được từ trang chiếu** (`lec12-s02-05`, `lec12-s02-06`).

Em còn thấy cả hai lần có số khối chẵn đều chọn khối giữa bên trái. Đây có phải quy ước luôn được sử dụng hay không cũng **không rút ra được từ trang chiếu** (`lec12-s02-05`).

#### Hai giới hạn của tìm nhị phân — `lec12-s02-07`

**Tìm theo tên.** Em thấy bốn tên Mozart, Einstein, Katz, Crick xuất hiện theo thứ tự khối. Các tên này không xếp theo thứ tự bảng chữ cái. Vì vậy, sau khi đọc một khối giữa, em không có căn cứ để loại bỏ nửa bên trái hoặc nửa bên phải theo tên.

**Tệp có khối tràn.** Em hiểu diễn biến trong hình như sau.

1. Mã 32222 đáng lẽ thuộc khoảng mã của khối 2.
2. Khối 2 đã đầy.
3. Bản ghi mới được đặt vào khối tràn ở cuối tệp.
4. Khi tìm mã 32222, thuật toán dừng ở khối 2 và báo không có.
5. Trong khi đó, bản ghi vẫn tồn tại ở khối tràn.

Em hiểu rằng việc đưa bản ghi ra cuối tệp đã phá vỡ thứ tự mà thuật toán dựa vào.

Nhưng tại sao thuật toán được phép kết luận ngay rằng không có sau khi kiểm tra khối 2? Khối tràn có được tính vào những khối mà thuật toán đang tìm kiếm hay không? Hai điều này **không rút ra được từ trang chiếu** (`lec12-s02-05`, `lec12-s02-07`).

### 1.3. Các công thức và cách sử dụng kết quả

#### Thời gian đọc dữ liệu — `lec12-s02-03`

\[
T=b\,t_T+S\,t_S
\]

Em hiểu các thành phần như sau.

- \(b\) là số khối được truyền trong một lần thực hiện công việc.
- \(t_T\) là thời gian truyền một khối. Từ dòng thay số, em suy ra mỗi khối mất 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian một lần định vị. Từ dòng thay số, em suy ra mỗi lần mất 4 ms.
- \(b\,t_T\) là tổng thời gian truyền dữ liệu.
- \(S\,t_S\) là tổng thời gian định vị.

Em cộng hai khoản để tính tổng thời gian đọc, sau đó so sánh các cách đọc.

**Đọc 400 khối liền nhau**

\[
400\cdot0{,}1+1\cdot4=40+4=44\text{ ms}.
\]

**Đọc 400 khối rải rác**

\[
400\cdot0{,}1+400\cdot4=40+1\,600=1\,640\text{ ms}.
\]

Cả hai đều mất 40 ms để truyền. Chênh lệch đến từ số lần định vị.

Em còn suy ra được rằng riêng một lần định vị đã tốn thời gian bằng 40 lần truyền một khối. Nếu tính cả việc truyền khối sau khi định vị thì một lượt đọc độc lập mất 4,1 ms.

#### Chi phí tìm mã 76766 — `lec12-s02-05`

**Quét tuyến tính**

\[
b=4,\quad S=1
\]

\[
0{,}4+4=4{,}4\text{ ms}.
\]

Em truyền bốn khối hết 0,4 ms và định vị một lần hết 4 ms.

**Tìm nhị phân**

\[
b=3,\quad S=3
\]

\[
0{,}3+12=12{,}3\text{ ms}.
\]

Ba hàng của bảng vết tương ứng với ba lần đọc khối. Mỗi lần đọc được tính một lần định vị và một lần truyền.

**So sánh**

\[
12{,}3-4{,}4=8-0{,}1=7{,}9\text{ ms}.
\]

Tìm nhị phân tiết kiệm một lần truyền, tức 0,1 ms, nhưng tốn thêm hai lần định vị, tức 8 ms. Cuối cùng, tìm nhị phân chậm hơn 7,9 ms.

Em thấy đây là ví dụ dễ giải thích nhất trong phần này.

#### Chi phí quét trong trường hợp xấu nhất — `lec12-s02-06`

Từ hai hàng đầu của bảng chi phí, em cộng được

\[
T_{\text{quét,max}}=b_r\,t_T+t_S.
\]

Ở đây, \(b_r\) là tổng số khối của tệp. Em hiểu nó khác với \(b\) ở công thức ban đầu. Một tệp có thể có bốn khối nhưng một lần tìm chỉ đọc ba khối.

Trong trường hợp xấu nhất, em phải đọc cả tệp. Các khối nằm liền nhau nên em định vị một lần.

Với 400 khối, em tính được

\[
400\cdot0{,}1+4=44\text{ ms}.
\]

#### Chi phí tìm nhị phân trong trường hợp xấu nhất — `lec12-s02-06`

\[
T_{\text{nhị phân}}
\le
(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Em hiểu công thức này gồm hai phần.

- Phần thứ nhất cho biết nhiều nhất em phải đọc khối giữa bao nhiêu lần.
- Phần thứ hai là thời gian của mỗi lần đọc, gồm một lần truyền và một lần định vị.

Em nhân hai phần để có giới hạn trên của thời gian tìm kiếm.

Dãy số trên trang giúp em đếm được số vòng đối với bảng 400 khối.

\[
400\to200\to100\to50\to25\to12\to6\to3\to1
\]

Em hiểu mỗi số biểu diễn số khối còn xét trước một vòng. Có tám lần thu hẹp, nhưng vẫn phải đọc khối cuối cùng, nên có chín vòng.

\[
9\cdot(0{,}1+4)=36{,}9\text{ ms}.
\]

Với bốn khối, em cũng có thể đếm tương tự. Ban đầu còn bốn khối, tiếp theo còn hai rồi còn một, tổng cộng ba vòng.

Tuy nhiên, vì sao số lần thu hẹp tối đa đối với một số khối bất kỳ lại đúng bằng phần nguyên của logarithm cơ số hai, em chưa giải thích được hoàn toàn. Mối liên hệ tổng quát này **không rút ra được từ trang chiếu** (`lec12-s02-06`).

Em cũng chưa biết `takes` đang được tìm theo thuộc tính nào và thuộc tính đó có bảo đảm chỉ khớp một bản ghi hay không. Điều này **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Vì sao kết quả đảo chiều — `lec12-s02-06`

Với bốn khối, quét mất 4,4 ms và tìm nhị phân mất 12,3 ms. Quét nhanh hơn 7,9 ms.

Với 400 khối, quét mất 44 ms và tìm nhị phân mất nhiều nhất 36,9 ms.

Em có thể tính lại hai số hạng của phép trừ trên trang.

- Tìm nhị phân đọc ít hơn 391 khối, tiết kiệm 39,1 ms.
- Tìm nhị phân định vị nhiều hơn tám lần, tốn thêm 32 ms.

\[
39{,}1-32=7{,}1\text{ ms}.
\]

Lần này, khoản tiết kiệm được lớn hơn khoản phải trả thêm. Tìm nhị phân nhanh hơn khi so sánh chi phí trường hợp xấu nhất.

Em phải tự xác định phương pháp ứng với từng con số và nhận ra hai dòng đang tính hiệu theo hai chiều khác nhau.

#### Chi phí của 100 lần tìm — `lec12-s02-07`

\[
100\cdot36{,}9=3\,690\text{ ms}>1\,000\text{ ms}.
\]

Em hiểu số 100 là số lần tìm, 36,9 ms là thời gian tối đa của một lần tìm và 3 690 ms là tổng thời gian nếu cả 100 lần đều mất từng ấy thời gian.

Em thấy kết quả vượt quá một giây. Như vậy, ngay cả cách nhanh hơn trong ví dụ 400 khối cũng chưa bảo đảm hoàn thành 100 lần tìm trong một giây.

Tuy nhiên, vì sao phải hoàn thành đúng 100 lần tìm trong một giây, những lần tìm này được phục vụ như thế nào và em cần tìm một phương pháp mới có đặc điểm gì, em **không rút ra được từ trang chiếu** (`lec12-s02-07`).

---

## 2. Đánh giá chung sau khi đối chiếu bản sửa

**Bản sửa lần này tiến bộ rõ nhất ở khả năng giúp sinh viên tự tính chi phí, phân biệt trường hợp xấu nhất với một lần tìm cụ thể và giải thích sự đảo chiều giữa hai quy mô tệp.**

Ba vấn đề quan trọng của lần nhận xét trước đã được giải quyết đáng kể.

- `lec12-s02-05` đã nói rõ mỗi vòng tìm nhị phân được mô hình tính một lần định vị.
- `lec12-s02-06` đã đưa đầy đủ bảng chi phí lên mặt trang, ghi trường hợp xấu nhất và đánh số chín vòng tìm.
- `lec12-s02-07` đã thể hiện nguyên nhân xuất hiện khối tràn và đặt 3 690 ms cạnh mốc 1 000 ms.

Tôi đã đối chiếu các phép tính với Định nghĩa 12.3, Thuật toán 12.5–12.6, Mệnh đề 12.7 và Ví dụ 12.4–12.5 trong `ghi-chu.md`. Các kết quả số của storyboard đều đúng theo mô hình đã chọn.

**Khoảng trống lớn nhất còn lại là sinh viên có thể kể lại ví dụ 76766 nhưng chưa chắc tự chạy được thuật toán với một mã khác.** Điều này đặc biệt đáng lưu ý vì chính phản ví dụ 32222 ở cuối mạch đòi hỏi sinh viên hiểu một nhánh của thuật toán chưa xuất hiện trong bảng vết.

Theo `storyboard-chung.md`, mạch này có sáu trang, 15 phút, toàn bộ phần giảng đã dùng đủ 55 trang. Tìm nhị phân cũng là kiến thức tiên quyết. Vì vậy, tôi giữ đề xuất chỉnh sửa trong sáu trang hiện có, không thêm trang giả mã hay trang `lec12-s02-05a`.

## 3. Đối chiếu các đề xuất của lần nhận xét trước

### `lec12-s02-00` — Mở mạch bằng vấn đề cần giải quyết

**Mức thực hiện — Đạt phần lớn mục đích.**

Trang tiêu đề vẫn giới thiệu cách tính thời gian đọc. Câu hỏi cụ thể được đặt ở `lec12-s02-03`.

Cách bố trí này hợp lý vì tình huống 100 truy vấn mỗi giây đã được đặt ở `lec12-s01-05`. Không cần đưa thêm một câu hỏi lên trang tiêu đề.

Điều cần hoàn thiện là khép lại tình huống ấy ở `lec12-s02-07`.

### `lec12-s02-03` — Trực quan hóa chi phí định vị

**Mức thực hiện — Rất tốt.**

Đã thực hiện các đề xuất sau.

- Hai hàng khối liền nhau và rải rác.
- Mũi tên biểu diễn thao tác định vị.
- Nhãn một lần và 400 lần định vị.
- Hai thanh thời gian cùng tỉ lệ.
- Khung phóng thanh 44 ms.
- Thống nhất thứ tự truyền rồi định vị trong khung phóng và công thức.
- Giữ màu nhất quán giữa các biểu diễn.

Khung phóng đặc biệt có giá trị vì thanh 44 ms chỉ dài khoảng 2,7% thanh 1 640 ms. Nếu chỉ dùng hai thanh cùng tỉ lệ, sinh viên khó quan sát được phần 4 ms.

Đề xuất ghi trực tiếp đơn giá 0,1 ms và 4 ms bên cạnh thao tác tương ứng vẫn chưa được thực hiện đầy đủ. Sinh viên có thể suy ra từ dòng thay số, nên đây là chi tiết hoàn thiện.

### `lec12-s02-04` — Câu hỏi dự đoán

**Mức thực hiện — Tốt.**

Những thay đổi đáng giá gồm có.

- Định nghĩa phép chọn đã sử dụng từ “mọi”.
- Mã 76766 được viền đậm trong hình.
- Đường tìm nhị phân được đánh số vòng.
- Có dự kiến đặt nhãn “so sánh” giữa các lượt đọc.
- Ba phương án vẫn giữ hình thức cân đối.
- Phần giải thích phương án “như nhau” đã sửa được sai sót về phép đếm năm và sáu thao tác.

Việc không công bố thời gian trước khi sinh viên dự đoán nên được giữ nguyên.

Hai điểm còn thiếu là tính duy nhất của `ID` và sự phân biệt đủ rõ giữa một lượt đọc liên tục với ba lượt đọc độc lập. Nhãn “so sánh” hiện vẫn có thể bị bỏ khi hình vượt giới hạn số phần tử có nhãn.

### `lec12-s02-05` — Bảng vết và giả thiết tính chi phí

**Mức thực hiện — Rất tốt về mô hình chi phí, khá tốt về trực giác thuật toán.**

Câu mới

> Quét xong trước; mô hình tính một lần định vị cho mỗi vòng tìm nhị phân.

đã giải quyết đúng vấn đề quan trọng nhất của lần nhận xét trước.

Sinh viên có thể phân biệt hai ý. Việc so sánh quyết định khối tiếp theo thuộc về thuật toán. Việc tính đủ chi phí định vị cho mỗi vòng thuộc về mô hình chi phí.

Cột “Khối còn xét” cũng đã tiếp thu tốt đề xuất giữ bốn số khối ở vị trí cố định, làm mờ phần đã loại và viền đậm khối đang đọc. Đây là cách biểu diễn hiệu quả hơn việc buộc sinh viên theo dõi ba biến chỉ số.

Những nội dung chưa được thực hiện đầy đủ gồm có.

- Cột “So sánh” vẫn chưa cho thấy quyết định tương ứng ngay trong cùng hàng.
- Chưa có quy tắc so sánh với cả hai đầu khoảng khóa.
- Chưa có trường hợp giữ phía trái.
- Chưa có trường hợp nằm trong khoảng nhưng không tìm thấy.
- Ý chính của bất biến vẫn nằm trong ghi chú diễn giả theo kế hoạch chung.

Đề xuất bổ sung quy tắc quyết định của lần trước vẫn cần được giữ, dù quyết định không thêm trang riêng là hợp lý.

### `lec12-s02-06` — Tổng quát hóa chi phí và giải thích sự đảo chiều

**Mức thực hiện — Tốt, có nhiều tiến bộ nhất trong vòng sửa này.**

Đã thực hiện được những thay đổi quan trọng.

- Ghi đầy đủ bảng chi phí trong “Mặt trang”.
- Nêu rõ trường hợp xấu nhất trước bảng.
- Giữ dấu \(\le\) ở số lần và tổng đóng góp của tìm nhị phân.
- Thống nhất một dạng công thức logarithm.
- Thống nhất thứ tự truyền rồi định vị trong dòng thay số.
- Ghi số khối còn xét trước mỗi vòng.
- Đánh số vòng từ 1 đến 9.
- Đóng khung kết quả nhỏ hơn.
- Bổ sung phép tính \(39{,}1-32=7{,}1\).

Nhờ đó, sinh viên đã có thể tự kiểm tra gần như toàn bộ các phép tính.

Một số đề xuất vẫn mới được thực hiện một phần.

- Chưa có nhãn phương pháp cố định cho hai cột kết quả.
- Chưa chỉ rõ quan hệ giữa tám lần thu hẹp và dấu cộng một trong công thức.
- Hai hiệu thời gian được viết theo hai chiều khác nhau.
- Chưa nêu điều kiện khóa chính và khả năng dừng sớm.
- Thứ tự trình bày vẫn là bảng tổng quát, thay số rồi mới đến dãy trực quan, trong khi lần trước đề xuất để sinh viên đếm vòng trước khi đọc logarithm.

Đây vẫn là trang có nguy cơ quá tải cao nhất khi dựng.

### `lec12-s02-07` — Hai giới hạn và nhu cầu học chỉ mục

**Mức thực hiện — Tốt về phản ví dụ và tình huống tải truy vấn, còn thiếu bước chuyển sang mạch 3.**

Đã thực hiện được phần lớn đề xuất.

- Phóng to khối 2.
- Bổ sung nhãn “khối 2 đầy”.
- Đánh dấu vị trí lẽ ra chứa 32222.
- Giữ hai kết quả đối lập “không có” và “vẫn tồn tại”.
- Giải thích chính xác hơn rằng không thể loại nửa tệp theo tên.
- Ghi “tối đa” cho chi phí 100 lần tìm.
- Đặt 3 690 ms cạnh 1 000 ms.

Những thay đổi này giúp sinh viên nhìn thấy cả hậu quả về chi phí lẫn hậu quả về tính đúng.

Điều còn thiếu là đường đưa bản ghi mới từ vị trí chèn sang khối tràn, quy tắc khiến thuật toán dừng ở khối 2 và câu hỏi dẫn sang cấu trúc chỉ mục.

---

## 4. Những điểm nên sửa trước khi dựng trang chiếu

### 4.1. `lec12-s02-05`, `lec12-s02-07` — Giúp sinh viên tự chạy thuật toán với một mã mới

**Đây là ưu tiên cao nhất của vòng sửa tiếp theo.**

Bảng vết hiện tại có một hạn chế do chính lựa chọn ví dụ. Khi tìm 76766, mọi quyết định thu hẹp đều giữ phía phải, sau đó tìm thấy bản ghi.

Sinh viên có thể bắt chước đầy đủ ba hàng mà vẫn chưa hiểu thuật toán tìm nhị phân trên khối.

Đối chiếu Thuật toán 12.6, kiến thức mới cần nhấn mạnh là cách sử dụng **khoảng khóa của cả khối**. Đây là phần sinh viên chưa chắc đã gặp khi học tìm nhị phân trên mảng.

#### Đề xuất chỉnh bảng vết ở `lec12-s02-05`

Giữ ba hàng hiện tại. Đổi tên cột cuối từ “So sánh” thành **“So sánh và quyết định”**.

- Vòng 1 ghi \(76766>33456\), kèm biểu diễn giữ khối 3, 4.
- Vòng 2 ghi \(76766>76543\), kèm biểu diễn giữ khối 4.
- Vòng 3 khoanh mã 76766 và đánh dấu tìm thấy.

Trong cột “Khối còn xét”, tiếp tục giữ bốn số ở vị trí cố định. Dùng nét gạch mảnh hoặc dấu loại trên những khối vừa bị loại, còn những khối đã loại ở vòng trước được làm mờ.

Như vậy, sinh viên nhìn thấy cả ba thời điểm trong mỗi vòng.

1. Những khối đang còn khả năng chứa mã.
2. Khối được chọn để đọc.
3. Những khối còn lại sau phép so sánh.

Có thể bỏ cột “Đọc khối” nếu viền đậm đã xác định rõ khối được đọc. Phần diện tích thu được dành cho quyết định.

#### Đề xuất minh họa ba trường hợp bằng chính khối 2

Dùng một dải nằm ngang, ở giữa là khối 2 chứa ba mã thật 22222, 32343, 33456.

- Bên trái khối đặt mã 12121 với chú thích “giữ bên trái”.
- Bên trong khối khoanh 32343 với chú thích “tìm trong khối”.
- Bên phải khối đặt mã 76766 với chú thích “giữ bên phải”.

Khoảng từ 22222 đến 33456 được đánh dấu bằng một ngoặc chung.

Nếu `lec12-s02-05` không đủ diện tích, có thể đưa dải này vào phần phóng to khối 2 ở `lec12-s02-07`. Hai trang khi ấy cùng sử dụng một cách biểu diễn.

Một câu ngắn có giá trị lớn về tính đúng là

> Nếu mã tồn tại, nó vẫn nằm trong phần được giữ lại.

Đây là ý chính của bất biến trong Mệnh đề 12.7. Sinh viên có thể kiểm tra câu này trực tiếp trên ba hàng của bảng vết.

### 4.2. `lec12-s02-04`, `lec12-s02-06` — Phân biệt phép chọn tổng quát với tra cứu khóa chính

Định nghĩa phép chọn hiện đã đúng hơn nhờ chữ “mọi”. Tuy nhiên, sinh viên vẫn có thể đồng nhất việc tìm một mã với mọi phép chọn.

Theo Thuật toán 12.5 và 12.6 trong `ghi-chu.md`, cần làm rõ phạm vi của từng cách.

- Quét tuyến tính có thể lấy mọi bản ghi thỏa điều kiện.
- Khi tìm một giá trị khóa chính, quét có thể dừng ngay sau khi gặp bản ghi.
- Thuật toán tìm nhị phân đang xét giả sử tệp xếp theo chính khóa chính được tra cứu.

**Đề xuất tại `lec12-s02-04`**

Thay nhãn hình “xếp theo mã” bằng hai nhãn ngắn.

- “ID tăng dần”
- “ID duy nhất”

Hai nhãn giải thích hai tính chất khác nhau. Thứ tự cho phép loại khối. Tính duy nhất cho phép dừng khi đã tìm thấy.

**Đề xuất tại `lec12-s02-06`**

Có thể thay dòng mô hình hiện tại bằng

> **Xấu nhất.** \(b_r\) khối liền nhau, xếp theo khóa chính.

Điều kiện bộ đệm ban đầu rỗng trong Mệnh đề 12.7 nên được nhắc bằng một chú thích ngắn nếu còn chỗ. Vì storyboard chung dự kiến giới thiệu thuật ngữ bộ đệm ở `lec12-s03-07`, có thể diễn đạt trước bằng lời quen thuộc như “chưa có khối nào trong bộ nhớ”.

#### Một điểm cần đặc biệt chú ý khi chuyển sang `takes`

Theo Ví dụ 12.2 trong `ghi-chu.md`, khóa chính của `takes` gồm năm thuộc tính. Một sinh viên có thể có nhiều bản ghi cùng `ID`.

Do đó, khi chuyển từ tìm `ID` giảng viên sang tính 36,9 ms trên `takes`, sinh viên có thể hiểu nhầm rằng tìm tất cả đăng ký của một sinh viên cũng chỉ cần chín lần đọc khối.

Nên thay nhãn `takes` ở dòng thay số bằng **“`takes`, tra khóa chính”**. Không cần liệt kê năm thuộc tính trên trang này.

Đây là một chỉnh sửa nhỏ giúp bảo đảm phạm vi áp dụng của công thức.

#### Câu hỏi kiểm tra nên sử dụng khi giảng

Sau `lec12-s02-05`, có thể hỏi ngay trên hình cũ.

> Nếu thay 76766 bằng 32343, cách nào nhanh hơn?

Kết quả theo cùng mô hình là

- Quét đọc hai khối, mất 4,2 ms.
- Tìm nhị phân gặp ngay ở khối 2, mất 4,1 ms.

Ví dụ này có hai tác dụng. Sinh viên hiểu điều kiện dừng sớm và nhận ra ngay trên cùng một tệp bốn khối, kết quả so sánh cũng phụ thuộc vào mã cần tìm.

Đó là động cơ tự nhiên để chuyển sang chi phí trường hợp xấu nhất ở `lec12-s02-06`.

### 4.3. `lec12-s02-07` — Làm cho phản ví dụ khối tràn chính xác và có thể chạy lại

Hình hiện đã tốt hơn đáng kể, nhưng còn hai điểm nên sửa trước khi vẽ SVG.

#### Hiển thị đủ ba mã trong khối 2

Mô tả hiện ghi phóng to “22222 … 33456”.

Dấu ba chấm làm mất một thông tin quan trọng. Sinh viên cần nhìn thấy tận mắt rằng 32222 nằm trong khoảng của khối nhưng không thuộc ba mã thực sự có trong khối.

Nên vẽ đầy đủ

\[
22222\qquad32343\qquad33456
\]

Đặt 32222 bằng nét đứt giữa 22222 và 32343. Giữ nhãn “lẽ ra ở đây” và “khối 2 đầy”.

Vẽ thêm một đường nét đứt dẫn từ vị trí chèn dự kiến tới bản ghi 32222 trong khối tràn. Đường tìm kiếm dùng nét liền để phân biệt với đường chèn.

#### Xác định rõ phạm vi tìm nhị phân

Đây là một điểm kỹ thuật cần làm rõ trong storyboard.

Nếu sinh viên nhìn thấy bốn khối chính và một khối tràn cuối tệp rồi coi cả năm khối là dãy tìm nhị phân, khối giữa đầu tiên sẽ là khối 3.

Tôi đã chạy lại Thuật toán 12.6 với phương án này. Đường tìm mã 32222 sẽ lần lượt đọc khối 3, khối 1 rồi khối 2. Thuật toán vẫn báo sai, nhưng đường tìm khác với trường hợp chỉ xét bốn khối chính.

Để hình dễ hiểu nhất, nên chọn một phạm vi rõ ràng.

**Hình đề xuất cho `lec12-s02-07`**

- Bốn khối chính nằm trong một ngoặc chung có nhãn “4 khối đang xét”.
- Khối tràn ở bên phải, cách một khoảng trắng, nằm ngoài ngoặc.
- Một mũi tên tìm kiếm đi thẳng tới khối 2.
- Khung phóng khối 2 chứa đủ ba mã.
- Đường chèn nét đứt dẫn mã 32222 tới khối tràn.
- Đường tìm kết thúc ở khối 2 với nhãn “không có”.
- Mã 32222 trong khối tràn được khoanh, kèm nhãn “vẫn tồn tại”.

Khi đó giảng viên có thể đặt hai câu hỏi liên tiếp.

> Trước khi chèn, kiểm tra khối 2 đã đủ để kết luận chưa?

> Sau khi chèn, vì sao kết luận ấy sai?

Sinh viên sẽ thấy chính xác giả thiết nào của thuật toán bị phá vỡ. Phản ví dụ cũng trở thành một cách giải thích tính đúng của thuật toán trên tệp được sắp xếp hoàn chỉnh.

### 4.4. `lec12-s02-06` — Để sinh viên nhìn thấy nguồn gốc của logarithm

Dãy số của bản sửa là một lựa chọn tốt.

\[
\underbrace{400}_{1}
\to\underbrace{200}_{2}
\to\underbrace{100}_{3}
\to\underbrace{50}_{4}
\to\underbrace{25}_{5}
\to\underbrace{12}_{6}
\to\underbrace{6}_{7}
\to\underbrace{3}_{8}
\to\underbrace{1}_{9}
\]

Việc đánh số vòng đã giải quyết phần lớn nguy cơ nhầm tám mũi tên với tám lần đọc.

Tuy nhiên, thứ tự hiện tại khiến sinh viên gặp công thức logarithm trước khi nhìn thấy quá trình sinh ra công thức ấy.

**Đề xuất đổi thứ tự đọc trên `lec12-s02-06`**

1. Giả thiết và trường hợp xấu nhất.
2. Dãy số khối còn xét.
3. Bảng chi phí tổng quát.
4. Hai hàng kết quả so sánh.

Trên dãy số, chỉ cần thêm hai chi tiết trực quan.

- Làm nổi bước từ 25 xuống 12. Khối giữa được đọc và loại khỏi 25 khối, hai phía còn lại mỗi phía có 12 khối.
- Khoanh số 1 ở cuối, kèm nhãn “vẫn phải đọc”.

Nếu còn diện tích, dùng ngoặc dưới công thức để phân biệt hai thành phần.

\[
\underbrace{\lfloor\log_2 b_r\rfloor}_{\text{số lần thu hẹp tối đa}}
+
\underbrace{1}_{\text{đọc khối cuối}}
\]

Với kiến thức tìm nhị phân đã học, sinh viên không cần thêm một chứng minh dài. Điều cần nhìn thấy là mỗi vòng giữ nhiều nhất một nửa số khối và khi còn một khối thì vẫn còn việc phải làm.

Đáng chú ý là câu giải thích mỗi vòng giữ nhiều nhất một nửa từng được ghi nhận trong `nhan-xet-truoc.md`, nhưng không còn xuất hiện rõ trong “Mặt trang” hiện tại. Nên khôi phục ý này bằng nhãn ngắn hoặc bằng chính cách tổ chức dãy số.

### 4.5. `lec12-s02-03`, `lec12-s02-05`, `lec12-s02-06` — Khai thác trực tiếp quan hệ một lần định vị bằng 40 lần truyền

Đây là cơ hội cải thiện trực giác có giá trị nhất còn lại trong phần tính toán.

Trang `lec12-s02-03` có một tiêu đề rất dễ nhớ.

> Một lần định vị tốn bằng 40 lần truyền.

Nhưng sau đó, hai ví dụ chủ yếu được giải thích bằng mili giây. Sinh viên chưa được mời sử dụng chính quan hệ 40 lần ấy để dự đoán kết quả.

Có thể cho sinh viên so sánh hoàn toàn bằng số lần truyền tương đương.

**Bốn khối — `lec12-s02-05`**

- Tìm nhị phân bớt một lần truyền.
- Tìm nhị phân thêm hai lần định vị.
- Hai lần định vị tương đương 80 lần truyền.

Em tiết kiệm được một lần truyền nhưng phải trả thêm một khoản tương đương 80 lần truyền. Quét thắng là điều rất dễ hình dung.

**400 khối — `lec12-s02-06`**

- Tìm nhị phân bớt 391 lần truyền.
- Tìm nhị phân thêm tám lần định vị.
- Tám lần định vị tương đương 320 lần truyền.

Lần này, 391 lớn hơn 320. Phần tiết kiệm còn lại tương đương 71 lần truyền, tức 7,1 ms.

Hai so sánh này giải thích sự đảo chiều bằng đúng một đơn vị trực quan đã giới thiệu ở đầu mạch.

#### Hình dung bố cục đề xuất

Nếu sử dụng trong lời giảng, có thể chỉ trực tiếp vào các số hạng trên trang và hỏi.

> Muốn bù được tám lần định vị, phải tiết kiệm ít nhất bao nhiêu lần truyền?

Sinh viên có thể trả lời 320 để hòa vốn và hơn 320 để có lợi.

Nếu muốn biểu diễn trên trang, có thể thay hai hiệu số cuối dòng bằng hai so sánh ngắn, đặt cùng vị trí.

- Bốn khối — \(1<2\cdot40\).
- 400 khối — \(391>8\cdot40\).

Tuy nhiên, vì `lec12-s02-06` đã có mật độ rất cao, tôi ưu tiên giữ các phép tính mili giây hiện tại trên mặt trang và sử dụng cách quy đổi này khi giảng.

### 4.6. `lec12-s02-06` — Gắn nhãn kết quả và thống nhất chiều tính chênh lệch

Bản sửa đã đóng khung số nhỏ hơn. Đây là cải tiến tốt, nhưng sinh viên vẫn phải nhớ số đứng trước là quét và số đứng sau là tìm nhị phân.

Ngoài ra, hai dòng hiện được viết như sau.

\[
8-0{,}1=7{,}9
\]

\[
39{,}1-32=7{,}1
\]

Cả hai phép tính đều đúng, nhưng ý nghĩa của số đứng trước đã đổi.

- Dòng thứ nhất lấy chi phí tăng thêm trừ khoản tiết kiệm.
- Dòng thứ hai lấy khoản tiết kiệm trừ chi phí tăng thêm.

Sinh viên dễ bỏ lỡ chính sự đảo chiều cần quan sát.

**Đề xuất bố cục kết quả**

Đặt ba nhãn cố định phía trên các cột số — “Quét”, “Nhị phân”, “Chênh lệch”.

Quy định chênh lệch là thời gian tìm nhị phân trừ thời gian quét.

\[
\begin{aligned}
4\text{ khối}\quad
&\boxed{4{,}4}\qquad12{,}3
\qquad8-0{,}1=+7{,}9\\
400\text{ khối}\quad
&44\qquad\boxed{36{,}9}
\qquad32-39{,}1=-7{,}1
\end{aligned}
\]

Đơn vị ms chỉ cần ghi một lần ở đầu phần kết quả.

Nếu tác giả muốn tránh thêm quy ước về dấu, có thể giữ hai hiệu dương hiện tại và ghi trực tiếp kết luận “Quét hơn 7,9 ms” và “Nhị phân hơn 7,1 ms”.

Trong hai phương án, tôi nghiêng về cách có dấu vì hai hàng được đối chiếu bằng cùng một phép toán và sự đảo chiều thể hiện ngay trong kết quả.

### 4.7. `lec12-s02-07`, `lec12-s03-00` — Khép lại tình huống truy vấn và mở sang chỉ mục

Bản sửa đã bổ sung đúng hai chi tiết quan trọng là “tối đa” và mốc 1 000 ms.

Tuy nhiên, câu dẫn hiện tại

> Trên `takes`, 100 lần tìm nhị phân, tối đa:

vẫn thiếu thông tin “mỗi giây” nếu sinh viên chỉ nhìn riêng mạch 2.

Có thể thay bằng

> **100 truy vấn mỗi giây.** Thời gian đĩa tối đa trên `takes`

\[
100\cdot36{,}9=3\,690\text{ ms}>1\,000\text{ ms}.
\]

Khi giảng, cần phân biệt hai kết luận.

- Trong trường hợp xấu nhất, một đĩa phục vụ tuần tự chưa bảo đảm đáp ứng tải này.
- Phép tính trên chưa chứng minh rằng mọi nhóm 100 truy vấn thực tế đều mất 3 690 ms.

Điều quan trọng tiếp theo là giúp sinh viên tự đặt ra câu hỏi dẫn sang mạch 3.

Tại `lec12-s03-00`, có thể sử dụng dòng dẫn

> Có thể lưu riêng thông tin cho biết cần đọc khối nào không?

Câu này xuất phát trực tiếp từ chín lần đọc vừa tính ở `lec12-s02-06`. Nó cũng chuẩn bị cho hình chỉ mục thưa và các mốc khóa đầu khối ở `lec12-s03-01`.

Không cần thêm biểu đồ thời gian cho 100 truy vấn ở đây, vì `lec12-s06-03b` đã đảm nhiệm phần tổng hợp đó.

---

## 5. Một số chi tiết cần chú ý khi dựng

### `lec12-s02-03` — Đặt đơn giá ngay cạnh thao tác

Có thể thay chú giải hiện tại bằng hai nhãn ngắn.

- Truyền khối — \(t_T=0{,}1\) ms.
- Định vị — \(t_S=4\) ms.

Giữ màu cam cho truyền và xanh cho định vị theo quy ước toàn bài.

Cần bảo đảm sinh viên phân biệt 4 ms của riêng thao tác định vị với 4,1 ms của một lượt đọc độc lập. Tiêu đề “40 lần truyền” hiện tại là chính xác.

### `lec12-s02-04` — Giữ dấu ngắt giữa các lần đọc nhị phân

Nhãn “so sánh” hiện được đặt có điều kiện theo số phần tử có nhãn trong SVG.

Nếu vượt giới hạn, nên ưu tiên giữ hình dạng của hai đường đọc.

- Đường quét có một mũi tên định vị và một nét liên tục qua bốn khối.
- Đường tìm nhị phân có ba mũi tên riêng, giữa chúng có khoảng ngắt.
- Số vòng đặt ngay trên từng mũi tên.

Có thể gộp “bảng giảng viên, 4 khối” với nhãn mô tả thứ tự để dành chỗ. Sự liên tục hay gián đoạn của đường đọc là thông tin cần thiết cho câu hỏi dự đoán.

### `lec12-s02-05` — Giữ hình dạng khối nhất quán qua các trang

Các ô biểu diễn khối 1, 2, 3, 4 trong bảng vết nên có cùng thứ tự, hình dạng và cách đánh số với hình ở `lec12-s02-04`.

Dùng độ mờ, viền đậm và nét gạch để biểu diễn trạng thái tìm kiếm. Màu cam và xanh tiếp tục dành riêng cho thành phần chi phí.

Sinh viên khi chuyển trang sẽ nhận ra ngay rằng mình đang quan sát lại đúng bốn khối vừa dùng để dự đoán.

### `lec12-s02-06` — Kiểm tra mật độ thực tế ở 1280 × 720

Trang này đã đạt 40/40 từ theo số đếm của storyboard, đồng thời còn có bảng bốn cột, công thức logarithm, hai dòng thay số dài và dãy chín trạng thái.

Số từ không phản ánh đầy đủ khối lượng thông tin toán học mà sinh viên phải xử lý.

Nếu khi dựng thiếu chỗ, tôi đề xuất giữ theo thứ tự ưu tiên sau.

1. Dãy trạng thái có số vòng.
2. Bảng chi phí với cận trên.
3. Hai cặp kết quả có nhãn phương pháp.
4. Phép phân tích chênh lệch trên 400 khối.

Có thể lược phép tính \(8-0{,}1=7{,}9\) ở `lec12-s02-06` nếu cần, vì phép tính này đã xuất hiện đầy đủ ngay tại `lec12-s02-05`.

Không nên giảm cỡ chữ của toàn bảng để giữ tất cả các phép tính lặp lại.

### `lec12-s02-07` — Cho bốn tên minh họa một quyết định sai cụ thể

Bốn tên Mozart, Einstein, Katz, Crick đã đủ để thấy thứ tự tên không tăng dần. Có thể khai thác thêm một tình huống rất ngắn khi giảng.

> Tìm Crick. Nếu so với Einstein ở khối 2 rồi giữ phía trái thì điều gì xảy ra?

Crick đứng trước Einstein theo bảng chữ cái, nhưng bản ghi Crick thực sự nằm ở khối 4.

Chỉ cần chỉ vào hai tên trong hình, sinh viên sẽ thấy ngay hậu quả của việc áp dụng tìm nhị phân theo một thuộc tính chưa được sắp xếp. Cách này làm cho giới hạn thứ nhất có sức thuyết phục tương đương phản ví dụ khối tràn.

---

## 6. Thứ tự ưu tiên cho vòng sửa tiếp theo

### Ưu tiên 1 — Để sinh viên tự chạy và giải thích thuật toán

- `lec12-s02-05` — Biểu diễn quyết định giữ hoặc loại ngay sau mỗi phép so sánh.
- `lec12-s02-05`, `lec12-s02-07` — Bổ sung quy tắc so với hai đầu khoảng khóa và trường hợp nằm trong khoảng nhưng vắng mặt.
- `lec12-s02-07` — Xác định rõ bốn khối chính và vị trí của khối tràn ngoài phạm vi tìm.
- `lec12-s02-04`, `lec12-s02-06` — Nêu tính duy nhất của khóa và điều kiện dừng sớm.

### Ưu tiên 2 — Để sinh viên tự suy ra công thức và giải thích kết quả đảo chiều

- `lec12-s02-06` — Đặt dãy số trước bảng tổng quát, làm rõ tám lần thu hẹp và lần đọc cuối.
- `lec12-s02-06` — Gắn nhãn phương pháp, thống nhất chiều tính chênh lệch và ghi rõ tra khóa chính trên `takes`.
- `lec12-s02-03`, `lec12-s02-05`, `lec12-s02-06` — Sử dụng lại quan hệ một lần định vị bằng 40 lần truyền để giải thích hai kết quả.

### Ưu tiên 3 — Hoàn thiện câu chuyện của mạch

- `lec12-s02-07` — Nhắc lại yêu cầu 100 truy vấn mỗi giây.
- `lec12-s02-07`, `lec12-s03-00` — Đặt câu hỏi về việc lưu thông tin chỉ ra khối cần đọc.
- `lec12-s02-06` — Kiểm tra mật độ thực tế khi dựng.

**Không đề xuất tăng số trang.** Nếu chỉ chọn ba thay đổi trước khi dựng, tôi sẽ chọn quy tắc khoảng khóa ở `lec12-s02-05`, cách giải thích logarithm ở `lec12-s02-06` và phạm vi tìm kiếm trong hình khối tràn ở `lec12-s02-07`.

## 7. Chấm điểm storyboard sau chỉnh sửa

So với lần nhận xét trước, bản này đã giải quyết được phần lớn khó khăn liên quan đến mô hình chi phí. Mạch dự đoán, kiểm chứng, tổng quát hóa và phản ví dụ đã khá hoàn chỉnh. Điểm trực quan hóa đánh giá thiết kế dự kiến, chưa xác nhận được độ dễ đọc thực tế của SVG và bảng khi trình chiếu.

Ba tiêu chí liên quan trực tiếp đến phần kể lại vẫn dưới 9 vì sinh viên chưa tự giải thích đầy đủ quy tắc tìm kiếm trên khối, phạm vi áp dụng cho khóa chính, nguồn gốc tổng quát của cận logarithm và động cơ chuyển sang chỉ mục.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

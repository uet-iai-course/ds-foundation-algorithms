# Nhận xét của Codex: storyboard toàn bài "toàn bài", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 12, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

## 1. Kể lại như sinh viên

*Giới hạn của lần đọc này:* `storyboard-chung.md` kết thúc ở phần giới thiệu mục 6 “Từng trang”, chưa có nội dung “Mặt trang” của từng trang. Vì vậy, tôi chỉ sử dụng những gì có thể nhìn thấy theo mô tả hình ở mục 5 và các công thức, nhãn, dòng thay số được xác định sẽ hiển thị ở mục 4. Tôi không dùng bảng mạch, ghi chú diễn giả hay `ghi-chu.md` để bổ sung những bước còn thiếu trong phần kể lại dưới đây.

Mã trang được viết theo storyboard, chẳng hạn `s03-06` tương ứng với `lec12-s03-06`.

### 1.1. Ý đồ của bài

Em hiểu rằng tìm dữ liệu trên đĩa có thể rất chậm vì mỗi lần chuyển sang một vị trí mới đều tốn thời gian. Bài này đi từ việc so sánh các cách đọc dữ liệu tới việc tổ chức dữ liệu bằng cây, bảng băm, bitmap và danh sách đảo để tìm nhanh hơn. Tuy nhiên, vì sao hệ thống cần đạt một tốc độ cụ thể và cuối cùng phương án nào đáp ứng được yêu cầu đó thì **không rút ra được từ trang chiếu** (`s01-05`, `s06-03`).

### 1.2. Các phương pháp và thuật toán

#### Quét tuyến tính — `s02-03`–`s02-06`

**Ý tưởng.** Đưa đầu đọc tới đầu tệp một lần rồi đọc lần lượt các khối liền nhau.

Em bắt đầu ở khối thứ nhất, đọc các bản ghi, tiếp tục sang khối thứ hai, thứ ba và thứ tư. Cách này có thể tìm được bản ghi vì em đi qua toàn bộ tệp. Nó tận dụng việc đọc tiếp một khối rẻ hơn nhiều so với chuyển sang một vị trí mới.

Em chưa biết khi nào được phép dừng ngay sau khi tìm thấy một bản ghi, khi nào phải tiếp tục tìm. Điều này **không rút ra được từ trang chiếu** (`s02-04`, `s02-05`).

#### Tìm nhị phân trên khối — `s02-04`–`s02-06`

**Ý tưởng.** Đọc khối giữa để thu hẹp vùng cần tìm, qua đó giảm số khối phải đọc.

Em thấy đường tìm đi qua khối 2, 3 rồi 4. Mỗi lần đọc một khối mới lại phải trả chi phí định vị. Vì thế, dù đọc ba khối thay vì bốn, cách này vẫn có thể chậm hơn quét.

Em chưa tự giải thích được vì sao sau khối 2 phải chọn khối 3, dựa vào đâu để loại những khối còn lại, hoặc khi nào có thể kết luận bản ghi không tồn tại. Các điều kiện để cách tìm này đúng cũng **không rút ra được từ trang chiếu** (`s02-04`–`s02-06`).

#### Chỉ mục dày, chỉ mục thưa và chỉ mục nhiều mức — `s03-01`

**Ý tưởng.** Dùng một cấu trúc nhỏ hơn để chỉ đường tới dữ liệu, rồi tiếp tục lập chỉ mục cho chính cấu trúc đó.

Em bắt đầu từ tầng chỉ có một khối, đi xuống tầng có 100 khối, rồi tầng có 10 000 khối, cuối cùng tới dữ liệu gồm một triệu bản ghi. Mỗi tầng chỉ cần đọc một khối. So với tìm nhị phân, em có sẵn đường dẫn tới vùng cần đọc.

Tuy nhiên, em chưa biết trong mỗi khối có thông tin gì để chọn đường xuống. Sự khác nhau giữa chỉ mục dày và thưa, cách lập chúng và khi nào chỉ mục thưa tìm sai đều **không rút ra được từ trang chiếu** (`s03-01`).

#### Tìm một khóa trên B+-Tree — `s03-02`–`s03-07`

**Ý tưởng.** Dùng các khóa ở nút trong để dẫn đường tới lá chứa khóa cần tìm.

Em thấy cây có ba mức. Em đi từ gốc xuống một nút trong, rồi xuống lá. Đến lá, em cần đọc thêm khối chứa bản ghi. Ví dụ tìm Katz cần bốn lần đọc.

Em hiểu cây giúp tránh đọc toàn bộ tệp. Nhưng quy tắc chọn nhánh khi khóa nằm giữa hai khóa phân cách hoặc bằng đúng một khóa phân cách, và vì sao có thể bỏ qua mọi nhánh khác, thì **không rút ra được từ trang chiếu** (`s03-03`, `s03-06`, `s03-07`).

#### Tìm một khoảng trên B+-Tree — `s03-06`, `s03-08`

**Ý tưởng.** Tìm điểm bắt đầu một lần, sau đó đi ngang qua các lá đã sắp thứ tự.

Em tìm tới lá chứa Einstein và El Said, bắt đầu lấy từ El Said, sang lá kế lấy Gold, Katz, Kim, rồi sang lá tiếp theo và dừng khi gặp Mozart.

Cách này trả được cả khoảng vì các tên được xếp theo thứ tự và các lá nối với nhau. Khác với tìm một khóa, em có thể tiếp tục đi ngang mà không cần quay về gốc.

Em chưa biết sau khi lấy được bốn tên thì phải đọc thêm bao nhiêu khối để lấy đủ bốn bản ghi. Điều này **không rút ra được từ trang chiếu** (`s03-08`).

#### Chèn và tách nút trên B+-Tree — `s03-09`–`s03-13`

**Ý tưởng.** Khi một nút hết chỗ, chia nó thành hai nút và cập nhật đường dẫn ở cha.

Em tìm lá cần chèn. Với Adams, lá cũ có ba tên. Sau khi thêm Adams, em chia thành hai lá, mỗi lá hai tên. Em chép Califieri lên cha để chỉ chỗ bắt đầu của lá mới.

Khi chèn Lamport, em thấy Kim được chép lên, còn Gold được chuyển lên gốc. Như vậy, việc sửa cây có thể lan lên nhiều mức. Cây vẫn có các lá ở cùng độ sâu.

Em chưa tự làm được bước chọn Gold thay vì Kim để đưa lên gốc, chưa hiểu vì sao có lúc chép, có lúc chuyển, và trường hợp nào phải tạo gốc mới. Những quy tắc này **không rút ra được từ trang chiếu** (`s03-10`–`s03-13`).

Ở `s07-02`, `s07-03`, em có thể kiểm tra hình cây cuối cùng, nhưng chưa thể tự dựng lại toàn bộ quá trình chèn chỉ từ hai hình.

#### Băm tĩnh — `s04-01`

**Ý tưởng.** Tính trực tiếp địa chỉ thùng từ khóa cần tìm.

Em cộng các chữ số của mã 98345, được 29, chia cho 8 lấy dư 5. Em đọc thùng 5, chưa thấy mã cần tìm nên đọc tiếp thùng tràn và tìm thấy nó.

Cách này bỏ qua việc đi qua nhiều mức như trên cây. Nhưng các mã khác nhau có thể rơi vào cùng một thùng, khiến em phải đọc thêm khối dù vẫn còn thùng trống.

Em chưa biết chính xác cách chèn khi thùng đầy, hoặc vì sao cách tổ chức này gặp khó khăn khi tìm một khoảng. Điều đó **không rút ra được từ trang chiếu** (`s04-01`, `s04-03`).

#### Băm mở rộng — `s04-03`–`s04-09`

**Ý tưởng.** Dùng các bit đầu của giá trị băm để chọn thùng và chia nhỏ thùng bị đầy khi cần.

Em lấy một số bit đầu, tìm mục tương ứng trong bảng địa chỉ rồi tới thùng. Nếu còn chỗ thì chèn. Nếu đầy, em kiểm tra có cần nhân đôi bảng không, tách thùng rồi thử lại.

Khi chèn Katz, em thấy thùng chung của Srinivasan và El Said chia thành hai thùng. El Said ở một bên, Srinivasan và Katz ở bên kia. Bảng vẫn có tám mục. So với băm tĩnh, cấu trúc này có thể thay đổi khi dữ liệu tăng.

Em chưa biết tại sao có lần phải nhân đôi bảng, có lần chỉ tách thùng, bit nào quyết định bản ghi chuyển đi, và “kiểm luật dừng” thực sự kiểm điều gì. Những điểm này **không rút ra được từ trang chiếu** (`s04-04`–`s04-07`).

#### Bitmap Index và phép AND, OR, NOT — `s05-01`–`s05-05`

**Ý tưởng.** Biểu diễn điều kiện bằng các bit để xử lý nhiều bản ghi cùng lúc.

Em hiểu một phép toán trên từ máy có thể xử lý nhiều bản ghi. Tuy nhiên, storyboard chung chưa cho thấy nội dung cụ thể của các bảng bit dự kiến.

Mỗi cột ứng với cái gì, cách lập hàng bit, cách ghép hai điều kiện, vì sao phải kiểm tra bản ghi bị xóa khi phủ định, và cách biến kết quả thành danh sách người thỏa điều kiện đều **không rút ra được từ trang chiếu** (`s05-01`–`s05-05`).

Đây là phương pháp em khó kể lại nhất.

#### Chỉ mục đảo và trộn hai danh sách — `s05-06`–`s05-08`

**Ý tưởng.** Lưu danh sách tài liệu chứa từng từ rồi đi song song qua hai danh sách để tìm tài liệu chung.

Với `data` và `clean`, em đặt hai con trỏ ở đầu hai danh sách. Cả hai đều chỉ vào 1 nên em xuất 1 và tiến cả hai. Tiếp theo em gặp 2 và 3. Em bỏ qua 2, danh sách thứ nhất hết nên dừng. Kết quả là tài liệu 1.

Em có thể hình dung rằng nếu danh sách thứ hai đã tới 3 thì không cần tìm 2 ở phần sau nữa, với điều kiện danh sách được xếp tăng.

Cách tạo danh sách từ tài liệu, cách xử lý phép hợp, phép hiệu và phần còn lại khi một danh sách hết trước **không rút ra được từ trang chiếu** (`s05-06`–`s05-08`). Em cũng chưa biết khi nào nên chuyển từ bitmap sang danh sách.

#### Ít nhất k trong q từ khóa — `s05-09`, `s07-09`

**Ý tưởng.** Gom những lần xuất hiện của cùng một mã tài liệu để đếm xem tài liệu chứa bao nhiêu từ khóa.

Em thấy ba phần tử trong đống. Hai phần tử có mã 1 được lấy ra, đếm được hai lần nên xuất 1.

Sau đó phải lấy phần tử nào để bổ sung vào đống, tại sao chỉ cần giữ một phần tử của mỗi danh sách, và làm thế nào để biết đã đếm đủ một mã tài liệu thì **không rút ra được từ trang chiếu** (`s07-09`).

#### Chọn cấu trúc — `s06-01`–`s06-03`

Em thấy quét tốn 44 ms, cây đọc năm khối, băm đọc một thùng, bitmap thích hợp khi ít giá trị và danh sách đảo cần được lưu liền nhau.

Nhưng nếu được giao một truy vấn mới, em chưa có quy trình để quyết định nên chọn phương án nào, nhất là khi băm đọc ít khối hơn cây. Điều này **không rút ra được từ trang chiếu** (`s06-03`).

### 1.3. Em hiểu các công thức chính như thế nào?

Phần này sử dụng đúng các công thức và chú giải dự kiến hiển thị trong mục 4 của storyboard chung. Những chỗ thiếu thông tin được giữ nguyên.

#### Chi phí I/O — `s02-03`

\[
b\,t_T+S\,t_S
\]

- \(b\) đếm số khối truyền, \(t_T\) là thời gian truyền một khối. Nhân hai số được tổng thời gian truyền.
- \(S\) đếm số lần định vị, \(t_S\) là thời gian mỗi lần. Nhân hai số được tổng thời gian định vị.
- Cộng lại để biết thời gian đọc dữ liệu.

Cùng đọc 400 khối, phần truyền luôn tốn 40 ms. Phần định vị có thể là 4 ms hoặc 1 600 ms. Vì vậy hai cách đọc tốn 44 ms và 1 640 ms.

Đây là công thức em dễ tự giải thích nhất.

#### Quét và tìm nhị phân — `s02-05`, `s02-06`

\[
t_S+b_r t_T
\]

Quét cần định vị một lần rồi truyền tất cả các khối của tệp.

\[
(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Phần đầu cho biết số lượt đọc khối giữa trong trường hợp xấu nhất. Mỗi lượt phải định vị rồi truyền một khối. Nhân hai phần để ra thời gian.

Với bốn khối, quét tốn 4,4 ms, tìm nhị phân tốn 12,3 ms. Với 400 khối, hai số lần lượt là 44 ms và 36,9 ms.

Vì sao số vòng phải làm tròn xuống rồi cộng một **không rút ra được từ trang chiếu** (`s02-06`).

#### Cận chiều cao B+-Tree — `s03-04`, `s03-05`

\[
h_i\leq\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

Em hiểu \(N\) là số khóa ở các lá. Số con tối thiểu của một nút trong cho biết mỗi tầng có thể mở rộng nhanh đến mức nào. Logarit dùng để ước lượng cần bao nhiêu tầng để chứa các khóa.

Với cây bậc 4 và 12 khóa, công thức cho cận trên là 4 mức, cây thực tế có 3 mức.

Vì sao gốc có thể là ngoại lệ, độ đầy của lá tham gia thế nào và điều kiện nào khiến cận này đúng **không rút ra được từ trang chiếu** (`s03-04`, `s03-05`).

#### Chi phí tìm một khóa — `s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Chiều cao cây cho biết số nút phải đọc từ gốc tới lá. Cộng một vì còn cần đọc khối bản ghi. Mỗi lần đọc gồm định vị và truyền.

Tìm Katz trên cây ba mức cần bốn lần đọc, tổng cộng 16,4 ms.

Công thức thay đổi thế nào nếu một số nút đã ở bộ nhớ **không rút ra được từ trang chiếu** (`s03-07`, `s06-03`).

#### Số nút khi tìm một khoảng — `s03-08`

\[
h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\]

Em hiểu phần đầu là số nút để tới lá đầu tiên. Phần sau ước lượng số lá phải đọc thêm, dựa vào số kết quả và số khóa tối thiểu trên một lá.

Tìm từ El Said đến Kim có bốn kết quả, đọc năm nút, trong khi công thức cho phép nhiều nhất sáu nút.

Vì sao phần cuối cộng thêm một, vì sao chỉ tính các lá giữa và số nút này khác số khối bản ghi phải đọc thế nào **không rút ra được từ trang chiếu** (`s03-08`).

#### Chi phí băm tĩnh — `s04-01`

\[
(1+c)(t_S+t_T)
\]

Em đọc một thùng chính và có thể đọc thêm \(c\) thùng tràn. Mỗi thùng cần định vị và truyền một khối. Trường hợp tìm 98345 phải đọc hai khối.

Từ ví dụ này em hiểu vì sao băm không phải lúc nào cũng chỉ tốn một lần đọc.

#### Số mục trỏ tới một thùng — `s04-04`

\[
2^{g-g_j}
\]

Em hiểu \(g\) là độ sâu của bảng địa chỉ, \(g_j\) là độ sâu riêng của thùng đang xét. Hai độ sâu chênh nhau càng nhiều thì càng có nhiều mục cùng trỏ tới thùng đó.

Ví dụ, khi độ sâu toàn cục là 2 và độ sâu của thùng Mozart là 1, có hai mục cùng trỏ tới nó.

Tại sao số mục lại là lũy thừa của hai và cụ thể chúng là những chuỗi bit nào **không rút ra được từ trang chiếu** (`s04-04`).

#### Chi phí phép toán bitmap — `s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em chia số bản ghi cho số bit xử lý được trong một từ máy. Phần chưa đủ một từ vẫn cần xử lý nên phải làm tròn lên.

Với 12 bản ghi và từ máy 32 bit chỉ cần một phép AND. Với 10 000 bản ghi cần 313 phép.

Vì sao một bit biểu diễn được một bản ghi, phép phủ định cần thêm những thao tác nào và kết quả này liên hệ với số lần đọc đĩa thế nào **không rút ra được từ trang chiếu** (`s05-01`–`s05-05`).

#### Chi phí trộn danh sách đảo — `s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Em định vị tới đầu mỗi danh sách một lần, sau đó đọc lần lượt tất cả các khối của hai danh sách. Với mỗi danh sách một khối, tổng thời gian là 8,2 ms.

\[
|L_1|+|L_2|
\]

Em cộng số phần tử của hai danh sách để có giới hạn số phép so sánh. Ví dụ hai danh sách đều có hai phần tử nhưng thực tế chỉ so sánh hai lần.

Vì sao có thể dùng tổng độ dài làm cận và trường hợp nào thời gian đọc trên không còn đúng **không rút ra được từ trang chiếu** (`s05-08`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu ghi chú

**Thứ tự bảy mạch hiện tại hợp lý và nên giữ.** Điểm cần sửa lớn nhất là làm cho sinh viên thấy từng cấu trúc mới xuất hiện để giải quyết khó khăn cụ thể nào của cấu trúc trước.

Ghi chú bài giảng đã có phần lớn những ví dụ cần thiết cho việc này. Khi rút gọn sang storyboard, nhiều ví dụ được giữ lại dưới dạng kết quả, trong khi những bước giúp người học phát hiện ra ý tưởng lại chuyển xuống ghi chú diễn giả hoặc không còn trong kế hoạch hình.

Ba vấn đề đáng ưu tiên nhất gồm:

1. **Câu hỏi trung tâm chưa có một thước đo xuyên suốt** (`s01-05`, `s02-06`, `s03-07`, `s04-01`, `s06-03`). Sinh viên nhìn thấy nhiều con số nhưng khó biết khi nào bài toán đã được giải quyết.
2. **Một số hình cho thấy trạng thái trước và sau, còn thiếu quyết định ở giữa** (`s03-10`–`s03-12`, `s04-04`–`s04-08`, `s07-09`). Sinh viên có thể nhận ra đáp án mà chưa tự thực hiện được thuật toán.
3. **Mạch 5 chuyển sang một loại bài toán mới nhưng thiếu lý do đổi biểu diễn dữ liệu** (`s05-00`, `s05-05`, `s05-06`). Đây cũng là mạch có ít hình nhất trong bốn mạch kiến thức chính, dù dành tới 27 phút.

## 3. Câu hỏi trung tâm và mạch truyện toàn bài

### 3.1. Đặt ra một mục tiêu có thể kiểm tra được — `s01-05`

Ghi chú đưa ra một tình huống rất tốt. Hệ đăng ký có 400 khối dữ liệu, phải xử lý 100 truy vấn mỗi giây, mỗi lượt quét mất 44 ms.

Nên biến tình huống này thành câu hỏi mà sinh viên có thể giữ trong đầu suốt bài.

> **Một đĩa phải phục vụ 100 lượt tìm kiếm mỗi giây. Mỗi lượt chỉ có 10 ms thời gian đĩa. Làm thế nào để tìm đúng bản ghi mà vẫn kịp?**

Ngay bên dưới đặt câu hỏi mở rộng.

> Nếu cần tìm cả một khoảng, phối hợp nhiều điều kiện hoặc tìm theo từ khóa, ta phải tổ chức dữ liệu khác đi thế nào?

Cách đặt này giúp phân biệt hai mục tiêu của bài. Mục tiêu đầu tiên tạo động lực định lượng cho việc học cây và băm. Mục tiêu thứ hai mở rộng bài toán sang những kiểu truy vấn mà một cấu trúc duy nhất khó phục vụ tốt.

**Hình đề xuất cho `s01-05`.** Vẽ một thanh thời gian dài 1 000 ms, chia thành 100 ô, mỗi ô 10 ms. Bên dưới là một lượt quét dài 44 ms, chiếm hơn bốn ô. Đặt nhãn “100 lượt quét cần 4 400 ms”. Sinh viên sẽ nhìn thấy ngay nguyên nhân quá tải.

Cần ghi rõ đây là ngân sách thời gian đĩa trong mô hình một đĩa phục vụ tuần tự và bỏ qua thời gian CPU.

### 3.2. Giữ một phép đo xuyên suốt — `s02-06`, `s03-07`, `s04-01`, `s06-03`

Mỗi khi có một phương pháp mới, nên cập nhật cùng một hình so sánh cho bảng `takes`.

- Quét toàn bộ tệp mất 44 ms.
- Tìm nhị phân mất tối đa 36,9 ms.
- B+-Tree cao bốn mức, bộ đệm rỗng, mất 20,5 ms.
- B+-Tree giữ ba mức trên trong bộ nhớ mất 8,2 ms.
- Băm không tràn, tra được thùng trực tiếp, mất 4,1 ms.

**Hình đề xuất.** Năm thanh ngang dùng chung trục thời gian, có đường dọc nét đứt tại 10 ms. Mỗi thanh ghi thêm số lần định vị và điều kiện áp dụng. Chỉ đưa các thanh đã học vào từng trang, đến tổng kết mới có đủ năm thanh.

Các giá trị đều có cơ sở trong `ghi-chu.md`, Ví dụ 12.5, 12.12, 12.16 và Tình huống 12.1.

Điểm quan trọng là sinh viên sẽ tự phát hiện hai điều.

- Một phương pháp nhanh hơn quét vẫn có thể chưa đáp ứng yêu cầu.
- Cùng một cây, việc giữ các nút trên trong bộ nhớ có thể thay đổi kết luận.

Hiện tại, `s03-07` dùng Katz với 16,4 ms, trong khi liên kết sang mạch 4 dùng `takes` với 20,5 ms. Nếu không đánh dấu rõ hai bộ dữ liệu, sinh viên dễ tưởng chi phí của cây thay đổi tùy tiện.

### 3.3. Giữ hai vai trò riêng cho hai ví dụ xuyên suốt

- **Bảng giảng viên** ở `s02-04`, `s03-03`, `s04-01`, `s05-01` dùng để sinh viên chạy tay và hiểu cơ chế.
- **Bảng đăng ký học `takes`** ở `s01-05`, `s02-06`, `s03-07`, `s04-01`, `s06-03` dùng để đánh giá chi phí và ra quyết định.

Nên đặt nhãn nhỏ nhất quán “Chạy tay · 12 bản ghi” và “Đánh giá · 400 khối” khi chuyển ví dụ. Ba tài liệu ở `s05-06` là một ví dụ riêng, cần được giới thiệu khi đổi từ bản ghi sang tài liệu.

---

## 4. Nhận xét từng mạch, câu hỏi và đầu ra

### Mạch 1 — Mở đầu

**Trang `s01-01`–`s01-05`**

Câu hỏi trung tâm được đặt ở trang thứ năm. Với sinh viên lần đầu học, bốn trang đầu có nguy cơ trở thành phần tiếp nhận ký hiệu trước khi biết mình cần các ký hiệu đó để làm gì.

`s01-02` dự kiến giới thiệu cả hàm băm và số thùng, trong khi chúng chưa cần thiết cho bài toán đầu tiên.

**Đề xuất**

Đưa tình huống quá tải lên ngay sau bìa, hoặc ít nhất đặt hình thanh thời gian trên trang nhắc lại. Chỉ giới thiệu các đại lượng cần để hiểu 44 ms. Chuyển ký hiệu hàm băm và số thùng tới `s04-01`.

**Đầu ra nên đạt:** Sinh viên tự nói được vì sao 44 ms là quá chậm, ngân sách mỗi lượt là bao nhiêu, và cần tìm cách giảm đại lượng nào.

### Mạch 2 — Mô hình chi phí I/O và phép chọn

**Trang `s02-00`, `s02-03`–`s02-06`**

Mạch này có cấu trúc sư phạm tốt nhất bài. Câu hỏi dự đoán ở `s02-04` đặc biệt có giá trị vì tạo ra một kết quả trái với trực giác quen thuộc từ môn cấu trúc dữ liệu.

Nên viết câu hỏi của mạch theo hướng:

> **Đọc ít khối hơn có chắc tìm nhanh hơn không?**

Sau khi sinh viên trả lời, mới yêu cầu tính hai thời gian cụ thể.

#### Làm rõ hai đại lượng chi phối thời gian — `s02-03`

Hai thanh 44 ms và 1 640 ms cùng tỉ lệ là lựa chọn đúng. Tuy nhiên, phần định vị 4 ms của thanh ngắn gần như không nhìn thấy khi đặt cạnh 1 640 ms.

**Hình đề xuất.** Giữ hai thanh cùng tỉ lệ để thể hiện độ chênh, kèm một khung phóng đại riêng cho thanh 44 ms. Khung này chia thành phần truyền 40 ms và định vị 4 ms. Cả hai thanh đều ghi 400 khối.

Câu chốt nên là “Một lần định vị bằng thời gian truyền 40 khối”.

#### Cho thấy vì sao tìm nhị phân rẽ nhánh — `s02-04`, `s02-05`

Hình hiện tại mô tả đường đi qua khối 2, 3, 4. Đường đi đó dễ bị đọc thành một kết quả có sẵn.

Ở trang lời giải, nên giữ nguyên hình nền và thêm ba chú thích:

- Khối 2 kết thúc ở 33456, nhỏ hơn 76766.
- Khối 3 kết thúc ở 76543, vẫn nhỏ hơn 76766.
- Khối 4 bắt đầu bằng 76766.

Dùng nét mờ gạch bỏ vùng khối đã bị loại. Sinh viên sẽ thấy thuật toán thu hẹp vùng tìm kiếm sau từng lần đọc.

#### Tạo nhu cầu cho chỉ mục — `s02-06`, `s03-01`

Hai giới hạn của tìm nhị phân cần có ít nhất một phản ví dụ nhìn thấy được.

Ghi chú có ví dụ rất phù hợp về Verdi, mã 32222. Khối 2 đã đầy, bản ghi mới phải nằm ở khối tràn cuối tệp. Tìm nhị phân tới khối 2 rồi kết luận sai là không có.

**Hình đề xuất.** Vẽ bốn khối cũ, thêm một khối tràn chứa 32222, nối với khối 2 bằng nét đứt. Đặt dấu dừng tại khối 2 và khoanh bản ghi thực sự tồn tại ở cuối tệp.

Kết mạch bằng câu hỏi:

> Có thể lưu riêng thông tin chỉ đường tới khối cần đọc và cập nhật nó khi có bản ghi mới không?

**Đầu ra nên đạt:** Sinh viên tính được hai chi phí, giải thích được vì sao thứ tự nhanh chậm đảo ngược khi đổi kích thước tệp và chỉ ra giới hạn của tìm nhị phân.

### Mạch 3 — Chỉ mục có thứ tự và B+-Tree

**Trang `s03-00`–`s03-13`**

Đây là mạch nặng nhất, gồm nhiều khái niệm, hai thuật toán tìm, một thuật toán chèn và các chứng minh trong 33 phút. Nên chia rõ thành ba câu hỏi nhỏ.

1. Làm sao biết khối nào cần đọc?
2. Làm sao tìm một khóa và một khoảng?
3. Khi dữ liệu tăng, làm sao giữ đường tìm ngắn?

#### Đi từ chỉ mục nhỏ tới cây nhiều mức — `s03-01`

Đây là chỗ nhảy khái niệm lớn nhất của bài. Sinh viên vừa làm việc với bốn khối, ngay sau đó nhìn thấy một triệu bản ghi và ba tầng chỉ mục.

Nên bổ sung ví dụ chỉ mục thưa từ Ví dụ 12.6 trước hình nhiều mức.

**Hình đề xuất.** Phía dưới là bốn khối cũ. Phía trên là bốn mục chỉ mục, lần lượt chứa 10101, 22222, 45565, 76766 và số khối tương ứng. Khi tìm 58583, khoanh mục 45565 rồi nối tới khối 3.

Đặt câu hỏi “Vì sao không chọn 76766?” để sinh viên tự phát hiện quy tắc chọn khóa đầu khối lớn nhất không vượt quá khóa cần tìm.

Sau đó mới giới thiệu vấn đề chỉ mục cũng có thể quá lớn và cần thêm tầng.

Nên dành một trong hai trang dự phòng cho bước này, chẳng hạn `s03-01a` theo mã đề xuất. Có thể giữ toàn bộ hình một triệu bản ghi ở `s03-01`.

#### Cho sinh viên dùng cây trước khi chứng minh cận — `s03-03`–`s03-08`

Thứ tự hiện tại đưa ra cận chiều cao và ý tưởng chứng minh trước khi sinh viên thực sự tìm một tên.

Đề nghị đổi thứ tự trình bày thành:

1. `s03-02`, `s03-03` giới thiệu cây và các thành phần.
2. `s03-06`, `s03-07` thực hiện tra cứu và đếm số khối.
3. `s03-04`, `s03-05` trả lời vì sao đường tìm có thể ngắn.
4. `s03-08` tổng quát hóa chi phí truy vấn khoảng.

Khi đã biết mỗi mức phải trả một lần đọc, sinh viên sẽ có lý do quan tâm tới chiều cao cây.

Tại `s03-03`, nên ghi ngay trên các cạnh của nút `[Einstein | Gold]` ba miền “trước Einstein”, “từ Einstein đến trước Gold”, “từ Gold”. Dùng Katz và Gold để kiểm tra cả trường hợp nằm giữa và bằng khóa phân cách.

#### Sửa trực giác của chứng minh chiều cao — `s03-04`, `s03-05`

Câu dự kiến “Mỗi mức, số nút nhân ít nhất \(\lceil n/2\rceil\)” chưa chính xác với gốc. Theo Định nghĩa 12.13, gốc không phải lá chỉ cần ít nhất hai con.

Nên thay bằng:

> Gốc có ít nhất hai con. Mỗi nút trong khác gốc phân nhánh ít nhất một nửa bậc.

**Hình đề xuất.** Dùng cây bậc 6 cao ba mức. Gốc có hai con, mỗi nút trong có ít nhất ba con, tạo ít nhất sáu lá. Mỗi lá chứa ít nhất ba khóa, nên cần ít nhất 18 khóa. Đặt con số bên cạnh từng tầng rồi mới viết bất đẳng thức tổng quát.

Giữ rõ giả thiết của định lý \(n\ge4\), \(N\ge2\). Hình giúp sinh viên hiểu vì sao phải đếm từ gốc xuống lá trước khi lấy logarit.

#### Tách chi phí tìm khóa khỏi chi phí lấy dữ liệu — `s03-06`, `s03-08`

Hình tìm khoảng El Said đến Kim có thể dùng để giải thích gần như toàn bộ công thức.

- Đánh số ba nút trên đường tới lá đầu.
- Khoanh hai lá đọc thêm.
- Gạch dưới bốn tên khớp.
- Đánh dấu Mozart là khóa đầu tiên vượt cận trên.

Bên dưới hình ghi “5 nút đã đọc · 4 tên khớp · cận trên 6 nút”.

Cần giải thích rằng lá đầu và lá cuối có thể chỉ chứa một phần kết quả. Các lá nằm giữa mới cung cấp cơ sở để chặn số lá bằng độ đầy tối thiểu.

Sau đó vẽ hai hàng khối dữ liệu nhỏ. Một hàng đặt bốn bản ghi gần nhau, hàng kia đặt chúng rải rác. Cùng một đường đi trên cây có thể dẫn đến hai chi phí lấy dữ liệu rất khác nhau.

Đây là bước chuẩn bị thiết yếu cho quyết định chọn cấu trúc ở mạch 6.

#### Làm rõ thao tác chép và chuyển — `s03-09`–`s03-13`

Chuỗi Adams rồi Lamport là lựa chọn ví dụ rất tốt. Điểm thiếu là trạng thái tạm ngay sau khi cha nhận thêm khóa.

**Hình đề xuất cho `s03-12`.** Giữ hình cây kết quả và thêm một dải nhỏ phía trên gồm ba trạng thái:

1. Lá tạm `[Gold, Katz, Kim, Lamport]`.
2. Hai lá `[Gold, Katz]`, `[Kim, Lamport]`, với Kim được chép lên.
3. Cha tạm `[Califieri | Einstein | Gold | Kim]` có năm con. Khoanh Gold ở vị trí phân cách hai nhóm ba con và hai con.

Ghi “Kim vẫn ở lá” và “Gold rời nút trong”.

Ở `s03-10`, sơ đồ thuật toán cần thể hiện chính xác vòng lặp. Sau tách lá phải thử đưa khóa lên cha. Chỉ khi cha nhận thêm con và bị quá tải mới tách nút trong. Cạnh “cha đầy” nên thay bằng “cha vượt số con” để tránh hiểu rằng cha vừa đầy cũng phải tách.

`s03-13` nên dùng ba câu kiểm tra trên chính hình vừa tạo:

- Khóa còn theo đúng thứ tự không?
- Mỗi nút còn đủ chỗ và đủ đầy không?
- Mọi lá còn cùng độ sâu không?

**Đầu ra nên đạt:** Sinh viên tự tra cứu, tự chèn một khóa gây tách lan lên cha, giải thích chép và chuyển, đồng thời phân biệt số nút chỉ mục với số khối dữ liệu.

### Mạch 4 — Chỉ mục băm

**Trang `s04-00`–`s04-09`**

Câu hỏi mở mạch hiện tại có sức dẫn dắt tốt vì nối trực tiếp với chi phí đi qua nhiều mức của B+-Tree. Tuy nhiên, cần điều chỉnh lời hứa đọc một khối.

> **Khi nào có thể tính thẳng địa chỉ khối cần đọc? Nếu thùng đầy và bảng tiếp tục tăng thì sao?**

#### Cho thấy cái giá của việc bỏ thứ tự — `s04-01`

Hình thùng 4 rỗng trong khi thùng 5 tràn đã minh họa tốt vấn đề phân bố không đều.

Nên bổ sung bằng chính hình đó một câu hỏi ngắn:

> Các mã trong khoảng 10 000 đến 20 000 nằm ở đâu?

Khoanh ba mã 10101, 12121, 15151 tại các thùng 3, 7, 5. Sinh viên sẽ nhận ra ba khóa gần nhau có thể nằm ở những nơi xa nhau.

Nhận xét 12.31 hiện chỉ được dự kiến đưa vào ghi chú diễn giả. Đây lại là lý do quan trọng để sinh viên hiểu vì sao B+-Tree vẫn cần thiết sau khi đã học băm.

#### Làm cho độ sâu toàn cục và cục bộ có nghĩa — `s04-03`, `s04-04`

Hiện tại, ví dụ thay số ở `s04-04` dùng trạng thái sau khi chèn Einstein, nhưng kế hoạch hình chỉ có trạng thái trước Einstein và trạng thái sau Gold.

Nên thêm một hình nhỏ đúng trạng thái đang được tính.

**Hình đề xuất.** Vẽ bốn mục `00`, `01`, `10`, `11`. Hai mục đầu cùng trỏ tới Mozart. Khoanh bit `0` chung, để bit thứ hai thay đổi giữa `0` và `1`.

Ghi chú thích:

- Bảng dùng hai bit.
- Thùng Mozart chỉ cần một bit.
- Còn một bit tự do, có hai địa chỉ.

Khi đó công thức \(2^{g-g_j}\) trở thành kết quả của việc đếm những bit tự do. Sinh viên có thể tự suy ra khi tăng thêm một bit sẽ có bao nhiêu mũi tên.

#### Đối chiếu hai lần tách khác nhau — `s04-05`–`s04-08`

Đây nên là trọng tâm trực quan của mạch 4.

- **Chèn Gold:** thùng `10` đã đầy và đang dùng hết hai bit của bảng. Cần thêm một bit để có thể tách.
- **Chèn Katz:** thùng `11` đã đầy nhưng bảng đã có ba bit. Hai địa chỉ `110` và `111` có sẵn, chỉ cần đổi con trỏ và phân phối lại bản ghi.

Giữ hai hình cùng vị trí các thùng, dùng viền đậm ở phần đổi. Trên dữ liệu ghi rõ bit thứ ba của Einstein `1001`, Wu `1010`, El Said `1100`, Srinivasan và Katz `1111`.

Câu dự đoán ở `s04-07` nên yêu cầu trả lời cả hai ý: có nhân đôi bảng không và Katz sẽ vào thùng nào. Điều này kiểm tra được cả quyết định cấu trúc lẫn cách phân phối dữ liệu.

#### Đưa trường hợp không thể tách lên mặt trang — `s04-05`, `s04-09`

Tên bước “kiểm luật dừng” chưa cho sinh viên biết phải kiểm tra gì.

Ghi chú có một phản ví dụ rất hiệu quả. Brandt cùng khoa với Srinivasan và Katz nên cả ba có cùng giá trị băm 32 bit. Tách tiếp không thể tách riêng ba bản ghi này.

**Hình đề xuất.** Vẽ thùng `111` chứa Srinivasan và Katz, Brandt đứng ngoài. Bên cạnh là thùng tràn chứa Brandt. Chú thích “Cùng mã băm, thêm bit vẫn trùng”.

Ở `s04-09`, phát biểu kết luận đọc một thùng phải đi kèm hai giả thiết của Mệnh đề 12.30: bảng địa chỉ ở bộ nhớ và thùng không có chuỗi tràn.

Khi chứng minh, nên kiểm tra đủ ba điều kiện. Độ sâu cục bộ không vượt độ sâu toàn cục, các địa chỉ đúng tiền tố trỏ về cùng thùng, và bản ghi thực sự thuộc tiền tố đó. Chỉ đếm đúng số mũi tên vẫn chưa bảo đảm tìm đúng bản ghi.

**Đầu ra nên đạt:** Sinh viên tự tính địa chỉ, tự quyết định khi nào nhân đôi, khi nào chỉ tách, khi nào phải dùng thùng tràn và giải thích được vì sao băm không thuận lợi cho truy vấn khoảng.

### Mạch 5 — Bitmap Index và chỉ mục đảo

**Trang `s05-00`–`s05-09`**

Đây là mạch cần sửa nhiều nhất về câu hỏi và cách nối các phương pháp.

Câu hỏi hiện tại dùng cụm “không giao các tập con trỏ”. Cách diễn đạt này dễ làm sinh viên hiểu rằng bài toán không còn sử dụng phép giao, trong khi trộn danh sách đảo vẫn thực hiện phép giao trên các định danh.

Nên đặt câu hỏi chung:

> **Làm sao kết hợp kết quả của nhiều điều kiện mà không phải đọc từng bản ghi để kiểm tra lại?**

Sau đó tách thành hai câu hỏi con:

- Nếu mỗi điều kiện khớp rất nhiều bản ghi, biểu diễn kết quả thế nào?
- Nếu mỗi từ khóa chỉ xuất hiện trong rất ít tài liệu, biểu diễn thế nào cho gọn?

Hai câu hỏi này giúp bitmap và chỉ mục đảo trở thành hai cách biểu diễn cùng một loại kết quả trung gian.

#### Từ tập bản ghi tới hàng bit — `s05-01`

Đừng bắt đầu bằng định nghĩa véc-tơ bit. Hãy dùng đúng tình huống nối từ mạch 4.

**Hình đề xuất.** Vẽ 12 cột, mỗi cột mang số thứ tự bản ghi từ 1 tới 12. Ba hàng lần lượt là:

```text
Finance          010000001000
Lương = 80 000   000000001001
Cùng thỏa        000000001000
```

Khoanh cột 9, ghi tên Singh bên dưới. Đặt thêm các nhãn nhỏ ở cột 2 là Wu và cột 12 là Kim.

Sinh viên thấy ngay Wu chỉ thỏa điều kiện thứ nhất, Kim chỉ thỏa điều kiện thứ hai, Singh thỏa cả hai. Sau đó mới đặt tên phép toán AND và ký hiệu bitmap.

#### Giữ nguyên các cột qua ba phép toán — `s05-02`–`s05-04`

Với Ví dụ 12.21, cần cho thấy các hàng bit theo cùng một hệ đánh số.

```text
Comp. Sci.       100000100010
Physics          000101000000
OR               100101100010
Lương ≥ 80 000   010101001011
AND              000101000010
```

Trang dự đoán `s05-02` chỉ hiện bốn hàng đầu. Trang lời giải kế tiếp bổ sung hàng cuối và khoanh các cột 4, 6, 11, tương ứng Einstein, Gold, Brandt.

Ở `s05-04`, nên dành riêng một cột phóng đại cho Einstein sau khi xóa bản ghi 4. Phép bù cho bit 1 tại vị trí đó, nhưng bitmap tồn tại có bit 0 nên kết quả cuối phải là 0.

Nếu chỉ ghi đáp án tám bản ghi như kế hoạch rút gọn, sinh viên khó tự giải thích vì sao phải có bitmap tồn tại.

#### Nối hàng bit với từ máy — `s05-05`

**Hình đề xuất.** Vẽ một thanh 32 ô bit, 12 ô đầu ứng với 12 bản ghi, 20 ô cuối để trống. Phía dưới vẽ hai thanh đầu và thanh cuối của trường hợp 10 000 bản ghi.

Dòng thay số cần làm rõ có 312 từ đầy và một từ cuối chứa 16 bit dữ liệu, nên tổng cộng 313 từ.

Nên nói rõ 313 là số phép toán trên từ máy cho một phép AND hoặc OR. Phủ định có kiểm tra tồn tại cần thêm phép toán. Chi phí này cũng chưa phải số lần đọc đĩa.

#### Giải thích vì sao cần danh sách đảo — `s05-05`, `s05-06`

Đây là liên kết còn thiếu quan trọng nhất trong mạch 5.

Nên sử dụng Nhận xét 12.35 của ghi chú. Với một triệu tài liệu, một từ chỉ xuất hiện trong 100 tài liệu:

- Bitmap cần một triệu bit, tương đương 125 000 byte.
- Danh sách 100 định danh, mỗi định danh 64 bit, cần 800 byte, chưa tính phần quản lý.

**Hình đề xuất.** Vẽ một hàng bit dài gần như toàn số 0 với vài vạch đánh dấu, đặt cạnh một danh sách ngắn chứa đúng những vị trí có bit 1. Ghi hai kích thước ở đầu hàng.

Sau đó mới thu nhỏ xuống ba tài liệu `data clean`, `data base`, `clean base` để chạy tay.

Sinh viên sẽ hiểu danh sách đảo lưu lại những vị trí cần thiết khi hàng bit quá thưa.

#### Cho thấy cách lập và trộn danh sách — `s05-06`–`s05-08`

Ở `s05-06`, đặt ba tài liệu bên trái và ba danh sách bên phải. Chẳng hạn nối hai lần xuất hiện của `data` với danh sách `[1,2]`.

Ở `s05-07`, giữ ba khung dự kiến, thay nhãn “2 nhỏ hơn 3” bằng chú thích có hành động “Bỏ 2, tiến i”. Kèm một câu ngắn giải thích danh sách bên phải từ đây chỉ còn các số ít nhất bằng 3.

Tại `s05-08`, nên cho sinh viên thấy quy tắc chung:

- Bằng nhau thì tiến cả hai con trỏ.
- Khác nhau thì tiến phía nhỏ hơn.
- Phép giao, hợp và hiệu quyết định có xuất phần tử đang xét hay không.

Dùng thêm hai kết quả nhỏ từ Ví dụ 12.23 để kiểm tra sự khác biệt: `data OR base` trả 1, 2, 3, còn `data AND NOT clean` trả 2.

Cận số phép so sánh nên ghi rõ **nhiều nhất** bằng tổng độ dài hai danh sách. Thời gian 8,2 ms chỉ tính đọc hai danh sách, giả sử mỗi danh sách lưu liền nhau và chưa tính tra từ điển.

#### Nối sang bài tập đống — `s05-09`, `s07-09`

Quyết định để sinh viên tự dựng thuật toán ở phần bài tập là hợp lý. Để câu hỏi thật sự gợi mở, `s05-09` nên tiếp tục dùng ba danh sách vừa lập và hỏi:

> Tài liệu nào chứa ít nhất hai trong ba từ `data`, `clean`, `base`? Nếu có hàng trăm từ khóa, cần nhớ những phần tử nào để tiếp tục trộn?

Ở `s07-09`, hình đống ban đầu cần thêm một trạng thái sau khi đã lấy hai số 1. Đống lúc này chứa `(2, data)`, `(2, base)`, `(3, clean)`.

Đặt bên dưới hai hình câu “Mỗi danh sách còn dữ liệu đóng góp phần tử nhỏ nhất chưa xử lý”. Đây chính là ý tưởng giúp sinh viên tái dựng vòng lặp và hiểu vì sao đếm đúng.

**Đầu ra nên đạt:** Sinh viên có thể tự biểu diễn một tập kết quả bằng bitmap hoặc danh sách, thực hiện các phép logic, giải thích lựa chọn biểu diễn và chuyển cách trộn hai danh sách sang bài toán nhiều danh sách.

### Mạch 6 — Tổng kết và chọn cấu trúc

**Trang `s06-00`–`s06-03` và các trang tổng kết còn lại**

Mạch này có chín trang trong 12 phút. Nếu đầu ra chủ yếu là đọc bảng tổng kết, sinh viên có thể nhớ tên cấu trúc mà chưa đạt mục tiêu học tập thứ năm về lựa chọn và phản biện giả thiết.

#### Chuyển từ cấu trúc sang loại truy vấn — `s06-01`, `s06-02`

Nên để sinh viên gặp truy vấn trước khi nhìn thấy tên cấu trúc.

Có thể dùng ba tình huống trong phần tự kiểm tra của mục 5 ghi chú:

1. Tìm đúng một bản ghi theo khóa chính.
2. Tìm mọi đăng ký của một sinh viên.
3. Tìm các đăng ký thỏa đồng thời học kỳ và điểm.

Sau mỗi tình huống, yêu cầu sinh viên chọn cấu trúc, ước lượng chi phí và nêu một thay đổi có thể khiến lựa chọn đó kém hiệu quả.

Điểm cần đặc biệt nhấn mạnh ở tình huống thứ hai là `ID` có thể lặp trong bảng `takes`. Tìm mọi đăng ký của một sinh viên là một khoảng trên khóa ghép, dù câu truy vấn nhìn giống một phép so sánh bằng.

#### Thiết kế lại hình tổng kết — `s06-03`

Hình hiện tại đặt “quét 44 ms” ở gốc rồi chia bốn nhánh. Các nhánh dùng những đại lượng khác nhau, gồm thời gian, số khối, số thùng và tên cấu trúc. Sinh viên khó dùng hình để đưa ra quyết định.

Đề nghị thay bằng sơ đồ bắt đầu từ câu hỏi **“Truy vấn cần lấy gì?”**, gồm năm nhánh:

- Một khóa duy nhất — B+-Tree hoặc băm, kiểm tra bộ đệm và tràn thùng.
- Một khoảng khóa — B+-Tree, kiểm tra phân cụm và số bản ghi khớp.
- Nhiều điều kiện trên thuộc tính ít giá trị — bitmap, kiểm tra cách đánh số bản ghi.
- Tài liệu chứa từ khóa — chỉ mục đảo, kiểm tra danh sách tăng dần và lưu liền nhau.
- Phần lớn bảng — cân nhắc quét.

Việc thêm nhánh quét rất quan trọng. Sinh viên cần hiểu quét vẫn có thể là lựa chọn tốt sau khi đã học đủ bốn cấu trúc.

Có thể dùng phản ví dụ trong Nhận xét 12.19 ở `s03-08` hoặc `s06-02`. Với các khóa khớp cùng nằm trên một lá, cây không phân cụm cao bốn mức, lấy sáu bản ghi rải rác tốn 41 ms, lấy bảy bản ghi tốn 45,1 ms, trong khi quét chỉ mất 44 ms. Cần nêu đủ giả thiết khi dùng ngưỡng này.

#### Khép lại tình huống mở đầu — trang Tình huống 12.1 của mạch 6

Kế hoạch chung chưa ghi mã riêng của trang này. Đề nghị đặt ngay sau `s06-03`, có thể dùng `s06-04` nếu phù hợp danh sách trang chi tiết.

Lặp lại hình 1 000 ms của `s01-05`, lần này đặt ba thanh:

- Quét cần 4 400 ms cho 100 truy vấn.
- B+-Tree chưa có bộ đệm cần 2 050 ms.
- B+-Tree giữ ba mức trên cần 820 ms.

Kết luận trực tiếp rằng phương án thứ ba đáp ứng ngân sách thời gian đĩa trong mô hình đã nêu. Băm không tràn cũng đáp ứng về chi phí truy vấn điểm nếu hệ thống hỗ trợ cách tổ chức đó.

Nên nói thêm dữ liệu chỉ chiếm khoảng 1,6 MB. Nếu toàn bộ bảng nằm trong bộ nhớ, mô hình đọc đĩa cho từng truy vấn không còn là yếu tố quyết định. Đây là cách tốt để kết thúc bằng ý nghĩa của giả thiết mô hình.

**Đầu ra nên đạt:** Sinh viên chọn được cấu trúc cho một truy vấn mới, tính được chi phí theo đúng đơn vị và nêu được điều kiện khiến lựa chọn của mình thất bại.

### Mạch 7 — Bài tập trên lớp

**Trang `s07-00`–`s07-09`**

Bảng mạch hiện để trống câu hỏi của phần bài tập và mô tả đầu ra bằng việc có lời giải cho bốn bài. Nên định nghĩa đầu ra bằng năng lực sinh viên cần thể hiện.

Câu hỏi chung đề xuất:

> **Khi dữ liệu hoặc truy vấn thay đổi, em có thể tự chạy thuật toán và kiểm tra kết quả của mình bằng cách nào?**

Ở `s07-02`, `s07-03`, ngoài cây kết quả, nên yêu cầu sinh viên xác định lần chèn nào gây tách, khóa nào được chép lên và tự kiểm tra các lá có cùng độ sâu hay không.

Ở `s07-09`, nên yêu cầu sinh viên tự hoàn thành lượt thứ hai của đống trước khi xem lời giải đầy đủ.

Phần bài tập 12.11 và 12.13 chưa có nội dung mặt trang trong tài liệu được cung cấp nên chưa thể đánh giá chi tiết cách dẫn dắt của hai bài đó.

---

## 5. Liên kết giữa các mạch

### Mạch 1 sang mạch 2 — `s01-05`, `s02-00`, `s02-03`

**Liên kết tốt.** Một lượt quét mất 44 ms tạo động lực để phân tích chi phí.

Nên kết thúc phần mở đầu bằng câu “Trong 44 ms đó, bao nhiêu thời gian để lấy dữ liệu và bao nhiêu thời gian để tới đúng vị trí?”. Hình hai thành phần ở `s02-03` sẽ trả lời trực tiếp.

### Mạch 2 sang mạch 3 — `s02-06`, `s03-00`, `s03-01`

**Cần bổ sung một bước phát hiện ý tưởng.** Từ chín lần định vị sang cây nhiều mức đang đi quá nhanh.

Ghi chú có một ví dụ chuyển tiếp rất tốt ngay đầu mục 2. Một bảng gồm 400 khóa đầu khối, mỗi khối chỉ mục chứa 100 mục, cần bốn khối liền nhau. Đọc bảng chỉ mục mất 4,4 ms, đọc thêm đúng một khối dữ liệu mất 4,1 ms, tổng cộng 8,5 ms.

Nên cho sinh viên thấy cách đơn giản này trước rồi hỏi:

> Nếu bản thân chỉ mục cũng lớn tới hàng nghìn khối thì tìm trong chỉ mục bằng cách nào?

Câu hỏi đó tạo ra chỉ mục nhiều mức một cách tự nhiên. Sau đó dùng vấn đề chèn để dẫn tới B+-Tree.

### Mạch 3 sang mạch 4 — `s03-13`, `s04-00`

**Hợp lý về nội dung nhưng cần đặt lại điểm xuất phát.** Cuối mạch 3, sinh viên vừa dành nhiều trang cho tách nút. Nếu chuyển ngay sang đọc một thùng, họ có thể quên vấn đề chi phí truy vấn điểm.

Nên nhắc lại đường tìm Katz hoặc đường tìm trên `takes` bằng một hình thu nhỏ, rồi hỏi:

> Nếu chỉ tìm đúng một khóa, có thể tính thẳng nơi cần đọc mà không đi qua từng mức cây không?

Cần giữ lại câu hỏi đối ứng về truy vấn khoảng khi sang `s04-01` để sinh viên nhìn thấy sự đánh đổi.

### Mạch 4 sang mạch 5 — `s04-09`, `s05-00`, `s05-01`

**Nên giữ ví dụ Finance và lương 80 000 xuyên qua ranh giới hai mạch.**

Hiển thị hai tập kết quả ngay cuối mạch 4:

- Finance gồm Wu và Singh.
- Lương 80 000 gồm Singh và Kim.

Sang mạch 5, giữ nguyên bốn lần xuất hiện của ba tên nhưng thay mỗi tập bằng một hàng bit. Khoanh cột Singh.

Sinh viên sẽ thấy câu hỏi nghiệp vụ được giữ nguyên và cách biểu diễn kết quả đã thay đổi.

Tránh khẳng định chung rằng B+-Tree và băm chỉ trả lời được một điều kiện. Chính xác hơn, trong ví dụ đang xét, mỗi chỉ mục đơn thuộc tính cung cấp kết quả của một điều kiện và cần phối hợp các kết quả đó.

### Mạch 5 sang mạch 6 — `s05-08`, `s05-09`, `s06-00`

Trang `s05-09` kết bằng bài toán đống chưa giải. Nếu sang tổng kết ngay, sinh viên có thể cảm thấy bài giảng dừng giữa một thuật toán.

Nên đánh dấu rõ đây là câu hỏi dành cho bài tập trên lớp. Sau đó kết phần giảng bằng một câu:

> Cùng là tìm dữ liệu, khi nào cần giữ thứ tự khóa, khi nào cần tính địa chỉ, khi nào chỉ cần lưu những vị trí thỏa điều kiện?

Đây là câu hỏi mở tự nhiên cho sơ đồ lựa chọn ở mạch 6.

### Mạch 6 sang mạch 7 — `s06-03`, `s07-00`

Bảng liên kết hiện chưa có bước này.

Nên chuyển từ quyết định lựa chọn sang kiểm chứng lựa chọn. Sinh viên đã biết giả thiết nào quan trọng ở mạch 6, phần bài tập sẽ yêu cầu họ thực hiện thao tác và kiểm tra chính những giả thiết ấy trên dữ liệu cụ thể.

---

## 6. Ưu tiên chỉnh sửa trước khi dựng trang chiếu

Với 53 trang giảng và hai trang dự phòng, chưa cần tăng đáng kể số trang. Nên ưu tiên những sửa đổi sau theo thứ tự.

### Ưu tiên 1 — Những chỗ sinh viên chưa thể tự kể lại

1. **`s01-05`, `s06-03` và trang Tình huống 12.1:** thống nhất ngân sách 10 ms và quay lại trả lời câu hỏi 100 truy vấn mỗi giây.
2. **`s03-01`:** thêm ví dụ chỉ mục thưa trên bốn khối trước khi giới thiệu nhiều mức. Dùng một trang dự phòng nếu cần.
3. **`s03-10`–`s03-12`:** bổ sung trạng thái cha tạm có năm con, phân biệt khóa chép lên và khóa chuyển lên.
4. **`s04-04`–`s04-08`:** cho thấy các bit tự do, đối chiếu lần tách Gold với lần tách Katz và nêu trường hợp không thể tách.
5. **`s05-01`–`s05-04`:** xác định cụ thể các hàng bit, vị trí bản ghi, phép toán và kết quả hiện trên mặt trang.
6. **`s05-05`, `s05-06`:** bổ sung ví dụ một từ hiếm để giải thích việc chuyển từ bitmap sang danh sách. Đây là vị trí phù hợp cho trang dự phòng thứ hai.
7. **`s07-09`:** thêm trạng thái đống sau lượt đầu để sinh viên tự thực hiện được lượt kế tiếp.

### Ưu tiên 2 — Những chỗ dễ hiểu sai công thức hoặc chi phí

- `s02-06` ghi rõ trường hợp xấu nhất và giả thiết của tìm nhị phân.
- `s03-04`, `s03-05` sửa ngoại lệ của gốc trong trực giác chứng minh.
- `s03-08` phân biệt số nút chỉ mục, số bản ghi khớp và số khối dữ liệu.
- `s04-09` gắn kết luận đọc một thùng với điều kiện về bộ nhớ và chuỗi tràn.
- `s05-05`, `s05-08` phân biệt phép toán CPU, phép so sánh và thời gian I/O.
- `s06-03` đưa quét trở lại như một phương án có thể được chọn.

### Ưu tiên 3 — Hoàn thiện danh sách trang và nhịp trình bày

Kế hoạch đã có bốn cặp dự đoán và lời giải kế tiếp. Đây là điểm mạnh nên giữ nguyên. Mỗi cặp cần yêu cầu sinh viên dự đoán cả kết quả lẫn lý do.

Danh sách trang chi tiết vẫn cần được bổ sung để kiểm tra đủ 53 trang giảng và 10 trang bài tập. Riêng mạch 2, bảng mạch ghi sáu trang nhưng các tham chiếu hiện có mới xác định được năm trang còn sử dụng là `s02-00`, `s02-03`–`s02-06`, sau khi đã gộp `s02-01` và `s02-02`. Cần xác nhận chức năng của trang còn lại, đặc biệt liệu trang đó có đảm nhiệm phần hai giới hạn của tìm nhị phân hay không.

## 7. Đánh giá

Storyboard có nền tảng nội dung tốt, ví dụ xuyên suốt được lựa chọn hợp lý và kế hoạch công thức khá công phu. Cải thiện quan trọng nhất là giúp sinh viên nhìn thấy **quyết định ở mỗi bước thuật toán và lý do phải chuyển sang phương pháp tiếp theo**.

Điểm dưới đây đánh giá kế hoạch chung hiện có, bao gồm khả năng tự kể lại từ thông tin dự kiến hiển thị. Những nội dung chưa có “Mặt trang” chi tiết được xem là chưa đủ căn cứ để xác nhận sinh viên sẽ hiểu được.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

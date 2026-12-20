# Nhận xét của Codex: storyboard toàn bài "toàn bài", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-toan-bai-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 12, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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

*Phạm vi đánh giá.* Tệp `storyboard-chung.md` kết thúc ngay sau lời dẫn mục 6 “Từng trang”, chưa có nội dung “Mặt trang” của từng trang. Vì vậy, phần kể lại dưới đây chỉ sử dụng hình dự kiến ở mục 5 và những công thức, chú thích, dòng thay số được xác định sẽ hiển thị ở mục 4. Tôi không lấy nội dung từ bảng mạch, ghi chú diễn giả hay `ghi-chu.md` để điền vào những bước còn thiếu.

Mã trang viết theo storyboard, chẳng hạn `s03-06` tương ứng với `lec12-s03-06`.

### 1.1. Ý đồ của bài

Em hiểu rằng khi tìm dữ liệu trên đĩa, đọc ít khối hơn chưa chắc nhanh hơn, vì mỗi lần đưa đầu đọc tới một vị trí mới rất tốn thời gian. Bài học đi từ việc tính chi phí đọc đĩa tới việc tổ chức dữ liệu bằng cây, bảng băm, bitmap và danh sách đảo, rồi chọn cách phù hợp với từng loại truy vấn. Cuối bài em thấy có phương án đáp ứng được giới hạn một giây, nhưng yêu cầu cụ thể của hệ thống ngay từ đầu và ngân sách dành cho mỗi truy vấn **không rút ra được từ trang chiếu** (`s01-05`).

### 1.2. Các phương pháp và thuật toán

#### Quét tuyến tính — `s02-03`–`s02-06`

**Ý tưởng.** Đưa đầu đọc tới đầu tệp một lần rồi đọc liên tiếp các khối.

Em đọc lần lượt bốn khối của bảng giảng viên, kiểm tra các mã và gặp 76766 ở khối cuối. Cách này tìm được bản ghi vì đi qua toàn bộ vùng dữ liệu cần kiểm tra.

Điều có lợi là dù đọc nhiều khối, em chỉ phải định vị một lần. Với tệp nhỏ, cách này có thể nhanh hơn cách đọc ít khối hơn.

#### Tìm nhị phân trên khối — `s02-04`–`s02-07`

**Ý tưởng.** Tận dụng việc các mã đã được sắp xếp để loại bớt những khối không thể chứa mã cần tìm.

Em đọc khối 2, rồi khối 3, rồi khối 4 và tìm thấy 76766. Mỗi vòng giữ lại nhiều nhất một nửa số khối còn phải xét.

So với quét, em đọc ít khối hơn nhưng phải trả nhiều lần định vị hơn. Trên bốn khối thì tìm nhị phân chậm hơn, còn trên 400 khối thì nhanh hơn.

Hình khối tràn cho thấy một trường hợp tìm sai. Mã 32222 thực sự tồn tại ở cuối tệp, nhưng thuật toán lại kết luận không có khi kiểm tra khối 2.

Quy tắc đầy đủ để quyết định bỏ phía nào, khi nào có thể kết luận không tìm thấy và vì sao ba khối 2, 3, 4 liền nhau vẫn bị tính ba lần định vị **không rút ra được từ trang chiếu** (`s02-04`, `s02-05`).

#### Chỉ mục dày, chỉ mục thưa và chỉ mục nhiều mức — `s03-01`

**Ý tưởng.** Lưu một bảng nhỏ chỉ đường tới khối dữ liệu cần đọc, rồi lập thêm chỉ mục cho chính bảng đó nếu nó quá lớn.

Trong ví dụ nhỏ, em tìm mã 58583 bằng cách chọn mục 45565 rồi đi tới khối 3. Trong ví dụ lớn, em đi qua ba tầng chỉ mục, mỗi tầng đọc một khối, thay vì tìm nhị phân tới 14 lần.

So với tìm nhị phân trực tiếp trên tệp, em có thêm thông tin giúp xác định nơi cần đọc.

Vì sao phải chọn 45565, chỉ mục dày khác chỉ mục thưa chính xác ở đâu và điều kiện nào cho phép bỏ bớt các mục chỉ mục **không rút ra được từ trang chiếu** (`s03-01`).

#### Tìm một khóa trên B+-Tree — `s03-02`–`s03-07`

**Ý tưởng.** Dùng những khóa phân cách ở từng nút để thu hẹp vùng tìm kiếm cho tới khi gặp lá chứa khóa cần tìm.

Em bắt đầu ở gốc, đi theo hai nhánh được đánh dấu, tới lá chứa Katz, sau đó đọc thêm khối chứa bản ghi của Katz. Cây có nhiều nhánh nên chỉ cần qua vài mức.

Khác với hình chỉ mục nhiều mức trước đó, cây còn có quy định về số con, số khóa và có cách điều chỉnh khi chèn thêm dữ liệu.

Quy tắc tự chọn nhánh cho một tên bất kỳ, đặc biệt khi tên cần tìm bằng đúng khóa phân cách, **không rút ra được từ trang chiếu** (`s03-02`, `s03-03`).

#### Tìm một khoảng trên B+-Tree — `s03-06`, `s03-08`

**Ý tưởng.** Tìm lá chứa đầu khoảng một lần rồi đi dọc các lá đã nối với nhau.

Em tìm tới lá đầu, lấy những tên nằm trong khoảng từ El Said tới Kim, chuyển sang lá kế tiếp và dừng khi gặp Mozart vì đã vượt cận trên. Em lấy được bốn tên.

Cách này tận dụng thứ tự của chuỗi lá. Em không phải quay về gốc để tìm từng tên riêng lẻ.

Em thấy truy vấn đọc năm nút và công thức cho phép tới sáu nút. Tuy nhiên, sau khi tìm được bốn tên, phải đọc thêm bao nhiêu khối để lấy đủ bốn bản ghi **không rút ra được từ trang chiếu** (`s03-08`).

#### Chèn vào B+-Tree — `s03-09`–`s03-13`

**Ý tưởng.** Khi một nút quá đầy, chia nó thành hai nút và cập nhật thông tin chỉ đường ở mức trên.

Em tìm lá thích hợp để chèn Adams. Lá đã đầy nên tách thành hai lá, mỗi lá hai tên. Califieri được chép lên cha và vẫn còn ở lá. Cha có đủ bốn con nên dừng.

Khi chèn tiếp Lamport, lá nhận khóa lại quá đầy. Sau khi tách lá, cha có năm con, phải chia thành một nhóm ba con và một nhóm hai con. Cuối cùng gốc có Gold và Mozart.

Nếu việc tách lan tới gốc thì tạo gốc mới. Nhờ chia nút và cập nhật các mức phía trên, cây có thể lớn lên mà vẫn giữ đường tìm ngắn.

Em nhận ra có hai thao tác “chép” và “chuyển”. Cách tự xác định khóa nào cần chép, khóa nào cần chuyển ở lần chèn Lamport và vì sao hai thao tác khác nhau **không rút ra được từ trang chiếu** (`s03-10`, `s03-12`).

#### Băm tĩnh — `s04-01`

**Ý tưởng.** Tính trực tiếp số hiệu thùng từ mã cần tìm.

Em cộng các chữ số của mã, chia cho tám lấy phần dư, rồi đọc thùng tương ứng. Tìm 22222 chỉ cần đọc một khối. Tìm 98345 phải đọc thêm thùng tràn nối với thùng 5.

So với B+-Tree, em không cần đi qua nhiều mức để tìm một mã. Tuy nhiên, nhiều mã có thể cùng rơi vào một thùng.

Quy trình chèn vào chuỗi tràn và lý do băm kém thuận lợi khi tìm một khoảng mã **không rút ra được từ trang chiếu** (`s04-01`).

#### Băm mở rộng — `s04-03`–`s04-09`

**Ý tưởng.** Dùng các bit đầu của mã băm để chọn thùng và tăng số bit phân biệt khi một thùng quá đầy.

Em thấy ban đầu chỉ có một thùng chứa hai bản ghi. Khi thêm Mozart, bảng có hai địa chỉ. Những bản ghi có bit đầu khác nhau được đưa vào các thùng khác nhau.

Khi chèn, em kiểm tra thùng còn chỗ hay không. Nếu các mã băm hoàn toàn giống nhau thì dùng thùng tràn. Nếu cần thêm địa chỉ thì nhân đôi bảng, sau đó tách thùng và thử chèn lại.

Ở ví dụ Katz, thùng có tiền tố 11 được tách thành hai thùng. El Said vào 110, Srinivasan và Katz vào 111.

Khác với băm tĩnh, cấu trúc này có thể điều chỉnh khi dữ liệu tăng mà chỉ phải phân chia lại thùng gặp vấn đề.

Vì sao lần chèn Gold phải nhân đôi bảng, còn lần chèn Katz chỉ cần tách thùng, và cách dùng bit tiếp theo để tự phân phối lại từng bản ghi **không rút ra được từ trang chiếu** (`s04-06`–`s04-08`).

#### Bitmap Index và các phép AND, OR, NOT — `s05-01`–`s05-05`

**Ý tưởng.** Biểu diễn kết quả của mỗi điều kiện bằng một hàng bit để có thể xử lý nhiều bản ghi cùng lúc.

Em hiểu rằng có thể kết hợp các hàng bit bằng các phép logic. Một từ máy xử lý được nhiều vị trí cùng lúc. Với phép phủ định, sau khi đảo bit còn phải kết hợp với một hàng bit nữa.

So với cây và bảng băm, ở đây em làm việc trực tiếp trên biểu diễn của tập kết quả.

Từng vị trí ứng với bản ghi nào, cách dựng các hàng bit từ bảng giảng viên, cách thực hiện ba truy vấn và vì sao bản ghi đã xóa có thể xuất hiện trở lại sau phép phủ định **không rút ra được từ trang chiếu** (`s05-01`–`s05-04`).

#### Chỉ mục đảo và trộn hai danh sách — `s05-06`–`s05-08`

**Ý tưởng.** Với mỗi từ, lưu danh sách các tài liệu chứa từ đó rồi duyệt đồng thời các danh sách đã sắp xếp.

Em thấy `data` có danh sách `[1, 2]`, `clean` có danh sách `[1, 3]`. Em so hai số đầu, thấy cùng là 1 nên xuất 1 và tiến cả hai con trỏ. Sau đó 2 nhỏ hơn 3 nên tiến con trỏ bên trái. Danh sách bên trái hết, kết quả là tài liệu 1.

Vì các danh sách đã tăng dần, khi bên phải đã tới 3 thì số 2 không còn cơ hội xuất hiện ở bên đó.

So với bitmap, em có thể chỉ lưu những vị trí thực sự xuất hiện. Tuy nhiên, cách dựng danh sách từ tài liệu ban đầu, khi nào cách lưu này tiết kiệm hơn và quy tắc cho phép hợp, phép hiệu **không rút ra được từ trang chiếu** (`s05-05`–`s05-08`).

#### Tìm tài liệu chứa ít nhất k trong q từ khóa — `s05-09`, `s07-09`, `s07-09b`

**Ý tưởng.** Theo dõi đồng thời phần tử nhỏ nhất chưa xử lý của nhiều danh sách và đếm số lần cùng một định danh xuất hiện.

Em thấy đống ban đầu có hai số 1 và một số 2. Sau khi xử lý hai số 1, đống có hai số 2 và một số 3. Lượt cuối còn hai số 3. Với yêu cầu xuất hiện ít nhất hai lần, cả ba tài liệu đều được chọn.

Khác với trộn hai danh sách, em phải theo dõi nhiều danh sách cùng lúc.

Cách khởi tạo đống, quy tắc bổ sung phần tử kế tiếp và cách xử lý một định danh xuất hiện ít hơn ngưỡng yêu cầu **không rút ra được từ trang chiếu** (`s07-09`, `s07-09b`).

#### Chọn cấu trúc — `s06-03`, `s06-03b`

**Ý tưởng.** Xem truy vấn cần lấy gì rồi chọn cấu trúc thích hợp.

Em thấy có thể chọn giữa băm, B+-Tree, bitmap, chỉ mục đảo và quét. Nếu truy vấn cần phần lớn dữ liệu thì quét vẫn đáng cân nhắc.

Trong hình thời gian, quét cần 4 400 ms, dùng cây cần 2 050 ms, còn giữ ba mức trên trong bộ nhớ chỉ cần 820 ms. Phương án cuối nằm trong giới hạn một giây.

Các điều kiện cụ thể để lựa chọn giữa cây và băm cho cùng một truy vấn, hoặc khi nào phải thay đổi quyết định **không rút ra được từ trang chiếu** (`s06-01`–`s06-03`).

### 1.3. Em hiểu các công thức chính như thế nào?

#### Chi phí I/O — `s02-03`

\[
b\,t_T+S\,t_S
\]

Em lấy số lần truyền khối nhân với thời gian truyền mỗi khối, rồi cộng số lần định vị nhân với thời gian mỗi lần định vị.

Đọc 400 khối liền nhau mất 40 ms truyền và 4 ms định vị, tổng 44 ms. Cũng 400 khối nhưng phải định vị lại từng lần thì mất 1 640 ms.

Em hiểu vì sao cần giảm số lần định vị. Một lần định vị tốn thời gian bằng 40 lần truyền khối.

#### Quét và tìm nhị phân — `s02-05`, `s02-06`

\[
t_S+b_r t_T
\]

Quét cần một lần định vị, sau đó truyền toàn bộ số khối của tệp.

\[
(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Phần đầu cho biết số vòng tìm nhị phân nhiều nhất. Mỗi vòng phải định vị và truyền một khối.

Với 400 khối, tối đa chín vòng tốn 36,9 ms, nhanh hơn quét 44 ms. Với bốn khối, ba vòng mất 12,3 ms, chậm hơn quét 4,4 ms.

Em dùng hai kết quả để so sánh phương pháp theo kích thước tệp.

#### Cận chiều cao B+-Tree — `s03-04`, `s03-05`

\[
h_i\leq \left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

Em hiểu \(N\) là tổng số khóa ở lá, còn cơ số của logarit là số nhánh tối thiểu của một nút trong khác gốc. Cây phân nhánh càng nhiều thì càng ít mức để đi qua.

Với bậc 4 và 12 khóa, cận là bốn mức, cây ví dụ thực tế có ba mức.

Vì sao việc đếm số nhánh và số khóa tối thiểu ở lá dẫn tới chính xác cận này, cũng như điều kiện để sử dụng nó, **không rút ra được từ trang chiếu** (`s03-04`, `s03-05`).

#### Chi phí tìm một khóa — `s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Em đọc một nút ở mỗi mức của cây, rồi đọc thêm một khối chứa bản ghi. Mỗi lần đọc gồm định vị và truyền.

Tìm Katz trên cây ba mức cần bốn lần đọc, mất 16,4 ms. Trên bảng `takes`, cây bốn mức cần năm lần đọc, mất 20,5 ms.

Em dùng kết quả này để so với 36,9 ms của tìm nhị phân.

#### Cận số nút khi tìm một khoảng — `s03-08`

\[
h_i+\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

Em cộng số nút từ gốc tới lá đầu, số lá giữa nhiều nhất và một lá cuối. Tổng số khóa khớp chia cho số khóa tối thiểu trên mỗi lá giúp giới hạn số lá giữa.

Với bốn tên khớp, công thức cho tối đa sáu nút, trong khi ví dụ đọc năm nút.

Vì sao hai lá biên phải được tính riêng và cách chuyển kết quả này thành thời gian lấy dữ liệu **không rút ra được từ trang chiếu** (`s03-08`).

#### Chi phí băm tĩnh — `s04-01`

\[
(1+c)(t_S+t_T)
\]

Em đọc một thùng chính và thêm các thùng tràn nối sau nó. Mỗi thùng là một khối phải định vị và truyền.

Nếu không tràn thì mất 4,1 ms. Trong ví dụ tìm 98345, phải đọc hai khối, mất 8,2 ms.

#### Số địa chỉ cùng trỏ tới một thùng — `s04-04`, `s04-04b`, `s04-07`

\[
2^{g-g_j}
\]

Em hiểu bảng dùng \(g\) bit đầu để tra địa chỉ, còn các bản ghi trong thùng có chung \(g_j\) bit đầu. Khi hai số bằng nhau thì mỗi thùng nhận một địa chỉ.

Hình sau khi chèn Gold cho thấy thùng Mozart nhận bốn mũi tên.

Cách đếm các bit còn tự do để giải thích vì sao số mũi tên bằng một lũy thừa của hai **không rút ra được từ trang chiếu** (`s04-04b`, `s04-07`).

#### Chi phí bitmap — `s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil,
\qquad
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Em chia số bản ghi cho số bit của một từ máy. Phần còn dư vẫn cần xử lý thêm một từ nên phải làm tròn lên.

Với 12 bản ghi và từ máy 32 bit, một phép AND cần một phép toán trên từ. Với 10 000 bản ghi, cần 312 từ đầy và một từ chứa 16 bit dữ liệu, tổng cộng 313 phép toán. Phủ định rồi kết hợp với bitmap tồn tại cần hai lần số phép toán đó.

\[
64m<n_r
\]

Em thấy với 10 000 bản ghi, ngưỡng được ghi là 156. Ý nghĩa của số 64 và hai cách lưu trữ đang được so sánh **không rút ra được từ trang chiếu** (`s05-05`).

#### Chi phí trộn danh sách đảo — `s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Em định vị tới đầu mỗi danh sách một lần rồi đọc liên tiếp các khối của từng danh sách. Nếu mỗi danh sách chiếm một khối thì tổng thời gian đọc là 8,2 ms.

\[
|L_1|+|L_2|
\]

Em cộng độ dài hai danh sách để có cận số phép so sánh. Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Ví dụ hai danh sách có tổng cộng bốn phần tử nhưng chỉ thực hiện hai phép so sánh.

#### Chi phí trộn nhiều danh sách bằng đống — `s07-09b`

\[
O(q)+O(T\log q)
\]

Em thấy chi phí được chia thành hai phần. Vì sao phần đầu phụ thuộc số danh sách, phần sau phụ thuộc tổng số phần tử và vì sao xuất hiện logarit **không rút ra được từ trang chiếu** (`s07-09b`).

---

## 2. Đánh giá chung sau chỉnh sửa

**Bản sửa đã tiến bộ rõ nhất ở việc cho sinh viên nhìn thấy thuật toán đang chạy và khép lại tình huống mở đầu.** Nên giữ thứ tự bảy mạch hiện tại.

Ba thay đổi có giá trị sư phạm lớn nhất là:

- `s02-07` bổ sung phản ví dụ khối tràn. Sinh viên có lý do cụ thể để cần một cấu trúc chỉ mục.
- `s03-10`–`s03-12` bổ sung sơ đồ chèn và trạng thái trung gian khi cha có năm con. Sinh viên có cơ hội hiểu vì sao việc tách lan lên trên.
- `s06-03`, `s06-03b` chuyển hình tổng kết thành sơ đồ lựa chọn và dành một trang riêng để kiểm tra khả năng phục vụ 100 truy vấn mỗi giây.

Điểm còn yếu nhất là **sinh viên có thể theo dõi được ví dụ nhưng chưa chắc tự thực hiện được thuật toán trên dữ liệu mới**. Khoảng cách này thấy rõ ở quy tắc chọn nhánh của cây, quyết định nhân đôi bảng băm, cách dựng bitmap và cách chuyển từ bitmap sang danh sách đảo.

Ngoài ra, việc chưa có danh sách mặt trang chi tiết tiếp tục giới hạn khả năng đánh giá, nhất là với mạch 5 và mạch 7.

## 3. Đối chiếu với nhận xét lần trước

### 3.1. Những đề xuất đã thực hiện tốt

- **Phóng đại thanh 44 ms — `s02-03`.** Đã có khung `44 = 4 + 40`, hai thanh cùng tỉ lệ và câu khẳng định một lần định vị bằng 40 lần truyền. Đây là cách giải thích trực quan tốt cho mô hình chi phí.
- **Làm rõ giới hạn tìm nhị phân — `s02-07`.** Đã bổ sung mã 32222, điểm dừng sai và bản ghi thực sự tồn tại. Phản ví dụ giúp tạo nhu cầu cho mạch tiếp theo.
- **Chia mạch B+-Tree thành ba câu hỏi — `s03-00`.** Đã phân rã thành tìm khối, chi phí tra cứu và duy trì đường tìm khi chèn. Ba câu hỏi phù hợp với ba nhóm kiến thức.
- **Bổ sung chỉ mục thưa trên bốn khối — `s03-01`.** Đã đưa đường tìm 58583 qua 45565 vào khung phóng. Phương án này tiết kiệm trang và giữ được sự liên tục với ví dụ trước.
- **Sửa ngoại lệ của gốc — `s03-04`.** Câu trực giác đã loại gốc khỏi yêu cầu phân nhánh tối thiểu chung. Đây là sửa đổi đúng về toán học.
- **Bổ sung trạng thái cha tạm — `s03-12`.** Đã có trạng thái năm con và vạch chia ba–hai. Ví dụ Lamport có giá trị hơn đáng kể so với việc chỉ chiếu cây kết quả.
- **Sửa câu hỏi mạch 5 — `s05-00`.** Cách hỏi về kết hợp kết quả mà không đọc lại bản ghi đã khắc phục sự nhập nhằng của cụm “không giao các tập con trỏ”.
- **Bổ sung hành động vào vết trộn — `s05-07`.** Nhãn “2 < 3: tiến i” cho biết sinh viên phải làm gì sau phép so sánh.
- **Thiết kế lại tổng kết — `s06-03`, `s06-03b`.** Đã đưa quét trở lại như một lựa chọn và thêm ba thanh thời gian với vạch một giây. Đây là thay đổi có tác động lớn nhất tới mạch truyện toàn bài.
- **Mở rộng vết đống — `s07-09b`.** Đã có đủ ba lượt thay vì chỉ trạng thái khởi tạo. Việc dành thêm trang cho lời giải là hợp lý.

### 3.2. Những đề xuất mới thực hiện một phần

- **Thước đo xuyên suốt — `s01-05`, `s02-06`, `s03-07`, `s04-01`, `s06-03b`.** Các con số đã liên kết tốt hơn, đặc biệt `s03-07` có cả Katz và `takes`. Tuy nhiên, ngân sách 10 ms mỗi truy vấn chưa được xác nhận sẽ xuất hiện xuyên suốt.
- **Quyết định tìm nhị phân — `s02-04`, `s02-05`.** Đã bổ sung bảng vết với cột “Khối còn xét”. Chưa thấy các phép so sánh cụ thể dẫn tới việc loại từng vùng khối.
- **Phân biệt chép và chuyển — `s03-09`–`s03-13`.** Đã có nhãn và trạng thái trung gian. Còn thiếu sự đối chiếu trực tiếp giữa Kim được chép và Gold được chuyển.
- **Giải thích độ sâu băm — `s04-04`, `s04-04b`.** Đã tách trang định nghĩa khỏi ba bất biến. Tuy nhiên, ví dụ thay số khi hai độ sâu bằng nhau quá đơn giản để giải thích công thức tổng quát.
- **Trường hợp không thể tách — `s04-05`.** Đã có nhánh cùng mã băm dẫn tới thùng tràn. Chưa thấy phản ví dụ Brandt được thể hiện bằng trạng thái thùng cụ thể.
- **Lý do chuyển sang danh sách đảo — `s05-05`, `s05-06`.** Đã đưa ngưỡng \(64m<n_r\) vào kế hoạch. Sinh viên vẫn cần nhìn thấy hai biểu diễn của cùng một tập kết quả và số byte tương ứng.
- **Bài tập băm và đống — `s07-05b`, `s07-09b`.** Đã tăng thời lượng và số trang lời giải. Cần kiểm tra thêm những quyết định sinh viên phải tự đưa ra trước khi được xem kết quả.

### 3.3. Những đề xuất chưa thực hiện hoặc chưa đủ căn cứ xác nhận

- `s01-01`–`s01-05` vẫn giữ nguyên khung mở đầu. Đề xuất đưa tình huống lên sớm đã bị bác. Có thể giữ khung này và cải thiện câu hỏi ở `s01-05`.
- `s03-04`–`s03-07` vẫn trình bày cận chiều cao trước khi hoàn tất thuật toán tra cứu. Tác giả đã quyết định giữ thứ tự nguồn. Hình đường tìm Katz ở `s03-03` giúp giảm bớt khó khăn nhưng cần khai thác rõ hơn.
- `s04-01` chưa xác nhận đưa phản ví dụ truy vấn khoảng lên mặt trang. Nhận xét 12.31 vẫn được xếp vào nội dung phụ.
- `s05-01`–`s05-04` chưa có các hàng bit cụ thể trong tệp được cung cấp.
- `s07-00` vẫn để trống câu hỏi mạch. Đầu ra vẫn được mô tả bằng danh sách lời giải.
- Liên kết mạch 6 sang mạch 7 vẫn chưa xuất hiện trong danh sách liên kết.
- Mục 6 của `storyboard-chung.md` vẫn chưa có danh sách từng trang để kiểm tra toàn bộ kế hoạch.

## 4. Câu hỏi trung tâm và thứ tự các mạch

### 4.1. Nên giữ hai tầng câu hỏi trung tâm — `s01-05`

Bài có hai vấn đề thực sự khác nhau.

Thứ nhất, hệ thống cần tìm một bản ghi đủ nhanh. Đây là vấn đề định lượng, tạo động lực cho mô hình I/O, chỉ mục có thứ tự và băm.

Thứ hai, truy vấn có thể cần một khoảng, nhiều điều kiện hoặc nhiều từ khóa. Đây là vấn đề lựa chọn cách tổ chức và biểu diễn dữ liệu.

Nên viết câu hỏi trên `s01-05` theo hai tầng:

> Một đĩa phải phục vụ 100 lượt tìm theo khóa mỗi giây. Mỗi lượt chỉ có 10 ms thời gian đĩa. Làm thế nào để tìm đúng và kịp?

> Nếu cần tìm một khoảng, phối hợp nhiều điều kiện hoặc tìm theo từ khóa, nên tổ chức dữ liệu thế nào?

Cách đặt này giúp mạch 5 có vị trí rõ ràng trong câu chuyện. Sinh viên sẽ không có cảm giác bài toán đã giải xong bằng băm rồi đột nhiên chuyển sang bitmap.

Cần ghi rõ giả thiết một đĩa phục vụ tuần tự, chỉ xét thời gian I/O.

### 4.2. Giữ thứ tự hiện tại, làm rõ vấn đề dẫn tới từng mạch

Trình tự hiện tại phù hợp với ghi chú và có thể tạo thành một chuỗi lập luận tự nhiên:

1. `s01-05` — Hệ thống đang quá tải.
2. `s02-03`–`s02-07` — Chi phí đến từ đâu và vì sao tìm trực tiếp trên tệp có giới hạn?
3. `s03-01`–`s03-13` — Có thể lưu riêng thông tin chỉ đường và duy trì nó khi dữ liệu tăng không?
4. `s04-01`–`s04-09` — Nếu chỉ tìm một giá trị, có thể tính thẳng địa chỉ cần đọc không?
5. `s05-01`–`s05-09` — Nếu cần phối hợp nhiều kết quả, nên lưu chúng dưới dạng nào?
6. `s06-01`–`s06-05` — Với truy vấn cụ thể, phương án nào phù hợp và giả thiết nào quyết định?
7. `s07-00`–`s07-09b` — Sinh viên có thể tự vận hành và kiểm tra các cấu trúc đó không?

Đầu ra của mỗi mạch nên là một năng lực sinh viên có thể biểu hiện bằng lời hoặc bằng thao tác. Bảng mạch hiện tại nhiều chỗ vẫn liệt kê công thức, tên cấu trúc và số hiệu lời giải.

### 4.3. Giữ nhất quán hai ví dụ xuyên suốt

Đề xuất lần trước vẫn cần được thể hiện rõ hơn trên mặt trang.

- `s02-04`, `s03-03`, `s04-01`, `s05-01` dùng nhãn **“Chạy tay · 12 giảng viên”**.
- `s01-05`, `s02-06`, `s03-07`, `s06-03b` dùng nhãn **“Đánh giá · 400 khối”**.
- `s05-06`, `s05-07`, `s07-09b` dùng nhãn **“Chạy tay · 3 tài liệu”**.

Đặc biệt, `s03-07` phải giúp sinh viên hiểu 16,4 ms và 20,5 ms thuộc hai cây khác nhau. Việc chuyển ví dụ cần có dấu hiệu nhìn thấy được.

## 5. Nhận xét từng mạch và đề xuất trình bày

### Mạch 1 — Mở đầu

**Trang `s01-01`–`s01-05`**

Giữ khung năm trang theo quyết định của tác giả là khả thi. Tuy nhiên, câu hỏi trung tâm ở trang thứ năm phải đủ mạnh để người học nhớ tới cuối bài.

Đề nghị `s01-05` đặt ba con số cạnh nhau bằng chữ lớn:

- Một giây có 1 000 ms.
- 100 lượt tìm cho phép trung bình 10 ms mỗi lượt.
- Quét một lượt mất 44 ms.

Ngay cả khi giữ quyết định không dùng hình ở mạch mở đầu, ba dòng này vẫn tạo được điểm tựa định lượng.

Kết trang bằng câu hỏi:

> Trong 44 ms, bao nhiêu thời gian dành cho truyền dữ liệu và bao nhiêu dành cho định vị?

**Đầu ra cần đạt.** Sinh viên tự giải thích vì sao 44 ms là quá chậm và nêu được mục tiêu cần đạt.

### Mạch 2 — Mô hình chi phí I/O và phép chọn

**Trang `s02-00`, `s02-03`–`s02-07`**

Đây là mạch có tiến bộ đồng đều nhất. Sáu trang hiện đã xác định được đầy đủ chức năng, kể cả `s02-07` từng thiếu trong lần nhận xét trước.

#### Làm nổi bật nghịch lý đọc ít nhưng chậm — `s02-00`, `s02-04`, `s02-05`

Câu hỏi mạch hiện yêu cầu tính hai thời gian. Nên mở bằng câu hỏi dễ dự đoán hơn:

> Đọc ba khối có chắc nhanh hơn đọc bốn khối không?

Sau đó dùng bảng vết `s02-05` để giải thích từng quyết định.

**Hình đề xuất.** Giữ bốn khối ở cùng vị trí như `s02-04`. Ở hàng thứ nhất, khoanh 33456 và làm mờ hai khối đầu vì 76766 lớn hơn mã cuối khối 2. Ở hàng thứ hai, khoanh 76543 và làm mờ thêm khối 3. Ở hàng cuối, khoanh 76766 trong khối 4.

Có một vấn đề sư phạm cần xử lý ngay. Đường tìm nhị phân đi qua khối 2, 3, 4 trông cũng liên tiếp như đường quét. Sinh viên hoàn toàn có lý khi hỏi vì sao lại phải định vị ba lần.

Nên đặt chú thích ngay ở `s02-05`:

> Mô hình tính mỗi lần đọc khối giữa là một lần định vị độc lập.

Nếu giữ nguyên Ví dụ 12.4 của ghi chú, chú thích này đặc biệt cần thiết để phân biệt giả thiết tính chi phí với hình vị trí vật lý.

#### Phản ví dụ và nhu cầu chỉ mục — `s02-07`

Hình mới đã giải quyết tốt nhận xét lần trước. Nên bổ sung một nét đứt nối khối 2 tới khối tràn chứa Verdi 32222 và đánh dấu điểm thuật toán dừng.

Cũng cần làm rõ hai giới hạn riêng biệt:

- Tệp xếp theo mã không bảo đảm tìm nhị phân được theo tên.
- Khối tràn có thể phá vỡ giả thiết về vị trí của bản ghi mới.

Kết bằng câu hỏi:

> Có thể lưu riêng thông tin chỉ đường và cập nhật nó khi chèn bản ghi không?

**Đầu ra cần đạt.** Sinh viên tự tính chi phí, giải thích sự đảo chiều nhanh chậm giữa tệp nhỏ và tệp lớn, đồng thời chỉ ra giả thiết làm tìm nhị phân thất bại.

### Mạch 3 — Chỉ mục có thứ tự và B+-Tree

**Trang `s03-00`–`s03-13`**

Ba câu hỏi nhỏ đã được bổ sung là một cải tiến tốt. Tuy nhiên, đây vẫn là mạch có mật độ kiến thức cao nhất, gồm 14 trang trong 32 phút.

#### Từ bốn khối đến một triệu bản ghi — `s03-01`

Khung phóng chỉ mục thưa đã đúng hướng. Nên để sinh viên đọc ví dụ nhỏ trước khi nhìn cấu trúc lớn.

**Hình đề xuất.** Khung trái gồm bốn mục 10101, 22222, 45565, 76766 đặt trên bốn khối dữ liệu. Khoanh 45565, nối xuống khối 3, rồi khoanh 58583.

Đặt câu hỏi ngắn:

> Vì sao chọn 45565 mà không chọn 76766?

Khung phải trình bày các tầng 10 000 khối, 100 khối, một khối. Ghi rõ ba lần đọc và 14 lần đọc đều **chưa tính khối dữ liệu**.

Nếu còn chỗ, nên lấy lại phép tính chuyển tiếp rất tốt ở đầu mục 2 của `ghi-chu.md`. Trên `takes`, bốn khối chỉ mục đọc liền mất 4,4 ms, đọc đúng một khối dữ liệu mất 4,1 ms, tổng 8,5 ms.

Chi tiết này tạo ra một câu hỏi có giá trị hơn việc giới thiệu cây ngay lập tức:

> Chỉ mục nhỏ đã đủ nhanh. Khi chỉ mục cũng lớn và thường xuyên phải chèn thì sao?

Bảng thuật ngữ ở mục 3 cũng cần chỉnh định nghĩa chỉ mục dày. Theo Định nghĩa 12.10, mỗi **giá trị khóa xuất hiện** có một mục. Cách viết “một mục cho mỗi bản ghi” chỉ tương đương khi khóa không trùng.

#### Cho sinh viên tự chọn nhánh trước khi học cận — `s03-03`–`s03-05`

Vì thứ tự của ghi chú được giữ nguyên, nên dùng chính đường tìm Katz trên `s03-03` để tạo động lực cho chứng minh chiều cao.

Ghi lên ba cạnh dưới nút `[Einstein | Gold]`:

- Trước Einstein.
- Từ Einstein tới trước Gold.
- Từ Gold trở đi.

Yêu cầu sinh viên thử thêm Gold. Trường hợp bằng khóa phân cách giúp kiểm tra xem sinh viên đã hiểu quy tắc rẽ nhánh hay chỉ đang đi theo nét tô đậm.

Trước `s03-04`, đặt câu hỏi:

> Mỗi mức phải đọc thêm một khối. Cây có thể cao tới đâu?

Ở `s03-05`, nên minh họa chứng minh bằng một cây bậc 6, cao ba mức. Gốc có hai con, mỗi nút trong có ít nhất ba con, tạo ít nhất sáu lá, mỗi lá có ít nhất ba khóa. Như vậy cây cần ít nhất 18 khóa.

Ví dụ này giúp sinh viên thấy tại sao phải đếm số khóa tối thiểu trước khi lấy logarit. Cần giữ giả thiết \(n\ge4\) và \(N\ge2\).

#### Phân biệt đường tìm, số kết quả và số khối dữ liệu — `s03-06`–`s03-08`

Hình tìm khoảng hiện đã có ba bước và điểm dừng Mozart. Nên đặt ngay dưới hình ba con số:

**5 nút đã đọc · 4 tên khớp · cận trên 6 nút**

Đánh dấu riêng lá đầu, lá giữa và lá cuối. Lá đầu có Einstein không khớp, lá cuối có Mozart vượt cận. Sinh viên sẽ hiểu vì sao chỉ các lá giữa mới chắc chắn chứa toàn khóa khớp.

Tiếp theo, cần cho thấy việc lấy bản ghi sau khi tìm được khóa.

**Hình đề xuất cho `s03-08`.** Vẽ hai hàng khối dữ liệu bên dưới cùng một chuỗi lá. Hàng trên gom bốn bản ghi khớp vào các khối liền nhau. Hàng dưới đặt chúng ở bốn vị trí rải rác. Dùng nhãn “một lần định vị” và “tới bốn lần định vị”.

Điều này trực tiếp chuẩn bị cho quyết định chọn cấu trúc ở mạch 6.

Câu ở `s03-07` về chi phí theo chiều cao nên sửa thành:

> Mỗi mức cây thêm một lần đọc. Chiều cao tăng chậm khi bảng lớn lên.

Cách diễn đạt hiện tại dễ khiến người học hiểu rằng kích thước bảng hoàn toàn không ảnh hưởng tới chi phí.

#### Khép kín thuật toán chèn — `s03-09`–`s03-13`

Sơ đồ `s03-10` đã có đủ sáu bước. Khi dựng hình cần bảo đảm thứ tự cạnh thật rõ:

1. Chèn khóa vào lá.
2. Nếu số khóa vẫn hợp lệ thì dừng.
3. Nếu vượt giới hạn thì tách lá và đưa khóa lên cha.
4. Chỉ tách nút trong khi cha nhận thêm con và vượt giới hạn.
5. Lặp việc đưa khóa lên trên hoặc tạo gốc mới.

Nhãn “còn chỗ: dừng” nên thay bằng **“không vượt giới hạn: dừng”**. Một nút vừa đầy vẫn hợp lệ, như cha có đúng bốn con sau lần chèn Adams.

Ở `s03-12`, ba khung nên thể hiện đủ các trạng thái sau:

- Lá tạm `[Gold, Katz, Kim, Lamport]`.
- Hai lá `[Gold, Katz]`, `[Kim, Lamport]`. Kim được chép lên cha.
- Cha tạm `[Califieri | Einstein | Gold | Kim]`, chia năm con thành ba và hai. Gold được chuyển lên gốc.

Dùng nét đứt cho Kim, kèm nhãn “vẫn ở lá”. Dùng mũi tên liền cho Gold, kèm nhãn “rời nút trong”.

Ở `s03-13`, dùng chính cây vừa tạo để yêu cầu kiểm tra thứ tự khóa, độ đầy và độ sâu của các lá. Việc này sẽ nối ví dụ với chứng minh tính đúng.

**Đầu ra cần đạt.** Sinh viên tự tìm một khóa, tìm một khoảng, thực hiện phép chèn gây tách lan và phân biệt chi phí đọc chỉ mục với chi phí lấy bản ghi.

### Mạch 4 — Chỉ mục băm

**Trang `s04-00`–`s04-09`**

Việc thêm `s04-04b` là hợp lý. Ba bất biến của băm mở rộng cần được dành đủ thời gian vì chúng quyết định tính đúng của thao tác tra cứu.

#### Giới hạn của lời hứa đọc một khối — `s04-00`, `s04-01`, `s04-09`

Nên điều chỉnh câu hỏi mạch thành:

> Khi nào có thể tính thẳng địa chỉ khối cần đọc? Nếu thùng đầy thì xử lý thế nào?

Tại `s04-01`, dùng ngay hình tám thùng để hỏi thêm:

> Các mã từ 10 000 tới 20 000 nằm ở những thùng nào?

Khoanh 10101 ở thùng 3, 12121 ở thùng 7 và 15151 ở thùng 5. Ba khóa gần nhau về giá trị lại nằm ở ba vị trí rời nhau.

Đây là cách tiết kiệm nhất để đưa Nhận xét 12.31 lên mặt trang mà không thêm trang. Sinh viên sẽ hiểu vì sao vẫn cần B+-Tree sau khi học băm.

Ở `s04-09`, kết luận đọc một thùng phải gắn với hai điều kiện của Mệnh đề 12.30:

- Bảng địa chỉ nằm trong bộ nhớ.
- Thùng cần tra không có chuỗi tràn.

#### Giúp sinh viên tự suy ra số địa chỉ — `s04-04`, `s04-04b`, `s04-07`

Ví dụ hiện tại ở `s04-04b` có hai độ sâu cùng bằng 1. Phép thay số cho kết quả một mục, đúng nhưng chưa giải thích được ý tưởng.

Nên giữ ví dụ đó để kiểm tra trạng thái ban đầu rồi tận dụng hình `s04-07`.

**Hình đề xuất.** Đặt bốn địa chỉ `000`, `001`, `010`, `011` cạnh thùng Mozart. Tô viền bit đầu `0` giống nhau, gạch dưới hai bit còn lại.

Ghi ba chú thích:

- Bảng dùng ba bit.
- Thùng cần một bit.
- Hai bit tự do, bốn địa chỉ.

Từ đó mới nhắc lại \(2^{3-1}=4\).

Câu “\(g_j\) giảm 1: số mục gấp đôi” ở `s04-04b` cần thêm điều kiện giữ \(g\) cố định. Chú thích nội bộ “đồng biến” cũng cần sửa vì số mục giảm khi \(g_j\) tăng, nếu giữ nguyên \(g\).

#### Đối chiếu hai tình huống Gold và Katz — `s04-06`–`s04-08`

Đây vẫn là chỗ cần sửa quan trọng nhất của mạch băm.

Nên đặt hai tình huống cạnh nhau, bằng bảng nhỏ hoặc hai khung cùng bố cục:

- **Gold.** Thùng `10` có Wu và Einstein, đã dùng hết hai bit của bảng. Cần nhân đôi bảng trước khi chia thành `100` và `101`.
- **Katz.** Thùng `11` có Srinivasan và El Said. Bảng đã dùng ba bit, hai địa chỉ `110` và `111` đã tồn tại. Chỉ cần đổi con trỏ và phân phối lại bản ghi.

Ghi mã băm bốn bit dưới từng tên, khoanh bit thứ ba của Einstein `1001`, Wu `1010`, El Said `1100`, Srinivasan và Katz `1111`.

Câu dự đoán `s04-07` nên hỏi đủ hai ý:

> Có phải nhân đôi bảng không? Sau khi tách, Katz nằm ở thùng nào?

Ở `s04-08`, kết thúc bằng Brandt. Cả ba giảng viên cùng khoa Comp. Sci. có cùng mã băm đầy đủ nên thêm bit vẫn không phân biệt được. Vẽ thùng tràn nối sau `[Srinivasan, Katz]`.

Cần phân biệt **trùng tiền tố đang xét** với **trùng toàn bộ mã băm**. Trường hợp đầu còn có thể tách, trường hợp sau phải có luật dừng.

**Đầu ra cần đạt.** Sinh viên quyết định được khi nào chèn trực tiếp, khi nào nhân đôi, khi nào chỉ tách và khi nào phải dùng thùng tràn.

### Mạch 5 — Bitmap Index và chỉ mục đảo

**Trang `s05-00`–`s05-09`**

Câu hỏi mạch đã được sửa đúng hướng. Tuy vậy, đây vẫn là mạch cần hoàn thiện nhiều nhất về khả năng tự kể lại.

Chỉ một trang có SVG không nhất thiết là vấn đề. Bảng bit có thể là hình minh họa hiệu quả hơn nếu các cột được giữ nguyên vị trí và từng thao tác được biểu diễn rõ.

#### Từ hai tập kết quả tới hàng bit — `s05-01`

Nên dùng chính ví dụ nối từ mạch 4. Đánh số 12 cột theo thứ tự bản ghi trong bảng giảng viên.

```text
Bản ghi           123456789012
Finance           010000001000
Lương = 80 000    000000001001
Cùng thỏa         000000001000
```

Khoanh ba cột 2, 9, 12 và đặt tên Wu, Singh, Kim bên dưới.

Sinh viên nhìn thấy Wu chỉ thỏa điều kiện thứ nhất, Kim chỉ thỏa điều kiện thứ hai, Singh thỏa cả hai. Từ đó có thể tự phát hiện ý nghĩa của AND.

#### Giữ nguyên cột qua ba phép toán — `s05-02`–`s05-04`

Tại `s05-02`, hiển thị bốn hàng đầu của ví dụ sau. `s05-03` bổ sung hàng cuối.

```text
Comp. Sci.        100000100010
Physics           000101000000
OR                100101100010
Lương ≥ 80 000    010101001011
AND               000101000010
```

Khoanh cột 4, 6, 11 và ghi Einstein, Gold, Brandt.

Ở `s05-04`, phóng đại cột 4 sau khi xóa Einstein. Cột này có bit 0 ở hàng Comp. Sci., thành 1 sau khi bù, rồi trở về 0 sau khi AND với bitmap tồn tại.

Đó là cơ chế giúp sinh viên tự giải thích vì sao cần \(E\). Chỉ đưa ra đáp án tám bản ghi chưa đủ để truyền đạt ý tưởng này.

#### Từ hàng bit tới chi phí — `s05-05`

Dòng thay số 312 từ đầy và 16 bit còn lại là một cải tiến tốt.

Nên vẽ một từ máy 32 ô, trong đó 12 ô đầu được sử dụng và 20 ô cuối để trống. Bên dưới ghi trường hợp 10 000 bản ghi bằng một dải 312 từ đầy và một từ cuối dùng 16 ô.

Đặt hai kết quả cạnh nhau:

- AND hoặc OR cần 313 phép toán trên từ.
- NOT có kiểm tra tồn tại cần 626 phép toán trên từ, trong trường hợp không có giá trị rỗng.

Ghi rõ đây là chi phí xử lý của CPU. Không thể đem 313 phép toán so trực tiếp với 44 ms đọc đĩa.

#### Giải thích sự xuất hiện của danh sách đảo — `s05-05`, `s05-06`

Đây là liên kết quan trọng nhất còn thiếu trong mạch 5.

Với chính `takes` có 10 000 bản ghi, có thể minh họa ngưỡng đang dùng bằng một ví dụ ngắn hơn đề xuất lần trước.

**Hình đề xuất.** Vẽ một hàng bitmap dài 10 000 bit, chỉ có 100 vị trí được đánh dấu. Bên dưới là danh sách chứa đúng 100 số thứ tự tương ứng.

- Bitmap chiếm 1 250 byte.
- Danh sách 100 định danh, mỗi định danh 64 bit, chiếm 800 byte.

Bỏ qua phần quản lý cấu trúc, danh sách nhỏ hơn khi số vị trí khớp không quá 156.

Như vậy, bất đẳng thức \(64m<n_r\) xuất hiện như kết quả của một phép so sánh dung lượng mà sinh viên đã nhìn thấy. Sau đó mới chuyển sang ba tài liệu để chạy tay thuật toán trộn.

#### Hoàn thiện thuật toán trộn — `s05-06`–`s05-09`

`s05-06` cần trình bày ba tài liệu cạnh ba danh sách:

```text
1   data clean       data    [1, 2]
2   data base        clean   [1, 3]
3   clean base       base    [2, 3]
```

Nối hai lần xuất hiện của `data` tới hai phần tử của `[1, 2]`.

`s05-07` đã có vết phép giao khá tốt. Tại `s05-08`, bổ sung câu giải thích vì sao được bỏ phần tử nhỏ hơn và hai kết quả đối chiếu:

- `data OR base` trả 1, 2, 3.
- `data AND NOT clean` trả 2.

Nếu yêu cầu sinh viên tự thực hiện phép hợp và hiệu, cần ghi thêm cách xử lý phần còn lại khi một danh sách đã hết.

Thời gian 8,2 ms ở `s05-08` chỉ tính đọc hai danh sách liền nhau, chưa tính tra từ điển. Cần ghi rõ để tránh so sánh sai với truy vấn điểm trên B+-Tree.

Cuối `s05-09`, dùng ba danh sách vừa lập và đặt câu hỏi:

> Tài liệu nào chứa ít nhất hai trong ba từ? Nếu có hàng trăm từ, mỗi danh sách cần đóng góp phần tử nào để tiếp tục trộn?

Đánh dấu đây là bài toán sẽ giải trong phần bài tập trên lớp.

**Đầu ra cần đạt.** Sinh viên tự dựng bitmap và danh sách đảo, thực hiện các phép toán, giải thích khi nào mỗi biểu diễn có lợi và phân biệt chi phí tính toán với chi phí đọc đĩa.

### Mạch 6 — Tổng kết và chọn cấu trúc

**Trang `s06-00`–`s06-05` và các trang cuối mạch**

Hai hình mới đã nâng chất lượng phần kết. Tuy nhiên, 10 trang trong 13 phút là khá dày, nhất là khi còn bảng thuật toán, bài tập tổng hợp, bài tập về nhà và tài liệu tham khảo.

#### Biến bảng tổng kết thành bài kiểm tra lựa chọn — `s06-01`, `s06-02`

Nên cho sinh viên gặp truy vấn trước khi đọc tên cấu trúc.

Có thể dùng ba tình huống trong mục 5 của ghi chú:

1. Tìm một đăng ký có khóa chính cho trước.
2. Tìm mọi đăng ký của một sinh viên.
3. Tìm các đăng ký thỏa đồng thời điều kiện học kỳ và điểm.

Với mỗi tình huống, yêu cầu sinh viên chọn cấu trúc và nêu một giả thiết làm lựa chọn đó kém hiệu quả.

Tình huống thứ hai đặc biệt quan trọng. Điều kiện bằng trên `ID` có thể khớp nhiều bản ghi. Khi `ID` là phần đầu của khóa ghép, bài toán trở thành tìm một khoảng trên cây.

#### Sơ đồ lựa chọn cần thể hiện các phương án cạnh tranh — `s06-03`

Việc đổi gốc sơ đồ thành “loại truy vấn” là đúng. Tuy nhiên, nếu mỗi nhánh chỉ dẫn tới một tên cấu trúc thì sinh viên có thể hiểu rằng mỗi loại truy vấn chỉ có một đáp án.

Nên thể hiện năm nhánh theo nhu cầu:

- Một khóa duy nhất — B+-Tree hoặc băm.
- Một khoảng khóa — B+-Tree, xét tính phân cụm.
- Nhiều điều kiện trên thuộc tính ít giá trị — bitmap.
- Từ khóa — chỉ mục đảo.
- Khớp phần lớn bảng — cân nhắc quét.

Ở nhánh truy vấn điểm, ghi thêm điều kiện về bộ đệm và tràn thùng.

Ở nhánh khoảng, nên dùng phản ví dụ của Nhận xét 12.19. Với cây không phân cụm cao bốn mức, các khóa khớp nằm trên một lá và mỗi bản ghi cần một lần đọc riêng, lấy sáu bản ghi mất 41 ms, lấy bảy bản ghi mất 45,1 ms, trong khi quét mất 44 ms.

Đây là ví dụ có sức thuyết phục về việc một thay đổi rất nhỏ của dữ liệu có thể làm thay đổi quyết định.

#### Khép lại tình huống mở đầu — `s06-03b`

Ba thanh thời gian hiện tại là lựa chọn tốt. Nên bổ sung thời gian một lượt ngay trên mỗi thanh:

- Quét, 44 ms mỗi lượt, tổng 4 400 ms.
- Cây chưa giữ nút trong bộ nhớ, 20,5 ms mỗi lượt, tổng 2 050 ms.
- Cây giữ ba mức trên, 8,2 ms mỗi lượt, tổng 820 ms.

Giữ vạch 1 000 ms và nhấn mạnh rằng chỉ phương án thứ ba trong hình đáp ứng yêu cầu.

Có thể kết bằng một câu hỏi phản biện:

> Nếu bộ nhớ giữ được cả bảng khoảng 1,6 MB thì còn phải đọc đĩa cho từng lượt tìm không?

Câu hỏi này giúp sinh viên nhận ra giới hạn của mô hình vừa học.

**Đầu ra cần đạt.** Sinh viên chọn được cấu trúc, ước lượng chi phí đúng đơn vị và nêu được điều kiện khiến quyết định cần thay đổi.

### Mạch 7 — Bài tập trên lớp

**Trang `s07-00`–`s07-09b`**

Việc tăng từ 10 lên 12 trang là hợp lý nếu hai trang bổ sung được dùng để giải thích trạng thái trung gian.

Điểm chưa sửa từ lần trước là bảng mạch vẫn thiếu câu hỏi chung. Nên dùng:

> Khi dữ liệu thay đổi, em có thể tự chạy thuật toán và kiểm tra kết quả bằng cách nào?

- `s07-02`, `s07-03` nên yêu cầu chỉ ra lần chèn nào gây tách, khóa nào được chép, khóa nào được chuyển và cách kiểm tra mọi lá có cùng độ sâu.
- `s07-05b` nên đánh dấu những địa chỉ thay đổi giữa hai trạng thái, đồng thời yêu cầu sinh viên giải thích tại sao phải hoặc không phải nhân đôi bảng.
- `s07-09`, `s07-09b` nên nêu rõ mỗi danh sách còn dữ liệu đóng góp đúng một phần tử nhỏ nhất chưa xử lý. Đây là ý tưởng nối vết chạy với chứng minh tính đúng và chi phí.

Vết đống mới có một hạn chế nhỏ. Cả ba định danh đều xuất hiện đúng hai lần nên đều được xuất. Sinh viên chưa quan sát được trường hợp phải loại.

Có thể thêm câu hỏi kiểm tra ngay trên `s07-09b`:

> Nếu yêu cầu cả ba từ cùng xuất hiện, kết quả nào còn lại?

Không cần thay đổi hình. Với dữ liệu hiện tại, kết quả rỗng.

Khi giải thích chi phí, nối việc vun đống ban đầu với \(O(q)\). Mỗi phần tử được lấy ra một lần, có thể đưa phần tử kế tiếp vào một đống chứa nhiều nhất \(q\) phần tử, từ đó xuất hiện \(O(T\log q)\).

Nội dung cụ thể của Bài tập 12.13 chưa có trong phần mặt trang được cung cấp nên chưa đủ căn cứ nhận xét chi tiết.

## 6. Liên kết giữa các mạch

### 1 → 2 — `s01-05`, `s02-00`, `s02-03`

**Tốt.** Con số 44 ms ở phần mở đầu được phân tích thành hai thành phần ở mạch 2.

Chỉ cần bổ sung ngân sách 10 ms để người học biết mình đang cố giảm chi phí tới mức nào.

### 2 → 3 — `s02-06`, `s02-07`, `s03-00`, `s03-01`

**Đã tiến bộ rõ rệt.** Phản ví dụ khối tràn và khung chỉ mục thưa tạo ra hai đầu của một liên kết có ý nghĩa.

Cần nói thêm rằng chỉ mục nhiều mức tĩnh cũng gặp vấn đề khi chèn. Khi đó sinh viên hiểu vì sao phải tiếp tục học B+-Tree sau khi đã thấy chỉ mục nhiều mức tìm rất nhanh.

### 3 → 4 — `s03-13`, `s04-00`, `s04-01`

**Hợp lý nhưng cần nhắc lại chi phí.** Cuối mạch 3, sinh viên vừa tập trung vào tách nút và tính đúng. Nên đưa trở lại con số 20,5 ms của `takes` ngay đầu mạch 4.

> Nếu chỉ tìm một khóa, có thể tính thẳng nơi cần đọc thay vì đi qua bốn mức cây không?

Sau đó dùng truy vấn khoảng ở `s04-01` để cho thấy điều gì bị mất khi bỏ thứ tự.

### 4 → 5 — `s04-09`, `s05-00`, `s05-01`

**Đã sửa đúng về câu hỏi, còn thiếu bước chuyển trực quan.**

Giữ hai tập kết quả ở cuối mạch 4:

- Finance gồm Wu và Singh.
- Lương 80 000 gồm Singh và Kim.

Sang `s05-01`, chuyển hai tập này thành hai hàng bit, giữ nguyên tên và số thứ tự bản ghi.

Cần nói rõ đang xét hai chỉ mục đơn thuộc tính. Tránh tạo ấn tượng rằng cây và bảng băm về bản chất chỉ xử lý được một điều kiện.

### 5 → 6 — `s05-09`, `s06-00`, `s06-03`

**Cần khép câu hỏi đang mở.** Thuật toán dùng đống được chuyển sang bài tập là quyết định hợp lý. Tuy nhiên, `s05-09` cần thông báo rõ nơi bài toán sẽ được giải.

Sau đó chuyển tới câu hỏi tổng kết:

> Khi nào cần giữ thứ tự khóa, khi nào cần tính địa chỉ, khi nào chỉ cần lưu những vị trí thỏa điều kiện?

### 6 → 7 — `s06-03b`, `s06-05`, `s07-00`

**Vẫn thiếu trong kế hoạch liên kết.**

Nên bổ sung một bước chuyển từ lựa chọn sang kiểm chứng. Nếu lựa chọn cây vì tin rằng cây vẫn cân bằng sau chèn, bài tập yêu cầu tự chèn và kiểm tra. Nếu lựa chọn băm vì tin rằng có thể tra đúng thùng, bài tập yêu cầu tự kiểm tra tiền tố và con trỏ.

Cách này giúp phần bài tập trở thành đoạn kết của câu chuyện toàn bài.

## 7. Danh sách trang, thời lượng và ưu tiên sửa

### 7.1. Kiểm tra kế hoạch trang

Tổng số trang và thời lượng trong bảng mạch hiện cộng đúng:

- Phần giảng có 55 trang trong 120 phút.
- Phần bài tập có 12 trang trong 60 phút.
- Tổng cộng 67 trang trong 180 phút.

Mạch 2 đã giải quyết được vướng mắc của bản trước. Sáu trang gồm `s02-00`, `s02-03`–`s02-07`. Việc bỏ số `s02-01`, `s02-02`, `s04-02` có giải thích rõ, không cần đánh số lại.

Hai trang dự phòng đã được sử dụng hợp lý cho `s04-04b` và `s06-03b`. Không đề nghị tăng thêm số trang giảng.

Tuy nhiên, **danh sách 67 trang chưa thực sự có trong tệp được cung cấp**. Cần bổ sung tối thiểu mã, tiêu đề, câu hỏi hoặc chức năng, nội dung mặt trang và đầu ra của từng trang. Việc này đặc biệt cần thiết để kiểm tra mạch mở đầu, các trang bitmap, các trang cuối tổng kết và thứ tự đề bài – lời giải của recitation.

### 7.2. Ưu tiên 1 — Những chỗ cản trở sinh viên tự kể lại

1. `s01-05`, `s06-03b` — Thống nhất mục tiêu 10 ms mỗi truy vấn và kết luận phương án nào đáp ứng.
2. `s02-05` — Hiển thị lý do loại từng vùng khối và giả thiết tính một lần định vị cho mỗi lần đọc khối giữa.
3. `s03-03`, `s03-12` — Làm rõ quy tắc chọn nhánh, khóa chép lên và khóa chuyển lên.
4. `s04-04b`, `s04-06`–`s04-08` — Minh họa bit tự do và đối chiếu lần chèn Gold với Katz.
5. `s05-01`–`s05-04` — Xác định đầy đủ bảng bit, tên bản ghi, cột kết quả và vai trò của bitmap tồn tại.
6. `s05-05`, `s05-06` — So sánh dung lượng bitmap với danh sách chứa cùng tập kết quả.
7. `s07-09`, `s07-09b` — Gắn từng lượt của đống với quy tắc lấy ra, đếm và bổ sung phần tử.

### 7.3. Ưu tiên 2 — Những chỗ có nguy cơ hiểu sai kiến thức

- `s03-01` — Phân biệt mục cho mỗi giá trị khóa với mục cho mỗi bản ghi.
- `s03-04`, `s03-05` — Giữ đủ giả thiết của định lý chiều cao.
- `s03-08` — Tách số nút chỉ mục, số khóa khớp và số khối dữ liệu.
- `s03-10` — Phân biệt nút vừa đầy với nút vượt sức chứa.
- `s04-05`, `s04-09` — Phân biệt trùng tiền tố với trùng toàn bộ mã băm, nêu điều kiện đọc một thùng.
- `s05-05`, `s05-08` — Phân biệt số phép toán trên từ máy, số phép so sánh và thời gian I/O.
- `s06-03` — Thể hiện một truy vấn có thể có nhiều phương án và lựa chọn phụ thuộc giả thiết.

### 7.4. Ưu tiên 3 — Hoàn thiện nhịp trình bày

Giữ bốn cặp dự đoán – lời giải liên tiếp ở `s02-04`, `s03-11`, `s04-07`, `s05-02`. Mỗi câu dự đoán nên yêu cầu cả kết quả và lý do lựa chọn.

Với 18 trong 22 trang có hình đang vượt mức chữ mục tiêu, nên ưu tiên thay chú thích mô tả bằng dấu hiệu trực quan. Gạch bỏ khối đã loại, khoanh bit phân chia, đánh dấu khóa được chuyển, giữ cố định các cột bitmap. Những thao tác này có giá trị hơn việc bổ sung nhiều câu giải thích bên cạnh hình.

## 8. Đánh giá

Bản sửa đã cải thiện đáng kể mạch dẫn dắt, hình quá trình và phần kết. Điểm mạnh nhất hiện nay là người học có thể theo dõi một vấn đề định lượng từ mô hình chi phí đến quyết định sử dụng bộ đệm.

Để đạt mức 9 trở lên ở các tiêu chí cốt lõi, cần hoàn thiện những bước giúp sinh viên **tự quyết định thao tác tiếp theo và tự giải thích vì sao thao tác ấy đúng**. Điểm dưới đây đánh giá kế hoạch chung đã cung cấp, có tính đến giới hạn do chưa có mặt trang chi tiết.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

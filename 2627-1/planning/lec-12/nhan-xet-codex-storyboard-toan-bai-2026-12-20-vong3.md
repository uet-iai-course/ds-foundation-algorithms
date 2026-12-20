# Nhận xét của Codex: storyboard toàn bài "toàn bài", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-toan-bai-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Phạm vi đánh giá.* Tệp `storyboard-chung.md` kết thúc ở lời dẫn mục 6 “Từng trang”, chưa có mục “Mặt trang” của từng trang. Vì vậy, phần kể lại dưới đây chỉ sử dụng nội dung được xác định sẽ hiển thị trong bảng công thức ở mục 4 và kế hoạch hình ở mục 5. Tôi không dùng bảng mạch, ghi chú diễn giả hoặc `ghi-chu.md` để điền những bước còn thiếu.

Mã trang được viết gọn theo storyboard, chẳng hạn `s03-06` tương ứng với `lec12-s03-06`.

### 1.1. Ý đồ của bài

Em hiểu rằng tìm dữ liệu trên đĩa có thể rất chậm vì mỗi lần định vị tốn thời gian bằng nhiều lần truyền dữ liệu. Bài học đi từ việc so sánh hai cách tìm trên tệp, xây dựng các cấu trúc giúp tìm nhanh hơn, đến việc chọn cấu trúc phù hợp với từng loại truy vấn và kiểm tra xem hệ thống có đáp ứng được yêu cầu một giây hay không. Yêu cầu cụ thể ngay từ đầu và thời gian được phép dùng cho mỗi truy vấn **không rút ra được từ trang chiếu** (`s01-05`).

### 1.2. Các phương pháp và thuật toán

#### Quét tuyến tính — `s02-03`–`s02-06`

**Ý tưởng.** Đưa đầu đọc tới đầu tệp một lần rồi đọc lần lượt các khối nằm liền nhau.

Em đọc khối thứ nhất, kiểm tra các mã, tiếp tục sang khối thứ hai, thứ ba và thứ tư. Em tìm thấy 76766 ở khối cuối. Cách này tìm được bản ghi vì em đã kiểm tra toàn bộ những nơi có thể chứa nó.

Đây là cách đầu tiên để so sánh với các cách sau. Ưu điểm của nó là chỉ phải định vị một lần.

#### Tìm nhị phân trên khối — `s02-04`–`s02-07`

**Ý tưởng.** Khi tệp đã xếp theo mã, đọc khối giữa để loại bớt những khối không thể chứa mã cần tìm.

Em thấy đường tìm 76766 đi qua khối 2, khối 3 rồi khối 4. Sau mỗi lần đọc, số khối còn phải xét giảm đi. Trên tệp lớn, em chỉ phải đọc tối đa chín khối trong số 400 khối.

So với quét, em đọc ít khối hơn nhưng có thể phải định vị nhiều hơn. Vì vậy, trên tệp nhỏ, cách này lại chậm hơn.

Hình tìm 32222 giúp em hiểu rằng một bản ghi được đưa vào khối tràn có thể khiến thuật toán kết luận sai.

Quy tắc so sánh cụ thể để quyết định bỏ nửa trái hay nửa phải, và lý do ba khối 2, 3, 4 nằm cạnh nhau vẫn bị tính ba lần định vị **không rút ra được từ trang chiếu** (`s02-04`, `s02-05`).

#### Chỉ mục dày, chỉ mục thưa và chỉ mục nhiều mức — `s03-01`

**Ý tưởng.** Lưu một bảng chỉ đường riêng để tìm khối cần đọc.

Em nhìn các mã đầu khối, chọn mã lớn nhất không vượt quá 58583. Mã đó là 45565, dẫn em tới khối 3 và em tìm được 58583.

Khi bảng chỉ đường cũng quá lớn, em lập thêm bảng chỉ đường cho chính nó. Em bắt đầu từ mức nhỏ nhất rồi đi xuống, mỗi mức đọc một khối. Với một triệu bản ghi, em chỉ đọc ba khối chỉ mục thay cho 14 lần tìm nhị phân trên chỉ mục.

Khác với phương pháp trước, em đã lưu thêm thông tin để tránh phải liên tục tìm kiếm trên một tệp lớn.

Vì sao chỉ mục thưa đòi hỏi tệp phải xếp theo cùng khóa, chỉ mục dày xử lý khóa trùng thế nào và tại sao chỉ mục nhiều mức cần được thay bằng cây khi có nhiều lần chèn **không rút ra được từ trang chiếu** (`s03-01`, `s03-02`).

#### Tìm một khóa trên B+-Tree — `s03-02`–`s03-07`

**Ý tưởng.** Dùng các khóa phân cách để chọn một nhánh ở mỗi mức cho tới khi gặp lá chứa khóa cần tìm.

Em đi từ gốc theo đường đánh số tới nút trong, tới lá có Gold, Katz, Kim, rồi theo con trỏ của Katz tới khối dữ liệu 3. Em đọc ba nút chỉ mục và một khối dữ liệu.

Cách này nhanh vì mỗi mức chỉ cần đọc một nút. Cây có nhiều nhánh nên số mức tăng chậm khi số bản ghi tăng.

Hình cho em theo dõi được đường tìm Katz. Tuy nhiên, nếu thay Katz bằng Gold hoặc một tên chưa có trong cây, quy tắc tự chọn con và cách kết luận không tìm thấy **không rút ra được từ trang chiếu** (`s03-02`, `s03-03`).

#### Tìm một khoảng trên B+-Tree — `s03-06`, `s03-08`

**Ý tưởng.** Tìm điểm bắt đầu một lần rồi đi dọc các lá đã xếp thứ tự.

Em tìm lá có thể chứa El Said, bỏ qua các tên đứng trước El Said, lấy các tên phù hợp và sang lá kế tiếp. Em tiếp tục đến khi gặp Mozart, vì Mozart đã vượt quá Kim.

Lá đầu đóng góp một tên, lá giữa đóng góp ba tên, lá cuối không đóng góp tên nào. Tổng cộng có bốn tên phù hợp.

Khác với tìm một khóa, em không phải quay lại gốc cho từng tên. Các lá đã nối theo thứ tự bảo đảm em không bỏ sót tên nằm trong khoảng.

Sau khi có bốn con trỏ, em còn phải đọc bao nhiêu khối chứa bản ghi thực sự **không rút ra được từ trang chiếu** (`s03-08`).

#### Chèn vào B+-Tree — `s03-09`–`s03-13`

**Ý tưởng.** Khi một nút vượt sức chứa, chia nó thành hai nút và cập nhật nút cha.

Em tìm lá cần chèn rồi thêm khóa theo thứ tự. Nếu lá vẫn hợp lệ thì dừng. Nếu lá quá đầy thì chia lá, chép một khóa lên cha. Nếu cha cũng vượt giới hạn thì tiếp tục chia nút trong và đưa khóa lên mức trên. Nếu phải chia gốc thì tạo gốc mới.

Khi chèn Adams, em thấy lá cũ được chia thành hai lá và Califieri được chép lên. Khi chèn Lamport, cha có tạm thời năm con, được chia thành nhóm ba con và nhóm hai con, rồi Gold xuất hiện ở gốc.

Cách này giúp cây tiếp tục có các nút vừa với khối đĩa khi dữ liệu tăng.

Em vẫn chưa tự giải thích được vì sao chọn Kim để chép, Gold để chuyển, khóa nào còn ở nút cũ và vì sao không có lá nào trở nên sâu hơn các lá khác. Những điều này **không rút ra được từ trang chiếu** (`s03-10`, `s03-12`, `s03-13`).

#### Băm tĩnh — `s04-01`

**Ý tưởng.** Tính trực tiếp số hiệu thùng từ khóa cần tìm.

Em cộng các chữ số của mã, lấy phần dư khi chia cho tám rồi đọc thùng tương ứng. Với 22222, em chỉ đọc một khối. Với 98345, em phải đọc thùng 5 rồi đi theo đường nối tới thùng tràn.

Các bản ghi có cùng kết quả băm được đưa về cùng một chuỗi thùng nên em biết phải tìm ở đâu.

Khác với B+-Tree, em không cần đi từ gốc qua nhiều mức. Tuy nhiên, hình cho thấy có thùng còn trống trong khi một thùng khác lại bị tràn.

Cách chèn tổng quát khi thùng đầy và lý do băm không thuận lợi cho truy vấn khoảng **không rút ra được từ trang chiếu** (`s04-01`).

#### Băm mở rộng — `s04-03`–`s04-09`

**Ý tưởng.** Dùng thêm từng bit của mã băm để chia riêng thùng bị đầy.

Em dùng các bit đầu để tra bảng địa chỉ và tìm thùng. Nếu thùng còn chỗ thì chèn. Nếu đầy, em kiểm tra xem các mã có còn phân biệt được hay không. Khi chỉ có một mục bảng trỏ tới thùng, em nhân đôi bảng trước khi tách. Sau khi tách, em thử chèn lại.

Hình Einstein cho em thấy bảng được nhân đôi trước, hai địa chỉ vẫn cùng trỏ tới thùng cũ, sau đó các bản ghi mới được chia ra. Hình Katz cho thấy hai địa chỉ đã có sẵn có thể được dùng để chia thùng mà không cần tăng kích thước bảng.

Khác với băm tĩnh, em có thể mở rộng từng phần của cấu trúc khi dữ liệu tăng.

Em chưa tự giải thích được vì sao lần chèn Gold làm bảng tăng lên tám mục, còn Katz thì không, hoặc tại sao thêm Brandt lại không thể giải quyết bằng cách tách tiếp. Những điều này **không rút ra được từ trang chiếu** (`s04-05`–`s04-08`).

#### Bitmap Index và các phép AND, OR, NOT — `s05-01`–`s05-05`

**Ý tưởng.** Biểu diễn những bản ghi thỏa một điều kiện bằng một hàng bit để kết hợp nhiều điều kiện cùng lúc.

Em hiểu rằng AND giữ những vị trí cùng thỏa, OR giữ những vị trí thỏa ít nhất một điều kiện, còn NOT cần đảo bit rồi kết hợp với một hàng khác ký hiệu là E.

Khác với việc tìm từng bản ghi, một phép toán có thể xử lý nhiều vị trí trong một từ máy.

Tuy nhiên, em chưa có đủ thông tin để tự dựng một hàng bit từ bảng giảng viên, chạy ba truy vấn, xác định tên người được chọn và giải thích vì sao phải dùng E sau khi xóa một bản ghi. Những bước này **không rút ra được từ trang chiếu** (`s05-01`–`s05-04`).

#### Chỉ mục đảo và trộn hai danh sách — `s05-06`–`s05-08`

**Ý tưởng.** Lưu danh sách tài liệu chứa từng từ rồi duyệt đồng thời các danh sách đã xếp.

Em đặt hai con trỏ ở đầu danh sách `data` và `clean`. Hai bên cùng có số 1 nên em xuất 1 và tiến cả hai. Sau đó một bên là 2, bên kia là 3. Em bỏ qua 2 vì bên kia đã tới 3. Danh sách thứ nhất hết nên em dừng.

Em tìm được tài liệu 1 chứa cả hai từ. Các danh sách tăng dần giúp em biết phần tử nào không còn khả năng khớp.

Khác với bitmap, em làm việc với các số hiệu xuất hiện trong danh sách. Vì sao biểu diễn này tiết kiệm hơn khi kết quả thưa, cách lập danh sách từ tài liệu ban đầu và cách chạy phép hợp, phép hiệu **không rút ra được từ trang chiếu** (`s05-05`, `s05-06`, `s05-08`).

#### Tìm tài liệu chứa ít nhất k trong q từ khóa — `s05-09`, `s07-08`–`s07-09b`

**Ý tưởng.** Dùng đống để lần lượt lấy định danh nhỏ nhất và đếm xem nó xuất hiện trong bao nhiêu danh sách.

Em thấy lượt đầu lấy hai số 1 rồi bổ sung các phần tử tiếp theo. Lượt sau lấy hai số 2, cuối cùng lấy hai số 3. Với yêu cầu xuất hiện ít nhất hai lần, kết quả gồm cả ba tài liệu.

Cách này mở rộng việc trộn hai danh sách sang nhiều danh sách.

Vì sao mỗi danh sách chỉ cần đóng góp một phần tử, khi nào phải bổ sung phần tử tiếp theo, và trường hợp định danh bị loại vì không đủ số lần xuất hiện **không rút ra được từ trang chiếu** (`s07-09`, `s07-09b`).

#### Chọn cấu trúc và sử dụng bộ đệm — `s06-03`, `s06-03b`

**Ý tưởng.** Xem truy vấn cần gì, kiểm tra điều kiện sử dụng từng cấu trúc rồi so chi phí với thời gian cho phép.

Em có thể cân nhắc cây hoặc băm khi tìm một khóa, dùng cây khi tìm khoảng và cân nhắc quét khi phần lớn dữ liệu đều khớp.

Trên hình cuối, em thấy quét mất 4 400 ms, cây với bộ đệm rỗng mất 2 050 ms. Khi giữ ba mức trên của cây trong bộ nhớ, mỗi lần tìm chỉ còn đọc hai khối, tổng thời gian giảm xuống 820 ms và nằm dưới vạch một giây.

Em hiểu rằng cùng một cây có thể cho kết quả rất khác tùy những gì đã nằm trong bộ nhớ. Nhưng tại sao trong tình huống này chọn cây có bộ đệm sau khi vừa học băm có thể đọc một thùng **không rút ra được từ trang chiếu** (`s04-09`, `s06-03`, `s06-03b`).

### 1.3. Em hiểu các công thức chính như thế nào?

#### Chi phí I/O — `s02-03`

\[
b\,t_T+S\,t_S
\]

- \(b\) là số khối phải truyền, \(t_T\) là thời gian truyền một khối.
- \(S\) là số lần định vị, \(t_S\) là thời gian một lần định vị.

Em nhân số lần với thời gian mỗi lần rồi cộng hai phần. Đọc 400 khối liền nhau mất 40 ms truyền và 4 ms định vị. Nếu phải định vị 400 lần, riêng phần định vị đã mất 1 600 ms.

Em dùng kết quả để biết nên cố giảm số khối đọc hay số lần định vị.

#### Quét và tìm nhị phân — `s02-05`, `s02-06`

\[
t_S+b_r t_T
\]

Quét cần định vị một lần rồi truyền toàn bộ số khối của bảng.

\[
(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Phần đầu đếm số vòng nhiều nhất khi liên tục chia đôi số khối còn xét. Mỗi vòng phải định vị và truyền một khối.

Với 400 khối, tìm nhị phân tiết kiệm 39,1 ms truyền nhưng tốn thêm 32 ms định vị, nên nhanh hơn 7,1 ms. Với bốn khối, tiền định vị tăng thêm 8 ms trong khi chỉ tiết kiệm 0,1 ms truyền.

Em hiểu được tại sao thứ tự nhanh chậm đảo ngược giữa hai ví dụ.

#### Cận chiều cao B+-Tree — `s03-04`, `s03-05`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

\(N\) là tổng số khóa ở lá. \(n\) cho biết sức chứa con trỏ của nút. Ngoài gốc, mỗi nút trong có ít nhất một số nhánh bằng một nửa sức chứa, làm tròn lên.

Cây càng phân nhánh nhiều thì càng ít mức để chứa cùng số khóa. Với 12 khóa và bậc 4, cận là bốn mức, còn cây trong hình có ba mức.

Vì sao đếm số con tối thiểu lại đủ để chứng minh chính xác cận này, và các giả thiết để áp dụng định lý **không rút ra được từ trang chiếu** (`s03-04`, `s03-05`).

#### Chi phí tìm một khóa — `s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Em đọc một nút ở mỗi mức của cây, sau đó đọc thêm một khối dữ liệu. Mỗi lần đọc tốn thời gian định vị và truyền.

Cây tìm Katz có ba mức nên mất 16,4 ms. Cây trên `takes` có bốn mức nên mất 20,5 ms. Em dùng kết quả để so với 36,9 ms của tìm nhị phân.

#### Cận số nút đọc khi tìm khoảng — `s03-08`

\[
h_i+\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

- Phần đầu tính đường từ gốc tới lá đầu.
- \(m\) là số khóa khớp.
- Mẫu số là số khóa tối thiểu của một lá ở giữa. Chia số khóa khớp cho số này cho biết có nhiều nhất bao nhiêu lá giữa.
- Số một cuối cùng dành cho lá cuối.

Em thấy bốn khóa khớp phân bố thành một, ba và không. Có hai nút trong và ba lá đã đọc, tổng cộng năm nút, không vượt quá cận sáu nút.

Cách chuyển số nút này thành tổng thời gian lấy đủ bản ghi khi dữ liệu nằm liền nhau hoặc rải rác **không rút ra được từ trang chiếu** (`s03-08`).

#### Chi phí băm tĩnh — `s04-01`

\[
(1+c)(t_S+t_T)
\]

Một là thùng chính, \(c\) là số thùng tràn phải đọc thêm. Mỗi thùng cần một lần định vị và truyền.

Tìm 98345 phải đọc hai thùng nên mất 8,2 ms. Em hiểu rằng một hàm băm dẫn tới chuỗi tràn dài sẽ làm mất lợi thế đọc ít khối.

#### Số mục bảng địa chỉ cùng trỏ tới một thùng — `s04-04`, `s04-04b`, `s04-07`

\[
2^{g-g_j}
\]

\(g\) cho biết bảng dùng bao nhiêu bit đầu, \(g_j\) cho biết bao nhiêu bit đầu đã đủ để xác định thùng.

Em thấy khi hai độ sâu bằng nhau thì chỉ có một mục. Ở hình sau, thùng Mozart có bốn mũi tên trỏ tới.

Lý do hiệu hai độ sâu chính là số bit được thay đổi tự do, và cách dùng kết quả để quyết định nhân đôi hay chỉ tách thùng **không rút ra được từ trang chiếu** (`s04-04b`, `s04-07`).

#### Chi phí bitmap — `s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil,\qquad
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Em chia số bản ghi cho số bit mà một từ máy xử lý được. Nếu còn dư, em cần thêm một từ.

Với 10 000 bản ghi và từ 32 bit, có 312 từ đầy và một từ chứa 16 bit còn lại. AND hoặc OR cần 313 phép toán. NOT cần đảo rồi AND với E nên cần 626 phép toán.

Công thức \(64m<n_r\) cho mốc 156 bản ghi, nhưng đại lượng 64 đo gì và vì sao kết quả cho phép lựa chọn giữa hai cách lưu **không rút ra được từ trang chiếu** (`s05-05`, `s05-06`).

#### Chi phí trộn hai danh sách đảo — `s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Có hai danh sách nên cần hai lần định vị. Sau đó truyền số khối của cả hai danh sách. Khi mỗi danh sách có một khối, tổng thời gian là 8,2 ms.

Số phép so sánh không vượt quá tổng độ dài hai danh sách vì mỗi lần so sánh làm ít nhất một con trỏ tiến lên.

Em chưa biết thời gian trên có bao gồm việc tìm địa chỉ hai danh sách hay lấy tài liệu kết quả hay không. Điều này **không rút ra được từ trang chiếu** (`s05-08`).

#### Ngưỡng chọn cây hay quét — `s06-03`

\[
(4+m)\cdot4{,}1\le44
\iff m\le6
\]

Em hiểu có bốn lần đọc liên quan tới cây, thêm số lần đọc phụ thuộc vào số bản ghi khớp, mỗi lần mất 4,1 ms. Em so tổng đó với 44 ms của quét.

Vì sao mỗi bản ghi khớp lại cần một lần đọc riêng, và khi nào mốc sáu bản ghi còn đúng **không rút ra được từ trang chiếu** (`s03-08`, `s06-03`).

#### Chi phí trộn bằng đống — `s07-09b`

\[
O(q)+O(T\log q)
\]

Em thấy có một phần chi phí ban đầu và một phần phụ thuộc tổng số phần tử được xử lý.

Mối liên hệ giữa từng số hạng với thao tác vun đống, lấy phần tử nhỏ nhất, bổ sung phần tử kế tiếp và giới hạn kích thước đống **không rút ra được từ trang chiếu** (`s07-08`, `s07-09b`).

---

## 2. Đánh giá chung sau chỉnh sửa

**Nên giữ thứ tự bảy mạch hiện tại.** Bản sửa đã tiến bộ rõ rệt về cách nối ví dụ với chi phí, đặc biệt ở phép tìm nhị phân, truy vấn khoảng trên cây và băm mở rộng.

Ba cải tiến có giá trị nhất của vòng này là:

- `s02-06` giải thích được bằng số vì sao đọc ít khối hơn có lúc nhanh hơn, có lúc chậm hơn.
- `s03-06`, `s03-08` đã phân biệt số kết quả, số nút thực sự đọc và cận trên số nút.
- `s04-06` đã bổ sung trạng thái trung gian khi chèn Einstein, giúp người học phân biệt việc nhân đôi bảng địa chỉ với việc chia dữ liệu trong thùng.

Ở cấp độ toàn bài, việc bổ sung câu hỏi mạch 7 và liên kết từ mạch 6 sang mạch 7 cũng khắc phục được hai thiếu sót cụ thể của lần trước.

**Điểm yếu lớn nhất còn lại là khoảng cách giữa nhìn được một ví dụ và tự quyết định được bước tiếp theo.** Khoảng cách này xuất hiện rõ ở quy tắc chọn con của B+-Tree, quyết định tách thùng, cách dựng bitmap và cách khởi tạo đống.

Một vấn đề khác là các mạch đang sử dụng nhiều đại lượng để đánh giá hiệu quả. Người học phải phân biệt thời gian I/O, số nút, số bản ghi, số phép toán trên từ máy, dung lượng lưu trữ và số phép so sánh. Kế hoạch hiện chưa có một cách trình bày đủ nhất quán để người học biết lúc nào được phép so sánh các con số đó.

## 3. Đối chiếu với nhận xét lần trước

### 3.1. Những đề xuất đã thực hiện tốt

- **Giải thích sự đảo chiều nhanh chậm — `s02-06`.** Hai phép tính chênh lệch 7,1 ms và 7,9 ms cho thấy chính xác phần thời gian được tiết kiệm và phần phải trả thêm. Đây là cải tiến rất tốt, nên giữ.
- **Làm rõ phản ví dụ khối tràn — `s02-07`.** Hình phóng khối 2, vị trí lẽ ra chứa 32222 và kết quả tìm sai đã làm cho nguyên nhân thất bại dễ nhận biết.
- **Phân biệt chỉ mục và dữ liệu — `s03-03`.** Đường tìm đánh số tới khối dữ liệu và vạch phân cách hai vùng giúp giải thích số hạng cộng một trong chi phí truy vấn điểm.
- **Đếm kết quả truy vấn khoảng — `s03-06`, `s03-08`.** Đã có số khóa khớp theo từng lá, thao tác dừng tại Mozart và phép đối chiếu năm nút với cận sáu nút. Phần này gần đạt yêu cầu tự kể lại.
- **Phân biệt vừa đầy với quá đầy — `s03-09`, `s03-10`.** Điều kiện dừng đã được viết bằng giới hạn số khóa và số con. Cha có đúng bốn con sau lần chèn Adams là ví dụ kiểm tra tốt.
- **Minh họa nhân đôi bảng băm — `s04-06`.** Ba trạng thái trước, sau nhân đôi, sau tách đã làm rõ một thao tác khó hình dung bằng lời.
- **Cho thấy nơi lưu bảng địa chỉ — `s04-08`.** Việc chia hình thành vùng bộ nhớ và vùng đĩa giúp giải thích vì sao tra bảng không nhất thiết phát sinh thêm một lần đọc đĩa.
- **Cho phép nhiều lựa chọn ở truy vấn điểm — `s06-03`.** Nhánh một khóa đã có cả B+-Tree và băm, đúng với đề xuất lần trước.
- **Bổ sung câu hỏi và đầu ra thực hành — `s07-00`.** Bảng mạch đã chuyển từ việc chỉ liệt kê lời giải sang yêu cầu chạy tay cấu trúc.
- **Bổ sung liên kết mạch 6 sang mạch 7 — `s06-05`, `s07-00`.** Ý tưởng chuyển từ lựa chọn cấu trúc sang kiểm tra bất biến là hợp lý.

### 3.2. Những đề xuất mới thực hiện một phần

- **Mục tiêu 10 ms mỗi lượt — `s01-05`, `s06-03b`.** Kế hoạch có đủ dữ kiện để suy ra và đã có hình thanh thời gian tốt. Chưa xác nhận mốc 10 ms được ghi trực tiếp và nhắc lại ở các mạch trung gian.
- **Quy tắc tìm nhị phân — `s02-04`, `s02-05`.** Hình có tên thao tác so sánh và bảng vết, nhưng chưa xác nhận hai phép so sánh quyết định việc loại khối.
- **Phân biệt chép với chuyển — `s03-11`, `s03-12`.** Đã đánh số năm con trỏ, khoanh Gold và chỉ vị trí chia. Hai trạng thái của Kim trước và sau khi chép vẫn chưa được nhấn mạnh tương xứng.
- **Giải thích số mục trỏ tới thùng — `s04-04b`, `s04-07`.** Đã có hai trường hợp độ sâu bằng nhau và khác nhau. Ví dụ thay số chính vẫn là trường hợp chỉ có một mục.
- **Đối chiếu Gold với Katz — `s04-06`–`s04-08`.** Hình Einstein giải quyết tốt bước nhân đôi, nhưng chưa thấy sự đối chiếu trực tiếp giữa hai lần chèn liên tiếp dẫn tới hai quyết định khác nhau.
- **Phép NOT — `s05-04`, `s05-05`.** Đã có chi phí hai thao tác. Chưa có đủ dữ kiện hình để xác nhận sinh viên nhìn thấy tác dụng của bitmap tồn tại trên một bản ghi bị xóa.
- **Trộn bằng đống — `s07-09b`.** Dấu lấy ra, đẩy vào và ba lượt đã là một cải tiến. Ví dụ vẫn xuất cả ba định danh nên chưa kiểm tra được trường hợp loại.

### 3.3. Những đề xuất chưa thực hiện hoặc chưa đủ căn cứ xác nhận

- `s03-01` vẫn định nghĩa chỉ mục dày trong bảng thuật ngữ bằng “một mục cho mỗi bản ghi”, chưa khớp Định nghĩa 12.10 của nguồn.
- `s03-03` chưa xác nhận có các khoảng khóa trên nhánh và ví dụ bằng khóa phân cách.
- `s03-08` chưa có hình đối chiếu cách lưu phân cụm và không phân cụm.
- `s04-01` chưa có phản ví dụ truy vấn khoảng trên tám thùng.
- `s05-01`–`s05-04` chưa có các hàng bit cụ thể trong tài liệu được cung cấp.
- `s05-05`, `s05-06` chưa có hình hai cách biểu diễn cùng một tập kết quả và dung lượng tương ứng.
- `s06-01`, `s06-02` chưa đủ thông tin để xác nhận sinh viên được thực hành lựa chọn cấu trúc trước khi xem bảng đáp án.
- Mục 6 của `storyboard-chung.md` vẫn chưa có danh sách từng trang.

Các quyết định giữ khung mở đầu, giữ thứ tự chứng minh chiều cao và không tăng số trang giảng đều có thể chấp nhận được. Những điểm dưới đây có thể cải thiện trong khuôn khổ đó.

## 4. Câu hỏi trung tâm và mạch truyện toàn bài

### 4.1. Câu hỏi trung tâm nên có hai tầng — `s01-05`

Hiện tại, tình huống 100 truy vấn mỗi giây đủ mạnh để dẫn tới mô hình chi phí, B+-Tree và băm. Tuy nhiên, nó chưa tự nhiên dẫn tới bitmap và chỉ mục đảo.

Nếu em là sinh viên, sau khi học băm và biết một lần đọc chỉ mất 4,1 ms, em có thể nghĩ rằng bài toán đã giải xong.

Đề nghị đặt hai câu hỏi trên `s01-05`:

> Một đĩa phải phục vụ 100 lượt tìm theo khóa mỗi giây. Mỗi lượt chỉ có trung bình 10 ms thời gian đĩa. Làm sao tìm đúng và kịp?

> Khi cần tìm một khoảng, phối hợp nhiều điều kiện hoặc tìm theo từ khóa, cách tổ chức dữ liệu nào còn phù hợp?

Câu đầu tạo mục tiêu định lượng. Câu sau giải thích vì sao bài học cần nhiều cấu trúc.

Nên ghi ngắn giả thiết một đĩa phục vụ tuần tự, chỉ tính thời gian I/O. Mốc 10 ms là ngân sách thời gian đĩa trung bình trong mô hình này, không phải bảo đảm độ trễ của từng truy vấn.

### 4.2. Giữ thứ tự hiện tại, làm rõ câu hỏi và đầu ra từng mạch

**Mạch 1 — `s01-01`–`s01-05`.**
Câu hỏi nên là “Vì sao 44 ms vẫn quá chậm?”. Đầu ra là sinh viên tự tính được ngân sách 10 ms, đọc được quy mô bảng và biết đại lượng cần giảm.

**Mạch 2 — `s02-00`–`s02-07`.**
Câu hỏi nên là “Đọc ít khối hơn có chắc nhanh hơn không?”. Đầu ra là sinh viên tự lập bảng đếm truyền, định vị, giải thích hai kết quả trái chiều và nêu được hai giả thiết làm tìm nhị phân thất bại.

**Mạch 3 — `s03-00`–`s03-13`.**
Giữ ba câu hỏi nhỏ hiện tại. Đầu ra cần bao gồm việc tự chọn nhánh trên một khóa mới, phân biệt đọc chỉ mục với đọc dữ liệu và kiểm tra cây sau khi chèn.

**Mạch 4 — `s04-00`–`s04-09`.**
Nên hỏi “Khi nào tính được trực tiếp địa chỉ khối cần đọc, và khi thùng đầy thì làm gì?”. Đầu ra là sinh viên phân biệt được chèn trực tiếp, nhân đôi rồi tách, chỉ tách và nối thùng tràn.

**Mạch 5 — `s05-00`–`s05-09`.**
Câu hỏi kết hợp nhiều tập kết quả hiện tại phù hợp. Đầu ra nên bổ sung khả năng tự dựng một bitmap, một danh sách đảo và giải thích khi nào mỗi biểu diễn tiết kiệm dung lượng.

**Mạch 6 — `s06-00`–`s06-05` và các trang cuối mạch.**
Câu hỏi nên là “Với truy vấn này, chọn cấu trúc nào, tốn bao nhiêu, khi nào lựa chọn phải thay đổi?”. Đầu ra là một quyết định có phép tính và giả thiết đi kèm.

**Mạch 7 — `s07-00`–`s07-09b`.**
Đề xuất sửa câu hỏi hiện tại thành “Em có thể tự chạy từng thuật toán và kiểm tra kết quả bằng cách nào?”. Câu hiện tại nhắc chèn mười khóa và trộn danh sách nhưng chưa bao quát bài tập bitmap.

### 4.3. Đánh dấu nhất quán các bộ dữ liệu

Bài học có ba nhóm dữ liệu chính và một ví dụ minh họa quy mô lớn. Việc chuyển qua lại giữa chúng có thể làm sinh viên tưởng rằng mọi con số đều thuộc cùng một bảng.

Đề nghị dùng những nhãn ngắn, đặt cùng vị trí:

- **12 giảng viên** ở `s02-04`, `s03-03`, `s04-01`, `s05-01`.
- **10 000 đăng ký · 400 khối** ở `s01-05`, `s02-06`, `s03-07`, `s06-03b`.
- **Một triệu bản ghi** ở `s03-01`.
- **Ba tài liệu** ở `s05-06`, `s05-07`, `s07-09b`.

Đặc biệt, ở `s03-07`, cần đặt tên bảng cạnh từng kết quả 16,4 ms và 20,5 ms.

## 5. Nhận xét và đề xuất trực quan cho từng mạch

### 5.1. Mạch 1 — Mở đầu

#### Cho sinh viên biết đích cần đạt — `s01-05`

Không cần thêm hình hoặc thêm trang. Có thể bố trí ba số lớn:

- **1 000 ms** thời gian đĩa mỗi giây.
- **100 lượt tìm** theo khóa chính.
- **10 ms** trung bình cho một lượt.

Bên dưới đặt kết quả quét **44 ms/lượt**, rồi hỏi:

> Trong 44 ms đó, phần nào có thể giảm được?

Cách mở này dẫn trực tiếp sang `s02-03` và tạo một con số để người học nhớ tới `s06-03b`.

### 5.2. Mạch 2 — Mô hình chi phí I/O và phép chọn

#### Cho thấy lý do loại khối — `s02-04`, `s02-05`

Đường tìm đã có, nhưng nên làm cho sinh viên tự quyết định được đường đi.

**Hình đề xuất.** Giữ bốn khối ở cùng vị trí trong ba hàng.

1. Hàng đầu khoanh 33456, mã lớn nhất khối 2. Vì 76766 lớn hơn, làm mờ khối 1 và 2.
2. Hàng hai khoanh 76543, mã lớn nhất khối 3. Làm mờ thêm khối 3.
3. Hàng cuối khoanh 76766 trong khối 4.

Nhãn ngắn lần lượt là “bỏ hai khối đầu”, “bỏ khối 3”, “tìm thấy”.

Một điểm vẫn cần xử lý dù đã được chuyển sang phần rà soát ghi chú. Trên hình, ba khối 2, 3, 4 nằm liền nhau. Người học hoàn toàn có lý khi thắc mắc tại sao lại tính ba lần định vị.

Nên ghi ngay trên `s02-05`:

> Mô hình tính mỗi lần đọc khối giữa là một lần định vị độc lập.

Đây là giả thiết tính chi phí của ví dụ. Từ vị trí vật lý của ba khối, người học không thể tự suy ra giả thiết ấy.

#### Giữ phép tính chênh lệch — `s02-06`

Đây là một trong những trang tốt nhất của bản sửa.

Nên đặt hai kết luận ở cuối hai dòng tính:

- Bốn khối — đọc ít hơn một khối, chậm hơn 7,9 ms.
- Bốn trăm khối — đọc ít hơn 391 khối, nhanh hơn 7,1 ms.

Bên dưới đặt lại câu hỏi trung tâm:

> 36,9 ms đã đủ nhanh cho 100 lượt tìm mỗi giây chưa?

Câu trả lời là chưa. Đây là động lực tự nhiên để học chỉ mục.

#### Tách hai nguyên nhân tìm sai — `s02-07`

Hình khối tràn hiện tại tốt. Nên giữ hai kết luận riêng:

- Tệp xếp theo mã không bảo đảm tìm nhị phân được theo tên.
- Bản ghi chèn vào khối tràn có thể nằm ngoài đoạn khối mà thuật toán tìm kiếm.

Kết bằng câu hỏi về việc lưu riêng thông tin chỉ đường và cập nhật thông tin đó khi chèn.

### 5.3. Mạch 3 — Chỉ mục có thứ tự và B+-Tree

Đây là mạch quan trọng và dày nhất, với 14 trang trong 32 phút. Cần ưu tiên những thao tác sinh viên phải tự thực hiện trước khi xem lời giải.

#### Từ chỉ mục thưa tới cây — `s03-01`, `s03-02`

Có hai điểm cần sửa.

Thứ nhất, theo Định nghĩa 12.10 trong `ghi-chu.md`, chỉ mục dày có một mục cho mỗi **giá trị khóa tìm kiếm xuất hiện**. Cách viết một mục cho mỗi bản ghi chỉ tương đương khi các giá trị khóa đôi một khác nhau.

Thứ hai, với ví dụ một triệu bản ghi, ghi rõ ba lần đọc và 14 lần đọc đều chỉ tính phần chỉ mục.

**Hình đề xuất.** Giữ khung phóng bốn mốc 10101, 22222, 45565, 76766 trên đúng bốn khối dữ liệu. Khoanh mốc 45565 và mã 58583 ở khối 3. Ở phần chỉ mục nhiều mức, đặt ngoặc quanh ba tầng chỉ mục, ghi “3 khối chỉ mục”. Để khối dữ liệu ở ngoài ngoặc.

Nếu còn chỗ, nên sử dụng phép tính mở đầu mục 2 của ghi chú. Chỉ mục thưa của `takes` có 400 mục, vừa bốn khối. Đọc chỉ mục liền nhau mất 4,4 ms, đọc khối dữ liệu mất 4,1 ms, tổng 8,5 ms.

Kết quả này tạo ra câu hỏi rất hay:

> Chỉ mục nhỏ đã đủ nhanh. Điều gì xảy ra khi chỉ mục cũng lớn và thường xuyên phải chèn?

Đó là lý do thuyết phục để chuyển sang B+-Tree.

#### Cho sinh viên tự chọn nhánh — `s03-03`

Việc giữ thứ tự của ghi chú, trình bày chiều cao trước khi hoàn tất thuật toán tra cứu, vẫn khả thi nếu hình tại `s03-03` đủ rõ.

Dưới nút `[Einstein | Gold]`, ghi ba khoảng trên ba nhánh:

- Trước Einstein.
- Từ Einstein tới trước Gold.
- Từ Gold trở đi.

Sau khi cho xem đường Katz, hỏi:

> Nếu tìm chính Gold thì đi theo nhánh nào?

Đây là phép kiểm tra nhỏ nhưng rất quan trọng. Sinh viên phải biết xử lý trường hợp bằng khóa phân cách, điều mà đường tìm Katz chưa kiểm tra được.

#### Biến chứng minh chiều cao thành phép đếm — `s03-04`, `s03-05`

Câu trực giác về số nhánh tối thiểu đã tốt hơn. Nên bảo đảm mặt trang có giả thiết \(n\ge4\), \(N\ge2\) của Định lý 12.14.

Có thể dùng một hình rất nhỏ minh họa cây bậc 6, cao ba mức:

- Gốc có hai con.
- Mỗi nút trong có ít nhất ba con.
- Có ít nhất sáu lá.
- Mỗi lá có ít nhất ba khóa.
- Tổng cộng cần ít nhất 18 khóa.

Đặt phép đếm này ngay trước bất đẳng thức tổng quát. Sinh viên sẽ hiểu vì sao chứng minh phải xuất phát từ số khóa tối thiểu mà một cây cao như vậy buộc phải chứa.

#### Khép kín chi phí truy vấn khoảng — `s03-06`, `s03-08`

Bản mới đã xử lý tốt phần khó nhất của công thức. Nên giữ dòng kết luận:

**5 nút đã đọc · 4 tên khớp · cận trên 6 nút**

Phần tiếp theo cần cho thấy rằng tìm được khóa chưa có nghĩa là đã đọc xong dữ liệu.

**Hình đề xuất cho `s03-08`.** Bên dưới cùng một chuỗi lá, đặt hai cách bố trí bốn bản ghi khớp.

- Hàng trên có bốn bản ghi nằm trong hai khối liền nhau, ghi “1 lần định vị”.
- Hàng dưới có bốn bản ghi nằm ở bốn khối rải rác, ghi “tới 4 lần định vị”.

Dùng cùng bốn tên và cùng ký hiệu con trỏ ở cả hai hàng. Đây là hình cần thiết để chuẩn bị cho ngưỡng sáu bản ghi ở `s06-03`.

#### Làm rõ khóa chép lên và khóa chuyển lên — `s03-11`–`s03-13`

Hình ba khung hiện đã có đủ cấu trúc để thực hiện đề xuất lần trước. Cần xác định rõ nội dung từng khung.

1. Lá tạm `[Gold, Katz, Kim, Lamport]`.
2. Hai lá `[Gold, Katz]`, `[Kim, Lamport]`. Kim được chép lên cha, tạo cha tạm `[Califieri | Einstein | Gold | Kim]` với năm con.
3. Chia năm con thành ba và hai. Gold chuyển lên gốc, tạo gốc `[Gold | Mozart]`.

Dùng đường nét đứt cho Kim với nhãn “vẫn ở lá”. Dùng mũi tên liền cho Gold với nhãn “rời nút trong”.

Ở `s03-13`, nên yêu cầu sinh viên kiểm tra trực tiếp trên cây vừa tạo:

- Các lá có còn cùng độ sâu không?
- Mỗi lá và nút trong có đủ số khóa hoặc số con không?
- Mỗi khóa phân cách có còn dẫn tới đúng khoảng không?

Như vậy, bảng chứng minh tính đúng trở thành một cách kiểm tra kết quả vừa chạy tay.

### 5.4. Mạch 4 — Chỉ mục băm

#### Đặt điều kiện cho lời hứa đọc một khối — `s04-00`, `s04-01`, `s04-09`

Câu hỏi “Đọc một khối cho mỗi truy vấn điểm được không?” có sức hấp dẫn nhưng dễ tạo một kỳ vọng tuyệt đối.

Nên kết thúc mạch bằng hai điều kiện của Mệnh đề 12.30:

- Bảng địa chỉ nằm trong bộ nhớ.
- Thùng cần tra không có chuỗi tràn.

Hình phân vùng bộ nhớ và đĩa ở `s04-08` đã chuẩn bị tốt cho kết luận này.

Tại `s04-01`, nên thêm phản ví dụ truy vấn khoảng ngay trên hình tám thùng. Khoanh ba mã thuộc khoảng từ 10 000 tới 20 000:

- 10101 ở thùng 3.
- 12121 ở thùng 7.
- 15151 ở thùng 5.

Sinh viên nhìn thấy ngay ba mã gần nhau về giá trị lại nằm ở ba thùng không theo thứ tự. Điều này giải thích vì sao B+-Tree vẫn cần thiết sau khi đã học băm.

#### Dùng bốn mũi tên giải thích công thức — `s04-04b`, `s04-07`

Ví dụ một mục khi hai độ sâu bằng nhau chỉ giúp kiểm tra công thức. Trạng thái Mozart mới là ví dụ giúp hiểu công thức.

**Hình đề xuất.** Ở `s04-07`, đặt bốn địa chỉ `000`, `001`, `010`, `011` cạnh cùng một thùng Mozart. Viền đậm bit đầu `0`, gạch dưới hai bit còn lại.

Ghi ba nhãn:

- Bảng dùng ba bit.
- Thùng cần một bit.
- Hai bit tự do.

Sau đó đặt phép tính \(2^{3-1}=4\) cạnh bốn mũi tên.

Ở `s04-04b`, câu “\(g_j\) tăng 1, số mục giảm nửa” cần thêm điều kiện **giữ \(g\) cố định**. Khi đồng thời nhân đôi bảng, số mục có thể không giảm như người học dự đoán.

#### Nối bốn lần chèn Einstein, El Said, Gold, Katz — `s04-06`–`s04-08`

Hình Einstein mới là một thay đổi tốt. Hiện còn một bước nhảy giữa trạng thái cuối hình này và trạng thái đầu câu hỏi Katz.

Sau Einstein, bảng dùng hai bit. Trước Katz, bảng đã dùng ba bit và có thêm El Said, Gold. Nếu không nhìn thấy hai lần chèn trung gian, sinh viên khó tự dựng lại cấu trúc.

Đề nghị giữ hình Einstein và bổ sung hai dòng dưới hình hoặc trong bảng vết:

- El Said vào thùng `11` còn chỗ.
- Gold gặp thùng `10` đầy, phải nhân đôi bảng rồi chia thành `100` và `101`.

Tới `s04-07`, hỏi hai ý:

> Có cần nhân đôi bảng khi chèn Katz không? Katz vào thùng nào sau khi tách?

Ở `s04-08`, đặt hai quyết định cạnh nhau:

- **Gold** gặp thùng dùng đủ hai bit của bảng hai bit.
- **Katz** gặp thùng dùng hai bit trong bảng đã có ba bit.

Đây là điểm người học cần tự phát hiện quy tắc quyết định.

#### Phân biệt trùng tiền tố và trùng toàn bộ mã — `s04-05`, `s04-08`, `s04-09`

Nên dùng Brandt làm ví dụ kết thúc.

Vẽ thùng `111` chứa Srinivasan và Katz. Brandt chờ bên ngoài. Cả ba cùng khoa Comp. Sci. nên có cùng giá trị băm đầy đủ. Đặt một thùng tràn nối phía sau chứa Brandt.

Chú thích cần nói rõ bốn bit trên hình chỉ là **bốn bit đầu** của mã 32 bit. Trùng bốn bit đầu chưa đủ để kết luận không thể tách. Trong ví dụ Brandt, nguyên nhân là cả ba bản ghi có cùng giá trị thuộc tính được băm.

### 5.5. Mạch 5 — Bitmap Index và chỉ mục đảo

Đây vẫn là mạch cần hoàn thiện nhiều nhất. Việc chỉ có một SVG không phải vấn đề lớn. Một bảng bit được thiết kế tốt có thể giải thích thuật toán hiệu quả hơn hình minh họa riêng.

#### Dựng bitmap từ hai tập kết quả — `s04-09`, `s05-00`, `s05-01`

Liên kết mới đã sử dụng ví dụ Finance và lương 80 000. Nên chuyển chính ví dụ đó thành bảng đầu tiên của mạch 5.

```text
Bản ghi          1 2 3 4 5 6 7 8 9 10 11 12
Finance          0 1 0 0 0 0 0 0 1  0  0  0
Lương = 80 000   0 0 0 0 0 0 0 0 1  0  0  1
AND              0 0 0 0 0 0 0 0 1  0  0  0
```

Khoanh cột 2, 9, 12. Ghi Wu, Singh, Kim bên dưới các cột tương ứng.

Sinh viên sẽ nhìn thấy Wu chỉ thỏa điều kiện thứ nhất, Kim chỉ thỏa điều kiện thứ hai, Singh thỏa cả hai. Sau phép AND, chỉ cần đọc khối chứa Singh nếu truy vấn yêu cầu lấy bản ghi.

Lưu ý một lỗi diễn đạt trong liên kết mạch 4 sang mạch 5. Câu “B+-Tree và chỉ mục băm là chỉ mục đơn thuộc tính” quá rộng. Chính `takes` sử dụng khóa chính ghép.

Nên sửa thành:

> Giả sử hiện có hai chỉ mục riêng, một theo khoa và một theo lương. Làm sao kết hợp hai tập kết quả?

Đồng thời, cần nói rõ đây là ví dụ đang xét hai chỉ mục riêng. Điều kiện kết hợp không bắt buộc mọi hệ thống phải xây hai chỉ mục đơn thuộc tính.

#### Giữ nguyên vị trí các cột — `s05-02`–`s05-04`

Đề nghị xác định rõ nội dung bảng ngay trong storyboard.

```text
Comp. Sci.          100000100010
Physics             000101000000
OR                  100101100010
Lương ≥ 80 000      010101001011
AND                 000101000010
```

Ở `s05-02`, để trống hàng cuối và yêu cầu sinh viên dự đoán số kết quả. Ở `s05-03`, thêm hàng cuối và khoanh ba cột 4, 6, 11 ứng với Einstein, Gold, Brandt.

Cần đặc biệt chú ý sự thay đổi từ **lương bằng 80 000** ở `s05-01` sang **lương từ 80 000 trở lên** ở `s05-02`. Hai điều kiện cho hai hàng bit khác nhau.

Ở `s05-04`, phóng đại cột 4 sau khi xóa Einstein:

- Bit Comp. Sci. bằng 0.
- Sau khi đảo, bit thành 1.
- Bit tồn tại bằng 0.
- AND với bit tồn tại đưa kết quả về 0.

Sinh viên sẽ tự giải thích được vì sao chỉ đảo bit sẽ đưa một bản ghi đã xóa trở lại kết quả.

Nếu sử dụng chi phí 626 phép toán ở `s05-05`, cần ghi giả thiết thuộc tính không có giá trị rỗng. Thuật toán 12.33 của nguồn có thêm thao tác khi cần loại các giá trị rỗng.

#### Phân biệt chi phí xử lý và dung lượng lưu — `s05-05`, `s05-06`

Phép chia 10 000 bit thành 312 từ đầy và một từ cuối dùng 16 bit đã rất tốt.

Đề nghị dùng hai nhãn đơn vị rõ ràng:

- **Xử lý** — 313 phép AND trên từ máy.
- **Lưu trữ** — 1 250 byte cho một bitmap.

Sau đó so sánh hai biểu diễn của cùng 100 bản ghi khớp trên tổng số 10 000 bản ghi.

**Hình đề xuất.** Hàng trên là một dải 10 000 bit, đánh dấu tượng trưng 100 vị trí có bit 1. Hàng dưới là danh sách đúng 100 số thứ tự đó.

- Bitmap có 10 000 bit, tương ứng 1 250 byte.
- Danh sách có 100 định danh, mỗi định danh 64 bit, tương ứng 800 byte.

Từ hình này mới đưa ra \(64m<n_r\), tức \(m\le156\) với bảng đang xét, khi bỏ qua phần quản lý cấu trúc.

Cần ghi rõ đây là **ngưỡng so sánh dung lượng**, khác với ngưỡng sáu bản ghi ở `s06-03`, vốn so sánh thời gian I/O.

#### Từ tài liệu tới phép trộn — `s05-06`–`s05-08`

Tại `s05-06`, đặt ba tài liệu bên cạnh ba danh sách:

```text
1   data clean       data    [1, 2]
2   data base        clean   [1, 3]
3   clean base       base    [2, 3]
```

Nối hai từ `data` ở tài liệu 1 và 2 với hai phần tử của danh sách `data`. Đây là bước còn thiếu để sinh viên hiểu từ “đảo” trong tên cấu trúc.

Hình trộn `s05-07` đã khá tốt. Nhãn “bên kia đã tới 3” giải thích trực tiếp vì sao có thể bỏ 2.

Tại `s05-08`, nếu vẫn muốn bao quát Thuật toán 12.37 của nguồn, nên thêm hai kết quả:

- `data OR base` trả 1, 2, 3.
- `data AND NOT clean` trả 2.

Đồng thời, ghi cách xử lý phần danh sách còn lại khi một bên đã hết. Phép giao có thể dừng ngay, nhưng phép hợp và phép hiệu còn có trường hợp phải xuất tiếp.

Dòng trực giác “Danh sách liền nhau: một lần định vị” nên sửa thành “Mỗi danh sách lưu liên tiếp, định vị một lần”. Hai danh sách cần hai lần định vị trong mô hình đang dùng.

Thời gian 8,2 ms chỉ tính đọc hai danh sách, chưa tính tra từ điển và lấy tài liệu kết quả.

#### Để lại một câu hỏi có chủ đích — `s05-09`

Việc chuyển thuật toán dùng đống sang bài tập là hợp lý.

Nên kết bằng câu hỏi:

> Ba tài liệu trên chứa ít nhất hai trong ba từ nào? Nếu có hàng trăm danh sách, mỗi danh sách cần đưa ra phần tử nào để tiếp tục trộn?

Ghi rõ bài toán sẽ được giải ở Bài tập 12.15, `s07-08`–`s07-09b`. Nhờ vậy, sinh viên biết đây là câu hỏi được chủ động để dành cho phần thực hành.

### 5.6. Mạch 6 — Tổng kết và lựa chọn cấu trúc

#### Dùng một bảng dữ liệu cho ba quyết định — `s06-01`, `s06-02`

Thay vì để sinh viên đọc bảng so sánh từ đầu tới cuối, có thể yêu cầu họ chọn cấu trúc cho ba truy vấn của mục 5 trong ghi chú:

1. Tìm một đăng ký có khóa chính cho trước.
2. Tìm mọi đăng ký của một sinh viên.
3. Tìm các đăng ký thỏa đồng thời điều kiện học kỳ và điểm.

Trường hợp thứ hai nên được giữ bằng mọi giá. `ID` của `takes` là thành phần đầu của khóa chính ghép, một sinh viên có thể có nhiều đăng ký. Điều kiện bằng trên `ID` trở thành truy vấn khoảng trên khóa ghép.

Đây cũng là cơ hội sửa một nguy cơ hiểu sai ở mạch 2. Khi so tìm nhị phân với truy vấn điểm trên `takes`, cần ghi rõ đang tìm theo **toàn bộ khóa chính** tại `s02-00`, `s02-06`, `s03-07`, thay vì để người học đồng nhất với mã sinh viên.

#### Làm rõ khi nào quét thắng cây — `s06-03`

Sơ đồ năm nhánh mới hợp lý hơn. Phần cần hoàn thiện là ngưỡng \(m\le6\).

Nên đặt một hình nhỏ gồm ba thanh ngang:

- Cây lấy sáu bản ghi — 41 ms.
- Quét — 44 ms.
- Cây lấy bảy bản ghi — 45,1 ms.

Bên dưới ghi ba giả thiết:

- Cây không phân cụm, cao bốn mức.
- Các khóa khớp nằm trên một lá.
- Mỗi bản ghi cần một lần đọc riêng.

Chỉ cần tăng từ sáu lên bảy kết quả là lựa chọn đổi chiều. Ví dụ này còn cho thấy quét có thể thắng ngay cả khi số bản ghi khớp rất nhỏ so với toàn bảng, nếu các lần đọc rải rác quá tốn kém.

Vì vậy, nhánh “khớp phần lớn” trong sơ đồ là một trường hợp thuận lợi cho quét. Không nên để sinh viên hiểu đó là điều kiện duy nhất khiến quét đáng chọn.

#### Khép lại tình huống 100 truy vấn — `s06-03b`

Giữ ba thanh thời gian và đường tìm qua năm đối tượng. Đây là hình tổng kết có giá trị nhất của bài.

Nên đặt thời gian một lượt bên cạnh tổng thời gian:

- Quét — 44 ms/lượt, tổng 4 400 ms.
- Cây, đệm rỗng — 20,5 ms/lượt, tổng 2 050 ms.
- Cây, giữ ba mức trên — 8,2 ms/lượt, tổng 820 ms.

Nhấn mạnh phương án thứ ba **trong ba phương án đang so sánh** đáp ứng ngân sách một giây.

Sau đó đặt câu hỏi:

> Băm có thể đọc một thùng. Vì sao hệ đăng ký vẫn có thể chọn cây?

Nếu chỉ xét truy vấn điểm và thỏa các giả thiết của băm, băm cũng có thể đáp ứng yêu cầu. B+-Tree còn phục vụ truy vấn khoảng trên khóa ghép. Nên nói rõ tình huống cuối đang kiểm tra một phương án cụ thể của hệ thống, tránh tạo cảm giác các cấu trúc vừa học đã bị bỏ quên.

Có thể kết thúc bằng một câu hỏi về giới hạn mô hình trong Tình huống 12.1 của nguồn. Nếu bộ đệm giữ được toàn bộ bảng khoảng 1,6 MB, mỗi truy vấn còn phải đọc đĩa bao nhiêu lần?

### 5.7. Mạch 7 — Bài tập trên lớp

#### Dùng bài tập để kiểm tra khả năng tự chạy — `s07-00`–`s07-09b`

Bản sửa đã có câu hỏi chung. Đầu ra của mạch nên tiếp tục được viết theo hành động sinh viên thực hiện được. Cụm “lời giải khớp `exercises.md`” phù hợp với việc kiểm tra nội bộ của tác giả hơn là đầu ra học tập.

- **B+-Tree — `s07-01`–`s07-03`.** Quy ước lá tối đa ba khóa đã được bổ sung. Hình chép 29, chuyển 19 và hình khoảng khi tìm 8 là các cải tiến tốt. Nên yêu cầu sinh viên nêu lần chèn gây tách trước khi xem cây kết quả.
- **Băm mở rộng — `s07-05b`.** Giữ hình trước và sau 29. Khoanh những mục bảng đổi đích và yêu cầu giải thích vì sao cần hoặc không cần nhân đôi. Chèn tiếp 31 là một bước kiểm tra phù hợp.
- **Bitmap — Bài tập 12.13, dự kiến giữa `s07-05b` và `s07-08`.** Chưa đủ dữ kiện để nhận xét tính đúng và mức độ khó của đề. Nên xác định rõ mã trang, dữ liệu đầu vào, hàng bit sinh viên phải tự điền và kết quả kiểm tra.
- **Đống — `s07-08`–`s07-09b`.** Cần nối rõ thao tác với bất biến và chi phí.

Ở `s07-09`, nên ghi một câu:

> Mỗi danh sách chưa hết đóng góp đúng phần tử nhỏ nhất chưa xử lý của nó.

Ở `s07-09b`, giữ nguyên ba lượt hiện tại. Bổ sung một câu hỏi không cần thêm hình:

> Nếu yêu cầu cả ba từ cùng xuất hiện, tài liệu nào còn lại?

Đáp án rỗng. Câu hỏi này kiểm tra được ngưỡng \(k\) mà ví dụ hiện tại chưa buộc sinh viên sử dụng để loại kết quả.

Cuối trang, nối hai số hạng chi phí với thao tác tương ứng. Vun đống ban đầu có chi phí \(O(q)\). Mỗi phần tử trong tổng số \(T\) phần tử được lấy ra một lần, trên đống chứa nhiều nhất \(q\) phần tử, tạo phần \(O(T\log q)\).

## 6. Đánh giá liên kết giữa các mạch

### 1 sang 2 — `s01-05`, `s02-00`, `s02-03`

**Tốt.** Cùng một con số 44 ms được phân tích thành chi phí truyền và định vị. Cần bổ sung mốc 10 ms để sinh viên biết phải giảm tới đâu.

### 2 sang 3 — `s02-06`, `s02-07`, `s03-00`, `s03-01`

**Rất tốt.** Tìm nhị phân vẫn cần nhiều lần định vị, còn khối tràn có thể làm tìm sai. Hai vấn đề này tạo nhu cầu lưu một cấu trúc chỉ đường có khả năng cập nhật.

Nên nối thêm từ chỉ mục nhiều mức tĩnh sang cây tự cân bằng tại `s03-02`.

### 3 sang 4 — `s03-13`, `s04-00`, `s04-01`

**Hợp lý, cần nhắc lại bài toán định lượng.** Cuối mạch 3, sinh viên vừa tập trung vào tách nút. Nên đưa con số 20,5 ms trở lại ở `s04-00`.

> Nếu chỉ cần một khóa, có thể tính thẳng địa chỉ cần đọc để giảm năm lần đọc xuống một lần không?

Sau đó dùng phản ví dụ ba mã ở ba thùng để chỉ ra lợi ích của thứ tự khóa đã bị mất.

### 4 sang 5 — `s04-09`, `s05-00`, `s05-01`

**Đã tiến bộ về ví dụ, còn thiếu bước chuyển nhìn thấy được.** Hai tập Finance và lương 80 000 nên xuất hiện bằng tên người, rồi bằng số thứ tự, cuối cùng thành hai hàng bit.

Cần sửa cách diễn đạt về chỉ mục đơn thuộc tính như đã phân tích ở mục 5.5.

### 5 sang 6 — `s05-09`, `s06-00`, `s06-03`

**Còn tương đối chung.** Câu “mỗi cấu trúc có loại truy vấn và giả thiết riêng” đúng nhưng chưa tạo một nhiệm vụ mới cho sinh viên.

Nên chuyển sang câu hỏi:

> Với cùng bảng đăng ký học, nếu đổi từ tìm một đăng ký sang tìm mọi đăng ký của một sinh viên, lựa chọn có thay đổi không?

Đây là bước chuyển từ vận hành thuật toán sang ra quyết định.

### 6 sang 7 — `s06-03b`, `s06-05`, `s07-00`

**Đã khắc phục thiếu sót của lần trước.** Ý tưởng kiểm chứng những điều vừa dùng để lựa chọn cấu trúc phù hợp với vai trò của phần thực hành.

Cần điều chỉnh nhẹ câu chuyển vì bài bitmap và bài trộn danh sách không nhất thiết sử dụng dữ liệu tăng dần.

> Em đã chọn cấu trúc dựa trên những tính chất nào? Hãy tự chạy và kiểm tra các tính chất ấy trên dữ liệu mới.

## 7. Danh sách trang, thời lượng và thứ tự ưu tiên sửa

### 7.1. Kiểm tra kế hoạch trang

Các tổng số trong bảng mạch cộng đúng:

- Phần giảng có 55 trang trong 120 phút.
- Phần bài tập có 12 trang trong 60 phút.
- Toàn bài có 67 trang trong 180 phút.
- Kế hoạch hình có 23 trang, tăng một trang so với bản trước nhờ hình Einstein tại `s04-06`.

Các mã `s02-01`, `s02-02`, `s04-02` đã được giải thích là bỏ có chủ ý sau khi gộp. Không cần đánh số lại.

Tuy nhiên, **chưa thể kiểm tra đầy đủ danh sách 67 trang**. Sau khi loại ba mã đã gộp, trong tệp hiện chỉ tìm thấy 56 mã trang khác nhau được nhắc trực tiếp. Đây là giới hạn của tài liệu kế hoạch chung được cung cấp, chưa đủ căn cứ kết luận các trang còn lại bị thiếu trong storyboard đầy đủ.

Đề nghị mục 6 bổ sung tối thiểu mã trang, tiêu đề, chức năng, nội dung mặt trang, hình hoặc bảng dự kiến và điều sinh viên cần tự trả lời sau trang đó.

Các nhóm cần xác nhận trước là `s01-01`–`s01-05`, `s05-01`–`s05-04`, các trang cuối mạch 6 và thứ tự đề bài, lời giải của mạch 7.

### 7.2. Phân bổ thời gian

Không đề nghị tăng số trang giảng.

Mạch 6 có 10 trang trong 13 phút, trung bình 78 giây mỗi trang. Đây là phần có nguy cơ phải giảng vội nhất, bởi người học còn phải đọc bảng tổng kết, lựa chọn cấu trúc, kiểm tra thời gian, làm bài tổng hợp và nhận bài tập về nhà.

Nên dành phần lớn thời gian hoạt động cho `s06-03`, `s06-03b` và bài tập tổng hợp. Các bảng `s06-01`, `s06-02` đóng vai trò tra cứu và đối chiếu.

Với 18 trong 23 trang có hình đang vượt mức chữ mục tiêu, nên ưu tiên thay câu mô tả bằng dấu hiệu trực quan. Những thay đổi hữu ích nhất là làm mờ khối đã loại, ghi khoảng trên cạnh cây, khoanh bit phân chia và giữ nguyên cột bitmap.

### 7.3. Ưu tiên 1 — Những chỗ cản trở sinh viên tự kể lại

1. `s01-05`, `s06-03b` — Hiển thị ngân sách 10 ms và kết luận phương án nào đáp ứng trong những điều kiện nào.
2. `s02-05` — Cho thấy hai phép so sánh loại khối và giả thiết tính số lần định vị.
3. `s03-03`, `s03-12` — Cho sinh viên tự chọn nhánh, phân biệt Kim được chép với Gold được chuyển.
4. `s04-04b`, `s04-06`–`s04-08` — Giải thích bit tự do, nối đầy đủ trạng thái Einstein, El Said, Gold, Katz.
5. `s05-01`–`s05-04` — Xác định các hàng bit, cách đánh số bản ghi, kết quả và tác dụng của E.
6. `s05-05`, `s05-06` — Dùng cùng một tập kết quả để giải thích vì sao chuyển từ bitmap sang danh sách đảo.
7. `s07-09`, `s07-09b` — Gắn bất biến của đống với từng lượt lấy ra, đếm, bổ sung và xuất kết quả.

### 7.4. Ưu tiên 2 — Những chỗ có nguy cơ hiểu sai kiến thức

- `s02-00`, `s02-06`, `s03-07` — Phân biệt khóa chính ghép của `takes` với riêng `ID`.
- `s03-01` — Sửa định nghĩa chỉ mục dày.
- `s03-04`, `s03-05` — Giữ đủ giả thiết của định lý chiều cao.
- `s03-08`, `s06-03` — Tách chi phí đọc nút chỉ mục khỏi chi phí lấy bản ghi và nêu điều kiện của ngưỡng sáu bản ghi.
- `s04-04b`, `s04-05` — Nêu điều kiện giữ độ sâu toàn cục cố định và phân biệt trùng tiền tố với trùng mã băm đầy đủ.
- `s04-09`, `s05-00` — Tránh khẳng định B+-Tree và băm chỉ là chỉ mục đơn thuộc tính.
- `s05-05`, `s05-08`, `s06-03` — Phân biệt dung lượng, số phép toán và thời gian I/O.

### 7.5. Ưu tiên 3 — Hoàn thiện nhịp dẫn dắt

Giữ bốn cặp dự đoán và lời giải ở `s02-04`–`s02-05`, `s03-11`–`s03-12`, `s04-07`–`s04-08`, `s05-02`–`s05-03`.

Mỗi câu dự đoán nên yêu cầu một kết quả và một lý do. Chẳng hạn, ở `s04-07`, sinh viên vừa phải nói có cần nhân đôi bảng hay không, vừa phải chỉ được hai địa chỉ sẽ được sử dụng sau khi chia thùng.

Đây là cách kiểm tra trực tiếp khả năng vận hành thuật toán mà không cần thêm trang.

## 8. Đánh giá

Bản sửa đã tiến bộ so với lần trước, nhất là ở mạch dẫn dắt, hình biểu diễn trạng thái trung gian và sự liên kết giữa phép tính với ví dụ. Thứ tự các mạch hiện đủ tốt để tiếp tục dựng trang chiếu sau khi hoàn thiện các nội dung còn thiếu.

Ba tiêu chí liên quan trực tiếp đến khả năng tự kể lại vẫn chưa đạt 9. Những hạn chế chủ yếu nằm ở phần mặt trang chưa được cung cấp đầy đủ, quy tắc ra quyết định khi chạy thuật toán và các giả thiết đứng sau một số công thức.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

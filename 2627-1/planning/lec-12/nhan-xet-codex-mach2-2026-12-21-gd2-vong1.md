# Nhận xét của Codex: mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-zz-codex-frozen.html` tại `c1bf9a0` cộng thay đổi chưa commit; 8 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-05b, lec12-s02-06, lec12-s02-06b, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach2-2026-12-21-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mô hình chi phí I/O và phép chọn" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-05b, lec12-s02-06, lec12-s02-06b, lec12-s02-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-04). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Mạch 2. Mô hình chi phí I/O và phép chọn

Báo cáo dựa trên tám ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md`, kiến thức đã học với `cac-mach-khac.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web. Tệp `mach.md` không có dấu ⟨bấm k⟩ nên tôi chỉ đánh giá những gì xác nhận được trên mặt trang, không suy đoán về hiệu ứng trình chiếu.

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở phần trước, em biết hệ đăng ký môn học cần phục vụ 100 lượt tìm mỗi giây trên bảng `takes` gồm 400 khối, tức là trung bình mỗi lượt chỉ có 10 ms. Phần này giúp em hiểu vì sao đọc ít khối hơn chưa chắc nhanh hơn, bằng cách so sánh quét tuyến tính và tìm nhị phân trên bảng bốn khối rồi mở rộng lên 400 khối. Cuối cùng, em muốn biết khi nào tìm nhị phân có lợi, khi nào nó có thể bỏ sót kết quả và vì sao cần một cách xác định khối chứa bản ghi nhanh hơn.

*(`lec12-s02-00` đến `lec12-s02-07`, với tình huống đã học ở `lec12-s01-04b` và `lec12-s01-05`.)*

### 1.2. Các phương pháp và thuật toán

#### A. Đọc liên tục và đọc rải rác — `lec12-s02-03`

**Ý tưởng.** Nếu đọc được nhiều khối liên tiếp trong cùng một lượt, em tiết kiệm được nhiều lần định vị.

- Khi đọc liên tục, em định vị tới khối đầu tiên, đọc khối ấy rồi đọc tiếp các khối bên cạnh cho đến khi đủ 400 khối.
- Khi đọc rải rác, em định vị tới một khối, đọc nó, rồi lại định vị tới khối tiếp theo. Em lặp lại cho đến khi đủ 400 khối.

Hai cách lấy cùng lượng dữ liệu. Cách thứ hai tốn nhiều thời gian hơn vì phải định vị nhiều lần.

Em nhận ra hai loại chi phí qua màu sắc và độ dài thanh thời gian. Tuy nhiên, định vị cụ thể là thao tác gì, dữ liệu được truyền từ đâu đến đâu và căn cứ nào để tính nhiều khối thành một lượt đọc liên tục thì **không rút ra được từ trang chiếu** (`lec12-s02-03`).

#### B. Phép chọn — `lec12-s02-04`

**Ý tưởng.** Lấy mọi bản ghi thỏa mãn điều kiện đã cho.

Trong ví dụ này, em cần tìm giảng viên có mã 76766.

1. Xác định mã cần tìm.
2. Kiểm tra các bản ghi trong bảng giảng viên.
3. Lấy bản ghi có mã 76766 nằm ở khối 4.

Em hiểu quét tuyến tính và tìm nhị phân là hai cách thực hiện cùng một phép chọn.

Hình chỉ vẽ các mã. Nếu chưa biết tính duy nhất của khóa chính, vì sao tìm được một bản ghi là có thể dừng dù phép chọn yêu cầu lấy mọi bản ghi thỏa điều kiện thì **không rút ra được từ trang chiếu** (`lec12-s02-04`).

#### C. Quét tuyến tính — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Đọc lần lượt các khối từ đầu bảng và kiểm tra các bản ghi trong từng khối.

Em lần theo mũi tên phía trên hình.

1. Đọc khối 1, chưa thấy mã cần tìm.
2. Đọc tiếp khối 2, vẫn chưa thấy.
3. Đọc khối 3, mã lớn nhất mới là 76543.
4. Đọc khối 4, gặp 76766 ở bản ghi đầu tiên.

Cách này tìm được kết quả vì em kiểm tra lần lượt mọi khối cho đến nơi chứa bản ghi. Bốn khối được đọc liên tục nên em chỉ định vị một lần.

Nếu mã không tồn tại, em có thể dừng sớm khi gặp một mã lớn hơn mã cần tìm hay phải đọc hết bảng thì **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`).

#### D. Tìm nhị phân trên khối — `lec12-s02-04`, `lec12-s02-05`, `lec12-s02-05b`

**Ý tưởng.** Đọc khối giữa của vùng còn xét, dùng mã nhỏ nhất và lớn nhất trong khối để loại những khối chắc chắn không chứa kết quả.

Em kể lại được thuật toán như sau.

1. Ban đầu xét toàn bộ các khối đã xếp tăng dần theo mã.
2. Chọn khối giữa. Nếu có hai khối giữa, chọn khối bên trái theo quy tắc làm tròn xuống.
3. Đọc khối đó và xem mã nhỏ nhất, mã lớn nhất.
4. Nếu mã cần tìm nhỏ hơn mã nhỏ nhất, chỉ giữ các khối bên trái.
5. Nếu mã cần tìm lớn hơn mã lớn nhất, chỉ giữ các khối bên phải.
6. Nếu mã cần tìm nằm giữa hai đầu mút, tìm trong chính khối vừa đọc. Có thì trả về bản ghi, không có thì báo không tìm thấy.
7. Nếu còn phải tìm tiếp, chọn lại khối giữa của vùng vừa giữ.

Với mã 76766, em thực hiện được ba lần đọc.

- Đọc khối 2. Mã 76766 lớn hơn 33456 nên bỏ khối 1 và 2.
- Đọc khối 3. Mã 76766 lớn hơn 76543 nên bỏ tiếp khối 3.
- Đọc khối 4 và tìm thấy 76766.

Em cũng tự xử lý được ba mã khác nhờ hình ở `lec12-s02-05b`.

- **12121** nhỏ hơn 22222 nên sang khối 1.
- **32343** có ngay trong khối 2 nên trả về bản ghi.
- **32222** nằm giữa 22222 và 33456 nhưng không trùng mã nào trong khối 2 nên báo không có trên bảng ban đầu.

Sở dĩ được phép bỏ cả một phía là vì bảng đã xếp tăng dần theo mã. Khác với quét, em không cần đọc mọi khối trước khối chứa kết quả.

Em vẫn chưa biết phải làm gì khi liên tục rẽ trái hoặc phải đến mức không còn khối nào để xét. Điều kiện kết thúc trong trường hợp này **không rút ra được từ trang chiếu** (`lec12-s02-05b`).

Em cũng hiểu rằng phải so sánh xong mới biết khối tiếp theo. Tuy nhiên, vì sao ba khối 2, 3, 4 nằm sát nhau mà vẫn phải trả đủ ba lần định vị, và đây có phải quy ước riêng của mô hình hay không, thì **không rút ra được từ trang chiếu** (`lec12-s02-03`, `lec12-s02-05`).

#### E. Hai tình huống tìm nhị phân gặp giới hạn — `lec12-s02-07`

**Tìm theo tên.** Em thấy Mozart, Einstein, Katz, Crick không được xếp theo thứ tự chữ cái. Vì vậy, so sánh tên cần tìm với một tên ở giữa không giúp em biết phía nào chắc chắn không chứa kết quả.

**Tìm khi có khối tràn.** Trước đó em tìm 32222 trong khối 2 và kết luận không có. Bây giờ khối 2 đã đầy, bản ghi 32222 lại nằm trong một khối tràn ở cuối tệp. Nếu vẫn chỉ kiểm tra khối 2, em sẽ trả lời sai.

Em hiểu vì sao cách cũ thất bại. Cách xác định và lần tới khối tràn cần kiểm tra, cũng như cách biết trước khối chứa mã mà trang cuối đề cập, **không rút ra được từ trang chiếu** (`lec12-s02-07`).

### 1.3. Em hiểu các công thức như thế nào?

#### Công thức 1. Tổng thời gian I/O — `lec12-s02-03`

\[
T_{\mathrm{I/O}}=b\,t_T+S\,t_S.
\]

Em hiểu thời gian đọc dữ liệu gồm hai khoản.

- \(b\) là số khối thực sự được truyền.
- \(t_T\) là thời gian truyền một khối, bằng 0,1 ms.
- \(S\) là số lần định vị.
- \(t_S\) là thời gian một lần định vị, bằng 4 ms.

Em nhân số lần thực hiện từng thao tác với thời gian của thao tác đó rồi cộng lại để so sánh các cách đọc.

\[
\frac{4}{0{,}1}=40.
\]

Một lần định vị tốn thời gian bằng truyền 40 khối.

Đọc 400 khối liên tục mất 40 ms truyền và 4 ms định vị, tổng cộng 44 ms. Đọc 400 khối rải rác vẫn mất 40 ms truyền nhưng mất tới 1 600 ms định vị, tổng cộng 1 640 ms.

#### Công thức 2. Chi phí tìm mã 76766 — `lec12-s02-05`

Quét đọc bốn khối và định vị một lần.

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

Tìm nhị phân tiết kiệm một lần truyền, được 0,1 ms, nhưng tốn thêm hai lần định vị, mất 8 ms. Cuối cùng tìm nhị phân chậm hơn 7,9 ms.

#### Công thức 3. Xác định khối giữa và cập nhật vùng tìm — `lec12-s02-05b`

\[
lo=1,\qquad hi=b_r,\qquad
mid=\left\lfloor\frac{lo+hi}{2}\right\rfloor.
\]

Em hiểu \(b_r\) là tổng số khối của bảng, \(lo\) và \(hi\) là số thứ tự khối đầu và cuối của vùng còn xét. Em lấy trung bình hai đầu rồi làm tròn xuống để chọn khối cần đọc.

\[
v<\underline K\Rightarrow hi\leftarrow mid-1,
\qquad
v>\overline K\Rightarrow lo\leftarrow mid+1.
\]

Trong đó \(v\) là mã cần tìm, \(\underline K\) và \(\overline K\) lần lượt là mã nhỏ nhất và lớn nhất trong khối vừa đọc.

Em dùng hai phép cập nhật để bỏ khối vừa kiểm tra và toàn bộ phía không thể chứa kết quả. Nếu mã nằm trong khoảng của khối, em tìm trực tiếp trong khối rồi dừng.

#### Công thức 4. Số lần đọc và chi phí xấu nhất — `lec12-s02-06`

Em đã học công thức đếm số lần so sánh của tìm nhị phân ở phần tiên quyết. Bây giờ mỗi phần tử được xét là một khối.

\[
L=\lfloor\log_2 b_r\rfloor+1.
\]

Với bốn khối, số khối còn xét trước mỗi lần đọc là

\[
4\to2\to1.
\]

Em đếm được ba lần đọc.

Với 400 khối,

\[
400\to200\to100\to50\to25\to12\to6\to3\to1.
\]

Em đếm được chín lần đọc. Vì 400 nằm giữa 256 và 512 nên phần nguyên của logarithm cơ số 2 là 8. Sau tám lần thu hẹp, em vẫn phải đọc khối cuối cùng để kiểm tra.

Em ghép các dòng trong bảng chi phí thành

\[
T_{\text{quét}}=t_S+b_r t_T,
\]

\[
T_{\text{nhị phân}}\le
(\lfloor\log_2 b_r\rfloor+1)(t_T+t_S).
\]

Quét phải truyền toàn bộ bảng trong trường hợp xấu nhất nhưng chỉ định vị một lần. Tìm nhị phân có ít lần đọc hơn, mỗi lần gồm cả định vị và truyền.

Trên bảng `takes` đã gặp ở mạch 1, em tính được quét mất 44 ms, còn tìm nhị phân cần nhiều nhất 36,9 ms. Lần này tìm nhị phân nhanh hơn 7,1 ms khi so sánh hai trường hợp xấu nhất.

Em kiểm tra được kết quả bằng cách đếm và dùng công thức đã học. Lập luận tổng quát từ việc loại khối giữa đến cận làm tròn xuống, đặc biệt bước từ 25 xuống 12, chưa được giải thích trực tiếp trên `lec12-s02-06`.

#### Công thức 5. Ngưỡng 330 khối — `lec12-s02-06b`

Em hiểu đường quét tăng đều vì mỗi khối thêm vào làm tăng thời gian truyền 0,1 ms. Đường tìm nhị phân có dạng bậc thang vì chỉ khi số lần đọc tối đa tăng thêm một thì thời gian mới tăng 4,1 ms.

Trong khoảng từ 256 đến 511 khối, tìm nhị phân cần tối đa chín lần đọc, tức 36,9 ms.

\[
4+0{,}1b_r>36{,}9
\iff b_r\ge330.
\]

Em tìm kích thước bảng mà thời gian quét bắt đầu lớn hơn thời gian tìm nhị phân. Với 329 khối, hai cách cùng mất 36,9 ms. Với 330 khối, quét mất 37 ms và tìm nhị phân mất 36,9 ms.

Em hiểu được ngưỡng trong khoảng đang xét. Vì sao từ 512 khối trở đi, mỗi lần đường bậc thang nhảy lên vẫn không làm kết quả đảo chiều nữa thì **không rút ra được từ trang chiếu** (`lec12-s02-06b`).

#### Công thức 6. So với ngân sách thời gian — `lec12-s02-07`

Từ mạch 1, em đã biết một giây có 1 000 ms và hệ thống cần phục vụ 100 truy vấn mỗi giây, nên ngân sách trung bình là 10 ms mỗi truy vấn.

\[
44>10,\qquad36{,}9>10.
\]

Trong trường hợp xấu nhất, cả quét và tìm nhị phân trên 400 khối đều vượt ngân sách đó.

\[
100\cdot9\cdot4{,}1=3\,690\ \mathrm{ms}>1\,000\ \mathrm{ms}.
\]

Em hiểu 100 là số truy vấn, 9 là số lần đọc tối đa của mỗi truy vấn, 4,1 ms là chi phí một lần đọc riêng. Nếu cả 100 truy vấn đều cần chín lần đọc và cộng thời gian I/O của chúng lại, tổng thời gian vượt một giây.

Liệu mọi tập hợp 100 truy vấn đều vượt một giây, hay thời gian trung bình thực tế là bao nhiêu, thì **không rút ra được từ trang chiếu** (`lec12-s02-07`).

---

## 2. Đối chiếu với các đề xuất lần trước

**Bản tám trang có tiến bộ rõ rệt so với bản sáu trang được đánh giá lần trước.** Hai bổ sung có giá trị nhất là trang dạy quy tắc tìm nhị phân `lec12-s02-05b` và trang giải thích sự đảo chiều chi phí `lec12-s02-06b`.

Sinh viên hiện đã có thể tự xử lý nhiều mã khác ngoài 76766 và tính được một kết quả mới là ngưỡng 330 khối. Đây là bước tiến thực chất về khả năng vận dụng.

### 2.1. Mở bài bằng nghịch lý — `lec12-s02-00`

**Mức thực hiện — Giữ được điểm mạnh, chưa thực hiện đề xuất trực quan.**

Câu mở đầu vẫn tốt, đặc biệt là từ “có thể”. Nó đặt đúng vấn đề mà sinh viên vốn quen với độ phức tạp logarithm dễ bỏ qua.

Hình dự đoán ba khối đọc riêng so với bốn khối đọc liền vẫn chưa xuất hiện. Dòng từ khóa còn chiếm khá nhiều diện tích và bị xuống dòng ở cụm “tìm nhị phân”.

### 2.2. Giải thích định vị và truyền khối — `lec12-s02-03`

**Mức thực hiện — Một phần, chưa có cải thiện đáng kể so với bản trước.**

Những điểm tốt được giữ lại gồm hai đơn giá cụ thể, màu cam và xanh nhất quán, quy đổi 40 lần truyền và hai trường hợp cùng đọc 400 khối.

Các đề xuất còn thiếu gồm minh họa đĩa và RAM, quy ước tính phí theo yêu cầu đọc, tên trực tiếp dưới hai dấu ngoặc công thức và ví dụ nhỏ giúp sinh viên tự đếm.

Đây vẫn là một trong những khoảng trống quan trọng nhất của mạch.

### 2.3. Cho sinh viên tự thực hiện phép chọn — `lec12-s02-04`

**Mức thực hiện — Một phần, có cải thiện nhờ trang mới phía sau.**

Câu hỏi trắc nghiệm và hai đường đọc trên cùng bảng vẫn hữu ích. Hai đề xuất thử mã rẽ trái và mã không tồn tại đã được thực hiện ở `lec12-s02-05b`.

Tuy nhiên, trang hiện tại chưa phân biệt rõ mã, bản ghi và khối. Chưa có bộ đếm số lần truyền và định vị. Ảnh trạng thái cuối cho thấy toàn bộ mã và đường đi, nên chưa xác nhận được sinh viên có cơ hội tự chọn khối trước khi nhìn thấy kết quả hay không.

### 2.4. Dạy quy tắc quyết định của thuật toán — `lec12-s02-05`, `lec12-s02-05b`

**Mức thực hiện — Rất tốt đối với quy tắc quyết định, chưa hoàn chỉnh đối với diễn tiến thuật toán.**

Đây là cải thiện lớn nhất của vòng chỉnh sửa.

Trang mới sử dụng đúng khối 2 và bốn trường hợp đã được đề xuất lần trước.

- 12121 buộc phải rẽ trái.
- 76766 buộc phải rẽ phải.
- 32343 nằm trong khối và có mặt.
- 32222 nằm trong khoảng khóa nhưng không có mặt.

Việc đặt 32343 và 32222 trong cùng vùng tô nhạt đặc biệt có giá trị. Sinh viên nhìn thấy rằng **nằm trong khoảng khóa chưa có nghĩa là tồn tại trong khối**.

Trang cũng đã bổ sung đầu vào, đầu ra, cách chọn khối giữa và cách cập nhật hai biên.

Phần chưa hoàn thành là điều kiện lặp và điều kiện vùng tìm rỗng. Ngoài ra, bảng ở `lec12-s02-05` vẫn đồng thời đóng khung và gạch khối đang đọc. Hai dòng tính thời gian vẫn thiếu tên thuật toán.

### 2.5. Tách đếm số vòng khỏi lựa chọn thuật toán — `lec12-s02-06`, `lec12-s02-06b`

**Mức thực hiện — Tốt, có một bổ sung trực quan vượt đề xuất ban đầu.**

Việc tách thành hai trang là quyết định đúng. Trang `lec12-s02-06` tập trung vào số lần đọc và chi phí. Trang `lec12-s02-06b` dành riêng cho câu hỏi khi nào tìm nhị phân có lợi.

Đồ thị đường thẳng và bậc thang là bổ sung rất đáng giữ. Nó giúp sinh viên nhìn thấy quy luật tăng trưởng thay vì chỉ so sánh hai kết quả rời rạc.

Đề xuất tìm điểm hòa vốn cũng đã được phát triển thành kết luận cụ thể từ 330 khối.

Ba phần còn thiếu là giải thích trực quan phép chia đôi có làm tròn, sử dụng lại quy đổi 40 lần truyền và phân biệt rõ ngưỡng của mô hình xấu nhất với kết quả của từng truy vấn.

Riêng đề xuất giới thiệu bảng `takes` ở vòng trước, khi xét đầy đủ `cac-mach-khac.md`, tôi xác nhận sinh viên đã được giới thiệu bảng này ở mạch 1. Chỉ cần nhắc ngắn để nối lại tình huống cũ.

### 2.6. Phân biệt tốc độ và tính đúng đắn — `lec12-s02-07`

**Mức thực hiện — Một phần, có tiến bộ và có điểm bị mất đi.**

Điểm tiến bộ là câu kết đã tạo nhu cầu biết trước khối chứa mã. Đặc biệt, việc dùng lại 32222 từ `lec12-s02-05b` làm cho phản ví dụ khối tràn có ý nghĩa hơn trước.

Câu nhập nhằng về trung bình hai lần đọc trong bản trước đã được bỏ. Tuy nhiên, điều kiện xử lý nối tiếp từng được nêu rõ trong bản trước cũng không còn trên mặt trang hiện tại.

Trang vẫn đặt cạnh nhau hai vấn đề về tính đúng đắn và một vấn đề về hiệu năng. Chưa có đường tìm đúng khi có khối tràn.

### 2.7. Kiểm tra khả năng tự vận dụng

**Mức thực hiện — Một phần.**

Trong ba bài kiểm tra được đề xuất lần trước, bài tìm 12121 và 32222 đã có mặt dưới dạng minh họa có đáp án ở `lec12-s02-05b`.

Hai bài còn lại chưa thấy xuất hiện.

- So sánh 20 khối liên tục với hai khối đọc riêng (`lec12-s02-03`).
- Lựa chọn thuật toán cho bảng 100 khối (`lec12-s02-06b`).

Ngưỡng 330 khối là một bổ sung tốt, nhưng vẫn nên có một câu hỏi để sinh viên tự dự đoán trước khi nhìn thấy công thức và đồ thị.

---

## 3. Những vấn đề cần ưu tiên sửa

### Ưu tiên 1. Giúp sinh viên tự đếm số lần định vị — `lec12-s02-03`, `lec12-s02-05`

Đây hiện là điểm yếu lớn nhất.

Sinh viên nhìn hình và thấy quét đọc khối 1, 2, 3, 4, còn tìm nhị phân đọc khối 2, 3, 4. Cả hai đường đều đi qua những khối liền nhau.

Một thắc mắc hoàn toàn hợp lý là vì sao đường thứ hai phải trả ba lần định vị.

Câu “khối kế chỉ biết sau khi so” giải thích sự phụ thuộc giữa các quyết định của thuật toán. Nó chưa đủ để suy ra chi phí định vị trên mọi thiết bị lưu trữ.

Cần phát biểu rõ giả thiết của mô hình ngay khi giới thiệu công thức.

### Ưu tiên 2. Hoàn thiện điều kiện kết thúc — `lec12-s02-05b`

Trang mới đã dạy rất tốt cách rẽ trái, rẽ phải và kiểm tra trong khối. Chỉ còn thiếu một tình huống cơ bản là không tìm thấy vì vùng còn xét trở thành rỗng.

Mã 32222 chưa kiểm tra được tình huống này vì thuật toán dừng ngay trong khối giữa.

### Ưu tiên 3. Làm chính xác phạm vi kết luận — `lec12-s02-06b`, `lec12-s02-07`

Hai câu dễ được sinh viên ghi nhớ quá mức là:

- Tìm nhị phân nhanh hơn quét từ 330 khối.
- Cả hai cách vượt 10 ms.

Câu thứ nhất cần gắn với đơn giá, cách tổ chức tệp và trường hợp xấu nhất. Câu thứ hai cần phân biệt giữa không bảo đảm đáp ứng mục tiêu và chắc chắn không đạt mục tiêu trung bình.

### Ưu tiên 4. Nối kết quả số với trực giác — `lec12-s02-03`, `lec12-s02-06b`

Bản mới đã có đồ thị rất tốt. Tuy nhiên, sinh viên vẫn chưa được hướng dẫn sử dụng kết quả nổi bật nhất của trang đầu để giải thích ngưỡng ở trang sau.

Một lần định vị tương đương 40 lần truyền chính là chìa khóa giúp sinh viên tự tìm ra 329 và 330 mà chưa cần vẽ đồ thị.

---

## 4. Góp ý cụ thể cho từng trang

### 4.1. `lec12-s02-00` — Đặt một câu hỏi giữ được đến cuối ví dụ

Giữ câu mở đầu. Thay dòng từ khóa bằng câu hỏi và hình nhỏ.

> **Đọc ba khối có chắc nhanh hơn đọc bốn khối?**

**Hình đề xuất**

Vẽ hai hàng bốn khối cùng kích thước. Hàng trên có một mũi tên liên tục qua cả bốn khối, ghi “Quét, 4 khối”. Hàng dưới có ba mũi tên riêng tới các khối 2, 3, 4, ghi “Tìm nhị phân, 3 khối”.

Chưa ghi thời gian.

Có thể thêm một dòng nhỏ nhắc lại mục tiêu đã học.

> Trên bảng `takes`, mỗi lượt tìm có ngân sách trung bình 10 ms.

Cách mở này giúp sinh viên giữ được cả câu hỏi thuật toán lẫn mục tiêu ứng dụng.

### 4.2. `lec12-s02-03` — Dạy cách đếm trước khi tính

#### Minh họa hai thao tác

Vẽ tám khối trên đĩa và một vùng RAM phía trên.

1. Khoanh khối 6.
2. Vẽ mũi tên xanh đến khối 6, ghi “Định vị, 4 ms”.
3. Vẽ một bản sao màu cam của khối 6 đi lên RAM, ghi “Truyền một khối, 0,1 ms”.
4. Đọc tiếp khối 7 trong cùng lượt, chỉ thêm một mũi tên cam.

Đặt cạnh hình ba kết quả.

- Một khối đọc riêng mất 4,1 ms.
- Hai khối đọc liên tục mất 4,2 ms.
- Hai yêu cầu đọc riêng mất 8,2 ms.

Đặt ngay dưới hình quy ước quan trọng.

> Trong mô hình của bài, mỗi lượt đọc liên tục được tính một lần định vị. Mỗi yêu cầu đọc độc lập cũng được tính một lần định vị, kể cả khi các khối tình cờ nằm cạnh nhau.

#### Đơn giản hóa công thức và hình lớn

Thay `(1)` và `(2)` bằng tên trực tiếp.

\[
T_{\mathrm{I/O}}=
\underbrace{b\,t_T}_{\text{thời gian truyền}}
+
\underbrace{S\,t_S}_{\text{thời gian định vị}}.
\]

Hình 400 khối hiện có một thanh gốc rất ngắn và một phần phóng lớn bằng nét đứt. Ở khoảng cách xa, sinh viên có thể nhầm phần phóng lớn với thanh cùng thang đo.

Nên ghi rõ “Phóng đại thanh 44 ms”, đưa nhãn của các đoạn ngắn ra ngoài và tăng kích thước chữ trong hình.

Kết trang bằng câu hỏi:

> Nếu phải định vị thêm một lần, cần tránh truyền bao nhiêu khối mới có lợi?

Đáp án cần phân biệt đúng 40 khối thì hòa vốn, trên 40 khối mới có lợi.

### 4.3. `lec12-s02-04` — Phân biệt mã, bản ghi và khối

Đề nghị sửa phần giới thiệu thành:

> Bảng giảng viên được xếp tăng dần theo ID. Mỗi ID là duy nhất. Mỗi khối chứa ba bản ghi.
>
> Hãy lấy bản ghi giảng viên có ID bằng 76766.

Dưới hình ghi “Mỗi ô chỉ hiển thị ID của một bản ghi”.

Khi tìm thấy 76766, có thể phóng to một bản ghi gồm ba trường ID, tên và khoa, trong đó hai trường chưa cần dùng được biểu diễn bằng dấu ba chấm.

Sinh viên sẽ phân biệt được mã dùng để so sánh, bản ghi cần trả về và khối phải đọc từ đĩa.

#### Cho sinh viên quyết định trước khi mở khối

Nếu chưa có hiệu ứng này, nên tổ chức trình chiếu theo bốn trạng thái.

1. Bốn khối đóng, chỉ thấy số thứ tự.
2. Mở lần lượt theo đường quét, đồng thời cập nhật số lần truyền và định vị.
3. Đóng lại các khối, hỏi tìm nhị phân nên mở khối nào trước.
4. Sau từng lần mở, yêu cầu sinh viên chọn vùng còn lại rồi mới hiện mũi tên tiếp theo.

Ở trạng thái cuối, đặt hai bộ đếm cạnh nhau.

- Quét có 4 lần truyền và 1 lần định vị.
- Tìm nhị phân có 3 lần truyền và 3 lần định vị.

Lúc này câu hỏi trắc nghiệm sẽ kiểm tra đúng khả năng suy luận từ chi phí I/O.

### 4.4. `lec12-s02-05` — Tách trạng thái trước và sau khi so sánh

Ở vòng đầu, khối 2 vừa được đóng khung vừa bị gạch ngang. Hai dấu hiệu này thuộc hai thời điểm khác nhau của thuật toán.

Nếu tiếp tục dùng bảng, nên thay cột “Khối còn xét” bằng hai cột **Trước khi đọc** và **Sau khi so sánh**.

- Vòng 1 bắt đầu với các khối 1, 2, 3, 4. Đọc khối 2, còn 3 và 4.
- Vòng 2 bắt đầu với 3 và 4. Đọc khối 3, còn 4.
- Vòng 3 bắt đầu với 4. Đọc khối 4, tìm thấy kết quả.

Dùng một quy ước nhất quán xuyên suốt hình và bảng. Viền đậm biểu thị khối đang đọc, nền xám biểu thị khối đã loại.

#### Thể hiện trực tiếp nguyên nhân chậm hơn

Ghi tên thuật toán cạnh từng công thức.

\[
T_{\text{quét}}=0{,}4+4=4{,}4\ \mathrm{ms},
\]

\[
T_{\text{nhị phân}}=0{,}3+12=12{,}3\ \mathrm{ms}.
\]

**Hình đề xuất**

Vẽ hai thanh thời gian cùng thang đo từ 0 đến 13 ms.

- Thanh quét gồm một đoạn xanh 4 ms và bốn đoạn cam 0,1 ms.
- Thanh tìm nhị phân gồm ba cặp xanh–cam, mỗi cặp dài 4,1 ms.
- Giữa các cặp đặt dấu nhỏ ghi “So sánh, chọn khối tiếp theo”. Không cộng thời gian CPU vào thanh I/O.

Chốt bằng một câu:

> Bớt một lần truyền tiết kiệm 0,1 ms, nhưng thêm hai lần định vị mất 8 ms. Quét nhanh hơn 7,9 ms.

### 4.5. `lec12-s02-05b` — Giữ hình bốn quyết định, bổ sung trường hợp hết khối

Đây là trang có chất lượng sư phạm tốt nhất của bản sửa.

Tôi đề nghị giữ hình hiện tại, đặc biệt là dải khoảng khóa và sự đối chiếu giữa 32222 với 32343.

Có thể cho bốn mã xuất hiện lần lượt và yêu cầu sinh viên dự đoán trước khi hiện nhãn “sang trái”, “sang phải”, “có”, “không có”.

Bổ sung một câu ngay trên phần công thức.

> Giả sử mọi bản ghi nằm trong dãy khối chính đã xếp tăng theo khóa, chưa có khối tràn.

Bổ sung điều kiện lặp và kết thúc.

\[
\text{Lặp khi }lo\le hi.
\]

> Khi \(lo>hi\), không còn khối nào có thể chứa mã cần tìm. Trả về “không có”.

#### Một ví dụ nhỏ còn thiếu

Hỏi sinh viên tìm mã **40000** trên chính bảng này.

- Đọc khối 2. Vì 40000 lớn hơn 33456, giữ khối 3 và 4.
- Đọc khối 3. Vì 40000 nhỏ hơn 45565, bỏ khối 3 và 4.
- Không còn khối nào để xét, kết luận không có.

Vẽ ba trạng thái của bốn khối, trạng thái cuối cả bốn khối đều được làm mờ.

Ví dụ này hoàn thiện một điểm quan trọng. Thuật toán có hai cách kết luận không tồn tại: kiểm tra trong khoảng khóa nhưng không thấy, hoặc loại hết các khối có thể chứa kết quả.

Có thể thêm một câu hỏi vận dụng rất ngắn:

> Nếu tìm 32343 thì cách nào nhanh hơn?

Tìm nhị phân gặp ngay ở khối 2, mất 4,1 ms. Quét phải đọc hai khối, mất 4,2 ms nếu dừng khi gặp khóa chính.

Ngay trên cùng bảng bốn khối, kết quả đã đảo chiều khi thay mã cần tìm. Đây là cách chuẩn bị tự nhiên cho khái niệm trường hợp xấu nhất ở trang sau.

### 4.6. `lec12-s02-06` — Cho sinh viên nhìn thấy nguồn gốc của logarithm

Bản mới đã giảm tải so với trước, nhưng trang này vẫn có nhiều thành phần toán học cùng xuất hiện.

Nên bắt đầu bằng dãy bốn khối quen thuộc, sau đó mới chuyển sang 400 khối. Ghi rõ hai nhãn “Số khối còn xét” và “Lần đọc thứ mấy”.

#### Giải thích bước 25 xuống 12

**Hình đề xuất**

Vẽ một hàng 25 ô nhỏ.

- 12 ô bên trái.
- Một ô giữa được tô đậm, ghi “Đã đọc”.
- 12 ô bên phải.

Sau khi kiểm tra ô giữa, làm mờ một phía và giữ phía còn lại. Sinh viên sẽ nhìn thấy chỉ còn tối đa 12 khối.

Đặt cạnh đó hình bốn ô. Chọn ô thứ hai, bên trái còn một ô, bên phải còn hai ô. Trong trường hợp xấu nhất, giữ phía có hai ô.

Từ hai hình này có thể phát biểu quy tắc:

> Sau mỗi lần đọc chưa kết thúc, số khối còn xét nhiều nhất bằng một nửa số khối trước đó, làm tròn xuống.

Nếu muốn trình bày bước chứng minh ngắn, chỉ cần thêm

\[
\text{Sau }k\text{ lần đọc, còn tối đa }
\left\lfloor\frac{b_r}{2^k}\right\rfloor
\text{ khối}.
\]

Sau tám lần thu hẹp từ 400 khối, còn tối đa một khối. Cần lần đọc thứ chín để kiểm tra khối đó.

Đây là lời giải thích trực quan cho cả dấu làm tròn xuống và số \(+1\), đồng thời tận dụng được kiến thức đã giới thiệu ở `lec12-s01-02`.

#### Nối lại tình huống ban đầu

Thay nhãn `takes` đơn lẻ bằng:

> Trở lại bảng đăng ký học `takes`, gồm 400 khối liền nhau, tìm theo khóa chính.

Sau hai kết quả 44 ms và 36,9 ms, đặt câu hỏi dẫn sang trang kế:

> Vì sao tìm nhị phân thua ở bốn khối nhưng thắng ở 400 khối?

### 4.7. `lec12-s02-06b` — Từ đồ thị đến nguyên tắc lựa chọn

Đồ thị mới là một cải thiện đáng kể. Nó cho thấy được cả xu hướng tăng đều của quét lẫn sự tăng theo từng bậc của tìm nhị phân.

Tôi đề nghị giữ đồ thị và thực hiện bốn chỉnh sửa.

#### A. Nêu rõ phạm vi của kết luận

Có thể đổi tiêu đề thành:

> **Với đơn giá đã cho, tìm nhị phân thắng từ 330 khối trong trường hợp xấu nhất**

Hoặc dùng tiêu đề ngắn hơn “Khi nào tìm nhị phân nhanh hơn quét?” và ghi giả thiết ngay dưới tiêu đề.

Mốc 330 phụ thuộc vào tỷ lệ giữa thời gian định vị và thời gian truyền, cách bố trí tệp và cách tính phí cho mỗi lần đọc. Đây cũng là so sánh chi phí xấu nhất của hai thuật toán.

#### B. Dùng lại quy đổi 40 lần truyền

Trước khi giải bất phương trình, cho sinh viên dự đoán bằng chi phí tương đương.

Với **4 khối**, tìm nhị phân tiết kiệm một lần truyền nhưng phải định vị thêm hai lần, tương đương 80 lần truyền.

\[
1<80.
\]

Với **400 khối**, tìm nhị phân tiết kiệm 391 lần truyền nhưng phải định vị thêm tám lần, tương đương 320 lần truyền.

\[
391>320.
\]

**Hình đề xuất**

Vẽ hai nhóm thanh ngang. Mỗi nhóm có một thanh cam biểu diễn thời gian truyền tiết kiệm được và một thanh xanh biểu diễn thời gian định vị tăng thêm.

- Nhóm bốn khối có hai nhãn 0,1 ms và 8 ms. Quét nhanh hơn 7,9 ms.
- Nhóm 400 khối có hai nhãn 39,1 ms và 32 ms. Tìm nhị phân nhanh hơn 7,1 ms.

Có thể dùng hình này ở một lượt trình chiếu trước khi hiện đồ thị để tránh làm trang quá dày.

Nguyên tắc cần nhớ là:

> **Tìm nhị phân có lợi khi thời gian tiết kiệm nhờ truyền ít khối hơn lớn hơn thời gian định vị tăng thêm.**

#### C. Cho sinh viên tự tìm điểm hòa vốn

Trong khoảng 256–511 khối, tìm nhị phân đọc tối đa chín khối và định vị thêm tám lần so với quét.

Tám lần định vị tương đương truyền 320 khối. Cộng thêm chín khối mà tìm nhị phân vẫn phải truyền, ta có

\[
320+9=329.
\]

Sinh viên có thể tìm ra điểm hòa vốn trước khi giải bất phương trình.

Nên đặt một khung phóng nhỏ quanh giao điểm trên đồ thị.

- 328 khối, quét 36,8 ms, nhị phân 36,9 ms.
- 329 khối, hai cách cùng 36,9 ms.
- 330 khối, quét 37 ms, nhị phân 36,9 ms.

Đây là cách giải thích rất tự nhiên cho việc kết luận bắt đầu từ 330 thay vì 329.

#### D. Hoàn thiện lập luận cho các bảng lớn hơn

Kết luận toàn cục của trang là đúng theo mô hình đã cho, nhưng bất phương trình đang trình bày chỉ chứng minh trực tiếp cho khoảng 256–511.

Tại đúng 512 khối, chi phí tìm nhị phân phải nhảy lên bậc mới.

\[
T_{\text{quét}}=55{,}2\ \mathrm{ms},
\qquad
T_{\text{nhị phân}}=41\ \mathrm{ms}.
\]

Hình hiện tại kết thúc ở 512 mà chưa thể hiện rõ bước nhảy này.

Nên kéo đồ thị qua 512 một đoạn và ghi chú:

> Từ 512 khối, mỗi lần số khối gấp đôi, chi phí quét tăng ít nhất 51,2 ms, còn chi phí tìm nhị phân chỉ tăng 4,1 ms.

Trong mỗi bậc, quét tiếp tục tăng còn chi phí xấu nhất của tìm nhị phân giữ nguyên. Vì vậy, sau mốc này lợi thế không bị đảo ngược.

### 4.8. `lec12-s02-07` — Tách hai câu hỏi “đủ nhanh chưa?” và “có tìm đúng không?”

Đây là trang cần chỉnh sửa nhiều nhất về bố cục và kết luận.

Tiêu đề “Hai giới hạn” có thể giữ nếu tổ chức thành hai nhóm nội dung rõ ràng.

#### A. Tìm nhị phân đã đủ nhanh chưa?

Nhắc lại giả thiết xử lý I/O nối tiếp và ngân sách trung bình từ mạch 1.

> Mục tiêu 100 truy vấn mỗi giây cho ta ngân sách trung bình 10 ms mỗi truy vấn.

Giữ hai kết quả 44 ms và 36,9 ms, nhưng sửa câu kết thành:

> Trên 400 khối, tìm nhị phân có chi phí xấu nhất thấp hơn quét. Cả hai đều chưa bảo đảm mục tiêu 100 truy vấn mỗi giây trong trường hợp xấu nhất.

Phép tính 3 690 ms cần có chú thích:

> Nếu cả 100 truy vấn đều cần chín lần đọc riêng.

Điểm này quan trọng vì chi phí xấu nhất vượt 10 ms chưa cho phép kết luận chi phí trung bình chắc chắn vượt 10 ms.

**Hình đề xuất**

Dùng lại dạng thanh thời gian của `lec12-s01-04b`, cùng một vạch đứng tại 10 ms.

- Hai lần đọc riêng, 8,2 ms.
- Ba lần đọc riêng, 12,3 ms.
- Tìm nhị phân xấu nhất, 36,9 ms.
- Quét toàn bảng, 44 ms.

Sinh viên sẽ nhìn thấy ngay khoảng cách giữa phương pháp vừa học và mục tiêu ban đầu.

#### B. Khi nào tìm nhị phân có thể bỏ sót kết quả?

**Trường hợp tìm theo tên**

Hình hiện tại đã có bốn tên nhưng chưa cho sinh viên chứng kiến một quyết định sai cụ thể.

Hãy hỏi:

> Tìm Mozart. Sau khi đọc khối có Einstein, có thể loại bỏ phía bên trái không?

Theo thứ tự chữ cái, Mozart đứng sau Einstein. Nếu áp dụng máy móc quy tắc tìm nhị phân theo tên, sinh viên sẽ đi sang phải. Nhưng Mozart lại ở khối 1 bên trái.

Vẽ một mũi tên đi sai sang phải rồi khoanh Mozart trong phần vừa bị loại. Chốt rằng chỉ được loại một phía khi thứ tự lưu trữ bảo đảm phía đó không thể chứa kết quả.

**Trường hợp khối tràn**

Tận dụng trực tiếp hình và kết quả ở `lec12-s02-05b`.

Cho hiện lần lượt ba trạng thái:

1. Bảng ban đầu chưa có 32222. Tìm trong khối 2 và báo không có là đúng.
2. Chèn 32222 vào bảng. Khối 2 đầy nên bản ghi được đưa vào khối tràn.
3. Tìm lại 32222. Thuật toán cũ vẫn báo không có, nhưng lần này kết quả sai.

Nếu muốn minh họa cách tìm đúng, vẽ thêm một liên kết được lưu từ khối 2 tới khối tràn và đường tìm lần theo liên kết đó. Phân biệt nó với nét đứt biểu diễn quá trình chèn.

Câu chốt nên là:

> Nếu bản ghi có thể nằm ngoài dãy khối chính đã sắp xếp, chỉ tìm trong dãy khối chính có thể bỏ sót kết quả.

#### C. Tạo cầu nối sang chỉ mục

Câu “cần biết trước khối chứa mã” hiện nay đã đi đúng hướng. Có thể biến nó thành một câu hỏi cụ thể hơn.

> Có thể dành một khối để chỉ đường, rồi đọc thẳng một khối dữ liệu hay không?

Phía trên bốn khối giảng viên, cho hiện bốn mốc nhỏ.

- 10101 → khối 1.
- 22222 → khối 2.
- 45565 → khối 3.
- 76766 → khối 4.

Cho sinh viên thử tìm 83821 và chọn mốc lớn nhất không vượt quá mã cần tìm.

Nếu bảng chỉ đường vừa một khối, một lần đọc bảng chỉ đường và một lần đọc dữ liệu mất 8,2 ms. Đây là động cơ trực tiếp để học chỉ mục thưa ở `lec12-s03-01`.

Chỉ cần dừng ở câu hỏi và hình gợi ý vì mạch sau đã có phần triển khai. Không cần trình bày toàn bộ thuật toán chỉ mục ngay tại đây.

---

## 5. Đề xuất tổ chức lại toàn mạch

Tôi đề nghị giữ hai trang mới. Cấu trúc tám trang hiện tại về cơ bản đã hợp lý.

1. **`lec12-s02-00` — Đọc ít khối hơn có chắc nhanh hơn?**
   Đặt tình huống ba khối đọc riêng và bốn khối đọc liền.

2. **`lec12-s02-03` — Một lần đọc phải trả những chi phí nào?**
   Minh họa thao tác, dạy cách đếm và chốt quy đổi 40 lần truyền.

3. **`lec12-s02-04` — Tìm 76766 phải mở những khối nào?**
   Cho sinh viên tự chọn khối và đếm chi phí.

4. **`lec12-s02-05` — Vì sao ba khối lại chậm hơn bốn khối?**
   Đối chiếu đường đọc, số lần định vị và hai thanh thời gian.

5. **`lec12-s02-05b` — Nếu thay mã cần tìm thì làm thế nào?**
   Tổng quát hóa bằng bốn quyết định và điều kiện hết vùng tìm.

6. **`lec12-s02-06` — Vì sao 400 khối chỉ cần tối đa chín lần đọc?**
   Nối phép loại khối giữa với logarithm và bảng chi phí.

7. **`lec12-s02-06b` — Khi nào tìm nhị phân có lợi?**
   Dự đoán bằng quy đổi 40, tìm điểm hòa vốn rồi kiểm tra bằng đồ thị.

8. **`lec12-s02-07` — Đã đủ nhanh và tìm đúng trong mọi trường hợp chưa?**
   Kiểm tra ngân sách, minh họa hai giả thiết bị vi phạm và dẫn sang chỉ mục.

Nếu có thể thêm một trang nữa, tôi ưu tiên tách `lec12-s02-07` thành hai trang về hiệu năng và tính đúng đắn. Nếu giữ tám trang, nên dùng hai trạng thái trình chiếu thay thế nội dung trên trang cuối.

## 6. Ba câu hỏi kiểm tra khả năng tự vận dụng

Những câu hỏi này có thể dùng ngay trên mặt trang, trước khi hiện đáp án.

### Câu 1. Tự đếm chi phí — `lec12-s02-03`

> Đọc liên tục 20 khối hay đọc riêng hai khối nhanh hơn?

- Đọc liên tục 20 khối mất \(4+20\cdot0{,}1=6\) ms.
- Đọc riêng hai khối mất \(2\cdot4{,}1=8{,}2\) ms.

Đọc 20 khối nhanh hơn. Sinh viên cần giải thích được vì sao tiết kiệm một lần định vị đủ bù cho 18 lần truyền tăng thêm.

### Câu 2. Tự chạy thuật toán — `lec12-s02-05b`, `lec12-s02-07`

> Trên bảng ban đầu, hãy tìm 12121, 32222 và 40000. Mỗi lần mở khối nào? Vì sao được dừng?

- 12121 đi qua khối 2 rồi khối 1 và tìm thấy.
- 32222 chỉ đọc khối 2, nằm trong khoảng khóa nhưng không có mặt.
- 40000 đọc khối 2 rồi khối 3, sau đó vùng tìm rỗng.

Sau khi chèn 32222 vào khối tràn, hỏi lại vì sao kết luận cũ không còn đúng.

Câu này kiểm tra được cả hai hướng rẽ, hai cách kết luận không tồn tại và giả thiết về tổ chức dữ liệu.

### Câu 3. Tự lựa chọn thuật toán — `lec12-s02-06b`

> Một bảng gồm 100 khối liền nhau, xếp theo khóa chính. Trong trường hợp xấu nhất, cách nào nhanh hơn?

Quét mất

\[
4+100\cdot0{,}1=14\ \mathrm{ms}.
\]

Tìm nhị phân cần tối đa bảy lần đọc, mất

\[
7\cdot4{,}1=28{,}7\ \mathrm{ms}.
\]

Quét nhanh hơn.

Nên yêu cầu sinh viên giải thích thêm bằng quy đổi 40 lần truyền. Tìm nhị phân tiết kiệm 93 lần truyền nhưng phải định vị thêm sáu lần, tương đương 240 lần truyền.

---

## 7. Đánh giá tổng kết

Bản sửa đã giải quyết tốt hai hạn chế lớn của vòng trước. Sinh viên có thể tự quyết định hướng tìm với nhiều mã khác nhau nhờ `lec12-s02-05b`, đồng thời nhìn thấy sự thay đổi tương quan chi phí theo kích thước bảng nhờ `lec12-s02-06b`.

**Điểm tiến bộ đáng giá nhất là sinh viên đã có thể đi từ ví dụ cụ thể đến quy tắc thuật toán và từ hai kết quả số đến một ngưỡng lựa chọn.**

Ba việc nên ưu tiên trong vòng sửa tiếp theo:

1. Minh họa và phát biểu rõ quy ước tính phí định vị cho từng yêu cầu đọc (`lec12-s02-03`, `lec12-s02-05`).
2. Hoàn thiện điều kiện kết thúc thuật toán, dùng mã 40000 để minh họa vùng tìm rỗng (`lec12-s02-05b`).
3. Làm rõ phạm vi của ngưỡng 330 khối và phân biệt chi phí xấu nhất với ngân sách trung bình 10 ms (`lec12-s02-06b`, `lec12-s02-07`).

Tôi chưa chấm từ 9 cho ba tiêu chí có điều kiện trong yêu cầu vì phần kể lại vẫn còn những khoảng trống về cách đếm định vị, điều kiện kết thúc và phạm vi suy luận từ công thức chi phí.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

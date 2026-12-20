# Nhận xét của Codex: storyboard mạch 5 "— Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach5-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 9,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Bitmap Index và chỉ mục đảo", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard sau chỉnh sửa — Bài 12, mạch 5: Bitmap Index và chỉ mục đảo

## 1. Kể lại như sinh viên

*Trong mục này, em chỉ sử dụng nội dung “Mặt trang”, các bảng bit và hình dự kiến. Em chưa đọc ghi chú bài giảng, phần giải thích quyết định thiết kế hay nhận xét lần trước.*

### 1.1. Ý đồ của phần này

Em cần tìm những bản ghi thỏa nhiều điều kiện hoặc những tài liệu chứa các từ khóa cho trước. Nếu kết hợp được các tập kết quả trước khi đọc bản ghi, em có thể tránh đọc những khối dữ liệu không cần thiết. Phần này đi từ việc biểu diễn tập kết quả bằng các hàng bit, sang việc lưu danh sách những tài liệu khớp, rồi tìm phần chung của các danh sách và mở rộng thành bài toán tìm tài liệu chứa đủ số từ khóa yêu cầu.

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng.** Mỗi giá trị của một thuộc tính được biểu diễn bằng một hàng bit, mỗi cột ứng với một bản ghi.

Em thực hiện lần lượt như sau.

1. Đánh số các bản ghi theo thứ tự.
2. Chọn một giá trị cần lập chỉ mục, chẳng hạn khoa Finance.
3. Đi qua các vị trí bản ghi, ghi 1 nếu bản ghi còn tồn tại và thuộc khoa Finance, ghi 0 trong những trường hợp còn lại.
4. Làm tương tự với các giá trị khác. Tập hợp những hàng này tạo thành chỉ mục bitmap.

Trong ví dụ, Finance có hai vị trí 2 và 9. Lương đúng 80 000 có hai vị trí 9 và 12.

Cách biểu diễn này hữu ích vì khi nhìn xuống cùng một cột của nhiều hàng, em luôn đang xét cùng một người. Em có thể kiểm tra nhiều điều kiện mà chưa cần lấy nội dung bản ghi.

Các chỉ mục đã học ở phần trước trả về kết quả dưới dạng nào và vì sao cần chuyển sang cách biểu diễn này, **không rút ra được từ trang chiếu** `lec12-s05-00`, `lec12-s05-01`.

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01` đến `lec12-s05-04`

**Ý tưởng.** Dùng các bit cùng vị trí để xác định một bản ghi có thỏa điều kiện kết hợp hay không.

Với truy vấn Finance và lương đúng 80 000, em giữ những cột mà cả hai hàng đều có bit 1. Chỉ còn cột 9, tức Singh.

Với truy vấn tiếp theo, em làm như sau.

1. Tìm những người thuộc Comp. Sci. hoặc Physics bằng cách giữ cột có ít nhất một bit 1 trong hai hàng khoa.
2. Em thu được các vị trí 1, 4, 6, 7 và 11.
3. Đối chiếu hàng kết quả với hàng lương từ 80 000 trở lên.
4. Chỉ giữ những cột có bit 1 ở cả hai hàng.
5. Còn ba vị trí 4, 6 và 11.

Nếu chỉ cần biết số người, em đếm ba bit 1. Nếu cần lấy tên, em đọc khối 2 và khối 4.

Khác với việc tra riêng một giá trị, em có thể kết hợp nhiều điều kiện bằng các phép logic. Máy còn xử lý được nhiều vị trí cùng lúc theo từng từ máy.

Em nhận ra hàng lương đúng 80 000 khác hàng lương từ 80 000 trở lên. Tuy nhiên, hàng thứ hai được lập sẵn theo khoảng hay được tạo bằng cách kết hợp nhiều hàng lương cụ thể, **không rút ra được từ trang chiếu** `lec12-s05-02`.

#### C. Phủ định bằng bitmap tồn tại — `lec12-s05-04`

**Ý tưởng.** Muốn tìm những người không thuộc một khoa, em đảo hàng bit của khoa đó rồi loại các vị trí đã bị xóa.

1. Lấy hàng Comp. Sci.
2. Đổi các bit 0 thành 1 và các bit 1 thành 0.
3. Em đếm được chín vị trí được chọn.
4. Quan sát cột 4, em thấy Einstein đã bị xóa nhưng vị trí này vẫn được chọn sau phép đảo.
5. Đối chiếu với hàng đánh dấu sự tồn tại của bản ghi.
6. Chỉ giữ những vị trí vừa được chọn sau phép đảo vừa còn bản ghi.

Kết quả còn tám người.

Khác với AND và OR, phép đảo có thể biến một vị trí trống thành một kết quả tưởng như hợp lệ. Hàng tồn tại giúp em loại trường hợp đó.

Em có thể tự giải thích được cả thao tác và lý do cần thao tác này từ bảng bit.

#### D. Chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng.** Với mỗi từ khóa, chỉ lưu số của những tài liệu chứa từ đó, theo thứ tự tăng.

Em có thể tự dựng lại chỉ mục trong ví dụ.

1. Đọc tài liệu 1, ghi số 1 vào danh sách của `data` và `clean`.
2. Đọc tài liệu 2, ghi số 2 vào danh sách của `data` và `base`.
3. Đọc tài liệu 3, ghi số 3 vào danh sách của `clean` và `base`.
4. Giữ các số trong mỗi danh sách theo thứ tự tăng nghiêm ngặt. Một số tài liệu không được lặp lại trong cùng danh sách.

Bây giờ, muốn tìm những tài liệu chứa `data`, em tra danh sách của từ đó và nhận được tài liệu 1 và 2.

Bitmap `110` cũng biểu diễn đúng hai tài liệu này. Bitmap dành một vị trí cho mọi tài liệu, còn danh sách chỉ ghi số của những tài liệu khớp.

Từ điều kiện dung lượng ở trang trước, em suy ra danh sách có thể gọn hơn khi số tài liệu chứa từ khóa đủ ít. Ví dụ ba tài liệu giúp em hiểu cách đổi biểu diễn, dù chưa cho em thấy một trường hợp danh sách thực sự tiết kiệm dung lượng.

#### E. Giao hai danh sách đảo bằng hai con trỏ — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng.** Đi đồng thời trên hai danh sách đã xếp tăng, giữ số chung và bỏ qua số nhỏ hơn khi hai số đang xét khác nhau.

Với truy vấn `data AND clean`, em làm như sau.

1. Đặt hai con trỏ ở đầu hai danh sách.
2. Cả hai cùng chỉ số 1. Em ghi 1 vào kết quả và dịch cả hai con trỏ.
3. Bây giờ một bên chỉ số 2, bên kia chỉ số 3.
4. Bên thứ hai đã tới 3, những số phía sau chỉ có thể lớn hơn. Em bỏ qua 2 và dịch con trỏ thứ nhất.
5. Danh sách thứ nhất đã hết, em dừng.

Kết quả là tài liệu 1, sau hai lần so sánh.

Khác với bitmap, em đối chiếu trực tiếp các số tài liệu có mặt trong danh sách. Nhờ thứ tự tăng, mỗi lần so sánh em đều có thể tiến lên mà không cần quay lại.

Em hiểu vì sao có thể bỏ số 2 trong ví dụ. Tuy nhiên, lập luận tổng quát bảo đảm rằng **mọi số chung đều được xuất, mỗi số đúng một lần**, kể cả khi một danh sách hết trước, **không rút ra được từ trang chiếu** `lec12-s05-08` một cách đầy đủ.

Quy tắc trộn hai danh sách để lấy hợp hoặc hiệu cũng **không rút ra được từ trang chiếu** `lec12-s05-07` đến `lec12-s05-09`.

#### F. Tìm tài liệu chứa ít nhất một số từ khóa cho trước — `lec12-s05-09`

**Ý tưởng.** Một tài liệu được chọn nếu số từ khóa truy vấn mà nó chứa đạt ngưỡng yêu cầu.

Em hiểu hai trường hợp đặc biệt.

- Nếu phải chứa tất cả các từ, em tìm tài liệu chung của tất cả danh sách.
- Nếu chỉ cần chứa một từ, em lấy những tài liệu xuất hiện trong ít nhất một danh sách.

So với phép giao hai danh sách, yêu cầu này cho phép có nhiều từ khóa hơn và cho phép một tài liệu thiếu một số từ.

Nếu tự quay lại ví dụ ba tài liệu ở `lec12-s05-06`, em nhận ra mỗi tài liệu chứa hai trong ba từ `data`, `clean`, `base`. Vì vậy cả ba tài liệu đều đáp ứng yêu cầu chứa ít nhất hai từ.

Em có thể nghĩ đến việc đếm xem mỗi số tài liệu xuất hiện trong bao nhiêu danh sách. Tuy nhiên, cách tổ chức việc đếm, thứ tự xét các số và cách dịch con trỏ khi có nhiều danh sách **không rút ra được từ trang chiếu** `lec12-s05-09`.

### 1.3. Các công thức và ký hiệu chính

#### A. Bitmap của một giá trị — `lec12-s05-01`

- \(n_r\) là số vị trí bản ghi cần biểu diễn.
- \(j\) là vị trí đang xét.
- \(A\) là thuộc tính, chẳng hạn khoa.
- \(a\) là một giá trị của thuộc tính, chẳng hạn Finance.
- \(B_a\) là hàng bit ứng với giá trị đó.

Bit ở vị trí \(j\) cho em biết bản ghi tại vị trí ấy có còn tồn tại và mang giá trị cần tìm hay không.

Em dùng các hàng bit có cùng cách đánh số để kết hợp điều kiện.

#### B. Phủ định có kiểm tra tồn tại — `lec12-s05-04`

\[
\overline{B_a}\wedge E
\]

Phần đầu đảo các vị trí được chọn và không được chọn. Hàng \(E\) cho biết những vị trí còn bản ghi. Phép AND loại các vị trí đã bị xóa khỏi kết quả sau phép đảo.

Em kiểm tra được tác dụng của từng thành phần tại cột 4 và bằng hai số đếm 9, 8.

#### C. Số phép toán trên từ máy — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\qquad\text{và}\qquad
2\left\lceil\frac{n_r}{w}\right\rceil
\]

- \(n_r\) cho biết số vị trí bit cần xử lý.
- \(w\) cho biết một từ máy chứa được bao nhiêu bit.
- Chia số vị trí cho độ rộng từ máy để biết cần bao nhiêu từ.
- Làm tròn lên vì phần còn dư vẫn cần một từ để xử lý.
- AND hoặc OR cần một phép toán cho mỗi từ.
- Phủ định có kiểm tra tồn tại cần hai phép toán cho mỗi từ, gồm phép đảo và phép AND.

Với từ máy 32 bit, 12 vị trí chỉ cần một từ. Với 10 000 vị trí, có 312 từ đầy và 16 bit còn dư, nên cần 313 từ.

Em suy ra một phép AND hoặc OR cần 313 phép toán trên từ máy, còn phủ định có kiểm tra tồn tại cần 626 phép toán.

Kết quả này giúp em ước lượng lượng tính toán cần thiết để xử lý các hàng bit.

#### D. Điều kiện danh sách gọn hơn bitmap — `lec12-s05-05`

\[
64m<n_r
\]

Mỗi số định danh chiếm 64 bit. Có \(m\) bản ghi khớp nên danh sách cần 64 nhân với số bản ghi khớp. Bitmap cần một bit cho mỗi vị trí trong toàn bộ bảng.

Em so sánh hai lượng này để chọn cách biểu diễn chiếm ít bit hơn.

Với 10 000 vị trí, danh sách gọn hơn khi có nhiều nhất 156 bản ghi khớp. Em có thể kiểm tra bằng cách nhân 64 với 156 và 157.

Công thức này giúp em so sánh dung lượng. Em chưa thể dùng nó để kết luận cách nào trả lời truy vấn nhanh hơn.

#### E. Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\(L(x)\) là danh sách số tài liệu chứa từ \(x\).

Hai danh sách \(L_1\), \(L_2\) chứa những số tài liệu thỏa từng điều kiện. Ký hiệu \(L_1\cap L_2\) yêu cầu tìm những số có mặt trong cả hai danh sách.

Trong ví dụ, số 1 xuất hiện ở cả hai phía nên được đưa vào kết quả.

#### F. Cận số lần so sánh — `lec12-s05-08`

\[
\text{Số lần so sánh}\leq |L_1|+|L_2|
\]

Hai đại lượng bên phải là số phần tử của từng danh sách. Cộng chúng lại được một giới hạn trên cho số lần so sánh.

Em có thể giải thích bằng cách nhìn các bước dịch con trỏ ở trang trước. Mỗi lần so sánh làm ít nhất một con trỏ tiến lên, nên số lần so sánh không thể vượt quá tổng số phần tử.

Trong ví dụ, hai danh sách đều dài 2. Giới hạn trên là 4, còn thực tế chỉ cần 2 lần so sánh.

#### G. Thời gian đọc hai danh sách — `lec12-s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Từ chú giải và dòng thay số, em hiểu như sau.

- \(t_S\) là thời gian của một lần định vị.
- Hệ số 2 cho biết phép tính đang tính hai lần định vị.
- \(b_1,b_2\) là số khối của hai danh sách.
- \(t_T\) là thời gian truyền một khối.
- Cộng thời gian định vị với thời gian truyền để được thời gian đọc.

Trong ví dụ, mỗi danh sách chiếm một khối. Một lần định vị mất 4 ms và truyền một khối mất 0,1 ms. Tổng cộng là 8,2 ms.

Tuy nhiên, dòng chữ “Danh sách liền nhau: một lần định vị” khiến em chưa chắc một lần định vị áp dụng cho từng danh sách hay cho cả hai danh sách. Giả thiết lưu trữ giải thích chính xác hệ số 2 **không rút ra được từ trang chiếu** `lec12-s05-08` một cách chắc chắn.

Con số 8,2 ms đã bao gồm việc tìm vị trí danh sách và lấy nội dung tài liệu hay chưa cũng **không rút ra được từ trang chiếu** `lec12-s05-08`.

#### H. Ngưỡng số từ khóa — `lec12-s05-09`

\(q\) là tổng số từ khóa truy vấn. \(k\) là số từ khóa tối thiểu mà tài liệu phải chứa.

Khi \(k=q\), tài liệu phải chứa tất cả các từ. Khi \(k=1\), chỉ cần chứa một từ.

Em dùng ngưỡng này để quyết định giữ hay loại một tài liệu sau khi biết nó xuất hiện trong bao nhiêu danh sách. Trang cuối chưa có ví dụ minh họa trực tiếp một ngưỡng nằm giữa hai trường hợp đặc biệt.

---

## 2. Đánh giá tổng thể sau khi đối chiếu tài liệu

**Bản sửa đã giải quyết tốt hai vấn đề quan trọng nhất của phần bitmap là động cơ kết hợp tập kết quả và sự khác nhau giữa đếm kết quả với đọc bản ghi. Phần cần đầu tư thêm tập trung ở ba trang cuối, đặc biệt là `lec12-s05-08`.**

Tôi đã đối chiếu với `nhan-xet-truoc.md`, các quyết định trong `storyboard-chung.md` và §4 của `ghi-chu.md`.

So với vòng trước, sinh viên có thể tự kể lại phần lớn mạch mà ít phải dựa vào lời giảng hơn. Ba thay đổi có giá trị sư phạm rõ nhất là:

- `lec12-s05-00`, `lec12-s05-01` đưa việc kết hợp các tập kết quả lên mặt trang và nối trực tiếp hai tập số bản ghi với hai hàng bit.
- `lec12-s05-03` phân biệt việc đếm bit với việc đọc khối dữ liệu để lấy tên.
- `lec12-s05-07` bổ sung lý do dịch con trỏ ngay trong hình chạy tay.

Tôi cũng đã tính lại các bitmap từ bảng 12 giảng viên trong `storyboard-chung.md`. **Các chuỗi bit, vị trí kết quả, số khối cần đọc, ngưỡng dung lượng và phép thay số chi phí đều đúng trong mô hình tương ứng.**

Vấn đề còn lại chủ yếu nằm ở khả năng giải thích kết quả. Sinh viên có thể làm đúng phép tính nhưng vẫn có thể lúng túng trước những câu hỏi sau.

- `lec12-s05-05`, `lec12-s05-06` — Trong trường hợp cụ thể nào việc đổi từ bitmap sang danh sách thực sự đem lại lợi ích?
- `lec12-s05-08` — Vì sao thuật toán chắc chắn không bỏ sót số chung và không xuất trùng?
- `lec12-s05-08` — Vì sao đọc hai danh sách cần hai lần định vị dù chúng được lưu liền nhau?
- `lec12-s05-09` — Với một ngưỡng nằm giữa AND và OR, tài liệu nào được giữ, tài liệu nào bị loại?

Đây là những câu hỏi nên được trả lời bằng chính bảng và hình dự kiến.

## 3. Đối chiếu với các đề xuất lần trước

### 3.1. Những đề xuất đã thực hiện tốt

#### Đưa động cơ lên mặt trang — `lec12-s05-00`, `lec12-s05-01`

**Mức thực hiện: Rất tốt.**

Dòng dẫn mới đã nêu được ý tưởng chung của cả hai nửa mạch.

> Mỗi điều kiện cho một tập bản ghi; bitmap và danh sách đảo kết hợp các tập đó trước khi đọc bản ghi.

Dù sử dụng câu trần thuật thay cho câu hỏi được đề xuất lần trước, dòng này đạt mục đích sư phạm và phù hợp với quy ước trang tiêu đề.

Ở `lec12-s05-01`, việc bổ sung `(2, 9)` và `(9, 12)` vào nhãn hàng rất hiệu quả. Sinh viên nhìn thấy hai cách biểu diễn cùng một tập ngay trên một dòng.

Dấu bằng trong điều kiện lương và tên Singh dưới cột 9 cũng đã được bổ sung đúng chỗ.

Tôi đánh giá vấn đề động cơ mở mạch đã được giải quyết về cơ bản.

#### Phân biệt đếm kết quả với lấy bản ghi — `lec12-s05-03`

**Mức thực hiện: Rất tốt.**

Câu diễn giải mới giải quyết trực tiếp nguy cơ hiểu sai chi phí I/O ở vòng trước.

Sinh viên có thể phân biệt ba đại lượng:

- Ba bản ghi thỏa điều kiện.
- Hai khối dữ liệu chứa những bản ghi đó.
- Không cần đọc khối dữ liệu gốc nếu chỉ đếm trên bitmap kết quả đã có.

Đây là một cải thiện quan trọng vì nó nối phần thao tác logic với câu hỏi trung tâm của Bài 12 về chi phí truy cập dữ liệu ngoài bộ nhớ.

Đề xuất bổ sung dải nhãn khối và tên ba giảng viên chưa được thực hiện, nhưng phần diễn giải cốt lõi đã đạt yêu cầu.

#### Làm rõ phản ví dụ cho phép phủ định — `lec12-s05-04`

**Mức thực hiện: Rất tốt.**

Các chi tiết được đề nghị lần trước đều đã xuất hiện trong bảng hoặc câu kết.

- Hàng bù có số đếm 9.
- Hàng kết quả có số đếm 8.
- Cột 4 được khoanh viền.
- Einstein được ghi rõ là đã xóa.
- Câu kết giải thích tác dụng của phép AND với bitmap tồn tại.

Đây là trang có thiết kế trực quan tốt nhất của mạch. Sinh viên có thể nhìn thấy một kết quả sai, xác định chính xác nguyên nhân và quan sát thao tác sửa sai.

#### Mối liên hệ giữa số lần so thực tế và cận trên — `lec12-s05-08`

**Mức thực hiện: Tốt.**

Dòng thay số

\[
2\leq 2+2
\]

đã được bổ sung. Sinh viên có thể đối chiếu hai phép so sánh trên hình với tổng độ dài hai danh sách.

Đây là cải thiện nhỏ về diện tích nhưng có giá trị lớn về khả năng đọc công thức. Phần còn thiếu là một câu giải thích nguồn gốc của cận trên.

### 3.2. Những đề xuất đã thực hiện một phần

#### Phân biệt lương bằng và lương theo khoảng — `lec12-s05-01`, `lec12-s05-02`

**Mức thực hiện: Tốt, còn thiếu nguồn gốc của hàng bitmap.**

Hai nhãn đã phân biệt rõ lương bằng 80 000 với lương từ 80 000 trở lên.

Tuy nhiên, Định nghĩa 12.32 vừa giới thiệu bitmap theo một giá trị cụ thể. Ngay trang sau, sinh viên gặp bitmap cho một khoảng giá trị mà chưa biết vì sao loại bitmap ấy tồn tại.

Ví dụ 12.20 của ghi chú đã cung cấp lời giải thích phù hợp. Bảng lương được chia sẵn thành hai khoảng. Chỉ cần đưa thông tin này lên mặt trang bằng một nhãn ngắn.

#### Minh họa chi phí bitmap — `lec12-s05-05`

**Mức thực hiện: Tốt về phép tính, còn thiếu trực quan về dung lượng.**

Bản sửa giữ đúng bảng chi phí và làm rõ phép NOT cần 626 phép toán trong ví dụ 10 000 vị trí.

Việc trình bày 312 từ đầy và 16 bit dư tiếp tục là cách giải thích tốt cho phép làm tròn lên.

Tuy nhiên, các đề xuất sau chưa được thực hiện:

- Một ví dụ danh sách rất ngắn và một ví dụ danh sách dài.
- Hình hoặc bảng giúp phân biệt số bit lưu trữ với số phép toán xử lý.
- Một tình huống cụ thể khiến việc chuyển sang chỉ mục đảo trở nên tự nhiên.

#### Đặt hai cách biểu diễn cạnh nhau — `lec12-s05-06`

**Mức thực hiện: Tốt.**

Ba danh sách đã được tách thành ba hàng, căn theo dấu bằng. Bitmap `110` được đặt ngay dưới danh sách của `data`.

Bố cục này tốt hơn đáng kể so với việc đặt nhiều danh sách trong một dòng công thức dài.

Hai đường nối từ các lần xuất hiện của `data` tới số tài liệu tương ứng và nhãn vị trí 1, 2, 3 trên bitmap chưa được mô tả trong storyboard. Đây là những bổ sung hữu ích khi dựng trang.

#### Giải thích vì sao có thể dịch con trỏ — `lec12-s05-07`

**Mức thực hiện: Tốt.**

Tiêu đề đã thu hẹp đúng vào phép giao. Nhãn “bên kia đã tới 3” trực tiếp giải thích việc bỏ qua số 2. Các nhãn hình cũng đã được rút gọn theo quy ước.

Điểm còn thiếu là điều kiện khởi tạo và dừng được diễn đạt thành quy tắc tổng quát.

Sinh viên có thể suy ra từ hình ví dụ, song câu “Như bước trộn của sắp xếp trộn” vẫn chiếm phần diện tích có thể dùng cho một hướng dẫn thao tác cụ thể hơn.

#### Bất biến và giả thiết chi phí đọc — `lec12-s05-08`

**Mức thực hiện: Một phần.**

Bất biến đã được sửa thành:

> Phần tử trước \(i,j\) nhỏ hơn hai phần tử đang chỉ; chỉ phần tử chung đã xuất.

Việc bổ sung chữ “chỉ” giúp loại khả năng xuất phần tử không chung. Tuy nhiên, phát biểu này vẫn chưa bảo đảm hai điều:

- Mọi phần tử chung đã đi qua đều được xuất.
- Mỗi giá trị chung chỉ được xuất một lần.

Câu diễn giải về định vị cũng còn mơ hồ giữa việc các khối của từng danh sách nằm liên tiếp và việc hai danh sách nằm liền nhau.

Đây là trang cần chỉnh sửa kỹ nhất trước khi dựng.

### 3.3. Những đề xuất chưa thực hiện

#### Ví dụ dung lượng cho từ khóa hiếm — `lec12-s05-05`, `lec12-s05-06`

Ngưỡng 156 đã có từ vòng trước. Bản hiện tại vẫn chưa có một trường hợp cụ thể cho thấy danh sách gọn hơn bao nhiêu.

Đây tiếp tục là khoảng trống giữa hai nửa của mạch.

#### Minh họa ngưỡng trung gian — `lec12-s05-09`

Trang cuối vẫn có 26 đơn vị chữ trên giới hạn 40, với đầu vào, đầu ra và hai trường hợp đặc biệt.

Ví dụ ba từ khóa được đề nghị lần trước chưa xuất hiện. Đây là đề xuất còn nguyên giá trị và có thể thực hiện ngay trong số trang hiện có.

#### Giới hạn phạm vi của phép NOT — `lec12-s05-04`, `lec12-s05-05`

Storyboard chưa nêu giả thiết thuộc tính không có giá trị `NULL`.

Trong khi đó, Thuật toán 12.33 của ghi chú có thêm bước xử lý khi tồn tại bitmap giá trị rỗng. Cần giới hạn phạm vi rõ ràng để sinh viên không áp dụng quy tắc và chi phí của ví dụ cho mọi trường hợp.

### 3.4. Những quyết định giữ nguyên là hợp lý

- **`lec12-s05-00`** — Dùng câu dẫn trần thuật thay cho câu hỏi vẫn đạt mục tiêu.
- **`lec12-s05-05`, `lec12-s05-06`** — Giữ nguyên số trang phù hợp với giới hạn 55 trang của phần giảng.
- **`lec12-s05-07`** — Chạy tay phép giao là đủ cho đầu ra đã xác định trong bảng mạch. Phép hợp và hiệu có thể được nhắc ngắn để sinh viên biết quy tắc xuất thay đổi theo phép toán.
- **`lec12-s05-09`** — Giữ thuật toán dùng đống cho `lec12-s07-09`, `lec12-s07-09b` phù hợp với cách phân bổ giữa phần giảng và bài tập trên lớp.

Khoảng trống về thuật toán nhiều danh sách trong phần kể lại là giới hạn có chủ đích của phạm vi giảng dạy. Điều cần hoàn thiện ở `lec12-s05-09` là khả năng hiểu và tự chạy một ví dụ của **bài toán** trước khi sinh viên xây dựng thuật toán ở phần bài tập.

---

## 4. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Làm cho sinh viên tự giải thích được vì sao phép giao đúng

**Trang liên quan:** `lec12-s05-07`, `lec12-s05-08`.

Đây là điểm yếu quan trọng nhất về thuật toán trong bản hiện tại.

#### Vấn đề

Sinh viên đã có thể chạy đúng ví dụ và giải thích vì sao bỏ được số 2. Tuy nhiên, bất biến hiện tại mới diễn đạt một chiều của tính đúng.

Chẳng hạn, một thuật toán bỏ qua tất cả các phần tử chung vẫn có thể thỏa câu “chỉ phần tử chung đã xuất”, vì nó chưa xuất phần tử sai nào.

Một thuật toán xuất số 1 hai lần cũng chưa bị loại trừ bởi phát biểu hiện tại.

Mệnh đề 12.38 trong ghi chú đã diễn đạt đầy đủ hơn, bao gồm điều kiện cần và đủ, tính duy nhất và thứ tự tăng.

#### Đề nghị sửa `lec12-s05-07`

Thay câu liên hệ với sắp xếp trộn bằng hướng dẫn khởi tạo.

> Bắt đầu tại phần tử đầu của mỗi danh sách.

Đưa quy tắc dừng trực tiếp vào khung cuối của hình.

> Một bên hết, dừng.

Giữ hai quy tắc xử lý bằng nhau và khác nhau hiện có.

**Hình đề xuất**

Giữ ba khung và hai danh sách `[1, 2]`, `[1, 3]`.

- **Khung 1.** Hai con trỏ cùng chỉ 1. Khoanh hai ô 1 bằng viền đậm, ghi kết quả `[1]` bên dưới. Hai mũi tên cùng tiến sang phải.
- **Khung 2.** Làm nhạt hai ô 1 đã xử lý. Hai con trỏ chỉ 2 và 3. Khoanh số 2, đặt nhãn “bên kia đã tới 3”, rồi vẽ mũi tên từ 2 tới vị trí hết danh sách.
- **Khung 3.** Con trỏ thứ nhất ở ngoài danh sách, số 3 vẫn còn ở danh sách thứ hai. Kết quả giữ nguyên `[1]`. Ghi “Một bên hết, dừng”.

Một chi tiết nên bổ sung là giữ ô kết quả ở cùng vị trí trong cả ba khung. Sinh viên có thể theo dõi đồng thời hai trạng thái đang thay đổi, gồm phần đã xét và phần đã xuất.

#### Đề nghị sửa `lec12-s05-08`

Diễn đạt bất biến thành hai ý ngắn.

> Các số đã đi qua nhỏ hơn cả hai số đang xét.
> Đã xuất đủ các số chung đã đi qua, mỗi số một lần.

Nếu cần bảo đảm chặt chẽ cả hai chiều trong một dòng, có thể dùng cách viết:

> Kết quả đúng bằng giao của hai đoạn đã xét, theo thứ tự tăng nghiêm ngặt.

Dòng thứ hai này đặc biệt phù hợp nếu hình ở `lec12-s05-07` đã làm nhạt những đoạn đi qua.

Bổ sung câu giải thích chi phí.

> Mỗi lần so, ít nhất một con trỏ tiến lên.

Sau đó hiển thị:

\[
\underbrace{2}_{\text{thực tế}}
\leq
\underbrace{2+2}_{\text{tổng độ dài}}
=4
\]

**Điều sinh viên cần tự kể lại được:** Mỗi bước xử lý xong ít nhất một số. Số nhỏ hơn không thể khớp với phần còn lại của danh sách kia. Số bằng nhau được ghi một lần rồi cả hai con trỏ cùng rời khỏi nó. Khi một bên hết, không còn số chung nào chưa được xét.

### Ưu tiên 2 — Giải thích trực quan hệ số 2 trong chi phí đọc

**Trang liên quan:** `lec12-s05-08`.

#### Vấn đề

Câu hiện tại:

> Danh sách liền nhau: một lần định vị.

Có hai cách hiểu.

1. Các khối của mỗi danh sách nằm liên tiếp, nên mỗi danh sách cần một lần định vị.
2. Hai danh sách nằm liền nhau trên đĩa, nên đọc cả hai chỉ cần một lần định vị.

Cách hiểu thứ hai khiến công thức có hệ số 2 trở nên khó giải thích.

#### Đề nghị sửa

Thay câu trên bằng:

> Mỗi danh sách lưu liên tiếp, cần một lần định vị.

Đặt công thức dưới nhãn ngắn **Đọc hai danh sách**.

\[
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}
\]

\[
2\cdot4+2\cdot0{,}1=8{,}2\ \text{ms}
\]

**Hình đề xuất**

Dùng hai dải khối nhỏ đặt song song hoặc hai hàng trong một bảng minh họa.

- Dải trên biểu diễn danh sách `data`. Đầu dải có dấu định vị màu xanh dương, tiếp theo là một khối truyền màu cam.
- Dải dưới biểu diễn danh sách `clean`, cũng có một dấu định vị và một khối truyền.
- Ghi 4 ms ở mỗi dấu định vị và 0,1 ms ở mỗi khối truyền.
- Đặt tổng 8,2 ms bên phải hai dải.

Nếu còn diện tích, ghi hai tiêu đề ngắn “So sánh” và “Đọc danh sách” cho hai vùng của trang.

Cần làm rõ giả thiết của phép tính là đã biết vị trí bắt đầu của hai danh sách và đang tính chi phí đọc đầy đủ các khối của chúng. Thời gian tra từ điển và lấy nội dung tài liệu nằm ngoài phép tính này.

**Điều sinh viên cần tự kể lại được:** Hai phép so sánh là công việc tính toán trong ví dụ. Hai lần định vị đến từ hai danh sách cần đọc. Việc hai con số cùng bằng 2 chỉ là sự trùng hợp của dữ liệu ví dụ.

Đây là một phân biệt rất đáng nhấn mạnh trong bài về dữ liệu ngoài bộ nhớ.

### Ưu tiên 3 — Cho sinh viên thấy khi nào danh sách đảo thực sự có lợi

**Trang liên quan:** `lec12-s05-05`, `lec12-s05-06`.

#### Vấn đề

Trang 05 cho biết danh sách định danh 64 bit gọn hơn khi có nhiều nhất 156 bản ghi khớp trong 10 000 vị trí.

Trang 06 lại dùng ví dụ trong đó `data` xuất hiện ở hai trên ba tài liệu. Theo chính mô hình vừa học:

- Bitmap cần 3 bit.
- Danh sách cần 128 bit.

Nếu sinh viên áp dụng công thức ngay vào ví dụ kế tiếp, các em có thể đặt câu hỏi rất hợp lý rằng vì sao lại chuyển sang một cách biểu diễn tốn nhiều dung lượng hơn.

Ví dụ ba tài liệu vẫn rất tốt để giải thích cách đảo chiều tra cứu. Cần bổ sung một ví dụ riêng về lý do lựa chọn cách lưu.

#### Đề nghị sửa `lec12-s05-05`

Giữ nguyên bảng chi phí. Phân chia trang thành hai vùng mang tiêu đề ngắn.

**Vùng trên — Số phép toán**

Giữ ví dụ 12 vị trí, phép chia 10 000 vị trí thành các từ máy và kết quả 313, 626.

**Vùng dưới — Số bit lưu trữ**

Giữ điều kiện \(64m<n_r\), bổ sung hai dòng thay số bằng công thức hiển thị.

\[
\begin{aligned}
m=10 &: \quad 640<10\,000\\
m=1\,000 &: \quad 64\,000>10\,000
\end{aligned}
\]

Cả hai trường hợp đều dùng cùng 10 000 vị trí.

Nếu cần giữ mật độ thấp, có thể thay dòng kết luận \(m\leq156\) bằng hai dòng trên và đưa ngưỡng 156 vào cùng khối công thức.

**Hình đề xuất nếu bố cục cho phép**

Hai cặp thanh ngang dùng chung một thang đo.

- Cặp thứ nhất ứng với 10 tài liệu khớp. Thanh bitmap dài 10 000 bit, thanh danh sách dài 640 bit.
- Cặp thứ hai ứng với 1 000 tài liệu khớp. Thanh bitmap vẫn dài 10 000 bit, thanh danh sách dài 64 000 bit.
- Giữ thanh bitmap cùng độ dài ở cả hai cặp. Dùng viền hoặc họa tiết để phân biệt hai cách lưu.

Sinh viên sẽ thấy một đại lượng giữ nguyên và một đại lượng tăng theo số bản ghi khớp.

Phép so sánh này áp dụng cho dữ liệu chưa nén, định danh 64 bit và chưa tính phần quản lý cấu trúc.

#### Đề nghị sửa `lec12-s05-06`

Đặt một câu chuyển ngắn ở đầu trang.

> Từ hiếm chỉ cần một danh sách ngắn.

Có thể rút gọn phần định nghĩa hiện tại để dành chỗ cho câu này.

Tô đậm hai lần xuất hiện của `data` trong tài liệu 1 và 2. Dùng hai nét nối mảnh tới các số 1 và 2 trong danh sách tương ứng. Ngay dưới danh sách đặt ba ô bit với tiêu đề cột 1, 2, 3.

Điều sinh viên cần nhận ra là khi một từ rất hiếm, hàng bitmap của nó chứa rất nhiều số 0. Danh sách cho phép chỉ ghi các vị trí có số 1.

### Ưu tiên 4 — Kết thúc mạch bằng một ví dụ có ngưỡng thực sự

**Trang liên quan:** `lec12-s05-09`.

#### Vấn đề

Trang cuối đã phát biểu đúng đầu vào, đầu ra và hai trường hợp đặc biệt. Tuy nhiên, sinh viên vừa xem một thuật toán có con trỏ, thao tác và kết quả cụ thể, sau đó chuyển thẳng sang ký hiệu tổng quát.

Đây là một bước chuyển tương đối đột ngột, nhất là khi trang cuối được giao nhiệm vụ trả lời câu hỏi của mạch.

#### Đề nghị sửa

Đổi tiêu đề thành:

> Tài liệu nào chứa ít nhất hai trong ba từ?

Giữ ba từ khóa và ba tài liệu đã học ở `lec12-s05-06`.

**Hình đề xuất**

Một bảng nhỏ với ba cột tài liệu 1, 2, 3.

- Hàng `data` đánh dấu các cột 1, 2.
- Hàng `clean` đánh dấu các cột 1, 3.
- Hàng `base` đánh dấu các cột 2, 3.
- Hàng cuối ghi số từ khớp lần lượt là 2, 2, 2.

Khoanh cả ba ô ở hàng cuối và ghi:

> Cả ba tài liệu đều đạt ngưỡng hai từ.

Bên dưới giữ phát biểu tổng quát và hai trường hợp \(k=q\), \(k=1\).

Ví dụ này có thêm một lợi ích về dẫn dắt. Sinh viên nhận ra bảng bit ở đầu mạch có thể được dùng để giải thích trực quan bài toán trên các danh sách đảo ở cuối mạch.

#### Một biến thể giúp sinh viên phân biệt ba loại truy vấn

Ví dụ gốc có hạn chế là cả ba tài liệu đều đạt ngưỡng hai từ. Kết quả vì thế trùng với OR.

Nếu muốn sử dụng một hình duy nhất có khả năng phân biệt cả ba trường hợp, có thể ghi rõ đây là biến thể của ví dụ trước và chuyển từ `base` ở tài liệu 3 sang tài liệu 1.

Khi đó:

- Tài liệu 1 chứa `data`, `clean`, `base`.
- Tài liệu 2 chứa `data`, `base`.
- Tài liệu 3 chứa `clean`.

Ba cột có số từ khớp lần lượt là 3, 2, 1.

Đặt dưới bảng ba dòng kết quả ngắn:

- Ít nhất một từ — tài liệu 1, 2, 3.
- Ít nhất hai từ — tài liệu 1, 2.
- Đủ ba từ — tài liệu 1.

Đây là ví dụ rất trực quan để thấy ngưỡng trung gian có ý nghĩa riêng.

Tôi ưu tiên giữ dữ kiện gốc trên mặt trang để bảo đảm tính liên tục với `lec12-s05-06` và Ví dụ 12.24. Biến thể có thể dùng làm câu hỏi miệng kiểm tra nhanh.

Phần thuật toán dùng đống vẫn để sinh viên xây dựng ở mạch 7.

### Ưu tiên 5 — Làm rõ phạm vi các phép toán bitmap

**Trang liên quan:** `lec12-s05-01`, `lec12-s05-02`, `lec12-s05-04`, `lec12-s05-05`.

Có ba chỗ nên chỉnh với lượng chữ rất nhỏ.

#### Mỗi giá trị có một bitmap — `lec12-s05-01`

Dòng:

> Bitmap Index (chỉ mục bitmap): mọi \(B_a\).

đúng về ý nhưng khá cô đọng với sinh viên lần đầu gặp khái niệm.

Có thể thay bằng:

> Mỗi giá trị có một bitmap riêng.

Tên tiếng Anh và tiếng Việt vẫn có thể giữ trong tiêu đề hoặc phần định nghĩa.

Câu này còn giúp sinh viên tự suy ra rằng thuộc tính có nhiều giá trị khác nhau sẽ cần nhiều hàng bit.

#### Bitmap theo khoảng — `lec12-s05-02`

Đổi nhãn hàng cuối thành:

> Khoảng lương ≥ 80 000 (lập sẵn)

Hoặc đặt một dòng phía trên bảng:

> Lương được chia sẵn thành hai khoảng.

Trang hiện mới có 22 đơn vị chữ trên giới hạn 40, nên có đủ chỗ để bổ sung.

#### Phép NOT và giá trị rỗng — `lec12-s05-04`, `lec12-s05-05`

Thêm giả thiết ngắn:

> Ví dụ không có NULL.

Có thể đặt trong tiêu đề phụ hoặc thay một phần câu định nghĩa bitmap tồn tại bằng chú thích sát bảng.

`lec12-s05-04` hiện đã đạt giới hạn 40 đơn vị chữ, nên cần rút gọn câu khác trước khi thêm. Chẳng hạn:

> \(E\) đánh dấu bản ghi còn tồn tại.

Sau đó giữ bảng bốn hàng và câu kết hiện có.

Chi phí hai phép toán mỗi từ ở `lec12-s05-05` khi ấy được hiểu rõ là chi phí cho phép bù rồi AND với \(E\) trong phạm vi ví dụ.

---

## 5. Gợi ý hoàn thiện từng trang trước khi dựng

### `lec12-s05-00` — Trang mở mạch

**Giữ nguyên dòng dẫn mới và bốn từ khóa.**

Thông điệp hiện tại đủ rõ để sinh viên xác định mục tiêu chung. Nếu muốn tăng tính liên tục với mạch 4, có thể thay cụm “Mỗi điều kiện cho một tập bản ghi” bằng “Mỗi chỉ mục trả một tập số bản ghi” trong ngữ cảnh các chỉ mục đơn thuộc tính vừa học.

Đây là cải tiến tùy chọn.

### `lec12-s05-01` — Hai điều kiện thành một phép AND trên bitmap

Giữ bảng và tên Singh dưới cột 9.

Nên dùng thêm viền nhạt cho cột 2 và cột 12, cùng viền đậm cho cột 9. Khi ấy sinh viên nhìn thấy ba trường hợp trên cùng một bảng:

- Cột 2 chỉ thỏa điều kiện khoa.
- Cột 9 thỏa cả hai điều kiện.
- Cột 12 chỉ thỏa điều kiện lương.

Cách trình bày này giải thích AND ngay cả với sinh viên chưa quen đọc bảng bit.

### `lec12-s05-02` — Dự đoán truy vấn nhiều điều kiện

Giữ thứ tự hàng hiện tại và câu hỏi đòi một con số.

Nên thay tiêu đề chung “Ba truy vấn bitmap trên bảng giảng viên” bằng tiêu đề sát nhiệm vụ hơn:

> Thuộc một trong hai khoa và có lương từ 80 000

Bổ sung nhãn khoảng lương lập sẵn.

Chưa tô các cột đáp án ở trang này để giữ hiệu quả của câu hỏi dự đoán. Hai đáp án sai dự kiến 5 và 6 vẫn phù hợp để kiểm tra sinh viên đã hiểu bước AND hay chưa.

### `lec12-s05-03` — Lời giải

Giữ câu phân biệt đếm và lấy tên.

**Hình đề xuất**

Dưới hàng bit kết quả, đặt bốn dải ngắn, mỗi dải rộng đúng ba cột.

- Khối 1 gồm vị trí 1–3.
- Khối 2 gồm vị trí 4–6, đánh dấu vị trí 4, 6.
- Khối 3 gồm vị trí 7–9.
- Khối 4 gồm vị trí 10–12, đánh dấu vị trí 11.

Dùng viền đậm bao quanh khối 2 và khối 4.

Nếu còn diện tích, đặt Einstein, Gold, Brandt dưới ba cột tương ứng. Nếu diện tích hạn chế, ưu tiên nhãn khối vì chúng trực tiếp phục vụ mục tiêu của bài.

### `lec12-s05-04` — Phép phủ định

Giữ nguyên cấu trúc bốn hàng.

Nên đặt nhãn cho cột cuối, hiện đang có tiêu đề trống. Có thể dùng ký hiệu `#1` hoặc “Số bit 1” nếu còn chỗ.

Hai số 9 và 8 cần nằm thẳng hàng, đủ nổi bật để sinh viên nhìn ra đúng một vị trí đã bị loại.

Đặc biệt, nên giữ nguyên vị trí cột 4 từ `lec12-s05-03` sang `lec12-s05-04`. Einstein vừa là một kết quả hợp lệ của truy vấn trước, nay trở thành bản ghi đã xóa. Sự liên tục này làm phản ví dụ dễ nhớ hơn.

### `lec12-s05-05` — Chi phí phép toán bitmap

Đây là trang có mật độ thông tin cao nhất mạch.

Nên tách rõ bằng khoảng trắng và tiêu đề phụ hai câu hỏi:

- Máy phải thực hiện bao nhiêu phép toán?
- Cách biểu diễn nào chiếm ít bit hơn?

Có thể thay câu “Một phép toán xử lý \(w\) bản ghi” bằng:

> Mỗi phép xử lý tối đa \(w\) vị trí.

Cách diễn đạt này chính xác hơn với từ máy cuối chỉ chứa một phần dữ liệu.

Nếu sử dụng hình, một dải 32 ô gồm 12 ô có dữ liệu và 20 ô làm nhạt sẽ giúp sinh viên hiểu vì sao 12 vị trí vẫn cần một từ máy. Tuy nhiên, trong giới hạn diện tích hiện tại, tôi ưu tiên ví dụ dung lượng từ khóa hiếm.

### `lec12-s05-06` — Chỉ mục đảo

Giữ bố cục trái là tài liệu và phải là danh sách.

Dùng một kiểu nhấn duy nhất cho từ `data`, hai số 1, 2 của danh sách và hai bit 1 ở hàng `110`. Có thể dùng chữ đậm, viền hoặc nền xám nhạt để tuân thủ quy ước màu của toàn bài.

Bố cục cần làm nổi bật hai hướng tra cứu:

- Từ một tài liệu tìm những từ nó chứa.
- Từ một từ tìm những tài liệu chứa nó.

Khi nhìn thấy sự đổi hướng này, sinh viên sẽ hiểu được cả tên gọi “chỉ mục đảo”.

### `lec12-s05-07` — Giao hai danh sách đảo

Giữ hình ba khung và nhãn “bên kia đã tới 3”.

Bổ sung vị trí khởi tạo, quy tắc dừng và trạng thái kết quả ở từng khung như đề xuất trong mục 4.

Trong lời giảng có thể hỏi thêm:

> Nếu danh sách `data` được ghi thành `[2, 1]`, thuật toán còn tìm được số 1 không?

Đây là phản ví dụ có sẵn trong §4.2 của ghi chú. Nó giúp sinh viên hiểu lý do cần thứ tự tăng nghiêm ngặt. Với `[2, 1]` và `[1, 3]`, thuật toán có thể bỏ sót số 1 và trả kết quả rỗng.

### `lec12-s05-08` — Bất biến và chi phí của phép trộn

Ưu tiên ba thay đổi:

1. Viết bất biến bảo đảm xuất đúng, đủ và duy nhất.
2. Nối cận số lần so sánh với việc mỗi bước tiến ít nhất một con trỏ.
3. Ghi rõ mỗi danh sách cần một lần định vị.

Trang hiện đã đạt giới hạn 40 đơn vị chữ và ba khối công thức hiển thị. Cần thay thế những dòng hiện tại để dành chỗ cho các ý mới.

Có thể tổ chức phần chữ mặt trang theo phương án rút gọn sau.

> **Bất biến.** Kết quả là giao hai đoạn đã xét, tăng nghiêm ngặt.
> Mỗi lần so, ít nhất một con trỏ tiến.
> Mỗi danh sách lưu liên tiếp, định vị một lần.

Phần quan hệ giữa đoạn đã xét và phần còn lại có thể được thể hiện bằng viền và các ô làm nhạt trên hình `lec12-s05-07`, đồng thời giữ ý này trong bất biến đầy đủ nếu bố cục cho phép.

Các công thức và chú giải vẫn cần được giữ. Khi dựng nên đếm lại theo quy tắc NT17.

### `lec12-s05-09` — Ít nhất \(k\) trong \(q\) từ khóa

Ưu tiên bổ sung bảng đếm ba từ khóa trước khi phát biểu tổng quát.

Có thể kết thúc bằng một câu hỏi dùng trong lời giảng:

> Làm sao đếm số lần mỗi định danh xuất hiện trong nhiều danh sách đã xếp?

Câu này tạo điểm nối tự nhiên sang Bài tập 12.15 mà vẫn giữ nguyên phạm vi của phần giảng.

---

## 6. Đánh giá mức độ sẵn sàng để dựng trang chiếu

Tôi đề nghị **giữ cấu trúc 10 trang và thời lượng 26 phút**. Bản hiện tại đã có đủ thành phần để tạo thành một mạch giảng tốt, đặc biệt là chuỗi ví dụ bitmap.

Trước khi dựng, nên tập trung sửa theo thứ tự sau.

1. **`lec12-s05-08`** — Hoàn thiện bất biến, giải thích cận số lần so và làm rõ một lần định vị cho mỗi danh sách.
2. **`lec12-s05-09`** — Bổ sung ví dụ đếm số từ khóa khớp trong ba tài liệu.
3. **`lec12-s05-05`, `lec12-s05-06`** — Minh họa bằng số một tình huống danh sách gọn hơn bitmap.
4. **`lec12-s05-07`** — Làm rõ khởi tạo, dừng và phần kết quả đã xuất trên hình.
5. **`lec12-s05-02`, `lec12-s05-04`** — Ghi rõ bitmap lương theo khoảng và giả thiết không có `NULL`.
6. **`lec12-s05-03`** — Bổ sung nhãn nhóm khối để sinh viên tự nhìn thấy ba bản ghi nằm trong hai khối.

Trong số này, ba mục đầu có ảnh hưởng lớn nhất đến khả năng sinh viên tự giải thích toàn mạch.

Khi dựng thực tế, cần kiểm tra thêm khả năng đọc bảng bitmap trên màn hình nhỏ. `lec12-s05-04` có tới 14 cột nếu tính cả nhãn hàng và cột tổng. Phương án dự phòng dùng các nhóm ba bit đơn cách là hợp lý, nhưng cần giữ nhãn vị trí và ranh giới khối để không làm mất lợi ích trực quan đã đạt được.

## 7. Chấm điểm

So với vòng trước, ý đồ của mạch đã đủ rõ từ dòng dẫn, ví dụ mở đầu và lời giải đếm so với đọc bản ghi. Tiêu chí này có thể đạt 9.

Hai tiêu chí **Hiểu trực quan thuật toán** và **Liên kết ví dụ–toán** vẫn dưới 9 vì phần kể lại còn khoảng trống ở tính đầy đủ của phép giao, cách xử lý ngưỡng trung gian và giả thiết giải thích chi phí định vị.

Điểm trực quan hóa đánh giá thiết kế bảng và hình dự kiến trong storyboard. Chưa có trang chiếu thực tế để kiểm tra kích thước chữ, độ tương phản và khả năng đọc trên màn hình nhỏ.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 9 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

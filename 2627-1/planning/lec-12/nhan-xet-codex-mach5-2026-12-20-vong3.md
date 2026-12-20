# Nhận xét của Codex: mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `16fcc8b`; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach5-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bitmap Index và chỉ mục đảo" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Mạch 5. Bitmap Index và chỉ mục đảo

*Đánh giá dựa trên 10 ảnh đính kèm, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web nên lấy ảnh đính kèm làm căn cứ cho phiên bản hiện tại. Tệp `mach.md` không có dấu `⟨bấm k⟩`, vì vậy các trình tự bấm dưới đây là đề xuất, chưa thể xác nhận trình tự đang sử dụng.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi tìm những bản ghi thỏa mãn nhiều điều kiện, em có thể kết hợp các tập số hiệu bản ghi trước khi đọc dữ liệu gốc, nhờ đó có thể đếm kết quả mà không cần đọc bảng hoặc chỉ đọc những khối cần thiết. Phần này giới thiệu hai cách biểu diễn tập số hiệu bằng bitmap và danh sách đảo, cách thực hiện các phép toán trên chúng và chi phí tương ứng. Cuối cùng, bài toán được mở rộng thành tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước.

Em hiểu được ý đồ chung sau khi đọc hết phần này. Riêng ở trang mở đầu `lec12-s05-00`, em chưa hình dung cụ thể việc kết hợp các tập số hiệu sẽ tiết kiệm được những lần đọc dữ liệu nào.

### 1.2. Các phương pháp và thuật toán

#### A. Lập chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng.** Dùng một dãy bit để đánh dấu những bản ghi có cùng một giá trị thuộc tính.

Em thực hiện như sau.

1. Đánh số các bản ghi liên tiếp.
2. Với mỗi giá trị của thuộc tính, tạo một hàng có các vị trí tương ứng với các bản ghi.
3. Ghi 1 nếu bản ghi còn tồn tại và có giá trị đang xét, ghi 0 trong các trường hợp còn lại.
4. Khi cần tìm kiếm, xem những vị trí mang bit 1.

Ví dụ, hàng Finance có hai bit 1 ở vị trí 2 và 9, nên em biết hai bản ghi này thuộc khoa Finance.

Cách biểu diễn này giúp em xác định tập bản ghi phù hợp bằng cách xem chỉ mục. Đây là phương pháp đầu tiên được giới thiệu trong phần này.

Em hiểu quy tắc lập bitmap từ định nghĩa. Tuy nhiên, việc đối chiếu các giá trị trong bảng giảng viên ban đầu với từng bit được tạo ra **không rút ra được từ trang chiếu** (`lec12-s05-01`), vì hình chỉ trình bày những bitmap đã lập xong.

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01` đến `lec12-s05-03`

**Ý tưởng.** Các hàng bitmap dùng chung thứ tự bản ghi nên em có thể kết hợp điều kiện bằng cách xét các bit cùng cột.

Với AND, em giữ một vị trí khi cả hai hàng đều có bit 1. Với OR, em giữ một vị trí khi có ít nhất một hàng mang bit 1.

Ở ví dụ đầu tiên, Finance có bản ghi 2 và 9, còn lương đúng 80 000 có bản ghi 9 và 12. Chỉ bản ghi 9 thỏa cả hai điều kiện. Đó là Singh.

Ở ví dụ tiếp theo, em thực hiện lần lượt.

1. Lấy những giảng viên thuộc Comp. Sci. hoặc Physics, được các bản ghi 1, 4, 6, 7 và 11.
2. Đối chiếu tập vừa tìm được với hàng lương từ 80 000.
3. Giữ lại các bản ghi 4, 6 và 11.
4. Nếu cần biết số người, em đếm được ba bit 1.
5. Nếu cần lấy tên, em đọc khối 2 và khối 4 vì hai khối này chứa cả ba bản ghi.

So với phương pháp trước, bây giờ em có thể kết hợp nhiều điều kiện ngay trên các hàng bit và xác định những khối dữ liệu cần đọc.

Cách tạo hàng “lương từ 80 000” từ những bitmap ứng với từng mức lương **không rút ra được từ trang chiếu** (`lec12-s05-02`). Em chỉ biết hàng này đã được lập sẵn.

#### C. Phủ định bằng NOT và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng.** Đảo các bit để tìm những bản ghi không thỏa điều kiện, sau đó loại những vị trí đã bị xóa.

1. Em lấy hàng Comp. Sci.
2. Em đổi mọi số 0 thành 1 và mọi số 1 thành 0.
3. Em đếm được chín vị trí.
4. Em nhìn hàng đánh dấu sự tồn tại của bản ghi và thấy vị trí 4 đã bị xóa.
5. Em chỉ giữ những vị trí vừa được chọn vừa còn tồn tại, cuối cùng còn tám bản ghi.

Em hiểu vì sao cần bước cuối. Một vị trí đã xóa vốn mang bit 0 nên khi đảo sẽ trở thành 1 và bị tính nhầm vào kết quả.

So với AND và OR trước đó, phép phủ định cần thêm thông tin về những vị trí còn hợp lệ.

Tuy nhiên, ở trang trước bản ghi 4 vẫn được tính vào kết quả. Thời điểm và lý do thay đổi trạng thái của bản ghi này **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-04`).

#### D. Thực hiện phép toán bitmap theo từ máy — `lec12-s05-04`, `lec12-s05-05`

**Ý tưởng.** Máy tính có thể xử lý đồng thời nhiều vị trí bitmap trong một phép toán.

1. Em chia dãy bit thành những nhóm vừa với một từ máy.
2. Em thực hiện AND hoặc OR trên các nhóm tương ứng của hai bitmap.
3. Nếu làm NOT, em đảo từng nhóm rồi kết hợp với nhóm tương ứng của bitmap tồn tại.
4. Em tiếp tục cho đến hết dãy.

Đây là cách máy tính thực hiện đồng thời những phép toán mà trước đó em đã làm bằng mắt trên từng cột.

Với bitmap 12 vị trí và từ máy 32 bit, 20 bit còn dư được xử lý như thế nào, đặc biệt khi thực hiện phép đảo, **không rút ra được từ trang chiếu** (`lec12-s05-05`).

#### E. Chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng.** Với mỗi từ, chỉ lưu số hiệu những tài liệu thực sự chứa từ đó, theo thứ tự tăng dần.

1. Em xem những tài liệu nào chứa từ đang xét.
2. Em ghi lại số hiệu của những tài liệu ấy.
3. Em sắp các số hiệu theo thứ tự tăng nghiêm ngặt.
4. Khi tìm kiếm, em tra danh sách ứng với từ cần tìm.

Chẳng hạn, `data` xuất hiện trong tài liệu 1 và 2, nên danh sách của nó gồm 1 và 2. Nếu dùng bitmap, em có thể biểu diễn cùng thông tin bằng ba bit 1, 1, 0.

Bitmap dành một vị trí cho mỗi tài liệu. Danh sách đảo chỉ ghi những số hiệu khớp. Nhìn phép tính ở trang trước, em hiểu rằng khi có rất ít tài liệu khớp thì danh sách có thể chiếm ít bộ nhớ hơn.

Em nhận ra hai cách biểu diễn cùng một tập nhờ ví dụ `data`. Tuy nhiên, cách chuyển trực tiếp kết quả tìm giảng viên ở phần trước thành danh sách đảo **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-06`).

#### F. Giao hai danh sách đảo — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng.** Dùng hai con trỏ cùng tiến về phía trước để tìm những số xuất hiện trong cả hai danh sách đã sắp tăng.

1. Em đặt một con trỏ ở đầu mỗi danh sách.
2. Nếu hai số bằng nhau, em ghi số đó vào kết quả và tiến cả hai con trỏ.
3. Nếu hai số khác nhau, em tiến con trỏ đang đứng ở số nhỏ hơn.
4. Em dừng khi một danh sách đã hết.

Trong ví dụ, đầu tiên hai bên đều là 1 nên em xuất 1. Sau đó em gặp 2 và 3. Vì danh sách bên kia đã đến 3 và chỉ có thể tăng tiếp, số 2 không còn khả năng khớp. Em bỏ qua 2 và danh sách thứ nhất hết.

Kết quả là tài liệu 1 chứa cả `data` và `clean`.

Em nhìn thấy ngay trên trang rằng phép giao danh sách cho cùng kết quả với phép AND trên bitmap. Điểm khác nhau là em so sánh những số hiệu có trong hai danh sách, thay vì xử lý tất cả các vị trí của bitmap.

**Đây là thuật toán em có thể tự chạy lại và giải thích rõ nhất từ hình minh họa.**

#### G. Tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước — `lec12-s05-09`

**Ý tưởng.** Một tài liệu được chọn khi nó chứa đủ số từ khóa mà truy vấn yêu cầu.

Em hiểu hai trường hợp đặc biệt.

- Nếu cần tất cả các từ, em tìm những tài liệu xuất hiện trong mọi danh sách.
- Nếu chỉ cần một từ, em tìm những tài liệu xuất hiện trong ít nhất một danh sách.

Bài toán này tổng quát hơn phép giao hai danh sách vì em có thể yêu cầu một số lượng từ khóa bất kỳ.

Tuy nhiên, nếu có ba từ khóa và chỉ cần khớp hai từ, em chưa biết phải đặt các con trỏ ở đâu, so sánh những số nào, đếm như thế nào, khi nào đưa một tài liệu vào kết quả và khi nào dừng.

**Cách chạy thuật toán và lý do thuật toán đúng không rút ra được từ trang chiếu** (`lec12-s05-09`).

### 1.3. Các công thức chính

#### Định nghĩa bitmap — `lec12-s05-01`

\(1,\ldots,n_r\) là các số hiệu bản ghi. \(A\) là thuộc tính đang xét, \(a\) là một giá trị cụ thể của thuộc tính đó, còn \(j\) là vị trí bản ghi đang kiểm tra.

\(B_a\) là dãy bit ứng với giá trị ấy. Bit thứ \(j\) cho biết bản ghi ở vị trí đó còn tồn tại và có thuộc tính bằng giá trị đang xét hay không.

Em dùng những vị trí mang bit 1 để tìm các bản ghi phù hợp. Tập hợp những bitmap ứng với các giá trị của thuộc tính tạo thành chỉ mục bitmap.

Sau khi xóa một bản ghi, \(n_r\) được hiểu là số vị trí của bitmap hay số bản ghi còn tồn tại thì **không rút ra được từ trang chiếu** (`lec12-s05-01`, `lec12-s05-04`).

#### Phủ định và đếm kết quả — `lec12-s05-04`

\[
(\operatorname{NOT} B_a)\operatorname{AND}E
\]

- \(B_a\) đánh dấu những bản ghi thỏa điều kiện.
- Phần bù đánh dấu những vị trí không được chọn ban đầu.
- \(E\) đánh dấu những vị trí còn tồn tại.
- AND giữ lại những vị trí đáp ứng cả hai yêu cầu.

Cột \(\Sigma\) cho em biết số bit 1 của hàng. Trong ví dụ, có chín bit 1 sau khi đảo và tám bit 1 sau khi loại vị trí đã xóa.

Em dùng kết quả cuối để đếm những giảng viên còn tồn tại và không thuộc Comp. Sci.

#### Chi phí tính toán trên bitmap — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

\(n_r\) là số vị trí cần xử lý, \(w\) là số bit trong một từ máy. Em chia số vị trí cho khả năng chứa của một từ máy rồi làm tròn lên vì nhóm cuối chưa đầy vẫn cần được xử lý.

Với từ máy 32 bit:

- 12 vị trí cần một từ.
- 10 000 vị trí gồm 312 từ đầy và 16 bit còn lại, nên cần tổng cộng 313 từ.

Mỗi phép AND hoặc OR giữa hai bitmap cần một phép toán cho mỗi từ.

\[
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Hệ số 2 xuất hiện vì trên mỗi từ, em cần đảo bit một lần và AND với bitmap tồn tại một lần. Ví dụ 10 000 vị trí cần 626 phép toán.

Em dùng các kết quả này để ước lượng số phép toán trên từ máy.

#### So sánh dung lượng hai cách biểu diễn — `lec12-s05-05`

\[
64m<n_r
\]

\(m\) là số bản ghi khớp. Mỗi định danh chiếm 64 bit nên danh sách cần \(64m\) bit. Bitmap dành một bit cho mỗi vị trí nên cần \(n_r\) bit.

Em dùng bất đẳng thức để quyết định khi nào danh sách chiếm ít bộ nhớ hơn bitmap.

Với 10 000 vị trí:

- Khớp 10 bản ghi thì danh sách chiếm 640 bit.
- Khớp 1 000 bản ghi thì danh sách chiếm 64 000 bit.
- Khớp 156 bản ghi thì danh sách chiếm 9 984 bit, vẫn gọn hơn.
- Khớp 157 bản ghi thì danh sách chiếm 10 048 bit, đã lớn hơn.

Vì vậy, trong ví dụ này danh sách gọn hơn khi có tối đa 156 bản ghi khớp.

Phép so sánh có tính phần đệm của từ máy, chi phí quản lý danh sách hoặc dữ liệu nén hay không, và liệu biểu diễn gọn hơn có tìm kiếm nhanh hơn hay không, **không rút ra được từ trang chiếu** (`lec12-s05-05`).

#### Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\[
L(\text{data})=[1,2],\qquad B_{\text{data}}=110
\]

\(L(x)\) là danh sách số hiệu các tài liệu chứa từ \(x\). Hai cách viết trên đều cho biết tài liệu 1 và 2 chứa `data`, còn tài liệu 3 không chứa từ này.

Tương tự, \(L(\text{clean})=[1,3]\) và \(L(\text{base})=[2,3]\) cho biết các tài liệu chứa từng từ tương ứng.

\[
110\operatorname{AND}101=100,\qquad
[1,2]\cap[1,3]=[1]
\]

Ở bên trái, em kết hợp hai hàng bit theo từng vị trí. Ở bên phải, em giữ lại những số hiệu xuất hiện trong cả hai danh sách.

Cả hai kết quả đều cho biết chỉ tài liệu 1 chứa đồng thời `data` và `clean`.

Em có thể dùng biểu thức này để kiểm tra kết quả của thuật toán hai con trỏ.

#### Số lần so sánh khi trộn — `lec12-s05-08`

\[
\text{Số lần so sánh}\leq |L_1|+|L_2|
\]

Hai đại lượng ở vế phải là số phần tử của từng danh sách. Tổng của chúng cho em một giới hạn trên của số lần so sánh.

Em có thể suy ra từ hình ở trang trước rằng mỗi lần so sánh có ít nhất một con trỏ tiến lên, nên số lần so sánh bị giới hạn bởi tổng số phần tử.

Trong ví dụ `data` và `clean`, mỗi danh sách có hai phần tử. Thuật toán thực hiện hai lần so sánh, nằm trong giới hạn bốn lần.

#### Chi phí đọc hai danh sách — `lec12-s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu phần đầu là thời gian định vị hai danh sách, phần sau là thời gian truyền các khối chứa chúng.

- \(t_S\) là thời gian cho một lần định vị.
- \(b_1,b_2\) là số khối của từng danh sách.
- \(t_T\) là thời gian truyền một khối.
- Hệ số 2 ứng với hai danh sách, mỗi danh sách được lưu liền nhau và cần một lần định vị theo mô hình trên trang.

Khi mỗi danh sách chiếm một khối, em thấy phép tính

\[
2\cdot4+2\cdot0{,}1=8{,}2\text{ ms}.
\]

Em suy ra mỗi lần định vị mất 4 ms, còn mỗi khối được truyền trong 0,1 ms.

Em dùng kết quả để ước lượng thời gian đọc hai danh sách.

Tuy nhiên, nguồn gốc hai thông số thời gian, việc có nhất thiết phải đọc hết hai danh sách khi thuật toán dừng sớm hay không, và chi phí lấy tài liệu kết quả có được tính vào đây hay không đều **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### Truy vấn theo ngưỡng — `lec12-s05-09`

\[
L(x_1),\ldots,L(x_q),\qquad k
\]

\(q\) là số từ khóa trong truy vấn. Mỗi từ có một danh sách các tài liệu chứa nó. \(k\) là số từ khóa tối thiểu mà một tài liệu phải chứa để được chọn.

- \(k=q\) nghĩa là phải chứa tất cả các từ khóa.
- \(k=1\) nghĩa là chỉ cần chứa ít nhất một từ khóa.

Em hiểu điều kiện để một tài liệu được chọn. Cách tính kết quả cho trường hợp \(1<k<q\) **không rút ra được từ trang chiếu** (`lec12-s05-09`).

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

**Bản sửa có ba tiến bộ nhận diện được rõ ràng, trong đó thay đổi ở `lec12-s05-07` có giá trị sư phạm lớn nhất. Tuy nhiên, phần lớn những đề xuất trọng tâm của lần nhận xét trước vẫn chưa được thực hiện.**

Có sự khác biệt giữa việc một trang đang trình bày tốt và việc trang đó vừa được cải thiện trong lần sửa này. Chẳng hạn, hình ba bước trộn danh sách, phép tính ngưỡng 156 và ví dụ chi phí 8,2 ms đều đã được mô tả trong nhận xét trước. Tôi ghi nhận đây là những điểm mạnh được giữ lại.

### 2.1. Ba thay đổi đáng ghi nhận

#### `lec12-s05-00` — Làm rõ khái niệm tập số hiệu bản ghi

**Đã thực hiện tốt đề xuất về thuật ngữ.**

Cụm “một tập số bản ghi” được sửa thành “một tập số hiệu bản ghi”.

Thay đổi ngắn nhưng có ích. Sinh viên dễ phân biệt hai đối tượng:

- Tập số hiệu bản ghi, chẳng hạn \([4,6,11]\).
- Số lượng bản ghi, trong trường hợp này là 3.

Đây là sự phân biệt quan trọng đối với toàn bộ mạch.

Tuy nhiên, đề xuất mở đầu bằng một bài toán tìm kiếm cụ thể vẫn chưa được thực hiện.

#### `lec12-s05-04` — Khôi phục thông tin về vị trí đã xóa

**Đã thực hiện khá tốt đề xuất về nhãn hình.**

Theo nhận xét trước, nhãn dưới cột 4 từng là “Einstein”, khiến thông tin về việc xóa bản ghi chưa rõ. Bản hiện tại ghi trực tiếp “đã xóa”.

Cách sửa này giúp sinh viên nhìn vào cột 4 và nhận ra ngay lý do cần bitmap tồn tại. Bốn giá trị theo chiều dọc của cột cũng minh họa chính xác quá trình chọn nhầm rồi loại bỏ.

Điểm còn thiếu là thông báo sự kiện xóa giữa hai truy vấn. Nhãn hiện tại giải thích trạng thái của cột 4, nhưng chưa giải thích sự thay đổi so với trang trước.

#### `lec12-s05-07` — Đặt phép AND bitmap cạnh phép giao danh sách

**Đã thực hiện tốt đề xuất quan trọng về liên kết hai phương pháp.**

Bản hiện tại bổ sung trực tiếp:

\[
110\operatorname{AND}101=100,\qquad
[1,2]\cap[1,3]=[1].
\]

Đây là thay đổi tốt nhất của lần sửa này.

Sinh viên có thể nhìn thấy ba mức biểu diễn của cùng một bài toán:

1. Hai từ khóa cần tìm.
2. Hai cách biểu diễn tập tài liệu.
3. Thuật toán tìm số hiệu chung bằng hai con trỏ.

Công thức nằm ngay phía trên ba khung thuật toán nên thuận tiện để đối chiếu kết quả.

Còn thiếu câu hỏi cụ thể “Tài liệu nào chứa đồng thời `data` và `clean`?” và một ví dụ có cả hai hướng tiến con trỏ.

### 2.2. Những đề xuất chưa được thực hiện đầy đủ

#### `lec12-s05-01` — Từ bản ghi gốc đến bitmap

**Mức thực hiện: Một phần, chưa thấy tiến bộ đáng kể so với lần trước.**

Cột 9 được làm nổi rõ, nhãn Singh dễ đọc, hai tập số hiệu nằm ngay trong nhãn hàng. Những chi tiết này tiếp tục phát huy tác dụng.

Vẫn chưa có:

- Bảng dữ liệu gốc thu nhỏ.
- Đường nối từ giá trị thuộc tính đến bit tương ứng.
- Ví dụ thay trực tiếp \(A,a,j\) bằng khoa, Finance và số hiệu 9.
- Giải thích các đường dọc chia nhóm ba bản ghi.

Trang giải thích tốt cách sử dụng bitmap đã lập. Sinh viên vẫn cần tự hình dung quá trình tạo bitmap.

#### `lec12-s05-02` — Phát biểu và giải ba truy vấn

**Mức thực hiện: Một phần.**

Câu hỏi (b) được đặt trước trang lời giải và hàng lương có chú thích “lập sẵn”. Đây là những điểm tốt đã có từ phiên bản trước.

Các đề xuất còn thiếu:

- Phát biểu đầy đủ truy vấn (a) và (c).
- Làm nổi nguồn đóng góp các bit của phép OR.
- Kết luận truy vấn (a) có năm người.
- Giải thích cách hình thành bitmap lương theo ngưỡng.

Tiêu đề “Ba truy vấn” vẫn khiến sinh viên chờ đợi một danh sách ba câu hỏi mà đến cuối trang em mới nhận được một câu hỏi đầy đủ.

#### `lec12-s05-03` — Liên hệ kết quả với số khối cần đọc

**Mức thực hiện: Khá ở nội dung, một phần ở trực quan hóa.**

Ba bit 1 được làm nổi chính xác. Hàng khối được căn theo từng nhóm bản ghi. Kết luận chỉ cần đọc khối 2 và 4 dễ kiểm tra.

Vẫn thiếu hình bốn khối dữ liệu, đường nối từ bit đến bản ghi và chú thích phân biệt chi phí đọc bảng với chi phí đọc chỉ mục.

Đây là trang có khả năng giải thích rõ nhất vì sao chỉ mục hữu ích đối với dữ liệu ngoài bộ nhớ. Hình hiện tại chưa khai thác hết khả năng đó.

#### `lec12-s05-05` — Chi phí tính toán và dung lượng biểu diễn

**Mức thực hiện: Chưa đạt đề xuất trọng tâm.**

Bố cục hai cột và các phép tính cụ thể vẫn được giữ nguyên. Các kết quả 313, 626, 156 và 157 đều chính xác theo mô hình đã nêu.

Tuy nhiên, trang vẫn thiếu:

- Hình từ máy 32 bit và phần đệm.
- Minh họa một phép toán xử lý đồng thời nhiều bit.
- Thanh so sánh dung lượng bitmap và danh sách.
- Giả thiết của phép so sánh dung lượng.
- Câu hỏi chuyển tiếp sang chỉ mục đảo.

Đây vẫn là trang có mật độ công thức lớn nhất và cần nhiều lời giảng bổ sung nhất.

#### `lec12-s05-06` — Chuyển từ bitmap sang chỉ mục đảo

**Mức thực hiện: Khá tốt trong ví dụ tài liệu, chưa hoàn thành liên kết toàn mạch.**

Hai lần xuất hiện của `data`, danh sách \([1,2]\) và hai bit 1 tương ứng được đóng khung rõ. Việc bổ sung phép AND đối chiếu ở `lec12-s05-07` làm cho cặp trang này tốt hơn trước.

Tuy nhiên, vẫn chưa có phép chuyển trực tiếp kết quả \([4,6,11]\) của bài toán giảng viên sang danh sách. Chiều “đảo” của chỉ mục cũng chưa được diễn giải bằng hình.

#### `lec12-s05-08` — Bất biến và chi phí của phép trộn

**Mức thực hiện: Một phần, chưa thấy thay đổi đáng kể.**

Cách dùng màu và dấu ngoặc cho hai thành phần chi phí đọc đĩa vẫn tốt. Ví dụ số cụ thể giúp sinh viên kiểm tra phép tính.

Các đề xuất chính còn thiếu:

- Giữ lại trạng thái con trỏ để giải thích bất biến.
- Nối chuyển động con trỏ với cận trên số lần so sánh.
- Viết đủ vế trái của bất đẳng thức.
- Minh họa quá trình định vị và truyền dữ liệu.
- Phát biểu điều kiện áp dụng công thức chi phí.

Trang này vẫn đòi hỏi sinh viên chuyển khá đột ngột từ hình thuật toán sang chứng minh và mô hình đọc đĩa.

#### `lec12-s05-09` — Thuật toán truy vấn theo ngưỡng

**Mức thực hiện: Chưa thực hiện đề xuất trọng tâm.**

Trang vẫn chỉ có đầu vào, đầu ra và hai trường hợp biên AND, OR.

Chưa có ví dụ với ngưỡng trung gian, quy tắc đếm, hình nhiều con trỏ, điều kiện xuất kết quả và giải thích tính đúng đắn.

Đáng chú ý là trang còn rất nhiều khoảng trống. Có thể cải thiện đáng kể ngay trong diện tích hiện tại.

**Đây tiếp tục là thiếu sót lớn nhất của toàn mạch.**

### 2.3. Đánh giá ở cấp độ toàn mạch

Ba đề xuất lớn của lần trước có mức thực hiện khác nhau.

- **Một câu hỏi xuyên suốt — `lec12-s05-00` đến `lec12-s05-03`.** Chưa thực hiện đầy đủ. Trang mở đầu đã rõ thuật ngữ hơn nhưng chưa đặt ra một bài toán cụ thể để trang 03 trả lời.
- **Hai cách biểu diễn cùng một tập kết quả — `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`.** Có tiến bộ thực chất. Hai cách được đặt cạnh nhau trên ví dụ tài liệu. Còn thiếu liên hệ trực tiếp với ví dụ giảng viên đã học.
- **Tổng kết bằng hình sau `lec12-s05-09`.** Chưa thực hiện. Mạch kết thúc ở phát biểu một bài toán mở rộng chưa có lời giải.

## 3. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Hoàn thiện thuật toán truy vấn theo ngưỡng

**Trang `lec12-s05-09`.**

Nếu chỉ sửa được một trang, tôi đề nghị sửa trang này.

Sinh viên vừa học cách trộn hai danh sách. Đây là thời điểm thuận lợi nhất để cho thấy cách mở rộng tư tưởng đó sang nhiều danh sách. Hiện tại, bài giảng dừng ngay trước bước quan trọng ấy.

#### 3.1. Mở bằng một câu hỏi có thể tự trả lời

Đổi tiêu đề thành:

> **Tài liệu nào chứa ít nhất hai trong ba từ khóa?**

Giữ ba tài liệu ở `lec12-s05-06`, bổ sung hai tài liệu để tạo đủ ba trường hợp khớp một, hai và ba từ.

- Tài liệu 1 chứa `data clean`.
- Tài liệu 2 chứa `data base`.
- Tài liệu 3 chứa `clean base`.
- Tài liệu 4 chỉ chứa `data`.
- Tài liệu 5 chứa `data clean base`.

Ba danh sách đảo tương ứng:

\[
\begin{aligned}
L(\text{data})&=[1,2,4,5]\\
L(\text{clean})&=[1,3,5]\\
L(\text{base})&=[2,3,5].
\end{aligned}
\]

Việc bổ sung hai tài liệu là cần thiết. Nếu chỉ dùng ba tài liệu hiện tại thì cả ba đều chứa đúng hai từ, khiến ví dụ khó phân biệt truy vấn OR với truy vấn ít nhất hai từ.

#### 3.2. Hình đề xuất cho `lec12-s05-09`

Vẽ ba hàng danh sách giống phong cách của `lec12-s05-07`. Mỗi hàng có một con trỏ. Bên phải là ô đếm số danh sách cùng chứa định danh đang xét. Bên dưới là kết quả tích lũy.

Cho hiện lần lượt năm trạng thái.

1. **Xét 1.** Ba con trỏ đang ở 1, 1, 2. Có hai danh sách khớp. Xuất 1 và tiến hai con trỏ đầu.
2. **Xét 2.** Ba con trỏ đang ở 2, 3, 2. Có hai danh sách khớp. Xuất 2 và tiến hai con trỏ tương ứng.
3. **Xét 3.** Ba con trỏ đang ở 4, 3, 3. Có hai danh sách khớp. Xuất 3.
4. **Xét 4.** Ba con trỏ đang ở 4, 5, 5. Chỉ một danh sách khớp. Loại 4 và vẫn tiến con trỏ đang ở 4.
5. **Xét 5.** Cả ba con trỏ cùng ở 5. Có ba danh sách khớp. Xuất 5.

Kết quả là \([1,2,3,5]\).

Nên dành riêng một lượt bấm cho bước xét 4 và hỏi sinh viên:

> Nếu không xuất 4 thì có cần tiến con trỏ đang ở 4 không?

Câu hỏi này giúp sinh viên phân biệt điều kiện đưa một số vào kết quả với hành động cần thực hiện để thuật toán tiếp tục.

#### 3.3. Rút ra thuật toán từ hình

Sau khi sinh viên đã quan sát ví dụ, mới đưa ra quy tắc tổng quát.

1. Chọn số nhỏ nhất trong các đầu danh sách chưa hết.
2. Đếm số danh sách đang cùng chỉ vào số ấy.
3. Nếu đủ ngưỡng, đưa số ấy vào kết quả.
4. Tiến tất cả con trỏ đang chỉ vào số vừa xét.
5. Lặp lại cho đến khi hết các danh sách.

Có thể dừng sớm nếu số danh sách chưa hết nhỏ hơn ngưỡng yêu cầu.

**Vì sao đúng?** Những danh sách đang đứng ở số lớn hơn không thể chứa số nhỏ nhất trong phần còn lại. Do đó, số con trỏ cùng chỉ vào số nhỏ nhất cho biết chính xác có bao nhiêu từ khóa xuất hiện trong tài liệu ấy.

Đây chính là lập luận “bên kia đã tới 3” ở `lec12-s05-07`, nay được mở rộng cho nhiều danh sách.

#### 3.4. Kết nối trở lại AND và OR

Giữ nguyên ba danh sách và chỉ thay đổi ngưỡng.

- \(k=1\) cho kết quả \([1,2,3,4,5]\).
- \(k=2\) cho kết quả \([1,2,3,5]\).
- \(k=3\) cho kết quả \([5]\).

Sinh viên nhìn thấy trực tiếp tập kết quả thu hẹp dần khi tăng ngưỡng.

Nếu hình quá chật, nên chia `lec12-s05-09` thành hai trang. Trang đầu chạy ví dụ, trang sau giải thích thuật toán, tính đúng đắn và hai trường hợp biên.

### Ưu tiên 2 — Dùng một bài toán xuyên suốt để giải thích hai loại chỉ mục

**Trang `lec12-s05-00`, `lec12-s05-03`, `lec12-s05-05`, `lec12-s05-06`, `lec12-s05-07`.**

Bản hiện tại đã nối được bitmap và danh sách ở ví dụ tài liệu. Nên tiến thêm một bước bằng cách để sinh viên giải lại chính truy vấn giảng viên đã biết kết quả.

#### 3.5. Đặt vấn đề ở `lec12-s05-00`

Giữ câu dẫn hiện tại nhưng đặt phía trên một câu hỏi cụ thể:

> Có 12 giảng viên nằm trong 4 khối dữ liệu. Muốn đếm số người thuộc khoa Máy tính hoặc Vật lý và có lương từ 80 000, ta có cần đọc cả 4 khối không?

Hình đề xuất gồm bốn hình chữ nhật, mỗi hình chứa ba số hiệu bản ghi liên tiếp. Tất cả các khối cùng màu, chưa chỉ ra đáp án.

Bên dưới ghi:

> Tìm số hiệu phù hợp trước, rồi mới quyết định cần đọc dữ liệu nào.

Sinh viên có một câu hỏi để theo đuổi ngay từ đầu mạch.

#### 3.6. Trả lời bằng hình ở `lec12-s05-03`

Dùng lại bốn hình chữ nhật của trang mở đầu.

- Khối 1 chứa 1, 2, 3, tô xám.
- Khối 2 chứa **4**, 5, **6**, tô xanh.
- Khối 3 chứa 7, 8, 9, tô xám.
- Khối 4 chứa 10, **11**, 12, tô xanh.

Kẻ ba đường nối từ ba bit 1 của hàng kết quả xuống các bản ghi tương ứng. Hai đường nối đầu cùng đi vào khối 2.

Tách phần diễn giải hiện tại thành hai kết luận dễ nhìn.

> **Chỉ cần đếm:** Có 3 bit 1. Đọc 0 khối của bảng gốc.
>
> **Cần lấy tên:** Ba bản ghi nằm trong 2 khối. Đọc khối 2 và 4.

Ghi thêm chú thích nhỏ rằng số khối trên chưa tính chi phí đọc chỉ mục.

Điểm sinh viên cần nhớ là **ba bản ghi phù hợp có thể chỉ cần hai lần đọc khối dữ liệu** trong cách bố trí minh họa.

#### 3.7. Chuyển sang danh sách ở `lec12-s05-06`

Trước ví dụ tài liệu, dùng lại kết quả truy vấn (b) của `lec12-s05-03`, ở thời điểm trước khi xóa bản ghi 4.

\[
\underbrace{000101000010}_{\text{12 vị trí}}
\quad\longleftrightarrow\quad
\underbrace{[4,6,11]}_{\text{3 định danh}}
\]

Vẽ 12 ô bit có số hiệu phía trên. Từ ba bit 1, nối xuống ba ô 4, 6 và 11 của danh sách.

Đặt dưới hình:

> Bitmap ghi trạng thái của mọi vị trí. Danh sách ghi số hiệu của những vị trí được chọn.

Sau đó mới chuyển sang ví dụ `data`, `clean`, `base`.

Cần ghi rõ đây là minh họa sự tương đương về thông tin. Trong ví dụ chỉ có 12 vị trí, ba định danh 64 bit thực tế vẫn chiếm nhiều dung lượng hơn bitmap 12 bit.

#### 3.8. Cho sinh viên giải lại truy vấn ở `lec12-s05-07`

Giữ nguyên hình trộn ba bước hiện tại. Sau đó đưa ra một bài tập ngắn:

\[
\begin{aligned}
L_1&=[1,4,6,7,11]\\
L_2&=[2,4,6,9,11,12].
\end{aligned}
\]

Đây chính là hai hàng đầu vào của truy vấn (b).

Diễn biến thuật toán:

1. 1 nhỏ hơn 2, bỏ 1.
2. 4 lớn hơn 2, bỏ 2.
3. 4 bằng 4, lấy 4.
4. 6 bằng 6, lấy 6.
5. 7 nhỏ hơn 9, bỏ 7.
6. 11 lớn hơn 9, bỏ 9.
7. 11 bằng 11, lấy 11.
8. Danh sách thứ nhất hết, dừng.

Kết quả vẫn là \([4,6,11]\).

Ví dụ này có ba lợi ích cùng lúc. Sinh viên thực hành được cả hai hướng tiến con trỏ, kiểm tra được tính tương đương với AND trên bitmap và có thể nhắc lại vì sao chỉ đọc khối 2 và 4.

### Ưu tiên 3 — Giúp sinh viên nhìn thấy từ máy trước khi tính chi phí

**Trang `lec12-s05-04`, `lec12-s05-05`.**

Một khó khăn của sinh viên lần đầu học phần này là phải phân biệt nhiều đơn vị xuất hiện gần nhau:

- Một bit biểu diễn một vị trí bản ghi.
- Một khối dữ liệu trong ví dụ chứa ba bản ghi.
- Một từ máy chứa 32 bit.
- Một định danh trong ví dụ dung lượng chiếm 64 bit.

Hình hiện tại mới trực quan hóa hai đơn vị đầu tiên.

Nên tách `lec12-s05-05` thành hai trang hoặc hai trạng thái trình chiếu độc lập.

#### 3.9. Phần A — Vì sao 10 000 vị trí chỉ cần 313 phép AND?

Vẽ hai hàng bitmap 12 bit từ `lec12-s05-03`. Mỗi hàng đặt trong một khung gồm 32 ô.

- 12 ô đầu chứa bit dữ liệu.
- 20 ô cuối tô xám và ghi “bit đệm”.
- Một dấu AND lớn nối hai hàng với hàng kết quả.
- Một dấu ngoặc bao toàn bộ 32 ô, ghi “1 từ máy”.

Bên dưới ghi:

> Một phép AND trên từ 32 bit xử lý đồng thời cả 12 vị trí trong ví dụ.

Tiếp theo, minh họa trường hợp 10 000 vị trí bằng những hộp liên tiếp:

- Từ 1 có 32 bit.
- Từ 2 có 32 bit.
- Dấu ba chấm.
- Từ 312 có 32 bit.
- Từ 313 có 16 bit dữ liệu và 16 bit đệm.

Sau khi hình xuất hiện mới đưa công thức:

\[
\left\lceil\frac{10\,000}{32}\right\rceil
=312+1=313.
\]

Với NOT, vẽ hai thao tác nối tiếp trên mỗi từ, một lần đảo và một lần AND với \(E\).

Ghi rõ các bit đệm của \(E\) được đặt bằng 0 trong cách cài đặt minh họa. Khi đó, sinh viên có thể giải thích vì sao phép đảo không làm xuất hiện những bản ghi giả ngoài phạm vi dữ liệu.

#### 3.10. Phần B — Khi nào lưu danh sách gọn hơn?

Thay phần lớn các dòng tính bên phải `lec12-s05-05` bằng hai cặp thanh ngang cùng thang đo.

- Trường hợp 10 bản ghi khớp, bitmap dài 10 000 bit, danh sách dài 640 bit.
- Trường hợp 1 000 bản ghi khớp, bitmap dài 10 000 bit, danh sách dài 64 000 bit.

Hai thanh bitmap bằng nhau. Hai thanh danh sách thay đổi theo số lượng bản ghi khớp.

Sau đó đặt câu hỏi:

> Bao nhiêu bản ghi khớp thì hai cách bắt đầu đổi chỗ về dung lượng?

Lúc này mới đưa bất đẳng thức và hai trường hợp sát ngưỡng.

\[
64m<n_r
\]

\[
64\cdot156=9\,984,\qquad
64\cdot157=10\,048.
\]

Nên bổ sung giả thiết rằng phép tính đang so sánh dung lượng biểu diễn thô của một tập kết quả, mỗi định danh 64 bit, chưa xét nén, phần đệm và chi phí quản lý cấu trúc.

Đặc biệt, sinh viên cần phân biệt **dung lượng lưu trữ và thời gian truy vấn**. Bất đẳng thức trên chỉ trả lời câu hỏi về dung lượng.

Kết thúc trang bằng một câu hỏi chuyển tiếp:

> Nếu một triệu tài liệu chỉ có mười tài liệu chứa một từ khóa hiếm, ta có thể lưu riêng mười số hiệu ấy như thế nào?

Câu hỏi này dẫn tự nhiên sang `lec12-s05-06`.

### Ưu tiên 4 — Nối bất biến, số phép so sánh và chi phí đọc đĩa với hình thuật toán

**Trang `lec12-s05-07`, `lec12-s05-08`.**

Trang 07 cho sinh viên thấy thuật toán chạy khá rõ. Sang trang 08, hình biến mất và được thay bằng ba nội dung trừu tượng.

Nên tận dụng hình mà sinh viên vừa hiểu để xây dựng từng lập luận.

#### 3.11. Giải thích bất biến ngay trên trạng thái con trỏ

Tại `lec12-s05-08`, giữ lại khung thứ hai của `lec12-s05-07`, nơi hai con trỏ đang chỉ vào 2 và 3.

- Tô xám các số 1 đã xử lý.
- Đặt kết quả \([1]\) ngay bên dưới.
- Vẽ một mũi tên từ số 3 hướng sang phải, ghi “phần còn lại đều từ 3 trở lên”.
- Gạch chéo số 2, ghi “không thể khớp”.

Sau đó phát biểu bất biến bằng hai câu:

> Mọi số chung trong phần đã xử lý đều đã được đưa vào kết quả.
>
> Mọi số bị bỏ qua đều không thể khớp với phần còn lại của danh sách kia.

Có thể giải thích tính đúng đắn bằng ba bước ngắn.

1. Ban đầu chưa xử lý phần tử nào nên chưa bỏ sót kết quả.
2. Mỗi bước hoặc xuất một số chung, hoặc loại một số chắc chắn không thể khớp.
3. Khi một danh sách hết, không còn khả năng tìm thêm số chung.

Cách này giúp sinh viên tự xây dựng lại lập luận chứng minh từ thuật toán đã quan sát.

#### 3.12. Đếm số lần so sánh từ chuyển động con trỏ

Dùng bốn ô của hai danh sách hiện có. Mỗi khi con trỏ đi qua một ô, tô xám ô đó.

- Lần so sánh thứ nhất làm hai con trỏ cùng tiến, có hai ô được xử lý.
- Lần so sánh thứ hai làm một con trỏ tiến, thêm một ô được xử lý.
- Một danh sách đã hết, còn một ô chưa cần xét.

Đặt ngay dưới hình:

> Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Mỗi con trỏ chỉ đi qua từng phần tử một lần.

Sau đó viết trọn công thức:

\[
C_{\text{so sánh}}\leq |L_1|+|L_2|.
\]

Với ví dụ hiện tại:

\[
C_{\text{so sánh}}=2\leq2+2.
\]

Cách trình bày này giải thích được cả nguồn gốc của cận trên lẫn lý do ví dụ thực tế có thể dừng trước khi xét hết bốn phần tử.

#### 3.13. Minh họa chi phí đọc đĩa bằng thanh thời gian

Giữ hai màu đang có trên `lec12-s05-08`, nhưng gắn chúng với các thao tác cụ thể.

Vẽ một thanh thời gian gồm bốn đoạn:

1. Định vị danh sách thứ nhất, 4 ms.
2. Truyền một khối, 0,1 ms.
3. Định vị danh sách thứ hai, 4 ms.
4. Truyền một khối, 0,1 ms.

Bên dưới là công thức hiện có.

\[
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}.
\]

Nên ghi rõ mô hình đang giả sử hai danh sách chưa có trong bộ nhớ, mỗi danh sách nằm trong một vùng liên tiếp, được đọc trọn trong một lượt và chưa tính chi phí lấy tài liệu kết quả.

Điều kiện đọc trọn một lượt rất quan trọng. Nếu đọc xen kẽ nhiều đoạn của hai danh sách trên đĩa, số lần định vị có thể lớn hơn hai. Nếu dừng sớm và chỉ đọc khi cần, số khối thực sự truyền có thể nhỏ hơn tổng số khối.

Kết luận nên được làm nổi:

> Trong 8,2 ms đọc hai danh sách, riêng thời gian định vị đã chiếm 8 ms, gần 98%.

Đây là một kết luận trực quan có giá trị đối với bài giảng về dữ liệu ngoài bộ nhớ. Sinh viên sẽ hiểu vì sao dù thuật toán chỉ cần hai lần so sánh, chi phí đọc dữ liệu vẫn có thể đáng kể.

## 4. Các chỉnh sửa nhỏ nhưng có tác dụng lớn

### `lec12-s05-01` — Giải thích một bit bằng một bản ghi thật

Bổ sung ba bản ghi minh họa phía trên bitmap.

- Bản ghi 2 thuộc Finance, lương khác 80 000.
- Bản ghi 9 là Singh, thuộc Finance, lương 80 000.
- Bản ghi 12 thuộc khoa khác, lương 80 000.

Từ thuộc tính của bản ghi 9, nối xuống hai bit 1 cùng cột.

Ghi ngay cạnh hình:

\[
B_{\mathrm{Finance}}[9]=1
\]

> Bit thứ 9 bằng 1 vì Singh thuộc khoa Finance.

Chỉ cần một ví dụ như vậy để sinh viên định vị được \(A\), \(a\), \(j\) và \(B_a\) trong định nghĩa.

Ngoài ra, các đường dọc hiện có độ đậm khác nhau, vừa chia nhóm bản ghi vừa đánh dấu các cột cần chú ý. Nên dùng nét mảnh cho ranh giới khối và nền màu cho các cột đang xét để hai ý nghĩa không cạnh tranh với nhau.

### `lec12-s05-02` — Phát biểu đủ ba truy vấn

Có thể dành một vùng nhỏ phía trên bảng cho ba câu hỏi.

- **(a)** Ai thuộc Comp. Sci. hoặc Physics?
- **(b)** Trong số đó, bao nhiêu người có lương từ 80 000?
- **(c)** Sau khi xóa bản ghi 4, còn bao nhiêu người không thuộc Comp. Sci.?

Trang 02 tập trung giải (a) và đặt câu hỏi (b). Trang 03 giải (b). Trang 04 giải (c).

Trong hàng OR, dùng nền xanh nhạt cho các vị trí 1, 7, 11 được lấy từ Comp. Sci., nền cam nhạt cho các vị trí 4, 6 được lấy từ Physics. Cuối hàng ghi “5 người”.

Có một hạn chế nhỏ của ví dụ hiện tại. Hai khoa không có bản ghi chung, nên sinh viên có thể vô tình hiểu OR là cộng hai hàng bit.

Có thể khắc phục bằng cách quay lại hai hàng Finance và lương đúng 80 000 của `lec12-s05-01`, hỏi nếu thực hiện OR thì vị trí 9 có giá trị bao nhiêu. Một cột có hai bit 1 nhưng kết quả vẫn bằng 1 sẽ làm rõ ý nghĩa của phép OR.

Giữ chú thích “lập sẵn” của hàng lương và bổ sung một dòng giải thích rằng có thể tạo bitmap theo ngưỡng bằng cách OR các bitmap của những mức lương từ 80 000 trở lên.

### `lec12-s05-04` — Nêu sự kiện xóa trước khi chạy NOT

Nhãn “đã xóa” hiện tại nên được giữ lại.

Đổi tiêu đề thành:

> **Vì sao đảo bit lại đếm thừa một người?**

Mở đầu bằng câu:

> Sau truy vấn (b), bản ghi 4 bị xóa. Bảng vẫn có 12 vị trí, trong đó 11 vị trí còn bản ghi.

Sau đó giữ nguyên bảng đang có và cho hiện theo trình tự:

1. Hàng Comp. Sci.
2. Hàng bù và kết quả 9.
3. Câu hỏi vị trí nào đang bị tính thừa.
4. Bitmap tồn tại và cột 4.
5. Kết quả cuối cùng 8.

Nên định nghĩa đầy đủ \(E\).

\[
E[j]=
\begin{cases}
1 & \text{nếu vị trí }j\text{ còn bản ghi},\\
0 & \text{nếu vị trí }j\text{ đã bị xóa hoặc để trống}.
\end{cases}
\]

Đồng thời thống nhất ký hiệu \(n_r\) ở `lec12-s05-01` và `lec12-s05-05`. Nếu \(n_r\) đã được quy ước ở các phần trước là số bản ghi hiện có, nên dùng một ký hiệu riêng cho số vị trí của bitmap.

Đây là chỉnh sửa cần thiết để tránh việc sinh viên thay 11 vào công thức dành cho một bitmap vẫn dài 12 vị trí.

### `lec12-s05-06` — Giải thích vì sao gọi là chỉ mục đảo

Hình hiện tại đã làm nổi khá tốt từ `data`. Chỉ cần thêm hai mũi tên có nhãn để giải thích hai chiều tra cứu.

- Từ tài liệu 1 đi đến các từ `data`, `clean`.
- Từ `data` đi đến các tài liệu 1 và 2.

Bên dưới ghi:

> Đảo chiều tra cứu từ “tài liệu chứa những từ nào?” thành “từ này có trong những tài liệu nào?”.

Nên bổ sung một ví dụ rất nhỏ. Nếu tài liệu 1 là `data data clean`, danh sách của `data` vẫn là \([1,2]\).

Ví dụ này giải thích được cụm “tăng nghiêm ngặt” và chuẩn bị cho thuật toán đếm số danh sách ở `lec12-s05-09`. Mỗi tài liệu chỉ được tính một lần cho mỗi từ khóa.

### `lec12-s05-07` — Hoàn thiện trang đang làm tốt nhất

Giữ nguyên phép AND và phép giao vừa bổ sung.

Đặt phía trên một câu hỏi:

> Tài liệu nào chứa đồng thời `data` và `clean`?

Sau đó có thể cho hai biểu thức cùng trỏ xuống dòng “Tài liệu 1”.

Bổ sung điều kiện dừng vào phần quy tắc ở góc trên bên phải để đồng bộ với khung 3 phía dưới.

1. Hai số bằng nhau, xuất số đó và tiến cả hai con trỏ.
2. Hai số khác nhau, tiến con trỏ ở số nhỏ hơn.
3. Một danh sách hết, dừng.

Nếu cần thêm diện tích, có thể rút gọn câu “Như bước trộn của sắp xếp trộn”. Hình ba trạng thái đã đủ sức giải thích cơ chế thuật toán cho cả sinh viên chưa nhớ rõ sắp xếp trộn.

## 5. Đề xuất tổ chức lại toàn mạch

Tôi đề nghị giữ thứ tự kiến thức hiện tại. Trình tự từ bitmap đến danh sách đảo rồi truy vấn nhiều từ khóa là hợp lý. Phần cần cải thiện là câu hỏi dẫn dắt, sự tái sử dụng ví dụ và cách kết thúc mỗi chặng.

### Chặng 1 — Có cần đọc cả bảng không?

**`lec12-s05-00` đến `lec12-s05-03`**

Đặt bài toán bốn khối dữ liệu, lập bitmap từ một số bản ghi cụ thể, kết hợp điều kiện và chỉ ra số khối tiết kiệm được.

Kết luận sinh viên cần tự nói được:

> Ba bản ghi khớp chỉ nằm trong hai khối. Nếu chỉ cần đếm, em có thể trả lời từ chỉ mục.

### Chặng 2 — Máy tính xử lý các bit như thế nào?

**`lec12-s05-04`, `lec12-s05-05`**

Xử lý vị trí đã xóa, minh họa từ máy, đếm phép toán, sau đó đặt vấn đề dung lượng khi bitmap có rất ít bit 1.

Kết luận sinh viên cần tự nói được:

> Một phép toán trên từ máy xử lý nhiều vị trí cùng lúc. Nhưng nếu chỉ có vài vị trí được chọn thì lưu riêng số hiệu của chúng có thể gọn hơn.

### Chặng 3 — Chỉ lưu những số hiệu phù hợp

**`lec12-s05-06` đến `lec12-s05-08`**

Chuyển kết quả bitmap sang danh sách, giải thích chỉ mục đảo, chạy thuật toán hai con trỏ, chứng minh tính đúng đắn bằng hình và tính chi phí đọc danh sách.

Kết luận sinh viên cần tự nói được:

> Vì hai danh sách đã tăng dần, khi hai số khác nhau em có thể bỏ số nhỏ hơn mà không làm mất kết quả.

### Chặng 4 — Nếu chỉ cần khớp một phần các điều kiện thì sao?

**`lec12-s05-09`**

Mở rộng hai con trỏ thành nhiều con trỏ, đếm số danh sách cùng chứa định danh nhỏ nhất và thay đổi ngưỡng để nhận lại OR và AND.

Kết luận sinh viên cần tự nói được:

> Em chỉ cần đếm xem có bao nhiêu danh sách cùng chứa số hiệu đang xét. Đủ ngưỡng thì lấy, sau đó tiến tất cả các con trỏ đang ở số ấy.

### Trang tổng kết đề xuất sau `lec12-s05-09`

Dùng một hình tổng hợp duy nhất để quay lại bài toán mở đầu.

Nửa trái là phép AND giữa hai bitmap của truy vấn (b). Nửa phải là phép giao giữa hai danh sách tương ứng. Hai phía cùng dẫn xuống một kết quả.

\[
\boxed{[4,6,11]}
\]

Dưới kết quả là bốn khối dữ liệu, chỉ khối 2 và 4 được làm nổi. Ghi rõ đây là trạng thái dữ liệu trước khi xóa bản ghi 4.

Ba câu kết luận:

- **Bitmap** xử lý đồng thời nhiều vị trí bằng phép toán trên từ máy.
- **Danh sách đảo** lưu những định danh khớp và cho phép trộn theo thứ tự.
- **Cả hai** giúp kết hợp điều kiện trước khi đọc bản ghi gốc.

Câu hỏi kiểm tra cuối mạch có thể là:

> Có một triệu tài liệu nhưng chỉ mười tài liệu chứa một từ khóa hiếm. Em sẽ biểu diễn tập kết quả bằng cách nào để tiết kiệm dung lượng? Nếu cần tìm tài liệu chứa đồng thời hai từ khóa hiếm, em sẽ kết hợp hai tập kết quả ra sao?

Câu hỏi này kiểm tra được cả khả năng lựa chọn biểu diễn, giải thích bằng số liệu và vận dụng thuật toán.

## 6. Kết luận và chấm điểm

**Bản sửa đã làm rõ hơn mối liên hệ giữa bitmap và danh sách đảo, đặc biệt ở `lec12-s05-07`. Tuy nhiên, sinh viên vẫn chưa thể tự xây dựng lại toàn bộ phương pháp chỉ từ mặt trang.**

Tôi đã kiểm tra các hàng bitmap, kết quả phép giao và những phép tính chi phí trong 10 trang. Các kết quả số đều nhất quán với mô hình trình bày. Những vấn đề chính nằm ở các bước suy luận còn thiếu, điều kiện áp dụng công thức và thuật toán chưa được trình bày ở trang cuối.

So với lần nhận xét trước, tôi tăng nhẹ điểm ý đồ của mạch, mạch dẫn dắt và liên kết ví dụ–toán nhờ việc sửa thuật ngữ và bổ sung phép đối chiếu AND với giao danh sách. Các tiêu chí còn lại chưa có đủ thay đổi thực chất để tăng điểm.

Ba việc nên ưu tiên cho lần sửa tiếp theo, theo thứ tự:

1. **`lec12-s05-09`** — Cho sinh viên nhìn thấy và tự chạy được thuật toán truy vấn theo ngưỡng.
2. **`lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`** — Dùng cùng một bài toán để nối mục tiêu tiết kiệm đọc đĩa với hai cách biểu diễn tập số hiệu.
3. **`lec12-s05-05`, `lec12-s05-08`** — Xây dựng công thức từ hình từ máy, chuyển động con trỏ và quá trình đọc khối.

Điểm dưới đây đánh giá khả năng tự học từ mặt trang. Ba tiêu chí có điều kiện đạt từ 9 điểm vẫn chưa đủ căn cứ để vượt ngưỡng đó.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

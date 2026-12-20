# Nhận xét của Codex: mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach5-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Phạm vi đánh giá gồm 10 ảnh từ `lec12-s05-00` đến `lec12-s05-09`, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Lấy ảnh đính kèm làm căn cứ đánh giá bản hiện tại. Vì `mach.md` không có dấu `⟨bấm k⟩`, các trình tự bấm đề cập dưới đây là đề xuất, chưa thể xác nhận trình tự đang sử dụng.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi tìm các bản ghi thỏa nhiều điều kiện, em có thể kết hợp những tập số hiệu bản ghi phù hợp trước khi đọc dữ liệu gốc. Nhờ đó, em có thể trả lời một truy vấn đếm mà không cần đọc bảng, hoặc chỉ đọc những khối chứa bản ghi cần lấy. Phần này đi từ cách đánh dấu bản ghi bằng bit, sang cách lưu danh sách những số hiệu được chọn, rồi mở rộng đến tìm tài liệu chứa đủ số từ khóa yêu cầu.

Em hiểu được lợi ích của cách làm này khi đọc đến **lec12-s05-03**. Tại trang mở đầu **lec12-s05-00**, em mới biết sẽ kết hợp các tập bản ghi, chưa hình dung được việc đó tiết kiệm bao nhiêu lần đọc dữ liệu.

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng.** Dùng một dãy bit để đánh dấu những bản ghi có cùng một giá trị thuộc tính.

Em làm như sau.

1. Đánh số các bản ghi liên tiếp.
2. Với mỗi giá trị của thuộc tính, tạo một hàng có các vị trí tương ứng với các bản ghi.
3. Ghi 1 nếu bản ghi còn tồn tại và có giá trị đang xét, ghi 0 trong những trường hợp còn lại.
4. Khi tìm kiếm, xem những vị trí mang bit 1.

Chẳng hạn, nhìn hàng Finance, em biết bản ghi 2 và 9 thuộc khoa Finance.

Cách này cho em biết những bản ghi phù hợp mà chưa cần đọc nội dung của từng bản ghi. Đây là phương pháp đầu tiên được giới thiệu trong phần này.

Em hiểu quy tắc lập bitmap từ định nghĩa. Tuy nhiên, việc đối chiếu từng giá trị trong bảng giảng viên gốc với các bit được tạo ra **không rút ra được từ trang chiếu** (`lec12-s05-01`), vì hình chỉ cho xem các bitmap đã lập xong.

#### B. Kết hợp nhiều điều kiện bằng AND và OR — `lec12-s05-01` đến `lec12-s05-03`

**Ý tưởng.** Các hàng bitmap dùng chung thứ tự bản ghi nên em có thể xét những bit nằm cùng cột để kết hợp điều kiện.

Với AND, em giữ một vị trí khi cả hai hàng đều có bit 1. Với OR, em giữ một vị trí khi có ít nhất một hàng mang bit 1.

Ở ví dụ đầu tiên, em thấy Finance có bản ghi 2 và 9, còn lương đúng 80 000 có bản ghi 9 và 12. Chỉ bản ghi 9 thỏa cả hai điều kiện. Đó là Singh.

Ở ví dụ tiếp theo, em thực hiện lần lượt:

1. Lấy những người thuộc Comp. Sci. hoặc Physics, được các bản ghi 1, 4, 6, 7 và 11.
2. Đối chiếu kết quả với hàng lương từ 80 000.
3. Giữ lại các bản ghi 4, 6 và 11.
4. Nếu cần biết số người, em đếm được ba bit 1.
5. Nếu cần lấy tên, em đọc khối 2 và khối 4 vì hai khối này chứa cả ba bản ghi.

Phương pháp trước giúp em biểu diễn một điều kiện. Bây giờ em có thể kết hợp nhiều điều kiện ngay trên các hàng bit và xác định những khối thực sự cần đọc.

Cách tạo hàng “lương từ 80 000” từ các bitmap ứng với từng mức lương **không rút ra được từ trang chiếu** (`lec12-s05-02`). Em chỉ biết hàng này đã được lập sẵn.

#### C. Phủ định bằng NOT và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng.** Đảo các bit để tìm những bản ghi không thỏa điều kiện, sau đó loại những vị trí đã bị xóa.

1. Em lấy hàng Comp. Sci.
2. Em đổi mọi số 0 thành 1 và mọi số 1 thành 0.
3. Em đếm được chín vị trí, trong đó có vị trí 4 của Einstein.
4. Em nhìn hàng đánh dấu sự tồn tại của bản ghi và thấy vị trí 4 đã bị xóa.
5. Em chỉ giữ những vị trí vừa được chọn vừa còn tồn tại, cuối cùng còn tám bản ghi.

Phép đảo có thể chọn nhầm một vị trí đã xóa vì vị trí ấy vốn mang bit 0. Bitmap tồn tại giúp loại trường hợp này.

So với AND và OR trước đó, em cần thêm thông tin về những vị trí còn hợp lệ trong bảng.

Em nhận ra bản ghi 4 đã bị xóa khi nhìn hàng tồn tại. Tuy nhiên, việc Einstein được xóa vào lúc nào so với truy vấn trước, nơi bản ghi 4 vẫn nằm trong kết quả, **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-04`).

#### D. Thực hiện phép toán bitmap theo từ máy — `lec12-s05-04`, `lec12-s05-05`

**Ý tưởng.** Máy tính có thể xử lý đồng thời nhiều vị trí bitmap trong một phép toán.

1. Em chia dãy bit thành từng nhóm vừa với một từ máy.
2. Em thực hiện AND hoặc OR trên các nhóm tương ứng của hai bitmap.
3. Nếu làm NOT, em đảo từng nhóm rồi kết hợp với nhóm tương ứng của bitmap tồn tại.
4. Em tiếp tục cho đến hết dãy.

Nhờ vậy, máy tính có thể xử lý nhiều bản ghi cùng lúc. Đây là cách thực hiện những phép toán mà trước đó em đã làm bằng mắt trên từng cột.

Với 12 vị trí và từ máy 32 bit, 20 bit còn dư được xử lý thế nào, đặc biệt khi thực hiện phép đảo, **không rút ra được từ trang chiếu** (`lec12-s05-05`).

#### E. Chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng.** Với mỗi từ, chỉ lưu số hiệu những tài liệu thực sự chứa từ đó, theo thứ tự tăng dần.

1. Em xem những tài liệu nào có chứa từ đang xét.
2. Em ghi lại số hiệu của các tài liệu ấy.
3. Em sắp các số hiệu theo thứ tự tăng nghiêm ngặt.
4. Khi cần tìm kiếm, em tra danh sách ứng với từ cần tìm.

Ví dụ, `data` xuất hiện trong tài liệu 1 và 2 nên danh sách của nó gồm 1 và 2. Nếu dùng bitmap, em có thể biểu diễn cùng thông tin bằng ba bit 1, 1, 0.

Bitmap dành một vị trí cho mỗi tài liệu. Danh sách đảo chỉ ghi những số hiệu khớp. Em hiểu rằng nếu rất ít tài liệu khớp thì danh sách có thể chiếm ít bộ nhớ hơn.

Em phải tự nối ví dụ giảng viên với ví dụ tài liệu. Trên hình chưa có một tập kết quả của bài toán giảng viên được chuyển trực tiếp từ bitmap sang danh sách.

#### F. Giao hai danh sách đảo — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng.** Dùng hai con trỏ cùng tiến về phía trước để tìm những số xuất hiện trong cả hai danh sách đã sắp tăng.

1. Em đặt một con trỏ ở đầu mỗi danh sách.
2. Nếu hai số bằng nhau, em ghi số đó vào kết quả và tiến cả hai con trỏ.
3. Nếu hai số khác nhau, em tiến con trỏ đang đứng ở số nhỏ hơn.
4. Em dừng khi một danh sách đã hết.

Trong ví dụ, đầu tiên hai bên đều là 1 nên em xuất 1. Sau đó em gặp 2 và 3. Vì danh sách bên kia đã đến 3 và chỉ có thể tăng tiếp, số 2 không còn khả năng khớp. Em bỏ qua 2 và danh sách thứ nhất hết.

Kết quả là tài liệu 1 chứa cả `data` và `clean`.

Thuật toán này giải quyết cùng loại truy vấn yêu cầu đồng thời hai điều kiện như AND trên bitmap. Điểm khác là em so sánh trực tiếp những định danh có trong danh sách, không phải xét mọi vị trí của bitmap.

Đây là thuật toán em có thể tự chạy lại rõ nhất từ hình trên trang.

#### G. Tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước — `lec12-s05-09`

**Ý tưởng.** Một tài liệu được chọn khi nó chứa đủ số từ khóa mà truy vấn yêu cầu.

Em hiểu hai trường hợp đặc biệt:

- Nếu cần tất cả các từ, em tìm những tài liệu xuất hiện trong mọi danh sách.
- Nếu chỉ cần một từ, em tìm những tài liệu xuất hiện trong ít nhất một danh sách.

Bài toán này tổng quát hơn phép giao hai danh sách vì em có thể yêu cầu một số lượng từ khóa bất kỳ.

Tuy nhiên, nếu có ba từ khóa và chỉ cần khớp hai từ, em chưa biết phải đặt các con trỏ ở đâu, so sánh những số nào, đếm như thế nào và khi nào đưa một tài liệu vào kết quả.

**Cách chạy thuật toán không rút ra được từ trang chiếu** (`lec12-s05-09`).

### 1.3. Các công thức chính

#### Định nghĩa bitmap — `lec12-s05-01`

\(1,\ldots,n_r\) là các số hiệu bản ghi. \(A\) là thuộc tính đang xét, \(a\) là một giá trị cụ thể của thuộc tính đó, còn \(j\) là vị trí bản ghi đang kiểm tra.

\(B_a\) là dãy bit ứng với giá trị ấy. Bit thứ \(j\) cho biết bản ghi ở vị trí đó còn tồn tại và có thuộc tính bằng giá trị đang xét hay không.

Em dùng những vị trí mang bit 1 để tìm các bản ghi phù hợp. Tập hợp các bitmap ứng với các giá trị của thuộc tính tạo thành chỉ mục bitmap.

Sau khi xóa một bản ghi, \(n_r\) được hiểu là số vị trí đã cấp hay số bản ghi còn tồn tại thì **không rút ra được từ trang chiếu** (`lec12-s05-01`, `lec12-s05-04`).

#### Phủ định và đếm kết quả — `lec12-s05-04`

\[
(\operatorname{NOT}B_a)\operatorname{AND}E
\]

- \(B_a\) đánh dấu những bản ghi thỏa điều kiện.
- Phần bù đánh dấu các vị trí không được chọn ban đầu.
- \(E\) đánh dấu những vị trí còn tồn tại.
- AND giữ lại những vị trí đáp ứng cả hai yêu cầu.

Cột \(\Sigma\) cho em biết số bit 1 của hàng. Trong ví dụ, có chín bit 1 sau khi đảo và tám bit 1 sau khi loại vị trí đã xóa.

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

Cách so sánh có tính phần đệm của từ máy, chi phí quản lý danh sách hoặc dữ liệu nén hay không, và liệu biểu diễn gọn hơn có tìm kiếm nhanh hơn hay không, **không rút ra được từ trang chiếu** (`lec12-s05-05`).

#### Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\[
L(\text{data})=[1,2],\qquad B_{\text{data}}=110
\]

Hai cách viết đều cho biết tài liệu 1 và 2 chứa `data`, còn tài liệu 3 không chứa từ này.

Tương tự, \(L(\text{clean})=[1,3]\) và \(L(\text{base})=[2,3]\) cho biết các tài liệu chứa từng từ tương ứng.

\[
L_1\cap L_2
\]

\(L_1,L_2\) là hai danh sách đầu vào. Dấu giao yêu cầu giữ lại những định danh có trong cả hai danh sách. Em dùng kết quả để tìm tài liệu chứa đồng thời hai từ khóa.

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

Tuy nhiên, nguồn gốc hai thông số thời gian, việc có nhất thiết phải đọc hết hai danh sách khi thuật toán dừng sớm hay không, và chi phí lấy tài liệu kết quả có được tính vào đây hay không đều **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### Truy vấn theo ngưỡng — `lec12-s05-09`

\[
L(x_1),\ldots,L(x_q),\qquad k
\]

\(q\) là số từ khóa trong truy vấn. Mỗi từ có một danh sách các tài liệu chứa nó. \(k\) là số từ khóa tối thiểu mà một tài liệu phải chứa để được chọn.

- \(k=q\) nghĩa là phải chứa tất cả các từ khóa.
- \(k=1\) nghĩa là chỉ cần chứa ít nhất một từ khóa.

Em hiểu điều kiện để một tài liệu được chọn. Cách tính kết quả cho trường hợp \(1<k<q\) **không rút ra được từ trang chiếu** (`lec12-s05-09`).

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

**Bản hiện tại đã cải thiện một số chi tiết trình bày, đặc biệt là các nhãn tên và khả năng nhận diện cột cần chú ý. Những đề xuất lớn về tổ chức mạch, trực quan hóa chi phí và hoàn thiện thuật toán cuối vẫn chưa được thực hiện đầy đủ.**

Điểm cần lưu ý khi đánh giá là nhiều thành phần tốt của bản hiện tại đã được mô tả trong nhận xét lần trước. Chẳng hạn, ba khung trộn danh sách, hai ví dụ dung lượng và phép tính ngưỡng 156 đều đã có. Tôi ghi nhận chúng là điểm mạnh được giữ lại, không tính toàn bộ là kết quả của lần chỉnh sửa này.

### 2.1. Đối chiếu từng trang

#### `lec12-s05-00` — Mở đầu bằng một vấn đề tìm kiếm

**Mức thực hiện: Chưa đạt đề xuất chính.**

- **Đã có:** Câu dẫn nêu đúng ý tưởng kết hợp các tập bản ghi trước khi đọc dữ liệu.
- **Chưa có:** Tình huống 12 giảng viên nằm trong bốn khối, câu hỏi có cần đọc cả bốn khối hay không và hình minh họa nhu cầu tìm kiếm.
- **Còn vướng:** Cụm “một tập số bản ghi” vẫn dễ bị hiểu thành một số lượng bản ghi.

Sinh viên có thể nhắc lại mục tiêu kỹ thuật, nhưng chưa có một vấn đề cụ thể để theo đuổi xuyên suốt phần học.

#### `lec12-s05-01` — Cho thấy một bit được sinh ra như thế nào

**Mức thực hiện: Một phần, xử lý tốt chi tiết trình bày.**

- **Đã làm tốt:** Nhãn Singh hiện nằm dưới bảng, tách khỏi đường kẻ. Cột 9 được làm nổi xuyên suốt ba hàng. Các số hiệu 2, 9 và 9, 12 xuất hiện ngay trong nhãn hàng, giúp đối chiếu nhanh.
- **Chưa có:** Bảng dữ liệu gốc thu nhỏ, đường nối từ giá trị thuộc tính đến bit, chú thích cụ thể \(B_{\mathrm{Finance}}[9]=1\).
- **Còn vướng:** Các đường phân nhóm ba bản ghi xuất hiện trước khi sinh viên biết chúng biểu diễn khối dữ liệu.

Hình hiện tại giải thích tốt **cách sử dụng bitmap đã có**. Khâu tạo bitmap vẫn chủ yếu dựa vào định nghĩa bằng chữ.

#### `lec12-s05-02` — Để sinh viên tự thực hiện phép OR

**Mức thực hiện: Một phần.**

- **Đã có:** Câu hỏi cho truy vấn (b), chú thích hàng lương được lập sẵn và sự phân biệt bằng chữ giữa lương đúng 80 000 với lương từ 80 000.
- **Chưa có:** Ba câu hỏi (a), (b), (c) được phát biểu đầy đủ, màu phân biệt nguồn đóng góp các bit của OR và kết luận có năm giảng viên.
- **Còn vướng:** Tiêu đề vẫn hứa hẹn ba truy vấn nhưng sinh viên chưa biết nội dung truy vấn thứ ba.

Việc dành riêng trang sau để giải (b) là hợp lý. Cơ hội cho sinh viên tự dự đoán kết quả OR chưa được khai thác rõ trên mặt trang.

#### `lec12-s05-03` — Biến kết quả bitmap thành lợi ích đọc đĩa

**Mức thực hiện: Một phần, kết quả đúng và dễ kiểm tra.**

- **Đã có:** Ba bit 1 được làm nổi, hàng khối được căn theo từng nhóm ba bản ghi, kết luận lấy tên chỉ đọc khối 2 và 4.
- **Chưa có:** Hình bốn khối dữ liệu, đường nối từ bit đến bản ghi, hai tình huống đếm và lấy tên được tách riêng, chú thích về chi phí đọc chỉ mục.

Đây là trang thể hiện rõ nhất lợi ích của bitmap đối với bài toán dữ liệu ngoài bộ nhớ. Tuy vậy, sinh viên vẫn phải tự suy luận vì sao ba bản ghi chỉ cần hai khối.

#### `lec12-s05-04` — Cho thấy phép NOT đếm sai trước khi sửa

**Mức thực hiện: Khá tốt ở phần minh họa, còn thiếu bối cảnh.**

- **Đã làm tốt:** Nhãn Einstein đã được đưa xuống dưới bảng và không còn bị đường kẻ xuyên qua. Cột 4 nổi bật, có đủ bốn trạng thái 0, 1, 0, 0. Cột tổng cho thấy kết quả giảm từ 9 xuống 8. Ký hiệu (c) kết nối được với chuỗi truy vấn trước đó.
- **Chưa có:** Thông báo vừa xóa Einstein, câu hỏi đầy đủ của truy vấn (c), định nghĩa rõ cả hai giá trị của bitmap tồn tại và chú thích 12 vị trí nhưng chỉ còn 11 bản ghi.

Việc đổi nhãn từ “Einstein (xóa)” thành “Einstein” giải quyết được lỗi hiển thị, nhưng đồng thời làm mất một thông tin có ích. Nên khôi phục thông tin xóa bằng một câu riêng phía trên bảng.

#### `lec12-s05-05` — Tách chi phí tính toán và dung lượng lưu trữ

**Mức thực hiện: Một phần ở bố cục, chưa đạt yêu cầu trực quan.**

- **Đã có:** Hai nhóm nội dung được phân bố sang trái và phải. Bảng đếm phép toán rõ ràng. Các phép tính 313, 626, 156 và 157 đều chính xác theo mô hình đã nêu.
- **Chưa có:** Hình từ máy 32 bit, bit đệm, thanh so sánh dung lượng, giả thiết của phép so sánh và câu hỏi dẫn sang chỉ mục đảo.
- **Còn vướng:** Hai nhóm kiến thức vẫn cùng xuất hiện trên một trang với mật độ công thức lớn.

Các ví dụ số là điểm mạnh đã có từ lần trước. Lần chỉnh sửa này chưa giải quyết được khó khăn chính là giúp sinh viên hình dung các đại lượng trước khi tính.

#### `lec12-s05-06` — Dùng cùng một tập kết quả để chuyển sang chỉ mục đảo

**Mức thực hiện: Một phần, liên hệ cục bộ khá tốt.**

- **Đã làm tốt:** Hai lần xuất hiện của `data` được đóng khung. Danh sách \([1,2]\) và hai bit 1 tương ứng cũng được làm nổi. Sinh viên có thể đối chiếu bằng mắt.
- **Chưa có:** Chuyển trực tiếp kết quả \([4,6,11]\) của bài toán giảng viên sang danh sách, giải thích rõ chiều đảo và trường hợp một từ xuất hiện nhiều lần trong cùng tài liệu.

Trang hiện tại đã cho thấy hai cách biểu diễn cùng một tập. Tuy nhiên, lý do chuyển từ bài toán trước sang bài toán mới vẫn chưa đủ rõ.

#### `lec12-s05-07` — Giữ hình ba bước và giải thích lý do bỏ phần tử

**Mức thực hiện: Tốt nhất trong toàn mạch.**

- **Đã làm tốt:** Giữ được ba trạng thái liên tiếp, con trỏ, phần tử đã duyệt, kết quả tích lũy và điều kiện dừng. Chú thích “bên kia đã tới 3” giúp giải thích vì sao có thể bỏ số 2.
- **Còn thiếu:** Câu hỏi truy vấn cụ thể, sự đối chiếu với AND trên bitmap và ví dụ có cả trường hợp tiến con trỏ thứ nhất lẫn con trỏ thứ hai.

Đây là trang gần nhất với mục tiêu sinh viên có thể tự kể lại thuật toán từ mặt trang. Nên lấy cách trình bày này làm mẫu cho những trang thuật toán khác.

#### `lec12-s05-08` — Nối bất biến và chi phí với chuyển động con trỏ

**Mức thực hiện: Một phần.**

- **Đã có:** Công thức được tách thành hai phần bằng màu và dấu ngoặc, có chú thích định vị và truyền khối, có ví dụ số cụ thể.
- **Chưa có:** Hình con trỏ làm căn cứ cho bất biến, giải thích mỗi lần so sánh làm ít nhất một con trỏ tiến, hình đọc khối trên đĩa và các giả thiết đầy đủ của mô hình.
- **Còn vướng:** Công thức số lần so sánh bắt đầu bằng dấu \(\leq\), còn đại lượng ở vế trái nằm riêng trong dòng chữ phía trên.

Sinh viên có thể thay số và tính được 8,2 ms. Khả năng tự xây dựng công thức từ hoạt động của thuật toán vẫn còn hạn chế.

#### `lec12-s05-09` — Hoàn thiện bài toán ít nhất \(k\) trong \(q\) từ khóa

**Mức thực hiện: Chưa thực hiện đề xuất trọng tâm.**

Trang vẫn chỉ có đầu vào, đầu ra và hai trường hợp biên AND, OR.

Chưa có ví dụ với ngưỡng trung gian, hình nhiều con trỏ, quy tắc đếm, điều kiện xuất kết quả và giải thích tính đúng đắn. Khoảng trống trên trang vẫn rất lớn.

Đây cũng chính là thiếu sót quan trọng nhất đã được nêu ở lần nhận xét trước.

### 2.2. Đối chiếu các đề xuất ở cấp độ toàn mạch

Ba đề xuất lớn vẫn chưa thể hiện đầy đủ:

- **Một câu hỏi xuyên suốt** — `lec12-s05-00` đến `lec12-s05-03` chưa tạo thành một cặp đặt vấn đề và giải quyết vấn đề rõ ràng.
- **Dùng cùng ví dụ để so sánh hai cách biểu diễn** — `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07` vẫn chưa cùng trả về một tập định danh trong hai cách giải.
- **Tổng kết bằng hình** — sau `lec12-s05-09` chưa có phần quay lại câu hỏi ban đầu và tổng hợp bitmap, danh sách đảo, số khối cần đọc.

Nhìn chung, bản sửa tiến bộ rõ hơn ở khả năng đọc từng hình so với khả năng kết nối các hình thành một câu chuyện hoàn chỉnh.

---

## 3. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Hoàn thiện thuật toán truy vấn theo ngưỡng

**Trang `lec12-s05-09`.**

Nếu chỉ có thể sửa một trang, tôi đề nghị sửa trang này.

Đây là chỗ sinh viên đã biết hai phép toán cơ bản, vừa học cách trộn hai danh sách, nhưng lại không được nhìn thấy cách vận dụng kiến thức đó vào bài toán tổng quát hơn.

#### Đề xuất nội dung

Đổi tiêu đề thành:

> **Tài liệu nào chứa ít nhất hai trong ba từ khóa?**

Giữ ba tài liệu của `lec12-s05-06`, bổ sung hai tài liệu để có đủ trường hợp khớp một, hai và ba từ.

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

#### Hình đề xuất

Vẽ ba hàng danh sách giống phong cách của `lec12-s05-07`. Mỗi hàng có một con trỏ. Bên phải là ô đếm số danh sách cùng chứa định danh đang xét. Bên dưới là kết quả tích lũy.

Cho hiện lần lượt năm trạng thái:

1. **Xét 1.** Ba con trỏ đang ở 1, 1, 2. Có hai danh sách khớp. Xuất 1 và tiến hai con trỏ đầu.
2. **Xét 2.** Ba con trỏ đang ở 2, 3, 2. Có hai danh sách khớp. Xuất 2.
3. **Xét 3.** Ba con trỏ đang ở 4, 3, 3. Có hai danh sách khớp. Xuất 3.
4. **Xét 4.** Ba con trỏ đang ở 4, 5, 5. Chỉ một danh sách khớp. Loại 4 và vẫn tiến con trỏ đang ở 4.
5. **Xét 5.** Cả ba con trỏ cùng ở 5. Có ba danh sách khớp. Xuất 5.

Kết quả là \([1,2,3,5]\).

Bước xét 4 đặc biệt quan trọng. Nó giúp sinh viên thấy rằng một định danh không đạt ngưỡng vẫn phải được xử lý để thuật toán tiếp tục.

#### Rút ra thuật toán từ hình

1. Chọn số nhỏ nhất trong các đầu danh sách chưa hết.
2. Đếm số danh sách đang cùng chỉ vào số ấy.
3. Nếu đủ ngưỡng, đưa số ấy vào kết quả.
4. Tiến tất cả con trỏ đang chỉ vào số vừa xét.
5. Lặp lại cho đến khi không còn danh sách nào để xét.

**Vì sao đúng?** Những danh sách đang đứng ở số lớn hơn không thể chứa số nhỏ nhất trong phần còn lại. Do đó, số con trỏ cùng chỉ vào số nhỏ nhất cho biết chính xác có bao nhiêu từ khóa xuất hiện trong tài liệu ấy.

Cuối cùng, giữ nguyên hình và chỉ thay đổi ngưỡng:

- \(k=1\) cho kết quả \([1,2,3,4,5]\).
- \(k=2\) cho kết quả \([1,2,3,5]\).
- \(k=3\) cho kết quả \([5]\).

Khi đó, sinh viên nhìn thấy trực tiếp quan hệ giữa OR, truy vấn theo ngưỡng và AND.

Có thể chia nội dung thành hai trang nếu hình năm trạng thái quá chật. Trang đầu chạy ví dụ, trang sau rút ra thuật toán và giải thích tính đúng đắn.

### Ưu tiên 2 — Biến bitmap và danh sách đảo thành hai cách giải cùng một bài toán

**Trang `lec12-s05-03`, `lec12-s05-05`, `lec12-s05-06`, `lec12-s05-07`.**

Hiện tại, sinh viên có thể nhớ hai nhóm kiến thức tách rời:

- Bitmap dùng cho bảng giảng viên.
- Chỉ mục đảo dùng cho tài liệu văn bản.

Trong khi đó, điều đáng nhớ hơn là cả hai đều biểu diễn một tập định danh và đều có thể thực hiện truy vấn kết hợp điều kiện.

#### Hình chuyển tiếp đề xuất cho `lec12-s05-06`

Dùng lại chính kết quả của `lec12-s05-03`.

\[
\underbrace{000101000010}_{\text{12 vị trí}}
\quad\longleftrightarrow\quad
\underbrace{[4,6,11]}_{\text{3 định danh}}
\]

Vẽ từng bit trong một ô riêng, đánh số từ 1 đến 12 phía trên. Từ ba bit 1, vẽ ba đường nối xuống các ô 4, 6 và 11 của danh sách.

Đặt dưới hình câu kết luận:

> Bitmap ghi trạng thái của mọi vị trí. Danh sách ghi số hiệu của những vị trí được chọn.

Sau đó chuyển sang ví dụ tài liệu và giải nghĩa chữ **đảo** bằng hai chiều tra cứu:

- Từ tài liệu 1, tìm được các từ `data`, `clean`.
- Từ `data`, tìm được các tài liệu 1 và 2.

Bổ sung một câu ngắn rằng mỗi tài liệu chỉ xuất hiện một lần trong danh sách của một từ, kể cả khi từ đó lặp lại nhiều lần.

Cần chú thích đây là hình minh họa sự tương đương về thông tin. Với chỉ 12 vị trí, ba định danh 64 bit thực tế chiếm nhiều dung lượng hơn bitmap 12 bit.

#### Dùng lại ví dụ giảng viên ở `lec12-s05-07`

Sau hình trộn ba bước hiện có, cho sinh viên thử hai danh sách:

\[
\begin{aligned}
L_1&=[1,4,6,7,11]\\
L_2&=[2,4,6,9,11,12].
\end{aligned}
\]

Đây chính là hai hàng đầu vào của truy vấn (b).

Diễn biến có thể trình bày bằng một dãy trạng thái ngắn:

- 1 nhỏ hơn 2, bỏ 1.
- 4 lớn hơn 2, bỏ 2.
- 4 bằng 4, lấy 4.
- 6 bằng 6, lấy 6.
- 7 nhỏ hơn 9, bỏ 7.
- 11 lớn hơn 9, bỏ 9.
- 11 bằng 11, lấy 11.
- Danh sách thứ nhất hết, dừng.

Kết quả vẫn là \([4,6,11]\).

Ví dụ này có ba lợi ích cùng lúc. Sinh viên thực hành được cả hai hướng tiến con trỏ, kiểm tra được tính tương đương với AND trên bitmap và có thể nhắc lại vì sao chỉ đọc khối 2 và 4.

### Ưu tiên 3 — Làm rõ chi phí xử lý bitmap bằng hình từ máy

**Trang `lec12-s05-04`, `lec12-s05-05`.**

Đây là trang có mật độ thông tin cao nhất, trong khi hình ảnh giải thích cơ chế xử lý lại ít nhất.

Sinh viên vừa thấy một đường dọc chia nhóm ba bản ghi trên các trang trước. Sau đó xuất hiện từ máy 32 bit, rồi đến định danh 64 bit. Nếu không phân biệt các đơn vị, sinh viên dễ nhầm nhóm ba cột chính là một từ máy.

Nên tách `lec12-s05-05` thành hai trang hoặc hai trạng thái trình chiếu độc lập.

#### Phần A. Vì sao 10 000 vị trí chỉ cần 313 phép AND?

Vẽ hai hàng bitmap 12 bit từ `lec12-s05-03`. Mỗi hàng đặt trong một khung 32 ô.

- 12 ô đầu chứa bit thật.
- 20 ô cuối tô xám và ghi “bit đệm”.
- Một dấu AND lớn nối hai hàng với hàng kết quả.
- Một dấu ngoặc bao toàn bộ 32 ô, ghi “1 từ máy”.

Bên dưới ghi:

> Một phép AND trên từ 32 bit xử lý đồng thời cả 12 vị trí trong ví dụ.

Tiếp theo, minh họa trường hợp 10 000 vị trí bằng các hộp liên tiếp:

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

Ghi rõ các bit đệm của \(E\) được đặt bằng 0. Khi đó, sinh viên có thể giải thích vì sao đảo bit không làm xuất hiện những bản ghi giả ngoài 12 vị trí thực.

Nên giữ một chú thích phân biệt ba đơn vị:

- **Bit** biểu diễn trạng thái của một vị trí bản ghi.
- **Từ máy** là nhóm bit được xử lý trong cùng một phép toán.
- **Khối đĩa** là đơn vị đọc dữ liệu từ thiết bị lưu trữ.

#### Phần B. Khi nào lưu danh sách gọn hơn?

Thay phần lớn các dòng tính bên phải hiện tại bằng hai cặp thanh ngang cùng thang đo.

- Trường hợp 10 bản ghi khớp, bitmap dài 10 000 bit, danh sách dài 640 bit.
- Trường hợp 1 000 bản ghi khớp, bitmap dài 10 000 bit, danh sách dài 64 000 bit.

Hai thanh bitmap phải bằng nhau. Hai thanh danh sách thay đổi theo số lượng bản ghi khớp.

Sau đó đặt câu hỏi:

> Bao nhiêu bản ghi khớp thì hai cách bắt đầu đổi chỗ về dung lượng?

Lúc này mới đưa bất đẳng thức và hai trường hợp sát ngưỡng:

\[
64m<n_r
\]

\[
64\cdot156=9\,984,\qquad
64\cdot157=10\,048.
\]

Bổ sung giả thiết rằng phép tính đang so sánh dung lượng biểu diễn thô, mỗi định danh 64 bit, chưa xét nén, phần đệm và chi phí quản lý cấu trúc.

Đây cũng là nơi thích hợp để nhấn mạnh **dung lượng lưu trữ và thời gian truy vấn là hai đại lượng khác nhau**. Bất đẳng thức trên chỉ giải quyết câu hỏi về dung lượng.

### Ưu tiên 4 — Nối bất biến, số phép so sánh và chi phí đọc đĩa với hình thuật toán

**Trang `lec12-s05-07`, `lec12-s05-08`.**

Trang 07 cho sinh viên thấy thuật toán chạy. Sang trang 08, hình biến mất và được thay bằng ba nội dung trừu tượng. Đây là một bước chuyển khá đột ngột.

#### A. Giải thích bất biến ngay trên trạng thái con trỏ

Giữ lại khung thứ hai của `lec12-s05-07`, nơi hai con trỏ đang chỉ vào 2 và 3.

- Tô xám các số 1 đã xử lý.
- Đặt kết quả \([1]\) ngay bên dưới.
- Vẽ một mũi tên từ số 3 hướng sang phải, ghi “phần còn lại đều từ 3 trở lên”.
- Gạch chéo số 2, ghi “không thể khớp”.

Sau đó phát biểu bất biến bằng hai câu:

> Mọi số chung trong phần đã xử lý đều đã được đưa vào kết quả.
> Mọi số bị bỏ qua đều không thể khớp với phần còn lại của danh sách kia.

Có thể giải thích tính đúng đắn bằng ba bước ngắn:

1. Ban đầu chưa xử lý phần tử nào nên chưa bỏ sót kết quả.
2. Mỗi bước hoặc xuất một số chung, hoặc loại một số chắc chắn không thể khớp.
3. Khi một danh sách hết, không còn khả năng tìm thêm số chung.

Như vậy, sinh viên có thể tự giải thích lý do thuật toán đúng dựa trên hình đã hiểu.

#### B. Đếm số lần so sánh từ chuyển động con trỏ

Dùng bốn ô của hai danh sách hiện có. Mỗi khi con trỏ đi qua một ô, tô xám ô đó.

- Lần so sánh thứ nhất làm hai con trỏ cùng tiến, có hai ô được xử lý.
- Lần so sánh thứ hai làm một con trỏ tiến, thêm một ô được xử lý.
- Một danh sách đã hết, còn một ô chưa cần xét.

Đặt ngay dưới hình câu:

> Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Mỗi con trỏ chỉ đi qua từng phần tử một lần.

Sau đó viết trọn công thức:

\[
C_{\text{so sánh}}\leq |L_1|+|L_2|.
\]

Với ví dụ hiện tại:

\[
C_{\text{so sánh}}=2\leq 2+2.
\]

Cách này giải thích được cả nguồn gốc của cận trên lẫn lý do ví dụ thực tế có thể dừng trước khi xét hết bốn phần tử.

#### C. Minh họa chi phí đọc đĩa bằng thanh thời gian

Giữ hai màu đang có trên `lec12-s05-08`, nhưng gắn chúng với các thao tác cụ thể.

Vẽ một thanh thời gian gồm bốn đoạn:

- Định vị danh sách thứ nhất, 4 ms.
- Truyền một khối, 0,1 ms.
- Định vị danh sách thứ hai, 4 ms.
- Truyền một khối, 0,1 ms.

Bên dưới là công thức hiện có:

\[
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}.
\]

Ghi rõ mô hình đang giả sử hai danh sách chưa có trong bộ nhớ, mỗi danh sách nằm trong một vùng liên tiếp, được đọc trọn trong một lượt và chưa tính chi phí lấy tài liệu kết quả.

Điều kiện đọc trọn một lượt cần được nói rõ. Nếu đọc xen kẽ nhiều đoạn của hai danh sách trên đĩa, số lần định vị có thể lớn hơn hai. Nếu dừng sớm và chỉ đọc khi cần, số khối thực sự truyền cũng có thể nhỏ hơn tổng số khối.

Kết luận nên được làm nổi:

> Trong 8,2 ms đọc hai danh sách, riêng thời gian định vị đã chiếm 8 ms, gần 98%.

Đây là kết luận có giá trị trực giác rất cao đối với một bài giảng về dữ liệu ngoài bộ nhớ. Sinh viên sẽ hiểu vì sao dù thuật toán chỉ cần hai lần so sánh, chi phí đọc dữ liệu vẫn có thể đáng kể.

---

## 4. Các chỉnh sửa ngắn nhưng có tác dụng lớn

### `lec12-s05-00` — Mở bằng câu hỏi sẽ được giải quyết ở trang 03

Có thể thay đoạn dẫn hiện tại bằng:

> Có 12 giảng viên nằm trong 4 khối dữ liệu. Muốn đếm số người thuộc khoa Máy tính hoặc Vật lý và có lương từ 80 000, ta có cần đọc cả 4 khối không?

Bên dưới vẽ bốn hình chữ nhật, mỗi hình chứa ba số hiệu bản ghi.

Chưa cần cho biết đáp án. Chỉ cần đặt bên dưới hình một câu dẫn:

> Ta sẽ tìm các số hiệu phù hợp trước, rồi mới quyết định cần đọc dữ liệu nào.

Câu này vừa nêu vấn đề vừa chuẩn bị ý tưởng chung cho bitmap và danh sách đảo.

### `lec12-s05-01` — Giải thích một bit bằng một bản ghi thật

Bổ sung ba bản ghi minh họa phía trên bitmap:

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

Nếu chưa giải thích khối dữ liệu thì bỏ các đường chia nhóm ba cột ở trang này, hoặc thêm nhãn “mỗi khối chứa ba bản ghi”.

### `lec12-s05-02` — Phát biểu đầy đủ ba truy vấn

Có thể dành một dòng phía trên bảng cho từng câu hỏi:

- **(a)** Ai thuộc Comp. Sci. hoặc Physics?
- **(b)** Trong số đó, bao nhiêu người có lương từ 80 000?
- **(c)** Sau khi xóa Einstein, còn bao nhiêu người không thuộc Comp. Sci.?

Trang 02 tập trung giải (a) và đặt câu hỏi (b). Trang 03 giải (b). Trang 04 giải (c).

Trong hàng OR, dùng nền xanh nhạt cho các vị trí 1, 7, 11 được lấy từ Comp. Sci., nền cam nhạt cho các vị trí 4, 6 được lấy từ Physics. Cuối hàng ghi “5 người”.

Nên giữ chú thích “lập sẵn” của hàng lương và bổ sung một dòng nhỏ giải thích rằng có thể tạo bitmap theo ngưỡng bằng cách OR các bitmap của những mức lương từ 80 000 trở lên.

### `lec12-s05-03` — Cho nhìn thấy ba bản ghi nằm trong hai khối

Thay hàng số khối bằng bốn hình chữ nhật chứa trực tiếp các số hiệu:

- Khối 1 chứa 1, 2, 3, tô xám.
- Khối 2 chứa **4**, 5, **6**, tô xanh.
- Khối 3 chứa 7, 8, 9, tô xám.
- Khối 4 chứa 10, **11**, 12, tô xanh.

Kẻ ba đường nối từ ba bit 1 xuống bản ghi tương ứng. Hai đường nối đầu cùng đi vào khối 2.

Bên dưới tách thành hai kết luận:

> **Cần đếm:** Có 3 bit 1. Đọc 0 khối của bảng gốc.
> **Cần lấy tên:** Ba bản ghi nằm trong 2 khối. Đọc khối 2 và 4.

Ghi thêm chú thích nhỏ rằng số khối trên chưa tính chi phí đọc chỉ mục.

Đây là hình nên xuất hiện lại từ trang mở đầu. Sinh viên sẽ nhận ra chính câu hỏi ban đầu vừa được giải quyết.

### `lec12-s05-04` — Nêu sự kiện xóa trước khi chạy phép NOT

Đổi tiêu đề thành:

> **Vì sao đảo bit lại đếm thừa một người?**

Mở đầu bằng câu:

> Sau truy vấn (b), Einstein ở vị trí 4 bị xóa. Bảng vẫn có 12 vị trí, trong đó 11 vị trí còn bản ghi.

Sau đó giữ nguyên bảng đang có và cho hiện theo trình tự:

1. Hàng Comp. Sci.
2. Hàng bù và kết quả 9.
3. Câu hỏi vị trí nào đang bị tính thừa.
4. Bitmap tồn tại và cột 4.
5. Kết quả cuối cùng 8.

Nên định nghĩa đầy đủ \(E\):

\[
E[j]=
\begin{cases}
1 & \text{nếu vị trí }j\text{ còn bản ghi},\\
0 & \text{nếu vị trí }j\text{ đã bị xóa hoặc để trống}.
\end{cases}
\]

Đồng thời thống nhất ký hiệu \(n_r\) ở `lec12-s05-01` và `lec12-s05-05`. Trong mô hình minh họa này, nên dùng một ký hiệu riêng cho số vị trí của bitmap nếu \(n_r\) ở các phần trước của bài giảng đã được quy ước là số bản ghi hiện có.

### `lec12-s05-07` — Bổ sung câu hỏi trước khi giới thiệu thuật toán

Giữ hình ba bước hiện tại. Chỉ cần thêm một câu ở đầu trang:

> Tài liệu nào chứa đồng thời `data` và `clean`?

Ngay dưới câu hỏi, đặt hai cách biểu diễn cạnh nhau:

\[
110\ \operatorname{AND}\ 101=100
\]

\[
[1,2]\cap[1,3]=[1].
\]

Cả hai cùng trỏ xuống dòng “Tài liệu 1”.

Sau đó mới giải thích thuật toán hai con trỏ. Sinh viên sẽ hiểu vì sao cần học phép giao danh sách ngay sau bitmap.

---

## 5. Đề xuất tổ chức lại toàn mạch

Tôi đề nghị giữ trình tự kiến thức hiện tại, vì thứ tự từ bitmap tới danh sách đảo rồi truy vấn nhiều từ khóa là hợp lý. Phần cần cải thiện là câu hỏi dẫn dắt và sự tái sử dụng ví dụ.

### Chặng 1. Có cần đọc cả bảng không?

**`lec12-s05-00` đến `lec12-s05-03`**

Đặt bài toán bốn khối dữ liệu, lập bitmap từ một số bản ghi cụ thể, kết hợp điều kiện và chỉ ra số khối tiết kiệm được.

Kết luận sinh viên cần tự nói được:

> Ba bản ghi khớp chỉ nằm trong hai khối. Nếu chỉ cần đếm, em có thể trả lời từ chỉ mục.

### Chặng 2. Máy tính xử lý các bit như thế nào?

**`lec12-s05-04`, `lec12-s05-05`**

Xử lý vị trí đã xóa, minh họa từ máy, đếm phép toán, sau đó đặt vấn đề dung lượng khi bitmap có rất ít bit 1.

Câu hỏi chuyển tiếp:

> Nếu có 10 000 vị trí nhưng chỉ có 10 bit 1, tại sao ta không lưu riêng số hiệu của 10 vị trí ấy?

### Chặng 3. Chỉ lưu những số hiệu phù hợp

**`lec12-s05-06` đến `lec12-s05-08`**

Chuyển kết quả bitmap sang danh sách, giải thích chỉ mục đảo, chạy thuật toán hai con trỏ, chứng minh tính đúng đắn bằng hình và tính chi phí đọc danh sách.

Kết luận sinh viên cần tự nói được:

> Vì hai danh sách đã tăng dần, khi hai số khác nhau em có thể bỏ số nhỏ hơn mà không làm mất kết quả.

### Chặng 4. Nếu chỉ cần khớp một phần các điều kiện thì sao?

**`lec12-s05-09`**

Mở rộng hai con trỏ thành nhiều con trỏ, đếm số danh sách cùng chứa định danh nhỏ nhất và thay đổi ngưỡng để nhận lại OR và AND.

### Trang tổng kết đề xuất

Sau `lec12-s05-09`, dùng một hình tổng hợp duy nhất.

Nửa trái là phép AND giữa hai bitmap của truy vấn (b). Nửa phải là phép giao giữa hai danh sách tương ứng. Hai phía cùng dẫn xuống một kết quả:

\[
\boxed{[4,6,11]}
\]

Dưới kết quả là bốn khối dữ liệu, chỉ khối 2 và 4 được làm nổi.

Ba câu kết luận:

- **Bitmap** xử lý đồng thời nhiều vị trí bằng phép toán trên từ máy.
- **Danh sách đảo** lưu các định danh khớp và cho phép trộn theo thứ tự.
- **Cả hai** giúp kết hợp điều kiện trước khi đọc bản ghi gốc.

Câu hỏi kiểm tra cuối mạch có thể là:

> Có một triệu tài liệu nhưng chỉ mười tài liệu chứa một từ khóa hiếm. Em sẽ biểu diễn tập kết quả bằng cách nào để tiết kiệm dung lượng? Nếu cần tìm tài liệu chứa đồng thời hai từ khóa hiếm, em sẽ kết hợp hai tập kết quả ra sao?

Câu hỏi này kiểm tra được cả khả năng lựa chọn biểu diễn, giải thích bằng số liệu và vận dụng thuật toán.

---

## 6. Kết luận và chấm điểm

**Bản hiện tại đủ tốt để sinh viên tự thực hiện AND, OR, NOT và phép giao hai danh sách trên các ví dụ nhỏ. Mạch chưa đạt mức sinh viên có thể tự xây dựng lại toàn bộ phương pháp và giải thích chi phí chỉ từ mặt trang.**

Các phép tính và kết quả ví dụ hiện có đều nhất quán với mô hình trình bày. Vấn đề chính nằm ở những bước suy luận mà sinh viên phải tự bổ sung, đặc biệt là cách xử lý từ máy, giả thiết của chi phí đọc đĩa và thuật toán truy vấn theo ngưỡng.

So với lần trước, tôi tăng nhẹ điểm hiểu trực quan thuật toán và trực quan hóa nhờ các chi tiết làm nổi cột, bố trí nhãn và chú thích con trỏ. Các tiêu chí còn lại chưa có đủ thay đổi thực chất để tăng điểm.

Ba việc có khả năng nâng chất lượng toàn mạch nhiều nhất là hoàn thiện thuật toán ở `lec12-s05-09`, dùng cùng kết quả \([4,6,11]\) xuyên qua hai cách biểu diễn ở `lec12-s05-03` đến `lec12-s05-07`, và bổ sung hình giải thích chi phí ở `lec12-s05-05`, `lec12-s05-08`.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

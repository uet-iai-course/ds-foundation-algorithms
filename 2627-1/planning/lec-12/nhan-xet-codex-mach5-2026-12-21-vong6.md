# Nhận xét của Codex: mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach5-2026-12-21-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Báo cáo dựa trên 10 ảnh chụp được cung cấp, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web nên lấy ảnh chụp làm căn cứ đánh giá. Tệp `mach.md` không có dấu `⟨bấm k⟩`, vì vậy những trình tự xuất hiện theo lượt bấm dưới đây là đề xuất.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi muốn tìm những bản ghi thỏa mãn nhiều điều kiện, em có thể xác định trước những số hiệu phù hợp để tránh phải đọc những khối dữ liệu không cần thiết. Phần này giới thiệu hai cách biểu diễn tập số hiệu bằng bitmap và danh sách đảo, cách kết hợp các điều kiện trên từng biểu diễn và chi phí thực hiện. Cuối cùng, bài toán được mở rộng từ tìm tài liệu chứa đồng thời hai từ khóa sang tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước.

### 1.2. Các phương pháp và thuật toán

#### A. Lập chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng.** Với mỗi giá trị của một thuộc tính, tạo một hàng bit đánh dấu những bản ghi mang giá trị ấy.

Em thực hiện như sau.

1. Đánh số các bản ghi liên tiếp.
2. Chọn một thuộc tính và một giá trị cần tìm, chẳng hạn khoa Finance.
3. Tạo một hàng có một vị trí cho mỗi số hiệu bản ghi.
4. Ghi 1 ở những vị trí còn bản ghi và thuộc khoa Finance, ghi 0 ở các vị trí khác.
5. Làm tương tự cho các giá trị còn lại của thuộc tính.

Nhìn vào hàng Finance, em biết bản ghi 2 và 9 thuộc khoa này. Khi cần tìm người thuộc Finance, em có thể tra hàng bit ấy.

Đây là phương pháp đầu tiên của phần. Nó biến việc kiểm tra một điều kiện trên nhiều bản ghi thành việc xem một hàng bit.

Em hiểu quy tắc lập bitmap từ định nghĩa. Tuy nhiên, cách đối chiếu các giá trị trong bảng giảng viên gốc với từng bit được tạo ra **không rút ra được từ trang chiếu** (`lec12-s05-01`). Em chỉ được xem các bitmap đã lập xong.

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01`, `lec12-s05-02`, `lec12-s05-03`

**Ý tưởng.** Các bitmap có cùng thứ tự bản ghi nên em có thể kết hợp điều kiện bằng cách xét các bit cùng cột.

Với truy vấn đầu tiên, em cần tìm người vừa thuộc Finance vừa có lương đúng 80 000.

1. Hàng Finance đánh dấu bản ghi 2 và 9.
2. Hàng lương đúng 80 000 đánh dấu bản ghi 9 và 12.
3. Em giữ những cột mà cả hai hàng đều có bit 1.
4. Chỉ còn cột 9, ứng với Singh.

Với truy vấn tiếp theo, em cần kết hợp cả OR và AND.

1. Comp. Sci. có các bản ghi 1, 7 và 11.
2. Physics có các bản ghi 4 và 6.
3. Em giữ những vị trí được ít nhất một trong hai khoa đánh dấu, được năm bản ghi.
4. Em đối chiếu năm vị trí ấy với hàng lương từ 80 000.
5. Còn lại các bản ghi 4, 6 và 11.

Nếu chỉ cần biết số người, em đếm ba bit 1. Nếu cần lấy tên, em thấy bản ghi 4 và 6 cùng nằm trong khối 2, còn bản ghi 11 nằm trong khối 4. Em chỉ cần đọc hai khối đó của bảng giảng viên.

So với bước lập bitmap, bây giờ em biết cách trả lời truy vấn gồm nhiều điều kiện và dùng kết quả để quyết định cần đọc dữ liệu nào.

Cách tạo hàng lương từ 80 000 từ những bitmap ứng với từng mức lương **không rút ra được từ trang chiếu** (`lec12-s05-02`). Em chỉ biết hàng này đã được lập sẵn.

#### C. Phủ định bằng NOT và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng.** Muốn tìm những người không thuộc một khoa, em đảo hàng bit của khoa đó rồi loại những vị trí không còn bản ghi.

1. Sau truy vấn trước, bản ghi 4 bị xóa.
2. Em lấy hàng đánh dấu những người thuộc Comp. Sci.
3. Đổi tất cả bit 0 thành 1 và bit 1 thành 0.
4. Em đếm được chín vị trí mang bit 1.
5. Em đối chiếu với hàng đánh dấu sự tồn tại của bản ghi.
6. Vị trí 4 đã bị xóa nên bị loại, còn tám người.

Em hiểu vì sao đảo bit có thể đếm thừa. Một vị trí không chứa người thuộc Comp. Sci. cũng có thể là một vị trí chẳng còn người nào.

So với AND và OR ở các trang trước, phép phủ định cần thêm thông tin về sự tồn tại của bản ghi.

**Đây là một trong những ví dụ em có thể tự giải thích tốt nhất**, vì nhìn dọc cột 4 là thấy ngay nguyên nhân dẫn đến sự khác biệt giữa 9 và 8.

#### D. Thực hiện phép toán bitmap theo từ máy — `lec12-s05-04`, `lec12-s05-05`

**Ý tưởng.** Máy tính xử lý đồng thời nhiều vị trí bitmap bằng một phép toán trên từ máy.

1. Chia mỗi hàng bitmap thành những nhóm vừa với một từ máy.
2. Lấy hai nhóm tương ứng của hai bitmap.
3. Thực hiện AND hoặc OR trên cả nhóm.
4. Nếu cần phủ định, đảo cả nhóm rồi kết hợp với nhóm tương ứng của bitmap tồn tại.
5. Tiếp tục đến hết các nhóm.

Trước đây em xét từng cột bằng mắt. Bây giờ em hiểu máy tính có thể xử lý nhiều cột cùng lúc, nên số phép toán có thể nhỏ hơn nhiều so với số vị trí.

Em thấy ví dụ 12 vị trí được đặt trong một từ máy 32 bit và hàng bitmap tồn tại có thêm 20 bit 0. Em có thể suy ra các bit 0 này sẽ loại những vị trí dư khi thực hiện AND.

Tuy nhiên, **cách bố trí hai bitmap đầu vào và kết quả trong một từ máy, cũng như sự khác nhau giữa ranh giới khối dữ liệu và ranh giới từ máy, không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-05`).

#### E. Lưu danh sách định danh và lập chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng.** Với mỗi từ, chỉ lưu số hiệu những tài liệu chứa từ ấy, theo thứ tự tăng dần.

1. Chọn một từ, chẳng hạn `data`.
2. Xem những tài liệu nào chứa từ đó.
3. Ghi số hiệu các tài liệu ấy theo thứ tự tăng nghiêm ngặt.
4. Làm tương tự với các từ còn lại.
5. Khi tìm kiếm, tra danh sách ứng với từ cần tìm.

Trong ví dụ, `data` có trong tài liệu 1 và 2, `clean` có trong tài liệu 1 và 3, còn `base` có trong tài liệu 2 và 3.

Em nhận ra bitmap và danh sách có thể biểu diễn cùng một tập tài liệu. Bitmap của `data` dành ba vị trí cho ba tài liệu. Danh sách của `data` chỉ ghi hai số hiệu khớp.

Từ phép tính dung lượng ở trang trước, em hiểu rằng khi rất ít tài liệu chứa một từ khóa, lưu riêng các số hiệu có thể tiết kiệm dung lượng.

Em tự chuyển được ba bit kết quả của truy vấn giảng viên thành danh sách 4, 6, 11. Tuy nhiên, cách giải lại toàn bộ truy vấn giảng viên bằng danh sách và từ đó quyết định đọc những khối nào **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`).

#### F. Giao hai danh sách đảo bằng hai con trỏ — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng.** Vì hai danh sách đều tăng dần, em có thể tìm các số chung bằng cách cho hai con trỏ tiến về phía trước.

1. Đặt một con trỏ ở đầu mỗi danh sách.
2. So sánh hai số đang được chỉ.
3. Nếu bằng nhau, ghi số đó vào kết quả và tiến cả hai con trỏ.
4. Nếu khác nhau, tiến con trỏ đang chỉ vào số nhỏ hơn.
5. Khi một danh sách hết, dừng.

Trong ví dụ tìm tài liệu chứa đồng thời `data` và `clean`:

- Lần đầu, hai bên đều là 1. Em lấy 1 và tiến cả hai con trỏ.
- Lần tiếp theo, em gặp 2 và 3. Em bỏ 2 vì danh sách bên kia đã đến 3 và chỉ có thể tăng tiếp.
- Danh sách thứ nhất hết. Em dừng và trả về tài liệu 1.

Việc bỏ số nhỏ hơn là an toàn vì số đó không thể xuất hiện trong phần còn lại của danh sách kia.

So với AND trên bitmap, em đang so sánh trực tiếp những số hiệu được chọn. Hai cách cho cùng kết quả.

**Đây là thuật toán em có thể tự chạy lại và giải thích rõ nhất từ hình trên trang.** Em nhìn được cả trạng thái trước khi so sánh, quyết định tiếp theo và kết quả đã tích lũy.

#### G. Tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước — `lec12-s05-09`

**Ý tưởng.** Đếm xem mỗi tài liệu xuất hiện trong bao nhiêu danh sách từ khóa, rồi giữ những tài liệu đạt ngưỡng yêu cầu.

Em có thể quay lại ba tài liệu ở `lec12-s05-06` và tính bằng tay.

1. Tài liệu 1 chứa `data` và `clean`, được hai từ.
2. Tài liệu 2 chứa `data` và `base`, được hai từ.
3. Tài liệu 3 chứa `clean` và `base`, cũng được hai từ.
4. Nếu yêu cầu ít nhất hai từ, em lấy cả ba tài liệu.
5. Nếu yêu cầu đủ ba từ, em không lấy tài liệu nào.

Nếu chỉ cần một từ thì đây là OR. Nếu cần tất cả các từ thì đây là AND.

So với phép giao hai danh sách, bây giờ em được phép chấp nhận những tài liệu chỉ khớp một phần các điều kiện.

Em hiểu cách kiểm tra một tài liệu có đạt ngưỡng hay không. Nhưng khi được đưa cho nhiều danh sách dài, em chưa biết cách tìm ra những tài liệu đạt ngưỡng một cách có hệ thống.

- Em đặt các con trỏ ở đâu?
- Em chọn số hiệu nào để xét trước?
- Em đếm số danh sách chứa số hiệu ấy bằng cách nào?
- Nếu tài liệu không đủ điều kiện thì em tiến những con trỏ nào?
- Khi một danh sách đã hết, em có được dừng giống phép giao vừa học không?

**Cách chạy thuật toán trên nhiều danh sách và lý do thuật toán ấy đúng không rút ra được từ trang chiếu** (`lec12-s05-09`).

### 1.3. Các công thức chính

#### A. Định nghĩa bitmap — `lec12-s05-01`

\[
B_a[j]=1
\quad\Longleftrightarrow\quad
\text{bản ghi }j\text{ tồn tại và có }A=a.
\]

Em hiểu các thành phần như sau.

- \(A\) là thuộc tính đang xét, chẳng hạn khoa.
- \(a\) là một giá trị của thuộc tính ấy, chẳng hạn Finance.
- \(j\) là số hiệu vị trí cần kiểm tra.
- \(n_r\) xác định phạm vi các vị trí được đánh số.
- \(B_a[j]\) cho biết vị trí đó có bản ghi thỏa điều kiện hay không.

Trong ví dụ,

\[
B_{\mathrm{Finance}}[9]=1,\qquad
B_{80\,000}[9]=1.
\]

Em đọc được rằng Singh vừa thuộc Finance vừa có lương đúng 80 000. Hai bit cùng bằng 1 giải thích vì sao bản ghi 9 được chọn.

Tập hợp các bitmap ứng với các giá trị của thuộc tính tạo thành chỉ mục bitmap.

#### B. Kết hợp bitmap, đếm kết quả và xử lý vị trí đã xóa — `lec12-s05-02`, `lec12-s05-03`, `lec12-s05-04`

Em hiểu cột \(\Sigma\) là tổng số bit 1 trên hàng đang xét.

- OR hai khoa cho năm người.
- AND kết quả đó với điều kiện lương cho ba người.
- Đảo hàng Comp. Sci. cho chín vị trí.
- Lọc tiếp bằng bitmap tồn tại cho tám người.

Với \(E[4]=0\), em biết vị trí 4 không còn bản ghi.

Phép phủ định được thực hiện theo quy tắc

\[
(\neg B_a)\mathbin{\mathrm{AND}}E.
\]

Phần đầu đảo trạng thái của mỗi bit. Phần sau chỉ giữ những vị trí còn tồn tại. Em dùng kết quả để đếm số người hoặc xác định những bản ghi cần lấy.

Sau khi xóa bản ghi 4, em thấy vẫn còn 12 cột và chỉ còn 11 bản ghi. Ví dụ ở `lec12-s05-05` tiếp tục sử dụng 12 làm độ dài bitmap. Tuy nhiên, quy ước tổng quát về việc \(n_r\) biểu thị số vị trí hay số bản ghi hiện còn **không rút ra được từ trang chiếu** (`lec12-s05-01`, `lec12-s05-04`, `lec12-s05-05`).

#### C. Số phép toán trên bitmap — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em lấy số vị trí cần xử lý chia cho số bit trong một từ máy. Em làm tròn lên vì nhóm cuối chưa đầy vẫn cần được xử lý.

Với từ máy 32 bit:

- 12 vị trí cần một từ máy.
- 10 000 vị trí có 312 từ đầy và dư 16 vị trí, nên cần 313 từ máy.

Mỗi phép AND hoặc OR giữa hai bitmap cần một phép toán cho mỗi từ.

\[
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Hệ số 2 xuất hiện vì phép phủ định gồm hai thao tác trên mỗi từ, một lần đảo bit và một lần AND với bitmap tồn tại.

Vì vậy, với 10 000 vị trí, em cần 626 phép toán theo mô hình trên trang.

Em dùng các công thức này để ước lượng lượng công việc tính toán trên bitmap.

#### D. Dung lượng bitmap và danh sách — `lec12-s05-05`

\[
64m<n_r
\]

- \(m\) là số bản ghi khớp.
- 64 là số bit dùng để lưu một định danh.
- \(64m\) là tổng số bit của danh sách định danh.
- \(n_r\) là số bit của bitmap theo cách tính mỗi vị trí một bit.

Em dùng bất đẳng thức này để chọn cách biểu diễn gọn hơn.

Với 10 000 vị trí:

- 156 định danh cần 9 984 bit, vẫn ít hơn bitmap.
- 157 định danh cần 10 048 bit, đã nhiều hơn bitmap.

Do đó, danh sách gọn hơn khi có tối đa 156 bản ghi khớp.

Hai trường hợp còn lại giúp em thấy sự khác biệt rõ hơn. Mười định danh chỉ cần 640 bit, còn một nghìn định danh cần 64 000 bit.

Phép so sánh có tính phần đệm, chi phí quản lý cấu trúc hay khả năng nén dữ liệu hay không **không rút ra được từ trang chiếu** (`lec12-s05-05`).

Em cũng chưa thể dùng bất đẳng thức dung lượng này để kết luận cách nào tìm kiếm nhanh hơn.

#### E. Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\[
\begin{aligned}
L(\mathrm{data})&=[1,2],\\
B_{\mathrm{data}}&=110,\\
L(\mathrm{clean})&=[1,3],\\
L(\mathrm{base})&=[2,3].
\end{aligned}
\]

\(L(x)\) là danh sách số hiệu các tài liệu chứa từ \(x\).

Hai dòng đầu biểu diễn cùng một thông tin. Tài liệu 1 và 2 chứa `data`, còn tài liệu 3 không chứa từ này.

Khi tìm tài liệu chứa cả `data` và `clean`, em có hai cách tính.

\[
110\ \mathrm{AND}\ 101=100,
\qquad
[1,2]\cap[1,3]=[1].
\]

Ở cách thứ nhất, em kết hợp các bit cùng vị trí. Ở cách thứ hai, em tìm số hiệu xuất hiện trong cả hai danh sách.

Cả hai kết quả đều chỉ tài liệu 1. Em có thể dùng phép tính bitmap để kiểm tra kết quả của thuật toán hai con trỏ.

#### F. Bất biến và số lần so sánh — `lec12-s05-08`

Em hiểu bất biến có nghĩa là những số đã đi qua đều nhỏ hơn những số đang được chỉ và các số chung đã đi qua đều đã được ghi vào kết quả.

Trang cho cận trên

\[
\leq |L_1|+|L_2|.
\]

Nhờ dòng chữ phía trên, em hiểu đại lượng bên trái là số lần so sánh. Hai đại lượng bên phải là số phần tử của từng danh sách.

Nhìn lại hình ở `lec12-s05-07`, em suy ra mỗi lần so sánh làm ít nhất một con trỏ tiến lên và các con trỏ không quay lại phần tử đã đi qua.

Trong ví dụ, mỗi danh sách có hai phần tử và thuật toán thực hiện hai lần so sánh.

\[
2\leq 2+2.
\]

Em dùng cận trên này để ước lượng lượng công việc khi xử lý những danh sách dài hơn.

Cách phát biểu bất biến tại thời điểm một danh sách đã hết và cách chứng minh từng bước rằng bất biến luôn được duy trì **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### G. Chi phí đọc hai danh sách — `lec12-s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu công thức gồm hai phần.

- \(t_S\) là thời gian cho một lần định vị.
- Hệ số 2 ứng với hai danh sách, mỗi danh sách cần một lần định vị theo mô hình đang xét.
- \(b_1,b_2\) là số khối của từng danh sách.
- \(t_T\) là thời gian truyền một khối.
- Tổng số khối nhân với thời gian truyền một khối cho biết tổng thời gian truyền dữ liệu.

Trong ví dụ, mỗi danh sách chiếm một khối.

\[
2\cdot4+2\cdot0{,}1=8{,}2\ \mathrm{ms}.
\]

Em suy ra mỗi lần định vị mất 4 ms và mỗi khối được truyền trong 0,1 ms. Em dùng kết quả 8,2 ms để ước lượng thời gian đọc hai danh sách.

Trang cho biết các khối của mỗi danh sách nằm liền nhau. Tuy nhiên, cách tổ chức việc đọc để chỉ cần hai lần định vị, việc có đọc hết danh sách khi thuật toán dừng sớm hay không và phạm vi chi phí được tính **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### H. Truy vấn theo ngưỡng — `lec12-s05-09`

\[
\underbrace{\left|\{i:u\in L(x_i)\}\right|}_{c(u)}
\geq k
\]

Em hiểu các thành phần như sau.

- \(q\) là số từ khóa được hỏi.
- \(x_i\) là từ khóa thứ \(i\).
- \(L(x_i)\) là danh sách tài liệu chứa từ khóa đó.
- \(u\) là số hiệu tài liệu đang xét.
- Tập hợp trong dấu ngoặc chứa những chỉ số từ khóa mà tài liệu ấy thỏa mãn.
- Hai dấu gạch đứng yêu cầu đếm số phần tử của tập hợp.
- \(c(u)\) là số từ khóa khớp với tài liệu.
- \(k\) là số từ khóa tối thiểu để tài liệu được chọn.

Em dùng kết quả đếm để quyết định giữ hay loại tài liệu.

\[
c(1)=c(2)=c(3)=2.
\]

Nếu dùng ba từ khóa ở `lec12-s05-06`, em kiểm tra được rằng mỗi tài liệu chứa đúng hai từ.

- \(k=1\) tương ứng với OR.
- \(k=2\) chọn cả ba tài liệu.
- \(k=3\) tương ứng với AND và cho tập rỗng.

Em hiểu công thức và kiểm tra được ví dụ số. Cách tính các số đếm ấy trong quá trình duyệt nhiều danh sách vẫn **không rút ra được từ trang chiếu** (`lec12-s05-09`).

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

### 2.1. Nhận định chung

**Đối chiếu với `nhan-xet-truoc.md`, tôi chưa xác định được một thay đổi nội dung hoặc hình minh họa đáng kể nào thực hiện thêm các đề xuất của vòng nhận xét gần nhất.**

Có hai chi tiết dễ bị ghi nhận nhầm là cải thiện mới.

- `lec12-s05-04` đã đưa thông báo xóa bản ghi 4 lên trước bảng.
- `lec12-s05-09` đã bổ sung công thức \(c(u)\) và ví dụ với hai ngưỡng.

Cả hai chi tiết đều đã được ghi nhận trong chính `nhan-xet-truoc.md`. Đây là những điểm mạnh được duy trì qua vòng này.

Có thể bản trình chiếu đã có thay đổi về hiệu ứng, mã nguồn hoặc các chi tiết trình bày nhỏ mà tài liệu đối chiếu không phản ánh. Tuy nhiên, xét theo khả năng tự học từ mặt trang, các khoảng trống quan trọng được nêu ở vòng trước vẫn còn.

### 2.2. Đối chiếu từng trang

#### `lec12-s05-00` — Đặt bài toán dẫn dắt

**Mức thực hiện: Một phần, chưa thấy tiến triển mới.**

Câu mở đầu đã nêu được hai ví dụ và mục tiêu kết hợp điều kiện trước khi đọc khối dữ liệu. Đây là một câu tổng kết đúng với nội dung toàn phần.

Đề xuất mở đầu bằng bài toán 12 giảng viên nằm trong bốn khối chưa được thực hiện.

Sinh viên được thông báo trước lợi ích của chỉ mục nhưng chưa có tình huống cụ thể để tự nhận thấy nhu cầu sử dụng nó. Phải đến `lec12-s05-03`, lợi ích ấy mới trở nên rõ ràng.

#### `lec12-s05-01` — Từ bản ghi gốc đến bitmap

**Mức thực hiện: Một phần.**

Cột 9, nhãn Singh, hai tập số hiệu trong nhãn hàng và công thức dưới bảng phối hợp tốt. Sinh viên dễ dàng kiểm tra kết quả AND.

Những đề xuất còn thiếu:

- Bảng dữ liệu gốc thu nhỏ.
- Đường nối từ giá trị thuộc tính đến bit tương ứng.
- Ví dụ thay trực tiếp \(A,a,j\) bằng khoa, Finance và số hiệu 9.
- Chú thích cho các đường dọc chia nhóm ba vị trí.

Trang hiện giúp sinh viên sử dụng bitmap đã lập tốt hơn khả năng tự mình lập bitmap từ dữ liệu.

#### `lec12-s05-02` — Phát biểu ba truy vấn

**Mức thực hiện: Một phần.**

Việc đặt câu hỏi (b) trước lời giải ở trang tiếp theo vẫn rất hợp lý. Chú thích “lập sẵn” giúp phân biệt điều kiện lương bằng 80 000 và lương từ 80 000.

Tuy nhiên, tiêu đề hứa hẹn ba truy vấn trong khi sinh viên phải tự suy ra câu hỏi (a) từ tên hàng và đợi đến `lec12-s05-04` mới gặp ký hiệu (c).

Chưa có phần làm nổi nguồn đóng góp các bit của phép OR, giải thích cách tạo bitmap ngưỡng lương hoặc minh họa trường hợp cả hai bit đầu vào cùng bằng 1.

#### `lec12-s05-03` — Nối kết quả với các khối dữ liệu

**Mức thực hiện: Khá tốt về nội dung, một phần về trực quan hóa.**

Ba bit kết quả được làm nổi chính xác. Hàng khối căn thẳng với từng nhóm ba bản ghi. Sinh viên có thể tự kiểm tra kết luận chỉ cần đọc khối 2 và 4.

Đây là trang thể hiện rõ nhất ý nghĩa của chỉ mục đối với bài toán dữ liệu ngoài bộ nhớ.

Đề xuất vẽ bốn khối dữ liệu và nối các bit kết quả tới từng bản ghi vẫn chưa được thực hiện. Trang cũng chưa ghi rõ số khối được đếm là số khối của bảng gốc và chưa tính chi phí đọc chỉ mục.

#### `lec12-s05-04` — Phủ định và bitmap tồn tại

**Mức thực hiện: Tốt đối với ví dụ, một phần đối với đề xuất hoàn thiện.**

Thứ tự định nghĩa, thông báo xóa, thuật toán và bảng minh họa rất tự nhiên. Cột 4 cùng hai số đếm 9 và 8 là một minh họa có sức giải thích tốt.

Các đề xuất của vòng gần nhất vẫn còn thiếu:

- Phát biểu câu hỏi thực tế của truy vấn (c).
- Định nghĩa đầy đủ hai trạng thái của \(E\).
- Làm rõ 12 vị trí và 11 bản ghi còn tồn tại.
- Biến sự khác biệt giữa 9 và 8 thành một câu hỏi để sinh viên tự phát hiện lỗi khi chỉ đảo bit.

#### `lec12-s05-05` — Chi phí tính toán và dung lượng

**Mức thực hiện: Chưa đạt đề xuất trọng tâm.**

Các kết quả 313, 626, 156 và 157 đều đúng theo mô hình đang xét. Bố cục hai cột phân biệt được nhóm phép tính về thời gian và nhóm phép tính về dung lượng.

Dãy \(E\) với 20 bit 0 ở cuối cung cấp một manh mối hữu ích về phần đệm. Tuy nhiên, cách biểu diễn bằng công thức vẫn chưa cho thấy một phép toán đồng thời xử lý nhiều bit như thế nào.

Những nội dung chưa được thực hiện gồm:

- Hình từ máy 32 bit.
- Hình minh họa AND đồng thời trên nhiều vị trí.
- Hình từ máy cuối chỉ đầy một phần.
- Thanh so sánh dung lượng bitmap và danh sách.
- Giả thiết của mô hình so sánh dung lượng.
- Câu hỏi chuyển tiếp sang chỉ mục đảo.

Đây vẫn là trang có mật độ công thức cao nhất và cần nhiều lời giảng bổ sung nhất.

#### `lec12-s05-06` — Giải thích chỉ mục đảo

**Mức thực hiện: Khá tốt trong ví dụ tài liệu, một phần về liên kết toàn mạch.**

Hai lần xuất hiện của `data`, danh sách \([1,2]\) và hai bit 1 tương ứng được đóng khung rõ ràng.

Sinh viên có thể nhận ra hai cách biểu diễn cùng một tập tài liệu.

Các đề xuất chưa được thực hiện gồm chuyển kết quả \([4,6,11]\) của ví dụ giảng viên sang danh sách, minh họa hai chiều tra cứu và giải thích trường hợp một từ xuất hiện nhiều lần trong cùng tài liệu.

#### `lec12-s05-07` — Thuật toán hai con trỏ

**Mức thực hiện: Tốt đối với ví dụ cơ bản, một phần đối với khả năng vận dụng.**

Hình ba trạng thái tiếp tục là điểm mạnh nhất của mạch.

Mỗi khung cho thấy được bốn thông tin quan trọng.

- Con trỏ đang ở đâu.
- Hai số nào đang được so sánh.
- Vì sao chọn thao tác tiếp theo.
- Kết quả đã thu được là gì.

Điều kiện dừng đã xuất hiện trong khung thứ ba nhưng chưa nằm trong danh sách quy tắc phía trên. Ví dụ hiện tại chưa có tình huống chỉ tiến con trỏ thứ hai.

Đề xuất giải lại truy vấn giảng viên bằng hai danh sách vẫn chưa được thực hiện.

#### `lec12-s05-08` — Bất biến và chi phí của phép trộn

**Mức thực hiện: Một phần, chưa giải quyết được vấn đề trọng tâm.**

Hai màu và dấu ngoặc phân biệt chi phí định vị với chi phí truyền dữ liệu vẫn hữu ích. Ví dụ 8,2 ms dễ kiểm tra về số học.

Các đề xuất chính còn thiếu:

- Giữ lại trạng thái con trỏ để giải thích bất biến.
- Nối chuyển động con trỏ với cận trên số lần so sánh.
- Viết đủ vế trái của hai bất đẳng thức.
- Minh họa quá trình định vị và truyền khối.
- Nêu điều kiện áp dụng công thức chi phí đọc đĩa.

Trang này vẫn tạo ra một bước nhảy khá lớn từ hình thuật toán dễ hiểu ở `lec12-s05-07` sang hai lập luận về tính đúng đắn và chi phí.

#### `lec12-s05-09` — Truy vấn theo ngưỡng

**Mức thực hiện: Tốt đối với định nghĩa toán học, chưa đạt đối với thuật toán.**

Dấu ngoặc dưới gắn \(c(u)\) trực tiếp với đại lượng được đếm. Ví dụ ngưỡng 2 và 3 cho phép sinh viên kiểm tra ý nghĩa của công thức.

Tuy nhiên, đề xuất quan trọng nhất ở vòng trước là mở rộng thuật toán hai con trỏ thành thuật toán nhiều con trỏ. Phần này vẫn chưa xuất hiện.

Cả ba tài liệu đều có số đếm bằng 2. Vì vậy, ngưỡng 1 và ngưỡng 2 cho cùng tập kết quả. Sinh viên vẫn chưa được thấy một tài liệu được OR chấp nhận nhưng bị ngưỡng 2 loại.

### 2.3. Mức thực hiện bốn ưu tiên lớn của vòng trước

1. **Thuật toán truy vấn theo ngưỡng — `lec12-s05-09`.** Đã có tiêu chuẩn lựa chọn từ vòng trước. Chưa có quá trình duyệt, điều kiện dừng và giải thích tính đúng đắn.

2. **Một truy vấn xuyên suốt — `lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`.** Hai ví dụ riêng đều có tính liên tục. Chưa giải một truy vấn giảng viên trọn vẹn bằng cả hai cách biểu diễn.

3. **Trực quan hóa từ máy và dung lượng — `lec12-s05-05`.** Chưa thực hiện phần hình minh họa được đề xuất.

4. **Xây dựng chứng minh và chi phí từ hình thuật toán — `lec12-s05-07`, `lec12-s05-08`.** Chưa thực hiện phần nối hình với lập luận.

---

## 3. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Giúp sinh viên tự chạy được truy vấn theo ngưỡng

**Trang `lec12-s05-09`.**

Đây là phần có khoảng cách lớn nhất giữa việc hiểu công thức và khả năng thực hiện thuật toán.

Một sinh viên đọc trang hiện tại có thể tính \(c(2)\) nếu được hỏi riêng về tài liệu 2. Khi được đưa cho ba danh sách chứa hàng triệu số hiệu, sinh viên chưa biết bắt đầu từ đâu.

#### 3.1. Dùng lại hình hai con trỏ, bổ sung con trỏ thứ ba

Đặt câu hỏi ngay đầu trang.

> Tài liệu nào chứa ít nhất hai trong ba từ `data`, `clean`, `base`?

Vẽ lại ba danh sách từ `lec12-s05-06`.

\[
\begin{aligned}
L(\mathrm{data})&=[1,2],\\
L(\mathrm{clean})&=[1,3],\\
L(\mathrm{base})&=[2,3].
\end{aligned}
\]

Mỗi danh sách có một con trỏ, sử dụng đúng quy ước hình ở `lec12-s05-07`. Bên phải đặt ô đếm số con trỏ cùng chỉ vào số hiệu nhỏ nhất. Bên dưới là hàng kết quả tích lũy.

**Khung 1 — Xét tài liệu 1.**

Ba đầu danh sách đang là **1, 1, 2**.

- Đóng khung đậm hai số 1.
- Có hai danh sách cùng chứa 1.
- Lấy tài liệu 1.
- Tiến hai con trỏ đầu.
- Kết quả hiện tại là \([1]\).

**Khung 2 — Xét tài liệu 2.**

Ba đầu danh sách đang là **2, 3, 2**.

- Đóng khung đậm hai số 2.
- Có hai danh sách cùng chứa 2.
- Lấy tài liệu 2.
- Tiến con trỏ thứ nhất và thứ ba.
- Kết quả hiện tại là \([1,2]\).

**Khung 3 — Một danh sách đã hết.**

Ba đầu danh sách đang là **hết, 3, 3**.

Đây là thời điểm nên dừng hình và đặt câu hỏi.

> Danh sách `data` đã hết. Có được phép dừng giống như phép giao hai danh sách vừa học không?

Câu trả lời là **chưa được dừng**. Vẫn còn hai danh sách và đề bài chỉ yêu cầu hai từ khóa.

Lấy tài liệu 3 và kết thúc với kết quả \([1,2,3]\).

Đây là một tình huống sư phạm đặc biệt tốt vì chính bộ dữ liệu hiện tại đã cho thấy giới hạn của quy tắc dừng mà sinh viên vừa học ở `lec12-s05-07`.

#### 3.2. Rút ra thuật toán tổng quát từ hình

Sau khi chạy ví dụ, trình bày sáu bước ngắn.

1. Đặt một con trỏ ở đầu mỗi danh sách.
2. Chọn số hiệu nhỏ nhất trong các đầu danh sách chưa hết.
3. Đếm số con trỏ đang cùng chỉ vào số hiệu ấy.
4. Nếu số đếm đạt ngưỡng, đưa số hiệu vào kết quả.
5. Tiến tất cả con trỏ đang chỉ vào số hiệu vừa xét.
6. Lặp lại cho đến khi số danh sách chưa hết nhỏ hơn ngưỡng yêu cầu.

Với \(1\leq k\leq q\), quy tắc dừng này bao quát hai trường hợp quen thuộc.

- Khi cần đủ mọi từ khóa, chỉ cần một danh sách hết là có thể dừng.
- Khi chỉ cần một từ khóa, phải tiếp tục đến khi mọi danh sách đều hết.

**Vì sao đúng?**

Những danh sách đang chỉ vào số lớn hơn không thể chứa số nhỏ nhất trong phần còn lại. Mỗi danh sách lại chứa một số hiệu nhiều nhất một lần. Vì vậy, số con trỏ cùng chỉ vào số nhỏ nhất chính là số từ khóa khớp với tài liệu đang xét.

Lúc này công thức \(c(u)\) đã có một thao tác cụ thể tương ứng trên hình.

#### 3.3. Thêm một trường hợp bị loại với thay đổi dữ liệu tối thiểu

Có thể giữ nguyên ba tài liệu và đưa ra một bài tập biến thể sau ví dụ chính.

> Giả sử tài liệu 2 chỉ còn từ `base`. Kết quả thay đổi thế nào?

Khi đó,

\[
\begin{aligned}
L(\mathrm{data})&=[1],\\
L(\mathrm{clean})&=[1,3],\\
L(\mathrm{base})&=[2,3].
\end{aligned}
\]

Với \(k=2\), thuật toán đi qua ba trạng thái.

- **1, 1, 2** — lấy 1.
- **Hết, 3, 2** — bỏ 2 vì chỉ có một danh sách chứa 2. Vẫn phải tiến con trỏ ở 2.
- **Hết, 3, 3** — lấy 3.

Kết quả là \([1,3]\).

Biến thể này đồng thời minh họa được ba điều.

- Một tài liệu có thể bị loại dù xuất hiện trong chỉ mục.
- Con trỏ vẫn phải tiến khi ứng viên bị loại.
- Một danh sách đã hết nhưng thuật toán vẫn có thể tìm thêm kết quả.

Với cùng bộ dữ liệu biến thể, ba ngưỡng cũng cho ba kết quả khác nhau.

\[
\begin{aligned}
k=1&\longrightarrow [1,2,3],\\
k=2&\longrightarrow [1,3],\\
k=3&\longrightarrow \varnothing.
\end{aligned}
\]

Nếu muốn giữ nguyên 10 trang, có thể dùng biến thể này làm câu hỏi cuối trang hoặc một lượt bấm bổ sung.

---

### Ưu tiên 2 — Dùng cùng một truy vấn để nối hai loại chỉ mục với bài toán đọc dữ liệu

**Các trang `lec12-s05-00`, `lec12-s05-03`, `lec12-s05-05`, `lec12-s05-06`, `lec12-s05-07`.**

Hiện nay có hai câu chuyện tương đối độc lập. Câu chuyện thứ nhất kết thúc với ba giảng viên và hai khối dữ liệu. Câu chuyện thứ hai bắt đầu với ba tài liệu và kết thúc bằng truy vấn ngưỡng.

Sinh viên cần nhìn thấy vì sao hai câu chuyện thuộc cùng một phần của bài giảng.

#### 3.4. Mở đầu bằng nhu cầu đọc dữ liệu — `lec12-s05-00`

Có thể thay đoạn mô tả hiện tại bằng câu hỏi:

> Có 12 giảng viên nằm trong 4 khối dữ liệu. Muốn tìm những người thuộc Comp. Sci. hoặc Physics và có lương từ 80 000, ta có cần đọc cả 4 khối không?

**Hình đề xuất.** Vẽ bốn hình chữ nhật xếp ngang.

- Khối 1 chứa 1, 2, 3.
- Khối 2 chứa 4, 5, 6.
- Khối 3 chứa 7, 8, 9.
- Khối 4 chứa 10, 11, 12.

Ban đầu để bốn khối cùng màu. Bên dưới đặt hai nhiệm vụ.

> Có bao nhiêu người thỏa điều kiện?
> Muốn lấy tên những người ấy thì phải đọc những khối nào?

Hai câu hỏi này tạo ra động cơ học chỉ mục và chuẩn bị cho hai cách sử dụng kết quả ở `lec12-s05-03`.

#### 3.5. Trả lời bằng hình — `lec12-s05-03`

Dùng lại bốn hình chữ nhật ở trang mở đầu, căn thẳng với 12 cột bitmap.

- Khối 1 tô xám.
- Khối 2 tô xanh, làm nổi bản ghi **4** và **6**.
- Khối 3 tô xám.
- Khối 4 tô xanh, làm nổi bản ghi **11**.

Nối ba bit 1 xuống ba bản ghi tương ứng. Hai đường nối đầu cùng đi vào khối 2.

Bên dưới đặt hai kết luận cạnh nhau.

> **Chỉ cần đếm**
> Có 3 bit 1. Đọc 0 khối của bảng gốc.

> **Cần lấy tên**
> Ba bản ghi nằm trong 2 khối. Đọc khối 2 và 4.

Ghi chú nhỏ rằng các con số này chưa tính chi phí đọc chỉ mục.

Điểm quan trọng nhất cần làm nổi là **ba bản ghi khớp chỉ nằm trong hai khối dữ liệu**.

Đây là kết luận có ý nghĩa trực tiếp đối với chủ đề tìm kiếm trên dữ liệu ngoài bộ nhớ.

#### 3.6. Chuyển cùng một kết quả sang danh sách — `lec12-s05-06`

Trước khi giới thiệu ba tài liệu, dùng lại kết quả truy vấn (b) ở thời điểm trước khi xóa bản ghi 4.

\[
\underbrace{000\,101\,000\,010}_{12\text{ vị trí}}
\quad\longleftrightarrow\quad
\underbrace{[4,6,11]}_{3\text{ số hiệu}}.
\]

Vẽ 12 ô bit có số hiệu phía trên. Từ ba bit 1, nối xuống ba ô chứa 4, 6 và 11 của danh sách.

Đặt dưới hình hai câu.

> Bitmap ghi trạng thái của mọi vị trí.
> Danh sách ghi số hiệu của những vị trí được chọn.

Sau đó chuyển sang ví dụ `data`, `clean`, `base`.

Cần chú thích rằng hình này minh họa sự tương đương về thông tin. Với 12 vị trí, ba định danh 64 bit cần 192 bit, nhiều hơn bitmap 12 bit.

Chi tiết này còn tạo ra một câu hỏi kiểm tra rất tốt sau `lec12-s05-05`.

#### 3.7. Giải lại truy vấn giảng viên bằng danh sách — `lec12-s05-07`

Giữ hình ba trạng thái hiện tại. Sau đó cho sinh viên thực hành với chính hai hàng đầu vào của truy vấn (b).

\[
\begin{aligned}
L_1&=[1,4,6,7,11],\\
L_2&=[2,4,6,9,11,12].
\end{aligned}
\]

Diễn biến thuật toán:

1. 1 nhỏ hơn 2, bỏ 1.
2. 4 lớn hơn 2, bỏ 2.
3. 4 bằng 4, lấy 4.
4. 6 bằng 6, lấy 6.
5. 7 nhỏ hơn 9, bỏ 7.
6. 11 lớn hơn 9, bỏ 9.
7. 11 bằng 11, lấy 11.
8. Danh sách thứ nhất hết, dừng.

Kết quả vẫn là \([4,6,11]\), sau bảy lần so sánh.

Ví dụ này giải quyết đồng thời ba vấn đề của bản hiện tại.

- Sinh viên được thực hành cả hai hướng tiến con trỏ.
- Sinh viên kiểm chứng phép giao danh sách tương đương phép AND trên bitmap.
- Kết quả đưa sinh viên trở lại hai khối dữ liệu cần đọc ở `lec12-s05-03`.

Nếu không đủ chỗ, chỉ cần hiện hai danh sách đầu vào, cho sinh viên tự chạy và sau đó hiện kết quả cùng số lần so sánh.

---

### Ưu tiên 3 — Cho sinh viên nhìn thấy từ máy trước khi tính chi phí

**Các trang `lec12-s05-04`, `lec12-s05-05`.**

Trong một khoảng rất ngắn, sinh viên gặp bốn đơn vị khác nhau.

- Một bit biểu diễn trạng thái của một vị trí bản ghi.
- Một khối dữ liệu trong ví dụ chứa ba bản ghi.
- Một từ máy chứa 32 bit.
- Một định danh trong ví dụ dung lượng chiếm 64 bit.

Hai đơn vị đầu đã được minh họa tương đối rõ. Hai đơn vị sau chủ yếu xuất hiện trong công thức.

Các đường dọc chia nhóm ba cột ở những trang bitmap còn có thể khiến sinh viên nhầm ranh giới khối dữ liệu với ranh giới từ máy.

Nên tổ chức `lec12-s05-05` thành hai trang hoặc hai trạng thái trình chiếu độc lập.

#### 3.8. Phần A — Vì sao 10 000 vị trí chỉ cần 313 phép AND?

**Hình thứ nhất.** Vẽ hai hàng bitmap đầu vào của truy vấn (b), mỗi hàng nằm trong một khung gồm 32 ô.

- 12 ô đầu chứa bit dữ liệu.
- 20 ô cuối tô xám và ghi “bit đệm”.
- Một dấu ngoặc bao toàn bộ 32 ô, ghi “1 từ máy”.
- Một ký hiệu AND lớn nối hai hàng đầu vào với hàng kết quả.

Bên dưới ghi:

> Một phép AND trên từ 32 bit xử lý đồng thời cả 12 vị trí trong ví dụ.

**Hình thứ hai.** Minh họa bitmap dài 10 000 vị trí bằng các hộp liên tiếp.

- Từ 1 và từ 2 có đủ 32 bit dữ liệu.
- Dấu ba chấm.
- Từ 312 có đủ 32 bit dữ liệu.
- Từ 313 có 16 bit dữ liệu và 16 bit đệm.

Sau khi sinh viên nhìn thấy từ cuối chưa đầy, đưa công thức.

\[
10\,000=312\cdot32+16
\]

\[
\left\lceil\frac{10\,000}{32}\right\rceil
=312+1=313.
\]

Với NOT, minh họa hai thao tác nối tiếp trên mỗi từ.

\[
\underbrace{313}_{\text{đảo bit}}
+
\underbrace{313}_{\text{AND với }E}
=626.
\]

**Nên tận dụng luôn 20 bit 0 đã có trên trang hiện tại.** Sau khi đảo, các bit đệm có thể trở thành 1. Vì phần đệm của \(E\) bằng 0, phép AND loại chúng cùng với các vị trí đã xóa.

Khi đó, bitmap tồn tại có một vai trò rất dễ nhớ đối với sinh viên: chỉ cho phép những vị trí hợp lệ đi vào kết quả.

#### 3.9. Phần B — Khi nào danh sách gọn hơn bitmap?

Nên thay phần lớn các dòng tính ở cột phải `lec12-s05-05` bằng hai cặp thanh ngang cùng thang đo.

**Trường hợp có 10 bản ghi khớp**

- Bitmap dài 10 000 bit.
- Danh sách dài 640 bit.

**Trường hợp có 1 000 bản ghi khớp**

- Bitmap dài 10 000 bit.
- Danh sách dài 64 000 bit.

Hai thanh bitmap có chiều dài bằng nhau. Hai thanh danh sách thay đổi theo số bản ghi khớp.

Sau đó đặt câu hỏi:

> Khi số bản ghi khớp tăng lên, đến đâu thì danh sách bắt đầu chiếm nhiều dung lượng hơn bitmap?

Lúc này mới đưa bất đẳng thức.

\[
\underbrace{64m}_{\text{số bit của danh sách}}
<
\underbrace{n_r}_{\text{số bit của bitmap}}.
\]

Giữ hai phép tính sát ngưỡng 156 và 157 vốn đã có trên trang. Chúng hữu ích để sinh viên tự kiểm tra cách lựa chọn biểu diễn.

Bổ sung giả thiết:

> So sánh dung lượng biểu diễn thô của một tập số hiệu, mỗi định danh 64 bit, chưa xét nén, phần đệm và chi phí quản lý cấu trúc.

Chi tiết này cần thiết khi đặt cạnh hình từ máy. Nếu lưu bitmap 10 000 vị trí trong 313 từ 32 bit thì vùng lưu trữ có 10 016 bit, gồm 16 bit đệm. Ngưỡng 156 trong ví dụ vẫn giữ nguyên.

Kết thúc bằng một câu hỏi chuyển tiếp sang `lec12-s05-06`.

> Nếu một triệu tài liệu chỉ có mười tài liệu chứa một từ khóa hiếm, ta có thể lưu riêng mười số hiệu ấy như thế nào?

---

### Ưu tiên 4 — Xây dựng chứng minh và chi phí từ hình thuật toán

**Các trang `lec12-s05-07`, `lec12-s05-08`.**

Trang 07 đã tạo được một hình ảnh trực quan rất tốt. Sang trang 08, hình ấy biến mất và sinh viên phải tiếp nhận đồng thời bất biến, cận số lần so sánh và chi phí đọc đĩa.

Có thể tận dụng lại chính hình sinh viên vừa hiểu.

#### 3.10. Giải thích bất biến trên trạng thái con trỏ

Giữ lại khung thứ hai của `lec12-s05-07`, nơi hai con trỏ đang chỉ vào 2 và 3.

- Tô xám hai số 1 đã xử lý.
- Đặt kết quả \([1]\) ngay bên dưới.
- Vẽ mũi tên từ số 3 sang phải, ghi “phần còn lại đều từ 3 trở lên”.
- Gạch chéo số 2, ghi “không thể khớp”.

Sau đó phát biểu bất biến bằng hai câu dễ đọc.

> Mọi số chung trong phần đã xử lý đều đã được đưa vào kết quả.
> Mọi số bị bỏ qua đều không thể khớp với phần còn lại của danh sách kia.

Cách diễn đạt này tránh được sự lúng túng với cụm “hai số đang chỉ” khi một danh sách đã hết.

Có thể trình bày chứng minh bằng ba bước ngắn.

1. **Ban đầu**, chưa xử lý phần tử nào nên chưa bỏ sót kết quả.
2. **Mỗi bước**, hoặc xuất một số chung, hoặc loại một số chắc chắn không thể khớp. Thứ tự tăng nghiêm ngặt bảo đảm số đã xuất không bị xuất lại.
3. **Khi dừng**, một danh sách đã hết nên không thể tìm thêm số chung.

Đây cũng là cơ sở để giải thích tính đúng đắn của thuật toán nhiều con trỏ ở `lec12-s05-09`.

#### 3.11. Đếm số lần so sánh từ chuyển động con trỏ

Dùng bốn ô của hai danh sách trong ví dụ hiện tại. Mỗi khi con trỏ đi qua một ô, tô xám ô đó.

- Lần so sánh thứ nhất làm hai con trỏ cùng tiến, xử lý hai ô.
- Lần so sánh thứ hai làm một con trỏ tiến, xử lý thêm một ô.
- Một danh sách đã hết, còn một ô chưa cần đi qua.

Đặt ngay dưới hình:

> Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Mỗi con trỏ chỉ đi qua từng phần tử một lần.

Sau đó viết đầy đủ hai vế của công thức.

\[
C_{\text{so sánh}}\leq |L_1|+|L_2|.
\]

Với ví dụ hiện tại,

\[
C_{\text{so sánh}}=2\leq 2+2.
\]

Với bài tập giảng viên đã đề xuất,

\[
C_{\text{so sánh}}=7\leq 5+6.
\]

Sinh viên sẽ phân biệt được số lần so sánh thực tế với cận trên của số lần so sánh.

#### 3.12. Minh họa chi phí đọc đĩa bằng thanh thời gian

Giữ hai màu hiện có trên `lec12-s05-08` và gắn chúng với các thao tác cụ thể.

Vẽ một thanh thời gian gồm bốn đoạn.

1. Định vị danh sách thứ nhất, 4 ms.
2. Truyền một khối, 0,1 ms.
3. Định vị danh sách thứ hai, 4 ms.
4. Truyền một khối, 0,1 ms.

Hai đoạn định vị màu xanh, hai đoạn truyền dữ liệu màu cam. Nếu vẽ theo đúng tỷ lệ, hai đoạn truyền sẽ rất ngắn, nên đặt nhãn số liệu bên ngoài thanh.

Bên dưới đặt công thức với đầy đủ đại lượng ở vế trái.

\[
T_{\text{đọc hai danh sách}}
\leq
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}.
\]

**Cần làm rõ điều kiện áp dụng công thức.** Mỗi danh sách nằm trong một vùng liên tiếp, được đọc trong một lượt với bộ đệm phù hợp, mỗi danh sách cần tối đa một lần định vị. Chi phí lấy tài liệu kết quả được tính riêng.

Nếu hai danh sách dài được đọc xen kẽ thành nhiều đoạn trên cùng một đĩa, số lần định vị có thể tăng. Nếu thuật toán dừng sớm và chỉ đọc khi cần, số khối thực sự truyền có thể giảm.

Kết luận đáng làm nổi nhất là:

> **Trong 8,2 ms đọc hai danh sách, riêng thời gian định vị đã chiếm 8 ms, gần 98%.**

Kết luận này giúp sinh viên hiểu vì sao một thuật toán chỉ thực hiện hai lần so sánh vẫn có thể phải trả chi phí đáng kể để đưa dữ liệu vào bộ nhớ.

---

## 4. Những chỉnh sửa nhỏ có thể thực hiện ngay trên từng trang

### 4.1. `lec12-s05-01` — Giải thích một bit bằng một bản ghi thật

Bổ sung ba bản ghi minh họa phía trên bitmap.

- Bản ghi 2 thuộc Finance, lương khác 80 000.
- Bản ghi 9 là Singh, thuộc Finance, lương 80 000.
- Bản ghi 12 thuộc khoa khác, lương 80 000.

Nối hai thuộc tính của Singh xuống hai bit 1 cùng cột 9.

Đặt ngay cạnh hình:

\[
A=\text{khoa},\qquad
a=\mathrm{Finance},\qquad
j=9.
\]

\[
B_{\mathrm{Finance}}[9]=1.
\]

> Bit thứ 9 bằng 1 vì Singh còn trong bảng và thuộc khoa Finance.

Sau khi sinh viên hiểu ví dụ cụ thể, mới hiện định nghĩa tổng quát.

Nên dùng nét mảnh cho ranh giới khối và nền màu cho cột đang xét. Trên ảnh hiện tại, các đường dọc có nhiều độ đậm khác nhau và chưa có chú thích.

### 4.2. `lec12-s05-02` — Phát biểu đầy đủ ba truy vấn

Trang này còn khá nhiều diện tích trống. Có thể dành một vùng phía trên bảng cho ba câu hỏi.

- **(a)** Ai thuộc Comp. Sci. hoặc Physics?
- **(b)** Trong số đó, bao nhiêu người có lương từ 80 000?
- **(c)** Sau khi xóa bản ghi 4, còn bao nhiêu người không thuộc Comp. Sci.?

Trang 02 giải (a) và đặt câu hỏi (b). Trang 03 giải (b). Trang 04 giải (c).

Trong hàng OR, dùng nền xanh nhạt cho các vị trí 1, 7, 11 lấy từ Comp. Sci. và nền cam nhạt cho các vị trí 4, 6 lấy từ Physics. Cuối hàng ghi **5 người**.

Ví dụ OR hiện tại có một hạn chế nhỏ. Hai khoa không có bản ghi chung, nên sinh viên có thể hiểu nhầm OR là cộng hai hàng bit.

Khắc phục bằng một câu hỏi quay lại `lec12-s05-01`.

> Nếu dùng OR giữa Finance và lương đúng 80 000, bit thứ 9 sẽ bằng bao nhiêu?

Cột 9 có hai bit 1 nhưng kết quả OR vẫn bằng 1.

Với hàng lương, giữ chú thích “lập sẵn” và bổ sung một dòng giải thích rằng có thể tạo bitmap theo ngưỡng bằng cách OR các bitmap ứng với những mức lương từ 80 000 trở lên.

### 4.3. `lec12-s05-04` — Biến sự khác biệt giữa 9 và 8 thành câu hỏi

Có thể đổi tiêu đề thành:

> **Vì sao đảo bit lại đếm thừa một người?**

Đề xuất trình tự xuất hiện của hình:

1. Thông báo xóa bản ghi 4.
2. Hiện hàng Comp. Sci.
3. Hiện hàng bù và kết quả 9.
4. Hỏi vị trí nào đang bị tính thừa.
5. Hiện hàng \(E\) và làm nổi cột 4.
6. Hiện hàng kết quả cuối cùng 8.

Đọc dọc cột 4, sinh viên sẽ nhìn thấy trực tiếp chuỗi biến đổi.

\[
\underbrace{0}_{\text{Comp. Sci.}}
\xrightarrow{\text{đảo}}
\underbrace{1}_{\text{bị tính thừa}}
\xrightarrow{\mathrm{AND}\ E[4]}
\underbrace{0}_{\text{loại}}.
\]

Bổ sung định nghĩa đầy đủ.

\[
E[j]=
\begin{cases}
1 & \text{nếu vị trí }j\text{ còn bản ghi},\\
0 & \text{nếu vị trí }j\text{ đã bị xóa hoặc để trống}.
\end{cases}
\]

Đồng thời thống nhất ký hiệu giữa `lec12-s05-01`, `lec12-s05-04` và `lec12-s05-05`. Có thể dùng \(N\) cho số vị trí bitmap và giữ \(n_r\) cho số bản ghi hiện có nếu đó là quy ước của các phần trước.

Sau khi xóa bản ghi 4, ví dụ có **12 vị trí và 11 bản ghi còn tồn tại**.

### 4.4. `lec12-s05-06` — Giải thích trực quan chữ “đảo”

Thêm hai mũi tên có nhãn vào hình hiện tại.

- Từ tài liệu 1 đi đến các từ `data`, `clean`.
- Từ `data` đi đến các tài liệu 1 và 2.

Bên dưới ghi:

> Đảo chiều tra cứu từ “Tài liệu chứa những từ nào?” thành “Từ này có trong những tài liệu nào?”.

Bổ sung một ví dụ nhỏ.

> Nếu tài liệu 1 chứa `data data clean`, danh sách của `data` vẫn là \([1,2]\).

Ví dụ này giải thích được yêu cầu tăng nghiêm ngặt và chuẩn bị cho công thức \(c(u)\) ở `lec12-s05-09`. Một tài liệu chỉ được tính một lần cho mỗi từ khóa.

Một cải thiện nhỏ khác là đặt cả ba bit của \(B_{\mathrm{data}}\) trong ba ô có kích thước bằng nhau, đánh số 1, 2, 3 phía trên và chỉ tô nền hai ô đầu. Hiện tại hai bit 1 được đóng khung còn bit 0 đứng ngoài nên cấu trúc ba vị trí chưa thật rõ.

### 4.5. `lec12-s05-07` — Hoàn thiện trang đang làm tốt nhất

Nên giữ nguyên hình ba trạng thái và phép đối chiếu AND với giao danh sách.

Đổi dòng dẫn thành câu hỏi:

> Tài liệu nào chứa đồng thời `data` và `clean`?

Bổ sung điều kiện dừng vào phần quy tắc ở góc trên bên phải để đồng bộ với khung hình thứ ba.

1. Hai số bằng nhau, xuất số đó và tiến cả hai con trỏ.
2. Hai số khác nhau, tiến con trỏ ở số nhỏ hơn.
3. Một danh sách hết, dừng.

Có thể đặt hai mũi tên từ kết quả \(100\) và \([1]\) cùng hướng xuống dòng **Tài liệu 1**.

Nếu tổ chức trình chiếu từng bước, nên cho sinh viên dự đoán hành động tiếp theo trước khi hiện khung 2 và khung 3. Hai biểu thức kết quả phía trên có thể hiện sau cùng để sinh viên dùng phép AND kiểm tra lời giải.

### 4.6. `lec12-s05-08` — Phân biệt chi phí tính toán và chi phí đọc dữ liệu

Trang hiện tại đặt hai bất đẳng thức gần nhau, cùng thiếu vế trái. Sinh viên dễ đọc được các con số nhưng khó nhớ mỗi công thức đang trả lời câu hỏi nào.

Nên chia trang thành hai vùng có tiêu đề dạng câu hỏi.

**Bên trái — Khi dữ liệu đã ở trong bộ nhớ, cần bao nhiêu lần so sánh?**

Giữ hình con trỏ, bất biến và cận số lần so sánh.

**Bên phải — Đưa hai danh sách vào bộ nhớ mất bao lâu?**

Đặt thanh thời gian và công thức chi phí đọc.

Cuối trang ghi một kết luận chung.

> Trong ví dụ này, ta thực hiện 2 lần so sánh sau khi đọc hai danh sách với chi phí ước tính 8,2 ms.

Cách sắp xếp này cũng giúp sinh viên phân biệt đơn vị phép toán ở `lec12-s05-05` với đơn vị thời gian đọc dữ liệu ở `lec12-s05-08`.

---

## 5. Đề xuất tổ chức toàn mạch

Thứ tự kiến thức hiện tại hợp lý. Tôi đề nghị giữ trình tự bitmap, chỉ mục đảo, giao danh sách và truy vấn nhiều từ khóa.

Phần cần cải thiện là câu hỏi dẫn dắt và kết luận mà sinh viên có thể tự nói được sau mỗi chặng.

### Chặng 1 — Có cần đọc cả bảng không?

**`lec12-s05-00` đến `lec12-s05-03`.**

Đặt bài toán bốn khối dữ liệu, lập bitmap từ một số bản ghi cụ thể, kết hợp điều kiện và chỉ ra số khối cần đọc.

Kết luận sinh viên cần tự nói được:

> Ba bản ghi khớp chỉ nằm trong hai khối. Nếu chỉ cần đếm, em có thể trả lời từ chỉ mục.

### Chặng 2 — Máy tính xử lý các bit như thế nào?

**`lec12-s05-04`, `lec12-s05-05`.**

Xử lý vị trí đã xóa, minh họa từ máy, đếm phép toán, sau đó đặt vấn đề dung lượng khi bitmap có rất ít bit 1.

Kết luận sinh viên cần tự nói được:

> Một phép toán trên từ máy xử lý nhiều vị trí cùng lúc. Khi chỉ có vài vị trí được chọn, lưu riêng số hiệu của chúng có thể gọn hơn.

### Chặng 3 — Nếu chỉ lưu các số hiệu phù hợp thì kết hợp điều kiện thế nào?

**`lec12-s05-06` đến `lec12-s05-08`.**

Chuyển kết quả bitmap sang danh sách, giải thích chỉ mục đảo, chạy thuật toán hai con trỏ, chứng minh tính đúng đắn bằng hình và tính chi phí đọc danh sách.

Kết luận sinh viên cần tự nói được:

> Vì hai danh sách đã tăng dần, khi hai số khác nhau em có thể bỏ số nhỏ hơn mà không làm mất kết quả.

### Chặng 4 — Nếu chỉ cần khớp một phần các điều kiện thì sao?

**`lec12-s05-09`.**

Mở rộng hai con trỏ thành nhiều con trỏ, đếm số danh sách cùng chứa định danh nhỏ nhất và thay đổi ngưỡng để nhận lại OR và AND.

Kết luận sinh viên cần tự nói được:

> Em đếm xem có bao nhiêu danh sách cùng chỉ vào số hiệu nhỏ nhất. Đủ ngưỡng thì lấy, sau đó tiến tất cả các con trỏ đang ở số ấy. Khi số danh sách còn lại ít hơn ngưỡng thì em dừng.

### Hình tổng kết đề xuất sau `lec12-s05-09`

Dùng một hình tổng hợp quay lại bài toán mở đầu.

Nửa trái là phép AND giữa hai bitmap của truy vấn (b). Nửa phải là phép giao giữa hai danh sách tương ứng.

Hai phía cùng dẫn xuống một kết quả.

\[
\boxed{[4,6,11]}
\]

Dưới kết quả là bốn khối dữ liệu, chỉ khối 2 và 4 được làm nổi. Ghi rõ đây là trạng thái dữ liệu trước khi xóa bản ghi 4.

Đặt ba câu kết luận dưới hình.

- **Bitmap** xử lý đồng thời nhiều vị trí bằng phép toán trên từ máy.
- **Danh sách đảo** lưu những định danh khớp và cho phép trộn theo thứ tự.
- **Cả hai** giúp kết hợp điều kiện trước khi đọc bản ghi gốc.

Câu hỏi kiểm tra cuối mạch có thể là:

> Có một triệu tài liệu nhưng chỉ mười tài liệu chứa một từ khóa hiếm. Em sẽ biểu diễn tập kết quả bằng cách nào để tiết kiệm dung lượng? Nếu cần tìm tài liệu chứa đồng thời hai từ khóa hiếm, em sẽ kết hợp hai tập kết quả ra sao?

Câu hỏi này kiểm tra được cả khả năng lựa chọn biểu diễn, giải thích bằng số liệu và vận dụng thuật toán.

---

## 6. Kết luận và chấm điểm

**Bản hiện tại có nền tảng tốt, đặc biệt ở các ví dụ bitmap và hình thuật toán hai con trỏ.** Tôi đã kiểm tra lại các hàng bitmap, kết quả AND, OR, phép phủ định, phép giao, các số đếm theo ngưỡng và những phép tính chi phí. Các kết quả số đều nhất quán với dữ liệu và mô hình được trình bày.

Điểm mạnh nhất của phần này là sinh viên có thể tự kiểm tra nhiều kết quả mà không cần tin vào lời giải có sẵn. Đặc biệt, `lec12-s05-07` cho sinh viên quan sát được trạng thái, quyết định và kết quả sau từng bước. Đây là cách trình bày nên được nhân rộng.

Khoảng cách lớn nhất hiện nay nằm giữa ba mức độ hiểu.

- Ở `lec12-s05-07`, sinh viên tự chạy được thuật toán.
- Ở `lec12-s05-08`, sinh viên đọc được công thức nhưng phải tự bổ sung nhiều bước lập luận.
- Ở `lec12-s05-09`, sinh viên hiểu tiêu chuẩn lựa chọn nhưng chưa tự chạy được thuật toán tổng quát.

**Ba việc nên ưu tiên trong lần sửa tiếp theo**, theo thứ tự:

1. **`lec12-s05-09`** — Minh họa thuật toán nhiều con trỏ, đặc biệt tận dụng trạng thái một danh sách đã hết nhưng hai danh sách còn lại vẫn chứa tài liệu 3.
2. **`lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`** — Dùng cùng một truy vấn để nối mục tiêu giảm số khối cần đọc với hai cách biểu diễn tập số hiệu.
3. **`lec12-s05-05`, `lec12-s05-08`** — Xây dựng công thức từ hình từ máy, chuyển động con trỏ và quá trình đọc khối.

Tôi giữ nguyên điểm của vòng trước vì chưa xác định được thay đổi đủ lớn trên mặt trang để điều chỉnh mức đánh giá. Ba tiêu chí có điều kiện đạt từ 9 điểm vẫn chưa vượt ngưỡng do những khoảng trống về cách hình thành biểu diễn, cách chạy thuật toán nhiều danh sách và điều kiện áp dụng các công thức chi phí.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

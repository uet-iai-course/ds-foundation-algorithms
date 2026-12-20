# Nhận xét của Codex: mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `16fcc8b` cộng thay đổi chưa commit; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach5-2026-12-20-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Báo cáo dựa trên 10 ảnh chụp phiên bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web nên sử dụng ảnh đính kèm làm căn cứ đánh giá. Tệp `mach.md` không có dấu `⟨bấm k⟩`, vì vậy những trình tự bấm được nêu trong báo cáo là đề xuất.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi cần tìm những bản ghi thỏa mãn nhiều điều kiện, em có thể tìm các số hiệu phù hợp trước, nhờ đó tránh phải đọc những khối dữ liệu không chứa kết quả. Phần này đi từ cách đánh dấu từng bản ghi bằng bitmap đến cách lưu trực tiếp những số hiệu phù hợp bằng danh sách đảo, rồi trình bày cách kết hợp các điều kiện và tính chi phí. Cuối cùng, bài toán được mở rộng thành tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước.

Em hiểu được mục tiêu này sau khi đọc đến `lec12-s05-03`. Riêng ở trang mở đầu `lec12-s05-00`, em chưa hình dung được một truy vấn cụ thể sẽ tiết kiệm bao nhiêu lần đọc khối.

### 1.2. Các phương pháp và thuật toán

#### A. Lập chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng.** Mỗi giá trị của một thuộc tính có một dãy bit đánh dấu những bản ghi mang giá trị ấy.

Em thực hiện như sau.

1. Đánh số các bản ghi liên tiếp.
2. Chọn một giá trị thuộc tính cần lập chỉ mục, chẳng hạn khoa Finance.
3. Tạo một hàng có một vị trí cho mỗi số hiệu bản ghi.
4. Đặt bit 1 nếu bản ghi còn tồn tại và thuộc khoa Finance, đặt bit 0 trong những trường hợp còn lại.
5. Làm tương tự cho các giá trị khác của thuộc tính.

Khi nhìn hàng Finance, em thấy các vị trí 2 và 9 mang bit 1. Em biết ngay hai bản ghi này thuộc Finance mà chưa cần xem từng bản ghi gốc.

Đây là phương pháp đầu tiên của phần này. Nó biến một điều kiện trên dữ liệu thành một hàng bit có thể xử lý trực tiếp.

Em hiểu quy tắc tạo bitmap từ định nghĩa. Tuy nhiên, quá trình đối chiếu từng bản ghi trong bảng giảng viên gốc với các bit được tạo ra **không rút ra được từ trang chiếu** (`lec12-s05-01`). Hình bắt đầu từ các bitmap đã lập xong.

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01`, `lec12-s05-02`, `lec12-s05-03`

**Ý tưởng.** Vì các hàng bitmap dùng chung thứ tự bản ghi, em có thể kết hợp các điều kiện bằng cách xét những bit cùng cột.

Với AND, em giữ một vị trí nếu cả hai hàng đều chọn vị trí đó.

1. Hàng Finance chọn bản ghi 2 và 9.
2. Hàng lương đúng 80 000 chọn bản ghi 9 và 12.
3. Em tìm cột mà cả hai hàng đều có bit 1.
4. Chỉ còn bản ghi 9, là Singh.

Với OR, em giữ một vị trí nếu ít nhất một trong hai hàng chọn vị trí đó.

1. Lấy các giảng viên thuộc Comp. Sci., được 1, 7 và 11.
2. Lấy các giảng viên thuộc Physics, được 4 và 6.
3. Kết hợp hai hàng, được 1, 4, 6, 7 và 11.
4. Đối chiếu kết quả này với hàng lương từ 80 000.
5. Chỉ giữ những người thỏa cả điều kiện khoa lẫn điều kiện lương, được 4, 6 và 11.

Nếu cần đếm, em đếm ba bit 1. Nếu cần lấy tên, em thấy bản ghi 4 và 6 cùng nằm trong khối 2, còn bản ghi 11 nằm trong khối 4. Em chỉ cần đọc hai khối đó của bảng giảng viên.

So với bước lập bitmap, bây giờ em đã biết cách kết hợp nhiều điều kiện và sử dụng kết quả để quyết định cần đọc dữ liệu nào.

Cách tạo hàng “lương từ 80 000” từ những bitmap ứng với từng mức lương **không rút ra được từ trang chiếu** (`lec12-s05-02`). Em chỉ biết hàng này đã được lập sẵn.

#### C. Phủ định bằng NOT và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng.** Khi tìm những bản ghi không thỏa một điều kiện, em đảo các bit rồi loại những vị trí không còn bản ghi.

1. Sau truy vấn trước, bản ghi 4 bị xóa.
2. Em lấy hàng đánh dấu những người thuộc Comp. Sci.
3. Em đổi mọi bit 0 thành 1 và mọi bit 1 thành 0.
4. Em đếm được chín vị trí mang bit 1.
5. Em kiểm tra hàng đánh dấu sự tồn tại của bản ghi và thấy vị trí 4 đã bị xóa.
6. Em loại vị trí ấy, còn tám người.

Em hiểu vì sao bước kiểm tra tồn tại cần thiết. Bản ghi 4 không thuộc Comp. Sci. và đã bị xóa, nhưng phép đảo vẫn biến bit của nó thành 1. Nếu dừng ở bước đảo bit thì em sẽ đếm thừa một người.

So với AND và OR ở ví dụ trước, phép phủ định cần thêm thông tin về những vị trí còn hợp lệ.

Lần này em hiểu được vì sao bản ghi 4 xuất hiện trong kết quả ở trang trước nhưng bị loại ở trang này. Dòng cuối đã nói rõ sự kiện xóa diễn ra sau truy vấn (b).

#### D. Thực hiện phép toán bitmap theo từ máy — `lec12-s05-04`, `lec12-s05-05`

**Ý tưởng.** Máy tính có thể xử lý đồng thời nhiều vị trí bitmap trong một phép toán trên từ máy.

1. Em chia dãy bit thành từng nhóm vừa với một từ máy.
2. Khi thực hiện AND hoặc OR, em lấy hai nhóm ở cùng vị trí trên hai bitmap.
3. Em thực hiện một phép toán trên cả nhóm.
4. Với NOT, em đảo cả nhóm rồi kết hợp với nhóm tương ứng của bitmap tồn tại.
5. Em tiếp tục cho đến hết bitmap.

Đây là cách máy tính thực hiện nhiều phép xử lý trên các cột cùng lúc. Trước đó em đã làm từng cột bằng mắt.

Với bitmap dài 12 vị trí và từ máy chứa 32 bit, cách xử lý 20 bit còn dư, đặc biệt sau khi đảo bit, **không rút ra được từ trang chiếu** (`lec12-s05-05`).

Em cũng chưa nhìn thấy ranh giới từ máy trên chính bitmap đã sử dụng ở các trang trước.

#### E. Chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng.** Với mỗi từ, em lưu danh sách số hiệu những tài liệu chứa từ đó, theo thứ tự tăng dần.

1. Em chọn một từ cần lập chỉ mục, chẳng hạn `data`.
2. Em xem những tài liệu nào chứa từ này.
3. Em ghi lại số hiệu của chúng theo thứ tự tăng nghiêm ngặt.
4. Em làm tương tự cho những từ còn lại.
5. Khi tìm kiếm, em tra danh sách ứng với từ cần tìm.

Trong ví dụ, tài liệu 1 và 2 chứa `data`, tài liệu 1 và 3 chứa `clean`, tài liệu 2 và 3 chứa `base`.

Em nhận ra cùng một tập tài liệu có thể được biểu diễn bằng hai cách. Bitmap của `data` dành ba vị trí cho ba tài liệu, còn danh sách của `data` chỉ ghi hai số hiệu thực sự khớp.

Từ phép tính dung lượng ở trang trước, em hiểu rằng nếu số tài liệu chứa một từ rất ít thì lưu danh sách có thể gọn hơn.

Em có thể tự suy ra cách chuyển kết quả giảng viên 4, 6, 11 thành một danh sách. Tuy nhiên, một minh họa trực tiếp nối hai ví dụ giảng viên và tài liệu **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-06`).

#### F. Giao hai danh sách đảo bằng hai con trỏ — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng.** Vì hai danh sách đã được sắp tăng, em có thể tìm các số chung bằng cách cho hai con trỏ tiến dần về phía trước.

1. Đặt một con trỏ ở đầu mỗi danh sách.
2. So sánh hai số đang được chỉ.
3. Nếu bằng nhau, ghi số ấy vào kết quả và tiến cả hai con trỏ.
4. Nếu khác nhau, tiến con trỏ đang chỉ vào số nhỏ hơn.
5. Khi một danh sách đã hết, dừng.

Trong ví dụ tìm tài liệu chứa `data` và `clean`, em thực hiện được từng bước.

- Lần đầu, hai bên đều là 1. Em lấy 1 và tiến cả hai con trỏ.
- Lần tiếp theo, em gặp 2 và 3. Em bỏ 2 vì danh sách bên kia đã đến 3 và chỉ có thể tăng tiếp.
- Danh sách thứ nhất hết. Em dừng và trả về tài liệu 1.

Em hiểu vì sao việc bỏ số nhỏ hơn là an toàn. Nó không thể xuất hiện trong phần còn lại của danh sách kia.

So với AND trên bitmap, em đang so sánh trực tiếp những số hiệu đã được chọn. Hai cách cho cùng kết quả.

**Đây là thuật toán em có thể tự chạy lại và giải thích rõ nhất từ hình trên trang.**

#### G. Tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước — `lec12-s05-09`

**Ý tưởng.** Chọn những tài liệu chứa đủ số từ khóa mà truy vấn yêu cầu.

Em hiểu hai trường hợp đặc biệt.

- Nếu yêu cầu tất cả các từ khóa, em cần tìm tài liệu xuất hiện trong mọi danh sách.
- Nếu chỉ yêu cầu một từ khóa, em cần tìm tài liệu xuất hiện trong ít nhất một danh sách.

Bài toán này tổng quát hơn phép giao hai danh sách vì em có thể yêu cầu một số lượng từ khóa bất kỳ.

Tuy nhiên, nếu có ba từ khóa và yêu cầu khớp ít nhất hai từ, em chưa biết phải làm gì tiếp theo.

- Đặt bao nhiêu con trỏ và đặt ở đâu?
- Chọn số hiệu nào để xét trước?
- Đếm số từ khóa khớp bằng cách nào?
- Nếu một tài liệu không đủ điều kiện, con trỏ nào cần tiến?
- Khi nào có thể dừng?

**Cách chạy thuật toán và lý do thuật toán đúng không rút ra được từ trang chiếu** (`lec12-s05-09`).

### 1.3. Các công thức chính

#### A. Định nghĩa bitmap — `lec12-s05-01`

\[
B_{\mathrm{Finance}}[9]=1,\qquad B_{80\,000}[9]=1
\]

Em hiểu các thành phần như sau.

- \(n_r\) cho biết phạm vi các số hiệu bản ghi được đánh từ 1 đến \(n_r\).
- \(A\) là thuộc tính đang xét.
- \(a\) là một giá trị cụ thể của thuộc tính đó.
- \(B_a\) là bitmap ứng với giá trị ấy.
- \(j\) là số hiệu bản ghi đang kiểm tra.
- \(B_a[j]\) cho biết bản ghi ở vị trí ấy có tồn tại và mang giá trị đang xét hay không.

Trong ví dụ, bit thứ 9 của cả hai bitmap đều bằng 1. Em kết luận Singh vừa thuộc Finance vừa có lương đúng 80 000.

Tập hợp các bitmap ứng với các giá trị của thuộc tính tạo thành chỉ mục bitmap.

Sau khi xóa bản ghi 4, em thấy bitmap vẫn có 12 vị trí. Tuy nhiên, quy ước tổng quát về việc \(n_r\) đếm số vị trí hay số bản ghi đang tồn tại **không rút ra được từ trang chiếu** (`lec12-s05-01`, `lec12-s05-04`, `lec12-s05-05`).

#### B. Kết hợp bitmap và đếm kết quả — `lec12-s05-02`, `lec12-s05-03`, `lec12-s05-04`

Em hiểu các phép toán qua các hàng trong bảng.

- OR chọn cột có ít nhất một bit 1 trong các hàng đầu vào.
- AND chọn cột có bit 1 ở tất cả các hàng đầu vào.
- Phép bù đổi trạng thái của từng bit.
- Cột \(\Sigma\) đếm số bit 1 của hàng.

Với phép phủ định, quy tắc trên trang tương ứng với

\[
(\operatorname{NOT}B_a)\operatorname{AND}E.
\]

Trong đó \(B_a\) đánh dấu những bản ghi thỏa điều kiện ban đầu, phần bù chọn những vị trí còn lại, còn \(E\) cho biết vị trí nào vẫn có bản ghi.

\(E[4]=0\) cho biết vị trí 4 đã bị xóa.

Em dùng kết quả để đếm những giảng viên còn tồn tại và không thuộc Comp. Sci. Có chín vị trí sau khi đảo, còn tám vị trí sau khi kiểm tra sự tồn tại.

#### C. Số phép toán trên bitmap — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

\(n_r\) là số vị trí cần xử lý. \(w\) là số bit trong một từ máy.

Em chia số vị trí cho số bit có thể xử lý cùng lúc, rồi làm tròn lên vì nhóm cuối chưa đầy vẫn cần được xử lý.

Với từ máy 32 bit, em đọc được hai ví dụ.

- Bitmap 12 vị trí cần một từ máy.
- Bitmap 10 000 vị trí có 312 từ đầy và 16 bit còn lại, nên cần 313 từ máy.

Mỗi phép AND hoặc OR giữa hai bitmap cần một phép toán cho mỗi từ.

\[
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Hệ số 2 xuất hiện vì trên mỗi từ em phải thực hiện hai thao tác, gồm đảo bit và AND với bitmap tồn tại.

Vì vậy, với 10 000 vị trí, phép phủ định cần 626 phép toán theo mô hình trên trang.

Em dùng các công thức này để ước lượng chi phí tính toán trên bitmap.

#### D. So sánh dung lượng bitmap và danh sách — `lec12-s05-05`

\[
64m<n_r
\]

- \(m\) là số bản ghi khớp.
- 64 là số bit dùng để lưu một định danh.
- \(64m\) là số bit cần để lưu danh sách định danh.
- \(n_r\) là số bit của bitmap, mỗi vị trí một bit.

Em dùng bất đẳng thức này để quyết định khi nào danh sách chiếm ít dung lượng hơn.

Với 10 000 vị trí, em có thể kiểm tra được cả hai trường hợp gần ngưỡng.

- 156 định danh cần 9 984 bit, vẫn ít hơn 10 000 bit.
- 157 định danh cần 10 048 bit, đã nhiều hơn 10 000 bit.

Vì vậy, danh sách gọn hơn khi có tối đa 156 bản ghi khớp trong ví dụ này.

Hai trường hợp xa ngưỡng giúp em thấy sự khác biệt rõ hơn. Mười định danh chỉ cần 640 bit, trong khi một nghìn định danh cần 64 000 bit.

Phép so sánh có tính phần đệm, chi phí quản lý cấu trúc hoặc khả năng nén dữ liệu hay không **không rút ra được từ trang chiếu** (`lec12-s05-05`).

Từ công thức này, em cũng chưa thể kết luận cách nào tìm kiếm nhanh hơn.

#### E. Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\[
\begin{aligned}
L(\mathrm{data})&=[1,2]\\
B_{\mathrm{data}}&=110\\
L(\mathrm{clean})&=[1,3]\\
L(\mathrm{base})&=[2,3].
\end{aligned}
\]

\(L(x)\) là danh sách số hiệu các tài liệu chứa từ \(x\).

Hai dòng đầu biểu diễn cùng một thông tin. Tài liệu 1 và 2 chứa `data`, còn tài liệu 3 không chứa từ này.

Khi tìm tài liệu chứa cả `data` và `clean`, em có hai cách tính.

\[
110\operatorname{AND}101=100,\qquad
[1,2]\cap[1,3]=[1].
\]

Ở cách thứ nhất, em kết hợp các bit cùng vị trí. Ở cách thứ hai, em tìm số hiệu xuất hiện trong cả hai danh sách.

Cả hai kết quả đều chỉ tài liệu 1. Em có thể dùng phép tính bitmap để kiểm tra kết quả của thuật toán hai con trỏ.

#### F. Số lần so sánh khi trộn — `lec12-s05-08`

Trang cho cận trên

\[
\leq |L_1|+|L_2|.
\]

Em hiểu đại lượng bị chặn là số lần so sánh nhờ dòng chữ ngay phía trên công thức.

Hai đại lượng bên phải là số phần tử của từng danh sách. Tổng của chúng cho em biết một giới hạn trên của số lần so sánh.

Nhìn lại hình ở `lec12-s05-07`, em suy ra mỗi lần so sánh làm ít nhất một con trỏ tiến lên, các con trỏ không quay lại phần tử đã đi qua.

Trong ví dụ `data` và `clean`, mỗi danh sách có hai phần tử. Thuật toán thực hiện hai lần so sánh, phù hợp với

\[
2\leq 2+2.
\]

Em dùng cận trên này để ước lượng lượng công việc khi hai danh sách dài hơn.

#### G. Chi phí đọc hai danh sách — `lec12-s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu công thức gồm hai phần.

- \(t_S\) là thời gian cho một lần định vị.
- Hệ số 2 ứng với hai danh sách, mỗi danh sách cần một lần định vị theo mô hình đang xét.
- \(b_1,b_2\) là số khối của từng danh sách.
- \(t_T\) là thời gian truyền một khối.
- Tích của tổng số khối với thời gian truyền một khối cho biết tổng thời gian truyền dữ liệu.

Trong ví dụ, mỗi danh sách chiếm một khối.

\[
2\cdot4+2\cdot0{,}1=8{,}2\ \mathrm{ms}.
\]

Em suy ra mỗi lần định vị mất 4 ms và mỗi khối được truyền trong 0,1 ms. Em dùng kết quả 8,2 ms để ước lượng thời gian đọc hai danh sách.

Nguồn gốc hai thông số thời gian, điều kiện để chỉ cần hai lần định vị, việc có đọc hết hai danh sách khi thuật toán dừng sớm hay không và chi phí lấy tài liệu kết quả có được tính vào đây hay không **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### H. Truy vấn theo ngưỡng — `lec12-s05-09`

\[
L(x_1),\ldots,L(x_q),\qquad k
\]

\(q\) là số từ khóa trong truy vấn. Mỗi từ khóa có một danh sách những tài liệu chứa nó. \(k\) là số từ khóa tối thiểu mà một tài liệu cần chứa để được chọn.

- \(k=q\) nghĩa là cần chứa tất cả các từ khóa, tương ứng với AND.
- \(k=1\) nghĩa là cần chứa ít nhất một từ khóa, tương ứng với OR.

Em hiểu tiêu chuẩn chọn tài liệu. Cách tính ra tập kết quả trong trường hợp \(1<k<q\) **không rút ra được từ trang chiếu** (`lec12-s05-09`).

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

**Bản hiện tại có một cải thiện rõ ràng về tính liên tục của ví dụ ở `lec12-s05-04` và một cải thiện nhỏ về cách đặt bài toán ở `lec12-s05-07`. Những đề xuất lớn liên quan đến thuật toán truy vấn theo ngưỡng, trực quan hóa chi phí và kết nối toàn mạch vẫn chưa được triển khai đầy đủ.**

Cần phân biệt những ưu điểm được giữ lại với những thay đổi của vòng sửa hiện tại. Bản nhận xét trước đã ghi nhận nhiều chi tiết tốt như cột Singh, nhãn “đã xóa”, phép đối chiếu AND với giao danh sách và hình ba trạng thái con trỏ.

### 2.1. Những đề xuất đã được thực hiện

#### `lec12-s05-04` — Bổ sung sự kiện xóa bản ghi

**Mức thực hiện tốt, giải quyết đúng một vướng mắc của sinh viên.**

Bản hiện tại đã bổ sung dòng

> Sau (b), xóa bản ghi 4: \(E[4]=0\).

Lần nhận xét trước chỉ ra rằng sinh viên có thể bối rối vì bản ghi 4 vừa có mặt trong kết quả truy vấn (b), sang trang tiếp theo lại được đánh dấu đã xóa.

Bây giờ quan hệ thời gian giữa hai trang đã rõ. Sinh viên có thể kể lại được cả diễn biến dữ liệu lẫn lý do cần bitmap tồn tại.

Đây là thay đổi có giá trị sư phạm lớn nhất trong vòng sửa này.

Phần còn có thể cải thiện là vị trí của câu vừa bổ sung. Trên ảnh, câu này nằm dưới bảng. Khi đọc từ trên xuống, sinh viên gặp thuật toán và kết quả trước khi biết sự kiện làm phát sinh vấn đề.

Nên chuyển câu ấy lên đầu trang, ngay trước bảng minh họa.

#### `lec12-s05-07` — Làm rõ bài toán của phép giao

**Mức thực hiện khá tốt.**

Bản hiện tại có dòng dẫn ngay phía trên hai biểu thức

> Tài liệu chứa data và clean:

Dòng này giúp sinh viên biết hai biểu thức đang trả lời bài toán nào. Việc đặt câu dẫn liền với biểu thức và hình thuật toán tạo thành một trình tự đọc hợp lý.

Nếu đổi thành câu hỏi “Tài liệu nào chứa đồng thời `data` và `clean`?”, trang sẽ thuận lợi hơn cho việc dừng lại để sinh viên tự giải.

Phần đề xuất về điều kiện dừng trong danh sách quy tắc vẫn chưa được thực hiện. Tuy nhiên, điều kiện dừng đã hiện rõ trong khung hình thứ ba.

### 2.2. Những đề xuất mới được thực hiện một phần hoặc vẫn còn thiếu

#### `lec12-s05-00` — Đặt bài toán dẫn dắt

**Mức thực hiện một phần.**

Câu dẫn hiện tại diễn đạt chính xác ý tưởng kết hợp các tập số hiệu bản ghi rồi chỉ đọc khối chứa kết quả. Thuật ngữ “số hiệu bản ghi” đã được sử dụng đúng từ vòng trước.

Đề xuất mở đầu bằng bài toán 12 giảng viên nằm trong bốn khối dữ liệu vẫn chưa xuất hiện.

Sinh viên có thể đọc được mục tiêu tổng quát, nhưng phải chờ đến `lec12-s05-03` mới thấy một tình huống cụ thể chứng minh lợi ích của phương pháp.

#### `lec12-s05-01` — Từ bản ghi gốc đến bitmap

**Mức thực hiện một phần, chưa thấy thay đổi đáng kể.**

Điểm mạnh được giữ lại gồm cột 9 nổi bật, nhãn Singh, hai tập số hiệu trong nhãn hàng và công thức đặt ngay dưới bảng.

Các đề xuất còn thiếu gồm

- Bảng dữ liệu gốc thu nhỏ.
- Đường nối từ giá trị thuộc tính tới bit tương ứng.
- Ví dụ thay trực tiếp \(A,a,j\) bằng khoa, Finance và số hiệu 9.
- Chú thích giải thích các đường dọc chia nhóm ba vị trí.

Trang dạy cách sử dụng bitmap đã lập tốt hơn cách hình thành bitmap.

#### `lec12-s05-02` — Phát biểu ba truy vấn

**Mức thực hiện một phần.**

Việc đặt câu hỏi (b) trước khi trình bày lời giải ở trang tiếp theo vẫn là một lựa chọn tốt. Chú thích “lập sẵn” cũng tránh được việc sinh viên hiểu nhầm hàng lương theo ngưỡng đã được suy ra trực tiếp từ một hàng lương bằng giá trị cụ thể.

Tuy nhiên, các đề xuất sau vẫn còn thiếu.

- Phát biểu đầy đủ truy vấn (a) và (c).
- Kết luận truy vấn (a) có năm người.
- Làm nổi nguồn đóng góp các bit của phép OR.
- Giải thích cách hình thành bitmap lương theo ngưỡng.

Tiêu đề “Ba truy vấn” hiện tạo ra kỳ vọng lớn hơn lượng thông tin sinh viên nhận được trên trang này.

#### `lec12-s05-03` — Nối kết quả tìm kiếm với khối dữ liệu

**Mức thực hiện khá tốt về nội dung, một phần về hình minh họa.**

Ba bit kết quả được đánh dấu chính xác. Hàng khối căn theo từng nhóm ba bản ghi. Kết luận đọc khối 2 và 4 dễ kiểm tra.

Đề xuất hình bốn khối dữ liệu và các đường nối từ bit kết quả xuống bản ghi vẫn chưa được thực hiện.

Trang cũng chưa phân biệt rõ số khối của bảng gốc với số khối của chỉ mục cần đọc.

Đây là một cơ hội đáng tiếc vì trang này có khả năng giải thích trực quan nhất ý nghĩa của chỉ mục trong bài giảng về dữ liệu ngoài bộ nhớ.

#### `lec12-s05-05` — Minh họa chi phí tính toán và dung lượng

**Chưa đạt đề xuất trọng tâm.**

Các kết quả 313, 626, 156 và 157 đều đúng theo mô hình trình bày. Bố cục hai cột vẫn giúp tách được hai nhóm phép tính.

Tuy nhiên, hầu hết những đề xuất trực quan hóa lần trước chưa xuất hiện.

- Chưa có hình từ máy 32 bit.
- Chưa có hình phần đệm của từ cuối.
- Chưa minh họa một phép toán xử lý đồng thời nhiều bit.
- Chưa có thanh so sánh dung lượng hai cách biểu diễn.
- Chưa nêu rõ phạm vi của mô hình so sánh dung lượng.
- Chưa có câu hỏi chuyển tiếp sang chỉ mục đảo.

Đây vẫn là trang có mật độ công thức cao nhất và đòi hỏi nhiều lời giảng bổ sung nhất.

#### `lec12-s05-06` — Giải thích chỉ mục đảo

**Mức thực hiện khá tốt trong ví dụ tài liệu, chưa hoàn thành liên kết toàn mạch.**

Hai lần xuất hiện của `data`, danh sách \([1,2]\) và hai bit 1 tương ứng được đóng khung rõ ràng. Sinh viên có thể đối chiếu ba cách nhìn trên cùng một tập tài liệu.

Các đề xuất chưa thực hiện gồm

- Chuyển kết quả \([4,6,11]\) của ví dụ giảng viên sang danh sách.
- Minh họa hai chiều tra cứu để giải thích chữ “đảo”.
- Minh họa trường hợp một từ xuất hiện nhiều lần trong cùng tài liệu.

Điểm còn thiếu quan trọng nhất là câu trả lời trực quan cho câu hỏi vì sao đang học bitmap lại chuyển sang danh sách.

#### `lec12-s05-07` — Hoàn thiện thuật toán hai con trỏ

**Mức thực hiện tốt đối với ví dụ cơ bản, một phần đối với khả năng vận dụng.**

Hình ba trạng thái vẫn là điểm mạnh nhất của phần này. Dòng dẫn về `data` và `clean` giúp sinh viên định vị bài toán tốt hơn.

Ví dụ hiện tại chỉ có hai lần so sánh. Sinh viên thấy một lần tiến cả hai con trỏ và một lần tiến con trỏ thứ nhất.

Đề xuất bổ sung tình huống tiến con trỏ thứ hai và giải lại truy vấn giảng viên bằng danh sách vẫn chưa được thực hiện.

#### `lec12-s05-08` — Bất biến và chi phí của phép trộn

**Mức thực hiện một phần, chưa thấy thay đổi đáng kể.**

Hai màu và dấu ngoặc phân biệt chi phí định vị với chi phí truyền dữ liệu vẫn hữu ích. Ví dụ 8,2 ms giúp kiểm tra được phép tính.

Các đề xuất chính còn thiếu gồm

- Giữ lại trạng thái con trỏ để giải thích bất biến.
- Nối chuyển động con trỏ với cận trên số lần so sánh.
- Viết đủ vế trái của bất đẳng thức.
- Minh họa quá trình định vị và truyền khối.
- Nêu điều kiện áp dụng công thức chi phí đọc đĩa.

Sinh viên vẫn phải tự thực hiện một bước chuyển khá lớn từ hình ở trang trước sang chứng minh và mô hình chi phí.

#### `lec12-s05-09` — Thuật toán truy vấn theo ngưỡng

**Chưa thực hiện đề xuất trọng tâm.**

Trang vẫn chỉ có đầu vào, đầu ra và hai trường hợp biên.

Chưa có ví dụ với ngưỡng trung gian, quy tắc chọn số hiệu, cách đếm số danh sách, chuyển động con trỏ, điều kiện dừng và giải thích tính đúng đắn.

Khoảng trống trên trang còn rất lớn, đủ để bổ sung một ví dụ có ý nghĩa mà vẫn giữ được phần phát biểu hiện tại.

**Đây tiếp tục là thiếu sót lớn nhất của toàn mạch.**

### 2.3. Mức thực hiện các đề xuất ở cấp độ toàn mạch

Ba đề xuất lớn của lần trước có thể đánh giá như sau.

- **Một bài toán xuyên suốt — `lec12-s05-00` đến `lec12-s05-04`.** Có tiến bộ về tính liên tục của dữ liệu nhờ câu thông báo xóa bản ghi. Câu hỏi dẫn dắt ở đầu mạch vẫn còn thiếu.
- **Hai cách biểu diễn cùng một tập kết quả — `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`.** Đã thực hiện tốt trong ví dụ tài liệu. Chưa nối trực tiếp với ví dụ giảng viên và mục tiêu giảm số khối cần đọc.
- **Kết thúc bằng một thuật toán mở rộng và hình tổng kết — `lec12-s05-09`.** Chưa thực hiện. Mạch vẫn dừng tại phát biểu bài toán.

---

## 3. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Hoàn thiện thuật toán truy vấn theo ngưỡng

**Trang `lec12-s05-09`.**

Nếu chỉ có thể sửa một trang trong lần tiếp theo, tôi đề nghị sửa trang này.

Sinh viên vừa học được một thuật toán hai con trỏ khá trực quan. Đây là thời điểm thuận lợi để mở rộng ý tưởng đó sang nhiều danh sách.

#### 3.1. Bắt đầu bằng một câu hỏi có thể tự giải

Đổi tiêu đề thành

> **Tài liệu nào chứa ít nhất hai trong ba từ khóa?**

Giữ ba tài liệu ở `lec12-s05-06`, bổ sung hai tài liệu.

- Tài liệu 1 chứa `data clean`.
- Tài liệu 2 chứa `data base`.
- Tài liệu 3 chứa `clean base`.
- Tài liệu 4 chỉ chứa `data`.
- Tài liệu 5 chứa `data clean base`.

Ba danh sách đảo tương ứng là

\[
\begin{aligned}
L(\mathrm{data})&=[1,2,4,5]\\
L(\mathrm{clean})&=[1,3,5]\\
L(\mathrm{base})&=[2,3,5].
\end{aligned}
\]

Việc bổ sung tài liệu 4 và 5 rất quan trọng. Ba tài liệu ban đầu đều chứa đúng hai từ khóa. Nếu chỉ dùng ba tài liệu ấy, truy vấn OR và truy vấn khớp ít nhất hai từ sẽ cho cùng kết quả, khiến sinh viên khó nhận ra tác dụng của ngưỡng.

#### 3.2. Hình đề xuất cho `lec12-s05-09`

Vẽ ba hàng danh sách ngang theo đúng phong cách hình hai con trỏ ở `lec12-s05-07`.

Mỗi hàng có một con trỏ. Bên phải đặt một ô lớn ghi số danh sách đang cùng chỉ vào số hiệu nhỏ nhất. Bên dưới đặt hàng kết quả tích lũy.

Dùng nền xanh cho những số đang được xét, nền xám cho những số đã đi qua. Đặt ký hiệu ✓ hoặc × cạnh ô đếm để thể hiện quyết định lấy hay loại.

Cho hình thay đổi qua năm trạng thái.

1. **Xét tài liệu 1.** Các con trỏ đang ở 1, 1, 2. Có hai danh sách khớp. Lấy 1 và tiến hai con trỏ đầu.
2. **Xét tài liệu 2.** Các con trỏ đang ở 2, 3, 2. Có hai danh sách khớp. Lấy 2 và tiến con trỏ thứ nhất, thứ ba.
3. **Xét tài liệu 3.** Các con trỏ đang ở 4, 3, 3. Có hai danh sách khớp. Lấy 3 và tiến hai con trỏ cuối.
4. **Xét tài liệu 4.** Các con trỏ đang ở 4, 5, 5. Chỉ một danh sách khớp. Loại 4 và vẫn tiến con trỏ thứ nhất.
5. **Xét tài liệu 5.** Cả ba con trỏ cùng ở 5. Có ba danh sách khớp. Lấy 5 và tiến cả ba.

Kết quả cuối cùng là

\[
\boxed{[1,2,3,5]}.
\]

Nên dành riêng một lượt bấm cho trạng thái thứ tư và hỏi

> Tài liệu 4 không đủ hai từ khóa. Ta có cần tiến con trỏ đang ở 4 không?

Đây là chỗ sinh viên dễ nhầm giữa quyết định đưa một số vào kết quả và quyết định di chuyển con trỏ.

#### 3.3. Rút ra thuật toán từ hình

Sau khi chạy ví dụ, mới đưa ra quy tắc tổng quát.

1. Đặt một con trỏ ở đầu mỗi danh sách.
2. Chọn số hiệu nhỏ nhất trong các đầu danh sách chưa hết.
3. Đếm số danh sách đang cùng chỉ vào số hiệu ấy.
4. Nếu số đếm đạt ngưỡng, đưa số hiệu vào kết quả.
5. Tiến tất cả con trỏ đang chỉ vào số hiệu vừa xét.
6. Lặp lại cho đến khi số danh sách chưa hết nhỏ hơn ngưỡng yêu cầu.

**Vì sao đúng?** Mọi danh sách đang đứng ở số lớn hơn đều không thể chứa số nhỏ nhất trong phần còn lại. Mỗi danh sách lại chứa một số hiệu nhiều nhất một lần. Vì vậy, số con trỏ cùng chỉ vào số nhỏ nhất cho biết chính xác số từ khóa mà tài liệu ấy chứa.

Đây chính là cách lập luận “bên kia đã tới 3” ở `lec12-s05-07`, nay được mở rộng cho nhiều danh sách.

#### 3.4. Cho sinh viên nhìn thấy vai trò của ngưỡng

Giữ nguyên ba danh sách và thay đổi \(k\).

\[
\begin{aligned}
k=1&\quad\longrightarrow\quad[1,2,3,4,5]\\
k=2&\quad\longrightarrow\quad[1,2,3,5]\\
k=3&\quad\longrightarrow\quad[5].
\end{aligned}
\]

Có thể vẽ năm ô tài liệu trên một hàng, bên dưới mỗi ô ghi số từ khóa khớp lần lượt là 2, 2, 2, 1, 3.

Khi tăng ngưỡng từ 1 lên 2 rồi lên 3, làm mờ những tài liệu bị loại.

Hình này cho sinh viên thấy ngay ba điều.

- OR là trường hợp ngưỡng thấp nhất.
- AND là trường hợp ngưỡng cao nhất.
- Tăng ngưỡng làm tập kết quả thu hẹp dần.

Nếu cần tách trang, nên dành một trang cho diễn biến thuật toán và một trang cho quy tắc tổng quát, tính đúng đắn cùng hai trường hợp biên.

### Ưu tiên 2 — Dùng một truy vấn xuyên suốt để nối hai loại chỉ mục

**Các trang `lec12-s05-00`, `lec12-s05-03`, `lec12-s05-05`, `lec12-s05-06`, `lec12-s05-07`.**

Sinh viên hiện có thể hiểu từng ví dụ riêng lẻ. Điều còn thiếu là một lần nhìn thấy cùng một bài toán được giải trọn vẹn bằng hai cách biểu diễn.

#### 3.5. Đặt vấn đề ở `lec12-s05-00`

Giữ câu dẫn hiện tại và bổ sung câu hỏi

> Có 12 giảng viên nằm trong 4 khối dữ liệu. Muốn đếm số người thuộc Comp. Sci. hoặc Physics và có lương từ 80 000, ta có cần đọc cả 4 khối không?

**Hình đề xuất.** Vẽ bốn hình chữ nhật xếp ngang, mỗi hình chứa ba số hiệu liên tiếp.

- Khối 1 chứa 1, 2, 3.
- Khối 2 chứa 4, 5, 6.
- Khối 3 chứa 7, 8, 9.
- Khối 4 chứa 10, 11, 12.

Ban đầu để cả bốn khối cùng màu, chưa tiết lộ đáp án.

Bên dưới hình ghi

> Tìm số hiệu phù hợp trước, rồi quyết định cần đọc những khối nào.

Sinh viên có một nhiệm vụ cụ thể để theo đuổi ngay từ đầu.

#### 3.6. Trả lời bằng hình ở `lec12-s05-03`

Dùng lại bốn hình chữ nhật của trang mở đầu, căn thẳng hàng với 12 cột bitmap.

- Khối 1 chứa 1, 2, 3, tô xám.
- Khối 2 chứa **4**, 5, **6**, tô xanh.
- Khối 3 chứa 7, 8, 9, tô xám.
- Khối 4 chứa 10, **11**, 12, tô xanh.

Kẻ ba đường nối từ ba bit 1 của hàng kết quả xuống các bản ghi tương ứng. Hai đường nối đầu cùng đi vào khối 2.

Đặt hai kết luận cạnh nhau.

> **Chỉ cần đếm**
> Có 3 bit 1. Đọc 0 khối của bảng gốc.

> **Cần lấy tên**
> Ba bản ghi nằm trong 2 khối. Đọc khối 2 và 4.

Ghi chú nhỏ rằng các con số trên chưa tính chi phí đọc chỉ mục.

Điểm sinh viên cần nhìn thấy là **ba bản ghi phù hợp chỉ nằm trong hai khối dữ liệu**. Đây chính là lý do đáng học phương pháp này trong một bài về tìm kiếm trên dữ liệu ngoài bộ nhớ.

#### 3.7. Chuyển cùng kết quả sang danh sách ở `lec12-s05-06`

Trước ví dụ tài liệu, dùng lại hàng kết quả của truy vấn (b), ở thời điểm trước khi xóa bản ghi 4.

\[
\underbrace{000101000010}_{12\ \text{vị trí}}
\quad\longleftrightarrow\quad
\underbrace{[4,6,11]}_{3\ \text{số hiệu}}.
\]

Vẽ 12 ô bit có số hiệu phía trên. Từ ba bit 1, nối xuống ba ô chứa 4, 6 và 11 của danh sách.

Đặt dưới hình hai câu ngắn.

> Bitmap ghi trạng thái của mọi vị trí.
> Danh sách chỉ ghi số hiệu của những vị trí được chọn.

Sau đó chuyển sang ví dụ `data`, `clean`, `base`.

Cần lưu ý đây là minh họa sự tương đương về thông tin. Với 12 vị trí, ba định danh 64 bit cần 192 bit, nhiều hơn bitmap 12 bit. Chi tiết này còn giúp kiểm tra xem sinh viên đã hiểu bất đẳng thức ở `lec12-s05-05` hay chưa.

#### 3.8. Giải lại truy vấn giảng viên ở `lec12-s05-07`

Giữ nguyên hình ba trạng thái hiện tại. Sau đó đưa ra bài tập ngắn với hai danh sách đã quen thuộc.

\[
\begin{aligned}
L_1&=[1,4,6,7,11]\\
L_2&=[2,4,6,9,11,12].
\end{aligned}
\]

Đây chính là hai hàng đầu vào của truy vấn (b) ở `lec12-s05-03`.

Diễn biến thuật toán như sau.

1. 1 nhỏ hơn 2, bỏ 1.
2. 4 lớn hơn 2, bỏ 2.
3. 4 bằng 4, lấy 4.
4. 6 bằng 6, lấy 6.
5. 7 nhỏ hơn 9, bỏ 7.
6. 11 lớn hơn 9, bỏ 9.
7. 11 bằng 11, lấy 11.
8. Danh sách thứ nhất hết, dừng.

Kết quả vẫn là \([4,6,11]\).

Ví dụ này đồng thời giúp sinh viên thực hành cả hai hướng tiến con trỏ, kiểm tra sự tương đương với AND trên bitmap và nhớ lại vì sao chỉ cần đọc khối 2 và 4.

### Ưu tiên 3 — Cho sinh viên nhìn thấy từ máy trước khi tính chi phí

**Các trang `lec12-s05-04`, `lec12-s05-05`.**

Trong một khoảng rất ngắn, sinh viên gặp bốn đơn vị khác nhau.

- Một bit biểu diễn trạng thái của một vị trí bản ghi.
- Một khối dữ liệu trong ví dụ chứa ba bản ghi.
- Một từ máy chứa 32 bit.
- Một định danh trong ví dụ dung lượng chiếm 64 bit.

Hai đơn vị đầu đã được minh họa tương đối rõ. Hai đơn vị sau chủ yếu xuất hiện trong công thức.

Đặc biệt, các đường dọc chia nhóm ba cột trong bảng bitmap có thể khiến sinh viên nhầm ranh giới khối dữ liệu với ranh giới từ máy.

Nên tách `lec12-s05-05` thành hai trang hoặc hai trạng thái trình chiếu độc lập.

#### 3.9. Phần A — Vì sao 10 000 vị trí chỉ cần 313 phép AND?

**Hình đề xuất thứ nhất.** Vẽ lại hai hàng bitmap đầu vào của truy vấn (b), mỗi hàng nằm trong một khung gồm 32 ô.

- 12 ô đầu chứa bit dữ liệu.
- 20 ô cuối tô xám, ghi “bit đệm”.
- Một dấu ngoặc bao toàn bộ 32 ô, ghi “1 từ máy”.
- Một dấu AND lớn nối hai hàng đầu vào với hàng kết quả.

Bên dưới ghi

> Một phép AND trên từ 32 bit xử lý đồng thời cả 12 vị trí trong ví dụ.

**Hình đề xuất thứ hai.** Minh họa bitmap dài 10 000 vị trí bằng các hộp liên tiếp.

- Từ 1 có 32 bit dữ liệu.
- Từ 2 có 32 bit dữ liệu.
- Dấu ba chấm.
- Từ 312 có 32 bit dữ liệu.
- Từ 313 có 16 bit dữ liệu và 16 bit đệm.

Sau khi sinh viên nhìn thấy từ cuối chưa đầy, đưa công thức

\[
10\,000=312\cdot32+16
\]

\[
\left\lceil\frac{10\,000}{32}\right\rceil=312+1=313.
\]

Với NOT, minh họa hai thao tác nối tiếp trên mỗi từ, một lần đảo bit và một lần AND với \(E\).

\[
313\ \text{lần đảo}+313\ \text{lần AND}=626.
\]

Ghi rõ trong cách cài đặt minh họa, các bit đệm của \(E\) được đặt bằng 0. Khi ấy sinh viên có thể giải thích vì sao phép đảo không tạo ra những bản ghi giả ngoài phạm vi dữ liệu.

#### 3.10. Phần B — Khi nào lưu danh sách gọn hơn?

Nên thay phần lớn các dòng tính bên phải `lec12-s05-05` bằng hai cặp thanh ngang cùng thang đo.

- Trường hợp 10 bản ghi khớp, bitmap dài 10 000 bit, danh sách dài 640 bit.
- Trường hợp 1 000 bản ghi khớp, bitmap dài 10 000 bit, danh sách dài 64 000 bit.

Hai thanh bitmap có chiều dài bằng nhau. Hai thanh danh sách thay đổi theo số bản ghi khớp.

Sau đó đặt câu hỏi

> Khi số bản ghi khớp tăng dần, đến đâu thì danh sách bắt đầu chiếm nhiều dung lượng hơn bitmap?

Lúc này đưa bất đẳng thức

\[
\underbrace{64m}_{\text{bit của danh sách}}
<
\underbrace{n_r}_{\text{bit của bitmap}}.
\]

Giữ hai phép tính sát ngưỡng vốn đã có trên trang.

\[
64\cdot156=9\,984<10\,000
\]

\[
64\cdot157=10\,048>10\,000.
\]

Hai phép tính này rất hữu ích vì giúp sinh viên tự kiểm tra quyết định lựa chọn biểu diễn.

Nên bổ sung một dòng về giả thiết của mô hình.

> So sánh dung lượng biểu diễn thô của một tập số hiệu, mỗi định danh 64 bit, chưa xét nén, phần đệm và chi phí quản lý cấu trúc.

Chi tiết này đặc biệt cần thiết khi đặt cạnh hình từ máy. Nếu lưu bitmap 10 000 vị trí trong 313 từ 32 bit thì vùng lưu trữ có 10 016 bit, trong đó 16 bit là phần đệm. Ngưỡng 156 trong ví dụ vẫn giữ nguyên, nhưng sinh viên cần hiểu vì sao hai con số 10 000 và 10 016 có thể cùng xuất hiện.

Kết thúc bằng một câu hỏi chuyển tiếp sang `lec12-s05-06`.

> Nếu một triệu tài liệu chỉ có mười tài liệu chứa một từ khóa hiếm, ta có thể lưu riêng mười số hiệu ấy như thế nào?

### Ưu tiên 4 — Xây dựng chứng minh và chi phí từ hình thuật toán

**Các trang `lec12-s05-07`, `lec12-s05-08`.**

Trang 07 đã tạo được một hình ảnh trực quan tốt. Sang trang 08, hình ấy biến mất và sinh viên phải tiếp nhận đồng thời bất biến, cận số lần so sánh và chi phí đọc đĩa.

Nên khai thác lại chính hình sinh viên vừa hiểu.

#### 3.11. Giải thích bất biến trên trạng thái con trỏ

Giữ lại khung thứ hai của `lec12-s05-07`, nơi hai con trỏ đang chỉ vào 2 và 3.

- Tô xám hai số 1 đã xử lý.
- Đặt kết quả \([1]\) ngay bên dưới.
- Vẽ một mũi tên từ số 3 hướng sang phải, ghi “phần còn lại đều từ 3 trở lên”.
- Gạch chéo số 2, ghi “không thể khớp”.

Sau đó phát biểu bất biến bằng hai câu.

> Mọi số chung trong phần đã xử lý đều đã được đưa vào kết quả.
>
> Mọi số bị bỏ qua đều không thể khớp với phần còn lại của danh sách kia.

Cách diễn đạt này giúp sinh viên hiểu trực tiếp lý do thuật toán không bỏ sót kết quả, đồng thời tránh sự lúng túng với cụm “hai số đang chỉ” khi một danh sách đã hết.

Có thể trình bày chứng minh bằng ba bước ngắn.

1. Ban đầu chưa xử lý phần tử nào nên chưa bỏ sót kết quả.
2. Mỗi bước hoặc xuất một số chung, hoặc loại một số chắc chắn không thể khớp.
3. Khi một danh sách hết, không còn khả năng tìm thêm số chung.

#### 3.12. Đếm số lần so sánh từ chuyển động con trỏ

Dùng bốn ô của hai danh sách trong ví dụ hiện tại.

Mỗi khi con trỏ đi qua một ô, tô xám ô đó.

- Lần so sánh thứ nhất làm hai con trỏ cùng tiến, hai ô đã được xử lý.
- Lần so sánh thứ hai làm một con trỏ tiến, thêm một ô được xử lý.
- Một danh sách đã hết, còn một ô chưa cần đi qua.

Đặt ngay dưới hình câu giải thích

> Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Mỗi con trỏ chỉ đi qua từng phần tử một lần.

Sau đó viết đầy đủ hai vế của công thức.

\[
C_{\text{so sánh}}\leq |L_1|+|L_2|.
\]

Với ví dụ hiện tại,

\[
C_{\text{so sánh}}=2\leq 2+2.
\]

Cách này giúp sinh viên phân biệt số phép so sánh thực tế với cận trên của số phép so sánh.

#### 3.13. Minh họa chi phí đọc đĩa bằng thanh thời gian

Giữ hai màu đang có trên `lec12-s05-08` và gắn chúng với các thao tác cụ thể.

Vẽ một thanh thời gian gồm bốn đoạn.

1. Định vị danh sách thứ nhất, 4 ms.
2. Truyền một khối, 0,1 ms.
3. Định vị danh sách thứ hai, 4 ms.
4. Truyền một khối, 0,1 ms.

Hai đoạn định vị màu xanh. Hai đoạn truyền dữ liệu màu cam.

Bên dưới đặt công thức hiện có với chú thích trực tiếp.

\[
\underbrace{2t_S}_{\text{hai lần định vị}}
+\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}.
\]

Nên ghi rõ mô hình đang giả sử hai danh sách chưa có trong bộ nhớ, mỗi danh sách nằm trong một vùng liên tiếp, được đọc trọn trong một lượt và chưa tính chi phí lấy tài liệu kết quả.

Điều kiện đọc trọn một lượt cần được nêu rõ. Nếu hai danh sách được đọc xen kẽ thành nhiều đoạn trên cùng một đĩa, số lần định vị có thể tăng. Nếu thuật toán dừng sớm và chỉ đọc khi cần, số khối thực sự truyền có thể giảm.

Kết luận đáng làm nổi nhất là

> Trong 8,2 ms đọc hai danh sách, riêng thời gian định vị đã chiếm 8 ms, gần 98%.

Đây là một kết luận có giá trị đối với bài giảng về dữ liệu ngoài bộ nhớ. Sinh viên sẽ hiểu vì sao một thuật toán chỉ thực hiện hai lần so sánh vẫn có thể phải trả chi phí đáng kể để đưa dữ liệu vào bộ nhớ.

---

## 4. Những chỉnh sửa nhỏ có thể nâng chất lượng ngay trên từng trang

### 4.1. `lec12-s05-01` — Giải thích một bit bằng một bản ghi thật

Bổ sung ba bản ghi minh họa phía trên bitmap.

- Bản ghi 2 thuộc Finance, lương khác 80 000.
- Bản ghi 9 là Singh, thuộc Finance, lương 80 000.
- Bản ghi 12 thuộc khoa khác, lương 80 000.

Nối hai thuộc tính của Singh xuống hai bit 1 cùng cột 9.

Đặt ngay cạnh hình

\[
A=\text{khoa},\qquad a=\mathrm{Finance},\qquad j=9.
\]

\[
B_{\mathrm{Finance}}[9]=1.
\]

> Bit thứ 9 bằng 1 vì Singh còn trong bảng và thuộc khoa Finance.

Sau khi sinh viên đã hiểu ví dụ cụ thể, mới hiện định nghĩa tổng quát.

Ngoài ra, nên dùng nét mảnh cho ranh giới khối và nền màu cho cột đang xét. Trên ảnh hiện tại, các đường dọc có nhiều độ đậm khác nhau và chưa có chú thích, khiến sinh viên phải tự đoán ý nghĩa.

### 4.2. `lec12-s05-02` — Phát biểu đầy đủ ba truy vấn

Dành một vùng nhỏ phía trên bảng cho ba câu hỏi.

- **(a)** Ai thuộc Comp. Sci. hoặc Physics?
- **(b)** Trong số đó, bao nhiêu người có lương từ 80 000?
- **(c)** Sau khi xóa bản ghi 4, còn bao nhiêu người không thuộc Comp. Sci.?

Trang 02 giải (a) và đặt câu hỏi (b). Trang 03 giải (b). Trang 04 giải (c).

Trong hàng OR, dùng nền xanh nhạt cho các vị trí 1, 7, 11 lấy từ Comp. Sci. và nền cam nhạt cho các vị trí 4, 6 lấy từ Physics. Cuối hàng ghi **5 người**.

Có một hạn chế nhỏ trong ví dụ OR hiện tại. Hai khoa không có bản ghi chung, nên sinh viên có thể hiểu nhầm OR là cộng hai hàng bit.

Khắc phục bằng một câu hỏi ngắn quay lại `lec12-s05-01`.

> Nếu dùng OR giữa Finance và lương đúng 80 000, bit thứ 9 sẽ bằng bao nhiêu?

Cột 9 có hai bit 1 nhưng kết quả OR vẫn bằng 1. Một câu hỏi này đủ để làm rõ sự khác biệt.

Với hàng lương, tiếp tục giữ chú thích “lập sẵn” và bổ sung một dòng giải thích rằng có thể tạo bitmap theo ngưỡng bằng cách OR các bitmap của những mức lương từ 80 000 trở lên.

### 4.3. `lec12-s05-04` — Đưa nguyên nhân lên trước kết quả

Nên giữ câu thông báo xóa bản ghi vừa được bổ sung và chuyển lên phần đầu trang.

Có thể đổi tiêu đề thành

> **Vì sao đảo bit lại đếm thừa một người?**

Mở đầu bằng câu

> Sau truy vấn (b), xóa bản ghi 4. Bảng vẫn có 12 vị trí, trong đó 11 vị trí còn bản ghi.

Đề xuất thứ tự xuất hiện của hình.

1. Hàng Comp. Sci.
2. Hàng bù và kết quả 9.
3. Câu hỏi vị trí nào đang bị tính thừa.
4. Hàng \(E\) và cột 4 được làm nổi.
5. Hàng kết quả cuối cùng 8.

Hình cột 4 hiện tại đã rất tốt. Nên tận dụng chính bốn giá trị theo chiều dọc của cột này để giải thích từng bước.

\[
\underbrace{0}_{\text{không thuộc khoa}}
\quad\longrightarrow\quad
\underbrace{1}_{\text{sau khi đảo}}
\quad\longrightarrow\quad
\underbrace{0}_{\text{đã xóa}}
\quad\longrightarrow\quad
\underbrace{0}_{\text{loại}}.
\]

Định nghĩa đầy đủ bitmap tồn tại bằng cả hai trường hợp.

\[
E[j]=
\begin{cases}
1 & \text{nếu vị trí }j\text{ còn bản ghi},\\
0 & \text{nếu vị trí }j\text{ đã bị xóa hoặc để trống}.
\end{cases}
\]

Đồng thời thống nhất ký hiệu \(n_r\) giữa `lec12-s05-01`, `lec12-s05-04` và `lec12-s05-05`. Nếu \(n_r\) đã được dùng ở phần trước với nghĩa số bản ghi hiện có, nên dùng một ký hiệu riêng cho chiều dài bitmap.

### 4.4. `lec12-s05-06` — Giải thích vì sao gọi là chỉ mục đảo

Hình hiện tại đã làm nổi khá tốt từ `data`. Chỉ cần thêm hai mũi tên có nhãn để sinh viên nhận ra hai chiều tra cứu.

- Từ tài liệu 1 đi đến các từ `data`, `clean`.
- Từ `data` đi đến các tài liệu 1 và 2.

Bên dưới ghi

> Đảo chiều tra cứu từ “Tài liệu chứa những từ nào?” thành “Từ này có trong những tài liệu nào?”.

Nên bổ sung một ví dụ rất nhỏ.

> Nếu tài liệu 1 chứa `data data clean`, danh sách của `data` vẫn là \([1,2]\).

Ví dụ này giải thích được yêu cầu tăng nghiêm ngặt, đồng thời chuẩn bị cho thuật toán ở `lec12-s05-09`. Mỗi tài liệu chỉ được tính một lần cho mỗi từ khóa.

Một cải thiện nhỏ khác là đặt cả ba bit của \(B_{\mathrm{data}}\) trong ba ô có kích thước bằng nhau, đánh số 1, 2, 3 ở phía trên và chỉ tô nền hai ô đầu. Hiện tại hai bit 1 được đóng khung còn bit 0 đứng ngoài, khiến cấu trúc ba vị trí chưa thật cân đối.

### 4.5. `lec12-s05-07` — Hoàn thiện trang đang làm tốt nhất

Nên giữ nguyên hình ba trạng thái và phép đối chiếu AND với giao danh sách.

Đổi dòng dẫn thành câu hỏi

> Tài liệu nào chứa đồng thời `data` và `clean`?

Có thể đặt hai mũi tên từ kết quả \(100\) và \([1]\) cùng hướng xuống dòng **Tài liệu 1**.

Bổ sung điều kiện dừng vào phần quy tắc ở góc trên bên phải để đồng bộ với khung hình thứ ba.

1. Hai số bằng nhau, xuất số đó và tiến cả hai con trỏ.
2. Hai số khác nhau, tiến con trỏ ở số nhỏ hơn.
3. Một danh sách hết, dừng.

Nếu sử dụng trình chiếu từng bước, nên cho sinh viên dự đoán hành động tiếp theo trước khi hiện khung 2 và khung 3.

Đặc biệt, có thể che tạm hai biểu thức kết quả ở phía trên cho đến khi thuật toán chạy xong. Như vậy sinh viên có cơ hội tự tìm kết quả rồi dùng phép AND để kiểm tra.

---

## 5. Đề xuất tổ chức lại toàn mạch

Thứ tự kiến thức hiện tại tương đối hợp lý. Tôi đề nghị giữ trình tự bitmap, danh sách đảo, giao danh sách và truy vấn nhiều từ khóa.

Phần cần cải thiện là câu hỏi dẫn dắt, cách tái sử dụng ví dụ và điểm kết thúc của từng chặng.

### Chặng 1 — Có cần đọc cả bảng không?

**`lec12-s05-00` đến `lec12-s05-03`.**

Đặt bài toán bốn khối dữ liệu, lập bitmap từ một số bản ghi cụ thể, kết hợp điều kiện và chỉ ra số khối cần đọc.

Kết luận sinh viên cần tự nói được

> Ba bản ghi khớp chỉ nằm trong hai khối. Nếu chỉ cần đếm, em có thể trả lời từ chỉ mục.

### Chặng 2 — Máy tính xử lý các bit như thế nào?

**`lec12-s05-04`, `lec12-s05-05`.**

Xử lý vị trí đã xóa, minh họa từ máy, đếm phép toán, sau đó đặt vấn đề dung lượng khi bitmap có rất ít bit 1.

Kết luận sinh viên cần tự nói được

> Một phép toán trên từ máy xử lý nhiều vị trí cùng lúc. Khi chỉ có vài vị trí được chọn, lưu riêng số hiệu của chúng có thể gọn hơn.

### Chặng 3 — Chỉ lưu những số hiệu phù hợp

**`lec12-s05-06` đến `lec12-s05-08`.**

Chuyển kết quả bitmap sang danh sách, giải thích chỉ mục đảo, chạy thuật toán hai con trỏ, chứng minh tính đúng đắn bằng hình và tính chi phí đọc danh sách.

Kết luận sinh viên cần tự nói được

> Vì hai danh sách đã tăng dần, khi hai số khác nhau em có thể bỏ số nhỏ hơn mà không làm mất kết quả.

### Chặng 4 — Nếu chỉ cần khớp một phần các điều kiện thì sao?

**`lec12-s05-09`.**

Mở rộng hai con trỏ thành nhiều con trỏ, đếm số danh sách cùng chứa định danh nhỏ nhất và thay đổi ngưỡng để nhận lại OR và AND.

Kết luận sinh viên cần tự nói được

> Em đếm xem có bao nhiêu danh sách cùng chứa số hiệu đang xét. Đủ ngưỡng thì lấy, sau đó tiến tất cả các con trỏ đang ở số ấy.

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

Câu hỏi kiểm tra cuối mạch có thể là

> Có một triệu tài liệu nhưng chỉ mười tài liệu chứa một từ khóa hiếm. Em sẽ biểu diễn tập kết quả bằng cách nào để tiết kiệm dung lượng? Nếu cần tìm tài liệu chứa đồng thời hai từ khóa hiếm, em sẽ kết hợp hai tập kết quả ra sao?

Câu hỏi này kiểm tra được khả năng lựa chọn biểu diễn, giải thích bằng số liệu và vận dụng thuật toán.

---

## 6. Kết luận và chấm điểm

**Bản sửa đã khắc phục được một điểm đứt mạch cụ thể ở `lec12-s05-04`. Tuy nhiên, mức cải thiện của toàn phần còn nhỏ so với những đề xuất trọng tâm trong lần nhận xét trước.**

Tôi đã kiểm tra các hàng bitmap, kết quả AND, OR, phép phủ định, phép giao danh sách và những phép tính chi phí. Các kết quả số đều nhất quán với mô hình trình bày.

Điểm mạnh của phần này là sinh viên có thể tự tính lại phần lớn các ví dụ. Hình thuật toán hai con trỏ ở `lec12-s05-07` đặc biệt hiệu quả và nên được dùng làm mẫu cho những trang thuật toán khác.

Điểm hạn chế lớn nhất là sự chênh lệch giữa mức độ trực quan của các trang. Sinh viên có thể tự chạy thuật toán ở trang 07, phải tự bổ sung nhiều bước suy luận ở trang 08 và chỉ biết yêu cầu bài toán ở trang 09.

Ba việc nên ưu tiên trong lần sửa tiếp theo, theo thứ tự, gồm

1. **`lec12-s05-09`** — Cho sinh viên nhìn thấy và tự chạy được thuật toán truy vấn theo ngưỡng.
2. **`lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`** — Dùng cùng một truy vấn để nối mục tiêu giảm số khối cần đọc với hai cách biểu diễn tập số hiệu.
3. **`lec12-s05-05`, `lec12-s05-08`** — Xây dựng công thức từ hình từ máy, chuyển động con trỏ và quá trình đọc khối.

So với lần nhận xét trước, tôi tăng điểm **Mạch dẫn dắt** từ 8 lên 8,5 nhờ việc làm rõ sự kiện xóa bản ghi và bổ sung câu dẫn cho bài toán giao danh sách. Các tiêu chí khác chưa có đủ thay đổi thực chất để tăng điểm.

Ba tiêu chí có điều kiện đạt từ 9 điểm vẫn chưa vượt ngưỡng vì mục *Kể lại như sinh viên* còn những khoảng trống về cách chạy thuật toán, cách hình thành biểu diễn và điều kiện áp dụng công thức.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

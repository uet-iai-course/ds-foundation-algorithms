# Nhận xét của Codex: mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-zz-codex-frozen.html` tại `c1bf9a0` cộng thay đổi chưa commit; 11 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach5-2026-12-21-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bitmap Index và chỉ mục đảo" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Mạch 5. Bitmap Index và chỉ mục đảo

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em muốn tìm những bản ghi thỏa mãn đồng thời nhiều điều kiện hoặc những tài liệu chứa đủ các từ khóa được hỏi. Vì đọc dữ liệu từ đĩa mất thời gian, em muốn xác định trước những bản ghi phù hợp để chỉ đọc các khối cần thiết, thậm chí có thể trả lời câu hỏi đếm mà không cần đọc bảng gốc. Phần này đi từ cách đánh dấu các vị trí bằng bitmap, sang cách lưu riêng những số hiệu phù hợp bằng danh sách đảo, rồi từ tìm phần tử chung của hai danh sách đến tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước.

### 1.2. Các phương pháp và thuật toán

#### A. Lập chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng.** Với mỗi giá trị của một thuộc tính, em lập một hàng bit cho biết những bản ghi nào mang giá trị ấy.

Em thực hiện như sau.

1. Đánh số các bản ghi liên tiếp, trong ví dụ là từ 1 đến 12.
2. Chọn một thuộc tính và một giá trị, chẳng hạn khoa Finance.
3. Tạo một hàng gồm 12 vị trí.
4. Ghi 1 vào những vị trí còn bản ghi và thuộc khoa Finance, ghi 0 vào những vị trí còn lại.
5. Làm tương tự với từng giá trị khác của thuộc tính.

Nhìn vào hàng Finance, em biết bản ghi 2 và 9 thuộc khoa này. Nhìn vào hàng lương đúng 80 000, em biết bản ghi 9 và 12 có mức lương ấy.

Ở phần băm trước đó, em tìm thùng chứa những bản ghi có giá trị cần tìm. Bây giờ em có thể nhìn vào một hàng bit để biết ngay những vị trí nào thỏa mãn điều kiện, rồi kết hợp hàng ấy với hàng khác.

Em hiểu quy tắc lập bitmap. Tuy nhiên, việc đối chiếu trực tiếp các giá trị khoa và lương của từng giảng viên trong bảng gốc với các bit được tạo ra **không rút ra được từ trang chiếu** (`lec12-s05-01`). Em chủ yếu được xem kết quả đã lập.

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01`, `lec12-s05-02`, `lec12-s05-03`

**Ý tưởng.** Vì các hàng bitmap sử dụng cùng thứ tự bản ghi, em chỉ cần kết hợp những bit nằm cùng cột.

Với câu hỏi ai thuộc Finance và có lương đúng 80 000:

1. Em lấy hàng Finance, có hai vị trí 2 và 9.
2. Em lấy hàng lương đúng 80 000, có hai vị trí 9 và 12.
3. Em giữ những cột mà cả hai hàng đều đánh dấu.
4. Chỉ còn vị trí 9, ứng với Singh.

Với câu hỏi phức tạp hơn:

1. Em lấy những người thuộc Comp. Sci., gồm 1, 7 và 11.
2. Em lấy những người thuộc Physics, gồm 4 và 6.
3. Em giữ những người thuộc ít nhất một trong hai khoa, được năm người.
4. Em lấy hàng đã lập sẵn cho những người có lương từ 80 000.
5. Em giữ những người vừa thuộc một trong hai khoa trên, vừa đạt mức lương yêu cầu.
6. Còn lại ba người ở vị trí 4, 6 và 11.

Nếu chỉ cần đếm, em đếm ba bit 1 trên hàng kết quả. Nếu cần lấy tên, em thấy bản ghi 4 và 6 cùng ở khối 2, bản ghi 11 ở khối 4, nên chỉ cần đọc hai khối đó của bảng gốc.

So với bước lập bitmap, bây giờ em đã biết cách trả lời câu hỏi gồm nhiều điều kiện và dùng kết quả để quyết định đọc dữ liệu nào.

Cách tạo hàng lương từ 80 000 từ các bitmap ứng với từng mức lương **không rút ra được từ trang chiếu** (`lec12-s05-02`). Em được cho biết hàng này đã lập sẵn.

#### C. Phủ định bằng NOT và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng.** Để tìm những người không thuộc một khoa, em đảo hàng bit của khoa đó rồi loại những vị trí không còn bản ghi.

1. Sau truy vấn trước, bản ghi 4 bị xóa.
2. Em lấy hàng đánh dấu những người thuộc Comp. Sci.
3. Em đổi tất cả bit 0 thành 1 và bit 1 thành 0.
4. Em đếm được chín vị trí mang bit 1.
5. Em kiểm tra các vị trí ấy với hàng đánh dấu bản ghi còn tồn tại.
6. Vị trí 4 đã bị xóa nên bị loại, còn tám người.

Em hiểu vì sao chỉ đảo bit có thể đếm thừa. Một vị trí không chứa người thuộc Comp. Sci. có thể là vị trí chẳng còn người nào.

So với AND và OR ở các trang trước, phép phủ định cần thêm thông tin về những vị trí hợp lệ.

**Đây là ví dụ em có thể tự giải thích tốt nhất trong phần bitmap.** Nhìn dọc cột 4 là em thấy ngay nguyên nhân của sự khác biệt giữa 9 và 8.

#### D. Thực hiện phép toán bitmap theo từ máy — `lec12-s05-04`, `lec12-s05-05`

**Ý tưởng.** Máy tính có thể xử lý đồng thời nhiều vị trí bitmap trong một phép toán.

1. Chia mỗi hàng bitmap thành những nhóm vừa với một từ máy.
2. Lấy hai nhóm tương ứng của hai bitmap.
3. Thực hiện AND hoặc OR trên cả nhóm.
4. Nếu cần phủ định, đảo cả nhóm rồi kết hợp với nhóm tương ứng của bitmap tồn tại.
5. Tiếp tục đến hết các nhóm.

Trước đây em xét từng cột bằng mắt. Bây giờ em hiểu rằng máy tính có thể xử lý nhiều cột cùng lúc nên cần ít phép toán hơn số vị trí.

Em thấy ví dụ 12 vị trí nằm trong một từ máy 32 bit và hàng đánh dấu tồn tại có thêm 20 bit 0. Em có thể suy ra những bit này giúp loại các vị trí dư khi thực hiện phép phủ định.

Tuy nhiên, hình ảnh cụ thể của hai từ máy đầu vào và từ máy kết quả, cũng như cách phân biệt ranh giới từ máy với các đường chia khối dữ liệu, **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-05`).

#### E. Lưu danh sách định danh và lập chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng.** Nếu chỉ có ít vị trí được đánh dấu, em có thể lưu riêng số hiệu của chúng theo thứ tự tăng dần.

Đối với tài liệu, em thực hiện như sau.

1. Chọn một từ, chẳng hạn `data`.
2. Xem những tài liệu nào chứa từ đó.
3. Ghi lại số hiệu các tài liệu ấy theo thứ tự tăng, mỗi số hiệu xuất hiện một lần.
4. Làm tương tự với những từ còn lại.
5. Khi cần tìm tài liệu chứa một từ, em tra danh sách của từ ấy.

Trong ví dụ, `data` có trong tài liệu 1 và 2, `clean` có trong tài liệu 1 và 3, còn `base` có trong tài liệu 2 và 3.

Em nhận ra hai cách biểu diễn cùng một tập tài liệu. Bitmap của `data` dành ba vị trí cho cả ba tài liệu. Danh sách của `data` chỉ ghi hai số hiệu phù hợp.

Từ phép tính dung lượng ở trang trước, em hiểu rằng khi rất ít tài liệu chứa một từ khóa, cách lưu danh sách có thể tiết kiệm dung lượng.

Em tự chuyển được ba bit kết quả của truy vấn giảng viên thành danh sách 4, 6, 11. Tuy nhiên, một ví dụ hoàn chỉnh giải lại truy vấn giảng viên bằng danh sách rồi quyết định đọc khối nào **không rút ra được từ trang chiếu** (`lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`).

#### F. Giao hai danh sách đảo bằng hai con trỏ — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng.** Vì cả hai danh sách đều tăng dần, em có thể tìm những số chung bằng cách cho hai con trỏ tiến về phía trước.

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

**Đây là thuật toán em có thể tự chạy lại rõ ràng nhất trong cả mạch.** Em nhìn được trạng thái trước khi so, quyết định tiếp theo và kết quả đã tích lũy.

#### G. Tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước — `lec12-s05-09`

**Ý tưởng.** Em đếm xem mỗi tài liệu xuất hiện trong bao nhiêu danh sách từ khóa rồi giữ những tài liệu đạt ngưỡng yêu cầu.

Quay lại ba tài liệu đã học:

1. Tài liệu 1 chứa `data` và `clean`, được hai từ.
2. Tài liệu 2 chứa `data` và `base`, được hai từ.
3. Tài liệu 3 chứa `clean` và `base`, cũng được hai từ.
4. Nếu yêu cầu ít nhất hai từ, em lấy cả ba tài liệu.
5. Nếu yêu cầu đủ ba từ, em không lấy tài liệu nào.

Nếu chỉ yêu cầu một từ thì đây là OR. Nếu yêu cầu tất cả các từ thì đây là AND.

So với phép giao hai danh sách, bây giờ em được phép chấp nhận những tài liệu chỉ khớp một phần các điều kiện.

#### H. Trộn lần lượt vào danh sách đếm — `lec12-s05-10`

**Ý tưởng.** Em giữ một danh sách gồm số hiệu tài liệu và số từ đã khớp, rồi cập nhật danh sách này sau mỗi từ khóa.

Em đọc được quá trình trên hình như sau.

1. Bắt đầu với `data`. Tài liệu 1 và tài liệu 2 đều có số đếm là một.
2. Thêm `clean`. Tài liệu 1 đã có nên tăng số đếm lên hai.
3. Tài liệu 2 không có trong danh sách `clean`, nên em giữ số đếm cũ là một.
4. Tài liệu 3 xuất hiện lần đầu. Em thêm tài liệu 3 với số đếm là một. Hình cho biết danh sách `data` đã hết nên có thể chép phần còn lại.
5. Thêm `base`. Tài liệu 2 và 3 đều được tăng số đếm lên hai. Tài liệu 1 giữ nguyên.
6. Sau khi xét đủ ba từ, cả ba tài liệu đều đạt ngưỡng hai nên em xuất cả ba.

Em hiểu tại sao phải giữ lại những tài liệu mới khớp một từ. Chẳng hạn, sau khi xét `data` và `clean`, tài liệu 2 chưa đủ hai từ nhưng sẽ đạt yêu cầu sau khi xét thêm `base`.

Đây là điểm khác quan trọng so với phép giao vừa học. Khi tìm giao, em có thể loại một số hiệu không xuất hiện ở cả hai danh sách. Khi trộn để đếm, em còn phải giữ những số hiệu riêng để có thể cộng thêm ở các lượt sau.

Tuy nhiên, nếu được cho hai danh sách mới để tự trộn, em còn phải đoán một số quy tắc:

- Nếu số hiệu trong danh sách mới nhỏ hơn số hiệu đang xét trong danh sách đếm, em phải làm gì?
- Khi danh sách mới hết trước, em xử lý phần còn lại của danh sách đếm thế nào?
- Hai lần so sánh ở lượt thêm `clean` và ba lần ở lượt thêm `base` cụ thể là những cặp số nào?
- Vì sao sau mỗi lượt, số đếm luôn phản ánh đúng số từ khóa đã xét?

Quy trình tổng quát đủ để em tự lập trình và lập luận về tính đúng đắn của nó **không rút ra được từ trang chiếu** (`lec12-s05-10`).

### 1.3. Các công thức chính

#### A. Định nghĩa bitmap — `lec12-s05-01`

Với \(B_a[j]\), em hiểu:

- \(A\) là thuộc tính đang xét, chẳng hạn khoa.
- \(a\) là một giá trị của thuộc tính đó, chẳng hạn Finance.
- \(B_a\) là hàng bitmap ứng với giá trị ấy.
- \(j\) là số thứ tự của bản ghi.
- \(n_r\) là số bản ghi được đánh số lúc lập bitmap.

Bit thứ \(j\) bằng 1 khi bản ghi còn tồn tại và có giá trị thuộc tính đang xét.

Trong ví dụ,

\[
B_{\mathrm{Finance}}[9]=1,\qquad B_{80\,000}[9]=1.
\]

Em đọc được rằng Singh vừa thuộc Finance, vừa có lương đúng 80 000. Vì vậy, vị trí 9 được giữ lại khi thực hiện AND.

Tập hợp các bitmap ứng với các giá trị của thuộc tính tạo thành chỉ mục bitmap.

#### B. Kết hợp điều kiện, đếm và phủ định — `lec12-s05-02` đến `lec12-s05-04`

Cột \(\Sigma\) cho biết số bit 1 trong hàng, tức số vị trí được đánh dấu.

- OR giữa hai khoa cho năm vị trí.
- AND thêm điều kiện lương cho ba vị trí.
- Đảo hàng Comp. Sci. cho chín vị trí.
- Loại vị trí đã xóa còn tám vị trí.

Với \(E[4]=0\), em biết bản ghi 4 không còn tồn tại.

Phép phủ định được thực hiện bằng

\[
(\neg B_a)\mathbin{\mathrm{AND}}E.
\]

Phần đầu đảo trạng thái của các bit. Phần sau chỉ cho phép những vị trí còn bản ghi đi vào kết quả.

Sau khi xóa bản ghi 4, em thấy vẫn còn 12 cột nhưng chỉ còn 11 bản ghi. Trang tiếp theo vẫn dùng 12 làm độ dài bitmap.

Quy ước tổng quát về việc \(n_r\) biểu thị số vị trí của bitmap hay số bản ghi hiện còn **không rút ra được từ trang chiếu** (`lec12-s05-01`, `lec12-s05-04`, `lec12-s05-05`). Trong các mạch trước, em đã học \(n_r\) là số bản ghi.

#### C. Số phép toán trên bitmap — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em lấy số vị trí cần xử lý chia cho số bit trong một từ máy. Em làm tròn lên vì nhóm cuối chưa đầy vẫn cần được xử lý.

Với từ máy 32 bit:

- 12 vị trí cần một từ máy, còn 20 bit dư.
- 10 000 vị trí có 312 từ đầy và dư 16 vị trí, nên cần 313 từ máy.

Mỗi phép AND hoặc OR giữa hai bitmap cần một phép toán cho mỗi từ.

\[
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Hệ số 2 xuất hiện vì phép phủ định gồm hai thao tác trên mỗi từ, một lần đảo bit và một lần AND với bitmap tồn tại.

Vì vậy, với 10 000 vị trí, em cần 626 phép toán để thực hiện phủ định theo mô hình trên trang.

Em dùng công thức này để ước lượng lượng công việc tính toán trên các bitmap.

#### D. Dung lượng bitmap và danh sách — `lec12-s05-05`

\[
64m<n_r.
\]

- \(m\) là số bản ghi khớp.
- 64 là số bit để lưu một định danh.
- \(64m\) là số bit cần để lưu danh sách các định danh khớp.
- \(n_r\) là số bit của bitmap theo cách tính trên trang.

Em so sánh hai đại lượng để chọn cách biểu diễn gọn hơn.

Với 10 000 vị trí:

- 156 định danh chiếm 9 984 bit, ít hơn bitmap.
- 157 định danh chiếm 10 048 bit, nhiều hơn bitmap.
- Khi chỉ có 10 định danh, danh sách chiếm 640 bit.
- Khi có 1 000 định danh, danh sách chiếm 64 000 bit.

Em hiểu rằng số bản ghi khớp càng ít thì danh sách càng có lợi về dung lượng.

Tuy nhiên, việc so sánh có tính phần đệm của từ máy, nén và các thông tin quản lý cấu trúc hay không **không rút ra được từ trang chiếu** (`lec12-s05-05`).

#### E. Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\[
L(\mathrm{data})=[1,2],\qquad B_{\mathrm{data}}=110.
\]

Ở cách viết thứ nhất, em đọc trực tiếp hai số hiệu tài liệu chứa `data`. Ở cách viết thứ hai, em nhìn hai bit 1 rồi lấy số thứ tự của chúng.

Tương tự, `clean` có trong tài liệu 1 và 3, `base` có trong tài liệu 2 và 3.

\[
110\ \mathrm{AND}\ 101=100,\qquad
[1,2]\cap[1,3]=[1].
\]

Ở cách thứ nhất, em kết hợp các bit cùng vị trí. Ở cách thứ hai, em tìm số hiệu xuất hiện trong cả hai danh sách.

Cả hai kết quả đều chỉ tài liệu 1. Em có thể dùng phép tính bitmap để kiểm tra phép giao danh sách.

#### F. Bất biến và số lần so sánh — `lec12-s05-08`

Em hiểu rằng những số đã đi qua đều nhỏ hơn hai số đang được chỉ và các số chung đã đi qua đều đã được ghi vào kết quả.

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

Em dùng cận này để ước lượng số lần so sánh khi xử lý những danh sách dài hơn.

Cách phát biểu bất biến khi một danh sách đã hết và lập luận chứng minh từng bước rằng bất biến luôn được duy trì **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### G. Chi phí đọc hai danh sách — `lec12-s05-08`

\[
2t_S+(b_1+b_2)t_T.
\]

Từ mô hình I/O đã học ở các mạch trước, em hiểu:

- \(t_S\) là thời gian cho một lần định vị.
- Hệ số 2 ứng với hai danh sách, mỗi danh sách cần một lần định vị theo mô hình đang xét.
- \(b_1,b_2\) là số khối của từng danh sách.
- \(t_T\) là thời gian truyền một khối.
- Tổng số khối nhân với thời gian truyền một khối cho biết tổng thời gian truyền dữ liệu.

Trong ví dụ, mỗi danh sách chiếm một khối.

\[
2\cdot4+2\cdot0{,}1=8{,}2\ \mathrm{ms}.
\]

Em dùng kết quả để ước lượng thời gian đưa hai danh sách vào bộ nhớ.

Trang cho biết các khối của mỗi danh sách nằm liền nhau. Tuy nhiên, cách tổ chức việc đọc để chỉ cần hai lần định vị khi hai danh sách dài và được duyệt xen kẽ, cũng như phạm vi chi phí đã tính, **không rút ra được từ trang chiếu** (`lec12-s05-08`).

#### H. Truy vấn theo ngưỡng — `lec12-s05-09`

\[
\underbrace{\left|\{i:u\in L(x_i)\}\right|}_{c(u)}\geq k.
\]

Em hiểu từng thành phần như sau.

- \(q\) là số từ khóa được hỏi.
- \(x_i\) là từ khóa thứ \(i\).
- \(L(x_i)\) là danh sách tài liệu chứa từ khóa đó.
- \(u\) là số hiệu tài liệu đang xét.
- Tập hợp trong dấu ngoặc chứa các chỉ số từ khóa mà tài liệu ấy thỏa mãn.
- Hai dấu gạch đứng yêu cầu đếm số phần tử của tập hợp.
- \(c(u)\) là số từ khóa khớp với tài liệu.
- \(k\) là số từ khóa tối thiểu để tài liệu được chọn.

Em dùng kết quả đếm để quyết định giữ hay loại tài liệu.

\[
c(1)=c(2)=c(3)=2.
\]

Em kiểm tra lại được rằng mỗi tài liệu chứa đúng hai trong ba từ.

- \(k=1\) tương ứng với OR.
- \(k=2\) chọn cả ba tài liệu.
- \(k=3\) tương ứng với AND và cho tập rỗng.

Trang tiếp theo đã giúp em thấy các số đếm này được tạo ra dần qua từng lượt trộn.

#### I. Chi phí trộn lần lượt — `lec12-s05-10`

\[
\sum_{i=2}^{q}\frac{iT}{q}
\leq\frac{T(q+1)}{2}.
\]

Em hiểu đây là cách cộng chi phí của những lượt trộn, bắt đầu từ danh sách thứ hai vì danh sách thứ nhất được dùng để khởi tạo.

Em biết \(q\) là số từ khóa. Từ ví dụ ba danh sách, mỗi danh sách có hai phần tử, em đoán \(T=6\) là tổng số phần tử của các danh sách đầu vào.

Em nhìn được ba nhóm số liệu trên trang.

- Hình cho biết lượt thêm `clean` thực hiện hai lần so sánh.
- Lượt thêm `base` thực hiện ba lần so sánh.
- Công thức phía dưới cho \(4+6=10\leq12\).

Em cộng hai số trên hình và được năm lần so sánh thực tế. Em hiểu 4 và 6 là các cận trên vì chúng đứng sau dấu nhỏ hơn hoặc bằng.

Tuy nhiên, những điều sau **không rút ra được từ trang chiếu** (`lec12-s05-10`):

- Định nghĩa chính xác của \(T\).
- Vì sao ở lượt thứ \(i\) lại lấy \(iT/q\) làm cận trên.
- Vì sao lượt cuối dùng cận 6 trong khi em nhìn thấy danh sách đếm có ba phần tử và danh sách mới có hai phần tử.
- Vì sao cộng các cận được 10 rồi lại đưa ra một cận khác là 12.
- Kết quả cuối cùng cho em biết điều gì về nhược điểm của cách trộn lần lượt khi số từ khóa tăng lên.

**Đây là chỗ em gặp khó khăn lớn nhất khi đọc bản hiện tại.** Em hiểu kết quả của ví dụ nhưng chưa tự xây dựng được công thức chi phí từ các bước vừa thực hiện.

---

## 2. Đánh giá mức độ thực hiện các đề xuất lần trước

*Phạm vi đối chiếu là 11 ảnh hiện tại, công thức trong `mach.md`, nội dung các mạch khác trong `cac-mach-khac.md` và báo cáo `nhan-xet-truoc.md`. Tôi không truy cập được [bản trình chiếu trên web](https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/5), nên lấy ảnh được cung cấp làm căn cứ chính. `mach.md` không có dấu `⟨bấm k⟩`. Những trình tự xuất hiện theo lượt bấm được nêu dưới đây đều là đề xuất.*

### 2.1. Nhận định chung

**Bản này đã có một cải thiện thực chất so với vòng trước.** Mạch tăng từ 10 lên 11 trang, bổ sung `lec12-s05-10` để trình bày thuật toán trộn lần lượt vào danh sách đếm.

Đây chính là phần còn thiếu quan trọng nhất mà nhận xét trước đã chỉ ra. Sinh viên hiện đã có thể nhìn thấy một quá trình cụ thể tạo ra các số đếm \(c(u)\).

Đáng chú ý, bản sửa chọn một thuật toán khác với thuật toán nhiều con trỏ được đề xuất lần trước. Sau khi đối chiếu với nội dung bài tập ở mạch 7, tôi cho rằng **lựa chọn trộn lần lượt là hợp lý về tổ chức bài giảng**. Nó cho phép xây dựng một thuật toán đơn giản từ phép trộn hai danh sách vừa học, sau đó đặt vấn đề cải thiện bằng đống ở bài tập 12.15.

Điểm còn thiếu là làm cho sinh viên nhận ra được dụng ý ấy từ chính mặt trang.

Trong mười trang đầu, đối chiếu với những gì báo cáo trước đã mô tả, tôi chưa nhận thấy thay đổi nội dung đáng kể nào giải quyết thêm các đề xuất trọng tâm. Nhiều điểm mạnh hiện có đã xuất hiện từ vòng trước.

### 2.2. Đối chiếu bốn ưu tiên lớn của lần nhận xét trước

#### Ưu tiên 1 — Giúp sinh viên tự chạy được truy vấn theo ngưỡng

**`lec12-s05-09`, `lec12-s05-10` — Đã thực hiện một phần quan trọng, có tiến bộ rõ rệt.**

Đã thực hiện tốt:

- Bổ sung hẳn một trang thuật toán.
- Dùng lại đúng ba danh sách đã giới thiệu.
- Biểu diễn trạng thái trung gian bằng các cặp định danh và số đếm.
- Cho thấy sự thay đổi của số đếm sau từng từ khóa.
- Minh họa trường hợp một danh sách hết nhưng vẫn phải xử lý phần còn lại.
- Bổ sung chi phí để chuẩn bị cho việc so sánh thuật toán.

Chưa hoàn thành:

- Chưa minh họa các bước so sánh trong từng lượt trộn.
- Chưa trình bày đầy đủ quy tắc cập nhật và điều kiện kết thúc.
- Chưa có bất biến của danh sách đếm.
- Chưa có trường hợp một tài liệu được OR chấp nhận nhưng bị ngưỡng hai loại.
- Chưa giải thích nguồn gốc của cận chi phí.

Đề xuất nhiều con trỏ của vòng trước chưa được thực hiện theo đúng hình thức. Tuy nhiên, thuật toán mới đã giải quyết được một phần đáng kể mục tiêu sư phạm của đề xuất đó.

#### Ưu tiên 2 — Dùng cùng một truy vấn để nối hai loại chỉ mục với bài toán đọc dữ liệu

**`lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07` — Chưa thấy tiến triển mới.**

Hai ví dụ riêng vẫn có tính liên tục tốt.

- Ví dụ giảng viên đi từ bitmap đến ba bản ghi và hai khối dữ liệu.
- Ví dụ tài liệu đi từ danh sách đảo đến phép giao, truy vấn theo ngưỡng và nay có thêm thuật toán đếm.

Trang `lec12-s05-07` đã cho thấy AND và giao danh sách tương đương trên ba tài liệu. Đây là một điểm mạnh cần giữ.

Tuy nhiên, truy vấn giảng viên vẫn chưa được giải trọn vẹn bằng cả hai cách biểu diễn. Sinh viên chưa được dẫn trở lại câu hỏi đọc khối nào sau khi chuyển sang danh sách đảo.

#### Ưu tiên 3 — Cho sinh viên nhìn thấy từ máy trước khi tính chi phí

**`lec12-s05-04`, `lec12-s05-05` — Chưa thực hiện đề xuất trọng tâm.**

Các phép tính và ví dụ số vẫn đầy đủ. Dãy \(E\) được bổ sung 20 bit 0 ở cuối là một manh mối trực quan có ích đã được ghi nhận từ vòng trước.

Những hình minh họa được đề xuất vẫn chưa xuất hiện:

- Hai từ máy 32 bit đầu vào và một từ máy kết quả.
- Từ máy cuối chỉ chứa 16 bit dữ liệu.
- Các thanh so sánh dung lượng bitmap với danh sách.
- Chú thích phân biệt bit dữ liệu, bit đệm, từ máy và khối dữ liệu.

Đây vẫn là trang có mật độ công thức cao và đòi hỏi nhiều lời giảng bổ sung.

#### Ưu tiên 4 — Xây dựng chứng minh và chi phí từ hình thuật toán

**`lec12-s05-07`, `lec12-s05-08`, `lec12-s05-10` — Đã có thêm ví dụ áp dụng, chưa hoàn thành phần giải thích.**

Ở `lec12-s05-08`, chưa có hình con trỏ để giải thích bất biến, chưa bổ sung vế trái của hai bất đẳng thức và chưa minh họa chi phí đọc đĩa.

Trang mới `lec12-s05-10` đã thử đặt số lần so sánh cạnh từng trạng thái thuật toán. Đây là hướng tốt. Tuy nhiên, công thức tổng quát lại xuất hiện trước khi sinh viên nhìn thấy nguyên nhân sinh ra từng số hạng.

Vấn đề từng tồn tại ở `lec12-s05-08` nay xuất hiện thêm ở `lec12-s05-10`.

### 2.3. Đối chiếu các đề xuất cụ thể trên từng trang

- **`lec12-s05-00` — Một phần.** Câu mở đầu nêu được mục tiêu và hai ví dụ. Chưa có tình huống bốn khối cùng hai câu hỏi đếm và lấy tên.
- **`lec12-s05-01` — Một phần.** Cột Singh, hai tập số hiệu và công thức phối hợp tốt. Chưa có bản ghi nguồn, đường nối từ thuộc tính tới bit và chú thích ranh giới khối.
- **`lec12-s05-02` — Một phần.** Đã có câu hỏi (b) và chú thích “lập sẵn”. Ba truy vấn chưa được phát biểu đầy đủ, phép OR chưa được minh họa trong trường hợp hai đầu vào cùng bằng 1.
- **`lec12-s05-03` — Khá tốt.** Ba bit kết quả, hàng khối và lời giải thống nhất. Chưa có hình bốn khối dữ liệu và chú thích phạm vi chi phí.
- **`lec12-s05-04` — Tốt về ví dụ.** Cột 4 và hai số đếm 9, 8 có sức giải thích tốt. Còn thiếu câu hỏi (c), định nghĩa đầy đủ của \(E\) và sự phân biệt giữa 12 vị trí với 11 bản ghi còn tồn tại.
- **`lec12-s05-05` — Chưa đạt mục tiêu trực quan hóa.** Các số 313, 626, 156, 157 đều đúng theo mô hình đang xét. Những hình từ máy, thanh dung lượng và giả thiết lưu trữ vẫn còn thiếu.
- **`lec12-s05-06` — Khá tốt.** Hai lần xuất hiện của `data` và hai bit 1 tương ứng được làm nổi. Chưa giải thích rõ chiều đảo, trường hợp từ lặp và việc chuyển kết quả giảng viên sang danh sách.
- **`lec12-s05-07` — Tốt.** Hình ba trạng thái vẫn là hình thuật toán tốt nhất của mạch. Điều kiện dừng chưa được đưa lên phần quy tắc. Ví dụ chưa có trường hợp chỉ tiến con trỏ thứ hai.
- **`lec12-s05-08` — Một phần.** Hai màu phân biệt định vị và truyền khối hữu ích. Chưa bổ sung các bước lập luận và điều kiện áp dụng công thức I/O.
- **`lec12-s05-09` — Tốt về định nghĩa.** Công thức đếm và hai ngưỡng đã rõ. Trang mới phía sau đã bổ sung cách tính. Ví dụ tất cả tài liệu có cùng số đếm vẫn chưa được cải thiện.
- **`lec12-s05-10` — Bổ sung mới có giá trị.** Hình trạng thái trung gian đã giúp hiểu ý tưởng tích lũy số đếm. Quy tắc trộn, bất biến và chi phí cần được hoàn thiện.

---

## 3. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Hoàn thiện trang thuật toán mới để sinh viên có thể tự chạy trên dữ liệu khác

**Trang `lec12-s05-09`, `lec12-s05-10`.**

Đây là nơi nên tập trung công sức nhất trong lần chỉnh sửa tiếp theo.

#### 3.1. Làm rõ vì sao phép giao vừa học không giải được bài toán mới

Ở `lec12-s05-07`, sinh viên vừa học quy tắc bỏ số nhỏ hơn. Sang `lec12-s05-10`, họ phải thay đổi chính quy tắc đó.

Có thể khai thác ngay bộ dữ liệu hiện tại, chưa cần thêm ví dụ.

Đặt câu hỏi sau khi xét `data` và `clean`:

> Tài liệu 2 chỉ chứa một trong hai từ vừa xét. Có được bỏ tài liệu 2 giống như khi tìm giao không?

Hiện lần lượt:

- Tài liệu 2 chứa `data`.
- Tài liệu 2 chưa đạt ngưỡng hai.
- Danh sách `base` vẫn chưa được xét.
- Tài liệu 2 có trong `base`, nên cuối cùng đạt ngưỡng.

Từ đó rút ra ý tưởng:

> Khi chưa xét hết các từ khóa, cần giữ cả những tài liệu mới khớp một phần và ghi nhớ số lần đã khớp.

Đây là một lý do tự nhiên để phát minh ra danh sách đếm. Sinh viên sẽ hiểu vì sao cấu trúc mới cần có hai trường thông tin.

#### 3.2. Cho thấy hai lần so sánh khi thêm `clean`

Hình ở `lec12-s05-10` hiện chủ yếu thể hiện trạng thái **sau mỗi lượt trộn**. Trong khi đó, hình ở `lec12-s05-07` thể hiện được **từng quyết định bên trong thuật toán**.

Nên bổ sung một lượt trình chiếu phóng to bước thêm `clean`, dùng lại đúng quy ước hình hai con trỏ.

**Đầu vào của hình:**

- Hàng trên là danh sách đếm hiện tại, gồm hai ô `1:1`, `2:1`.
- Hàng dưới là danh sách mới, gồm hai ô `1`, `3`.
- Hàng cuối là danh sách đếm đang được tạo.
- Trong mỗi ô, số hiệu tài liệu và số đếm dùng hai màu hoặc hai kiểu chữ khác nhau.

**Khung 1 — Hai số hiệu bằng nhau.**

- Hai con trỏ cùng chỉ tài liệu 1.
- Xuất ô `1:2`.
- Tô nổi số đếm vừa tăng từ 1 thành 2.
- Tiến cả hai con trỏ.

**Khung 2 — Số hiệu cũ nhỏ hơn.**

- Con trỏ trên chỉ `2:1`, con trỏ dưới chỉ 3.
- Giữ nguyên ô `2:1`.
- Chỉ tiến con trỏ trên.
- Chú thích rằng từ `clean` không bổ sung cho tài liệu 2.

**Khung 3 — Danh sách đếm cũ đã hết.**

- Hàng dưới còn tài liệu 3.
- Chép thành `3:1`.
- Ghi rõ không cần thêm phép so sánh định danh.

Kết quả cuối hình là

\[
[1{:}2,\ 2{:}1,\ 3{:}1].
\]

Bên dưới ghi **2 lần so sánh, 1 lần chép phần còn lại**.

Hình này giải thích được cả con số 2 lẫn ô nét đứt `3:1` đang có trên trang. Tôi đề nghị thay nhãn “data hết” bằng “danh sách đếm cũ đã hết” để quy tắc còn dùng được ở các lượt sau.

#### 3.3. Phát biểu đầy đủ thuật toán tổng quát

Sau hình, có thể trình bày ngắn gọn như sau.

**Đầu vào** gồm các danh sách đảo tăng nghiêm ngặt và một ngưỡng.

**Khởi tạo.** Chép danh sách thứ nhất thành các cặp định danh và số đếm bằng một.

**Với mỗi danh sách tiếp theo**, đặt hai con trỏ ở đầu danh sách đếm cũ và danh sách mới. So sánh hai định danh.

1. Bằng nhau thì tăng số đếm, ghi kết quả và tiến cả hai con trỏ.
2. Định danh cũ nhỏ hơn thì giữ nguyên cặp cũ và tiến con trỏ cũ.
3. Định danh mới nhỏ hơn thì tạo cặp mới có số đếm bằng một và tiến con trỏ mới.
4. Một bên hết thì chép phần còn lại, giữ số đếm cũ hoặc khởi tạo bằng một tùy bên.
5. Dùng danh sách vừa tạo cho lượt kế tiếp.

**Kết thúc.** Sau khi xét đủ các danh sách, xuất những định danh có số đếm đạt ngưỡng.

Quy tắc thứ ba đặc biệt cần thiết. Bộ dữ liệu hiện tại chưa minh họa tình huống một định danh mới cần được chèn trước định danh cũ đang xét.

Nếu muốn giữ ít chữ, có thể thêm một câu hỏi nhỏ bằng cách đổi thứ tự hai danh sách đầu vào:

> Đang có danh sách đếm từ `base` gồm `2:1`, `3:1`. Khi thêm `data` gồm 1, 2, phải xử lý số 1 trước hay sau số 2?

Sinh viên sẽ tự phát hiện trường hợp còn thiếu.

#### 3.4. Bổ sung bất biến của danh sách đếm

Trang `lec12-s05-10` có cơ hội rất tốt để nối thuật toán với công thức \(c(u)\) ở trang trước.

Có thể phát biểu:

> Sau khi trộn xong \(i\) danh sách, mỗi tài liệu đã gặp có đúng một ô. Số đếm trong ô bằng số danh sách chứa tài liệu ấy trong \(i\) danh sách đã xét.

Minh họa bằng cách theo dõi riêng tài liệu 2 qua ba hàng.

\[
\underbrace{1}_{\mathrm{data}}
\longrightarrow
\underbrace{1}_{\mathrm{clean}}
\longrightarrow
\underbrace{2}_{\mathrm{base}}.
\]

Sau đó giải thích ba trường hợp cập nhật.

- Đã có và lại gặp thì tăng một.
- Đã có nhưng không gặp thì giữ nguyên.
- Chưa có mà vừa gặp thì bắt đầu từ một.

Vì mỗi danh sách tăng nghiêm ngặt, một tài liệu đóng góp nhiều nhất một đơn vị trong mỗi lượt.

Khi đã trộn đủ \(q\) danh sách, số đếm trong mỗi ô chính là \(c(u)\) ở `lec12-s05-09`. Lúc đó chỉ còn việc kiểm tra ngưỡng.

Đây là một chứng minh ngắn, đủ để sinh viên hiểu vì sao thuật toán đúng và tự kiểm tra khi làm bài.

#### 3.5. Cho ba ngưỡng tạo ra ba kết quả khác nhau

Trong bộ dữ liệu hiện tại của `lec12-s05-09`, cả ba tài liệu đều chứa đúng hai từ. Ngưỡng 1 và ngưỡng 2 cho cùng kết quả.

Có thể giữ nguyên ví dụ chính để thống nhất với bài tập 12.15, sau đó thêm một câu hỏi biến thể:

> Chuyển từ `base` từ tài liệu 2 sang tài liệu 1. Kết quả thay đổi thế nào?

Ba danh sách lúc này là

\[
\begin{aligned}
L(\mathrm{data})&=[1,2],\\
L(\mathrm{clean})&=[1,3],\\
L(\mathrm{base})&=[1,3].
\end{aligned}
\]

Danh sách đếm sau cùng:

\[
[1{:}3,\ 2{:}1,\ 3{:}2].
\]

Ba ngưỡng cho ba kết quả khác nhau:

\[
\begin{aligned}
k=1&\longrightarrow [1,2,3],\\
k=2&\longrightarrow [1,3],\\
k=3&\longrightarrow [1].
\end{aligned}
\]

**Hình đề xuất.** Vẽ ba cột tương ứng với ba tài liệu, chiều cao lần lượt là 3, 1 và 2. Mỗi đơn vị chiều cao ứng với một từ khóa khớp. Kẻ một đường ngang tại ngưỡng đang xét. Khi nâng đường ngang từ 1 lên 2 rồi lên 3, các cột không đạt ngưỡng lần lượt chuyển sang màu xám.

Biến thể này giữ nguyên số tài liệu, số từ khóa, độ dài từng danh sách và tổng số phần tử. Sinh viên có thể tập trung hoàn toàn vào ý nghĩa của việc thay đổi ngưỡng.

---

### Ưu tiên 2 — Giải thích công thức chi phí mới từ chính hình trộn

**Trang `lec12-s05-10`, liên hệ `lec12-s05-08`.**

Đây là vấn đề lớn nhất về liên kết ví dụ với toán trong bản hiện tại.

#### 3.6. Phân biệt rõ ba con số 5, 10 và 12

Các phép tính trên trang đúng với cách đặt cận dự kiến. Tuy nhiên, cách trình bày hiện nay dễ khiến sinh viên hiểu rằng thuật toán vừa chạy đã thực hiện 10 hoặc 12 lần so sánh.

Cần cho sinh viên nhìn thấy ba mức sau.

**Mức 1 — Số lần so sánh thực tế trong ví dụ.**

Lượt thêm `clean` so sánh hai cặp:

\[
(1,1),\quad(2,3).
\]

Lượt thêm `base` so sánh ba cặp:

\[
(1,2),\quad(2,2),\quad(3,3).
\]

Tổng cộng:

\[
C_{\mathrm{thực\ tế}}=2+3=5.
\]

**Mức 2 — Cận trên khi chỉ biết độ dài các danh sách đầu vào.**

Sau danh sách thứ nhất, danh sách đếm có hai phần tử.

Khi trộn thêm danh sách thứ hai, có nhiều nhất

\[
2+2=4
\]

phần tử đầu vào của phép trộn.

Sau hai danh sách, danh sách đếm có nhiều nhất bốn định danh khác nhau. Khi trộn thêm danh sách thứ ba, có nhiều nhất

\[
4+2=6
\]

phần tử đầu vào của phép trộn.

Vậy một cận trên là

\[
C_{\mathrm{so}}\leq4+6=10.
\]

**Mức 3 — Cận tổng quát được đơn giản hóa.**

Với ba danh sách cùng dài và sáu phần tử đầu vào, công thức tổng quát cho một cận trên là 12.

Đặt cuối hình một dòng tổng hợp:

\[
\underbrace{5}_{\text{thực tế}}
\leq
\underbrace{10}_{\text{cộng cận từng lượt}}
\leq
\underbrace{12}_{\text{cận đơn giản}}.
\]

Đây có lẽ là thay đổi nhỏ đem lại hiệu quả lớn nhất cho trang hiện tại.

#### 3.7. Giải thích vì sao lượt cuối dùng cận 6 dù hình chỉ có năm phần tử đầu vào

Một sinh viên cẩn thận hoàn toàn có thể thắc mắc điều này.

Sau khi thêm `clean`, hình cho thấy danh sách đếm có ba ô. Danh sách `base` có hai phần tử. Theo quy tắc ở `lec12-s05-08`, em có thể dùng cận năm lần so sánh.

Điều đó đúng.

\[
C_3\leq3+2=5.
\]

Cận 6 trên trang cũng đúng vì trước khi biết mức độ trùng nhau, ta chỉ bảo đảm rằng hai danh sách đầu có tổng cộng bốn phần tử.

\[
C_3\leq(2+2)+2=6.
\]

Nên vẽ một ô thứ tư nét đứt, màu xám, bên cạnh ba ô của danh sách đếm sau `clean`. Chú thích:

> Tối đa bốn số hiệu nếu hai danh sách không trùng nhau. Ví dụ này chỉ còn ba vì cùng chứa tài liệu 1.

Như vậy, sinh viên nhìn thấy vì sao cận tổng quát lớn hơn kích thước thực tế.

#### 3.8. Định nghĩa \(T\) trước khi sử dụng và xây dựng công thức theo từng bước

Trong `cac-mach-khac.md`, \(T\) được định nghĩa rõ ở bài tập 12.15, trang `lec12-s07-08`. Tuy nhiên, đây là kiến thức xuất hiện **sau** mạch đang xét. Sinh viên lần đầu học `lec12-s05-10` chưa được cung cấp định nghĩa ấy.

Nên bổ sung ngay trên trang:

\[
T=\sum_{j=1}^{q}|L(x_j)|.
\]

Giải thích rằng \(T\) là tổng số định danh trong tất cả các danh sách đầu vào, kể cả những định danh xuất hiện trong nhiều danh sách.

Trong ví dụ, có ba tài liệu nhưng sáu lần xuất hiện trong các danh sách.

\[
q=3,\qquad T=2+2+2=6.
\]

Đưa giả thiết các danh sách cùng dài lên trước phần tính toán.

Khi đó, mỗi danh sách có \(T/q\) phần tử. Trước lượt thứ \(i\), danh sách đếm chứa nhiều nhất tổng số phần tử của \(i-1\) danh sách đã xét.

\[
\underbrace{(i-1)\frac{T}{q}}_{\text{danh sách đếm cũ, tối đa}}
+
\underbrace{\frac{T}{q}}_{\text{danh sách mới}}
=
\underbrace{\frac{iT}{q}}_{\text{cận số lần so ở lượt }i}.
\]

Đến đây công thức tổng mới xuất hiện tự nhiên:

\[
\begin{aligned}
C_{\mathrm{so}}
&\leq\sum_{i=2}^{q}\frac{iT}{q}\\
&=\frac{T}{q}(2+3+\cdots+q)\\
&=\frac{T(q+1)}{2}-\frac{T}{q}\\
&\leq\frac{T(q+1)}{2}.
\end{aligned}
\]

Với ví dụ:

\[
\frac{6}{3}(2+3)=10,\qquad
\frac{6(3+1)}2=12.
\]

Dòng trừ \(T/q\) giải thích chính xác khoảng cách giữa 10 và 12. Lượt đầu là khởi tạo nên không cần tính phép so sánh của một lượt trộn.

Có thể chỉ giữ hai dòng đầu và dòng cuối trên trang chính, còn bước biến đổi ở giữa hiện khi cần giải thích.

#### 3.9. Kết luận bằng nhược điểm của thuật toán để chuẩn bị cho bài tập 12.15

Câu kết luận hiện nay ở `lec12-s05-10` dừng ở một cận số phép so sánh.

Sinh viên còn cần biết nguyên nhân phát sinh chi phí đó và tại sao đáng tìm cách tốt hơn.

Có thể bổ sung một hình với năm danh sách cùng dài, mỗi danh sách có hai phần tử, giả sử các số hiệu không trùng nhau.

Vẽ các hàng danh sách đếm dài dần:

- Sau danh sách 1 có 2 ô.
- Sau danh sách 2 có 4 ô.
- Sau danh sách 3 có 6 ô.
- Sau danh sách 4 có 8 ô.
- Sau danh sách 5 có 10 ô.

Dùng màu đậm cho những phần tử của danh sách đầu tiên để thấy chúng có thể bị duyệt lại qua nhiều lượt.

Kết luận:

> Danh sách đếm càng dài, mỗi lượt trộn sau càng có thể phải xét lại nhiều số hiệu cũ. Với các danh sách cùng dài, cận số phép so sánh là \(O(Tq)\).

Sau đó đặt câu hỏi:

> Có thể xử lý trực tiếp các đầu danh sách để mỗi định danh chỉ cần được lấy ra một lần không?

Câu hỏi này tạo động cơ rất tốt cho thuật toán dùng đống ở bài tập 12.15.

**Tôi đề nghị giữ thuật toán trộn lần lượt trong mạch 5 và giữ thuật toán dùng đống cho bài tập ở mạch 7.** Chỉ cần bổ sung câu hỏi chuyển tiếp trên, sinh viên sẽ hiểu được quan hệ giữa hai cách giải mà vẫn còn cơ hội tự tìm ra cách cải thiện.

---

### Ưu tiên 3 — Nối hai loại chỉ mục bằng cùng một truy vấn và cùng một kết quả đọc khối

**Các trang `lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`.**

#### 3.10. Mở đầu bằng câu hỏi đã phát sinh từ các mạch trước

Ở mạch 4, sinh viên vừa thấy tra cứu theo khoa bằng bảng băm, trong đó tìm Physics và Comp. Sci. có thể cần số khối khác nhau.

Đây là cơ hội chuyển sang câu hỏi nhiều điều kiện một cách tự nhiên.

Đề xuất thay đoạn mô tả ở `lec12-s05-00` bằng:

> Bảng giảng viên có 12 người trong 4 khối. Cần tìm những người thuộc Comp. Sci. hoặc Physics và có lương từ 80 000.
>
> Có bao nhiêu người? Muốn lấy tên của họ thì phải đọc những khối nào?

Hình mở đầu gồm bốn khối xếp ngang, lần lượt chứa các vị trí 1–3, 4–6, 7–9, 10–12. Ban đầu chưa tô khối nào.

Bên dưới đặt một câu dẫn:

> Ta có thể kết hợp các điều kiện ngay trên chỉ mục trước khi đọc bản ghi gốc.

Mở đầu như vậy vẫn đủ ngắn cho một trang chuyển mạch, đồng thời cho sinh viên một mục tiêu cụ thể để theo dõi.

#### 3.11. Biến kết quả ba bit thành quyết định đọc dữ liệu

Ở `lec12-s05-03`, giữ bảng hiện tại và tận dụng khoảng trống phía dưới để vẽ lại bốn khối của trang mở đầu.

- Khối 1 và khối 3 tô xám.
- Khối 2 làm nổi hai bản ghi 4 và 6.
- Khối 4 làm nổi bản ghi 11.
- Vẽ ba đường nối từ ba bit 1 xuống các bản ghi tương ứng.

Hai đường nối đầu cùng đi vào khối 2. Đây là chi tiết sinh viên cần nhìn thấy để phân biệt số bản ghi khớp và số khối cần đọc.

Đặt hai kết luận cạnh nhau.

**Chỉ cần đếm**

Có ba bit 1, đọc 0 khối của bảng gốc.

**Cần lấy tên**

Ba bản ghi nằm trong hai khối, đọc khối 2 và 4.

Ghi chú nhỏ rằng các con số trên chưa tính chi phí đọc chỉ mục.

Có thể bổ sung một câu hỏi rất hữu ích đối với toàn bộ bài giảng:

> Đọc hai khối rời có chắc nhanh hơn quét bốn khối liền nhau không?

Theo đơn giá sinh viên đã học:

\[
\begin{aligned}
\text{Hai khối rời}&=2(4+0{,}1)=8{,}2\ \mathrm{ms},\\
\text{Bốn khối liền}&=4+4(0{,}1)=4{,}4\ \mathrm{ms}.
\end{aligned}
\]

Trong mô hình này, quét bốn khối liền nhanh hơn khi cần lấy tên và phải định vị riêng từng khối kết quả. Chi phí đọc chỉ mục còn chưa được cộng vào phương án dùng bitmap.

Đây là một kết nối quan trọng với mạch 2. Sinh viên đã học rằng số khối đọc ít hơn chưa đủ để kết luận thời gian đọc ngắn hơn. Mạch 5 nên tận dụng chính kiến thức đó để tránh hình thành ngộ nhận về lợi ích của chỉ mục.

#### 3.12. Chuyển ba bit kết quả thành danh sách định danh

Ở đầu `lec12-s05-06`, trước khi chuyển sang ba tài liệu, cho hiện lại kết quả truy vấn (b) ở thời điểm trước khi xóa bản ghi 4.

\[
\underbrace{000\,101\,000\,010}_{12\text{ vị trí}}
\quad\longleftrightarrow\quad
\underbrace{[4,6,11]}_{3\text{ định danh}}.
\]

Vẽ 12 ô bit có số thứ tự phía trên. Từ ba bit 1, nối xuống ba ô tương ứng của danh sách.

Bên dưới ghi:

- Bitmap ghi trạng thái của mọi vị trí.
- Danh sách ghi số hiệu của các vị trí được chọn.

Chú thích rằng hình này minh họa sự tương đương về thông tin. Trong ví dụ nhỏ này, ba định danh 64 bit chiếm 192 bit, lớn hơn bitmap 12 bit.

Chi tiết ấy giúp sinh viên hiểu chính xác điều kiện dung lượng ở trang trước.

#### 3.13. Giải lại truy vấn giảng viên bằng hai con trỏ

Giữ hình ba trạng thái tại `lec12-s05-07`. Sau hình, dùng một lượt trình chiếu bổ sung để đặt bài tập ngắn:

\[
\begin{aligned}
L_1&=[1,4,6,7,11],\\
L_2&=[2,4,6,9,11,12].
\end{aligned}
\]

Đây chính là hai hàng đầu vào của truy vấn (b).

Diễn biến:

1. 1 nhỏ hơn 2, bỏ 1.
2. 4 lớn hơn 2, bỏ 2.
3. 4 bằng 4, lấy 4.
4. 6 bằng 6, lấy 6.
5. 7 nhỏ hơn 9, bỏ 7.
6. 11 lớn hơn 9, bỏ 9.
7. 11 bằng 11, lấy 11.
8. Danh sách thứ nhất hết, dừng.

Kết quả là \([4,6,11]\), sau bảy lần so sánh.

Bài tập này đồng thời đạt bốn mục tiêu:

- Minh họa cả hai hướng tiến con trỏ.
- Kiểm chứng phép AND và phép giao cho cùng kết quả.
- Đưa sinh viên trở về hai khối dữ liệu cần đọc.
- Chuẩn bị cho cận \(7\leq5+6\) ở `lec12-s05-08`.

Nếu không đủ chỗ, chỉ cần cho hiện hai danh sách, dành thời gian để sinh viên tự chạy rồi hiện đáp án cùng số lần so sánh.

---

### Ưu tiên 4 — Trực quan hóa từ máy, dung lượng và phạm vi áp dụng của bitmap

**Các trang `lec12-s05-04`, `lec12-s05-05`, `lec12-s05-06`.**

#### 3.14. Phân biệt bốn đơn vị dễ bị nhầm lẫn

Sinh viên gặp rất gần nhau bốn khái niệm:

- Một bit biểu diễn trạng thái của một vị trí bản ghi.
- Một khối dữ liệu trong ví dụ chứa ba bản ghi.
- Một từ máy chứa 32 bit.
- Một định danh trong ví dụ dung lượng chiếm 64 bit.

Các đường dọc chia nhóm ba cột trong bảng bitmap xuất hiện trước khi sinh viên học từ máy. Nếu không chú thích, người học có thể hiểu nhầm đó là các nhóm bit mà máy xử lý trong một lần.

Nên ghi ngay dưới bảng ở `lec12-s05-01`:

> Vạch sau mỗi ba vị trí là ranh giới khối của bảng giảng viên.

Sang `lec12-s05-05`, dùng một dấu ngoặc có hình thức khác để bao toàn bộ 32 ô và ghi “một từ máy”.

#### 3.15. Cho sinh viên nhìn thấy một phép AND thực hiện đồng thời

Nên tổ chức `lec12-s05-05` thành hai trang hoặc hai trạng thái trình chiếu độc lập. Phần đầu chỉ tập trung vào số phép toán.

**Hình thứ nhất — Trường hợp 12 vị trí.**

Vẽ hai hàng bitmap đầu vào của truy vấn (b), mỗi hàng có 32 ô.

- 12 ô đầu chứa các bit dữ liệu.
- 20 ô cuối tô xám, ghi “bit đệm”.
- Một dấu ngoặc bao cả 32 ô, ghi “1 từ máy”.
- Một ký hiệu AND lớn nối hai hàng đầu vào với hàng kết quả.
- Ba bit 1 ở vị trí 4, 6 và 11 được làm nổi.

Dưới hình ghi:

> Một phép AND trên từ 32 bit xử lý đồng thời cả 12 vị trí trong ví dụ.

**Hình thứ hai — Trường hợp 10 000 vị trí.**

Vẽ một dãy gồm từ 1, từ 2, dấu ba chấm, từ 312 và từ 313. Từ 313 chia làm hai nửa:

- 16 bit dữ liệu.
- 16 bit đệm.

Sau khi sinh viên nhìn thấy từ cuối chưa đầy, đưa công thức

\[
10\,000=312\cdot32+16,
\qquad
\left\lceil\frac{10\,000}{32}\right\rceil=313.
\]

Với phép phủ định, vẽ hai thao tác nối tiếp:

\[
\underbrace{313}_{\text{đảo bit}}
+
\underbrace{313}_{\text{AND với }E}
=626.
\]

Nên tận dụng luôn 20 bit 0 của \(E\) ở ví dụ nhỏ. Sau khi đảo, các bit đệm có thể trở thành 1. Phép AND với \(E\) loại cả vị trí đã xóa và các vị trí đệm.

Khi đó, sinh viên sẽ hiểu vai trò chung của \(E\) là xác định những vị trí hợp lệ được phép đi vào kết quả.

#### 3.16. Tách câu hỏi dung lượng khỏi câu hỏi số phép toán

Ở phần thứ hai của `lec12-s05-05`, nên thay phần lớn các dòng tính phía bên phải bằng hai cặp thanh ngang dùng cùng thang đo.

**Trường hợp 10 bản ghi khớp:**

- Bitmap dài 10 000 bit.
- Danh sách dài 640 bit.

**Trường hợp 1 000 bản ghi khớp:**

- Bitmap vẫn dài 10 000 bit.
- Danh sách dài 64 000 bit.

Sau đó mới đặt câu hỏi:

> Khi số bản ghi khớp tăng lên, đến đâu thì danh sách bắt đầu chiếm nhiều dung lượng hơn bitmap?

\[
\underbrace{64m}_{\text{số bit của danh sách}}
<
\underbrace{n_r}_{\text{số bit của bitmap}}.
\]

Giữ hai phép tính sát ngưỡng 156 và 157. Đây là những số liệu tốt để sinh viên tự kiểm tra lựa chọn biểu diễn.

Bổ sung giả thiết:

> So sánh dung lượng biểu diễn thô của một tập định danh, mỗi định danh 64 bit, chưa xét nén, phần đệm và thông tin quản lý.

Nếu lưu bitmap theo từ máy, 313 từ 32 bit chiếm 10 016 bit. Ngưỡng 156 trong ví dụ này vẫn giữ nguyên.

#### 3.17. Giải thích vì sao bitmap thường được dùng cho thuộc tính có ít giá trị

Có một điểm cần bổ sung khi xét vai trò của mạch 5 trong cả bài.

Phần tổng kết sau đó sử dụng điều kiện “ít giá trị” khi lựa chọn bitmap. Tuy nhiên, `lec12-s05-05` hiện mới so sánh dung lượng của **một tập kết quả** với danh sách định danh của nó.

Sinh viên có thể hiểu vì sao một tập ít bản ghi khớp nên dùng danh sách, nhưng chưa chắc giải thích được vì sao thuộc tính có nhiều giá trị phân biệt làm toàn bộ chỉ mục bitmap lớn.

Có thể bổ sung một ví dụ ngắn ở `lec12-s05-05` hoặc `lec12-s05-06`.

Nếu thuộc tính có \(d\) giá trị phân biệt và mỗi giá trị có một bitmap dài \(N\) bit, dung lượng thô của các bitmap giá trị là

\[
dN\ \text{bit}.
\]

Với 10 000 vị trí:

- Thuộc tính có 5 giá trị cần 50 000 bit.
- Thuộc tính có 10 000 giá trị cần 100 000 000 bit.

**Hình đề xuất.** Bên trái là năm hàng bitmap tương đối dày. Bên phải là nhiều hàng bitmap, mỗi hàng chỉ có một bit 1 và phần còn lại là 0.

Câu kết luận:

> Khi có nhiều giá trị phân biệt và mỗi giá trị chỉ xuất hiện ở rất ít bản ghi, lưu riêng các định danh khớp có thể tiết kiệm nhiều dung lượng.

Đây là cầu nối tự nhiên sang chỉ mục đảo, đồng thời chuẩn bị cho quyết định chọn cấu trúc ở phần tổng kết.

---

### Ưu tiên 5 — Xây dựng bất biến và chi phí từ chuyển động của con trỏ

**Các trang `lec12-s05-07`, `lec12-s05-08`.**

#### 3.18. Giữ lại một trạng thái của hình để giải thích tính đúng

Ở cuối `lec12-s05-07`, sinh viên vừa nhìn thấy hai số 2 và 3. Sang `lec12-s05-08`, hình ấy biến mất, thay bằng một câu bất biến khá trừu tượng.

Nên giữ lại khung thứ hai của hình.

- Tô xám hai số 1 đã xử lý.
- Đặt kết quả \([1]\) bên dưới.
- Vẽ mũi tên từ số 3 sang phải, ghi “phần còn lại đều từ 3 trở lên”.
- Gạch chéo số 2, ghi “không thể khớp”.

Sau đó phát biểu bất biến bằng hai câu:

> Mọi số chung trong phần đã xử lý đều đã được đưa vào kết quả.
>
> Mọi số bị bỏ qua đều không thể khớp với phần còn lại của danh sách kia.

Cách diễn đạt này còn có nghĩa khi một danh sách đã hết, lúc không còn đủ hai số đang được chỉ.

Chứng minh bằng ba bước:

1. **Ban đầu**, chưa xử lý phần tử nào nên chưa bỏ sót kết quả.
2. **Mỗi bước**, hoặc xuất một số chung, hoặc loại một số chắc chắn không thể khớp. Thứ tự tăng nghiêm ngặt bảo đảm số đã xuất không bị xuất lại.
3. **Khi dừng**, một danh sách đã hết nên không thể tìm thêm số chung.

Cấu trúc lập luận này cũng có thể dùng lại khi chứng minh bất biến cho danh sách đếm ở `lec12-s05-10`.

#### 3.19. Đếm số lần so sánh từ số ô mà con trỏ đi qua

Dùng bốn ô của hai danh sách trong ví dụ tại `lec12-s05-07`.

- Lần so sánh thứ nhất làm hai con trỏ cùng tiến, xử lý hai ô.
- Lần so sánh thứ hai làm một con trỏ tiến, xử lý thêm một ô.
- Một danh sách đã hết, còn một ô chưa cần đi qua.

Tô xám từng ô đã xử lý và ghi bên cạnh:

> Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Mỗi con trỏ chỉ đi qua từng phần tử một lần.

Sau đó viết đầy đủ hai vế:

\[
C_{\mathrm{so}}\leq |L_1|+|L_2|.
\]

Hai ví dụ kiểm tra:

\[
\begin{aligned}
\text{Tài liệu}\quad &2\leq2+2,\\
\text{Giảng viên}\quad &7\leq5+6.
\end{aligned}
\]

Sinh viên sẽ hiểu đây là cận trên, đồng thời có cơ sở để sử dụng lại cận ấy trong từng lượt trộn danh sách đếm.

#### 3.20. Làm rõ giả thiết chi phí đọc đĩa

Ở `lec12-s05-08`, câu “Mỗi danh sách liền nhau: một lần định vị” cần được phát biểu cẩn thận hơn.

Hai danh sách có thể nằm trong hai vùng riêng biệt, mỗi vùng đều liên tiếp. Nếu bộ đệm nhỏ và thuật toán đọc xen kẽ nhiều lần giữa hai vùng trên cùng một đĩa, số lần định vị có thể vượt quá hai.

Nên viết:

> Giả sử mỗi danh sách nằm trong một vùng liên tiếp và được đọc trong một lượt với bộ đệm phù hợp. Mỗi danh sách cần tối đa một lần định vị.

Viết công thức với đầy đủ vế trái:

\[
T_{\mathrm{đọc\ hai\ danh\ sách}}
\leq
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}.
\]

Chi phí lấy tài liệu kết quả được tính riêng.

**Hình đề xuất.** Dùng lại cách vẽ thanh thời gian mà sinh viên đã gặp ở mạch 1 và mạch 2, gồm bốn đoạn:

1. Định vị danh sách thứ nhất, 4 ms.
2. Truyền một khối, 0,1 ms.
3. Định vị danh sách thứ hai, 4 ms.
4. Truyền một khối, 0,1 ms.

Giữ màu xanh cho định vị và màu cam cho truyền dữ liệu.

Kết luận đáng làm nổi:

> Trong 8,2 ms đọc hai danh sách, riêng thời gian định vị đã chiếm 8 ms, gần 98%.

Có thể chia mặt trang thành hai vùng, mỗi vùng trả lời một câu hỏi.

- **Khi dữ liệu đã ở trong bộ nhớ, cần bao nhiêu lần so sánh?**
- **Đưa hai danh sách vào bộ nhớ mất bao lâu?**

Cách bố trí này giúp sinh viên phân biệt các đơn vị phép toán, lần so sánh và mili giây trong `lec12-s05-05`, `lec12-s05-08`, `lec12-s05-10`.

---

## 4. Những chỉnh sửa nhỏ có thể thực hiện ngay

### 4.1. `lec12-s05-01` — Cho thấy một bit được tạo ra từ một bản ghi thật

Bổ sung ba bản ghi minh họa phía trên bitmap, dùng chính dữ liệu giảng viên trong bài:

- Bản ghi 2 thuộc Finance, lương 90 000.
- Bản ghi 9 là Singh, thuộc Finance, lương 80 000.
- Bản ghi 12 thuộc khoa khác, lương 80 000.

Nối hai thuộc tính của Singh xuống hai bit 1 ở cột 9.

Đặt ngay cạnh hình:

\[
A=\text{khoa},\qquad
a=\mathrm{Finance},\qquad j=9.
\]

\[
B_{\mathrm{Finance}}[9]=1.
\]

Sau khi sinh viên hiểu ví dụ cụ thể, mới hiện định nghĩa tổng quát.

Có thể thay phần gạch dưới hai đẳng thức với nhãn Singh hiện tại bằng một mũi tên trực tiếp đi từ bản ghi Singh tới cột 9. Phần định nghĩa phía dưới đã đủ để đảm nhiệm việc khái quát hóa.

### 4.2. `lec12-s05-02` — Phát biểu đầy đủ ba truy vấn

Trang này còn tương đối nhiều khoảng trống. Nên dùng một phần cho ba câu hỏi.

- **(a)** Ai thuộc Comp. Sci. hoặc Physics?
- **(b)** Trong số đó, bao nhiêu người có lương từ 80 000?
- **(c)** Sau khi xóa bản ghi 4, còn bao nhiêu người không thuộc Comp. Sci.?

Trang 02 giải (a) và đặt câu hỏi (b). Trang 03 giải (b). Trang 04 giải (c).

Trong hàng OR, dùng nền xanh nhạt cho các vị trí 1, 7, 11 đóng góp từ Comp. Sci. và nền cam nhạt cho các vị trí 4, 6 đóng góp từ Physics.

Do hai khoa không có bản ghi chung, sinh viên có thể hiểu nhầm OR là cộng hai hàng bit. Có thể khắc phục bằng một câu hỏi quay lại `lec12-s05-01`:

> Nếu dùng OR giữa Finance và lương đúng 80 000, bit thứ 9 bằng bao nhiêu?

Cột 9 có hai bit 1 nhưng kết quả OR vẫn là 1.

Với hàng lương, giữ chú thích “lập sẵn” và bổ sung một dòng rằng có thể tạo hàng này bằng cách OR các bitmap ứng với những mức lương từ 80 000 trở lên.

Điều này cũng giúp chuẩn bị cho bài tập bitmap theo khoảng ở mạch 7, nơi điều kiện lương yêu cầu có thể chi tiết hơn các khoảng đã lập chỉ mục.

### 4.3. `lec12-s05-04` — Biến sự khác biệt giữa 9 và 8 thành câu hỏi

Có thể đổi tiêu đề thành:

> **Vì sao đảo bit lại đếm thừa một người?**

Đề xuất trình tự xuất hiện:

1. Thông báo xóa bản ghi 4.
2. Hiện hàng Comp. Sci.
3. Hiện hàng bù và kết quả 9.
4. Hỏi vị trí nào đang bị tính thừa.
5. Hiện hàng \(E\) và làm nổi cột 4.
6. Hiện hàng kết quả cuối cùng 8.

Đọc dọc cột 4, sinh viên sẽ nhìn thấy chuỗi biến đổi

\[
\underbrace{0}_{\text{Comp. Sci.}}
\xrightarrow{\text{đảo}}
\underbrace{1}_{\text{bị tính thừa}}
\xrightarrow{\mathrm{AND}\ E[4]}
\underbrace{0}_{\text{loại}}.
\]

Bổ sung định nghĩa đầy đủ:

\[
E[j]=
\begin{cases}
1 & \text{nếu vị trí }j\text{ còn bản ghi},\\
0 & \text{nếu vị trí }j\text{ đã bị xóa hoặc để trống}.
\end{cases}
\]

Nên dùng \(N\) cho số vị trí bitmap và giữ \(n_r\) cho số bản ghi hiện có theo quy ước của các mạch trước.

Sau khi xóa:

\[
N=12,\qquad n_r=11.
\]

Công thức chi phí ở `lec12-s05-05` khi đó dùng \(N\) ở tử số.

Đây là một chỉnh sửa nhỏ nhưng cần thiết để phần định nghĩa và phần xử lý xóa nhất quán.

### 4.4. `lec12-s05-06` — Giải thích trực quan chữ “đảo”

Thêm hai mũi tên có nhãn vào hình hiện tại.

- Từ tài liệu 1 đi đến các từ `data`, `clean`.
- Từ `data` đi đến các tài liệu 1 và 2.

Bên dưới ghi:

> Đổi chiều tra cứu từ “Tài liệu chứa những từ nào?” sang “Từ này có trong những tài liệu nào?”.

Đặt cả ba bit của \(B_{\mathrm{data}}\) trong ba ô bằng nhau, đánh số 1, 2, 3 phía trên và chỉ tô nền hai ô đầu. Hiện tại hai bit 1 được đóng khung còn bit 0 đứng ngoài, khiến cấu trúc ba vị trí chưa thật rõ.

Bổ sung một ví dụ nhỏ:

> Nếu tài liệu 1 chứa `data data clean`, danh sách của `data` vẫn là \([1,2]\).

Chi tiết này giải thích tại sao danh sách phải tăng nghiêm ngặt và tại sao khi tính \(c(u)\), một tài liệu chỉ được cộng một lần cho mỗi từ khóa.

### 4.5. `lec12-s05-07` — Giữ hình tốt nhất và hoàn thiện quy tắc

Nên giữ nguyên hình ba trạng thái.

Bổ sung điều kiện dừng thành quy tắc thứ ba ở góc trên bên phải:

1. Hai số bằng nhau, xuất số đó và tiến cả hai con trỏ.
2. Hai số khác nhau, tiến con trỏ ở số nhỏ hơn.
3. Một danh sách hết, dừng.

Đổi dòng dẫn thành câu hỏi:

> Tài liệu nào chứa đồng thời `data` và `clean`?

Nếu tổ chức trình chiếu từng bước, nên cho sinh viên dự đoán hành động tiếp theo trước khi hiện khung 2 và khung 3. Hai biểu thức kết quả phía trên có thể hiện sau cùng để sinh viên dùng phép AND kiểm tra phép giao vừa thực hiện.

### 4.6. `lec12-s05-09` — Đưa dữ liệu đầu vào trở lại ngay cạnh công thức

Hiện tại, sinh viên phải nhớ ba danh sách đã xuất hiện cách đó hai trang.

Nên tận dụng khoảng trống để đặt cạnh công thức \(c(u)\) ba hàng ngắn:

\[
\begin{aligned}
L(\mathrm{data})&=[1,2],\\
L(\mathrm{clean})&=[1,3],\\
L(\mathrm{base})&=[2,3].
\end{aligned}
\]

Chọn tài liệu 2 để minh họa. Đóng khung số 2 ở hàng `data` và `base`, rồi nối hai ô này tới \(c(2)=2\).

Bổ sung điều kiện \(1\leq k\leq q\) và nói rõ đang xét các từ khóa phân biệt.

Khi sang `lec12-s05-10`, sinh viên đã hiểu chính xác số đếm nào cần được tạo ra.

### 4.7. `lec12-s05-10` — Tăng kích thước hình và tách phần tính chi phí

Trong ảnh hiện tại, hình thuật toán chỉ chiếm vùng giữa tương đối hẹp. Các ô, nhãn “data hết” và số lần so có kích thước nhỏ hơn đáng kể so với công thức bên dưới.

Trong khi đó, phần quan trọng nhất đối với sinh viên lần đầu học là sự thay đổi của danh sách đếm.

Nên dành phần lớn chiều ngang cho hình. Dùng một màu để làm nổi số đếm vừa tăng, viền nét đứt cho định danh mới và màu xám cho cặp được giữ nguyên.

Cụ thể:

- Sau `data`, cả hai ô có số đếm một.
- Thêm `clean`, làm nổi số đếm 2 ở tài liệu 1 và ô mới của tài liệu 3.
- Thêm `base`, làm nổi số đếm mới ở tài liệu 2 và 3. Giữ tài liệu 1 màu trung tính.
- Khi kiểm tra ngưỡng, mới tô cả ba ô đạt yêu cầu.

Hiện tại, cả ba ô ở hàng cuối được tô giống nhau, nên sinh viên khó phân biệt ô nào vừa được cập nhật và ô nào chỉ được giữ lại.

Tôi khuyến nghị tách nội dung hiện tại thành hai trang:

- `lec12-s05-10` trình bày cách trộn và bất biến.
- Một trang tiếp theo trình bày số lần so sánh và nguyên nhân phải duyệt lại danh sách đếm.

Nếu cần giữ nguyên 11 trang, có thể thực hiện bằng hai trạng thái trình chiếu độc lập.

---

## 5. Đề xuất tổ chức toàn mạch sau chỉnh sửa

Tôi đề nghị giữ thứ tự kiến thức hiện tại. Các khái niệm được giới thiệu theo một trình tự hợp lý và có thể phát triển thành bốn chặng, mỗi chặng xoay quanh một câu hỏi mà sinh viên có thể tự trả lời.

### Chặng 1 — Có cần đọc cả bảng để kết hợp nhiều điều kiện không?

**`lec12-s05-00` đến `lec12-s05-03`.**

Đặt bài toán bốn khối dữ liệu, lập bitmap từ một vài bản ghi cụ thể, kết hợp điều kiện và dùng các bit kết quả để xác định khối cần đọc.

Kết luận sinh viên cần tự nói được:

> Ba bản ghi khớp chỉ nằm trong hai khối. Nếu chỉ cần đếm, em có thể trả lời từ chỉ mục. Nếu cần lấy tên, em còn phải tính chi phí đọc các khối dữ liệu.

### Chặng 2 — Máy tính xử lý các bit như thế nào và khi nào bitmap chiếm nhiều chỗ?

**`lec12-s05-04`, `lec12-s05-05`.**

Xử lý vị trí đã xóa, minh họa từ máy, đếm phép toán, sau đó đặt vấn đề dung lượng khi bitmap có rất ít bit 1 hoặc thuộc tính có quá nhiều giá trị phân biệt.

Kết luận sinh viên cần tự nói được:

> Một phép toán trên từ máy xử lý nhiều vị trí cùng lúc. Khi chỉ có vài vị trí được chọn, lưu riêng số hiệu của chúng có thể gọn hơn.

### Chặng 3 — Nếu chỉ lưu các số hiệu phù hợp thì kết hợp điều kiện thế nào?

**`lec12-s05-06` đến `lec12-s05-08`.**

Chuyển kết quả bitmap sang danh sách, giải thích chỉ mục đảo, chạy thuật toán hai con trỏ, chứng minh tính đúng đắn từ hình và tính chi phí đọc danh sách.

Kết luận sinh viên cần tự nói được:

> Vì hai danh sách đã tăng dần, khi hai số khác nhau em có thể bỏ số nhỏ hơn mà không làm mất kết quả. Mỗi lần so làm ít nhất một con trỏ tiến nên tổng số lần so bị chặn bởi tổng độ dài hai danh sách.

### Chặng 4 — Nếu chỉ cần khớp một phần các điều kiện thì sao?

**`lec12-s05-09`, `lec12-s05-10`.**

Cho sinh viên thấy vì sao quy tắc loại số nhỏ hơn của phép giao không còn phù hợp. Từ đó chuyển sang giữ số đếm, chạy từng lượt trộn, chứng minh bất biến và phát hiện chi phí duyệt lại danh sách cũ.

Kết luận sinh viên cần tự nói được:

> Em giữ mỗi số hiệu cùng số từ đã khớp. Sau mỗi lượt, em cập nhật số đếm của những tài liệu gặp lại và giữ cả những tài liệu chưa đủ ngưỡng. Cách này đơn giản nhưng có thể phải duyệt lại nhiều lần những số hiệu đã gặp.

Câu hỏi cuối chặng dẫn sang bài tập dùng đống:

> Làm thế nào để xử lý các danh sách cùng lúc và hạn chế việc duyệt lại những số hiệu cũ?

### Hình tổng kết đề xuất

Ở cuối `lec12-s05-10` hoặc trong một lượt trình chiếu kết thúc mạch, dùng lại bài toán mở đầu.

Nửa trái là phép AND giữa hai bitmap của truy vấn (b). Nửa phải là phép giao giữa hai danh sách tương ứng.

Hai phía cùng dẫn xuống một kết quả:

\[
\boxed{[4,6,11]}.
\]

Dưới kết quả là bốn khối dữ liệu, chỉ khối 2 và 4 được làm nổi. Ghi rõ đây là trạng thái trước khi xóa bản ghi 4.

Đặt ba câu kết luận dưới hình:

- **Bitmap** xử lý đồng thời nhiều vị trí bằng phép toán trên từ máy.
- **Danh sách đảo** lưu những định danh khớp và cho phép trộn theo thứ tự.
- **Cả hai** giúp kết hợp điều kiện trước khi đọc bản ghi gốc.

Câu hỏi tự kiểm tra cuối mạch:

> Có một triệu tài liệu nhưng chỉ mười tài liệu chứa một từ khóa hiếm. Em chọn cách biểu diễn nào để tiết kiệm dung lượng? Nếu cần tìm tài liệu chứa ít nhất hai trong ba từ khóa hiếm, em sẽ kết hợp các danh sách như thế nào?

Câu hỏi này kiểm tra đồng thời khả năng lựa chọn biểu diễn, giải thích bằng số liệu và vận dụng thuật toán mới.

---

## 6. Kết luận và chấm điểm

**Bản chỉnh sửa lần này có tiến bộ đáng ghi nhận ở khả năng chuyển từ định nghĩa toán học sang thuật toán.** Việc bổ sung `lec12-s05-10` đã khắc phục một khoảng trống lớn của vòng trước. Sinh viên hiện có thể kể lại cách tạo ra các số đếm của truy vấn theo ngưỡng và nhận ra sự khác biệt cơ bản giữa tìm giao và trộn để đếm.

Tôi đã kiểm tra lại các hàng bitmap, số hiệu bản ghi, vị trí khối, kết quả AND, OR, phép phủ định, các danh sách đảo, hai lượt trộn đếm và các phép tính chi phí. Các kết quả số nhất quán với dữ liệu và mô hình dự kiến. Những điểm cần sửa chủ yếu nằm ở giả thiết, ký hiệu và các bước lập luận nối hình với công thức.

So với vòng trước, tôi tăng điểm **Từ lý thuyết đến thuật toán** từ 7,5 lên 8,5. Trang mới đã cung cấp được một lời giải có thể chạy tay và có vai trò hợp lý trong việc chuẩn bị cho bài tập dùng đống.

Các tiêu chí còn lại chưa đủ căn cứ để tăng điểm. Đặc biệt, phần chi phí mới có thêm một công thức mà sinh viên chưa thể tự giải thích đầy đủ từ mặt trang.

Ba việc nên ưu tiên trong lần sửa tiếp theo, theo thứ tự:

1. **`lec12-s05-10`** — Minh họa từng bước trộn, phát biểu bất biến, định nghĩa \(T\) và giải thích ba con số \(5\leq10\leq12\).
2. **`lec12-s05-00`, `lec12-s05-03`, `lec12-s05-06`, `lec12-s05-07`** — Dùng cùng một truy vấn để nối hai cách biểu diễn với quyết định đọc khối và mô hình I/O đã học.
3. **`lec12-s05-05`, `lec12-s05-08`** — Xây dựng công thức từ hình từ máy, chuyển động con trỏ và quá trình đọc dữ liệu.

Điểm đáng học theo nhất vẫn là `lec12-s05-07`. Trang này cho sinh viên thấy trạng thái, hành động, lý do và kết quả sau từng bước. Nếu áp dụng được cách trình bày ấy cho trang thuật toán mới và các trang chi phí, chất lượng tự học của toàn mạch sẽ cải thiện đáng kể.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

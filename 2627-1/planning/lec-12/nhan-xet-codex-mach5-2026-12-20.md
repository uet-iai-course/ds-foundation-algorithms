# Nhận xét của Codex: mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 10 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bitmap Index và chỉ mục đảo" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/5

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
# Nhận xét mạch 5 — Bitmap Index và chỉ mục đảo

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi tìm những bản ghi thỏa nhiều điều kiện, em có thể tìm số hiệu của các bản ghi thỏa từng điều kiện, kết hợp chúng rồi mới đọc những bản ghi cần thiết. Làm như vậy giúp giảm số khối dữ liệu phải đọc, thậm chí có thể trả lời câu hỏi đếm mà không cần đọc bảng. Phần này đi từ cách biểu diễn tập bản ghi bằng bitmap, sang cách lưu danh sách các định danh, rồi mở rộng đến việc tìm tài liệu chứa nhiều từ khóa.

Em hiểu được ý đồ này khi đã đọc đến **lec12-s05-03**. Riêng trang mở đầu **lec12-s05-00**, em chưa hình dung được việc kết hợp các tập trước khi đọc bản ghi tiết kiệm được gì.

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục bitmap — lec12-s05-01

**Ý tưởng:** Dùng một dãy bit để đánh dấu những bản ghi có cùng một giá trị thuộc tính.

Em hiểu cách làm như sau:

1. Đánh số các bản ghi liên tiếp.
2. Với mỗi giá trị cần lập chỉ mục, tạo một hàng gồm các ô tương ứng với các bản ghi.
3. Ghi số 1 nếu bản ghi còn tồn tại và có giá trị đang xét, ghi số 0 trong trường hợp còn lại.
4. Khi cần tìm các bản ghi có giá trị đó, đọc các vị trí mang số 1.

Chẳng hạn, nhìn hàng Finance, em biết bản ghi 2 và 9 thuộc khoa Finance.

Cách này giúp em biết những bản ghi nào phù hợp trước khi đọc nội dung của chúng. Đây là phương pháp đầu tiên trong mạch.

Còn cách đi từ bảng giảng viên ban đầu đến các hàng bitmap trên hình, em chỉ có thể suy ra từ định nghĩa vì trang chưa cho xem bảng dữ liệu gốc.

#### B. Kết hợp điều kiện bằng AND và OR — lec12-s05-01 đến lec12-s05-03

**Ý tưởng:** Vì các hàng bitmap dùng chung thứ tự bản ghi, em có thể xét các bit cùng cột để kết hợp điều kiện.

- Với AND, em giữ một vị trí nếu cả hai hàng đều có số 1 tại đó.
- Với OR, em giữ một vị trí nếu ít nhất một hàng có số 1 tại đó.

Trong ví dụ đầu, Finance có bản ghi 2 và 9, còn lương đúng 80 000 có bản ghi 9 và 12. Chỉ bản ghi 9 xuất hiện ở cả hai hàng, đó là Singh.

Trong ví dụ tiếp theo:

1. Em lấy các giảng viên thuộc Comp. Sci. hoặc Physics, được các bản ghi 1, 4, 6, 7, 11.
2. Em đối chiếu với hàng lương từ 80 000.
3. Em giữ lại các bản ghi 4, 6, 11.
4. Nếu cần đếm, em đếm ba bit 1. Nếu cần lấy tên, em đọc khối 2 và khối 4.

Cách này giải quyết truy vấn nhiều điều kiện bằng cách kết hợp các bitmap đã có. Phương pháp trước mới cho em biết cách biểu diễn một điều kiện riêng lẻ.

Hàng “lương từ 80 000” được tạo từ các bitmap ứng với từng mức lương như thế nào thì **không rút ra được từ trang chiếu** (lec12-s05-02). Trang chỉ cho biết hàng này được lập sẵn.

#### C. Phủ định bằng NOT và bitmap tồn tại — lec12-s05-04

**Ý tưởng:** Đảo các bit để tìm những bản ghi không thỏa điều kiện, sau đó loại các vị trí đã bị xóa.

1. Em lấy hàng bitmap của Comp. Sci.
2. Em đổi mọi số 0 thành 1 và mọi số 1 thành 0.
3. Em được chín vị trí, trong đó có vị trí 4 của Einstein đã bị xóa.
4. Em đối chiếu với hàng đánh dấu các bản ghi còn tồn tại.
5. Em chỉ giữ những vị trí vừa được chọn vừa còn tồn tại, cuối cùng còn tám bản ghi.

Phép đảo có thể chọn nhầm một vị trí đã xóa vì vị trí ấy vốn mang bit 0. Bitmap tồn tại loại được trường hợp đó.

Điểm khác với AND và OR trước đây là em cần biết cả những vị trí nào còn hợp lệ trong bảng.

#### D. Thực hiện phép toán theo từ máy — lec12-s05-04 và lec12-s05-05

**Ý tưởng:** Máy tính có thể xử lý nhiều vị trí bitmap trong cùng một phép toán.

1. Em chia dãy bit thành từng nhóm vừa với một từ máy.
2. Em thực hiện AND hoặc OR trên các nhóm tương ứng của hai bitmap.
3. Nếu làm NOT, em đảo từng nhóm rồi kết hợp với nhóm tương ứng của bitmap tồn tại.
4. Em tiếp tục cho đến hết dãy.

Như vậy, máy tính có thể xử lý đồng thời nhiều bản ghi. Đây là cách thực hiện hiệu quả hơn những phép toán mà em vừa học bằng cách nhìn từng cột.

Với 12 bản ghi và một từ máy 32 bit, 20 bit còn dư được xử lý thế nào, đặc biệt khi đảo bit, thì **không rút ra được từ trang chiếu** (lec12-s05-05).

#### E. Chỉ mục đảo — lec12-s05-05 và lec12-s05-06

**Ý tưởng:** Với mỗi từ, chỉ lưu số hiệu những tài liệu thực sự chứa từ đó, theo thứ tự tăng dần.

1. Em xem các tài liệu có chứa từ đang xét hay không.
2. Em ghi lại số hiệu những tài liệu có chứa từ ấy.
3. Em sắp các số hiệu theo thứ tự tăng nghiêm ngặt.
4. Khi tìm kiếm, em tra danh sách ứng với từ cần tìm.

Ví dụ, từ `data` xuất hiện trong tài liệu 1 và 2 nên danh sách của nó gồm 1 và 2. Nếu dùng bitmap thì cùng thông tin này được biểu diễn bằng ba bit 1, 1, 0.

Điểm khác là bitmap dành một vị trí cho mọi tài liệu, còn danh sách đảo chỉ ghi lại những tài liệu khớp. Em hiểu rằng nếu có ít tài liệu khớp thì danh sách có thể chiếm ít bộ nhớ hơn.

Tuy nhiên, lý do đang tìm giảng viên lại chuyển sang tìm từ trong tài liệu và hai bài toán này có cùng cấu trúc như thế nào chưa được trang nói rõ. Em phải tự nối hai ví dụ.

#### F. Giao hai danh sách đảo — lec12-s05-07 và lec12-s05-08

**Ý tưởng:** Dùng hai con trỏ cùng đi về phía trước để tìm những số xuất hiện trong cả hai danh sách đã sắp thứ tự.

1. Em đặt một con trỏ ở đầu mỗi danh sách.
2. Nếu hai số bằng nhau, em ghi số đó vào kết quả và tiến cả hai con trỏ.
3. Nếu hai số khác nhau, em chỉ tiến con trỏ đang đứng ở số nhỏ hơn.
4. Em dừng khi một danh sách đã hết.

Trong ví dụ, đầu tiên hai bên đều là 1 nên em xuất 1. Sau đó em gặp 2 và 3. Vì danh sách bên kia đã tới 3 và chỉ có thể tăng tiếp, số 2 không thể xuất hiện ở phần còn lại. Em bỏ qua 2 và danh sách thứ nhất hết.

Kết quả là tài liệu 1 chứa cả `data` và `clean`.

Thuật toán này giải được cùng loại truy vấn AND đã gặp với bitmap. Điểm khác là em so sánh trực tiếp các định danh đang có trong danh sách, thay vì xét tất cả vị trí của bitmap.

#### G. Tìm tài liệu chứa ít nhất một số lượng từ khóa cho trước — lec12-s05-09

**Ý tưởng:** Một tài liệu được chấp nhận nếu nó chứa đủ số từ khóa mà truy vấn yêu cầu.

Em hiểu hai trường hợp đặc biệt:

- Nếu cần tất cả các từ, em lấy những tài liệu xuất hiện trong mọi danh sách.
- Nếu chỉ cần một từ, em lấy những tài liệu xuất hiện trong ít nhất một danh sách.

Bài toán này tổng quát hơn phép giao hai danh sách vì em có thể yêu cầu một số lượng từ khóa bất kỳ.

Nhưng nếu có ba từ khóa và chỉ cần khớp hai từ, em chưa biết phải di chuyển các con trỏ thế nào, đếm ở đâu và khi nào xuất một tài liệu. **Cách chạy thuật toán không rút ra được từ trang chiếu** (lec12-s05-09).

### 1.3. Các công thức chính

#### Định nghĩa bitmap — lec12-s05-01

\(1,\ldots,n_r\) là các số hiệu bản ghi. \(A\) là thuộc tính đang xét, còn \(a\) là một giá trị cụ thể của thuộc tính đó.

\(B_a\) là dãy bit ứng với giá trị ấy. Bit thứ \(j\) cho biết bản ghi có số hiệu \(j\) còn tồn tại và có giá trị đang xét hay không.

Em dùng các vị trí mang bit 1 để tìm bản ghi phù hợp. Tập hợp các bitmap ứng với các giá trị của thuộc tính tạo thành chỉ mục bitmap.

Sau khi xóa một bản ghi, \(n_r\) là số vị trí đã cấp hay số bản ghi còn tồn tại thì **không rút ra được từ trang chiếu** (lec12-s05-01 và lec12-s05-04).

#### Phủ định và đếm kết quả — lec12-s05-04

\[
(\operatorname{NOT} B_a)\operatorname{AND} E
\]

- \(B_a\) đánh dấu các bản ghi thỏa điều kiện.
- Phần bù đánh dấu các vị trí không được chọn ban đầu.
- \(E\) đánh dấu những vị trí còn tồn tại.
- AND giữ lại những vị trí đáp ứng cả hai yêu cầu.

Cột \(\Sigma\) cho em biết tổng số bit 1 của hàng. Trong ví dụ, có chín bit 1 sau khi đảo và tám bit 1 sau khi loại vị trí đã xóa.

#### Chi phí tính toán trên bitmap — lec12-s05-05

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

\(n_r\) là số vị trí cần xử lý, \(w\) là số bit mà một từ máy chứa được. Em chia số vị trí cho khả năng xử lý của một từ máy và làm tròn lên vì nhóm cuối chưa đầy vẫn cần một lần xử lý.

Với từ máy 32 bit, 12 vị trí cần một từ. Với 10 000 vị trí, có 312 từ đầy và 16 bit còn lại nên cần tổng cộng 313 từ.

\[
2\left\lceil\frac{n_r}{w}\right\rceil
\]

Hệ số 2 xuất hiện vì mỗi từ phải trải qua hai phép tính, một lần đảo bit và một lần AND với bitmap tồn tại. Ví dụ trên cần 626 phép toán.

Em dùng các kết quả này để ước lượng số phép toán trên từ máy.

#### So sánh dung lượng hai cách biểu diễn — lec12-s05-05

\[
64m<n_r
\]

\(m\) là số bản ghi khớp. Mỗi định danh chiếm 64 bit nên danh sách cần \(64m\) bit. Bitmap cần một bit cho mỗi vị trí nên chiếm \(n_r\) bit.

Em dùng bất đẳng thức này để biết khi nào danh sách chiếm ít bộ nhớ hơn bitmap.

Với 10 000 vị trí:

- Khớp 10 bản ghi thì danh sách chiếm 640 bit.
- Khớp 1 000 bản ghi thì danh sách chiếm 64 000 bit.
- Khớp tối đa 156 bản ghi thì danh sách vẫn gọn hơn bitmap.

Công thức này cho em so sánh dung lượng. Liệu cách biểu diễn gọn hơn có luôn tìm kiếm nhanh hơn hay không thì **không rút ra được từ trang chiếu** (lec12-s05-05).

#### Danh sách đảo và phép giao — lec12-s05-06 và lec12-s05-07

\[
L(\text{data})=[1,2],\qquad B_{\text{data}}=110
\]

Hai cách viết đều cho biết tài liệu 1 và 2 chứa `data`, còn tài liệu 3 không chứa từ này.

Tương tự, \(L(\text{clean})=[1,3]\) và \(L(\text{base})=[2,3]\) cho biết các tài liệu chứa từng từ tương ứng.

\[
L_1\cap L_2
\]

\(L_1,L_2\) là hai danh sách đầu vào. Dấu giao yêu cầu giữ lại những định danh có trong cả hai danh sách. Em dùng kết quả để tìm tài liệu chứa đồng thời hai từ khóa.

#### Số lần so sánh khi trộn — lec12-s05-08

\[
\text{Số lần so sánh}\leq |L_1|+|L_2|
\]

Hai đại lượng ở vế phải là số phần tử của từng danh sách. Tổng của chúng cho em một giới hạn trên của số lần so sánh.

Em có thể suy ra từ thuật toán ở trang trước rằng mỗi lần so sánh có ít nhất một con trỏ tiến lên, nên không thể so sánh mãi.

Trong ví dụ `data` và `clean`, mỗi danh sách có hai phần tử. Thuật toán thực hiện hai lần so sánh, nằm trong giới hạn bốn lần.

#### Chi phí đọc hai danh sách — lec12-s05-08

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu phần đầu là thời gian định vị hai danh sách, phần sau là thời gian truyền các khối chứa chúng.

- \(t_S\) là thời gian cho một lần định vị.
- \(b_1,b_2\) là số khối của mỗi danh sách.
- \(t_T\) là thời gian truyền một khối.

Khi mỗi danh sách chiếm một khối, em thấy phép tính:

\[
2\cdot4+2\cdot0{,}1=8{,}2\text{ ms}.
\]

Em có thể suy ra mỗi lần định vị mất 4 ms và mỗi khối được truyền trong 0,1 ms. Tuy nhiên, nguồn gốc của hai con số này, điều kiện để chỉ cần hai lần định vị và việc công thức đã tính cả thời gian đọc tài liệu kết quả hay chưa thì **không rút ra được đầy đủ từ trang chiếu** (lec12-s05-08).

#### Truy vấn theo ngưỡng — lec12-s05-09

\[
L(x_1),\ldots,L(x_q),\qquad k
\]

\(q\) là số từ khóa được đưa vào truy vấn. Mỗi từ có một danh sách các tài liệu chứa nó. \(k\) là số từ khóa tối thiểu mà một tài liệu phải chứa để được chọn.

- \(k=q\) nghĩa là phải chứa tất cả các từ.
- \(k=1\) nghĩa là chỉ cần chứa một từ.

Em hiểu điều kiện để một tài liệu được chọn. Cách tính kết quả cho trường hợp \(1<k<q\) thì **không rút ra được từ trang chiếu** (lec12-s05-09).

---

## 2. Nhận xét tổng thể dưới góc nhìn sinh viên

*Phạm vi đánh giá là 10 ảnh đính kèm, đối chiếu công thức với `mach.md`. Trang web không truy cập được trong lần kiểm tra này. Tệp Markdown không có dấu `⟨bấm k⟩`, nên các lượt bấm dưới đây là đề xuất trình bày, không phải nhận xét về thứ tự bấm hiện tại.*

**Điểm mạnh nhất của mạch là các ví dụ đủ nhỏ để sinh viên có thể tự chạy thuật toán bằng mắt. Điểm yếu nhất là mối quan hệ giữa các ví dụ chưa được thể hiện thành một câu chuyện xuyên suốt.**

Sinh viên có thể hiểu từng phép AND, OR, NOT và từng bước trộn danh sách, nhưng sau khi học xong vẫn có thể chưa trả lời được ba câu hỏi:

1. Vì sao cần hai cách biểu diễn cho cùng một tập kết quả?
2. Khi nào nên sử dụng bitmap, khi nào nên sử dụng danh sách đảo?
3. Khi có nhiều danh sách, làm thế nào để tiếp tục sử dụng ý tưởng vừa học?

### Những chỗ nên sửa theo thứ tự ưu tiên

1. **lec12-s05-09:** Bài toán cuối mới có đầu vào và đầu ra, chưa có ví dụ chạy thuật toán.
2. **lec12-s05-05 → lec12-s05-06:** Thiếu bước chuyển trực quan từ bitmap sang danh sách đảo.
3. **lec12-s05-00 → lec12-s05-03:** Lợi ích giảm đọc dữ liệu xuất hiện khá muộn.
4. **lec12-s05-08:** Bất biến, số lần so sánh và chi phí đọc đĩa chưa được nối trực tiếp với hình thuật toán.
5. **lec12-s05-04 → lec12-s05-05:** Thiếu hình giải thích từ máy, bit dư và sự khác nhau giữa vị trí bản ghi, từ máy, khối dữ liệu.

## 3. Gợi ý trình bày lại từng trang

### lec12-s05-00 — Mở đầu bằng một nhu cầu tìm kiếm

Câu mở đầu hiện tại diễn đạt đúng ý đồ kỹ thuật, nhưng sinh viên chưa có tình huống cụ thể để cảm nhận vì sao cần làm như vậy. Cụm “tập số bản ghi” cũng dễ bị hiểu thành số lượng bản ghi.

**Đề xuất giữ tên phần và thay nội dung dẫn nhập bằng một câu hỏi:**

> Có 12 giảng viên lưu trong 4 khối dữ liệu. Muốn biết bao nhiêu người thuộc khoa Máy tính hoặc Vật lý và có lương từ 80 000, ta có cần đọc cả 4 khối không?

**Hình đề xuất:** Vẽ bốn hình chữ nhật cạnh nhau, mỗi hình chứa ba bản ghi.

- Khối 1 chứa 1, 2, 3.
- Khối 2 chứa 4, 5, 6.
- Khối 3 chứa 7, 8, 9.
- Khối 4 chứa 10, 11, 12.

Bên dưới có hai dòng:

- Cách đang nghĩ tới — Đọc cả 4 khối rồi kiểm tra từng người.
- Cách sẽ học — Tìm trước số hiệu những người phù hợp.

Chưa cần tiết lộ đáp án. Đến lec12-s05-03, đưa lại chính hình này để sinh viên thấy câu hỏi mở đầu đã được giải quyết.

Câu dẫn cuối trang có thể viết:

> Bitmap và danh sách đảo là hai cách biểu diễn tập định danh. Ta có thể kết hợp các tập này trước khi đọc dữ liệu gốc.

### lec12-s05-01 — Cho thấy một bit được sinh ra như thế nào

Ví dụ giao hai điều kiện rất tốt vì chỉ có một vị trí chung. Tuy nhiên, bảng hiện tại bắt đầu từ hai bitmap đã được xây dựng xong.

**Hình đề xuất:** Đặt một bảng dữ liệu thu nhỏ phía trên bitmap, chỉ cần ba bản ghi minh họa.

- Bản ghi 2 thuộc Finance, lương khác 80 000.
- Bản ghi 9 là Singh, thuộc Finance, lương 80 000.
- Bản ghi 12 thuộc khoa khác, lương 80 000.

Dùng đường nối từ từng ô thuộc tính xuống bit tương ứng. Riêng bản ghi 9 có hai đường nối cùng cột.

**Thứ tự bấm đề xuất:**

1. Hiện câu hỏi “Ai thuộc Finance và có lương đúng 80 000?”.
2. Hiện hàng Finance và làm nổi hai vị trí 2, 9.
3. Hiện hàng lương và làm nổi hai vị trí 9, 12.
4. Hiện hàng AND, chỉ giữ cột 9.
5. Hiện định nghĩa tổng quát.

Khi đưa định nghĩa, đặt ngay cạnh hình một chú thích:

\[
B_{\text{Finance}}[9]=1
\]

> Bit thứ 9 bằng 1 vì Singh thuộc khoa Finance.

Như vậy, sinh viên có thể chỉ tay vào từng thành phần của định nghĩa.

**Chi tiết trình bày:** Chữ “Singh” hiện chạm đường biên cột 9. Nên đặt tên trong một nhãn riêng có mũi tên chỉ vào cột tương ứng. Các đường kẻ chia nhóm ba bản ghi cũng cần ghi rõ là ranh giới khối dữ liệu.

### lec12-s05-02 — Để sinh viên tự thực hiện phép OR

Trang có tiêu đề “Ba truy vấn bitmap” nhưng trên mặt trang chỉ thấy ký hiệu (a), (b). Đến lec12-s05-04, sinh viên có thể đoán NOT là truy vấn thứ ba, song mối liên hệ chưa được đánh dấu rõ.

**Đề xuất viết trọn ba câu hỏi của ví dụ:**

- (a) Ai thuộc Comp. Sci. hoặc Physics?
- (b) Trong số đó, bao nhiêu người có lương từ 80 000?
- (c) Sau khi Einstein bị xóa, còn bao nhiêu người không thuộc Comp. Sci.?

Ở trang này, tập trung giải (a) và đặt câu hỏi (b).

**Hình đề xuất:** Giữ bảng 12 cột hiện tại, bổ sung cách tô có chủ đích.

- Các bit 1 của Comp. Sci. ở vị trí 1, 7, 11 dùng nền xanh nhạt.
- Các bit 1 của Physics ở vị trí 4, 6 dùng nền cam nhạt.
- Hàng OR giữ màu từ hàng đã đóng góp bit 1.
- Bên phải hàng OR ghi “5 giảng viên”.

Khi hiện hàng lương, cho sinh viên dự đoán vị trí nào sẽ bị loại trước khi chuyển trang.

Cần nhấn mạnh sự khác nhau giữa **lương đúng 80 000** ở lec12-s05-01 và **lương từ 80 000** ở trang này. Có thể thêm chú thích ngắn rằng bitmap theo ngưỡng đã được chuẩn bị trước để tập trung vào phép kết hợp điều kiện.

### lec12-s05-03 — Biến kết quả bitmap thành lợi ích đọc đĩa

Đây là trang quan trọng nhất để giải thích vì sao bitmap hữu ích trong bài giảng về dữ liệu ngoài bộ nhớ.

Hiện tại, kết luận “chỉ đọc khối 2 và 4” nằm trong một câu văn. Sinh viên phải tự đối chiếu hàng kết quả với hàng khối.

**Đề xuất thay hàng số khối bằng hình bốn khối dữ liệu thực sự.**

- Khối 1 chứa 1, 2, 3, tô xám.
- Khối 2 chứa **4**, 5, **6**, tô xanh.
- Khối 3 chứa 7, 8, 9, tô xám.
- Khối 4 chứa 10, **11**, 12, tô xanh.

Kẻ ba mũi tên từ ba bit 1 xuống các bản ghi 4, 6 và 11. Hai mũi tên đầu cùng đi vào một khối.

Sau đó hiện lần lượt hai câu hỏi:

> **Cần đếm?** Có 3 bit 1. Đọc 0 khối dữ liệu gốc.

> **Cần lấy tên?** Ba bản ghi nằm trong 2 khối. Đọc khối 2 và 4.

Nên thêm chú thích nhỏ “Chỉ tính số khối của bảng dữ liệu, chưa tính chi phí đọc chỉ mục”.

Hình này giúp sinh viên nhận ra hai điều quan trọng: số bản ghi khớp có thể khác số khối cần đọc và một truy vấn đếm có thể được trả lời ngay từ chỉ mục.

### lec12-s05-04 — Cho sinh viên nhìn thấy phép NOT sai trước khi sửa

Đây là một trong những ví dụ tốt nhất của phần bitmap. Trường hợp Einstein đã xóa tạo ra lý do cụ thể để giới thiệu bitmap tồn tại.

Có thể tăng hiệu quả bằng cách thay đổi trình tự giải thích.

**Tiêu đề đề xuất:** “Vì sao đảo bit lại đếm thừa một người?”

**Thứ tự bấm đề xuất:**

1. Thông báo vừa xóa Einstein ở vị trí 4.
2. Đặt câu hỏi (c) về những người không thuộc Comp. Sci.
3. Hiện hàng bù và kết quả 9.
4. Phóng to riêng cột 4, đánh dấu đỏ bit 1 vừa sinh ra.
5. Hiện bitmap tồn tại và thực hiện AND.
6. Đổi kết quả từ 9 thành 8.

**Hình phóng to cột 4** nên có bốn dòng:

- Thuộc Comp. Sci.? — 0.
- Sau khi đảo — 1.
- Còn tồn tại? — 0.
- Được giữ lại? — 0.

Kết luận bằng lời:

> Đảo bit chọn cả những vị trí trống. Bitmap tồn tại giúp ta chỉ giữ các bản ghi còn sống.

Nên bổ sung định nghĩa đầy đủ của \(E\), gồm cả ý nghĩa của bit 1 và bit 0. Đồng thời nêu rõ ví dụ vẫn giữ 12 vị trí sau khi xóa, trong đó 11 vị trí còn bản ghi.

**Chi tiết trình bày:** Nhãn “Einstein (xóa)” đang tràn ra khỏi cột 4 và bị đường kẻ dọc đi xuyên qua. Đặt nhãn bên dưới bảng với mũi tên hướng lên sẽ rõ hơn.

### lec12-s05-05 — Tách chi phí tính toán và chi phí lưu trữ

Trang này đang đảm nhiệm hai nhiệm vụ tương đối lớn:

- Giải thích vì sao phép toán bitmap nhanh.
- Giải thích khi nào bitmap tốn nhiều bộ nhớ hơn danh sách định danh.

Nên tách thành hai trang hoặc hai trạng thái trình chiếu độc lập.

#### Phần A. Một phép toán xử lý bao nhiêu bản ghi?

**Hình đề xuất:** Vẽ hai dãy bitmap 12 bit từ ví dụ trước, mỗi dãy đặt trong một khung 32 ô. Mười hai ô đầu có dữ liệu, 20 ô cuối tô xám và ghi “bit đệm”.

Bên dưới vẽ một phép AND giữa hai khung, cho ra một khung kết quả.

Chú thích lớn:

> Máy xử lý cả 12 vị trí bằng một phép AND trên từ 32 bit.

Tiếp theo, minh họa trường hợp 10 000 vị trí bằng một dãy các hộp:

- Hộp 1 chứa 32 bit.
- Hộp 2 chứa 32 bit.
- Dấu ba chấm.
- Hộp 312 chứa 32 bit.
- Hộp 313 chứa 16 bit dữ liệu và 16 bit đệm.

Đến đây mới đưa công thức làm tròn lên. Với NOT, vẽ hai thao tác nối tiếp trên mỗi hộp và chỉ rõ các bit đệm của \(E\) bằng 0 để chúng không bị tính vào kết quả.

Cần phân biệt ba đơn vị sinh viên vừa gặp:

- Bit tương ứng với một vị trí bản ghi.
- Từ máy là nhóm bit được xử lý cùng lúc.
- Khối đĩa là đơn vị đọc dữ liệu từ thiết bị lưu trữ.

#### Phần B. Có đáng lưu rất nhiều số 0 không?

Đây nên là trang chuyển tiếp sang chỉ mục đảo.

**Hình đề xuất:** Vẽ hai cặp thanh ngang so sánh dung lượng với cùng 10 000 vị trí.

- Khi có 10 bản ghi khớp, bitmap dài 10 000 bit và danh sách dài 640 bit.
- Khi có 1 000 bản ghi khớp, bitmap dài 10 000 bit và danh sách dài 64 000 bit.

Đặt nhãn số trực tiếp trên từng thanh. Giữ nguyên thang đo để hình thể hiện đúng sự chênh lệch.

Sau đó hiện:

\[
64m<n_r
\]

Và giải thích ngưỡng bằng hai giá trị sát nhau:

\[
64\cdot156=9\,984,\qquad
64\cdot157=10\,048.
\]

Sinh viên sẽ thấy ngay vì sao đáp án là 156.

Ghi rõ đây là so sánh dung lượng biểu diễn thô với định danh 64 bit, chưa xét nén và chi phí quản lý cấu trúc.

Kết trang bằng câu hỏi dẫn sang phần tiếp theo:

> Nếu chỉ có rất ít bit 1, tại sao ta không lưu riêng vị trí của chúng?

### lec12-s05-06 — Dùng cùng một tập kết quả để chuyển sang chỉ mục đảo

Trang hiện tại có một liên kết rất tốt giữa \(L(\text{data})=[1,2]\) và \(B_{\text{data}}=110\). Tuy nhiên, ví dụ chỉ có ba tài liệu nên sinh viên chưa cảm nhận được lý do tiết kiệm dung lượng vừa học.

**Đề xuất bắt đầu bằng chính kết quả của lec12-s05-03.**

Vẽ hai cách biểu diễn cạnh nhau:

\[
\underbrace{000101000010}_{\text{12 vị trí}}
\quad\longleftrightarrow\quad
\underbrace{[4,6,11]}_{\text{3 định danh}}
\]

Nối từng bit 1 với số hiệu tương ứng trong danh sách.

Chú thích:

> Cùng một tập kết quả có thể được lưu bằng dãy bit hoặc danh sách các vị trí mang bit 1.

Sau đó mới chuyển sang ví dụ tài liệu.

**Hình chỉ mục đảo đề xuất:**

Bên trái là ba tài liệu hiện có. Bên phải là ba từ trong từ điển cùng các danh sách:

- `data` → [1, 2]
- `clean` → [1, 3]
- `base` → [2, 3]

Khi bấm vào `data`, làm nổi hai lần xuất hiện trong tài liệu 1 và 2, đồng thời hiện hai đường nối sang danh sách [1, 2].

Nhờ vậy, sinh viên hiểu được chữ **đảo**:

> Dữ liệu ban đầu cho biết mỗi tài liệu có những từ nào. Chỉ mục đảo cho biết mỗi từ nằm trong những tài liệu nào.

Nên bổ sung một câu về việc mỗi định danh chỉ xuất hiện một lần trong danh sách của một từ, kể cả khi từ đó lặp lại nhiều lần trong tài liệu.

### lec12-s05-07 — Giữ hình ba bước, bổ sung lý do bỏ qua phần tử

Đây là **trang trực quan nhất của mạch**. Hình có con trỏ, trạng thái đã duyệt, kết quả tích lũy và điều kiện dừng. Sinh viên có thể tự mô phỏng thuật toán.

Hai điểm có thể cải thiện:

**Thứ nhất, đặt câu hỏi tìm kiếm trước thuật toán.**

> Tài liệu nào chứa cả `data` và `clean`?

Sau đó đặt cạnh nhau hai cách giải:

- Bitmap — AND hai hàng bit.
- Danh sách đảo — tìm các số chung của hai danh sách.

Điều này nối thuật toán mới với kiến thức vừa học.

**Thứ hai, làm nổi lý do được phép bỏ số nhỏ hơn.**

Ở khung thứ hai, khi so sánh 2 và 3, đặt một mũi tên từ số 3 hướng sang phải với chú thích:

> Các số còn lại ở hàng này đều từ 3 trở lên.

Gạch chéo số 2 và ghi:

> Số 2 không còn cơ hội khớp.

Đây là trực giác cốt lõi của thuật toán, cũng là tiền đề cho phần chứng minh sau đó.

Nếu có thêm một lượt bấm, nên dùng một ví dụ dài hơn để sinh viên thực hành cả hai trường hợp tiến con trỏ:

- Danh sách thứ nhất gồm [1, 4, 6, 7, 11].
- Danh sách thứ hai gồm [2, 4, 6, 9, 11, 12].

Kết quả chính là [4, 6, 11] của ví dụ bitmap trước đó. Ví dụ này giúp sinh viên thấy hai thuật toán trả về cùng một tập kết quả.

### lec12-s05-08 — Nối bất biến và chi phí với chuyển động của con trỏ

Trang này chứa ba tầng kiến thức: tính đúng đắn, chi phí tính toán và chi phí vào/ra. Cả ba đều có giá trị nhưng đang được trình bày khá độc lập.

#### A. Giải thích bất biến bằng một trạng thái cụ thể

Cụm “số đã qua nhỏ hơn hai số đang chỉ” khá khó hình dung nếu sinh viên không còn nhìn thấy hai con trỏ.

Nên giữ lại hình khung thứ hai của lec12-s05-07, chia mỗi danh sách thành hai vùng:

- Vùng xám bên trái đã xử lý.
- Vùng trắng bên phải còn phải xét.

Đặt kết quả [1] dưới vùng đã xử lý.

Viết bất biến thành hai ý dễ kiểm tra:

> Mọi số chung trong phần đã đi qua đều đã được đưa vào kết quả.
> Mọi số bị bỏ qua đều không thể khớp với phần còn lại của danh sách kia.

Sau đó giải thích ngắn ba thời điểm chứng minh:

1. Ban đầu chưa đi qua phần tử nào nên bất biến đúng.
2. Mỗi bước hoặc xuất một số chung, hoặc loại một số chắc chắn không thể khớp.
3. Khi một danh sách hết, không thể tìm thêm số chung.

Đến đây sinh viên có thể tự kể lại vì sao thuật toán đúng.

#### B. Đếm số lần so sánh từ số lần tiến con trỏ

Vẽ mỗi phần tử như một ô mà con trỏ chỉ có thể đi qua một lần.

Dưới hình ghi:

> Mỗi lần so sánh làm ít nhất một con trỏ tiến lên. Hai con trỏ chỉ có thể tiến qua tổng số phần tử của hai danh sách.

Sau đó mới hiện:

\[
\text{Số lần so sánh}\leq |L_1|+|L_2|.
\]

Trong ví dụ, lần so sánh đầu làm hai con trỏ cùng tiến, lần thứ hai làm một con trỏ tiến. Điều này giải thích trực tiếp vì sao chỉ cần hai lần so sánh dù có bốn phần tử.

#### C. Vẽ đường đọc hai danh sách trên đĩa

Công thức chi phí đọc đĩa nên có một hình riêng.

Vẽ một dãy khối trên đĩa, trong đó:

- Danh sách thứ nhất nằm trong một vùng khối liên tiếp.
- Danh sách thứ hai nằm trong một vùng khác.
- Hai mũi tên cong biểu diễn hai lần định vị.
- Các mũi tên ngang biểu diễn việc đọc tuần tự từng vùng.

Gắn nhãn \(t_S\) vào mỗi mũi tên cong và \(t_T\) vào thời gian truyền một khối.

Sau đó đặt công thức dưới hình:

\[
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối của hai danh sách}}.
\]

Ghi rõ giả thiết của mô hình: mỗi danh sách được lưu liên tục, đọc toàn bộ hai danh sách, chưa có sẵn trong bộ nhớ và chưa tính chi phí lấy tài liệu kết quả.

Với ví dụ \(t_S=4\) ms, \(t_T=0{,}1\) ms, mỗi danh sách một khối, hãy vẽ một thanh thời gian gồm:

- 4 ms định vị.
- 0,1 ms truyền.
- 4 ms định vị.
- 0,1 ms truyền.

Tổng cộng 8,2 ms, trong đó riêng định vị đã chiếm 8 ms.

Đây là một kết luận đáng để sinh viên nhớ trong bài về dữ liệu ngoài bộ nhớ: dù chỉ so sánh hai lần, chi phí đọc dữ liệu vẫn có thể đáng kể.

### lec12-s05-09 — Hoàn thiện bài toán ít nhất \(k\) trong \(q\) từ khóa

Đây là trang cần bổ sung nhiều nhất. Khoảng trống lớn trên trang đủ để trình bày một ví dụ và thuật toán ngắn.

**Câu hỏi mở đầu đề xuất:**

> Tìm những tài liệu chứa ít nhất hai trong ba từ `data`, `clean`, `base`.

Có thể giữ ba tài liệu cũ và bổ sung tài liệu 4 chỉ chứa `data` để xuất hiện cả trường hợp đạt và không đạt ngưỡng.

**Hình đề xuất:** Vẽ ba hàng danh sách đã sắp tăng:

- `data` → [1, 2, 4]
- `clean` → [1, 3]
- `base` → [2, 3]

Mỗi hàng có một con trỏ. Phía dưới đặt một vùng đếm số danh sách đang cùng chỉ vào định danh nhỏ nhất.

**Cho hiện lần lượt bốn trạng thái:**

1. Định danh nhỏ nhất là 1. Hai danh sách cùng có 1. Xuất 1 và tiến hai con trỏ tương ứng.
2. Định danh nhỏ nhất là 2. Hai danh sách cùng có 2. Xuất 2.
3. Định danh nhỏ nhất là 3. Hai danh sách cùng có 3. Xuất 3.
4. Chỉ còn 4 trong một danh sách. Không đủ hai từ khóa nên loại 4.

Kết quả là [1, 2, 3].

Từ hình đó, rút ra thuật toán:

1. Nhìn các định danh ở đầu những danh sách chưa hết.
2. Chọn định danh nhỏ nhất hiện tại.
3. Đếm có bao nhiêu danh sách đang chỉ vào định danh đó.
4. Nếu số đếm đạt ngưỡng \(k\), đưa định danh vào kết quả.
5. Tiến tất cả con trỏ đang chỉ vào định danh vừa xét và lặp lại.

**Vì sao đúng?** Các danh sách đều tăng nghiêm ngặt. Khi đang xét định danh nhỏ nhất, những danh sách đã đứng ở số lớn hơn không thể chứa nó trong phần còn lại. Vì thế có thể quyết định ngay một tài liệu có đủ số từ khóa hay không.

Cuối trang, cho thay đổi ngưỡng trên cùng một ví dụ:

- \(k=1\) cho kết quả [1, 2, 3, 4].
- \(k=2\) cho kết quả [1, 2, 3].
- \(k=3\) cho kết quả rỗng.

Sinh viên sẽ trực tiếp nhìn thấy OR và AND là hai trường hợp biên của cùng một bài toán.

---

## 4. Đề xuất tổ chức lại toàn mạch

### Dùng một câu hỏi xuyên suốt

Mạch này có thể được tổ chức quanh một câu hỏi duy nhất:

> **Làm thế nào kết hợp nhiều điều kiện tìm kiếm trước khi đọc dữ liệu gốc?**

Từ đó, chia thành bốn chặng.

**Chặng 1 — Tìm trước những bản ghi cần đọc**
*lec12-s05-00 đến lec12-s05-03*

Đặt bài toán giảng viên, xây dựng bitmap, chạy AND và OR, rồi quay lại đếm số khối tiết kiệm được.

**Chặng 2 — Hiểu cách máy tính xử lý bitmap**
*lec12-s05-04 và lec12-s05-05*

Xử lý bản ghi đã xóa, giải thích từ máy, tính số phép toán và nhận ra hạn chế về dung lượng khi có ít bản ghi khớp.

**Chặng 3 — Chỉ lưu những vị trí mang bit 1**
*lec12-s05-06 đến lec12-s05-08*

Chuyển cùng một tập kết quả sang danh sách định danh, giới thiệu chỉ mục đảo, chạy thuật toán giao, giải thích tính đúng đắn và chi phí.

**Chặng 4 — Mở rộng từ hai điều kiện sang nhiều điều kiện**
*lec12-s05-09*

Dùng nhiều con trỏ để đếm số từ khóa khớp, sau đó nhận ra AND và OR là các trường hợp đặc biệt.

### Thêm một trang tổng kết bằng hình

Sau lec12-s05-09, nên có một trang tổng kết quay lại ví dụ giảng viên.

Nửa trái trình bày phép AND giữa hai bitmap. Nửa phải trình bày phép giao giữa hai danh sách đã sắp tăng. Cả hai cùng có mũi tên dẫn xuống một kết quả duy nhất:

\[
\boxed{[4,6,11]}
\]

Bên dưới là hình bốn khối dữ liệu, chỉ khối 2 và 4 được làm nổi.

Ba dòng kết luận:

- **Bitmap** xử lý đồng thời nhiều vị trí bằng phép toán trên từ máy.
- **Danh sách đảo** chỉ lưu các định danh khớp và có thể trộn theo thứ tự.
- **Cả hai** cho phép kết hợp điều kiện trước khi truy cập bản ghi gốc.

Một câu hỏi kiểm tra cuối mạch có thể là:

> Có một triệu tài liệu nhưng chỉ mười tài liệu chứa một từ khóa hiếm. Em muốn biểu diễn tập kết quả bằng cách nào? Nếu phải tìm đồng thời hai từ khóa hiếm, em sẽ kết hợp chúng ra sao?

Nếu sinh viên có thể tự trả lời và giải thích bằng hình, mục tiêu của mạch đã đạt được.

## 5. Chấm điểm hiện trạng

Điểm dưới đây đánh giá 10 trang hiện tại theo khả năng tự học từ mặt trang, chưa tính các cải tiến đề xuất. Phần minh họa phép toán bitmap và giao hai danh sách khá tốt. Điểm bị giảm chủ yếu ở bước chuyển giữa hai cách biểu diễn, phần giải thích mô hình chi phí và thuật toán truy vấn theo ngưỡng còn thiếu.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

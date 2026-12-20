# Nhận xét của Codex: storyboard mạch 5 "— Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Bitmap Index và chỉ mục đảo", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 12 — Mạch 5: Bitmap Index và chỉ mục đảo

## 1. Kể lại như sinh viên

*Phần này chỉ sử dụng nội dung “Mặt trang” và mô tả hình dự kiến, kể cả ba khung hình trộn danh sách ở `lec12-s05-07`. Em chưa sử dụng lời giảng, ghi chú nguồn hay mục đích thiết kế của từng trang.*

### 1.1. Ý đồ của phần này

Em cần tìm những giảng viên thỏa nhiều điều kiện cùng lúc, hoặc những tài liệu chứa các từ khóa mình quan tâm. Em học cách biểu diễn điều kiện bằng dãy bit để kết hợp chúng nhanh, sau đó học cách lưu danh sách tài liệu theo từng từ và trộn các danh sách để tìm kết quả. Cuối cùng, em gặp bài toán tìm tài liệu chứa đủ một số từ khóa cho trước.

Tuy nhiên, em chưa giải thích được hai điều:

- `lec12-s05-00`, `lec12-s05-01` — Vì sao những chỉ mục đã học trước đó khiến việc kết hợp nhiều điều kiện trở nên bất tiện? **Không rút ra được từ trang chiếu.**
- `lec12-s05-05`, `lec12-s05-06` — Vì sao đang dùng bitmap lại chuyển sang danh sách khi tìm từ khóa? Em thấy có một điều kiện so sánh dung lượng, nhưng chưa biết áp dụng nó vào tài liệu như thế nào. **Không rút ra được từ trang chiếu.**

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng của em:** Mỗi giá trị cần tìm có một hàng đánh dấu những bản ghi mang giá trị đó.

Em hiểu cách làm như sau:

1. Đánh số các bản ghi.
2. Với mỗi giá trị của thuộc tính, lập một hàng gồm các số 0 và 1.
3. Bản ghi nào có giá trị đang xét thì đánh dấu 1 ở vị trí tương ứng.
4. Khi truy vấn, lấy những hàng đánh dấu liên quan ra để tính.

Chẳng hạn, hàng Finance đánh dấu người thứ 2 và thứ 9. Hàng lương đúng 80 000 đánh dấu người thứ 9 và thứ 12. Chỉ người thứ 9 được đánh dấu ở cả hai hàng, đó là Singh.

Em hiểu vì sao cách này tìm được người thỏa cả hai điều kiện. Nhưng cách biểu diễn này tiết kiệm công việc gì so với chỉ mục băm hoặc B+-Tree đã học thì **không rút ra được từ trang chiếu** (`lec12-s05-01`).

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01` đến `lec12-s05-04`

**Ý tưởng của em:** Muốn biết một người có thỏa truy vấn hay không, em nhìn các dấu ở cùng vị trí trong những hàng điều kiện.

- **OR:** Chỉ cần một trong hai hàng đánh dấu thì em giữ bản ghi.
- **AND:** Cả hai hàng đều đánh dấu thì em mới giữ bản ghi.

Với ví dụ hai khoa và mức lương:

1. Em lấy hàng Comp. Sci. và hàng Physics.
2. Em giữ những người thuộc ít nhất một trong hai khoa, được các vị trí 1, 4, 6, 7, 11.
3. Em đối chiếu năm vị trí này với hàng lương từ 80 000.
4. Em còn các vị trí 4, 6, 11.
5. Em đếm được ba người là Einstein, Gold và Brandt.

Khác với ví dụ Finance ban đầu, em có thể dùng kết quả của một phép toán làm đầu vào cho phép toán tiếp theo.

Em cũng biết máy xử lý nhiều vị trí cùng lúc bằng một từ máy. Tuy nhiên, từ ba vị trí kết quả, em cần đọc cụ thể bao nhiêu khối và đó là những khối nào thì **không rút ra được từ trang chiếu** (`lec12-s05-03`).

#### C. Phủ định và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng của em:** Muốn tìm người không thuộc một khoa, em đảo các dấu của khoa đó rồi loại những vị trí đã bị xóa.

Các bước em có thể kể lại:

1. Lấy hàng Comp. Sci.
2. Đổi các số 0 thành 1 và các số 1 thành 0.
3. Lấy hàng đánh dấu những bản ghi còn tồn tại.
4. Chỉ giữ những vị trí vừa được chọn ở bước đảo, vừa còn tồn tại.
5. Đếm kết quả.

Em hiểu phép phủ định khác AND và OR ở chỗ nó có thể chọn lại một vị trí đã bị xóa. Vì vậy cần thêm hàng kiểm tra tồn tại.

Em có thể kiểm tra đáp số bằng cách lấy 11 người còn lại trừ ba người thuộc Comp. Sci., được tám người.

Nhưng nếu phải chỉ trên hình **bit nào bị chọn nhầm sau khi đảo, hàng tồn tại đã sửa bit ấy ra sao**, em không có hình hoặc hàng kết quả trung gian để đối chiếu. **Không rút ra được từ trang chiếu** (`lec12-s05-04`).

#### D. Chỉ mục đảo — `lec12-s05-06`

**Ý tưởng của em:** Thay vì tìm từng tài liệu để xem nó chứa từ nào, em tra một từ để biết ngay những tài liệu nào chứa nó.

Em có thể tự lập chỉ mục từ ví dụ:

1. Đọc tài liệu thứ nhất, ghi số 1 vào danh sách của `data` và `clean`.
2. Đọc tài liệu thứ hai, ghi số 2 vào danh sách của `data` và `base`.
3. Đọc tài liệu thứ ba, ghi số 3 vào danh sách của `clean` và `base`.
4. Giữ các số tài liệu trong mỗi danh sách theo thứ tự tăng dần.

Kết quả là `data` có 1 và 2, `clean` có 1 và 3, `base` có 2 và 3.

Điểm khác với bitmap mà em nhận ra là danh sách chỉ ghi số của những tài liệu có chứa từ. Bitmap dành một vị trí cho mọi bản ghi.

Em chưa biết tại sao đặc điểm này lại đặc biệt có lợi cho truy vấn từ khóa trên kho tài liệu lớn. **Không rút ra được từ trang chiếu** (`lec12-s05-05`, `lec12-s05-06`).

#### E. Trộn hai danh sách đảo để tìm giao — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng của em:** Đặt một ngón tay trên mỗi danh sách đã xếp, rồi cùng đi về phía trước để tìm các số xuất hiện ở cả hai bên.

Với truy vấn `data AND clean`, em làm như sau:

1. Đặt hai con trỏ ở đầu hai danh sách.
2. Cả hai cùng chỉ số 1. Em ghi số 1 vào kết quả rồi dịch cả hai con trỏ.
3. Bây giờ một bên là 2, bên kia là 3.
4. Em dịch con trỏ ở số 2, vì bên kia đã đến 3 và sau đó chỉ có thể gặp số lớn hơn.
5. Danh sách `data` hết. Em dừng.

Kết quả là tài liệu 1, sau hai lần so sánh.

Em hiểu cách này khác bitmap ở chỗ em chỉ đi qua những số thực sự có trong danh sách. Em cũng hiểu vì sao không cần quay lại tìm số 2.

Tuy nhiên, có hai giới hạn:

- `lec12-s05-06`, `lec12-s05-07` — Em biết OR là lấy hợp, AND NOT là lấy hiệu, nhưng khi chạy hai con trỏ thì lúc nào xuất, lúc nào bỏ và khi một danh sách hết phải xử lý phần còn lại thế nào? **Không rút ra được từ trang chiếu.**
- `lec12-s05-08` — Em đọc được rằng những số đã đi qua đều nhỏ hơn hai số đang xét. Chỉ với phát biểu đó, em chưa chứng minh được rằng mọi số cần lấy đã được xuất đủ và đúng một lần. **Không rút ra được từ trang chiếu.**

#### F. Tìm tài liệu chứa ít nhất \(k\) trong \(q\) từ khóa — `lec12-s05-09`

**Ý tưởng của em:** Một tài liệu được chọn nếu nó xuất hiện trong đủ số danh sách từ khóa.

Em có thể làm bằng tay với ba tài liệu trước đó. Nếu yêu cầu ít nhất hai trong ba từ, cả ba tài liệu đều đạt vì mỗi tài liệu chứa hai từ.

Điểm mới là em không cần tài liệu chứa tất cả các từ, cũng không chỉ cần chứa một từ.

Còn cách tổ chức việc trộn nhiều danh sách, chọn số tài liệu tiếp theo, đếm số lần xuất hiện và cập nhật các danh sách thì **không rút ra được từ trang chiếu** (`lec12-s05-09`). Trang đang đặt câu hỏi để em tự giải.

### 1.3. Các công thức và ký hiệu chính

#### Bitmap của một giá trị — `lec12-s05-01`

\[
B_a[j]=1\quad\text{khi bản ghi }j\text{ có }A=a.
\]

Em hiểu \(A\) là thuộc tính đang xét, \(a\) là giá trị cần tìm, \(j\) là vị trí bản ghi. Em đọc bit ở vị trí đó để biết bản ghi có khớp điều kiện hay không.

Tập hợp các hàng như vậy cho mọi giá trị tạo thành chỉ mục bitmap.

Việc xử lý những vị trí không còn bản ghi ngay trong định nghĩa này chưa rõ. **Không rút ra được từ trang chiếu** (`lec12-s05-01`).

#### Phủ định có kiểm tra tồn tại — `lec12-s05-04`

\[
\overline X\land E
\]

Em hiểu \(X\) là hàng của điều kiện cần phủ định. Dấu gạch trên là đảo từng bit. \(E\) giúp giữ lại những vị trí còn bản ghi. Kết quả dùng để tìm các bản ghi còn tồn tại và không thỏa điều kiện ban đầu.

Em hiểu chức năng của từng thành phần, nhưng chưa thấy chúng biến đổi trên chính ví dụ Einstein.

#### Số phép toán trên từ máy — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em hiểu:

- \(n_r\) là số bản ghi cần biểu diễn.
- \(w\) là số bit mà một từ máy chứa được.
- Chia hai số để biết cần bao nhiêu từ máy.
- Làm tròn lên vì phần còn dư vẫn cần một từ máy.

Với từ máy 32 bit, 12 bản ghi vừa trong một từ. Với 10 000 bản ghi, em cần 313 từ. Nếu mỗi từ thực hiện một phép AND, tổng cộng có 313 phép AND.

Tuy nhiên, ở trang trước, phép phủ định cần cả đảo bit lẫn AND với hàng tồn tại. Em chưa biết bảng chi phí đang tính riêng thao tác đảo hay tính toàn bộ truy vấn phủ định. **Không rút ra được từ trang chiếu** (`lec12-s05-04`, `lec12-s05-05`).

#### Điều kiện danh sách gọn hơn bitmap — `lec12-s05-05`

\[
64m<n_r
\]

Em đoán 64 là số bit để ghi một số bản ghi, vế trái là dung lượng danh sách và vế phải là dung lượng bitmap.

Nhưng \(m\) cụ thể đếm gì, tại sao lại nhân với 64 và một từ khóa xuất hiện bao nhiêu lần thì nên lưu danh sách? **Không rút ra được đầy đủ từ trang chiếu** (`lec12-s05-05`).

#### Các phép toán trên danh sách đảo — `lec12-s05-06`

\[
L(x)\cap L(y),\qquad L(x)\cup L(y),\qquad L(x)\setminus L(y)
\]

Em hiểu mỗi danh sách chứa số của các tài liệu có từ tương ứng.

- Giao lấy tài liệu chứa cả hai từ.
- Hợp lấy tài liệu chứa ít nhất một từ.
- Hiệu lấy tài liệu chứa từ thứ nhất và không chứa từ thứ hai.

Với `data` và `clean`, em tự tính được các kết quả lần lượt là \(\{1\}\), \(\{1,2,3\}\) và \(\{2\}\).

#### Cận số lần so sánh — `lec12-s05-08`

\[
\text{Số lần so sánh}\leq |L_1|+|L_2|
\]

Em hiểu hai số hạng đếm số phần tử của hai danh sách. Sau mỗi lần so sánh, ít nhất một con trỏ đi tới. Tổng số lần di chuyển bị giới hạn bởi tổng độ dài hai danh sách.

Trong ví dụ, mỗi danh sách có hai phần tử. Cận là bốn lần so sánh, còn thực tế chỉ cần hai lần.

#### Thời gian đọc hai danh sách — `lec12-s05-08`

\[
2t_S+(b_1+b_2)t_T
\]

Em hiểu:

- \(t_S\) là thời gian định vị.
- Số 2 ứng với hai danh sách cần tìm đến.
- \(b_1,b_2\) là số khối của từng danh sách.
- \(t_T\) là thời gian truyền một khối.

Ví dụ mỗi danh sách chiếm một khối. Hai lần định vị mất 8 ms, truyền hai khối mất 0,2 ms, tổng cộng 8,2 ms.

Em hiểu cách thay số. Tuy nhiên, nếu các khối của một danh sách nằm rải rác thì có còn chỉ cần hai lần định vị hay không, và 8,2 ms đã bao gồm việc tra từ khóa chưa, **không rút ra được đầy đủ từ trang chiếu** (`lec12-s05-08`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu tài liệu nguồn

**Mạch 5 có ví dụ tốt, phép tính đúng và trình tự hợp lý. Điểm yếu lớn nhất là sinh viên nhìn thấy kết quả của nhiều thao tác nhưng chưa nhìn thấy đủ quá trình tạo ra kết quả và lý do lựa chọn cách biểu diễn.**

Sau khi đối chiếu `storyboard-chung.md` và §4 của `ghi-chu.md`, tôi nhận thấy ba ý quan trọng đã có trong tài liệu thiết kế hoặc ghi chú, nhưng chưa hiện diện đủ rõ trên mặt trang:

1. **Vì sao cần bitmap:** Hai chỉ mục riêng cho hai điều kiện trả về hai tập con trỏ cần kết hợp.
2. **Vì sao chuyển sang danh sách đảo:** Một từ hiếm có thể khiến phần lớn bitmap là các bit 0, trong khi danh sách chỉ lưu số tài liệu khớp.
3. **Vì sao trộn đúng:** Thứ tự tăng cho phép loại một phần tử mà không bỏ sót kết quả, đồng thời bảo đảm những phần tử đã đi qua được xử lý đúng.

Đây chính là ba ý sinh viên cần nắm để có thể tự lựa chọn và giải thích thuật toán sau bài học.

### Những điểm nên giữ

- `lec12-s05-01` mở bằng truy vấn Finance và lương trước khi đưa định nghĩa. Đây là cách vào bài thuận lợi.
- `lec12-s05-02` và `lec12-s05-03` tạo thành một cặp dự đoán – kiểm chứng tốt. Hai đáp án sai dự kiến là 5 và 6 đều có nguyên nhân nhận thức rõ ràng.
- `lec12-s05-06` dùng ba tài liệu rất ngắn, đủ để sinh viên tự dựng lại chỉ mục.
- `lec12-s05-07` dùng ba khung cùng bố cục để trình bày quá trình. Đây là trang có thiết kế trực quan tốt nhất mạch.
- `lec12-s05-08` giữ màu nhất quán với mô hình chi phí I/O ở mạch 2.
- `lec12-s05-09` để dành thuật toán nhiều danh sách cho bài tập là quyết định hợp lý trong giới hạn thời lượng.

Tôi đã tính lại các bitmap từ bảng giảng viên. Các kết quả Singh, ba bản ghi của câu (b), tám bản ghi của câu (c), hai phép so sánh và 8,2 ms đều đúng với dữ kiện nguồn.

## 3. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Làm rõ động cơ của cả hai phương pháp

**Trang liên quan:** `lec12-s05-00`, `lec12-s05-01`, `lec12-s05-05`, `lec12-s05-06`.

Dòng dẫn hiện tại trên trang tiêu đề đã nói gần hết lời giải, trong khi khó khăn ban đầu chưa xuất hiện.

Sinh viên có thể ghi nhớ hai quy tắc “ít giá trị thì bitmap” và “từ khóa thì danh sách đảo” mà chưa hiểu chúng xuất phát từ cùng một vấn đề biểu diễn tập kết quả.

Nên tổ chức mạch quanh một câu hỏi xuyên suốt:

> Khi mỗi điều kiện chọn ra một tập bản ghi, ta lưu và kết hợp các tập ấy thế nào cho hiệu quả?

Từ đó dẫn đến hai cách biểu diễn:

- Nếu nhiều bản ghi cùng khớp một giá trị, dành một bit cho mỗi bản ghi giúp kết hợp nhiều điều kiện bằng phép toán trên từ máy.
- Nếu rất ít bản ghi khớp, ghi riêng số của những bản ghi đó có thể tiết kiệm dung lượng.

Khi đã hiểu hai khả năng này, sinh viên sẽ thấy chỉ mục đảo là sự tiếp nối tự nhiên của phần bitmap.

### Ưu tiên 2 — Biến chuỗi bit thành các vị trí có ý nghĩa

**Trang liên quan:** `lec12-s05-01` đến `lec12-s05-04`.

Chuỗi `100101100010` có đủ thông tin toán học. Tuy nhiên, để đọc nó, sinh viên phải tự đếm vị trí, nhớ thứ tự bản ghi, căn hàng rồi mới thực hiện phép toán.

Công việc thị giác đang chiếm một phần đáng kể sự chú ý cần dành cho thuật toán.

Đề xuất thống nhất một cách vẽ cho bốn trang:

- Mỗi bản ghi là một cột có số thứ tự.
- Mỗi bit là một ô có cùng kích thước.
- Bit 0 có nền nhạt, bit 1 có nền đậm.
- Kết quả được nhấn bằng viền hoặc ký hiệu bổ sung, tránh chỉ dựa vào màu.
- Cứ ba cột có một đường phân cách mảnh để thể hiện ranh giới khối dữ liệu.
- Giữ nguyên vị trí các cột khi chuyển trang.

Sinh viên có thể nhìn theo chiều dọc để thực hiện phép logic và nhìn theo nhóm ba cột để hiểu chi phí đọc dữ liệu.

### Ưu tiên 3 — Cho thấy lỗi nếu thiếu bitmap tồn tại

**Trang liên quan:** `lec12-s05-04`, `lec12-s05-05`.

Đây là chỗ đáng dành thêm diện tích nhất.

Hiện tại, trang đưa ra quy tắc đảo rồi AND với \(E\), sau đó cho đáp số 8. Sinh viên có thể làm theo nhưng chưa chắc tự nghĩ ra tại sao cần \(E\).

Một phản ví dụ ngay trên bản ghi Einstein vừa giải thích được thuật toán, vừa giúp phân biệt phủ định một điều kiện với việc đảo một dãy bit đơn thuần.

### Ưu tiên 4 — Sửa cách trình bày chi phí NOT và điều kiện chọn danh sách

**Trang liên quan:** `lec12-s05-05`.

Có hai vấn đề khác nhau đang bị dồn vào cùng một bảng:

- Số thao tác trên từ máy.
- Dung lượng của hai cách biểu diễn tập kết quả.

Ngoài ra, bảng ghi “AND, OR hay NOT” đều đóng góp một phép toán trên mỗi từ. Cách viết này dễ khiến sinh viên hiểu toàn bộ phép phủ định có kiểm tra tồn tại cũng chỉ cần một phép toán.

Theo Thuật toán 12.33 và Mệnh đề 12.34 trong ghi chú, cần tách rõ chi phí thao tác cơ bản và chi phí truy vấn hoàn chỉnh.

### Ưu tiên 5 — Bổ sung phần còn thiếu của lập luận tính đúng

**Trang liên quan:** `lec12-s05-07`, `lec12-s05-08`.

Bất biến hiện tại mới mô tả quan hệ thứ tự giữa các phần tử.

Một thuật toán luôn dịch con trỏ đúng quy tắc nhưng quên xuất kết quả vẫn có thể thỏa bất biến đó. Vì vậy, phát biểu hiện tại chưa đủ để giải thích tính đúng.

Nên đưa thêm ý rằng những số đã đi qua đều được xử lý đúng và mỗi số thuộc giao đã được xuất đúng một lần.

## 4. Gợi ý trình bày cụ thể theo từng trang

### `lec12-s05-00` — Mở bằng vấn đề cần giải quyết

**Hạn chế hiện tại**

Dòng dẫn cho biết sắp học những gì, nhưng chưa tạo nhu cầu học.

**Đề xuất mặt trang**

> **5. Bitmap Index và chỉ mục đảo**
>
> Mỗi điều kiện cho một tập bản ghi. Kết hợp các tập ấy thế nào khi có nhiều điều kiện?

Giữ bốn từ khóa hiện tại nếu còn đủ diện tích.

Câu hỏi này cũng nối được với mạch 4, nơi sinh viên vừa học cách tìm theo một khóa bằng chỉ mục băm.

### `lec12-s05-01` — Cho thấy cùng một tập kết quả có hai cách biểu diễn

**Hạn chế hiện tại**

Ba chuỗi bit đặt nối tiếp trong một câu buộc người đọc tự căn chỉnh. Sự khác biệt giữa cách làm cũ và bitmap chưa xuất hiện.

**Hình đề xuất**

Phía trên có hai tập số thứ tự bản ghi:

- Finance gồm 2 và 9.
- Lương đúng 80 000 gồm 9 và 12.

Phía dưới là ba hàng bit thẳng cột:

```text
Bản ghi       1  2  3 │ 4  5  6 │ 7  8  9 │10 11 12
Finance       0  1  0 │ 0  0  0 │ 0  0  1 │ 0  0  0
Lương = 80k   0  0  0 │ 0  0  0 │ 0  0  1 │ 0  0  1
AND           0  0  0 │ 0  0  0 │ 0  0  1 │ 0  0  0
```

Khoanh cả cột 9, ghi tên Singh bên dưới. Hai cột 2 và 12 có thể dùng viền nhạt để cho thấy mỗi người chỉ thỏa một điều kiện.

Đặt định nghĩa dưới bảng, rút gọn thành:

> Mỗi giá trị có một hàng bit. Cùng một cột luôn chỉ cùng một bản ghi còn tồn tại hoặc vị trí đã để trống.

Có thể bổ sung quy ước bit 1 khi bản ghi còn tồn tại và khớp giá trị ngay trong chú thích.

**Điều sinh viên tự kể lại được:** Số bản ghi chung của hai tập chính là vị trí có hai bit 1 thẳng cột.

### `lec12-s05-02` — Giữ câu hỏi dự đoán, giảm việc đếm thủ công

**Hạn chế hiện tại**

Tiêu đề “ba truy vấn bitmap” hơi rộng so với nhiệm vụ cụ thể trên trang. Sinh viên cũng có thể không nhận ra điều kiện lương đã đổi từ bằng 80 000 sang từ 80 000 trở lên.

**Đề xuất tiêu đề**

> Thuộc một trong hai khoa và có lương từ 80 000

**Bảng đề xuất**

```text
Bản ghi       1  2  3 │ 4  5  6 │ 7  8  9 │10 11 12
Comp. Sci.    1  0  0 │ 0  0  0 │ 1  0  0 │ 0  1  0
Physics       0  0  0 │ 1  0  1 │ 0  0  0 │ 0  0  0
(a) OR        1  0  0 │ 1  0  1 │ 1  0  0 │ 0  1  0
Lương ≥ 80k   0  1  0 │ 1  0  1 │ 0  0  1 │ 0  1  1
```

Nên đặt kết quả OR ngay dưới hai hàng khoa, rồi mới đến hàng lương, đúng với thứ tự suy nghĩ.

Giữ câu hỏi ở cuối trang:

> Trong những người thuộc hai khoa trên, còn bao nhiêu người có lương từ 80 000?

Không tô trước các cột 4, 6, 11 trên trang này để giữ giá trị của hoạt động dự đoán.

Nếu cần làm rõ nguồn gốc hàng lương, thêm nhãn ngắn “Khoảng lương” để sinh viên hiểu hàng này biểu diễn một khoảng đã được lập sẵn.

### `lec12-s05-03` — Nối kết quả logic với việc đọc khối

**Hạn chế hiện tại**

Câu “chỉ đọc khối chứa 3 bản ghi này” chưa cho thấy bài toán dữ liệu ngoài bộ nhớ được cải thiện ra sao.

Ba bản ghi khớp không đồng nghĩa với ba lần đọc khối.

**Hình đề xuất**

Giữ ba hàng bit như storyboard, đánh dấu các cột 4, 6, 11. Ngay dưới bảng, đặt bốn khung tương ứng bốn khối của Ví dụ 12.2:

```text
 Khối 1       Khối 2       Khối 3       Khối 4
 1  2  3      4  5  6      7  8  9     10 11 12
              ↑     ↑                      ↑
           Einstein Gold                Brandt
```

Tô nền khối 2 và khối 4. Làm nhạt khối 1 và khối 3.

**Đề xuất kết luận trên mặt trang**

> Đếm được 3 bản ghi. Để lấy tên, đọc 2 khối dữ liệu, khối 2 và khối 4.

Chi tiết “để lấy tên” rất quan trọng. Nếu truy vấn chỉ yêu cầu đếm, bitmap kết quả đã đủ để trả lời. Nếu cần lấy các thuộc tính của bản ghi, hệ thống mới phải đọc các khối dữ liệu tương ứng.

Đây là cơ hội tốt để nối mạch 5 với câu hỏi trung tâm của toàn bài về số khối cần đọc.

### `lec12-s05-04` — Dùng Einstein làm phản ví dụ cho phép NOT

**Hạn chế hiện tại**

Trang giới thiệu một cấu trúc mới, một thuật toán mới và kết quả của ví dụ xóa trong 40 từ, nhưng không cho thấy trạng thái trung gian.

**Đề xuất tiêu đề**

> Vì sao đảo bit lại chọn cả người đã bị xóa?

**Hình đề xuất**

Dùng bốn hàng, giữ cùng hệ thống 12 cột:

```text
Bản ghi       1  2  3 │ 4  5  6 │ 7  8  9 │10 11 12
Comp. Sci.    1  0  0 │ 0  0  0 │ 1  0  0 │ 0  1  0
Đảo bit       0  1  1 │ 1  1  1 │ 0  1  1 │ 1  0  1
Tồn tại E     1  1  1 │ 0  1  1 │ 1  1  1 │ 1  1  1
Đảo AND E     0  1  1 │ 0  1  1 │ 0  1  1 │ 1  0  1
```

Tại cột 4:

- Ghi “Einstein đã xóa”.
- Khoanh bit 1 ở hàng đảo, chú thích “chọn nhầm”.
- Khoanh bit 0 ở hàng tồn tại.
- Đánh dấu bit 0 ở hàng cuối, chú thích “đã loại”.

Bên phải hai hàng kết quả ghi số lượng **9** và **8**.

**Đề xuất câu chốt**

> Đảo bit chọn cả vị trí trống. AND với \(E\) chỉ giữ bản ghi còn tồn tại.

Sinh viên có thể tự giải thích được vì sao kết quả giảm từ 9 xuống 8 mà không cần ghi nhớ một quy tắc đặc biệt.

Nên giới hạn ví dụ ở thuộc tính không có giá trị rỗng. Quy tắc xử lý `NULL` trong Thuật toán 12.33 có thể tiếp tục đặt ở ghi chú diễn giả.

### `lec12-s05-05` — Tách rõ tốc độ xử lý và dung lượng lưu trữ

Đây là trang cần chỉnh nhiều nhất về nội dung kỹ thuật.

#### A. Làm rõ đơn vị của phép tính

**Đề xuất tiêu đề**

> Một phép AND xử lý được bao nhiêu bản ghi?

Vẽ hai hàng bitmap 12 bit nằm trong hai từ máy 32 bit. Mỗi từ có 12 ô mang dữ liệu và 20 ô làm nhạt, ghi chú “không dùng”.

Bên dưới đặt hai ví dụ:

\[
\left\lceil\frac{12}{32}\right\rceil=1
\]

\[
10\,000=312\times32+16
\]

\[
\left\lceil\frac{10\,000}{32}\right\rceil=313
\]

Phần dư 16 giúp sinh viên nhìn thấy lý do phải làm tròn lên.

Nếu giữ bảng chi phí, nên ghi:

- AND hoặc OR hai bitmap cần một phép trên mỗi từ.
- Đảo bit cần một phép trên mỗi từ.
- Phủ định có kiểm tra tồn tại cần đảo và AND trên mỗi từ, theo mô hình thao tác cơ bản đang dùng.

Với 10 000 vị trí, một phép AND cần 313 phép toán. Phủ định có kiểm tra tồn tại cần 313 phép đảo và 313 phép AND, tổng cộng 626 phép toán cơ bản trong mô hình này.

Mệnh đề 12.34 của ghi chú cũng chỉ phát biểu con số chính xác cho AND và OR. Nên giữ phạm vi này cho công thức chính trên trang.

#### B. Làm rõ tại sao danh sách có thể gọn hơn

Ngay trước `lec12-s05-06`, cần có một so sánh cụ thể.

Giả sử kho có 10 000 tài liệu, mỗi số tài liệu chiếm 64 bit.

- Bitmap luôn cần 10 000 bit cho một từ khóa.
- Một từ xuất hiện trong 10 tài liệu cần danh sách 640 bit.
- Một từ xuất hiện trong 1 000 tài liệu cần danh sách 64 000 bit.

**Hình đề xuất**

Hai cặp thanh ngang có cùng thước đo dung lượng. Trong mỗi cặp, thanh bitmap có cùng độ dài.

- Cặp thứ nhất ghi “10 tài liệu khớp”, thanh danh sách ngắn hơn nhiều.
- Cặp thứ hai ghi “1 000 tài liệu khớp”, thanh danh sách dài hơn bitmap.

Ghi trực tiếp bên dưới:

\[
\underbrace{64m}_{\text{bit của danh sách}}
<
\underbrace{n_r}_{\text{bit của bitmap}}
\]

Trong đó \(m\) là số bản ghi khớp, \(n_r\) là số vị trí cần biểu diễn.

**Câu chuyển sang trang sau**

> Với từ khóa hiếm, ta có thể chỉ lưu số của những tài liệu chứa từ đó.

Hai ví dụ này chỉ so sánh dung lượng biểu diễn chưa nén, chưa tính chi phí quản lý cấu trúc. Không nên biến ngưỡng \(1/64\) thành quy tắc lựa chọn tuyệt đối cho mọi hệ thống.

### `lec12-s05-06` — Cho sinh viên nhìn thấy thao tác “đảo”

**Hạn chế hiện tại**

Bảng tài liệu và ba danh sách kết quả đã đầy đủ, nhưng sự chuyển đổi giữa hai cách tổ chức dữ liệu đang do sinh viên tự hình dung.

**Đề xuất tiêu đề**

> Từ một từ khóa, tìm những tài liệu chứa nó

**Hình đề xuất**

Chia trang thành hai nửa:

```text
Theo tài liệu                 Theo từ khóa

1   data clean                data     [1, 2]
2   data base                 clean    [1, 3]
3   clean base                base     [2, 3]
```

Tô đậm hai lần xuất hiện của `data` bên trái. Nối chúng bằng hai đường mảnh đến số 1 và 2 trong danh sách `data` bên phải. Các từ khác vẫn hiện nhưng nhạt hơn để tránh nhiều đường giao nhau.

Bổ sung một dòng nhỏ dưới danh sách `data`:

```text
Bitmap     1 1 0
Danh sách  1 2
```

Đây là cùng một tập tài liệu được biểu diễn bằng hai cách. Chi tiết này giúp liên kết hai nửa của mạch mà không cần thêm ví dụ mới.

**Định nghĩa nên chỉnh**

> Mỗi từ có một danh sách số tài liệu chứa nó, xếp tăng nghiêm ngặt.

“Tăng nghiêm ngặt” quan trọng vì một tài liệu chứa cùng một từ nhiều lần vẫn chỉ xuất hiện một lần trong danh sách. Điều này cũng chuẩn bị cho bài toán đếm số từ khóa ở `lec12-s05-09`.

### `lec12-s05-07` — Giữ ba khung hình, làm rõ lý do dịch con trỏ

Hình dự kiến hiện tại đã có cấu trúc phù hợp. Nên giữ nguyên dữ kiện và ba trạng thái.

**Khung 1 — Hai số bằng nhau**

- Hai con trỏ cùng chỉ số 1.
- Hai ô 1 có cùng viền.
- Danh sách kết quả hiện số 1.
- Chú thích “Xuất 1, dịch cả hai”.

**Khung 2 — Hai số khác nhau**

- Con trỏ thứ nhất chỉ 2, con trỏ thứ hai chỉ 3.
- Làm nhạt số 1 đã xử lý.
- Khoanh số 2.
- Chú thích “Phía kia đã tới 3”.

Đây là khung cần nhấn mạnh nhất. Câu chú thích cho biết vì sao số 2 có thể bị loại an toàn.

**Khung 3 — Một danh sách đã hết**

- Con trỏ thứ nhất nằm ngoài ô cuối.
- Số 3 còn lại được làm nhạt.
- Kết quả vẫn là \(\{1\}\).
- Chú thích “Hết một danh sách, dừng”.

Nên thay dòng “Như bước trộn của sắp xếp trộn” bằng quy tắc có giá trị trực tiếp hơn:

> Bắt đầu ở hai đầu danh sách. Dừng khi một bên hết.

Sự tương đồng với sắp xếp trộn có thể được nhắc bằng lời.

#### Làm rõ phạm vi của OR và AND NOT

`lec12-s05-06` đã giới thiệu cả ba phép toán, nhưng `lec12-s05-07` mới chạy phép giao. Để tránh sinh viên áp dụng nguyên quy tắc của phép giao cho mọi truy vấn, có thể dùng lại chính hai danh sách trên và bổ sung một dòng so sánh ngắn ở trang kế tiếp hoặc trong phần bài tập:

- **AND:** Gặp số chung thì xuất. Một bên hết thì dừng.
- **OR:** Gặp hai số khác nhau thì xuất số nhỏ hơn. Gặp số chung thì xuất một lần. Một bên hết thì lấy phần còn lại.
- **AND NOT:** Gặp số chung thì bỏ. Chỉ xuất số nhỏ hơn khi nó thuộc danh sách thứ nhất. Cuối cùng lấy phần còn lại của danh sách thứ nhất.

Nếu thời lượng chỉ cho phép giảng phép giao, nên ghi rõ phạm vi ở tiêu đề `lec12-s05-07` là “Tìm giao bằng hai con trỏ”.

### `lec12-s05-08` — Tách câu hỏi “Vì sao đúng?” khỏi “Tốn bao nhiêu?”

**Hạn chế hiện tại**

Trang đang chứa bất biến, cận số phép so sánh, công thức I/O, chú giải, thay số và kết luận trực quan. Mỗi thành phần đều có ích, nhưng tổng thể dễ khiến sinh viên đọc công thức trước khi hiểu thuật toán.

#### Phần trên — Vì sao không bỏ sót?

Dùng lại trạng thái thứ hai của hình trước:

```text
data      [1]   2
clean     [1]   3
           ↑
       đã xử lý
```

Đặt hai câu cạnh hình:

> Hai danh sách tăng nghiêm ngặt. Khi phía kia đã tới 3, số 2 không thể gặp lại ở đó.

> Các số đã đi qua được xử lý đúng. Mỗi số chung được xuất một lần.

Câu thứ hai bổ sung phần quan trọng còn thiếu của bất biến trong storyboard.

#### Phần dưới — Hai loại chi phí

Dùng hai nhãn rõ ràng.

**So sánh trong bộ nhớ**

\[
\text{Số lần so}\leq |L_1|+|L_2|=2+2=4
\]

Ghi cạnh đó “Ví dụ thực hiện 2 lần”.

**Đọc danh sách trên đĩa**

Vẽ hai dải khối, mỗi dải có một dấu định vị ở đầu. Dùng màu xanh cho định vị và màu cam cho truyền khối, nhất quán với `lec12-s02-03`.

\[
\underbrace{2t_S}_{\text{hai lần định vị}}
+
\underbrace{(b_1+b_2)t_T}_{\text{truyền các khối}}
\]

\[
2\cdot4+2\cdot0{,}1=8{,}2\ \text{ms}
\]

Chú thích ngắn:

> Mỗi danh sách nằm liền nhau. Đã biết vị trí đầu danh sách.

Như vậy sinh viên hiểu 8,2 ms là thời gian đọc hai danh sách theo mô hình của bài, chưa gồm chi phí tra từ điển hay lấy nội dung tài liệu.

Nếu giữ nguyên một trang, nên ưu tiên sử dụng lại một khung nhỏ của hình `lec12-s05-07` và thay đoạn bất biến hiện tại. Nếu có thêm một trang, nên tách phần chứng minh khỏi phần I/O.

### `lec12-s05-09` — Đặt bài toán mở bằng dữ kiện quen thuộc

**Hạn chế hiện tại**

Trang chuyển đột ngột từ hai danh sách cụ thể sang \(q\) danh sách và \(k\) từ khóa. Với sinh viên mới học, đây là bước tăng mức trừu tượng khá nhanh.

**Đề xuất tiêu đề**

> Tài liệu nào chứa ít nhất hai trong ba từ?

**Hình đề xuất**

Dùng lại ba danh sách, căn các số tài liệu theo cột:

```text
Tài liệu       1     2     3
data           ●     ●
clean          ●           ●
base                 ●     ●
Số từ khớp     2     2     2
```

Bên dưới ghi:

> Với ba từ trên, cả ba tài liệu đều đạt ngưỡng hai từ.

Sau đó mới tổng quát hóa:

> Cho \(q\) danh sách. Hãy tìm các số tài liệu xuất hiện trong ít nhất \(k\) danh sách.

**Câu hỏi chuyển sang Bài tập 12.15**

> Cấu trúc nào giúp tìm số nhỏ nhất trong các đầu danh sách đang xét?

Câu hỏi này gần với thao tác sinh viên vừa thực hiện ở phép trộn hai danh sách. Nó giúp các em tự phát hiện nhu cầu mở rộng thuật toán.

Theo `storyboard-chung.md`, thuật toán dùng đống nhỏ nhất được dành cho `lec12-s07-08` và `lec12-s07-09`. Nên giữ phân công đó. Trang `lec12-s05-09` chỉ cần làm rõ bài toán, điều cần đếm và khó khăn khi số danh sách tăng lên.

## 5. Đề xuất điều chỉnh bố cục toàn mạch

Mạch hiện có 10 trang và 27 phút. Storyboard chung cho biết phần giảng đang sử dụng 53 trong tối đa 55 trang.

Tôi đề xuất **dùng thêm một trang cho bước chuyển từ bitmap sang danh sách đảo**, đưa phần giảng lên 54 trang và vẫn giữ một trang dự phòng.

| Trang | Nội dung trọng tâm | Điều sinh viên cần tự nói được |
|---|---|---|
| `lec12-s05-00` | Vấn đề kết hợp điều kiện | Vì sao cần thêm cách biểu diễn tập kết quả? |
| `lec12-s05-01` | Finance và lương đúng 80 000 | Mỗi vị trí bit đại diện cho ai? |
| `lec12-s05-02` | OR hai khoa, dự đoán kết quả AND | Phải kết hợp các điều kiện theo thứ tự nào? |
| `lec12-s05-03` | Ba bản ghi trong hai khối | Từ kết quả logic, cần đọc dữ liệu nào? |
| `lec12-s05-04` | Phản ví dụ khi xóa Einstein | Vì sao đảo bit phải kiểm tra tồn tại? |
| `lec12-s05-05` | Chi phí trên từ máy | Vì sao 10 000 vị trí chỉ cần 313 phép AND? |
| `lec12-s05-05a` *(đề xuất thêm)* | Bitmap và danh sách khi từ khóa hiếm | Khi nào lưu danh sách gọn hơn? |
| `lec12-s05-06` | Đảo từ tài liệu sang từ khóa | Danh sách đảo được tạo ra thế nào? |
| `lec12-s05-07` | Vết trộn hai danh sách | Vì sao được bỏ số nhỏ hơn? |
| `lec12-s05-08` | Tính đúng và hai loại chi phí | Vì sao không bỏ sót và phải đọc bao nhiêu khối? |
| `lec12-s05-09` | Ít nhất hai trong ba từ | Mở rộng từ hai danh sách sang nhiều danh sách gặp khó khăn gì? |

Mã `lec12-s05-05a` là mã tạm để chỉ vị trí đề xuất chèn. Khi dựng deck có thể cấp mã theo quy ước chung.

Nếu cần giữ đúng 10 trang, có thể đưa phép so sánh 640 bit với 10 000 bit lên đầu `lec12-s05-06`, đồng thời rút ngắn phần định nghĩa. Không nên bỏ hẳn ví dụ so sánh dung lượng.

## 6. Kết luận đánh giá

Sau khi học xong, điều đáng mong đợi nhất là sinh viên có thể tự kể lại mạch bằng một đoạn như sau:

> Mỗi điều kiện chọn ra một tập bản ghi. Khi nhiều bản ghi cùng khớp, có thể đánh dấu chúng bằng các bit thẳng cột và xử lý nhiều vị trí cùng lúc. Khi một từ khóa chỉ xuất hiện trong rất ít tài liệu, lưu số của những tài liệu ấy sẽ gọn hơn. Vì các danh sách đã được sắp tăng, ta có thể đi qua chúng một lượt để tìm các tài liệu chung mà không bỏ sót.

Storyboard hiện tại đã cung cấp phần lớn dữ kiện để xây dựng đoạn giải thích đó. Những mắt xích còn thiếu chủ yếu nằm ở **động cơ chuyển phương pháp, trạng thái trung gian của thuật toán và ý nghĩa thực tế của công thức chi phí**.

Vì đây là storyboard trước khi dựng trang chiếu, điểm trực quan hóa dưới đây đánh giá thiết kế hình và bảng dự kiến. Chưa thể đánh giá độ dễ đọc thực tế của chữ, màu sắc và khoảng cách trên màn chiếu.

## 7. Chấm điểm storyboard hiện tại

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

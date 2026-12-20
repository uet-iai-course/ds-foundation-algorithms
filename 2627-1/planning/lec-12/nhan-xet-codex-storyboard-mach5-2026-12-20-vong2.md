# Nhận xét của Codex: storyboard mạch 5 "— Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach5-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Phần này chỉ dựa vào nội dung «Mặt trang», các bảng bit và hình dự kiến. Em chưa sử dụng ghi chú bài giảng, phần giải thích quyết định thiết kế hay nhận xét lần trước.*

### 1.1. Ý đồ của phần này

Em cần tìm những bản ghi thỏa nhiều điều kiện hoặc những tài liệu chứa các từ khóa cho trước. Nếu xác định trước được những bản ghi phù hợp, em có thể giảm số khối dữ liệu phải đọc, chẳng hạn chỉ đọc hai trong bốn khối của bảng giảng viên. Phần này đi từ cách đánh dấu từng bản ghi bằng bit, sang cách lưu danh sách những tài liệu khớp, rồi kết hợp các danh sách để trả lời truy vấn nhiều từ khóa.

Em hiểu hai cách biểu diễn sau khi xem hết mạch. Tuy nhiên, vì sao những chỉ mục đã học trước đó chưa giải quyết trực tiếp được vấn đề này, **không rút ra được từ trang chiếu** `lec12-s05-00`, `lec12-s05-01`.

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục bitmap — `lec12-s05-01`

**Ý tưởng:** Mỗi giá trị của một thuộc tính có một hàng bit, mỗi cột tương ứng với một bản ghi.

Em thực hiện như sau.

1. Đánh số các bản ghi theo thứ tự.
2. Với mỗi giá trị cần biểu diễn, tạo một hàng bit.
3. Ghi 1 tại những vị trí có bản ghi còn tồn tại và mang giá trị đó, những vị trí khác ghi 0.
4. Tập hợp các hàng bit thành chỉ mục bitmap.

Chẳng hạn, nhìn hàng Finance, em biết ngay bản ghi 2 và 9 thuộc khoa này. Hàng lương đúng 80 000 đánh dấu bản ghi 9 và 12.

Cách này hữu ích vì cùng một cột trên các hàng khác nhau luôn nói về cùng một người.

Vì sao thuộc tính ít giá trị đặc biệt thích hợp với bitmap, **không rút ra được từ trang chiếu** `lec12-s05-00`, `lec12-s05-01`. Em thấy nhận định này ở trang mở đầu nhưng chưa thấy lý do.

#### B. Kết hợp điều kiện bằng AND và OR — `lec12-s05-01` đến `lec12-s05-04`

**Ý tưởng:** Nhìn các bit cùng cột để quyết định bản ghi có thỏa điều kiện kết hợp hay không.

Với truy vấn Finance và lương đúng 80 000, em giữ những cột mà cả hai hàng đều có bit 1. Chỉ còn cột 9.

Với truy vấn phức tạp hơn, em làm lần lượt.

1. Lấy những người thuộc Comp. Sci. hoặc Physics bằng cách giữ cột có ít nhất một bit 1 trong hai hàng khoa.
2. Em thu được các vị trí 1, 4, 6, 7 và 11.
3. Đối chiếu hàng kết quả với hàng lương từ 80 000 trở lên.
4. Chỉ giữ những vị trí có bit 1 trên cả hai hàng.
5. Còn các vị trí 4, 6 và 11, tức Einstein, Gold và Brandt.

Ba người này nằm trong hai nhóm cột tương ứng khối 2 và khối 4.

Khác với việc chỉ tra một giá trị, em có thể kết hợp nhiều điều kiện ngay trên các hàng bit. Máy còn thực hiện phép logic cho nhiều vị trí cùng lúc.

Em vẫn chưa biết hai điều sau.

- Hàng lương từ 80 000 được lập sẵn theo khoảng hay được tạo từ những hàng lương theo từng giá trị, **không rút ra được từ trang chiếu** `lec12-s05-02`.
- Nếu đề bài chỉ hỏi số lượng, em có thực sự phải đọc hai khối dữ liệu hay không, **không rút ra được từ trang chiếu** `lec12-s05-03`.

#### C. Phủ định và bitmap tồn tại — `lec12-s05-04`

**Ý tưởng:** Để tìm những người không thuộc một khoa, em đảo các bit rồi loại những vị trí không còn bản ghi.

1. Lấy hàng Comp. Sci.
2. Đổi mọi bit 0 thành 1 và mọi bit 1 thành 0.
3. Quan sát cột 4. Einstein đã bị xóa nhưng phép đảo lại chọn vị trí này.
4. Lấy hàng đánh dấu những bản ghi còn tồn tại.
5. Chỉ giữ những vị trí được cả hàng vừa đảo và hàng tồn tại đánh dấu.

Em đếm được 9 vị trí sau khi đảo và 8 vị trí sau khi loại bản ghi đã xóa.

Khác với AND và OR, phép phủ định có thể biến một vị trí trống thành kết quả hợp lệ. Vì vậy em cần thêm hàng đánh dấu sự tồn tại.

Đây là phần em có thể tự giải thích khá đầy đủ từ bảng bit.

#### D. Chỉ mục đảo — `lec12-s05-05`, `lec12-s05-06`

**Ý tưởng:** Với mỗi từ khóa, chỉ lưu số của những tài liệu chứa từ đó, theo thứ tự tăng.

Em có thể tự dựng lại ví dụ.

1. Đọc tài liệu 1, ghi số 1 vào danh sách của `data` và `clean`.
2. Đọc tài liệu 2, ghi số 2 vào danh sách của `data` và `base`.
3. Đọc tài liệu 3, ghi số 3 vào danh sách của `clean` và `base`.
4. Mỗi danh sách giữ các số tăng nghiêm ngặt, nên một tài liệu không xuất hiện hai lần trong cùng danh sách.

Bây giờ muốn tìm tài liệu chứa `data`, em tra trực tiếp danh sách của từ đó và nhận được 1, 2.

Bitmap `110` và danh sách `[1, 2]` cùng biểu diễn hai tài liệu này. Điểm khác là bitmap dành chỗ cho cả tài liệu không khớp, còn danh sách chỉ ghi những số khớp.

Từ điều kiện dung lượng ở trang trước, em suy ra danh sách có lợi khi số tài liệu khớp đủ ít. Tuy nhiên, ví dụ ba tài liệu chưa cho em nhìn thấy lợi ích dung lượng ấy.

#### E. Tìm giao hai danh sách bằng hai con trỏ — `lec12-s05-07`, `lec12-s05-08`

**Ý tưởng:** Đi đồng thời trên hai danh sách đã xếp tăng, giữ số chung và bỏ qua số nhỏ hơn khi hai số khác nhau.

Với `data AND clean`, em làm như sau.

1. Đặt hai con trỏ ở đầu hai danh sách.
2. Cả hai cùng chỉ số 1. Em ghi 1 vào kết quả rồi dịch cả hai con trỏ.
3. Bây giờ một bên là 2, một bên là 3.
4. Vì bên thứ hai đã tới 3 và các số sau chỉ có thể lớn hơn, em bỏ qua số 2 và dịch con trỏ thứ nhất.
5. Danh sách thứ nhất đã hết, em dừng.

Kết quả là tài liệu 1, sau hai lần so sánh.

Khác với bitmap, em không còn đối chiếu các bit cùng cột. Em đối chiếu trực tiếp các số tài liệu đang có mặt trong hai danh sách.

Em hiểu tại sao bỏ được số 2 trong ví dụ. Tuy nhiên, lập luận tổng quát rằng mọi số chung đều được xuất **đúng một lần**, kể cả khi một danh sách kết thúc sớm, chưa được giải thích đầy đủ ở `lec12-s05-08`.

Cách trộn hai danh sách để lấy hợp thay vì giao, **không rút ra được từ trang chiếu** `lec12-s05-07` đến `lec12-s05-09`.

#### F. Tìm tài liệu chứa ít nhất một số từ khóa cho trước — `lec12-s05-09`

**Ý tưởng:** Một tài liệu được chọn nếu nó chứa đủ số từ khóa mà truy vấn yêu cầu.

Em hiểu hai trường hợp đặc biệt.

- Nếu phải chứa tất cả các từ, em cần tìm những tài liệu chung của mọi danh sách.
- Nếu chỉ cần chứa một từ, em lấy tất cả tài liệu xuất hiện trong ít nhất một danh sách.

So với phép giao hai danh sách, yêu cầu này cho phép nhiều từ khóa hơn và cho phép một tài liệu thiếu một số từ.

Em có thể nghĩ đến việc đếm xem mỗi số tài liệu xuất hiện trong bao nhiêu danh sách. Nhưng cách tổ chức việc đếm, thứ tự lấy các số ra và điều kiện dịch các con trỏ khi có nhiều danh sách, **không rút ra được từ trang chiếu** `lec12-s05-09`.

### 1.3. Các công thức và ký hiệu chính

#### A. Bitmap của một giá trị — `lec12-s05-01`

- \(n_r\) là số vị trí bản ghi cần biểu diễn.
- \(j\) là vị trí đang xét.
- \(A\) là thuộc tính, chẳng hạn khoa.
- \(a\) là giá trị cụ thể, chẳng hạn Finance.
- \(B_a\) là hàng bit ứng với giá trị ấy.

Bit ở vị trí \(j\) cho em biết bản ghi tại đó có còn tồn tại và mang giá trị cần tìm hay không.

#### B. Phủ định có kiểm tra tồn tại — `lec12-s05-04`

\[
\overline{B_a}\wedge E
\]

Phần đầu đảo các vị trí được chọn và không được chọn. Hàng \(E\) cho biết vị trí nào còn bản ghi. Phép AND loại khỏi kết quả những vị trí đã bị xóa.

Em kiểm tra được trực tiếp tại cột 4 của bảng.

#### C. Số phép toán trên từ máy — `lec12-s05-05`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\qquad\text{và}\qquad
2\left\lceil\frac{n_r}{w}\right\rceil
\]

- \(n_r\) là số vị trí bit cần xử lý.
- \(w\) là số bit trong một từ máy.
- Chia số vị trí cho độ rộng từ máy để biết cần bao nhiêu từ.
- Làm tròn lên vì phần còn dư vẫn cần một từ để xử lý.
- AND hoặc OR cần một phép toán cho mỗi từ.
- Phủ định có kiểm tra tồn tại cần hai phép toán cho mỗi từ, gồm đảo bit và AND.

Với từ máy 32 bit, 12 vị trí chỉ cần một từ. Với 10 000 vị trí, có 312 từ đầy và 16 bit còn dư, nên cần 313 từ.

Em suy ra AND cần 313 phép toán, còn phủ định có kiểm tra tồn tại cần 626 phép toán.

#### D. Điều kiện danh sách gọn hơn bitmap — `lec12-s05-05`

\[
64m<n_r
\]

Mỗi số định danh chiếm 64 bit. Có \(m\) bản ghi khớp nên danh sách cần 64 nhân với số bản ghi khớp. Bitmap cần một bit cho mỗi vị trí trong toàn bộ bảng.

So sánh hai lượng này để chọn cách biểu diễn chiếm ít bit hơn.

Với 10 000 vị trí, danh sách gọn hơn khi có nhiều nhất 156 bản ghi khớp. Em kiểm tra được bằng cách nhân thử với 156 và 157.

Công thức cho em biết cách nào gọn hơn về dung lượng. Nó chưa cho em biết cách nào trả lời truy vấn nhanh hơn.

#### E. Danh sách đảo và phép giao — `lec12-s05-06`, `lec12-s05-07`

\(L(x)\) là danh sách số tài liệu chứa từ \(x\).

Ký hiệu \(L_1\cap L_2\) yêu cầu tìm những số có mặt trong cả hai danh sách. Trong ví dụ, số 1 xuất hiện ở cả hai phía nên được đưa vào kết quả.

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

- Hai danh sách được lưu liền nhau trong từng danh sách, nên mỗi danh sách cần một lần định vị.
- \(t_S\) là thời gian của một lần định vị.
- \(b_1,b_2\) là số khối của hai danh sách.
- \(t_T\) là thời gian truyền một khối.
- Cộng thời gian định vị và thời gian truyền để được thời gian đọc.

Trong ví dụ, mỗi danh sách chiếm một khối. Em đọc được từ dòng thay số rằng một lần định vị mất 4 ms và truyền một khối mất 0,1 ms. Tổng cộng là 8,2 ms.

Tuy nhiên, con số này đã bao gồm việc tìm vị trí danh sách và lấy nội dung tài liệu hay chưa, **không rút ra được từ trang chiếu** `lec12-s05-08`.

#### H. Ngưỡng số từ khóa — `lec12-s05-09`

\(q\) là tổng số từ khóa, \(k\) là số từ khóa tối thiểu mà tài liệu phải chứa.

Khi hai số bằng nhau, tài liệu phải chứa mọi từ. Khi ngưỡng bằng 1, chỉ cần chứa một từ. Em chưa được xem một ví dụ nằm giữa hai trường hợp này.

---

## 2. Đánh giá tổng thể sau khi đối chiếu tài liệu

**Bản sửa tiến bộ rõ nhất ở khả năng theo dõi thuật toán bitmap và tính chính xác của bảng chi phí. Điểm yếu lớn nhất còn lại là động cơ lựa chọn cách biểu diễn và bước chuyển từ hai danh sách sang nhiều danh sách.**

Sau khi đối chiếu `nhan-xet-truoc.md`, `storyboard-chung.md` và §4 của `ghi-chu.md`, tôi nhận thấy vòng sửa này đã giải quyết tốt nhiều vấn đề kỹ thuật được nêu lần trước.

Sinh viên giờ có thể tự chạy lại phần lớn ví dụ bitmap từ dữ kiện trên trang. Đặc biệt, bảng bốn hàng ở `lec12-s05-04` đã biến quy tắc phủ định thành một hiện tượng có thể quan sát được.

Tuy nhiên, vẫn có khoảng cách giữa **ý đồ được ghi trong storyboard** và **ý đồ sinh viên thực sự nhìn thấy**.

- `lec12-s05-00`, `lec12-s05-01` chưa thể hiện đầy đủ vấn đề kết hợp các tập kết quả mà không phải đọc lại bản ghi.
- `lec12-s05-05`, `lec12-s05-06` đã có điều kiện so sánh dung lượng và hai cách biểu diễn cùng một tập, nhưng chưa có ví dụ khiến sinh viên thấy rõ vì sao cần chuyển cách lưu.
- `lec12-s05-09` mới phát biểu bài toán tổng quát, chưa giúp sinh viên hình dung một trường hợp thực sự cần ngưỡng trung gian.

Tôi đã tính lại các bitmap từ bảng giảng viên trong tài liệu chung. **Các chuỗi bit, kết quả truy vấn, số phép toán và các phép thay số hiện tại đều đúng trong mô hình tương ứng.**

## 3. Đối chiếu với các đề xuất lần trước

### 3.1. Những đề xuất đã thực hiện tốt

#### Bảng bit có vị trí và ranh giới khối — `lec12-s05-01` đến `lec12-s05-04`

**Mức thực hiện: Rất tốt.**

Đây là thay đổi có giá trị nhất của vòng sửa.

- Mỗi bit có một ô riêng.
- Mỗi cột có số thứ tự bản ghi.
- Có đường phân cách sau mỗi ba cột.
- Vị trí cột được giữ nguyên qua bốn trang.

Sinh viên có thể nhìn theo chiều dọc để thực hiện phép toán logic và nhìn theo nhóm ba cột để xác định khối dữ liệu.

Đề xuất lần trước về giảm gánh nặng tự đếm vị trí đã được giải quyết gần như trọn vẹn.

#### Thứ tự hàng trong ví dụ OR và AND — `lec12-s05-02`, `lec12-s05-03`

**Mức thực hiện: Tốt.**

Hàng OR đã nằm ngay dưới hai hàng khoa. Hàng lương xuất hiện sau đó, đúng với trình tự thực hiện truy vấn.

Cặp trang dự đoán và lời giải tiếp tục được giữ. Hai đáp án sai dự kiến là 5 và 6 vẫn rất hữu ích để phát hiện sinh viên quên bước kết hợp điều kiện.

#### Phản ví dụ cho phép phủ định — `lec12-s05-04`

**Mức thực hiện: Rất tốt.**

Bản sửa đã bổ sung đúng trạng thái trung gian cần thiết, gồm hàng ban đầu, hàng đảo, bitmap tồn tại và kết quả cuối.

Sinh viên có thể tự phát hiện lỗi tại cột 4. Đây là cải thiện thực chất về khả năng hiểu thuật toán.

#### Chi phí của phép NOT — `lec12-s05-05`

**Mức thực hiện: Rất tốt.**

Lỗi kỹ thuật quan trọng của bản trước đã được sửa.

Bảng chi phí hiện phân biệt rõ AND, OR với phủ định có kiểm tra tồn tại. Dòng phân tích 10 000 thành 312 từ đầy và 16 bit dư cũng giải thích được phép làm tròn lên.

Cách tổ chức bảng theo số lần, chi phí mỗi lần và đóng góp phù hợp với mục tiêu học phân tích chi phí thuật toán.

#### Hai cách biểu diễn cùng một tập tài liệu — `lec12-s05-06`

**Mức thực hiện: Tốt.**

Dòng

\[
B_{\text{data}}=110
\quad\leftrightarrow\quad
L(\text{data})=[1,2]
\]

là một bổ sung rất đáng giữ. Nó nối hai nửa của mạch bằng cùng một dữ kiện.

Định nghĩa danh sách tăng nghiêm ngặt cũng đã rõ hơn, phù hợp với Định nghĩa 12.36 của ghi chú.

### 3.2. Những đề xuất đã thực hiện một phần

#### Động cơ mở mạch — `lec12-s05-00`, `lec12-s05-01`

Câu hỏi trung tâm đã được ghi rõ trong phần chung và phần đầu storyboard mạch 5. Tiêu đề trang nội dung đầu tiên cũng đã chuyển thành một câu khẳng định về AND.

Tuy nhiên, câu hỏi thực sự mà sinh viên cần hiểu vẫn chưa xuất hiện trên mặt trang.

“Hai điều kiện thành một phép AND trên bitmap” cho biết cách giải. Sinh viên vẫn phải tự suy đoán điều gì khiến cách giải này đáng học.

#### Liên hệ kết quả logic với số khối đọc — `lec12-s05-03`

Bản sửa đã bổ sung thông tin đọc hai khối thay cho bốn khối. Đây là một bước tiến quan trọng.

Nhưng đề xuất lần trước về phân biệt **đếm kết quả** với **lấy nội dung bản ghi** chưa được thực hiện. Sự thiếu phân biệt này có thể dẫn đến hiểu sai chi phí I/O.

#### Ví dụ dung lượng — `lec12-s05-05`

Ngưỡng \(m\leq156\) đã được bổ sung, giúp sinh viên sử dụng bất đẳng thức trên một bộ dữ liệu cụ thể.

Tuy nhiên, hai trường hợp minh họa danh sách rất ngắn và danh sách rất dài chưa xuất hiện. Sinh viên tính được ngưỡng nhưng chưa chắc hình dung được sự khác biệt về kích thước.

#### Lý do dịch con trỏ — `lec12-s05-07`

Hình ba khung được giữ và các nhãn đã thể hiện đúng hành động.

Khung thứ hai vẫn chỉ ghi “2 < 3: tiến \(i\)”. Sinh viên biết phải làm gì, nhưng còn phải tự tìm lý do việc bỏ số 2 là an toàn.

Đề xuất thay câu liên hệ với sắp xếp trộn bằng quy tắc khởi tạo và dừng cũng chưa được thực hiện.

#### Bất biến và chi phí phép trộn — `lec12-s05-08`

Bản sửa đã bổ sung ý “phần tử chung đã xuất”, cùng giả thiết mỗi danh sách được lưu liền nhau.

Hai cải tiến này đúng hướng. Tuy nhiên, bất biến vẫn chưa diễn đạt đầy đủ tính chính xác của phần kết quả đã xuất. Mối liên hệ giữa số lần so thực tế và cận trên cũng chưa được thể hiện bằng số.

#### Bài toán ít nhất \(k\) trong \(q\) — `lec12-s05-09`

Việc thay dòng chỉ dẫn tới bài tập bằng phát biểu đầu vào, đầu ra và hai trường hợp đặc biệt là hợp lý.

Điểm còn thiếu chính là ví dụ ba từ khóa mà nhận xét lần trước đã đề xuất. Trang vẫn chuyển từ một hình trộn cụ thể sang các ký hiệu tổng quát khá đột ngột.

### 3.3. Những đề xuất chưa thực hiện nhưng có thể chấp nhận

#### Không thêm trang so sánh dung lượng — `lec12-s05-05`, `lec12-s05-06`

Theo `storyboard-chung.md`, phần giảng hiện đã sử dụng đủ 55 trang. Hai trang dự phòng của bản trước đã được phân bổ cho những nội dung khác.

Vì vậy, tôi không tiếp tục đề xuất thêm `lec12-s05-05a`. Có thể giải quyết vấn đề bằng cách phân phối lại nội dung trên hai trang hiện có.

#### Không giảng thuật toán dùng đống trong mạch 5 — `lec12-s05-09`

Quyết định này phù hợp với phân công giữa phần giảng và phần bài tập trên lớp. Thuật toán và lời giải chi tiết được dành cho `lec12-s07-09`, `lec12-s07-09b`.

Việc sinh viên chưa kể được thuật toán dùng đống sau mạch 5 là giới hạn có chủ đích. Điều cần sửa là giúp sinh viên hiểu rõ bài toán trước khi bước sang phần tự xây dựng thuật toán.

---

## 4. Những vấn đề cần sửa trước hết

### Ưu tiên 1 — Đưa vấn đề thực sự lên mặt trang

**Trang liên quan:** `lec12-s05-00`, `lec12-s05-01`.

Trong ghi chú, truy vấn Finance và lương 80 000 được dùng để chỉ ra rằng hai chỉ mục riêng trả về hai tập con trỏ cần lấy giao.

Đây là động cơ rất tốt nhưng chưa đến được với sinh viên qua mặt trang.

Đề nghị thay dòng dẫn ở `lec12-s05-00` bằng một câu hỏi.

> Mỗi điều kiện cho một tập bản ghi. Làm sao kết hợp các tập ấy mà chưa cần đọc lại bản ghi?

Giữ nguyên bốn từ khóa bên dưới.

Ở `lec12-s05-01`, có thể đặt ngay trong nhãn hai hàng đầu của bảng các số bản ghi tương ứng.

- Finance — 2, 9.
- Lương = 80 000 — 9, 12.

Khoanh cột 9 và ghi Singh bên dưới. Hai cột 2 và 12 dùng viền nhạt để cho thấy mỗi người chỉ thỏa một điều kiện.

**Điều sinh viên cần tự kể lại được:** Hai tập kết quả có chung số 9. Khi biểu diễn bằng các hàng bit thẳng cột, việc tìm phần chung trở thành một phép AND.

### Ưu tiên 2 — Phân biệt đếm kết quả và đọc bản ghi

**Trang liên quan:** `lec12-s05-02`, `lec12-s05-03`.

Đây là vấn đề cần sửa nhất về diễn giải chi phí.

Câu hỏi ở `lec12-s05-02` chỉ yêu cầu đếm số bản ghi. Khi đã có bitmap kết quả, sinh viên chỉ cần đếm các bit 1. Câu kết luận đọc hai khối ở trang kế tiếp dễ khiến các em nghĩ thao tác đếm cũng bắt buộc phải đọc hai khối dữ liệu gốc.

Đề nghị thay hai dòng lời giải ở `lec12-s05-03` bằng:

> **Đếm:** 3 bit 1, tại các vị trí 4, 6, 11.
> **Lấy tên:** đọc khối 2 và 4, được Einstein, Gold, Brandt.

**Hình đề xuất**

Giữ nguyên bảng bit. Bên dưới hàng kết quả đặt bốn dải ngắn, mỗi dải rộng đúng ba cột.

- Khối 1 gồm vị trí 1–3, nền nhạt.
- Khối 2 gồm vị trí 4–6, đánh dấu vị trí 4 và 6.
- Khối 3 gồm vị trí 7–9, nền nhạt.
- Khối 4 gồm vị trí 10–12, đánh dấu vị trí 11.

Dùng hai đường viền bao quanh khối 2 và khối 4. Sinh viên sẽ nhìn thấy ngay ba bản ghi thuộc hai khối.

Cách diễn giải này cũng giúp tránh nhầm lẫn giữa chi phí đọc chính các bitmap và chi phí đọc bảng dữ liệu gốc.

### Ưu tiên 3 — Làm cho sinh viên thấy vì sao cần danh sách đảo

**Trang liên quan:** `lec12-s05-05`, `lec12-s05-06`.

Hiện có hai dữ kiện tốt nhưng chưa được nối thành một lập luận trực quan.

- Trang 05 có ngưỡng 156 bản ghi.
- Trang 06 có bitmap `110` và danh sách `[1,2]`.

Ví dụ thứ hai thực ra không minh họa lợi thế dung lượng của danh sách. Theo mô hình đang dùng, ba bit của bitmap ít hơn rất nhiều so với hai định danh 64 bit.

Điều này hoàn toàn chấp nhận được nếu sinh viên hiểu ví dụ ba tài liệu dùng để minh họa **cách biểu diễn**.

Cần thêm một ví dụ riêng, rất ngắn, để minh họa **lý do chọn cách biểu diễn**.

Đề nghị giữ bảng chi phí ở `lec12-s05-05` và trình bày phần dung lượng bằng hai dòng thay số.

\[
\begin{aligned}
m=10 &: \quad 640<10\,000\text{ bit}\\
m=1\,000 &: \quad 64\,000>10\,000\text{ bit}
\end{aligned}
\]

Có thể thay phần trình bày bằng hai cặp thanh ngang nếu bố cục cho phép. Thanh bitmap giữ nguyên độ dài trong cả hai cặp. Thanh danh sách lần lượt rất ngắn và dài gấp 6,4 lần thanh bitmap.

Câu chuyển sang `lec12-s05-06` nên là:

> Với từ khóa hiếm, chỉ lưu số tài liệu chứa từ đó có thể gọn hơn.

Đồng thời, cần có một câu giải thích nhận định ở trang mở đầu. Có thể sử dụng phần định nghĩa ở `lec12-s05-01` để làm rõ rằng mỗi giá trị khác nhau cần thêm một hàng dài bằng số vị trí bản ghi.

Sinh viên từ đó hiểu được cả hai chiều lựa chọn.

- Thuộc tính ít giá trị thường chỉ cần ít hàng bit.
- Từ khóa hiếm có thể tạo một hàng gần như toàn số 0.

Ngưỡng dung lượng ở đây áp dụng cho biểu diễn chưa nén, với định danh 64 bit và chưa tính phần quản lý cấu trúc.

### Ưu tiên 4 — Giải thích vì sao phép trộn không bỏ sót

**Trang liên quan:** `lec12-s05-07`, `lec12-s05-08`.

Đây là phần cần tăng chất lượng lập luận.

Bất biến hiện tại ở `lec12-s05-08` là:

> Phần tử trước \(i,j\) nhỏ hơn hai phần tử đang chỉ; phần tử chung đã xuất.

Vế thứ hai đã tốt hơn bản trước nhưng vẫn còn mơ hồ. Nếu một thuật toán xuất cả số chung lẫn một số không chung, phát biểu “phần tử chung đã xuất” vẫn có thể đúng.

Đề nghị diễn đạt thành hai ý.

> Mọi số đã đi qua đều nhỏ hơn hai số đang xét.
> Trong phần đã đi qua, chỉ các số chung được xuất, mỗi số đúng một lần.

Ở `lec12-s05-07`, khung thứ hai nên bổ sung nguyên nhân.

**Hình đề xuất**

- Hai danh sách giữ nguyên `[1,2]` và `[1,3]`.
- Làm nhạt hai ô 1 đã xử lý.
- Con trỏ thứ nhất nằm tại 2, con trỏ thứ hai tại 3.
- Khoanh số 2.
- Ghi chú ngắn “Bên kia đã tới 3”.
- Ký hiệu dịch con trỏ thứ nhất sang vị trí hết danh sách.

Điều sinh viên cần hiểu là phía bên kia đã đi qua các số nhỏ hơn 3. Những số chưa xét cũng không thể bằng 2. Vì vậy có thể loại 2 một cách an toàn.

### Ưu tiên 5 — Dùng ví dụ quen thuộc để kết thúc mạch

**Trang liên quan:** `lec12-s05-09`.

Hiện trang cuối có 26 trên 40 đơn vị chữ dự kiến và chưa có bảng dữ kiện. Đây là vị trí thuận lợi để bổ sung trực quan mà không cần thêm trang.

Đề nghị đổi tiêu đề thành:

> Tài liệu nào chứa ít nhất hai trong ba từ?

Dùng lại ba tài liệu của `lec12-s05-06`.

**Hình đề xuất**

Một bảng nhỏ có ba cột tài liệu 1, 2, 3 và ba hàng từ khóa.

- Hàng `data` đánh dấu cột 1 và 2.
- Hàng `clean` đánh dấu cột 1 và 3.
- Hàng `base` đánh dấu cột 2 và 3.
- Hàng cuối ghi số từ khớp lần lượt là 2, 2, 2.

Bên dưới ghi:

> Cả ba tài liệu đều đạt ngưỡng hai từ.

Sau đó mới đưa phát biểu tổng quát với \(k\) và \(q\), cùng hai trường hợp AND và OR.

Có thể kết thúc bằng câu hỏi chuẩn bị cho phần bài tập:

> Làm sao đếm số lần mỗi định danh xuất hiện trong nhiều danh sách đã xếp?

Cách kết thúc này giữ nguyên phạm vi giảng dạy đã quyết định trong storyboard chung.

---

## 5. Gợi ý hoàn thiện từng trang trước khi dựng

### `lec12-s05-00` — Mở mạch

**Giữ** tên mạch và bốn từ khóa.

**Sửa** dòng dẫn thành câu hỏi về việc kết hợp nhiều tập kết quả trước khi đọc bản ghi.

Sinh viên cần nhận ra vấn đề chung của bitmap và chỉ mục đảo ngay từ đầu.

### `lec12-s05-01` — Hai điều kiện thành một phép AND

**Giữ** bảng ba hàng và định nghĩa đầy đủ điều kiện tồn tại.

Nên bổ sung ba chi tiết nhỏ.

- Ghi rõ dấu bằng trong nhãn “Lương = 80 000”.
- Đặt tên Singh dưới cột 9.
- Thay dòng “Bitmap Index: mọi \(B_a\)” bằng “Mỗi giá trị của thuộc tính có một bitmap”.

Dòng cuối giúp sinh viên hiểu kích thước của toàn bộ chỉ mục phụ thuộc vào số giá trị khác nhau.

### `lec12-s05-02` — Dự đoán truy vấn nhiều điều kiện

Tiêu đề “ba truy vấn bitmap trên bảng giảng viên” vẫn rộng hơn nội dung thực tế sinh viên đang xử lý.

Có thể đổi thành:

> Thuộc một trong hai khoa và có lương từ 80 000

Nhãn hàng cuối nên ghi “Khoảng lương ≥ 80 000”. Nếu còn chỗ, thêm chú thích “đã lập sẵn theo khoảng”, phù hợp với Ví dụ 12.20.

Điều này tránh ngộ nhận rằng hàng lương đúng 80 000 ở trang trước có thể sử dụng nguyên vẹn cho truy vấn khoảng.

Giữ nguyên câu hỏi dự đoán và chưa đánh dấu trước các cột đáp án.

### `lec12-s05-03` — Lời giải

Giữ ba hàng bit hiện tại, bổ sung viền cho ba cột kết quả và nhãn nhóm khối.

Ưu tiên sửa câu diễn giải theo hai nhiệm vụ đếm và lấy tên đã nêu ở mục 4.

### `lec12-s05-04` — Phép phủ định

Đây là một trong những trang tốt nhất của bản sửa.

Có thể hoàn thiện bằng cách đổi tiêu đề thành:

> Vì sao đảo bit lại chọn cả bản ghi đã xóa?

Đặt số **9** ở cuối hàng bù và số **8** ở cuối hàng kết quả. Ghi “Einstein đã xóa” sát cột 4.

Câu kết có thể rút thành:

> AND với \(E\) loại các vị trí đã xóa.

Để chính xác về phạm vi, cần xác nhận trong ví dụ đang xét thuộc tính không có giá trị `NULL`. Thuật toán 12.33 của ghi chú còn có bước xử lý riêng cho giá trị rỗng.

### `lec12-s05-05` — Chi phí bitmap

Đây vẫn là trang có mật độ thông tin cao nhất mạch.

Bản sửa hiện có 58 trên 60 đơn vị chữ, một bảng bốn cột, hai ví dụ tính số từ và một bất đẳng thức dung lượng.

Nên tổ chức thành hai vùng có tiêu đề ngắn.

**Vùng trên — Số phép toán**

Giữ bảng hiện tại, bổ sung trực tiếp kết quả ứng với 10 000 vị trí.

\[
\text{AND, OR: }313
\qquad
\text{NOT có }E\text{: }626
\]

**Vùng dưới — Số bit lưu trữ**

Giữ bất đẳng thức và lựa chọn một ví dụ cụ thể về từ khóa hiếm nếu không đủ diện tích cho cả hai trường hợp.

Một dải 32 ô, gồm 12 ô có dữ liệu và 20 ô làm nhạt, cũng có thể thay cho câu “Một phép toán xử lý \(w\) bản ghi”. Dải này giải thích được cả độ rộng từ máy lẫn sự cần thiết của phép làm tròn.

### `lec12-s05-06` — Chỉ mục đảo

Bố cục trái là tài liệu, phải là danh sách theo từ đã đúng hướng.

Nên dựng ba danh sách thành ba hàng thẳng nhau thay vì một công thức dài chứa cả ba danh sách.

Tô đậm hai lần xuất hiện của `data` trong tài liệu 1 và 2. Dùng hai đường nối mảnh tới hai số trong danh sách tương ứng bên phải.

Đặt bitmap `110` ngay dưới danh sách `data`, với ba vị trí có nhãn tài liệu 1, 2, 3.

Sinh viên sẽ nhìn thấy thao tác đảo chiều tra cứu từ tài liệu chứa những từ nào sang một từ nằm trong những tài liệu nào.

### `lec12-s05-07` — Trộn hai danh sách

Nên đổi tiêu đề thành:

> Tìm giao hai danh sách bằng hai con trỏ

Phép giao là thuật toán thực sự được chạy trên trang. Tiêu đề này giúp sinh viên tránh áp dụng quy tắc xuất kết quả của phép giao cho phép hợp hoặc hiệu.

Thay câu “Như bước trộn của sắp xếp trộn” bằng:

> Bắt đầu ở hai đầu danh sách. Dừng khi một bên hết.

Vẫn có thể nhắc sự liên hệ với sắp xếp trộn trong lời giảng.

Cần kiểm tra lại số đếm khi dựng hình. Trang hiện đã ghi 30 trên 30 đơn vị chữ, trong khi quy ước chung còn tính nhãn hình dài hơn năm âm tiết. Nên rút nhãn khung đầu thành “Xuất 1, tiến cả hai”.

### `lec12-s05-08` — Bất biến và chi phí

Giữ màu xanh cho định vị và màu cam cho truyền khối như quy ước toàn bài.

Đề nghị chia trang thành hai vùng rõ ràng.

**Phía trên — Vì sao đúng và cần bao nhiêu lần so?**

Dùng bất biến đã chỉnh. Đặt ngay dưới đó:

\[
\underbrace{2}_{\text{thực tế}}
\leq
\underbrace{2+2}_{\text{tổng độ dài}}
=4
\]

Giữ công thức tổng quát cùng dòng hoặc ngay phía trên.

Một chú thích ngắn rất có giá trị:

> Mỗi lần so, ít nhất một con trỏ tiến lên.

**Phía dưới — Đọc hai danh sách mất bao lâu?**

Giữ công thức và dòng thay số hiện tại.

Có thể minh họa bằng hai dải khối, mỗi dải có một dấu định vị màu xanh ở đầu và một ô truyền khối màu cam.

Ghi rõ giả thiết đã biết vị trí đầu danh sách và mỗi danh sách được lưu liền nhau. Chi phí 8,2 ms là thời gian đọc hai danh sách theo mô hình này, chưa cộng thời gian tra từ điển hay lấy nội dung tài liệu.

Cách chia này đặc biệt hữu ích để sinh viên phân biệt hai đại lượng có đơn vị hoàn toàn khác nhau là số lần so sánh và thời gian I/O.

### `lec12-s05-09` — Bài toán tổng quát

Bổ sung ví dụ đếm hai trong ba từ như đề xuất ở mục 4.

Ngoài ví dụ chính, có thể đặt một câu hỏi bằng lời giảng:

> Nếu tài liệu 3 không còn từ `base`, kết quả thay đổi thế nào?

Khi đó số từ khớp của ba tài liệu lần lượt là 2, 2, 1. Chỉ tài liệu 1 và 2 đạt ngưỡng.

Biến thể này giúp kiểm tra sinh viên thực sự hiểu nghĩa “ít nhất hai”, vì trong ví dụ gốc cả ba tài liệu đều đạt ngưỡng.

---

## 6. Đánh giá mức độ sẵn sàng để dựng trang chiếu

Tôi đề nghị **giữ cấu trúc 10 trang và thời lượng 26 phút của bản hiện tại**. Không cần mở rộng thêm nội dung lý thuyết hay đưa thuật toán dùng đống từ phần bài tập lên phần giảng.

Trước khi dựng, nên ưu tiên năm thay đổi sau, theo thứ tự:

1. `lec12-s05-03` — Phân biệt đếm bit với đọc khối để lấy bản ghi.
2. `lec12-s05-00`, `lec12-s05-01` — Đưa động cơ kết hợp tập kết quả lên mặt trang.
3. `lec12-s05-05`, `lec12-s05-06` — Bổ sung ví dụ dung lượng của một từ khóa hiếm.
4. `lec12-s05-07`, `lec12-s05-08` — Làm rõ lý do loại số nhỏ hơn và phát biểu đầy đủ bất biến.
5. `lec12-s05-09` — Minh họa ngưỡng trung gian bằng ba danh sách đã học.

Sau khi chỉnh, điều mong đợi là sinh viên có thể tự kể lại toàn mạch như sau:

> Mỗi điều kiện chọn ra một tập bản ghi. Ta có thể kết hợp các tập này trước khi đọc nội dung bản ghi. Nếu một giá trị khớp nhiều bản ghi, các hàng bit thẳng cột cho phép xử lý nhiều vị trí cùng lúc. Nếu một từ khóa rất hiếm, chỉ lưu số tài liệu chứa từ đó có thể gọn hơn. Vì các danh sách đã xếp tăng, ta có thể tìm số chung bằng một lượt đi song song. Khi có nhiều từ khóa, bài toán trở thành đếm xem mỗi số tài liệu có mặt trong bao nhiêu danh sách.

Bản sửa hiện đã cung cấp phần lớn dữ kiện để sinh viên xây dựng được lời kể này. Những phần còn thiếu chủ yếu là các mối liên hệ nhân quả giữa các bước.

## 7. Chấm điểm

So với vòng trước, mức tiến bộ lớn nhất nằm ở trực quan hóa, khả năng chạy tay thuật toán và liên kết ví dụ với phép tính. Các tiêu chí về ý đồ, hiểu trực quan thuật toán và liên kết ví dụ–toán vẫn dưới 9 vì mục **Kể lại như sinh viên** còn những khoảng trống đã xác định.

Điểm trực quan hóa đánh giá thiết kế bảng và hình dự kiến trong storyboard. Chưa có trang chiếu thực tế để kiểm tra kích thước chữ, độ tương phản, khoảng cách và khả năng đọc bảng 13 cột trên màn hình nhỏ.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

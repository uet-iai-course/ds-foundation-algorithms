# Nhận xét của Codex: mạch 6 "Tổng kết", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 10 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach6-2026-12-21-vong4.md`.
- Điểm: Ý đồ của mạch 8,8; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Mạch 6. Tổng kết

**Bài 12. Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ**

Báo cáo đánh giá theo 10 ảnh chụp hiện tại, đối chiếu công thức trong `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được [trang bài giảng trực tuyến](https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6), nên lấy ảnh đính kèm làm căn cứ chính. Trong `mach.md` không có dấu `⟨bấm k⟩`, vì vậy các trình tự hiện nội dung dưới đây là đề xuất cho lần chỉnh sửa tiếp theo.

## 1. Kể lại như sinh viên

*Trong mục này, em chỉ sử dụng những gì nhìn thấy hoặc suy ra được từ mặt 10 trang chiếu. Những kiến thức cần bổ sung từ bên ngoài được để lại cho phần góp ý.*

### 1.1. Ý đồ của phần này

Em cần quyết định khi nào nên dùng chỉ mục và khi nào nên quét toàn bộ 400 khối của bảng đăng ký học, vì một phương pháp đọc ít khối hơn vẫn có thể mất nhiều thời gian hơn nếu phải định vị nhiều lần. Muốn quyết định, em cần xem loại truy vấn, số bản ghi khớp, số khối phải đọc và các giả thiết về cách lưu trữ dữ liệu. Phần này đi từ tổng hợp các kết quả và so sánh thuật toán, qua ví dụ tính ngưỡng chuyển sang quét và ảnh hưởng của bộ đệm, đến vận dụng vào phép chọn có phủ định và tự kiểm tra kiến thức.

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ tệp — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`

**Ý tưởng.** Đọc lần lượt toàn bộ tệp để tìm các bản ghi thỏa điều kiện.

Em định vị tới đầu vùng dữ liệu, đọc lần lượt các khối, kiểm tra điều kiện và giữ lại những bản ghi phù hợp. Nếu các khối nằm liền nhau, em chỉ cần định vị một lần rồi truyền liên tiếp các khối.

Cách này dùng được với mọi điều kiện vì em xét toàn bộ dữ liệu. Đây là phương án cơ sở để so sánh với những phương pháp tiếp theo.

Nhìn biểu đồ ở `lec12-s06-03b`, em thấy phần lớn thời gian quét trong ví dụ dành cho truyền dữ liệu.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

**Ý tưởng.** Tận dụng việc tệp đã xếp theo khóa để tìm một giá trị mà chỉ cần đọc một phần nhỏ của tệp.

Em kiểm tra điều kiện tệp đã được xếp theo khóa. Nếu cần tìm một giá trị trong 400 khối, em biết có thể chỉ phải đọc tối đa chín khối.

So với quét, phương pháp này cho phép bỏ qua phần lớn tệp.

Tuy nhiên, chọn khối nào đầu tiên, so sánh với khóa nào trong khối, loại bỏ phía nào, tiếp tục ở đâu và khi nào dừng thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

Em chưa giải thích được vì sao bỏ qua nhiều khối như vậy mà vẫn tìm đúng.

#### B+-Tree tìm điểm — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

**Ý tưởng.** Dùng một cây cân bằng để dẫn đường tới bản ghi có khóa cần tìm.

Nhìn hình bên phải `lec12-s06-03b`, em kể lại được đường tìm trong ví dụ.

1. Bắt đầu ở gốc.
2. Đi qua hai mức nút trong.
3. Đến lá.
4. Từ lá đi tới khối chứa bản ghi.

Mỗi nút chiếm một khối. Nếu bộ đệm rỗng, em phải đọc cả năm khối trên đường này.

Khác với tìm nhị phân trực tiếp trên tệp đã xếp, ở đây em có một cấu trúc cây riêng để dẫn đường tới dữ liệu.

Cách dùng khóa trong nút để chọn nhánh, vì sao nhánh được chọn chứa khóa cần tìm và cách phát hiện khóa không tồn tại thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`).

#### B+-Tree tìm khoảng — `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`

**Ý tưởng.** Dùng cây để tìm những bản ghi có khóa thuộc một khoảng giá trị.

Em xác định khoảng cần lấy, chẳng hạn từ Brooklyn trở đi. Sau đó em cân nhắc giữa tìm khoảng bằng cây và quét. Trang chiếu gợi ý dùng chỉ mục nếu dữ liệu phân cụm hoặc số bản ghi khớp nhỏ.

Khác tìm điểm, em có thể cần lấy nhiều giá trị khóa liên tiếp.

Cách tìm đầu khoảng, chuyển từ lá này sang lá khác, lấy các bản ghi và nhận ra đã đi hết khoảng thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`).

Em cũng chưa giải thích được dữ liệu phân cụm giúp giảm số lần đọc ở bước nào.

#### Chèn vào B+-Tree — `lec12-s06-01`

**Ý tưởng.** Thêm một khóa vào cây và xác định số nút phải đọc, ghi khi cập nhật.

Em biết số nút đọc bằng số mức của cây và số nút ghi có thể nhiều hơn số nút đọc.

Khác với các thao tác tra cứu trước, chèn làm thay đổi cấu trúc dữ liệu.

Cách xác định vị trí chèn, xử lý nút đầy, cập nhật nút cha và duy trì cây cân bằng thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Dùng một bảng để xác định thùng cần tra khi đã biết khóa.

Em tra bảng trong bộ nhớ, theo mục tương ứng tới một thùng rồi đọc thùng đó. Nếu không có tràn, em chỉ phải tra một thùng.

So với việc đi qua nhiều mức cây, cách này có thể cần ít lần đọc đĩa hơn khi tìm một khóa. Sơ đồ lựa chọn cũng chỉ gợi ý băm cho truy vấn điểm.

Cách biến khóa thành địa chỉ bảng, kiểm tra khóa trong thùng, lý do nhiều mục cùng trỏ tới một thùng và cách mở rộng khi thùng đầy thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`).

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`

**Ý tưởng.** Dùng các bit để xử lý nhiều điều kiện trên những thuộc tính có ít giá trị.

Em biết cần đánh số liên tiếp và thực hiện các phép toán trên bit. Khi phủ định bitmap, em còn phải AND với một đại lượng gọi là \(E\).

Khác với băm, bitmap được gợi ý khi em cần phối hợp nhiều điều kiện.

Mỗi bit đại diện cho đối tượng nào, khi nào đặt bit bằng một, cách kết hợp điều kiện, cách lấy bản ghi từ kết quả và ý nghĩa của \(E\) đều **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`).

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Dùng các danh sách tăng để trả lời truy vấn từ khóa.

Em biết cần đọc hai danh sách và so sánh các phần tử của chúng. Khác với bitmap, dữ liệu được xử lý ở đây là các danh sách có thứ tự.

Một từ khóa dẫn tới danh sách nào, phần tử trong danh sách đại diện cho điều gì, đang tìm giao hay hợp, cách di chuyển trong hai danh sách và khi nào ghi nhận kết quả thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`).

Em cũng chưa giải thích được vai trò của điều kiện tăng nghiêm ngặt.

#### Lựa chọn phương pháp tra cứu — `lec12-s06-00`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Xác định những phương pháp phù hợp với truy vấn rồi so sánh chi phí của chúng với quét.

Em đọc sơ đồ lựa chọn từ trên xuống.

1. Nếu tìm một khóa, em cân nhắc B+-Tree hoặc băm.
2. Nếu tìm một khoảng, em cân nhắc B+-Tree.
3. Nếu có nhiều điều kiện trên thuộc tính ít giá trị, em cân nhắc bitmap.
4. Nếu tìm theo từ khóa, em cân nhắc chỉ mục đảo.
5. Trong mọi trường hợp, em so sánh với quét.

Với cây bốn mức, đệm rỗng và mỗi bản ghi khớp cần một lần định vị riêng, em chọn cây khi có sáu bản ghi khớp và chọn quét khi có bảy bản ghi khớp.

Em hiểu rằng cùng một cấu trúc có thể có lợi hoặc bất lợi tùy số lượng kết quả.

Nếu vẫn có bảy bản ghi nhưng chúng nằm gần nhau, em phải tính lại thế nào thì **không rút ra được từ trang chiếu** (`lec12-s06-00`, `lec12-s06-03`).

Em cũng chưa hiểu vì sao tìm nhị phân có trong bảng so sánh nhưng lại vắng mặt trong sơ đồ lựa chọn.

#### Sử dụng bộ nhớ đệm — `lec12-s06-03b`

**Ý tưởng.** Giữ những mức trên của cây trong bộ nhớ để giảm số lần đọc đĩa.

Em giữ gốc và hai mức nút trong ở bộ nhớ. Mỗi lần tìm, em đi qua ba mức này, đọc một lá từ đĩa rồi đọc khối chứa bản ghi. Em lặp lại việc đó cho 100 truy vấn điểm.

Số khối đọc từ đĩa cho mỗi truy vấn giảm từ năm xuống hai. Vì vậy, tổng thời gian đọc đĩa giảm xuống dưới một giây.

Đây là phương pháp em kể lại được rõ nhất. Hình vẽ cho em thấy đường tìm kiếm được giữ nguyên trong khi số khối thực sự phải đọc từ đĩa thay đổi.

#### Phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

**Ý tưởng.** Biến điều kiện phủ định thành một hoặc hai khoảng giá trị để có thể sử dụng B+-Tree.

- Với câu (a), em bỏ các thành phố đứng trước Brooklyn theo thứ tự từ điển. Em giữ Brooklyn và các thành phố đứng sau.
- Với câu (b), em loại bỏ mọi bản ghi có thành phố là Brooklyn. Em giữ hai phía còn lại.
- Sau đó em lựa chọn giữa quét và tìm các khoảng vừa xác định.

Cách biến đổi này thực hiện được vì tên thành phố có thứ tự từ điển. Khác với các ví dụ trước, em phải chuyển điều kiện truy vấn thành dạng thích hợp trước khi lựa chọn cách truy cập dữ liệu.

Em biết câu (b) thường được khuyên dùng quét. Vì sao số khối chứa Brooklyn và cách phân bố các bản ghi có thể đảo ngược lựa chọn thì **không rút ra được từ trang chiếu** (`lec12-s06-05`).

### 1.3. Kể lại các công thức chính

#### a. Thời gian đọc một khối và quét toàn bộ tệp — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`

\[
T_{\text{quét}}=t_S+b_rt_T.
\]

Ghép công thức với chú giải màu ở `lec12-s06-03b`, em hiểu được các thành phần.

- \(t_S\) là thời gian định vị, trong ví dụ bằng 4 ms.
- \(t_T\) là thời gian truyền một khối, trong ví dụ bằng 0,1 ms.
- \(b_r\) là số khối của tệp, trong ví dụ bằng 400.

Đọc riêng một khối cần định vị rồi truyền khối đó.

\[
4+0{,}1=4{,}1\text{ ms}.
\]

Quét tệp liền nhau cần định vị một lần rồi truyền 400 khối.

\[
4+400\cdot0{,}1=44\text{ ms}.
\]

Em dùng 44 ms làm mốc so sánh các phương pháp khác.

Đến `lec12-s06-03b`, em mới có đủ chú giải để hiểu ý nghĩa màu sắc và đơn vị của các phép tính đã gặp ở trang trước.

#### b. Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\lfloor\log_2 b_r\rfloor+1.
\]

Em lấy số khối của tệp, tính lôgarit cơ số hai, làm tròn xuống rồi cộng một để được số khối tối đa cần đọc.

Với 400 khối, kết quả là chín.

\[
T\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T).
\]

Em nhân số khối tối đa với thời gian đọc riêng một khối để có cận trên của thời gian tìm kiếm.

Trong ví dụ, em tính được tối đa \(9\cdot4{,}1=36{,}9\) ms và có thể so sánh với 44 ms khi quét.

Vì sao có cơ số hai, phép làm tròn xuống và số cộng một thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

#### c. Chiều cao B+-Tree — `lec12-s06-01`, `lec12-s06-06`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil,
\qquad n\ge4,\quad N\ge2.
\]

Từ câu hỏi tự kiểm tra, em suy đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là số mức.

Với cây bậc sáu và 20 khóa, em lấy cơ số ba, tính lôgarit của 20 rồi làm tròn lên, được cận ba mức. Em dùng số mức để ước lượng lượng công việc tìm kiếm.

Ý nghĩa của việc lấy nửa bậc cây, hai phép làm tròn, các điều kiện áp dụng và việc có thực sự dựng được cây ba mức với 20 khóa hay không thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-06`).

#### d. Tìm điểm bằng B+-Tree — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

\[
T=(h_i+1)(t_S+t_T).
\]

Em đọc một nút tại mỗi mức cây. Sau khi đến lá, em còn phải đọc thêm một khối chứa bản ghi.

Nếu đệm rỗng và mỗi nút chiếm một khối, em nhân tổng số khối đó với thời gian đọc riêng một khối.

Hình cây bốn mức và năm khối giúp em giải thích được số cộng một. Đây là công thức có liên hệ với hình vẽ rõ nhất trong mạch.

#### e. Tìm khoảng bằng B+-Tree — `lec12-s06-01`

\[
\le h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\quad\text{nút}.
\]

Em nhận ra \(h_i\) liên quan tới đường đi trong cây, \(m\) liên quan đến số kết quả khớp và toàn bộ biểu thức cho một cận về số nút.

Mẫu số đo gì, vì sao phải chia và làm tròn, số cộng một dành cho phần nào và biểu thức đã tính các khối chứa bản ghi hay chưa thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

Đặc biệt, em chưa nối được biểu thức này với cách tính \(4+m\) ở `lec12-s06-03`.

#### f. Chèn vào B+-Tree — `lec12-s06-01`

\[
\text{Đọc }h_i,\qquad
\text{ghi}\le2h_i+1\text{ nút},\qquad n\ge3.
\]

Em hiểu số nút đọc bằng số mức của cây. Số nút ghi có thể nhiều hơn và có một cận trên.

Vì sao có thể ghi hai nút ở mỗi mức, số cộng một ứng với nút nào và điều kiện về bậc cây có vai trò gì thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

#### g. Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`

\[
2^{g-g_j}.
\]

Em biết kết quả là số mục trong bảng cùng trỏ tới thùng \(j\).

Ý nghĩa của \(g\), \(g_j\), lý do lấy hiệu và lý do sử dụng lũy thừa của hai thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

\[
T=t_S+t_T.
\]

Nếu bảng nằm trong bộ nhớ và không có tràn, em chỉ phải định vị và truyền một khối theo mô hình trên trang. Em dùng thời gian này để so sánh các phương pháp tìm điểm.

Việc bản ghi đã nằm trong thùng hay còn cần đọc thêm một khối dữ liệu thì **không rút ra được từ trang chiếu** (`lec12-s06-02`).

#### h. Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\left\lceil\frac{n_r}{w}\right\rceil.
\]

Em biết kết quả là số phép toán cần thực hiện.

\(n_r\) đếm gì, \(w\) đo gì, vì sao chia rồi làm tròn lên và làm sao so sánh kết quả này với thời gian đọc đĩa thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`).

Ý nghĩa của phép AND với \(E\) sau khi thực hiện NOT cũng **không rút ra được từ trang chiếu** (`lec12-s06-06`).

#### i. Trộn danh sách — `lec12-s06-01`, `lec12-s06-02`

\[
\le |L_1|+|L_2|\text{ lần so}.
\]

Em hiểu số lần so sánh bị chặn trên bởi tổng số phần tử của hai danh sách.

Vì sao mỗi lần so sánh giúp tiến gần tới lúc kết thúc thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

\[
T=2t_S+(b_1+b_2)t_T.
\]

Em suy đoán cần định vị hai lần để bắt đầu đọc hai danh sách, sau đó truyền các khối của chúng. \(b_1,b_2\) có lẽ là số khối của từng danh sách.

Định nghĩa trực tiếp của hai đại lượng này và điều kiện để chỉ cần hai lần định vị thì **không rút ra được từ trang chiếu** (`lec12-s06-02`).

#### j. Ngưỡng chuyển từ chỉ mục sang quét — `lec12-s06-03`, `lec12-s06-03b`

\[
\begin{aligned}
m=6&\colon (4+6)\cdot4{,}1=41<44,\\
m=7&\colon (4+7)\cdot4{,}1=45{,}1>44,\\
&(4+m)\cdot4{,}1\le44\iff m\le6.
\end{aligned}
\]

Em hiểu bốn trong ngoặc là số mức cây, \(m\) là số bản ghi khớp, 4,1 ms là thời gian đọc riêng một khối và 44 ms là thời gian quét toàn bộ tệp.

Với giả thiết mỗi bản ghi khớp cần một lần định vị riêng, em chọn cây khi khớp tối đa sáu bản ghi. Từ bảy bản ghi, em chọn quét.

Em giải thích được quyết định trong ví dụ. Cách tính khi nhiều bản ghi nằm chung một khối, khi các khối nằm liên tiếp hoặc khi phải đọc thêm các lá của cây thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-03`).

#### k. Thời gian đọc đĩa của 100 truy vấn điểm — `lec12-s06-03b`

\[
\begin{aligned}
100(4+400\cdot0{,}1)&=4\,400,\\
100\cdot5(4+0{,}1)&=2\,050,\\
100\cdot2(4+0{,}1)&=820<1\,000\text{ ms}.
\end{aligned}
\]

Em nhân chi phí một truy vấn với 100.

- Quét cần định vị một lần và truyền 400 khối cho mỗi truy vấn.
- Cây với đệm rỗng cần đọc năm khối cho mỗi truy vấn.
- Cây giữ ba mức trên trong bộ nhớ cần đọc hai khối cho mỗi truy vấn.

Em đối chiếu kết quả với vạch một giây. Chỉ phương án thứ ba nằm dưới vạch.

Em có thể kết luận về tổng thời gian đọc đĩa trong ví dụ. Tổng thời gian xử lý hoàn chỉnh của 100 truy vấn thì **không rút ra được từ trang chiếu** (`lec12-s06-03b`).

#### l. Biến đổi điều kiện phủ định — `lec12-s06-04`, `lec12-s06-05`

Gọi \(x\) là tên thành phố và \(B\) là Brooklyn.

\[
\neg(x<B)\iff x\ge B.
\]

Em giữ Brooklyn và mọi thành phố đứng sau nó.

\[
\neg(x=B)\iff x<B\lor x>B.
\]

Em giữ các thành phố đứng trước hoặc đứng sau Brooklyn, loại bỏ chính Brooklyn.

Em dùng kết quả biến đổi để xác định cần tìm một khoảng hay hai khoảng.

Đây là phần em có thể giải thích khá đầy đủ bằng lời.

### 1.4. Sau khi đọc hết phần tổng kết, em tự làm được gì?

Em làm được ba việc tương đối chắc chắn.

- Tính thời gian quét và thời gian tìm điểm bằng cây trong ví dụ đã cho.
- Giải thích vì sao giữ ba mức cây trong bộ nhớ giúp giảm thời gian đọc đĩa.
- Biến đổi hai điều kiện phủ định thành các khoảng giá trị.

Em làm được một phần hai câu đầu trong `lec12-s06-06` bằng cách thay số vào công thức.

Nhưng nếu thầy cô che bảng công thức và yêu cầu em vẽ lại cách tìm khoảng, cách tách thùng băm, cách trộn hai danh sách hoặc giải thích vì sao NOT cần \(E\), em chưa làm được.

Điều em còn băn khoăn nhất là **khi biết số bản ghi khớp, làm sao biết thực sự phải đọc bao nhiêu khối và định vị bao nhiêu lần?**

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Kết luận chung

**Chưa xác nhận được thay đổi đáng kể nào trên mặt 10 trang so với phiên bản được mô tả trong `nhan-xet-truoc.md`.**

Đây là điểm cần phân biệt rõ khi đánh giá vòng chỉnh sửa này. Nhiều ưu điểm của bản hiện tại đã được báo cáo trước ghi nhận, kể cả tiêu đề giới hạn phạm vi thời gian đọc đĩa ở `lec12-s06-03b`.

Tôi không có bộ ảnh phiên bản cũ để so sánh từng điểm ảnh, nên chưa thể kết luận rằng mã nguồn hoàn toàn không thay đổi. Tuy nhiên, xét về nội dung, công thức, hình minh họa và thứ tự trình bày mà sinh viên nhìn thấy, các đề xuất quan trọng của vòng gần nhất vẫn còn nguyên tính thời sự.

### 2.2. Những đề xuất đã được đáp ứng tốt và tiếp tục được duy trì

#### Đưa bài toán 400 khối lên đầu mạch — `lec12-s06-00`

**Mức độ đáp ứng — Khá.**

Trang mở đầu có bảng đăng ký học, quy mô 400 khối, hai phương án chỉ mục và quét, cùng bốn yếu tố cần cân nhắc.

Sinh viên biết ngay đối tượng đang xét. Đây là một ưu điểm đáng giữ.

Đề xuất biến bối cảnh ấy thành câu hỏi dự đoán và hai phương án có thể quan sát vẫn chưa được thực hiện.

#### Đặt hai trường hợp sáu và bảy bản ghi trước kết luận — `lec12-s06-03`

**Mức độ đáp ứng — Khá.**

Thứ tự hai ví dụ, bất phương trình rồi kết luận bằng lời là hợp lý. Sinh viên có thể quan sát hai kết quả nằm ở hai phía của mốc 44 ms.

Phần thiếu vẫn là hình minh họa đại lượng đang tăng và nguồn gốc của các con số.

#### Lấy quét làm phương án so sánh chung — `lec12-s06-03`

**Mức độ đáp ứng — Tốt.**

Dải “so với quét” chạy dưới cả bốn nhánh là một lựa chọn thiết kế tốt. Nó nhắc sinh viên rằng sau khi tìm được cấu trúc có khả năng đáp ứng truy vấn, vẫn cần đánh giá chi phí.

Sơ đồ còn thiếu bước chuyển từ tên cấu trúc sang số khối và số lần định vị thực tế.

#### Hình đường tìm kiếm, biểu đồ thời gian và chú giải màu — `lec12-s06-03b`

**Mức độ đáp ứng — Rất tốt.**

Các thành phần phối hợp hiệu quả.

- Khung bộ nhớ cho biết ba mức nào đã có sẵn.
- Dấu ngoặc phân biệt bốn mức cây, năm khối trên đường tìm và hai khối phải đọc.
- Màu xanh và cam nối phép tính với biểu đồ.
- Vạch một giây và phần gạch chéo làm nổi bật phương án vượt ngân sách thời gian.
- Tiêu đề giới hạn kết luận ở thời gian đọc đĩa.

Đây tiếp tục là trang có khả năng giải thích trực quan tốt nhất của mạch.

#### Tách đề bài và lời giải phủ định — `lec12-s06-04`, `lec12-s06-05`

**Mức độ đáp ứng — Tốt về hình thức.**

Hai câu (a), (b) được phân biệt rõ. Biểu thức hai khoảng ở câu (b) được ngắt dòng hợp lý. Sinh viên có cơ hội tự giải trước khi xem đáp án.

Phần giải thích quyết định sử dụng chỉ mục vẫn còn ngắn.

### 2.3. Những đề xuất mới được đáp ứng một phần

- **`lec12-s06-00`** — Có bối cảnh 400 khối và các yếu tố cần cân nhắc. Chưa có câu hỏi dự đoán, hình hai phương án và chuỗi hành động để đưa ra quyết định.
- **`lec12-s06-03`** — Có giả thiết mỗi bản ghi khớp cần một lần định vị. Chưa minh họa khi nào giả thiết ấy đúng và khi nào nó thay đổi.
- **`lec12-s06-03`** — Có sơ đồ chọn cấu trúc. Chưa có tầng ước lượng chi phí và chưa đưa tìm nhị phân vào nhánh thích hợp.
- **`lec12-s06-03b`** — Có truy vấn điểm, thời gian đọc đĩa và hình bộ đệm. Chưa có nhãn phương án cạnh từng dòng công thức, câu hỏi nối lại ví dụ bảy bản ghi và kết quả định lượng phần tiết kiệm.

Các mức đáp ứng này đã được nhận xét trước mô tả khá đầy đủ. Chưa có căn cứ để tính chúng thành tiến bộ mới của vòng hiện tại.

### 2.4. Những đề xuất quan trọng chưa thấy được thực hiện

- **`lec12-s06-01`** — Chưa tách kết quả tra cứu khỏi kết quả cấu trúc và cập nhật. Chưa có hình gợi nhớ thao tác của từng thuật toán.
- **`lec12-s06-02`** — Chưa tách chi phí CPU và I/O. Chưa có cột thao tác chính, hình bitmap và hình trộn danh sách.
- **`lec12-s06-03`** — Chưa có hình bảy bản ghi nằm trong hai khối và bảy khối. Chưa có đồ thị ngưỡng. Bài toán ngưỡng và sơ đồ lựa chọn vẫn cùng nằm trên một trang.
- **`lec12-s06-03b`** — Chưa dùng cùng truy vấn bảy bản ghi để chứng minh bộ đệm có thể đảo ngược quyết định.
- **`lec12-s06-04`, `lec12-s06-05`** — Chưa có dãy thành phố để trực quan hóa phép phủ định và hai ví dụ về phân bố Brooklyn.
- **`lec12-s06-06`** — Chưa có gợi ý, đáp án tự kiểm tra hoặc câu hỏi vận dụng về số bản ghi và số khối.
- **`lec12-s06-07`** — Chưa bổ sung mục tiêu năng lực cho từng nhóm bài tập.
- **`lec12-s06-08`** — Chưa nhóm tài liệu theo vấn đề cần ôn. Câu nối sang bài sau vẫn chỉ giới thiệu chủ đề.

Về tổ chức toàn mạch, hai bảng lớn vẫn xuất hiện trước ví dụ giải thích chi phí. Đề xuất chuyển sang trình tự đặt vấn đề, quan sát, tính toán, khái quát và vận dụng chưa được thực hiện.

---

## 3. Ba vấn đề cần ưu tiên sửa nhất

### 3.1. Sinh viên cần phân biệt ba đại lượng khác nhau

**Trang liên quan — `lec12-s06-00`, `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-05`.**

Nhận xét lần trước đã chỉ ra nguy cơ sinh viên đồng nhất số bản ghi khớp với số khối dữ liệu. Khi xem lại toàn mạch, tôi cho rằng cần làm rõ thêm một đại lượng nữa.

1. Số bản ghi khớp.
2. Số khối dữ liệu cần truyền.
3. Số lần phải định vị để đọc các khối đó.

Ba đại lượng này quyết định những phần khác nhau của chi phí.

Ở `lec12-s06-03`, sinh viên thấy số bản ghi khớp được cộng trực tiếp vào số mức cây. Trong khi đó, `lec12-s06-02` và `lec12-s06-03b` cho thấy định vị và truyền khối có chi phí rất khác nhau.

Điểm quan trọng nhất mà sinh viên cần tự phát hiện là **ngay cả khi số bản ghi khớp và số khối cần đọc đều giữ nguyên, cách bố trí các khối vẫn có thể làm thay đổi phương án tốt nhất.**

#### Hình nên bổ sung tại `lec12-s06-03`

Vẽ cùng một đường tìm B+-Tree bốn mức ở bên trái. Bên phải chia thành ba hàng, mỗi hàng gồm 12 khối đại diện cho một phần của tệp 400 khối. Mỗi khối chia thành bốn vị trí bản ghi.

Cả ba hàng đều có bảy bản ghi khớp, cùng màu.

**Hàng A — Bảy bản ghi nằm trong hai khối rời nhau.**

- Một khối chứa bốn bản ghi khớp.
- Một khối chứa ba bản ghi khớp.
- Hai khối có đường viền đậm.
- Hai mũi tên từ lá tới hai khối.

**Hàng B — Bảy bản ghi nằm trong bảy khối rời nhau.**

- Mỗi khối chứa một bản ghi khớp.
- Các khối cần đọc nằm xen kẽ với những khối không cần đọc.
- Bảy mũi tên riêng từ lá tới dữ liệu.

**Hàng C — Bảy bản ghi nằm trong bảy khối liên tiếp.**

- Mỗi khối chứa một bản ghi khớp.
- Bảy khối được đặt cạnh nhau.
- Một mũi tên tới khối đầu, tiếp theo là một đường chạy qua cả bảy khối.

Bên dưới hình, đặt ba bộ đếm chung.

> **Bản ghi khớp → Khối cần truyền → Lần định vị**

Cho sinh viên đếm trước khi hiện thời gian.

#### Dựng lại công thức từ hình

Gọi \(d\) là số khối dữ liệu cần truyền và \(s\) là số lần định vị để đọc phần dữ liệu ấy.

Giả sử đường tìm trong cây cần bốn lần đọc riêng, mọi con trỏ cần thiết đã có sau khi đọc lá đầu tiên, chưa phải duyệt thêm lá và không phải đọc lại khối dữ liệu.

\[
T_{\text{cây}}
=\underbrace{4\cdot4{,}1}_{\text{đọc chỉ mục}}
+\underbrace{4s}_{\text{định vị dữ liệu}}
+\underbrace{0{,}1d}_{\text{truyền dữ liệu}}
\quad\text{ms}.
\]

Khi ấy, ba hình cho ba kết quả.

- **Hàng A.** Hai khối, hai lần định vị. Tổng thời gian \(16{,}4+8+0{,}2=24{,}6\) ms. Chọn cây.
- **Hàng B.** Bảy khối, bảy lần định vị. Tổng thời gian \(16{,}4+28+0{,}7=45{,}1\) ms. Chọn quét.
- **Hàng C.** Bảy khối liên tiếp, một lần định vị. Tổng thời gian \(16{,}4+4+0{,}7=21{,}1\) ms. Chọn cây.

Cả ba cùng so với 44 ms.

Hàng C đặc biệt đáng giá về mặt sư phạm. Sinh viên nhìn thấy trường hợp đọc bảy khối còn nhanh hơn đọc hai khối rời nhau.

Sau đó mới quay lại trường hợp riêng đang xét trên trang, khi \(s=d=m\).

\[
T_{\text{cây}}=(4+m)\cdot4{,}1.
\]

Lúc này, sinh viên đã có căn cứ để tự giải thích vì sao công thức ngắn gọn ấy áp dụng được và khi nào phải thay đổi nó.

### 3.2. Cần cho sinh viên nhìn thấy chi phí được tạo ra từ những thao tác nào

**Trang liên quan — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`.**

Ở `lec12-s06-03`, sinh viên gặp ngay các số 4, 0,1, 4,1 và 44. Đến trang sau mới có chú giải định vị và truyền khối.

Đặc biệt, hai số 4 trong bài toán có ý nghĩa hoàn toàn khác nhau.

- Số 4 trong \(4+m\) đếm số mức cây.
- Số 4 trong \(4+0{,}1\) đo thời gian định vị tính bằng ms.

Một sinh viên có thể thực hiện đúng phép nhân mà chưa hiểu các đại lượng đang được nhân có đơn vị gì.

#### Hình nên bổ sung trước phép tính ngưỡng tại `lec12-s06-03`

Dùng hai dòng thời gian với quy ước màu giống `lec12-s06-03b`.

**Dòng thứ nhất — Đọc 400 khối liên tiếp.**

Một đoạn xanh biểu diễn 4 ms định vị, tiếp theo là đoạn cam dài biểu diễn 40 ms truyền 400 khối.

\[
\underbrace{4}_{\text{định vị}}
+\underbrace{400\cdot0{,}1}_{\text{truyền 400 khối}}
=44\text{ ms}.
\]

**Dòng thứ hai — Đọc riêng từng khối.**

Mỗi lần đọc gồm một đoạn xanh 4 ms và một đoạn cam 0,1 ms.

\[
\underbrace{4}_{\text{định vị}}
+\underbrace{0{,}1}_{\text{truyền một khối}}
=4{,}1\text{ ms}.
\]

Lặp lại đoạn thứ hai cho đến khi vượt chiều dài của dòng thứ nhất.

Đặt câu hỏi ngay trên hình.

> Với 44 ms, em đọc riêng được tối đa bao nhiêu khối?

Sinh viên đếm được mười khối. Bốn khối đã dành cho đường đi trong cây, còn sáu khối dành cho dữ liệu.

Cách đếm này giải thích được ngưỡng sáu trước khi cần giải bất phương trình.

### 3.3. Hai bảng tổng kết chưa giúp sinh viên dựng lại thuật toán

**Trang liên quan — `lec12-s06-01`, `lec12-s06-02`.**

Hai bảng hiện hữu ích đối với người đã hiểu bài và cần tra cứu kết quả. Với người lần đầu học, nhiều hàng chỉ cho biết tên phương pháp, điều kiện và kết quả cuối cùng.

Có thể dùng một phép thử rất đơn giản khi thiết kế lại hai trang.

> Nếu che cột công thức, sinh viên có thể nhìn phần còn lại để kể thuật toán chạy như thế nào và tự dựng lại công thức không?

Với hình ở `lec12-s06-03b`, sinh viên có thể tự đếm năm khối và hai khối.

Với băm mở rộng, bitmap, trộn danh sách, chèn cây và tìm khoảng ở `lec12-s06-01`, `lec12-s06-02`, sinh viên gần như chưa có căn cứ để làm việc tương tự.

Mỗi phương pháp nên có ba thành phần ngắn.

1. Một hình thể hiện thao tác quyết định.
2. Một câu giải thích vì sao thao tác ấy đúng.
3. Một nhãn cho biết đang đếm đại lượng gì.

Vì đây là phần tổng kết, chỉ cần minh họa một bước có tính quyết định của mỗi thuật toán cũng đã cải thiện đáng kể khả năng gợi nhớ. Có thể dùng các lượt hiện hình hoặc tái sử dụng hình từ các phần trước của bài giảng.

---

## 4. Góp ý cụ thể cho từng trang

### 4.1. `lec12-s06-00` — Mở đầu bằng một quyết định cần đưa ra

Câu hiện tại đã có bối cảnh tốt, nhưng cụm “chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn” còn trừu tượng.

Việc thỏa mãn giả thiết cho phép áp dụng mô hình chi phí. Sinh viên vẫn phải tính và so sánh chi phí để biết phương án nào thắng.

Đề nghị đổi nội dung chính thành câu hỏi sau.

> **Bảng đăng ký học có 400 khối. Đã có B+-Tree, vì sao đôi khi vẫn nên quét cả bảng?**

Bên dưới đặt hai hình cạnh nhau.

- Bên trái là lưới \(20\times20\) ô với một đường liên tục đi qua 400 khối.
- Bên phải là cây bốn mức, từ lá có các mũi tên dẫn tới bảy khối nằm rải rác.
- Cả hai hình cùng ghi yêu cầu lấy bảy bản ghi.
- Chưa hiện thời gian và phương án thắng.

Thay bốn cụm từ rời ở cuối trang bằng một chuỗi câu hỏi có hướng đi.

**Hỏi gì? → Khớp bao nhiêu bản ghi? → Đọc những khối nào? → Định vị mấy lần? → Mất bao lâu?**

Đến cuối mạch, dùng chính chuỗi câu hỏi ấy để giải bài Brooklyn.

### 4.2. `lec12-s06-01` — Gắn kết quả toán học với thao tác sinh ra nó

Trang có bảy hàng, nhiều ký hiệu và một số ô chứa những kết quả khác đơn vị.

Đặc biệt, hàng “B+-Tree: điểm; khoảng” đặt thời gian tìm điểm cạnh cận số nút khi tìm khoảng. Sinh viên dễ hiểu rằng hai công thức đã đo cùng một phạm vi công việc.

Nên chia bảng thành hai nhóm.

- **Tra cứu** gồm tìm nhị phân, tìm điểm, tìm khoảng, bitmap và trộn danh sách.
- **Cấu trúc và cập nhật** gồm chiều cao cây, chèn và số mục trỏ tới thùng băm.

Tách tìm điểm và tìm khoảng thành hai hàng. Ghi đơn vị ngay cạnh kết quả, chẳng hạn ms, nút chỉ mục, lần ghi, phép toán trên từ máy và lần so sánh.

Các hình sau có thể hiện lần lượt trước khi quay về bảng tổng hợp.

#### Tìm nhị phân

Vẽ 16 khối có khóa tăng dần. Ghi khoảng khóa của mỗi khối. Đánh dấu khối giữa, so sánh khóa cần tìm với phạm vi khóa của khối đó rồi làm mờ phần chắc chắn không chứa khóa.

Hiện lần lượt số khối tối đa còn phải xét.

\[
16\rightarrow8\rightarrow4\rightarrow2\rightarrow1.
\]

Sau đó đánh dấu lần kiểm tra khối cuối cùng.

Sinh viên nhìn thấy lý do của cơ số hai và số cộng một.

Câu giải thích tính đúng có thể rất ngắn.

> Vì các khối đã xếp theo khóa, mọi khóa ở phía bị loại đều nằm ngoài phạm vi cần tìm.

Cần ghi rõ mục tiêu của cận đang xét là tìm một vị trí khớp. Nếu phải lấy mọi bản ghi trùng khóa, có thể còn cần đọc thêm các khối.

#### Chiều cao và tìm điểm bằng B+-Tree

Dùng luôn ví dụ bậc sáu, 20 khóa của `lec12-s06-06`.

Vẽ cây ba mức, gốc có hai con, mỗi nút trong có ba lá. Sáu lá chứa lần lượt các khóa sau.

- Lá 1 chứa 1, 2, 3.
- Lá 2 chứa 4, 5, 6.
- Lá 3 chứa 7, 8, 9, 10.
- Lá 4 chứa 11, 12, 13.
- Lá 5 chứa 14, 15, 16.
- Lá 6 chứa 17, 18, 19, 20.

Ghi khóa phân cách 11 ở gốc, các khóa 4 và 7 ở nút trong bên trái, 14 và 17 ở nút trong bên phải.

Yêu cầu tìm khóa 8.

1. So với 11, đi sang trái.
2. So với 4 và 7, chọn nhánh cuối của nút trong bên trái.
3. Đến lá chứa các khóa từ 7 đến 10.
4. Theo con trỏ của khóa 8 tới bản ghi.

Tô đường đi qua ba mức. Bên cạnh hình ghi số con tối thiểu của nút trong khác gốc và số khóa tối thiểu của lá theo quy ước của bài.

Nên bổ sung một câu giải thích cho công thức chiều cao.

> Khi đi xuống thêm một mức, số nhánh tối thiểu tăng theo hệ số phân nhánh. Muốn biết cây có thể cao đến đâu, ta xét trường hợp các nút chứa ít khóa nhất theo quy định.

Sinh viên vừa thấy cách chọn nhánh, vừa thấy một cây ba mức thực sự có thể chứa 20 khóa. Điều đó giúp trả lời đầy đủ câu hỏi về số mức tối đa.

#### Tìm khoảng bằng B+-Tree

Dùng lại cây trên, yêu cầu tìm các khóa từ 6 đến 12.

Thể hiện ba thao tác bằng ba loại mũi tên.

1. Mũi tên dọc từ gốc đến lá chứa khóa 6.
2. Mũi tên ngang qua các lá liên tiếp tới khi gặp khóa lớn hơn 12.
3. Mũi tên từ các mục khớp ở lá tới khối chứa bản ghi.

Trong hình này, sinh viên đếm được bảy khóa khớp, ba lá được xét và năm nút chỉ mục được đọc khi đệm rỗng.

Cận trên theo công thức hiện tại cho:

\[
3+\left\lfloor\frac{7}{3}\right\rfloor+1=6
\quad\text{nút}.
\]

Đây là cơ hội tốt để phân biệt **số nút thực tế trong một ví dụ** với **cận trên áp dụng cho mọi trường hợp thỏa giả thiết**.

Ghi \(\lceil(n-1)/2\rceil\) cạnh lá để giải thích số mục tối thiểu của lá không phải gốc. Tô hai lá biên để sinh viên nhận ra chúng có thể chỉ chứa một phần kết quả của khoảng.

Cuối cùng, đếm riêng số khối dữ liệu cần lấy. Bước này sẽ nối trực tiếp với `lec12-s06-03`.

Đây cũng là chỗ cần nói rõ giả thiết của ví dụ ngưỡng ở `lec12-s06-03`. Nếu phải duyệt thêm lá, phần đọc chỉ mục có thể lớn hơn bốn khối.

#### Chèn vào B+-Tree

Dùng ba trạng thái của cùng một cây.

1. Tô đường đi từ gốc tới lá cần chèn.
2. Chèn vào lá đầy, tách thành hai lá và cập nhật khóa phân cách ở cha.
3. Minh họa trường hợp việc tách lan lên gốc và tạo gốc mới.

Gắn ba nhãn cạnh hình.

- Mỗi mức đọc một nút trên đường tìm.
- Khi tách có thể ghi hai nút tại một mức.
- Tạo gốc mới có thể cần ghi thêm một nút.

Sinh viên sẽ có căn cứ để kể lại nguồn gốc của cận \(2h_i+1\) trong mô hình ghi nút đang xét.

Có thể đặt cạnh hình một trường hợp chèn vào lá còn chỗ để sinh viên thấy đây là cận trường hợp xấu nhất.

#### Băm mở rộng

Cụm “chèn theo thuật toán” ở cột giả thiết hiện chưa giúp sinh viên nhớ lại thuật toán nào.

Vẽ bảng tám địa chỉ từ `000` đến `111`. Nếu dùng các bit đầu làm địa chỉ, cho bốn địa chỉ `000`, `001`, `010`, `011` cùng trỏ tới một thùng.

Ghi \(g=3\) cạnh bảng và \(g_j=1\) cạnh thùng. Tô đậm bit đầu đã cố định, làm nhạt hai bit còn tự do.

\[
2^{3-1}=4.
\]

Cho sinh viên đếm bốn mũi tên trước khi hiện công thức.

Tiếp theo, cho thùng đầy, tách thành hai thùng và phân lại các mũi tên theo bit tiếp theo. Khi độ sâu cục bộ bằng độ sâu toàn cục, minh họa thêm trạng thái nhân đôi bảng.

Sinh viên sẽ hiểu cả số con trỏ lẫn ý nghĩa của chữ “mở rộng”.

### 4.3. `lec12-s06-02` — So sánh cùng đơn vị và cùng phạm vi công việc

Cột “Bảo đảm” đang chứa nhiều loại thông tin.

- “Mọi tệp” là phạm vi áp dụng.
- “Cân bằng” là tính chất cấu trúc.
- “Tra 1 thùng” là lượng công việc.
- “Tăng nghiêm ngặt” là giả thiết đầu vào.

Đặc biệt, “tăng nghiêm ngặt” nằm ở cột giả thiết tại `lec12-s06-01` nhưng lại chuyển sang cột bảo đảm tại `lec12-s06-02`. Sinh viên có thể hiểu nhầm vai trò của điều kiện này.

Nên chuyển sang năm cột gồm **Phương pháp**, **Truy vấn phù hợp**, **Thao tác chính**, **Khối phải đọc**, **Giả thiết để có lợi**.

Tách số phép toán CPU của bitmap và số phép so sánh khi trộn danh sách thành một vùng riêng.

#### Làm rõ mỗi kết quả đã tính đến đâu

Đây là vấn đề quan trọng về tính chính xác của bảng so sánh.

- Tìm được khóa hay mã bản ghi.
- Đọc được khối chứa bản ghi.
- Lấy được toàn bộ bản ghi của kết quả truy vấn.

Ba mục tiêu có thể cần lượng I/O khác nhau.

Chẳng hạn, chi phí băm bằng một lần đọc khối cần nêu rõ thùng chứa trực tiếp dữ liệu hay chỉ chứa con trỏ. Nếu còn phải đọc dữ liệu, phép so sánh với công thức tìm điểm của B+-Tree cần tính thêm phần đó.

Tương tự, bitmap có thể kết thúc phép AND trên các từ máy rất nhanh nhưng vẫn cần đọc các khối bản ghi nếu truy vấn yêu cầu trả về dữ liệu đầy đủ.

Có thể đặt một câu nhắc ngắn phía trên bảng.

> Khi so sánh hai phương án, hãy kiểm tra chúng đã cùng trả về một loại kết quả chưa.

#### Hình bitmap đề xuất

Dùng tám bản ghi được đánh số từ 1 đến 8.

```text
Bản ghi       1 2 3 4 5 6 7 8
Điều kiện A   1 0 0 1 0 0 1 0
Điều kiện B   0 1 0 1 1 0 1 0
A AND B       0 0 0 1 0 0 1 0
```

Tô màu cột 4 và 7. Ghi chú rằng cùng một cột trong hai dãy luôn ứng với cùng một bản ghi.

Đặt dấu ngoặc quanh từng nhóm bốn bit, giả sử một từ máy trong hình xử lý được bốn bit. Tám vị trí cần hai nhóm.

Sau đó thêm vị trí thứ chín để sinh viên thấy vì sao cần làm tròn lên.

\[
\left\lceil\frac84\right\rceil=2,\qquad
\left\lceil\frac94\right\rceil=3.
\]

Từ đó giới thiệu công thức tổng quát.

\[
\left\lceil\frac{n_r}{w}\right\rceil.
\]

Ghi rõ \(n_r\) là số vị trí cần biểu diễn, \(w\) là số bit xử lý trong một từ máy và kết quả đếm số phép toán trên từ máy cho một phép kết hợp bitmap.

#### Hình trộn danh sách đề xuất

Nên dùng lại chính tập tám bản ghi vừa xuất hiện trong hình bitmap.

```text
Từ khóa A     1   4       7
Từ khóa B       2 4   5   7
Kết quả           4       7
```

Hai mũi tên chỉ hai phần tử đang được xét. Ghi rõ yêu cầu là tìm bản ghi chứa cả hai từ khóa.

- Nếu khác nhau, tiến ở danh sách có phần tử nhỏ hơn.
- Nếu bằng nhau, ghi nhận mã bản ghi và tiến cả hai.
- Dừng khi một danh sách kết thúc.

Cho sinh viên theo dõi lần lượt các cặp đang so sánh.

\[
(1,2)\rightarrow(4,2)\rightarrow(4,4)
\rightarrow(7,5)\rightarrow(7,7).
\]

Năm lần so sánh cho hai kết quả, trong khi cận trên trên trang là bảy lần so sánh.

Yêu cầu sinh viên giải thích vì sao có thể bỏ qua phần tử nhỏ hơn. Danh sách còn lại đã đi tới một giá trị lớn hơn và tiếp tục tăng, nên phần tử nhỏ hơn không thể xuất hiện ở phía sau danh sách đó.

Đây cũng là trực giác của cận \(|L_1|+|L_2|\), vì mỗi lần so sánh làm ít nhất một con trỏ tiến lên.

Đặt hai hình bitmap và danh sách cạnh nhau ở trạng thái cuối. Sinh viên thấy cả hai tìm được bản ghi 4 và 7, bằng hai cách biểu diễn và hai loại thao tác khác nhau.

### 4.4. `lec12-s06-03` — Tách bài toán ngưỡng khỏi sơ đồ lựa chọn

Trang này đang gánh hai nhiệm vụ lớn. Nửa trên giải bài toán định lượng, nửa dưới tổng quát hóa cách lựa chọn cấu trúc.

Hệ quả là sơ đồ lựa chọn chỉ chiếm khoảng một nửa chiều ngang trang, với chữ nhỏ hơn nhiều so với phần công thức. Khi chiếu trong lớp, các điều kiện dưới từng nhánh sẽ khó đọc từ cuối phòng.

Nên tách thành hai trạng thái trình chiếu độc lập.

#### Trạng thái thứ nhất — Khi nào quét nhanh hơn?

Đổi tiêu đề “Vấn đề trung tâm” thành câu hỏi cụ thể.

> **Phải đọc thêm bao nhiêu khối riêng lẻ thì quét nhanh hơn B+-Tree?**

Dùng hình các cách bố trí bảy bản ghi đã đề xuất ở mục 3.1.

Bổ sung đồ thị gồm các thành phần sau.

- Trục ngang là số khối dữ liệu cần đọc riêng, từ 0 đến 12.
- Trục đứng là thời gian đọc đĩa tính bằng ms.
- Đường ngang biểu diễn quét ở mức 44 ms.
- Đường xiên biểu diễn cây, bắt đầu tại 16,4 ms và tăng 4,1 ms sau mỗi khối.
- Đánh dấu hai điểm \((6;41)\) và \((7;45{,}1)\).
- Đánh dấu giao điểm xấp xỉ 6,73 bằng nét đứt.
- Tô rõ các điểm nguyên vì số khối là đại lượng rời rạc.

Trình tự hiện nội dung nên cho phép sinh viên dự đoán.

1. Hiện chi phí quét.
2. Hiện chi phí cố định của đường đi qua bốn mức cây.
3. Thêm từng khối dữ liệu và dịch điểm biểu diễn.
4. Dừng ở khối thứ sáu để sinh viên dự đoán.
5. Hiện khối thứ bảy.
6. Hiện bất phương trình và kết luận.

\[
(4+d)\cdot4{,}1\le44
\iff d\le6,\qquad d\in\mathbb Z_{\ge0}.
\]

Sau đó mới quay về trường hợp riêng \(d=m\).

Nên ghi rõ ngay cạnh công thức rằng ví dụ chưa tính việc duyệt thêm lá. Đây là điều kiện cần thiết để nối trang này với công thức tìm khoảng ở `lec12-s06-01`.

Một câu hỏi phụ rất đáng dùng là:

> Nếu phải đọc thêm một lá chỉ mục, sáu khối dữ liệu có còn đủ nhanh không?

Khi ấy thời gian trở thành

\[
(4+1+6)\cdot4{,}1=45{,}1\text{ ms}.
\]

Ngay cả với sáu khối dữ liệu, quét đã nhanh hơn. Câu hỏi này giúp sinh viên nhận ra mọi khối phải đọc đều tham gia vào quyết định.

#### Trạng thái thứ hai — Chọn cấu trúc tra cứu

Giữ bốn nhánh hiện có, phóng lớn sơ đồ và thêm một tầng chung.

- Một khóa → B+-Tree, băm, tìm nhị phân nếu tệp đã xếp.
- Một khoảng → B+-Tree, chú ý số lá và cách phân cụm dữ liệu.
- Nhiều điều kiện → Bitmap khi đặc điểm dữ liệu phù hợp.
- Từ khóa → Chỉ mục đảo và xử lý danh sách.

Mọi nhánh đều dẫn tới cùng một ô hỏi.

> Cần đọc bao nhiêu nút chỉ mục, bao nhiêu khối dữ liệu và định vị bao nhiêu lần?

Từ đó dẫn tới ô cuối.

> **Ước lượng thời gian và so với quét toàn bộ tệp.**

Sơ đồ này giúp sinh viên phân biệt hai bước của việc lựa chọn. Bước đầu tìm các phương pháp có thể thực hiện truy vấn. Bước sau chọn phương pháp có chi phí phù hợp nhất.

### 4.5. `lec12-s06-03b` — Giữ hình hiện có, nối lại bài toán bảy bản ghi

Đây là trang tốt nhất của mạch và cũng là trang cần sửa ít nhất.

Nên giữ ba thanh ngang, vạch một giây, phần vượt gạch chéo, khung bộ nhớ và đường đi qua năm ô.

Có bốn điều chỉnh nên thực hiện.

1. Ghi rõ mỗi truy vấn điểm lấy một bản ghi, ba mức trên đã có sẵn trong bộ nhớ ở phương án cuối và các lần đọc còn lại được tính riêng.
2. Đặt nhãn “Quét”, “Cây, đệm rỗng”, “Cây, giữ ba mức” ngay cạnh từng dòng công thức.
3. Đổi nhãn ô cuối của hình đường tìm thành “khối bản ghi” để thống nhất đơn vị đếm.
4. Cho sinh viên dự đoán phương án nào đạt ngân sách một giây trước khi hiện kết quả.

Cũng cần ghi rõ phương án cơ sở thực hiện 100 lượt quét toàn bộ tệp độc lập. Với một số loại truy vấn điểm, việc dừng sớm khi đã tìm được bản ghi có thể làm chi phí quét thực tế thấp hơn con số trên trang.

Bổ sung một dòng nhận xét định lượng.

> Giữ ba mức trên giúp tránh 300 lần đọc khối trong 100 truy vấn, tiết kiệm 1 230 ms.

#### Câu hỏi nối `lec12-s06-03` với `lec12-s06-03b`

Đây là bổ sung có giá trị sư phạm lớn nhất mà trang này còn thiếu.

> Nếu vẫn cần lấy bảy bản ghi nằm trên bảy khối riêng, nhưng ba mức trên đã ở trong bộ nhớ, em còn chọn quét không?

Theo cùng mô hình đơn giản của ví dụ, giả sử chỉ cần đọc một lá và bảy khối dữ liệu:

\[
(1+7)\cdot4{,}1=32{,}8\text{ ms}<44\text{ ms}.
\]

Sinh viên sẽ thấy quyết định đảo chiều ngay trên cùng một bài toán.

Có thể dùng lại đồ thị ở trang trước, bổ sung đường biểu diễn cây khi giữ ba mức trong bộ nhớ.

- Đường cũ bắt đầu tại 16,4 ms.
- Đường mới bắt đầu tại 4,1 ms.
- Hai đường có cùng độ dốc.
- Ngưỡng số khối dữ liệu đọc riêng tăng từ sáu lên chín.

Nên đặt câu hỏi đó trước khi chuyển sang 100 truy vấn điểm. Như vậy, việc thay đổi bộ đệm và việc thay đổi số truy vấn được quan sát riêng biệt, giúp sinh viên biết yếu tố nào tạo ra từng kết quả.

### 4.6. `lec12-s06-04` — Cho sinh viên tự thực hiện phép phủ định

Đề bài đã có đủ thông tin về quan hệ, khóa chính, chỉ mục và thứ tự từ điển.

Khoảng trống phía dưới trang rất thích hợp để thêm một hình.

Vẽ sáu ô theo thứ tự sau.

```text
Albany   Boston   Brooklyn   Brooklyn   Chicago   Denver
```

Hai ô Brooklyn đặt sát nhau và có đường viền chung.

Yêu cầu sinh viên làm ba việc.

1. Tô những ô thỏa điều kiện bên trong dấu phủ định.
2. Đảo phần được tô.
3. Đếm số đoạn liên tiếp còn lại.

Với câu (a), sinh viên sẽ thấy một đoạn gồm bốn ô cuối. Với câu (b), sinh viên thấy hai đoạn, mỗi đoạn gồm hai ô.

Hai bản ghi Brooklyn còn giúp nhấn mạnh một kiến thức quan trọng. `branch_name` là khóa chính, còn `branch_city` có thể lặp lại.

Có thể hỏi thêm sinh viên phải bắt đầu ở Brooklyn thứ nhất hay thứ hai trong câu (a). Câu hỏi này gợi lại thao tác tìm đầu khoảng trong B+-Tree.

### 4.7. `lec12-s06-05` — Giải thích lựa chọn bằng phân bố dữ liệu

Giữ kết quả biến đổi logic hiện tại. Đặt cạnh nó hai hình sử dụng lại dãy thành phố ở trang trước.

- Câu (a) tô từ Brooklyn trở đi, lấy cả mốc Brooklyn.
- Câu (b) tô hai phía và để trống toàn bộ nhóm Brooklyn.

Sau đó đưa hai hình biểu diễn cùng truy vấn (b) trên hai phân bố dữ liệu khác nhau.

#### Nên điều chỉnh ví dụ định lượng của nhận xét trước

Nhận xét trước gợi ý dùng tệp 100 khối, Brooklyn chiếm hai khối hoặc 90 khối. Ví dụ này tốt để quan sát số khối có thể bỏ qua, nhưng cần thận trọng nếu muốn rút ra phương án thắng bằng chính mô hình chi phí của bài.

Với 100 khối, quét chỉ mất 14 ms. Nếu cần hai lần định vị để đọc hai đoạn dữ liệu và thêm hai lần đọc riêng nút chỉ mục thì ngay cả khi chỉ lấy mười khối dữ liệu, tổng thời gian đã là 17,2 ms.

Vì vậy, tôi đề nghị dùng lại quy mô **400 khối** để vừa giữ sự nhất quán với đầu mạch, vừa tạo được hai quyết định đối lập có thể kiểm tra bằng số.

#### Hình đề xuất

Vẽ hai dải, mỗi dải biểu diễn 400 khối theo thứ tự thành phố. Có thể chia mỗi dải thành 40 ô lớn, mỗi ô đại diện cho mười khối.

**Trường hợp A.** Brooklyn chiếm 20 khối ở giữa, hai phía còn lại có tổng cộng 380 khối cần lấy.

**Trường hợp B.** Brooklyn chiếm 380 khối ở giữa, hai phía còn lại có tổng cộng 20 khối cần lấy.

Tô màu phần cần lấy, làm mờ phần Brooklyn.

Để minh họa chi phí, giả sử dữ liệu phân cụm, hai phần cần lấy là hai đoạn liên tiếp, có tổng cộng bốn lần đọc riêng nút chỉ mục để xác định các biên cần thiết, và không tính thêm lượt đọc lá ngoài giả thiết này.

- Trường hợp A cần \(4\cdot4{,}1+2\cdot4+380\cdot0{,}1=62{,}4\) ms. Quét 44 ms có lợi.
- Trường hợp B cần \(4\cdot4{,}1+2\cdot4+20\cdot0{,}1=26{,}4\) ms. Tìm hai khoảng có lợi.

Các con số này là ví dụ minh họa đề xuất. Số nút chỉ mục thực tế cần được xác định theo phương án thực hiện cụ thể.

Câu cuối trang hiện viết:

> (b) quét hợp lý, trừ khi chỉ mục phân cụm và Brooklyn chiếm nhiều khối.

Cách diễn đạt này dễ khiến sinh viên hiểu rằng đây là ngoại lệ duy nhất. Nếu số bản ghi còn lại cực ít, chỉ mục không phân cụm cũng có thể có lợi.

Đề nghị sửa thành:

> Với câu (b), hãy ước lượng số khối chứa các thành phố khác Brooklyn. Nếu cần đọc gần hết tệp, quét thường có lợi. Nếu phần cần lấy nằm trong ít khối, hãy tính chi phí tìm hai khoảng và so với quét.

Tương tự, ở câu (a), “phân cụm hay \(m\) nhỏ” nên được trình bày như dấu hiệu để cân nhắc chỉ mục. Một truy vấn khoảng lấy gần hết bảng vẫn có thể phù hợp với quét dù dữ liệu phân cụm.

Như vậy, bài tập kiểm tra đúng năng lực lựa chọn phương án đã đặt ra ở `lec12-s06-00`.

### 4.8. `lec12-s06-06` — Biến câu hỏi thành hoạt động tự kiểm tra được

Ba câu hỏi hiện tại được lựa chọn khá tốt. Chúng bao quát tìm kiếm, cấu trúc cây và tính đúng của phép toán bitmap.

Tuy nhiên, sinh viên tự học chưa có cách kiểm tra lời giải ngay trong mạch.

Nên cho mỗi câu một lượt hiện gợi ý và một lượt hiện đáp án.

#### Câu 1. Vì sao tối đa chín khối?

Hiện dãy số khối tối đa còn phải xét.

\[
400\rightarrow200\rightarrow100\rightarrow50
\rightarrow25\rightarrow12\rightarrow6\rightarrow3\rightarrow1.
\]

Sau tám lần thu hẹp, em còn một khối cần kiểm tra. Tổng cộng tối đa chín lần đọc.

\[
\lfloor\log_2 400\rfloor+1=9.
\]

Ghi thêm giả thiết tìm một vị trí khớp trên tệp đã xếp theo khóa.

#### Câu 2. Vì sao tối đa ba mức?

\[
h_i\le\lceil\log_3 20\rceil=3.
\]

Hiện lại cây ba mức có 20 khóa đã đề xuất ở `lec12-s06-01`.

Đánh dấu ba mức bằng ba dải ngang, giúp sinh viên phân biệt số mức với số cạnh trên đường đi.

Việc vừa có cận trên vừa có ví dụ đạt cận giúp sinh viên hiểu đầy đủ chữ “tối đa”.

#### Câu 3. Vì sao NOT phải AND với \(E\)?

Giải thích \(E\) là bitmap đánh dấu những vị trí bản ghi còn tồn tại trong mô hình đang xét.

Dùng lại dãy tám vị trí ở `lec12-s06-02`, trong đó vị trí 3 và 6 đã bị xóa.

```text
Vị trí           1 2 3 4 5 6 7 8
E                1 1 0 1 1 0 1 1
A                1 0 0 1 0 0 1 0
NOT A            0 1 1 0 1 1 0 1
E AND (NOT A)    0 1 0 0 1 0 0 1
```

Tô đỏ hai bit tại vị trí 3 và 6 sau NOT. Khi AND với \(E\), hai bit đó biến mất.

Sinh viên sẽ hiểu phép AND ngăn các vị trí đã xóa trở thành kết quả hợp lệ sau khi đảo bit.

Hình này cũng tạo một liên hệ tốt với bài Brooklyn vừa giải. Cả hai bài đều đòi hỏi xác định đúng tập đối tượng mà phép phủ định được thực hiện trên đó.

#### Câu 4 nên bổ sung — Kiểm tra ý đồ trung tâm của mạch

> Ba truy vấn cùng trả về bảy bản ghi. Truy vấn A cần đọc hai khối rời nhau, B cần bảy khối rời nhau, C cần bảy khối liên tiếp. Với cây bốn mức, đệm rỗng và chỉ cần một lá, em chọn cách nào trong từng trường hợp? Nếu giữ ba mức trên trong bộ nhớ, lựa chọn thay đổi thế nào?

Đáp án có thể hiện bằng sáu thanh ngang chung một vạch 44 ms.

- Hai khối rời nhau, đệm rỗng — 24,6 ms.
- Bảy khối rời nhau, đệm rỗng — 45,1 ms.
- Bảy khối liên tiếp, đệm rỗng — 21,1 ms.
- Hai khối rời nhau, giữ ba mức — 12,3 ms.
- Bảy khối rời nhau, giữ ba mức — 32,8 ms.
- Bảy khối liên tiếp, giữ ba mức — 8,8 ms.

Chỉ trường hợp thứ hai có chi phí cây vượt 44 ms trong mô hình này.

Đây là câu hỏi phù hợp nhất để kết thúc phần kiến thức của Bài 12. Nó buộc sinh viên sử dụng đồng thời số bản ghi, số khối, cách đọc và trạng thái bộ đệm.

### 4.9. `lec12-s06-07` — Giúp sinh viên biết nên ôn từ đâu

Cách phân nhóm bài tập hiện tại hợp lý. Danh sách cũng cho biết bài nào đã được làm trên lớp.

Có thể thêm một cột ngắn ghi năng lực cần đạt.

- **Mô hình I/O** — Tính được chi phí đọc liên tiếp và đọc riêng.
- **B+-Tree** — Vẽ được đường tìm, chuỗi lá và các nút thay đổi khi chèn.
- **Băm mở rộng** — Giải thích được số địa chỉ cùng trỏ tới một thùng.
- **Bitmap và chỉ mục đảo** — Thực hiện được phép toán trên bit và trộn hai danh sách.
- **Chọn cấu trúc** — So sánh được chi phí và nêu rõ giả thiết.

Nên phân biệt trực quan các bài đã làm trên lớp với các bài cần tự làm bằng một ký hiệu thống nhất.

Có thể tận dụng ngay kết quả tự kiểm tra ở `lec12-s06-06` để hướng sinh viên tới nhóm bài cần ôn. Ví dụ, nếu chưa giải thích được vì sao NOT cần \(E\), sinh viên biết mình nên quay lại nhóm bitmap.

### 4.10. `lec12-s06-08` — Kết thúc bằng một câu hỏi nối sang bài sau

Danh mục hiện đã ghi rõ tác giả, ấn bản và phạm vi đọc. Tuy nhiên, dãy số mục khá dài, khó sử dụng khi sinh viên muốn ôn một khái niệm cụ thể.

Nên nhóm các mục đọc theo chủ đề, chẳng hạn lưu trữ và chi phí I/O, chỉ mục có thứ tự, băm, xử lý truy vấn và cấu trúc cây. Có thể giữ trích dẫn đầy đủ trong ghi chú bài giảng.

Nên tận dụng khoảng trống phía dưới để kết lại bằng một nguyên tắc ngắn.

> **Muốn chọn cách truy cập dữ liệu, hãy đếm những khối thực sự phải đọc và những lần thực sự phải định vị.**

Dòng giới thiệu Bài 13 nên phát triển thành câu hỏi chuyển tiếp.

> Hôm nay, ta tìm cách giảm số khối phải đọc để lấy dữ liệu. Khi dữ liệu lớn đến mức không thể đưa hết vào bộ nhớ, ta sẽ sắp xếp và kết nối chúng như thế nào để vẫn tiết kiệm I/O?

Câu này giúp sinh viên nhận ra bài tiếp theo tiếp tục giải quyết vấn đề chi phí đã gặp trong Bài 12.

---

## 5. Đề xuất tổ chức lại mạch với ít thay đổi nhất

### 5.1. Đổi thứ tự để sinh viên có lý do đọc bảng công thức

Trình tự hiện tại là:

**Bối cảnh → Bảng công thức → Bảng so sánh → Ví dụ tính toán → Bộ đệm → Bài tập.**

Khó khăn là sinh viên phải đọc qua hai bảng chứa nhiều ký hiệu trước khi gặp ví dụ cho thấy các kết quả ấy có ích thế nào.

Đề nghị tổ chức lại nội dung theo trình tự dưới đây. Có thể giữ 10 trang hiện có nếu sử dụng các trạng thái trình chiếu thay thế nhau.

1. **Đặt vấn đề — `lec12-s06-00`.** Đã có chỉ mục, vì sao vẫn có lúc nên quét cả 400 khối?
2. **Hiểu chi phí đọc đĩa — phần đầu `lec12-s06-03`.** Định vị, truyền khối, đọc liên tiếp và đọc riêng.
3. **Đếm khối và tìm ngưỡng — `lec12-s06-03`.** So sánh ba cách bố trí bảy bản ghi, sau đó hiện đồ thị ngưỡng.
4. **Thay đổi giả thiết bộ nhớ — `lec12-s06-03b`.** Quay lại ví dụ bảy bản ghi rồi xét ngân sách một giây cho 100 truy vấn điểm.
5. **Nhớ lại thao tác của từng phương pháp — `lec12-s06-02`.** Cho hiện lần lượt các hình gợi nhớ rồi tổng hợp bằng bảng.
6. **Khái quát cách chọn và kết quả cần nhớ — `lec12-s06-03`, `lec12-s06-01`.** Trình bày sơ đồ lựa chọn và bảng công thức ở các trạng thái riêng.
7. **Vận dụng — `lec12-s06-04`.** Tự tô các khoảng thỏa điều kiện phủ định.
8. **Giải thích lựa chọn — `lec12-s06-05`.** So sánh hai phân bố Brooklyn.
9. **Tự kiểm tra — `lec12-s06-06`.** Trả lời, xem gợi ý, đối chiếu đáp án và giải tình huống thay đổi giả thiết.
10. **Tiếp tục tự học — `lec12-s06-07`, `lec12-s06-08`.** Định hướng luyện tập và nối sang bài tiếp theo.

Nếu có thể tăng số trang, nên dành riêng một trang cho mô hình I/O và một trang cho các hình gợi nhớ thuật toán. Việc này có giá trị hơn thu nhỏ thêm chữ trong hai bảng hiện tại.

### 5.2. Mức độ ưu tiên cho vòng chỉnh sửa tiếp theo

Nếu thời gian chỉnh sửa hạn chế, tôi đề nghị thực hiện bốn việc theo thứ tự sau.

**Ưu tiên 1 — `lec12-s06-03`.**

Thêm hình cùng bảy bản ghi nằm trong hai khối rời nhau, bảy khối rời nhau và bảy khối liên tiếp. Cho sinh viên đếm và đối chiếu ba kết quả 24,6 ms, 45,1 ms và 21,1 ms.

Đây là thay đổi quan trọng nhất để tránh học thuộc sai ngưỡng bảy bản ghi.

**Ưu tiên 2 — `lec12-s06-00`, `lec12-s06-03`, `lec12-s06-03b`.**

Biến bối cảnh 400 khối thành câu hỏi, giải thích 4,1 ms và 44 ms trước khi sử dụng, rồi cho sinh viên tính lại cùng ví dụ khi có bộ đệm.

Ba trang này sẽ tạo thành một câu chuyện hoàn chỉnh, trong đó mỗi lần chỉ thay đổi một giả thiết.

**Ưu tiên 3 — `lec12-s06-01`, `lec12-s06-02`.**

Bổ sung hình thao tác cho các thuật toán và tách đơn vị CPU với I/O. Dùng lại cùng một cây cho tìm điểm, tìm khoảng, chiều cao và chèn. Dùng cùng một tập bản ghi cho bitmap và danh sách đảo.

**Ưu tiên 4 — `lec12-s06-05`, `lec12-s06-06`.**

Cho sinh viên tự dự đoán, xem phản ví dụ và tự kiểm tra lời giải. Bổ sung câu hỏi yêu cầu lựa chọn phương án khi thay đổi phân bố dữ liệu.

### 5.3. Cách kiểm tra bản sửa đã thực sự đạt mục tiêu

Sau khi sửa, có thể thử với một sinh viên chưa học phần này bằng cách che toàn bộ công thức và yêu cầu em ấy thực hiện năm việc.

1. Nhìn hình ở `lec12-s06-03` và giải thích vì sao đọc bảy khối liên tiếp có thể nhanh hơn đọc hai khối rời nhau.
2. Nhìn cây ở `lec12-s06-01` và chỉ ra đường tìm một khóa, sau đó mở rộng sang tìm một khoảng.
3. Nhìn hình ở `lec12-s06-02` và tự thực hiện một bước tách thùng, một phép AND bitmap và một bước trộn danh sách.
4. Nhìn hai phân bố dữ liệu ở `lec12-s06-05` và giải thích vì sao cùng một điều kiện phủ định lại có thể dẫn tới hai phương án khác nhau.
5. Nhìn hình bộ đệm ở `lec12-s06-03b` và tự dựng lại số khối cần đọc trước khi tính thời gian.

Nếu sinh viên làm được năm việc đó, các công thức sẽ trở thành cách diễn đạt ngắn gọn những thao tác em đã hiểu. Khi ấy, hai bảng tổng kết mới phát huy đầy đủ giá trị.

---

## 6. Đánh giá và chấm điểm sau chỉnh sửa

Điểm mạnh nhất của bản hiện tại vẫn là khả năng minh họa lợi ích của bộ nhớ đệm tại `lec12-s06-03b`. Sinh viên có thể nhìn hình, đếm khối, dựng lại phép tính và giải thích kết quả. Đây là mẫu trình bày nên nhân rộng.

Điểm yếu lớn nhất vẫn là khoảng cách giữa việc đọc được công thức và việc kể lại được thuật toán. Khoảng cách này xuất hiện rõ ở `lec12-s06-01`, `lec12-s06-02` và cả trong cách nối công thức tìm khoảng với ví dụ tại `lec12-s06-03`.

Về từng tiêu chí:

- **Ý đồ của mạch.** Bài toán trung tâm rõ, có ví dụ và vận dụng. Sinh viên vẫn thiếu bước chuyển từ số bản ghi sang chi phí truy cập thực tế.
- **Hiểu trực quan thuật toán.** Đường tìm và bộ đệm được minh họa tốt. Phần lớn các thuật toán khác chưa có hình hoặc thao tác đủ để tự kể lại.
- **Mạch dẫn dắt.** Trình tự tổng kết, ví dụ và bài tập hợp lý ở mức khái quát. Hai bảng lớn xuất hiện quá sớm, còn ví dụ bộ đệm thay đổi đồng thời nhiều yếu tố.
- **Trực quan hóa.** Biểu đồ thời gian và sơ đồ lựa chọn có giá trị. Các trang còn lại chủ yếu dựa vào chữ, bảng và công thức.
- **Liên kết ví dụ–toán.** Ví dụ 400 khối và 100 truy vấn điểm có kết quả định lượng tốt. Nhiều thành phần của công thức cây, băm, bitmap và trộn danh sách chưa được giải thích bằng hình.
- **Cân bằng trực giác–chứng minh.** Có cận, giả thiết và bất phương trình. Trực giác dẫn tới những cận ấy còn thiếu, đặc biệt ở `lec12-s06-01`.
- **Từ lý thuyết đến thuật toán.** Bài Brooklyn là hướng vận dụng tốt. Sinh viên vẫn thiếu quy trình biến điều kiện truy vấn thành thao tác truy cập và ước lượng chi phí cụ thể.

So với `nhan-xet-truoc.md`, tôi giữ nguyên điểm số. Các ưu điểm hiện có đã được ghi nhận ở vòng trước, trong khi chưa xác nhận được cải thiện đủ lớn trên mặt trang để thay đổi đánh giá.

**Phép thử quan trọng nhất cho vòng tiếp theo là sinh viên có thể tự giải thích vì sao cùng bảy bản ghi, cùng một chỉ mục, có lúc nên chọn cây, có lúc nên quét, rồi lựa chọn lại khi cách bố trí dữ liệu hoặc trạng thái bộ đệm thay đổi.**

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,8 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

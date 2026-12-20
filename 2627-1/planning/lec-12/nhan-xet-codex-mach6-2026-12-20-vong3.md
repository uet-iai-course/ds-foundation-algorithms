# Nhận xét của Codex: mạch 6 "Tổng kết", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `16fcc8b`; 10 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach6-2026-12-20-vong2.md`.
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

Báo cáo dựa trên 10 ảnh chụp hiện tại, công thức trong `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được trang web trực tiếp nên lấy bản ảnh đính kèm làm căn cứ đánh giá. `mach.md` không có dấu `⟨bấm k⟩`, vì vậy các trình tự bấm dưới đây là đề xuất cho lần chỉnh sửa tiếp theo.

## 1. Kể lại như sinh viên

Trong mục này, em chỉ sử dụng những gì xuất hiện trên mặt 10 trang chiếu. Có những công thức em phải đọc đến trang sau rồi quay lại mới hiểu được một phần.

### 1.1. Ý đồ của phần này

Em cần quyết định khi nào nên dùng chỉ mục và khi nào nên quét toàn bộ 400 khối của bảng đăng ký học, vì dùng chỉ mục vẫn có thể mất nhiều thời gian đọc đĩa hơn quét. Để quyết định, em phải xem loại truy vấn, số bản ghi khớp, số khối cần đọc và các giả thiết về cách lưu dữ liệu. Phần này đi từ những kết quả đã học, qua ví dụ so sánh chi phí và ảnh hưởng của bộ nhớ đệm, đến bài tập lựa chọn cách thực hiện truy vấn có phủ định.

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ tệp — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`

**Ý tưởng.** Đọc toàn bộ tệp để tìm những bản ghi thỏa điều kiện.

Em định vị đến đầu tệp, lần lượt đọc các khối, kiểm tra điều kiện và giữ những bản ghi phù hợp. Nếu các khối nằm liền nhau, em chỉ cần định vị một lần rồi truyền lần lượt các khối.

Cách này dùng được với mọi điều kiện vì em xem xét toàn bộ dữ liệu. Đây là phương án cơ sở để so sánh với các phương pháp tiếp theo.

Nhìn biểu đồ ở `lec12-s06-03b`, em hiểu rằng đọc nhiều khối liên tiếp có thể nhanh hơn đọc ít khối nhưng phải định vị nhiều lần.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

**Ý tưởng.** Tận dụng thứ tự khóa của tệp để tìm một giá trị mà chỉ cần đọc một số ít khối.

Em biết tệp phải được xếp theo khóa và với 400 khối thì tối đa chỉ cần đọc chín khối. So với quét, số khối cần đọc giảm rất nhiều.

Tuy nhiên, chọn khối nào đầu tiên, so sánh với khóa nào, loại bỏ những khối nào, tiếp tục tìm ở đâu và dừng khi nào thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

Em biết kết quả nhưng chưa giải thích được vì sao có thể bỏ qua nhiều khối mà vẫn tìm đúng.

#### B+-Tree tìm điểm — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

**Ý tưởng.** Dùng một cây cân bằng để dẫn đường tới bản ghi cần tìm.

Nhìn hình bên phải `lec12-s06-03b`, em có thể kể lại đường đi.

1. Bắt đầu ở gốc.
2. Đi qua hai mức nút trong.
3. Đến lá.
4. Từ lá đi đến khối chứa bản ghi.

Nếu ba mức trên đã nằm trong bộ nhớ, em vẫn đi qua chúng nhưng chỉ phải đọc lá và khối bản ghi từ đĩa.

So với tìm nhị phân trên tệp đã xếp, ở đây em có một cấu trúc cây riêng để dẫn đường. Tuy nhiên, cách so sánh khóa tại từng nút để chọn đúng nhánh, cũng như cách phát hiện khóa không tồn tại, **không rút ra được từ trang chiếu** (`lec12-s06-03b`).

#### B+-Tree tìm khoảng — `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`

**Ý tưởng.** Dùng cây để tìm các bản ghi có khóa thuộc một khoảng giá trị.

Em xác định khoảng cần lấy, chẳng hạn từ Brooklyn trở đi, rồi cân nhắc tìm khoảng bằng cây hoặc quét. Nếu dữ liệu phân cụm hay số bản ghi khớp nhỏ, trang chiếu gợi ý dùng chỉ mục.

Khác tìm điểm, em cần lấy nhiều giá trị khóa. Nhưng cách tìm vị trí bắt đầu, chuyển sang lá tiếp theo, lấy các bản ghi và nhận ra đã đi hết khoảng thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`).

Em cũng chưa thấy dữ liệu phân cụm giúp giảm công việc ở bước nào.

#### Chèn vào B+-Tree — `lec12-s06-01`

**Ý tưởng.** Thêm một khóa vào cây và tính số nút cần đọc, ghi khi thực hiện việc đó.

Em biết đây là thao tác cập nhật cây, khác với tìm kiếm trên cây có sẵn. Em thấy số nút đọc phụ thuộc vào chiều cao cây và số nút ghi có thể nhiều hơn.

Cách tìm vị trí chèn, xử lý nút đầy, cập nhật nút cha và duy trì cây cân bằng đều **không rút ra được từ trang chiếu** (`lec12-s06-01`).

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Dùng bảng để xác định thùng cần tra khi biết một khóa.

Em tra bảng trong bộ nhớ, theo mục tương ứng đến một thùng rồi đọc thùng đó. Khi không có tràn, em chỉ cần tra một thùng.

So với B+-Tree, băm có lợi thế là chỉ cần tra một thùng trong ví dụ này. Sơ đồ chỉ gợi ý băm cho truy vấn một khóa.

Cách biến khóa thành địa chỉ bảng, vì sao nhiều địa chỉ cùng trỏ tới một thùng, cách chèn và cách mở rộng khi thùng đầy thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`).

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`

**Ý tưởng.** Dùng các bit để xử lý nhiều điều kiện trên những thuộc tính có ít giá trị.

Em biết cần đánh số liên tiếp và thực hiện phép toán trên các bit. Khi phủ định bitmap, em còn phải AND với một đại lượng gọi là \(E\).

Khác băm, bitmap được gợi ý khi cần kết hợp nhiều điều kiện.

Mỗi bit đại diện cho cái gì, khi nào đặt bit bằng một, cách kết hợp các điều kiện, cách lấy bản ghi từ kết quả và ý nghĩa của \(E\) đều **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Dùng các danh sách tăng để trả lời truy vấn từ khóa.

Em biết cần đọc hai danh sách và so sánh các phần tử. So với bitmap, dữ liệu để xử lý ở đây là các danh sách có thứ tự.

Từ khóa dẫn tới danh sách nào, phần tử trong danh sách đại diện cho gì, đang tìm giao hay hợp, cách di chuyển trong hai danh sách và lúc nào ghi nhận kết quả thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`).

#### Lựa chọn phương pháp tra cứu — `lec12-s06-00`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Xác định các phương pháp phù hợp với truy vấn rồi so sánh chi phí của chúng với quét.

Em đọc sơ đồ từ trên xuống.

1. Nếu tìm một khóa, em cân nhắc B+-Tree hoặc băm.
2. Nếu tìm một khoảng, em cân nhắc B+-Tree.
3. Nếu có nhiều điều kiện trên thuộc tính ít giá trị, em cân nhắc bitmap.
4. Nếu tìm bằng từ khóa, em cân nhắc chỉ mục đảo.
5. Với mọi trường hợp, em so sánh với quét.

Trong ví dụ cây bốn mức, đệm rỗng và mỗi bản ghi khớp phải đọc riêng, em chọn cây khi có sáu bản ghi khớp và chọn quét khi có bảy bản ghi khớp.

Em hiểu rằng cùng một cấu trúc có thể có lợi hoặc bất lợi tùy số lượng kết quả. Nhưng nếu vẫn có bảy bản ghi mà chúng nằm gần nhau, em phải tính lại như thế nào thì **không rút ra được từ trang chiếu** (`lec12-s06-00`, `lec12-s06-03`).

Em cũng chưa hiểu vì sao tìm nhị phân có trong bảng so sánh nhưng vắng mặt trong sơ đồ chọn phương pháp.

#### Sử dụng bộ nhớ đệm — `lec12-s06-03b`

**Ý tưởng.** Giữ những mức trên của cây trong bộ nhớ để giảm số lần đọc đĩa.

Em giữ gốc và hai mức nút trong ở bộ nhớ. Mỗi lần tìm, em đi qua ba mức này, đọc một lá từ đĩa rồi đọc khối chứa bản ghi. Em lặp lại việc đó cho 100 truy vấn điểm.

Số khối đọc từ đĩa cho mỗi truy vấn giảm từ năm xuống hai. Vì vậy tổng thời gian đọc đĩa giảm xuống dưới một giây.

Đây là phương pháp em kể lại được rõ nhất. Hình vẽ cho em thấy cùng một đường tìm kiếm nhưng số khối thực sự đọc từ đĩa đã thay đổi.

#### Phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

**Ý tưởng.** Biến điều kiện phủ định thành một hoặc hai khoảng giá trị để có thể dùng B+-Tree.

- Với câu (a), em bỏ các thành phố đứng trước Brooklyn theo thứ tự từ điển. Em giữ Brooklyn và các thành phố đứng sau.
- Với câu (b), em loại bỏ các bản ghi có thành phố là Brooklyn. Em giữ hai phía còn lại.
- Sau đó em lựa chọn giữa quét và tìm những khoảng vừa xác định.

Cách này giải được vấn đề vì tên thành phố có thứ tự từ điển. Khác các ví dụ trước, em phải biến đổi điều kiện rồi mới lựa chọn cách truy cập dữ liệu.

Em biết câu (b) thường được khuyên dùng quét. Vì sao số khối chứa Brooklyn và cách phân bố các bản ghi có thể đảo ngược lựa chọn thì **không rút ra được từ trang chiếu** (`lec12-s06-05`).

### 1.3. Kể lại các công thức chính

#### a. Thời gian quét — `lec12-s06-02`, `lec12-s06-03b`

\[
T_{\text{quét}}=t_S+b_rt_T
\]

Nhờ đối chiếu với chú giải màu ở `lec12-s06-03b`, em hiểu được các thành phần.

- \(t_S\) là thời gian định vị, trong ví dụ bằng 4 ms.
- \(b_r\) là số khối của tệp, trong ví dụ bằng 400.
- \(t_T\) là thời gian truyền một khối, trong ví dụ bằng 0,1 ms.

Em định vị một lần rồi truyền 400 khối liên tiếp, tổng cộng 44 ms. Em dùng kết quả này làm mốc so sánh.

Đến `lec12-s06-03b` em mới giải thích được đầy đủ con số 44 đã xuất hiện ở trang trước.

#### b. Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\lfloor\log_2 b_r\rfloor+1
\]

Em lấy số khối của tệp, tính lôgarit cơ số hai, làm tròn xuống rồi cộng một để được số khối tối đa phải đọc. Với 400 khối, kết quả bằng chín.

\[
T\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)
\]

Em nhân số khối tối đa với thời gian định vị và truyền một khối để ước lượng cận trên của thời gian tìm kiếm.

Vì sao dùng cơ số hai, làm tròn xuống và cộng một thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

#### c. Chiều cao B+-Tree — `lec12-s06-01`, `lec12-s06-06`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil,
\qquad n\ge4,\quad N\ge2.
\]

Từ câu hỏi tự kiểm tra, em suy đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là số mức.

Với bậc sáu và 20 khóa, em lấy cơ số ba, tính lôgarit của 20 rồi làm tròn lên, được cận ba mức. Em dùng số mức để ước lượng công việc tìm kiếm.

Ý nghĩa của việc lấy nửa bậc cây, hai phép làm tròn, điều kiện áp dụng và việc có thực sự dựng được cây ba mức với 20 khóa hay không thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-06`).

#### d. Tìm điểm bằng B+-Tree — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

\[
T=(h_i+1)(t_S+t_T)
\]

Em đọc một nút ở mỗi mức cây. Sau khi đến lá, em còn đọc thêm một khối chứa bản ghi. Nếu đệm rỗng và mỗi nút chiếm một khối, em nhân tổng số khối đó với thời gian đọc riêng một khối.

Hình cây bốn mức và năm khối giúp em giải thích được số cộng một. Đây là công thức có liên hệ với hình vẽ rõ nhất trong mạch.

#### e. Tìm khoảng bằng B+-Tree — `lec12-s06-01`

\[
\le h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\quad\text{nút}.
\]

Em nhận ra \(h_i\) liên quan đến đường đi trong cây, \(m\) liên quan đến số kết quả khớp và toàn bộ biểu thức cho một cận về số nút.

Mẫu số đo gì, vì sao phải chia và làm tròn, số cộng một dành cho phần nào, có tính các khối chứa bản ghi hay chưa thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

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
2^{g-g_j}
\]

Em biết kết quả là số mục trong bảng cùng trỏ đến thùng \(j\). Ý nghĩa của \(g\), \(g_j\), tại sao lấy hiệu và tại sao dùng lũy thừa của hai thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

\[
T=t_S+t_T
\]

Nếu bảng nằm trong bộ nhớ và không có tràn, em chỉ phải định vị và truyền một thùng theo mô hình của bảng so sánh. Em dùng thời gian này để so với các phương pháp tìm điểm khác.

#### h. Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

\[
\left\lceil\frac{n_r}{w}\right\rceil
\]

Em biết đây là số phép toán cần thực hiện. Em chưa biết \(n_r\) đếm gì, \(w\) đo gì, vì sao chia rồi làm tròn lên và làm sao so sánh kết quả này với thời gian đọc đĩa.

Những điều đó **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`).

Tương tự, ý nghĩa của phép AND với \(E\) sau khi thực hiện NOT cũng **không rút ra được từ trang chiếu** (`lec12-s06-06`).

#### i. Trộn danh sách — `lec12-s06-01`, `lec12-s06-02`

\[
\le |L_1|+|L_2|\text{ lần so}.
\]

Em hiểu số lần so sánh bị chặn trên bởi tổng số phần tử của hai danh sách. Vì sao mỗi lần so sánh giúp tiến gần đến lúc kết thúc thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

\[
T=2t_S+(b_1+b_2)t_T
\]

Em suy đoán cần định vị hai lần để bắt đầu đọc hai danh sách, sau đó truyền các khối của chúng. \(b_1,b_2\) có lẽ là số khối của từng danh sách.

Định nghĩa trực tiếp của hai đại lượng này và điều kiện để chỉ cần hai lần định vị **không rút ra được từ trang chiếu** (`lec12-s06-02`).

#### j. Ngưỡng chuyển từ chỉ mục sang quét — `lec12-s06-03`, `lec12-s06-03b`

\[
\begin{aligned}
m=6&\colon (4+6)\cdot4{,}1=41<44\\
m=7&\colon (4+7)\cdot4{,}1=45{,}1>44\\
&(4+m)\cdot4{,}1\le44\iff m\le6.
\end{aligned}
\]

Em hiểu bốn là số mức cây, \(m\) là số bản ghi khớp, 4,1 ms là thời gian đọc riêng một khối và 44 ms là thời gian quét toàn bộ tệp.

Với giả thiết mỗi bản ghi khớp phải đọc riêng, em chọn cây khi khớp tối đa sáu bản ghi. Từ bảy bản ghi, em chọn quét.

Em giải thích được quyết định trong ví dụ. Cách tính khi nhiều bản ghi nằm chung một khối hoặc khi phải đọc thêm các lá của cây thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-03`).

#### k. Mục tiêu 100 truy vấn mỗi giây — `lec12-s06-03b`

\[
\begin{aligned}
100(4+400\cdot0{,}1)&=4\,400\\
100\cdot5(4+0{,}1)&=2\,050\\
100\cdot2(4+0{,}1)&=820<1\,000\text{ ms}.
\end{aligned}
\]

Em cần xử lý 100 truy vấn điểm trong một giây.

- Quét cần định vị một lần và truyền 400 khối cho mỗi truy vấn.
- Cây với đệm rỗng cần đọc năm khối cho mỗi truy vấn.
- Cây giữ ba mức trên trong bộ nhớ cần đọc hai khối cho mỗi truy vấn.

Em nhân thời gian của một truy vấn với 100 rồi đối chiếu với vạch một giây. Chỉ phương án thứ ba nằm dưới vạch.

Em hiểu kết quả về thời gian đọc đĩa. Liệu hệ thống đã tính cả thời gian xử lý truy vấn và những công việc khác để bảo đảm thực sự phục vụ được 100 truy vấn mỗi giây hay chưa thì **không rút ra được từ trang chiếu** (`lec12-s06-03b`).

#### l. Biến đổi điều kiện phủ định — `lec12-s06-04`, `lec12-s06-05`

Gọi \(x\) là tên thành phố và \(B\) là Brooklyn.

\[
\neg(x<B)\iff x\ge B
\]

Em giữ Brooklyn và mọi thành phố đứng sau nó.

\[
\neg(x=B)\iff x<B\lor x>B
\]

Em giữ các thành phố đứng trước hoặc đứng sau Brooklyn, loại bỏ chính Brooklyn.

Em dùng kết quả biến đổi để xác định cần tìm một khoảng hay hai khoảng. Đây là phần em có thể giải thích khá đầy đủ bằng lời.

---

## 2. Đối chiếu với nhận xét lần trước

**Bản hiện tại đã cải thiện cách đặt vấn đề và thứ tự trình bày phép tính ngưỡng. Tuy nhiên, những đề xuất lớn nhất về trực quan hóa thuật toán, phân biệt bản ghi với khối và tổ chức lại mạch vẫn chưa được thực hiện đầy đủ.**

Cần phân biệt những thay đổi mới của vòng này với những điểm tốt đã có từ phiên bản được đánh giá trong `nhan-xet-truoc.md`.

### 2.1. Những đề xuất đã được thực hiện hoặc có tiến bộ

#### Đưa bài toán 400 khối lên trang mở đầu — `lec12-s06-00`

**Mức độ thực hiện: Khá.**

Nhận xét trước đề nghị đưa bài toán cụ thể lên đầu mạch. Trang hiện tại đã mở bằng câu:

> Trên 400 khối của bảng đăng ký học, chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn.

Đây là thay đổi có ích. Sinh viên biết ngay đối tượng đang xét và hai phương án cần so sánh. Việc nhắc lại bảng đăng ký học cũng giúp các ví dụ sau có bối cảnh chung.

Tuy nhiên, câu này vẫn thiên về phát biểu kết luận. Sinh viên chưa được đặt vào tình huống phải dự đoán hay giải quyết một vấn đề cụ thể.

Nhận xét trước đề nghị hỏi vì sao đã có B+-Tree mà vẫn có lúc nên quét cả 400 khối. Câu hỏi ấy vẫn có sức dẫn dắt tốt hơn câu hiện tại.

#### Điều chỉnh thứ tự ví dụ và kết luận ngưỡng — `lec12-s06-03`

**Mức độ thực hiện: Khá.**

Nhận xét trước ghi nhận trang ngưỡng mở đầu bằng kết luận. Hiện tại tiêu đề là “Vấn đề trung tâm”, tiếp theo là hai trường hợp sáu và bảy bản ghi, bất phương trình rồi mới đến kết luận bằng lời.

Đây là trình tự hợp lý hơn. Sinh viên có cơ hội quan sát hai kết quả nằm ở hai phía của mốc 44 trước khi đọc kết luận tổng quát.

Phần còn thiếu là câu hỏi cụ thể, nguồn gốc của 4,1 và 44, cùng hình minh họa đại lượng đang tăng.

#### Nêu rõ truy vấn điểm trong ví dụ bộ đệm — `lec12-s06-03b`

**Mức độ thực hiện: Tốt đối với chi tiết này.**

Câu mở đầu hiện ghi rõ:

> Giữ ba mức trên trong bộ nhớ, mỗi truy vấn điểm chỉ đọc lá và khối bản ghi.

Điều này giải quyết một phần thắc mắc trong nhận xét trước. Sinh viên biết loại truy vấn đang xét và hiểu vì sao có hai khối cần đọc.

Vẫn nên ghi rõ mỗi truy vấn lấy một bản ghi, đồng thời giới hạn kết luận trong mô hình thời gian đọc đĩa đang sử dụng.

### 2.2. Những điểm tốt đã có từ vòng trước và được duy trì

#### Đưa quét thành phương án so sánh chung — `lec12-s06-03`

**Mức độ thực hiện: Tốt.**

Bốn nhánh tương ứng với bốn loại truy vấn, phía dưới có dải chung “so với quét”. Cách tổ chức này giúp sinh viên nhận ra rằng mọi phương án dùng chỉ mục đều cần được so sánh với quét.

Đây đã là điểm tốt được ghi nhận trong `nhan-xet-truoc.md`. Phiên bản hiện tại giữ được ưu điểm đó.

#### Hình đường tìm kiếm và chú giải màu — `lec12-s06-03b`

**Mức độ thực hiện: Rất tốt.**

Các nhãn gốc, nút trong, lá, bản ghi, cùng các dấu ngoặc bốn mức, năm khối, hai khối vẫn phối hợp tốt.

Màu xanh biểu diễn định vị và màu cam biểu diễn truyền khối được sử dụng cả trong công thức lẫn biểu đồ. Vạch một giây và phần gạch chéo giúp sinh viên nhận ra ngay phương án vượt ngân sách thời gian.

Đây tiếp tục là trang có khả năng giải thích trực quan tốt nhất của mạch.

#### Trình bày bài tập phủ định — `lec12-s06-04`, `lec12-s06-05`

**Mức độ thực hiện: Tốt về hình thức.**

Hai câu (a), (b) được đánh số rõ ràng. Biểu thức gồm hai khoảng trong câu (b) được ngắt dòng có chủ đích.

Các cải thiện này đã được ghi nhận từ lần trước và tiếp tục được duy trì.

### 2.3. Những đề xuất mới được thực hiện một phần

- **`lec12-s06-00`** — Đã có bài toán 400 khối, nhưng bốn cụm từ cuối trang vẫn chưa hình thành một quy trình có hướng đi. Chưa có hình so sánh hai phương án.
- **`lec12-s06-03`** — Đã có các giả thiết của ngưỡng bảy bản ghi và thứ tự ví dụ trước kết luận. Chưa có hình giải thích khi nào một bản ghi tương ứng với một lần đọc khối.
- **`lec12-s06-03`** — Sơ đồ lựa chọn đã có các phương pháp ứng viên và mốc so sánh với quét. Vẫn thiếu bước ước lượng số khối và số lần định vị.
- **`lec12-s06-03b`** — Đã nêu loại truy vấn. Chưa có tên phương án cạnh từng dòng công thức, chưa giới hạn kết luận về thông lượng và chưa có câu hỏi nối lại ví dụ bảy bản ghi.

### 2.4. Những đề xuất chưa thấy được thực hiện

- **`lec12-s06-01`** — Chưa tách kết quả tra cứu khỏi kết quả về cấu trúc và cập nhật. Chưa có hình gợi nhớ cho tìm nhị phân, chiều cao cây, tìm khoảng, chèn và băm.
- **`lec12-s06-02`** — Chưa có cột thao tác chính, chưa tách chi phí CPU và I/O, chưa có hình bitmap và trộn danh sách.
- **`lec12-s06-03`** — Chưa có hình bảy bản ghi nằm trong hai khối và bảy khối. Chưa có đồ thị giao nhau giữa hai phương án. Chưa tách bài toán ngưỡng khỏi sơ đồ lựa chọn.
- **`lec12-s06-04`, `lec12-s06-05`** — Chưa có dãy thành phố minh họa và ví dụ so sánh hai phân bố Brooklyn.
- **`lec12-s06-06`** — Chưa có gợi ý, đáp án tự kiểm tra hoặc câu hỏi vận dụng về số bản ghi và số khối.
- **`lec12-s06-07`** — Chưa bổ sung mục tiêu năng lực cho từng nhóm bài tập.
- **`lec12-s06-08`** — Chưa nhóm tài liệu theo vấn đề cần ôn. Câu nối sang bài sau vẫn chỉ giới thiệu tên chủ đề.

Về tổ chức toàn mạch, trình tự cơ bản vẫn là hai bảng lớn trước, ví dụ sau. Đề xuất chuyển sang trình tự đặt vấn đề, quan sát, tính toán, khái quát và vận dụng chưa được thực hiện.

---

## 3. Ba vấn đề cần ưu tiên sửa nhất

### 3.1. Sinh viên vẫn có thể học thuộc nhầm quy tắc “từ bảy bản ghi thì quét”

**Trang liên quan — `lec12-s06-00`, `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`.**

Đây là khoảng trống quan trọng nhất của mạch.

Trang mở đầu hiện đã phân biệt bằng chữ giữa “số bản ghi khớp” và “số khối đọc”. Nhưng đến trang tính toán, sinh viên lại thấy số bản ghi khớp được cộng trực tiếp vào bốn mức cây.

Vì chưa có ví dụ mà hai đại lượng này khác nhau, sinh viên rất dễ ghi nhớ rằng có bao nhiêu bản ghi khớp thì cần đọc thêm bấy nhiêu khối.

#### Hình nên bổ sung

Vẽ hai hàng, mỗi hàng có 12 khối dữ liệu đại diện cho một phần của tệp 400 khối. Mỗi khối chia thành bốn vị trí bản ghi.

- Hàng trên có bảy bản ghi khớp nằm trong hai khối, một khối chứa bốn bản ghi và một khối chứa ba bản ghi.
- Hàng dưới có bảy bản ghi khớp nằm trong bảy khối khác nhau.
- Bên trái cả hai hàng đều ghi **7 bản ghi khớp**.
- Bên phải lần lượt ghi **2 khối dữ liệu** và **7 khối dữ liệu**.
- Các bản ghi khớp cùng màu. Các khối phải đọc có đường viền đậm.

Đặt một đường tìm kiếm bốn mức ở bên trái, dùng mũi tên từ lá đến các khối dữ liệu tương ứng.

Đầu tiên, yêu cầu sinh viên đếm số bản ghi. Tiếp theo, yêu cầu đếm số khối. Cuối cùng mới hiện thời gian.

Gọi \(d\) là số khối dữ liệu cần đọc thêm. Trong mô hình đơn giản, giả sử đã tìm thấy các con trỏ cần thiết sau bốn lần đọc nút, mỗi khối dữ liệu chỉ đọc một lần, các khối được đọc riêng và chưa cần duyệt thêm lá.

\[
T_{\text{cây}}\approx(4+d)\times4{,}1\text{ ms}.
\]

Với cùng bảy bản ghi khớp:

- Hai khối dữ liệu cần đọc cho thời gian \(6\times4{,}1=24{,}6\) ms. Chọn cây.
- Bảy khối dữ liệu cần đọc cho thời gian \(11\times4{,}1=45{,}1\) ms. Chọn quét.

Cả hai trường hợp đều so với 44 ms.

**Thông điệp sinh viên cần tự phát hiện là cùng số bản ghi khớp vẫn có thể dẫn đến hai quyết định khác nhau.**

Sau ví dụ này mới quay lại giả thiết \(d=m\) của trang hiện tại.

### 3.2. Sinh viên gặp các con số trước khi biết chúng được tạo ra như thế nào

**Trang liên quan — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`.**

Trên `lec12-s06-03`, sinh viên gặp ngay bốn mức cây, 4,1 và 44. Trong đó, 4,1 và 44 chỉ có thể được giải thích đầy đủ khi sang `lec12-s06-03b`.

Đặc biệt, hai số 4 có ý nghĩa hoàn toàn khác nhau.

- Số 4 trong \(4+m\) là số mức cây.
- Số 4 trong \(4+0{,}1\) là thời gian định vị tính bằng ms.

Nếu lần đầu nhìn vào phép tính, sinh viên có thể không nhận ra sự khác biệt này.

#### Hình nên bổ sung trước phép tính ngưỡng

Vẽ hai dòng thời gian cùng đơn vị.

**Dòng thứ nhất — Đọc 400 khối liên tiếp**

Một đoạn xanh biểu diễn định vị, tiếp theo là một đoạn cam dài biểu diễn truyền 400 khối.

\[
\underbrace{4}_{\text{định vị}}
+\underbrace{400\times0{,}1}_{\text{truyền 400 khối}}
=44\text{ ms}.
\]

**Dòng thứ hai — Đọc riêng một khối**

Một đoạn xanh biểu diễn định vị và một đoạn cam ngắn biểu diễn truyền một khối.

\[
\underbrace{4}_{\text{định vị}}
+\underbrace{0{,}1}_{\text{truyền một khối}}
=4{,}1\text{ ms}.
\]

Sau đó lặp lại dòng thứ hai nhiều lần để sinh viên thấy chi phí định vị bị trả lại sau mỗi lần đọc riêng.

Hình này tận dụng đúng quy ước màu đã làm tốt ở `lec12-s06-03b`.

### 3.3. Hai bảng tổng kết vẫn chưa giúp sinh viên dựng lại thuật toán

**Trang liên quan — `lec12-s06-01`, `lec12-s06-02`.**

Hai bảng hiện hữu ích với sinh viên đã hiểu bài và cần tra lại kết quả. Với sinh viên lần đầu học, nhiều dòng vẫn chỉ gợi nhớ tên phương pháp và con số cuối cùng.

Có thể dùng một phép thử đơn giản khi thiết kế trang:

> Che cột công thức đi. Sinh viên có thể nhìn những phần còn lại để giải thích thuật toán chạy thế nào và tự dựng lại công thức không?

Ở `lec12-s06-03b`, sinh viên có thể thực hiện được điều đó với số khối đọc khi có và không có bộ đệm.

Ở `lec12-s06-01` và `lec12-s06-02`, phần lớn phương pháp chưa đạt được mức này.

Mỗi phương pháp cần một hình nhỏ thể hiện thao tác quyết định, một câu giải thích vì sao thao tác ấy đúng và một nhãn cho biết đang đếm đại lượng gì.

---

## 4. Góp ý cụ thể cho từng trang

### `lec12-s06-00` — Biến bối cảnh đã có thành câu hỏi dẫn dắt

Trang mở đầu đã tiến bộ nhờ đưa bảng đăng ký học 400 khối vào nội dung chính.

Tuy nhiên, câu “chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn” còn khá trừu tượng. Giả thiết đúng là điều kiện để áp dụng mô hình chi phí, nhưng sinh viên vẫn cần so sánh các chi phí để biết phương án nào thắng.

Đề nghị giữ bối cảnh mới và đổi nội dung chính thành:

> **Bảng đăng ký học có 400 khối. Đã có B+-Tree, vì sao đôi khi vẫn nên quét cả bảng?**

Bên dưới đặt hai hình cạnh nhau.

- Bên trái là lưới 20 × 20 ô với một đường liên tục đi qua 400 khối.
- Bên phải là cây bốn mức, từ lá có các mũi tên dẫn tới bảy khối nằm rải rác.
- Cả hai hình cùng ghi yêu cầu lấy bảy bản ghi.
- Chưa hiện thời gian và phương án thắng.

Thay bốn cụm từ rời ở cuối trang bằng một chuỗi câu hỏi:

**Hỏi gì? → Khớp bao nhiêu bản ghi? → Phải đọc những khối nào? → Mất bao lâu?**

Đến cuối mạch, dùng chính chuỗi câu hỏi này để giải bài Brooklyn.

### `lec12-s06-01` — Bảng tổng kết cần gợi lại thao tác tạo ra kết quả

Trang hiện có bảy dòng, cỡ chữ còn đọc được nhưng lượng ký hiệu lớn. Một số dòng ghép những kết quả khác đơn vị và khác phạm vi tính.

Đặc biệt, dòng “B+-Tree: điểm; khoảng” đặt thời gian tìm điểm cạnh số nút khi tìm khoảng. Sinh viên khó nhận ra kết quả thứ hai chưa cho biết toàn bộ thời gian lấy bản ghi.

Nên chia bảng thành hai nhóm.

- **Tra cứu** gồm tìm nhị phân, tìm điểm, tìm khoảng, bitmap và trộn danh sách.
- **Cấu trúc và cập nhật** gồm chiều cao cây, chèn và số mục trỏ tới thùng băm.

Tách tìm điểm và tìm khoảng thành hai dòng. Đổi cột cuối thành **“Đang đếm gì? Kết quả bao nhiêu?”** và ghi đơn vị ngay cạnh kết quả.

Các hình sau có thể hiện lần lượt trước khi quay về bảng tổng hợp.

#### Tìm nhị phân

Vẽ 16 khối có khóa tăng dần. Đánh dấu khối giữa, so sánh khóa cần tìm với phạm vi khóa của khối đó, làm mờ phần chắc chắn không chứa khóa.

Hiện lần lượt số khối tối đa còn phải xét:

\[
16\rightarrow8\rightarrow4\rightarrow2\rightarrow1.
\]

Sau đó đánh dấu lần kiểm tra khối cuối cùng.

Sinh viên nhìn thấy lý do của cơ số hai và số cộng một. Phần giải thích tính đúng chỉ cần một câu:

> Vì các khối đã xếp theo khóa, mọi khóa ở phía bị loại đều nằm ngoài phạm vi cần tìm.

#### Chiều cao và đường tìm kiếm B+-Tree

Nên dùng luôn ví dụ bậc sáu, 20 khóa của `lec12-s06-06`.

Vẽ cây ba mức, gốc có hai con, mỗi nút trong có ba lá. Sáu lá chứa lần lượt:

- Lá 1 có các khóa 1, 2, 3.
- Lá 2 có các khóa 4, 5, 6.
- Lá 3 có các khóa 7, 8, 9, 10.
- Lá 4 có các khóa 11, 12, 13.
- Lá 5 có các khóa 14, 15, 16.
- Lá 6 có các khóa 17, 18, 19, 20.

Ghi các khóa phân cách tại gốc và nút trong. Tô đường đi khi tìm khóa 8.

Sinh viên có thể thấy trực tiếp cách chọn nhánh, số mức và số nút được đọc. Ghi thêm số con tối thiểu của nút trong khác gốc và số khóa tối thiểu trong lá theo quy ước của bài.

Hình này cũng cho thấy có thể dựng được cây ba mức với 20 khóa, giúp giải thích chữ “tối đa” trong câu hỏi tự kiểm tra.

#### Tìm khoảng bằng B+-Tree

Dùng lại cây vừa vẽ, yêu cầu tìm các khóa từ 6 đến 12.

Thể hiện ba thao tác bằng ba loại mũi tên.

1. Mũi tên dọc đi từ gốc đến lá chứa khóa 6.
2. Mũi tên ngang qua các lá liên tiếp cho đến khi gặp khóa lớn hơn 12.
3. Mũi tên từ những mục khớp ở lá đến khối chứa bản ghi.

Với hình đề xuất, sinh viên đếm được bảy khóa khớp, ba lá được xét và năm nút chỉ mục được đọc nếu đệm rỗng.

Cận trên của công thức trên trang cho:

\[
3+\left\lfloor\frac{7}{3}\right\rfloor+1=6
\quad\text{nút}.
\]

Đây là cơ hội rất tốt để phân biệt **số nút thực tế trong ví dụ** với **cận trên bảo đảm cho các trường hợp thỏa giả thiết**.

Ghi \(\lceil(n-1)/2\rceil\) cạnh lá để giải thích sức chứa tối thiểu theo quy ước của bài. Tô hai lá biên để chỉ ra rằng chúng có thể chỉ chứa một phần kết quả của khoảng.

Cuối cùng, đếm riêng số khối dữ liệu cần lấy. Bước này sẽ nối trực tiếp với `lec12-s06-03`.

#### Chèn vào B+-Tree

Dùng ba trạng thái của cùng một cây.

1. Tô đường đi từ gốc tới lá cần chèn.
2. Chèn vào lá đầy, tách thành hai lá và cập nhật khóa phân cách ở cha.
3. Minh họa trường hợp việc tách lan lên gốc và tạo gốc mới.

Gắn ba nhãn cạnh hình.

- Mỗi mức đọc một nút.
- Khi tách có thể ghi hai nút tại một mức.
- Tạo gốc mới có thể cần ghi thêm một nút.

Khi đó, sinh viên có thể tự kể lại nguồn gốc của \(2h_i+1\).

#### Băm mở rộng

Cụm “chèn theo thuật toán” trong cột giả thiết hiện chưa giúp sinh viên nhớ lại thuật toán nào.

Vẽ bảng tám địa chỉ từ `000` đến `111`. Nếu dùng các bit đầu làm địa chỉ, cho bốn địa chỉ `000`, `001`, `010`, `011` cùng trỏ tới một thùng.

Ghi \(g=3\) cạnh bảng và \(g_j=1\) cạnh thùng. Tô đậm bit đầu đã cố định, làm nhạt hai bit còn tự do.

\[
2^{3-1}=4.
\]

Sau đó cho thùng đầy, tách thành hai thùng và phân lại các mũi tên theo bit tiếp theo. Có thể thêm một trạng thái khi độ sâu cục bộ bằng độ sâu toàn cục để minh họa lúc phải nhân đôi bảng.

Sinh viên sẽ hiểu cả số con trỏ lẫn ý nghĩa của chữ “mở rộng”.

### `lec12-s06-02` — So sánh cùng loại đại lượng và cùng phạm vi công việc

Cột “Bảo đảm” hiện chứa nhiều loại thông tin.

- “Mọi tệp” là phạm vi áp dụng.
- “Cân bằng” là tính chất cấu trúc.
- “Tra 1 thùng” là lượng công việc.
- “Tăng nghiêm ngặt” là giả thiết đầu vào.

Đặc biệt, “tăng nghiêm ngặt” nằm ở cột giả thiết tại `lec12-s06-01` nhưng lại chuyển sang cột bảo đảm tại `lec12-s06-02`. Sinh viên có thể hiểu nhầm vai trò của điều kiện này.

Nên dùng năm cột thống nhất gồm **Phương pháp**, **Truy vấn phù hợp**, **Thao tác chính**, **Khối phải đọc**, **Giả thiết để có lợi**.

Tách số phép toán CPU của bitmap và số phép so sánh khi trộn danh sách thành một vùng riêng. Một số phép toán trên từ máy chưa thể so trực tiếp với thời gian đọc đĩa tính bằng ms.

Ngoài ra, cần ghi rõ phương pháp nào mới tìm ra mã bản ghi và phương pháp nào đã tính cả việc lấy bản ghi dữ liệu. Đây là điều kiện quan trọng để so sánh công bằng.

#### Hình bitmap đề xuất

Dùng tám bản ghi đánh số từ 1 đến 8.

```text
Bản ghi       1 2 3 4 5 6 7 8
Điều kiện A   1 0 1 1 0 0 1 0
Điều kiện B   0 1 1 0 1 0 1 0
A AND B       0 0 1 0 0 0 1 0
```

Tô màu cột 3 và 7. Ghi chú rằng mỗi cột ứng với cùng một bản ghi trong cả hai dãy.

Đặt dấu ngoặc quanh từng nhóm bốn bit, giả sử một từ máy trong hình xử lý được bốn bit. Tám bit cần hai nhóm.

Sau đó mới đưa công thức:

\[
\left\lceil\frac{n_r}{w}\right\rceil.
\]

Giải thích \(n_r\) là số vị trí cần biểu diễn và \(w\) là số bit xử lý trong một từ máy. Nếu nhóm cuối chưa đầy, vẫn cần xử lý thêm một nhóm.

#### Hình trộn danh sách đề xuất

Chọn truy vấn tìm tài liệu chứa đồng thời hai từ khóa.

```text
Từ khóa A     1   4   7   9
Từ khóa B     2   4   6   7
Kết quả           4       7
```

Hai mũi tên chỉ hai phần tử đang được xét.

- Nếu khác nhau, tiến ở danh sách có phần tử nhỏ hơn.
- Nếu bằng nhau, ghi nhận mã tài liệu và tiến cả hai.
- Dừng khi một danh sách kết thúc.

Yêu cầu sinh viên giải thích vì sao có thể bỏ qua phần tử nhỏ hơn. Danh sách còn lại đã đi đến một giá trị lớn hơn và tiếp tục tăng, nên phần tử nhỏ hơn không thể xuất hiện ở phía sau danh sách đó.

Đây cũng là trực giác của cận \(|L_1|+|L_2|\), vì mỗi lần so sánh làm ít nhất một con trỏ tiến lên.

### `lec12-s06-03` — Tách bài toán ngưỡng khỏi sơ đồ lựa chọn

Nửa trên trang đã có trình tự tốt hơn trước. Tuy nhiên, nửa dưới vẫn chứa một sơ đồ quan trọng với chữ khá nhỏ so với diện tích ngang còn trống.

Nên tách thành hai trạng thái trình chiếu độc lập.

#### Trạng thái thứ nhất — Khi nào quét nhanh hơn?

Đổi tiêu đề “Vấn đề trung tâm” thành câu hỏi có nội dung cụ thể:

> **Phải đọc thêm bao nhiêu khối thì quét nhanh hơn B+-Tree?**

Dùng hình hai cách bố trí bảy bản ghi đã đề xuất ở mục 3.1.

Bổ sung đồ thị với các thành phần sau.

- Trục ngang là số khối dữ liệu cần đọc riêng, từ 0 đến 12.
- Trục đứng là thời gian đọc đĩa tính bằng ms.
- Đường ngang biểu diễn quét ở mức 44 ms.
- Đường xiên biểu diễn cây, bắt đầu tại 16,4 ms và tăng 4,1 ms sau mỗi khối.
- Đánh dấu hai điểm \((6;41)\) và \((7;45{,}1)\).
- Đánh dấu giao điểm xấp xỉ 6,73.

Đề nghị trình tự hiện nội dung như sau.

1. Hiện chi phí quét.
2. Hiện chi phí cố định của đường đi qua bốn mức cây.
3. Thêm từng khối dữ liệu và cho điểm biểu diễn di chuyển.
4. Dừng ở khối thứ sáu để sinh viên dự đoán điều xảy ra khi đọc thêm một khối.
5. Hiện khối thứ bảy.
6. Hiện bất phương trình và kết luận.

\[
(4+d)\cdot4{,}1\le44
\iff d\le6,\qquad d\in\mathbb Z_{\ge0}.
\]

Sau đó mới quay về trường hợp riêng \(d=m\) đang dùng trên trang.

#### Trạng thái thứ hai — Chọn cấu trúc tra cứu

Giữ bốn nhánh hiện có, phóng lớn sơ đồ và thêm một tầng chung.

> Mỗi phương án cần đọc bao nhiêu nút chỉ mục, bao nhiêu khối dữ liệu? Các khối có được đọc liên tiếp không?

Từ đó dẫn tới ô cuối:

> Ước lượng thời gian và so với quét.

Nên bổ sung tìm nhị phân vào nhánh tìm một khóa với điều kiện tệp đã xếp theo khóa.

Đổi dải “so với quét — đọc liên tiếp” thành một câu hỏi có hành động rõ ràng hơn, chẳng hạn:

> **Chi phí dự kiến có thấp hơn quét liên tiếp toàn bộ tệp không?**

### `lec12-s06-03b` — Giữ hình hiện có, hoàn thiện phạm vi kết luận

Đây vẫn là trang tốt nhất của mạch.

Nên giữ nguyên ba thanh ngang, vạch một giây, phần vượt gạch chéo, khung bộ nhớ và đường đi qua năm ô.

Có bốn điều chỉnh nên làm.

1. Đổi tiêu đề ban đầu thành **“Làm thế nào để xử lý 100 truy vấn điểm trong một giây?”**
2. Ghi rõ mỗi truy vấn lấy một bản ghi, dùng mô hình cộng thời gian đọc đĩa và chưa tính các chi phí khác.
3. Ghi nhãn “Quét”, “Cây, đệm rỗng”, “Cây, giữ ba mức” ngay cạnh từng dòng công thức.
4. Hiện kết luận sau khi sinh viên so sánh ba thanh.

Bổ sung một dòng nhận xét định lượng:

> Giữ ba mức trên giúp tránh 300 lần đọc khối trong 100 truy vấn, tiết kiệm 1.230 ms.

Cần thu hẹp kết luận của tiêu đề hiện tại. Tổng thời gian đọc đĩa 820 ms cho thấy phương án này nằm trong ngân sách I/O một giây của ví dụ. Nếu xử lý tuần tự, hệ thống còn 180 ms cho các chi phí khác. Chỉ từ biểu đồ này chưa thể bảo đảm thông lượng thực tế của toàn hệ thống.

#### Câu hỏi nối hai trang rất nên bổ sung

**`lec12-s06-03`, `lec12-s06-03b`**

> Nếu vẫn cần lấy bảy bản ghi nằm trên bảy khối riêng, nhưng ba mức trên đã ở trong bộ nhớ, em còn chọn quét không?

Theo cùng mô hình đơn giản của ví dụ, giả sử chỉ cần đọc một lá và bảy khối dữ liệu:

\[
(1+7)\times4{,}1=32{,}8\text{ ms}<44\text{ ms}.
\]

Sinh viên sẽ thấy lựa chọn đảo chiều ngay trên cùng một bài toán.

Đây là một trong những câu hỏi có giá trị nhất để kiểm tra xem sinh viên thực sự hiểu vai trò của giả thiết hay chỉ nhớ ngưỡng bảy.

### `lec12-s06-04` — Cho sinh viên tự thực hiện phép phủ định

Đề bài đã có đủ thông tin về quan hệ, khóa chính, chỉ mục và thứ tự từ điển. Khoảng trống phía dưới rất thích hợp để thêm một hình.

Vẽ sáu ô theo thứ tự:

```text
Albany   Boston   Brooklyn   Brooklyn   Chicago   Denver
```

Hai ô Brooklyn đặt sát nhau và có đường viền chung.

Yêu cầu sinh viên làm ba việc.

1. Tô những ô thỏa điều kiện bên trong dấu phủ định.
2. Đảo phần được tô.
3. Đếm số đoạn liên tiếp còn lại.

Với câu (a), sinh viên sẽ thấy một đoạn gồm bốn ô cuối. Với câu (b), sinh viên thấy hai đoạn, mỗi đoạn gồm hai ô.

Hai bản ghi Brooklyn còn giúp nhấn mạnh rằng một giá trị khóa tìm kiếm có thể tương ứng với nhiều bản ghi.

### `lec12-s06-05` — Giải thích vì sao lựa chọn phụ thuộc phân bố dữ liệu

Giữ kết quả biến đổi logic, nhưng đặt cạnh nó hai hình trục thứ tự dùng lại dãy thành phố ở trang trước.

- Câu (a) tô từ Brooklyn trở đi, lấy cả mốc Brooklyn.
- Câu (b) tô hai phía và để trống toàn bộ nhóm Brooklyn.

Sau đó đưa hai hình mới biểu diễn cùng một truy vấn trên hai phân bố dữ liệu khác nhau.

**Trường hợp thứ nhất.** Tệp gồm 100 khối, Brooklyn chỉ chiếm hai khối riêng, 98 khối còn lại chứa các thành phố cần lấy.

**Trường hợp thứ hai.** Tệp gồm 100 khối được phân cụm theo thành phố, Brooklyn chiếm 90 khối liên tiếp ở giữa. Mười khối cần lấy nằm ở hai đầu.

Dùng cùng một thang hình, tô những khối cần lấy và làm mờ những khối có thể bỏ qua.

Các số liệu này là ví dụ minh họa đề xuất. Chúng giúp giải thích câu “thường quét” và cho thấy cần tính thêm chi phí tìm các đoạn bằng chỉ mục trước khi kết luận.

Câu cuối trang hiện viết:

> (b) quét hợp lý, trừ khi chỉ mục phân cụm và Brooklyn chiếm nhiều khối.

Cách diễn đạt này có thể khiến sinh viên hiểu rằng đây là ngoại lệ duy nhất. Nếu số bản ghi còn lại cực ít, chỉ mục không phân cụm cũng có thể đáng cân nhắc.

Đề nghị sửa thành:

> Với câu (b), hãy ước lượng số khối chứa các thành phố khác Brooklyn. Nếu cần đọc gần hết tệp, quét thường có lợi. Nếu phần cần lấy nằm trong ít khối, hãy tính chi phí tìm hai khoảng và so với quét.

Như vậy, bài tập sẽ kiểm tra đúng năng lực lựa chọn phương án đã đặt ra ở `lec12-s06-00`.

### `lec12-s06-06` — Biến câu hỏi thành hoạt động tự kiểm tra được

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

Ghi thêm giả thiết tìm một giá trị trên tệp đã xếp theo khóa.

#### Câu 2. Vì sao tối đa ba mức?

\[
h_i\le\lceil\log_3 20\rceil=3.
\]

Hiện lại cây ba mức có 20 khóa đã đề xuất ở `lec12-s06-01`.

Đánh dấu ba mức bằng ba dải ngang, giúp sinh viên phân biệt số mức với số cạnh trên đường đi.

Việc vừa có cận trên vừa có ví dụ đạt cận sẽ giúp sinh viên hiểu đầy đủ chữ “tối đa”.

#### Câu 3. Vì sao NOT phải AND với \(E\)?

Giải thích \(E\) là bitmap đánh dấu những vị trí bản ghi còn tồn tại trong mô hình đang xét.

Dùng ví dụ tám vị trí, trong đó vị trí 3 và 6 đã bị xóa.

```text
Vị trí           1 2 3 4 5 6 7 8
E                1 1 0 1 1 0 1 1
A                1 0 0 1 0 0 1 0
NOT A            0 1 1 0 1 1 0 1
E AND (NOT A)    0 1 0 0 1 0 0 1
```

Tô đỏ hai bit tại vị trí 3 và 6 sau NOT. Khi AND với \(E\), hai bit đó biến mất.

Sinh viên sẽ hiểu phép AND ngăn các vị trí đã xóa trở thành kết quả hợp lệ sau khi đảo bit.

#### Câu 4 nên bổ sung — Kiểm tra ý đồ trung tâm của mạch

> Cùng có bảy bản ghi khớp. Truy vấn thứ nhất cần đọc thêm hai khối dữ liệu, truy vấn thứ hai cần đọc thêm bảy khối. Với cây bốn mức và đệm rỗng, em chọn cách nào trong từng trường hợp? Nếu giữ ba mức trên trong bộ nhớ, lựa chọn thay đổi thế nào?

Câu hỏi này buộc sinh viên sử dụng đồng thời số bản ghi, số khối, cách đọc và trạng thái bộ đệm.

Đây cũng là câu hỏi phù hợp nhất để kết thúc phần kiến thức của Bài 12.

### `lec12-s06-07` — Giúp sinh viên biết nên ôn từ đâu

Giữ cách phân nhóm bài tập hiện có. Có thể thêm một cột ngắn ghi năng lực cần đạt.

- **Mô hình I/O** — Tính được chi phí đọc liên tiếp và đọc riêng.
- **B+-Tree** — Vẽ được đường tìm, chuỗi lá và các nút thay đổi khi chèn.
- **Băm mở rộng** — Giải thích được số địa chỉ cùng trỏ tới một thùng.
- **Bitmap và chỉ mục đảo** — Thực hiện được phép toán trên bit và trộn hai danh sách.
- **Chọn cấu trúc** — So sánh được chi phí và nêu rõ giả thiết.

Nên phân biệt trực quan các bài đã làm trên lớp với các bài cần tự làm bằng một ký hiệu thống nhất.

Có thể tận dụng ngay kết quả tự kiểm tra ở `lec12-s06-06` để hướng sinh viên tới nhóm bài cần ôn.

### `lec12-s06-08` — Kết thúc bằng một câu hỏi nối sang bài sau

Danh mục hiện đã ghi rõ tác giả, ấn bản và phạm vi đọc. Tuy nhiên, dãy số mục khá dài, khó sử dụng khi sinh viên muốn ôn một khái niệm cụ thể.

Nên nhóm các mục đọc theo chủ đề, chẳng hạn lưu trữ và chi phí I/O, chỉ mục có thứ tự, băm, xử lý truy vấn và cấu trúc cây. Có thể giữ trích dẫn đầy đủ trong ghi chú bài giảng.

Dòng giới thiệu Bài 13 nên phát triển thành một câu hỏi chuyển tiếp:

> Hôm nay, ta tìm cách giảm số khối phải đọc để lấy dữ liệu. Khi dữ liệu lớn đến mức không thể đưa hết vào bộ nhớ, ta sẽ sắp xếp và kết nối chúng như thế nào để vẫn tiết kiệm I/O?

Câu này giúp sinh viên nhận ra bài tiếp theo tiếp tục giải quyết vấn đề chi phí đã gặp trong Bài 12.

---

## 5. Đề xuất tổ chức lại mạch với ít thay đổi nhất

Vì đây là phần tổng kết, không cần giảng lại đầy đủ mọi thuật toán hay bổ sung các chứng minh dài. Nên ưu tiên những hình có thể giúp sinh viên nhớ lại thao tác quyết định và tự giải thích kết quả.

Có thể giữ 10 trang hiện có, thay đổi thứ tự và dùng các lượt hiện nội dung có chủ đích.

1. **Đặt vấn đề — `lec12-s06-00`.** Đã có chỉ mục, vì sao vẫn có lúc nên quét cả 400 khối?
2. **Hiểu chi phí đọc đĩa — phần đầu `lec12-s06-03b`.** Định vị, truyền khối, đọc liên tiếp và đọc riêng.
3. **Đếm khối và tìm ngưỡng — `lec12-s06-03`.** So sánh hai cách bố trí bảy bản ghi, sau đó hiện đồ thị ngưỡng.
4. **Thay đổi giả thiết bộ nhớ — `lec12-s06-03b`.** Quay lại ví dụ bảy bản ghi rồi xét mục tiêu 100 truy vấn mỗi giây.
5. **Nhớ lại thao tác của từng phương pháp — `lec12-s06-02`.** Cho hiện lần lượt các hình gợi nhớ rồi tổng hợp bằng bảng.
6. **Khái quát cách chọn và kết quả cần nhớ — `lec12-s06-03`, `lec12-s06-01`.** Trình bày sơ đồ lựa chọn và bảng công thức ở các trạng thái riêng.
7. **Vận dụng — `lec12-s06-04`.** Tự tô các khoảng thỏa điều kiện phủ định.
8. **Giải thích lựa chọn — `lec12-s06-05`.** So sánh hai phân bố Brooklyn.
9. **Tự kiểm tra — `lec12-s06-06`.** Trả lời, xem gợi ý, đối chiếu đáp án.
10. **Tiếp tục tự học — `lec12-s06-07`, `lec12-s06-08`.** Định hướng luyện tập và nối sang bài tiếp theo.

Nếu có thể tăng số trang, nên dành riêng một trang cho mô hình I/O và một trang cho các hình gợi nhớ thuật toán. Việc này có giá trị hơn thu nhỏ thêm chữ trong hai bảng hiện tại.

### Những thay đổi nên làm ngay

Nếu chỉ có thời gian thực hiện bốn việc, tôi đề nghị theo thứ tự sau.

1. **`lec12-s06-03`** — Thêm hình bảy bản ghi nằm trong hai khối và bảy khối, kèm hai kết quả 24,6 ms và 45,1 ms. Đây là thay đổi quan trọng nhất về nhận thức.
2. **`lec12-s06-00`, `lec12-s06-03`, `lec12-s06-03b`** — Biến bối cảnh 400 khối đã có thành câu hỏi, giải thích 4,1 ms và 44 ms trước khi sử dụng, rồi cho sinh viên tính lại khi có bộ đệm.
3. **`lec12-s06-01`, `lec12-s06-02`** — Bổ sung hình thao tác cho các thuật toán, tách đơn vị CPU và I/O. Ưu tiên dùng lại cùng một cây cho tìm điểm, tìm khoảng, chiều cao và chèn.
4. **`lec12-s06-05`, `lec12-s06-06`** — Cho sinh viên tự dự đoán, xem phản ví dụ và tự kiểm tra lời giải.

---

## 6. Đánh giá và chấm điểm sau chỉnh sửa

Bản hiện tại có tiến bộ rõ nhất ở **ý đồ của mạch**. Việc đưa bảng đăng ký học 400 khối lên trang mở đầu giúp người học nhận ra bài toán chung sớm hơn. Thứ tự trình bày tại trang ngưỡng và việc nêu rõ truy vấn điểm tại trang bộ đệm cũng cải thiện phần nào mạch dẫn dắt.

Tôi giữ nguyên điểm hiểu trực quan thuật toán, trực quan hóa và cân bằng trực giác–chứng minh so với nhận xét trước. Những hình có tác dụng giải thích tốt nhất đã có từ vòng trước, trong khi các khoảng trống về thao tác của phần lớn thuật toán vẫn còn.

Điểm liên kết ví dụ–toán được giữ nguyên vì sinh viên vẫn phải đọc ngược từ `lec12-s06-03b` để hiểu các con số tại `lec12-s06-03`, đồng thời chưa thể nối cận số nút tìm khoảng với số khối dữ liệu thực sự cần đọc.

**Điều còn thiếu để mạch này đạt mức rất tốt là khả năng giúp sinh viên tự đưa ra quyết định khi giả thiết thay đổi.** Nếu sinh viên có thể tự giải thích vì sao cùng bảy bản ghi mà lúc chọn cây, lúc chọn quét, rồi lựa chọn lại khi có bộ đệm, phần tổng kết sẽ thực hiện được mục tiêu quan trọng nhất của nó.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,8 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

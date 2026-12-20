# Nhận xét của Codex: mạch 6 "Tổng kết", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 10 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach6-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Báo cáo dựa trên 10 ảnh chụp hiện tại, đối chiếu công thức trong `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được trang web trực tiếp, nên lấy bản ảnh đính kèm làm căn cứ đánh giá. `mach.md` không có dấu `⟨bấm k⟩`. Các trình tự bấm nêu trong báo cáo là đề xuất.

## 1. Kể lại như sinh viên

Trong mục này, em chỉ sử dụng những gì đọc được trên mặt 10 trang chiếu, kể cả khi phải quay lại một trang trước để hiểu công thức nhờ hình ở trang sau.

### 1.1. Ý đồ của phần này

Em cần quyết định khi nào nên dùng chỉ mục để tìm dữ liệu trên đĩa và khi nào quét cả tệp lại nhanh hơn, vì số bản ghi cần lấy và thời gian đọc đĩa có thể làm thay đổi lựa chọn. Phần này đi từ bảng tổng hợp các kết quả và giả thiết, qua bài toán 400 khối và mục tiêu 100 truy vấn mỗi giây, rồi yêu cầu em vận dụng vào một truy vấn có phủ định. Cuối cùng, em tự kiểm tra xem mình còn nhớ và giải thích được những kết quả nào.

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ tệp — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`

**Ý tưởng.** Đọc toàn bộ tệp để tìm những bản ghi thỏa điều kiện.

Em bắt đầu từ đầu tệp, đọc lần lượt các khối, kiểm tra điều kiện và giữ những bản ghi phù hợp. Nếu các khối nằm liền nhau, em chỉ cần định vị một lần rồi truyền lần lượt các khối.

Cách này dùng được với mọi điều kiện vì em xem xét toàn bộ dữ liệu. Đây là phương án cơ sở để so sánh với những cách tra cứu tiếp theo.

Nhờ chú giải màu ở `lec12-s06-03b`, em hiểu được vì sao đọc nhiều khối liên tiếp vẫn có thể nhanh hơn đọc ít khối nhưng phải định vị nhiều lần.

#### Tìm nhị phân — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`

**Ý tưởng.** Tận dụng thứ tự khóa để tìm một giá trị mà chỉ cần đọc một phần nhỏ của tệp.

Em biết tệp phải được sắp xếp theo khóa. Với 400 khối, em có thể chỉ cần đọc tối đa chín khối.

Tuy nhiên, phải chọn khối nào trước, so sánh khóa cần tìm với những khóa nào, loại bỏ phần nào và dừng lúc nào thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

Em biết phương pháp này có thể đọc ít khối hơn quét, nhưng chưa giải thích được vì sao bỏ qua nhiều khối như vậy vẫn tìm đúng.

#### B+-Tree tìm điểm — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

**Ý tưởng.** Dùng cây cân bằng để đi tới vị trí chứa bản ghi cần tìm.

Theo hình vẽ, em thực hiện lần lượt các bước sau.

1. Bắt đầu ở gốc.
2. Đi qua nút trong thứ nhất và nút trong thứ hai.
3. Đến lá.
4. Từ lá đi đến khối chứa bản ghi.

Nếu ba mức trên đã nằm trong bộ nhớ, em vẫn đi qua chúng nhưng chỉ phải đọc lá và khối bản ghi từ đĩa.

Khác tìm nhị phân trên tệp đã xếp, ở đây em có một cấu trúc cây riêng để dẫn đường. Em thấy được đường đi, nhưng cách dùng khóa tại mỗi nút để chọn đúng nút con thì **không rút ra được từ trang chiếu** (`lec12-s06-03b`).

#### B+-Tree tìm khoảng — `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`

**Ý tưởng.** Dùng cây để tìm các bản ghi có khóa thuộc một khoảng giá trị.

Em xác định khoảng cần lấy, chẳng hạn từ Brooklyn trở đi, rồi cân nhắc tìm khoảng bằng cây hoặc quét. Nếu dữ liệu phân cụm hay số bản ghi khớp nhỏ, trang chiếu gợi ý dùng chỉ mục.

Khác tìm điểm, em cần lấy nhiều giá trị khóa. Cách tìm vị trí đầu tiên, chuyển sang lá tiếp theo, lấy các bản ghi và nhận biết lúc kết thúc thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`).

Em cũng chưa hình dung được dữ liệu phân cụm giúp giảm công việc ở bước nào.

#### Chèn vào B+-Tree — `lec12-s06-01`

Em biết khi chèn, số nút cần đọc và số nút có thể phải ghi phụ thuộc vào chiều cao cây. Đây là thao tác thay đổi dữ liệu, khác với các thao tác tìm kiếm vừa xét.

Ý tưởng duy trì cấu trúc cây, cách tìm vị trí chèn, xử lý nút đầy, cập nhật các mức phía trên và lý do cây vẫn cân bằng đều **không rút ra được từ trang chiếu** (`lec12-s06-01`).

#### Băm mở rộng — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Dùng bảng để xác định thùng cần tra khi biết một khóa.

Em tra bảng trong bộ nhớ, theo mục tương ứng đến một thùng và đọc thùng đó. Nếu không có tràn, em chỉ cần tra một thùng.

Khác B+-Tree, sơ đồ chỉ gợi ý băm cho truy vấn một khóa. Em có thể hiểu lợi ích của việc chỉ đọc một thùng.

Cách biến khóa thành địa chỉ bảng, vì sao nhiều địa chỉ cùng trỏ đến một thùng, cách chèn và cách mở rộng khi thùng đầy thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`).

#### Bitmap — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-06`

**Ý tưởng.** Dùng các bit để xử lý nhiều điều kiện trên những thuộc tính có ít giá trị.

Em biết cần đánh số liên tiếp, sau đó thực hiện phép toán trên các bit. Khi phủ định một bitmap, em còn phải thực hiện AND với một đại lượng gọi là \(E\).

Khác băm, bitmap được gợi ý khi phải kết hợp nhiều điều kiện.

Mỗi bit đại diện cho cái gì, khi nào đặt bit bằng một, cách kết hợp các điều kiện, cách lấy lại bản ghi từ kết quả và ý nghĩa của \(E\) đều **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-06`).

#### Chỉ mục đảo và trộn danh sách — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`

**Ý tưởng.** Dùng các danh sách tăng để trả lời truy vấn từ khóa.

Em biết có hai danh sách, cần đọc chúng và so sánh các phần tử. Khác bitmap, ở đây dữ liệu để xử lý là các danh sách có thứ tự.

Từ khóa dẫn tới danh sách nào, mỗi phần tử đại diện cho gì, đang tìm giao hay hợp, cách dịch chuyển trong hai danh sách và lúc nào ghi nhận kết quả thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03`).

#### Chọn phương pháp tra cứu — `lec12-s06-00`, `lec12-s06-03`

**Ý tưởng.** Xác định những phương pháp dùng được cho truy vấn rồi so sánh chi phí của chúng với quét.

Em đọc sơ đồ từ trên xuống.

1. Nếu tìm một khóa, em cân nhắc B+-Tree hoặc băm.
2. Nếu tìm một khoảng, em cân nhắc B+-Tree.
3. Nếu có nhiều điều kiện trên thuộc tính ít giá trị, em cân nhắc bitmap.
4. Nếu tìm bằng từ khóa, em cân nhắc chỉ mục đảo.
5. Với mọi trường hợp, em so sánh với quét.

Trong ví dụ cây bốn mức, đệm rỗng và mỗi bản ghi khớp phải đọc riêng, em chọn cây khi có sáu bản ghi khớp và chọn quét khi có bảy bản ghi khớp.

Đây là cách lựa chọn giữa các thuật toán đã có. Em hiểu được tại sao lựa chọn có thể thay đổi khi số kết quả tăng.

Nhưng nếu vẫn có bảy bản ghi khớp mà chúng nằm gần nhau, em phải tính lại thế nào thì **không rút ra được từ trang chiếu** (`lec12-s06-00`, `lec12-s06-03`).

#### Sử dụng bộ nhớ đệm — `lec12-s06-03b`

**Ý tưởng.** Giữ những mức trên của cây trong bộ nhớ để giảm số lần đọc đĩa.

Em giữ gốc và hai mức nút trong ở bộ nhớ. Mỗi lần tìm, em đi qua ba mức này, đọc một lá từ đĩa rồi đọc khối chứa bản ghi. Em lặp lại việc đó cho 100 truy vấn.

Mỗi truy vấn giảm từ năm khối đọc xuống hai khối đọc. Vì thế, tổng thời gian đọc đĩa giảm xuống dưới một giây.

Đây là phương pháp em kể lại được rõ nhất. Hình vẽ cho em thấy cùng một cây, cùng một đường tìm kiếm, nhưng số khối cần đọc từ đĩa đã thay đổi.

#### Phép chọn có phủ định — `lec12-s06-04`, `lec12-s06-05`

**Ý tưởng.** Biến điều kiện phủ định thành một hoặc hai khoảng giá trị để có thể dùng B+-Tree.

- Với câu (a), em bỏ các thành phố đứng trước Brooklyn theo thứ tự từ điển. Em giữ Brooklyn và các thành phố đứng sau.
- Với câu (b), em bỏ các bản ghi có thành phố là Brooklyn. Em giữ hai phía còn lại.
- Sau đó em lựa chọn giữa quét và tìm các khoảng vừa xác định.

Cách này giải được vấn đề vì tên thành phố có thứ tự từ điển. Khác các ví dụ trước, em phải biến đổi điều kiện trước khi lựa chọn cách truy cập dữ liệu.

Em biết câu (b) thường được khuyên dùng quét. Vì sao phân bố của Brooklyn trên đĩa có thể làm thay đổi lựa chọn thì **không rút ra được từ trang chiếu** (`lec12-s06-05`).

### 1.3. Kể lại các công thức chính

#### a. Thời gian quét — `lec12-s06-02`, `lec12-s06-03b`

\[
T_{\text{quét}}=t_S+b_rt_T
\]

Nhờ đối chiếu với màu sắc và chú giải ở `lec12-s06-03b`, em hiểu được từng thành phần.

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
\qquad n\ge4,\quad N\ge2
\]

Từ câu hỏi tự kiểm tra, em suy đoán \(n\) là bậc cây, \(N\) là số khóa và \(h_i\) là số mức.

Với bậc sáu và 20 khóa, em lấy cơ số ba, tính lôgarit của 20 rồi làm tròn lên, được cận ba mức. Em dùng số mức để ước lượng công việc tìm kiếm.

Ý nghĩa của việc lấy nửa bậc cây, hai phép làm tròn, điều kiện áp dụng và việc có thực sự dựng được cây ba mức với 20 khóa hay không thì **không rút ra được từ trang chiếu** (`lec12-s06-01`, `lec12-s06-06`).

#### d. Tìm điểm bằng B+-Tree — `lec12-s06-01`, `lec12-s06-02`, `lec12-s06-03b`

\[
T=(h_i+1)(t_S+t_T)
\]

Em đọc một nút ở mỗi mức cây. Sau khi đến lá, em còn đọc thêm một khối chứa bản ghi. Nếu đệm rỗng và mỗi nút chiếm một khối, em nhân tổng số khối ấy với thời gian đọc riêng một khối.

Hình cây bốn mức và năm khối giúp em giải thích được số cộng một. Đây là công thức có liên hệ với hình vẽ rõ nhất trong mạch.

#### e. Tìm khoảng bằng B+-Tree — `lec12-s06-01`

\[
\le h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\quad\text{nút}
\]

Em nhận ra \(h_i\) liên quan đến đường đi trong cây, \(m\) liên quan đến số kết quả khớp và toàn bộ biểu thức cho một cận về số nút.

Mẫu số đo gì, vì sao phải chia và làm tròn, số cộng một dành cho nút nào, có tính các khối chứa bản ghi hay chưa thì **không rút ra được từ trang chiếu** (`lec12-s06-01`).

Đặc biệt, em chưa nối được biểu thức này với cách tính \(4+m\) ở `lec12-s06-03`.

#### f. Chèn vào B+-Tree — `lec12-s06-01`

\[
\text{Đọc }h_i,\qquad
\text{ghi}\le2h_i+1\text{ nút},\qquad n\ge3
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
\le |L_1|+|L_2|\text{ lần so}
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
&(4+m)\cdot4{,}1\le44\iff m\le6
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
100\cdot2(4+0{,}1)&=820<1\,000\text{ ms}
\end{aligned}
\]

Em cần xử lý 100 truy vấn trong một giây.

- Quét cần định vị một lần và truyền 400 khối cho mỗi truy vấn.
- Cây với đệm rỗng cần đọc năm khối cho mỗi truy vấn.
- Cây giữ ba mức trên trong bộ nhớ cần đọc hai khối cho mỗi truy vấn.

Em nhân thời gian của một truy vấn với 100 rồi đối chiếu với vạch một giây. Chỉ phương án thứ ba nằm dưới vạch.

Việc 100 truy vấn này có phải đều là truy vấn điểm lấy một bản ghi hay không và những chi phí khác của hệ thống đã được tính chưa thì **không rút ra được từ trang chiếu** (`lec12-s06-03b`).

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

**Bản chỉnh sửa đã giải quyết tốt một số vấn đề cụ thể về hình vẽ, đặc biệt ở `lec12-s06-03` và `lec12-s06-03b`. Ba đề xuất lớn nhất của lần trước vẫn chưa được thực hiện đầy đủ.**

Điểm tiến bộ đáng kể là sinh viên hiện có thể giải thích rõ hơn chi phí định vị, truyền khối và đường tìm kiếm qua một cây bốn mức. Tuy nhiên, phần lớn các thuật toán còn lại vẫn xuất hiện dưới dạng tên, điều kiện và kết quả.

### 2.1. Những đề xuất đã được thực hiện tốt

#### Đưa quét thành phương án so sánh chung — `lec12-s06-03`

**Mức độ thực hiện: Tốt.**

Lần trước, sơ đồ đặt trường hợp khớp nhiều và rải rác ngang hàng với các loại truy vấn. Bản hiện tại đã sửa cấu trúc này.

Sơ đồ có bốn nhánh tương ứng với bốn loại truy vấn. Dải nét đứt “so với quét” chạy dưới cả bốn nhánh.

Đây là thay đổi có ý nghĩa về mặt nhận thức. Sinh viên có thể hiểu rằng bất kỳ phương pháp nào được lựa chọn ban đầu cũng cần được so sánh với quét.

Phần còn thiếu là bước trung gian giữa chọn ứng viên và so sánh chi phí. Sinh viên vẫn cần trả lời câu hỏi phải đọc bao nhiêu khối và chúng nằm ở đâu.

#### Ghi tên các mức cây — `lec12-s06-03b`

**Mức độ thực hiện: Rất tốt.**

Ba ô trước đây còn trống đã được ghi rõ “gốc”, “nút trong”, “nút trong”.

Các dấu ngoặc chỉ bốn mức, năm khối và hai khối phối hợp tốt với khung nét đứt biểu diễn phần nằm trong bộ nhớ.

Sinh viên có thể dùng ngón tay lần theo hình và tự giải thích ba con số quan trọng. Đây chính là kiểu hình nên được nhân rộng trong mạch tổng kết.

#### Bổ sung chú giải màu cho mô hình I/O — `lec12-s06-03b`

**Mức độ thực hiện: Rất tốt tại trang này.**

Màu xanh biểu diễn định vị, màu cam biểu diễn truyền khối. Hai màu cũng xuất hiện trong các biểu thức số.

Lợi ích lớn nhất là sinh viên nhìn thấy vì sao phương án quét dành phần lớn thời gian cho truyền dữ liệu, còn hai phương án dùng cây dành phần lớn thời gian cho định vị.

So với lần trước, đây là cải thiện trực tiếp về khả năng đọc hiểu công thức.

#### Bỏ đánh số kép ở bài tập — `lec12-s06-04`

**Mức độ thực hiện: Hoàn thành.**

Hai câu đã được trình bày gọn bằng (a) và (b). Trang dễ đọc hơn, không còn hai hệ thống đánh số cùng lúc.

### 2.2. Những đề xuất mới được thực hiện một phần

#### Làm rõ giả thiết của ví dụ ngưỡng bảy bản ghi — `lec12-s06-03`

**Mức độ thực hiện: Một phần.**

Câu kết luận hiện ghi rõ 400 khối, cây bốn mức, đệm rỗng và bản ghi khớp đọc riêng. Điều này giúp giới hạn phạm vi áp dụng của kết luận.

Tuy nhiên, chưa có hình minh họa trường hợp nhiều bản ghi cùng nằm trong một khối. Sinh viên có thể nhắc lại giả thiết nhưng khó nhận biết lúc nào giả thiết đó không còn phù hợp.

#### Tổ chức sơ đồ lựa chọn thành hai tầng — `lec12-s06-03`

**Mức độ thực hiện: Khá.**

Tầng phân loại truy vấn đã rõ, bước so với quét cũng đã xuất hiện. Các giả thiết của băm được đặt ngay dưới nhánh tương ứng.

Phần ước lượng chi phí còn quá ngắn. Dải cuối ghi “so với quét — đọc liên tiếp” chưa cho biết sinh viên phải làm phép tính nào trước khi quyết định.

#### Cải thiện cách xuống dòng của phép phủ định — `lec12-s06-05`

**Mức độ thực hiện: Khá.**

Hai vế của phép hoặc đã được trình bày thành hai dòng có chủ đích, dễ phân biệt hơn một biểu thức dài bị ngắt giữa chừng.

Tuy nhiên, hai khoảng giá trị vẫn chỉ được mô tả bằng ký hiệu. Hình trục thứ tự và hai trường hợp phân bố dữ liệu chưa xuất hiện.

#### Giải thích nguồn gốc của các số hạng I/O — `lec12-s06-02`, `lec12-s06-03`, `lec12-s06-03b`

**Mức độ thực hiện: Một phần.**

Chú giải ở `lec12-s06-03b` đã giúp giải thích các số 4 và 0,1. Nhưng sinh viên vẫn gặp 4,1 và 44 ở `lec12-s06-03` trước khi có đủ thông tin tại chỗ để tự tính chúng.

### 2.3. Những đề xuất chưa thấy được thực hiện

- **`lec12-s06-00`** — Chưa đưa bài toán 400 khối lên đầu mạch. Bốn cụm từ cuối trang vẫn chưa trở thành một chuỗi câu hỏi dẫn dắt.
- **`lec12-s06-01`** — Chưa tách kết quả tra cứu khỏi kết quả về cấu trúc và cập nhật. Chưa bổ sung hình gợi nhớ cho tìm nhị phân, chiều cao cây, tìm khoảng, chèn và băm.
- **`lec12-s06-02`** — Chưa bổ sung cột thao tác chính, chưa tách chi phí CPU và I/O, chưa có hình bitmap và trộn danh sách.
- **`lec12-s06-03`** — Chưa tách bài toán ngưỡng khỏi sơ đồ lựa chọn. Chưa có đồ thị giao nhau giữa hai phương án.
- **`lec12-s06-03b`** — Chưa ghi tên phương án cạnh từng dòng công thức, chưa nêu rõ loại truy vấn và giới hạn của kết luận về thông lượng.
- **`lec12-s06-04`, `lec12-s06-05`** — Chưa có dãy thành phố minh họa và ví dụ so sánh hai phân bố Brooklyn.
- **`lec12-s06-06`** — Chưa có hình gợi ý, đáp án tự kiểm tra hoặc câu hỏi vận dụng về số bản ghi và số khối.
- **`lec12-s06-07`** — Chưa bổ sung mục tiêu năng lực cho từng nhóm bài tập.
- **`lec12-s06-08`** — Chưa nhóm tài liệu theo vấn đề cần ôn. Câu nối sang bài sau vẫn chỉ nêu tên chủ đề.

Về tổ chức toàn mạch, trình tự cơ bản vẫn là hai bảng lớn trước, ví dụ sau. Đề xuất chuyển sang trình tự đặt vấn đề, quan sát, tính toán, khái quát và vận dụng chưa được thực hiện.

---

## 3. Ba vấn đề cần ưu tiên sửa nhất

### 3.1. Sinh viên chưa phân biệt được số bản ghi và số khối phải đọc

**Trang liên quan — `lec12-s06-00`, `lec12-s06-01`, `lec12-s06-03`, `lec12-s06-05`.**

Đây vẫn là khoảng trống quan trọng nhất.

Sinh viên nhìn thấy \(m\) bản ghi khớp được cộng trực tiếp vào bốn mức cây. Dù trang đã ghi “bản ghi khớp đọc riêng”, người học vẫn chưa thấy hậu quả của việc thay đổi cách bố trí dữ liệu.

**Hình đề xuất**

Vẽ hai hàng, mỗi hàng có 12 khối dữ liệu. Mỗi khối chia thành bốn vị trí bản ghi. Trong cả hai hàng, tô đúng bảy vị trí.

- Hàng trên có bảy bản ghi khớp nằm trong hai khối.
- Hàng dưới có bảy bản ghi khớp nằm trong bảy khối khác nhau.
- Bên trái hai hàng đều ghi “7 bản ghi khớp”.
- Bên phải lần lượt ghi “2 khối cần đọc” và “7 khối cần đọc”.

Đặt thêm một cây bốn mức ở bên trái, dùng mũi tên nối từ lá đến các khối được tô.

Sau khi sinh viên đếm xong, mới giới thiệu \(d\) là số khối dữ liệu phải đọc thêm.

\[
T_{\text{chỉ mục}}\approx(h_i+d)(t_S+t_T)
\]

Giữ giả thiết mỗi khối được đọc riêng, các con trỏ cần thiết đã được tìm thấy và chưa tính chi phí duyệt thêm lá.

Với cùng bảy bản ghi khớp, ta có hai kết quả.

- Hai khối dữ liệu cần đọc, tổng thời gian là \(6\times4{,}1=24{,}6\) ms. Chọn cây.
- Bảy khối dữ liệu cần đọc, tổng thời gian là \(11\times4{,}1=45{,}1\) ms. Chọn quét.

Cả hai trường hợp đều so với 44 ms.

**Đây là ví dụ nên bổ sung đầu tiên.** Nó cho phép sinh viên tự phát hiện rằng cùng số lượng kết quả vẫn có thể dẫn đến hai lựa chọn khác nhau.

### 3.2. Sinh viên gặp kết luận trước khi hiểu bài toán

**Trang liên quan — `lec12-s06-00`, `lec12-s06-03`, `lec12-s06-03b`.**

Trang mở đầu hiện nói về giả thiết. Trang ngưỡng mở đầu bằng kết luận. Trang bộ đệm cũng công bố ngay phương án đáp ứng được mục tiêu.

Cả ba trang đều có thể tạo cơ hội cho sinh viên dự đoán.

Đề nghị thay nội dung chính của `lec12-s06-00` bằng câu hỏi sau.

> **Có B+-Tree rồi, tại sao đôi khi vẫn nên quét cả 400 khối?**

Bên dưới đặt hai phương án cạnh nhau.

- Bên trái là lưới 20 × 20 ô, một đường liên tục đi qua 400 khối.
- Bên phải là cây bốn mức, các mũi tên từ lá dẫn đến bảy khối nằm rải rác.
- Hai hình cùng ghi yêu cầu lấy bảy bản ghi.
- Chưa hiện thời gian và phương án thắng.

Dòng cuối trang nên trở thành một quy trình có hướng đi.

**Hỏi gì? → Khớp bao nhiêu bản ghi? → Đọc những khối nào? → Mất bao lâu?**

Khi đó, người học có một vấn đề cụ thể để mang theo trong suốt phần tổng kết.

### 3.3. Công thức vẫn xuất hiện nhiều hơn thao tác tạo ra công thức

**Trang liên quan — `lec12-s06-01`, `lec12-s06-02`.**

Hai bảng hiện giúp sinh viên đã hiểu bài tra lại kết quả. Sinh viên lần đầu học khó sử dụng chúng để dựng lại thuật toán.

Một phép thử đơn giản là che cột công thức và hỏi sinh viên có thể dùng hình cùng các cột còn lại để tự xây dựng lại công thức hay không.

Ở `lec12-s06-03b`, sinh viên có khả năng làm được điều này với số khối đọc của cây. Ở `lec12-s06-01` và `lec12-s06-02`, phần lớn kết quả chưa đạt được mức đó.

Mỗi phương pháp chỉ cần một hình nhỏ thể hiện thao tác quyết định, kèm một câu giải thích vì sao thao tác ấy làm giảm công việc hoặc bảo đảm kết quả đúng.

---

## 4. Góp ý cụ thể về cách trình bày từng trang

### `lec12-s06-00` — Phân biệt dùng được và đáng dùng

Câu mở đầu hiện tại nhấn mạnh đúng vai trò của giả thiết, nhưng chưa thể hiện rõ hai quyết định khác nhau.

Đề nghị sau câu hỏi 400 khối, dùng hai câu sau làm khung tổng kết.

> 1. Những cấu trúc nào trả lời đúng truy vấn này?
> 2. Trong những cách đó, cách nào có chi phí thấp nhất?

Đến cuối mạch, quay lại hai câu này để sinh viên tự trả lời bằng ví dụ Brooklyn.

### `lec12-s06-01` — Biến bảng công thức thành bảng gợi nhớ

Dòng “B+-Tree: điểm; khoảng” đang ghép thời gian tìm điểm với số nút khi tìm khoảng. Hai kết quả có đơn vị và phạm vi tính khác nhau.

Nên tách thành hai dòng và phân nhóm toàn bảng.

- Nhóm tra cứu gồm tìm nhị phân, tìm điểm, tìm khoảng, bitmap, trộn danh sách.
- Nhóm cấu trúc và cập nhật gồm chiều cao cây, chèn, số mục trỏ tới thùng băm.

Đổi tiêu đề cột cuối thành **“Đang đếm gì? Kết quả bao nhiêu?”**. Đặt đơn vị ngay sát từng kết quả.

Các hình dưới đây có thể hiện lần lượt trước khi quay về bảng tổng hợp.

#### Tìm nhị phân

Vẽ 16 khối có khóa tăng dần. Khoanh khối giữa, so sánh với khóa cần tìm, làm mờ nửa chắc chắn không chứa khóa.

Hiện dãy số khối còn phải xét.

\[
16\rightarrow8\rightarrow4\rightarrow2\rightarrow1
\]

Sau đó đánh dấu lần kiểm tra khối cuối cùng.

Sinh viên nhìn thấy lý do của cơ số hai và số cộng một.

#### Chiều cao B+-Tree

Dùng luôn ví dụ bậc sáu, 20 khóa của `lec12-s06-06`.

Vẽ cây ba mức, gốc có hai con, mỗi nút trong có ba lá. Sáu lá lần lượt chứa 3, 3, 4, 3, 3, 4 khóa.

Ghi số khóa tối thiểu tại mỗi lá và số con tối thiểu của nút trong khác gốc theo quy ước của bài.

Hình này hoàn thành hai việc. Nó giúp sinh viên hiểu nguồn gốc của cơ số trong công thức và cho thấy cận ba mức thực sự đạt được với ví dụ đang xét.

#### Chèn vào B+-Tree

Dùng ba trạng thái của cùng một cây.

1. Tô đường đi từ gốc tới lá cần chèn.
2. Chèn vào lá đầy, tách thành hai lá và cập nhật khóa phân cách ở cha.
3. Minh họa trường hợp việc tách lan lên gốc và tạo gốc mới.

Gắn ba nhãn cạnh hình.

- Mỗi mức đọc một nút.
- Khi tách có thể ghi hai nút tại một mức.
- Tạo gốc mới có thể cần ghi thêm một nút.

Khi đó, sinh viên có thể kể lại nguồn gốc của \(2h_i+1\).

#### Tìm khoảng bằng B+-Tree

Vẽ bốn lá liên kết với nhau, mỗi lá có các khóa tăng dần. Chọn một khoảng bắt đầu giữa lá thứ nhất và kết thúc giữa lá thứ tư.

Dùng ba loại mũi tên.

- Mũi tên dọc từ gốc đến lá đầu tiên.
- Mũi tên ngang đi qua các lá liên tiếp.
- Mũi tên từ các mục ở lá đến khối chứa bản ghi.

Ghi rõ phần nào đếm nút chỉ mục và phần nào đếm khối dữ liệu.

Đặt chú thích \(\lceil(n-1)/2\rceil\) cạnh lá để chỉ số khóa tối thiểu trong một lá không phải gốc theo quy ước của bài. Đánh dấu hai lá biên để giải thích vì sao chúng có thể chỉ chứa một phần kết quả của khoảng.

Đây là hình cần thiết để nối công thức tìm khoảng ở `lec12-s06-01` với mô hình đọc dữ liệu ở `lec12-s06-03`.

#### Băm mở rộng

Vẽ bảng tám địa chỉ từ `000` đến `111`. Dùng ví dụ xét các bit đầu, cho bốn địa chỉ `000`, `001`, `010`, `011` cùng trỏ tới một thùng.

Ghi \(g=3\) cạnh bảng và \(g_j=1\) cạnh thùng. Tô đậm bit đầu đã cố định, làm nhạt hai bit còn tự do.

\[
2^{3-1}=4
\]

Sau đó cho thùng đầy, tách thành hai thùng và phân lại các mũi tên theo bit tiếp theo. Nếu muốn nhắc trường hợp phải tăng kích thước bảng, dùng thêm một trạng thái khi độ sâu cục bộ đã bằng độ sâu toàn cục.

Sinh viên có thể vừa giải thích số con trỏ, vừa nhớ lại ý nghĩa của chữ “mở rộng”.

### `lec12-s06-02` — So sánh những đại lượng cùng loại

Cột “Bảo đảm” hiện chứa nhiều loại thông tin.

- “Mọi tệp” là phạm vi áp dụng.
- “Cân bằng” là tính chất cấu trúc.
- “Tra 1 thùng” là lượng công việc.
- “Tăng nghiêm ngặt” là giả thiết đầu vào.

Đặc biệt, “tăng nghiêm ngặt” nằm ở cột giả thiết trong `lec12-s06-01` nhưng lại chuyển sang cột bảo đảm ở `lec12-s06-02`. Điều này dễ làm sinh viên nhầm vai trò của điều kiện.

Nên dùng năm cột thống nhất gồm **Phương pháp**, **Truy vấn phù hợp**, **Thao tác chính**, **Khối phải đọc**, **Giả thiết để có lợi**.

Tách số phép toán CPU của bitmap và số phép so sánh của trộn danh sách thành một vùng riêng. Sinh viên cần biết rằng số phép toán trên từ máy chưa thể so trực tiếp với thời gian tính bằng mili giây.

#### Hình bitmap đề xuất

Dùng tám bản ghi đánh số từ 1 đến 8.

```text
Bản ghi       1 2 3 4 5 6 7 8
Điều kiện A   1 0 1 1 0 0 1 0
Điều kiện B   0 1 1 0 1 0 1 0
A AND B       0 0 1 0 0 0 1 0
```

Tô màu cột 3 và 7. Ghi chú mỗi cột ứng với cùng một bản ghi trong cả hai dãy.

Đặt dấu ngoặc quanh từng nhóm bốn bit, giả sử một từ máy trong hình xử lý được bốn bit. Tám bit cần hai nhóm.

Lúc này mới đưa công thức \(\lceil n_r/w\rceil\), giải thích \(n_r\) là số vị trí cần biểu diễn và \(w\) là số bit xử lý trong một từ máy. Nếu nhóm cuối chưa đầy, vẫn cần xử lý thêm một nhóm.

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

Yêu cầu sinh viên giải thích vì sao có thể bỏ qua phần tử nhỏ hơn. Do danh sách còn lại đã đi đến một giá trị lớn hơn và tiếp tục tăng, phần tử nhỏ hơn không thể xuất hiện ở phía sau danh sách đó.

Đây cũng là trực giác của cận \(|L_1|+|L_2|\), vì mỗi lần so sánh làm ít nhất một con trỏ tiến lên.

### `lec12-s06-03` — Tách bài toán ngưỡng và sơ đồ lựa chọn

Nửa trên của trang đang giải một bài toán định lượng. Nửa dưới đang tổng kết cách chọn cấu trúc. Cả hai nội dung đều quan trọng, nhưng hình phía dưới hiện khá nhỏ so với khoảng trống ngang của trang.

Đề nghị tách thành hai trang hoặc hai trạng thái trình chiếu độc lập.

#### Trạng thái thứ nhất. Khi nào quét nhanh hơn?

Trước hết, đặt ngay trên trang hai phép tính tạo ra các đại lượng cần dùng.

\[
\underbrace{4}_{\text{định vị}}
+\underbrace{400\times0{,}1}_{\text{truyền 400 khối}}
=44\text{ ms}
\]

\[
\underbrace{4}_{\text{định vị}}
+\underbrace{0{,}1}_{\text{truyền một khối}}
=4{,}1\text{ ms}
\]

Dùng màu xanh và cam đã có ở `lec12-s06-03b`.

Bổ sung một đồ thị.

- Trục ngang là số khối dữ liệu cần đọc riêng, từ 0 đến 12.
- Trục đứng là thời gian đọc đĩa tính bằng ms.
- Đường ngang biểu diễn quét tại 44 ms.
- Đường xiên biểu diễn cây, bắt đầu tại 16,4 ms và tăng 4,1 ms sau mỗi khối.
- Đánh dấu hai điểm \((6;41)\) và \((7;45{,}1)\).
- Đánh dấu giao điểm xấp xỉ 6,73.

Trình tự bấm nên cho sinh viên thấy đường quét trước, sau đó thấy chi phí cố định của cây, rồi lần lượt thêm từng khối dữ liệu.

Dừng ở hai điểm 6 và 7 để sinh viên dự đoán. Cuối cùng mới hiện bất phương trình.

\[
(4+d)\cdot4{,}1\le44
\iff d\le6,\qquad d\in\mathbb Z_{\ge0}.
\]

Sau đó mới quay về trường hợp riêng \(d=m\) đang dùng trong bài.

#### Trạng thái thứ hai. Chọn cấu trúc tra cứu

Giữ bốn nhánh của sơ đồ đã chỉnh sửa, phóng lớn chúng và thêm một tầng chung.

> Mỗi phương án cần đọc bao nhiêu nút chỉ mục, bao nhiêu khối dữ liệu? Các khối đó có được đọc liên tiếp không?

Từ câu hỏi này, dẫn tới ô cuối.

> Ước lượng thời gian và so với quét.

Nên bổ sung tìm nhị phân vào nhánh tìm một khóa với điều kiện tệp đã xếp theo khóa, để phương pháp này không biến mất khi chuyển từ bảng so sánh sang sơ đồ quyết định.

### `lec12-s06-03b` — Giữ hình hiện có, hoàn thiện cách diễn giải

Đây là trang tốt nhất của mạch sau chỉnh sửa.

Nên giữ nguyên ba thanh ngang, vạch một giây, phần vượt gạch chéo, khung bộ nhớ và đường đi qua năm ô.

Có bốn điều chỉnh nhỏ nhưng đáng làm.

1. Đổi tiêu đề ban đầu thành **“Làm thế nào để xử lý 100 truy vấn điểm trong một giây?”**
2. Ghi rõ mỗi truy vấn lấy một bản ghi, dùng mô hình đọc đĩa tuần tự theo thời gian và chưa tính các chi phí khác.
3. Ghi nhãn “Quét”, “Cây, đệm rỗng”, “Cây, giữ ba mức” ngay bên cạnh từng dòng công thức.
4. Hiện kết luận sau khi sinh viên so sánh ba thanh.

Nên bổ sung một dòng nhận xét định lượng.

> Giữ ba mức trên giúp tránh 300 lần đọc khối trong 100 truy vấn, tiết kiệm 1.230 ms.

Cần thu hẹp kết luận của tiêu đề hiện tại. Tổng thời gian đọc đĩa 820 ms cho thấy phương án này nằm trong ngân sách I/O một giây của ví dụ. Hệ thống còn 180 ms cho những chi phí khác nếu xử lý tuần tự. Chỉ từ biểu đồ này chưa thể bảo đảm thông lượng thực tế của toàn hệ thống.

#### Một câu hỏi nối hai trang rất đáng bổ sung

**`lec12-s06-03`, `lec12-s06-03b`**

> Nếu vẫn cần lấy bảy bản ghi nằm trên bảy khối riêng, nhưng ba mức trên đã ở trong bộ nhớ, em còn chọn quét không?

Theo cùng mô hình đơn giản của ví dụ, giả sử chỉ cần đọc một lá và bảy khối dữ liệu, ta có

\[
(1+7)\times4{,}1=32{,}8\text{ ms}<44\text{ ms}.
\]

Sinh viên sẽ thấy lựa chọn đảo chiều ngay trên cùng một bài toán. Câu hỏi này còn giúp ngăn việc học thuộc ngưỡng bảy như một quy tắc cố định.

### `lec12-s06-04` — Cho sinh viên tự thực hiện phép phủ định

Đề bài đã đủ thông tin về quan hệ, khóa chính, chỉ mục và thứ tự từ điển. Khoảng trống phía dưới rất thích hợp để thêm một hình.

Vẽ sáu ô theo thứ tự sau.

```text
Albany   Boston   Brooklyn   Brooklyn   Chicago   Denver
```

Hai ô Brooklyn được đặt sát nhau và có đường viền chung.

Yêu cầu sinh viên làm ba việc.

1. Tô những ô thỏa điều kiện bên trong dấu phủ định.
2. Đảo phần được tô.
3. Đếm số đoạn liên tiếp còn lại.

Với câu (a), sinh viên sẽ tự thấy một đoạn gồm bốn ô cuối. Với câu (b), sinh viên thấy hai đoạn, mỗi đoạn gồm hai ô.

Hai bản ghi Brooklyn còn giúp nhấn mạnh rằng một giá trị khóa tìm kiếm có thể tương ứng với nhiều bản ghi.

### `lec12-s06-05` — Giải thích vì sao lựa chọn phụ thuộc phân bố dữ liệu

Giữ kết quả biến đổi logic, nhưng đặt cạnh nó hai hình trục thứ tự dùng lại dãy thành phố ở trang trước.

- Câu (a) tô từ Brooklyn trở đi, lấy cả mốc Brooklyn.
- Câu (b) tô hai phía và để trống toàn bộ nhóm Brooklyn.

Sau đó đưa hai hình mới biểu diễn cùng một truy vấn trên hai phân bố dữ liệu khác nhau.

**Trường hợp thứ nhất.** Tệp gồm 100 khối, Brooklyn chỉ chiếm hai khối, 98 khối còn lại chứa các thành phố cần lấy.

**Trường hợp thứ hai.** Tệp gồm 100 khối được phân cụm theo thành phố, Brooklyn chiếm 90 khối liên tiếp ở giữa. Mười khối cần lấy nằm ở hai đầu.

Dùng cùng một thang hình, tô các khối cần lấy và làm mờ các khối có thể bỏ qua.

Các số liệu này là ví dụ minh họa đề xuất. Chúng giúp giải thích câu “thường quét” và cho thấy cần tính thêm chi phí tìm các đoạn bằng chỉ mục trước khi kết luận.

Câu cuối trang nên sửa thành:

> Với câu (b), hãy ước lượng số khối chứa các thành phố khác Brooklyn. Nếu cần đọc gần hết tệp, quét thường có lợi. Nếu phần cần lấy nằm trong ít khối, hãy tính chi phí tìm hai khoảng và so với quét.

Điểm quan trọng là không biến điều kiện “chỉ mục phân cụm và Brooklyn chiếm nhiều khối” thành ngoại lệ duy nhất. Nếu số bản ghi còn lại cực ít, chỉ mục không phân cụm cũng có thể đáng cân nhắc.

### `lec12-s06-06` — Biến câu hỏi thành hoạt động tự kiểm tra được

Ba câu hỏi hiện tại được lựa chọn tốt, nhưng sinh viên tự học không có cách kiểm tra lời giải ngay trong mạch.

Nên cho mỗi câu một lượt hiện gợi ý và một lượt hiện đáp án.

#### Câu 1. Vì sao tối đa chín khối?

Hiện dãy số khối tối đa còn phải xét.

\[
400\rightarrow200\rightarrow100\rightarrow50
\rightarrow25\rightarrow12\rightarrow6\rightarrow3\rightarrow1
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

#### Câu 4 nên bổ sung

> Cùng có bảy bản ghi khớp. Truy vấn thứ nhất cần đọc thêm hai khối dữ liệu, truy vấn thứ hai cần đọc thêm bảy khối. Với cây bốn mức và đệm rỗng, em chọn cách nào trong từng trường hợp?

Câu này kiểm tra trực tiếp năng lực lựa chọn phương pháp, cũng là mục tiêu trung tâm của phần tổng kết.

### `lec12-s06-07` — Giúp sinh viên biết nên ôn từ đâu

Giữ cách phân nhóm bài tập hiện có. Có thể thêm một cột ngắn ghi năng lực cần đạt.

- **Mô hình I/O** — Tính được chi phí đọc liên tiếp và đọc riêng.
- **B+-Tree** — Vẽ được đường tìm, chuỗi lá và các nút thay đổi khi chèn.
- **Băm mở rộng** — Giải thích được số địa chỉ cùng trỏ tới một thùng.
- **Bitmap và chỉ mục đảo** — Thực hiện được phép toán trên bit và trộn hai danh sách.
- **Chọn cấu trúc** — So sánh được chi phí và nêu rõ giả thiết.

Nên phân biệt trực quan các bài đã làm trên lớp với các bài cần tự làm, chẳng hạn bằng một ký hiệu thống nhất.

Bảng này sẽ trở thành công cụ giúp sinh viên quyết định nên luyện phần nào sau khi trả lời sai câu hỏi tự kiểm tra.

### `lec12-s06-08` — Kết thúc bằng câu hỏi nối sang bài sau

Danh mục hiện đã ghi rõ tác giả, ấn bản và phạm vi đọc. Tuy nhiên, dãy số mục khá dài, khó sử dụng khi sinh viên muốn ôn một khái niệm cụ thể.

Nên nhóm các mục đọc theo chủ đề, chẳng hạn lưu trữ và chi phí I/O, chỉ mục có thứ tự, băm, xử lý truy vấn và cấu trúc cây. Có thể giữ trích dẫn đầy đủ trong ghi chú bài giảng.

Dòng giới thiệu bài 13 nên phát triển thành một câu hỏi chuyển tiếp.

> Hôm nay, ta tìm cách giảm số khối phải đọc để lấy dữ liệu. Khi dữ liệu lớn đến mức không thể đưa hết vào bộ nhớ, ta sẽ sắp xếp và kết nối chúng như thế nào để vẫn tiết kiệm I/O?

Câu này giúp sinh viên nhận ra bài tiếp theo tiếp tục giải quyết vấn đề chi phí đã gặp trong bài 12.

---

## 5. Đề xuất tổ chức lại mạch với ít thay đổi nhất

Không nhất thiết phải tăng số trang đáng kể. Có thể giữ 10 vị trí trình chiếu hiện có, thay đổi thứ tự và dùng các lượt hiện nội dung có chủ đích.

1. **Đặt vấn đề** — `lec12-s06-00`. Có chỉ mục rồi, vì sao vẫn phải quét 400 khối?
2. **Hiểu chi phí đọc đĩa** — Phần đầu của `lec12-s06-03b`. Định vị, truyền khối, đọc liên tiếp và đọc riêng.
3. **Đếm khối và tìm ngưỡng** — `lec12-s06-03`. So sánh hai cách bố trí bảy bản ghi, sau đó hiện đồ thị ngưỡng.
4. **Thay đổi giả thiết bộ nhớ** — `lec12-s06-03b`. Quay lại ví dụ bảy bản ghi rồi xét mục tiêu 100 truy vấn mỗi giây.
5. **Nhớ lại thao tác của từng phương pháp** — `lec12-s06-02`. Cho hiện lần lượt các hình gợi nhớ rồi tổng hợp bằng bảng.
6. **Khái quát cách chọn và kết quả cần nhớ** — Sơ đồ của `lec12-s06-03` kết hợp bảng `lec12-s06-01`, trình bày ở các trạng thái riêng.
7. **Vận dụng** — `lec12-s06-04`. Tự tô các khoảng thỏa điều kiện phủ định.
8. **Giải thích lựa chọn** — `lec12-s06-05`. So sánh hai phân bố Brooklyn.
9. **Tự kiểm tra** — `lec12-s06-06`. Trả lời, xem gợi ý, đối chiếu đáp án.
10. **Tiếp tục tự học** — `lec12-s06-07`, `lec12-s06-08`. Có thể giữ thành hai trang nếu cần bảo đảm cỡ chữ.

Nếu có thể tăng số trang, nên dành riêng một trang cho mô hình I/O và một trang cho các hình gợi nhớ thuật toán. Việc tách này có giá trị hơn việc thu nhỏ thêm chữ trong hai bảng hiện tại.

### Những thay đổi nên làm ngay

Nếu chỉ có thời gian thực hiện bốn việc, tôi đề nghị theo thứ tự sau.

1. **`lec12-s06-03`** — Thêm hình bảy bản ghi nằm trong hai khối và bảy khối. Đây là thay đổi quan trọng nhất về nhận thức.
2. **`lec12-s06-00`, `lec12-s06-03`, `lec12-s06-03b`** — Đưa câu hỏi 400 khối lên đầu, giải thích 4,1 ms và 44 ms trước khi sử dụng.
3. **`lec12-s06-01`, `lec12-s06-02`** — Bổ sung hình thao tác cho các thuật toán, tách đơn vị CPU và I/O.
4. **`lec12-s06-05`, `lec12-s06-06`** — Cho sinh viên tự dự đoán, xem phản ví dụ và tự kiểm tra lời giải.

## 6. Đánh giá và chấm điểm sau chỉnh sửa

Bản hiện tại có tiến bộ rõ nhất ở **trực quan hóa** và **liên kết ví dụ–toán**. Việc bổ sung tên nút, chú giải màu và sửa sơ đồ lựa chọn đã giúp sinh viên giải thích được nhiều hơn từ chính mặt trang.

Mức cải thiện về **hiểu trực quan thuật toán** còn hạn chế. Ngoài đường tìm điểm của B+-Tree và tác dụng của bộ đệm, người học vẫn khó tái hiện cách chạy của phần lớn phương pháp. Hai bảng tổng kết chưa giúp sinh viên tự giải thích nguồn gốc nhiều cận toán học.

So với lần trước, tôi giữ nguyên điểm mạch dẫn dắt và cân bằng trực giác–chứng minh vì trình tự trình bày cùng các khoảng trống về lập luận cơ bản chưa thay đổi.

**Điểm dưới đây dành cho bản sau chỉnh sửa, theo khả năng tự học từ mặt trang.**

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

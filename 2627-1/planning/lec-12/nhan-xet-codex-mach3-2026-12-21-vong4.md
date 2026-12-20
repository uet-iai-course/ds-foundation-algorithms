# Nhận xét của Codex: mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fc891df`; 14 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach3-2026-12-21-vong3.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục có thứ tự và B+-Tree" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa – Mạch 3. Chỉ mục có thứ tự và B+-Tree

Báo cáo dựa trên 14 ảnh đính kèm, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên tôi đánh giá trạng thái cuối của từng trang. Những lượt bấm được mô tả dưới đây là phương án đề xuất.

# I. Kể lại như sinh viên

## 1. Ý đồ của phần này

Khi dữ liệu rất lớn, ngay cả chỉ mục cũng có thể chiếm nhiều khối, khiến việc tìm kiếm phải đọc nhiều lần. Em muốn tìm được một khóa hoặc một khoảng khóa với ít lần đọc, đồng thời vẫn giữ được đường tìm ngắn khi chèn thêm dữ liệu. Phần này đi từ chỉ mục nhiều mức đến B+-Tree, giải thích vì sao cây có ít mức, cách tìm kiếm, tính chi phí và cách tách nút để duy trì sự cân bằng.

Tuy nhiên, vì sao chỉ mục nhiều mức đang tìm được trong ba lần đọc lại khó duy trì khi chèn, và khó khăn ấy dẫn đến các quy tắc của B+-Tree như thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-00`, `lec12-s03-01`, `lec12-s03-02`).

## 2. Các phương pháp và thuật toán

### 2.1. Tìm trên chỉ mục dày

`lec12-s03-01`

**Ý tưởng.** Mỗi lần tìm, em thu hẹp vùng còn phải xét xuống khoảng một nửa.

Em thấy chỉ mục dày có mười nghìn khối. Sau lần xét đầu tiên còn khoảng năm nghìn khối, rồi tiếp tục thu hẹp cho đến khi chỉ còn một khối. Dãy số trên trang cho biết quá trình này có thể cần mười bốn lần đọc.

Em hiểu rằng việc liên tục loại bớt một nửa giúp tìm kiếm nhanh hơn nhiều so với đọc lần lượt tất cả các khối.

Chỉ mục dày chứa những mục gì, mỗi lần em đọc khối nào, dựa vào khóa nào trong khối để quyết định bỏ nửa trái hay nửa phải — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.2. Chỉ mục thưa và chỉ mục nhiều mức

`lec12-s03-01`

**Ý tưởng.** Dùng một chỉ mục nhỏ hơn để chỉ đường đến đúng khối của mức dưới.

Em tìm mã 58583 như sau.

1. Xem bốn mốc 10101, 22222, 45565 và 76766.
2. Chọn 45565 vì đây là mốc lớn nhất chưa vượt quá mã cần tìm.
3. Theo con trỏ đến khối số 3.
4. Tìm thấy 58583 trong khối này.

Cách làm đúng vì tệp được xếp theo mã. Mã cần tìm đã qua mốc 45565 nhưng chưa đến mốc 76766.

Nếu chỉ mục vẫn còn lớn, em lập thêm một chỉ mục thưa ở phía trên. Em lặp lại cho đến khi mức trên cùng chỉ chiếm một khối.

Khi tra cứu, mỗi mức em chỉ cần đọc một khối. Trong ví dụ, em đọc ba khối chỉ mục thay cho mười bốn lần đọc ở cách trước. Cả hai con số đều chưa tính lần đọc dữ liệu.

Khi chèn một mã vào khối đã đầy, tại sao có thể phải sửa cả những mức phía trên — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.3. Tổ chức chỉ mục bằng B+-Tree

`lec12-s03-02`, `lec12-s03-03`

**Ý tưởng.** Tổ chức chỉ mục thành một cây nhiều nhánh, giới hạn sức chứa của từng nút và giữ mọi lá ở cùng một mức.

Em đọc cây giảng viên như sau.

1. Gốc Mozart chia các tên thành hai nhóm.
2. Nút Einstein, Gold chia nhóm bên trái thành ba nhóm nhỏ hơn.
3. Nút Srinivasan chia nhóm bên phải thành hai nhóm nhỏ hơn.
4. Mười hai tên nằm trong năm lá ở mức cuối.
5. Các lá nối với nhau theo thứ tự tên.
6. Từ tên ở lá, em có thể theo con trỏ đến khối dữ liệu chứa bản ghi.

Một nút có thể chỉ đường đến nhiều nhánh nên cây có thể quản lý nhiều tên mà chỉ cần ít mức. Mọi lá cùng mức nên đường từ gốc đến bất kỳ lá nào cũng dài như nhau.

So với chỉ mục nhiều mức vừa học, B+-Tree có thêm quy định về số con, số khóa và độ đầy của nút.

Em biết các tên ở lá phải khác nhau. Một tên như Gold vẫn có thể xuất hiện thêm ở nút trong.

Em còn thiếu hai điều.

- Quy tắc tổng quát để xác định giá trị của từng mốc từ các cây con bên dưới — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).
- Vì sao lại chọn giới hạn đầy tối thiểu khoảng một nửa và giới hạn đó liên quan thế nào đến việc tách nút — **không rút ra được từ trang chiếu** (`lec12-s03-02`).

### 2.4. Tìm một khóa

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Mỗi lần đọc một nút, em chỉ đi tiếp theo nhánh còn có khả năng chứa khóa cần tìm.

Em tìm Katz như sau.

1. Đọc gốc Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Đọc nút Einstein, Gold. Katz đứng sau Gold nên chọn nhánh cuối của nút này.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Theo con trỏ của Katz đến khối dữ liệu số 3.

Nếu tới lá mà không thấy tên cần tìm thì em báo không có.

Cách này đúng vì sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn nằm trong cây con được chọn. Các nhánh đã bỏ qua không thể chứa Katz.

So với tìm nhị phân, một lần đọc nút có thể chia vùng tìm kiếm thành nhiều phần hơn.

Em kể lại được đầy đủ ví dụ Katz khi ghép ba trang trên. Riêng trang mang tiêu đề thuật toán tìm lại đang minh họa một truy vấn khoảng.

### 2.5. Tìm một khoảng khóa

`lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Tìm nơi bắt đầu một lần, sau đó đi ngang qua những lá liên tiếp để lấy các khóa thuộc khoảng.

Với khoảng từ El Said đến Kim, em thực hiện như sau.

1. Từ gốc, tìm đến lá chứa El Said.
2. Bỏ qua Einstein và lấy El Said.
3. Sang lá kế tiếp, lấy Gold, Katz và Kim.
4. Sang lá tiếp theo, gặp Mozart đã vượt Kim nên dừng.

Em thu được bốn tên.

Cách làm có tác dụng vì các lá nối với nhau theo thứ tự khóa. Khi đã gặp một tên vượt giới hạn trên thì những tên tiếp theo cũng sẽ vượt giới hạn đó.

So với tìm riêng từng tên, em tránh được việc quay lại gốc nhiều lần.

Em còn hai thắc mắc.

- Nếu tên ở đầu trái của khoảng không tồn tại, em bắt đầu lấy kết quả từ đâu — **không rút ra được từ trang chiếu** (`lec12-s03-06`).
- Khi đã lấy được Kim và biết các khóa ở lá đôi một khác nhau, vì sao em vẫn đọc thêm lá Mozart — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

### 2.6. Lấy bản ghi bằng chỉ mục phân cụm và không phân cụm

`lec12-s03-08`

**Ý tưởng.** Sau khi tìm được các khóa, chi phí lấy bản ghi phụ thuộc vào cách bố trí chúng trong tệp dữ liệu.

Nếu tệp được xếp theo khóa, những bản ghi cần lấy có thể nằm gần nhau. Em đọc nhóm khối chứa các bản ghi đó.

Nếu tệp được xếp theo thứ tự khác, em có thể phải theo từng con trỏ đến những khối nằm rải rác.

Hai cách bố trí cho cùng kết quả truy vấn nhưng có thể cần số lần đọc và thời gian khác nhau.

Bốn tên vừa tìm được nằm trong những khối dữ liệu nào, cách xác định số khối cần đọc và điều kiện để trường hợp phân cụm chỉ chịu một lần chi phí ban đầu — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 2.7. Chèn khóa và tách lá

`lec12-s03-09`, `lec12-s03-10`

**Ý tưởng.** Khi một lá hết chỗ, chia nó thành hai lá cùng mức và bổ sung một mốc ở cha để tìm được lá mới.

Em chèn Adams như sau.

1. Tìm đến lá đầu chứa Brandt, Califieri và Crick.
2. Đặt Adams vào đầu lá theo thứ tự tên.
3. Lá có bốn tên, vượt sức chứa ba tên.
4. Giữ Adams và Brandt ở lá cũ.
5. Đưa Califieri và Crick sang lá mới bên phải.
6. Nối lá mới vào dãy lá.
7. Chép Califieri lên cha và thêm đường dẫn đến lá mới.
8. Cha có bốn con, vẫn vừa chỗ nên dừng.

Em hiểu rằng Califieri ở cha giúp chỉ đường, còn Califieri ở lá dùng để trỏ đến bản ghi. Vì thế, sau khi chép lên cha, Califieri vẫn cần được giữ ở lá.

Nếu chèn vào một lá vẫn còn chỗ, em có thể dừng ngay sau khi chèn.

Khác với tìm kiếm, thao tác chèn có thể phải đi ngược lên để sửa nút cha.

### 2.8. Tách nút trong và tạo gốc mới

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`, `lec12-s03-13`

**Ý tưởng.** Nếu việc thêm một lá làm cha hết chỗ, tiếp tục chia các con của cha thành hai nhóm rồi chuyển mốc phân cách lên mức trên.

Em chèn Lamport vào cây đã có Adams.

1. Tìm đến lá Gold, Katz, Kim.
2. Thêm Lamport vào cuối lá.
3. Chia thành hai lá Gold, Katz và Kim, Lamport.
4. Chép Kim lên cha.
5. Cha có năm con, vượt sức chứa bốn con.
6. Chia năm con thành nhóm ba con và nhóm hai con.
7. Chuyển Gold lên gốc để phân cách hai nhóm.
8. Gốc trở thành Gold, Mozart.

Vậy đáp án là **Gold**.

Em thấy Kim vẫn ở lá và xuất hiện ở nút trong. Gold rời nút trong cũ để lên gốc, còn tên Gold ở lá vẫn được giữ lại.

Nếu nút vừa tách là gốc, em tạo gốc mới có hai con. Nếu chưa phải gốc, em đưa mốc và con trỏ lên cha, kiểm tra cha có tràn không rồi tiếp tục nếu cần.

Nhờ lưu đồ, em hiểu rằng ngay cả khi cây ban đầu chỉ có một lá, em cũng kiểm tra xem lá vừa tách có phải gốc trước khi tìm cha.

Em vẫn chưa giải thích trọn vẹn được hai chi tiết.

- Vì sao Gold không còn cần thiết làm mốc bên trong hai nút mới sau khi tách — **không rút ra được từ trang chiếu** (`lec12-s03-12`).
- Những con trỏ lá cụ thể nào cần đổi để giữ đường quét ngang sau khi tách — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`).

## 3. Kể lại các công thức chính bằng lời

### 3.1. Số khối của chỉ mục nhiều mức

`lec12-s03-01`

\[
\lfloor\log_2 10\,000\rfloor+1=14>3
\]

Em hiểu các con số trên trang như sau.

- Một triệu là số bản ghi.
- Một trăm là số mục chứa trong một khối chỉ mục.
- Nếu mỗi bản ghi có một mục thì cần 10.000 khối chỉ mục dày.
- Mỗi khối bên dưới có một mục chỉ đường ở trên, nên mức tiếp theo cần 100 khối.
- Một khối trên cùng đủ để chỉ đường đến 100 khối đó.

Em dùng kết quả để biết một đường tìm qua ba mức cần đọc ba khối chỉ mục.

Ở vế trái, logarit cơ số hai gắn với quá trình chia đôi. Dãy từ 10.000 xuống 5.000 rồi đến 1 giúp em hình dung số khối còn phải xét sau từng lần thu hẹp. Lấy phần nguyên rồi cộng một cho kết quả 14, tính cả lần xét khối cuối cùng.

Trang đã cho em biết hai phía đều chưa tính khối dữ liệu.

Mười bốn là số lần đọc luôn xảy ra hay số lần đọc trong trường hợp xấu nhất — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 3.2. Sức chứa của nút và chiều cao cây

`lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là số con tối đa của một nút trong.

- \(n-1\) là số khóa tối đa của một lá.
- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu của lá khác gốc, bằng một nửa sức chứa làm tròn lên.
- \(\lceil n/2\rceil\) là số con tối thiểu của nút trong khác gốc.
- Nếu gốc là lá, nó có thể chứa từ không đến \(n-1\) khóa.
- Nếu gốc là nút trong, nó phải có từ hai đến \(n\) con.

Với bậc 4, một lá thông thường có hai hoặc ba khóa, một nút trong có từ hai đến bốn con.

Em dùng những số này để phát hiện nút tràn và kiểm tra xem hai nút sau khi tách có hợp lệ không.

\(h_i\) là số mức của cây chỉ mục, tính gốc là mức một và tính cả mức lá. Cây giảng viên có ba mức.

### 3.3. Khoảng khóa và quy tắc chọn con

`lec12-s03-02`, `lec12-s03-06`

\[
K_{j-1}\le v<K_j,\qquad
K_0=-\infty,\quad K_p=+\infty
\]

- \(v\) là khóa cần tìm.
- \(p\) là số con của nút đang xét.
- \(P_j\) là con trỏ đến cây con thứ \(j\).
- Hai mốc \(K_{j-1}\) và \(K_j\) giới hạn khoảng khóa mà cây con đó phụ trách.
- Dấu bằng bên trái cho biết khóa bằng mốc thì đi vào khoảng bắt đầu tại mốc đó.
- Hai giá trị vô cùng giúp diễn tả các khoảng ngoài cùng của nút.

Em dùng công thức để chọn nhánh tiếp theo. Chẳng hạn, khi tìm chính Gold tại nút Einstein, Gold, em đi sang nhánh bên phải Gold.

Từ công thức và hình ba con, hai mốc, em có thể suy ra một nút có \(p\) con cần \(p-1\) mốc thực sự.

### 3.4. Cận chiều cao

`lec12-s03-04`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

- \(N\) là tổng số khóa ở các lá.
- \(h_i\) là số mức của cây.
- Cơ số logarit là số con tối thiểu của một nút trong khác gốc.
- Logarit giúp suy ngược từ số khóa về số mức.
- Làm tròn lên để có một giới hạn nguyên cho chiều cao.

Công thức áp dụng khi bậc ít nhất là 4 và có ít nhất hai khóa.

Với 12 tên và bậc 4, công thức cho cận bốn mức. Cây thực tế trong hình có ba mức.

Với một triệu khóa và bậc 100, công thức cho cận bốn mức.

Em dùng kết quả để giới hạn số khối chỉ mục phải đọc khi tìm một khóa.

Vì sao ví dụ một triệu bản ghi ở đầu phần chỉ cần ba mức, còn ví dụ một triệu khóa ở đây lại cho bốn mức, và em nên hiểu sự khác biệt ấy thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-04`).

### 3.5. Các bất đẳng thức trong chứng minh chiều cao

`lec12-s03-05`

Em hiểu hướng chứng minh là đếm số khóa ít nhất mà một cây có chiều cao cho trước bắt buộc phải chứa.

Đặt

\[
\delta=\lceil n/2\rceil.
\]

Đây là số con tối thiểu của một nút trong khác gốc.

Với cây có ít nhất hai mức,

\[
N\ge
2\delta^{h_i-2}
\left\lceil\frac{n-1}{2}\right\rceil
>\delta^{h_i-1}.
\]

Em hiểu từng thành phần như sau.

- Số 2 xuất phát từ hai con tối thiểu của gốc.
- Sau gốc, mỗi lần xuống thêm một mức, số nhánh được nhân với ít nhất \(\delta\).
- Có \(h_i-2\) lần nhân như vậy trước khi đến lá.
- Nhân số lá tối thiểu với số khóa tối thiểu mỗi lá thì được số khóa tối thiểu của cây.
- Khi bậc ít nhất là 4, hai lần số khóa tối thiểu mỗi lá lớn hơn \(\delta\). Nhờ dấu lớn hơn nghiêm ngặt này, em suy ra được cận chiều cao sau khi lấy logarit và làm tròn.

Trường hợp cây chỉ có một mức được xét riêng vì gốc cũng là lá. Với ít nhất hai khóa, cận logarit làm tròn lên vẫn ít nhất bằng một.

Em kiểm tra lại cây giảng viên bằng phép tính

\[
2\cdot2^2\cdot2=16>12.
\]

Nếu cây bậc 4 có bốn mức, nó phải có ít nhất 16 khóa. Cây chỉ có 12 khóa nên chưa thể cao bốn mức.

Với bậc 3, hai lần số khóa tối thiểu mỗi lá chỉ bằng số con tối thiểu của nút trong. Dấu lớn hơn nghiêm ngặt bị mất.

Em có thể đọc dòng cuối thành một cây có gốc chứa 3, hai nút trong chứa 2 và 4, bốn lá lần lượt chứa 1, 2, 3, 4. Cây có ba mức trong khi công thức chỉ cho hai mức. Đây là lý do định lý không áp dụng cho bậc 3.

### 3.6. Chi phí truy vấn điểm

`lec12-s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Trong trường hợp bộ đệm rỗng và tìm được một bản ghi, em đếm như sau.

- \(h_i-1\) là số nút trong phải đọc.
- Thêm một lần đọc lá.
- Thêm một lần đọc khối dữ liệu chứa bản ghi.
- \(t_S+t_T\) là chi phí được tính cho mỗi lần đọc một khối.

Với Katz, em đọc hai nút trong, một lá và một khối bản ghi.

\[
(2+1+1)(4+0{,}1)=16{,}4\ \mathrm{ms}.
\]

Với `takes`, cây có bốn mức nên cần năm lần đọc, hết 20,5 mili giây. Trang so sánh kết quả này với chín lần đọc, hết 36,9 mili giây.

Ý nghĩa vật lý riêng của \(t_S,t_T\), nguồn gốc hai số 4 và 0,1, `takes` là gì và phương pháp nào cần chín lần đọc — **không rút ra được từ trang chiếu** (`lec12-s03-07`).

### 3.7. Số khối chỉ mục khi tìm khoảng

`lec12-s03-06`, `lec12-s03-08`

\[
h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

Em hiểu đây là cận trên của số khối chỉ mục cần đọc.

- \(h_i\) tính đường từ gốc đến lá đầu, đã bao gồm lần đọc lá đầu.
- \(m\) là số khóa khớp.
- Mẫu số là số khóa tối thiểu trong một lá thông thường.
- Mỗi lá nằm hoàn toàn giữa đoạn quét chỉ chứa khóa khớp. Chia tổng số khóa khớp cho số khóa tối thiểu mỗi lá sẽ cho một giới hạn về số lá giữa.
- Làm tròn xuống vì đang đếm nguyên lá.
- Số một cuối dành cho lá kết thúc, nếu phải đọc thêm lá này.

Trong ví dụ, ba lá lần lượt đóng góp một, ba và không khóa.

\[
m=1+3+0=4.
\]

Em đọc ba khối để đến lá đầu, một lá giữa và một lá cuối. Tổng cộng năm khối chỉ mục, trong khi cận cho phép sáu khối.

\[
3+1+1=5\le3+\lfloor4/2\rfloor+1=6.
\]

Em hiểu được phép tính khi quay lại hình ở `lec12-s03-06`. Việc dùng chữ cái cho thao tác trên hình và chữ số cho nhóm chi phí giúp em đỡ nhầm hơn.

### 3.8. Chi phí lấy bản ghi sau khi tìm khoảng

`lec12-s03-08`

\[
t_S+b\,t_T,\qquad
\le m(t_S+t_T)
\]

Ở biểu thức thứ nhất, \(b\) là số khối dữ liệu chứa các bản ghi khớp. Em tính một lần chi phí \(t_S\) và \(b\) lần chi phí \(t_T\).

Ở biểu thức thứ hai, trường hợp tốn kém nhất được tính như mỗi khóa khớp cần đọc một khối riêng.

Với bốn tên trong ví dụ, trang tính năm lần đọc chỉ mục và bốn lần đọc dữ liệu.

\[
5\cdot4{,}1+4\cdot4{,}1
=20{,}5+16{,}4
=36{,}9\ \mathrm{ms}.
\]

Em dùng kết quả để so sánh thời gian lấy cùng tập bản ghi khi tệp được tổ chức khác nhau.

Vì sao ở ví dụ cụ thể có thể tính đúng bốn lần đọc dữ liệu, trường hợp nào cần ít hơn, và cách xác định \(b\) cho cùng bốn tên ấy — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 3.9. Công thức tách nút và kiểm tra tính đúng

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`, `lec12-s03-13`

Khi lá tràn, em chia \(n\) khóa thành hai nhóm.

- \(\lceil n/2\rceil\) là số khóa giữ ở lá cũ.
- \(\lceil(n-1)/2\rceil\) là số khóa sang lá mới.

Khi nút trong tràn, em chia \(n+1\) con thành hai nhóm.

- \(\lceil(n+1)/2\rceil\) là số con của nhóm đầu.
- \(\lceil n/2\rceil\) là số con của nhóm sau.
- Mốc ở vị trí \(\lceil(n+1)/2\rceil\) được chuyển lên cha.

Với bậc 4, bốn khóa lá chia thành hai và hai. Năm con của nút trong chia thành ba và hai. Mốc thứ ba trong Califieri, Einstein, Gold, Kim là Gold.

Trong biểu thức

\[
[K_{j-1},K'),\qquad[K',K_j),
\]

mốc mới \(K'\) chia khoảng cũ thành hai khoảng liền nhau. Khóa bằng mốc mới thuộc khoảng bên phải.

Em dùng các công thức này để kiểm tra sau khi tách, các nút có đủ số khóa hoặc số con, và mỗi khóa vẫn được tìm qua đúng nhánh.

Nếu phải tạo gốc mới, mọi lá cùng tăng một mức. Trong hai lần chèn vừa xem, số khóa tăng từ 12 lên 13 rồi 14, còn chiều cao vẫn là ba mức.

---

# II. Đối chiếu với nhận xét lần trước

## 1. Đánh giá chung

**Bản này tiến bộ rõ nhất ở lưu đồ chèn, phép so sánh 14 với 3 lần đọc và cách phân biệt thao tác tìm khoảng với các thành phần chi phí.**

Những thay đổi này giải quyết được một số thắc mắc cụ thể của sinh viên trong nhận xét trước. Đặc biệt, thứ tự xử lý khi tách gốc đã rõ ràng hơn hẳn.

Tuy nhiên, trong năm ưu tiên lớn được nêu ở cuối nhận xét trước, chưa có ưu tiên nào được thực hiện trọn vẹn. Những thay đổi hiện tại chủ yếu giúp đọc đúng ký hiệu và làm theo thuật toán. Khả năng tự giải thích vì sao cần thuật toán đó vẫn còn hạn chế.

Cần phân biệt những thay đổi của vòng này với các điểm mạnh đã có ở bản trước.

## 2. Những đề xuất đã được thực hiện tốt

### 2.1. Sửa thứ tự kiểm tra khi tách gốc

`lec12-s03-10`

**Mức thực hiện rất tốt.**

Ở bản trước, cả hai đường tách nút đều đi đến ô “đưa lên cha” rồi mới xét nút vừa tách có phải gốc hay không. Điều này khiến sinh viên băn khoăn phải đưa mốc lên đâu khi nút chưa có cha.

Bản hiện tại đã sửa đúng thứ tự được đề xuất.

- Tách lá hoặc tách nút trong.
- Kiểm tra nút vừa tách có phải gốc.
- Nếu có, tạo gốc mới.
- Nếu không, đưa mốc và con trỏ lên cha.
- Nếu cha tràn, tiếp tục tách và quay lại bước kiểm tra.

Hai đường đi vào ô quyết định còn được phân biệt bằng nhãn “chép” và “chuyển”.

Đây là thay đổi có giá trị sư phạm nhất của vòng này. Sinh viên có thể lần theo lưu đồ cho cả trường hợp cây chỉ có một lá và trường hợp tách lan qua nhiều mức.

### 2.2. Bổ sung thao tác nối lá

`lec12-s03-10`

**Mức thực hiện tốt về thuật toán.**

Ô “tách lá, nối lá” đã nhắc sinh viên rằng việc chia khóa thành hai nhóm còn kéo theo cập nhật liên kết ngang.

Hình ba lá nhỏ bên trong ô làm cho thao tác này dễ nhận ra hơn.

Phần còn thiếu là cho thấy liên kết trước và sau thay đổi, đồng thời đưa tính chất này vào bảng kiểm tra tính đúng ở `lec12-s03-13`.

### 2.3. Làm rõ phạm vi so sánh 14 với 3

`lec12-s03-01`

**Mức thực hiện tốt.**

Ngoặc “đọc 3 khối” và chú thích “chưa tính dữ liệu” đặt bên ngoài ba mức chỉ mục giải quyết trực tiếp một thắc mắc của lần trước.

Sinh viên có thể phân biệt được số lần đọc chỉ mục với lần đọc bản ghi. Điều này cũng tạo tiền đề tốt để giải thích số hạng cộng một trong chi phí truy vấn điểm ở `lec12-s03-07`.

### 2.4. Phân biệt bước thuật toán với nhóm chi phí

`lec12-s03-06`, `lec12-s03-08`

**Mức thực hiện tốt.**

Bản trước dùng số thứ tự trên hình cho các bước thao tác, trong khi số thứ tự dưới công thức lại biểu thị các nhóm khối khác nhau.

Bản hiện tại dùng:

- a, b, c cho tìm lá đầu, quét lá, sang lá kế.
- (1), (2), (3), (4) cho đường đến lá đầu, lá giữa, lá cuối và bản ghi.

Cách sửa này loại bỏ sự trùng ký hiệu gây nhầm lẫn.

Tôi vẫn đề nghị ghi trực tiếp tên nhóm dưới công thức, vì sinh viên hiện phải tra ngược từ số thứ tự sang dòng chú thích rồi quay lại hình ở trang trước nữa.

## 3. Những đề xuất đã được thực hiện một phần

### 3.1. Minh họa quá trình tìm nhị phân

`lec12-s03-01`

Dãy mới

\[
\underset{1}{10\,000}
\to\underset{2}{5\,000}
\to\cdots\to\underset{14}{1}
\]

giúp sinh viên nhận ra quá trình chia đôi và hiểu con số 14 tốt hơn bản trước.

Tuy nhiên, dãy này vẫn chỉ biểu diễn kích thước vùng tìm kiếm. Sinh viên chưa được thấy một lần đọc khối thực sự diễn ra như thế nào.

Ba thông tin còn thiếu là định nghĩa chỉ mục dày trong ví dụ, hành động đọc khối giữa và ý nghĩa trường hợp xấu nhất.

### 3.2. Minh họa phản ví dụ bậc 3

`lec12-s03-05`

Dòng

\[
[3]\to[2]\,[4]\to[1]\,[2]\,[3]\,[4]
\]

đã cung cấp cấu trúc cụ thể của phản ví dụ, khắc phục được thiếu sót quan trọng trong nhận xét trước.

Sinh viên có thể dựng lại cây và kiểm tra các mức.

Tuy nhiên, cách viết này đòi hỏi người học tự biến một dãy ký hiệu nằm ngang thành cây ba mức. Mũi tên còn có thể bị hiểu là quá trình biến đổi qua ba trạng thái.

Một hình cây chỉ gồm bảy nút sẽ dễ đọc hơn.

### 3.3. Liên hệ thao tác với công thức chi phí

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`

Các dấu ngoặc dưới từng số hạng, số thứ tự và nhãn lá đầu, lá giữa, lá cuối giúp truy ngược từ phép tính về ví dụ.

Đây là cách trình bày có ích.

Tuy nhiên, đề xuất cốt lõi là để sinh viên **nhìn hình và tự đếm trước khi xem công thức** vẫn chưa được thực hiện đầy đủ. Hình và phép tính còn nằm trên những trang cách nhau, xen giữa là một loại truy vấn khác.

### 3.4. Phân biệt chép và chuyển

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`

Các nhãn ở hình Adams, lưu đồ và hình Lamport đã tạo thành một hệ thống tương đối nhất quán.

Sinh viên dễ nhớ được hai thao tác và có thể thực hiện đúng ví dụ bậc 4.

Phần giải thích vì sao chuyển Gold lên gốc còn thiếu bước đếm số mốc cần thiết trong từng nhóm con. Phần lớn ưu điểm của hai hình ví dụ này cũng đã có ở vòng trước.

## 4. Những đề xuất chưa được thực hiện đầy đủ

- **Cho thấy khối dưới tràn làm mức trên tràn theo** — `lec12-s03-01` vẫn chỉ nêu câu hỏi.
- **Phóng to cấu tạo một nút và giải thích mốc phân cách** — `lec12-s03-02` vẫn bắt đầu bằng bảng định nghĩa.
- **Đưa vai trò chỉ đường và trỏ bản ghi về đầu mạch** — `lec12-s03-02`, `lec12-s03-03` vẫn chưa có chú thích rõ như ở `lec12-s03-09`.
- **Ghép đúng phần chữ tìm điểm và hình tìm điểm** — `lec12-s03-06` vẫn dùng hình tìm khoảng.
- **Minh họa khoảng có đầu mút không tồn tại** — `lec12-s03-06` vẫn dùng [El Said, Kim].
- **Đưa bất biến về cạnh thuật toán tìm** — bất biến vẫn ở cuối `lec12-s03-07`.
- **Giải thích hai tham số thời gian và phép so sánh `takes`** — `lec12-s03-07` vẫn thiếu giả thiết.
- **Minh họa hai cách bố trí bản ghi** — `lec12-s03-08` vẫn chỉ có bảng công thức.
- **Cho sinh viên đếm cây tối thiểu trước khi chứng minh** — `lec12-s03-04`, `lec12-s03-05` vẫn đi từ định lý đến đại số.
- **Minh họa một lần tạo gốc mới bằng dữ liệu cụ thể** — `lec12-s03-10`, `lec12-s03-13` chưa có.
- **Ghi đơn vị khóa và con trong bảng tính đúng** — `lec12-s03-13` vẫn ghi các cặp số cùng một cách.
- **Tìm lại Katz sau khi chèn** — `lec12-s03-12`, `lec12-s03-13` chưa có bước kiểm tra này.
- **Thay đổi trình tự và tăng diện tích cho hình thao tác** — bố cục và thứ tự chung của 14 trang vẫn chưa thay đổi đáng kể.
- **Trả lời câu hỏi mở đầu ở trang cuối** — `lec12-s03-13` vẫn chủ yếu tổng kết tính đúng của phép chèn.

---

# III. Những điểm cần sửa trước hết

## Ưu tiên 1. Cho sinh viên thấy vì sao cần B+-Tree

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-01`, `lec12-s03-02`, `lec12-s03-04`.

Đây vẫn là vấn đề quan trọng nhất của toàn mạch.

Sau hai trang đầu, sinh viên đã thấy một giải pháp rất hiệu quả. Một triệu bản ghi mà chỉ cần đọc ba khối chỉ mục.

Sau đó, sinh viên được yêu cầu học thêm giới hạn sức chứa, khoảng khóa, điều kiện cân bằng, cận chiều cao và thuật toán tách nút.

Câu hỏi tự nhiên là:

> Chỉ mục nhiều mức đã tìm nhanh như vậy rồi, vì sao em phải học thêm B+-Tree?

Trang mở đầu đã nói đến khó khăn khi chèn. Trang tiếp theo đã đặt câu hỏi đúng. Tuy nhiên, cả hai trang đều chưa cho người học chứng kiến khó khăn đó.

### 1.1. Biến ví dụ tìm 58583 thành một tình huống chèn

`lec12-s03-01`

Tận dụng nguyên bốn khối hiện có. Không cần giới thiệu thêm một bộ dữ liệu khác.

**Lượt 1 — Tìm 58583**

Giữ nguyên hình hiện tại, làm nổi mốc 45565 và bản ghi 58583.

**Lượt 2 — Thử chèn 60000**

Ghi rõ trong ví dụ thu nhỏ, mỗi khối dữ liệu chứa tối đa ba bản ghi.

Khối số 3 đang chứa

\[
[45565,\ 58583,\ 76543].
\]

Sau khi chèn theo thứ tự, nó tạm thời trở thành

\[
[45565,\ 58583,\ \boxed{60000},\ 76543].
\]

Vẽ ô thứ tư vượt ra ngoài khung và tô cam. Sinh viên lập tức nhìn thấy vấn đề sức chứa.

**Lượt 3 — Chia khối**

Tách thành hai khối.

\[
[45565,\ 58583]\qquad[60000,\ 76543].
\]

Thêm một mục có mốc 60000 và con trỏ đến khối mới ở mức chỉ mục phía trên.

**Lượt 4 — Mức trên cũng đầy**

Giả sử khối chỉ mục phía trên chứa tối đa bốn mục. Sau khi thêm mốc mới, nó có năm mục.

Vẽ mục thứ năm tràn khỏi khung, đặt câu hỏi.

> Chỉ một lần chèn đã làm hai mức cùng tràn. Nếu phải tiếp tục sửa lên trên, làm thế nào giữ mọi đường tìm ngắn như nhau?

Lúc này, quy tắc tách nút và cân bằng ở các trang sau đã có lý do xuất hiện.

### 1.2. Giải thích đầy đủ phép so sánh 14 với 3

`lec12-s03-01`

Giữ dãy chia đôi mới bổ sung, nhưng thêm ba thông tin ngắn.

- Chỉ mục dày có một mục cho mỗi bản ghi trong ví dụ.
- Tìm nhị phân trên 10.000 khối cần **tối đa 14 lần đọc khối chỉ mục**.
- Chỉ mục ba mức cần **3 lần đọc khối chỉ mục**.

Nên vẽ thêm một dải ngang biểu diễn 10.000 khối. Đánh dấu khối giữa, làm mờ một nửa sau khi so sánh rồi lặp lại trên phần còn lại.

Đặt nhãn “số khối còn xét” phía trên dãy số, “lần đọc” phía dưới. Hiện nay các số 1, 2, 14 nằm dưới dãy nhưng chưa được đặt tên.

### 1.3. Giải quyết thắc mắc ba mức và bốn mức

`lec12-s03-01`, `lec12-s03-04`

Đây là một cơ hội rất tốt để làm rõ mục đích của B+-Tree bằng chính số liệu trong bài.

Ở `lec12-s03-01`, mỗi khối chỉ mục có 100 mục và các mức được tính theo trường hợp đầy.

Ở `lec12-s03-04`, cây bậc 100 có tối đa 100 con mỗi nút trong, nhưng mỗi lá chỉ chứa tối đa 99 khóa.

Một B+-Tree như vậy có ba mức chỉ chứa được tối đa

\[
100\cdot100\cdot99=990\,000
\]

khóa.

Với một triệu khóa, cây phải có ít nhất bốn mức. Kết hợp với cận trên của định lý, chiều cao bằng đúng bốn.

Nên thêm một câu ngay dưới ví dụ.

> B+-Tree cho phép các nút còn chỗ trống và tự điều chỉnh khi chèn. Nhờ đó, đường tìm vẫn ngắn khi dữ liệu thay đổi.

Sinh viên sẽ hiểu tại sao một cấu trúc có thể đáng dùng dù trong một ví dụ tĩnh, số mức của nó nhiều hơn một.

### 1.4. Chỉnh lời hứa ở trang mở đầu

`lec12-s03-00`

Câu “tìm một khóa hay một khoảng bằng vài lần đọc” dễ tạo kỳ vọng rằng một truy vấn khoảng bất kỳ cũng chỉ cần vài lần đọc.

Trong khi đó, chính `lec12-s03-08` cho thấy chi phí còn phụ thuộc số lượng kết quả và cách bố trí bản ghi.

Đề nghị thay bằng:

> Khi chèn thêm dữ liệu, các khối chỉ mục có thể bị tràn. B+-Tree tách nút để giữ cây cân bằng, tìm một khóa bằng ít lần đọc và tìm một khoảng bằng cách quét các lá liên tiếp.

Câu này giúp sinh viên dự đoán đúng cả ba thao tác sẽ được học.

---

## Ưu tiên 2. Dạy cách đọc một nút trước khi đưa bảng định nghĩa

**Trang liên quan:** `lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`.

### 2.1. Vấn đề của trang định nghĩa

`lec12-s03-02`

Ngay lần đầu gặp B+-Tree, sinh viên phải tiếp nhận đồng thời:

- Bậc \(n\).
- Gốc, lá và nút trong.
- Số khóa và số con.
- Các giới hạn làm tròn lên.
- Chiều cao \(h_i\).
- Con trỏ \(P_j\).
- Các mốc \(K_j\).
- Khoảng nửa kín.

Trong khi đó, người học vẫn chưa nhìn thấy hình dạng của một nút.

Bảng định nghĩa đúng và tương đối gọn. Khó khăn nằm ở thời điểm xuất hiện của nó.

### 2.2. Hình đề xuất cho `lec12-s03-02`

Phóng to nút Einstein, Gold từ ví dụ giảng viên thành năm ô xen kẽ.

\[
P_1\mid\text{Einstein}\mid P_2
\mid\text{Gold}\mid P_3
\]

Ba con trỏ đi xuống ba lá.

- \(P_1\) dẫn đến `[Brandt, Califieri, Crick]`.
- \(P_2\) dẫn đến `[Einstein, El Said]`.
- \(P_3\) dẫn đến `[Gold, Katz, Kim]`.

Ghi phạm vi phụ trách dưới từng nhánh.

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold đến trước Mozart.

Giữ gốc Mozart mờ phía trên để giải thích giới hạn do tổ tiên đặt ra cho nhánh thứ ba.

Tô cùng màu hai lần xuất hiện của Einstein và hai lần xuất hiện của Gold. Vẽ một con trỏ từ Gold ở lá đến một khối bản ghi.

Đặt cạnh hình hai câu.

> Mốc ở nút trong giúp chọn nhánh.
> Khóa ở lá dẫn đến bản ghi.

Sau đó mới khái quát.

> Một nút trong có \(p\) con cần \(p-1\) mốc phân cách. Trong cách xây cây ở bài này, mỗi mốc được lấy từ khóa nhỏ nhất của cây con ngay bên phải nó.

Cần nói rõ đây là quy ước chọn mốc đang sử dụng trong ví dụ. Điều kiện khoảng trong định nghĩa hiện tại tự nó chưa bắt buộc mốc phải bằng khóa nhỏ nhất bên phải.

### 2.3. Thêm một câu hỏi để kiểm tra sinh viên có đọc được nút không

`lec12-s03-02`, `lec12-s03-03`

> Nếu tìm chính Gold, em đi theo con trỏ nào? Vì sao chưa thể dừng tại Gold ở nút trong?

Câu hỏi này đồng thời kiểm tra ba kiến thức.

1. Ý nghĩa của dấu bằng trong khoảng khóa.
2. Sự khác nhau giữa mốc phân cách và khóa trỏ bản ghi.
3. Lý do phải đi xuống lá.

Khi sinh viên trả lời được câu hỏi này, công thức khoảng khóa sẽ có ý nghĩa cụ thể.

### 2.4. Hoàn thiện các tính chất của cây

`lec12-s03-02`

Bổ sung hai tính chất hiện chủ yếu được thể hiện trong hình.

> Các khóa trong mỗi lá được sắp thứ tự. Các lá nối với nhau theo thứ tự khóa.

Đây là cơ sở trực tiếp của thuật toán tìm khoảng và là những tính chất phải được bảo toàn sau khi chèn.

Ngoài ra, nên chuyển chú thích “một nút, một khối” từ vị trí nhỏ dưới hình ở `lec12-s03-03` thành một câu nổi bật ngay khi giới thiệu mô hình.

Nếu hiểu câu này sớm, sinh viên sẽ hiểu vì sao bài giảng quan tâm đến chiều cao cây.

---

## Ưu tiên 3. Ghép đúng thuật toán tìm, hình minh họa và phép đếm

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-04`, `lec12-s03-05`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`.

Đây là điểm yếu lớn nhất về mạch dẫn dắt.

Hiện tại, sinh viên phải thực hiện những lần chuyển ngữ cảnh sau.

1. Xem đường tìm Katz ở `lec12-s03-03`.
2. Chuyển sang định lý và chứng minh chiều cao.
3. Đọc thuật toán tìm một khóa nhưng xem hình tìm khoảng ở `lec12-s03-06`.
4. Quay lại Katz để tính chi phí ở `lec12-s03-07`.
5. Quay lại khoảng để tính số khối ở `lec12-s03-08`.

Việc đổi số thứ tự thành a, b, c đã giúp giảm nhầm lẫn ký hiệu. Vấn đề sinh viên phải ghi nhớ đồng thời hai ví dụ vẫn còn.

### 3.1. Ghép tìm Katz với chi phí tìm Katz

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

Dùng lại hình cây giảng viên và cho hiện lần lượt bốn bước.

1. Đọc Mozart, loại nhánh phải.
2. Đọc Einstein, Gold, loại hai nhánh đầu.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Đọc khối dữ liệu số 3.

Sau mỗi bước, cập nhật bộ đếm ở góc hình.

> 1 khối → 2 khối → 3 khối chỉ mục → 3 khối chỉ mục + 1 khối dữ liệu.

Đưa bất biến từ cuối `lec12-s03-07` về cạnh hình.

> Sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn thuộc phần cây chưa bị loại.

Khi chuyển sang trang tính chi phí, giữ một hình thu nhỏ gồm bốn khối vừa đọc. Đặt từng số hạng ngay dưới nhóm khối tương ứng.

Sinh viên có thể tự suy ra công thức trước khi xem bảng.

### 3.2. Dành riêng phần chữ cho thuật toán tìm khoảng

`lec12-s03-06`

Nếu giữ hình hiện tại, phần chữ bên trái nên mô tả đúng thao tác đang diễn ra trong hình.

1. Tìm lá có thể chứa đầu trái của khoảng.
2. Tìm khóa đầu tiên lớn hơn hoặc bằng đầu trái.
3. Lấy các khóa còn thuộc khoảng.
4. Hết lá thì theo con trỏ sang lá kế.
5. Dừng khi gặp khóa vượt đầu phải hoặc hết danh sách lá.

Nếu không tìm được khóa đủ lớn trong lá đầu, chuyển sang lá kế rồi tiếp tục.

Có thể kết thúc bằng câu:

> Chỉ đi xuống từ gốc một lần. Sau đó đi ngang theo thứ tự khóa.

Đây là ý tưởng mà sinh viên cần nhớ nhất về truy vấn khoảng.

### 3.3. Đổi khoảng tìm thành [Eklund, Lamport]

`lec12-s03-06`, `lec12-s03-08`, `lec12-s03-11`, `lec12-s03-12`

Đề xuất này từ lần trước vẫn rất đáng thực hiện.

Trong cây ban đầu, Eklund đứng sau Einstein và trước El Said. Lamport đứng sau Kim và trước Mozart. Cả hai đầu mút đều chưa tồn tại.

Quá trình tìm sẽ diễn ra như sau.

- Tìm Eklund, đi đến lá `[Einstein, El Said]`.
- Eklund không có, bắt đầu lấy từ El Said.
- Sang lá `[Gold, Katz, Kim]`, lấy cả ba tên.
- Sang lá `[Mozart, Singh]`, thấy Mozart đã vượt Lamport nên dừng.

Kết quả vẫn là bốn tên. Các phép đếm hiện có ở `lec12-s03-08` đều được giữ nguyên.

Thay đổi nhỏ này đem lại ba lợi ích.

- Học được cách xử lý đầu trái không tồn tại.
- Hiểu vì sao cần kiểm tra lá cuối không chứa kết quả trong cách quét đang minh họa.
- Gặp Lamport một cách tự nhiên trước khi chèn tên này ở cuối mạch.

**Nếu giữ khoảng [El Said, Kim]**, cần ghi rõ hình sử dụng quy tắc quét đến khi gặp khóa lớn hơn đầu phải.

Với giả thiết khóa ở lá đôi một khác nhau, có thể dừng ngay sau khi lấy Kim. Khi ấy chỉ cần bốn lần đọc khối chỉ mục thay vì năm. Cách đếm năm khối hiện tại vẫn hợp lệ với quy tắc quét đang minh họa, nhưng sinh viên cần biết vì sao có thể có hai kết quả.

### 3.4. Sửa một chi tiết dễ gây hiểu nhầm trong hình tìm khoảng

`lec12-s03-06`

Đường đi từ nút Einstein, Gold xuống lá Gold, Katz, Kim vẫn khá nổi.

Khi quan sát nhanh, sinh viên có thể tưởng rằng sau khi lấy El Said, thuật toán quay lên cha để tìm Gold.

Nên làm mờ cạnh này sau khi đã đến lá đầu. Chỉ giữ nổi mũi tên ngang từ lá Einstein, El Said sang lá Gold, Katz, Kim và tiếp tục sang lá Mozart, Singh.

Đặt nhãn “không quay lại gốc” ngay phía trên hai mũi tên ngang.

---

## Ưu tiên 4. Giúp sinh viên tự đếm được từng loại chi phí

**Trang liên quan:** `lec12-s03-07`, `lec12-s03-08`.

### 4.1. Đếm khóa và đếm khối trên cùng một hình

`lec12-s03-08`

Trang hiện tại có ba đại lượng rất dễ lẫn.

- Số khóa khớp.
- Số khối chỉ mục được đọc.
- Số khối dữ liệu cần lấy.

Các phép tính đúng theo mô hình đang dùng. Tuy nhiên, sinh viên phải quay lại hình cách đó hai trang để biết các số đến từ đâu.

**Hình đề xuất**

Phía trên đặt hai nút trong Mozart và Einstein, Gold. Phía dưới đặt ba lá liên tiếp.

- Lá đầu `[Einstein, El Said]`, tô El Said, ghi **1 khóa khớp**.
- Lá giữa `[Gold, Katz, Kim]`, tô cả ba tên, ghi **3 khóa khớp**.
- Lá cuối `[Mozart, Singh]`, khoanh Mozart bằng nét đứt, ghi **0 khóa khớp**.

Trên đường từ gốc đến lá đầu ghi **3 khối chỉ mục**.

Trên mỗi mũi tên ngang ghi **thêm 1 khối**.

Cho hiện lần lượt hai phép đếm.

\[
\text{Số khóa khớp}=1+3+0=4
\]

\[
\text{Số khối chỉ mục đã đọc}=3+1+1=5
\]

Sau đó mới đặt câu hỏi.

> Mỗi lá giữa có ít nhất hai khóa khớp. Với bốn khóa khớp, có thể có nhiều nhất bao nhiêu lá giữa?

Khi sinh viên trả lời hai, hiện cận sáu khối.

\[
\underbrace{h_i}_{\text{đến lá đầu}}
+
\underbrace{\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor}_{\text{số lá giữa tối đa}}
+
\underbrace{1}_{\text{dự phòng lá cuối}}
\]

Nên ghi thêm rằng lá đầu và lá cuối có thể trùng nhau. Số hạng cuối là phần dự phòng trong cận trên.

Điểm cần giúp sinh viên phân biệt là **bốn kết quả, năm khối thực đọc, sáu khối theo cận trên**.

### 4.2. Minh họa cùng bốn bản ghi với hai cách bố trí

`lec12-s03-08`

Đây vẫn là phần thiếu hình nhất trong toàn mạch.

Phía trên đặt bốn tên El Said, Gold, Katz, Kim. Phía dưới vẽ hai hàng khối dữ liệu.

**Hàng phân cụm**

Hai khối liên tiếp.

- Khối 7 chứa El Said và Gold.
- Khối 8 chứa Katz và Kim.

Vẽ một mũi tên định vị đến khối 7 rồi một mũi tên đọc tuần tự sang khối 8.

**Hàng không phân cụm**

Bốn bản ghi nằm trong bốn khối 2, 9, 15 và 24. Giữa chúng có những khối màu xám không cần đọc.

Vẽ bốn con trỏ riêng từ bốn tên đến bốn khối.

Với mô hình định vị mất 4 ms và truyền một khối mất 0,1 ms, sinh viên có thể tự tính.

\[
\text{Hai khối liên tiếp}
=4+2\cdot0{,}1=4{,}2\ \mathrm{ms}
\]

\[
\text{Bốn lần đọc rời}
=4(4+0{,}1)=16{,}4\ \mathrm{ms}
\]

Sau đó cộng cùng chi phí 20,5 ms của việc tìm và quét chỉ mục.

- Phân cụm trong ví dụ minh họa mất tổng cộng **24,7 ms**.
- Không phân cụm trong trường hợp bốn khối riêng mất **36,9 ms**.

Như vậy, sinh viên nhìn thấy hai cách bố trí cùng một tập kết quả tạo ra hai chi phí khác nhau.

Cần nêu rõ giả thiết các khối phân cụm có thể đọc tuần tự sau một lần định vị. Việc tệp được xếp theo khóa chưa tự nó bảo đảm các khối nằm liên tiếp về mặt vật lý.

### 4.3. Phân biệt chi phí thực tế và cận trên

`lec12-s03-08`

Bảng ghi đúng dấu \(\le\) đối với chỉ mục không phân cụm. Tuy nhiên, phép tính phía trên lại dùng dấu bằng khi tính bốn lần đọc dữ liệu.

Nên bổ sung ngay trước phép tính một câu:

> Giả sử bốn bản ghi nằm trong bốn khối dữ liệu khác nhau, mỗi khối phải đọc riêng.

Nếu hai bản ghi cùng nằm trong một khối đã được giữ trong bộ đệm, số lần đọc dữ liệu có thể ít hơn.

Ngoài ra, dòng mở đầu “đọc nhiều nhất” nên đổi thành “đọc nhiều nhất bao nhiêu khối chỉ mục”. Công thức đầu chưa bao gồm khối dữ liệu.

### 4.4. Giải thích tham số thời gian và ví dụ `takes`

`lec12-s03-07`, `lec12-s03-08`

Nên giữ một chú thích nhỏ trên cả hai trang.

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.
- Đọc một khối rời mất 4,1 ms.
- Bộ đệm ban đầu rỗng.

Dòng `takes` cần nhắc lại phương pháp đối chiếu và lý do có chín lần đọc.

Nếu ví dụ đã được giới thiệu ở mạch trước, chỉ cần một dòng nhắc lại giả thiết. Nếu thiếu diện tích, nên chuyển phép so sánh này sang phần tổng hợp để dành chỗ cho hình đường tìm Katz.

---

## Ưu tiên 5. Cho sinh viên đếm nhánh trước khi xem chứng minh

**Trang liên quan:** `lec12-s03-04`, `lec12-s03-05`.

### 5.1. Nhận xét về phần toán hiện tại

Định lý và chứng minh đúng theo các giả thiết đã nêu. Việc phân biệt bậc tối thiểu của định nghĩa với bậc tối thiểu của định lý là một điểm tốt.

Ba chi tiết nên giữ lại:

- Ví dụ 12 khóa có chiều cao thực tế bằng ba trong khi cận cho bốn.
- Phép đếm tối thiểu 16 khóa nếu muốn có bốn mức.
- Phản ví dụ bậc 3 đã được cụ thể hóa bằng các khóa 1, 2, 3, 4.

Khó khăn còn lại nằm ở thứ tự tiếp nhận. Sinh viên gặp công thức logarit trước khi được quan sát quá trình số lượng nút và khóa tăng lên theo từng mức.

### 5.2. Hình đề xuất cho `lec12-s03-04`

Bắt đầu bằng câu hỏi.

> Với một số khóa cố định, muốn cây cao nhất có thể, em nên làm các nút đầy nhất hay vơi nhất có thể?

Vẽ ba cây bậc 4 cạnh nhau. Dùng ô vuông nhỏ thay cho tên giảng viên.

- Cây hai mức có hai lá, mỗi lá hai khóa, tổng cộng ít nhất **4 khóa**.
- Cây ba mức có bốn lá, mỗi lá hai khóa, tổng cộng ít nhất **8 khóa**.
- Cây bốn mức có tám lá, mỗi lá hai khóa, tổng cộng ít nhất **16 khóa**.

Đặt số 12 của ví dụ giảng viên giữa hai mốc 8 và 16.

> Với 12 khóa, cây bậc 4 chưa thể cao đến bốn mức.

Sau đó mới đưa cận logarit và đối chiếu hai kết quả.

- Cận tổng quát cho biết chiều cao không vượt quá bốn.
- Phép đếm chi tiết theo bậc 4 cho biết chiều cao không vượt quá ba.

Sinh viên sẽ hiểu một cận trên có thể rộng hơn giới hạn chính xác của trường hợp đang xét.

### 5.3. Tạo cầu nối từ hình đến công thức tổng quát

`lec12-s03-05`

Giữ một cây thu nhỏ cạnh biểu thức.

\[
N\ge
\underbrace{2}_{\text{con của gốc}}
\underbrace{\delta^{h_i-2}}_{\text{các mức tiếp theo}}
\underbrace{\left\lceil\frac{n-1}{2}\right\rceil}_{\text{khóa mỗi lá}}
\]

Gắn từng thừa số vào đúng phần hình tương ứng.

Có một cơ hội giải thích trực giác rất hay ở đây.

> Mỗi lần cây cao thêm một mức, số nhánh tối thiểu tăng theo phép nhân. Muốn suy từ số khóa trở lại số mức, ta dùng logarit.

Câu này nối được cả định nghĩa độ đầy, phép đếm và kết luận chiều cao.

### 5.4. Vẽ lại phản ví dụ bậc 3

`lec12-s03-05`

Thay dãy ký hiệu ngang mới bổ sung bằng hình cây nhỏ.

- Gốc chứa mốc 3.
- Hai nút trong chứa mốc 2 và mốc 4.
- Bốn lá lần lượt chứa `[1]`, `[2]`, `[3]`, `[4]`.

Nối đầy đủ các con trỏ xuống dưới và liên kết ngang giữa các lá.

Ghi cạnh hình.

- Mỗi nút trong có hai con.
- Mỗi lá có một khóa.
- Cây hợp lệ với bậc 3.
- Có bốn khóa và ba mức.
- Công thức đang xét chỉ cho hai mức.

Bản hiện tại đã có đủ dữ liệu cho phản ví dụ này. Chỉ cần thay cách biểu diễn.

Trang `lec12-s03-05` hiện khá dày, phần cuối gần sát chân trang. Có thể cho phản ví dụ xuất hiện ở lượt bấm cuối, thay thế vùng đại số đã giải thích xong.

---

# IV. Hoàn thiện phần chèn

Chuỗi `lec12-s03-09` đến `lec12-s03-13` tiếp tục là phần tốt nhất của mạch. Lần chỉnh sửa này đã cải thiện đáng kể lưu đồ chung.

Đặc biệt nên giữ trình tự chèn Adams, đọc thuật toán, dự đoán kết quả chèn Lamport rồi xem lời giải.

## 1. Cho sinh viên nhìn thấy trạng thái tràn khi chèn Adams

`lec12-s03-09`

Hình hiện có hai trạng thái trước và sau. Trạng thái quan trọng nhất đối với sinh viên lần đầu học lại nằm giữa hai trạng thái này.

Nên thêm một lượt hiện lá tạm.

\[
[\boxed{\text{Adams}},\ \text{Brandt},\
\text{Califieri},\ \text{Crick}]
\]

Đặt bốn khóa trong một khung chỉ có sức chứa ba khóa. Làm nổi ô vượt sức chứa.

Sau đó kẻ vạch giữa Brandt và Califieri rồi tách thành hai lá.

Sinh viên sẽ tự thấy lý do chia thành hai và hai trước khi gặp công thức làm tròn.

Giữ hai nhãn “chỉ đường” và “trỏ bản ghi”. Bổ sung một con trỏ nhỏ từ Califieri ở lá đến ô bản ghi để giải thích vì sao Califieri phải ở lại lá.

## 2. Minh họa cụ thể việc nối lại các lá

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-13`

Bước “nối lá” trong lưu đồ là một cải tiến tốt. Có thể hoàn thiện bằng cách cho hiện hai trạng thái liên kết.

**Trước khi tách**

Lá Brandt, Califieri, Crick trỏ đến lá Einstein, El Said.

**Sau khi tách**

Lá Adams, Brandt trỏ đến lá Califieri, Crick. Lá Califieri, Crick trỏ tiếp đến lá Einstein, El Said.

Làm mờ mũi tên cũ, làm nổi hai mũi tên mới.

Đặt câu hỏi:

> Nếu quên nối lá Califieri, Crick vào dãy, truy vấn khoảng nào có thể bị thiếu kết quả?

Câu hỏi này giúp sinh viên thấy thao tác cập nhật con trỏ có ảnh hưởng trực tiếp đến tính đúng của thuật toán đã học.

## 3. Giúp sinh viên tự suy ra vì sao chuyển Gold

`lec12-s03-11`, `lec12-s03-12`

Câu hỏi Lamport rất tốt vì buộc sinh viên phân biệt khóa vừa chèn, khóa được chép từ lá và khóa cuối cùng được chuyển lên gốc.

Ở lời giải, nên tận dụng năm con đã được đánh số.

Tô nhẹ ba con đầu thành một nhóm, hai con sau thành nhóm khác. Đặt Gold tại ranh giới hai nhóm.

Cho hiện lần lượt ba nhận xét.

- Ba con đầu cần hai mốc Califieri và Einstein.
- Hai con sau cần một mốc Kim.
- Gold phân cách hai nhóm vừa hình thành.

Từ đó, sinh viên có thể tự kết luận.

> Gold phân cách hai nhóm con, nên sau khi tách, gốc là nơi cần mốc Gold.

Đây cũng là cách giải thích trực quan công thức chọn khóa thứ \(\lceil(n+1)/2\rceil\). Vị trí mốc cần chuyển chính là vị trí kết thúc nhóm con bên trái.

Một chi tiết trình bày nên sửa ở `lec12-s03-12` là mũi tên có nhãn “rời nút trong”. Hiện mũi tên xuất phát gần nút Califieri, Einstein trong hình sau tách, nơi Gold đã không còn xuất hiện. Nên cho Gold di chuyển trực tiếp từ ô được khoanh ở hình cha tạm đến gốc mới ở hình kết quả.

## 4. Minh họa một lần cây thực sự tăng chiều cao

`lec12-s03-10`, `lec12-s03-13`

Cả Adams và Lamport đều kết thúc với chiều cao ba mức. Sinh viên đã biết có nhánh tạo gốc mới trong lưu đồ nhưng chưa được quan sát trường hợp này bằng dữ liệu.

Nên thêm hình nhỏ với cây bậc 4.

**Trước khi chèn**

Gốc đồng thời là lá, chứa `[10, 20, 30]`. Cây có một mức.

**Chèn 25**

Lá tạm chứa `[10, 20, 25, 30]`.

**Sau khi tách**

- Gốc mới chứa mốc 25.
- Lá trái chứa `[10, 20]`.
- Lá phải chứa `[25, 30]`.
- Hai lá được nối với nhau.
- Cây có hai mức.

Dùng một mũi tên đi lên để biểu thị việc tạo gốc mới phía trên.

Đặt kết luận dưới hình.

> Chỉ khi tạo gốc mới, cây mới cao thêm. Mọi lá cùng tăng một mức nên cây vẫn cân bằng.

Ví dụ này còn cho phép sinh viên kiểm tra trực tiếp nhánh vừa được sửa trong lưu đồ.

## 5. Hoàn thiện bảng tính đúng

`lec12-s03-13`

Hai hàng đầu của cột “Chia” vẫn rất dễ được hiểu là cùng chia số khóa.

Nên ghi trực tiếp đơn vị vào ví dụ.

- Tách lá — 4 **khóa** thành 2 khóa và 2 khóa.
- Tách nút trong — 5 **con** thành 3 con và 2 con.

Ở dòng đưa lên cha, đặt một trục khoảng khóa với một vạch mới \(K'\) chia khoảng cũ thành hai phần.

Ở hàng tách lá, bổ sung vào cột “Giữ” tính chất thứ tự và liên kết giữa các lá.

Nên thêm một câu giải thích vì sao thuật toán dừng.

> Mỗi lần tách lan lên, ta chuyển sang một mức cao hơn. Khi tới gốc, nếu cần thì tạo gốc mới rồi kết thúc.

Như vậy, sinh viên có thể kiểm tra cả tính hợp lệ của cây kết quả lẫn việc thuật toán luôn kết thúc.

## 6. Thêm một phép kiểm tra sau khi chèn

`lec12-s03-12`, `lec12-s03-13`

Đề xuất này từ vòng trước đặc biệt phù hợp với bản hiện tại vì các hình đã đủ dữ liệu để thực hiện.

Sau khi giải thích Gold được chuyển lên gốc, đặt câu hỏi.

> Bây giờ tìm lại Katz. Đường tìm có thay đổi không? Số khối cần đọc có thay đổi không?

Cho hiện hai đường tìm cạnh nhau.

**Trước khi chèn**

Mozart → Einstein, Gold → Gold, Katz, Kim.

**Sau khi chèn Lamport**

Gold, Mozart → Kim → Gold, Katz.

Cả hai đường đều đi qua ba khối chỉ mục.

Có thể hỏi tiếp với khoảng [Eklund, Lamport] đã đề xuất.

- Trước khi chèn, truy vấn cho bốn tên.
- Sau khi chèn, truy vấn cho năm tên, có thêm Lamport.
- Đường quét ngang vẫn đi qua các lá theo đúng thứ tự.

Nếu dùng quy tắc quét đến khóa đầu tiên vượt đầu phải, số khối chỉ mục được đọc trong ví dụ này tăng từ năm lên sáu, dù chiều cao cây vẫn là ba.

Đây là một kết quả rất có ích về mặt sư phạm. Sinh viên thấy rằng chiều cao quyết định chi phí đi xuống, còn số lá cần quét phụ thuộc vào cách phân bố các khóa và độ rộng khoảng.

---

# V. Đề xuất về mạch dẫn dắt và trình bày trực quan

## 1. Sắp xếp lại theo trình tự câu hỏi của người học

Tôi đề nghị trình tự sau, có thể thực hiện chủ yếu bằng việc chuyển nội dung giữa các trang hiện có.

### Bước 1. Vì sao chỉ mục cần thay đổi khi chèn?

`lec12-s03-00`, `lec12-s03-01`

Tìm 58583, thử chèn 60000, quan sát khối dưới và khối trên cùng bị tràn.

### Bước 2. Một B+-Tree được tổ chức như thế nào?

`lec12-s03-03`, sau đó `lec12-s03-02`

Xem cây giảng viên, phóng to nút Einstein, Gold, nhận diện mốc, con trỏ, lá và khối dữ liệu. Sau đó khái quát thành bảng định nghĩa.

### Bước 3. Muốn tìm Katz phải đọc bao nhiêu khối?

Phần tìm điểm của `lec12-s03-06` và `lec12-s03-07`.

Lần theo đường tìm, đếm khối, suy ra chi phí.

### Bước 4. Làm sao biết cây sẽ không quá cao?

`lec12-s03-04`, `lec12-s03-05`

Đếm số khóa tối thiểu của cây hai, ba, bốn mức rồi tổng quát hóa thành định lý.

Lúc này sinh viên đã biết chiều cao quyết định số lần đọc nên có lý do để quan tâm đến cận chiều cao.

### Bước 5. Muốn lấy cả một khoảng thì sao?

Phần tìm khoảng của `lec12-s03-06` và `lec12-s03-08`.

Đi xuống một lần, đi ngang qua các lá, đếm khóa, đếm khối chỉ mục, sau đó lấy bản ghi.

### Bước 6. Lá đầy thì làm gì?

`lec12-s03-09`

Chèn Adams, quan sát lá tràn, tách lá, nối lại các lá và chép mốc lên cha.

### Bước 7. Nếu cha cũng đầy thì làm gì?

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`

Đọc lưu đồ, dự đoán kết quả chèn Lamport rồi đối chiếu lời giải.

### Bước 8. Sau khi chèn, tại sao vẫn tìm đúng và tìm nhanh?

`lec12-s03-13`

Kiểm tra độ đầy, khoảng khóa, liên kết lá, chiều cao và thử tìm lại Katz.

## 2. Tăng diện tích dành cho những hình có thao tác

**Trang liên quan:** `lec12-s03-01`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-12`.

Trong các ảnh 1600 × 900, nhiều chữ ở hình chỉ cao khoảng 15–18 pixel. Khi chiếu trong phòng học, sinh viên ngồi cuối lớp có thể đọc được phần diễn giải bên trái nhưng khó đọc chính những khóa đang được thao tác.

Một số trang còn nhiều khoảng trắng có thể tận dụng.

- `lec12-s03-01` đặt hai hình nhỏ cạnh nhau trong nửa phải trang.
- `lec12-s03-03` có hình cây đầy đủ nhưng nhãn khoảng và con trỏ nhỏ.
- `lec12-s03-06` yêu cầu phân biệt mờ, đậm, gạch ngang và nét đứt trong những ô nhỏ.
- `lec12-s03-09` thu hai trạng thái trước và sau vào nửa phải trang.
- `lec12-s03-12` có ba trạng thái hữu ích nhưng phần hình sau tách còn nhỏ.

Nên thử bố cục chung cho những trang này.

- Tiêu đề và một câu nhiệm vụ ở phía trên.
- Hình cây chiếm gần toàn bộ chiều rộng.
- Một hoặc hai dòng giải thích ở phía dưới.
- Giữ nguyên vị trí những nút không thay đổi qua các lượt bấm.

Với Adams, dùng một hình cây thay đổi qua từng lượt. Với Lamport, giữ ba trạng thái vì sinh viên cần đối chiếu lá tạm, cha tạm và cây sau tách.

## 3. Thống nhất ý nghĩa của màu và mũi tên

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`.

Bản hiện tại dùng viền đậm, nền xám và nét đứt khá nhất quán. Tuy nhiên, viền đậm đang đảm nhận nhiều vai trò, chẳng hạn nút đang đọc, khóa khớp, khóa mới chèn và mốc được đưa lên.

Có thể dùng các quy ước xuyên suốt sau.

- Xanh đậm cho đường đang tìm và nút đang đọc.
- Xanh lá cho khóa khớp hoặc khóa vừa chèn.
- Cam cho vị trí tràn và mốc đang được đưa lên.
- Xám nhạt cho phần cây không tham gia thao tác.
- Mũi tên đi xuống cho con trỏ đến cây con.
- Mũi tên ngang cho liên kết giữa các lá.
- Mũi tên đi lên có nhãn “chép” hoặc “chuyển” cho việc cập nhật cha.

Kết hợp màu với viền và nhãn chữ để hình vẫn đọc được trên máy chiếu có độ tương phản thấp.

## 4. Biến trang cuối thành câu trả lời cho câu hỏi mở đầu

`lec12-s03-00`, `lec12-s03-01`, `lec12-s03-13`

Dòng hiện tại

\[
N=12\to13\to14,\qquad h_i=3
\]

rất đáng giữ.

Nên bổ sung ba hình cây thu nhỏ đặt cạnh nhau.

- Ban đầu có 12 khóa, năm lá, cao ba mức.
- Sau Adams có 13 khóa, sáu lá, cao ba mức.
- Sau Lamport có 14 khóa, bảy lá, cao ba mức.

Chỉ làm nổi những nút thay đổi sau mỗi phép chèn.

Phía dưới hình, ghi ba câu.

> **Tìm một khóa.** Đi xuống một nhánh ở mỗi mức.
> **Tìm một khoảng.** Đi xuống một lần rồi đi ngang qua các lá.
> **Chèn một khóa.** Tách nút tràn và cập nhật các mốc phía trên.

Dòng cuối trả lời câu hỏi mở đầu.

> Mọi lá luôn cùng mức và các nút khác gốc có độ đầy tối thiểu. Vì vậy, khi dữ liệu tăng, chiều cao cây vẫn tăng chậm.

Sinh viên có thể dùng chính trang này để kể lại toàn bộ mạch.

---

# VI. Kết luận và chấm điểm

Bản hiện tại có nền tảng toán học tốt, ví dụ xuyên suốt nhất quán và phần chèn đã tương đối dễ thực hiện theo. Lưu đồ mới ở `lec12-s03-10` là thay đổi thành công nhất của vòng chỉnh sửa này.

So với lần trước, sinh viên đã có thể giải thích tốt hơn quá trình thu hẹp vùng tìm kiếm, phạm vi so sánh số lần đọc, cách xử lý khi nút vừa tách là gốc và cấu trúc phản ví dụ bậc 3.

**Điểm hạn chế lớn nhất còn lại là sinh viên có thể làm theo ví dụ nhưng chưa luôn tự giải thích được vì sao cần cấu trúc đó, vì sao thuật toán thực hiện từng bước và vì sao chi phí có từng số hạng như vậy.**

Nếu chỉ có thời gian cho một vòng chỉnh sửa nữa, tôi đề nghị tập trung vào năm việc theo thứ tự sau.

1. Minh họa chèn 60000 làm tràn khối và ảnh hưởng đến mức trên ở `lec12-s03-01`.
2. Phóng to nút Einstein, Gold, giải thích mốc và con trỏ ở `lec12-s03-02`.
3. Ghép từng thuật toán tìm với hình và phép đếm của nó, đổi khoảng thành [Eklund, Lamport] ở `lec12-s03-06` đến `lec12-s03-08`.
4. Cho sinh viên đếm 4, 8, 16 khóa trên hình trước khi chứng minh ở `lec12-s03-04`, `lec12-s03-05`.
5. Minh họa một lần tạo gốc mới và tìm lại Katz sau khi chèn ở `lec12-s03-10`, `lec12-s03-13`.

So với điểm lần trước, tôi tăng điểm cân bằng trực giác–chứng minh nhờ phản ví dụ cụ thể hơn và tăng điểm từ lý thuyết đến thuật toán nhờ lưu đồ chèn đã được sửa đúng. Ba tiêu chí có điều kiện dựa trên khả năng tự kể lại từ mặt trang vẫn chưa đạt ngưỡng 9.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

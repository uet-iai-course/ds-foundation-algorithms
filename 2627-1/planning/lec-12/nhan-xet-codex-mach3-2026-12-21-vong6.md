# Nhận xét của Codex: mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 14 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach3-2026-12-21-vong5.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,2; Liên kết ví dụ–toán 8,9; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,2. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Báo cáo dựa trên 14 ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được [bản bài giảng trên web](https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3). Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên tôi đánh giá trạng thái cuối của từng trang. Những lượt bấm được mô tả dưới đây là phương án đề xuất.

# I. Kể lại như sinh viên

## 1. Ý đồ của phần này

Khi dữ liệu lớn, bản thân chỉ mục cũng chiếm nhiều khối, nên em muốn tìm được bản ghi mà chỉ cần đọc một số ít khối. Khi chèn thêm dữ liệu, em còn muốn giữ được đường tìm ngắn dù các khối có thể bị đầy. Phần này đi từ chỉ mục nhiều mức đến B+-Tree, giải thích cách giới hạn chiều cao, tìm một khóa, tìm một khoảng, tính chi phí đọc và duy trì cấu trúc cây khi chèn.

Tuy nhiên, chỉ mục nhiều mức đã giúp em tìm trong ba lần đọc, vậy một lần chèn cụ thể khiến cấu trúc đó khó duy trì như thế nào và vì sao em cần chuyển sang B+-Tree — **không rút ra được từ trang chiếu** (`lec12-s03-00`, `lec12-s03-01`, `lec12-s03-02`).

## 2. Các phương pháp và thuật toán

### 2.1. Tìm nhị phân trên chỉ mục dày

`lec12-s03-01`

**Ý tưởng.** Sau mỗi lần đọc, em thu hẹp vùng còn phải tìm xuống khoảng một nửa.

Em thấy chỉ mục dày có mười nghìn khối. Lúc đầu em phải xét cả mười nghìn khối, sau đó còn khoảng năm nghìn khối, rồi tiếp tục thu hẹp cho đến khi chỉ còn một khối.

Trong trường hợp tốn nhiều lần đọc nhất, em cần đọc mười bốn khối chỉ mục.

Cách làm này giúp em tránh phải đọc lần lượt toàn bộ chỉ mục.

Chỉ mục dày chứa những mục gì, mỗi lần em đọc khối nào và dựa vào thông tin nào trong khối để quyết định bỏ nửa bên trái hay bên phải — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.2. Chỉ mục thưa và chỉ mục nhiều mức

`lec12-s03-01`

**Ý tưởng.** Dùng một chỉ mục nhỏ hơn để chỉ đường đến đúng khối của mức dưới.

Em tìm mã 58583 theo hình bên phải.

1. Xem bốn mốc 10101, 22222, 45565 và 76766.
2. Chọn 45565 vì đây là mốc lớn nhất chưa vượt quá mã cần tìm.
3. Theo con trỏ đến khối số 3.
4. Tìm thấy 58583 trong khối này.

Cách làm đúng vì tệp được xếp theo mã. Mã em tìm nằm sau mốc bắt đầu khối 3 và trước mốc bắt đầu khối 4.

Nếu chỉ mục vẫn còn lớn, em có thể lập thêm một chỉ mục thưa phía trên. Em tiếp tục cho đến khi mức trên cùng chỉ chiếm một khối.

Khi tìm, em đi từ trên xuống, mỗi mức đọc một khối. Trong ví dụ một triệu bản ghi, em chỉ cần đọc ba khối chỉ mục.

Khác với cách chia đôi liên tiếp, ở đây một lần đọc giúp em chọn giữa nhiều khối của mức dưới.

Khi chèn thêm một mã vào khối đầy, những mục nào ở mức trên phải thay đổi và vì sao việc sửa đổi có thể tiếp tục lan lên — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.3. Tổ chức chỉ mục bằng B+-Tree

`lec12-s03-02`, `lec12-s03-03`

**Ý tưởng.** Tổ chức chỉ mục thành một cây nhiều nhánh, giới hạn sức chứa của từng nút và giữ mọi lá ở cùng một mức.

Em đọc cây giảng viên như sau.

1. Gốc Mozart chia các tên thành hai nhóm.
2. Nút Einstein, Gold chia nhóm bên trái thành ba nhóm nhỏ hơn.
3. Nút Srinivasan chia nhóm bên phải thành hai nhóm nhỏ hơn.
4. Mười hai tên nằm trong năm lá ở mức cuối.
5. Các lá nối với nhau theo thứ tự tên.
6. Từ một tên trong lá, em có thể theo con trỏ đến khối dữ liệu chứa bản ghi.

Một nút có thể chỉ đường đến nhiều nhánh nên cây quản lý được nhiều tên với ít mức. Mọi lá cùng mức nên các đường từ gốc đến lá đều dài như nhau.

So với chỉ mục nhiều mức vừa học, B+-Tree có thêm quy định về số con, số khóa tối thiểu và tối đa, cùng cách xử lý khi nút bị tràn.

Em thấy Gold xuất hiện ở cả nút trong và lá. Sau khi xem ví dụ Adams ở `lec12-s03-09`, em hiểu mốc ở nút trong dùng để chỉ đường, còn khóa ở lá dùng để trỏ đến bản ghi.

Em vẫn còn hai câu hỏi.

- Vì sao chỉ mục thưa có một mục cho mỗi khối bên dưới, còn nút trong có ba con lại chỉ lưu hai mốc — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`, `lec12-s03-03`).
- Quy tắc tổng quát để chọn giá trị mốc từ các cây con và lý do giới hạn độ đầy tối thiểu ở khoảng một nửa — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).

### 2.4. Tìm một khóa

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Mỗi lần đọc một nút, em chỉ đi tiếp theo nhánh còn có khả năng chứa khóa cần tìm.

Em tìm Katz như sau.

1. Đọc gốc Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Đọc nút Einstein, Gold. Katz đứng sau Gold nên chọn nhánh cuối.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Theo con trỏ của Katz đến khối dữ liệu số 3.

Nếu tới lá mà không có tên cần tìm, em báo không tìm thấy.

Cách làm đúng vì sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn nằm trong cây con vừa chọn. Các nhánh bị bỏ qua không thể chứa Katz.

So với tìm nhị phân, một lần đọc nút có thể chia vùng tìm kiếm thành nhiều phần hơn.

Em kể lại được đầy đủ ví dụ này khi ghép ba trang trên. Riêng trang mang tiêu đề thuật toán tìm đang minh họa việc tìm một khoảng.

### 2.5. Tìm một khoảng khóa

`lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Đi từ gốc xuống nơi bắt đầu một lần, sau đó đi ngang qua các lá liên tiếp để lấy kết quả.

Với khoảng từ El Said đến Kim, em thực hiện như sau.

1. Từ gốc, tìm đến lá chứa El Said.
2. Bỏ qua Einstein và lấy El Said.
3. Sang lá kế tiếp, lấy Gold, Katz và Kim.
4. Sang lá tiếp theo, thấy Mozart đã vượt Kim nên dừng.

Em thu được bốn tên.

Cách làm này có tác dụng vì các lá nối với nhau theo thứ tự khóa. Khi gặp một tên vượt giới hạn trên, những tên phía sau cũng sẽ vượt giới hạn đó.

So với tìm riêng từng tên, em tránh được việc quay lại gốc nhiều lần.

Em còn ba thắc mắc.

- Nếu đầu trái của khoảng không tồn tại, em bắt đầu lấy từ khóa nào — **không rút ra được từ trang chiếu** (`lec12-s03-06`).
- Nếu lá đầu không có khóa nào đủ lớn, em sang lá kế hay kết luận không có kết quả — **không rút ra được từ trang chiếu** (`lec12-s03-06`).
- Khi đã lấy được Kim và biết các khóa ở lá đôi một khác nhau, vì sao em vẫn phải đọc thêm lá Mozart — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

### 2.6. Lấy bản ghi bằng chỉ mục phân cụm và không phân cụm

`lec12-s03-08`

**Ý tưởng.** Sau khi tìm được các khóa, chi phí lấy bản ghi còn phụ thuộc vào cách bố trí chúng trong tệp dữ liệu.

Nếu tệp được xếp theo khóa, em có thể đọc một nhóm khối chứa các bản ghi cần lấy.

Nếu tệp được xếp theo thứ tự khác, em theo từng con trỏ để xác định khối dữ liệu tương ứng.

Trong ví dụ trên trang, em thấy bốn tên được ánh xạ như sau.

- El Said nằm trong khối 2.
- Gold cũng nằm trong khối 2.
- Katz nằm trong khối 3.
- Kim nằm trong khối 4.

Như vậy, bốn tên chỉ nằm trong ba khối dữ liệu khác nhau.

Em hiểu vì sao số bản ghi khớp có thể lớn hơn số khối dữ liệu chứa chúng.

Tuy nhiên, trong ví dụ này em có phải đọc lại khối 2 khi lấy Gold hay không, thời gian thực tế là bao nhiêu và điều kiện nào cho phép trường hợp phân cụm chỉ chịu một lần chi phí ban đầu — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 2.7. Chèn khóa và tách lá

`lec12-s03-09`, `lec12-s03-10`

**Ý tưởng.** Khi một lá vượt sức chứa, em chia nó thành hai lá cùng mức và bổ sung một mốc ở cha để tìm được lá mới.

Em chèn Adams như sau.

1. Tìm đến lá đầu chứa Brandt, Califieri và Crick.
2. Đặt Adams vào đầu lá theo thứ tự tên.
3. Lá có bốn tên, vượt sức chứa ba tên.
4. Giữ Adams và Brandt ở lá cũ.
5. Đưa Califieri và Crick sang lá mới bên phải.
6. Nối lá cũ với lá mới, rồi nối lá mới với lá Einstein, El Said.
7. Chép Califieri lên cha và thêm đường dẫn đến lá mới.
8. Cha có bốn con, vẫn vừa chỗ nên dừng.

Califieri ở cha giúp chỉ đường, còn Califieri ở lá dùng để trỏ đến bản ghi. Vì vậy, sau khi chép lên cha, Califieri vẫn phải được giữ ở lá.

Nếu chèn vào một lá còn chỗ thì em có thể dừng ngay sau khi chèn.

Khác với tìm kiếm, thao tác chèn có thể phải đi ngược lên để sửa nút cha.

### 2.8. Tách nút trong và tạo gốc mới

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`, `lec12-s03-13`

**Ý tưởng.** Nếu việc thêm một lá làm cha tràn, em tiếp tục chia các con của cha thành hai nhóm rồi chuyển mốc phân cách lên mức trên.

Em chèn Lamport vào cây đã có Adams.

1. Tìm đến lá Gold, Katz, Kim.
2. Thêm Lamport vào cuối lá.
3. Chia thành hai lá Gold, Katz và Kim, Lamport.
4. Chép Kim lên cha.
5. Cha có năm con, vượt sức chứa bốn con.
6. Chia năm con thành nhóm ba con và nhóm hai con.
7. Nhóm ba con cần hai mốc Califieri và Einstein.
8. Nhóm hai con cần một mốc Kim.
9. Gold nằm giữa hai nhóm nên được chuyển lên gốc để phân cách chúng.
10. Gốc trở thành Gold, Mozart.

Vậy đáp án cho câu hỏi là **Gold**.

Em hiểu được vì sao Kim được chép lên còn Gold được chuyển lên. Kim vẫn nằm ở lá. Gold rời nút trong cũ nhưng tên Gold trong lá vẫn còn.

Nếu nút vừa tách là gốc, em tạo gốc mới có hai con. Nếu chưa phải gốc, em đưa mốc và con trỏ lên cha, kiểm tra cha có tràn không rồi tiếp tục nếu cần.

Mỗi lần xử lý tràn ở mức cao hơn, em tiến gần gốc hơn. Khi tạo gốc mới, tất cả các lá cùng tăng một mức nên cây vẫn cân bằng.

Em kể lại được quy tắc tạo gốc mới từ lưu đồ. Tuy nhiên, một lần tạo gốc mới cụ thể với các khóa trước và sau khi chèn — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`).

## 3. Kể lại các công thức chính bằng lời

### 3.1. Số khối của chỉ mục nhiều mức

`lec12-s03-01`

\[
\lfloor\log_2 10\,000\rfloor+1=14>3
\]

Em hiểu các con số trên trang như sau.

- Một triệu là số bản ghi.
- Một trăm là số mục chứa trong mỗi khối chỉ mục.
- Nếu mỗi bản ghi có một mục thì cần 10.000 khối chỉ mục dày.
- Mỗi khối bên dưới có một mục chỉ đường ở trên, nên mức tiếp theo cần 100 khối.
- Một khối trên cùng đủ để chỉ đường đến 100 khối đó.

Ở vế trái, logarit cơ số hai gắn với quá trình chia đôi. Lấy phần nguyên rồi cộng một để tính cả lần xét khối cuối cùng.

Chữ “Tối đa” cho em biết 14 là số lần đọc trong trường hợp xấu nhất.

Em dùng kết quả để so sánh tối đa 14 lần đọc với 3 lần đọc qua ba mức chỉ mục. Cả hai đều chưa tính lần đọc khối dữ liệu.

Giả thiết mỗi bản ghi có đúng một mục trong chỉ mục dày và cách thực hiện một lần đọc để chia đôi vùng tìm kiếm — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 3.2. Sức chứa của nút và chiều cao cây

`lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là số con tối đa của một nút trong.

- \(n-1\) là số khóa tối đa của một lá.
- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu của lá khác gốc, bằng một nửa sức chứa làm tròn lên.
- \(\lceil n/2\rceil\) là số con tối thiểu của nút trong khác gốc.
- Nếu gốc là lá, nó có thể chứa từ không đến \(n-1\) khóa.
- Nếu gốc là nút trong, nó phải có từ hai đến \(n\) con.

Với bậc 4, một lá thông thường có hai hoặc ba khóa, một nút trong có từ hai đến bốn con.

Em dùng những số này để phát hiện nút tràn và kiểm tra hai nút sau khi tách có hợp lệ không.

\(h_i\) là số mức của cây chỉ mục, tính gốc là mức một và tính cả mức lá. Cây giảng viên có ba mức. Khối dữ liệu nằm ngoài cây chỉ mục nên không được tính vào chiều cao.

### 3.3. Khoảng khóa và quy tắc chọn con

`lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`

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

Từ công thức và hình ba con, hai mốc, em suy ra một nút có \(p\) con cần \(p-1\) mốc thực sự.

### 3.4. Cận chiều cao

`lec12-s03-04`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

- \(N\) là tổng số khóa ở các lá.
- \(h_i\) là số mức của cây chỉ mục.
- Cơ số logarit là số con tối thiểu của một nút trong khác gốc.
- Logarit giúp suy ngược từ số khóa về số mức.
- Làm tròn lên để có một giới hạn nguyên cho chiều cao.

Công thức áp dụng khi bậc ít nhất là 4 và có ít nhất hai khóa.

Với 12 tên và bậc 4, công thức cho cận bốn mức. Cây thực tế trong hình có ba mức.

Với một triệu khóa và bậc 100, công thức cũng cho cận bốn mức. Em còn kiểm tra được liệu ba mức có đủ hay không bằng phép tính

\[
100^2\cdot99=990\,000<10^6.
\]

Gốc có tối đa 100 con. Mỗi con lại có tối đa 100 con nên cây ba mức có nhiều nhất 10.000 lá. Mỗi lá chứa tối đa 99 khóa.

Ba mức không đủ chứa một triệu khóa, trong khi cận trên cho phép nhiều nhất bốn mức. Vậy cây này có đúng bốn mức.

Em dùng chiều cao để giới hạn số khối chỉ mục phải đọc khi tìm một khóa.

Khi quay lại `lec12-s03-01`, em nhận ra ví dụ đầu tính 100 mục một khối, còn lá của cây bậc 100 chỉ chứa tối đa 99 khóa. Tuy nhiên, lợi ích cụ thể khiến em nên chọn cấu trúc cần bốn mức khi cách trước chỉ cần ba mức — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-04`).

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
- Khi bậc ít nhất là 4, hai lần số khóa tối thiểu mỗi lá lớn hơn \(\delta\).

Nhờ dấu lớn hơn nghiêm ngặt, sau khi lấy logarit, em biết chiều cao trừ một nhỏ hơn logarit của số khóa. Vì chiều cao là số nguyên nên em thu được cận đã nêu.

Trường hợp cây chỉ có một mức được xét riêng vì gốc cũng là lá. Với ít nhất hai khóa, cận logarit làm tròn lên vẫn ít nhất bằng một.

Em kiểm tra cây giảng viên bằng phép tính

\[
2\cdot2^2\cdot2=16>12.
\]

Nếu cây bậc 4 có bốn mức, nó phải có ít nhất 16 khóa. Cây chỉ có 12 khóa nên chưa thể cao bốn mức.

Với bậc 3, hai lần số khóa tối thiểu mỗi lá chỉ bằng số con tối thiểu của nút trong. Dấu lớn hơn nghiêm ngặt bị mất.

Em kiểm tra được phản ví dụ trực tiếp trên hình.

1. Gốc chứa mốc 3 và có hai con.
2. Hai nút trong chứa mốc 2 và mốc 4, mỗi nút có hai con.
3. Bốn lá lần lượt chứa 1, 2, 3, 4 và nối với nhau.
4. Cây có ba mức trong khi công thức chỉ cho hai mức.

Đây là lý do định lý không áp dụng cho bậc 3.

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

Em phân biệt được bốn kết quả, năm khối thực đọc theo cách quét trong hình và sáu khối theo cận trên khi quay lại hình ở `lec12-s03-06`.

Điều kiện để có thể bỏ qua lần đọc lá cuối — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

### 3.8. Chi phí lấy bản ghi sau khi tìm khoảng

`lec12-s03-08`

\[
t_S+b\,t_T,\qquad
T_{(4)}\le m(t_S+t_T)
\]

Ở biểu thức thứ nhất, \(b\) là số khối dữ liệu chứa các bản ghi khớp. Em tính một lần chi phí \(t_S\) và \(b\) lần chi phí \(t_T\).

Ở biểu thức thứ hai, trường hợp tốn kém nhất được tính như mỗi khóa khớp cần đọc một khối riêng.

Trong ví dụ,

\[
(\text{El Said},\text{Gold},\text{Katz},\text{Kim})
\mapsto(2,2,3,4).
\]

Em thấy bốn bản ghi thuộc ba khối dữ liệu khác nhau.

Phần tìm và quét chỉ mục đã đọc năm khối, mất 20,5 mili giây. Chi phí lấy bản ghi được ký hiệu là \(T_{(4)}\) và được giới hạn bởi

\[
T_{(4)}\le4\cdot4{,}1=16{,}4\ \mathrm{ms}.
\]

Vì vậy,

\[
5\cdot4{,}1+T_{(4)}
\le20{,}5+16{,}4
=36{,}9\ \mathrm{ms}.
\]

Em hiểu 36,9 mili giây là giới hạn trên theo đường quét đã minh họa.

Tuy nhiên, phép ánh xạ có hai số 2 trong khi công thức vẫn dùng bốn lần đọc. Cách tận dụng việc hai bản ghi nằm chung khối để tính một chi phí sát hơn, cũng như lý do trường hợp phân cụm chỉ cần tính \(t_S\) một lần — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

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

Em hiểu phép tính ở trang Lamport

\[
(3-1)+1+(2-1)=4.
\]

- Ba con bên trái cần hai mốc.
- Một mốc Gold phân cách hai nhóm.
- Hai con bên phải cần một mốc.
- Tổng cộng vẫn đủ bốn mốc của cha tạm.

Nhờ đó, em kiểm tra được Gold đã được đặt đúng nơi sau khi tách.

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

**Bản này có hai cải tiến rõ ràng, tập trung ở phản ví dụ chiều cao và chi phí lấy bản ghi.** Cả hai đều giải quyết những vấn đề cụ thể đã được chỉ ra ở lần nhận xét trước.

Đặc biệt, phản ví dụ bậc 3 hiện đã đủ hình để sinh viên tự kiểm tra. Biểu thức chi phí truy vấn khoảng cũng đã được sửa thành một bất đẳng thức hoàn chỉnh về mặt toán học.

Tuy nhiên, trong năm ưu tiên lớn ở cuối nhận xét trước, chưa có ưu tiên nào được xử lý trọn vẹn. Những vấn đề về động cơ sử dụng B+-Tree, trình tự học thuật toán tìm kiếm và cách dẫn từ hình sang công thức vẫn gần như nguyên vẹn.

## 2. Những đề xuất đã được thực hiện tốt

### 2.1. Hoàn thiện hình phản ví dụ bậc 3

`lec12-s03-05`

**Mức thực hiện rất tốt.**

Nhận xét trước đề nghị thêm sáu cạnh nối cha với con và ba mũi tên ngang giữa bốn lá.

Bản hiện tại đã thực hiện đầy đủ.

Sinh viên có thể kiểm tra trực tiếp trên hình.

- Gốc có hai con.
- Hai nút trong khác gốc đều có hai con.
- Mỗi lá chứa một khóa, hợp lệ với bậc 3.
- Bốn lá cùng mức và nối theo thứ tự.
- Cây cao ba mức dù chỉ có bốn khóa.

Điểm đáng giá nhất là sinh viên hiện có thể kiểm tra phản ví dụ có thực sự thỏa định nghĩa B+-Tree hay không. Đây là một bước quan trọng khi học cách bác bỏ một mệnh đề toán học.

Phần còn có thể cải thiện là đặt một câu giải thích ngay cạnh cây.

> Bậc 3 cho phép mỗi lá chỉ có một khóa. Vì vậy, bốn khóa đã đủ để tạo cây ba mức.

Câu này giúp sinh viên nhận ra nguyên nhân khiến bất đẳng thức nghiêm ngặt trong chứng minh bị mất.

### 2.2. Sửa biểu thức chi phí truy vấn khoảng

`lec12-s03-08`

**Mức thực hiện rất tốt về toán học.**

Lần trước, biểu thức có cụm ký hiệu \(+\le\) do thiếu tên đại lượng chi phí lấy bản ghi.

Bản hiện tại đã đưa vào \(T_{(4)}\) và viết

\[
5\cdot4{,}1+T_{(4)}
\le20{,}5+16{,}4=36{,}9\ \mathrm{ms}.
\]

Đây là cách sửa đúng và cần thiết.

Sinh viên hiện có thể phân biệt hai phần.

- Năm lần đọc chỉ mục là số lần đọc xác định theo hình minh họa.
- Thời gian lấy bản ghi là đại lượng đang được chặn trên.

Nên tiếp tục giữ cấu trúc toán học này. Có thể đổi \(T_{(4)}\) thành \(T_{\text{dữ liệu}}\) để sinh viên đọc được ý nghĩa ngay tại công thức.

## 3. Những đề xuất đã được thực hiện một phần

### 3.1. Cho biết bốn bản ghi nằm ở đâu

`lec12-s03-08`

**Mức thực hiện khá, có thêm một cơ hội sư phạm đáng khai thác.**

Bản hiện tại đã bổ sung

\[
(\text{El Said},\text{Gold},\text{Katz},\text{Kim})
\mapsto(2,2,3,4).
\]

Đây là tiến bộ thực chất. Lần trước, sinh viên chỉ biết có bốn bản ghi và chi phí lấy chúng không vượt quá bốn lần đọc. Bây giờ, sinh viên đã biết địa chỉ khối của từng bản ghi.

Việc cho El Said và Gold cùng nằm trong khối 2 đặc biệt hữu ích. Nó tạo ra một ví dụ tự nhiên để giải thích sự khác nhau giữa số bản ghi, số khối dữ liệu và số lần đọc.

Tuy nhiên, trang hiện dừng ngay trước bước suy luận quan trọng nhất.

> Em đã biết chỉ có ba khối dữ liệu khác nhau. Tại sao phép tính vẫn dùng bốn lần đọc?

Cận trên bốn lần đọc vẫn đúng. Việc không giải thích thêm khiến sinh viên khó hiểu mục đích của phép ánh xạ vừa được bổ sung.

Đây là điểm nên hoàn thiện ngay trong vòng chỉnh sửa tiếp theo.

### 3.2. Minh họa hai cách bố trí dữ liệu

`lec12-s03-08`

**Mức thực hiện còn hạn chế.**

Phép ánh xạ mới giúp sinh viên hình dung một cách bố trí dữ liệu cụ thể. Tuy nhiên, trang chưa đặt hai cách bố trí phân cụm và không phân cụm cạnh nhau.

Đặc biệt, dãy khối 2, 2, 3, 4 lại tạo cảm giác các bản ghi đang nằm khá gần nhau. Chỉ nhìn bốn kết quả này, sinh viên khó nhận ra vì sao ví dụ được xếp vào trường hợp không phân cụm.

Cần bổ sung hình thể hiện thứ tự của cả tệp hoặc dùng các địa chỉ rải rác hơn.

## 4. Những điểm tốt từ vòng trước đã được giữ lại

Các thành phần sau đã được ghi nhận trong `nhan-xet-truoc.md` và tiếp tục xuất hiện trong bản hiện tại.

- `lec12-s03-01` có chữ “Tối đa”, ngoặc đếm ba khối chỉ mục và chú thích chưa tính dữ liệu.
- `lec12-s03-03` đánh số bốn lần đọc khi tìm Katz.
- `lec12-s03-04` dùng sức chứa tối đa của cây ba mức để chứng minh một triệu khóa cần đúng bốn mức.
- `lec12-s03-05` dùng số khóa tối thiểu để loại trừ cây bốn mức đối với ví dụ 12 tên.
- `lec12-s03-06`, `lec12-s03-08` phân biệt chữ cái chỉ thao tác và chữ số chỉ thành phần chi phí.
- `lec12-s03-09` phân biệt vai trò chỉ đường và trỏ bản ghi của Califieri.
- `lec12-s03-10` có bước nối lá, kiểm tra gốc và phân biệt chép với chuyển.
- `lec12-s03-11` đặt câu hỏi dự đoán trước khi xem lời giải.
- `lec12-s03-12` giải thích Gold bằng cách đếm số mốc cần thiết trong từng nhóm con.
- `lec12-s03-13` tổng kết độ đầy, khoảng khóa và chiều cao sau hai phép chèn.

Trong số này, phần giải thích Gold vẫn là mẫu trình bày thành công nhất để áp dụng cho những nội dung khác.

## 5. Những đề xuất chưa được thực hiện đáng kể

### Về động cơ và cấu trúc cây

- `lec12-s03-00` vẫn hứa tìm một khoảng bằng vài lần đọc mà chưa nêu sự phụ thuộc vào số kết quả.
- `lec12-s03-01` chưa minh họa một lần chèn làm tràn khối dưới và ảnh hưởng đến mức trên.
- `lec12-s03-01` chưa có một lần thực hiện tìm nhị phân trên khối.
- `lec12-s03-02` vẫn bắt đầu bằng bảng định nghĩa trước khi sinh viên được nhìn cấu tạo một nút.
- `lec12-s03-02`, `lec12-s03-03` chưa giải thích trực tiếp sự chuyển đổi từ mỗi khối một mốc sang ba con hai mốc.
- `lec12-s03-02` chưa phát biểu rõ thứ tự khóa và liên kết lá.

### Về tìm kiếm và chi phí

- `lec12-s03-06` vẫn ghép phần chữ tìm điểm với hình tìm khoảng.
- `lec12-s03-06` vẫn dùng khoảng có cả hai đầu mút tồn tại.
- `lec12-s03-07` vẫn đặt bất biến tìm kiếm sau bảng chi phí.
- `lec12-s03-07` chưa giải thích tham số thời gian và phép so sánh `takes`.
- `lec12-s03-08` chưa đặt hình quét lá cạnh phép đếm số khối.
- `lec12-s03-08` chưa phân biệt đầy đủ chi phí của ví dụ cụ thể và cận tổng quát.

### Về chiều cao và phép chèn

- `lec12-s03-04`, `lec12-s03-05` chưa cho sinh viên đếm số khóa tối thiểu trên các cây trước khi gặp logarit.
- `lec12-s03-09` chưa cho thấy trạng thái lá Adams có bốn khóa trước khi tách.
- `lec12-s03-10`, `lec12-s03-13` chưa minh họa một lần tạo gốc mới bằng dữ liệu cụ thể.
- `lec12-s03-12` chưa sửa nguồn xuất phát của mũi tên “rời nút trong”.
- `lec12-s03-13` vẫn thiếu đơn vị khóa và con trong bảng tính đúng.
- `lec12-s03-13` chưa kiểm tra thứ tự khóa, liên kết lá và sự kết thúc của thuật toán.
- `lec12-s03-12`, `lec12-s03-13` chưa tìm lại Katz sau khi chèn.

---

# III. Những điểm cần sửa trước hết

## Ưu tiên 1. Cho sinh viên chứng kiến vấn đề khiến B+-Tree cần thiết

`lec12-s03-00`, `lec12-s03-01`, `lec12-s03-04`

Đây vẫn là hạn chế lớn nhất về ý đồ của toàn mạch.

Sau hai trang đầu, sinh viên vừa học được một phương pháp rất hiệu quả. Một triệu bản ghi mà chỉ cần ba lần đọc chỉ mục.

Sau đó, sinh viên phải học thêm các quy định về sức chứa, độ đầy, khoảng khóa, chiều cao và tách nút. Đến `lec12-s03-04`, sinh viên còn được chứng minh rằng B+-Tree bậc 100 cần đúng bốn mức để chứa một triệu khóa.

Một câu hỏi rất tự nhiên xuất hiện.

> Cách trước chỉ cần ba lần đọc. Vì sao em phải học một cấu trúc phức tạp hơn và cần bốn lần đọc?

Trang mở đầu hiện đã nêu khó khăn khi chèn, nhưng sinh viên chưa được chứng kiến khó khăn đó.

### 1.1. Biến hình tìm 58583 thành một tình huống chèn

`lec12-s03-01`

Nên giữ nguyên bốn khối hiện tại và dùng chúng cho cả tìm kiếm lẫn cập nhật.

**Lượt 1 — Tìm 58583**

Làm nổi mốc 45565, đường dẫn đến khối 3 và bản ghi 58583.

**Lượt 2 — Chèn 60000**

Ghi rõ trong ví dụ thu nhỏ, mỗi khối dữ liệu chứa tối đa ba bản ghi.

Khối số 3 đang chứa

\[
[45565,\ 58583,\ 76543].
\]

Sau khi chèn theo thứ tự, trạng thái tạm thời là

\[
[45565,\ 58583,\ \boxed{60000},\ 76543].
\]

Vẽ ô thứ tư vượt khỏi khung sức chứa và ghi “4 bản ghi, chỉ có 3 chỗ”.

**Lượt 3 — Tách khối**

Tách thành hai khối.

\[
[45565,\ 58583]\qquad[60000,\ 76543].
\]

Thêm một mục có mốc 60000 và con trỏ đến khối mới trong chỉ mục thưa.

**Lượt 4 — Mức trên cũng tràn**

Giả sử khối chỉ mục phía trên chứa tối đa bốn mục.

Bốn mốc cũ là 10101, 22222, 45565 và 76766. Sau khi bổ sung 60000, khối này có năm mục.

Vẽ mục thứ năm vượt khỏi khung và đặt câu hỏi.

> Một lần chèn đã làm hai mức cùng tràn. Nếu việc sửa đổi tiếp tục lan lên trên, làm thế nào giữ mọi đường tìm ngắn như nhau?

Tình huống này dẫn trực tiếp đến quy tắc tách nút và giữ mọi lá cùng mức.

### 1.2. Giải thích một lần tìm nhị phân thực sự

`lec12-s03-01`

Dãy chia đôi hiện giúp sinh viên hiểu con số 14 nhưng chưa giúp thực hiện thuật toán.

Nên bổ sung một dải ngang biểu diễn các khối của chỉ mục dày.

- Tô đậm khối giữa.
- Phóng to khóa nhỏ nhất và lớn nhất của khối vừa đọc.
- Đặt khóa cần tìm ở ngoài khoảng đó.
- Làm mờ nửa chắc chắn không chứa khóa.
- Đánh dấu khối giữa mới của phần còn lại.

Đặt nhãn “số khối còn xét” phía trên dãy số và “lần đọc” phía dưới.

Bổ sung một câu giải thích trong ví dụ này, chỉ mục dày có một mục cho mỗi bản ghi.

Sinh viên sẽ thấy rõ sự khác nhau giữa hai thao tác.

- Tìm nhị phân đọc một khối để loại khoảng một nửa vùng còn xét.
- Chỉ mục nhiều mức đọc một khối để chọn một trong nhiều khối phía dưới.

### 1.3. Đặt ba mức và bốn mức cạnh nhau

`lec12-s03-01`, `lec12-s03-04`

Sau phép tính sức chứa ở trang cận chiều cao, nên đặt hai hình nhỏ cạnh nhau.

**Hình bên trái — Chỉ mục nhiều mức xếp đầy**

- Một khối trên cùng.
- 100 khối ở mức giữa.
- 10.000 khối ở mức dưới.
- Mỗi khối mức dưới chứa 100 mục.
- Tổng cộng một triệu mục.

**Hình bên phải — B+-Tree bậc 100**

- Một gốc.
- Tối đa 100 nút ở mức tiếp theo.
- Tối đa 10.000 lá nếu cây có ba mức.
- Mỗi lá chứa tối đa 99 khóa.
- Tổng cộng tối đa 990.000 khóa.

Đặt câu kết luận ngay dưới hai hình.

> Trong hai mô hình đang xét, B+-Tree cần thêm một mức. Đổi lại, cây có quy tắc xử lý tràn và bảo đảm chiều cao vẫn tăng chậm khi dữ liệu thay đổi.

Cần phân biệt hai nguyên nhân. Trong phép tính cụ thể này, ba mức không đủ ngay cả khi các nút đều đầy vì lá chỉ có 99 chỗ. Trong quá trình cập nhật, độ đầy thực tế còn có thể thấp hơn sức chứa tối đa.

### 1.4. Sửa lời hứa ở trang mở đầu

`lec12-s03-00`

Câu hiện tại “tìm một khóa hay một khoảng bằng vài lần đọc” dễ khiến sinh viên nghĩ rằng mọi truy vấn khoảng đều có chi phí nhỏ, bất kể số kết quả.

Đề nghị thay bằng đoạn sau.

> Khi chèn thêm dữ liệu, các khối chỉ mục có thể bị tràn. B+-Tree tách nút để giữ cây cân bằng, tìm một khóa bằng ít lần đọc và tìm một khoảng bằng cách quét các lá liên tiếp.

Câu này dự báo chính xác hơn nội dung sinh viên sẽ học ở phần sau.

---

## Ưu tiên 2. Dạy sinh viên đọc một nút trước khi học bảng định nghĩa

`lec12-s03-01`, `lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`

### 2.1. Làm rõ vì sao ba con chỉ cần hai mốc

Ở `lec12-s03-01`, sinh viên vừa học một mục cho mỗi khối mức dưới.

Sang `lec12-s03-03`, sinh viên thấy ba con nhưng chỉ có hai mốc.

Đây là một thay đổi cách biểu diễn quan trọng. Hiện tại bài giảng để sinh viên tự phát hiện khi đã đọc đến công thức chọn con.

Có thể dùng ngay ví dụ số ở trang trước.

Giả sử ba khối liên tiếp bắt đầu bằng 22222, 45565 và 76766.

Trong chỉ mục thưa, ta lưu ba cặp mốc và con trỏ.

Khi đã biết phạm vi chung của ba khối, chỉ cần hai ranh giới 45565 và 76766 để chia phạm vi đó thành ba phần.

Vẽ ba vùng trên cùng một trục số.

- Vùng thứ nhất kết thúc trước 45565.
- Vùng thứ hai bắt đầu từ 45565 và kết thúc trước 76766.
- Vùng thứ ba bắt đầu từ 76766.

Sau đó hiện ba con trỏ dưới ba vùng.

Sinh viên có thể tự rút ra nhận xét quan trọng.

> Ba khoảng liên tiếp cần hai ranh giới. Tổng quát, một nút có \(p\) con cần \(p-1\) mốc phân cách.

Nhận xét này sẽ được sử dụng lại trực tiếp khi giải thích vì sao Gold được chuyển lên gốc ở `lec12-s03-12`.

### 2.2. Phóng to nút Einstein, Gold

`lec12-s03-02`, `lec12-s03-03`

Trước khi đưa bảng định nghĩa, phóng to nút Einstein, Gold thành năm ô xen kẽ.

\[
P_1\mid\text{Einstein}\mid P_2
\mid\text{Gold}\mid P_3.
\]

Ba con trỏ đi xuống ba lá.

- \(P_1\) dẫn đến `[Brandt, Califieri, Crick]`.
- \(P_2\) dẫn đến `[Einstein, El Said]`.
- \(P_3\) dẫn đến `[Gold, Katz, Kim]`.

Ghi phạm vi phụ trách dưới từng nhánh.

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold đến trước Mozart.

Giữ gốc Mozart mờ phía trên để sinh viên thấy giới hạn do tổ tiên đặt ra cho nhánh cuối.

Nhãn “≥ Gold” hiện tại ở `lec12-s03-03` đúng trong phạm vi nút đang xét. Sinh viên mới học có thể hiểu là mọi tên sau Gold đều đi xuống nhánh đó, kể cả Wu.

Tô cùng màu hai lần xuất hiện của Einstein và hai lần xuất hiện của Gold. Vẽ thêm một con trỏ từ Gold ở lá đến khối dữ liệu.

Đặt hai câu cạnh hình.

> Mốc ở nút trong giúp chọn nhánh.
> Khóa ở lá dẫn đến bản ghi.

Cuối cùng phát biểu quy ước đang dùng trong các ví dụ.

> Mỗi mốc được lấy từ khóa nhỏ nhất của cây con ngay bên phải nó.

Nên nói rõ đây là quy ước chọn mốc của bài giảng. Điều kiện khoảng trong định nghĩa hiện tại tự nó chưa bắt buộc mốc phải bằng khóa nhỏ nhất bên phải.

### 2.3. Kiểm tra ngay trường hợp tìm bằng mốc

`lec12-s03-02`, `lec12-s03-03`

Đặt câu hỏi ngắn trước khi chuyển sang thuật toán.

> Nếu tìm chính Gold, em đi theo con trỏ nào? Vì sao chưa thể dừng khi thấy Gold ở nút trong?

Câu hỏi này kiểm tra đồng thời ba kiến thức.

1. Ý nghĩa của dấu bằng trong khoảng khóa.
2. Sự khác nhau giữa mốc phân cách và khóa trỏ bản ghi.
3. Lý do thuật toán phải đi xuống lá.

Khi sinh viên trả lời được, công thức khoảng khóa sẽ có ý nghĩa cụ thể.

### 2.4. Hoàn thiện định nghĩa

`lec12-s03-02`

Nên bổ sung ba tính chất ngắn.

- Các khóa trong mỗi nút được sắp tăng dần.
- Các lá nối với nhau theo thứ tự khóa.
- Trong mô hình đang xét, mỗi nút chiếm một khối.

Hai tính chất đầu là cơ sở của thuật toán tìm khoảng. Tính chất cuối giải thích vì sao chiều cao liên quan trực tiếp đến chi phí đọc.

Hiện nay, cả ba tính chất đều có thể được nhận ra qua hình ở những trang khác. Đưa chúng vào phần định nghĩa sẽ giúp sinh viên biết chính xác mình cần ghi nhớ điều gì.

---

## Ưu tiên 3. Ghép từng thuật toán tìm với hình minh họa và phép đếm của nó

`lec12-s03-03`, `lec12-s03-04`, `lec12-s03-05`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`

Đây vẫn là hạn chế lớn nhất về mạch dẫn dắt.

Sinh viên hiện phải chuyển ngữ cảnh nhiều lần.

1. Xem đường tìm Katz ở `lec12-s03-03`.
2. Chuyển sang định lý và chứng minh chiều cao.
3. Đọc thuật toán tìm một khóa nhưng xem hình tìm khoảng ở `lec12-s03-06`.
4. Quay lại Katz để tính chi phí ở `lec12-s03-07`.
5. Quay lại khoảng để tính số khối ở `lec12-s03-08`.

Sinh viên phải ghi nhớ đồng thời hai ví dụ trong lúc học các công thức mới.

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

> Sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn thuộc phần cây vừa chọn.

Khi chuyển sang trang tính chi phí, giữ một hình thu nhỏ gồm bốn khối vừa đọc. Đặt từng số hạng ngay dưới nhóm khối tương ứng.

\[
\underbrace{h_i-1}_{\text{nút trong}}
+\underbrace{1}_{\text{lá}}
+\underbrace{1}_{\text{dữ liệu}}
=h_i+1.
\]

Sau đó mới hỏi liệu cây có thể cao đến hàng nghìn mức hay không. Câu hỏi này dẫn tự nhiên sang cận chiều cao.

### 3.2. Viết thuật toán tìm khoảng đúng với hình đang chiếu

`lec12-s03-06`

Phần chữ bên trái hiện có câu “Tới lá: trả con trỏ, hoặc báo không có”.

Câu này phù hợp với tìm điểm nhưng dễ dẫn đến kết luận sai khi đặt cạnh hình tìm khoảng. Sinh viên có thể cho rằng nếu đầu trái của khoảng không tồn tại thì truy vấn không có kết quả.

Nên chuyển phần tìm điểm về ví dụ Katz và dành phần chữ bên trái cho các bước sau.

1. Tìm lá có thể chứa đầu trái của khoảng.
2. Tìm khóa đầu tiên lớn hơn hoặc bằng đầu trái.
3. Lấy lần lượt các khóa còn thuộc khoảng.
4. Hết lá thì theo con trỏ sang lá kế.
5. Dừng khi gặp khóa vượt đầu phải hoặc hết danh sách lá.

Nếu lá đầu chưa có khóa đủ lớn, chuyển sang lá kế rồi tiếp tục.

Đặt một câu ghi nhớ dưới hình.

> Chỉ đi xuống từ gốc một lần. Sau đó đi ngang theo thứ tự khóa.

### 3.3. Đổi khoảng tìm thành [Eklund, Lamport]

`lec12-s03-06`, `lec12-s03-08`, `lec12-s03-11`, `lec12-s03-12`

Đây vẫn là một trong những thay đổi có hiệu quả sư phạm cao nhất mà chỉ cần sửa rất ít nội dung.

Trong cây ban đầu, Eklund đứng sau Einstein và trước El Said. Lamport đứng sau Kim và trước Mozart. Cả hai đầu mút đều chưa tồn tại.

Quá trình tìm sẽ diễn ra như sau.

- Tìm Eklund, đi đến lá `[Einstein, El Said]`.
- Eklund không có, bắt đầu lấy từ El Said.
- Sang lá `[Gold, Katz, Kim]`, lấy cả ba tên.
- Sang lá `[Mozart, Singh]`, thấy Mozart đã vượt Lamport nên dừng.

Kết quả vẫn gồm bốn tên. Các phép đếm hiện có ở `lec12-s03-08` đều được giữ nguyên, kể cả phép ánh xạ đến các khối dữ liệu vừa bổ sung.

Thay đổi này đem lại ba lợi ích.

- Sinh viên học được cách xử lý đầu trái không tồn tại.
- Việc đọc lá cuối không chứa kết quả trở nên dễ hiểu theo quy tắc quét đang minh họa.
- Lamport xuất hiện trong một tình huống có ý nghĩa trước khi được chèn ở cuối mạch.

**Nếu giữ khoảng [El Said, Kim]**, cần ghi rõ hình sử dụng quy tắc quét đến khi gặp khóa lớn hơn đầu phải.

Với giả thiết khóa ở lá đôi một khác nhau, thuật toán có thể dừng ngay sau khi lấy Kim. Khi ấy chỉ cần bốn lần đọc khối chỉ mục.

- Ba khối để đến lá chứa El Said.
- Một khối để đọc lá Gold, Katz, Kim.

Cách đếm năm khối hiện tại vẫn hợp lệ với quy tắc quét đang minh họa. Điều cần tránh là khiến sinh viên tưởng rằng mọi cách cài đặt đều bắt buộc đọc năm khối.

### 3.4. Làm rõ đường đi ngang

`lec12-s03-06`

Cạnh đi từ nút Einstein, Gold xuống lá Gold, Katz, Kim hiện vẫn khá nổi.

Khi quan sát nhanh, sinh viên có thể tưởng rằng sau khi lấy El Said, thuật toán quay lên cha để tìm Gold.

Nên làm mờ cạnh này sau khi đã đến lá đầu. Chỉ giữ nổi đường đi xuống lá đầu và hai mũi tên ngang sang lá kế tiếp.

Đặt nhãn “không quay lại gốc” ngay phía trên hai mũi tên ngang.

---

## Ưu tiên 4. Khai thác trọn vẹn phép ánh xạ mới ở trang chi phí

`lec12-s03-07`, `lec12-s03-08`

Đây là đề xuất quan trọng nhất phát sinh từ chính những thay đổi của vòng chỉnh sửa hiện tại.

### 4.1. Cho sinh viên phân biệt bốn đại lượng

`lec12-s03-08`

Với việc bổ sung địa chỉ từng bản ghi, trang hiện có bốn đại lượng rất dễ lẫn.

- **4** khóa khớp.
- **5** khối chỉ mục thực đọc theo hình.
- **6** khối chỉ mục theo cận trên.
- **3** khối dữ liệu khác nhau chứa bốn bản ghi.

Nên biến việc phân biệt bốn đại lượng này thành nhiệm vụ của cả trang.

**Hình đề xuất**

Phía trên đặt hai nút trong Mozart và Einstein, Gold. Phía dưới đặt ba lá liên tiếp.

- Lá đầu `[Einstein, El Said]`, tô El Said, ghi **1 khóa khớp**.
- Lá giữa `[Gold, Katz, Kim]`, tô cả ba tên, ghi **3 khóa khớp**.
- Lá cuối `[Mozart, Singh]`, khoanh Mozart bằng nét đứt, ghi **0 khóa khớp**.

Trên đường từ gốc đến lá đầu ghi “3 khối chỉ mục”.

Trên mỗi mũi tên ngang ghi “thêm 1 khối”.

Cho hiện lần lượt hai phép đếm.

\[
\text{Số khóa khớp}=1+3+0=4.
\]

\[
\text{Số khối chỉ mục đã đọc}=3+1+1=5.
\]

Sau đó đặt câu hỏi.

> Mỗi lá giữa chứa ít nhất hai khóa khớp. Với bốn khóa khớp, có thể có nhiều nhất bao nhiêu lá giữa?

Khi sinh viên trả lời hai, hiện cận sáu khối.

\[
\underbrace{h_i}_{\text{đến lá đầu}}
+
\underbrace{\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor}_{\text{số lá giữa tối đa}}
+
\underbrace{1}_{\text{dự phòng lá cuối}}.
\]

Cuối cùng mới hiện các khối dữ liệu và những con trỏ từ bốn tên.

Nên ghi thêm rằng lá đầu và lá cuối có thể trùng nhau. Số hạng cuối là phần dự phòng trong cận trên.

### 4.2. Tận dụng hai bản ghi cùng nằm trong khối 2

`lec12-s03-08`

Đây là bước còn thiếu trong bản hiện tại.

Vẽ ba khối dữ liệu bên dưới các lá.

- Khối 2 chứa El Said và Gold.
- Khối 3 chứa Katz.
- Khối 4 chứa Kim.

Vẽ hai con trỏ từ El Said và Gold cùng đi vào khối 2. Hai con trỏ còn lại đi vào khối 3 và khối 4.

Đặt câu hỏi ngay trên hình.

> Bốn bản ghi nhưng chỉ có ba khối khác nhau. Em có cần đọc khối 2 hai lần không?

Sau đó ghi rõ giả thiết khối 2 được giữ trong bộ đệm khi lấy bản ghi thứ hai, mỗi khối dữ liệu khác nhau được đọc một lần và mỗi lần đọc được tính như một lần đọc rời.

Khi đó,

\[
T_{\text{dữ liệu}}
=3(4+0{,}1)
=12{,}3\ \mathrm{ms}.
\]

\[
T_{\text{tổng}}
=5\cdot4{,}1+3\cdot4{,}1
=32{,}8\ \mathrm{ms}.
\]

Đặt bên cạnh cận hiện có.

\[
32{,}8\le36{,}9\ \mathrm{ms}.
\]

Như vậy, sinh viên sẽ thấy ngay vì sao phải dùng dấu nhỏ hơn hoặc bằng.

Đây cũng là dịp tốt để nhắc rằng bộ đệm rỗng lúc bắt đầu truy vấn vẫn có thể giữ lại một khối vừa đọc trong quá trình thực hiện truy vấn.

### 4.3. Phân biệt ba mức thông tin khi tính chi phí

`lec12-s03-08`

Bản hiện tại đã có đủ dữ liệu để dạy một bài học rất hay về cận trên.

**Trường hợp 1 — Biết đường quét và địa chỉ từng bản ghi**

Với giả thiết tái sử dụng khối vừa đọc và mô hình đọc rời ở trên,

\[
T=(5+3)\cdot4{,}1=32{,}8\ \mathrm{ms}.
\]

**Trường hợp 2 — Biết đường quét nhưng chỉ dùng cận theo số bản ghi**

\[
T\le(5+4)\cdot4{,}1
=36{,}9\ \mathrm{ms}.
\]

**Trường hợp 3 — Chỉ biết chiều cao, bậc và số khóa khớp**

\[
T\le(6+4)\cdot4{,}1
=41\ \mathrm{ms}.
\]

Có thể cho hiện ba kết quả theo thứ tự ngược lại.

\[
41\ \longrightarrow\ 36{,}9\ \longrightarrow\ 32{,}8
\quad\mathrm{ms}.
\]

Dưới mỗi mũi tên ghi thông tin vừa biết thêm.

- Biết chính xác các lá đã đọc.
- Biết hai bản ghi dùng chung khối dữ liệu và có thể tái sử dụng khối.

Đây là cách giúp sinh viên hiểu bản chất của việc dùng cận trên và giá trị của thông tin bổ sung.

### 4.4. Minh họa cùng bốn bản ghi với hai cách bố trí

`lec12-s03-08`

Nên dành một lượt riêng cho so sánh phân cụm và không phân cụm.

Phía trên đặt bốn tên El Said, Gold, Katz, Kim. Phía dưới vẽ hai hàng khối dữ liệu.

**Hàng phân cụm**

Hai khối liên tiếp.

- Khối 7 chứa El Said và Gold.
- Khối 8 chứa Katz và Kim.

Vẽ một mũi tên định vị đến khối 7 rồi một mũi tên đọc tuần tự sang khối 8.

**Hàng không phân cụm**

Có thể giữ trường hợp dùng chung khối vừa bổ sung, nhưng đặt ba khối ở các vị trí 2, 9 và 24.

- Khối 2 chứa El Said và Gold.
- Khối 9 chứa Katz.
- Khối 24 chứa Kim.

Giữa chúng có những khối màu xám không cần đọc.

Với mô hình định vị mất 4 ms và truyền một khối mất 0,1 ms, sinh viên có thể tự tính.

\[
\text{Hai khối liên tiếp}
=4+2\cdot0{,}1=4{,}2\ \mathrm{ms}.
\]

\[
\text{Ba khối đọc rời}
=3(4+0{,}1)=12{,}3\ \mathrm{ms}.
\]

Cộng cùng chi phí 20,5 ms của việc tìm và quét chỉ mục.

- Phân cụm trong ví dụ minh họa mất tổng cộng **24,7 ms**.
- Không phân cụm với ba khối đọc rời mất **32,8 ms**.

Cần nêu rõ giả thiết các khối phân cụm có thể đọc tuần tự sau một lần định vị. Việc tệp được xếp theo khóa chưa tự nó bảo đảm các khối liên tiếp về mặt vật lý.

### 4.5. Giải thích tham số thời gian và ví dụ `takes`

`lec12-s03-07`, `lec12-s03-08`

Nên giữ một chú thích nhỏ trên cả hai trang.

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.
- Đọc một khối rời mất 4,1 ms.
- Bộ đệm ban đầu rỗng.

Ngay cả khi các đại lượng đã được định nghĩa ở mạch trước, việc nhắc lại giúp sinh viên đọc công thức mà không phải tìm về trang cũ.

Dòng `takes` cần nhắc lại phương pháp đối chiếu và lý do có chín lần đọc. Nếu thiếu diện tích, nên chuyển phép so sánh này sang phần tổng hợp để dành chỗ cho hình đường tìm Katz.

Việc hai phép tính ở `lec12-s03-07` và `lec12-s03-08` cùng cho kết quả 36,9 ms cũng dễ gây liên tưởng sai. Một bên là phương pháp đối chiếu chưa được giải thích, bên kia là cận chi phí truy vấn khoảng trong một tình huống cụ thể.

---

## Ưu tiên 5. Cho sinh viên đếm nhánh trước khi xem chứng minh

`lec12-s03-04`, `lec12-s03-05`

### 5.1. Giữ lại các kết quả toán học hiện có

Phần toán nhìn chung đúng theo các giả thiết đã nêu.

Bốn chi tiết rất đáng giữ.

- Cây 12 khóa có chiều cao thực tế bằng ba trong khi cận cho bốn.
- Cây bậc 100 có một triệu khóa cần đúng bốn mức.
- Cây bậc 4 muốn có bốn mức phải chứa ít nhất 16 khóa.
- Phản ví dụ bậc 3 có bốn khóa và ba mức, hiện đã có đủ cạnh nối.

Khó khăn còn lại là sinh viên gặp công thức logarit trước khi quan sát quá trình số lượng nút và khóa tăng lên theo từng mức.

### 5.2. Đặt câu hỏi về cây cao nhất

`lec12-s03-04`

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

### 5.3. Phân biệt hai cách đếm đối lập

`lec12-s03-04`, `lec12-s03-05`

Bài giảng đã có đủ dữ liệu để trình bày hai hướng suy luận rất có giá trị.

**Muốn biết cây có thể quá thấp hay không**, hãy làm các nút đầy nhất có thể rồi đếm sức chứa tối đa.

Ví dụ một triệu khóa, bậc 100.

\[
N_{\max}(3)=100^2\cdot99=990\,000.
\]

Ba mức vẫn không đủ.

**Muốn biết cây có thể quá cao hay không**, hãy làm các nút vơi nhất được phép rồi đếm số khóa tối thiểu.

Ví dụ 12 khóa, bậc 4.

\[
N_{\min}(4)=2\cdot2^2\cdot2=16.
\]

Bốn mức đã đòi hỏi nhiều khóa hơn số hiện có.

Nên đặt hai hình cây cạnh nhau, một cây đầy và một cây vơi, với câu hỏi tương ứng phía trên.

Cách trình bày này giúp sinh viên hiểu mục đích của từng phép nhân và lý do cần dùng cả giới hạn trên lẫn giới hạn dưới của sức chứa nút.

### 5.4. Gắn từng thừa số với hình

`lec12-s03-05`

Giữ một cây thu nhỏ cạnh biểu thức.

\[
N\ge
\underbrace{2}_{\text{con của gốc}}
\underbrace{\delta^{h_i-2}}_{\text{các mức tiếp theo}}
\underbrace{\left\lceil\frac{n-1}{2}\right\rceil}_{\text{khóa mỗi lá}}.
\]

Dùng đường chú thích từ từng thừa số đến đúng phần hình tương ứng.

Đặt một câu nối hình với phép lấy logarit.

> Mỗi lần cây cao thêm một mức, số nhánh tối thiểu tăng theo phép nhân. Muốn suy từ số khóa trở lại số mức, ta dùng logarit.

Câu này kết nối được định nghĩa độ đầy, phép đếm và kết luận chiều cao.

### 5.5. Dùng phản ví dụ mới để giải thích vai trò của độ đầy

`lec12-s03-05`

Hình phản ví dụ hiện đã đủ tốt để triển khai thêm một so sánh rất trực quan.

Đặt hai cây có cùng cấu trúc ba mức, cùng bốn lá cạnh nhau.

- Cây bậc 3 có mỗi lá một khóa, tổng cộng bốn khóa.
- Cây bậc 4 có mỗi lá ít nhất hai khóa, tổng cộng ít nhất tám khóa.

Tô nổi phần khác nhau ở các lá.

Đặt bên dưới hai phép tính.

\[
n=3:\quad 2\cdot1=2=\delta.
\]

\[
n=4:\quad 2\cdot2=4>\delta.
\]

Sinh viên sẽ nhìn thấy lý do dấu lớn hơn nghiêm ngặt xuất hiện trong chứng minh.

Trang hiện khá dày. Có thể cho hai cây so sánh xuất hiện ở lượt cuối, thay thế vùng đại số vừa giải thích xong.

---

# IV. Hoàn thiện phần chèn

Chuỗi `lec12-s03-09` đến `lec12-s03-13` tiếp tục là phần tốt nhất của mạch.

Trình tự chèn Adams, đọc thuật toán, dự đoán kết quả chèn Lamport rồi xem lời giải tạo ra một quá trình học khá tự nhiên. Sinh viên có cơ hội dùng kiến thức vừa học để tự giải một trường hợp khó hơn.

## 1. Phân biệt nút đầy với nút tràn

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`

Đây là một cơ hội sư phạm rất tốt trong chính hai ví dụ hiện tại.

Sau khi chèn Adams, cha có bốn con. Sau khi chèn Lamport và tách lá, cha có năm con.

Sinh viên cần hiểu rõ tại sao lần đầu dừng còn lần sau phải tiếp tục.

Nên dùng ba nhãn xuyên suốt.

- **Còn chỗ** khi số phần tử nhỏ hơn sức chứa.
- **Đầy** khi số phần tử vừa bằng sức chứa.
- **Tràn** khi số phần tử vượt sức chứa.

Ở `lec12-s03-09`, ghi cạnh nút cha “4/4 con, đầy, dừng”.

Ở `lec12-s03-12`, ghi cạnh cha tạm “5/4 con, tràn, phải tách”.

Cách đối chiếu này cũng giúp sinh viên hiểu tại sao điều kiện dừng trong lưu đồ dùng dấu nhỏ hơn hoặc bằng.

## 2. Cho thấy trạng thái tràn khi chèn Adams

`lec12-s03-09`

Hình hiện có hai trạng thái trước và sau. Trạng thái quan trọng nhất đối với sinh viên lần đầu học lại nằm giữa hai trạng thái này.

Nên bổ sung một lượt hiện lá tạm.

\[
[\boxed{\text{Adams}},\
\text{Brandt},\
\text{Califieri},\
\text{Crick}].
\]

Đặt bốn khóa trong một khung chỉ có sức chứa ba khóa.

Sau đó kẻ vạch giữa Brandt và Califieri rồi tách thành hai lá.

\[
[\text{Adams},\text{Brandt}]
\quad
[\text{Califieri},\text{Crick}].
\]

Sinh viên sẽ tự thấy lý do chia thành hai và hai trước khi gặp công thức làm tròn.

Giữ hai nhãn “chỉ đường” và “trỏ bản ghi”. Bổ sung một con trỏ nhỏ từ Califieri ở lá đến ô bản ghi để giải thích vì sao Califieri phải ở lại lá.

## 3. Minh họa cụ thể việc nối lại các lá

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-13`

Hai trạng thái trước và sau hiện cho phép sinh viên suy ra liên kết đã thay đổi. Tuy nhiên, những mũi tên ngang còn nhỏ và chưa được nhấn mạnh như một thao tác cần thực hiện.

Nên cho hiện riêng hai trạng thái.

**Trước khi tách**

\[
[\text{Brandt, Califieri, Crick}]
\longrightarrow
[\text{Einstein, El Said}].
\]

**Sau khi tách**

\[
[\text{Adams, Brandt}]
\longrightarrow
[\text{Califieri, Crick}]
\longrightarrow
[\text{Einstein, El Said}].
\]

Làm mờ mũi tên cũ và làm nổi hai mũi tên mới.

Đặt câu hỏi.

> Nếu quên nối lá Califieri, Crick vào dãy, khi tìm khoảng từ Brandt đến Einstein em sẽ bỏ sót những tên nào?

Sinh viên có thể trả lời ngay là Califieri và Crick.

Câu hỏi này giúp sinh viên thấy thao tác cập nhật con trỏ ảnh hưởng trực tiếp đến tính đúng của thuật toán tìm khoảng đã học.

## 4. Hoàn thiện hình giải thích Gold

`lec12-s03-11`, `lec12-s03-12`

### 4.1. Để sinh viên tự suy ra đáp án

Giữ năm con được đánh số trong hình cha tạm.

Cho hiện lần lượt.

1. Tô nhẹ ba con đầu thành một nhóm.
2. Tô hai con sau thành nhóm thứ hai.
3. Đánh dấu hai mốc cần cho nhóm đầu.
4. Đánh dấu một mốc cần cho nhóm sau.
5. Khoanh mốc còn lại là Gold.
6. Hiện phép đếm bốn mốc và đáp án.

Có thể viết công thức có chú thích trực tiếp.

\[
\underbrace{(3-1)}_{\text{mốc bên trái}}
+
\underbrace{1}_{\text{Gold}}
+
\underbrace{(2-1)}_{\text{mốc bên phải}}
=4.
\]

Ở trạng thái cuối hiện tại, sinh viên thấy Gold ở nhiều vị trí cùng lúc. Nếu bài giảng đã có hiệu ứng xuất hiện tuần tự, nên bảo đảm thứ tự hiện theo đúng quá trình suy luận trên.

### 4.2. Sửa mũi tên “rời nút trong”

`lec12-s03-12`

Mũi tên hiện vẫn xuất phát gần nút Califieri, Einstein trong hình sau tách, nơi Gold đã không còn xuất hiện.

Nên cho mũi tên xuất phát trực tiếp từ ô Gold được khoanh ở hình cha tạm và kết thúc tại ô Gold trong gốc kết quả.

Đồng thời làm nổi ba vị trí có ý nghĩa khác nhau.

- Gold tại cha tạm được chuyển lên.
- Gold tại gốc trở thành mốc phân cách.
- Gold trong lá vẫn được giữ nguyên.

Cách này ngăn sinh viên hiểu nhầm rằng chuyển Gold lên gốc đồng nghĩa với xóa mọi lần xuất hiện của Gold ở dưới.

### 4.3. Phân biệt thay đổi gốc với tạo gốc mới

`lec12-s03-12`, `lec12-s03-13`

Sau Lamport, gốc `[Mozart]` trở thành `[Gold, Mozart]`. Gốc cũ vẫn còn đủ chỗ.

Nên ghi ngay cạnh hình.

> Gốc nhận thêm một mốc, vẫn còn đủ chỗ. Chiều cao giữ nguyên.

Đây là bước chuẩn bị tốt cho trường hợp gốc thực sự bị tách.

## 5. Minh họa một lần cây thực sự tăng chiều cao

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

Ví dụ này rất quan trọng vì nó giải thích trực tiếp cơ chế duy trì cân bằng, vốn là lời hứa ngay ở `lec12-s03-00`.

## 6. Hoàn thiện bảng tính đúng

`lec12-s03-13`

Hai hàng đầu của cột “Chia” vẫn dễ được hiểu là cùng chia số khóa.

Nên ghi trực tiếp đơn vị vào ví dụ.

- Tách lá — 4 **khóa** thành 2 khóa và 2 khóa.
- Tách nút trong — 5 **con** thành 3 con và 2 con.

Ở dòng đưa lên cha, đặt một trục khoảng khóa với một vạch mới \(K'\) chia khoảng cũ thành hai phần.

Ở hàng tách lá, bổ sung vào cột “Giữ” tính chất thứ tự và liên kết giữa các lá.

Nên thêm một câu giải thích vì sao thuật toán dừng.

> Mỗi lần tách lan lên, ta chuyển sang một mức cao hơn. Khi tới gốc, nếu cần thì tạo gốc mới rồi kết thúc.

Ngoài ra, có thể cho hiện một ví dụ bậc lẻ để sinh viên hiểu các dấu làm tròn.

Với \(n=5\).

- Lá tràn có năm khóa, chia thành ba khóa và hai khóa.
- Nút trong tràn có sáu con, chia thành ba con và ba con.
- Mốc thứ ba được chuyển lên cha.

Chỉ dùng bậc 4 xuyên suốt khiến sinh viên dễ nhớ hai con số 2–2 và 3–2 mà chưa chắc đã hiểu công thức cho trường hợp tổng quát.

---

# V. Đề xuất kết thúc mạch bằng việc kiểm tra lại các truy vấn

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-08`, `lec12-s03-12`, `lec12-s03-13`

Đây là thay đổi tôi đặc biệt khuyến nghị vì nó kết nối gần như toàn bộ nội dung của mạch bằng chính những ví dụ đã có.

## 1. Tìm lại Katz sau khi chèn

Sau khi giải thích Gold được chuyển lên gốc, đặt câu hỏi.

> Bây giờ tìm lại Katz. Đường tìm có thay đổi không? Số khối cần đọc có thay đổi không?

Cho hiện hai đường tìm cạnh nhau.

**Trước khi chèn**

\[
[\text{Mozart}]
\rightarrow
[\text{Einstein, Gold}]
\rightarrow
[\text{Gold, Katz, Kim}].
\]

**Sau khi chèn Lamport**

\[
[\text{Gold, Mozart}]
\rightarrow
[\text{Kim}]
\rightarrow
[\text{Gold, Katz}].
\]

Cả hai đường đều đi qua ba khối chỉ mục. Nếu phải lấy bản ghi, mỗi trường hợp đều thêm một lần đọc dữ liệu theo mô hình đang dùng.

Sinh viên sẽ thấy **đường tìm đã thay đổi nhưng số mức vẫn giữ nguyên**.

Đây là một câu trả lời trực quan cho câu hỏi mở đầu về việc duy trì đường tìm ngắn khi chèn.

## 2. Tìm lại cùng một khoảng sau khi chèn

Nếu sử dụng khoảng [Eklund, Lamport] đã đề xuất ở `lec12-s03-06`, có thể đặt thêm một câu hỏi.

> Sau khi chèn Adams và Lamport, truy vấn cũ có thêm kết quả nào? Em phải đọc thêm bao nhiêu lá?

**Trước khi chèn**

Đường quét đi qua ba lá.

- `[Einstein, El Said]` lấy một tên.
- `[Gold, Katz, Kim]` lấy ba tên.
- `[Mozart, Singh]` gặp tên vượt giới hạn nên dừng.

Tổng cộng bốn tên và năm khối chỉ mục.

**Sau khi chèn Lamport**

Đường quét đi qua bốn lá.

- `[Einstein, El Said]` lấy một tên.
- `[Gold, Katz]` lấy hai tên.
- `[Kim, Lamport]` lấy hai tên.
- `[Mozart, Singh]` gặp tên vượt giới hạn nên dừng.

Tổng cộng năm tên và sáu khối chỉ mục nếu tiếp tục dùng quy tắc quét đến khóa đầu tiên vượt đầu phải.

Đặt hai phép tính cạnh nhau.

\[
\begin{aligned}
\text{Trước:}\quad &m=4,\quad 3+1+1=5,\\
\text{Sau:}\quad &m=5,\quad 3+2+1=6.
\end{aligned}
\]

Chiều cao cây vẫn bằng ba.

Đây là một kết quả rất có ích về mặt sư phạm. Sinh viên có thể tự kết luận rằng chiều cao quyết định chi phí đi xuống, còn số lá phải quét phụ thuộc vào khoảng tìm kiếm và cách phân bố khóa.

## 3. Biến trang cuối thành câu trả lời cho trang đầu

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

Chỉ làm nổi những nút thay đổi sau mỗi phép chèn. Dùng cùng một đường màu để đánh dấu việc tìm Katz trong cả ba cây.

Phía dưới hình, ghi ba câu.

> **Tìm một khóa.** Đi xuống một nhánh ở mỗi mức.
> **Tìm một khoảng.** Đi xuống một lần rồi đi ngang qua các lá.
> **Chèn một khóa.** Tách nút tràn và cập nhật các mốc phía trên.

Dòng cuối trả lời câu hỏi mở đầu.

> Mọi lá luôn cùng mức và các nút khác gốc có độ đầy tối thiểu. Vì vậy, khi dữ liệu tăng, chiều cao cây vẫn tăng chậm.

Sinh viên có thể dùng chính trang này để kể lại toàn bộ mạch trước khi chuyển sang phần tiếp theo.

---

# VI. Đề xuất về mạch dẫn dắt và trình bày trực quan

## 1. Sắp xếp lại theo trình tự câu hỏi của người học

Có thể thực hiện phần lớn thay đổi bằng cách chuyển nội dung giữa 14 trang hiện có.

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

### Bước 7. Nếu cha cũng tràn thì làm gì?

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`

Đọc lưu đồ, dự đoán kết quả chèn Lamport rồi đối chiếu lời giải và đếm mốc Gold.

### Bước 8. Sau khi chèn, tại sao vẫn tìm đúng và tìm nhanh?

`lec12-s03-13`

Kiểm tra độ đầy, khoảng khóa, liên kết lá, chiều cao và thử tìm lại Katz cùng khoảng khóa cũ.

Trình tự này cho phép mỗi công thức xuất hiện sau một nhu cầu cụ thể của người học.

## 2. Tăng diện tích dành cho những hình có thao tác

`lec12-s03-01`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-12`

Trong ảnh 1600 × 900, nhiều chữ ở hình chỉ cao khoảng 15–18 pixel. Khi chiếu trong phòng học, sinh viên ngồi cuối lớp có thể đọc được phần diễn giải bên trái nhưng khó đọc chính những khóa đang được thao tác.

Một số trang còn nhiều khoảng trắng có thể tận dụng.

- `lec12-s03-01` đặt hai hình nhỏ cạnh nhau trong nửa phải trang. Nên cho mỗi hình chiếm toàn bộ vùng minh họa ở lượt tương ứng.
- `lec12-s03-03` có hình cây đầy đủ nhưng nhãn khoảng và con trỏ nhỏ. Nên thu phần mô tả bên trái thành hai dòng phía trên.
- `lec12-s03-06` yêu cầu phân biệt mờ, đậm, gạch ngang và nét đứt trong những ô nhỏ. Nên phóng to ba lá thực sự được đọc.
- `lec12-s03-09` thu hai trạng thái trước và sau vào nửa phải trang. Nên dùng một hình lớn thay đổi qua từng lượt.
- `lec12-s03-12` có ba trạng thái hữu ích nhưng hình sau tách nằm gần chân trang và thiếu diện tích. Nên rút gọn phần chữ phía trên sau khi đã giải thích xong.

Có thể áp dụng một bố cục chung cho các trang thao tác.

- Tiêu đề và một câu nhiệm vụ ở phía trên.
- Hình cây chiếm gần toàn bộ chiều rộng.
- Một hoặc hai dòng giải thích ở phía dưới.
- Giữ nguyên vị trí những nút không thay đổi qua các lượt bấm.

Điều cuối đặc biệt quan trọng. Khi những nút không liên quan vẫn giữ nguyên vị trí, sinh viên dễ nhận ra chính xác bộ phận nào vừa thay đổi.

## 3. Giảm việc tra cứu ngược giữa hình và công thức

`lec12-s03-05`, `lec12-s03-07`, `lec12-s03-08`, `lec12-s03-12`

Các dấu ngoặc dưới số hạng là một điểm tốt. Tuy nhiên, khá nhiều ngoặc chỉ chứa số thứ tự.

Ví dụ ở `lec12-s03-08`, sinh viên phải nhìn số (2), tìm dòng giải thích (2) là lá giữa, rồi nhớ lại hình ở `lec12-s03-06`.

Nên ghi trực tiếp tên đại lượng dưới số hạng khi đủ diện tích.

\[
\underbrace{3}_{\text{đến lá đầu}}
+
\underbrace{1}_{\text{lá giữa}}
+
\underbrace{1}_{\text{lá cuối}}
=5.
\]

Tương tự, phép ánh xạ mới ở `lec12-s03-08` có thể trình bày thành

\[
\underbrace{(2,2,3,4)}_{\text{khối của bốn bản ghi}}
\longrightarrow
\underbrace{\{2,3,4\}}_{\text{ba khối khác nhau}}.
\]

Sinh viên sẽ đọc được ý nghĩa của phép tính ngay tại nơi nó xuất hiện.

## 4. Thống nhất ý nghĩa của màu và mũi tên

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`

Bản hiện tại dùng viền đậm, nền xám và nét đứt tương đối nhất quán. Tuy nhiên, viền đậm đang đảm nhận nhiều vai trò, chẳng hạn nút đang đọc, khóa khớp, khóa mới chèn và mốc được đưa lên.

Có thể dùng một quy ước xuyên suốt.

- Xanh đậm cho đường đang tìm và nút đang đọc.
- Xanh lá cho khóa khớp hoặc khóa vừa chèn.
- Cam cho vị trí tràn và mốc đang được đưa lên.
- Xám nhạt cho phần cây không tham gia thao tác.
- Mũi tên đi xuống cho con trỏ đến cây con.
- Mũi tên ngang cho liên kết giữa các lá.
- Mũi tên đi lên có nhãn “chép” hoặc “chuyển” cho việc cập nhật cha.

Kết hợp màu với viền và nhãn chữ để hình vẫn đọc được trên máy chiếu có độ tương phản thấp.

---

# VII. Kết luận và chấm điểm

Bản hiện tại đã hoàn thiện thêm hai chi tiết quan trọng. Phản ví dụ bậc 3 ở `lec12-s03-05` hiện có thể được kiểm tra trực tiếp bằng hình. Biểu thức chi phí ở `lec12-s03-08` đã đúng về cách viết toán và có thêm địa chỉ khối của từng bản ghi.

**Hạn chế lớn nhất còn lại là sinh viên có thể làm theo phần lớn các ví dụ nhưng vẫn chưa tự giải thích đầy đủ được vì sao cần B+-Tree, cách xử lý truy vấn khoảng tổng quát và cách chuyển từ địa chỉ bản ghi sang chi phí đọc thực tế.**

Nếu chỉ có thời gian cho một vòng chỉnh sửa nữa, tôi đề nghị tập trung vào năm việc theo thứ tự sau.

1. Minh họa chèn 60000 làm tràn khối và ảnh hưởng đến mức trên ở `lec12-s03-01`.
2. Phóng to nút Einstein, Gold và giải thích vì sao ba con cần hai mốc ở `lec12-s03-02`, `lec12-s03-03`.
3. Ghép từng thuật toán tìm với hình và phép đếm của nó, đổi khoảng thành [Eklund, Lamport] ở `lec12-s03-06` đến `lec12-s03-08`.
4. Khai thác phép ánh xạ `(2,2,3,4)` để phân biệt bốn bản ghi, ba khối dữ liệu và các mức cận chi phí ở `lec12-s03-08`.
5. Cho sinh viên đếm 4, 8, 16 khóa trước khi chứng minh chiều cao, sau đó tìm lại Katz và khoảng cũ để kiểm tra kết quả chèn ở `lec12-s03-04`, `lec12-s03-05`, `lec12-s03-13`.

So với lần trước, tôi tăng điểm trực quan hóa nhờ phản ví dụ hoàn chỉnh, tăng điểm liên kết ví dụ–toán nhờ phép ánh xạ bản ghi và cách viết chi phí mới, đồng thời tăng điểm cân bằng trực giác–chứng minh vì sinh viên đã có thể tự kiểm tra trường hợp bậc 3 bằng hình.

Các tiêu chí về ý đồ, hiểu trực quan thuật toán và mạch dẫn dắt vẫn giữ nguyên do những trở ngại chính chưa được xử lý. Ba tiêu chí có điều kiện dựa trên khả năng tự kể lại từ mặt trang vẫn chưa đạt ngưỡng 9.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,2 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 9,2 |

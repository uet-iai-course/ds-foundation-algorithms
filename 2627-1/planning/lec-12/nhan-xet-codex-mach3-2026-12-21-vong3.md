# Nhận xét của Codex: mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `16fcc8b`; 14 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach3-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Báo cáo dựa trên 14 ảnh đính kèm, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên tôi đánh giá trạng thái cuối của từng trang. Các lượt bấm được mô tả trong phần góp ý là phương án đề xuất.

# I. Kể lại như sinh viên

## 1. Ý đồ của phần này

Khi có một triệu bản ghi, ngay cả chỉ mục cũng có thể lớn đến mức phải đọc nhiều khối mới tìm được một bản ghi. Em muốn tìm một khóa hoặc một khoảng khóa bằng ít lần đọc, đồng thời vẫn giữ được đường tìm ngắn khi chèn thêm dữ liệu làm đầy các khối. Phần này đi từ chỉ mục nhiều mức đến B+-Tree, giải thích vì sao cây có ít mức, cách tìm kiếm, tính chi phí và cách tách nút để cây vẫn cân bằng sau khi chèn.

Em hiểu mục tiêu chung. Tuy nhiên, vì sao chỉ mục nhiều mức đang tìm được trong ba lần đọc lại gặp khó khăn khi chèn, và khó khăn đó dẫn đến những quy tắc đặc biệt của B+-Tree như thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`).

## 2. Các phương pháp và thuật toán

### 2.1. Tìm trên chỉ mục dày

`lec12-s03-01`

**Ý tưởng em hiểu được.** Tìm trên một chỉ mục đã sắp thứ tự để xác định vị trí bản ghi cần lấy.

Em thấy một triệu bản ghi tương ứng với một chỉ mục dày gồm 10.000 khối. Hình cho biết cần 14 lần đọc để tìm trên chỉ mục này.

Chỉ mục dày lưu những gì, mỗi lần đọc khối nào, sau mỗi lần đọc loại được bao nhiêu khối và vì sao cần 14 lần — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

Em có thể liên tưởng đến tìm nhị phân từ công thức logarit cơ số hai, nhưng trên hình không có quá trình tìm để kiểm tra suy đoán ấy.

### 2.2. Chỉ mục thưa và chỉ mục nhiều mức

`lec12-s03-01`

**Ý tưởng.** Dùng một chỉ mục nhỏ hơn để chỉ đường đến đúng khối của mức dưới.

Em tìm mã 58583 như sau.

1. Xem bốn mốc 10101, 22222, 45565 và 76766.
2. Chọn 45565 vì đây là mốc lớn nhất không vượt quá mã cần tìm.
3. Theo con trỏ đến khối số 3.
4. Tìm thấy 58583 ở giữa khối này.

Cách làm này đúng vì các bản ghi được xếp theo mã. Mã em cần tìm đã qua mốc 45565 và chưa đến mốc 76766.

Khi chỉ mục vẫn còn lớn, em lập thêm một chỉ mục thưa ở phía trên. Cứ như vậy cho đến khi mức trên cùng chỉ còn một khối.

Khi tìm, em đọc một khối ở mỗi mức. Trong ví dụ, em chỉ cần đọc ba khối chỉ mục thay cho 14 lần đọc ở cách trước.

Khi chèn một mã vào khối đã đầy, những mục nào ở các mức trên phải thay đổi — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.3. Tổ chức chỉ mục bằng B+-Tree

`lec12-s03-02`, `lec12-s03-03`

**Ý tưởng.** Tổ chức chỉ mục thành một cây nhiều nhánh, có quy định sức chứa của từng nút và mọi lá đều nằm cùng mức.

Em đọc cây giảng viên như sau.

1. Gốc Mozart chia các tên thành hai nhóm.
2. Nút Einstein, Gold tiếp tục chia nhóm bên trái thành ba nhóm.
3. Nút Srinivasan chia nhóm bên phải thành hai nhóm.
4. Mười hai tên nằm trong năm lá ở mức cuối.
5. Các lá nối với nhau theo thứ tự tên.
6. Từ một tên ở lá, em có thể theo con trỏ đến khối chứa bản ghi.

Một nút có thể chia thành nhiều nhánh nên chỉ cần ít mức để quản lý nhiều tên. Mọi lá ở cùng mức nên việc tìm đến lá nào cũng cần đi qua cùng số mức.

So với chỉ mục nhiều mức trước đó, B+-Tree có thêm quy định về độ đầy của mỗi nút, số con và sự cân bằng của cây.

Em hiểu rằng các tên ở lá phải khác nhau. Một tên như Gold có thể xuất hiện thêm ở nút trong mà không vi phạm điều này.

Tuy nhiên, em còn thiếu hai thông tin.

- Quy tắc tổng quát để xác định giá trị của từng mốc phân cách từ các cây con bên dưới — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).
- Vì sao cần quy định nút phải đầy ít nhất khoảng một nửa và quy định này liên quan thế nào đến việc xử lý khối đầy — **không rút ra được từ trang chiếu** (`lec12-s03-02`).

### 2.4. Tìm một khóa

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Mỗi lần đọc một nút, chỉ đi tiếp theo nhánh còn khả năng chứa khóa cần tìm.

Em tìm Katz như sau.

1. Đọc gốc Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Đọc nút Einstein, Gold. Katz đứng sau Gold nên chọn nhánh ngoài cùng bên phải của nút này.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Theo con trỏ của Katz đến khối dữ liệu số 3.

Nếu đến lá mà không thấy tên cần tìm thì em báo không có.

Cách này đúng vì sau mỗi lần chọn nhánh, nếu Katz tồn tại thì Katz vẫn nằm trong cây con em vừa chọn. Các nhánh bị bỏ qua không thể chứa Katz.

So với tìm nhị phân, một lần đọc nút có thể chia vùng tìm kiếm thành nhiều phần hơn.

Em kể lại được đầy đủ cách tìm Katz khi ghép ba trang trên. Riêng trang có tiêu đề thuật toán tìm lại đang minh họa một truy vấn khoảng.

### 2.5. Tìm một khoảng khóa

`lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Tìm nơi bắt đầu một lần, sau đó đi ngang qua các lá liên tiếp để lấy những khóa thuộc khoảng.

Với khoảng từ El Said đến Kim, em làm như sau.

1. Từ gốc, tìm đến lá chứa El Said.
2. Bỏ qua Einstein và lấy El Said.
3. Sang lá kế tiếp, lấy Gold, Katz và Kim.
4. Sang lá tiếp theo, gặp Mozart đã vượt Kim nên dừng.

Em thu được bốn tên.

Cách làm này có tác dụng vì các lá nối với nhau theo thứ tự khóa. Sau khi gặp một tên vượt quá giới hạn trên, những tên tiếp theo cũng sẽ vượt giới hạn đó.

So với tìm từng tên riêng biệt, em tránh được việc quay lại gốc nhiều lần.

Em còn hai thắc mắc.

- Nếu tên bắt đầu khoảng không tồn tại, em phải bắt đầu lấy kết quả từ đâu — **không rút ra được từ trang chiếu** (`lec12-s03-06`).
- Khi đã gặp đúng Kim và biết các khóa ở lá đôi một khác nhau, vì sao em vẫn đọc thêm lá Mozart — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

### 2.6. Lấy bản ghi bằng chỉ mục phân cụm và không phân cụm

`lec12-s03-08`

**Ý tưởng.** Chi phí lấy các bản ghi sau khi tìm được khóa phụ thuộc vào cách bố trí bản ghi trong tệp.

Nếu tệp được xếp theo khóa, các bản ghi cần lấy có thể nằm gần nhau. Em đọc nhóm khối chứa các bản ghi đó.

Nếu tệp được xếp theo thứ tự khác, em có thể phải theo từng con trỏ đến những khối nằm rải rác.

Hai cách bố trí cho cùng kết quả truy vấn nhưng có chi phí đọc dữ liệu khác nhau.

Bốn tên vừa tìm được nằm trong những khối dữ liệu nào, cách đọc các khối đó và điều kiện để trường hợp phân cụm chỉ cần một lần định vị — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 2.7. Chèn khóa và tách lá

`lec12-s03-09`, `lec12-s03-10`

**Ý tưởng.** Khi một lá hết chỗ, chia nó thành hai lá cùng mức và bổ sung một mốc ở cha để tìm được lá mới.

Em chèn Adams như sau.

1. Tìm đến lá đầu chứa Brandt, Califieri và Crick.
2. Đặt Adams vào đầu lá theo thứ tự tên.
3. Lá có bốn tên, vượt sức chứa ba tên.
4. Giữ Adams và Brandt ở lá cũ.
5. Đưa Califieri và Crick sang lá mới ở bên phải.
6. Nối lá mới vào dãy lá.
7. Chép Califieri lên cha và thêm đường dẫn đến lá mới.
8. Cha có bốn con, vẫn vừa chỗ nên dừng.

Em hiểu từ hình rằng Califieri ở cha giúp chỉ đường, còn Califieri ở lá dùng để trỏ đến bản ghi. Vì thế, sau khi chép lên cha, Califieri vẫn cần được giữ ở lá.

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

Nếu việc tách tiếp tục đến gốc, em tạo một gốc mới có hai con. Khi đó mọi lá cùng tăng thêm một mức nên cây vẫn cân bằng.

Em còn thiếu ba chi tiết để có thể tự thực hiện trên một cây khác.

- Vì sao mốc Gold không còn cần thiết trong hai nút trong sau khi tách — **không rút ra được từ trang chiếu** (`lec12-s03-12`).
- Nếu ban đầu cây chỉ có một lá và lá ấy bị tràn, em phải tạo gốc mới trước hay sau bước đưa mốc lên cha — **không rút ra được từ trang chiếu** (`lec12-s03-10`).
- Cách cập nhật cụ thể các con trỏ giữa các lá để đường quét khoảng vẫn đúng sau khi tách — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`).

## 3. Kể lại các công thức chính bằng lời

### 3.1. Số khối của chỉ mục nhiều mức

`lec12-s03-01`

\[
\lfloor\log_2 10\,000\rfloor+1=14>3
\]

Em hiểu các con số trên hình như sau.

- Một triệu là số bản ghi.
- Một trăm là số mục chứa trong một khối chỉ mục.
- Nếu mỗi bản ghi có một mục thì cần 10.000 khối chỉ mục dày.
- Mỗi khối ở dưới có một mục chỉ đường ở trên, nên mức tiếp theo cần 100 khối.
- Một khối trên cùng đủ để chỉ đường đến 100 khối đó.

Em dùng kết quả để biết một đường tìm qua ba mức cần đọc ba khối chỉ mục.

Trong phép tính bên trái, logarit cơ số hai gợi ý quá trình chia đôi. Phần nguyên của logarit cộng một cho kết quả 14.

Vì sao công thức này đếm đúng số lần đọc trong trường hợp xấu nhất và hai phía có cùng tính chi phí đọc bản ghi hay không — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 3.2. Sức chứa của nút và chiều cao cây

`lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là số con tối đa của một nút trong.

- \(n-1\) là số khóa tối đa của một lá.
- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu của lá khác gốc, bằng một nửa sức chứa làm tròn lên.
- \(\lceil n/2\rceil\) là số con tối thiểu của nút trong khác gốc.
- Nếu gốc là lá, nó có thể chứa từ không đến \(n-1\) khóa.
- Nếu gốc là nút trong, nó phải có từ hai đến \(n\) con.

Với bậc 4, một lá thông thường phải có hai hoặc ba khóa, một nút trong có từ hai đến bốn con.

Em dùng những số này để phát hiện nút tràn và kiểm tra xem hai nút sau khi tách có hợp lệ không.

\(h_i\) là số mức của cây chỉ mục, tính gốc là mức một và tính cả mức lá. Cây giảng viên có ba mức.

### 3.3. Khoảng khóa và quy tắc chọn con

`lec12-s03-02`, `lec12-s03-06`

\[
K_{j-1}\le v<K_j,\qquad K_0=-\infty,\quad K_p=+\infty
\]

- \(v\) là khóa cần tìm.
- \(p\) là số con của nút đang xét.
- \(P_j\) là con trỏ đến cây con thứ \(j\).
- Hai mốc \(K_{j-1}\) và \(K_j\) giới hạn khoảng khóa mà cây con đó phụ trách.
- Dấu bằng bên trái cho biết khóa bằng mốc thì đi vào khoảng bắt đầu tại mốc đó.
- Hai giá trị vô cùng giúp diễn tả hai khoảng ngoài cùng.

Em dùng công thức để chọn nhánh tiếp theo.

Ví dụ, nếu tìm chính Gold tại nút Einstein, Gold thì em đi sang nhánh bên phải Gold.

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

Em dùng kết quả để giới hạn số khối chỉ mục cần đọc khi tìm kiếm.

### 3.5. Các bất đẳng thức trong chứng minh chiều cao

`lec12-s03-05`

Em hiểu hướng chứng minh là đếm số khóa ít nhất mà một cây có chiều cao cho trước bắt buộc phải chứa.

Đặt

\[
\delta=\lceil n/2\rceil.
\]

Đây là số con tối thiểu của một nút trong thông thường.

Trong biểu thức

\[
N\ge
2\delta^{h_i-2}
\left\lceil\frac{n-1}{2}\right\rceil
>\delta^{h_i-1},
\]

em hiểu từng thành phần như sau.

- Số 2 xuất phát từ hai con tối thiểu của gốc.
- Sau gốc, mỗi lần xuống thêm một mức, số nhánh được nhân với ít nhất \(\delta\).
- Có \(h_i-2\) lần nhân như vậy trước khi đến lá.
- Nhân số lá tối thiểu với số khóa tối thiểu của mỗi lá thì được số khóa tối thiểu của cây.
- Khi bậc ít nhất là 4, hai lần số khóa tối thiểu của lá lớn hơn \(\delta\), nên có thể dùng bất đẳng thức nghiêm để suy ra cận logarit.

Trường hợp cây chỉ có một mức được xét riêng vì gốc cũng là lá.

Em kiểm tra lại cây giảng viên bằng phép tính mới trên trang.

\[
2\cdot2^2\cdot2=16>12.
\]

Nếu cây bậc 4 có bốn mức, nó phải có ít nhất 16 khóa. Cây chỉ có 12 khóa nên chưa thể cao bốn mức.

Với bậc 3, bất đẳng thức nghiêm không còn đúng. Trang cho biết có thể có bốn khóa mà cây cao ba mức, trong khi công thức chỉ cho hai mức.

Hình dạng cụ thể của cây bốn khóa ấy để em tự kiểm tra phản ví dụ — **không rút ra được từ trang chiếu** (`lec12-s03-05`).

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

Em hiểu phép tính khi quay lại hình ở `lec12-s03-06`. Tuy nhiên, số thứ tự các bước trên hình và số thứ tự dưới công thức không hoàn toàn trùng ý nghĩa.

### 3.8. Chi phí lấy bản ghi sau khi tìm khoảng

`lec12-s03-08`

- Với \(t_S+b\,t_T\), \(b\) là số khối dữ liệu chứa các bản ghi khớp. Trang tính một lần chi phí \(t_S\) và \(b\) lần chi phí \(t_T\).
- Với \(m(t_S+t_T)\), trường hợp tốn kém nhất được tính như mỗi khóa khớp cần đọc một khối riêng.

Em dùng hai biểu thức để so sánh thời gian lấy cùng tập kết quả khi tệp dữ liệu được tổ chức khác nhau.

Cách xác định \(b\) từ bốn tên vừa tìm được và điều kiện để chỉ tính một lần \(t_S\) — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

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

**Bản này đã tiến bộ rõ nhất ở độ chính xác của định nghĩa, sự liên hệ giữa chứng minh chiều cao với ví dụ và khả năng bao quát trường hợp tách gốc.**

Tuy nhiên, phần lớn đề xuất về cách tổ chức trải nghiệm học vẫn chưa được triển khai. Sinh viên đã có thêm thông tin để giải thích một số công thức, nhưng vẫn phải tự ghép các trang để hiểu toàn bộ quá trình tìm kiếm và tính chi phí.

Cần phân biệt những cải tiến thực sự của vòng này với những điểm mạnh đã có ở bản được nhận xét trước.

## 2. Những đề xuất đã được thực hiện tốt

### 2.1. Làm rõ phạm vi của điều kiện khóa đôi một khác nhau

`lec12-s03-02`

**Mức thực hiện rất tốt.**

Nhận xét trước chỉ ra sự mâu thuẫn mà sinh viên có thể cảm nhận giữa câu “khóa đôi một khác nhau” và hình có nhiều lần xuất hiện của Mozart, Einstein, Gold.

Bản hiện tại đã sửa thành:

> Khóa ở lá đôi một khác nhau.

Chỉ thêm hai chữ “ở lá” đã giải quyết đúng điểm gây hiểu nhầm. Sinh viên có cơ sở để hiểu một khóa xuất hiện ở cả lá và nút trong vẫn hợp lệ.

Điều còn thiếu là giải thích chức năng của hai lần xuất hiện ấy ngay khi giới thiệu cây.

### 2.2. Làm rõ quy ước chiều cao và số con

`lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`

**Mức thực hiện tốt.**

Bản hiện tại cho biết rõ:

- Mọi lá cùng mức \(h_i\).
- Gốc ở mức 1.
- Cây giảng viên có lá ở mức 3.
- Nút đang xét có \(p\) con.

Đặc biệt, câu “Nút có \(p\) con” ở `lec12-s03-06` giải quyết trực tiếp thắc mắc về ký hiệu \(p\) trong nhận xét trước.

Sinh viên có thể dùng quy ước này để giải thích vì sao tìm Katz cần ba lần đọc chỉ mục.

### 2.3. Gắn phép đếm tối thiểu với cây 12 khóa

`lec12-s03-05`

**Mức thực hiện tốt về nội dung toán học.**

Dòng mới

\[
n=4,\ h_i=4\colon\quad
N\ge2\cdot2^2\cdot2=16>12
\]

là một trong những bổ sung có giá trị sư phạm nhất của vòng này.

Trước đây, sinh viên thấy cận bốn mức và cây thực tế ba mức. Bây giờ sinh viên còn có thể giải thích vì sao cây 12 khóa chưa thể đạt bốn mức.

Phép tính này tạo được liên hệ giữa định nghĩa sức chứa, ví dụ cụ thể và chứng minh tổng quát.

Đề xuất ban đầu về việc cho sinh viên **nhìn hình và tự đếm trước khi xem đại số** vẫn chưa được thực hiện.

### 2.4. Bao quát trường hợp gốc đồng thời là lá

`lec12-s03-10`

**Mức thực hiện khá tốt.**

Nhận xét trước cho biết nhánh tạo gốc mới chỉ xuất phát từ bước tách nút trong.

Trong bản hiện tại, cả tách lá và tách nút trong đều dẫn đến ô “đưa lên cha”, từ đó có nhánh “nút tách là gốc” đến bước tạo gốc mới.

Như vậy, về ý định thuật toán, trường hợp gốc là lá đã được bao quát.

Điểm còn vướng là tên của ô chung. Sinh viên có thể hiểu rằng phải thực hiện thao tác đưa lên cha trước khi kiểm tra xem có cha hay không. Đây là vấn đề về thứ tự đọc lưu đồ, có thể sửa bằng một thay đổi nhỏ.

## 3. Những đề xuất đã được thực hiện một phần

### 3.1. Phân biệt mốc chỉ đường và khóa trỏ bản ghi

`lec12-s03-02`, `lec12-s03-09`

Hình chèn Adams có hai nhãn rất hữu ích.

- “Chỉ đường” tại Califieri ở cha.
- “Trỏ bản ghi” tại lá mới.

Hai nhãn này giúp sinh viên giải thích được tại sao Califieri phải xuất hiện ở cả hai nơi.

Tuy nhiên, sinh viên gặp sự phân biệt này ở trang thứ mười, trong khi họ đã cần nó từ trang định nghĩa và trang ví dụ đầu tiên.

**Nên đưa kiến thức này về `lec12-s03-02`, sau đó dùng `lec12-s03-09` để củng cố.**

### 3.2. Phân biệt chép khi tách lá và chuyển khi tách nút trong

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`

Các nhãn “chép lên”, “chuyển”, “rời nút trong”, “vẫn ở lá” cùng với hình cha tạm năm con giúp theo dõi thao tác khá tốt.

Phần chép đã dễ giải thích hơn nhờ hai nhãn chỉ đường và trỏ bản ghi.

Phần chuyển vẫn chủ yếu được dạy dưới dạng quy tắc. Sinh viên nhìn thấy Gold đi lên gốc nhưng cần thêm một bước để hiểu vì sao hai nút trong mới không còn sử dụng Gold làm mốc nội bộ.

### 3.3. Liên kết công thức đếm khối với hình tìm khoảng

`lec12-s03-06`, `lec12-s03-08`

Các nhãn “lá đầu”, “lá giữa”, “lá cuối” trên hình là hữu ích. Chúng tương ứng với ba nhóm số hạng trong công thức.

Tuy nhiên, hai hệ thống đánh số vẫn khác nghĩa.

- Trên hình, bước 2 là quét lá đầu, bước 3 là sang lá kế.
- Trong công thức, nhóm 2 là các lá giữa, nhóm 3 là lá cuối.

Nếu sinh viên dùng số thứ tự để đối chiếu, họ có thể gán nhầm chi phí.

### 3.4. Giúp sinh viên đọc cấu tạo một nút

`lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`

Hình có ba con, hai mốc cùng các nhãn khoảng khóa. Định nghĩa cũng đã rõ hơn.

Tuy vậy, đề xuất phóng to một nút, biểu diễn xen kẽ mốc và con trỏ, giải thích quy tắc chọn giá trị mốc vẫn chưa được thực hiện đầy đủ.

## 4. Những đề xuất chưa được thực hiện hoặc chưa thấy bằng chứng thực hiện

- **Minh họa quá trình tràn khối trước khi giới thiệu B+-Tree** — `lec12-s03-01` vẫn chỉ có câu hỏi về khối đầy.
- **Giải thích phép so sánh 14 với 3** — `lec12-s03-01` chưa cho thấy quá trình tìm nhị phân trên các khối.
- **Tách phần trình bày tìm điểm và tìm khoảng** — `lec12-s03-06` vẫn ghép phần chữ tìm điểm với hình tìm khoảng.
- **Giải thích đầu mút không tồn tại và điều kiện dừng** — `lec12-s03-06` vẫn dùng khoảng có cả hai đầu mút tồn tại.
- **Đưa bất biến về cạnh thuật toán tìm** — bất biến vẫn ở cuối `lec12-s03-07`.
- **Minh họa hai cách bố trí bản ghi** — `lec12-s03-08` vẫn chỉ có bảng chi phí.
- **Giải thích tham số thời gian và ví dụ `takes`** — `lec12-s03-07` chưa nhắc lại giả thiết cần thiết.
- **Vẽ cây ở độ đầy tối thiểu và phản ví dụ bậc 3** — `lec12-s03-04`, `lec12-s03-05` vẫn chủ yếu dùng đại số.
- **Minh họa một phép chèn thực sự làm tăng chiều cao** — `lec12-s03-10`, `lec12-s03-13` chưa có ví dụ.
- **Ghi rõ đơn vị khóa và con trong bảng tính đúng** — `lec12-s03-13` vẫn ghi các cặp số bằng cùng một cách.
- **Thay đổi trình tự để sinh viên sử dụng chiều cao trước khi chứng minh cận** — `lec12-s03-02` đến `lec12-s03-08` vẫn giữ trình tự cũ.
- **Trả lời câu hỏi mở đầu ở trang cuối** — `lec12-s03-13` vẫn chủ yếu tổng kết tính đúng của phép chèn.

Các hình chèn Adams, câu hỏi Lamport, hình cha tạm năm con và bảng tính đúng tiếp tục là điểm mạnh. Theo mô tả trong nhận xét trước, phần lớn những thành phần này đã có từ vòng trước.

---

# III. Những điểm cần sửa trước hết

## Ưu tiên 1. Cho sinh viên thấy vì sao cần B+-Tree

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-01`, `lec12-s03-02`, `lec12-s03-04`.

### Vấn đề

Hiện tại, sinh viên có thể đặt một câu hỏi rất hợp lý.

> Chỉ mục nhiều mức đã tìm được trong ba lần đọc. Tại sao chuyển sang B+-Tree lại phải học thêm nhiều quy tắc, thậm chí với một triệu khóa còn thấy cận bốn mức?

Câu hỏi này quan trọng hơn việc bổ sung thêm định nghĩa. Nó liên quan trực tiếp đến lý do tồn tại của toàn bộ phần bài giảng.

Hai ví dụ trên trang còn có một khác biệt đáng chú ý.

Ở `lec12-s03-01`, mỗi khối chỉ mục chứa 100 mục và các mức được tính theo trường hợp đầy.

Ở `lec12-s03-04`, B+-Tree bậc 100 có tối đa 100 con nhưng mỗi lá chỉ có tối đa 99 khóa.

Thậm chí, một B+-Tree bậc 100 có ba mức chỉ chứa được tối đa

\[
100\cdot100\cdot99=990\,000
\]

khóa.

Vì vậy, với đúng một triệu khóa và quy ước của bài, cây này phải có ít nhất bốn mức. Kết hợp với cận ở `lec12-s03-04`, chiều cao bằng đúng bốn.

Đây là cơ hội rất tốt để giải thích rằng lợi ích của B+-Tree nằm ở khả năng duy trì đường tìm ngắn khi dữ liệu thay đổi.

### Đề xuất sửa `lec12-s03-01`

Giữ nguyên ví dụ 58583 và triển khai thêm tình huống chèn.

**Lượt 1 — Tìm thành công**

Giữ bốn khối dữ liệu như hiện tại. Làm nổi mốc 45565 và bản ghi 58583.

**Lượt 2 — Chèn vào khối đầy**

Ghi rõ trong hình minh họa nhỏ, mỗi khối dữ liệu chứa tối đa ba bản ghi.

Đưa 60000 vào giữa 58583 và 76543.

Khối tạm trở thành

\[
[45565,\ 58583,\ 60000,\ 76543].
\]

Vẽ ô thứ tư vượt khỏi khung và tô cam.

**Lượt 3 — Tách khối**

Chia thành hai khối.

\[
[45565,\ 58583]\qquad[60000,\ 76543].
\]

Vẽ thêm mốc 60000 cùng con trỏ đến khối mới ở mức chỉ mục phía trên.

**Lượt 4 — Mức trên cũng đầy**

Giả sử khối chỉ mục trong hình chứa tối đa bốn mục. Sau khi thêm 60000, nó có năm mục.

Tô cam mục thứ năm và đặt câu hỏi.

> Khối dưới tách làm khối trên tràn theo. Làm thế nào sửa những khối liên quan mà vẫn giữ mọi đường tìm ngắn như nhau?

Đến đây, bảng sức chứa và quy tắc tách nút ở các trang sau đã có lý do xuất hiện.

### Làm rõ phép so sánh 14 với 3

Ở `lec12-s03-01`, bổ sung ngay cạnh hình ba dòng.

- Chỉ mục dày có một mục cho mỗi bản ghi.
- Tìm nhị phân trên 10.000 khối cần tối đa 14 lần đọc khối chỉ mục.
- Chỉ mục ba mức cần ba lần đọc khối chỉ mục.

Ghi dưới cả hai cách rằng chưa tính lần đọc khối dữ liệu.

Có thể thêm một dãy thu nhỏ thể hiện số khối còn phải xét giảm dần từ 10.000 xuống khoảng 5.000, 2.500, 1.250, đến một khối.

---

## Ưu tiên 2. Dạy cách đọc một nút trước khi đưa bảng định nghĩa

**Trang liên quan:** `lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`.

### Vấn đề

Bản hiện tại đã sửa đúng phạm vi của điều kiện khóa khác nhau. Tuy nhiên, sinh viên vẫn gặp \(P_j\), \(K_j\), khoảng nửa kín và bảng sức chứa trước khi được thấy một nút cụ thể hoạt động thế nào.

Trong khi đó, hình Einstein, Gold đã có đủ dữ liệu để giải thích gần như toàn bộ định nghĩa.

### Hình đề xuất cho `lec12-s03-02`

Phóng to một nút thành năm ô xen kẽ.

\[
P_1\mid\text{Einstein}\mid P_2\mid\text{Gold}\mid P_3
\]

Ba con trỏ đi xuống ba lá.

- \(P_1\) dẫn đến `[Brandt, Califieri, Crick]`.
- \(P_2\) dẫn đến `[Einstein, El Said]`.
- \(P_3\) dẫn đến `[Gold, Katz, Kim]`.

Ghi phạm vi phụ trách dưới từng nhánh.

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold đến trước Mozart.

Giữ một phần gốc Mozart mờ phía trên để giải thích vì sao nhánh thứ ba đã bị giới hạn bởi tổ tiên.

Tô cùng màu hai lần xuất hiện của Einstein và hai lần xuất hiện của Gold. Vẽ một mũi tên từ Gold ở lá đến khối dữ liệu.

Đặt cạnh hình hai câu.

> Mốc ở nút trong giúp chọn nhánh.
> Khóa ở lá dẫn đến bản ghi.

Sau đó mới khái quát.

> Nút trong có \(p\) con cần \(p-1\) mốc phân cách. Trong cách xây cây ở đây, mỗi mốc lấy giá trị nhỏ nhất của cây con ngay bên phải nó.

### Thêm một câu hỏi kiểm tra ngay trên hình

> Nếu tìm chính Gold, em đi theo con trỏ nào? Vì sao chưa thể dừng tại Gold ở nút trong?

Câu hỏi này đồng thời kiểm tra ba kiến thức.

- Ý nghĩa của dấu bằng trong khoảng khóa.
- Sự khác nhau giữa mốc và khóa dữ liệu.
- Lý do phải đi xuống lá để tìm bản ghi.

Sau khi sinh viên trả lời được, việc giới thiệu bảng ở `lec12-s03-02` sẽ nhẹ hơn đáng kể.

### Hoàn thiện định nghĩa

Nên bổ sung vào `lec12-s03-02` hai tính chất đang chủ yếu thể hiện bằng hình.

> Các khóa tại mỗi lá được sắp thứ tự. Các lá được nối với nhau theo thứ tự khóa.

Hai tính chất này là cơ sở của thuật toán tìm khoảng và cũng cần được bảo toàn khi chèn.

---

## Ưu tiên 3. Ghép đúng thuật toán tìm, hình minh họa và chi phí

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`.

### Vấn đề

Sinh viên hiện phải giữ trong trí nhớ hai ví dụ đan xen.

1. Xem đường tìm Katz ở `lec12-s03-03`.
2. Chuyển sang định lý và chứng minh ở `lec12-s03-04`, `lec12-s03-05`.
3. Đọc thuật toán tìm điểm nhưng xem hình tìm khoảng ở `lec12-s03-06`.
4. Quay lại Katz để tính chi phí ở `lec12-s03-07`.
5. Quay lại khoảng để tính số khối ở `lec12-s03-08`.

Khoảng cách giữa một thao tác và công thức mô tả nó vẫn quá lớn.

### Cặp A — Tìm Katz rồi đếm khối

Ở `lec12-s03-03` hoặc phần tìm điểm của `lec12-s03-06`, dùng lại hình cây giảng viên.

Cho hiện lần lượt bốn bước.

1. Đọc Mozart, loại nhánh phải.
2. Đọc Einstein, Gold, loại hai nhánh đầu.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Đọc khối dữ liệu số 3.

Sau mỗi bước, cập nhật bộ đếm ở góc hình.

> 1 khối → 2 khối → 3 khối chỉ mục → 3 khối chỉ mục + 1 khối dữ liệu.

Đưa bất biến từ `lec12-s03-07` về cạnh hình.

> Sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn thuộc phần cây chưa bị loại.

Khi chuyển sang `lec12-s03-07`, giữ một hình thu nhỏ chỉ gồm bốn khối vừa đọc và đặt từng số hạng ngay dưới khối tương ứng.

Lúc này sinh viên có thể tự suy ra công thức chi phí trước khi nhìn bảng.

### Cặp B — Tìm khoảng rồi đếm khối

Ở `lec12-s03-06`, dành phần chữ cho đúng thuật toán đang được minh họa.

1. Tìm lá có thể chứa đầu trái của khoảng.
2. Tìm khóa đầu tiên lớn hơn hoặc bằng đầu trái. Nếu hết lá thì sang lá kế.
3. Lấy các khóa còn thuộc khoảng.
4. Hết lá thì đi theo con trỏ sang lá kế.
5. Dừng khi gặp khóa vượt đầu phải hoặc hết danh sách lá.

### Nên thay khoảng hiện tại bằng [Eklund, Lamport]

`lec12-s03-06`, `lec12-s03-08`, `lec12-s03-11`, `lec12-s03-12`.

Nhận xét trước đề xuất khoảng [El Said, Lamport]. Tôi đề xuất tiến thêm một bước bằng cách chọn cả hai đầu mút đều chưa tồn tại trong cây ban đầu.

Với thứ tự tên trong hình, Eklund nằm sau Einstein và trước El Said. Lamport nằm sau Kim và trước Mozart.

Quá trình tìm diễn ra như sau.

- Tìm Eklund, đi đến lá `[Einstein, El Said]`.
- Eklund không có, bắt đầu lấy từ El Said.
- Sang lá `[Gold, Katz, Kim]`, lấy cả ba tên.
- Sang lá `[Mozart, Singh]`, thấy Mozart đã vượt Lamport nên dừng.

Kết quả vẫn là bốn tên như hiện tại. Tất cả các phép đếm ở `lec12-s03-08` vẫn giữ nguyên.

Ví dụ mới giải quyết đồng thời ba vấn đề.

- Sinh viên thấy cách xử lý đầu trái không tồn tại.
- Việc đọc lá cuối không chứa kết quả có lý do rõ ràng.
- Lamport xuất hiện tự nhiên trước khi trở thành khóa cần chèn ở `lec12-s03-11`.

**Nếu giữ khoảng [El Said, Kim]**, cần ghi rõ hình đang sử dụng quy tắc quét đến khi gặp khóa lớn hơn đầu phải.

Với giả thiết khóa duy nhất của bài, có thể dừng ngay sau khi lấy Kim. Khi đó chỉ cần đọc bốn khối chỉ mục thay vì năm. Cách đếm năm khối hiện tại vẫn hợp lệ với quy tắc quét đang minh họa, nhưng sinh viên cần biết vì sao hai cách dừng cho chi phí khác nhau.

---

## Ưu tiên 4. Làm cho sinh viên tự đếm được từng loại chi phí

**Trang liên quan:** `lec12-s03-07`, `lec12-s03-08`.

### 4.1. Đếm khóa và đếm khối trên cùng một hình

Trang `lec12-s03-08` có ba đại lượng dễ lẫn.

- Số khóa khớp.
- Số khối chỉ mục được đọc.
- Số khối dữ liệu cần lấy.

Nên đặt hình đường tìm thu nhỏ ngay trên công thức.

**Hình đề xuất**

Phía trên có hai nút trong Mozart và Einstein, Gold. Phía dưới là ba lá liên tiếp.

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

Sau đó hỏi sinh viên.

> Một lá giữa phải chứa ít nhất hai khóa khớp. Với bốn khóa khớp, có thể có nhiều nhất bao nhiêu lá giữa?

Khi sinh viên trả lời hai, mới hiện cận sáu khối.

\[
\underbrace{h_i}_{\text{đến lá đầu}}
+
\underbrace{\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor}_{\text{số lá giữa tối đa}}
+
\underbrace{1}_{\text{dự phòng lá cuối}}
\]

Nên dùng chính các nhãn bằng chữ thay cho ba số thứ tự hiện tại. Cách này cũng giải quyết sự không thống nhất giữa `lec12-s03-06` và `lec12-s03-08`.

Ghi thêm một câu ngắn rằng lá đầu và lá cuối có thể trùng nhau. Số hạng cuối là phần dự phòng trong cận trên.

### 4.2. Minh họa cùng bốn bản ghi với hai cách bố trí

`lec12-s03-08`

Đây là phần còn thiếu hình nhất trong toàn mạch.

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

Ghi rõ hai kết quả này chỉ tính chi phí lấy bản ghi sau khi đã tìm được các khóa.

Cũng cần nêu giả thiết các khối phân cụm có thể đọc tuần tự sau một lần định vị. Việc tệp được sắp theo khóa chưa tự nó bảo đảm các khối nằm liên tiếp về mặt vật lý.

### 4.3. Giải thích các tham số thời gian và ví dụ `takes`

`lec12-s03-07`, `lec12-s03-08`

Nên giữ một chú thích nhỏ trên cả hai trang.

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.
- Đọc một khối rời mất 4,1 ms.
- Bộ đệm ban đầu rỗng.

Dòng `takes` cần nhắc lại tên phương pháp đối chiếu và lý do có chín lần đọc.

Nếu ví dụ này đã được giới thiệu ở mạch trước, chỉ cần một dòng nhắc lại giả thiết. Nếu không đủ diện tích, nên dành chỗ cho hình đường tìm Katz và chuyển phép so sánh `takes` sang phần tổng hợp.

---

## Ưu tiên 5. Đưa trực giác đếm nhánh lên trước chứng minh chiều cao

**Trang liên quan:** `lec12-s03-04`, `lec12-s03-05`.

### Điểm đã tiến bộ

Phép tính 16 lớn hơn 12 ở bản mới giải quyết được một phần quan trọng của nhận xét trước.

Tuy nhiên, phép tính này hiện xuất hiện sau khi sinh viên đã đọc gần hết chứng minh tổng quát.

Tôi đề xuất đảo thứ tự trình bày ngay trong hai trang này.

### Bắt đầu bằng một câu hỏi

> Muốn cây cao nhất có thể với một số khóa cố định, em nên làm các nút đầy nhất hay vơi nhất có thể?

Sau khi sinh viên chọn phương án vơi nhất, cho họ tự đếm.

### Hình đề xuất cho `lec12-s03-04`

Vẽ ba cây bậc 4 cạnh nhau, dùng ô vuông thay cho tên giảng viên.

- Cây hai mức có hai lá, mỗi lá hai khóa, tổng cộng ít nhất **4 khóa**.
- Cây ba mức có bốn lá, mỗi lá hai khóa, tổng cộng ít nhất **8 khóa**.
- Cây bốn mức có tám lá, mỗi lá hai khóa, tổng cộng ít nhất **16 khóa**.

Đặt số 12 của ví dụ giảng viên giữa hai mốc 8 và 16.

> Với 12 khóa, cây bậc 4 chưa thể cao đến bốn mức.

Sau đó mới đưa cận logarit và đối chiếu hai kết quả.

- Cận tổng quát cho biết chiều cao không vượt quá bốn.
- Phép đếm chi tiết theo bậc 4 cho biết chiều cao không vượt quá ba.

Sinh viên sẽ hiểu một cận trên có thể rộng hơn giới hạn chính xác của một trường hợp cụ thể.

### Chuyển từ hình sang chứng minh ở `lec12-s03-05`

Giữ một cây thu nhỏ cạnh biểu thức.

\[
N\ge
\underbrace{2}_{\text{con của gốc}}
\underbrace{\delta^{h_i-2}}_{\text{các mức tiếp theo}}
\underbrace{\left\lceil\frac{n-1}{2}\right\rceil}_{\text{khóa mỗi lá}}
\]

Gắn từng thừa số vào đúng phần hình tương ứng.

Phần đại số còn lại có thể giữ gần như nguyên bản. Chứng minh hiện tại đúng theo các giả thiết đã nêu.

### Minh họa phản ví dụ bậc 3

`lec12-s03-05`

Ở cuối trang, thay một phần khoảng trống bằng hình cây nhỏ.

- Gốc chứa mốc 3.
- Hai nút trong chứa mốc 2 và mốc 4.
- Bốn lá lần lượt chứa `[1]`, `[2]`, `[3]`, `[4]`.

Ghi cạnh hình.

- Mỗi nút trong có hai con.
- Mỗi lá có một khóa.
- Cây hợp lệ với bậc 3.
- Có bốn khóa và ba mức.
- Công thức đang xét chỉ cho hai mức.

Sinh viên có thể tự kiểm tra phản ví dụ và hiểu tại sao định nghĩa cho phép bậc 3 nhưng định lý chiều cao yêu cầu bậc ít nhất là 4.

---

# IV. Hoàn thiện phần chèn

Đây vẫn là phần tốt nhất của mạch. Nên giữ chuỗi Adams – câu hỏi Lamport – lời giải Lamport.

## 1. Giúp sinh viên tự suy ra quy tắc chép và chuyển

**Trang liên quan:** `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`.

### Tách lá

Hình ở `lec12-s03-09` đã có nhãn chỉ đường và trỏ bản ghi. Chỉ cần bổ sung một con trỏ nhỏ từ Califieri ở lá đến một ô bản ghi, kèm câu giải thích.

> Califieri vẫn phải ở lá để tìm được bản ghi. Cha nhận thêm một bản sao làm mốc chỉ đường.

### Tách nút trong

Ở `lec12-s03-12`, tận dụng năm con đã được đánh số.

Tô nhẹ ba con đầu thành một nhóm, hai con sau thành nhóm khác. Đặt Gold tại ranh giới hai nhóm.

Dưới hình cha tạm, cho hiện lần lượt.

- Ba con đầu cần hai mốc Califieri và Einstein.
- Hai con sau cần một mốc Kim.
- Gold phân cách hai nhóm vừa hình thành.

Sau đó chuyển Gold lên gốc.

> Gold phân cách hai nhóm con, nên sau khi tách, gốc là nơi cần mốc Gold.

Cách giải thích này giúp sinh viên tự suy ra vì sao Gold rời nút trong cũ, trong khi Califieri ở ví dụ trước phải được giữ tại lá.

## 2. Sửa tên ô chung trong lưu đồ

**Trang liên quan:** `lec12-s03-10`.

Bản hiện tại đã có nhánh chung tạo gốc mới. Nên giữ cấu trúc này và chỉnh tên ô để thứ tự thao tác chính xác hơn.

Sau hai thao tác tách lá và tách nút trong, cho cả hai đường đi đến cùng một ô quyết định.

> Nút vừa tách có phải gốc?

- **Có** → tạo gốc mới chứa mốc phân cách và hai con, sau đó dừng.
- **Không** → thêm mốc và con trỏ vào cha.

Sau đó kiểm tra cha còn vừa hay đã tràn. Nếu tràn thì tách nút trong và quay lại ô quyết định trên.

Hai mũi tên đi vào ô quyết định vẫn giữ nhãn “chép” và “chuyển”.

Đồng thời, đổi bước “tách lá” thành “tách lá và nối lại các lá”. Như vậy thuật toán bảo toàn luôn điều kiện cần cho truy vấn khoảng.

## 3. Minh họa một lần cây thực sự tăng chiều cao

**Trang liên quan:** `lec12-s03-10`, `lec12-s03-13`.

Cả Adams và Lamport đều kết thúc với chiều cao ba mức. Sinh viên chưa được quan sát trường hợp duy nhất khiến chiều cao tăng.

Nên thêm một hình nhỏ với cây bậc 4.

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

Dùng mũi tên đi lên để biểu thị gốc mới được tạo phía trên cây cũ.

Đặt kết luận ngay dưới hình.

> Chỉ khi tạo gốc mới, cây mới cao thêm. Mọi lá cùng tăng một mức nên cây vẫn cân bằng.

Ví dụ này đồng thời kiểm tra trường hợp gốc kiêm lá trong lưu đồ.

## 4. Làm rõ đơn vị đếm trong bảng tính đúng

**Trang liên quan:** `lec12-s03-13`.

Hai hàng đầu của cột “Chia” hiện rất dễ được đọc như cùng chia số khóa.

Nên ghi trực tiếp vào ví dụ.

- Tách lá — 4 **khóa** thành 2 khóa và 2 khóa.
- Tách nút trong — 5 **con** thành 3 con và 2 con.

Ở dòng đưa lên cha, đặt một trục khoảng khóa với một vạch mới \(K'\) chia khoảng cũ thành hai phần.

Ở hàng tách lá, bổ sung vào cột “Giữ” tính chất thứ tự và liên kết giữa các lá.

## 5. Thêm một kiểm tra sau khi chèn

**Trang liên quan:** `lec12-s03-12`, `lec12-s03-13`.

Đây là đề xuất mới để liên kết phần chèn với phần tìm kiếm.

Sau khi sinh viên xem Gold được chuyển lên gốc, đặt câu hỏi.

> Bây giờ tìm lại Katz. Đường tìm có thay đổi không? Số khối cần đọc có thay đổi không?

Cho hiện hai đường tìm cạnh nhau.

**Trước khi chèn**

Mozart → Einstein, Gold → Gold, Katz, Kim.

**Sau khi chèn Lamport**

Gold, Mozart → Kim → Gold, Katz.

Cả hai đường đều đi qua ba khối chỉ mục.

Có thể hỏi tiếp với khoảng [Eklund, Lamport] đã đề xuất ở phần trước.

- Trước khi chèn, truy vấn cho bốn tên.
- Sau khi chèn, truy vấn cho năm tên, có thêm Lamport.
- Đường quét ngang vẫn đi qua các lá theo đúng thứ tự.

Đây là một cách kiểm tra tính đúng rất trực quan. Sinh viên được dùng lại thuật toán đã học để kiểm tra kết quả của thuật toán mới.

---

# V. Đề xuất về mạch dẫn dắt và trình bày trực quan

## 1. Sắp xếp lại theo trình tự câu hỏi của người học

Tôi đề xuất trình tự sau, vẫn tận dụng gần như toàn bộ nội dung hiện tại.

### Bước 1. Vì sao chỉ mục cần thay đổi khi chèn?

`lec12-s03-00`, `lec12-s03-01`.

Tìm 58583, thử chèn 60000, quan sát khối dưới và khối trên cùng bị tràn.

### Bước 2. Một B+-Tree được tổ chức như thế nào?

`lec12-s03-03`, sau đó `lec12-s03-02`.

Xem cây giảng viên, phóng to nút Einstein, Gold, nhận diện mốc, con trỏ, lá và khối dữ liệu. Sau đó khái quát thành bảng định nghĩa.

### Bước 3. Muốn tìm Katz phải đọc bao nhiêu khối?

Phần tìm điểm của `lec12-s03-06` và `lec12-s03-07`.

Lần theo đường tìm, đếm khối, suy ra chi phí.

### Bước 4. Làm sao biết cây sẽ không quá cao?

`lec12-s03-04`, `lec12-s03-05`.

Đếm số khóa tối thiểu của cây hai, ba, bốn mức rồi tổng quát hóa thành định lý.

Lúc này sinh viên đã biết chiều cao quyết định số lần đọc, nên có lý do để quan tâm đến cận chiều cao.

### Bước 5. Muốn lấy cả một khoảng thì sao?

Phần tìm khoảng của `lec12-s03-06` và `lec12-s03-08`.

Đi xuống một lần, đi ngang qua các lá, đếm khóa, đếm khối chỉ mục, sau đó lấy bản ghi.

### Bước 6. Lá đầy thì làm gì?

`lec12-s03-09`.

Chèn Adams, tách lá, chép mốc lên cha.

### Bước 7. Nếu cha cũng đầy thì làm gì?

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`.

Đọc lưu đồ, dự đoán kết quả chèn Lamport, sau đó đối chiếu lời giải.

### Bước 8. Sau khi chèn, tại sao vẫn tìm đúng và tìm nhanh?

`lec12-s03-13`.

Kiểm tra độ đầy, khoảng khóa, liên kết lá, chiều cao và thử tìm lại Katz.

## 2. Tăng diện tích dành cho các hình có thao tác

**Trang liên quan:** `lec12-s03-01`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-12`.

Trong ảnh 1600 × 900, nhiều chữ trong hình chỉ cao khoảng 15–18 pixel. Khi chiếu trong phòng học, sinh viên ngồi cuối lớp có thể đọc được phần diễn giải bên trái nhưng khó đọc chính những khóa đang được thao tác.

Các trang cần ưu tiên chỉnh bố cục là:

- `lec12-s03-01` — hai hình nhỏ đặt cạnh nhau trong nửa phải.
- `lec12-s03-03` — hình cây đầy đủ nhưng các nhãn khoảng và con trỏ nhỏ.
- `lec12-s03-06` — người học phải phân biệt mờ, đậm, gạch ngang và nét đứt trên các ô nhỏ.
- `lec12-s03-09` — hai trạng thái trước và sau bị thu vào nửa phải trang.
- `lec12-s03-12` — ba trạng thái có ý nghĩa tốt nhưng phần hình sau tách còn nhỏ.

Nên thử bố cục chung cho các trang thao tác.

- Tiêu đề và một câu nhiệm vụ ở phía trên.
- Hình cây chiếm gần toàn bộ chiều rộng.
- Một hoặc hai dòng giải thích ở phía dưới.
- Giữ nguyên vị trí những nút không thay đổi qua các lượt bấm.

Với Adams, nên dùng một hình cây thay đổi qua từng lượt. Với Lamport, nên giữ ba trạng thái vì sinh viên cần đối chiếu lá tạm, cha tạm và cây sau tách.

## 3. Thống nhất ý nghĩa của màu và mũi tên

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`.

Có thể dùng các quy ước xuyên suốt sau.

- Xanh đậm cho đường đang tìm và nút đang đọc.
- Xanh lá cho khóa khớp hoặc khóa vừa chèn.
- Cam cho vị trí tràn và mốc đang được đưa lên.
- Xám nhạt cho phần cây không tham gia thao tác.
- Mũi tên đi xuống cho con trỏ đến cây con.
- Mũi tên ngang cho liên kết giữa các lá.
- Mũi tên đi lên có nhãn “chép” hoặc “chuyển” cho việc cập nhật cha.

Kết hợp màu với viền và nhãn chữ để hình vẫn đọc được trên máy chiếu có độ tương phản thấp.

Đặc biệt ở `lec12-s03-06`, nên làm mờ đường từ nút Einstein, Gold đến lá Gold, Katz, Kim khi đang minh họa quét ngang. Hiện đường này vẫn khá nổi, có thể khiến sinh viên tưởng phải quay lên cha để tìm lá tiếp theo.

## 4. Biến trang cuối thành câu trả lời cho câu hỏi mở đầu

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-01`, `lec12-s03-13`.

Dòng hiện tại

\[
N=12\to13\to14,\qquad h_i=3
\]

rất đáng giữ.

Nên bổ sung ba hình cây thu nhỏ, đặt cạnh nhau.

- Ban đầu có 12 khóa, năm lá, cao ba mức.
- Sau Adams có 13 khóa, sáu lá, cao ba mức.
- Sau Lamport có 14 khóa, bảy lá, cao ba mức.

Chỉ làm nổi những nút thay đổi sau mỗi phép chèn.

Phía dưới hình, ghi ba câu.

> **Tìm một khóa.** Đi xuống một nhánh ở mỗi mức.
> **Tìm một khoảng.** Đi xuống một lần rồi đi ngang qua các lá.
> **Chèn một khóa.** Tách nút tràn và cập nhật các mốc phía trên.

Dòng cuối trả lời câu hỏi mở đầu.

> Mọi lá luôn cùng mức và mỗi nút thông thường đều có độ đầy tối thiểu. Vì vậy, khi dữ liệu tăng, chiều cao cây vẫn tăng chậm.

---

# VI. Kết luận và chấm điểm

Bản hiện tại có nền tảng toán học tốt, ví dụ xuyên suốt có khả năng phát triển thành một câu chuyện hoàn chỉnh và phần chèn đã khá dễ theo dõi.

So với vòng trước, những cải tiến đáng ghi nhận nhất là điều kiện khóa ở lá đôi một khác nhau, ký hiệu số con \(p\), quy ước đếm mức, phép tính 16 khóa và nhánh tạo gốc mới dùng chung.

Hạn chế lớn nhất còn lại là **sinh viên có thể làm theo ví dụ nhưng chưa luôn tự giải thích được vì sao cần cấu trúc đó, vì sao thuật toán phải thực hiện từng bước và vì sao chi phí có từng số hạng như vậy.**

Nếu chỉ có thời gian cho một vòng chỉnh sửa nữa, tôi đề xuất tập trung vào năm việc theo thứ tự sau.

1. Minh họa chèn 60000 làm tràn khối và ảnh hưởng đến mức trên ở `lec12-s03-01`.
2. Phóng to nút Einstein, Gold, giải thích mốc và con trỏ ở `lec12-s03-02`.
3. Ghép từng thuật toán tìm với hình và phép đếm của nó, đổi khoảng thành [Eklund, Lamport] ở `lec12-s03-06` đến `lec12-s03-08`.
4. Cho sinh viên đếm 4, 8, 16 khóa trên hình trước khi chứng minh ở `lec12-s03-04`, `lec12-s03-05`.
5. Minh họa một lần tạo gốc mới và tìm lại Katz sau khi chèn ở `lec12-s03-10`, `lec12-s03-13`.

So với lần trước, tôi tăng điểm cho khả năng hiểu trực quan thuật toán, liên kết ví dụ–toán và cân bằng trực giác–chứng minh. Các tiêu chí về ý đồ, trình tự và trực quan hóa chưa có đủ thay đổi để tăng điểm. Ba tiêu chí có điều kiện dựa trên khả năng tự kể lại từ mặt trang vẫn chưa đạt ngưỡng 9.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

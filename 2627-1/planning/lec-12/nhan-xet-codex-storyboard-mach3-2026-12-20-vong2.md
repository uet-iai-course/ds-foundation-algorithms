# Nhận xét của Codex: storyboard mạch 3 "— Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach3-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Chỉ mục có thứ tự và B+-Tree", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 12 — Mạch 3 — Chỉ mục có thứ tự và B+-Tree

## 1. Kể lại như sinh viên

*Phần này chỉ dựa trên nội dung “Mặt trang” và mô tả hình dự kiến trong storyboard mạch 3 và storyboard chung. Em chưa sử dụng ghi chú bài giảng, nhận xét lần trước hay phần giải thích quyết định của người soạn.*

### 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi hoặc một khoảng bản ghi trong một tệp lớn mà chỉ phải đọc ít khối trên đĩa, kể cả khi có thêm dữ liệu. Phần này bắt đầu bằng việc lập chỉ mục nhiều mức để chọn khối cần đọc, sau đó giới thiệu B+-Tree, giải thích vì sao đường tìm ngắn, cách tìm kiếm và cách giữ cây cân bằng khi chèn.

Vì sao chỉ mục nhiều mức ban đầu chưa đáp ứng được yêu cầu khi chèn và B+-Tree khắc phục nhược điểm cụ thể nào của nó — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`).

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục thưa và chỉ mục nhiều mức — `lec12-s03-01`

**Ý tưởng.** Dùng khóa đầu của mỗi khối làm mốc chỉ đường, rồi lập thêm các tầng chỉ mục cho chính những khối chỉ mục đó.

Em hình dung cách làm như sau.

1. Ghi lại khóa đầu tiên và số hiệu của từng khối.
2. Khi tìm mã 58583, nhìn vào bốn mốc trên hình.
3. Chọn mốc 45565 vì mã cần tìm nằm từ mốc này đến trước mốc 76766.
4. Đi tới khối 3 để tìm bản ghi.
5. Nếu bảng chỉ mục quá lớn, lập thêm một bảng chỉ dẫn cho các khối của nó.
6. Khi tìm kiếm, bắt đầu từ khối trên cùng, mỗi tầng chọn một khối để đi xuống.

Với một triệu bản ghi, hình cho thấy đường tìm chỉ đi qua ba khối chỉ mục, trong khi tìm nhị phân cần 14 lần đọc.

Khác với tìm nhị phân, em có sẵn các mốc để chọn trực tiếp phần cần tìm tiếp theo.

**Những điều em chưa giải thích được:**

- Chỉ mục dày lưu những gì và khác chỉ mục thưa ở đâu.
- Vì sao một triệu bản ghi tạo ra lần lượt 10.000, 100 và 1 khối chỉ mục.
- Nếu các bản ghi không xếp theo khóa dùng làm mốc thì cách chọn khối có còn đúng không.
- Ba lần đọc đã bao gồm khối dữ liệu hay chưa.

Những điều này **không rút ra được từ trang chiếu** (`lec12-s03-01`).

#### B. Tổ chức chỉ mục bằng B+-Tree — `lec12-s03-02` đến `lec12-s03-05`

**Ý tưởng.** Tổ chức chỉ mục thành một cây nhiều nhánh, giới hạn sức chứa của từng nút và giữ tất cả các lá ở cùng một mức.

Em hiểu cấu trúc này như sau.

1. Bắt đầu từ gốc.
2. Mỗi nút trong có các khóa làm mốc để chia những giá trị cần tìm thành nhiều khoảng.
3. Mỗi khoảng có một đường đi xuống cây con tương ứng.
4. Các lá chứa những khóa cần tìm và được nối với nhau theo thứ tự.
5. Mỗi nút phải có đủ số khóa hoặc số con tối thiểu.
6. Vì mỗi mức tạo ra nhiều nhánh nên cây không thể cao tùy ý khi số khóa còn ít.

Trong cây 12 giảng viên, em thấy một gốc, hai nút trong và năm lá. Mỗi đường từ gốc đến lá đi qua ba nút.

So với chỉ mục nhiều mức, B+-Tree có thêm các điều kiện cụ thể về sức chứa và cân bằng. Em thấy các điều kiện đó được khôi phục khi chèn ở phần sau.

Tuy nhiên, vì sao một nút trong có thể có bốn con trong khi lá chỉ chứa ba khóa, mỗi khóa ở lá liên hệ với bản ghi thật như thế nào, và con trỏ cuối của lá dùng làm gì — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).

#### C. Tìm một khóa — `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Mỗi lần đọc một nút, chọn duy nhất nhánh còn có khả năng chứa khóa cần tìm.

Với Katz, em có thể kể lại đường đi.

1. Đọc gốc chứa Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Gặp nút chứa Einstein và Gold. Katz đứng sau Gold nên đi theo nhánh ngoài cùng bên phải.
3. Đọc lá chứa Gold, Katz, Kim và tìm thấy Katz.
4. Đọc thêm khối chứa bản ghi Katz.

Nếu tên cần tìm bằng đúng một mốc thì chọn phía bên phải mốc đó.

Cách này đúng vì sau mỗi lần chọn nhánh, nếu tên tồn tại thì nó vẫn nằm trong phần cây em đang xét. So với tìm nhị phân, một lần đọc nút có thể giúp em chọn giữa nhiều hơn hai hướng.

Em chưa biết từ ô Katz trên lá phải đi tới khối dữ liệu cụ thể nào, thuật toán trả về cái gì trước khi đọc bản ghi và phải làm gì nếu đến lá mà không gặp tên cần tìm.

Những điều này **không rút ra được từ trang chiếu** (`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`).

#### D. Tìm một khoảng khóa — `lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Đi xuống cây một lần để tìm nơi bắt đầu, rồi đi ngang qua các lá để lấy những khóa tiếp theo.

Ghép hình tìm kiếm với ví dụ ở trang chi phí, em kể lại được:

1. Tìm lá bắt đầu của khoảng từ El Said đến Kim.
2. Tại lá chứa Einstein và El Said, bỏ Einstein và lấy El Said.
3. Sang lá tiếp theo, lấy Gold, Katz và Kim.
4. Sang lá kế tiếp, gặp Mozart đã vượt quá Kim nên dừng.

Em lấy được bốn tên. Vì các tên được xếp theo thứ tự nên sau Mozart sẽ không còn tên nào thuộc khoảng đang tìm.

Khác với truy vấn điểm, em tiếp tục đi ngang qua các lá sau khi đã đi xuống cây. Em không phải tìm lại từ gốc cho từng tên.

Tuy nhiên, ngay khi đọc `lec12-s03-06`, em chưa được cho biết rõ khoảng đầu vào. Em phải đợi `lec12-s03-08` mới xác nhận được hai đầu mút.

Nếu tên ở cận dưới không tồn tại, hoặc đã tới lá cuối mà chưa gặp tên vượt cận trên thì xử lý thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-06`).

#### E. Lấy bản ghi qua chỉ mục phân cụm và không phân cụm — `lec12-s03-08`

**Ý tưởng.** Sau khi tìm được các khóa, cách sắp xếp tệp dữ liệu quyết định chi phí lấy các bản ghi tương ứng.

Em hiểu được hai trường hợp.

- Với chỉ mục phân cụm, tệp được xếp theo khóa đang tìm.
- Với chỉ mục không phân cụm, tệp được xếp theo một thứ tự khác.

Em đoán rằng trường hợp đầu cho phép đọc các bản ghi liên tiếp, còn trường hợp sau có thể phải đọc từng bản ghi ở những nơi khác nhau.

Tuy nhiên, bốn tên vừa tìm thấy thực sự nằm ở những khối dữ liệu nào, em phải lần theo các con trỏ ra sao và vì sao hai cách đọc có chi phí khác nhau — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

#### F. Chèn khóa và tách nút — `lec12-s03-09` đến `lec12-s03-13`

**Ý tưởng.** Chèn vào đúng lá theo thứ tự, chia nút khi vượt sức chứa và đưa mốc phân cách mới lên cha.

**Lần thứ nhất, chèn Adams.**

1. Tìm đến lá chứa Brandt, Califieri và Crick.
2. Thêm Adams vào đầu lá. Lá có bốn khóa nên vượt sức chứa.
3. Chia thành hai lá `[Adams, Brandt]` và `[Califieri, Crick]`.
4. Nối lá mới vào chuỗi lá.
5. Chép Califieri lên cha, đồng thời giữ Califieri ở lá mới.
6. Cha có bốn con, vẫn hợp lệ nên dừng.

**Lần thứ hai, chèn Lamport sau Adams.**

1. Tìm tới lá `[Gold, Katz, Kim]`.
2. Thêm Lamport vào cuối lá.
3. Chia thành `[Gold, Katz]` và `[Kim, Lamport]`.
4. Chép Kim lên cha.
5. Cha lúc này có năm con với bốn mốc Califieri, Einstein, Gold, Kim.
6. Chia năm con thành nhóm ba con và nhóm hai con.
7. Gold đứng ở ranh giới giữa hai nhóm nên được chuyển lên gốc.
8. Gốc trở thành `[Gold | Mozart]`.

Em hiểu vì sao đáp án là Gold. Kim là khóa đầu của lá mới, còn Gold phân cách hai nhóm con khi tách nút trong.

Điểm khác biệt giữa hai lần chèn là Adams chỉ làm tách lá, còn Lamport làm tách cả nút cha. Khi tách lá thì khóa được **chép** và vẫn ở lá. Khi tách nút trong thì khóa được **chuyển** và rời khỏi mức vừa tách.

Em cũng hiểu rằng nếu gốc bị tách thì cần tạo gốc mới có hai con.

Những chi tiết sau **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`):

- Khi đưa mốc mới lên cha, phải thêm con trỏ nào và đặt nó ở đâu.
- Gốc mới được nối với hai nút nào sau khi tách.
- Vì sao việc tạo gốc mới làm mọi đường tìm dài thêm như nhau.
- Nếu chèn một khóa đã tồn tại thì thuật toán đang xét có áp dụng được không.

### 1.3. Các công thức chính

#### A. Sức chứa của nút — `lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là bậc của cây và có thể đọc các giới hạn như sau.

- Lá khác gốc chứa từ \(\lceil(n-1)/2\rceil\) đến \(n-1\) khóa. Lấy một nửa sức chứa tối đa rồi làm tròn lên để biết số khóa ít nhất phải còn.
- Nút trong khác gốc có từ \(\lceil n/2\rceil\) đến \(n\) con. Cách tính tương tự nhưng lần này đếm số con.
- Nếu gốc là lá thì có thể chứa từ 0 đến \(n-1\) khóa.
- Nếu gốc là nút trong thì cần ít nhất hai con và có nhiều nhất \(n\) con.

Với cây bậc 4, em dùng các giới hạn này để kiểm tra lá có từ hai đến ba khóa và nút trong có từ hai đến bốn con.

Vì sao bậc của cây được định nghĩa bằng số con trỏ tối đa và vì sao hai loại nút lại đếm sức chứa khác nhau — **không rút ra được từ trang chiếu** (`lec12-s03-02`).

#### B. Khoảng khóa và quy tắc chọn con — `lec12-s03-02`, `lec12-s03-06`

\[
K_{j-1}\le v<K_j
\]

Em hiểu \(v\) là giá trị cần tìm, hai chữ \(K\) là hai mốc bao quanh giá trị đó, còn \(P_j\) là con trỏ cần đi theo.

Em lấy cả mốc bên trái và loại mốc bên phải. Hai giá trị vô cực giúp xử lý những tên đứng trước mốc đầu tiên hoặc từ mốc cuối cùng trở đi.

Em có thể dùng quy tắc này để chọn nhánh tìm Katz.

Tuy nhiên, \(p\) trong \(K_p=+\infty\) đếm gì, tại sao có \(p\) con trỏ nhưng chỉ có \(p-1\) khóa thực — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-06`).

#### C. Cận chiều cao — `lec12-s03-04`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

- \(N\) là tổng số khóa ở các lá.
- \(n\) là bậc của cây.
- \(\lceil n/2\rceil\) cho biết một nút trong khác gốc có ít nhất bao nhiêu nhánh.
- Logarit cho biết cần bao nhiêu lần tăng theo hệ số phân nhánh đó để đạt tới số khóa đang xét.
- Làm tròn lên để có một giới hạn nguyên cho chiều cao.

Em dùng kết quả để biết đường đi từ gốc đến lá dài tối đa bao nhiêu nút.

Cây 12 khóa có cận là bốn mức nhưng thực tế chỉ có ba mức. Với một triệu khóa và bậc 100, cây cao không quá bốn mức.

Em hiểu đây là **giới hạn trên**, cây thực tế có thể thấp hơn.

#### D. Công thức đếm trong chứng minh chiều cao — `lec12-s03-05`

\[
\delta=\lceil n/2\rceil,\qquad
N\ge 2\delta^{h_i-2}
\left\lceil\frac{n-1}{2}\right\rceil
>\delta^{h_i-1}.
\]

Em thử đếm ngược từ chiều cao cho trước.

- Số 2 đầu tiên là số con ít nhất của gốc.
- \(\delta\) là số con ít nhất của mỗi nút trong khác gốc.
- Số mũ \(h_i-2\) đếm số lần tiếp tục phân nhánh sau bước từ gốc xuống.
- Nhân số lá tối thiểu với số khóa tối thiểu trong mỗi lá để được số khóa mà cây bắt buộc phải có.

Nếu cây quá cao thì số khóa tối thiểu cần có sẽ vượt số khóa thực tế. Vì vậy có thể chặn chiều cao bằng cách lấy logarit.

Em thấy với bậc 3 có trường hợp bốn khóa nhưng cao ba mức, vượt cận vừa nêu.

Cây phản ví dụ đó được dựng thế nào và trường hợp cây chỉ có một mức được chứng minh ra sao — **không rút ra được từ trang chiếu** (`lec12-s03-05`).

#### E. Chi phí truy vấn điểm — `lec12-s03-07`

\[
(h_i+1)(t_S+t_T)
\]

- \(h_i-1\) đếm số nút trong cần đọc để chọn đường.
- Một lần đọc tiếp theo dành cho lá.
- Một lần đọc nữa dành cho khối chứa bản ghi.
- \(t_S+t_T\) là chi phí của một lần đọc khối theo bảng trên trang.
- Nhân số lần đọc với chi phí mỗi lần để được tổng thời gian.

Với Katz, ba nút chỉ mục và một khối bản ghi tốn \(16{,}4\) ms.

Với `takes`, cây cao bốn mức cho kết quả \(20{,}5\) ms, nhỏ hơn \(36{,}9\) ms.

Nếu chỉ đọc mạch này, từng thành phần \(t_S\), \(t_T\) đo gì, vì sao chúng nhận giá trị 4 và 0,1, và \(36{,}9\) ms thuộc phương pháp nào — **không rút ra được từ trang chiếu** (`lec12-s03-07`).

#### F. Số nút đọc khi tìm khoảng — `lec12-s03-08`

\[
h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

- \(h_i\) đếm đường đi từ gốc tới lá đầu tiên, đã tính cả lá đầu.
- \(m\) là số khóa khớp với truy vấn.
- Mẫu số là số khóa tối thiểu trong một lá.
- Phép chia rồi làm tròn xuống cho số lá giữa tối đa.
- Số 1 cuối dành cho lá cuối.

Với bốn tên từ El Said đến Kim, em thay số được sáu nút. Trang cho biết thực tế chỉ đọc hai nút trong và ba lá, tổng cộng năm nút.

Em phân biệt được ba con số **4 kết quả, 5 nút thực đọc, 6 nút theo cận trên**.

Tuy nhiên, tại sao số khóa khớp có thể dùng để chặn số lá giữa, vì sao phải làm tròn xuống và vì sao lá cuối có thể không chứa kết quả nào — **không rút ra được đầy đủ từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

#### G. Chi phí lấy bản ghi — `lec12-s03-08`

\[
t_S+b\,t_T
\qquad\text{và}\qquad
m(t_S+t_T)
\]

Em đọc được rằng công thức đầu áp dụng khi tệp xếp theo khóa của chỉ mục. Công thức sau áp dụng khi tệp có thứ tự khác và lấy số bản ghi khớp nhân với chi phí một lần đọc.

Nhưng \(b\) đếm gì, tại sao công thức đầu chỉ có một lần \(t_S\), công thức sau có luôn là chi phí thực tế hay chỉ là mức tối đa — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

#### H. Công thức tách nút và bảo toàn khoảng — `lec12-s03-09` đến `lec12-s03-13`

Khi tách lá, hai số

\[
\left\lceil\frac n2\right\rceil,\qquad
\left\lceil\frac{n-1}{2}\right\rceil
\]

cho biết số khóa ở hai lá sau khi chia. Với bậc 4, bốn khóa chia thành hai và hai.

Khi tách nút trong, hai số

\[
\left\lceil\frac{n+1}{2}\right\rceil,\qquad
\left\lceil\frac n2\right\rceil
\]

cho biết số con của hai nút sau khi chia. Với bậc 4, năm con chia thành ba và hai.

Số \(\lceil(n+1)/2\rceil\) còn cho biết vị trí khóa cần chuyển lên cha. Trong ví dụ Lamport, đó là khóa thứ ba, tức Gold.

Hai khoảng

\[
[K_{j-1},K'),\qquad [K',K_j)
\]

cho em biết mốc mới chia khoảng cũ thành hai phần nối tiếp. Giá trị bằng mốc mới thuộc phần bên phải.

Em hiểu các công thức được dùng để kiểm tra sau khi tách, hai nút vẫn đủ độ đầy và các khóa vẫn có đường tìm thích hợp.

Tuy nhiên, cách xác định \(K'\) trong từng loại tách và cách đối chiếu hai khoảng đó với các con trỏ trên cây Lamport chưa được chỉ ra trực tiếp — **không rút ra được từ trang chiếu** (`lec12-s03-13`).

---

## 2. Đánh giá tổng thể sau chỉnh sửa

**Bản sửa đã tiến bộ rõ nhất ở khả năng theo dõi một ví dụ cụ thể. Sinh viên hiện có thể tự giải thích vì sao tìm Katz đi qua ba nút và vì sao Gold được chuyển lên gốc khi chèn Lamport.**

Ba hình ảnh mà nhận xét lần trước xác định là quan trọng nhất đã được xử lý với mức độ khác nhau.

- **`lec12-s03-01` — Đã thực hiện khá tốt.** Có khung phóng chỉ mục thưa và đường tìm 58583 qua mốc 45565. Sinh viên đã có một phép chọn khối cụ thể.
- **`lec12-s03-03`, `lec12-s03-07` — Thực hiện được phần lớn.** Đường tìm Katz được đánh số và liên kết với bảng chi phí. Vẫn thiếu đoạn từ lá tới bản ghi thật.
- **`lec12-s03-12` — Đã thực hiện rất tốt.** Nút cha tạm thời có năm con đã xuất hiện đúng lúc. Đây là thay đổi có giá trị sư phạm lớn nhất của lần sửa này.

Điểm yếu còn lại tập trung ở ba câu hỏi mà sinh viên dễ đặt ra:

1. Vì sao đang có chỉ mục nhiều mức lại phải học thêm B+-Tree?
2. Tìm thấy một khóa trong lá khác với lấy được bản ghi thật như thế nào?
3. Vì sao công thức chi phí truy vấn khoảng có đúng những thành phần đó?

Sau khi đối chiếu `ghi-chu.md`, cả ba câu hỏi đều có đủ dữ kiện để giải quyết. Công việc còn lại chủ yếu là lựa chọn nội dung đưa lên hình và thay thế một số câu trên mặt trang.

## 3. Đối chiếu các đề xuất của lần nhận xét trước

### 3.1. Những đề xuất đã được thực hiện tốt

#### `lec12-s03-00` — Lời hứa đầu mạch đã chính xác hơn

Câu dẫn mới tách được hai thao tác tìm đúng lá bằng vài lần đọc và tiếp tục đọc các lá kế tiếp cho truy vấn khoảng.

Đã khắc phục nguy cơ khiến sinh viên hiểu rằng mọi truy vấn khoảng đều chỉ cần vài lần đọc, bất kể số kết quả.

**Đánh giá:** Đạt. Nên giữ ý này.

#### `lec12-s03-02`, `lec12-s03-03` — Phân biệt điều kiện cho phép với trạng thái hiện tại

Bảng mới đã phân biệt gốc với nút khác gốc, gốc là lá với gốc là nút trong. Điều kiện khóa đôi một khác nhau cũng đã xuất hiện.

Ở ví dụ bậc 4, mặt trang nêu rõ nút trong được có từ hai tới bốn con, còn hình ghi số con thực tế.

Đây là sửa đổi quan trọng vì sinh viên sẽ không còn thấy mâu thuẫn khi cha có bốn con sau khi chèn Adams.

**Đánh giá:** Tốt. Có thể hoàn thiện thêm bằng nhãn sức chứa trên hình.

#### `lec12-s03-04` — Đã sửa ngoại lệ tại gốc

Dòng trực quan mới giới hạn số nhánh tối thiểu cho nút trong khác gốc. Ví dụ một triệu khóa và cơ số 50 giúp sinh viên nhìn thấy tác dụng của việc phân nhánh rộng.

Việc giữ đồng thời chiều cao thực tế 3 và cận 4 cũng thích hợp.

**Đánh giá:** Đạt tốt cả về toán học và trực giác.

#### `lec12-s03-07` — Đường tìm Katz đã được nối với bảng chi phí

Bảng mới đánh số các bước tương ứng với hình `lec12-s03-03`. Mô hình đã ghi rõ truy vấn khớp một bản ghi, mỗi nút một khối và bộ đệm rỗng.

So sánh trên cùng bảng `takes` cũng đã được bổ sung.

**Đánh giá:** Tốt. Cần hoàn thành bước đọc bản ghi trên hình và ghi nhãn cho phương pháp dùng để so sánh.

#### `lec12-s03-09` — Chép Califieri và nối lá

Hình mới đã tiếp nhận gần như đầy đủ đề xuất trước:

- Califieri vẫn nằm ở lá.
- Nét đứt chỉ bản sao được đưa lên cha.
- Chuỗi lá sau chèn được vẽ lại.
- Cha được ghi rõ `4/4 con`.

Sinh viên có thể giải thích đồng thời vì sao thao tác chèn dừng và vì sao chuỗi lá vẫn phục vụ tìm khoảng.

**Đánh giá:** Rất tốt.

#### `lec12-s03-11`, `lec12-s03-12` — Câu hỏi Lamport và trạng thái trung gian

Giữ nguyên câu hỏi dự đoán là quyết định đúng. Ba khung mới ở trang lời giải đã cho sinh viên đủ dữ kiện để tự tính mốc chuyển lên.

Đặc biệt, vạch chia sau con trỏ thứ ba giúp giải thích vị trí của Gold bằng cấu trúc cây.

**Đánh giá:** Rất tốt. Nên dùng cách trình bày trạng thái trung gian này làm mẫu cho những thao tác khó khác của bài.

### 3.2. Những đề xuất mới được thực hiện một phần

- **`lec12-s03-01`** — Đã có ví dụ chọn khối, còn thiếu điều kiện tệp được sắp thứ tự, sức chứa 100 mục mỗi khối và giới hạn phạm vi của phép so sánh 14 với 3.
- **`lec12-s03-01`–`lec12-s03-02`** — Đã nhắc tới yêu cầu cân bằng khi chèn, chưa cho thấy tình huống chỉ mục nhiều mức tĩnh gặp khó khăn.
- **`lec12-s03-02`** — Bảng độ đầy đầy đủ hơn, nhưng cấu tạo vật lý của lá và nút trong vẫn chưa được thể hiện.
- **`lec12-s03-05`** — Đã thêm giả thiết chiều cao từ hai mức, bất đẳng thức chặt và phản ví dụ bậc 3. Chưa có hình đếm ngược hoặc xử lý trường hợp một mức.
- **`lec12-s03-06`** — Đã có quy ước hai đầu vô cực, hình ba bước và điểm dừng Mozart. Vẫn thiếu đầu vào của truy vấn khoảng ngay trên trang thuật toán và trường hợp tìm thất bại.
- **`lec12-s03-08`** — Đã định nghĩa \(m\), chú giải ba số hạng và ghi số nút thực đọc. Chưa giải thích đủ phép chia, làm tròn xuống và sự khác nhau giữa chi phí chỉ mục với chi phí lấy bản ghi.
- **`lec12-s03-10`** — Đã sửa điều kiện cha tràn thành vượt \(n\) con, thêm vòng lặp và phân biệt chép với chuyển. Điều kiện dừng và thao tác cập nhật con trỏ vẫn chưa hoàn toàn rõ.
- **`lec12-s03-13`** — Đã bổ sung tính chất khoảng vào bảng tính đúng. Chưa minh họa bằng các khoảng thật sau khi chèn Lamport và chưa giải thích cơ chế bảo toàn cân bằng.

### 3.3. Những đề xuất không thực hiện nhưng có lý do hợp lý

#### `lec12-s03-03`–`lec12-s03-07` — Không thêm trang tìm Katz riêng

Nhận xét trước đề xuất thêm một trang hoặc tích hợp đường tìm Katz vào cây mẫu. Bản sửa đã chọn phương án thứ hai.

Theo `storyboard-chung.md`, phần giảng hiện đã dùng đủ 55 trang. Mạch 3 có 14 trang, 32 phút, hai trang dự phòng trước đây đã được phân bổ cho mạch khác.

**Tôi đồng ý giữ 14 trang.** Đường tìm Katz có thể hoàn thiện ngay trong hình hiện tại.

#### `lec12-s03-04`–`lec12-s03-06` — Giữ chứng minh chiều cao trước thuật toán tìm

Bản sửa giữ trình tự của ghi chú bài giảng. Việc đưa đường tìm Katz lên `lec12-s03-03` đã giải quyết phần lớn lý do sư phạm của đề xuất đổi thứ tự trước đây.

Sinh viên được nhìn thấy một đường đi cụ thể trước khi học cận chiều cao.

**Có thể giữ thứ tự hiện tại**, với điều kiện `lec12-s03-04`–`lec12-s03-05` tận dụng đường đi đó để giải thích ý nghĩa của chứng minh.

---

## 4. Những chỗ cần sửa trước khi dựng trang chiếu

### Ưu tiên 1 — Cho sinh viên thấy vấn đề mà B+-Tree phải giải quyết

#### `lec12-s03-01` — Hoàn thiện phép chọn khối và phép so sánh

Ví dụ mới đã cho biết chọn 45565 khi tìm 58583. Tuy nhiên, nếu chỉ có đường được tô sẵn, sinh viên vẫn có thể ghi nhớ kết quả mà không tự suy ra quy tắc.

**Đề xuất hình:**

- Giữ bốn mốc 10101, 22222, 45565, 76766.
- Đánh dấu khoảng từ 45565 đến trước 76766.
- Đặt 58583 bên trong khoảng đó.
- Phóng khối 3 chứa `[45565, 58583, 76543]`, khoanh 58583.
- Ghi nhãn “Tệp xếp theo mã” và “Mốc lớn nhất ≤ 58583”.

Với hình nhiều mức, bổ sung nhãn “100 mục/khối” và phân biệt rõ vùng chỉ mục với vùng dữ liệu.

Khi đó sinh viên có thể tự suy ra:

\[
1\,000\,000
\xrightarrow{\div100}10\,000
\xrightarrow{\div100}100
\xrightarrow{\div100}1.
\]

Nhãn so sánh nên ghi “Nhị phân tối đa 14” và “Ba mức đọc 3”, đặt cả hai bên trong vùng chỉ mục.

Cần tránh để sinh viên mang 14 lần đọc ở đây so trực tiếp với 9 lần đọc trên `takes` của `lec12-s02-06`. Hai ví dụ có số khối và đối tượng tra cứu khác nhau.

#### `lec12-s03-01`–`lec12-s03-02` — Bổ sung động cơ chuyển sang B+-Tree

Đây vẫn là khoảng trống quan trọng nhất về ý đồ mạch.

Dòng dẫn `lec12-s03-00` thông báo rằng cây giữ được cân bằng khi chèn. Sinh viên chưa thấy việc chèn gây ra khó khăn gì cho cấu trúc vừa học.

Trong ghi chú §2.1–2.2, lý do đã được trình bày rõ. Các khối của chỉ mục tĩnh có thể đầy, việc chèn phát sinh khối tràn và làm mất lợi thế của đường tìm ngắn.

**Đề xuất thay câu hỏi ở `lec12-s03-01`:**

> Khối chỉ mục đã đầy. Chèn thêm khóa thế nào để đường tìm vẫn ngắn?

**Đề xuất hình nhỏ ở đầu `lec12-s03-03`:**

Một lá có ba ô chứa Brandt, Califieri, Crick. Bên ngoài là Adams đang chờ được chèn. Ghi dưới lá “3/3 khóa”.

Chỉ cần đặt ra tình huống, chưa cần giải ngay. Đến `lec12-s03-09`, sinh viên sẽ nhận ra đây chính là vấn đề đã được đặt ra từ đầu.

Cách này tạo một lý do cụ thể để học các giới hạn độ đầy của B+-Tree.

### Ưu tiên 2 — Hoàn thiện hình dung về một nút và một lần truy vấn

#### `lec12-s03-02` — Định nghĩa vẫn thiếu phần quan trọng của đối tượng

Phần “Chức năng” ghi rằng trang này đủ giả thiết và lượng từ của Định nghĩa 12.13. Đối chiếu với `ghi-chu.md`, nhận định đó chưa chính xác.

Những thành phần còn thiếu trên mặt trang gồm:

- Một nút chiếm một khối.
- Mỗi khóa ở lá đi kèm con trỏ tới bản ghi.
- Lá có con trỏ tới lá kế tiếp.
- Nút trong có \(p\) con trỏ và \(p-1\) khóa được xếp tăng dần.
- Chiều cao đếm số nút trên đường từ gốc tới lá, kể cả hai đầu.

Câu “Con trỏ \(P_j\) chỉ tới khóa trong \([K_{j-1},K_j)\)” cũng dễ làm sinh viên hiểu rằng con trỏ trỏ trực tiếp tới một khóa.

Nên sửa thành:

> Cây con \(P_j\) chứa các khóa thuộc \([K_{j-1},K_j)\).

Để tránh tăng số chữ, có thể chuyển phần cấu tạo nút sang hình của `lec12-s03-03`.

#### `lec12-s03-03` — Thêm hai phần phóng to ngay trên đường tìm Katz

**Hình phóng thứ nhất — Nút trong `[Einstein | Gold]`.**

Vẽ ba con trỏ xen kẽ hai khóa phân cách. Ghi ba khoảng tương ứng bên dưới.

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold trở đi trong phạm vi cây con hiện tại.

Đánh dấu \(P_1,P_2,P_3\) và hai mốc \(K_1,K_2\). Như vậy, sinh viên thấy được \(p=3\) và có hai khóa phân cách.

**Hình phóng thứ hai — Lá `[Gold, Katz, Kim]`.**

Vẽ ba con trỏ xuống bản ghi và một con trỏ ngang tới lá `[Mozart, Singh]`.

Đường đi Katz nên được đánh số đủ bốn bước:

1. Gốc `[Mozart]`.
2. Nút `[Einstein | Gold]`.
3. Lá `[Gold, Katz, Kim]`.
4. Khối dữ liệu số 3 chứa bản ghi Katz, mã 45565.

Vẽ một đường phân cách giữa vùng “Chỉ mục” và vùng “Dữ liệu”.

Đây là chi tiết có thể cải thiện đồng thời `lec12-s03-02`, `lec12-s03-06`, `lec12-s03-07` và `lec12-s03-08`. Sinh viên sẽ hiểu vì sao đã tới lá vẫn phải trả thêm chi phí đọc bản ghi.

Nếu diện tích hạn chế, ưu tiên đường Katz tới khối dữ liệu và con trỏ ngang của lá. Hai chi tiết này quan trọng hơn việc ghi số con dưới mọi nút.

### Ưu tiên 3 — Làm cho thuật toán tìm kiếm tự kể lại được

#### `lec12-s03-06` — Đưa đầu vào và điều kiện dừng lên hình

Trang hiện dành 14 từ cho câu so sánh với tìm nhị phân nhưng chưa nêu trực tiếp khoảng cần tìm.

Nên dành phần diện tích đó cho quy tắc chạy thuật toán.

**Mặt trang đề xuất:**

> Chọn nhánh chứa \(v\). Đến lá, tìm \(v\) hoặc báo không có.
> Tìm khoảng từ cận dưới, quét tới khi vượt cận trên hoặc hết lá.

Giữ bất đẳng thức chọn con và quy ước hai đầu vô cực ở dạng công thức hiển thị.

**Hình đề xuất:**

- Đầu hình ghi khoảng `[El Said, Kim]`.
- Đường xuống lá đầu ghi \(v=\text{El Said}\).
- Einstein có nhãn “Bỏ qua”.
- El Said có nhãn “Bắt đầu”.
- Khoanh El Said, Gold, Katz, Kim.
- Hai mũi tên ngang đi dọc chuỗi lá.
- Mozart có nhãn “Vượt cận, dừng”.

Nên phân biệt hai việc hiện dễ bị gộp vào cùng nhãn “bỏ qua”:

- Những lá không được đọc, thể hiện bằng cách làm mờ.
- Einstein nằm trong một lá đã đọc nhưng không được xuất, thể hiện bằng gạch nhẹ trên khóa.

Sự phân biệt này chuẩn bị trực tiếp cho việc đếm số nút ở `lec12-s03-08`.

#### `lec12-s03-07` — Làm rõ điều kiện của chi phí truy vấn điểm

Bảng hiện tại đã đúng về số học. Còn hai điểm đáng sửa.

**Thứ nhất, nhắc lại ý nghĩa của hai thời gian.**

`storyboard-chung.md` ghi \(t_S,t_T\) được nhắc tại cột “Bước” của trang này. Trong bảng hiện có, hai ký hiệu chỉ xuất hiện trong biểu thức chi phí.

Có thể đặt ở đầu cột chi phí một chú thích ngắn:

\[
\underbrace{4}_{\text{định vị}}
+
\underbrace{0{,}1}_{\text{truyền khối}}
=4{,}1\ \text{ms}.
\]

**Thứ hai, sửa dòng trực quan.**

Câu “Chi phí theo chiều cao, không theo cỡ bảng” dễ khiến sinh viên hiểu chi phí hoàn toàn độc lập với số bản ghi, trong khi chiều cao phụ thuộc vào số khóa.

Đề xuất thay bằng:

> Mỗi mức đọc một khối, lấy bản ghi thêm một khối.

Dòng so sánh `takes` nên ghi nhãn rõ ràng:

\[
\underbrace{20{,}5\ \text{ms}}_{\text{B+-Tree, 4 mức}}
<
\underbrace{36{,}9\ \text{ms}}_{\text{nhị phân, tối đa}}.
\]

Có thể dùng một phép thử miệng rất ngắn với tên Kelly. Kelly đi tới cùng lá với Katz, không tìm thấy và dừng sau ba lần đọc nút. Qua đó sinh viên hiểu điều kiện xuất hiện của số cộng thêm một.

---

### Ưu tiên 4 — Giải thích được vì sao bốn kết quả, năm nút và cận sáu

#### `lec12-s03-08` — Trang cần chỉnh nhiều nhất trong bản hiện tại

Trang đã cải thiện so với lần trước. Ba số hạng được chú giải, \(m\) được định nghĩa và số nút thực đọc đã xuất hiện bằng lời.

Tuy vậy, sinh viên vẫn phải tự nối ba hoạt động nhận thức khá khác nhau:

1. Đếm số khóa khớp.
2. Suy ra cận số nút đọc.
3. Tính chi phí lấy bản ghi thật.

Dòng \(6\ge5\) xác nhận hai kết quả tương thích nhưng chưa đủ để giải thích cách chúng được tạo ra.

#### `lec12-s03-06`, `lec12-s03-08` — Dùng cùng một dải ba lá để đếm

Đề xuất đặt ngay dưới ba lá trên hình `lec12-s03-06` các nhãn sau:

- `[Einstein, El Said]` — **1 khớp**.
- `[Gold, Katz, Kim]` — **3 khớp**.
- `[Mozart, Singh]` — **0 khớp, dừng**.

Đến `lec12-s03-08`, chỉ cần nhắc lại dải ba lá bằng biểu diễn rút gọn và hai phép đếm.

\[
m=\underbrace{1+3+0}_{\text{khóa khớp}}=4
\]

\[
\underbrace{2}_{\text{nút trong}}
+
\underbrace{3}_{\text{lá đọc}}
=5\text{ nút}.
\]

Sau đó giải thích cận bằng ba ý.

- Đường xuống đã tính lá đầu.
- Mỗi lá giữa chỉ chứa khóa khớp và có ít nhất hai khóa.
- Có thể phải đọc thêm lá cuối để biết đã vượt khoảng.

Với bốn kết quả, nhiều nhất hai lá giữa có thể được lấp đầy theo mức tối thiểu hai khóa mỗi lá. Ba lá giữa sẽ cần ít nhất sáu kết quả, vượt số kết quả đang có.

Đây chính là lý do chia và làm tròn xuống.

\[
\underbrace{3}_{\text{đến lá đầu}}
+
\underbrace{\lfloor4/2\rfloor}_{\text{tối đa 2 lá giữa}}
+
\underbrace{1}_{\text{lá cuối}}
=6.
\]

Trong cây đang xét chỉ có **một lá giữa**, nên thực tế đọc năm nút.

Nên thay câu trực quan “Lá giữa đầy từ một nửa” bằng:

> Mỗi lá giữa chỉ chứa khóa khớp và đầy ít nhất một nửa.

Phần “chỉ chứa khóa khớp” là mắt xích logic còn thiếu trong lập luận.

Ngoài ra, nên ghi rõ “đọc nhiều nhất” trước công thức tổng quát. Nếu truy vấn chỉ đi qua một lá, số cộng thêm một trong cận vẫn hợp lệ nhưng không phải là một lần đọc bắt buộc.

#### `lec12-s03-08` — Phân biệt số nút chỉ mục với số khối dữ liệu

Đây là đề xuất quan trọng của lần trước vẫn chưa được triển khai.

Bảng giảng viên trong storyboard chung cung cấp sẵn một ví dụ rất tốt.

**Hình đề xuất gồm hai dải khối dữ liệu.**

Dải thứ nhất giả sử tệp được xếp lại theo tên, mỗi khối ba bản ghi. Vẽ hai khối liền nhau:

- Khối 2 chứa Einstein, El Said, Gold.
- Khối 3 chứa Katz, Kim, Mozart.

Khoanh bốn tên cần lấy. Chúng nằm trên hai khối liên tiếp.

Dải thứ hai dùng đúng tệp xếp theo mã đang có trong bài:

- El Said và Gold ở khối 2.
- Katz ở khối 3.
- Kim ở khối 4.

Vẽ bốn con trỏ đi từ các khóa trên lá xuống vị trí bản ghi tương ứng.

Bổ sung ba chú thích:

- \(m\) đếm số bản ghi khớp.
- \(b\) đếm số khối dữ liệu liền nhau cần truyền.
- \(m(t_S+t_T)\) là chi phí **tối đa** khi phải đọc riêng từng bản ghi qua chỉ mục không phân cụm.

Với ví dụ giả định xếp theo tên, chi phí lấy bản ghi là:

\[
4+2\cdot0{,}1=4{,}2\ \text{ms}.
\]

Với bốn lần đọc riêng rẽ, chi phí tối đa là:

\[
4(4+0{,}1)=16{,}4\ \text{ms}.
\]

Cần ghi rõ đây là **chi phí cộng thêm sau khi tra chỉ mục**. Bốn bản ghi trong tệp thực nằm trên ba khối khác nhau, nên cũng cần tránh đồng nhất bốn bản ghi với bốn khối vật lý khác nhau.

**Cách bố trí trong giới hạn 14 trang:** chuyển toàn bộ phần đếm thực tế \(1+3+0\) và hai nút trong cộng ba lá lên hình `lec12-s03-06`. Dành `lec12-s03-08` cho cận tổng quát và hai cách bố trí dữ liệu. Có thể thay cột mô tả thứ tự tệp trong bảng bằng hai dải khối nhỏ. Không nên giữ nguyên 58 từ hiện tại rồi thêm nguyên một hình lớn.

---

### Ưu tiên 5 — Hoàn thiện thuật toán chèn để sinh viên áp dụng được cho cây khác

#### `lec12-s03-10` — Điều kiện dừng phải bao gồm trường hợp vừa đủ đầy

Nhãn “cha vượt \(n\) con” đã được sửa đúng theo nhận xét trước. Tuy nhiên, nhãn “còn chỗ: dừng” vẫn có thể gây hiểu nhầm.

Sau khi chèn Adams, cha có đúng bốn con. Cha đã đầy mà thuật toán vẫn dừng.

Nên ghi điều kiện theo trạng thái **sau khi chèn**.

Với cây bậc 4:

- Lá có tối đa ba khóa thì dừng.
- Lá có bốn khóa thì tách.
- Cha có tối đa bốn con thì dừng.
- Cha có năm con thì tiếp tục tách.

Trên sơ đồ tổng quát, dùng các nhãn \(\le n-1\) khóa và \(\le n\) con.

Cần thể hiện thêm hai chi tiết trong các ô hiện có.

- Ô “Đưa lên cha” ghi mốc mới và con trỏ tới nút mới.
- Ô “Tạo gốc mới” vẽ một gốc có một mốc phân cách và hai nhánh xuống hai nút vừa tách.

Đầu vào cũng nên ghi “khóa mới \(v\), con trỏ bản ghi” để thống nhất với giả thiết của Thuật toán 12.20.

#### `lec12-s03-11`, `lec12-s03-12` — Giữ ba khung, tăng khả năng tự dự đoán

Bản hiện tại đã đủ tốt để sinh viên tự tìm ra Gold.

Một điều chỉnh nhỏ cho hoạt động trên lớp là yêu cầu sinh viên ghi hai tên trước khi chọn đáp án:

1. Khóa nào đi từ lá lên cha?
2. Khóa nào đi từ cha lên gốc?

Ở khung thứ hai của lời giải, nên đánh số năm con trỏ từ 1 tới 5 và khoanh Gold ngay tại vạch phân chia.

Ở khung thứ ba, giữ Gold trong lá `[Gold, Katz]`. Điều này tránh cách hiểu rằng chuyển Gold lên gốc làm mất khóa Gold khỏi tầng dữ liệu.

Không cần thêm trang hoặc thêm một lượt giải thích dài.

---

## 5. Cân bằng trực giác và chứng minh

### `lec12-s03-04`, `lec12-s03-05` — Cho sinh viên đếm trước khi lấy logarit

Bản sửa đã hoàn thiện các bước biến đổi toán học, nhưng phần chứng minh vẫn là trang khó nhất để một sinh viên mới học tự tái hiện.

Đề xuất mở đầu bằng câu hỏi:

> Cây bậc 4 muốn cao bốn mức thì cần ít nhất bao nhiêu khóa?

**Hình đề xuất:** Dùng các chấm hoặc các ô nhỏ biểu thị số nút tối thiểu tại từng mức.

- Mức 1 có một gốc.
- Mức 2 có hai nút.
- Mức 3 có bốn nút.
- Mức 4 có tám lá.
- Mỗi lá có ít nhất hai khóa.

\[
1,\ 2,\ 4,\ 8\text{ lá}
\qquad
8\cdot2=16\text{ khóa tối thiểu}.
\]

Cây 12 khóa ở `lec12-s03-03` không thể cao tới bốn mức.

Ví dụ này còn giải đáp một thắc mắc tự nhiên. Tại sao định lý cho cận 4 trong khi cây chỉ cao 3? Phép đếm trực tiếp cho trường hợp cụ thể có thể cho kết quả chặt hơn cận logarit tổng quát.

Sau hình mới tổng quát hóa bằng \(\delta\).

#### Hai chi tiết toán học cần hoàn thiện ở `lec12-s03-05`

**Trường hợp một mức.** Bản sửa đã thêm điều kiện \(h_i\ge2\) vào phép đếm nhưng chưa khép trường hợp còn lại của định lý. Có thể trình bày ngắn bằng công thức hiển thị:

\[
h_i=1,\quad N\ge2
\quad\Longrightarrow\quad
1\le\lceil\log_\delta N\rceil.
\]

**Phản ví dụ bậc 3.** Dòng \(N=4,\ h_i=3\) cho biết cận bị vi phạm nhưng chưa chứng minh cho sinh viên thấy cây ấy thực sự tồn tại.

Vẽ một cây nhỏ gồm một gốc, hai nút trong và bốn lá, mỗi lá đúng một khóa. Đặt cạnh đó hai phép tính:

\[
n=3:\quad 2\cdot1=2=\delta
\]

\[
n=4:\quad 2\cdot2=4>\delta=2.
\]

Sinh viên sẽ thấy chính xác vì sao dấu lớn hơn nghiêm ngặt bị mất ở bậc 3.

Để giữ trang gọn, có thể thể hiện phép đếm và phản ví dụ dưới dạng hai sơ đồ số nhỏ, thay cho một phần lời diễn giải hiện có. Trang chứng minh hiện đã đủ 40 từ, cần thiết kế lại bố cục khi bổ sung hình.

### `lec12-s03-13` — Từ bảng kiểm điều kiện tới lời giải thích tính đúng

Bổ sung hàng bảo toàn khoảng là một sửa đổi đúng và cần thiết. Tuy nhiên, bảng hiện nay vẫn thiên về ghi kết quả của phép chứng minh.

Đặc biệt, hàng “tạo gốc mới | 2 con | cân bằng” chưa giải thích được tại sao có hai con thì cây cân bằng. Một cây có gốc hai con vẫn có thể có các lá ở độ sâu khác nhau.

Nên tổ chức trang quanh ba câu hỏi.

**1. Sau khi tách còn tìm đúng không?**

Dùng gốc `[Gold | Mozart]` vừa tạo thành ở `lec12-s03-12`. Vẽ ba vùng:

- Trước Gold.
- Từ Gold đến trước Mozart.
- Từ Mozart trở đi.

Đặt Katz trong vùng giữa, dùng nét đậm đánh dấu đường tìm qua nút `[Kim]` tới lá `[Gold, Katz]`.

Sinh viên có thể kiểm tra rằng đường tìm đã thay đổi nhưng vẫn tới đúng khóa cũ.

**2. Sau khi tách các nút có còn hợp lệ không?**

Đặt hai ví dụ số cạnh công thức tổng quát:

\[
4\text{ khóa}=2+2,\qquad
5\text{ con}=3+2.
\]

Đây là hai phép chia sinh viên vừa quan sát trong ví dụ Lamport.

**3. Sau khi tách các lá có còn cùng mức không?**

Thay kết luận chỉ ghi “2 con” bằng ý:

> Hai nút sau tách cùng mức. Gốc mới làm mọi đường dài thêm một nút.

Đến đây sinh viên có thể giải thích vì sao quá trình tách bảo toàn cân bằng.

### `lec12-s03-13` — Một phép kiểm tra trực quan có thể khép toàn bộ mạch

Đề xuất đưa kết quả hiện nằm trong ghi chú diễn giả lên mặt trang dưới dạng một dòng số:

\[
\begin{array}{c|ccc}
 & \text{Khóa} & \text{Lá} & \text{Chiều cao}\\
\text{Ban đầu} & 12 & 5 & 3\\
\text{Sau Adams} & 13 & 6 & 3\\
\text{Sau Lamport} & 14 & 7 & 3
\end{array}
\]

Đây là một cách cụ thể để trả lời câu hỏi đầu mạch. Sau hai lần chèn và ba lần tách nút, đường tìm vẫn đi qua ba mức.

Một phép thử còn có giá trị hơn là **tìm lại khoảng El Said đến Kim sau khi chèn Lamport**.

- Trước khi chèn, ba lá được đọc cho số kết quả lần lượt là 1, 3, 0. Dừng tại Mozart.
- Sau khi chèn, ba lá được đọc cho số kết quả lần lượt là 1, 2, 1. Dừng tại Lamport.

Cả hai lần đều trả bốn tên và đọc năm nút chỉ mục.

Phép thử này cho sinh viên thấy việc tách lá, sửa đường đi và cập nhật liên kết ngang đã bảo toàn khả năng tìm kiếm như thế nào. Có thể thực hiện bằng câu hỏi miệng trên chính hình `lec12-s03-12`, không cần thêm trang.

---

## 6. Đề xuất tổ chức bản tiếp theo trong giới hạn 14 trang

Tôi đề nghị giữ nguyên số trang, mã trang và thứ tự hiện tại. Các chỉnh sửa nên tập trung vào những thay đổi sau.

1. **`lec12-s03-00`–`lec12-s03-01`** — Giữ câu dẫn mới, hoàn thiện hình chọn khối và đặt ra vấn đề khối đầy.
2. **`lec12-s03-02`–`lec12-s03-03`** — Giữ bảng độ đầy, dùng hình cây mẫu để giải thích cấu tạo nút, con trỏ bản ghi và đường tìm Katz đủ bốn bước.
3. **`lec12-s03-04`–`lec12-s03-05`** — Giữ định lý, bổ sung phép đếm cụ thể trước khi tổng quát hóa.
4. **`lec12-s03-06`–`lec12-s03-08`** — Đưa thông tin đầu vào, điều kiện dừng và số khóa khớp từng lá lên hình thuật toán. Dành trang chi phí cho giải thích cận và lấy bản ghi.
5. **`lec12-s03-09`–`lec12-s03-12`** — Giữ trình tự hiện tại. Hoàn thiện điều kiện dừng, con trỏ mới và hình tạo gốc.
6. **`lec12-s03-13`** — Kiểm tra ba tính chất trên chính cây vừa chèn và trả lời câu hỏi đường tìm có còn ngắn hay không.

### Liên kết với mạch tiếp theo

Ở `lec12-s03-13`, có thể kết bằng câu hỏi:

> Tìm một bản ghi trên `takes` vẫn cần năm lần đọc. Có thể đi thẳng tới một khối không?

Câu hỏi này nối trực tiếp với `lec12-s04-00` về chỉ mục băm và giữ được mạch suy nghĩ xuyên suốt bài học.

### Các phép thử trước khi duyệt hình

- **`lec12-s03-01`** — Che đường tô sẵn, sinh viên có chọn đúng khối cho một mã khác không?
- **`lec12-s03-03`** — Sinh viên có chỉ được đâu là mốc phân cách, đâu là khóa ở lá và đâu là bản ghi thật không?
- **`lec12-s03-06`** — Đổi cận dưới thành một tên không tồn tại, sinh viên có biết bắt đầu quét ở đâu không?
- **`lec12-s03-08`** — Che công thức, sinh viên có giải thích được bốn kết quả, năm nút thực đọc và cận sáu không?
- **`lec12-s03-12`** — Che khung cuối, sinh viên có tự chọn Gold và chia năm con thành ba với hai không?
- **`lec12-s03-13`** — Che bảng tính đúng, sinh viên có tìm lại Katz và giải thích vì sao mọi lá vẫn cùng mức không?

Trong các phép thử trên, bản sửa hiện tại có triển vọng đáp ứng tốt nhất phép thử Lamport. Hai phép thử cần đầu tư thêm nhiều nhất là cấu tạo nút và chi phí truy vấn khoảng.

## 7. Chấm điểm

Bản sửa đã tiến bộ đáng kể ở trực quan hóa thao tác chèn, tính nhất quán của ví dụ xuyên suốt và liên kết giữa đường tìm với chi phí. Những thiếu hụt trong phần **Kể lại như sinh viên** vẫn khiến ba tiêu chí có điều kiện chưa đạt mức 9.

Điểm dưới đây dành cho storyboard sau chỉnh sửa hiện tại, trước khi áp dụng các đề xuất mới. Phần trực quan hóa được đánh giá theo kế hoạch hình, chưa bao gồm chất lượng hiển thị thực tế của SVG khi dựng trang chiếu.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

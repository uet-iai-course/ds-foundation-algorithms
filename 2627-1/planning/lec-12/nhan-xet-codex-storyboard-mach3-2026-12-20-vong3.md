# Nhận xét của Codex: storyboard mạch 3 "— Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach3-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Báo cáo nhận xét storyboard Bài 12 — Mạch 3 — Chỉ mục có thứ tự và B+-Tree

## 1. Kể lại như sinh viên

*Phần này chỉ dựa trên nội dung “Mặt trang” và mô tả hình dự kiến. Em chưa sử dụng phần giải thích quyết định của người soạn, ghi chú bài giảng hay nhận xét lần trước để bổ sung những gì còn thiếu.*

### 1.1. Ý đồ của phần này

Em cần tìm một bản ghi hoặc một khoảng bản ghi trên đĩa mà chỉ phải đọc một số ít khối để đến đúng vị trí cần tìm. Khó khăn là khi chèn thêm dữ liệu, các khối chỉ mục có thể đầy. Phần này đi từ việc dùng các mốc để chọn khối, tổ chức các mốc thành cây nhiều mức, tính chi phí tìm kiếm, đến cách tách nút để cây vẫn cân bằng sau khi chèn.

Em hiểu được mục tiêu chung. Tuy nhiên, vì sao khối đầy lại có thể làm đường tìm dài ra, và cấu trúc nhiều mức vừa giới thiệu gặp khó khăn cụ thể nào khi chèn — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`).

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục thưa và chỉ mục nhiều mức — `lec12-s03-01`

**Ý tưởng.** Ghi lại một mốc cho mỗi khối để biết cần đọc khối nào, rồi lập thêm chỉ mục cho chính những khối chỉ mục đó.

Em có thể kể lại cách tìm mã 58583 như sau.

1. Nhìn vào bốn mốc 10101, 22222, 45565 và 76766.
2. Chọn mốc lớn nhất không vượt quá mã cần tìm, tức 45565.
3. Mốc này chỉ tới khối 3.
4. Đọc khối 3 và tìm thấy 58583.

Khi chỉ mục có quá nhiều khối, em lập thêm một tầng chứa các mốc của những khối ấy. Em tiếp tục làm như vậy cho tới khi tầng trên cùng vừa một khối.

Khi tra cứu, em đọc từ trên xuống, mỗi tầng chọn một khối. Trong ví dụ một triệu bản ghi, em chỉ cần đọc ba khối chỉ mục.

Khác với tìm nhị phân phải liên tục thu hẹp vùng tìm kiếm, ở đây em dùng các mốc có sẵn để chọn phần cần đi tiếp.

Em vẫn chưa giải thích được đầy đủ:

- Chỉ mục dày lưu những gì mà cần tới 10.000 khối.
- Vì sao chọn khóa đầu khối lại bảo đảm không bỏ sót bản ghi.
- Nếu tệp xếp theo một thuộc tính khác thì cách chọn này còn đúng không.
- Con số 14 là số lần đọc tối đa hay số lần đọc của mọi lần tìm.

Những điều này **không rút ra được từ trang chiếu** (`lec12-s03-01`).

#### B. Tổ chức chỉ mục bằng B+-Tree — `lec12-s03-02`, `lec12-s03-03`

**Ý tưởng.** Tổ chức chỉ mục thành cây nhiều nhánh, giới hạn sức chứa của từng nút và giữ mọi lá ở cùng một mức.

Em hình dung cây này như sau.

1. Mỗi nút chiếm một khối.
2. Các nút trong chứa những mốc chia các khóa thành từng khoảng.
3. Muốn tìm một khóa, em đi theo nhánh chứa khoảng tương ứng.
4. Đến lá, em có thể theo con trỏ tới bản ghi thật hoặc đi ngang sang lá tiếp theo.

Trong cây giảng viên, mỗi lá chứa hai hoặc ba tên. Nút trong có thể có từ hai đến bốn con. Tất cả các lá đều nằm ở mức thứ ba.

Việc giới hạn số con tối thiểu khiến cây phải phân nhánh đủ rộng. Việc giữ các lá cùng mức khiến mọi đường tìm từ gốc xuống lá dài như nhau.

So với chỉ mục nhiều mức trước đó, em thấy B+-Tree có thêm quy định về sức chứa và cách xử lý khi nút quá đầy.

Tuy nhiên, quan hệ tổng quát giữa số mốc và số con trỏ của một nút trong, cách đánh số chúng, cũng như vì sao lá chứa ít hơn một khóa so với số con tối đa của nút trong — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).

#### C. Ước lượng chiều cao bằng cách đếm ngược — `lec12-s03-04`, `lec12-s03-05`

**Ý tưởng.** Muốn biết cây có thể cao đến đâu, em thử xem một cây có chiều cao cho trước phải chứa ít nhất bao nhiêu khóa.

Em kể lại được các bước.

1. Nếu cây có nhiều mức, gốc phải có ít nhất hai con.
2. Mỗi nút trong tiếp theo phải có một số con tối thiểu.
3. Cứ xuống thêm một mức, số nút tối thiểu lại tăng lên theo số nhánh ấy.
4. Đến mức lá, mỗi lá lại phải có một số khóa tối thiểu.
5. Nhân các số lượng tối thiểu này, em biết một cây cao như vậy cần ít nhất bao nhiêu khóa.
6. Từ số khóa đang có, em suy ngược ra giới hạn chiều cao.

Cách này giải thích vì sao cây có thể chứa rất nhiều khóa mà đường tìm vẫn ngắn.

Em biết ở bậc ba có một trường hợp bốn khóa nhưng cây cao ba mức, khiến cận vừa học bị sai. Tuy nhiên, hình dạng cụ thể của cây phản ví dụ ấy — **không rút ra được từ trang chiếu** (`lec12-s03-05`).

#### D. Tìm một khóa — `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Ở mỗi nút, chọn nhánh duy nhất có thể chứa khóa cần tìm, cho đến khi gặp lá.

Với Katz, em làm như sau.

1. Đọc gốc chứa Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Đọc nút chứa Einstein và Gold. Katz đứng sau Gold nên đi theo nhánh cuối.
3. Đọc lá chứa Gold, Katz, Kim và tìm thấy Katz.
4. Theo con trỏ của Katz tới khối dữ liệu số 3 để lấy bản ghi.

Em đọc ba nút chỉ mục và một khối dữ liệu.

Cách tìm này đúng vì sau mỗi lần chọn nhánh, nếu Katz tồn tại thì Katz vẫn thuộc phần cây em đang xét. Khác với tìm nhị phân, một nút có thể chia vùng tìm kiếm thành nhiều hơn hai phần.

Nếu tìm một tên không tồn tại, thuật toán kiểm tra gì ở lá, trả về gì và có cần đọc thêm khối dữ liệu hay không — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-07`).

#### E. Tìm một khoảng khóa — `lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Đi xuống cây một lần để tới vị trí bắt đầu, sau đó đi ngang qua chuỗi lá theo thứ tự khóa.

Với khoảng từ El Said đến Kim, em thực hiện được như sau.

1. Tìm đến lá chứa Einstein và El Said.
2. Bỏ Einstein vì đứng trước El Said. Lấy El Said.
3. Sang lá tiếp theo, lấy Gold, Katz và Kim.
4. Sang lá chứa Mozart và Singh. Mozart đã vượt Kim nên dừng.

Ba lá lần lượt cho một, ba và không có kết quả. Tổng cộng em tìm được bốn tên sau khi đọc hai nút trong và ba lá.

Vì các lá nối nhau theo thứ tự tăng, một khi đã gặp tên vượt quá cận trên thì những tên phía sau cũng không còn thuộc khoảng cần tìm.

Khác với truy vấn điểm, em tiếp tục đi ngang ở mức lá. Em không cần quay lại gốc cho từng tên.

Em còn băn khoăn ba trường hợp:

- Nếu tên ở cận dưới không tồn tại thì bắt đầu lấy kết quả từ đâu?
- Nếu lá đầu không có tên nào khớp thì có dừng không?
- Nếu đã tới lá cuối mà vẫn chưa gặp tên vượt cận trên thì xử lý thế nào?

Quy tắc tổng quát cho các trường hợp này **không rút ra được từ trang chiếu** (`lec12-s03-06`).

#### F. Lấy bản ghi qua chỉ mục phân cụm và không phân cụm — `lec12-s03-08`

**Ý tưởng.** Sau khi tìm được các khóa, chi phí lấy bản ghi phụ thuộc vào cách sắp xếp tệp dữ liệu.

Em hiểu hai trường hợp.

- Nếu tệp xếp theo khóa của chỉ mục, các bản ghi cần lấy nằm gần nhau theo thứ tự tìm kiếm.
- Nếu tệp xếp theo thứ tự khác, em có thể phải theo từng con trỏ đến những vị trí khác nhau.

Trường hợp thứ nhất có vẻ cho phép đọc liên tiếp. Trường hợp thứ hai có thể tốn tới một lần đọc riêng cho mỗi kết quả.

Tuy nhiên, bốn tên vừa tìm thấy nằm ở những khối dữ liệu nào, em lần theo các con trỏ ra sao và vì sao hai cách tổ chức dẫn đến hai cách tính chi phí khác nhau — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

#### G. Chèn khóa và tách nút — `lec12-s03-09` đến `lec12-s03-13`

**Ý tưởng.** Chèn vào đúng lá, chia đôi nút khi quá đầy và đưa mốc phân cách lên cha, lặp lại nếu cha cũng quá đầy.

**Chèn Adams — `lec12-s03-09`**

1. Tìm lá đầu chứa Brandt, Califieri và Crick.
2. Chèn Adams vào đúng vị trí theo thứ tự chữ cái.
3. Lá có bốn khóa, vượt sức chứa ba khóa.
4. Tách thành hai lá chứa Adams, Brandt và Califieri, Crick.
5. Nối lá mới vào chuỗi lá.
6. Chép Califieri lên cha, vẫn giữ Califieri ở lá.
7. Cha có bốn con, vừa đúng sức chứa nên dừng.

**Chèn Lamport — `lec12-s03-11`, `lec12-s03-12`**

1. Tìm đến lá chứa Gold, Katz và Kim.
2. Thêm Lamport, khiến lá có bốn khóa.
3. Tách thành hai lá chứa Gold, Katz và Kim, Lamport.
4. Chép Kim lên cha.
5. Cha có năm con, vượt sức chứa bốn con.
6. Chia năm con thành hai nhóm, nhóm trái có ba con và nhóm phải có hai con.
7. Chuyển Gold, mốc nằm giữa hai nhóm, lên gốc.
8. Gốc trở thành `[Gold | Mozart]`. Gold vẫn còn ở lá `[Gold, Katz]`.

Điểm khác với Adams là lần này việc tách lan lên thêm một mức.

Em hiểu được sự khác nhau giữa **chép lên** và **chuyển lên**. Khi tách lá, khóa phân cách vẫn nằm trong lá. Khi tách nút trong, mốc được chuyển lên cha và rời khỏi hai nút trong vừa chia.

Nếu chính gốc phải tách, em tạo một gốc mới với hai con. Khi đó mọi lá cùng sâu thêm một mức, nên cây vẫn cân bằng.

Em còn thiếu một số chi tiết để tự viết hoặc chạy thuật toán trên cây khác:

- Đầu vào có cần con trỏ tới bản ghi mới không?
- Khi đưa mốc lên cha, con trỏ mới được đặt ở vị trí nào?
- Khi tách một lá bất kỳ giữa chuỗi, phải sửa những liên kết ngang nào?
- Tại sao trước khi chèn Lamport, hình lại mô tả năm con trỏ nhưng chỉ đánh số từ một đến bốn?

Các chi tiết này **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-11`).

### 1.3. Các công thức chính

#### A. Sức chứa của nút — `lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là bậc của cây, đồng thời là số con tối đa của một nút trong.

- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu của một lá khác gốc.
- \(n-1\) là số khóa tối đa của một lá.
- \(\lceil n/2\rceil\) là số con tối thiểu của một nút trong khác gốc.
- \(n\) là số con tối đa của nút trong.

Dấu làm tròn lên giúp em lấy số nguyên tối thiểu đủ để thỏa yêu cầu về độ đầy.

Gốc có ngoại lệ riêng. Nếu gốc là lá thì có thể chưa chứa khóa nào. Nếu gốc là nút trong thì phải có ít nhất hai con.

Với cây bậc bốn, em dùng các giới hạn này để kiểm tra lá có từ hai đến ba khóa, nút trong có từ hai đến bốn con.

#### B. Khoảng khóa và quy tắc chọn con — `lec12-s03-02`, `lec12-s03-06`

\[
K_{j-1}\le v<K_j
\]

Em hiểu \(v\) là giá trị cần tìm. Hai mốc bao quanh nó quyết định nhánh cần đi. Giá trị bằng mốc bên trái được nhận, còn giá trị bằng mốc bên phải thuộc nhánh kế tiếp.

Hai đầu vô cực giúp áp dụng cùng một quy tắc cho cả nhánh đầu và nhánh cuối.

Tuy nhiên, \(p\) đếm gì, từng \(P_j\) và \(K_j\) nằm ở vị trí nào trên nút `[Einstein | Gold]` — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`).

#### C. Cận chiều cao — `lec12-s03-04`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

- \(h_i\) là số mức của cây, tính từ gốc tới lá.
- \(N\) là tổng số khóa nằm ở các lá.
- \(\lceil n/2\rceil\) là số nhánh tối thiểu của một nút trong khác gốc.
- Logarit cho biết số lần phân nhánh cần thiết để đạt tới quy mô đang xét.
- Làm tròn lên cho em một giới hạn nguyên đối với chiều cao.

Với 12 khóa và bậc bốn, công thức cho cận bốn mức, còn cây thật có ba mức. Với một triệu khóa và bậc 100, cây cũng chỉ cao tối đa bốn mức.

Em dùng kết quả này để ước lượng số nút phải đọc khi đi từ gốc tới lá.

#### D. Các công thức trong chứng minh — `lec12-s03-05`

\[
\delta=\lceil n/2\rceil,\qquad
2\delta^{h_i-2}
\]

Em hiểu số hai xuất phát từ hai con tối thiểu của gốc. Mỗi mức phân nhánh tiếp theo nhân số nút lên ít nhất \(\delta\) lần. Số mũ đếm số lần phân nhánh sau bước đầu tiên.

\[
N\ge
2\delta^{h_i-2}\left\lceil\frac{n-1}{2}\right\rceil
>\delta^{h_i-1}
\]

Em lấy số lá tối thiểu nhân với số khóa tối thiểu trên mỗi lá để tìm số khóa tối thiểu của cả cây.

Khi bậc từ bốn trở lên, biểu thức ấy lớn hơn lũy thừa ở vế phải. Lấy logarit rồi làm tròn giúp em suy ra cận chiều cao.

Trường hợp chỉ có một mức được kiểm tra riêng. Với bậc ba, dấu lớn hơn nghiêm ngặt không còn đúng nên lập luận trên không dùng được.

Em theo được phép biến đổi, nhưng cách tự dựng cây ít khóa nhất để kiểm tra từng bước đếm — **không rút ra được từ trang chiếu** (`lec12-s03-05`).

#### E. Chi phí truy vấn điểm — `lec12-s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Em tách công thức thành các phần sau.

- \(h_i-1\) lần đọc nút trong để chọn nhánh.
- Một lần đọc lá để tìm khóa.
- Một lần đọc khối dữ liệu để lấy bản ghi.
- \(t_S+t_T\) là thời gian của một lần đọc khối theo mô hình đang dùng.

Với Katz, em đọc bốn khối, mỗi khối hết 4,1 ms, tổng cộng 16,4 ms. Với `takes`, em đọc năm khối, hết 20,5 ms.

Tuy nhiên, \(t_S\) và \(t_T\) lần lượt đo thao tác vật lý nào, vì sao được thay bằng 4 và 0,1, và 36,9 ms là chi phí của phương pháp nào — **không rút ra được từ trang chiếu** (`lec12-s03-07`).

#### F. Số nút đọc khi tìm khoảng — `lec12-s03-08`

\[
h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

Em hiểu công thức này cho số nút chỉ mục đọc nhiều nhất.

- \(h_i\) tính đường từ gốc tới lá đầu tiên, đã bao gồm lá đầu.
- \(m\) là số khóa khớp với truy vấn.
- Mẫu số là số khóa tối thiểu của một lá khác gốc.
- Mỗi lá giữa chỉ chứa khóa khớp, nên lấy tổng số khóa khớp chia cho sức chứa tối thiểu sẽ cho số lá giữa nhiều nhất.
- Làm tròn xuống vì chỉ đếm những lá nguyên vẹn.
- Số một cuối cùng dành cho lá cuối có thể phải đọc thêm.

Trong ví dụ, ba lá cho tổng cộng bốn tên. Em thực tế đọc hai nút trong và ba lá, tức năm nút. Công thức cho cận sáu nút vì có thể có tới hai lá giữa, trong khi ví dụ chỉ có một.

Đây là công thức em đã có thể giải thích khá đầy đủ sau khi ghép `lec12-s03-06` với `lec12-s03-08`.

#### G. Chi phí lấy bản ghi — `lec12-s03-08`

\[
t_S+b\,t_T,\qquad
\le m(t_S+t_T)
\]

Biểu thức thứ nhất áp dụng khi tệp xếp theo khóa. Biểu thức thứ hai cho chi phí tối đa khi phải đọc riêng từng kết quả.

Em hiểu \(m\) là số kết quả tìm được.

Nhưng \(b\) đếm gì, tại sao trường hợp đầu chỉ có một lần \(t_S\), và phải cộng các chi phí này vào kết quả tra cứu chỉ mục như thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

#### H. Chia nút và bảo toàn khoảng — `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-13`

Khi tách lá, hai số

\[
\left\lceil\frac n2\right\rceil,\qquad
\left\lceil\frac{n-1}{2}\right\rceil
\]

cho em biết số khóa ở lá trái và lá phải. Với bậc bốn, bốn khóa được chia thành hai và hai.

Khi tách nút trong, hai số

\[
\left\lceil\frac{n+1}{2}\right\rceil,\qquad
\left\lceil\frac n2\right\rceil
\]

cho biết số con của hai nút sau khi chia. Năm con được chia thành ba và hai.

Số thứ nhất cũng chỉ vị trí mốc được chuyển lên cha. Trong ví dụ Lamport, mốc thứ ba là Gold.

Hai khoảng

\[
[K_{j-1},K'),\qquad [K',K_j)
\]

cho em biết mốc mới chia khoảng cũ thành hai phần liên tiếp. Khóa bằng mốc mới thuộc phần bên phải.

Em dùng các công thức để kiểm tra sau khi tách, hai nút vẫn đủ độ đầy và các khóa vẫn được phân vào đúng khoảng.

Cách đối chiếu trực tiếp \(K'\) với Kim và Gold trong hai lần tách liên tiếp, cùng các con trỏ tương ứng trên cây — **không rút ra được từ trang chiếu** (`lec12-s03-12`, `lec12-s03-13`).

---

## 2. Đánh giá tổng thể sau chỉnh sửa

**Bản sửa lần này tiến bộ rõ rệt. Sinh viên đã có thể tự chạy hai ví dụ chèn, giải thích đường tìm Katz tới bản ghi thật và nối được phép đếm bốn kết quả, năm nút thực đọc với cận sáu nút.**

Ba cải thiện có giá trị nhất là:

1. **`lec12-s03-03`** — Đường tìm Katz đã đi qua đủ bốn bước, có ranh giới chỉ mục và dữ liệu. Số cộng thêm một trong công thức truy vấn điểm đã có ý nghĩa vật lý.
2. **`lec12-s03-06`, `lec12-s03-08`** — Các nhãn số khóa khớp theo từng lá đã giúp sinh viên giải thích được nguồn gốc các số trong ví dụ tính cận.
3. **`lec12-s03-10`, `lec12-s03-12`** — Điều kiện dừng sau khi chèn đã chính xác hơn. Hình tách nút trong cho phép sinh viên tự tìm ra Gold và hiểu vì sao phải chia năm con thành ba với hai.

Điểm yếu còn lại tập trung vào **khả năng chuyển từ ví dụ đã cho sang một tình huống mới**. Sinh viên có thể làm theo đường tô sẵn nhưng vẫn dễ lúng túng khi gặp khóa không tồn tại, khoảng không có kết quả ở lá đầu, một nút có số con khác ví dụ, hoặc khi phải tính chi phí lấy bản ghi thật.

Tôi đề nghị giữ nguyên 14 trang và thứ tự hiện tại. Trong thời lượng 32 phút của mạch, nên ưu tiên hoàn thiện những hình đang có và thay các câu ít thông tin bằng quy tắc thao tác.

## 3. Đối chiếu với các đề xuất của lần nhận xét trước

### 3.1. Những đề xuất đã được thực hiện tốt

#### `lec12-s03-01` — Quy tắc chọn mốc và sức chứa khối

Đã bổ sung hai nhãn quan trọng:

- “Mốc lớn nhất ≤ 58583”.
- “100 mục mỗi khối”.

Sinh viên có thể tự chọn 45565 và hiểu được vì sao số khối ở các tầng giảm từ 10.000 xuống 100 rồi xuống một.

**Đánh giá:** Tốt. Còn thiếu điều kiện tệp xếp theo khóa và định nghĩa chỉ mục dày.

#### `lec12-s03-02`, `lec12-s03-03` — Cấu tạo nút và đường tới bản ghi

Câu mô tả tính chất khoảng đã được sửa thành “Cây con \(P_j\) chứa khóa…”, tránh cách hiểu con trỏ trỏ thẳng tới một khóa.

Hình cây mẫu đã tiếp nhận phần lớn đề xuất trước:

- Đánh số ba mức.
- Bổ sung bước thứ tư tới khối dữ liệu 3.
- Phân cách vùng chỉ mục và dữ liệu.
- Vẽ con trỏ bản ghi và con trỏ sang lá kế.
- Ghi rõ mỗi nút chiếm một khối.

**Đánh giá:** Rất tốt. Đây là thay đổi có tác dụng đồng thời đối với định nghĩa cây, truy vấn điểm, truy vấn khoảng và mô hình chi phí.

#### `lec12-s03-05` — Hoàn thiện các trường hợp của chứng minh

Đã bổ sung trường hợp cây một mức và phép tính cho thấy ở bậc ba, bất đẳng thức cần dùng trở thành dấu bằng.

Đối chiếu Định lý 12.14 trong `ghi-chu.md`, các bước toán học chính đã đầy đủ.

**Đánh giá:** Đạt về logic chứng minh. Phần trực giác đếm vẫn cần cải thiện.

#### `lec12-s03-06`, `lec12-s03-08` — Liên kết số khóa khớp với số nút đọc

Đề xuất dùng cùng một dải ba lá đã được triển khai gần như đầy đủ.

- Khoảng `[El Said, Kim]` xuất hiện ngay trên hình thuật toán.
- Einstein được gạch nhẹ.
- Các lá có nhãn một, ba và không khóa khớp.
- Công thức đã ghi rõ “đọc nhiều nhất”.
- Câu trực quan đã bổ sung điều kiện mỗi lá giữa chỉ chứa khóa khớp.

Đây là mắt xích quan trọng để sinh viên hiểu phép chia trong công thức.

**Đánh giá:** Rất tốt đối với phần chi phí chỉ mục. Phần chi phí dữ liệu vẫn còn thiếu.

#### `lec12-s03-09`, `lec12-s03-10` — Điều kiện dừng khi nút vừa đủ đầy

Hai điều kiện dừng đã được sửa đúng:

- Lá có không quá \(n-1\) khóa.
- Cha có không quá \(n\) con.

Nhãn “mốc và con trỏ”, hai nhánh của gốc mới và vòng lặp khi cha tràn cũng đã được bổ sung.

Nhờ vậy, ví dụ Adams và thuật toán tổng quát đã nhất quán. Cha có đúng bốn con vẫn được phép dừng.

**Đánh giá:** Rất tốt. Nên giữ nguyên các điều kiện này.

#### `lec12-s03-11`, `lec12-s03-12` — Khả năng tự dự đoán khi chèn Lamport

Đã tiếp nhận đề xuất yêu cầu sinh viên ghi hai tên trước khi chọn đáp án, đánh số năm con trỏ ở trạng thái tràn và khoanh Gold tại vạch chia.

Việc tiếp tục giữ Gold trong lá `[Gold, Katz]` giúp phân biệt chuyển mốc ở nút trong với xóa khóa dữ liệu.

**Đánh giá:** Đây vẫn là cụm trang có thiết kế sư phạm tốt nhất của mạch. Có một lỗi mô tả hình cần sửa ngay ở `lec12-s03-11`.

#### `lec12-s03-13` — Giải thích cân bằng bằng sự thay đổi chiều cao

Bảng đã có các phép chia cụ thể với bậc bốn, cùng dòng “mọi lá +1 mức” khi tạo gốc mới.

Dòng số

\[
N=12\to13\to14,\qquad h_i=3
\]

đã giúp trả lời một phần câu hỏi đầu mạch bằng chính ví dụ xuyên suốt.

**Đánh giá:** Tốt. Nên giữ câu “mọi lá +1 mức” ngay cả khi phải rút chữ ở vị trí khác.

### 3.2. Những đề xuất mới được thực hiện một phần

- **`lec12-s03-01`, `lec12-s03-02`** — Đã đặt ra vấn đề khối đầy khi chèn, chưa minh họa hậu quả của khối tràn và lợi ích của việc tách nút.
- **`lec12-s03-02`, `lec12-s03-03`** — Đã thể hiện cấu tạo lá, còn thiếu cấu tạo nút trong với số mốc và số con trỏ tương ứng.
- **`lec12-s03-05`** — Đã hoàn thiện phép biến đổi và trường hợp đặc biệt, chưa có hình đếm số nút tối thiểu theo từng mức.
- **`lec12-s03-06`** — Đã bổ sung đầu vào truy vấn khoảng, chưa nêu đầy đủ kết quả tìm thất bại và điều kiện dừng tổng quát.
- **`lec12-s03-07`** — Đã sửa câu trực quan về quan hệ giữa chiều cao và số khóa, chưa nhắc nghĩa hai thời gian và chưa ghi nhãn cho 36,9 ms.
- **`lec12-s03-08`** — Đã phân biệt thứ tự tệp trong bảng, chưa minh họa các khối dữ liệu thật và chưa giải thích \(b\).
- **`lec12-s03-10`** — Đã thêm mốc và con trỏ trong sơ đồ, đầu vào vẫn thiếu điều kiện khóa mới và con trỏ bản ghi.
- **`lec12-s03-13`** — Đã đưa số khóa và chiều cao lên mặt trang, chưa kiểm tra lại đường tìm hoặc khoảng tìm trên cây sau khi chèn.

### 3.3. Những đề xuất chưa thực hiện nhưng có thể giữ quyết định hiện tại

#### `lec12-s03-03`–`lec12-s03-07` — Không thêm trang tìm Katz riêng

Phương án tích hợp đường tìm Katz vào cây mẫu hiện đã đủ tốt. Các số thứ tự từ một đến bốn tạo liên kết rõ với bảng chi phí.

#### `lec12-s03-04`–`lec12-s03-06` — Giữ chứng minh chiều cao trước thuật toán tìm

Cây mẫu đã cho sinh viên nhìn thấy một đường tìm thật trước khi học định lý. Vì vậy, thứ tự hiện tại hợp lý nếu trang chứng minh bổ sung được trực giác đếm.

#### `lec12-s03-13` — Không đưa toàn bộ bảng biến đổi số khóa, số lá và chiều cao

Dòng số rút gọn hiện tại đã truyền đạt được ý chính. Nếu còn diện tích, tôi ưu tiên dùng để kiểm tra một đường tìm sau khi chèn.

---

## 4. Những chỗ cần sửa trước khi dựng trang chiếu

### Ưu tiên 1 — Sửa mâu thuẫn số con trỏ và hoàn thiện quy tắc thao tác

#### `lec12-s03-11` — Lỗi số con trỏ trước khi chèn Lamport

Mô tả hiện tại ghi:

> năm con trỏ của cha [Califieri | Einstein | Gold] đánh số 1–4

Đây là lỗi cần sửa ngay. Nút trước khi chèn Lamport có ba mốc và **bốn con trỏ**. Sau khi nhận Kim cùng con trỏ lá mới, nút này mới có bốn mốc và năm con trỏ.

`storyboard-chung.md` đã ghi đúng trạng thái trước khi chèn là bốn con.

**Đề xuất sửa mô tả hình tại `lec12-s03-11`:**

> Cha `[Califieri | Einstein | Gold]` có bốn con trỏ đánh số 1–4. Lá thứ tư `[Gold, Katz, Kim]` nhận Lamport. Ghi `4/4 con` ở cha.

Đến `lec12-s03-12`, số năm mới xuất hiện.

Hai trạng thái cần được phân biệt thật rõ vì toàn bộ lý do phải tách nút trong nằm ở sự thay đổi từ bốn con sang năm con.

#### `lec12-s03-06` — Thuật toán tìm vẫn thiếu trường hợp không thành công

Đây là thiếu hụt đáng kể nhất về khả năng tự chạy thuật toán.

Câu so sánh với tìm nhị phân hiện chiếm 14 từ. Sinh viên đã có thể nhìn thấy đặc điểm phân nhiều nhánh trên cây mẫu. Nên dành phần diện tích ấy cho quy tắc thực hiện.

**Mặt trang đề xuất**

> **Tìm điểm.** Chọn nhánh chứa \(v\). Đến lá, trả con trỏ hoặc báo không có.
> **Tìm khoảng.** Từ cận dưới, quét đến khi vượt cận trên hoặc hết lá.

Giữ bất đẳng thức chọn con và quy ước hai đầu vô cực ở dạng hiển thị. Có thể đưa một phần quy tắc tìm khoảng vào nhãn hình để đáp ứng giới hạn chữ.

**Hình đề xuất**

Giữ cây và ba lá hiện tại, làm rõ các thao tác sau bằng nhãn ngắn.

- Đường đi xuống mang nhãn “Tìm El Said”.
- Einstein được gạch nhẹ vì chưa tới cận dưới.
- El Said, Gold, Katz, Kim được khoanh.
- Hai mũi tên ngang thể hiện việc đọc lá kế.
- Mozart mang nhãn “Vượt Kim, dừng”.

Nên thống nhất mô tả này giữa hai storyboard. `storyboard-chung.md` đã ghi “vượt cận, dừng”, trong khi `storyboard-mach.md` chỉ ghi “0 khớp, dừng”.

**Điểm cần đặc biệt chú ý:** Không để sinh viên hiểu rằng gặp lá có không khóa khớp thì dừng.

Có thể kiểm tra ngay trên cây hiện tại bằng cách đổi khoảng thành `[Ford, Kim]`.

- Lá `[Einstein, El Said]` có không khóa khớp.
- Lá `[Gold, Katz, Kim]` có ba khóa khớp.
- Lá `[Mozart, Singh]` có không khóa khớp và gặp Mozart vượt cận.

Lá đầu và lá cuối đều không cho kết quả, nhưng chỉ ở lá cuối mới được dừng.

Đây là một ví dụ kiểm tra rất tốt vì chỉ cần đổi cận dưới, không phải vẽ thêm cây.

### Ưu tiên 2 — Hoàn thiện cấu tạo nút để sinh viên tự chọn nhánh

#### `lec12-s03-02`, `lec12-s03-03` — Làm rõ quan hệ giữa con trỏ và mốc

Hiện nay sinh viên nhìn thấy \(P_j,K_j\) ở trang định nghĩa và \(K_p\) ở trang thuật toán nhưng chưa có chỗ nào trên mặt trang giải thích đầy đủ \(p\).

Đối chiếu Định nghĩa 12.13, phần còn thiếu là một nút trong có \(p\) con trỏ và \(p-1\) khóa phân cách được xếp tăng dần.

**Đề xuất hình tại `lec12-s03-03`**

Phóng riêng nút `[Einstein | Gold]` ngay trên đường Katz. Vẽ xen kẽ từ trái sang phải:

- Con trỏ \(P_1\).
- Mốc \(K_1=\text{Einstein}\).
- Con trỏ \(P_2\).
- Mốc \(K_2=\text{Gold}\).
- Con trỏ \(P_3\).

Dưới ba nhánh lần lượt ghi:

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold đến trước Mozart.

Mốc Mozart ở nhánh cuối xuất phát từ giới hạn đã chọn tại gốc.

Tô đậm hai đường đi khác nhau trên cùng cấu trúc, có thể cho xuất hiện lần lượt:

- El Said đi theo \(P_2\).
- Katz đi theo \(P_3\).

Một nhãn ngắn “3 con, 2 mốc” đủ để tổng quát hóa thành \(p\) con, \(p-1\) mốc.

Hình này còn tạo cơ hội kiểm tra quy tắc dấu bằng. Khi tìm chính Gold, sinh viên phải chọn nhánh thứ ba.

Nếu diện tích hạn chế, nên bỏ các nhãn đếm số khóa bị lặp ở nhiều lá để dành chỗ cho phần phóng này.

#### `lec12-s03-02` — Làm rõ quy ước chiều cao

Dòng “Mọi lá cùng độ sâu \(h_i\)” có thể gây lẫn với quy ước độ sâu của gốc bằng không mà sinh viên từng gặp trong môn cấu trúc dữ liệu.

Nên thay bằng:

> Mọi lá cùng mức. \(h_i\) đếm số nút từ gốc tới lá.

Hình đánh số mức 1, 2, 3 tại `lec12-s03-03` sẽ củng cố quy ước này.

### Ưu tiên 3 — Hoàn thiện động cơ từ chỉ mục nhiều mức tới B+-Tree

#### `lec12-s03-01` — Làm rõ điều kiện áp dụng của chỉ mục thưa

Hình hiện tại đã cho biết phải chọn mốc lớn nhất không vượt quá khóa cần tìm. Tuy nhiên, sinh viên cần thấy vì sao thao tác đó đúng.

**Hình đề xuất**

Trong khung phóng bốn khối:

- Ghi “Tệp xếp theo mã”.
- Giữ bốn mốc hiện có.
- Tô dải từ 45565 đến trước 76766.
- Đặt 58583 trong dải này.
- Vẽ khối 3 chứa `[45565, 58583, 76543]`.

Chỉ cần nhìn hình, sinh viên có thể giải thích vì sao không cần quay lại khối 2 và chưa cần sang khối 4.

Đồng thời, thay nhãn “chỉ mục dày” bằng “Chỉ mục dày, mỗi mã một mục” trong ví dụ các mã phân biệt.

Như vậy, chuỗi số khối

\[
1\,000\,000\to10\,000\to100\to1
\]

có thể được giải thích trọn vẹn từ sức chứa 100 mục mỗi khối.

Đổi hai nhãn so sánh thành “Nhị phân tối đa 14” và “Ba mức đọc 3”. Đặt cả hai bên trong vùng chỉ mục để tránh cộng nhầm khối dữ liệu.

#### `lec12-s03-01`–`lec12-s03-03` — Cho thấy hậu quả của khối đầy

Câu hỏi hiện tại là:

> Khối chỉ mục đầy khi chèn; cấu trúc nào vẫn chỉ ra khối cần đọc?

Câu hỏi đã tiến bộ so với bản trước, nhưng trọng tâm “vẫn chỉ ra khối” chưa diễn đạt rõ vấn đề về chi phí. Một chỉ mục có khối tràn vẫn có thể chỉ ra nơi cần tìm, chỉ là có thể phải đọc thêm nhiều khối.

**Đề xuất thay câu hỏi tại `lec12-s03-01`:**

> Khối chỉ mục đã đầy. Chèn thêm khóa thế nào để đường tìm vẫn ngắn?

**Đề xuất hình nhỏ tại `lec12-s03-03`:**

Trên lá đầu `[Brandt, Califieri, Crick]`, vẽ ba ô đã kín, ghi `3/3`. Đặt Adams bên ngoài bằng nét đứt.

Khi đến `lec12-s03-09`, dùng lại đúng bố cục này rồi cho xuất hiện hai lá sau khi tách.

Sinh viên sẽ nhận ra rằng các giới hạn độ đầy học ở `lec12-s03-02` chính là điều kiện để giải quyết tình huống đã thấy từ đầu.

---

## 5. Hoàn thiện liên kết giữa ví dụ, công thức và chi phí vật lý

### `lec12-s03-07` — Giải thích số cộng thêm một và phép so sánh trên `takes`

Đường Katz đã được sửa rất tốt. Bảng chi phí hiện cũng khớp với bốn bước của hình.

Hai đề xuất cũ vẫn chưa được thực hiện.

**Thứ nhất, nhắc lại ý nghĩa của \(t_S,t_T\).**

`storyboard-chung.md` dự kiến nhắc hai ký hiệu tại cột “Bước” của `lec12-s03-07`, nhưng bảng hiện tại chưa có nội dung ấy.

Nên đặt một dòng chú giải ngay trên bảng:

\[
\underbrace{4}_{\text{định vị}}
+
\underbrace{0{,}1}_{\text{truyền một khối}}
=4{,}1\text{ ms}.
\]

Đây là kiến thức đã học ở mạch 2. Chỉ cần nhắc lại bằng nhãn ngắn để sinh viên nối được mô hình I/O với cây.

**Thứ hai, định danh phương pháp được dùng để so sánh.**

Thay dòng số hiện tại bằng:

\[
\underbrace{20{,}5\text{ ms}}_{\text{B+-Tree, 5 khối}}
<
\underbrace{36{,}9\text{ ms}}_{\text{nhị phân, tối đa 9 khối}}.
\]

Câu “Chi phí tăng theo chiều cao, tức theo \(\log N\)” đã chính xác hơn bản trước. Tuy nhiên, một câu gần với thao tác hơn sẽ dễ nhớ hơn:

> Mỗi mức đọc một khối, lấy bản ghi thêm một khối.

Quan hệ với logarit đã được giải thích ở `lec12-s03-04`.

Có thể kiểm tra ngay bằng truy vấn tìm Kelly. Kelly tới cùng lá với Katz nhưng không có trong lá. Theo mô hình đang dùng, thao tác này đọc ba nút, tốn 12,3 ms và dừng. Sinh viên sẽ hiểu số cộng thêm một chỉ xuất hiện khi cần lấy bản ghi khớp.

### `lec12-s03-08` — Phần đếm nút đã tốt, cần làm rõ hơn bằng cách đặt các số đúng vai trò

Bản hiện tại có dòng:

\[
m=1+3+0=4,\qquad
2+3=5\le3+\lfloor4/2\rfloor+1=6.
\]

Phép tính đúng, nhưng số ba xuất hiện với ba ý nghĩa khác nhau:

- Ba khóa khớp ở lá giữa.
- Ba lá được đọc.
- Ba mức của cây.

Sinh viên mới học rất dễ nhầm chúng.

**Đề xuất trình bày thành hai dòng đối chiếu**

\[
\text{Thực đọc:}\quad
\underbrace{3}_{\text{đến lá đầu}}
+\underbrace{1}_{\text{lá giữa}}
+\underbrace{1}_{\text{lá cuối}}
=5
\]

\[
\text{Cận trên:}\quad
\underbrace{3}_{\text{đến lá đầu}}
+\underbrace{\lfloor4/2\rfloor}_{\text{tối đa 2 lá giữa}}
+\underbrace{1}_{\text{lá cuối}}
=6.
\]

Phép đếm \(m=1+3+0=4\) và hai nút trong cộng ba lá có thể chuyển hoàn toàn sang hình `lec12-s03-06`.

Lợi ích của hai dòng trên là sinh viên thấy chính xác thành phần nào khiến cận lớn hơn thực tế. Hai dòng chỉ khác ở số lá giữa.

Có thể kiểm tra hiểu biết bằng một câu hỏi ngắn:

> Nếu có ba lá giữa, ít nhất phải tìm được bao nhiêu khóa?

Đáp án là sáu khóa. Truy vấn hiện chỉ có bốn kết quả nên không thể có ba lá giữa. Đây là cách giải thích trực quan phép chia và làm tròn xuống.

### `lec12-s03-08` — Chi phí lấy bản ghi vẫn là khoảng trống lớn nhất

Bảng hiện tại cho biết tệp có thể xếp theo khóa hoặc theo thứ tự khác. Sinh viên chưa được nhìn thấy ảnh hưởng của hai cách xếp lên số lần đọc khối.

Phần này đã được đề xuất ở lần nhận xét trước và vẫn rất đáng thực hiện.

**Hình đề xuất gồm hai dải khối dữ liệu nhỏ, cùng lấy bốn tên El Said, Gold, Katz, Kim.**

#### Dải trên — Giả sử tệp được xếp lại theo tên

Mỗi khối có ba bản ghi.

- Khối 2 chứa Einstein, **El Said, Gold**.
- Khối 3 chứa **Katz, Kim**, Mozart.

Khoanh bốn tên cần lấy và vẽ một mũi tên liên tục qua hai khối. Ghi “1 lần định vị, 2 khối”.

Chi phí lấy bản ghi:

\[
4+2\cdot0{,}1=4{,}2\text{ ms}.
\]

#### Dải dưới — Tệp thực tế xếp theo mã giảng viên

Dùng đúng dữ liệu trong `storyboard-chung.md`.

- Khối 2 chứa Einstein, **El Said, Gold**.
- Khối 3 chứa **Katz**, Califieri, Singh.
- Khối 4 chứa Crick, Brandt, **Kim**.

Vẽ bốn con trỏ từ bốn khóa ở lá xuống đúng vị trí bản ghi.

Nếu mỗi bản ghi được lấy qua một lần đọc riêng và không giữ lại khối vừa đọc, chi phí tối đa là:

\[
4(4+0{,}1)=16{,}4\text{ ms}.
\]

Điểm sư phạm quan trọng là bốn bản ghi thật nằm trên **ba khối dữ liệu khác nhau**. Không nên để sinh viên hiểu rằng bốn kết quả mặc nhiên tương ứng với bốn khối khác nhau.

Cần có ba chú thích:

- \(m\) đếm số bản ghi khớp.
- \(b\) đếm số khối dữ liệu liền nhau cần truyền.
- Chi phí lấy bản ghi được cộng thêm sau chi phí tra chỉ mục.

**Về bố cục `lec12-s03-08`:** Trang hiện đã có 57 từ theo cách đếm của storyboard. Nên thay cột mô tả thứ tự tệp bằng hai dải khối nhỏ, đồng thời chuyển phép đếm thực tế sang `lec12-s03-06`. Tránh bổ sung toàn bộ hình mới vào bố cục hiện tại.

---

## 6. Cân bằng trực giác và chứng minh

### `lec12-s03-04`, `lec12-s03-05` — Cho sinh viên tự đếm trước khi lấy logarit

Các bước chứng minh trong bản sửa đã đúng. Tuy nhiên, trang `lec12-s03-05` hiện có bốn bước, hai trường hợp đặc biệt và nhiều biểu thức làm tròn. Đây vẫn là trang có nguy cơ khiến sinh viên chép công thức mà chưa hiểu ý tưởng nhất.

Tôi đề nghị giữ đề xuất quan trọng từ lần trước.

**Mở đầu bằng câu hỏi:**

> Cây bậc bốn muốn cao bốn mức thì cần ít nhất bao nhiêu khóa?

**Hình đề xuất**

Vẽ bốn hàng chấm hoặc ô nhỏ theo số nút tối thiểu:

- Mức 1 có một gốc.
- Mức 2 có hai nút.
- Mức 3 có bốn nút.
- Mức 4 có tám lá.
- Mỗi lá chứa ít nhất hai khóa.

Ghi ngay dưới hình:

\[
8\text{ lá}\times2\text{ khóa}=16\text{ khóa tối thiểu}.
\]

Cây giảng viên chỉ có 12 khóa, nên không thể cao tới bốn mức.

Ví dụ này giải đáp đồng thời hai thắc mắc:

1. Vì sao chiều cao lớn đòi hỏi rất nhiều khóa?
2. Vì sao định lý cho cận bốn nhưng cây thật chỉ cao ba?

Sinh viên sẽ thấy phép đếm trực tiếp cho trường hợp cụ thể có thể cho cận chặt hơn công thức logarit tổng quát.

Nên đặt hình đếm ở `lec12-s03-04`, cạnh ví dụ 12 khóa, để giảm tải cho `lec12-s03-05`.

### `lec12-s03-05` — Biến phản ví dụ bậc ba thành một cây có thể kiểm tra

Bản sửa đã bổ sung phép tính

\[
2\left\lceil\frac22\right\rceil=2=\delta.
\]

Điều này giải thích vì sao một bước chứng minh bị hỏng. Sinh viên vẫn cần thấy rằng kết luận của định lý thực sự sai khi bỏ giả thiết bậc từ bốn trở lên.

**Hình đề xuất**

Vẽ một cây rất nhỏ:

- Một gốc có hai con.
- Hai nút trong, mỗi nút có hai con.
- Bốn lá, mỗi lá chứa đúng một khóa, lần lượt là 1, 2, 3, 4.
- Ba mức được đánh số ở lề.

Ghi bên cạnh:

\[
N=4,\qquad h_i=3,\qquad
\lceil\log_2 4\rceil=2.
\]

Sinh viên có thể tự kiểm tra cây hợp lệ theo bảng `lec12-s03-02` nhưng vi phạm cận chiều cao.

Ngoài ra, nên thống nhất mô tả bố cục. `lec12-s03-05` và bảng kết quả chính trong `storyboard-chung.md` vẫn có chỗ ghi một khối hiển thị, trong khi quyết định mới đã sử dụng hai khối.

---

## 7. Từ ví dụ chèn đến thuật toán tổng quát và tính đúng

### `lec12-s03-10` — Hoàn thiện đầu vào, con trỏ và vòng lặp

Đối chiếu Thuật toán 12.20, nên thay hai dòng đầu vào và đầu ra bằng:

> **Đầu vào.** Cây, khóa mới \(v\), con trỏ bản ghi.
> **Đầu ra.** Cây chứa các khóa cũ và \(v\).

Từ “mới” rất quan trọng vì mạch đang giả thiết các khóa đôi một khác nhau.

Trong sơ đồ sáu ô hiện có, nên điều chỉnh ba chi tiết.

**Ô tách lá**

Vẽ ba đoạn liên kết ngang gồm lá cũ, lá mới và lá kế cũ, với hai mũi tên đúng thứ tự. Điều này giúp sinh viên tự thực hiện thao tác nối lá trong một ví dụ khác.

**Ô đưa lên cha**

Vẽ con trỏ cũ, mốc mới và con trỏ mới đặt liền nhau. Nhấn mạnh con trỏ mới đứng ngay bên phải mốc mới.

**Ô tạo gốc mới**

Vẽ một mốc phân cách \(K'\) và hai con là hai nút vừa tách. Đường tới ô này phải dùng được cả khi gốc ban đầu là lá và khi gốc là nút trong.

Có thể yêu cầu sinh viên dùng ngón tay lần theo sơ đồ hai lần:

- Adams đi qua nhánh dừng khi cha có bốn con.
- Lamport đi qua nhánh cha tràn, tách nút trong rồi quay lại bước đưa lên cha.

Như vậy, cùng một sơ đồ giải thích được hai ví dụ có mức độ phức tạp khác nhau.

### `lec12-s03-12` — Giữ ba khung, nhấn mạnh hai loại mốc

Nên giữ gần như nguyên trạng thiết kế hiện tại.

Một cải thiện nhỏ là dùng hai kiểu mũi tên nhất quán với `lec12-s03-09`:

- Mũi tên nét đứt từ Kim ở lá lên cha, biểu thị **chép**.
- Mũi tên nét liền từ Gold ở nút trong lên gốc, biểu thị **chuyển**.

Ở khung cuối, vẫn khoanh Kim trong lá và Gold trong lá. Qua đó sinh viên thấy dữ liệu ở mức lá được bảo toàn sau cả hai lần đưa mốc lên.

Nếu chỉ được chọn một hình để kiểm tra chất lượng trước khi dựng toàn bộ mạch, tôi sẽ chọn hình này. Hình phải cho phép sinh viên che khung cuối, tự chia năm con và chọn được Gold.

### `lec12-s03-13` — Dùng cây sau khi chèn để chứng minh vẫn tìm đúng

Bảng tính đúng hiện tại đã có ba nội dung quan trọng gồm độ đầy, khoảng và cân bằng. Nhưng hàng khoảng vẫn khá trừu tượng so với hai hàng đã có số cụ thể.

**Đề xuất thay phần minh họa hàng khoảng bằng tình huống vừa xảy ra ở `lec12-s03-12`.**

Sau khi chèn Lamport, gốc `[Gold | Mozart]` chia ba vùng:

- Trước Gold.
- Từ Gold đến trước Mozart.
- Từ Mozart trở đi.

Cho Katz nằm trong vùng giữa, vẽ đường tìm đi qua nút `[Kim]` rồi tới lá `[Gold, Katz]`.

Sinh viên có thể so sánh hai đường đi.

**Trước khi chèn**

Gốc `[Mozart]` → nút `[Einstein | Gold]` → lá `[Gold, Katz, Kim]`.

**Sau khi chèn**

Gốc `[Gold | Mozart]` → nút `[Kim]` → lá `[Gold, Katz]`.

Đường đi đã thay đổi nhưng Katz vẫn được tìm thấy sau ba lần đọc nút.

Đây là cách trực quan để giải thích tại sao việc cập nhật đúng mốc và con trỏ lại quan trọng.

### `lec12-s03-13` — Giải thích đầy đủ cơ chế bảo toàn cân bằng

Dòng “mọi lá +1 mức” là cải thiện đúng. Nên bổ sung nửa đầu của lập luận:

> Hai nút sau tách cùng mức. Chỉ gốc mới làm mọi đường dài thêm một nút.

Câu này giải thích cả hai trường hợp:

- Khi tách ở giữa cây, chiều cao không đổi.
- Khi phải tạo gốc mới, tất cả các đường cùng dài thêm một mức.

Không nên rút câu này về một từ “cân bằng” nếu cần giảm số chữ. Có thể rút phần kết luận chung hoặc chuyển một số số liệu vào hình.

### `lec12-s03-12`, `lec12-s03-13` — Phép kiểm tra khép lại toàn bộ mạch

Đề xuất tìm lại khoảng El Said đến Kim sau khi chèn Lamport ở lần nhận xét trước vẫn chưa được triển khai. Tôi đánh giá đây là hoạt động có giá trị rất cao, vì nó kết nối được cả tìm kiếm, chèn và tính đúng.

Có thể thực hiện trên chính hình cuối của `lec12-s03-12`.

**Trước khi chèn**

- `[Einstein, El Said]` cho một kết quả.
- `[Gold, Katz, Kim]` cho ba kết quả.
- `[Mozart, Singh]` cho không kết quả, dừng tại Mozart.

**Sau khi chèn Adams và Lamport**

- `[Einstein, El Said]` cho một kết quả.
- `[Gold, Katz]` cho hai kết quả.
- `[Kim, Lamport]` cho một kết quả, dừng tại Lamport.

Cả hai lần đều trả đúng bốn tên và đọc năm nút chỉ mục.

Đặc biệt, sau khi chèn, truy vấn đi ngang qua hai lá thuộc hai nút cha khác nhau. Chi tiết này cho sinh viên thấy giá trị thật sự của con trỏ lá kế tiếp.

Có thể kết thúc `lec12-s03-13` bằng câu:

> Thêm hai khóa, tách ba nút, đường tìm vẫn dài ba mức và bốn kết quả cũ vẫn còn nguyên.

Câu này trả lời trực tiếp lời hứa ở `lec12-s03-00` và câu hỏi ở `lec12-s03-01`.

---

## 8. Đề xuất tổ chức vòng chỉnh sửa tiếp theo

Giữ nguyên 14 trang, không cần thay đổi vị trí định lý, thuật toán hay câu hỏi dự đoán.

### Những thay đổi cần hoàn thành trước khi dựng hình

1. **`lec12-s03-11`** — Sửa lỗi năm con trỏ thành bốn con trỏ.
2. **`lec12-s03-06`** — Bổ sung tìm thất bại, cận dưới không tồn tại và điều kiện dừng đúng của truy vấn khoảng.
3. **`lec12-s03-02`, `lec12-s03-03`** — Giải thích trực quan \(p\) con trỏ và \(p-1\) mốc.
4. **`lec12-s03-08`** — Định nghĩa \(b\), thể hiện hai cách bố trí bản ghi và phân biệt chi phí chỉ mục với chi phí dữ liệu.
5. **`lec12-s03-10`** — Hoàn thiện đầu vào, vị trí con trỏ mới và cập nhật chuỗi lá.

### Những thay đổi có giá trị sư phạm cao

6. **`lec12-s03-01`, `lec12-s03-03`** — Cho thấy tình huống khối đầy và đặt câu hỏi giữ đường tìm ngắn.
7. **`lec12-s03-04`, `lec12-s03-05`** — Thêm phép đếm cây bốn mức cần ít nhất 16 khóa và cây phản ví dụ bậc ba.
8. **`lec12-s03-07`** — Nhắc lại hai thời gian I/O và định danh con số 36,9 ms.
9. **`lec12-s03-13`** — Tìm lại Katz hoặc khoảng El Said đến Kim trên cây vừa chèn.

### Liên kết với mạch tiếp theo

Ở cuối `lec12-s03-13`, có thể dùng câu hỏi chuyển mạch:

> Trên `takes`, tìm một bản ghi vẫn cần năm lần đọc. Có cách nào đi thẳng tới một khối không?

Câu hỏi này nối với `lec12-s04-00` về chỉ mục băm và gợi lại bài toán chi phí I/O xuyên suốt bài giảng.

### Các phép thử trước khi duyệt storyboard

Tôi đề nghị dùng sáu câu hỏi sau để kiểm tra khả năng sinh viên tự kể lại sau vòng sửa tiếp theo.

- **`lec12-s03-01`** — Che đường tìm 58583, sinh viên có tự chọn được khối chứa mã 76543 và giải thích điều kiện tệp phải xếp theo mã không?
- **`lec12-s03-03`** — Khi tìm đúng Gold, sinh viên có chọn được nhánh thứ ba và giải thích dấu bằng thuộc nhánh nào không?
- **`lec12-s03-05`** — Sinh viên có tự đếm được vì sao cây bậc bốn cao bốn mức cần ít nhất 16 khóa không?
- **`lec12-s03-06`** — Với khoảng `[Ford, Kim]`, sinh viên có tiếp tục sang lá kế dù lá đầu không có kết quả không?
- **`lec12-s03-08`** — Sinh viên có phân biệt được bốn kết quả, năm nút chỉ mục thực đọc, cận sáu nút và ba khối dữ liệu chứa kết quả trong tệp thực không?
- **`lec12-s03-12`, `lec12-s03-13`** — Sau khi tự chèn Lamport, sinh viên có tìm lại đúng Katz và bốn tên trong khoảng cũ không?

Nếu sinh viên thực hiện được các phép thử này chỉ bằng nội dung mặt trang và hình, mạch sẽ đạt mức rất tốt cả về trực giác thuật toán lẫn liên kết giữa ví dụ và toán học.

## 9. Chấm điểm

Bản sửa hiện tại đã tiến bộ đáng kể so với lần nhận xét trước, đặc biệt ở mạch dẫn dắt, đường tìm Katz và trực quan hóa thao tác tách nút. Ba tiêu chí có điều kiện vẫn chưa đạt mức 9 do những khoảng trống đã xác định trong phần **Kể lại như sinh viên**.

Điểm dưới đây dành cho storyboard hiện tại, trước khi áp dụng các đề xuất mới. Phần trực quan hóa được đánh giá theo mô tả hình dự kiến, chưa bao gồm chất lượng hiển thị thực tế của SVG và bố cục khi trình chiếu.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

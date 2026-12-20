# Nhận xét của Codex: storyboard mạch 3 "— Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Chỉ mục có thứ tự và B+-Tree", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 12 — Mạch 3: Chỉ mục có thứ tự và B+-Tree

## 1. Kể lại như sinh viên

*Ở phần này, em chỉ sử dụng nội dung “Mặt trang” và mô tả hình dự kiến, kể cả mô tả hình trong storyboard chung. Các tệp SVG thực tế chưa có trong bộ tài liệu được cung cấp, nên em chỉ dựa vào những gì hình dự kiến sẽ thể hiện.*

### 1.1. Ý đồ của phần này

Em cần tìm một tên hoặc một khoảng tên trong tệp lớn mà chỉ phải đọc ít khối trên đĩa, kể cả khi có thêm dữ liệu. Phần này đi từ việc dùng nhiều tầng chỉ mục để giảm số lần đọc, đến B+-Tree có các lá cùng độ sâu, rồi giải thích cách tìm kiếm, tính chi phí và tách nút khi chèn.

**Vì sao đã có chỉ mục nhiều mức mà vẫn cần chuyển sang B+-Tree?** Không rút ra được từ trang chiếu (`lec12-s03-01`, `lec12-s03-02`).

### 1.2. Các phương pháp và thuật toán

#### A. Chỉ mục thưa và chỉ mục nhiều mức — `lec12-s03-01`

**Ý tưởng.** Lưu thông tin về đầu mỗi khối để biết cần đọc khối nào, rồi lập thêm chỉ mục cho chính các khối chỉ mục.

Em hình dung cách làm như sau:

1. Mỗi khối ở tầng dưới được đại diện bằng khóa đầu tiên và số hiệu khối.
2. Gom các mục đại diện thành những khối nhỏ hơn ở tầng trên.
3. Tiếp tục làm như vậy cho đến khi tầng trên cùng chỉ còn một khối.
4. Khi tìm, bắt đầu từ trên cùng và đi theo đường được đánh dấu xuống dưới, mỗi tầng đọc một khối.

Với một triệu bản ghi, hình cho thấy ba tầng chỉ mục lần lượt có 1, 100 và 10.000 khối. Em chỉ cần đọc ba khối trên đường đi, trong khi tìm nhị phân cần 14 lần đọc.

Khác với tìm nhị phân, cách này có sẵn một bảng hướng dẫn để chọn khối tiếp theo.

**Em chưa tự giải thích được:**

- Với một khóa cụ thể, phải chọn mục đại diện nào trong khối đang đọc.
- Tại sao tầng dưới cùng có 10.000 khối và tại sao tìm nhị phân cần 14 lần đọc.
- Ba lần đọc đã bao gồm việc lấy bản ghi hay chưa.
- Chỉ mục dày khác chỉ mục thưa ở đâu.

Những điều này **không rút ra được từ trang chiếu** (`lec12-s03-01`).

#### B. Tổ chức dữ liệu bằng B+-Tree — `lec12-s03-02` đến `lec12-s03-05`

**Ý tưởng.** Dùng một cây có nhiều nhánh tại mỗi nút, giữ mọi lá ở cùng một mức và không để các nút quá thưa.

Em hiểu cây được tổ chức như sau:

1. Bắt đầu từ gốc.
2. Mỗi nút bên trong chia các khóa thành nhiều khoảng và có các con trỏ dẫn xuống dưới.
3. Các khóa cần tìm nằm ở những lá dưới cùng.
4. Mọi đường từ gốc đến lá đều dài bằng nhau.
5. Mỗi nút phải chứa đủ số khóa hoặc số con tối thiểu, vì vậy cây không thể tùy ý cao lên khi số khóa còn ít.

Trong ví dụ 12 giảng viên, cây có một gốc, hai nút trong và năm lá. Đọc từ gốc đến một lá phải qua ba nút.

So với chỉ mục nhiều mức, em thấy B+-Tree có thêm quy định về sức chứa và cân bằng. Tuy nhiên, lý do những quy định này giúp cây thích nghi với việc thêm dữ liệu chỉ bắt đầu rõ khi đến ví dụ chèn Adams.

**Em chưa tự giải thích được:**

- Vì sao nút trong có thể có bốn con nhưng lá chỉ chứa tối đa ba khóa.
- Khóa ở nút trong có phải là dữ liệu cần trả về hay chỉ dùng để chỉ đường.
- Một lá liên hệ với bản ghi thật trên đĩa và với lá kế tiếp như thế nào.
- Cây chỉ có một lá thì áp dụng điều kiện của gốc hay của lá.

Những điều này **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).

#### C. Tìm một khóa — `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Mỗi lần đọc một nút, chọn duy nhất một nhánh có thể chứa khóa cần tìm.

Em sẽ làm như sau:

1. Bắt đầu tại gốc, so sánh tên cần tìm với các tên làm mốc.
2. Chọn nhánh có khoảng chứa tên đó. Nếu tên bằng một mốc ngăn cách thì đi về phía bên phải mốc.
3. Lặp lại cho đến khi gặp lá.
4. Tìm tên trong lá rồi đọc khối chứa bản ghi tương ứng.

Cách này đúng vì nếu tên tồn tại thì sau mỗi lần chọn nhánh, tên vẫn nằm trong phần cây em đang đi xuống.

Khác với tìm nhị phân, một lần đọc có thể giúp em chọn giữa nhiều nhánh thay vì chỉ hai phía.

**Em chưa tự thực hiện trọn vẹn được** đường tìm Katz, quy tắc chọn hai nhánh ngoài cùng và trường hợp tìm một tên không tồn tại. Những điều này **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-06`, `lec12-s03-07`).

#### D. Tìm một khoảng khóa — `lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Đi xuống cây một lần để tìm điểm bắt đầu, sau đó đi ngang qua các lá theo thứ tự.

Từ hình và dòng thay số, em kể lại được:

1. Muốn tìm các tên từ El Said đến Kim, trước tiên tìm lá chứa điểm bắt đầu.
2. Đến lá có Einstein và El Said, bỏ qua Einstein.
3. Lấy El Said rồi đi sang lá kế tiếp, lấy Gold, Katz và Kim.
4. Sang lá tiếp theo, gặp Mozart đã vượt quá Kim nên dừng.

Em thu được bốn tên. Do các tên đã có thứ tự, sau Mozart sẽ không còn tên phù hợp.

Khác với truy vấn điểm, em tiếp tục đi ngang sau khi xuống đến lá. Em không phải quay lại gốc để tìm từng tên.

**Nếu cận dưới không xuất hiện trong cây, hoặc quét đến lá cuối mà chưa vượt cận trên thì xử lý thế nào?** Không rút ra được từ trang chiếu (`lec12-s03-06`).

#### E. Lấy bản ghi qua chỉ mục phân cụm và không phân cụm — `lec12-s03-08`

**Ý tưởng.** Chi phí lấy các bản ghi tìm được còn phụ thuộc vào cách tệp dữ liệu được sắp xếp.

Em hiểu chỉ mục phân cụm đi cùng tệp xếp theo khóa tìm kiếm. Công thức cho thấy khi đó chỉ cần định vị một lần, còn chỉ mục không phân cụm có thể phải trả chi phí đọc riêng cho từng kết quả.

Tuy nhiên, em chưa hình dung được bốn tên vừa tìm thấy nằm ở những khối dữ liệu nào, vì sao một cách đọc được liên tiếp và cách kia phải đọc rải rác.

Cách thực hiện cụ thể và nguyên nhân tạo ra chênh lệch chi phí **không rút ra được từ trang chiếu** (`lec12-s03-08`).

#### F. Chèn khóa và tách nút — `lec12-s03-09` đến `lec12-s03-13`

**Ý tưởng.** Chèn khóa vào đúng lá, nếu nút vượt sức chứa thì chia đôi và báo cho nút cha biết về phần mới.

**Chèn Adams**

1. Tìm đến lá đầu tiên chứa Brandt, Califieri và Crick.
2. Thêm Adams theo thứ tự chữ cái. Lá có bốn tên nên bị tràn.
3. Chia thành hai lá `[Adams, Brandt]` và `[Califieri, Crick]`.
4. Chép Califieri lên cha để làm mốc cho lá mới.
5. Cha có bốn con, vẫn hợp lệ nên dừng.

**Chèn Lamport sau Adams**

1. Tìm đến lá `[Gold, Katz, Kim]`.
2. Thêm Lamport, lá lại bị tràn.
3. Chia thành `[Gold, Katz]` và `[Kim, Lamport]`, chép Kim lên cha.
4. Cha có năm con nên cũng phải tách, một bên giữ ba con, bên kia giữ hai con.
5. Chuyển Gold lên gốc. Gốc trở thành `[Gold | Mozart]`.

Em nhận ra điểm khác biệt giữa hai lần chèn. Adams chỉ làm tách lá, còn Lamport khiến việc tách lan lên một mức nữa.

Em cũng nhận ra khi tách lá thì khóa được **chép** lên và vẫn còn ở lá. Khi tách nút trong thì khóa được **chuyển** lên và rời khỏi nút trong vừa tách.

**Những chỗ em chưa tự chạy được:**

- Vì sao chính Gold là khóa được chuyển lên, nếu che đáp án ở trang lời giải.
- Sau khi tách lá, phải sửa những con trỏ nào để vẫn tìm khoảng được.
- Nếu việc tách tiếp tục lên đến gốc thì gốc mới được tạo từ những nút nào.
- Vì sao quá trình tách luôn kết thúc và giữ được đúng đường tìm mọi khóa cũ.

Những điều này **không rút ra được đầy đủ từ trang chiếu** (`lec12-s03-10`, `lec12-s03-12`, `lec12-s03-13`).

### 1.3. Các công thức chính

#### A. Sức chứa và khoảng khóa — `lec12-s03-02`, `lec12-s03-03`

- \(n\) thể hiện giới hạn số con của nút trong.
- \(\lceil(n-1)/2\rceil\) đến \(n-1\) là khoảng số khóa được phép chứa trong một lá.
- \(\lceil n/2\rceil\) đến \(n\) là khoảng số con của nút trong.
- \(h_i\) biểu thị độ sâu chung của các lá. Từ hình em suy ra cách đếm gồm cả gốc lẫn lá.

Với \(n=4\), lá chứa hai hoặc ba khóa, nút trong được phép có từ hai đến bốn con. Em dùng các giới hạn này để kiểm tra cây có hợp lệ và quyết định khi nào phải tách.

Trong điều kiện

\[
K_{j-1}\le v<K_j,
\]

hai khóa \(K_{j-1},K_j\) là hai mốc giới hạn, \(v\) là khóa cần tìm. Em chọn con trỏ \(P_j\) nếu khóa nằm trong khoảng đó.

Cách áp dụng khi thiếu mốc bên trái hoặc bên phải **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-06`).

#### B. Cận chiều cao — `lec12-s03-04`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

Em hiểu:

- \(N\) là tổng số khóa ở các lá.
- Cơ số logarit là số con tối thiểu của một nút trong thông thường.
- Logarit cho biết số lần tăng theo hệ số đó để đạt tới quy mô số khóa đang xét.
- Làm tròn lên để có giới hạn nguyên cho chiều cao.

Với 12 tên và cây bậc 4, chiều cao thực tế là 3, trong khi công thức bảo đảm không vượt quá 4. Với một triệu khóa và cây bậc 100, chiều cao cũng không vượt quá 4.

Em dùng kết quả này để ước lượng số nút phải đọc khi đi xuống một đường của cây.

#### C. Đếm số khóa tối thiểu để chứng minh cận — `lec12-s03-05`

Đặt \(\delta=\lceil n/2\rceil\).

\[
N\ge 2\delta^{h_i-2}
\left\lceil\frac{n-1}{2}\right\rceil
>\delta^{h_i-1}
\]

Em hiểu số 2 đầu tiên đến từ việc gốc có ít nhất hai con. Sau đó, mỗi tầng trung gian nhân số nút lên ít nhất \(\delta\) lần. Đến tầng lá, nhân tiếp với số khóa tối thiểu trong mỗi lá.

Kết quả cho biết nếu muốn cây cao đến một mức nào đó thì phải có ít nhất bao nhiêu khóa. Đảo chiều suy nghĩ, khi đã biết số khóa, em giới hạn được chiều cao.

Trang còn cho thấy cây bậc 3 có thể vi phạm công thức.

Tuy nhiên, hình dạng cây phản ví dụ và cách chuyển từ bước lấy logarit sang kết luận làm tròn **không rút ra được đầy đủ từ trang chiếu** (`lec12-s03-05`).

#### D. Chi phí tìm một khóa — `lec12-s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Em phải đọc các nút từ gốc đến lá, rồi thêm một khối chứa bản ghi. Mỗi lần đọc phải trả hai thành phần thời gian.

Với Katz, em có ba nút của cây và một khối bản ghi, mỗi lần đọc mất 4,1 ms, tổng cộng 16,4 ms.

Em dùng kết quả để so sánh thời gian tra cứu.

Ý nghĩa cụ thể của từng ký hiệu \(t_S,t_T\) và việc có phải trả thêm một khối khi không tìm thấy khóa hay không **không rút ra được riêng từ trang chiếu** (`lec12-s03-07`).

#### E. Số nút đọc khi tìm khoảng — `lec12-s03-08`

\[
h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

Em hiểu:

- \(h_i\) đếm đường xuống lá đầu tiên.
- \(m\) là số khóa khớp.
- Mẫu số là số khóa ít nhất trong một lá.
- Phần còn lại giới hạn số lá phải đọc thêm.

Với bốn tên từ El Said tới Kim, mỗi lá có ít nhất hai khóa, công thức cho cận sáu nút. Hình cho thấy thực tế đọc năm nút.

Em hiểu sáu là mức tối đa được bảo đảm, không phải số lần đọc chính xác của ví dụ.

**Vì sao phải làm tròn xuống rồi cộng thêm một?** Không rút ra được từ trang chiếu (`lec12-s03-08`).

#### F. Chi phí lấy bản ghi — `lec12-s03-08`

\[
t_S+b\,t_T
\qquad\text{và}\qquad
m(t_S+t_T)
\]

Em hiểu trường hợp đầu chỉ tính một lần định vị, trường hợp sau tính một lần đọc đầy đủ cho mỗi khóa khớp.

Nhưng \(b\) đếm gì, quan hệ giữa \(b\) và \(m\), và khi nào công thức thứ hai là chi phí tối đa **không rút ra được từ trang chiếu** (`lec12-s03-08`).

#### G. Công thức tách nút — `lec12-s03-09` đến `lec12-s03-13`

Khi lá tràn, hai phần nhận lần lượt

\[
\left\lceil\frac n2\right\rceil,\qquad
\left\lfloor\frac n2\right\rfloor
\]

khóa. Em chia gần đều, phần bên trái nhận thêm một khóa nếu tổng là số lẻ.

Khi nút trong tràn, hai phần nhận

\[
\left\lceil\frac{n+1}{2}\right\rceil,\qquad
\left\lceil\frac n2\right\rceil
\]

con trỏ. Khóa ở vị trí \(\lceil(n+1)/2\rceil\) được chuyển lên cha.

Với cây bậc 4, lá tràn có bốn khóa chia thành hai và hai. Nút trong tràn có năm con chia thành ba và hai.

Em dùng các kết quả để kiểm tra độ đầy sau khi tách. Tuy nhiên, quan hệ giữa **vị trí khóa chuyển lên** và **ranh giới hai nhóm con trỏ** chưa nhìn thấy được trên một trạng thái trung gian cụ thể (`lec12-s03-10`, `lec12-s03-12`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu tài liệu nguồn

**Mạch này có ví dụ xuyên suốt tốt và bộ công thức tương đối đầy đủ. Điểm yếu lớn nhất là sinh viên có thể nhớ kết quả của ví dụ mà chưa tự tái hiện được quá trình sinh ra kết quả.**

Ba hình ảnh quan trọng nhất còn thiếu trong trải nghiệm học là:

1. Một khối chỉ mục đang được dùng để quyết định đọc khối nào tiếp theo (`lec12-s03-01`).
2. Một đường tìm cụ thể nối từ gốc đến tận bản ghi trên đĩa (`lec12-s03-06`–`07`).
3. Một nút cha đang tràn, ngay trước khi Gold được chuyển lên gốc (`lec12-s03-12`).

Ghi chú bài giảng đã có đủ dữ kiện để bổ sung cả ba. Phần lớn công việc là lựa chọn trạng thái cần đưa lên hình.

### Những điểm nên giữ

- **`lec12-s03-03`, `09`, `11`, `12`** — Cùng một cây giảng viên được sử dụng qua nhiều thao tác. Sinh viên có thể theo dõi sự biến đổi của một đối tượng quen thuộc.
- **`lec12-s03-04`** — Đặt chiều cao thực tế 3 cạnh cận 4 giúp phân biệt giá trị thực và bảo đảm toán học.
- **`lec12-s03-06`** — Hình tìm khoảng thể hiện được hai hướng di chuyển đặc trưng của B+-Tree, đi xuống rồi đi ngang.
- **`lec12-s03-09`–`12`** — Thứ tự ví dụ đơn giản, tổng quát hóa, dự đoán, giải đáp rất thích hợp để học thao tác tách nút.
- **`lec12-s03-11`** — Bốn phương án trả lời tương ứng với bốn cách hiểu khác nhau. Đây là câu hỏi chẩn đoán hiểu nhầm tốt nhất của mạch.

---

## 3. Những chỗ cần sửa trước khi dựng trang chiếu

### Ưu tiên 1 — Làm rõ vì sao cần B+-Tree

#### `lec12-s03-00` — Điều chỉnh lời hứa đầu mạch

Câu dẫn hiện tại dễ làm sinh viên hiểu rằng tìm một khoảng bất kỳ cũng chỉ cần vài lần đọc nút. Trong khi đó, chính công thức ở `lec12-s03-08` cho thấy số lần đọc còn tăng theo số kết quả.

**Đề xuất câu dẫn:**

> Làm sao nhanh chóng tìm đúng lá, đọc tiếp một khoảng khóa và giữ cây cân bằng khi chèn?

Câu này tạo ra ba nhiệm vụ mà sinh viên có thể tự kiểm tra sau khi học xong.

#### `lec12-s03-01` — Cho sinh viên thực sự chọn một khối

Hình ba tầng hiện tại giải thích tốt quy mô. Tuy nhiên, việc nhìn thấy một đường đã tô sẵn chưa đủ để học cách tự chọn đường.

**Đề xuất hình:**

- Giữ ba tầng chỉ mục có 1, 100 và 10.000 khối.
- Ghi ngắn gọn sức chứa 100 mục mỗi khối và phân biệt tầng chỉ mục với tầng dữ liệu.
- Phóng to một khối đại diện, sử dụng các mốc mã quen thuộc từ Ví dụ 12.6 trong ghi chú.
- Đặt khóa cần tìm là **58583**.
- Khoanh mục **45565**, làm nổi khối 3 chứa `[45565, 58583, 76543]`.
- Ghi nhãn ngắn “Mốc gần nhất bên trái”.

Sinh viên có thể tự nhận ra phải chọn khóa đầu khối lớn nhất không vượt giá trị cần tìm.

Dòng so sánh nên ghi rõ:

> Trên 10.000 khối chỉ mục, tìm nhị phân cần 14 lần đọc, chỉ mục ba mức cần 3. Chưa tính khối dữ liệu.

Cũng cần tránh để sinh viên so trực tiếp 14 lần đọc ở đây với 9 lần đọc của `lec12-s02-06`, vì hai con số thuộc hai quy mô và đối tượng tìm kiếm khác nhau.

#### `lec12-s03-01`–`02` — Bổ sung bước chuyển quan trọng nhất

Ghi chú §2.1–2.2 đã có động cơ rất tốt. Chỉ mục nhiều mức tĩnh gặp khó khăn khi khối đầy và tiếp tục nhận khóa mới. B+-Tree giải quyết việc này bằng cách cho phép các nút có khoảng trống và tách khi tràn.

Nên đưa động cơ đó lên mặt trang.

**Đề xuất hình chuyển tiếp:** Một khối đã kín ba ô, bên cạnh là khóa Adams đang chờ chèn. Phía dưới là hai khối sau khi chia, cùng một nút cha nhận thêm nhánh.

**Câu hỏi dẫn:**

> Khối đã đầy. Thêm một khóa mà vẫn giữ đường tìm ngắn bằng cách nào?

Đến đây, điều kiện đầy ít nhất một nửa ở trang kế tiếp mới xuất hiện như một lựa chọn thiết kế có lý do.

---

### Ưu tiên 2 — Cho sinh viên nhìn thấy cấu tạo và tự tìm được một khóa

#### `lec12-s03-02` — Bảng điều kiện đang đi trước hình dung về đối tượng

Sinh viên gặp đồng thời ký hiệu \(n,h_i,P_j,K_j\), khoảng nửa kín và hai phép làm tròn trước khi biết một nút trông như thế nào.

Ngoài ra, bảng hiện tại thiếu một số điều kiện có trong Định nghĩa 12.13 của ghi chú:

- Mỗi nút chiếm một khối.
- Lá chứa khóa kèm con trỏ bản ghi và có con trỏ sang lá kế tiếp.
- Nút trong có số khóa ít hơn số con một đơn vị.
- Điều kiện độ đầy thông thường áp dụng cho nút khác gốc.
- Gốc có thể là lá.
- Các khoảng ngoài cùng có quy tắc riêng.
- Ví dụ đang xét các khóa phân biệt.

**Đề xuất bố cục:** Đặt hình một nút trong và một lá bên cạnh bảng rút gọn.

Hình nút trong lấy `[Einstein | Gold]`, thể hiện ba nhánh:

- Nhánh trái chứa tên trước Einstein.
- Nhánh giữa chứa tên từ Einstein đến trước Gold.
- Nhánh phải chứa tên từ Gold trở đi.

Hình lá lấy `[Gold, Katz, Kim]`, vẽ ba con trỏ xuống bản ghi và một con trỏ ngang sang lá kế.

Với \(n=4\), sinh viên sẽ nhìn thấy ngay ba chỗ chứa khóa và con trỏ thứ tư có nhiệm vụ gì.

**Hai câu định nghĩa nên hiện rõ:**

> Bậc \(n\) là số con trỏ tối đa của một nút.
> Chiều cao \(h_i\) đếm các nút từ gốc đến lá, kể cả hai đầu.

Có thể chuyển bảng giới hạn đầy đủ sang phần bên cạnh hình hoặc trang kiểm tra ví dụ `lec12-s03-03`.

#### `lec12-s03-03` — Phân biệt điều kiện cho phép và trạng thái đang quan sát

Dòng “nút trong: 2 hoặc 3 con” đúng với cây được vẽ, nhưng dễ bị ghi nhớ thành giới hạn của cây bậc 4. Đến `lec12-s03-09`, cha có bốn con lại được chấp nhận.

Nên thay bằng:

> Nút trong được có 2–4 con. Cây này đang có 2 hoặc 3.

Trên hình, ghi số thứ tự ba mức ở lề và đánh dấu một đường từ gốc tới lá. Dưới các nút, dùng nhãn dạng “3/4 con”, “2/3 khóa”.

Cách ghi này chuẩn bị trực tiếp cho thao tác chèn. Sinh viên sẽ biết nút nào còn chỗ và nút nào sắp tràn.

---

### Ưu tiên 3 — Để đường tìm sinh ra công thức chi phí

#### `lec12-s03-06` — Tách hai nhiệm vụ nhận thức của truy vấn điểm và khoảng

Trang hiện tại có quy tắc chọn con tổng quát và hình tìm khoảng. Truy vấn điểm chỉ xuất hiện rõ qua tên Katz ở trang tính tiền.

Nên cho sinh viên thực hiện tìm Katz trước khi chuyển sang tìm khoảng.

**Hình đề xuất cho truy vấn điểm:**

Dùng lại cây 12 giảng viên, làm mờ các nhánh không được chọn, đánh số bốn khối được đọc:

1. Gốc `[Mozart]`. Katz đứng trước Mozart, chọn nhánh trái.
2. Nút `[Einstein | Gold]`. Katz đứng sau Gold, chọn nhánh phải.
3. Lá `[Gold, Katz, Kim]`. Khoanh Katz.
4. Khối dữ liệu số 3. Khoanh bản ghi Katz, mã 45565.

Ba bước đầu nằm trong khung “Chỉ mục”. Bước cuối nằm ở khung “Dữ liệu”.

Thêm một dòng xử lý thất bại:

> Đến lá mà không gặp khóa thì kết luận không có.

Có thể dùng một tên vắng mặt như Kelly để sinh viên tự thử trên cùng hình. Kelly đi đến lá chứa Gold, Katz, Kim rồi dừng mà không cần đọc bản ghi.

#### `lec12-s03-06` — Làm rõ logic tìm khoảng

Giữ hình `bplus-find-range.svg` vì đây là hình phù hợp nhất với bản chất thuật toán.

Cần bảo đảm sinh viên nhìn thấy đủ bốn loại hành động trên hình:

- Einstein có nhãn “bỏ qua”.
- El Said có nhãn “bắt đầu”.
- El Said, Gold, Katz, Kim được khoanh.
- Mozart có nhãn “vượt cận, dừng”.

Hai mũi tên ngang phải thể hiện việc sang lá kế tiếp mà không quay lại nút cha.

**Câu thuật toán đề xuất:**

> Tìm lá chứa vị trí cận dưới. Quét sang phải, lấy các khóa trong khoảng. Dừng khi vượt cận trên hoặc hết lá.

Cách nói “vị trí cận dưới” còn xử lý được trường hợp cận dưới không có trong cây.

#### `lec12-s03-07` — Gắn từng dòng chi phí với một nút

Bảng hiện tại đúng về số học. Nên sử dụng cùng số thứ tự với hình tìm Katz để sinh viên nhận ra từng khoản chi phí.

- Hai lần chọn con tương ứng với gốc và nút trong.
- Một lần tìm trong lá.
- Một lần đọc bản ghi.

Nên ghi rõ \(t_S=4\) ms là thời gian định vị và \(t_T=0{,}1\) ms là thời gian truyền một khối. Hai ký hiệu đã có ở mạch trước, chỉ cần nhắc lại ngắn gọn.

Dòng thay số có thể trình bày thành:

\[
\underbrace{(2+1)}_{\text{nút chỉ mục}}
+\underbrace{1}_{\text{khối dữ liệu}}
=4\text{ lần đọc}
\]

\[
4(4+0{,}1)=16{,}4\text{ ms}
\]

Cần ghi điều kiện **tìm thấy khóa và lấy bản ghi** cho công thức \(h_i+1\). Nếu chỉ cần con trỏ hoặc khóa không tồn tại, phần đọc khối bản ghi có thể được bỏ qua.

---

### Ưu tiên 4 — Giải thích được vì sao thực tế đọc 5 nút nhưng cận là 6

#### `lec12-s03-08` — Đây là trang cần chỉnh nhiều nhất về liên kết ví dụ–toán

Trang đang cùng lúc yêu cầu sinh viên hiểu cận số lá, phép làm tròn, số khóa khớp, hai cách tổ chức tệp và hai công thức thời gian.

Dòng \(6\ge5\) xác nhận kết quả nhưng chưa giải thích được nguồn gốc của cả hai số.

**Đề xuất hình đếm trực tiếp trên ba lá:**

- Lá đầu `[Einstein, El Said]` có một khóa khớp.
- Lá giữa `[Gold, Katz, Kim]` có ba khóa khớp.
- Lá cuối `[Mozart, Singh]` không có khóa khớp, vẫn phải đọc để xác định điểm dừng theo thuật toán đang dạy.

Ghi phía dưới lần lượt các nhãn “1 khớp”, “3 khớp”, “0 khớp”.

Phía trên hình ghi hai phép đếm:

\[
\text{Số kết quả}=1+3+0=4
\]

\[
\text{Số nút đọc}=2\text{ nút trong}+3\text{ lá}=5
\]

Sau đó mới giải thích cận tổng quát:

1. Đường đi xuống đã tính cả lá đầu.
2. Mọi lá nằm hoàn toàn giữa hai đầu chỉ chứa khóa khớp.
3. Mỗi lá giữa có ít nhất hai khóa, nên bốn kết quả cho phép nhiều nhất hai lá giữa.
4. Có thể phải đọc thêm một lá cuối để biết đã vượt khoảng.

Vì vậy:

\[
\underbrace{3}_{\text{đến lá đầu}}
+\underbrace{\lfloor4/2\rfloor}_{\text{tối đa hai lá giữa}}
+\underbrace{1}_{\text{lá cuối}}
=6.
\]

Lúc này sinh viên có thể giải thích cả phép chia, làm tròn xuống và số cộng thêm một.

**Đây cũng là cơ hội tốt để phân biệt ba đại lượng thường bị lẫn: 4 kết quả, 5 nút thực đọc, 6 nút theo cận trên.**

#### `lec12-s03-08` — Cho thấy sự khác biệt giữa lá chỉ mục và khối dữ liệu

Bảng giảng viên xuyên suốt của bài vốn đã cung cấp một ví dụ rất phù hợp. Tệp dữ liệu đang xếp theo mã, còn B+-Tree đang xếp theo tên.

**Hình đề xuất gồm hai dải khối dữ liệu:**

- Dải thứ nhất mô phỏng tệp xếp theo tên. Bốn tên khớp nằm liên tiếp, chẳng hạn trải trên hai khối liền nhau.
- Dải thứ hai dùng tệp thật xếp theo mã của bài. El Said và Gold ở khối 2, Katz ở khối 3, Kim ở khối 4.

Vẽ bốn con trỏ từ các khóa ở lá xuống hai cách bố trí này.

Ghi rõ:

- \(m\) đếm bản ghi khớp.
- \(b\) đếm khối dữ liệu liền nhau cần truyền trong trường hợp phân cụm.
- \(m(t_S+t_T)\) là chi phí **tối đa** khi phải đọc riêng từng bản ghi qua chỉ mục không phân cụm.

Khi thấy con trỏ, sinh viên sẽ hiểu vì sao thứ tự tốt trong cây chưa bảo đảm các bản ghi trên đĩa nằm cạnh nhau.

---

### Ưu tiên 5 — Cho sinh viên tự suy ra Gold trước khi xem đáp án

#### `lec12-s03-09` — Làm rõ thao tác chép lên và nối lá

Hình trước và sau khi chèn Adams đã hợp lý. Nên bổ sung hai chi tiết:

- Giữ nguyên Califieri trong lá mới, đồng thời vẽ một đường nét đứt từ Califieri lên bản sao ở cha.
- Vẽ lại chuỗi lá sau khi chèn để thấy lá mới nằm giữa lá cũ và lá bắt đầu bằng Einstein.

Thêm nhãn “4/4 con” ở cha.

Như vậy sinh viên nhìn được cả lý do dừng và lý do phép tìm khoảng vẫn hoạt động.

#### `lec12-s03-10` — Sơ đồ phải thể hiện đúng điều kiện tràn

Kế hoạch hình hiện dùng các nhãn “còn chỗ: dừng”, “cha đầy”, “gốc tách”. Từ “đầy” dễ gây hiểu sai vì cha có đúng bốn con vẫn hợp lệ.

Nên dùng điều kiện nhất quán sau khi đã chèn:

- Lá có tối đa ba khóa thì dừng.
- Lá có bốn khóa thì tách.
- Cha có tối đa bốn con thì dừng.
- Cha có năm con thì tách tiếp.
- Nếu nút vừa tách là gốc thì tạo gốc mới.

Các con số trên có thể ghi bằng nhãn ví dụ cho cây bậc 4, cạnh điều kiện tổng quát.

Trong sơ đồ sáu bước cần có một đường quay lại rõ ràng từ thao tác đưa lên cha đến thao tác tách nút trong. Đặt hai nhãn cạnh hai nhánh tách:

> Tách lá — chép mốc, giữ khóa.
> Tách nút trong — chuyển mốc, bỏ khỏi mức cũ.

Nên thể hiện thêm việc đưa lên cha gồm cả khóa phân cách và con trỏ tới nút mới.

#### `lec12-s03-11` — Giữ nguyên câu hỏi dự đoán

Đây là một lựa chọn sư phạm tốt. Hình đã chỉ rõ lá nhận Lamport và cha có bốn con.

Nên yêu cầu sinh viên ghi nháp hai đáp án trước khi chọn phương án:

1. Khóa nào đi từ lá lên cha?
2. Khóa nào đi từ cha lên gốc?

Hai câu này tách được hai thao tác dễ nhầm lẫn nhất mà vẫn giữ nguyên câu hỏi trắc nghiệm và trang lời giải kế tiếp.

#### `lec12-s03-12` — Bổ sung trạng thái trung gian quyết định

Hình cây hoàn chỉnh sau khi chèn cho biết Gold đã lên gốc. Điều sinh viên cần nhìn thấy hơn là **trạng thái ngay trước khi Gold lên gốc**.

**Đề xuất hình gồm ba khung tĩnh:**

**Khung 1. Tách lá**

Lá tạm chứa bốn tên:

`[Gold, Katz, Kim, Lamport]`

Hai lá sau khi tách:

`[Gold, Katz]` và `[Kim, Lamport]`

Khoanh Kim và ghi “chép lên”.

**Khung 2. Cha bị tràn**

Vẽ nút:

`[Califieri | Einstein | Gold | Kim]`

Bên dưới có năm con trỏ, đánh số từ 1 đến 5.

Đặt một vạch chia giữa con trỏ thứ ba và thứ tư. Khoanh Gold, khóa thứ ba, nằm đúng tại ranh giới đó.

**Khung 3. Sau khi tách cha**

- Nút trái `[Califieri | Einstein]` giữ ba con.
- Nút phải `[Kim]` giữ hai con.
- Gốc `[Gold | Mozart]` nhận Gold.

Giữ Gold ở lá `[Gold, Katz]` để tránh hiểu nhầm rằng chuyển Gold khỏi nút trong sẽ làm mất khóa dữ liệu.

Với hình này, sinh viên có thể tự giải thích:

> Kim là khóa đầu của lá mới. Gold là mốc ngăn ba cây con bên trái với hai cây con bên phải.

Đây là chỉnh sửa có giá trị cao nhất cho phần thuật toán chèn.

---

## 4. Cải thiện trực giác và chứng minh

### `lec12-s03-04` — Sửa phát biểu trực quan chưa chính xác

Câu “Mỗi mức, số nút nhân ít nhất \(\lceil n/2\rceil\)” có ngoại lệ tại gốc.

Chẳng hạn, cây bậc 100 có thể có gốc chỉ hai con. Các nút trong khác gốc mới phải có ít nhất 50 con.

**Đề xuất thay bằng:**

> Gốc có ít nhất hai con. Từ mức kế tiếp, mỗi nút trong có ít nhất \(\lceil n/2\rceil\) con.

Nên bổ sung trực giác bằng cách đặt cạnh nhau hai con số của ví dụ một triệu khóa:

- Cây phân nhánh tối thiểu 50 sau gốc.
- Chiều cao được bảo đảm không quá 4.

Nhờ đó sinh viên hiểu tại sao cây trên đĩa ưu tiên các nút có nhiều con.

### `lec12-s03-05` — Bắt đầu chứng minh bằng câu hỏi ngược

Bốn bước đại số hiện tại đi đúng hướng, nhưng sinh viên lần đầu học dễ xem đây là một chuỗi biến đổi logarit.

**Câu hỏi mở đầu đề xuất:**

> Cây bậc 4 muốn cao 4 mức thì cần ít nhất bao nhiêu khóa?

**Hình đề xuất:** Vẽ cây thưa nhất có thể theo từng mức, chỉ ghi số nút thay vì tên.

- Mức 1 có một gốc.
- Mức 2 có ít nhất hai nút.
- Mức 3 có ít nhất bốn nút.
- Mức 4 có ít nhất tám lá.
- Mỗi lá chứa tối thiểu hai khóa.

Kết quả cần ít nhất 16 khóa. Cây 12 khóa trong ví dụ không thể cao tới bốn mức.

Sau hình mới tổng quát hóa bằng \(\delta\) và biểu thức đếm số lá.

Điểm thú vị đáng giữ là phép đếm trực tiếp cho ví dụ này còn cho kết quả chặt hơn cận logarit tổng quát. Sinh viên sẽ hiểu vì sao cận 4 trên trang trước vẫn đúng dù cây chỉ cao 3.

**Hai chi tiết toán học cần hoàn thiện:**

- Ghi điều kiện \(h_i\ge2\) cho phép đếm từ hai con của gốc. Trường hợp cây chỉ có một mức được xử lý riêng.
- Sau bước \(h_i-1<\log_\delta N\), ghi rõ vì \(h_i\) nguyên nên suy ra \(h_i\le\lceil\log_\delta N\rceil\).

Phản ví dụ \(n=3\) nên được minh họa bằng một gốc, hai nút trong, bốn lá mỗi lá một khóa. Hình rất nhỏ nhưng đủ để sinh viên nhận ra chỗ bất đẳng thức chặt bị mất.

### `lec12-s03-13` — Chứng minh tính đúng còn thiếu tính chất khoảng

Bảng hiện tại kiểm tra độ đầy và cân bằng. Trong khi đó, Mệnh đề 12.21 trong ghi chú còn yêu cầu bảo toàn thứ tự và tính chất khoảng.

Một cây có thể đủ số khóa, mọi lá cùng mức nhưng vẫn tìm sai nếu con trỏ bị đặt nhầm.

**Đề xuất tổ chức trang theo ba câu hỏi:**

1. **Còn tìm đúng không?** Mốc mới chia khoảng cũ thành hai khoảng liên tiếp. Các khóa bên trái nhỏ hơn mốc, các khóa bên phải lớn hơn hoặc bằng mốc.
2. **Các nút còn đủ chỗ không?** Lá tràn chia bốn khóa thành hai và hai. Nút trong tràn chia năm con thành ba và hai. Giữ các công thức tổng quát hiện có bên cạnh ví dụ.
3. **Các lá còn cùng mức không?** Hai nút sau khi tách ở cùng một mức. Nếu tạo gốc mới, mọi đường đi cùng dài thêm một nút.

Dùng ngay hình chèn Lamport để kiểm tra câu thứ nhất. Dưới gốc mới `[Gold | Mozart]`, ba vùng tìm kiếm lần lượt là trước Gold, từ Gold tới trước Mozart, và từ Mozart trở đi.

Câu kết nên quay lại ý đồ đầu mạch:

> Sau hai lần chèn, cây có 14 khóa, bảy lá và vẫn chỉ cao ba mức.

Đây là bằng chứng cụ thể cho sinh viên thấy phép chèn đã đạt mục tiêu.

---

## 5. Đề xuất điều chỉnh mạch dẫn dắt và phân bổ trang

Storyboard chung dành 14 trang và 33 phút cho mạch này, đồng thời toàn bộ phần giảng còn hai trang dự phòng. Tôi đề xuất sử dụng một trang dự phòng cho mạch 3.

| Mã trang | Nội dung đề xuất | Thời gian |
|---|---|---:|
| `lec12-s03-00`–`01` | Động cơ, chỉ mục thưa, nhiều mức và vấn đề khối đầy | 4 phút |
| `lec12-s03-02`–`03` | Cấu tạo nút, đọc cây mẫu, kiểm tra điều kiện | 4 phút |
| `lec12-s03-06a` mới | Tự tìm Katz từ gốc tới bản ghi | 2 phút |
| `lec12-s03-04`–`05` | Vì sao đường tìm ngắn, chứng minh bằng đếm | 5 phút |
| `lec12-s03-06`–`08` | Tìm khoảng, đếm nút và tính chi phí | 7 phút |
| `lec12-s03-09`–`10` | Chèn Adams và thuật toán tổng quát | 4 phút |
| `lec12-s03-11`–`12` | Dự đoán và giải thích phép chèn Lamport | 5 phút |
| `lec12-s03-13` | Kiểm tra tính đúng và khép lại mạch | 2 phút |

Tổng cộng 15 trang, 33 phút. Mã `lec12-s03-06a` chỉ là mã đề xuất cho trang mới, đặt ngay sau `lec12-s03-03`.

**Lý do đưa tìm Katz lên trước chứng minh chiều cao:** Sinh viên vừa đi qua ba nút để tìm được một bản ghi. Lúc đó, câu hỏi “Nếu có một triệu khóa, đường đi sẽ dài bao nhiêu?” xuất hiện tự nhiên hơn.

Nếu cần giữ đúng 14 trang, có thể tích hợp đường tìm Katz vào hình `lec12-s03-03`, sử dụng lại đường đi khi tính chi phí ở `lec12-s03-07`.

### Liên kết với mạch trước và mạch sau

`lec12-s03-07` nên có thêm một dòng so sánh trên cùng bảng đăng ký học `takes`, lấy từ Ví dụ 12.12 của ghi chú:

\[
\underbrace{36{,}9\text{ ms}}_{\text{tìm nhị phân}}
\qquad
\underbrace{20{,}5\text{ ms}}_{\text{B+-Tree cao 4}}
\]

Cả hai cùng tìm một bản ghi trong bảng 400 khối, với giả thiết không có khối sẵn trong bộ đệm.

Ở cuối `lec12-s03-13`, có thể chuyển sang mạch 4 bằng câu hỏi:

> Tìm đúng một khóa vẫn cần đi qua nhiều mức. Có cách nào đi thẳng tới một khối?

Như vậy, sinh viên nhìn thấy sự tiếp nối giữa mô hình chi phí, B+-Tree và chỉ mục băm.

---

## 6. Nguyên tắc trực quan hóa khi dựng trang

Các đề xuất trên có thể thực hiện bằng hình tĩnh, phù hợp với quy ước không dùng fragment của storyboard chung.

- **`lec12-s03-03`, `06`, `09`, `11`, `12`** — Giữ vị trí tương đối của cây giảng viên qua các trang. Chỉ thay những nút bị tác động để sinh viên không phải đọc lại toàn bộ cây.
- **`lec12-s03-06`, `07`, `08`** — Dùng số thứ tự trên nút được đọc và lặp lại chính các số đó trong phép đếm chi phí.
- **`lec12-s03-09`, `12`** — Dùng viền đậm cho nút vừa thay đổi, nét đứt cho thao tác chép, vạch chia cho ranh giới tách. Giữ nguyên quy ước màu đại lượng của toàn bài.
- **`lec12-s03-02`, `05`, `08`, `12`** — Ưu tiên phóng to một phần cây đang xét. Khi toàn cây đã quen thuộc, việc vẽ lại tất cả các nhánh sẽ làm giảm diện tích dành cho thao tác quyết định.
- **`lec12-s03-05`, `08`, `13`** — Để hình hoặc số liệu cụ thể giải thích từng thành phần của công thức, tránh tăng thêm đoạn văn trên các trang vốn đã gần trần số chữ.

Ba phép thử quan trọng trước khi duyệt storyboard là che công thức ở `lec12-s03-08` xem sinh viên có tự đếm được năm nút hay không, che đáp án ở `lec12-s03-12` xem sinh viên có tự tìm ra Gold hay không, và che bảng ở `lec12-s03-13` xem sinh viên có tự giải thích được vì sao cây vẫn tìm đúng sau khi tách hay không.

## 7. Chấm điểm

Điểm dưới đây đánh giá **storyboard hiện tại**, trước khi áp dụng các đề xuất. Phần trực quan hóa được đánh giá theo kế hoạch hình, chưa bao gồm chất lượng hiển thị của SVG khi dựng thực tế.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

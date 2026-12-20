# Nhận xét của Codex: storyboard mạch 4 "— Chỉ mục băm", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach4-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Chỉ mục băm", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard sau chỉnh sửa — Bài 12, mạch 4: Chỉ mục băm

## 1. Kể lại như sinh viên

*Ở mục này, em chỉ sử dụng nội dung “Mặt trang” và mô tả hình dự kiến, kể cả kế hoạch hình trong `storyboard-chung.md`. Những thông tin cần đến ghi chú bài giảng hoặc lời giải thích dành cho người dựng trang chưa được sử dụng.*

### 1.1. Ý đồ của phần này

Em muốn tìm các bản ghi có một giá trị khóa cho trước mà chỉ cần đọc một khối dữ liệu. Băm tĩnh giúp em tìm trực tiếp thùng cần đọc, nhưng khi dữ liệu tăng, các thùng tràn khiến việc tìm kiếm tốn thêm nhiều lần đọc. Phần này giới thiệu cách dùng thêm bit để chia thùng, rồi giải thích vì sao sau nhiều lần thay đổi cấu trúc, em vẫn tìm được đúng thùng.

Điều kiện đầy đủ để việc tra cứu chỉ tốn một lần đọc đĩa **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-09`).

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng.** Tính số hiệu thùng từ giá trị khóa để biết ngay nơi cần tìm bản ghi.

Em tra cứu theo các bước sau.

1. Lấy mã giảng viên cần tìm.
2. Cộng các chữ số của mã, rồi lấy phần dư khi chia cho tám.
3. Đến thùng có số hiệu vừa tính.
4. Nếu cần tìm tiếp, đi theo đường nối đến thùng tràn.

Với mã `22222`, tổng các chữ số là 10, chia tám dư hai. Em đến thùng 2 và chỉ đọc một khối.

Với mã `98345`, tổng các chữ số là 29, chia tám dư năm. Em đến thùng 5 rồi đọc thêm thùng tràn, tổng cộng hai khối.

Khi chèn, em hiểu rằng bản ghi cũng phải vào thùng do hàm băm chọn. Nếu thùng đầy thì nối thùng tràn.

Cách chèn khi đã có một chuỗi thùng tràn, cách chọn khối còn chỗ và thời điểm phải nối thêm khối mới **không rút ra được từ trang chiếu** (`lec12-s04-01`).

**Vì sao có ích?** Em tính được nơi cần đến mà không phải lần lượt tìm trên cả bảng. Điểm yếu là số thùng chính cố định, nên đường tìm có thể dài dần khi số bản ghi tăng.

So với phương pháp tìm kiếm đã học ở mạch trước, em tiết kiệm được bao nhiêu lần đọc khối **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).

#### B. Tra cứu bằng băm mở rộng — `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-07`

**Ý tưởng.** Dùng một số bit đầu của mã băm để chọn địa chỉ, rồi theo con trỏ đến thùng dữ liệu.

Em tra cứu như sau.

1. Xem mã băm của giá trị cần tìm.
2. Xem bảng địa chỉ đang sử dụng bao nhiêu bit.
3. Lấy từng ấy bit từ bên trái của mã băm.
4. Tìm mục có nhãn tương ứng trong bảng địa chỉ.
5. Theo mũi tên đến thùng và tìm bản ghi trong đó.

Ví dụ, sau khi chèn Gold, bảng dùng ba bit. Mã của Einstein bắt đầu bằng `1001`, nên em chọn mục `100` và đến thùng chứa Einstein và Gold.

**Điểm mới so với băm tĩnh.** Giữa mã băm và thùng dữ liệu có thêm một bảng địa chỉ. Em thấy nhiều địa chỉ có thể cùng dẫn đến một thùng, chẳng hạn thùng Mozart có bốn mũi tên đi vào sau khi chèn Gold.

Cách tổ chức này cho phép chia riêng một thùng đang quá đông mà vẫn giữ những thùng khác.

Tuy nhiên, em còn ba điều chưa chắc chắn.

- Vì sao mã được ghi dưới tên từng giảng viên, trong khi ví dụ lại băm theo khoa, **không rút ra được từ trang chiếu** (`lec12-s04-03`).
- Vì sao thùng chỉ có Mozart lại có độ sâu một, dù mã của Mozart đang hiện bốn bit, **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-04`).
- Vì sao tra thêm một bảng địa chỉ mà vẫn chỉ mất một lần đọc đĩa **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-09`).

#### C. Chèn bằng băm mở rộng — `lec12-s04-03`, `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng.** Khi thùng đầy, dùng thêm một bit để chia các bản ghi thành hai nhóm và chỉ tạo thêm địa chỉ khi cần.

Từ sơ đồ và ví dụ, em kể lại được các bước sau.

1. Tìm thùng mà bản ghi mới phải đi vào.
2. Nếu còn chỗ, chèn bản ghi và kết thúc.
3. Nếu thùng đầy và rơi vào trường hợp cùng mã băm, dùng thùng tràn.
4. Nếu cần tách và hai độ sâu bằng nhau, nhân đôi bảng bằng cách chép con trỏ.
5. Nếu thùng có độ sâu nhỏ hơn bảng, có thể tách ngay.
6. Dùng bit tiếp theo của thùng để chia nhóm.
7. Thử chèn lại bản ghi.

**Em theo được chuỗi chèn như sau.**

- **`lec12-s04-03` — Srinivasan, Wu, Mozart.** Ban đầu bảng chưa cần dùng bit nào. Srinivasan và Wu ở cùng một thùng đã đầy. Mozart tới, bảng bắt đầu dùng bit đầu tiên. Mozart có bit đầu là `0`, hai người kia có bit đầu là `1`, nên họ được chia vào hai thùng.
- **`lec12-s04-06` — Einstein.** Einstein đến thùng `1` đang đầy. Bảng tăng lên hai bit. Wu và Einstein vào `10`, Srinivasan vào `11`.
- **`lec12-s04-06` — El Said.** El Said đến `11`. Thùng còn chỗ nên chèn thẳng, dù hai độ sâu bằng nhau.
- **`lec12-s04-06` — Gold.** Gold đến `10` đang đầy. Bảng tăng lên ba bit. Einstein và Gold vào `100`, Wu vào `101`.
- **`lec12-s04-07`, `lec12-s04-08` — Katz.** Katz có mã `1111`. Em chọn mục `111`, đang dẫn đến thùng đầy chứa Srinivasan và El Said. Hai địa chỉ `110`, `111` đã có sẵn nên em chỉ cần chia thùng. El Said vào `110`, còn Srinivasan và Katz vào `111`.

**Vì sao giải quyết được vấn đề?** Khi một nhóm bản ghi quá đông, việc chia nhóm tạo thêm nơi chứa dữ liệu và có thể giữ đường tìm ngắn.

**Điểm khác với băm tĩnh.** Băm mở rộng có thể thay đổi cách phân chia các bản ghi giữa những thùng, trong khi băm tĩnh xử lý tình trạng đầy bằng chuỗi tràn.

Em vẫn chưa đủ thông tin để tự chạy thuật toán cho mọi bản ghi mới.

- Gold có mã `1001` giống Einstein. Katz có mã `1111` giống Srinivasan. Vì sao hai trường hợp này vẫn tách được, trong khi sơ đồ ghi “cùng mã băm: thùng tràn”, **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`).
- Khi nhân đôi, từng con trỏ được chép sang đâu, các bản ghi có di chuyển ngay hay chưa, **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-06`).
- Cách cập nhật độ sâu của hai thùng sau khi tách, điểm quay về của bước thử lại và lý do có thể phải tách nhiều lần **không rút ra được từ trang chiếu** (`lec12-s04-05`).

#### D. Chứng minh bằng bất biến — `lec12-s04-04b`, `lec12-s04-09`

**Ý tưởng.** Nếu cấu trúc ban đầu đúng và mỗi thao tác đều giữ các điều kiện cần thiết, cấu trúc vẫn đúng sau nhiều lần chèn.

Em hiểu ba điều kiện phải giữ.

1. Thùng không được đòi hỏi nhiều bit hơn số bit bảng đang sử dụng.
2. Những địa chỉ cùng trỏ tới một thùng phải có phần đầu giống nhau, nằm liên tiếp và có đúng số lượng quy định.
3. Mã băm của bản ghi trong thùng phải mang phần đầu đó.

Em cũng hiểu kết luận tra cứu đúng. Bản ghi mang phần đầu của thùng, còn những địa chỉ mang phần đầu ấy dẫn về thùng tương ứng. Vì thế, lấy các bit đầu để tra bảng sẽ đưa em đến đúng nơi.

Trang cuối cho em biết cần xét khởi tạo, chèn, nhân đôi và tách. Nhưng vì sao việc nhân đôi và tách vẫn giữ đủ ba điều kiện, kể cả khi có thùng tràn, **không rút ra được từ trang chiếu** (`lec12-s04-09`).

### 1.3. Các công thức chính

#### `lec12-s04-01` — Hàm băm và chi phí tra cứu

**Hàm băm tổng chữ số mod 8.** Em cộng các chữ số của mã, lấy phần dư khi chia cho tám và dùng kết quả làm số hiệu thùng. Số tám ứng với tám thùng trên hình.

**Thời gian tra cứu**

\[
(1+c)(t_S+t_T)
\]

- \(v\) là giá trị cần tìm.
- \(n_B\) là số thùng chính cố định.
- \(c\) là số thùng tràn nối sau thùng chính.
- Số \(1\) là thùng chính phải đọc.
- \(1+c\) là số khối được đọc khi đi hết chuỗi.
- \(t_S+t_T\) là tổng thời gian cho một lần đọc khối.

Em nhân số khối với thời gian đọc mỗi khối để tính tổng thời gian.

Với `98345`, em đọc hai khối, mỗi khối mất 4,1 ms, tổng cộng 8,2 ms.

Ý nghĩa riêng của \(t_S\), \(t_T\) và giả thiết mỗi khối đều cần một lần định vị **không rút ra được từ trang chiếu** (`lec12-s04-01`).

**Số khối khi bảng `takes` lớn lên**

\[
\left\lceil\frac{100\,000/480}{25}\right\rceil=9
\]

Em hiểu rằng lấy 100.000 bản ghi chia cho 480 thùng để được số bản ghi trung bình mỗi thùng. Sau đó chia tiếp cho 25 và làm tròn lên để có số khối cần dùng.

Em đoán 25 là sức chứa của một khối. Tuy nhiên, đơn vị của số 25, nguồn gốc của 480 thùng, giả thiết phân phối bản ghi và việc chín khối có bao gồm thùng chính hay chưa **không rút ra được từ trang chiếu** (`lec12-s04-01`).

#### `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-04b` — Hai độ sâu và kích thước bảng địa chỉ

- \(h(v)\) là mã băm của giá trị khóa.
- \(g\) là số bit đầu được dùng để chọn mục trong bảng địa chỉ.
- \(g_j\) là số bit đầu chung được nhắc đến đối với thùng \(j\).
- \(g_j\le g\) có nghĩa là thùng chỉ có thể sử dụng những bit mà bảng đã có.

Nhìn các hình, em thấy khi dùng không bit thì có một mục, dùng một bit thì có hai mục, dùng ba bit thì có tám mục.

Em có thể suy ra bảng có \(2^g\) mục vì mỗi bit có hai khả năng. Công thức tổng quát này chưa được ghi trực tiếp trên mặt trang.

Cách xác định chính xác \(g_j\) khi các bản ghi tình cờ có nhiều bit đầu giống nhau hơn mức cần thiết **không rút ra được từ trang chiếu** (`lec12-s04-04`).

#### `lec12-s04-04b`, `lec12-s04-08` — Số mục cùng trỏ tới một thùng

\[
2^{g-g_j}
\]

Em hiểu bảng sử dụng \(g\) bit, còn thùng yêu cầu chung \(g_j\) bit đầu. Phần chênh lệch là số bit còn có thể thay đổi. Mỗi bit có hai khả năng nên em có thể đếm số địa chỉ cùng dẫn tới thùng.

Kết quả cho biết em cần nhìn thấy bao nhiêu mũi tên đi vào thùng đó.

- Sau Mozart, bảng và thùng cùng dùng một bit. Thùng Mozart nhận một mục.
- Trước khi chèn Katz, bảng dùng ba bit, thùng đang xét dùng hai bit. Thùng nhận hai mục.
- Sau khi chèn Katz, mỗi thùng vừa tách dùng ba bit. Mỗi thùng nhận một mục.
- Thùng Mozart vẫn dùng một bit trong khi bảng đã dùng ba bit. Thùng này nhận bốn mục.

Em hiểu được phép tính và có thể đối chiếu kết quả với hình. Vì sao những mục đó luôn nằm liên tiếp và cách dùng số mục để tự quyết định có cần nhân đôi bảng hay không vẫn chưa được minh họa trực tiếp (`lec12-s04-04b`, `lec12-s04-05`).

#### `lec12-s04-05`, `lec12-s04-08` — Điều kiện nhân đôi và bit dùng để tách

\[
g_j=g,\qquad g_j<g,\qquad g_j+1
\]

- Khi thùng đầy, còn có thể tách và hai độ sâu bằng nhau, em cần nhân đôi bảng.
- Khi độ sâu thùng nhỏ hơn độ sâu bảng, em có thể dùng địa chỉ có sẵn.
- Cộng một vào độ sâu thùng để biết vị trí bit kế tiếp dùng chia nhóm.

Với Katz, thùng đang dùng hai bit nên em xem bit thứ ba. Hai địa chỉ cần thiết đã có sẵn.

Với Einstein, trạng thái ngay sau khi nhân đôi mà chưa tách thùng **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-06`). Vì thế, em áp dụng được quy tắc nhưng chưa hoàn toàn tự giải thích được vì sao phải thực hiện hai thao tác riêng.

---

## 2. Nhận xét tổng thể sau khi đối chiếu nguồn

**Bản chỉnh sửa tiến bộ rõ rệt, đặc biệt ở khả năng theo dõi ví dụ và kiểm tra kết quả bằng công thức.** Sinh viên đã có thể kể lại khá trọn vẹn chuỗi chèn từ Srinivasan đến Katz. Hai cải tiến có giá trị nhất là hình trước–sau Mozart và việc phát biểu đủ ba bất biến.

Tôi đã kiểm tra lại bảy lần chèn theo Thuật toán 12.28 trong `ghi-chu.md`. Các trạng thái, độ sâu, nội dung thùng và phép thay số trong storyboard đều đúng.

Khoảng cách còn lại nằm ở khả năng **tự chạy thuật toán với dữ liệu mới**. Sinh viên có thể đọc được kết quả chèn Gold, nhưng nếu tự đi theo sơ đồ, em có thể chọn nhầm nhánh thùng tràn ngay tại Gold.

Đối chiếu mục tiêu học tập số 3 và §3 của `ghi-chu.md`, tôi xếp bốn việc sau theo thứ tự ưu tiên.

1. **`lec12-s04-05` — Sửa điều kiện dùng thùng tràn.** Đây là điểm có khả năng khiến sinh viên chạy sai thuật toán.
2. **`lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-05` — Làm rõ độ sâu cục bộ và mối liên hệ giữa số địa chỉ với quyết định nhân đôi.**
3. **`lec12-s04-05`, `lec12-s04-06` — Cho thấy trạng thái giữa nhân đôi và tách.**
4. **`lec12-s04-01`, `lec12-s04-09` — Hoàn thiện điều kiện chi phí và lập luận chứng minh.**

## 3. Đánh giá việc thực hiện các đề xuất lần trước

### `lec12-s04-00` — Lời hứa đọc một khối

**Đã thực hiện một phần.**

Câu dẫn đã bổ sung điều kiện “khi thùng không tràn”. Đây là chỉnh sửa cần thiết, giúp giảm cảm giác mâu thuẫn với ví dụ đọc hai khối ngay trang kế tiếp.

Hai ý còn thiếu là bước chuyển từ B+-Tree sang băm và giả thiết bảng địa chỉ nằm trong bộ nhớ đối với băm mở rộng.

Việc giữ trang tiêu đề gọn là hợp lý. Có thể khôi phục bước chuyển bằng một câu ngắn mà không cần hình so sánh lớn như đề xuất trước.

### `lec12-s04-01` — Hai đường tìm và chi phí băm tĩnh

**Đã thực hiện khá tốt.**

Các đề xuất chính đã được tiếp nhận.

- Có hai đường tìm `22222` và `98345` trên cùng cấu trúc.
- Có số lần đọc tương ứng.
- Có phép thay số tính 8,2 ms.
- Có phép tính dẫn đến chín khối, thay cho việc chỉ thông báo kết quả.

Phần chưa hoàn thành gồm chú giải hai thành phần thời gian, đơn vị của 25, giả thiết băm đều và cách chèn vào chuỗi tràn hiện có.

Ngoài ra, câu “mỗi thùng kỳ vọng 9 khối” cần chỉnh về độ chính xác toán học.

### `lec12-s04-03` — Lần tách đầu tiên

**Đã thực hiện rất tốt.**

Hai khung trước và sau Mozart khắc phục trực tiếp nhược điểm của bản trước. Sinh viên nhìn thấy một thùng đầy, nguyên nhân phải chia và kết quả của việc sử dụng thêm một bit.

Việc đưa mã xuống dưới từng bản ghi cũng giảm đáng kể công sức dò bảng mã.

Còn thiếu hai chi tiết nhỏ nhưng có tác dụng lớn là đánh dấu bit quyết định và ghi rõ đây là bốn bit đầu của mã băm theo khoa.

### `lec12-s04-04`, `lec12-s04-04b` — Định nghĩa và bất biến

**Đã thực hiện tốt phần hình thức hóa, thực hiện một phần về trực giác.**

Việc tách thành hai trang là hợp lý. Ba bất biến hiện đã xuất hiện đầy đủ trước trang chứng minh. Ví dụ thay số sau Mozart cũng khắc phục lỗi sử dụng trạng thái sau Einstein quá sớm.

Tuy nhiên, trường hợp \(2^{1-1}=1\) chỉ cho sinh viên kiểm tra một trường hợp đơn giản nhất. Nó chưa cho thấy tại sao có nhiều địa chỉ cùng trỏ đến một thùng.

Đề xuất lần trước dành trang dự phòng để giải thích khi nào cần thêm địa chỉ đã được thay bằng phương án tách trang bất biến. Quyết định này có lợi cho độ rõ ràng của chứng minh. Phần trực giác về địa chỉ vẫn cần được đưa trở lại một trong các trang hiện có.

### `lec12-s04-05` — Sơ đồ chèn

**Đã thực hiện một phần, chưa đủ để sinh viên tự chạy.**

Các cải tiến đáng ghi nhận gồm:

- Kiểm tra còn chỗ trước khi so sánh độ sâu.
- Thay nhãn trừu tượng “kiểm luật dừng” bằng tình huống liên quan đến mã băm.
- Phân biệt nhân đôi là thêm địa chỉ, tách là thêm thùng.
- Có bước thử lại.

Dù vậy, nhãn “cùng mã băm” vẫn thiếu chủ thể và độ dài mã cần so sánh. Mặt trang cũng chưa thể hiện cách chia con trỏ, cập nhật độ sâu và quay lại bước tra cứu.

Đây là đề xuất quan trọng nhất của vòng trước vẫn chưa hoàn thành.

### `lec12-s04-06` — Bảng chạy thuật toán

**Đã thực hiện tốt việc tổ chức bảng.**

Các cột hiện có ý nghĩa nhất quán. Đặc biệt, hàng El Said thể hiện rõ hai độ sâu bằng nhau mà vẫn chèn thẳng vì thùng chưa đầy. Đây là một phản ví dụ sư phạm rất tốt.

Phần còn thiếu là trạng thái trung gian của Einstein và cách đọc bit quyết định khi chèn Gold. Bảng đang trình bày đủ kết quả sau từng bản ghi, nhưng chưa đủ trạng thái sau từng thao tác bên trong lần chèn.

### `lec12-s04-07` — Câu hỏi Katz

**Đã thực hiện gần như đầy đủ.**

Katz đứng ngoài bảng, thùng còn chỗ có ô trống, hai mục `110`, `111` được đặt gần thùng liên quan, hình không tô sẵn đường giải. Bốn phương án vẫn giữ được giá trị chẩn đoán.

Câu hỏi hiện còn khá chung. Có thể nâng chất lượng thêm bằng cách yêu cầu sinh viên xác định mục được tra trước khi chọn thao tác.

### `lec12-s04-08` — Lời giải Katz

**Đã thực hiện rất tốt.**

Đây là trang cải thiện mạnh nhất về liên kết ví dụ–toán.

Câu giải thích hai mục `110`, `111` đã có sẵn giúp sinh viên hiểu nguyên nhân của quyết định. Việc kiểm tra số mục trước và sau tách, rồi kiểm tra thêm thùng Mozart, rất phù hợp.

Chỉ cần bổ sung nhãn cho hai vế của phép tính để tránh hiểu nhầm rằng số mục của cả bảng giảm từ hai xuống một.

### `lec12-s04-09` — Chứng minh và kết luận

**Đã thực hiện một phần.**

Việc có đủ I1–I3 ở `lec12-s04-04b` giúp trang cuối có cơ sở để chứng minh. Bốn thao tác cũng đã được liệt kê đúng hướng.

Tuy nhiên, phần giải thích vì sao các thao tác giữ bất biến vẫn còn quá ngắn. Đề xuất lần trước về đường tìm Mozart và điều kiện bảng địa chỉ nằm trong bộ nhớ chưa được thực hiện.

### Các đề xuất xuyên suốt mạch

- **Ngôn ngữ hình ảnh — `lec12-s04-03` đến `lec12-s04-08`.** Đã thống nhất màu hai độ sâu và cải thiện trạng thái trước–sau. Cần thống nhất thêm cách biểu diễn bit quyết định, bản ghi chờ và vị trí bộ nhớ/đĩa.
- **Trường hợp Brandt — `lec12-s04-05`, `lec12-s04-09`.** Đã đưa ý tưởng vào mô tả sơ đồ. Sinh viên vẫn chưa thấy một tình huống cụ thể chứng minh vì sao phải dừng tách.
- **Sử dụng trang dự phòng — `lec12-s04-04b`.** Trang mới đã được dùng cho bất biến. Storyboard chung hiện đạt 55/55 trang giảng, nên các đề xuất dưới đây giữ nguyên mười trang của mạch 4.

---

## 4. Những chỉnh sửa nên ưu tiên trước khi dựng trang chiếu

### 4.1. `lec12-s04-05` — Sửa nhánh thùng tràn để tránh chạy sai thuật toán

Đây là vấn đề quan trọng nhất của bản hiện tại.

Theo Thuật toán 12.28, khi thùng đầy, phải kiểm tra **toàn bộ các bản ghi đang có trong thùng cùng bản ghi mới**. Điều kiện dừng là tất cả có cùng giá trị băm đầy đủ 32 bit, hoặc độ sâu cục bộ đã đạt 32.

Nhãn hiện tại có thể khiến sinh viên hiểu rằng chỉ cần bản ghi mới có mã giống một bản ghi cũ thì phải dùng thùng tràn.

Chính ví dụ của mạch cho thấy hậu quả.

- **Gold — `lec12-s04-06`.** Gold và Einstein cùng có mã `1001`, nhưng thùng còn Wu có mã `1010`. Bit thứ ba vẫn chia được nhóm.
- **Katz — `lec12-s04-07`.** Katz và Srinivasan cùng có mã `1111`, nhưng thùng còn El Said có mã `1100`. Bit thứ ba vẫn chia được nhóm.
- **Brandt — đề xuất bổ sung ở `lec12-s04-09`.** Brandt, Srinivasan và Katz cùng khoa Comp. Sci., nên cả ba có cùng mã băm đầy đủ. Không còn bit nào có thể chia họ thành hai nhóm.

Ba tình huống này giúp phân biệt rất rõ giữa trùng mã với một bản ghi và toàn bộ nhóm không thể phân biệt.

**Đề xuất sửa sơ đồ `lec12-s04-05`.**

1. Tra bảng, đọc thùng.
2. Hỏi “Còn chỗ?”. Nếu có, chèn và dừng.
3. Hỏi “Còn phân biệt được?”. Nếu không, nối thùng tràn, chèn và dừng.
4. Hỏi “Hai độ sâu bằng nhau?”. Nếu có, nhân đôi bảng.
5. Hai nhánh cùng đi tới bước tách thùng.
6. Quay lại bước tra bảng với chính bản ghi đang chờ.

Dùng một dòng trên mặt trang để giải thích câu hỏi thứ ba.

> Dừng tách khi tất cả trùng đủ 32 bit hoặc \(g_j=32\).

Cần thể hiện rõ bản ghi mới cũng nằm trong nhóm được kiểm tra. Có thể dùng nhãn ngắn “cả thùng và bản ghi mới” bên cạnh điều kiện.

**Về bố cục**, ưu tiên một đường quay lại có đầu mũi tên rõ ràng và hai điểm kết thúc. Sinh viên phải nhìn thấy rằng sau khi tách, bản ghi mới vẫn đang chờ được chèn.

### 4.2. `lec12-s04-04` — Sửa định nghĩa độ sâu cục bộ

Cách diễn đạt hiện tại:

> Độ sâu cục bộ \(g_j\): số bit đầu chung trong thùng \(j\).

Câu này dễ khiến sinh viên hiểu \(g_j\) là độ dài tiền tố chung dài nhất của các mã băm đang có trong thùng.

Ví dụ phản chứng nằm ngay trong mạch.

- Sau Mozart, thùng chỉ có Mozart `0011`. Nếu đếm các bit chung của những bản ghi hiện có, sinh viên có thể trả lời bốn.
- Sau Gold, Einstein và Gold đều có mã bắt đầu bằng `1001`, nhưng độ sâu thùng `100` là ba.
- Với một thùng rỗng, sinh viên không có bản ghi nào để đếm bit chung.

Theo Định nghĩa 12.27, độ sâu cục bộ là thuộc tính của cách phân chia địa chỉ đang được cấu trúc sử dụng.

**Đề xuất mặt trang**

> **Độ sâu toàn cục** \(g\) là số bit đầu dùng để tra bảng.
> **Độ sâu cục bộ** \(g_j\) là số bit đầu xác định thùng \(j\).

**Hình đề xuất ngay trên `lec12-s04-04`.** Dùng một hình nhỏ với hai cột.

- Cột trái có hai địa chỉ `00`, `01`, ghi \(g=2\).
- Cột phải có một thùng Mozart, ghi \(g_j=1\).
- Hai mũi tên cùng đi vào thùng.
- Đóng khung bit đầu `0` ở cả hai địa chỉ.
- Gạch chân bit cuối `0`, `1`, kèm nhãn “bit tự do”.

Có thể giới thiệu đây là tình huống giả định “nếu bảng dùng 2 bit”, xuất phát từ thùng Mozart vừa thấy. Như vậy vẫn giữ trình tự ví dụ hiện tại, không cần kể trước lần chèn Einstein.

Sinh viên sẽ nhìn thấy bảng cần đọc hai bit để chọn một địa chỉ, còn thùng Mozart chỉ cần biết bit đầu bằng `0` để xác định nhóm của mình.

### 4.3. `lec12-s04-04b` — Biến công thức đếm địa chỉ thành căn cứ chọn thao tác

Bản hiện tại có đủ ba bất biến, nhưng câu trực quan:

> \(g_j\) giảm 1: số mục gấp đôi.

đang mô tả một chiều thay đổi hiếm gặp trong thuật toán chèn đang học. Khi tách thùng, sinh viên thực tế sẽ quan sát \(g_j\) tăng.

Câu này cũng cần ngầm giữ \(g\) cố định.

**Đề xuất thay bằng**

> Mỗi bit tự do làm số địa chỉ cùng trỏ tăng gấp đôi.

Sau trường hợp Mozart, có thể đặt thêm một dòng công thức hiển thị:

\[
\begin{aligned}
g_j=g &\quad\Longrightarrow\quad 2^{g-g_j}=1\\
g_j<g &\quad\Longrightarrow\quad 2^{g-g_j}\ge 2
\end{aligned}
\]

Đây là liên hệ quan trọng nhất giữa `lec12-s04-04b` và `lec12-s04-05`.

- Nếu chỉ có một địa chỉ, muốn chia thành hai thùng thì trước hết phải có thêm địa chỉ để dẫn tới thùng thứ hai.
- Nếu đã có ít nhất hai địa chỉ, có thể phân các địa chỉ đang có cho hai thùng.

Có thể đưa ý này vào tiêu đề của `lec12-s04-05` hoặc lời dẫn ngay trước sơ đồ.

> Tách một thùng cần ít nhất hai địa chỉ.

Sau đó học sinh có thể tự suy ra điều kiện nhân đôi từ công thức, giảm nhu cầu ghi nhớ một quy tắc riêng.

### 4.4. `lec12-s04-05`, `lec12-s04-06` — Cho thấy nhân đôi và tách là hai thời điểm khác nhau

Hiện sinh viên được đọc hai nhãn đúng là “thêm địa chỉ” và “thêm thùng”. Tuy nhiên, hình chưa cho các em cơ hội quan sát trạng thái ở giữa.

**Đề xuất dùng một dải ba khung nhỏ với lần chèn Einstein.** Chỉ vẽ phần cấu trúc liên quan, giữ các thùng khác ngoài hình.

**Khung 1 — Trước khi chèn**

- Một mục `1` trỏ đến `[Srinivasan, Wu]`.
- Bảng dùng một bit, thùng dùng một bit.
- Einstein `1001` đứng ngoài, viền nét đứt.

**Khung 2 — Sau nhân đôi**

- Hai mục `10`, `11` cùng trỏ đến `[Srinivasan, Wu]`.
- Bảng dùng hai bit, thùng vẫn dùng một bit.
- Einstein vẫn đứng ngoài.
- Chú thích “Chỉ chép con trỏ”.

**Khung 3 — Sau tách và thử lại**

- `10` trỏ đến `[Wu, Einstein]`.
- `11` trỏ đến `[Srinivasan, □]`.
- Cả hai thùng có độ sâu hai.
- Đóng khung bit thứ hai của ba mã.

Trong ba khung, vị trí thùng cũ nên được giữ cố định. Chỉ thêm địa chỉ ở khung giữa và thêm thùng ở khung cuối.

**Giá trị sư phạm của khung giữa rất lớn.** Sinh viên có thể tự trả lời đồng thời ba câu hỏi.

- Tại sao nhân đôi bảng chưa tạo ra chỗ trống?
- Vì sao phải tách sau khi nhân đôi?
- Vì sao độ sâu của bảng tăng trước độ sâu của thùng?

Để giữ giới hạn số trang, có thể đặt dải hình này ở `lec12-s04-06`, rút gọn phần kết quả Einstein trong bảng và giảm chữ ở các cột đã có số liệu.

### 4.5. `lec12-s04-06` — Cho sinh viên tự chia thùng khi chèn Gold

Bảng hiện có đủ kết quả để kiểm tra, nhưng sinh viên phải nhớ mã của Wu và Einstein từ những trang trước.

Có thể bổ sung ngay trong ô kết quả hàng Gold ba mã với bit thứ ba được đóng khung:

- Einstein `10[0]1`
- Gold `10[0]1`
- Wu `10[1]0`

Dùng hai nhóm dòng tương ứng với `100` và `101`. Chữ số trong ngoặc ở đây biểu thị bit cần đóng khung khi dựng hình.

Chi tiết này còn giúp giải thích điều kiện dừng ở `lec12-s04-05`. Gold cùng mã với Einstein nhưng Wu vẫn tách được sang nhóm khác.

**Nên giữ nguyên hàng El Said** và làm nổi bật ô “không” trong cột “Đầy” bằng viền. Đây là chỗ thích hợp để sinh viên nhận ra phải kiểm tra sức chứa trước khi so sánh độ sâu.

### 4.6. `lec12-s04-01` — Hoàn thiện băm tĩnh và sửa cách diễn đạt về chín khối

#### Bổ sung thao tác chèn

Mục tiêu học tập số 3 trong `ghi-chu.md` yêu cầu sinh viên tra cứu và chèn trên cả hai loại băm. Mặt trang hiện tại mới đủ cho phần lớn thao tác tra cứu băm tĩnh.

Đề xuất đưa một câu ngắn thay cho phần mô tả tràn thùng hiện tại.

> Chèn vào cuối chuỗi. Hết chỗ thì nối thùng tràn.

Trên hình, giữ rõ nội dung thùng 5 và thùng tràn.

- Thùng 5 chứa `[15151, 33456]`.
- Thùng tràn chứa `[58583, 98345]`.
- Thùng 4 để trống và vẫn đủ sáng để nhìn thấy.

Sinh viên có thể tự giải thích `58583` làm phát sinh thùng tràn, còn `98345` sử dụng ô còn lại trong thùng tràn đó. Đây là một ví dụ chèn hoàn chỉnh ngay trên hình tra cứu hiện có.

#### Gắn đơn vị vào công thức thời gian

Mặc dù \(t_S\) và \(t_T\) đã được giới thiệu ở mạch 2, nhắc lại bằng hai nhãn ngắn sẽ giúp sinh viên đọc độc lập trang này.

- \(t_S=4\) ms — định vị.
- \(t_T=0{,}1\) ms — truyền khối.

Đồng thời nên thống nhất lại quy định màu trong `storyboard-chung.md`. Mục bảng ký hiệu quy định màu cho hai đại lượng khi tái sử dụng ở `lec12-s04-01`, nhưng danh sách trang áp dụng màu lại chưa ghi trang này.

#### Chỉnh diễn đạt về kỳ vọng

Theo dữ kiện của Ví dụ 12.16, với giả thiết băm đều, số bản ghi kỳ vọng mỗi thùng là:

\[
\frac{100\,000}{480}\approx208{,}3.
\]

Với sức chứa 25 bản ghi mỗi khối, phép tính trên mặt trang cho:

\[
\left\lceil\frac{208{,}3}{25}\right\rceil=9.
\]

Đây là số khối ước tính bằng cách lấy tải trung bình rồi làm tròn lên. Về toán học, làm tròn kỳ vọng số bản ghi và lấy kỳ vọng số khối sau khi làm tròn là hai phép tính khác nhau.

**Đề xuất thay câu “mỗi thùng kỳ vọng 9 khối” bằng**

> Băm đều, 25 bản ghi/khối. Theo tải trung bình, chuỗi dài khoảng 9 khối.

Nếu có thể, đặt nhãn nhỏ bên cạnh kết quả:

> 1 chính + 8 tràn.

Khi đó sinh viên biết ngay cách dùng kết quả chín khối với công thức chi phí phía trên.

### 4.7. `lec12-s04-03` — Làm rõ sự chuyển đổi từ mã giảng viên sang khoa

Ở `lec12-s04-01`, sinh viên băm theo `ID`. Sang `lec12-s04-03`, họ xem tên người đi cùng các chuỗi bit. Nếu không nhận ra trường khóa đã đổi, các em có thể tưởng `1111` là mã băm của tên Srinivasan.

Đề xuất đặt một nhãn chung trên hai khung:

> Khóa băm là khoa.

Dưới ba bản ghi, có thể ghi:

- Srinivasan · Comp. Sci. · `[1]111`
- Wu · Finance · `[1]010`
- Mozart · Music · `[0]011`

Thêm nhãn “4 bit đầu” cho nhóm mã và “Tối đa 2” cho thùng.

Nếu thiếu chỗ, ưu tiên giữ nhãn khóa băm và độ dài mã hiển thị. Bảng đầy đủ năm khoa vẫn có thể nằm trong ghi chú diễn giả.

Chi tiết này chuẩn bị cho trường hợp nhiều giảng viên cùng khoa có cùng mã băm ở `lec12-s04-05`.

### 4.8. `lec12-s04-07`, `lec12-s04-08` — Giữ câu hỏi Katz, nâng giá trị chẩn đoán

Hai trang này đã tốt, chỉ cần chỉnh nhẹ.

**`lec12-s04-07` — Đề xuất câu hỏi**

> Chèn Katz (`1111`). Tra mục nào? Cần làm gì tiếp?

Giữ bốn phương án hiện có.

Việc yêu cầu sinh viên nêu mục được tra trước giúp giảng viên phân biệt hai loại sai lầm. Chọn sai mục là chưa hiểu tra bảng, chọn đúng mục nhưng sai thao tác là chưa hiểu điều kiện tách.

**`lec12-s04-08` — Đề xuất hình lời giải**

Giữ nguyên vị trí bảng và các thùng không thay đổi ở trang trước. Hai thùng vừa tách có viền đậm.

- `110` chứa El Said `11[0]0` và một ô trống.
- `111` chứa Srinivasan `11[1]1` và Katz `11[1]1`.
- Hai thùng mới đều ghi độ sâu ba.
- Bốn mũi tên tới Mozart giữ nguyên, giảm độ nổi bật.

Dòng công thức nên có nhãn bằng chữ đặt phía trên hoặc bên cạnh:

\[
\underbrace{2^{3-2}=2}_{\text{trước tách}}
\quad\longrightarrow\quad
\underbrace{2^{3-3}=1}_{\text{mỗi thùng sau tách}}
\]

Khi dựng trang theo quy định G15, đặt các nhãn tiếng Việt bên ngoài công thức KaTeX.

Điểm cần nhấn mạnh là số địa chỉ của cả bảng vẫn bằng tám. Hai địa chỉ vốn cùng trỏ một thùng giờ được chia cho hai thùng.

### 4.9. `lec12-s04-09` — Biến danh sách bốn bước thành một ý tưởng chứng minh

Đây là trang còn có thể nâng chất lượng đáng kể mà không cần thêm nhiều kiến thức.

Dòng “Tách: theo bit \(g_j+1\)” mới cho biết thao tác được thực hiện thế nào. Để chứng minh, sinh viên cần biết **địa chỉ và bản ghi được phân chia theo cùng một bit**.

Tương tự, khi nhân đôi, điều quan trọng là hai mục mới vẫn cùng trỏ về thùng cũ.

**Đề xuất nội dung rút gọn cho bốn bước**

1. Khởi tạo một mục, một thùng rỗng.
2. Chèn đúng tiền tố, kể cả khi tràn.
3. Nhân đôi giữ nguyên đích trỏ.
4. Tách chia địa chỉ và bản ghi cùng bit.

Sau đó, dùng một đường tìm cụ thể để minh họa kết luận.

**Hình đề xuất — Tìm Mozart sau khi chèn Katz**

- Bên trái là khóa Music, mã `0011`.
- Đóng khung ba bit `001` được dùng để tra bảng.
- Ở giữa là bốn mục `000`, `001`, `010`, `011`, khoanh mục `001`.
- Bốn mũi tên đi đến cùng thùng Mozart, có độ sâu một.
- Đường từ `001` đến Mozart được làm đậm.
- Phần bảng địa chỉ ghi “Bộ nhớ”, phần thùng ghi “Đĩa”.

Sinh viên có thể kể lại lập luận theo đúng hai bất biến quan trọng.

> Theo I3, mã của Mozart mang tiền tố `0` của thùng. Theo I2, mọi địa chỉ bắt đầu bằng `0` đều dẫn tới thùng ấy. Vì vậy, mục `001` tìm được Mozart.

Để tránh quá tải trang chứng minh, có thể đặt đường tìm Mozart ngay trên hình `lec12-s04-08`, rồi sử dụng nó làm điểm xuất phát cho `lec12-s04-09`.

**Câu trả lời cuối mạch cần đủ giả thiết của Mệnh đề 12.30.**

> Bảng địa chỉ trong bộ nhớ, thùng không tràn thì tra cứu đọc một khối đĩa.

Đây là điều kiện bắt buộc về nội dung. Bản hiện tại chỉ nêu điều kiện thứ hai.

### 4.10. `lec12-s04-00`, `lec12-s04-09` — Khép lại câu hỏi xuyên suốt mạch

Storyboard chung xác định bước chuyển từ mạch 3 sang mạch 4 bằng chi phí truy vấn điểm qua B+-Tree trên `takes`. Nên để sinh viên nhìn thấy bước chuyển đó.

**Đề xuất dòng dẫn ở `lec12-s04-00`**

> B+-Tree đọc 5 khối khi bộ đệm rỗng. Có thể chỉ đọc 1 khối khi bảng lớn lên?

Con số năm khối ứng với ví dụ `takes` đã học. Có thể ghi tên bảng ngay cạnh con số nếu bố cục cho phép.

Ở cuối `lec12-s04-09`, sau kết luận có điều kiện, nên có một trường hợp giới hạn ngắn.

> Brandt cùng khoa với Srinivasan và Katz. Cả ba trùng đủ 32 bit, nên phải dùng thùng tràn.

Nếu trang cuối đã chạm trần chữ, đặt trường hợp Brandt bên cạnh nhánh dừng trên `lec12-s04-05` dưới dạng hình nhỏ gồm một thùng đầy và một thùng tràn.

Như vậy, sinh viên sẽ hiểu được câu trả lời đầy đủ của mạch. Băm mở rộng giúp duy trì đường tìm ngắn khi dữ liệu tăng và các bản ghi còn có thể phân chia bằng mã băm. Khi nhiều bản ghi có cùng giá trị băm đầy đủ, phương pháp vẫn có thể cần chuỗi tràn.

---

## 5. Đề xuất tổ chức lại trong giới hạn mười trang hiện có

Storyboard chung đã sử dụng hết hai trang dự phòng, phần giảng đạt trần 55 trang. Tôi đề xuất giữ nguyên thứ tự và số trang, điều chỉnh trọng tâm trên từng trang như sau.

- **`lec12-s04-00` — Đặt mục tiêu.** Từ năm khối của B+-Tree đến câu hỏi một khối.
- **`lec12-s04-01` — Thấy giới hạn.** Hai đường tìm, cách nối thùng tràn, chi phí và tình huống tăng trưởng.
- **`lec12-s04-03` — Thấy ý tưởng.** Một thùng đầy được chia theo bit đầu tiên.
- **`lec12-s04-04` — Hiểu cấu trúc.** Phân biệt bit dùng tra bảng với bit xác định thùng bằng hai địa chỉ cùng trỏ.
- **`lec12-s04-04b` — Đếm và suy luận.** Ba bất biến, số địa chỉ và điều kiện có đủ địa chỉ để tách.
- **`lec12-s04-05` — Ra quyết định.** Sơ đồ có điều kiện dừng đầy đủ và vòng thử lại.
- **`lec12-s04-06` — Chạy thuật toán.** Quan sát riêng nhân đôi và tách ở Einstein, so sánh với El Said, tự chia nhóm khi chèn Gold.
- **`lec12-s04-07` — Dự đoán.** Tra địa chỉ và chọn thao tác cho Katz.
- **`lec12-s04-08` — Kiểm tra.** Chia thùng, đếm mũi tên, xác nhận phần cấu trúc giữ nguyên.
- **`lec12-s04-09` — Giải thích và kết luận.** Vì sao vẫn tìm đúng, khi nào chỉ đọc một khối và giới hạn của phương pháp.

Các đề xuất hình nên được thực hiện bằng cách thay thế phần chữ đã được hình giải thích, giữ quy định không dùng fragment và đếm lại theo NT17. Cần đặc biệt kiểm tra khả năng đọc chữ của hình tám địa chỉ ở `lec12-s04-07`, `lec12-s04-08` và dải hình Einstein đề xuất ở `lec12-s04-06`.

## 6. Kiểm tra khả năng tự học sau vòng chỉnh sửa

Tôi đề xuất dùng lại các câu hỏi nghiệm thu từ vòng trước, đồng thời bổ sung hai câu kiểm tra những điểm yếu mới phát hiện.

1. **`lec12-s04-01` —** Tại sao thùng 4 còn trống mà `98345` vẫn phải vào thùng tràn của thùng 5? Bản hiện tại đã tạo điều kiện để trả lời, cần giữ thùng 4 đủ rõ trên hình.
2. **`lec12-s04-04`, `lec12-s04-04b` —** Tại sao hai mục `00`, `01` có thể cùng trỏ đến Mozart? Bản hiện tại trả lời được bằng công thức, nhưng còn thiếu hình giải thích bit tự do.
3. **`lec12-s04-05`, `lec12-s04-06` —** Nếu dừng ngay sau nhân đôi bảng khi chèn Einstein, bảng có mấy mục, mấy thùng, mỗi mục trỏ đi đâu? Bản hiện tại chưa đủ thông tin.
4. **`lec12-s04-06` —** Vì sao Einstein và El Said đều gặp hai độ sâu bằng nhau nhưng chỉ Einstein làm bảng nhân đôi? Bản hiện tại đã trả lời tốt.
5. **`lec12-s04-05`, `lec12-s04-06` —** Vì sao Gold trùng mã với Einstein mà vẫn tách được, còn Brandt lại phải vào thùng tràn? Bản hiện tại chưa trả lời được đầy đủ.
6. **`lec12-s04-07`, `lec12-s04-08` —** Nếu che công thức so sánh độ sâu, có thể nhìn hình và giải thích vì sao Katz không cần nhân đôi không? Bản hiện tại đã trả lời tốt.
7. **`lec12-s04-09` —** Vì sao tra Music vẫn tìm được Mozart sau tất cả các lần tách, và khi nào chỉ cần đọc một khối đĩa? Bản hiện tại trả lời được một phần.

Nếu chỉ còn thời gian sửa ba chỗ trước khi dựng trang, tôi sẽ chọn **điều kiện dừng ở `lec12-s04-05`, trạng thái trung gian của Einstein ở `lec12-s04-06` và kết luận có đủ giả thiết ở `lec12-s04-09`**. Đây là ba thay đổi giúp giảm nhiều nhất nguy cơ sinh viên hiểu sai hoặc thực hiện sai thuật toán.

## 7. Chấm điểm bản sau chỉnh sửa

Điểm dưới đây đánh giá storyboard hiện có, trước khi áp dụng các đề xuất mới. Phần trực quan hóa được đánh giá từ mô tả hình dự kiến vì chưa có trang chiếu hoàn chỉnh.

So với vòng trước, tiến bộ lớn nhất nằm ở việc trình bày lần tách đầu tiên, tổ chức bảng chạy thuật toán, phát biểu bất biến và liên kết công thức với lời giải Katz. Ba tiêu chí có điều kiện đạt 9 vẫn còn những khoảng trống đã chỉ ra trong mục **Kể lại như sinh viên**.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

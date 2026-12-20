# Nhận xét của Codex: storyboard mạch 4 "— Chỉ mục băm", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Chỉ mục băm", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 12 — Mạch 4: Chỉ mục băm

## 1. Kể lại như sinh viên

*Phần này chỉ sử dụng nội dung “Mặt trang” và mô tả hình dự kiến, kể cả thông tin về hình trong mục 5 của `storyboard-chung.md`. Em chưa sử dụng ghi chú bài giảng, mục Chức năng hay lời giải thích dành cho người dựng trang.*

### 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi theo giá trị khóa mà chỉ phải đọc một khối dữ liệu. Băm tĩnh có thể làm việc đó, nhưng khi dữ liệu tăng, các thùng đầy dần và em phải đọc thêm nhiều khối. Phần này đi từ cách nối thêm thùng tràn đến cách dùng thêm bit để chia thùng, rồi giải thích vì sao sau khi chia vẫn tìm được bản ghi.

Điều kiện để thực sự chỉ cần đọc một khối, kể cả khi bảng lớn lên, **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-09`).

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng:** Tính trực tiếp số hiệu thùng từ giá trị khóa để biết nơi cần tìm.

**Em hiểu cách tra cứu như sau:**

1. Lấy mã giảng viên cần tìm.
2. Cộng các chữ số rồi lấy phần dư khi chia cho tám.
3. Đến thùng mang số hiệu vừa tính.
4. Nếu có thùng tràn, đi theo đường nối để tìm tiếp.

Ví dụ, mã 98345 có tổng chữ số là 29, chia tám dư năm. Em đến thùng 5, đọc tiếp thùng tràn và tìm thấy mã này sau hai lần đọc khối.

**Khi chèn**, em cũng tính số hiệu thùng. Nếu thùng đầy thì có thể nối thêm thùng tràn. Cách xử lý khi đã có cả một chuỗi thùng tràn, cụ thể chọn khối nào để chèn và khi nào phải tạo khối mới, **không rút ra được từ trang chiếu** (`lec12-s04-01`).

**Vì sao giải quyết được vấn đề:** Em biết trước thùng cần đến mà không phải lần lượt kiểm tra cả bảng. Tuy nhiên, số thùng chính cố định nên khi dữ liệu tăng, đường tìm có thể dài ra.

Đây là phương pháp đầu tiên của mạch. Chi phí của cách tìm kiếm đã học trước đó và mức cải thiện mà băm hướng tới **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).

#### B. Tra cứu bằng băm mở rộng — `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-07`

**Ý tưởng:** Dùng một số bit đầu của giá trị băm để chọn mục trong bảng địa chỉ, rồi đi theo con trỏ tới thùng.

**Em hiểu cách làm như sau:**

1. Lấy khoa cần tìm và xem giá trị băm tương ứng.
2. Đọc số bit đầu mà bảng hiện đang sử dụng.
3. Tìm mục có nhãn giống chuỗi bit vừa đọc.
4. Theo con trỏ đến thùng chứa bản ghi.

Ví dụ, sau khi chèn Gold, bảng sử dụng ba bit. Physics có mã bắt đầu bằng `1001`, nên em tìm mục `100` và đến thùng chứa Einstein và Gold.

**Điểm khác với băm tĩnh:** Nhiều mục địa chỉ có thể cùng trỏ tới một thùng. Khi cần, có thể chia riêng thùng đầy và tăng số bit sử dụng.

Em hiểu điều này giúp tránh việc cứ phải nối thêm thùng tràn. Tuy nhiên, vì sao việc tra bảng địa chỉ không tốn thêm một lần đọc đĩa và khi nào vẫn phải đọc chuỗi tràn **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-09`).

#### C. Chèn bằng băm mở rộng — `lec12-s04-03`, `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng:** Khi một thùng đầy, dùng thêm một bit để chia các bản ghi thành hai nhóm và chỉ mở rộng bảng địa chỉ khi cần thiết.

**Dựa vào sơ đồ và các ví dụ, em kể lại được các bước sau:**

1. Lấy những bit đầu của giá trị băm và tìm thùng tương ứng.
2. Nếu thùng còn chỗ thì chèn vào và kết thúc.
3. Nếu thùng đầy thì kiểm tra luật dừng.
4. Nếu độ sâu của thùng bằng độ sâu của bảng thì nhân đôi bảng bằng cách chép con trỏ.
5. Nếu độ sâu của thùng nhỏ hơn độ sâu của bảng thì có thể tách ngay. Việc tách dựa vào bit tiếp theo.
6. Thử chèn lại bản ghi.

**Em theo được ví dụ đến mức sau:**

- `lec12-s04-03`: Sau ba lần chèn, Mozart ở thùng `0`, còn Srinivasan và Wu ở thùng `1`. Trạng thái ban đầu và diễn biến tạo ra hai thùng này **không rút ra được từ trang chiếu**.
- `lec12-s04-06`: Chèn Einstein làm bảng tăng lên hai bit. Wu và Einstein vào thùng `10`, Srinivasan vào thùng `11`. El Said vào thùng `11` vì còn chỗ. Chèn Gold làm bảng tăng lên ba bit, Einstein và Gold ở thùng `100`, Wu ở thùng `101`.
- `lec12-s04-07`, `lec12-s04-08`: Katz có mã `1111`. Mục `111` đang trỏ đến thùng đầy chứa Srinivasan và El Said. Thùng này mới phân biệt hai bit trong khi bảng đã dùng ba bit, nên chỉ cần tách. El Said ở `110`, Srinivasan và Katz ở `111`.

**Vì sao giải quyết được vấn đề:** Việc chia một nhóm đang quá đông tạo thêm chỗ và cho phép dùng các bit để tìm đến nhóm nhỏ hơn.

**Điểm khác với băm tĩnh:** Thay vì luôn nối dài đường tìm khi thùng đầy, phương pháp này có thể tạo thêm thùng và tổ chức lại các địa chỉ.

Những phần em vẫn chưa tự thực hiện được:

- Điều kiện cụ thể của bước kiểm luật dừng và hành động khi thỏa điều kiện **không rút ra được từ trang chiếu** (`lec12-s04-05`).
- Cách chuyển từng con trỏ sang thùng mới, cập nhật độ sâu của hai thùng và lý do cần thử lại **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-06`).
- Vì sao có lúc tách được ngay, có lúc bắt buộc nhân đôi trước khi tách, ngoài việc ghi nhớ quy tắc so sánh hai độ sâu, **không rút ra được từ trang chiếu** (`lec12-s04-04`, `lec12-s04-05`).

#### D. Chứng minh bằng bất biến — `lec12-s04-09`

**Ý tưởng:** Bắt đầu từ một cấu trúc đúng và kiểm tra rằng mỗi thao tác đều giữ được những điều kiện cần thiết.

Em thấy bảng ban đầu có một mục và một thùng rỗng. Khi chèn thì tiền tố phải khớp, khi nhân đôi thì mỗi mục thành hai mục kề nhau, khi tách thì dùng thêm một bit.

Tuy nhiên, phát biểu đầy đủ của ba điều kiện I1, I2, I3 và lập luận từ ba điều kiện đó đến kết luận tra cứu luôn đúng **không rút ra được từ trang chiếu** (`lec12-s04-04`, `lec12-s04-09`).

### 1.3. Các công thức chính

#### `lec12-s04-01` — Hàm băm và chi phí tra cứu

**Tổng chữ số mod 8**

Em cộng các chữ số của mã, lấy phần dư khi chia cho tám rồi dùng kết quả làm số hiệu thùng. Số tám ứng với tám thùng trên hình.

**Chi phí tìm kiếm**

\[
(1+c)(t_S+t_T)
\]

- \(v\) là giá trị cần tìm.
- \(n_B\) là số thùng chính cố định.
- \(c\) là số thùng tràn nối sau thùng chính.
- \(1+c\) là tổng số khối phải đọc nếu đi hết chuỗi.
- \(t_S+t_T\) có vẻ là thời gian đọc một khối.
- Nhân hai phần để tính tổng thời gian tìm kiếm.

Ý nghĩa riêng của \(t_S\), \(t_T\) và giả thiết về cách đọc các khối **không rút ra được từ trang chiếu** (`lec12-s04-01`).

Cách tính ra chuỗi dài chín khối từ 480 thùng và 100.000 bản ghi, cũng như chín khối đã bao gồm thùng chính hay chưa, **không rút ra được từ trang chiếu** (`lec12-s04-01`).

#### `lec12-s04-03`, `lec12-s04-04` — Số mục của bảng địa chỉ

\[
2^g
\]

- \(h(v)\) là giá trị băm của khóa, được biểu diễn bằng các bit.
- \(g\) là số bit đầu đang được dùng để tra bảng.
- Mỗi bit có hai khả năng, nên dùng một bit có hai mục, hai bit có bốn mục, ba bit có tám mục.

Kết quả cho em biết bảng địa chỉ có bao nhiêu mục. Nhìn hình sau khi chèn Gold, em thấy có tám mục nhưng chỉ có bốn thùng.

#### `lec12-s04-04`, `lec12-s04-08` — Số mục cùng trỏ tới một thùng

\[
2^{g-g_j}
\]

- \(g\) là độ sâu toàn cục của bảng.
- \(g_j\) là độ sâu cục bộ của thùng đang xét.
- Hiệu hai độ sâu càng lớn thì càng nhiều mục cùng trỏ tới thùng đó.
- Kết quả dùng để kiểm tra số con trỏ đi vào một thùng.

Với Mozart, sau khi chèn Einstein, bảng dùng hai bit và thùng có độ sâu một nên nhận hai mục. Sau khi chèn Katz, bảng dùng ba bit trong khi thùng Mozart vẫn có độ sâu một, nên nhận bốn mục.

Định nghĩa chính xác của \(g_j\), vì sao lấy hiệu hai độ sâu và vì sao các mục cùng trỏ tới thùng phải liên tiếp **không rút ra được từ trang chiếu** (`lec12-s04-04`).

#### `lec12-s04-05`, `lec12-s04-08` — Điều kiện nhân đôi và vị trí bit tách

\[
g_j=g,\qquad g_j<g,\qquad g_j+1
\]

- Khi thùng đầy và hai độ sâu bằng nhau, em cần nhân đôi bảng trước khi tách nếu thuật toán chưa dừng.
- Khi độ sâu của thùng nhỏ hơn độ sâu của bảng, em có thể tách ngay.
- Cộng một vào độ sâu cục bộ để xác định vị trí bit dùng chia nhóm.

Em áp dụng được quy tắc cho Katz. Lý do cấu trúc bảng buộc phải có hai trường hợp này **không rút ra được từ trang chiếu** (`lec12-s04-04`, `lec12-s04-05`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu nguồn

Mạch có một lựa chọn sư phạm tốt là **dùng cùng một chuỗi chèn để giới thiệu cấu trúc, chạy thuật toán, đặt câu hỏi dự đoán và kiểm tra bất biến**. Đặc biệt, cặp `lec12-s04-07` và `lec12-s04-08` có tiềm năng trở thành điểm sáng của cả mạch.

Tôi đã kiểm tra lại bảy lần chèn từ Srinivasan đến Katz. Các trạng thái và kết quả tính toán trong storyboard đều đúng.

Vấn đề lớn nhất nằm ở khoảng cách giữa **nhìn thấy kết quả** và **tự tạo ra kết quả**. Sinh viên có thể đọc được rằng Einstein làm tăng độ sâu, Katz không làm tăng độ sâu, nhưng vẫn chưa chắc tự xử lý được một bản ghi mới.

Đối chiếu với mục tiêu học tập số 3 và §3 của `ghi-chu.md`, có bốn điểm cần ưu tiên:

1. `lec12-s04-00`, `lec12-s04-09` — Làm rõ lời hứa đọc một khối cùng điều kiện để lời hứa đó đúng.
2. `lec12-s04-03`, `lec12-s04-04` — Cho sinh viên nhìn thấy cách số bit tạo ra các nhóm địa chỉ.
3. `lec12-s04-05`, `lec12-s04-06` — Thể hiện quá trình thay đổi cấu trúc, nhất là phân biệt nhân đôi bảng với tách thùng.
4. `lec12-s04-04`, `lec12-s04-09` — Phát biểu đủ các bất biến và dùng chúng để giải thích vì sao tra cứu đúng.

## 3. Đề xuất chỉnh sửa từng trang

### 3.1. `lec12-s04-00` — Mở bằng một câu hỏi có thể kiểm chứng

**Vấn đề.** Câu dẫn hiện tại khẳng định chỉ mục băm tìm một giá trị khóa bằng một lần đọc thùng. Ngay trang kế tiếp, sinh viên lại thấy trường hợp phải đọc hai khối. Hai trang dễ tạo cảm giác mâu thuẫn.

Ngoài ra, bước chuyển từ B+-Tree sang băm đã được giải thích trong storyboard chung nhưng chưa hiện diện trên mặt trang.

**Đề xuất thay câu dẫn bằng:**

> B+-Tree cần đọc 5 khối trên `takes`. Có thể tìm đúng khóa chỉ với 1 khối, kể cả khi bảng lớn lên?

Thêm điều kiện bộ đệm rỗng vào nhãn của ví dụ B+-Tree nếu sử dụng con số này.

**Hình đề xuất:** Hai đường tìm đặt cạnh nhau.

- Bên trái là đường từ gốc qua bốn nút B+-Tree đến khối dữ liệu, ghi `5 khối · 20,5 ms`.
- Bên phải là một ô tính hàm băm và một khối dữ liệu, ghi `1 khối · 4,1 ms?`.
- Dấu hỏi đặt ngay cạnh con số một khối.

Hai con số lấy từ Ví dụ 12.16. Sinh viên sẽ có một mục tiêu cụ thể để kiểm tra xuyên suốt mạch.

### 3.2. `lec12-s04-01` — Biến băm tĩnh thành một trải nghiệm tìm kiếm

**Vấn đề.** Một trang đang gánh định nghĩa, hình cấu trúc, thuật toán, công thức chi phí và tình huống tăng trưởng. Hình có đường tìm 98345 nhưng thiếu một trường hợp đối chiếu ngay trên cùng cấu trúc.

**Giữ hình tám thùng, bổ sung hai đường tìm:**

- `22222` đến thùng 2, tìm thấy ngay, ghi `1 khối`.
- `98345` đến thùng 5 chứa `[15151, 33456]`, đi tiếp đến thùng tràn `[58583, 98345]`, ghi `2 khối`.
- Đánh số thứ tự đọc ngay trên đường đi. Dùng nét liền và nét đứt để phân biệt hai truy vấn.
- Giữ thùng 4 rỗng ở vị trí dễ thấy để sinh viên nhận ra vẫn có thể tràn dù toàn bảng còn chỗ.

Đây cũng là cơ hội chỉ ra rằng hàm băm quyết định nơi lưu bản ghi. Không thể tùy ý chuyển 98345 sang thùng 4 đang rỗng mà vẫn giữ nguyên cách tra cứu.

**Gắn công thức với hình ngay tại chỗ:**

\[
\underbrace{(1+c)}_{\text{số khối}}
\left(
\underbrace{t_S}_{\text{định vị}}+
\underbrace{t_T}_{\text{truyền khối}}
\right)
\]

\[
\text{98345}\qquad (1+1)(4+0{,}1)=8{,}2\ \text{ms}
\]

Dùng lại màu của \(t_S\) và \(t_T\) đã quy định ở mạch 2.

**Sửa dòng về `takes`.** Cần cho sinh viên biết sức chứa để con số chín có ý nghĩa.

\[
\left\lceil\frac{100\,000/480}{25}\right\rceil=9\ \text{khối}
\]

Ghi rõ đây là ước tính theo tải trung bình khi băm đều, gồm một thùng chính và tám thùng tràn. Khi đó \(c=8\).

Nếu trang quá chật, ưu tiên giữ hai đường tìm và công thức gắn với 98345. Có thể chuyển phần tăng trưởng sang trang bổ sung được đề xuất ở mục 4.

### 3.3. `lec12-s04-03` — Cho sinh viên chứng kiến lần tách đầu tiên

**Vấn đề.** Trang giới thiệu băm mở rộng bằng trạng thái sau Mozart. Chính thao tác thú vị nhất, từ một thùng thành hai thùng, đang bị bỏ qua.

Bảng mã lại liệt kê khoa, còn hình sử dụng tên người. Sinh viên phải tự nhớ quan hệ giữa hai loại thông tin.

**Đề xuất hình gồm hai trạng thái đặt cạnh nhau.**

**Bên trái — Trước Mozart**

- Bảng có một mục, ghi \(g=0\).
- Một thùng có hai ô đã đầy.
- Srinivasan ghi `1111`, Wu ghi `1010`.
- Mozart ghi `0011`, đứng ngoài thùng, có nhãn `sắp chèn`.

**Bên phải — Sau Mozart**

- Bảng có hai mục `0` và `1`, ghi \(g=1\).
- Thùng `0` chứa Mozart và một ô trống.
- Thùng `1` chứa Srinivasan và Wu.
- Đóng khung bit đầu tiên của cả ba mã.

Dòng chính nên diễn đạt cơ chế:

> Thùng đầy. Dùng thêm một bit để chia các bản ghi thành hai nhóm.

Có thể thay bảng năm khoa bằng nhãn ngắn dưới từng bản ghi trên hình, rồi đưa mã của những người tiếp theo vào `lec12-s04-06`.

Sinh viên khi ấy nhìn thấy cả nguyên nhân, thao tác và kết quả của lần tách đầu tiên.

### 3.4. `lec12-s04-04` — Làm cho công thức trở thành kết quả của việc đếm

**Đây là trang cần sửa nhiều nhất về mặt khái niệm.**

Hiện tại, \(g_j\) được giới thiệu bằng tên gọi “độ sâu cục bộ”. Tên gọi chưa cho biết đại lượng này đo điều gì. Câu “Ít bit chung, nhiều mục trỏ tới” cũng chưa nói rõ bit chung của những đối tượng nào.

Ngoài ra, trang dùng kết quả sau khi chèn Einstein, trong khi sinh viên đến `lec12-s04-06` mới thấy thao tác chèn Einstein.

**Đề xuất dùng hình trạng thái sau Einstein ngay trên trang định nghĩa.**

Bảng địa chỉ gồm bốn hàng:

- `00` và `01` cùng trỏ tới `[Mozart]`.
- `10` trỏ tới `[Wu, Einstein]`.
- `11` trỏ tới `[Srinivasan]`.

Đặt nhãn \(g=2\) trên bảng. Trên thùng Mozart ghi \(g_j=1\). Hai thùng còn lại ghi \(g_j=2\).

Tại hai hàng `00`, `01`, đóng khung bit đầu `0` và gạch chân bit cuối có thể thay đổi. Dùng một dấu ngoặc gom hai hàng, ghi `1 bit tự do`.

**Mặt trang nên định nghĩa bằng vai trò:**

- \(g\) là số bit dùng để tra bảng.
- \(g_j\) là số bit đầu xác định thùng \(j\).

Sau đó mới đưa công thức:

\[
\underbrace{2^{g-g_j}}_{\text{số mục cùng trỏ}}
=\underbrace{2^{2-1}}_{\text{thùng Mozart}}
=2
\]

Câu trực quan nên là:

> Mỗi bit còn tự do làm số địa chỉ cùng trỏ tăng gấp đôi.

Hình này giải thích được đồng thời bốn điều:

- Vì sao bảng có bốn mục nhưng chỉ có ba thùng.
- Vì sao phải lấy hiệu hai độ sâu.
- Vì sao công thức có cơ số hai.
- Vì sao các địa chỉ cùng tiền tố nằm liên tiếp khi bảng được sắp theo thứ tự nhị phân.

Giữ màu tím cho \(g\), xanh cho \(g_j\) như storyboard chung. Dùng đường viền và gạch chân để phân biệt bit cố định và bit tự do, tránh gán thêm ý nghĩa cho hai màu này.

### 3.5. `lec12-s04-05` — Để sơ đồ thực sự chạy được

**Vấn đề.** Sơ đồ sáu bước là lựa chọn phù hợp, nhưng ô “kiểm luật dừng” chưa đủ thông tin để sinh viên quyết định đi theo nhánh nào. Hai câu trên mặt trang cũng dễ khiến người học hiểu rằng cứ hai độ sâu bằng nhau là phải nhân đôi, kể cả khi thùng còn chỗ.

**Đề xuất tổ chức sơ đồ theo các quyết định sau:**

1. **Tra bảng và đọc thùng.** Lấy \(g\) bit đầu rồi theo con trỏ.
2. **Còn chỗ?** Nếu có, chèn và kết thúc.
3. **Còn phân biệt được?** Nếu toàn bộ bản ghi cũ và mới có cùng giá trị băm 32 bit, hoặc đã dùng hết 32 bit, nối thùng tràn, chèn và kết thúc.
4. **Thùng chỉ có một địa chỉ?** Nếu \(g_j=g\), nhân đôi bảng và tăng \(g\). Nếu \(g_j<g\), đi thẳng đến bước tách.
5. **Tách thùng.** Chia con trỏ và bản ghi theo bit kế tiếp, tăng độ sâu cục bộ của cả hai thùng.
6. **Thử lại.** Vẽ đường quay về bước đầu với chính bản ghi đang chờ chèn.

Hai nhánh kết thúc nên có ký hiệu dừng rõ ràng.

**Chi tiết quan trọng nhất cần bổ sung vào hình:** đặt cạnh hai thao tác hai hình nhỏ.

- *Nhân đôi bảng:* Một mục `1` trở thành hai mục `10`, `11` cùng trỏ tới thùng cũ. Nội dung thùng giữ nguyên.
- *Tách thùng:* Hai mục `10`, `11` chuyển sang hai thùng riêng. Các bản ghi được chia theo bit thứ hai.

Khi đặt hai hình cạnh nhau, sinh viên sẽ hiểu nhân đôi tạo thêm địa chỉ, còn tách tạo thêm nơi chứa dữ liệu.

### 3.6. `lec12-s04-06` — Cho thấy phần cấu trúc thay đổi sau mỗi thao tác

**Vấn đề.** Bảng hiện tại ghi kết quả đúng nhưng gộp nhiều trạng thái trung gian vào một ô. Đặc biệt, cột \(g_j,g\) có lúc ghi hai độ sâu, có lúc lại ghi “còn chỗ”.

**Đề xuất giữ ba hàng Einstein, El Said, Gold**, thay các cột bằng thông tin nhất quán:

- Bản ghi và mã băm.
- Thùng đích trước khi chèn.
- Sức chứa hiện tại.
- Hai độ sâu trước khi thao tác.
- Quyết định và trạng thái sau.

Điểm đáng khai thác nhất là **El Said cũng có \(g_j=g=2\)**, nhưng được chèn thẳng vì thùng còn chỗ. Đây là phản ví dụ rất tốt cho cách học thuộc điều kiện nhân đôi.

Với Einstein, nên minh họa riêng ba thời điểm bằng ba hình thu nhỏ:

1. **Trước khi chèn:** `1` trỏ tới `[Srinivasan, Wu]`, Einstein đang chờ.
2. **Sau nhân đôi:** `10`, `11` vẫn cùng trỏ tới `[Srinivasan, Wu]`.
3. **Sau tách và thử lại:** `10` chứa `[Wu, Einstein]`, `11` chứa `[Srinivasan]`.

Ở hàng Gold, làm nổi bật bit thứ ba:

- Einstein `10[0]1`.
- Gold `10[0]1`.
- Wu `10[1]0`.

Sinh viên có thể tự đọc ra lý do Wu tách khỏi Einstein và Gold.

### 3.7. `lec12-s04-07` — Giữ câu hỏi Katz, tăng giá trị chẩn đoán

Đây là trang dự đoán tốt nhất của mạch. Bốn phương án phản ánh những nhầm lẫn thực tế, nên giữ nguyên cấu trúc câu hỏi và lời giải ở trang kế tiếp.

**Đề xuất chỉnh hình:**

- Đặt Katz `1111` bên ngoài bảng như một bản ghi đang chờ.
- Ghi rõ sức chứa mỗi thùng là hai.
- Hiện đủ các ô trống trong từng thùng.
- Đặt hai mục `110`, `111` ngang hàng với thùng `[Srinivasan, El Said]`.
- Giữ nhãn \(g=3\) và \(g_j=2\) dễ đọc, không tô sẵn đường giải.

Có thể thay câu hỏi chung bằng:

> Chèn Katz `1111`. Thùng nào được chọn? Có cần thêm địa chỉ?

Sau đó giữ bốn phương án hiện có.

Cách hỏi này buộc sinh viên xác định thùng đích trước khi chọn thao tác, giúp phân biệt lỗi tra cứu với lỗi áp dụng quy tắc tách.

### 3.8. `lec12-s04-08` — Giải thích tại sao không cần nhân đôi

**Vấn đề.** Lời giải hiện tại đúng về toán, nhưng “vì \(g_j<g\)” vẫn có thể chỉ là quy tắc được học thuộc.

**Đề xuất thay trọng tâm lời giải bằng:**

> Hai địa chỉ `110`, `111` đã có sẵn. Chỉ cần chia thùng theo bit thứ ba.

Giữ công thức so sánh độ sâu bên cạnh lời giải.

**Hình dự kiến nên giữ nguyên vị trí các mục của trang trước**, chỉ thay đổi vùng đang xét:

- `110` nhận El Said `11[0]0`.
- `111` nhận Srinivasan `11[1]1` và Katz `11[1]1`.
- Hai thùng mới đều có độ sâu cục bộ bằng ba.
- Các vùng còn lại giữ nguyên và giảm độ nổi bật.

Trước khi kiểm tra Mozart, nên kiểm tra chính thùng vừa tách:

\[
\text{Trước tách}\quad 2^{3-2}=2
\]

\[
\text{Sau tách}\quad 2^{3-3}=1
\quad\text{mục mỗi thùng}
\]

Sau đó dùng Mozart để kiểm tra một thùng không bị tác động:

\[
2^{3-1}=4
\]

Như vậy, sinh viên nhìn thấy công thức dự đoán được cả sự thay đổi lẫn phần giữ nguyên của cấu trúc.

### 3.9. `lec12-s04-09` — Chứng minh điều gì và dùng kết quả để làm gì?

**Vấn đề.** Trang hiện tại yêu cầu sinh viên theo dõi I1–I3 trong khi I1 và I3 chưa được phát biểu, còn I2 mới xuất hiện dưới dạng số lượng. Tên mã bất biến đang thay thế cho nội dung cần hiểu.

Theo Định nghĩa 12.27 và Mệnh đề 12.29 trong `ghi-chu.md`, cần làm rõ ba điều sau trên mặt trang hoặc trên hình của `lec12-s04-04`:

- **I1:** Độ sâu của thùng không vượt độ sâu của bảng.
- **I2:** Đúng các mục cùng tiền tố của thùng trỏ đến thùng đó, tạo thành một nhóm liên tiếp.
- **I3:** Mọi bản ghi trong thùng có giá trị băm bắt đầu bằng tiền tố của thùng.

**Đề xuất mở đầu bằng một câu hỏi cụ thể:**

> Sau nhiều lần nhân đôi và tách, vì sao vẫn tìm được Mozart?

Dùng hình thu nhỏ sau Katz:

- Music có mã `0011`.
- Bảng sử dụng ba bit nên chọn mục `001`.
- Mục `001` thuộc nhóm `000`, `001`, `010`, `011`.
- Cả bốn mục cùng trỏ tới thùng Mozart.

Từ đường tìm này, sinh viên có thể kể lại lập luận chứng minh bằng lời:

> Bản ghi mang tiền tố của thùng. Mọi địa chỉ bắt đầu bằng tiền tố ấy đều dẫn về thùng đó. Vì vậy, tra theo các bit đầu sẽ tìm đúng nơi chứa bản ghi.

Bảng chứng minh bằng quy nạp nên giữ, nhưng diễn đạt rõ hơn tác dụng của từng thao tác:

- **Khởi tạo:** Một mục, một thùng rỗng, chưa dùng bit nào.
- **Chèn:** Bản ghi mới khớp tiền tố của thùng.
- **Nhân đôi:** Mỗi địa chỉ được thay bằng hai địa chỉ cùng trỏ về thùng cũ.
- **Tách:** Chia cả địa chỉ và bản ghi theo cùng một bit.

Cuối trang cần trả lời câu hỏi mở đầu của mạch:

> Khi bảng địa chỉ nằm trong bộ nhớ và thùng không tràn, tra cứu chỉ đọc một khối đĩa.

Đây là kết luận có điều kiện của Mệnh đề 12.30. Không cần đưa toàn bộ bảng chi phí của mệnh đề lên trang.

---

## 4. Đề xuất điều chỉnh nhịp của cả mạch

### 4.1. Ưu tiên dùng một trang dự phòng cho thao tác nhân đôi và tách

Storyboard chung hiện có 53 trang giảng trên trần 55. Nếu được sử dụng một trang dự phòng, tôi đề xuất đặt trang mới giữa `lec12-s04-04` và `lec12-s04-05`, chẳng hạn `lec12-s04-04b`.

**Tiêu đề đề xuất:** *Khi nào cần thêm địa chỉ?*

Hình chia thành hai nửa, sử dụng chung một thùng đầy.

**Nửa trái — Chỉ có một địa chỉ**

- \(g=1,\ g_j=1\).
- Thùng `[Srinivasan, Wu]` chỉ nhận mục `1`.
- Muốn tách thành hai thùng, cần tạo hai địa chỉ `10` và `11`.
- Minh họa nhân đôi trước, tách sau.

**Nửa phải — Đã có hai địa chỉ**

- \(g=3,\ g_j=2\).
- Thùng `[Srinivasan, El Said]` nhận `110` và `111`.
- Có thể phân hai địa chỉ cho hai thùng ngay.

Không cần đưa Katz lên hình này để giữ câu hỏi dự đoán ở `lec12-s04-07`.

Câu kết:

> Muốn tách một thùng, cần ít nhất hai địa chỉ đang trỏ tới nó.

Đây là cầu nối quan trọng giữa công thức và thuật toán:

\[
g_j=g \implies 2^{g-g_j}=1
\]

\[
g_j<g \implies 2^{g-g_j}\ge 2
\]

Sau trang này, sinh viên có thể tự suy ra điều kiện nhân đôi. Sơ đồ ở `lec12-s04-05` sẽ dễ đọc hơn đáng kể.

Nếu giữ nguyên chín trang, nên đưa hai hình đối chiếu này vào `lec12-s04-05` và rút ngắn phần đầu vào, đầu ra.

### 4.2. Duy trì một ngôn ngữ hình ảnh xuyên suốt

Áp dụng cho `lec12-s04-03` đến `lec12-s04-09`:

- Bảng địa chỉ luôn ở bên trái, các thùng dữ liệu ở bên phải.
- Bảng địa chỉ có nhãn `Bộ nhớ`, thùng dữ liệu có nhãn `Đĩa`.
- Thùng luôn có hai ô, kể cả khi chỉ chứa một bản ghi.
- \(g\) giữ màu tím và \(g_j\) giữ màu xanh theo quy ước chung.
- Bit quyết định lần tách được đóng khung.
- Bản ghi đang chờ chèn có viền nét đứt.
- Cấu trúc vừa thay đổi có viền đậm, các phần giữ nguyên nằm ở vị trí cũ.

Vì deck không dùng fragment, các trạng thái trước và sau nên được đặt cạnh nhau hoặc xuất hiện trên hai trang kế tiếp với cùng bố cục.

### 4.3. Thêm một trường hợp giới hạn để khép lại ý đồ

`lec12-s04-05` có bước kiểm luật dừng, nhưng toàn bộ ví dụ đến Katz đều chưa đi vào nhánh này.

Có thể bổ sung một ô nhỏ ở `lec12-s04-09` hoặc trang dự phòng còn lại:

> Nếu chèn thêm Brandt cùng khoa Comp. Sci. thì sao?

Thùng `111` đã chứa Srinivasan và Katz. Cả ba bản ghi có cùng giá trị băm 32 bit vì cùng giá trị khóa khoa. Dùng thêm bit cũng không thể phân biệt chúng, nên cần thùng tràn.

Đây là trường hợp có sẵn trong Ví dụ 12.18. Nó giúp sinh viên hiểu đồng thời ba điều:

- Lý do thuật toán phải có luật dừng.
- Giới hạn của việc tách thùng.
- Điều kiện để tra cứu chỉ cần đọc một khối.

Cần ghi rõ ba giá trị băm trùng đủ 32 bit. Việc chỉ nhìn thấy bốn bit đầu giống nhau chưa đủ để kết luận phải dừng.

## 5. Kiểm tra khả năng tự kể lại sau khi sửa

Tôi đề xuất dùng năm câu hỏi sau để nghiệm thu storyboard trước khi dựng trang:

1. **`lec12-s04-01`:** Vì sao thùng 4 còn trống mà tìm 98345 vẫn cần đọc hai khối?
2. **`lec12-s04-03`, `lec12-s04-04`:** Vì sao bảng có bốn mục nhưng chỉ cần ba thùng sau khi chèn Einstein?
3. **`lec12-s04-05`, `lec12-s04-06`:** Vì sao Einstein và El Said đều gặp trường hợp hai độ sâu bằng nhau nhưng chỉ Einstein làm bảng nhân đôi?
4. **`lec12-s04-07`, `lec12-s04-08`:** Nếu che công thức so sánh hai độ sâu, sinh viên có nhìn hình và giải thích được vì sao Katz chỉ cần tách thùng không?
5. **`lec12-s04-09`:** Sau tất cả các thay đổi, sinh viên có tự lần đường tìm Mozart và nêu được điều kiện để chỉ đọc một khối đĩa không?

Nếu trả lời được cả năm câu chỉ bằng mặt trang và hình, sinh viên đã hiểu cơ chế ở mức có thể áp dụng cho một ví dụ mới.

## 6. Chấm điểm storyboard hiện tại

Điểm dưới đây đánh giá bản storyboard hiện có, trước khi áp dụng các đề xuất. Phần trực quan hóa được đánh giá dựa trên mô tả hình dự kiến vì chưa có trang chiếu hoàn chỉnh.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |

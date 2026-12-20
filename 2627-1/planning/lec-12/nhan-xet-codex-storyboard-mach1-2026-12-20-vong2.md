# Nhận xét của Codex: storyboard mạch 1 "— Mở đầu", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach1-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,5; Trực quan hóa 4,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 6,5 (mạch mở đầu: điều kiện dừng không xét Hiểu trực quan thuật toán, Trực quan hóa). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard Bài 12 — Mạch 1: Mở đầu

*Đánh giá bản sau chỉnh sửa, đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md`.*

## 1. Kể lại như sinh viên

Phần này chỉ sử dụng nội dung dự kiến xuất hiện trên mặt trang của năm trang chiếu. Mạch 1 không có hình minh họa dự kiến.

### 1.1. Ý đồ của phần này

Em cần tìm bản ghi trong một bảng đăng ký học có 400 khối dữ liệu nằm ngoài bộ nhớ. Mỗi giây có 100 truy vấn, nhưng nếu quét bảng cho từng truy vấn thì tổng thời gian cần đến 4,4 giây. Bài học sẽ đi từ cách tính thời gian đọc dữ liệu đến cách dùng cấu trúc phụ để tìm đúng khối cần đọc, rồi lựa chọn cấu trúc phù hợp với từng loại truy vấn.

Em kể được ý đồ chung từ `lec12-s01-01`, `lec12-s01-03` và `lec12-s01-05`. Tuy nhiên, mỗi truy vấn cụ thể tìm gì và vì sao chỉ cần đọc vài khối là đủ **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### 1.2. Các phương pháp và thuật toán

#### Quét bảng — `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-05`

- **Ý tưởng.** Đọc cả bảng để tìm bản ghi cần thiết.
- **Cách chạy.** Em hình dung là lần lượt đọc dữ liệu, kiểm tra các bản ghi và lấy những bản ghi cần tìm.
- **Vì sao tìm được.** Nếu kiểm tra toàn bộ bảng thì sẽ không bỏ sót bản ghi.
- **Hạn chế.** Có thể phải đọc cả 400 khối dù chỉ cần tìm một bản ghi.

Các khối được đọc theo thứ tự nào, cần định vị bao nhiêu lần và khi nào có thể dừng sớm **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Tìm nhị phân — `lec12-s01-02`, `lec12-s01-03`

- **Ý tưởng.** So sánh với phần tử giữa để loại bỏ một nửa phạm vi tìm kiếm.
- **Cách chạy.** Chọn phần tử giữa, so sánh, bỏ một nửa rồi tiếp tục trên phần còn lại.
- **Điểm khác quét bảng.** Có thể loại bỏ nhiều phần tử sau mỗi lần so sánh.

Em chưa biết phải bỏ nửa nào và vì sao chắc chắn không bỏ mất phần tử cần tìm. Điều kiện dữ liệu đã sắp xếp, cách áp dụng thao tác này cho các khối trên đĩa và lý do ít lần so sánh có thể giúp giảm thời gian đọc **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng chung của chỉ mục.** Dùng một cấu trúc phụ để biết bản ghi cần tìm nằm ở khối nào.
- **Cách chạy em hình dung được.** Tra cấu trúc phụ, xác định khối, đọc khối rồi lấy bản ghi.
- **Vì sao có ích.** Có thể bỏ qua những khối không liên quan.

Em biết B+-Tree hỗ trợ tra cứu điểm, tra cứu khoảng và chèn. Tuy nhiên, cách cây chỉ đường, cách tìm một khoảng, cách chèn, vì sao chiều cao quan trọng và điểm khác tìm nhị phân **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng.** Dùng khóa để xác định thùng cần tìm.
- **Cách chạy em hình dung được.** Lấy khóa, đưa qua hàm băm, nhận số hiệu thùng rồi tìm trong thùng đó.
- **Vì sao có ích.** Nếu bản ghi được đặt vào đúng thùng theo cùng quy tắc thì chỉ cần tìm trong phạm vi nhỏ hơn.

Cách chèn khi thùng đầy, sự khác nhau giữa băm tĩnh và băm mở rộng, điều phải giữ đúng khi cấu trúc thay đổi và lợi thế so với B+-Tree **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết bitmap được dùng để trả lời truy vấn và có thể tính chi phí.

Bitmap biểu diễn thông tin gì, cách tìm các bản ghi thỏa điều kiện, vì sao cách đó có ích và điểm khác chỉ mục băm **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Chỉ mục đảo và danh sách đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết có hai tên gọi là chỉ mục đảo và danh sách đảo.

Quan hệ giữa hai khái niệm, loại truy vấn cần chúng, cách kết hợp các danh sách để tìm kết quả và điểm khác bitmap **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### 1.3. Các công thức và đại lượng chính

#### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\text{ ms},\qquad t_S=4\text{ ms}
\]

- \(t_T\) là thời gian truyền một khối.
- \(t_S\) là thời gian định vị.
- Một lần định vị tốn thời gian bằng 40 lần truyền một khối.

Em biết hai đại lượng này sẽ được dùng để tính thời gian tìm kiếm. Khi nào cần định vị lại, cách đếm hai loại thao tác và cách kết hợp chúng **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Hàm băm — `lec12-s01-02`

\[
h(v)
\]

- \(v\) là giá trị khóa.
- \(h\) là hàm băm.
- Kết quả cho biết thùng tương ứng với khóa, giúp xác định nơi cần tìm.

Cách tính một giá trị cụ thể và cách xử lý khi nhiều khóa cùng vào một thùng **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số lần so sánh của tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2s\rfloor+1
\]

- \(s\) là số phần tử đang xét.
- Em lấy logarit cơ số hai của số phần tử, làm tròn xuống rồi cộng một để được số lần so sánh tối đa.
- Việc mỗi lần bỏ một nửa giúp em hiểu vì sao xuất hiện cơ số hai.

Vì sao phải cộng một, khi áp dụng trên đĩa thì phần tử là bản ghi hay khối, và cách chuyển số lần so sánh thành thời gian đọc **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Kích thước bảng — `lec12-s01-02`

\[
f_r=\frac{n_r}{b_r}
\]

- \(n_r\) là tổng số bản ghi.
- \(b_r\) là tổng số khối.
- Chia số bản ghi cho số khối, em được số bản ghi trung bình trong một khối.

Với bảng `takes`, 10.000 bản ghi chia cho 400 khối được 25 bản ghi mỗi khối. Biết tổng số bản ghi và số bản ghi mỗi khối, em cũng có thể tính ngược lại số khối cần đọc.

Cách tính khi khối cuối chưa đầy và việc có được dùng công thức trên cho mọi bảng hay không **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Chi phí của 100 truy vấn — `lec12-s01-05`

\[
100\cdot44=4\,400\text{ ms}
\]

- 100 là số truy vấn đến trong một giây.
- 44 ms là thời gian một lượt quét.
- 4.400 ms là tổng thời gian cần cho 100 lượt quét.

Em đổi kết quả thành 4,4 giây và nhận thấy nếu xử lý lần lượt thì không kịp đáp ứng lượng truy vấn đến trong một giây.

Nguồn gốc của 44 ms, giả thiết về tài nguyên đĩa và việc mọi truy vấn có thực sự phải quét hết bảng hay không **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

---

## 2. Đánh giá chung sau chỉnh sửa

**Bản mới tiến bộ rõ nhất ở `lec12-s01-02`. Khoảng trống quan trọng nhất vẫn nằm ở `lec12-s01-05`.**

So với lần trước, sinh viên đã có thể kể lại thao tác cơ bản của tìm nhị phân, hiểu quan hệ giữa ba đại lượng kích thước bảng và nhận ra `takes` là bảng đăng ký học. Những thay đổi này thực sự giúp người học.

Tuy nhiên, sinh viên vẫn phải tự nối bốn dữ kiện nằm cách nhau trên hai trang.

- `lec12-s01-02` cho biết có 400 khối.
- `lec12-s01-02` cho biết định vị mất 4 ms và truyền một khối mất 0,1 ms.
- `lec12-s01-05` đưa ra kết quả 44 ms.
- `lec12-s01-05` đưa ra tổng thời gian 4.400 ms.

Mắt xích còn thiếu là **vì sao đọc 400 khối chỉ cần định vị một lần**. Đây chính là kiến thức khiến sinh viên hiểu được ý nghĩa của mô hình chi phí I/O.

Storyboard chung đã xác định mạch mở đầu có năm trang, tám phút, giữ khung NT11 và không có hình. Hai trang dự phòng cũng đã được sử dụng ở các mạch khác. Vì vậy, các đề xuất dưới đây ưu tiên sửa câu chữ, cách đặt số liệu và công thức trong năm trang hiện hành.

## 3. Đối chiếu với nhận xét lần trước

### 3.1. Những đề xuất đã được thực hiện tốt

#### `lec12-s01-01` — Giữ luận điểm một dòng

**Mức độ thực hiện tốt.**

Câu “Một cấu trúc phụ chỉ ra khối chứa bản ghi cần tìm, để khỏi đọc cả bảng” vẫn là một câu mở đầu dễ hiểu. Sinh viên chưa biết B+-Tree hay bitmap vẫn có thể hình dung mục đích chung của bài học.

Nên giữ ưu điểm này.

#### `lec12-s01-02` — Gắn ký hiệu với ví dụ `takes`

**Mức độ thực hiện khá tốt.**

Bản mới đã đưa đồng thời ba số liệu 10.000 bản ghi, 25 bản ghi mỗi khối và 400 khối lên mặt trang. Sinh viên có thể kiểm tra quan hệ giữa các đại lượng ngay khi gặp ký hiệu.

Đây là cải thiện thiết thực so với lần trước. Tuy nhiên, công thức tổng quát đang có vấn đề về phạm vi áp dụng, cần sửa như phân tích ở mục 4.2.

#### `lec12-s01-02` — Nhắc thuật toán bằng thao tác

**Mức độ thực hiện khá tốt.**

Hai cách diễn đạt mới đều có ích.

- “khóa \(v\) vào thùng \(h(v)\)” giúp người học nhận ra đầu vào và kết quả của hàm băm.
- “so phần tử giữa, bỏ nửa” giúp người học hình dung một vòng tìm nhị phân.

Việc bỏ \(n_B\) khỏi trang này cũng hợp lý vì sinh viên chưa cần biết tổng số thùng. Giữ từ “tối đa” trước cận số lần so sánh là chính xác.

Điểm còn thiếu là điều kiện dãy đã được sắp xếp.

#### `lec12-s01-03` — Làm rõ mục tiêu học tập

**Mức độ thực hiện khá.**

Mục tiêu 1 đã nêu rõ hai thành phần cần đếm. Mục tiêu 2 giữ được tra cứu điểm, khoảng và chèn. Mục tiêu 5 đã thể hiện tinh thần lựa chọn cấu trúc có điều kiện.

Đặc biệt, việc yêu cầu sinh viên nhận ra khi nào lựa chọn thất bại phù hợp với phần tổng kết của bài.

Hai mục tiêu 3 và 4 vẫn còn trừu tượng. So với mục tiêu trong ghi chú, sinh viên chưa biết bất biến thuộc đối tượng nào và danh sách đảo dùng để giải quyết truy vấn gì.

### 3.2. Những đề xuất mới được thực hiện một phần

#### `lec12-s01-05` — Làm rõ tình huống đăng ký học

**Mức độ thực hiện một phần.**

Tên “bảng đăng ký học” đã xuất hiện trên mặt trang. Đây là một sửa đổi nhỏ nhưng có giá trị vì `takes` đứng riêng rất khó gợi tình huống cho sinh viên.

Phép nhân 100 với 44 cũng được giữ lại. Tuy nhiên, ba thông tin quan trọng của đề xuất lần trước vẫn thiếu trên mặt trang.

- Mỗi truy vấn tìm một bản ghi theo khóa chính.
- Một đĩa có 1.000 ms thời gian phục vụ trong mỗi giây.
- Trung bình mỗi truy vấn chỉ có 10 ms thời gian đĩa.

Phần mô tả trong ngoặc của storyboard đã giải thích giới hạn tài nguyên, nhưng sinh viên chỉ nhìn thấy câu hỏi trong hộp. Vì vậy, chưa thể coi khoảng trống này đã được khắc phục đầy đủ.

#### `lec12-s01-02`, `lec12-s01-05` — Giải thích nguồn gốc của 44 ms

**Mức độ thực hiện một phần.**

Các thành phần số học đã có đủ. Giả thiết cần thiết để sử dụng chúng vẫn chưa xuất hiện.

Sinh viên có thể tính theo hai cách.

\[
4+400\cdot0{,}1=44\text{ ms}
\]

\[
400\cdot(4+0{,}1)=1\,640\text{ ms}
\]

Cả hai phép tính đều có ý nghĩa trong những tình huống đọc đĩa khác nhau. Chỉ từ mặt trang hiện tại, sinh viên chưa biết vì sao phải chọn cách thứ nhất.

Do đó, nhận định trong storyboard rằng 44 ms tính được từ ba dữ kiện ở trang tiên quyết cần bổ sung điều kiện các khối nằm liền nhau và được đọc tuần tự.

### 3.3. Những đề xuất được chuyển sang mạch khác

Đối chiếu với kế hoạch hình trong `storyboard-chung.md`, một số ý tưởng của lần nhận xét trước đã được bố trí ở vị trí phù hợp hơn.

- **`lec12-s01-02` và `lec12-s02-03`.** Hình so sánh đọc liền nhau với đọc rải rác được đặt ở mạch 2. Hai thanh thời gian 44 ms và 1.640 ms cùng khung phóng phần định vị và truyền sẽ trực tiếp giải quyết khó khăn về mô hình chi phí.
- **`lec12-s01-01` và `lec12-s03-01`.** Ý tưởng minh họa chỉ mục giúp tìm đúng khối được triển khai bằng đường tra cứu cụ thể trên chỉ mục nhiều mức.
- **`lec12-s01-04` và `lec12-s06-03`.** Câu hỏi chọn cấu trúc theo loại truy vấn được thể hiện bằng hình quyết định ở phần tổng kết.
- **`lec12-s01-05` và `lec12-s06-03b`.** Thanh thời gian của 100 truy vấn đã có một trang riêng, so sánh 4.400 ms, 2.050 ms và 820 ms với mốc một giây.

Đây là những quyết định hợp lý về phân bổ nội dung. Riêng `lec12-s01-05` vẫn cần công bố rõ giới hạn một giây để khi gặp lại hình ở `lec12-s06-03b`, sinh viên nhận ra đó là lời giải cho bài toán ban đầu.

### 3.4. Những đề xuất không thực hiện theo quyết định giữ khung NT11

Các đề xuất sau đã được chủ động loại khỏi phương án hiện hành.

- `lec12-s01-01` — thêm hình đường tra cứu trên bìa.
- `lec12-s01-04` — thêm cột câu hỏi và hình nhỏ cho từng cấu trúc.
- `lec12-s01-05` — đưa tình huống lên ngay sau bìa và thêm hình thanh thời gian.
- `lec12-s01-06` — thêm trang minh họa bốn loại chỉ mục.

Tôi không đề nghị mở lại các quyết định này trong vòng sửa hiện tại. Với tám phút mở đầu, việc giữ năm trang là khả thi. Điều cần cải thiện là lượng thông tin sinh viên có thể tự giải thích được trên mỗi trang.

## 4. Những điểm cần sửa, theo mức ưu tiên

### 4.1. Ưu tiên 1 — `lec12-s01-05`: Xác định rõ bài toán và giới hạn tài nguyên

Đây là trang nên sửa đầu tiên.

**Vấn đề thứ nhất là truy vấn chưa cụ thể.**

Theo Tình huống 12.1 trong `ghi-chu.md`, mỗi truy vấn tìm một bản ghi theo khóa chính. Chi tiết này quyết định tính hợp lý của mục tiêu “vài lần đọc”.

Nếu sinh viên muốn tìm tất cả đăng ký của một môn học có hàng nghìn người học, việc phải đọc rất nhiều khối có thể hoàn toàn hợp lý.

Ngoài ra, khóa chính của `takes` là khóa ghép. Một mã sinh viên có thể tương ứng với nhiều đăng ký. Vì vậy, cần tránh dùng riêng mã sinh viên làm ví dụ cho truy vấn tìm một bản ghi duy nhất.

**Vấn đề thứ hai là chưa phân biệt quét hết bảng với quét có thể dừng sớm.**

Theo Thuật toán 12.5 trong ghi chú, khi tìm theo khóa chính, phép quét có thể dừng ngay sau khi tìm thấy bản ghi. Con số 44 ms là chi phí quét hết 400 khối, tương ứng với trường hợp xấu nhất trong mô hình này.

Nếu chỉ ghi “quét tốn 44 ms”, sinh viên dễ hiểu rằng mọi truy vấn đều bắt buộc tốn đúng 44 ms.

**Vấn đề thứ ba là chưa có chuẩn để đánh giá một phương pháp đã đủ nhanh hay chưa.**

Sinh viên cần thấy đồng thời lượng thời gian cần dùng và lượng thời gian thực sự có.

#### Mặt trang đề xuất

> **Bảng đăng ký học `takes` có 400 khối liền nhau.**
>
> Mỗi giây, một đĩa cần phục vụ 100 lượt tra theo khóa chính.
>
> \[
> \underbrace{100\times44\text{ ms}}_{\text{100 lượt quét hết bảng}}
> =4\,400\text{ ms}
> >1\,000\text{ ms}
> \]
>
> **Cấu trúc nào giúp tìm đúng bản ghi bằng vài lần đọc?**

Có thể đặt thêm một dòng công thức hiển thị nếu bố cục còn chỗ.

\[
\frac{1\,000\text{ ms}}{100}=10\text{ ms/truy vấn}
\]

Dòng này cho sinh viên một tiêu chuẩn xuyên suốt bài. Khi gặp một phương pháp mới, sinh viên có thể tự hỏi liệu chi phí trung bình của nó có nằm trong 10 ms thời gian đĩa hay không.

Cần hiểu đây là ngân sách thời gian đĩa trung bình cho khối lượng công việc đã nêu, không phải cam kết mọi truy vấn đều hoàn thành trong 10 ms.

#### Cách trình bày trực quan trong khung hiện hành

Giữ một hộp câu hỏi, chia nội dung thành ba vùng theo chiều dọc.

- Phía trên là dữ kiện bảng và số truy vấn.
- Ở giữa là phép so sánh 4.400 ms với 1.000 ms, đặt hai kết quả cùng cỡ chữ và nhấn đậm dấu lớn hơn.
- Phía dưới là câu hỏi cần giải quyết.

Không cần thêm SVG. Phép so sánh đặt đúng vị trí đã đủ giúp sinh viên nhìn thấy sự quá tải.

### 4.2. Ưu tiên 2 — `lec12-s01-02`: Sửa công thức hệ số khối

Đây là vấn đề về tính chính xác của kiến thức.

Bản hiện tại ghi:

\[
f_r=n_r/b_r.
\]

Theo Định nghĩa 12.2 trong `ghi-chu.md`, \(f_r\) là số bản ghi chứa trong một khối và khi mọi khối trước khối cuối đều đầy thì:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Hai cách diễn đạt chỉ tương đương khi các khối đều đầy và số bản ghi chia hết cho sức chứa mỗi khối.

Chẳng hạn, với 101 bản ghi và mỗi khối chứa được 25 bản ghi, cần năm khối. Lấy 101 chia cho năm được 20,2. Đây là số bản ghi trung bình trên mỗi khối, còn sức chứa vẫn là 25.

Sinh viên rất dễ ghi nhớ sai công thức nếu gặp phép chia hiện tại ngay trong trang quy ước ký hiệu.

#### Đề xuất sửa

Ghi nghĩa ba ký hiệu bằng lời.

> **Ký hiệu** \(n_r\) bản ghi, \(f_r\) bản ghi/khối, \(b_r\) khối.

Ngay dưới đó, thay dòng liệt kê ba giá trị bằng phép tính cụ thể.

\[
\texttt{takes}:\qquad
\frac{\underbrace{10\,000}_{n_r\text{ bản ghi}}}
{\underbrace{25}_{f_r\text{ bản ghi/khối}}}
=
\underbrace{400}_{b_r\text{ khối}}
\]

Phép chia này vừa đúng với dữ liệu của `takes`, vừa giúp sinh viên tự kể được quá trình từ số bản ghi đến số khối phải đọc.

Công thức tổng quát có làm tròn lên có thể để ở phần định nghĩa tệp trên khối hoặc ghi chú bài giảng.

### 4.3. Ưu tiên 3 — `lec12-s01-02`: Bổ sung điều kiện của tìm nhị phân

Câu “so phần tử giữa, bỏ nửa” đã tiến bộ so với bản cũ nhưng vẫn thiếu căn cứ để loại bỏ một nửa.

Một sinh viên mới học có thể hỏi rất đúng rằng nếu phần tử cần tìm nằm trong nửa vừa bỏ thì sao.

Có thể sửa hai ô của hàng này mà vẫn giữ giới hạn sáu chữ mỗi ô.

- Ô kiến thức ghi **“Nhị phân (dãy đã xếp)”**.
- Ô nhắc lại ghi **“So giữa, loại một nửa”**.

Hàng kế tiếp vẫn giữ cận số lần so sánh tối đa.

Nên đặt hai hàng sát nhau, dùng cùng độ thụt đầu dòng hoặc cùng kiểu chữ để sinh viên nhận ra chúng mô tả cùng một thuật toán.

Khi đó, việc đọc từ trên xuống sẽ gợi được ba ý liên tiếp.

1. Dữ liệu có thứ tự.
2. So sánh ở giữa để thu hẹp phạm vi.
3. Số lần so sánh tăng theo logarit.

Tại `lec12-s02-06`, dãy thu hẹp từ 400 khối xuống một khối đã được lên kế hoạch. Không cần đưa toàn bộ dãy đó lên trang tiên quyết.

### 4.4. Ưu tiên 4 — `lec12-s01-03`: Giúp sinh viên phân biệt các cấu trúc qua thao tác

Mục tiêu hiện hành có ưu điểm là đủ động từ, nhưng nhiều động từ chưa giúp người học hình dung bản chất công việc.

Ví dụ, “trả lời truy vấn bằng bitmap, danh sách đảo” vẫn chưa cho biết vì sao bài học cần cả hai.

Có thể cân nhắc cách viết sau, giữ năm dòng và giới hạn 12 âm tiết mỗi dòng.

1. Tính thời gian quét, tìm nhị phân theo lần truyền, định vị.
2. Tra điểm, khoảng, chèn trên B+-Tree, chứng minh cận chiều cao.
3. Tra, chèn trên băm tĩnh, mở rộng, chứng minh bất biến.
4. Kết hợp bitmap, trộn danh sách đảo, tính chi phí truy vấn.
5. Chọn cấu trúc, nêu khi nào lựa chọn mất lợi thế.

Thay đổi có giá trị nhất nằm ở dòng 4. Hai động từ **kết hợp** và **trộn** giúp sinh viên bắt đầu phân biệt hai cách xử lý dữ liệu.

Riêng dòng 3, nếu muốn làm rõ hơn đối tượng của chứng minh, có thể để tên hai loại băm ở mục lục và dùng câu:

> Tra, chèn và chứng minh bất biến bảng địa chỉ băm.

Tuy nhiên, phương án này làm mất tên hai biến thể trong mục tiêu. Tôi ưu tiên giữ dòng 3 hiện tại và giải thích đối tượng của bất biến ngay khi bắt đầu mạch 4.

### 4.5. Ưu tiên 5 — `lec12-s01-01`: Làm cho luận điểm thể hiện được thao tác

Luận điểm hiện tại đã tốt. Có thể cải thiện thêm một bước bằng cách gọi tên chỉ mục và mô tả trình tự sử dụng.

> **Tra chỉ mục để biết cần đọc khối nào, rồi tìm bản ghi trong khối đó.**

Câu này giúp sinh viên hình dung hai thao tác riêng biệt.

1. Tìm địa chỉ khối.
2. Đọc khối để lấy bản ghi.

Sự phân biệt này hữu ích khi sang `lec12-s03-07`, nơi sinh viên phải hiểu vì sao chi phí truy vấn điểm tính cả đường đi trong cây lẫn lần đọc khối chứa bản ghi.

Nếu muốn giữ nguyên lợi ích “khỏi đọc cả bảng” của bản hiện tại, có thể dùng:

> **Chỉ mục cho biết cần đọc khối nào để tìm bản ghi mà không phải quét cả bảng.**

Cả hai phương án đều nằm trong giới hạn độ dài của luận điểm bìa.

### 4.6. `lec12-s01-04`: Giữ mục lục nhưng tăng tính định hướng

Trang này thực hiện tốt nhiệm vụ điều hướng. Tôi đồng ý giữ nguyên tên bảy mục và các liên kết.

Trong giới hạn không thêm cột câu hỏi hay hình, có thể cải thiện bằng cách nhấn đậm phần tên thể hiện nội dung phân biệt giữa các mạch.

- Mô hình **chi phí I/O** và phép chọn.
- Chỉ mục **có thứ tự** và B+-Tree.
- Chỉ mục **băm**.
- **Bitmap Index** và **chỉ mục đảo**.

Phần đọc trước đặt ở chân trang, có khoảng cách rõ với danh sách.

Cách này không bổ sung kiến thức mới nhưng giảm cảm giác phải đọc hai danh sách dài liên tiếp ở `lec12-s01-03` và `lec12-s01-04`.

## 5. Làm cho mạch dẫn dắt trực quan hơn

### 5.1. Nối dữ kiện của `lec12-s01-02` với bài toán của `lec12-s01-05`

Bản hiện tại khiến sinh viên phải nhớ nhiều dữ kiện trong lúc đi qua hai trang mục tiêu và mục lục.

Nên tạo sự liên tục bằng cách dùng cùng một cách gọi và cùng thứ tự đại lượng.

- `lec12-s01-02` giới thiệu bảng đăng ký học `takes`, từ 10.000 bản ghi chia thành 400 khối.
- `lec12-s01-05` nhắc lại đúng bảng đó, bổ sung thông tin 400 khối nằm liền nhau.
- `lec12-s02-03` giải thích một lần định vị và 400 lần truyền tạo thành 44 ms.
- `lec12-s02-06` dùng lại 400 khối để so sánh hai phương pháp tìm kiếm.

Như vậy, mỗi lần gặp lại con số 400, sinh viên có thêm một kiến thức mới về cùng một đối tượng.

### 5.2. Giữ một câu hỏi mở sang mạch 2

`lec12-s01-05` có thể đặt câu hỏi phụ ngắn ngay trên phép tính hoặc ở cuối phần trình bày.

> **Vì sao quét 400 khối mất 44 ms?**

Đây là cách hợp lý để xử lý phần kiến thức chưa được giải thích trong mạch mở đầu.

Sinh viên được biết rõ 44 ms là kết quả cần tìm hiểu ở bước tiếp theo. Điều này tránh cảm giác giảng viên đã đưa ra một kết quả mà người học lẽ ra phải tự suy ra từ bảng ký hiệu.

### 5.3. Duy trì hai ví dụ với hai vai trò khác nhau

Kế hoạch hiện hành ở `lec12-s01-02`, `lec12-s01-05` và `lec12-s02-04` đã phân biệt hai bảng khá tốt.

- Bảng đăng ký học `takes` với 400 khối dùng để đánh giá khả năng phục vụ truy vấn.
- Bảng giảng viên với bốn khối dùng để chạy thuật toán bằng tay.

Tại `lec12-s02-04`, nhãn “bảng giảng viên, 4 khối” trong hình dự kiến là cần thiết. Nên giữ nhãn này để sinh viên nhận ra việc chuyển sang ví dụ nhỏ là có chủ ý.

### 5.4. Hình trực quan cần ưu tiên ở các mạch kế tiếp

Với quyết định giữ mạch 1 không hình, ba hình sau có vai trò đặc biệt quan trọng trong việc hoàn thành những ý mà sinh viên chưa kể lại được.

#### `lec12-s02-03` — Vì sao cùng đọc 400 khối mà thời gian rất khác nhau?

Giữ hai hàng biểu diễn vị trí khối liền nhau và rải rác, hai thanh thời gian cùng tỷ lệ 44 ms và 1.640 ms.

Trong khung phóng của thanh 44 ms, cần phân biệt rõ:

- 4 ms định vị, màu xanh theo `term-b`.
- 40 ms truyền 400 khối, màu nâu theo `term-a`.

Nhãn số lần định vị nên nằm gần đường di chuyển của đầu đọc. Sinh viên cần nhìn thấy nguyên nhân tạo ra khác biệt về thời gian.

#### `lec12-s02-04` — Vì sao đọc ít khối hơn chưa chắc nhanh hơn?

Giữ bốn khối của bảng giảng viên, mỗi khối ba mã, tìm mã 76766.

- Đường quét chạy liên tục qua bốn khối.
- Đường tìm nhị phân đánh số lượt đọc khối 2, 3, 4.
- Đánh dấu bản ghi 76766 bằng viền đậm.

Cần giữ việc chưa công bố thời gian trên hình để sinh viên tự dự đoán trước khi xem lời giải.

#### `lec12-s06-03b` — Phương pháp nào đáp ứng được 100 truy vấn mỗi giây?

Giữ ba thanh cùng tỷ lệ như kế hoạch hiện hành.

- Quét hết bảng mất 4.400 ms.
- B+-Tree với bộ đệm rỗng mất 2.050 ms.
- B+-Tree với ba mức trên trong bộ đệm mất 820 ms.

Vạch 1.000 ms nên xuyên qua cả ba thanh. Phần vượt ngưỡng có thể dùng gạch chéo, phần nằm trong ngưỡng giữ nền đơn giản.

Nếu mốc 1.000 ms đã xuất hiện ở `lec12-s01-05`, sinh viên sẽ tự nhận ra ngay phương án thứ ba đáp ứng được yêu cầu trong mô hình đang xét.

## 6. Cân bằng trực giác, toán học và chứng minh

### `lec12-s01-02`

Nên ưu tiên ba quan hệ sinh viên có thể diễn giải thành thao tác.

- Chia 10.000 bản ghi thành các khối chứa 25 bản ghi, được 400 khối.
- Một lần định vị tốn thời gian bằng 40 lần truyền khối.
- Mỗi lần so sánh trong tìm nhị phân loại được khoảng một nửa phạm vi tìm kiếm nhờ dữ liệu đã sắp xếp.

Ba quan hệ này tạo nền cho cả mạch chi phí I/O. Chưa cần chứng minh cận logarit tại đây.

### `lec12-s01-03`

Việc giữ mục tiêu chứng minh cận chiều cao và bất biến là phù hợp với tính chất môn học.

Tuy nhiên, sinh viên cần hiểu về sau mình chứng minh chúng để làm gì. Hai câu hỏi nên xuất hiện khi bắt đầu các mạch tương ứng.

- `lec12-s03-00` — Khi bảng lớn lên, điều gì bảo đảm đường tìm kiếm vẫn ngắn?
- `lec12-s04-00` — Sau khi tách một thùng, làm sao biết các bản ghi cũ vẫn tìm được?

Hai câu hỏi này tạo động cơ cho chứng minh mà không làm tăng tải kiến thức ở mạch mở đầu.

### `lec12-s01-05`

Phép so sánh 4.400 ms với 1.000 ms có giá trị sư phạm rất cao. Phép chia 1.000 ms cho 100 truy vấn còn giúp sinh viên chuyển từ nhận biết vấn đề sang xác định yêu cầu của thuật toán.

Sau khi hiểu hai con số này, sinh viên đã có căn cứ để đánh giá các kết quả xuất hiện ở những mạch sau.

## 7. Kết luận và thứ tự sửa đề nghị

Bản sau chỉnh sửa **đã cải thiện đáng kể phần tiên quyết và quan hệ giữa ký hiệu với ví dụ**. Việc giữ nguyên khung năm trang cũng phù hợp với vai trò giới thiệu của mạch.

Tôi đề nghị thực hiện năm sửa đổi theo thứ tự sau.

1. **`lec12-s01-05`** — Nêu truy vấn theo khóa chính, giới hạn 1.000 ms và trường hợp quét hết bảng.
2. **`lec12-s01-02`** — Thay công thức \(f_r=n_r/b_r\) bằng phép chia cụ thể của `takes`, tránh khái quát sai hệ số khối.
3. **`lec12-s01-02`** — Bổ sung điều kiện dãy đã sắp xếp cho tìm nhị phân.
4. **`lec12-s01-03`** — Dùng các động từ thể hiện thao tác đặc trưng của bitmap và danh sách đảo.
5. **`lec12-s01-01`, `lec12-s01-05`** — Làm rõ trình tự tra chỉ mục, đọc khối và câu hỏi chuyển sang mô hình chi phí.

Sau các sửa đổi này, kỳ vọng hợp lý là sinh viên có thể tự kể lại sau tám phút:

> Bảng đăng ký học có 10.000 bản ghi nằm trong 400 khối. Mỗi giây cần tìm 100 bản ghi theo khóa chính, nên trung bình mỗi lượt chỉ có 10 ms thời gian đĩa. Quét hết bảng mất 44 ms vì phải định vị rồi truyền toàn bộ 400 khối. Em cần tìm cách biết trước khối nào đáng đọc và tính xem cách đó có đủ nhanh hay không. Tùy loại truy vấn, em sẽ chọn cấu trúc phù hợp.

Đó là kết quả học tập đủ rõ cho một mạch mở đầu. Các bước chi tiết của thuật toán và chứng minh tính đúng đã có vị trí triển khai ở các mạch chuyên môn.

## 8. Chấm điểm bản sau chỉnh sửa

Điểm dưới đây đánh giá năm trang hiện tại, trước khi áp dụng các đề xuất mới. Hai tiêu chí trực quan được tác giả miễn trong điều kiện dừng của vòng rà soát vẫn được chấm theo yêu cầu đánh giá lần này. Các hình dự kiến ở mạch sau không được tính vào điểm trực quan hóa của mạch 1.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

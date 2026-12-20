# Nhận xét của Codex: storyboard mạch 1 "— Mở đầu", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,5; Trực quan hóa 4,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 5,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo đánh giá storyboard Bài 12 — Mạch 1: Mở đầu

## 1. Kể lại như sinh viên

*Phần này chỉ dựa trên nội dung dự kiến xuất hiện trên mặt trang của năm trang chiếu. Mạch 1 chưa có hình minh họa dự kiến.*

### 1.1. Ý đồ của phần này

Em cần tìm những bản ghi thỏa mãn điều kiện trong một bảng dữ liệu gồm 400 khối. Mỗi giây có 100 truy vấn, trong khi mỗi lần quét bảng mất 44 ms, nên nếu thực hiện lần lượt thì phải mất 4,4 giây mới xử lý xong lượng truy vấn của một giây. Bài học sẽ đi từ cách tính thời gian đọc dữ liệu đến cách sử dụng các cấu trúc phụ giúp tìm bản ghi nhanh hơn và lựa chọn cấu trúc phù hợp với từng loại truy vấn.

*Có thể ghép lại ý đồ này từ `lec12-s01-01`, `lec12-s01-03` và `lec12-s01-05`. Tuy nhiên, em phải đọc đến trang cuối mới hiểu vì sao cần học bài này.*

### 1.2. Các phương pháp và thuật toán

#### Quét bảng — `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-05`

- **Ý tưởng:** Đọc cả bảng để tìm những bản ghi cần thiết.
- **Cách chạy:** Đọc dữ liệu trong bảng, kiểm tra từng bản ghi và lấy những bản ghi thỏa điều kiện.
- **Vì sao giải được bài toán:** Khi đã kiểm tra toàn bộ bảng thì không bỏ sót bản ghi cần tìm.
- **Hạn chế:** Phải đọc cả 400 khối dù có thể chỉ cần một bản ghi.

Cách các khối được đọc liên tiếp, số lần định vị và trường hợp có thể dừng sớm **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Tìm nhị phân — `lec12-s01-02`, `lec12-s01-03`

Em biết phương pháp này có giới hạn về số lần so sánh và sẽ được dùng để tính thời gian tìm kiếm.

- Cách chọn khối để đọc đầu tiên và cách loại bỏ những khối không cần đọc **không rút ra được từ trang chiếu** (`lec12-s01-02`).
- Điều kiện để áp dụng, lý do tìm đúng bản ghi và điểm khác biệt về chi phí so với quét bảng **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng chung của chỉ mục:** Dùng một cấu trúc phụ để biết bản ghi cần tìm nằm ở khối nào.
- **Cách chạy em hình dung được:** Tra cấu trúc phụ, xác định khối cần đọc, đọc khối đó rồi lấy bản ghi.
- **Điểm khác quét bảng:** Có thể bỏ qua những khối không cần thiết.

Riêng với B+-Tree, em biết sẽ học tìm kiếm, chèn, đếm nút và chứng minh giới hạn chiều cao. Cách cây chỉ đường đến bản ghi, cách chèn khi nút đầy, vì sao chiều cao ảnh hưởng đến thời gian đọc và điểm khác tìm nhị phân **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng:** Dùng khóa để xác định một thùng trong số các thùng có sẵn.
- **Cách chạy em hình dung được:** Lấy khóa cần tìm, đưa qua hàm băm, nhận số hiệu thùng rồi tìm trong thùng đó.
- **Vì sao có thể nhanh:** Nếu biết đúng thùng thì có thể bỏ qua các thùng khác.

Cách xử lý khi nhiều khóa cùng vào một thùng, cách chèn khi thùng đầy, sự khác nhau giữa băm tĩnh và băm mở rộng, cũng như lợi thế so với B+-Tree **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết bitmap dùng để trả lời truy vấn và có thể tính được chi phí.

Bitmap lưu thông tin gì, cách dùng nó để xác định bản ghi thỏa điều kiện, vì sao có thể giảm việc đọc dữ liệu và điểm khác chỉ mục băm **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Chỉ mục đảo và danh sách đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết có một cấu trúc gọi là chỉ mục đảo và một đối tượng gọi là danh sách đảo.

Mối quan hệ giữa hai khái niệm này, loại truy vấn cần chúng, cách kết hợp các danh sách để tìm kết quả và điểm khác bitmap **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### 1.3. Các công thức và đại lượng chính

#### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\text{ ms},\qquad t_S=4\text{ ms}
\]

- \(t_T\) cho biết thời gian truyền một khối dữ liệu.
- \(t_S\) cho biết thời gian định vị.
- Từ hai con số này, em nhận thấy một lần định vị tốn thời gian bằng 40 lần truyền một khối.

Khi nào cần định vị lại, phải đếm bao nhiêu lần truyền và định vị, rồi kết hợp chúng thế nào để tính thời gian đọc **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Hàm băm — `lec12-s01-02`

\[
h(v)
\]

- \(v\) là khóa được đưa vào.
- \(h\) là hàm xác định thùng tương ứng với khóa.
- \(n_B\) là tổng số thùng.
- Kết quả của hàm cho biết thùng cần tìm đến.

Cách tính một giá trị cụ thể và cách dùng kết quả khi thùng chứa nhiều bản ghi **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số lần so sánh của tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2 s\rfloor+1
\]

- \(s\) là số phần tử.
- Lấy logarit cơ số hai của số phần tử, làm tròn xuống rồi cộng một để nhận số lần so sánh tối đa.
- Kết quả cho em biết trường hợp xấu nhất phải so sánh bao nhiêu lần.

Vì sao lại lấy logarit cơ số hai, vì sao cộng một, và khi tìm trên đĩa thì một phần tử tương ứng với một bản ghi hay một khối **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Kích thước bảng — `lec12-s01-02`

- \(n_r\) là tổng số bản ghi.
- \(f_r\) là số bản ghi mỗi khối.
- \(b_r\) là số khối.

Em có thể đoán rằng số bản ghi và sức chứa mỗi khối quyết định số khối cần dùng. Công thức tính chính xác, điều kiện áp dụng và cách xử lý khối cuối chưa đầy **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Chi phí quét bảng — `lec12-s01-05`

Em biết một lần quét 400 khối mất 44 ms. Nhân thời gian một lần quét với 100 truy vấn, em được 4 400 ms.

Nguồn gốc của con số 44 ms và giả thiết về khả năng phục vụ của đĩa **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu tài liệu

**Điểm mạnh nhất của mạch là đã có một bài toán thực tế đủ tốt để dẫn dắt toàn bộ bài giảng. Điểm yếu lớn nhất là sinh viên gặp bài toán đó quá muộn.**

Trong năm trang của mạch, sinh viên phải đi qua bảng ký hiệu, năm mục tiêu và bảy mục nội dung trước khi gặp tình huống đăng ký học. Đến lúc hiểu nhu cầu tìm kiếm nhanh hơn, sinh viên đã phải tiếp nhận hàng loạt tên cấu trúc chưa có hình dung cụ thể.

Đối chiếu với `storyboard-chung.md` và `ghi-chu.md`, có ba khoảng trống đáng sửa trước.

| Mức ưu tiên | Trang | Khoảng trống |
|---|---|---|
| 1 | `lec12-s01-05` | Chưa thể hiện trực quan vì sao hệ thống không đáp ứng được 100 truy vấn mỗi giây. |
| 2 | `lec12-s01-01`, `lec12-s01-02` | Chưa nhìn thấy cấu trúc phụ giúp bỏ qua các khối dữ liệu như thế nào. |
| 3 | `lec12-s01-03`, `lec12-s01-04` | Sinh viên biết tên các cấu trúc nhưng chưa biết mỗi cấu trúc giải quyết loại truy vấn nào. |

Mạch mở đầu chỉ có tám phút. Không cần đưa toàn bộ thuật toán và chứng minh của bốn mạch tiếp theo vào đây. Tuy nhiên, sinh viên nên có đủ hình dung để dự đoán được mỗi phương pháp sẽ làm gì và vì sao cần học nó.

## 3. Góp ý chi tiết theo từng trang

### 3.1. `lec12-s01-01` — Bìa

**Nên giữ luận điểm một dòng hiện tại.** Câu này ngắn, dễ hiểu và sử dụng các khái niệm sinh viên đã biết.

Điểm còn thiếu là hình ảnh cho thấy ý nghĩa của việc biết trước khối chứa bản ghi.

#### Hình đề xuất

Dùng chính dữ liệu bảng giảng viên trong Ví dụ 12.2 của ghi chú. Vẽ bốn khối nằm ngang, mỗi khối chứa ba mã.

| Khối 1 | Khối 2 | Khối 3 | Khối 4 |
|---|---|---|---|
| 10101 | 22222 | 45565 | **76766** |
| 12121 | 32343 | 58583 | 83821 |
| 15151 | 33456 | 76543 | 98345 |

Phía trên đặt một ô nhỏ ghi **“Chỉ mục”**, bên trong có mục tra cứu `76766 → khối 4`. Vẽ đường nối từ mục này đến khối 4, dùng viền đậm cho khối và bản ghi đích.

Phía dưới vẽ hai đường đọc:

- **Quét** đi qua cả bốn khối.
- **Có chỉ mục** đi qua ô chỉ mục rồi đến khối 4.

Chỉ minh họa đường tìm kiếm, chưa ghi thời gian và chưa kết luận cách nào nhanh hơn. Chi phí đọc chính chỉ mục sẽ được tính ở mạch 3.

**Giá trị sư phạm:** Ngay từ bìa, sinh viên có thể chỉ vào hình và kể được cấu trúc phụ có tác dụng gì. Hình này cũng chuẩn bị cho ví dụ tìm mã 76766 ở `lec12-s02-04`.

### 3.2. `lec12-s01-02` — Tiên quyết và quy ước

Đây là trang cần cải thiện nhiều nhất về liên kết giữa ký hiệu và trực giác.

Bảng hiện tại đặt ba kiến thức cạnh nhau nhưng chưa cho thấy chúng được sử dụng vào việc gì. Đặc biệt, hai con số 0,1 ms và 4 ms có ý nghĩa rất lớn đối với toàn bộ bài giảng, song hiện chỉ xuất hiện như hai dữ kiện cần nhớ.

#### Đề xuất 1 — Minh họa sự khác nhau giữa truyền và định vị

Vẽ hai dãy gồm bốn khối cùng kích thước.

- Dãy trên gồm bốn khối liền nhau. Một dấu định vị ở đầu dãy, sau đó là bốn đoạn truyền liên tiếp.
- Dãy dưới gồm bốn khối nằm cách nhau. Mỗi khối có một dấu định vị và một đoạn truyền.

Dùng màu xanh `term-b` cho định vị và màu nâu `term-a` cho truyền theo quy ước chung của storyboard.

Đặt cạnh hình hai nhãn ngắn:

- **Định vị một lần — 4 ms**
- **Truyền một khối — 0,1 ms**

Dòng kết luận phía dưới:

> Một lần định vị tốn bằng 40 lần truyền khối.

Chưa cần tính tổng thời gian hai dãy, để dành phép tính và so sánh đầy đủ cho `lec12-s02-03`.

Hình này giúp sinh viên hiểu ngay vì sao đọc ít khối hơn chưa chắc đã nhanh hơn, đồng thời giữ nguyên câu hỏi dự đoán ở `lec12-s02-04`.

#### Đề xuất 2 — Gắn ba ký hiệu với bảng `takes`

Thay dòng liệt kê ký hiệu bằng một ví dụ có số liệu thật.

\[
\underbrace{10\,000}_{n_r\text{ bản ghi}}
\div
\underbrace{25}_{f_r\text{ bản ghi/khối}}
=
\underbrace{400}_{b_r\text{ khối}}
\]

Có thể biểu diễn bằng một nhóm ô chứa 25 bản ghi và dấu lược giữa khối 1 với khối 400.

Nếu muốn nhắc công thức tổng quát, cần nói rõ giả thiết các khối trước khối cuối đều đầy. Chỉ cần phép chia cụ thể trên mặt trang mở đầu cũng đã đủ chuẩn bị cho bài toán trung tâm.

#### Đề xuất 3 — Nhắc lại thuật toán bằng thao tác

Có thể thay hai dòng kiến thức còn lại bằng cách diễn đạt gợi lại hành động.

| Kiến thức | Nội dung nên nhắc |
|---|---|
| Tìm nhị phân | Dãy đã xếp. So với phần tử giữa rồi bỏ một nửa. |
| Hàm băm | Từ giá trị khóa, tính số hiệu thùng cần tìm. |

Cận số lần so sánh có thể giữ cạnh dòng tìm nhị phân nếu còn chỗ. Nếu trang trở nên quá tải, chuyển cận này sang `lec12-s02-06` và nhắc hàm băm bằng ví dụ cụ thể tại `lec12-s04-01`.

**Ưu tiên cho trang này là giúp sinh viên hình dung thao tác đọc đĩa.** Không nên đưa đồng thời tất cả hình, bảng và công thức đề xuất lên cùng một trang.

### 3.3. `lec12-s01-03` — Mục tiêu học tập

Các mục tiêu hiện tại có ưu điểm là đo lường được. Tuy nhiên, ba mục giữa khá khó hình dung với người chưa biết B+-Tree, bất biến băm mở rộng hay bitmap.

Ví dụ, sau khi đọc “chứng minh bất biến”, sinh viên chưa biết đối tượng nào phải được giữ đúng và vì sao việc đó cần thiết.

Có thể giữ năm mục tiêu, viết lại theo hướng nêu rõ hơn đối tượng và thao tác.

| Mục | Cách diễn đạt đề xuất |
|---|---|
| 1 | Tính thời gian quét và tìm nhị phân trên đĩa. |
| 2 | Tìm, chèn, chứng minh cận chiều cao B+-Tree. |
| 3 | Tra, chèn, chứng minh bất biến bảng địa chỉ băm. |
| 4 | Kết hợp điều kiện bằng bitmap, trộn danh sách đảo. |
| 5 | Chọn chỉ mục và giải thích khi nào lựa chọn hỏng. |

Các yêu cầu đếm nút đọc, tính chi phí và phân biệt tìm theo giá trị với tìm theo khoảng nên tiếp tục xuất hiện ở mục tiêu cụ thể của các mạch tương ứng.

Đặc biệt, đề xuất sửa mục 5 giúp sinh viên hiểu rằng một lựa chọn có thể đúng trong hoàn cảnh này và thất bại trong hoàn cảnh khác. Đây cũng là tinh thần của phần tổng kết trong ghi chú bài giảng.

### 3.4. `lec12-s01-04` — Nội dung

Trang này đang thực hiện tốt chức năng điều hướng nhưng bỏ lỡ cơ hội giải thích vì sao bài giảng cần nhiều cấu trúc chỉ mục.

Sinh viên lần đầu học rất dễ đặt câu hỏi: *Nếu đã có B+-Tree để tìm nhanh thì tại sao còn phải học băm, bitmap và chỉ mục đảo?*

#### Đề xuất — Ghép tên mạch với câu hỏi mà mạch giải quyết

Giữ nguyên tên mục và liên kết theo storyboard chung. Bên cạnh các mục 2–5, đặt thêm câu hỏi ngắn.

| Nội dung | Câu hỏi gợi mở |
|---|---|
| Mô hình chi phí I/O và phép chọn | Đọc ít khối hơn có nhanh hơn? |
| Chỉ mục có thứ tự và B+-Tree | Tìm một khóa hay một khoảng khóa? |
| Chỉ mục băm | Biết khóa, tìm thẳng đến thùng nào? |
| Bitmap Index và chỉ mục đảo | Kết hợp nhiều điều kiện hoặc từ khóa thế nào? |

Các mục mở đầu, tổng kết và bài tập vẫn giữ liên kết. Phần đọc trước có thể thu gọn thành một dòng ở chân trang để dành chỗ cho các câu hỏi.

#### Hình dung tối thiểu cần tạo ra

Nếu bố cục cho phép, có thể dùng các hình nhỏ cạnh tên phương pháp, lấy dữ liệu trực tiếp từ ghi chú.

- **B+-Tree:** Một nút phân nhánh với vài khóa phân cách, ba lá đã sắp thứ tự. Viền đậm một đường từ gốc đến lá, có đường nối giữa các lá để gợi việc tìm theo khoảng.
- **Băm:** Khóa `15151` đi qua ô hàm băm đến thùng số 5 trong tám thùng, theo Ví dụ 12.15.
- **Bitmap:** Hai hàng bit ứng với hai điều kiện. Đánh dấu cột mà cả hai hàng cùng bằng 1.
- **Chỉ mục đảo:** Hai danh sách `data [1, 2]` và `clean [1, 3]`, khoanh số 1 xuất hiện ở cả hai.

Những hình này chỉ cần giúp sinh viên nhận ra bốn ý tưởng khác nhau. Nếu không đủ diện tích, ưu tiên bảng câu hỏi ở trên và chuyển các hình nhỏ sang một trang riêng.

### 3.5. `lec12-s01-05` — Vấn đề trung tâm

**Đây là trang quan trọng nhất của mạch và cũng là trang nên sửa đầu tiên.**

Tình huống hiện tại đã có đủ các số liệu cần thiết để tạo động lực học tập. Tuy nhiên, kết quả cho thấy hệ thống quá tải lại nằm trong ghi chú diễn giả.

Ngoài ra, câu “tìm bản ghi thỏa điều kiện” còn quá rộng. Tình huống 12.1 trong ghi chú xác định mỗi truy vấn tìm một bản ghi theo khóa chính. Chi tiết này quan trọng vì một truy vấn khớp hàng nghìn bản ghi có thể thực sự cần đọc phần lớn bảng.

#### Mặt trang đề xuất

> **Giờ cao điểm đăng ký học**
>
> Bảng `takes` có 400 khối. Mỗi giây cần tìm 100 bản ghi theo khóa chính.

Đặt phép tính ở giữa trang:

\[
100\times44\text{ ms}=4\,400\text{ ms}
\]

Phía dưới đặt câu hỏi:

> **Làm sao tìm một bản ghi mà chỉ đọc vài khối?**

#### Hình đề xuất — Hai thanh thời gian cùng tỷ lệ

- Thanh trên ghi **“Một giây của đĩa”**, dài tương ứng 1 000 ms.
- Thanh dưới ghi **“100 lần quét”**, dài gấp 4,4 lần thanh trên, tương ứng 4 400 ms.
- Kẻ một vạch đứng tại mốc 1 000 ms xuyên qua cả hai thanh.
- Phần vượt mốc dùng gạch chéo hoặc viền đậm, ghi **“Vượt 3 400 ms”**.
- Chú thích ngắn dưới hình ghi **“Một đĩa, chưa có dữ liệu trong bộ đệm”**.

Có thể bổ sung một con số đặc biệt hữu ích cho toàn bài:

\[
1\,000\text{ ms}\div100=10\text{ ms/truy vấn}
\]

Khi đó, sinh viên có một tiêu chuẩn cụ thể để đánh giá các phương pháp về sau.

- Quét mất 44 ms, vượt mức.
- Tìm nhị phân mất tối đa 36,9 ms trong mô hình của bài, vẫn vượt mức.
- B+-Tree mất 20,5 ms khi bộ đệm rỗng, vẫn vượt mức.
- B+-Tree với ba mức trên nằm trong bộ đệm mất 8,2 ms, đáp ứng được yêu cầu.

Ba kết quả sau nên để sinh viên khám phá dần trong các mạch tiếp theo. Trang mở đầu chỉ cần công bố mốc 10 ms.

**Lợi ích:** Sinh viên có thể tự giải thích vì sao phải tìm phương pháp tốt hơn và sau này biết dựa vào đâu để đánh giá một phương pháp đã đủ nhanh hay chưa.

---

## 4. Đề xuất tổ chức lại mạch dẫn dắt

### 4.1. Đưa tình huống thực tế lên ngay sau bìa

Tôi đề xuất giữ năm trang, điều chỉnh thứ tự trình bày như sau. Mã trang trong bảng là mã hiện tại để tiện đối chiếu storyboard.

| Thứ tự đề xuất | Mã trang hiện tại | Vai trò | Thời lượng |
|---|---|---|---:|
| 1 | `lec12-s01-01` | Nhìn thấy chỉ mục giúp bỏ qua các khối | 1 phút |
| 2 | `lec12-s01-05` | Nhận ra 100 lần quét vượt khả năng của đĩa | 2 phút |
| 3 | `lec12-s01-02` | Hiểu hai thành phần chi phí và kích thước bảng | 2 phút |
| 4 | `lec12-s01-03` | Biết những năng lực cần đạt | 1 phút |
| 5 | `lec12-s01-04` | Biết mỗi mạch sẽ trả lời câu hỏi nào | 2 phút |

Cách sắp xếp này vẫn giữ tổng thời lượng tám phút. Nếu khung học phần yêu cầu giữ thứ tự năm trang hiện hành, có thể đưa một phiên bản rút gọn của tình huống đăng ký học lên bìa và giữ phép tính đầy đủ ở `lec12-s01-05`.

### 4.2. Dùng hai ví dụ xuyên suốt với vai trò rõ ràng

`lec12-s01-01`, `lec12-s01-02`, `lec12-s01-05` nên phân biệt rõ hai bảng dữ liệu.

| Ví dụ | Vai trò |
|---|---|
| Bảng giảng viên, 12 bản ghi, 4 khối | Đủ nhỏ để nhìn thấy toàn bộ dữ liệu và chạy thuật toán bằng tay. |
| Bảng đăng ký học `takes`, 10 000 bản ghi, 400 khối | Đủ lớn để đánh giá chi phí và khả năng đáp ứng truy vấn. |

Điều này đặc biệt có ích khi sang `lec12-s02-04`, nơi sinh viên chuyển từ bài toán 400 khối sang ví dụ bốn khối. Nếu không được báo trước, sinh viên có thể tưởng hai ví dụ đang mô tả cùng một bảng.

### 4.3. Giữ một câu hỏi mở để chuyển sang mạch 2

Cuối `lec12-s01-04` theo thứ tự đề xuất, hoặc cuối `lec12-s01-05` nếu giữ thứ tự cũ, nên có câu chuyển:

> **Quét 400 khối mất 44 ms. Thời gian ấy được tính thế nào?**

Câu hỏi này tạo nhu cầu học mô hình chi phí I/O ở `lec12-s02-03`.

Sau đó, `lec12-s02-04` mới đặt sinh viên trước tình huống bất ngờ hơn khi phải dự đoán quét bốn khối hay tìm nhị phân qua ba khối sẽ nhanh hơn.

## 5. Có nên bổ sung một trang trực quan về các thuật toán?

Storyboard chung hiện có 53 trang giảng, còn hai trang dự phòng dưới trần 55. Nếu được sử dụng một trang dự phòng, tôi đề xuất thêm một trang sau `lec12-s01-04`, tạm đặt mã `lec12-s01-06`.

### `lec12-s01-06` — Mỗi chỉ mục giúp bỏ qua điều gì?

Bố trí bốn hình nhỏ theo lưới 2 × 2. Dùng hình tĩnh, đánh số thao tác, không cần hiệu ứng xuất hiện từng bước.

| Hình | Thành phần và đường đọc | Điều sinh viên tự kể lại được |
|---|---|---|
| B+-Tree | Gốc, nút phân nhánh và các lá có thứ tự. Viền đậm đường đến một lá. | So với khóa phân cách, chọn nhánh, đi xuống lá chứa khóa. |
| Băm | Khóa 15151, phép tính tổng chữ số lấy dư cho 8, thùng 5. | Tính số hiệu thùng từ khóa rồi kiểm tra thùng đó. |
| Bitmap | Hai hàng bit cho khoa Finance và lương bằng 80 000. Khoanh vị trí 9 cùng bằng 1. | Giữ những vị trí thỏa đồng thời hai điều kiện, tìm được Singh. |
| Chỉ mục đảo | Hai danh sách `[1, 2]` và `[1, 3]`. Khoanh phần tử chung 1. | Tra danh sách của từng từ rồi tìm tài liệu có mặt trong cả hai. |

Trang này chỉ giới thiệu thao tác tra cứu tiêu biểu. Cách chèn, tách nút, xử lý tràn thùng, chứng minh bất biến và tính chi phí vẫn được triển khai ở đúng mạch chuyên môn.

Với phương án sáu trang, có thể dành một phút rưỡi cho trang mới bằng cách rút ngắn thời gian đọc mục tiêu và mục lục. Nếu chỉ được giữ năm trang, tôi ưu tiên cải thiện `lec12-s01-05` và `lec12-s01-02` trước.

## 6. Cân bằng trực giác, toán học và chứng minh

### `lec12-s01-02`

Nên giữ những phép tính sinh viên có thể diễn giải bằng một thao tác cụ thể:

- 10 000 bản ghi, mỗi khối 25 bản ghi, cần 400 khối.
- Một lần định vị mất thời gian bằng 40 lần truyền.
- Chia đôi liên tiếp 400 phần tử, tối đa cần 9 lần so sánh theo cận đã học.

Công thức logarit sẽ dễ nhớ hơn nếu đi kèm ý tưởng mỗi lần so sánh loại được khoảng một nửa phạm vi tìm kiếm.

### `lec12-s01-03`

Nên giữ mục tiêu chứng minh nhưng tạo động cơ cho việc chứng minh bằng hai câu hỏi trực giác.

- Với B+-Tree, điều gì bảo đảm đường tìm kiếm vẫn ngắn khi bảng lớn lên?
- Với băm mở rộng, sau khi tách một thùng, làm sao biết các khóa cũ vẫn tìm được?

Hai câu hỏi này có thể nằm trong lời dẫn của giảng viên hoặc cạnh hình minh họa tương ứng. Chúng giúp sinh viên hiểu vai trò của cận chiều cao và bất biến trước khi gặp chứng minh chính thức.

### `lec12-s01-05`

Phép nhân 100 với 44 và phép chia 1 000 cho 100 có giá trị sư phạm lớn hơn việc đưa thêm công thức tổng quát vào trang này. Sinh viên trực tiếp dùng kết quả của phép tính để xác định yêu cầu mà thuật toán phải đáp ứng.

---

## 7. Kết luận

Mạch mở đầu hiện tại đã xác định đúng vấn đề, có ví dụ thực tế tốt và bao quát đầy đủ mục tiêu của bài học. Phần cần đầu tư thêm là **biến các dữ kiện thành một tình huống sinh viên có thể nhìn thấy, tính được và tự giải thích được**.

Sau khi sửa, kỳ vọng sinh viên có thể tự kể lại:

> Mỗi truy vấn chỉ có trung bình 10 ms thời gian đĩa, trong khi quét bảng mất 44 ms. Đọc dữ liệu tốn thời gian truyền và cả thời gian tìm đến đúng vị trí. Vì vậy, em cần tìm cách bỏ qua những khối không liên quan, đồng thời hạn chế số lần định vị. Tùy việc tìm một khóa, một khoảng khóa, nhiều điều kiện hay các từ khóa, em sẽ học cách chọn cấu trúc phù hợp.

Đó là mức hiểu trực quan hợp lý sau tám phút mở đầu. Các bước chi tiết và chứng minh tính đúng có thể tiếp tục được xây dựng trong những mạch sau.

## 8. Chấm điểm storyboard hiện tại

Điểm đánh giá dựa trên năm trang hiện có, trước khi áp dụng các đề xuất trên, có xét đến vai trò giới thiệu của mạch mở đầu.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 4 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 5,5 |

# Nhận xét của Codex: storyboard mạch 1 "— Mở đầu", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach1-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 8,5; Trực quan hóa 5,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Em cần tìm bản ghi trong một bảng đăng ký học gồm 400 khối dữ liệu nằm ngoài bộ nhớ. Mỗi giây có 100 truy vấn, nhưng nếu truy vấn nào cũng quét hết bảng thì cần tới 4.400 ms, vượt quá 1.000 ms có trong một giây. Bài học sẽ bắt đầu từ cách tính thời gian đọc dữ liệu, sau đó tìm hiểu những cấu trúc giúp xác định khối cần đọc và cuối cùng chọn cấu trúc phù hợp với từng loại truy vấn.

Em kể được ý đồ chung từ `lec12-s01-01`, `lec12-s01-03` và `lec12-s01-05`.

Mỗi truy vấn cụ thể cần tìm gì, cần trả về bao nhiêu bản ghi và vì sao có thể kỳ vọng chỉ đọc vài khối thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

### 1.2. Các phương pháp và thuật toán

#### Quét cả bảng — `lec12-s01-03`, `lec12-s01-05`

- **Ý tưởng.** Đọc toàn bộ bảng để tìm những bản ghi cần lấy.
- **Cách chạy.** Em hình dung mình lần lượt đọc các khối, kiểm tra những bản ghi trong từng khối và lấy những bản ghi cần tìm.
- **Vì sao tìm được.** Khi kiểm tra toàn bộ bảng, em sẽ không bỏ sót bản ghi.
- **Hạn chế.** Em có thể phải đọc cả 400 khối dù chỉ cần rất ít dữ liệu.

Cần định vị bao nhiêu lần, khi nào có thể dừng sớm và điều kiện cụ thể để chọn bản ghi **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Tìm nhị phân — `lec12-s01-02`, `lec12-s01-03`

- **Ý tưởng.** Dựa vào thứ tự của dãy để loại bỏ một nửa phạm vi tìm kiếm sau mỗi lần so sánh.
- **Cách chạy.** Bắt đầu với một dãy đã xếp, so sánh với phần tử ở giữa, bỏ một nửa rồi tiếp tục trên phần còn lại.
- **Vì sao có ích.** Nhờ dữ liệu có thứ tự, em có thể loại nhiều phần tử sau một lần so sánh.
- **Khác quét bảng.** Em không cần lần lượt kiểm tra mọi phần tử.

Quy tắc xác định nửa cần giữ, cách tìm khi mỗi khối chứa nhiều bản ghi và việc ít lần so sánh hơn có nhất thiết làm giảm thời gian đọc đĩa hay không **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Chỉ mục nói chung — `lec12-s01-01`

- **Ý tưởng.** Dùng chỉ mục để biết khối nào chứa bản ghi cần tìm.
- **Cách chạy.** Tra chỉ mục, xác định khối cần đọc, đọc khối đó rồi tìm bản ghi.
- **Vì sao có ích.** Có thể bỏ qua những khối không liên quan.
- **Khác cách quét.** Em có thông tin hướng dẫn trước khi đọc dữ liệu.

Chỉ mục lưu thông tin gì, bản thân việc tra chỉ mục tốn bao nhiêu lần đọc và cách biết mình đã tìm đủ bản ghi **không rút ra được từ trang chiếu** (`lec12-s01-01`).

#### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết B+-Tree thuộc nhóm chỉ mục có thứ tự, dùng để tra cứu điểm, tra cứu khoảng và chèn dữ liệu. Em còn phải chứng minh một giới hạn về chiều cao cây.

Cách đi qua cây để tìm một giá trị, cách tìm cả khoảng, cách chèn, vì sao chiều cao ảnh hưởng đến thời gian đọc và điểm khác tìm nhị phân **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng.** Từ giá trị khóa, xác định thùng tương ứng.
- **Cách chạy em hình dung được.** Lấy khóa cần tìm, đưa qua hàm băm, nhận số hiệu thùng rồi tìm trong thùng ấy.
- **Vì sao có ích.** Nếu khi lưu và khi tìm đều dùng cùng quy tắc, em biết nên tìm ở đâu.
- **Khác tìm nhị phân.** Em có thể xác định thùng từ khóa mà không phải liên tục chia đôi dãy.

Cách xử lý khi thùng đầy, sự khác nhau giữa băm tĩnh và băm mở rộng, bất biến cần chứng minh và điểm khác B+-Tree **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết có thể thực hiện phép toán trên bitmap để trả lời truy vấn và tính chi phí.

Mỗi bit biểu diễn điều gì, cách thực hiện truy vấn, cách lấy bản ghi từ kết quả và lợi thế so với chỉ mục băm **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Chỉ mục đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết thao tác cần học là trộn các danh sách đảo để trả lời truy vấn.

Mỗi danh sách chứa gì, trộn theo quy tắc nào, khi nào lấy một phần tử vào kết quả, loại truy vấn được giải quyết và điểm khác bitmap **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### 1.3. Các công thức và đại lượng chính

#### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\text{ ms},\qquad t_S=4\text{ ms}
\]

- \(t_T\) cho biết thời gian truyền một khối.
- \(t_S\) cho biết thời gian định vị.
- Một lần định vị tốn thời gian bằng 40 lần truyền một khối.

Em sẽ dùng hai đại lượng này để tính thời gian tìm kiếm.

Khi nào phải định vị lại, đếm số lần định vị thế nào và cộng hai thành phần chi phí ra sao **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Hàm băm — `lec12-s01-02`

\[
h(v)
\]

- \(v\) là giá trị khóa.
- \(h\) là hàm băm.
- Kết quả cho biết thùng tương ứng với khóa, giúp xác định nơi cần tìm.

Cách tính với một khóa cụ thể và cách xử lý khi nhiều khóa vào cùng một thùng **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số lần so sánh của tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2s\rfloor+1
\]

- \(s\) là số phần tử đang xét.
- Em lấy logarit cơ số hai của số phần tử, làm tròn xuống rồi cộng một để được số lần so sánh tối đa.
- Việc mỗi lần bỏ một nửa giúp em hiểu tại sao công thức sử dụng cơ số hai.

Vì sao phải cộng một, khi tìm trên đĩa thì phần tử cần đếm là bản ghi hay khối và cách chuyển kết quả thành thời gian tìm kiếm **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Số khối của bảng — `lec12-s01-02`

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil
\]

- \(n_r\) là tổng số bản ghi của bảng.
- \(f_r\) là số bản ghi chứa trong một khối.
- \(b_r\) là số khối cần để chứa bảng.

Em chia tổng số bản ghi cho số bản ghi mỗi khối. Nếu còn dư bản ghi thì cần thêm một khối, nên phải làm tròn lên.

Với bảng `takes`:

\[
b_r=\left\lceil\frac{10\,000}{25}\right\rceil=400.
\]

Em biết bảng chiếm 400 khối và dùng con số này để xác định lượng dữ liệu phải đọc khi quét hết bảng.

Điều kiện về mức độ lấp đầy các khối để công thức tổng quát luôn đúng **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Chi phí của 100 truy vấn — `lec12-s01-05`

\[
100\cdot44=4\,400\text{ ms}>1\,000\text{ ms}
\]

- 100 là số truy vấn đến trong một giây.
- Em hiểu 44 ms là thời gian quét hết bảng một lượt.
- 4.400 ms là tổng thời gian cần cho 100 lượt quét.
- 1.000 ms là thời gian có trong một giây.

Em kết luận rằng nếu xử lý lần lượt và truy vấn nào cũng quét hết bảng thì không đáp ứng kịp lượng truy vấn. Thời gian cần dùng gấp 4,4 lần thời gian có được.

Vì sao mỗi lượt quét mất đúng 44 ms, vì sao 400 khối liền nhau lại quan trọng và giới hạn 1.000 ms thuộc về tài nguyên nào **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

---

## 2. Đánh giá chung sau chỉnh sửa

**Bản mới đã giải quyết được phần lớn những vấn đề cụ thể mà vòng nhận xét trước nêu ra.** Hai thay đổi có giá trị nhất là sửa công thức số khối tại `lec12-s01-02` và đưa mốc 1.000 ms lên `lec12-s01-05`.

Sinh viên hiện có thể tự kể lại một chuỗi suy luận khá hoàn chỉnh:

- Bảng có 10.000 bản ghi, mỗi khối chứa 25 bản ghi.
- Bảng chiếm 400 khối.
- Quét hết bảng mất 44 ms.
- Một trăm lượt quét cần 4.400 ms.
- Một giây chỉ có 1.000 ms.
- Cần tìm cách giảm số khối phải đọc.

Trong chuỗi này, **bước từ 400 khối đến 44 ms vẫn là bước sinh viên phải tin vào kết quả được cung cấp**.

Một khoảng trống khác nằm ở điều kiện truy vấn. Sinh viên hiểu rằng phải tìm nhanh hơn, nhưng chưa biết đang tìm một bản ghi xác định hay một tập lớn bản ghi. Sự khác biệt này liên quan trực tiếp đến việc lựa chọn chỉ mục sau này.

Theo `storyboard-chung.md`, đầu ra của tám phút mở đầu là nêu được câu hỏi trung tâm có số và đọc được ba ký hiệu kích thước bảng. Với mục tiêu đó, bản hiện tại đã khá gần yêu cầu. Việc chưa thể chạy tay B+-Tree, băm mở rộng hay bitmap ở đây là phù hợp với cách phân bổ nội dung của toàn bài.

## 3. Đối chiếu với nhận xét lần trước

### 3.1. `lec12-s01-01` — Gọi tên chỉ mục và làm rõ lợi ích

**Đã thực hiện tốt.**

Câu cũ:

> Một cấu trúc phụ chỉ ra khối chứa bản ghi cần tìm, để khỏi đọc cả bảng.

Câu mới:

> Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng.

Câu mới gắn ngay thuật ngữ trong tên bài với công dụng của nó. Sinh viên có thể trả lời câu hỏi “Chỉ mục dùng để làm gì?” ngay sau trang bìa.

Đây là cải thiện thực chất. Tôi đề nghị giữ câu hiện tại.

### 3.2. `lec12-s01-02` — Sửa công thức hệ số khối

**Đã thực hiện rất tốt về mặt tính toán, còn thiếu một điều kiện áp dụng.**

Bản trước dùng quan hệ:

\[
f_r=\frac{n_r}{b_r}.
\]

Bản mới chuyển sang:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Phép thay số của `takes` cũng đã xuất hiện đầy đủ.

Thay đổi này giải quyết được nhầm lẫn giữa sức chứa một khối và số bản ghi trung bình trên mỗi khối. Sinh viên có thể tính số khối ngay cả khi phép chia có dư.

Điểm còn thiếu là giả thiết mọi khối trước khối cuối đều đầy, được nêu trong Định nghĩa 12.2 của `ghi-chu.md`.

### 3.3. `lec12-s01-02` — Bổ sung điều kiện cho tìm nhị phân

**Đã thực hiện khá tốt.**

Cụm mới:

> dãy xếp: so giữa, bỏ nửa

đã đưa điều kiện dữ liệu có thứ tự vào trước thao tác loại bỏ một nửa.

Đây là tiến bộ quan trọng so với “so phần tử giữa, bỏ nửa”. Sinh viên đã có căn cứ để hiểu tại sao có thể loại một phần dãy.

Tuy nhiên, “dãy xếp” hơi gượng trong tiếng Việt và chưa thể hiện rõ trạng thái dữ liệu đã được sắp xếp trước khi tìm.

Việc giữ từ “tối đa” ở dòng cận logarit là chính xác.

### 3.4. `lec12-s01-03` — Làm rõ thao tác của bitmap và danh sách đảo

**Đã thực hiện một phần.**

Mục tiêu 4 hiện là:

> Truy vấn bằng phép bitmap, trộn danh sách đảo; tính chi phí.

Động từ “trộn” giúp sinh viên nhận ra rằng chỉ mục đảo đòi hỏi một thao tác trên nhiều danh sách. Đây là bước tiến so với cách chỉ liệt kê tên cấu trúc.

“Phép bitmap” vẫn còn khá mơ hồ. Sinh viên chưa biết mình sẽ kết hợp những bitmap nào và kết hợp để làm gì.

Mục tiêu 3 vẫn chưa nêu đối tượng của bất biến. Tuy vậy, việc giữ đủ hai tên băm tĩnh và băm mở rộng là hợp lý trong giới hạn độ dài hiện hành.

### 3.5. `lec12-s01-04` — Tăng tính định hướng của mục lục

**Đã giữ được chức năng điều hướng. Chưa thấy thực hiện đề xuất về phân cấp thị giác.**

Bảy mục và các liên kết vẫn rõ ràng. Phần đọc trước có tài liệu và phạm vi cụ thể.

Đề xuất vòng trước về việc nhấn đậm những từ phân biệt các mạch chưa được thể hiện trong storyboard hiện tại. Đây là chỉnh sửa nhỏ, có thể thực hiện khi dựng trang.

### 3.6. `lec12-s01-05` — Làm rõ giới hạn tài nguyên

**Đã thực hiện tốt phần so sánh, chưa hoàn chỉnh phần mô tả truy vấn.**

Ba cải thiện đáng ghi nhận:

- Đã ghi rõ 400 khối **liền nhau**.
- Đã ghi rõ trường hợp **quét cả bảng**.
- Đã xuất hiện phép so sánh trực tiếp với **1.000 ms**.

Trong ba thay đổi này, mốc 1.000 ms có giá trị sư phạm cao nhất. Sinh viên nhìn vào phép tính là có thể kết luận phương án quét hết bảng không đáp ứng được yêu cầu.

Ba nội dung của nhận xét trước vẫn chưa xuất hiện rõ trên mặt trang:

- Mỗi truy vấn tìm một bản ghi theo khóa chính.
- Giới hạn đang xét là thời gian phục vụ của một đĩa.
- Ngân sách trung bình là 10 ms thời gian đĩa cho mỗi truy vấn.

Phần mô tả dữ liệu, đầu ra và giới hạn nằm sau ba đoạn `<p>` của hộp câu hỏi là thông tin dành cho người dựng storyboard. Tôi không tính phần đó là nội dung sinh viên chắc chắn nhìn thấy.

### 3.7. Những đề xuất đã được bố trí ở mạch sau

**Phân bổ hợp lý và được cụ thể hóa tốt hơn vòng trước.**

Đối chiếu kế hoạch hình trong `storyboard-chung.md`:

- `lec12-s02-03` đã có hai thanh thời gian 44 ms và 1.640 ms, nhãn số lần định vị và khung phóng tách 44 thành 40 và 4.
- `lec12-s02-04` đã có hai đường đọc trên bảng giảng viên, đánh số lượt tìm nhị phân và viền đậm bản ghi 76766.
- `lec12-s02-06` đã có dãy số khối còn xét qua từng vòng tìm nhị phân.
- `lec12-s03-01` đã có đường tra cứu cụ thể qua chỉ mục nhiều mức.
- `lec12-s06-03b` đã có ba thanh thời gian, vạch một giây, phần vượt ngưỡng gạch chéo và hình minh họa tác dụng của bộ đệm.

Những hình này sẽ giải quyết nhiều khó khăn được phát hiện trong phần kể lại như sinh viên. Tuy nhiên, chúng thuộc các mạch sau nên không được tính vào mức độ trực quan hiện tại của mạch 1.

### 3.8. Những đề xuất đã bị bác theo quyết định giữ khung NT11

Tôi ghi nhận quyết định giữ nguyên năm trang mở đầu, thứ tự các trang và quy định không thêm hình trong mạch này.

Các đề xuất về hình trên bìa `lec12-s01-01`, cột câu hỏi trên mục lục `lec12-s01-04`, thanh thời gian trên `lec12-s01-05` và trang minh họa bổ sung đã được xem xét trước đó.

Tôi không đề nghị mở lại các quyết định này. Những chỉnh sửa còn cần thiết có thể thực hiện trong khung hiện hành.

---

## 4. Những điểm cần sửa, theo mức ưu tiên

### 4.1. Ưu tiên 1 — `lec12-s01-05`: Cho biết mỗi truy vấn cần tìm gì

Đây là khoảng trống quan trọng nhất còn lại.

Trang hiện tại kết thúc bằng câu:

> Cấu trúc nào tìm bản ghi qua vài lần đọc?

Một sinh viên có thể hiểu câu hỏi theo nhiều cách:

- Tìm một lượt đăng ký học cụ thể.
- Tìm tất cả đăng ký của một sinh viên.
- Tìm tất cả sinh viên đăng ký một môn học.

Ba trường hợp có thể cho số lượng kết quả rất khác nhau. Nếu hàng nghìn bản ghi thỏa điều kiện và nằm rải rác trên đĩa, mục tiêu chỉ đọc vài khối có thể không khả thi.

Theo Tình huống 12.1 trong `ghi-chu.md`, bài toán dùng để kiểm tra khả năng phục vụ 100 truy vấn mỗi giây là **tra cứu một bản ghi theo khóa chính**.

Nên đưa điều kiện này lên mặt trang để câu hỏi mở đầu và lời giải ở `lec12-s06-03b` cùng nói về một bài toán.

#### Mặt trang đề xuất

> **Câu hỏi:** Mỗi giây cần tra 100 khóa chính trên bảng đăng ký học `takes` gồm 400 khối liền nhau.
>
> \[
> 100\cdot
> \underbrace{44\text{ ms}}_{\text{quét hết bảng}}
> =4\,400\text{ ms}
> >
> \underbrace{1\,000\text{ ms}}_{\text{một đĩa, một giây}}
> \]
>
> **Cấu trúc nào giúp mỗi lượt chỉ đọc vài khối?**

Phương án này giữ một hộp, một câu hỏi, không thêm hình và có khoảng 30 âm tiết phần chữ theo cách đếm hiện hành.

Hai nhãn dưới công thức giúp sinh viên phân biệt được thời gian của một lượt quét và tổng thời gian đĩa có thể cung cấp.

**Lưu ý về ví dụ.** Khóa chính của `takes` là khóa ghép gồm mã sinh viên, mã môn học, mã lớp học phần, học kỳ và năm. Nếu cần minh họa bằng lời, nên nói “một lượt đăng ký học xác định”. Dùng riêng mã sinh viên sẽ làm thay đổi bài toán.

### 4.2. Ưu tiên 2 — `lec12-s01-02`, `lec12-s01-05`: Làm rõ nguồn gốc của 44 ms

Bản mới đã bổ sung điều kiện các khối liền nhau. Đây là một nửa của lời giải thích.

Nửa còn lại là quy tắc đọc liên tiếp chỉ cần định vị một lần.

Sinh viên hiện nhìn thấy ba số:

\[
400,\qquad 0{,}1\text{ ms},\qquad 4\text{ ms}.
\]

Nếu chưa biết quy tắc đếm số lần định vị, sinh viên có thể lựa chọn một trong hai phép tính:

\[
400\cdot0{,}1+4=44\text{ ms}
\]

hoặc

\[
400\cdot(0{,}1+4)=1\,640\text{ ms}.
\]

Cả hai đều có ý nghĩa trong mô hình chi phí của bài học. Điều quyết định lựa chọn là cách đọc các khối.

#### Phương án ưu tiên trong khung hiện hành

Giữ `lec12-s01-05` gọn như đề xuất ở mục 4.1. Tại `lec12-s02-03`, cho sinh viên nhìn thấy trực tiếp phép phân tích con số vừa gặp:

\[
\underbrace{400\cdot0{,}1}_{\text{truyền 400 khối}}
+
\underbrace{1\cdot4}_{\text{định vị một lần}}
=44\text{ ms}.
\]

Trang này đã có gần đủ thành phần trong kế hoạch chung.

Điều cần chỉnh trong storyboard `lec12-s01-05` là cách xác định vai trò của 44 ms. Nên ghi rõ đây là **kết quả được đưa ra trước để đặt vấn đề, sẽ được giải thích tại `lec12-s02-03`**.

Hiện storyboard ghi rằng có thể tính được 44 ms từ ba đại lượng ở trang tiên quyết. Nhận định này còn thiếu quy tắc đếm lần định vị.

#### Nếu muốn sinh viên tự tính được ngay ở mạch 1

Có thể thay dòng phép nhân hiện tại bằng khối công thức hiển thị hai hàng:

\[
\begin{aligned}
\text{Quét hết bảng}\quad
&400\cdot0{,}1+1\cdot4=44\text{ ms}\\
\text{Một trăm lượt}\quad
&100\cdot44=4\,400\text{ ms}>1\,000\text{ ms}.
\end{aligned}
\]

Cách này cho thấy trọn vẹn quá trình tính. Tuy nhiên, do mạch 2 đã được thiết kế để giải thích chính phép tính ấy, tôi ưu tiên phương án đầu nhằm giữ trọng tâm đặt vấn đề ở mạch 1.

### 4.3. Ưu tiên 3 — `lec12-s01-02`: Hoàn thiện điều kiện của công thức số khối

Công thức đã được sửa đúng hướng, nhưng cách trình bày hiện nay có thể khiến sinh viên hiểu rằng chỉ cần biết tổng số bản ghi và sức chứa mỗi khối là luôn tính được chính xác số khối thực tế.

Ví dụ, có 100 bản ghi, mỗi khối chứa tối đa 25 bản ghi.

- Nếu xếp đầy từng khối, cần 4 khối.
- Nếu mỗi khối hiện chỉ chứa 20 bản ghi, bảng đang chiếm 5 khối.

Vì vậy, điều kiện trong Định nghĩa 12.2 có ý nghĩa thực tế.

Có hai cách xử lý.

**Phương án A — Giữ công thức tổng quát và nêu giả thiết.**

> Các khối trước khối cuối đều đầy.

Sau đó giới thiệu phép chia làm tròn lên. Phương án này cần rút bớt chữ ở nơi khác vì trang hiện đã đạt 40 âm tiết.

**Phương án B — Chỉ dùng công thức trong ví dụ cụ thể.**

> **Ký hiệu:** \(n_r\) bản ghi, \(f_r\) bản ghi/khối, \(b_r\) khối.

\[
\texttt{takes}:\qquad
\underbrace{10\,000}_{n_r}
\div
\underbrace{25}_{f_r}
=
\underbrace{400}_{b_r}.
\]

Tôi nghiêng về **phương án B** nếu giữ nguyên giới hạn 40 âm tiết. Đầu ra của mạch 1 yêu cầu sinh viên đọc được ba ký hiệu. Phép chia cụ thể đã đủ phục vụ mục tiêu này. Công thức tổng quát và điều kiện lấp đầy có thể giữ trong ghi chú bài giảng.

Nếu công thức làm tròn lên cần xuất hiện trên mặt trang, nên chọn phương án A.

### 4.4. Ưu tiên 4 — `lec12-s01-02`: Tách điều kiện và thao tác của tìm nhị phân

Cách viết hiện tại:

> Tìm nhị phân | dãy xếp: so giữa, bỏ nửa

Có thể sửa thành hai ô:

- Ô kiến thức ghi **“Nhị phân (dãy đã xếp)”**.
- Ô nhắc lại ghi **“So giữa, bỏ nửa”**.

Tổng số âm tiết của hai ô không tăng và từng ô vẫn nằm trong giới hạn sáu chữ.

Cách bố trí này tạo được hai nhóm thông tin rõ ràng:

1. Điều kiện để dùng phương pháp.
2. Thao tác thực hiện trong mỗi vòng.

Dòng có \(s\) phần tử và cận logarit nên đặt sát ngay bên dưới, với đường phân cách nhẹ hơn đường phân cách giữa các kiến thức khác.

Khi đọc từ trên xuống, sinh viên sẽ liên hệ được thứ tự dữ liệu, thao tác chia đôi và số lần so sánh.

### 4.5. Ưu tiên 5 — `lec12-s01-03`: Dùng động từ giúp phân biệt các phương pháp

Trang mục tiêu hiện đã sử dụng hết 60 âm tiết. Vì thế, nên thay từ có giá trị gợi hình thấp bằng từ mô tả thao tác cụ thể.

Tôi đề xuất giữ ba dòng đầu và sửa hai dòng cuối:

1. Tính thời gian quét, tìm nhị phân theo lần truyền, định vị.
2. Tra cứu điểm, khoảng, chèn trên B+-Tree, chứng minh cận chiều cao.
3. Tra cứu, chèn trên băm tĩnh, mở rộng, chứng minh bất biến.
4. **Kết hợp bitmap, trộn danh sách đảo, tính chi phí truy vấn.**
5. **Chọn cấu trúc theo truy vấn, nêu khi nào mất lợi thế.**

Dòng 4 có hai động từ song song, “kết hợp” và “trộn”. Sinh viên bắt đầu hình dung mình sẽ làm hai công việc khác nhau.

Dòng 5 tránh cách nói “làm nó hỏng”. Trong nhiều tình huống, cấu trúc vẫn trả lời đúng truy vấn nhưng chi phí tăng cao đến mức quét bảng có lợi hơn.

Nếu muốn giữ yêu cầu nêu giả thiết thật tường minh theo mục tiêu nguồn, có thể giữ nguyên dòng 5 hiện tại và làm rõ nghĩa của “hỏng” khi tới `lec12-s06-03`.

### 4.6. `lec12-s01-04` — Giảm cảm giác đọc hai danh sách liên tiếp

Hai trang `lec12-s01-03` và `lec12-s01-04` lần lượt chứa năm mục tiêu và bảy mục nội dung. Với sinh viên mới học, nhiều thuật ngữ xuất hiện hai lần trước khi có ví dụ.

Nên tạo khác biệt về cách đọc giữa hai trang.

- `lec12-s01-03` nhấn các động từ học tập như **tính**, **tra cứu**, **chèn**, **chứng minh**, **chọn**.
- `lec12-s01-04` nhấn tên các nhóm kiến thức và cấu trúc.

Cụ thể, mục lục có thể trình bày:

1. Mở đầu
2. Mô hình **chi phí I/O** và phép chọn
3. Chỉ mục **có thứ tự** và **B+-Tree**
4. Chỉ mục **băm**
5. **Bitmap Index** và **chỉ mục đảo**
6. Tổng kết
7. Bài tập trên lớp

Phần đọc trước đặt ở chân trang, tách khỏi danh sách bằng khoảng trắng.

Không cần thay đổi tên mạch, liên kết hay thêm cột mới.

---

## 5. Cải thiện trực quan trong giới hạn không thêm hình

### 5.1. `lec12-s01-02` — Để sinh viên nhìn thấy quan hệ giữa số liệu và ký hiệu

Trang này có mật độ kiến thức cao nhất mạch mở đầu. Bốn hàng kiến thức tiên quyết, ba ký hiệu kích thước bảng, hai hằng số thời gian và một ví dụ số cùng xuất hiện.

Nên chia thành ba vùng thị giác rõ ràng.

**Vùng trên — Kiến thức đã học**

Giữ bảng hai cột. Hai hàng cuối về tìm nhị phân được nhóm gần nhau.

**Vùng giữa — Chi phí của một thao tác**

Đặt hai đại lượng cạnh nhau, có cùng cách trình bày:

\[
\underbrace{0{,}1\text{ ms}}_{\text{truyền một khối}}
\qquad
\underbrace{4\text{ ms}}_{\text{một lần định vị}}
\]

Nếu dùng màu ký hiệu, cần cập nhật quy ước màu chung để thống nhất với `lec12-s02-03`.

**Vùng dưới — Bảng đăng ký học**

Đặt phép chia 10.000 cho 25 bằng 400 trên một dòng, ba ký hiệu nằm sát ba số tương ứng.

Mục đích là để sinh viên có thể dùng tay chỉ vào từng số và kể:

> Đây là số bản ghi. Đây là số bản ghi một khối chứa được. Chia hai số này thì biết cần bao nhiêu khối.

Cách trình bày này tận dụng chính công thức làm phương tiện trực quan.

### 5.2. `lec12-s01-05` — Tạo điểm nhìn ở phép so sánh

Trong hộp câu hỏi, nên bố trí ba vùng theo chiều dọc:

- Dữ kiện của bảng và số truy vấn ở phía trên.
- Phép so sánh thời gian ở giữa, với 4.400 ms và 1.000 ms cùng cỡ chữ, dấu lớn hơn đủ nổi bật.
- Câu hỏi về cấu trúc tìm kiếm ở phía dưới.

Hai số cần được đặt gần nhau. Khoảng trắng quanh phép so sánh giúp sinh viên nhận ra ngay nguyên nhân phải học các phương pháp mới.

Không cần thêm biểu tượng hay hình thanh thời gian tại đây.

### 5.3. `lec12-s01-05` — Khai thác ngân sách 10 ms cho mỗi truy vấn

Từ dữ liệu đã có, sinh viên có thể tính:

\[
\frac{1\,000\text{ ms}}{100}
=10\text{ ms/truy vấn}.
\]

Đây là một kết quả rất đáng khai thác vì nó biến câu hỏi “vài lần đọc” thành một yêu cầu có thể kiểm tra bằng số.

Khi sang các mạch sau, sinh viên sẽ nhận ra:

- Một lượt quét hết bảng mất 44 ms.
- Tìm nhị phân trên 400 khối có cận chi phí 36,9 ms.
- Tra cứu B+-Tree với bộ đệm rỗng trong ví dụ mất 20,5 ms.
- Tra cứu B+-Tree khi giữ ba mức trên trong bộ đệm mất 8,2 ms.

Con số 10 ms giúp liên kết các kết quả này với cùng một mục tiêu.

Tôi đề nghị dùng phép chia này làm câu hỏi tính nhẩm khi giảng `lec12-s01-05`, đồng thời giữ phép so sánh tổng thời gian trên mặt trang. Không cần bổ sung thêm một câu hỏi vào hộp.

Cần diễn đạt chính xác rằng 10 ms là ngân sách thời gian đĩa **trung bình** cho mỗi truy vấn trong mô hình đang xét. Đây chưa phải cam kết về độ trễ của từng truy vấn.

---

## 6. Liên kết với các hình dự kiến ở mạch sau

### 6.1. `lec12-s01-05` và `lec12-s02-03` — Giải thích con số 44

Hình dự kiến tại `lec12-s02-03` đã đáp ứng tốt đề xuất vòng trước.

Nên giữ các thành phần sau khi dựng:

- Hàng trên biểu diễn 400 khối liền nhau, một mũi tên định vị ở đầu dãy.
- Hàng dưới biểu diễn 400 khối rải rác, nhiều mũi tên định vị.
- Hai thanh thời gian cùng tỷ lệ, một thanh 44 ms và một thanh 1.640 ms.
- Khung phóng thanh 44 ms gồm 4 ms định vị màu xanh và 40 ms truyền màu nâu.
- Hai nhãn “1 lần định vị” và “400 lần định vị” đặt sát vị trí tương ứng.

Chi tiết cần nhấn mạnh là cả hai cách đều truyền 400 khối. Phần thay đổi nằm ở số lần định vị.

Đây cũng là lời giải thích trực tiếp cho việc bổ sung cụm “400 khối liền nhau” tại `lec12-s01-05`.

### 6.2. `lec12-s01-02` và `lec12-s02-04` — Cho sinh viên thấy cách loại một nửa

Hình hiện được lên kế hoạch với bốn khối của bảng giảng viên và mã cần tìm 76766.

Ngoài đường đọc qua khối 2, 3, 4, nên chú ý thể hiện **phạm vi vừa bị loại**.

- Khối 2 có mã lớn nhất 33456. Sau khi so sánh, làm mờ khối 1 và khối 2.
- Khối 3 có mã lớn nhất 76543. Sau lần so sánh tiếp theo, khối 3 cũng bị loại.
- Khối 4 chứa 76766. Đặt viền đậm quanh bản ghi này.

Có thể đưa trạng thái loại trừ vào bảng vết ở `lec12-s02-05` nếu hình câu hỏi `lec12-s02-04` cần giữ bí mật lời giải.

Điểm quan trọng về mặt trực giác là sinh viên nhìn thấy **vì sao có thể bỏ nửa vừa bỏ**, ngoài việc biết thứ tự các khối được đọc.

### 6.3. `lec12-s01-01` và `lec12-s03-03` — Phân biệt đọc chỉ mục với đọc dữ liệu

Câu trên bìa đã giúp sinh viên hiểu công dụng của chỉ mục. Hình tra cứu Katz tại `lec12-s03-03` nên hoàn thành phần còn thiếu bằng hai vùng:

- Vùng chỉ mục gồm ba mức cây, đánh số các lần đọc 1, 2, 3.
- Vùng dữ liệu chứa khối 3 của bảng giảng viên, đánh số lần đọc 4.
- Đường đi nối từ lá chứa Katz tới bản ghi thật.
- Vạch phân cách có nhãn “chỉ mục” và “dữ liệu”.

Kế hoạch hình hiện tại đã có các thành phần này. Nên giữ nguyên khi dựng để tránh cách hiểu rằng tìm thấy khóa ở lá là đã đọc được toàn bộ bản ghi.

### 6.4. `lec12-s01-05` và `lec12-s06-03b` — Khép lại đúng câu hỏi mở đầu

Hình ba thanh thời gian dự kiến là một trong những hình có giá trị nhất của bài.

- Quét hết bảng cần 4.400 ms.
- B+-Tree với bộ đệm rỗng cần 2.050 ms.
- B+-Tree giữ ba mức trên trong bộ đệm cần 820 ms.
- Vạch 1.000 ms xuyên qua ba thanh.
- Phần vượt giới hạn có gạch chéo.

Nên dùng lại đúng tên bảng, loại truy vấn và cách viết mốc 1.000 ms từ `lec12-s01-05`.

Như vậy, sinh viên có thể tự kết luận rằng việc sử dụng chỉ mục vẫn chưa bảo đảm đạt yêu cầu. Số lần đọc thực sự phải thực hiện trên đĩa còn phụ thuộc vào bộ đệm.

Đây là kết luận sâu hơn và có giá trị hơn việc chỉ nhớ rằng B+-Tree tìm kiếm nhanh.

---

## 7. Cân bằng trực giác, toán học và chứng minh

### `lec12-s01-02`

Mức độ toán học hiện tại phù hợp với trang tiên quyết. Ba quan hệ đáng để sinh viên ghi nhớ là:

1. Số bản ghi và sức chứa mỗi khối quyết định số khối cần dùng khi xếp đầy.
2. Một lần định vị tốn thời gian bằng 40 lần truyền một khối.
3. Dữ liệu có thứ tự cho phép loại khoảng một nửa phạm vi tìm kiếm sau mỗi lần so sánh.

Chưa cần chứng minh cận logarit tại đây.

### `lec12-s01-03`

Việc giữ mục tiêu chứng minh cận chiều cao và bất biến là phù hợp với môn giải thuật.

Tuy nhiên, cần bảo đảm các mạch tương ứng giải thích động cơ của chứng minh.

- `lec12-s03-04`, `lec12-s03-05` — Khi bảng lớn lên, điều gì bảo đảm đường tìm kiếm vẫn ngắn?
- `lec12-s04-04b`, `lec12-s04-09` — Sau khi tách thùng và thay đổi bảng địa chỉ, điều gì bảo đảm bản ghi cũ vẫn tìm được?

Sinh viên sẽ hiểu ý nghĩa của chứng minh tốt hơn khi đã chứng kiến hiện tượng cần giải thích qua ví dụ.

### `lec12-s01-05`

Phép so sánh 4.400 ms với 1.000 ms đã tạo được động cơ học tập rõ ràng.

Nên giữ giới hạn của kết luận trong trường hợp quét hết bảng. Theo Thuật toán 12.5 của `ghi-chu.md`, tra cứu theo khóa chính cho phép dừng sớm khi đã tìm thấy bản ghi. Vì vậy, 44 ms là chi phí quét hết 400 khối, cũng là chi phí trường hợp xấu nhất của phép quét trong mô hình này.

Bản hiện tại dùng cụm “quét cả bảng”, đã tránh được phần lớn nguy cơ hiểu sai này.

---

## 8. Kết luận và thứ tự sửa đề nghị

Bản sau chỉnh sửa đã tiến bộ rõ rệt ở tính chính xác của công thức số khối, điều kiện tìm nhị phân và cách trình bày giới hạn thời gian.

Tôi đề nghị hoàn thiện theo thứ tự sau:

1. **`lec12-s01-05`** — Nêu rõ truy vấn theo khóa chính và một giây thời gian đĩa. Đây là sửa đổi quan trọng nhất.
2. **`lec12-s01-02`, `lec12-s01-05`, `lec12-s02-03`** — Làm rõ vai trò của 44 ms và nơi giải thích phép tính gồm một lần định vị, 400 lần truyền.
3. **`lec12-s01-02`** — Bổ sung điều kiện lấp đầy của công thức số khối hoặc giới hạn phép tính trong ví dụ `takes`.
4. **`lec12-s01-02`** — Đổi “dãy xếp” thành “dãy đã xếp”, nhóm hai hàng tìm nhị phân.
5. **`lec12-s01-03`, `lec12-s01-04`** — Làm rõ động từ của mục tiêu 4 và phân cấp thị giác giữa trang mục tiêu với mục lục.

Không cần tăng số trang, thay đổi thứ tự hay đưa thêm hình vào mạch mở đầu.

Sau các chỉnh sửa này, kết quả học tập mong muốn sau tám phút có thể được kiểm tra bằng lời kể sau:

> Bảng đăng ký học có 10.000 bản ghi, mỗi khối chứa 25 bản ghi nên cần 400 khối. Mỗi giây có 100 lượt tìm một đăng ký theo khóa chính, tức là trung bình mỗi lượt chỉ có 10 ms thời gian đĩa. Nếu lượt nào cũng quét hết bảng thì cần 4.400 ms trong khi đĩa chỉ có 1.000 ms. Em cần tìm cách biết trước khối nào đáng đọc, rồi tính xem cách đó có đủ nhanh hay không. Bước tiếp theo là hiểu vì sao quét 400 khối liền nhau mất 44 ms.

Đây là mức hiểu phù hợp với vai trò của mạch mở đầu. Các mạch chuyên môn tiếp theo sẽ cung cấp cách chạy thuật toán, lập luận tính đúng và phân tích chi phí.

## 9. Chấm điểm bản sau chỉnh sửa

Điểm dưới đây đánh giá năm trang hiện tại, trước khi áp dụng các đề xuất mới. Ba tiêu chí được tác giả miễn trong điều kiện dừng của vòng rà soát vẫn được chấm đầy đủ theo yêu cầu. Các hình dự kiến ở mạch sau không được cộng vào điểm trực quan hóa của mạch 1.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7 |

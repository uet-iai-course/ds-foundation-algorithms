# Nhận xét của Codex: mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-zz-codex-frozen.html` tại `c1bf9a0` cộng thay đổi chưa commit; 12 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach4-2026-12-21-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục băm" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Mạch 4. Chỉ mục băm

*Bài 12 – Giải thuật nền tảng của Khoa học dữ liệu, học kỳ 1, 2026–2027.*

Báo cáo dựa trên 12 ảnh chụp hiện tại, đối chiếu công thức với `mach.md`, kiến thức đã học với `cac-mach-khac.md` và các đề xuất vòng trước với `nhan-xet-truoc.md`. Tôi không truy cập được phiên bản trên website. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên các nhận xét về trình tự xuất hiện trong từng trang chỉ dựa trên trạng thái cuối của ảnh.

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi theo khóa mà chỉ phải đọc một hoặc hai khối đĩa để đáp ứng yêu cầu 10 ms mỗi truy vấn đã đặt ra ở đầu bài. Băm giúp tính ra nơi cần tìm, nhưng khi bảng dữ liệu lớn lên, các thùng có thể bị tràn và việc tìm kiếm lại chậm đi. Phần này đi từ băm tĩnh đến băm mở rộng, học cách tách riêng thùng bị đầy rồi giải thích vì sao sau nhiều lần chèn vẫn tìm được đúng nơi chứa bản ghi.

## 1.2. Các phương pháp và thuật toán

### A. Tìm kiếm bằng B+-Tree — `lec12-s04-00`

**Ý tưởng.** Dùng các khóa phân cách để lần theo một đường từ gốc xuống lá, rồi lấy địa chỉ bản ghi.

Từ mạch trước, em đã biết cách làm.

1. Đọc nút gốc, so sánh khóa cần tìm với các mốc trong nút.
2. Chọn một con trỏ và đọc nút tiếp theo.
3. Lặp lại cho đến lá.
4. Tìm khóa trong lá, lấy con trỏ đến bản ghi.
5. Đọc khối dữ liệu chứa bản ghi.

Với cây bốn mức và bộ đệm rỗng trong ví dụ `takes` ở `lec12-s03-07`, em phải đọc bốn khối của cây và một khối dữ liệu.

Bây giờ em muốn biết có cách nào bỏ qua những lần đọc trung gian ấy khi đã biết chính xác khóa cần tìm hay không.

### B. Băm tĩnh — `lec12-s04-01`

**Ý tưởng.** Dùng khóa để tính trực tiếp số hiệu thùng chứa bản ghi.

Em tìm một giảng viên như sau.

1. Chuẩn bị tám thùng chính, đánh số từ 0 đến 7. Mỗi thùng chiếm một khối và chứa được hai bản ghi.
2. Cộng các chữ số của mã giảng viên.
3. Chia tổng cho tám, lấy phần dư.
4. Đọc thùng có số hiệu bằng phần dư.
5. Tìm mã cần thiết trong thùng và theo con trỏ sang thùng tràn nếu cần.

Em nhìn thấy ba trường hợp trên hình.

- **22222** được dẫn đến thùng 2, đọc một khối.
- **15151** được dẫn đến thùng 5, nằm ngay trong thùng chính.
- **98345** cũng được dẫn đến thùng 5, nhưng phải đọc thêm thùng tràn mới gặp.

Em cũng hiểu cách chèn. Khi 58583 đến, thùng 5 đã đầy nên phải nối thêm một thùng. Khi 98345 đến, thùng vừa nối còn chỗ nên dùng luôn.

Cách này giúp em tính được nơi bắt đầu tìm ngay từ khóa. So với B+-Tree, em tránh được việc lần lượt đọc các nút trên đường xuống lá.

Có một điều em thắc mắc. Ở mạch trước, em đã học ID là khóa chính. Vậy khi tìm 15151 và đã gặp ngay trong khối đầu tiên, vì sao hình vẫn tính hai khối như tìm 98345? Lý do phải tiếp tục đọc trong truy vấn này — **không rút ra được từ trang chiếu** (`lec12-s04-01`). Em chỉ biết hình đang áp dụng quy ước đọc cả chuỗi.

### C. Dự phòng dung lượng cho băm tĩnh — `lec12-s04-02`

**Ý tưởng.** Cấp thêm một số thùng ngay từ khi tạo bảng để dữ liệu có chỗ tăng lên.

Em làm như sau.

1. Tính số thùng tối thiểu theo số bản ghi và sức chứa mỗi thùng.
2. Cấp thêm 20% số thùng.
3. Phân các bản ghi vào những thùng này bằng hàm băm.
4. Giữ nguyên số thùng chính khi dữ liệu tăng.
5. Nối thêm thùng tràn ở những nơi không còn chỗ.

Ban đầu mỗi thùng nhận trung bình khoảng 21 bản ghi trong khi chứa được 25. Khi số bản ghi tăng gấp mười, mỗi thùng phải gánh trung bình hơn 208 bản ghi.

Em hiểu vì sao dự phòng chỉ giúp được một thời gian. Số thùng chính cố định khiến phần dữ liệu tăng thêm phải nằm trong các chuỗi tràn.

Em cũng nhận thấy hình giảng viên ở trang trước có thùng 4 rỗng trong khi thùng 5 đã tràn. Như vậy, toàn bảng còn chỗ vẫn có thể xảy ra tràn ở một thùng cụ thể.

### D. Băm mở rộng và tra cứu — `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-08`, `lec12-s04-08b`

**Ý tưởng.** Dùng một số bit đầu của mã băm để tra bảng địa chỉ, nhờ đó có thể chia riêng một thùng quá đông thành hai thùng.

Em hiểu ví dụ đầu tiên như sau.

1. Ban đầu chỉ có một thùng, trong đó đã có Srinivasan và Wu.
2. Mozart đến khi thùng đã đầy.
3. Em nhìn bit đầu tiên của mã băm theo khoa.
4. Mozart có bit đầu bằng 0, còn Srinivasan và Wu có bit đầu bằng 1.
5. Em tạo hai nhóm, một nhóm ứng với mỗi giá trị của bit đầu.
6. Bảng địa chỉ bây giờ có hai dòng, dẫn đến hai thùng.

Khi bảng lớn hơn, nhiều dòng địa chỉ có thể cùng dẫn đến một thùng. Vì vậy có thể tăng số dòng của bảng địa chỉ mà vẫn giữ nguyên những thùng chưa cần tách.

Ở trạng thái cuối, em tìm giảng viên khoa Physics như sau.

1. Lấy mã băm của Physics, bắt đầu bằng `1001`.
2. Bảng đang dùng ba bit nên lấy `100`.
3. Tra dòng `100` trong bảng địa chỉ.
4. Đi theo con trỏ đến thùng chứa Einstein và Gold.
5. Đọc một khối dữ liệu.

Với Comp. Sci., em tra dòng `111`, đọc thùng chứa Srinivasan và Katz, rồi đọc tiếp thùng tràn chứa Brandt. Tổng cộng hai khối.

So với băm tĩnh, em có thêm một bảng địa chỉ trung gian. Nhờ bảng này, khi cần thêm chỗ em có thể thay đổi đường dẫn đến một nhóm bản ghi mà vẫn giữ nguyên nhiều nhóm khác.

Em còn ba điều chưa rõ.

- Cách tính từ tên khoa Music ra chuỗi bit bắt đầu bằng `0011` — **không rút ra được từ trang chiếu** (`lec12-s04-03`). Em vẫn thực hiện được ví dụ nếu coi mã băm là dữ liệu cho sẵn.
- Vì sao đường tra ở `lec12-s04-08` dùng đầu vào Mozart trong khi đang băm theo khoa — **không rút ra được từ trang chiếu** (`lec12-s04-08`).
- Khi hai khoa khác nhau cùng được dẫn đến một thùng, em phải kiểm tra và loại những bản ghi nào trước khi trả kết quả — **không rút ra được từ trang chiếu** qua đường tra minh họa (`lec12-s04-08`, `lec12-s04-08b`). Em có thể suy luận từ định nghĩa phép chọn ở mạch trước, nhưng chưa thấy thao tác này được thực hiện trong ví dụ băm.

### E. Chèn vào bảng băm mở rộng — `lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`, `lec12-s04-08b`

**Ý tưởng.** Khi thùng đầy, kiểm tra xem còn có thể phân biệt các bản ghi bằng mã băm hay không, rồi tìm cách tạo thêm chỗ cho riêng nhóm bản ghi đó.

Dựa vào lưu đồ, em thực hiện từng bước.

1. Tra bảng địa chỉ để tìm thùng mà bản ghi mới phải đi vào.
2. Nếu còn chỗ, chèn bản ghi và kết thúc.
3. Nếu thùng đầy, kiểm tra xem mọi bản ghi trong thùng và bản ghi mới có cùng toàn bộ mã băm hay không.
4. Nếu giống nhau hoàn toàn, dùng thùng tràn vì xem thêm bit cũng không thể chia chúng thành các nhóm khác nhau.
5. Nếu vẫn có thể phân biệt, kiểm tra có bao nhiêu địa chỉ đang dẫn đến thùng đầy.
6. Nếu chỉ có một địa chỉ, nhân đôi bảng địa chỉ bằng cách sao chép các con trỏ. Các bản ghi vẫn nằm trong các thùng cũ.
7. Nếu đã có nhiều địa chỉ dẫn đến thùng đầy, có thể bỏ qua bước nhân đôi.
8. Tách thùng theo bit ngay sau phần đầu đã xác định thùng cũ. Chia cả các địa chỉ lẫn các bản ghi theo bit ấy.
9. Tra lại bảng với bản ghi đang chờ chèn.

Em theo dõi được các trường hợp sau.

- **Einstein** ở `lec12-s04-06`. Thùng chứa Srinivasan và Wu đã đầy và chỉ có một địa chỉ. Em nhân đôi bảng, rồi chia theo bit thứ hai. Wu và Einstein vào `10`, Srinivasan vào `11`.
- **El Said** ở `lec12-s04-06`. Thùng `11` còn chỗ nên em chèn trực tiếp.
- **Gold** ở `lec12-s04-06`. Thùng `10` đầy. Em nhân đôi bảng và chia theo bit thứ ba. Einstein và Gold vào `100`, Wu vào `101`.
- **Katz** ở `lec12-s04-07`, `lec12-s04-08`. Em tra `111`, gặp thùng đầy nhưng đã có hai địa chỉ `110` và `111` cùng dẫn đến nó. Em chỉ cần tách thùng. El Said vào `110`, Srinivasan và Katz vào `111`.
- **Brandt** ở `lec12-s04-08b`. Ba người cùng khoa Comp. Sci. có cùng toàn bộ mã băm. Em nối thùng tràn vì không thể chia họ bằng cách xem thêm bit.
- **Kim** ở `lec12-s04-08b`. Em thấy bảng vẫn dùng ba bit, thùng Mozart và Crick nhận hai địa chỉ, thùng Kim nhận hai địa chỉ. Em có thể suy ngược rằng thùng cũ đã được chia theo bit thứ hai.

Cách này tạo thêm chỗ đúng nơi cần thiết. Lần tìm sau, bảng địa chỉ đưa em đến nhóm nhỏ hơn, nhờ đó tránh được nhiều trường hợp phải đọc cả chuỗi tràn.

**Những trường hợp em chưa tự chạy được trọn vẹn**

- Trạng thái cụ thể ngay trước khi Kim đến và diễn biến các lần chèn Crick, Singh, Califieri — **không rút ra được từ trang chiếu** (`lec12-s04-08b`). Em thấy kết quả cuối và có thể dựng một thứ tự phù hợp, nhưng không biết chính xác thứ tự bài giảng đã dùng.
- Em hiểu có mũi tên “thử lại”, nhưng chưa thấy tình huống tách xong mà bản ghi vẫn chưa chèn được. Diễn biến của trường hợp phải tách liên tiếp — **không rút ra được từ trang chiếu** qua các ví dụ hiện có (`lec12-s04-05`, `lec12-s04-08b`).
- Nếu một thùng đã nối tràn rồi có bản ghi mang mã băm khác đến, cần xử lý các bản ghi trong chuỗi tràn như thế nào khi tách — **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-08b`).

## 1.3. Các công thức chính

### A. Số khối cần đọc — `lec12-s04-00`

B+-Tree bốn mức đọc năm khối. Em biết từ mạch trước rằng bốn khối thuộc đường đi trong cây, khối thứ năm chứa bản ghi.

Băm đọc một khối khi thùng không tràn. Em hiểu điều này khi thùng chứa trực tiếp bản ghi và việc xác định địa chỉ không cần đọc thêm khối đĩa.

Với băm mở rộng, điều kiện bảng địa chỉ nằm trong bộ nhớ chỉ hiện rõ ở `lec12-s04-08`. Nếu bảng địa chỉ cũng nằm trên đĩa thì phép so sánh thay đổi ra sao — **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-08`).

### B. Hàm băm và chi phí đọc chuỗi — `lec12-s04-01`

\[
h(98345)=(9+8+3+4+5)\bmod 8=29\bmod 8=5.
\]

- `98345` là mã cần tìm.
- `29` là tổng các chữ số.
- `8` là số thùng chính.
- `5` là phần dư, dùng làm số hiệu thùng cần đến.

Từ mạch 1 và mạch 2, em đã biết một lần định vị mất 4 ms và truyền một khối mất 0,1 ms.

\[
1(4+0{,}1)=4{,}1\text{ ms}.
\]

Đây là chi phí đọc một khối ở thùng 2.

\[
(1+\underbrace{1}_{c})(4+0{,}1)=8{,}2\text{ ms}.
\]

Số 1 đầu tiên là thùng chính. \(c\) là số thùng tràn, ở đây bằng 1. Mỗi khối được tính một lần định vị và một lần truyền.

Em dùng kết quả này để tính thời gian **đọc hết chuỗi**. Em chưa thể dùng độ dài chuỗi để khẳng định mọi lần tìm thành công đều mất từng ấy thời gian.

### C. Số thùng và tải trung bình — `lec12-s04-02`

\[
n_B=\frac{10\,000}{25}(1+0{,}2)=480.
\]

- \(n_r=10\,000\) là số bản ghi ban đầu của bảng đăng ký học.
- \(f_r=25\) là số bản ghi chứa được trong một khối.
- Chia hai số này được 400 khối tối thiểu.
- \(d=0{,}2\) là phần dự phòng thêm 20% so với số thùng tối thiểu.
- \(n_B=480\) là số thùng chính được cấp.

\[
10\,000/480\approx20{,}8<25.
\]

Mỗi thùng nhận trung bình khoảng 20,8 bản ghi, thấp hơn sức chứa.

Khi bảng tăng lên 100.000 bản ghi,

\[
100\,000/480\approx208{,}3.
\]

Em chia số bản ghi mới cho số thùng chính vẫn giữ nguyên để tính tải trung bình.

\[
\left\lceil208{,}3/25\right\rceil=9=1+8.
\]

Chia tải trung bình cho sức chứa rồi làm tròn lên vì phải sử dụng nguyên khối. Lượng dữ liệu cỡ đó cần chín khối, gồm một khối chính và tám khối tràn.

\[
9(4+0{,}1)=36{,}9\text{ ms}.
\]

Nếu đọc hết một chuỗi dài chín khối rời thì thời gian là 36,9 ms, vượt mức 10 ms ở đầu bài.

Các bản ghi thực tế phân bố giữa 480 thùng như thế nào và thời gian trung bình của một lần tìm thành công là bao nhiêu — **không rút ra được từ trang chiếu** (`lec12-s04-02`).

### D. Hai độ sâu và phép cập nhật — `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-05`

- \(v\) là giá trị khóa tìm kiếm.
- \(h(v)\) là mã băm của khóa.
- \(g\) cho biết cần lấy bao nhiêu bit đầu để chọn một dòng của bảng địa chỉ.
- \(g_j\) cho biết bao nhiêu bit đầu xác định thùng \(j\).

\[
g\leftarrow g+1.
\]

Em xem thêm một bit khi tra bảng. Mỗi địa chỉ cũ có hai cách nối thêm bit, nên số dòng tăng gấp đôi.

\[
g_j\leftarrow g_j+1.
\]

Em dùng thêm một bit để chia thùng cũ. Qua hình Einstein và Katz, em thấy cả hai thùng con đều có độ sâu tăng thêm một.

Ở thời điểm vừa học hai định nghĩa, vì sao cần hai số khác nhau — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-04`). Đến hình Einstein ở `lec12-s04-06`, em mới nhìn thấy trường hợp bảng dùng hai bit nhưng thùng Mozart chỉ cần một bit.

### E. Số địa chỉ khi chèn Einstein — `lec12-s04-06`

\[
1\longrightarrow2\longrightarrow1.
\]

Em đếm số dòng địa chỉ đang trỏ đến thùng nhận Einstein.

1. Trước khi nhân đôi có một dòng.
2. Sau khi nhân đôi có hai dòng cùng trỏ đến thùng đầy.
3. Sau khi tách, mỗi thùng con nhận một dòng.

Ba số này đếm các con trỏ từ bảng địa chỉ. Em không dùng chúng để đếm bản ghi.

### F. Ba bất biến — `lec12-s04-04b`

**I1. Giới hạn độ sâu**

\[
g_j\le g.
\]

Số bit dùng để xác định thùng không thể nhiều hơn số bit đã dùng để chọn dòng của bảng.

**I2. Số địa chỉ dẫn đến một thùng**

\[
2^{g-g_j}.
\]

Em hiểu công thức này rõ hơn sau khi xem hình ở `lec12-s04-08`.

- \(g\) là số vị trí bit trong địa chỉ.
- \(g_j\) vị trí đầu đã được cố định bởi tiền tố của thùng.
- \(g-g_j\) là số vị trí còn tự do.
- Mỗi vị trí tự do có hai khả năng, nên em lấy 2 lũy thừa số vị trí ấy.

Kết quả cho biết có bao nhiêu dòng địa chỉ cùng dẫn đến thùng.

**I3. Điều kiện đặt bản ghi**

Mã băm của mọi bản ghi trong thùng phải bắt đầu bằng tiền tố xác định thùng đó. Em dùng điều kiện này để kiểm tra xem một bản ghi đã được đưa vào đúng nơi chưa.

**Ví dụ Mozart**

\[
2^{1-1}=1\longrightarrow
2^{2-1}=2\longrightarrow
2^{3-1}=4.
\]

Độ sâu của thùng Mozart vẫn bằng 1, trong khi bảng địa chỉ lần lượt dùng một, hai và ba bit. Vì thế số địa chỉ dẫn đến thùng Mozart tăng từ một lên hai rồi bốn.

Bản ghi Mozart vẫn chỉ có một bản.

**Hai trường hợp quyết định nhân đôi**

\[
g_j=g\Rightarrow2^{g-g_j}=1.
\]

Chỉ một dòng dẫn đến thùng. Muốn chia thành hai nhóm địa chỉ thì phải tạo thêm dòng.

\[
g_j<g\Rightarrow2^{g-g_j}\ge2.
\]

Đã có ít nhất hai dòng dẫn đến thùng nên có thể chia những dòng hiện có.

### G. Đếm địa chỉ sau Katz và Kim — `lec12-s04-08`, `lec12-s04-08b`

Sau khi chèn Katz,

\[
2^{3-2}=2\longrightarrow2^{3-3}=1.
\]

Thùng cũ của Srinivasan có hai địa chỉ. Sau khi tách, mỗi thùng con nhận một địa chỉ.

\[
2^{3-1}=4.
\]

Thùng Mozart vẫn có bốn địa chỉ vì chỉ cố định bit đầu.

\[
4+1+1+1+1=8=2^3.
\]

Em cộng số địa chỉ của năm thùng chính để kiểm tra đủ tám dòng trong bảng.

Ở trạng thái cuối,

\[
\underbrace{2}_{[\text{Mozart, Crick}]}
+\underbrace{2}_{[\text{Kim}]}
+1+1+1+1=8=2^3.
\]

Bốn địa chỉ của thùng Mozart trước đây đã được chia đôi. Hai địa chỉ dẫn đến Mozart và Crick, hai địa chỉ dẫn đến Kim. Bốn thùng chính còn lại mỗi thùng nhận một địa chỉ.

Em thấy thùng tràn của Brandt không được cộng thêm vì nó được tìm qua thùng chính, không có dòng địa chỉ riêng.

### H. Các công thức trong chứng minh — `lec12-s04-09`

\[
g_j<g\Rightarrow g_j+1\le g.
\]

Trước khi tách, độ sâu thùng nhỏ hơn độ sâu bảng. Tăng độ sâu thùng thêm một vẫn không vượt độ sâu bảng.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Khi nhân đôi bảng, mỗi địa chỉ cũ sinh ra hai địa chỉ mới. Số địa chỉ dẫn đến mỗi thùng tăng gấp đôi, còn dữ liệu trong thùng giữ nguyên.

\[
2^{g-(g_j+1)}=\frac12\,2^{g-g_j}.
\]

Khi chỉ tách thùng, mỗi thùng con nhận một nửa số địa chỉ cũ.

Em nhìn thấy trên hình Einstein rằng các địa chỉ và bản ghi được chia theo cùng một bit. Vì thế Wu và Einstein có thể đi cùng nhau, còn Srinivasan được đưa sang thùng khác.

Em hiểu ý tưởng bảo toàn số địa chỉ và tiền tố trong ví dụ. Lập luận tổng quát vì sao các địa chỉ vẫn liên tiếp sau mọi lần nhân đôi, cách bao quát bản ghi trong chuỗi tràn và bước suy luận cuối cùng từ ba bất biến đến tính đúng của phép tra cứu — **không rút ra được từ trang chiếu** một cách đầy đủ (`lec12-s04-09`).

# 2. Đánh giá tổng thể sau chỉnh sửa

**Bản này đã tiến bộ rõ rệt so với vòng trước.** Ba thay đổi có giá trị nhất là tách riêng ví dụ `takes`, bổ sung trạng thái cuối có Kim và Brandt, và minh họa hai phép biến đổi trong chứng minh.

Đặc biệt, trang mới `lec12-s04-08b` giải quyết đồng thời nhiều thiếu hụt của vòng trước. Sinh viên đã có thể thấy một trường hợp phải nối tràn trong băm mở rộng, một trường hợp cần chọn bit nằm giữa địa chỉ và hai truy vấn có chi phí khác nhau trên cùng cấu trúc.

Tuy nhiên, bản mới vẫn còn hai khoảng cách quan trọng.

1. **Giữa nhìn thấy kết quả và tự thực hiện được thuật toán.** Điển hình là Kim. Hình cuối đúng, nhưng sinh viên phải tự dựng lại trạng thái trước khi tách mới thấy tại sao chọn bit thứ hai.
2. **Giữa chi phí đọc cả chuỗi và chi phí của một truy vấn cụ thể.** Điển hình là 15151. Đây là đề xuất đã được bổ sung vào hình nhưng chưa đạt mục đích sư phạm của lần góp ý trước.

Tôi đã kiểm tra phép băm của cả 12 mã giảng viên và mô phỏng một thứ tự chèn phù hợp với trạng thái cuối của bảng băm mở rộng. Các vị trí bản ghi, số địa chỉ, độ sâu và phép chia thùng trong hình đều nhất quán.

Ngoài ra, việc được xem `cac-mach-khac.md` làm thay đổi một phần đánh giá so với vòng trước. Sinh viên đã học \(n_r,f_r,t_S,t_T\), mô hình chi phí I/O và đường tìm kiếm B+-Tree. Không cần giảng lại toàn bộ những kiến thức này. Nên tập trung vào những giả thiết mới phát sinh khi chuyển sang băm.

# 3. Đối chiếu với các đề xuất lần trước

## 3.1. Những đề xuất đã thực hiện tốt

### Tách riêng ví dụ bảng đăng ký học — `lec12-s04-01`, `lec12-s04-02`

**Mức độ thực hiện: tốt.**

Bản trước dồn hai ví dụ có quy mô và sức chứa khác nhau vào cùng một trang. Bản này đã dành riêng một trang cho `takes`.

Các cải thiện cụ thể gồm:

- Giải thích \(d=0{,}2\) là dự phòng thêm 20% số thùng.
- Gắn \(n_r,f_r,d\) trực tiếp với các số trong công thức.
- Bổ sung tải trung bình ban đầu 20,8 bản ghi mỗi thùng.
- Tính tiếp chi phí 36,9 ms khi chuỗi dài chín khối.

Nhờ đó, sinh viên có thể theo dõi quá trình từ cấp phát ban đầu đến hậu quả khi dữ liệu tăng.

Phần còn thiếu là hình chuỗi chín khối và lời giải thích chính xác phạm vi của kết quả 36,9 ms.

### Đưa ví dụ Einstein lên trước bất biến — `lec12-s04-06`, `lec12-s04-04b`

**Mức độ thực hiện: khá tốt.**

Trang bất biến đã được chuyển xuống sau Einstein, El Said và Gold. Đây là thay đổi đúng hướng.

Khi gặp công thức \(2^{g-g_j}\), sinh viên đã từng nhìn thấy một thùng nhận hai địa chỉ và một thùng được tách thành hai.

Dãy \(1\to2\to1\) ở `lec12-s04-06` cũng giúp sinh viên tập trung vào đại lượng cần đếm trước khi học biểu thức tổng quát.

Tuy nhiên, thuật toán và hai định nghĩa vẫn xuất hiện trước hình Einstein. Vì thế thay đổi thứ tự mới giải quyết được một phần vấn đề dẫn dắt.

### Minh họa trường hợp trùng toàn bộ mã băm — `lec12-s04-08b`

**Mức độ thực hiện: rất tốt.**

Vòng trước đề nghị bổ sung ba giảng viên cùng khoa Music. Bản mới dùng chính Srinivasan, Katz và Brandt thuộc Comp. Sci.

Lựa chọn này tốt vì tận dụng dữ liệu đang có trong ví dụ xuyên suốt.

Cụm “cùng giá trị băm 32 bit” cũng giải quyết được sự mơ hồ giữa trùng bốn bit đang hiển thị với trùng toàn bộ mã băm.

Hình nối Brandt từ thùng chứa Srinivasan và Katz cho sinh viên một lý do có thể quan sát được để chọn nhánh thùng tràn trong lưu đồ.

### Bổ sung truy vấn hoàn chỉnh trên bảng cuối — `lec12-s04-08b`

**Mức độ thực hiện: tốt.**

Hai đường tra Physics và Comp. Sci. giúp nối lại câu hỏi số khối đọc ở đầu mạch.

- Physics dẫn đến một thùng chính.
- Comp. Sci. dẫn đến thùng chính rồi thùng tràn.

So với đề xuất chỉ minh họa một truy vấn ở vòng trước, việc đặt hai truy vấn cạnh nhau còn có lợi hơn vì cho phép so sánh trực tiếp.

Nên bổ sung chi phí 4,1 ms và 8,2 ms ngay cạnh hai đường tra, đồng thời thể hiện bước kiểm tra khóa thực tế.

### Minh họa chứng minh bằng hình — `lec12-s04-09`

**Mức độ thực hiện: tốt đến rất tốt.**

Đây là một trong những cải thiện lớn nhất.

Hình mới cho thấy:

- Trước nhân đôi có một địa chỉ `1`.
- Sau nhân đôi có hai địa chỉ `10`, `11` cùng dẫn đến thùng cũ.
- Sau tách, các bản ghi và địa chỉ được phân theo cùng bit thứ hai.
- Einstein vẫn là bản ghi đang chờ cho đến khi thử lại.

Việc dùng lại Einstein giúp người học tập trung vào lý do thuật toán đúng mà không phải làm quen thêm dữ liệu.

Hai công thức đã có đối tượng cụ thể để kiểm tra bằng mắt. Phần cần bổ sung chủ yếu là vài câu lập luận tổng quát.

## 3.2. Những đề xuất đã thực hiện một phần

### Ba truy vấn trên hình băm tĩnh — `lec12-s04-01`

**Mức độ thực hiện: đã thêm dữ liệu, chưa đạt mục đích.**

15151 đã xuất hiện trên hình và trong công thức. Tuy nhiên, trang gộp 15151 với 98345 thành trường hợp cùng đọc hai khối.

Mục đích đề xuất lần trước là cho thấy hai khóa cùng băm vào một thùng có thể có chi phí tìm kiếm khác nhau.

Hiện sinh viên nhìn thấy 15151 ở ngay thùng chính nhưng vẫn được hướng dẫn tính hai khối. Nhãn “đọc cả chuỗi” khiến phép tính có phạm vi hợp lệ, song chưa trả lời được câu hỏi khi nào cần đọc cả chuỗi.

Đây là điểm nên sửa đầu tiên.

### Ví dụ chọn bit tách theo độ sâu cục bộ — `lec12-s04-08b`

**Mức độ thực hiện: đúng về dữ liệu, còn thiếu diễn biến.**

Kim là ví dụ rất phù hợp với đề xuất vòng trước.

Bảng đang dùng ba bit, còn thùng Mozart trước khi tách chỉ cần một bit. Do đó, phải tách bằng bit thứ hai.

Tình huống này thực sự phân biệt được hai cách hiểu:

- Dùng bit ngay sau tiền tố của thùng.
- Luôn dùng bit cuối của địa chỉ đang tra.

Tuy nhiên, trang chỉ trình bày kết quả sau khi tách. Không có hình thùng đầy trước Kim, không khoanh bit thứ hai, cũng chưa hỏi sinh viên phải chọn bit nào.

Giá trị sư phạm của dữ liệu mới vì thế chưa được khai thác hết.

### Đếm địa chỉ trước khi tổng quát hóa — `lec12-s04-06`, `lec12-s04-04b`, `lec12-s04-08`

**Mức độ thực hiện: một phần.**

Sinh viên đã được đếm \(1\to2\to1\) trước khi học bất biến. Đây là tiến bộ.

Tuy nhiên, hình giải thích rõ nhất cho phép trừ trong số mũ vẫn nằm ở `lec12-s04-08`, sau khi công thức đã được đưa ra.

Dãy của Mozart tăng từ một lên hai rồi bốn vẫn chưa có ba hình tương ứng đặt cạnh nhau.

### Kết thúc mạch bằng chi phí tra cứu — `lec12-s04-08b`, `lec12-s04-09`

**Mức độ thực hiện: một phần lớn.**

Trang trạng thái cuối đã đưa chi phí tra cứu trở lại. Sau đó, bài kết thúc bằng chứng minh.

Trình tự này hợp lý nếu muốn dùng chứng minh để giải thích kết quả vừa quan sát. Tuy nhiên, cần thêm câu kết nối trực tiếp giữa bất biến, đường tra và số khối thực sự phải đọc.

## 3.3. Những đề xuất chưa thấy được thực hiện

- **`lec12-s04-00`** — Hai đường tìm kiếm minh họa phép so sánh một khối với năm khối và các giả thiết đi kèm.
- **`lec12-s04-01`** — Khai thác thùng 4 rỗng để giải thích vì sao không thể tùy ý đưa bản ghi sang thùng khác.
- **`lec12-s04-03`** — Thể hiện đủ ba lần chèn đầu và nói rõ các mã băm theo khoa được cho sẵn.
- **`lec12-s04-04`** — Minh họa hai độ sâu khác nhau ngay tại trang định nghĩa.
- **`lec12-s04-05`** — Đồng bộ đầy đủ phần chữ với các điều kiện trong lưu đồ, phóng lớn lưu đồ và minh họa trường hợp phải thử lại nhiều lần.
- **`lec12-s04-06`** — Thể hiện riêng diễn biến nhân đôi và tách khi chèn Gold.
- **`lec12-s04-07`** — Bổ sung câu hỏi dẫn đường trước khi sinh viên chọn đáp án Katz.
- **`lec12-s04-08`** — Sửa đầu vào đường tra Mozart thành Music và phân biệt tổng số địa chỉ, thùng, bản ghi.
- **`lec12-s04-03` đến `lec12-s04-09`** — Thống nhất hoàn toàn màu biểu diễn độ sâu, bit mới, bản ghi chờ chèn và tăng kích thước các chi tiết phải đọc.

Ba trạng thái Einstein, câu hỏi Katz và điều kiện “mọi bit băm” trong lưu đồ tiếp tục là điểm mạnh. Các nội dung này đã được ghi nhận ở vòng trước nên không tính là cải thiện mới của vòng này.

# 4. Những điều cần sửa trước hết

## Ưu tiên 1. Phân biệt tìm một khóa chính với đọc hết chuỗi

**Trang `lec12-s04-01`, `lec12-s04-02`, `lec12-s04-08b`.**

Đây là vấn đề quan trọng nhất về độ chính xác trong cách diễn giải.

Sinh viên vừa học rằng ID của giảng viên là khóa chính. Nếu đã tìm thấy 15151 trong thùng đầu, các em có lý do chính đáng để dừng.

Trong khi đó, khi tìm tất cả giảng viên thuộc Comp. Sci., dù đã thấy Srinivasan và Katz, các em vẫn cần tiếp tục tìm Brandt.

Hai ví dụ hiện có đủ dữ liệu để dạy sự khác biệt này rất tốt.

### Hình đề xuất cho `lec12-s04-01`

Giữ nguyên tám thùng, nhưng chỉ làm nổi một đường tìm ở mỗi lượt.

**Lượt thứ nhất — Tìm 22222**

- Mũi tên đến thùng 2.
- Khoanh 22222.
- Chú thích “Gặp khóa, dừng”.
- Hiện kết quả một khối, 4,1 ms.

**Lượt thứ hai — Tìm 15151**

- Mũi tên đến thùng 5.
- Khoanh 15151 ngay trong thùng chính.
- Làm mờ đường xuống thùng tràn.
- Chú thích “ID duy nhất, đã tìm thấy”.
- Hiện kết quả một khối, 4,1 ms.

**Lượt thứ ba — Tìm 98345**

- Mũi tên đến thùng 5.
- Đánh dấu chưa thấy trong thùng chính.
- Đi tiếp xuống thùng tràn và khoanh 98345.
- Hiện kết quả hai khối, 8,2 ms.

Đặt câu hỏi:

> 15151 và 98345 cùng đi đến thùng 5. Vì sao số khối phải đọc khác nhau?

Sau khi sinh viên trả lời, có thể tổng quát hóa.

\[
T(v)=k(v)(t_S+t_T).
\]

Trong đó \(k(v)\) là số khối thực sự đọc khi tìm \(v\). Nếu phải đọc hết chuỗi thì \(k(v)=1+c\).

Ngay cả khi muốn giữ mô hình luôn đọc hết chuỗi để đơn giản hóa phân tích, cần ghi rõ đó là quy ước tính chi phí và cho sinh viên biết trường hợp khóa chính có thể dừng sớm.

### Đối chiếu tại `lec12-s04-08b`

Khi tìm Comp. Sci., đặt một dấu hỏi ngay sau thùng đầu tiên:

> Đã thấy hai giảng viên Comp. Sci. Có được dừng chưa?

Sau đó hiện Brandt.

Một cặp câu hỏi như vậy giúp sinh viên hiểu được sự khác nhau giữa tìm một giá trị khóa duy nhất và lấy mọi bản ghi thỏa điều kiện bằng.

## Ưu tiên 2. Cho sinh viên nhìn thấy nhu cầu sử dụng hai độ sâu trước khi học định nghĩa

**Trang `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-06`, `lec12-s04-04b`.**

Đây vẫn là hạn chế lớn nhất về dẫn dắt khái niệm.

Trước `lec12-s04-04`, sinh viên chỉ quan sát được hai tình huống:

- Trước Mozart, cả hai độ sâu bằng 0.
- Sau Mozart, cả hai độ sâu bằng 1.

Vì thế, khi đọc hai định nghĩa, các em có thể hỏi:

> Nếu số bit chọn dòng cũng là số bit xác định thùng thì tại sao phải đặt hai tên?

Trang `lec12-s04-04` có nhiều khoảng trắng, đủ để trả lời câu hỏi này bằng hình.

### Hình đề xuất

Dùng lại trạng thái sau khi chèn Einstein.

Bên trái vẽ bốn dòng địa chỉ. Bên phải vẽ ba thùng.

- `00`, `01` cùng trỏ đến Mozart.
- `10` trỏ đến Wu và Einstein.
- `11` trỏ đến Srinivasan.

Đặt hai câu hỏi lần lượt.

> Muốn chọn chính xác một trong bốn dòng địa chỉ, phải xem mấy bit?

> Muốn biết một bản ghi có thuộc thùng Mozart hay không, phải xem mấy bit?

Trên hai dòng `00`, `01`, tô tím cả hai vị trí bit để biểu diễn độ sâu toàn cục. Dùng ngoặc xanh lục ôm riêng bit đầu bằng 0 để biểu diễn tiền tố của thùng Mozart.

Sau khi sinh viên trả lời, mới hiện các định nghĩa.

\[
g=2,\qquad g_{\text{Mozart}}=1.
\]

Bổ sung:

\[
\text{Số dòng của bảng địa chỉ}=2^g.
\]

Câu chốt nên là:

> **Bốn dòng địa chỉ cùng quản lý ba thùng dữ liệu. Hai dòng có thể dẫn đến cùng một thùng.**

Hình này giúp sinh viên hiểu đồng thời lý do tồn tại của bảng địa chỉ, hai độ sâu và sự khác biệt giữa nhân đôi bảng với nhân đôi dữ liệu.

## Ưu tiên 3. Biến Kim thành ví dụ chủ đạo về chọn bit và thử lại

**Trang `lec12-s04-05`, `lec12-s04-08`, `lec12-s04-08b`.**

Đây là cải thiện có thể đạt được với rất ít dữ liệu mới.

### 3.1. Cho sinh viên tự chọn bit khi chèn Kim

Đề nghị dành một trạng thái trình chiếu riêng ngay trước hình cuối `lec12-s04-08b`.

**Khung 1 — Trước Kim**

Bảng có tám dòng, chỉ làm nổi bốn dòng:

- `000`
- `001`
- `010`
- `011`

Cả bốn cùng trỏ đến một thùng đầy chứa Mozart `0011` và Crick `0010`.

Bên ngoài là Kim `0100`, đang chờ chèn.

Ghi rõ:

\[
g=3,\qquad g_j=1.
\]

Đặt câu hỏi:

> Kim được dẫn đến dòng `010`. Khi tách thùng, em phải xem bit thứ hai hay bit thứ ba?

**Khung 2 — Khoanh bit quyết định**

- Mozart `0[0]11`
- Crick `0[0]10`
- Kim `0[1]00`

Khoanh bit thứ hai bằng màu nổi bật.

Giải thích bằng lời rằng bit đầu đã được dùng để xác định thùng cũ, nên bit tiếp theo cần xét là bit thứ hai.

**Khung 3 — Sau tách**

- `000`, `001` cùng dẫn đến thùng Mozart và Crick.
- `010`, `011` cùng dẫn đến thùng Kim.

Đặt phép tính ngay dưới hình.

\[
2^{3-1}=4
\longrightarrow
\underbrace{2^{3-2}}_{2}
+
\underbrace{2^{3-2}}_{2}.
\]

Bảng vẫn có tám địa chỉ. Chỉ một thùng được chia thành hai.

Điểm quan trọng của ví dụ này là **bảng đang tra bằng ba bit nhưng thùng được tách bằng bit thứ hai**.

### 3.2. Dùng một biến thể nhỏ để giải thích vì sao phải thử lại

Giữ nguyên trạng thái trước Kim, nhưng đặt thêm một câu hỏi giả định.

> Nếu bản ghi đến là X có mã bắt đầu bằng `0001` thay cho Kim thì điều gì xảy ra?

Không cần xây dựng lại toàn bộ bảng.

**Lần tách thứ nhất**

- Mozart `0[0]11`
- Crick `0[0]10`
- X `0[0]01`

Cả ba có bit thứ hai bằng 0.

Kết quả sau tách:

- Thùng `00` vẫn chứa Mozart và Crick, vẫn đầy.
- Thùng `01` rỗng.
- X vẫn đang chờ.

Đặt câu hỏi:

> Đã tạo thêm một thùng trống. Tại sao X vẫn chưa chèn được?

**Thử lại và tách lần thứ hai**

- Mozart `00[1]1`
- Crick `00[1]0`
- X `00[0]1`

Lần này bit thứ ba phân biệt được các bản ghi.

- `000` chứa X.
- `001` chứa Mozart và Crick.
- `010`, `011` cùng dẫn đến thùng `01` rỗng.

Độ sâu toàn cục vẫn bằng 3.

Tôi đã kiểm tra diễn biến này bằng mô phỏng. Hai lần tách đều không cần nhân đôi bảng.

Ví dụ ngắn này giúp sinh viên hiểu năm ý quan trọng:

1. Chọn bit theo độ sâu cục bộ.
2. Tách thùng có thể tạo ra một thùng rỗng.
3. Tạo thêm thùng chưa bảo đảm chèn được ngay.
4. Có thể tách nhiều lần khi độ sâu toàn cục giữ nguyên.
5. Mũi tên “thử lại” trong lưu đồ là một phần thiết yếu của thuật toán.

## Ưu tiên 4. Làm cho lưu đồ trở thành thuật toán sinh viên có thể tự chạy

**Trang `lec12-s04-05`.**

Lưu đồ hiện có các nhánh chính đúng. Tuy nhiên, điều kiện quan trọng nhất lại nằm trong phần hình có chữ rất nhỏ.

Cột bên trái ghi:

> Thùng đầy và \(g_j=g\): nhân đôi bảng, chép con trỏ.

Nếu chỉ đọc câu này, sinh viên sẽ xử lý sai trường hợp Brandt. Thùng chứa Srinivasan và Katz đã đầy và có độ sâu bằng độ sâu toàn cục, nhưng thuật toán phải chọn nối tràn.

### Đề xuất bố cục

Dành phần lớn diện tích cho lưu đồ. Giảm phần đầu vào, đầu ra xuống một dòng.

Sử dụng ba câu hỏi theo thứ tự sau.

1. **Thùng còn chỗ không?**
   - Có thì chèn và kết thúc.
   - Hết chỗ thì kiểm tra mã băm.
2. **Mọi bản ghi trong thùng và bản ghi mới có cùng toàn bộ mã băm không?**
   - Có thì chèn vào chuỗi tràn.
   - Không thì kiểm tra số địa chỉ.
3. **Chỉ có một địa chỉ dẫn đến thùng này không?**
   - Có thì nhân đôi bảng.
   - Có từ hai địa chỉ trở lên thì chuyển thẳng sang tách.

Sau đó thực hiện tách và thử lại.

Đặt công thức cập nhật ngay trong hoặc cạnh ô thao tác tương ứng.

- **Nhân đôi bảng** — tăng \(g\), sao chép con trỏ, giữ nguyên độ sâu các thùng.
- **Tách thùng** — dùng bit thứ \(g_j+1\), tăng độ sâu của cả hai thùng con, chia địa chỉ và bản ghi theo cùng bit.
- **Thử lại** — tra lại với bản ghi đang chờ chèn.

Gắn tên ví dụ bên cạnh từng nhánh:

- El Said — còn chỗ.
- Brandt — trùng toàn bộ mã băm.
- Einstein, Gold — nhân đôi rồi tách.
- Katz, Kim — chỉ tách.

Nếu trình bày thuật toán cho cả trường hợp đã có chuỗi tràn, cần ghi thêm rằng khi phân phối lại một thùng, phải xét cả những bản ghi thuộc chuỗi tràn của nó.

Câu cần đặt nổi bật nhất là:

> **Nhân đôi bảng tạo thêm địa chỉ. Tách thùng tạo thêm nơi chứa bản ghi.**

## Ưu tiên 5. Giúp sinh viên tự suy ra công thức đếm địa chỉ

**Trang `lec12-s04-04b`, `lec12-s04-06`, `lec12-s04-08`.**

Bản mới đã cải thiện thứ tự ví dụ và công thức. Bước tiếp theo là cho sinh viên tự tạo ra biểu thức.

### Hình thứ nhất — Đếm các tổ hợp

Sử dụng trạng thái trước Katz ở `lec12-s04-07`, chỉ giữ phần địa chỉ và các thùng liên quan.

Làm nổi lần lượt ba nhóm.

- `0**` gồm `000`, `001`, `010`, `011`, có bốn địa chỉ.
- `11*` gồm `110`, `111`, có hai địa chỉ.
- `100` chỉ có một địa chỉ.

Chú thích mỗi dấu `*` có thể nhận 0 hoặc 1.

Với thùng Mozart, đặt ngay dưới hình:

\[
\underbrace{3}_{\text{bit tra bảng}}
-
\underbrace{1}_{\text{bit cố định}}
=
\underbrace{2}_{\text{bit tự do}}.
\]

Hai bit tự do tạo ra bốn khả năng.

Sau đó mới tổng quát hóa:

\[
\boxed{\text{Số địa chỉ dẫn đến thùng }j=2^{g-g_j}}.
\]

Sinh viên lúc này có thể giải thích được phép trừ, cơ số 2 và ý nghĩa của kết quả.

### Hình thứ hai — Theo dõi riêng thùng Mozart

Giữ thùng Mozart ở cùng vị trí trong ba khung nhỏ.

1. Sau Mozart, có một địa chỉ `0`.
2. Sau Einstein, có hai địa chỉ `00`, `01`.
3. Sau Gold, có bốn địa chỉ `000`, `001`, `010`, `011`.

Đặt dãy công thức hiện có ngay dưới ba khung.

\[
2^{1-1}=1
\longrightarrow
2^{2-1}=2
\longrightarrow
2^{3-1}=4.
\]

Đặt câu hỏi:

> Mozart có được sao chép thành bốn bản ghi không? Vậy thứ gì đã tăng gấp bốn?

Sau đó nối trực tiếp công thức với quyết định trong thuật toán.

- Một địa chỉ dẫn đến thùng đầy thì cần tạo thêm địa chỉ trước khi tách.
- Từ hai địa chỉ trở lên thì có thể chia những địa chỉ hiện có.

Hai kết luận này áp dụng khi đã loại trừ trường hợp trùng toàn bộ mã băm.

# 5. Những điều nên hoàn thiện thêm trên từng trang

## `lec12-s04-00` — Làm rõ lợi ích và giới hạn của băm

Câu mở đầu hiện tại đưa ra được chênh lệch một khối với năm khối. Tuy nhiên, sinh viên vừa kết thúc mạch B+-Tree với ví dụ Katz đọc bốn khối. Cần ghi rõ đang quay lại ví dụ `takes` có cây bốn mức.

Đề nghị mở bằng câu hỏi:

> Với truy vấn tìm đúng một khóa, có thể tính ra khối cần đọc ngay từ khóa đó không?

Vẽ hai đường tìm kiếm cho cùng một truy vấn trên `takes`.

- B+-Tree gồm gốc, hai nút trong, lá và khối dữ liệu. Đánh số từ 1 đến 5.
- Băm gồm khóa, tính địa chỉ, thùng dữ liệu. Chỉ đánh số lượt đọc ở thùng dữ liệu.

Ghi ngắn gọn giả thiết bộ đệm cây rỗng, địa chỉ băm xác định được trong bộ nhớ và thùng không tràn.

Có thể thêm:

\[
20{,}5\text{ ms}\quad\text{và}\quad4{,}1\text{ ms}.
\]

Đặt vạch ngân sách 10 ms đã dùng ở đầu bài.

Cụm “bảng lớn thì tách thùng” cũng cần chính xác hơn. Tác nhân kích hoạt phép tách là một lần chèn gặp thùng đầy và mã băm còn khả năng phân biệt. Ngay cả bảng rất nhỏ cũng có thể gặp tình huống này.

## `lec12-s04-01` — Dùng thùng rỗng để dẫn sang băm mở rộng

Thùng 4 rỗng là một chi tiết có giá trị nhưng đang bị làm mờ.

Hãy đặt câu hỏi trực tiếp lên hình:

> Thùng 4 còn trống. Tại sao không đưa 98345 vào đó?

Sinh viên vừa tính được kết quả băm bằng 5 nên có thể tự trả lời. Lần tra sau vẫn dẫn đến thùng 5, trong khi bản ghi đã bị đặt sang thùng 4.

Đây là cơ hội để giới thiệu ý tưởng bất biến trước khi dùng thuật ngữ toán học.

> Có cách nào tạo thêm chỗ cho riêng nhóm quá đông mà lần tra sau vẫn tìm được đúng nơi không?

Câu hỏi này nối tự nhiên sang băm mở rộng.

## `lec12-s04-02` — Minh họa tải trung bình và giới hạn của phép ước lượng

Các phép tính trên trang đúng với cách diễn giải dung lượng cần để chứa lượng dữ liệu bằng tải trung bình.

Tuy nhiên, cần tránh để sinh viên suy ra hai kết luận quá mạnh.

- Tải trung bình 20,8 nhỏ hơn 25 không bảo đảm mọi thùng đều không tràn.
- Làm tròn lên sau khi lấy tải trung bình chưa cho biết chính xác độ dài chuỗi trung bình hoặc số khối trung bình của một lần tìm thành công.

### Hình đề xuất

Bên trái vẽ một thùng ban đầu có sức chứa 25, tô khoảng 21 ô.

Bên phải vẽ một chuỗi minh họa của thùng có 208 bản ghi.

- Một khối chính chứa 25 bản ghi.
- Bảy khối tràn đầy, mỗi khối 25 bản ghi.
- Một khối tràn cuối chứa 8 bản ghi.

Tổng cộng chín khối.

Đặt chú thích:

> Một thùng có tải gần mức trung bình cần chín khối. Đọc hết chuỗi này mất 36,9 ms.

Dùng từ “ước lượng” ngay cạnh phép tính chín khối.

Câu kết nên là:

> Khi số thùng chính cố định, dữ liệu tăng làm chuỗi tràn dài hơn và có thể khiến việc tìm kiếm vượt ngân sách 10 ms.

## `lec12-s04-03` — Thể hiện đủ ba lần chèn đầu

Tiêu đề nói ba lần chèn đầu, nhưng hình chủ yếu cho thấy hai trạng thái trước và sau Mozart.

Đề nghị thêm một dòng quy ước:

> Khóa tìm kiếm là tên khoa. Tên giảng viên dùng để nhận diện bản ghi. Hình chỉ hiện bốn bit đầu của mã băm 32 bit đã cho.

Sau đó cho hiện lần lượt:

1. Một thùng rỗng, chưa cần xem bit nào.
2. Srinivasan vào thùng, còn một ô.
3. Wu vào thùng, thùng đầy.
4. Mozart xuất hiện ở ngoài.

Dừng trước khi chia thùng và hỏi sinh viên có thể dùng đặc điểm nào của ba mã băm để chia chúng thành hai nhóm.

Nên thay câu “Thùng đầy thì dùng thêm một bit để chia đôi” bằng:

> Khi chèn vào thùng đầy, ta thử dùng thêm một bit để tách thùng nếu các mã băm còn phân biệt được.

Điều kiện này chuẩn bị cho trường hợp Brandt ở `lec12-s04-08b`.

## `lec12-s04-04b` — Trình bày bất biến như ba thao tác kiểm tra

Có thể chuyển tiêu đề thành câu hỏi:

> Một bảng địa chỉ đúng phải thỏa mãn những điều gì?

Trên hình bảng sau Gold, yêu cầu sinh viên thực hiện ba thao tác.

- **I1.** So sánh độ sâu ghi cạnh mỗi thùng với độ sâu ghi trên bảng.
- **I2.** Đếm các mũi tên cùng dẫn đến thùng, kiểm tra chúng xuất phát từ một nhóm địa chỉ liên tiếp.
- **I3.** Đối chiếu các bit đầu của từng bản ghi với tiền tố của thùng chứa nó.

Nên bỏ cách đánh số kép “1. (I1)”, “2. (I2)”, “3. (I3)”.

Câu “Giữ \(g\): \(g_j\) tăng 1, số mục giảm nửa” nên viết rõ đối tượng:

> Khi giữ nguyên độ sâu toàn cục và tách một thùng, mỗi thùng con nhận một nửa số địa chỉ của thùng cũ.

## `lec12-s04-06` — Giữ hình Einstein, mở rộng diễn biến Gold

Đây vẫn là một trong những trang tốt nhất về mô tả thuật toán.

Ba khung Einstein phân biệt rõ thời điểm tăng số địa chỉ với thời điểm phân phối lại dữ liệu.

Tuy nhiên, Gold làm bảng tăng từ bốn lên tám địa chỉ, sau đó trang câu hỏi Katz đã yêu cầu sinh viên đọc được toàn bộ bảng tám dòng. Bước chuyển này hiện bị nén vào một hàng kết quả.

### Hình đề xuất cho Gold

Giữ ba khung nhỏ cùng phong cách với Einstein.

1. Trước nhân đôi có **4 địa chỉ, 3 thùng**.
2. Sau nhân đôi có **8 địa chỉ, 3 thùng**.
3. Sau tách có **8 địa chỉ, 4 thùng**.

Ở khung giữa, làm nổi `100` và `101` cùng dẫn đến Wu và Einstein.

Ở khung cuối, khoanh bit thứ ba của cả ba mã.

- Wu `10[1]0`
- Einstein `10[0]1`
- Gold `10[0]1`

Đặt câu hỏi:

> Einstein và Gold giống nhau ở cả bốn bit đang nhìn thấy. Vì sao thùng vẫn tách được?

Vì Wu khác hai người này ở bit thứ ba.

Câu hỏi này giải thích rất tốt ý nghĩa của chữ “cả thùng” trong lưu đồ.

Cũng nên đổi tên cột “Đầy” thành “Đầy trước khi chèn?” và ghi rõ hai độ sâu trong bảng được lấy trước thao tác.

## `lec12-s04-07` — Giữ câu hỏi Katz và bổ sung bước suy luận

Bốn lựa chọn hiện tại tương ứng khá tốt với bốn nhánh xử lý.

Trước khi chọn đáp án, yêu cầu sinh viên chỉ vào hình và trả lời:

1. Katz tra dòng nào?
2. Thùng đích còn chỗ không?
3. Các bản ghi có cùng toàn bộ mã băm không?
4. Có bao nhiêu địa chỉ đang dẫn đến thùng này?

Sau đó mới chọn đáp án 2.

Có thể thêm câu hỏi phụ:

> Thùng Wu còn một ô trống. Tại sao không đưa Katz vào đó?

Câu hỏi này nối lại tình huống thùng 4 rỗng ở `lec12-s04-01` và giúp sinh viên sử dụng bất biến I3 trong một quyết định cụ thể.

## `lec12-s04-08` — Tách nhiệm vụ chèn Katz khỏi nhiệm vụ tra cứu

Trên trang mang tiêu đề chèn Katz, đường tra Mozart đang được nhấn khá mạnh. Hai tác vụ cạnh nhau có thể làm sinh viên mất tập trung vào thay đổi cần quan sát.

Nên chia thành hai trạng thái.

**Trạng thái thứ nhất — Chèn Katz**

- Làm nổi hai dòng `110`, `111` cùng dẫn đến một thùng.
- Khoanh bit thứ ba của El Said, Srinivasan và Katz.
- Chia thành hai thùng.
- Đưa Katz vào `111`.
- Hiện phép đếm từ hai địa chỉ xuống một địa chỉ mỗi thùng con.

**Trạng thái thứ hai — Kiểm tra toàn bảng**

Làm nổi bốn đường dẫn đến Mozart, rồi hiện:

> **8 dòng địa chỉ · 5 thùng chính · 7 bản ghi.**

Sửa đầu vào đường tra thành Music.

\[
\text{Music}
\to0011\ldots
\to001
\to\text{thùng chứa Mozart}.
\]

Mozart là bản ghi kết quả. Music là khóa dùng để băm.

## `lec12-s04-08b` — Tận dụng trạng thái cuối để dạy bước kiểm tra khóa

Đây là trang mới có tiềm năng sư phạm lớn nhất, nhưng hiện đang đảm nhiệm khá nhiều việc cùng lúc.

- Giải thích Brandt.
- Giải thích Kim.
- Trình bày hai truy vấn.
- Kiểm tra tổng số địa chỉ.
- Hoàn thiện bảng gồm 12 bản ghi.

Nên chia thành các lượt trình chiếu rõ ràng hoặc chuyển diễn biến Kim sang một trang riêng.

### Một truy vấn bổ sung rất có giá trị

Sau khi có trạng thái cuối, hãy tìm **Music**.

Mã băm của Music bắt đầu bằng `0011`, nên ba bit đầu là `001`.

Dòng này dẫn đến thùng chứa:

- Mozart `0011`.
- Crick `0010`.

Lúc này sinh viên nhìn thấy một điều quan trọng. Cả Mozart và Crick đều nằm trong thùng được tìm đến nhưng mã băm của hai người đã khác nhau ở bit thứ tư.

Bổ sung tên khoa vào hai bản ghi và đặt câu hỏi:

> Tìm giảng viên khoa Music. Có trả về cả Mozart và Crick không?

Sau khi kiểm tra tên khoa, chỉ Mozart được giữ lại.

Ví dụ này dạy được bước mà các đường tra Physics và Comp. Sci. hiện chưa thể hiện rõ.

> **Bảng địa chỉ giúp tìm thùng ứng viên. Sau khi đọc thùng, vẫn phải đối chiếu khóa thực tế.**

Ngoài ra, nên chốt trạng thái cuối bằng bốn đại lượng:

- 8 dòng địa chỉ.
- 6 thùng chính.
- 1 thùng tràn.
- 12 bản ghi.

Sinh viên có thể kiểm tra cả bốn con số trực tiếp trên hình.

## `lec12-s04-09` — Hoàn thiện lập luận chứng minh

Các hình mới đã giúp phần chứng minh dễ theo dõi hơn đáng kể.

Điều cần thêm là những câu giải thích tại sao phép nhân đôi và phép tách bảo toàn cả ba bất biến.

### Khởi tạo

Ghi rõ bảng có một địa chỉ rỗng dẫn đến một thùng rỗng, cả hai độ sâu bằng 0.

\[
2^{0-0}=1.
\]

### Nhân đôi

Bổ sung cạnh hình:

> Mỗi địa chỉ cũ sinh hai địa chỉ liên tiếp bằng cách nối thêm 0 và 1. Cả hai vẫn trỏ đến thùng cũ.

Vì vậy, số địa chỉ tăng gấp đôi, thứ tự liên tiếp được giữ và tiền tố của bản ghi không thay đổi.

### Tách thùng

Bổ sung:

> Ngay trước khi tách luôn có \(g_j<g\). Nếu ban đầu hai độ sâu bằng nhau thì bảng đã được nhân đôi.

Sau đó giải thích rằng các địa chỉ được sắp theo thứ tự nhị phân. Chia theo bit tiếp theo tạo ra hai đoạn liên tiếp, một đoạn ứng với 0 và một đoạn ứng với 1.

Các bản ghi được chia theo đúng bit ấy nên tiếp tục mang tiền tố của thùng mới.

Điều kiện tiền tố cũng áp dụng cho các bản ghi trong chuỗi tràn của thùng.

### Kết luận

Câu hiện tại “tra bảng chỉ đúng thùng” có thể được hoàn thiện thành:

> Mỗi bản ghi có mã băm mang tiền tố của thùng chứa nó. Mọi địa chỉ mang tiền tố ấy đều dẫn đến thùng đó. Vì vậy, tra bảng bằng mã băm của bản ghi sẽ dẫn trở lại đúng thùng hoặc chuỗi tràn cần kiểm tra.

Đây là bước suy luận kết nối ba bất biến với mục đích ban đầu của thuật toán.

# 6. Đề xuất tổ chức lại toàn mạch

Có thể giữ phần lớn 12 trang hiện tại. Thay đổi quan trọng nhất là đưa hình minh họa đến đúng thời điểm sinh viên cần dùng nó.

## Chặng 1. Có thể tìm một khóa chỉ bằng một lần đọc đĩa không?

**`lec12-s04-00`, `lec12-s04-01`, `lec12-s04-02`**

- Nhắc lại ngân sách 10 ms và đường tìm kiếm B+-Tree.
- Tính địa chỉ thùng từ ID.
- So sánh 22222, 15151 và 98345.
- Quan sát thùng 4 rỗng nhưng thùng 5 đã tràn.
- Xem hậu quả khi bảng đăng ký học tăng gấp mười.

Câu chuyển:

> Làm thế nào tạo thêm chỗ cho riêng một thùng quá đông mà vẫn biết phải tìm ở đâu?

## Chặng 2. Tự khám phá cấu trúc băm mở rộng

**`lec12-s04-03` và ba hình Einstein của `lec12-s04-06`**

- Chèn Mozart và chia theo bit đầu.
- Chèn Einstein và phát hiện cần thêm một bit.
- Nhân đôi bảng địa chỉ.
- Tách riêng thùng đầy.
- Quan sát thùng Mozart không di chuyển dù số dòng địa chỉ tăng.

Câu chuyển:

> Vì sao bảng đã dùng hai bit mà riêng thùng Mozart vẫn chỉ cần một bit?

## Chặng 3. Đặt tên và tìm quy luật

**`lec12-s04-04`, `lec12-s04-04b`**

- Đặt tên độ sâu toàn cục và độ sâu cục bộ trên hình vừa quan sát.
- Cho sinh viên đếm số địa chỉ.
- Giải thích bit cố định và bit tự do.
- Tổng quát hóa thành công thức.
- Phát biểu ba bất biến.

Câu chuyển:

> Khi gặp thùng đầy, làm thế nào biết đã có đủ địa chỉ để tách hay chưa?

## Chặng 4. Tự chạy thuật toán trên những trường hợp khác nhau

**`lec12-s04-05`, phần còn lại của `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`, `lec12-s04-08b`**

Mỗi bản ghi nên đảm nhiệm một nhiệm vụ học tập rõ ràng.

- **El Said** kiểm tra nhánh còn chỗ.
- **Gold** kiểm tra nhân đôi rồi tách.
- **Katz** kiểm tra chỉ tách, giữ nguyên độ sâu toàn cục.
- **Kim** kiểm tra chọn bit theo độ sâu cục bộ.
- **Brandt** kiểm tra trùng toàn bộ mã băm.
- **X giả định** kiểm tra vòng lặp thử lại.

Kết thúc chặng này, sinh viên có thể tự chạy thuật toán trên dữ liệu mới, chuẩn bị cho bài tập băm mở rộng ở mạch 7.

## Chặng 5. Vì sao tìm đúng và chi phí còn bao nhiêu?

**`lec12-s04-09` và hình tra cứu của `lec12-s04-08b`**

- Kiểm tra khởi tạo.
- Kiểm tra tác động của nhân đôi và tách lên các bất biến.
- Thực hiện lại truy vấn trên bảng vừa xây dựng.
- So sánh với ngân sách 10 ms ở đầu bài.

Hình kết thúc có thể gồm hai đường tra đang có cùng hai thanh thời gian:

- Physics — một khối, 4,1 ms.
- Comp. Sci. — hai khối, 8,2 ms.

Đặt một vạch dọc ở 10 ms.

Kết luận nên nêu rõ rằng khi bảng địa chỉ nằm trong bộ nhớ và thùng không tràn, truy vấn bằng có thể chỉ cần đọc một khối dữ liệu. Khi phải theo chuỗi tràn, chi phí tăng theo số khối thực sự đọc.

Có thể thêm một câu nối sang phần tiếp theo:

> Băm giúp tìm theo một giá trị cụ thể. Khi truy vấn cần kết hợp nhiều điều kiện, ta cần một cách khác để xác định các bản ghi phù hợp.

# 7. Trình bày trực quan và khả năng đọc trên lớp

## 7.1. Thống nhất màu của các đại lượng

**Trang `lec12-s04-03` đến `lec12-s04-09`.**

Màu tím cho \(g\) và xanh lục cho \(g_j\) đã được sử dụng khá hiệu quả trong nhiều công thức, đặc biệt ở trang bất biến và lời giải Katz.

Tuy nhiên, hình Einstein ở `lec12-s04-06` vẫn chưa duy trì đầy đủ hệ màu này.

Nên thống nhất:

- Tím cho độ sâu toàn cục và số bit dùng để tra bảng.
- Xanh lục cho độ sâu cục bộ và tiền tố cố định.
- Cam cho bit mới dùng để tách.
- Viền đậm cho thùng hoặc con trỏ đang thay đổi.
- Nét đứt cho bản ghi đang chờ chèn.
- Hai nền nhạt khác nhau cho bảng địa chỉ trong bộ nhớ và các thùng trên đĩa.

Nên kết hợp màu với ngoặc, khoanh bit và nhãn chữ để sinh viên vẫn phân biệt được khi máy chiếu có độ tương phản thấp.

## 7.2. Phóng lớn những chi tiết quyết định thuật toán

**Trang `lec12-s04-01`, `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`, `lec12-s04-08b`.**

Trong ảnh 1600 × 900, nhiều tên và chuỗi bit trong hình chỉ cao khoảng 15–17 pixel. Phần chữ chính lớn gần gấp đôi.

Những chi tiết nhỏ này lại quyết định người học có thể tự thực hiện thuật toán hay không.

Đặc biệt:

- `lec12-s04-01` đã tách `takes` sang trang khác nhưng hình tám thùng vẫn có thể phóng lớn thêm.
- `lec12-s04-03` còn nhiều khoảng trắng phía trên và dưới trong khi tên khoa, bit đầu và độ sâu khá nhỏ.
- `lec12-s04-04` có đủ khoảng trống để đưa hình minh họa hai độ sâu.
- `lec12-s04-05` nên dành phần lớn chiều ngang cho lưu đồ.
- `lec12-s04-06` nên phóng lớn từng trạng thái trước khi đặt ba hình cạnh nhau để tổng kết.
- `lec12-s04-08b` nên tách diễn biến Kim ra khỏi trạng thái tổng hợp cuối.

## 7.3. Giữ ổn định vị trí và làm nổi phần thay đổi

**Trang `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`, `lec12-s04-08b`.**

Các hình từ Katz đến trạng thái cuối đã có bố cục tương đối nhất quán. Đây là điểm nên giữ.

Trong từng lần biến đổi, nên làm rõ ba thời điểm:

1. Nhân đôi làm thay đổi bảng địa chỉ.
2. Tách làm thay đổi thùng đích và các con trỏ liên quan.
3. Thử lại đưa bản ghi đang chờ vào vị trí phù hợp.

Các thùng không bị tác động nên được giữ nguyên vị trí, chỉ giảm độ tương phản.

Cách trình bày này giúp sinh viên quan sát trực tiếp tính cục bộ của phép tách, một trong những lợi ích quan trọng nhất của băm mở rộng.

# 8. Kết luận và chấm điểm

Bản 12 trang đã giải quyết được nhiều đề xuất quan trọng của vòng trước. Đặc biệt, `lec12-s04-02`, `lec12-s04-08b` và hình mới ở `lec12-s04-09` đều có đóng góp thực chất vào khả năng tự học của sinh viên.

Điểm mạnh nhất hiện nay là **một tập dữ liệu xuyên suốt đã có đủ trường hợp để giải thích gần như toàn bộ thuật toán**. Phần lớn những việc cần làm tiếp theo là khai thác tốt hơn dữ liệu đang có.

Nếu chỉ thực hiện ba thay đổi trong vòng tiếp theo, tôi đề nghị ưu tiên:

1. **Sửa cách tính chi phí tìm 15151 và đối chiếu với truy vấn Comp. Sci.** tại `lec12-s04-01`, `lec12-s04-08b`.
2. **Đưa hình sau Einstein lên trang định nghĩa, cho sinh viên đếm bit tự do trước khi học công thức** tại `lec12-s04-04`, `lec12-s04-04b`.
3. **Minh họa đầy đủ lần chèn Kim và thêm biến thể phải tách hai lần** tại `lec12-s04-05`, `lec12-s04-08b`.

So với vòng trước, mạch dẫn dắt, trực quan hóa và sự cân bằng giữa trực giác với chứng minh đều đã tiến bộ. Ba tiêu chí có điều kiện đạt từ 9 trở lên vẫn còn những khoảng trống đã chỉ ra trong mục **Kể lại như sinh viên**, nhất là phạm vi công thức chi phí, quá trình chọn bit tách và cách xử lý sau khi tìm đến thùng ứng viên.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 9 |

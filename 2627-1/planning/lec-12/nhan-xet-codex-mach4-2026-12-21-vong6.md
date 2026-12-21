# Nhận xét của Codex: mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 10 trang (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach4-2026-12-21-vong5.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục băm" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo đánh giá sau chỉnh sửa – Mạch 4. Chỉ mục băm

*Bài 12 – Giải thuật nền tảng của Khoa học dữ liệu, học kỳ 1, 2026–2027.*

Báo cáo dựa trên 10 ảnh chụp được cung cấp, đối chiếu công thức với `mach.md` và nhận xét vòng trước trong `nhan-xet-truoc.md`. Tôi không truy cập được trang web khi kiểm tra. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên tôi chỉ đánh giá được thứ tự các trang và trạng thái cuối của mỗi trang.

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi theo khóa mà phải đọc càng ít khối đĩa càng tốt. Băm giúp tính được nơi cần tìm, nhưng khi dữ liệu tăng mà số thùng chính cố định, em có thể phải đọc thêm nhiều khối tràn. Phần này đi từ băm tĩnh đến cách dùng các bit của mã băm để tách riêng thùng quá đông, rồi giải thích vì sao sau nhiều lần chèn vẫn tìm được đúng thùng.

## 1.2. Các phương pháp và thuật toán

### A. B+-Tree – `lec12-s04-00`

Em biết một cây B+-Tree bốn mức trong ví dụ cần đọc năm khối để tìm một khóa. Đây là mốc để so sánh với băm.

Các bước tìm kiếm trên cây, khối thứ năm chứa gì và những giả thiết để có được con số năm — **không rút ra được từ trang chiếu** (`lec12-s04-00`).

### B. Băm tĩnh – `lec12-s04-01`

**Ý tưởng.** Tính trực tiếp số hiệu thùng từ khóa cần tìm.

Em thực hiện như sau.

1. Chuẩn bị tám thùng chính, đánh số từ 0 đến 7. Mỗi thùng trong hình chứa được hai bản ghi.
2. Cộng các chữ số của mã giảng viên.
3. Chia tổng cho tám, lấy phần dư.
4. Đến thùng có số hiệu bằng phần dư và tìm bản ghi.
5. Nếu chưa thấy và thùng có nối thêm khối tràn, tiếp tục tìm trong khối đó.

Tìm 22222 thì em đến thùng 2 và thấy ngay. Tìm 98345 thì em đến thùng 5, gặp 15151 và 33456 trước, sau đó phải đọc thêm khối tràn mới thấy 98345.

Em cũng nhìn thấy cách chèn khi thùng đã đầy. Bản ghi 58583 khiến thùng 5 phải nối thêm một khối. Khi 98345 đến, khối vừa nối vẫn còn chỗ nên sử dụng luôn.

**Vì sao có ích?** Em tính được nơi bắt đầu tìm mà không cần lần lượt kiểm tra cả tám thùng. So với con số năm khối ở trang mở đầu, trường hợp thuận lợi chỉ cần đọc một khối.

Em nhận thấy một vấn đề nữa. Thùng 4 hoàn toàn trống trong khi thùng 5 đã tràn. Như vậy, toàn bảng còn chỗ vẫn chưa đủ để bảo đảm mọi lần tìm chỉ đọc một khối.

### C. Băm mở rộng – `lec12-s04-03`, `lec12-s04-04`

**Ý tưởng.** Khi một thùng quá đông, em thử dùng thêm một bit của mã băm để chia những bản ghi trong thùng thành hai nhóm.

Em kể lại ví dụ đầu tiên.

1. Ban đầu có một thùng chứa được hai bản ghi. Srinivasan và Wu đã nằm trong đó.
2. Mozart đến khi thùng đã đầy.
3. Em nhìn bit đầu tiên của mã băm theo khoa của ba người.
4. Mozart bắt đầu bằng 0 nên vào một thùng. Srinivasan và Wu bắt đầu bằng 1 nên vào thùng còn lại.
5. Bảng địa chỉ bây giờ có hai dòng, mỗi dòng dẫn đến một trong hai thùng.

**Vì sao có ích?** Lần sau, khi biết bit đầu tiên, em có thể đi đến đúng nhóm vừa chia.

**Khác băm tĩnh ở đâu?** Băm tĩnh giữ cố định số thùng chính và nối thêm khối tràn. Băm mở rộng cho phép tăng số thùng chính và thay đổi số bit dùng để tìm thùng.

Ở đây em còn hai thắc mắc.

- Từ tên khoa Music tính ra chuỗi bắt đầu bằng `0011` như thế nào — **không rút ra được từ trang chiếu** (`lec12-s04-03`). Em vẫn làm được ví dụ nếu coi các mã băm là dữ liệu cho trước.
- Vì sao cần một bảng địa chỉ trung gian khi mỗi dòng đang dẫn đến một thùng riêng — **không rút ra được từ trang chiếu** tại `lec12-s04-03`, `lec12-s04-04`. Đến ví dụ Einstein em mới thấy nhiều dòng có thể dẫn đến cùng một thùng.

### D. Tra cứu trong băm mở rộng – `lec12-s04-03`, `lec12-s04-08`

**Ý tưởng.** Lấy một số bit đầu của mã băm để chọn dòng trong bảng địa chỉ, rồi đi theo con trỏ đến thùng dữ liệu.

Em lần theo đường tra Mozart ở hình cuối.

1. Mozart thuộc khoa Music, có mã băm bắt đầu bằng `0011`.
2. Bảng đang dùng ba bit nên em lấy `001`.
3. Em đến dòng `001` trong bảng địa chỉ nằm trong bộ nhớ.
4. Em đi theo mũi tên đến thùng trên đĩa chứa Mozart.

Bốn dòng từ `000` đến `011` đều dẫn đến thùng này. Dù bảng có tám dòng, trong trường hợp đang xem em chỉ phải đến một thùng dữ liệu.

So với băm tĩnh, em có thêm bước tra bảng địa chỉ. Nhờ đó, những nhóm dữ liệu chưa cần tách vẫn có thể dùng chung một thùng dù bảng địa chỉ đã lớn lên.

Tuy nhiên, tiêu đề nói băm theo khoa, còn đầu mũi tên lại ghi Mozart. Nếu yêu cầu là tìm tất cả giảng viên thuộc khoa Music, em phải đối chiếu thuộc tính nào sau khi đọc thùng, có phải kiểm tra hết thùng và chuỗi tràn hay không — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-08`).

### E. Chèn vào bảng băm mở rộng – `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng.** Khi không còn chỗ, em kiểm tra có thể phân biệt các bản ghi bằng mã băm hay không, rồi xem bảng đã có đủ địa chỉ để tách thùng chưa.

Theo lưu đồ, em thực hiện từng bước.

1. Tra bảng để tìm thùng mà bản ghi mới phải đi tới.
2. Nếu thùng còn chỗ thì chèn và kết thúc.
3. Nếu thùng đầy và mọi bản ghi trong thùng cùng bản ghi mới đều giống nhau ở toàn bộ mã băm, dùng thùng tràn.
4. Nếu vẫn có thể phân biệt các mã băm, kiểm tra số địa chỉ đang dẫn đến thùng đầy.
5. Nếu chỉ có một địa chỉ, nhân đôi bảng địa chỉ. Mỗi địa chỉ cũ sinh ra hai địa chỉ cùng dẫn đến thùng cũ.
6. Nếu đã có nhiều địa chỉ dẫn đến thùng, bỏ qua bước nhân đôi.
7. Dùng bit ngay sau phần đầu đã xác định thùng cũ để chia các địa chỉ và bản ghi thành hai nhóm.
8. Tra bảng lại với bản ghi đang chờ chèn.

Em theo dõi được bốn lần chèn cụ thể.

- **Einstein.** Thùng chứa Srinivasan và Wu đã đầy, chỉ có một địa chỉ dẫn đến nó. Em nhân đôi bảng rồi tách. Wu và Einstein vào `10`, Srinivasan vào `11`.
- **El Said.** Thùng `11` còn một chỗ nên em chèn thẳng.
- **Gold.** Thùng `10` đã đầy. Em nhân đôi bảng rồi chia theo bit thứ ba. Einstein và Gold vào `100`, Wu vào `101`.
- **Katz.** Em tra dòng `111`, đến thùng chứa Srinivasan và El Said. Hai dòng `110` và `111` đã có sẵn nên em chỉ tách thùng. El Said vào `110`, Srinivasan và Katz vào `111`.

**Vì sao giải được vấn đề?** Em có thể tạo thêm chỗ cho riêng nhóm khóa quá đông. Các thùng khác vẫn giữ nguyên dữ liệu, kể cả khi bảng địa chỉ lớn lên.

So với băm tĩnh, nếu các mã băm còn phân biệt được, lần tìm sau có thể đi thẳng đến thùng con cần tìm, tránh phải đọc tiếp một chuỗi khối tràn.

**Những trường hợp em chưa tự chạy được trọn vẹn**

- Nếu sau Gold có thêm một bản ghi cũng bắt đầu bằng `1001`, em chưa biết phải tách hay nối tràn. Những bit còn lại của mã băm — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`).
- Em hiểu mũi tên “thử lại”, nhưng chưa thấy một lần tách xong mà bản ghi vẫn không vào được. Diễn biến cụ thể của trường hợp này — **không rút ra được từ trang chiếu** qua các ví dụ hiện có (`lec12-s04-05`, `lec12-s04-06`).
- Nếu một thùng đã có chuỗi tràn rồi một bản ghi khác mã đến, khi tách thùng phải xử lý các bản ghi trong chuỗi tràn ra sao — **không rút ra được từ trang chiếu** (`lec12-s04-05`).

## 1.3. Các công thức chính

### A. Từ khóa đến số hiệu thùng – `lec12-s04-01`

\[
h(98345)=(9+8+3+4+5)\bmod 8=5.
\]

98345 là khóa đang tìm. Các số trong ngoặc là từng chữ số của khóa. Số 8 là số thùng chính.

Em cộng được 29, chia cho 8 lấy dư 5. Kết quả cho biết phải bắt đầu tìm ở thùng 5.

Em có thể tự làm lại phép tính này với những mã khác và kiểm tra kết quả ngay trên hình.

### B. Chi phí đọc hết chuỗi – `lec12-s04-01`

\[
(1+c)(t_S+t_T).
\]

- Số 1 là khối chính.
- \(c\) là số khối tràn nối với khối chính.
- \(1+c\) là tổng số khối khi đọc hết chuỗi.
- \(t_S+t_T\) là chi phí thời gian của một lần đọc khối theo mô hình đang xét.

Với 98345,

\[
(1+1)(4+0{,}1)=8{,}2\ \mathrm{ms}.
\]

Em đọc hai khối, mỗi khối mất 4,1 mili giây.

Nhãn “Đọc hết chuỗi” giúp em biết phạm vi áp dụng của công thức. Tuy nhiên, \(t_S\) và \(t_T\) lần lượt đo thao tác vật lý nào, vì sao tính cả hai thành phần cho mỗi khối — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### C. Số thùng và tải trung bình của `takes` – `lec12-s04-01`

\[
n_B=
\left(\frac{\underbrace{10\,000}_{n_r}}
{\underbrace{25}_{f_r}}\right)\cdot1{,}2
=480.
\]

Em hiểu \(n_B\) là số thùng chính được giữ cố định. Lấy 10.000 chia cho 25 được 400, tăng thêm 20% thì được 480 thùng.

Khi số bản ghi tăng lên 100.000,

\[
\left\lceil\frac{100\,000/480}{25}\right\rceil
=9=1+8.
\]

Em hiểu cách tính như sau.

1. Chia số bản ghi hiện tại cho số thùng chính, được khoảng 208,3 bản ghi trên một thùng.
2. Chia tiếp cho sức chứa 25 bản ghi mỗi khối.
3. Làm tròn lên vì phải cấp phát nguyên khối.
4. Lượng dữ liệu bằng tải trung bình cần chín khối, gồm một khối chính và tám khối tràn.

Kết quả giúp em hình dung sự suy giảm hiệu quả khi dữ liệu tăng mà số thùng chính vẫn giữ nguyên.

Ý nghĩa chính xác của \(n_r,f_r\), nguồn gốc hai số 10.000 và 25, lý do chọn hệ số 1,2 và quan hệ với hình bên cạnh chỉ chứa hai bản ghi mỗi khối — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

Em cũng chưa thể dùng kết quả chín khối để kết luận một lần tìm thành công trung bình phải đọc bao nhiêu khối.

### D. Hai độ sâu – `lec12-s04-03`, `lec12-s04-04`

- \(v\) là khóa đang xét.
- \(h(v)\) là mã băm của khóa.
- \(g\) cho biết phải xem bao nhiêu bit đầu để chọn một dòng trong bảng địa chỉ.
- \(g_j\) cho biết bao nhiêu bit đầu xác định thùng \(j\).

Em nhắc lại được hai định nghĩa. Nhưng ở hình vừa xem, trước Mozart cả hai độ sâu cùng bằng 0, sau Mozart cùng bằng 1.

Vì sao phải nhớ hai đại lượng khác nhau — **không rút ra được từ trang chiếu** tại thời điểm đọc `lec12-s04-04`. Đến `lec12-s04-06`, em mới thấy bảng dùng hai bit trong khi thùng Mozart chỉ cần một bit.

### E. Ba bất biến – `lec12-s04-04b`

**I1. Giới hạn độ sâu**

\[
g_j\le g.
\]

Số bit cần để xác định một thùng không được vượt quá số bit bảng đang dùng để tra cứu.

**I2. Số địa chỉ cùng dẫn đến một thùng**

\[
2^{g-g_j}.
\]

Em lấy số bit dùng để tra bảng trừ đi số bit đã cố định cho thùng. Phần còn lại là số bit được phép thay đổi. Mỗi bit có hai khả năng, nên em tính được số địa chỉ cùng dẫn đến thùng.

Em hiểu rõ cách đếm này khi xem chú thích “2 bit tự do” ở `lec12-s04-08`.

**I3. Điều kiện đặt bản ghi**

Phần đầu mã băm của mỗi bản ghi trong thùng phải khớp với phần đầu xác định thùng đó. Nhờ vậy, tra lại bằng mã băm sẽ dẫn em đến nơi chứa bản ghi.

**Ví dụ Mozart**

\[
2^{1-1}=1
\longrightarrow2^{2-1}=2
\longrightarrow2^{3-1}=4.
\]

Bảng lần lượt dùng một, hai rồi ba bit. Thùng Mozart vẫn chỉ cần một bit để xác định. Số địa chỉ dẫn đến thùng tăng từ một lên hai rồi lên bốn, trong khi bản ghi Mozart vẫn chỉ có một.

Em kiểm tra được kết quả sau khi xem `lec12-s04-06`, `lec12-s04-07`. Riêng tại `lec12-s04-04b`, thao tác nào làm xuất hiện hai trạng thái sau — **không rút ra được từ trang chiếu** ở thời điểm đó.

**Hai trường hợp dùng để quyết định nhân đôi**

\[
g_j=g\Rightarrow 2^{g-g_j}=1.
\]

Hai độ sâu bằng nhau thì chỉ có một địa chỉ. Muốn tách thùng phải tạo thêm địa chỉ.

\[
g_j<g\Rightarrow 2^{g-g_j}\ge2.
\]

Độ sâu cục bộ nhỏ hơn độ sâu toàn cục thì đã có ít nhất hai địa chỉ. Có thể chia các địa chỉ hiện có thành hai nhóm.

Em hiểu được tác dụng của hai kết quả này sau khi ghép trang bất biến với lưu đồ và lời giải Katz.

### F. Cập nhật độ sâu khi chèn – `lec12-s04-05`

\[
g\leftarrow g+1.
\]

Khi nhân đôi bảng, em dùng thêm một bit để chọn dòng. Mỗi địa chỉ cũ có hai cách bổ sung bit mới nên số dòng tăng gấp đôi.

\[
g_j\leftarrow g_j+1.
\]

Khi tách thùng, em dùng thêm một bit để xác định hai thùng con. Bit được xét nằm ngay sau tiền tố của thùng cũ.

Từ hình Einstein và Katz, em thấy cả hai thùng con đều có độ sâu tăng thêm một. Riêng việc cập nhật cho cả hai thùng con và những độ sâu nào giữ nguyên khi nhân đôi — **không rút ra được từ trang chiếu** nếu chỉ đọc `lec12-s04-05`.

### G. Đếm địa chỉ khi chèn Einstein – `lec12-s04-06`

\[
2^{1-1}=1
\longrightarrow2^{2-1}=2
\longrightarrow2^{2-2}=1.
\]

Em đối chiếu được từng kết quả với hình ngay phía trên.

1. Thùng đầy ban đầu có một địa chỉ.
2. Sau khi nhân đôi bảng, thùng đó có hai địa chỉ và vẫn giữ nguyên hai bản ghi cũ.
3. Sau khi tách, mỗi thùng con nhận một địa chỉ.

Đây là công thức em dễ kể lại nhất. Em nhìn thấy rõ thời điểm con trỏ thay đổi và thời điểm bản ghi được phân chia.

### H. Đếm địa chỉ khi chèn Katz – `lec12-s04-08`

\[
2^{3-2}=2\longrightarrow2^{3-3}=1.
\]

Thùng cũ có hai địa chỉ. Sau khi tách, mỗi thùng con có một địa chỉ. Bảng vẫn sử dụng ba bit.

\[
[\text{Mozart}]\colon 2^{3-1}=4.
\]

Thùng Mozart chỉ yêu cầu bit đầu bằng 0. Hai bit còn lại tự do nên có bốn địa chỉ dẫn đến thùng đó.

\[
4+1+1+1+1=8=2^3.
\]

Em cộng số địa chỉ của năm thùng để kiểm tra bảng có đủ tám dòng. Ba bit tra bảng tạo ra tám tổ hợp.

Em kiểm tra được phép tính bằng cách đếm trực tiếp các mũi tên trên hình.

### I. Các công thức trong chứng minh – `lec12-s04-09`

\[
g_j<g\Rightarrow g_j+1\le g.
\]

Nếu độ sâu của thùng còn nhỏ hơn độ sâu của bảng, tăng độ sâu của thùng thêm một vẫn nằm trong giới hạn cho phép.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Khi bảng sử dụng thêm một bit và thùng giữ nguyên độ sâu, số địa chỉ dẫn đến thùng tăng gấp đôi.

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Khi bảng giữ nguyên độ sâu và thùng được tách, mỗi thùng con nhận một nửa số địa chỉ của thùng cũ.

Em hiểu các phép tính đang kiểm tra giới hạn độ sâu và số lượng địa chỉ. Vì sao các địa chỉ vẫn tạo thành từng đoạn liên tiếp, cách lập luận bao quát cả chuỗi tràn và vì sao ba bất biến đủ để bảo đảm tìm đúng — **không rút ra được từ trang chiếu** một cách đầy đủ ở `lec12-s04-09`.

---

# 2. Đánh giá tổng thể sau chỉnh sửa

**Bản hiện tại có hệ thống ví dụ tốt và các phép tính nhất quán. Tuy nhiên, đối chiếu trực tiếp với `nhan-xet-truoc.md`, tôi chưa tìm thấy thay đổi đáng kể nào giải quyết những đề xuất ưu tiên của vòng vừa rồi.**

Cần phân biệt hai việc khi đánh giá tiến độ chỉnh sửa.

- Nhãn “Đọc hết chuỗi” ở `lec12-s04-01` và chú thích “mọi bit băm” ở `lec12-s04-05` đều là những cải thiện có giá trị.
- Cả hai đã được ghi nhận là có mặt trong báo cáo vòng trước. Vì vậy, không thể tính lại chúng là kết quả mới của vòng này.

Tôi đã kiểm tra phép băm của cả 12 mã giảng viên trong `lec12-s04-01` và mô phỏng bảy lần chèn từ Srinivasan đến Katz. Các vị trí bản ghi, tiền tố, độ sâu và số địa chỉ đều phù hợp với thuật toán.

Điểm mạnh nhất vẫn là **ví dụ xuyên suốt đủ sức giải thích gần như toàn bộ lý thuyết băm mở rộng**.

Điểm yếu nhất là thứ tự cung cấp thông tin. Một số hình tốt nhất xuất hiện sau những khái niệm mà chúng có thể giúp sinh viên tự phát hiện.

Ngoài ra, tôi nhận thấy một hạn chế quan trọng trong tập ví dụ hiện tại. Sinh viên có thể làm đúng tất cả các lần chèn đã cho dù hiểu sai quy tắc chọn bit để tách. Đây là điểm nên bổ sung trong vòng tiếp theo.

# 3. Đối chiếu với các đề xuất lần trước

## 3.1. Những cải thiện đã được thực hiện tốt và tiếp tục được giữ

### `lec12-s04-01` – Giới hạn phạm vi của công thức chi phí

**Mức độ thực hiện tốt.**

Nhãn “Đọc hết chuỗi” phù hợp với công thức. Hình phân biệt được hai đường tìm kiếm dài một và hai khối, đồng thời thể hiện thứ tự 58583 và 98345 đi vào thùng tràn.

Nội dung này đã đủ chính xác cho trường hợp đọc hết chuỗi. Phần còn thiếu là một truy vấn dừng sớm trong chính thùng có tràn.

### `lec12-s04-05` – Điều kiện trùng toàn bộ mã băm

**Mức độ thực hiện tốt về nội dung, một phần về trực quan.**

Chú thích “mọi bit băm” xác định đúng điều kiện mà lưu đồ muốn kiểm tra. Mũi tên “thử lại” cũng thể hiện được tính lặp của thuật toán.

Tuy nhiên, chú thích quan trọng này vẫn nhỏ, nằm bên ngoài nút quyết định và chưa có dữ liệu minh họa cho nhánh nối tràn.

### `lec12-s04-06` – Ba trạng thái khi chèn Einstein

**Mức độ thực hiện rất tốt.**

Ba hình trước, sau nhân đôi và sau tách giúp sinh viên phân biệt hai thao tác vốn dễ bị gộp thành một.

Việc đặt số mục dưới từng trạng thái rồi đưa công thức ngay phía dưới là cách liên kết hình với toán hiệu quả nhất trong toàn mạch.

Nên dùng chính cách trình bày này làm mẫu cho các phần còn lại.

### `lec12-s04-07`, `lec12-s04-08` – Câu hỏi và lời giải Katz

**Mức độ thực hiện tốt.**

Bốn phương án tương ứng với bốn khả năng xử lý khi chèn. Trạng thái bảng trước câu hỏi có đủ thông tin để sinh viên suy luận.

Lời giải “Mục 110 và 111 đã có” đặc biệt tốt vì chuyển điều kiện so sánh độ sâu thành một lý do có thể nhìn thấy trên hình.

## 3.2. Những đề xuất đã có nền tảng nhưng chưa hoàn thiện

- **`lec12-s04-01`** – Đã có đường tìm kiếm và chi phí số học, chưa có truy vấn 15151 để phân biệt độ dài chuỗi với số khối thực sự đọc.
- **`lec12-s04-04b`** – Đã có dãy số của Mozart, chưa có hình ba trạng thái tương ứng hoặc cách đếm bit tự do trước khi đưa công thức.
- **`lec12-s04-05`** – Lưu đồ có đủ các nhánh chính, phần chữ bên trái vẫn chưa thể hiện đầy đủ điều kiện của từng nhánh.
- **`lec12-s04-06`** – Gold đã có kết quả đúng và bit cần xét được khoanh, nhưng diễn biến nhân đôi từ bốn lên tám mục vẫn bị nén vào một hàng.
- **`lec12-s04-08`** – Đã phân biệt bộ nhớ và đĩa, đã có chú thích bit tự do, chưa thể hiện đúng và đầy đủ truy vấn theo khoa.
- **`lec12-s04-09`** – Đã có các đẳng thức bảo toàn số địa chỉ, chưa có hình giúp kiểm tra tính liên tiếp và sự phù hợp của tiền tố.

## 3.3. Những đề xuất ưu tiên chưa thấy được thực hiện

Đối chiếu với các mục 4–7 của báo cáo trước, những thay đổi sau vẫn chưa xuất hiện rõ trên mặt trang.

1. **`lec12-s04-00`** – Hai đường tìm kiếm và giả thiết của phép so sánh một khối với năm khối.
2. **`lec12-s04-01`** – Giải thích tham số chi phí, tách riêng ví dụ `takes`, khai thác thùng 4 còn trống.
3. **`lec12-s04-03`** – Thể hiện đủ ba lần chèn đầu, xác định rõ khóa là tên khoa và các mã băm được cho trước.
4. **`lec12-s04-04`** – Minh họa hai độ sâu khác nhau bằng trạng thái sau Einstein.
5. **`lec12-s04-04b`** – Cho sinh viên đếm địa chỉ trước khi tổng quát hóa.
6. **`lec12-s04-05`** – Ví dụ tách nhiều lần và ví dụ trùng toàn bộ mã băm.
7. **`lec12-s04-06`** – Diễn biến riêng của Gold.
8. **`lec12-s04-07`** – Câu hỏi dẫn đường để sinh viên tự xác định thùng đích và số địa chỉ.
9. **`lec12-s04-08`** – Tổng hợp tám địa chỉ, năm thùng, bảy bản ghi và sửa đầu vào của đường tra thành Music.
10. **`lec12-s04-09`** – Minh họa hai phép biến đổi trong chứng minh và quay lại chi phí tìm kiếm để kết thúc mạch.

Không có căn cứ để kết luận mã nguồn chưa thay đổi. Tuy nhiên, xét theo những gì sinh viên nhìn thấy, các vấn đề trọng tâm của vòng trước vẫn còn.

---

# 4. Những điều cần sửa trước hết

## Ưu tiên 1. Cho sinh viên thấy vì sao cần hai độ sâu

**Trang `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-06`.**

Đây vẫn là thay đổi có tác động lớn nhất đến khả năng hiểu cả mạch.

Sau `lec12-s04-03`, sinh viên chỉ từng nhìn thấy hai tình huống.

- Trước Mozart, hai độ sâu cùng bằng 0.
- Sau Mozart, hai độ sâu cùng bằng 1.

Ngay sau đó, `lec12-s04-04` yêu cầu sinh viên ghi nhớ hai định nghĩa.

Một câu hỏi rất tự nhiên là:

> Nếu số bit dùng để chọn dòng cũng là số bit xác định thùng, tại sao em phải học hai khái niệm?

Hiện sinh viên phải đợi đến `lec12-s04-06` mới có bằng chứng trực quan để trả lời.

### Hình đề xuất cho `lec12-s04-04`

Tận dụng khoảng trắng lớn của trang này, đưa trạng thái sau Einstein lên đây.

Bên trái vẽ bốn dòng địa chỉ. Bên phải vẽ ba thùng.

- `00` và `01` cùng dẫn đến thùng Mozart.
- `10` dẫn đến thùng Wu và Einstein.
- `11` dẫn đến thùng Srinivasan.

Dùng ngoặc ôm hai dòng `00`, `01`. Tô tím hai vị trí bit dùng để chọn dòng. Tô xanh lục bit đầu bằng 0 xác định thùng Mozart.

Cho sinh viên trả lời lần lượt.

> Muốn chọn chính xác một trong bốn dòng, phải xem mấy bit?

> Muốn biết một bản ghi có thuộc thùng Mozart hay không, phải xem mấy bit?

Sau đó mới hiện hai định nghĩa.

- **Độ sâu toàn cục \(g=2\)** vì cần hai bit để chọn dòng.
- **Độ sâu cục bộ của thùng Mozart \(g_j=1\)** vì chỉ cần bit đầu bằng 0 để xác định thùng này.

Bổ sung công thức đơn giản:

\[
\text{Số dòng của bảng địa chỉ}=2^g.
\]

Câu chốt nên là:

> **Bảng có bốn địa chỉ nhưng chỉ có ba thùng dữ liệu. Hai địa chỉ có thể dẫn đến cùng một thùng.**

Đây là điều sinh viên cần hiểu trước khi học bất biến và thuật toán chèn.

## Ưu tiên 2. Cho sinh viên tự tìm ra công thức đếm địa chỉ

**Trang `lec12-s04-04b`, `lec12-s04-05`, `lec12-s04-08`.**

Công thức quan trọng nhất của phần băm mở rộng là

\[
2^{g-g_j}.
\]

Nó vừa giải thích cấu trúc bảng địa chỉ, vừa quyết định khi nào phải nhân đôi bảng.

Hiện công thức xuất hiện ở `lec12-s04-04b`, còn hình giải thích tốt nhất cho phép trừ trong số mũ lại nằm ở `lec12-s04-08`.

### Hình đề xuất thứ nhất – Đếm các khả năng

Dùng trạng thái trước Katz, thu gọn phần tên giảng viên để tập trung vào địa chỉ.

Làm nổi ba nhóm lần lượt.

- `0**` gồm `000`, `001`, `010`, `011`, cùng dẫn đến Mozart.
- `11*` gồm `110`, `111`, cùng dẫn đến Srinivasan và El Said.
- `100` chỉ có một địa chỉ, dẫn đến Einstein và Gold.

Chú thích mỗi dấu `*` có thể nhận 0 hoặc 1.

Cho sinh viên đếm được 4, 2 và 1 trước khi hiện công thức.

Với thùng Mozart,

\[
\underbrace{3}_{\text{bit tra bảng}}
-
\underbrace{1}_{\text{bit cố định}}
=
\underbrace{2}_{\text{bit tự do}}.
\]

\[
2^2=4\text{ địa chỉ}.
\]

Sau đó tổng quát hóa thành

\[
\boxed{
\text{Số địa chỉ dẫn đến thùng }j=2^{g-g_j}
}.
\]

Sinh viên có thể tự giải thích được cả phép trừ, cơ số 2 và ý nghĩa của kết quả.

### Hình đề xuất thứ hai – Theo dõi riêng Mozart

Giữ nguyên hình thùng Mozart qua ba khung.

1. Sau Mozart, một địa chỉ `0`.
2. Sau Einstein, hai địa chỉ `00`, `01`.
3. Sau Gold, bốn địa chỉ `000`, `001`, `010`, `011`.

Đặt dãy công thức hiện có dưới ba khung tương ứng.

\[
2^{1-1}=1
\longrightarrow2^{2-1}=2
\longrightarrow2^{3-1}=4.
\]

Đặt câu hỏi:

> Bản ghi Mozart có được sao chép thêm lần nào không? Vì sao số mũi tên dẫn đến nó vẫn tăng?

Đây là cách giúp sinh viên hiểu nhân đôi bảng địa chỉ chỉ cần sao chép con trỏ, dữ liệu của những thùng không tách vẫn được giữ nguyên.

### Nối công thức với quyết định thuật toán

Ở cuối `lec12-s04-04b`, bổ sung ý nghĩa thao tác ngay cạnh hai trường hợp hiện có.

- **Một địa chỉ.** Muốn tách thùng phải nhân đôi bảng để có thêm địa chỉ.
- **Từ hai địa chỉ trở lên.** Có thể chia các địa chỉ hiện có thành hai nhóm.

Điều kiện chung là thùng đã đầy và các mã băm vẫn còn phân biệt được.

Khi đó, sinh viên có thể tự suy ra một nhánh quan trọng của lưu đồ trước khi xem `lec12-s04-05`.

## Ưu tiên 3. Bổ sung một ví dụ khiến sinh viên phải chọn đúng bit để tách

**Trang `lec12-s04-05`, `lec12-s04-06`, `lec12-s04-08`.**

Đây là điểm tôi đề nghị bổ sung ngoài các ưu tiên đã nêu ở vòng trước.

Quy tắc trên trang thuật toán là dùng bit thứ \(g_j+1\) để tách thùng.

Nhưng trong tất cả các ví dụ hiện tại:

- Mozart tách theo bit thứ nhất khi bảng đã dùng một bit.
- Einstein tách theo bit thứ hai khi bảng đã dùng hai bit.
- Gold tách theo bit thứ ba khi bảng đã dùng ba bit.
- Katz tách theo bit thứ ba khi bảng đang dùng ba bit.

Vì vậy, sinh viên có thể rút ra một quy tắc sai mà vẫn trả lời đúng mọi ví dụ:

> Khi tách thùng, cứ nhìn bit cuối của địa chỉ đang tra.

Cần có một tình huống mà bit tiếp theo của tiền tố thùng nằm ở giữa địa chỉ đang dùng.

### Ví dụ đề xuất – Chèn tiếp vào thùng Mozart

Dùng ngay bảng sau Katz ở `lec12-s04-08`. Giữ sức chứa hai bản ghi mỗi thùng.

Cho thêm hai bản ghi giả định A và B với các mã băm được cho trước.

- Mozart có mã bắt đầu bằng `0011`.
- A có mã bắt đầu bằng `0010`.
- B có mã bắt đầu bằng `0001`.

Tôi đã mô phỏng thứ tự chèn này. Nó tạo đúng hai lần tách liên tiếp và không cần nhân đôi bảng.

**Khung 1. Chèn A**

Thùng Mozart còn chỗ nên A được đưa vào.

Bốn địa chỉ `000`, `001`, `010`, `011` vẫn cùng trỏ đến thùng chứa Mozart và A. Độ sâu toàn cục bằng 3, độ sâu cục bộ của thùng bằng 1.

**Khung 2. B đến**

B tra dòng `000`, gặp thùng đầy.

Đặt câu hỏi trước khi hiện lời giải:

> Bảng đang dùng ba bit. Thùng này phải tách theo bit thứ hai hay bit thứ ba?

Khoanh bit thứ hai của cả ba mã.

- Mozart `0[0]11`
- A `0[0]10`
- B `0[0]01`

Cả ba đều có bit thứ hai bằng 0.

Sau lần tách đầu tiên:

- `000`, `001` dẫn đến thùng `00` chứa Mozart và A.
- `010`, `011` dẫn đến thùng `01` rỗng.
- B vẫn đang ở ngoài.

Dừng lại để hỏi:

> Đã tạo thêm một thùng trống. Vì sao B vẫn chưa chèn được?

**Khung 3. Thử lại**

B vẫn được dẫn đến thùng `00` đã đầy. Thùng này còn hai địa chỉ, nên tiếp tục tách mà không nhân đôi bảng.

Lần này khoanh bit thứ ba.

- Mozart `00[1]1`
- A `00[1]0`
- B `00[0]1`

Kết quả:

- `000` chứa B.
- `001` chứa Mozart và A.
- `010`, `011` vẫn cùng dẫn đến thùng `01` rỗng.
- Bảng địa chỉ vẫn có tám dòng.

Có thể đặt ngay bên dưới hình hai phép đếm.

\[
2^{3-1}=4
\longrightarrow
2^{3-2}=2
\longrightarrow
2^{3-3}=1.
\]

**Một ví dụ này giải thích được đồng thời năm điều.**

1. Chọn bit tách theo độ sâu cục bộ.
2. Độ sâu toàn cục có thể giữ nguyên qua nhiều lần tách.
3. Tách xong có thể xuất hiện thùng rỗng.
4. Một lần tách chưa chắc đủ để chèn.
5. Mũi tên “thử lại” trong lưu đồ là cần thiết.

Nếu chỉ bổ sung được một ví dụ thuật toán, tôi ưu tiên ví dụ này.

## Ưu tiên 4. Minh họa trường hợp băm mở rộng vẫn phải nối tràn

**Trang `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Hiện sinh viên được học từ đầu rằng thùng đầy thì dùng thêm một bit để chia đôi. Mãi đến lưu đồ mới xuất hiện ngoại lệ trùng toàn bộ mã băm.

Nên biến ngoại lệ này thành một tình huống dễ hiểu bằng chính khóa tìm kiếm theo khoa.

### Hình đề xuất – Ba giảng viên cùng khoa Music

- Thùng chính chứa hai giảng viên cùng khoa Music.
- Giảng viên thứ ba cũng thuộc khoa Music, đang chờ chèn.
- Cả ba có cùng toàn bộ mã băm vì hàm băm nhận cùng một giá trị khóa.
- Vẽ một khối tràn nối với thùng chính, đưa bản ghi thứ ba vào đó.

Câu hỏi:

> Nếu xem thêm một bit, hai bit hoặc nhiều bit hơn nữa, ba giảng viên này có thể được chia thành hai nhóm bằng mã băm theo khoa không?

Câu trả lời giúp sinh viên tự hiểu giới hạn của phép tách.

### Câu hỏi kiểm tra bằng ví dụ Gold

Sau Gold ở `lec12-s04-06`, Einstein và Gold cùng được ghi `1001`.

Đặt thêm một bản ghi X cũng bắt đầu bằng `1001`.

> Với bốn bit đang nhìn thấy, đã đủ thông tin để quyết định nối tràn chưa?

Đáp án là chưa đủ. Hình ban đầu chỉ cho biết bốn bit đầu.

Có thể đưa tiếp hai bộ dữ liệu giả định, ghi rõ mã băm đầy đủ dài năm bit.

- `10010`, `10010`, `10011` có thể phân biệt bằng bit thứ năm.
- `10010`, `10010`, `10010` không thể phân biệt bằng bất kỳ bit nào, phải nối tràn theo thuật toán đang học.

Cặp tình huống này làm rõ sự khác nhau giữa trùng tiền tố, trùng phần mã đang hiển thị và trùng toàn bộ mã băm.

## Ưu tiên 5. Hoàn thiện câu chuyện về số lần đọc đĩa

**Trang `lec12-s04-00`, `lec12-s04-01`, `lec12-s04-08`, `lec12-s04-09`.**

Mạch bắt đầu bằng một kết quả rất cụ thể về số khối đọc, nhưng kết thúc bằng chứng minh bất biến. Sinh viên chưa được dẫn trở về câu hỏi ban đầu bằng một lần tìm kiếm hoàn chỉnh.

### 5.1. Minh họa phép so sánh mở đầu – `lec12-s04-00`

Có thể mở bằng câu hỏi:

> **Nếu đã biết chính xác khóa cần tìm, liệu có thể tính ra nơi chứa bản ghi để chỉ đọc một khối đĩa?**

Vẽ hai đường tìm kiếm cho cùng một truy vấn.

- Đường B+-Tree có bốn khối chỉ mục và một khối dữ liệu, đánh số lượt đọc từ 1 đến 5 theo mô hình đang xét.
- Đường băm có khóa, phép tính địa chỉ và một khối dữ liệu.

Ghi ngắn gọn các giả thiết. Các khối trên đường đi của cây đều phải đọc từ đĩa, lá chứa con trỏ đến bản ghi, việc xác định địa chỉ băm không phát sinh lượt đọc đĩa và thùng không tràn.

Con số một và năm khi ấy trở thành kết quả sinh viên có thể tự đếm.

Cụm “bảng lớn thì tách thùng” cũng nên sửa thành:

> Khi chèn vào một thùng đầy, ta có thể tách riêng thùng đó nếu mã băm còn phân biệt được các bản ghi.

### 5.2. So sánh ba truy vấn trên cùng hình – `lec12-s04-01`

Giữ nguyên tám thùng hiện có. Lần lượt làm nổi ba đường tìm kiếm.

1. **22222** đi đến thùng 2, đọc một khối, mất 4,1 ms.
2. **15151** đi đến thùng 5, gặp ngay trong khối chính, đọc một khối, mất 4,1 ms.
3. **98345** cũng đi đến thùng 5, phải đọc thêm khối tràn, mất 8,2 ms.

Với giả thiết mã giảng viên là duy nhất, đặt câu hỏi:

> 15151 và 98345 cùng băm vào thùng 5. Vì sao thời gian tìm lại khác nhau?

Bổ sung ngay bên cạnh công thức:

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.

Nếu muốn tổng quát hóa, có thể thêm

\[
T(v)=k(v)(t_S+t_T),
\]

trong đó \(k(v)\) là số khối thực sự đọc. Khi đọc hết chuỗi thì \(k(v)=1+c\).

Ba truy vấn trực quan quan trọng hơn việc bổ sung thêm ký hiệu.

### 5.3. Tách riêng ví dụ `takes` – `lec12-s04-01`

Đây là trang có mật độ kiến thức cao nhất mạch.

Sinh viên vừa học tám thùng, mỗi thùng chứa hai bản ghi, ngay sau đó phải chuyển sang một bảng có 480 thùng, mỗi thùng chứa 25 bản ghi.

Nên đưa `takes` sang một trạng thái trình chiếu riêng và ghi rõ các giả thiết.

- Ban đầu có 10.000 bản ghi.
- Mỗi khối chứa 25 bản ghi.
- Cấp thêm 20% số thùng so với mức tối thiểu ban đầu.
- Giữ cố định 480 thùng chính.
- Dữ liệu tăng lên 100.000 bản ghi.

Vẽ một chuỗi gồm khối chính và tám khối tràn, khối cuối chưa đầy. Đặt phép tính cạnh hình.

\[
\frac{100\,000}{480}\approx208{,}3
\quad\text{bản ghi/thùng}.
\]

\[
\left\lceil\frac{208{,}3}{25}\right\rceil=9
\quad\text{khối}.
\]

Câu kết cần làm rõ:

> Chín khối là dung lượng cần để chứa lượng dữ liệu bằng tải trung bình của một thùng. Số khối thực sự đọc còn phụ thuộc vào vị trí bản ghi cần tìm.

Về mặt toán học, làm tròn lên sau khi lấy tải trung bình chưa cho biết chính xác trung bình độ dài chuỗi trong trường hợp phân bố ngẫu nhiên. Cũng chưa đủ để suy ra chi phí trung bình của một lần tìm thành công.

### 5.4. Khai thác thùng 4 còn trống – `lec12-s04-01`, `lec12-s04-03`

Đặt câu hỏi ngay trên hình hiện có:

> Thùng 4 còn trống. Vì sao không đưa 98345 vào đó?

Sinh viên có thể dùng chính phép băm vừa học để trả lời. Lần tra sau, 98345 vẫn được dẫn đến thùng 5. Nếu đặt tùy ý ở thùng 4, quá trình tra cứu sẽ không biết phải đến đó.

Sau đó chuyển sang câu hỏi:

> Có cách nào tạo thêm chỗ cho riêng nhóm khóa quá đông mà vẫn tính được nơi cần tìm không?

Đây là động lực tự nhiên để giới thiệu bảng địa chỉ và phép tách thùng.

---

# 5. Góp ý cụ thể về trình bày từng trang

## `lec12-s04-03` – Ba lần chèn đầu

Tiêu đề nói ba lần chèn đầu nhưng hình chủ yếu biểu diễn trước và sau lần chèn Mozart.

Nên bổ sung dòng:

> Khóa tìm kiếm là tên khoa. Tên giảng viên dùng để nhận diện bản ghi. Bốn bit đầu của mã băm theo khoa được cho sẵn.

Sau đó cho hiện lần lượt.

1. Một thùng rỗng, chưa cần xem bit nào.
2. Srinivasan vào thùng, còn một ô.
3. Wu vào thùng, thùng đầy.
4. Mozart xuất hiện ở ngoài.

Dừng lại để sinh viên thử tìm một cách phân chia ba bản ghi. Sau đó mới khoanh bit đầu và hiện hai thùng con.

Câu “Thùng đầy thì dùng thêm một bit để chia đôi” nên sửa nhẹ để phù hợp với lưu đồ phía sau.

> Khi cần chèn vào thùng đầy, thử dùng thêm một bit để tách thùng nếu các mã băm còn phân biệt được.

## `lec12-s04-04b` – Bất biến của bảng địa chỉ thùng

Tiêu đề có thể chuyển thành câu hỏi:

> **Một bảng địa chỉ đúng phải thỏa mãn những điều gì?**

Sau đó trình bày ba bất biến dưới dạng ba thao tác kiểm tra trên hình.

- **I1.** So sánh độ dài tiền tố của thùng và độ dài địa chỉ.
- **I2.** Đếm các mũi tên dẫn đến thùng, kiểm tra chúng đến từ một nhóm địa chỉ liên tiếp.
- **I3.** Đối chiếu tiền tố mã băm của mỗi bản ghi với tiền tố của thùng.

Nên bỏ cách đánh số hai lần “1. (I1)”, “2. (I2)”, “3. (I3)”.

Câu “Giữ \(g\): \(g_j\) tăng 1, số mục giảm nửa” nên viết rõ đối tượng đang nhận địa chỉ.

> Khi giữ nguyên độ sâu toàn cục và tách một thùng, mỗi thùng con nhận một nửa số địa chỉ của thùng cũ.

## `lec12-s04-05` – Thuật toán chèn

Đây là trang có sự chênh lệch lớn giữa tầm quan trọng của lưu đồ và diện tích dành cho nó.

Hai công thức bên trái khá lớn, trong khi điều kiện quyết định thuật toán lại phải đọc bằng chữ nhỏ.

Nên dành phần lớn diện tích cho lưu đồ với ba câu hỏi.

1. Thùng còn chỗ không?
2. Mọi bản ghi trong thùng và bản ghi mới có cùng toàn bộ mã băm không?
3. Chỉ có một địa chỉ dẫn đến thùng này không?

Đặt \(g_j=g\) cạnh câu hỏi thứ ba.

Phần chữ và lưu đồ hiện còn một chỗ dễ gây hiểu nhầm. Câu “Thùng đầy và \(g_j=g\): nhân đôi bảng” thiếu điều kiện loại trừ trường hợp trùng toàn bộ mã băm. Nếu chỉ đọc cột trái, sinh viên có thể nhân đôi sai.

Nên đặt hai phép cập nhật ngay cạnh thao tác tương ứng.

- **Nhân đôi bảng** làm tăng \(g\), sao chép con trỏ, giữ nguyên các thùng dữ liệu và độ sâu cục bộ.
- **Tách thùng** làm tăng độ sâu cục bộ của cả hai thùng con, phân chia địa chỉ và bản ghi theo cùng một bit.
- **Thử lại** sử dụng bản ghi vẫn đang chờ chèn.

Nếu trình bày thuật toán đầy đủ, cần nói rõ khi tách một thùng đã có chuỗi tràn thì phải xét cả các bản ghi trong chuỗi ấy.

Câu đáng đặt nổi bật nhất dưới lưu đồ là:

> **Nhân đôi bảng tạo thêm địa chỉ. Tách thùng tạo thêm nơi chứa bản ghi.**

## `lec12-s04-06` – Einstein, El Said, Gold

Nên giữ ba hình Einstein. Đây là cụm hình tốt nhất của mạch.

Tuy nhiên, Gold là lần đầu bảng tăng từ bốn lên tám dòng và cũng là bước chuẩn bị trực tiếp cho câu hỏi Katz. Một hàng kết quả trong bảng chưa đủ để sinh viên dễ dàng dựng lại trạng thái tiếp theo.

### Hình đề xuất cho Gold

Vẽ ba trạng thái.

1. Trước nhân đôi có **4 địa chỉ, 3 thùng**.
2. Sau nhân đôi có **8 địa chỉ, 3 thùng**.
3. Sau tách có **8 địa chỉ, 4 thùng**.

Ở trạng thái giữa, làm nổi hai dòng `100`, `101` cùng trỏ đến thùng Wu và Einstein.

Khoanh bit thứ ba của Wu, Einstein và Gold. Sau đó đưa Wu vào `101`, Einstein và Gold vào `100`.

Giữ nguyên vị trí thùng Mozart và thùng chứa Srinivasan, El Said.

Nên đặt thêm câu hỏi:

> Einstein và Gold giống nhau ở cả bốn bit đang thấy. Vì sao thùng vẫn tách được?

Vì Wu khác hai bản ghi này ở bit thứ ba. Câu hỏi kiểm tra trực tiếp điều kiện “cả thùng” trong lưu đồ.

Ở bảng tổng kết, nên đổi tên cột “Đầy” thành “Đầy trước khi chèn?” và cột \(g_j,g\) thành “Độ sâu trước khi chèn”.

Ô “không” của El Said hiện được viền đậm nhưng các ô tương tự không được viền. Nếu đây là điểm muốn nhấn mạnh, nên kèm chú thích “chèn trực tiếp” để người học hiểu ý nghĩa của viền.

## `lec12-s04-07` – Câu hỏi Katz

Nên giữ nguyên câu hỏi trắc nghiệm. Có thể bổ sung một bước yêu cầu sinh viên chỉ tay vào hình trước khi chọn đáp án.

1. Katz tra dòng nào?
2. Thùng đích còn chỗ không?
3. Có thể phân biệt các bản ghi bằng mã băm không?
4. Có bao nhiêu địa chỉ đang dẫn đến thùng này?

Sau đó mới chọn một trong bốn phương án.

Một câu hỏi phụ rất có giá trị:

> Thùng Wu còn một ô trống. Vì sao không đưa Katz vào đó?

Katz được dẫn đến `111`, trong khi thùng Wu được xác định bởi `101`. Đưa Katz vào đó sẽ khiến lần tra sau tìm sai nơi.

Câu hỏi này kết nối trực tiếp với bất biến I3 và tình huống thùng 4 còn trống trong ví dụ băm tĩnh.

## `lec12-s04-08` – Lời giải Katz

Hình hiện tại có nhiều thông tin tốt, nhưng đường tra Mozart được nhấn khá mạnh trên một trang có tiêu đề chèn Katz.

Nên chia việc trình bày thành hai giai đoạn.

### Giai đoạn thứ nhất – Giải quyết Katz

1. Giữ nguyên trạng thái trước khi chèn Katz.
2. Làm nổi `110` và `111` cùng trỏ đến một thùng.
3. Khoanh bit thứ ba của El Said, Srinivasan và Katz.
4. Tách thùng.
5. Đưa Katz vào thùng `111`.
6. Hiện phép đếm \(2^{3-2}=2\to2^{3-3}=1\).

### Giai đoạn thứ hai – Kiểm tra toàn bảng và thực hiện tra cứu

Làm nổi thùng Mozart và bốn địa chỉ dẫn đến nó.

Bổ sung dòng tổng kết:

> **8 dòng địa chỉ · 5 thùng dữ liệu · 7 bản ghi.**

Ba con số này giúp sinh viên phân biệt những đại lượng rất dễ nhầm lẫn.

Sửa đầu vào của đường tra thành `Music → 0011…`. Mozart xuất hiện ở bản ghi kết quả.

Đường tra hoàn chỉnh nên thể hiện:

> Music → tính mã băm → lấy `001` → tra bảng trong bộ nhớ → đọc thùng trên đĩa → đối chiếu tên khoa → trả về Mozart.

Cần nhấn mạnh rằng những khóa khác nhau có thể cùng tiền tố. Sau khi tìm đúng thùng ứng viên vẫn phải kiểm tra khóa thực tế.

## `lec12-s04-09` – Ý tưởng chứng minh

Các đẳng thức hiện tại đúng. Tuy nhiên, chúng chứng minh trực tiếp sự thay đổi số lượng địa chỉ, còn tính liên tiếp và sự phù hợp của tiền tố đang được giao cho sinh viên tự suy luận.

### Hình thứ nhất – Nhân đôi bảng

Vẽ hai trạng thái nhỏ.

- Trước, `0` dẫn đến A, `1` dẫn đến B.
- Sau, `00`, `01` dẫn đến A và `10`, `11` dẫn đến B.

Giữ hai thùng ở cùng vị trí. Đặt đẳng thức cạnh hình.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Giải thích rằng mỗi địa chỉ cũ sinh ra hai địa chỉ liên tiếp bằng cách nối thêm bit 0 và bit 1. Các bản ghi chưa di chuyển, nên tiền tố xác định thùng vẫn phù hợp.

### Hình thứ hai – Tách thùng

Dùng lại ví dụ Katz.

- Trước tách, `110` và `111` cùng trỏ đến thùng chứa Srinivasan và El Said.
- Sau tách, `110` trỏ đến El Said, `111` trỏ đến Srinivasan.
- Sau khi thử lại, Katz vào `111`.

Đặt đẳng thức tương ứng cạnh hình.

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Các địa chỉ và bản ghi được chia theo cùng một bit. Khi địa chỉ được sắp theo thứ tự nhị phân, nhóm có bit tiếp theo bằng 0 và nhóm có bit tiếp theo bằng 1 tạo thành hai đoạn liên tiếp.

### Hoàn thiện lập luận

Nên bổ sung ba chi tiết ngắn.

- Khởi tạo với một mục trỏ đến một thùng rỗng, cả hai độ sâu bằng 0.
- Ngay trước khi tách luôn có \(g_j<g\), vì nếu ban đầu bằng nhau thì bảng đã được nhân đôi.
- Điều kiện tiền tố cũng áp dụng cho các bản ghi trong chuỗi tràn của thùng.

Sau đó kết luận bằng lời:

> Mỗi bản ghi có mã băm mang tiền tố của thùng chứa nó. Tất cả các địa chỉ mang tiền tố ấy đều dẫn đến thùng đó. Vì vậy, tra bảng bằng mã băm của bản ghi sẽ dẫn trở lại đúng thùng hoặc chuỗi tràn cần kiểm tra.

Đây là phần suy luận liên kết chứng minh với mục đích của thuật toán.

---

# 6. Đề xuất tổ chức lại toàn mạch

Có thể tận dụng hầu hết nội dung hiện tại. Thay đổi quan trọng nhất là đưa hình minh họa đến đúng lúc sinh viên bắt đầu cần nó.

## Chặng 1. Vì sao cần băm?

**`lec12-s04-00`, `lec12-s04-01`**

- Đếm số khối đọc của hai phương pháp.
- Tự tính địa chỉ của 98345.
- So sánh tìm 22222, 15151 và 98345.
- Quan sát thùng 4 rỗng trong khi thùng 5 đã tràn.
- Xem hậu quả khi bảng `takes` tăng kích thước.

Câu chuyển:

> Có thể tạo thêm chỗ cho riêng một thùng quá đông mà vẫn tìm được bản ghi bằng cách tính địa chỉ không?

## Chặng 2. Tự khám phá phép tách thùng

**`lec12-s04-03` và phần hình Einstein của `lec12-s04-06`**

- Chèn Mozart, phát hiện có thể chia theo bit đầu.
- Chèn Einstein, phát hiện cần thêm một bit.
- Nhân đôi bảng địa chỉ và chỉ tách thùng đầy.
- Quan sát Mozart vẫn nằm nguyên trong thùng cũ.

Câu chuyển:

> Vì sao bảng đã dùng hai bit mà riêng thùng Mozart vẫn chỉ cần một bit?

## Chặng 3. Đặt tên và tổng quát hóa

**`lec12-s04-04`, `lec12-s04-04b`**

- Đặt tên hai độ sâu trên hình vừa quan sát.
- Đếm địa chỉ dẫn đến từng thùng.
- Phân biệt bit cố định và bit tự do.
- Tổng quát hóa thành công thức và ba bất biến.

Câu chuyển:

> Khi cần tách thùng, làm thế nào biết bảng đã có đủ địa chỉ?

## Chặng 4. Từ quy luật đến thuật toán

**`lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`**

- Tổng hợp thành lưu đồ.
- Dùng El Said kiểm tra nhánh còn chỗ.
- Dùng Gold kiểm tra nhánh nhân đôi rồi tách.
- Dùng Katz kiểm tra nhánh chỉ tách.
- Dùng ví dụ mở rộng thùng Mozart để kiểm tra chọn bit và vòng lặp thử lại.
- Dùng ba giảng viên cùng khoa để kiểm tra nhánh nối tràn.

Sau chặng này, sinh viên có đủ tình huống để tự chạy thuật toán trên dữ liệu mới.

## Chặng 5. Vì sao sau mọi lần chèn vẫn tìm đúng?

**`lec12-s04-09`**

- Kiểm tra trạng thái khởi tạo.
- Kiểm tra tác động của nhân đôi và tách lên các bất biến.
- Thực hiện lại một truy vấn trên bảng vừa xây dựng.

### Hình kết thúc mạch đề xuất

Dùng bảng sau Katz và thực hiện truy vấn tìm giảng viên khoa Music.

1. Mã băm bắt đầu bằng `0011`.
2. Lấy ba bit đầu `001`.
3. Chọn dòng `001` trong bảng địa chỉ ở bộ nhớ.
4. Đi theo con trỏ đến thùng Mozart trên đĩa.
5. Đọc khối và đối chiếu tên khoa.

Gắn nhãn lớn:

> **1 lần đọc khối dữ liệu**, khi bảng địa chỉ nằm trong bộ nhớ và thùng không tràn.

Hình này khép lại câu hỏi ở trang mở đầu. Sinh viên thấy được lợi ích thực tế của cả phần độ sâu, con trỏ, phép tách và chứng minh bất biến.

---

# 7. Quy ước trực quan nên áp dụng xuyên suốt

## 7.1. Thống nhất chức năng của màu sắc

**`lec12-s04-03` đến `lec12-s04-09`.**

Hệ màu hiện có đã tạo được nền tảng tốt, đặc biệt là tím và xanh lục cho hai độ sâu. Tuy nhiên, ở hình Einstein và các công thức chứng minh, quy ước này chưa được duy trì đầy đủ.

Đề nghị thống nhất:

- **Tím** cho độ sâu toàn cục và số bit dùng tra bảng.
- **Xanh lục** cho độ sâu cục bộ và tiền tố cố định của thùng.
- **Cam** cho bit mới đang dùng để tách.
- **Viền đậm** cho đối tượng đang thay đổi.
- **Nét đứt** cho bản ghi đang chờ chèn.
- **Hai nền nhạt khác nhau** cho bộ nhớ và đĩa.

Ở `lec12-s04-06`, nên sử dụng cùng màu độ sâu trong hình và trong từng số mũ của công thức bên dưới.

## 7.2. Tăng kích thước thông tin bắt buộc phải đọc

**`lec12-s04-01`, `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Trên ảnh 1600 × 900, nhiều chữ và bit trong hình chỉ cao khoảng 15–17 pixel, trong khi chữ nội dung chính lớn gần gấp đôi.

Đây lại là những chi tiết quyết định sinh viên có theo dõi được thuật toán hay không.

Nên ưu tiên:

- Phóng lớn lưu đồ ở `lec12-s04-05`.
- Phóng lớn từng trạng thái Einstein trước khi thu lại để so sánh ở `lec12-s04-06`.
- Tách ví dụ `takes` khỏi hình tám thùng ở `lec12-s04-01`.
- Tận dụng khoảng trắng của `lec12-s04-04` để đưa hình giải thích hai độ sâu lên sớm.

## 7.3. Giữ ổn định vị trí đối tượng qua từng bước

**`lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`.**

Sinh viên phải theo dõi đồng thời địa chỉ, con trỏ, bản ghi và độ sâu. Khi toàn bộ sơ đồ thay đổi bố cục, người học phải tìm lại từng đối tượng trước khi quan sát được thuật toán.

Nên giữ ổn định những thùng không bị tác động.

- Khi nhân đôi, làm nổi các dòng địa chỉ mới.
- Khi tách, làm nổi thùng đích và những con trỏ thay đổi.
- Khi thử lại, di chuyển bản ghi đang chờ vào thùng tương ứng.

Đây cũng là cách trực quan để truyền đạt rằng băm mở rộng chỉ cần tổ chức lại phần dữ liệu liên quan đến thùng đang đầy.

---

# 8. Kết luận và chấm điểm

Bản hiện tại có chất lượng khá tốt về tính chính xác, sự nhất quán của ví dụ và khả năng chuyển từ bất biến sang quyết định thuật toán. Đặc biệt, ba trạng thái Einstein và cặp câu hỏi – lời giải Katz nên được giữ lại.

Tuy nhiên, **những đề xuất ưu tiên trong báo cáo trước chưa được thực hiện ở mức có thể nhận thấy trên mặt trang**. Vì vậy, chưa có cơ sở để tăng điểm so với vòng trước.

Nếu chỉ thực hiện ba thay đổi trong vòng tiếp theo, tôi đề nghị ưu tiên theo thứ tự sau.

1. **Đưa hình sau Einstein lên trước hai định nghĩa và cho sinh viên đếm địa chỉ trước khi học công thức** ở `lec12-s04-04`, `lec12-s04-04b`.
2. **Bổ sung ví dụ tách liên tiếp thùng Mozart và ví dụ ba giảng viên cùng khoa** ở `lec12-s04-05`, `lec12-s04-08`. Hai ví dụ này kiểm tra được những nhánh và quy tắc chưa thể kiểm tra bằng chuỗi chèn hiện tại.
3. **Hoàn thiện câu chuyện về số lần đọc đĩa** ở `lec12-s04-00`, `lec12-s04-01`, `lec12-s04-08`, `lec12-s04-09`, từ phép so sánh mở đầu đến một truy vấn hoàn chỉnh trên bảng đã xây dựng.

Ba tiêu chí có điều kiện đạt từ 9 trở lên vẫn còn những khoảng trống trong mục **Kể lại như sinh viên**, đặc biệt ở giả thiết chi phí, khả năng tự xử lý trường hợp khó và ý nghĩa các tham số của công thức.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 9 |

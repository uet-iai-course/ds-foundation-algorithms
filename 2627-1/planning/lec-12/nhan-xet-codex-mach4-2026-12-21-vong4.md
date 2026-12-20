# Nhận xét của Codex: mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fc891df`; 10 trang (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach4-2026-12-20-vong3.md`.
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

Báo cáo dựa trên 10 ảnh chụp hiện tại, dùng `mach.md` để kiểm tra công thức và `nhan-xet-truoc.md` để đối chiếu các đề xuất. Tôi không truy cập được trang web trong lần kiểm tra này. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên những góp ý về thứ tự xuất hiện của nội dung dưới đây là đề xuất dựa trên trạng thái cuối của trang.

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi theo khóa mà phải đọc càng ít khối đĩa càng tốt. Băm giúp em tính được nơi cần tìm, nhưng khi số bản ghi tăng mà số thùng vẫn cố định, em có thể phải đọc thêm nhiều khối tràn. Phần này đi từ cách tổ chức các thùng cố định đến cách dùng thêm bit để tách riêng thùng đầy, rồi giải thích vì sao sau nhiều lần chèn vẫn tìm được đúng thùng.

Em còn một thắc mắc ngay từ đầu bài. Vì sao B+-Tree bốn mức cần đọc năm khối và trong những điều kiện nào băm chỉ cần đọc một khối — **không rút ra được từ trang chiếu** (`lec12-s04-00`).

## 1.2. Các phương pháp và thuật toán

### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng.** Chuẩn bị sẵn một số thùng cố định và dùng khóa để tính ra thùng cần tìm.

**Em tìm một bản ghi như sau.**

1. Trong hình có tám thùng chính, đánh số từ 0 đến 7. Mỗi thùng chứa được hai bản ghi.
2. Em cộng các chữ số của mã giảng viên rồi chia cho tám, lấy phần dư.
3. Em đến thùng có số thứ tự bằng phần dư.
4. Em kiểm tra các bản ghi trong thùng.
5. Nếu chưa tìm thấy và có thùng tràn nối tiếp thì em đi theo mũi tên để tìm tiếp.

Chẳng hạn, tìm 22222 thì em đến thùng 2 và thấy ngay. Tìm 98345 thì em đến thùng 5, gặp 15151 và 33456, phải đọc thêm thùng tràn mới thấy bản ghi cần tìm.

**Em chèn một bản ghi như sau.**

- Khi 58583 đến, thùng 5 đã đầy nên phải nối thêm một thùng tràn.
- Khi 98345 đến, thùng tràn vừa tạo vẫn còn chỗ nên đưa vào đó.

**Vì sao cách này có ích?** Em tính được nơi bắt đầu tìm mà không phải xem các thùng còn lại.

**Khác B+-Tree ở đâu?** Em biết hai cách khác nhau về số khối phải đọc trong ví dụ mở đầu. Cơ chế tìm kiếm của B+-Tree dẫn đến sự khác biệt đó — **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).

Em cũng nhận thấy thùng 4 hoàn toàn trống trong khi thùng 5 đã phải nối thêm một khối. Như vậy, một thùng có thể tràn ngay cả khi toàn bảng vẫn còn chỗ.

### B. Băm mở rộng — `lec12-s04-03`, `lec12-s04-04`

**Ý tưởng.** Khi một thùng quá đông, dùng thêm một bit của mã băm để chia thùng đó thành hai thùng và thay đổi bảng địa chỉ tương ứng.

Em kể lại ví dụ đầu tiên.

1. Ban đầu chỉ có một thùng, chứa được hai bản ghi.
2. Srinivasan thuộc khoa Comp. Sci. và Wu thuộc khoa Finance đã nằm trong thùng đó.
3. Mozart thuộc khoa Music đến khi thùng đã đầy.
4. Em nhìn bit đầu tiên của mã băm theo khoa của từng người.
5. Mozart có bit đầu bằng 0 nên vào một thùng. Srinivasan và Wu có bit đầu bằng 1 nên vào thùng còn lại.
6. Bảng địa chỉ có hai mục, mỗi mục trỏ đến một trong hai thùng.

**Vì sao cách này có ích?** Lần tìm sau, em có thể dùng bit đầu tiên để biết cần đến thùng nào trong hai thùng vừa chia.

**Khác băm tĩnh ở đâu?** Băm tĩnh giữ nguyên số thùng chính và nối thêm thùng tràn. Băm mở rộng có thể tạo thêm thùng chính và thay đổi số bit dùng để tra bảng.

Có hai điều em chưa tự giải thích được.

- Cách tính từ tên khoa `Music` ra mã băm bắt đầu bằng `0011` — **không rút ra được từ trang chiếu** (`lec12-s04-03`). Em có thể tiếp tục theo dõi nếu coi những mã băm này là dữ liệu cho trước.
- Tại sao cần một bảng địa chỉ nằm giữa mã băm và thùng dữ liệu, khi mỗi mục hiện chỉ trỏ đến một thùng riêng — **không rút ra được từ trang chiếu** tại thời điểm đọc `lec12-s04-03`, `lec12-s04-04`. Đến hình Einstein em mới thấy nhiều mục cùng trỏ đến một thùng.

### C. Tra cứu trong băm mở rộng — `lec12-s04-03`, `lec12-s04-08`

**Ý tưởng.** Dùng một số bit đầu của mã băm để chọn một dòng trong bảng địa chỉ, rồi đi theo con trỏ đến thùng dữ liệu.

Em có thể kể lại đường tra Mozart ở cuối ví dụ.

1. Mozart thuộc khoa Music, có mã băm bắt đầu bằng `0011`.
2. Bảng đang sử dụng ba bit đầu nên em lấy `001`.
3. Em tìm dòng `001` trong bảng địa chỉ nằm trong bộ nhớ.
4. Em đi theo mũi tên đến thùng chứa Mozart trên đĩa.
5. Em đọc thùng đó và kiểm tra bản ghi.

**Vì sao cách này có ích?** Dù bảng địa chỉ có tám dòng, trong trường hợp này em vẫn chỉ cần đi đến một thùng dữ liệu.

**Khác băm tĩnh ở đâu?** Băm tĩnh trong ví dụ trước tính trực tiếp số hiệu thùng. Băm mở rộng dùng một bảng trung gian, cho phép nhiều địa chỉ khác nhau cùng dẫn đến một thùng. Chẳng hạn, bốn dòng từ `000` đến `011` đều dẫn đến Mozart.

Tuy nhiên, hình ghi tên Mozart ở đầu đường tra, còn tiêu đề nói băm theo khoa. Nếu đề bài yêu cầu tìm tất cả giảng viên thuộc một khoa, em phải kiểm tra những bản ghi nào và khi nào được dừng — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-08`).

### D. Chèn vào bảng băm mở rộng — `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng.** Khi thùng đích đầy, kiểm tra xem có thể phân biệt các bản ghi bằng mã băm hay không, sau đó xem đã có đủ địa chỉ để chia thùng chưa.

Em kể lại thuật toán bằng lời.

1. Dùng mã băm của bản ghi mới để tra bảng và tìm thùng đích.
2. Nếu thùng còn chỗ, chèn bản ghi và kết thúc.
3. Nếu thùng đầy, kiểm tra xem cả thùng và bản ghi mới có trùng băm hay không. Nếu có, dùng thùng tràn.
4. Nếu có thể chia nhưng chỉ có một địa chỉ dẫn đến thùng, nhân đôi bảng địa chỉ. Mỗi địa chỉ cũ sinh ra hai địa chỉ cùng trỏ đến thùng cũ.
5. Nếu đã có nhiều địa chỉ dẫn đến thùng thì bỏ qua bước nhân đôi.
6. Tạo thêm một thùng. Dùng bit ngay sau phần đầu đã xác định thùng cũ để chia các địa chỉ và bản ghi thành hai nhóm.
7. Quay lại tra bảng và thử chèn bản ghi mới.

Em theo dõi được bốn trường hợp cụ thể.

- **Einstein.** Thùng chứa Srinivasan và Wu đã đầy, chỉ có một địa chỉ. Em nhân đôi bảng rồi tách. Wu và Einstein vào thùng `10`, Srinivasan vào thùng `11`.
- **El Said.** Thùng `11` còn chỗ nên chèn thẳng.
- **Gold.** Thùng `10` đã đầy. Em nhân đôi bảng rồi tách theo bit thứ ba. Einstein và Gold vào thùng `100`, Wu vào thùng `101`.
- **Katz.** Em tra mục `111`, đến thùng chứa Srinivasan và El Said. Thùng này đã có hai địa chỉ `110` và `111`. Em chỉ cần tách thùng, đưa El Said vào `110`, Srinivasan và Katz vào `111`.

**Vì sao cách này có ích?** Em có thể chia riêng thùng quá đông. Những thùng khác vẫn giữ nguyên dữ liệu dù bảng địa chỉ có thể lớn lên.

**Khác cách nối tràn ở băm tĩnh ở đâu?** Nếu các bit cho phép phân biệt bản ghi thì những lần tìm sau có thể đi thẳng đến một trong hai thùng con, tránh phải lần lượt đọc các khối trong một chuỗi dài.

**Những tình huống em chưa tự chạy được**

- Hình chỉ cho bốn bit đầu. Nếu bốn bit đó giống nhau thì đã đủ để kết luận trùng băm chưa — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`).
- Nếu tách một lần mà tất cả bản ghi vẫn đi về cùng một phía, em biết phải thử lại theo lưu đồ, nhưng trạng thái trung gian và lần tách tiếp theo — **không rút ra được từ trang chiếu** (`lec12-s04-05`).
- Nếu một thùng đã có chuỗi tràn, sau đó có bản ghi khác mã đến và cần tách thùng, các bản ghi trong chuỗi tràn được xử lý thế nào — **không rút ra được từ trang chiếu** (`lec12-s04-05`).

## 1.3. Các công thức chính

### A. Tính địa chỉ từ mã giảng viên — `lec12-s04-01`

\[
h(98345)=(9+8+3+4+5)\bmod 8=5.
\]

`98345` là khóa tìm kiếm. Các số trong ngoặc là từng chữ số của khóa. Số 8 là số thùng chính.

Em cộng được 29, chia cho 8 lấy dư được 5. Kết quả cho em biết phải bắt đầu tìm ở thùng 5.

Đây là phép tính em có thể tự làm lại với các mã khác rồi đối chiếu trực tiếp với hình.

### B. Chi phí tìm kiếm trong băm tĩnh — `lec12-s04-01`

\[
(1+c)(t_S+t_T).
\]

Em hiểu số 1 chỉ khối chính, còn \(c\) là số thùng tràn nối với nó. Tổng \(t_S+t_T\) là thời gian đọc một khối theo cách tính của bài.

Với 98345,

\[
(1+1)(4+0{,}1)=8{,}2\ \mathrm{ms}.
\]

Em đọc hai khối, mỗi khối mất 4,1 mili giây.

Có hai điều em chưa giải thích được.

- \(t_S\) và \(t_T\) lần lượt đo thao tác vật lý nào — **không rút ra được từ trang chiếu** (`lec12-s04-01`).
- Nếu tìm 15151, em thấy ngay trong khối chính dù thùng đó vẫn có một thùng tràn. Công thức đang tính thời gian đọc hết chuỗi hay thời gian của mọi lần tìm — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### C. Số thùng và tải trung bình của bảng `takes` — `lec12-s04-01`

\[
n_B=(10\,000/25)\cdot1{,}2=480.
\]

Em hiểu \(n_B\) là số thùng chính cố định. Em lấy 10.000 chia cho 25 được 400, rồi tăng thêm 20% để được 480 thùng.

\[
\left\lceil\frac{100\,000/480}{25}\right\rceil
=9=1+8.
\]

Em kể lại phép tính như sau.

1. Khi dữ liệu tăng lên 100.000 bản ghi, số thùng chính vẫn là 480.
2. Mỗi thùng nhận trung bình khoảng 208,3 bản ghi.
3. Chia cho 25 để tính số khối cần chứa lượng bản ghi đó.
4. Làm tròn lên vì phải dùng nguyên khối.
5. Kết quả là một khối chính và tám khối tràn cho lượng dữ liệu bằng tải trung bình của một thùng.

Em hiểu vì sao lợi thế đọc một khối có thể mất đi khi dữ liệu tăng.

Tuy nhiên, ý nghĩa ban đầu của 10.000, nguồn gốc của sức chứa 25, lý do chọn hệ số 1,2 và vì sao hình bên cạnh chỉ chứa hai bản ghi mỗi thùng — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

Em cũng chưa thể dùng kết quả chín khối để tính số khối đọc trung bình của một lần tìm thành công.

### D. Hai độ sâu — `lec12-s04-03`, `lec12-s04-04`

- \(v\) là giá trị khóa đang xét.
- \(h(v)\) là mã băm của khóa đó.
- \(g\) cho biết cần lấy bao nhiêu bit đầu để chọn một dòng trong bảng địa chỉ.
- \(g_j\) cho biết cần bao nhiêu bit đầu để xác định riêng thùng \(j\).

Em nhắc lại được định nghĩa. Tuy nhiên, ở hình Mozart vừa xem, trước khi tách thì hai độ sâu đều bằng 0, sau khi tách đều bằng 1.

Vì sao phải dùng hai đại lượng khác nhau — **không rút ra được từ trang chiếu** tại thời điểm đọc `lec12-s04-04`. Đến `lec12-s04-06` em mới thấy bảng dùng hai bit nhưng thùng Mozart chỉ cần một bit.

### E. Ba bất biến — `lec12-s04-04b`

**I1. Giới hạn độ sâu**

\[
g_j\le g.
\]

Một thùng không thể cần nhiều bit để xác định hơn số bit mà bảng đang dùng để tra.

**I2. Số địa chỉ dẫn đến một thùng**

\[
2^{g-g_j}.
\]

Em lấy số bit tra bảng trừ số bit đã cố định cho thùng. Phần còn lại là số bit có thể thay đổi. Mỗi bit có hai khả năng nên em tính được số dòng địa chỉ cùng dẫn đến thùng đó.

Em hiểu rõ cách đếm này khi xem hình có chú thích “2 bit tự do” ở `lec12-s04-08`.

**I3. Điều kiện đặt bản ghi**

Mọi bản ghi trong thùng phải có phần đầu của mã băm giống với phần đầu xác định thùng đó. Nhờ vậy, khi lấy lại mã băm để tra, em có thể đến đúng nơi lưu bản ghi.

**Ví dụ Mozart**

\[
2^{1-1}=1
\longrightarrow 2^{2-1}=2
\longrightarrow 2^{3-1}=4.
\]

Em thấy số bit dùng để tra bảng tăng từ một lên hai rồi lên ba, còn thùng Mozart vẫn chỉ cần một bit để xác định.

Vì vậy, số địa chỉ dẫn đến thùng Mozart tăng từ một lên hai rồi lên bốn. Bản ghi Mozart vẫn chỉ có một.

Em kiểm tra được ba kết quả này sau khi xem các hình ở `lec12-s04-03`, `lec12-s04-06` và `lec12-s04-07`. Riêng tại `lec12-s04-04b`, hai trạng thái sau chưa xuất hiện trong diễn biến ví dụ nên em chưa biết thao tác nào làm chúng xuất hiện.

**Hai trường hợp dùng để quyết định nhân đôi**

\[
g_j=g\Rightarrow 2^{g-g_j}=1.
\]

Hai độ sâu bằng nhau thì chỉ có một địa chỉ. Muốn tách thùng phải tạo thêm địa chỉ.

\[
g_j<g\Rightarrow 2^{g-g_j}\ge2.
\]

Độ sâu cục bộ nhỏ hơn độ sâu toàn cục thì đã có ít nhất hai địa chỉ, có thể chia chúng thành hai nhóm.

Em hiểu cách sử dụng hai kết quả này sau khi ghép trang bất biến với lưu đồ và lời giải Katz.

### F. Cập nhật độ sâu trong thuật toán chèn — `lec12-s04-05`

**Khi nhân đôi bảng**

\[
g\leftarrow g+1.
\]

Em dùng thêm một bit để tra bảng. Mỗi địa chỉ trước đây có hai cách bổ sung bit mới nên số dòng của bảng tăng gấp đôi.

**Khi tách thùng**

\[
g_j\leftarrow g_j+1.
\]

Em dùng thêm một bit để xác định thùng. Bit được xét là bit ngay sau phần tiền tố đã cố định của thùng cũ.

Quan sát các hình Einstein và Katz, em thấy cả hai thùng con đều có độ sâu lớn hơn thùng cũ một đơn vị.

Riêng ký hiệu trên trang thuật toán chưa chỉ rõ độ sâu được cập nhật cho cả hai thùng con và những độ sâu nào giữ nguyên trong lúc nhân đôi — **không rút ra được từ trang chiếu** nếu chỉ đọc `lec12-s04-05`.

### G. Đếm địa chỉ khi chèn Einstein — `lec12-s04-06`

\[
2^{1-1}=1
\longrightarrow 2^{2-1}=2
\longrightarrow 2^{2-2}=1.
\]

Em có thể đối chiếu từng phép tính với hình ngay phía trên.

1. Thùng đầy ban đầu có một địa chỉ.
2. Sau khi nhân đôi bảng, thùng đó có hai địa chỉ nhưng vẫn chứa hai bản ghi cũ.
3. Sau khi tách, mỗi thùng con nhận một địa chỉ.

Em hiểu được sự khác nhau giữa hai thao tác. Nhân đôi làm tăng số địa chỉ. Tách phân chia các địa chỉ và dữ liệu.

Đây là công thức em dễ kể lại nhất trong phần thuật toán.

### H. Đếm địa chỉ khi chèn Katz — `lec12-s04-08`

\[
2^{3-2}=2\longrightarrow2^{3-3}=1.
\]

Thùng cũ có hai địa chỉ. Sau khi tách, mỗi thùng con nhận một địa chỉ. Bảng vẫn dùng ba bit để tra.

\[
[\text{Mozart}]\colon 2^{3-1}=4.
\]

Thùng Mozart chỉ yêu cầu bit đầu bằng 0. Hai bit còn lại có thể thay đổi nên có bốn địa chỉ cùng dẫn đến thùng đó.

\[
4+1+1+1+1=8=2^3.
\]

Em cộng số địa chỉ của năm thùng để kiểm tra bảng có đủ tám dòng. Ba bit tra bảng tạo ra tám tổ hợp khác nhau.

Em có thể kiểm tra phép tính bằng cách đếm trực tiếp các mũi tên trên hình.

### I. Các công thức trong chứng minh — `lec12-s04-09`

\[
g_j<g\Rightarrow g_j+1\le g.
\]

Nếu độ sâu của thùng còn nhỏ hơn độ sâu của bảng, tăng độ sâu của thùng thêm một vẫn không vượt quá độ sâu của bảng. Em nhận ra trường hợp Katz.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Khi bảng dùng thêm một bit mà độ sâu của thùng giữ nguyên, số địa chỉ dẫn đến thùng đó tăng gấp đôi. Em nhận ra bước nhân đôi khi chèn Einstein và sự thay đổi số địa chỉ dẫn đến Mozart.

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Khi giữ nguyên độ sâu của bảng và tăng độ sâu của thùng thêm một, mỗi thùng con nhận một nửa số địa chỉ trước đây.

Em hiểu các công thức đang kiểm tra giới hạn độ sâu và số lượng địa chỉ. Tuy nhiên, vì sao các địa chỉ sau biến đổi vẫn liên tiếp và vì sao lập luận bao quát được cả các bản ghi trong chuỗi tràn — **không rút ra được từ trang chiếu** một cách đầy đủ ở `lec12-s04-09`.

---

# 2. Đánh giá tổng thể sau chỉnh sửa

**Bản hiện tại có tiến bộ cụ thể trong cách diễn đạt và liên kết công thức với ví dụ. Tuy nhiên, ba vấn đề được ưu tiên cao nhất ở lần nhận xét trước vẫn còn.**

1. Công thức chi phí chưa phân biệt độ dài chuỗi với số khối thực sự phải đọc.
2. Hình giúp sinh viên hiểu sự khác nhau giữa hai độ sâu vẫn xuất hiện sau định nghĩa và bất biến.
3. Thuật toán chưa minh họa được hai trường hợp khó là trùng toàn bộ mã băm và phải tách nhiều lần.

Tôi đã kiểm tra lại phép băm của cả 12 mã giảng viên ở `lec12-s04-01` và mô phỏng bảy lần chèn từ Srinivasan đến Katz. Các thùng, tiền tố, độ sâu và số địa chỉ trong những ví dụ này đều nhất quán.

Điểm mạnh nổi bật của phần này là đã xây dựng được một ví dụ xuyên suốt đủ phong phú để giải thích gần như toàn bộ lý thuyết.

Điểm hạn chế lớn nhất là **sinh viên thường phải đọc công thức trước, rồi chờ vài trang sau mới gặp hình giúp mình hiểu công thức ấy**. Điều này đặc biệt rõ ở `lec12-s04-04`, `lec12-s04-04b` và `lec12-s04-06`.

# 3. Đối chiếu với các đề xuất lần trước

Việc đối chiếu dưới đây dựa trên mô tả phiên bản trước trong `nhan-xet-truoc.md`. Tôi phân biệt những thay đổi mới với những nội dung tốt đã được ghi nhận ở vòng trước.

## 3.1. Những đề xuất đã được thực hiện tốt

### Bổ sung diễn biến số địa chỉ của Mozart — `lec12-s04-04b`

**Mức độ thực hiện tốt về toán học, một phần về trực quan.**

Lần trước, trang chỉ minh họa trường hợp \(2^{1-1}=1\). Bản hiện tại đã bổ sung đầy đủ diễn biến được đề xuất:

\[
[\text{Mozart}]\colon
2^{1-1}=1\to2^{2-1}=2\to2^{3-1}=4.
\]

Đây là thay đổi có giá trị nhất của vòng chỉnh sửa này.

Sinh viên có thể quan sát được hai đại lượng biến thiên khác nhau.

- Độ sâu toàn cục tăng từ 1 lên 2 rồi lên 3.
- Độ sâu của thùng Mozart vẫn bằng 1.
- Số địa chỉ cùng dẫn đến Mozart tăng từ 1 lên 2 rồi lên 4.

Việc tô màu riêng hai độ sâu cũng giúp người học nhận ra đại lượng nào đang thay đổi.

Phần còn thiếu là ba hình địa chỉ tương ứng. Tại thời điểm đọc trang này, sinh viên chưa được xem Einstein và Gold, nên dãy số vẫn mang tính thông báo kết quả.

### Sửa nhãn số mục sau khi tách — `lec12-s04-06`

**Mức độ thực hiện tốt và đầy đủ.**

Lần trước, nhãn “hai thùng mới: 1 mục” có thể khiến người học hiểu rằng hai thùng cùng nhận tổng cộng một mục.

Bản hiện tại đã đổi thành “mỗi thùng mới: 1 mục”.

Cách viết này chính xác, ngắn và khớp với công thức ngay bên dưới. Nên giữ nguyên.

## 3.2. Những đề xuất đã được thực hiện một phần

### Làm rõ điều kiện trùng mã băm — `lec12-s04-05`

Lưu đồ trước đây hỏi “cả thùng, \(v\) cùng mã?”. Bản hiện tại đã đổi thành “cả thùng, \(v\) trùng băm?”.

Việc thêm chữ “băm” giúp xác định đối tượng được so sánh. Tuy nhiên, sinh viên vẫn chưa biết phải so sánh bao nhiêu bit.

Đây là điểm quan trọng vì `lec12-s04-03` ghi rõ các mã đang hiển thị chỉ là **bốn bit đầu**.

Nên dùng câu hỏi đầy đủ:

> Mọi bản ghi trong thùng và bản ghi mới có cùng toàn bộ mã băm không?

Có thể dành thêm một dòng cho nút quyết định này vì đây là điều kiện quyết định thuật toán có tiếp tục tách được hay không.

### Liên kết ví dụ với công thức đếm địa chỉ — `lec12-s04-04b`, `lec12-s04-06`, `lec12-s04-08`

Hiện đã có ba diễn biến số học bổ sung cho nhau.

- Mozart minh họa số địa chỉ của một thùng không bị tách, từ 1 lên 2 rồi lên 4.
- Einstein minh họa nhân đôi rồi tách, từ 1 lên 2 rồi mỗi thùng con nhận 1.
- Katz minh họa tách ngay khi đã có hai địa chỉ, mỗi thùng con nhận 1.

Đây là một bộ ví dụ rất tốt về mặt sư phạm.

Tuy nhiên, sinh viên vẫn phải tự phát hiện rằng ba dãy số này đang mô tả ba tình huống khác nhau của cùng một công thức. Nên đặt tên cho từng diễn biến và liên hệ chúng trực tiếp với nhau.

### Thống nhất màu sắc và ký hiệu — `lec12-s04-03` đến `lec12-s04-09`

Màu tím cho \(g\), xanh lục cho \(g_j\) tiếp tục phát huy tác dụng, đặc biệt trong dãy công thức Mozart mới bổ sung.

Tuy nhiên, hình Einstein và công thức chứng minh vẫn chủ yếu dùng một màu. Nét viền đậm đang đồng thời được dùng để đánh dấu bản ghi mới, bit đang xét và thùng đang thay đổi.

Quy ước hình ảnh chưa đủ nhất quán để sinh viên nhìn vào một chi tiết là nhận ra ngay vai trò của nó.

## 3.3. Những đề xuất quan trọng chưa được thực hiện đáng kể

- **`lec12-s04-00`** — Chưa có hình so sánh hai đường tìm kiếm cho cùng một truy vấn, chưa giải thích nguồn gốc của năm khối.
- **`lec12-s04-01`** — Chưa sửa phạm vi áp dụng của công thức chi phí. Chưa có trường hợp tìm 15151 ngay trong thùng chính có nối tràn.
- **`lec12-s04-01`** — Hai ví dụ giảng viên và `takes` vẫn nằm chung một trang, chưa giải thích sự thay đổi sức chứa từ 2 sang 25 và giả thiết của phép tính 480 thùng.
- **`lec12-s04-03`** — Tiêu đề nói ba lần chèn đầu nhưng hình chủ yếu thể hiện trạng thái trước và sau lần chèn thứ ba.
- **`lec12-s04-04`** — Vẫn chỉ có hai định nghĩa, chưa có hình minh họa trường hợp hai độ sâu khác nhau.
- **`lec12-s04-04b`** — Đã bổ sung dãy công thức Mozart nhưng chưa cho sinh viên đếm địa chỉ, quan sát bit tự do rồi phát hiện quy luật.
- **`lec12-s04-05`** — Chưa có ví dụ tách nhiều lần và ví dụ trùng toàn bộ mã băm.
- **`lec12-s04-06`** — Chưa có hình diễn biến riêng cho Gold khi bảng tăng từ bốn lên tám địa chỉ.
- **`lec12-s04-07`** — Câu hỏi Katz vẫn yêu cầu chọn ngay thao tác, chưa dẫn sinh viên qua các bước xác định thùng đích và số địa chỉ.
- **`lec12-s04-08`** — Chưa có chú thích tổng hợp tám địa chỉ, năm thùng và bảy bản ghi.
- **`lec12-s04-09`** — Chưa có hình minh họa hai phép biến đổi trong chứng minh, chưa quay lại bài toán số lần đọc đĩa để khép mạch.

## 3.4. Những điểm tốt đã có từ vòng trước và nên giữ

Các nội dung sau đã được báo cáo trước ghi nhận.

- Tên khoa, tên giảng viên và bốn bit đầu của mã băm ở `lec12-s04-03`.
- Hai phép cập nhật độ sâu ở `lec12-s04-05`.
- Ba trạng thái Einstein và ba phép đếm tương ứng ở `lec12-s04-06`.
- Việc khoanh bit thứ ba của Wu, Einstein và Gold ở `lec12-s04-06`.
- Cặp câu hỏi và lời giải Katz ở `lec12-s04-07`, `lec12-s04-08`.
- Hai đẳng thức về nhân đôi và tách ở `lec12-s04-09`.

Đây là những thành phần nên tiếp tục sử dụng khi tổ chức lại mạch.

---

# 4. Những điều cần sửa trước hết

## Ưu tiên 1. Sửa cách phát biểu chi phí tìm kiếm

**Trang `lec12-s04-01`.**

Đây là vấn đề quan trọng nhất về độ chính xác.

Trang định nghĩa \(c\) là số thùng tràn rồi đặt công thức dưới nhãn “Tìm \(v\)”:

\[
(1+c)(t_S+t_T).
\]

Chính hình trên trang cho phép sinh viên tìm được phản ví dụ.

Giả sử tìm một bản ghi theo mã giảng viên duy nhất. Thùng 5 có một thùng tràn.

- Tìm 15151 thì thấy ngay trong khối chính, mất 4,1 ms.
- Tìm 98345 thì phải đọc cả khối chính và khối tràn, mất 8,2 ms.

Cả hai truy vấn đều có \(c=1\), nhưng chi phí khác nhau.

### Cách sửa

Giới thiệu số khối thực sự đọc trước.

\[
T(v)=k(v)(t_S+t_T).
\]

Trong mô hình chi phí đang sử dụng, ghi rõ:

- \(k(v)\) là số khối thực sự đọc khi tìm \(v\).
- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.

Sau đó mới xét trường hợp phải đọc hết chuỗi.

\[
k_{\max}=1+c,\qquad
T_{\max}=(1+c)(t_S+t_T).
\]

Nếu muốn giữ nguyên công thức hiện tại và hạn chế số ký hiệu, chỉ cần đổi nhãn thành **“Chi phí khi phải đọc hết chuỗi tràn”**.

### Hình đề xuất

Giữ nguyên tám thùng, lần lượt thực hiện ba truy vấn.

1. **Tìm 22222.** Làm sáng thùng 2, ghi “1 khối · 4,1 ms”.
2. **Tìm 15151.** Làm sáng riêng khối chính của thùng 5, giữ khối tràn màu nhạt, ghi “1 khối · 4,1 ms”.
3. **Tìm 98345.** Làm sáng khối chính rồi đến khối tràn, ghi “2 khối · 8,2 ms”.

Đánh số thứ tự đọc ngay trên từng khối.

Câu hỏi nên đặt trước công thức:

> Hai khóa cùng băm vào thùng 5. Vì sao một khóa cần đọc một khối, khóa kia cần đọc hai khối?

Khi đã trả lời được câu hỏi này, sinh viên có thể tự xây dựng mô hình chi phí.

## Ưu tiên 2. Cho sinh viên thấy hai độ sâu khác nhau trước khi định nghĩa

**Trang `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-06`.**

Đây là thay đổi có tác động lớn nhất đến khả năng hiểu trực quan băm mở rộng.

Ở `lec12-s04-03`, sinh viên nhìn thấy hai trạng thái.

- Trước Mozart, hai độ sâu cùng bằng 0.
- Sau Mozart, hai độ sâu cùng bằng 1.

Sang `lec12-s04-04`, sinh viên được giới thiệu hai định nghĩa khác nhau khi chưa gặp tình huống buộc phải phân biệt chúng.

Một sinh viên hoàn toàn có thể hỏi:

> Nếu số bit để tra bảng cũng là số bit để xác định thùng thì tại sao phải đặt hai tên?

Đây là câu hỏi hợp lý theo những gì người học đã được nhìn thấy.

### Hình đề xuất cho `lec12-s04-04`

Dùng trạng thái ngay sau khi chèn Einstein ở `lec12-s04-06`.

Bên trái vẽ bốn dòng địa chỉ, bên phải vẽ ba thùng.

- `00` và `01` cùng trỏ đến thùng Mozart.
- `10` trỏ đến thùng Wu và Einstein.
- `11` trỏ đến thùng Srinivasan.

Đặt một ngoặc ôm hai dòng `00`, `01`. Tô tím hai bit dùng để tra bảng và tô xanh lục bit đầu bằng 0 xác định thùng Mozart.

Đặt hai câu hỏi cạnh hình:

> Muốn chọn đúng một trong bốn dòng của bảng, cần xem mấy bit?

> Muốn biết một bản ghi có thuộc thùng Mozart hay không, cần xem mấy bit?

Sau khi sinh viên trả lời, mới hiện hai định nghĩa.

- **Độ sâu toàn cục \(g=2\).** Bảng dùng hai bit để chọn địa chỉ.
- **Độ sâu cục bộ của thùng Mozart bằng 1.** Chỉ cần bit đầu bằng 0 để xác định thùng này.

Hai thùng còn lại có độ sâu cục bộ bằng 2.

Bổ sung công thức ngắn:

\[
\text{Số mục của bảng địa chỉ}=2^g.
\]

Sinh viên sẽ hiểu ngay vì sao có bốn địa chỉ nhưng chỉ có ba thùng dữ liệu.

Trang `lec12-s04-04` hiện còn rất nhiều khoảng trống, đủ để thực hiện thay đổi này mà không cần tăng số trang.

## Ưu tiên 3. Hoàn thiện nhánh trùng băm và vòng lặp thử lại

**Trang `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Đây là phần sinh viên có thể trả lời đúng toàn bộ các ví dụ hiện tại nhưng vẫn chưa tự chạy được thuật toán với dữ liệu mới.

### Tình huống A. Hai bản ghi có cùng phần mã đang hiển thị

Dùng ngay Gold ở `lec12-s04-06`.

- Wu có mã bắt đầu bằng `1010`.
- Einstein có mã bắt đầu bằng `1001`.
- Gold có mã bắt đầu bằng `1001`.

Đặt câu hỏi:

> Gold giống Einstein ở cả bốn bit đang thấy. Tại sao vẫn tách được thùng?

Wu khác hai người còn lại ở bit thứ ba. Vì vậy, cả nhóm vẫn có thể được chia thành hai nhóm.

Ví dụ này giải thích trực tiếp vì sao trong lưu đồ phải kiểm tra **mọi bản ghi trong thùng và bản ghi mới**.

Hai bản ghi có cùng phần mã đang hiển thị chưa đủ để kết luận rằng phải nối tràn.

### Tình huống B. Tách một lần vẫn chưa đủ

Có thể minh họa tình huống này bằng chính các nhân vật đã có, chỉ cần thay đổi thứ tự chèn trong một ví dụ phụ.

Giả sử chèn lần lượt Einstein, Gold, Mozart rồi Wu. Mỗi thùng chứa hai bản ghi.

**Trạng thái ban đầu trước khi chèn Wu**

- Thùng `0` chứa Mozart `0011`.
- Thùng `1` chứa Einstein `1001` và Gold `1001`.
- Wu `1010` đang chờ chèn.
- Bảng đang dùng một bit.

**Lần tách thứ nhất**

Nhân đôi bảng và xét bit thứ hai.

- Einstein, Gold và Wu đều bắt đầu bằng `10`.
- Einstein và Gold vẫn nằm trong thùng `10`.
- Thùng `11` vừa tạo còn trống.
- Wu vẫn chưa chèn được.

Đây là trạng thái trung gian quan trọng mà ví dụ hiện tại chưa có.

**Thử lại**

Tra thùng `10`. Thùng vẫn đầy nên phải tiếp tục xử lý.

**Lần tách thứ hai**

Nhân đôi bảng lần nữa và xét bit thứ ba.

- Einstein và Gold vào thùng `100`.
- Wu vào thùng `101`.

Lúc này chèn thành công.

### Hình đề xuất

Vẽ ba khung liên tiếp, giữ thùng Mozart cố định.

1. Thùng `1` đầy, Wu đứng ngoài.
2. Thùng `10` vẫn đầy, thùng `11` rỗng, Wu vẫn đứng ngoài.
3. Thùng `100` chứa Einstein và Gold, thùng `101` chứa Wu.

Khoanh bit thứ hai ở khung giữa và bit thứ ba ở khung cuối.

Đặt câu hỏi giữa hai lần tách:

> Đã tạo thêm một thùng trống. Vì sao Wu vẫn chưa vào được?

Đây là cách giải thích trực quan cả mũi tên “thử lại” lẫn sự khác nhau giữa tạo thêm dung lượng và tạo đúng nơi chứa bản ghi.

### Tình huống C. Không thể phân biệt bằng bất kỳ bit nào

Vẽ một thùng chứa hai giảng viên thuộc cùng một khoa. Một giảng viên thứ ba cùng khoa đang chờ chèn.

Ghi rõ cả ba bản ghi có cùng **toàn bộ mã băm**, do cùng giá trị khóa băm.

Vẽ một khối tràn nối với thùng chính và chứa bản ghi thứ ba.

Câu kết:

> Xem thêm bit cũng không thể chia ba bản ghi này thành hai nhóm khác nhau. Ta phải dùng thùng tràn.

Ví dụ này đặc biệt phù hợp với băm theo khoa vì nhiều giảng viên cùng khoa là tình huống tự nhiên.

Nếu trình bày thuật toán đầy đủ, cần bổ sung rằng khi tách một thùng đã có chuỗi tràn, phải phân phối lại cả các bản ghi trong chuỗi đó.

## Ưu tiên 4. Hoàn thiện trực quan hóa công thức đếm địa chỉ

**Trang `lec12-s04-04b`, `lec12-s04-05`, `lec12-s04-08`.**

Dãy công thức Mozart mới bổ sung là bước tiến tốt. Bước tiếp theo nên là để sinh viên tự đếm được ba kết quả trước khi đọc công thức.

### Hình đề xuất thứ nhất – Theo dõi riêng thùng Mozart

Giữ nguyên thùng Mozart ở cùng vị trí qua ba khung.

- Sau Mozart, địa chỉ `0` dẫn đến thùng Mozart.
- Sau Einstein, hai địa chỉ `00`, `01` dẫn đến thùng Mozart.
- Sau Gold, bốn địa chỉ `000`, `001`, `010`, `011` dẫn đến thùng Mozart.

Chỉ thay đổi các dòng địa chỉ bên trái và số mũi tên. Đặt dãy công thức hiện có ngay dưới ba hình tương ứng.

\[
2^{1-1}=1
\longrightarrow2^{2-1}=2
\longrightarrow2^{3-1}=4.
\]

Đặt câu hỏi:

> Bản ghi Mozart có được sao chép thêm lần nào không? Vì sao số mũi tên dẫn đến nó vẫn tăng?

Sinh viên sẽ nhận ra rằng nhân đôi bảng địa chỉ chỉ cần sao chép con trỏ.

### Hình đề xuất thứ hai – Phần cố định và phần tự do

Dùng hình sau Gold, trước Katz ở `lec12-s04-07`.

Làm nổi ba nhóm địa chỉ.

- Nhóm `0**` có bốn địa chỉ dẫn đến Mozart.
- Nhóm `11*` có hai địa chỉ dẫn đến Srinivasan và El Said.
- Nhóm `100` có một địa chỉ dẫn đến Einstein và Gold.

Chú thích mỗi dấu `*` có thể nhận giá trị 0 hoặc 1.

Sau khi sinh viên đếm được 4, 2 và 1, mới hiện:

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

Từ đó tổng quát hóa thành \(2^{g-g_j}\).

### Nối trực tiếp với quyết định trong thuật toán

Ngay dưới hai trường hợp ở `lec12-s04-04b`, bổ sung ý nghĩa thao tác.

- **Một địa chỉ.** Muốn tách thùng phải tạo thêm địa chỉ bằng cách nhân đôi bảng.
- **Từ hai địa chỉ trở lên.** Có thể chia các địa chỉ hiện có thành hai nhóm.

Điều kiện chung là thùng đầy và các mã băm còn có thể phân biệt được.

Câu “\(g_j\) tăng 1, số mục giảm nửa” cũng nên viết đầy đủ hơn:

> Khi giữ nguyên \(g\) và tách một thùng, mỗi thùng con nhận một nửa số địa chỉ của thùng cũ.

## Ưu tiên 5. Làm rõ động lực chuyển từ băm tĩnh sang băm mở rộng

**Trang `lec12-s04-01`, `lec12-s04-03`.**

Hình băm tĩnh có một chi tiết rất tốt nhưng chưa được khai thác. Thùng 4 hoàn toàn trống trong khi thùng 5 đã phải nối thêm một khối.

Nên kết thúc ví dụ bằng câu hỏi:

> Thùng 4 còn trống. Tại sao không đưa 98345 vào đó?

Sinh viên có thể trả lời bằng phép tính vừa học. Khi tra 98345, hàm băm dẫn đến thùng 5. Nếu tùy tiện đặt ở thùng 4, lần tìm sau không biết phải đến đó.

Tiếp tục hỏi:

> Có thể tạo thêm chỗ cho riêng nhóm khóa quá đông mà vẫn tính được nơi cần tìm không?

Đây là động lực tự nhiên để giới thiệu bảng địa chỉ có thể thay đổi và phép tách thùng.

### Làm rõ phép tính `takes`

Phần cuối `lec12-s04-01` nên chuyển sang một trạng thái hình riêng hoặc một trang phụ.

Ghi rõ các giả thiết tương ứng với phép tính hiện tại.

- Ban đầu có 10.000 bản ghi.
- Mỗi khối chứa 25 bản ghi.
- Cấp thêm 20% số thùng so với mức tối thiểu ban đầu.
- Số thùng chính được giữ cố định ở 480.
- Dữ liệu tăng lên 100.000 bản ghi.

Vẽ một chuỗi gồm một khối chính và tám khối tràn, khối cuối chưa đầy.

\[
\frac{100\,000}{480}\approx208{,}3
\quad\text{bản ghi/thùng}.
\]

\[
\left\lceil\frac{208{,}3}{25}\right\rceil=9
\quad\text{khối}.
\]

Giữ cách nói “tải trung bình” đang có và bổ sung một câu:

> Chín khối là dung lượng cần để chứa lượng dữ liệu bằng tải trung bình của một thùng. Số khối phải đọc còn phụ thuộc vào bản ghi cần tìm.

Cũng cần lưu ý rằng làm tròn lên sau khi lấy tải trung bình chỉ cho một ước lượng dung lượng theo tải trung bình. Phép tính này chưa xác định chính xác trung bình độ dài các chuỗi khi tải phân bố ngẫu nhiên.

---

# 5. Góp ý về trình bày theo từng trang

## `lec12-s04-00` — Chỉ mục băm

Câu mở đầu đã nêu được lợi ích định lượng. Tuy nhiên, cụm “bảng lớn thì tách thùng” có thể khiến sinh viên hiểu rằng cứ tăng kích thước bảng là phải tách.

Đề nghị đổi thành một câu hỏi lớn:

> **Biết chính xác khóa cần tìm, liệu ta có thể tính ra khối chứa bản ghi để chỉ đọc một khối đĩa?**

Bên dưới dùng hai đường tìm kiếm song song cho cùng một truy vấn.

- Đường B+-Tree thể hiện bốn khối chỉ mục và một khối dữ liệu theo ví dụ đang xét, đánh số thứ tự đọc.
- Đường băm thể hiện khóa, bước tính mã băm, xác định địa chỉ trong bộ nhớ và một khối dữ liệu trên đĩa.

Ghi rõ giả thiết của phép so sánh, bao gồm việc các khối trên đường đi của B+-Tree cần được đọc từ đĩa, bảng địa chỉ băm nằm trong bộ nhớ và thùng không tràn.

Như vậy sinh viên sẽ hiểu nguồn gốc của hai con số 1 và 5, đồng thời tránh suy luận rằng mọi B+-Tree đều cần đọc năm khối.

## `lec12-s04-01` — Băm tĩnh

Đây vẫn là trang có mật độ kiến thức cao nhất.

Hình nhỏ phía trên bên phải đang phải giải thích đồng thời hàm băm, nối tràn, tìm kiếm và chi phí đọc đĩa. Bên dưới lại chuyển sang một bảng dữ liệu khác.

Nên chia thành hai nhịp hình.

1. Phóng lớn ví dụ giảng viên, thực hiện tìm kiếm và đếm khối.
2. Chuyển sang `takes`, minh họa chuỗi một khối chính và tám khối tràn.

Nên nối phép tính của 98345 với thùng 5 bằng một đường đi liên tục, sau đó kéo xuống thùng tràn. Hiện tại sinh viên phải tự nối ba vị trí này bằng mắt.

## `lec12-s04-03` — Ba lần chèn đầu

Hình đã phân biệt được tên giảng viên, khoa và mã băm. Nên thêm một dòng ngắn:

> Khóa tìm kiếm là tên khoa. Mỗi bản ghi được ghi bằng tên giảng viên. Bốn bit đầu của mã băm theo khoa được cho sẵn.

Để tiêu đề “ba lần chèn đầu” phù hợp với diễn biến hình, nên cho thấy thêm ba trạng thái.

1. Srinivasan vào thùng rỗng, còn một ô.
2. Wu vào ô còn lại, thùng đầy.
3. Mozart xuất hiện ở ngoài thùng.

Dừng ở đây để hỏi:

> Có thể dùng một bit để chia ba bản ghi này thành hai nhóm không?

Sau đó mới khoanh bit đầu tiên và hiện hai thùng con.

Nên giải thích trạng thái \(g=0\) bằng nhãn “chưa cần xem bit nào vì chỉ có một thùng”.

Câu “Thùng đầy thì dùng thêm một bit để chia đôi” cũng nên điều chỉnh để phù hợp với lưu đồ phía sau.

> Khi cần chèn vào thùng đầy, ta thử dùng thêm một bit để tách thùng nếu các mã băm còn phân biệt được.

## `lec12-s04-04` — Hai độ sâu

Hai định nghĩa chính xác và gọn. Vấn đề chủ yếu là thiếu đối tượng để quan sát.

Đề nghị dùng hình sau Einstein như đã mô tả ở ưu tiên 2.

Có thể giữ hai câu ngắn cạnh hình.

- \(g\) trả lời câu hỏi “Tra bảng bằng bao nhiêu bit?”
- \(g_j\) trả lời câu hỏi “Riêng thùng này được nhận diện bằng bao nhiêu bit?”

Đây nên là trang sinh viên hiểu được sự khác nhau giữa hai độ sâu ngay khi đọc.

## `lec12-s04-04b` — Bất biến của bảng địa chỉ thùng

Nên giữ dãy công thức Mozart mới bổ sung và đặt cạnh ba hình đếm địa chỉ.

Ba bất biến nên được diễn đạt thành ba việc sinh viên có thể tự kiểm tra trên hình.

- **I1.** So độ dài tiền tố của thùng với độ dài địa chỉ.
- **I2.** Đếm các mũi tên dẫn đến thùng và kiểm tra chúng tương ứng với một nhóm địa chỉ liên tiếp.
- **I3.** Đối chiếu phần đầu mã băm của từng bản ghi với tiền tố của thùng.

Có thể đổi tiêu đề thành:

> **Một bảng địa chỉ đúng phải thỏa mãn những điều gì?**

Sau khi sinh viên kiểm tra được trên ví dụ mới đặt tên ba điều này là bất biến.

Nên bỏ việc đánh số hai lần như “1. (I1)”, “2. (I2)”, “3. (I3)”. Chỉ giữ các nhãn I1, I2 và I3 để giảm chi tiết thị giác.

## `lec12-s04-05` — Thuật toán chèn

Lưu đồ đủ các nhánh chính nhưng chữ trong các nút còn nhỏ. Phần đầu vào và đầu ra chiếm khá nhiều diện tích so với giá trị giải thích.

Nên dành phần lớn chiều ngang cho lưu đồ với ba câu hỏi chính.

1. Thùng còn chỗ không?
2. Mọi bản ghi, kể cả bản ghi mới, có cùng toàn bộ mã băm không?
3. Chỉ có một địa chỉ dẫn đến thùng này không?

Đặt điều kiện \(g_j=g\) cạnh câu hỏi thứ ba.

Hai phép cập nhật nên được giữ và đặt sát các bước tương ứng.

- Khi nhân đôi bảng, tăng \(g\), sao chép con trỏ, giữ nguyên các thùng dữ liệu và độ sâu cục bộ.
- Khi tách, tăng độ sâu cục bộ của cả hai thùng con, chia địa chỉ và bản ghi theo cùng một bit.
- Sau khi tách, quay lại tra bảng với bản ghi đang chờ chèn.

Một câu cần nhấn mạnh:

> Nhân đôi bảng tạo thêm địa chỉ. Tách thùng tạo thêm nơi chứa bản ghi.

Đây là sự phân biệt quan trọng nhất để chạy đúng thuật toán.

## `lec12-s04-06` — Einstein, El Said, Gold

Ba hình Einstein tiếp tục là mẫu trình bày tốt nhất của toàn mạch. Nhãn “mỗi thùng mới: 1 mục” đã khắc phục được sự mơ hồ của phiên bản trước.

Điểm cần làm thêm là biến hàng Gold thành một diễn biến hình.

### Hình đề xuất

- Bắt đầu với bảng có bốn địa chỉ và ba thùng sau El Said.
- Nhân đôi thành tám địa chỉ, giữ nguyên ba thùng dữ liệu.
- Làm sáng riêng `100` và `101`, cùng trỏ đến thùng Wu và Einstein.
- Khoanh bit thứ ba của Wu, Einstein và Gold.
- Chuyển Wu sang `101`, đưa Einstein và Gold vào `100`.

Giữ thùng Mozart và thùng Srinivasan, El Said ở vị trí ổn định trong cả quá trình.

Ghi số lượng ngay dưới từng trạng thái.

- Trước nhân đôi có 4 địa chỉ và 3 thùng.
- Sau nhân đôi có 8 địa chỉ và 3 thùng.
- Sau tách có 8 địa chỉ và 4 thùng.

Đây chính là trạng thái xuất phát của câu hỏi Katz.

Ngoài ra, nên đổi tiêu đề cột “Đầy” thành “Đầy trước khi chèn?” và cột \(g_j,g\) thành “Độ sâu trước khi chèn” để xác định thời điểm quan sát.

## `lec12-s04-07` — Câu hỏi Katz

Đây tiếp tục là câu hỏi kiểm tra tốt nhất trong mạch. Cả bốn phương án đều tương ứng với một nhánh của thuật toán.

Nên giữ câu hỏi chính và bổ sung các câu hỏi dẫn đường.

1. Katz đi tới dòng địa chỉ nào?
2. Thùng đích còn chỗ không?
3. Có thể phân biệt các bản ghi bằng bit tiếp theo không?
4. Có bao nhiêu địa chỉ đang dẫn đến thùng này?

Sau khi sinh viên trả lời, mới yêu cầu chọn một trong bốn phương án.

Nên bổ sung một câu hỏi phụ:

> **Thùng Wu còn một ô trống. Vì sao không đưa Katz vào đó?**

Sinh viên phải giải thích rằng mã của Katz bắt đầu bằng `111`, trong khi thùng Wu được nhận diện bằng `101`. Nếu đưa Katz vào thùng Wu thì lần tra sau sẽ tìm sai nơi.

Câu hỏi này kiểm tra trực tiếp bất biến I3, đồng thời nối lại tình huống thùng 4 còn trống trong ví dụ băm tĩnh ở `lec12-s04-01`.

## `lec12-s04-08` — Lời giải Katz

Lời giải có hai điểm rất tốt.

- Nêu rõ hai địa chỉ `110` và `111` đã tồn tại.
- Phân biệt bảng địa chỉ trong bộ nhớ với các thùng dữ liệu trên đĩa.

Tuy nhiên, trên ảnh cuối, đường tra Mozart được nhấn khá mạnh và thu hút nhiều sự chú ý trong trang có tiêu đề chèn Katz.

### Trình tự hiện hình đề xuất

1. Giữ nguyên trạng thái trước khi chèn Katz.
2. Tô hai dòng `110` và `111` cùng dẫn đến một thùng.
3. Khoanh bit thứ ba của El Said, Srinivasan và Katz.
4. Tách thùng và đưa từng bản ghi về đúng vị trí.
5. Hiện phép đếm \(2^{3-2}=2\to2^{3-3}=1\).
6. Sau khi hoàn tất Katz, chuyển sang kiểm tra thùng Mozart và tổng số địa chỉ.

Ghi một dòng tổng kết ngay dưới hình:

> **8 dòng địa chỉ · 5 thùng dữ liệu · 7 bản ghi.**

Ba con số này giúp sinh viên phân biệt rõ những đại lượng thường bị nhầm lẫn trong băm mở rộng.

Ngoài ra, ở đường tra Mozart, nên ghi `Music → 0011…` phía đầu mũi tên. Tên Mozart xuất hiện trong bản ghi kết quả. Như vậy hình sẽ thể hiện đúng thuộc tính đang được băm theo tiêu đề của ví dụ.

## `lec12-s04-09` — Ý tưởng chứng minh

Hai đẳng thức hiện tại đúng và có liên quan trực tiếp đến thuật toán. Phần còn thiếu là giải thích vì sao các phép biến đổi bảo toàn cả ba bất biến.

### Hình thứ nhất – Nhân đôi bảng

Vẽ hai trạng thái trước và sau.

- Trước, dòng `0` trỏ đến A, dòng `1` trỏ đến B.
- Sau, `00` và `01` trỏ đến A, `10` và `11` trỏ đến B.

Giữ hai thùng ở nguyên vị trí và đặt cạnh hình:

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Giải thích rằng mỗi địa chỉ cũ sinh ra hai địa chỉ liên tiếp bằng cách nối thêm bit 0 và bit 1. Các bản ghi chưa di chuyển nên tiền tố của chúng vẫn phù hợp với thùng cũ.

### Hình thứ hai – Tách thùng

Dùng lại ví dụ Katz.

- Trước, `110` và `111` cùng trỏ đến thùng chứa Srinivasan và El Said.
- Sau tách, `110` trỏ đến thùng El Said, `111` trỏ đến thùng Srinivasan.
- Sau khi thử lại, Katz vào thùng `111`.

Đặt công thức cạnh hình:

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Giải thích rằng các địa chỉ và bản ghi được chia theo cùng một bit. Trong thứ tự địa chỉ nhị phân, nhóm có bit tiếp theo bằng 0 và nhóm có bit tiếp theo bằng 1 tạo thành hai đoạn liên tiếp.

Cách giải thích này kiểm tra được cả số lượng địa chỉ, tính liên tiếp và sự phù hợp của tiền tố.

### Hoàn thiện lập luận

Nên bổ sung ba chi tiết ngắn.

- Khi khởi tạo, bảng có một mục trỏ đến một thùng rỗng, cả hai độ sâu đều bằng 0.
- Trước khi tách, luôn có \(g_j<g\), vì nếu ban đầu hai độ sâu bằng nhau thì bảng đã được nhân đôi.
- Bất biến về tiền tố áp dụng cho cả các bản ghi trong chuỗi tràn của thùng.

Cuối cùng, nên diễn đạt rõ bước suy luận từ bất biến đến tính đúng đắn của tra cứu.

> Mỗi bản ghi có tiền tố khớp với thùng chứa nó. Mọi địa chỉ mang tiền tố ấy đều trỏ đến thùng đó. Vì vậy, dùng mã băm của bản ghi để tra bảng sẽ dẫn trở lại đúng thùng hoặc chuỗi tràn cần kiểm tra.

Đây là kết luận mà người học cần mang theo sau khi quên các phép biến đổi đại số.

---

# 6. Đề xuất tổ chức lại mạch dẫn dắt

Có thể giữ nguyên phần lớn nội dung và số trang hiện tại. Thay đổi quan trọng nhất là đưa hình minh họa đến đúng lúc sinh viên bắt đầu cần nó.

## Chặng 1. Vì sao cần băm?

**`lec12-s04-00`, `lec12-s04-01`**

- So sánh hai đường tìm kiếm cho cùng một khóa.
- Tự tính địa chỉ của 98345.
- Đếm số khối thực sự đọc khi tìm 22222, 15151 và 98345.
- Quan sát một thùng còn trống trong khi thùng khác đã tràn.
- Xem điều gì xảy ra khi bảng `takes` tăng kích thước.

Câu chuyển:

> Có thể tạo thêm chỗ cho riêng một thùng quá đông mà vẫn tìm được bản ghi bằng cách tính địa chỉ không?

## Chặng 2. Tự khám phá phép tách thùng

**`lec12-s04-03` và phần hình Einstein của `lec12-s04-06`**

- Chèn Mozart, phát hiện có thể chia bằng bit đầu.
- Chèn Einstein, phát hiện cần thêm một bit.
- Nhân đôi bảng địa chỉ, chỉ tách thùng đầy.
- Quan sát thùng Mozart vẫn giữ nguyên dữ liệu.

Câu chuyển:

> Vì sao bảng đã dùng hai bit mà riêng thùng Mozart vẫn chỉ cần một bit?

## Chặng 3. Đặt tên và tổng quát hóa

**`lec12-s04-04`, `lec12-s04-04b`**

- Đặt tên hai độ sâu trên hình vừa quan sát.
- Đếm số địa chỉ dẫn đến Mozart.
- Phân biệt bit cố định và bit tự do.
- Tổng quát hóa thành công thức và ba bất biến.

Câu chuyển:

> Khi một thùng đầy, làm thế nào biết đã có đủ địa chỉ để tách hay chưa?

## Chặng 4. Từ quy luật đến thuật toán

**`lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`**

- Tổng hợp thành lưu đồ.
- Dùng El Said kiểm tra nhánh còn chỗ.
- Dùng Gold kiểm tra nhánh nhân đôi rồi tách.
- Dùng Katz kiểm tra nhánh chỉ tách.
- Dùng ví dụ đổi thứ tự chèn Einstein, Gold, Mozart, Wu để kiểm tra vòng lặp thử lại.
- Dùng ba giảng viên cùng khoa để kiểm tra nhánh nối tràn.

Đến đây sinh viên đã gặp đủ tình huống để tự chạy thuật toán với dữ liệu mới.

## Chặng 5. Vì sao sau mọi lần chèn vẫn tìm đúng?

**`lec12-s04-09`**

- Kiểm tra trạng thái khởi tạo.
- Kiểm tra tác động của nhân đôi và tách lên từng bất biến.
- Thực hiện lại một truy vấn trên bảng vừa xây dựng.

### Hình kết thúc mạch đề xuất

Dùng bảng sau Katz và thực hiện một truy vấn theo khoa có mã băm bắt đầu bằng `1111`.

1. Lấy ba bit đầu `111`.
2. Chọn dòng `111` trong bảng địa chỉ ở bộ nhớ.
3. Đi theo con trỏ đến thùng chứa Srinivasan và Katz trên đĩa.
4. Đọc khối và kiểm tra khóa của các bản ghi trong đó.

Gắn nhãn **“1 lần đọc khối dữ liệu”**, với giả thiết bảng địa chỉ nằm trong bộ nhớ và thùng không tràn.

Đây là cách khép lại câu hỏi ở trang mở đầu. Sinh viên thấy được lợi ích thực tế của toàn bộ phần độ sâu, con trỏ, phép tách và chứng minh bất biến.

---

# 7. Quy ước trực quan nên dùng xuyên suốt

## 7.1. Màu sắc và ký hiệu

**`lec12-s04-03` đến `lec12-s04-09`.**

Có thể tiếp tục sử dụng hệ màu hiện tại nhưng phân công rõ chức năng.

- **Tím** cho độ sâu toàn cục và số bit tra bảng.
- **Xanh lục** cho độ sâu cục bộ và tiền tố cố định của thùng.
- **Cam** cho bit mới đang dùng để tách.
- **Viền đậm** cho thùng hoặc con trỏ đang thay đổi.
- **Nét đứt** cho bản ghi đang chờ chèn.
- **Hai nền nhạt khác nhau** cho bộ nhớ và đĩa.

Đặc biệt, hình Einstein ở `lec12-s04-06` nên dùng cùng màu độ sâu với công thức để người học đối chiếu từng số mũ.

## 7.2. Tăng kích thước những thông tin sinh viên phải đọc

**`lec12-s04-01`, `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Trong ảnh 1600 × 900, nhiều chữ và bit trên hình chỉ cao khoảng 15–17 pixel, trong khi chữ ở phần nội dung chính lớn gần gấp đôi.

Đây lại là những chi tiết sinh viên bắt buộc phải đọc được để theo dõi thuật toán.

Nên dành khoảng hai phần ba diện tích nội dung cho hình ở các trang mô phỏng. Có thể giảm phần chữ nếu hình đã tự giải thích được thao tác.

Ở `lec12-s04-06`, nên phóng lớn lần lượt từng trạng thái rồi mới thu lại thành ba hình để so sánh tổng hợp.

## 7.3. Duy trì vị trí các đối tượng qua từng bước

**`lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`.**

Sinh viên phải theo dõi đồng thời địa chỉ, con trỏ, bản ghi và độ sâu. Nếu vị trí của toàn bộ hình thay đổi giữa hai trạng thái, người học phải tìm lại các đối tượng trước khi quan sát thuật toán.

Nên giữ cố định vị trí những thùng không bị ảnh hưởng và chỉ làm nổi những thay đổi.

- Khi nhân đôi, các dòng địa chỉ thay đổi.
- Khi tách, thùng đích và một số con trỏ thay đổi.
- Khi thử lại, bản ghi đang chờ di chuyển vào thùng.

Đây cũng là cách trực quan nhất để truyền đạt ý tưởng băm mở rộng chỉ tổ chức lại phần dữ liệu cần thiết.

---

# 8. Kết luận và chấm điểm

Bản sau chỉnh sửa đã cải thiện cách liên kết ví dụ Mozart với công thức đếm địa chỉ, làm rõ số mục của mỗi thùng sau khi tách và điều chỉnh cách diễn đạt điều kiện trùng băm.

Trong đó, dãy \(1\to2\to4\) của Mozart là bổ sung đáng giá nhất. Khi đặt cạnh dãy \(1\to2\to1\) của Einstein và \(2\to1\) của Katz, bài giảng đã có đủ ví dụ để sinh viên tự khám phá nguyên tắc hoạt động của bảng địa chỉ.

Tuy nhiên, các thay đổi hiện tại chưa giải quyết được những khoảng trống lớn trong mục **Kể lại như sinh viên**. Người học vẫn cần lời giảng bổ sung để hiểu mô hình chi phí, sự cần thiết của hai độ sâu, điều kiện trùng toàn bộ mã băm và lý do phải thử chèn nhiều lần.

**Nếu chỉ thực hiện ba thay đổi trong vòng tiếp theo, tôi đề xuất ưu tiên theo thứ tự sau.**

1. **Sửa mô hình chi phí và bổ sung trường hợp tìm 15151** ở `lec12-s04-01`. Đây là vấn đề về độ chính xác, có phản ví dụ ngay trên hình.
2. **Đưa hình sau Einstein lên trước hai định nghĩa, cho sinh viên đếm địa chỉ trước khi học công thức** ở `lec12-s04-04`, `lec12-s04-04b`. Tận dụng dãy công thức Mozart vừa bổ sung.
3. **Hoàn thiện lưu đồ bằng ví dụ trùng toàn bộ mã và tách nhiều lần** ở `lec12-s04-05`, sau đó dùng lại các hình biến đổi để giải thích chứng minh ở `lec12-s04-09`.

So với vòng trước, tôi ghi nhận sự tiến bộ về liên kết ví dụ–toán và độ chính xác của nhãn hình. Tuy nhiên, mức cải thiện chưa đủ lớn để thay đổi điểm khi chấm theo bước 0,5. Ba tiêu chí có điều kiện từ 9 trở lên vẫn chưa đạt do những khoảng trống trong phần kể lại.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 9 |

# Nhận xét của Codex: mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 10 trang (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach4-2026-12-21-vong4.md`.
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

Báo cáo căn cứ vào 10 ảnh chụp bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được trang web khi kiểm tra. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên các nhận xét về trình tự xuất hiện của nội dung dựa trên trạng thái cuối của từng trang.

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em muốn tìm một bản ghi theo khóa mà phải đọc càng ít khối đĩa càng tốt. Băm cho phép em tính được nơi cần tìm, nhưng khi dữ liệu tăng mà số thùng chính vẫn cố định, em có thể phải đọc thêm nhiều khối tràn. Phần này đi từ băm tĩnh đến cách tách riêng thùng đầy bằng các bit của mã băm, rồi giải thích vì sao sau nhiều lần chèn vẫn tìm được đúng thùng.

## 1.2. Các phương pháp và thuật toán

### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng.** Dùng khóa để tính ra một trong số các thùng đã được cấp phát cố định.

Em tìm một bản ghi theo các bước sau.

1. Trong hình có tám thùng chính, đánh số từ 0 đến 7. Mỗi thùng chiếm một khối và chứa được hai bản ghi.
2. Em cộng các chữ số của mã giảng viên.
3. Em chia tổng đó cho tám, lấy phần dư.
4. Em đến thùng có số thứ tự bằng phần dư và kiểm tra các bản ghi trong đó.
5. Nếu chưa thấy bản ghi cần tìm và có thùng tràn thì em đi theo mũi tên để tìm tiếp.

Chẳng hạn, tìm 22222 thì em đến thùng 2 và thấy ngay. Tìm 98345 thì em đến thùng 5, gặp 15151 và 33456, phải đọc thêm khối tràn mới thấy 98345.

Em cũng hiểu cách chèn khi thùng đầy.

- Khi 58583 đến, thùng 5 đã đầy nên phải nối thêm một thùng tràn.
- Khi 98345 đến, thùng tràn vừa tạo vẫn còn chỗ nên đưa vào đó.

**Vì sao cách này giải được vấn đề?** Em tính được nơi bắt đầu tìm mà không phải kiểm tra những thùng còn lại.

**Khác B+-Tree ở đâu?** Trang mở đầu cho biết trong ví dụ đang xét, băm đọc một khối còn B+-Tree đọc năm khối. Vì sao cây bốn mức lại cần năm lần đọc và phép so sánh này sử dụng những giả thiết nào — **không rút ra được từ trang chiếu** (`lec12-s04-00`).

Em còn nhận thấy thùng 4 hoàn toàn trống trong khi thùng 5 đã tràn. Như vậy, toàn bảng vẫn có thể còn chỗ mà một nhóm khóa đã phải dùng thêm khối.

### B. Băm mở rộng — `lec12-s04-03`, `lec12-s04-04`

**Ý tưởng.** Khi một thùng quá đông, dùng thêm một bit của mã băm để chia thùng đó thành hai nhóm và thay đổi bảng địa chỉ để lần sau tìm được từng nhóm.

Em kể lại ví dụ Mozart.

1. Ban đầu chỉ có một thùng, chứa được hai bản ghi.
2. Srinivasan và Wu đã nằm trong thùng này.
3. Mozart đến khi thùng đã đầy.
4. Em xem bit đầu tiên của mã băm theo khoa của từng người.
5. Mozart bắt đầu bằng 0 nên vào một thùng. Srinivasan và Wu bắt đầu bằng 1 nên vào thùng còn lại.
6. Bảng địa chỉ có hai dòng, mỗi dòng trỏ đến một thùng.

**Vì sao cách này có ích?** Lần sau, em dùng bit đầu tiên để biết cần đến thùng nào trong hai thùng vừa chia.

**Khác băm tĩnh ở đâu?** Băm tĩnh giữ nguyên số thùng chính và nối thêm khối tràn. Băm mở rộng có thể tạo thêm thùng chính và thay đổi số bit dùng để tra bảng.

Có hai điều em chưa tự giải thích được ở thời điểm này.

- Cách tính từ tên khoa `Music` ra mã băm bắt đầu bằng `0011` — **không rút ra được từ trang chiếu** (`lec12-s04-03`). Em vẫn theo dõi được nếu coi các mã này là dữ liệu cho trước.
- Vì sao cần thêm một bảng địa chỉ nằm giữa mã băm và thùng dữ liệu — **không rút ra được từ trang chiếu** tại `lec12-s04-03`, `lec12-s04-04`. Lúc này mỗi dòng vẫn dẫn đến một thùng riêng. Đến hình Einstein em mới thấy nhiều dòng có thể cùng dẫn đến một thùng.

### C. Tra cứu trong băm mở rộng — `lec12-s04-03`, `lec12-s04-08`

**Ý tưởng.** Dùng một số bit đầu của mã băm để chọn một dòng trong bảng địa chỉ, rồi đi theo con trỏ đến thùng dữ liệu.

Em kể lại đường tra Mozart ở cuối ví dụ.

1. Mozart thuộc khoa Music, có mã băm bắt đầu bằng `0011`.
2. Bảng đang sử dụng ba bit đầu nên em lấy `001`.
3. Em tìm dòng `001` trong bảng địa chỉ nằm trong bộ nhớ.
4. Em đi theo mũi tên đến thùng chứa Mozart trên đĩa.
5. Em đọc thùng và kiểm tra bản ghi.

**Vì sao cách này có ích?** Dù bảng địa chỉ có tám dòng, trong trường hợp này em vẫn chỉ cần đến một thùng dữ liệu.

**Khác băm tĩnh ở đâu?** Trong ví dụ băm tĩnh, em tính trực tiếp số hiệu thùng. Ở đây em tra qua bảng địa chỉ, nơi bốn dòng `000`, `001`, `010`, `011` đều có thể dẫn đến cùng thùng Mozart.

Tuy nhiên, tiêu đề nói băm theo khoa, còn hình lại đặt Mozart ở đầu đường tra. Nếu yêu cầu là tìm tất cả giảng viên thuộc khoa Music, em phải so sánh thuộc tính nào, kiểm tra những bản ghi nào và khi nào được dừng — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-08`).

### D. Chèn vào bảng băm mở rộng — `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng.** Khi thùng đích đầy, kiểm tra xem mã băm có cho phép phân biệt các bản ghi hay không, sau đó xem bảng đã có đủ địa chỉ để chia thùng chưa.

Em kể lại thuật toán bằng lời.

1. Dùng mã băm của bản ghi mới để tra bảng và tìm thùng đích.
2. Nếu thùng còn chỗ thì chèn và kết thúc.
3. Nếu thùng đầy, kiểm tra xem tất cả bản ghi trong thùng và bản ghi mới có giống nhau ở mọi bit băm hay không. Nếu có thì dùng thùng tràn.
4. Nếu các mã băm còn phân biệt được và chỉ có một địa chỉ dẫn đến thùng, em nhân đôi bảng địa chỉ. Mỗi địa chỉ cũ sinh ra hai địa chỉ cùng trỏ đến thùng cũ.
5. Nếu đã có nhiều địa chỉ dẫn đến thùng thì bỏ qua bước nhân đôi.
6. Tạo thêm một thùng. Dùng bit ngay sau phần đầu đã xác định thùng cũ để chia các địa chỉ và bản ghi thành hai nhóm.
7. Quay lại tra bảng và thử chèn bản ghi đang chờ.

Em theo dõi được bốn tình huống cụ thể.

- **Einstein.** Thùng chứa Srinivasan và Wu đã đầy, chỉ có một địa chỉ. Em nhân đôi bảng rồi tách. Wu và Einstein vào thùng `10`, Srinivasan vào thùng `11`.
- **El Said.** Thùng `11` còn chỗ nên chèn thẳng.
- **Gold.** Thùng `10` đã đầy. Em nhân đôi bảng rồi tách theo bit thứ ba. Einstein và Gold vào thùng `100`, Wu vào thùng `101`.
- **Katz.** Em tra dòng `111`, đến thùng chứa Srinivasan và El Said. Thùng này đã có hai địa chỉ `110` và `111`. Em chỉ cần tách thùng, đưa El Said vào `110`, Srinivasan và Katz vào `111`.

**Vì sao cách này có ích?** Em có thể chia riêng thùng quá đông. Các thùng khác vẫn giữ nguyên dữ liệu dù bảng địa chỉ có thể lớn lên.

**Khác cách xử lý thùng đầy trong băm tĩnh ở đâu?** Khi các bit cho phép phân biệt bản ghi, lần tìm sau em có thể đi thẳng đến thùng con tương ứng, tránh phải lần lượt đọc một chuỗi khối tràn.

**Những tình huống em chưa tự chạy được đầy đủ**

- Em đã hiểu phải so sánh mọi bit băm nhờ chú thích mới trong lưu đồ. Tuy nhiên, nếu một bản ghi mới cũng bắt đầu bằng `1001` và đến thùng đang chứa Einstein và Gold, em chưa có đủ dữ liệu để quyết định tách hay nối tràn. Các bit phía sau — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`).
- Em biết phải thử lại sau khi tách. Trạng thái cụ thể khi cả nhóm vẫn đi về cùng một phía và cần tách lần nữa — **không rút ra được từ trang chiếu** qua các ví dụ hiện có (`lec12-s04-05`, `lec12-s04-06`).
- Nếu một thùng đã có chuỗi tràn, sau đó một bản ghi khác mã đến và cần tách thùng, cách xử lý các bản ghi trong chuỗi tràn — **không rút ra được từ trang chiếu** (`lec12-s04-05`).

## 1.3. Các công thức chính

### A. Tính địa chỉ từ mã giảng viên — `lec12-s04-01`

\[
h(98345)=(9+8+3+4+5)\bmod 8=5.
\]

`98345` là khóa cần tìm. Các số trong ngoặc là từng chữ số của khóa. Số 8 là số thùng chính.

Em cộng được 29, chia cho 8 lấy dư được 5. Kết quả cho biết phải bắt đầu tìm ở thùng 5.

Đây là phép tính em có thể tự làm lại với những mã khác rồi kiểm tra trên hình.

### B. Chi phí đọc hết chuỗi — `lec12-s04-01`

\[
(1+c)(t_S+t_T).
\]

Em hiểu số 1 chỉ khối chính, còn \(c\) là số thùng tràn nối với nó. Tổng \(t_S+t_T\) là thời gian đọc một khối theo mô hình của bài.

Với 98345,

\[
(1+1)(4+0{,}1)=8{,}2\ \mathrm{ms}.
\]

Em phải đọc hai khối, mỗi khối mất 4,1 mili giây.

Nhờ nhãn **“Đọc hết chuỗi”**, em hiểu công thức này tính thời gian khi phải đọc toàn bộ chuỗi. Nếu đã thấy một mã giảng viên duy nhất ngay trong khối chính, em có thể dừng sớm hơn.

Tuy nhiên, \(t_S\) và \(t_T\) lần lượt đo thao tác vật lý nào, vì sao mỗi lần đọc khối đều cộng hai thành phần này — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### C. Số thùng và tải trung bình của bảng `takes` — `lec12-s04-01`

\[
n_B=(10\,000/25)\cdot1{,}2=480.
\]

Em hiểu \(n_B\) là số thùng chính được giữ cố định. Em lấy 10.000 chia cho 25 được 400, rồi tăng thêm 20% để được 480 thùng.

\[
\left\lceil\frac{100\,000/480}{25}\right\rceil
=9=1+8.
\]

Em kể lại phép tính thứ hai như sau.

1. Khi có 100.000 bản ghi, số thùng chính vẫn là 480.
2. Mỗi thùng nhận trung bình khoảng 208,3 bản ghi.
3. Chia cho 25 để tính số khối cần chứa lượng bản ghi đó.
4. Làm tròn lên vì phải dùng nguyên khối.
5. Kết quả là một khối chính và tám khối tràn cho lượng dữ liệu bằng tải trung bình của một thùng.

Em hiểu vì sao lợi thế đọc một khối có thể mất đi khi dữ liệu tăng.

Nhưng ý nghĩa ban đầu của 10.000, nguồn gốc của sức chứa 25, lý do chọn hệ số 1,2 và vì sao hình bên cạnh mỗi thùng chỉ chứa hai bản ghi — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

Em cũng chưa thể suy ra số khối đọc trung bình của một lần tìm thành công từ kết quả chín khối này.

### D. Hai độ sâu — `lec12-s04-03`, `lec12-s04-04`

- \(v\) là giá trị khóa đang xét.
- \(h(v)\) là mã băm của khóa.
- \(g\) cho biết cần lấy bao nhiêu bit đầu để chọn một dòng trong bảng địa chỉ.
- \(g_j\) cho biết cần bao nhiêu bit đầu để xác định riêng thùng \(j\).

Em nhắc lại được hai định nghĩa. Tuy nhiên, ở hình Mozart vừa xem, trước khi tách thì hai độ sâu đều bằng 0, sau khi tách đều bằng 1.

Vì sao phải dùng hai đại lượng khác nhau — **không rút ra được từ trang chiếu** tại thời điểm đọc `lec12-s04-04`. Đến `lec12-s04-06`, em mới thấy bảng dùng hai bit nhưng thùng Mozart chỉ cần một bit.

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

Mọi bản ghi trong thùng phải có phần đầu của mã băm giống với phần đầu xác định thùng đó. Nhờ vậy, khi dùng mã băm để tra lại, em có thể đến đúng nơi lưu bản ghi.

**Ví dụ Mozart**

\[
2^{1-1}=1
\longrightarrow 2^{2-1}=2
\longrightarrow 2^{3-1}=4.
\]

Độ sâu toàn cục tăng từ một lên hai rồi lên ba. Thùng Mozart vẫn chỉ cần một bit để xác định.

Vì vậy, số địa chỉ dẫn đến thùng Mozart tăng từ một lên hai rồi lên bốn. Bản ghi Mozart vẫn chỉ có một.

Em kiểm tra được ba kết quả này sau khi xem các hình ở `lec12-s04-03`, `lec12-s04-06` và `lec12-s04-07`. Riêng tại `lec12-s04-04b`, thao tác nào đã làm xuất hiện hai trạng thái sau — **không rút ra được từ trang chiếu** ở thời điểm đó.

**Hai trường hợp dùng để quyết định nhân đôi**

\[
g_j=g\Rightarrow 2^{g-g_j}=1.
\]

Hai độ sâu bằng nhau thì chỉ có một địa chỉ. Nếu cần tách thùng, phải tạo thêm địa chỉ.

\[
g_j<g\Rightarrow 2^{g-g_j}\ge2.
\]

Độ sâu cục bộ nhỏ hơn độ sâu toàn cục thì đã có ít nhất hai địa chỉ. Em có thể chia chúng thành hai nhóm.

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

Quan sát hình Einstein và Katz, em thấy cả hai thùng con đều có độ sâu lớn hơn thùng cũ một đơn vị.

Riêng việc cập nhật cho cả hai thùng con và những độ sâu nào giữ nguyên khi nhân đôi — **không rút ra được từ trang chiếu** nếu chỉ đọc `lec12-s04-05`.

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

**Bản hiện tại đã sửa đúng hai điểm quan trọng về độ chính xác của phát biểu. Khả năng tự học qua hình và trình tự dẫn dắt chưa thay đổi nhiều so với vòng trước.**

Hai thay đổi đáng ghi nhận nhất là:

- `lec12-s04-01` đã giới hạn đúng phạm vi áp dụng của công thức chi phí bằng nhãn “Đọc hết chuỗi”.
- `lec12-s04-05` đã bổ sung chú thích “mọi bit băm”, giải quyết sự mơ hồ giữa trùng tiền tố và trùng toàn bộ mã băm.

Đây đều là những chỉnh sửa nhỏ về số lượng chữ nhưng có giá trị thực chất. Đặc biệt, vấn đề được xếp ưu tiên số một về độ chính xác ở vòng trước đã được xử lý ở mức phát biểu công thức.

Tôi đã kiểm tra lại phép băm của cả 12 mã giảng viên trong `lec12-s04-01` và mô phỏng bảy lần chèn từ Srinivasan đến Katz. Các thùng, tiền tố, độ sâu và số địa chỉ trong những ví dụ này đều nhất quán.

Điểm mạnh nhất của mạch vẫn là **một ví dụ xuyên suốt có thể giải thích gần như toàn bộ lý thuyết băm mở rộng**.

Điểm yếu lớn nhất hiện nay là sinh viên thường gặp khái niệm và công thức trước khi gặp tình huống khiến họ thấy cần đến khái niệm ấy. Đặc biệt, hình giải thích rõ nhất sự khác nhau giữa hai độ sâu nằm ở `lec12-s04-06`, sau cả trang định nghĩa, trang bất biến và trang thuật toán.

---

# 3. Đối chiếu với các đề xuất lần trước

## 3.1. Những đề xuất đã được thực hiện tốt

### Giới hạn phạm vi của công thức chi phí — `lec12-s04-01`

**Mức độ thực hiện tốt, đã giải quyết vấn đề về độ chính xác.**

Vòng trước, công thức

\[
(1+c)(t_S+t_T)
\]

được đặt dưới nhãn “Tìm \(v\)”, dễ khiến sinh viên hiểu rằng mọi truy vấn đều phải đọc hết chuỗi.

Bản hiện tại đã đổi thành **“Đọc hết chuỗi”**. Đây chính là một trong hai phương án sửa được đề xuất lần trước.

Hình cũng đã ghi rõ tên khóa, số khối đọc và đường đi xuống thùng tràn.

- 22222 đọc một khối.
- 98345 đọc hai khối.
- Mũi tên xuống thùng tràn có chú thích “đọc cả chuỗi”.

Công thức và ví dụ đã phù hợp với nhau. Không cần tiếp tục coi đây là lỗi phát biểu toán học.

Phần có thể cải thiện thêm là giúp sinh viên tự phát hiện sự khác nhau giữa độ dài chuỗi và số khối thực sự đọc bằng truy vấn 15151.

### Làm rõ điều kiện trùng toàn bộ mã băm — `lec12-s04-05`

**Mức độ thực hiện tốt về nội dung, một phần về trực quan.**

Lưu đồ hiện có thêm chú thích **“(mọi bit băm)”** ngay trên nút “cả thùng, \(v\) trùng băm?”.

Như vậy, sinh viên đã có căn cứ để phân biệt hai điều kiện.

- Một số bit đầu đang dùng để tra bảng giống nhau.
- Toàn bộ mã băm giống nhau.

Đây là thay đổi quan trọng vì `lec12-s04-03` chỉ hiển thị bốn bit đầu.

Tuy nhiên, chú thích mới khá nhỏ và nằm ngoài nút quyết định. Trong khi đó, đây lại là thông tin quyết định có tiếp tục tách được hay không.

Nên giữ nội dung mới và đưa vào chính câu hỏi trong lưu đồ.

## 3.2. Những đề xuất đã được thực hiện một phần

### Gắn công thức chi phí với đường tìm kiếm — `lec12-s04-01`

Hình hiện tại cho phép kiểm tra khá tốt phép tính 8,2 ms của 98345.

Tuy nhiên, hai khóa đang được so sánh thuộc hai thùng khác nhau. Sinh viên chưa được đặt vào tình huống cùng một thùng, cùng một chuỗi tràn, nhưng chi phí tìm kiếm khác nhau.

Trường hợp 15151 vẫn là bổ sung có giá trị.

### Làm rõ các nhánh của thuật toán — `lec12-s04-05`, `lec12-s04-06`

Lưu đồ đã có đủ các câu hỏi chính và đã làm rõ phạm vi so sánh mã băm.

Ba nhánh được minh họa tốt bằng ví dụ hiện tại.

- Còn chỗ thì chèn El Said.
- Cần nhân đôi rồi tách khi chèn Einstein hoặc Gold.
- Chỉ cần tách khi chèn Katz.

Hai tình huống còn thiếu hình minh họa là phải tách nhiều lần và không thể phân biệt bằng bất kỳ bit nào.

### Liên kết công thức và ví dụ — `lec12-s04-04b`, `lec12-s04-06`, `lec12-s04-08`

Ba diễn biến số học vẫn bổ sung cho nhau rất tốt.

- Mozart có số địa chỉ tăng từ 1 lên 2 rồi lên 4.
- Einstein có số địa chỉ từ 1 lên 2 rồi mỗi thùng con nhận 1.
- Katz có số địa chỉ từ 2 xuống 1 cho mỗi thùng con.

Tuy nhiên, đây là những nội dung đã có và đã được ghi nhận ở vòng trước. Bản hiện tại chưa thể hiện rõ thêm mối quan hệ giữa ba diễn biến này.

## 3.3. Những đề xuất quan trọng chưa được thực hiện đáng kể

- **`lec12-s04-00`** — Chưa có hình so sánh hai đường tìm kiếm, chưa giải thích nguồn gốc của năm lần đọc.
- **`lec12-s04-01`** — Chưa bổ sung truy vấn 15151, chưa giải thích các tham số trong mô hình chi phí và phép tính `takes`.
- **`lec12-s04-03`** — Tiêu đề nói ba lần chèn đầu nhưng hình chủ yếu thể hiện trước và sau lần chèn Mozart.
- **`lec12-s04-04`** — Vẫn chỉ có hai định nghĩa, chưa có hình minh họa hai độ sâu khác nhau.
- **`lec12-s04-04b`** — Chưa cho sinh viên đếm địa chỉ và quan sát bit tự do trước khi tổng quát hóa.
- **`lec12-s04-05`** — Chưa có ví dụ tách nhiều lần và ví dụ nối tràn do trùng toàn bộ mã băm.
- **`lec12-s04-06`** — Chưa có hình diễn biến riêng cho Gold khi bảng tăng từ bốn lên tám địa chỉ.
- **`lec12-s04-07`** — Câu hỏi Katz chưa dẫn sinh viên qua các bước xác định thùng đích và số địa chỉ.
- **`lec12-s04-08`** — Chưa có chú thích tổng hợp tám địa chỉ, năm thùng, bảy bản ghi. Đường tra vẫn ghi Mozart ở đầu vào.
- **`lec12-s04-09`** — Chưa có hình minh họa hai phép biến đổi trong chứng minh, chưa quay lại bài toán số lần đọc đĩa để kết thúc mạch.

## 3.4. Những điểm tốt từ vòng trước nên tiếp tục giữ

- Tên khoa, tên giảng viên và bốn bit đầu của mã băm ở `lec12-s04-03`.
- Dãy công thức Mozart ở `lec12-s04-04b`.
- Hai phép cập nhật độ sâu và mũi tên thử lại ở `lec12-s04-05`.
- Ba trạng thái Einstein cùng nhãn “mỗi thùng mới: 1 mục” ở `lec12-s04-06`.
- Việc khoanh bit thứ ba của Wu, Einstein và Gold ở `lec12-s04-06`.
- Cặp câu hỏi và lời giải Katz ở `lec12-s04-07`, `lec12-s04-08`.
- Phân biệt bảng địa chỉ trong bộ nhớ và thùng trên đĩa ở `lec12-s04-08`.
- Hai đẳng thức về nhân đôi và tách ở `lec12-s04-09`.

---

# 4. Những điều cần sửa trước hết

## Ưu tiên 1. Cho sinh viên thấy sự cần thiết của hai độ sâu

**Trang `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-06`.**

Đây là thay đổi có tác động lớn nhất đến khả năng hiểu trực quan toàn bộ phần băm mở rộng.

Ở `lec12-s04-03`, sinh viên chỉ nhìn thấy hai trạng thái.

- Trước Mozart, hai độ sâu cùng bằng 0.
- Sau Mozart, hai độ sâu cùng bằng 1.

Ngay sau đó, `lec12-s04-04` giới thiệu hai định nghĩa khác nhau.

Một sinh viên lần đầu học hoàn toàn có thể hỏi:

> Nếu số bit dùng để tra bảng cũng là số bit xác định thùng, tại sao em phải nhớ hai khái niệm?

Trang hiện tại chưa cung cấp ví dụ để trả lời câu hỏi này.

### Hình đề xuất cho `lec12-s04-04`

Dùng chính trạng thái sau khi chèn Einstein ở `lec12-s04-06`.

Bên trái vẽ bốn dòng địa chỉ. Bên phải vẽ ba thùng.

- `00` và `01` cùng trỏ đến thùng Mozart.
- `10` trỏ đến thùng Wu và Einstein.
- `11` trỏ đến thùng Srinivasan.

Đặt ngoặc ôm hai dòng `00`, `01`. Tô tím hai bit dùng để tra bảng. Tô xanh lục bit đầu bằng 0 xác định thùng Mozart.

Đặt lần lượt hai câu hỏi.

> Muốn chọn chính xác một trong bốn dòng của bảng, cần xem mấy bit?

> Muốn biết một bản ghi có thuộc thùng Mozart hay không, cần xem mấy bit?

Sau khi sinh viên trả lời, mới hiện hai định nghĩa.

- **Độ sâu toàn cục \(g=2\).** Bảng dùng hai bit để chọn một dòng.
- **Độ sâu cục bộ của thùng Mozart \(g_j=1\).** Chỉ cần bit đầu bằng 0 để nhận diện thùng này.

Hai thùng còn lại có độ sâu cục bộ bằng 2.

Bổ sung ngay dưới hình:

\[
\text{Số mục của bảng địa chỉ}=2^g.
\]

Câu chốt nên là:

> Bảng có bốn địa chỉ nhưng chỉ có ba thùng dữ liệu. Hai địa chỉ có thể cùng dẫn đến một thùng.

Trang `lec12-s04-04` hiện còn rất nhiều khoảng trống, đủ để thực hiện thay đổi này mà không cần tăng số trang.

---

## Ưu tiên 2. Cho sinh viên tự phát hiện công thức đếm địa chỉ

**Trang `lec12-s04-04b`, `lec12-s04-05`, `lec12-s04-08`.**

Công thức

\[
2^{g-g_j}
\]

là cầu nối quan trọng nhất giữa lý thuyết và thuật toán. Hiểu được công thức này, sinh viên có thể tự suy ra khi nào cần nhân đôi bảng.

Hiện tại, phần giải thích trực quan nhất của công thức là chú thích “2 bit tự do” ở `lec12-s04-08`. Chú thích đó xuất hiện khá muộn.

### Hình đề xuất thứ nhất – Đếm trước khi tính

Dùng trạng thái sau Gold, trước Katz ở `lec12-s04-07`.

Làm nổi lần lượt ba nhóm địa chỉ.

- Nhóm `0**` gồm `000`, `001`, `010`, `011`, cùng dẫn đến Mozart.
- Nhóm `11*` gồm `110`, `111`, cùng dẫn đến Srinivasan và El Said.
- Nhóm `100` chỉ có một địa chỉ, dẫn đến Einstein và Gold.

Ghi chú mỗi dấu `*` có thể nhận giá trị 0 hoặc 1.

Để sinh viên tự đếm được 4, 2 và 1 trước khi hiện công thức.

Với thùng Mozart:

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

Sau đó mới tổng quát hóa thành

\[
\underbrace{2^{g-g_j}}_{\text{số địa chỉ cùng trỏ đến thùng }j}.
\]

Cách trình bày này giúp sinh viên hiểu nguồn gốc của cả phép trừ lẫn phép lũy thừa.

### Hình đề xuất thứ hai – Theo dõi riêng thùng Mozart

Giữ nguyên vị trí và nội dung thùng Mozart qua ba khung.

1. Sau Mozart, địa chỉ `0` dẫn đến thùng này.
2. Sau Einstein, hai địa chỉ `00`, `01` cùng dẫn đến thùng này.
3. Sau Gold, bốn địa chỉ `000`, `001`, `010`, `011` cùng dẫn đến thùng này.

Đặt dãy công thức đã có bên dưới ba hình tương ứng.

\[
2^{1-1}=1
\longrightarrow2^{2-1}=2
\longrightarrow2^{3-1}=4.
\]

Đặt câu hỏi:

> Bản ghi Mozart có được sao chép thêm lần nào không? Vì sao số mũi tên dẫn đến nó vẫn tăng?

Sinh viên sẽ nhận ra rằng việc nhân đôi bảng địa chỉ sao chép con trỏ và có thể giữ nguyên dữ liệu trong những thùng không bị tách.

### Nối trực tiếp với quyết định trong thuật toán

Ở cuối `lec12-s04-04b`, sau hai trường hợp hiện có, nên viết luôn ý nghĩa thao tác.

- **Một địa chỉ.** Nếu cần tách thùng, phải nhân đôi bảng để tạo thêm địa chỉ.
- **Từ hai địa chỉ trở lên.** Có thể chia các địa chỉ hiện có thành hai nhóm.

Điều kiện chung là thùng đầy và các mã băm còn có thể phân biệt được.

Khi đó, sinh viên bước sang `lec12-s04-05` với khả năng tự giải thích một nhánh quan trọng của thuật toán.

---

## Ưu tiên 3. Minh họa hai trường hợp khó nhất của thuật toán chèn

**Trang `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Chú thích “mọi bit băm” đã giải quyết được vấn đề về câu chữ. Bước tiếp theo là biến điều kiện này thành điều sinh viên có thể kiểm tra trên dữ liệu cụ thể.

### Tình huống A. Hai bản ghi giống nhau ở phần mã đang hiển thị

Có thể khai thác ngay lần chèn Gold ở `lec12-s04-06`.

- Wu có mã bắt đầu bằng `1010`.
- Einstein có mã bắt đầu bằng `1001`.
- Gold có mã bắt đầu bằng `1001`.

Đặt câu hỏi:

> Gold giống Einstein ở cả bốn bit đang thấy. Tại sao vẫn tách được thùng?

Wu khác hai người còn lại ở bit thứ ba. Vì vậy, cả nhóm vẫn chia được thành hai nhóm.

Câu hỏi này giúp sinh viên hiểu vì sao lưu đồ phải kiểm tra **mọi bản ghi trong thùng và bản ghi mới**.

### Tình huống B. Tách một lần vẫn chưa đủ

Có thể dùng lại các nhân vật đã có, thay đổi thứ tự chèn trong một ví dụ phụ.

Giả sử chèn lần lượt Einstein, Gold, Mozart rồi Wu. Mỗi thùng chứa hai bản ghi.

**Khung 1. Trước khi chèn Wu**

- Thùng `0` chứa Mozart `0011`.
- Thùng `1` chứa Einstein `1001` và Gold `1001`.
- Wu `1010` đang chờ chèn.
- Bảng đang dùng một bit.

**Khung 2. Sau lần tách thứ nhất**

Nhân đôi bảng và xét bit thứ hai.

- Einstein, Gold và Wu đều bắt đầu bằng `10`.
- Einstein và Gold vẫn nằm trong thùng `10`.
- Thùng `11` vừa tạo còn trống.
- Wu vẫn chưa chèn được.

Dừng ở đây để hỏi:

> Đã tạo thêm một thùng trống. Vì sao Wu vẫn chưa vào được?

**Khung 3. Sau khi thử lại và tách lần thứ hai**

Nhân đôi bảng lần nữa và xét bit thứ ba.

- Einstein và Gold vào thùng `100`.
- Wu vào thùng `101`.

Lúc này mới chèn thành công.

Tôi đã mô phỏng lại thứ tự chèn này. Nó tạo đúng hai lần nhân đôi và hai lần tách liên tiếp khi xử lý Wu.

Hình nên giữ Mozart cố định, khoanh bit thứ hai ở khung giữa và bit thứ ba ở khung cuối. Để Wu ở ngoài thùng cho đến khi thực sự chèn được.

Đây là cách trực quan nhất để giải thích mũi tên “thử lại” trong lưu đồ.

### Tình huống C. Không thể phân biệt bằng bất kỳ bit nào

Dùng ba giảng viên cùng thuộc một khoa, chẳng hạn Music.

- Thùng chính đã chứa hai giảng viên của khoa Music.
- Giảng viên thứ ba cũng thuộc khoa Music.
- Cả ba có cùng toàn bộ mã băm vì băm cùng một giá trị khóa.

Vẽ một khối tràn nối với thùng chính và đặt bản ghi thứ ba vào đó.

Câu kết:

> Xem thêm bit cũng không thể chia ba bản ghi này thành hai nhóm khác nhau. Ta phải dùng thùng tràn.

Ví dụ này đồng thời giúp sinh viên hiểu vì sao băm mở rộng vẫn có thể gặp tràn.

### Một câu hỏi kiểm tra mới rất phù hợp với ví dụ hiện tại

**Trang `lec12-s04-06`, `lec12-s04-07`.**

Sau Gold, thùng `100` chứa Einstein và Gold, cả hai đều được hiển thị là `1001`.

Đặt thêm một bản ghi X cũng có bốn bit đầu `1001` và hỏi:

> Chỉ với bốn bit đang nhìn thấy, em đã đủ thông tin để quyết định tách thùng hay nối tràn chưa?

Đáp án là chưa đủ.

Sau đó cho hai bộ dữ liệu giả định, ghi rõ đây là các mã băm đầy đủ dài năm bit.

- Trường hợp thứ nhất, ba mã là `10010`, `10010`, `10011`. Có thể phân biệt bằng bit thứ năm, dù xét bit thứ tư vẫn chưa chia được nhóm.
- Trường hợp thứ hai, cả ba mã đều là `10010`. Phải nối tràn.

Một câu hỏi như vậy kiểm tra được đồng thời ba kiến thức.

1. Phân biệt tiền tố và toàn bộ mã băm.
2. Hiểu vì sao có thể phải tách nhiều lần.
3. Hiểu điều kiện dừng để nối tràn.

Đây là cách tận dụng trực tiếp chú thích mới bổ sung ở `lec12-s04-05`.

---

## Ưu tiên 4. Hoàn thiện mô hình chi phí và động lực chuyển sang băm mở rộng

**Trang `lec12-s04-00`, `lec12-s04-01`, `lec12-s04-03`.**

### Hoàn thiện phép so sánh mở đầu

Câu mở đầu đã có lợi thế là đưa ra một kết quả định lượng dễ nhớ. Tuy nhiên, sinh viên chưa thấy năm lần đọc của B+-Tree đến từ đâu.

Nên mở bằng một câu hỏi lớn:

> **Biết chính xác khóa cần tìm, liệu ta có thể tính ra khối chứa bản ghi để chỉ đọc một khối đĩa?**

Bên dưới vẽ hai đường tìm kiếm cho cùng một truy vấn.

- Đường B+-Tree gồm bốn khối chỉ mục và một khối dữ liệu theo mô hình đang xét, đánh số thứ tự đọc từ 1 đến 5.
- Đường băm gồm khóa, phép tính mã băm, xác định địa chỉ và một khối dữ liệu trên đĩa.

Ghi rõ giả thiết của phép so sánh. Các khối trên đường đi của B+-Tree cần được đọc từ đĩa, việc xác định địa chỉ băm không phát sinh thêm lần đọc đĩa và thùng dữ liệu không tràn.

Cũng nên thay cụm “bảng lớn thì tách thùng” bằng:

> Khi cần chèn vào một thùng đầy, ta có thể tách riêng thùng đó nếu mã băm còn phân biệt được các bản ghi.

### Giữ công thức hiện tại, bổ sung truy vấn 15151

**Trang `lec12-s04-01`.**

Nhãn “Đọc hết chuỗi” đã đúng. Để sinh viên hiểu sâu hơn, cho thực hiện ba truy vấn trên cùng hình tám thùng.

1. **Tìm 22222.** Làm sáng thùng 2, ghi “1 khối · 4,1 ms”.
2. **Tìm 15151.** Làm sáng riêng khối chính của thùng 5, giữ khối tràn màu nhạt, ghi “1 khối · 4,1 ms”.
3. **Tìm 98345.** Làm sáng khối chính rồi đến khối tràn, ghi “2 khối · 8,2 ms”.

Đặt câu hỏi:

> Hai khóa cùng băm vào thùng 5. Vì sao một khóa cần đọc một khối, khóa kia cần đọc hai khối?

Ghi ngay cạnh phép tính các tham số của mô hình.

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.

Nếu muốn tổng quát hóa, bổ sung

\[
T(v)=k(v)(t_S+t_T),
\]

trong đó \(k(v)\) là số khối thực sự đọc. Khi phải đọc hết chuỗi thì \(k(v)=1+c\).

Có thể giữ nguyên công thức hiện tại nếu muốn hạn chế thêm ký hiệu. Ba truy vấn minh họa quan trọng hơn việc bổ sung công thức.

### Làm rõ phép tính `takes`

**Trang `lec12-s04-01`.**

Đây vẫn là nơi có mật độ kiến thức cao nhất trong toàn mạch.

Trong cùng một trang, sinh viên phải chuyển từ tám thùng, mỗi thùng chứa hai bản ghi, sang một bảng khác có 480 thùng, mỗi thùng chứa 25 bản ghi.

Nên chuyển `takes` sang một trạng thái hình riêng, ghi rõ các giả thiết.

- Ban đầu có 10.000 bản ghi.
- Mỗi khối chứa 25 bản ghi.
- Cấp thêm 20% số thùng so với mức tối thiểu ban đầu.
- Số thùng chính được giữ cố định ở 480.
- Dữ liệu tăng lên 100.000 bản ghi.

Vẽ chuỗi gồm một khối chính và tám khối tràn, khối cuối chưa đầy.

\[
\frac{100\,000}{480}\approx208{,}3
\quad\text{bản ghi/thùng}.
\]

\[
\left\lceil\frac{208{,}3}{25}\right\rceil=9
\quad\text{khối}.
\]

Câu kết nên ghi rõ:

> Chín khối là dung lượng cần để chứa lượng dữ liệu bằng tải trung bình của một thùng. Số khối thực sự đọc phụ thuộc vào bản ghi cần tìm.

Về mặt toán học, làm tròn lên sau khi lấy tải trung bình chưa cho biết chính xác trung bình độ dài các chuỗi khi tải phân bố ngẫu nhiên. Càng chưa thể kết luận một lần tìm thành công trung bình cần đọc chín khối.

### Khai thác thùng 4 còn trống

**Trang `lec12-s04-01`, `lec12-s04-03`.**

Hình băm tĩnh có một chi tiết sư phạm rất tốt nhưng chưa được khai thác.

> Thùng 4 còn trống. Tại sao không đưa 98345 vào đó?

Sinh viên có thể trả lời bằng phép tính vừa học. Khi tra 98345, hàm băm dẫn đến thùng 5. Nếu tùy tiện đặt bản ghi ở thùng 4, lần tìm sau sẽ không biết phải đến đó.

Tiếp tục hỏi:

> Có thể tạo thêm chỗ cho riêng nhóm khóa quá đông mà vẫn tính được nơi cần tìm không?

Đây là câu chuyển tự nhiên sang bảng địa chỉ có thể thay đổi và phép tách thùng.

---

# 5. Góp ý cụ thể về trình bày và mạch dẫn dắt

## `lec12-s04-03` — Ba lần chèn đầu

Hình đã có đủ tên giảng viên, tên khoa và mã băm để làm nền cho ví dụ xuyên suốt.

Nên thêm một dòng ngắn:

> Khóa tìm kiếm là tên khoa. Mỗi bản ghi được ghi bằng tên giảng viên. Bốn bit đầu của mã băm theo khoa được cho sẵn.

Để tiêu đề “ba lần chèn đầu” phù hợp với hình, nên thể hiện thêm ba trạng thái ban đầu.

1. Srinivasan vào thùng rỗng, còn một ô.
2. Wu vào ô còn lại, thùng đầy.
3. Mozart xuất hiện ở ngoài thùng.

Dừng ở đây để hỏi:

> Có thể dùng một bit để chia ba bản ghi này thành hai nhóm không?

Sau đó mới khoanh bit đầu tiên và hiện hai thùng con.

Nên giải thích trạng thái \(g=0\) bằng nhãn “Chỉ có một thùng, chưa cần xem bit nào”.

Câu “Thùng đầy thì dùng thêm một bit để chia đôi” nên được điều chỉnh nhẹ để phù hợp với lưu đồ phía sau.

> Khi cần chèn vào thùng đầy, ta thử dùng thêm một bit để tách thùng nếu các mã băm còn phân biệt được.

## `lec12-s04-04b` — Bất biến của bảng địa chỉ thùng

Ba bất biến nên được diễn đạt thành ba việc sinh viên có thể tự kiểm tra trên hình.

- **I1.** So độ dài tiền tố của thùng với độ dài địa chỉ.
- **I2.** Đếm các mũi tên dẫn đến thùng và kiểm tra chúng tương ứng với một nhóm địa chỉ liên tiếp.
- **I3.** Đối chiếu phần đầu mã băm của từng bản ghi với tiền tố của thùng.

Có thể đổi tiêu đề thành:

> **Một bảng địa chỉ đúng phải thỏa mãn những điều gì?**

Sau khi sinh viên kiểm tra được trên ví dụ mới đặt tên ba điều này là bất biến.

Nên bỏ việc đánh số hai lần như “1. (I1)”, “2. (I2)”, “3. (I3)”. Chỉ cần giữ các nhãn I1, I2 và I3.

Câu “Giữ \(g\): \(g_j\) tăng 1, số mục giảm nửa” cũng nên viết rõ đối tượng nhận địa chỉ.

> Khi giữ nguyên độ sâu toàn cục và tách một thùng, mỗi thùng con nhận một nửa số địa chỉ của thùng cũ.

## `lec12-s04-05` — Thuật toán chèn

Lưu đồ đã có đủ các nhánh chính nhưng đang chiếm khoảng một nửa chiều ngang. Chữ ở các nút quyết định khá nhỏ so với phần đầu vào, đầu ra và các công thức bên trái.

Nên dành phần lớn diện tích cho lưu đồ với ba câu hỏi.

1. Thùng còn chỗ không?
2. Mọi bản ghi trong thùng và bản ghi mới có cùng toàn bộ mã băm không?
3. Chỉ có một địa chỉ dẫn đến thùng này không?

Đặt điều kiện \(g_j=g\) cạnh câu hỏi thứ ba.

Hai phép cập nhật nên đặt sát các thao tác tương ứng.

- Khi nhân đôi bảng, tăng \(g\), sao chép con trỏ, giữ nguyên các thùng dữ liệu và độ sâu cục bộ.
- Khi tách, tăng độ sâu cục bộ của cả hai thùng con, chia địa chỉ và bản ghi theo cùng một bit.
- Sau khi tách, quay lại tra bảng với bản ghi đang chờ chèn.

Cần đồng bộ phần chữ bên trái với lưu đồ. Hiện câu “Thùng đầy và \(g_j=g\): nhân đôi bảng” đứng riêng có thể khiến người đọc bỏ qua điều kiện trùng toàn bộ mã băm.

Nên ghi rõ bước nhân đôi chỉ được xét sau khi loại trừ trường hợp phải nối tràn.

Nếu trình bày thuật toán đầy đủ, bổ sung quy tắc phân phối lại cả các bản ghi trong chuỗi tràn khi thùng đó được tách về sau.

Câu quan trọng nhất nên được đặt nổi bật dưới lưu đồ:

> **Nhân đôi bảng tạo thêm địa chỉ. Tách thùng tạo thêm nơi chứa bản ghi.**

## `lec12-s04-06` — Einstein, El Said, Gold

Ba hình Einstein vẫn là mẫu trình bày tốt nhất của toàn mạch. Sinh viên có thể nhìn thấy sự thay đổi của con trỏ trước khi bản ghi di chuyển, đồng thời kiểm tra công thức ngay bên dưới.

Tuy nhiên, phần Gold đang được nén vào một hàng của bảng, dù đây là lần đầu sinh viên phải theo dõi bảng địa chỉ tăng từ bốn lên tám dòng.

### Hình đề xuất cho Gold

- Bắt đầu với bốn địa chỉ và ba thùng sau El Said.
- Nhân đôi thành tám địa chỉ, giữ nguyên ba thùng dữ liệu.
- Làm sáng riêng `100` và `101`, cùng trỏ đến thùng Wu và Einstein.
- Khoanh bit thứ ba của Wu, Einstein và Gold.
- Đưa Wu sang `101`, đưa Einstein và Gold vào `100`.

Giữ thùng Mozart và thùng Srinivasan, El Said ở vị trí ổn định.

Ghi số lượng ngay dưới từng trạng thái.

- Trước nhân đôi có **4 địa chỉ, 3 thùng**.
- Sau nhân đôi có **8 địa chỉ, 3 thùng**.
- Sau tách có **8 địa chỉ, 4 thùng**.

Ba cặp số này giải thích trực tiếp sự khác nhau giữa tăng bảng địa chỉ và tăng số thùng dữ liệu.

Ngoài ra, nên đổi tiêu đề cột “Đầy” thành “Đầy trước khi chèn?” và cột \(g_j,g\) thành “Độ sâu trước khi chèn” để xác định thời điểm quan sát.

## `lec12-s04-07` — Câu hỏi Katz

Đây là câu hỏi kiểm tra tốt nhất trong mạch. Cả bốn phương án đều tương ứng với một nhánh của thuật toán.

Nên giữ câu hỏi chính và bổ sung các câu hỏi dẫn đường.

1. Katz đi tới dòng địa chỉ nào?
2. Thùng đích còn chỗ không?
3. Có thể phân biệt các bản ghi bằng bit tiếp theo không?
4. Có bao nhiêu địa chỉ đang dẫn đến thùng này?

Sau khi sinh viên trả lời, mới yêu cầu chọn một trong bốn phương án.

Nên thêm một câu hỏi phụ:

> Thùng Wu còn một ô trống. Vì sao không đưa Katz vào đó?

Sinh viên phải giải thích rằng mã của Katz bắt đầu bằng `111`, trong khi thùng Wu được nhận diện bằng `101`. Nếu đưa Katz vào thùng Wu thì lần tra sau sẽ tìm sai nơi.

Câu hỏi này kiểm tra trực tiếp bất biến I3 và nối lại tình huống thùng 4 còn trống trong ví dụ băm tĩnh ở `lec12-s04-01`.

## `lec12-s04-08` — Lời giải Katz

Lời giải có hai điểm tốt.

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

Ba con số này giúp sinh viên phân biệt những đại lượng dễ nhầm lẫn nhất trong băm mở rộng.

### Sửa đường tra theo khoa

Ở đầu mũi tên nên ghi `Music → 0011…`. Tên Mozart xuất hiện trong bản ghi kết quả.

Đường tra đầy đủ gồm các bước:

> Music → tính mã băm → lấy `001` → tra bảng trong bộ nhớ → đọc thùng trên đĩa → kiểm tra tên khoa.

Cần nhấn mạnh rằng một thùng có thể chứa các khóa khác nhau cùng tiền tố. Sau khi đọc thùng vẫn phải đối chiếu khóa thực tế.

Chi tiết này giúp sinh viên phân biệt tìm đúng thùng ứng viên với tìm đúng bản ghi cần trả về.

## `lec12-s04-09` — Ý tưởng chứng minh

Các đẳng thức hiện tại đúng và liên quan trực tiếp đến thuật toán. Phần còn thiếu là giải thích bằng hình vì sao hai phép biến đổi bảo toàn cả ba bất biến.

### Hình thứ nhất – Nhân đôi bảng

Vẽ hai trạng thái trước và sau.

- Trước, dòng `0` trỏ đến A, dòng `1` trỏ đến B.
- Sau, `00` và `01` trỏ đến A, `10` và `11` trỏ đến B.

Giữ hai thùng ở nguyên vị trí và đặt công thức cạnh hình.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Giải thích rằng mỗi địa chỉ cũ sinh ra hai địa chỉ liên tiếp bằng cách nối thêm bit 0 và bit 1. Các bản ghi chưa di chuyển nên tiền tố của chúng vẫn phù hợp với thùng cũ.

### Hình thứ hai – Tách thùng

Dùng lại ví dụ Katz.

- Trước, `110` và `111` cùng trỏ đến thùng chứa Srinivasan và El Said.
- Sau tách, `110` trỏ đến thùng El Said, `111` trỏ đến thùng Srinivasan.
- Sau khi thử lại, Katz vào thùng `111`.

Đặt công thức cạnh hình.

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Các địa chỉ và bản ghi được chia theo cùng một bit. Trong thứ tự địa chỉ nhị phân, nhóm có bit tiếp theo bằng 0 và nhóm có bit tiếp theo bằng 1 tạo thành hai đoạn liên tiếp.

Cách giải thích này kiểm tra được cả số lượng địa chỉ, tính liên tiếp và sự phù hợp của tiền tố.

### Hoàn thiện lập luận

Nên bổ sung ba chi tiết ngắn.

- Khi khởi tạo, bảng có một mục trỏ đến một thùng rỗng, cả hai độ sâu đều bằng 0.
- Trước khi tách, luôn có \(g_j<g\), vì nếu ban đầu hai độ sâu bằng nhau thì bảng đã được nhân đôi.
- Bất biến về tiền tố áp dụng cho cả các bản ghi trong chuỗi tràn của thùng.

Cuối cùng, nên diễn đạt rõ bước suy luận từ bất biến đến tính đúng đắn của tra cứu.

> Mỗi bản ghi có tiền tố khớp với thùng chứa nó. Mọi địa chỉ mang tiền tố ấy đều trỏ đến thùng đó. Vì vậy, dùng mã băm của bản ghi để tra bảng sẽ dẫn trở lại đúng thùng hoặc chuỗi tràn cần kiểm tra.

Đây là kết luận mà sinh viên cần nhớ sau khi quên các phép biến đổi đại số.

---

# 6. Đề xuất tổ chức lại toàn mạch

Có thể giữ gần như toàn bộ nội dung hiện tại. Thay đổi quan trọng nhất là đưa hình minh họa đến đúng lúc sinh viên bắt đầu cần nó.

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
- Dùng ví dụ đổi thứ tự chèn để kiểm tra vòng lặp thử lại.
- Dùng ba giảng viên cùng khoa để kiểm tra nhánh nối tràn.

Đến đây sinh viên đã gặp đủ tình huống chính để tự chạy thuật toán với dữ liệu mới.

## Chặng 5. Vì sao sau mọi lần chèn vẫn tìm đúng?

**`lec12-s04-09`**

- Kiểm tra trạng thái khởi tạo.
- Kiểm tra tác động của nhân đôi và tách lên từng bất biến.
- Thực hiện lại một truy vấn trên bảng vừa xây dựng.

### Hình kết thúc mạch đề xuất

Dùng bảng sau Katz và thực hiện một truy vấn tìm giảng viên thuộc khoa Music.

1. Mã băm bắt đầu bằng `0011`.
2. Lấy ba bit đầu `001`.
3. Chọn dòng `001` trong bảng địa chỉ ở bộ nhớ.
4. Đi theo con trỏ đến thùng Mozart trên đĩa.
5. Đọc khối và kiểm tra tên khoa.

Gắn nhãn **“1 lần đọc khối dữ liệu”**, với giả thiết bảng địa chỉ nằm trong bộ nhớ và thùng không tràn.

Đây là cách khép lại câu hỏi ở trang mở đầu. Sinh viên nhìn thấy lợi ích thực tế của cả phần độ sâu, con trỏ, phép tách và chứng minh bất biến.

---

# 7. Quy ước trực quan nên dùng xuyên suốt

## 7.1. Thống nhất màu sắc và ký hiệu

**`lec12-s04-03` đến `lec12-s04-09`.**

Hệ màu hiện tại đã có cơ sở tốt nhưng chưa được áp dụng đều, đặc biệt ở hình Einstein và trang chứng minh.

Nên phân công rõ chức năng cho từng dấu hiệu thị giác.

- **Tím** cho độ sâu toàn cục và số bit tra bảng.
- **Xanh lục** cho độ sâu cục bộ và tiền tố cố định của thùng.
- **Cam** cho bit mới đang dùng để tách.
- **Viền đậm** cho thùng hoặc con trỏ đang thay đổi.
- **Nét đứt** cho bản ghi đang chờ chèn.
- **Hai nền nhạt khác nhau** cho bộ nhớ và đĩa.

Ở `lec12-s04-06`, nên dùng cùng màu độ sâu trong hình và trong công thức bên dưới để người học đối chiếu từng số mũ.

## 7.2. Tăng kích thước những thông tin bắt buộc phải đọc

**`lec12-s04-01`, `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Trên ảnh 1600 × 900, nhiều chữ và bit trong hình chỉ cao khoảng 15–17 pixel, trong khi chữ nội dung chính lớn gần gấp đôi.

Đây lại là những chi tiết sinh viên bắt buộc phải đọc được để theo dõi thuật toán. Chú thích mới “mọi bit băm” ở `lec12-s04-05` cũng gặp vấn đề này.

Nên dành khoảng hai phần ba diện tích nội dung cho hình ở các trang mô phỏng. Có thể giảm phần chữ khi hình đã tự giải thích được thao tác.

Ở `lec12-s04-06`, nên phóng lớn lần lượt từng trạng thái rồi mới thu lại thành ba hình để so sánh tổng hợp.

## 7.3. Giữ ổn định vị trí của đối tượng qua từng bước

**`lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`.**

Sinh viên phải theo dõi đồng thời địa chỉ, con trỏ, bản ghi và độ sâu. Nếu toàn bộ hình thay đổi vị trí giữa hai trạng thái, người học phải tìm lại các đối tượng trước khi quan sát thuật toán.

Nên giữ cố định vị trí những thùng không bị ảnh hưởng và chỉ làm nổi những thay đổi.

- Khi nhân đôi, các dòng địa chỉ thay đổi.
- Khi tách, thùng đích và một số con trỏ thay đổi.
- Khi thử lại, bản ghi đang chờ di chuyển vào thùng.

Đây cũng là cách trực quan nhất để truyền đạt ý tưởng băm mở rộng chỉ tổ chức lại phần dữ liệu cần thiết.

---

# 8. Kết luận và chấm điểm

Bản sau chỉnh sửa đã xử lý đúng hai vấn đề về độ chính xác được nêu ở vòng trước. Phạm vi của công thức chi phí đã rõ hơn và điều kiện trùng toàn bộ mã băm đã được phát biểu đủ để phân biệt với trùng tiền tố.

Sau những chỉnh sửa này, trọng tâm cải thiện nên chuyển sang **khả năng tự giải thích của sinh viên**. Người học đã có thể làm theo chuỗi ví dụ, nhưng vẫn gặp khó khăn khi phải tự phát hiện quy luật hoặc xử lý một trường hợp chưa xuất hiện trên hình.

Nếu chỉ thực hiện ba thay đổi trong vòng tiếp theo, tôi đề xuất ưu tiên theo thứ tự sau.

1. **Đưa hình sau Einstein lên trước hai định nghĩa và cho sinh viên đếm địa chỉ trước khi học công thức** ở `lec12-s04-04`, `lec12-s04-04b`. Đây là thay đổi có lợi nhất cho cả trực giác, mạch dẫn dắt và liên kết ví dụ–toán.
2. **Bổ sung ví dụ phải tách nhiều lần và ví dụ trùng toàn bộ mã băm** ở `lec12-s04-05`, `lec12-s04-06`. Tận dụng chính Einstein, Gold và Wu để minh họa.
3. **Hoàn thiện câu chuyện về số lần đọc đĩa** ở `lec12-s04-00`, `lec12-s04-01`, `lec12-s04-08`, `lec12-s04-09`. Bắt đầu bằng đường tìm kiếm, giải thích nguyên nhân phát sinh tràn và kết thúc bằng một truy vấn trên bảng đã xây dựng.

So với vòng trước, hai chỉnh sửa mới đã cải thiện độ chính xác và giảm nguy cơ hiểu sai. Tuy nhiên, các khoảng trống lớn trong mục **Kể lại như sinh viên** vẫn còn, đặc biệt ở mô hình chi phí, sự cần thiết của hai độ sâu và khả năng tự chạy thuật toán trong trường hợp khó.

Tôi giữ mức điểm của vòng trước khi chấm theo bước 0,5. Ba tiêu chí có điều kiện từ 9 trở lên vẫn chưa đạt điều kiện đó.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 9 |

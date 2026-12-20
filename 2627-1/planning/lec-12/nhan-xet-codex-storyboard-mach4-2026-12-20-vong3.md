# Nhận xét của Codex: storyboard mạch 4 "— Chỉ mục băm", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach4-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard sau chỉnh sửa — Bài 12, mạch 4 “Chỉ mục băm”

## 1. Kể lại như sinh viên

*Trong mục này, em chỉ đọc phần “Mặt trang” và mô tả hình dự kiến. Em chưa sử dụng ghi chú bài giảng, phần giải thích quyết định thiết kế hay nhận xét của vòng trước.*

### 1.1. Ý đồ của phần này

Em muốn tìm bản ghi theo khóa mà chỉ cần đọc một khối dữ liệu, thay vì năm khối như ví dụ B+-Tree. Băm tĩnh giúp em tính được nơi cần tìm, nhưng khi dữ liệu tăng, các thùng tràn khiến em phải đọc thêm nhiều khối. Phần này giới thiệu cách chia thùng bằng các bit của mã băm, rồi giải thích vì sao sau nhiều lần chia em vẫn tìm đúng thùng và khi nào chỉ cần đọc một khối.

Con số năm khối của B+-Tree được tính cho bảng nào, trong điều kiện bộ đệm nào, **không rút ra được từ trang chiếu** (`lec12-s04-00`).

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng.** Tính số hiệu thùng từ giá trị khóa để biết ngay nơi cần tìm bản ghi.

Khi tra cứu, em làm như sau.

1. Lấy mã giảng viên cần tìm.
2. Cộng các chữ số của mã rồi lấy phần dư khi chia cho tám.
3. Đi đến thùng có số hiệu bằng phần dư.
4. Tìm bản ghi trong thùng đó và đi tiếp theo đường nối đến thùng tràn nếu cần.

Chẳng hạn, với `22222`, tổng các chữ số là 10, chia tám dư hai. Em đến thùng 2 và đọc một khối.

Với `98345`, tổng các chữ số là 29, chia tám dư năm. Thùng 5 đã chứa `15151` và `33456`. Em phải đọc thêm thùng tràn chứa `58583` và `98345`, tổng cộng hai khối.

Khi chèn, em hiểu rằng bản ghi phải vào thùng do hàm băm chọn. Thùng 4 còn trống nhưng `98345` vẫn phải đi theo thùng 5.

Cách chèn khi đã có thùng tràn, khi nào dùng ô trống trong thùng tràn hiện có và khi nào nối thêm thùng mới **không rút ra được từ trang chiếu** (`lec12-s04-01`).

**Vì sao có ích?** Em có thể tính trực tiếp nơi cần tìm. So với việc đi qua nhiều mức của B+-Tree, đường tìm có thể ngắn hơn. Tuy nhiên, số thùng chính cố định khiến đường tìm dài dần khi nhiều bản ghi cùng rơi vào một thùng.

#### B. Tra cứu bằng băm mở rộng — `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-08`

**Ý tưởng.** Dùng một số bit đầu của mã băm để chọn địa chỉ, rồi theo con trỏ đến thùng dữ liệu.

Em thực hiện lần lượt như sau.

1. Lấy mã băm của khoa cần tìm.
2. Xem bảng địa chỉ đang dùng bao nhiêu bit.
3. Lấy từng ấy bit từ bên trái của mã băm.
4. Tìm mục có nhãn tương ứng trong bảng địa chỉ.
5. Theo mũi tên đến thùng và tìm bản ghi trong đó.

Ví dụ, sau khi chèn Katz, mã của Mozart bắt đầu bằng `0011`. Bảng dùng ba bit nên em tra mục `001`. Mũi tên đưa em đến thùng Mozart.

Em thấy bốn địa chỉ `000`, `001`, `010`, `011` cùng có thể dẫn đến thùng Mozart. Như vậy, bảng địa chỉ có thể lớn lên mà thùng Mozart vẫn giữ nguyên.

**Điểm khác với băm tĩnh.** Có thêm một bảng địa chỉ nằm giữa mã băm và thùng dữ liệu. Nhờ đó, em có thể thay đổi cách chia một nhóm bản ghi mà vẫn giữ những thùng khác.

Ở hình cuối, bảng địa chỉ nằm trong bộ nhớ, thùng nằm trên đĩa. Em hiểu vì sao tra thêm bảng địa chỉ mà vẫn chỉ tốn một lần đọc đĩa khi thùng không tràn.

Tuy nhiên, các chuỗi bốn bit dưới tên giảng viên có phải toàn bộ mã băm hay chỉ là phần đầu của mã dài hơn, **không rút ra được từ trang chiếu** nếu hình chỉ hiện các chuỗi bit và nhãn “băm theo khoa” (`lec12-s04-03`).

#### C. Chèn bằng băm mở rộng — `lec12-s04-03`, `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng.** Khi thùng đầy, dùng thêm một bit để chia nhóm bản ghi và chỉ tạo thêm địa chỉ khi những địa chỉ hiện có chưa đủ.

Từ sơ đồ và ví dụ, em kể lại được các bước sau.

1. Tìm thùng mà bản ghi mới phải đi vào.
2. Nếu thùng còn chỗ, chèn bản ghi và kết thúc.
3. Nếu thùng đầy và mọi bản ghi trùng mã, dùng thùng tràn.
4. Nếu cần chia thùng mà chỉ có một địa chỉ dẫn đến nó, nhân đôi bảng bằng cách chép con trỏ.
5. Nếu đã có nhiều địa chỉ, có thể chia thùng ngay.
6. Dùng bit tiếp theo của thùng để chia các bản ghi thành hai nhóm.
7. Thử chèn lại bản ghi đang chờ.

**Em theo được cả chuỗi chèn trên ví dụ.**

- **Srinivasan, Wu, Mozart — `lec12-s04-03`.** Ban đầu chỉ có một thùng, chưa cần dùng bit nào. Srinivasan và Wu làm đầy thùng. Mozart đến, em dùng bit đầu tiên. Mozart có bit đầu bằng `0`, hai người kia có bit đầu bằng `1`, nên họ được chia vào hai thùng.
- **Einstein — `lec12-s04-06`.** Mục `1` dẫn đến thùng đầy. Sau khi nhân đôi, `10` và `11` vẫn cùng trỏ đến thùng chứa Srinivasan và Wu. Hai mục `00`, `01` cùng trỏ đến Mozart. Lúc này chưa có thêm chỗ chứa bản ghi. Sau khi chia, Wu và Einstein ở `10`, Srinivasan ở `11`.
- **El Said — `lec12-s04-06`.** Mục `11` dẫn đến thùng còn chỗ. Em chèn thẳng dù hai độ sâu bằng nhau.
- **Gold — `lec12-s04-06`.** Mục `10` dẫn đến thùng đầy. Em nhân đôi bảng rồi nhìn bit thứ ba. Einstein và Gold có bit này bằng `0`, Wu có bit này bằng `1`. Hai nhóm lần lượt vào `100` và `101`.
- **Katz — `lec12-s04-07`, `lec12-s04-08`.** Em lấy ba bit đầu của `1111`, tra mục `111` và gặp thùng đầy chứa Srinivasan và El Said. Hai mục `110`, `111` đã có sẵn nên em chỉ cần tách thùng. El Said vào `110`, Srinivasan và Katz vào `111`.

**Vì sao giải quyết được vấn đề?** Khi một nhóm quá đông, việc tách tạo thêm nơi chứa dữ liệu. Em có thể giữ đường tìm ngắn mà chỉ chia nhóm đang gặp vấn đề.

**Điểm khác với băm tĩnh.** Băm tĩnh giữ nguyên cách phân chia và nối thêm thùng tràn. Băm mở rộng có thể thay đổi cách phân chia các bản ghi, đồng thời tăng số mục của bảng địa chỉ khi cần.

Em còn những chỗ chưa đủ thông tin để tự chạy thuật toán với dữ liệu mới.

- Khi kiểm tra “mọi bản ghi trùng mã”, có tính cả bản ghi đang chờ hay chỉ xét những bản ghi đã ở trong thùng? Cần so sánh bao nhiêu bit? **Không rút ra được từ trang chiếu** (`lec12-s04-05`).
- Sau khi tách, quy tắc tổng quát để phân lại các con trỏ và cập nhật độ sâu của hai thùng **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-06`).
- Mũi tên “thử lại” đưa em về câu hỏi “còn chỗ?”. Em chưa biết phải xác định lại thùng nào trước khi trả lời câu hỏi đó. Lý do có thể phải tách nhiều lần cho cùng một bản ghi cũng **không rút ra được từ trang chiếu** (`lec12-s04-05`).

#### D. Chứng minh bằng bất biến — `lec12-s04-04b`, `lec12-s04-09`

**Ý tưởng.** Nếu cấu trúc ban đầu đúng và mỗi thao tác đều giữ những điều kiện cần thiết, em có thể tin rằng cấu trúc vẫn đúng sau nhiều lần chèn.

Em hiểu ba điều kiện phải giữ.

1. Một thùng không thể đòi hỏi nhiều bit hơn số bit bảng đang dùng.
2. Những địa chỉ dẫn đến cùng một thùng nằm liên tiếp, có chung phần đầu và có đúng số lượng quy định.
3. Mã băm của bản ghi trong thùng phải mang phần đầu đó.

Em cũng hiểu lập luận tìm đúng. Mã của Mozart mang phần đầu `0`. Các địa chỉ bắt đầu bằng `0` đều dẫn đến thùng Mozart. Vì vậy, lấy địa chỉ `001` sẽ tìm được Mozart.

Trang cuối cho em biết cần xét khởi tạo, chèn, nhân đôi và tách. Hình Einstein giúp em hiểu rằng nhân đôi vẫn giữ nguyên đích của con trỏ.

Tuy nhiên, vì sao bước tách giữ đủ cả ba điều kiện, và vì sao kết luận vẫn đúng khi có thùng tràn, **không rút ra được từ trang chiếu** (`lec12-s04-09`).

### 1.3. Các công thức chính

#### `lec12-s04-01` — Hàm băm và thời gian tra cứu

**Hàm băm tổng chữ số mod 8**

Em cộng các chữ số của mã, lấy phần dư khi chia cho tám rồi dùng kết quả làm số hiệu thùng. Số tám ứng với tám thùng chính trên hình.

**Thời gian tra cứu**

\[
(1+c)(t_S+t_T)
\]

- \(v\) là giá trị cần tìm.
- \(n_B\) là số thùng chính cố định.
- \(c\) là số thùng tràn nối sau thùng chính đang xét.
- Số \(1\) là thùng chính phải đọc.
- \(1+c\) là số khối khi đọc hết chuỗi.
- \(t_S+t_T\) là tổng thời gian cho một lần đọc khối.

Em nhân số khối với thời gian đọc mỗi khối để biết tổng thời gian.

Với `98345`, em đọc hai khối, mỗi khối mất 4,1 ms, tổng cộng 8,2 ms.

Ý nghĩa riêng của \(t_S\), \(t_T\), vì sao số 4 đi với đại lượng thứ nhất, số 0,1 đi với đại lượng thứ hai và giả thiết mỗi khối cần một lần định vị **không rút ra được từ trang chiếu** (`lec12-s04-01`).

**Số khối khi bảng `takes` lớn lên**

\[
\left\lceil\frac{100\,000/480}{25}\right\rceil=9
\]

Em lấy 100.000 bản ghi chia cho 480 thùng, được trung bình khoảng 208,3 bản ghi mỗi thùng. Sau đó chia cho 25 rồi làm tròn lên để biết cần bao nhiêu khối chứa lượng bản ghi đó.

Em hiểu chín khối là kết quả tính theo tải trung bình. Em chưa có cơ sở để khẳng định mọi thùng đều có chín khối.

Đơn vị của số 25, nguồn gốc của 480 thùng và cách liên hệ chín khối với số thùng tràn trong công thức phía trên **không rút ra được từ trang chiếu** (`lec12-s04-01`).

#### `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-04b` — Hai độ sâu

- \(h(v)\) là mã băm của giá trị khóa.
- \(g\) là số bit đầu được dùng để chọn một mục trong bảng địa chỉ.
- \(j\) chỉ thùng đang xét.
- \(g_j\) là số bit đầu xác định thùng ấy.
- \(g_j\le g\) có nghĩa là thùng chỉ có thể dùng những bit mà bảng đã có.

Em thấy sau lần chèn Mozart, bảng dùng một bit và có hai mục. Sau khi nhân đôi để chèn Einstein, bảng dùng hai bit và có bốn mục. Đến khi chèn Katz, bảng dùng ba bit và có tám mục.

Em có thể suy ra bảng có \(2^g\) mục vì mỗi bit có hai khả năng. Công thức tổng quát này chưa được viết trực tiếp trên mặt trang.

Em cũng hiểu rằng thùng Mozart có thể giữ độ sâu một dù bảng đã dùng ba bit. Chỉ cần bit đầu bằng `0` đã đủ để xác định thùng ấy.

#### `lec12-s04-04b`, `lec12-s04-08` — Số mục cùng trỏ đến một thùng

\[
2^{g-g_j}
\]

Em lấy số bit bảng đang sử dụng trừ đi số bit đã được cố định bởi thùng. Phần còn lại là những bit có thể thay đổi. Mỗi bit có hai khả năng, nên em tính được số địa chỉ khác nhau cùng dẫn đến thùng ấy.

Kết quả cho em biết phải có bao nhiêu mũi tên đi vào thùng trên hình.

- Sau Mozart, bảng và thùng đều dùng một bit, nên thùng Mozart nhận một mục.
- Trước khi chèn Katz, bảng dùng ba bit, thùng đang xét dùng hai bit, nên có hai mục dẫn đến thùng.
- Sau khi chèn Katz, mỗi thùng vừa tách dùng ba bit, nên mỗi thùng nhận một mục.
- Thùng Mozart vẫn dùng một bit, nên nhận bốn mục.

Em còn dùng kết quả để quyết định có cần nhân đôi hay không.

- Hai độ sâu bằng nhau thì chỉ có một mục. Muốn chia thùng, em phải tạo thêm địa chỉ.
- Độ sâu thùng nhỏ hơn độ sâu bảng thì đã có ít nhất hai mục. Em có thể phân các mục hiện có cho hai thùng.

Tuy nhiên, câu “\(g_j\) tăng 1: số mục giảm nửa” áp dụng khi đại lượng nào được giữ nguyên **không rút ra được từ trang chiếu** (`lec12-s04-04b`). Khi chèn Einstein, em thấy cả hai độ sâu đều tăng mà số mục của mỗi thùng sau cùng vẫn là một.

#### `lec12-s04-05`, `lec12-s04-08` — Bit dùng để tách

\[
g_j+1
\]

Em lấy số bit đang xác định thùng rồi tiến thêm một vị trí. Bit ở vị trí đó quyết định cách chia nhóm.

Khi chèn Gold, thùng đang dùng hai bit nên em xem bit thứ ba. Khi chèn Katz, em cũng xem bit thứ ba, mặc dù lần này bảng đã có sẵn ba bit.

Em hiểu cách chọn bit. Quy tắc cập nhật độ sâu của cả hai thùng và lý do những địa chỉ cũng phải được chia theo chính bit ấy **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-09`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu tài liệu

**Bản này tiến bộ rõ nhất ở khả năng giúp sinh viên phân biệt nhân đôi bảng với tách thùng.** Đây là điểm khó nhất của băm mở rộng và cũng là cải tiến có giá trị nhất so với vòng trước.

Ba thay đổi đặc biệt đáng giữ là trạng thái trung gian của Einstein ở `lec12-s04-06`, hai trường hợp suy ra từ công thức đếm địa chỉ ở `lec12-s04-04b` và đường tra Mozart qua bộ nhớ xuống đĩa ở `lec12-s04-08`.

Tôi đã kiểm tra lại chuỗi bảy lần chèn theo Thuật toán 12.28 và Ví dụ 12.17–12.18 trong `ghi-chu.md`. Các trạng thái, nội dung thùng, độ sâu và phép thay số của storyboard đều đúng.

Sau Katz, năm thùng lần lượt nhận bốn, một, một, một và một địa chỉ. Tổng cộng đúng tám địa chỉ.

**Khoảng cách còn lại tập trung ở khả năng tự chạy thuật toán với dữ liệu chưa gặp.** Sinh viên có thể giải thích khá tốt vì sao Gold và Katz được xử lý khác nhau, nhưng vẫn có thể đi sai nhánh khi gặp một thùng có các bản ghi trùng mã, hoặc khi tách một lần chưa tạo ra chỗ trống cho bản ghi đang chờ.

Đối chiếu mục tiêu học tập số 3 của `ghi-chu.md`, tôi ưu tiên bốn việc.

1. `lec12-s04-05` — Hoàn thiện điều kiện dừng và vòng thử lại.
2. `lec12-s04-01` — Bổ sung thao tác chèn băm tĩnh và ý nghĩa các đại lượng chi phí.
3. `lec12-s04-04b`, `lec12-s04-05` — Làm rõ điều gì thay đổi khi nhân đôi, điều gì thay đổi khi tách.
4. `lec12-s04-09` — Nâng bốn dòng mô tả thao tác thành một lập luận chứng minh.

## 3. Đánh giá việc thực hiện các đề xuất lần trước

### `lec12-s04-00` — Nối với B+-Tree và đặt vấn đề một khối

**Đã thực hiện khá tốt.**

Dòng dẫn mới có con số năm khối của B+-Tree, điều kiện thùng không tràn và ý tưởng tách thùng khi bảng lớn lên. Bước chuyển từ mạch 3 sang mạch 4 đã rõ hơn.

Việc giữ câu trần thuật phù hợp với quy ước trang tiêu đề.

Hai điểm còn thiếu là phạm vi truy vấn điểm và hoàn cảnh của con số năm khối. Sinh viên có thể hiểu nhầm rằng mọi truy vấn B+-Tree đều đọc năm khối.

### `lec12-s04-01` — Hai đường tìm, chèn băm tĩnh và chi phí

**Đã thực hiện tốt phần hình và phép tính, còn thiếu phần thuật toán.**

Các đề xuất đã được thực hiện gồm:

- Ghi đủ nội dung thùng 5 và thùng tràn.
- Giữ thùng 4 rỗng với hai ô trống.
- Thể hiện hai đường tìm và số khối tương ứng.
- Dùng màu nhất quán giữa công thức thời gian và dòng thay số.
- Thay cách diễn đạt “kỳ vọng 9 khối” bằng “tải trung bình cần 9 khối”.

Điểm cuối là một sửa đổi chính xác về mặt toán học. Làm tròn số khối tính từ tải trung bình và lấy kỳ vọng của số khối sau khi làm tròn là hai phép tính khác nhau.

Các đề xuất chưa hoàn thành gồm cách chèn vào chuỗi tràn hiện có, đơn vị của 25, ý nghĩa riêng của hai đại lượng thời gian và liên hệ giữa chín khối với số thùng tràn.

Trong `storyboard-chung.md`, bảng màu ở mục 2 đã bổ sung `s04-01`. Danh sách tóm tắt các trang dùng màu cuối mục 3 vẫn thiếu trang này. Đây là lỗi đồng bộ tài liệu nhỏ.

### `lec12-s04-03` — Lần tách đầu tiên và khóa băm theo khoa

**Đã thực hiện tốt.**

Nhãn “băm theo khoa” giải quyết phần lớn nguy cơ sinh viên tưởng đang băm theo tên giảng viên. Hai khung trước và sau Mozart vẫn là cách mở đầu trực quan, phù hợp với người học mới.

Mô tả hình đã xác định các mã là bốn bit đầu. Tuy nhiên, chưa chắc sinh viên sẽ thấy nhãn nói rõ điều này khi hình được dựng.

Việc đóng khung bit đầu tiên quyết định phép chia cũng chưa được quy định rõ như bit thứ ba ở `lec12-s04-06`.

### `lec12-s04-04` — Định nghĩa độ sâu cục bộ

**Đã thực hiện rất tốt về nội dung.**

Định nghĩa mới “số bit đầu xác định thùng” khắc phục trực tiếp nhược điểm của cách diễn đạt “số bit đầu chung trong thùng”.

Đây là thay đổi quan trọng. Einstein và Gold cùng có bốn bit đầu `1001`, trong khi thùng chứa họ chỉ có độ sâu ba. Cách diễn đạt mới cho phép sinh viên giải thích điều này đúng.

Hình minh họa hai địa chỉ cùng trỏ đến Mozart chưa xuất hiện ở trang định nghĩa. Dù vậy, khung giữa Einstein ở `lec12-s04-06` đã đảm nhiệm một phần chức năng đó. Có thể tận dụng hình hiện có để tránh tăng mật độ trang.

### `lec12-s04-04b` — Đếm địa chỉ và suy ra điều kiện nhân đôi

**Đã thực hiện rất tốt, còn một điều kiện cần sửa.**

Hai dòng

\[
\begin{aligned}
g_j=g &\Rightarrow 2^{g-g_j}=1,\\
g_j<g &\Rightarrow 2^{g-g_j}\ge2
\end{aligned}
\]

là phần bổ sung rất có giá trị. Sinh viên có thể suy ra quyết định thuật toán từ số địa chỉ hiện có.

Việc đổi chiều câu trực quan sang trường hợp độ sâu cục bộ tăng cũng phù hợp với phép chèn đang học.

Tuy nhiên, câu “\(g_j\) tăng 1: số mục giảm nửa” vẫn thiếu điều kiện giữ \(g\) cố định. Đây là điểm cần sửa trước khi dựng trang vì chính ví dụ Einstein có thể khiến sinh viên thấy câu này mâu thuẫn với hình.

### `lec12-s04-05` — Sơ đồ chèn

**Đã thực hiện một phần. Đây vẫn là trang cần sửa nhiều nhất.**

Các cải tiến đáng ghi nhận gồm:

- Bản ghi chờ xuất hiện ở đầu sơ đồ.
- Có hai điểm kết thúc.
- “Mọi bản ghi trùng mã” rõ hơn “cùng mã băm”.
- “1 mục: nhân đôi” liên kết được với công thức trang trước.
- Phân biệt thêm địa chỉ với thêm thùng.
- Có mũi tên đậm cho bước thử lại.

Tuy nhiên, đề xuất về điều kiện dừng đầy đủ vẫn chưa được thực hiện trên phần sinh viên nhìn thấy. Chưa có độ dài 32 bit, chưa xác định rõ tập bản ghi được kiểm tra và chưa có điều kiện đạt độ sâu tối đa.

Đặc biệt, mũi tên thử lại vẫn quay về “còn chỗ?” trong khi Thuật toán 12.28 quay về bước tra bảng.

### `lec12-s04-06` — Trạng thái trung gian Einstein, El Said và Gold

**Đã thực hiện rất tốt. Đây là trang cải thiện mạnh nhất.**

Ba khung Einstein cho phép sinh viên quan sát được một thời điểm trước đây bị bỏ qua.

- Trước nhân đôi có hai mục và hai thùng.
- Sau nhân đôi có bốn mục nhưng vẫn chỉ có hai thùng.
- Sau tách có bốn mục và ba thùng.

Hàng El Said đã làm nổi bật ô “không” ở cột “Đầy”. Hàng Gold đã ghi đủ ba mã và đóng khung bit quyết định.

Ba lần chèn đặt cạnh nhau có tác dụng sư phạm tốt. Sinh viên thấy hai độ sâu bằng nhau chưa đủ để kết luận phải nhân đôi. Thùng còn chỗ thì chèn thẳng.

Chi tiết nên hoàn thiện là giữ Einstein ở ngoài thùng trong hai khung đầu và đánh dấu bit thứ hai ở khung cuối.

### `lec12-s04-07` — Câu hỏi dự đoán Katz

**Giữ được chất lượng tốt của vòng trước, chưa thực hiện đề xuất mới về cách hỏi.**

Hình đã cung cấp đúng dữ kiện cần thiết mà không tô sẵn đường giải. Bốn phương án tương ứng với bốn cách hiểu khác nhau về thuật toán.

Câu hỏi vẫn là “bước nào xảy ra?”. Đề xuất yêu cầu sinh viên xác định mục được tra trước khi chọn thao tác chưa được áp dụng.

Đây là chỉnh sửa nhỏ, có thể thực hiện mà không thay đổi bố cục.

### `lec12-s04-08` — Lời giải Katz và đường tìm Mozart

**Đã thực hiện rất tốt.**

Đường tìm Mozart qua mục `001` cùng hai vùng “bộ nhớ” và “đĩa” là cải tiến quan trọng. Hình vừa giải quyết bài toán tìm kiếm, vừa chuẩn bị cho chứng minh và kết luận chi phí.

Việc đặt đường tìm ở trang này giúp giảm tải cho trang chứng minh cuối.

Hai chi tiết còn thiếu là nhãn phân biệt số mục trước tách với số mục của **mỗi thùng** sau tách, và cách đánh dấu bit thứ ba của El Said, Srinivasan, Katz.

### `lec12-s04-09` — Chứng minh và kết luận chi phí

**Đã thực hiện đầy đủ phần kết luận chi phí, thực hiện một phần về chứng minh.**

Câu cuối đã có đủ hai giả thiết của Mệnh đề 12.30.

> Thùng không tràn, bảng trong bộ nhớ: 1 khối.

Kết hợp với hình Mozart trang trước, sinh viên có thể giải thích được vì sao chỉ đọc một khối đĩa.

Tuy nhiên, bốn bước chứng minh gần như vẫn dừng ở việc kể tên thao tác. Hai ý quan trọng nhất của vòng trước chưa xuất hiện rõ trên mặt trang.

- Nhân đôi giữ nguyên đích trỏ.
- Tách chia địa chỉ và bản ghi theo cùng một bit.

Trường hợp Brandt được chuyển sang ghi chú diễn giả. Quyết định này tiết kiệm diện tích, nhưng sinh viên tự đọc trang vẫn thiếu một ví dụ cụ thể cho nhánh dừng tách.

---

## 4. Những chỉnh sửa nên ưu tiên trước khi dựng trang chiếu

### 4.1. `lec12-s04-05` — Sửa điều kiện dừng và điểm quay lại của thuật toán

Đây là ưu tiên cao nhất vì sinh viên có thể thực hiện sai thuật toán ngay cả khi đã hiểu đúng toàn bộ ví dụ Mozart–Katz.

Theo Thuật toán 12.28, điều kiện dùng thùng tràn là mọi bản ghi trong thùng **cùng bản ghi mới** có cùng giá trị băm đầy đủ 32 bit, hoặc độ sâu cục bộ đã đạt 32.

Cụm “mọi bản ghi trùng mã” chưa loại trừ được hai cách hiểu sai.

- Chỉ xét những bản ghi đã nằm trong thùng.
- Chỉ so sánh bốn bit được hiển thị trên hình.

#### Một tình huống kiểm tra rất hữu ích

Xét trạng thái sau Gold ở `lec12-s04-06`. Thùng `100` chứa Einstein và Gold, cùng khoa Physics.

Giả sử bản ghi mới có mã bắt đầu bằng `1000`.

- Hai bản ghi đang có trong thùng trùng mã băm đầy đủ.
- Bản ghi mới có bit thứ tư khác hai bản ghi đó.
- Cả nhóm vẫn chia được bằng bit thứ tư.

Nếu sinh viên chỉ xét những bản ghi cũ, em sẽ nối thùng tràn sai.

#### Đề xuất hình `lec12-s04-05`

Vẽ sơ đồ theo trục dọc, bản ghi đang chờ nằm trong một ô viền nét đứt. Các nhánh có nhãn “có”, “không” rõ ràng.

1. **Tra bảng, đọc thùng.**
2. **Còn chỗ?** Có thì chèn và kết thúc.
3. **Còn phân biệt được?** Không thì nối thùng tràn, chèn và kết thúc.
4. **Hai độ sâu bằng nhau?** Có thì nhân đôi bảng. Không thì đi thẳng tới bước tách.
5. **Tách thùng.** Hai đường từ bước trước cùng đi vào đây.
6. Mũi tên **thử lại** quay về bước tra bảng, mang theo bản ghi đang chờ.

Có thể rút gọn chữ trên mặt trang để dành chỗ cho điều kiện dừng.

> **Đầu vào** Bản ghi khóa \(v\).
> **Đầu ra** Bảng đã chèn.
> **Dừng tách** Cả thùng và bản ghi mới trùng đủ 32 bit, hoặc \(g_j=32\).

Giữ quy tắc nhân đôi và bit tách bằng nhãn trong sơ đồ hoặc một khối công thức hiển thị đặt ngoài hình.

Quan trọng nhất là sinh viên nhìn thấy sau khi tách, bản ghi mới vẫn đang chờ và phải được tra lại.

### 4.2. `lec12-s04-03`, `lec12-s04-05` — Cho sinh viên thấy vì sao có thể phải thử lại nhiều lần

Trong chuỗi chèn hiện tại, mọi lần tách đều tạo được chỗ cho bản ghi đang chờ ngay sau lần thử lại đầu tiên. Vì thế, sinh viên dễ hình thành quy tắc sai rằng cứ tách một lần là chèn được.

Có thể dùng một tình huống giả định rất ngắn, tận dụng chính hình trước Mozart.

**Giả sử người đến thứ ba là Katz thay vì Mozart.**

Ban đầu thùng chứa Srinivasan `1111` và Wu `1010`. Katz `1111` đang chờ.

- Lần chia thứ nhất dùng bit đầu. Cả ba đều bắt đầu bằng `1`. Thùng `0` rỗng, thùng `1` vẫn đầy, Katz vẫn chưa vào được.
- Lần chia thứ hai dùng bit thứ hai. Wu thuộc nhóm `10`, Srinivasan và Katz thuộc nhóm `11`. Lúc này chèn được Katz.

**Hình đề xuất cho `lec12-s04-05` nếu còn diện tích.** Một khung nhỏ bên cạnh mũi tên thử lại, thùng `0` có hai ô trống, thùng `1` chứa Srinivasan và Wu, Katz viền nét đứt đứng ngoài. Nhãn ngắn “vẫn đầy”.

Nếu sơ đồ đã chạm giới hạn hình, có thể dùng tình huống này làm câu hỏi miệng khi chiếu `lec12-s04-03`, giữ nguyên ví dụ chính.

Ví dụ này giải thích được đồng thời ba điều.

- Một lần tách có thể tạo ra thùng rỗng.
- Có thêm thùng chưa chắc đã tạo được chỗ đúng nơi cần chèn.
- Vòng thử lại là một phần thiết yếu của thuật toán.

### 4.3. `lec12-s04-04b`, `lec12-s04-06` — Phân biệt hai đại lượng thay đổi khi nhân đôi và tách

Đề xuất sửa câu trực quan hiện tại thành:

> **Trực quan.** Giữ \(g\), tăng \(g_j\) một, mỗi thùng nhận nửa.

Hoặc ưu tiên cách diễn đạt dễ hình dung hơn:

> **Trực quan.** Mỗi bit tự do nhân đôi số địa chỉ.

Cách thứ hai còn giải thích được vì sao cơ số của công thức là hai.

Nên tận dụng ba khung Einstein để minh họa trực tiếp công thức.

**Khung trước nhân đôi**

- Bảng dùng một bit.
- Thùng Srinivasan và Wu dùng một bit.
- Một mũi tên từ mục `1`.

**Khung sau nhân đôi**

- Bảng dùng hai bit.
- Thùng vẫn dùng một bit.
- Hai mũi tên từ `10`, `11` cùng trỏ đến thùng cũ.
- Đóng khung chữ số đầu `1` và gạch chân hai bit cuối khác nhau.
- Nhãn “2 mục, 1 thùng”.

**Khung sau tách**

- Bảng vẫn dùng hai bit.
- Hai thùng đều dùng hai bit.
- Mỗi thùng nhận một mũi tên.
- Nhãn “mỗi thùng 1 mục”.

Ba phép tính tương ứng có thể đặt dưới ba khung nếu bố cục cho phép.

\[
2^{1-1}=1
\qquad
2^{2-1}=2
\qquad
2^{2-2}=1
\]

Đây là một cách trực quan để sinh viên tự phát hiện quy luật.

> Nhân đôi làm tăng số địa chỉ dẫn tới thùng cũ. Tách phân những địa chỉ ấy cho hai thùng.

So với việc bổ sung một hình mới ở `lec12-s04-04`, tận dụng trạng thái trung gian Einstein có lợi thế là sinh viên đang theo đúng diễn biến của ví dụ.

### 4.4. `lec12-s04-05`, `lec12-s04-06` — Thể hiện cách chia con trỏ và cập nhật độ sâu

Khung Einstein hiện đủ để sinh viên hiểu kết quả của lần tách. Để biến ví dụ thành quy tắc dùng được với dữ liệu mới, cần chỉ rõ hai đối tượng cùng được chia.

- Các mục trong bảng địa chỉ.
- Các bản ghi trong thùng.

**Đề xuất hình `lec12-s04-06`.**

Trong khung cuối, đóng khung bit thứ hai ở cả địa chỉ và mã băm của bản ghi.

- Mục `1[0]` dẫn đến Wu `1[0]10` và Einstein `1[0]01`.
- Mục `1[1]` dẫn đến Srinivasan `1[1]11`.

Dấu ngoặc vuông ở đây biểu thị vị trí đặt viền khi dựng hình.

Cả hai thùng đều ghi độ sâu hai. Giữ Einstein ở ngoài trong hai khung đầu để thể hiện rõ bản ghi này chỉ được chèn sau khi thử lại.

Ở `lec12-s04-05`, có thể dùng một dòng ngắn cạnh bước tách.

> Chia mục và bản ghi cùng bit.

Công thức cập nhật độ sâu đặt ngoài SVG, với độ sâu cũ được phân biệt rõ.

\[
\beta=g_j^{\text{cũ}}+1,\qquad
g_j^{\text{mới}}=g_z=\beta
\]

Nếu muốn tránh thêm ký hiệu, chỉ cần nhãn chữ “hai thùng tăng một” ở hình và số độ sâu cụ thể trên hai thùng của Einstein.

### 4.5. `lec12-s04-01` — Hoàn thiện thao tác chèn và liên kết hai phép tính chi phí

Trang này vẫn đang phải đảm nhiệm nhiều nhiệm vụ sau khi gộp trang `s04-02`. Nên ưu tiên những chi tiết có thể chuyển sang hình.

#### Chèn băm tĩnh

Giữ hình thùng 5 và thùng tràn như kế hoạch. Thêm dấu thứ tự nhỏ bên cạnh hai bản ghi trong thùng tràn.

- `58583` mang dấu thứ nhất, chú thích “nối thùng”.
- `98345` mang dấu thứ hai, chú thích “còn chỗ”.

Thùng 4 cần đủ sáng để sinh viên nhận ra sự tương phản giữa một thùng rỗng và một thùng cần nối thêm khối.

Có thể thay dòng định nghĩa dài bằng hai câu.

> Băm tĩnh có \(n_B\) thùng chính cố định.
> Chèn cuối chuỗi, hết chỗ mới nối thùng tràn.

Ghi \(c\) ngay cạnh phần chuỗi tràn trên hình.

Như vậy, cùng một hình phục vụ được cả tra cứu và chèn theo Thuật toán 12.24.

#### Thời gian đọc khối

Giữ màu hiện tại và thêm hai nhãn ngắn gắn với dòng thay số.

- \(4\) ms — định vị.
- \(0{,}1\) ms — truyền khối.

Có thể đặt nhãn bên ngoài công thức, sử dụng chính hai màu đã quy ước trong `storyboard-chung.md`.

Với hai đường tìm trên hình, sinh viên sẽ tự đối chiếu được.

- `22222` đọc một khối, 4,1 ms.
- `98345` đọc hai khối, 8,2 ms.

Không cần thêm một phép tính dài cho `22222`.

#### Tải trung bình của `takes`

Nên giữ cách diễn đạt mới về tải trung bình và bổ sung đơn vị.

> `takes` có 480 thùng, mỗi khối chứa 25 bản ghi.

Dưới dòng tính chín khối, thêm chú thích:

> 1 chính + 8 tràn.

Đây là liên kết còn thiếu giữa hai nửa của trang. Sinh viên sẽ hiểu cách dùng kết quả về số khối để tính chi phí đọc hết một chuỗi có độ dài đó.

\[
(1+8)(4+0{,}1)=36{,}9\ \text{ms}
\]

Không nhất thiết đưa phép tính cuối lên trang. Có thể dùng làm câu hỏi kiểm tra nhanh trước khi chuyển sang `lec12-s04-03`.

Cần nói rõ đây là chi phí của **một chuỗi dài chín khối**. Phép tính tải trung bình chưa đủ để kết luận thời gian kỳ vọng của mọi truy vấn là 36,9 ms.

Cách chọn 480 thùng có thể tiếp tục để trong ghi chú diễn giả theo quyết định hiện tại. Chỉ cần sinh viên nhận biết 480 là số thùng đã chọn từ khi tạo chỉ mục và được giữ cố định khi bảng tăng.

### 4.6. `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-09` — Khép kín sự khác nhau giữa trùng tiền tố và trùng toàn bộ mã

Đây là điểm liên quan trực tiếp đến điều kiện dừng của băm mở rộng.

Ở `lec12-s04-03`, nên đặt hai nhãn chung cho hình.

> Băm theo khoa
> 4 bit đầu

Trên ba mã của lần tách đầu tiên, đóng khung bit quyết định.

- Srinivasan `​​[1]111`
- Wu `[1]010`
- Mozart `[0]011`

Nếu đủ chỗ, ghi tên khoa dưới từng bản ghi. Nếu phải lựa chọn, ưu tiên giữ nhãn “4 bit đầu”.

Sau đó, tận dụng ba tình huống đã có trong nguồn để làm rõ điều kiện dừng.

- **Gold — `lec12-s04-06`.** Gold và Einstein cùng khoa, nhưng Wu khác. Cả nhóm vẫn chia được.
- **Katz — `lec12-s04-07`, `lec12-s04-08`.** Katz và Srinivasan cùng khoa, nhưng El Said khác. Cả nhóm vẫn chia được.
- **Brandt — `lec12-s04-05` hoặc `lec12-s04-09`.** Brandt đến thùng chứa Srinivasan và Katz. Cả ba cùng khoa Comp. Sci., nên có cùng mã băm đầy đủ. Dùng thêm bit cũng không thể tách họ.

**Hình đề xuất cho Brandt.** Một thùng `111` chứa Srinivasan và Katz, một đường nối đến thùng tràn chứa Brandt. Nhãn “cùng khoa” và “trùng 32 bit”.

Không cần dựng toàn bộ trạng thái sau mười một lần chèn. Chỉ lấy riêng thùng liên quan.

Nếu không đủ diện tích cho hình Brandt, điều kiện dừng đầy đủ vẫn cần xuất hiện trên `lec12-s04-05`. Ví dụ Brandt khi đó có thể giữ trong ghi chú như kế hoạch.

### 4.7. `lec12-s04-07`, `lec12-s04-08` — Nâng giá trị của câu hỏi Katz

#### `lec12-s04-07` — Hỏi cả địa chỉ và thao tác

Đề xuất thay câu hỏi hiện tại bằng:

> Chèn Katz (`1111`).
> **Câu hỏi:** Tra mục nào? Bước tiếp theo là gì?

Giữ bốn phương án hiện có.

Câu hỏi này giúp phân biệt hai loại khó khăn của sinh viên.

- Chọn sai mục vì chưa biết dùng bao nhiêu bit.
- Chọn đúng mục nhưng chọn sai thao tác vì chưa hiểu quan hệ giữa hai độ sâu.

Có thể yêu cầu sinh viên chỉ tay vào mục được tra trước khi giơ đáp án. Không cần thêm trang hay thêm hiệu ứng.

#### `lec12-s04-08` — Làm nổi bật điều thực sự thay đổi

Giữ vị trí bảng và các thùng giống `lec12-s04-07`. Hai thùng vừa tách có viền đậm.

- `110` chứa El Said `11[0]0` và một ô trống.
- `111` chứa Srinivasan `11[1]1` và Katz `11[1]1`.
- Cả hai ghi độ sâu ba.

Đặt nhãn cho hai vế của phép tính.

\[
\underbrace{2^{3-2}=2}_{\text{trước tách}}
\quad\longrightarrow\quad
\underbrace{2^{3-3}=1}_{\text{mỗi thùng sau tách}}
\]

Khi dựng theo quy ước G15, đặt các nhãn tiếng Việt bên ngoài công thức KaTeX.

Điều quan trọng là sinh viên nhìn thấy **toàn bảng vẫn có tám mục**. Hai địa chỉ trước đây cùng trỏ một thùng nay được chia cho hai thùng.

Đường tìm Mozart nên dùng nét đậm hoặc nét khác kiểu với viền hai thùng vừa tách. Nhờ vậy, sinh viên nhận ra trang này đang minh họa hai việc riêng biệt, gồm kiểm tra kết quả chèn Katz và tra lại một bản ghi không bị di chuyển.

### 4.8. `lec12-s04-09` — Biến bốn thao tác thành một ý tưởng chứng minh

Trang này hiện có đầy đủ đối tượng cần chứng minh nhưng chưa đủ lập luận bảo toàn bất biến.

Thử đặt mình vào vị trí sinh viên đang làm bài tự luận. Nếu chỉ viết “nhân đôi: mỗi mục thành hai” và “tách: theo bit kế tiếp”, em vẫn chưa giải thích vì sao các con trỏ dẫn đến đúng bản ghi.

Đề xuất thay bốn dòng hiện tại bằng bốn ý sau.

1. Khởi tạo một mục, một thùng rỗng.
2. Chèn đúng tiền tố, kể cả khi tràn.
3. Nhân đôi giữ nguyên đích trỏ.
4. Tách chia mục và bản ghi cùng bit.

Sau đó giữ kết luận về ba bất biến và điều kiện đọc một khối, rút gọn chữ để phù hợp trần trang.

**Cách dẫn dắt bằng hình `lec12-s04-08`.** Trước khi chuyển sang trang chứng minh, yêu cầu sinh viên nhìn đường tìm Mozart và trả lời hai câu.

- Điều gì bảo đảm Mozart mang tiền tố `0`?
- Điều gì bảo đảm mọi địa chỉ bắt đầu bằng `0` đều dẫn đến thùng Mozart?

Câu thứ nhất dùng I3. Câu thứ hai dùng I2.

Từ đó sinh viên tự kể lại được kết luận của chứng minh.

> Bản ghi mang tiền tố của thùng. Mọi địa chỉ mang tiền tố ấy đều dẫn tới thùng. Vì vậy, tra các bit đầu của mã băm sẽ đưa đến đúng nơi.

Để làm rõ riêng I1, có thể dùng công thức hiển thị ngắn ở `lec12-s04-09`.

\[
g_j<g\quad\Rightarrow\quad g_j+1\le g
\]

Đây là quan hệ tại thời điểm bắt đầu tách, sau khi đã nhân đôi nếu cần. Nó giải thích được vì sao độ sâu của hai thùng sau tách vẫn hợp lệ.

Kết hợp với `lec12-s04-04b`, sinh viên sẽ có đủ ba mảnh của lập luận.

- I1 được giữ vì thùng chỉ dùng thêm bit đã có trong bảng.
- I2 được giữ vì nhóm địa chỉ được chia thành hai nửa liên tiếp.
- I3 được giữ vì bản ghi cũng được chia theo chính bit đó.

Phần triển khai đầy đủ có thể để trong ghi chú diễn giả. Hai ý “giữ đích trỏ” và “chia cùng bit” cần nằm trên mặt trang.

### 4.9. `lec12-s04-00`, `lec12-s04-09` — Khép lại câu hỏi trung tâm bằng cùng một đơn vị so sánh

Dòng dẫn hiện tại dùng năm **khối** của B+-Tree và một **thùng** của chỉ mục băm. Hai đơn vị tương ứng với nhau trong mô hình bài giảng, nhưng sinh viên mới học cần được thấy mối liên hệ này.

Đề xuất dòng dẫn `lec12-s04-00`:

> Truy vấn điểm trên `takes` đọc 5 khối qua B+-Tree khi đệm rỗng. Băm hướng tới một khối khi bảng tăng.

Câu này giữ hình thức trần thuật, nêu đúng hoàn cảnh của số năm và đặt mục tiêu cho toàn mạch.

Ở `lec12-s04-01`, ghi trên hình “1 thùng = 1 khối”.

Ở `lec12-s04-09`, giữ câu kết luận có đủ hai giả thiết như bản hiện tại.

Khi đó, sinh viên có thể tự trả lời câu hỏi xuyên suốt mạch bằng ba trường hợp.

- Băm tĩnh đọc một khối nếu thùng không tràn.
- Khi số thùng cố định và dữ liệu tăng, chuỗi tràn có thể làm chi phí tăng mạnh.
- Băm mở rộng giúp giữ đường tìm ngắn bằng phép tách. Tra cứu đọc một khối khi bảng địa chỉ ở trong bộ nhớ và thùng không có chuỗi tràn.

---

## 5. Đánh giá bố cục và khả năng trực quan hóa

### Giữ nguyên mười trang và thứ tự hiện tại

`storyboard-chung.md` đã sử dụng hết 55 trang giảng. Mạch 4 có 26 phút cho mười trang. Tôi đồng ý giữ cấu trúc hiện tại.

Trình tự từ tình huống cụ thể đến định nghĩa, bất biến, thuật toán, chạy ví dụ, dự đoán và chứng minh đã hợp lý. Đặc biệt, đặt `lec12-s04-04b` trước thuật toán giúp sinh viên hiểu căn cứ của quyết định nhân đôi.

Có ba điểm cần chú ý khi chuyển từ storyboard sang trang chiếu thực tế.

### `lec12-s04-01` — Tránh để hai ví dụ cạnh tranh sự chú ý

Hình tám thùng đang minh họa bảng giảng viên, còn phép tính chín khối dùng bảng `takes`. Nên chia thành hai vùng rõ ràng.

- Vùng chính dành cho hình giảng viên, hai đường tìm và phép tính 8,2 ms.
- Dải dưới dành cho `takes`, với nhãn “Khi bảng tăng” và phép tính chín khối.

Giữ các nhãn về sức chứa sát ví dụ tương ứng để sinh viên không nhầm thùng chứa hai bản ghi với khối chứa 25 bản ghi.

### `lec12-s04-06` — Kiểm tra khả năng đọc của ba khung và bảng sáu cột

Đây là trang có nguy cơ quá tải thị giác cao nhất sau vòng sửa. Ba khung Einstein và bảng ba lần chèn đều có giá trị nên ưu tiên giảm thông tin lặp lại.

- Dải hình chiếm phần trên, ba khung có cùng tỉ lệ.
- Bảng chiếm phần dưới, giữ nguyên các cột quyết định.
- Khung đầu và cuối chỉ cần phần thùng đang xét.
- Khung giữa giữ cả Mozart để sinh viên đếm đủ bốn mục và hai thùng.
- Không lặp nội dung các thùng sau Einstein trong ô kết quả.

Cần kiểm tra bằng bản dựng ở kích thước trình chiếu và kích thước xem nhỏ. Số chữ đạt trần quy định chưa bảo đảm từng mã bốn bit đủ dễ đọc.

### `lec12-s04-07`, `lec12-s04-08` — Giữ vị trí để sinh viên so sánh bằng mắt

Giữ nguyên vị trí tám mục, thùng Mozart, thùng Einstein–Gold và thùng Wu giữa hai trang.

Chỉ vùng của hai mục `110`, `111` thay đổi rõ rệt. Đây là cách giúp sinh viên nhận ra phạm vi tác động của phép tách mà không cần hiệu ứng động.

Ngoài ra, `storyboard-chung.md` quy định mỗi hình tối đa bảy phần tử có nhãn. Các hình tám thùng và tám mục ở `lec12-s04-01`, `lec12-s04-07`, `lec12-s04-08` cần xác định rõ cách nhóm phần tử khi dựng để tránh phải thu nhỏ chữ hoặc lược bỏ dữ kiện quan trọng vào phút cuối.

## 6. Kiểm tra khả năng tự học sau vòng chỉnh sửa

Tôi dùng lại các câu hỏi nghiệm thu của vòng trước và bổ sung hai tình huống kiểm tra khả năng vận dụng.

1. **`lec12-s04-01` — Tại sao thùng 4 rỗng mà `98345` vẫn đi vào thùng tràn của thùng 5?**
   Bản hiện tại trả lời tốt bằng hình. Cần bổ sung quy tắc chèn để giải thích vì sao `98345` dùng lại thùng tràn đã có.

2. **`lec12-s04-04`, `lec12-s04-04b` — Vì sao thùng Mozart có độ sâu một dù mã hiển thị bốn bit?**
   Đã trả lời tốt hơn rõ rệt nhờ định nghĩa mới và hình sau Einstein.

3. **`lec12-s04-06` — Ngay sau khi nhân đôi để chèn Einstein, có bao nhiêu mục và bao nhiêu thùng?**
   Đã trả lời đầy đủ. Đây là thành công đáng kể của vòng sửa này.

4. **`lec12-s04-06` — Vì sao Einstein và El Said đều gặp hai độ sâu bằng nhau nhưng chỉ Einstein làm bảng nhân đôi?**
   Đã trả lời tốt, đặc biệt nhờ ô “không” có viền.

5. **`lec12-s04-05`, `lec12-s04-06` — Vì sao Gold trùng mã với Einstein mà vẫn tách được, còn Brandt phải vào thùng tràn?**
   Đã trả lời tốt nửa đầu. Nửa sau vẫn phụ thuộc vào ghi chú diễn giả.

6. **`lec12-s04-07`, `lec12-s04-08` — Nếu che công thức so sánh độ sâu, có thể nhìn hình và giải thích vì sao Katz không cần nhân đôi không?**
   Đã trả lời tốt.

7. **`lec12-s04-08`, `lec12-s04-09` — Vì sao tra Music vẫn tìm được Mozart và khi nào chỉ đọc một khối đĩa?**
   Đã trả lời tốt trên ví dụ và về điều kiện chi phí. Phần chứng minh tổng quát vẫn cần bổ sung.

8. **`lec12-s04-05` — Nếu hai bản ghi cũ trùng mã nhưng bản ghi mới khác ở bit tiếp theo, phải tách hay nối thùng tràn?**
   Chưa đủ thông tin để bảo đảm sinh viên chọn đúng.

9. **`lec12-s04-03`, `lec12-s04-05` — Nếu Katz đến thay Mozart ở lần chèn thứ ba, tại sao tách một lần vẫn chưa chèn được?**
   Sinh viên có thể suy luận từ các mã, nhưng sơ đồ hiện tại chưa hướng dẫn đủ rõ cách lặp lại bước tra cứu.

**Nếu chỉ còn thời gian sửa ba chỗ trước khi dựng trang**, tôi sẽ chọn `lec12-s04-05` về điều kiện dừng và vòng thử lại, `lec12-s04-01` về thao tác chèn và đơn vị chi phí, `lec12-s04-09` về lập luận giữ bất biến. Đồng thời sửa ngay cụm “giữ \(g\)” ở `lec12-s04-04b` vì thay đổi này rất nhỏ và loại bỏ được một phát biểu thiếu điều kiện.

## 7. Chấm điểm bản sau chỉnh sửa

Điểm dưới đây dành cho storyboard hiện có, trước khi áp dụng các đề xuất của báo cáo này. Phần trực quan hóa được đánh giá từ mô tả hình dự kiến, chưa thể xác nhận độ dễ đọc của bản dựng thực tế.

So với vòng trước, tiến bộ lớn nhất thuộc về mạch dẫn dắt, trực quan hóa và khả năng theo dõi các quyết định chèn. Ba tiêu chí có điều kiện đạt 9 vẫn còn những khoảng trống đã chỉ ra trong mục **Kể lại như sinh viên**.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

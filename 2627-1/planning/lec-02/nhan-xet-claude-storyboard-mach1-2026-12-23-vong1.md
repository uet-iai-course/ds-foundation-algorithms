# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Ba bài toán trên dữ liệu nằm ở nhiều máy", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Ba bài toán trên dữ liệu nằm ở nhiều máy", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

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
# Rà soát storyboard Mạch 1: "Ba bài toán trên dữ liệu nằm ở nhiều máy" (Bài 02)

Phạm vi rà: `storyboard-mach.md`, gồm 11 trang từ `lec02-s01-01` đến `lec02-s01-11`. Tôi đối chiếu với `storyboard-chung.md` và §1 của `ghi-chu.md`.

---

## 1. Kể lại như sinh viên

Phần này viết trong vai một sinh viên chỉ đọc mục "Mặt trang" và hình dự kiến.

### 1.1 Ý đồ của mạch

Kho web 400 TB đọc trên một máy mất 132 ngày, trên 1 000 máy mất 3,2 giờ. Vì vậy dữ liệu phải nằm trên nhiều máy (`s01-05`). Khi đó muốn tính các tổng, ví dụ số lần một từ xuất hiện, thì phải chuyển dữ liệu qua mạng, và câu hỏi là chuyển bao nhiêu (`s01-05`, `s01-07`). Mạch đi từ kho web, qua mô hình cụm máy và thước đo chi phí $C=I+H$, tới ba bài toán: đếm từ, nhân ma trận–véc-tơ, nhân hai ma trận. Cuối mạch là bảng ứng dụng.

Ba chỗ tôi không kể tiếp được:
- **Vì sao chia cho 1 000 máy lại giảm được thời gian.** Không trang nào nói mỗi máy đọc phần nằm trên đĩa của chính nó, cùng lúc với các máy khác, và phép tính được đưa tới chỗ có dữ liệu. Không rút ra được từ trang chiếu (`s01-05`, `s01-06`).
- **Ba bài toán có chung dạng gì.** Câu then chốt của ghi chú, "mỗi thành phần của đầu ra là một tổng mà các số hạng nằm ở nhiều máy", không có trên trang nào. Ở `s01-09` và `s01-10` tôi chỉ thấy hai bài đại số tuyến tính, không thấy "nhiều máy" ở đâu. Không rút ra được từ trang chiếu (`s01-09`, `s01-10`, `s01-11`).
- **Câu hỏi trung tâm hỏi gì.** Hộp câu hỏi ở `s01-05` ("tính mỗi tổng theo từ, theo ô của tích ma trận trên 1 000 máy phải chuyển bao nhiêu…") nhắc "ô của tích ma trận" khi tôi chưa gặp bài toán nào. Câu hỏi cũng bỏ mất vế "tính **đúng**" của câu hỏi trung tâm trong ghi chú.

### 1.2 Các phương pháp xuất hiện trong mạch

Mạch 1 không có thuật toán. Có ba "cách làm" mà sinh viên cần kể lại được.

| Phương pháp | Ý tưởng trong một câu | Làm gì, từng bước | Vì sao giải được vấn đề | Khác cách trước ở đâu |
|---|---|---|---|---|
| Gom cả kho về một máy | Đọc hết rồi đếm trên một máy. | Không rút ra được từ trang chiếu (`s01-05` chỉ có con số 132 ngày, không nói đó là cách làm thô; ghi chú §1.2 có câu này). | Không giải được, vì quá chậm. | Đây là mốc so sánh. |
| Hệ thống tệp phân tán có bản sao (`s01-06`) | Mỗi khối có ba bản sao trên nhiều máy, nên mất một máy vẫn còn dữ liệu. | Tệp cắt thành khối. Mỗi khối chép ba bản đặt ở các máy khác nhau, các máy xếp trong tủ. Máy 1 hỏng thì khối A còn ở máy 3, 4 và khối B còn ở máy 2, 3. | Dữ liệu không mất khi máy hỏng. **Vì sao máy hỏng là chuyện thường** thì không rút ra được từ trang chiếu: dòng "máy hỏng hằng ngày" đã chuyển xuống ghi chú diễn giả `s01-02`. **Vì sao bản sao phải nằm ở tủ khác nhau** cũng không rút ra được, vì khẳng định chỉ xét mất một máy, không xét mất một tủ. | So với một máy: dữ liệu vừa được chia ra vừa được chép thêm. Điều "một phép tính chỉ đọc một bản sao" không rút ra được từ trang chiếu (`s01-06`). Mạch 2 lại cần đúng điều này cho phản ví dụ "đọc cả hai bản sao thì mèo đếm thành 4". |
| Đo chi phí bằng $C=I+H$ (`s01-07`) | Chỉ đếm dữ liệu đi vào các tác vụ. | Cộng kích thước đầu vào của mọi tác vụ Map và mọi tác vụ Reduce, không cộng đầu ra. | Có một con số để so sánh các cách làm. Nhưng **vì sao đầu vào là thứ đắt nhất** (mạng và đĩa chậm hơn bộ xử lý rất nhiều) thì không rút ra được từ trang chiếu (`s01-07`). | Không có cách trước để so. "Tác vụ Map" và "tác vụ Reduce" là gì cũng không rút ra được từ trang chiếu (`s01-02`, `s01-07`): mạch 2 mới định nghĩa Map và Reduce. "Tác vụ" cũng chưa được định nghĩa trên mặt trang. |

### 1.3 Các công thức chính

- **`s01-05`, ba dòng tính thời gian đọc.** Dòng 1 cho dung lượng kho, dòng 2 cho thời gian một máy đọc, dòng 3 cho thời gian một trong 1 000 máy đọc. Nhưng không rút ra được từ trang chiếu:
  - $2\cdot10^{10}$ là số trang và $2\cdot10^4$ là số byte mỗi trang (dòng chữ chỉ ghi "400 TB, 35 MB/s");
  - $4\cdot10^{11}$ là phần của một máy (400 TB chia 1 000);
  - $1{,}14\cdot10^7$ giây đổi ra 132 ngày bằng cách chia cho 86 400.

  Sinh viên chỉ thấy kết quả ở dòng chữ, không tự nối được với từng thừa số.
- **`s01-07`, $C=I+H$.** $I$ là tổng đầu vào của các tác vụ Map, $H$ là tổng đầu vào của các tác vụ Reduce, $C$ là tổng của hai phần. Mục tiêu nhỏ $C$ thì có đọc được, nhưng còn ba chỗ không rút ra được từ trang chiếu:
  - trang không có dòng thay số nào (dòng thay số đặt ở `s02-09`), nên $I$ và $H$ không gắn với vật cụ thể;
  - không biết khối nằm ngay trên đĩa của máy có bị tính hay không. Chữ "truyền thông" khiến sinh viên nghĩ là không, trong khi ghi chú nói là có;
  - câu "Đầu ra đã tính ở tác vụ sau" chỉ hiểu được nếu đã biết tác vụ nối tiếp nhau.
- **`s01-08`, $c(w)=\sum_i c_i(w)$.** $c(w)$ là số lần từ $w$ xuất hiện trong cả kho, $\sum_i$ cộng qua các văn bản. $c_i(w)$ không được định nghĩa trên mặt trang. Bảng ký hiệu §3 của storyboard còn ghi $c_i(w)$ xuất hiện lần đầu ở `s04-01`, mâu thuẫn với trang này. Hình có "đếm cục bộ" mèo 2, chó 1 / chó 1, chim 1, nhưng không gắn nhãn $c_1$, $c_2$, nên việc nối hình với công thức phải đoán.
- **`s01-09`, $y_i=\sum_j a_{ij}v_j$.** Thành phần thứ $i$ của kết quả là tích vô hướng hàng $i$ với $v$. Dòng thay số $y_4=11$ kể lại được. Câu "lưu cả số 0, $n=16$" thì không rút ra được từ trang chiếu: không biết vì sao việc lưu số 0 quan trọng (ma trận thưa chỉ lưu phần tử khác 0, nên $n\ll N^2$).
- **`s01-10`, $(AB)_{ik}=\sum_j a_{ij}b_{jk}$.** Ô $(i,k)$ là tích hàng $i$ của $A$ với cột $k$ của $B$. Câu hỏi về $b_{21}$ và lời giải cho thấy một phần tử góp vào nhiều ô, nên kể lại được. Còn phép so sánh với bài toán 2, nơi mỗi bản ghi chỉ góp vào một $y_i$, thì không rút ra được từ trang chiếu (`s01-09`, `s01-10`).

---

## 2. Những chỗ cần sửa trước hết

Xếp theo mức ảnh hưởng tới việc sinh viên tự kể lại được.

1. **Thiếu dạng chung của ba bài toán** (`s01-09`, `s01-10`, `s01-11`). Chỉ đếm từ có hình "không máy nào tự có…". Hai bài toán ma trận không cho thấy số hạng nằm ở đâu, nên tên mạch không được chứng minh trên trang.
2. **Thiếu "giới hạn tài nguyên"** ở cả ba trang bài toán (`s01-08`, `s01-09`, `s01-10`). Đầu storyboard mạch hứa "đầu vào, đầu ra, giới hạn, ví dụ nhỏ" nhưng mặt trang không có giới hạn. Ba giới hạn bộ nhớ mỗi tác vụ, thời gian thực và chi phí truyền thông chính là thứ mở mạch 2 ($T_P$), mạch 5 ($v$ 8 TB > 64 GB) và mạch 6 ($q$).
3. **$C=I+H$ đặt trước khi có tác vụ Map và Reduce, không có ví dụ, không có hình** (`s01-02`, `s01-07`).
4. **Thiếu cầu nối "đưa phép tính tới dữ liệu" và "máy hỏng hằng ngày"** (`s01-05`, `s01-06`, `s01-02`).
5. **Bảng ứng dụng không nêu vai trò của bài toán trong hệ thống** (`s01-11`). "Chỉ mục tìm kiếm" không phải phép đếm, và `BlockMatrix.multiply` là tên API chứ không phải việc tính.
6. **Thừa số ở `s01-05` không có nhãn, câu hỏi trung tâm lủng củng và mất vế "đúng"** (`s01-05`).

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ đảm nhận bước 1–3 (bài toán, ví dụ, ứng dụng) cho ba bài toán, nên bước 4–9 không áp dụng. Các chỗ lệch:

| # | Trang | Lệch so với trình tự | Mức |
|---|---|---|---|
| L1 | `s01-08`, `s01-09`, `s01-10` | **Bước 1 thiếu một thành phần:** bài toán không có giới hạn tài nguyên. Định nghĩa 02.3–02.5 của ghi chú đều có giới hạn, và Bài 01 (Đ 01.1) coi giới hạn là một phần của bài toán. | Cao |
| L2 | `s01-11` | **Bước 3 tách khỏi bước 1–2 của từng bài toán.** Ứng dụng đếm từ đứng sau hai bài toán khác. Trình tự đúng là bài toán → ví dụ → ứng dụng cho mỗi bài toán. Bảng gộp được chấp nhận nếu nó cũng là trang tổng hợp ba bài toán (đề xuất ở `s01-11`), không chỉ là phần phụ lục. | Trung bình |
| L3 | `s01-11` | **Bước 3 không nêu vai trò của thuật toán trong hệ thống.** Cột "Việc tính" ghi quy mô hoặc tên API, không nói hệ thống dùng phép tính đó làm gì: PageRank lặp $y=Av$; Zeitgeist đếm truy vấn theo khóa; MLlib gửi khối con tới khối kết quả. | Trung bình |
| L4 | `s01-05` | **Ví dụ đi trước bài toán.** Câu hỏi nói "tổng theo từ, theo ô của tích ma trận" khi chưa trang nào nêu hai bài toán này. Đây là trang "vấn đề trung tâm" theo NT11 nên được phép đứng trước, nhưng lời câu hỏi không được giả định bài toán đã biết. | Thấp |
| L5 | `s01-02`, `s01-07` | **Thước đo đặt trước đối tượng được đo.** $I$, $H$ định nghĩa qua "tác vụ Map/Reduce" chưa có. Ký hiệu $m$, $r$ ở `s01-02` cũng chưa có nghĩa. Bước 1 "mô hình" chưa nói công việc gồm hai đợt tác vụ nối tiếp. | Trung bình |
| L6 | `s01-07` | Công thức trung tâm không có dòng thay số trên trang (dòng thay số dời sang `s02-09`). | Trung bình |
| L7 | `s01-10` | Câu hỏi về $b_{21}$ thực chất là **bước 4 (tính chất)** của bài toán 3, nằm trên trang bước 2. Có thể giữ làm câu mồi, với điều kiện `s06-01` nhắc lại kết quả này chứ không đặt lại từ đầu, và lời giải phải nói rõ là "góp vào $N$ ô". | Thấp |
| L8 | cuối mạch | **Bước 10:** mạch không có trang bài tập. §1 của ghi chú không có bài tập cuối mục, nên chấp nhận được. Nhưng câu tự kiểm tra 1 của ghi chú ("khối trên đĩa của chính máy có tính không?") chưa được dùng, mà nó lại đúng là chỗ sinh viên hiểu sai về $C$. | Thấp |
| L9 | `s01-02` | Mục "Mục đích" ghi "nhắc bốn kết quả Bài 01" nhưng mặt trang chỉ có hai dòng "Nhắc lại:" và một dòng ký hiệu. | Thấp |
| L10 | §3 storyboard chung | Bảng ký hiệu ghi $c_i(w)$ xuất hiện lần đầu ở `s04-01`, trong khi `s01-08` đã dùng $c_i(w)$. | Thấp |

**Ứng dụng nêu một lần cho mỗi bài toán:** đạt, chỉ có bảng `s01-11`. Những chỗ dùng lại sau đó (`s05-01` dùng $N\approx10^{12}$; `CoordinateMatrix` ở `s04-05`; `aggregateByKey` ở `s03-08`) là liên kết hoặc điểm cài đặt, không phải nêu lại ứng dụng.

---

## 4. Đề xuất theo trang

Nguyên tắc chung: giữ đúng 11 trang và thêm hai hình bằng cách đổi loại trang (trần 30), không thêm trang. Mục tiêu là để mỗi bài toán có một câu tương đương "không máy nào tự có…" và một giới hạn ghi trên mặt trang.

### `s01-02`: Tiên quyết và quy ước
- Thay dòng "**Ký hiệu:** $m$ tác vụ Map, $r$ tác vụ Reduce, $n$ bản ghi" bằng "**Nhắc lại:** máy hỏng hằng ngày; dữ liệu mạng là một chi phí riêng." Dòng này nối với bản sao ở `s01-06` và chi phí ở `s01-07`.
- $n$ đã được định nghĩa tại chỗ ở `s01-09`. $m$, $r$ chuyển sang trang đầu dùng chúng ở mạch 2 (`s02-02` hoặc listing `s02-04`).
- Sửa "Mục đích" cho khớp với mặt trang (L9). Số đếm vẫn ≈ 36, không đổi.

### `s01-05`: Vấn đề trung tâm (thêm hình, trang trở thành trang có hình, trần 30)
- **Hình đề xuất `doc-kho-web-slide.svg`:**
  - *Trái:* một máy với một đĩa ghi "400 TB", dưới có thanh thời gian dài ghi "132 ngày".
  - *Phải:* lưới máy nhỏ ghi "× 1 000", mỗi máy một đĩa riêng ghi "400 GB" và một mũi tên ngắn "đọc tại chỗ"; dưới có thanh thời gian ngắn ghi "3,2 giờ". Hai thanh dùng chung một trục, có thể cắt trục để vẫn thấy được thanh ngắn.
  - *Dưới cùng (ý mở cho câu hỏi):* ba máy cùng gửi mũi tên nét đứt về một hộp "chó: ?", nhãn mũi tên "qua mạng".
  - Mọi nhãn ≤ 5 âm tiết.
- **Công thức:** gắn nhãn thừa số bằng `\underbrace` như trang `s01-07`, chẳng hạn $\underbrace{2\cdot10^{10}}_{(1)}\cdot\underbrace{2\cdot10^{4}}_{(2)}$ với chú giải "(1) số trang; (2) byte mỗi trang". Thêm $4\cdot10^{14}/10^3=4\cdot10^{11}$ ở đầu dòng 3 và "$/86\,400\approx132$" ở cuối dòng 2 (công thức hiển thị không tính vào số đếm).
- **Câu hỏi viết lại** (giữ vế "đúng" của câu hỏi trung tâm, không giả định bài toán đã biết): "**Câu hỏi:** mỗi tổng có số hạng nằm ở nhiều máy: tính đúng thế nào, chuyển ít dữ liệu qua mạng nhất?"
- Bỏ dòng chữ "Ví dụ." lặp lại các con số, vì hình và công thức đã có. Số đếm ước ≈ 28.
- Tùy chọn: ba fragment lần lượt hiện một máy, 1 000 máy, rồi câu hỏi. NT-DSFA-16 (c) cho phép fragment ở mạch mở đầu, nhưng sẽ thêm một ngoại lệ `STRUCT` ở mục 11.

### `s01-06`: Cụm máy và hệ thống tệp phân tán
- Đổi khẳng định thành "**Mất máy 1 hay cả tủ 1, hai khối vẫn còn.**" Hình đã đặt khối A ở máy 1, 3, 4 và khối B ở máy 1, 2, 3, nên khẳng định mới dùng được đúng vai trò của tủ.
- Thêm vào hình một nhãn ≤ 5 âm tiết "đọc một bản", gắn vào một bản sao của khối A, để chuẩn bị phản ví dụ "đọc hai bản sao" ở mạch 2.
- Để giữ ≤ 30, rút dòng "Cụm máy…" thành "Cụm máy (computing cluster): nút xếp theo tủ (rack)."

### `s01-07`: Chi phí truyền thông (thêm hình, trần 30)
- **Định nghĩa trên mặt trang:** "**Định nghĩa.** Tác vụ (task): việc giao cho một máy; chi phí truyền thông (communication cost): kích thước đầu vào của nó."
- **Hình đề xuất `chi-phi-i-h-slide.svg`:**
  - ba hộp "đợt 1 (Map)", mỗi hộp nhận mũi tên từ một khối đĩa nằm ngay dưới nó;
  - mũi tên mạng sang hai hộp "đợt 2 (Reduce)", rồi một mũi tên xám "đầu ra" có dấu gạch và nhãn "không tính";
  - nhóm mũi tên vào đợt 1 tô `\tA` với nhãn "$I$", nhóm vào đợt 2 tô `\tB` với nhãn "$H$". Màu được phép vì hình là biểu diễn thứ hai của $I$, $H$ (NT32), và luôn đi kèm nhãn chữ.

  Hình trả lời luôn câu "tác vụ Map/Reduce là gì" ở mức hộp đen; mạch 2 mới mở hộp.
- **Dòng thay số bằng kho web**, không chạy trước ví dụ hai văn bản của `s02-06`: "Kho web: $\tA I\ge4\cdot10^{14}$ B với mọi cách làm; $\tB H$ do thiết kế quyết định." Câu này cho sinh viên thấy vì sao cả bài xoay quanh $H$ (và $I$ ở mạch 4–5).
- **Thay dòng "Trực quan."** bằng "**Nhận xét.** Khối trên đĩa của chính máy vẫn tính: đĩa vào bộ nhớ." Dòng này dùng câu tự kiểm tra 1 của ghi chú (L8).
- Nếu NT31 bắt buộc chú giải bằng chữ, giữ `.formula-legend` và rút nhãn trong hình còn "$I$", "$H$". Số đếm ước ≈ 30.

### `s01-08`: Bài toán 1, đếm từ
- Thêm "**Giới hạn:** kho lớn hơn đĩa một máy; đo bằng $C$ và thời gian thực."
- Định nghĩa tại chỗ "$c_i(w)$: số lần $w$ trong $d_i$" và sửa bảng ký hiệu §3 (L10).
- **Sửa hình `hai-van-ban-slide.svg`:**
  - nhãn đếm cục bộ ghi thành "$c_1$(chó) = 1" và "$c_2$(chó) = 1";
  - hai mũi tên từ hai máy vào hộp "tổng" mang nhãn "qua mạng";
  - hộp "tổng" ghi "$c$(chó) = 1 + 1 = 2".

  Như vậy mỗi thành phần của $\sum_i c_i(w)$ có một chỗ trên hình.
- Số đếm ước ≈ 30. Phần ứng dụng giữ ở `s01-11` (xem dưới).

### `s01-09`: Bài toán 2, nhân ma trận–véc-tơ (thêm hình, trần 30)
- **Hình đề xuất `ma-tran-nhieu-may-slide.svg`:**
  - ma trận $4\times4$ của ví dụ, bốn khối con $2\times2$ tô nền nhạt bốn kiểu và ghi "máy 1"…"máy 4", đúng cách chia của `s04-04`;
  - hàng 4 viền đậm, bốn số hạng $1\cdot1$, $1\cdot2$ (máy 3) và $0\cdot3$, $2\cdot4$ (máy 4) kéo về hộp "$y_4=11$";
  - $v$ vẽ cạnh ma trận, mũi tên nét đứt từ $v$ tới cả bốn máy, nhãn "cần $v_j$".

  Chỉ hiện các số hạng, không hiện tổng bộ phận 3 và 8, để không chạy trước kết quả Combine của trang chạy tay `s04-04`.
- **Khẳng định:** "Hàng 4 nằm ở hai máy; máy nào cũng cần $v$." Câu này cho bài toán 2 dạng chung giống `s01-08` và mở sẵn hai vấn đề của mạch 4 (chọn khóa) và mạch 5 (giữ $v$).
- Thay "lưu cả số 0, $n=16$" bằng "Ma trận thưa chỉ lưu số khác 0; ví dụ lưu đủ, $n=16$."
- Thêm "**Giới hạn:** bộ nhớ một tác vụ nhỏ hơn nhiều so với $A$."
- Ma trận và các dòng $y_i$ chuyển thành công thức hiển thị (không tính vào số đếm) hoặc nằm trong hình. Số đếm ước ≈ 28.

### `s01-10`: Bài toán 3, nhân hai ma trận (đang ≈ 39/40)
- Lời giải ở fragment 1 chuyển phần lớn sang **công thức hiển thị** (không tính vào số đếm): $(AB)_{11}=1\cdot5+2\cdot\boxed{7}=19$ và $(AB)_{21}=3\cdot5+4\cdot\boxed{7}=43$. Dòng chữ chỉ còn "**Lời giải:** (B); mỗi phần tử góp vào $N=2$ ô, ở $y=Av$ chỉ một."

  Đây là chỗ ví dụ nối với công thức rõ nhất của mạch: con số 7 hiện ngay trong hai tổng.
- Thêm "**Giới hạn:** bộ nhớ mỗi tác vụ; $N^2$ ô ở nhiều máy." Chỗ trống lấy từ việc rút gọn dòng "Đầu vào".
- Câu hỏi nhiều lựa chọn giữ nguyên, vì phương án nhiễu đã có lý do (dòng "Hiểu nhầm").

### `s01-11`: đổi thành trang tổng hợp "So sánh ba bài toán và ứng dụng"
Tiêu đề khớp `cap60`, nên trần là 60. Số trang không đổi.

| Bài toán | Đầu ra là tổng | Số hạng nằm ở | Một bản ghi góp vào | Hệ thống dùng làm gì |
|---|---|---|---|---|
| đếm từ | $c(w)$ | mọi văn bản chứa $w$ | 1 tổng | Google: đếm truy vấn phổ biến; lập chỉ mục 20 TB bằng 5–10 công việc |
| $y=Av$ | $y_i$ | các bản ghi hàng $i$ | 1 tổng | PageRank lặp $y=Av$, $N$ cỡ $10^{12}$, 10–15 số khác 0 mỗi hàng |
| $AB$ | $(AB)_{ik}$ | hàng $i$ của $A$, cột $k$ của $B$ | $N$ tổng | Spark MLlib: gửi khối con tới các khối kết quả cần nó |

- Dưới bảng đặt dòng khẳng định "Ba bài toán: mỗi đầu ra là một tổng có số hạng ở nhiều máy." Đây là câu then chốt của ghi chú §1 (chỉ đặt một lần, tránh `NOTECOPY` bằng cách diễn đạt lại).
- Trang này sửa L2 và L3 và lấp chỗ thiếu số 1 ở mục 2: sinh viên rời mạch 1 với một sơ đồ chung, kèm một khác biệt (góp vào 1 tổng hay $N$ tổng) dẫn thẳng sang mạch 6.
- Nguồn của từng hàng đặt ở ghi chú diễn giả: DG04 §2.3, §6, §6.1; MMDS §2.3.1 tr. 31; `BlockMatrix.scala`.

### Ngân sách trang (NT-DSFA-16)
Mạch 1 vẫn 11 trang, phần giảng vẫn 72/72.

| Thay đổi | Trang được gộp hay bỏ để bù |
|---|---|
| Thêm hình ở `s01-05`, `s01-07`, `s01-09` | Không thêm trang; ba trang chữ đổi thành trang có hình, chữ rút xuống ≤ 30. |
| `s01-11` thành trang so sánh và ứng dụng | Thay tại chỗ, nội dung bảng ứng dụng cũ gộp vào bảng mới. |
| Câu tự kiểm tra 1 của ghi chú | Gộp vào `s01-07` dưới dạng "Nhận xét.", không có trang bài tập riêng. |

Hình mới nâng tổng số hình mới của bài từ 14 lên 16 (`doc-kho-web-slide.svg`, `chi-phi-i-h-slide.svg`, `ma-tran-nhieu-may-slide.svg`; `hai-van-ban-slide.svg` chỉ sửa nhãn). Ngân sách trang không đổi.

---

## 5. Sau khi sửa, sinh viên kể lại được gì

- **Ý đồ:** dữ liệu quá lớn cho một máy, nên mỗi máy đọc phần của mình tại chỗ (`s01-05`). Ba bài toán đều cần những tổng có số hạng ở nhiều máy, nên phải chuyển dữ liệu qua mạng. Câu hỏi là làm sao tính đúng mà chuyển ít nhất (`s01-05`, `s01-11`).
- **Thước đo:** $I$ là lượng dữ liệu đợt 1 đọc vào, kể cả đọc tại chỗ; $H$ là lượng đợt 2 nhận qua mạng; đầu ra không tính. Với kho web, $I$ cố định ở 400 TB, còn $H$ do thiết kế quyết định (`s01-07`).
- **Ba bài toán:** mỗi bài có giới hạn và có một hình hoặc phép thay số cho thấy "không máy nào tự có" (chó 1 + 1; hàng 4 ở hai máy; số 7 nằm trong hai ô). Khác biệt "góp vào 1 hay $N$ tổng" đã sẵn để mở mạch 6.

---

## 6. Chấm điểm

Điểm chấm trên storyboard hiện tại, chưa kể các đề xuất. "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9, vì mục 1 có nhiều chỗ "không rút ra được từ trang chiếu" (`s01-02`, `s01-05`, `s01-06`, `s01-07`, `s01-09`, `s01-10`, `s01-11`).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6 |

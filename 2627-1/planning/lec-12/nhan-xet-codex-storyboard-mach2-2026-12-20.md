# Nhận xét của Codex: storyboard mạch 2 "— Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Mô hình chi phí I/O và phép chọn", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 12 — Mạch 2
## Mô hình chi phí I/O và phép chọn

## 1. Kể lại như sinh viên

*Ở phần này, em chỉ đọc mục “Mặt trang” và mô tả hình dự kiến, kể cả mô tả chi tiết hai hình trong mục 5 của `storyboard-chung.md`. Em chưa dùng phần “Chức năng”, “Công thức trung tâm”, ghi chú diễn giả hay nội dung nguồn để bổ sung kiến thức còn thiếu.*

### 1.1. Ý đồ của mạch

Em hiểu rằng khi tìm một bản ghi trên đĩa, đọc ít khối hơn chưa chắc đã nhanh hơn, vì còn phải tính thời gian định vị. Phần này bắt đầu bằng việc so sánh hai cách đọc cùng 400 khối, sau đó thử quét và tìm nhị phân trên bảng giảng viên, rồi xem tìm nhị phân còn những hạn chế gì. Tuy nhiên, vì sao bài toán này được gọi là *phép chọn* và cuối cùng cần cải thiện điều gì để phục vụ truy vấn thực tế thì **không rút ra được từ trang chiếu** (`lec12-s02-00`, `lec12-s02-07`).

### 1.2. Các phương pháp và thuật toán

#### Đọc tuần tự và đọc rải rác — `lec12-s02-03`

**Ý tưởng.** Cùng một lượng dữ liệu, cách bố trí các khối trên đĩa ảnh hưởng rất lớn đến thời gian đọc.

Em nhìn thấy hai thanh thời gian cùng biểu diễn 400 khối.

- Khi các khối liền nhau, đọc hết mất 44 ms.
- Khi các khối rải rác, đọc hết mất 1 640 ms.
- Phần thời gian truyền giống nhau, phần định vị khác nhau rất nhiều.

Em hiểu rằng đọc các khối liền nhau có lợi vì giảm được thời gian định vị. Nhưng đầu đọc thực hiện những thao tác nào, tại sao trường hợp đầu chỉ cần định vị một lần và trường hợp sau cần định vị 400 lần thì **không rút ra được từ trang chiếu** (`lec12-s02-03`).

#### Quét tuyến tính — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Đọc lần lượt các khối từ đầu tệp để tìm bản ghi cần lấy.

Em có thể kể lại ví dụ như sau.

1. Đưa đầu đọc tới khối đầu tiên.
2. Đọc lần lượt khối 1, khối 2, khối 3 và khối 4.
3. Đối chiếu các mã trong những khối đã đọc với mã cần tìm.
4. Gặp mã 76766 ở khối 4.

Cách này tìm được bản ghi vì đi qua toàn bộ những nơi bản ghi có thể nằm. Nó tận dụng được lợi thế của việc đọc liền nhau ở trang trước.

Tuy nhiên, nếu gặp mã cần tìm ngay ở khối 2 thì có được dừng không, nếu nhiều bản ghi cùng thỏa điều kiện thì phải làm gì, và nếu không tìm thấy thì trả về gì, em **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`).

#### Tìm nhị phân trên khối — `lec12-s02-04`, `lec12-s02-05`

**Ý tưởng.** Vì các mã đã được sắp xếp, có thể đọc một khối ở giữa để loại bỏ những khối chắc chắn không chứa mã cần tìm.

Em lần theo bảng như sau.

1. Ban đầu có bốn khối có thể chứa mã 76766.
2. Đọc khối 2. Mã lớn nhất ở đây là 33456, vẫn nhỏ hơn mã cần tìm. Em bỏ qua hai khối đầu.
3. Còn khối 3 và khối 4. Đọc khối 3. Mã lớn nhất là 76543, vẫn chưa đủ lớn.
4. Chỉ còn khối 4. Đọc khối này và tìm thấy 76766.

Cách này hoạt động vì các mã được xếp tăng dần. Khi mã cuối của một khối còn nhỏ hơn mã cần tìm, các khối trước đó cũng không thể chứa kết quả.

So với quét, em đã tránh đọc khối 1. Tuy nhiên, em phải trả thời gian định vị cho từng khối được đọc nên cuối cùng lại chậm hơn.

Có bốn điều em chưa tự giải thích được.

- Vì sao chọn khối 2 làm khối giữa khi có bốn khối?
- Nếu mã cần tìm nhỏ hơn mã đầu của khối giữa thì tiếp tục thế nào?
- Nếu mã nằm giữa mã đầu và mã cuối nhưng không có trong khối đó thì sao?
- Các khối 2, 3, 4 nằm cạnh nhau, vì sao đường tìm nhị phân lại cần ba lần định vị?

Các quy tắc này **không rút ra được từ trang chiếu** (`lec12-s02-04`, `lec12-s02-05`, `lec12-s02-06`).

### 1.3. Các công thức và cách sử dụng kết quả

#### Chi phí đọc dữ liệu — `lec12-s02-00`, `lec12-s02-03`

Em hiểu thời gian đọc gồm hai phần, một phần để truyền dữ liệu và một phần để định vị.

Từ hai thanh thời gian, em có thể so sánh và kết luận rằng đọc rải rác chậm hơn khoảng 37 lần mặc dù số khối bằng nhau.

Tuy nhiên, `lec12-s02-03` không có mục “Mặt trang” riêng. Chỉ nhìn hình, em chưa thể xác định đầy đủ ý nghĩa của \(b,S,t_T,t_S\), cách kết hợp chúng và cách tính ra hai kết quả 44 ms và 1 640 ms. Những nội dung này **không rút ra được từ trang chiếu** theo phạm vi đọc đã đặt ra.

#### Số khối của bảng — `lec12-s02-04`

\(b_r=4\) nghĩa là bảng giảng viên được lưu trong bốn khối. Em dùng con số này để xác định có bao nhiêu khối cần xem xét và đếm số khối mỗi cách đã đọc.

#### Chi phí của ví dụ tìm mã 76766 — `lec12-s02-05`

**Quét tuyến tính**

\[
4\cdot0{,}1+1\cdot4=4{,}4\ \text{ms}
\]

- Số 4 đầu tiên là bốn khối phải truyền.
- Mỗi khối mất 0,1 ms để truyền.
- Số 1 là một lần định vị.
- Số 4 cuối cùng là thời gian tính bằng mili giây của lần định vị đó.

Em cộng thời gian truyền với thời gian định vị để biết tổng thời gian quét.

**Tìm nhị phân**

\[
3\cdot(4+0{,}1)=12{,}3\ \text{ms}
\]

- Số 3 là ba vòng đọc khối trong bảng.
- Mỗi vòng mất 4 ms định vị và 0,1 ms truyền.
- Em nhân chi phí một vòng với số vòng rồi so sánh kết quả với quét.

Em kết luận quét nhanh hơn. Tìm nhị phân tiết kiệm được một lần truyền nhưng phải trả thêm hai lần định vị.

Đây là phần em tự kể lại được rõ nhất.

#### Chi phí tổng quát — `lec12-s02-06`

Em biết tệp có \(b_r\) khối liền nhau, xếp theo khóa, và mỗi vòng tìm nhị phân phải trả một lần định vị.

Từ ví dụ trước, em có thể đoán rằng quét phải trả một lần định vị và thời gian truyền tất cả các khối, còn tìm nhị phân phải tính chi phí theo số vòng.

Tuy nhiên, mục “Mặt trang” chỉ ghi “bảng” và “hai dòng thay số”, không ghi nội dung cụ thể. Cách tính số vòng từ số khối, ý nghĩa phép lấy phần nguyên, vì sao phải cộng thêm một và đây là chi phí chính xác hay chi phí tối đa đều **không rút ra được từ trang chiếu** (`lec12-s02-06`).

#### Kết quả trên bảng `takes` — `lec12-s02-07`

Em có thể kiểm tra rằng chín lần đọc, mỗi lần mất 4,1 ms, sẽ cho kết quả 36,9 ms.

Nhưng vì sao lại là chín lần, bảng `takes` có bao nhiêu khối, cách này nhanh hơn quét bao nhiêu và vì sao 36,9 ms vẫn là một hạn chế thì **không rút ra được từ trang chiếu** (`lec12-s02-06`, `lec12-s02-07`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu nội dung nguồn

**Mạch có một ví dụ phản trực giác rất tốt, nhưng sinh viên hiện dễ nhớ kết quả hơn là tự dựng lại cách tính và cách thuật toán vận hành.**

Điểm đáng giữ nhất là cặp `lec12-s02-04` và `lec12-s02-05`. Sinh viên được dự đoán trước khi thấy lời giải, rồi phát hiện một điều trái với trực giác quen thuộc từ môn Cấu trúc dữ liệu và giải thuật. Tìm nhị phân đọc ít hơn nhưng lại chạy chậm hơn.

Có ba khoảng trống cần ưu tiên khắc phục.

1. **`lec12-s02-03` đến `lec12-s02-05` — Chưa nhìn thấy cơ chế phát sinh chi phí.** Sinh viên thấy các con số và mũi tên, nhưng chưa chắc hiểu vì sao một mũi tên được tính là một lần định vị.
2. **`lec12-s02-05` đến `lec12-s02-06` — Chưa nhìn thấy quá trình tổng quát hóa.** Ba hàng của bảng vết chuyển thẳng thành công thức logarithm mà thiếu bước biểu diễn số khối còn lại sau mỗi vòng.
3. **`lec12-s02-06` đến `lec12-s02-07` — Chưa khai thác hết sự đảo chiều của kết quả.** Trên bốn khối, quét thắng. Trên 400 khối, tìm nhị phân thắng. Đây là phát hiện quan trọng thứ hai của mạch nhưng hiện chưa được nhấn mạnh tương xứng.

Cần phân biệt hai loại thiếu sót. Công thức của `lec12-s02-03` và bảng chi phí của `lec12-s02-06` thực tế đã được soạn trong mục “Công thức trung tâm”. Vì vậy, phần thiếu trong lần đọc đầu có thể khắc phục bằng cách xác định rõ nội dung nào sẽ thực sự xuất hiện trên trang. Riêng việc giải thích cách thu hẹp phạm vi tìm kiếm, cách đếm số vòng và cơ chế định vị vẫn cần bổ sung ngay cả khi đã dựng đầy đủ các công thức dự kiến.

## 3. Đề xuất cụ thể theo từng trang

### `lec12-s02-00` — Mở bằng một câu hỏi có thể kiểm chứng

**Vấn đề.** Dòng dẫn hiện tại phát biểu luôn mô hình tính thời gian. Sinh viên chưa có lý do để quan tâm đến hai đại lượng cần đếm.

Trong `storyboard-chung.md`, tình huống 100 truy vấn mỗi giây đã được chuyển lên `lec12-s01-05`. Quyết định gộp này hợp lý, nhưng trang mở mạch vẫn cần gợi lại vấn đề bằng một câu hỏi.

**Đề xuất thay dòng dẫn**

> Tìm một giảng viên theo mã. Đọc ít khối hơn có chắc tìm nhanh hơn?

Có thể giữ các từ khóa hiện tại ở dưới.

Ở `lec12-s02-04`, bổ sung một định nghĩa ngắn cho phép chọn.

> Phép chọn lấy các bản ghi thỏa điều kiện.

Sau đó dùng điều kiện `ID = 76766` làm ví dụ cụ thể. Sinh viên sẽ hiểu thuật toán đang thực hiện một phép toán trên dữ liệu và biết kết quả cần trả về là gì.

### `lec12-s02-03` — Cho sinh viên nhìn thấy một lần định vị

**Vấn đề.** Hai thanh 44 ms và 1 640 ms biểu diễn tốt độ chênh lệch nhưng khó giải thích nguồn gốc của nó.

Nếu vẽ đúng cùng tỉ lệ, thanh 44 ms chỉ dài khoảng 2,7% thanh 1 640 ms. Phần định vị 4 ms của thanh ngắn gần như biến mất khi trình chiếu. Việc tô hai màu chưa đủ để sinh viên nhận ra thành phần nào thay đổi.

**Đề xuất hình**

Chia hình thành hai hàng, mỗi hàng có một sơ đồ vị trí khối và một thanh thời gian.

- **Hàng trên — Đọc liền nhau.** Vẽ một dải khối nằm sát nhau, đánh số 1, 2, 3, …, 400. Một mũi tên xanh đưa đầu đọc tới khối đầu, một nét cam chạy liên tục qua dải khối. Ghi “1 lần định vị”, “400 lần truyền”.
- **Hàng dưới — Đọc rải rác.** Vẽ các khối cần đọc xen giữa những khối màu xám. Mỗi khối được đọc có một mũi tên xanh riêng. Ghi “400 lần định vị”, “400 lần truyền”.
- Giữ hai thanh thời gian cùng tỉ lệ. Dùng đường chú dẫn bên ngoài để ghi rõ 40 ms truyền ở cả hai thanh, 4 ms và 1 600 ms định vị tương ứng.

Đặt công thức đã có trong storyboard ngay dưới hình.

\[
\underbrace{b\,t_T}_{\text{truyền khối}}
+
\underbrace{S\,t_S}_{\text{định vị}}
\]

Gắn trực tiếp đơn giá với hai loại thao tác.

- Truyền một khối mất 0,1 ms.
- Định vị một lần mất 4 ms.

**Câu chốt nên giữ**

> Một lần định vị tốn bằng 40 lần truyền khối.

Đây là kiến thức sinh viên cần mang sang trang dự đoán tiếp theo. Hình nên cho phép sinh viên tự đếm số lần trước khi nhìn phép tính.

### `lec12-s02-04` — Làm rõ dữ kiện của câu hỏi dự đoán

**Vấn đề thứ nhất.** Mã 76766 xuất hiện trong tiêu đề storyboard nhưng chưa được ghi rõ trong nội dung “Mặt trang”. Nếu tiêu đề trang được rút gọn khi dựng, sinh viên sẽ thiếu mục tiêu tìm kiếm.

**Vấn đề thứ hai.** Hình dự kiến cho thấy tìm nhị phân đọc khối 2, 3, 4 liên tiếp về mặt vị trí. Một sinh viên vừa học `lec12-s02-03` hoàn toàn có lý khi hỏi tại sao ba khối này lại không được đọc tuần tự với một lần định vị.

Đây là điểm dễ gây hiểu nhầm nhất của cả mạch.

**Đề xuất hình**

Giữ nguyên bốn khối và đủ 12 mã từ Ví dụ 12.4.

- Khối 1 chứa 10101, 12121, 15151.
- Khối 2 chứa 22222, 32343, 33456.
- Khối 3 chứa 45565, 58583, 76543.
- Khối 4 chứa 76766, 83821, 98345.

Phía trên hình đặt nhãn **Tìm ID = 76766**.

Bên dưới có hai đường đọc.

- Đường quét có một mũi tên định vị và một đường truyền liên tục qua bốn khối.
- Đường tìm nhị phân có ba mũi tên định vị riêng biệt, đánh số vòng 1, 2, 3. Giữa các vòng có dấu ngắt kèm nhãn “so sánh”.

Giữ nguyên việc không ghi thời gian trên hình để sinh viên còn có thể dự đoán.

**Đề xuất câu hỏi**

> Cùng tìm mã 76766, cách nào đọc xong trước?

Các lựa chọn nên cân đối về cách diễn đạt.

1. Tìm nhị phân.
2. Quét tuyến tính.
3. Hai cách bằng nhau.

Phần “đọc ít khối hơn” hiện chỉ đi cùng phương án thứ nhất. Nên để sinh viên tự đưa ra lý do khi chọn, qua đó giảng viên có thể biết sinh viên đang đếm số khối hay đã đếm cả số lần định vị.

### `lec12-s02-05` — Biến bảng vết thành quá trình loại trừ

**Vấn đề.** Bảng hiện tại có đủ số liệu để kiểm tra một lần chạy, nhưng người học phải đồng thời hiểu `lo`, `hi`, `mid`, khoảng khóa và phép cập nhật. Ý tưởng quan trọng nhất là loại bỏ những khối chắc chắn không chứa kết quả lại chưa có biểu diễn trực quan.

**Đề xuất hình thay cho một phần bảng vết**

Vẽ ba hàng, mỗi hàng đều có bốn ô khối nằm thẳng cột với hàng trên.

- **Vòng 1.** Bốn khối còn khả năng chứa kết quả. Viền đậm khối 2, ghi mã cuối 33456. Gạch mờ khối 1 và 2 sau khi so sánh.
- **Vòng 2.** Hai khối đầu đã mờ. Viền đậm khối 3, ghi mã cuối 76543. Gạch mờ tiếp khối 3.
- **Vòng 3.** Chỉ khối 4 còn sáng. Khoanh mã 76766 và ghi “tìm thấy”.

Đặt số khối còn lại trước mỗi vòng ở mép phải tương ứng là **4, 2, 1**. Các con số này sẽ được dùng tiếp ở `lec12-s02-06`.

Nên giữ một câu giải thích tính đúng ngay trên mặt trang.

> Mọi khối bị loại đều có mã nhỏ hơn 76766.

Câu này giúp sinh viên hiểu lý do được phép bỏ qua dữ liệu chưa đọc.

**Đề xuất trình bày chi phí**

Viết hai dòng theo cùng thứ tự thành phần để dễ so sánh.

\[
\begin{aligned}
T_{\text{quét}}
&=4\cdot0{,}1+1\cdot4=4{,}4\ \text{ms}\\
T_{\text{nhị phân}}
&=3\cdot0{,}1+3\cdot4=12{,}3\ \text{ms}
\end{aligned}
\]

Giữ màu cam cho truyền và xanh cho định vị như `lec12-s02-03`.

**Câu chốt đề xuất**

> Bớt một lần truyền tiết kiệm 0,1 ms. Thêm hai lần định vị tốn 8 ms.

Đây là cách giải thích trực tiếp vì sao tìm nhị phân chậm hơn 7,9 ms. Sinh viên có thể tự kiểm chứng bằng phép trừ rất đơn giản.

**Lưu ý về tính chính xác của mô hình.** Cần ghi rõ ở `lec12-s02-05` hoặc `lec12-s02-06` rằng bài đang tính mỗi vòng tìm nhị phân như một lượt đọc độc lập, chịu đủ chi phí định vị. Việc các khối tình cờ kề nhau trong ví dụ không tự nó chứng minh rằng thiết bị luôn phải định vị lại. Đây là giả thiết tính chi phí của bài, và sinh viên cần biết mình đang áp dụng giả thiết ấy.

### Sau `lec12-s02-05` — Nên có một trang ngắn về quy tắc tìm kiếm

Storyboard chung cho biết tìm nhị phân đã được học ở môn Cấu trúc dữ liệu và giải thuật nên không cần trình bày lại toàn bộ giả mã. Tuy nhiên, tìm nhị phân **trên khối** có một khác biệt đáng kể. Một lần đọc cho cả một khoảng khóa, trong đó có thể thiếu những giá trị nằm giữa hai đầu.

Đề xuất dùng một trong hai trang dự phòng của bài, với mã mới `lec12-s02-05a`.

**Tiêu đề đề xuất**

> Đọc khối giữa rồi giữ lại những khối nào?

**Hình đề xuất**

Phóng to khối 2 chứa ba mã 22222, 32343, 33456. Hai bên là các khối có mã nhỏ hơn và lớn hơn. Bên dưới vẽ ba tình huống độc lập.

- Tìm **12121**. Mã nhỏ hơn mã đầu, giữ phía trái.
- Tìm **32343**. Mã thuộc khoảng của khối giữa, kiểm tra trong khối và tìm thấy.
- Tìm **76766**. Mã lớn hơn mã cuối, giữ phía phải.

Thêm một tình huống nhỏ ngay trong khối giữa, đánh dấu vị trí trống giữa 22222 và 32343.

> Tìm 32222. Thuộc khoảng nhưng không có trong khối.

Mã 32222 được chủ ý chọn để chuẩn bị cho ví dụ khối tràn ở `lec12-s02-07`.

**Câu cần để sinh viên nhớ**

> Nếu bản ghi tồn tại, nó vẫn nằm trong các khối được giữ lại.

Đây là bất biến của Mệnh đề 12.7 được diễn đạt bằng lời. Khi không còn khối nào, có thể kết luận không tìm thấy.

Trang này vừa giải thích cách thuật toán chạy, vừa cho trực giác về tính đúng mà không cần thêm một trang chứng minh hình thức. Nếu giữ nguyên tổng số trang của mạch, có thể tích hợp ba hướng so sánh vào hình của `lec12-s02-05`, nhưng cần rút gọn bảng vết.

### `lec12-s02-06` — Làm cho logarithm xuất hiện từ việc đếm vòng

**Vấn đề.** Đây là trang có khoảng cách lớn nhất giữa ví dụ và toán học. Sinh viên vừa trải qua ba vòng tìm mã 76766, sau đó được đưa ngay công thức tổng quát và kết quả 9 vòng trên bảng 400 khối.

Công thức trong storyboard đúng theo Mệnh đề 12.7, nhưng cần làm rõ đây là **chi phí trường hợp xấu nhất**.

#### Bước 1. Nối lại ví dụ bốn khối

Đặt một dãy ô nhỏ biểu diễn số khối còn phải xét trước mỗi vòng.

- Bốn khối, còn hai khối, còn một khối.
- Có ba lần đọc khối giữa.

Sinh viên đã thấy chính ba trạng thái này nếu dựng hình như đề xuất ở `lec12-s02-05`.

#### Bước 2. Áp dụng cùng cách đếm cho 400 khối

**Hình đề xuất.** Một dãy chín ô có kích thước giảm dần, mỗi ô ghi số khối còn có thể chứa kết quả trước khi đọc khối giữa.

\[
400,\ 200,\ 100,\ 50,\ 25,\ 12,\ 6,\ 3,\ 1
\]

Đánh số vòng từ 1 đến 9 bên dưới. Ghi chú “trường hợp xấu nhất”.

Sinh viên có thể đếm được chín vòng mà chưa cần sử dụng máy tính hoặc logarithm.

#### Bước 3. Đưa ra công thức tổng quát

\[
T_{\text{quét,max}}=t_S+b_r\,t_T
\]

Quét phải định vị một lần rồi truyền tối đa toàn bộ \(b_r\) khối. Nếu tìm theo khóa chính và gặp bản ghi sớm, có thể dừng trước khi đọc hết tệp.

\[
T_{\text{nhị phân,max}}
=
\underbrace{(\lfloor\log_2 b_r\rfloor+1)}_{\text{số vòng tối đa}}
\underbrace{(t_S+t_T)}_{\text{chi phí một vòng}}
\]

Giải thích từng thành phần bằng chính dãy số vừa vẽ.

- Logarithm cơ số hai xuất hiện vì mỗi vòng giữ lại nhiều nhất khoảng một nửa số khối.
- Phần nguyên tương ứng với số lần thu hẹp trọn vẹn trước khi chỉ còn một khối.
- Cộng một vì vẫn phải đọc khối cuối cùng.
- Mỗi vòng trả một lần định vị và một lần truyền theo mô hình đang xét.

Với 400 khối, có thể kiểm tra thêm bằng \(256\le400<512\), tức là tám lần thu hẹp và tối đa chín lần đọc.

#### Bước 4. Làm nổi bật sự đảo chiều

Nên đặt hai kết quả cạnh nhau dưới dạng hai cặp thanh thời gian, có chung quy ước màu.

- **Bảng giảng viên, 4 khối.** Quét 4,4 ms, tìm nhị phân 12,3 ms.
- **Bảng đăng ký học `takes`, 400 khối.** Quét 44 ms, tìm nhị phân 36,9 ms.

Đánh dấu cách nhanh hơn ở mỗi cặp bằng dấu kiểm.

**Câu chốt đề xuất**

> Tệp lớn lên, số khối quét tăng nhanh hơn số vòng tìm nhị phân.

Đây là kết luận sinh viên cần nhớ sau khi học hai công thức. Nó giúp giải thích vì sao cùng một thuật toán có thể thua ở ví dụ trước và thắng ở ví dụ sau.

Về bố cục, nên ưu tiên dãy số khối còn lại và hai kết quả so sánh. Bảng chi phí hiện tại có thể thu gọn vì đã có quy ước màu và phép đếm ở hai trang trước.

### `lec12-s02-07` — Cho thấy thuật toán thất bại như thế nào

**Vấn đề.** Ba gạch đầu dòng hiện tại có mức độ khái quát khác nhau. Con số 36,9 ms là một kết quả hiệu năng, còn hai dòng sau là những giới hạn về điều kiện áp dụng. Tiêu đề “ba giới hạn” dễ khiến sinh viên nghĩ cả ba đều là trường hợp thuật toán không còn đúng.

Ngoài ra, `storyboard-chung.md` và Nhận xét 12.8 trong `ghi-chu.md` đều nêu **hai giới hạn**. Nên thống nhất cách gọi.

**Tiêu đề đề xuất**

> Tìm nhị phân nhanh hơn, nhưng đã đủ chưa?

#### Giới hạn về thời gian

Gợi lại tình huống của `lec12-s01-05`.

- Một truy vấn trong trường hợp xấu nhất mất 36,9 ms.
- Với 100 truy vấn như vậy mỗi giây, tổng thời gian đĩa cần tới 3 690 ms.

Có thể vẽ một thanh biểu diễn ngân sách 1 000 ms của một giây và một thanh dài gấp 3,69 lần biểu diễn nhu cầu, theo mô hình một đĩa phục vụ tuần tự của ví dụ.

Như vậy, sinh viên hiểu vì sao cải thiện từ 44 ms xuống 36,9 ms vẫn chưa giải quyết được tình huống mở đầu.

#### Giới hạn về thứ tự tìm kiếm

Dùng chính bảng giảng viên, ghi thêm tên bên dưới một số mã.

- Khối 1 có Mozart.
- Khối 2 có Einstein.
- Khối 3 có Katz.
- Khối 4 có Crick.

Đặt câu hỏi ngắn.

> Biết tên ở khối giữa, có loại được nửa bảng không?

Các tên không tăng dần theo thứ tự khối nên sinh viên nhìn thấy ngay lý do không thể loại một phía. Trong tình huống chưa có chỉ mục theo tên, phải quét để tìm đầy đủ kết quả.

#### Giới hạn khi xuất hiện khối tràn

Đây là chi tiết nên ưu tiên minh họa nhất trên `lec12-s02-07`.

**Hình đề xuất**

- Vẽ lại bốn khối cũ, làm nổi khối 2 chứa đủ 22222, 32343, 33456.
- Vẽ bản ghi mới 32222 ở phía trên, đánh dấu vị trí đúng của nó giữa 22222 và 32343.
- Vì khối 2 đầy, vẽ thêm một khối tràn ở cuối tệp chứa 32222.
- Vẽ đường tìm nhị phân dừng ở khối 2 với nhãn “không có”.
- Khoanh bản ghi 32222 ở khối tràn với nhãn “vẫn tồn tại”.

Sinh viên sẽ thấy trực tiếp điều kiện làm cho lập luận ở `lec12-s02-05a` mất hiệu lực. Trước khi chèn, kiểm tra khối 2 là đủ để kết luận. Sau khi chèn vào khối tràn, kết luận ấy có thể sai.

**Câu chuyển sang mạch 3**

> Có thể lưu riêng thông tin chỉ ra khối cần đọc không?

Câu hỏi này tạo động cơ tự nhiên cho chỉ mục có thứ tự ở `lec12-s03-01`.

## 4. Mạch dẫn dắt đề xuất sau khi chỉnh sửa

Có thể giữ nguyên ví dụ xuyên suốt và phần lớn cấu trúc hiện tại, chỉ bổ sung một trang nếu sử dụng phương án đầy đủ.

1. **`lec12-s02-00` — Đặt vấn đề.** Đọc ít khối hơn có chắc nhanh hơn?
2. **`lec12-s02-03` — Hiểu đơn giá.** Một lần định vị đắt bằng 40 lần truyền khối.
3. **`lec12-s02-04` — Dự đoán.** Trong hai đường đọc để tìm 76766, đường nào nhanh hơn?
4. **`lec12-s02-05` — Kiểm chứng.** Quét thắng vì tiết kiệm hai lần định vị.
5. **`lec12-s02-05a` — Hiểu thuật toán.** Đọc khối giữa, so với khoảng khóa, giữ lại phần nào và khi nào dừng?
6. **`lec12-s02-06` — Tổng quát hóa.** Từ số khối còn lại đến số vòng, từ số vòng đến thời gian. Trên 400 khối, kết quả đảo chiều.
7. **`lec12-s02-07` — Nhận ra giới hạn.** Tìm nhị phân vẫn tốn nhiều lần định vị và phụ thuộc vào thứ tự dữ liệu. Có cách nào đi thẳng tới khối cần đọc?

Nếu thêm `lec12-s02-05a`, tổng số trang phần giảng tăng từ 53 lên 54, vẫn nằm trong trần 55 trang của storyboard chung. Các hình đề xuất đều có thể dựng tĩnh, phù hợp quy ước không dùng fragment. Cần đếm lại lượng chữ khi dựng, đặc biệt ở `lec12-s02-06` và `lec12-s02-07`.

## 5. Thứ tự ưu tiên chỉnh sửa

**Ưu tiên 1 — Để sinh viên tự chạy được thuật toán.**

- `lec12-s02-04`, `lec12-s02-05` — Giải thích giả thiết mỗi vòng tìm nhị phân chịu một lần định vị.
- `lec12-s02-05`, `lec12-s02-05a` — Biểu diễn phần bị loại, phần còn lại, hai hướng tìm và trường hợp không tìm thấy.
- `lec12-s02-06` — Cho thấy dãy số khối còn lại và nguồn gốc của chín vòng.

**Ưu tiên 2 — Để sinh viên tự giải thích được kết quả.**

- `lec12-s02-03` — Gắn thành phần công thức với thao tác cụ thể trên hình.
- `lec12-s02-05` — Làm nổi phép đánh đổi giữa tiết kiệm 0,1 ms và trả thêm 8 ms.
- `lec12-s02-06` — Đặt kết quả bốn khối và 400 khối cạnh nhau, ghi rõ trường hợp xấu nhất.

**Ưu tiên 3 — Để sinh viên hiểu vì sao cần học tiếp.**

- `lec12-s02-00`, `lec12-s02-04` — Nêu rõ bài toán phép chọn và kết quả cần lấy.
- `lec12-s02-07` — Minh họa phản ví dụ 32222, nối 36,9 ms với tình huống 100 truy vấn mỗi giây và đặt câu hỏi dẫn tới chỉ mục.

## 6. Chấm điểm storyboard hiện tại

Điểm dưới đây đánh giá bản storyboard trước khi áp dụng các đề xuất. Mạch có số liệu nhất quán, ví dụ tốt và câu hỏi dự đoán hiệu quả. Điểm bị trừ chủ yếu ở khả năng tự diễn giải thuật toán, nguồn gốc công thức và mối liên hệ giữa giả thiết với kết quả.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

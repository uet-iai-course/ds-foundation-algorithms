# Bài 01 — Bài toán dữ liệu lớn và mô hình thuật toán

Trên web, nhiều trang là bản sao gần giống nhau của cùng một nội dung, và một máy tìm kiếm cần nhận ra chúng trong kho hàng triệu tài liệu. Câu hỏi trung tâm của chương: tìm đúng mọi cặp tài liệu gần giống nhau trong một kho một triệu tài liệu tốn bao nhiêu phép so sánh? Chúng ta trả lời bằng năm đối tượng:

- bài toán dữ liệu: đầu vào, đầu ra và ngân sách tài nguyên;
- khối, lượt quét và mô hình chi phí, để đếm tài nguyên khi dữ liệu nằm trên đĩa;
- độ tương đồng Jaccard và thuật toán xét mọi cặp, kèm chứng minh tính đúng và phép đếm chi phí;
- ứng viên và xác minh: điều kiện để xét ít cặp hơn mà vẫn trả đủ kết quả;
- các giới hạn khác (dòng dữ liệu, nén, dữ liệu trên đĩa) và nhóm bài của học phần xử lý từng giới hạn.

[Bộ trang chiếu Bài 01](lecture-01-bai-toan-du-lieu-lon-va-mo-hinh-thuat-toan.html) trình bày cùng chủ đề; [tệp bài tập Bài 01](material-viewer.html?doc=materials/lec-01/exercises.md&deck=lecture-01-bai-toan-du-lieu-lon-va-mo-hinh-thuat-toan.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Đặc tả một bài toán dữ liệu bằng đầu vào, đầu ra và ngân sách tài nguyên (Mục 1).
2. Tính số khối và số lần truyền khối của các lượt quét (Mục 2).
3. Chứng minh thuật toán xét mọi cặp trả đúng tập $R$ và đếm chi phí của nó (Mục 3).
4. Chứng minh bước xác minh trả đủ $R$ khi và chỉ khi $R\subseteq A$ (Mục 4).
5. Gắn mỗi giới hạn tài nguyên với nhóm bài xử lý nó (Mục 5).

Phần đọc thêm: tính kỳ vọng số biến cố trùng ngẫu nhiên, chỉ ra chỗ dùng độc lập và chỗ dùng tuyến tính của kỳ vọng, chặn xác suất có ít nhất một biến cố trùng bằng kỳ vọng (bất đẳng thức Markov).

<!-- note-topic-id: lec-01-topic-01 -->
## Kiến thức tiên quyết

Bài 01 không dùng kết quả của bài nào trước trong học phần. Các mục dưới đây nhắc lại kiến thức của học phần Cấu trúc dữ liệu và giải thuật (CTDL) và các học phần toán.

- **Đếm cặp** (Toán rời rạc). Một tập $N$ phần tử có $\binom N2=N(N-1)/2$ cặp không thứ tự; khi $N<2$ số này bằng 0.
- **Tập hữu hạn** (Toán rời rạc). Với hai tập hữu hạn $C,C'$, giao $C\cap C'$ gồm các phần tử chung, hợp $C\cup C'$ đếm mỗi phần tử một lần, và $\lvert C\cup C'\rvert=\lvert C\rvert+\lvert C'\rvert-\lvert C\cap C'\rvert$.
- **Mô hình RAM và ký hiệu $O$** (CTDL). Trong mô hình máy truy cập ngẫu nhiên (random-access machine, RAM), đầu vào nằm trong bộ nhớ và mỗi phép toán cơ bản tốn một đơn vị; $g(x)=O(f(x))$ khi có hằng $c_0>0$ và $x_0$ sao cho $g(x)\le c_0f(x)$ với mọi $x\ge x_0$.
- **Danh sách đã sắp** (CTDL). Một tập hữu hạn trên một tập có thứ tự toàn phần được lưu thành danh sách tăng ngặt, không có phần tử lặp.
- **Bất biến vòng lặp** (CTDL). Một mệnh đề đúng trước vòng đầu (khởi tạo), được giữ qua mỗi vòng (duy trì) và khi vòng lặp dừng cho điều cần chứng minh (kết thúc).
- **Bảng băm** (CTDL). Hàm băm đưa khóa về một chỉ số thùng; phần tử có khóa $x$ nằm trong thùng mang chỉ số của $x$.
- **Xác suất rời rạc** (Xác suất thống kê). Hai biến cố độc lập xảy ra cùng lúc với xác suất bằng tích hai xác suất; biến chỉ báo $\mathbb 1_e$ của biến cố $e$ có $\mathbb E[\mathbb 1_e]=\Pr(e)$; kỳ vọng của một tổng bằng tổng các kỳ vọng, kể cả khi các số hạng không độc lập.

**Câu hỏi ôn nhanh.**

1. Tính $\binom52$.
2. Hai tập có $\lvert C\rvert=5$, $\lvert C'\rvert=6$ và $\lvert C\cap C'\rvert=3$. Tính $\lvert C\cup C'\rvert$.
3. Hai biến cố độc lập, mỗi biến cố có xác suất $1/10$. Tính xác suất cả hai cùng xảy ra.

::: solution Lời giải câu hỏi ôn nhanh
1. $\binom52=5\cdot4/2=10$.
2. $\lvert C\cup C'\rvert=5+6-3=8$.
3. $\frac1{10}\cdot\frac1{10}=\frac1{100}$.
:::

## Bảng ký hiệu

Mỗi ký hiệu trong bảng giữ một nghĩa trong cả chương; $i$, $j$, $\ell$ làm chỉ số chạy, các ký hiệu chỉ dùng trong một mục được gọi tên ở nơi dùng.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $N$ | số tài liệu của kho | số nguyên, $N\ge0$ |
| $C_i$ | tập shingle (đoạn ký tự liên tiếp có độ dài cố định) của tài liệu thứ $i$ | tập hữu hạn, không rỗng |
| $C,C'$ | hai tập bất kỳ khi phát biểu một tính chất chung | tập hữu hạn |
| $\mathrm{SIM}(C,C')$ | độ tương đồng Jaccard $\lvert C\cap C'\rvert/\lvert C\cup C'\rvert$ | $[0,1]$, cần $C\cup C'\ne\varnothing$ |
| $\tau$ | ngưỡng tương đồng | $[0,1]$ |
| $a$; $c$ | tử số và mẫu số của ngưỡng hữu tỷ, $\tau=a/c$ | số nguyên, $0\le a\le c$, $c>0$ |
| $(i,j)$ | một cặp tài liệu | $1\le i<j\le N$ |
| $R$ | tập mọi cặp đạt ngưỡng | tập con của các cặp $(i,j)$ |
| $L$ | số phần tử lớn nhất của một tập $C_i$ | số nguyên dương |
| $\gamma$ | số phần tử chung của hai tập, do thủ tục trộn trả về | số nguyên không âm |
| $A$; $\widehat R$ | tập cặp ứng viên; tập cặp trả về sau xác minh | tập con của các cặp $(i,j)$ |
| $F$ | số khối của một tệp | số nguyên dương |
| $m$ | số lượt quét | số nguyên dương |
| $M$ | số khối bộ nhớ chính dành cho thuật toán | số nguyên dương |
| $\mathbb E$; $\Pr$ | kỳ vọng; xác suất | |

- Số thập phân dùng dấu phẩy ($0{,}01$), số nguyên lớn nhóm ba chữ số ($65\,536$); 1 GB $=10^9$ byte, 1 TB $=10^{12}$ byte; $F$ và $M$ tính bằng khối.
- Tên đối tượng trong ví dụ viết chữ đứng, như $\mathrm a,\mathrm b$ hay a.vn, để không lẫn với biến.
- "Lượt" chỉ một lần đọc qua một tệp; mỗi lần thân vòng lặp chạy gọi là một vòng.

## 1. Bài toán dữ liệu

![Sơ đồ cấu trúc chương: Mục 1, bài toán dữ liệu; Mục 2, đo chi phí bằng F, 2F, 2mF lần truyền khối; khung bài toán trung tâm, mọi cặp có SIM ≥ τ trong 10⁶ tài liệu, gồm Mục 3, xét mọi cặp, không quá N(N−1)L lần so, mũi tên "≥ 2,89 ngày" sang Mục 4, ứng viên và xác minh, trả A ∩ R; Mục 5, ba giới hạn khác và năm nhánh Bài 02–13.](img/lec-01/note-cau-truc-chuong-01.svg)

Sơ đồ đọc từ trên xuống. Hai ô trên dựng công cụ đo chi phí. Ở khung giữa, ô trái xét mọi cặp tài liệu, với số lần so tăng theo bình phương số tài liệu; ô phải chỉ xác minh một tập cặp ứng viên. Ô cuối gắn các giới hạn còn lại với các bài sau.

<!-- note-topic-id: lec-01-topic-02 -->
### 1.1 Đầu vào, đầu ra và ngân sách tài nguyên

Một kho thu thập web lưu tệp siêu dữ liệu, mỗi dòng có dạng `(URL, size, date, …)`: địa chỉ trang, kích thước trang tính bằng byte và ngày thu thập. Yêu cầu là tính, cho mỗi máy chủ, tổng số byte của mọi trang thuộc máy chủ đó; máy chủ được lấy từ địa chỉ trang. Tệp dài hàng tỷ dòng, còn bộ nhớ chính của một máy chỉ chứa một phần nhỏ của tệp.

::: example Ví dụ 01.1 (Bốn bản ghi của tệp siêu dữ liệu)
**Dữ kiện.** Bốn dòng của tệp, đã tách máy chủ từ địa chỉ trang:

| Dòng | Máy chủ | Kích thước trang (byte) |
|---:|---|---:|
| 1 | a.vn | 40 |
| 2 | b.vn | 25 |
| 3 | a.vn | 15 |
| 4 | c.vn | 0 |

**Cộng theo máy chủ.** a.vn có hai dòng, $40+15=55$ byte; b.vn có $25$ byte; c.vn có $0$ byte.

**Đầu ra.** $\{(\text{a.vn},55),(\text{b.vn},25),(\text{c.vn},0)\}$.

**Kiểm tra lại.** Tổng của đầu ra $55+25+0=80$ bằng tổng cột kích thước $40+25+15+0=80$; c.vn có một trang trong kho nên có mặt trong đầu ra với tổng 0.
:::

Trong mô hình RAM, chương trình nạp trọn tệp rồi cộng; với tệp lớn hơn bộ nhớ chính, cách này không dùng được. Một cách xử lý là đọc tệp tuần tự và giữ một bảng tổng đang chạy cho mỗi máy chủ; bảng này cũng phải vừa bộ nhớ, và kích thước của nó tăng theo số máy chủ khác nhau.

![Tệp bản ghi trên đĩa gồm nhiều phần, bộ nhớ chính hữu hạn chỉ chứa được một phần; mũi tên nạp trọn tệp vào bộ nhớ bị chặn.](img/lec-01/kho-nhat-ky-bo-nho.svg)

Mũi tên bị chặn trên hình là cách nạp trọn tệp: cùng đầu vào, cùng đầu ra, nhưng giới hạn bộ nhớ đã loại cách làm này. Do đó, đặc tả phải ghi cả tài nguyên được phép dùng.

::: definition Định nghĩa 01.1 (Bài toán dữ liệu)
Một **bài toán dữ liệu** (data problem) gồm ba thành phần.

- **Miền đầu vào** $\mathcal I$: tập các đầu vào hợp lệ, mô tả kiểu, kích thước và điều kiện trước của dữ liệu. Mỗi phần tử $I\in\mathcal I$ là một **thể hiện** (instance) của bài toán.
- **Quan hệ đầu vào–đầu ra**: với mỗi $I\in\mathcal I$, tập $\mathrm{Out}(I)$ các đầu ra được chấp nhận. Thuật toán **đúng** khi trên mọi $I\in\mathcal I$ nó dừng và trả một phần tử của $\mathrm{Out}(I)$.
- **Ngân sách tài nguyên** (resource budget): các giới hạn mà mọi lần chạy phải thỏa, như dung lượng bộ nhớ chính, số lượt đọc dữ liệu, lượng dữ liệu truyền giữa các máy hoặc dung lượng lưu trữ.
:::

Hai thành phần đầu là định nghĩa bài toán tính toán của học phần CTDL; dữ liệu lớn thêm thành phần thứ ba. Ví dụ 01.1 là một thể hiện: $I$ là bốn dòng của bảng, và $\mathrm{Out}(I)$ chỉ có một phần tử, tập ba cặp máy chủ–tổng.

Bỏ một trong hai thành phần đầu cũng cho phản ví dụ:

- bỏ quan hệ đầu vào–đầu ra: chương trình trả kích thước từng trang $40,25,15,0$ có đọc hết tệp nhưng không trả tổng theo máy chủ;
- bỏ miền đầu vào: nếu một dòng có kích thước âm, tổng không còn là số byte; miền phải ghi kích thước là số nguyên không âm.

<!-- note-topic-id: lec-01-topic-03 -->
### 1.2 Các bài toán trên kho web

Bảng sau ghi sáu bài toán theo Định nghĩa 01.1: hệ thống dùng bài toán đó, đầu vào và đầu ra, và thành phần ngân sách mà cách làm trực tiếp vi phạm.

| Hệ thống | Bài toán | Đầu vào → đầu ra | Trở ngại của cách làm trực tiếp |
|---|---|---|---|
| kho thu thập web | tổng kích thước theo máy chủ | tệp `(URL, size, date)` → tổng byte của mỗi máy chủ | tệp lớn hơn bộ nhớ; bảng tổng phải vừa bộ nhớ |
| kho tài liệu chia trên nhiều máy | đếm từ | các tài liệu → số lần xuất hiện của mỗi từ trong cả kho | gom cả kho về một máy tốn đường truyền |
| máy tìm kiếm | điểm quan trọng của trang (PageRank) | đồ thị liên kết có hướng → một điểm cho mỗi trang | mỗi vòng cập nhật đọc mọi liên kết |
| máy tìm kiếm | xếp hạng theo chủ đề | đồ thị liên kết và một chủ đề → điểm có xét chủ đề | mỗi người dùng cần một véc-tơ điểm riêng, mỗi trang một phần tử: nhiều tỷ phần tử cho mỗi người |
| máy tìm kiếm, trang tổng hợp tin | cặp tài liệu gần trùng | $N$ tài liệu, ngưỡng $\tau$ → mọi cặp có độ tương đồng $\ge\tau$ | khoảng nửa nghìn tỷ cặp khi $N=10^6$ |
| kho truy hồi ngữ nghĩa | $k$ hàng xóm gần nhất | các véc-tơ của kho, véc-tơ truy vấn $\mathbf y$ → $k$ véc-tơ gần $\mathbf y$ nhất | quét hết kho cho mỗi truy vấn |

![Một véc-tơ truy vấn được đối chiếu với từng đoạn tài liệu đã mã hóa thành véc-tơ bằng phép tính khoảng cách; kết quả là k đoạn tài liệu gần nhất.](img/lec-01/ung-dung-truy-hoi-vec-to.svg)

Trên hình, truy vấn và mỗi đoạn tài liệu được mã hóa thành véc-tơ cùng số chiều; quét toàn kho là tính khoảng cách từ truy vấn tới từng đoạn rồi giữ $k$ đoạn gần nhất.

::: definition Định nghĩa 01.2 ($k$ hàng xóm gần nhất chính xác)
Cho kho $n$ véc-tơ $\mathbf x_1,\ldots,\mathbf x_n\in\mathbb R^D$, véc-tơ truy vấn $\mathbf y\in\mathbb R^D$, một hàm khoảng cách $d:\mathbb R^D\times\mathbb R^D\to[0,\infty)$ và số nguyên $k$ với $1\le k\le n$. Sắp các chỉ số $1,\ldots,n$ theo cặp $(d(\mathbf x_i,\mathbf y),\,i)$ tăng dần theo thứ tự từ điển: khoảng cách nhỏ đứng trước, và khi hai véc-tơ cách $\mathbf y$ bằng nhau thì chỉ số nhỏ đứng trước. Tập **$k$ hàng xóm gần nhất** ($k$ nearest neighbors) $\mathcal N_k(\mathbf y)$ là tập $k$ chỉ số đứng đầu thứ tự đó.
:::

::: example Ví dụ 01.2 (Quy mô của một kho véc-tơ)
**Dữ kiện.** Kho có $n=10^{10}$ véc-tơ, mỗi véc-tơ $D=3072$ thành phần, mỗi thành phần 32 bit, tức 4 byte (BIODS 271 L12, tr. 17).

**Một véc-tơ.** $3072\cdot4=12\,288$ byte.

**Dung lượng kho.** $12\,288\cdot10^{10}=1{,}2288\times10^{14}$ byte, tức $122{,}88$ TB.

**Công việc của một truy vấn khi quét hết kho.** Mọi $\mathbf x_i$ đều có thể thuộc $\mathcal N_k(\mathbf y)$, nên phải tính $n=10^{10}$ khoảng cách, mỗi khoảng cách đọc $3072$ thành phần. Truy vấn tiếp theo lặp lại toàn bộ $10^{10}$ phép tính đó.
:::

::: remark Nhận xét 01.3 (Trong thực hành: nhiều máy và máy hỏng)
Khi dữ liệu và tính toán chia trên nhiều máy, máy hỏng là sự kiện thường xuyên: một máy chủ chạy trung bình khoảng 1000 ngày trước khi hỏng, nên một cụm một triệu máy có khoảng 1000 máy hỏng mỗi ngày (CS246 01-intro, trang chiếu 32). Trong bài toán đếm từ, mỗi máy đếm phần kho của mình, và một tác vụ chạy lại sau khi máy hỏng không được làm mất hay đếm trùng đóng góp nào.
:::

::: exercise Bài tập 01.1 (Ba bài toán trên kho web)
Với mỗi bài toán sau, nêu đầu vào, đầu ra và trở ngại của cách làm trực tiếp theo ba thành phần của Định nghĩa 01.1.

- (a) Tính tổng kích thước theo máy chủ khi tệp bản ghi lớn hơn bộ nhớ.
- (b) Tìm mọi cặp gần trùng trong $10^6$ tài liệu.
- (c) Tìm $k$ đoạn tài liệu gần một véc-tơ truy vấn trong kho $10^{10}$ véc-tơ.
:::

::: hint
Trở ngại là thành phần ngân sách mà cách làm trực tiếp vi phạm: bộ nhớ, số phép tính hay công việc lặp lại mỗi truy vấn.
:::

::: solution
**Câu (a).** Đầu vào: tệp các dòng `(URL, size, date)`, kích thước là số nguyên không âm. Đầu ra: một cặp (máy chủ, tổng byte) cho mỗi máy chủ có trang trong kho. Trở ngại: tệp lớn hơn bộ nhớ chính nên không nạp trọn được; bảng tổng cũng phải vừa bộ nhớ.

**Câu (b).** Đầu vào: $N=10^6$ tài liệu và ngưỡng $\tau$. Đầu ra: mọi cặp có độ tương đồng $\ge\tau$, mỗi cặp một lần. Trở ngại: so từng cặp phải xét khoảng $5\times10^{11}$ cặp.

**Câu (c).** Đầu vào: $n=10^{10}$ véc-tơ 3072 chiều, $\mathbf y$, $d$, $k$ và thứ tự theo $(d,i)$ của Định nghĩa 01.2. Đầu ra: $\mathcal N_k(\mathbf y)$. Trở ngại: mỗi truy vấn cần $10^{10}$ phép tính khoảng cách trên kho $122{,}88$ TB (Ví dụ 01.2).

**Kiểm tra lại.** Ba đầu ra khác kiểu: một bảng theo khóa, một tập cặp, một tập $k$ chỉ số.
:::

::: exercise Bài tập 01.2 (Số đối tượng phải xét)
Kho có $10^6$ tài liệu, mỗi tài liệu cũng được mã hóa thành một véc-tơ. So số đối tượng phải xét của hai việc: (a) tìm mọi cặp gần trùng bằng cách so từng cặp; (b) trả lời một truy vấn $k$ hàng xóm gần nhất bằng cách quét hết kho. Tính số truy vấn để công việc của (b) bằng công việc của (a).
:::

::: hint
Đếm cặp cho (a), đếm khoảng cách cho (b), rồi chia.
:::

::: solution
**Câu (a).** $\binom{10^6}{2}=499\,999\,500\,000$ cặp.

**Câu (b).** $10^6$ phép tính khoảng cách cho một truy vấn, không phụ thuộc $k$.

**Số truy vấn.** $499\,999\,500\,000/10^6=499\,999{,}5$, tức khoảng $5\times10^5$ truy vấn. Một truy vấn rẻ hơn tìm mọi cặp khoảng nửa triệu lần, nhưng công việc của (b) lặp lại theo số truy vấn.

**Kiểm tra lại.** $\binom N2/N=(N-1)/2$, với $N=10^6$ cho $499\,999{,}5$.
:::

**Câu hỏi tự kiểm tra.**

1. Một chương trình đọc tệp siêu dữ liệu và trả $\{(\text{a.vn},55),(\text{b.vn},25)\}$ cho bốn dòng của Ví dụ 01.1. Chương trình vi phạm thành phần nào của Định nghĩa 01.1, và vì sao?
2. Với $n=4$, $k=2$ và các khoảng cách $d(\mathbf x_1,\mathbf y)=3$, $d(\mathbf x_2,\mathbf y)=1$, $d(\mathbf x_3,\mathbf y)=3$, $d(\mathbf x_4,\mathbf y)=2$, tính $\mathcal N_2(\mathbf y)$ và $\mathcal N_3(\mathbf y)$.

::: solution Lời giải câu hỏi tự kiểm tra
1. Quan hệ đầu vào–đầu ra: c.vn có một trang trong kho nên $\mathrm{Out}(I)$ chỉ gồm tập có cả $(\text{c.vn},0)$; đầu ra thiếu cặp này nên không thuộc $\mathrm{Out}(I)$.
2. Thứ tự theo $(d,i)$: $(1,2),(2,4),(3,1),(3,3)$. Vậy $\mathcal N_2(\mathbf y)=\{2,4\}$; $\mathcal N_3(\mathbf y)=\{2,4,1\}$, vì khi $\mathbf x_1$ và $\mathbf x_3$ cùng cách $\mathbf y$ một khoảng 3, chỉ số nhỏ hơn đứng trước.
:::

Định nghĩa 01.1 có ba thành phần, nhưng ngân sách mới được nêu bằng lời: "tệp lớn hơn bộ nhớ" chưa cho biết đọc một tệp hàng tỷ dòng tốn bao nhiêu. Muốn so hai cách xử lý cùng một tệp, chúng ta cần một đơn vị đếm việc đọc và ghi dữ liệu trên đĩa.

## 2. Đo chi phí: khối, lượt quét và mô hình chi phí

Giả sử tệp siêu dữ liệu của Ví dụ 01.1 chiếm 1 TB trên đĩa, còn bộ nhớ chính có 1 GB, tức một phần nghìn tệp. Đĩa trao đổi dữ liệu với bộ nhớ chính theo từng khối, không theo từng byte. Với đĩa từ và khối của hệ điều hành, có ba số liệu sau (Leskovec và cộng sự 2020, §1.3.4, tr. 13):

- một khối có $2^{16}=65\,536$ byte;
- truy cập và đọc một khối mất khoảng 10 mili giây, chậm hơn đọc một từ trong bộ nhớ chính ít nhất $10^5$ lần;
- đĩa chuyển dữ liệu vào bộ nhớ không nhanh hơn $10^8$ byte mỗi giây.

Khi thuật toán chỉ cần vài byte của một khối, thời gian truyền khối lớn hơn nhiều thời gian tính trên khối đó. Vì vậy chi phí của thuật toán trên đĩa được đếm bằng số khối được truyền.

<!-- note-topic-id: lec-01-topic-04 -->
### 2.1 Khối và lượt quét

::: definition Định nghĩa 01.4 (Khối, lần truyền khối và lượt quét)
- **Khối** (block) là đơn vị nhỏ nhất mà hệ điều hành chuyển giữa đĩa và bộ nhớ chính. Một tệp chiếm $F$ khối; bộ nhớ chính chứa được $M$ khối.
- Một **lần truyền khối** (block transfer) là một lần đọc một khối từ đĩa vào bộ nhớ hoặc một lần ghi một khối từ bộ nhớ ra đĩa.
- Một **lượt quét** (pass) trên một tệp đọc mỗi khối của tệp đúng một lần.
- Trong **mô hình chi phí đọc ghi**, chi phí của một thuật toán là tổng số lần truyền khối; phép tính trên dữ liệu đã nằm trong bộ nhớ không được tính.
:::

Định nghĩa đổi đơn vị đo của mô hình RAM từ phép toán sang khối: hai thuật toán có cùng số phép so sánh vẫn có thể khác số lần truyền khối. Với khối $65\,536$ byte, một tệp $\beta$ byte chiếm $F=\lceil\beta/65\,536\rceil$ khối, vì khối cuối có thể không đầy.

::: example Ví dụ 01.3 (Tệp 1 TB)
**Dữ kiện.** Tệp $10^{12}$ byte; khối $65\,536$ byte; tốc độ truyền tối đa $10^8$ byte mỗi giây; mỗi lần truy cập một khối riêng lẻ mất khoảng 10 mili giây.

**Số khối.** $10^{12}/65\,536=15\,258\,789{,}0625$, nên $F=15\,258\,790$ khối.

**Đọc tuần tự.** Ở tốc độ tối đa, đọc $10^{12}$ byte mất ít nhất $10^{12}/10^8=10^4$ giây, khoảng $2{,}78$ giờ.

**Đọc từng khối bằng một truy cập riêng.** $15\,258\,790\cdot0{,}01=152\,587{,}9$ giây, khoảng $1{,}77$ ngày.

**Kiểm tra lại.** $15\,258\,789\cdot65\,536<10^{12}\le15\,258\,790\cdot65\,536$, nên $F$ là số khối nhỏ nhất chứa đủ tệp; $152\,587{,}9/86\,400\approx1{,}766$.
:::

Hai cách đọc cùng truyền $F$ khối nhưng thời gian khác nhau khoảng 15 lần; mô hình đếm số lần truyền khối, không đếm số giây. Trong cả hai cách, một lượt quét tệp 1 TB đã tốn hàng giờ, nên số lượt quét là đại lượng cần giảm.

::: proposition Mệnh đề 01.5 (Chi phí của lượt quét)
**Giả thiết.** Chi phí đếm theo mô hình đọc ghi của Định nghĩa 01.4. Một tệp chiếm $F$ khối; trước mỗi lượt, không khối nào của tệp nằm sẵn trong bộ nhớ; mỗi lượt đọc mỗi khối đúng một lần; khi lượt ghi kết quả, tệp kết quả cũng chiếm $F$ khối và mỗi khối được ghi một lần.

**Kết luận.**

- (a) Một lượt chỉ đọc tốn đúng $F$ lần truyền khối.
- (b) Một lượt đọc tệp và ghi lại $F$ khối tốn $2F$ lần truyền khối.
- (c) $m$ lượt như (b) tốn $2mF$ lần truyền khối.
:::

::: proof
Ta đếm số lần truyền của từng khối rồi cộng lại.

**Lượt đọc tốn $F$.** Mỗi khối không có sẵn trong bộ nhớ, nên phải được truyền vào ít nhất một lần; lượt đọc mỗi khối đúng một lần, nên mỗi khối được truyền đúng một lần. Tổng là $F$.

**Đọc và ghi tốn $2F$.** Phần ghi truyền $F$ khối ra đĩa, mỗi khối một lần, góp thêm $F$. Tổng là $F+F=2F$.

**$m$ lượt tốn $2mF$.** Theo giả thiết, bộ nhớ không giữ sẵn khối nào khi một lượt bắt đầu, nên mỗi lượt tốn $2F$ theo phần trên. Cộng $m$ lượt được $2mF$. $\square$
:::

::: remark Nhận xét 01.6 (Trong thực hành: số khối và thời gian)
Hệ quản trị cơ sở dữ liệu ước lượng thời gian bằng số lần truyền khối nhân $t_T$ cộng số lần định vị đầu đọc (seek) nhân $t_S$, trong đó $t_T$ là thời gian truyền một khối và $t_S$ là thời gian một lần định vị. Với khối 4 KB trên đĩa từ, $t_T=0{,}1$ mili giây và $t_S=4$ mili giây (Silberschatz và cộng sự 2019, §15.2, tr. 692–693). Mệnh đề 01.5 so được hai thuật toán có cùng kiểu truy cập; khi kiểu truy cập khác nhau, cần đếm cả số lần định vị.
:::

<!-- note-topic-id: lec-01-topic-05 -->
### 2.2 Các đại lượng tài nguyên

Ba ví dụ của chương đến đây bị giới hạn bởi ba đại lượng khác nhau: bộ nhớ ở Ví dụ 01.1, số lần truyền khối ở Ví dụ 01.3 và số phép tính khoảng cách ở Ví dụ 01.2. Một con số chi phí chỉ có nghĩa khi nêu được đại lượng nào được đếm và đếm bằng đơn vị gì.

::: definition Định nghĩa 01.7 (Mô hình chi phí)
Một **mô hình chi phí** (cost model) chọn một đại lượng và một đơn vị đếm đại lượng đó. Các đại lượng dùng trong học phần:

| Đại lượng | Đơn vị đếm hoặc điều kiện | Ví dụ trong chương |
|---|---|---|
| Khối lượng tính toán | số phép toán cơ bản, như số phép so sánh phần tử, theo kích thước đầu vào | $10^{10}$ khoảng cách mỗi truy vấn (Ví dụ 01.2) |
| Bộ nhớ làm việc (working memory) | dung lượng lớn nhất phải giữ đồng thời: trạng thái, dữ liệu đang dùng, bộ đệm | bảng tổng theo máy chủ (Ví dụ 01.1) |
| Đọc ghi và lượt quét | số lần truyền khối và số lượt đọc toàn bộ dữ liệu (Định nghĩa 01.4) | $F$ lần truyền mỗi lượt quét tệp 1 TB (Ví dụ 01.3) |
| Dữ liệu mạng | lượng dữ liệu trao đổi giữa các máy | đếm từ trên kho chia trên nhiều máy |
| Dung lượng lưu trữ (storage) | dữ liệu đã lưu cùng phần phụ trợ, như thông tin giải mã hay chỉ mục | kho véc-tơ $122{,}88$ TB (Ví dụ 01.2) |
| Độ trễ truy vấn (latency) | thời gian từ lúc nhận một truy vấn tới lúc trả kết quả | một truy vấn quét hết kho véc-tơ |
| Chất lượng | sai lệch của kết quả so với đặc tả, khi đặc tả cho phép kết quả gần đúng | số hàng xóm thật bị thiếu trong $k$ véc-tơ trả về |
:::

Mỗi hàng là một mô hình riêng; con số của hai hàng không cộng được với nhau khi chưa có một mục tiêu chung.

::: exercise Bài tập 01.3 (Ba lượt sắp xếp)
Một thuật toán sắp xếp ngoài xử lý tệp $F$ khối qua ba lượt; mỗi lượt đọc hết tệp và ghi ra một tệp $F$ khối, và trước mỗi lượt không khối nào nằm sẵn trong bộ nhớ. Tính số lần truyền khối, rồi áp dụng cho tệp 1 TB với khối $65\,536$ byte.
:::

::: hint
Kiểm từng giả thiết của Mệnh đề 01.5 rồi dùng Kết luận (c).
:::

::: solution
**Kiểm giả thiết.** Mỗi lượt đọc mỗi khối một lần, ghi $F$ khối, và không khối nào có sẵn trước lượt; đó là giả thiết của Mệnh đề 01.5.

**Số lần truyền khối.** Theo Mệnh đề 01.5(c) với $m=3$: $2\cdot3\cdot F=6F$.

**Tệp 1 TB.** Theo Ví dụ 01.3, $F=15\,258\,790$, nên $6F=91\,552\,740$ lần truyền khối.

**Kiểm tra lại.** Mỗi lượt tốn $2F=30\,517\,580$; nhân 3 được $91\,552\,740$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 01.5(c), giả thiết nào cho phép cộng $m$ lần $2F$? Nêu một cách xử lý làm số lần truyền khối nhỏ hơn $2mF$ khi giả thiết đó bị bỏ.
2. Tệp 3 GB, khối $65\,536$ byte. Tính $F$ và số lần truyền khối của hai lượt đọc và ghi lại tệp.

::: solution Lời giải câu hỏi tự kiểm tra
1. Giả thiết bộ nhớ không giữ sẵn khối nào của tệp khi một lượt bắt đầu: nhờ nó mỗi lượt tốn đúng $2F$. Nếu bộ nhớ còn giữ các khối vừa ghi ở cuối lượt trước và lượt sau xử lý các khối đó trước, lượt sau bớt được tối đa $M$ lần đọc.
2. $3\cdot10^9/65\,536=45\,776{,}37$, nên $F=45\,777$; hai lượt tốn $2\cdot2\cdot45\,777=183\,108$ lần truyền khối.
:::

Mệnh đề 01.5 và Định nghĩa 01.7 cho cách đếm chi phí, nhưng chưa có thuật toán nào được chứng minh đúng và được đếm theo các đơn vị đó. Bài toán cặp gần trùng ở Mục 1 cần một thuật toán như vậy, và trước hết cần một độ đo chính xác cho "gần trùng".

## 3. Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp

Trên web, nhiều trang là bản sao của nhau: một trang được sao sang máy chủ khác, giữ gần như toàn bộ nội dung và chỉ đổi phần thông tin về máy chủ và về các bản sao khác. Một máy tìm kiếm có kho $N=10^6$ tài liệu muốn tìm mọi cặp tài liệu gần trùng. Nếu so từng cặp, số cặp phải xét là
$$
\binom{10^6}{2}=\frac{10^6\,(10^6-1)}{2}=499\,999\,500\,000,
$$
khoảng nửa nghìn tỷ cặp.

<!-- note-topic-id: lec-01-topic-06 -->
### 3.1 Độ tương đồng Jaccard và bài toán tìm cặp gần trùng

So từng ký tự chỉ nhận ra hai tài liệu giống hệt; hai bản sao khác nhau ở vài dòng đã bị coi là khác. Vì vậy mỗi tài liệu được biểu diễn bằng tập các *shingle* (đoạn gồm một số cố định ký tự liên tiếp) xuất hiện trong tài liệu, với cùng một độ dài shingle cho cả kho. Một shingle lặp nhiều lần trong văn bản chỉ là một phần tử của tập. Giả sử các tập shingle $C_1,\ldots,C_N$ đã có sẵn; trong các ví dụ, mỗi shingle được ghi bằng một tên phần tử $\mathrm a,\mathrm b,\ldots$

::: example Ví dụ 01.4 (Hai tập có ba phần tử chung)
**Dữ kiện.** $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$.

**Giao.** $C_1\cap C_2=\{\mathrm c,\mathrm d,\mathrm g\}$, ba phần tử.

**Hợp.** $C_1\cup C_2=\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm f,\mathrm g,\mathrm h\}$, tám phần tử.

**Tỷ lệ phần chung.** $3/8$.

**Kiểm tra lại.** $\lvert C_1\rvert+\lvert C_2\rvert-\lvert C_1\cap C_2\rvert=5+6-3=8=\lvert C_1\cup C_2\rvert$.
:::

![Hai tập C₁ và C₂ chồng lên nhau. Phần chỉ thuộc C₁ chứa a, f; phần chung chứa c, d, g; phần chỉ thuộc C₂ chứa b, e, h. Giao có ba phần tử, hợp có tám, tỷ lệ 3/8.](img/lec-01/danh-gia-jaccard-c.svg)

Vùng giữa của hình là giao $C_1\cap C_2$, cả hình là hợp $C_1\cup C_2$. Độ gần trùng nên là phần chung tính trên toàn bộ nội dung của hai tài liệu: hai tập lớn chung ba phần tử ít giống nhau hơn hai tập nhỏ chung ba phần tử. Chia số phần tử chung cho số phần tử của hợp cho đúng tỷ lệ đó.

::: definition Định nghĩa 01.8 (Độ tương đồng Jaccard)
Cho hai tập hữu hạn $C,C'$ với $C\cup C'\ne\varnothing$. **Độ tương đồng Jaccard** (Jaccard similarity) của chúng là
$$
\mathrm{SIM}(C,C')=\frac{\lvert C\cap C'\rvert}{\lvert C\cup C'\rvert}.
$$
:::

Tử số đếm các shingle có trong cả hai tài liệu; mẫu số đếm mỗi shingle có trong ít nhất một tài liệu đúng một lần. Phi ví dụ: với $C=C'=\varnothing$, biểu thức là $0/0$ và không xác định, nên định nghĩa đòi hỏi $C\cup C'\ne\varnothing$. Trên tập shingle, $\mathrm{SIM}$ đo độ giống nhau ở mức ký tự, không đo nghĩa: hai tài liệu cùng nói về một chủ đề bằng câu chữ khác nhau có thể có $\mathrm{SIM}$ nhỏ.

Với độ đo đã có, đầu ra của bài toán trung tâm được viết thành một tập.

::: definition Định nghĩa 01.9 (Bài toán tìm cặp gần trùng)
**Đầu vào.** Số nguyên $N\ge0$; các tập hữu hạn, không rỗng $C_1,\ldots,C_N$, với $C_i$ là tập shingle của tài liệu thứ $i$; ngưỡng $\tau\in[0,1]$.

**Đầu ra.** Tập
$$
R=\{(i,j):\ 1\le i<j\le N,\ \mathrm{SIM}(C_i,C_j)\ge\tau\},
$$
mỗi cặp của $R$ xuất hiện đúng một lần; thứ tự xuất các cặp không quy định. Khi $N<2$, $R=\varnothing$.

**Giới hạn tài nguyên.** Mọi tập nằm trong bộ nhớ chính; chi phí là khối lượng tính toán của Định nghĩa 01.7, đếm bằng số phép so sánh hai phần tử.
:::

Đặc tả là một trường hợp của Định nghĩa 01.1: miền đầu vào là các bộ $(N,C_1,\ldots,C_N,\tau)$ thỏa điều kiện trên, $\mathrm{Out}$ của mỗi đầu vào gồm mọi cách liệt kê $R$ không lặp, và ngân sách được đo bằng số phép so sánh. Điều kiện $i<j$ loại cặp một tài liệu với chính nó và chọn một trong hai thứ tự $(i,j)$, $(j,i)$ của cùng một cặp. Dấu $\ge$ nghĩa là cặp có $\mathrm{SIM}=\tau$ phải được trả. Yêu cầu có hai chiều: mọi cặp được trả đều đạt ngưỡng, và mọi cặp đạt ngưỡng đều được trả.

Ví dụ, lấy $C_1$, $C_2$ của Ví dụ 01.4, $C_3=C_1$, $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$ và $\tau=1/2$. Sáu cặp có $\mathrm{SIM}(C_1,C_2)=\mathrm{SIM}(C_2,C_3)=3/8$, $\mathrm{SIM}(C_1,C_3)=1$, $\mathrm{SIM}(C_1,C_4)=\mathrm{SIM}(C_3,C_4)=2/8$ và $\mathrm{SIM}(C_2,C_4)=5/(6+5-5)=5/6$. Chỉ hai cặp đạt ngưỡng, nên $R=\{(1,3),(2,4)\}$.

Bảng sau ghi vai trò của bài toán tìm cặp gần trùng trong một số hệ thống thật.

| Hệ thống hoặc ứng dụng | Vai trò của bài toán |
|---|---|
| máy tìm kiếm, với các trang gương (mirror pages) | tìm các trang gần trùng để chỉ hiện một bản trong trang kết quả đầu |
| trang tổng hợp tin, như Google News | gom các phiên bản của một bài báo do nhiều tờ báo đăng lại, mỗi bản thêm hoặc bớt vài đoạn |
| phát hiện đạo văn | tìm văn bản chép một phần, đổi vài từ hoặc đổi thứ tự câu |
| gom cụm trang web theo độ giống nhau cú pháp, trên dữ liệu một lượt duyệt web của AltaVista | tính độ giống nhau của hai trang trên tập shingle; kho 30 triệu trang năm 1996, so từng cặp cần cỡ $10^{15}$ phép so (Broder và cộng sự 1997) |
| làm sạch dữ liệu huấn luyện mô hình ngôn ngữ (tập C4) | biểu diễn mỗi tài liệu bằng tập các đoạn 5 từ liên tiếp; với mỗi cặp ứng viên, tính Jaccard thật và giữ cặp có Jaccard trên $0{,}8$ cho bước kiểm tiếp (Lee và cộng sự 2022, Phụ lục A) |
| Apache Spark MLlib, hàm `approxSimilarityJoin` | trả gần đúng: mọi cặp hàng trả về có khoảng cách Jaccard $1-\mathrm{SIM}$ nhỏ hơn một ngưỡng, kèm khoảng cách thật, nhưng có thể thiếu cặp đạt ngưỡng |

Với phát hiện đạo văn, $\mathrm{SIM}\ge\tau$ chưa đủ để kết luận có sao chép.

Bài toán có các tính chất sau; chúng quyết định cách giải.

::: proposition Mệnh đề 01.10 (Tính chất của độ tương đồng Jaccard và của tập kết quả)
**Giả thiết.** $C,C'$ là hai tập hữu hạn với $C\cup C'\ne\varnothing$; $N\ge0$; $R$ như Định nghĩa 01.9.

**Kết luận.**

- (a) $0\le\mathrm{SIM}(C,C')\le1$.
- (b) $\mathrm{SIM}(C,C')=1$ khi và chỉ khi $C=C'$; $\mathrm{SIM}(C,C')=0$ khi và chỉ khi $C\cap C'=\varnothing$.
- (c) $\mathrm{SIM}(C,C')=\mathrm{SIM}(C',C)$.
- (d) $\lvert R\rvert\le\binom N2$, với dấu bằng khi $\tau=0$.
- (e) Với $\tau=a/c$, $a,c$ nguyên và $c>0$: $\mathrm{SIM}(C,C')\ge\tau$ khi và chỉ khi $\lvert C\cap C'\rvert\,c\ge a\,\lvert C\cup C'\rvert$.
:::

::: proof
**(a).** $C\cap C'\subseteq C\cup C'$, nên $0\le\lvert C\cap C'\rvert\le\lvert C\cup C'\rvert$; chia cho $\lvert C\cup C'\rvert>0$.

**(b).** $\mathrm{SIM}=1$ khi và chỉ khi $\lvert C\cap C'\rvert=\lvert C\cup C'\rvert$, tức $C\cap C'=C\cup C'$ vì tập con hữu hạn có cùng số phần tử thì bằng tập chứa nó. Khi đó $C\subseteq C\cup C'=C\cap C'\subseteq C'$, và tương tự $C'\subseteq C$; ngược lại, $C=C'$ cho giao bằng hợp. $\mathrm{SIM}=0$ khi và chỉ khi tử số $\lvert C\cap C'\rvert=0$.

**(c).** Giao và hợp không phụ thuộc thứ tự hai tập.

**(d).** $R$ là tập con của tập các cặp $1\le i<j\le N$, có $\binom N2$ phần tử. Khi $\tau=0$, mọi cặp thỏa $\mathrm{SIM}\ge0$ theo (a), nên $R$ là toàn bộ tập đó.

**(e).** Nhân hai vế của $\lvert C\cap C'\rvert/\lvert C\cup C'\rvert\ge a/c$ với $c\,\lvert C\cup C'\rvert>0$ được bất đẳng thức tương đương. $\square$
:::

Các tính chất trên cho cách giải:

- theo (c), mỗi cặp không thứ tự chỉ cần xét một lần, ở dạng $(i,j)$ với $i<j$;
- theo (d), khi $\tau=0$ đầu ra có đủ $\binom N2$ cặp, nên trong trường hợp xấu nhất riêng việc xuất đã tốn $\binom N2$ bước;
- vì $\lvert C\cup C'\rvert=\lvert C\rvert+\lvert C'\rvert-\lvert C\cap C'\rvert$, chỉ cần đếm giao của hai tập;
- theo (e), phép kiểm ngưỡng là một phép so số nguyên, không làm tròn.

<!-- note-topic-id: lec-01-topic-07 -->
### 3.2 Xét mọi cặp bằng thủ tục trộn

Cách trực tiếp duyệt mọi cặp $i<j$ bằng hai vòng lặp lồng nhau, như khi đếm $\binom N2$ cặp trong toán rời rạc; khác ở chỗ mỗi vòng còn đếm giao của hai tập và kiểm ngưỡng chính xác theo Mệnh đề 01.10(e). Với $N=4$, vòng lặp ngoài chạy $i=1,2,3$, vòng lặp trong chạy $j=i+1,\ldots,4$, và các cặp được xét theo thứ tự
$$
(1,2),\ (1,3),\ (1,4),\ (2,3),\ (2,4),\ (3,4),
$$
tức $3+2+1=6=\binom42$ cặp, mỗi cặp $i<j$ đúng một vòng.

Giao của hai tập lưu thành danh sách tăng ngặt được đếm bằng **thủ tục trộn** (merge procedure), như bước trộn của sắp xếp trộn: hai con trỏ đi song song trên hai danh sách, mỗi lần so hai phần tử đang trỏ thì tiến ít nhất một con trỏ. Khi phần tử đang trỏ của một danh sách nhỏ hơn phần tử đang trỏ của danh sách kia, nó không có mặt ở phần còn lại của danh sách kia, vì danh sách đó tăng ngặt; vì vậy con trỏ của nó được tiến mà không bỏ sót phần tử chung nào.

::: algorithm Thuật toán 01.11 (Xét mọi cặp: XÉT-MỌI-CẶP, TRỘN-ĐẾM-GIAO, ĐẠT-NGƯỠNG)
**Đầu vào.** $N\ge0$; các tập $C_1,\ldots,C_N$ của Định nghĩa 01.9, mỗi tập lưu thành danh sách tăng ngặt; ngưỡng $\tau=a/c$ với $a,c$ nguyên, $0\le a\le c$, $c>0$.

**Đầu ra.** Các cặp của $R$, xuất dần, mỗi cặp một lần.

**Giả thiết.** Các phần tử thuộc một tập có thứ tự toàn phần; một phép so sánh hai phần tử trả một trong ba kết quả $<$, $=$, $>$.

**Các bước.**

- XÉT-MỌI-CẶP($C_1,\ldots,C_N$, $\tau$):
  1. *khởi tạo:* nếu $N<2$, dừng với kết quả rỗng;
  2. với $i=1,\ldots,N-1$ và với $j=i+1,\ldots,N$:
     - *đếm giao:* $\gamma\leftarrow$ TRỘN-ĐẾM-GIAO($C_i$, $C_j$);
     - *kiểm ngưỡng:* nếu ĐẠT-NGƯỠNG($\gamma$, $\lvert C_i\rvert$, $\lvert C_j\rvert$, $\tau$) trả đúng, *xuất cặp* $(i,j)$.
- TRỘN-ĐẾM-GIAO($C$, $C'$):
  1. *khởi tạo:* đặt một con trỏ ở phần tử đầu của $C$, một con trỏ ở phần tử đầu của $C'$; $\gamma\leftarrow0$;
  2. trong khi cả hai con trỏ chưa đi hết danh sách, *so hai phần tử đang trỏ* $w$ của $C$ và $w'$ của $C'$:
     - nếu $w=w'$: $\gamma\leftarrow\gamma+1$ và tiến cả hai con trỏ;
     - nếu $w<w'$: tiến con trỏ trên $C$;
     - nếu $w>w'$: tiến con trỏ trên $C'$;
  3. trả $\gamma$.
- ĐẠT-NGƯỠNG($\gamma$, $\lvert C\rvert$, $\lvert C'\rvert$, $\tau$): trả đúng khi và chỉ khi $\gamma\,c\ge a\,(\lvert C\rvert+\lvert C'\rvert-\gamma)$.

**Dừng.** Hai vòng lặp của XÉT-MỌI-CẶP chạy đúng $\binom N2$ vòng. Mỗi lần so của TRỘN-ĐẾM-GIAO tiến ít nhất một con trỏ, nên thủ tục dừng sau không quá $\lvert C\rvert+\lvert C'\rvert$ lần so.

**Trường hợp biên.** $N<2$: kết quả rỗng ở bước khởi tạo. $\tau=0$ ($a=0$): điều kiện $\gamma c\ge0$ luôn đúng, mọi cặp được xuất. $\tau=1$ ($a=c$): điều kiện thành $2\gamma\ge\lvert C_i\rvert+\lvert C_j\rvert$, đúng khi và chỉ khi $C_i=C_j$, vì $\gamma\le\min(\lvert C_i\rvert,\lvert C_j\rvert)$.

**Chi phí.** Với mỗi tập có không quá $L$ phần tử:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| khởi tạo | 1 | $O(1)$ | $O(1)$ |
| đếm giao | $\binom N2$ | $\le2L$ phép so sánh | $\le N(N-1)L$ phép so sánh |
| kiểm ngưỡng | $\binom N2$ | $O(1)$ | $O(N^2)$ |
| xuất cặp | $\lvert R\rvert$ | $O(1)$ | $O(\lvert R\rvert)$ |
:::

Trong bảng vết của ví dụ sau, mỗi cột mang tên một biến của các thủ tục.

::: example Ví dụ 01.5 (Xét mọi cặp trên ba tập)
**Dữ kiện.** $N=3$; $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$ (Ví dụ 01.4), $C_3=C_1$; thứ tự chữ cái; ngưỡng $\tau=1/2$, tức $a=1$, $c=2$.

**Đếm giao cho cặp $(1,2)$.** TRỘN-ĐẾM-GIAO($C_1$, $C_2$) dùng 7 lần so:

| Lần so | $w$ | $w'$ | Kết quả so | Con trỏ tiến | $\gamma$ sau |
|---:|---|---|---|---|---:|
| 1 | a | b | $w<w'$ | trên $C_1$ | 0 |
| 2 | c | b | $w>w'$ | trên $C_2$ | 0 |
| 3 | c | c | $w=w'$ | cả hai | 1 |
| 4 | d | d | $w=w'$ | cả hai | 2 |
| 5 | f | e | $w>w'$ | trên $C_2$ | 2 |
| 6 | f | g | $w<w'$ | trên $C_1$ | 2 |
| 7 | g | g | $w=w'$ | cả hai; $C_1$ hết | 3 |

**Xét mọi cặp.** Mỗi hàng là một vòng của XÉT-MỌI-CẶP; cột kiểm ngưỡng so $\gamma c$ với $a(\lvert C_i\rvert+\lvert C_j\rvert-\gamma)$:

| Vòng | $(i,j)$ | $\gamma$ | Số lần so | Kiểm ngưỡng | Kết quả sau vòng |
|---:|---|---:|---:|---|---|
| 0 | | | | | $\varnothing$ |
| 1 | $(1,2)$ | 3 | 7 | $3\cdot2=6<1\cdot(5+6-3)=8$, không xuất | $\varnothing$ |
| 2 | $(1,3)$ | 5 | 5 | $5\cdot2=10\ge1\cdot(5+5-5)=5$, xuất | $\{(1,3)\}$ |
| 3 | $(2,3)$ | 3 | 7 | $6<8$, không xuất | $\{(1,3)\}$ |

**Kết quả.** Thuật toán xuất $\{(1,3)\}$ sau $7+5+7=19$ lần so phần tử.

**Kiểm tra lại.** Theo Định nghĩa 01.8, $\mathrm{SIM}(C_1,C_2)=\mathrm{SIM}(C_2,C_3)=3/8<1/2$ và $\mathrm{SIM}(C_1,C_3)=1\ge1/2$, nên $R=\{(1,3)\}$.
:::

![Hai danh sách C₁ = a, c, d, f, g và C₂ = b, c, d, e, g, h trên một trục thứ tự; bảy đoạn đánh số 1 đến 7 nối hai ô được so; ba cột chung c, d, g tô đậm, γ tăng lên 1, 2, 3; ô h của C₂ không được so.](img/lec-01/tron-dem-giao.svg)

Bảy đoạn đánh số trên hình là bảy lần so của bảng vết, theo đúng thứ tự; ba cột tô đậm là ba lần so có $w=w'$, nơi $\gamma$ tăng. Phần tử h của $C_2$ không được so vì $C_1$ đã hết ở lần so 7.

<!-- note-topic-id: lec-01-topic-08 -->
### 3.3 Cài đặt trên danh sách đã sắp

Mỗi hàm Python dưới đây mang tên không dấu của thủ tục cùng tên trong Thuật toán 01.11: `tron_dem_giao` là TRỘN-ĐẾM-GIAO, `dat_nguong` là ĐẠT-NGƯỠNG, `xet_moi_cap` là XÉT-MỌI-CẶP. Bốn điểm cần lưu ý khi cài đặt:

- mỗi $C_i$ lưu thành danh sách đã sắp, không lặp (`sorted(set(...))`), sắp một lần trước hai vòng lặp, không sắp lại trong mỗi vòng;
- ngưỡng truyền vào bằng hai số nguyên `a`, `c` với $\tau=a/c$, và ĐẠT-NGƯỠNG so hai số nguyên `gamma * c >= a * (l1 + l2 - gamma)` (Mệnh đề 01.10(e)); phép so số thực có thể sai: ngưỡng nhập dưới dạng `1 - 0.7` được lưu thành `0.30000000000000004`, và `3 / 10 >= tau` trả sai cho cặp có $\mathrm{SIM}=3/10=\tau$;
- mỗi cặp đạt ngưỡng được chuyển ngay cho hàm `xuat`, nên chương trình không phải giữ cả $R$ trong bộ nhớ; chỉ số trong Python đếm từ 0, còn cặp xuất ra đếm từ 1 như Định nghĩa 01.9;
- TRỘN-ĐẾM-GIAO trả kèm số lần so phần tử, để kiểm số đo với cận chi phí.

```python fold
def tron_dem_giao(C, Cp):
    """TRỘN-ĐẾM-GIAO: C và Cp (ứng với C') là hai danh sách tăng ngặt.

    Trả (gamma, so_lan_so): gamma = |C ∩ C'| và số lần so phần tử đã dùng.
    """
    p = q = 0                       # khởi tạo: hai con trỏ ở đầu danh sách
    gamma = so_lan_so = 0
    while p < len(C) and q < len(Cp):
        so_lan_so += 1              # so hai phần tử đang trỏ
        if C[p] == Cp[q]:
            gamma += 1              # phần tử chung: tiến cả hai con trỏ
            p += 1
            q += 1
        elif C[p] < Cp[q]:
            p += 1                  # tiến con trỏ trên C
        else:
            q += 1                  # tiến con trỏ trên C'
    return gamma, so_lan_so


def dat_nguong(gamma, l1, l2, a, c):
    """ĐẠT-NGƯỠNG: kiểm SIM(C, C') >= a/c bằng phép so số nguyên.

    gamma = |C ∩ C'|, l1 = |C|, l2 = |C'|; a, c nguyên, 0 <= a <= c, c > 0.
    Hợp có l1 + l2 - gamma phần tử, nên không phải dựng hợp.
    """
    return gamma * c >= a * (l1 + l2 - gamma)
```

```python fold
def xet_moi_cap(Cs, a, c, xuat):
    """XÉT-MỌI-CẶP: Cs là danh sách N tập, mỗi tập một danh sách tăng ngặt;
    ngưỡng tau = a/c với a, c nguyên.

    Gọi xuat((i, j)) cho mỗi cặp đạt ngưỡng, i < j đánh số từ 1;
    trả tổng số lần so phần tử.
    """
    N = len(Cs)
    tong = 0
    if N < 2:                                           # khởi tạo
        return tong
    for i in range(N - 1):
        for j in range(i + 1, N):
            gamma, so = tron_dem_giao(Cs[i], Cs[j])     # đếm giao
            tong += so
            if dat_nguong(gamma, len(Cs[i]), len(Cs[j]), a, c):  # kiểm ngưỡng
                xuat((i + 1, j + 1))                    # xuất cặp
    return tong


# Ba tập của Ví dụ 01.5
Cs = [sorted(set("acdfg")), sorted(set("bcdegh")), sorted(set("acdfg"))]
R = []
tong = xet_moi_cap(Cs, 1, 2, R.append)                  # tau = 1/2
print(R, tong)                                          # [(1, 3)] 19
```

<!-- note-topic-id: lec-01-topic-09 -->
### 3.4 Tính đúng và chi phí

Ví dụ 01.5 cho đúng $R$ trên một đầu vào; mệnh đề sau chứng minh điều đó cho mọi đầu vào của Định nghĩa 01.9 có ngưỡng hữu tỷ.

::: proposition Mệnh đề 01.12 (Tính đúng của Thuật toán 01.11)
**Giả thiết.** Đầu vào thuộc miền của Định nghĩa 01.9: $N\ge0$, mọi $C_i$ hữu hạn và không rỗng; ngưỡng hữu tỷ $\tau=a/c$ với $a$, $c$ nguyên, $0\le a\le c$, $c>0$. Bước kiểm ngưỡng của XÉT-MỌI-CẶP trả đúng khi và chỉ khi $\mathrm{SIM}(C_i,C_j)\ge\tau$.

**Kết luận.** XÉT-MỌI-CẶP dừng sau đúng $\binom N2$ vòng và xuất đúng tập $R$, mỗi cặp một lần.
:::

::: proof
Chứng minh dùng một bất biến vòng lặp trên tập các cặp đã xét. Gọi $\mathcal S_\ell$ là tập $\ell$ cặp được xét đầu tiên và $\mathcal O_\ell$ là tập các cặp đã xuất sau $\ell$ vòng.

**Mỗi cặp được xét đúng một vòng.** Mỗi vòng ứng với giá trị $(i,j)$ của hai biến lặp, với $1\le i\le N-1$ và $i+1\le j\le N$. Điều kiện đó tương đương $1\le i<j\le N$, nên các vòng ứng một–một với các cặp của Định nghĩa 01.9. Số vòng là
$$
\sum_{i=1}^{N-1}(N-i)=\frac{N(N-1)}{2}=\binom N2,
$$
hữu hạn, nên thuật toán dừng.

**Khởi tạo.** Bất biến cần giữ là: $\mathcal O_\ell=R\cap\mathcal S_\ell$, và mỗi cặp của $\mathcal O_\ell$ đã được xuất đúng một lần. Với $\ell=0$, $\mathcal S_0=\mathcal O_0=\varnothing$, nên bất biến đúng.

**Duy trì.** Giả sử bất biến đúng sau $\ell$ vòng, và vòng $\ell+1$ xét cặp $(i,j)$. Theo phần đầu của chứng minh, $(i,j)\notin\mathcal S_\ell$, nên $(i,j)$ chưa được xuất. Bước đếm giao cho $\gamma$, rồi bước kiểm ngưỡng quyết định đúng theo giả thiết:

- nếu $\mathrm{SIM}(C_i,C_j)\ge\tau$ thì $(i,j)\in R$, bước xuất cặp xuất $(i,j)$ một lần, và $\mathcal O_{\ell+1}=(R\cap\mathcal S_\ell)\cup\{(i,j)\}=R\cap\mathcal S_{\ell+1}$;
- nếu $\mathrm{SIM}(C_i,C_j)<\tau$ thì $(i,j)\notin R$, thuật toán không xuất, và $\mathcal O_{\ell+1}=R\cap\mathcal S_\ell=R\cap\mathcal S_{\ell+1}$.

Các cặp đã xuất trước đó không bị xuất lại, nên bất biến đúng sau vòng $\ell+1$.

**Kết thúc.** Sau $\binom N2$ vòng, $\mathcal S_\ell$ là toàn bộ tập cặp $1\le i<j\le N$, nên $\mathcal O_\ell=R$, mỗi cặp một lần. Khi $N<2$, bước khởi tạo trả rỗng, và $R=\varnothing$ theo Định nghĩa 01.9. $\square$
:::

![Sáu cặp của bốn tài liệu xếp theo thứ tự xét; ba cặp đầu thuộc phần đã xét, ba cặp sau thuộc phần chưa xét; kết quả đang có gồm đúng các cặp đạt ngưỡng trong phần đã xét.](img/lec-01/danh-gia-tinh-dung.svg)

Hình chụp trạng thái sau $\ell=3$ vòng với $N=4$: $\mathcal S_3=\{(1,2),(1,3),(1,4)\}$, và kết quả đang có là $R\cap\mathcal S_3$. Bất biến là tính chất chung của mọi trạng thái như vậy, với $\ell=0,1,\ldots,6$; cột "Kết quả sau vòng" của Ví dụ 01.5 là $R\cap\mathcal S_\ell$ với $\ell=0,1,2,3$.

Bước duy trì dùng giả thiết kiểm ngưỡng chính xác để chia hai trường hợp. Bổ đề sau chứng minh bước đếm giao trả đúng $\gamma$.

::: lemma Bổ đề 01.13 (Thủ tục trộn đếm đúng giao)
**Giả thiết.** $C$ và $C'$ là hai danh sách tăng ngặt trên một tập có thứ tự toàn phần; một phép so sánh hai phần tử trả một trong ba kết quả $<$, $=$, $>$.

**Kết luận.** TRỘN-ĐẾM-GIAO($C$, $C'$) dừng sau ít nhất $\min(\lvert C\rvert,\lvert C'\rvert)$ và không quá $\lvert C\rvert+\lvert C'\rvert$ lần so, và trả $\gamma=\lvert C\cap C'\rvert$.
:::

::: proof
Ta đếm số lần so qua số bước tiến của hai con trỏ, rồi chứng minh giá trị trả về bằng một bất biến.

**Số lần so.** Mỗi lần so tiến ít nhất một con trỏ, và hai con trỏ tiến tổng cộng không quá $\lvert C\rvert+\lvert C'\rvert$ bước, nên có không quá $\lvert C\rvert+\lvert C'\rvert$ lần so. Thủ tục chỉ dừng khi một con trỏ đã đi hết danh sách của nó, và mỗi lần so tiến mỗi con trỏ nhiều nhất một bước, nên có ít nhất $\min(\lvert C\rvert,\lvert C'\rvert)$ lần so.

**Bất biến của thủ tục.** Gọi phần tử *đã qua* là phần tử đứng trước con trỏ trên danh sách của nó. Bất biến: mọi phần tử đã qua của mỗi danh sách nhỏ hơn phần tử đang trỏ của danh sách kia, và $\gamma$ bằng số phần tử chung trong các phần tử đã qua. Ban đầu chưa có phần tử nào đã qua và $\gamma=0$. Nếu $w<w'$: các phần tử đã qua của $C'$ nhỏ hơn $w$ theo bất biến, các phần tử còn lại của $C'$ không nhỏ hơn $w'>w$, nên $w\notin C'$ và giữ nguyên $\gamma$ là đúng; vì $C$ tăng ngặt, phần tử đang trỏ mới của $C$ lớn hơn $w$, nên bất biến được giữ. Trường hợp $w>w'$ đối xứng. Nếu $w=w'$: phần tử này chung và được đếm một lần; hai danh sách tăng ngặt nên bất biến được giữ.

**Khi dừng, $\gamma=\lvert C\cap C'\rvert$.** Khi một danh sách, chẳng hạn $C$, đã đi hết, mọi phần tử còn lại $z$ của $C'$ không nhỏ hơn phần tử đang trỏ của $C'$, mà phần tử này lớn hơn mọi phần tử của $C$ theo bất biến; vậy $z\notin C$. Do đó $\gamma=\lvert C\cap C'\rvert$. $\square$
:::

Với $\gamma=\lvert C_i\cap C_j\rvert$ từ Bổ đề 01.13 và $\lvert C_i\cup C_j\rvert=\lvert C_i\rvert+\lvert C_j\rvert-\gamma$, ĐẠT-NGƯỠNG trả đúng khi và chỉ khi $\mathrm{SIM}(C_i,C_j)\ge\tau$ theo Mệnh đề 01.10(e). Đó là giả thiết kiểm ngưỡng chính xác của Mệnh đề 01.12, nên Thuật toán 01.11 xuất đúng $R$ trên mọi đầu vào của Định nghĩa 01.9 có ngưỡng hữu tỷ $\tau=a/c$.

::: proposition Mệnh đề 01.14 (Chi phí của xét mọi cặp)
**Giả thiết.** Mỗi $C_i$ là danh sách tăng ngặt, không rỗng, có không quá $L$ phần tử; mọi tập nằm trong bộ nhớ; chi phí đếm bằng số lần so phần tử.

**Kết luận.**

- (a) Thuật toán 01.11 dùng không quá $\binom N2\cdot2L=N(N-1)L$ lần so phần tử, tức $O(N^2L)$ trong trường hợp xấu nhất.
- (b) Trên mọi đầu vào, thuật toán dùng ít nhất $\binom N2$ lần so phần tử, tức $\Omega(N^2)$ cả trong trường hợp tốt nhất.
- (c) Ngoài các tập đầu vào, bộ nhớ làm việc là $O(1)$, vì mỗi cặp được xuất ngay.
:::

::: proof
Ta đếm số vòng, rồi chặn số lần so của mỗi vòng bằng Bổ đề 01.13.

**Số vòng.** Theo Mệnh đề 01.12, bước đếm giao chạy đúng $\binom N2$ lần.

**Cận trên.** Theo Bổ đề 01.13, vòng xét $(i,j)$ dùng không quá $\lvert C_i\rvert+\lvert C_j\rvert\le2L$ lần so, nên tổng không quá $\binom N2\cdot2L=\frac{N(N-1)}{2}\cdot2L=N(N-1)L\le N^2L$.

**Cận dưới.** Theo Bổ đề 01.13, mỗi vòng dùng ít nhất $\min(\lvert C_i\rvert,\lvert C_j\rvert)\ge1$ lần so, nên tổng ít nhất $\binom N2$.

**Bộ nhớ.** Ngoài các tập, thuật toán chỉ giữ $i$, $j$, $\gamma$ và hai con trỏ. $\square$
:::

Trên ba tập của Ví dụ 01.5, với $L=6$, cận là $N(N-1)L=3\cdot2\cdot6=36$, còn số đo là 19.

::: example Ví dụ 01.6 (Kho một triệu tài liệu)
**Dữ kiện.** $N=10^6$ tài liệu; giả sử mọi tập shingle có đúng $L=500$ phần tử và máy thực hiện $10^9$ lần so phần tử mỗi giây.

**Số vòng.** $\binom{10^6}{2}=499\,999\,500\,000$ (Mệnh đề 01.12).

**Số lần so phần tử.** Theo Bổ đề 01.13, mỗi vòng dùng từ $\min(500,500)=500$ đến $2L=1000$ lần so. Tổng nằm giữa $499\,999\,500\,000\cdot500=249\,999\,750\,000\,000\approx2{,}5\times10^{14}$ và $N(N-1)L=499\,999\,500\,000\,000\approx5\times10^{14}$ (Mệnh đề 01.14(a)).

**Thời gian.** Cận dưới $249\,999\,750\,000\,000/10^9=249\,999{,}75$ giây, tức $249\,999{,}75/86\,400\approx2{,}89$ ngày; cận trên $499\,999{,}5$ giây, khoảng $5{,}79$ ngày.

**Diễn giải.** Mọi tập nằm trong bộ nhớ, nên giới hạn nằm ở khối lượng tính toán. Riêng cận dưới đã gần ba ngày.
:::

::: remark Nhận xét 01.15 (Trong thực hành: chi phí truyền thông trên nhiều máy)
Mệnh đề 01.14 đếm phép so phần tử khi mọi tập nằm trong bộ nhớ của một máy. Khi công việc chia trên nhiều máy, một hệ thống thật còn đếm chi phí truyền thông (communication cost) bằng tổng dữ liệu vào ra của mọi tác vụ: với mô hình MapReduce, đó là kích thước tệp đầu vào, cộng hai lần tổng kích thước các tệp chuyển từ tác vụ Map sang tác vụ Reduce, cộng kích thước đầu ra (CS246 01-intro, trang chiếu 67–69).
:::

::: exercise Bài tập 01.4 (Vòng lặp trong bắt đầu từ $j=1$)
Trong Thuật toán 01.11, vòng lặp trong bị sửa thành $j=1,\ldots,N$. Chạy thuật toán đã sửa với $N=2$, $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$ (nên $\mathrm{SIM}(C_1,C_2)=3/8$) và $\tau=1/4$. Chỉ ra phần của Định nghĩa 01.9 bị vi phạm và phần của chứng minh Mệnh đề 01.12 không còn đúng.
:::

::: hint
Tính $\mathrm{SIM}(C_1,C_1)$ và liệt kê các giá trị $(i,j)$ mà hai vòng lặp đi qua.
:::

::: solution
**Vết chạy.** Vòng lặp ngoài chỉ có $i=1$. Với $j=1$: $\mathrm{SIM}(C_1,C_1)=1\ge1/4$, xuất $(1,1)$. Với $j=2$: $\mathrm{SIM}(C_1,C_2)=3/8\ge1/4$, xuất $(1,2)$. Đầu ra là $\{(1,1),(1,2)\}$.

**Vi phạm đặc tả.** $(1,1)$ không thỏa $i<j$. Với $N\ge3$, thuật toán còn xuất cả $(1,2)$ và $(2,1)$ khi cặp đó đạt ngưỡng, nên một cặp xuất hiện hai lần. Vì mọi $C_i$ không rỗng, $\mathrm{SIM}(C_i,C_i)=1\ge\tau$ với mọi $\tau\in[0,1]$, nên cặp tự so luôn được xuất.

**Phần hỏng của chứng minh.** Phần "mỗi cặp được xét đúng một vòng": các vòng không còn ứng một–một với các cặp $1\le i<j\le N$.

**Kiểm tra lại.** Theo Định nghĩa 01.9, $R=\{(1,2)\}$; đầu ra đã sửa có thêm $(1,1)$.
:::

::: exercise Bài tập 01.5 (Mọi ngưỡng giữ một cặp)
Cặp $(1,2)$ có $\lvert C_1\cap C_2\rvert=3$, $\lvert C_1\cup C_2\rvert=8$, nên $\mathrm{SIM}(C_1,C_2)=3/8$. Xác định mọi $\tau\in[0,1]$ để $(1,2)\in R$, và viết phép so số nguyên tương ứng khi $\tau=a/c$.
:::

::: hint
Định nghĩa 01.9 dùng dấu $\ge$; phép so số nguyên lấy từ Mệnh đề 01.10(e).
:::

::: solution
**Tập ngưỡng.** $(1,2)\in R$ khi và chỉ khi $3/8\ge\tau$, tức $\tau\in[0,3/8]$, kể cả $\tau=3/8$.

**Phép so số nguyên.** Theo Mệnh đề 01.10(e) với $\lvert C_1\cap C_2\rvert=3$, $\lvert C_1\cup C_2\rvert=8$: $3c\ge8a$.

**Kiểm tra lại.** $\tau=3/8$: $3\cdot8=24\ge8\cdot3=24$, cặp được giữ; $\tau=2/5$: $3\cdot5=15<8\cdot2=16$, cặp bị loại, đúng vì $2/5>3/8$.
:::

**Câu hỏi tự kiểm tra.**

1. Ở bước duy trì của chứng minh Mệnh đề 01.12, giả thiết nào cho phép kết luận $(i,j)\notin R$ khi thuật toán không xuất $(i,j)$? Nêu điều gì hỏng khi giả thiết đó sai.
2. Với $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$ và $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$, tính số lần so của TRỘN-ĐẾM-GIAO($C_1$, $C_4$), giá trị $\gamma$ và $\mathrm{SIM}(C_1,C_4)$.
3. Kho tăng từ $10^6$ lên $10^7$ tài liệu. Tính số vòng của Thuật toán 01.11 tăng bao nhiêu lần.

::: solution Lời giải câu hỏi tự kiểm tra
1. Giả thiết kiểm ngưỡng chính xác: bước kiểm ngưỡng trả sai khi và chỉ khi $\mathrm{SIM}(C_i,C_j)<\tau$. Khi phép so làm tròn, một cặp có $\mathrm{SIM}=\tau$ có thể không được xuất dù thuộc $R$, và đẳng thức $\mathcal O_{\ell+1}=R\cap\mathcal S_{\ell+1}$ hỏng.
2. Các lần so: a–b, c–b, c–c, d–d, f–e, f–h, g–h; sau lần so thứ 7, $C_1$ hết. Vậy 7 lần so, $\gamma=2$, $\lvert C_1\cup C_4\rvert=5+5-2=8$, $\mathrm{SIM}(C_1,C_4)=2/8=1/4$.
3. $\binom{10^7}{2}\big/\binom{10^6}{2}=10\cdot\dfrac{10^7-1}{10^6-1}\approx100{,}0001$: khoảng 100 lần, vì số vòng tăng theo bình phương của $N$.
:::

Thuật toán 01.11 trả đúng $R$, nhưng với một triệu tài liệu 500 phần tử và $10^9$ lần so mỗi giây, phần xét cặp cần ít nhất khoảng $2{,}89$ ngày (Ví dụ 01.6). Số vòng $\binom N2$ không phụ thuộc dữ liệu và mỗi vòng tốn ít nhất một lần so (Mệnh đề 01.14(b)), nên muốn giảm tổng thời gian, phải giảm số cặp được kiểm.

## 4. Ứng viên và xác minh

Với bốn tập $C_1,\ldots,C_4$ và $\tau=1/2$ của ví dụ sau Định nghĩa 01.9, Thuật toán 01.11 xét đủ $\binom42=6$ cặp, dùng 39 lần so và trả $R=\{(1,3),(2,4)\}$. Giả sử một bước chọn nhanh chỉ đề cử hai cặp $(1,2)$ và $(1,3)$ là đáng kiểm. Chúng ta muốn biết kiểm riêng các cặp được đề cử tốn bao nhiêu, đầu ra khác $R$ ở đâu, và khi nào nó bằng $R$.

<!-- note-topic-id: lec-01-topic-10 -->
### 4.1 Xác minh một tập ứng viên

Ý tưởng là chọn trước một tập **cặp ứng viên** (candidate pair) $A$ nhỏ hơn nhiều so với $\binom N2$, rồi chỉ tính $\mathrm{SIM}$ chính xác trên các cặp của $A$; bước tính chính xác này gọi là **xác minh** (verification). Thuật toán xác minh tương tự XÉT-MỌI-CẶP, nhưng khác ở chỗ vòng lặp chạy trên $A$ thay cho mọi cặp $i<j$; bước đếm giao và bước kiểm ngưỡng giữ nguyên.

::: algorithm Thuật toán 01.16 (Xác minh ứng viên, XÁC-MINH)
**Đầu vào.** Tập ứng viên $A$ gồm các cặp $(i,j)$ với $1\le i<j\le N$; $C_1,\ldots,C_N$ và $\tau=a/c$ như Thuật toán 01.11.

**Đầu ra.** Các cặp của $\widehat R$, tập các cặp của $A$ đạt ngưỡng, xuất dần, mỗi cặp một lần.

**Các bước.**

- XÁC-MINH($A$, $C_1,\ldots,C_N$, $\tau$): với mỗi $(i,j)\in A$:
  - *đếm giao:* $\gamma\leftarrow$ TRỘN-ĐẾM-GIAO($C_i$, $C_j$);
  - *kiểm ngưỡng:* nếu ĐẠT-NGƯỠNG($\gamma$, $\lvert C_i\rvert$, $\lvert C_j\rvert$, $\tau$) trả đúng, *xuất cặp* $(i,j)$.

**Dừng.** Vòng lặp chạy đúng $\lvert A\rvert$ vòng.

**Chi phí.** Không quá $2L\lvert A\rvert$ lần so phần tử theo Bổ đề 01.13, cộng chi phí tạo $A$, tính riêng.
:::

::: example Ví dụ 01.7 (Xác minh trên bốn tập)
**Dữ kiện.** $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$, $C_3=C_1$, $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$; $\tau=1/2$; $A=\{(1,2),(1,3)\}$.

**Tập đúng.** $R=\{(1,3),(2,4)\}$, tính ở ví dụ sau Định nghĩa 01.9.

**Xác minh $(1,2)$.** Đếm giao: $\gamma=3$ sau 7 lần so (Ví dụ 01.5). Kiểm ngưỡng: $3\cdot2=6<1\cdot8=8$, loại.

**Xác minh $(1,3)$.** Đếm giao: $\gamma=5$ sau 5 lần so. Kiểm ngưỡng: $5\cdot2=10\ge1\cdot5=5$, xuất.

**Kết quả.** $\widehat R=\{(1,3)\}$ sau $7+5=12$ lần so, so với 39 lần so của Thuật toán 01.11 trên bốn tập. Cặp $(2,4)$ của $R$ không có trong $A$ nên không được xét.
:::

Hàm `xac_minh` cài Thuật toán 01.16 và gọi lại hai hàm con `tron_dem_giao`, `dat_nguong` của Mục 3.3.

```python fold
def xac_minh(A, Cs, a, c, xuat):
    """XÁC-MINH: chỉ kiểm các cặp ứng viên (i, j) của A, đánh số từ 1;
    ngưỡng tau = a/c với a, c nguyên.

    Gọi lại hai hàm con của XÉT-MỌI-CẶP; trả tổng số lần so phần tử.
    """
    tong = 0
    for (i, j) in sorted(A):
        Ci, Cj = Cs[i - 1], Cs[j - 1]
        gamma, so = tron_dem_giao(Ci, Cj)               # đếm giao
        tong += so
        if dat_nguong(gamma, len(Ci), len(Cj), a, c):   # kiểm ngưỡng
            xuat((i, j))                                # xuất cặp
    return tong


# Bốn tập và tập ứng viên của Ví dụ 01.7
Cs4 = [sorted(set(s)) for s in ("acdfg", "bcdegh", "acdfg", "bcdeh")]
R_mu = []
tong = xac_minh({(1, 2), (1, 3)}, Cs4, 1, 2, R_mu.append)   # tau = 1/2
print(R_mu, tong)                                       # [(1, 3)] 12
```

Cặp $(1,2)$ của Ví dụ 01.7 là một **ứng viên giả** (dương giả, false positive) của bước chọn ứng viên: được chọn nhưng không đạt ngưỡng, và bước xác minh loại nó. Cặp $(2,4)$ là một **cặp bỏ sót** (âm giả, false negative): đạt ngưỡng nhưng không được chọn, và không bước nào sau đó tìm lại được nó.

![Sáu cặp của bốn tập C₁–C₄. Vòng A chứa (1,2), (1,3); vòng R chứa (1,3), (2,4); phần chung (1,3) là tập trả về. (1,2) ghi "ứng viên giả, bị loại", (2,4) ghi "cặp bỏ sót"; (1,4), (2,3), (3,4) nằm ngoài hai vòng.](img/lec-01/ung-vien-xac-minh.svg)

Hình đặt sáu cặp của Ví dụ 01.7 vào hai vòng: $A$ là các cặp được xác minh, $R$ là các cặp đạt ngưỡng. Bước xác minh chỉ nhìn bên trong vòng $A$, nên nó trả đúng phần chung $\{(1,3)\}$ và loại $(1,2)$; cặp $(2,4)$ nằm ngoài $A$ nên không bao giờ được xét. Mệnh đề sau phát biểu điều đó cho mọi tập $A$.

::: proposition Mệnh đề 01.17 (Xác minh ứng viên)
**Giả thiết.** $R$ là tập của Định nghĩa 01.9; $A$ là một tập bất kỳ các cặp $(i,j)$ với $1\le i<j\le N$; $\widehat R$ là tập các cặp do Thuật toán 01.16 xuất.

**Kết luận.**

- (a) $\widehat R=A\cap R$.
- (b) $\widehat R\subseteq R$: mọi cặp được trả đều đạt ngưỡng.
- (c) $\widehat R=R$ khi và chỉ khi $R\subseteq A$.
:::

::: proof
Ta chứng minh (a) từ tính đúng của bước kiểm ngưỡng, rồi suy (b), (c) từ (a).

**(a).** Theo Bổ đề 01.13 và Mệnh đề 01.10(e), bước kiểm ngưỡng trả đúng khi và chỉ khi $\mathrm{SIM}(C_i,C_j)\ge\tau$. Vậy $(i,j)\in\widehat R$ khi và chỉ khi $(i,j)\in A$ và $\mathrm{SIM}(C_i,C_j)\ge\tau$, tức $(i,j)\in A$ và $(i,j)\in R$ theo Định nghĩa 01.9.

**(b).** Suy từ (a) vì $A\cap R\subseteq R$.

**(c), chiều đảo.** Nếu $R\subseteq A$ thì $A\cap R=R$, nên $\widehat R=R$ theo (a).

**(c), chiều thuận.** Nếu $\widehat R=R$ thì $R=A\cap R\subseteq A$. $\square$
:::

Bước xác minh không bù được cặp bỏ sót: theo Mệnh đề 01.17(a), một cặp của $R\setminus A$ không có mặt trong đầu ra, dù phép kiểm chính xác đến đâu. Muốn bớt cặp bỏ sót, bước chọn ứng viên phải đề cử nhiều cặp hơn, và chi phí xác minh $2L\lvert A\rvert$ tăng theo.

Khi $2L\lvert A\rvert<\binom N2$, xác minh dùng ít lần so hơn xét mọi cặp trên mọi đầu vào, chưa kể chi phí tạo $A$, vì xét mọi cặp cần ít nhất $\binom N2$ lần so (Mệnh đề 01.14(b)). Bộ nhớ làm việc như Thuật toán 01.11, cộng chỗ cho $A$ nếu $A$ được lưu.

<!-- note-topic-id: lec-01-topic-11 -->
### 4.2 Độ thu hồi

Khi $R\not\subseteq A$, đầu ra chỉ chứa một phần của $R$, và chúng ta cần một đại lượng đo phần đó; bài toán $k$ hàng xóm gần nhất cần đại lượng tương tự.

::: definition Định nghĩa 01.18 (Độ thu hồi)
- (a) Với bài toán tìm cặp gần trùng, khi $R\ne\varnothing$, **độ thu hồi** (recall) của đầu ra $\widehat R$ là $\lvert\widehat R\cap R\rvert/\lvert R\rvert$.
- (b) Với bài toán $k$ hàng xóm gần nhất, cho véc-tơ truy vấn $\mathbf y$, tập $\mathcal N_k(\mathbf y)$ của Định nghĩa 01.2 và tập $\widehat{\mathcal N}_k(\mathbf y)$ gồm $k$ chỉ số phân biệt do một phương pháp trả về, **độ thu hồi tại $k$** (recall@k) là
$$
\operatorname{recall@}k(\mathbf y)=\frac{\lvert\widehat{\mathcal N}_k(\mathbf y)\cap\mathcal N_k(\mathbf y)\rvert}{k}.
$$
:::

Khi xác minh chính xác, $\widehat R\subseteq R$ theo Mệnh đề 01.17(b), nên độ thu hồi ở (a) bằng $\lvert\widehat R\rvert/\lvert R\rvert$; Ví dụ 01.7 cho $1/2$.

::: exercise Bài tập 01.6 (Bộ lọc và xác minh chính xác)
Một bộ lọc chọn tập ứng viên $A$ nhưng không bảo đảm chọn mọi cặp đạt ngưỡng. Bước sau tính Jaccard chính xác cho mọi cặp trong $A$. Xác định đầu ra của bước sau theo $A$ và $R$, và nêu điều kiện cần thêm để đầu ra bằng tập $R$ của Định nghĩa 01.9.
:::

::: hint
Dùng Mệnh đề 01.17(a), (c) và cặp $(2,4)$ của Ví dụ 01.7.
:::

::: solution
**Đầu ra.** Theo Mệnh đề 01.17(a), đầu ra là $A\cap R$; theo (c), đầu ra bằng $R$ khi và chỉ khi $R\subseteq A$, và bộ lọc không bảo đảm điều này.

**Phản ví dụ.** Ở Ví dụ 01.7, $(2,4)\in R\setminus A$ không bao giờ được xác minh, nên đầu ra $\{(1,3)\}$ khác $R=\{(1,3),(2,4)\}$.

**Điều kiện cần thêm.** Hoặc bộ lọc bảo đảm $R\subseteq A$, hoặc đặc tả được đổi sang gần đúng, nêu độ thu hồi $\lvert\widehat R\cap R\rvert/\lvert R\rvert$ chấp nhận được (Định nghĩa 01.18(a)).

**Kiểm tra lại.** Phép kiểm chính xác bảo đảm (b) của Mệnh đề 01.17: mọi cặp được trả đều đạt ngưỡng; ở Ví dụ 01.7, $\{(1,3)\}\subseteq R$.
:::

**Câu hỏi tự kiểm tra.**

1. Với bốn tập $C_1,\ldots,C_4$, $\tau=1/2$ và $A=\{(1,3),(2,4),(3,4)\}$, tính $\widehat R$, số lần so của XÁC-MINH và độ thu hồi.
2. Trong chứng minh Mệnh đề 01.17(c), giải thích vì sao $\widehat R=R$ kéo theo $R\subseteq A$.

::: solution Lời giải câu hỏi tự kiểm tra
1. $(1,3)$: 5 lần so, $\gamma=5$, xuất. $(2,4)$: các lần so b–b, c–c, d–d, e–e, g–h, h–h, tức 6 lần so, $\gamma=5$, $5\cdot2=10\ge1\cdot6=6$, xuất. $(3,4)$: 7 lần so, $\gamma=2$, $4<8$, loại. Vậy $\widehat R=\{(1,3),(2,4)\}=R$ sau $5+6+7=18$ lần so; độ thu hồi bằng 1, vì $R\subseteq A$.
2. Theo (a), $\widehat R=A\cap R$. Nếu $\widehat R=R$ thì $R=A\cap R$, và mọi tập có dạng $A\cap R$ là tập con của $A$.
:::

Mệnh đề 01.17 nêu điều kiện $R\subseteq A$ mà tập ứng viên phải thỏa; ở Ví dụ 01.7, $A$ thiếu $(2,4)$ nên độ thu hồi chỉ là $1/2$.

## 5. Các giới hạn khác và bản đồ học phần

Ba bài toán dưới đây lần lượt vượt ba thành phần của ngân sách (Định nghĩa 01.7): số lượt đọc dữ liệu, dung lượng lưu trữ và số lần truyền khối.

<!-- note-topic-id: lec-01-topic-12 -->
### 5.1 Dòng dữ liệu

Một máy tìm kiếm nhận liên tục các bản ghi `(user, query, time)`: người dùng, truy vấn và thời điểm. Nó muốn biết, trong tháng vừa qua, một người dùng điển hình lặp lại bao nhiêu phần trong các truy vấn của mình, nhưng chỉ được lưu $1/10$ số bản ghi. Đây là một bài toán trên **dòng dữ liệu** (data stream): bản ghi đến liên tục, mỗi bản ghi được xử lý một lần khi đến, và trạng thái giữ lại phải vừa bộ nhớ. Cách tự nhiên là giữ mỗi bản ghi với xác suất $1/10$; ví dụ sau tính đại lượng mà cách này đo được.

::: example Ví dụ 01.8 (Mẫu theo từng truy vấn)
**Dữ kiện.** Trong tháng, một người dùng có $\mu_1$ truy vấn xuất hiện đúng một lần và $\mu_2$ truy vấn xuất hiện đúng hai lần; không truy vấn nào xuất hiện quá hai lần. Mỗi bản ghi được giữ độc lập với xác suất $1/10$ (Leskovec và cộng sự 2020, §4.2.1, tr. 136–137).

**Tỷ lệ cần đo.** Tỷ lệ lặp là số truy vấn lặp chia số truy vấn khác nhau của người dùng: $\mu_2/(\mu_1+\mu_2)$.

**Một truy vấn lặp trên mẫu.** Cả hai lần có mặt với xác suất $(1/10)^2=1/100$; đúng một lần có mặt với xác suất $2\cdot\frac1{10}\cdot\frac9{10}=18/100$.

**Số đếm kỳ vọng trên mẫu.** Kỳ vọng số truy vấn xuất hiện hai lần là $\mu_2/100$; kỳ vọng số truy vấn xuất hiện một lần là $\mu_1/10+18\mu_2/100$.

**Tỷ số trên mẫu.** Trên mẫu, tỷ lệ lặp là số truy vấn có hai lần trong mẫu chia số truy vấn khác nhau có trong mẫu; thay mỗi số bằng kỳ vọng của nó được
$$
\frac{\mu_2/100}{\mu_2/100+\mu_1/10+18\mu_2/100}=\frac{\mu_2}{10\mu_1+19\mu_2}.
$$

**Thế số.** Với $\mu_1=\mu_2=10$, tỷ lệ cần đo là $10/20=1/2$, còn tỷ số trên mẫu là $10/290=1/29$. Với $\mu_1,\mu_2>0$, tỷ số trên mẫu luôn nhỏ hơn tỷ lệ cần đo, vì $10\mu_1+19\mu_2>\mu_1+\mu_2$.
:::

Sai lệch đến từ đơn vị lấy mẫu: câu hỏi nói về từng người dùng, còn mẫu chọn từng bản ghi nên làm vỡ các cặp truy vấn lặp. Nếu chọn $1/10$ số người dùng và giữ mọi truy vấn của họ, mỗi người dùng được giữ có đủ lịch sử, và tỷ lệ lặp tính trên người đó bằng $\mu_2/(\mu_1+\mu_2)$.

<!-- note-topic-id: lec-01-topic-13 -->
### 5.2 Nén dữ liệu

Một số đếm trả lời được một câu hỏi về nhật ký, nhưng không dựng lại được nhật ký. Khi dữ liệu phải được lưu để đọc lại, yêu cầu là giảm dung lượng lưu trữ mà vẫn khôi phục được dữ liệu với mức chính xác cho trước.

::: definition Định nghĩa 01.19 (Nén không mất thông tin và nén có mất thông tin)
Một **bộ nén** (compressor) gồm bộ mã hóa $\mathrm{enc}$ biến dữ liệu $x$ thành chuỗi bit $\mathrm{enc}(x)$ và bộ giải mã $\mathrm{dec}$ biến chuỗi bit đó thành dữ liệu $\mathrm{dec}(\mathrm{enc}(x))$.

- Bộ nén là **không mất thông tin** (lossless) khi $\mathrm{dec}(\mathrm{enc}(x))=x$ với mọi $x$ trong miền đầu vào.
- Bộ nén là **có mất thông tin** (lossy) khi $\mathrm{dec}(\mathrm{enc}(x))$ được phép khác $x$, miễn thỏa một tiêu chí chất lượng mà ứng dụng quy định.
- **Dung lượng** của dữ liệu nén gồm $\mathrm{enc}(x)$ cùng mọi thông tin mà bộ giải mã cần nhưng không tự dựng lại được.
:::

Theo Định nghĩa 01.1, đầu ra chấp nhận được của bộ giải mã chỉ có $x$ khi nén không mất thông tin, và là mọi dữ liệu đạt tiêu chí chất lượng khi nén có mất thông tin.

::: example Ví dụ 01.9 (Chuỗi có cụm lặp)
**Dữ kiện.** Chuỗi $x=$ `aabaacabcabcb` gồm 13 ký tự (CMU 15-499, *compression3-lz*, trang chiếu 13).

**Cụm lặp.** `ab` ở các vị trí 2–3, 7–8, 10–11; `abc` ở 7–9 và 10–12. Bộ mã hóa được thay lần lặp sau bằng một tham chiếu tới lần xuất hiện trước.

**Một cách mã.** Thuật toán LZ78 thay mỗi cụm bằng một cặp (chỉ số của cụm đã gặp, ký tự mới), và mã chuỗi này thành 6 cặp `(0,a)(1,b)(1,a)(0,c)(2,c)(5,b)`: 6 cặp thay cho 13 ký tự.

**Đầu ra chấp nhận được.** Với nén không mất thông tin, bộ giải mã phải trả đúng 13 ký tự theo đúng thứ tự.

**Phi ví dụ.** Một bộ mã hóa bỏ hẳn lần lặp thứ hai của `abc` cho bộ giải mã chuỗi `aabaacabcb` gồm 10 ký tự; $\mathrm{dec}(\mathrm{enc}(x))\ne x$, và không có thông tin nào cho biết phải chèn lại ba ký tự ở đâu.
:::

![Dữ liệu mã cùng thông tin giải mã đi vào bộ giải mã và phải khôi phục đúng chuỗi aabaacabcabcb.](img/lec-01/ung-dung-nen-van-ban.svg)

Hình tách hai phần mà bộ giải mã nhận: dữ liệu mã và thông tin giải mã; theo Định nghĩa 01.19, dung lượng tính cả hai phần.

<!-- note-topic-id: lec-01-topic-14 -->
### 5.3 Dữ liệu trên đĩa

Một tệp bản ghi chiếm $F$ khối trên đĩa, và cần trả mọi bản ghi có một giá trị khóa cho trước. Quét cả tệp tốn $F$ lần truyền khối (Mệnh đề 01.5(a)), dù chỉ vài bản ghi có khóa đó. Sắp xếp một tệp lớn hơn $M$ khối và **kết nối** (join), tức ghép hai bảng theo thuộc tính chung, cũng được đo bằng số lần truyền khối.

Tra cứu theo khóa cần một cấu trúc chỉ ra bản ghi có khóa cho trước nằm ở đâu. Một cấu trúc như vậy dùng hàm băm.

::: definition Định nghĩa 01.20 (Hàm băm và chỉ mục băm)
- Một **hàm băm** (hash function) $h$ nhận một **khóa băm** (hash-key) và trả một **số thùng** (bucket number), một số nguyên trong $\{0,1,\ldots,B-1\}$, với $B$ là số thùng.
- Một **chỉ mục** (index) trên một trường của tệp bản ghi là cấu trúc dữ liệu cho phép, với một giá trị $v$ của trường đó, lấy mọi bản ghi có giá trị $v$ ở trường đó mà không đọc mọi bản ghi của tệp.
- Một **chỉ mục băm** (hash index) đặt bản ghi có khóa $x$ vào thùng số $h(x)$, với khóa là giá trị của trường được chỉ mục. Để tìm các bản ghi có khóa $v$, ta tính $h(v)$ rồi chỉ duyệt thùng $h(v)$.
:::

Thùng có thể là một danh sách liên kết trong bộ nhớ hoặc một khối trên đĩa. Chỉ mục băm đúng vì mọi bản ghi có khóa $v$ đều nằm trong thùng $h(v)$; nó nhanh khi mỗi thùng có ít bản ghi.

::: example Ví dụ 01.10 (Chỉ mục băm theo số điện thoại)
**Dữ kiện.** Tệp bản ghi (tên, địa chỉ, số điện thoại) có chỉ mục băm trên trường số điện thoại, và số 800-555-1212 được băm vào thùng 17 (Leskovec và cộng sự 2020, Ví dụ 1.6, tr. 12). Giả sử thêm: tệp có $500\,000$ bản ghi, 100 bản ghi mỗi khối; mỗi thùng của chỉ mục nằm trong một khối trên đĩa và lưu các cặp (số điện thoại, vị trí bản ghi); mảng $B$ đầu thùng nằm trong bộ nhớ.

**Quét cả tệp.** $F=500\,000/100=5000$ khối, nên quét tốn $5000$ lần truyền khối (Mệnh đề 01.5(a)).

**Tra cứu qua chỉ mục.** Tính $h(\text{800-555-1212})=17$ trong bộ nhớ, không truyền khối nào. Đọc khối của thùng 17: 1 lần truyền. So số điện thoại của từng cặp trong thùng với 800-555-1212. Với một bản ghi khớp, đọc khối chứa bản ghi đó: 1 lần truyền. Tổng là $1+1=2$ lần truyền khối.

**Kết quả.** Thùng 17 chứa vị trí của mọi bản ghi có số 800-555-1212, vì $h$ quyết định thùng của chúng; các số khác được băm vào 17 bị phép so loại. Tra cứu tốn 2 thay cho $5000$ lần truyền khối.

**Kiểm tra lại.** Với $r$ bản ghi khớp nằm ở $r$ khối khác nhau, tra cứu tốn $1+r$ lần truyền khối; với $r=1$ được 2.
:::

<!-- note-topic-id: lec-01-topic-15 -->
### 5.4 Bản đồ học phần

Học phần có 13 bài, chia thành năm nhóm theo giới hạn mà mỗi nhóm xử lý.

![Sơ đồ năm nhánh từ Bài 01. Nhánh 1, Bài 02 → 03 → 04: dữ liệu mạng, khối lượng tính toán, bộ nhớ làm việc, dung lượng lưu trữ. Nhánh 2, Bài 05 → 06 → 07: khối lượng tính toán, bộ nhớ làm việc, độ trễ truy vấn, chất lượng. Nhánh 3, Bài 08 → 09: lượt quét, bộ nhớ làm việc, chất lượng. Nhánh 4, Bài 10 → 11: dung lượng lưu trữ, chất lượng. Nhánh 5, Bài 12 → 13: số lần truyền khối, lượt quét, bộ nhớ làm việc.](img/lec-01/ban-do-hoc-phan.svg)

Trên mỗi nhánh, các bài được học theo thứ tự mũi tên; dòng nghiêng ghi các đại lượng của Định nghĩa 01.7 mà nhánh đó phải giữ trong ngân sách, là hợp các đại lượng của các bài trong nhánh ở bảng sau.

| Bài | Phương pháp chính | Giới hạn và thuộc tính cần đánh giá |
|---:|---|---|
| 02 | MapReduce: đếm từ, hàm Combine, nhân ma trận–véc-tơ, nhân hai ma trận | dữ liệu mạng; máy hỏng (Nhận xét 01.3), mỗi đóng góp được tính đúng một lần |
| 03 | PageRank: phép lặp lũy thừa, bù nút cụt, bước dịch chuyển, một vòng MapReduce, chia khối | khối lượng tính toán và bộ nhớ làm việc của mỗi vòng lặp |
| 04 | PageRank theo chủ đề, TrustRank, khối lượng rác, HITS | dung lượng lưu trữ các véc-tơ điểm theo chủ đề |
| 05 | tập shingle, chữ ký MinHash | bộ nhớ làm việc: dãy ngắn thay cho tập $L$ phần tử |
| 06 | băm nhạy cảm cục bộ (locality-sensitive hashing, LSH): phân dải chữ ký; họ nhạy cảm cho khoảng cách Hamming, góc, Euclid | khối lượng tính toán: tạo tập ứng viên $A$ nhỏ; cặp bỏ sót (Mệnh đề 01.17) |
| 07 | tìm kiếm chùm trên đồ thị, đồ thị thế giới nhỏ phân tầng (HNSW), lượng tử hóa tích, tệp đảo trên phần dư (IVF-PQ) | độ trễ truy vấn, bộ nhớ làm việc; chất lượng: độ thu hồi tại $k$ (Định nghĩa 01.18) |
| 08 | mẫu theo khóa, lấy mẫu hồ chứa, bộ lọc Bloom | lượt quét: một lượt đọc; bộ nhớ làm việc; đơn vị mẫu (Ví dụ 01.8) |
| 09 | Flajolet–Martin, AMS, Count-Min, DGIM, suy giảm mũ | bộ nhớ làm việc; chất lượng: sai số của số đếm trên dòng dữ liệu |
| 10 | Huffman, Huffman thích nghi, mã số học | dung lượng lưu trữ; $\mathrm{dec}(\mathrm{enc}(x))=x$ |
| 11 | LZ77, LZ78, LZW; biến đổi cosine rời rạc và lượng tử hóa | dung lượng lưu trữ; chất lượng: sai khác cho phép khi nén có mất thông tin |
| 12 | B+-Tree, băm tĩnh và băm mở rộng, chỉ mục bitmap, chỉ mục đảo | số lần truyền khối của mỗi truy vấn (Định nghĩa 01.4, 01.20) |
| 13 | sắp xếp–trộn ngoài bộ nhớ, chọn thay thế; kết nối vòng lặp lồng theo khối, kết nối dùng chỉ mục, kết nối trộn, kết nối băm | số lần truyền khối và số lượt (Mệnh đề 01.5); bộ nhớ làm việc $M$ khối |

Mỗi nhóm khắc phục giới hạn của nó bằng một ý tưởng chung, và dùng một phần kiến thức nền riêng:

- **Xử lý phân tán và xếp hạng (Bài 02–04).** Mỗi máy tính toán trên phần dữ liệu của nó, rồi các đóng góp cùng khóa được gom lại. Kiến thức nền: cặp khóa–giá trị, đồ thị và ma trận.
- **Tương đồng và hàng xóm gần (Bài 05–07).** Một dãy ngắn giá trị thay cho tập shingle, rồi băm các dãy đó tạo tập ứng viên $A$ để xác minh. Kiến thức nền: tập hợp, xác suất, véc-tơ và khoảng cách.
- **Dòng dữ liệu và cửa sổ (Bài 08–09).** Mỗi bản ghi được đọc một lần, và thuật toán chỉ giữ một mẫu, một mảng bit hay vài bộ đếm. Kiến thức nền: xác suất và kỳ vọng.
- **Nén dữ liệu (Bài 10–11).** Ký hiệu hay cụm lặp thường gặp nhận mã ngắn. Kiến thức nền: cây, phân phối của ký hiệu, chuỗi và từ điển.
- **Lưu trữ, chỉ mục và kết nối (Bài 12–13).** Dữ liệu được tổ chức bằng cây, bảng băm hay các đoạn đã sắp, sao cho mỗi truy vấn chỉ đọc ít khối. Kiến thức nền: bản ghi, khối, cây và bảng băm.

Trên mỗi nhánh, một bài dùng kết quả của các bài đứng trước nó.

::: exercise Bài tập 01.7 (Số đếm, bản nén và ảnh)
- (a) Giải thích vì sao một số đếm người dùng khác nhau không thay được bản nén không mất thông tin của nhật ký truy cập.
- (b) Một phương pháp nén ảnh có mất thông tin được báo cáo bằng một con số duy nhất. Nêu hai đại lượng phải báo cùng nhau.
:::

::: hint
Dùng điều kiện $\mathrm{dec}(\mathrm{enc}(x))=x$ và tiêu chí chất lượng của Định nghĩa 01.19.
:::

::: solution
**Câu (a).** Hai nhật ký khác nhau có thể có cùng số người dùng khác nhau, ví dụ cùng hai người nhưng thứ tự các lần truy cập khác nhau. Từ một số đếm, không bộ giải mã nào khôi phục được cả hai nhật ký, nên số đếm không thỏa $\mathrm{dec}(\mathrm{enc}(x))=x$ của Định nghĩa 01.19.

**Câu (b).** Dung lượng bản nén, tính cả thông tin giải mã, và sai khác giữa ảnh khôi phục với ảnh gốc theo tiêu chí đã chọn. Chỉ báo dung lượng thì một bộ nén bỏ hết ảnh cũng "tốt nhất"; chỉ báo sai khác thì bản không nén cũng "tốt nhất".

**Kiểm tra lại.** Câu (a) là phản ví dụ cho tính đơn ánh của $\mathrm{enc}$; câu (b) dùng hai điều kiện cuối của Định nghĩa 01.19.
:::

::: exercise Bài tập 01.8 (Giới hạn, nhóm bài và kiến thức nền)
Với mỗi giới hạn sau, nêu nhóm bài xử lý nó và một phần kiến thức nền cần ôn cho nhóm đó.

- (a) Kho $10^{10}$ véc-tơ 3072 chiều; mỗi truy vấn $k$ hàng xóm gần nhất quét hết kho tốn $10^{10}$ phép tính khoảng cách (Ví dụ 01.2).
- (b) Một kho văn bản như chuỗi `aabaacabcabcb` phải được lưu với dung lượng nhỏ hơn và khôi phục đúng từng ký tự (Mục 5.2).
- (c) Không lưu được một véc-tơ điểm dài nhiều tỷ phần tử cho mỗi người trong một tỷ người dùng (Mục 1.2, hàng xếp hạng theo chủ đề).
:::

::: hint
Xác định trước đầu ra và đại lượng của Định nghĩa 01.7 bị vi phạm, rồi dùng bảng và danh sách nhóm bài của Mục 5.4.
:::

::: solution
**Câu (a).** Đầu ra là $\mathcal N_k(\mathbf y)$ của Định nghĩa 01.2; đại lượng bị vi phạm là khối lượng tính toán của mỗi truy vấn, kéo theo độ trễ truy vấn. Bài 07, nhóm thứ hai của bản đồ học phần. Kiến thức nền: véc-tơ và khoảng cách.

**Câu (b).** Đầu ra là bản nén thỏa $\mathrm{dec}(\mathrm{enc}(x))=x$ (Định nghĩa 01.19); đại lượng là dung lượng lưu trữ. Nhóm Nén dữ liệu, Bài 10–11. Kiến thức nền: cây, phân phối của ký hiệu, chuỗi và từ điển.

**Câu (c).** Đầu ra là điểm của các trang có xét chủ đề; đại lượng bị vi phạm là dung lượng lưu trữ. Bài 04, nhóm đầu của bản đồ học phần. Kiến thức nền: đồ thị và ma trận.

**Kiểm tra lại.** Ba câu rơi vào ba nhóm bài khác nhau nhưng chỉ hai đại lượng của Định nghĩa 01.7: khối lượng tính toán ở Câu (a), dung lượng lưu trữ ở Câu (b) và (c).
:::

**Câu hỏi tự kiểm tra.**

1. Trong Ví dụ 01.8, lấy $\mu_1=20$, $\mu_2=5$. Tính tỷ lệ cần đo và tỷ số trên mẫu theo bản ghi.
2. Trong Ví dụ 01.10, số điện thoại cần tìm có 3 bản ghi, nằm ở 3 khối khác nhau của tệp. Tính số lần truyền khối của tra cứu qua chỉ mục và của quét cả tệp, rồi nêu nhóm bài xử lý loại chi phí này.

::: solution Lời giải câu hỏi tự kiểm tra
1. Tỷ lệ cần đo $5/(20+5)=1/5$; tỷ số trên mẫu $5/(10\cdot20+19\cdot5)=5/295=1/59$.
2. Tra cứu: đọc khối của thùng 17 tốn 1 lần truyền, đọc 3 khối chứa bản ghi tốn 3, tổng $1+3=4$. Quét cả tệp: $F=5000$ lần truyền khối (Mệnh đề 01.5(a)). Đại lượng là số lần truyền khối; nhóm Lưu trữ, chỉ mục và kết nối, Bài 12–13.
:::

Bản đồ gắn mỗi giới hạn của chương với một nhánh, nhưng chưa cho thuật toán nào vượt được các giới hạn đó. Nhánh đầu tiên bắt đầu với bài toán đếm từ trên kho chia trên nhiều máy, nơi dữ liệu mạng và máy hỏng (Nhận xét 01.3) là giới hạn chính.

<!-- note-topic-id: lec-01-topic-16 -->
<!-- note-collapsed -->
## Đọc thêm: Mẫu trùng ngẫu nhiên và suy luận

Giả sử một hệ thống đọc hồ sơ khách sạn của $10^9$ người trong $1000$ ngày và tìm các cặp người đã ở chung khách sạn trong hai ngày khác nhau. Số cặp người là $\binom{10^9}{2}=499\,999\,999\,500\,000\,000$, khoảng $5\times10^{17}$, nên một mẫu rất hiếm ở từng cặp người vẫn có thể xuất hiện nhiều lần chỉ do ngẫu nhiên.

### Hồ sơ lưu trú và mô hình không phối hợp

![Cặp người u, v ở cùng một khách sạn trong ngày s, rồi ở cùng một khách sạn trong ngày t khác s; khách sạn của ngày t có thể khác khách sạn của ngày s.](img/lec-01/suy-luan-mau-luu-tru.svg)

Hình vẽ một mẫu cần tìm, ứng với một cặp người và một cặp ngày; khách sạn của hai ngày có thể khác nhau. Để tính số mẫu, ta giả sử không có ai phối hợp: mọi người hành động ngẫu nhiên và độc lập.

::: definition Định nghĩa 01.21 (Mô hình lưu trú không phối hợp)
Có $P$ người, quan sát trong $T$ ngày, với $H$ khách sạn. Với mỗi người và mỗi ngày:

- người đó đi khách sạn với xác suất $q$;
- nếu đi, người đó chọn một trong $H$ khách sạn với xác suất $1/H$ cho mỗi khách sạn.

Các lựa chọn của mọi cặp (người, ngày) độc lập với nhau. Số liệu của ví dụ là $P=10^9$, $T=1000$, $H=10^5$, $q=0{,}01$ (Leskovec và cộng sự 2020, §1.2.3, tr. 7).
:::

Mô hình có ba giả thiết: độc lập giữa các người, độc lập giữa các ngày, và chọn khách sạn đều. Đây là một *mô hình nền* (null model): nó mô tả dữ liệu khi không có phối hợp, để so với dữ liệu quan sát được.

::: example Ví dụ 01.11 (Xác suất trùng trong một ngày và trong hai ngày)
**Dữ kiện.** Mô hình của Định nghĩa 01.21 với $q=0{,}01$, $H=10^5$; hai người $u\ne v$.

**Cả hai cùng đi trong một ngày cho trước.** Theo độc lập giữa người, $q\cdot q=q^2=10^{-4}$.

**Cùng khách sạn khi cả hai đã đi.** Cố định khách sạn của $u$; $v$ chọn đúng khách sạn đó với xác suất $1/H=10^{-5}$.

**Một ngày.** $p=q^2/H=10^{-4}/10^5=10^{-9}$.

**Hai ngày khác nhau $s,t$ cho trước.** Theo độc lập giữa ngày, $p\cdot p=p^2=10^{-18}$; khách sạn của ngày $s$ và ngày $t$ không cần giống nhau.
:::

::: definition Định nghĩa 01.22 (Phép thử và số biến cố trùng)
Một **phép thử** là một cặp gồm một cặp người không thứ tự $\{u,v\}$ và một cặp ngày không thứ tự $\{s,t\}$ với $s\ne t$; có $\binom P2\binom T2$ phép thử. Biến cố $e$ của phép thử xảy ra khi $u$ và $v$ ở cùng khách sạn trong ngày $s$ và ở cùng khách sạn trong ngày $t$. Số **biến cố trùng** là
$$
X=\sum_{e}\mathbb 1_e ,
$$
với $e$ chạy trên biến cố của mọi phép thử.
:::

$X$ đếm các bộ (cặp người, cặp ngày), không đếm cặp người: một cặp người trùng trong nhiều ngày góp nhiều biến cố vào $X$. Mỗi biến chỉ báo $\mathbb 1_e$ nhận giá trị 1 với xác suất $p^2$ theo Ví dụ 01.11.

::: proposition Mệnh đề 01.23 (Kỳ vọng số biến cố trùng)
**Giả thiết.** Dữ liệu sinh theo mô hình của Định nghĩa 01.21; $X$ như Định nghĩa 01.22.

**Kết luận.**
$$
\begin{gathered}
\mathbb E[X]=\binom P2\binom T2p^2,\\
p=\frac{q^2}{H}.
\end{gathered}
$$
:::

::: proof
Ta tính xác suất của một phép thử, rồi cộng trên mọi phép thử.

**Xác suất trùng trong một ngày.** Với một cặp người và một ngày cho trước, cả hai cùng đi với xác suất $q^2$, do độc lập giữa người. Khi cả hai đã đi, xác suất cùng khách sạn là
$$
\sum_{\eta=1}^{H}\frac1H\cdot\frac1H=\frac1H,
$$
do chọn đều và độc lập giữa người; $\eta$ chạy qua các khách sạn. Vậy xác suất trùng trong ngày đó là $p=q^2/H$.

**Xác suất của một phép thử.** Biến cố trùng ngày $s$ chỉ phụ thuộc lựa chọn của ngày $s$, biến cố trùng ngày $t$ chỉ phụ thuộc lựa chọn của ngày $t$; hai biến cố độc lập do độc lập giữa ngày, nên $\Pr(e)=p^2$ và $\mathbb E[\mathbb 1_e]=p^2$.

**Cộng trên mọi phép thử.** Theo tính tuyến tính của kỳ vọng, với $e$ chạy trên biến cố của mọi phép thử,
$$
\begin{aligned}
\mathbb E[X]&=\sum_{e}\mathbb E[\mathbb 1_e]\\
&=\binom P2\binom T2p^2 .
\end{aligned}
$$
$\square$
:::

Mệnh đề 01.23 cho giá trị trung bình của $X$ qua các lần sinh dữ liệu theo mô hình.

::: example Ví dụ 01.12 (Số biến cố trùng của hồ sơ lưu trú)
**Dữ kiện.** $P=10^9$, $T=1000$, $p^2=10^{-18}$ (Ví dụ 01.11).

**Số cặp người và số cặp ngày.** $\binom{10^9}{2}=499\,999\,999\,500\,000\,000$; $\binom{1000}{2}=499\,500$.

**Kỳ vọng.** Theo Mệnh đề 01.23,
$$
\begin{aligned}
\mathbb E[X]&=499\,999\,999\,500\,000\,000\\
&\quad\cdot499\,500\cdot10^{-18}\\
&=249\,749{,}99975025\\
&\approx249\,750 .
\end{aligned}
$$

**Xấp xỉ.** Với $\binom n2\approx n^2/2$, $\mathbb E[X]\approx5\times10^{17}\cdot5\times10^5\cdot10^{-18}=250\,000$.
:::

Số cặp người phân biệt có tên trong đầu ra không vượt $X$, vì một cặp người có thể góp nhiều biến cố, như ví dụ sau.

::: example Ví dụ 01.13 (Một cặp người trùng trong ba ngày)
**Dữ kiện.** Cặp người $\{u,v\}$ ở cùng khách sạn trong đúng ba ngày $s_1,s_2,s_3$ và không trùng ngày nào khác.

**Các phép thử xảy ra.** Mọi cặp ngày chọn trong $\{s_1,s_2,s_3\}$: $\{s_1,s_2\}$, $\{s_1,s_3\}$, $\{s_2,s_3\}$.

**Đóng góp vào $X$.** $\binom32=3$ biến cố, dù chỉ có một cặp người.
:::

### Bất đẳng thức Markov và nguyên lý Bonferroni

Kỳ vọng $249\,750$ cho biết trung bình có nhiều biến cố trùng ngẫu nhiên. Khi kỳ vọng nhỏ, chúng ta muốn chặn xác suất có ít nhất một biến cố trùng ngẫu nhiên, và công cụ cho việc đó chỉ dùng kỳ vọng.

::: lemma Bổ đề 01.24 (Bất đẳng thức Markov, dạng rời rạc)
**Giả thiết.** $X$ là biến ngẫu nhiên không âm nhận hữu hạn hoặc đếm được giá trị, $\mathbb E[X]<\infty$; $\lambda>0$.

**Kết luận.**
$$
\Pr(X\ge\lambda)\le\frac{\mathbb E[X]}{\lambda}.
$$
:::

::: proof
Ta bỏ các giá trị nhỏ hơn $\lambda$ khỏi tổng của kỳ vọng, rồi thay mỗi giá trị còn lại bằng $\lambda$.

**Bỏ các giá trị nhỏ hơn $\lambda$.** Vì mọi giá trị $x$ của $X$ không âm,
$$
\begin{aligned}
\mathbb E[X]&=\sum_x x\Pr(X=x)\\
&\ge\sum_{x\ge\lambda}x\Pr(X=x).
\end{aligned}
$$

**Thay $x$ bằng $\lambda$.** Trong tổng còn lại $x\ge\lambda$, nên
$$
\begin{aligned}
&\sum_{x\ge\lambda}x\Pr(X=x)\\
&\quad\ge\sum_{x\ge\lambda}\lambda\Pr(X=x)\\
&\quad=\lambda\Pr(X\ge\lambda).
\end{aligned}
$$

**Chia cho $\lambda$.** Ghép hai bất đẳng thức và chia cho $\lambda>0$ được $\Pr(X\ge\lambda)\le\mathbb E[X]/\lambda$. $\square$
:::

Bất đẳng thức đúng cho mọi biến ngẫu nhiên không âm, kể cả biến có mật độ (Blum và cộng sự 2018, Định lý 2.1, tr. 13).

::: corollary Hệ quả 01.25 (Xác suất có ít nhất một biến cố)
**Giả thiết.** $X$ nhận giá trị nguyên không âm, $\mathbb E[X]<\infty$.

**Kết luận.** $\Pr(X\ge1)\le\mathbb E[X]$.
:::

::: proof
Vì $X$ nguyên không âm, $\mathbb 1_{\{X\ge1\}}\le X$: khi $X=0$ hai vế bằng 0, khi $X\ge1$ vế trái bằng 1 và vế phải không nhỏ hơn 1. Lấy kỳ vọng hai vế được $\Pr(X\ge1)\le\mathbb E[X]$; đây cũng là Bổ đề 01.24 với $\lambda=1$. $\square$
:::

Cận của Hệ quả 01.25 cho thông tin khi $\mathbb E[X]<1$. Với $\mathbb E[X]\approx249\,750$ của Ví dụ 01.12, cận $\Pr(X\ge1)\le249\,750$ không cho thông tin. Một tiêu chuẩn trùng chặt hơn, như trùng ba ngày khác nhau, có kỳ vọng nhỏ hơn nhiều; Bài tập 01.10 tính kỳ vọng này.

::: remark Nhận xét 01.26 (Nguyên lý Bonferroni)
**Nguyên lý Bonferroni** (Bonferroni's principle) là một quy tắc phi hình thức: tính kỳ vọng số lần xuất hiện của loại mẫu đang tìm, với giả sử dữ liệu hoàn toàn ngẫu nhiên; nếu số này lớn hơn nhiều số mẫu thật mà ta hy vọng tìm thấy, thì hầu hết mẫu tìm được là sản phẩm của ngẫu nhiên (Leskovec và cộng sự 2020, §1.2.2, tr. 6–7). Với hồ sơ lưu trú, nếu có 10 cặp người phối hợp thật, các biến cố của chúng lẫn trong khoảng $249\,750$ biến cố ngẫu nhiên. Cách tránh là tìm những mẫu hiếm đến mức khó xuất hiện trong dữ liệu ngẫu nhiên, như tiêu chuẩn ba ngày ở trên.
:::

::: exercise Bài tập 01.9 (Chỗ dùng độc lập và chỗ dùng tuyến tính)
Trong phép tính $\mathbb E[X]=\binom P2\binom T2p^2$ của Mệnh đề 01.23:

- (a) chỉ ra mỗi chỗ dùng giả thiết độc lập và nói đó là độc lập giữa những gì;
- (b) chỉ ra chỗ dùng tính tuyến tính của kỳ vọng và giải thích vì sao ở đó không cần độc lập;
- (c) cho hai phép thử phụ thuộc nhau.
:::

::: hint
Đi lần lượt qua các thừa số $q^2$, $1/H$, $p^2$ rồi tới phép cộng trên mọi phép thử.
:::

::: solution
**Câu (a).** Thừa số $q^2$ dùng độc lập giữa hai người trong cùng một ngày. Thừa số $1/H$ dùng chọn đều và độc lập giữa lựa chọn khách sạn của hai người. Thừa số $p^2$ dùng độc lập giữa hai ngày.

**Câu (b).** Phần "cộng trên mọi phép thử" của chứng minh: $\mathbb E[\sum\mathbb 1_e]=\sum\mathbb E[\mathbb 1_e]$. Đẳng thức này đúng với mọi tổng hữu hạn biến ngẫu nhiên, không cần độc lập.

**Câu (c).** Phép thử $(\{u,v\},\{s,t\})$ và $(\{u,u'\},\{s,t\})$, với $u'$ là người thứ ba, chung người $u$ và chung hai ngày. Biết biến cố thứ nhất xảy ra thì $u$ chắc chắn đi khách sạn trong ngày $s$ và ngày $t$, nên xác suất của biến cố thứ hai thành $(q/H)^2=(10^{-7})^2=10^{-14}$, lớn hơn $p^2=10^{-18}$; hai biến cố không độc lập.

**Kiểm tra lại.** Không có bước nào nhân xác suất của hai phép thử khác nhau; phép nhân chỉ xuất hiện bên trong một phép thử.
:::

<!-- note-topic-id: lec-01-topic-17 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 01.1 (Kho chữ ký trong bộ nhớ)
**Bài toán.** Kho của Ví dụ 01.6 có $N=10^6$ tài liệu, và cần mọi cặp đạt ngưỡng Jaccard. Một **chữ ký** (signature) của tài liệu là một dãy ngắn giá trị tính từ tập shingle, sao cho từ hai chữ ký ước lượng được $\mathrm{SIM}$ của hai tập. Mỗi tài liệu được thay bằng một chữ ký 250 giá trị, chiếm 1000 byte, và so một cặp chữ ký mất 1 micro giây (Leskovec và cộng sự 2020, Ví dụ 3.10, tr. 92).

**Mô hình và giả thiết.** Phép so hai chữ ký thay cho bước đếm giao và kiểm ngưỡng của Thuật toán 01.11. Nó cho một ước lượng của $\mathrm{SIM}$, không phải phép kiểm chính xác của Mệnh đề 01.12, nên giả thiết kiểm ngưỡng chính xác **bị vi phạm**: một cặp của $R$ có thể bị loại, và một cặp ngoài $R$ có thể được xuất. Phần "mỗi cặp được xét đúng một vòng" của chứng minh chỉ dùng điều kiện $i<j$, nên số vòng vẫn là $\binom N2$.

**Áp dụng và chi phí.** Kho chữ ký chiếm $10^6\cdot1000=10^9$ byte, vừa bộ nhớ chính 1 GB; đọc vào tốn một lượt quét, $\lceil10^9/65\,536\rceil=15\,259$ lần truyền khối (Mệnh đề 01.5(a)). Phần so cặp tốn $499\,999\,500\,000\cdot10^{-6}=499\,999{,}5$ giây, khoảng $5{,}79$ ngày, bằng cận trên của Ví dụ 01.6.

**Giới hạn.** Đầu ra là một xấp xỉ của $R$ và vẫn cần gần sáu ngày. Nếu chỉ xác minh một tập ứng viên $A$ bằng phép kiểm chính xác trên các tập gốc, đầu ra là $A\cap R$ (Mệnh đề 01.17); nếu bước xác minh cũng dùng chữ ký, cả $\widehat R\subseteq R$ cũng không còn được bảo đảm.
:::

::: application Tình huống 01.2 (Kết nối bảng sinh viên với bảng đăng ký học)
**Bài toán.** Bảng `student` có $n_{\text{student}}=5000$ bản ghi trong $b_{\text{student}}=100$ khối; bảng `takes` có $n_{\text{takes}}=10\,000$ bản ghi trong $b_{\text{takes}}=400$ khối (Silberschatz và cộng sự 2019, §15.5.1–15.5.2, tr. 704–706). Chọn bộ nhớ $M=20$ khối. Cần mọi cặp bản ghi trùng mã sinh viên.

![Bảng student 100 khối và bảng takes 400 khối; hai bản ghi được ghép khi cùng mã sinh viên, cho sinh viên kèm từng môn đã đăng ký.](img/lec-01/ung-dung-noi-bang.svg)

**Mô hình và giả thiết.** Chi phí là số lần truyền khối (Định nghĩa 01.4) trong trường hợp xấu nhất, không tính phần ghi đầu ra. **Kết nối vòng lặp lồng** (nested-loop join) duyệt một bảng, gọi là bảng ngoài, ở vòng lặp ngoài, và với mỗi bản ghi của nó quét bảng kia, gọi là bảng trong, một lần. **Kết nối vòng lặp lồng theo khối** (block nested-loop join) quét bảng trong một lần cho mỗi khối, hay mỗi nhóm khối, của bảng ngoài. Hai bảng đều lớn hơn 20 khối, nên bảng trong phải được đọc lại, và theo Mệnh đề 01.5(a), mỗi lượt quét bảng trong tốn đúng số khối của bảng.

**Áp dụng và chi phí.**

- Theo bản ghi, `student` làm bảng ngoài: $5000\cdot400+100=2\,000\,100$ lần truyền khối.
- Theo bản ghi, `takes` làm bảng ngoài: $10\,000\cdot100+400=1\,000\,400$.
- Theo khối, mỗi bảng dùng một khối bộ nhớ: $100\cdot400+100=40\,100$.
- Theo khối, dùng $M-2=18$ khối cho bảng ngoài `student`, một khối cho bảng trong và một khối cho đầu ra: $\lceil100/18\rceil\cdot400+100=6\cdot400+100=2\,500$.

Mỗi dòng là số lượt quét bảng trong nhân số khối của nó, cộng một lượt quét bảng ngoài. Duyệt theo khối giảm số lượt quét bảng trong từ $5000$ xuống $100$; dùng 18 khối bộ nhớ cho bảng ngoài giảm tiếp xuống $6$.

**Giới hạn.** Khi không có chỉ mục, mỗi bảng phải được đọc ít nhất một lần, nên mọi cách trên tốn ít nhất $100+400=500$ lần truyền khối; mức này chỉ đạt khi bảng nhỏ hơn vừa bộ nhớ, điều không xảy ra với $M=20$.
:::

<!-- note-topic-id: lec-01-topic-18 -->
## Tóm tắt chương

- Bài toán dữ liệu có ba thành phần: miền đầu vào, tập đầu ra chấp nhận được $\mathrm{Out}(I)$ và ngân sách (Định nghĩa 01.1); các thành phần của ngân sách là các đại lượng của Định nghĩa 01.7.
- Với tệp $F$ khối trên đĩa, một lượt quét tốn $F$ lần truyền khối, đọc và ghi lại tốn $2F$, $m$ lượt tốn $2mF$ (Mệnh đề 01.5).
- Độ tương đồng Jaccard $\mathrm{SIM}(C,C')=\lvert C\cap C'\rvert/\lvert C\cup C'\rvert$ (Định nghĩa 01.8) xác định tập kết quả $R=\{(i,j):1\le i<j\le N,\ \mathrm{SIM}(C_i,C_j)\ge\tau\}$ (Định nghĩa 01.9); với $\tau=a/c$, phép kiểm ngưỡng là phép so số nguyên $\gamma c\ge a(\lvert C\rvert+\lvert C'\rvert-\gamma)$.
- XÉT-MỌI-CẶP duyệt mọi $i<j$, đếm giao bằng TRỘN-ĐẾM-GIAO và xuất $(i,j)$ khi ĐẠT-NGƯỠNG trả đúng (Thuật toán 01.11); nó xuất đúng $R$ nhờ bất biến $\mathcal O_\ell=R\cap\mathcal S_\ell$ (Mệnh đề 01.12).
- XÉT-MỌI-CẶP tốn không quá $N(N-1)L$ và ít nhất $\binom N2$ lần so phần tử (Mệnh đề 01.14); với $10^6$ tập 500 phần tử và $10^9$ lần so mỗi giây, từ khoảng $2{,}89$ đến $5{,}79$ ngày (Ví dụ 01.6).
- XÁC-MINH trên tập ứng viên $A$ trả $\widehat R=A\cap R$ sau không quá $2L\lvert A\rvert$ lần so, và $\widehat R=R$ khi và chỉ khi $R\subseteq A$ (Mệnh đề 01.17); khi $R\not\subseteq A$, độ thu hồi $\lvert\widehat R\cap R\rvert/\lvert R\rvert$ đo phần tìm được (Định nghĩa 01.18).
- Dòng dữ liệu, nén và truy vấn trên đĩa vượt các thành phần khác của ngân sách: mẫu theo bản ghi cho tỷ số $\mu_2/(10\mu_1+19\mu_2)$ thay cho $\mu_2/(\mu_1+\mu_2)$ (Ví dụ 01.8), bộ nén không mất thông tin thỏa $\mathrm{dec}(\mathrm{enc}(x))=x$ (Định nghĩa 01.19), và chỉ mục băm tra một khóa bằng vài lần truyền khối thay cho $F$.
- Bài 02–13 chia thành năm nhóm theo các đại lượng của ngân sách mà mỗi nhóm phải giữ (Mục 5.4).

**Câu hỏi ôn cuối chương.**

1. Kho có $N=2000$ tập, mỗi tập không quá $L=100$ phần tử, nằm trong bộ nhớ. Tính số vòng và cận trên số lần so phần tử của Thuật toán 01.11.
2. Một tập ứng viên $A$ có $\lvert A\rvert=10^4$ cặp và chứa 90 trong 100 cặp của $R$. Bước xác minh dùng phép kiểm chính xác. Tính $\lvert\widehat R\rvert$, độ thu hồi và cận số lần so của XÁC-MINH khi $L=100$.

::: solution Lời giải câu hỏi ôn cuối chương
1. $\binom{2000}{2}=1\,999\,000$ vòng; cận $N(N-1)L=2000\cdot1999\cdot100=399\,800\,000$ lần so (Mệnh đề 01.14(a)).
2. Theo Mệnh đề 01.17(a), $\widehat R=A\cap R$ nên $\lvert\widehat R\rvert=90$; độ thu hồi $90/100=0{,}9$; cận $2L\lvert A\rvert=2\cdot100\cdot10^4=2\,000\,000$ lần so (Thuật toán 01.16).
:::

<!-- note-topic-id: lec-01-topic-19 -->
## Bài tập củng cố

Bài tập 01.10–01.11 dùng mô hình lưu trú của phần đọc thêm và nằm trong [tệp bài tập Bài 01](material-viewer.html?doc=materials/lec-01/exercises.md&deck=lecture-01-bai-toan-du-lieu-lon-va-mo-hinh-thuat-toan.html), cùng gợi ý và lời giải.

<!-- note-topic-id: lec-01-topic-20 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, http://www.mmds.org.
  - §1.1, tr. 1–2 (khai phá dữ liệu): Mục 1.
  - §1.2.1–1.2.4, tr. 5–8 (nguyên lý Bonferroni, ví dụ hồ sơ khách sạn): Đọc thêm, Bài tập 01.10, 01.11.
  - §1.3.3, Ví dụ 1.6, tr. 12 (chỉ mục băm): Mục 5.3.
  - §1.3.4, tr. 13 (khối, đĩa): Mục 2.
  - Chương 3, tr. 73–77 (tài liệu gần trùng, Jaccard, shingle, ứng viên, cặp bỏ sót); Ví dụ 3.1, tr. 74; Hình 3.1, tr. 75: Mục 3, 4.
  - Ví dụ 3.10, tr. 92 (một triệu chữ ký, 1 micro giây mỗi cặp): Tình huống 01.1.
  - §4.2.1–4.2.2, tr. 136–137 (mẫu trên dòng dữ liệu): Mục 5.1.
  - §5.1, tr. 175–177; §5.3.1, tr. 195; Hình 5.16, tr. 200 (PageRank, xếp hạng theo chủ đề): Mục 1.2.
- Leskovec, J. Stanford CS246, *Mining Massive Datasets*, bài 01-intro, trang chiếu 32–33 (nhiều máy, máy hỏng): Nhận xét 01.3; trang chiếu 62: Mục 1.1; trang chiếu 67–69 (chi phí truyền thông): Nhận xét 01.15.
- Silberschatz, A., Korth, H. F. và Sudarshan, S. (2019). *Database System Concepts*, ấn bản 7, McGraw-Hill. §15.2, tr. 692–693 (mô hình chi phí): Nhận xét 01.6; §15.4–15.5, tr. 698–716 (sắp xếp ngoài, kết nối): Mục 5.3; §15.5.1–15.5.2, tr. 704–706: Tình huống 01.2.
- Broder, A. Z., Glassman, S. C., Manasse, M. S. và Zweig, G. (1997). Syntactic clustering of the Web. *Computer Networks and ISDN Systems* 29, tr. 1157–1166, [bản WWW6](https://archives.iw3c2.org/www6/proceedings/Technical/Paper205/Paper205.html): Mục 3.1.
- Lee, K., Ippolito, D., Nystrom, A., Zhang, C., Eck, D., Callison-Burch, C. và Carlini, N. (2022). Deduplicating training data makes language models better. *ACL 2022*, [arXiv:2107.06499](https://arxiv.org/abs/2107.06499). Phụ lục A: Mục 3.1.
- Apache Spark, *Extracting, transforming and selecting features*, mục "Locality Sensitive Hashing", [trang tài liệu](https://spark.apache.org/docs/latest/ml-features.html#locality-sensitive-hashing): Mục 3.1.
- Stanford BIODS 271, bài L12 *Approximate Nearest Neighbor*, tr. 16–18: Mục 1.2, Ví dụ 01.2.
- Blelloch, G. CMU 15-499, *Algorithms in the Real World: Data Compression*, phần LZ (compression3-lz), trang chiếu 13–14, 17, 19: Ví dụ 01.9.
- Nelson, M. và Gailly, J.-L. (1995). *The Data Compression Book*, ấn bản 2, M&T Books. Chương 3 và 11: Mục 5.2.
- Blum, A., Hopcroft, J. và Kannan, R. (2018). *Foundations of Data Science*, bản ngày 04/01/2018. Chương 1, tr. 9–11 (mô hình RAM): Mục 1.1; §2.1–2.2, tr. 12–15, Định lý 2.1, tr. 13: Bổ đề 01.24.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. §1.1 (bài toán tính toán): Định nghĩa 01.1; §2.1 (bất biến vòng lặp): Mệnh đề 01.12; §2.3.1 (thủ tục trộn): Bổ đề 01.13; Phụ lục C.3 (kỳ vọng, bất đẳng thức Markov): Đọc thêm.

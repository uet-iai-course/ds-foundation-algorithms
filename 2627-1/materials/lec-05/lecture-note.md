# Bài 05 — Biểu diễn tương đồng: tập shingle và chữ ký MinHash

Bài 01 đo mức giống nhau của hai tập bằng độ tương đồng Jaccard, nhưng một tài liệu là một chuỗi ký tự, chưa phải một tập, và so hai tập lớn tốn nhiều phép so. Câu hỏi trung tâm của chương: làm thế nào để đo nhanh mức giống nhau của hai tài liệu trong một kho rất nhiều tài liệu? Chúng ta trả lời bằng năm đối tượng:

- tập các đoạn ký tự liên tiếp có cùng độ dài lấy từ một tài liệu, mỗi đoạn gọi là một *shingle*;
- mã băm 4 byte thay cho mỗi shingle;
- bảng cho biết phần tử nào thuộc tập nào;
- phần tử đứng đầu của một tập theo một thứ tự ngẫu nhiên, gọi là *MinHash* của tập, và dãy ngắn gồm nhiều MinHash như vậy, gọi là *chữ ký*;
- một lượt đọc bảng phần tử–tập để lập chữ ký cho mọi tài liệu.

[Bộ trang chiếu Bài 05](lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html) trình bày cùng chủ đề; [tệp bài tập Bài 05](material-viewer.html?doc=materials/lec-05/exercises.md&deck=lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Lập tập shingle và tính Jaccard (Mục 1, 2).
2. Chọn độ dài và cách băm shingle (Mục 3).
3. Tính chữ ký MinHash và chọn độ dài chữ ký theo sai số (Mục 4).
4. Chứng minh xác suất trùng MinHash bằng Jaccard (Mục 4).
5. Lập vết thuật toán quét hàng tính chữ ký (Mục 5).
6. Đánh giá chi phí các cách tính chữ ký (Mục 4, 5).

## Kiến thức tiên quyết

Số hiệu `01.k`, `02.k` chỉ ghi chú Bài 01, Bài 02. MMDS là giáo trình *Mining of Massive Datasets*, ấn bản 3. Chương này theo ký hiệu của MMDS, nên một số chữ đổi nghĩa so với Bài 01:

| Đại lượng | Bài 01 | Bài 05 |
|---|---|---|
| số tài liệu; ngưỡng | $N$; $\tau$ | $C$; $t$ |
| tập của một tài liệu | $C_i$ | $S_c$ |
| chữ $L$ | cỡ tập lớn nhất | số ô 1 của ma trận đặc trưng |
| chữ $R$ | tập các cặp đạt ngưỡng | số phần tử của vũ trụ |

- **Độ tương đồng Jaccard** (Định nghĩa 01.9, Ví dụ 01.6). Với $S\cup T\ne\varnothing$, $\mathrm{SIM}(S,T)=\lvert S\cap T\rvert/\lvert S\cup T\rvert\in[0,1]$; bằng 1 khi và chỉ khi $S=T$, bằng 0 khi và chỉ khi $S\cap T=\varnothing$.
- **Bài toán tìm cặp gần trùng** (Định nghĩa 01.10). Cho các tập của $C$ tài liệu và một ngưỡng $t$, trả mọi cặp có Jaccard không nhỏ hơn $t$, mỗi cặp một lần.
- **Xét mọi cặp** (Thuật toán 01.11, Bổ đề 01.14, Mệnh đề 01.15). Thuật toán xét đủ $\binom C2$ cặp; với hai tập lưu thành danh sách tăng ngặt, thủ tục trộn tính giao và hợp bằng không quá $\lvert S\rvert+\lvert T\rvert$ phép so.
- **Hàm băm** (Định nghĩa 01.8). Hàm băm trả cho mỗi khóa một số trong $\{0,\ldots,B-1\}$, cùng số cho cùng khóa.
- **Bảng băm** (học phần Cấu trúc dữ liệu và giải thuật). Khi hàm băm rải đều các khóa, chèn và tra một khóa dài $k$ tốn thời gian kỳ vọng $O(k)$.
- **Mô hình chi phí và lượt quét** (Định nghĩa 01.13, 01.4). Thời gian, bộ nhớ và số lần đọc đếm riêng; một lượt quét đọc mỗi phần dữ liệu đúng một lần.
- **Bất biến vòng lặp** (chứng minh Mệnh đề 01.12). Khẳng định đúng trước lượt đầu, được giữ qua mỗi lượt, và cho kết luận khi vòng lặp dừng.
- **Nhóm theo khóa** (Định nghĩa 02.10). Từ dãy cặp khóa–giá trị, tạo mỗi khóa phân biệt đúng một nhóm.
- **Phép gộp và Combine** (Định nghĩa 02.6, 02.19; Bổ đề 02.7(c); Mệnh đề 02.21). Với $\oplus$ kết hợp, giao hoán, gộp từng phần của một phân hoạch rồi gộp các kết quả cho cùng giá trị như gộp cả dãy. Vì vậy, khi REDUCE phát $\phi(\bigoplus L)$ và mỗi lần gọi COMBINE phát $\bigoplus L$, gộp trước ở tác vụ Map không đổi đầu ra.
- **Xác suất.** Kỳ vọng của tổng bằng tổng các kỳ vọng, không cần độc lập; biến chỉ báo với xác suất $p$ có kỳ vọng $p$, phương sai $p(1-p)$; phương sai của tổng các biến độc lập bằng tổng các phương sai, và $\operatorname{Var}(aY)=a^2\operatorname{Var}(Y)$.

**Câu hỏi ôn nhanh.**

1. Tính Jaccard của $\{1,2,3,4\}$ và $\{2,3,5,7\}$.
2. Kho $C=10^6$ tài liệu có bao nhiêu cặp không thứ tự? Với một micro giây mỗi cặp, xét mọi cặp mất bao nhiêu ngày?
3. Biến chỉ báo $I$ nhận 1 với xác suất $2/3$. Tính $\mathbb E[I]$ và $\operatorname{Var}(I)$.

::: solution Lời giải câu hỏi ôn nhanh
1. Giao $\{2,3\}$, hợp $\{1,2,3,4,5,7\}$, Jaccard $2/6=1/3$.
2. $10^6(10^6-1)/2=499\,999\,500\,000$ cặp; $499\,999{,}5$ giây, chia cho $86\,400$ giây mỗi ngày được khoảng $5{,}79$ ngày.
3. $\mathbb E[I]=2/3$; $\operatorname{Var}(I)=\tfrac23\cdot\tfrac13=\tfrac29$.
:::

## Bảng ký hiệu

Mỗi ký hiệu giữ một nghĩa trong cả chương; chữ cái chỉ dùng trong một khối được gọi tên tại khối đó. Vị trí ký tự và mã hàng đếm từ 0; chỉ số cột, chỉ số tọa độ của chữ ký và hạng đếm từ 1. Tên phần tử viết chữ đứng ($\mathrm a$, $\mathrm b$), chuỗi viết phông máy (`abcdabd`).

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $C$; $c$ | số tài liệu (số tập, số cột); chỉ số cột | $1\le c\le C$ |
| $S_c$; $S$, $T$ | tập của tài liệu $c$; hai tập của một cặp đang xét | tập hữu hạn |
| $\mathrm{SIM}(S,T)$; $s$; $\widehat s$ | Jaccard; Jaccard của cặp đang xét; ước lượng của $s$ từ chữ ký | $[0,1]$ |
| $D$; $\ell$; $k$; $w$; $q$ | tài liệu; số ký tự của $D$; độ dài shingle; số cửa sổ $\max(0,\ell-k+1)$; chuỗi của một cửa sổ | chuỗi; số nguyên |
| $S_k(D)$; $A$, $A'$; $g$; $B$ | tập $k$-shingle của $D$; tập shingle của hai tài liệu đang so; hàm băm shingle; số giá trị mã | $g$ vào $\{0,\ldots,B-1\}$, $B=2^{32}$ |
| $U$; $R$; $r$ | vũ trụ phần tử; $R=\lvert U\rvert$; mã hàng của một phần tử | $0\le r\le R-1$ |
| $M$; $L$; $K(r)$ | ma trận đặc trưng; số ô 1 của $M$; các cột có ô 1 ở hàng $r$ | $M\in\{0,1\}^{R\times C}$ |
| $\pi$; $\operatorname{rank}_\pi$; $h_\pi(S)$ | hoán vị của $U$; hạng theo $\pi$; MinHash của $S$ | $\operatorname{rank}_\pi(u)\in\{1,\ldots,R\}$ |
| $n$; $\sigma(S)$ | độ dài chữ ký; chữ ký MinHash của $S$ | véc-tơ $n$ phần tử của $U$ |
| $x$; $y$ | $\lvert S\cap T\rvert$; $\lvert S\cup T\rvert-\lvert S\cap T\rvert$ | số nguyên $\ge0$ |
| $f_i$; $\mathrm{SIG}$; $+\infty$ | hàm băm hàng thứ $i$; ma trận giá trị băm nhỏ nhất $n\times C$; giá trị canh | $f_i:\{0,\ldots,R-1\}\to\{0,\ldots,R-1\}$ |
| $\alpha$, $\beta$; $m$ | hệ số của hàm affine $(\alpha r+\beta)\bmod R$; số hàng mỗi nhóm khi chia nhóm hàng | số nguyên |
| $\mathbf 1[E]$; $\Pr$, $\mathbb E$, $\operatorname{Var}$ | chỉ báo của mệnh đề $E$; xác suất, kỳ vọng, phương sai theo cách chọn hoán vị | |

MMDS viết độ dài tài liệu là $n$ và hàm băm hàng là $h_i$; ở đây là $\ell$ và $f_i$, vì $n$ là độ dài chữ ký và $h_\pi$ là MinHash.

<!-- note-topic-id: lec-05-topic-01 -->
## 1. Hai bài toán về tài liệu gần trùng

Thuật toán 01.11 xét đủ $\binom C2$ cặp; kho một triệu tài liệu có $499\,999\,500\,000$ cặp (Ví dụ 01.8). Nếu mỗi vị trí của một tài liệu $50\,000$ ký tự cho một phần tử, thủ tục trộn của Bổ đề 01.14 tốn tới $10^5$ phép so cho một cặp, và cả kho tốn khoảng $5\cdot10^{16}$ phép so. Trước khi so, mỗi tài liệu còn phải được biến thành một tập. Chương xét hai bài toán:

- biến mỗi tài liệu thành một tập sao cho Jaccard của hai tập phản ánh phần văn bản chung;
- thay mỗi tập bằng một dãy ngắn $n$ số sao cho so hai dãy ước lượng được Jaccard của hai tập.

![Sơ đồ hai cột: bài toán 1 dẫn tới Mục 2 và Mục 3, bài toán 2 dẫn tới Mục 4 và Mục 5; mũi tên tập mã nối Mục 3 với Mục 4.](img/lec-05/note-cau-truc-bai-05.svg)

Sơ đồ đọc theo đối tượng: tài liệu thành tập shingle, tập shingle thành tập mã 4 byte, tập mã thành chữ ký bằng hoán vị, rồi bằng hàm băm trong một lượt đọc. Dòng nghiêng ghi kích thước của biểu diễn ở mỗi bước; mũi tên ngang cho biết tập mã của bài toán 1 là đầu vào của bài toán 2.

<!-- note-topic-id: lec-05-topic-02 -->
### 1.1 Biểu diễn tài liệu bằng tập

Tài liệu gần trùng xuất hiện ở ba dạng quen thuộc:

- bài đạo văn chép lại một bài khác rồi đổi vài từ hay đổi thứ tự câu;
- trang web phản chiếu chỉ khác trang gốc ở phần thông tin về máy chủ;
- bản tin của một hãng thông tấn đăng lại trên nhiều báo, mỗi báo lược một đoạn hay chèn một câu.

Phép so hai chuỗi từng ký tự chỉ nhận ra hai bản giống hệt. Jaccard (Định nghĩa 01.9) đo được phần chung của hai tập, nên trước hết chúng ta cần một quy tắc biến mỗi tài liệu thành một tập.

![Bản tin gốc hai câu và bản đăng lại chèn thêm một câu ở giữa; hai chuỗi khác nhau từ đầu câu thứ hai.](img/lec-05/ban-tin-dang-lai.svg)

Hai chuỗi của hình khác nhau từ ký tự đầu của câu thứ hai, nên phép so từng ký tự cho hai tài liệu khác nhau, dù hai trong ba câu chung.

::: definition Định nghĩa 05.1 (Bài toán biểu diễn tài liệu bằng tập)
**Đầu vào.** Một tài liệu $D$ là chuỗi $\ell$ ký tự; các tham số của quy tắc biểu diễn.

**Đầu ra.** Một tập hữu hạn $S(D)$ sao cho hai tài liệu có nhiều đoạn văn chung, bất kể thứ tự các đoạn, thì hai tập có Jaccard lớn, và hai tài liệu ít đoạn văn chung thì hai tập có Jaccard nhỏ.

**Giới hạn tài nguyên.** $S(D)$ được tính từ riêng $D$, trong một lượt đọc $D$; tập có không quá $\ell$ phần tử, mỗi phần tử dài không quá một hằng $k$ ký tự, và thời gian là $O(\ell k)$.
:::

Tính từ riêng $D$ cho phép lập tập mỗi tài liệu một lần rồi dùng cho mọi cặp.

::: example Ví dụ 05.1 (Ba cách chọn phần tử cho hai chuỗi bảy ký tự)
**Dữ kiện.** $D=\texttt{abcdabd}$ và $D'=\texttt{abcxabd}$; hai chuỗi chỉ khác ở ký tự thứ tư.

**Phần tử là ký tự.** $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d\}$ và $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm x\}$: giao 4 phần tử, hợp 5 phần tử, Jaccard $4/5$.

**Phần tử là cả chuỗi.** $\{\texttt{abcdabd}\}$ và $\{\texttt{abcxabd}\}$: giao rỗng, Jaccard $0$.

**Phần tử là đoạn hai ký tự liên tiếp.** Các đoạn của $D$ là `ab`, `bc`, `cd`, `da`, `ab`, `bd`, cho tập $\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da},\texttt{bd}\}$; của $D'$ là $\{\texttt{ab},\texttt{bc},\texttt{cx},\texttt{xa},\texttt{bd}\}$. Giao $\{\texttt{ab},\texttt{bc},\texttt{bd}\}$ có 3 phần tử, hợp có $5+5-3=7$ phần tử, Jaccard $3/7$. Với đoạn ba ký tự, Jaccard là $2/8=1/4$.
:::

Tập ký tự vi phạm chiều thứ hai của đầu ra: văn bản tiếng Anh dài chứa gần đủ bảng chữ cái, nên hầu như mọi cặp có Jaccard gần 1. Tập một phần tử vi phạm chiều thứ nhất: đổi một ký tự làm mất mọi phần chung. Đoạn có độ dài cố định nằm giữa hai cực đó.

Ngưỡng $t$ của Định nghĩa 01.10 chỉ có nghĩa cùng với quy tắc và loại dữ liệu: Jaccard của hai trang phản chiếu thường trên $0{,}9$, còn trên tập mặt hàng đã mua, Jaccard $0{,}2$ có thể đã đủ bất thường để coi hai khách hàng có cùng sở thích (MMDS, §3.1.3, tr.76).

**Ứng dụng.** Các hệ thống sau biểu diễn tài liệu bằng tập mọi đoạn liên tiếp gồm $k$ đơn vị; đơn vị là ký tự ở MOSS, là từ ở Elasticsearch và ở Lee và cộng sự; Broder cho phép ký tự, từ hay dòng.

- MOSS, dịch vụ phát hiện đạo văn chủ yếu cho bài lập trình, băm mọi chuỗi con liên tiếp $k$ ký tự sau một lượt chuẩn hóa; với mã nguồn, mọi tên biến được thay bằng một hằng chung (Schleimer, Wilkerson và Aiken 2003, §2, §5.2).
- Bộ lọc `shingle` của Elasticsearch sinh các cụm $k$ từ liên tiếp; cấu hình mẫu trong tài liệu dùng cụm 5 từ (Elasticsearch, "MinHash token filter").
- Khi lọc trùng dữ liệu huấn luyện mô hình ngôn ngữ, Lee và cộng sự tách tài liệu theo khoảng trắng và lấy tập các cụm 5 từ liên tiếp (Lee và cộng sự 2022, §4.2, Phụ lục A).
- Broder dùng Jaccard của hai tập đoạn liên tiếp để gom hơn 30 triệu trang do AltaVista thu thập thành các cụm trang giống nhau ít nhất 50% (Broder 1997, §1–§2).

<!-- note-topic-id: lec-05-topic-03 -->
### 1.2 Ước lượng Jaccard bằng chữ ký

Khi mọi tài liệu đã là tập, chi phí một cặp vẫn tăng theo kích thước tập.

::: definition Định nghĩa 05.2 (Bài toán ước lượng Jaccard bằng chữ ký)
**Đầu vào.** $C$ tập $S_1,\ldots,S_C$ trên một vũ trụ hữu hạn $U$ gồm $R$ phần tử, lưu theo phần tử: với mỗi phần tử, danh sách các tập chứa nó; tổng độ dài các danh sách là $L$. Một số nguyên $n\ge1$.

**Đầu ra.** Với mỗi tập $S_c$, một véc-tơ $n$ thành phần, gọi là *chữ ký* (signature), sao cho với mọi cặp $S$, $T$, tỷ lệ $\widehat s$ các tọa độ bằng nhau của hai chữ ký có kỳ vọng bằng $\mathrm{SIM}(S,T)$ và phương sai giảm khi $n$ tăng.

**Giới hạn tài nguyên.** $n$ nhỏ hơn nhiều so với kích thước các tập; dữ liệu được đọc trong một lượt; bộ nhớ ngoài dữ liệu là $O(nC)$; so một cặp chữ ký tốn $n$ phép so.
:::

Kỳ vọng và phương sai lấy theo cách phương pháp chọn ngẫu nhiên hoán vị hay hàm băm; các tập cố định.

::: example Ví dụ 05.2 (Kho một triệu tài liệu)
**Dữ kiện.** Kho có $C=10^6$ tài liệu, mỗi tài liệu $50\,000$ ký tự; tập của mỗi tài liệu có khoảng $50\,000$ mã 4 byte, lưu thành danh sách tăng ngặt; chữ ký có $n=256$ thành phần 4 byte; một phép so tốn một nano giây.

**Số cặp.** $\binom{10^6}2=499\,999\,500\,000\approx5\cdot10^{11}$.

**So trên tập.** Theo Bổ đề 01.14, một cặp tốn không quá $50\,000+50\,000=10^5$ phép so, nên cả kho tốn không quá $499\,999\,500\,000\cdot10^5\approx5\cdot10^{16}$ phép so, tức $5\cdot10^7$ giây, khoảng 579 ngày.

**So trên chữ ký.** Một cặp tốn 256 phép so, cả kho $499\,999\,500\,000\cdot256\approx1{,}28\cdot10^{14}$ phép so, tức $1{,}28\cdot10^5$ giây, khoảng $1{,}48$ ngày.

**Bộ nhớ.** Một chữ ký chiếm $256\cdot4=1\,024$ byte, cả kho khoảng $10^9$ byte.
:::

**Ứng dụng.** Chữ ký theo Định nghĩa 05.2 có trong các thư viện và hệ thống sau, dưới tên MinHash.

- Lớp `MinHash` của datasketch (Python); độ dài chữ ký là tham số `num_perm` (datasketch, "MinHash").
- Lớp `MinHashLSH` của Apache Spark MLlib và bộ lọc `min_hash` của Elasticsearch (Apache Spark, "MinHash for Jaccard Distance"; Elasticsearch, "MinHash token filter").
- Lee và cộng sự lập chữ ký của tập cụm 5 từ; với mỗi cặp ứng viên, các tác giả tính Jaccard thật, giữ cặp trên $0{,}8$, rồi lọc tiếp bằng độ tương đồng chỉnh sửa (edit similarity) (Lee và cộng sự 2022, §4.2, Phụ lục A).

**Câu hỏi tự kiểm tra.**

1. Với $k=3$, hai chuỗi `abcdabd` và `abcxabd` có Jaccard $1/4$, nhỏ hơn $3/7$ của $k=2$. Chỉ ra các đoạn ba ký tự bị ký tự `x` làm đổi.
2. Kho $C=10^4$ thư điện tử, mỗi thư cho một tập không quá $1\,996$ phần tử (thư $2\,000$ ký tự, đoạn 5 ký tự), chữ ký dài $n=200$. So tổng số phép so khi xét mọi cặp trên tập (thủ tục trộn) và trên chữ ký.
3. Hai tài liệu khác nhau nhưng có cùng tập ký tự. Quy tắc nào của Ví dụ 05.1 cho chúng Jaccard 1, và quy tắc nào phân biệt được chúng?

::: solution Lời giải câu hỏi tự kiểm tra
1. Ký tự thứ tư nằm trong ba đoạn bắt đầu ở vị trí 1, 2, 3: `bcd`, `cda`, `dab` thành `bcx`, `cxa`, `xab`. Hai đoạn chung `abc`, `abd`; hợp $5+5-2=8$ phần tử.
2. Có $10^4\cdot9\,999/2=49\,995\,000$ cặp. Trên tập: không quá $49\,995\,000\cdot3\,992\approx2\cdot10^{11}$ phép so. Trên chữ ký: $49\,995\,000\cdot200\approx10^{10}$. Tỷ số $3\,992/200=19{,}96$ không phụ thuộc $C$, vì hai cách có cùng số cặp.
3. Tập ký tự cho Jaccard 1. Tập cả chuỗi phân biệt được (Jaccard 0); tập đoạn ngắn phân biệt được khi hai tài liệu khác nhau ở ít nhất một đoạn, ví dụ `ab` và `ba` có tập đoạn hai ký tự $\{\texttt{ab}\}$ và $\{\texttt{ba}\}$.
:::

Để chọn độ dài đoạn cho tài liệu thật, chúng ta cần biết một lần sửa phá bao nhiêu phần tử với mọi độ dài $k$, và lập tập của một tài liệu $50\,000$ ký tự tốn bao nhiêu thao tác.

<!-- note-topic-id: lec-05-topic-04 -->
## 2. Biểu diễn bằng tập: thuật toán tạo tập shingle

Cho tài liệu $D$ gồm $\ell$ ký tự và độ dài $k$; cần tập mọi đoạn $k$ ký tự liên tiếp của $D$, lập trong một lượt đọc $D$.

<!-- note-topic-id: lec-05-topic-05 -->
### 2.1 Tính chất: cửa sổ và tập $k$-shingle

::: definition Định nghĩa 05.3 (Cửa sổ và tập $k$-shingle)
Cho chuỗi $D$ gồm $\ell\ge0$ ký tự ở các vị trí $0,1,\ldots,\ell-1$ và số nguyên $k\ge1$.

- Với $0\le j\le\ell-k$, **cửa sổ** (window) tại vị trí $j$ là chuỗi con $D[j:j+k]$ gồm các ký tự ở vị trí $j,j+1,\ldots,j+k-1$.
- Một **$k$-shingle** (còn gọi là $k$-gram) của $D$ là một chuỗi độ dài $k$ xuất hiện như một cửa sổ của $D$.
- **Tập $k$-shingle** của $D$ là
$$
S_k(D)=\{D[j:j+k]:0\le j\le\ell-k\}.
$$
:::

Số vị trí bắt đầu hợp lệ là $w=\max(0,\ell-k+1)$: bằng $\ell-k+1$ khi $\ell\ge k$, và bằng 0 khi $\ell<k$, lúc đó $S_k(D)=\varnothing$. Với `abcdabd` và $k=2$, $w=6$ và $S_2(\texttt{abcdabd})=\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da},\texttt{bd}\}$ có 5 phần tử, vì cửa sổ ở vị trí 0 và vị trí 4 cùng là `ab`. Với $k=1$, tập shingle là tập ký tự của Ví dụ 05.1; với $k=\ell$, nó là tập một phần tử gồm cả chuỗi. Tập không lưu số lần lặp và thứ tự của các cửa sổ. Tập đoạn ký tự trong Định nghĩa 01.10 là tập $k$-shingle với một $k$ chung cho cả kho. Thay "ký tự" bằng "từ" được tập các cụm $k$ từ liên tiếp.

Thay ký tự ở vị trí $p$ chỉ đổi những cửa sổ chứa $p$, tức các cửa sổ bắt đầu từ $\max(0,p-k+1)$ đến $\min(p,\ell-k)$, nhiều nhất $k$ cửa sổ. Các cửa sổ khác giữ nguyên chuỗi của mình.

::: example Ví dụ 05.3 (Một ký tự đổi trong `abcdabd`)
**Dữ kiện.** $D=\texttt{abcdabd}$, $D'=\texttt{abcxabd}$, $k=2$; hai chuỗi khác nhau ở vị trí $p=3$.

**Cửa sổ đổi.** Các cửa sổ chứa vị trí 3 bắt đầu tại $\max(0,2)=2$ và $\min(3,5)=3$: `cd`, `da` của $D$ thành `cx`, `xa` của $D'$. Bốn cửa sổ còn lại trùng nhau.

**Hai tập.** $A=S_2(D)=\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da},\texttt{bd}\}$ và $A'=S_2(D')=\{\texttt{ab},\texttt{bc},\texttt{cx},\texttt{xa},\texttt{bd}\}$. Hai hiệu $A\setminus A'=\{\texttt{cd},\texttt{da}\}$ và $A'\setminus A=\{\texttt{cx},\texttt{xa}\}$ có $2=k$ phần tử mỗi hiệu; $\mathrm{SIM}(A,A')=3/7$.
:::

![Hai chuỗi abcdabd và abcxabd khác nhau ở vị trí 3; hai cửa sổ chứa vị trí đó đổi từ cd, da thành cx, xa; Jaccard 3/7.](img/lec-05/cua-so-mot-ky-tu.svg)

Hai ngoặc nét đứt trên hình là hai cửa sổ chứa vị trí bị đổi; chúng sinh hai phần tử của $A\setminus A'$ và hai phần tử của $A'\setminus A$.

::: proposition Mệnh đề 05.4 (Tính chất của tập $k$-shingle)
**Giả thiết.** $D$ là chuỗi $\ell$ ký tự, $k\ge1$, $w=\max(0,\ell-k+1)$. Ở (b), $D'$ nhận từ $D$ bằng cách thay một ký tự, $A=S_k(D)$, $A'=S_k(D')$ và $\ell\ge k$.

**Kết luận.**

- (a) $\lvert S_k(D)\rvert\le w$.
- (b) $\lvert A\setminus A'\rvert\le k$, $\lvert A'\setminus A\rvert\le k$, và
$$
\mathrm{SIM}(A,A')\ge\frac{\lvert A\rvert-k}{\lvert A\rvert+k}.
$$
- (c) $\mathrm{SIM}(S_k(D),S_k(D'))=1$ không kéo theo $D=D'$: với $k=2$, `abab` và `baba` có cùng tập $\{\texttt{ab},\texttt{ba}\}$.
:::

::: proof
**Số phần tử.** Mỗi vị trí bắt đầu cho một chuỗi, nên tập các chuỗi có không quá $w$ phần tử. Đó là (a).

**Hai hiệu.** Gọi $p$ là vị trí bị thay. Một cửa sổ không chứa $p$ có cùng chuỗi trong $D$ và $D'$, nên chuỗi đó thuộc cả $A$ và $A'$. Do đó mọi phần tử của $A\setminus A'$ là chuỗi của một cửa sổ chứa $p$ trong $D$; có nhiều nhất $k$ cửa sổ như vậy, nên $\lvert A\setminus A'\rvert\le k$. Đổi vai $D$ và $D'$ được $\lvert A'\setminus A\rvert\le k$.

**Cận Jaccard.** Ta có $\lvert A\cap A'\rvert=\lvert A\rvert-\lvert A\setminus A'\rvert\ge\lvert A\rvert-k$ và $\lvert A\cup A'\rvert=\lvert A\rvert+\lvert A'\setminus A\rvert\le\lvert A\rvert+k$. Vì $\ell\ge k$, $A\ne\varnothing$ nên mẫu số dương, và
$$
\mathrm{SIM}(A,A')=\frac{\lvert A\cap A'\rvert}{\lvert A\cup A'\rvert}\ge\frac{\lvert A\rvert-k}{\lvert A\rvert+k}.
$$
Khi $\lvert A\rvert<k$, vế phải âm và bất đẳng thức hiển nhiên đúng.

**Phản ví dụ.** `abab` có các cửa sổ `ab`, `ba`, `ab`; `baba` có `ba`, `ab`, `ba`; hai tập bằng nhau. Đó là (c). $\square$
:::

Với Ví dụ 05.3, $\lvert A\rvert=5$, $k=2$: cận là $(5-2)/(5+2)=3/7$, đúng bằng Jaccard thật, vì hai cửa sổ đổi đều sinh phần tử mới. Theo (b), mỗi lần sửa phá tới $k$ phần tử, nên $k$ lớn làm Jaccard nhạy hơn với sửa đổi. Theo (c), Jaccard 1 nghĩa là hai tài liệu có cùng tập đoạn độ dài $k$; thứ tự các đoạn có thể khác.

<!-- note-topic-id: lec-05-topic-06 -->
### 2.2 Ý tưởng, mã giả và chạy tay

Lập $S_k(D)$ là trượt một cửa sổ độ dài $k$ dọc tài liệu và giữ mỗi chuỗi một lần, giống bước nhóm theo khóa (Định nghĩa 02.10) cho mỗi khóa phân biệt đúng một nhóm. Hai chỗ khác: các khóa là chuỗi chồng lên nhau, và không giữ danh sách giá trị. Bảng băm khóa là chuỗi bỏ được cửa sổ trùng mà không so với từng phần tử đã có.

::: algorithm Thuật toán 05.5 (Tạo tập shingle: TẠO-TẬP-SHINGLE)
**Đầu vào.** Chuỗi $D$ gồm $\ell\ge0$ ký tự; số nguyên $k\ge1$.

**Đầu ra.** Tập $S_k(D)$ của Định nghĩa 05.3.

**Giả thiết.** Tập $S$ là một bảng băm các chuỗi: tra và chèn một chuỗi độ dài $k$ tốn thời gian kỳ vọng $O(k)$, và phép chèn giữ đúng một bản của mỗi chuỗi.

**Các bước.**

- TẠO-TẬP-SHINGLE($D$, $k$):
  1. *khởi tạo:* $S\leftarrow$ bảng băm rỗng.
  2. Với $j=0,1,\ldots,\ell-k$:
     - *cắt cửa sổ:* $q\leftarrow D[j:j+k]$;
     - *tra và chèn:* nếu $q\notin S$ thì chèn $q$ vào $S$.
  3. *trả tập:* trả $S$.

**Dừng.** Vòng lặp theo $j$ chạy đúng $w=\max(0,\ell-k+1)$ lần.

**Trường hợp biên.** Khi $\ell<k$, vòng lặp không chạy lần nào và thuật toán trả $\varnothing$.

**Chi phí.** Mô hình: đọc hay so một ký tự, một phép băm trên một ký tự là một thao tác (Định nghĩa 01.13).

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *khởi tạo* | 1 | $O(1)$ | $O(1)$ |
| *cắt cửa sổ* | $w$ | $k$ ký tự | $wk$ |
| *tra và chèn* | $w$ | $O(k)$ kỳ vọng | $O(wk)$ kỳ vọng |
:::

::: example Ví dụ 05.4 (Chạy tay TẠO-TẬP-SHINGLE trên `abcdabd`)
**Dữ kiện.** $D=\texttt{abcdabd}$, $\ell=7$, $k=2$; vòng lặp chạy $j=0,\ldots,5$.

**Cắt cửa sổ, tra và chèn.** Mỗi dòng là một lượt của vòng lặp; cột cuối là $S$ sau lượt đó.

| $j$ | $q=D[j:j+2]$ | $q\in S$? | $S$ |
|---:|---|---|---|
| 0 | `ab` | không | {`ab`} |
| 1 | `bc` | không | {`ab`, `bc`} |
| 2 | `cd` | không | {`ab`, `bc`, `cd`} |
| 3 | `da` | không | {`ab`, `bc`, `cd`, `da`} |
| 4 | `ab` | có | không đổi |
| 5 | `bd` | không | {`ab`, `bc`, `cd`, `da`, `bd`} |

**Trả tập.** Sáu cửa sổ cho năm shingle; lượt $j=4$ không chèn vì `ab` đã có từ lượt $j=0$.
:::

![Sáu cửa sổ dài hai của abcdabd: ab, bc, cd, da, ab, bd; hai cửa sổ ab cho cùng một phần tử.](img/lec-05/cua-so-shingle.svg)

Mỗi khung là một lượt *cắt cửa sổ* của bảng; hai khung `ab` ở vị trí 0 và 4 ứng với dòng "không" và dòng "có" của cột $q\in S$?.

<!-- note-topic-id: lec-05-topic-07 -->
### 2.3 Cài đặt

Hàm `tao_tap_shingle` cài TẠO-TẬP-SHINGLE bằng Python. Gói thực hành `materials/lec-05/code/` chứa mọi hàm của chương cùng các phép kiểm trên các ví dụ có số (hướng dẫn trong `practice-README.md`).

- `set` của Python là một bảng băm; `S.add(q)` tra rồi chèn, và không thêm bản thứ hai của một chuỗi đã có;
- `range(len(D) - k + 1)` rỗng khi `len(D) < k`, nên trường hợp biên không cần lệnh riêng;
- lát cắt `D[j:j + k]` tạo một chuỗi mới $k$ ký tự, đúng chi phí của bước *cắt cửa sổ*.

```python fold
def tao_tap_shingle(D, k):
    """TẠO-TẬP-SHINGLE: tập các chuỗi con độ dài k của D.

    D: chuỗi ký tự; k: số nguyên >= 1.
    set của Python là bảng băm: phép chèn giữ một bản của mỗi chuỗi.
    """
    S = set()                                  # khởi tạo
    for j in range(len(D) - k + 1):            # rỗng khi len(D) < k
        q = D[j:j + k]                         # cắt cửa sổ
        S.add(q)                               # tra và chèn
    return S                                   # trả tập
```

Lời gọi `tao_tap_shingle("abcdabd", 2)` trả tập năm chuỗi của Ví dụ 05.4, và `tao_tap_shingle("abc", 5)` trả tập rỗng.

<!-- note-topic-id: lec-05-topic-08 -->
### 2.4 Tính đúng và chi phí

::: proposition Mệnh đề 05.6 (Tính đúng và chi phí của TẠO-TẬP-SHINGLE)
**Giả thiết.** Đầu vào và giả thiết của Thuật toán 05.5.

**Kết luận.**

- (a) Thuật toán dừng sau $w$ lượt và trả $S_k(D)$.
- (b) Thời gian kỳ vọng là $O(1+wk)$, kỳ vọng lấy theo hàm băm của bảng; bộ nhớ của $S$ là không quá $w$ chuỗi, tức không quá $wk$ ký tự.
- (c) Nếu mọi khóa của bảng băm rơi vào cùng một thùng, mỗi phép tra so với mọi phần tử đã có, và thời gian xấu nhất là $O(w^2k)$.
:::

::: proof
Bất biến: trước lượt $j$ của vòng lặp,
$$
S=\{D[i:i+k]:0\le i<j\},
$$
mỗi chuỗi một bản.

**Khởi tạo.** Trước lượt $j=0$, bước *khởi tạo* đặt $S$ rỗng, đúng vế phải với tập chỉ số rỗng.

**Duy trì.** Lượt $j$ *cắt cửa sổ* $q=D[j:j+k]$. Nếu $q\in S$, $S$ không đổi và $S\cup\{q\}=S$; nếu $q\notin S$, *tra và chèn* thêm đúng một bản của $q$. Trong cả hai trường hợp, sau lượt $j$, $S=\{D[i:i+k]:0\le i<j+1\}$, mỗi chuỗi một bản.

**Kết thúc.** Vòng lặp dừng sau lượt cuối $j=\ell-k$, tức sau $w$ lượt; khi $\ell<k$ nó không chạy và $S=\varnothing=S_k(D)$. Khi $\ell\ge k$, bất biến với $j=\ell-k+1$ cho $S=S_k(D)$ theo Định nghĩa 05.3. Đó là (a).

**Chi phí.** Cộng cột đóng góp của bảng chi phí trong Thuật toán 05.5 và dùng tuyến tính của kỳ vọng cho $w$ phép tra và chèn: $O(1)+wk+O(wk)=O(1+wk)$ kỳ vọng. Mỗi lượt thêm nhiều nhất một chuỗi $k$ ký tự, nên $S$ có không quá $w$ chuỗi. Đó là (b). Khi mọi khóa cùng thùng, lượt $j$ so $q$ với tới $j$ chuỗi đã có, mỗi lần so tốn tới $k$ thao tác; tổng $\sum_{j<w}jk=O(w^2k)$. Đó là (c). $\square$
:::

Với tài liệu $\ell=50\,000$ ký tự và $k=9$, vòng lặp chạy $w=49\,992$ lượt và đọc $wk=449\,928$ ký tự khi cắt cửa sổ.

::: exercise Bài tập 05.1 (Cửa sổ, shingle và cận Jaccard)
Cho $D=\texttt{abcdabd}$ và $D'=\texttt{abcdabc}$; hai chuỗi chỉ khác ở ký tự cuối, vị trí 6.

- (a) Với $k=2$, lập $S_2(D')$, tính $\mathrm{SIM}(S_2(D),S_2(D'))$ và so với cận của Mệnh đề 05.4(b).
- (b) Làm lại câu (a) với $k=3$.
- (c) Một tài liệu $\ell=50\,000$ ký tự có $\lvert S_9(D)\rvert=49\,992$. Tính cận dưới của Mệnh đề 05.4(b) cho Jaccard giữa tài liệu đó và tài liệu nhận được bằng cách thay một ký tự.
:::

::: hint
Câu (a): ký tự cuối thuộc bao nhiêu cửa sổ, và chuỗi mới của cửa sổ đó đã có trong tập chưa.
:::

::: solution
**Câu (a).** Cửa sổ chứa vị trí 6 chỉ có cửa sổ bắt đầu tại 5: `bd` thành `bc`. $S_2(D')=\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da}\}$, vì `bc` đã có từ vị trí 1. Giao có 4 phần tử, hợp $\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da},\texttt{bd}\}$ có 5, nên Jaccard bằng $4/5$. Cận là $(5-2)/(5+2)=3/7<4/5$: chỉ một cửa sổ chứa vị trí bị đổi, ít hơn $k=2$, và chuỗi mới của nó không thêm phần tử nào.

**Câu (b).** $S_3(D)=\{\texttt{abc},\texttt{bcd},\texttt{cda},\texttt{dab},\texttt{abd}\}$ và $S_3(D')=\{\texttt{abc},\texttt{bcd},\texttt{cda},\texttt{dab}\}$, vì cửa sổ cuối `abc` trùng cửa sổ đầu. Jaccard bằng $4/5$; cận là $(5-3)/(5+3)=1/4$.

**Câu (c).** $(49\,992-9)/(49\,992+9)=49\,983/50\,001\approx0{,}99964$.

**Kiểm tra lại.** Câu (a), (b): $\lvert S\rvert+\lvert T\rvert-\lvert S\cap T\rvert=5+4-4=5$. Câu (c): $1-49\,983/50\,001=18/50\,001=2k/(\lvert A\rvert+k)$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 05.4(b), bước nào cần việc cửa sổ không chứa $p$ giữ nguyên chuỗi? Nếu $D'$ nhận từ $D$ bằng cách chèn thêm một ký tự thay vì thay một ký tự, bước đó còn đúng không, xét `abcdabd` và `abcxdabd` với $k=2$?
2. Nếu bước *tra và chèn* của Thuật toán 05.5 được thay bằng "nối $q$ vào cuối danh sách $S$", thuật toán trả gì trên `abcdabd` với $k=2$, và phần nào trong chứng minh Mệnh đề 05.6 hỏng?
3. Tài liệu $D'$ nhận từ $D$ bằng hai phép thay ký tự ở hai vị trí. Viết cận dưới tương ứng của Jaccard theo $\lvert A\rvert$ và $k$.

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước *hai hiệu*. Với phép chèn, bước đó không đúng nguyên văn: sau chỗ chèn, cửa sổ thứ $j$ của $D'$ là cửa sổ thứ $j-1$ của $D$. So theo chuỗi, phép chèn phá $k-1$ cửa sổ vắt qua chỗ chèn và tạo $k$ cửa sổ chứa ký tự mới, nên $\lvert A\setminus A'\rvert\le k-1$, $\lvert A'\setminus A\rvert\le k$ và cận của (b) vẫn đúng. Trên ví dụ: $A\setminus A'=\{\texttt{cd}\}$, $A'\setminus A=\{\texttt{cx},\texttt{xd}\}$, Jaccard $4/7\ge3/7$.
2. Danh sách sáu phần tử `ab`, `bc`, `cd`, `da`, `ab`, `bd`, có `ab` hai lần. Phần *duy trì* hỏng: bất biến đòi mỗi chuỗi một bản.
3. Mỗi phép thay làm thêm không quá $k$ phần tử vào mỗi hiệu, nên $\lvert A\setminus A'\rvert\le2k$, $\lvert A'\setminus A\rvert\le2k$ và $\mathrm{SIM}(A,A')\ge(\lvert A\rvert-2k)/(\lvert A\rvert+2k)$.
:::

Tập shingle của tài liệu $50\,000$ ký tự với $k=9$ có tới $49\,992$ chuỗi 9 byte, tức $449\,928$ byte, gấp chín lần tài liệu, và Thuật toán 05.5 coi mỗi dấu cách, dấu tab hay ký tự xuống dòng là một ký tự như mọi ký tự khác.

<!-- note-topic-id: lec-05-topic-09 -->
## 3. Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle

Hai bản của một tài liệu có thể chỉ khác cách ngắt dòng. Viết `␣` cho dấu cách và `↵` cho ký tự xuống dòng. Với $k=2$, bản `ab␣ab` cho tập $\{\texttt{ab},\texttt{b␣},\texttt{␣a}\}$; bản `ab␣␣↵ab` cho năm shingle, ba trong số đó chứa `␣␣` hay `↵`. Jaccard chỉ còn $2/6=1/3$.

<!-- note-topic-id: lec-05-topic-10 -->
### 3.1 Ý tưởng: chuẩn hóa, độ dài $k$ và mã 4 byte

Trước khi cắt cửa sổ, chúng ta đưa ra ba quyết định.

- **Chuẩn hóa khoảng trắng.** Thay mỗi dãy liên tiếp gồm một hay nhiều ký tự trắng (dấu cách, tab, xuống dòng) bằng một dấu cách. Hai bản trên cùng thành `ab␣ab`. Một lựa chọn mạnh hơn là bỏ hẳn mọi khoảng trắng, như ví dụ sau.
- **Độ dài $k$.** $k$ phải đủ lớn để một shingle cho trước hiếm khi xuất hiện trong một tài liệu bất kỳ; nếu không, mọi tài liệu chứa gần đủ các shingle phổ biến và Jaccard của mọi cặp đều cao, như tập ký tự của Ví dụ 05.1.
- **Mã 4 byte.** Thay mỗi shingle $q$ gồm $k$ ký tự bằng mã $g(q)\in\{0,\ldots,2^{32}-1\}$ của một hàm băm $g$ dùng chung cho cả kho; tập mã chiếm 4 byte mỗi phần tử, bất kể $k$.

::: example Ví dụ 05.5 (Bỏ khoảng trắng với “touch down” và “touchdown”)
**Dữ kiện.** $D_1=$ "The plane was ready for touch down", $D_2=$ "The quarterback scored a touchdown", $k=9$; mỗi chuỗi có 34 ký tự.

**Giữ dấu cách.** Mỗi chuỗi có $34-9+1=26$ cửa sổ, cho 26 shingle khác nhau. Không shingle nào chung: "touch down" có dấu cách ở giữa, nên không cửa sổ 9 ký tự nào của $D_1$ trùng `touchdown`. Jaccard bằng $0$.

**Bỏ mọi dấu cách.** $D_1$ còn 28 ký tự, cho 20 shingle; $D_2$ còn 30 ký tự, cho 22 shingle. Shingle chung duy nhất là `touchdown`; hợp có $20+22-1=41$ phần tử. Jaccard bằng $1/41\approx0{,}024$.
:::

Bỏ mọi dấu cách bắt được cách viết liền và cách viết tách của cùng một từ, nhưng làm mất ranh giới giữa các từ. Giữ một dấu cách thì mỗi shingle còn ghi ranh giới từ.

::: remark Nhận xét 05.7 (Chọn độ dài $k$ và kích thước của mã)
Với bảng chữ cái 26 chữ cái và dấu cách, có $27^5=14\,348\,907$ chuỗi 5 ký tự, nhiều hơn số ký tự của một thư điện tử thông thường, nên $k=5$ phù hợp cho thư điện tử. Các chữ cái không xuất hiện đều nhau; quy tắc thực hành là coi văn bản tiếng Anh có khoảng 20 ký tự thường dùng và chọn $k$ sao cho $20^k$ lớn hơn nhiều so với số shingle của một tài liệu. Với bài báo nghiên cứu, $k=9$ được xem là an toàn.

Với $k=9$, có $27^9\approx7{,}6\cdot10^{12}$ chuỗi, nhiều hơn $2^{32}=4\,294\,967\,296$ giá trị 4 byte, nên băm 9-shingle thành 4 byte có thể làm hai shingle khác nhau trùng mã. Lưu thẳng 4-shingle cũng tốn 4 byte mỗi phần tử, nhưng chỉ có khoảng $20^4=160\,000$ chuỗi 4 ký tự thường gặp, tức khoảng $3{,}7\cdot10^{-5}$ số giá trị 4 byte, nên hai tài liệu không liên quan vẫn chung nhiều 4-shingle. Mã của 9-shingle trải trên gần hết các giá trị 4 byte; cùng 4 byte, 9-shingle băm phân biệt tài liệu tốt hơn (MMDS, §3.2.2–3.2.3, tr.79–80).
:::

<!-- note-topic-id: lec-05-topic-11 -->
### 3.2 Mã giả, chạy tay và cài đặt

Thuật toán sau là TẠO-TẬP-SHINGLE với hai bước thêm: chuẩn hóa trước vòng lặp và băm mỗi cửa sổ trước khi chèn.

::: algorithm Thuật toán 05.8 (Tạo tập mã shingle: TẠO-TẬP-MÃ)
**Đầu vào.** Chuỗi $D$ gồm $\ell$ ký tự; số nguyên $k\ge1$; hàm $g$ từ chuỗi $k$ ký tự vào $\{0,\ldots,2^{32}-1\}$, dùng chung cho mọi tài liệu của kho.

**Đầu ra.** Tập $g(S_k(D^\ast))=\{g(q):q\in S_k(D^\ast)\}$, với $D^\ast$ là $D$ sau chuẩn hóa khoảng trắng.

**Giả thiết.** Tính $g$ trên một chuỗi $k$ ký tự tốn $O(k)$; tập mã là bảng băm các số 4 byte, tra và chèn tốn thời gian kỳ vọng $O(1)$.

**Các bước.**

- CHUẨN-HÓA-KHOẢNG-TRẮNG($D$): đọc $D$ từ trái sang phải, thay mỗi dãy liên tiếp các ký tự trắng bằng một dấu cách; trả chuỗi $D^\ast$.
- TẠO-TẬP-MÃ($D$, $k$, $g$):
  1. *chuẩn hóa:* $D^\ast\leftarrow$ CHUẨN-HÓA-KHOẢNG-TRẮNG($D$); $\ell^\ast\leftarrow$ số ký tự của $D^\ast$.
  2. *khởi tạo:* $S\leftarrow$ bảng băm rỗng.
  3. Với $j=0,1,\ldots,\ell^\ast-k$:
     - *cắt cửa sổ:* $q\leftarrow D^\ast[j:j+k]$;
     - *băm:* $v\leftarrow g(q)$;
     - *tra và chèn:* nếu $v\notin S$ thì chèn $v$ vào $S$.
  4. *trả tập:* trả $S$.

**Dừng.** Chuẩn hóa đọc $D$ một lần; vòng lặp chạy $w^\ast=\max(0,\ell^\ast-k+1)\le w$ lần.

**Chi phí.** Mô hình như Thuật toán 05.5; một phép tra hay chèn số 4 byte là $O(1)$ thao tác kỳ vọng.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *chuẩn hóa* | 1 | $\ell$ ký tự | $O(\ell)$ |
| *cắt cửa sổ*, *băm* | $w^\ast$ | $O(k)$ | $O(w^\ast k)$ |
| *tra và chèn* | $w^\ast$ | $O(1)$ kỳ vọng | $O(w^\ast)$ kỳ vọng |
:::

So với Thuật toán 05.5, khóa của bảng băm là số 4 byte thay cho chuỗi $k$ ký tự, nên bộ nhớ của tập là $4\lvert S\rvert$ byte.

::: example Ví dụ 05.6 (Chạy tay TẠO-TẬP-MÃ trên một chuỗi có ký tự xuống dòng)
**Dữ kiện.** $D=\texttt{ab␣␣↵ab}$ (7 ký tự), $k=2$. Đánh chỉ số $\mathrm a\mapsto0$, $\mathrm b\mapsto1$, `␣`$\,\mapsto2$, `↵`$\,\mapsto3$ và đặt $g(xy)=4\cdot\operatorname{idx}(x)+\operatorname{idx}(y)$; $g$ đơn ánh trên các chuỗi hai ký tự của bảng chữ này.

**Chuẩn hóa.** Dãy `␣␣↵` thành một dấu cách: $D^\ast=\texttt{ab␣ab}$, $\ell^\ast=5$, vòng lặp chạy $j=0,\ldots,3$.

**Cắt cửa sổ, băm, tra và chèn.**

| $j$ | $q$ | $v=g(q)$ | $v\in S$? | $S$ |
|---:|---|---:|---|---|
| 0 | `ab` | $4\cdot0+1=1$ | không | {1} |
| 1 | `b␣` | $4\cdot1+2=6$ | không | {1, 6} |
| 2 | `␣a` | $4\cdot2+0=8$ | không | {1, 6, 8} |
| 3 | `ab` | $1$ | có | không đổi |

**Trả tập.** $\{1,6,8\}$, cũng là tập mã của `ab␣ab`, nên Jaccard của hai bản ở đầu mục tăng từ $1/3$ lên $1$. Không chuẩn hóa, $D$ cho năm mã $\{1,6,10,11,12\}$, gồm cả mã của `␣␣`, `␣↵`, `↵a`.
:::

Hàm `chuan_hoa_khoang_trang` cài CHUẨN-HÓA-KHOẢNG-TRẮNG và `tao_tap_ma` cài TẠO-TẬP-MÃ:

- biểu thức chính quy `\s+` khớp mọi dãy ký tự trắng liên tiếp, và `re.sub` thay mỗi dãy đó bằng một dấu cách trong một lượt đọc;
- tham số `g` là một hàm Python nhận chuỗi và trả số nguyên; ví dụ `lambda q: zlib.crc32(q.encode("utf-8"))` trả một số 32 bit, cùng giá trị cho cùng chuỗi ở mọi lần chạy. CRC32 là một hàm cố định, không được chọn ngẫu nhiên.

```python fold
import re


def chuan_hoa_khoang_trang(D):
    """CHUẨN-HÓA-KHOẢNG-TRẮNG: mỗi dãy ký tự trắng thành một dấu cách."""
    return re.sub(r"\s+", " ", D)


def tao_tap_ma(D, k, g):
    """TẠO-TẬP-MÃ: tập mã g(q) của các k-shingle sau chuẩn hóa.

    g: hàm từ chuỗi độ dài k vào {0, ..., 2**32 - 1}, dùng chung cho cả kho.
    """
    D = chuan_hoa_khoang_trang(D)              # chuẩn hóa
    S = set()                                  # khởi tạo
    for j in range(len(D) - k + 1):
        q = D[j:j + k]                         # cắt cửa sổ
        S.add(g(q))                            # băm, tra và chèn
    return S                                   # trả tập
```

Với hàm `g` của Ví dụ 05.6, lời gọi `tao_tap_ma("ab  \nab", 2, g)` trả `{1, 6, 8}`.

<!-- note-topic-id: lec-05-topic-12 -->
### 3.3 Bảo toàn Jaccard và chi phí

Thay shingle bằng mã chỉ có ích nếu Jaccard của hai tập mã gần Jaccard của hai tập shingle.

::: example Ví dụ 05.7 (Một lần trùng mã)
**Dữ kiện.** $S=\{\texttt{ab},\texttt{bc},\texttt{cd}\}$, $T=\{\texttt{ab}\}$, $\mathrm{SIM}(S,T)=1/3$. Hàm $g$ cho $g(\texttt{ab})=g(\texttt{bc})=0$ và $g(\texttt{cd})=1$.

**Tập mã.** $g(S)=\{0,1\}$, $g(T)=\{0\}$; giao $\{0\}$, hợp $\{0,1\}$, Jaccard $1/2$.
:::

Hai shingle `ab`, `bc` của $S$ trùng mã, nên $g(S)$ mất một phần tử chỉ thuộc $S$ và Jaccard tăng từ $1/3$ lên $1/2$.

::: proposition Mệnh đề 05.9 (Mã băm và Jaccard)
**Giả thiết.** $S$, $T$ là hai tập shingle hữu hạn, $S\cup T\ne\varnothing$; $g$ là hàm từ shingle vào $\{0,\ldots,B-1\}$, ở đây $B=2^{32}$.

**Kết luận.**

- (a) Nếu $g$ đơn ánh trên $S\cup T$ thì $\mathrm{SIM}(g(S),g(T))=\mathrm{SIM}(S,T)$.
- (b) Nếu $g$ được chọn ngẫu nhiên sao cho với hai shingle khác nhau bất kỳ $\Pr[g(q)=g(q')]\le1/B$, thì kỳ vọng của số cặp shingle khác nhau trong $S\cup T$ có cùng mã không vượt $\lvert S\cup T\rvert(\lvert S\cup T\rvert-1)/(2B)$.
:::

::: proof
**Đơn ánh.** Khi $g$ đơn ánh trên $S\cup T$, một mã $v$ thuộc cả $g(S)$ và $g(T)$ khi và chỉ khi shingle duy nhất có mã $v$ thuộc cả $S$ và $T$. Do đó $g$ là song ánh từ $S\cap T$ lên $g(S)\cap g(T)$ và từ $S\cup T$ lên $g(S)\cup g(T)$; hai tỷ số bằng nhau. Đó là (a).

**Trùng mã.** Với mỗi cặp không thứ tự $\{q,q'\}$ gồm hai shingle khác nhau của $S\cup T$, đặt $I_{q,q'}=\mathbf 1[g(q)=g(q')]$; $\mathbb E[I_{q,q'}]\le1/B$. Số cặp trùng mã là tổng của $\binom{\lvert S\cup T\rvert}2$ biến chỉ báo, nên theo tuyến tính của kỳ vọng, kỳ vọng của tổng không vượt $\binom{\lvert S\cup T\rvert}2/B$. Đó là (b). $\square$
:::

Với hai tài liệu $50\,000$ ký tự, $k=9$ và $g$ ngẫu nhiên như ở (b), $\lvert S\cup T\rvert\le2\cdot49\,992=99\,984$, nên số cặp trùng mã có kỳ vọng không quá $99\,984\cdot99\,983/(2\cdot2^{32})\approx1{,}16$. Mỗi lần trùng đổi giao và hợp, mỗi đại lượng nhiều nhất một phần tử, trên hợp khoảng $10^5$ phần tử, nên Jaccard đổi cỡ $10^{-5}$. Ở Ví dụ 05.7, Jaccard đổi $1/6$ vì hợp chỉ có ba phần tử.

**Chi phí.** Cộng bảng của Thuật toán 05.8: thời gian kỳ vọng $O(\ell+w^\ast k)$. Tập mã có không quá $w$ phần tử 4 byte, tức không quá $4w$ byte. Với $\ell=50\,000$ và $k=9$: $4\cdot49\,992=199\,968$ byte, so với $449\,928$ byte của tập shingle ở Mục 2.

::: remark Nhận xét 05.10 (Trong thực hành)
MOSS chỉ giữ một phần các mã làm dấu vân tay (fingerprint): trong mỗi đoạn gồm một số cố định mã liên tiếp, giữ mã nhỏ nhất, theo quy tắc winnowing (Schleimer, Wilkerson và Aiken 2003, §1, §4). Tập con đó đủ để phát hiện đoạn chép chung dài, nhưng tỷ lệ mã chung trên tập con không còn là Jaccard của hai tập mã đầy đủ.
:::

::: exercise Bài tập 05.2 (Độ dài shingle, kích thước tập mã và trùng mã)
- (a) Tìm $k$ nhỏ nhất sao cho $20^k>2^{32}$.
- (b) Một thư điện tử có $2\,000$ ký tự sau chuẩn hóa và $k=5$. Tính số cửa sổ và cận trên của số byte của tập mã 4 byte.
- (c) Cho $S=\{\texttt{ab},\texttt{bc}\}$, $T=\{\texttt{cd},\texttt{de}\}$. Chọn $g$ trùng mã đúng một cặp sao cho Jaccard của hai tập mã bằng $1/3$, và tính Jaccard trước khi băm.
:::

::: hint
Câu (c): cặp trùng mã phải gồm một shingle của $S$ và một shingle của $T$.
:::

::: solution
**Câu (a).** $20^7=1\,280\,000\,000<4\,294\,967\,296=2^{32}<20^8=25\,600\,000\,000$, nên $k=8$.

**Câu (b).** $2\,000-5+1=1\,996$ cửa sổ, tập mã có không quá $1\,996$ phần tử, tức không quá $4\cdot1\,996=7\,984$ byte.

**Câu (c).** Trước khi băm, $S\cap T=\varnothing$ nên Jaccard bằng $0$. Chọn $g(\texttt{ab})=g(\texttt{cd})=0$, $g(\texttt{bc})=1$, $g(\texttt{de})=2$: $g(S)=\{0,1\}$, $g(T)=\{0,2\}$, giao $\{0\}$, hợp $\{0,1,2\}$, Jaccard $1/3$.

**Kiểm tra lại.** Câu (c): $\lvert g(S)\rvert+\lvert g(T)\rvert-\lvert g(S)\cap g(T)\rvert=2+2-1=3$, khớp hợp ba phần tử.
:::

**Câu hỏi tự kiểm tra.**

1. Đánh chỉ số $\mathrm a\mapsto0$, $\mathrm b\mapsto1$, $\mathrm c\mapsto2$, $\mathrm d\mapsto3$, $\mathrm x\mapsto4$ và đặt $g(xy)=(5\cdot\operatorname{idx}(x)+\operatorname{idx}(y))\bmod7$. Tính tập mã của `abcdabd` và `abcxabd` với $k=2$ và Jaccard của hai tập mã. Điều kiện nào của Mệnh đề 05.9(a) bị vi phạm?
2. Nếu đảo hai bước, cắt cửa sổ trên $D$ rồi mới chuẩn hóa từng shingle, tập mã của $D=\texttt{ab␣␣↵ab}$ ở Ví dụ 05.6 có còn là $\{1,6,8\}$ không? Giải thích vì sao.
3. Theo Mệnh đề 05.9(b), với $B=2^{32}$, hợp $S\cup T$ cần cỡ bao nhiêu phần tử để số cặp trùng mã kỳ vọng đạt khoảng 1?

::: solution Lời giải câu hỏi tự kiểm tra
1. `abcdabd`: `ab`$\to1$, `bc`$\to7\bmod7=0$, `cd`$\to13\bmod7=6$, `da`$\to15\bmod7=1$, `bd`$\to8\bmod7=1$; tập $\{0,1,6\}$. `abcxabd`: `ab`$\to1$, `bc`$\to0$, `cx`$\to14\bmod7=0$, `xa`$\to20\bmod7=6$, `bd`$\to1$; tập $\{0,1,6\}$. Jaccard bằng $1$, so với $3/7$ trước khi băm. Hợp có bảy shingle nhưng chỉ ba mã: `ab`, `da`, `bd` cùng mã 1; `bc`, `cx` cùng mã 0; `cd`, `xa` cùng mã 6. Vậy $g$ không đơn ánh trên $S\cup T$.
2. Không. Các cửa sổ `␣␣`, `␣↵`, `↵a` chuẩn hóa thành `␣`, `␣`, `␣a`, nên tập có thêm chuỗi `␣` một ký tự, không phải 2-shingle của $D^\ast$. Chuẩn hóa phải đi trước cắt cửa sổ.
3. Với $u=\lvert S\cup T\rvert$, $u(u-1)/(2B)\approx1$ khi $u\approx\sqrt{2B}=\sqrt{2^{33}}\approx92\,682$.
:::

Tập mã của một tài liệu $50\,000$ ký tự chiếm tới $199\,968$ byte, và so hai tập như vậy bằng thủ tục trộn vẫn tốn tới $10^5$ phép so; với $499\,999\,500\,000$ cặp của kho một triệu tài liệu, tổng là $5\cdot10^{16}$ phép so.

<!-- note-topic-id: lec-05-topic-13 -->
## 4. Ước lượng Jaccard: chữ ký MinHash

Bài toán 2 (Định nghĩa 05.2) đòi thay mỗi tập mã bằng một chữ ký $n$ thành phần, với $n$ vài trăm, sao cho tỷ lệ tọa độ trùng của hai chữ ký có kỳ vọng bằng Jaccard.

<!-- note-topic-id: lec-05-topic-14 -->
### 4.1 Tính chất: ma trận đặc trưng và ba loại hàng

Bốn tập sau trên vũ trụ năm phần tử là ví dụ chung của bài toán 2.

::: example Ví dụ 05.8 (Bốn tập đặc trưng)
**Dữ kiện.** $U=\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e\}$, $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$.

**Jaccard của sáu cặp.**

| Cặp | Giao | Hợp | $\mathrm{SIM}$ |
|---|---|---|---|
| $S_1,S_2$ | $\varnothing$ | $\{\mathrm a,\mathrm c,\mathrm d\}$ | $0$ |
| $S_1,S_3$ | $\{\mathrm d\}$ | $\{\mathrm a,\mathrm b,\mathrm d,\mathrm e\}$ | $1/4$ |
| $S_1,S_4$ | $\{\mathrm a,\mathrm d\}$ | $\{\mathrm a,\mathrm c,\mathrm d\}$ | $2/3$ |
| $S_2,S_3$ | $\varnothing$ | $\{\mathrm b,\mathrm c,\mathrm d,\mathrm e\}$ | $0$ |
| $S_2,S_4$ | $\{\mathrm c\}$ | $\{\mathrm a,\mathrm c,\mathrm d\}$ | $1/3$ |
| $S_3,S_4$ | $\{\mathrm d\}$ | $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e\}$ | $1/5$ |
:::

Các phương pháp tính chữ ký đọc các tập theo phần tử: với mỗi phần tử, những tập nào chứa nó.

::: definition Định nghĩa 05.11 (Ma trận đặc trưng và biểu diễn theo hàng)
Cho các tập $S_1,\ldots,S_C$ trên vũ trụ $U$ gồm $R$ phần tử, mỗi phần tử được gán một mã hàng $r\in\{0,\ldots,R-1\}$.

- **Ma trận đặc trưng** (characteristic matrix) là $M\in\{0,1\}^{R\times C}$ với $M(r,c)=1$ khi và chỉ khi phần tử của hàng $r$ thuộc $S_c$.
- $L$ là số ô 1 của $M$, tức $L=\sum_{c=1}^C\lvert S_c\rvert$.
- **Biểu diễn theo hàng** lưu, với mỗi hàng $r$ có ít nhất một ô 1, danh sách $K(r)=\{c:M(r,c)=1\}$; tổng độ dài các danh sách là $L$.
:::

Với Ví dụ 05.8, gán $\mathrm a,\ldots,\mathrm e$ các mã hàng $0,\ldots,4$:

| Hàng $r$ | Phần tử | $S_1$ | $S_2$ | $S_3$ | $S_4$ | $K(r)$ |
|---:|---|:-:|:-:|:-:|:-:|---|
| 0 | $\mathrm a$ | 1 | 0 | 0 | 1 | $\{1,4\}$ |
| 1 | $\mathrm b$ | 0 | 0 | 1 | 0 | $\{3\}$ |
| 2 | $\mathrm c$ | 0 | 1 | 0 | 1 | $\{2,4\}$ |
| 3 | $\mathrm d$ | 1 | 0 | 1 | 1 | $\{1,3,4\}$ |
| 4 | $\mathrm e$ | 0 | 0 | 1 | 0 | $\{3\}$ |

Ma trận $M$ có $RC=20$ ô nhưng chỉ $L=9$ ô 1. Với kho tài liệu, $U$ là $2^{32}$ mã 4 byte và mỗi cột có tới $49\,992$ ô 1, nên $M$ rất thưa và chỉ biểu diễn theo hàng là lưu được.

Với một cặp cột $S$, $T$, mỗi hàng thuộc một trong ba loại:

- **loại X:** cả hai ô bằng 1, phần tử thuộc $S\cap T$;
- **loại Y:** đúng một ô bằng 1, phần tử thuộc $S\cup T$ nhưng không thuộc $S\cap T$;
- **loại Z:** cả hai ô bằng 0, phần tử nằm ngoài $S\cup T$.

Đặt $x$ là số hàng loại X và $y$ là số hàng loại Y. Khi đó $\lvert S\cap T\rvert=x$, $\lvert S\cup T\rvert=x+y$ và
$$
\mathrm{SIM}(S,T)=\frac{x}{x+y}.
$$
Hàng loại Z không xuất hiện trong công thức: thêm hay bớt phần tử nằm ngoài cả hai tập không đổi Jaccard.

::: example Ví dụ 05.9 (Ba loại hàng của cặp $S_1$, $S_4$)
**Phân loại.** $\mathrm a$: X; $\mathrm b$: Z; $\mathrm c$: Y ($S_4$ có, $S_1$ không); $\mathrm d$: X; $\mathrm e$: Z.

**Jaccard.** $x=2$, $y=1$, $\mathrm{SIM}(S_1,S_4)=2/(2+1)=2/3$, khớp bảng của Ví dụ 05.8.
:::

<!-- note-topic-id: lec-05-topic-15 -->
### 4.2 Ý tưởng, mã giả, chạy tay và cài đặt

Sắp các phần tử của $U$ theo một thứ tự ngẫu nhiên và ghi, cho mỗi tập, phần tử của nó đứng đầu thứ tự. Hai tập có cùng phần tử đứng đầu khi và chỉ khi phần tử đứng đầu của hợp thuộc giao, tức hàng loại X đến trước mọi hàng loại Y; hàng loại Z không ảnh hưởng. Lặp lại với $n$ thứ tự độc lập và đếm số thứ tự cho hai tập cùng kết quả.

::: example Ví dụ 05.10 (Một thứ tự cho bốn tập)
**Dữ kiện.** Bốn tập của Ví dụ 05.8; thứ tự $(\mathrm b,\mathrm e,\mathrm a,\mathrm d,\mathrm c)$.

**Phần tử đứng đầu.** $S_1=\{\mathrm a,\mathrm d\}$: $\mathrm b$, $\mathrm e$ không thuộc, $\mathrm a$ thuộc, cho $\mathrm a$. $S_2=\{\mathrm c\}$: $\mathrm c$ đứng cuối, cho $\mathrm c$. $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$: cho $\mathrm b$. $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$: cho $\mathrm a$.

**So.** Chỉ $S_1$, $S_4$ nhận cùng kết quả $\mathrm a$; với cặp này, $\mathrm a$ có hạng nhỏ nhất trong hợp $\{\mathrm a,\mathrm c,\mathrm d\}$ và là hàng loại X.
:::

![Thứ tự b, e, a, d, c trên S1 = {a, d} và S4 = {a, c, d}; cả hai tập gặp a trước tiên.](img/lec-05/minhash-hoan-vi.svg)

Hai phần tử $\mathrm b$, $\mathrm e$ đứng đầu thứ tự là hàng loại Z của cặp $S_1$, $S_4$ và bị bỏ qua; $\mathrm a$ là cột đầu tiên có chấm, ở cả hai tập.

::: definition Định nghĩa 05.12 (Hạng và MinHash)
Một **hoán vị** $\pi$ của $U$ là một cách sắp $R$ phần tử của $U$ thành dãy $(\pi_1,\ldots,\pi_R)$. **Hạng** của $u$ theo $\pi$ là vị trí của nó trong dãy: $\operatorname{rank}_\pi(u)=j$ khi $\pi_j=u$, với $j\in\{1,\ldots,R\}$. Với $S\subseteq U$ khác rỗng, **MinHash** của $S$ theo $\pi$ là phần tử có hạng nhỏ nhất:
$$
h_\pi(S)=\operatorname*{arg\,min}_{u\in S}\operatorname{rank}_\pi(u).
$$
Quy ước $h_\pi(\varnothing)=+\infty$.
:::

Ghi phần tử hay ghi hạng của nó cho cùng kết quả so, vì hai phần tử bằng nhau khi và chỉ khi hạng của chúng bằng nhau.

::: definition Định nghĩa 05.13 (Chữ ký MinHash và ước lượng Jaccard)
Cho $n$ hoán vị $\pi_1,\ldots,\pi_n$ của $U$.

- **Chữ ký MinHash** của $S$ là véc-tơ $\sigma(S)=\bigl(h_{\pi_1}(S),\ldots,h_{\pi_n}(S)\bigr)$.
- **Ma trận chữ ký** của $S_1,\ldots,S_C$ là ma trận $n\times C$ có cột $c$ là $\sigma(S_c)$.
- **Ước lượng Jaccard** của cặp $S$, $T$ là tỷ lệ tọa độ trùng:
$$
\widehat s(S,T)=\frac1n\sum_{i=1}^n\mathbf 1\bigl[h_{\pi_i}(S)=h_{\pi_i}(T)\bigr].
$$
:::

Ước lượng so hai chữ ký theo từng tọa độ. Hai chữ ký $(\mathrm a,\mathrm b)$ và $(\mathrm b,\mathrm a)$ có cùng tập giá trị $\{\mathrm a,\mathrm b\}$ nhưng $\widehat s=0$, vì tọa độ $i$ chỉ so hai kết quả của cùng hoán vị $\pi_i$.

::: algorithm Thuật toán 05.14 (Chữ ký MinHash theo hoán vị: CHỮ-KÝ-HOÁN-VỊ)
**Đầu vào.** Các tập $S_1,\ldots,S_C\subseteq U$; $n$ hoán vị $\pi_1,\ldots,\pi_n$ của $U$, mỗi hoán vị lưu thành dãy $R$ phần tử.

**Đầu ra.** Ma trận chữ ký $n\times C$; với một cặp cột, ước lượng $\widehat s$.

**Giả thiết.** Kiểm tra $u\in S$ tốn $O(1)$ (mỗi tập lưu trong một bảng băm). Thuật toán cho đúng đầu ra của Định nghĩa 05.2, nhưng đọc dữ liệu theo tập và lưu $n$ hoán vị, nên chưa đạt giới hạn tài nguyên của định nghĩa đó.

**Các bước.**

- MINHASH($S$, $\pi$):
  1. *duyệt theo thứ tự:* với $j=1,\ldots,R$, xét $u=\pi_j$;
     - *phần tử đầu:* nếu $u\in S$ thì trả $u$.
  2. Trả $+\infty$.
- CHỮ-KÝ-HOÁN-VỊ($S_1,\ldots,S_C$; $\pi_1,\ldots,\pi_n$):
  1. Với $c=1,\ldots,C$ và $i=1,\ldots,n$: *ghi chữ ký:* $\sigma(S_c)_i\leftarrow$ MINHASH($S_c$, $\pi_i$).
  2. Trả ma trận có cột $\sigma(S_1),\ldots,\sigma(S_C)$.
- ƯỚC-LƯỢNG-JACCARD($\sigma(S)$, $\sigma(T)$):
  1. *đếm trùng:* đếm các chỉ số $i$ có $\sigma(S)_i=\sigma(T)_i$.
  2. Trả số đếm được chia cho $n$.

**Dừng.** MINHASH xét không quá $R$ phần tử; các vòng lặp còn lại có số lượt cố định.

**Chi phí.** Mô hình: một phép kiểm tra thuộc tập, một phép so là một thao tác.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *duyệt theo thứ tự*, *phần tử đầu* | $nC$ lời gọi MINHASH | tới $R$ phép kiểm tra | tới $nRC$ |
| *ghi chữ ký* | $nC$ | $1$ | $nC$ |
| *đếm trùng* (một cặp) | $n$ | $1$ | $n$ |
:::

MINHASH dừng ở phần tử đầu tiên của $\pi$ thuộc $S$, nên tập lớn dừng sớm và tập nhỏ có thể phải duyệt gần hết $\pi$.

::: example Ví dụ 05.11 (Chạy tay với hai hoán vị)
**Dữ kiện.** Bốn tập của Ví dụ 05.8; $\pi_1=(\mathrm e,\mathrm a,\mathrm b,\mathrm c,\mathrm d)$, $\pi_2=(\mathrm d,\mathrm a,\mathrm c,\mathrm e,\mathrm b)$.

**Duyệt theo thứ tự, phần tử đầu.** Mỗi ô ghi các phần tử đã xét, phần tử cuối là MinHash.

| Tập | theo $\pi_1$ | $h_{\pi_1}$ | theo $\pi_2$ | $h_{\pi_2}$ |
|---|---|---|---|---|
| $S_1=\{\mathrm a,\mathrm d\}$ | $\mathrm e,\mathrm a$ | $\mathrm a$ | $\mathrm d$ | $\mathrm d$ |
| $S_2=\{\mathrm c\}$ | $\mathrm e,\mathrm a,\mathrm b,\mathrm c$ | $\mathrm c$ | $\mathrm d,\mathrm a,\mathrm c$ | $\mathrm c$ |
| $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$ | $\mathrm e$ | $\mathrm e$ | $\mathrm d$ | $\mathrm d$ |
| $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$ | $\mathrm e,\mathrm a$ | $\mathrm a$ | $\mathrm d$ | $\mathrm d$ |

**Ghi chữ ký.** $\sigma(S_1)=(\mathrm a,\mathrm d)$, $\sigma(S_2)=(\mathrm c,\mathrm c)$, $\sigma(S_3)=(\mathrm e,\mathrm d)$, $\sigma(S_4)=(\mathrm a,\mathrm d)$; tổng cộng $15$ phép kiểm tra thuộc tập.

**Đếm trùng.**

| Cặp | Tọa độ trùng | $\widehat s$ | $\mathrm{SIM}$ |
|---|---|---|---|
| $S_1,S_4$ | cả hai | $1$ | $2/3$ |
| $S_1,S_3$ | tọa độ 2 | $1/2$ | $1/4$ |
| $S_3,S_4$ | tọa độ 2 | $1/2$ | $1/5$ |
| $S_2,S_4$ | không | $0$ | $1/3$ |
| $S_1,S_2$; $S_2,S_3$ | không | $0$ | $0$ |
:::

Với $n=2$, $\widehat s$ chỉ nhận các giá trị $0$, $1/2$, $1$, nên không thể bằng $2/3$ hay $1/4$. Hai tập rời nhau, không cùng rỗng, không bao giờ cho cùng MinHash.

Ba hàm sau cài ba thủ tục của Thuật toán 05.14:

- hoán vị là một danh sách Python các phần tử; `math.inf` đóng vai $+\infty$;
- tập là `set`, nên `u in S` là phép kiểm tra $O(1)$ kỳ vọng.

```python fold
import math


def minhash(S, pi):
    """MINHASH: phần tử đầu tiên của S theo thứ tự pi (danh sách phần tử)."""
    for u in pi:                               # duyệt theo thứ tự
        if u in S:
            return u                           # phần tử đầu
    return math.inf                            # S rỗng


def chu_ky_hoan_vi(cac_tap, cac_pi):
    """CHỮ-KÝ-HOÁN-VỊ: chữ ký của mỗi tập, mỗi chữ ký dài n = len(cac_pi)."""
    return [[minhash(S, pi) for pi in cac_pi]  # ghi chữ ký
            for S in cac_tap]


def uoc_luong_jaccard(a, b):
    """ƯỚC-LƯỢNG-JACCARD: tỷ lệ tọa độ trùng của hai chữ ký cùng độ dài."""
    trung = sum(1 for x, y in zip(a, b) if x == y)   # đếm trùng
    return trung / len(a)
```

Với bốn tập và hai hoán vị của Ví dụ 05.11, `chu_ky_hoan_vi` trả `[['a', 'd'], ['c', 'c'], ['e', 'd'], ['a', 'd']]`, và `uoc_luong_jaccard` trên chữ ký của $S_1$, $S_4$ trả `1.0`.

<!-- note-topic-id: lec-05-topic-16 -->
### 4.3 Xác suất trùng bằng Jaccard

Khi hoán vị được chọn ngẫu nhiên, mỗi tọa độ của chữ ký là một phép thử, và xác suất hai tập trùng ở một tọa độ là đại lượng cần tính. Phép thử chỉ phụ thuộc phần tử có hạng nhỏ nhất trong $S\cup T$.

![Cặp S1, S4: a và d loại X cho MinHash trùng, c loại Y cho MinHash khác, b và e loại Z không được chọn.](img/lec-05/phan-tu-dau-hop.svg)

Nếu một trong hai phần tử loại X của hình đứng đầu hợp, hai MinHash trùng; nếu phần tử loại Y đứng đầu, chúng khác.

::: lemma Bổ đề 05.15 (Phần tử đứng đầu của một tập con)
**Giả thiết.** $\pi$ được chọn đều trong $R!$ hoán vị của $U$; $W\subseteq U$ khác rỗng.

**Kết luận.** Với mọi $u\in W$, $\Pr[h_\pi(W)=u]=1/\lvert W\rvert$.
:::

::: proof
Với $u,u'\in W$, gọi $\tau_{u,u'}$ là phép đổi chỗ $u$ và $u'$ trong dãy $\pi$. Phép này là song ánh trên tập các hoán vị, và là nghịch đảo của chính nó. Nếu $u$ đứng trước mọi phần tử khác của $W$ trong $\pi$ thì $u'$ đứng trước mọi phần tử khác của $W$ trong $\tau_{u,u'}(\pi)$, vì chỉ vị trí của $u$ và $u'$ đổi cho nhau. Do đó số hoán vị có $h_\pi(W)=u$ bằng số hoán vị có $h_\pi(W)=u'$. Các biến cố $h_\pi(W)=u$, $u\in W$, rời nhau và có hợp là toàn bộ không gian, nên mỗi biến cố có xác suất $1/\lvert W\rvert$. $\square$
:::

::: theorem Định lý 05.16 (Xác suất trùng MinHash bằng Jaccard)
**Giả thiết.** $\pi$ được chọn đều trong $R!$ hoán vị của $U$; $S,T\subseteq U$ với $S\cup T\ne\varnothing$.

**Kết luận.**
$$
\Pr\bigl[h_\pi(S)=h_\pi(T)\bigr]=\mathrm{SIM}(S,T).
$$
:::

::: proof
Đặt $u=h_\pi(S\cup T)$, phần tử đứng đầu của hợp.

**Phần tử đầu thuộc giao.** Nếu $u\in S\cap T$ thì $u$ có hạng nhỏ nhất trong $S$, vì $S\subseteq S\cup T$; vậy $h_\pi(S)=u$. Tương tự $h_\pi(T)=u$, nên hai MinHash trùng.

**Phần tử đầu ngoài giao.** Nếu $u\in S\setminus T$ thì $h_\pi(S)=u$, còn $h_\pi(T)$ là một phần tử của $T$ hoặc $+\infty$, khác $u$ vì $u\notin T$; hai MinHash khác nhau. Trường hợp $u\in T\setminus S$ đối xứng.

**Xác suất.** Vậy $h_\pi(S)=h_\pi(T)$ khi và chỉ khi $u\in S\cap T$. Theo Bổ đề 05.15 với $W=S\cup T$,
$$
\Pr\bigl[h_\pi(S)=h_\pi(T)\bigr]=\Pr[u\in S\cap T]=\frac{\lvert S\cap T\rvert}{\lvert S\cup T\rvert}=\frac{x}{x+y}=\mathrm{SIM}(S,T).\qquad\square
$$
:::

Chứng minh không dùng hàng loại Z: phần tử ngoài hợp đứng đâu trong $\pi$ cũng không đổi $h_\pi(S)$, $h_\pi(T)$.

::: example Ví dụ 05.12 (Đếm trên 120 hoán vị cho $S_1$, $S_4$)
**Dữ kiện.** $S_1=\{\mathrm a,\mathrm d\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$; $U$ có $5!=120$ hoán vị.

**Đếm.** Chọn 3 trong 5 vị trí cho $\mathrm a$, $\mathrm c$, $\mathrm d$: $\binom53=10$ cách. Xếp $\mathrm a$, $\mathrm c$, $\mathrm d$ vào đó: $3!=6$ cách, trong đó $4$ cách đặt $\mathrm a$ hoặc $\mathrm d$ trước. Xếp $\mathrm b$, $\mathrm e$ vào hai vị trí còn lại: $2$ cách. Hai MinHash trùng ở $10\cdot4\cdot2=80$ hoán vị.

**Xác suất.** $80/120=2/3=\mathrm{SIM}(S_1,S_4)$.
:::

![Phần tử đứng đầu hợp là a, c hoặc d, mỗi phần tử với xác suất 1/3; a và d cho kết quả trùng, c cho kết quả khác.](img/lec-05/mot-phep-thu.svg)

Mỗi lần chạy, phép so một tọa độ của hai chữ ký chỉ cho trùng hoặc khác; xác suất $2/3$ chỉ hiện ra qua tỷ lệ trên nhiều tọa độ. Hai giả thiết của Định lý 05.16 đều cần.

- **$\pi$ chọn đều.** Nếu luôn dùng $\pi=(\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e)$ thì $h_\pi(S_1)=\mathrm a$ và $h_\pi(S_3)=\mathrm b$ ở mọi lần chạy, nên xác suất trùng là $0$, khác $\mathrm{SIM}(S_1,S_3)=1/4$.
- **$S\cup T\ne\varnothing$.** Với $S=T=\varnothing$, quy ước cho $h_\pi(S)=h_\pi(T)=+\infty$ ở mọi hoán vị, nên xác suất trùng là $1$, trong khi Jaccard của hai tập rỗng không được định nghĩa.

<!-- note-topic-id: lec-05-topic-17 -->
### 4.4 Sai số và chi phí

Định lý 05.16 nói về một tọa độ. Ước lượng $\widehat s$ là trung bình của $n$ tọa độ; kỳ vọng và phương sai của nó quyết định chọn $n$ thế nào.

::: proposition Mệnh đề 05.17 (Ước lượng không chệch)
**Giả thiết.** Mỗi $\pi_i$, $i=1,\ldots,n$, có phân phối đều trên các hoán vị của $U$; $S\cup T\ne\varnothing$, $s=\mathrm{SIM}(S,T)$.

**Kết luận.** $\mathbb E[\widehat s(S,T)]=s$.
:::

::: proof
Đặt $I_i=\mathbf 1[h_{\pi_i}(S)=h_{\pi_i}(T)]$. Theo Định lý 05.16, $\mathbb E[I_i]=\Pr[I_i=1]=s$. Theo tuyến tính của kỳ vọng, $\mathbb E[\widehat s]=\frac1n\sum_{i=1}^n\mathbb E[I_i]=s$. Tuyến tính của kỳ vọng không đòi các $I_i$ độc lập. $\square$
:::

::: proposition Mệnh đề 05.18 (Phương sai của ước lượng)
**Giả thiết.** Như Mệnh đề 05.17, thêm: $\pi_1,\ldots,\pi_n$ được chọn độc lập.

**Kết luận.**
$$
\operatorname{Var}\bigl(\widehat s(S,T)\bigr)=\frac{s(1-s)}{n}.
$$
:::

::: proof
Mỗi $I_i$ là biến chỉ báo với $\Pr[I_i=1]=s$, nên $\operatorname{Var}(I_i)=s(1-s)$. Các $I_i$ độc lập vì $I_i$ chỉ phụ thuộc $\pi_i$. Phương sai của tổng các biến độc lập bằng tổng các phương sai, nên $\operatorname{Var}\bigl(\sum_iI_i\bigr)=ns(1-s)$, và $\operatorname{Var}(\widehat s)=\frac1{n^2}\cdot ns(1-s)=s(1-s)/n$. $\square$
:::

Nếu mọi $\pi_i$ là cùng một hoán vị, mọi $I_i$ bằng nhau, $\widehat s\in\{0,1\}$ và phương sai là $s(1-s)$, không giảm theo $n$; Mệnh đề 05.17 vẫn đúng, Mệnh đề 05.18 thì không.

::: corollary Hệ quả 05.19 (Cận độ lệch chuẩn theo $n$)
**Giả thiết.** Như Mệnh đề 05.18.

**Kết luận.** Với mọi $s\in[0,1]$, độ lệch chuẩn của $\widehat s$ không vượt $\dfrac1{2\sqrt n}$.
:::

::: proof
Ta có $s(1-s)=\tfrac14-\bigl(s-\tfrac12\bigr)^2\le\tfrac14$, nên $\sqrt{\operatorname{Var}(\widehat s)}\le\sqrt{1/(4n)}=1/(2\sqrt n)$. $\square$
:::

::: example Ví dụ 05.13 (Độ lệch chuẩn cho cặp $S_1$, $S_4$)
**Dữ kiện.** $s=2/3$, nên $s(1-s)=\tfrac23\cdot\tfrac13=\tfrac29$.

**$n=256$.** $\operatorname{Var}(\widehat s)=\tfrac{2/9}{256}=\tfrac1{1\,152}$; độ lệch chuẩn $\sqrt{1/1\,152}\approx0{,}029$; cận của Hệ quả 05.19 là $1/(2\sqrt{256})=1/32\approx0{,}031$.
:::

Giảm sai số một nửa đòi tăng $n$ bốn lần. Cận $1/(2\sqrt n)$ không phụ thuộc $s$, nên chọn được $n$ trước khi có dữ liệu.

::: proposition Mệnh đề 05.20 (Chi phí của chữ ký theo hoán vị)
**Giả thiết.** Thuật toán 05.14 với $C$ tập trên $U$ gồm $R$ phần tử, $n$ hoán vị lưu tường minh.

**Kết luận.**

- (a) So một cặp chữ ký tốn $n$ phép so; so mọi cặp tốn $n\,C(C-1)/2$ phép so.
- (b) Lập ma trận chữ ký tốn tới $nRC$ phép kiểm tra thuộc tập trong trường hợp xấu nhất, và bộ nhớ cho các hoán vị là $nR$ phần tử.
- (c) Bộ nhớ của ma trận chữ ký là $nC$ giá trị.
:::

::: proof
(a) ƯỚC-LƯỢNG-JACCARD duyệt $n$ tọa độ, mỗi tọa độ một phép so; có $C(C-1)/2$ cặp. (b) Có $nC$ lời gọi MINHASH, mỗi lời gọi xét không quá $R$ phần tử, và trường hợp xấu nhất xảy ra khi phần tử duy nhất của một tập đứng cuối hoán vị. Mỗi hoán vị lưu $R$ phần tử. (c) Ma trận có $n$ hàng, $C$ cột. $\square$
:::

::: remark Nhận xét 05.21 (Trong thực hành)
Lớp `MinHash` của datasketch đặt mặc định `num_perm=128`; tài liệu của thư viện ghi sai số chuẩn của ước lượng không vượt $1/(2\sqrt{\texttt{num\_perm}})$, khoảng $0{,}044$ với giá trị mặc định, đúng cận của Hệ quả 05.19. Từ phiên bản 2.0.0, thư viện không lưu hoán vị: mã băm 32 bit của phần tử được trộn thành $h'$, rồi tọa độ $i$ dùng song ánh $(\alpha_i h'+\beta_i)\bmod2^{32}$ với $\alpha_i$ lẻ. Theo tài liệu, cận trên là cận lý tưởng: họ hàm này không cảm sinh hoán vị đều, và độ chệch không giảm khi tăng `num_perm` (datasketch, "MinHash").
:::

::: exercise Bài tập 05.3 (Thêm một hoán vị)
Dùng bốn tập của Ví dụ 05.8 và hai hoán vị của Ví dụ 05.11.

- (a) Tính MinHash của bốn tập theo $\pi_3=(\mathrm c,\mathrm e,\mathrm b,\mathrm a,\mathrm d)$.
- (b) Ghép thành chữ ký $n=3$ và tính $\widehat s$ cho ba cặp $S_1,S_4$; $S_2,S_4$; $S_1,S_3$. So với Jaccard.
- (c) Với $n=3$ hoán vị chọn đều và độc lập, tính $\mathbb E[\widehat s(S_1,S_3)]$ và $\operatorname{Var}(\widehat s(S_1,S_3))$.
:::

::: hint
Câu (a): duyệt $\pi_3$ từ trái sang phải và dừng ở phần tử đầu tiên thuộc tập.
:::

::: solution
**Câu (a).** $S_1=\{\mathrm a,\mathrm d\}$: $\mathrm c,\mathrm e,\mathrm b$ không thuộc, cho $\mathrm a$. $S_2=\{\mathrm c\}$: cho $\mathrm c$. $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$: $\mathrm c$ không thuộc, cho $\mathrm e$. $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$: cho $\mathrm c$.

**Câu (b).** $\sigma(S_1)=(\mathrm a,\mathrm d,\mathrm a)$, $\sigma(S_2)=(\mathrm c,\mathrm c,\mathrm c)$, $\sigma(S_3)=(\mathrm e,\mathrm d,\mathrm e)$, $\sigma(S_4)=(\mathrm a,\mathrm d,\mathrm c)$. $S_1,S_4$: trùng tọa độ 1, 2, $\widehat s=2/3=\mathrm{SIM}$. $S_2,S_4$: trùng tọa độ 3, $\widehat s=1/3=\mathrm{SIM}$. $S_1,S_3$: trùng tọa độ 2, $\widehat s=1/3$, so với $\mathrm{SIM}=1/4$.

**Câu (c).** Theo Mệnh đề 05.17, $\mathbb E[\widehat s]=1/4$. Theo Mệnh đề 05.18, $\operatorname{Var}(\widehat s)=\tfrac14\cdot\tfrac34/3=\tfrac1{16}$.

**Kiểm tra lại.** Câu (b): với $n=3$, $\widehat s$ chỉ nhận $0$, $1/3$, $2/3$, $1$, nên $1/4$ không đạt được với ba hoán vị bất kỳ.
:::

::: exercise Bài tập 05.4 (Chọn độ dài chữ ký)
- (a) Với $s=2/3$, tìm $n$ nhỏ nhất để độ lệch chuẩn của $\widehat s$ không vượt $0{,}02$.
- (b) Tìm $n$ nhỏ nhất để cận của Hệ quả 05.19 không vượt $0{,}02$ với mọi $s$.
:::

::: hint
Bình phương hai vế của bất đẳng thức về độ lệch chuẩn.
:::

::: solution
**Câu (a).** Cần $\tfrac{2/9}{n}\le0{,}0004$, tức $n\ge\tfrac{2/9}{0{,}0004}=555{,}5\ldots$, nên $n=556$.

**Câu (b).** Cần $1/(2\sqrt n)\le0{,}02$, tức $\sqrt n\ge25$, $n\ge625$.

**Kiểm tra lại.** Câu (a): $\sqrt{(2/9)/556}\approx0{,}01999\le0{,}02$ và $\sqrt{(2/9)/555}\approx0{,}02001>0{,}02$. Câu (b): $625>556$, vì cận của Hệ quả 05.19 dùng $s(1-s)\le1/4$ lớn hơn $2/9$.
:::

**Câu hỏi tự kiểm tra.**

1. Hai chữ ký $\sigma(S)=(\mathrm a,\mathrm b,\mathrm c)$ và $\sigma(T)=(\mathrm b,\mathrm c,\mathrm a)$ cho $\widehat s$ bằng bao nhiêu? Nếu so tập giá trị của hai chữ ký bằng Jaccard thì được bao nhiêu, và vì sao cách so đó không ước lượng $\mathrm{SIM}(S,T)$?
2. Trong chứng minh Định lý 05.16, bước nào dùng giả thiết $\pi$ chọn đều?
3. Một kho dùng $n=256$ và một cặp có $s=0{,}5$. Tính độ lệch chuẩn của $\widehat s$ và so với cận của Hệ quả 05.19.

::: solution Lời giải câu hỏi tự kiểm tra
1. $\widehat s=0$, vì không tọa độ nào trùng; hai tập giá trị bằng nhau nên Jaccard của chúng bằng $1$. Định lý 05.16 nói về biến cố $h_{\pi_i}(S)=h_{\pi_i}(T)$ của cùng một $\pi_i$; giá trị $\mathrm a$ ở tọa độ 1 của $\sigma(S)$ và ở tọa độ 3 của $\sigma(T)$ đến từ hai hoán vị khác nhau.
2. Bước *xác suất*, khi áp dụng Bổ đề 05.15 cho $W=S\cup T$. Hai bước trước đúng với mọi hoán vị.
3. $\sqrt{0{,}25/256}=0{,}5/16=1/32=0{,}03125$, bằng cận $1/(2\sqrt{256})$, vì $s(1-s)$ đạt cực đại $1/4$ tại $s=1/2$.
:::

Với kho tài liệu, $U$ là $R=2^{32}$ mã. Lưu một hoán vị tường minh cần $2^{32}\cdot4=17\,179\,869\,184\approx1{,}7\cdot10^{10}$ byte, và $n=256$ hoán vị cần $2^{42}\approx4{,}4\cdot10^{12}$ byte. CHỮ-KÝ-HOÁN-VỊ còn đọc các phần tử theo thứ tự của từng hoán vị, không theo thứ tự các hàng được lưu, nên không chạy được trong một lượt quét như Định nghĩa 05.2 đòi hỏi.

<!-- note-topic-id: lec-05-topic-18 -->
## 5. Hàm băm thay hoán vị và chia nhóm hàng

Bốn tập của Ví dụ 05.8 được lưu theo hàng: hàng $r$ chỉ cho danh sách $K(r)$ các cột có ô 1. Cần ma trận chữ ký của bốn tập khi đọc mỗi hàng một lần theo thứ tự $r=0,1,\ldots,4$, không lưu hoán vị nào; với kho tài liệu, cùng yêu cầu đó áp dụng cho $R=2^{32}$ hàng.

<!-- note-topic-id: lec-05-topic-19 -->
### 5.1 Ý tưởng, mã giả, chạy tay và cài đặt

Thay hoán vị $\pi_i$ bằng một hàm băm hàng $f_i:\{0,\ldots,R-1\}\to\{0,\ldots,R-1\}$. Nếu $f_i$ là song ánh, sắp các hàng theo $f_i(r)$ tăng dần cho một hoán vị, và MinHash của một cột là hàng có $f_i$ nhỏ nhất. Giá trị nhỏ nhất đó tính được khi đọc các hàng theo thứ tự bất kỳ: giữ một giá trị nhỏ nhất tạm thời cho mỗi cặp (tọa độ, cột).

::: example Ví dụ 05.14 (Hai hàm băm cho lại hai hoán vị)
**Dữ kiện.** Năm hàng $\mathrm a,\ldots,\mathrm e$ có mã $r=0,\ldots,4$; $f_1(r)=(r+1)\bmod5$, $f_2(r)=(3r+1)\bmod5$.

**Giá trị băm.**

| Hàng | $\mathrm a$ | $\mathrm b$ | $\mathrm c$ | $\mathrm d$ | $\mathrm e$ |
|---|:-:|:-:|:-:|:-:|:-:|
| $r$ | 0 | 1 | 2 | 3 | 4 |
| $f_1(r)$ | 1 | 2 | 3 | 4 | 0 |
| $f_2(r)$ | 1 | 4 | 2 | 0 | 3 |

**Thứ tự cảm sinh.** Sắp theo $f_1$ tăng: $\mathrm e,\mathrm a,\mathrm b,\mathrm c,\mathrm d$, đúng $\pi_1$ của Ví dụ 05.11. Sắp theo $f_2$ tăng: $\mathrm d,\mathrm a,\mathrm c,\mathrm e,\mathrm b$, đúng $\pi_2$.

**Một cột.** $S_1=\{\mathrm a,\mathrm d\}$: $\min(f_1(0),f_1(3))=\min(1,4)=1=f_1(\mathrm a)$, và $h_{\pi_1}(S_1)=\mathrm a$.
:::

![Bảng f1(r) = (r + 1) mod 5 cho a, b, c, d, e các giá trị 1, 2, 3, 4, 0; sắp theo f1 được e, a, b, c, d; giá trị nhỏ nhất trên S1 là f1(a) = 1.](img/lec-05/bam-thay-hoan-vi.svg)

Hình đọc từ bảng $f_1$ xuống thứ tự cảm sinh. Hai ô nền xanh là hai phần tử $\mathrm a$, $\mathrm d$ của $S_1$; $\mathrm a$ đứng trước $\mathrm d$ trong thứ tự vì $f_1(\mathrm a)=1<f_1(\mathrm d)=4$.

::: definition Định nghĩa 05.22 (Ma trận giá trị băm nhỏ nhất)
Cho ma trận đặc trưng $M$ của $S_1,\ldots,S_C$ và $n$ hàm băm hàng $f_1,\ldots,f_n$. Ma trận $\mathrm{SIG}$ cỡ $n\times C$ có
$$
\mathrm{SIG}(i,c)=\min\{f_i(r):M(r,c)=1\},
$$
và $\mathrm{SIG}(i,c)=+\infty$ khi cột $c$ không có ô 1 nào.
:::

Khi $f_i$ là song ánh với thứ tự cảm sinh $\pi_i$, $\mathrm{SIG}(i,c)$ là giá trị $f_i$ của hàng $h_{\pi_i}(S_c)$, và $f_i$ đơn ánh nên $\mathrm{SIG}(i,c)=\mathrm{SIG}(i,c')$ khi và chỉ khi $h_{\pi_i}(S_c)=h_{\pi_i}(S_{c'})$. Ước lượng $\widehat s$ trên các cột của $\mathrm{SIG}$ vì vậy bằng ước lượng trên chữ ký MinHash theo $\pi_1,\ldots,\pi_n$.

![Với mỗi hàng r, n giá trị băm được tính một lần; danh sách cột của hàng r chỉ ra các cột cần cập nhật.](img/lec-05/quet-ma-tran-thua.svg)

Véc-tơ $v$ của hình được tính một lần cho hàng $r$ và dùng cho mọi cột trong $K(r)$; mỗi ô 1 được đọc một lần, đúng lúc hàng của nó được quét.

::: algorithm Thuật toán 05.23 (Tính chữ ký bằng quét hàng: TÍNH-CHỮ-KÝ)
**Đầu vào.** Biểu diễn theo hàng: các cặp $(r,K(r))$ cho mọi hàng có ô 1, theo thứ tự bất kỳ; $n$ hàm băm hàng $f_1,\ldots,f_n$; số cột $C$.

**Đầu ra.** Ma trận $\mathrm{SIG}$ của Định nghĩa 05.22.

**Giả thiết.** Tính một giá trị $f_i(r)$ tốn $O(1)$; $\mathrm{SIG}$ nằm trong bộ nhớ trong.

**Các bước.**

- CẬP-NHẬT-HÀNG($\mathrm{SIG}$, $v$, $K$): với mỗi $c\in K$ và $i=1,\ldots,n$: *giữ giá trị nhỏ hơn:* nếu $v_i<\mathrm{SIG}(i,c)$ thì $\mathrm{SIG}(i,c)\leftarrow v_i$.
- TÍNH-CHỮ-KÝ(các cặp $(r,K(r))$; $f_1,\ldots,f_n$; $C$):
  1. *khởi tạo $+\infty$:* $\mathrm{SIG}(i,c)\leftarrow+\infty$ với mọi $i$, $c$.
  2. Với mỗi cặp $(r,K(r))$ đọc được:
     - *băm hàng:* $v\leftarrow(f_1(r),\ldots,f_n(r))$;
     - CẬP-NHẬT-HÀNG($\mathrm{SIG}$, $v$, $K(r)$).
  3. *trả chữ ký:* trả $\mathrm{SIG}$.

**Dừng.** Vòng lặp chạy một lượt cho mỗi hàng có ô 1.

**Trường hợp biên.** Cột không có ô 1 giữ $+\infty$ ở mọi tọa độ.

**Chi phí.** Mô hình: một phép băm, một phép so và gán là một thao tác; $R'\le R$ là số hàng có ô 1.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *khởi tạo $+\infty$* | $nC$ | $1$ | $nC$ |
| *băm hàng* | $R'$ | $n$ phép băm | $nR'$ |
| *giữ giá trị nhỏ hơn* | $L$ ô 1 | $n$ phép so | $nL$ |
:::

::: example Ví dụ 05.15 (Chạy tay TÍNH-CHỮ-KÝ trên bốn tập)
**Dữ kiện.** Biểu diễn theo hàng của Ví dụ 05.8; $f_1$, $f_2$ của Ví dụ 05.14; đọc các hàng theo $r=0,\ldots,4$.

**Khởi tạo $+\infty$.** Hai hàng của $\mathrm{SIG}$ đều là $(\infty,\infty,\infty,\infty)$.

**Băm hàng, giữ giá trị nhỏ hơn.** Cột cuối ghi hàng 1 và hàng 2 của $\mathrm{SIG}$ sau lượt đó, theo thứ tự cột $S_1,S_2,S_3,S_4$.

| $r$ | $v=(f_1,f_2)$ | $K(r)$ | $\mathrm{SIG}$ sau lượt |
|---|---|---|---|
| 0 ($\mathrm a$) | $(1,1)$ | $\{1,4\}$ | $(1,\infty,\infty,1)$; $(1,\infty,\infty,1)$ |
| 1 ($\mathrm b$) | $(2,4)$ | $\{3\}$ | $(1,\infty,2,1)$; $(1,\infty,4,1)$ |
| 2 ($\mathrm c$) | $(3,2)$ | $\{2,4\}$ | $(1,3,2,1)$; $(1,2,4,1)$ |
| 3 ($\mathrm d$) | $(4,0)$ | $\{1,3,4\}$ | $(1,3,2,1)$; $(0,2,0,0)$ |
| 4 ($\mathrm e$) | $(0,3)$ | $\{3\}$ | $(1,3,0,1)$; $(0,2,0,0)$ |

**Trả chữ ký.**
$$
\mathrm{SIG}=\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix}.
$$
Đổi giá trị về phần tử: hàng 1 cho $\mathrm a,\mathrm c,\mathrm e,\mathrm a$, hàng 2 cho $\mathrm d,\mathrm c,\mathrm d,\mathrm d$, đúng chữ ký của Ví dụ 05.11. Có $2\cdot9=18$ phép so để cập nhật giá trị nhỏ nhất.
:::

Hàm `cap_nhat_hang` cài CẬP-NHẬT-HÀNG và `tinh_chu_ky` cài TÍNH-CHỮ-KÝ:

- `SIG[i][c]` đánh chỉ số từ 0 cho cả tọa độ và cột; cột $c$ của văn bản là cột `c - 1` của mã;
- `hang` là danh sách các cặp `(r, K)`, đúng biểu diễn theo hàng; các hàm băm là các hàm Python nhận `r`.

```python fold
import math


def cap_nhat_hang(SIG, v, K):
    """CẬP-NHẬT-HÀNG: SIG[i][c] = min(SIG[i][c], v[i]) với mọi c trong K."""
    for c in K:
        for i in range(len(v)):
            if v[i] < SIG[i][c]:               # giữ giá trị nhỏ hơn
                SIG[i][c] = v[i]


def tinh_chu_ky(hang, cac_f, C):
    """TÍNH-CHỮ-KÝ: ma trận n x C, SIG[i][c] = min f_i(r) trên các hàng r của cột c.

    hang: danh sách (r, K), K là các cột có ô 1 ở hàng r (biểu diễn theo hàng).
    cac_f: n hàm băm hàng; cột không có ô 1 nào giữ math.inf.
    """
    n = len(cac_f)
    SIG = [[math.inf] * C for _ in range(n)]   # khởi tạo +vô cực
    for r, K in hang:
        v = [f(r) for f in cac_f]              # băm hàng: một lần mỗi hàng
        cap_nhat_hang(SIG, v, K)               # giữ giá trị nhỏ hơn
    return SIG                                 # trả chữ ký
```

Với `hang = [(0, [0, 3]), (1, [2]), (2, [1, 3]), (3, [0, 2, 3]), (4, [2])]` và hai hàm `lambda r: (r + 1) % 5`, `lambda r: (3 * r + 1) % 5`, lời gọi `tinh_chu_ky(hang, cac_f, 4)` trả `[[1, 3, 0, 1], [0, 2, 0, 0]]`.

<!-- note-topic-id: lec-05-topic-20 -->
### 5.2 Tính đúng và chi phí

::: proposition Mệnh đề 05.24 (Tính đúng của TÍNH-CHỮ-KÝ)
**Giả thiết.** Đầu vào và giả thiết của Thuật toán 05.23.

**Kết luận.** Thuật toán trả đúng ma trận $\mathrm{SIG}$ của Định nghĩa 05.22.
:::

::: proof
Gọi $P$ là tập các hàng đã đọc. Bất biến: sau mỗi lượt, với mọi $i$, $c$,
$$
\mathrm{SIG}(i,c)=\min\{f_i(r):r\in P,\ c\in K(r)\},
$$
với quy ước $\min\varnothing=+\infty$.

**Khởi tạo.** Trước lượt đầu, $P=\varnothing$ và *khởi tạo $+\infty$* đặt mọi ô bằng $+\infty=\min\varnothing$.

**Duy trì.** Lượt đọc hàng $r$ thêm $r$ vào $P$. Với $c\in K(r)$, *giữ giá trị nhỏ hơn* đặt $\mathrm{SIG}(i,c)$ thành $\min(\mathrm{SIG}(i,c),f_i(r))$, tức giá trị nhỏ nhất trên $P\cup\{r\}$. Với $c\notin K(r)$, ô không đổi, và tập bên phải cũng không đổi vì $r$ không có ô 1 ở cột $c$.

**Kết thúc.** Sau lượt cuối, $P$ gồm mọi hàng có ô 1, nên vế phải là $\min\{f_i(r):M(r,c)=1\}$, đúng Định nghĩa 05.22; cột không có ô 1 giữ $+\infty$. $\square$
:::

::: corollary Hệ quả 05.25 (Thứ tự đọc hàng)
**Giả thiết.** Như Mệnh đề 05.24.

**Kết luận.** Kết quả không phụ thuộc thứ tự đọc các hàng. Nếu chia các hàng thành nhiều khối, chạy TÍNH-CHỮ-KÝ riêng trên mỗi khối rồi lấy giá trị nhỏ nhất theo từng ô của các ma trận thu được, ta được cùng $\mathrm{SIG}$.
:::

::: proof
Vế phải của Định nghĩa 05.22 chỉ phụ thuộc tập các hàng có ô 1, không phụ thuộc thứ tự, và Mệnh đề 05.24 đúng với mọi thứ tự đọc. Với các khối $P_1,\ldots,P_q$ rời nhau có hợp là mọi hàng, mỗi lần chạy cho $\min$ trên một $P_j$. Theo Bổ đề 02.7(c) với $E=\mathbb R\cup\{+\infty\}$ và $\oplus=\min$, giá trị nhỏ nhất trên hợp bằng giá trị nhỏ nhất của các giá trị nhỏ nhất trên từng khối. $\square$
:::

Hệ quả 05.25 cho phép chia kho cho nhiều máy rồi gộp như Combine trong Bài 02 (Mệnh đề 02.21). Giá trị khởi tạo phải là $+\infty$: nếu khởi tạo bằng $0$, mọi ô giữ $0$ vì không giá trị băm nào nhỏ hơn $0$, và mọi cặp có $\widehat s=1$.

::: proposition Mệnh đề 05.26 (Chi phí của TÍNH-CHỮ-KÝ)
**Giả thiết.** $C$ cột, $R$ hàng, $L$ ô 1, $n$ hàm băm, mọi hàng có ít nhất một ô 1.

**Kết luận.**

- (a) Với biểu diễn theo hàng, thuật toán tốn $nC+nR+nL$ thao tác và một lượt đọc dữ liệu.
- (b) Nếu dữ liệu là ma trận $M$ đầy đủ và phải đọc từng ô để biết $K(r)$, chi phí là $nC+nR+RC+nL$.
- (c) Bộ nhớ ngoài dữ liệu là $nC$ giá trị của $\mathrm{SIG}$ và $n$ giá trị của $v$.
:::

::: proof
Cộng cột đóng góp của bảng chi phí trong Thuật toán 05.23 với $R'=R$ được (a). Với ma trận đầy đủ, mỗi hàng đọc thêm $C$ ô để lập $K(r)$, thêm $RC$ thao tác; đó là (b). (c) đến từ hai biến của thuật toán. $\square$
:::

::: example Ví dụ 05.16 (Đếm thao tác trên bốn tập)
**Dữ kiện.** $n=2$, $C=4$, $R=5$, $L=9$.

**Ma trận đầy đủ.** $nC+nR+RC+nL=8+10+20+18=56$.

**Biểu diễn theo hàng.** $nC+nR+nL=8+10+18=36$.
:::

Với $R=2^{32}$ hàng, số hạng $RC$ làm việc đọc ma trận đầy đủ không khả thi; biểu diễn theo hàng chỉ đọc $L$ ô 1.

<!-- note-topic-id: lec-05-topic-21 -->
### 5.3 Điều kiện của hàm băm hàng

Ví dụ 05.14 dùng $f(r)=(\alpha r+\beta)\bmod R$ và được hai song ánh. Không phải hệ số nào cũng cho song ánh: với $R=4$, $\alpha=2$, $\beta=0$, các giá trị là $0,2,0,2$, nên hàng 0 và hàng 2 không phân biệt được.

::: proposition Mệnh đề 05.27 (Khi nào hàm affine là song ánh)
**Giả thiết.** $R\ge2$, $\alpha$, $\beta$ là số nguyên, $f(r)=(\alpha r+\beta)\bmod R$ trên $\{0,\ldots,R-1\}$.

**Kết luận.** $f$ là song ánh khi và chỉ khi $\gcd(\alpha,R)=1$.
:::

::: proof
**Khi $\gcd(\alpha,R)=1$.** Nếu $f(r)=f(r')$ thì $R$ chia hết $\alpha(r-r')$; vì $\alpha$ và $R$ nguyên tố cùng nhau, $R$ chia hết $r-r'$, mà $\lvert r-r'\rvert<R$, nên $r=r'$. Vậy $f$ đơn ánh trên một tập hữu hạn vào chính nó, do đó là song ánh.

**Khi $d=\gcd(\alpha,R)>1$.** Đặt $r'=R/d\in\{1,\ldots,R-1\}$. Khi đó $\alpha r'=(\alpha/d)R$ chia hết cho $R$, nên $f(r')=f(0)$ với $r'\ne0$, và $f$ không đơn ánh. $\square$
:::

Không cần $R$ nguyên tố: chọn $\alpha$ nguyên tố cùng nhau với $R$ là đủ; khi $R$ nguyên tố, mọi $\alpha\in\{1,\ldots,R-1\}$ đều thỏa. Với $R=2^{32}$, điều kiện $\gcd(\alpha,2^{32})=1$ nghĩa là $\alpha$ lẻ, đúng lựa chọn của datasketch ở Nhận xét 05.21.

::: remark Nhận xét 05.28 (Hàm affine không cho mọi hoán vị)
Họ $(\alpha r+\beta)\bmod5$ với $\alpha\in\{1,2,3,4\}$, $\beta\in\{0,\ldots,4\}$ gồm 20 song ánh, nhưng có $5!=120$ hoán vị, nên chọn đều một hàm trong họ không phải chọn đều một hoán vị. Đếm trên 20 hàm: cặp $S_1,S_4$ có MinHash trùng ở 13 hàm, tỷ lệ $13/20$ so với $\mathrm{SIM}=2/3$; cặp $S_2,S_4$ trùng ở 7 hàm, tỷ lệ $7/20$ so với $1/3$; bốn cặp còn lại cho đúng Jaccard.
:::

Spark dùng $((1+r)\alpha+\beta)\bmod p$ với số nguyên tố $p=2\,038\,074\,743$. Trước phiên bản 2.0.0, datasketch lấy $(\alpha v+\beta)\bmod(2^{61}-1)$ rồi giữ 32 bit thấp; bước giữ 32 bit có thể cho hai hàng cùng giá trị, và khi đó phép so $\mathrm{SIG}(i,c)=\mathrm{SIG}(i,c')$ có thể cho trùng ở hai hàng khác nhau.

<!-- note-topic-id: lec-05-topic-22 -->
### 5.4 Một hàm băm cho cả chữ ký

Với kho một triệu tài liệu và $n=256$, TÍNH-CHỮ-KÝ tốn tới $nR=2^8\cdot2^{32}=2^{40}\approx1{,}10\cdot10^{12}$ phép băm và tới $nL\le256\cdot10^6\cdot49\,992\approx1{,}28\cdot10^{13}$ phép so, vì mỗi hàng được băm $n$ lần và mỗi ô 1 cập nhật $n$ tọa độ. Ý tưởng: chỉ dùng một hàm băm $f$, chia các hàng thành $n$ nhóm, mỗi nhóm $m=R/n$ mã liên tiếp; tọa độ $i$ của chữ ký là giá trị nhỏ nhất của $f$ trên các hàng của cột thuộc nhóm $i$. Mỗi hàng được băm một lần, mỗi ô 1 cập nhật một tọa độ.

::: algorithm Thuật toán 05.29 (Chữ ký theo nhóm hàng: TÍNH-CHỮ-KÝ-THEO-NHÓM)
**Đầu vào.** Biểu diễn theo hàng như Thuật toán 05.23; một hàm băm hàng $f$; số nhóm $n$ chia hết $R$ và độ rộng nhóm $m=R/n$; số cột $C$.

**Đầu ra.** Ma trận $n\times C$ với $\mathrm{SIG}(i,c)=\min\{f(r):M(r,c)=1,\ \lfloor r/m\rfloor=i-1\}$, bằng $+\infty$ khi tập bên phải rỗng; với một cặp cột, ước lượng trên các tọa độ có ít nhất một giá trị hữu hạn.

**Giả thiết.** Như Thuật toán 05.23.

**Các bước.**

- TÍNH-CHỮ-KÝ-THEO-NHÓM(các cặp $(r,K(r))$; $f$; $m$; $n$; $C$):
  1. *khởi tạo $+\infty$:* $\mathrm{SIG}(i,c)\leftarrow+\infty$ với mọi $i$, $c$.
  2. Với mỗi cặp $(r,K(r))$ đọc được:
     - *chọn nhóm:* $i\leftarrow\lfloor r/m\rfloor+1$;
     - *băm hàng:* $v\leftarrow f(r)$;
     - *giữ giá trị nhỏ hơn:* với mỗi $c\in K(r)$, nếu $v<\mathrm{SIG}(i,c)$ thì $\mathrm{SIG}(i,c)\leftarrow v$.
  3. *trả chữ ký:* trả $\mathrm{SIG}$.
- ƯỚC-LƯỢNG-BỎ-VÔ-CỰC($a$, $b$):
  1. *bỏ tọa độ rỗng:* $J\leftarrow\{i:a_i<+\infty\text{ hoặc }b_i<+\infty\}$.
  2. Nếu $J=\varnothing$ thì trả "không xác định".
  3. *đếm trùng:* trả $\lvert\{i\in J:a_i=b_i\}\rvert/\lvert J\rvert$.

**Dừng.** Một lượt cho mỗi hàng có ô 1.

**Chi phí.** Mô hình như Thuật toán 05.23.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *khởi tạo $+\infty$* | $nC$ | $1$ | $nC$ |
| *chọn nhóm*, *băm hàng* | $R'$ | $1$ phép băm | $R'$ |
| *giữ giá trị nhỏ hơn* | $L$ ô 1 | $1$ phép so | $L$ |
:::

Tọa độ $i$ mà cả hai cột đều $+\infty$ ứng với nhóm không chứa phần tử nào của hai tập; đếm nó là trùng sẽ tăng ước lượng mà không dựa trên phần tử chung nào, nên ƯỚC-LƯỢNG-BỎ-VÔ-CỰC bỏ nó.

::: example Ví dụ 05.17 (Chạy tay trên tám hàng, hai nhóm)
**Dữ kiện.** $R=8$, $S_1=\{4,5,6\}$, $S_2=\{3,4,5\}$, $S_3=\{2,3,4\}$ (theo mã hàng); $n=2$, $m=4$; $f(r)=(3r+1)\bmod8$, song ánh theo Mệnh đề 05.27.

**Băm hàng.** $f$ cho hàng $0,\ldots,7$ các giá trị $1,4,7,2,5,0,3,6$. Nhóm 1 gồm hàng $0$–$3$, nhóm 2 gồm hàng $4$–$7$.

**Cập nhật giá trị nhỏ nhất.** Nhóm 1: $S_1$ không có hàng nào, giữ $\infty$; $S_2$ chỉ có hàng 3, $f(3)=2$; $S_3$ có hàng 2, 3, $\min(7,2)=2$. Nhóm 2: $S_1$ có hàng 4, 5, 6, $\min(5,0,3)=0$; $S_2$ có hàng 4, 5, $\min(5,0)=0$; $S_3$ chỉ có hàng 4, $f(4)=5$.

**Chữ ký.** $S_1:(\infty,0)$, $S_2:(2,0)$, $S_3:(2,5)$.

**Bỏ tọa độ rỗng, đếm trùng.** Không cặp nào có tọa độ mà cả hai là $\infty$, nên $J=\{1,2\}$. $S_1,S_2$: trùng tọa độ 2, ước lượng $1/2$ với hàm $f$ này, so với $\mathrm{SIM}=2/4=1/2$. $S_1,S_3$: không trùng, $0$, so với $1/5$. $S_2,S_3$: trùng tọa độ 1, $1/2$, so với $2/4=1/2$.
:::

![Tám hàng chia hai nhóm, f(r) = (3r + 1) mod 8; chữ ký theo nhóm S1 (∞, 0), S2 (2, 0), S3 (2, 5).](img/lec-05/note-nhom-hang.svg)

Mỗi khối hàng của hình là một nhóm và cho một tọa độ; $S_1$ không có ô 1 trong nhóm 1 (hàng 0–3) nên tọa độ 1 của nó là $\infty$.

Hàm `tinh_chu_ky_theo_nhom` cài TÍNH-CHỮ-KÝ-THEO-NHÓM và `uoc_luong_bo_vo_cuc` cài ƯỚC-LƯỢNG-BỎ-VÔ-CỰC; nhóm được đánh chỉ số từ 0, `i = r // m`.

```python fold
import math


def tinh_chu_ky_theo_nhom(hang, f, m, n, C):
    """TÍNH-CHỮ-KÝ-THEO-NHÓM: một hàm băm f; tọa độ i lấy giá trị nhỏ nhất trên nhóm hàng thứ i.

    Nhóm i gồm các hàng r có r // m == i, với 0 <= i < n.
    """
    SIG = [[math.inf] * C for _ in range(n)]   # khởi tạo +vô cực
    for r, K in hang:
        i = r // m                             # chọn nhóm
        v = f(r)                               # băm hàng: một phép băm
        for c in K:
            if v < SIG[i][c]:                  # giữ giá trị nhỏ hơn
                SIG[i][c] = v
    return SIG                                 # trả chữ ký


def uoc_luong_bo_vo_cuc(a, b):
    """ƯỚC-LƯỢNG-BỎ-VÔ-CỰC: tỷ lệ trùng trên các tọa độ có ít nhất một giá trị hữu hạn."""
    xet = [(x, y) for x, y in zip(a, b)
           if x != math.inf or y != math.inf]  # bỏ tọa độ rỗng
    if not xet:
        return None                            # không tọa độ nào có thông tin
    return sum(1 for x, y in xet if x == y) / len(xet)   # đếm trùng
```

Với tám hàng của Ví dụ 05.17, `tinh_chu_ky_theo_nhom(hang, f, 4, 2, 3)` trả `[[inf, 2, 2], [0, 0, 5]]`, mỗi cột là chữ ký của một tập.

Ước lượng $0$ của cặp $S_1,S_3$ lệch xa $1/5$.

::: proposition Mệnh đề 05.30 (Tính đúng và chi phí của chữ ký theo nhóm)
**Giả thiết.** Đầu vào của Thuật toán 05.29. Với tập $S$ và nhóm $i$, đặt $S^{(i)}=\{r\in S:\lfloor r/m\rfloor=i-1\}$. Ở (b), $f$ đơn ánh trên các hàng của nhóm $i$ và thứ tự mà $f$ cảm sinh trên các hàng đó có phân phối đều.

**Kết luận.**

- (a) Thuật toán trả đúng ma trận của phần Đầu ra.
- (b) Nếu $S^{(i)}\cup T^{(i)}\ne\varnothing$ thì $\Pr[\mathrm{SIG}(i,S)=\mathrm{SIG}(i,T)]=\mathrm{SIM}(S^{(i)},T^{(i)})$.
- (c) $\mathrm{SIM}(S,T)$ nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của $\mathrm{SIM}(S^{(i)},T^{(i)})$ trên các nhóm $i$ có $S^{(i)}\cup T^{(i)}\ne\varnothing$.
- (d) Chi phí là $nC+R'+L$ thao tác và một lượt đọc; bộ nhớ là $nC$ giá trị.
:::

::: proof
**Đúng từng nhóm.** Ô $\mathrm{SIG}(i,c)$ chỉ được cập nhật bởi các hàng của nhóm $i$, mỗi lần bằng *giữ giá trị nhỏ hơn*. Áp dụng bất biến của Mệnh đề 05.24 cho riêng các hàng của nhóm $i$ và hàm $f$ được (a).

**Xác suất một tọa độ.** Trong nhóm $i$, $f$ là một hàm băm hàng với thứ tự cảm sinh có phân phối đều, và $\mathrm{SIG}(i,\cdot)$ là MinHash của $S^{(i)}$, $T^{(i)}$ theo thứ tự đó. Định lý 05.16 cho (b).

**Jaccard tổng.** Đặt $x_i=\lvert S^{(i)}\cap T^{(i)}\rvert$, $u_i=\lvert S^{(i)}\cup T^{(i)}\rvert$. Các nhóm rời nhau và phủ mọi hàng, nên
$$
\mathrm{SIM}(S,T)=\frac{\sum_ix_i}{\sum_iu_i},
$$
tổng trên các nhóm có $u_i>0$. Gọi $q_{\min}$, $q_{\max}$ là giá trị nhỏ nhất và lớn nhất của $x_i/u_i$. Từ $q_{\min}u_i\le x_i\le q_{\max}u_i$, cộng theo $i$ rồi chia cho $\sum_iu_i>0$ được (c).

**Chi phí.** Cộng bảng chi phí của Thuật toán 05.29 được (d). $\square$
:::

Trong Ví dụ 05.17, khi thứ tự trong mỗi nhóm được chọn đều, (b) cho kỳ vọng của ước lượng bằng trung bình các Jaccard theo nhóm:

| Cặp | Nhóm 1 | Nhóm 2 | Kỳ vọng | $\mathrm{SIM}$ |
|---|---|---|---|---|
| $S_1,S_2$ | $0$ | $2/3$ | $1/3$ | $1/2$ |
| $S_1,S_3$ | $0$ | $1/3$ | $1/6$ | $1/5$ |
| $S_2,S_3$ | $1/2$ | $1/2$ | $1/2$ | $1/2$ |

Ước lượng $1/2$ của cặp $S_1,S_2$ trong Ví dụ 05.17 trùng $\mathrm{SIM}$ chỉ do hàm $f$ đã chọn. Kỳ vọng lấy trung bình các Jaccard theo nhóm với trọng số bằng nhau, còn $\mathrm{SIM}$ lấy trọng số $u_i$. Sai lệch đến từ cách chia cố định: nhóm của một hàng chỉ phụ thuộc mã $r$.

::: proposition Mệnh đề 05.31 (Ước lượng không chệch khi chia nhóm theo giá trị băm)
**Giả thiết.** $n$ chia hết $R$, $m=R/n$; $f$ được chọn đều trong $R!$ song ánh của $\{0,\ldots,R-1\}$; TÍNH-CHỮ-KÝ-THEO-NHÓM được chạy với bước *chọn nhóm* $i\leftarrow\lfloor f(r)/m\rfloor+1$; $S\cup T\ne\varnothing$, $s=\mathrm{SIM}(S,T)$; $\widehat s$ là kết quả của ƯỚC-LƯỢNG-BỎ-VÔ-CỰC trên hai cột của $S$, $T$.

**Kết luận.** $\widehat s$ luôn xác định và $\mathbb E[\widehat s]=s$.
:::

::: proof
Đặt $Q=f(S\cup T)$, tập các giá trị băm của hợp. Nhóm $i$ có tọa độ trong $J$ khi và chỉ khi khoảng giá trị của nhóm $i$ chứa ít nhất một phần tử của $Q$; vì $Q\ne\varnothing$, $J\ne\varnothing$ và $\widehat s$ xác định.

**Cố định $Q$.** Với $Q$ cố định, tập $J$ cố định. Vì $f$ là song ánh đều, cách gán các phần tử của $S\cup T$ vào các giá trị trong $Q$ có phân phối đều trên mọi cách gán.

**Một nhóm.** Với $i\in J$, gọi $p_i$ là giá trị nhỏ nhất của $Q$ trong nhóm $i$. Phần tử có giá trị $p_i$ có phân phối đều trên $S\cup T$. Như trong chứng minh Định lý 05.16, tọa độ $i$ trùng đúng khi phần tử đó thuộc $S\cap T$, nên xác suất trùng bằng $s$.

**Kỳ vọng.** Cộng theo $i\in J$, số tọa độ trùng có kỳ vọng $\lvert J\rvert s$ khi $Q$ cố định, nên kỳ vọng của $\widehat s$ khi $Q$ cố định là $s$. Lấy kỳ vọng theo $Q$ được $\mathbb E[\widehat s]=s$. $\square$
:::

Kết quả này là Bổ đề 6 của Li, Owen và Zhang (2012, §3.4); MMDS (§3.3.7, tr.88) nêu cùng ý. Với kho tài liệu, $49\,992$ mã của một tài liệu chia cho 256 nhóm cho khoảng 195 mã mỗi nhóm. Chi phí còn tới $R=2^{32}\approx4{,}3\cdot10^9$ phép băm và không quá $L\le4{,}9992\cdot10^{10}$ phép so.

::: remark Nhận xét 05.32 (Trong thực hành)
Bộ lọc `min_hash` của Elasticsearch tính chữ ký theo nhóm giá trị băm: mặc định một hàm băm (`hash_count` = 1), giá trị băm chia thành `bucket_count` = 512 nhóm, và mỗi nhóm giữ giá trị nhỏ nhất. Mặc định (`with_rotation` bật khi có hơn một nhóm), nhóm rỗng nhận nhận giá trị của nhóm khác rỗng đầu tiên bên phải, vòng lại nhóm đầu khi hết (Elasticsearch, "MinHash token filter").

Lớp `MinHashLSH` của Apache Spark MLlib dùng $n$ hàm băm như TÍNH-CHỮ-KÝ và nhận véc-tơ nhị phân đặc hay thưa (tài liệu khuyên dạng thưa). Mỗi véc-tơ phải có ít nhất một ô khác 0, tức mỗi tập phải khác rỗng, mạnh hơn giả thiết $S\cup T\ne\varnothing$ của Định lý 05.16 (Apache Spark, "MinHash for Jaccard Distance").
:::

::: exercise Bài tập 05.5 (Hàm băm thứ ba)
Dùng biểu diễn theo hàng của Ví dụ 05.8 và $f_3(r)=(4r+2)\bmod5$.

- (a) Tính $f_3(0),\ldots,f_3(4)$, kiểm tra $f_3$ là song ánh bằng Mệnh đề 05.27, và viết thứ tự cảm sinh.
- (b) Chạy CẬP-NHẬT-HÀNG cho từng hàng $r=0,\ldots,4$ và cho hàng $\mathrm{SIG}(3,\cdot)$.
- (c) Trong 9 phép so của câu (b), bao nhiêu phép đổi giá trị của ô?
:::

::: hint
Câu (b): bắt đầu từ $(\infty,\infty,\infty,\infty)$ và ghi lại hàng sau mỗi lượt.
:::

::: solution
**Câu (a).** $f_3(0)=2$, $f_3(1)=6\bmod5=1$, $f_3(2)=10\bmod5=0$, $f_3(3)=14\bmod5=4$, $f_3(4)=18\bmod5=3$. $\gcd(4,5)=1$ nên $f_3$ là song ánh. Sắp theo $f_3$ tăng: $\mathrm c,\mathrm b,\mathrm a,\mathrm e,\mathrm d$.

**Câu (b).** $r=0$, $v=2$, $K=\{1,4\}$: $(2,\infty,\infty,2)$. $r=1$, $v=1$, $K=\{3\}$: $(2,\infty,1,2)$. $r=2$, $v=0$, $K=\{2,4\}$: $(2,0,1,0)$. $r=3$, $v=4$, $K=\{1,3,4\}$: không đổi. $r=4$, $v=3$, $K=\{3\}$: không đổi. $\mathrm{SIG}(3,\cdot)=(2,0,1,0)$.

**Câu (c).** Năm phép đổi giá trị: hai ở $r=0$, một ở $r=1$, hai ở $r=2$; bốn phép còn lại không đổi.

**Kiểm tra lại.** Đổi giá trị về phần tử theo thứ tự của câu (a): $2\to\mathrm a$, $0\to\mathrm c$, $1\to\mathrm b$, $0\to\mathrm c$, khớp MinHash theo thứ tự $(\mathrm c,\mathrm b,\mathrm a,\mathrm e,\mathrm d)$: $S_1\to\mathrm a$, $S_2\to\mathrm c$, $S_3\to\mathrm b$, $S_4\to\mathrm c$.
:::

::: exercise Bài tập 05.6 (Cách chia nhóm và tọa độ rỗng)
Dùng ba tập và hàm $f$ của Ví dụ 05.17.

- (a) Chia hai nhóm theo hàng chẵn và hàng lẻ thay cho hai nửa. Tính Jaccard theo nhóm và trung bình của chúng cho các cặp $S_1,S_2$ và $S_1,S_3$.
- (b) Chia bốn nhóm $m=2$. Tính chữ ký của $S_2$, $S_3$, ước lượng bằng ƯỚC-LƯỢNG-BỎ-VÔ-CỰC, và ước lượng khi đếm cả tọa độ hai bên đều $\infty$ là trùng.
:::

::: hint
Câu (b): nhóm 1 gồm hàng 0, 1 và nhóm 4 gồm hàng 6, 7.
:::

::: solution
**Câu (a).** Hàng chẵn: $S_1^{\mathrm{chẵn}}=\{4,6\}$, $S_2^{\mathrm{chẵn}}=\{4\}$, $S_3^{\mathrm{chẵn}}=\{2,4\}$; hàng lẻ: $\{5\}$, $\{3,5\}$, $\{3\}$. Cặp $S_1,S_2$: $1/2$ và $1/2$, trung bình $1/2=\mathrm{SIM}$. Cặp $S_1,S_3$: chẵn $\{4\}$ trên $\{2,4,6\}$ cho $1/3$, lẻ cho $0$, trung bình $1/6$, so với $\mathrm{SIM}=1/5$.

**Câu (b).** $S_2=\{3,4,5\}$: nhóm 1 rỗng, nhóm 2 có hàng 3 cho $2$, nhóm 3 có hàng 4, 5 cho $\min(5,0)=0$, nhóm 4 rỗng: $(\infty,2,0,\infty)$. $S_3=\{2,3,4\}$: nhóm 2 cho $\min(7,2)=2$, nhóm 3 cho $5$: $(\infty,2,5,\infty)$. Bỏ tọa độ 1 và 4, còn tọa độ 2 (trùng) và 3 (khác): ước lượng $1/2=\mathrm{SIM}(S_2,S_3)$. Đếm cả hai tọa độ $\infty$ là trùng: $3/4$.

**Kiểm tra lại.** Câu (a): $\mathrm{SIM}(S_1,S_3)=1/5$ nằm giữa $0$ và $1/3$, đúng Mệnh đề 05.30(c).
:::

**Câu hỏi tự kiểm tra.**

1. Chạy TÍNH-CHỮ-KÝ trên bốn tập với ba hàm $f_1$, $f_2$, $f_3$ (Bài tập 05.5), đọc hàng theo thứ tự $r=4,3,2,1,0$. Kết quả có đổi không? Đếm thao tác theo Mệnh đề 05.26 cho ma trận đầy đủ và cho biểu diễn theo hàng.
2. Với $R=6$, những $\alpha\in\{1,\ldots,5\}$ nào cho $(\alpha r+\beta)\bmod6$ là song ánh?
3. Ở Ví dụ 05.17, nếu thêm tập $S_4=\{7\}$, chữ ký của $S_4$ là gì, và ước lượng của cặp $S_1,S_4$ bằng ƯỚC-LƯỢNG-BỎ-VÔ-CỰC là bao nhiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. Không đổi, theo Hệ quả 05.25: $\mathrm{SIG}$ gồm ba hàng $(1,3,0,1)$, $(0,2,0,0)$, $(2,0,1,0)$. Ma trận đầy đủ: $nC+nR+RC+nL=12+15+20+27=74$; biểu diễn theo hàng: $12+15+27=54$.
2. $\gcd(\alpha,6)=1$ khi $\alpha=1$ hoặc $\alpha=5$.
3. $S_4$ không có hàng nào trong nhóm 1, và hàng 7 cho $f(7)=6$: $(\infty,6)$. Cặp $S_1,S_4$ có tọa độ 1 hai bên đều $\infty$, bị bỏ; tọa độ 2: $0\ne6$. Ước lượng $0=\mathrm{SIM}(S_1,S_4)$.
:::

Với chữ ký theo nhóm, cả kho một triệu tài liệu lập chữ ký bằng khoảng $R+L\approx5{,}4\cdot10^{10}$ thao tác, nhưng so mọi cặp chữ ký vẫn xét $499\,999\,500\,000$ cặp, tổng $1{,}28\cdot10^{14}$ phép so. Chỉ những cặp có khả năng vượt ngưỡng $t$ mới cần được so.

<!-- note-topic-id: lec-05-topic-23 -->
<!-- note-collapsed -->
## Đọc thêm: Jaccard của đa tập và shingle theo từ dừng

Tập shingle bỏ số lần lặp của mỗi shingle (Mục 2.1). Khi số lần lặp mang thông tin, như số lần một khách hàng mua một mặt hàng, phần tử được giữ cùng số lần của nó.

::: definition Định nghĩa 05.33 (Jaccard của đa tập)
Một **đa tập** (bag) $Q$ cho mỗi phần tử $u$ một số lần $Q(u)\ge0$; kích thước của nó là $\lvert Q\rvert=\sum_uQ(u)$. Với hai đa tập khác rỗng $Q$, $Q'$, **Jaccard của đa tập** là
$$
\mathrm{SIM}_{\mathrm{bag}}(Q,Q')=\frac{\sum_u\min(Q(u),Q'(u))}{\lvert Q\rvert+\lvert Q'\rvert}.
$$
:::

Mẫu số là tổng hai kích thước, nên $\mathrm{SIM}_{\mathrm{bag}}\le1/2$, đạt $1/2$ khi $Q=Q'$.

::: example Ví dụ 05.18 (Hai đa tập)
**Dữ kiện.** $Q=\{\mathrm a,\mathrm a,\mathrm a,\mathrm b\}$, $Q'=\{\mathrm a,\mathrm a,\mathrm b,\mathrm b,\mathrm c\}$.

**Tính.** Tử số $\min(3,2)+\min(1,2)+\min(0,1)=2+1+0=3$; mẫu số $4+5=9$; $\mathrm{SIM}_{\mathrm{bag}}=3/9=1/3$.
:::

Trang tin tức thường bọc bài viết trong quảng cáo, liên kết và tiêu đề ngắn. Bài viết dùng nhiều từ dừng (the, for, to, …), phần bọc quanh hầu như không. Shingle gồm một từ dừng và hai từ theo sau thiên về phần bài viết.

::: definition Định nghĩa 05.34 (Shingle theo từ dừng)
Cho một danh sách từ dừng; việc so với danh sách không phân biệt chữ hoa, chữ thường. Tách tài liệu thành dãy từ $w_0,w_1,\ldots$. Với mỗi vị trí $j$ mà $w_j$ là từ dừng và $w_{j+2}$ tồn tại, cụm $w_jw_{j+1}w_{j+2}$ là một **shingle theo từ dừng**.
:::

::: example Ví dụ 05.19 (Một câu tin và một câu quảng cáo)
**Dữ kiện.** Câu tin "A spokesperson for the Sudzo Corporation revealed today that studies have shown it is good for people to buy Sudzo products." và câu quảng cáo "Buy Sudzo."; từ dừng gồm a, for, the, that, have, it, is, to.

**Shingle của câu tin.** "A spokesperson for", "for the Sudzo", "the Sudzo Corporation", "that studies have", "have shown it", "it is good", "is good for", "for people to", "to buy Sudzo": chín shingle.

**Shingle của câu quảng cáo.** Không có từ dừng nào, nên tập rỗng.
:::

Hai trang có cùng bài viết và khác phần bọc quanh không chứa từ dừng có cùng tập shingle theo từ dừng, trừ các shingle bắt đầu ở hai từ cuối của bài viết; còn tập 9-shingle ký tự của chúng khác nhau ở mọi shingle của phần bọc quanh.

<!-- note-topic-id: lec-05-topic-24 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 05.1 (Chữ ký cho kho một triệu tài liệu)
**Bài toán.** Kho $C=10^6$ tài liệu, mỗi tài liệu tới $50\,000$ ký tự; cần một chữ ký mỗi tài liệu để ước lượng Jaccard của mọi cặp với độ lệch chuẩn không quá $1/32$.

**Mô hình và giả thiết.** $k=9$, mã 4 byte (Thuật toán 05.8), $n=256$; tập mã của cả kho lưu theo hàng, $R=2^{32}$. Với TÍNH-CHỮ-KÝ, mỗi $f_i$ cảm sinh một hoán vị đều và các $f_i$ độc lập; họ affine chỉ xấp xỉ giả thiết này (Nhận xét 05.28).

**Áp dụng và chi phí.**

- Kích thước: tập mã tới $199\,968$ byte mỗi tài liệu; chữ ký $1\,024$ byte, cả kho khoảng $1{,}02\cdot10^9$ byte.
- TÍNH-CHỮ-KÝ (Thuật toán 05.23, Mệnh đề 05.26): tới $nR\approx1{,}10\cdot10^{12}$ phép băm và $1{,}28\cdot10^{13}$ phép so.
- Theo nhóm (Thuật toán 05.29, Mệnh đề 05.30(d)): tới $R\approx4{,}3\cdot10^9$ phép băm, không quá $5\cdot10^{10}$ phép so.
- Sai số của TÍNH-CHỮ-KÝ: độ lệch chuẩn không quá $1/(2\sqrt{256})=1/32=0{,}03125$ (Hệ quả 05.19).
- Sai số của cách theo nhóm: ước lượng không chệch khi chia nhóm theo giá trị băm (Mệnh đề 05.31); cận của Hệ quả 05.19 không áp dụng.

**Giới hạn.** Bước so mọi cặp chữ ký vẫn tốn khoảng $1{,}48$ ngày trên một máy (Ví dụ 05.2).
:::

![Ba thanh cùng tỷ lệ: tài liệu 50 000 byte, tập mã 199 968 byte, chữ ký 1 024 byte.](img/lec-05/note-kich-thuoc-bieu-dien.svg)

Tập mã dài gấp bốn tài liệu, còn chữ ký chỉ bằng khoảng $1/195$ tập mã.

::: application Tình huống 05.2 (Tài liệu ngắn hơn độ dài shingle)
**Bài toán.** Kho trên chứa cả các mẩu quảng cáo rất ngắn, như "Mua ngay" (8 ký tự) và "Giá sốc" (7 ký tự), với $k=9$.

**Mô hình và giả thiết.** Định lý 05.16 cần $S\cup T\ne\varnothing$. Ở đây $\ell<k$, nên theo Thuật toán 05.5 cả hai tập rỗng, và giả thiết **bị vi phạm**.

**Áp dụng và chi phí.** Hai cột rỗng giữ $+\infty$ ở mọi tọa độ, nên ƯỚC-LƯỢNG-JACCARD cho $\widehat s=1$ dù hai mẩu tin không chung chữ nào; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC trả "không xác định". Spark MLlib từ chối véc-tơ rỗng ở đầu vào của `MinHashLSH` (Nhận xét 05.32). Hai cách xử lý: tách các tài liệu có $\ell<k$ ra và so trực tiếp với nhau, hoặc dùng $k$ nhỏ hơn cho nhóm tài liệu ngắn.

**Giới hạn.** Với $k$ nhỏ, tài liệu ngắn có ít shingle và Jaccard của chúng thay đổi mạnh sau một lần sửa (Mệnh đề 05.4(b)).
:::

<!-- note-topic-id: lec-05-topic-25 -->
## Tóm tắt chương

- Tập $k$-shingle của tài liệu $\ell$ ký tự có không quá $w=\max(0,\ell-k+1)$ phần tử; thay một ký tự cho $\mathrm{SIM}\ge(\lvert A\rvert-k)/(\lvert A\rvert+k)$ (Định nghĩa 05.3, Mệnh đề 05.4).
- TẠO-TẬP-MÃ lập tập mã 4 byte trong một lượt với thời gian kỳ vọng $O(\ell+wk)$; mã đơn ánh trên hợp giữ nguyên Jaccard (Thuật toán 05.8, Mệnh đề 05.9).
- Với hoán vị chọn đều, hai tập có cùng MinHash với xác suất đúng bằng Jaccard (Định lý 05.16).
- Với $n$ hoán vị chọn đều và độc lập, $\widehat s$ không chệch và có độ lệch chuẩn không quá $1/(2\sqrt n)$, bằng $1/32$ khi $n=256$ (Mệnh đề 05.17, Hệ quả 05.19).
- TÍNH-CHỮ-KÝ tính $\mathrm{SIG}$ trong một lượt quét với $nC+nR+nL$ thao tác, theo mọi thứ tự hàng (Mệnh đề 05.24, 05.26).
- Hàm $(\alpha r+\beta)\bmod R$ là song ánh khi và chỉ khi $\gcd(\alpha,R)=1$ (Mệnh đề 05.27).
- Chữ ký theo nhóm tốn $nC+R+L$ thao tác; chia nhóm theo giá trị của một song ánh đều cho ước lượng không chệch (Mệnh đề 05.30, 05.31).
- Với kho một triệu tài liệu và $n=256$, chữ ký cả kho chiếm khoảng $10^9$ byte và so một cặp tốn 256 phép so thay cho $10^5$ (Tình huống 05.1).

**Câu hỏi ôn cuối chương.**

1. Hai tài liệu $10\,000$ ký tự khác nhau ở đúng một ký tự; tập 9-shingle của tài liệu thứ nhất có $9\,992$ phần tử. Tính cận dưới của Jaccard, rồi tính $n$ nhỏ nhất để cận độ lệch chuẩn của Hệ quả 05.19 không vượt $0{,}01$.
2. Trên bốn tập của Ví dụ 05.8, dùng $f(r)=(2r+1)\bmod5$ trong TÍNH-CHỮ-KÝ. Tính hàng chữ ký và cho biết có thể đổi giá trị về MinHash theo một hoán vị không.
3. Một kho dùng TÍNH-CHỮ-KÝ với $n$ hàm băm độc lập và một kho khác dùng TÍNH-CHỮ-KÝ-THEO-NHÓM với $n$ nhóm. Chi phí của mỗi kho phụ thuộc $n$ thế nào, và kết quả nào của chương bảo đảm kỳ vọng $s$ cho mỗi cách, với giả thiết nào?

::: solution Lời giải câu hỏi ôn cuối chương
1. Mệnh đề 05.4(b): $(9\,992-9)/(9\,992+9)=9\,983/10\,001\approx0{,}9982$. Cần $1/(2\sqrt n)\le0{,}01$, tức $\sqrt n\ge50$, $n\ge2\,500$.
2. $f$ cho hàng $0,\ldots,4$ các giá trị $1,3,0,2,4$; $\gcd(2,5)=1$ nên $f$ là song ánh với thứ tự cảm sinh $\mathrm c,\mathrm a,\mathrm d,\mathrm b,\mathrm e$. Hàng chữ ký: $S_1=\{0,3\}\to\min(1,2)=1$, $S_2=\{2\}\to0$, $S_3=\{1,3,4\}\to\min(3,2,4)=2$, $S_4=\{0,2,3\}\to0$, tức $(1,0,2,0)$, ứng với MinHash $\mathrm a,\mathrm c,\mathrm d,\mathrm c$.
3. TÍNH-CHỮ-KÝ tốn $nC+nR+nL$, tăng theo $n$ ở cả ba số hạng; theo nhóm tốn $nC+R+L$, chỉ phần khởi tạo phụ thuộc $n$. Mệnh đề 05.17 bảo đảm kỳ vọng $s$ cho cách thứ nhất khi mỗi hàm cảm sinh hoán vị đều. Cách theo nhóm chia cố định theo mã hàng có thể lệch (cặp $S_1,S_3$ của Ví dụ 05.17: $1/6$ so với $1/5$); chia theo giá trị của một song ánh đều thì không chệch (Mệnh đề 05.31).
:::

## Bài tập củng cố

Các bài tập củng cố của chương, Bài tập 05.7 đến 05.22, nằm trong [tệp bài tập Bài 05](material-viewer.html?doc=materials/lec-05/exercises.md&deck=lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html), cùng gợi ý và lời giải.

## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, Chương 3. Sách và trang chiếu của các tác giả: http://www.mmds.org.
  - §3.1.1–3.1.3, tr.74–77: Mục 1, Đọc thêm.
  - §3.2.1–3.2.3, tr.78–80: Mục 2, 3.
  - §3.2.4, tr.80: Đọc thêm.
  - §3.3.1–3.3.5, tr.81–86: Mục 4, 5.1–5.3.
  - §3.3.6–3.3.7, tr.86–90 (Ví dụ 3.9): Mục 5.4.
  - Ví dụ 3.10, tr.92: Ví dụ 05.2, Tình huống 05.1.
  - Các bài của §3.1.4, §3.2.5, §3.3.8: tệp bài tập Bài 05.
- Trang chiếu Chương 3 của sách MMDS (http://www.mmds.org) và bài LSH I của Stanford CS246 (03-lsh): Mục 2–5.
- Broder, A. Z. (1997). On the resemblance and containment of documents. *Compression and Complexity of Sequences (SEQUENCES '97)*, IEEE: Mục 1.1, 2.1, Mục 4.
- Broder, A. Z., Charikar, M., Frieze, A. M. và Mitzenmacher, M. (1998). Min-wise independent permutations. *Proceedings of the 30th ACM Symposium on Theory of Computing*: Mục 4.3, Nhận xét 05.28.
- Schleimer, S., Wilkerson, D. S. và Aiken, A. (2003). Winnowing: local algorithms for document fingerprinting. *Proceedings of the 2003 ACM SIGMOD International Conference on Management of Data*: Mục 1.1, Nhận xét 05.10.
- Li, P., Owen, A. B. và Zhang, C.-H. (2012). One permutation hashing. *Advances in Neural Information Processing Systems 25*. [arXiv:1208.1259](https://arxiv.org/abs/1208.1259). §3.4, Bổ đề 6: Mệnh đề 05.31.
- Lee, K., Ippolito, D., Nystrom, A., Zhang, C., Eck, D., Callison-Burch, C. và Carlini, N. (2022). Deduplicating training data makes language models better. *Proceedings of ACL 2022*. [arXiv:2107.06499](https://arxiv.org/abs/2107.06499). §4.2, Phụ lục A: Mục 1.1, 1.2.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. §2.1 (bất biến vòng lặp): Mệnh đề 05.6, 05.24. Chương 11 (bảng băm): Thuật toán 05.5, 05.8.
- Tài liệu chính thức của các hệ thống (truy cập 23/12/2026):
  - datasketch, "MinHash", phiên bản 2.0.0 trở lên, lược đồ mặc định `affine32` (`num_perm`, sai số chuẩn, hàm affine với hệ số lẻ), [ekzhu.com/datasketch](https://ekzhu.com/datasketch/minhash.html): Mục 1.2, Nhận xét 05.21, Mục 5.3.
  - Apache Spark, "Extracting, transforming and selecting features", mục "MinHash for Jaccard Distance", [spark.apache.org, ml-features](https://spark.apache.org/docs/latest/ml-features.html#minhash-for-jaccard-distance): Mục 1.2, Mục 5.3, Nhận xét 05.32, Tình huống 05.2.
  - Elasticsearch, "MinHash token filter", [elastic.co, MinHash token filter](https://www.elastic.co/guide/en/elasticsearch/reference/current/analysis-minhash-tokenfilter.html): Mục 1.1, 1.2, Nhận xét 05.32.
- Gói thực hành `materials/lec-05/code/` (hướng dẫn trong `practice-README.md`): các hàm Python của Mục 2–5 cùng các phép kiểm trên ví dụ có số.
- Ghi chú Bài 01: Định nghĩa 01.4, 01.8, 01.9, 01.10, 01.13; Thuật toán 01.11; Bổ đề 01.14; Mệnh đề 01.12, 01.15; Ví dụ 01.6, 01.8. Ghi chú Bài 02: Định nghĩa 02.6, 02.10, 02.19; Bổ đề 02.7; Mệnh đề 02.21.

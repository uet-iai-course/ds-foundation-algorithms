# Bài 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ

Bài 05 thu mỗi tài liệu về một chữ ký MinHash ngắn, nhưng kho một triệu tài liệu vẫn có khoảng $5\cdot10^{11}$ cặp chữ ký. Câu hỏi trung tâm của chương: làm thế nào để tìm các cặp tài liệu giống nhau trong kho một triệu tài liệu mà không phải so mọi cặp? Chúng ta trả lời bằng năm đối tượng:

- phân dải (banding) chữ ký: chia chữ ký thành các dải hàng và chỉ xét những cặp trùng nhau trên cả một dải, gọi là cặp ứng viên;
- xác suất để một cặp thành ứng viên theo Jaccard của cặp, và cách chọn số dải, số hàng mỗi dải theo ngưỡng;
- độ đo khoảng cách và họ hàm băm nhạy cảm cục bộ (locality-sensitive hashing, LSH), trong đó hai điểm gần dễ có cùng giá trị băm hơn hai điểm xa;
- hai phép ghép hàm băm làm tách xa xác suất trùng của cặp gần và của cặp xa;
- ba họ hàm băm cho khoảng cách Hamming, khoảng cách góc và khoảng cách Euclid.

[Bộ trang chiếu Bài 06](lecture-06-tim-cap-tuong-dong-bang-lsh.html) trình bày cùng chủ đề; [tệp bài tập Bài 06](material-viewer.html?doc=materials/lec-06/exercises.md&deck=lecture-06-tim-cap-tuong-dong-bang-lsh.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Lập vết phân dải chữ ký và xác minh ứng viên (Mục 2).
2. Tính xác suất, số ứng viên và chi phí (Mục 2, 3).
3. Chọn số dải và số hàng theo ngưỡng (Mục 3).
4. Tính bộ tham số của họ sau phép ghép (Mục 4).
5. Chứng minh xác suất cùng dấu theo góc giữa hai véc-tơ (Mục 5).
6. Chọn họ băm theo độ đo của dữ liệu (Mục 5).

## Kiến thức tiên quyết

Số hiệu `01.k`, `05.k` chỉ ghi chú Bài 01, Bài 05. MMDS là giáo trình *Mining of Massive Datasets*, ấn bản 3.

- **Jaccard và bài toán cặp gần trùng** (Định nghĩa 01.8, 01.9). Với $S\cup T\ne\varnothing$, $\mathrm{SIM}(S,T)=\lvert S\cap T\rvert/\lvert S\cup T\rvert$; bài toán trả mọi cặp có Jaccard không nhỏ hơn một ngưỡng, ở đây viết là $t$ như Bài 05.
- **Xác minh ứng viên** (Mệnh đề 01.17 và đoạn sau Ví dụ 01.7). Tính Jaccard thật trên một tập cặp $A$ và giữ các cặp đạt ngưỡng: kết quả gồm mọi cặp đúng nằm trong $A$ và không có cặp sai. Cặp của $A$ không đạt ngưỡng là *ứng viên giả* (dương giả); cặp đạt ngưỡng ngoài $A$ là *cặp bỏ sót* (âm giả).
- **Hàm băm và chỉ mục băm** (Định nghĩa 01.20, Ví dụ 01.10). Chỉ mục băm đặt mỗi bản ghi vào thùng của khóa của nó, nên các bản ghi cùng khóa nằm chung một thùng mà không cần so từng đôi.
- **Mô hình chi phí và thủ tục trộn** (Định nghĩa 01.7, Bổ đề 01.13). Hai tập lưu thành danh sách tăng ngặt cho giao và hợp sau không quá $\lvert S\rvert+\lvert T\rvert$ phép so.
- **Tập shingle** (Định nghĩa 05.3). Một tài liệu được biểu diễn bằng tập các chuỗi con liên tiếp dài $k$ ký tự lấy từ tài liệu đó.
- **MinHash và chữ ký** (Định nghĩa 05.12, 05.13, 05.22). Ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$ ghi ở ô $(i,c)$ giá trị nhỏ nhất của hàm băm hàng thứ $i$ trên các hàng của $S_c$; khi các hàm băm hàng là song ánh, hai cột trùng ở hàng $i$ đúng khi hai MinHash thứ $i$ trùng. $\widehat s$ là tỷ lệ hàng mà hai cột trùng nhau.
- **Xác suất trùng MinHash** (Định lý 05.16). Với hoán vị chọn đều, $\Pr[h_\pi(S)=h_\pi(T)]=\mathrm{SIM}(S,T)$.
- **Chữ ký của bốn tập đặc trưng** (Ví dụ 05.8, 05.15; Bài tập 05.13 của tệp bài tập Bài 05). Bốn hàm băm hàng $f_1,\ldots,f_4$ cho bốn hàng chữ ký $(1,3,0,1)$, $(0,2,0,0)$, $(0,3,0,0)$, $(3,0,1,0)$.
- **Bất biến vòng lặp** (chứng minh Mệnh đề 01.12). Khẳng định đúng trước lượt đầu, được giữ qua mỗi lượt và cho kết luận khi vòng lặp dừng.
- **Xác suất và giải tích.** Biến cố độc lập, biến cố bù, tính tuyến tính của kỳ vọng, phân phối đều trên một khoảng, phân phối chuẩn tắc $\mathcal N(0,1)$; bất đẳng thức Jensen $\mathbb E[\phi(Y)]\ge\phi(\mathbb E[Y])$ cho hàm lồi $\phi$; bất đẳng thức Bernoulli $(1+\xi)^b\ge1+b\xi$ với $\xi\ge-1$ và $b$ nguyên dương.
- **Đại số tuyến tính.** Tích vô hướng $x\cdot y$, chuẩn $\lVert x\rVert_2=\sqrt{x\cdot x}$, góc $\theta$ với $\cos\theta=x\cdot y/(\lVert x\rVert_2\lVert y\rVert_2)$, hình chiếu của $x$ lên véc-tơ đơn vị $u$ là $u\cdot x$.

**Câu hỏi ôn nhanh.**

1. Với bốn tập đặc trưng $S_1=\{\mathrm a,\mathrm d\}$ và $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$ của Ví dụ 05.8, tính $\Pr[h_\pi(S_1)=h_\pi(S_4)]$ khi $\pi$ chọn đều.
2. Tính chuẩn Euclid của $(3,4)$ và tích vô hướng của $(1,2)$ với $(3,-1)$.

::: solution Lời giải câu hỏi ôn nhanh
1. Theo Định lý 05.16, xác suất bằng $\mathrm{SIM}(S_1,S_4)=\lvert\{\mathrm a,\mathrm d\}\rvert/\lvert\{\mathrm a,\mathrm c,\mathrm d\}\rvert=2/3$.
2. $\sqrt{3^2+4^2}=\sqrt{25}=5$; $1\cdot3+2\cdot(-1)=1$.
:::

## Bảng ký hiệu

Mỗi ký hiệu giữ một nghĩa trong cả chương; chữ cái chỉ dùng trong một định nghĩa, ví dụ hay thuật toán được gọi tên tại chỗ đó. Các quy ước khác:

- chỉ số cột, hàng chữ ký và dải đếm từ 1;
- góc đo bằng radian, số đo độ chỉ để đọc;
- $\operatorname{sign}(0)=+1$;
- khoảng cách Hamming viết $d_H(x,y)$, vì $h$ luôn là hàm băm.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $C$; $c$, $c'$ | số tập hoặc số điểm; hai chỉ số cột của một cặp | $1\le c<c'\le C$ |
| $S_c$; $s$; $\widehat s$ | tập thứ $c$; Jaccard của cặp đang xét; tỷ lệ hàng chữ ký trùng | tập hữu hạn khác rỗng; $[0,1]$ |
| $\mathrm{SIG}$; $n$ | ma trận chữ ký; số hàng của nó | ma trận $n\times C$ |
| $b$; $r$; $j$ | số dải; số hàng mỗi dải; chỉ số dải | $n=br$; $1\le j\le b$ |
| $z_{j,c}$; $(j,z_{j,c})$ | bộ của cột $c$ ở dải $j$; khóa dải | bộ có thứ tự |
| $t$; $R_t$ | ngưỡng Jaccard; tập cặp đạt ngưỡng | $t\in(0,1]$ |
| $\mathcal C$; $\widehat R$ | tập cặp ứng viên; tập kết quả sau xác minh | tập cặp $(c,c')$ với $c<c'$ |
| $Q$; $K$; $T_J$ | số lượt phát cặp; số ứng viên phân biệt; chi phí một lần tính Jaccard trên tập gốc | số nguyên; thời gian |
| $P_{b,r}(s)$; $s_{1/2}$ | xác suất thành ứng viên; ngưỡng một nửa | $[0,1]$ |
| $d$; $d_1<d_2$; $p_1$, $p_2$; $p$ | độ đo khoảng cách; hai ngưỡng; hai cận xác suất; xác suất trùng của một hàm | $p_1>p_2$ |
| $\mathcal H$; $h$; $g$ | họ hàm băm; một hàm của họ; hàm ghép từ nhiều hàm của họ | |
| $x$, $y$; $D$; $\theta$ | hai điểm; số chiều; góc giữa hai véc-tơ | $\mathbb R^D$ hoặc $\{0,1\}^D$; $[0,\pi]$ |
| $\lVert x-y\rVert_q$; $d_H$ | khoảng cách $L_q$; khoảng cách Hamming | $q\ge1$ hoặc $q=\infty$ |
| $v$; $m$ | pháp tuyến của siêu phẳng; số hàm của chữ ký dấu | $v\in\mathbb R^D$ |
| $a$; $u$; $\delta$; $\ell$ | độ dài thùng; hướng chiếu; độ dịch; khoảng cách hai hình chiếu | $a>0$; $\delta\in[0,a)$ |
| $\Pr$, $\mathbb E$ | xác suất, kỳ vọng theo cách chọn hàm băm (hoán vị, hàm của họ); cặp cố định | |

<!-- note-topic-id: lec-06-topic-01 -->
## 1. Hai bài toán tìm cặp gần

Ví dụ 05.2 thu mỗi tài liệu của kho một triệu tài liệu về một chữ ký 256 thành phần, cả kho khoảng $10^9$ byte. Kho vẫn có $499\,999\,500\,000$ cặp, và so mọi cặp chữ ký tốn khoảng $1{,}28\cdot10^{14}$ phép so, tức khoảng $1{,}48$ ngày ở một nano giây mỗi phép so. Chữ ký rút ngắn một lần so; số cặp phải so không đổi. Chúng ta xét hai bài toán:

- tìm các cặp có Jaccard cao từ ma trận chữ ký, chỉ tính Jaccard trên một phần nhỏ các cặp;
- tìm các cặp điểm gần nhau theo một độ đo khoảng cách (distance measure), khi dữ liệu là véc-tơ số hay chuỗi bit và không có chữ ký MinHash.

![Sơ đồ khung chung của chương: chữ ký MinHash (Mục 2, 3) và điểm với độ đo d (Mục 4, 5) đi vào bộ tạo ứng viên; tập ứng viên qua bước xác minh thành kết quả.](img/lec-06/note-cau-truc-bai-06.svg)

Hai nhánh đầu vào là hai bài toán; cả hai qua cùng một khung: bộ tạo ứng viên (candidate generator) chọn một phần nhỏ các cặp, bước xác minh tính Jaccard hay khoảng cách thật trên phần đó. Nhãn dưới bộ tạo ứng viên ghi hai đại lượng cần kiểm soát: khả năng sót cặp đúng và số ứng viên giả.

### 1.1 Cặp có Jaccard cao trên chữ ký

::: definition Định nghĩa 06.1 (Bài toán tìm cặp có Jaccard cao trên chữ ký)
**Đầu vào.** $C$ tập hữu hạn, khác rỗng $S_1,\ldots,S_C$; ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$ của chúng (Định nghĩa 05.13, 05.22), lập bằng $n$ hoán vị chọn đều và độc lập; ngưỡng $t\in(0,1]$.

**Đầu ra.** Một tập cặp $\widehat R\subseteq R_t$, với
$$
R_t=\{(c,c'):1\le c<c'\le C,\ \mathrm{SIM}(S_c,S_{c'})\ge t\},
$$
sao cho xác suất một cặp của $R_t$ vắng mặt trong $\widehat R$, lấy theo cách chọn các hoán vị với các tập cố định, tính được từ Jaccard của cặp đó.

**Giới hạn tài nguyên.** Số lần tính Jaccard trên tập gốc nhỏ hơn nhiều so với $\binom C2$; bộ nhớ $O(nC)$ cho chữ ký cộng các bảng băm; một lượt đọc $\mathrm{SIG}$.
:::

Phương pháp giải gồm hai phần. Một **bộ tạo ứng viên** đọc $\mathrm{SIG}$ và trả tập cặp ứng viên $\mathcal C$; bước **xác minh** tính Jaccard trên tập gốc cho mọi cặp của $\mathcal C$ và giữ các cặp đạt ngưỡng. Theo Mệnh đề 01.17, kết quả là $\widehat R=\mathcal C\cap R_t$: ứng viên giả bị loại, còn cặp bỏ sót không bước nào tìm lại được.

::: example Ví dụ 06.1 (Bốn tập đặc trưng với ngưỡng một nửa)
**Dữ kiện.** Bốn tập của Ví dụ 05.8: $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$; ngưỡng $t=1/2$; hai hàng chữ ký $(1,3,0,1)$, $(0,2,0,0)$ của Ví dụ 05.15, lập bằng hai hàm băm hàng $f_1$, $f_2$ của Ví dụ 05.14.

**Xét mọi cặp.** Sáu cặp $(1,2)$, $(1,3)$, $(1,4)$, $(2,3)$, $(2,4)$, $(3,4)$ có Jaccard $0$, $1/4$, $2/3$, $0$, $1/3$, $1/5$. Chỉ $2/3\ge1/2$, nên $R_{1/2}=\{(1,4)\}$: sáu lần tính Jaccard cho một cặp kết quả.

**Chữ ký thay tập gốc.** Cột 1 và cột 4 đều là $(1,0)$, nên $\widehat s(S_1,S_4)=1$, trong khi $s=2/3$. Quyết định cuối vì vậy dùng Jaccard trên tập gốc.
:::

**Ứng dụng.** Các hệ thống sau tạo ứng viên từ chữ ký MinHash theo dải hàng.

- Lớp `MinHashLSH` của thư viện datasketch (Python) chia chữ ký thành các dải giá trị; truy vấn trả mọi tài liệu trùng với truy vấn trên ít nhất một dải, và ứng dụng cần ngưỡng chính xác phải tự tính lại Jaccard (datasketch, "MinHash LSH").
- Lớp `MinHashLSH` của Apache Spark MLlib, qua phép nối `approxSimilarityJoin`, dùng dải một hàng ($r=1$), tự tính Jaccard thật của các cặp chung thùng và chỉ trả các cặp đạt ngưỡng (Apache Spark, "Locality Sensitive Hashing").
- Khi lọc trùng dữ liệu huấn luyện mô hình ngôn ngữ, Lee và cộng sự lập chữ ký $9\,000$ MinHash cho tập cụm 5 từ, chia thành $450$ dải $20$ giá trị và coi hai tài liệu trùng ít nhất một dải là ứng viên. Một ứng viên bị coi là trùng khi Jaccard thật và độ tương đồng chỉnh sửa (edit similarity), một độ đo trên chuỗi ký tự, đều trên $0{,}8$ (Lee và cộng sự 2022, §4.2, Phụ lục A).

<!-- note-topic-id: lec-06-topic-02 -->
### 1.2 Cặp gần theo một độ đo khoảng cách

MinHash chỉ đo Jaccard của tập; với véc-tơ số, mức gần của hai điểm đo bằng một hàm khoảng cách.

::: definition Định nghĩa 06.2 (Độ đo khoảng cách)
Cho tập điểm $X$. Hàm $d:X\times X\to\mathbb R$ là một **độ đo khoảng cách** trên $X$ khi với mọi $x,y,z\in X$:

- $d(x,y)\ge0$;
- $d(x,y)=0$ khi và chỉ khi $x=y$;
- $d(x,y)=d(y,x)$;
- $d(x,z)\le d(x,y)+d(y,z)$ (bất đẳng thức tam giác).
:::

::: definition Định nghĩa 06.3 (Bài toán tìm cặp gần theo một độ đo khoảng cách)
**Đầu vào.** $C$ điểm $x_1,\ldots,x_C$ của một tập $X$ có độ đo khoảng cách $d$; hai ngưỡng $0\le d_1<d_2$.

**Đầu ra.** Một tập ứng viên $\mathcal C$ và tập kết quả $\widehat R=\{(c,c')\in\mathcal C:d(x_c,x_{c'})\le d_1\}$, sao cho mỗi cặp có $d\le d_1$ thuộc $\mathcal C$ với xác suất cao và mỗi cặp có $d\ge d_2$ thuộc $\mathcal C$ với xác suất thấp.

**Giới hạn tài nguyên.** Số lần tính $d$ nhỏ hơn nhiều so với $\binom C2$.
:::

Cặp có $d_1<d<d_2$ có thể thuộc hay không thuộc $\mathcal C$; khoảng hở giữa hai ngưỡng là nơi xác suất thành ứng viên được phép đổi dần theo khoảng cách.

::: example Ví dụ 06.2 (Hai véc-tơ bốn chiều)
**Dữ kiện.** $x=(3,4,5,6)$, $y=(4,3,2,1)$.

**Tích vô hướng và chuẩn.**
$$
\begin{aligned}
x\cdot y&=12+12+10+6=40,\\
\lVert x\rVert_2&=\sqrt{9+16+25+36}=\sqrt{86}\approx9{,}274,\\
\lVert y\rVert_2&=\sqrt{16+9+4+1}=\sqrt{30}\approx5{,}477.
\end{aligned}
$$

**Góc.** $\cos\theta=40/(\sqrt{86}\cdot\sqrt{30})\approx0{,}7875$, nên $\theta\approx38{,}05^\circ$.

**Hai khoảng cách theo tọa độ.** $x-y=(-1,1,3,5)$; $\lVert x-y\rVert_2=\sqrt{1+1+9+25}=6$ và tổng trị tuyệt đối là $1+1+3+5=10$.

**Jaccard của tập chỉ số khác 0.** Cả bốn tọa độ của hai véc-tơ đều khác 0, nên hai tập chỉ số đều là $\{1,2,3,4\}$ và Jaccard bằng 1.
:::

Góc, khoảng cách Euclid và tổng trị tuyệt đối cho ba con số khác nhau trên cùng một cặp, còn Jaccard của tập chỉ số không phân biệt được $x$ với $y$.

**Ứng dụng.** Lớp `BucketedRandomProjectionLSH` của Apache Spark MLlib, cho khoảng cách Euclid, chiếu mỗi véc-tơ lên một véc-tơ đơn vị ngẫu nhiên rồi chia trục chiếu thành các đoạn dài `bucketLength`; hai véc-tơ có hình chiếu trong cùng đoạn là cùng thùng (Apache Spark, "Locality Sensitive Hashing").

**Câu hỏi tự kiểm tra.**

1. Kho $C=10^5$ tài liệu, chữ ký 256 thành phần, một nano giây mỗi phép so. Tính số cặp và thời gian so mọi cặp chữ ký.
2. Với ngưỡng $t=1/3$ trên bốn tập của Ví dụ 06.1, một bộ tạo ứng viên trả $\mathcal C=\{(1,4),(2,3)\}$. Tìm $R_{1/3}$, $\widehat R$, các ứng viên giả và các cặp bỏ sót.
3. Tính góc và khoảng cách Euclid giữa $x=(3,4,5,6)$ và $2x$. So thứ tự mà hai độ đo xếp cho hai cặp $(x,2x)$ và $(x,y)$ của Ví dụ 06.2.

::: solution Lời giải câu hỏi tự kiểm tra
1. $10^5\cdot(10^5-1)/2=4\,999\,950\,000$ cặp; nhân 256 được khoảng $1{,}28\cdot10^{12}$ phép so, tức khoảng $1\,280$ giây, hơn 21 phút.
2. Jaccard $2/3$ và $1/3$ đạt ngưỡng, nên $R_{1/3}=\{(1,4),(2,4)\}$; $\widehat R=\mathcal C\cap R_{1/3}=\{(1,4)\}$. Cặp $(2,3)$ có Jaccard $0$ là ứng viên giả; cặp $(2,4)$ là cặp bỏ sót.
3. $2x$ cùng hướng với $x$, nên góc bằng $0<38{,}05^\circ$; khoảng cách Euclid là $\lVert x\rVert_2=\sqrt{86}\approx9{,}27>6$. Theo góc, $2x$ gần $x$ hơn $y$; theo Euclid, $y$ gần hơn.
:::

Mỗi hàng chữ ký cho xác suất trùng bằng $s$ (Định lý 05.16). Chọn ứng viên theo một hàng đưa cặp $s=0{,}3$ vào $\mathcal C$ với xác suất $0{,}3$ và bỏ sót cặp $s=0{,}8$ với xác suất $0{,}2$.

<!-- note-topic-id: lec-06-topic-03 -->
## 2. Tìm cặp có Jaccard cao: phân dải chữ ký

Xét mọi cặp tốn $\binom C2$ lần tính Jaccard: Ví dụ 06.1 tốn sáu lần cho một cặp kết quả. Cần một bộ tạo ứng viên đọc $\mathrm{SIG}$ một lượt, đưa cặp $s=0{,}8$ vào $\mathcal C$ với xác suất gần 1 và cặp $s=0{,}3$ với xác suất gần 0.

### 2.1 Trùng cả một dải

Đòi hai cột trùng nhau trên cả một dải $r$ hàng liên tiếp, thay vì một hàng, làm xác suất trùng giảm nhanh hơn nhiều với cặp có $s$ nhỏ.

::: proposition Mệnh đề 06.4 (Trùng cả một dải)
**Giả thiết.** $r$ hàng của $\mathrm{SIG}$ lập bằng $r$ hoán vị chọn đều và độc lập; hai cột $c$, $c'$ cố định có Jaccard $s=\mathrm{SIM}(S_c,S_{c'})$.

**Kết luận.** Hai cột trùng nhau trên cả $r$ hàng với xác suất $s^r$.
:::

::: proof Chứng minh Mệnh đề 06.4
Gọi $E_i$ là biến cố hai cột trùng ở hàng thứ $i$ của dải. Biến cố $E_i$ chỉ phụ thuộc hoán vị $\pi_i$ và $\Pr[E_i]=s$ theo Định lý 05.16. Các hoán vị chọn độc lập, nên $E_1,\ldots,E_r$ độc lập và
$$
\Pr[E_1\cap\cdots\cap E_r]=\prod_{i=1}^r\Pr[E_i]=s^r.\qquad\square
$$
:::

Với dải năm hàng:
$$
0{,}8^5=0{,}32768,\qquad 0{,}3^5=0{,}00243,
$$
tỷ số $0{,}32768/0{,}00243\approx134{,}8$.
Cặp $s=0{,}3$ trùng cả dải khó hơn cặp $s=0{,}8$ khoảng 135 lần, nhưng cặp $s=0{,}8$ cũng chỉ trùng cả dải với xác suất khoảng $1/3$. Nhiều dải độc lập bù lại phần thiếu này: một cặp chỉ cần trùng trên một dải.

::: example Ví dụ 06.3 (Năm cột, dải đầu ba hàng)
**Dữ kiện.** Ba hàng đầu của một ma trận chữ ký năm cột; mỗi dòng của bảng là bộ ba giá trị của một cột.

| Cột | Bộ ba hàng đầu |
|---|---|
| 1 | $(1,3,0)$ |
| 2 | $(0,2,1)$ |
| 3 | $(0,1,3)$ |
| 4 | $(0,2,1)$ |
| 5 | $(2,2,1)$ |

**Gom theo bộ.** Chỉ cột 2 và cột 4 có cùng bộ $(0,2,1)$, nên chỉ cặp $(2,4)$ chung thùng của dải này. Cột 5 trùng cột 2 ở hai hàng cuối nhưng khác ở hàng đầu, nên không chung thùng với cột 2.
:::

![Năm cột của dải đầu ba hàng; bộ ba của cột 2 và cột 4 cùng là (0, 2, 1) và rơi vào một thùng, ba cột còn lại mỗi cột một thùng.](img/lec-06/note-nam-cot-dai.svg)

Hình đọc theo cột: mỗi bộ ba đi xuống thùng của nó, và chỉ thùng $(0,2,1)$ có hai cột.

::: definition Định nghĩa 06.5 (Dải, bộ, khóa dải và tập ứng viên)
Cho ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$ và hai số nguyên dương $b$, $r$ với $n=br$. Chia các hàng thành $b$ khối như sau gọi là **phân dải**.

- **Dải** (band) thứ $j$, $1\le j\le b$, gồm các hàng $(j-1)r+1,\ldots,jr$.
- **Bộ** của cột $c$ ở dải $j$ là $z_{j,c}=\bigl(\mathrm{SIG}_{(j-1)r+1,\,c},\ldots,\mathrm{SIG}_{jr,\,c}\bigr)$.
- **Khóa dải** của cột $c$ ở dải $j$ là cặp $(j,z_{j,c})$; hai cột **trùng ở dải** $j$ khi $z_{j,c}=z_{j,c'}$.
- **Tập ứng viên** của phân dải là
$$
\mathcal C=\{(c,c'):1\le c<c'\le C,\ \exists j\in\{1,\ldots,b\}:\ z_{j,c}=z_{j,c'}\}.
$$
:::

Tham số $r$ quyết định xác suất trùng cả một dải, $s^r$; tham số $b$ quyết định số dải được thử. Trong Ví dụ 06.3, $r=3$, dải là $j=1$ và $z_{1,2}=z_{1,4}=(0,2,1)$, nên $(2,4)\in\mathcal C$.

<!-- note-topic-id: lec-06-topic-04 -->
### 2.2 Thuật toán phân dải và xác minh

Chỉ mục băm theo số điện thoại (Định nghĩa 01.20, Ví dụ 01.10) đặt mọi bản ghi cùng số vào một thùng, nên tìm các bản ghi trùng số không cần so từng đôi. Phân dải dựng $b$ chỉ mục như vậy, mỗi dải một chỉ mục, với khóa là bộ của cột ở dải đó. Khác chỉ mục theo số điện thoại ở hai điểm: khóa là một khúc của chữ ký, và một cặp chỉ cần chung thùng ở một trong $b$ chỉ mục. Thao tác quyết định là chèn mỗi cột vào thùng của khóa dải; thuật toán chỉ sinh các cặp nằm chung một thùng.

::: algorithm Thuật toán 06.6 (Phân dải và xác minh: PHÂN-DẢI-VÀ-XÁC-MINH)
**Đầu vào.** Ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$; các tập hữu hạn, khác rỗng $S_1,\ldots,S_C$; hai số nguyên dương $b$, $r$ với $n=br$; ngưỡng $t\in(0,1]$.

**Đầu ra.** Tập ứng viên $\mathcal C$ của Định nghĩa 06.5 và $\widehat R=\{(c,c')\in\mathcal C:\mathrm{SIM}(S_c,S_{c'})\ge t\}$.

**Giả thiết.** Bảng băm phân biệt mọi khóa $(j,z)$ khác nhau; sau khi đọc khóa, tra và chèn tốn thời gian kỳ vọng $O(1)$; đọc một bộ $r$ giá trị tốn $O(r)$. Jaccard tính bằng thủ tục trộn (Bổ đề 01.13).

**Các bước.**

- PHÂN-DẢI-VÀ-XÁC-MINH($\mathrm{SIG}$, $S$, $b$, $r$, $t$):
  1. $\mathcal C\leftarrow$ tập rỗng.
  2. Với $j=1,\ldots,b$: $B\leftarrow$ LẬP-THÙNG($\mathrm{SIG}$, $j$, $r$); gọi PHÁT-CẶP($B$, $\mathcal C$).
  3. Trả $\mathcal C$ và XÁC-MINH($\mathcal C$, $S$, $t$).
- KHÓA-DẢI($\mathrm{SIG}$, $j$, $c$, $r$):
  1. *lập khóa:* $z\leftarrow(\mathrm{SIG}_{(j-1)r+1,\,c},\ldots,\mathrm{SIG}_{jr,\,c})$; trả $(j,z)$.
- LẬP-THÙNG($\mathrm{SIG}$, $j$, $r$):
  1. $B\leftarrow$ bảng băm rỗng từ khóa đến danh sách cột.
  2. Với $c=1,\ldots,C$: $k\leftarrow$ KHÓA-DẢI($\mathrm{SIG}$, $j$, $c$, $r$); *chèn thùng:* nếu $k$ chưa có trong $B$ thì $B[k]\leftarrow$ danh sách rỗng; nối $c$ vào cuối $B[k]$.
  3. Trả $B$.
- PHÁT-CẶP($B$, $\mathcal C$):
  1. Với mỗi danh sách $L$ của $B$ có $\lvert L\rvert\ge2$ và mỗi cặp $c<c'$ trong $L$: *phát cặp:* đưa $(c,c')$ vào $\mathcal C$; *khử lặp:* nếu cặp đã có thì $\mathcal C$ không đổi.
- XÁC-MINH($\mathcal C$, $S$, $t$):
  1. $\widehat R\leftarrow$ tập rỗng.
  2. Với mỗi $(c,c')\in\mathcal C$: *xác minh:* nếu $\mathrm{SIM}(S_c,S_{c'})\ge t$ thì thêm $(c,c')$ vào $\widehat R$.
  3. Trả $\widehat R$.

**Dừng.** Vòng theo $j$ chạy $b$ lần, mỗi lần LẬP-THÙNG chạy $C$ lượt; PHÁT-CẶP duyệt hữu hạn danh sách hữu hạn; XÁC-MINH duyệt $\lvert\mathcal C\rvert\le\binom C2$ cặp.

**Trường hợp biên.** Khi mọi thùng của mọi dải có ít hơn hai cột, $\mathcal C=\widehat R=\varnothing$.

**Chi phí.** Gọi $Q$ là tổng số lượt *phát cặp* và $K=\lvert\mathcal C\rvert$.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *lập khóa*, *chèn thùng* | $bC$ | $O(r)$ kỳ vọng | $O(nC)$ |
| duyệt các danh sách trong PHÁT-CẶP | $b$ | $O(C)$ | $O(bC)\subseteq O(nC)$ |
| *phát cặp*, *khử lặp* | $Q$ | $O(1)$ kỳ vọng | $O(Q)$ |
| *xác minh* | $K$ | $T_J$ | $KT_J$ |
:::

Mỗi dải dùng một bảng $B$ riêng; khóa vẫn mang chỉ số $j$, nên tính đúng không phụ thuộc việc các dải dùng chung hay riêng bảng.

::: example Ví dụ 06.4 (Chạy tay PHÂN-DẢI-VÀ-XÁC-MINH trên bốn tập đặc trưng)
**Dữ kiện.** Bốn tập của Ví dụ 06.1, $t=1/2$, $b=2$, $r=2$; chữ ký bốn hàng gồm hai hàng của Ví dụ 05.15 và hai hàng của hai hàm băm hàng $f_3$, $f_4$ (Bài tập 05.13 của tệp bài tập Bài 05):

| Hàng | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
|---|---|---|---|---|
| 1 | 1 | 3 | 0 | 1 |
| 2 | 0 | 2 | 0 | 0 |
| 3 | 0 | 3 | 0 | 0 |
| 4 | 3 | 0 | 1 | 0 |

**Lập khóa, chèn thùng.** Mỗi dòng là một lượt của LẬP-THÙNG.

| Dải $j$ | Cột $c$ | Bộ $z_{j,c}$ | Thùng của dải sau lượt |
|---|---|---|---|
| 1 | 1 | $(1,0)$ | $(1,0)\!:\{1\}$ |
| 1 | 2 | $(3,2)$ | thêm $(3,2)\!:\{2\}$ |
| 1 | 3 | $(0,0)$ | thêm $(0,0)\!:\{3\}$ |
| 1 | 4 | $(1,0)$ | $(1,0)\!:\{1,4\}$ |
| 2 | 1 | $(0,3)$ | $(0,3)\!:\{1\}$ |
| 2 | 2 | $(3,0)$ | thêm $(3,0)\!:\{2\}$ |
| 2 | 3 | $(0,1)$ | thêm $(0,1)\!:\{3\}$ |
| 2 | 4 | $(0,0)$ | thêm $(0,0)\!:\{4\}$ |

**Phát cặp, khử lặp.** Chỉ danh sách $\{1,4\}$ của dải 1 có hai cột: một lượt phát, $Q=1$, $\mathcal C=\{(1,4)\}$, $K=1$.

**Xác minh.** $\mathrm{SIM}(S_1,S_4)=2/3\ge1/2$, nên $\widehat R=\{(1,4)\}$, đúng bằng $R_{1/2}$ của Ví dụ 06.1.
:::

![Hai bảng thùng của hai dải: dải 1 có thùng (1, 0) chứa cột 1 và 4, ba thùng khác một cột; dải 2 có bốn thùng một cột; một cặp ứng viên (1, 4) đi tới xác minh.](img/lec-06/note-thung-bon-tap.svg)

Hình đặt hai bảng $B$ cạnh nhau: ở mỗi dải, một ô thùng chứa các cột cùng bộ. Chỉ thùng tô đậm của dải 1 có hai cột, và đó là nguồn duy nhất của ứng viên.

Mã Python cài các hàm con với tên không dấu: `khoa_dai` cho KHÓA-DẢI, `lap_thung` cho LẬP-THÙNG, `phat_cap` cho PHÁT-CẶP, `xac_minh` cho XÁC-MINH, `phan_dai_va_xac_minh` cho PHÂN-DẢI-VÀ-XÁC-MINH. Trong mã, hàng, cột và dải đếm từ 0. Gói thực hành `materials/lec-06/code/` chứa mọi hàm của chương cùng các phép kiểm trên các ví dụ có số (hướng dẫn trong `practice-README.md`).

Hai hàm đầu lập bảng thùng của một dải; `dict` của Python làm bảng băm.

```python fold
def khoa_dai(SIG, j, c, r):
    """KHÓA-DẢI: khóa dải (j, z) của cột c ở dải j.

    SIG: danh sách n hàng, mỗi hàng C giá trị.
    j, c đếm từ 0; dải j gồm các hàng j*r, ..., j*r + r - 1.
    z là tuple nên dùng được làm khóa của dict.
    """
    z = tuple(SIG[j * r + i][c] for i in range(r))   # lập khóa
    return (j, z)


def lap_thung(SIG, j, r):
    """LẬP-THÙNG: dict từ khóa dải đến danh sách cột của dải j.

    dict so khóa đầy đủ (j, z), không chỉ mã băm của khóa.
    """
    B = {}
    for c in range(len(SIG[0])):
        k = khoa_dai(SIG, j, c, r)
        if k not in B:
            B[k] = []
        B[k].append(c)                               # chèn thùng
    return B
```

Hai hàm sau làm bước *phát cặp* và *xác minh*. Tập `set` cho $\mathcal C$ làm bước *khử lặp*; cặp được ghi theo thứ tự cột trong danh sách, nên luôn có $c<c'$.

```python fold
def phat_cap(B, ung_vien):
    """PHÁT-CẶP: đưa mọi cặp c < c' chung một danh sách vào ung_vien.

    ung_vien là set nên cặp đã có không được thêm lần nữa.
    Trả số lượt phát của bảng B.
    """
    Q = 0
    for L in B.values():
        for a in range(len(L)):
            for e in range(a + 1, len(L)):
                ung_vien.add((L[a], L[e]))           # phát cặp, khử lặp
                Q += 1
    return Q


def xac_minh(ung_vien, S, t):
    """XÁC-MINH: giữ các ứng viên có Jaccard trên tập gốc >= t.

    S: danh sách các set khác rỗng; S[c] là tập của cột c.
    """
    R_mu = set()
    for (c, c2) in ung_vien:
        sim = len(S[c] & S[c2]) / len(S[c] | S[c2])
        if sim >= t:                                 # xác minh
            R_mu.add((c, c2))
    return R_mu
```

Hàm chính gọi LẬP-THÙNG và PHÁT-CẶP cho từng dải, rồi xác minh.

```python fold
def phan_dai_va_xac_minh(SIG, S, b, r, t):
    """PHÂN-DẢI-VÀ-XÁC-MINH: trả (tập ứng viên, tập kết quả, Q).

    SIG có đúng n = b * r hàng; mỗi dải dùng một dict riêng.
    """
    assert len(SIG) == b * r
    ung_vien = set()
    Q = 0
    for j in range(b):
        B = lap_thung(SIG, j, r)
        Q += phat_cap(B, ung_vien)
    return ung_vien, xac_minh(ung_vien, S, t), Q
```

Với `SIG = [[1, 3, 0, 1], [0, 2, 0, 0], [0, 3, 0, 0], [3, 0, 1, 0]]`, `S = [{"a", "d"}, {"c"}, {"b", "d", "e"}, {"a", "c", "d"}]`, lời gọi `phan_dai_va_xac_minh(SIG, S, 2, 2, 0.5)` trả `({(0, 3)}, {(0, 3)}, 1)`; cặp `(0, 3)` của mã là cặp $(1,4)$ của Ví dụ 06.4.

<!-- note-topic-id: lec-06-topic-05 -->
### 2.3 Tính đúng và xác suất thành ứng viên

::: proposition Mệnh đề 06.7 (Tính đúng của PHÂN-DẢI-VÀ-XÁC-MINH)
**Giả thiết.** $\mathrm{SIG}$ không đổi trong lần chạy; bảng băm như Thuật toán 06.6; các tập $S_1,\ldots,S_C$ hữu hạn, khác rỗng.

**Kết luận.** Thuật toán 06.6 dừng; tập $\mathcal C$ nó trả đúng bằng tập ứng viên của Định nghĩa 06.5; $\widehat R=\mathcal C\cap R_t$, và $\widehat R=R_t$ khi và chỉ khi $R_t\subseteq\mathcal C$.
:::

::: proof Chứng minh Mệnh đề 06.7
Bất biến của vòng theo $j$: sau lượt $j$,
$$
\mathcal C=\{(c,c'):c<c',\ \exists j'\le j:\ z_{j',c}=z_{j',c'}\}.
$$

**Khởi tạo.** Trước lượt đầu, $\mathcal C=\varnothing$, đúng là tập các cặp trùng ở một dải trong số không dải nào.

**Duy trì.** Ở lượt $j$, bước *lập khóa* tính đúng $(j,z_{j,c})$ từ các hàng của dải $j$. Bước *chèn thùng* nối $c$ vào danh sách của khóa này và không chạm danh sách nào khác, vì bảng so khóa đầy đủ; khi LẬP-THÙNG xong, danh sách của khóa $(j,z)$ là đúng $\{c:z_{j,c}=z\}$. Bước *phát cặp* đưa vào $\mathcal C$ đúng các cặp $c<c'$ chung một danh sách, tức các cặp có $z_{j,c}=z_{j,c'}$, và bước *khử lặp* giữ $\mathcal C$ là một tập. Sau lượt $j$, $\mathcal C$ là hợp của tập trước đó với tập cặp trùng ở dải $j$, nên bất biến đúng với $j$.

**Kết thúc.** Sau lượt $j=b$, bất biến cho đúng tập của Định nghĩa 06.5. Bước *xác minh* tính $\mathrm{SIM}$, xác định vì các tập khác rỗng, và giữ đúng các cặp đạt ngưỡng, nên $\widehat R=\mathcal C\cap R_t$. Mệnh đề 01.17(c) với $A=\mathcal C$ cho $\widehat R=R_t$ khi và chỉ khi $R_t\subseteq\mathcal C$. Thuật toán dừng theo mục Dừng của Thuật toán 06.6. $\square$
:::

Trên $\mathcal C$, kết quả chính xác, và mọi sai sót đến từ các cặp của $R_t$ nằm ngoài $\mathcal C$.

::: theorem Định lý 06.8 (Xác suất thành ứng viên)
**Giả thiết.** $\mathrm{SIG}$ như Định nghĩa 06.1, với $n=br$; cặp $(c,c')$ cố định có Jaccard $s$.

**Kết luận.**
$$
\Pr\bigl[(c,c')\in\mathcal C\bigr]=P_{b,r}(s)=1-(1-s^r)^b.
$$
:::

::: proof Chứng minh Định lý 06.8
**Một dải.** Theo Mệnh đề 06.4, hai cột trùng ở dải $j$ với xác suất $s^r$, nên không trùng với xác suất $1-s^r$.

**Mọi dải.** Các dải dùng các hoán vị rời nhau, nên $b$ biến cố "không trùng ở dải $j$" độc lập, và hai cột không trùng ở dải nào với xác suất $(1-s^r)^b$.

**Biến cố bù.** Theo Định nghĩa 06.5, $(c,c')\in\mathcal C$ khi và chỉ khi hai cột trùng ở ít nhất một dải, là biến cố bù của biến cố trên. Do đó $\Pr[(c,c')\in\mathcal C]=1-(1-s^r)^b$. $\square$
:::

Với một bộ hoán vị đã chọn, một cặp hoặc thuộc hoặc không thuộc $\mathcal C$; $P_{b,r}(s)$ là tỷ lệ các bộ hoán vị làm cặp thành ứng viên.

::: corollary Hệ quả 06.9 (Xác suất bỏ sót)
**Giả thiết.** Như Định lý 06.8; cặp $(c,c')\in R_t$, tức $s\ge t$.

**Kết luận.** Cặp bị bỏ sót, tức không thuộc $\widehat R$, với xác suất $(1-s^r)^b$.
:::

::: proof Chứng minh Hệ quả 06.9
Theo Mệnh đề 06.7, một cặp của $R_t$ thuộc $\widehat R$ khi và chỉ khi nó thuộc $\mathcal C$. Lấy biến cố bù trong Định lý 06.8. $\square$
:::

::: example Ví dụ 06.5 (Cặp $s=0{,}8$ qua 20 dải năm hàng)
**Dữ kiện.** $s=0{,}8$, $b=20$, $r=5$, $n=100$.

**Một dải.** $s^r=0{,}8^5=0{,}32768$; không trùng ở một dải: $1-0{,}32768=0{,}67232$.

**Mọi dải.** $(1-s^r)^b=0{,}67232^{20}\approx0{,}000356$.

**Biến cố bù.** $P_{20,5}(0{,}8)\approx1-0{,}000356=0{,}999644$.

Khoảng một trong $2\,800$ cặp có $s=0{,}8$ bị bỏ sót, vì $1/0{,}000356\approx2\,809$.
:::

<!-- note-topic-id: lec-06-topic-06 -->
### 2.4 Chi phí

::: proposition Mệnh đề 06.10 (Chi phí của PHÂN-DẢI-VÀ-XÁC-MINH)
**Giả thiết.** Như Thuật toán 06.6. Mô hình chi phí (Định nghĩa 01.7): đọc một giá trị chữ ký, một thao tác bảng băm trên khóa đã đọc, một lần chèn vào tập là một thao tác; một lần tính Jaccard tốn $T_J$. Kỳ vọng của thời gian lấy theo hàm băm của bảng, với $\mathrm{SIG}$ cố định.

**Kết luận.**

- (a) Gọi $\mathcal L_j$ là tập các danh sách của bảng dải $j$. Thời gian kỳ vọng là $O(nC+Q+KT_J)$, với
$$
Q=\sum_{j=1}^b\ \sum_{L\in\mathcal L_j}\binom{\lvert L\rvert}2,\qquad K=\lvert\mathcal C\rvert\le Q.
$$
- (b) Khi mọi cột trùng nhau ở mọi dải, $Q=b\binom C2$ và $K=\binom C2$.
- (c) Ngoài $\mathrm{SIG}$, bộ nhớ là $O(rC)$ cho bảng của một dải cộng $O(K)$ cho $\mathcal C$.
:::

::: proof Chứng minh Mệnh đề 06.10
(a) Bước *lập khóa* và *chèn thùng* chạy $bC$ lượt, mỗi lượt đọc $r$ giá trị và băm khóa dài $r$: tổng $O(brC)=O(nC)$ kỳ vọng. PHÁT-CẶP duyệt không quá $C$ danh sách ở mỗi dải: tổng $O(bC)\subseteq O(nC)$. Một danh sách $L$ sinh $\binom{\lvert L\rvert}2$ lượt *phát cặp*, mỗi lượt $O(1)$ kỳ vọng; cộng trên mọi danh sách của mọi dải được $Q$. Mỗi cặp của $\mathcal C$ được phát ít nhất một lần, nên $K\le Q$. Bước *xác minh* chạy $K$ lần, mỗi lần $T_J$.

(b) Mỗi dải có một danh sách gồm cả $C$ cột, sinh $\binom C2$ lượt phát; $b$ dải cho $Q=b\binom C2$, và mọi cặp là ứng viên.

(c) Bảng của dải $j$ có không quá $C$ khóa, mỗi khóa $r+1$ giá trị, và $C$ mã cột trong các danh sách: $O(rC)$. Bảng được bỏ trước dải $j+1$; $\mathcal C$ chứa $K$ cặp. $\square$
:::

Trường hợp (b) tốn hơn cả xét mọi cặp: phân dải chỉ có lợi khi phần lớn các cặp có $s$ nhỏ.

::: example Ví dụ 06.6 (Đếm công việc trên bốn tập đặc trưng)
**Dữ kiện.** Vết của Ví dụ 06.4: $C=4$, $b=2$, $r=2$.

**Lập khóa, chèn thùng.** $bC=2\cdot4=8$ lượt, mỗi lượt đọc $r=2$ giá trị: 16 lần đọc.

**Phát cặp.** Dải 1 có danh sách $\{1,4\}$, cho $\binom22=1$ lượt; dải 2 không có danh sách hai cột. $Q=1$, $K=1$.

**Xác minh.** Một lần tính Jaccard; thủ tục trộn trên $S_1$, $S_4$ tốn không quá $2+3=5$ phép so. Xét mọi cặp tốn sáu lần tính Jaccard.
:::

::: remark Nhận xét 06.11 (Trong thực hành)
Khi chữ ký lập bằng các hàm băm hàng affine của Bài 05 thay cho hoán vị, $P_{b,r}(s)$ của Định lý 06.8 chỉ là xấp xỉ: các hàm này không cho mọi hoán vị với xác suất bằng nhau (Nhận xét 05.28).
:::

::: exercise Bài tập 06.1 (Bốn dải một hàng)
Dùng chữ ký bốn hàng và các tập của Ví dụ 06.4, với $b=4$, $r=1$, $t=1/2$.

- (a) Lập thùng của từng dải; tính $Q$, $\mathcal C$, $K$ và $\widehat R$.
- (b) Một cách ước lượng lấy chi phí phát cặp bằng $K$. Chỉ ra chỗ sai trên dữ kiện này.
:::

::: hint
Dải $j$ chỉ gồm hàng $j$; khóa gồm $j$ và một giá trị. Một danh sách $L$ sinh $\binom{\lvert L\rvert}2$ lượt phát.
:::

::: solution
**Câu (a).** Dải 1, hàng $(1,3,0,1)$: thùng $1\!:\{1,4\}$, $3\!:\{2\}$, $0\!:\{3\}$; một lượt phát $(1,4)$. Dải 2, hàng $(0,2,0,0)$: thùng $0\!:\{1,3,4\}$; ba lượt $(1,3)$, $(1,4)$, $(3,4)$. Dải 3, hàng $(0,3,0,0)$: như dải 2, ba lượt. Dải 4, hàng $(3,0,1,0)$: thùng $0\!:\{2,4\}$; một lượt $(2,4)$. Do đó $Q=1+3+3+1=8$, $\mathcal C=\{(1,3),(1,4),(2,4),(3,4)\}$, $K=4$. Xác minh: Jaccard $1/4$, $2/3$, $1/3$, $1/5$, nên $\widehat R=\{(1,4)\}$.

**Câu (b).** Cặp $(1,4)$ được phát ba lần, $(1,3)$ và $(3,4)$ mỗi cặp hai lần; mỗi lượt phát là một thao tác trên tập. Công việc là $Q=8$, gấp đôi $K=4$.

**Kiểm tra lại.** Đếm theo cặp: $3+2+2+1=8$ lượt, khớp tổng $\sum\binom{\lvert L\rvert}2$ theo dải. So với Ví dụ 06.4 ($b=2$, $r=2$): cùng $\widehat R$ nhưng thêm ba ứng viên giả.
:::

::: exercise Bài tập 06.2 (Hai cấu hình trên bốn hàng)
Với $n=4$, xét cặp $S_1$, $S_3$ có $s=1/4$ và cặp $S_1$, $S_4$ có $s=2/3$.

- (a) Tính $P_{2,2}(s)$ và $P_{4,1}(s)$ tại hai giá trị $s$.
- (b) Đo mức tách hai cặp bằng hiệu $P(2/3)-P(1/4)$. Cấu hình nào tách hai cặp rõ hơn?
:::

::: hint
Tính $s^r$, rồi $1-s^r$, rồi lũy thừa $b$, rồi lấy phần bù.
:::

::: solution
**Câu (a).** $P_{2,2}(1/4)=1-(15/16)^2=1-225/256=31/256\approx0{,}121$; $P_{2,2}(2/3)=1-(5/9)^2=1-25/81=56/81\approx0{,}691$. $P_{4,1}(1/4)=1-(3/4)^4=1-81/256=175/256\approx0{,}684$; $P_{4,1}(2/3)=1-(1/3)^4=80/81\approx0{,}988$.

**Câu (b).** Với $(2,2)$, hiệu là $0{,}691-0{,}121=0{,}570$; với $(4,1)$, hiệu là $0{,}988-0{,}684=0{,}304$. Cấu hình $(2,2)$ tách hai cặp rõ hơn. Đổi lại, $(2,2)$ bỏ sót cặp $s=2/3$ với xác suất $25/81\approx0{,}309$, còn $(4,1)$ chỉ $1/81\approx0{,}012$.

**Kiểm tra lại.** Tính $P_{2,2}(2/3)$ bằng công thức hợp hai biến cố: $4/9+4/9-(4/9)^2=72/81-16/81=56/81$.
:::

**Câu hỏi tự kiểm tra.**

1. Mọi dải dùng chung một bảng và khóa bỏ chỉ số $j$. Với $C=2$, $b=2$, $r=1$, cột 1 là $(1,2)$, cột 2 là $(2,1)$, tìm $\mathcal C$ theo Định nghĩa 06.5 và tập cặp thuật toán phát.
2. Trong Ví dụ 06.4, bảng chỉ so mã băm của bộ và hai bộ $(1,0)$, $(3,2)$ của dải 1 có cùng mã. Thuật toán phát những cặp nào? Kết quả $\widehat R$ và Định lý 06.8 bị ảnh hưởng ra sao?
3. Một kho có $10\,000$ cặp với $s=0{,}8$, phân dải $(b,r)=(20,5)$. Tính kỳ vọng số cặp trong đó bị bỏ sót.

::: solution Lời giải câu hỏi tự kiểm tra
1. Hai cột khác nhau ở cả hai dải, nên $\mathcal C=\varnothing$. Khi khóa bỏ $j$, giá trị $1$ của cột 1 tại dải 1 và giá trị $1$ của cột 2 tại dải 2 rơi vào cùng thùng, nên cặp $(1,2)$ được phát.
2. Danh sách chung là $\{1,2,4\}$, nên thuật toán phát $(1,2)$, $(1,4)$, $(2,4)$. Bước xác minh loại $(1,2)$ và $(2,4)$ (Jaccard $0$ và $1/3$), nên $\widehat R$ không đổi; nhưng tập ứng viên lớn hơn tập của Định nghĩa 06.5, nên chi phí tăng và xác suất thành ứng viên không còn là $P_{b,r}(s)$.
3. Xác suất sót một cặp là $0{,}000356$ (Ví dụ 06.5); theo tính tuyến tính của kỳ vọng, kỳ vọng là $10\,000\cdot0{,}000356\approx3{,}56$ cặp.
:::

Một cấu hình $(b,r)$ cố định chỉ hợp với một vùng ngưỡng. Với $(20,5)$, $P_{20,5}(s)=1/2$ tại $s\approx0{,}5087$. Khi $t=0{,}3$, một cặp $s=0{,}3$ đạt ngưỡng lại vắng khỏi $\mathcal C$ với xác suất $0{,}9525$.

<!-- note-topic-id: lec-06-topic-07 -->
## 3. Chọn số dải và số hàng theo ngưỡng

Chữ ký 100 hàng cho chín cấu hình $(b,r)$ với $br=100$. Với ngưỡng $t=0{,}8$, cấu hình $(20,5)$ đưa một cặp $s=0{,}6$ vào $\mathcal C$ với xác suất $0{,}8019$, còn $(10,10)$ chỉ với xác suất $0{,}0588$. Cấu hình cần chọn là cấu hình có xác suất thành ứng viên chuyển từ gần 0 sang gần 1 quanh $t$.

### 3.1 Đường xác suất và ngưỡng một nửa

Đồ thị của $s\mapsto P_{b,r}(s)$ là **đường xác suất** (S-curve) của cấu hình $(b,r)$; khi $b,r\ge2$ nó có dáng chữ S.

::: example Ví dụ 06.7 (Hai cấu hình cùng 100 hàng)
**Dữ kiện.** $n=100$; hai cấu hình $(b,r)=(20,5)$ và $(10,10)$; ba giá trị $s$.

**Tính $P_{b,r}(s)=1-(1-s^r)^b$.**

| $s$ | $P_{20,5}(s)$ | $P_{10,10}(s)$ |
|---|---|---|
| $0{,}3$ | $0{,}047494$ | $0{,}000059$ |
| $0{,}5$ | $0{,}470051$ | $0{,}009723$ |
| $0{,}8$ | $0{,}999644$ | $0{,}678860$ |

**Đọc bảng.** Cấu hình $(10,10)$ gần như không cho cặp $s=0{,}3$ thành ứng viên, nhưng bỏ sót khoảng $32\%$ cặp $s=0{,}8$; cấu hình $(20,5)$ giữ gần hết cặp $s=0{,}8$ và cho khoảng $4{,}7\%$ cặp $s=0{,}3$ thành ứng viên.
:::

![Hai đường xác suất trên trục s từ 0 đến 1: đường của (20, 5) cắt mức 1/2 tại s ≈ 0,51, đường của (10, 10) dốc hơn và cắt mức 1/2 tại s ≈ 0,76.](img/lec-06/note-duong-xac-suat.svg)

Mỗi đường đi từ 0 tại $s=0$ lên 1 tại $s=1$; chỗ dốc nhất nằm quanh điểm đường cắt mức $1/2$. Tăng $r$ dời điểm đó sang phải; tăng $b$ dời nó sang trái.

::: proposition Mệnh đề 06.12 (Tính tăng và ngưỡng một nửa)
**Giả thiết.** $b,r$ là số nguyên dương.

**Kết luận.**

- (a) $P_{b,r}$ tăng ngặt trên $[0,1]$, với $P_{b,r}(0)=0$ và $P_{b,r}(1)=1$.
- (b) Phương trình $P_{b,r}(s)=1/2$ có nghiệm duy nhất, gọi là **ngưỡng một nửa**:
$$
s_{1/2}=\bigl(1-2^{-1/b}\bigr)^{1/r}.
$$
- (c) $s_{1/2}<(1/b)^{1/r}$.
:::

::: proof Chứng minh Mệnh đề 06.12
(a) Hàm $s\mapsto s^r$ tăng ngặt từ $0$ đến $1$ trên $[0,1]$, và $q\mapsto1-(1-q)^b$ tăng ngặt trên $[0,1]$; hợp của chúng tăng ngặt. Thay $s=0$ và $s=1$ được $1-1^b=0$ và $1-0^b=1$.

(b) Biến đổi tương đương:
$$
\begin{aligned}
1-(1-s^r)^b=\tfrac12&\iff(1-s^r)^b=2^{-1}\\
&\iff1-s^r=2^{-1/b}\\
&\iff s=\bigl(1-2^{-1/b}\bigr)^{1/r}.
\end{aligned}
$$
Theo (a), nghiệm này duy nhất.

(c) Theo bất đẳng thức Bernoulli, $(1+1/b)^b\ge1+b\cdot\tfrac1b=2$, nên $2^{1/b}\le1+1/b$ và $2^{-1/b}\ge b/(b+1)$. Vì $\frac b{b+1}-\bigl(1-\frac1b\bigr)=\frac1{b(b+1)}>0$, ta có $2^{-1/b}>1-1/b$, tức $1-2^{-1/b}<1/b$. Lấy căn bậc $r$, một hàm tăng, được $s_{1/2}<(1/b)^{1/r}$. $\square$
:::

Biểu thức $(1/b)^{1/r}$ là một xấp xỉ quen dùng của $s_{1/2}$. Với $(20,5)$: $s_{1/2}\approx0{,}5087$, còn $(1/20)^{1/5}\approx0{,}5493$, và tại $s=0{,}5493$ xác suất đã là $0{,}6415$. Với $(16,4)$: $0{,}4538$ so với $0{,}5$; với $(10,10)$: $0{,}7631$ so với $0{,}7943$.

<!-- note-topic-id: lec-06-topic-08 -->
### 3.2 Thuật toán chọn số dải

Với $n$ cố định, chỉ có hữu hạn cấu hình: $r$ chạy qua các ước của $n$ và $b=n/r$. Thuật toán duyệt mọi ước, tính $s_{1/2}$ của mỗi cấu hình và giữ cấu hình có $s_{1/2}$ gần $t$ nhất. Cách làm giống tìm phần tử nhỏ nhất của một dãy bằng một lượt duyệt, với phần tử là cấu hình và khóa so là $\lvert s_{1/2}-t\rvert$.

::: algorithm Thuật toán 06.13 (Chọn số dải: CHỌN-SỐ-DẢI)
**Đầu vào.** Số hàng $n\ge1$ của chữ ký; ngưỡng $t\in(0,1]$.

**Đầu ra.** Cặp $(b,r)$ với $br=n$ có $\lvert s_{1/2}-t\rvert$ nhỏ nhất; khi hòa, cặp có $r$ nhỏ hơn.

**Giả thiết.** Một phép lũy thừa số thực là một thao tác.

**Các bước.**

- CHỌN-SỐ-DẢI($n$, $t$):
  1. tốt nhất $\leftarrow$ chưa có; sai lệch $\leftarrow+\infty$.
  2. Với $r=1,\ldots,n$:
     - *duyệt ước:* nếu $r$ không chia hết $n$ thì chuyển sang $r$ kế tiếp; $b\leftarrow n/r$;
     - *tính ngưỡng:* $s_{1/2}\leftarrow$ NGƯỠNG-MỘT-NỬA($b$, $r$);
     - *giữ cấu hình gần nhất:* nếu $\lvert s_{1/2}-t\rvert<$ sai lệch thì tốt nhất $\leftarrow(b,r)$, sai lệch $\leftarrow\lvert s_{1/2}-t\rvert$.
  3. Trả tốt nhất.
- NGƯỠNG-MỘT-NỬA($b$, $r$):
  1. Trả $\bigl(1-2^{-1/b}\bigr)^{1/r}$.

**Dừng.** Vòng lặp chạy đúng $n$ lượt.

**Trường hợp biên.** Với $n=1$, chỉ có cấu hình $(1,1)$, với $s_{1/2}=1/2$. Với $n$ nguyên tố, chỉ có hai cấu hình $(n,1)$ và $(1,n)$.

**Chi phí.** Gọi $\nu(n)$ là số ước của $n$.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *duyệt ước* | $n$ | $O(1)$ | $O(n)$ |
| *tính ngưỡng*, *giữ cấu hình gần nhất* | $\nu(n)$ | $O(1)$ | $O(\nu(n))$ |
:::

Theo Mệnh đề 06.12(b), *tính ngưỡng* cho đúng nghiệm của $P_{b,r}(s)=1/2$; vòng lặp xét mọi ước, nên cấu hình trả về có sai lệch nhỏ nhất. Khi bỏ sót đắt hơn ứng viên giả, chỉ xét các cấu hình có $s_{1/2}\le t$: đường xác suất khi đó đã qua mức $1/2$ trước $t$.

::: example Ví dụ 06.8 (Chạy tay CHỌN-SỐ-DẢI với $n=12$, $t=0{,}5$)
**Duyệt ước, tính ngưỡng.** Mười hai có sáu ước; mỗi dòng là một lượt có ước. Cột $(1/b)^{1/r}$ ghi xấp xỉ để so.

| $r$ | $b$ | $s_{1/2}$ | $(1/b)^{1/r}$ | $\lvert s_{1/2}-t\rvert$ |
|---|---|---|---|---|
| 1 | 12 | $0{,}0561$ | $0{,}0833$ | $0{,}4439$ |
| 2 | 6 | $0{,}3303$ | $0{,}4082$ | $0{,}1697$ |
| 3 | 4 | $0{,}5419$ | $0{,}6300$ | $0{,}0419$ |
| 4 | 3 | $0{,}6739$ | $0{,}7598$ | $0{,}1739$ |
| 6 | 2 | $0{,}8149$ | $0{,}8909$ | $0{,}3149$ |
| 12 | 1 | $0{,}9439$ | $1{,}0000$ | $0{,}4439$ |

**Giữ cấu hình gần nhất.** Sai lệch giảm tới $0{,}0419$ ở $r=3$ rồi tăng; thuật toán trả $(b,r)=(4,3)$. Với cấu hình này, $P_{4,3}(0{,}3)\approx0{,}1037$ và $P_{4,3}(0{,}8)\approx0{,}9433$.

**So với xấp xỉ.** Theo cột $(1/b)^{1/r}$, cấu hình gần $0{,}5$ nhất là $(6,2)$ với $0{,}4082$; hai tiêu chí chọn hai cấu hình khác nhau trên cùng dữ kiện.
:::

Hàm `nguong_mot_nua` cài NGƯỠNG-MỘT-NỬA, `chon_so_dai` cài CHỌN-SỐ-DẢI; `duong_xac_suat` tính các điểm của đường xác suất để vẽ hay so cấu hình.

```python fold
def nguong_mot_nua(b, r):
    """NGƯỠNG-MỘT-NỬA: nghiệm s của P_{b,r}(s) = 1/2.

    P_{b,r}(s) = 1 - (1 - s**r)**b tăng ngặt trên [0, 1],
    nên nghiệm duy nhất là (1 - 2**(-1/b))**(1/r).
    """
    return (1.0 - 2.0 ** (-1.0 / b)) ** (1.0 / r)


def chon_so_dai(n, t):
    """CHỌN-SỐ-DẢI: cấu hình (b, r) với b * r = n có ngưỡng một nửa gần t nhất.

    Duyệt mọi ước r của n theo thứ tự tăng; khi hai cấu hình
    cách t bằng nhau, giữ cấu hình gặp trước (r nhỏ hơn).
    """
    tot_nhat, sai_lech = None, None
    for r in range(1, n + 1):
        if n % r != 0:                               # duyệt ước
            continue
        b = n // r
        u = nguong_mot_nua(b, r)                     # tính ngưỡng
        if sai_lech is None or abs(u - t) < sai_lech:
            tot_nhat, sai_lech = (b, r), abs(u - t)  # giữ cấu hình gần nhất
    return tot_nhat


def duong_xac_suat(b, r, cac_s):
    """Giá trị P_{b,r}(s) = 1 - (1 - s**r)**b tại từng s của cac_s."""
    return [1.0 - (1.0 - s ** r) ** b for s in cac_s]
```

Lời gọi `chon_so_dai(12, 0.5)` trả `(4, 3)`, `chon_so_dai(100, 0.5)` trả `(20, 5)`; `duong_xac_suat(20, 5, [0.3, 0.5, 0.8])` cho cột $P_{20,5}$ của Ví dụ 06.7.

<!-- note-topic-id: lec-06-topic-09 -->
### 3.3 Số ứng viên kỳ vọng

Chi phí của Mệnh đề 06.10 phụ thuộc $Q$ và $K$, hai đại lượng chỉ biết sau khi chạy. Kỳ vọng của chúng tính được từ Jaccard của các cặp.

::: proposition Mệnh đề 06.14 (Kỳ vọng của $K$ và $Q$)
**Giả thiết.** Như Định lý 06.8; $s_{cc'}$ là Jaccard của cặp $(c,c')$.

**Kết luận.**
$$
\mathbb E[K]=\sum_{c<c'}P_{b,r}(s_{cc'}),\qquad \mathbb E[Q]=b\sum_{c<c'}s_{cc'}^{\,r}.
$$
:::

::: proof Chứng minh Mệnh đề 06.14
$K=\sum_{c<c'}\mathbf 1[(c,c')\in\mathcal C]$; biến chỉ báo có kỳ vọng $P_{b,r}(s_{cc'})$ theo Định lý 06.8, và kỳ vọng của tổng bằng tổng các kỳ vọng. Ở dải $j$, cặp $(c,c')$ được phát đúng một lần khi hai cột trùng ở dải đó và không lần nào trong trường hợp ngược lại, nên $Q=\sum_{c<c'}\sum_{j=1}^b\mathbf 1[z_{j,c}=z_{j,c'}]$. Mỗi chỉ báo có kỳ vọng $s_{cc'}^{\,r}$ theo Mệnh đề 06.4; cộng lại được $b\sum_{c<c'}s_{cc'}^{\,r}$. $\square$
:::

::: example Ví dụ 06.9 (Kỳ vọng trên bốn tập đặc trưng)
**Dữ kiện.** Sáu cặp có Jaccard $0$, $1/4$, $2/3$, $0$, $1/3$, $1/5$ (Ví dụ 06.1).

**Cấu hình $(2,2)$.**
$$
\begin{aligned}
\mathbb E[Q]&=2\Bigl(\tfrac1{16}+\tfrac49+\tfrac19+\tfrac1{25}\Bigr)=\tfrac{2\,369}{1\,800}\approx1{,}3161,\\
\mathbb E[K]&=\tfrac{31}{256}+\tfrac{56}{81}+\tfrac{17}{81}+\tfrac{49}{625}\approx1{,}1007.
\end{aligned}
$$

**Cấu hình $(4,1)$.**
$$
\mathbb E[Q]=4\Bigl(\tfrac14+\tfrac23+\tfrac13+\tfrac15\Bigr)=\tfrac{29}5=5{,}8,
$$
và $\mathbb E[K]\approx3{,}0641$.

**So với vết.** Ví dụ 06.4 cho $K=1$, $Q=1$; Bài tập 06.1 cho $K=4$, $Q=8$. Các giá trị của một lần chạy dao động quanh kỳ vọng.
:::

Với kho lớn, công thức cho một cận. Xét kho một triệu tài liệu của Ví dụ 05.2 với $(b,r)=(20,5)$, và giả sử ngoài một số ít cặp gần, mọi cặp có $s\le0{,}1$. Theo Mệnh đề 06.12(a), xác suất để mỗi cặp như vậy là ứng viên không vượt
$$
P_{20,5}(0{,}1)=1-(1-10^{-5})^{20}\approx1{,}9998\cdot10^{-4},
$$
nên kỳ vọng số ứng viên giả không vượt $499\,999\,500\,000\cdot1{,}9998\cdot10^{-4}\approx10^8$. Với tài liệu $50\,000$ ký tự (Ví dụ 05.2), xác minh trên tập tốn tới $10^5$ phép so một cặp, nên $10^8$ cặp tốn khoảng $10^{13}$ nano giây, tức khoảng $2{,}8$ giờ, so với khoảng 579 ngày khi xác minh mọi cặp.

::: remark Nhận xét 06.15 (Trong thực hành)
Lọc ứng viên theo $\widehat s$ trước khi xác minh tốn $n$ phép so mỗi cặp thay cho $T_J$, nhưng thêm bỏ sót, vì $\widehat s$ có thể lệch xa $s$: trên hai hàng đầu của Ví dụ 06.4, $\widehat s(S_1,S_3)=1/2$ trong khi $s=1/4$, và độ lệch theo chiều ngược lại loại một cặp đạt ngưỡng.
:::

::: exercise Bài tập 06.3 (Hai cấu hình trăm hàng với ngưỡng $0{,}8$)
Với $n=100$ và $t=0{,}8$, so hai cấu hình $(20,5)$ và $(10,10)$.

- (a) Tính cho mỗi cấu hình xác suất bỏ sót cặp $s=0{,}8$ và xác suất cặp $s=0{,}3$ thành ứng viên.
- (b) Cấu hình nào hợp hơn khi xác minh rất đắt?
:::

::: hint
Bỏ sót là $(1-s^r)^b$ (Hệ quả 06.9); thành ứng viên là $1-(1-s^r)^b$.
:::

::: solution
**Câu (a).** $(20,5)$: bỏ sót $0{,}67232^{20}\approx0{,}000356$; cặp $s=0{,}3$ là ứng viên với xác suất $1-(1-0{,}00243)^{20}\approx0{,}047494$. $(10,10)$: $0{,}8^{10}\approx0{,}107374$, bỏ sót $(1-0{,}107374)^{10}\approx0{,}321140$; $0{,}3^{10}\approx5{,}9\cdot10^{-6}$, cho $P_{10,10}(0{,}3)\approx0{,}000059$.

**Câu (b).** $(10,10)$ giảm xác suất một cặp $s=0{,}3$ thành ứng viên khoảng 800 lần nhưng bỏ sót gần một phần ba số cặp $s=0{,}8$. Khi xác minh rất đắt và chấp nhận bỏ sót, $(10,10)$ hợp hơn; khi cần giữ cặp đúng, $(20,5)$ hợp hơn.

**Kiểm tra lại.** Xấp xỉ bậc nhất $P_{10,10}(0{,}3)\approx10\cdot0{,}3^{10}\approx5{,}9\cdot10^{-5}$ khớp $0{,}000059$; $1-P_{20,5}(0{,}8)=0{,}000356$ khớp bảng Ví dụ 06.7.
:::

::: exercise Bài tập 06.4 (Kho một triệu tài liệu với mười dải mười hàng)
Xét kho một triệu tài liệu với $(b,r)=(10,10)$, cùng giả định mọi cặp ngoài cặp gần có $s\le0{,}1$.

- (a) Lặp lại phép chặn số ứng viên giả.
- (b) Tính xác suất sót một cặp $s=0{,}8$ và so với cấu hình $(20,5)$.
:::

::: hint
Với $s^r$ rất nhỏ, $1-(1-s^r)^b\approx b\,s^r$.
:::

::: solution
**Câu (a).** $0{,}1^{10}=10^{-10}$; $P_{10,10}(0{,}1)=1-(1-10^{-10})^{10}\approx1{,}0\cdot10^{-9}$. Số ứng viên giả có kỳ vọng không vượt $499\,999\,500\,000\cdot10^{-9}\approx500$.

**Câu (b).** Bỏ sót cặp $s=0{,}8$: $0{,}321140$ (Bài tập 06.3), so với $0{,}000356$ của $(20,5)$. Cận trên của câu (a) giảm từ khoảng $10^8$ xuống khoảng 500, đổi lại gần một phần ba cặp $s=0{,}8$ bị bỏ sót.

**Kiểm tra lại.** Xấp xỉ bậc nhất $b\,s^r=10\cdot10^{-10}=10^{-9}$ khớp giá trị đã tính.
:::

**Câu hỏi tự kiểm tra.**

1. Với $n=12$, $t=0{,}5$, vì sao chọn theo $(1/b)^{1/r}$ cho $(6,2)$ thay cho $(4,3)$? Cấu hình $(6,2)$ có ngưỡng một nửa thật bằng bao nhiêu?
2. Với $n=100$, CHỌN-SỐ-DẢI trả cấu hình nào khi $t=0{,}8$? Các ước gần nhất cho $s_{1/2}$ là $0{,}5087$ ($r=5$), $0{,}7631$ ($r=10$), $0{,}9028$ ($r=20$).
3. Với cấu hình $(4,1)$ trên bốn tập đặc trưng, $\mathbb E[K]\approx3{,}06$ nhưng một lần chạy cho $K=4$. Giải thích vì sao hai số không mâu thuẫn.

::: solution Lời giải câu hỏi tự kiểm tra
1. Sai lệch theo xấp xỉ là $\lvert0{,}4082-0{,}5\rvert=0{,}0918$ cho $(6,2)$ và $\lvert0{,}6300-0{,}5\rvert=0{,}13$ cho $(4,3)$. Xấp xỉ lớn hơn $s_{1/2}$ (Mệnh đề 06.12(c)); ngưỡng một nửa thật của $(6,2)$ là $0{,}3303$, xa $0{,}5$ hơn $0{,}5419$ của $(4,3)$.
2. Sai lệch $0{,}2913$, $0{,}0369$, $0{,}1028$; thuật toán trả $(b,r)=(10,10)$.
3. Số ứng viên $K$ là biến ngẫu nhiên theo cách chọn hoán vị; $\mathbb E[K]$ là kỳ vọng theo cách chọn đó, còn một lần chạy ứng với một bộ hoán vị và có thể lệch khỏi kỳ vọng.
:::

Mọi kết quả của phân dải dựa trên một tính chất của MinHash: một hàng trùng với xác suất đúng bằng $s$. Hai véc-tơ của Ví dụ 06.2 có Jaccard của tập chỉ số bằng 1 dù góc giữa chúng là $38{,}05^\circ$; không hàng MinHash nào trên tập chỉ số phân biệt được hai véc-tơ ấy.

<!-- note-topic-id: lec-06-topic-10 -->
## 4. Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép

Trên véc-tơ bit năm chiều, một hàm đọc một tọa độ rút ngẫu nhiên cho hai véc-tơ khác nhau ở một vị trí trùng giá trị với xác suất $0{,}8$, và hai véc-tơ khác nhau ở ba vị trí trùng với xác suất $0{,}4$. Một hàm như vậy đưa cặp xa vào tập ứng viên với xác suất $0{,}4$ và bỏ sót cặp gần với xác suất $0{,}2$. Cần dùng nhiều hàm sao cho cặp gần trùng với xác suất gần 1 và cặp xa trùng với xác suất gần 0, với mọi độ đo có các hàm băm mà xác suất trùng giảm theo khoảng cách.

### 4.1 Bốn độ đo khoảng cách

::: definition Định nghĩa 06.16 (Khoảng cách $L_q$ và khoảng cách Euclid)
Với $x,y\in\mathbb R^D$ và $q\ge1$, **khoảng cách $L_q$** là
$$
\lVert x-y\rVert_q=\Bigl(\sum_{i=1}^D\lvert x_i-y_i\rvert^q\Bigr)^{1/q},
$$
và khoảng cách $L_\infty$ là
$$
\lVert x-y\rVert_\infty=\max_{1\le i\le D}\lvert x_i-y_i\rvert.
$$
Khoảng cách $\lVert x-y\rVert_2$ là **khoảng cách Euclid**; $\lVert x-y\rVert_1$ là tổng trị tuyệt đối các hiệu tọa độ. Với $q\ge1$ và với $q=\infty$, mỗi hàm thỏa bốn tiên đề của Định nghĩa 06.2; bất đẳng thức tam giác là bất đẳng thức Minkowski (MMDS, §3.5.2).
:::

::: example Ví dụ 06.10 (Ba khoảng cách $L_q$ trên hai điểm)
**Dữ kiện.** $x=(2,7)$, $y=(6,4)$; hiệu tọa độ có trị tuyệt đối $4$ và $3$.

**Tính.** $\lVert x-y\rVert_2=\sqrt{4^2+3^2}=5$; $\lVert x-y\rVert_1=4+3=7$; $\lVert x-y\rVert_\infty=\max(4,3)=4$.
:::

Điều kiện $q\ge1$ cần thiết. Với $q=1/2$ và ba điểm $(0,0)$, $(1,0)$, $(1,1)$, công thức cho $\bigl(1^{1/2}+1^{1/2}\bigr)^2=4$ giữa $(0,0)$ và $(1,1)$, lớn hơn tổng $1+1$ của hai cạnh qua $(1,0)$.

::: proposition Mệnh đề 06.17 (Khoảng cách Jaccard)
**Giả thiết.** Các tập con khác rỗng của một vũ trụ hữu hạn; $h_\pi$ là MinHash theo hoán vị $\pi$ chọn đều.

**Kết luận.** $d_J(S,T)=1-\mathrm{SIM}(S,T)$ thỏa Định nghĩa 06.2, và $d_J(S,T)=\Pr[h_\pi(S)\ne h_\pi(T)]$.
:::

::: proof Chứng minh Mệnh đề 06.17
Đẳng thức xác suất là biến cố bù của Định lý 05.16. Khoảng cách $d_J\ge0$ vì $\mathrm{SIM}\le1$; $d_J(S,T)=0$ khi và chỉ khi $\lvert S\cap T\rvert=\lvert S\cup T\rvert$, tức $S=T$; tính đối xứng có từ định nghĩa Jaccard. Với ba tập $S$, $T$, $U$: nếu $h_\pi(S)=h_\pi(T)$ và $h_\pi(T)=h_\pi(U)$ thì $h_\pi(S)=h_\pi(U)$, nên biến cố $h_\pi(S)\ne h_\pi(U)$ nằm trong hợp hai biến cố $h_\pi(S)\ne h_\pi(T)$ và $h_\pi(T)\ne h_\pi(U)$. Xác suất của hợp không quá tổng hai xác suất, nên $d_J(S,U)\le d_J(S,T)+d_J(T,U)$. $\square$
:::

::: definition Định nghĩa 06.18 (Khoảng cách góc)
Với $x,y\in\mathbb R^D$ khác $0$, **khoảng cách góc** (angular distance) là
$$
\theta(x,y)=\arccos\frac{x\cdot y}{\lVert x\rVert_2\lVert y\rVert_2}\in[0,\pi],
$$
đo bằng radian. Đại lượng $\cos\theta$ là **độ tương đồng cosin** (cosine similarity).
:::

Góc chỉ phụ thuộc hướng: $\theta(x,2x)=0$ dù $x\ne2x$. Coi hai véc-tơ cùng hướng là một điểm, $\theta$ là độ đo khoảng cách trên các hướng (MMDS, §3.5.4). Đại lượng $1-\cos\theta$ thì không: với ba hướng tạo góc $0$, $\pi/4$, $\pi/2$ so với một hướng gốc, $1-\cos(\pi/2)=1$, lớn hơn $2\bigl(1-\cos(\pi/4)\bigr)\approx0{,}586$.

::: example Ví dụ 06.11 (Góc giữa hai véc-tơ ba chiều)
**Dữ kiện.** $x=(1,2,-1)$, $y=(2,1,1)$.

**Tính.** $x\cdot y=2+2-1=3$; $\lVert x\rVert_2=\lVert y\rVert_2=\sqrt6$; $\cos\theta=3/6=1/2$, nên $\theta=\pi/3$, tức $60^\circ$.
:::

::: definition Định nghĩa 06.19 (Khoảng cách Hamming)
Với $x,y\in\{0,1\}^D$, **khoảng cách Hamming** $d_H(x,y)$ là số vị trí $i$ mà $x_i\ne y_i$.
:::

Hai véc-tơ $10101$ và $11110$ khác nhau ở các vị trí 2, 4, 5, nên $d_H=3$. Khoảng cách $d_H$ không âm vì là số đếm, bằng 0 khi và chỉ khi mọi vị trí trùng, và đối xứng vì $x_i\ne y_i$ tương đương $y_i\ne x_i$. Bất đẳng thức tam giác đúng vì mỗi vị trí mà $x_i\ne z_i$ có $x_i\ne y_i$ hoặc $y_i\ne z_i$.

<!-- note-topic-id: lec-06-topic-11 -->
### 4.2 Họ nhạy cảm

Theo Mệnh đề 06.17, xác suất hai tập có cùng MinHash giảm khi khoảng cách Jaccard tăng. Họ hàm băm có xác suất trùng giảm theo khoảng cách định nghĩa được cho mọi độ đo.

::: definition Định nghĩa 06.20 (Họ nhạy cảm cục bộ)
Cho tập điểm $X$ có độ đo $d$, một họ $\mathcal H$ các hàm trên $X$ cùng một cách rút ngẫu nhiên một hàm $h$ từ họ, và các số $d_1<d_2$, $p_1>p_2$. Họ $\mathcal H$ là **$(d_1,d_2,p_1,p_2)$-nhạy cảm** ($(d_1,d_2,p_1,p_2)$-sensitive) khi với mọi $x,y\in X$:

- nếu $d(x,y)\le d_1$ thì $\Pr_h[h(x)=h(y)]\ge p_1$;
- nếu $d(x,y)\ge d_2$ thì $\Pr_h[h(x)=h(y)]\le p_2$.
:::

Xác suất lấy theo cách rút $h$, với cặp cố định, và cùng một $h$ băm cả hai điểm.

![Trục khoảng cách chia ba miền: miền gần đến d1 có cận dưới p1, miền xa từ d2 có cận trên p2, miền giữa không có bảo đảm.](img/lec-06/mien-gan-xa.svg)

Hình đặt hai điều kiện lên trục khoảng cách: xác suất trùng ở miền gần không dưới $p_1$, ở miền xa không trên $p_2$. Họ chỉ gồm hàm hằng $h(x)=0$ cho $\Pr[h(x)=h(y)]=1$ với mọi cặp: điều kiện cặp gần đúng với $p_1=1$, nhưng điều kiện cặp xa sai với mọi $p_2<1$, nên họ này không nhạy cảm với bộ tham số nào.

::: corollary Hệ quả 06.21 (Họ MinHash)
**Giả thiết.** $0\le d_1<d_2\le1$; họ gồm các hàm $h_\pi$ với $\pi$ chọn đều; độ đo $d_J$.

**Kết luận.** Họ MinHash là $(d_1,d_2,1-d_1,1-d_2)$-nhạy cảm.
:::

::: proof Chứng minh Hệ quả 06.21
Theo Mệnh đề 06.17, $\Pr[h_\pi(S)=h_\pi(T)]=1-d_J(S,T)$. Nếu $d_J\le d_1$, xác suất không nhỏ hơn $1-d_1$; nếu $d_J\ge d_2$, xác suất không lớn hơn $1-d_2$. $\square$
:::

Với $d_1=0{,}3$ và $d_2=0{,}6$, họ MinHash là $(0{,}3;\,0{,}6;\,0{,}7;\,0{,}4)$-nhạy cảm, vì $p_1=1-0{,}3=0{,}7$ và $p_2=1-0{,}6=0{,}4$. Bộ tham số là cận, không phải xác suất của từng cặp: với $d_J=0{,}1$, xác suất có cùng MinHash là $0{,}9$, lớn hơn $p_1=0{,}7$.

<!-- note-topic-id: lec-06-topic-12 -->
### 4.3 Ghép đồng thời rồi ghép ít nhất một

Khoảng cách giữa $p_1=0{,}7$ và $p_2=0{,}4$ quá hẹp để tách cặp gần với cặp xa bằng một hàm. Phân dải tách hai xác suất cho MinHash; hai phép ghép sau tách $p_1$, $p_2$ cho một họ bất kỳ.

::: definition Định nghĩa 06.22 (Hai phép ghép)
Cho họ $\mathcal H$; các hàm $h_1,h_2,\ldots$ rút độc lập từ $\mathcal H$.

- **Phép ghép đồng thời** bậc $r$ (AND-construction) cho hàm $g=(h_1,\ldots,h_r)$: $g(x)=g(y)$ khi và chỉ khi $h_i(x)=h_i(y)$ với mọi $i\le r$.
- **Phép ghép ít nhất một** bậc $b$ (OR-construction) coi $x$, $y$ là trùng khi $h_i(x)=h_i(y)$ với ít nhất một $i\le b$.

Với phép ghép ít nhất một, biến cố $h(x)=h(y)$ của Định nghĩa 06.20 được thay bằng biến cố trùng ở ít nhất một hàm.
:::

Ghép đồng thời hạ mọi xác suất trùng và kéo $p_2$ về gần 0; ghép ít nhất một nâng mọi xác suất và kéo $p_1$ về gần 1. Ghép đồng thời một nhóm $r$ hàm thành một khóa, lặp lại với $b$ nhóm rút độc lập, rồi lấy cặp chung thùng ở ít nhất một nhóm: đó là Thuật toán 06.6 với một họ bất kỳ thay cho MinHash. Khác Thuật toán 06.6 ở hai chỗ: khóa của mỗi nhóm lấy từ $r$ hàm rút từ họ, và bước xác minh dùng điều kiện $d\le d_1$.

::: algorithm Thuật toán 06.23 (Tạo ứng viên theo họ: TẠO-ỨNG-VIÊN-THEO-HỌ)
**Đầu vào.** $C$ điểm $x_1,\ldots,x_C$; họ $\mathcal H$ cùng cách rút hàm; hai số nguyên dương $b$, $r$; độ đo $d$; ngưỡng $d_1$.

**Đầu ra.** Tập ứng viên $\mathcal C=\{(c,c'):c<c',\ \exists j\ \forall i\le r:\ h_{j,i}(x_c)=h_{j,i}(x_{c'})\}$ và $\widehat R=\{(c,c')\in\mathcal C:d(x_c,x_{c'})\le d_1\}$.

**Giả thiết.** Tính một hàm của họ tốn $T_h$; tính $d$ tốn $T_d$; bảng băm như Thuật toán 06.6.

**Các bước.**

- TẠO-ỨNG-VIÊN-THEO-HỌ($x_1,\ldots,x_C$, $\mathcal H$, $b$, $r$, $d$, $d_1$):
  1. $F\leftarrow$ RÚT-HÀM($\mathcal H$, $b$, $r$); $\mathcal C\leftarrow$ tập rỗng.
  2. Với mỗi nhóm $j=1,\ldots,b$: $B\leftarrow$ bảng băm rỗng; với $c=1,\ldots,C$: $k\leftarrow$ KHÓA-HỌ($x_c$, $j$, $F$), *chèn thùng:* nếu $k$ chưa có trong $B$ thì $B[k]\leftarrow$ danh sách rỗng, rồi nối $c$ vào cuối $B[k]$; gọi PHÁT-CẶP($B$, $\mathcal C$).
  3. Trả $\mathcal C$ và XÁC-MINH trên $\mathcal C$ với điều kiện $d(x_c,x_{c'})\le d_1$.
- RÚT-HÀM($\mathcal H$, $b$, $r$):
  1. *rút hàm:* với $j=1,\ldots,b$ và $i=1,\ldots,r$, rút $h_{j,i}$ từ $\mathcal H$, độc lập; trả bảng $F=(h_{j,i})$, nhóm $j$ gồm $h_{j,1},\ldots,h_{j,r}$.
- KHÓA-HỌ($x$, $j$, $F$):
  1. *lập khóa:* trả $(j,h_{j,1}(x),\ldots,h_{j,r}(x))$.

PHÁT-CẶP (*phát cặp*, *khử lặp*) và XÁC-MINH (*xác minh*) như Thuật toán 06.6.

**Dừng.** Các vòng lặp hữu hạn như Thuật toán 06.6.

**Trường hợp biên.** Khi mọi thùng của mọi nhóm có ít hơn hai điểm, $\mathcal C=\widehat R=\varnothing$. Với $r=1$, thuật toán chỉ còn phép ghép ít nhất một, như các lớp LSH của Spark (Nhận xét 06.26).

**Chi phí.** $Q$, $K$ như Mệnh đề 06.10.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *rút hàm* | $br$ | $O(1)$ cộng chi phí sinh tham số | $O(br)$ cộng $br$ lần sinh tham số; $O(brD)$ khi mỗi hàm có $D$ tham số |
| *lập khóa*, *chèn thùng* | $bC$ | $rT_h$ cộng $O(r)$ kỳ vọng | $O(brC\,T_h)$ |
| *phát cặp*, *khử lặp* | $Q$ | $O(1)$ kỳ vọng | $O(Q)$ |
| *xác minh* | $K$ | $T_d$ | $KT_d$ |
:::

Các hàm được rút một lần và dùng chung cho mọi điểm; hai điểm băm bằng hai hàm khác nhau thì xác suất trùng không còn theo Định nghĩa 06.20.

::: example Ví dụ 06.12 (Chạy tay TẠO-ỨNG-VIÊN-THEO-HỌ trên bốn véc-tơ bit)
**Dữ kiện.** Bốn véc-tơ bit năm chiều $x_1=10101$, $x_2=11110$, $x_3=10100$, $x_4=00101$; độ đo $d_H$, ngưỡng $d_1=1$; $b=2$, $r=2$. Họ gồm năm hàm, hàm thứ $i$ trả tọa độ thứ $i$ của véc-tơ; mỗi lần rút chọn đều một hàm.

**Rút hàm.** RÚT-HÀM trả nhóm 1 gồm hai hàm tọa độ 1 và 3, nhóm 2 gồm hai hàm tọa độ 2 và 5.

**Lập khóa, chèn thùng.** Mỗi dòng là một lượt của vòng theo $c$.

| Nhóm $j$ | Điểm $c$ | Khóa | Thùng của nhóm sau lượt |
|---|---|---|---|
| 1 | 1 | $(1,1,1)$ | $(1,1,1)\!:\{1\}$ |
| 1 | 2 | $(1,1,1)$ | $(1,1,1)\!:\{1,2\}$ |
| 1 | 3 | $(1,1,1)$ | $(1,1,1)\!:\{1,2,3\}$ |
| 1 | 4 | $(1,0,1)$ | thêm $(1,0,1)\!:\{4\}$ |
| 2 | 1 | $(2,0,1)$ | $(2,0,1)\!:\{1\}$ |
| 2 | 2 | $(2,1,0)$ | thêm $(2,1,0)\!:\{2\}$ |
| 2 | 3 | $(2,0,0)$ | thêm $(2,0,0)\!:\{3\}$ |
| 2 | 4 | $(2,0,1)$ | $(2,0,1)\!:\{1,4\}$ |

**Phát cặp, khử lặp.** Danh sách $\{1,2,3\}$ của nhóm 1 cho ba lượt $(1,2)$, $(1,3)$, $(2,3)$; danh sách $\{1,4\}$ của nhóm 2 cho một lượt $(1,4)$. Do đó $Q=4$, $\mathcal C=\{(1,2),(1,3),(2,3),(1,4)\}$, $K=4$.

**Xác minh.** $d_H(x_1,x_2)=3$, $d_H(x_1,x_3)=1$, $d_H(x_2,x_3)=2$, $d_H(x_1,x_4)=1$, nên $\widehat R=\{(1,3),(1,4)\}$. Hai cặp ngoài $\mathcal C$ là $(2,4)$ với $d_H=4$ và $(3,4)$ với $d_H=2$, nên không cặp nào có $d_H\le1$ bị bỏ sót.
:::

::: proof Chứng minh tính đúng của Thuật toán 06.23
Bảng $F$ được rút một lần trước vòng theo $j$ và không đổi trong lần chạy, nên mỗi điểm có đúng một khóa ở mỗi nhóm. Chứng minh Mệnh đề 06.7 áp nguyên văn với KHÓA-HỌ thay cho KHÓA-DẢI: sau lượt $j$, $\mathcal C$ là tập các cặp $c<c'$ có cùng khóa ở một nhóm $j'\le j$. Hai điểm có cùng khóa $(j,h_{j,1}(x),\ldots,h_{j,r}(x))$ khi và chỉ khi $h_{j,i}(x_c)=h_{j,i}(x_{c'})$ với mọi $i\le r$, nên sau lượt $j=b$, $\mathcal C$ bằng tập ở mục Đầu ra. Bước *xác minh* giữ đúng các cặp của $\mathcal C$ có $d\le d_1$. $\square$
:::

Hàm `rut_ham` cài RÚT-HÀM và `khoa_ho` cài KHÓA-HỌ. Một họ được truyền vào dưới dạng hàm `rut()` không đối số: mỗi lần gọi trả một hàm mới của họ với tham số ngẫu nhiên riêng.

```python fold
def rut_ham(rut, b, r):
    """RÚT-HÀM: bảng F gồm b nhóm, mỗi nhóm r hàm rút độc lập từ họ.

    rut(): mỗi lần gọi trả một hàm mới của họ (với tham số ngẫu nhiên
    riêng, như một hoán vị hay một pháp tuyến). F được rút một lần
    và dùng chung cho mọi điểm.
    """
    F = []
    for j in range(b):
        F.append([rut() for i in range(r)])          # rút hàm
    return F


def khoa_ho(x, j, F):
    """KHÓA-HỌ: khóa (j, h_{j,1}(x), ..., h_{j,r}(x)) của điểm x ở nhóm j.

    Hai điểm cùng khóa khi và chỉ khi trùng ở cả r hàm của nhóm j:
    đây là phép ghép đồng thời bậc r.
    """
    return (j,) + tuple(h(x) for h in F[j])          # lập khóa
```

Hàm `tao_ung_vien_theo_ho` cài TẠO-ỨNG-VIÊN-THEO-HỌ và dùng lại `phat_cap` của Mục 2.2.

```python fold
def tao_ung_vien_theo_ho(X, rut, b, r, d, d1):
    """TẠO-ỨNG-VIÊN-THEO-HỌ: trả (tập ứng viên, tập kết quả, Q).

    X: danh sách C điểm; d: hàm khoảng cách; d1: ngưỡng gần.
    Thân vòng theo c là LẬP-THÙNG với KHÓA-HỌ thay cho KHÓA-DẢI;
    hợp ứng viên qua các nhóm là phép ghép ít nhất một bậc b.
    """
    F = rut_ham(rut, b, r)
    ung_vien, Q = set(), 0
    for j in range(b):
        B = {}
        for c in range(len(X)):
            k = khoa_ho(X[c], j, F)
            B.setdefault(k, []).append(c)            # chèn thùng
        Q += phat_cap(B, ung_vien)                   # phát cặp, khử lặp
    R_mu = {(c, c2) for (c, c2) in ung_vien
            if d(X[c], X[c2]) <= d1}                 # xác minh
    return ung_vien, R_mu, Q
```

::: example Ví dụ 06.13 (Hai thứ tự ghép trên mười sáu hàm)
**Dữ kiện.** Mười sáu hàm chia bốn nhóm bốn hàm. Với một cặp, ô $(j,i)$ ghi 1 khi cặp trùng ở hàm $i$ của nhóm $j$.

| Nhóm | Cặp A | Cặp B |
|---|---|---|
| 1 | 1111 | 1100 |
| 2 | 0000 | 0011 |
| 3 | 1010 | 1010 |
| 4 | 0110 | 0101 |

**Quyết định.** Thứ tự thứ nhất, ghép đồng thời trong nhóm và ghép ít nhất một giữa các nhóm, nhận cặp khi có một nhóm toàn số 1: nhận A (nhóm 1), loại B. Thứ tự thứ hai, ghép ít nhất một trong nhóm và ghép đồng thời giữa các nhóm, nhận cặp khi mọi nhóm có ít nhất một số 1: loại A (nhóm 2), nhận B.

**Xác suất.** Mỗi hàm trùng với xác suất $p$, độc lập.

| Bước | $p=0{,}8$ | $p=0{,}4$ |
|---|---|---|
| đồng thời 4: $p^4$ | $0{,}4096$ | $0{,}0256$ |
| rồi ít nhất một 4: $1-(1-p^4)^4$ | $0{,}8785$ | $0{,}0985$ |
| ít nhất một 4: $1-(1-p)^4$ | $0{,}9984$ | $0{,}8704$ |
| rồi đồng thời 4: $\bigl(1-(1-p)^4\bigr)^4$ | $0{,}9936$ | $0{,}5740$ |

Với họ MinHash $(0{,}2;\,0{,}6;\,0{,}8;\,0{,}4)$, thứ tự thứ nhất cho $(0{,}2;\,0{,}6;\,0{,}8785;\,0{,}0985)$, thứ tự thứ hai cho $(0{,}2;\,0{,}6;\,0{,}9936;\,0{,}5740)$.
:::

![Mười sáu hàm xếp thành bốn nhóm: bên trái mỗi nhóm ghép đồng thời thành một khóa rồi các nhóm ghép ít nhất một; bên phải mỗi nhóm ghép ít nhất một rồi các nhóm ghép đồng thời.](img/lec-06/note-ghep-dong-thoi-it-nhat-mot.svg)

Hình đặt hai thứ tự cạnh nhau: bên trái, mỗi nhóm thành một khóa và một khóa trùng là đủ; bên phải, mỗi nhóm cần ít nhất một hàm trùng và mọi nhóm phải đạt. Thứ tự thứ hai không cài được bằng một bảng thùng, vì quan hệ "có một hàm của nhóm cho cùng giá trị" không bắc cầu; nó được cài bằng giao các tập ứng viên của từng nhóm.

Hai hàm `ghep_dong_thoi`, `ghep_it_nhat_mot` tính xác suất trùng sau mỗi phép ghép.

```python fold
def ghep_dong_thoi(p, r):
    """Xác suất trùng sau phép ghép đồng thời bậc r: p**r."""
    return p ** r


def ghep_it_nhat_mot(p, b):
    """Xác suất trùng sau phép ghép ít nhất một bậc b: 1 - (1 - p)**b."""
    return 1.0 - (1.0 - p) ** b
```


Lời gọi `ghep_it_nhat_mot(ghep_dong_thoi(0.8, 4), 4)` trả khoảng `0.8785` và `ghep_dong_thoi(ghep_it_nhat_mot(0.8, 4), 4)` trả khoảng `0.9936`, hai số của Ví dụ 06.13.

<!-- note-topic-id: lec-06-topic-13 -->
### 4.4 Bộ tham số sau phép ghép

::: proposition Mệnh đề 06.24 (Bộ tham số sau phép ghép)
**Giả thiết.** $\mathcal H$ là $(d_1,d_2,p_1,p_2)$-nhạy cảm; các hàm của phép ghép rút độc lập từ $\mathcal H$.

**Kết luận.**

- (a) Phép ghép đồng thời bậc $r$ cho họ $(d_1,d_2,p_1^r,p_2^r)$-nhạy cảm.
- (b) Ghép ít nhất một với $b$ hàm cho họ $\bigl(d_1,d_2,1-(1-p_1)^b,1-(1-p_2)^b\bigr)$-nhạy cảm.
:::

::: proof Chứng minh Mệnh đề 06.24
Cố định cặp $(x,y)$ và gọi $p=\Pr_h[h(x)=h(y)]$.

**Ghép đồng thời.** Các hàm độc lập, nên $\Pr[g(x)=g(y)]=p^r$. Hàm $p\mapsto p^r$ tăng trên $[0,1]$: nếu $d(x,y)\le d_1$ thì $p\ge p_1$ và $p^r\ge p_1^r$; nếu $d(x,y)\ge d_2$ thì $p\le p_2$ và $p^r\le p_2^r$.

**Ghép ít nhất một.** Không hàm nào cho cùng giá trị với xác suất $(1-p)^b$; lấy phần bù được $1-(1-p)^b$. Hàm $p\mapsto1-(1-p)^b$ tăng trên $[0,1]$, nên hai cận đi qua như trên. $\square$
:::

::: remark Nhận xét 06.25 (Phân dải là trường hợp riêng; ghép tầng)
- Phân dải là ghép đồng thời bậc $r$ rồi ghép ít nhất một bậc $b$ trên họ MinHash: Định lý 06.8 là Mệnh đề 06.24(a) rồi (b) cho một cặp với $p=s$.
- Áp thứ tự thứ nhất của Ví dụ 06.13, rồi áp thứ tự thứ hai lên kết quả, dùng $256$ hàm và biến họ $(0{,}2;\,0{,}8;\,0{,}8;\,0{,}2)$ thành $(0{,}2;\,0{,}8;\,0{,}9991285;\,4{,}1\cdot10^{-7})$.
:::

::: remark Nhận xét 06.26 (Trong thực hành)
Các lớp LSH của Spark MLlib chỉ có phép ghép ít nhất một: tham số `numHashTables` là $b$ và mỗi bảng dùng một hàm, tức $r=1$ (Apache Spark, "Locality Sensitive Hashing"). Khi đó $p_2$ chỉ tăng theo $b$.
:::

::: exercise Bài tập 06.5 (Ba độ đo trên véc-tơ bit)
Cho $x=(1,0,1)$, $y=(1,1,0)$, $z=(1,0,0)$.

- (a) Tính $d_H(x,y)$ và $d_H(y,z)$.
- (b) Coi các véc-tơ là véc-tơ số; tính $\theta(x,y)$ và $\theta(y,z)$.
- (c) So thứ tự mà hai độ đo xếp cho cặp $(x,y)$ và cặp $(y,z)$.
:::

::: hint
$\cos\theta=x\cdot y/(\lVert x\rVert_2\lVert y\rVert_2)$; $\cos(\pi/3)=1/2$, $\cos(\pi/4)=1/\sqrt2$.
:::

::: solution
**Câu (a).** $x$, $y$ khác ở vị trí 2, 3: $d_H(x,y)=2$. $y$, $z$ khác ở vị trí 2: $d_H(y,z)=1$.

**Câu (b).** $x\cdot y=1$, $\lVert x\rVert_2=\lVert y\rVert_2=\sqrt2$, $\cos\theta=1/2$, $\theta(x,y)=\pi/3=60^\circ$. $y\cdot z=1$, $\lVert z\rVert_2=1$, $\cos\theta=1/\sqrt2$, $\theta(y,z)=\pi/4=45^\circ$.

**Câu (c).** Cả hai độ đo xếp $(y,z)$ gần hơn $(x,y)$: $1<2$ và $45^\circ<60^\circ$.

**Kiểm tra lại.** Định lý cosin cho $(x,y)$: $\lVert x-y\rVert_2^2=2+2-2\cdot2\cdot\tfrac12=2$, khớp $x-y=(0,-1,1)$.
:::

::: exercise Bài tập 06.6 (Họ MinHash $(0{,}3;\,0{,}6;\,0{,}7;\,0{,}4)$)
- (a) Với cặp có $d_J=0{,}2$, $0{,}5$, $0{,}8$, Định nghĩa 06.20 cho cận gì về xác suất trùng?
- (b) Tính bộ tham số khi $r=2$, $b=2$ trong Thuật toán 06.23.
:::

::: hint
Câu (b): áp Mệnh đề 06.24(a) rồi (b) cho từng cận.
:::

::: solution
**Câu (a).** $0{,}2\le0{,}3$: xác suất ít nhất $0{,}7$. $0{,}5$ nằm giữa hai ngưỡng: định nghĩa không cho cận. $0{,}8\ge0{,}6$: xác suất nhiều nhất $0{,}4$.

**Câu (b).** $p_1$: $0{,}7^2=0{,}49$, $1-(1-0{,}49)^2=1-0{,}2601=0{,}7399$. $p_2$: $0{,}4^2=0{,}16$, $1-(1-0{,}16)^2=1-0{,}7056=0{,}2944$. Họ mới là $(0{,}3;\,0{,}6;\,0{,}7399;\,0{,}2944)$.

**Kiểm tra lại.** Cặp có $d_J=0{,}2$ trùng một hàm với xác suất đúng $0{,}8$, nên sau ghép là $1-(1-0{,}64)^2=0{,}8704\ge0{,}7399$, khớp cận gần.
:::

**Câu hỏi tự kiểm tra.**

1. Ba điểm $x$, $y$, $z$ với $h_1(x)=h_1(y)$, $h_2(y)=h_2(z)$ và $x$, $z$ khác nhau ở cả hai hàm. Vì sao không thể đặt "trùng ở ít nhất một trong $h_1$, $h_2$" làm khóa của một bảng thùng?
2. Với $p_2=0{,}4$ và chỉ ghép ít nhất một với $b=4$ hàm như trong Spark, $p_2$ mới bằng bao nhiêu?
3. Chỉ ra chỗ sai của phát biểu: "với họ MinHash, mọi cặp có $d_J\le0{,}3$ có cùng MinHash với xác suất đúng bằng $0{,}7$".

::: solution Lời giải câu hỏi tự kiểm tra
1. Nếu ba điểm chung một thùng thì $(x,z)$ cũng là ứng viên, dù $x$, $z$ không trùng ở hàm nào. Quan hệ này không bắc cầu, nên không chia được các điểm thành thùng.
2. $1-(1-0{,}4)^4=1-0{,}1296=0{,}8704$: phép ghép ít nhất một làm $p_2$ tăng.
3. Số $0{,}7$ là cận dưới, không phải giá trị chung: với $d_J=0{,}1$, xác suất là $0{,}9$.
:::

Thuật toán 06.23 và Mệnh đề 06.24 nhận một họ nhạy cảm làm đầu vào. Hệ quả 06.21 cho bộ tham số của họ MinHash theo $d_J$; khoảng cách Hamming, góc và Euclid của Mục 4.1 chưa có họ nào.

<!-- note-topic-id: lec-06-topic-14 -->
## 5. Họ hàm băm cho khoảng cách Hamming, góc và Euclid

Hai véc-tơ $(3,4,5,6)$ và $(4,3,2,1)$ tạo góc $38{,}05^\circ$ và cách nhau $6$ theo Euclid. Cần một hàm băm cho hai véc-tơ cùng giá trị với xác suất tính được từ góc hay từ khoảng cách Euclid.

### 5.1 Họ chọn tọa độ

::: example Ví dụ 06.14 (Hai véc-tơ bit theo từng vị trí)
**Dữ kiện.** $x=10101$, $y=11110$, $D=5$; chọn đều một vị trí $i$ và so $x_i$ với $y_i$.

**Đếm vị trí.** Hai véc-tơ trùng ở vị trí 1, 3 và khác ở vị trí 2, 4, 5. Xác suất trùng là $2/5=1-3/5=1-d_H(x,y)/D$.
:::

::: definition Định nghĩa 06.27 (Họ chọn tọa độ)
Trên $\{0,1\}^D$, **họ chọn tọa độ** (bit-sampling family) gồm $D$ hàm $f_i(x)=x_i$, $i=1,\ldots,D$; rút một hàm là chọn $i$ đều trên $\{1,\ldots,D\}$.
:::

::: proposition Mệnh đề 06.28 (Xác suất trùng của họ chọn tọa độ)
**Giả thiết.** $x,y\in\{0,1\}^D$; $i$ chọn đều; $0\le d_1<d_2\le D$.

**Kết luận.** $\Pr_i[f_i(x)=f_i(y)]=1-d_H(x,y)/D$, nên họ là $(d_1,d_2,1-d_1/D,1-d_2/D)$-nhạy cảm theo $d_H$.
:::

::: proof Chứng minh Mệnh đề 06.28
Có $D-d_H(x,y)$ vị trí mà $x_i=y_i$, mỗi vị trí được chọn với xác suất $1/D$. Hàm $d_H\mapsto1-d_H/D$ giảm, nên $d_H\le d_1$ cho xác suất ít nhất $1-d_1/D$ và $d_H\ge d_2$ cho xác suất nhiều nhất $1-d_2/D$. $\square$
:::

Ví dụ 06.14 là Mệnh đề 06.28 với $D=5$ và $d_H=3$. Họ chỉ có $D$ hàm khác nhau, nên các lần rút độc lập của Mệnh đề 06.24 phải có hoàn lại: hai hàm của một khóa có thể là cùng một tọa độ. Họ chỉ áp dụng cho véc-tơ bit; với véc-tơ số, hai tọa độ $3$ và $4$ khác nhau như hai tọa độ $3$ và $300$.

Hàm `ho_chon_toa_do` rút một hàm của họ. Tham số `rut` của `tao_ung_vien_theo_ho` không có đối số, nên họ được truyền qua hàm bọc: với bốn véc-tơ của Ví dụ 06.12 trong danh sách `X`, `dH` là khoảng cách Hamming và `rng = random.Random(1)`, lời gọi là `tao_ung_vien_theo_ho(X, lambda: ho_chon_toa_do(5, rng), 2, 2, dH, 1)`.

```python fold
def ho_chon_toa_do(D, rng):
    """Rút một hàm f_i(x) = x[i] của họ chọn tọa độ; i đều trên 0..D-1.

    Mỗi lần gọi rút i độc lập, có hoàn lại, nên hai lần rút
    có thể cho cùng một tọa độ.
    """
    i = rng.randrange(D)
    return lambda x: x[i]
```

<!-- note-topic-id: lec-06-topic-15 -->
### 5.2 Siêu phẳng ngẫu nhiên và chữ ký dấu

Một siêu phẳng qua gốc chia không gian làm hai nửa. Hai véc-tơ có góc nhỏ ít khi bị một siêu phẳng ngẫu nhiên tách ra; hai véc-tơ có góc gần $\pi$ hầu như luôn bị tách.

::: definition Định nghĩa 06.29 (Hàm dấu và họ siêu phẳng ngẫu nhiên)
Với pháp tuyến $v\in\mathbb R^D$, **hàm dấu** là
$$
h_v(x)=\operatorname{sign}(v\cdot x)=\begin{cases}+1,& v\cdot x\ge0,\\-1,& v\cdot x<0.\end{cases}
$$
**Họ siêu phẳng ngẫu nhiên** (random hyperplane) gồm các hàm $h_v$ với $v$ rút theo một phân phối **đẳng hướng** (isotropic): $\Pr[v=0]=0$ và hướng $v/\lVert v\rVert_2$ phân phối đều trên mặt cầu đơn vị; ví dụ, $D$ tọa độ của $v$ là các biến chuẩn tắc độc lập (Blum, Hopcroft và Kannan 2020, §2.5).
:::

![Mặt phân chia v · x = 0 nằm ngang, pháp tuyến v vuông góc với nó và chỉ vào nửa có dấu dương.](img/lec-06/phap-tuyen-dau.svg)

Hình vẽ một hàm dấu: mọi $x$ ở nửa mà $v$ chỉ vào có $h_v(x)=+1$, mọi $x$ ở nửa kia có $h_v(x)=-1$.

::: theorem Định lý 06.30 (Xác suất cùng dấu)
**Giả thiết.** $x,y\in\mathbb R^D$ khác $0$ tạo góc $\theta\in[0,\pi]$ (radian); $v$ đẳng hướng, dùng chung cho $x$ và $y$.

**Kết luận.** $\Pr_v[h_v(x)=h_v(y)]=1-\theta/\pi$. Do đó, với $0\le d_1<d_2\le\pi$, họ siêu phẳng ngẫu nhiên là $(d_1,d_2,1-d_1/\pi,1-d_2/\pi)$-nhạy cảm theo khoảng cách góc.
:::

![Đường tròn với hai mũi tên x và y tạo góc θ; hai miền hướng pháp tuyến đối nhau làm khác dấu, mỗi miền có góc θ.](img/lec-06/goc-tach-sieu-phang.svg)

Hình vẽ mặt phẳng chứa $x$, $y$: hai miền tô là các hướng pháp tuyến làm $x$, $y$ khác dấu, tổng số đo $2\theta$ trên cả vòng $2\pi$. Với $\theta=\pi/3$ của Ví dụ 06.11, xác suất cùng dấu là $2/3$.

::: proof Chứng minh Định lý 06.30
Dấu của $v\cdot x$ không đổi khi nhân $v$ với một số dương, nên chỉ hướng của $v$ có vai trò. Nếu $\theta=0$ thì $y=\lambda x$ với $\lambda>0$, hai tích cùng dấu, xác suất bằng $1$. Nếu $\theta=\pi$ thì $y=-\lambda x$; hai tích trái dấu trừ khi $v\cdot x=0$, biến cố có xác suất $0$; xác suất cùng dấu bằng $0$. Xét $0<\theta<\pi$.

**Chiếu về mặt phẳng.** $x$ và $y$ không cùng phương nên sinh một mặt phẳng $\Pi$. Viết $v=v_\Pi+v_\perp$ với $v_\Pi\in\Pi$ và $v_\perp$ vuông góc với $\Pi$. Vì $x,y\in\Pi$, $v\cdot x=v_\Pi\cdot x$ và $v\cdot y=v_\Pi\cdot y$: chỉ hình chiếu $v_\Pi$ quyết định hai dấu.

**Hướng đều.** Một phép quay trong $\Pi$, giữ nguyên phần vuông góc với $\Pi$, là một phép quay của $\mathbb R^D$, nên không đổi phân phối đều của hướng $v$. Do đó hướng của $v_\Pi$ không đổi phân phối qua mọi phép quay trong $\Pi$, tức đều trên đường tròn đơn vị của $\Pi$; biến cố $v_\Pi=0$ có xác suất $0$.

**Đếm góc.** Trong $\Pi$, dấu của $v_\Pi\cdot x$ đổi khi hướng của $v_\Pi$ đi qua đường thẳng vuông góc với $x$; tương tự với $y$. Quay $x$ và $y$ cùng một góc vuông được hai đường vuông góc ấy, nên góc giữa hai đường vẫn là $\theta$. Hai dấu khác nhau đúng khi hướng của $v_\Pi$ nằm giữa hai đường vuông góc ấy, gồm hai cung đối nhau, mỗi cung số đo $\theta$. Hướng đều trên đường tròn, nên
$$
\Pr[h_v(x)\ne h_v(y)]=\frac{2\theta}{2\pi}=\frac\theta\pi.
$$
Lấy biến cố bù được $1-\theta/\pi$. Hàm $\theta\mapsto1-\theta/\pi$ giảm, nên hai cận suy ra như chứng minh Mệnh đề 06.28. $\square$
:::

Mỗi hàm dấu là một phép thử có xác suất khác dấu $\theta/\pi$. Dãy $m$ dấu của một véc-tơ theo $m$ pháp tuyến là **chữ ký dấu** của véc-tơ, và tỷ lệ vị trí khác dấu nhân $\pi$ ước lượng được góc; cách làm giống chữ ký MinHash, với tỷ lệ vị trí trùng ước lượng $s$.

::: algorithm Thuật toán 06.31 (Chữ ký dấu và ước lượng góc: CHỮ-KÝ-DẤU, ƯỚC-LƯỢNG-GÓC)
**Đầu vào.** Véc-tơ $x\in\mathbb R^D$, $x\ne0$; $m$ pháp tuyến $v_1,\ldots,v_m$ rút độc lập, dùng chung cho mọi véc-tơ. ƯỚC-LƯỢNG-GÓC nhận hai chữ ký dấu.

**Đầu ra.** Chữ ký dấu $\sigma(x)\in\{-1,+1\}^m$; góc ước lượng $\widehat\theta\in[0,\pi]$.

**Giả thiết.** Một phép nhân hay cộng số thực là một thao tác.

**Các bước.**

- CHỮ-KÝ-DẤU($x$, $v_1,\ldots,v_m$):
  1. Với $i=1,\ldots,m$: *tích vô hướng:* tính $v_i\cdot x$; *lấy dấu:* $\sigma_i\leftarrow+1$ nếu $v_i\cdot x\ge0$, ngược lại $-1$.
  2. Trả $\sigma=(\sigma_1,\ldots,\sigma_m)$.
- ƯỚC-LƯỢNG-GÓC($\sigma(x)$, $\sigma(y)$):
  1. *đếm vị trí khác:* $\kappa\leftarrow$ số $i$ mà $\sigma_i(x)\ne\sigma_i(y)$.
  2. Trả $\widehat\theta=\pi\kappa/m$.

**Dừng.** Mỗi vòng lặp chạy $m$ lượt.

**Trường hợp biên.** Véc-tơ $0$ bị loại: mọi tích bằng 0, chữ ký toàn $+1$, và góc với $0$ không xác định. Hai chữ ký trùng hết cho $\widehat\theta=0$; khác hết cho $\widehat\theta=\pi$.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *tích vô hướng* | $m$ | $D$ phép nhân, $D-1$ phép cộng | $O(mD)$ |
| *lấy dấu* | $m$ | $O(1)$ | $O(m)$ |
| *đếm vị trí khác* | $m$ | $O(1)$ | $O(m)$ |
:::

Theo Định lý 06.30, mỗi vị trí khác dấu với xác suất $\theta/\pi$, nên $\mathbb E[\kappa]=m\theta/\pi$ và $\mathbb E[\widehat\theta]=\theta$.

::: example Ví dụ 06.15 (Chạy tay với ba pháp tuyến)
**Dữ kiện.** $x=(3,4,5,6)$, $y=(4,3,2,1)$ của Ví dụ 06.2; $v_1=(1,-1,1,1)$, $v_2=(-1,1,-1,1)$, $v_3=(1,1,-1,-1)$.

**Tích vô hướng, lấy dấu.**

| Pháp tuyến | $v_i\cdot x$ | dấu | $v_i\cdot y$ | dấu |
|---|---|---|---|---|
| $v_1$ | $3-4+5+6=10$ | $+$ | $4-3+2+1=4$ | $+$ |
| $v_2$ | $-3+4-5+6=2$ | $+$ | $-4+3-2+1=-2$ | $-$ |
| $v_3$ | $3+4-5-6=-4$ | $-$ | $4+3-2-1=4$ | $+$ |

**Đếm vị trí khác.** $\sigma(x)=(+,+,-)$, $\sigma(y)=(+,-,+)$ khác ở vị trí 2, 3: $\kappa=2$, $\widehat\theta=2\pi/3$, tức $120^\circ$. Góc thật là $38{,}05^\circ$: ba bit cho một ước lượng rất thô.
:::

Hàm `chu_ky_dau` cài CHỮ-KÝ-DẤU và `uoc_luong_goc` cài ƯỚC-LƯỢNG-GÓC.

```python fold
import math


def chu_ky_dau(x, V):
    """CHỮ-KÝ-DẤU: dãy m dấu của x theo m pháp tuyến trong V.

    Quy ước sign(0) = +1, nên tích bằng 0 cho dấu +1.
    """
    sigma = []
    for v in V:
        tich = sum(vi * xi for vi, xi in zip(v, x))  # tích vô hướng
        sigma.append(1 if tich >= 0 else -1)         # lấy dấu
    return sigma


def uoc_luong_goc(sx, sy):
    """ƯỚC-LƯỢNG-GÓC: pi nhân tỷ lệ vị trí khác dấu của hai chữ ký.

    sx, sy: hai chữ ký dấu cùng độ dài m, lập bằng cùng các pháp tuyến.
    Trả góc ước lượng tính bằng radian.
    """
    khac = sum(1 for a, e in zip(sx, sy) if a != e)  # đếm vị trí khác
    return math.pi * khac / len(sx)
```

Với ba pháp tuyến của Ví dụ 06.15, `chu_ky_dau((3, 4, 5, 6), V)` trả `[1, 1, -1]`, `chu_ky_dau((4, 3, 2, 1), V)` trả `[1, -1, 1]`, và `uoc_luong_goc` trả $2\pi/3\approx2{,}094$.

Góc bỏ qua độ dài: $x$ và $2x$ có góc $0$, nên mọi hàm dấu cho chúng cùng giá trị, dù khoảng cách Euclid giữa chúng là $\sqrt{86}\approx9{,}27$.

<!-- note-topic-id: lec-06-topic-16 -->
### 5.3 Chiếu có dịch ngẫu nhiên

Hai điểm gần nhau theo khoảng cách Euclid có hình chiếu gần nhau trên mọi đường thẳng. Chia một đường thẳng thành các đoạn bằng nhau và coi mỗi đoạn là một thùng cho một hàm băm; biên của các đoạn phải được đặt ngẫu nhiên.

::: example Ví dụ 06.16 (Biên cố định trên trục thứ nhất)
**Dữ kiện.** Năm điểm trong $\mathbb R^3$: $w_1=(1,2,3)$, $w_2=(0,2,4)$, $w_3=(4,3,2)$, $z_1=(0{,}25,0,0)$, $z_2=(-0{,}25,0,0)$. Chiếu lên trục thứ nhất; thùng là các đoạn $[i,i+1)$ dài $a=1$, biên cố định tại các số nguyên.

**Tính thùng.** Hình chiếu của $w_1$, $w_2$, $w_3$ là $1$, $0$, $4$, cho thùng $\lfloor1\rfloor=1$, $\lfloor0\rfloor=0$, $\lfloor4\rfloor=4$. Hình chiếu của $z_1$, $z_2$ là $0{,}25$ và $-0{,}25$, cho thùng $\lfloor0{,}25\rfloor=0$ và $\lfloor-0{,}25\rfloor=-1$.

**Tính khoảng cách.**
$$
\begin{aligned}
\lVert w_1-w_2\rVert_2&=\sqrt{1^2+0^2+1^2}\\
&=\sqrt2\approx1{,}41,\\
\lVert z_1-z_2\rVert_2&=\sqrt{0{,}5^2+0^2+0^2}\\
&=0{,}5.
\end{aligned}
$$

**Đọc kết quả.** Hình chiếu của $w_1$, $w_2$ cách nhau $1=a$, nên hai điểm khác thùng với mọi vị trí biên. Hình chiếu của $z_1$, $z_2$ cách nhau $0{,}5<a$ nhưng nằm hai phía biên $0$, nên biên cố định đặt hai điểm vào hai thùng $0$ và $-1$. Trên trục thứ nhất, cặp $z_1$, $z_2$ cách nhau $0{,}5$ khác thùng như cặp $w_1$, $w_2$ cách nhau $\sqrt2$.
:::

::: definition Định nghĩa 06.32 (Họ chiếu có dịch ngẫu nhiên)
Cho độ dài thùng $a>0$. Một hàm của **họ chiếu có dịch** (random projection with random shift) là
$$
h_{u,\delta}(x)=\Bigl\lfloor\frac{u\cdot x+\delta}{a}\Bigr\rfloor,
$$
với hướng $u$ là véc-tơ đơn vị đẳng hướng và độ dịch $\delta$ đều trên $[0,a)$, độc lập với $u$; cùng $(u,\delta)$ băm mọi điểm.
:::

Hàm `ho_chieu_co_dich` rút một hàm của họ; như với họ chọn tọa độ, nó được truyền cho `tao_ung_vien_theo_ho` qua hàm bọc `lambda: ho_chieu_co_dich(a, D, rng)`.

```python fold
import math


def ho_chieu_co_dich(a, D, rng):
    """Rút một hàm h(x) = floor((u . x + delta) / a) của họ chiếu có dịch.

    u: véc-tơ đơn vị đẳng hướng (chuẩn hóa D biến chuẩn tắc độc lập);
    delta: đều trên [0, a), độc lập với u.
    """
    g = [rng.gauss(0.0, 1.0) for _ in range(D)]
    chuan = math.sqrt(sum(t * t for t in g))
    u = [t / chuan for t in g]
    delta = rng.random() * a

    def h(x):
        return math.floor((sum(ui * xi for ui, xi in zip(u, x)) + delta) / a)
    return h
```

![Trục hình chiếu chia thành các khoảng nửa mở rộng a, biên dời theo δ; hai hình chiếu cách nhau ℓ có thể bị một biên tách.](img/lec-06/chia-khoang-dich.svg)

Hình vẽ trục chiếu với các biên dời theo $\delta$: hai hình chiếu cách nhau $\ell<a$ bị tách khi một biên rơi vào đoạn dài $\ell$ giữa chúng.

::: lemma Bổ đề 06.33 (Xác suất chung thùng khi cố định hướng)
**Giả thiết.** $x,y\in\mathbb R^D$; hướng $u$ cố định; $\ell=\lvert u\cdot(x-y)\rvert$; $\delta$ đều trên $[0,a)$.

**Kết luận.** $\Pr_\delta[h_{u,\delta}(x)=h_{u,\delta}(y)]=\max(0,1-\ell/a)$.
:::

::: proof Chứng minh Bổ đề 06.33
Các biên nằm tại $ia-\delta$, $i\in\mathbb Z$, cách nhau $a$. Nếu $\ell=0$, hai hình chiếu trùng và luôn chung thùng. Nếu $0<\ell<a$, đoạn dài $\ell$ giữa hai hình chiếu chứa nhiều nhất một biên; khi $\delta$ chạy đều trên $[0,a)$, có biên trong đoạn với xác suất $\ell/a$, nên chung thùng với xác suất $1-\ell/a$. Nếu $\ell\ge a$, một khoảng nửa mở dài $a$ không chứa hai điểm cách nhau ít nhất $a$, nên xác suất bằng $0$. Ba trường hợp gộp thành $\max(0,1-\ell/a)$. $\square$
:::

::: theorem Định lý 06.34 (Họ chiếu có dịch trong mặt phẳng)
**Giả thiết.** $D=2$; $x,y\in\mathbb R^2$; $u$ đều trên đường tròn đơn vị, $\delta$ đều trên $[0,a)$, độc lập.

**Kết luận.** Nếu $\lVert x-y\rVert_2\le a/2$ thì hai điểm chung thùng với xác suất ít nhất $1/2$; nếu $\lVert x-y\rVert_2\ge2a$ thì với xác suất nhiều nhất $1/3$. Họ chiếu có dịch là $(a/2,2a,1/2,1/3)$-nhạy cảm theo khoảng cách Euclid trên $\mathbb R^2$.
:::

::: proof Chứng minh Định lý 06.34
Đặt $\rho=\lVert x-y\rVert_2$ và gọi $\varphi\in[0,\pi/2]$ là góc nhọn giữa đường chiếu và đoạn nối hai điểm; khi đó $\ell=\rho\cos\varphi$.

**Cặp gần.** Với mọi hướng, $\ell\le\rho\le a/2$, nên Bổ đề 06.33 cho xác suất chung thùng ít nhất $1-\rho/a\ge1/2$ với từng $u$; lấy kỳ vọng theo $u$ giữ cận $1/2$.

**Cặp xa.** Với mọi $\delta$, chung thùng cần $\ell<a$, tức $\cos\varphi<a/\rho\le1/2$, tức $\varphi>\pi/3$. Hướng $u$ đều trên đường tròn, nên góc giữa đường chiếu và đoạn nối đều trên $[0,\pi)$ và góc nhọn $\varphi$ đều trên $[0,\pi/2]$. Do đó
$$
\Pr[\varphi>\pi/3]=\frac{\pi/2-\pi/3}{\pi/2}=\frac13.
$$
Điều kiện $\varphi>\pi/3$ cần cho chung thùng, nên xác suất chung thùng nhiều nhất $1/3$. $\square$
:::

![Đoạn nối x với y dài ρ tạo góc nhọn φ với trục chiếu u; đoạn chiếu dài ℓ = ρ cos φ.](img/lec-06/hinh-chieu-euclid.svg)

Hình vẽ đoạn nối dài $\rho$ và hình chiếu dài $\ell$ của nó lên trục $u$: $\ell$ nhỏ khi đoạn nối gần vuông góc với trục.

Cận gần dùng độ dịch đều qua Bổ đề 06.33; cận xa chỉ dùng hướng đều và đúng với mọi $\delta$, kể cả $\delta$ cố định. Với biên cố định như Ví dụ 06.16, cận gần sai: hai điểm $(\pm\varepsilon,0)$, $0<\varepsilon\le a/4$, có hình chiếu $\pm\varepsilon u_1$, nằm hai phía biên $0$ với mọi hướng có $u_1\ne0$.

::: proposition Mệnh đề 06.35 (Chi phí của ba họ)
**Giả thiết.** $C$ điểm trong $\{0,1\}^D$ hay $\mathbb R^D$; mỗi điểm băm bằng $m$ hàm của một họ; một phép nhân, cộng hay đọc một tọa độ là một thao tác.

**Kết luận.** Họ chọn tọa độ tốn $O(Cm)$ thao tác và lưu $m$ chỉ số; họ siêu phẳng và họ chiếu có dịch tốn $O(CmD)$ thao tác và lưu $mD$ tham số, cộng $m$ độ dịch cho họ chiếu.
:::

::: proof Chứng minh Mệnh đề 06.35
Một hàm chọn tọa độ đọc một tọa độ. Một hàm dấu hay hàm chiếu tính một tích vô hướng, $D$ phép nhân và $D-1$ phép cộng, cộng $O(1)$ cho dấu hoặc cho phép dịch, chia và lấy phần nguyên. Nhân với $Cm$ lần tính hàm. Các hàm dùng chung cho mọi điểm, nên tham số lưu một lần. $\square$
:::

::: remark Nhận xét 06.36 (Trong thực hành)
Lớp `BucketedRandomProjectionLSH` của Spark tính $\lfloor x\cdot v/a\rfloor$ với $v$ đơn vị ngẫu nhiên và $a$ là `bucketLength`, không có độ dịch $\delta$; với biên cố định, cận gần của Định lý 06.34 không còn được bảo đảm (Apache Spark, "Locality Sensitive Hashing").
:::

::: exercise Bài tập 06.7 (Chọn tọa độ trên hai véc-tơ năm bit)
Cho $x=11001$, $y=10011$. Tính $d_H(x,y)$, xác suất trùng của một hàm chọn tọa độ, và xác suất trùng sau phép ghép đồng thời bậc 2.
:::

::: hint
Hai hàm của phép ghép được rút độc lập, có hoàn lại.
:::

::: solution
Hai véc-tơ khác ở vị trí 2, 4: $d_H=2$. Một hàm: $1-2/5=3/5$. Ghép đồng thời bậc 2: $(3/5)^2=9/25$.

**Kiểm tra lại.** Đếm trực tiếp $25$ cặp vị trí $(i,i')$: cả hai vị trí trùng khi $i,i'\in\{1,3,5\}$, có $3\cdot3=9$ cặp.
:::

::: exercise Bài tập 06.8 (Xác suất cùng dấu trong mặt phẳng)
Cho $x=(1,0)$, $y=(-1,1)$. Tính góc giữa hai véc-tơ và xác suất một hàm dấu với pháp tuyến đẳng hướng cho chúng cùng dấu.
:::

::: hint
$\cos\theta=-1/\sqrt2$ ứng với $\theta=3\pi/4$.
:::

::: solution
$x\cdot y=-1$, $\lVert x\rVert_2=1$, $\lVert y\rVert_2=\sqrt2$, $\cos\theta=-1/\sqrt2$, $\theta=3\pi/4$. Theo Định lý 06.30, xác suất cùng dấu là $1-3/4=1/4$.

**Kiểm tra lại.** Hướng $v$ đều trên đường tròn với góc cực $\alpha$: $v\cdot x=\cos\alpha$, $v\cdot y=\sin\alpha-\cos\alpha$. Cả hai dương khi $\alpha\in(\pi/4,\pi/2)$, cả hai âm khi $\alpha\in(5\pi/4,3\pi/2)$: tổng độ dài $\pi/2$ trên $2\pi$, tức $1/4$.
:::

::: exercise Bài tập 06.9 (Chiếu có dịch với $a=2$)
Với $a=2$:

- (a) Hướng $u$ cố định cho hai hình chiếu cách nhau $\ell=0{,}5$. Tính xác suất chung thùng theo $\delta$.
- (b) Với $0<\ell<a$, tính xác suất hai điểm không chung thùng.
- (c) Hai điểm trong $\mathbb R^2$ cách nhau $5$. Cho một cận trên của xác suất chung thùng.
:::

::: hint
Câu (c): so $5$ với $2a$.
:::

::: solution
**Câu (a).** Bổ đề 06.33: $1-0{,}5/2=0{,}75$.

**Câu (b).** Hai điểm không chung thùng khi có một biên nằm giữa hai hình chiếu, với xác suất $\ell/a>0$.

**Câu (c).** $5\ge2a=4$, nên theo phần cặp xa của chứng minh Định lý 06.34, xác suất nhiều nhất $1/3$.

**Kiểm tra lại.** Câu (a): biên nằm giữa hai hình chiếu khi $\delta$ rơi vào một đoạn dài $0{,}5$ trong $[0,2)$, xác suất $0{,}25=1-0{,}75$.
:::

::: exercise Bài tập 06.10 (Chi phí chữ ký dấu cho một triệu véc-tơ)
Kho $10^6$ véc-tơ, $D=1\,000$, chữ ký dấu $m=200$ bit. Đếm số phép nhân, số tham số phải lưu và dung lượng các chữ ký.
:::

::: hint
Áp Mệnh đề 06.35 với $C=10^6$.
:::

::: solution
Phép nhân: $CmD=10^6\cdot200\cdot1\,000=2\cdot10^{11}$. Tham số: $mD=2\cdot10^5$ số. Chữ ký: $Cm=2\cdot10^8$ bit, tức $2{,}5\cdot10^7$ byte.

**Kiểm tra lại.** Một véc-tơ cần $200\cdot1\,000=2\cdot10^5$ phép nhân; nhân $10^6$ véc-tơ được $2\cdot10^{11}$.
:::

**Câu hỏi tự kiểm tra.**

1. Chọn họ hàm băm cho từng loại dữ liệu: tập từ khóa của bài báo so bằng Jaccard; véc-tơ nhúng văn bản so bằng góc; tọa độ trên bản đồ so bằng khoảng cách Euclid; mã vân tay $64$ bit so bằng khoảng cách Hamming.
2. Trong bước *đếm góc* của chứng minh Định lý 06.30, vì sao tập hướng làm hai dấu khác nhau gồm hai cung, mỗi cung số đo $\theta$?
3. Họ nào trong ba họ của mục phân biệt được $x$ với $2x$, và vì sao?

::: solution Lời giải câu hỏi tự kiểm tra
1. Họ MinHash (Hệ quả 06.21); họ siêu phẳng ngẫu nhiên (Định lý 06.30); họ chiếu có dịch (Định lý 06.34); họ chọn tọa độ (Mệnh đề 06.28).
2. Hai dấu đổi khi hướng của $v_\Pi$ qua đường vuông góc với $x$ hay với $y$. Hai đường này là $x$, $y$ quay cùng một góc vuông, nên tạo với nhau góc $\theta$; hai cung đối nhau số đo $\theta$ nằm giữa chúng là nơi đúng một tích đổi dấu.
3. Họ chiếu có dịch: hai hình chiếu cách nhau $\ell=\lvert u\cdot x\rvert$, và theo Bổ đề 06.33 chúng chung thùng với xác suất $\max(0,1-\ell/a)<1$ khi $u\cdot x\ne0$. Họ siêu phẳng luôn cho cùng dấu, vì góc bằng $0$. Họ chọn tọa độ không áp dụng, vì $2x$ không phải véc-tơ bit khi $x\ne0$.
:::

Định lý 06.34 cho hằng số tường minh chỉ trong mặt phẳng và với $d_2=4d_1$. Hai tên hay hai địa chỉ khác nhau một ký tự là hai chuỗi; ba họ của mục không đo được khoảng cách giữa chúng.

<!-- note-topic-id: lec-06-topic-17 -->
<!-- note-collapsed -->
## Đọc thêm: khoảng cách chỉnh sửa và họ chiếu nhiều chiều

::: definition Định nghĩa 06.37 (Khoảng cách chỉnh sửa; dãy con chung dài nhất)
Cho hai chuỗi $x$, $y$. **Khoảng cách chỉnh sửa** (edit distance) $d_E(x,y)$ là số nhỏ nhất các phép chèn và xóa một ký tự biến $x$ thành $y$. Một **dãy con chung** của $x$ và $y$ là một dãy ký tự xuất hiện theo cùng thứ tự, không nhất thiết liên tiếp, trong cả hai chuỗi; $\operatorname{lcs}(x,y)$ là độ dài của **dãy con chung dài nhất** (longest common subsequence).
:::

::: proposition Mệnh đề 06.38 (Khoảng cách chỉnh sửa qua dãy con chung)
**Giả thiết.** Chỉ dùng phép chèn và phép xóa một ký tự.

**Kết luận.** $d_E(x,y)=\lvert x\rvert+\lvert y\rvert-2\operatorname{lcs}(x,y)$.
:::

::: proof Chứng minh Mệnh đề 06.38
Xóa khỏi $x$ mọi ký tự ngoài một dãy con chung dài nhất tốn $\lvert x\rvert-\operatorname{lcs}$ phép, rồi chèn $\lvert y\rvert-\operatorname{lcs}$ ký tự còn thiếu cho $y$; vậy $d_E\le\lvert x\rvert+\lvert y\rvert-2\operatorname{lcs}$. Ngược lại, xét một dãy phép chèn và xóa biến $x$ thành $y$, và gọi $\eta$ là số ký tự của $x$ còn lại trong $y$. Chèn và xóa không đổi thứ tự của các ký tự còn lại, nên $\eta$ ký tự đó là một dãy con chung và $\eta\le\operatorname{lcs}$. Dãy phép phải xóa ít nhất $\lvert x\rvert-\eta$ ký tự và chèn ít nhất $\lvert y\rvert-\eta$ ký tự, tổng ít nhất $\lvert x\rvert+\lvert y\rvert-2\eta\ge\lvert x\rvert+\lvert y\rvert-2\operatorname{lcs}$. $\square$
:::

::: example Ví dụ 06.17 (Sửa abcde thành acfdeg)
**Dữ kiện.** $x=\texttt{abcde}$, $y=\texttt{acfdeg}$.

**Sửa trực tiếp.** Xóa `b`, chèn `f` sau `c`, chèn `g` ở cuối: ba phép.

**Qua dãy con chung.** Dãy con chung dài nhất là `acde`, $\operatorname{lcs}=4$; $5+6-2\cdot4=3$.
:::

::: remark Nhận xét 06.39 (Họ chiếu trong nhiều chiều)
Với $D\ge2$, hướng $u$ đẳng hướng làm phân phối của $\ell=\lvert u\cdot(x-y)\rvert$ chỉ phụ thuộc $\lVert x-y\rVert_2$, và theo Bổ đề 06.33 xác suất chung thùng giảm khi khoảng cách tăng. Vì vậy với mọi $d_1<d_2$, họ chiếu có dịch là $(d_1,d_2,p_1,p_2)$-nhạy cảm với $p_1>p_2$, nhưng $p_1$, $p_2$ không có dạng đóng đơn giản như trong mặt phẳng. Datar và cộng sự (2004) dựng họ cho khoảng cách $L_q$ với $0<q\le2$ bằng phân phối $q$-ổn định, với đó $\sum_i a_iX_i$ của các biến độc lập $X_i$ có cùng phân phối với $\lVert a\rVert_qX_1$.
:::

<!-- note-topic-id: lec-06-topic-18 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 06.1 (Đối sánh hồ sơ khách hàng của hai công ty)
**Bài toán và dữ liệu.** Hai công ty A, B, mỗi công ty khoảng $10^6$ hồ sơ khách hàng gồm tên, địa chỉ, số điện thoại và ngày tạo hồ sơ. Cần các cặp (hồ sơ của A, hồ sơ của B) của cùng một người, trong $10^{12}$ cặp (MMDS, §3.8.2–3.8.3).

**Mô hình và giả thiết.** Ba hàm khóa là tên, địa chỉ, số điện thoại; cặp trùng hoàn toàn ít nhất một trường là ứng viên. Đây là ghép ít nhất một với ba hàm và $r=1$, cài bằng ba lượt sắp hồ sơ theo từng trường. Giả thiết của Định lý 06.8 và Mệnh đề 06.24 bị vi phạm: ba hàm cố định, không rút ngẫu nhiên từ một họ, nên không có xác suất bỏ sót, và cặp cùng người không trùng hoàn toàn trường nào không bao giờ được chấm.

Mỗi ứng viên được chấm điểm, mỗi trường tối đa 100, tổng tối đa 300. Điểm của một trường bị trừ theo bình phương khoảng cách chỉnh sửa giữa hai giá trị, tức số nhỏ nhất các phép chèn, xóa một ký tự biến chuỗi này thành chuỗi kia; các tên gọi tương đương như "Bill" và "William" được đối chiếu qua bảng.

Chất lượng đo gián tiếp bằng trường ngày, không dùng khi chấm: độ trễ là ngày tạo ở B trừ ngày tạo ở A, chỉ xét 0 đến 90 ngày. Cặp ghép ngẫu nhiên có độ trễ trung bình 45 ngày, cặp 300 điểm trung bình 10 ngày. Giả thiết thêm rằng mọi cặp 300 điểm là cặp đúng, và cặp đúng ở mọi mức điểm có độ trễ trung bình 10 ngày như cặp 300 điểm. Một nhóm cặp cùng mức điểm, độ trễ trung bình $\bar\tau$, gồm tỷ phần $f$ cặp đúng và $1-f$ cặp ngẫu nhiên:
$$
\bar\tau=10f+45(1-f),\qquad f=\frac{45-\bar\tau}{35}.
$$

**Chi phí.** Ba lượt sắp $O(N\log N)$ với $N=2\cdot10^6$, cộng số cặp chung ít nhất một khóa (Mệnh đề 06.10).

**Kết luận.** Chẳng hạn, nhóm có $\bar\tau=31$ cho $f=14/35=0{,}4$. Trên dữ liệu của hai công ty, các mức điểm từ 185 trở lên có $\bar\tau$ rất gần 10, nên gần như chỉ gồm cặp cùng người. Trường ngày không đo được số cặp bị bỏ sót, vì chúng không có mặt trong tập ứng viên.
:::

![Ba khóa tên, địa chỉ, điện thoại, mỗi khóa sinh một tập cặp; hợp ba tập trước khi chấm điểm và xác minh.](img/lec-06/khoa-thuc-the.svg)

Hình vẽ ba khóa của Tình huống 06.1: mỗi khóa sinh một tập cặp, và hợp ba tập là phép ghép ít nhất một trước bước chấm điểm.

::: application Tình huống 06.2 (Truy vấn vân tay một–nhiều)
**Bài toán và dữ liệu.** Một kho ảnh vân tay; mỗi ảnh là tập các ô lưới có điểm đặc trưng vân tay (minutia). Với một ảnh truy vấn, cần các ảnh cùng ngón trong kho mà không so với mọi ảnh (MMDS, §3.8.4–3.8.5).

**Mô hình và giả thiết.** Mỗi ô có điểm đặc trưng với xác suất $0{,}2$, độc lập; với hai ảnh cùng ngón, ô có điểm đặc trưng ở ảnh này thì có ở ảnh kia với xác suất $0{,}8$. Mỗi hàm băm chọn ba ô đều và độc lập trong lưới; ảnh có điểm đặc trưng ở cả ba ô vào thùng chung của hàm. Ảnh truy vấn băm bằng cùng các hàm, và chỉ ảnh chung thùng được so. Hai ảnh khác ngón cùng vào thùng của một hàm với xác suất $p_F=(0{,}2^3)^2=0{,}000064$, hai ảnh cùng ngón với $p_T=0{,}2^3\cdot0{,}8^3=0{,}008\cdot0{,}512=0{,}004096$. Hai phép ghép của Định nghĩa 06.22 và Mệnh đề 06.24(b) cho:

- Ghép ít nhất một $1\,024$ hàm: xác suất ảnh khác ngón là ứng viên bằng $1-(1-p_F)^{1024}\approx0{,}0634366$; bỏ sót ảnh cùng ngón với xác suất $(1-p_T)^{1024}\approx0{,}0149519$.
- Ghép đồng thời hai nhóm, mỗi nhóm ghép ít nhất một $1\,024$ hàm, cài bằng giao hai tập ứng viên: $0{,}0634366^2\approx0{,}004024$ và $1-(1-0{,}0149519)^2\approx0{,}0297$.

**Chi phí.** Tỷ lệ ảnh khác ngón phải so giảm từ khoảng $6{,}3\%$ xuống khoảng $0{,}4\%$ của kho, khoảng $15{,}8$ lần, đổi lại xác suất bỏ sót tăng khoảng gấp đôi và thêm $1\,024$ hàm cùng một phép giao tập mã ảnh.

**Kết luận.** Lựa chọn phụ thuộc chi phí một lần so vân tay và hậu quả một lần bỏ sót. Các số trên dùng giả thiết độc lập của Mệnh đề 06.24 trên cùng một cặp ảnh. Giả thiết này bị vi phạm: với một cặp cố định, xác suất $p$ để một hàm đưa hai ảnh vào chung thùng, lấy theo cách chọn ba ô, thay đổi theo cặp, và $p_T$ là kỳ vọng của $p$ theo cách sinh ảnh. Với ghép ít nhất một, hàm $\xi\mapsto(1-\xi)^{1024}$ lồi, nên theo bất đẳng thức Jensen, xác suất bỏ sót thật $\mathbb E[(1-p)^{1024}]$ không nhỏ hơn $(1-p_T)^{1024}\approx0{,}0149519$. Với hai nhóm, hàm tương ứng không lồi cũng không lõm, nên không suy ra được chiều lệch.
:::

![Lưới ô của ảnh vân tay với ba ô chọn trước; ảnh có đủ ba ô vào thùng chung, ảnh thiếu ô không vào thùng.](img/lec-06/phep-thu-van-tay.svg)

Hình vẽ một hàm của Tình huống 06.2: chỉ ảnh có điểm đặc trưng ở đủ ba ô được chọn mới vào thùng của hàm.

::: application Tình huống 06.3 (Ước lượng góc bằng pháp tuyến có tọa độ $\pm1$)
**Bài toán và dữ liệu.** Ước lượng góc giữa $x=(3,4,5,6)$ và $y=(4,3,2,1)$ bằng chữ ký dấu, với pháp tuyến có tọa độ $\pm1$, vì tích vô hướng với chúng chỉ cần cộng và trừ (MMDS, §3.7.3).

**Mô hình và giả thiết.** Thuật toán 06.31 với pháp tuyến rút đều trong 16 véc-tơ $\pm1$ của $\mathbb R^4$. Giả thiết đẳng hướng của Định lý 06.30 bị vi phạm: các pháp tuyến chỉ có 16 hướng. Dùng cả 16 pháp tuyến, với $\operatorname{sign}(0)=+1$ (hai pháp tuyến cho $v\cdot x=0$), có 4 pháp tuyến cho hai dấu khác nhau, nên $\widehat\theta=\pi\cdot4/16=\pi/4$, tức $45^\circ$; góc thật là $38{,}05^\circ$.

**Chi phí.** Mỗi hàm tốn $D-1$ phép cộng hoặc trừ thay cho $D$ phép nhân và $D-1$ phép cộng.

**Kết luận.** Có hai nguồn sai. Ít bit cho ước lượng thô ($120^\circ$ với ba bit ở Ví dụ 06.15), và sai số này giảm khi $m$ tăng. Phân phối không đẳng hướng tạo độ lệch không mất đi khi dùng hết 16 pháp tuyến: $45^\circ$ so với $38{,}05^\circ$.
:::

<!-- note-topic-id: lec-06-topic-19 -->
## Tóm tắt chương

- Phân dải coi một cặp là ứng viên khi hai cột trùng ở mọi hàng của ít nhất một trong $b$ dải; PHÂN-DẢI-VÀ-XÁC-MINH trả đúng tập ứng viên và $\widehat R=\mathcal C\cap R_t$ (Định nghĩa 06.5, Thuật toán 06.6, Mệnh đề 06.7).
- Xác suất thành ứng viên của cặp có Jaccard $s$ là $P_{b,r}(s)=1-(1-s^r)^b$, xác suất sót là $(1-s^r)^b$; với $(20,5)$ và $s=0{,}8$, xác suất sót là $0{,}000356$ (Định lý 06.8, Hệ quả 06.9).
- Chi phí là $O(nC+Q+KT_J)$ với $\mathbb E[K]=\sum P_{b,r}(s_{cc'})$, $\mathbb E[Q]=b\sum s_{cc'}^{\,r}$; với kho một triệu tài liệu, $(20,5)$ và mọi cặp xa có $s\le0{,}1$, số ứng viên giả có kỳ vọng không vượt khoảng $10^8$ (Mệnh đề 06.10, 06.14).
- Ngưỡng một nửa là $s_{1/2}=(1-2^{-1/b})^{1/r}<(1/b)^{1/r}$; CHỌN-SỐ-DẢI duyệt các ước của $n$ và với $n=12$, $t=0{,}5$ chọn $(4,3)$ (Mệnh đề 06.12, Thuật toán 06.13).
- Họ $(d_1,d_2,p_1,p_2)$-nhạy cảm chặn dưới xác suất trùng của cặp gần và chặn trên của cặp xa; họ MinHash là $(d_1,d_2,1-d_1,1-d_2)$-nhạy cảm theo $d_J$ (Định nghĩa 06.20, Hệ quả 06.21).
- Ghép đồng thời bậc $r$ cho $p\mapsto p^r$, ghép ít nhất một bậc $b$ cho $p\mapsto1-(1-p)^b$; TẠO-ỨNG-VIÊN-THEO-HỌ áp hai phép ghép theo thứ tự đó cho một họ bất kỳ và trả đúng các cặp cùng khóa ở ít nhất một nhóm (Định nghĩa 06.22, Thuật toán 06.23, Mệnh đề 06.24).
- Ba họ: chọn tọa độ trùng với xác suất $1-d_H/D$; siêu phẳng ngẫu nhiên cùng dấu với xác suất $1-\theta/\pi$; chiếu có dịch trong mặt phẳng là $(a/2,2a,1/2,1/3)$-nhạy cảm (Mệnh đề 06.28, Định lý 06.30, 06.34).

**Câu hỏi ôn cuối chương.**

1. Kho $C=10^5$ tài liệu, chữ ký $n=100$ hàng, ngưỡng $t=0{,}8$. CHỌN-SỐ-DẢI trả $(10,10)$. Tính xác suất sót cặp $s=0{,}9$ và $P_{10,10}(0{,}5)$.
2. Véc-tơ nhúng 256 chiều được so bằng góc; cần giữ các cặp có góc không quá $\pi/6$ và loại các cặp có góc từ $\pi/2$ trở lên. Viết bộ tham số của họ siêu phẳng ngẫu nhiên, rồi bộ tham số sau ghép đồng thời bậc 4 rồi ghép ít nhất một bậc 4.
3. Trong Tình huống 06.1, vì sao không tính được xác suất bỏ sót như Hệ quả 06.9, và đại lượng nào thay nó để đánh giá kết quả?

::: solution Lời giải câu hỏi ôn cuối chương
1. $0{,}9^{10}\approx0{,}348678$; bỏ sót $(1-0{,}348678)^{10}\approx0{,}013739$. $0{,}5^{10}=1/1\,024$; $P_{10,10}(0{,}5)=1-(1-1/1\,024)^{10}\approx0{,}009723$ (Định lý 06.8, Hệ quả 06.9).
2. Theo Định lý 06.30: $(\pi/6,\pi/2,5/6,1/2)$. Ghép đồng thời bậc 4: $(5/6)^4\approx0{,}4823$ và $(1/2)^4=0{,}0625$; ghép ít nhất một bậc 4: $1-(1-0{,}4823)^4\approx0{,}9281$ và $1-(1-0{,}0625)^4\approx0{,}2275$. Họ mới là $(\pi/6,\pi/2,0{,}9281,0{,}2275)$ (Mệnh đề 06.24).
3. Ba hàm khóa cố định, không rút ngẫu nhiên từ một họ, nên Định lý 06.8 và Mệnh đề 06.24 không áp dụng. Chất lượng của từng nhóm điểm được đánh giá bằng tỷ phần cặp đúng $f=(45-\bar\tau)/35$ suy từ trường ngày.
:::

## Bài tập củng cố

Các bài tập củng cố của chương, Bài tập 06.11 đến 06.31, nằm trong [tệp bài tập Bài 06](material-viewer.html?doc=materials/lec-06/exercises.md&deck=lecture-06-tim-cap-tuong-dong-bang-lsh.html), cùng gợi ý và lời giải.

## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, Chương 3. Sách và trang chiếu của các tác giả: http://www.mmds.org.
  - §3.4, tr.91–96: Mục 1.1, Mục 2, Mục 3.
  - §3.5, tr.96–103: Mục 1.2, Mục 4.1, Đọc thêm.
  - §3.6, tr.103–108: Mục 4.2–4.4.
  - §3.7, tr.108–114: Mục 5, Tình huống 06.3.
  - §3.8, tr.114–122: Tình huống 06.1, 06.2.
- Trang chiếu Chương 3 của sách MMDS (http://www.mmds.org) và hai bài LSH I, LSH II của [Stanford CS246](https://web.stanford.edu/class/cs246/): Mục 2–5.
- Datar, M., Immorlica, N., Indyk, P. và Mirrokni, V. S. (2004). Locality-Sensitive Hashing Scheme Based on p-Stable Distributions. *Proceedings of the 20th Annual Symposium on Computational Geometry (SCG'04)*, tr. 253–262, §3.2: độ dịch đều của Định nghĩa 06.32; Nhận xét 06.39.
- Blum, A., Hopcroft, J. và Kannan, R. (2020). *Foundations of Data Science*, Cambridge University Press, §2.5: véc-tơ có các tọa độ chuẩn tắc độc lập có hướng đều trên mặt cầu (Định nghĩa 06.29).
- Lee, K., Ippolito, D., Nystrom, A., Zhang, C., Eck, D., Callison-Burch, C. và Carlini, N. (2022). Deduplicating Training Data Makes Language Models Better. *ACL 2022*, §4.2 và Phụ lục A, [arXiv:2107.06499](https://arxiv.org/abs/2107.06499): Mục 1.1.
- datasketch, ["MinHash LSH"](https://ekzhu.com/datasketch/lsh.html) (truy cập 2026-12-23): Mục 1.1.
- Apache Spark, ["Locality Sensitive Hashing"](https://spark.apache.org/docs/latest/ml-features.html#locality-sensitive-hashing) trong *Extracting, transforming and selecting features* (truy cập 2026-12-23): Mục 1.1, 1.2, Nhận xét 06.26, 06.36.
- Gói thực hành `materials/lec-06/code/` (hướng dẫn trong `practice-README.md`): các hàm Python của Mục 2–5 cùng các phép kiểm trên ví dụ có số.

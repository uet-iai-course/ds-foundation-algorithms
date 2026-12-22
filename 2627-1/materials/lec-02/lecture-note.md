# Bài 02 — Mô hình tính toán MapReduce

Kho web có hơn 20 tỷ trang, khoảng 400 TB; một máy đọc hết kho mất hơn bốn tháng, nên kho được lưu và xử lý trên hàng nghìn máy. Câu hỏi trung tâm của chương: làm thế nào tính đúng một tổng mà các số hạng nằm ở nhiều máy, với ít dữ liệu đi qua mạng nhất? Chúng ta trả lời bằng năm đối tượng:

- cụm máy và hệ thống tệp phân tán;
- công việc MapReduce: Map, nhóm theo khóa, Reduce;
- hàm Combine và trạng thái gộp;
- nhân ma trận–véc-tơ theo hàng và theo dải;
- ba thuật toán nhân hai ma trận, so qua tỷ lệ nhân bản và kích thước reducer.

[Bộ trang chiếu Bài 02](lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html) trình bày cùng chủ đề; [tệp bài tập Bài 02](material-viewer.html?doc=materials/lec-02/exercises.md&deck=lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Lập vết một công việc MapReduce trên dữ liệu nhỏ (Mục 1, 2).
2. Chứng minh tính đúng của một công việc và của hàm Combine (Mục 2, 3).
3. Tính chi phí truyền thông, thời gian pha và mức tăng tốc của một công việc (Mục 1, 2, 4, 5).
4. Thiết kế hàm Map, Combine, Reduce với trạng thái gộp cho thống kê theo khóa (Mục 3).
5. Thiết kế công việc nhân ma trận–véc-tơ theo hàng và theo dải, và tính lượng đọc, lượng truyền, bộ nhớ của nó (Mục 4, 5).
6. So sánh ba thuật toán nhân hai ma trận bằng tỷ lệ nhân bản và kích thước reducer (Mục 6, 7).

## Kiến thức tiên quyết

Số hiệu `01.k` chỉ ghi chú Bài 01.

- **Bài toán dữ liệu** (Định nghĩa 01.1). Một bài toán dữ liệu gồm miền đầu vào, quan hệ đầu vào–đầu ra và giới hạn tài nguyên.
- **Khối và lượt quét** (Định nghĩa 01.4, Mệnh đề 01.5). Đĩa trao đổi dữ liệu theo khối; một lượt quét tệp $F$ khối đọc mỗi khối đúng một lần và tốn $F$ lần truyền khối.
- **Hàm băm** (Định nghĩa 01.8). Hàm băm đưa mỗi khóa về một thùng, các thùng đánh số từ 0; mọi bản ghi cùng khóa nằm trong cùng một thùng.
- **Mô hình chi phí** (Định nghĩa 01.13). Tính toán, bộ nhớ, đọc ghi và dữ liệu mạng là các đại lượng chi phí riêng.
- **Máy hỏng** (Nhận xét 01.3). Trung bình một máy chủ hỏng sau khoảng 1000 ngày, nên một cụm một triệu máy có khoảng 1000 máy hỏng mỗi ngày.
- **Bất biến vòng lặp** (chứng minh của Mệnh đề 01.12). Một mệnh đề đúng trước vòng đầu, được giữ qua mỗi vòng, và cho điều cần chứng minh khi vòng lặp dừng.
- **Đại số tuyến tính.** Tích ma trận–véc-tơ $y_i=\sum_ja_{ij}v_j$; tích hai ma trận $(AB)_{ik}=\sum_ja_{ij}b_{jk}$; bất đẳng thức giữa trung bình cộng và trung bình nhân $x+y\ge2\sqrt{xy}$ với $x,y>0$, dấu bằng khi và chỉ khi $x=y$.

**Câu hỏi ôn nhanh.**

1. Một tệp 1 TB lưu thành các khối 64 MB. Một lượt quét tệp tốn bao nhiêu lần truyền khối?
2. Với $A=\left[\begin{smallmatrix}1&2\\3&4\end{smallmatrix}\right]$ và $B=\left[\begin{smallmatrix}5&6\\7&8\end{smallmatrix}\right]$, tính $(AB)_{21}$.
3. Hàm băm $h(\kappa)=\kappa\bmod3$ đưa các khóa 4, 7, 9 vào những thùng nào?

::: solution Lời giải câu hỏi ôn nhanh
1. Số khối $10^{12}/(6{,}4\cdot10^{7})=15\,625$; theo Mệnh đề 01.5, lượt quét tốn $15\,625$ lần truyền khối.
2. $(AB)_{21}=a_{21}b_{11}+a_{22}b_{21}=3\cdot5+4\cdot7=43$.
3. $4\bmod3=1$, $7\bmod3=1$, $9\bmod3=0$: khóa 4 và 7 vào thùng 1, khóa 9 vào thùng 0.
:::

## Bảng ký hiệu

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $n$ | số bản ghi đầu vào của bài toán đang xét (văn bản, số, phần tử ma trận được lưu) | số nguyên $\ge0$ |
| $d_i$; $\ell_i$ | văn bản thứ $i$; số từ của $d_i$, tính cả từ lặp | dãy từ; số nguyên $\ge0$ |
| $w$; $c(w)$; $\mathcal W$ | một từ; số lần $w$ có trong cả kho; tập từ của kho | từ; số nguyên $\ge0$; tập hữu hạn |
| $(\kappa,x)$; $L_\kappa$ | cặp khóa–giá trị, $\kappa$ đọc là kappa; danh sách giá trị của khóa $\kappa$ | cặp; dãy |
| $X$; $X_p$; $Z_p$; $Z$; $Y$ | dãy cặp đầu vào; phần đầu vào của tác vụ Map $p$; dãy cặp tác vụ đó phát; dãy mọi cặp trung gian; dãy cặp đầu ra | dãy |
| $m$, $p$; $r$, $z$ | số tác vụ Map, chỉ số của nó; số tác vụ Reduce, chỉ số của nó | $1\le p\le m$; $0\le z\le r-1$ |
| $h$ | hàm phân phối | khóa $\to\{0,\ldots,r-1\}$ |
| $P$; $T_u$; $T_P$; $S_P$ | số máy, khác chỉ số tác vụ $p$; thời gian máy $u$ trong một pha; thời gian công việc; mức tăng tốc | số nguyên; giây; số thực |
| $\oplus$; $\phi$; $(s,c)$ | phép gộp kết hợp, giao hoán; hàm hoàn tất; trạng thái tổng–số lượng | phép toán; hàm; cặp |
| $N$; $A=(a_{ij})$, $B=(b_{jk})$; $v$; $y$ | cấp của ma trận vuông; hai ma trận; véc-tơ đầu vào; $y=Av$ | $N\ge1$; $\mathbb R^{N\times N}$; $\mathbb R^N$ |
| $i$; $j$; $k$ | chỉ số hàng của $A$; chỉ số cột của $A$ và hàng của $B$; chỉ số cột của $B$ | $1,\ldots,N$ |
| $\beta$; $\delta$ | số dải cột; chỉ số dải | $\beta$ chia hết $N$; $1,\ldots,\beta$ |
| $q$; $\rho$ | kích thước reducer; tỷ lệ nhân bản | số nguyên; số thực |
| $g$; $\gamma(i)$; $\hat\imath,\hat\jmath,\hat k$ | số nhóm chỉ số; nhóm của chỉ số $i$; số hiệu nhóm của $i$, $j$, $k$ | $g$ chia hết $N$; $1,\ldots,g$ |
| $I$; $H$; $C$ | tổng đầu vào các tác vụ Map; tổng đầu vào các tác vụ Reduce; chi phí truyền thông $C=I+H$ | byte hoặc số bản ghi |

Khi không nói khác, $I$ đếm bằng số bản ghi và $H$ bằng số cặp. Số thập phân dùng dấu phẩy ($2{,}5$); 1 KB $=10^3$ byte, 1 MB $=10^6$ byte, 1 TB $=10^{12}$ byte. Văn bản ví dụ viết trong ngoặc kép ("mèo chó mèo"), cặp khóa–giá trị viết (mèo, 1).

<!-- note-topic-id: lec-02-topic-01 -->
## 1. Ba bài toán trên dữ liệu nằm ở nhiều máy

Bài 01 đã nêu bài toán đếm từ trên một kho tài liệu chia trên nhiều máy, cùng hai yêu cầu: máy hỏng hằng ngày (Nhận xét 01.3), và dữ liệu mạng là một đại lượng chi phí riêng (Định nghĩa 01.13). Ba bài toán của chương có chung một dạng: mỗi thành phần của đầu ra là một tổng mà các số hạng nằm ở nhiều máy.

![Cấu trúc chương: Mục 1 chung; ba cột đếm từ (Mục 2, 3), nhân ma trận–véc-tơ (Mục 4, 5), nhân hai ma trận (Mục 6, 7).](img/lec-02/note-cau-truc-bai-02.svg)

### 1.1 Cụm máy, hệ thống tệp phân tán và chi phí truyền thông

::: example Ví dụ 02.1 (Đọc kho web trên một máy)
**Dữ kiện.** Kho có hơn 20 tỷ trang web, mỗi trang khoảng 20 KB; một máy đọc đĩa với tốc độ 30–35 MB/s (Leskovec và cộng sự, trang chiếu Chương 2, tr. 4).

**Dung lượng.** $2\cdot10^{10}\cdot2\cdot10^{4}=4\cdot10^{14}$ byte, tức 400 TB.

**Đọc trên một máy.** Với 35 MB/s, $4\cdot10^{14}/(3{,}5\cdot10^{7})\approx1{,}14\cdot10^{7}$ giây, tức $1{,}14\cdot10^7/86\,400\approx132$ ngày; với 30 MB/s, khoảng 154 ngày.

**Đọc trên 1000 máy.** Giả sử kho chia đều cho 1000 máy, mỗi máy đọc phần nằm trên đĩa của chính nó, cùng lúc với các máy khác. Mỗi máy đọc $4\cdot10^{11}$ byte, mất $4\cdot10^{11}/(3{,}5\cdot10^{7})\approx1{,}14\cdot10^{4}$ giây, khoảng $3{,}2$ giờ.
:::

Phép chia cho 1000 cần dữ liệu được đặt sẵn trên nhiều máy, và phép tính được đưa tới máy giữ dữ liệu.

Các máy tính toán, gọi là **nút** (compute node), được xếp trong các **tủ máy** (rack), mỗi tủ khoảng 8–64 nút nối bằng mạng của tủ, thường là Ethernet gigabit; các tủ nối với nhau qua **bộ chuyển mạch** (switch) (Leskovec và cộng sự 2020, §2.1.1, tr. 22–23).

::: definition Định nghĩa 02.1 (Cụm máy và hệ thống tệp phân tán)
- Một **cụm máy** (computing cluster) là tập các nút tính toán xếp trong các tủ máy; các nút trong một tủ nối bằng mạng của tủ, các tủ nối bằng mạng liên tủ.
- Một **hệ thống tệp phân tán** (distributed file system, DFS) lưu mỗi tệp thành các **khối** (chunk) cỡ cố định, 64 MB trong GFS và thường 128 MB trong HDFS của Hadoop; mỗi khối có nhiều **bản sao** (replica), thường ba bản, đặt sao cho không phải mọi bản sao nằm trong cùng một tủ.
- Vị trí các khối của mỗi tệp được ghi ở **nút chủ** (master node, name node); nút chủ cũng được nhân bản.
:::

Khối của DFS khác khối của Định nghĩa 01.4: khối đĩa vài kilobyte là đơn vị truyền giữa đĩa và bộ nhớ, còn khối DFS hàng chục megabyte là đơn vị lưu và nhân bản giữa các máy. Ba bản sao của một khối chứa cùng dữ liệu, nên một phép tính đọc khối đó đúng một lần; đọc cả ba bản thì mỗi từ trong khối được đếm ba lần.

![Hai khối A, B, mỗi khối ba bản sao trên bốn máy thuộc hai tủ; bộ chuyển mạch của tủ nối tới bộ chuyển mạch liên tủ.](img/lec-02/note-tu-may-ban-sao.svg)

Khối $\mathrm A$ nằm ở máy 1, 3, 4 và khối $\mathrm B$ ở máy 1, 2, 3; mất máy 1 hay mất cả tủ 1 thì cả hai khối vẫn đọc được.

::: definition Định nghĩa 02.2 (Chi phí truyền thông)
Một **tác vụ** (task) là một đơn vị công việc được giao cho một máy.

- **Chi phí truyền thông** (communication cost) của một tác vụ là kích thước đầu vào của tác vụ đó, đo bằng byte hoặc số bản ghi.
- Chi phí truyền thông của một thuật toán là tổng chi phí truyền thông của mọi tác vụ thực hiện thuật toán.
- Với một công việc gồm tác vụ Map và tác vụ Reduce, gọi $I$ là tổng đầu vào của các tác vụ Map và $H$ là tổng đầu vào của các tác vụ Reduce; chi phí truyền thông của công việc là $C=I+H$.
:::

Đầu vào của một tác vụ được tính cả khi tác vụ đọc khối nằm ngay trên máy của nó, vì khối vẫn phải chuyển từ đĩa vào bộ nhớ. Đầu ra không được tính: đầu ra của một tác vụ là đầu vào của tác vụ sau nên đã được đếm ở đó, và đầu ra cuối thường nhỏ so với đầu vào và dữ liệu trung gian. Chi phí truyền thông thường chi phối chi phí của thuật toán trên cụm máy: thuật toán của mỗi tác vụ thường tuyến tính theo đầu vào, còn mạng, thường một gigabit mỗi giây cho nhiều máy dùng chung, và đĩa chậm hơn nhiều so với bộ xử lý.

Quy ước CS246 mà Bài 01 dẫn (sau Mệnh đề 01.15) đếm thêm đầu ra và đếm dữ liệu trung gian hai lần. Định nghĩa 02.2 không đếm đầu ra và đếm $H$ một lần. Ngoài chi phí truyền thông, ba bài toán còn bị giới hạn bởi bộ nhớ của mỗi tác vụ và bởi **thời gian thực** (wall-clock time), thời gian từ lúc bắt đầu tới lúc có đủ đầu ra.

### 1.2 Đếm từ

Bài toán đầu tiên là đếm, cho mỗi từ, số lần nó xuất hiện trong một kho văn bản nằm trên nhiều máy.

::: definition Định nghĩa 02.3 (Bài toán đếm từ)
**Đầu vào.** $n\ge0$ văn bản $d_1,\ldots,d_n$ nằm trên nhiều máy; mỗi văn bản là một dãy từ $d_i=(w_{i1},\ldots,w_{i\ell_i})$ với $\ell_i\ge0$, sau một quy tắc tách từ cố định.

**Đại lượng.** Với mỗi từ $w$, $c_i(w)$ là số vị trí của $d_i$ mang từ $w$; $\mathcal W$ là tập các từ xuất hiện trong ít nhất một văn bản, và
$$
c(w)=\sum_{i=1}^{n}c_i(w).
$$

**Đầu ra.** Đúng một cặp $(w,c(w))$ cho mỗi $w\in\mathcal W$, không quy định thứ tự. Khi mọi văn bản rỗng, $\mathcal W=\varnothing$ và đầu ra rỗng.

**Giới hạn tài nguyên.** Kho lớn hơn đĩa của một máy; chi phí đo bằng chi phí truyền thông (Định nghĩa 02.2) và thời gian thực.
:::

::: example Ví dụ 02.2 (Hai văn bản)
**Dữ kiện.** $d_1=$ "mèo chó mèo" nằm ở máy 1, $d_2=$ "chó chim" nằm ở máy 2; $\ell_1=3$, $\ell_2=2$.

**Đếm.** $c(\text{mèo})=c_1(\text{mèo})+c_2(\text{mèo})=2+0=2$; $c(\text{chó})=1+1=2$; $c(\text{chim})=0+1=1$.

**Đầu ra.** Ba cặp (mèo, 2), (chó, 2), (chim, 1), theo thứ tự bất kỳ.

**Diễn giải.** Máy 1 biết $c_1(\text{chó})=1$, máy 2 biết $c_2(\text{chó})=1$; không máy nào tự tính được $c(\text{chó})=2$ từ văn bản của mình.
:::

Cách làm thô gom cả kho về một máy rồi đếm. Với kho web của Ví dụ 02.1, riêng việc đọc đã mất khoảng 132 ngày.

Phép đếm theo khóa trên dữ liệu chia cho nhiều máy chạy trong các hệ thống của Google (Dean và Ghemawat 2004, §6):

- trích dữ liệu cho các báo cáo về truy vấn tìm kiếm phổ biến (Google Zeitgeist); xếp hạng độ phổ biến cần số lần mỗi truy vấn xuất hiện, tức một phép đếm theo khóa;
- hệ thống lập chỉ mục cho tìm kiếm web chạy thành chuỗi 5–10 công việc MapReduce trên hơn 20 TB tài liệu (§6.1); tạo chỉ mục đảo (inverted index), cho mỗi từ danh sách các tài liệu chứa nó, là một công việc như vậy (§2.3).

### 1.3 Nhân ma trận–véc-tơ

Bài toán thứ hai là tính $y=Av$ khi các phần tử của ma trận $A$ nằm trên nhiều máy.

::: definition Định nghĩa 02.4 (Bài toán nhân ma trận–véc-tơ)
**Đầu vào.** Ma trận vuông $A=(a_{ij})\in\mathbb R^{N\times N}$, $N\ge1$, lưu thành $n$ bản ghi $(i,j,a_{ij})$ nằm trên nhiều máy, mỗi tọa độ $(i,j)$ nhiều nhất một bản ghi; tọa độ không có bản ghi có $a_{ij}=0$. Véc-tơ $v=(v_1,\ldots,v_N)\in\mathbb R^N$.

**Đầu ra.** $N$ cặp $(i,y_i)$, $1\le i\le N$, với
$$
y_i=\sum_{j=1}^{N}a_{ij}v_j .
$$
Hàng $i$ không có bản ghi nào có $y_i=0$.

**Giới hạn tài nguyên.** Như Định nghĩa 02.3; thêm bộ nhớ của mỗi tác vụ, nhỏ hơn nhiều so với kích thước của $A$. Các phép toán số học được coi là chính xác.
:::

Ma trận thưa chỉ lưu các phần tử khác 0, nên $n$ có thể nhỏ hơn nhiều so với $N^2$; với ma trận đặc, $n=N^2$.

::: example Ví dụ 02.3 (Ma trận $4\times4$)
**Dữ kiện.**
$$
A=\begin{bmatrix}1&2&0&1\\0&1&2&0\\2&0&1&1\\1&1&0&2\end{bmatrix},\qquad v=(1,2,3,4).
$$
Ma trận được lưu đủ 16 bản ghi, kể cả các phần tử bằng 0, nên $n=16$.

**Tính từng hàng.**

- $y_1=1\cdot1+2\cdot2+0\cdot3+1\cdot4=9$;
- $y_2=0\cdot1+1\cdot2+2\cdot3+0\cdot4=8$;
- $y_3=2\cdot1+0\cdot2+1\cdot3+1\cdot4=9$;
- $y_4=1\cdot1+1\cdot2+0\cdot3+2\cdot4=11$.

**Đầu ra.** $(1,9)$, $(2,8)$, $(3,9)$, $(4,11)$, tức $y=(9,8,9,11)$.
:::

Xếp hạng trang web PageRank lặp phép nhân ma trận–véc-tơ; với ma trận liên kết mà một máy tìm kiếm lưu, $N$ cỡ $10^{12}$, mỗi hàng trung bình 10–15 phần tử khác 0, và một ma trận đặc cạnh $10^{12}$ có $10^{24}$ phần tử, không lưu được (Leskovec và cộng sự 2020, §2.3.1, tr. 31).

### 1.4 Nhân hai ma trận

Bài toán thứ ba là tính tích $AB$ khi cả hai ma trận nằm trên nhiều máy.

::: definition Định nghĩa 02.5 (Bài toán nhân hai ma trận)
**Đầu vào.** Hai ma trận vuông, đặc $A=(a_{ij})$, $B=(b_{jk})$ trong $\mathbb R^{N\times N}$, lưu thành các bản ghi $(i,j,a_{ij})$ và $(j,k,b_{jk})$ nằm trên nhiều máy, mỗi bản ghi kèm tên ma trận của nó; mọi tọa độ có bản ghi.

**Đầu ra.** $N^2$ cặp $\big((i,k),(AB)_{ik}\big)$, $1\le i,k\le N$, với
$$
(AB)_{ik}=\sum_{j=1}^{N}a_{ij}b_{jk}.
$$

**Giới hạn tài nguyên.** Như Định nghĩa 02.4: chi phí truyền thông, thời gian thực và bộ nhớ của mỗi tác vụ.
:::

Với ma trận thưa, các bản ghi bằng 0 được bỏ, các phép đếm cặp của chương trở thành cận trên, và ô $(i,k)$ không nhận giá trị nào được điền 0 sau công việc.

::: example Ví dụ 02.4 (Hai ma trận $2\times2$)
**Dữ kiện.**
$$
A=\begin{bmatrix}1&2\\3&4\end{bmatrix},\qquad B=\begin{bmatrix}5&6\\7&8\end{bmatrix}.
$$

**Tính bốn ô.**

- $(AB)_{11}=1\cdot5+2\cdot7=19$;
- $(AB)_{12}=1\cdot6+2\cdot8=22$;
- $(AB)_{21}=3\cdot5+4\cdot7=43$;
- $(AB)_{22}=3\cdot6+4\cdot8=50$.

**Diễn giải.** Phần tử $a_{11}=1$ có mặt trong hai ô $(AB)_{11}$ và $(AB)_{12}$, và $b_{11}=5$ có mặt trong $(AB)_{11}$ và $(AB)_{21}$. Ở Ví dụ 02.3, mỗi bản ghi chỉ góp vào một thành phần $y_i$.
:::

Spark MLlib nhân hai ma trận phân tán `BlockMatrix` bằng phép `multiply`: mỗi khối ma trận con được gửi tới các khối kết quả cần nó, và tham số `numMidDimSplits` chia chỉ số giữa $j$ thành nhóm rồi cộng các tích bộ phận (mã nguồn `BlockMatrix.scala`).

**Câu hỏi tự kiểm tra.**

1. Một tác vụ đọc một khối 64 MB nằm trên đĩa của chính máy nó. Khối đó có được tính vào chi phí truyền thông của Định nghĩa 02.2 không? Giải thích.
2. Trong Ví dụ 02.4, phần tử $b_{21}=7$ góp vào những ô nào của $AB$? Giải thích bằng công thức của $(AB)_{ik}$.

::: solution Lời giải câu hỏi tự kiểm tra
1. Có, 64 MB: đầu vào của tác vụ được tính theo kích thước, không theo nơi nằm, vì khối vẫn phải chuyển từ đĩa vào bộ nhớ.
2. $b_{21}$ có $j=2$, $k=1$, nên xuất hiện trong số hạng $a_{i2}b_{21}$ của $(AB)_{i1}$ với mọi $i$: các ô $(AB)_{11}=1\cdot5+2\cdot7$ và $(AB)_{21}=3\cdot5+4\cdot7$.
:::

Trong cả ba bài toán, không máy nào giữ được toàn bộ dữ liệu.

<!-- note-topic-id: lec-02-topic-02 -->
## 2. Đếm từ bằng một công việc MapReduce

Trên kho web, các lần xuất hiện của một từ phổ biến nằm trên cả nghìn máy, và $c(w)=\sum_ic_i(w)$ cộng đóng góp của mọi máy đó.

### 2.1 Gộp các tổng bộ phận

Phép cộng kết hợp và giao hoán, nên cộng tổng bộ phận ở từng máy rồi cộng các tổng bộ phận cho cùng kết quả, miễn mỗi số hạng góp đúng một lần. Tổng của hai từ khác nhau không phụ thuộc nhau, nên tính được trên hai máy khác nhau.

::: example Ví dụ 02.5 (Cộng sáu số trên ba máy)
**Dữ kiện.** Dãy $a_1,\ldots,a_6=2,4,9,1,3,5$ nằm trên ba máy:

- máy 1 giữ $a_1=2$, $a_4=1$;
- máy 2 giữ $a_2=4$, $a_5=3$;
- máy 3 giữ $a_3=9$, $a_6=5$.

**Tổng bộ phận.** Máy 1 tính $2+1=3$, máy 2 tính $4+3=7$, máy 3 tính $9+5=14$; ba máy tính đồng thời.

**Gộp.** $3+7+14=24$.

**Kiểm tra lại.** Cộng theo thứ tự chỉ số: $2+4+9+1+3+5=24$.
:::

![Ba máy tính tổng bộ phận 3, 7, 14; ba tổng gộp thành 24.](img/lec-02/note-cong-sau-so.svg)

Cách tính cục bộ rồi gộp đúng vì phép cộng cho phép đổi thứ tự các số hạng và đổi cách nhóm chúng.

::: definition Định nghĩa 02.6 (Phép gộp kết hợp, giao hoán)
Cho tập $E$ và phép toán $\oplus:E\times E\to E$.

- $\oplus$ **kết hợp** (associative) khi $(e\oplus e')\oplus e''=e\oplus(e'\oplus e'')$ với mọi $e,e',e''\in E$.
- $\oplus$ **giao hoán** (commutative) khi $e\oplus e'=e'\oplus e$ với mọi $e,e'\in E$.
- Với một dãy hữu hạn khác rỗng $e_1,\ldots,e_\lambda$ trên $E$, **phép gộp của dãy** được định nghĩa từ trái sang phải: $\bigoplus(e_1)=e_1$, và với $\lambda\ge2$, $\bigoplus(e_1,\ldots,e_\lambda)=\bigoplus(e_1,\ldots,e_{\lambda-1})\oplus e_\lambda$.
:::

Phép cộng số nguyên, phép lấy giá trị lớn nhất và phép cộng từng thành phần trên cặp số đều kết hợp, giao hoán và đóng trên miền của chúng. Phép gộp của dãy chỉ được định nghĩa cho dãy khác rỗng: một máy không giữ phần tử nào thì không phát tổng bộ phận.

::: lemma Bổ đề 02.7 (Gộp không phụ thuộc thứ tự và cách nhóm)
**Giả thiết.** $\oplus:E\times E\to E$ kết hợp và giao hoán; $e_1,\ldots,e_\lambda$ là dãy hữu hạn khác rỗng trên $E$.

**Kết luận.**

- (a) Với hai dãy khác rỗng $\mathbf u,\mathbf u'$ và dãy nối $\mathbf u\cdot\mathbf u'$, $\bigoplus(\mathbf u\cdot\mathbf u')=\big(\bigoplus\mathbf u\big)\oplus\big(\bigoplus\mathbf u'\big)$.
- (b) Với mọi hoán vị $\pi$ của $\{1,\ldots,\lambda\}$, $\bigoplus(e_{\pi(1)},\ldots,e_{\pi(\lambda)})=\bigoplus(e_1,\ldots,e_\lambda)$.
- (c) Với mọi phân hoạch $\{1,\ldots,\lambda\}=J_1\cup\cdots\cup J_\sigma$ thành các tập chỉ số khác rỗng, rời nhau, gọi $\bar e_t$ là phép gộp của các $e_i$ với $i\in J_t$; khi đó $\bigoplus(\bar e_1,\ldots,\bar e_\sigma)=\bigoplus(e_1,\ldots,e_\lambda)$.
:::

::: proof
Chứng minh (a) bằng quy nạp theo độ dài dãy; (b) và (c) suy từ (a). Viết gọn $\bar{\mathbf u}=\bigoplus\mathbf u$ cho mỗi dãy khác rỗng $\mathbf u$.

**Gộp hai dãy nối nhau.** Quy nạp theo độ dài $\lambda'$ của $\mathbf u'$. Khi $\lambda'=1$, $\mathbf u'=(e)$ và $\bigoplus(\mathbf u\cdot(e))=\bar{\mathbf u}\oplus e$ theo định nghĩa phép gộp của dãy. Giả sử (a) đúng với mọi $\mathbf u'$ dài $\lambda'-1\ge1$, và $\mathbf u'=\mathbf u''\cdot(e)$ với $\mathbf u''$ dài $\lambda'-1$. Khi đó
$$
\begin{aligned}
\textstyle\bigoplus(\mathbf u\cdot\mathbf u')&=\textstyle\bigoplus(\mathbf u\cdot\mathbf u'')\oplus e&&\text{(định nghĩa)}\\
&=(\bar{\mathbf u}\oplus\bar{\mathbf u}'')\oplus e&&\text{(giả thiết quy nạp)}\\
&=\bar{\mathbf u}\oplus(\bar{\mathbf u}''\oplus e)&&\text{(kết hợp)}\\
&=\bar{\mathbf u}\oplus\bar{\mathbf u}'&&\text{(định nghĩa)}.
\end{aligned}
$$

**Đổi thứ tự.** Mọi hoán vị nhận được từ dãy ban đầu bằng một số lần đổi chỗ hai phần tử kề nhau, nên chỉ cần xét một lần đổi chỗ. Áp (a) hai lần, phép gộp của dãy $\mathbf u\cdot(e,e')\cdot\mathbf u'$ bằng $(\bar{\mathbf u}\oplus(e\oplus e'))\oplus\bar{\mathbf u}'$, bỏ $\bar{\mathbf u}$ hay $\bar{\mathbf u}'$ khi dãy tương ứng rỗng. Vì $e\oplus e'=e'\oplus e$, đổi chỗ $e$ và $e'$ không đổi phép gộp.

**Đổi cách nhóm.** Theo (b), xếp lại dãy sao cho các phần tử có chỉ số trong $J_1$ đứng trước, rồi đến $J_2$, …, $J_\sigma$; phép gộp không đổi. Áp (a) $\sigma-1$ lần cho dãy đã xếp lại, được $\bigoplus(\bar e_1,\ldots,\bar e_\sigma)$. $\square$
:::

Ví dụ 02.5 là trường hợp $E=\mathbb Z$, $\oplus=+$, $\lambda=6$ với ba tập chỉ số $J_1=\{1,4\}$, $J_2=\{2,5\}$, $J_3=\{3,6\}$; ba tổng bộ phận $3,7,14$ là $\bar e_1,\bar e_2,\bar e_3$. Bổ đề cho phép mỗi máy gộp phần của mình theo thứ tự bất kỳ, rồi gộp các kết quả theo thứ tự bất kỳ.

Bỏ một giả thiết thì kết luận hỏng. Phép lấy trung bình hai số $\mathrm{tb}(x,x')=(x+x')/2$ giao hoán nhưng không kết hợp: trên dãy $2,4,9$, $\mathrm{tb}(\mathrm{tb}(2,4),9)=6$ và $\mathrm{tb}(2,\mathrm{tb}(4,9))=4{,}25$, còn trung bình đúng là $15/3=5$. Phép "lấy phần tử đầu" $e\oplus e'=e$ kết hợp nhưng không giao hoán: hai máy giữ $(2)$ và $(4)$ cho kết quả 2 hoặc 4 tùy máy nào báo trước. Nếu $a_1=2$ có bản sao trên hai máy và cả hai được cộng, Ví dụ 02.5 cho 26 thay cho 24.

### 2.2 Hàm Map, nhóm theo khóa, hàm Reduce

Trên một máy, đếm từ trong một tệp lớn hơn bộ nhớ làm được bằng dòng lệnh Unix `words(doc.txt) | sort | uniq -c`, với `words` là chương trình tách từ. MapReduce làm ba bước này trên nhiều máy:

- tách từ chạy song song trên từng phần của kho, mỗi lần xuất hiện của một từ cho một cặp (từ, 1);
- sắp xếp trở thành bước **nhóm theo khóa** (group by key), do hệ thống làm qua mạng: mọi cặp cùng từ, dù phát ở máy nào, được gom về một chỗ;
- đếm chạy song song theo từ.

Bước đầu và bước cuối là hai hàm do người lập trình viết; bước giữa không phụ thuộc bài toán.

::: definition Định nghĩa 02.8 (Hàm Map)
Cho $K_1,V_1$ là miền khóa và miền giá trị của đầu vào, $K_2,V_2$ là miền khóa và miền giá trị trung gian. Với tập $\Omega$, ký hiệu $\Omega^*$ là tập các dãy hữu hạn trên $\Omega$, gồm cả dãy rỗng; một dãy giữ thứ tự và giữ phần tử lặp.

Một **hàm Map** là một hàm $\mathrm{Map}:K_1\times V_1\to(K_2\times V_2)^*$, biến một **cặp khóa–giá trị** (key-value pair) đầu vào thành một dãy **cặp trung gian**. Mỗi lần gọi Map **phát** (emit) các cặp của dãy đó; các khóa phát ra không cần khác nhau.
:::

Trong đếm từ, phần tử đầu vào là cặp (số hiệu văn bản, nội dung), chẳng hạn $(1,d_1)$, và $\mathrm{Map}(1,d_1)$ là dãy (mèo, 1), (chó, 1), (mèo, 1). Đầu ra của Map phải là dãy, vì một tập nhập hai cặp (mèo, 1) thành một và số đếm của mèo thành 1.

::: definition Định nghĩa 02.9 (Hàm Reduce, reducer và công việc MapReduce)
Cho $K_3,V_3$ là miền khóa và miền giá trị của đầu ra.

- Một **hàm Reduce** là một hàm $\mathrm{Reduce}:K_2\times V_2^*\to(K_3\times V_3)^*$, nhận một khóa trung gian $\kappa$ cùng một danh sách giá trị và phát một dãy cặp đầu ra. Một lần áp hàm Reduce cho một khóa cùng danh sách giá trị của khóa đó gọi là một **reducer**.
- Một **công việc MapReduce** (MapReduce job) nhận một dãy cặp đầu vào $X\in(K_1\times V_1)^*$, chạy $m\ge1$ **tác vụ Map** gọi hàm Map và $r\ge1$ **tác vụ Reduce** gọi hàm Reduce.
:::

Reduce nhận cả danh sách giá trị của một khóa: $\mathrm{Reduce}(\text{mèo},[1,1])$ cộng các phần tử và phát (mèo, 2). Một tác vụ Reduce thực hiện một hoặc nhiều reducer, mỗi reducer một khóa.

::: definition Định nghĩa 02.10 (Hàm phân phối và nhóm theo khóa)
Cho $Z$ là dãy mọi cặp trung gian do mọi lần gọi Map phát, theo một thứ tự nào đó.

- Một **hàm phân phối** (partitioning function, partitioner) là một hàm $h:K_2\to\{0,\ldots,r-1\}$; cặp $(\kappa,x)$ được gửi tới tác vụ Reduce số $h(\kappa)$.
- Với mỗi khóa $\kappa$ xuất hiện trong $Z$, **danh sách giá trị** của $\kappa$ là dãy $L_\kappa=[\,x\mid(\kappa,x)\in Z\,]$ gồm mọi giá trị đi cùng $\kappa$ trong $Z$, mỗi lần phát là một phần tử, giữ phần tử lặp. Thứ tự các phần tử của $L_\kappa$ không được quy định.
- **Nhóm theo khóa** là việc tạo các cặp $(\kappa,L_\kappa)$, mỗi khóa phân biệt của $Z$ đúng một cặp, và giao $(\kappa,L_\kappa)$ cho tác vụ $h(\kappa)$. Việc chuyển các cặp trung gian tới tác vụ Reduce còn gọi là **chuyển dữ liệu trung gian** (shuffle).
:::

Hàm phân phối là một hàm băm theo Định nghĩa 01.8 với $r$ thùng, mỗi thùng là một tác vụ Reduce; lựa chọn mặc định là $h(\kappa)=\mathrm{hash}(\kappa)\bmod r$. Hai khóa khác nhau có thể cùng một tác vụ; chúng vẫn là hai nhóm và hai reducer.

![Luồng một công việc: chia đầu vào, chạy Map, phân phối và nhóm theo h, chạy Reduce; cặp (chó, 1) của d₂ tới nhóm (chó, [1, 1]).](img/lec-02/note-luong-mapreduce.svg)

Cặp (chó, 1) phát từ $d_2$ đi tới tác vụ $h(\text{chó})$, nơi nó gặp cặp (chó, 1) phát từ $d_1$.

::: algorithm Thuật toán 02.11 (Công việc MapReduce; áp dụng cho đếm từ)
**Đầu vào.** Dãy cặp $X\in(K_1\times V_1)^*$; hàm MAP, hàm REDUCE; số tác vụ $m,r\ge1$; hàm phân phối $h$. Với đếm từ, $X=((1,d_1),\ldots,(n,d_n))$, MAP là MAP-ĐẾM-TỪ, REDUCE là REDUCE-CỘNG.

**Đầu ra.** Dãy cặp $Y\in(K_3\times V_3)^*$, không quy định thứ tự; với đếm từ, các cặp $(w,c(w))$.

**Giả thiết.** MAP và REDUCE xác định và dừng trên mọi đầu vào.

**Các bước.**

- CÔNG-VIỆC-MAPREDUCE($X$, MAP, REDUCE, $m$, $r$, $h$):
  1. *chia đầu vào:* $X_1,\ldots,X_m\leftarrow$ CHIA-ĐẦU-VÀO($X$, $m$).
  2. *chạy Map:* song song với $p=1,\ldots,m$: $Z_p\leftarrow$ CHẠY-MAP($X_p$, MAP).
  3. *phân phối và nhóm:* $G_0,\ldots,G_{r-1}\leftarrow$ PHÂN-PHỐI-VÀ-NHÓM($Z_1,\ldots,Z_m$, $h$, $r$).
  4. *chạy Reduce:* song song với $z=0,\ldots,r-1$: $Y_z\leftarrow$ CHẠY-REDUCE($G_z$, REDUCE).
  5. Trả $Y$, dãy nối $Y_0,\ldots,Y_{r-1}$.
- CHIA-ĐẦU-VÀO($X$, $m$): chia các vị trí của $X$ thành $m$ đoạn liền nhau $X_1,\ldots,X_m$, có thể rỗng; mỗi vị trí thuộc đúng một đoạn.
- CHẠY-MAP($X_p$, MAP): $Z_p\leftarrow$ dãy rỗng; với mỗi cặp $(\kappa,x)$ của $X_p$, nối dãy MAP($\kappa$, $x$) vào $Z_p$; trả $Z_p$.
- PHÂN-PHỐI-VÀ-NHÓM($Z_1,\ldots,Z_m$, $h$, $r$):
  1. Với mỗi $p$ và mỗi cặp $(\kappa,x)$ của $Z_p$: gửi $(\kappa,x)$ tới tác vụ Reduce $h(\kappa)$, thêm $x$ vào cuối $L_\kappa$ (tạo $L_\kappa$ rỗng khi gặp $\kappa$ lần đầu).
  2. Với mỗi $z$: $G_z\leftarrow$ tập các cặp $(\kappa,L_\kappa)$ có $h(\kappa)=z$; trả $G_0,\ldots,G_{r-1}$.
- CHẠY-REDUCE($G_z$, REDUCE): $Y_z\leftarrow$ dãy rỗng; với mỗi $(\kappa,L_\kappa)\in G_z$, nối dãy REDUCE($\kappa$, $L_\kappa$) vào $Y_z$; trả $Y_z$.
- MAP-ĐẾM-TỪ($i$, $d_i$): với mỗi vị trí của $d_i$, theo thứ tự, phát $(w,1)$ với $w$ là từ ở vị trí đó.
- REDUCE-CỘNG($\kappa$, $L$): $\mathit{tổng}\leftarrow$ phần tử đầu của $L$; với mỗi phần tử $x$ còn lại của $L$, $\mathit{tổng}\leftarrow\mathit{tổng}+x$; phát $(\kappa,\mathit{tổng})$.

**Dừng.** Mỗi hàm con lặp trên một dãy hữu hạn, và mỗi lần gọi MAP, REDUCE dừng.

**Trường hợp biên.** Văn bản rỗng không phát cặp nào; $X$ rỗng cho mọi $Z_p$ rỗng và $Y$ rỗng. REDUCE-CỘNG chỉ được gọi với danh sách khác rỗng, vì một từ không xuất hiện không có nhóm.

**Chi phí.** Mô hình đếm cặp và phép cộng, cho đếm từ:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| chạy Map | $n$ văn bản | $\ell_i$ lần phát | $\sum_i\ell_i$ cặp |
| phân phối và nhóm | $\sum_i\ell_i$ cặp | 1 lần gửi | $\sum_i\ell_i$ cặp gửi |
| chạy Reduce | $\lvert\mathcal W\rvert$ khóa | $c(w)-1$ phép cộng | $\sum_i\ell_i-\lvert\mathcal W\rvert$ phép cộng |
:::

Thao tác quyết định là bước *phân phối và nhóm*: mọi cặp cùng khóa, từ mọi tác vụ Map, đi về một nhóm của một tác vụ Reduce.

::: example Ví dụ 02.6 (Vết chạy đếm từ trên hai văn bản)
**Dữ kiện.** $X=((1,d_1),(2,d_2))$ với $d_1=$ "mèo chó mèo", $d_2=$ "chó chim"; $m=2$, $r=2$. Giả sử $h(\text{mèo})=h(\text{chim})=0$ và $h(\text{chó})=1$.

| Hàm con | Biến | Giá trị |
|---|---|---|
| CHIA-ĐẦU-VÀO | $X_1$; $X_2$ | $((1,d_1))$; $((2,d_2))$ |
| CHẠY-MAP, tác vụ 1 | $Z_1$ | (mèo, 1), (chó, 1), (mèo, 1) |
| CHẠY-MAP, tác vụ 2 | $Z_2$ | (chó, 1), (chim, 1) |
| PHÂN-PHỐI-VÀ-NHÓM | $G_0$ | (mèo, [1, 1]), (chim, [1]) |
| PHÂN-PHỐI-VÀ-NHÓM | $G_1$ | (chó, [1, 1]) |
| CHẠY-REDUCE, tác vụ 0 | $Y_0$ | (mèo, 2), (chim, 1) |
| CHẠY-REDUCE, tác vụ 1 | $Y_1$ | (chó, 2) |

**Đầu ra.** $Y$ gồm (mèo, 2), (chim, 1), (chó, 2).

**Kiểm tra lại.** Đầu ra trùng Ví dụ 02.2. Map phát $3+2=5$ cặp, bằng tổng các số đếm $2+2+1$.
:::

![Phân phối theo h: M₁ và M₂ ghi một tệp cho mỗi tác vụ Reduce; R₀ nhận mèo, mèo, chim; R₁ nhận hai cặp (chó, 1).](img/lec-02/note-phan-phoi-h.svg)

Tác vụ Map 1 (M₁ trên hình) chia $Z_1$ thành một tệp cho mỗi tác vụ Reduce theo $h$, và hai cặp (chó, 1) từ hai tác vụ Map cùng tới R₁, thành nhóm $G_1$ của bảng.

### 2.3 Cài đặt công việc MapReduce

Bản cài đặt Python chạy cả công việc trên một máy, mỗi tác vụ là một lần gọi hàm, để kiểm các vết chạy bằng tay. Gói thực hành `materials/lec-02/code/` chứa các hàm này cùng các phép kiểm (hướng dẫn trong `practice-README.md`). Ba điểm cài đặt:

- một dãy cặp là một `list` các `tuple` `(khóa, giá trị)`; hàm Map và hàm Reduce trả một `list` cặp, có thể rỗng;
- hàm phân phối `h` là một tham số, để vết chạy dùng được $h$ của Ví dụ 02.6; `h_mac_dinh` dùng mã CRC-32 của khóa, cho cùng kết quả ở mọi lần chạy;
- nhóm theo khóa dùng một từ điển cho mỗi tác vụ Reduce, khóa là khóa trung gian, giá trị là danh sách $L_\kappa$.

```python fold
import zlib
from collections import defaultdict


def h_mac_dinh(khoa, r):
    """Hàm phân phối mặc định: CRC-32 của khóa, lấy dư cho r."""
    return zlib.crc32(repr(khoa).encode("utf-8")) % r


def chia_dau_vao(X, m):
    """CHIA-ĐẦU-VÀO: chia X thành m đoạn liền nhau, có thể rỗng."""
    n = len(X)
    return [X[p * n // m:(p + 1) * n // m] for p in range(m)]


def chay_map(X_p, map_fn):
    """CHẠY-MAP: gọi map_fn cho từng cặp của X_p, nối các dãy phát ra."""
    Z_p = []
    for khoa, x in X_p:
        Z_p.extend(map_fn(khoa, x))
    return Z_p


def phan_phoi_va_nhom(Z, h, r):
    """PHÂN-PHỐI-VÀ-NHÓM: gửi (khoa, x) tới tác vụ h(khoa), thêm x vào L_khoa."""
    G = [defaultdict(list) for _ in range(r)]
    for Z_p in Z:
        for khoa, x in Z_p:
            G[h(khoa, r)][khoa].append(x)
    return G


def chay_reduce(G_z, reduce_fn):
    """CHẠY-REDUCE: gọi reduce_fn một lần cho mỗi khóa của G_z."""
    Y_z = []
    for khoa, L_khoa in G_z.items():
        Y_z.extend(reduce_fn(khoa, L_khoa))
    return Y_z
```

Thủ tục khung và hai hàm của bài toán đếm từ:

```python fold
def cong_viec_mapreduce(X, map_fn, reduce_fn, m, r, h=h_mac_dinh,
                       combine_fn=None):
    """CÔNG-VIỆC-MAPREDUCE; combine_fn dùng ở Thuật toán 02.20."""
    cac_phan = chia_dau_vao(X, m)                       # chia đầu vào
    if combine_fn is None:                              # chạy Map
        Z = [chay_map(X_p, map_fn) for X_p in cac_phan]
    else:
        Z = [chay_map_co_combine(X_p, map_fn, combine_fn) for X_p in cac_phan]
    G = phan_phoi_va_nhom(Z, h, r)                      # phân phối và nhóm
    Y = []
    for G_z in G:                                       # chạy Reduce
        Y.extend(chay_reduce(G_z, reduce_fn))
    return Y


def map_dem_tu(i, d_i):
    """MAP-ĐẾM-TỪ: phát (w, 1) cho mỗi lần xuất hiện của từ w trong d_i."""
    return [(w, 1) for w in d_i.split()]


def reduce_cong(khoa, L):
    """REDUCE-CỘNG: tổng bắt đầu từ phần tử đầu, cộng dần các phần tử còn lại."""
    tong = L[0]
    for x in L[1:]:
        tong += x
    return [(khoa, tong)]


if __name__ == "__main__":
    X = [(1, "mèo chó mèo"), (2, "chó chim")]
    h_vi_du = lambda khoa, r: {"mèo": 0, "chim": 0, "chó": 1}[khoa]
    print(cong_viec_mapreduce(X, map_dem_tu, reduce_cong, 2, 2, h_vi_du))
```

Chạy tệp in `[('mèo', 2), ('chim', 1), ('chó', 2)]`, đúng thứ tự của $Y_0$ rồi $Y_1$ trong Ví dụ 02.6. Với `h_mac_dinh`, các cặp có thể nằm ở tác vụ Reduce khác, nên thứ tự in có thể khác, còn ba cặp thì không đổi.

::: remark Nhận xét 02.12 (Trong thực hành: Hadoop Streaming)
Tiện ích Hadoop Streaming của hệ thống mã nguồn mở Hadoop cho phép viết hàm Map và hàm Reduce bằng chương trình bất kỳ đọc dòng từ đầu vào chuẩn và in ra đầu ra chuẩn.

- `mapper.py` đọc từng dòng văn bản và in một dòng `từ<TAB>1` cho mỗi từ, đúng MAP-ĐẾM-TỪ.
- Hadoop làm bước *phân phối và nhóm*: nó chia các dòng cho các tác vụ Reduce theo khóa và sắp xếp chúng, nên các dòng cùng từ tới `reducer.py` liền nhau.
- `reducer.py` đọc các dòng đã sắp, cộng giá trị của mỗi đoạn dòng cùng từ và in `từ<TAB>tổng`, đúng REDUCE-CỘNG trên danh sách $L_w$.

Bộ mã `examples/lec-02/hadoop-compose/` dựng một cụm Hadoop nhỏ trong Docker và chạy đếm từ trên hai tệp chứa $d_1$ và $d_2$, mỗi tệp một tác vụ Map, với $r=2$; đầu ra mong đợi là chim 1, chó 2, mèo 2.
:::

### 2.4 Tính đúng và chi phí của đếm từ

::: proposition Mệnh đề 02.13 (Tính đúng của CÔNG-VIỆC-MAPREDUCE)
**Giả thiết.**

- CHIA-ĐẦU-VÀO đặt mỗi vị trí của $X$ vào đúng một phần.
- $h$ là một hàm: mỗi khóa trung gian có đúng một giá trị $h(\kappa)$.
- REDUCE cho cùng dãy cặp, không kể thứ tự, với mọi thứ tự của danh sách giá trị.

**Kết luận.** Gọi $Z$ là dãy nối các dãy $\mathrm{MAP}(\kappa,x)$ qua mọi cặp $(\kappa,x)$ của $X$, và $L_\kappa$ là danh sách giá trị của khóa $\kappa$ trong $Z$. Không kể thứ tự, đầu ra $Y$ bằng dãy nối các dãy $\mathrm{REDUCE}(\kappa,L_\kappa)$ qua mọi khóa phân biệt $\kappa$ của $Z$, mỗi khóa đúng một lần.
:::

::: proof
*Chia đầu vào và chạy Map.* Mỗi cặp $(\kappa,x)$ của $X$ thuộc đúng một phần $X_p$, nên MAP được gọi trên nó đúng một lần, trong tác vụ $p$. Vì vậy dãy nối $Z_1,\ldots,Z_m$ chứa mỗi dãy $\mathrm{MAP}(\kappa,x)$ đúng một lần, tức nó là một hoán vị của $Z$.

*Phân phối và nhóm.* Mỗi cặp $(\kappa,x)$ của $Z_1,\ldots,Z_m$ được gửi tới đúng một tác vụ, tác vụ $h(\kappa)$. Vì $h$ là một hàm, mọi cặp có khóa $\kappa$ tới cùng một tác vụ, và không tác vụ nào khác nhận khóa $\kappa$. Danh sách mà tác vụ $h(\kappa)$ gom cho $\kappa$ chứa mỗi giá trị phát cùng $\kappa$ đúng một lần, nên nó là một hoán vị $L'_\kappa$ của $L_\kappa$.

*Chạy Reduce.* Mỗi khóa $\kappa$ nằm trong đúng một nhóm, nên REDUCE được gọi đúng một lần cho $\kappa$, trên $L'_\kappa$. Theo giả thiết thứ ba, $\mathrm{REDUCE}(\kappa,L'_\kappa)$ cho cùng các cặp với $\mathrm{REDUCE}(\kappa,L_\kappa)$. Nối các $Y_z$ cho mỗi dãy $\mathrm{REDUCE}(\kappa,L_\kappa)$ đúng một lần. $\square$
:::

Trên hai văn bản của Ví dụ 02.2, bỏ một giả thiết là đủ để đầu ra sai:

- một phần đầu vào đọc cả hai bản sao của khối chứa $d_1$: mèo có bốn cặp (mèo, 1) và số đếm 4;
- $h$ chọn ngẫu nhiên tác vụ cho từng cặp: hai cặp (chó, 1) có thể tới hai tác vụ khác nhau, và đầu ra có hai cặp (chó, 1) thay cho (chó, 2);
- REDUCE phát giá trị đầu tiên của danh sách: đầu ra (mèo, 1), (chó, 1), sai số đếm; khi danh sách có giá trị khác nhau, như $[2,1]$, đầu ra là 2 hay 1 tùy thứ tự gom.

::: corollary Hệ quả 02.14 (Tính đúng của đếm từ)
**Giả thiết.** Như Mệnh đề 02.13, với MAP là MAP-ĐẾM-TỪ và REDUCE là REDUCE-CỘNG.

**Kết luận.** Đầu ra gồm đúng một cặp $(w,c(w))$ cho mỗi $w\in\mathcal W$ và không có cặp nào khác.
:::

::: proof
MAP-ĐẾM-TỪ phát một cặp $(w,1)$ cho mỗi vị trí mang từ $w$ của mỗi văn bản, nên trong $Z$ khóa $w$ đi cùng đúng $\sum_ic_i(w)=c(w)$ giá trị 1, tức $L_w$ là danh sách $c(w)\ge1$ số 1. Khóa của $Z$ là đúng các từ của $\mathcal W$. REDUCE-CỘNG trả tổng các phần tử của danh sách, không phụ thuộc thứ tự theo Bổ đề 02.7(b), nên giả thiết thứ ba của Mệnh đề 02.13 thỏa. Theo mệnh đề đó, đầu ra gồm đúng một cặp $\mathrm{REDUCE\text{-}C\text{Ộ}NG}(w,L_w)=(w,c(w))$ cho mỗi $w\in\mathcal W$. $\square$
:::

::: proposition Mệnh đề 02.15 (Chi phí truyền thông của đếm từ)
**Giả thiết.** Thuật toán 02.11 với MAP-ĐẾM-TỪ và REDUCE-CỘNG.

**Kết luận.** $I=\sum_{i=1}^n\ell_i$, $H=\sum_{i=1}^n\ell_i$, và $C=2\sum_{i=1}^n\ell_i$.
:::

::: proof
Các tác vụ Map đọc các phần $X_1,\ldots,X_m$, mỗi văn bản thuộc đúng một phần, nên $I=\sum_i\ell_i$. MAP-ĐẾM-TỪ phát một cặp cho mỗi từ, nên $\lvert Z\rvert=\sum_i\ell_i$; theo chứng minh của Mệnh đề 02.13, mỗi cặp của $Z$ tới đúng một tác vụ Reduce, nên $H=\lvert Z\rvert$. Cộng hai đại lượng được $C$. $\square$
:::

Trên Ví dụ 02.6, $I=3+2=5$ từ, $H=5$ cặp và $C=10$ bản ghi. Trên kho web, $H$ bằng tổng số từ của 400 TB văn bản.

Chi phí truyền thông không cho biết công việc xong sau bao lâu. Thời gian còn phụ thuộc cách các tác vụ được giao cho các máy.

::: definition Định nghĩa 02.16 (Thời gian pha, thời gian công việc, mức tăng tốc)
Xét một công việc chạy trên $P$ máy, gồm các **pha** nối tiếp: pha sau bắt đầu khi mọi tác vụ của pha trước xong. Trong một pha, các tác vụ được giao cho các máy; mỗi máy chạy lần lượt các tác vụ được giao, các máy chạy song song. Gọi $T_u$ là tổng thời gian các tác vụ mà máy $u$ chạy trong pha.

- **Thời gian pha** là $T_{\text{pha}}=\max_uT_u$, cực đại qua các máy.
- **Thời gian công việc** $T_P$ là tổng thời gian các pha.
- **Mức tăng tốc** (speedup) trên $P$ máy là $S_P=T_1/T_P$.
:::

Thời gian pha là thời gian của máy xong muộn nhất, không phải trung bình, và không phải thời gian của tác vụ dài nhất: bốn máy mất 1, 1, 1, 5 giây cho pha xong sau 5 giây, dù trung bình là 2 giây.

::: proposition Mệnh đề 02.17 (Cộng $n$ số trên $P$ máy)
**Giả thiết.** $n$ số chia đều cho $P$ máy, $P$ chia hết $n$; một phép cộng mất $\tau$ giây; thời gian truyền và điều phối được bỏ qua. Công việc có hai pha: pha Map, mỗi máy cộng $n/P$ số của nó; pha Reduce, một máy cộng $P$ tổng bộ phận.

**Kết luận.**

- (a) $T_P=\big(n/P+P-2\big)\tau$; riêng $T_1=(n-1)\tau$.
- (b) Với $n$ cố định và $P$ chạy trên các số thực dương, $T_P$ nhỏ nhất tại $P=\sqrt n$, với giá trị $(2\sqrt n-2)\tau$.
:::

::: proof
(a) Cộng $n/P$ số cần $n/P-1$ phép cộng; các máy làm đồng thời và cùng khối lượng, nên pha Map mất $(n/P-1)\tau$. Cộng $P$ tổng bộ phận cần $P-1$ phép cộng, nên pha Reduce mất $(P-1)\tau$. Tổng hai pha là $(n/P+P-2)\tau$; với $P=1$ được $(n-1)\tau$.

(b) Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $n/P+P\ge2\sqrt{(n/P)\cdot P}=2\sqrt n$, dấu bằng khi và chỉ khi $n/P=P$, tức $P=\sqrt n$. $\square$
:::

Tổng số phép cộng trên mọi máy là $P(n/P-1)+(P-1)=n-1$, bằng số phép cộng trên một máy; thêm máy chỉ chia lại các phép cộng theo thời gian.

::: example Ví dụ 02.7 (Mười sáu số)
**Dữ kiện.** $n=16$ số, $P\in\{1,2,4,8,16\}$.

**Tính $T_P$ theo Mệnh đề 02.17(a).**

| $P$ | pha Map | pha Reduce | $T_P$ | $S_P=T_1/T_P$ |
|---|---|---|---|---|
| 1 | $15\tau$ | $0$ | $15\tau$ | $1$ |
| 2 | $7\tau$ | $1\tau$ | $8\tau$ | $1{,}875$ |
| 4 | $3\tau$ | $3\tau$ | $6\tau$ | $2{,}5$ |
| 8 | $1\tau$ | $7\tau$ | $8\tau$ | $1{,}875$ |
| 16 | $0$ | $15\tau$ | $15\tau$ | $1$ |

**Diễn giải.** $T_P$ nhỏ nhất tại $P=4=\sqrt{16}$, với $6\tau=(2\cdot4-2)\tau$. Bốn máy chỉ cho mức tăng tốc $2{,}5$, vì pha Reduce mất bằng pha Map.
:::

::: remark Nhận xét 02.18 (Lệch tải)
Trong đếm từ, reducer của từ $w$ nhận $c(w)$ giá trị và làm $c(w)-1$ phép cộng. Độ dài các danh sách giá trị thường chênh nhau rất nhiều giữa các khóa, nên các máy có thời gian $T_u$ chênh lệch lớn, gọi là **lệch tải** (skew). Theo Định nghĩa 02.16, pha Reduce mất ít nhất $(c(w^\ast)-1)\tau$, với $w^\ast$ là từ có số đếm lớn nhất. Giao các khóa cho nhiều tác vụ Reduce một cách ngẫu nhiên, mỗi máy chạy lần lượt nhiều tác vụ, làm các $T_u$ gần nhau hơn.
:::

::: exercise Bài tập 02.1 (Chi phí truyền thông của gộp nhóm; Leskovec và cộng sự 2020, Exercise 2.5.1(c), tr. 59)
Một tệp có $n$ bản ghi, mỗi bản ghi gồm một khóa nhóm $a$, một giá trị $b$ và một trường khác. Thuật toán gộp nhóm theo $a$ với một phép gộp $\theta$ trên $b$ là một công việc MapReduce: hàm Map biến mỗi bản ghi thành cặp $(a,b)$; hàm Reduce áp $\theta$ lên danh sách các $b$ của khóa $a$ và phát $(a,\text{kết quả})$. Tính chi phí truyền thông của thuật toán theo $n$, đo bằng số bản ghi, khi không dùng hàm Combine.
:::

::: hint
Lặp lại chứng minh của Mệnh đề 02.15: mỗi bản ghi cho bao nhiêu cặp, và mỗi cặp tới bao nhiêu tác vụ Reduce?
:::

::: solution
Các tác vụ Map đọc mỗi bản ghi đúng một lần, nên $I=n$. Hàm Map phát đúng một cặp cho mỗi bản ghi, và mỗi cặp được gửi một lần, nên $H=n$. Vậy $C=I+H=2n$, tức $O(n)$.

**Kiểm tra lại.** Với $\theta$ là phép cộng và ba bản ghi có $(a,b)$ là $(1,5),(1,7),(2,4)$, $n=3$: Map phát $(1,5),(1,7),(2,4)$, $H=3$, $C=6$; Reduce phát $(1,12)$ và $(2,4)$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong Ví dụ 02.6, đổi $h$ thành $h(\text{mèo})=h(\text{chó})=h(\text{chim})=0$. Tác vụ Reduce 1 nhận gì, và đầu ra có đổi không?
2. Với $n=36$ số, tính $T_P$ tại $P=3$, $P=6$ và $P=12$ theo Mệnh đề 02.17.
3. Hàm Reduce "trả phần tử lớn nhất của danh sách" có thỏa giả thiết thứ ba của Mệnh đề 02.13 không? Giải thích.

::: solution Lời giải câu hỏi tự kiểm tra
1. Tác vụ Reduce 1 không nhận nhóm nào và phát dãy rỗng; tác vụ 0 nhận ba nhóm. Đầu ra vẫn là (mèo, 2), (chó, 2), (chim, 1), vì Mệnh đề 02.13 chỉ cần $h$ là một hàm.
2. $T_3=(12+3-2)\tau=13\tau$; $T_6=(6+6-2)\tau=10\tau$; $T_{12}=(3+12-2)\tau=13\tau$. Giá trị nhỏ nhất tại $P=6=\sqrt{36}$.
3. Có: phép lấy giá trị lớn nhất kết hợp và giao hoán, nên theo Bổ đề 02.7(b) kết quả không phụ thuộc thứ tự danh sách.
:::

Đếm từ bằng một công việc gửi $H=\sum_i\ell_i$ cặp qua mạng, bằng số từ của kho. Vì tần suất từ theo phân phối Zipf, mỗi tác vụ Map phát hàng trăm hay hàng nghìn cặp (the, 1), và mọi cặp đó đi qua mạng tới cùng một tác vụ Reduce (Dean và Ghemawat 2004, §4.3).

<!-- note-topic-id: lec-02-topic-03 -->
## 3. Gộp cục bộ: hàm Combine và trạng thái gộp

### 3.1 Hàm Combine

Bổ đề 02.7(c) cho phép cộng các giá trị của cùng một khóa theo nhóm bất kỳ, kể cả nhóm gồm các giá trị nằm ở cùng một tác vụ Map. Vì vậy tác vụ Map có thể cộng trước các cặp cùng khóa của chính nó, rồi gửi một cặp (mèo, 2) thay cho hai cặp (mèo, 1).

::: definition Định nghĩa 02.19 (Hàm Combine)
Một **hàm Combine** (combiner) là một hàm $\mathrm{Combine}:K_2\times V_2^*\to(K_2\times V_2)^*$ chạy ở một tác vụ Map, trên các cặp trung gian của tác vụ đó trước khi chúng được gửi đi.

- Một lần gọi nhận một khóa $\kappa$ cùng một danh sách khác rỗng $L$ gồm một số giá trị của $\kappa$ đang chờ gửi ở tác vụ, rồi phát các cặp có cùng khóa $\kappa$ và giá trị trong $V_2$ để thay cho các cặp của $L$.
- Hệ thống có thể gọi Combine không lần, một lần hay nhiều lần, trên các phần bất kỳ của đầu ra một tác vụ Map.
:::

Combine khác Reduce ở hai điểm: trong mô hình của chương, nó chỉ thấy các cặp chờ gửi ở một tác vụ Map, nên hai cặp (chó, 1) từ hai tác vụ Map vẫn chỉ gặp nhau ở Reduce; và nó phát cặp trung gian cùng khóa, cùng kiểu, vì các cặp đó còn đi tiếp tới Reduce. Số lần gọi Combine do hệ thống quyết định, nên kết quả của công việc không được phụ thuộc số lần gọi.

Trường hợp đơn giản nhất gọi Combine một lần cho mỗi khóa trên toàn bộ đầu ra của một tác vụ Map.

::: algorithm Thuật toán 02.20 (Công việc MapReduce có Combine)
**Đầu vào.** Như Thuật toán 02.11, thêm hàm COMBINE. Với đếm từ, COMBINE là REDUCE-CỘNG.

**Đầu ra.** Như Thuật toán 02.11.

**Giả thiết.** COMBINE xác định, dừng, giữ khóa và kiểu giá trị.

**Các bước.**

- CÔNG-VIỆC-MAPREDUCE như Thuật toán 02.11, với bước *chạy Map* gọi CHẠY-MAP-CÓ-COMBINE($X_p$, MAP, COMBINE) thay cho CHẠY-MAP($X_p$, MAP).
- CHẠY-MAP-CÓ-COMBINE($X_p$, MAP, COMBINE):
  1. $Z_p\leftarrow$ CHẠY-MAP($X_p$, MAP).
  2. Với mỗi khóa $\kappa$ của $Z_p$: $M_\kappa\leftarrow$ dãy các giá trị của $\kappa$ trong $Z_p$.
  3. $Z'_p\leftarrow$ dãy nối các dãy COMBINE($\kappa$, $M_\kappa$) qua mọi khóa $\kappa$ của $Z_p$; trả $Z'_p$.

**Dừng.** Như Thuật toán 02.11; COMBINE được gọi một lần cho mỗi khóa phân biệt của $Z_p$.

**Chi phí.** Mỗi tác vụ Map thêm $\lvert Z_p\rvert$ lần đưa giá trị vào danh sách và các lần gọi COMBINE; với đếm từ, $\lvert Z_p\rvert-\lvert\mathcal W(X_p)\rvert$ phép cộng, với $\mathcal W(X_p)$ là tập từ phân biệt của phần $X_p$.
:::

::: example Ví dụ 02.8 (Combine trên hai văn bản)
**Dữ kiện.** Như Ví dụ 02.6: $d_1=$ "mèo chó mèo" ở tác vụ Map 1, $d_2=$ "chó chim" ở tác vụ Map 2; COMBINE là REDUCE-CỘNG.

| Tác vụ | $Z_p$ | Danh sách $M_\kappa$ | $Z'_p$ gửi đi |
|---|---|---|---|
| Map 1 | (mèo, 1), (chó, 1), (mèo, 1) | mèo: [1, 1]; chó: [1] | (mèo, 2), (chó, 1) |
| Map 2 | (chó, 1), (chim, 1) | chó: [1]; chim: [1] | (chó, 1), (chim, 1) |

**Nhóm và Reduce.** $L_{\text{mèo}}=[2]$, $L_{\text{chó}}=[1,1]$, $L_{\text{chim}}=[1]$; Reduce phát (mèo, 2), (chó, 2), (chim, 1).

**Kiểm tra lại.** $H$ giảm từ 5 xuống $2+2=4$ cặp, tức giảm $20\%$. Đầu ra trùng Ví dụ 02.6.
:::

![Combine ở hai tác vụ Map: Map 1 gửi (mèo, 2), (chó, 1); Map 2 gửi (chó, 1), (chim, 1); 5 cặp còn 4.](img/lec-02/note-combine-dem-tu.svg)

Ở tác vụ Map 1, hai cặp (mèo, 1) thành một cặp (mèo, 2); ở tác vụ Map 2, Combine không gộp được gì vì $d_2$ không có từ lặp.

```python fold
def chay_map_co_combine(X_p, map_fn, combine_fn):
    """CHẠY-MAP-CÓ-COMBINE: Map, rồi Combine một lần cho mỗi khóa."""
    Z_p = chay_map(X_p, map_fn)
    M = defaultdict(list)
    for khoa, x in Z_p:
        M[khoa].append(x)
    Z_moi = []
    for khoa, M_khoa in M.items():
        Z_moi.extend(combine_fn(khoa, M_khoa))
    return Z_moi


if __name__ == "__main__":
    X = [(1, "mèo chó mèo"), (2, "chó chim")]
    print(chay_map_co_combine(X[:1], map_dem_tu, reduce_cong))
```

Tệp in `[('mèo', 2), ('chó', 1)]`, dãy $Z'_1$ của Ví dụ 02.8.

Một số bài toán cần thêm một bước biến kết quả gộp thành đầu ra, chẳng hạn chia tổng cho số phần tử khi tính trung bình. Bước đó là một **hàm hoàn tất** (finalizer) $\phi$, áp sau phép gộp.

::: proposition Mệnh đề 02.21 (Combine giữ nguyên kết quả)
**Giả thiết.**

- Các giả thiết của Mệnh đề 02.13.
- $V_2=E$ và $\oplus:E\times E\to E$ kết hợp, giao hoán (Định nghĩa 02.6).
- Có hàm hoàn tất $\phi:E\to V_3$ sao cho với mọi khóa $\kappa$ và mọi danh sách khác rỗng $L$, REDUCE($\kappa$, $L$) phát đúng một cặp $(\kappa,\phi(\bigoplus L))$.
- Mỗi lần gọi COMBINE trên $(\kappa,L)$ phát đúng một cặp $(\kappa,\bigoplus L)$.

**Kết luận.** Với mọi cách hệ thống gọi Combine, kể cả không gọi lần nào, tác vụ Reduce nhận cho khóa $\kappa$ một danh sách $L'_\kappa$ với $\bigoplus L'_\kappa=\bigoplus L_\kappa$, và đầu ra của công việc như khi không có Combine.
:::

::: proof
Chứng minh bằng một bất biến trên danh sách các giá trị của khóa $\kappa$ còn chờ gửi. Gọi $M_\kappa$ là dãy nối, qua mọi tác vụ Map, các giá trị của khóa $\kappa$ đang chờ gửi.

**Bất biến.** $M_\kappa$ khác rỗng và $\bigoplus M_\kappa=\bigoplus L_\kappa$.

**Khởi tạo.** Trước lần gọi Combine đầu tiên, $M_\kappa$ là các giá trị của $\kappa$ do MAP phát, tức một hoán vị của $L_\kappa$; theo Bổ đề 02.7(b), bất biến đúng.

**Duy trì.** Một lần gọi thay một phần khác rỗng $L$ của $M_\kappa$ bằng một phần tử $\bigoplus L$, cùng khóa $\kappa$ và thuộc $E$; gọi $M'_\kappa$ là dãy sau khi thay. Áp Bổ đề 02.7(c) cho phân hoạch gồm nhóm các vị trí của $L$ và các nhóm một phần tử, rồi Bổ đề 02.7(b) để đặt $\bigoplus L$ vào vị trí của nó trong $M'_\kappa$, được $\bigoplus M'_\kappa=\bigoplus M_\kappa$; $M'_\kappa$ chứa $\bigoplus L$ nên khác rỗng.

**Kết thúc.** Số lần gọi Combine hữu hạn, nên khi các cặp được gửi đi, danh sách mà Reduce nhận là $L'_\kappa=M_\kappa$, với $\bigoplus L'_\kappa=\bigoplus L_\kappa$. Khi đó REDUCE($\kappa$, $L'_\kappa$) phát $(\kappa,\phi(\bigoplus L'_\kappa))=(\kappa,\phi(\bigoplus L_\kappa))$, đúng cặp REDUCE($\kappa$, $L_\kappa$) phát. Điều này đúng với mọi khóa, nên theo Mệnh đề 02.13, đầu ra như khi không có Combine. $\square$
:::

Đếm từ là trường hợp $E=\mathbb N$, $\oplus=+$, $\phi$ là hàm đồng nhất, và COMBINE với REDUCE dùng chung hàm REDUCE-CỘNG. Khi Reduce không có dạng $\phi(\bigoplus L)$, đầu ra hỏng: nếu Reduce đếm số phần tử của danh sách còn Combine cộng các giá trị, thì không có Combine $L_{\text{mèo}}=[1,1]$ và Reduce phát 2, có Combine $L_{\text{mèo}}=[2]$ và Reduce phát 1.

::: proposition Mệnh đề 02.22 (Lượng dữ liệu trung gian khi có Combine)
**Giả thiết.** Công việc có Combine; mỗi lần gọi COMBINE phát đúng một cặp, cùng khóa với các giá trị nó nhận. Gọi $\mathcal K(Z_p)$ là tập khóa phân biệt của $Z_p$.

**Kết luận.**

- (a) Với Thuật toán 02.20, $H=\sum_{p=1}^m\lvert\mathcal K(Z_p)\rvert$.
- (b) Với mọi cách gọi Combine, $\sum_{p=1}^m\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$.
:::

::: proof
(a) Thuật toán 02.20 gọi COMBINE một lần cho mỗi khóa của $Z_p$, và mỗi lần gọi phát một cặp.

(b) Mỗi lần gọi Combine thay $\lvert L\rvert\ge1$ cặp bằng một cặp cùng khóa, nên không tăng số cặp chờ gửi; không gọi lần nào thì $H=\lvert Z\rvert$, nên $H\le\lvert Z\rvert$. Cũng vì mỗi lần gọi để lại một cặp của khóa đó, mỗi khóa của $Z_p$ còn ít nhất một cặp ở tác vụ $p$, nên $H\ge\sum_p\lvert\mathcal K(Z_p)\rvert$. $\square$
:::

Với đếm từ, $\mathcal K(Z_p)=\mathcal W(X_p)$ và $\lvert Z\rvert=\sum_i\ell_i$ (Mệnh đề 02.15). Trên Ví dụ 02.8, $\lvert\mathcal W(X_1)\rvert=\lvert\mathcal W(X_2)\rvert=2$, nên $4\le H\le5$; Thuật toán 02.20 đạt cận dưới 4.

### 3.2 Trung bình cộng và trạng thái tổng–số lượng

Bài toán tính trung bình cộng $\mu=\frac1n\sum_{i=1}^na_i$ của $n\ge1$ số nằm trên nhiều máy có cùng dạng với đếm từ: một khóa chung $\kappa_0$ cho mọi số, Reduce gộp cả danh sách.

::: example Ví dụ 02.9 (Combine phát trung bình cục bộ)
**Dữ kiện.** Tác vụ Map 1 giữ $[2,4]$, tác vụ Map 2 giữ $[9]$; trung bình đúng là $\mu=(2+4+9)/3=15/3=5$.

**Tính.** Tác vụ 1 phát $(\kappa_0,(2+4)/2)=(\kappa_0,3)$, tác vụ 2 phát $(\kappa_0,9)$; Reduce lấy trung bình của $[3,9]$ được $6\ne5$.

**Diễn giải.** Trung bình cục bộ 3 mất thông tin rằng nó là trung bình của hai số, nên Reduce cân nó ngang với số 9.
:::

Cặp (tổng, số lượng) giữ đủ thông tin: tác vụ 1 gửi $(6,2)$ thay cho 3, và gộp hai nhóm rời nhau chỉ cần cộng tổng với tổng, số lượng với số lượng.

::: definition Định nghĩa 02.23 (Trạng thái tổng–số lượng)
**Trạng thái tổng–số lượng** của một dãy khác rỗng các số thực là cặp $(s,c)\in E=\mathbb R\times\mathbb N_{\ge1}$, với $s$ là tổng và $c$ là số phần tử của dãy. Trên $E$ đặt
$$
(s,c)\oplus(s',c')=(s+s',\,c+c'),\qquad\phi(s,c)=s/c .
$$
:::

Phép $\oplus$ là phép cộng từng thành phần, nên kết hợp và giao hoán; $\phi$ là hàm hoàn tất của Mệnh đề 02.21. Trạng thái tổng–số lượng là một **trạng thái gộp**: một giá trị trung gian đủ để gộp hai nhóm rời nhau bằng một phép kết hợp, giao hoán, kèm một hàm hoàn tất cho đầu ra.

::: algorithm Thuật toán 02.24 (Trung bình cộng bằng trạng thái tổng–số lượng)
**Đầu vào.** Dãy cặp $X=((1,a_1),\ldots,(n,a_n))$ với $n\ge1$, $a_i\in\mathbb R$; $m$, $r$, $h$ như Thuật toán 02.11.

**Đầu ra.** Một cặp $(\kappa_0,\mu)$ với $\mu=\frac1n\sum_ia_i$.

**Giả thiết.** Như Thuật toán 02.20.

**Các bước.**

- Gọi CÔNG-VIỆC-MAPREDUCE($X$, MAP-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, $m$, $r$, $h$) có Combine theo Thuật toán 02.20, với COMBINE là COMBINE-TRẠNG-THÁI.
- MAP-TRẠNG-THÁI($i$, $a_i$): phát $(\kappa_0,(a_i,1))$.
- COMBINE-TRẠNG-THÁI($\kappa_0$, $L$): phát $(\kappa_0,\bigoplus L)$.
- REDUCE-TRUNG-BÌNH($\kappa_0$, $L$): $(s^\ast,c^\ast)\leftarrow\bigoplus L$; phát $(\kappa_0,s^\ast/c^\ast)$.

**Dừng.** Như Thuật toán 02.11.

**Trường hợp biên.** Với $n=0$ không có cặp trung gian nào, không có nhóm, và đầu ra rỗng: trung bình của dãy rỗng không xác định.

**Chi phí.** $n$ lần phát; $n-1$ lần gộp, mỗi lần hai phép cộng; một phép chia. Với Combine theo Thuật toán 02.20, $H\le m$.
:::

::: example Ví dụ 02.10 (Vết chạy trạng thái tổng–số lượng)
**Dữ kiện.** Như Ví dụ 02.9: tác vụ Map 1 giữ $[2,4]$, tác vụ Map 2 giữ $[9]$.

| Hàm con | Giá trị |
|---|---|
| MAP-TRẠNG-THÁI, tác vụ 1 | $(\kappa_0,(2,1))$, $(\kappa_0,(4,1))$ |
| MAP-TRẠNG-THÁI, tác vụ 2 | $(\kappa_0,(9,1))$ |
| COMBINE-TRẠNG-THÁI, tác vụ 1 | $(\kappa_0,(2+4,\,1+1))=(\kappa_0,(6,2))$ |
| COMBINE-TRẠNG-THÁI, tác vụ 2 | $(\kappa_0,(9,1))$ |
| REDUCE-TRUNG-BÌNH | $L_{\kappa_0}=[(6,2),(9,1)]$; $(6+9,\,2+1)=(15,3)$; phát $(\kappa_0,15/3)=(\kappa_0,5)$ |

**Kiểm tra lại.** Đầu ra là $\mu=5$ của Ví dụ 02.9; $H=2=m$ cặp.
:::

![Hai cách gộp 2, 4, 9: gửi trung bình cục bộ 3 và 9 cho 6; gửi (6, 2) và (9, 1) cho (15, 3), rồi 5.](img/lec-02/note-trang-thai-tong-so-luong.svg)

Nhánh trái mất số lượng ở bước Combine; nhánh phải giữ nó trong thành phần thứ hai của trạng thái. Trong bản cài đặt, trạng thái là một `tuple` `(s, c)`.

```python fold
K0 = "k0"


def gop_trang_thai(L):
    """Phép gộp ⊕ của Định nghĩa 02.23 trên danh sách khác rỗng."""
    s, c = 0, 0
    for s_i, c_i in L:
        s, c = s + s_i, c + c_i
    return (s, c)


def map_trang_thai(i, a_i):
    """MAP-TRẠNG-THÁI: phát (k0, (a_i, 1))."""
    return [(K0, (a_i, 1))]


def combine_trang_thai(khoa, L):
    """COMBINE-TRẠNG-THÁI: phát (khoa, ⊕L)."""
    return [(khoa, gop_trang_thai(L))]


def reduce_trung_binh(khoa, L):
    """REDUCE-TRUNG-BÌNH: gộp các trạng thái rồi chia tổng cho số lượng."""
    s, c = gop_trang_thai(L)
    return [(khoa, s / c)]


if __name__ == "__main__":
    X = [(1, 2), (2, 4), (3, 9)]
    print(cong_viec_mapreduce(X, map_trang_thai, reduce_trung_binh, m=2, r=1,
                              combine_fn=combine_trang_thai))
```

Với $m=2$, `chia_dau_vao` cho tác vụ 1 phần $[(1,2)]$ và tác vụ 2 phần $[(2,4),(3,9)]$, khác cách chia của Ví dụ 02.10; tệp vẫn in `[('k0', 5.0)]`.

::: corollary Hệ quả 02.25 (Tính đúng của trung bình cộng)
**Giả thiết.** Như Mệnh đề 02.13; $n\ge1$.

**Kết luận.** Với mọi cách hệ thống gọi COMBINE-TRẠNG-THÁI, Thuật toán 02.24 phát đúng một cặp $(\kappa_0,\mu)$.
:::

::: proof
Phép $\oplus$ của Định nghĩa 02.23 kết hợp, giao hoán; REDUCE-TRUNG-BÌNH phát $(\kappa_0,\phi(\bigoplus L))$; COMBINE-TRẠNG-THÁI phát đúng một cặp $(\kappa_0,\bigoplus L)$. Các giả thiết của Mệnh đề 02.21 thỏa, nên đầu ra như khi không có Combine.

Không có Combine, $L_{\kappa_0}=[(a_1,1),\ldots,(a_n,1)]$, khác rỗng vì $n\ge1$, và $\bigoplus L_{\kappa_0}=(\sum_ia_i,\,n)$. REDUCE-TRUNG-BÌNH phát $(\kappa_0,\sum_ia_i/n)=(\kappa_0,\mu)$. $\square$
:::

::: remark Nhận xét 02.26 (Trong thực hành: Combine trong Hadoop và Spark)
- Hadoop khai báo Combine bằng `Job.setCombinerClass`, hay bằng tham số `-combiner` của Hadoop Streaming. Tài liệu "MapReduce Tutorial" của Hadoop không bảo đảm mỗi bản ghi đi qua Combine, và Combine có thể chạy ở nhiều lượt ghi tràn ra đĩa, kể cả ở phía tác vụ Reduce khi trộn các đầu ra Map đã nhận. Lập luận của Mệnh đề 02.21 vẫn áp dụng, vì mỗi lần gọi vẫn thay một phần $L$ của các giá trị cùng khóa bằng $\bigoplus L$.
- Bộ mã `examples/lec-02/hadoop-compose/` dùng `reducer.py` làm cả Combine lẫn Reduce. Khi Combine chạy một lần ở mỗi tác vụ Map trên hai văn bản, các bộ đếm Map output records, Combine output records và Reduce output records của Hadoop bằng $\sum_i\ell_i=5$, $\sum_p\lvert\mathcal W(X_p)\rvert=4$ và $\lvert\mathcal W\rvert=3$.
- Spark gộp các giá trị cùng khóa ở phía tác vụ Map khi dùng `reduceByKey`; `aggregateByKey` nhận một giá trị khởi tạo và hai hàm gộp, nên trạng thái có thể khác kiểu giá trị, như cặp $(s,c)$ của Định nghĩa 02.23.
:::

**Câu hỏi tự kiểm tra.**

1. Combine của Thuật toán 02.24 phát gì khi tác vụ Map giữ ba số $1,3,8$?
2. Bài toán tìm giá trị lớn nhất của một dãy có cần trạng thái gộp riêng không? Nêu $E$, $\oplus$, $\phi$.
3. Trong Ví dụ 02.8, nếu hệ thống không gọi Combine ở tác vụ Map 1 nhưng gọi ở tác vụ Map 2 thì $H$ bằng bao nhiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. $(\kappa_0,(1+3+8,\,3))=(\kappa_0,(12,3))$.
2. Không: $\max$ kết hợp và giao hoán, nên $E=\mathbb R$, $\oplus=\max$, $\phi$ là hàm đồng nhất, và Combine dùng chính hàm Reduce.
3. Tác vụ 1 gửi 3 cặp, tác vụ 2 gửi 2 cặp, $H=5$; giá trị này nằm trong khoảng $4\le H\le5$ của Mệnh đề 02.22(b).
:::

Với đếm từ và trung bình cộng, mỗi cặp trung gian góp vào một thành phần của đầu ra và có một khóa sẵn: từ, hay khóa chung $\kappa_0$. Trong tích $y=Av$, phần tử $a_{ij}$ chỉ góp vào $y_i$ sau khi nhân với $v_j$, và $v$ có $N$ thành phần mà mỗi tác vụ Map cần đọc, với $N$ cỡ $10^{12}$ ở ma trận liên kết web.

<!-- note-topic-id: lec-02-topic-04 -->
## 4. Nhân ma trận–véc-tơ theo hàng

Ví dụ 02.3 tính $y=(9,8,9,11)$ trên một máy. Khi $A$ có $10^{12}$ hàng, mỗi hàng 10–15 phần tử khác 0, các bản ghi của một hàng có thể nằm ở nhiều máy, như các lần xuất hiện của một từ.

### 4.1 Khóa theo hàng

Thành phần $y_i=\sum_ja_{ij}v_j$ có dạng $c(w)=\sum_ic_i(w)$ của đếm từ, với hàng $i$ ở vị trí của từ $w$ và tích $a_{ij}v_j$ ở vị trí của số đếm. Mỗi bản ghi $(i,j,a_{ij})$ góp vào đúng một thành phần $y_i$, và số hạng đó chỉ cần $a_{ij}$ và $v_j$. Một phần đầu vào có thể chứa bản ghi ở mọi cột, nên mọi tác vụ có thể cần mọi thành phần của $v$.

Thuật toán tương tự đếm từ, nhưng khác ở khóa và giá trị: khóa là chỉ số hàng $i$, giá trị là tích $a_{ij}v_j$, và mỗi tác vụ Map đọc $v$ vào bộ nhớ một lần. Combine và Reduce đều là REDUCE-CỘNG.

::: algorithm Thuật toán 02.27 (Nhân ma trận–véc-tơ theo hàng)
**Đầu vào.** Các bản ghi $(i,j,a_{ij})$ của $A$ theo Định nghĩa 02.4, viết thành dãy cặp $X=\big(((i,j),(i,j,a_{ij}))\big)$; véc-tơ $v\in\mathbb R^N$; $m$, $r$, $h$.

**Đầu ra.** Véc-tơ $y=Av$.

**Giả thiết.** Mỗi tác vụ Map giữ được $N$ thành phần của $v$ trong bộ nhớ.

**Các bước.**

- NHÂN-MA-TRẬN-VÉC-TƠ($X$, $v$, $m$, $r$, $h$):
  1. *chạy công việc:* $Y\leftarrow$ CÔNG-VIỆC-MAPREDUCE($X$, MAP-TÍCH, REDUCE-CỘNG, $m$, $r$, $h$) có Combine theo Thuật toán 02.20, với COMBINE là REDUCE-CỘNG.
  2. *điền hàng vắng:* $y\leftarrow(0,\ldots,0)$; với mỗi cặp $(i,x)$ của $Y$, $y_i\leftarrow x$; trả $y$.
- MAP-TÍCH($(i,j)$, $(i,j,a_{ij})$): ở lần gọi đầu tiên trong tác vụ, đọc $v$ vào bộ nhớ; phát $(i,a_{ij}v_j)$.

**Dừng.** Như Thuật toán 02.11; bước *điền hàng vắng* duyệt $Y$ một lần.

**Trường hợp biên.** Hàng toàn số 0 không có bản ghi, không có nhóm và không có cặp trong $Y$; bước *điền hàng vắng* cho nó $y_i=0$.

**Chi phí.** $n$ phép nhân ở các tác vụ Map; với Combine theo Thuật toán 02.20, $n-\lvert Y\rvert$ phép cộng trên mọi máy.
:::

Thao tác quyết định là chọn khóa: khóa $i$ đưa mọi số hạng của $y_i$ về một reducer, và Reduce chỉ còn cộng.

::: example Ví dụ 02.11 (Vết chạy trên ma trận $4\times4$)
**Dữ kiện.** $A$ và $v=(1,2,3,4)$ của Ví dụ 02.3; $m=4$ phần, mỗi phần là một khối con $2\times2$: $A_{11}$ (hàng 1–2, cột 1–2), $A_{12}$ (hàng 1–2, cột 3–4), $A_{21}$ (hàng 3–4, cột 1–2), $A_{22}$ (hàng 3–4, cột 3–4).

| Tác vụ Map | Các tích $a_{ij}v_j$ phát ra | Sau Combine |
|---|---|---|
| $A_{11}$ | $(1,1\cdot1)$, $(1,2\cdot2)$, $(2,0\cdot1)$, $(2,1\cdot2)$ | $(1,5)$, $(2,2)$ |
| $A_{12}$ | $(1,0\cdot3)$, $(1,1\cdot4)$, $(2,2\cdot3)$, $(2,0\cdot4)$ | $(1,4)$, $(2,6)$ |
| $A_{21}$ | $(3,2\cdot1)$, $(3,0\cdot2)$, $(4,1\cdot1)$, $(4,1\cdot2)$ | $(3,2)$, $(4,3)$ |
| $A_{22}$ | $(3,1\cdot3)$, $(3,1\cdot4)$, $(4,0\cdot3)$, $(4,2\cdot4)$ | $(3,7)$, $(4,8)$ |

**Nhóm và Reduce.** $L_1=[5,4]$, $L_2=[2,6]$, $L_3=[2,7]$, $L_4=[3,8]$; Reduce phát $(1,9)$, $(2,8)$, $(3,9)$, $(4,11)$.

**Kiểm tra lại.** $y=(9,8,9,11)$, trùng Ví dụ 02.3. Map phát 16 cặp, Combine còn 8.
:::

![Bốn khối con của A, mỗi khối Combine thành hai tổng bộ phận; Reduce theo hàng cho y = (9, 8, 9, 11).](img/lec-02/note-ma-tran-khoi.svg)

Mỗi khóa hàng nhận đúng hai tổng bộ phận, một từ mỗi khối con mà hàng đó cắt qua: $5$ từ $A_{11}$ và $4$ từ $A_{12}$ cho $i=1$.

Hàm `map_tich(v)` trả một hàm Map đã giữ $v$, ứng với việc tác vụ đọc $v$ một lần; $v$ là từ điển $\{j:v_j\}$, nên cũng có thể là một đoạn của véc-tơ.

```python fold
def map_tich(v):
    """MAP-TÍCH: hàm Map đã đọc v (từ điển j -> v_j); phát (i, a_ij * v_j)."""
    def map_fn(khoa, ban_ghi):
        i, j, a_ij = ban_ghi
        return [(i, a_ij * v[j])]
    return map_fn


def nhan_ma_tran_vec_to(ban_ghi, v, m, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-VÉC-TƠ: chạy công việc có Combine, rồi điền hàng vắng."""
    X = [((i, j), (i, j, a)) for (i, j, a) in ban_ghi]
    v_dict = {j + 1: v_j for j, v_j in enumerate(v)}
    Y = cong_viec_mapreduce(X, map_tich(v_dict), reduce_cong, m, r, h,
                            combine_fn=reduce_cong)      # chạy công việc
    y = [0] * len(v)                                     # điền hàng vắng
    for i, y_i in Y:
        y[i - 1] = y_i
    return y


def ban_ghi_theo_khoi(A, b):
    """Liệt kê bản ghi (i, j, a_ij) theo từng khối con b x b, chỉ số từ 1."""
    N = len(A)
    ket_qua = []
    for I in range(0, N, b):
        for J in range(0, N, b):
            for i in range(I, I + b):
                for j in range(J, J + b):
                    ket_qua.append((i + 1, j + 1, A[i][j]))
    return ket_qua


if __name__ == "__main__":
    A = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
    print(nhan_ma_tran_vec_to(ban_ghi_theo_khoi(A, 2), [1, 2, 3, 4], m=4))
```

Bản ghi được liệt kê theo khối, nên `chia_dau_vao` với $m=4$ cho đúng bốn khối của Ví dụ 02.11; tệp in `[9, 8, 9, 11]`.

::: remark Nhận xét 02.28 (Trong thực hành: ma trận thưa)
`CoordinateMatrix` của Spark MLlib lưu ma trận thành các bộ (hàng, cột, giá trị), đúng dạng bản ghi của Thuật toán 02.27.
:::

### 4.2 Tính đúng và chi phí của nhân theo hàng

::: proposition Mệnh đề 02.29 (Tính đúng của nhân ma trận–véc-tơ)
**Giả thiết.** Như Mệnh đề 02.13, thêm giả thiết của Thuật toán 02.27; phép toán số học chính xác.

**Kết luận.** Thuật toán 02.27 trả $y$ với $y_i=\sum_{j=1}^Na_{ij}v_j$ cho mọi $1\le i\le N$.
:::

::: proof
*Chạy công việc.* Mỗi bản ghi $(i,j,a_{ij})$ nằm trong đúng một phần, và MAP-TÍCH phát cho nó đúng một cặp $(i,a_{ij}v_j)$; với hàng $i$ có bản ghi, $L_i$ gồm các tích $a_{ij}v_j$ của mọi bản ghi của hàng $i$. COMBINE và REDUCE là REDUCE-CỘNG, tức Mệnh đề 02.21 với $\oplus=+$ và $\phi$ đồng nhất; theo mệnh đề đó và Mệnh đề 02.13, $Y$ có đúng một cặp $(i,\sum_{x\in L_i}x)$ cho mỗi hàng $i$ có bản ghi. Tọa độ không có bản ghi có $a_{ij}=0$, nên tổng đó bằng $\sum_{j=1}^Na_{ij}v_j$.

*Điền hàng vắng.* Hàng không có bản ghi nào có $a_{ij}=0$ với mọi $j$, nên $y_i=0=\sum_ja_{ij}v_j$; bước cuối gán đúng giá trị này. $\square$
:::

::: proposition Mệnh đề 02.30 (Chi phí của nhân ma trận–véc-tơ)
**Giả thiết.** Thuật toán 02.27 với $n$ bản ghi chia thành $m$ phần; một thành phần của $v$ là một bản ghi.

**Kết luận.**

- (a) $I=n+mN$.
- (b) Không có Combine, $H=n$; với Combine theo Thuật toán 02.20, $H$ bằng tổng, qua các phần, số hàng phân biệt có bản ghi trong phần đó.
- (c) Mỗi tác vụ Map giữ $N$ thành phần của $v$ trong bộ nhớ; các tác vụ làm tổng cộng $n$ phép nhân.
:::

::: proof
(a) Tác vụ thứ $p$ đọc các bản ghi của phần $X_p$ và cả $N$ thành phần của $v$; cộng qua $m$ tác vụ được $n+mN$.

(b) MAP-TÍCH phát một cặp cho mỗi bản ghi, nên không có Combine $H=n$. Với Combine theo Thuật toán 02.20, khóa của $Z_p$ là các hàng phân biệt có bản ghi trong phần $X_p$, và theo Mệnh đề 02.22(a), tác vụ gửi đúng một cặp cho mỗi khóa đó.

(c) Mỗi bản ghi cho một phép nhân $a_{ij}v_j$. $\square$
:::

::: example Ví dụ 02.12 (Chi phí trên ma trận $4\times4$)
**Dữ kiện.** Như Ví dụ 02.11: $n=16$, $m=4$, $N=4$.

**Tính $I$.** $I=n+mN=16+4\cdot4=32$; một nửa $I$ là bốn bản sao của $v$.

**Tính $H$.** Không có Combine, $H=16$; có Combine, mỗi khối cắt 2 hàng nên $H=4\cdot2=8$.
:::

::: exercise Bài tập 02.2 (Ma trận chữ nhật; Leskovec và cộng sự 2020, Exercise 2.3.2, tr. 40)
Thuật toán 02.27 giả sử $A$ vuông. Tổng quát hóa thuật toán cho ma trận $A$ cỡ $N_1\times N_2$, với $N_1$ hàng và $N_2$ cột.
:::

::: hint
Xác định độ dài của $v$ và của $y$, rồi xem khóa, giá trị và bước *điền hàng vắng* dùng chỉ số nào.
:::

::: solution
Với $A\in\mathbb R^{N_1\times N_2}$, tích $Av$ chỉ xác định khi $v\in\mathbb R^{N_2}$, và $y=Av\in\mathbb R^{N_1}$ với $y_i=\sum_{j=1}^{N_2}a_{ij}v_j$, $1\le i\le N_1$.

- MAP-TÍCH không đổi: đọc $v$ gồm $N_2$ thành phần, phát $(i,a_{ij}v_j)$ cho mỗi bản ghi; khóa $i$ chạy từ 1 đến $N_1$.
- COMBINE và REDUCE không đổi: REDUCE-CỘNG.
- Bước *điền hàng vắng* tạo $y$ gồm $N_1$ số 0 rồi gán các $y_i$ của $Y$.

Theo Mệnh đề 02.30, $I=n+mN_2$ và bộ nhớ mỗi tác vụ Map là $N_2$ thành phần; $H$ không đổi.

**Kiểm tra lại.** Với $A=\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}$, $N_1=2$, $N_2=3$, $v=(1,1,1)$: Map phát $(1,1),(1,2),(1,3),(2,4),(2,5),(2,6)$; Reduce cho $y=(6,15)$, đúng bằng tổng từng hàng.
:::

**Câu hỏi tự kiểm tra.**

1. Ví dụ 02.11 chia thành $m=8$ phần, mỗi phần nửa khối. $I$ bằng bao nhiêu?
2. Khi mỗi phần là trọn một số hàng của $A$, Combine cho $H$ bằng bao nhiêu trên ma trận $4\times4$?
3. Với khóa cột, nhóm của cột 4 trong Ví dụ 02.11 chứa những giá trị nào, tổng bằng bao nhiêu, và tổng đó có bằng $y_4$ không?

::: solution Lời giải câu hỏi tự kiểm tra
1. $I=16+8\cdot4=48$: mỗi tác vụ vẫn đọc cả $v$.
2. Mỗi hàng nằm trong đúng một phần, nên theo Mệnh đề 02.30(b), $H=4$, một cặp cho mỗi hàng.
3. Cột 4 có $a_{14},a_{24},a_{34},a_{44}=1,0,1,2$ và $v_4=4$, nên nhóm là $[4,0,4,8]$, tổng 16; $y_4=11$, nên tổng của nhóm không phải $y_4$.
:::

Giả sử mỗi máy có 64 GB bộ nhớ. Thuật toán 02.27 cần mỗi tác vụ Map giữ cả $v$; với $N=10^{12}$ và 8 byte mỗi thành phần, $v$ chiếm $8\cdot10^{12}$ byte, tức 8 TB, gấp 125 lần bộ nhớ đó.

<!-- note-topic-id: lec-02-topic-05 -->
## 5. Chia dải khi véc-tơ không vừa bộ nhớ

Trong Ví dụ 02.11, tác vụ của khối $A_{11}$ đọc cả bốn thành phần của $v$ nhưng chỉ dùng $v_1$ và $v_2$. Bản ghi ở cột $j$ chỉ cần $v_j$; nếu một phần đầu vào chỉ chứa các cột $1,\ldots,N/\beta$, tác vụ của nó chỉ cần $N/\beta$ thành phần đầu của $v$. Chia các cột của $A$ thành $\beta$ dải liền nhau cùng bề rộng, và chia $v$ thành $\beta$ đoạn tương ứng.

::: algorithm Thuật toán 02.31 (Nhân ma trận–véc-tơ theo dải dọc)
**Đầu vào.** Như Thuật toán 02.27; số dải $\beta$ chia hết $N$; số phần $m_\delta\ge1$ cho mỗi dải $\delta$, $\sum_\delta m_\delta=m$.

**Đầu ra.** $y=Av$.

**Giả thiết.** Mỗi tác vụ Map giữ được $N/\beta$ thành phần của $v$ trong bộ nhớ.

**Các bước.**

- CHIA-DẢI($X$, $v$, $\beta$): với $\delta=1,\ldots,\beta$, dải $X^{(\delta)}$ gồm các bản ghi $(i,j,a_{ij})$ có $\lceil j\beta/N\rceil=\delta$, và đoạn $v^{(\delta)}=(v_j)_{\lceil j\beta/N\rceil=\delta}$ gồm $N/\beta$ thành phần; trả các cặp $(X^{(\delta)},v^{(\delta)})$.
- NHÂN-THEO-DẢI($X$, $v$, $\beta$, $m_1,\ldots,m_\beta$, $r$, $h$):
  1. *chia dải:* $(X^{(1)},v^{(1)}),\ldots,(X^{(\beta)},v^{(\beta)})\leftarrow$ CHIA-DẢI($X$, $v$, $\beta$).
  2. *chia đầu vào:* với mỗi $\delta$, chia $X^{(\delta)}$ thành $m_\delta$ phần bằng CHIA-ĐẦU-VÀO.
  3. *chạy Map:* mỗi phần của dải $\delta$ chạy CHẠY-MAP-CÓ-COMBINE với MAP-TÍCH đọc $v^{(\delta)}$ thay cho $v$, và COMBINE là REDUCE-CỘNG.
  4. *phân phối và nhóm*, *chạy Reduce*, *điền hàng vắng:* như Thuật toán 02.27.

**Dừng.** Như Thuật toán 02.27; CHIA-DẢI duyệt các bản ghi một lần.

**Chi phí.** Như Thuật toán 02.27: $n$ phép nhân.
:::

::: example Ví dụ 02.13 (Hai dải trên ma trận $4\times4$)
**Dữ kiện.** $A$, $v$ của Ví dụ 02.3; $\beta=2$; mỗi dải chia thành $m_\delta=2$ phần theo hàng.

**Chia dải.** Bản ghi ở cột $j$ thuộc dải $\lceil2j/4\rceil$: cột 1 và 2 cho dải 1, cột 3 và 4 cho dải 2. Dải 1 gồm hai khối $A_{11}$, $A_{21}$ với $v^{(1)}=(1,2)$; dải 2 gồm $A_{12}$, $A_{22}$ với $v^{(2)}=(3,4)$.

**Chạy Map.** Bốn tác vụ phát đúng các cặp của bảng trong Ví dụ 02.11, và sau Combine cùng 8 cặp; $y=(9,8,9,11)$.

**Tính $I$.** Mỗi tác vụ đọc 4 bản ghi và 2 thành phần của $v$: $I=16+4\cdot2=24$, so với 32 của Ví dụ 02.12.

**Quy mô.** Với $N=10^{12}$, 8 byte mỗi thành phần và 64 GB bộ nhớ mỗi máy, đoạn $v^{(\delta)}$ vừa bộ nhớ khi $8N/\beta\le6{,}4\cdot10^{10}$, tức $\beta\ge8\cdot10^{12}/(6{,}4\cdot10^{10})=125$.
:::

![Hai dải cột của A; tác vụ của dải 1 đọc v⁽¹⁾ = (1, 2), dải 2 đọc v⁽²⁾ = (3, 4); I giảm từ 32 xuống 24.](img/lec-02/note-chia-dai.svg)

Mỗi tác vụ Map đọc đoạn $v$ cùng màu với dải của nó; hai tác vụ của dải 1 đọc $v^{(1)}=(1,2)$, không đọc $v_3$, $v_4$.

Bản cài đặt dùng lại `map_tich`, `chay_map_co_combine`, `phan_phoi_va_nhom` và `chay_reduce`; chỉ số dải $\lceil j\beta/N\rceil$ được tính bằng phép chia nguyên `(j * beta + N - 1) // N`.

```python fold
def chia_dai(ban_ghi, v, beta):
    """CHIA-DẢI: dải delta gồm bản ghi có ceil(j*beta/N) = delta, kèm v^(delta)."""
    N = len(v)
    dai = lambda j: (j * beta + N - 1) // N
    cac_dai = []
    for delta in range(1, beta + 1):
        X_d = [((i, j), (i, j, a)) for (i, j, a) in ban_ghi if dai(j) == delta]
        v_d = {j: v[j - 1] for j in range(1, N + 1) if dai(j) == delta}
        cac_dai.append((X_d, v_d))
    return cac_dai


def nhan_theo_dai(ban_ghi, v, beta, m_moi_dai, r=2, h=h_mac_dinh):
    """NHÂN-THEO-DẢI: mỗi tác vụ Map chỉ đọc đoạn v^(delta) của dải mình."""
    Z = []
    for X_d, v_d in chia_dai(ban_ghi, v, beta):              # chia dải
        for X_p in chia_dau_vao(X_d, m_moi_dai):             # chia đầu vào
            Z.append(chay_map_co_combine(X_p, map_tich(v_d), reduce_cong))
    G = phan_phoi_va_nhom(Z, h, r)                           # phân phối và nhóm
    y = [0] * len(v)                                         # điền hàng vắng
    for G_z in G:
        for i, y_i in chay_reduce(G_z, reduce_cong):         # chạy Reduce
            y[i - 1] = y_i
    return y


if __name__ == "__main__":
    A = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
    print(nhan_theo_dai(ban_ghi_theo_khoi(A, 2), [1, 2, 3, 4], beta=2,
                        m_moi_dai=2))
```

Dải 1 nhận các bản ghi của $A_{11}$ rồi $A_{21}$, nên hai phần của nó là hai khối đó, như Ví dụ 02.13; tệp in `[9, 8, 9, 11]`.

Chỉ bước *chạy Map* đổi: tác vụ của dải $\delta$ đọc $v^{(\delta)}$ thay cho cả $v$. Hàm Map, hàm Reduce, khóa và giá trị giữ nguyên, nên mỗi bản ghi phát đúng cặp $(i,a_{ij}v_j)$ như Thuật toán 02.27, vì $v_j$ nằm trong đoạn $v^{(\delta)}$ của dải chứa nó. Theo Mệnh đề 02.29, Thuật toán 02.31 trả đúng $y$.

::: proposition Mệnh đề 02.32 (Chi phí của chia dải)
**Giả thiết.** Thuật toán 02.31 với $m$ phần tổng cộng; kích thước đo như Mệnh đề 02.30.

**Kết luận.** $I=n+mN/\beta$; $H$ như Mệnh đề 02.30(b); mỗi tác vụ Map giữ $N/\beta$ thành phần của $v$.
:::

::: proof
Mỗi tác vụ đọc các bản ghi của phần nó và $N/\beta$ thành phần của đoạn $v^{(\delta)}$; cộng qua $m$ tác vụ được $n+mN/\beta$. Mỗi bản ghi vẫn phát đúng một cặp với khóa $i$, và Combine gộp theo hàng như trước, nên $H$ đếm như Mệnh đề 02.30(b). $\square$
:::

Chia dải giảm phần $mN$ của $I$ đi $\beta$ lần và giảm bộ nhớ mỗi tác vụ đi $\beta$ lần, nhưng không giảm $H$. So với cách chia mà mỗi phần là trọn một số hàng, Combine cho $H$ lớn hơn: một hàng có bản ghi ở cả $\beta$ dải cho ít nhất $\beta$ tổng bộ phận, một từ mỗi dải.

::: exercise Bài tập 02.3 (Chi phí truyền thông của nhân ma trận–véc-tơ theo dải; Leskovec và cộng sự 2020, Exercise 2.5.1(a), tr. 59)
Tính chi phí truyền thông của thuật toán nhân ma trận–véc-tơ theo dải dọc (Thuật toán 02.31) theo $n$, $N$, $\beta$ và số tác vụ Map $m$, đo bằng số bản ghi, khi không dùng hàm Combine.
:::

::: hint
Tách $C=I+H$: mỗi tác vụ Map đọc những gì, và mỗi bản ghi phát bao nhiêu cặp?
:::

::: solution
Theo Mệnh đề 02.32, các tác vụ Map đọc $n$ bản ghi và $m$ đoạn $v^{(\delta)}$, mỗi đoạn $N/\beta$ thành phần, nên $I=n+mN/\beta$. Không có Combine, mỗi bản ghi phát một cặp, nên $H=n$. Vậy $C=2n+mN/\beta$.

Khi mỗi dải là một phần, $m=\beta$ và $C=2n+N$: mỗi thành phần của $v$ được đọc đúng một lần.

**Kiểm tra lại.** Ví dụ 02.13: $n=16$, $m=4$, $N=4$, $\beta=2$ cho $C=32+4\cdot4/2=40$, gồm $I=24$ và $H=16$.
:::

**Câu hỏi tự kiểm tra.**

1. Với cùng giả thiết của Ví dụ 02.13 nhưng mỗi máy có 32 GB bộ nhớ, $\beta$ nhỏ nhất là bao nhiêu?
2. Trên ma trận $4\times4$ của Ví dụ 02.3 với $\beta=4$, mỗi dải một phần, tính $I$ và $H$ khi có Combine.

::: solution Lời giải câu hỏi tự kiểm tra
1. $\beta\ge8\cdot10^{12}/(3{,}2\cdot10^{10})=250$.
2. $m=4$, $N/\beta=1$: $I=16+4\cdot1=20$. Mỗi phần là một cột, chứa đúng một bản ghi của mỗi hàng, nên Combine không gộp được gì: $H=16$, bằng $H$ khi không có Combine.
:::

Thuật toán của Mục 4 và Mục 5 phát đúng một cặp cho mỗi bản ghi, vì mỗi bản ghi góp vào đúng một thành phần $y_i$. Khi một phần tử đầu vào góp vào nhiều thành phần của đầu ra, một cặp không còn đủ: trong tích $AB$ cấp $N=1000$, mỗi phần tử góp vào 1000 ô.

<!-- note-topic-id: lec-02-topic-06 -->
## 6. Nhân hai ma trận bằng một công việc

Trong Ví dụ 02.4, ô $(AB)_{11}=1\cdot5+2\cdot7$ cần hàng 1 của $A$ và cột 1 của $B$, và thành phần đầu ra là ô $(i,k)$.

### 6.1 Tỷ lệ nhân bản và kích thước reducer

Mỗi số hạng của $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ là tích của hai phần tử nằm ở hai bản ghi khác nhau. Phần tử $a_{ij}$ góp vào $N$ ô của hàng $i$, phần tử $b_{jk}$ góp vào $N$ ô của cột $k$, và ô $(i,k)$ cần $2N$ giá trị: hàng $i$ của $A$ và cột $k$ của $B$. Với khóa là ô, mỗi phần tử được phát tới $N$ khóa. Cho mỗi reducer tính nhiều ô thì cần ít bản sao hơn, nhưng danh sách giá trị của nó dài hơn.

::: definition Định nghĩa 02.33 (Kích thước reducer, tỷ lệ nhân bản)
Xét một công việc MapReduce có tập bản ghi đầu vào $\mathcal I$, đếm theo cùng đơn vị với $I$ của Định nghĩa 02.2.

- **Kích thước reducer** (reducer size) $q$ là cận trên của độ dài danh sách giá trị của một khóa: $\lvert L_\kappa\rvert\le q$ với mọi khóa $\kappa$.
- **Tỷ lệ nhân bản** (replication rate) $\rho$ là số cặp trung gian do Map phát trên mọi đầu vào chia cho số đầu vào: $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$.
:::

Không có Combine, mỗi cặp trung gian được gửi một lần, nên $H=\rho\lvert\mathcal I\rvert$: tỷ lệ nhân bản là $H$ tính trên một đầu vào. Kích thước reducer nhỏ có hai lợi ích: danh sách của mỗi reducer vừa bộ nhớ của một máy, và công việc có nhiều reducer chạy song song. Với đếm từ không có Combine, đo đầu vào bằng số từ như Mệnh đề 02.15 thì $\rho=1$; coi mỗi văn bản là một đầu vào như Ví dụ 02.6 thì $\rho=5/2$. Trong cả hai cách, $q$ phải ít nhất bằng $\max_wc(w)$.

### 6.2 Khóa là ô của tích

Khóa là ô $(i,k)$, mỗi phần tử được phát tới $N$ ô nó góp vào, và mỗi giá trị trung gian mang theo tên ma trận và chỉ số $j$ để reducer ghép $a_{ij}$ với $b_{jk}$.

::: algorithm Thuật toán 02.34 (Nhân hai ma trận bằng một công việc)
**Đầu vào.** Các bản ghi $(\mathrm A,i,j,a_{ij})$ và $(\mathrm B,j,k,b_{jk})$ của Định nghĩa 02.5, viết thành dãy cặp $X$; cấp $N$; $m$, $r$, $h$.

**Đầu ra.** $N^2$ cặp $\big((i,k),(AB)_{ik}\big)$.

**Giả thiết.** Như Thuật toán 02.11.

**Các bước.**

- NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC($X$, $N$, $m$, $r$, $h$): trả CÔNG-VIỆC-MAPREDUCE($X$, MAP-NHÂN-BẢN, REDUCE-TÍCH-VÔ-HƯỚNG, $m$, $r$, $h$), không có Combine.
- MAP-NHÂN-BẢN(khóa, bản ghi):
  - với bản ghi $(\mathrm A,i,j,a_{ij})$: với $k=1,\ldots,N$, phát $\big((i,k),(\mathrm A,j,a_{ij})\big)$;
  - với bản ghi $(\mathrm B,j,k,b_{jk})$: với $i=1,\ldots,N$, phát $\big((i,k),(\mathrm B,j,b_{jk})\big)$.
- REDUCE-TÍCH-VÔ-HƯỚNG($(i,k)$, $L$):
  1. Với mỗi $(\mathrm A,j,x)$ của $L$, đặt $a'_j\leftarrow x$; với mỗi $(\mathrm B,j,x)$ của $L$, đặt $b'_j\leftarrow x$.
  2. Phát $\big((i,k),\sum_ja'_jb'_j\big)$, tổng lấy trên các $j$ có cả $a'_j$ và $b'_j$.

**Dừng.** Như Thuật toán 02.11.

**Chi phí.** $N^3$ phép nhân ở các reducer; bộ nhớ mỗi reducer $2N$ giá trị.
:::

::: example Ví dụ 02.14 (Vết chạy trên hai ma trận $2\times2$)
**Dữ kiện.** $A$, $B$ của Ví dụ 02.4, $N=2$; 8 bản ghi.

**Chạy Map.** Mỗi bản ghi phát $N=2$ cặp, tổng $2N^3=16$ cặp; chẳng hạn $(\mathrm A,1,1,1)$ phát $((1,1),(\mathrm A,1,1))$ và $((1,2),(\mathrm A,1,1))$.

**Nhóm và Reduce.**

| Khóa $(i,k)$ | Giá trị từ $A$: $(j,a_{ij})$ | Giá trị từ $B$: $(j,b_{jk})$ | Tổng $\sum_ja'_jb'_j$ |
|---|---|---|---|
| $(1,1)$ | $(1,1)$, $(2,2)$ | $(1,5)$, $(2,7)$ | $1\cdot5+2\cdot7=19$ |
| $(1,2)$ | $(1,1)$, $(2,2)$ | $(1,6)$, $(2,8)$ | $1\cdot6+2\cdot8=22$ |
| $(2,1)$ | $(1,3)$, $(2,4)$ | $(1,5)$, $(2,7)$ | $3\cdot5+4\cdot7=43$ |
| $(2,2)$ | $(1,3)$, $(2,4)$ | $(1,6)$, $(2,8)$ | $3\cdot6+4\cdot8=50$ |

**Kiểm tra lại.** Bốn ô bằng $AB$ của Ví dụ 02.4. Mỗi danh sách có $2N=4$ giá trị; mỗi phần tử có mặt ở $N=2$ hàng của bảng.
:::

![a₁₁ đi tới hai ô cùng hàng, b₁₁ tới hai ô cùng cột; ô (1, 1) nhận hàng 1 của A và cột 1 của B.](img/lec-02/note-nhan-ma-tran-mot-cong-viec.svg)

Mỗi phần tử của $A$ đi tới các ô cùng hàng, mỗi phần tử của $B$ đi tới các ô cùng cột; ô $(1,1)$ là chỗ duy nhất hàng 1 của $A$ gặp cột 1 của $B$. Thủ tục không dùng Combine: ở một tác vụ Map, các giá trị của khóa $(i,k)$ là phần tử riêng lẻ, chưa nhân được với nhau.

Bản cài đặt biểu diễn một bản ghi bằng bộ `(tên, chỉ số 1, chỉ số 2, giá trị)`, với tên là `"A"` hoặc `"B"`.

```python fold
def map_nhan_ban(N):
    """MAP-NHÂN-BẢN: phát mỗi phần tử tới N ô của AB mà nó góp vào."""
    def map_fn(khoa, ban_ghi):
        ten, x, y, gia_tri = ban_ghi
        if ten == "A":                                  # a_ij: x = i, y = j
            return [((x, k), ("A", y, gia_tri)) for k in range(1, N + 1)]
        return [((i, y), ("B", x, gia_tri)) for i in range(1, N + 1)]
    return map_fn


def reduce_tich_vo_huong(khoa, L):
    """REDUCE-TÍCH-VÔ-HƯỚNG: ghép a_ij với b_jk cùng j, cộng các tích."""
    a, b = {}, {}
    for ten, j, gia_tri in L:
        if ten == "A":
            a[j] = gia_tri
        else:
            b[j] = gia_tri
    return [(khoa, sum(a[j] * b[j] for j in a if j in b))]


def ban_ghi_hai_ma_tran(A, B):
    """Dãy cặp đầu vào: mọi phần tử của A rồi của B, chỉ số từ 1."""
    N = len(A)
    X = [(("A", i + 1, j + 1), ("A", i + 1, j + 1, A[i][j]))
         for i in range(N) for j in range(N)]
    X += [(("B", j + 1, k + 1), ("B", j + 1, k + 1, B[j][k]))
          for j in range(N) for k in range(N)]
    return X


def ve_ma_tran(Y, N):
    """Xếp các cặp ((i, k), giá trị) thành ma trận N x N."""
    AB = [[0] * N for _ in range(N)]
    for (i, k), gia_tri in Y:
        AB[i - 1][k - 1] = gia_tri
    return AB


def nhan_ma_tran_mot_cong_viec(A, B, m=2, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC: khóa là ô (i, k), không có Combine."""
    N = len(A)
    Y = cong_viec_mapreduce(ban_ghi_hai_ma_tran(A, B), map_nhan_ban(N),
                            reduce_tich_vo_huong, m, r, h)
    return ve_ma_tran(Y, N)


if __name__ == "__main__":
    print(nhan_ma_tran_mot_cong_viec([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
```

Tệp in `[[19, 22], [43, 50]]`.

### 6.3 Tính đúng và chi phí của nhân bằng một công việc

::: proposition Mệnh đề 02.35 (Tính đúng của nhân hai ma trận bằng một công việc)
**Giả thiết.** Như Mệnh đề 02.13; mọi tọa độ của $A$ và $B$ có đúng một bản ghi; phép toán số học chính xác.

**Kết luận.** Thuật toán 02.34 phát đúng một cặp $\big((i,k),(AB)_{ik}\big)$ cho mỗi $1\le i,k\le N$.
:::

::: proof
MAP-NHÂN-BẢN phát giá trị $(\mathrm A,j,a_{ij})$ với khóa $(i,k)$ cho mọi $k$, và $(\mathrm B,j,b_{jk})$ với khóa $(i,k)$ cho mọi $i$. Vì vậy, với mỗi ô $(i,k)$, $L_{(i,k)}$ chứa đúng $N$ giá trị $(\mathrm A,j,a_{ij})$ của hàng $i$ và $N$ giá trị $(\mathrm B,j,b_{jk})$ của cột $k$, $j=1,\ldots,N$, và không chứa giá trị nào khác. REDUCE-TÍCH-VÔ-HƯỚNG đặt $a'_j=a_{ij}$ và $b'_j=b_{jk}$ cho mọi $j$ theo chỉ số mang trong giá trị, nên kết quả không phụ thuộc thứ tự của $L_{(i,k)}$, và nó phát $\sum_ja_{ij}b_{jk}=(AB)_{ik}$. Theo Mệnh đề 02.13, mỗi ô có đúng một cặp trong đầu ra. $\square$
:::

::: proposition Mệnh đề 02.36 (Chi phí của nhân hai ma trận bằng một công việc)
**Giả thiết.** Thuật toán 02.34.

**Kết luận.** $\rho=N$, $q=2N$, $H=2N^3$, $I=2N^2$; có $N^2$ reducer và $N^3$ phép nhân.
:::

::: proof
Có $2N^2$ bản ghi đầu vào, mỗi bản ghi đọc một lần, nên $I=2N^2$. Mỗi bản ghi phát đúng $N$ cặp, nên $\lvert Z\rvert=2N^3$, $\rho=2N^3/(2N^2)=N$ và $H=2N^3$. Theo chứng minh của Mệnh đề 02.35, mỗi danh sách có đúng $2N$ giá trị, nên $q=2N$. Có $N^2$ khóa $(i,k)$, mỗi reducer làm $N$ phép nhân. $\square$
:::

Tích $\rho q=N\cdot2N=2N^2$ bằng số phần tử của hai ma trận: tăng $q$ lên bao nhiêu lần thì $\rho$ phải giảm bấy nhiêu lần mới giữ được tích này.

::: exercise Bài tập 02.4 (Chi phí truyền thông của nhân hai ma trận bằng một công việc; Leskovec và cộng sự 2020, Exercise 2.5.1(d), tr. 59)
Tính chi phí truyền thông của Thuật toán 02.34 theo $N$, đo bằng số bản ghi và số cặp.
:::

::: hint
Dùng Định nghĩa 02.2: cộng đầu vào của các tác vụ Map và đầu vào của các tác vụ Reduce.
:::

::: solution
Theo Mệnh đề 02.36, $I=2N^2$ và $H=2N^3$, nên $C=I+H=2N^2+2N^3$, tức $O(N^3)$. Đầu ra $N^2$ cặp không được tính.

**Kiểm tra lại.** Với $N=2$: $C=8+16=24$, gồm 8 bản ghi và 16 cặp của Ví dụ 02.14.
:::

**Câu hỏi tự kiểm tra.**

1. Vì sao giá trị trung gian phải mang chỉ số $j$, không chỉ mang $a_{ij}$ hay $b_{jk}$?
2. Tính $\rho$ và $q$ của Thuật toán 02.27 không có Combine trên Ví dụ 02.11, với $\mathcal I$ là 16 bản ghi của $A$. So $\rho$ đó với $\rho$ của Thuật toán 02.34.

::: solution Lời giải câu hỏi tự kiểm tra
1. Reducer $(i,k)$ nhận $N$ phần tử của $A$ và $N$ phần tử của $B$ theo thứ tự bất kỳ; chỉ số $j$ cho biết $a_{ij}$ ghép với $b_{jk}$ nào.
2. Map phát 16 cặp cho 16 bản ghi, nên $\rho=1$; mỗi hàng có 4 bản ghi, nên $q=4$. Thuật toán 02.34 có $\rho=N$, lớn hơn, vì mỗi phần tử góp vào $N$ ô thay cho một thành phần $y_i$.
:::

Thuật toán 02.34 cố định $q=2N$ và $\rho=N$. Với $N=1000$, nó gửi $H=2N^3=2\cdot10^9$ cặp, gấp 1000 lần $I=2\cdot10^6$, trong khi mỗi reducer chỉ dùng 2000 giá trị của bộ nhớ một máy.

<!-- note-topic-id: lec-02-topic-07 -->
## 7. Nhóm hàng–nhóm cột và hai công việc với khối vuông

Với $N=1000$, giả sử mỗi reducer được nhận tới $q=2\cdot10^4$ giá trị, gấp 10 lần $2N$. Một reducer nhận nhiều giá trị hơn có thể tính nhiều ô của $AB$ cùng lúc, và mỗi phần tử cần ít bản sao hơn.

### 7.1 Nhóm hàng và nhóm cột

Reducer của ô $(i,k)$ nhận cả hàng $i$ của $A$ và cột $k$ của $B$. Một reducer nhận hàng $i$, hàng $i'$, cột $k$ và cột $k'$ tính được bốn ô $(i,k)$, $(i,k')$, $(i',k)$, $(i',k')$ với $4N$ giá trị, trong khi bốn reducer riêng nhận $4\cdot2N=8N$ giá trị. Chia các hàng của $A$ thành $g$ nhóm liền nhau, mỗi nhóm $N/g$ hàng, và các cột của $B$ thành $g$ nhóm như vậy; nhóm của chỉ số $i$ là $\gamma(i)=\lceil ig/N\rceil$. Mỗi reducer ứng với một cặp (nhóm hàng $\hat\imath$, nhóm cột $\hat k$) và tính khối $(N/g)\times(N/g)$ của $AB$ ở giao của chúng.

::: algorithm Thuật toán 02.37 (Nhân hai ma trận theo nhóm hàng và nhóm cột)
**Đầu vào.** Như Thuật toán 02.34; số nhóm $g$ chia hết $N$.

**Đầu ra.** Như Thuật toán 02.34.

**Giả thiết.** Như Thuật toán 02.11.

**Các bước.**

- NHÂN-MA-TRẬN-THEO-NHÓM($X$, $N$, $g$, $m$, $r$, $h$): trả CÔNG-VIỆC-MAPREDUCE($X$, MAP-THEO-NHÓM, REDUCE-KHỐI, $m$, $r$, $h$), không có Combine.
- MAP-THEO-NHÓM(khóa, bản ghi):
  - với $(\mathrm A,i,j,a_{ij})$: với $\hat k=1,\ldots,g$, phát $\big((\gamma(i),\hat k),(\mathrm A,i,j,a_{ij})\big)$;
  - với $(\mathrm B,j,k,b_{jk})$: với $\hat\imath=1,\ldots,g$, phát $\big((\hat\imath,\gamma(k)),(\mathrm B,j,k,b_{jk})\big)$.
- REDUCE-KHỐI($(\hat\imath,\hat k)$, $L$): với mỗi hàng $i$ của nhóm $\hat\imath$ và mỗi cột $k$ của nhóm $\hat k$, gọi REDUCE-TÍCH-VÔ-HƯỚNG($(i,k)$, $L_{ik}$), với $L_{ik}$ gồm các giá trị $(\mathrm A,j,a_{ij})$ của hàng $i$ và $(\mathrm B,j,b_{jk})$ của cột $k$ lấy từ $L$.

**Dừng.** Như Thuật toán 02.11.

**Chi phí.** $g^2$ reducer, mỗi reducer $(N/g)^2$ ô và $N(N/g)^2$ phép nhân; tổng $N^3$ phép nhân.
:::

Với $g=N$, mỗi nhóm có một hàng, và thuật toán trở thành Thuật toán 02.34; với $g=1$, một reducer nhận cả hai ma trận.

::: example Ví dụ 02.15 (Đếm cặp với nhóm hàng và nhóm cột)
**Dữ kiện.** $N=4$, $g=2$.

**Đếm.** Mỗi phần tử của $A$ phát $g=2$ cặp, một cho mỗi nhóm cột; mỗi phần tử của $B$ cũng vậy. $\rho=2$, $H=2N^2\cdot g=32\cdot2=64$ cặp, so với $2N^3=128$ của Thuật toán 02.34. Reducer $(1,1)$ nhận hàng 1–2 của $A$ ($2\cdot4=8$ giá trị) và cột 1–2 của $B$ (8 giá trị): $q=16$.
:::

![Hai nhóm hàng của A, hai nhóm cột của B; mỗi khối 2 × 2 của AB là một reducer nhận 16 giá trị; H = 64 so với 128.](img/lec-02/note-nhom-hang-cot.svg)

Mỗi hàng của $A$ đi tới $g=2$ reducer, một cho mỗi nhóm cột, thay cho $N=4$ reducer, một cho mỗi ô của hàng; đổi lại mỗi reducer nhận 16 giá trị thay cho 8.

Bản cài đặt dùng lại `reduce_tich_vo_huong`, `ban_ghi_hai_ma_tran` và `ve_ma_tran`; nhóm của chỉ số $i$ là `(i * g + N - 1) // N`.

```python fold
def map_theo_nhom(N, g):
    """MAP-THEO-NHÓM: phát mỗi phần tử tới g reducer (nhóm hàng, nhóm cột)."""
    nhom = lambda i: (i * g + N - 1) // N
    def map_fn(khoa, ban_ghi):
        ten, x, y, gia_tri = ban_ghi
        if ten == "A":                                  # a_ij: x = i, y = j
            return [((nhom(x), nh_cot), ban_ghi) for nh_cot in range(1, g + 1)]
        return [((nh_hang, nhom(y)), ban_ghi) for nh_hang in range(1, g + 1)]
    return map_fn


def reduce_khoi(khoa, L):
    """REDUCE-KHỐI: gọi REDUCE-TÍCH-VÔ-HƯỚNG cho mỗi ô (i, k) của khối."""
    hang = defaultdict(list)                            # i -> [("A", j, a_ij)]
    cot = defaultdict(list)                             # k -> [("B", j, b_jk)]
    for ten, x, y, gia_tri in L:
        if ten == "A":
            hang[x].append(("A", y, gia_tri))
        else:
            cot[y].append(("B", x, gia_tri))
    Y = []
    for i in sorted(hang):
        for k in sorted(cot):
            Y.extend(reduce_tich_vo_huong((i, k), hang[i] + cot[k]))
    return Y


def nhan_ma_tran_theo_nhom(A, B, g, m=2, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-THEO-NHÓM: g x g reducer, mỗi reducer một khối của AB."""
    N = len(A)
    Y = cong_viec_mapreduce(ban_ghi_hai_ma_tran(A, B), map_theo_nhom(N, g),
                            reduce_khoi, m, r, h)
    return ve_ma_tran(Y, N)


if __name__ == "__main__":
    A4 = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
    print(nhan_ma_tran_theo_nhom(A4, A4, g=2)
          == nhan_ma_tran_mot_cong_viec(A4, A4))
```

Với $N=4$, $g=2$ như Ví dụ 02.15, tệp in `True`: bốn reducer cho cùng tích $AA$ với Thuật toán 02.34.

Ô $(i,k)$ thuộc đúng một reducer, $(\gamma(i),\gamma(k))$. Reducer đó nhận mọi $a_{ij}$ của hàng $i$, vì $a_{ij}$ được phát tới $(\gamma(i),\hat k)$ với mọi $\hat k$, và mọi $b_{jk}$ của cột $k$; vì vậy $L_{ik}$ trùng danh sách của Mệnh đề 02.35, và REDUCE-TÍCH-VÔ-HƯỚNG phát $(AB)_{ik}$.

::: proposition Mệnh đề 02.38 (Chi phí của nhóm hàng và nhóm cột)
**Giả thiết.** Thuật toán 02.37 với $g$ chia hết $N$.

**Kết luận.** $\rho=g$, $q=2N^2/g$, nên $\rho q=2N^2$ và $H=2gN^2=4N^4/q$.
:::

::: proof
Mỗi phần tử phát đúng $g$ cặp, nên $\lvert Z\rvert=2N^2g$, $\rho=g$ và $H=2gN^2$. Reducer $(\hat\imath,\hat k)$ nhận $N/g$ hàng của $A$, mỗi hàng $N$ phần tử, và $N/g$ cột của $B$, mỗi cột $N$ phần tử: $q=2N\cdot N/g=2N^2/g$. Từ đó $g=2N^2/q$ và $H=2N^2\cdot2N^2/q=4N^4/q$. $\square$
:::

::: remark Nhận xét 02.39 (Cận dưới cho một công việc)
Mọi thuật toán nhân hai ma trận $N\times N$ bằng một công việc MapReduce với kích thước reducer $q$ có $\rho\ge2N^2/q$ (Leskovec và cộng sự 2020, §2.6.7, tr. 70–71). Lập luận gồm ba ý, với các reducer đánh số $\omega=1,\ldots,R$:

- reducer chỉ tính được ô $(i,k)$ khi nhận đủ hàng $i$ của $A$ và cột $k$ của $B$; một phần hàng hay phần cột không dùng được;
- reducer $\omega$ nhận $q_\omega\le q$ giá trị, gồm $s_\omega$ hàng và $t_\omega$ cột đủ với $N(s_\omega+t_\omega)\le q_\omega$, nên tính được nhiều nhất $s_\omega t_\omega\le q_\omega^2/(4N^2)$ ô, theo bất đẳng thức giữa trung bình cộng và trung bình nhân, dấu bằng khi $s_\omega=t_\omega$;
- mọi reducer cùng phải tính đủ $N^2$ ô, nên $\sum_\omega q_\omega^2/(4N^2)\ge N^2$, tức $\sum_\omega q_\omega^2\ge4N^4$.

Từ bất đẳng thức cuối suy ra $\rho\ge2N^2/q$ (Bài tập 02.5). Thuật toán 02.37 có $\rho=g=2N^2/q$, nên đạt đúng cận dưới.
:::

Với $N=1000$ và $q=2\cdot10^4$, mọi thuật toán một công việc có $\rho\ge100$ và $H\ge2\cdot10^8$. Muốn $H$ nhỏ hơn ở cùng $q$, chúng ta phải dùng hơn một công việc.

### 7.2 Hai công việc với khối vuông

Thuật toán 02.37 nhóm chỉ số $i$ và $k$, còn mỗi reducer vẫn cộng trọn tổng theo $j$ từ 1 đến $N$, nên phải nhận cả hàng và cả cột. Nhóm thêm chỉ số $j$ thì một reducer chỉ cần một khối vuông của $A$ và một khối vuông của $B$; đổi lại nó chỉ tính được một tổng bộ phận theo nhóm $\hat\jmath$ của $j$, và một công việc thứ hai cộng các tổng bộ phận đó. Công việc thứ hai là bài toán của Mục 2 với khóa $(i,k)$. Với nhóm $\hat\jmath$, đặt
$$
x_{i\hat\jmath k}=\sum_{j:\,\gamma(j)=\hat\jmath}a_{ij}b_{jk},\qquad(AB)_{ik}=\sum_{\hat\jmath=1}^gx_{i\hat\jmath k}.
$$

::: algorithm Thuật toán 02.40 (Nhân hai ma trận bằng hai công việc với khối vuông)
**Đầu vào.** Như Thuật toán 02.37.

**Đầu ra.** Như Thuật toán 02.34.

**Giả thiết.** Như Thuật toán 02.11.

**Các bước.**

- NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC($X$, $N$, $g$, $m$, $r$, $h$):
  1. *công việc 1:* $Y_1\leftarrow$ CÔNG-VIỆC-MAPREDUCE($X$, MAP-KHỐI-VUÔNG, REDUCE-TỔNG-BỘ-PHẬN, $m$, $r$, $h$).
  2. *công việc 2:* trả CÔNG-VIỆC-MAPREDUCE($Y_1$, MAP-ĐỒNG-NHẤT, REDUCE-CỘNG, $m$, $r$, $h$), với MAP-ĐỒNG-NHẤT(khóa, $x$) phát (khóa, $x$).
- MAP-KHỐI-VUÔNG(khóa, bản ghi):
  - với $(\mathrm A,i,j,a_{ij})$: với $\hat k=1,\ldots,g$, phát cặp có khóa $(\gamma(i),\gamma(j),\hat k)$ và giá trị $(\mathrm A,i,j,a_{ij})$;
  - với $(\mathrm B,j,k,b_{jk})$: với $\hat\imath=1,\ldots,g$, phát cặp có khóa $(\hat\imath,\gamma(j),\gamma(k))$ và giá trị $(\mathrm B,j,k,b_{jk})$.
- REDUCE-TỔNG-BỘ-PHẬN($(\hat\imath,\hat\jmath,\hat k)$, $L$): như REDUCE-KHỐI($(\hat\imath,\hat k)$, $L$); vì $L$ chỉ chứa các chỉ số $j$ có $\gamma(j)=\hat\jmath$, mỗi cặp phát ra là $\big((i,k),x_{i\hat\jmath k}\big)$.

**Dừng.** Hai công việc nối tiếp, mỗi công việc dừng như Thuật toán 02.11.

**Chi phí.** $g^3$ reducer ở công việc 1, mỗi reducer $(N/g)^3$ phép nhân; tổng $N^3$ phép nhân. Công việc 2 làm $N^2(g-1)$ phép cộng.
:::

::: example Ví dụ 02.16 (Vết chạy hai công việc trên hai ma trận $2\times2$)
**Dữ kiện.** $A$, $B$ của Ví dụ 02.4, $N=2$, $g=2$: mỗi khối là một phần tử, và khóa $(\hat\imath,\hat\jmath,\hat k)$ trùng $(i,j,k)$.

**Công việc 1.** Reducer $(i,j,k)$ nhận $a_{ij}$ và $b_{jk}$, phát $\big((i,k),a_{ij}b_{jk}\big)$:

| Khóa $(i,j,k)$ | $(1,1,1)$ | $(1,2,1)$ | $(1,1,2)$ | $(1,2,2)$ | $(2,1,1)$ | $(2,2,1)$ | $(2,1,2)$ | $(2,2,2)$ |
|---|---|---|---|---|---|---|---|---|
| tích | $1\cdot5=5$ | $2\cdot7=14$ | $1\cdot6=6$ | $2\cdot8=16$ | $3\cdot5=15$ | $4\cdot7=28$ | $3\cdot6=18$ | $4\cdot8=32$ |

**Công việc 2.** REDUCE-CỘNG theo khóa $(i,k)$: $(1,1)$: $5+14=19$; $(1,2)$: $6+16=22$; $(2,1)$: $15+28=43$; $(2,2)$: $18+32=50$.

**Kiểm tra lại.** Đầu ra trùng Ví dụ 02.4. Công việc 1 gửi $H_1=2gN^2=16$ cặp, công việc 2 gửi $H_2=gN^2=8$ cặp; $q=2$.
:::

![A và B 4 × 4 chia khối vuông; reducer (1, 1, 1) và (1, 2, 1) phát tổng bộ phận; công việc 2 cộng thành (AB)ᵢₖ.](img/lec-02/note-khoi-vuong.svg)

Ô $(1,1)$ của $AB$ được ghép từ hai tổng bộ phận: $x_{1\,1\,1}$ do reducer $(1,1,1)$ tính trên cột 1–2 của $A$, và $x_{1\,2\,1}$ do reducer $(1,2,1)$ tính trên cột 3–4. Theo Mệnh đề 02.21, công việc 2 có thể thêm Combine là REDUCE-CỘNG; thủ tục trên không dùng.

Hai công việc dùng chung `reduce_khoi`: danh sách của khóa $(\hat\imath,\hat\jmath,\hat k)$ chỉ chứa các $j$ thuộc nhóm $\hat\jmath$, nên các tích vô hướng nó trả là tổng bộ phận.

```python fold
def map_khoi_vuong(N, g):
    """MAP-KHỐI-VUÔNG: a_ij tới g reducer, b_jk tới g reducer."""
    nhom = lambda i: (i * g + N - 1) // N
    def map_fn(khoa, ban_ghi):
        ten, x, y, gia_tri = ban_ghi
        if ten == "A":                                  # a_ij: x = i, y = j
            return [((nhom(x), nhom(y), nh_cot), ban_ghi)
                    for nh_cot in range(1, g + 1)]
        return [((nh_hang, nhom(x), nhom(y)), ban_ghi)
                for nh_hang in range(1, g + 1)]
    return map_fn


def reduce_tong_bo_phan(khoa, L):
    """REDUCE-TỔNG-BỘ-PHẬN: phát ((i, k), tổng bộ phận) cho mỗi ô của khối."""
    return reduce_khoi(khoa, L)


def nhan_ma_tran_hai_cong_viec(A, B, g, m=2, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC: tổng bộ phận, rồi cộng theo (i, k)."""
    N = len(A)
    Y1 = cong_viec_mapreduce(ban_ghi_hai_ma_tran(A, B), map_khoi_vuong(N, g),
                             reduce_tong_bo_phan, m, r, h)      # công việc 1
    map_dong_nhat = lambda khoa, x: [(khoa, x)]
    Y2 = cong_viec_mapreduce(Y1, map_dong_nhat, reduce_cong,
                             m, r, h)                           # công việc 2
    return ve_ma_tran(Y2, N)


if __name__ == "__main__":
    print(nhan_ma_tran_hai_cong_viec([[1, 2], [3, 4]], [[5, 6], [7, 8]], g=2))
    A4 = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
    print(nhan_ma_tran_hai_cong_viec(A4, A4, g=2)
          == nhan_ma_tran_mot_cong_viec(A4, A4))
```

Tệp in `[[19, 22], [43, 50]]` như Ví dụ 02.16, rồi `True` cho $N=4$, $g=2$.

Theo Mệnh đề 02.13, reducer $(\hat\imath,\hat\jmath,\hat k)$ của công việc 1 nhận đúng khối $(\hat\imath,\hat\jmath)$ của $A$ và khối $(\hat\jmath,\hat k)$ của $B$, nên phát đúng $x_{i\hat\jmath k}$ cho mỗi ô $(i,k)$ của khối. Công việc 2 dùng REDUCE-CỘNG, không phụ thuộc thứ tự theo Bổ đề 02.7(b), nên theo Mệnh đề 02.13 nó phát $\sum_{\hat\jmath}x_{i\hat\jmath k}$, bằng $(AB)_{ik}$ vì các nhóm $\hat\jmath$ phân hoạch $\{1,\ldots,N\}$.

::: proposition Mệnh đề 02.41 (Chi phí của hai công việc với khối vuông)
**Giả thiết.** Thuật toán 02.40 với $g$ chia hết $N$, không dùng Combine. Như Leskovec và cộng sự (2020, §2.6.7, tr. 73), tác vụ Map của công việc 2 chạy tại nút đã chạy tác vụ Reduce của công việc 1, nên đầu vào của công việc 2 không phải truyền, và lượng được so là $H_1+H_2$.

**Kết luận.**

- (a) Công việc 1 có $\rho=g$, $q=2N^2/g^2$ và $H_1=2gN^2$.
- (b) Công việc 2 có $H_2=gN^2$.
- (c) $H_1+H_2=3gN^2=3\sqrt2\,N^3/\sqrt q$.
:::

::: proof
(a) Mỗi phần tử phát đúng $g$ cặp, nên $H_1=2N^2g$ và $\rho=g$. Reducer $(\hat\imath,\hat\jmath,\hat k)$ nhận khối $(\hat\imath,\hat\jmath)$ của $A$ và khối $(\hat\jmath,\hat k)$ của $B$, mỗi khối $(N/g)^2$ phần tử: $q=2N^2/g^2$.

(b) Có $g^3$ reducer ở công việc 1, mỗi reducer phát một cặp cho mỗi ô của khối $(N/g)\times(N/g)$: $\lvert Y_1\rvert=g^3(N/g)^2=gN^2$, và Map đồng nhất chuyển nguyên từng cặp.

(c) Cộng (a) và (b). Từ $q=2N^2/g^2$ được $g=N\sqrt{2/q}$, nên $3gN^2=3N^3\sqrt2/\sqrt q$. $\square$
:::

::: example Ví dụ 02.17 (So sánh lượng truyền của ba thuật toán)
**Dữ kiện.** Ba cỡ: $N=4$, $q=8$; $N=1000$, $q=2000$; $N=1000$, $q=2\cdot10^4$.

**Công thức.**

- Một công việc, nhóm hàng và nhóm cột (Mệnh đề 02.38): $g=2N^2/q$, $H=4N^4/q$; với $q=2N$ là Thuật toán 02.34.
- Hai công việc, khối vuông (Mệnh đề 02.41): $g=N\sqrt{2/q}$, $H=3gN^2$.

**Tính.**

| Cỡ | Thuật toán | $g$ | $H$ |
|---|---|---|---|
| $N=4$, $q=8$ | một công việc | $32/8=4$ | $1024/8=128$ |
| $N=4$, $q=8$ | hai công việc | $4\cdot\frac12=2$ | $3\cdot2\cdot16=96$ |
| $N=1000$, $q=2000$ | một công việc | $1000$ | $2\cdot10^9$ |
| $N=1000$, $q=2\cdot10^4$ | một công việc | $100$ | $2\cdot10^8$ |
| $N=1000$, $q=2\cdot10^4$ | hai công việc | $10$ | $3\cdot10^7$ |

**Diễn giải.** Với $N=1000$, tăng $q$ 10 lần giảm $H$ của một công việc 10 lần.
:::

Tính đủ $C$ theo Định nghĩa 02.2, công việc 2 còn đọc $\lvert Y_1\rvert=gN^2$ bản ghi: hai công việc có $C=2N^2+4gN^2$, một công việc có $C=2N^2+4N^4/q$. Với $N=4$, $q=8$, cả hai bằng 160; với $N=1000$, $q=2\cdot10^4$, $4{,}2\cdot10^7$ so với $2{,}02\cdot10^8$, ít hơn khoảng $4{,}8$ lần.

Ở cùng $q$, tỷ số giữa hai lượng truyền $H$ là
$$
\frac{4N^4/q}{3\sqrt2\,N^3/\sqrt q}=\frac{2\sqrt2}{3}\cdot\frac{N}{\sqrt q},
$$
lớn hơn 1 khi và chỉ khi $q<8N^2/9$. Với $N=4$, $q=8$, tỷ số là $4/3=128/96$; khi $q$ gần $2N^2$, tức một reducer nhận gần cả hai ma trận, một công việc gửi ít hơn.

::: exercise Bài tập 02.5 (Từ tổng bình phương tới cận dưới; Leskovec và cộng sự 2020, Exercise 2.6.2(b), tr. 74)
Trong lập luận của Nhận xét 02.39, các reducer $\omega=1,\ldots,R$ nhận $q_\omega\le q$ giá trị và $\sum_{\omega=1}^Rq_\omega^2\ge4N^4$. Chứng minh tỷ lệ nhân bản thỏa $\rho\ge2N^2/q$.
:::

::: hint
Viết $\rho$ theo các $q_\omega$: tổng số cặp gửi tới các reducer bằng $\sum_\omega q_\omega$. Dùng $q_\omega^2\le q\cdot q_\omega$.
:::

::: solution
Đầu vào có $2N^2$ phần tử, và tổng số cặp Map phát là $\sum_\omega q_\omega$, nên $\rho=\sum_\omega q_\omega/(2N^2)$. Vì $q_\omega\le q$, $q_\omega^2\le q\,q_\omega$, nên
$$
4N^4\le\sum_{\omega=1}^Rq_\omega^2\le q\sum_{\omega=1}^Rq_\omega=q\cdot2N^2\rho .
$$
Chia hai vế cho $2N^2q>0$ được $\rho\ge2N^2/q$.

**Kiểm tra lại.** Thuật toán 02.37 với $N=4$, $g=2$ có bốn reducer, mỗi reducer $q_\omega=16$: $\sum_\omega q_\omega^2=4\cdot256=1024=4\cdot4^4$, và $\rho=2=2\cdot16/16$, đúng bằng cận dưới.
:::

**Câu hỏi tự kiểm tra.**

1. Với $N=1000$, $q=2\cdot10^4$, số nhóm $g$ của Thuật toán 02.37 và của Thuật toán 02.40 là bao nhiêu?
2. Vì sao phép so sánh Thuật toán 02.34 với Thuật toán 02.40 phải đặt ở cùng $q$? Dùng Ví dụ 02.16.
3. Một thuật toán một công việc với $N=100$ và $q=400$ có thể gửi ít hơn $10^6$ cặp không? Giải thích.

::: solution Lời giải câu hỏi tự kiểm tra
1. Thuật toán 02.37: $g=2N^2/q=100$. Thuật toán 02.40: $g=N\sqrt{2/q}=1000\cdot\sqrt{10^{-4}}=10$.
2. Ví dụ 02.16 cho hai công việc gửi 24 cặp, nhiều hơn 16 của Thuật toán 02.34, nhưng với $q=2$ thay cho $q=4$; $q$ nhỏ hơn thì phải nhiều bản sao hơn, nên so $H$ ở hai $q$ khác nhau không cho biết thuật toán nào tốt hơn.
3. Không: theo Nhận xét 02.39, $\rho\ge2\cdot10^4/400=50$, nên $H=\rho\cdot2N^2\ge50\cdot2\cdot10^4=10^6$.
:::

Mọi thuật toán của chương giả sử mỗi tác vụ chạy xong. Mỗi máy hỏng trung bình một lần sau khoảng 1000 ngày (Nhận xét 01.3), nên một công việc chạy một ngày trên $10^4$ máy gặp trung bình $10^4/1000=10$ lần máy hỏng.

<!-- note-collapsed -->
<!-- note-topic-id: lec-02-topic-08 -->
## Đọc thêm: Hệ thống thực thi và phục hồi khi máy hỏng

### Thực thi một công việc

- Chương trình của người dùng tạo một tiến trình **điều phối** (master) và nhiều tiến trình **thực thi** (worker); tiến trình điều phối giao $m$ tác vụ Map và $r$ tác vụ Reduce cho các tiến trình thực thi đang rảnh.
- Tác vụ Map được ưu tiên giao cho nút giữ một bản sao của khối đầu vào (Dean và Ghemawat 2004, §3.4), và ghi đầu ra thành $r$ tệp trên đĩa cục bộ, một tệp cho mỗi tác vụ Reduce theo $h$.
- Tác vụ Reduce đọc tệp của nó từ mọi tác vụ Map qua mạng, sắp xếp các cặp theo khóa, gọi hàm Reduce và ghi đầu ra lên hệ thống tệp phân tán.

Số tác vụ thường lớn hơn nhiều so với số máy, chẳng hạn $m=200\,000$, $r=5000$ trên $2000$ máy (Dean và Ghemawat 2004, §3.5), để chia tải đều và chạy lại nhanh khi một máy hỏng.

### Phục hồi khi máy hỏng

Tiến trình điều phối định kỳ hỏi các tiến trình thực thi để phát hiện máy hỏng:

- nút chạy tiến trình điều phối hỏng: cả công việc chạy lại từ đầu;
- nút chạy tác vụ Map hỏng: mọi tác vụ Map của nút đó chạy lại ở nút khác, kể cả tác vụ đã xong, vì đầu ra của chúng nằm trên đĩa cục bộ của nút hỏng;
- nút chạy tác vụ Reduce hỏng: chỉ các tác vụ Reduce đang chạy được giao lại; tác vụ đã xong đã ghi đầu ra lên hệ thống tệp phân tán.

Chạy lại không làm đầu ra bị tính trùng nhờ hai điều. Các tác vụ có **tính chặn** (blocking property): một tác vụ chỉ giao đầu ra khi đã xong, nên đầu ra dở dang của tác vụ hỏng không tới tác vụ sau. Và khi hàm Map, hàm Reduce xác định, lần chạy lại cho đúng đầu ra của lần đầu (Dean và Ghemawat 2004, §3.3).

<!-- note-topic-id: lec-02-topic-09 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 02.1 (Tổng kích thước trang theo máy chủ)
**Bài toán.** Bài toán của Ví dụ 01.1: tệp siêu dữ liệu của kho thu thập web có mỗi dòng gồm URL, kích thước trang và các trường khác; cần tính, cho mỗi máy chủ, tổng kích thước mọi trang của máy chủ đó (Leskovec và cộng sự, trang chiếu Chương 2, tr. 34). Bốn dòng sau đã tách tên máy chủ: a.vn 40 byte; b.vn 25 byte; a.vn 15 byte; c.vn 0 byte.

**Thiết kế.** Khóa là máy chủ, giá trị là kích thước; Map đọc một dòng và phát (máy chủ, kích thước); Combine và Reduce là REDUCE-CỘNG, như Thuật toán 02.20.

**Tính.** $L_{\text{a.vn}}=[40,15]$ cho (a.vn, 55); $L_{\text{b.vn}}=[25]$ cho (b.vn, 25); $L_{\text{c.vn}}=[0]$ cho (c.vn, 0). Không có Combine, $H=4$ cặp; nếu hai dòng a.vn nằm ở cùng một tác vụ Map, Combine gộp chúng và $H=3$.

**Kiểm tra lại.** $55+25+0=80=40+25+15+0$; c.vn có mặt trong đầu ra vì Map phát cặp cả khi kích thước bằng 0.
:::

::: application Tình huống 02.2 (Nhân ma trận–véc-tơ khi số liên kết vào theo luật lũy thừa)
**Bài toán.** Ma trận của đồ thị web có $a_{ij}\ne0$ khi trang $j$ liên kết tới trang $i$, nên số bản ghi của hàng $i$ là số liên kết vào trang $i$. Số liên kết vào của các trang web theo luật lũy thừa (Leskovec và cộng sự 2020, §1.3.6, tr. 15–16): phần lớn trang có ít liên kết vào, một số ít trang có rất nhiều.

**Giả thiết bị vi phạm.** Mệnh đề 02.17 và cách giao ngẫu nhiên của Nhận xét 02.18 coi tải các reducer gần bằng nhau. Với Thuật toán 02.27 không có Combine, reducer của hàng $i$ nhận số giá trị bằng số liên kết vào trang $i$.

**Tính.** Giả sử một trang có $10^7$ liên kết vào, còn trung bình mỗi hàng có 15 phần tử khác 0. Reducer của trang đó nhận $10^7$ giá trị, gấp $10^7/15\approx6{,}7\cdot10^5$ lần reducer trung bình, và pha Reduce kéo dài theo reducer này.

**Cách sửa.** Dùng Combine theo Thuật toán 02.20: mỗi tác vụ Map gửi nhiều nhất một tổng bộ phận cho mỗi hàng, nên với $m=1000$ tác vụ Map, reducer của trang đó nhận nhiều nhất $1000$ giá trị (Mệnh đề 02.30(b)).
:::

<!-- note-topic-id: lec-02-topic-10 -->
## Tóm tắt chương

- Đếm từ có chi phí truyền thông $C=I+H=2\sum_i\ell_i$ (Định nghĩa 02.2, Mệnh đề 02.15).
- CÔNG-VIỆC-MAPREDUCE đúng khi mỗi bản ghi thuộc đúng một phần, $h$ là một hàm và Reduce không phụ thuộc thứ tự (Mệnh đề 02.13).
- Cộng $n$ số trên $P$ máy mất $T_P=(n/P+P-2)\tau$, nhỏ nhất tại $P=\sqrt n$ (Mệnh đề 02.17).
- Combine giữ nguyên đầu ra khi Reduce có dạng $\phi(\bigoplus L)$ với $\oplus$ kết hợp, giao hoán (Mệnh đề 02.21), như trạng thái $(s,c)$ của trung bình cộng.
- Nhân ma trận–véc-tơ theo hàng có $I=n+mN$ (Mệnh đề 02.30); chia $\beta$ dải giảm $I$ còn $n+mN/\beta$ và bộ nhớ còn $N/\beta$ (Mệnh đề 02.32).
- Nhân hai ma trận bằng một công việc có $\rho\ge2N^2/q$, và nhóm hàng–nhóm cột đạt cận này (Mệnh đề 02.38, Nhận xét 02.39).
- Hai công việc với khối vuông có lượng truyền $H=3\sqrt2N^3/\sqrt q$; với $N=1000$, $q=2\cdot10^4$: $3\cdot10^7$ so với $2\cdot10^8$ cặp (Mệnh đề 02.41, Ví dụ 02.17).

**Câu hỏi ôn cuối chương.**

1. Ma trận $A$ của Thuật toán 02.27 lưu thành tệp $F_A$ khối, mỗi phần đầu vào gồm trọn một số khối, và $v$ lưu thành tệp $F_v$ khối. Theo Mệnh đề 01.5, pha Map với $m$ tác vụ tốn bao nhiêu lần truyền khối? So với $I=n+mN$.
2. Thiết kế hàm Map, Combine, Reduce để tính phương sai $\frac1n\sum_i(a_i-\mu)^2$ của $n$ số bằng một công việc. Trạng thái gộp gồm những thành phần nào?
3. Ma trận $A$ có $N=10^6$, $n=10^7$ bản ghi, $m=100$ tác vụ Map, mỗi máy giữ được $10^5$ thành phần của $v$. Chọn $\beta$ nhỏ nhất và tính $I$.
4. Với $N=100$, $q=200$, thuật toán nào trong ba thuật toán nhân hai ma trận gửi ít cặp nhất?

::: solution Lời giải câu hỏi ôn cuối chương
1. Các phần đầu vào cùng nhau quét tệp của $A$ một lần, $F_A$ lần truyền khối, và mỗi tác vụ quét tệp của $v$ một lần, $mF_v$ lần; tổng $F_A+mF_v$. Đây là $I=n+mN$ đếm theo khối thay cho theo bản ghi. (Mệnh đề 01.5, 02.30.)
2. Trạng thái $(s,s_2,c)$ gồm tổng, tổng bình phương và số lượng: Map phát $(\kappa_0,(a_i,a_i^2,1))$; Combine và Reduce cộng từng thành phần, kết hợp và giao hoán; hàm hoàn tất $\phi(s,s_2,c)=s_2/c-(s/c)^2$, vì $\frac1n\sum_i(a_i-\mu)^2=\frac1n\sum_ia_i^2-\mu^2$. (Mệnh đề 02.21, Định nghĩa 02.23.)
3. $N/\beta\le10^5$ cho $\beta\ge10$; với $\beta=10$, $I=n+mN/\beta=10^7+100\cdot10^5=2\cdot10^7$. (Mệnh đề 02.32.)
4. $q=200=2N$, nên một công việc chỉ có Thuật toán 02.34: $H=2N^3=2\cdot10^6$. Hai công việc: $g=N\sqrt{2/q}=100\cdot0{,}1=10$, $H=3gN^2=3\cdot10^5$, ít hơn. (Mệnh đề 02.36, 02.41.)
:::

## Bài tập củng cố

Bài tập củng cố của chương nằm trong [tệp bài tập Bài 02](material-viewer.html?doc=materials/lec-02/exercises.md&deck=lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html).

## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, http://www.mmds.org.
  - §2.1.1–2.1.2, tr. 22–25 (cụm máy, hệ thống tệp phân tán): Mục 1.
  - §2.2.1–2.2.4, tr. 25–28 (Map, nhóm theo khóa, Reduce, Combine, lệch tải): Mục 2, 3.
  - §2.2.5–2.2.6, tr. 28–30; §2.4.1, tr. 42–43 (thực thi, phục hồi, tính chặn): Đọc thêm.
  - §2.3.1–2.3.2, tr. 30–32 (nhân ma trận–véc-tơ, chia dải): Mục 4, 5.
  - §2.3.9, tr. 38 (ma trận lưu dạng bộ ba); §2.3.10, tr. 39–40 (nhân hai ma trận bằng một công việc); §2.6.1, tr. 61–62 (tỷ lệ nhân bản, kích thước reducer): Mục 6.
  - §2.6.7, tr. 69–73 (nhóm hàng–nhóm cột, cận dưới, hai công việc với khối vuông): Mục 7.
  - §2.5.1–2.5.2, tr. 53–56 (chi phí truyền thông, thời gian thực): Mục 1, 2.
  - §1.3.6, tr. 15–16 (luật lũy thừa): Tình huống 02.2.
  - Exercise 2.5.1(c), 2.3.2, 2.5.1(a), 2.5.1(d), 2.6.2(b): Bài tập 02.1–02.5.
- Leskovec, J., Rajaraman, A. và Ullman, J. D. Trang chiếu Chương 2 *MapReduce* của sách MMDS, http://www.mmds.org. Tr. 4: Ví dụ 02.1; tr. 13: Mục 2.2; tr. 34: Tình huống 02.1.
- Leskovec, J. (2026). Stanford CS246, *Mining Massive Datasets*, bài 01-intro. Trang chiếu 67–68 (quy ước chi phí truyền thông $I+2H+O$): Mục 1.1.
- Dean, J. và Ghemawat, S. (2004). MapReduce: Simplified Data Processing on Large Clusters. *OSDI 2004*. §2.3, §6, §6.1: Mục 1.2; §4.3: Mục 2.4; §3.1–3.6: Đọc thêm.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. Chương 2 (bất biến vòng lặp): Mệnh đề 02.21.
- Bộ mã thực hành `examples/lec-02/hadoop-compose/` (README, `mapper.py`, `reducer.py`, `run-job.sh`): Nhận xét 02.12, 02.26. Gói thực hành `materials/lec-02/code/` (`practice-README.md`): Mục 2–7.
- Tài liệu chính thức của các hệ thống (đọc ngày 2026-12-23):
  - Apache Hadoop 3.4.2: ["MapReduce Tutorial"](https://hadoop.apache.org/docs/r3.4.2/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html); ["Hadoop Streaming"](https://hadoop.apache.org/docs/r3.4.2/hadoop-streaming/HadoopStreaming.html); ["HDFS Architecture"](https://hadoop.apache.org/docs/r3.4.2/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html).
  - Apache Spark: ["RDD Programming Guide"](https://spark.apache.org/docs/latest/rdd-programming-guide.html); ["Data Types – RDD-based API"](https://spark.apache.org/docs/latest/mllib-data-types.html); mã nguồn [`BlockMatrix.scala`](https://github.com/apache/spark/blob/master/mllib/src/main/scala/org/apache/spark/mllib/linalg/distributed/BlockMatrix.scala).

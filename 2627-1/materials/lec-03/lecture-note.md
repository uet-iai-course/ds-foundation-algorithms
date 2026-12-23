# Bài 03 — PageRank: mô hình và tính toán

Một máy tìm kiếm tìm được rất nhiều trang chứa các từ của một truy vấn và phải xếp chúng theo thứ tự. Câu hỏi trung tâm của chương: làm thế nào chấm điểm mức độ quan trọng của mỗi trang web chỉ từ các liên kết giữa các trang? Chúng ta trả lời bằng bốn đối tượng:

- quy tắc chia điểm: mỗi trang chia đều điểm của nó cho các trang nó trỏ tới;
- phép lặp lũy thừa (power iteration): lặp quy tắc chia điểm từ điểm đều cho tới khi điểm thôi đổi;
- hai sửa đổi để phép lặp hội tụ trên mọi đồ thị: bù điểm của các trang không có liên kết ra, và thêm bước dịch chuyển tới một trang chọn ngẫu nhiên;
- cách tính một vòng khi đồ thị có một tỷ trang: lưu đồ thị bằng danh sách liên kết ra, tính một vòng bằng một công việc MapReduce, rồi chia ma trận thành các khối nhỏ để mỗi tác vụ chỉ giữ một phần của véc-tơ điểm.

[Bộ trang chiếu Bài 03](lecture-03-pagerank-mo-hinh-va-tinh-toan.html) trình bày cùng chủ đề; [tệp bài tập Bài 03](material-viewer.html?doc=materials/lec-03/exercises.md&deck=lecture-03-pagerank-mo-hinh-va-tinh-toan.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Lập ma trận liên kết của một đồ thị web (Mục 2).
2. Chạy tay phép lặp lũy thừa (Mục 2).
3. Chỉ ra hậu quả của nút cụt và bẫy liên kết lên phép lặp (Mục 2).
4. Tính PageRank có bước dịch chuyển (Mục 3).
5. Chọn số vòng lặp từ định lý co (Mục 3).
6. Viết một vòng PageRank bằng một công việc MapReduce (Mục 4).
7. Tính bộ nhớ và số byte của một vòng khi chia khối (Mục 4, 5).

## Kiến thức tiên quyết

Số hiệu `01.k`, `02.k` chỉ ghi chú Bài 01, Bài 02. Bài 02 dùng $n$ cho số bản ghi, $N$ cho cấp ma trận, $m$ và $r$ cho số tác vụ Map và Reduce, $z$ cho chỉ số tác vụ Reduce, $k$ cho chỉ số cột, $\beta$ và $\delta$ cho số dải và chỉ số dải, $q$ cho kích thước reducer và $\tau$ cho thời gian một phép cộng; chương này dùng các chữ đó với nghĩa của Bảng ký hiệu.

- **Mô hình chi phí** (Định nghĩa 01.13). Khối lượng tính, bộ nhớ và dữ liệu truyền là các đại lượng riêng, mỗi đại lượng đếm theo một đơn vị.
- **Chứng minh bằng bất biến vòng lặp** (Mệnh đề 01.12). Một tính chất đúng trước vòng lặp, được mỗi lần lặp giữ, và khi vòng lặp kết thúc thì cho kết luận.
- **Một công việc MapReduce** (Định nghĩa 02.10, Thuật toán 02.11, Mệnh đề 02.13). Map phát các cặp khóa–giá trị; hàm phân phối gửi mọi cặp cùng khóa tới cùng một tác vụ Reduce; Reduce được gọi đúng một lần cho mỗi khóa, với danh sách mọi giá trị của khóa đó.
- **Hàm Combine** (Định nghĩa 02.19, Thuật toán 02.20, Mệnh đề 02.21, 02.22). Combine gộp các cặp cùng khóa ngay trong một tác vụ Map. Nếu Reduce trả $\phi(\bigoplus L)$ với phép $\oplus$ kết hợp và giao hoán, và Combine phát cặp gồm khóa và $\bigoplus L$, thì kết quả của công việc không đổi, còn số cặp tới Reduce giảm.
- **Nhân ma trận–véc-tơ** (Định nghĩa 02.4, Thuật toán 02.27, Nhận xét 02.28, Mệnh đề 02.29). Ma trận lưu thành các bản ghi $(i,j,a_{ij})$ của phần tử khác 0; Map phát $(i,a_{ij}v_j)$ với khóa là chỉ số hàng, Reduce cộng các giá trị của mỗi khóa. Một hàng không có phần tử khác 0 không có cặp nào, nên Reduce không được gọi cho khóa của hàng đó; bước *điền hàng vắng* ở cuối thuật toán đặt $y_i=0$. Mỗi tác vụ Map giữ cả véc-tơ $v$ trong bộ nhớ.
- **Chia dải dọc** (Thuật toán 02.31, Mệnh đề 02.32). Khi $v$ không vừa bộ nhớ, ma trận được chia thành các dải cột và $v$ thành các đoạn tương ứng; mỗi tác vụ chỉ đọc một đoạn của $v$.
- **Chi phí truyền thông và thời gian** (Định nghĩa 02.2, 02.16). Đại lượng $I$ là tổng đầu vào của các tác vụ Map, $H$ là tổng đầu vào của các tác vụ Reduce, và chi phí truyền thông của công việc là $C=I+H$. Thời gian một pha là cực đại, qua các máy, của tổng thời gian các tác vụ mà mỗi máy chạy trong pha; mức tăng tốc trên $P$ máy là $T_1/T_P$.
- **Đồ thị, đại số tuyến tính, xác suất** (Toán rời rạc, Đại số tuyến tính, Xác suất). Đồ thị có hướng, bậc ra, thành phần liên thông mạnh; tích ma trận–véc-tơ, chuẩn $\lVert x\rVert_1=\sum_i\lvert x_i\rvert$; phân phối xác suất trên một tập hữu hạn.

**Câu hỏi ôn nhanh.**

1. Ma trận $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ lưu bằng ba bản ghi khác 0, và $v=(4,5)$. Theo Thuật toán 02.27, tác vụ Map đọc bản ghi $(1,2,2)$ phát cặp nào, và Reduce của khóa 2 trả gì?
2. Reduce trả trung bình cộng của danh sách. Một tác vụ Map có các giá trị 2, 4 của một khóa, tác vụ kia có giá trị 9. Combine phát trung bình cục bộ thì Reduce trả gì, và điều kiện nào của Mệnh đề 02.21 bị vi phạm?
3. Tính $\lVert(1/2,-1/4,-1/4)\rVert_1$.

::: solution Lời giải câu hỏi ôn nhanh
1. Cặp $(1,a_{12}v_2)=(1,2\cdot5)=(1,10)$. Hàng 2 chỉ có bản ghi $(2,2,3)$, nên Reduce của khóa 2 nhận $[15]$ và trả $(2,15)$.
2. Combine phát 3 và 9, Reduce trả $(3+9)/2=6$ thay cho $(2+4+9)/3=5$. Trung bình cộng không có dạng $\phi(\bigoplus L)$ với giá trị Combine phát là $\bigoplus L$: Combine phải phát cặp (tổng, số lượng) để Reduce chia ở cuối.
3. $1/2+1/4+1/4=1$.
:::

## Bảng ký hiệu

Mỗi ký hiệu trong bảng giữ một nghĩa trong cả chương; $i$, $j$ chỉ trang, $t$ chỉ vòng lặp, $a$, $b$ chỉ đoạn trang; các ký hiệu chỉ dùng trong một khối được gọi tên ở nơi dùng.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $G=(V,E)$; $n$; $m$ | đồ thị web; số trang; số liên kết | $n,m$ nguyên dương |
| $d_j$; $\mathcal D$ | bậc ra của trang $j$; tập nút cụt, các trang có $d_j=0$ | |
| $M_0$; $\bar M$ | ma trận liên kết; ma trận bù nút cụt | $n\times n$, không âm |
| $r^t$; $r^*$; $u$ | véc-tơ điểm sau $t$ vòng; điểm cố định của phép lặp đang xét ($M_0$ ở Mục 2, $F$ từ Mục 3); véc-tơ đều, $u_i=1/n$ | phân phối trên $V$ |
| $\mathbf 1$; $\mathbf 1_{\mathcal D}$ | véc-tơ có mọi thành phần bằng 1; véc-tơ chỉ thị của $\mathcal D$ | $\mathbb R^n$ |
| $\beta$; $F$ | hệ số đi theo liên kết; ánh xạ một vòng có dịch chuyển | $0<\beta<1$ |
| $\delta(r)$; $c$ | tổng điểm trên các nút cụt; phần chung $\big((1-\beta)+\beta\delta\big)/n$ | |
| $\Delta_t$; $\tau$; $K$ | độ thay đổi $\lVert r^{t+1}-r^t\rVert_1$; ngưỡng dừng; số vòng tối đa | $\tau>0$; $K\ge1$ |
| $z$ | tổng các phần điểm mỗi trang nhận qua liên kết, $z=M_0r$ | |
| $k$; $M_{ab}$; $R$ | số đoạn trang; khối gồm các liên kết từ đoạn $b$ tới đoạn $a$; số bản ghi của các khối | $1\le a,b\le k$ |
| $S_{\text{dense}}$, $S_{\text{adj}}$, $S_{\text{blocks}}$ | dung lượng của ma trận đặc, danh sách liên kết ra, các khối | byte |
| $I$; $H$; $q$ | đầu vào Map; đầu vào Reduce; số cặp tới Reduce khi có Combine | byte; số cặp |
| $B_{\text{task}}$; $B_{\max}$; $B_{\text{buf}}$ | bộ nhớ một tác vụ; bộ nhớ cấp cho một tác vụ; bộ đệm đọc | byte |
| $P$; $c_e$; $W$; $w_{\max}$; $T_{\text{map}}$ | số máy; thời gian xử lý một liên kết; tổng việc, việc của tác vụ nặng nhất và thời gian của pha Map | giây, trừ $P$ |

<!-- note-topic-id: lec-03-topic-01 -->
## 1. Xếp hạng trang web và tính trên đồ thị lớn

Thuật toán 02.27 nhân một ma trận với một véc-tơ bằng một công việc MapReduce khi mỗi tác vụ Map giữ được cả véc-tơ (Mệnh đề 02.29). Xếp hạng trang web theo liên kết dẫn tới những phép nhân như vậy trên một ma trận rất lớn. Giả sử đồ thị web có $n=10^9$ trang và trung bình khoảng 10 liên kết ra mỗi trang (MMDS, §5.2.1, tr.190), tức $m\approx10^{10}$ liên kết; web thật có hàng chục tới hàng trăm tỷ trang (MMDS, tr.180). Có hai bài toán trên đồ thị này:

- xếp hạng các trang chỉ từ các liên kết;
- tính một vòng của phép xếp hạng khi một máy không giữ nổi đồ thị và các véc-tơ điểm.

![Sơ đồ hai cột. Cột trái: bài toán xếp hạng (Mục 1.1), xuống Mục 2, phép lặp lũy thừa, hỏng khi có nút cụt, bẫy hay chu kỳ, rồi xuống Mục 3, bù nút cụt và dịch chuyển, hội tụ trên mọi đồ thị. Cột phải, thấp hơn một hàng: bài toán một vòng (Mục 1.2), xuống Mục 4, MapReduce, rồi xuống Mục 5, chia khối. Mũi tên ngang ghi một vòng nối Mục 3 với Mục 4.](img/lec-03/note-cau-truc-bai-03.svg)

Cột trái đi từ phép lặp vòng chia điểm tới quy tắc đã sửa để hội tụ trên mọi đồ thị; cột phải tính một vòng của quy tắc đó trên đồ thị lớn; mũi tên ngang là một vòng.

<!-- note-topic-id: lec-03-topic-02 -->
### 1.1 Bài toán xếp hạng trang theo liên kết

Máy tìm kiếm thời kỳ đầu xếp hạng một trang theo số lần và vị trí các từ của truy vấn xuất hiện trong trang. Cách này dễ bị lừa: người bán áo chép từ "movie" hàng nghìn lần vào trang của mình với màu chữ trùng màu nền, và trang bán áo đứng đầu kết quả của truy vấn "movie". Cách gian lận này gọi là *thư rác theo từ* (term spam). Một trang khó tự nâng điểm của mình nếu điểm đó lấy từ liên kết mà các trang khác đặt tới nó.

::: example Ví dụ 03.1 (Bốn trang web)
**Dữ kiện.** Đồ thị của MMDS Hình 5.1 (tr.178) có bốn trang A, B, C, D và tám liên kết:

- $\mathrm A\to\mathrm B$, $\mathrm A\to\mathrm C$, $\mathrm A\to\mathrm D$;
- $\mathrm B\to\mathrm A$, $\mathrm B\to\mathrm D$;
- $\mathrm C\to\mathrm A$;
- $\mathrm D\to\mathrm B$, $\mathrm D\to\mathrm C$.

**Bậc ra.** Số trang mà mỗi trang trỏ tới: $d_{\mathrm A}=3$, $d_{\mathrm B}=2$, $d_{\mathrm C}=1$, $d_{\mathrm D}=2$.
:::

![Đồ thị bốn trang: A và B ở hàng trên, C và D ở hàng dưới; tám mũi tên có hướng: A tới B, C, D; B tới A và D; C tới A; D tới B và C.](img/lec-03/graph-pages.svg)

Mọi trang của đồ thị này có liên kết ra, và từ mỗi trang đi theo các mũi tên tới được mọi trang khác. Đồ thị là ví dụ xuyên suốt của chương; ta gọi nó là đồ thị bốn trang.

::: definition Định nghĩa 03.1 (Đồ thị web và bài toán xếp hạng)
**Đồ thị web.** Đồ thị có hướng hữu hạn $G=(V,E)$ có $n=\lvert V\rvert\ge1$ nút, mỗi nút là một trang, và $m=\lvert E\rvert$ cạnh. Cạnh $j\to i$ thuộc $E$ khi trang $j$ có ít nhất một liên kết tới trang $i$; nhiều liên kết từ $j$ tới $i$ gộp thành một cạnh, và cạnh $j\to j$, gọi là *khuyên* (self-loop), được phép.

**Bậc ra.** Bậc ra (out-degree) của trang $j$ là $d_j=\lvert\{i:j\to i\}\rvert$.

**Bài toán xếp hạng.** Đầu vào là $G$. Đầu ra là một véc-tơ điểm $r\in\mathbb R^n$ với $r_i\ge0$ và $\sum_{i\in V}r_i=1$, cùng thứ tự các trang theo điểm giảm dần. Đồ thị và các véc-tơ điểm vừa bộ nhớ một máy; đại lượng cần nhỏ là số phép toán.
:::

Hai điều kiện của đầu ra cho phép đọc điểm như một phân phối xác suất trên các trang. Hai điều kiện này không xác định $r$: véc-tơ đều $u$, với $u_i=1/n$, thỏa cả hai. Quy tắc đơn giản nhất lấy điểm từ các cạnh là đếm liên kết vào.

::: example Ví dụ 03.2 (Đếm liên kết vào)
**Dữ kiện.** Đồ thị bốn trang của Ví dụ 03.1.

**Đếm.** A nhận liên kết từ B, C; B từ A, D; C từ A, D; D từ A, B. Mỗi trang có 2 liên kết vào.

**Chuẩn hóa.** Chia cho tổng 8: mỗi trang được $2/8=1/4$, và bốn trang đồng hạng.
:::

![Cùng đồ thị bốn trang; hai cạnh vào A, từ B và từ C, được vẽ đậm, các cạnh còn lại nhạt; ghi chú A nhận 2 liên kết vào.](img/lec-03/graph-inlinks.svg)

Đếm liên kết vào coi hai liên kết vào A ngang giá, dù C chỉ trỏ tới A còn B chia sự chú ý cho A và D. Nó cũng bị lừa như thư rác theo từ: người bán áo dựng một *cụm thao túng* (spam farm) một triệu trang, mỗi trang trỏ vào trang bán áo, và trang bán áo nhận một triệu liên kết vào. Một liên kết phải có giá trị theo điểm của trang nguồn và theo số trang mà nguồn trỏ tới.

Về mặt ý tưởng, mỗi trang có một lượng điểm và chia đều lượng đó cho các trang nó trỏ tới; điểm mới của một trang là tổng các phần nó nhận được. Một liên kết là một phiếu bầu của nguồn cho đích, và phiếu của nguồn có điểm cao nặng hơn.

::: example Ví dụ 03.3 (Một vòng chia điểm trên bốn trang)
**Dữ kiện.** Đồ thị bốn trang, $d=(3,2,1,2)$; mỗi trang bắt đầu với điểm $1/4$.

**Chia tại nguồn.**

- A chia $1/4$ cho ba đích: B, C, D mỗi trang nhận $1/12$.
- B chia cho hai đích: A và D mỗi trang nhận $1/8$.
- C chuyển cả $1/4$ cho A.
- D chia cho hai đích: B và C mỗi trang nhận $1/8$.

**Cộng tại đích.**

- A nhận từ B và C: $1/8+1/4=3/8$.
- B nhận từ A và D: $1/12+1/8=5/24$; C và D cũng nhận $1/12+1/8=5/24$.

**Kết quả.** Điểm mới là $(3/8,5/24,5/24,5/24)$: A đứng đầu, B, C, D đồng hạng.
:::

![Trang A bên trái với điểm cũ 1/4 gửi ba mũi tên tới B, C, D bên phải, mỗi mũi tên mang 1/12, tức một phần ba của 1/4.](img/lec-03/graph-distribute.svg)

Mỗi mũi tên mang điểm của nguồn chia cho bậc ra của nguồn, nên liên kết từ C tới A nặng gấp đôi liên kết từ B tới A.

::: definition Định nghĩa 03.2 (Vòng chia điểm đồng bộ)
Cho đồ thị web $G$ có $d_j>0$ với mọi trang $j$, và véc-tơ điểm $r\in\mathbb R^n$. **Một vòng chia điểm** tạo véc-tơ $z\in\mathbb R^n$ với
$$
z_i=\sum_{j:\,j\to i}\frac{r_j}{d_j},\qquad i\in V.
$$
Vòng chia điểm là **đồng bộ**: mọi thành phần $z_i$ được tính từ cùng một véc-tơ $r$, và $r$ không đổi trong khi tính.
:::

Số hạng $r_j/d_j$ là phần mà nguồn $j$ gửi qua một liên kết; nó phụ thuộc bậc ra của nguồn, không phụ thuộc đích. Tổng chạy trên các nguồn trỏ tới $i$, nên một trang không có liên kết vào nhận $z_i=0$. Ví dụ 03.3 là một vòng với $r=u$: $z_{\mathrm A}=r_{\mathrm B}/d_{\mathrm B}+r_{\mathrm C}/d_{\mathrm C}=1/8+1/4=3/8$.

Hai cách tính khác định nghĩa cho kết quả khác trên cùng bốn trang:

- chia theo bậc vào của đích thay cho bậc ra của nguồn: mọi trang có bậc vào 2, nên mỗi trang nhận $\tfrac14\cdot\tfrac12+\tfrac14\cdot\tfrac12=\tfrac14$, đúng kết quả đếm liên kết vào, và A mất vị trí đầu;
- tính lần lượt A, B, C, D và dùng ngay điểm vừa tính: A vẫn nhận $3/8$, nhưng B nhận $\tfrac{3/8}3+\tfrac18=\tfrac14$, C và D cũng nhận $\tfrac14$, và tổng bốn điểm là $3/8+3/4=9/8$.

Quy tắc chia điểm đã được dùng để xếp hạng trên web thật:

- PageRank là một trong các hệ thống xếp hạng lõi của Google từ khi ra đời; cách PageRank hoạt động đã thay đổi nhiều, và nó vẫn là một phần của các hệ thống xếp hạng lõi (Google Search Central, "A Guide to Google Search Ranking Systems", mục "Link analysis systems and PageRank");
- một máy tìm kiếm chỉ xét các trang chứa các từ của truy vấn, và PageRank là một thành phần của điểm của các trang đó, bên cạnh vị trí xuất hiện của từ (MMDS, §5.1.6, tr.187);
- hàm `pagerank` của thư viện NetworkX và thủ tục PageRank của Neo4j Graph Data Science lặp quy tắc này trên một đồ thị trong bộ nhớ hay trong cơ sở dữ liệu đồ thị; điểm Neo4j trả về không chuẩn hóa về tổng 1 (NetworkX, `networkx.pagerank`; Neo4j Graph Data Science, "PageRank").

<!-- note-topic-id: lec-03-topic-03 -->
### 1.2 Bài toán tính một vòng trên đồ thị lớn

Trên bốn trang, một vòng chia điểm tính tay được. Với một tỷ trang, ma trận $n\times n$ của các hệ số $1/d_j$ không lưu được ở dạng đặc.

::: example Ví dụ 03.4 (Ma trận đặc của một tỷ trang)
**Dữ kiện.** $n=10^9$ trang, $m\approx10^{10}$ liên kết; mỗi số thực 8 byte.

**Ma trận đặc.** Ma trận $n\times n$ của các hệ số $1/d_j$ có $n^2=10^{18}$ ô, nên lưu mọi ô cần
$$
S_{\text{dense}}=8n^2=8\cdot10^{18}\ \text{byte}.
$$

**Véc-tơ.** Một véc-tơ điểm cần $8n=8\cdot10^9$ byte; véc-tơ cũ $r$ và véc-tơ kết quả $z$ cần $16n=1{,}6\cdot10^{10}$ byte.

**Độ thưa.** Chỉ $m/n^2=10^{10}/10^{18}=10^{-8}$ số ô của ma trận khác 0.
:::

Bài toán thứ hai:

- **Đầu vào.** Đồ thị web với $n=10^9$ trang và $m\approx10^{10}$ liên kết, lưu trên hệ thống tệp phân tán; véc-tơ điểm $r$ trên đĩa; $P$ máy, mỗi tác vụ được cấp $B_{\max}$ byte bộ nhớ.
- **Đầu ra.** Véc-tơ $z$ với $z_i=\sum_{j\to i}r_j/d_j$ cho mọi trang $i$.
- **Giới hạn.** $B_{\max}$ nhỏ hơn $16n$ byte; các đại lượng cần nhỏ là $I$, $H$ của Định nghĩa 02.2 và thời gian pha Map của Định nghĩa 02.16.

Bài toán này xuất hiện khi PageRank được tính trên cụm máy. Một lần tính PageRank trên web cần cỡ 50 phép nhân ma trận–véc-tơ (MMDS, §5.2, tr.189). Thư viện GraphX của Apache Spark lưu đồ thị thành một cấu trúc phân tán và có hàm PageRank lặp tới khi điểm thay đổi ít hơn một dung sai (Apache Spark, "GraphX Programming Guide", mục "Property Graph" và "PageRank").

**Câu hỏi tự kiểm tra.**

1. Đồ thị ba trang có các cạnh $\mathrm A\to\mathrm B$, $\mathrm A\to\mathrm C$, $\mathrm B\to\mathrm C$, $\mathrm C\to\mathrm A$. Tính một vòng chia điểm từ $u$ theo Định nghĩa 03.2.
2. Trên đồ thị bốn trang, đếm liên kết vào cho bốn trang đồng hạng, còn một vòng chia điểm cho A điểm cao nhất. Số hạng nào của $z_{\mathrm A}$ tạo khác biệt đó?
3. Với $n=10^6$ trang, ma trận đặc $n\times n$ và một véc-tơ điểm cần bao nhiêu byte?

::: solution Lời giải câu hỏi tự kiểm tra
1. $d=(2,1,1)$. $z_{\mathrm A}=r_{\mathrm C}/1=1/3$, $z_{\mathrm B}=r_{\mathrm A}/2=1/6$, $z_{\mathrm C}=r_{\mathrm A}/2+r_{\mathrm B}/1=1/2$; tổng bằng 1.
2. Số hạng $r_{\mathrm C}/d_{\mathrm C}=1/4$: C chỉ có một đích nên chuyển cả điểm của mình cho A, còn mỗi liên kết khác mang $1/12$ hoặc $1/8$.
3. $8\cdot10^{12}$ byte cho ma trận đặc; $8\cdot10^6$ byte cho một véc-tơ.
:::

Một vòng từ $u$ cho $(3/8,5/24,5/24,5/24)\ne u$ trên bốn trang, và vòng thứ hai cho A điểm $5/16$: mỗi vòng đổi véc-tơ điểm. Trên một tỷ trang, riêng hai véc-tơ của một vòng đã cần $1{,}6\cdot10^{10}$ byte.

<!-- note-topic-id: lec-03-topic-04 -->
## 2. Xếp hạng trang: phép lặp lũy thừa

Bài toán xếp hạng cần một phân phối mà một vòng chia điểm giữ nguyên, tính bằng các vòng chia điểm, mỗi vòng duyệt mỗi cạnh một lần.

<!-- note-topic-id: lec-03-topic-05 -->
### 2.1 Tính chất: vòng chia điểm là phép nhân với ma trận liên kết

Mỗi nguồn $j$ gửi cùng một phần $r_j/d_j$ qua mỗi liên kết ra. Xếp các hệ số $1/d_j$ theo cột nguồn và hàng đích, ta được một ma trận, và vòng chia điểm thành một phép nhân ma trận–véc-tơ.

::: definition Định nghĩa 03.3 (Ma trận liên kết)
Cho đồ thị web $G$ với các trang đánh số $1,\ldots,n$. **Ma trận liên kết** (transition matrix) $M_0\in\mathbb R^{n\times n}$ có phần tử ở hàng $i$, cột $j$
$$
(M_0)_{ij}=\begin{cases}1/d_j&\text{nếu }j\to i,\\0&\text{nếu không.}\end{cases}
$$
:::

Cột $j$ mô tả trang nguồn $j$: các phần tử khác 0 của cột nằm ở hàng của các đích và đều bằng $1/d_j$, nên cột của một trang có $d_j>0$ có tổng 1. Một trang có $d_j=0$ không có cạnh ra, nên cột của nó toàn 0. Hàng $i$ mô tả trang đích $i$: phần tử khác 0 của hàng nằm ở cột của các nguồn trỏ tới $i$.

::: example Ví dụ 03.5 (Ma trận liên kết của bốn trang)
**Dữ kiện.** Đồ thị bốn trang, $d=(3,2,1,2)$; hàng và cột theo thứ tự A, B, C, D.

**Lập theo cột.** Cột A có $1/3$ ở hàng B, C, D; cột B có $1/2$ ở hàng A, D; cột C có $1$ ở hàng A; cột D có $1/2$ ở hàng B, C:
$$
M_0=\begin{pmatrix}0&1/2&1&0\\1/3&0&0&1/2\\1/3&0&0&1/2\\1/3&1/2&0&0\end{pmatrix}.
$$

Hàng A có hai phần tử khác 0, ở cột B và cột C, đúng hai liên kết vào A.
:::

![Bên trái, A trỏ tới B, C, D; đường nét đứt nối mỗi đích với hàng tương ứng của cột A, nơi ghi 1/3; hàng A của cột A ghi 0 vì A không trỏ tới chính nó.](img/lec-03/visual-column-a.svg)

Mỗi cạnh $\mathrm A\to x$ đặt $1/3$ vào hàng $x$ của cột A. Ghi các cạnh *vào* A ở cột A cho cột $(0,1/2,1,0)^{\mathsf T}$, chính là hàng A đã chuyển vị; cột này có tổng $3/2$, nên không là cột A của $M_0$.

::: proposition Mệnh đề 03.4 (Vòng chia điểm là phép nhân với ma trận liên kết)
**Giả thiết.** $G$ là đồ thị web, $M_0$ là ma trận liên kết của nó, $r\in\mathbb R^n$.

**Kết luận.**

- (a) Với mọi trang $i$, $(M_0r)_i=\sum_{j:\,j\to i}r_j/d_j$; khi mọi $d_j>0$, $M_0r$ là véc-tơ $z$ của Định nghĩa 03.2.
- (b) Mọi phần tử của $M_0$ không âm; cột $j$ có tổng 1 khi $d_j>0$ và tổng 0 khi $d_j=0$.
- (c) Nếu mọi $d_j>0$ và $r$ là một phân phối thì $M_0r$ là một phân phối.
:::

::: proof
**Thành phần $i$.** Theo định nghĩa tích ma trận–véc-tơ, $(M_0r)_i=\sum_{j=1}^n(M_0)_{ij}r_j$. Theo Định nghĩa 03.3, số hạng thứ $j$ bằng $r_j/d_j$ khi $j\to i$ và bằng 0 khi không, nên tổng chỉ còn các nguồn trỏ tới $i$. Đó là (a).

**Tổng mỗi cột.** Cột $j$ có $d_j$ phần tử bằng $1/d_j$ khi $d_j>0$, tổng $d_j\cdot1/d_j=1$; khi $d_j=0$ cột toàn 0. Đó là (b).

**Phân phối.** $M_0\ge0$ và $r\ge0$ cho $M_0r\ge0$. Đổi thứ tự hai tổng,
$$
\sum_{i=1}^n(M_0r)_i=\sum_{j=1}^nr_j\sum_{i=1}^n(M_0)_{ij}=\sum_{j=1}^nr_j=1,
$$
trong đó dấu bằng thứ hai dùng (b) với mọi $d_j>0$, và dấu bằng cuối dùng $r$ là phân phối. Đó là (c). $\square$
:::

Phần (a) cho thấy một vòng chia điểm là bài toán nhân ma trận–véc-tơ của Định nghĩa 02.4 với ma trận $M_0$, véc-tơ $r$, và chỉ số hàng là trang đích. Phần (c) cần mọi trang có liên kết ra: một cột toàn 0 làm mất số hạng $r_j$ của cột đó trong tổng. Một ma trận không âm có mọi cột tổng không quá 1 gọi là **dưới ngẫu nhiên** (substochastic); khi mọi cột có tổng đúng 1, ma trận gọi là **ngẫu nhiên theo cột** (column-stochastic). Theo (b), $M_0$ luôn dưới ngẫu nhiên, và ngẫu nhiên theo cột khi và chỉ khi không trang nào có $d_j=0$. Web thật có những trang như vậy, và có những nhóm trang không trỏ ra ngoài nhóm.

::: definition Định nghĩa 03.5 (Nút cụt và bẫy liên kết)
Cho đồ thị web $G=(V,E)$.

- Một **nút cụt** (dead end) là một trang $j$ có $d_j=0$; $\mathcal D=\{j\in V:d_j=0\}$ là tập nút cụt.
- Một **bẫy liên kết** (spider trap) là một tập trang $T\subseteq V$ khác rỗng sao cho mọi trang của $T$ có liên kết ra và mọi liên kết ra từ một trang của $T$ đều tới một trang của $T$.
:::

Hai biến thể của đồ thị bốn trang làm ví dụ cho hai khái niệm.

- **Biến thể C cụt** (MMDS Hình 5.3, tr.183): bỏ cạnh $\mathrm C\to\mathrm A$. Khi đó $d=(3,2,0,2)$, $\mathcal D=\{\mathrm C\}$, và cột C của $M_0$ toàn 0.
- **Biến thể bẫy C** (MMDS Hình 5.6, tr.186): thay cạnh $\mathrm C\to\mathrm A$ bằng cạnh $\mathrm C\to\mathrm C$. Khi đó $d=(3,2,1,2)$, không có nút cụt, và $T=\{\mathrm C\}$ là một bẫy liên kết.

![Đồ thị bốn trang đã xóa cạnh C tới A; C không còn mũi tên đi ra, tô màu nhạt, ghi không có liên kết ra.](img/lec-03/model-dead-end.svg)

![Đồ thị bốn trang trong đó cạnh C tới A được thay bằng cạnh từ C về chính C; nút C tô màu nhạt.](img/lec-03/model-spider-trap.svg)

Tập $\{\mathrm A,\mathrm B,\mathrm C,\mathrm D\}$ của đồ thị bốn trang gốc cũng thỏa định nghĩa bẫy liên kết, vì không cạnh nào đi ra ngoài đồ thị; định nghĩa có ích khi $T$ là một phần nhỏ của $V$. Tập $\{\mathrm C\}$ của biến thể C cụt không là bẫy, vì C không có liên kết ra.

<!-- note-topic-id: lec-03-topic-06 -->
### 2.2 Ý tưởng và mã giả

Một cách trực quan, xét một *người lướt ngẫu nhiên* (random surfer): ở mỗi bước, người đó đứng ở một trang và chọn đều một trong các liên kết ra của trang để đi tiếp. Nếu ở bước $t$ người đó ở trang $j$ với xác suất $r^t_j$, thì người đó tới trang $i$ qua liên kết $j\to i$ với xác suất $r^t_j/d_j$, nên ở bước $t+1$ người đó ở $i$ với xác suất $\sum_{j\to i}r^t_j/d_j=(M_0r^t)_i$. Bắt đầu từ một trang chọn đều, $r^t=M_0^tu$ là phân phối vị trí của người lướt sau $t$ bước.

![Trang j bên trái mang điểm cũ r_j; ba mũi tên tới ba trang đích bên phải, mỗi mũi tên mang r_j/d_j; nhãn bước t tới t + 1.](img/lec-03/model-one-round.svg)

Điểm cần tìm là một phân phối không đổi qua một bước: $r=M_0r$. Với bốn trang, giải hệ này bằng phép khử Gauss là đủ; với $n=10^9$, phép khử Gauss tốn thời gian bậc ba theo $n$, cỡ $10^{27}$ phép toán. Phép lặp lũy thừa thay việc giải hệ bằng các vòng chia điểm: bắt đầu từ $u$, mỗi vòng duyệt mỗi cạnh một lần, và dừng khi độ thay đổi
$$
\Delta_t=\lVert r^{t+1}-r^t\rVert_1=\sum_{i\in V}\lvert r^{t+1}_i-r^t_i\rvert
$$
không vượt một ngưỡng $\tau$.

::: algorithm Thuật toán 03.6 (Phép lặp lũy thừa: LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI)
**Đầu vào.** Đồ thị web $G$ cho bằng danh sách đích của mỗi trang $j$, không có phần tử lặp; ngưỡng $\tau>0$; số vòng tối đa $K\ge1$.

**Đầu ra.** Véc-tơ điểm $r$ và số vòng đã chạy.

**Giả thiết.** Mọi đích trong các danh sách là trang của $V$; phép toán số học chính xác.

**Các bước.**

- LẶP-LŨY-THỪA($G$, $\tau$, $K$):
  1. *khởi tạo:* $r_i\leftarrow1/n$ với mọi trang $i$.
  2. Với $t=0,1,\ldots,K-1$:
     - *chia điểm:* $r'\leftarrow$ MỘT-VÒNG($G$, $r$);
     - *đo thay đổi:* $\Delta\leftarrow$ ĐỘ-THAY-ĐỔI($r$, $r'$), rồi $r\leftarrow r'$;
     - *dừng:* nếu $\Delta\le\tau$, trả $(r,t+1)$.
  3. Trả $(r,K)$.
- MỘT-VÒNG($G$, $r$):
  1. $r'_i\leftarrow0$ với mọi trang $i$.
  2. Với mỗi trang $j$ có $d_j>0$ và mỗi đích $i$ của $j$: $r'_i\leftarrow r'_i+r_j/d_j$.
  3. Trả $r'$.
- ĐỘ-THAY-ĐỔI($r$, $r'$): trả $\sum_i\lvert r'_i-r_i\rvert$.

**Dừng.** Vòng lặp theo $t$ chạy không quá $K$ lần.

**Chi phí.** Mô hình đếm phép toán trên số thực trong một vòng (Định nghĩa 01.13):

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *chia điểm*: đặt $r'_i\leftarrow0$ | $n$ trang | một phép gán | $n$ |
| *chia điểm*: cộng qua cạnh | $m$ cạnh | một phép chia–cộng | $m$ |
| *đo thay đổi* | $n$ trang | một phép trừ–cộng | $n$ |

Mỗi vòng tốn $2n+m$ phép toán; bộ nhớ làm việc gồm $r$ và $r'$, $16n$ byte với 8 byte một điểm, cộng các danh sách đích.
:::

MỘT-VÒNG ghi vào véc-tơ mới $r'$ và chỉ đọc véc-tơ cũ $r$, nên mọi phần điểm của một vòng được tính từ cùng một véc-tơ, đúng tính đồng bộ của Định nghĩa 03.2. Vòng lặp theo cạnh của MỘT-VÒNG bỏ qua nút cụt, vì nút cụt không có đích. Thuật toán để ngỏ cách chọn $\tau$ và $K$.

::: example Ví dụ 03.6 (Chạy tay phép lặp lũy thừa trên bốn trang)
**Dữ kiện.** Đồ thị bốn trang; $\tau=10^{-3}$. Theo các hàng của $M_0$ trong Ví dụ 03.5, MỘT-VÒNG tính
$$
\begin{gathered}
r'_{\mathrm A}=\tfrac12r_{\mathrm B}+r_{\mathrm C},\qquad r'_{\mathrm B}=r'_{\mathrm C}=\tfrac13r_{\mathrm A}+\tfrac12r_{\mathrm D},\\
r'_{\mathrm D}=\tfrac13r_{\mathrm A}+\tfrac12r_{\mathrm B}.
\end{gathered}
$$

**Khởi tạo, chia điểm, đo thay đổi.** Ba vòng đầu:

| $t$ | $r^t_{\mathrm A}$ | $r^t_{\mathrm B}=r^t_{\mathrm C}=r^t_{\mathrm D}$ | $\Delta_{t-1}$ |
|---|---|---|---|
| 0 | $1/4$ | $1/4$ | |
| 1 | $3/8$ | $5/24$ | $1/8+3\cdot1/24=1/4$ |
| 2 | $5/16$ | $11/48$ | $1/16+3\cdot1/48=1/8$ |
| 3 | $11/32$ | $7/32$ | $1/32+3\cdot1/96=1/16$ |

**Công thức đóng.** Khi $r_{\mathrm B}=r_{\mathrm C}=r_{\mathrm D}$, hai công thức của $r'_{\mathrm B}$ và $r'_{\mathrm D}$ cho cùng giá trị, nên từ $u$, B, C, D bằng nhau ở mọi vòng. Đặt $a_t=r^t_{\mathrm A}$; khi đó $r^t_{\mathrm B}=(1-a_t)/3$ và
$$
\begin{gathered}
a_{t+1}=\tfrac12\cdot\tfrac{1-a_t}3+\tfrac{1-a_t}3=\tfrac{1-a_t}2,\\
a_t-\tfrac13=-\tfrac12\Big(a_{t-1}-\tfrac13\Big),\qquad a_t=\tfrac13-\tfrac1{12}\Big(-\tfrac12\Big)^t .
\end{gathered}
$$
Từ $r^t$ sang $r^{t+1}$, A thay đổi $\lvert a_{t+1}-a_t\rvert=\tfrac18\cdot2^{-t}$ và mỗi trang B, C, D thay đổi một phần ba lượng đó, nên $\Delta_t=2\cdot\tfrac18\cdot2^{-t}=2^{-(t+2)}$.

**Dừng.** $2^{-(t+2)}\le10^{-3}$ khi $t+2\ge10$, tức lần đầu ở $t=8$: thuật toán trả sau 9 vòng
$$
r^9=\Big(\frac{683}{2048},\frac{455}{2048},\frac{455}{2048},\frac{455}{2048}\Big).
$$

**Giới hạn của dãy.** Khi $t\to\infty$, $a_t\to1/3$ và $r^t\to r^*=(1/3,2/9,2/9,2/9)$; $\lVert r^t-r^*\rVert_1=2\cdot\tfrac1{12}\cdot2^{-t}$, với $t=9$ là $1/3072$.
:::

A đứng đầu vì nhận toàn bộ điểm của C, trang chỉ trỏ tới A. B, C, D cùng điểm dù $d_{\mathrm C}=1$ còn $d_{\mathrm B}=d_{\mathrm D}=2$: điểm đo lượng nhận được từ các nguồn, không đo số liên kết ra.

<!-- note-topic-id: lec-03-topic-07 -->
### 2.3 Cài đặt

Gói thực hành của chương (`materials/lec-03/code/`) cài Thuật toán 03.6 bằng ba hàm Python cùng tên với ba thủ tục của thuật toán:

- đồ thị là một từ điển trang → danh sách đích; nút cụt có danh sách rỗng;
- `mot_vong` tạo từ điển mới `r_moi` và chỉ đọc `r`, đúng cập nhật đồng bộ;
- tham số `mot` của `lap_luy_thua` là số một của phép tính: `Fraction(1)` cho số học chính xác để so với số tay, `1.0` cho số thực dấu phẩy động.

```python fold
from fractions import Fraction


def mot_vong(G, r):
    """MỘT-VÒNG: một vòng chia điểm đồng bộ, trả r' = M_0 r.

    G: từ điển trang -> danh sách đích (nút cụt có danh sách rỗng).
    r: từ điển trang -> điểm cũ; hàm chỉ đọc r.
    """
    r_moi = {i: 0 for i in G}
    for j, dich in G.items():
        if dich:                                  # nút cụt không có đích
            phan = r[j] / len(dich)               # r_j / d_j
            for i in dich:                        # chia điểm
                r_moi[i] += phan
    return r_moi


def do_thay_doi(r, r_moi):
    """ĐỘ-THAY-ĐỔI: chuẩn l1 của r' - r."""
    return sum(abs(r_moi[i] - r[i]) for i in r)


def lap_luy_thua(G, tau, K, mot_vong=mot_vong, mot=Fraction(1)):
    """LẶP-LŨY-THỪA: trả (r, số vòng đã chạy).

    mot_vong là hàm con một vòng (G, r) -> r'; mot là số một của phép tính.
    """
    n = len(G)
    r = {i: mot / n for i in G}                   # khởi tạo
    for t in range(K):
        r_moi = mot_vong(G, r)                    # chia điểm
        delta = do_thay_doi(r, r_moi)             # đo thay đổi
        r = r_moi
        if delta <= tau:                          # dừng
            return r, t + 1
    return r, K
```

Gọi `lap_luy_thua(G, Fraction(1, 1000), 100)` trên đồ thị bốn trang trả `r` có A bằng `Fraction(683, 2048)` sau 9 vòng, như Ví dụ 03.6.

::: remark Nhận xét 03.7 (Trong thực hành)
Hàm `pagerank` của NetworkX tính điểm bằng phép lặp lũy thừa trong bộ nhớ một máy, không bảo đảm hội tụ, và báo lỗi khi vượt `max_iter` vòng, mặc định 100, thay cho trả $(r,K)$ như Thuật toán 03.6. Theo mặc định, hàm chia điểm của mỗi nút cụt đều cho mọi trang (NetworkX, `networkx.pagerank`).
:::

<!-- note-topic-id: lec-03-topic-08 -->
### 2.4 Tính đúng và hội tụ

Thuật toán 03.6 dừng khi $\Delta\le\tau$. Véc-tơ mà một vòng giữ nguyên có tên riêng.

::: definition Định nghĩa 03.8 (Điểm cố định)
Cho ánh xạ $f:\mathbb R^n\to\mathbb R^n$. Một **điểm cố định** (fixed point) của $f$ là một phân phối $r^*$ thỏa $f(r^*)=r^*$. Với ma trận $A\in\mathbb R^{n\times n}$, điểm cố định của $A$ là điểm cố định của ánh xạ $r\mapsto Ar$.
:::

Một điểm cố định của $M_0$ là một véc-tơ riêng ứng với trị riêng 1, có tổng các thành phần bằng 1. Với đồ thị bốn trang, $r^*=(1/3,2/9,2/9,2/9)$ là một điểm cố định: hàng A cho $\tfrac12\cdot\tfrac29+\tfrac29=\tfrac13$, hàng B cho $\tfrac13\cdot\tfrac13+\tfrac12\cdot\tfrac29=\tfrac29$. Véc-tơ $(1,1,1,1)$ không là điểm cố định: nó không là phân phối, và $M_0(1,1,1,1)^{\mathsf T}=(3/2,5/6,5/6,5/6)^{\mathsf T}$.

::: proposition Mệnh đề 03.9 (Tính đúng của phép lặp lũy thừa)
**Giả thiết.** Đầu vào thỏa các điều kiện của Thuật toán 03.6.

**Kết luận.**

- (a) Sau $s$ lần thực hiện bước *chia điểm*, $r=r^s=M_0^su$ và $\Delta=\Delta_{s-1}$.
- (b) Nếu $\mathcal D=\varnothing$ thì mọi $r^t$ là một phân phối; nếu thêm $\Delta_t=0$ thì $r^t$ là một điểm cố định của $M_0$.
:::

::: proof
Bất biến của vòng lặp theo cạnh trong MỘT-VÒNG: sau khi đã xét một tập cạnh $E'\subseteq E$,
$$
r'_i=\sum_{j:\,(j\to i)\in E'}\frac{r_j}{d_j}\qquad\text{với mọi }i .
$$

**Trước cạnh đầu tiên.** $E'=\varnothing$ và dòng đầu của MỘT-VÒNG đặt mọi $r'_i=0$.

**Thêm một cạnh.** Bước *chia điểm* xét thêm cạnh $j\to i$ chỉ cộng $r_j/d_j$ vào $r'_i$; các thành phần khác không đổi. MỘT-VÒNG không ghi vào $r$, nên $r_j$ vẫn là điểm cũ. Bất biến đúng với $E'\cup\{j\to i\}$.

**Hết cạnh.** Vòng lặp theo cạnh của MỘT-VÒNG duyệt mỗi trang có $d_j>0$ và mỗi đích của nó, tức mỗi cạnh của $E$ đúng một lần, vì danh sách đích không có phần tử lặp. Với $E'=E$, bất biến và Mệnh đề 03.4(a) cho $r'=M_0r$. Bước *khởi tạo* đặt $r=u=r^0$; quy nạp theo $s$, sau $s$ lần chia điểm thì $r=M_0r^{s-1}=r^s$, và bước *đo thay đổi* tính $\Delta=\lVert r^s-r^{s-1}\rVert_1=\Delta_{s-1}$ trước khi thay $r$. Đó là (a).

**Phân phối.** $r^0=u$ là phân phối; khi $\mathcal D=\varnothing$, Mệnh đề 03.4(c) cho $r^{t+1}=M_0r^t$ là phân phối nếu $r^t$ là phân phối. Nếu $\Delta_t=0$ thì $M_0r^t=r^{t+1}=r^t$. Đó là (b). $\square$
:::

Trên đồ thị bốn trang, công thức đóng của Ví dụ 03.6 cho $\lVert r^t-r^*\rVert_1=2^{-t}/6\to0$. Hai biến thể của đồ thị bốn trang và đồ thị đường ba trang cho ba cách phép lặp hỏng.

::: example Ví dụ 03.7 (Ba đồ thị làm phép lặp lũy thừa hỏng)
**Biến thể C cụt.** $r^{t+1}_{\mathrm A}=\tfrac12r^t_{\mathrm B}$, còn B, C, D như Ví dụ 03.6:

| $t$ | $r^t$ | $\sum_ir^t_i$ |
|---|---|---|
| 1 | $(1/8,5/24,5/24,5/24)$ | $3/4$ |
| 2 | $(5/48,7/48,7/48,7/48)$ | $13/24$ |
| 3 | $(7/96,31/288,31/288,31/288)$ | $19/48$ |

Mỗi vòng mất đúng phần điểm đang ở C: $1-1/4=3/4$, $3/4-5/24=13/24$, $13/24-7/48=19/48$. Dãy tiến về véc-tơ 0.

**Biến thể bẫy C.** $r^{t+1}_{\mathrm C}=\tfrac13r^t_{\mathrm A}+r^t_{\mathrm C}+\tfrac12r^t_{\mathrm D}$:

| $t$ | $r^t$ |
|---|---|
| 1 | $(1/8,5/24,11/24,5/24)$ |
| 2 | $(5/48,7/48,29/48,7/48)$ |
| 3 | $(7/96,31/288,205/288,31/288)$ |

Tổng luôn bằng 1, nhưng điểm của C tăng qua mỗi vòng và dãy tiến tới $(0,0,1,0)$.

**Đồ thị đường ba trang.** Các cạnh $\mathrm A\to\mathrm B$; $\mathrm B\to\mathrm A$, $\mathrm B\to\mathrm C$; $\mathrm C\to\mathrm B$. Đồ thị liên thông mạnh và không có nút cụt. Từ $u=(1/3,1/3,1/3)$:

| $t$ | $r^t=(r_{\mathrm A},r_{\mathrm B},r_{\mathrm C})$ | $\Delta_{t-1}$ |
|---|---|---|
| 1 | $(1/6,2/3,1/6)$ | $1/6+1/3+1/6=2/3$ |
| 2 | $(1/3,1/3,1/3)$ | $2/3$ |
| 3 | $(1/6,2/3,1/6)$ | $2/3$ |

Dãy luân phiên hai véc-tơ, $\Delta_t=2/3$ với mọi $t$, và với $\tau<2/3$ thuật toán trả $(r,K)$. Điểm cố định $(1/4,1/2,1/4)$ có tồn tại: $r_{\mathrm A}=\tfrac12r_{\mathrm B}=\tfrac14$, $r_{\mathrm B}=r_{\mathrm A}+r_{\mathrm C}=\tfrac12$; phép lặp không tới được nó.

**Chu kỳ.** Trên đồ thị đường, người lướt bắt đầu ở B thì ở B sau mọi số bước chẵn và ở A hoặc C sau mọi số bước lẻ.
:::

![Đồ thị đường ba trang A, B, C xếp hàng ngang; A trỏ tới B, B trỏ tới A và C, C trỏ tới B. Bên dưới, bốn cột ghi điểm của A, B, C ở các vòng 0 đến 3: một phần ba ba lần; một phần sáu, hai phần ba, một phần sáu; rồi lặp lại; độ thay đổi bằng 2/3 ở mọi vòng.](img/lec-03/note-duong-ba-trang.svg)

Đồ thị đường cho thấy liên thông mạnh và không có nút cụt chưa đủ để phép lặp hội tụ. Một điều kiện đủ là đồ thị liên thông mạnh, không có nút cụt, và ước chung lớn nhất của độ dài các chu trình bằng 1 (Blum, Hopcroft và Kannan, *Foundations of Data Science*, Chương 4, tr.77–78); mọi chu trình của đồ thị đường có độ dài chẵn.

::: exercise Bài tập 03.1 (Ba thành phần bằng nhau qua phép lặp; MMDS Bài 5.1.5, §5.1.7, tr.188)
Cho $M_0$ là ma trận liên kết của Ví dụ 03.5, hàng và cột theo thứ tự A, B, C, D. Chứng minh bằng quy nạp theo $t$: nếu véc-tơ $v\in\mathbb R^4$ có thành phần thứ hai, thứ ba và thứ tư bằng nhau thì $M_0^tv$ cũng có ba thành phần đó bằng nhau, với mọi $t\ge0$.
:::

::: hint
Viết $v=(v_1,x,x,x)$ và tính ba thành phần B, C, D của $M_0v$ theo hàng B, C, D của $M_0$.
:::

::: solution
**Cơ sở.** Với $t=0$, $M_0^0v=v$ có ba thành phần cuối bằng nhau theo giả thiết.

**Một phép nhân.** Cho $w=(w_1,x,x,x)$. Hàng B và hàng C của $M_0$ cùng là $(1/3,0,0,1/2)$, hàng D là $(1/3,1/2,0,0)$, nên
$$
(M_0w)_{\mathrm B}=(M_0w)_{\mathrm C}=(M_0w)_{\mathrm D}=\tfrac13w_1+\tfrac12x .
$$

**Quy nạp.** Giả sử $M_0^tv$ có ba thành phần cuối bằng nhau. Áp phép tính trên với $w=M_0^tv$ cho $M_0^{t+1}v=M_0(M_0^tv)$ có ba thành phần cuối bằng nhau. Theo nguyên lý quy nạp, kết luận đúng với mọi $t\ge0$.

**Kiểm tra lại.** Với $v=u$, ba vòng của Ví dụ 03.6 có B, C, D bằng $5/24$, $11/48$, $7/32$. Với $w$ bất kỳ, $(M_0w)_{\mathrm B}-(M_0w)_{\mathrm D}=(w_4-w_2)/2$, nên một phép nhân chỉ cần $w_2=w_4$.
:::

**Câu hỏi tự kiểm tra.**

1. Lập ma trận liên kết của biến thể bẫy C và kiểm tổng từng cột.
2. Trong chứng minh Mệnh đề 03.4(c), dấu bằng nào dùng giả thiết mọi $d_j>0$? Với biến thể C cụt và $r=u$, tổng các thành phần của $M_0r$ bằng bao nhiêu?
3. Bước nào trong chứng minh Mệnh đề 03.9 dùng việc MỘT-VÒNG không ghi vào $r$? Nếu tính điểm mới của D, C, B, A lần lượt theo hàng của $M_0$ và ghi ngay vào $r$, vòng đầu trên bốn trang cho tổng bao nhiêu?
4. Trên đồ thị đường ba trang với $\tau=0{,}5$ và $K=10$, Thuật toán 03.6 trả gì?

::: solution Lời giải câu hỏi tự kiểm tra
1. Thứ tự A, B, C, D: cột A $(0,1/3,1/3,1/3)^{\mathsf T}$; cột B $(1/2,0,0,1/2)^{\mathsf T}$; cột C $(0,0,1,0)^{\mathsf T}$; cột D $(0,1/2,1/2,0)^{\mathsf T}$. Mỗi cột có tổng 1, vì không có nút cụt.
2. Dấu bằng $\sum_jr_j\sum_i(M_0)_{ij}=\sum_jr_j$, dùng tổng mỗi cột bằng 1. Với biến thể C cụt, cột C có tổng 0, nên tổng là $\sum_{j\ne\mathrm C}r_j=3/4$.
3. Bước *thêm một cạnh*: $r_j$ vẫn là điểm cũ khi cộng $r_j/d_j$. Ghi ngay cho D $\tfrac1{12}+\tfrac18=\tfrac5{24}$, C và B mỗi trang $\tfrac1{12}+\tfrac12\cdot\tfrac5{24}=\tfrac3{16}$, A $\tfrac12\cdot\tfrac3{16}+\tfrac3{16}=\tfrac9{32}$; tổng $\tfrac{83}{96}\ne1$.
4. $\Delta=2/3>0{,}5$ ở mọi vòng, nên thuật toán trả $(r^{10},10)$ với $r^{10}=(1/3,1/3,1/3)$, vì $r^t=u$ khi $t$ chẵn.
:::

Phép lặp với $M_0$ không cho một phân phối giới hạn trên đồ thị có nút cụt, bẫy liên kết hay chu kỳ (Ví dụ 03.7).

<!-- note-topic-id: lec-03-topic-09 -->
## 3. Bù nút cụt và bước dịch chuyển

Cần một phép lặp cho một phân phối giới hạn duy nhất trên mọi đồ thị, kể cả ba đồ thị của Ví dụ 03.7, mà mỗi vòng vẫn tốn $O(n+m)$ phép toán. Hai sửa đổi của người lướt ngẫu nhiên cho phép lặp đó: ở nút cụt người lướt chọn đều một trang, và ở mọi bước người lướt có thể dịch chuyển tới một trang chọn đều.

<!-- note-topic-id: lec-03-topic-10 -->
### 3.1 Bù nút cụt

Ở một nút cụt, người lướt không có liên kết để đi theo; ta cho người đó chọn đều một trang trong $n$ trang. Điểm $\delta=\sum_{j\in\mathcal D}r_j$ đang ở các nút cụt vì vậy được chia đều, mỗi trang nhận $\delta/n$, thay cho mất đi.

::: definition Định nghĩa 03.10 (Ma trận bù nút cụt)
Cho đồ thị web $G$ với ma trận liên kết $M_0$ và tập nút cụt $\mathcal D$. Gọi $\mathbf 1_{\mathcal D}\in\mathbb R^n$ là véc-tơ có thành phần $j$ bằng 1 khi $j\in\mathcal D$ và bằng 0 khi không, và $\delta(r)=\sum_{j\in\mathcal D}r_j=\mathbf 1_{\mathcal D}^{\mathsf T}r$. **Ma trận bù nút cụt** là
$$
\bar M=M_0+u\,\mathbf 1_{\mathcal D}^{\mathsf T}.
$$
:::

Phần tử $(i,j)$ của $u\,\mathbf 1_{\mathcal D}^{\mathsf T}$ bằng $1/n$ khi $j\in\mathcal D$ và bằng 0 khi không. Cột của một nút cụt trong $\bar M$ vì vậy là $u$, các cột khác giữ nguyên như $M_0$, và theo Mệnh đề 03.4(b) mọi cột của $\bar M$ có tổng 1: $\bar M$ ngẫu nhiên theo cột. Với mọi $r$, $\bar Mr=M_0r+\delta(r)\,u$. Khi $\mathcal D=\varnothing$, $\bar M=M_0$.

Phép lặp lũy thừa với $\bar M$ giữ nguyên LẶP-LŨY-THỪA của Thuật toán 03.6 và chỉ thay hàm con MỘT-VÒNG bằng MỘT-VÒNG-BÙ:

- TỔNG-NÚT-CỤT($G$, $r$): trả $\delta=\sum_{j:\,d_j=0}r_j$.
- MỘT-VÒNG-BÙ($G$, $r$):
  1. *tổng nút cụt:* $\delta\leftarrow$ TỔNG-NÚT-CỤT($G$, $r$);
  2. *chia điểm:* $r'\leftarrow$ MỘT-VÒNG($G$, $r$);
  3. *bù:* $r'_i\leftarrow r'_i+\delta/n$ với mọi trang $i$; trả $r'$.

::: example Ví dụ 03.8 (Bù nút cụt trên biến thể C cụt)
**Dữ kiện.** Biến thể C cụt, $\mathcal D=\{\mathrm C\}$, $n=4$; $r^0=u$.

**Vòng đầu.** *Tổng nút cụt:* $\delta=r^0_{\mathrm C}=1/4$. *Chia điểm:* $M_0u=(1/8,5/24,5/24,5/24)$, như Ví dụ 03.7. *Bù:* cộng $\delta/4=1/16$ vào mỗi trang:
$$
r^1=\Big(\frac18+\frac1{16},\ \frac5{24}+\frac1{16},\ \ldots\Big)=\Big(\frac3{16},\frac{13}{48},\frac{13}{48},\frac{13}{48}\Big).
$$

**Các vòng sau.**

| $t$ | $\delta(r^{t-1})$ | $r^t$ | $\Delta_{t-1}$ |
|---|---|---|---|
| 1 | $1/4$ | $(3/16,13/48,13/48,13/48)$ | $1/8$ |
| 2 | $13/48$ | $(13/64,17/64,17/64,17/64)$ | $1/32$ |
| 3 | $17/64$ | $(51/256,205/768,205/768,205/768)$ | $1/128$ |

**Kết quả.** Tổng điểm bằng 1 ở mọi vòng, $\Delta_t$ giảm bốn lần mỗi vòng, và dãy tiến tới $(1/5,4/15,4/15,4/15)$.

**Kiểm tra lại.** Với $r=(1/5,4/15,4/15,4/15)$: $\delta=4/15$, hàng A cho $\tfrac12\cdot\tfrac4{15}+\tfrac1{15}=\tfrac15$, hàng B cho $\tfrac13\cdot\tfrac15+\tfrac12\cdot\tfrac4{15}+\tfrac1{15}=\tfrac4{15}$.
:::

Theo Mệnh đề 03.9, bước *chia điểm* cho $r'=M_0r$, nên MỘT-VÒNG-BÙ trả $M_0r+\delta u=\bar Mr$. Chứng minh Mệnh đề 03.4(c) chỉ dùng tính không âm và tổng mỗi cột bằng 1, nên áp cho $\bar M$: mỗi vòng biến một phân phối thành một phân phối. Mỗi vòng tốn $4n+m$ phép toán: $n$ cho tổng nút cụt, $n+m$ cho MỘT-VÒNG, $n$ cho bước bù và $n$ cho đo thay đổi.

Biến thể bẫy C và đồ thị đường ba trang không có nút cụt, nên trên chúng $\bar M=M_0$, MỘT-VÒNG-BÙ trùng MỘT-VÒNG, và hai hiện tượng của Ví dụ 03.7 giữ nguyên: bẫy C hút hết điểm, đồ thị đường dao động.

<!-- note-topic-id: lec-03-topic-11 -->
### 3.2 Bước dịch chuyển

Ở mỗi bước, với xác suất $\beta$ người lướt đi như ở Mục 3.1: theo một liên kết ra chọn đều, hoặc tới một trang chọn đều nếu đang ở nút cụt. Với xác suất $1-\beta$, người lướt *dịch chuyển* (teleport) tới một trang chọn đều trong $n$ trang, kể cả trang đang đứng. Số bước tới lần dịch chuyển đầu tiên có phân phối hình học với xác suất thành công $1-\beta$, nên có kỳ vọng $1/(1-\beta)$, tức 5 bước khi $\beta=4/5$: người lướt không ở mãi trong bẫy C. Sửa đổi này còn gọi là *đánh thuế* (taxation): mỗi trang nộp phần $1-\beta$ điểm của nó để chia đều cho mọi trang.

![Từ trang hiện tại có hai nhánh: nhánh xác suất β đi tới một đích liên kết, nhánh xác suất 1 − β đi tới một trang bất kỳ.](img/lec-03/model-teleport.svg)

::: definition Định nghĩa 03.11 (Ánh xạ một vòng có dịch chuyển)
Cho đồ thị web $G$ với ma trận liên kết $M_0$, tập nút cụt $\mathcal D$ và hằng số $0<\beta<1$, gọi là **hệ số đi theo liên kết** (damping factor). Với $r\in\mathbb R^n$, đặt $\delta=\delta(r)$ và **phần chung** $c=\big((1-\beta)+\beta\delta\big)/n$. **Ánh xạ một vòng có dịch chuyển** $F:\mathbb R^n\to\mathbb R^n$ là
$$
F(r)_i=\beta\sum_{j:\,j\to i}\frac{r_j}{d_j}+c,\qquad i\in V .
$$
**PageRank** của $G$ là một phân phối $r^*$ thỏa $r^*=F(r^*)$, tức một điểm cố định của $F$.
:::

Điểm mới $F(r)_i$ gồm ba phần:

- $\beta\sum_{j\to i}r_j/d_j=\beta(M_0r)_i$: nhánh đi theo liên kết;
- $\beta\delta/n$: phần bù, điểm của nút cụt trong nhánh $\beta$ được chia đều;
- $(1-\beta)/n$: phần dịch chuyển, giống nhau ở mọi trang.

Hai phần sau không phụ thuộc $i$ và gộp thành phần chung $c$.

![Điểm δ gom ở nút cụt được chia đều tới cả bốn trang A, B, C, D; mỗi trang nhận βδ/n; mũi tên nét đứt là phần chia của mô hình, không phải liên kết của đồ thị.](img/lec-03/model-dead-redistribute.svg)

::: example Ví dụ 03.9 (Một vòng có dịch chuyển trên bốn trang)
**Dữ kiện.** Đồ thị bốn trang, không có nút cụt; $\beta=4/5$, $r=u$. Theo Ví dụ 03.3, $M_0u=(3/8,5/24,5/24,5/24)$.

**Phần chung.** $\delta=0$, nên $c=(1/5)/4=1/20$.

**Từng trang.**

- A: $\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac3{10}+\tfrac1{20}=\tfrac7{20}$.
- B, C, D: $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac16+\tfrac1{20}=\tfrac{13}{60}$.

**So với Ví dụ 03.3.** Điểm của A giảm từ $3/8$ xuống $7/20$: phần dịch chuyển kéo mọi điểm về gần $1/4$.
:::

::: algorithm Thuật toán 03.12 (PageRank: PAGERANK, MỘT-VÒNG-DỊCH-CHUYỂN, TỔNG-NÚT-CỤT)
**Đầu vào.** Đồ thị $G$ như Thuật toán 03.6; hằng số $0<\beta<1$; ngưỡng $\tau>0$; số vòng tối đa $K\ge1$.

**Đầu ra.** Véc-tơ điểm $r$ và số vòng đã chạy.

**Giả thiết.** Như Thuật toán 03.6.

**Các bước.**

- PAGERANK($G$, $\beta$, $\tau$, $K$): chạy LẶP-LŨY-THỪA($G$, $\tau$, $K$) của Thuật toán 03.6, trong đó bước *chia điểm* gọi MỘT-VÒNG-DỊCH-CHUYỂN($G$, $r$, $\beta$) thay cho MỘT-VÒNG($G$, $r$).
- MỘT-VÒNG-DỊCH-CHUYỂN($G$, $r$, $\beta$):
  1. *tổng nút cụt:* $\delta\leftarrow$ TỔNG-NÚT-CỤT($G$, $r$);
  2. *chia điểm:* $z\leftarrow$ MỘT-VÒNG($G$, $r$);
  3. *phần chung:* $c\leftarrow\big((1-\beta)+\beta\delta\big)/n$;
  4. $r'_i\leftarrow\beta z_i+c$ với mọi trang $i$; trả $r'$.
- TỔNG-NÚT-CỤT($G$, $r$): trả $\sum_{j:\,d_j=0}r_j$.

**Dừng.** Như Thuật toán 03.6.

**Trường hợp biên.** Nếu mọi trang là nút cụt thì $\delta=1$, $z=0$, $c=1/n$, nên $r^1=u=r^0$ và thuật toán trả sau một vòng.

**Chi phí.** Mô hình đếm phép toán trên số thực trong một vòng:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *tổng nút cụt* | $n$ trang | một phép so–cộng | $n$ |
| *chia điểm* (MỘT-VÒNG) | $n$ trang, $m$ cạnh | một phép gán; một phép chia–cộng | $n+m$ |
| *phần chung* và phép gán $r'_i$ | $n$ trang | một phép nhân–cộng | $n$ |
| *đo thay đổi* | $n$ trang | một phép trừ–cộng | $n$ |

Mỗi vòng tốn $4n+m$ phép toán; bộ nhớ $16n$ byte cho hai véc-tơ cộng các danh sách đích.
:::

Khi gọi với $\beta=1$, MỘT-VÒNG-DỊCH-CHUYỂN có phần chung $\delta/n$ và trùng MỘT-VÒNG-BÙ của Mục 3.1. Theo Mệnh đề 03.9 và Định nghĩa 03.11, sau $s$ lần chia điểm thì $r=r^s$, với $r^0=u$ và $r^{t+1}=F(r^t)$.

::: example Ví dụ 03.10 (Chạy tay PageRank với $\beta=4/5$)
**Bốn trang, $\tau=0{,}1$.** Vòng đầu cho $r^1=(7/20,13/60,13/60,13/60)$ (Ví dụ 03.9) và $\Delta_0=\tfrac1{10}+3\cdot\tfrac1{30}=\tfrac15>\tau$. Vòng hai: *tổng nút cụt* $\delta=0$, *chia điểm* $z_{\mathrm A}=\tfrac12\cdot\tfrac{13}{60}+\tfrac{13}{60}=\tfrac{13}{40}$, $z_{\mathrm B}=\tfrac13\cdot\tfrac7{20}+\tfrac12\cdot\tfrac{13}{60}=\tfrac9{40}$, *phần chung* $c=1/20$:
$$
\begin{gathered}
r^2_{\mathrm A}=\tfrac45\cdot\tfrac{13}{40}+\tfrac1{20}=\tfrac{31}{100},\qquad r^2_{\mathrm B}=r^2_{\mathrm C}=r^2_{\mathrm D}=\tfrac45\cdot\tfrac9{40}+\tfrac1{20}=\tfrac{23}{100},\\
\Delta_1=\Big\lvert\tfrac{31}{100}-\tfrac7{20}\Big\rvert+3\Big\lvert\tfrac{23}{100}-\tfrac{13}{60}\Big\rvert=\tfrac1{25}+\tfrac1{25}=\tfrac2{25}\le\tau .
\end{gathered}
$$
*Dừng:* thuật toán trả $(r^2,2)$.

**Ba đồ thị của Ví dụ 03.7.**

| Đồ thị | $\delta$ của $u$ | $r^1$ | Điểm cố định $r^*$ |
|---|---|---|---|
| biến thể C cụt | $1/4$ | $(1/5,4/15,4/15,4/15)$ | $(5/24,19/72,19/72,19/72)$ |
| biến thể bẫy C | $0$ | $(3/20,13/60,5/12,13/60)$ | $(15,19,95,19)/148$ |
| đồ thị đường ba trang | $0$ | $(1/5,3/5,1/5)$ | $(7/27,13/27,7/27)$ |

Chẳng hạn, ở biến thể C cụt, $c=\big(\tfrac15+\tfrac45\cdot\tfrac14\big)/4=\tfrac1{10}$ và $r^1_{\mathrm A}=\tfrac45\cdot\tfrac18+\tfrac1{10}=\tfrac15$; ở biến thể bẫy C, $r^1_{\mathrm C}=\tfrac45\cdot\tfrac{11}{24}+\tfrac1{20}=\tfrac5{12}$. Ở biến thể C cụt, $r^1$ trùng giới hạn của Ví dụ 03.8, còn điểm cố định của $F$ là $(5/24,19/72,19/72,19/72)$.

**Kiểm tra lại.** Ở đồ thị đường, $\tfrac45\cdot\tfrac12\cdot\tfrac{13}{27}+\tfrac1{15}=\tfrac{26}{135}+\tfrac9{135}=\tfrac7{27}$ và $\tfrac45\cdot\tfrac{14}{27}+\tfrac1{15}=\tfrac{65}{135}=\tfrac{13}{27}$. Mọi điểm cố định có tổng 1 và mọi thành phần dương.
:::

Bẫy C vẫn giữ $95/148\approx0{,}64$ tổng điểm, nhưng A, B, D có điểm dương. Trên đồ thị đường, bản số thực của Thuật toán 03.12 với $\tau=10^{-8}$ dừng sau 81 vòng.

Gói thực hành cài Thuật toán 03.12 bằng các hàm cùng tên; `pagerank` truyền MỘT-VÒNG-DỊCH-CHUYỂN vào `lap_luy_thua` của Mục 2.3, và `mot_vong_bu` là hàm con của Mục 3.1.

```python fold
def tong_nut_cut(G, r):
    """TỔNG-NÚT-CỤT: tổng điểm trên các trang không có liên kết ra."""
    return sum(r[j] for j, dich in G.items() if not dich)


def mot_vong_bu(G, r):
    """MỘT-VÒNG-BÙ: trả M_bar r = M_0 r + delta * u."""
    n = len(G)
    delta = tong_nut_cut(G, r)                    # tổng nút cụt
    r_moi = mot_vong(G, r)                        # chia điểm
    return {i: r_moi[i] + delta * Fraction(1, n) for i in G}   # bù


def mot_vong_dich_chuyen(G, r, beta):
    """MỘT-VÒNG-DỊCH-CHUYỂN: trả F(r) = beta * M_0 r + c."""
    n = len(G)
    delta = tong_nut_cut(G, r)                    # tổng nút cụt
    z = mot_vong(G, r)                            # chia điểm
    c = ((1 - beta) + beta * delta) * Fraction(1, n)   # phần chung
    return {i: beta * z[i] + c for i in G}


def pagerank(G, beta, tau, K, mot=Fraction(1)):
    """PAGERANK: LẶP-LŨY-THỪA với hàm con MỘT-VÒNG-DỊCH-CHUYỂN."""
    def mot_vong_beta(G, r):
        return mot_vong_dich_chuyen(G, r, beta)
    return lap_luy_thua(G, tau, K, mot_vong_beta, mot)
```

<!-- note-topic-id: lec-03-topic-12 -->
### 3.3 Hội tụ và ngưỡng dừng

Trên ba đồ thị của Ví dụ 03.7, $F$ có một điểm cố định. Ta chứng minh điều đó cho mọi đồ thị, cùng tốc độ hội tụ $\beta^t$, bằng cách so hai véc-tơ theo chuẩn $\lVert x\rVert_1$, chuẩn mà $\Delta_t$ đã dùng. Trước hết, $F$ có một dạng ma trận và giữ phân phối.

::: proposition Mệnh đề 03.13 (Dạng ma trận của ánh xạ một vòng)
**Giả thiết.** $G$, $\beta$, $F$ như Định nghĩa 03.11; $\bar M$ như Định nghĩa 03.10.

**Kết luận.**

- (a) $F(r)=\beta\bar Mr+(1-\beta)u$ với mọi $r\in\mathbb R^n$.
- (b) Nếu $r$ là một phân phối thì $F(r)$ là một phân phối.
:::

::: proof
**Dạng ma trận.** Theo Định nghĩa 03.10, $\bar Mr=M_0r+\delta(r)\,u$, nên
$$
\beta\bar Mr+(1-\beta)u=\beta M_0r+\big(\beta\delta+(1-\beta)\big)u=\beta M_0r+c\,\mathbf 1=F(r).
$$

**Phân phối.** $\bar M$ không âm, ngẫu nhiên theo cột, nên theo chứng minh Mệnh đề 03.4(c), $\bar Mr$ là một phân phối. Do đó $F(r)\ge0$ và $\sum_iF(r)_i=\beta\cdot1+(1-\beta)\sum_iu_i=1$. $\square$
:::

Trên biến thể C cụt với $\beta=4/5$ và $r=u$, tổng $\sum_iF(r)_i$ chia thành ba phần: $\beta(1-\delta)=3/5$ theo liên kết, $\beta\delta=1/5$ phần bù, $1-\beta=1/5$ phần dịch chuyển. Bỏ phần bù thì tổng chỉ còn $4/5$.

::: lemma Bổ đề 03.14 (Ma trận dưới ngẫu nhiên không làm tăng chuẩn $\ell_1$)
**Giả thiết.** $A\in\mathbb R^{n\times n}$ có mọi phần tử không âm và mọi cột có tổng không quá 1.

**Kết luận.** $\lVert Av\rVert_1\le\lVert v\rVert_1$ với mọi $v\in\mathbb R^n$.
:::

::: proof
$$
\begin{aligned}
\lVert Av\rVert_1&=\sum_{i=1}^n\Big\lvert\sum_{j=1}^nA_{ij}v_j\Big\rvert\le\sum_{i=1}^n\sum_{j=1}^nA_{ij}\lvert v_j\rvert\\
&=\sum_{j=1}^n\lvert v_j\rvert\sum_{i=1}^nA_{ij}\le\lVert v\rVert_1 .
\end{aligned}
$$
Bất đẳng thức đầu dùng bất đẳng thức tam giác và $A_{ij}\ge0$; dấu bằng giữa đổi thứ tự tổng; bất đẳng thức cuối dùng tổng mỗi cột không quá 1. $\square$
:::

::: theorem Định lý 03.15 (Hội tụ của PageRank)
**Giả thiết.** $G$ là đồ thị web, $0<\beta<1$, $F$ như Định nghĩa 03.11; $r^0$ là một phân phối và $r^{t+1}=F(r^t)$ với mọi $t\ge0$.

**Kết luận.**

- (a) $\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1$ với mọi $x,y\in\mathbb R^n$: $F$ là một **ánh xạ co** (contraction mapping) hệ số $\beta$.
- (b) Có đúng một $r^*\in\mathbb R^n$ thỏa $r^*=F(r^*)$, và $r^*$ là một phân phối.
- (c) Với mọi $t\ge0$, $\lVert r^t-r^*\rVert_1\le\beta^t\lVert r^0-r^*\rVert_1\le2\beta^t$.
:::

::: proof
**Tính co.** Theo Mệnh đề 03.13(a), phần $(1-\beta)u$ triệt tiêu trong hiệu: $F(x)-F(y)=\beta\bar M(x-y)$. Bổ đề 03.14 với $A=\bar M$ cho $\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1$. Đó là (a).

**Tồn tại và duy nhất.** Phương trình $r=F(r)$ tương đương với $(\mathrm I-\beta\bar M)r=(1-\beta)u$. Nếu $(\mathrm I-\beta\bar M)v=0$ thì $v=\beta\bar Mv$, và Bổ đề 03.14 cho $\lVert v\rVert_1\le\beta\lVert v\rVert_1$; vì $\beta<1$, $v=0$. Vậy ma trận vuông $\mathrm I-\beta\bar M$ khả nghịch, và hệ có đúng một nghiệm $r^*$.

**Tổng bằng 1.** Mọi cột của $\bar M$ có tổng 1, tức $\mathbf 1^{\mathsf T}\bar M=\mathbf 1^{\mathsf T}$. Nhân hai vế của $r^*=\beta\bar Mr^*+(1-\beta)u$ với $\mathbf 1^{\mathsf T}$: $\mathbf 1^{\mathsf T}r^*=\beta\,\mathbf 1^{\mathsf T}r^*+(1-\beta)$, nên $\mathbf 1^{\mathsf T}r^*=1$.

**Tốc độ.** $r^{t+1}-r^*=F(r^t)-F(r^*)$, nên theo (a), $\lVert r^{t+1}-r^*\rVert_1\le\beta\lVert r^t-r^*\rVert_1$; quy nạp theo $t$ cho vế trái của (c).

**Không âm.** Theo Mệnh đề 03.13(b) và quy nạp, mọi $r^t$ là phân phối. Theo bước trên, $r^t\to r^*$ khi $t\to\infty$, nên mỗi $r^*_i$ là giới hạn của các số không âm $r^t_i$ và $r^*_i\ge0$. Cùng bước tổng bằng 1, $r^*$ là một phân phối. Đó là (b).

**Cận theo 2.** Với hai phân phối $x$, $y$, $\lVert x-y\rVert_1\le\lVert x\rVert_1+\lVert y\rVert_1=2$; áp cho $r^0$ và $r^*$ được vế phải của (c). $\square$
:::

![Hai hàng: phân phối x qua phép cập nhật F thành F(x), phân phối y qua cùng F thành F(y); ghi chú so khoảng cách giữa hai phân phối trước và sau cập nhật, không so từng điểm.](img/lec-03/visual-contraction.svg)

Sau mỗi vòng, khoảng cách $\ell_1$ giữa hai phân phối không quá $\beta$ lần khoảng cách trước vòng, dù từng điểm có thể tăng hay giảm. Định lý không cần điều kiện nào về cấu trúc đồ thị, chỉ cần $\beta<1$. Với $\beta=1$ trên đồ thị đường ba trang, ánh xạ $r\mapsto M_0r$ đổi $u$ thành $r^1=(1/6,2/3,1/6)$ rồi trở lại $u$, nên $\lVert M_0r^1-M_0r^0\rVert_1=\lVert r^1-r^0\rVert_1=2/3$: không có hệ số co nào nhỏ hơn 1.

Định lý 03.15(c) cần $r^*$, mà chương trình không biết $r^*$. Hệ quả sau đổi độ thay đổi $\Delta_t$, đại lượng chương trình đo được, thành cận sai số.

::: corollary Hệ quả 03.16 (Cận sai số khi dừng)
**Giả thiết.** Như Định lý 03.15; $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$.

**Kết luận.** Với mọi $t\ge0$,
$$
\lVert r^{t+1}-r^*\rVert_1\le\frac{\beta}{1-\beta}\,\Delta_t .
$$
Do đó, với $\varepsilon>0$, nếu Thuật toán 03.12 dùng ngưỡng $\tau\le(1-\beta)\varepsilon/\beta$ và dừng vì $\Delta\le\tau$ thì véc-tơ trả về cách $r^*$ không quá $\varepsilon$.
:::

::: proof
Theo Định lý 03.15(a) với $r^*=F(r^*)$, rồi bất đẳng thức tam giác,
$$
\lVert r^{t+1}-r^*\rVert_1\le\beta\lVert r^t-r^*\rVert_1\le\beta\Delta_t+\beta\lVert r^{t+1}-r^*\rVert_1 .
$$
Chuyển vế được $(1-\beta)\lVert r^{t+1}-r^*\rVert_1\le\beta\Delta_t$. Khi thuật toán dừng vì $\Delta\le\tau$ sau $t+1$ lần chia điểm, véc-tơ trả về là $r^{t+1}$ và $\Delta=\Delta_t$ (Mệnh đề 03.9(a)), nên sai số không quá $\beta\tau/(1-\beta)\le\varepsilon$. $\square$
:::

Với $\beta=4/5$, hệ số $\beta/(1-\beta)$ bằng 4, nên $\tau=\varepsilon/4$ bảo đảm sai số $\varepsilon$; với $\beta=0{,}9$, hệ số bằng 9.

::: example Ví dụ 03.11 (Nghiệm của bốn trang, sai số và số vòng)
**Dữ kiện.** Đồ thị bốn trang, $\beta=4/5$; theo Ví dụ 03.10, $r^2=(31/100,23/100,23/100,23/100)$ và $\Delta_1=2/25$.

**Giải $r=F(r)$.** Không có nút cụt, nên $r_i=\tfrac45(M_0r)_i+\tfrac1{20}$. Hàng B và hàng C của $M_0$ trùng nhau, nên $r_{\mathrm B}=r_{\mathrm C}$; hiệu hàng B và hàng D cho $r_{\mathrm B}-r_{\mathrm D}=\tfrac25(r_{\mathrm D}-r_{\mathrm B})$, nên $r_{\mathrm D}=r_{\mathrm B}$. Hàng A cho $r_{\mathrm A}=\tfrac45\cdot\tfrac32r_{\mathrm B}+\tfrac1{20}$, và $r_{\mathrm A}+3r_{\mathrm B}=1$ cho $\tfrac{21}5r_{\mathrm B}=\tfrac{19}{20}$:
$$
r^*=\Big(\frac9{28},\frac{19}{84},\frac{19}{84},\frac{19}{84}\Big).
$$

**Sai số thật và cận.** $\lvert\tfrac{31}{100}-\tfrac9{28}\rvert=\tfrac2{175}$ và $\lvert\tfrac{23}{100}-\tfrac{19}{84}\rvert=\tfrac2{525}$, nên
$$
\lVert r^2-r^*\rVert_1=\frac2{175}+3\cdot\frac2{525}=\frac4{175}\le4\Delta_1=\frac8{25}.
$$

**Số vòng theo cận.** Định lý 03.15(c) bảo đảm sai số $10^{-8}$ khi $2\beta^t\le10^{-8}$, tức
$$
t\ge\frac{\ln(2\cdot10^8)}{\ln(5/4)}\approx85{,}66,
$$
nên 86 vòng là đủ cho mọi đồ thị; với $\beta=0{,}85$, cùng phép tính cho 118 vòng.

**Số vòng đo được.** Trên đồ thị bốn trang, bản số thực của Thuật toán 03.12 dừng sau 20 vòng với $\tau=10^{-8}$ và sau 21 vòng với $\tau=\varepsilon/4=2{,}5\cdot10^{-9}$. Theo Hệ quả 03.16, véc-tơ trả về trong trường hợp sau cách $r^*$ không quá $10^{-8}$.

**Kiểm tra lại.** Hàng B: $\tfrac45\big(\tfrac13\cdot\tfrac9{28}+\tfrac12\cdot\tfrac{19}{84}\big)+\tfrac1{20}=\tfrac45\cdot\tfrac{37}{168}+\tfrac1{20}=\tfrac{19}{84}$; tổng $\tfrac{27}{84}+\tfrac{57}{84}=1$.
:::

::: remark Nhận xét 03.17 (Trong thực hành)
- Hệ số đi theo liên kết mặc định là $0{,}85$ trong NetworkX (`alpha`) và Neo4j Graph Data Science (`dampingFactor`); Spark GraphX nhận xác suất dịch chuyển `resetProb = 0.15`, tức $1-\beta$. Giá trị $\beta$ thường chọn trong khoảng $0{,}8$ đến $0{,}9$ (MMDS, §5.1.5, tr.186).
- NetworkX dừng khi độ thay đổi $\ell_1$ dưới $n\cdot$`tol`; với `tol` mặc định $10^{-6}$ và $n=10^9$, ngưỡng là $1000>2$, nên hàm dừng sau vòng đầu. Neo4j so từng điểm với `tolerance`, mặc định $10^{-7}$, và chạy tối đa `maxIterations` vòng, mặc định 20; theo Định lý 03.15(c), 20 vòng với $\beta=0{,}85$ chỉ bảo đảm sai số $2\cdot0{,}85^{20}\approx0{,}078$.
- Với phép lặp của ma trận liên kết trên web, 50 đến 75 vòng đủ để hội tụ tới sai số của số thực độ chính xác kép (MMDS, §5.1.2, tr.179).
:::

::: exercise Bài tập 03.2 (Nhóm trang liên kết đôi một và một trang đích chung; MMDS Bài 5.1.3, §5.1.7, tr.188)
Đồ thị web gồm một *nhóm trang liên kết đôi một* (clique) có $N\ge2$ trang, tức mọi cặp trang khác nhau của nhóm có cạnh theo cả hai chiều, và thêm một trang $X$ là đích của mọi trang trong nhóm; $X$ không có liên kết ra. Ở bài này $N$ là số trang của nhóm, nên đồ thị có $N+1$ trang. Xác định PageRank của từng trang theo Định nghĩa 03.11, dưới dạng hàm của $N$ và $\beta$.
:::

![Bốn trang của một nhóm liên kết đôi một, mỗi cặp nối bằng hai mũi tên ngược chiều; mỗi trang của nhóm có thêm một mũi tên tới trang X ở dưới; X không có mũi tên đi ra.](img/lec-03/note-hinh-5-8.svg)

::: hint
Theo tính đối xứng và tính duy nhất của điểm cố định, mọi trang của nhóm có cùng điểm $p$; gọi điểm của $X$ là $x$. Mỗi trang của nhóm có bậc ra $N$; $X$ là nút cụt, nên $\delta=x$. Trừ phương trình của $X$ cho phương trình của một trang trong nhóm.
:::

::: solution
**Mô hình.** Mỗi trang của nhóm trỏ tới $N-1$ trang còn lại của nhóm và tới $X$, nên có bậc ra $N$; $\mathcal D=\{X\}$. Hoán vị các trang của nhóm không đổi đồ thị, nên ảnh của $r^*$ qua hoán vị vẫn là điểm cố định của $F$; theo Định lý 03.15(b), mọi trang của nhóm có cùng điểm $p$. Gọi $x$ là điểm của $X$ và $c=\big((1-\beta)+\beta x\big)/(N+1)$.

**Hai phương trình.** Một trang của nhóm nhận $p/N$ từ mỗi trang trong $N-1$ trang khác của nhóm; $X$ nhận $p/N$ từ cả $N$ trang của nhóm:
$$
p=\beta\frac{(N-1)p}{N}+c,\qquad x=\beta p+c .
$$

**Giải.** Trừ hai phương trình: $x-p=\beta p/N$, nên $x=p(N+\beta)/N$. Điều kiện $Np+x=1$ cho $p\big(N+(N+\beta)/N\big)=1$, tức
$$
p=\frac{N}{N^2+N+\beta},\qquad x=\frac{N+\beta}{N^2+N+\beta}.
$$

**Kiểm tra lại.** Với $N=4$, $\beta=4/5$: $N^2+N+\beta=104/5$, nên $p=20/104=5/26$ và $x=3/13$; $4\cdot\tfrac5{26}+\tfrac3{13}=1$. Thế vào: $c=\big(\tfrac15+\tfrac45\cdot\tfrac3{13}\big)/5=\tfrac1{13}$, và $\tfrac45\cdot\tfrac34\cdot\tfrac5{26}+\tfrac1{13}=\tfrac5{26}=p$. Trang $X$ có điểm lớn nhất vì mọi trang của nhóm trỏ tới nó, và $x-p=\beta p/N$ giảm khi $N$ tăng. Theo công thức không bù $v'=\beta Mv+(1-\beta)e/n$ của MMDS (§5.1.5), cùng hai phương trình với phần chung $(1-\beta)/(N+1)$ cho $p=1/10$, $x=3/25$ khi $N=4$, $\beta=4/5$, tổng $13/25$; chia cho tổng được đúng $5/26$ và $3/13$.
:::

**Câu hỏi tự kiểm tra.**

1. Bước nào trong chứng minh Định lý 03.15 dùng $\beta<1$, và dùng để kết luận gì?
2. Với $\beta=0{,}9$, cần bao nhiêu vòng để Định lý 03.15(c) bảo đảm sai số $10^{-6}$, và ngưỡng $\tau$ nào bảo đảm cùng sai số theo Hệ quả 03.16?
3. Trên biến thể C cụt với $\beta=4/5$, bỏ phần bù $\beta\delta/n$ khỏi $F$. Một vòng từ $u$ cho véc-tơ nào và tổng bao nhiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước *tồn tại và duy nhất*: $\lVert v\rVert_1\le\beta\lVert v\rVert_1$ với $\beta<1$ buộc $v=0$, nên $\mathrm I-\beta\bar M$ khả nghịch và điểm cố định duy nhất. Bước *tốc độ* dùng hệ số $\beta<1$ để $\beta^t\to0$.
2. $2\cdot0{,}9^t\le10^{-6}$ khi $t\ge\ln(2\cdot10^6)/\ln(1/0{,}9)\approx137{,}7$, tức 138 vòng. $\tau=(1-\beta)\varepsilon/\beta=10^{-7}/0{,}9\approx1{,}11\cdot10^{-7}$.
3. Phần chung còn $1/20$: $r^1=\big(\tfrac45\cdot\tfrac18+\tfrac1{20},\ \tfrac45\cdot\tfrac5{24}+\tfrac1{20},\ldots\big)=(3/20,13/60,13/60,13/60)$, tổng $4/5=1-\beta\delta$.
:::

Với $n=10^9$, Thuật toán 03.12 cần hai véc-tơ $1{,}6\cdot10^{10}$ byte trong bộ nhớ một máy và duyệt $10^{10}$ cạnh mỗi vòng, trong tới 118 vòng cho sai số $10^{-8}$ khi $\beta=0{,}85$.

<!-- note-topic-id: lec-03-topic-13 -->
## 4. Tính trên đồ thị lớn: một vòng MapReduce

Một vòng của Thuật toán 03.12 có ba phần: tổng $\delta$ trên các nút cụt, tích $z=M_0r$, và phép tính $\beta z_i+c$ trên từng trang. Chỉ tích $z=M_0r$ cần duyệt các cạnh, của một ma trận không lưu được dưới dạng đặc.

<!-- note-topic-id: lec-03-topic-14 -->
### 4.1 Tính chất: ma trận thưa và danh sách liên kết ra

Theo Ví dụ 03.4, chỉ $10^{-8}$ số ô của $M_0$ khác 0. Ma trận liên kết còn có một tính chất mà ma trận thưa (sparse matrix) tổng quát không có: mọi phần tử khác 0 của cột $j$ đều bằng $1/d_j$. Biết $d_j$ và các hàng của các phần tử đó là đủ để dựng lại cột, nên không cần lưu giá trị nào.

::: definition Định nghĩa 03.18 (Danh sách liên kết ra)
**Danh sách liên kết ra** (out-link list) của đồ thị web $G$ gồm một bản ghi cho mỗi trang nguồn $j\in V$,
$$
\big(j,\ d_j,\ [i_1,\ldots,i_{d_j}]\big),
$$
trong đó $i_1,\ldots,i_{d_j}$ là các đích của $j$, mỗi đích một lần. Một nút cụt có bản ghi $(j,0,[\,])$.
:::

::: example Ví dụ 03.12 (Danh sách liên kết ra của bốn trang)
**Bốn bản ghi** (MMDS Ví dụ 5.7, Hình 5.11, tr.190):

| Nguồn | Bậc ra | Đích |
|---|---|---|
| A | 3 | B, C, D |
| B | 2 | A, D |
| C | 1 | A |
| D | 2 | B, C |

**Dựng lại cột A.** Bản ghi của A có bậc 3 và ba đích B, C, D, nên cột A của $M_0$ có $1/3$ ở hàng B, C, D và 0 ở hàng A, như Ví dụ 03.5.
:::

Nút cụt vẫn giữ bản ghi dù cột của nó toàn 0, vì phần chung $c$ cần $\delta=\sum_{j\in\mathcal D}r_j$. Ở biến thể C cụt với $\beta=4/5$, bỏ bản ghi $(\mathrm C,0,[\,])$ làm $\delta(r^0)$ thành 0 thay cho $1/4$, phần bù $\beta\delta/n$ mất, và vòng đầu cho tổng $4/5$.

::: proposition Mệnh đề 03.19 (Dung lượng của ma trận đặc và danh sách liên kết ra)
**Giả thiết.** Đồ thị web $G$ có $n$ trang và $m$ cạnh. Một số thực chiếm 8 byte; một mã trang hay một bậc ra chiếm 4 byte; mã nguồn của một bản ghi suy ra từ thứ tự bản ghi.

**Kết luận.** $S_{\text{dense}}=8n^2$ và $S_{\text{adj}}=4(n+m)$.
:::

::: proof
**Ma trận đặc.** Có $n^2$ ô, mỗi ô 8 byte.

**Danh sách liên kết ra.** Mỗi trang có một bản ghi gồm bậc ra 4 byte, kể cả nút cụt, và một mã 4 byte cho mỗi đích. Tổng số đích là $\sum_jd_j=m$, nên $S_{\text{adj}}=4n+4m$. $\square$
:::

Trên bốn trang, $S_{\text{dense}}=128$ byte và $S_{\text{adj}}=48$ byte. Với $n=10^9$ và $m=10^{10}$, $S_{\text{adj}}=4{,}4\cdot10^{10}$ byte thay cho $8\cdot10^{18}$, gấp $5{,}5$ lần một véc-tơ điểm $8\cdot10^9$ byte.

Một vòng trên danh sách liên kết ra liên hệ với Bài 02 ở hai điểm:

- $z=M_0r$ là tích của Định nghĩa 02.4 với khóa hàng là trang đích, và mỗi cạnh $j\to i$ cho một số hạng $r_j/d_j$;
- điểm mới $\beta z_i+c$ có dạng $\phi(\bigoplus L_i)$ với $\oplus=+$ và $\phi(z)=\beta z+c$, nên theo Mệnh đề 02.21, Combine cộng cục bộ không đổi kết quả.

<!-- note-topic-id: lec-03-topic-15 -->
### 4.2 Một vòng bằng một công việc MapReduce

Thuật toán sau tương tự nhân ma trận–véc-tơ của Thuật toán 02.27, nhưng khác ở ba điểm: giá trị của phần tử ma trận suy ra từ bậc ra; mỗi trang phát thêm một cặp $(i,0)$ để có mặt ở Reduce và nhận phần chung $c$, thay cho $z_i=0$ của bước *điền hàng vắng*; và $\delta$ được tính trước công việc, nên mỗi Reduce biết phần chung $c$.

::: definition Định nghĩa 03.20 (Cặp khởi tạo và hàm hoàn tất)
Trong một vòng PageRank bằng MapReduce, **cặp khởi tạo** của trang $i$ là cặp $(i,0)$. **Hàm hoàn tất** là $\phi(z)=\beta z+c$, với $c=\big((1-\beta)+\beta\delta\big)/n$ tính từ véc-tơ $r$ của vòng.
:::

::: algorithm Thuật toán 03.21 (Một vòng PageRank bằng MapReduce: MỘT-VÒNG-MAPREDUCE, MAP-LIÊN-KẾT, REDUCE-HOÀN-TẤT)
**Đầu vào.** Danh sách liên kết ra $L$ của $G$, chia theo vị trí thành $P_{\text{Map}}$ phần, mỗi phần là đầu vào của một tác vụ Map; véc-tơ $r$; hằng số $0<\beta<1$.

**Đầu ra.** $n$ cặp $(i,F(r)_i)$, một cặp cho mỗi trang.

**Giả thiết.** Mỗi tác vụ Map giữ cả $r$ trong bộ nhớ, như Thuật toán 02.27; $r$ không đổi trong vòng.

**Các bước.**

- MỘT-VÒNG-MAPREDUCE($L$, $r$, $\beta$):
  1. *tổng nút cụt:* $\delta\leftarrow$ TỔNG-NÚT-CỤT($L$, $r$), một lượt qua các bản ghi có bậc 0; $c\leftarrow\big((1-\beta)+\beta\delta\big)/n$.
  2. Chạy một công việc MapReduce có Combine (Thuật toán 02.20) trên $L$ với hàm Map MAP-LIÊN-KẾT, hàm Combine cộng các giá trị cùng khóa (*gộp*), và hàm Reduce REDUCE-HOÀN-TẤT.
- MAP-LIÊN-KẾT($j$, $d_j$, đích, $r$):
  1. *phát cặp:* phát cặp khởi tạo $(j,0)$;
  2. với mỗi đích $i$: phát $(i,r_j/d_j)$.
- REDUCE-HOÀN-TẤT($i$, $L_i$):
  1. *hoàn tất:* $z\leftarrow\sum_{x\in L_i}x$; trả $(i,\beta z+c)$.

**Dừng.** Mỗi pha xử lý hữu hạn bản ghi và cặp.

**Chi phí.** Mô hình đếm phép toán và cặp trong một vòng:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *tổng nút cụt* | $n$ bản ghi | đọc bậc; cộng khi bậc bằng 0 | $n$ |
| *phát cặp* | $n$ bản ghi, $m$ cạnh | phát một cặp; một phép chia | $n+m$ cặp |
| *gộp* | $n+m$ cặp | một phép cộng | không quá $n+m$ |
| *hoàn tất* | $n$ khóa | cộng danh sách; một phép nhân–cộng | $n$ cộng độ dài danh sách |
:::

::: example Ví dụ 03.13 (Một vòng MapReduce trên bốn trang)
**Dữ kiện.** Danh sách liên kết ra của Ví dụ 03.12; tác vụ Map 1 đọc bản ghi của A, B, tác vụ Map 2 đọc bản ghi của C, D; $r=u$, $\beta=4/5$.

**Tổng nút cụt.** $\delta=0$, $c=1/20$.

**Phát cặp và gộp.**

| Tác vụ | Cặp MAP-LIÊN-KẾT phát | Sau Combine |
|---|---|---|
| 1 | $(\mathrm A,0)$, $(\mathrm B,\tfrac1{12})$, $(\mathrm C,\tfrac1{12})$, $(\mathrm D,\tfrac1{12})$, $(\mathrm B,0)$, $(\mathrm A,\tfrac18)$, $(\mathrm D,\tfrac18)$ | $(\mathrm A,\tfrac18)$, $(\mathrm B,\tfrac1{12})$, $(\mathrm C,\tfrac1{12})$, $(\mathrm D,\tfrac5{24})$ |
| 2 | $(\mathrm C,0)$, $(\mathrm A,\tfrac14)$, $(\mathrm D,0)$, $(\mathrm B,\tfrac18)$, $(\mathrm C,\tfrac18)$ | $(\mathrm C,\tfrac18)$, $(\mathrm A,\tfrac14)$, $(\mathrm D,0)$, $(\mathrm B,\tfrac18)$ |

**Hoàn tất.**

| Khóa | $L_i$ | $z$ | $\tfrac45z+\tfrac1{20}$ |
|---|---|---|---|
| A | $[\tfrac18,\tfrac14]$ | $3/8$ | $7/20$ |
| B | $[\tfrac1{12},\tfrac18]$ | $5/24$ | $13/60$ |
| C | $[\tfrac1{12},\tfrac18]$ | $5/24$ | $13/60$ |
| D | $[\tfrac5{24},0]$ | $5/24$ | $13/60$ |

**So với Ví dụ 03.9.** Kết quả là $r^1$ của ví dụ đó. Không có Combine, hai tác vụ gửi $7+5=12$ cặp; có Combine, chúng gửi $4+4=8$ cặp.
:::

![Hai tác vụ Map ở bên trái: tác vụ 1 đọc bản ghi của A và B, tác vụ 2 đọc bản ghi của C và D; mỗi tác vụ ghi số cặp phát ra và bốn cặp còn lại sau Combine. Các mũi tên nhóm cặp theo khóa A, B, C, D vào bốn ô Reduce ở bên phải; mỗi ô ghi danh sách, tổng z và điểm mới: A 3/8 thành 7/20; B, C, D 5/24 thành 13/60.](img/lec-03/note-mapreduce-hai-tac-vu.svg)

Hàm hoàn tất chỉ được áp ở Reduce. Nếu Combine cộng rồi áp cả $\phi$, còn Reduce chỉ cộng các giá trị nhận được, thì tác vụ 1 gửi $(\mathrm A,\tfrac45\cdot\tfrac18+\tfrac1{20})=(\mathrm A,\tfrac3{20})$, tác vụ 2 gửi $(\mathrm A,\tfrac45\cdot\tfrac14+\tfrac1{20})=(\mathrm A,\tfrac14)$, và Reduce cộng được $2/5$ thay cho $7/20$: phần chung $c=1/20$ bị cộng hai lần. Combine khi đó không phát $\bigoplus L$ như Mệnh đề 02.21 đòi hỏi.

<!-- note-topic-id: lec-03-topic-16 -->
### 4.3 Cài đặt

Tệp `mot_vong_mapreduce.py` của gói thực hành mô phỏng Thuật toán 03.21 trên một máy: mỗi tác vụ Map là một danh sách trang nguồn, pha chuyển dữ liệu trung gian (shuffle) là một từ điển khóa → danh sách giá trị, và hàm trả thêm số cặp tới Reduce để đếm $H$.

```python fold
def map_lien_ket(j, d_j, dich, r):
    """MAP-LIÊN-KẾT: bản ghi (j, d_j, đích) -> cặp khởi tạo và các cặp (i, r_j / d_j)."""
    cap = [(j, 0)]                                # phát cặp khởi tạo
    for i in dich:                                # phát cặp
        cap.append((i, r[j] / d_j))
    return cap


def combine_cong(cap):
    """Combine: cộng các giá trị cùng khóa trong đầu ra của một tác vụ Map."""
    tong = {}
    for i, x in cap:                              # gộp
        tong[i] = tong.get(i, 0) + x
    return list(tong.items())


def reduce_hoan_tat(i, L, beta, c):
    """REDUCE-HOÀN-TẤT: z_i = tổng của L, trả (i, beta * z_i + c)."""
    return i, beta * sum(L) + c                   # hoàn tất


def mot_vong_mapreduce(G, r, beta, cac_tac_vu, combine=True):
    """MỘT-VÒNG-MAPREDUCE mô phỏng trên một máy.

    cac_tac_vu: danh sách các nhóm trang nguồn, mỗi nhóm là đầu vào một tác vụ Map.
    Trả (điểm mới, số cặp tới Reduce).
    """
    n = len(G)
    c = ((1 - beta) + beta * tong_nut_cut(G, r)) * Fraction(1, n)   # tổng nút cụt
    nhom, so_cap = {}, 0
    for tac_vu in cac_tac_vu:
        cap = [p for j in tac_vu for p in map_lien_ket(j, len(G[j]), G[j], r)]
        if combine:
            cap = combine_cong(cap)
        so_cap += len(cap)
        for i, x in cap:                          # nhóm theo khóa
            nhom.setdefault(i, []).append(x)
    moi = dict(reduce_hoan_tat(i, L, beta, c) for i, L in nhom.items())
    return moi, so_cap
```

Với `cac_tac_vu=[["A", "B"], ["C", "D"]]` và `beta=Fraction(4, 5)`, hàm trả điểm của Ví dụ 03.13 cùng 8 cặp; với `combine=False`, 12 cặp.

::: remark Nhận xét 03.22 (Trong thực hành)
Trên cụm máy, mỗi vòng của LẶP-LŨY-THỪA là một công việc của Thuật toán 03.21; công việc ghi véc-tơ mới ra hệ thống tệp phân tán, vòng sau đọc lại nó, và một bước tổng hợp tính $\Delta$ từ hai véc-tơ. Bản PageRank động của Spark GraphX dừng khi điểm thay đổi ít hơn dung sai `tol`, như bước *dừng* (Apache Spark, "GraphX Programming Guide", mục "PageRank").
:::

<!-- note-topic-id: lec-03-topic-17 -->
### 4.4 Tính đúng và chi phí

Thuật toán 03.21 đúng khi mỗi trang có mặt ở Reduce với đủ các phần điểm của nó và Combine không đổi tổng.

::: proposition Mệnh đề 03.23 (Tính đúng của một vòng MapReduce)
**Giả thiết.** $L$ có đúng một bản ghi cho mỗi trang, với bậc ra $d_j$ trên toàn đồ thị; $r$ không đổi trong vòng; Combine phát tổng các giá trị cùng khóa.

**Kết luận.** Thuật toán 03.21 trả đúng $n$ cặp $(i,F(r)_i)$, một cặp cho mỗi trang $i$.
:::

::: proof
**Cặp tới mỗi khóa.** Bước *phát cặp* của bản ghi $i$ phát $(i,0)$, và bản ghi của mỗi nguồn $j$ phát $(i,r_j/d_j)$ cho mỗi cạnh $j\to i$. Danh sách giá trị của khóa $i$ trước Combine vì vậy là $0$ cùng các số $r_j/d_j$ với $j\to i$, và mọi trang có ít nhất một cặp.

**Gộp.** Theo Mệnh đề 02.13, Reduce được gọi đúng một lần cho mỗi khóa với mọi giá trị của khóa. REDUCE-HOÀN-TẤT có dạng $\phi(\bigoplus L_i)$ với $\oplus=+$ kết hợp, giao hoán và $\phi(z)=\beta z+c$, còn Combine phát $(i,\bigoplus L)$, nên theo Mệnh đề 02.21, bước *gộp* không đổi kết quả.

**Hoàn tất.** Tổng các giá trị của khóa $i$ là $0+\sum_{j\to i}r_j/d_j=(M_0r)_i$ theo Mệnh đề 03.4(a). Bước *tổng nút cụt* đọc mọi bản ghi có bậc 0, nên $\delta=\delta(r)$ và $c$ đúng phần chung của Định nghĩa 03.11. Reduce trả $\beta(M_0r)_i+c=F(r)_i$. $\square$
:::

::: proposition Mệnh đề 03.24 (Chi phí của một vòng MapReduce)
**Giả thiết.** Mô hình byte của Mệnh đề 03.19; một cặp trung gian $(i,x)$ gồm khóa 4 byte và giá trị 8 byte, tức 12 byte. Có $P_{\text{Map}}$ tác vụ Map, mỗi tác vụ đọc phần của $L$ và cả $r$, và đọc $L$ qua một bộ đệm $B_{\text{buf}}$ byte. Combine giữ các tổng trong một mảng đánh số theo trang và gọi một lần cho mỗi khóa trên toàn bộ đầu ra của mỗi tác vụ; $q$ là tổng, trên các tác vụ, của số khóa phân biệt mà tác vụ phát.

**Kết luận.**

- (a) Bộ nhớ một tác vụ Map là $B_{\text{task}}=8n+B_{\text{buf}}$ khi không có Combine và $16n+B_{\text{buf}}$ khi có Combine.
- (b) $I=S_{\text{adj}}+8nP_{\text{Map}}$.
- (c) $H=12(n+m)$ khi không có Combine; $H=12q$ khi có Combine, với $n\le q\le n+m$.
:::

::: proof
**Bộ nhớ.** Tác vụ giữ $r$, $8n$ byte, để tra $r_j$. Mảng tổng của Combine có $n$ phần tử, thêm $8n$ byte.

**Đầu vào Map.** Mỗi bản ghi của $L$ là đầu vào của đúng một tác vụ, tổng $S_{\text{adj}}$ byte; mỗi tác vụ đọc thêm $r$, $8n$ byte.

**Đầu vào Reduce.** Không có Combine, bước *phát cặp* phát $n$ cặp khởi tạo và một cặp cho mỗi cạnh, $n+m$ cặp 12 byte. Có Combine, mỗi tác vụ gửi một cặp cho mỗi khóa phân biệt nó phát, tổng $q$ cặp. Mỗi khóa xuất hiện ở ít nhất một tác vụ nhờ cặp khởi tạo, nên $q\ge n$; Combine không tăng số cặp, nên $q\le n+m$. $\square$
:::

::: example Ví dụ 03.14 (Byte của một vòng trên bốn trang)
**Dữ kiện.** Hai tác vụ Map của Ví dụ 03.13; $n=4$, $m=8$, $S_{\text{adj}}=48$ byte.

**Bộ nhớ.** $8\cdot4=32$ byte cộng $B_{\text{buf}}$ không có Combine; $64$ byte cộng $B_{\text{buf}}$ có Combine.

**Đầu vào Map.** $I=48+8\cdot4\cdot2=112$ byte.

**Đầu vào Reduce.** Không có Combine, $H=12\cdot(4+8)=144$ byte; có Combine, $q=4+4=8$ và $H=96$ byte.
:::

Với $n=10^9$, $m=10^{10}$ và không có Combine, $H=12(n+m)=1{,}32\cdot10^{11}$ byte mỗi vòng.

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 03.23, bước nào dùng cặp khởi tạo? Bỏ cặp khởi tạo thì một trang không có liên kết vào nhận gì?
2. Chia danh sách liên kết ra của bốn trang thành bốn tác vụ, mỗi tác vụ một bản ghi. Tính $I$ và $H$ có Combine.
3. Combine cộng rồi áp cả hàm hoàn tất, còn Reduce chỉ cộng. Điểm của B trong Ví dụ 03.13 thành bao nhiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước *cặp tới mỗi khóa*: nhờ $(i,0)$ mọi trang có ít nhất một cặp, nên có mặt ở Reduce. Bỏ nó, Reduce không được gọi cho trang không có liên kết vào, và trang đó nhận 0 thay cho $c$.
2. $I=48+8\cdot4\cdot4=176$ byte. Mỗi tác vụ phát khóa của nguồn và các đích: A phát A, B, C, D (4 khóa); B phát B, A, D (3); C phát C, A (2); D phát D, B, C (3). $q=12$, $H=144$ byte: Combine không gộp được gì vì mỗi tác vụ không có hai cặp cùng khóa.
3. Tác vụ 1 gửi $\tfrac45\cdot\tfrac1{12}+\tfrac1{20}=\tfrac7{60}$, tác vụ 2 gửi $\tfrac45\cdot\tfrac18+\tfrac1{20}=\tfrac3{20}$; Reduce cộng được $\tfrac{16}{60}=\tfrac4{15}$ thay cho $\tfrac{13}{60}$.
:::

Giả sử mỗi tác vụ được cấp $B_{\max}=4\cdot10^9$ byte. Với $n=10^9$, một tác vụ của Thuật toán 03.21 cần $8\cdot10^9$ byte chỉ để giữ $r$ và $1{,}6\cdot10^{10}$ byte khi có Combine; cả hai vượt $B_{\max}$.

Chia dải dọc như Thuật toán 02.31 làm mỗi tác vụ chỉ đọc một đoạn của $r$, nhưng các cạnh của một dải cột vẫn tới đích ở mọi trang, nên các tổng của Combine vẫn trải trên cả $n$ trang. Khi bộ nhớ chỉ giữ được một phần các tổng, mỗi cặp tới một đích ngoài phần đó buộc đưa phần chứa tổng của đích từ đĩa vào; hiện tượng này gọi là *đọc ghi lặp* (thrashing) và làm chậm đi nhiều bậc độ lớn (MMDS, §5.2.3, tr.191–192).

<!-- note-topic-id: lec-03-topic-18 -->
## 5. Chia khối và gộp theo hàng khối

Một tác vụ của Thuật toán 03.21 giữ toàn bộ $r$ vì các nguồn của nó trải trên mọi trang, và giữ tổng cho mọi trang vì các đích của nó cũng vậy. Cần chia việc sao cho mỗi tác vụ chỉ giữ một phần của $r$ và một phần các tổng, vừa $B_{\max}$.

<!-- note-topic-id: lec-03-topic-19 -->
### 5.1 Chia ma trận thành $k^2$ khối

Ta chia cả hai chiều của ma trận. Nếu một tác vụ chỉ xử lý các cạnh có nguồn trong một đoạn trang và đích trong một đoạn trang, nó chỉ đọc phần $r$ của đoạn nguồn và chỉ giữ tổng cho đoạn đích; với $k$ đoạn, hai phần này chiếm $2\cdot8n/k$ byte.

::: definition Định nghĩa 03.25 (Khối của ma trận liên kết)
Cho đồ thị web $G$ và số nguyên $k\ge1$. Chia $V$ thành $k$ **đoạn** rời nhau $V_1,\ldots,V_k$ có hợp bằng $V$; $r_b$ là phần của $r$ trên $V_b$.

- **Khối** (block) $M_{ab}$, $1\le a,b\le k$, là phần của $M_0$ có hàng trong $V_a$ và cột trong $V_b$: nó chứa các cạnh $j\to i$ với $j\in V_b$, $i\in V_a$. Các khối $M_{a1},\ldots,M_{ak}$ tạo thành **hàng khối** (row of blocks) $a$.
- **Biểu diễn** của $M_{ab}$ gồm một bản ghi $(j,d_j,[\text{các đích của }j\text{ trong }V_a])$ cho mỗi nguồn $j\in V_b$ có ít nhất một đích trong $V_a$, trong đó $d_j$ là bậc ra của $j$ trên toàn đồ thị.
:::

Mỗi cạnh $j\to i$ nằm trong đúng một khối, khối có $b$ là đoạn của $j$ và $a$ là đoạn của $i$. Theo Mệnh đề 03.4(a), phần của $z=M_0r$ trên $V_a$ là $z_a=\sum_{b=1}^kM_{ab}r_b$. Một nguồn có đích trong nhiều đoạn có bản ghi ở nhiều khối của cùng một cột khối, và bậc ra của nó được ghi lại ở mỗi bản ghi.

![Ma trận chia bốn khối. Đoạn r₁ gồm A, B cấp cho cột khối chứa M₁₁ và M₂₁; đoạn r₂ gồm C, D cấp cho cột khối chứa M₁₂ và M₂₂. M₁₁ và M₁₂ cùng đóng góp vào phần z₁ của đích A, B; M₂₁ và M₂₂ đóng góp vào z₂ của đích C, D. Hàng là đích, cột là nguồn.](img/lec-03/rlarge-blocks-grid.svg)

::: algorithm Thuật toán 03.26 (Một vòng theo khối: MỘT-VÒNG-THEO-KHỐI, MAP-KHỐI)
**Đầu vào.** Biểu diễn của $k^2$ khối $M_{ab}$; các đoạn $r_1,\ldots,r_k$ của $r$; danh sách liên kết ra $L$, dùng cho tổng nút cụt; hằng số $0<\beta<1$.

**Đầu ra.** $n$ cặp $(i,F(r)_i)$.

**Giả thiết.** Tác vụ của khối $M_{ab}$ giữ $r_b$ và các tổng của Combine trên $V_a$ trong bộ nhớ; $r$ không đổi trong vòng.

**Các bước.**

- MỘT-VÒNG-THEO-KHỐI(các khối, $r$, $\beta$): như MỘT-VÒNG-MAPREDUCE của Thuật toán 03.21, với $k^2$ tác vụ Map, tác vụ $(a,b)$ nhận $M_{ab}$ và $r_b$ và chạy MAP-KHỐI; *tổng nút cụt*, Combine cộng và REDUCE-HOÀN-TẤT giữ nguyên.
- MAP-KHỐI($a$, $b$, $M_{ab}$, $r_b$):
  1. *phát cặp:* nếu $a=b$, phát cặp khởi tạo $(i,0)$ cho mỗi trang $i\in V_a$;
  2. với mỗi bản ghi $(j,d_j,\text{đích})$ của $M_{ab}$ và mỗi đích $i$: phát $(i,r_j/d_j)$.

**Dừng.** Mỗi tác vụ xử lý hữu hạn bản ghi.

**Chi phí.** Như bảng chi phí của Thuật toán 03.21: $n+m$ cặp phát ra và $O(n+m)$ phép toán mỗi vòng.
:::

::: example Ví dụ 03.15 (Bốn khối của bốn trang)
**Dữ kiện.** Đồ thị bốn trang; $k=2$, $V_1=\{\mathrm A,\mathrm B\}$, $V_2=\{\mathrm C,\mathrm D\}$; $r=u$, $\beta=4/5$, $c=1/20$.

**Bốn khối** (MMDS Ví dụ 5.8, Hình 5.13–5.14, tr.193–194):

| Khối | Cạnh | Bản ghi | MAP-KHỐI và Combine gửi |
|---|---|---|---|
| $M_{11}$ | $\mathrm A\to\mathrm B$, $\mathrm B\to\mathrm A$ | $(\mathrm A,3,[\mathrm B])$, $(\mathrm B,2,[\mathrm A])$ | $(\mathrm A,0+\tfrac18)$, $(\mathrm B,0+\tfrac1{12})$ |
| $M_{12}$ | $\mathrm C\to\mathrm A$, $\mathrm D\to\mathrm B$ | $(\mathrm C,1,[\mathrm A])$, $(\mathrm D,2,[\mathrm B])$ | $(\mathrm A,\tfrac14)$, $(\mathrm B,\tfrac18)$ |
| $M_{21}$ | $\mathrm A\to\mathrm C$, $\mathrm A\to\mathrm D$, $\mathrm B\to\mathrm D$ | $(\mathrm A,3,[\mathrm C,\mathrm D])$, $(\mathrm B,2,[\mathrm D])$ | $(\mathrm C,\tfrac1{12})$, $(\mathrm D,\tfrac1{12}+\tfrac18)$ |
| $M_{22}$ | $\mathrm D\to\mathrm C$ | $(\mathrm D,2,[\mathrm C])$ | $(\mathrm C,0+\tfrac18)$, $(\mathrm D,0)$ |

**Hoàn tất.** Khóa B nhận $[\tfrac1{12},\tfrac18]$ từ $M_{11}$ và $M_{12}$: $z_{\mathrm B}=\tfrac5{24}$ và điểm mới $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$; tương tự A nhận $\tfrac18+\tfrac14=\tfrac38$ và có $\tfrac7{20}$.

**Byte.** $R=7$ bản ghi, $S_{\text{blocks}}=8\cdot7+4\cdot8=88$ byte; bốn tác vụ đọc bốn đoạn 16 byte, nên $I=88+64=152$ byte; $q=8$ cặp, $H=96$ byte.

**Bậc toàn cục.** Bậc của A là 3 ở cả $M_{11}$ lẫn $M_{21}$; nếu bản ghi của A trong $M_{11}$ ghi bậc 1, số đích trong khối, thì cặp gửi B thành $(\mathrm B,1/4)$ thay cho $(\mathrm B,1/12)$, và B nhận $\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac7{20}$ thay cho $\tfrac{13}{60}$.
:::

::: proposition Mệnh đề 03.27 (Tính đúng và chi phí của một vòng theo khối)
**Giả thiết.** Mô hình byte của Mệnh đề 03.24; $k$ chia hết $n$ và mỗi đoạn có $n/k$ trang; tác vụ của $M_{ab}$ giữ $r_b$ và các tổng trên $V_a$, đọc khối qua bộ đệm $B_{\text{buf}}$. Pha Map tốn $c_e$ giây cho mỗi cạnh, bỏ qua đọc ghi; khối $M_{ab}$ có $m_{ab}$ cạnh; các tác vụ được giao nguyên vẹn cho $P$ máy.

**Kết luận.**

- (a) Thuật toán 03.26 trả $n$ cặp $(i,F(r)_i)$.
- (b) Dung lượng và byte:
  - $S_{\text{blocks}}=8R+4m$, với $R\le\min(kn,m)$ là số bản ghi khối;
  - $B_{\text{task}}=16n/k+B_{\text{buf}}$;
  - $I=S_{\text{blocks}}+8kn$;
  - $H=12q$, với $q\le\min(kn,n+m)$.
- (c) $T_{\text{map}}\ge\max(W/P,\,w_{\max})$, với $W=mc_e$ và $w_{\max}=c_e\max_{a,b}m_{ab}$.
:::

::: proof
**Mỗi cạnh một khối.** Các đoạn rời nhau, nên cạnh $j\to i$ thuộc đúng một khối. Bản ghi ghi bậc toàn cục $d_j$, nên cạnh đó cho cùng cặp $(i,r_j/d_j)$ như Thuật toán 03.21; cặp khởi tạo của mỗi trang được phát đúng một lần, ở khối chéo của đoạn chứa nó. Danh sách giá trị của mỗi khóa như trong Mệnh đề 03.23, nên (a) đúng theo chứng minh mệnh đề đó.

**Dung lượng.** Mỗi bản ghi khối ghi mã nguồn và bậc, 8 byte, cộng 4 byte cho mỗi đích; tổng số đích là $m$. Một nguồn có không quá $\min(k,d_j)$ bản ghi, nên $R\le\min(kn,m)$. Vì $R\le m$, $S_{\text{blocks}}\le12m$, chưa tới ba lần $S_{\text{adj}}=4(n+m)$.

**Bộ nhớ và đầu vào Map.** $r_b$ và các tổng trên $V_a$ chiếm $2\cdot8n/k$ byte. Mỗi khối là đầu vào của đúng một tác vụ; mỗi đoạn $r_b$, $8n/k$ byte, được đọc bởi $k$ tác vụ $M_{1b},\ldots,M_{kb}$, tổng $k\cdot k\cdot8n/k=8kn$ byte.

**Đầu vào Reduce.** Tác vụ của $M_{ab}$ gửi không quá một cặp cho mỗi trang của $V_a$, tức $n/k$ cặp; $k^2$ tác vụ gửi không quá $kn$ cặp; Combine không tăng số $n+m$ cặp đã phát.

**Thời gian.** Theo Định nghĩa 02.16, $T_{\text{map}}$ là thời gian của máy xong muộn nhất. Tổng thời gian các máy là $\sum_{a,b}m_{ab}c_e=mc_e=W$, vì mỗi cạnh thuộc một khối; giá trị lớn nhất của $P$ số không nhỏ hơn trung bình $W/P$. Máy nhận khối nhiều cạnh nhất chạy ít nhất $w_{\max}$. $\square$
:::

Trên bốn trang, các khối có $m_{11}=2$, $m_{12}=2$, $m_{21}=3$, $m_{22}=1$ cạnh. Một máy cần $W=8c_e$; bốn máy, mỗi máy một khối, cần $T_{\text{map}}=3c_e$, đúng cận $\max(2c_e,3c_e)$, và mức tăng tốc là $8/3$, nhỏ hơn 4 vì khối $M_{21}$ nặng nhất.

Với $n=10^9$, $m=10^{10}$, giả sử $B_{\max}=4\cdot10^9$ và $B_{\text{buf}}=10^8$ byte. Điều kiện $16n/k+B_{\text{buf}}\le B_{\max}$ cho $k\ge1{,}6\cdot10^{10}/(3{,}9\cdot10^9)\approx4{,}10$, nên $k=5$:

- $25$ tác vụ Map, mỗi tác vụ $B_{\text{task}}=3{,}2\cdot10^9+10^8=3{,}3\cdot10^9$ byte;
- $S_{\text{blocks}}\le8\cdot5\cdot10^9+4\cdot10^{10}=8\cdot10^{10}$ byte và $I\le8\cdot10^{10}+8\cdot5\cdot10^9=1{,}2\cdot10^{11}$ byte;
- $H\le12kn=6\cdot10^{10}$ byte.

Mỗi trang đích nhận tới $k$ tổng bộ phận, một từ mỗi khối của hàng khối của nó, và các tổng này chỉ gặp nhau ở Reduce: $H$ có thể tới $12kn$, gấp $k$ lần $12n$.

<!-- note-topic-id: lec-03-topic-20 -->
### 5.2 Một tác vụ cho mỗi hàng khối

Thuật toán sau tương tự Thuật toán 03.26, nhưng khác ở chỗ $k$ khối của một hàng khối thuộc cùng một tác vụ Map. Tác vụ đó giữ các tổng $z_a$ của đoạn đích, $8n/k$ byte, đọc lần lượt các đoạn $r_1,\ldots,r_k$, mỗi lúc một đoạn $8n/k$ byte, và cộng xong mọi phần điểm tới $V_a$ ngay trong tác vụ.

::: algorithm Thuật toán 03.28 (Một vòng theo hàng khối, MỘT-VÒNG-THEO-HÀNG-KHỐI)
**Đầu vào.** Như Thuật toán 03.26.

**Đầu ra.** $n$ cặp $(i,F(r)_i)$.

**Giả thiết.** Tác vụ của hàng khối $a$ giữ $z_a$ và một đoạn $r_b$ trong bộ nhớ; $r$ không đổi trong vòng.

**Các bước.** MỘT-VÒNG-THEO-HÀNG-KHỐI(các khối, $r$, $\beta$):

1. *tổng nút cụt:* $\delta\leftarrow$ TỔNG-NÚT-CỤT($L$, $r$); $c\leftarrow\big((1-\beta)+\beta\delta\big)/n$.
2. Với mỗi hàng khối $a$, một tác vụ Map:
   - $z_i\leftarrow0$ với mọi $i\in V_a$;
   - *gộp:* với $b=1,\ldots,k$: đọc $r_b$; với mỗi bản ghi $(j,d_j,\text{đích})$ của $M_{ab}$ và mỗi đích $i$: $z_i\leftarrow z_i+r_j/d_j$;
   - *hoàn tất:* phát $(i,\beta z_i+c)$ với mọi $i\in V_a$.
3. Reduce ghép các cặp thành véc-tơ mới.

**Dừng.** Mỗi tác vụ đọc $k$ khối hữu hạn.

**Chi phí.** Mô hình đếm phép toán trên số thực trong một vòng:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *tổng nút cụt* | $n$ trang | một phép so–cộng | $n$ |
| $z_i\leftarrow0$ và *gộp* | $n$ trang, $m$ cạnh | một phép gán; một phép chia–cộng | $n+m$ |
| *hoàn tất* | $n$ trang | một phép nhân–cộng | $n$ |

Mỗi vòng tốn $3n+m$ phép toán.
:::

::: example Ví dụ 03.16 (Hàng khối trên bốn trang)
**Dữ kiện.** Bốn khối của Ví dụ 03.15; hai tác vụ, một cho mỗi hàng khối.

**Tác vụ hàng khối 1** (đích A, B):

| Đọc | Bản ghi | $z_{\mathrm A}$ | $z_{\mathrm B}$ |
|---|---|---|---|
| $r_1$, $M_{11}$ | $(\mathrm A,3,[\mathrm B])$, $(\mathrm B,2,[\mathrm A])$ | $1/8$ | $1/12$ |
| $r_2$, $M_{12}$ | $(\mathrm C,1,[\mathrm A])$, $(\mathrm D,2,[\mathrm B])$ | $1/8+1/4=3/8$ | $1/12+1/8=5/24$ |

*Hoàn tất:* phát $(\mathrm A,7/20)$ và $(\mathrm B,13/60)$.

**Byte và thời gian.** $I=88+2\cdot32=152$ byte; mỗi tác vụ phát 2 cặp, $H=4\cdot12=48$ byte. Mỗi hàng khối có 4 cạnh, nên trên hai máy $T_{\text{map}}=4c_e$.

**So với Ví dụ 03.13.** Điểm của A, B trùng; $H$ giảm từ 96 xuống 48 byte, còn $T_{\text{map}}$ tăng từ $3c_e$ trên bốn máy lên $4c_e$ trên hai máy.
:::

**Câu hỏi.** Lập bảng của tác vụ hàng khối 2 (đích C, D) theo cách của Ví dụ 03.16 và tính hai cặp nó phát.

::: solution Lời giải: tác vụ hàng khối 2
| Đọc | Bản ghi | $z_{\mathrm C}$ | $z_{\mathrm D}$ |
|---|---|---|---|
| $r_1$, $M_{21}$ | $(\mathrm A,3,[\mathrm C,\mathrm D])$, $(\mathrm B,2,[\mathrm D])$ | $1/12$ | $1/12+1/8=5/24$ |
| $r_2$, $M_{22}$ | $(\mathrm D,2,[\mathrm C])$ | $1/12+1/8=5/24$ | $5/24$ |

*Hoàn tất:* $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$, nên tác vụ phát $(\mathrm C,13/60)$ và $(\mathrm D,13/60)$, trùng Ví dụ 03.13.
:::

::: proposition Mệnh đề 03.29 (Tính đúng và chi phí của một vòng theo hàng khối)
**Giả thiết.** Như Mệnh đề 03.27, với tác vụ của hàng khối $a$ giữ $z_a$ và một đoạn $r_b$.

**Kết luận.**

- (a) Thuật toán 03.28 trả $n$ cặp $(i,F(r)_i)$.
- (b) $B_{\text{task}}=16n/k+B_{\text{buf}}$ và $I=S_{\text{blocks}}+8kn$.
- (c) Có $k$ tác vụ Map và $H=12n$.
- (d) $T_{\text{map}}\ge\max\big(W/P,\ c_e\max_a\sum_bm_{ab}\big)$.
:::

::: proof
**Tính đúng.** Mỗi cạnh tới một trang của $V_a$ thuộc đúng một khối của hàng khối $a$ (chứng minh Mệnh đề 03.27), nên khi bước *gộp* kết thúc, $z_i=\sum_{j\to i}r_j/d_j=(M_0r)_i$ với mọi $i\in V_a$, và bước *hoàn tất* phát $F(r)_i$.

**Byte.** Tác vụ giữ $z_a$ và một đoạn $r_b$: $16n/k$ byte cộng bộ đệm. Có $k$ tác vụ, mỗi tác vụ đọc $k$ đoạn $8n/k$ byte, tổng $8kn$, cộng mọi khối một lần. Mỗi trang có đúng một cặp tới Reduce.

**Thời gian.** Như Mệnh đề 03.27, với việc của tác vụ hàng khối $a$ là $c_e\sum_bm_{ab}$. $\square$
:::

Với $n=10^9$ và $k=5$, $H=12n=1{,}2\cdot10^{10}$ byte thay cho tới $6\cdot10^{10}$ byte, và có 5 tác vụ Map thay cho 25; $B_{\text{task}}$ và $I$ không đổi. Đổi lại, ít tác vụ hơn thì ít song song hơn, và tác vụ nặng nhất nặng hơn, như $4c_e$ so với $3c_e$ trên bốn trang.

::: remark Nhận xét 03.30 (Một máy có đĩa)
Cùng cách chia dùng được trên một máy mà bộ nhớ chỉ giữ được $1/k$ của mỗi véc-tơ: với mỗi hàng khối, máy giữ $z_a$, đọc các khối của hàng và các đoạn $r_b$ từ đĩa. Mỗi vòng đọc ma trận một lần và véc-tơ $r$ $k$ lần.
:::

::: exercise Bài tập 03.3 (Biểu diễn khối của biến thể C cụt; MMDS Bài 5.2.3, §5.2.6, tr.195)
Đồ thị là biến thể C cụt: các cạnh $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm D\to\mathrm B,\mathrm C$; C không có liên kết ra. Dùng Định nghĩa 03.25 với $k=2$, $V_1=\{\mathrm A,\mathrm B\}$, $V_2=\{\mathrm C,\mathrm D\}$, lập biểu diễn của bốn khối $M_{11},M_{12},M_{21},M_{22}$.
:::

::: hint
Với mỗi khối, liệt kê các cạnh có nguồn trong đoạn cột và đích trong đoạn hàng, rồi gom theo nguồn; bậc ghi trong bản ghi là bậc trên cả đồ thị.
:::

::: solution
**Bậc ra.** $d_{\mathrm A}=3$, $d_{\mathrm B}=2$, $d_{\mathrm C}=0$, $d_{\mathrm D}=2$.

**Bốn khối.**

| Khối | Cạnh | Bản ghi |
|---|---|---|
| $M_{11}$ | $\mathrm A\to\mathrm B$, $\mathrm B\to\mathrm A$ | $(\mathrm A,3,[\mathrm B])$, $(\mathrm B,2,[\mathrm A])$ |
| $M_{12}$ | $\mathrm D\to\mathrm B$ | $(\mathrm D,2,[\mathrm B])$ |
| $M_{21}$ | $\mathrm A\to\mathrm C$, $\mathrm A\to\mathrm D$, $\mathrm B\to\mathrm D$ | $(\mathrm A,3,[\mathrm C,\mathrm D])$, $(\mathrm B,2,[\mathrm D])$ |
| $M_{22}$ | $\mathrm D\to\mathrm C$ | $(\mathrm D,2,[\mathrm C])$ |

**Nút cụt C.** C không có đích nên không có bản ghi trong khối nào; điểm của C vẫn cần cho bước *tổng nút cụt*, nên C giữ bản ghi $(\mathrm C,0,[\,])$ trong danh sách liên kết ra $L$.

**Kiểm tra lại.** Có 6 bản ghi khối và $1+1+1+2+1+1=7$ đích, bằng số cạnh của biến thể C cụt. So với Ví dụ 03.15, chỉ $M_{12}$ đổi: mất bản ghi $(\mathrm C,1,[\mathrm A])$ của cạnh đã xóa.
:::

::: exercise Bài tập 03.4 (Biểu diễn khối của một chuỗi; MMDS Bài 5.2.4, §5.2.6, tr.195)
Đồ thị web là một chuỗi $n\ge2$ trang: trang 1 có cạnh $1\to1$ và cạnh $1\to2$; với $2\le i\le n-1$, trang $i$ có đúng một cạnh $i\to i+1$; trang $n$ không có liên kết ra. Giả sử $k$ chia hết $n$ và đoạn $b$ gồm các trang $(b-1)n/k+1,\ldots,bn/k$. Mô tả biểu diễn khối của Định nghĩa 03.25 theo $k$: khối nào khác rỗng và mỗi khối chứa bản ghi nào.
:::

![Chuỗi trang 1, 2, 3, …, n từ trái sang phải; trang 1 có khuyên về chính nó; mỗi trang i trỏ tới trang i + 1; trang n ở cuối không có mũi tên đi ra.](img/lec-03/note-hinh-5-9.svg)

::: hint
Cạnh $i\to i+1$ nằm trong khối chéo $M_{bb}$ khi $i$ và $i+1$ cùng đoạn $b$, và nằm trong $M_{b+1,b}$ khi $i$ là trang cuối của đoạn $b$.
:::

::: solution
**Bậc ra.** $d_1=2$; $d_i=1$ với $2\le i\le n-1$; $d_n=0$; $m=n$.

**Khối khác rỗng.** Cạnh $1\to1$ thuộc $M_{11}$. Cạnh $i\to i+1$ thuộc khối chéo $M_{bb}$ khi $i$ không phải trang cuối của đoạn $b$ chứa nó, và thuộc $M_{b+1,b}$ khi $i=bn/k$ với $1\le b\le k-1$. Chỉ $2k-1$ khối có thể khác rỗng: $k$ khối chéo và $k-1$ khối ngay dưới đường chéo. Trang $n$ là nút cụt, không có bản ghi khối nào.

**Bản ghi khi $n/k\ge2$.** $M_{11}$ có $(1,2,[1,2])$ và $(i,1,[i+1])$ cho các trang khác của đoạn 1 trừ trang cuối; mỗi $M_{bb}$ với $b\ge2$ có $n/k-1$ bản ghi $(i,1,[i+1])$; mỗi $M_{b+1,b}$ có một bản ghi $(bn/k,1,[bn/k+1])$. Mỗi trang không cụt có đúng một bản ghi, nên $R=n-1$ và $S_{\text{blocks}}=8(n-1)+4n=12n-8$.

**Bản ghi khi $k=n$.** Mỗi đoạn một trang: $M_{11}$ có $(1,2,[1])$, $M_{21}$ có $(1,2,[2])$, mỗi $M_{b+1,b}$ với $b\ge2$ có $(b,1,[b+1])$, các khối chéo $M_{bb}$ với $b\ge2$ rỗng. Trang 1 có hai bản ghi, nên $R=n$ và $S_{\text{blocks}}=12n$.

**Kiểm tra lại.** Với $n=4$, $k=2$: $M_{11}$ có $(1,2,[1,2])$, $M_{21}$ có $(2,1,[3])$, $M_{22}$ có $(3,1,[4])$, $M_{12}$ rỗng; $R=3$, tổng số đích $4=m$, $S_{\text{blocks}}=24+16=40=12\cdot4-8$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 03.27, bước nào dùng việc các đoạn rời nhau? Nếu $V_1=\{\mathrm A,\mathrm B,\mathrm C\}$ và $V_2=\{\mathrm C,\mathrm D\}$ trên bốn trang, cạnh $\mathrm A\to\mathrm C$ nằm ở khối nào?
2. Với $n=10^9$ và $k=10$, tính $B_{\text{task}}$ (bỏ qua bộ đệm), phần véc-tơ của $I$ và cận của $H$ cho cách chia $k^2$ khối và cách theo hàng khối.
3. Trên bốn trang, giao bốn khối của Ví dụ 03.15 cho hai máy sao cho $T_{\text{map}}$ nhỏ nhất. Khi đó $T_{\text{map}}$ bằng bao nhiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước *mỗi cạnh một khối*. Cạnh $\mathrm A\to\mathrm C$ nằm ở cả $M_{11}$ lẫn $M_{21}$, nên phần $r_{\mathrm A}/3$ gửi C bị cộng hai lần.
2. $B_{\text{task}}=1{,}6\cdot10^9$ byte cho cả hai cách. Phần véc-tơ của $I$ là $8kn=8\cdot10^{10}$ byte cho cả hai cách. $H\le12kn=1{,}2\cdot10^{11}$ byte với $k^2$ khối; $H=12n=1{,}2\cdot10^{10}$ byte với hàng khối.
3. $W=8c_e$ nên $T_{\text{map}}\ge4c_e$; giao $M_{21}$, $M_{22}$ cho một máy và $M_{11}$, $M_{12}$ cho máy kia, mỗi máy 4 cạnh: $T_{\text{map}}=4c_e$.
:::

Với $n=10^9$ và $k=5$, một vòng theo hàng khối đọc không quá $1{,}2\cdot10^{11}$ byte và gửi $1{,}2\cdot10^{10}$ byte tới Reduce. Mỗi lần tính PageRank dùng một phân phối dịch chuyển cố định, phân phối đều $u$, và cần tới 118 công việc như vậy cho sai số $10^{-8}$ khi $\beta=0{,}85$.

<!-- note-topic-id: lec-03-topic-21 -->
<!-- note-collapsed -->
## Đọc thêm: Loại nút cụt đệ quy, công thức không bù và cấu trúc nơ thắt

### Loại nút cụt đệ quy

Nút cụt còn xử lý được bằng cách đổi dữ liệu thay cho đổi mô hình: xóa nút cụt khỏi đồ thị, tính điểm cố định trên phần còn lại, rồi tính điểm cho các trang đã xóa. Xóa một nút cụt có thể biến nguồn của nó thành nút cụt mới, nên phép xóa phải lặp.

::: algorithm Thuật toán 03.31 (Loại nút cụt đệ quy và khôi phục điểm: LOẠI-NÚT-CỤT)
**Đầu vào.** Đồ thị web $G$ với bậc ra $d_p$ trên $G$ và danh sách nguồn của mỗi trang; một phương pháp tính điểm cố định cho đồ thị không có nút cụt.

**Đầu ra.** Một điểm $\hat r_v\ge0$ cho mỗi trang $v$.

**Giả thiết.** Bước *tính* nhận một đồ thị không có nút cụt và trả một phân phối.

**Các bước.** LOẠI-NÚT-CỤT($G$):

1. *xóa:* $G'\leftarrow G$, $X\leftarrow(\,)$; trong khi $G'$ có nút cụt $v$: xóa $v$ cùng mọi cạnh vào $v$ khỏi $G'$, nối $v$ vào cuối $X$.
2. *tính:* tính điểm cố định $\hat r$ của $G'$ bằng phương pháp đã cho.
3. *khôi phục:* duyệt $X$ theo thứ tự ngược; với mỗi $v$: $\hat r_v\leftarrow\sum_{p\to v}\hat r_p/d_p$, tổng trên các nguồn $p$ của $v$ trong $G$.

**Dừng.** Mỗi lần lặp của bước *xóa* bớt một trang.

**Trường hợp biên.** Một trang có khuyên không bao giờ thành nút cụt. Nếu $G'$ rỗng, chẳng hạn khi $G$ không có chu trình, mọi điểm khôi phục bằng 0.

**Chi phí.** Với bậc ra hiện thời của mỗi trang và một hàng đợi các nút cụt, bước *xóa* và bước *khôi phục* tốn $O(n+m)$ thao tác, cộng chi phí của bước *tính*.
:::

Khi $v$ bị xóa, mọi nguồn $p$ của $v$ còn cạnh $p\to v$, nên $p$ chưa là nút cụt: nó bị xóa sau $v$ hoặc ở lại $G'$. Duyệt ngược, mọi nguồn của $v$ đã có điểm khi tới lượt $v$. Bước *khôi phục* dùng bậc trên $G$, vì $p$ chia điểm cho mọi đích của nó, kể cả các đích đã xóa.

::: example Ví dụ 03.17 (Hai mức nút cụt; MMDS Ví dụ 5.4, Hình 5.4–5.5, tr.184)
**Dữ kiện.** $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm E$; $\mathrm D\to\mathrm B,\mathrm C$; E không có liên kết ra.

**Xóa.** Xóa E và cạnh $\mathrm C\to\mathrm E$; C thành nút cụt, xóa C và các cạnh $\mathrm A\to\mathrm C$, $\mathrm D\to\mathrm C$. Còn $G'$: $\mathrm A\to\mathrm B,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm D\to\mathrm B$; $X=(\mathrm E,\mathrm C)$.

**Tính.** Phép lặp lũy thừa (Thuật toán 03.6) trên $G'$ hội tụ tới $(\hat r_{\mathrm A},\hat r_{\mathrm B},\hat r_{\mathrm D})=(2/9,4/9,3/9)$.

**Khôi phục.** C có nguồn A, D: $\hat r_{\mathrm C}=\tfrac13\cdot\tfrac29+\tfrac12\cdot\tfrac39=\tfrac{13}{54}$. E có nguồn C với $d_{\mathrm C}=1$: $\hat r_{\mathrm E}=\tfrac{13}{54}$.

**Kiểm tra lại.** Hàng B của $G'$: $\hat r_{\mathrm A}/2+\hat r_{\mathrm D}=\tfrac19+\tfrac39=\tfrac49$. Tổng năm điểm là $1+\tfrac{13}{27}=\tfrac{40}{27}>1$: điểm khôi phục không còn là một phân phối.
:::

![Bên trái: đồ thị Hình 5.4 với năm trang A, B, C, D, E; A trỏ tới B, C, D; B trỏ tới A, D; C trỏ tới E; D trỏ tới B, C; E không có cạnh ra. Mũi tên ở giữa ghi xóa E, rồi xóa C. Bên phải: đồ thị rút gọn Hình 5.5 gồm A, B, D; A trỏ tới B, D; B trỏ tới A, D; D trỏ tới B.](img/lec-03/note-loai-nut-cut.svg)

Phép xóa không xử lý bẫy: một bẫy không có nút cụt nên ở lại $G'$, và bước *tính* vẫn cần bước dịch chuyển.

::: exercise Bài tập 03.5 (Chuỗi nút cụt; MMDS Bài 5.1.6, §5.1.7, tr.189)
Đồ thị là chuỗi $n\ge1$ trang: trang 1 có khuyên $1\to1$; khi $n\ge2$, trang 1 còn có cạnh $1\to2$, trang $i$ có cạnh $i\to i+1$ với $2\le i\le n-1$, và trang $n$ là nút cụt. Áp Thuật toán 03.31 và xác định điểm của mỗi trang.
:::

::: hint
Thứ tự xóa bắt đầu từ trang $n$; đồ thị còn lại là một trang có khuyên.
:::

::: solution
**Xóa.** Trang $n$ là nút cụt duy nhất; xóa nó làm trang $n-1$ thành nút cụt, và cứ thế: $X=(n,n-1,\ldots,2)$. Trang 1 có khuyên nên ở lại; $G'$ là một trang với khuyên $1\to1$.

**Tính.** Phân phối duy nhất trên một trang là $\hat r_1=1$.

**Khôi phục.** Trang 2 có nguồn duy nhất là trang 1, với $d_1=2$ trên $G$: $\hat r_2=1/2$. Với $3\le i\le n$, nguồn duy nhất là $i-1$ với $d_{i-1}=1$: $\hat r_i=\hat r_{i-1}=1/2$.

**Kiểm tra lại.** Tổng là $1+(n-1)/2$, bằng 1 chỉ khi $n=1$. Dùng $d_1=1$ của $G'$ thay cho $d_1=2$ sẽ cho trang 2 điểm 1.
:::

### Công thức đánh thuế không bù

MMDS viết bước dịch chuyển dưới dạng $v'=\beta Mv+(1-\beta)e/n$, với $M$ là ma trận liên kết không bù nút cụt (§5.1.5, tr.186). Trên đồ thị có nút cụt, điểm cố định của công thức này có tổng nhỏ hơn 1, nhưng chuẩn hóa lại thì được PageRank của Định nghĩa 03.11.

::: proposition Mệnh đề 03.32 (Công thức không bù và chuẩn hóa lại)
**Giả thiết.** $G$, $M_0$, $\mathcal D$, $\beta$, $F$ như Định nghĩa 03.11; $x\in\mathbb R^n$ thỏa $x=\beta M_0x+(1-\beta)u$; $\sigma=\sum_ix_i$, $\delta_x=\sum_{j\in\mathcal D}x_j$.

**Kết luận.**

- (a) $\sigma=1-\dfrac{\beta\delta_x}{1-\beta}$.
- (b) Nếu $\sigma\ne0$ thì $x/\sigma=r^*$, điểm cố định của $F$.
:::

::: proof
**Tổng.** Cột $j$ của $M_0$ có tổng 1 khi $j\notin\mathcal D$ và 0 khi $j\in\mathcal D$, nên cộng mọi thành phần của $x=\beta M_0x+(1-\beta)u$ cho $\sigma=\beta(\sigma-\delta_x)+1-\beta$, tức (a).

**Chuẩn hóa.** Đặt $y=x/\sigma$; $\delta(y)=\delta_x/\sigma$. Theo Định nghĩa 03.11, $\sigma F(y)=\beta M_0x+\big((1-\beta)\sigma+\beta\delta_x\big)u$. Thay $\beta M_0x=x-(1-\beta)u$: $\sigma F(y)=x+\big((1-\beta)(\sigma-1)+\beta\delta_x\big)u=x$ theo (a). Vậy $F(y)=y$.

**Duy nhất.** Theo Định lý 03.15(b), $y=r^*$. $\square$
:::

Trên biến thể C cụt với $\beta=4/5$, $x=(15,19,19,19)/148$ và $\delta_x=19/148$, nên $\sigma=1-4\cdot\tfrac{19}{148}=\tfrac{18}{37}$ và $x/\sigma=(5/24,19/72,19/72,19/72)$, đúng điểm cố định của Ví dụ 03.10.

### Cấu trúc nơ thắt của web

Broder và cộng sự (2000) đo đồ thị web thật và thấy nó có dạng nơ thắt (MMDS, §5.1.3, tr.181–182, Hình 5.2), gồm:

- một **thành phần liên thông mạnh** (strongly connected component) lớn ở giữa;
- *thành phần vào*: các trang tới được thành phần đó nhưng không đi ngược lại được;
- *thành phần ra*: các trang đi được từ thành phần đó nhưng không quay lại được;
- các *tua* ra khỏi thành phần vào hoặc đi vào thành phần ra;
- các *ống* nối thẳng thành phần vào với thành phần ra;
- các thành phần rời.

Người lướt vào thành phần ra không quay lại được; thành phần ra có thể chứa nút cụt và bẫy.

![Sơ đồ nơ thắt của web. Ở giữa là thành phần liên thông mạnh. Bên trái là thành phần vào, có mũi tên sang thành phần liên thông mạnh; bên phải là thành phần ra, có mũi tên từ thành phần liên thông mạnh sang. Phía trên, các tua ra khỏi thành phần vào và các tua đi vào thành phần ra. Phía dưới, một ống nối thẳng thành phần vào với thành phần ra, không qua thành phần liên thông mạnh. Góc phải dưới là các thành phần rời, không có mũi tên nối.](img/lec-03/note-no-that-web.svg)

<!-- note-topic-id: lec-03-topic-22 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 03.1 (Xếp hạng một tỷ trang trên cụm máy)
**Bài toán.** Tính PageRank cho một đồ thị $n=10^9$ trang, trung bình 10 liên kết ra mỗi trang (MMDS, §5.2.1, tr.190), nên $m\approx10^{10}$; sai số mong muốn $\varepsilon=10^{-8}$.

**Mô hình và giả thiết.** $\beta=0{,}85$, giá trị mặc định của NetworkX và Neo4j; mỗi vòng là một lần áp $F$, tính bằng Thuật toán 03.28 theo hàng khối. Giả sử mỗi tác vụ có $B_{\max}=4\cdot10^9$ byte và bộ đệm $B_{\text{buf}}=10^8$ byte. Bậc ra trong mỗi bản ghi khối là bậc toàn cục và $\delta$ được tính một lần từ danh sách liên kết ra, như Mệnh đề 03.27 cần.

**Áp dụng và chi phí.**

- Lưu trữ: ma trận đặc $8\cdot10^{18}$ byte; danh sách liên kết ra $4{,}4\cdot10^{10}$ byte (Mệnh đề 03.19).
- Bộ nhớ: Thuật toán 03.21 có Combine cần $1{,}6\cdot10^{10}>B_{\max}$; hàng khối với $k=5$ cần $3{,}3\cdot10^9$ byte mỗi tác vụ.
- Mỗi vòng: $I\le1{,}2\cdot10^{11}$ byte; $H=1{,}2\cdot10^{10}$ byte, so với tới $6\cdot10^{10}$ với $k^2$ khối và $1{,}32\cdot10^{11}$ khi không có Combine.
- Số vòng: Định lý 03.15(c) bảo đảm sai số $\varepsilon$ sau 118 vòng trên mọi đồ thị; ngưỡng $\tau=(1-\beta)\varepsilon/\beta\approx1{,}76\cdot10^{-9}$ của Hệ quả 03.16 bảo đảm sai số lúc dừng không quá $\varepsilon$, và cận theo $\Delta$ cho thấy phép lặp dừng sau không quá 129 vòng. Con số 50 đến 75 vòng của Nhận xét 03.17 là của phép lặp với ma trận liên kết.

**Giới hạn.** Thời gian mỗi vòng phụ thuộc hàng khối nặng nhất (Mệnh đề 03.29) và băng thông mạng, mà mô hình không cho.
:::

::: application Tình huống 03.2 (Phép lặp lũy thừa trên cấu trúc nơ thắt)
**Bài toán.** Xếp hạng các trang của đồ thị web bằng Thuật toán 03.6, không bù nút cụt và không dịch chuyển. Đồ thị web có một nhóm lớn các trang đi được tới nhau, và một *thành phần ra* gồm các trang đi được từ nhóm đó nhưng không quay lại được.

**Mô hình và giả thiết.** Mệnh đề 03.9(b) cần $\mathcal D=\varnothing$ để mọi $r^t$ là phân phối. Thành phần ra có thể chứa nút cụt và bẫy; khi đó giả thiết $\mathcal D=\varnothing$ **bị vi phạm**, và các bẫy hút dần điểm của các trang khác.

**Áp dụng và chi phí.** Trên bốn trang có nút cụt C, tổng điểm lần lượt bằng $1$, $3/4$, $13/24$, $19/48$ và tiến về 0; bẫy C giữ $205/288$ tổng điểm sau ba vòng và dãy tiến tới $(0,0,1,0)$ (Ví dụ 03.7). Trên web, người lướt vào thành phần ra không quay lại, nên nhóm lớn nhận điểm giới hạn bằng 0 (MMDS, §5.1.3, tr.182). Thuật toán 03.12 với $\beta=4/5$ hội tụ trên hai biến thể (Ví dụ 03.10) và trên mọi đồ thị: theo Định lý 03.15(c), 86 vòng, mỗi vòng $4n+m$ phép toán, bảo đảm sai số $10^{-8}$; với $n=10^9$, $m=10^{10}$, đó là $1{,}2\cdot10^{12}$ phép toán.

**Giới hạn.** Bước dịch chuyển không xóa bẫy: bẫy một trang C vẫn giữ $95/148\approx64\%$ tổng điểm.
:::

<!-- note-topic-id: lec-03-topic-23 -->
## Tóm tắt chương

- Điểm của một trang được chia đều cho các đích của nó; một vòng chia điểm là phép nhân với ma trận liên kết $M_0$, ma trận không âm có cột tổng 1 trừ cột nút cụt (Định nghĩa 03.2, 03.3, Mệnh đề 03.4).
- Phép lặp lũy thừa $r^{t+1}=M_0r^t$ dừng khi $\Delta_t\le\tau$; khi không có nút cụt, mọi $r^t$ là phân phối, và $\Delta_t=0$ cho một điểm cố định (Thuật toán 03.6, Mệnh đề 03.9). Trên bốn trang, nó tiến tới $(1/3,2/9,2/9,2/9)$.
- Nút cụt làm tổng điểm rò về 0, bẫy hút hết điểm, đồ thị đường làm dãy dao động (Ví dụ 03.7).
- Bù nút cụt và bước dịch chuyển cho ánh xạ $F(r)=\beta\bar Mr+(1-\beta)u$, giữ tổng điểm bằng 1 (Định nghĩa 03.10, 03.11, Mệnh đề 03.13, Thuật toán 03.12).
- Với $0<\beta<1$, $F$ co theo hệ số $\beta$ trong chuẩn $\ell_1$, có đúng một điểm cố định là phân phối, và $\lVert r^{t+1}-r^*\rVert_1\le\beta\Delta_t/(1-\beta)$ (Định lý 03.15, Hệ quả 03.16). PageRank của bốn trang với $\beta=4/5$ là $(9/28,19/84,19/84,19/84)$.
- Một vòng là một công việc MapReduce trên danh sách liên kết ra, đúng khi bậc ra là bậc toàn cục, $\delta$ được tính trước và mỗi trang có cặp khởi tạo; Combine giảm $H$ từ 144 xuống 96 byte trên bốn trang (Thuật toán 03.21, Mệnh đề 03.23, 03.24).
- Chia $k^2$ khối đưa bộ nhớ mỗi tác vụ về $16n/k$ byte nhưng đọc véc-tơ $k$ lần; gộp theo hàng khối đưa $H$ về $12n$ với ít tác vụ hơn (Thuật toán 03.26, 03.28, Mệnh đề 03.27, 03.29).

**Câu hỏi ôn cuối chương.**

1. Trên biến thể bẫy C với $\beta=4/5$, từ $r^1=(3/20,13/60,5/12,13/60)$ của Ví dụ 03.10, tính vòng thứ hai của Thuật toán 03.12. Điểm của C tăng hay giảm, và tiến tới giá trị nào?
2. Với $n=10^9$, $m=10^{10}$, $\beta=0{,}9$ và cách theo hàng khối với $k=5$, tính $H$ mỗi vòng, số vòng mà Định lý 03.15(c) cần cho sai số $10^{-6}$, và tổng $H$ trên các vòng đó.
3. Trong Thuật toán 03.21, Combine cộng các giá trị cùng khóa rồi áp $\phi$, còn Reduce chỉ cộng các giá trị nhận được. Trên bốn trang với hai tác vụ của Ví dụ 03.13, tổng điểm sau vòng là bao nhiêu?

::: solution Lời giải câu hỏi ôn cuối chương
1. $\delta=0$, $c=1/20$; $M_0r^1=(13/120,19/120,69/120,19/120)$, nên $r^2=(41/300,53/300,51/100,53/300)$. Điểm của C tăng từ $5/12\approx0{,}42$ lên $0{,}51$ và tiến tới $95/148\approx0{,}64$ (Ví dụ 03.10).
2. $H=12n=1{,}2\cdot10^{10}$ byte mỗi vòng; $2\cdot0{,}9^t\le10^{-6}$ cần 138 vòng (câu hỏi tự kiểm tra Mục 3); tổng $138\cdot1{,}2\cdot10^{10}\approx1{,}66\cdot10^{12}$ byte.
3. Mỗi khóa nhận từ mỗi tác vụ một giá trị $\beta z+c$ với $z$ là tổng cục bộ. Tổng các $z$ cục bộ vẫn là 1, còn $c=1/20$ được cộng một lần cho mỗi cặp gửi đi, 8 cặp: tổng là $\tfrac45+8\cdot\tfrac1{20}=\tfrac65$ thay cho 1.
:::

## Bài tập củng cố

Các bài tập củng cố của chương nằm trong [tệp bài tập Bài 03](material-viewer.html?doc=materials/lec-03/exercises.md&deck=lecture-03-pagerank-mo-hinh-va-tinh-toan.html), cùng gợi ý và lời giải.

## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press. Sách và trang chiếu của các tác giả: http://www.mmds.org.
  - §5.1.1–5.1.2, tr.176–180 (spam từ khóa, định nghĩa PageRank, người lướt ngẫu nhiên; Ví dụ 5.1–5.2, Hình 5.1): Mục 1, 2; Nhận xét 03.17.
  - §5.1.3–5.1.4, tr.181–185 (cấu trúc nơ thắt, nút cụt, loại nút cụt đệ quy; Hình 5.2–5.5): Mục 2, Đọc thêm, Tình huống 03.2.
  - §5.1.5–5.1.6, tr.185–187 (bẫy liên kết, đánh thuế, dùng PageRank trong máy tìm kiếm; Hình 5.6): Mục 1, 2, 3; Bài tập 03.2.
  - §5.2.1–5.2.5, tr.189–194 (danh sách liên kết ra, MapReduce, Combine, chia khối, hàng khối; Ví dụ 5.7–5.8, Hình 5.11–5.14): Mục 1.2, 4, 5; Tình huống 03.1.
  - Bài 5.1.5, 5.1.3, 5.2.3, 5.2.4, 5.1.6: Bài tập 03.1–03.5.
- Leskovec, J., Rajaraman, A. và Ullman, J. D. Trang chiếu Chương 5 *Link Analysis: PageRank* của sách MMDS, http://www.mmds.org. Tr.16–17, tr.48: Mục 1; tr.43: Mục 3.1.
- Blum, A., Hopcroft, J. và Kannan, R. (2020). *Foundations of Data Science*, Cambridge University Press. Chương 4, tr.77–78 (điều kiện hội tụ của chuỗi liên thông, không tuần hoàn): Mục 2.4.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. §2.1 (bất biến vòng lặp): Mệnh đề 03.9.
- Tài liệu chính thức của các hệ thống:
  - Google Search Central, "A Guide to Google Search Ranking Systems", mục "Link analysis systems and PageRank": Mục 1.1.
  - NetworkX, `networkx.pagerank` (`alpha`, `max_iter`, `tol`): Mục 1.1, Nhận xét 03.7, 03.17.
  - Neo4j Graph Data Science, "PageRank" (`dampingFactor`, `maxIterations`, `tolerance`): Mục 1.1, Nhận xét 03.17.
  - Apache Spark, "GraphX Programming Guide": mục "Property Graph" và "PageRank" (`tol`): Mục 1.2, Nhận xét 03.22; mục "Summary List of Operators" (`resetProb`): Nhận xét 03.17.
- Ghi chú Bài 01: Định nghĩa 01.13; Mệnh đề 01.12. Ghi chú Bài 02: Định nghĩa 02.2, 02.4, 02.10, 02.16, 02.19; Thuật toán 02.11, 02.20, 02.27, 02.31; Mệnh đề 02.13, 02.21, 02.22, 02.29, 02.32; Nhận xét 02.28.

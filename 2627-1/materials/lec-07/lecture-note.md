# Bài 07 — Chỉ mục hàng xóm gần đúng

Bài 01 tìm các hàng xóm gần nhất bằng cách đo khoảng cách tới mọi véc-tơ của kho; với kho mười tỷ véc-tơ 3072 chiều, mỗi truy vấn cần $3{,}072\cdot10^{13}$ phép nhân cộng. Bài 06 chỉ đo các ứng viên chung thùng với truy vấn, nhưng vẫn giữ nguyên $12\,288$ byte của mỗi véc-tơ, tức $122{,}88$ TB cho cả kho. Câu hỏi trung tâm của chương: làm thế nào để tìm nhanh các véc-tơ gần một véc-tơ truy vấn trong một kho quá lớn để so với từng véc-tơ? Chúng ta trả lời bằng năm đối tượng:

- độ thu hồi (tỷ lệ hàng xóm thật được trả) và chỉ mục hàng xóm (vector index), cấu trúc dựng sẵn trên kho để trả lời truy vấn mà chấp nhận thiếu vài hàng xóm;
- tìm kiếm chùm (beam search) trên đồ thị lân cận (proximity graph), chỉ đo các véc-tơ gặp trên đường đi;
- đồ thị thế giới nhỏ phân tầng (hierarchical navigable small world, HNSW), thêm các tầng cạnh dài để đường đi ngắn lại;
- lượng tử hóa tích (product quantization, PQ), nén mỗi véc-tơ thành một mã vài byte tới vài trăm byte và tính khoảng cách tới mã bằng bảng tra;
- tệp đảo (inverted file, IVF) trên phần dư, chỉ quét mã của các véc-tơ nằm gần truy vấn.

[Bộ trang chiếu Bài 07](lecture-07-chi-muc-hang-xom-gan-dung.html) trình bày cùng chủ đề; [tệp bài tập Bài 07](material-viewer.html?doc=materials/lec-07/exercises.md&deck=lecture-07-chi-muc-hang-xom-gan-dung.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Phát biểu hai bài toán hàng xóm gần đúng và tính độ thu hồi tại $K$ (Mục 1).
2. Chạy tay tìm kiếm chùm trên đồ thị lân cận và chứng minh điều nó bảo đảm (Mục 2).
3. Chạy truy vấn và phép chèn trên đồ thị phân tầng, tính phân phối tầng và bộ nhớ (Mục 3).
4. Mã hóa véc-tơ bằng lượng tử hóa tích và chấm mã bằng bảng tra (Mục 4).
5. Chạy truy vấn tệp đảo trên phần dư và ước lượng chi phí theo số danh sách mở (Mục 5).
6. Chọn chỉ mục cho một ngân sách thời gian và bộ nhớ (Mục 6).

## Kiến thức tiên quyết

Số hiệu `01.k`, `06.k` chỉ ghi chú Bài 01, Bài 06.

- **$k$ hàng xóm gần nhất chính xác** (Định nghĩa 01.2): $k$ chỉ số đứng đầu khi sắp theo cặp (khoảng cách tới truy vấn, chỉ số) tăng dần. Bài 01 viết $n$, $k$, $\mathbf x_i$, $\mathbf y$; chương này viết $N$, $K$, $y_i$, $q$.
- **Xác minh ứng viên** (Mệnh đề 01.16). Với bài toán cặp theo ngưỡng, xác minh chính xác trên tập cặp ứng viên $A$ trả đúng $A\cap R$, với $R$ là tập cặp đạt ngưỡng; kết quả bằng $R$ khi và chỉ khi $R\subseteq A$.
- **Độ thu hồi tại $K$** (Định nghĩa 01.17). Với tập $\widehat{\mathcal N}_K(q)$ do một phương pháp trả, $\operatorname{recall@}K(q)=|\widehat{\mathcal N}_K(q)\cap\mathcal N_K(q)|/K$.
- **Độ đo khoảng cách và khoảng cách Euclid** (Định nghĩa 06.2, 06.16). Độ đo khoảng cách không âm, đối xứng, bằng 0 đúng khi hai điểm trùng nhau, và thỏa bất đẳng thức tam giác $d(x,z)\le d(x,y)+d(y,z)$; khoảng cách Euclid $\lVert x-y\rVert_2$ là một độ đo như vậy.
- **Băm nhạy cảm cục bộ** (locality-sensitive hashing, LSH; Thuật toán 06.23, Mệnh đề 06.24). Với $b$ nhóm, mỗi nhóm ghép đồng thời $r$ hàm của một họ $(d_1,d_2,p_1,p_2)$-nhạy cảm, một cặp là ứng viên khi hai điểm chung thùng ở ít nhất một nhóm. Áp cho cặp (truy vấn, điểm của kho) như Tình huống 06.2, một điểm cách truy vấn không quá $d_1$ thành ứng viên với xác suất ít nhất $1-(1-p_1^r)^b$ (Mệnh đề 06.24 (a) rồi (b)).
- **Cấu trúc heap** (học phần Cấu trúc dữ liệu và giải thuật; Cormen và cộng sự 2022, §6.5). Trên heap cực đại $K$ phần tử, đọc gốc (phần tử lớn nhất) tốn $O(1)$, chèn và thay gốc tốn $O(\log K)$.
- **Đồ thị.** Đồ thị có hướng hoặc vô hướng, láng giềng của một đỉnh, thành phần liên thông.
- **Xác suất.** Biến ngẫu nhiên đều trên một khoảng; tính tuyến tính của kỳ vọng; với biến $X$ nhận giá trị nguyên không âm, $\mathbb E[X]=\sum_{t\ge1}\Pr[X\ge t]$; chuỗi hình học $\sum_{t\ge1}x^t=x/(1-x)$ khi $0\le x<1$.

**Câu hỏi ôn nhanh.**

1. Một véc-tơ $3072$ chiều, mỗi tọa độ một số thực 4 byte, chiếm bao nhiêu byte?
2. Heap cực đại giữ ba khoảng cách $2{,}5$; $1{,}2$; $3{,}0$. Khoảng cách mới $0{,}8$ đến, và heap chỉ giữ ba khoảng cách nhỏ nhất. Phần tử nào rời heap, và gốc mới là bao nhiêu?
3. Biến $X$ nguyên không âm có $\Pr[X\ge t]=2^{-t}$ với mọi $t\ge1$. Tính $\mathbb E[X]$.

::: solution Lời giải câu hỏi ôn nhanh
1. $3072\cdot4=12\,288$ byte.
2. Gốc $3{,}0$ là phần tử lớn nhất và lớn hơn $0{,}8$, nên $3{,}0$ rời heap; heap còn $2{,}5$; $1{,}2$; $0{,}8$ với gốc mới $2{,}5$.
3. $\mathbb E[X]=\sum_{t\ge1}2^{-t}=(1/2)/(1-1/2)=1$.
:::

## Bảng ký hiệu

Tên đỉnh của đồ thị ví dụ viết chữ đứng ($\mathrm e,\mathrm a,\mathrm b,\ldots$), kèm khoảng cách tới truy vấn sau dấu hai chấm: $\mathrm e{:}9$ nghĩa là $d(q,\mathrm e)=9$. Số thực của kho là số 4 byte; 1 TB $=10^{12}$ byte.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $Y=\{y_1,\ldots,y_N\}$; $N$; $D$ | kho véc-tơ; số véc-tơ; số chiều | $Y\subset\mathbb R^D$ |
| $q$; $K$; $d$ | véc-tơ truy vấn; số hàng xóm cần trả; khoảng cách Euclid | $q\in\mathbb R^D$; $1\le K\le N$ |
| $\mathcal N_K(q)$; $\widehat{\mathcal N}_K(q)$ | tập $K$ hàng xóm đúng; tập do chỉ mục trả | tập chỉ số |
| $V$; $n_c$ | tập véc-tơ đã đo khoảng cách đúng; $n_c=\lvert V\rvert$ | $V\subseteq Y$ |
| $H$ | cấu trúc heap cực đại giữ tối đa $K$ cặp (khoảng cách, chỉ số) | |
| $G$; $ep$; $ef$ | đồ thị lân cận; tập điểm vào; bề rộng chùm | $ef\ge1$ |
| $C$; $g$; $W$; $f$ | tập ứng viên chờ mở; ứng viên đang mở; tập kết quả tạm; phần tử xa $q$ nhất của $W$ | $C,W\subseteq V$ |
| $\prec$; $\delta$ | thứ tự theo cặp (khoảng cách tới $q$, chỉ số); một khoảng cách trong cặp | thứ tự từ điển |
| $\Delta$ | bậc tối đa của đồ thị | số nguyên dương |
| $L$; $\ell$; $h$; $Y_h$ | tầng cao nhất; tầng của một điểm; chỉ số tầng; tập điểm có tầng ít nhất $h$ | số nguyên $\ge0$ |
| $m_L$; $\rho$ | hệ số tầng; $\rho=\exp(-1/m_L)$ | $m_L>0$; $0<\rho<1$ |
| $M$; $M_{\max}$; $M_{\max0}$; $M'$; $ef_c$ | số láng giềng nối cho điểm mới; bậc tối đa ở tầng $h\ge1$; ở tầng 0; bậc tối đa khi cắt; bề rộng chùm khi chèn | số nguyên dương |
| $s_{id}$; $B$ | số byte một mã định danh; kỳ vọng số liên kết của một điểm | 4 hoặc 8; số thực |
| $\mathcal C$; $k$; $c_i$ | bộ mã của lượng tử hóa véc-tơ; số tâm; tâm thứ $i$ | $0\le i<k$ |
| $m$; $k^*$; $y^{(j)}$; $\mathcal C_j$; $c_{j,i}$ | số đoạn; số tâm mỗi đoạn; đoạn $j$ của $y$; bộ mã con của đoạn $j$; tâm con $i$ của nó | $1\le j\le m$; $0\le i<k^*$ |
| $\hat y$; $T[j,i]$; $\widetilde d(q,y)$ | điểm tái dựng của $y$; bảng tra; khoảng cách bất đối xứng | bảng $m\times k^*$ |
| $k_c$; $\mu_i$; $L_i$; $\mathit{nprobe}$ | số tâm thô; tâm thô; danh sách đảo; số danh sách mở | $0\le i<k_c$ |
| $e(y)$; $\tilde q_i$ | phần dư $y-\mu_i$ của $y\in L_i$; truy vấn dư $q-\mu_i$ | $\mathbb R^D$ |
| $b$; $r$; $d_1$; $p_1$ | số nhóm, số hàm mỗi nhóm, ngưỡng gần, cận xác suất của băm nhạy cảm cục bộ (Bài 06) | |
| $S$ | ngân sách bộ nhớ của chỉ mục | byte |

<!-- note-topic-id: lec-07-topic-01 -->
## 1. Hai bài toán hàng xóm gần đúng

Định nghĩa 01.2 xác định tập $K$ hàng xóm gần nhất $\mathcal N_K(q)$. Ở bài toán cặp theo ngưỡng, Mệnh đề 01.16 cho thấy xác minh chính xác trả đủ tập đúng khi và chỉ khi tập ứng viên chứa cả tập đúng; với $K$ hàng xóm cũng vậy. Không biết trước hàng xóm nằm ở đâu, cách chắc chắn duy nhất là đo mọi véc-tơ.

Kho của Ví dụ 01.2 là một kho truy hồi ngữ nghĩa (semantic retrieval) gồm $N=10^{10}$ đoạn văn bản. Mỗi đoạn được một mô hình nhúng (embedding model) biến thành một véc-tơ $D=3072$ chiều. Giả sử máy có tốc độ $10^{12}$ phép tính/s và 6 TB bộ nhớ trong, và mỗi truy vấn có 10 ms. Một phép tính là một phép nhân cộng trên một tọa độ, hoặc một lần đọc một số rồi cộng.

- Đo mọi véc-tơ cần $ND=3{,}072\cdot10^{13}$ phép nhân cộng, tức $30{,}72$ s, gấp $3072$ lần ngân sách thời gian.
- Kho chiếm $4ND=122{,}88$ TB, gấp $20{,}48$ lần bộ nhớ trong; băm nhạy cảm cục bộ cần thêm $8b$ byte mỗi véc-tơ cho $b$ bảng băm, nên cũng không vừa.

Chúng ta chấp nhận trả thiếu vài hàng xóm để đổi lấy hai điều: đo ít véc-tơ, và lưu ít byte cho mỗi véc-tơ.

![Sơ đồ chương: Mục 1 nêu hai bài toán; nhánh đo ít véc-tơ gồm Mục 2, 3 (tối đa 125,5 TB); nhánh lưu ít byte gồm Mục 4, 5 (5,2 TB, 3,63 ms); Mục 6 chọn chỉ mục.](img/lec-07/note-cau-truc-chuong-07.svg)

Mỗi nhánh của hình là một bài toán, gồm một thuật toán chính và một cải tiến; số trong mỗi khối là thời gian hay bộ nhớ trên kho mười tỷ véc-tơ. Mũi tên ngang chỉ chỗ bài toán 1 còn thiếu và bài toán 2 bắt đầu.

### 1.1 Tìm đúng, tìm gần đúng và độ thu hồi

::: example Ví dụ 07.1 (Năm điểm và ba hàng xóm)
**Dữ kiện.** Kho $N=5$ véc-tơ $y_1,\ldots,y_5$ với khoảng cách tới truy vấn $q$:
$$
d(q,y_1)=2{,}5,\ d(q,y_2)=1{,}2,\ d(q,y_3)=3{,}0,\ d(q,y_4)=0{,}8,\ d(q,y_5)=1{,}7;
$$
cần $K=3$ hàng xóm.

**Thứ tự.** Sắp theo khoảng cách tăng dần: $y_4$ ($0{,}8$), $y_2$ ($1{,}2$), $y_5$ ($1{,}7$), $y_1$ ($2{,}5$), $y_3$ ($3{,}0$). Ba chỉ số đầu cho $\mathcal N_3(q)=\{4,2,5\}$.
:::

Với $N=10^{10}$, chúng ta muốn trả một tập gần với $\mathcal N_K(q)$ mà không đo mọi véc-tơ.

::: definition Định nghĩa 07.1 (Tìm đúng, tìm gần đúng và chỉ mục hàng xóm)
Cho kho $Y=\{y_1,\ldots,y_N\}\subset\mathbb R^D$, truy vấn $q\in\mathbb R^D$, khoảng cách Euclid $d$ và số nguyên $1\le K\le N$.

- Bài toán **tìm đúng $K$ hàng xóm** (exact $K$-nearest-neighbor search) trả $\mathcal N_K(q)$ của Định nghĩa 01.2.
- Bài toán **tìm gần đúng $K$ hàng xóm** (approximate nearest neighbor search, ANN) trả một tập $\widehat{\mathcal N}_K(q)$ gồm tối đa $K$ chỉ số phân biệt. Chất lượng của nó trên một truy vấn là độ thu hồi tại $K$ của Định nghĩa 01.17, với mẫu số $K$ cả khi tập trả có ít hơn $K$ chỉ số; trên một tập truy vấn hữu hạn $Q$, chất lượng là **độ thu hồi trung bình**
$$
\overline{\operatorname{recall@}K}=\frac1{|Q|}\sum_{q\in Q}\operatorname{recall@}K(q).
$$
- Một **chỉ mục hàng xóm** (vector index) là cấu trúc dữ liệu dựng một lần trên $Y$ trước khi có truy vấn; với mỗi $q$, chỉ mục chọn véc-tơ nào được đo, đo bằng khoảng cách nào, rồi trả $\widehat{\mathcal N}_K(q)$.
:::

Độ thu hồi tại $K$ bằng 1 khi và chỉ khi tập trả là tập đúng, bất kể thứ tự. **Độ thu hồi theo hạng** (recall@R) là tỷ lệ truy vấn có hàng xóm gần nhất nằm trong một số vị trí đầu cho trước của danh sách trả; khi chỉ xét vị trí đầu và $K=1$, nó bằng độ thu hồi trung bình.

::: example Ví dụ 07.2 (Chỉ mục trả $\{y_4,y_5,y_1\}$)
**Dữ kiện.** Năm điểm của Ví dụ 07.1: $d(q,y_1)=2{,}5$, $d(q,y_2)=1{,}2$, $d(q,y_3)=3{,}0$, $d(q,y_4)=0{,}8$, $d(q,y_5)=1{,}7$; $\mathcal N_3(q)=\{4,2,5\}$. Một chỉ mục trả $\widehat{\mathcal N}_3(q)=\{4,5,1\}$.

**Độ thu hồi.** Giao là $\{4,5\}$, nên $\operatorname{recall@}3(q)=2/3$: $y_2$ thiếu, $y_1$ đứng vào chỗ của nó.
:::

Quét đầy đủ là mốc chi phí và cho tập đúng để đo độ thu hồi. Thuật toán duyệt kho một lượt và giữ $K$ điểm gần nhất đã gặp trong một cấu trúc heap cực đại; gốc là điểm xa nhất đang giữ, nên điểm mới chỉ cần so với gốc. Việc giữ $K$ cặp nhỏ nhất được tách thành hàm con GIỮ-K-NHỎ-NHẤT, vì các thuật toán sau gọi lại nó.

::: algorithm Thuật toán 07.2 (Quét đầy đủ với cấu trúc heap: QUÉT-ĐẦY-ĐỦ, GIỮ-K-NHỎ-NHẤT)
**Đầu vào.** Kho $Y=\{y_1,\ldots,y_N\}$; truy vấn $q$; số nguyên $1\le K\le N$.

**Đầu ra.** Các chỉ số của $\mathcal N_K(q)$ kèm khoảng cách, theo cặp $(d(q,y_i),i)$ tăng dần.

**Giả thiết.** Các cặp $(\delta,i)$ so theo thứ tự từ điển; $H$ là heap cực đại theo thứ tự đó; mỗi khoảng cách cần $D$ phép nhân cộng.

**Các bước.**

- QUÉT-ĐẦY-ĐỦ($Y$, $q$, $K$):
  1. $H\leftarrow$ heap rỗng.
  2. Với $i=1,\ldots,N$: *đo:* $\delta\leftarrow d(q,y_i)$; *giữ:* gọi GIỮ-K-NHỎ-NHẤT($H$, $i$, $\delta$, $K$).
  3. *sắp kết quả:* lấy lần lượt các cặp khỏi $H$, đảo thứ tự, trả các chỉ số.
- GIỮ-K-NHỎ-NHẤT($H$, $i$, $\delta$, $K$):
  1. *chèn:* nếu $|H|<K$, chèn $(\delta,i)$ vào $H$ và trả *có*;
  2. *thay gốc:* ngược lại, nếu $(\delta,i)$ đứng trước gốc của $H$, thay gốc bằng $(\delta,i)$ và trả *có*;
  3. ngược lại, trả *không*.

**Dừng.** Vòng lặp *đo*, *giữ* chạy đúng $N$ lượt; *sắp kết quả* lấy $K$ cặp.

**Chi phí.** $N$ khoảng cách, tức $ND$ phép nhân cộng, cộng $O(N\log K)$ thao tác trên heap; bộ nhớ phụ $O(K)$.
:::

Trên năm điểm của Ví dụ 07.1 với $K=3$, các lượt của vòng lặp *đo*, *giữ* cho:

| $i$ | $\delta$ | Thao tác | $H$ sau lượt | Gốc |
|---|---|---|---|---|
| 1 | $2{,}5$ | chèn | $y_1$ | $y_1$ |
| 2 | $1{,}2$ | chèn | $y_1,y_2$ | $y_1$ |
| 3 | $3{,}0$ | chèn | $y_1,y_2,y_3$ | $y_3$ |
| 4 | $0{,}8$ | thay gốc $y_3$ | $y_1,y_2,y_4$ | $y_1$ |
| 5 | $1{,}7$ | thay gốc $y_1$ | $y_2,y_4,y_5$ | $y_5$ |

Bước *sắp kết quả* trả $y_4,y_2,y_5$, đúng $\mathcal N_3(q)$ sau năm phép đo.

**Cài đặt.** Mô-đun `heapq` của Python chỉ có heap nhỏ nhất, nên hàm lưu cặp $(-\delta,-i)$: phần tử nhỏ nhất của heap lưu là cặp $(\delta,i)$ lớn nhất. Chỉ số trong mã đếm từ 0. Gói thực hành `materials/lec-07/code/` chứa mọi hàm của chương cùng các phép kiểm trên các ví dụ có số.

```python fold
import heapq
import math


def giu_k_nho_nhat(H, i, delta, K):
    """GIỮ-K-NHỎ-NHẤT: H là heap cực đại theo cặp (delta, i), lưu dạng (-delta, -i).

    Giữ trong H tối đa K cặp nhỏ nhất đã gặp; trả True khi cặp (delta, i) được giữ.
    """
    if len(H) < K:                                   # chèn
        heapq.heappush(H, (-delta, -i))
        return True
    if (delta, i) < (-H[0][0], -H[0][1]):            # thay gốc
        heapq.heapreplace(H, (-delta, -i))
        return True
    return False


def quet_day_du(Y, q, K):
    """QUÉT-ĐẦY-ĐỦ: trả K cặp (khoảng cách, chỉ số) nhỏ nhất, sắp tăng dần."""
    H = []
    for i, y in enumerate(Y):
        giu_k_nho_nhat(H, i, math.dist(q, y), K)     # đo, giữ
    return sorted((-a, -b) for a, b in H)            # sắp kết quả
```

::: proposition Mệnh đề 07.3 (Tính đúng và chi phí của quét đầy đủ)
**Giả thiết.** $1\le K\le N$; mỗi $\delta$ được tính chính xác; các cặp so theo thứ tự từ điển.

**Kết luận.**

- (a) Thuật toán 07.2 trả đúng $\mathcal N_K(q)$, theo cặp $(d(q,y_i),i)$ tăng dần.
- (b) Trong mọi trường hợp, thuật toán tính đúng $N$ khoảng cách ($ND$ phép nhân cộng) và làm $O(N\log K)$ thao tác heap; bộ nhớ phụ là $O(K)$.
:::

::: proof
Bất biến: sau lượt $i$ của vòng lặp *đo*, *giữ*, $H$ gồm $\min(K,i)$ cặp nhỏ nhất trong $\{(\delta_1,1),\ldots,(\delta_i,i)\}$, với $\delta_t=d(q,y_t)$.

**Khởi tạo.** Trước lượt 1, $H$ rỗng: $\min(K,0)=0$ cặp.

**Duy trì.** Khi $i-1<K$, bước *chèn* thêm cặp mới, và $H$ gồm cả $i$ cặp. Khi $i-1\ge K$, $H$ gồm $K$ cặp nhỏ nhất của $i-1$ cặp đầu, và gốc là cặp lớn nhất trong chúng. Nếu $(\delta_i,i)$ đứng trước gốc, $K$ cặp nhỏ nhất của $i$ cặp đầu là cặp mới cùng $K-1$ cặp còn lại của $H$, đúng là kết quả của bước *thay gốc*. Nếu gốc đứng trước $(\delta_i,i)$, đã có $K$ cặp nhỏ hơn cặp mới, nên $H$ giữ nguyên là đúng. Hai cặp không bằng nhau vì chỉ số khác nhau.

**Kết thúc.** Sau lượt $N$, vì $K\le N$, $H$ gồm $K$ cặp nhỏ nhất của mọi cặp, tức $\mathcal N_K(q)$ (Định nghĩa 01.2). Heap cực đại trả các cặp theo thứ tự giảm dần, nên sau khi đảo, danh sách tăng dần. Chi phí: mỗi lượt một khoảng cách $D$ phép nhân cộng, một phép so với gốc và nhiều nhất một thao tác $O(\log K)$; số lượt không phụ thuộc dữ liệu. $\square$
:::

### 1.2 Bài toán ít phép đo

**Bài toán 1 (tìm gần đúng với ít phép đo).**

- **Đầu vào:** kho $Y\subset\mathbb R^D$ trong bộ nhớ trong, cùng một chỉ mục dựng trước; khoảng cách Euclid $d$; truy vấn $q$; số $K\le N$.
- **Đầu ra:** tối đa $K$ chỉ số, với độ thu hồi trung bình cao trên một tập truy vấn.
- **Giới hạn tài nguyên:** thời gian mỗi truy vấn, nên số véc-tơ được đo $n_c$ nhỏ hơn nhiều so với $N$.

::: example Ví dụ 07.3 (Ngân sách 10 ms cho kho mười tỷ véc-tơ)
**Dữ kiện.** $N=10^{10}$, $D=3072$; tốc độ $10^{12}$ phép tính/s; ngân sách 10 ms.

**Số phép tính.** $10^{12}\cdot0{,}01=10^{10}$ phép tính mỗi truy vấn.

**Số véc-tơ đo được.** Mỗi khoảng cách đúng cần $3072$ phép nhân cộng, nên
$$
n_c\le\frac{10^{10}}{3072}\approx3{,}26\cdot10^6,
$$
tức $0{,}033\%$ của kho. Chỉ mục phải chọn ra vài triệu véc-tơ đáng đo trong mười tỷ véc-tơ.
:::

**Ứng dụng.** Các hệ thống sau giải bài toán 1 bằng một đồ thị nối mỗi véc-tơ với vài véc-tơ gần nó; truy vấn chỉ đo các véc-tơ gặp trên đường đi.

| Hệ thống | Vai trò của chỉ mục đồ thị | Nguồn |
|---|---|---|
| Faiss, lớp `IndexHNSWFlat` | đồ thị phân tầng, véc-tơ gốc lưu nguyên; tham số `M` (số láng giềng $M$), `efConstruction` và `efSearch` (độ sâu duyệt khi thêm và khi tìm, tức bề rộng chùm $ef_c$ và $ef$) | Faiss wiki, "Faiss indexes" |
| hnswlib | đồ thị phân tầng viết bằng C++, có giao diện Python; chèn tăng dần; `ef` (bề rộng chùm $ef$) đổi thời gian lấy độ chính xác | hnswlib, README |
| pgvector (PostgreSQL) | mặc định tìm đúng; chỉ mục HNSW đổi một phần độ thu hồi lấy tốc độ, với `m` (là $M$) mặc định 16, `ef_construction` (là $ef_c$) 64, `hnsw.ef_search` (là $ef$) 40 | pgvector, README |

### 1.3 Bài toán ít byte

**Bài toán 2 (tìm gần đúng trong ngân sách bộ nhớ).**

- **Đầu vào:** như bài toán 1, thêm ngân sách $S$ byte cho chỉ mục trong bộ nhớ trong, với $S$ nhỏ hơn nhiều so với $4ND$; véc-tơ gốc, nếu giữ, chỉ nằm ở bộ nhớ ngoài.
- **Đầu ra:** như bài toán 1.
- **Giới hạn tài nguyên:** $S/N$ byte cho mỗi véc-tơ; thời gian mỗi truy vấn. Khoảng cách chỉ tính được từ dạng nén của véc-tơ.

::: example Ví dụ 07.4 (Sáu terabyte cho kho mười tỷ véc-tơ)
**Dữ kiện.** $N=10^{10}$, $D=3072$, số thực 4 byte; $S=6$ TB.

**Byte mỗi véc-tơ.** $S/N=6\cdot10^{12}/10^{10}=600$ byte, trong khi véc-tơ gốc chiếm $4D=12\,288$ byte.

**Hệ số nén.** Mỗi véc-tơ phải nén ít nhất $12\,288/600=20{,}48$ lần.
:::

**Ứng dụng.** Các hệ thống sau giải bài toán 2 bằng cách thay mỗi véc-tơ bằng một mã vài byte tới vài trăm byte và ước lượng khoảng cách từ mã.

| Hệ thống | Vai trò của mã nén | Nguồn |
|---|---|---|
| Faiss, lớp `IndexPQ` | mã $\lceil m\cdot\mathit{nbits}/8\rceil$ byte mỗi véc-tơ, với `M` là số đoạn $m$ và `nbits` số bit mỗi mã con; số chiều phải chia hết cho `M`; so sánh khoảng cách trên miền nén | Faiss wiki, "Faiss indexes" |
| Faiss, lớp `IndexIVFPQ` | tệp đảo `nlist` ô, mở `nprobe` danh sách; mỗi phần tử là mã nén kèm mã định danh; khoảng cách trả về là xấp xỉ | Faiss wiki, "Faiss indexes", "Lower memory footprint" |
| Milvus, chỉ mục `IVF_PQ` | chia kho thành `nlist` cụm quanh các tâm học từ dữ liệu, mở `nprobe` cụm; mỗi véc-tơ còn $m\cdot\mathit{nbits}$ bit, với `m` là số đoạn $m$, thay cho $32D$ bit | Milvus, "IVF_PQ" |

::: exercise Bài tập 07.1 (Thời gian quét đầy đủ trên máy nhanh hơn)
Kho có $N=10^{10}$ véc-tơ, $D=3072$; máy mới có tốc độ $10^{13}$ phép tính/s.

- (a) Tính thời gian quét đầy đủ một truy vấn và số lần nó vượt ngân sách 10 ms.
- (b) Tính số véc-tơ $n_c$ lớn nhất đo được bằng khoảng cách đúng trong 10 ms.
:::

::: hint
Một khoảng cách đúng tốn $D$ phép nhân cộng; trong 10 ms máy làm $10^{13}\cdot0{,}01$ phép tính.
:::

::: solution
**Câu (a).** $ND=3{,}072\cdot10^{13}$ phép nhân cộng, tức $3{,}072$ s, gấp $3{,}072/0{,}01=307{,}2$ lần ngân sách.

**Câu (b).** $n_cD\le10^{11}$ cho $n_c\le10^{11}/3072\approx3{,}26\cdot10^7$, khoảng $0{,}33\%$ kho.

**Kiểm tra lại.** So với tốc độ $10^{12}$: $30{,}72/10=3{,}072$ s và $3{,}26\cdot10^6\cdot10=3{,}26\cdot10^7$.
:::

::: exercise Bài tập 07.2 (Độ thu hồi của một truy vấn và của một tập truy vấn)
- (a) Tập đúng của một truy vấn là $\mathcal N_5(q)=\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e\}$; chỉ mục trả $\{\mathrm a,\mathrm c,\mathrm f,\mathrm g,\mathrm h\}$. Tính $\operatorname{recall@}5(q)$.
- (b) Trên 10 truy vấn với $K=10$, chín truy vấn tìm đủ 10 hàng xóm, một truy vấn không tìm được hàng xóm nào. Tính $\overline{\operatorname{recall@}10}$ và tỷ lệ truy vấn tìm đủ.
:::

::: hint
Độ thu hồi trung bình là trung bình cộng của mười giá trị.
:::

::: solution
**Câu (a).** Giao là $\{\mathrm a,\mathrm c\}$, nên $\operatorname{recall@}5(q)=2/5$.

**Câu (b).** $\overline{\operatorname{recall@}10}=(9\cdot1+0)/10=0{,}9$; tỷ lệ truy vấn tìm đủ là $9/10=0{,}9$.

**Kiểm tra lại.** Nếu mỗi truy vấn tìm lại 9 trong 10 hàng xóm, trung bình vẫn là $0{,}9$ còn tỷ lệ có độ thu hồi 1 là 0.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 07.3, vì sao cặp mới không bao giờ bằng gốc của $H$? Điều gì hỏng nếu bước *thay gốc* chỉ so khoảng cách bằng "$\le$"?
2. Một chỉ mục trả đúng ba chỉ số của $\mathcal N_3(q)$ nhưng theo thứ tự $y_5,y_4,y_2$. Tính độ thu hồi tại 3 và giải thích vì sao thứ tự không làm đổi giá trị này.

::: solution Lời giải câu hỏi tự kiểm tra
1. Cặp mới mang chỉ số $i$ chưa có trong $H$, nên khác mọi cặp của $H$. Với "$\le$", $K=1$ và $\delta_1=\delta_2$, điểm $y_2$ thay $y_1$ và thuật toán trả $\{2\}$, trong khi quy tắc phá hòa của Định nghĩa 01.2 cho $\mathcal N_1(q)=\{1\}$.
2. Định nghĩa 01.17 chỉ đếm phần giao của hai tập, không xét vị trí, nên độ thu hồi bằng $3/3=1$.
:::

Quét đầy đủ trả đúng $\mathcal N_K(q)$, nhưng trên kho mười tỷ véc-tơ nó cần $30{,}72$ s và $122{,}88$ TB, trong khi 10 ms chỉ đủ đo $3{,}26\cdot10^6$ véc-tơ và 6 TB chỉ cho 600 byte mỗi véc-tơ.

<!-- note-topic-id: lec-07-topic-02 -->
## 2. Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận

Nếu chỉ mục của Ví dụ 07.2 đã đo $V=\{y_1,y_3,y_4,y_5\}$ và trả ba điểm gần nhất trong $V$, thì $y_2$ thiếu vì không được đo.

### 2.1 Chỉ điểm đã đo mới được trả

::: proposition Mệnh đề 07.4 (Độ thu hồi bị chặn bởi tập đã đo)
**Giả thiết.** Một chỉ mục đo khoảng cách đúng $d(q,y)$ cho mọi $y$ thuộc một tập $V\subseteq Y$, với $n_c=|V|$, rồi trả $\widehat{\mathcal N}_K(q)$ gồm $\min(K,n_c)$ điểm của $V$ đứng đầu theo cặp (khoảng cách, chỉ số).

**Kết luận.**

- (a) Chỉ mục tốn ít nhất $n_cD$ phép nhân cộng.
- (b) $\widehat{\mathcal N}_K(q)\cap\mathcal N_K(q)=V\cap\mathcal N_K(q)$; do đó $\operatorname{recall@}K(q)=|V\cap\mathcal N_K(q)|/K$.
:::

::: proof
(a) Mỗi khoảng cách đúng tốn $D$ phép nhân cộng.

(b) Vế trái nằm trong vế phải vì $\widehat{\mathcal N}_K(q)\subseteq V$. Ngược lại, lấy $y\in V\cap\mathcal N_K(q)$. Vì $y\in\mathcal N_K(q)$, nhiều nhất $K-1$ điểm của $Y$ đứng trước $y$; $V\subseteq Y$ nên cũng nhiều nhất $K-1$ điểm của $V$ đứng trước $y$. Vậy $y$ thuộc $\min(K,n_c)$ điểm đầu của $V$, tức $y\in\widehat{\mathcal N}_K(q)$. $\square$
:::

Với $V=\{y_1,y_3,y_4,y_5\}$ và $\mathcal N_3(q)=\{4,2,5\}$ của Ví dụ 07.1, giao $V\cap\mathcal N_3(q)=\{4,5\}$ cho độ thu hồi $2/3$, đúng như Ví dụ 07.2. Một chỉ mục cho bài toán 1 vì vậy cần chọn $V$ nhỏ mà chứa phần lớn $\mathcal N_K(q)$.

### 2.2 Đồ thị lân cận và đi tham lam

Theo bất đẳng thức tam giác, $d(q,u)\le d(q,v)+d(v,u)$, nên một điểm $u$ gần một điểm $v$ gần $q$ cũng gần $q$. Nếu mỗi véc-tơ được nối sẵn với vài véc-tơ gần nó, ta có thể đi dần từ một điểm bất kỳ về phía $q$, mỗi bước chỉ đo các điểm nối với điểm đang đứng.

::: definition Định nghĩa 07.5 (Đồ thị lân cận)
Một **đồ thị lân cận** (proximity graph) trên kho $Y$ là đồ thị $G$ có tập đỉnh $Y$; danh sách kề $G[v]$ của đỉnh $v$ gồm các **láng giềng** của $v$, có tối đa $\Delta$ phần tử. Đồ thị được dựng một lần trước khi có truy vấn. Lưu véc-tơ gốc và danh sách kề, mỗi mã định danh $s_{id}$ byte, tốn tối đa
$$
N\,(4D+s_{id}\,\Delta)\ \text{byte}.
$$
**Tập điểm vào** (entry points) $ep$ là tập đỉnh nơi truy vấn bắt đầu; mỗi phần tử của nó là một **điểm vào**.
:::

![Đồ thị bảy đỉnh e:9, a:7, b:5, s:8, t:4, u:2, z:1; cạnh e–a, a–b, e–s, s–t, t–u, u–z.](img/lec-07/do-thi-vi-du.svg)

::: example Ví dụ 07.5 (Đi tham lam trên đồ thị bảy đỉnh)
**Dữ kiện.** Đồ thị vô hướng có bảy đỉnh với khoảng cách tới $q$: $\mathrm e{:}9$, $\mathrm a{:}7$, $\mathrm b{:}5$, $\mathrm s{:}8$, $\mathrm t{:}4$, $\mathrm u{:}2$, $\mathrm z{:}1$; cạnh $\mathrm e$–$\mathrm a$, $\mathrm a$–$\mathrm b$, $\mathrm e$–$\mathrm s$, $\mathrm s$–$\mathrm t$, $\mathrm t$–$\mathrm u$, $\mathrm u$–$\mathrm z$; điểm vào $\mathrm e$. Mỗi bước đo mọi láng giềng chưa đo của đỉnh đang đứng và chuyển tới láng giềng gần $q$ nhất nếu nó gần hơn đỉnh đang đứng.

**Lần chuyển 1.** Đứng ở $\mathrm e{:}9$; đo $\mathrm a{:}7$ và $\mathrm s{:}8$; chuyển tới $\mathrm a$. Đã đo 3 đỉnh.

**Lần chuyển 2.** Đứng ở $\mathrm a{:}7$; đo $\mathrm b{:}5$; chuyển tới $\mathrm b$. Đã đo 4 đỉnh.

**Lần dừng.** Đứng ở $\mathrm b{:}5$; láng giềng duy nhất $\mathrm a{:}7$ xa hơn; trả $\mathrm b$.

**Kết quả.** Bốn phép đo cho $\mathrm b$ với khoảng cách 5, trong khi $\mathrm z{:}1$ là đỉnh gần $q$ nhất.
:::

Ở lần chuyển 1, $\mathrm s{:}8$ thua $\mathrm a{:}7$ và bị bỏ, dù đường tới $\mathrm z$ đi qua $\mathrm s$. Điểm dừng $\mathrm b$ gần $q$ hơn mọi láng giềng của nó mà không gần $q$ nhất.

::: definition Định nghĩa 07.6 (Cực tiểu cục bộ)
Cho đồ thị $G$ trên $Y$ và truy vấn $q$; viết $u\prec v$ khi cặp $(d(q,u),u)$ đứng trước cặp $(d(q,v),v)$ theo thứ tự từ điển. Viết $u\preceq v$ khi $u\prec v$ hoặc $u=v$. Đỉnh $v$ là **cực tiểu cục bộ** (local minimum) của $q$ trên $G$ nếu không có láng giềng $u\in G[v]$ với $u\prec v$.
:::

Hàng xóm gần nhất của $q$ luôn thỏa Định nghĩa 07.6; trong Ví dụ 07.5, $\mathrm b$ cũng thỏa mà không phải hàng xóm gần nhất.

![Đi tham lam từ e qua a tới cực tiểu cục bộ b, bỏ nhánh e, s, t, u, z dẫn tới đỉnh gần q nhất.](img/lec-07/cuc-tieu-cuc-bo.svg)

::: proposition Mệnh đề 07.7 (Đi tham lam dừng ở một cực tiểu cục bộ)
**Giả thiết.** $G$ là đồ thị lân cận trên $N$ đỉnh; đi tham lam như Ví dụ 07.5, chuyển tới láng giềng đứng đầu theo $\prec$ khi láng giềng đó đứng trước đỉnh đang đứng.

**Kết luận.** Đi tham lam dừng sau nhiều nhất $N-1$ lần chuyển, tại một cực tiểu cục bộ của $q$.
:::

::: proof
Mỗi lần chuyển đi tới một đỉnh đứng trước đỉnh cũ theo $\prec$, một thứ tự toàn phần chặt; dãy đỉnh đi qua giảm ngặt nên không đỉnh nào lặp lại. Có $N$ đỉnh, nên có nhiều nhất $N-1$ lần chuyển. Thủ tục dừng đúng khi đỉnh đang đứng thỏa Định nghĩa 07.6. $\square$
:::

### 2.3 Tìm kiếm chùm

Đi tham lam chỉ nhớ một đỉnh. Tìm kiếm chùm giữ trong tập $W$ tối đa $ef$ đỉnh tốt nhất đã đo. Tập ứng viên $C$ gồm các điểm vào và các đỉnh đã vào $W$, chưa được mở rộng. Thủ tục dừng khi ứng viên tốt nhất còn lại đã xa $q$ hơn đỉnh xa nhất của $W$. Với $ef=3$, đỉnh $\mathrm s{:}8$ của Ví dụ 07.5 vẫn nằm trong $W$ sau lượt đầu, nên đường qua $\mathrm s$ còn được mở.

::: algorithm Thuật toán 07.8 (Tìm kiếm chùm trên một tầng: TÌM-TRÊN-TẦNG)
**Đầu vào.** Truy vấn $q$; tập điểm vào $ep\ne\varnothing$; bề rộng chùm $ef\ge1$; đồ thị $G$ cho bằng danh sách kề.

**Đầu ra.** Tập $W$ gồm $\min(ef,|V|)$ đỉnh đứng đầu theo $\prec$ trong tập $V$ các đỉnh đã đo, kèm khoảng cách tới $q$, sắp tăng dần.

**Giả thiết.** Thứ tự $\prec$ như Định nghĩa 07.6; $C$ là cấu trúc heap nhỏ nhất theo $\prec$; $W$ là heap cực đại theo $\prec$ và $f$ là gốc của nó, đỉnh xa $q$ nhất trong $W$.

**Các bước.**

- TÌM-TRÊN-TẦNG($q$, $ep$, $ef$, $G$):
  1. *khởi tạo:* $V\leftarrow ep$; $C\leftarrow ep$; $W\leftarrow\varnothing$; với mỗi $v\in ep$, đo $d(q,v)$ và gọi GIỮ-K-NHỎ-NHẤT($W$, $v$, $d(q,v)$, $ef$).
  2. Lặp khi $C\ne\varnothing$:
     1. *lấy ứng viên:* lấy khỏi $C$ đỉnh $g$ đứng đầu theo $\prec$;
     2. *kiểm dừng:* nếu $f\prec g$, thoát vòng lặp;
     3. *mở rộng:* với mỗi $y\in G[g]$ chưa thuộc $V$: thêm $y$ vào $V$, đo $d(q,y)$; nếu GIỮ-K-NHỎ-NHẤT($W$, $y$, $d(q,y)$, $ef$) trả *có*, thêm $y$ vào $C$.
  3. *trả kết quả:* trả các đỉnh của $W$, sắp tăng dần theo $\prec$.

**Dừng.** Mỗi đỉnh vào $V$ một lần và vào $C$ nhiều nhất một lần, nên vòng lặp có nhiều nhất $|V|\le N$ lượt.

**Trường hợp biên.** Khi $ef\ge$ tổng số đỉnh đi tới được từ $ep$, mọi đỉnh này được đo. Đỉnh không đi tới được từ $ep$ không bao giờ được đo. Hai đỉnh cùng khoảng cách được phân biệt bằng chỉ số.

**Chi phí.** $|V|\,D$ phép nhân cộng cho $|V|$ khoảng cách và $O(|V|\log|V|)$ thao tác heap; với $ep$ một đỉnh, lượt đầu không dừng, nên $|V|\ge1+|G[ep]|$; trường hợp xấu nhất $|V|$ bằng số đỉnh đi tới được từ $ep$.
:::

Bước *mở rộng* đưa mọi đỉnh mới vào $V$ nhưng chỉ đưa vào $C$ đỉnh lọt vào $W$. Bước *kiểm dừng* dừng khi ứng viên tốt nhất $g$ của $C$ đứng sau $f$, tức mọi ứng viên còn lại đều xa $q$ hơn mọi đỉnh của $W$; đỉnh chưa đo vẫn có thể gần $q$ hơn.

::: example Ví dụ 07.6 (Tìm kiếm chùm với $ef=3$ trên đồ thị bảy đỉnh)
**Dữ kiện.** Đồ thị và điểm vào $ep=\{\mathrm e\}$ của Ví dụ 07.5; $ef=3$. Ban đầu $V=C=W=\{\mathrm e\}$.

**Vết chạy.** Mỗi hàng là một lượt; $f$ là gốc của $W$ lúc *kiểm dừng*.

| Lượt | $g$ | $f$ | Đỉnh mới đo | $C$ sau lượt | $W$ sau lượt |
|---|---|---|---|---|---|
| 1 | $\mathrm e{:}9$ | $\mathrm e{:}9$ | $\mathrm a{:}7$, $\mathrm s{:}8$ | $\mathrm a,\mathrm s$ | $\mathrm a,\mathrm s,\mathrm e$ |
| 2 | $\mathrm a{:}7$ | $\mathrm e{:}9$ | $\mathrm b{:}5$ thay $\mathrm e$ | $\mathrm b,\mathrm s$ | $\mathrm b,\mathrm a,\mathrm s$ |
| 3 | $\mathrm b{:}5$ | $\mathrm s{:}8$ | không có | $\mathrm s$ | $\mathrm b,\mathrm a,\mathrm s$ |
| 4 | $\mathrm s{:}8$ | $\mathrm s{:}8$ | $\mathrm t{:}4$ thay $\mathrm s$ | $\mathrm t$ | $\mathrm t,\mathrm b,\mathrm a$ |
| 5 | $\mathrm t{:}4$ | $\mathrm a{:}7$ | $\mathrm u{:}2$ thay $\mathrm a$ | $\mathrm u$ | $\mathrm u,\mathrm t,\mathrm b$ |
| 6 | $\mathrm u{:}2$ | $\mathrm b{:}5$ | $\mathrm z{:}1$ thay $\mathrm b$ | $\mathrm z$ | $\mathrm z,\mathrm u,\mathrm t$ |
| 7 | $\mathrm z{:}1$ | $\mathrm t{:}4$ | không có | rỗng | $\mathrm z,\mathrm u,\mathrm t$ |

**Kết quả.** $W=\{\mathrm z,\mathrm u,\mathrm t\}$ sau $|V|=7$ phép đo. Ở lượt 4, $\mathrm s=f$ nên $f\prec\mathrm s$ sai và $\mathrm s$ được mở rộng.
:::

Sau lượt 3, $C=\{\mathrm s\}$ nằm trong $W=\{\mathrm b,\mathrm a,\mathrm s\}$, còn $\mathrm e$ đã đo nhưng bị đẩy khỏi $W$; đỉnh $\mathrm s$ còn trong $C$ nên lượt 4 mở rộng nó.

![Sau lượt 3 với ef bằng 3: V gồm e, a, b, s; W gồm b, a, s; C gồm s.](img/lec-07/note-tim-tren-tang-trang-thai.svg)

![Với ef bằng 3, s còn trong chùm nên thuật toán mở s rồi đi qua t, u tới z.](img/lec-07/do-thi-chum.svg)

Nhánh $\mathrm s,\mathrm t,\mathrm u,\mathrm z$ mà đi tham lam bỏ ở lần chuyển 1 được mở nhờ $\mathrm s$ còn trong chùm.

**Cài đặt.** Hàm dưới dùng `giu_k_nho_nhat` của Mục 1 cho $W$ và `heapq` cho $C$; đỉnh là số nguyên, `kc(q, v)` trả khoảng cách từ $q$ tới đỉnh $v$. Ba dòng cuối tái hiện Ví dụ 07.6, đánh số $\mathrm e,\mathrm a,\mathrm b,\mathrm s,\mathrm t,\mathrm u,\mathrm z$ là $0,\ldots,6$.

```python fold
def tim_tren_tang(q, ep, ef, G, kc):
    """TÌM-TRÊN-TẦNG: tìm kiếm chùm bề rộng ef trên đồ thị G từ danh sách điểm vào ep.

    G[v] là danh sách láng giềng của đỉnh v; kc(q, v) là khoảng cách từ q tới v.
    Trả W: các cặp (khoảng cách, đỉnh) sắp tăng dần.
    """
    V = set(ep)                                      # tập đã đo
    C = [(kc(q, v), v) for v in ep]                  # ứng viên: heap nhỏ nhất
    heapq.heapify(C)
    W = []                                           # kết quả: heap cực đại
    for dv, v in C:
        giu_k_nho_nhat(W, v, dv, ef)
    while C:
        dg, g = heapq.heappop(C)                     # lấy ứng viên
        if (-W[0][0], -W[0][1]) < (dg, g):           # kiểm dừng: f đứng trước g
            break
        for y in G[g]:                               # mở rộng
            if y not in V:
                V.add(y)
                dy = kc(q, y)
                if giu_k_nho_nhat(W, y, dy, ef):
                    heapq.heappush(C, (dy, y))
    return sorted((-a, -b) for a, b in W)


G7 = {0: [1, 3], 1: [0, 2], 2: [1], 3: [0, 4], 4: [3, 5], 5: [4, 6], 6: [5]}
d7 = {0: 9, 1: 7, 2: 5, 3: 8, 4: 4, 5: 2, 6: 1}
print(tim_tren_tang(None, [0], 3, G7, lambda q, v: d7[v]))   # [(1, 6), (2, 5), (4, 4)]
```

### 2.4 Điều tìm kiếm chùm bảo đảm

::: proposition Mệnh đề 07.9 (Tính đúng và chi phí của tìm kiếm chùm)
**Giả thiết.** $G$ hữu hạn; $ef\ge1$; khoảng cách đo chính xác; thứ tự $\prec$ như Định nghĩa 07.6.

**Kết luận.**

- (a) Thuật toán 07.8 dừng và trả $W$ gồm $\min(ef,|V|)$ đỉnh đứng đầu theo $\prec$ trong $V$.
- (b) Khi dừng, mọi đỉnh của $W$ đã được mở rộng; do đó mọi láng giềng của chúng thuộc $V$.
- (c) Số phép đo bằng $|V|$.
:::

::: proof
**Khởi tạo.** Sau bước *khởi tạo*, $V=ep$ và mỗi đỉnh của $V$ đã qua GIỮ-K-NHỎ-NHẤT đúng một lần; theo chứng minh Mệnh đề 07.3, $W$ gồm $\min(ef,|V|)$ đỉnh đứng đầu của $V$.

**Duy trì.** Bước *mở rộng* thêm $y$ vào $V$ và gọi GIỮ-K-NHỎ-NHẤT trên $y$ đúng một lần, nên bất biến của Mệnh đề 07.3 vẫn đúng với tập $V$ mới. Một đỉnh vào $C$ chỉ khi nó vừa vào $V$ hoặc thuộc $ep$, nên vào $C$ nhiều nhất một lần; mỗi lượt lấy một đỉnh khỏi $C$, nên vòng lặp kết thúc.

**Kết thúc.** (a) suy từ bất biến. Với (b), lấy $w\in W$ lúc dừng. Một đỉnh chỉ có thể vào $W$ ngay lúc được đo, và đã rời $W$ thì không quay lại; vậy $w$ đã vào $W$ lúc được đo và do đó đã vào $C$. Nếu $w$ còn trong $C$ thì vòng lặp dừng ở bước *kiểm dừng* với $g$ đứng đầu $C$; khi đó $g\preceq w\preceq f\prec g$, mâu thuẫn. Vậy $w$ đã bị lấy khỏi $C$; nó không phải đỉnh $g$ của lượt dừng vì $f\prec g$ cho $g\notin W$; nên $w$ đã qua bước *mở rộng*, và mọi láng giềng của nó thuộc $V$. (c) Mỗi phép đo ứng với một đỉnh vừa vào $V$. $\square$
:::

Khi trả $K\le ef$ đỉnh đầu của $W$, Mệnh đề 07.9 (a) và Mệnh đề 07.4 cho $\operatorname{recall@}K(q)=|V\cap\mathcal N_K(q)|/K$.

::: corollary Hệ quả 07.10 (Tìm kiếm chùm với $ef=1$ là đi tham lam)
**Giả thiết.** Như Mệnh đề 07.9.

**Kết luận.** Đỉnh đầu của $W$ là cực tiểu cục bộ; với $ef=1$ và $ep$ gồm một đỉnh, Thuật toán 07.8 đo đúng các đỉnh mà đi tham lam đo và trả đúng đỉnh dừng của nó.
:::

::: proof
Đỉnh đầu $w_1$ đứng đầu $V$ theo (a) và mọi láng giềng của nó thuộc $V$ theo (b), nên không láng giềng nào đứng trước nó. Với $ef=1$ và $ep=\{v_0\}$, $W=\{w^*\}$ với $w^*$ là đỉnh tốt nhất đã đo. Một đỉnh vào $C$ đúng lúc nó trở thành $w^*$, nên $w^*$ chưa mở rộng luôn đứng đầu $C$. Lấy ra $g=w^*$ thì thuật toán đo mọi láng giềng chưa đo của $w^*$ và chuyển $w^*$ sang láng giềng tốt nhất nếu láng giềng đó đứng trước $w^*$, đúng một bước đi tham lam. Lấy ra $g\ne w^*$ thì $w^*\prec g$ và thuật toán dừng, đúng lúc đi tham lam dừng. $\square$
:::

::: example Ví dụ 07.7 (Bề rộng $ef=2$ dừng sớm)
**Dữ kiện.** Đồ thị bảy đỉnh của Ví dụ 07.6, $ep=\{\mathrm e\}$, $ef=2$.

**Lượt 1.** $g=\mathrm e{:}9=f$; đo $\mathrm a{:}7$, rồi $\mathrm s{:}8$ thay $\mathrm e$; $W=\{\mathrm a,\mathrm s\}$, $C=\{\mathrm a,\mathrm s\}$.

**Lượt 2.** $g=\mathrm a{:}7$, $f=\mathrm s{:}8$; đo $\mathrm b{:}5$ thay $\mathrm s$; $W=\{\mathrm b,\mathrm a\}$, $C=\{\mathrm b,\mathrm s\}$.

**Lượt 3.** $g=\mathrm b{:}5$, $f=\mathrm a{:}7$; không có đỉnh mới.

**Lượt 4.** $g=\mathrm s{:}8$, $f=\mathrm a{:}7\prec\mathrm s$; dừng.

**Kết quả.** $W=\{\mathrm b,\mathrm a\}$ sau 4 phép đo; $\mathrm s$ có mặt trong $C$ nhưng bị chặn ở bước *kiểm dừng*, nên $\mathrm t,\mathrm u,\mathrm z$ không được đo.
:::

![Với ef bằng 2, thuật toán dừng sau khi đo e, a, s, b; t, u, z chưa được đo.](img/lec-07/note-do-thi-ef2.svg)

Trên cùng đồ thị, $ef=1$ và $ef=2$ cho 4 phép đo, $ef=3$ cho 7 phép đo và tìm được $\mathrm z$.

::: remark Nhận xét 07.11 (Trong thực hành)
Hai thư viện của Mục 1 đặt $ef$ lúc truy vấn. Tài liệu hnswlib yêu cầu $ef$ không nhỏ hơn $K$, khớp Mệnh đề 07.9 (a): $W$ có tối đa $ef$ đỉnh. Tài liệu pgvector cho `hnsw.ef_search` mặc định 40 và ghi rằng giá trị lớn hơn cho độ thu hồi cao hơn, đổi lại truy vấn chậm hơn (hnswlib, `ALGO_PARAMS.md`; pgvector, README).
:::

::: exercise Bài tập 07.3 (Đi tham lam từ $\mathrm s$)
Trên đồ thị bảy đỉnh của Ví dụ 07.5, chạy Thuật toán 07.8 với $ep=\{\mathrm s\}$ và $ef=1$. Ghi đỉnh trả về và số phép đo.
:::

::: hint
Lượt đầu đo $\mathrm e{:}9$ và $\mathrm t{:}4$; chỉ đỉnh thay được đỉnh tốt nhất mới vào $C$.
:::

::: solution
**Lượt 1.** $g=\mathrm s{:}8$; đo $\mathrm e{:}9$ (không giữ), $\mathrm t{:}4$ (thay $\mathrm s$); $C=\{\mathrm t\}$.

**Lượt 2.** $g=\mathrm t$; đo $\mathrm u{:}2$, thay $\mathrm t$.

**Lượt 3.** $g=\mathrm u$; đo $\mathrm z{:}1$, thay $\mathrm u$.

**Lượt 4.** $g=\mathrm z$; không có đỉnh mới; $C$ rỗng.

**Kết quả.** Trả $\mathrm z$ sau 5 phép đo ($\mathrm s,\mathrm e,\mathrm t,\mathrm u,\mathrm z$).

**Kiểm tra lại.** $\mathrm z$ có khoảng cách nhỏ nhất trong bảy đỉnh, nên là cực tiểu cục bộ, đúng Hệ quả 07.10; kết quả phụ thuộc điểm vào vì từ $\mathrm e$ cùng thủ tục dừng ở $\mathrm b$.
:::

::: exercise Bài tập 07.4 (Thứ tự duyệt láng giềng)
Đồ thị vô hướng có bốn đỉnh $\mathrm u{:}8$, $\mathrm v{:}6$, $\mathrm w{:}9$, $\mathrm z{:}2$ và cạnh $\mathrm u$–$\mathrm v$, $\mathrm u$–$\mathrm w$, $\mathrm w$–$\mathrm z$; $ep=\{\mathrm u\}$.

- (a) Chạy Thuật toán 07.8 với $ef=2$ khi $G[\mathrm u]=(\mathrm v,\mathrm w)$, rồi khi $G[\mathrm u]=(\mathrm w,\mathrm v)$. Ghi $W$ và $V$.
- (b) Chạy với $ef=3$ và $G[\mathrm u]=(\mathrm v,\mathrm w)$.
:::

::: hint
Với thứ tự $(\mathrm w,\mathrm v)$, $\mathrm w$ vào $C$ trước khi $\mathrm v$ đẩy nó khỏi $W$.
:::

::: solution
**Câu (a), thứ tự $(\mathrm v,\mathrm w)$.** Lượt 1: $\mathrm v{:}6$ vào $W$ và $C$; $\mathrm w{:}9$ không đứng trước $f=\mathrm u{:}8$, không được giữ. Lượt 2: láng giềng duy nhất của $\mathrm v$ đã đo; $C$ rỗng. $W=\{\mathrm v,\mathrm u\}$, $V=\{\mathrm u,\mathrm v,\mathrm w\}$.

**Câu (a), thứ tự $(\mathrm w,\mathrm v)$.** Lượt 1: $\mathrm w{:}9$ vào $W$ và $C$; $\mathrm v{:}6$ thay $\mathrm w$, vào $C$. Lượt 2: $\mathrm v$ không thêm đỉnh. Lượt 3: $g=\mathrm w{:}9$, $f=\mathrm u{:}8\prec\mathrm w$; dừng. $W=\{\mathrm v,\mathrm u\}$, $V=\{\mathrm u,\mathrm v,\mathrm w\}$.

**Câu (b).** Lượt 1: $W=\{\mathrm v,\mathrm u,\mathrm w\}$, $C=\{\mathrm v,\mathrm w\}$. Lượt 2: $\mathrm v$ không thêm đỉnh. Lượt 3: $g=\mathrm w=f$, không dừng; đo $\mathrm z{:}2$, thay $\mathrm w$. Lượt 4: $\mathrm z$ không thêm đỉnh. $W=\{\mathrm z,\mathrm v,\mathrm u\}$ sau 4 phép đo.

**Kiểm tra lại.** Với $ef=2$, cả hai thứ tự cho cùng $W$ và $V$; $\mathrm z{:}2$ không được đo vì $\mathrm w$ không được mở rộng; đỉnh đầu $\mathrm v{:}6$ gần $q$ hơn láng giềng duy nhất $\mathrm u{:}8$, đúng Hệ quả 07.10.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 07.9 (b), vì sao một đỉnh có mặt trong $W$ lúc dừng chắc chắn đã từng vào $C$?
2. Trên đồ thị bảy đỉnh, tìm giá trị $ef$ nhỏ nhất để Thuật toán 07.8 từ $\mathrm e$ trả $\mathrm z$, và nêu số phép đo.

::: solution Lời giải câu hỏi tự kiểm tra
1. Đỉnh rời $W$ không quay lại, nên đỉnh $w$ thuộc $W$ lúc dừng đã thuộc $W$ ngay khi được đo; bước *mở rộng* đưa vào $C$ đúng các đỉnh được giữ trong $W$ lúc đo.
2. $ef=1$ và $ef=2$ dừng ở $\mathrm b$ sau 4 phép đo (Hệ quả 07.10, Ví dụ 07.7); $ef=3$ trả $\mathrm z$ sau 7 phép đo (Ví dụ 07.6). Vậy $ef=3$.
:::

Tìm kiếm chùm trả đúng các đỉnh tốt nhất trong tập đã đo (Mệnh đề 07.9), nhưng tập này chỉ lớn dần theo cạnh. Trên mười hai điểm $s=0,a_1=1,\ldots,a_{11}=11$ của một đường thẳng, mỗi điểm chỉ nối với hai điểm kề, đi tham lam từ $s$ tới hàng xóm gần nhất của $q=6{,}4$ cần 6 bước; số bước tăng tuyến tính theo số điểm trên đường đi.

<!-- note-topic-id: lec-07-topic-03 -->
## 3. Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW)

Chúng ta cần rút đường đi từ $s$ tới $a_6$ xuống ít bước hơn mà mỗi điểm vẫn chỉ nối vài láng giềng.

### 3.1 Cạnh dài và các tầng

::: example Ví dụ 07.8 (Cạnh dài trên đường thẳng mười hai điểm)
**Dữ kiện.** Mười hai điểm $s=0$, $a_i=i$; truy vấn $q=6{,}4$, nên $d(q,a_6)=0{,}4$, $d(q,a_7)=0{,}6$, $d(q,a_5)=1{,}4$, $d(q,a_8)=1{,}6$, $d(q,a_4)=2{,}4$. Đồ thị có các cạnh nối điểm kề nhau, thêm ba cạnh dài $s$–$a_4$, $a_4$–$a_8$, $a_8$–$a_{11}$. Đi tham lam từ $s$.

**Lần chuyển 1.** Từ $s$ ($6{,}4$): láng giềng $a_1$ ($5{,}4$) và $a_4$ ($2{,}4$); chuyển tới $a_4$.

**Lần chuyển 2.** Từ $a_4$: láng giềng $a_3$ ($3{,}4$), $a_5$ ($1{,}4$), $a_8$ ($1{,}6$); chuyển tới $a_5$.

**Lần chuyển 3.** Từ $a_5$: chuyển tới $a_6$ ($0{,}4$). Từ $a_6$, cả $a_5$ và $a_7$ xa hơn; dừng.

**Kết quả.** 3 bước thay cho 6. Nếu chỉ thêm cạnh $a_4$–$a_8$, vẫn cần 6 bước $s,a_1,\ldots,a_6$: cạnh dài chỉ có ích khi đường đi chạm tới đầu của nó.
:::

![Mười hai điểm s, a1 đến a11 trên đường thẳng: chỉ cạnh ngắn cần 6 bước tới a6, thêm cạnh dài cần 3 bước.](img/lec-07/note-canh-dai-mot-chieu.svg)

Đồ thị phân tầng đặt cạnh dài vào các tầng thưa phía trên; mỗi tầng là một đồ thị lân cận trên một tập con thưa dần của kho. Truy vấn đi tham lam ở tầng thưa nhất, nơi một cạnh vượt xa, rồi xuống dần tầng dày hơn.

::: definition Định nghĩa 07.12 (Đồ thị thế giới nhỏ phân tầng)
Mỗi điểm $y\in Y$ mang một **tầng** $\ell(y)\in\{0,1,2,\ldots\}$; đặt $L=\max_y\ell(y)$ và $Y_h=\{y:\ell(y)\ge h\}$, nên
$$
Y=Y_0\supseteq Y_1\supseteq\cdots\supseteq Y_L\ne\varnothing .
$$
Một **đồ thị thế giới nhỏ phân tầng** (hierarchical navigable small world, HNSW) gồm các đồ thị lân cận $G_0,\ldots,G_L$, với $G_h$ có tập đỉnh $Y_h$, và một điểm vào $v_0\in Y_L$.
:::

### 3.2 Truy vấn trên đồ thị phân tầng

Ở mỗi tầng trên, chỉ cần một điểm gần $q$ để làm điểm vào cho tầng dưới, nên tầng trên dùng $ef=1$; tầng 0 chứa mọi điểm và dùng bề rộng $ef\ge K$.

::: algorithm Thuật toán 07.13 (Truy vấn đồ thị phân tầng: TÌM-HNSW)
**Đầu vào.** Truy vấn $q$; số $K$; bề rộng chùm $ef\ge K$; đồ thị phân tầng $G_0,\ldots,G_L$ với điểm vào $v_0\in Y_L$.

**Đầu ra.** $K$ đỉnh đầu theo $\prec$ của $W$ ở tầng 0.

**Giả thiết.** TÌM-TRÊN-TẦNG như Thuật toán 07.8.

**Các bước.**

- TÌM-HNSW($q$, $K$, $ef$):
  1. *khởi tạo:* $ep\leftarrow\{v_0\}$.
  2. *xuống tầng:* với $h=L,L-1,\ldots,1$: $ep\leftarrow\{$đỉnh đầu của TÌM-TRÊN-TẦNG($q$, $ep$, $1$, $G_h$)$\}$.
  3. *tìm ở tầng 0:* $W\leftarrow$ TÌM-TRÊN-TẦNG($q$, $ep$, $ef$, $G_0$).
  4. *trả kết quả:* trả $K$ đỉnh đầu của $W$.

**Dừng.** $L$ lời gọi ở bước *xuống tầng* và một lời gọi ở bước *tìm ở tầng 0*, mỗi lời gọi dừng theo Mệnh đề 07.9.

**Trường hợp biên.** Với $L=0$, thuật toán là TÌM-TRÊN-TẦNG trên $G_0$ từ $v_0$.

**Chi phí.** Tổng số phép đo của $L+1$ lời gọi; trường hợp xấu nhất, mỗi lời gọi đo mọi đỉnh đi tới được trong tầng của nó.
:::

::: example Ví dụ 07.9 (Truy vấn ba tầng trên đường thẳng)
**Dữ kiện.** Mười hai điểm $s=0$, $a_i=i$; $q=6{,}4$. Tầng 2: $Y_2=\{s,a_4,a_8\}$, cạnh $s$–$a_4$, $a_4$–$a_8$. Tầng 1: $Y_1=\{s,a_2,a_4,a_6,a_8,a_{10}\}$, cạnh nối hai điểm kề nhau trong $Y_1$. Tầng 0: mười hai điểm, cạnh nối hai điểm kề nhau trên đường thẳng. Điểm vào $s$; $K=3$, $ef=3$.

**Xuống tầng, tầng 2.** Từ $s$ ($6{,}4$) tới $a_4$ ($2{,}4$), rồi $a_8$ ($1{,}6$); láng giềng duy nhất của $a_8$ là $a_4$; dừng sau 2 bước, $ep=\{a_8\}$.

**Xuống tầng, tầng 1.** Từ $a_8$: $a_6$ ($0{,}4$) gần hơn $a_{10}$ ($3{,}6$); chuyển tới $a_6$; láng giềng $a_4$, $a_8$ xa hơn; dừng sau 1 bước, $ep=\{a_6\}$.

**Tìm ở tầng 0.** Lượt 1 mở $a_6$, đo $a_5$ ($1{,}4$) và $a_7$ ($0{,}6$); $W=\{a_6,a_7,a_5\}$. Lượt 2 mở $a_7$, đo $a_8$ ($1{,}6$), không giữ. Lượt 3 mở $a_5$ (bằng $f$), đo $a_4$ ($2{,}4$), không giữ. $C$ rỗng.

**Trả kết quả.** $W=\{a_6,a_7,a_5\}$ với khoảng cách $0{,}4$; $0{,}6$; $1{,}4$, đúng ba hàng xóm gần nhất. Hai tầng trên đi 3 bước thay cho 6 bước trên một tầng, nhưng mỗi lời gọi đo lại điểm vào của nó, nên tổng số phép đo là $3+4+5=12$, nhiều hơn 9 phép đo của TÌM-TRÊN-TẦNG với $ef=3$ trên tầng 0 từ $s$.
:::

![Ba tầng trên đường thẳng: tầng 2 đi s, a4, a8; tầng 1 đi từ a8 sang a6; tầng 0 tìm quanh a6.](img/lec-07/note-do-thi-nhieu-tang.svg)

Trên hình, đường đi ở tầng 2 vượt bốn đơn vị mỗi bước, ở tầng 1 vượt hai đơn vị.

**Cài đặt.** Chỉ mục là từ điển `cm` với `cm['Y']` danh sách véc-tơ, `cm['G'][h]` danh sách kề của tầng $h$ và `cm['vao']` điểm vào. Phần cuối dựng đồ thị của Ví dụ 07.9 ($s$ là đỉnh 0, $a_i$ là đỉnh $i$) rồi truy vấn.

```python fold
def tim_hnsw(q, K, ef, cm):
    """TÌM-HNSW: K đỉnh gần q trên chỉ mục cm."""
    G = cm['G']
    kc = lambda a, v: math.dist(a, cm['Y'][v])
    ep = [cm['vao']]
    for h in range(len(G) - 1, 0, -1):               # xuống tầng
        ep = [tim_tren_tang(q, ep, 1, G[h], kc)[0][1]]
    W = tim_tren_tang(q, ep, ef, G[0], kc)           # tìm ở tầng 0
    return W[:K]                                     # trả kết quả


def duong(ids):
    """Danh sách kề nối hai đỉnh kề nhau trong ids."""
    g = {v: [] for v in ids}
    for a, b in zip(ids, ids[1:]):
        g[a].append(b)
        g[b].append(a)
    return g


cm = {'Y': [(float(i),) for i in range(12)], 'vao': 0,
      'G': [duong(list(range(12))), duong([0, 2, 4, 6, 8, 10]), duong([0, 4, 8])]}
print(tim_hnsw((6.4,), 3, 3, cm))                   # đỉnh 6, 7, 5: khoảng cách 0.4; 0.6; 1.4
```

Trên mười hai điểm, các tầng rút số bước mà không rút số phép đo; lợi ích hiện ra khi kho lớn. Xét đường thẳng $N=2^n$ điểm $0,\ldots,N-1$, tầng $h$ gồm các điểm chia hết cho $2^h$. Điểm vào $p$ của tầng $h$ là điểm gần $q$ nhất của tầng $h+1$, nên giữa $p$ và $q$ không có điểm nào khác của tầng $h+1$. Giữa hai điểm kề nhau của tầng $h+1$, tầng $h$ chỉ có thêm một điểm, nên điểm gần $q$ nhất của tầng $h$ là $p$ hoặc một láng giềng $p\pm2^h$ của nó. Vậy mỗi tầng trên đi nhiều nhất một bước và đo không quá bốn điểm. Các tầng trên đo tổng cộng không quá $4\log_2N$ điểm, còn đường đi trên tầng 0 từ điểm $0$ có thể dài $N-1$ bước.

::: corollary Hệ quả 07.14 (Tính đúng trên tầng 0)
**Giả thiết.** Đồ thị phân tầng như Định nghĩa 07.12; $ef\ge K$; gọi $V_0$ là tập đỉnh đo ở bước *tìm ở tầng 0*.

**Kết luận.** Thuật toán 07.13 trả $\min(K,|V_0|)$ đỉnh đầu theo $\prec$ của $V_0$; đỉnh đầu là cực tiểu cục bộ trên $G_0$, và $\operatorname{recall@}K(q)=|V_0\cap\mathcal N_K(q)|/K$.
:::

::: proof
Quy nạp theo $h$ từ $L$ xuống 1: nếu $ep\subseteq Y_h$ thì lời gọi ở tầng $h$ trả một đỉnh của $Y_h\subseteq Y_{h-1}$, nên $ep$ của tầng $h-1$ nằm trong $Y_{h-1}$; bước đầu đúng vì $v_0\in Y_L$. Vậy lời gọi ở tầng 0 hợp lệ, và Mệnh đề 07.9 (a), Hệ quả 07.10 cho hai kết luận đầu. Đẳng thức độ thu hồi là Mệnh đề 07.4 (b) với $V=V_0$, vì các khoảng cách ở tầng 0 là khoảng cách đúng. $\square$
:::

### 3.3 Phân phối tầng và phép chèn

Tầng của mỗi điểm được rút ngẫu nhiên khi chèn, sao cho mỗi tầng chứa một phần nhỏ cố định của tầng dưới.

::: proposition Mệnh đề 07.15 (Phân phối tầng)
**Giả thiết.** Mỗi điểm nhận tầng $\ell=\lfloor-\ln U\cdot m_L\rfloor$, với $U$ đều trên $(0,1]$, độc lập giữa các điểm; $m_L>0$; $\rho=\exp(-1/m_L)$.

**Kết luận.** Với mọi số nguyên $h\ge0$:

- (a) $\Pr[\ell\ge h]=\rho^h$;
- (b) số điểm kỳ vọng của $Y_h$ là $N\rho^h$;
- (c) $\mathbb E[\ell]=\rho/(1-\rho)$.
:::

::: proof
(a) Vì $h$ nguyên, $\ell\ge h\iff-\ln U\cdot m_L\ge h\iff U\le\exp(-h/m_L)$, và $U$ đều trên $(0,1]$ cho xác suất $\exp(-h/m_L)=\rho^h$. (b) $|Y_h|$ là tổng $N$ biến chỉ thị của biến cố $\ell(y)\ge h$; tính tuyến tính của kỳ vọng cho $N\rho^h$. (c) $\ell$ nguyên không âm, nên $\mathbb E[\ell]=\sum_{h\ge1}\Pr[\ell\ge h]=\sum_{h\ge1}\rho^h=\rho/(1-\rho)$. $\square$
:::

::: example Ví dụ 07.10 (Các tầng của kho mười tỷ véc-tơ)
**Dữ kiện.** $N=10^{10}$; $m_L=1/\ln16$.

**Tỷ lệ.** $\rho=\exp(-\ln16)=1/16$.

**Số điểm kỳ vọng mỗi tầng.** $N\rho=6{,}25\cdot10^8$; $N\rho^2\approx3{,}91\cdot10^7$; $N\rho^3\approx2{,}44\cdot10^6$; $N\rho^8\approx2{,}33$; $N\rho^9\approx0{,}146$.

**Diễn giải.** Tầng $h$ có kỳ vọng dưới một điểm khi $h>\log_{16}10^{10}\approx8{,}30$: $\mathbb E|Y_8|\approx2{,}33$, $\mathbb E|Y_9|\approx0{,}146$, nên $\Pr[L\ge9]=\Pr[Y_9\ne\varnothing]\le0{,}146$; trung bình mỗi điểm có $\mathbb E[\ell]=(1/16)/(15/16)=1/15$ tầng ngoài tầng 0.
:::

Chèn điểm $x$ gồm hai việc: *đi xuống* như truy vấn qua các tầng cao hơn $\ell(x)$; rồi *nối cạnh* ở mỗi tầng từ $\min(L,\ell(x))$ xuống 0: tìm $ef_c$ đỉnh gần $x$, nối $x$ với $M$ đỉnh trong đó và cắt bớt danh sách kề vượt bậc tối đa.

::: algorithm Thuật toán 07.16 (Chèn một điểm vào đồ thị phân tầng: CHÈN-HNSW, RÚT-TẦNG, CHỌN-LÁNG-GIỀNG, CẮT-BẬC)
**Đầu vào.** Điểm mới $x$; đồ thị phân tầng $G_0,\ldots,G_L$ với điểm vào $v_0$, hoặc đồ thị rỗng (khi đó chưa có $v_0$); tham số $M\le M_{\max}\le M_{\max0}$, $ef_c\ge M$, $m_L$.

**Đầu ra.** Đồ thị phân tầng chứa thêm $x$.

**Giả thiết.** Mỗi tầng lưu bằng danh sách kề có hướng; bước *nối cạnh* thêm cạnh theo cả hai chiều. Mỗi lần gọi RÚT-TẦNG rút một $U$ mới, độc lập với các lần trước và với vị trí các điểm. TÌM-TRÊN-TẦNG như Thuật toán 07.8.

**Các bước.**

- CHÈN-HNSW($x$, $M$, $M_{\max}$, $M_{\max0}$, $ef_c$, $m_L$):
  1. *rút tầng:* $\ell\leftarrow$ RÚT-TẦNG($m_L$). Nếu đồ thị rỗng: tạo $G_0,\ldots,G_\ell$ chỉ chứa $x$, đặt $v_0\leftarrow x$, $L\leftarrow\ell$ và dừng.
  2. *đi xuống:* $ep\leftarrow\{v_0\}$; với $h=L,\ldots,\ell+1$: $ep\leftarrow\{$đỉnh đầu của TÌM-TRÊN-TẦNG($x$, $ep$, $1$, $G_h$)$\}$.
  3. *nối cạnh:* với $h=\min(L,\ell),\ldots,0$:
     1. $W\leftarrow$ TÌM-TRÊN-TẦNG($x$, $ep$, $ef_c$, $G_h$);
     2. $G_h[x]\leftarrow$ CHỌN-LÁNG-GIỀNG($W$, $M$);
     3. với mỗi $u\in G_h[x]$: thêm $x$ vào $G_h[u]$; gọi CẮT-BẬC($G_h$, $u$, $M_{\max0}$ nếu $h=0$, ngược lại $M_{\max}$);
     4. $ep\leftarrow W$.
  4. *đổi điểm vào:* nếu $\ell>L$: tạo $G_{L+1},\ldots,G_\ell$ chỉ chứa $x$; $v_0\leftarrow x$; $L\leftarrow\ell$.
- RÚT-TẦNG($m_L$): rút $U$ đều trên $(0,1]$; trả $\lfloor-\ln U\cdot m_L\rfloor$.
- CHỌN-LÁNG-GIỀNG($W$, $M$): trả $M$ đỉnh đầu của $W$ theo $\prec$.
- CẮT-BẬC($G_h$, $u$, $M'$): nếu $|G_h[u]|>M'$, giữ trong $G_h[u]$ đúng $M'$ đỉnh gần $u$ nhất.

**Dừng.** Hai vòng lặp *đi xuống* và *nối cạnh* có tổng $L+1$ lượt; mỗi lời gọi TÌM-TRÊN-TẦNG dừng theo Mệnh đề 07.9.

**Trường hợp biên.** Điểm đầu tiên của kho tạo đồ thị ở bước *rút tầng*. Với $\ell\ge L$, vòng lặp *đi xuống* không có lượt nào. CẮT-BẬC có thể xóa cạnh $u\to x$ trong khi $x$ vẫn giữ cạnh $x\to u$, nên $x$ có thể còn ít đỉnh trỏ tới.

**Chi phí.** Một truy vấn với bề rộng $ef_c$ trên các tầng $\min(L,\ell),\ldots,0$, cộng tối đa $M$ lần CẮT-BẬC mỗi tầng, mỗi lần sắp tối đa $M_{\max0}+1$ đỉnh.
:::

::: example Ví dụ 07.11 (Chèn $x=2{,}6$ vào đồ thị ba tầng)
**Dữ kiện.** Đồ thị ba tầng của Ví dụ 07.9, điểm vào $s$. Điểm mới $x=2{,}6$ rút được $\ell=1$. Tham số $M=2$, $ef_c=3$, $M_{\max}=3$, $M_{\max0}=4$. Khoảng cách tới $x$: $a_3$ ($0{,}4$), $a_2$ ($0{,}6$), $a_4$ ($1{,}4$), $a_1$ ($1{,}6$), $a_5$ ($2{,}4$), $s$ ($2{,}6$), $a_6$ ($3{,}4$).

**Đi xuống, tầng 2.** Từ $s$ ($2{,}6$) tới $a_4$ ($1{,}4$); $a_8$ ($5{,}4$) xa hơn; $ep=\{a_4\}$.

**Nối cạnh, tầng 1.** TÌM-TRÊN-TẦNG($x$, $\{a_4\}$, 3, $G_1$) mở $a_4$, $a_2$, $s$, đo $a_4$, $a_2$, $a_6$, $s$ và trả $W=\{a_2,a_4,s\}$; nối $x$–$a_2$ và $x$–$a_4$.

**Nối cạnh, tầng 0.** TÌM-TRÊN-TẦNG($x$, $\{a_2,a_4,s\}$, 3, $G_0$) mở $a_2$, $a_3$, $a_4$, đo thêm $a_1$, $a_3$, $a_5$ và trả $W=\{a_3,a_2,a_4\}$; nối $x$–$a_3$ và $x$–$a_2$.

**Cắt bậc.** $a_2$, $a_4$ ở tầng 1 và $a_2$, $a_3$ ở tầng 0 có bậc 3, không vượt $M_{\max}=3$ hay $M_{\max0}=4$; không cạnh nào bị cắt. Vì $\ell=1<L=2$, điểm vào vẫn là $s$.
:::

![Chèn x tại 2,6: đi xuống ở tầng 2 tới a4; nối x với a2, a4 ở tầng 1 và với a3, a2 ở tầng 0.](img/lec-07/note-chen-vi-du.svg)

**Cài đặt.** Hàm dưới dùng chỉ mục `cm` và hàm `tim_tren_tang` ở trên. Tham số `l` của `chen_hnsw` cho phép đặt sẵn tầng để chạy lại Ví dụ 07.11; khi `l` là `None`, hàm gọi `rut_tang`. Phần cuối chèn $x$ thành đỉnh 12 vào đồ thị `cm` của Ví dụ 07.9, như Ví dụ 07.11.

```python fold
import random


def rut_tang(m_L, rng):
    """RÚT-TẦNG: floor(-ln U * m_L), U đều trên (0, 1]."""
    U = 1.0 - rng.random()                           # rng.random() đều trên [0, 1)
    return math.floor(-math.log(U) * m_L)


def chon_lang_gieng(W, M):
    """CHỌN-LÁNG-GIỀNG: M đỉnh đầu của W (W đã sắp tăng dần)."""
    return [v for _, v in W[:M]]


def cat_bac(Gh, u, M_td, Y):
    """CẮT-BẬC: giữ M_td láng giềng gần u nhất trong danh sách kề của u."""
    if len(Gh[u]) > M_td:
        Gh[u] = sorted(Gh[u], key=lambda v: (math.dist(Y[u], Y[v]), v))[:M_td]


def chen_hnsw(x, cm, M, M_max, M_max0, ef_c, m_L, rng, l=None):
    """CHÈN-HNSW: thêm x vào chỉ mục cm; l cho trước thay cho RÚT-TẦNG."""
    Y, G = cm['Y'], cm['G']
    kc = lambda a, v: math.dist(a, Y[v])
    v_moi = len(Y)
    Y.append(x)
    if l is None:
        l = rut_tang(m_L, rng)                       # rút tầng
    if cm['vao'] is None:                            # đồ thị rỗng
        cm['G'] = [{v_moi: []} for _ in range(l + 1)]
        cm['vao'] = v_moi
        return
    L = len(G) - 1
    ep = [cm['vao']]
    for h in range(L, l, -1):                        # đi xuống
        ep = [tim_tren_tang(x, ep, 1, G[h], kc)[0][1]]
    for h in range(min(L, l), -1, -1):               # nối cạnh
        W = tim_tren_tang(x, ep, ef_c, G[h], kc)
        G[h][v_moi] = chon_lang_gieng(W, M)
        for u in G[h][v_moi]:
            G[h][u].append(v_moi)
            cat_bac(G[h], u, M_max0 if h == 0 else M_max, Y)
        ep = [v for _, v in W]
    if l > L:                                        # đổi điểm vào
        G.extend({v_moi: []} for _ in range(L + 1, l + 1))
        cm['vao'] = v_moi


chen_hnsw((2.6,), cm, 2, 3, 4, 3, 1 / math.log(16), random.Random(0), l=1)
print(cm['G'][1][12], cm['G'][0][12])                # [2, 4] [3, 2]
```

### 3.4 Bộ nhớ và giới hạn của đồ thị phân tầng

::: remark Nhận xét 07.17 (Bảo đảm của đồ thị phân tầng)
Bảo đảm chứng minh được của Thuật toán 07.13 là Hệ quả 07.14: kết quả đứng đầu trong các điểm đã đo ở tầng 0. Số phép đo và $|V_0\cap\mathcal N_K(q)|$ phụ thuộc dữ liệu và đồ thị; trên đường thẳng chỉ có tầng 0, có truy vấn cần $\Theta(N)$ phép đo, chẳng hạn điểm vào ở một đầu và $q$ ở đầu kia. Phép chèn là một quy tắc dựa trên kinh nghiệm (heuristic), và độ thu hồi của chỉ mục được đo trên một tập truy vấn.
:::

::: proposition Mệnh đề 07.18 (Bộ nhớ của đồ thị phân tầng)
**Giả thiết.** Bậc ở tầng 0 không quá $M_{\max0}$, ở tầng $h\ge1$ không quá $M_{\max}$; tầng phân phối như Mệnh đề 07.15; mỗi mã định danh $s_{id}$ byte, mỗi số thực 4 byte.

**Kết luận.** Kỳ vọng bộ nhớ của véc-tơ và danh sách kề không quá
$$
N\,(4D+s_{id}B)\ \text{byte},\qquad B=M_{\max0}+M_{\max}\,\frac{\rho}{1-\rho}.
$$
:::

::: proof
Điểm $y$ có danh sách kề ở tầng 0 và ở $\ell(y)$ tầng trên, nên có không quá $M_{\max0}+M_{\max}\,\ell(y)$ mã định danh. Lấy kỳ vọng và dùng Mệnh đề 07.15 (c): $\mathbb E[M_{\max0}+M_{\max}\ell]=B$. Cộng $4D$ byte véc-tơ gốc và nhân với $N$ điểm. $\square$
:::

::: example Ví dụ 07.12 (Bộ nhớ đồ thị phân tầng cho kho mười tỷ véc-tơ)
**Dữ kiện.** $N=10^{10}$, $D=3072$; $M_{\max0}=32$, $M_{\max}=16$, $m_L=1/\ln16$, nên $\rho=1/16$. Vì $N>2^{32}\approx4{,}29\cdot10^9$, mã định danh cần $s_{id}=8$ byte.

**Liên kết mỗi điểm.** $B=32+16\cdot\frac{1/16}{15/16}=32+\frac{16}{15}\approx33{,}07$; $8B\approx264{,}5$ byte.

**Mỗi điểm.** Kỳ vọng không quá $4\cdot3072+264{,}5=12\,552{,}5$ byte.

**Toàn kho.** Cận trên kỳ vọng $12\,552{,}5\cdot10^{10}\approx1{,}255\cdot10^{14}$ byte, tức tối đa khoảng $125{,}5$ TB; phần cạnh tối đa $2{,}645$ TB, nên véc-tơ gốc chiếm ít nhất $122{,}88/125{,}5\approx97{,}9\%$.
:::

::: remark Nhận xét 07.19 (Trong thực hành)
Thư viện hnswlib đặt $M_{\max}=M$, $M_{\max0}=2M$, $m_L=1/\ln M$; bài báo HNSW đề xuất $M_{\max0}=2M$, $m_L=1/\ln M$ và $M$ trong khoảng 6–48 (hnswlib, `hnswalg.h`; Malkov và Yashunin 2020, §4.1, §4.2.3). Với $\rho=1/M$ và $s_{id}=4$, Mệnh đề 07.18 cho tối đa $52{,}8$ byte liên kết mỗi điểm ở $M=6$ và $388{,}1$ byte ở $M=48$.
:::

::: exercise Bài tập 07.5 (Đồ thị phân tầng trong 64 GB)
Kho có $N=10^8$ véc-tơ, $D=128$, số thực 4 byte; $M=16$, $M_{\max}=16$, $M_{\max0}=32$, $m_L=1/\ln16$; $s_{id}=4$. Máy có 64 GB bộ nhớ trong ($1$ GB $=10^9$ byte).

- (a) Tính cận trên kỳ vọng của bộ nhớ theo Mệnh đề 07.18 và cho biết Mệnh đề 07.18 có bảo đảm kỳ vọng bộ nhớ không vượt 64 GB không.
- (b) Trả lời câu (a) với $M_{\max0}=24$ thay cho 32.
:::

::: hint
$s_{id}=4$ đủ vì $10^8<2^{32}$; $\rho/(1-\rho)=1/15$.
:::

::: solution
**Câu (a).** $B=32+16/15\approx33{,}07$; mỗi điểm $4\cdot128+4\cdot33{,}07\approx512+132{,}3=644{,}3$ byte; toàn kho tối đa $\approx6{,}443\cdot10^{10}$ byte, tức $64{,}43$ GB. Cận này vượt 64 GB, nên Mệnh đề 07.18 không bảo đảm chỉ mục vừa. Riêng véc-tơ chiếm $51{,}2$ GB, nên chỉ mục vừa khi các danh sách kề dùng trung bình không quá $(64-51{,}2)\cdot10^9/(4\cdot10^8)=32$ mã định danh mỗi điểm; cần đo bậc thật.

**Câu (b).** $B=24+16/15\approx25{,}07$; mỗi điểm $\approx512+100{,}3=612{,}3$ byte; toàn kho tối đa $\approx61{,}23$ GB $\le64$ GB, nên kỳ vọng bộ nhớ vừa 64 GB.

**Kiểm tra lại.** Hiệu hai kết quả là $10^8\cdot4\cdot8=3{,}2\cdot10^9$ byte, đúng $64{,}43-61{,}23=3{,}2$ GB.
:::

::: exercise Bài tập 07.6 (Phân phối tầng với $m_L=1/\ln4$)
Kho có $N=10^6$ điểm; $m_L=1/\ln4$.

- (a) Tính $\rho$ và số điểm kỳ vọng của $Y_1$, $Y_2$, $Y_5$, $Y_9$, $Y_{10}$.
- (b) Tính $\log_4N$ và $\mathbb E[\ell]$.
:::

::: hint
$\rho=\exp(-\ln4)$.
:::

::: solution
**Câu (a).** $\rho=1/4$. $N\rho=2{,}5\cdot10^5$; $N\rho^2=6{,}25\cdot10^4$; $N\rho^5\approx976{,}6$; $N\rho^9\approx3{,}81$; $N\rho^{10}\approx0{,}954$.

**Câu (b).** $\log_4 10^6=6/\log_{10}4\approx9{,}97$; $\mathbb E[\ell]=(1/4)/(3/4)=1/3$.

**Kiểm tra lại.** Số điểm kỳ vọng của $Y_h$ đổi từ trên 1 xuống dưới 1 giữa $h=9$ và $h=10$, khớp $\log_4N\approx9{,}97$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 07.15 (a), vì sao cần $h$ nguyên để đổi $\lfloor-\ln U\cdot m_L\rfloor\ge h$ thành $-\ln U\cdot m_L\ge h$?
2. Trong Ví dụ 07.9, nếu tầng 2 chỉ có cạnh $a_4$–$a_8$ và điểm vào $s$ không thuộc $Y_2$, cấu trúc có còn là đồ thị phân tầng theo Định nghĩa 07.12 không, và điều kiện nào quyết định?
3. Trên đồ thị ba tầng của Ví dụ 07.9, chạy TÌM-HNSW với $q=2{,}4$, $K=2$, $ef=2$. Ghi điểm vào của mỗi tầng, kết quả và tổng số phép đo.

::: solution Lời giải câu hỏi tự kiểm tra
1. Với $n$ nguyên và $a$ thực, $\lfloor a\rfloor\ge n\iff a\ge n$; khi $h$ không nguyên, chẳng hạn $h=0{,}5$ và $a=0{,}7$, vế trái sai còn vế phải đúng.
2. Không. Các tập $Y_0\supseteq Y_1\supseteq Y_2$ vẫn lồng nhau, nhưng điểm vào phải thuộc $Y_L=Y_2$, mà $s\notin Y_2$.
3. Tầng 2 đi $s\to a_4$ ($1{,}6$), đo $s,a_4,a_8$; tầng 1 đi $a_4\to a_2$ ($0{,}4$), đo $a_4,a_2,a_6,s$; tầng 0 từ $a_2$ đo $a_2,a_1,a_3,a_4$ rồi dừng khi lấy $a_1$ vì $a_3\prec a_1$. Kết quả $\{a_2,a_3\}$, đúng hai hàng xóm gần nhất, sau $3+4+4=11$ phép đo.
:::

Đồ thị phân tầng chỉ đo các điểm gặp trên đường đi nhưng giữ nguyên véc-tơ gốc: với kho mười tỷ véc-tơ, bộ nhớ tối đa khoảng $125{,}5$ TB, trong đó véc-tơ gốc chiếm ít nhất $97{,}9\%$ và riêng chúng đã gấp $20{,}48$ lần ngân sách 6 TB.

<!-- note-topic-id: lec-07-topic-04 -->
## 4. Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách

Chúng ta thay $y$ bằng một **điểm tái dựng** (reconstruction) $\hat y$ thuộc một tập điểm cố định, chỉ lưu mã chỉ ra $\hat y$, và đo khoảng cách tới $\hat y$.

### 4.1 Sai số khi thay điểm bằng điểm tái dựng

::: proposition Mệnh đề 07.20 (Sai lệch khoảng cách và thứ tự hàng xóm)
**Giả thiết.** $d$ là một độ đo khoảng cách (Định nghĩa 06.2); mỗi $y\in Y$ có điểm tái dựng $\hat y$. Sắp các khoảng cách đúng $d(q,y)$ tăng dần thành $d_{(1)}\le d_{(2)}\le\cdots\le d_{(N)}$, với $K<N$.

**Kết luận.**

- (a) Với mọi $q$ và $y$: $|d(q,y)-d(q,\hat y)|\le d(y,\hat y)$.
- (b) Nếu $d(y,\hat y)\le\varepsilon$ với mọi $y\in Y$ và $d_{(K+1)}-d_{(K)}>2\varepsilon$, thì $K$ điểm có $d(q,\hat y)$ nhỏ nhất là đúng $\mathcal N_K(q)$.
:::

::: proof
(a) Bất đẳng thức tam giác cho $d(q,y)\le d(q,\hat y)+d(\hat y,y)$ và $d(q,\hat y)\le d(q,y)+d(y,\hat y)$; tính đối xứng cho $d(\hat y,y)=d(y,\hat y)$.

(b) Theo (a), với $y\in\mathcal N_K(q)$, $d(q,\hat y)\le d_{(K)}+\varepsilon$; với $y\notin\mathcal N_K(q)$, $d(q,\hat y)\ge d_{(K+1)}-\varepsilon>d_{(K)}+\varepsilon$. Mọi điểm của $\mathcal N_K(q)$ đứng trước mọi điểm ngoài nó theo $d(q,\hat y)$. $\square$
:::

![Tam giác q, y, y mũ và trục khoảng cách: mỗi khoảng cách ước lượng lệch tối đa epsilon; khe lớn hơn 2 epsilon giữ đúng thứ tự.](img/lec-07/note-sai-so-tai-dung.svg)

Khi mọi sai số tái dựng $d(y,\hat y)$ nhỏ hơn nửa khe $d_{(K+1)}-d_{(K)}$, $K$ điểm đầu theo $d(q,\hat y)$ là đúng $\mathcal N_K(q)$.

### 4.2 Lượng tử hóa véc-tơ và lượng tử hóa tích

::: example Ví dụ 07.13 (Ba tâm trong mặt phẳng)
**Dữ kiện.** Ba tâm $c_0=(0;0)$, $c_1=(2;0)$, $c_2=(0;2)$; điểm $x=(1{,}7;0{,}4)$.

**Bình phương khoảng cách.**
$$
\lVert x-c_0\rVert^2=2{,}89+0{,}16=3{,}05,\quad
\lVert x-c_1\rVert^2=0{,}09+0{,}16=0{,}25,\quad
\lVert x-c_2\rVert^2=2{,}89+2{,}56=5{,}45.
$$

**Mã.** Tâm gần nhất là $c_1$; mã của $x$ là chỉ số 1, lưu bằng 2 bit; $\hat x=c_1$ và $\lVert x-\hat x\rVert^2=0{,}25$.
:::

![Ba tâm c0, c1, c2 chia mặt phẳng thành ba ô; điểm x tại (1,7; 0,4) nằm trong ô của c1.](img/lec-07/luong-tu-hoa-vec-to.svg)

::: definition Định nghĩa 07.21 (Lượng tử hóa véc-tơ)
Một **bộ mã** (codebook) là tập $\mathcal C=\{c_0,\ldots,c_{k-1}\}\subset\mathbb R^D$ gồm $k$ **tâm** (centroid). **Lượng tử hóa véc-tơ** (vector quantization, VQ) gán cho $y\in\mathbb R^D$ mã
$$
i(y)=\arg\min_{0\le i<k}\lVert y-c_i\rVert,
$$
chọn chỉ số nhỏ nhất khi hòa, và điểm tái dựng $\hat y=c_{i(y)}$. Mã chiếm $\lceil\log_2k\rceil$ bit.
:::

Phản ví dụ: gán $y$ cho một tâm không gần nhất vẫn cho một mã hợp lệ về độ dài, nhưng không phải lượng tử hóa véc-tơ theo Định nghĩa 07.21; trong Ví dụ 07.13, gán $x$ cho $c_0$ cho sai số bình phương $3{,}05$ thay cho $0{,}25$.

::: remark Nhận xét 07.22 (Học bộ mã bằng k-means)
Bộ mã được học từ một tập véc-tơ huấn luyện bằng thuật toán phân cụm **k-means**, nhằm cực tiểu trung bình của $\lVert x-\hat x\rVert^2$ trên tập huấn luyện. Từ $k$ tâm ban đầu, thuật toán lặp hai việc tới khi phép gán không đổi:

- *gán:* mỗi véc-tơ huấn luyện được gán cho tâm gần nhất;
- *cập nhật:* mỗi tâm được đặt bằng trung bình các véc-tơ gán cho nó.

Một bộ mã tối ưu theo tiêu chí này thỏa cả hai điều kiện, gọi là hai điều kiện Lloyd (Jégou, Douze và Schmid 2011, §II.A).
:::

Mã lượng tử hóa véc-tơ dài 64 bit cần $2^{64}$ tâm; với $D=128$, riêng bộ mã đã chiếm $2^{64}\cdot128\cdot4\approx9{,}4\cdot10^{21}$ byte. Lượng tử hóa tích chia véc-tơ thành đoạn và lượng tử hóa từng đoạn bằng một bộ mã nhỏ; mã là bộ chỉ số của các đoạn.

::: definition Định nghĩa 07.23 (Lượng tử hóa tích)
Cho $D$ chia hết cho $m$. Viết $y=(y^{(1)}\,|\,\cdots\,|\,y^{(m)})$ với **đoạn** $y^{(j)}\in\mathbb R^{D/m}$. Mỗi đoạn $j$ có **bộ mã con** $\mathcal C_j=\{c_{j,0},\ldots,c_{j,k^*-1}\}\subset\mathbb R^{D/m}$. **Lượng tử hóa tích** (product quantization, PQ) gán cho $y$ mã $(i_1,\ldots,i_m)$ với $i_j$ là mã lượng tử hóa véc-tơ của $y^{(j)}$ theo $\mathcal C_j$, và điểm tái dựng
$$
\hat y=(c_{1,i_1}\,|\,\cdots\,|\,c_{m,i_m}).
$$
:::

![Véc-tơ tám chiều chia thành bốn đoạn; mỗi đoạn thành một chỉ số 8 bit; mã PQ dài 32 bit.](img/lec-07/pq-tach-doan.svg)

Mỗi đoạn hai chiều chỉ còn một chỉ số 8 bit.

::: example Ví dụ 07.14 (Mã PQ của một véc-tơ bốn chiều)
**Dữ kiện.** $D=4$, $m=2$, $k^*=2$. Bộ mã con $\mathcal C_1=\{(0;2),(2;0)\}$, $\mathcal C_2=\{(0;0),(3;0)\}$. Véc-tơ $x=(0{,}2;1{,}8\,|\,2{,}7;0{,}1)$.

**Đoạn 1.** $\lVert(0{,}2;1{,}8)-(0;2)\rVert^2=0{,}04+0{,}04=0{,}08$; $\lVert(0{,}2;1{,}8)-(2;0)\rVert^2=3{,}24+3{,}24=6{,}48$; $i_1=0$.

**Đoạn 2.** $\lVert(2{,}7;0{,}1)-(0;0)\rVert^2=7{,}29+0{,}01=7{,}3$; $\lVert(2{,}7;0{,}1)-(3;0)\rVert^2=0{,}09+0{,}01=0{,}1$; $i_2=1$.

**Kết quả.** Mã $(0,1)$; $\hat x=(0;2\,|\,3;0)$; $\lVert x-\hat x\rVert^2=0{,}08+0{,}1=0{,}18$.
:::

![Hai đoạn của x: đoạn 1 gần tâm 0, đoạn 2 gần tâm 1; mã của x là (0, 1).](img/lec-07/pq-vi-du.svg)

Trên hình, mỗi đoạn chọn tâm con gần nhất của riêng nó, không phụ thuộc đoạn kia.

::: proposition Mệnh đề 07.24 (Mã hóa theo đoạn và cỡ mã)
**Giả thiết.** Lượng tử hóa tích như Định nghĩa 07.23; $d$ là khoảng cách Euclid.

**Kết luận.**

- (a) $\hat y$ là điểm gần $y$ nhất trong tập tích $\mathcal C_1\times\cdots\times\mathcal C_m$ gồm $(k^*)^m$ điểm.
- (b) Mã chiếm $m\lceil\log_2k^*\rceil$ bit; các bộ mã con chứa $k^*D$ số thực.
:::

::: proof
(a) Với $z=(z^{(1)}|\cdots|z^{(m)})$ thuộc tập tích, $\lVert y-z\rVert^2=\sum_{j=1}^m\lVert y^{(j)}-z^{(j)}\rVert^2$; mỗi số hạng chỉ phụ thuộc $z^{(j)}$, nên tổng nhỏ nhất khi từng số hạng nhỏ nhất, đúng là lựa chọn $c_{j,i_j}$. (b) Mỗi đoạn lưu một chỉ số trong $k^*$ giá trị. Có $m$ bộ mã con, mỗi bộ $k^*$ tâm $D/m$ chiều, tổng $k^*D$ số. $\square$
:::

::: example Ví dụ 07.15 (Mã PQ cho kho mười tỷ véc-tơ)
**Dữ kiện.** $N=10^{10}$, $D=3072$; $m=512$ đoạn, mỗi đoạn $6$ chiều; $k^*=256$.

**Cỡ.** Mã $512\cdot8$ bit $=512$ byte, dưới 600 byte; kho mã $5{,}12$ TB, nhỏ hơn $122{,}88$ TB đúng 24 lần; bộ mã con $256\cdot3072\cdot4\approx3{,}15$ MB.
:::

### 4.3 Khoảng cách bất đối xứng và bảng tra

Truy vấn $q$ chỉ có khi tìm kiếm và được giữ nguyên; chỉ véc-tơ của kho được thay bằng điểm tái dựng.

::: definition Định nghĩa 07.25 (Khoảng cách bất đối xứng)
Với $y$ có điểm tái dựng PQ $\hat y$, **khoảng cách bất đối xứng** (asymmetric distance computation, ADC) là $\widetilde d(q,y)=\lVert q-\hat y\rVert$. Khoảng cách đối xứng (symmetric distance computation, SDC) lượng tử hóa cả $q$ và đo giữa hai điểm tái dựng.
:::

::: proposition Mệnh đề 07.26 (Khoảng cách bất đối xứng bằng tổng bảng tra)
**Giả thiết.** Lượng tử hóa tích như Định nghĩa 07.23; $y$ có mã $(i_1,\ldots,i_m)$; **bảng tra** của $q$ là $T[j,i]=\lVert q^{(j)}-c_{j,i}\rVert^2$ với $1\le j\le m$, $0\le i<k^*$.

**Kết luận.**
$$
\widetilde d(q,y)^2=\sum_{j=1}^mT[j,i_j].
$$
:::

::: proof
$\widetilde d(q,y)^2=\lVert q-\hat y\rVert^2=\sum_{j=1}^m\lVert q^{(j)}-c_{j,i_j}\rVert^2=\sum_{j=1}^mT[j,i_j]$, vì bình phương chuẩn Euclid là tổng theo tọa độ. $\square$
:::

::: example Ví dụ 07.16 (Bảng tra cho truy vấn bốn chiều)
**Dữ kiện.** Bộ mã con và $x$ của Ví dụ 07.14, mã $(0,1)$, $\lVert x-\hat x\rVert^2=0{,}18$; truy vấn $q=(0{,}1;1{,}9\,|\,2{,}5;0{,}2)$.

**Bảng tra.**
$$
T[1,0]=0{,}01+0{,}01=0{,}02,\quad T[1,1]=3{,}61+3{,}61=7{,}22,
$$
$$
T[2,0]=6{,}25+0{,}04=6{,}29,\quad T[2,1]=0{,}25+0{,}04=0{,}29.
$$

**Khoảng cách bất đối xứng.** $\widetilde d(q,x)^2=T[1,0]+T[2,1]=0{,}02+0{,}29=0{,}31$, nên $\widetilde d(q,x)\approx0{,}5568$.

**Khoảng cách đúng.** $\lVert q-x\rVert^2=0{,}01+0{,}01+0{,}04+0{,}01=0{,}07$, nên $d(q,x)\approx0{,}2646$.

**Đối chiếu với Mệnh đề 07.20.** Sai lệch $0{,}5568-0{,}2646=0{,}2922$ không vượt $\lVert x-\hat x\rVert=\sqrt{0{,}18}\approx0{,}4243$.
:::

![Hai mặt phẳng con với q, x và các tâm: ở đoạn 1, q sát cả x và tâm 0; ở đoạn 2, q gần x hơn tâm 1.](img/lec-07/pq-vi-du-adc.svg)

Trên hình, ở đoạn 1, $q$ cách $x$ và tâm 0 như nhau; toàn bộ sai lệch nằm ở đoạn 2, nơi $q$ gần $x$ hơn hẳn tâm 1.

### 4.4 Quét mã bằng bảng tra

Bảng tra chỉ phụ thuộc $q$ và các bộ mã con, nên được lập một lần cho mỗi truy vấn. Thủ tục giống quét đầy đủ của Thuật toán 07.2, khác ở chỗ mỗi mã được chấm bằng $m$ lần tra thay cho $D$ phép nhân cộng, không cần véc-tơ gốc.

::: algorithm Thuật toán 07.27 (Quét mã PQ bằng bảng tra: QUÉT-MÃ-PQ, LẬP-BẢNG-TRA, CHẤM-MÃ, MÃ-HÓA-PQ)
**Đầu vào.** Truy vấn $q$; danh sách $\mathit{cac\_ma}$ gồm mã $\mathit{ma}_t=(i_{1}(y_t),\ldots,i_{m}(y_t))$ của $N$ véc-tơ $y_1,\ldots,y_N$; bộ mã con $\mathcal C_1,\ldots,\mathcal C_m$; số $K\le N$.

**Đầu ra.** $K$ chỉ số có $\widetilde d(q,y_t)$ nhỏ nhất, theo cặp $(\widetilde d(q,y_t)^2,t)$ tăng dần.

**Giả thiết.** $D$ chia hết cho $m$; mã đã được tính khi dựng chỉ mục bằng MÃ-HÓA-PQ; GIỮ-K-NHỎ-NHẤT như Thuật toán 07.2.

**Các bước.**

- QUÉT-MÃ-PQ($q$, $\mathit{cac\_ma}$, $\mathcal C_1,\ldots,\mathcal C_m$, $K$):
  1. *lập bảng:* $T\leftarrow$ LẬP-BẢNG-TRA($q$, $\mathcal C_1,\ldots,\mathcal C_m$); $H\leftarrow$ cấu trúc heap rỗng.
  2. Với $t=1,\ldots,N$: *chấm mã:* $\delta\leftarrow$ CHẤM-MÃ($T$, $\mathit{ma}_t$); *giữ:* gọi GIỮ-K-NHỎ-NHẤT($H$, $t$, $\delta$, $K$).
  3. *sắp kết quả:* trả các chỉ số của $H$ theo cặp tăng dần.
- LẬP-BẢNG-TRA($q$, $\mathcal C_1,\ldots,\mathcal C_m$): với mỗi $j$ và $i$, $T[j,i]\leftarrow\lVert q^{(j)}-c_{j,i}\rVert^2$; trả $T$.
- CHẤM-MÃ($T$, $(i_1,\ldots,i_m)$): trả $\sum_{j=1}^mT[j,i_j]$.
- MÃ-HÓA-PQ($y$, $\mathcal C_1,\ldots,\mathcal C_m$): với mỗi $j$, $i_j\leftarrow\arg\min_i\lVert y^{(j)}-c_{j,i}\rVert$ (chỉ số nhỏ nhất khi hòa); trả $(i_1,\ldots,i_m)$.

**Dừng.** Vòng lặp *chấm mã*, *giữ* chạy đúng $N$ lượt.

**Trường hợp biên.** Với $m=1$, thuật toán là quét mã lượng tử hóa véc-tơ và bảng có $k^*$ ô. Với $k^*=1$, mọi mã bằng nhau và kết quả là $K$ chỉ số nhỏ nhất. Hai mã cùng giá trị được phân biệt bằng chỉ số.

**Chi phí.** Lập bảng $k^*D$ phép nhân cộng; chấm mã $mN$ lần tra và cộng; $O(N\log K)$ thao tác trên heap. Khi dựng chỉ mục, MÃ-HÓA-PQ tốn $k^*D$ phép nhân cộng cho mỗi véc-tơ, vì mỗi đoạn đo $k^*$ tâm con, mỗi lần $D/m$ phép nhân cộng. Bộ nhớ trong khi quét: bảng $mk^*$ số và kho mã $N\,m\lceil\log_2k^*\rceil/8$ byte.
:::

::: example Ví dụ 07.17 (Quét bốn mã)
**Dữ kiện.** Bảng tra của Ví dụ 07.16: $T[1,0]=0{,}02$, $T[1,1]=7{,}22$, $T[2,0]=6{,}29$, $T[2,1]=0{,}29$. Kho có bốn mã: $y_1\mapsto(0,1)$, $y_2\mapsto(1,0)$, $y_3\mapsto(0,0)$, $y_4\mapsto(1,1)$; $K=2$.

**Chấm mã.**

| $t$ | Mã | Hai lần tra | $\widetilde d^2$ |
|---|---|---|---|
| 1 | $(0,1)$ | $0{,}02+0{,}29$ | $0{,}31$ |
| 2 | $(1,0)$ | $7{,}22+6{,}29$ | $13{,}51$ |
| 3 | $(0,0)$ | $0{,}02+6{,}29$ | $6{,}31$ |
| 4 | $(1,1)$ | $7{,}22+0{,}29$ | $7{,}51$ |

**Kết quả.** Sau 8 lần tra, thuật toán trả $y_1$ ($0{,}31$) và $y_3$ ($6{,}31$).
:::

![Bảng tra 2 × 2 và bốn mã; mỗi mã cộng một ô mỗi hàng; hai mã nhỏ nhất (0,1) và (0,0) được tô đậm.](img/lec-07/note-quet-bang-tra.svg)

Mỗi mã chỉ đọc hai ô của bảng, một ô ở mỗi hàng.

**Cài đặt.** `bo_ma[j]` là danh sách $k^*$ tâm con của đoạn $j$; khoảng cách trong mã là bình phương. Hai lệnh in cuối cho mã của $x$ (Ví dụ 07.14) và kết quả Ví dụ 07.17, chỉ số đếm từ 0.

```python fold
def binh_phuong(a, b):
    """Bình phương khoảng cách Euclid giữa hai véc-tơ cùng số chiều."""
    return sum((u - v) ** 2 for u, v in zip(a, b))


def ma_hoa_pq(y, bo_ma):
    """MÃ-HÓA-PQ: mỗi đoạn lấy chỉ số tâm con gần nhất (chỉ số nhỏ khi hòa)."""
    s = len(y) // len(bo_ma)                         # số chiều mỗi đoạn
    return tuple(min(range(len(C)), key=lambda i: (binh_phuong(y[j * s:(j + 1) * s], C[i]), i))
                 for j, C in enumerate(bo_ma))


def lap_bang_tra(q, bo_ma):
    """LẬP-BẢNG-TRA: T[j][i] = bình phương khoảng cách từ đoạn j của q tới tâm con i."""
    s = len(q) // len(bo_ma)
    return [[binh_phuong(q[j * s:(j + 1) * s], c) for c in C] for j, C in enumerate(bo_ma)]


def cham_ma(T, ma):
    """CHẤM-MÃ: tổng m ô của bảng tra, mỗi đoạn một ô."""
    return sum(T[j][i] for j, i in enumerate(ma))


def quet_ma_pq(q, cac_ma, bo_ma, K):
    """QUÉT-MÃ-PQ: K cặp (khoảng cách bất đối xứng bình phương, chỉ số) nhỏ nhất."""
    T = lap_bang_tra(q, bo_ma)                       # lập bảng
    H = []
    for t, ma in enumerate(cac_ma):
        giu_k_nho_nhat(H, t, cham_ma(T, ma), K)      # chấm mã, giữ
    return sorted((-a, -b) for a, b in H)            # sắp kết quả


bo_ma = [[(0, 2), (2, 0)], [(0, 0), (3, 0)]]
print(ma_hoa_pq((0.2, 1.8, 2.7, 0.1), bo_ma))                       # (0, 1)
print(quet_ma_pq((0.1, 1.9, 2.5, 0.2), [(0, 1), (1, 0), (0, 0), (1, 1)], bo_ma, 2))
# [(0.31..., 0), (6.31..., 2)]
```

::: proposition Mệnh đề 07.28 (Tính đúng và chi phí của quét mã PQ)
**Giả thiết.** Như Thuật toán 07.27.

**Kết luận.**

- (a) Thuật toán trả $K$ chỉ số đứng đầu theo cặp $(\widetilde d(q,y_t)^2,t)$, tức đứng đầu theo khoảng cách bất đối xứng.
- (b) Chi phí là $k^*D$ phép nhân cộng, $mN$ lần tra và cộng, cộng $O(N\log K)$ thao tác heap, trong mọi trường hợp.
:::

::: proof
(a) Mệnh đề 07.26 cho CHẤM-MÃ trả đúng $\widetilde d(q,y_t)^2$; bất biến của Mệnh đề 07.3, với $\delta_t=\widetilde d(q,y_t)^2$ thay cho khoảng cách đúng, cho $H$ gồm $K$ cặp nhỏ nhất. Bình phương tăng trên số không âm nên giữ thứ tự. (b) Bảng có $mk^*$ ô, mỗi ô $D/m$ phép nhân cộng; mỗi mã $m$ lần tra; số lượt không phụ thuộc dữ liệu. $\square$
:::

::: example Ví dụ 07.18 (Quét mã kho mười tỷ véc-tơ)
**Dữ kiện.** Mã của Ví dụ 07.15: $N=10^{10}$, $m=512$, $k^*=256$, $D=3072$; máy $10^{12}$ phép tính mỗi giây.

**Lập bảng.** $k^*D=786\,432$ phép nhân cộng; bảng có $512\cdot256=131\,072$ ô.

**Chấm mã.** $mN=5{,}12\cdot10^{12}$ lần tra, tức $5{,}12$ s.

**Diễn giải.** $5{,}12$ s nhanh gấp 6 lần quét đầy đủ ($30{,}72$ s) nhưng vẫn gấp $512$ lần ngân sách 10 ms.
:::

::: remark Nhận xét 07.29 (Trong thực hành)
Lớp `IndexPQ` của Faiss lưu mã $\lceil m\cdot\mathit{nbits}/8\rceil$ byte, với `M` là số đoạn $m$, và trả khoảng cách xấp xỉ. Lớp `IndexRefineFlat` lấy `k_factor`$\cdot K$ ứng viên từ chỉ mục nén, tính khoảng cách đúng tới từng ứng viên rồi giữ $K$ điểm; lớp này lưu véc-tơ đầy đủ (Faiss wiki, các trang "Lower memory footprint" và "Pre- and post-processing").
:::

::: exercise Bài tập 07.7 (Mã lượng tử hóa véc-tơ của một điểm khác)
Với ba tâm của Ví dụ 07.13 và $y=(0{,}6;1{,}5)$:

- (a) tính ba bình phương khoảng cách, mã và điểm tái dựng của $y$;
- (b) dùng Mệnh đề 07.20 (a) để chặn $|d(q,y)-d(q,\hat y)|$ với mọi truy vấn $q$.
:::

::: hint
$\lVert y-c_2\rVert^2=0{,}6^2+0{,}5^2$.
:::

::: solution
**Câu (a).** $\lVert y-c_0\rVert^2=0{,}36+2{,}25=2{,}61$; $\lVert y-c_1\rVert^2=1{,}96+2{,}25=4{,}21$; $\lVert y-c_2\rVert^2=0{,}36+0{,}25=0{,}61$. Mã 2, $\hat y=c_2=(0;2)$.

**Câu (b).** $|d(q,y)-d(q,\hat y)|\le\lVert y-\hat y\rVert=\sqrt{0{,}61}\approx0{,}781$.

**Kiểm tra lại.** Tọa độ thứ hai của $y$ là $1{,}5>1$ và lớn hơn tọa độ thứ nhất $0{,}6$, nên $y$ nằm trong ô của $c_2$ theo các đường ngăn của Ví dụ 07.13.
:::

::: exercise Bài tập 07.8 (Chấm mã trên bảng $3\times4$)
Bảng tra của một truy vấn với $m=3$, $k^*=4$:

| $T[j,i]$ | $i=0$ | $i=1$ | $i=2$ | $i=3$ |
|---|---|---|---|---|
| $j=1$ | $1$ | $4$ | $0{,}5$ | $2$ |
| $j=2$ | $3$ | $0{,}2$ | $1$ | $5$ |
| $j=3$ | $0{,}7$ | $2$ | $3$ | $0{,}1$ |

- (a) Tính $\widetilde d^2$ của mã $(2,0,3)$.
- (b) Tìm mã có $\widetilde d^2$ nhỏ nhất.
:::

::: hint
Mã $(i_1,i_2,i_3)$ cho $T[1,i_1]+T[2,i_2]+T[3,i_3]$; mỗi hàng chọn độc lập.
:::

::: solution
**Câu (a).** $T[1,2]+T[2,0]+T[3,3]=0{,}5+3+0{,}1=3{,}6$.

**Câu (b).** Mỗi hàng chọn ô nhỏ nhất: $i_1=2$ ($0{,}5$), $i_2=1$ ($0{,}2$), $i_3=3$ ($0{,}1$); mã $(2,1,3)$ cho $0{,}8$.

**Kiểm tra lại.** Mã $(2,1,3)$ chính là mã PQ của $q$, và $0{,}8=\lVert q-\hat q\rVert^2$ theo Mệnh đề 07.24 (a).
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 07.20 (b), vì sao giả thiết khe lớn hơn $2\varepsilon$ chứ không chỉ lớn hơn $\varepsilon$?
2. Trong Ví dụ 07.17, vì sao bảng tra được lập một lần cho cả bốn mã, và mã nào được trả nếu $K=3$?

::: solution Lời giải câu hỏi tự kiểm tra
1. Một điểm trong $\mathcal N_K(q)$ có thể bị đẩy lên $\varepsilon$ và một điểm ngoài bị kéo xuống $\varepsilon$; hai khoảng cách ước lượng không chồng nhau khi $d_{(K)}+\varepsilon<d_{(K+1)}-\varepsilon$, tức khe lớn hơn $2\varepsilon$.
2. Bảng chỉ phụ thuộc $q$ và các bộ mã con, không phụ thuộc mã được chấm. Với $K=3$, thuật toán trả $y_1$ ($0{,}31$), $y_3$ ($6{,}31$), $y_4$ ($7{,}51$).
:::

Quét mã PQ đưa kho mười tỷ véc-tơ về $5{,}12$ TB, vừa 6 TB, nhưng vẫn chấm mọi mã: $5{,}12$ s mỗi truy vấn, gấp $512$ lần 10 ms.

<!-- note-topic-id: lec-07-topic-05 -->
## 5. Cải tiến: tệp đảo trên phần dư (IVF-PQ)

Một lượng tử hóa thô chia kho thành các ô, và truy vấn chỉ chấm mã của vài ô gần $q$.

### 5.1 Tệp đảo

::: example Ví dụ 07.19 (Mười sáu điểm và bốn ô)
**Dữ kiện.** Bốn tâm thô $\mu_0=(2;2)$, $\mu_1=(8;2)$, $\mu_2=(2;8)$, $\mu_3=(8;8)$. Mười sáu điểm: $y_1=(1;1{,}5)$, $y_2=(2{,}5;1)$, $y_3=(4{,}5;3{,}8)$, $y_4=(1{,}5;3{,}2)$, $y_5=(7;1)$, $y_6=(9;1{,}5)$, $y_7=(8{,}5;3)$, $y_8=(6{,}5;2{,}5)$, $y_9=(1;7)$, $y_{10}=(3;7{,}5)$, $y_{11}=(2;9)$, $y_{12}=(3{,}5;8{,}8)$, $y_{13}=(7;7)$, $y_{14}=(9;8{,}5)$, $y_{15}=(8;9{,}2)$, $y_{16}=(6{,}5;8)$. Truy vấn $q=(6;3{,}5)$, $K=3$.

**Gán ô.** Mỗi điểm vào danh sách của tâm gần nhất: $L_0=\{y_1,\ldots,y_4\}$, $L_1=\{y_5,\ldots,y_8\}$, $L_2=\{y_9,\ldots,y_{12}\}$, $L_3=\{y_{13},\ldots,y_{16}\}$. Chẳng hạn $\lVert y_3-\mu_0\rVert^2=9{,}49<\lVert y_3-\mu_1\rVert^2=15{,}49$.

**Chọn ô.** Bình phương khoảng cách từ $q$ tới bốn tâm: $18{,}25$; $6{,}25$; $36{,}25$; $24{,}25$. Ô gần nhất là $L_1$.

**Chấm $L_1$.** Bình phương khoảng cách: $y_8$ ($1{,}25$), $y_7$ ($6{,}5$), $y_5$ ($7{,}25$), $y_6$ ($13$). Kết quả $\{y_8,y_7,y_5\}$.

**Độ thu hồi.** Trong cả kho, ba điểm gần nhất là $y_8$ ($1{,}25$), $y_3$ ($2{,}34$), $y_7$ ($6{,}5$). Điểm $y_3$ nằm trong $L_0$, không được chấm; $\operatorname{recall@}3(q)=2/3$.
:::

::: definition Định nghĩa 07.30 (Tệp đảo)
Cho bộ mã thô $\{\mu_0,\ldots,\mu_{k_c-1}\}\subset\mathbb R^D$ gồm $k_c$ **tâm thô**. **Tệp đảo** (inverted file, IVF) gồm $k_c$ **danh sách đảo**; danh sách $L_i$ chứa các $y\in Y$ có mã lượng tử hóa véc-tơ theo bộ mã thô bằng $i$. Một truy vấn mở $\mathit{nprobe}$ danh sách có tâm gần $q$ nhất và chỉ chấm các điểm trong đó.
:::

Phản ví dụ: chia kho thành $k_c$ phần theo thứ tự chỉ số cho các danh sách cùng cỡ, nhưng không phải tệp đảo theo Định nghĩa 07.30, vì một danh sách không còn gom các điểm gần một tâm.

### 5.2 Phần dư và truy vấn dư

Các tâm thô được học bằng k-means trên tập huấn luyện, như bộ mã của Nhận xét 07.22, nên mọi điểm của $L_i$ nằm quanh $\mu_i$. Lưu hiệu $y-\mu_i$ thay cho $y$ cho phép mọi danh sách dùng chung một lượng tử hóa tích, vì các hiệu này nằm quanh gốc tọa độ dù danh sách nằm ở đâu; các bộ mã con được học bằng k-means trên phần dư của tập huấn luyện (Jégou, Douze và Schmid 2011, §IV.A).

::: proposition Mệnh đề 07.31 (Phần dư và truy vấn dư)
**Giả thiết.** $y\in L_i$; **phần dư** $e(y)=y-\mu_i$; **truy vấn dư** $\tilde q_i=q-\mu_i$; $\hat e$ là điểm tái dựng PQ của $e(y)$ và $\hat y=\mu_i+\hat e$.

**Kết luận.** $\lVert q-y\rVert=\lVert\tilde q_i-e(y)\rVert$; $\lVert q-\hat y\rVert=\lVert\tilde q_i-\hat e\rVert$; $\lVert y-\hat y\rVert=\lVert e(y)-\hat e\rVert$. Do đó khoảng cách bất đối xứng của mã phần dư, tính với $\tilde q_i$, bằng $\lVert q-\hat y\rVert$, và Mệnh đề 07.20 áp dụng với sai số $\lVert e(y)-\hat e\rVert$.
:::

::: proof
Ba đẳng thức có cùng dạng: $q-y=(q-\mu_i)-(y-\mu_i)$, $q-\hat y=(q-\mu_i)-\hat e$, $y-\hat y=(y-\mu_i)-\hat e$. $\square$
:::

::: example Ví dụ 07.20 (Phần dư của $y_8$)
**Dữ kiện.** $y_8=(6{,}5;2{,}5)\in L_1$, $\mu_1=(8;2)$, $\mu_0=(2;2)$, $q=(6;3{,}5)$.

**Phần dư và truy vấn dư.** $e(y_8)=(-1{,}5;0{,}5)$; $\tilde q_1=(-2;1{,}5)$.

**Khoảng cách.** $\lVert\tilde q_1-e(y_8)\rVert^2=0{,}25+1=1{,}25$, đúng $\lVert q-y_8\rVert^2$.

**Truy vấn dư sai.** Dùng $\tilde q_0=(4;1{,}5)$ của danh sách $L_0$ cho $\lVert\tilde q_0-e(y_8)\rVert^2=30{,}25+1=31{,}25$: truy vấn dư phải tính lại cho từng danh sách được mở.
:::

![Phần dư e(y8) đi từ μ1 tới y8; hai truy vấn dư đi từ μ1 và μ0 tới q.](img/lec-07/note-tep-dao-du.svg)

Trên hình, cùng điểm $y_8$ nhưng mỗi danh sách mở dùng truy vấn dư riêng của nó.

### 5.3 Truy vấn tệp đảo trên phần dư

::: algorithm Thuật toán 07.32 (Truy vấn tệp đảo trên phần dư: TÌM-IVF-PQ, CHỌN-DANH-SÁCH)
**Đầu vào.** Truy vấn $q$; số $K$; số danh sách mở $1\le\mathit{nprobe}\le k_c$; tâm thô $\mu_0,\ldots,\mu_{k_c-1}$; danh sách $L_i$ gồm các cặp (mã định danh $t$, mã PQ của $e(y_t)$); bộ mã con $\mathcal C_1,\ldots,\mathcal C_m$ chung cho mọi danh sách.

**Đầu ra.** $K$ mã định danh có $\lVert q-\hat y_t\rVert$ nhỏ nhất trong các danh sách được mở.

**Giả thiết.** LẬP-BẢNG-TRA, CHẤM-MÃ như Thuật toán 07.27; GIỮ-K-NHỎ-NHẤT như Thuật toán 07.2.

**Các bước.**

- TÌM-IVF-PQ($q$, $K$, $\mathit{nprobe}$):
  1. *chọn danh sách:* $P\leftarrow$ CHỌN-DANH-SÁCH($q$, $\mu$, $\mathit{nprobe}$); $H\leftarrow$ cấu trúc heap rỗng.
  2. Với mỗi $i\in P$:
     1. *dời truy vấn:* $\tilde q_i\leftarrow q-\mu_i$;
     2. *lập bảng:* $T\leftarrow$ LẬP-BẢNG-TRA($\tilde q_i$, $\mathcal C_1,\ldots,\mathcal C_m$);
     3. với mỗi $(t,\mathit{ma})\in L_i$: *chấm mã:* $\delta\leftarrow$ CHẤM-MÃ($T$, $\mathit{ma}$); *giữ:* GIỮ-K-NHỎ-NHẤT($H$, $t$, $\delta$, $K$).
  3. *sắp kết quả:* trả các mã định danh của $H$ theo cặp tăng dần.
- CHỌN-DANH-SÁCH($q$, $\mu$, $\mathit{nprobe}$): với $i=0,\ldots,k_c-1$, gọi GIỮ-K-NHỎ-NHẤT($H_\mu$, $i$, $\lVert q-\mu_i\rVert^2$, $\mathit{nprobe}$); trả các chỉ số của $H_\mu$, gần trước.

**Dừng.** Vòng lặp theo $i\in P$ có $\mathit{nprobe}$ lượt, mỗi lượt duyệt một danh sách hữu hạn.

**Trường hợp biên.** Với $\mathit{nprobe}=k_c$, mọi mã được chấm. Danh sách rỗng không thêm gì vào $H$. Nếu các danh sách mở chứa ít hơn $K$ điểm, kết quả có ít hơn $K$ mã định danh.

**Chi phí.** Chọn danh sách $k_cD$ phép nhân cộng; lập bảng $\mathit{nprobe}\cdot k^*D$; chấm mã $m\sum_{i\in P}|L_i|$ lần tra; $O(n_c\log K)$ thao tác heap với $n_c=\sum_{i\in P}|L_i|$.
:::

::: example Ví dụ 07.21 (Mở hai danh sách)
**Dữ kiện.** Mười sáu điểm, bốn tâm và $q=(6;3{,}5)$ của Ví dụ 07.19; $K=3$, $\mathit{nprobe}=2$. Giả sử mã phần dư tái dựng đúng ($\hat e=e$), nên mỗi giá trị chấm là bình phương khoảng cách đúng (Mệnh đề 07.31).

**Chọn danh sách.** $\mu_1$ ($6{,}25$) và $\mu_0$ ($18{,}25$): $P=(1,0)$.

**Chấm $L_1$ với $\tilde q_1=(-2;1{,}5)$.** $y_5$ ($7{,}25$), $y_6$ ($13$), $y_7$ ($6{,}5$), $y_8$ ($1{,}25$). $H=\{y_8,y_7,y_5\}$.

**Chấm $L_0$ với $\tilde q_0=(4;1{,}5)$.** $y_1$ ($29$), $y_2$ ($18{,}5$), $y_3$ ($2{,}34$) thay $y_5$, $y_4$ ($20{,}34$).

**Kết quả.** $\{y_8,y_3,y_7\}$ sau 8 lần chấm, đúng $\mathcal N_3(q)$: $\operatorname{recall@}3(q)=1$.
:::

![Bốn tâm thô chia mặt phẳng thành bốn ô L0 đến L3; với nprobe bằng 2, chỉ L1 và L0 được mở.](img/lec-07/tep-dao.svg)

Mở thêm $L_0$ đưa $y_3$ vào tập được chấm; hai ô viền nét đứt không được mở.

**Cài đặt.** `danh_sach[i]` là danh sách cặp (mã định danh, mã PQ của phần dư); `tam` là danh sách tâm thô. Phần cuối tái hiện Ví dụ 07.21: bộ mã một đoạn chứa đúng mười sáu phần dư, nên mã tái dựng đúng.

```python fold
def chon_danh_sach(q, tam, nprobe):
    """CHỌN-DANH-SÁCH: chỉ số của nprobe tâm thô gần q nhất, gần trước."""
    H = []
    for i, mu in enumerate(tam):
        giu_k_nho_nhat(H, i, binh_phuong(q, mu), nprobe)
    return [-b for a, b in sorted(H, reverse=True)]


def tim_ivf_pq(q, K, nprobe, tam, danh_sach, bo_ma):
    """TÌM-IVF-PQ: K cặp (khoảng cách bình phương ước lượng, mã định danh) nhỏ nhất."""
    H = []
    for i in chon_danh_sach(q, tam, nprobe):         # chọn danh sách
        q_du = [a - b for a, b in zip(q, tam[i])]    # dời truy vấn
        T = lap_bang_tra(q_du, bo_ma)                # lập bảng
        for t, ma in danh_sach[i]:
            giu_k_nho_nhat(H, t, cham_ma(T, ma), K)  # chấm mã, giữ
    return sorted((-a, -b) for a, b in H)            # sắp kết quả


tam = [(2, 2), (8, 2), (2, 8), (8, 8)]
P = [(1, 1.5), (2.5, 1), (4.5, 3.8), (1.5, 3.2), (7, 1), (9, 1.5), (8.5, 3), (6.5, 2.5),
     (1, 7), (3, 7.5), (2, 9), (3.5, 8.8), (7, 7), (9, 8.5), (8, 9.2), (6.5, 8)]
du = [tuple(a - b for a, b in zip(y, tam[t // 4])) for t, y in enumerate(P)]   # phần dư
danh_sach = [[(t + 1, (t,)) for t in range(4 * i, 4 * i + 4)] for i in range(4)]
print(tim_ivf_pq((6, 3.5), 3, 2, tam, danh_sach, [du]))   # y8 1.25; y3 2.34; y7 6.5
```

::: proposition Mệnh đề 07.33 (Tính đúng và chi phí của truy vấn tệp đảo)
**Giả thiết.** Như Thuật toán 07.32; $n_c=\sum_{i\in P}|L_i|$.

**Kết luận.**

- (a) Thuật toán trả $K$ điểm có $\lVert q-\hat y\rVert$ nhỏ nhất trong các danh sách mở; một hàng xóm thật bị thiếu khi danh sách chứa nó không được mở, hoặc khi khoảng cách ước lượng xếp nó sau $K$ điểm khác.
- (b) Chi phí là $k_cD+\mathit{nprobe}\cdot k^*D+m\,n_c$ phép tính, cộng $O(n_c\log K)$ thao tác heap. Khi các danh sách cân bằng, $|L_i|=N/k_c$ và $n_c=\mathit{nprobe}\cdot N/k_c$.
:::

::: proof
(a) Theo Mệnh đề 07.31, CHẤM-MÃ trên $T$ của $\tilde q_i$ trả $\lVert q-\hat y_t\rVert^2$ cho mọi $t\in L_i$; bất biến của Mệnh đề 07.3 trên dãy các điểm của các danh sách mở cho $H$ gồm $K$ cặp nhỏ nhất. Điểm ngoài các danh sách mở không bao giờ được chấm. (b) Cộng chi phí của ba bước theo khối Chi phí của Thuật toán 07.32. $\square$
:::

::: example Ví dụ 07.22 (Tệp đảo trên phần dư cho kho mười tỷ véc-tơ)
**Dữ kiện.** $N=10^{10}$, $D=3072$; $k_c=10^5$ danh sách cân bằng, $\mathit{nprobe}=64$; $m=512$, $k^*=256$; mã định danh 8 byte; máy $10^{12}$ phép tính mỗi giây.

**Chọn danh sách.** $k_cD=3{,}072\cdot10^8$.

**Lập bảng.** $64\cdot256\cdot3072\approx5{,}03\cdot10^7$.

**Chấm mã.** $n_c=64\cdot10^{10}/10^5=6{,}4\cdot10^6$ mã, tức $0{,}064\%$ kho; $512\cdot6{,}4\cdot10^6\approx3{,}277\cdot10^9$ lần tra.

**Thời gian.** Tổng $\approx3{,}63\cdot10^9$ phép tính, khoảng $3{,}63$ ms.

**Bộ nhớ.** Danh sách $(512+8)\cdot10^{10}=5{,}2$ TB; tâm thô $10^5\cdot3072\cdot4\approx1{,}23$ GB; tổng dưới 6 TB.
:::

::: remark Nhận xét 07.34 (Trong thực hành)
Trong lớp `IndexIVFPQ` của Faiss, `nlist` là $k_c$, `nprobe` là số danh sách mở, và mỗi phần tử danh sách chiếm $\lceil m\cdot\mathit{nbits}/8\rceil+8$ byte, với `M` là số đoạn $m$; với $\mathit{nbits}=8$, đó là $m+8$ byte. Với chỉ mục không nén `IndexIVFFlat`, `nprobe` bằng `nlist` cho cùng kết quả với quét đầy đủ, và thời gian tăng gần tuyến tính theo `nprobe` (Faiss wiki, "Faiss indexes", "Faster search").
:::

::: exercise Bài tập 07.9 (Số danh sách mở và độ thu hồi)
Dùng mười sáu điểm và truy vấn $q=(6;3{,}5)$ của Ví dụ 07.19; khoảng cách chấm bằng khoảng cách đúng như Ví dụ 07.21. Sáu điểm gần $q$ nhất của kho, theo thứ tự, là $y_8,y_3,y_7,y_5,y_6,y_{13}$. Ghi danh sách mở, số mã được chấm, kết quả và độ thu hồi khi:

- (a) $K=4$, $\mathit{nprobe}=1$;
- (b) $K=6$, $\mathit{nprobe}=2$;
- (c) $K=6$, $\mathit{nprobe}=3$.
:::

::: hint
Các tâm theo thứ tự gần $q$, kèm bình phương khoảng cách: $\mu_1$ ($6{,}25$), $\mu_0$ ($18{,}25$), $\mu_3$ ($24{,}25$), $\mu_2$ ($36{,}25$).
:::

::: solution
**Câu (a).** Mở $L_1$, chấm 4 mã: $y_8$ ($1{,}25$), $y_7$ ($6{,}5$), $y_5$ ($7{,}25$), $y_6$ ($13$). Kết quả là cả $L_1$; $\operatorname{recall@}4(q)=3/4$, thiếu $y_3\in L_0$.

**Câu (b).** Mở $L_1$, $L_0$, chấm 8 mã; $L_0$ cho $y_3$ ($2{,}34$), $y_2$ ($18{,}5$), $y_4$ ($20{,}34$), $y_1$ ($29$). Sáu điểm đầu $y_8,y_3,y_7,y_5,y_6,y_2$; $\operatorname{recall@}6(q)=5/6$, thiếu $y_{13}\in L_3$.

**Câu (c).** Mở thêm $L_3$, chấm 12 mã; $L_3$ cho $y_{13}$ ($13{,}25$), $y_{16}$ ($20{,}5$), $y_{14}$ ($34$), $y_{15}$ ($36{,}49$). Sáu điểm đầu $y_8,y_3,y_7,y_5,y_6,y_{13}$; $\operatorname{recall@}6(q)=1$.

**Kiểm tra lại.** Khi khoảng cách chấm là khoảng cách đúng, Mệnh đề 07.4 (b) với $V$ là các điểm đã chấm cho độ thu hồi $|V\cap\mathcal N_K(q)|/K$: $3/4$, $5/6$, $6/6$.
:::

::: exercise Bài tập 07.10 (Chẩn đoán độ thu hồi thấp)
Một chỉ mục tệp đảo trên phần dư trả 10 mã định danh cho truy vấn $q$ với $K=10$; véc-tơ gốc nằm ở bộ nhớ ngoài. Trong 10 hàng xóm thật: 6 có trong kết quả; 3 nằm ở các danh sách không mở; 1 nằm ở một danh sách được mở nhưng xếp hạng 14 theo khoảng cách ước lượng.

- (a) Tính $\operatorname{recall@}10(q)$.
- (b) Xếp 4 hàng xóm bị thiếu theo hai nguyên nhân của Mệnh đề 07.33 (a).
- (c) Tính độ thu hồi sau khi đọc véc-tơ gốc của 20 ứng viên đầu và xếp hạng lại bằng khoảng cách đúng.
- (d) Nêu tham số phải đổi để tìm lại 3 hàng xóm còn lại.
:::

::: hint
Ở câu (c), áp dụng Mệnh đề 07.4 (b) với $V$ là 20 ứng viên.
:::

::: solution
**Câu (a).** $\operatorname{recall@}10(q)=6/10$.

**Câu (b).** Ba điểm thiếu vì danh sách chứa chúng không được mở; một điểm thiếu vì bị xếp hạng 14 theo khoảng cách ước lượng.

**Câu (c).** 20 ứng viên đầu chứa 7 hàng xóm thật (6 điểm đã trả và điểm hạng 14). Mệnh đề 07.4 (b) với $V$ là 20 ứng viên cho độ thu hồi $7/10$.

**Câu (d).** Tăng $\mathit{nprobe}$ để các danh sách chứa 3 điểm đó được mở; xếp hạng lại không tìm được điểm chưa từng được chấm.

**Kiểm tra lại.** Xếp hạng lại tốn thêm 20 khoảng cách đúng, $20D$ phép nhân cộng, cộng 20 lần đọc véc-tơ gốc; tăng $\mathit{nprobe}$ tăng $n_c$ theo Mệnh đề 07.33 (b).
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 07.33 (a), vì sao bảng tra phải lập lại cho mỗi danh sách mở thay vì lập một lần cho $q$?
2. Kho $N=10^9$ véc-tơ có $k_c=32\,000$ danh sách cân bằng, $\mathit{nprobe}=16$, $m=8$. Tính số mã được chấm, số lần tra, và tỷ lệ so với quét mã toàn kho.

::: solution Lời giải câu hỏi tự kiểm tra
1. Mã của $L_i$ mã hóa phần dư $e(y)=y-\mu_i$, và Mệnh đề 07.31 chỉ cho $\lVert q-\hat y\rVert$ khi đo từ $\tilde q_i=q-\mu_i$; mỗi danh sách có một $\mu_i$ riêng, nên một bảng riêng. Ví dụ 07.20 cho $31{,}25$ thay cho $1{,}25$ khi dùng nhầm bảng.
2. $16\cdot10^9/32\,000=500\,000$ mã; $8\cdot500\,000=4\cdot10^6$ lần tra; quét toàn kho cần $8\cdot10^9$ lần tra, gấp $2\,000=k_c/\mathit{nprobe}$ lần.
:::

Với danh sách cân bằng, tệp đảo trên phần dư cho kho mười tỷ véc-tơ khoảng $3{,}63$ ms và $5{,}2$ TB, cả hai trong ngân sách; con số này dựa trên giả thiết $|L_i|=N/k_c$, và độ thu hồi chỉ biết được khi đo.

<!-- note-topic-id: lec-07-topic-06 -->
## 6. Chọn chỉ mục theo ngân sách thời gian và bộ nhớ

Kho mở đầu có 6 TB và 10 ms cho mỗi truy vấn $K=10$; năm phương pháp của chương và Bài 06 cần từ khoảng $3{,}63$ ms tới $30{,}72$ s và từ 512 tới hơn 12 288 byte mỗi véc-tơ. Tham số lấy từ các ví dụ: $M_{\max0}=32$, $M_{\max}=16$ cho đồ thị phân tầng (Ví dụ 07.12); $m=512$, $k^*=256$ cho lượng tử hóa tích (Ví dụ 07.15); $k_c=10^5$, $\mathit{nprobe}=64$ cho tệp đảo (Ví dụ 07.22). Với băm nhạy cảm cục bộ, $b$ là số nhóm, mỗi nhóm một bảng băm lưu một mã định danh 8 byte cho mỗi véc-tơ.

| Phương pháp | Phép đo mỗi truy vấn | Byte mỗi véc-tơ | Bảo đảm | Nguồn thiếu hàng xóm |
|---|---|---|---|---|
| Quét đầy đủ (Thuật toán 07.2) | $N$ khoảng cách đúng; $30{,}72$ s | $12\,288$ | trả đúng $\mathcal N_K(q)$ | không có |
| Băm nhạy cảm cục bộ (Thuật toán 06.23) | $n_c$ ứng viên, khoảng cách đúng | $12\,288+8b$ | điểm cách $q$ không quá $d_1$ thành ứng viên với xác suất ít nhất $1-(1-p_1^r)^b$ (Mệnh đề 06.24 (a), (b)); với khoảng cách Euclid, họ chiếu có dịch có $p_1>p_2$ nhưng $p_1$, $p_2$ không có dạng đóng đơn giản (Nhận xét 06.39) | điểm không chung thùng với $q$ ở nhóm nào |
| Đồ thị phân tầng (Thuật toán 07.13) | $\lvert V_0\rvert$ cộng các tầng trên, khoảng cách đúng | tối đa khoảng $12\,553$ (kỳ vọng) | đứng đầu trong các điểm đã đo (Hệ quả 07.14) | điểm không được đo |
| Quét mã PQ (Thuật toán 07.27) | $N$ mã; $5{,}12$ s | $512$ | sai lệch không vượt $d(y,\hat y)$ (Mệnh đề 07.20) | khoảng cách ước lượng |
| Tệp đảo trên phần dư (Thuật toán 07.32) | $\mathit{nprobe}\cdot N/k_c$ mã; khoảng $3{,}63$ ms | $520$ | như quét mã PQ trên các danh sách mở | danh sách không mở và khoảng cách ước lượng |

Độ thu hồi phụ thuộc dữ liệu, nên được đo trên cùng tập truy vấn và cùng $K$. Chọn chỉ mục theo thứ tự:

1. loại phương pháp vượt bộ nhớ;
2. loại phương pháp vượt thời gian;
3. chỉnh $ef$ hoặc $\mathit{nprobe}$ tới khi độ thu hồi đo được đạt ngưỡng.

Với 6 TB, ba phương pháp của bảng giữ véc-tơ gốc trong bộ nhớ trong bị loại; quét mã PQ bị loại vì $5{,}12$ s. Đồ thị lân cận vẫn dùng được cho bài toán 2 khi đồ thị và véc-tơ gốc nằm trên SSD, còn bộ nhớ trong chỉ giữ mã nén, khoảng 32 byte mỗi véc-tơ. Mỗi bước đi đọc danh sách kề từ SSD và chọn láng giềng gần $q$ nhất bằng khoảng cách tới mã nén, như hệ DiskANN (Simhadri 2023, bài 9, tr.35).

::: exercise Bài tập 07.11 (Tệp đảo trên phần dư trong 3 TB)
Kho mở đầu, tệp đảo trên phần dư với $k^*=256$, mã định danh 8 byte, $k_c=10^5$, $\mathit{nprobe}=64$, danh sách cân bằng; ngân sách cho các danh sách 3 TB; máy $10^{12}$ phép tính mỗi giây.

- (a) Tìm số đoạn $m$ lớn nhất, với $m$ chia hết $3072$, để các danh sách vừa ngân sách.
- (b) Với $m$ đó, tính dung lượng các danh sách và thời gian một truy vấn theo Mệnh đề 07.33 (b).
:::

::: hint
Mỗi phần tử danh sách chiếm $m+8$ byte; ước của $3072=2^{10}\cdot3$ có dạng $2^a$ hoặc $3\cdot2^a$.
:::

::: solution
**Câu (a).** $(m+8)\cdot10^{10}\le3\cdot10^{12}$ cho $m\le292$. Các ước của 3072 quanh 292 là 256 và 384; vậy $m=256$, mỗi đoạn 12 chiều.

**Câu (b).** Dung lượng $(256+8)\cdot10^{10}=2{,}64$ TB. Phép tính: $3{,}072\cdot10^8+5{,}03\cdot10^7+256\cdot6{,}4\cdot10^6\approx3{,}072\cdot10^8+5{,}03\cdot10^7+1{,}638\cdot10^9\approx2{,}0\cdot10^9$, khoảng $2{,}0$ ms.

**Kiểm tra lại.** Hai số hạng đầu không phụ thuộc $m$; số hạng chấm mã bằng một nửa của Ví dụ 07.22 vì $m$ giảm một nửa. Mỗi đoạn 12 chiều chỉ có 256 tâm, nên độ thu hồi phải đo lại.
:::

**Câu hỏi tự kiểm tra.**

1. Ngân sách đổi thành 200 TB và 10 ms.
   - (a) Phương pháp nào trong bảng vừa bộ nhớ?
   - (b) Cần đo thêm gì trước khi chọn?
2. Vì sao hai chỉ mục có cùng $3{,}63$ ms trong mô hình đếm vẫn có thể cho độ thu hồi khác nhau?

::: solution Lời giải câu hỏi tự kiểm tra
1. (a) Cả năm phương pháp vừa 200 TB (băm nhạy cảm cục bộ khi $b\le964$). (b) Quét đầy đủ ($30{,}72$ s) và quét mã PQ ($5{,}12$ s) vượt 10 ms; với băm nhạy cảm cục bộ, đồ thị phân tầng và tệp đảo, cần đo độ thu hồi và thời gian thực trên cùng tập truy vấn.
2. Mô hình chỉ đếm phép tính; độ thu hồi phụ thuộc hàng xóm thật nằm trong danh sách nào và sai số tái dựng trên dữ liệu cụ thể (Mệnh đề 07.33 (a)).
:::

Trong năm phương pháp của bảng, chỉ tệp đảo trên phần dư vừa cả 6 TB và 10 ms, với $5{,}2$ TB và khoảng $3{,}63$ ms; độ thu hồi của nó vẫn phải đo.

<!-- note-topic-id: lec-07-topic-07 -->
<!-- note-collapsed -->
## Đọc thêm: số phép đo logarit và chọn láng giềng đa dạng

**Số phép đo dưới giả thiết lý tưởng.** Ô Voronoi của $y\in Y_h$ là tập các điểm của $\mathbb R^D$ gần $y$ hơn mọi điểm khác của $Y_h$; đồ thị Delaunay của $Y_h$ nối hai điểm khi ô Voronoi của chúng có chung biên.

::: proposition Mệnh đề 07.35 (Số phép đo của truy vấn đồ thị phân tầng; Malkov và Yashunin 2020, §4.2.1)
**Giả thiết.**

- (i) Tầng rút theo Mệnh đề 07.15, độc lập với nhau và với vị trí các điểm.
- (ii) Mỗi $G_h$ là đồ thị Delaunay của $Y_h$, nên đi tham lam trên $G_h$ dừng ở điểm của $Y_h$ gần $q$ nhất.
- (iii) Bậc các đỉnh trên đường đi bị chặn bởi một hằng số $\Delta$ không phụ thuộc $N$.

**Kết luận.** Kỳ vọng số bước ở mỗi tầng không quá $1/\rho$, số tầng kỳ vọng là $O(\log_{1/\rho}N)$, và kỳ vọng số phép đo của Thuật toán 07.13 với $ef=1$ là $O\big(\Delta\,\rho^{-1}\log_{1/\rho}N\big)$.
:::

::: proof
Theo (ii), tầng $h$ đi từ điểm xuất phát $s_h$, điểm gần $q$ nhất của $Y_{h+1}$, tới điểm gần $q$ nhất của $Y_h$. Mọi điểm sau $s_h$ trên đường đi gần $q$ hơn hẳn $s_h$, nên số bước không vượt số điểm của $Y_h$ đứng trước mọi điểm của $Y_{h+1}$ khi xếp theo khoảng cách tới $q$. Cho trước $Y_h$, theo (i) mỗi điểm của $Y_h$ thuộc $Y_{h+1}$ với xác suất $\rho$, độc lập, nên số điểm đứng trước điểm đầu tiên thuộc $Y_{h+1}$ có phân phối hình học với kỳ vọng $(1-\rho)/\rho\le1/\rho$. Theo Mệnh đề 07.15 (b), $\Pr[Y_h\ne\varnothing]\le\mathbb E|Y_h|=N\rho^h$; với $h_0=\lceil\log_{1/\rho}N\rceil$ thì $N\rho^{h_0}\le1$, nên
$$
\mathbb E[L]=\sum_{h\ge1}\Pr[L\ge h]\le h_0+\sum_{j\ge1}\rho^j=\lceil\log_{1/\rho}N\rceil+\frac{\rho}{1-\rho}.
$$
Mỗi bước đo tối đa $\Delta$ láng giềng theo (iii). $\square$
:::

Đồ thị do Thuật toán 07.16 dựng chỉ xấp xỉ đồ thị Delaunay, nên (ii) cần kiểm trên dữ liệu. Bậc trung bình của đồ thị Delaunay tăng theo hàm mũ của số chiều (Malkov và Yashunin 2020, §4.2.1), nên với $D$ lớn hằng số $\Delta$ của (iii) làm cận quá lớn để dùng; tỷ lệ logarit được kiểm bằng thực nghiệm ở số chiều thấp (§4.2.2).

**Chọn láng giềng đa dạng.** CHỌN-LÁNG-GIỀNG của Thuật toán 07.16 nối $x$ với $M$ đỉnh gần nhất. Khi các đỉnh gần nhất cùng nằm một phía của $x$, các cạnh mới cùng chỉ một hướng, và một truy vấn ở phía kia không có cạnh nào từ $x$ dẫn về phía nó. Trên dữ liệu phân cụm, tìm kiếm khi đó kẹt ở biên các cụm và độ thu hồi thấp. Quy tắc chọn đa dạng nhận một ứng viên chỉ khi nó gần $x$ hơn gần mọi láng giềng đã nhận; hnswlib dùng quy tắc này khi chèn (Malkov và Yashunin 2020, §4.1; hnswlib, `hnswalg.h`).

::: algorithm Thuật toán 07.36 (Chọn láng giềng đa dạng: CHỌN-ĐA-DẠNG; Malkov và Yashunin 2020, Thuật toán 4)
**Đầu vào.** Điểm $x$; tập ứng viên $W$; số $M\ge1$.

**Đầu ra.** Tập $\Gamma\subseteq W$ gồm tối đa $M$ láng giềng.

**Giả thiết.** $d$ là khoảng cách Euclid.

**Các bước.**

- CHỌN-ĐA-DẠNG($x$, $W$, $M$):
  1. *sắp ứng viên:* $\Gamma\leftarrow\varnothing$; xét các $y\in W$ theo $d(y,x)$ tăng dần.
  2. *nhận hoặc loại:* nhận $y$ vào $\Gamma$ khi $d(y,x)<d(y,u)$ với mọi $u\in\Gamma$; dừng khi $|\Gamma|=M$.
  3. *trả kết quả:* trả $\Gamma$.

**Dừng.** Nhiều nhất $|W|$ lượt.

**Trường hợp biên.** Ứng viên đầu luôn được nhận; $\Gamma$ có thể có ít hơn $M$ phần tử.

**Chi phí.** Sắp $W$ tốn $O(|W|\log|W|)$; tối đa $|W|M$ khoảng cách $d(y,u)$, mỗi khoảng cách $D$ phép nhân cộng; các khoảng cách $d(y,x)$ có sẵn từ TÌM-TRÊN-TẦNG.
:::

::: example Ví dụ 07.23 (Hai láng giềng cho $x=(0;0)$)
**Dữ kiện.** $x=(0;0)$, $M=2$; ứng viên $v_1=(2;0{,}3)$, $v_2=(2{,}6;0{,}9)$, $v_3=(2{,}4;-0{,}6)$, $v_4=(-3;0{,}5)$.

**Sắp ứng viên.** $d(v_1,x)\approx2{,}022$; $d(v_3,x)\approx2{,}474$; $d(v_2,x)\approx2{,}751$; $d(v_4,x)\approx3{,}041$.

**Nhận hoặc loại.** Nhận $v_1$. Loại $v_3$: $d(v_3,v_1)\approx0{,}985<2{,}474$. Loại $v_2$: $d(v_2,v_1)\approx0{,}849<2{,}751$. Nhận $v_4$: $d(v_4,v_1)\approx5{,}004>3{,}041$.

**Trả kết quả.** $\Gamma=\{v_1,v_4\}$ ở hai phía của $x$, trong khi hai đỉnh gần nhất $\{v_1,v_3\}$ cùng một phía.
:::

![Bốn ứng viên của x: hai đỉnh gần nhất v1, v3 cùng một phía; quy tắc đa dạng chọn v1 và v4 ở hai phía.](img/lec-07/note-lan-can-da-dang.svg)

Quy tắc đa dạng giữ một cạnh về mỗi phía của $x$.

<!-- note-topic-id: lec-07-topic-08 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 07.1 (Truy hồi ngữ nghĩa trên mười tỷ véc-tơ với 6 TB và 10 ms)
**Bài toán và dữ liệu.** Kho mở đầu Mục 1: $N=10^{10}$ véc-tơ nhúng $D=3072$ chiều; 6 TB; 10 ms; cần $K=10$ đoạn văn bản.

**Kiểm giả thiết.** Ví dụ 07.22 dùng giả thiết danh sách cân bằng của Mệnh đề 07.33 (b); giả thiết này phải đo trên kho thật.

**Áp dụng.** Trong năm phương pháp của bảng ở Mục 6, chỉ tệp đảo trên phần dư với $k_c=10^5$, $\mathit{nprobe}=64$, $m=512$ vừa cả hai ngân sách: $5{,}2$ TB cộng $1{,}23$ GB tâm thô, khoảng $3{,}63$ ms.

**Chọn tham số.** Giá trị $\mathit{nprobe}$ được chọn bằng cách đo $\overline{\operatorname{recall@}10}$ trên một tập truy vấn đại diện với vài giá trị và lấy giá trị nhỏ nhất đạt ngưỡng.
:::

::: application Tình huống 07.2 (Tệp đảo trên dữ liệu tổng hợp với danh sách lệch)
**Bài toán và dữ liệu.** Sổ thực hành Princeton COS 597A về lượng tử hóa dùng dữ liệu tổng hợp 64 chiều: $10^6$ véc-tơ huấn luyện, kho $N=10^4$ véc-tơ và 100 truy vấn cùng phân phối với kho. Bộ $k_c=4096$ tâm thô được học bằng k-means trên tập huấn luyện, không trên kho; $\mathit{nprobe}=13$. Số đo là trung bình 106 khoảng cách tới véc-tơ kho mỗi truy vấn (Liberty và Douze 2023, sổ thực hành, ô 2, 6–7, 35–38).

**Kiểm giả thiết.** Mệnh đề 07.33 (b) giả thiết $|L_i|=N/k_c\approx2{,}44$. Mỗi danh sách được mở chứa trung bình $106/13\approx8{,}15$ véc-tơ, gấp khoảng $3{,}34$ lần, nên giả thiết cân bằng không thỏa trên các danh sách mà truy vấn mở.

**Áp dụng.** Công thức cân bằng dự đoán $13\cdot10^4/4096\approx31{,}74$ khoảng cách thay cho $106$, vì danh sách lớn được mở thường hơn. Nếu truy vấn rơi vào danh sách $L_i$ với xác suất $|L_i|/N$, kỳ vọng cỡ danh sách chứa truy vấn là
$$
\sum_i\frac{|L_i|}{N}\,|L_i|=\frac{\sum_i|L_i|^2}{N}\ge\frac{N}{k_c},
$$
vì bất đẳng thức Cauchy–Schwarz cho $N^2=\big(\sum_i|L_i|\big)^2\le k_c\sum_i|L_i|^2$; dấu bằng xảy ra khi và chỉ khi mọi danh sách cùng cỡ. Cộng $4096$ khoảng cách chọn danh sách, mỗi truy vấn tốn $4\,202$ khoảng cách, ít hơn quét đầy đủ $10^4$ khoảng cách chỉ $2{,}38$ lần.

**Diễn giải.** Phần (a) của Mệnh đề 07.33 vẫn đúng; phần (b) chỉ dùng được sau khi đo cỡ các danh sách được mở trên tập truy vấn.
:::

<!-- note-topic-id: lec-07-topic-09 -->
## Tóm tắt chương

- Quét đầy đủ kho mười tỷ véc-tơ cần $30{,}72$ s và $122{,}88$ TB, so với ngân sách 10 ms và 6 TB (Mệnh đề 07.3); tìm gần đúng được đo bằng độ thu hồi tại $K$ (Định nghĩa 07.1).
- Xếp hạng bằng khoảng cách đúng trên tập đã đo $V$ cho $\operatorname{recall@}K(q)=|V\cap\mathcal N_K(q)|/K$ (Mệnh đề 07.4).
- Tìm kiếm chùm trả $\min(ef,|V|)$ đỉnh tốt nhất trong tập đã đo $V$, và đỉnh đầu là cực tiểu cục bộ (Mệnh đề 07.9, Hệ quả 07.10).
- Đồ thị phân tầng thêm các tầng thưa với $\Pr[\ell\ge h]=\rho^h$ (Mệnh đề 07.15) nhưng giữ véc-tơ gốc: tối đa khoảng $125{,}5$ TB (Mệnh đề 07.18).
- Lượng tử hóa tích cho $\widetilde d(q,y)^2=\sum_jT[j,i_j]$, tức $m$ lần tra mỗi mã (Mệnh đề 07.26), với sai lệch không vượt $d(y,\hat y)$ (Mệnh đề 07.20).
- Tệp đảo trên phần dư chấm mã của $\mathit{nprobe}$ danh sách, mỗi danh sách với truy vấn dư riêng (Mệnh đề 07.31); với danh sách cân bằng, khoảng $3{,}63$ ms và $5{,}2$ TB (Mệnh đề 07.33).
- Chọn chỉ mục: loại theo bộ nhớ, loại theo thời gian, rồi chỉnh $ef$ hoặc $\mathit{nprobe}$ theo độ thu hồi đo được.

**Câu hỏi ôn cuối chương.**

1. Một chỉ mục đo $V$ gồm $5\cdot10^6$ véc-tơ và trả 10 điểm tốt nhất của $V$ theo khoảng cách đúng; $V$ chứa 8 trong 10 hàng xóm thật. Tính độ thu hồi và chi phí đo, với $D=3072$.
2. Giải thích vì sao Thuật toán 07.8 với $ef=3$ tìm được $\mathrm z$ trên đồ thị bảy đỉnh còn $ef=2$ thì không, theo bước *kiểm dừng*.
3. Với $m=256$, $k^*=256$, $D=3072$, tính số byte mỗi mã, số ô bảng tra và số phép nhân cộng để lập bảng.
4. Tệp đảo trên phần dư thiếu hàng xóm.
   - (a) Nêu hai nguồn gây thiếu.
   - (b) Mỗi nguồn được giảm bằng cách nào?

::: solution Lời giải câu hỏi ôn cuối chương
1. Mệnh đề 07.4 cho $8/10$; chi phí ít nhất $5\cdot10^6\cdot3072\approx1{,}54\cdot10^{10}$ phép nhân cộng.
2. Với $ef=2$, ở lượt 4, $\mathrm a{:}7=f\prec\mathrm s{:}8$ nên thuật toán dừng (Ví dụ 07.7); với $ef=3$, $\mathrm s=f$ được mở rộng và dẫn tới $\mathrm t,\mathrm u,\mathrm z$ (Ví dụ 07.6).
3. 256 byte; $256\cdot256=65\,536$ ô; $k^*D=786\,432$ phép nhân cộng.
4. (a) Danh sách chứa hàng xóm không được mở, hoặc hàng xóm bị xếp sau $K$ điểm khác theo khoảng cách ước lượng (Mệnh đề 07.33 (a)). (b) Nguồn thứ nhất giảm khi tăng $\mathit{nprobe}$; nguồn thứ hai giảm khi xếp hạng lại vài ứng viên đầu bằng véc-tơ gốc (Mệnh đề 07.4 (b)).
:::

<!-- note-topic-id: lec-07-topic-10 -->
## Bài tập củng cố

Bài tập củng cố, kèm gợi ý và lời giải, nằm trong [tệp bài tập Bài 07](material-viewer.html?doc=materials/lec-07/exercises.md&deck=lecture-07-chi-muc-hang-xom-gan-dung.html).

<!-- note-topic-id: lec-07-topic-11 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

- Malkov, Yu. A. và Yashunin, D. A. (2020). *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*, IEEE TPAMI 42(4); arXiv 1603.09320 (v4). Thuật toán 1–5: Mục 2–3, Thuật toán 07.36; §4.1, §4.2.3: Nhận xét 07.19; §4.1, §4.2.1–4.2.2: vùng đọc thêm.
- Jégou, H., Douze, M. và Schmid, C. (2011). *Product Quantization for Nearest Neighbor Search*, IEEE TPAMI 33(1), 117–128. §II: Mục 4.2; §III: Mục 4.3–4.4, Nhận xét 07.22; §IV: Mục 5.
- Liberty, E. và Douze, M. (2023). Princeton COS 597A *Vector Search*, bài giảng 8 *Quantization*, và sổ thực hành `class-08-runbook-for-students.ipynb`: Mục 4, 5, Tình huống 07.2, tệp bài tập.
- Simhadri, H. V. (2023). Princeton COS 597A *Vector Search*, bài giảng 9 *Graph indexes*: Mục 2, 3, 6 (DiskANN).
- Syeda-Mahmood, T. Stanford BIODS 271/CS 277, bài 12 *Improving LLM Performance*, tr.17: kho mười tỷ véc-tơ của Ví dụ 01.2, Mục 1 và Tình huống 07.1.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press, §2.1 (bất biến vòng lặp), §6.5 (hàng đợi ưu tiên): Mệnh đề 07.3, 07.9.
- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Chương 3, qua băm nhạy cảm cục bộ của Bài 06 (Mục 6); sách và trang chiếu tại [http://www.mmds.org](http://www.mmds.org).
- Tài liệu hệ thống, truy cập 2026-12-23: [Faiss wiki](https://github.com/facebookresearch/faiss/wiki), các trang "Faiss indexes", "Faster search", "Lower memory footprint", "Pre- and post-processing"; [hnswlib README](https://github.com/nmslib/hnswlib), [`ALGO_PARAMS.md`](https://github.com/nmslib/hnswlib/blob/master/ALGO_PARAMS.md), [`hnswalg.h`](https://github.com/nmslib/hnswlib/blob/master/hnswlib/hnswalg.h); [pgvector README](https://github.com/pgvector/pgvector); [Milvus, "IVF_PQ"](https://milvus.io/docs/ivf-pq.md).
- Gói thực hành `materials/lec-07/code/` (hướng dẫn trong `practice-README.md`): các hàm Python của Mục 1–5 cùng các phép kiểm trên ví dụ có số.
- Ghi chú Bài 01: Định nghĩa 01.2, 01.17; Ví dụ 01.2; Mệnh đề 01.16. Ghi chú Bài 06: Định nghĩa 06.2, 06.16; Thuật toán 06.23; Mệnh đề 06.24; Tình huống 06.2; Nhận xét 06.39.

# Bài tập Bài 05 — Biểu diễn tương đồng: tập shingle và chữ ký MinHash

Các bài tập củng cố 05.7–05.22 dưới đây lấy từ bài tập Chương 3 của Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020; viết tắt MMDS), §3.1–3.3, kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 05.k là của [ghi chú Bài 05](material-viewer.html?doc=materials/lec-05/lecture-note.md&deck=lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html), nơi Bài tập 05.1–05.6 đứng ngay sau các mục; số hiệu 01.k, 02.k là của ghi chú Bài 01, Bài 02; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Sách viết độ dài tài liệu và số phần tử của vũ trụ đều là $n$, cỡ tập con ở Bài 3.1.3 là $m$, hàm băm hàng là $h_i$; ở đây bốn đại lượng đó là $\ell$, $R$, $p$ và $f_i$, vì $n$ là độ dài chữ ký, $m$ là số hàng mỗi nhóm và $h_\pi$ là MinHash. Dấu (!) và (!!) sau số bài sách là mức khó và rất khó do MMDS đánh dấu. Bài tập xếp theo ba mức, rồi đến hai nhiệm vụ thực hành chạy gói mã `materials/lec-05/code/`.

- Bài trên lớp (recitation) của [bộ trang chiếu Bài 05](lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html): 05.7, 05.12, 05.14 và 05.17, tức MMDS Bài 3.1.1, 3.3.1, 3.3.3 và 3.3.7.
- Bài dùng phần đọc thêm của ghi chú: 05.9 và 05.10.
- Bài dùng kết quả bài khác: 05.13 so với Jaccard của Bài tập 05.12; 05.15 đối chiếu với ước lượng của Bài tập 05.14(c); 05.17 dùng mô hình MapReduce của Bài 02; 05.21 kiểm lời giải tay của Bài tập 05.14; 05.22 chạy thiết kế của Bài tập 05.17.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Lập tập shingle và tính Jaccard (Mục 1, 2) | 05.1 | 05.7, 05.8, 05.11 |
| 2. Chọn độ dài và cách băm shingle (Mục 3) | 05.2 | — |
| 3. Tính chữ ký MinHash và chọn độ dài chữ ký theo sai số (Mục 4) | 05.3, 05.4 | 05.12, 05.13, 05.14, 05.16, 05.20 |
| 4. Chứng minh xác suất trùng MinHash bằng Jaccard (Mục 4) | 05.3 | 05.12, 05.15, 05.18, 05.19 |
| 5. Lập vết thuật toán quét hàng tính chữ ký (Mục 5) | 05.5 | 05.14, 05.21 |
| 6. Đánh giá chi phí các cách tính chữ ký (Mục 4, 5) | 05.6 | 05.17, 05.21, 05.22 |
| Đọc thêm: Jaccard của đa tập, shingle theo từ dừng | — | 05.9, 05.10 |

## Mức nhận biết

::: exercise Bài tập 05.7 (Jaccard của ba tập; MMDS Bài 3.1.1, §3.1.4, tr.78)
Cho ba tập $S_A=\{1,2,3,4\}$, $S_B=\{2,3,5,7\}$ và $S_C=\{2,4,6\}$. Tính độ tương đồng Jaccard của từng cặp; trình bày giao, hợp và tỷ số của mỗi cặp trong một bảng.
:::

::: hint
Liệt kê giao và hợp của từng cặp; mỗi phần tử của hợp được đếm một lần.
:::

::: solution
Theo Định nghĩa 01.9, $\mathrm{SIM}(S,T)=\lvert S\cap T\rvert/\lvert S\cup T\rvert$:

| Cặp | Giao | Hợp | $\mathrm{SIM}$ |
|---|---|---|---|
| $S_A$, $S_B$ | $\{2,3\}$ | $\{1,2,3,4,5,7\}$ | $2/6=1/3$ |
| $S_A$, $S_C$ | $\{2,4\}$ | $\{1,2,3,4,6\}$ | $2/5$ |
| $S_B$, $S_C$ | $\{2\}$ | $\{2,3,4,5,6,7\}$ | $1/6$ |

Cặp $S_A$, $S_C$ giống nhau nhất.

**Kiểm tra lại.** $\lvert S\cup T\rvert=\lvert S\rvert+\lvert T\rvert-\lvert S\cap T\rvert$ cho $4+4-2=6$, $4+3-2=5$, $4+3-1=6$, khớp cột hợp. Lấy $\lvert S\rvert+\lvert T\rvert$ làm mẫu số sẽ đếm hai lần các phần tử của giao.
:::

::: exercise Bài tập 05.8 (Mười 3-shingle đầu tiên; MMDS Bài 3.2.1, §3.2.5, tr.80)
Câu đầu tiên của MMDS §3.2 là

> The most effective way to represent documents as sets, for the purpose of identifying lexically similar documents is to construct from the document the set of short strings that appear within it.

- (a) Liệt kê mười 3-shingle đầu tiên của câu, theo thứ tự vị trí bắt đầu, giữ chữ hoa và dấu cách như trong câu.
- (b) Bỏ mọi dấu cách của câu, như cách thứ hai của Ví dụ 05.5, rồi liệt kê mười 3-shingle đầu tiên. Xác định những shingle của câu (a) còn lại.
:::

::: hint
Shingle thứ $j$ là cửa sổ $D[j:j+3]$ với $j=0,1,\ldots,9$ (Định nghĩa 05.3); dấu cách cũng là một ký tự.
:::

::: solution
**Câu (a).** Viết `␣` cho dấu cách. Mười hai ký tự đầu của câu là `The␣most␣eff`, và mười cửa sổ bắt đầu tại $0,\ldots,9$ là

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| $D[j:j+3]$ | `The` | `he␣` | `e␣m` | `␣mo` | `mos` | `ost` | `st␣` | `t␣e` | `␣ef` | `eff` |

Mười chuỗi đôi một khác nhau, nên đây cũng là mười phần tử đầu tiên được chèn vào tập $S_3(D)$ khi chạy TẠO-TẬP-SHINGLE (Thuật toán 05.5). Câu chỉ có dấu cách đơn, nên chuẩn hóa khoảng trắng của Thuật toán 05.8 không đổi câu và cho cùng mười shingle.

**Câu (b).** Bỏ dấu cách, mười hai ký tự đầu là `Themosteffec`, và mười cửa sổ là

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| $D[j:j+3]$ | `The` | `hem` | `emo` | `mos` | `ost` | `ste` | `tef` | `eff` | `ffe` | `fec` |

Bốn shingle `The`, `mos`, `ost`, `eff` của câu (a) còn lại. Sáu shingle chứa dấu cách mất đi; thay vào đó có `hem`, `emo`, `ste`, `tef`, mỗi chuỗi vắt qua ranh giới hai từ, như `touchdown` vắt qua "touch down" ở Ví dụ 05.5.

**Kiểm tra lại.** Mười cửa sổ dài 3 bắt đầu tại $0,\ldots,9$ dùng đúng $10+3-1=12$ ký tự đầu, ở cả hai câu. Mỗi shingle của câu (a) không chứa `␣` là một chuỗi con của một từ, nên còn lại sau khi bỏ dấu cách.
:::

::: exercise Bài tập 05.9 (Jaccard của ba đa tập; đọc thêm; MMDS Bài 3.1.2, §3.1.4, tr.78)
Theo Định nghĩa 05.33, tính Jaccard của đa tập cho từng cặp trong ba đa tập $Q_1=\{1,1,1,2\}$, $Q_2=\{1,1,2,2,3\}$ và $Q_3=\{1,2,3,4\}$.
:::

::: hint
Lập bảng số lần $Q(u)$ của mỗi phần tử; tử số cộng số lần nhỏ hơn của hai đa tập, mẫu số cộng kích thước hai đa tập.
:::

::: solution
Bảng số lần:

| $u$ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $Q_1(u)$ | 3 | 1 | 0 | 0 |
| $Q_2(u)$ | 2 | 2 | 1 | 0 |
| $Q_3(u)$ | 1 | 1 | 1 | 1 |

- $Q_1$, $Q_2$: tử số $2+1+0+0=3$, mẫu số $4+5=9$, $\mathrm{SIM}_{\mathrm{bag}}=1/3$.
- $Q_1$, $Q_3$: tử số $1+1+0+0=2$, mẫu số $4+4=8$, $\mathrm{SIM}_{\mathrm{bag}}=1/4$.
- $Q_2$, $Q_3$: tử số $1+1+1+0=3$, mẫu số $5+4=9$, $\mathrm{SIM}_{\mathrm{bag}}=1/3$.

**Kiểm tra lại.** Cặp $Q_1$, $Q_2$ trùng Ví dụ 05.18 sau khi đổi tên $\mathrm a\to1$, $\mathrm b\to2$, $\mathrm c\to3$. Cả ba giá trị không vượt $1/2$, giá trị lớn nhất của Jaccard đa tập.
:::

::: exercise Bài tập 05.10 (Shingle theo từ dừng ba chữ cái; đọc thêm; MMDS Bài 3.2.2, §3.2.5, tr.81)
Dùng shingle theo từ dừng của Định nghĩa 05.34, với từ dừng là mọi từ có không quá ba chữ cái. Liệt kê các shingle của câu đầu tiên của MMDS §3.2; bỏ dấu câu khi tách từ.

> The most effective way to represent documents as sets, for the purpose of identifying lexically similar documents is to construct from the document the set of short strings that appear within it.
:::

::: hint
Đánh dấu mọi từ có một, hai hoặc ba chữ cái, kể cả "The", "way", "set"; một từ dừng chỉ tạo shingle khi có đủ hai từ đứng sau.
:::

::: solution
Câu có 32 từ. Các từ dừng, theo thứ tự, là The, way, to, as, for, the, of, is, to, the, the, set, of, it: 14 từ. Từ dừng cuối "it" là từ cuối câu nên không tạo shingle; mười ba từ dừng còn lại cho mười ba shingle:

| Từ dừng | Shingle | Từ dừng | Shingle |
|---|---|---|---|
| The | "The most effective" | to | "to construct from" |
| way | "way to represent" | the | "the document the" |
| to | "to represent documents" | the | "the set of" |
| as | "as sets for" | set | "set of short" |
| for | "for the purpose" | of | "of short strings" |
| the | "the purpose of" | | |
| of | "of identifying lexically" | | |
| is | "is to construct" | | |

Hai shingle "to represent documents" và "to construct from" bắt đầu bằng cùng từ "to" nhưng là hai chuỗi khác nhau; mười ba shingle đôi một khác nhau, nên tập có 13 phần tử.

**Kiểm tra lại.** Đánh số từ từ 0, các từ dừng ở vị trí 0, 3, 4, 7, 9, 10, 12, 17, 18, 21, 23, 24, 25, 31. Shingle cần thêm hai từ sau nên vị trí không quá $32-3=29$; chỉ vị trí 31 bị loại, còn $14-1=13$ shingle. Đếm theo từ đầu: bốn shingle bắt đầu bằng "the" (kể cả "The"), hai bằng "to", hai bằng "of", năm bằng way, as, for, is, set; $4+2+2+5=13$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 05.11 (Số $k$-shingle lớn nhất; MMDS Bài 3.2.3, §3.2.5, tr.81)
Một tài liệu $D$ dài $\ell$ byte, mỗi ký tự một byte, và $k\ge1$. Giả sử bảng chữ cái đủ lớn để số chuỗi độ dài $k$ khả dĩ ít nhất bằng $\ell$.

- (a) Xác định, theo $\ell$ và $k$, một cận trên của số $k$-shingle của $D$, và lập luận theo vị trí cửa sổ.
- (b) Với bảng chữ cái có ít nhất $\ell-k+1$ ký tự và $k\le\ell$, dựng một tài liệu đạt cận của câu (a).
:::

::: hint
Đếm các vị trí bắt đầu hợp lệ của cửa sổ; mỗi vị trí cho nhiều nhất một shingle.
:::

::: solution
**Câu (a).** Theo Mệnh đề 05.4(a), $\lvert S_k(D)\rvert\le w=\max(0,\ell-k+1)$: mỗi vị trí bắt đầu $0,\ldots,\ell-k$ cho nhiều nhất một shingle, và không có vị trí nào khi $\ell<k$.

**Câu (b).** Lấy $\ell-k+1$ ký tự đầu đôi một khác nhau và $k-1$ ký tự cuối tùy ý. Cửa sổ tại vị trí $j$ bắt đầu bằng ký tự thứ $j$, với $0\le j\le\ell-k$; hai cửa sổ ở hai vị trí khác nhau bắt đầu bằng hai ký tự khác nhau, nên là hai chuỗi khác nhau. Tập có đúng $\ell-k+1$ phần tử, bằng cận của câu (a). Vậy, với bảng chữ cái có ít nhất $\ell-k+1$ ký tự, số $k$-shingle lớn nhất là $\ell-k+1$.

**Kiểm tra lại.** `abcdabd` với $\ell=7$, $k=2$ có 6 cửa sổ nhưng 5 shingle (Ví dụ 05.4), dưới cận vì `ab` lặp. Với $\ell=6$, $k=3$, chuỗi `abcdaa` có bốn ký tự đầu khác nhau và bốn cửa sổ `abc`, `bcd`, `cda`, `daa` khác nhau. Giả thiết của đề cho phép cả bảng chữ cái nhỏ hơn: với $\{0,1\}$, $k=3$, $\ell=8$, ta có $2^3=8\ge\ell$, và chuỗi `00010111` có sáu cửa sổ `000`, `001`, `010`, `101`, `011`, `111` đôi một khác nhau, đạt $\ell-k+1=6$.
:::

::: exercise Bài tập 05.12 (Jaccard và 120 hoán vị của bốn tập đặc trưng; MMDS Bài 3.3.1, §3.3.8, tr.90)
Cho ma trận đặc trưng của MMDS Hình 3.2, tức bốn tập đặc trưng của Ví dụ 05.8:

| Phần tử | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
|---|---:|---:|---:|---:|
| $\mathrm a$ | 1 | 0 | 0 | 1 |
| $\mathrm b$ | 0 | 0 | 1 | 0 |
| $\mathrm c$ | 0 | 1 | 0 | 1 |
| $\mathrm d$ | 1 | 0 | 1 | 1 |
| $\mathrm e$ | 0 | 0 | 1 | 0 |

- (a) Tính Jaccard của mọi cặp cột; trình bày giao, hợp và tỷ số.
- (b) (!) Với mỗi cặp, tính tỷ lệ trong $5!=120$ hoán vị của năm hàng làm hai MinHash bằng nhau; trình bày số hoán vị trùng và đối chiếu với câu (a).
:::

::: hint
Câu (b): không cần liệt kê 120 hoán vị. Theo Bổ đề 05.15, đếm cho mỗi phần tử của hợp số hoán vị đặt nó đứng đầu hợp.
:::

::: solution
**Câu (a).** Các tập là $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$.

| Cặp | Giao | Hợp | $\mathrm{SIM}$ |
|---|---|---|---|
| $S_1,S_2$ | $\varnothing$ | $\{\mathrm a,\mathrm c,\mathrm d\}$ | $0$ |
| $S_1,S_3$ | $\{\mathrm d\}$ | $\{\mathrm a,\mathrm b,\mathrm d,\mathrm e\}$ | $1/4$ |
| $S_1,S_4$ | $\{\mathrm a,\mathrm d\}$ | $\{\mathrm a,\mathrm c,\mathrm d\}$ | $2/3$ |
| $S_2,S_3$ | $\varnothing$ | $\{\mathrm b,\mathrm c,\mathrm d,\mathrm e\}$ | $0$ |
| $S_2,S_4$ | $\{\mathrm c\}$ | $\{\mathrm a,\mathrm c,\mathrm d\}$ | $1/3$ |
| $S_3,S_4$ | $\{\mathrm d\}$ | $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e\}$ | $1/5$ |

**Câu (b).** Xét một cặp có $x$ hàng loại X và $y$ hàng loại Y, tức hợp có $x+y$ phần tử. Theo Bổ đề 05.15 với $W=S\cup T$, mỗi phần tử của hợp đứng đầu hợp ở cùng một số hoán vị, $120/(x+y)$. Theo chứng minh Định lý 05.16, hai MinHash bằng nhau đúng khi phần tử đứng đầu hợp thuộc giao, nên số hoán vị trùng là $x\cdot120/(x+y)$.

| Cặp | $x$ | $x+y$ | Số hoán vị trùng | Tỷ lệ |
|---|---:|---:|---:|---|
| $S_1,S_2$ | 0 | 3 | 0 | $0$ |
| $S_1,S_3$ | 1 | 4 | 30 | $1/4$ |
| $S_1,S_4$ | 2 | 3 | 80 | $2/3$ |
| $S_2,S_3$ | 0 | 4 | 0 | $0$ |
| $S_2,S_4$ | 1 | 3 | 40 | $1/3$ |
| $S_3,S_4$ | 1 | 5 | 24 | $1/5$ |

Mọi tỷ lệ bằng Jaccard của câu (a), đúng Định lý 05.16.

**Kiểm tra lại.** $120/(x+y)$ nguyên với $x+y\in\{3,4,5\}$. Với cặp $S_1,S_4$, phép đếm $10\cdot4\cdot2=80$ của Ví dụ 05.12 cho cùng số: 40 hoán vị đặt $\mathrm a$ đầu hợp, 40 đặt $\mathrm d$, và 40 còn lại đặt $\mathrm c$ đầu hợp.
:::

::: exercise Bài tập 05.13 (Hai hàng chữ ký thêm; MMDS Bài 3.3.2, §3.3.8, tr.90)
Dùng dữ liệu của MMDS Hình 3.4: bốn tập đặc trưng với mã hàng $r=0,\ldots,4$ cho $\mathrm a,\ldots,\mathrm e$,

| $r$ | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 2 | 0 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 | 1 |
| 4 | 0 | 0 | 1 | 0 |

và hai hàm băm hàng $f_1(r)=(r+1)\bmod5$, $f_2(r)=(3r+1)\bmod5$, cho ma trận chữ ký $\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix}$ (Ví dụ 05.15).

- (a) Thêm vào chữ ký các giá trị của $f_3(r)=(2r+4)\bmod5$.
- (b) Thêm vào chữ ký các giá trị của $f_4(r)=(3r-1)\bmod5$.
- (c) Tính ước lượng $\widehat s$ của sáu cặp từ chữ ký bốn hàng và so với Jaccard của Bài tập 05.12(a).
:::

::: hint
Phần dư lấy trong $\{0,\ldots,4\}$, nên $(-1)\bmod5=4$. Lập bảng giá trị của hai hàm trước, rồi lấy giá trị nhỏ nhất trên tập hàng của từng cột (Định nghĩa 05.22).
:::

::: solution
Bảng giá trị:

| $r$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $f_3(r)$ | 4 | 1 | 3 | 0 | 2 |
| $f_4(r)$ | 4 | 2 | 0 | 3 | 1 |

Tập hàng của bốn cột là $\{0,3\}$, $\{2\}$, $\{1,3,4\}$, $\{0,2,3\}$.

**Câu (a).** $S_1$: $\min(4,0)=0$; $S_2$: $3$; $S_3$: $\min(1,0,2)=0$; $S_4$: $\min(4,3,0)=0$. Hàng mới $\mathrm{SIG}(3,\cdot)=(0,3,0,0)$.

**Câu (b).** $S_1$: $\min(4,3)=3$; $S_2$: $0$; $S_3$: $\min(2,3,1)=1$; $S_4$: $\min(4,0,3)=0$. Hàng mới $\mathrm{SIG}(4,\cdot)=(3,0,1,0)$.

**Câu (c).** Ma trận chữ ký bốn hàng là
$$
\mathrm{SIG}=\begin{pmatrix}1&3&0&1\\0&2&0&0\\0&3&0&0\\3&0&1&0\end{pmatrix}.
$$
So từng tọa độ rồi chia cho $n=4$:

| Cặp | Tọa độ trùng | $\widehat s$ | $\mathrm{SIM}$ |
|---|---|---|---|
| $S_1,S_2$ | không | $0$ | $0$ |
| $S_1,S_3$ | 2, 3 | $1/2$ | $1/4$ |
| $S_1,S_4$ | 1, 2, 3 | $3/4$ | $2/3$ |
| $S_2,S_3$ | không | $0$ | $0$ |
| $S_2,S_4$ | 4 | $1/4$ | $1/3$ |
| $S_3,S_4$ | 2, 3 | $1/2$ | $1/5$ |

Hai cặp rời nhau cho đúng $0$. Bốn cặp còn lại lệch Jaccard, nhiều nhất $1/2-1/5=0{,}3$ ở cặp $S_3,S_4$, lớn hơn cận $1/(2\sqrt4)=1/4$ của độ lệch chuẩn theo Hệ quả 05.19 với $n=4$.

**Kiểm tra lại.** $\gcd(2,5)=\gcd(3,5)=1$, nên $f_3$, $f_4$ là song ánh (Mệnh đề 05.27), đúng với hai hàng của bảng giá trị đều chứa đủ $0,\ldots,4$. Sắp theo $f_3$ tăng được thứ tự $\mathrm d,\mathrm b,\mathrm e,\mathrm c,\mathrm a$; MinHash của bốn tập là $\mathrm d,\mathrm c,\mathrm d,\mathrm d$, có giá trị $f_3$ là $0,3,0,0$, khớp câu (a). Sắp theo $f_4$ tăng được $\mathrm c,\mathrm e,\mathrm b,\mathrm d,\mathrm a$; MinHash là $\mathrm d,\mathrm c,\mathrm e,\mathrm c$, có giá trị $3,0,1,0$, khớp câu (b).
:::

::: exercise Bài tập 05.14 (Chữ ký với ba hàm modulo 6; MMDS Bài 3.3.3, §3.3.8, tr.90–91)
Cho ma trận sáu hàng của MMDS Hình 3.6:

| $r$ | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 2 | 1 | 0 | 0 | 1 |
| 3 | 0 | 0 | 1 | 0 |
| 4 | 0 | 0 | 1 | 1 |
| 5 | 1 | 0 | 0 | 0 |

và ba hàm băm hàng $f_1(r)=(2r+1)\bmod6$, $f_2(r)=(3r+2)\bmod6$, $f_3(r)=(5r+2)\bmod6$.

- (a) Tính chữ ký MinHash của mỗi cột theo ba hàm này.
- (b) Xác định những hàm là song ánh của $\{0,\ldots,5\}$, tức cảm sinh một hoán vị thật của các hàng.
- (c) So ước lượng Jaccard từ chữ ký với Jaccard thật của sáu cặp cột; trình bày ước lượng, giá trị thật và sai lệch.
:::

::: hint
Câu (a): lập bảng giá trị của ba hàm trước, rồi chạy TÍNH-CHỮ-KÝ (Thuật toán 05.23) theo thứ tự hàng $r=0,\ldots,5$.
:::

::: solution
**Câu (a).** Bảng giá trị:

| $r$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $f_1(r)$ | 1 | 3 | 5 | 1 | 3 | 5 |
| $f_2(r)$ | 2 | 5 | 2 | 5 | 2 | 5 |
| $f_3(r)$ | 2 | 1 | 0 | 5 | 4 | 3 |

Biểu diễn theo hàng: $K(0)=\{2,4\}$, $K(1)=\{2\}$, $K(2)=\{1,4\}$, $K(3)=\{3\}$, $K(4)=\{3,4\}$, $K(5)=\{1\}$. Mỗi dòng của bảng dưới là một lượt *băm hàng* và CẬP-NHẬT-HÀNG; mỗi ô ghi cột $(\mathrm{SIG}(1,c),\mathrm{SIG}(2,c),\mathrm{SIG}(3,c))$ sau lượt đó, $\infty$ viết gọn cho $(\infty,\infty,\infty)$.

| $r$ | $v$ | $K(r)$ | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
|---:|---|---|---|---|---|---|
| 0 | $(1,2,2)$ | $\{2,4\}$ | $\infty$ | $(1,2,2)$ | $\infty$ | $(1,2,2)$ |
| 1 | $(3,5,1)$ | $\{2\}$ | $\infty$ | $(1,2,1)$ | $\infty$ | $(1,2,2)$ |
| 2 | $(5,2,0)$ | $\{1,4\}$ | $(5,2,0)$ | $(1,2,1)$ | $\infty$ | $(1,2,0)$ |
| 3 | $(1,5,5)$ | $\{3\}$ | $(5,2,0)$ | $(1,2,1)$ | $(1,5,5)$ | $(1,2,0)$ |
| 4 | $(3,2,4)$ | $\{3,4\}$ | $(5,2,0)$ | $(1,2,1)$ | $(1,2,4)$ | $(1,2,0)$ |
| 5 | $(5,5,3)$ | $\{1\}$ | $(5,2,0)$ | $(1,2,1)$ | $(1,2,4)$ | $(1,2,0)$ |

Vậy
$$
\mathrm{SIG}=\begin{pmatrix}5&1&1&1\\2&2&2&2\\0&1&4&0\end{pmatrix}.
$$

**Câu (b).** Chỉ $f_3$ nhận đủ sáu giá trị khác nhau, nên chỉ $f_3$ là song ánh. Mệnh đề 05.27 cho cùng kết luận: $\gcd(2,6)=2$, $\gcd(3,6)=3$, còn $\gcd(5,6)=1$. Số 6 là hợp số, nhưng hệ số 5 vẫn cho một song ánh.

**Câu (c).** Các tập hàng là $S_1=\{2,5\}$, $S_2=\{0,1\}$, $S_3=\{3,4\}$, $S_4=\{0,2,4\}$. So từng tọa độ rồi chia cho $n=3$:

| Cặp | Tọa độ trùng | $\widehat s$ | $\mathrm{SIM}$ | Sai lệch $\widehat s-\mathrm{SIM}$ |
|---|---|---|---|---|
| $S_1,S_2$ | 2 | $1/3$ | $0$ | $1/3$ |
| $S_1,S_3$ | 2 | $1/3$ | $0$ | $1/3$ |
| $S_1,S_4$ | 2, 3 | $2/3$ | $1/4$ | $5/12$ |
| $S_2,S_3$ | 1, 2 | $2/3$ | $0$ | $2/3$ |
| $S_2,S_4$ | 1, 2 | $2/3$ | $1/4$ | $5/12$ |
| $S_3,S_4$ | 1, 2 | $2/3$ | $1/4$ | $5/12$ |

Mọi ước lượng đều lớn hơn giá trị thật. Ba cặp $S_1,S_2$; $S_1,S_3$; $S_2,S_3$ rời nhau nhưng vẫn có tọa độ trùng, vì $f_1$, $f_2$ không đơn ánh: hai hàng khác nhau có cùng giá trị, nên hai tập rời nhau có thể có cùng giá trị nhỏ nhất. Tương đương giữa $\mathrm{SIG}(i,c)=\mathrm{SIG}(i,c')$ và $h_{\pi_i}(S_c)=h_{\pi_i}(S_{c'})$ sau Định nghĩa 05.22 cần $f_i$ là song ánh.

**Kiểm tra lại.** Hàng $f_2$ của $\mathrm{SIG}$ toàn 2 vì $f_2$ cho 2 trên mọi hàng chẵn và mỗi cột chứa ít nhất một hàng chẵn. Hàng $f_3$, của một song ánh, cho hai tập rời $S_1$, $S_2$ hai giá trị khác nhau $0$ và $1$.
:::

::: exercise Bài tập 05.15 (Tập rời luôn cho ước lượng đúng; MMDS Bài 3.3.5 (!), §3.3.8, tr.91)
Cho hai tập $S$, $T$ với $S\cup T\ne\varnothing$ và $\mathrm{SIM}(S,T)=0$. Chứng minh rằng với mọi bộ hoán vị $\pi_1,\ldots,\pi_n$ của $U$, ước lượng $\widehat s(S,T)$ của Định nghĩa 05.13 bằng $0$, tức MinHash luôn cho ước lượng đúng.
:::

::: hint
Giả sử hai MinHash ở một tọa độ $i$ bằng nhau và xét giá trị chung đó.
:::

::: solution
$\mathrm{SIM}(S,T)=0$ với $S\cup T\ne\varnothing$ khi và chỉ khi $S\cap T=\varnothing$ (Định nghĩa 01.9). Xét một tọa độ $i$ bất kỳ.

- Nếu $S$, $T$ đều khác rỗng, $h_{\pi_i}(S)\in S$ và $h_{\pi_i}(T)\in T$ theo Định nghĩa 05.12. Nếu hai phần tử này bằng nhau, phần tử chung ấy thuộc $S\cap T$, mâu thuẫn.
- Nếu một tập rỗng, chẳng hạn $S=\varnothing$, thì $T\ne\varnothing$, $h_{\pi_i}(S)=+\infty$ còn $h_{\pi_i}(T)$ là một phần tử của $T$, nên hai giá trị khác nhau.

Do đó mọi chỉ báo $\mathbf 1[h_{\pi_i}(S)=h_{\pi_i}(T)]$ bằng $0$, và $\widehat s=0=\mathrm{SIM}(S,T)$ với mọi bộ hoán vị, không cần giả thiết chọn đều. $\square$

Lập luận dùng việc mỗi thành phần của chữ ký là một phần tử của tập. Khi chữ ký lưu giá trị của hàm băm hàng không đơn ánh, hai tập rời nhau có thể có cùng giá trị nhỏ nhất: ở Bài tập 05.14(c), cặp rời $S_1,S_2$ cho ước lượng $1/3$.

**Kiểm tra lại.** Bài tập 05.12(b) cho 0 hoán vị trùng trong 120 ở hai cặp rời $S_1,S_2$ và $S_2,S_3$.
:::

## Mức vận dụng

::: exercise Bài tập 05.16 (Xử lý tập rỗng; MMDS Bài 3.3.8 (!), §3.3.8, tr.91)
Chữ ký theo nhóm hàng (Mục 5.4) gặp cột toàn 0 trong một nhóm dù tập khác rỗng. Nếu mỗi giá trị của chữ ký được tính trên cả cột, như Định nghĩa 05.22 và TÍNH-CHỮ-KÝ (Thuật toán 05.23), một cột toàn 0 khi và chỉ khi nó biểu diễn tập rỗng.

- (a) So ước lượng mà ƯỚC-LƯỢNG-JACCARD (Thuật toán 05.14) cho trên hai cột của $\mathrm{SIG}$ với Jaccard của cặp, cho ba loại cặp:
  - hai tập khác rỗng;
  - một tập rỗng và một tập khác rỗng;
  - hai tập rỗng.
- (b) Nêu cách xử lý tập rỗng để việc ước lượng Jaccard từ chữ ký không sinh sai số.
:::

::: hint
Viết chữ ký của cột rỗng sau bước *khởi tạo $+\infty$*, và so giá trị đó với một giá trị $f_i(r)\in\{0,\ldots,R-1\}$.
:::

::: solution
**Câu (a).** Theo Mệnh đề 05.24 và Định nghĩa 05.22, cột của tập rỗng giữ $+\infty$ ở mọi tọa độ, còn cột của tập khác rỗng có mọi tọa độ hữu hạn.

- *Hai tập khác rỗng.* Mọi tọa độ hữu hạn, giá trị canh $+\infty$ không tham gia phép so, và ước lượng là tỷ lệ tọa độ trùng như Định nghĩa 05.13; cặp này không chịu thêm sai số nào từ tập rỗng.
- *Một tập rỗng, một tập khác rỗng.* Với $T\ne\varnothing$, $\mathrm{SIM}(\varnothing,T)=0/\lvert T\rvert=0$. Mỗi tọa độ so $+\infty$ với một giá trị trong $\{0,\ldots,R-1\}$ nên không trùng, và $\widehat s=0$: không sai số, vì giá trị canh $+\infty$ khác mọi giá trị của $f_i$.
- *Hai tập rỗng.* Hai cột toàn $+\infty$ trùng ở mọi tọa độ, nên $\widehat s=1$, trong khi $\mathrm{SIM}(\varnothing,\varnothing)=0/0$ không xác định. Đây là trường hợp duy nhất sinh sai số.

**Câu (b).** Không lấy tỷ lệ tọa độ trùng khi cả hai cột toàn $+\infty$. ƯỚC-LƯỢNG-BỎ-VÔ-CỰC (Thuật toán 05.29) làm đúng việc này trên chữ ký tính theo cả cột:

- hai tập khác rỗng: mọi tọa độ thuộc $J$, kết quả bằng ƯỚC-LƯỢNG-JACCARD;
- một tập rỗng: mọi tọa độ thuộc $J$ vì cột kia hữu hạn, kết quả $0$;
- hai tập rỗng: $J=\varnothing$, kết quả "không xác định".

Cặp "không xác định" được loại khỏi phép so, hoặc nhận giá trị theo quy ước của ứng dụng. Tập rỗng có thể được phát hiện trước khi tính chữ ký: tài liệu có $\ell<k$ cho $S_k(D)=\varnothing$ (Thuật toán 05.5), và cột của nó không có ô 1 nào trong lượt quét.

**Kiểm tra lại.** Tình huống 05.2: hai mẩu "Mua ngay" (8 ký tự) và "Giá sốc" (7 ký tự) với $k=9$ cho hai tập rỗng. ƯỚC-LƯỢNG-JACCARD cho $\widehat s=1$ dù hai mẩu tin không chung chữ nào; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC trả "không xác định", và cặp được tách ra để so trực tiếp.
:::

::: exercise Bài tập 05.17 (Tính chữ ký bằng MapReduce khi ma trận chia theo hàng; MMDS Bài 3.3.7 (!), §3.3.8, tr.91)
**Nhắc lại:** từ ghi chú Bài 02, hàm Map nhận một cặp đầu vào và phát một dãy cặp trung gian khóa–giá trị (Định nghĩa 02.8); hệ thống nhóm các cặp theo khóa (Định nghĩa 02.10), và hàm Reduce nhận một khóa cùng danh sách mọi giá trị của khóa đó (Định nghĩa 02.9). Theo Mệnh đề 02.13, khi kết quả của Reduce không phụ thuộc thứ tự danh sách, đầu ra của công việc gồm kết quả của Reduce trên mỗi khóa trung gian phân biệt, mỗi khóa đúng một lần. Hàm Combine (Định nghĩa 02.19) chạy ở tác vụ Map, trên các cặp chờ gửi của tác vụ đó.

Ma trận đặc trưng được lưu thành các khối hàng $P_1,\ldots,P_q$, rời nhau, có hợp là mọi hàng có ô 1. Mỗi tác vụ Map nhận mọi hàm băm hàng $f_1,\ldots,f_n$, số cột $C$ và một khối $P_j$ ở dạng biểu diễn theo hàng: các cặp $(r,K(r))$ với $r\in P_j$.

- (a) Thiết kế hàm Map và hàm Reduce để công việc MapReduce trả ma trận $\mathrm{SIG}$ của Định nghĩa 05.22.
- (b) Chứng minh đầu ra đúng.
- (c) Gọi $C_j$ là số cột có ít nhất một ô 1 trong khối $P_j$. Tính số cặp trung gian mà các tác vụ Map phát, và so với $nL$ cặp của một hàm Map phát một cặp cho mỗi ô 1 và mỗi hàm băm.
:::

::: hint
Trên một khối, TÍNH-CHỮ-KÝ cho giá trị nhỏ nhất trên riêng các hàng của khối; Hệ quả 05.25 cho cách gộp các giá trị của nhiều khối.
:::

::: solution
**Câu (a).** Đầu vào của công việc là dãy cặp $((1,\mathcal B_1),\ldots,(q,\mathcal B_q))$, với $\mathcal B_j$ là danh sách các cặp $(r,K(r))$, $r\in P_j$. Khóa trung gian là cặp $(i,c)$ gồm tọa độ $i$ và cột $c$.

- Map$(j,\mathcal B_j)$: chạy TÍNH-CHỮ-KÝ($\mathcal B_j$; $f_1,\ldots,f_n$; $C$), được ma trận $\mathrm{SIG}_j$; với mỗi $(i,c)$ có $\mathrm{SIG}_j(i,c)<+\infty$, phát cặp $((i,c),\mathrm{SIG}_j(i,c))$.
- Reduce$((i,c),L_{(i,c)})$: phát $((i,c),\min L_{(i,c)})$, với $L_{(i,c)}$ là danh sách giá trị của khóa $(i,c)$.
- Sau công việc, ô $(i,c)$ không nhận cặp nào giữ $+\infty$.

**Câu (b).** Cố định $(i,c)$ và viết $S_c=\{r:M(r,c)=1\}$ theo mã hàng.

*Một khối.* Theo Mệnh đề 05.24 áp dụng cho riêng các hàng của $P_j$, $\mathrm{SIG}_j(i,c)=\min\{f_i(r):r\in P_j\cap S_c\}$, hữu hạn khi và chỉ khi $P_j\cap S_c\ne\varnothing$. Vậy khối $j$ phát cho khóa $(i,c)$ đúng một cặp khi khối chứa một hàng của cột $c$, và không phát cặp nào trong trường hợp ngược lại.

*Gộp.* Phép lấy giá trị nhỏ hơn trên $E=\{0,\ldots,R-1\}$ kết hợp và giao hoán (Định nghĩa 02.6), và giá trị nhỏ nhất của một danh sách không phụ thuộc thứ tự. Theo Mệnh đề 02.13, Reduce được gọi một lần cho $(i,c)$, trên danh sách $L_{(i,c)}$ gồm các $\mathrm{SIG}_j(i,c)$ với $P_j\cap S_c\ne\varnothing$. Các tập $P_j\cap S_c$ khác rỗng là một phân hoạch của $S_c$, nên theo Bổ đề 02.7(c), $\min L_{(i,c)}=\min\{f_i(r):r\in S_c\}=\mathrm{SIG}(i,c)$; đây là Hệ quả 05.25 với các khối $P_j$. Khi $S_c=\varnothing$, không khối nào phát khóa $(i,c)$, và ô giữ $+\infty$ đúng Định nghĩa 05.22.

*Combine.* Reduce phát $((i,c),\phi(\min L_{(i,c)}))$ với $\phi$ là hàm đồng nhất. Một hàm Combine nhận $((i,c),L')$ và phát $((i,c),\min L')$ thỏa giả thiết của Mệnh đề 02.21, nên khi một tác vụ Map nhận nhiều khối, Combine bằng phép lấy giá trị nhỏ nhất không đổi đầu ra.

**Câu (c).** Map trên $P_j$ phát một cặp cho mỗi $(i,c)$ với cột $c$ có ô 1 trong $P_j$: $nC_j$ cặp, tổng $n\sum_{j=1}^qC_j$. Vì $C_j\le C$ và $C_j\le\sum_{r\in P_j}\lvert K(r)\rvert$, tổng không vượt $n\min(qC,L)$, so với $nL$ của Map phát theo từng ô 1. Khi tác vụ Map thứ $j$ nhận đúng các hàng của $P_j$, theo Mệnh đề 02.22(a), Map theo từng ô 1 kèm Combine của Thuật toán 02.20 cũng gửi $n\sum_jC_j$ cặp, một cặp cho mỗi khóa phân biệt của mỗi tác vụ; Map theo khối đạt cùng số cặp mà không cần Combine.

**Kiểm tra lại.** Bốn tập của Ví dụ 05.8, $f_1$, $f_2$ của Ví dụ 05.14, hai khối $P_1=\{0,1\}$, $P_2=\{2,3,4\}$; $v(r)=(f_1(r),f_2(r))$ là $(1,1)$, $(2,4)$, $(3,2)$, $(4,0)$, $(0,3)$ với $r=0,\ldots,4$.

- Map trên $P_1$: hàng 0 thuộc $S_1$, $S_4$, hàng 1 thuộc $S_3$; cột $S_1$: $(1,1)$, cột $S_3$: $(2,4)$, cột $S_4$: $(1,1)$; sáu cặp.
- Map trên $P_2$: cột $S_1$: $(4,0)$; cột $S_2$: $(3,2)$; cột $S_3$: $(\min(4,0),\min(0,3))=(0,0)$; cột $S_4$: $(\min(3,4),\min(2,0))=(3,0)$; tám cặp.
- Reduce: $S_1$: $(\min(1,4),\min(1,0))=(1,0)$; $S_2$: $(3,2)$; $S_3$: $(\min(2,0),\min(4,0))=(0,0)$; $S_4$: $(\min(1,3),\min(1,0))=(1,0)$.

Kết quả $\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix}$ đúng ma trận của Ví dụ 05.15. Số cặp $2(3+4)=14\le n\min(qC,L)=2\min(8,9)=16$, so với $nL=18$.
:::

::: exercise Bài tập 05.18 (Hoán vị vòng không đủ; MMDS Bài 3.3.6 (!!), §3.3.8, tr.91)
Thay vì chọn đều trong mọi hoán vị của $R$ hàng, chỉ chọn đều một hàng bắt đầu $r$ rồi xét các hàng theo thứ tự $r,r+1,\ldots,R-1,0,1,\ldots,r-1$; có $R$ hoán vị vòng như vậy. Cho một ví dụ ma trận hai cột mà trung bình qua mọi hoán vị vòng của chỉ báo "hai MinHash bằng nhau" khác Jaccard của hai cột.
:::

::: hint
Thử ba hàng và hai tập lồng nhau, với một hàng nằm ngoài hợp.
:::

::: solution
**Ví dụ.** Ba hàng $0,1,2$; $S=\{0\}$, $T=\{0,1\}$; $\mathrm{SIM}(S,T)=1/2$.

| Hàng bắt đầu | Thứ tự | $h_\pi(S)$ | $h_\pi(T)$ | Trùng |
|---:|---|---:|---:|---|
| 0 | $0,1,2$ | 0 | 0 | có |
| 1 | $1,2,0$ | 0 | 1 | không |
| 2 | $2,0,1$ | 0 | 0 | có |

Trung bình qua ba hoán vị vòng là $2/3\ne1/2$.

**Nguyên nhân.** Bổ đề 05.15 cần $\pi$ chọn đều trong mọi hoán vị. Với hoán vị vòng, phần tử đứng đầu của $S\cup T=\{0,1\}$ là hàng 0 ở hai trong ba thứ tự, vì hàng 2 nằm ngoài hợp và đứng ngay trước hàng 0 theo vòng. Một hàng của hợp đứng sau một đoạn dài các hàng ngoài hợp có nhiều thứ tự hơn để đứng đầu hợp. Phân phối của phần tử đứng đầu hợp không đều, nên bước *xác suất* trong chứng minh Định lý 05.16 không áp dụng được.

**Kiểm tra lại.** Với chỉ hai hàng $\{0,1\}$ và cùng $S$, $T$, hai thứ tự vòng $0,1$ và $1,0$ cho trùng, không trùng, trung bình $1/2=\mathrm{SIM}$: ví dụ cần ít nhất một hàng ngoài hợp. Trên bốn tập đặc trưng của Ví dụ 05.8 với thứ tự hàng $\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e$, năm hoán vị vòng cho cặp $S_1,S_3$ tỷ lệ $2/5\ne1/4$ và cặp $S_1,S_4$ tỷ lệ $3/5\ne2/3$.
:::

::: exercise Bài tập 05.19 (Kỳ vọng Jaccard của hai tập con ngẫu nhiên; MMDS Bài 3.1.3 (!!), §3.1.4, tr.78, và Bài 3.3.4 (!), §3.3.8, tr.91)
Vũ trụ $U$ có $R$ phần tử. Chọn hai tập con $S$, $T$ độc lập, mỗi tập chọn đều trong các tập con gồm đúng $p$ phần tử của $U$, với $1\le p\le R$.

- (a) Tính kỳ vọng của $\mathrm{SIM}(S,T)$ (Bài 3.1.3).
- (b) Dùng quan hệ giữa Jaccard và xác suất trùng MinHash (Định lý 05.16) để tính lại kỳ vọng này (Bài 3.3.4).
:::

::: hint
Câu (a): khi $S$ cố định, $X=\lvert S\cap T\rvert$ có phân phối siêu bội. Câu (b): chọn thêm một hoán vị $\pi$ đều, cố định $\pi$, và tìm phân phối của hạng nhỏ nhất của $S$.
:::

::: solution
**Câu (a).** Cố định $S$; $T$ chọn đều trong $\binom Rp$ tập con. Số tập $T$ có đúng $x$ phần tử chung với $S$ là $\binom px\binom{R-p}{p-x}$, nên
$$
\Pr[X=x]=\frac{\binom px\binom{R-p}{p-x}}{\binom Rp}.
$$
Khi $X=x$, $\lvert S\cup T\rvert=2p-x$ và $\mathrm{SIM}(S,T)=x/(2p-x)$. Phân phối này không phụ thuộc $S$, nên
$$
\mathbb E[\mathrm{SIM}(S,T)]=\sum_{x=0}^{p}\frac{\binom px\binom{R-p}{p-x}}{\binom Rp}\cdot\frac{x}{2p-x},
$$
với quy ước $\binom ab=0$ khi $b>a$.

**Câu (b).** Chọn thêm $\pi$ đều, độc lập với $S$, $T$. Với mỗi cặp $S$, $T$ cố định, $S\cup T\ne\varnothing$ vì $p\ge1$, nên Định lý 05.16 cho $\Pr_\pi[h_\pi(S)=h_\pi(T)]=\mathrm{SIM}(S,T)$. Lấy kỳ vọng theo $S$, $T$:
$$
\mathbb E[\mathrm{SIM}(S,T)]=\Pr\bigl[h_\pi(S)=h_\pi(T)\bigr],
$$
xác suất lấy theo cả $S$, $T$ và $\pi$. Cố định $\pi$. Hạng nhỏ nhất của $S$ bằng $j$ khi $S$ chứa phần tử hạng $j$ và $p-1$ phần tử còn lại nằm trong $R-j$ phần tử có hạng lớn hơn, nên
$$
\Pr\Bigl[\min_{u\in S}\operatorname{rank}_\pi(u)=j\Bigr]=\frac{\binom{R-j}{p-1}}{\binom Rp},\qquad j=1,\ldots,R-p+1.
$$
Với $\pi$ cố định, $h_\pi(S)=h_\pi(T)$ khi và chỉ khi hai hạng nhỏ nhất bằng nhau. $S$ và $T$ độc lập, nên
$$
\mathbb E[\mathrm{SIM}(S,T)]=\sum_{j=1}^{R-p+1}\left(\frac{\binom{R-j}{p-1}}{\binom Rp}\right)^2 .
$$
Vế phải không phụ thuộc $\pi$, nên đúng cả khi $\pi$ ngẫu nhiên. Công thức chỉ cần tổng các bình phương của một xác suất, không cần tỷ số $x/(2p-x)$ của câu (a).

**Kiểm tra lại.** Với $R=4$, $p=2$: câu (a) cho $\Pr[X=0]=1/6$, $\Pr[X=1]=4/6$, $\Pr[X=2]=1/6$, nên kỳ vọng là $\tfrac46\cdot\tfrac13+\tfrac16\cdot1=\tfrac7{18}$; câu (b) cho $(3^2+2^2+1^2)/6^2=14/36=7/18$.
:::

::: exercise Bài tập 05.20 (Trung bình theo nửa trên và nửa dưới; MMDS Bài 3.3.9 (!!), §3.3.8, tr.91)
Ví dụ 05.17, tức MMDS Ví dụ 3.9, chia tám hàng thành nửa trên $P_1=\{0,1,2,3\}$ và nửa dưới $P_2=\{4,5,6,7\}$. Với cả ba cặp của ví dụ, trung bình Jaccard của hai nửa, tức kỳ vọng của ước lượng theo Mệnh đề 05.30(b), nhỏ hơn hoặc bằng Jaccard thật. Tìm một cặp cột của một ma trận tám hàng, chia như trên, có trung bình Jaccard của hai nửa lớn hơn Jaccard thật của hai cột, hoặc chứng minh không có cặp cột nào như vậy.
:::

::: hint
Viết $\mathrm{SIM}(S,T)$ theo $x_i$, $u_i$ của từng nửa như trong chứng minh Mệnh đề 05.30(c), rồi so với trung bình không trọng số của $x_1/u_1$ và $x_2/u_2$.
:::

::: solution
Có cặp như vậy. Theo chứng minh Mệnh đề 05.30(c), $\mathrm{SIM}(S,T)=(x_1+x_2)/(u_1+u_2)$ là trung bình của $x_1/u_1$ và $x_2/u_2$ với trọng số $u_1$, $u_2$, còn trung bình của hai nửa dùng trọng số bằng nhau. Cho nửa có Jaccard cao một hợp nhỏ và nửa có Jaccard thấp một hợp lớn, trung bình không trọng số vượt Jaccard thật.

Lấy $S=\{0,4,5\}$ và $T=\{0,6\}$:

| Phạm vi | Giao | Hợp | Jaccard |
|---|---|---|---|
| Nửa trên $P_1$ | $\{0\}$ | $\{0\}$ | $1$ |
| Nửa dưới $P_2$ | $\varnothing$ | $\{4,5,6\}$ | $0$ |
| Cả tám hàng | $\{0\}$ | $\{0,4,5,6\}$ | $1/4$ |

Trung bình hai nửa là $\tfrac12(1+0)=\tfrac12>\tfrac14$.

**Kiểm tra lại.** Trung bình có trọng số theo kích thước hợp, $\tfrac14\cdot1+\tfrac34\cdot0=\tfrac14$, đúng Jaccard của cả tám hàng, và $1/4$ nằm giữa $0$ và $1$ như Mệnh đề 05.30(c). Hai nửa đều có hợp khác rỗng, nên ƯỚC-LƯỢNG-BỎ-VÔ-CỰC dùng cả hai tọa độ và có kỳ vọng $1/2$ theo Mệnh đề 05.30(b).
:::

## Thực hành

Các nhiệm vụ dưới đây chạy gói mã `materials/lec-05/code/` ([tải `code.zip`](materials/lec-05/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp `practice-README.md` liệt kê các tệp và các hàm. Trong mã, cột và tọa độ của chữ ký đánh chỉ số từ 0: cột $S_c$ là cột `c - 1`.

::: exercise Bài tập 05.21 (Chữ ký của ma trận Hình 3.6 bằng gói mã; MMDS Bài 3.3.3, §3.3.8, tr.90–91)
Hàm `ma_tran_hinh_3_6()` của `du_lieu.py` trả ma trận sáu hàng của Bài tập 05.14, và `ham_hinh_3_6()` trả ba hàm $f_1$, $f_2$, $f_3$ của bài đó.

- (a) Lập biểu diễn theo hàng bằng cách gọi `bieu_dien_theo_hang` trên ma trận đó, rồi chạy `tinh_chu_ky_co_dem` của `quet_hang.py` với ba hàm đó và $C=4$. So ma trận $\mathrm{SIG}$ với lời giải tay của Bài tập 05.14(a).
- (b) So ba số đếm mà hàm trả về với Mệnh đề 05.26(a).
- (c) Chạy `hang_tu_ma_tran_co_dem` để lập biểu diễn theo hàng bằng cách đọc từng ô của ma trận đầy đủ. So số ô đọc và tổng chi phí với Mệnh đề 05.26(b).
:::

::: hint
Bộ đếm `băm` đếm số lần gọi một hàm $f_i$, bộ đếm `phép so` đếm số lần chạy bước *giữ giá trị nhỏ hơn*, bộ đếm `khởi tạo` đếm số ô được đặt $+\infty$.
:::

::: solution
**Câu (a).**

```python
from du_lieu import ma_tran_hinh_3_6, ham_hinh_3_6, bieu_dien_theo_hang
from quet_hang import tinh_chu_ky_co_dem, hang_tu_ma_tran_co_dem
from bo_dem import BoDem

hang6 = bieu_dien_theo_hang(ma_tran_hinh_3_6())
SIG, bo_dem = tinh_chu_ky_co_dem(hang6, ham_hinh_3_6(), 4)
print(SIG)
print(bo_dem)
```

Chương trình in `[[5, 1, 1, 1], [2, 2, 2, 2], [0, 1, 4, 0]]`, đúng ma trận của Bài tập 05.14(a), mỗi danh sách con là một hàng của $\mathrm{SIG}$.

**Câu (b).** Dòng thứ hai in `băm: 18, phép so: 27, khởi tạo: 12`. Ma trận có $n=3$ hàm, $C=4$ cột, $R=6$ hàng, mỗi hàng có ít nhất một ô 1, và $L=2+2+2+3=9$ ô 1. Mệnh đề 05.26(a) cho

- khởi tạo: $nC=12$;
- băm: $nR=18$;
- giữ giá trị nhỏ hơn: $nL=27$;

tổng $57$ thao tác, khớp ba số đếm.

**Câu (c).**

```python
doc = BoDem()
hang_tu_ma_tran_co_dem(ma_tran_hinh_3_6(), doc)
print(doc)
```

Chương trình in `đọc ô: 24`, đúng $RC=6\cdot4$. Tổng chi phí khi phải đọc ma trận đầy đủ là $57+24=81=nC+nR+RC+nL$, như Mệnh đề 05.26(b).

**Kiểm tra lại.** Bảng vết của Bài tập 05.14(a) có sáu lượt, mỗi lượt ba phép băm, và tổng độ dài các $K(r)$ là $2+1+2+1+2+1=9=L$, nên bước *giữ giá trị nhỏ hơn* chạy $3\cdot9=27$ lần.
:::

::: exercise Bài tập 05.22 (Chữ ký bằng MapReduce trên bốn tập đặc trưng; MMDS Bài 3.3.7, §3.3.8, tr.91)
Hàm `hang_bon_tap()` của `du_lieu.py` trả biểu diễn theo hàng của bốn tập đặc trưng (Ví dụ 05.8), và `ba_ham_bam_hang()[:2]` trả $f_1$, $f_2$ của Ví dụ 05.14. Tệp `mapreduce_chu_ky.py` chứa:

- `cong_viec_mapreduce`: công việc MapReduce của Thuật toán 02.11, 02.20;
- `map_theo_hang`: hàm Map theo hàng, phát $((i,c),f_i(r))$ cho mỗi $c\in K(r)$ và mỗi $i$;
- `map_chu_ky`: hàm Map theo khối của Bài tập 05.17;
- `reduce_min`: hàm Reduce lấy giá trị nhỏ nhất;
- `ghep_chu_ky`: ghép đầu ra thành $\mathrm{SIG}$;
- `so_cap_trung_gian`: đếm số cặp mà các tác vụ Map gửi đi.

- (a) Chạy công việc với Map theo hàng, Reduce `reduce_min`, hai tác vụ Map và ba tác vụ Reduce, một lần không có Combine và một lần với Combine `reduce_min`. So $\mathrm{SIG}$ với Ví dụ 05.15.
- (b) Đếm số cặp trung gian trong hai lần chạy của câu (a), và giải thích chênh lệch bằng Mệnh đề 02.22(a).
- (c) Chạy công việc với Map theo khối trên hai khối $P_1=\{0,1\}$, $P_2=\{2,3,4\}$, không có Combine. So $\mathrm{SIG}$ và số cặp trung gian với Bài tập 05.17(c).
:::

::: hint
`chia_dau_vao` chia danh sách năm hàng cho hai tác vụ Map thành hàng $\{0,1\}$ và hàng $\{2,3,4\}$; đếm các cột có ô 1 trong mỗi phần.
:::

::: solution
**Câu (a).**

```python
from du_lieu import hang_bon_tap, ba_ham_bam_hang
from mapreduce_chu_ky import (cong_viec_mapreduce, map_theo_hang, map_chu_ky,
                              reduce_min, ghep_chu_ky, so_cap_trung_gian)

hang = hang_bon_tap()
cac_f = ba_ham_bam_hang()[:2]
map_hang = lambda r, K: map_theo_hang(r, K, cac_f)
for combine in (None, reduce_min):
    Y = cong_viec_mapreduce(hang, map_hang, reduce_min, 2, 3, combine_fn=combine)
    print(ghep_chu_ky(Y, 2, 4), so_cap_trung_gian(hang, map_hang, 2, combine_fn=combine))
```

Hai dòng in ra là `[[1, 3, 0, 1], [0, 2, 0, 0]] 18` và `[[1, 3, 0, 1], [0, 2, 0, 0]] 14`. Cả hai lần cho đúng $\mathrm{SIG}$ của Ví dụ 05.15, như Mệnh đề 02.21 bảo đảm với Combine bằng phép lấy giá trị nhỏ nhất.

**Câu (b).** Không có Combine, Map phát một cặp cho mỗi ô 1 và mỗi hàm: $nL=2\cdot9=18$ cặp. Với Combine của Thuật toán 02.20, theo Mệnh đề 02.22(a), mỗi tác vụ Map gửi một cặp cho mỗi khóa phân biệt $(i,c)$ của nó:

- tác vụ 1, hàng $\{0,1\}$: cột $S_1$, $S_3$, $S_4$ có ô 1, nên $2\cdot3=6$ khóa;
- tác vụ 2, hàng $\{2,3,4\}$: cả bốn cột có ô 1, nên $2\cdot4=8$ khóa;

tổng $14$ cặp. Chênh lệch $18-14=4$ nằm ở tác vụ 2: cột $S_3$ và cột $S_4$ mỗi cột có hai ô 1 trong tác vụ này, và với mỗi $i$, Combine gộp hai cặp cùng khóa $(i,c)$ thành một, bớt $2\cdot2=4$ cặp.

**Câu (c).**

```python
khoi = [(1, hang[:2]), (2, hang[2:])]
map_khoi = lambda j, B: map_chu_ky(B, cac_f, 4)
Y = cong_viec_mapreduce(khoi, map_khoi, reduce_min, 2, 3)
print(ghep_chu_ky(Y, 2, 4), so_cap_trung_gian(khoi, map_khoi, 2))
```

Chương trình in `[[1, 3, 0, 1], [0, 2, 0, 0]] 14`: cùng $\mathrm{SIG}$, và $14=n(C_1+C_2)=2(3+4)$ cặp, đúng số của Bài tập 05.17(c). Map theo khối không cần Combine mà vẫn gửi ít cặp như Map theo hàng kèm Combine.

**Kiểm tra lại.** Số cặp không vượt $n\min(qC,L)=2\min(2\cdot4,9)=16$ của Bài tập 05.17(c), và $16<18=nL$.
:::

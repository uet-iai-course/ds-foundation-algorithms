# Bài tập Bài 03 — PageRank: mô hình và tính toán

Các bài tập củng cố 03.6–03.12 dưới đây lấy từ bài tập Chương 5 của Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020; viết tắt MMDS), kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 03.k là của [ghi chú Bài 03](material-viewer.html?doc=materials/lec-03/lecture-note.md&deck=lecture-03-pagerank-mo-hinh-va-tinh-toan.html), nơi Bài tập 03.1–03.5 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 03.7 và 03.9 cùng dùng đồ thị Hình 5.7 của MMDS, và Bài tập 03.9 dùng ma trận, véc-tơ và điểm cố định của Bài tập 03.7 cùng danh sách liên kết ra của Bài tập 03.6. Hai nhiệm vụ ở mục Thực hành chạy gói mã `materials/lec-03/code/` trên các đồ thị của Bài tập 03.3, 03.7, 03.9 và của ghi chú. Bốn bài 03.6–03.9, tức MMDS Bài 5.2.2, 5.1.1, 5.2.1 và 5.1.2, là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 03](lecture-03-pagerank-mo-hinh-va-tinh-toan.html). Bài tập xếp theo ba mức.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Lập ma trận liên kết của một đồ thị web (Mục 2) | câu hỏi tự kiểm tra Mục 2 (câu 1) | 03.6, 03.7 |
| 2. Chạy tay phép lặp lũy thừa (Mục 2) | 03.1 | 03.7, 03.10 |
| 3. Chỉ ra hậu quả của nút cụt và bẫy liên kết lên phép lặp (Mục 2) | câu hỏi tự kiểm tra Mục 2 (câu 1, 2, 4) | 03.10 |
| 4. Tính PageRank có bước dịch chuyển (Mục 3) | 03.2 | 03.9, 03.11 |
| 5. Chọn số vòng lặp từ định lý co (Mục 3) | — | 03.9, 03.11 |
| 6. Viết một vòng PageRank bằng một công việc MapReduce (Mục 4) | — | 03.9 |
| 7. Tính bộ nhớ và số byte của một vòng khi chia khối (Mục 4, 5) | 03.3, 03.4 | 03.6, 03.8, 03.12 |

## Mức nhận biết

::: exercise Bài tập 03.6 (Danh sách liên kết ra của hai đồ thị; MMDS Bài 5.2.2, §5.2.6, tr.195)
Dùng Định nghĩa 03.18, lập danh sách liên kết ra, gồm nguồn, bậc ra và các đích, cho hai đồ thị:

- (a) đồ thị của MMDS Hình 5.4 (tr.184): $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm E$; $\mathrm D\to\mathrm B,\mathrm C$; E không có liên kết ra;
- (b) đồ thị của MMDS Hình 5.7 (tr.188): $\mathrm a\to\mathrm a,\mathrm b,\mathrm c$; $\mathrm b\to\mathrm a,\mathrm c$; $\mathrm c\to\mathrm b,\mathrm c$.

Với mỗi đồ thị, tính thêm dung lượng $S_{\text{dense}}$ của ma trận đặc và $S_{\text{adj}}$ của danh sách liên kết ra theo Mệnh đề 03.19.
:::

![Đồ thị Hình 5.4: năm nút A, B, C, D, E; A trỏ tới B, C, D; B trỏ tới A, D; C trỏ tới E; D trỏ tới B, C; E không có mũi tên đi ra.](img/lec-03/ex-fig-54.svg)

![Đồ thị Hình 5.7: ba nút a, b, c; a trỏ tới a, b, c; b trỏ tới a, c; c trỏ tới b, c; bảy cạnh, gồm hai khuyên ở a và ở c.](img/lec-03/ex-fig-57.svg)

::: hint
Mỗi nguồn ghi bậc ra trên toàn đồ thị rồi toàn bộ danh sách đích; nguồn không có liên kết ra vẫn có bản ghi với bậc 0. Một khuyên là một cạnh và được tính vào bậc ra.
:::

::: solution
**Câu (a).** Hình 5.4 có năm trang và tám cạnh:

| Nguồn | Bậc ra | Đích |
|---|---|---|
| A | 3 | B, C, D |
| B | 2 | A, D |
| C | 1 | E |
| D | 2 | B, C |
| E | 0 | (rỗng) |

Với $n=5$, $m=8$: $S_{\text{dense}}=8\cdot5^2=200$ byte và $S_{\text{adj}}=4(5+8)=52$ byte.

**Câu (b).** Hình 5.7 có ba trang và bảy cạnh, gồm hai khuyên:

| Nguồn | Bậc ra | Đích |
|---|---|---|
| a | 3 | a, b, c |
| b | 2 | a, c |
| c | 2 | b, c |

Với $n=3$, $m=7$: $S_{\text{dense}}=8\cdot3^2=72$ byte và $S_{\text{adj}}=4(3+7)=40$ byte.

**Kiểm tra lại.** Tổng bậc ra là $3+2+1+2+0=8$ và $3+2+2=7$, bằng số cạnh của hai hình. Cộng theo bản ghi, mỗi bản ghi $4+4d_j$ byte như chứng minh Mệnh đề 03.19: $16+12+8+12+4=52$ và $16+12+12=40$ byte. Bản ghi $(\mathrm E,0,[\,])$ không ứng với phần tử khác 0 nào của ma trận, nhưng cần cho tổng $\delta$ trên các nút cụt trong phần chung $c$ của Định nghĩa 03.11. Từ bản ghi của $\mathrm a$, cột $\mathrm a$ của ma trận liên kết có $1/3$ ở cả ba hàng, kể cả hàng $\mathrm a$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 03.7 (PageRank của ba trang không có bước dịch chuyển; MMDS Bài 5.1.1, §5.1.7, tr.187–188)
Đồ thị của MMDS Hình 5.7 có ba trang và các cạnh $\mathrm a\to\mathrm a,\mathrm b,\mathrm c$; $\mathrm b\to\mathrm a,\mathrm c$; $\mathrm c\to\mathrm b,\mathrm c$. Tính PageRank của từng trang khi không có bước dịch chuyển:

- (a) lập ma trận liên kết $M_0$ của Định nghĩa 03.3, hàng và cột theo thứ tự a, b, c;
- (b) chạy hai vòng của phép lặp lũy thừa (Thuật toán 03.6) từ $r^0=u$, tính $r^1$, $r^2$, $\Delta_0$ và $\Delta_1$;
- (c) giải hệ $r=M_0r$ cùng điều kiện tổng bằng 1 để được điểm cố định $r^*$ của $M_0$ (Định nghĩa 03.8).
:::

::: hint
Cột của trang $j$ có $1/d_j$ ở hàng của mỗi đích. Ở câu (c), biểu diễn $r_{\mathrm b}$ và $r_{\mathrm c}$ theo $r_{\mathrm a}$ bằng hai phương trình đầu.
:::

::: solution
**Câu (a).** Bậc ra $d_{\mathrm a}=3$, $d_{\mathrm b}=2$, $d_{\mathrm c}=2$. Cột a có $1/3$ ở cả ba hàng; cột b có $1/2$ ở hàng a, c; cột c có $1/2$ ở hàng b, c:
$$
M_0=\begin{pmatrix}1/3&1/2&0\\1/3&0&1/2\\1/3&1/2&1/2\end{pmatrix}.
$$

**Câu (b).** Theo các hàng của $M_0$, MỘT-VÒNG tính
$$
\begin{aligned}
r'_{\mathrm a}&=\frac{r_{\mathrm a}}3+\frac{r_{\mathrm b}}2,\\
r'_{\mathrm b}&=\frac{r_{\mathrm a}}3+\frac{r_{\mathrm c}}2,\\
r'_{\mathrm c}&=\frac{r_{\mathrm a}}3+\frac{r_{\mathrm b}}2+\frac{r_{\mathrm c}}2 .
\end{aligned}
$$

| $t$ | $r^t_{\mathrm a}$ | $r^t_{\mathrm b}$ | $r^t_{\mathrm c}$ |
|---|---|---|---|
| 0 | $1/3$ | $1/3$ | $1/3$ |
| 1 | $\tfrac19+\tfrac16=\tfrac5{18}$ | $\tfrac19+\tfrac16=\tfrac5{18}$ | $\tfrac19+\tfrac16+\tfrac16=\tfrac49$ |
| 2 | $\tfrac5{54}+\tfrac5{36}=\tfrac{25}{108}$ | $\tfrac5{54}+\tfrac29=\tfrac{17}{54}$ | $\tfrac5{54}+\tfrac5{36}+\tfrac29=\tfrac{49}{108}$ |

*Đo thay đổi:*
$$
\begin{aligned}
\Delta_0&=\tfrac1{18}+\tfrac1{18}+\tfrac19=\tfrac29,\\
\Delta_1&=\tfrac5{108}+\tfrac4{108}+\tfrac1{108}=\tfrac5{54}.
\end{aligned}
$$

**Câu (c).** Hệ $r=M_0r$ cùng điều kiện tổng là
$$
\begin{aligned}
r_{\mathrm a}&=\frac{r_{\mathrm a}}3+\frac{r_{\mathrm b}}2,\\
r_{\mathrm b}&=\frac{r_{\mathrm a}}3+\frac{r_{\mathrm c}}2,\\
r_{\mathrm c}&=\frac{r_{\mathrm a}}3+\frac{r_{\mathrm b}}2+\frac{r_{\mathrm c}}2,\\
1&=r_{\mathrm a}+r_{\mathrm b}+r_{\mathrm c} .
\end{aligned}
$$
Phương trình thứ nhất cho $r_{\mathrm b}/2=2r_{\mathrm a}/3$, tức $r_{\mathrm b}=4r_{\mathrm a}/3$. Phương trình thứ hai cho $r_{\mathrm c}/2=r_{\mathrm b}-r_{\mathrm a}/3=r_{\mathrm a}$, tức $r_{\mathrm c}=2r_{\mathrm a}$. Điều kiện tổng cho $13r_{\mathrm a}/3=1$, nên
$$
r^*=\Big(\frac3{13},\frac4{13},\frac6{13}\Big).
$$

**Kiểm tra lại.** Phương trình thứ ba: $\tfrac1{13}+\tfrac2{13}+\tfrac3{13}=\tfrac6{13}=r_{\mathrm c}$. Mỗi cột của $M_0$ có tổng 1, nên cộng ba phương trình của hệ $r=M_0r$ được đồng nhất thức; một phương trình là hệ quả của hai phương trình kia, và điều kiện tổng chọn ra một nghiệm. Đồ thị không có nút cụt, nên $r^1$ và $r^2$ là phân phối (Mệnh đề 03.9(b)): $(5+5+8)/18=1$ và $(25+34+49)/108=1$. Đồ thị còn liên thông mạnh và có khuyên, tức chu trình độ dài 1, nên thỏa điều kiện đủ để phép lặp hội tụ nêu sau Ví dụ 03.7; sau hai vòng, $r^2\approx(0{,}231;\ 0{,}315;\ 0{,}454)$ đã gần $r^*\approx(0{,}231;\ 0{,}308;\ 0{,}462)$.
:::

::: exercise Bài tập 03.8 (Ngưỡng lưu ma trận thưa; MMDS Bài 5.2.1, §5.2.6, tr.195)
Cần lưu một ma trận Boolean $n\times n$, tức mọi phần tử là 0 hoặc 1, với $n\ge2$. Có hai cách lưu: lưu chính các bit, hoặc liệt kê vị trí các phần tử 1 thành cặp số nguyên, mỗi số nguyên cần $\lceil\log_2n\rceil$ bit. Cách thứ nhất hợp với ma trận đặc, cách thứ hai hợp với ma trận thưa. Xác định ngưỡng của tỷ lệ phần tử 1 để cách thứ hai tốn ít bit hơn.
:::

::: hint
Gọi $m$ là số phần tử 1 và $\rho=m/n^2$ là tỷ lệ của chúng. Viết số bit của hai cách theo $n$ và $m$ rồi lập bất đẳng thức ngặt.
:::

::: solution
**Hai dung lượng.** Lưu bit tốn $n^2$ bit. Liệt kê tốn $m$ cặp, mỗi cặp hai số nguyên $\lceil\log_2n\rceil$ bit, tổng $2m\lceil\log_2n\rceil$ bit.

**Ngưỡng.** Cách liệt kê tốn ít bit hơn khi và chỉ khi
$$
\begin{aligned}
&2m\lceil\log_2n\rceil<n^2\\
&\iff\rho=\frac m{n^2}<\frac1{2\lceil\log_2n\rceil}.
\end{aligned}
$$

**Kiểm tra lại.** Với $n=4$, $\lceil\log_24\rceil=2$ và ngưỡng là $\rho<1/4$, tức ít hơn 4 phần tử 1 trong 16: với $m=3$, liệt kê tốn $3\cdot2\cdot2=12<16$ bit; với $m=4$, tốn đúng 16 bit. Với $n=10^9$ của Ví dụ 03.4, $2^{29}<10^9\le2^{30}$ nên $\lceil\log_2n\rceil=30$ và ngưỡng là $1/60$, trong khi tỷ lệ ô khác 0 của ma trận liên kết là $10^{-8}$.
:::

## Mức vận dụng

::: exercise Bài tập 03.9 (PageRank của ba trang với $\beta=0{,}8$; MMDS Bài 5.1.2, §5.1.7, tr.188)
Đồ thị của MMDS Hình 5.7 có ba trang và các cạnh $\mathrm a\to\mathrm a,\mathrm b,\mathrm c$; $\mathrm b\to\mathrm a,\mathrm c$; $\mathrm c\to\mathrm b,\mathrm c$. Theo Bài tập 03.7, $M_0u=(5/18,5/18,4/9)$ và điểm cố định của $M_0$ là $(3/13,4/13,6/13)$. Với hệ số đi theo liên kết $\beta=0{,}8$:

- (a) tính PageRank $r^*$ của từng trang theo Định nghĩa 03.11 và so với điểm cố định của $M_0$;
- (b) tính $r^1=F(u)$ theo Thuật toán 03.12 và $\Delta_0$;
- (c) tính $\lVert r^0-r^*\rVert_1$ và $\lVert r^1-r^*\rVert_1$, rồi so sai số $\lVert r^1-r^*\rVert_1$ với cận $\beta\lVert r^0-r^*\rVert_1$ của Định lý 03.15(c) và cận $\beta\Delta_0/(1-\beta)$ của Hệ quả 03.16;
- (d) từ danh sách liên kết ra của Bài tập 03.6(b) và $r=u$, liệt kê các cặp mà MAP-LIÊN-KẾT của Thuật toán 03.21 phát, danh sách $L_i$ và kết quả REDUCE-HOÀN-TẤT của mỗi khóa; tính đầu vào Reduce $H$ khi không có Combine theo Mệnh đề 03.24. Với mỗi bản ghi là đầu vào của một tác vụ Map và Combine cộng các giá trị cùng khóa (Thuật toán 02.20), tính các cặp mỗi tác vụ gửi đi và $H$, rồi giải thích bằng Mệnh đề 02.21 vì sao kết quả của Reduce không đổi;
- (e) theo Định lý 03.15(c), chọn số vòng $t$ bảo đảm $\lVert r^t-r^*\rVert_1\le10^{-6}$ trên mọi đồ thị; theo Hệ quả 03.16, chọn ngưỡng $\tau$ của Thuật toán 03.12 bảo đảm cùng sai số.
:::

::: hint
Đồ thị không có nút cụt, nên $\delta=0$ và phần chung là $c=(1-\beta)/3=1/15$. Ở câu (a), thay $r_{\mathrm c}=1-r_{\mathrm a}-r_{\mathrm b}$ để còn hai ẩn.
:::

::: solution
**Câu (a).** *Lập hệ.* Theo Định nghĩa 03.11 với $\delta=0$, $r=\tfrac45M_0r+\tfrac1{15}\mathbf 1$. Hai phương trình đầu là
$$
\begin{aligned}
r_{\mathrm a}&=\frac45\Big(\frac{r_{\mathrm a}}3+\frac{r_{\mathrm b}}2\Big)+\frac1{15},\\
r_{\mathrm b}&=\frac45\Big(\frac{r_{\mathrm a}}3+\frac{r_{\mathrm c}}2\Big)+\frac1{15}.
\end{aligned}
$$
Nhân 15: $15r_{\mathrm a}=4r_{\mathrm a}+6r_{\mathrm b}+1$, tức $11r_{\mathrm a}-6r_{\mathrm b}=1$; và $15r_{\mathrm b}=4r_{\mathrm a}+6r_{\mathrm c}+1$.

*Giải.* Thay $r_{\mathrm c}=1-r_{\mathrm a}-r_{\mathrm b}$ vào phương trình thứ hai: $15r_{\mathrm b}=4r_{\mathrm a}+6-6r_{\mathrm a}-6r_{\mathrm b}+1$, tức $2r_{\mathrm a}+21r_{\mathrm b}=7$. Nhân phương trình thứ nhất với 7, phương trình thứ hai với 2 rồi cộng: $81r_{\mathrm a}=21$, nên $r_{\mathrm a}=21/81=7/27$. Khi đó $r_{\mathrm b}=(11r_{\mathrm a}-1)/6=(231/81-81/81)/6=25/81$ và $r_{\mathrm c}=1-r_{\mathrm a}-r_{\mathrm b}=35/81$:
$$
r^*=\Big(\frac{21}{81},\frac{25}{81},\frac{35}{81}\Big).
$$

*So sánh.* Bước dịch chuyển kéo các điểm về gần $1/3$: $r_{\mathrm c}$ giảm từ $6/13\approx0{,}462$ xuống $35/81\approx0{,}432$, còn $r_{\mathrm a}$ tăng từ $3/13\approx0{,}231$ lên $21/81\approx0{,}259$. Thứ tự c, b, a giữ nguyên.

**Câu (b).** Theo Thuật toán 03.12: *tổng nút cụt* $\delta=0$; *chia điểm* $z=M_0u=(5/18,5/18,4/9)$; *phần chung* $c=1/15$; rồi
$$
\begin{aligned}
r^1_{\mathrm a}=r^1_{\mathrm b}&=\tfrac45\cdot\tfrac5{18}+\tfrac1{15}\\
&=\tfrac{10}{45}+\tfrac3{45}=\tfrac{13}{45},\\
r^1_{\mathrm c}&=\tfrac45\cdot\tfrac49+\tfrac1{15}\\
&=\tfrac{16}{45}+\tfrac3{45}=\tfrac{19}{45}.
\end{aligned}
$$
*Đo thay đổi:* $\Delta_0=\tfrac2{45}+\tfrac2{45}+\tfrac4{45}=\tfrac8{45}$.

**Câu (c).** Viết các véc-tơ với mẫu số 405: $r^*=(105,125,175)/405$, $r^0=(135,135,135)/405$, $r^1=(117,117,171)/405$. Khi đó
$$
\begin{aligned}
\lVert r^0-r^*\rVert_1&=\tfrac{30+10+40}{405}=\tfrac{16}{81},\\
\lVert r^1-r^*\rVert_1&=\tfrac{12+8+4}{405}=\tfrac8{135}.
\end{aligned}
$$
Cận của Định lý 03.15(c) là $\tfrac45\cdot\tfrac{16}{81}=\tfrac{64}{405}$; cận của Hệ quả 03.16 là $\tfrac{4/5}{1/5}\cdot\tfrac8{45}=\tfrac{32}{45}=\tfrac{288}{405}$. Ta có $\tfrac{24}{405}\le\tfrac{64}{405}\le\tfrac{288}{405}$: cả hai cận đúng. Cận của Hệ quả 03.16 lớn gấp 12 lần sai số thật, nhưng chỉ cần $\Delta_0$, đại lượng chương trình đo được, còn cận của Định lý 03.15(c) cần $r^*$.

**Câu (d).** *Tổng nút cụt.* Không bản ghi nào có bậc 0, nên $\delta=0$ và $c=1/15$.

*Phát cặp.*

| Bản ghi | Cặp MAP-LIÊN-KẾT phát |
|---|---|
| $(\mathrm a,3,[\mathrm a,\mathrm b,\mathrm c])$ | $(\mathrm a,0)$, $(\mathrm a,\tfrac19)$, $(\mathrm b,\tfrac19)$, $(\mathrm c,\tfrac19)$ |
| $(\mathrm b,2,[\mathrm a,\mathrm c])$ | $(\mathrm b,0)$, $(\mathrm a,\tfrac16)$, $(\mathrm c,\tfrac16)$ |
| $(\mathrm c,2,[\mathrm b,\mathrm c])$ | $(\mathrm c,0)$, $(\mathrm b,\tfrac16)$, $(\mathrm c,\tfrac16)$ |

*Hoàn tất.*

| $i$ | $L_i$ | $z$ | $F(u)_i$ |
|---|---|---|---|
| a | $[0,\tfrac19,\tfrac16]$ | $5/18$ | $13/45$ |
| b | $[\tfrac19,0,\tfrac16]$ | $5/18$ | $13/45$ |
| c | $[\tfrac19,\tfrac16,0,\tfrac16]$ | $4/9$ | $19/45$ |

*Đầu vào Reduce.* Không có Combine, các bản ghi phát $n+m=3+7=10$ cặp, mỗi cặp 12 byte: $H=120$ byte.

*Có Combine.* Mỗi tác vụ cộng các giá trị cùng khóa của chính nó:

| Tác vụ | Cặp gửi đi |
|---|---|
| bản ghi a | $(\mathrm a,0+\tfrac19)$, $(\mathrm b,\tfrac19)$, $(\mathrm c,\tfrac19)$ |
| bản ghi b | $(\mathrm b,0)$, $(\mathrm a,\tfrac16)$, $(\mathrm c,\tfrac16)$ |
| bản ghi c | $(\mathrm c,0+\tfrac16)$, $(\mathrm b,\tfrac16)$ |

Theo Mệnh đề 02.22(a), số cặp gửi đi là tổng số khóa phân biệt của ba tác vụ, $q=3+3+2=8$, nên $H=12q=96$ byte (Mệnh đề 03.24(c)). Reduce nhận $L'_{\mathrm a}=[\tfrac19,\tfrac16]$, $L'_{\mathrm b}=[\tfrac19,0,\tfrac16]$, $L'_{\mathrm c}=[\tfrac19,\tfrac16,\tfrac16]$, với cùng tổng $5/18$, $5/18$, $4/9$ như trên. REDUCE-HOÀN-TẤT có dạng $\phi(\bigoplus L)$ với $\oplus=+$ kết hợp, giao hoán và $\phi(z)=\tfrac45z+\tfrac1{15}$, còn Combine phát $(i,\bigoplus L)$; theo Mệnh đề 02.21, $\bigoplus L'_i=\bigoplus L_i$, nên Reduce vẫn phát $13/45$, $13/45$, $19/45$.

**Câu (e).** *Số vòng.* Định lý 03.15(c) cho $\lVert r^t-r^*\rVert_1\le2\cdot0{,}8^t$. Điều kiện $2\cdot0{,}8^t\le10^{-6}$ tương đương
$$
t\ge\frac{\ln(2\cdot10^6)}{\ln1{,}25}\approx65{,}02,
$$
nên chọn $t=66$: $2\cdot0{,}8^{65}\approx1{,}004\cdot10^{-6}>10^{-6}$, còn $2\cdot0{,}8^{66}\approx8{,}03\cdot10^{-7}$.

*Ngưỡng.* Theo Hệ quả 03.16 với $\varepsilon=10^{-6}$, ngưỡng $\tau\le(1-\beta)\varepsilon/\beta=0{,}2\cdot10^{-6}/0{,}8=2{,}5\cdot10^{-7}$ bảo đảm véc-tơ trả về cách $r^*$ không quá $10^{-6}$.

**Kiểm tra lại.** Phương trình của $r_{\mathrm c}$ ở câu (a): $\tfrac45\big(\tfrac{7}{81}+\tfrac{25}{162}+\tfrac{35}{162}\big)+\tfrac1{15}=\tfrac45\cdot\tfrac{74}{162}+\tfrac1{15}=\tfrac{148}{405}+\tfrac{27}{405}=\tfrac{175}{405}=\tfrac{35}{81}$; tổng $(21+25+35)/81=1$. Kết quả Reduce ở câu (d) trùng $r^1$ của câu (b), như Mệnh đề 03.23 bảo đảm, và $(13+13+19)/45=1$. Ở câu (e), cận $2\beta^t$ đúng với mọi đồ thị; trên Hình 5.7, bản số thực của Thuật toán 03.12 với $\tau=2{,}5\cdot10^{-7}$ dừng sau 13 vòng, với sai số khoảng $2{,}2\cdot10^{-8}$.
:::

::: exercise Bài tập 03.10 (Cây nút cụt; câu (b) thuộc phần đọc thêm; MMDS Bài 5.1.7, §5.1.7, tr.189)
Đồ thị gồm một trang gốc có khuyên, đồng thời là gốc của một cây nhị phân đầy đủ có $N\ge1$ mức như MMDS Hình 5.10: mức 0 là gốc, mỗi trang ở mức $h\le N-2$ trỏ tới hai con ở mức $h+1$, và các trang ở mức $N-1$ không có liên kết ra; khi $N=1$, đồ thị chỉ có gốc với khuyên. Ở bài này $N$ là số mức, không phải số trang.

- (a) Với $N=2$, chạy hai vòng của phép lặp lũy thừa (Thuật toán 03.6) từ $u$ trên cả đồ thị. Tính tổng điểm sau mỗi vòng và xác định giới hạn của dãy $r^t$.
- (b) Áp Thuật toán 03.31: loại nút cụt đệ quy, tính điểm cố định của đồ thị còn lại, rồi khôi phục điểm của các trang đã xóa. Xác định điểm của mỗi trang và tổng các điểm, với $N$ bất kỳ.
:::

![Trang gốc ở trên có khuyên về chính nó và hai mũi tên xuống hai con; mỗi trang ở mức dưới có hai mũi tên xuống hai con; các lá ở mức cuối không có mũi tên đi ra; dấu ba chấm chỉ các mức tiếp theo.](img/lec-03/note-hinh-5-10.svg)

::: hint
Ở câu (b), lá bị xóa trước, rồi tới các trang ở mức trên; chỉ gốc còn lại. Khi khôi phục, mỗi trang có đúng một nguồn là cha của nó, và bậc ra của gốc trên toàn đồ thị là 3 khi $N\ge2$.
:::

::: solution
**Câu (a).** Gọi gốc là $g$ và hai lá là $\ell_1$, $\ell_2$; $d_g=3$, còn $\ell_1$, $\ell_2$ là nút cụt. MỘT-VÒNG tính $r'_g=r'_{\ell_1}=r'_{\ell_2}=r_g/3$.

| $t$ | $(r^t_g,r^t_{\ell_1},r^t_{\ell_2})$ | tổng |
|---|---|---|
| 0 | $(1/3,1/3,1/3)$ | $1$ |
| 1 | $(1/9,1/9,1/9)$ | $1/3$ |
| 2 | $(1/27,1/27,1/27)$ | $1/9$ |

Mỗi vòng mất phần điểm đang ở hai lá, hai phần ba tổng điểm. Quy nạp theo $t$, $r^t=3^{-(t+1)}(1,1,1)$ với tổng $3^{-t}$, nên dãy tiến về véc-tơ 0, như biến thể C cụt ở Ví dụ 03.7.

**Câu (b).** *Xóa.* Khi $N\ge2$, các lá ở mức $N-1$ là nút cụt; xóa chúng làm các trang ở mức $N-2$ thành nút cụt, và cứ thế lên tới mức 1. Gốc có khuyên nên không bị xóa; đồ thị còn lại là một trang với khuyên, có điểm cố định $\hat r_{\text{gốc}}=1$.

*Bậc ra trên toàn đồ thị.* Gốc trỏ tới chính nó và hai con, nên $d_{\text{gốc}}=3$; mỗi trang ở mức $1\le h\le N-2$ có $d=2$.

*Khôi phục.* Duyệt ngược thứ tự xóa, tức từ mức 1 xuống. Mỗi trang ở mức 1 có nguồn duy nhất là gốc, nên có điểm $1/3$. Một trang ở mức $h\ge2$ có nguồn duy nhất là cha ở mức $h-1$ với bậc 2, nên có điểm bằng nửa điểm của cha. Quy nạp theo $h$, mọi trang $v$ ở mức $h$, với $1\le h\le N-1$, có
$$
\hat r_v=\frac1{3\cdot2^{h-1}}.
$$
Mức $h$ có $2^h$ trang, nên tổng điểm của mức $h$ là $2^h/(3\cdot2^{h-1})=2/3$ với mọi $h\ge1$, và tổng toàn đồ thị là $1+\tfrac23(N-1)$: bằng 1 khi $N=1$, lớn hơn 1 khi $N\ge2$. Như ở Ví dụ 03.17, điểm khôi phục không còn là một phân phối.

**Kiểm tra lại.** Ở câu (a), theo Mệnh đề 03.4(b), cột của nút cụt có tổng 0, nên tổng sau một vòng bằng tổng trước vòng trừ $\delta$: sau vòng đầu $1-\delta(r^0)=1-\tfrac23=\tfrac13$, sau vòng hai $\tfrac13-\tfrac29=\tfrac19$. Với $N=3$ ở câu (b): gốc 1, hai trang mức 1 mỗi trang $1/3$, bốn lá mỗi lá $1/6$, tổng $1+2/3+2/3=7/3=1+\tfrac23\cdot2$.
:::

## Thực hành

Các nhiệm vụ dưới đây chạy gói mã `materials/lec-03/code/` ([tải `code.zip`](materials/lec-03/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; `practice-README.md` của gói mô tả từng tệp. Tệp `do_thi.py` trả mỗi đồ thị dưới dạng từ điển trang → danh sách đích; `lap_luy_thua.py` chứa các hàm của Thuật toán 03.6 và 03.12, `mot_vong_mapreduce.py` các hàm của Thuật toán 03.21, 03.26 và 03.28, cùng tên với các thủ tục trong mã giả.

::: exercise Bài tập 03.11 (Số vòng lặp trên Hình 5.7 và trên đồ thị đường; MMDS Bài 5.1.1, 5.1.2, §5.1.7, tr.187–188; câu (c): đồ thị đường của Ví dụ 03.7)
Dùng `hinh_5_7()` và `do_thi_duong_ba_trang()` của `do_thi.py` cùng các hàm của `lap_luy_thua.py`.

- (a) Với $u$ viết bằng `Fraction`, gọi `mot_vong` hai lần và `mot_vong_dich_chuyen` một lần với $\beta=4/5$ trên Hình 5.7; đối chiếu với $r^2$ của Bài tập 03.7 và $r^1$ của Bài tập 03.9.
- (b) Chạy `lap_luy_thua` và `pagerank` với $\beta=0{,}8$ trên Hình 5.7, cùng $\tau=10^{-8}$, $K=100$ và `mot=1.0`. Ghi số vòng và so véc-tơ trả về với điểm cố định của Bài tập 03.7 và PageRank của Bài tập 03.9.
- (c) Chạy `pagerank` trên đồ thị đường ba trang $\mathrm A\to\mathrm B$; $\mathrm B\to\mathrm A,\mathrm C$; $\mathrm C\to\mathrm B$ (Ví dụ 03.7) với $\beta=1$ và với $\beta=0{,}8$, cùng $\tau$, $K$ và `mot` như câu (b). Giá trị $\beta=1$ nằm ngoài miền $0<\beta<1$ của Thuật toán 03.12; với giá trị đó, hàm chạy phép lặp lũy thừa có bù nút cụt. Ghi số vòng của mỗi lần chạy, rồi giải thích số vòng khi $\beta=1$ bằng Ví dụ 03.7 và số vòng khi $\beta=0{,}8$ bằng Định lý 03.15.
:::

::: hint
Ở câu (c), trên đồ thị đường, $M_0$ biến véc-tơ $(1,-2,1)$ thành $-(1,-2,1)$, và $r^0-r^*$ là một bội của véc-tơ đó.
:::

::: solution
**Câu (a).**

```python
from fractions import Fraction
from do_thi import hinh_5_7, do_thi_duong_ba_trang
from lap_luy_thua import lap_luy_thua, pagerank, mot_vong, mot_vong_dich_chuyen

G = hinh_5_7()
u = {i: Fraction(1, 3) for i in G}
print(mot_vong(G, mot_vong(G, u)))
print(mot_vong_dich_chuyen(G, u, Fraction(4, 5)))
```

Chương trình in $r^2=(25/108,\,17/54,\,49/108)$ và $r^1=(13/45,\,13/45,\,19/45)$, khớp Bài tập 03.7(b) và 03.9(b).

**Câu (b).**

```python
print(lap_luy_thua(G, 1e-8, 100, mot=1.0))
print(pagerank(G, 0.8, 1e-8, 100, mot=1.0))
```

Phép lặp lũy thừa dừng sau 19 vòng với $r\approx(0{,}230769;\ 0{,}307692;\ 0{,}461538)$, khớp $(3/13,4/13,6/13)$ tới sáu chữ số. PageRank dừng sau 15 vòng với $r\approx(0{,}259259;\ 0{,}308642;\ 0{,}432099)$, khớp $(21/81,25/81,35/81)$ tới sáu chữ số.

**Câu (c).**

```python
D = do_thi_duong_ba_trang()
for beta in (1, 0.8):
    print(beta, pagerank(D, beta, 1e-8, 100, mot=1.0))
```

*Với $\beta=1$.* Định lý 03.15 cần $\beta<1$, nên không áp dụng. Với $\beta=1$, MỘT-VÒNG-DỊCH-CHUYỂN có phần chung $\delta/n$ và trùng MỘT-VÒNG-BÙ; đồ thị không có nút cụt, nên $\delta=0$ và hàm trùng MỘT-VÒNG. Theo Ví dụ 03.7, dãy luân phiên $u$ và $(1/6,2/3,1/6)$, $\Delta_t=2/3>\tau$ ở mọi vòng, nên hàm chạy đủ $K=100$ vòng và trả $r^{100}=u$.

*Với $\beta=0{,}8$.* Hàm trả sau 81 vòng $r\approx(0{,}259259;\ 0{,}481481;\ 0{,}259259)$, tức $r^*=(7/27,13/27,7/27)$ của Ví dụ 03.10. Ta có $r^0-r^*=(2/27,-4/27,2/27)=\tfrac2{27}(1,-2,1)$. Theo chứng minh Định lý 03.15, $r^{t+1}-r^*=\beta\bar M(r^t-r^*)$, và $\bar M=M_0$ biến $(1,-2,1)$ thành $-(1,-2,1)$: hàng A cho $\tfrac12\cdot(-2)=-1$, hàng B cho $1+1=2$, hàng C cho $-1$. Do đó $r^t-r^*=(-\beta)^t(r^0-r^*)$ và
$$
\begin{aligned}
\Delta_t&=\lVert r^{t+1}-r^t\rVert_1\\
&=(1+\beta)\beta^t\,\lVert r^0-r^*\rVert_1\\
&=1{,}8\cdot0{,}8^t\cdot\tfrac8{27}\\
&=\tfrac8{15}\cdot0{,}8^t .
\end{aligned}
$$
Điều kiện $\Delta_t\le10^{-8}$ cho $t\ge\ln(\tfrac8{15}\cdot10^8)/\ln1{,}25\approx79{,}7$. Lần đầu là $t=80$, nên hàm dừng sau $t+1=81$ vòng. Ở đây sai số giảm đúng theo hệ số co $\beta$ của Định lý 03.15(a) mỗi vòng.

**Kiểm tra lại.** $\Delta_0=\tfrac8{15}$: $r^1=\tfrac45M_0u+\tfrac1{15}\mathbf 1=(1/5,3/5,1/5)$ theo Ví dụ 03.10, và $\lvert\tfrac15-\tfrac13\rvert+\lvert\tfrac35-\tfrac13\rvert+\lvert\tfrac15-\tfrac13\rvert=\tfrac2{15}+\tfrac4{15}+\tfrac2{15}=\tfrac8{15}$. $\Delta_{79}\approx1{,}18\cdot10^{-8}>\tau$ và $\Delta_{80}\approx9{,}42\cdot10^{-9}\le\tau$. Véc-tơ trả về có sai số $\lVert r^{81}-r^*\rVert_1=0{,}8^{81}\cdot\tfrac8{27}\approx4{,}19\cdot10^{-9}$, không quá cận $\beta\tau/(1-\beta)=4\cdot10^{-8}$ của Hệ quả 03.16.
:::

::: exercise Bài tập 03.12 (Biểu diễn khối và byte theo số đoạn; MMDS Bài 5.2.3, §5.2.6, tr.195; Ví dụ 5.8, tr.193–194)
Dùng `chia_khoi` và lớp `DemByte` của `mot_vong_mapreduce.py`.

- (a) Gọi `chia_khoi(bien_the_c_cut(), [["A", "B"], ["C", "D"]])` và đối chiếu với lời giải Bài tập 03.3.
- (b) Chạy `python3 mot_vong_mapreduce.py k` với $k=1,2,4$. Chương trình dùng đồ thị bốn trang $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm A$; $\mathrm D\to\mathrm B,\mathrm C$ (Ví dụ 03.1, MMDS Hình 5.1), không phải biến thể C cụt của câu (a). Lập bảng $R$, $S_{\text{blocks}}$, $I$, $H$ và bộ nhớ lớn nhất của một tác vụ cho cách chia $k^2$ khối (Thuật toán 03.26) và cách theo hàng khối (Thuật toán 03.28), rồi so với Mệnh đề 03.27 và 03.29.
:::

::: hint
Với $n=4$, $m=8$, Mệnh đề 03.27 cho $B_{\text{task}}-B_{\text{buf}}=16n/k=64/k$ byte, $I=S_{\text{blocks}}+32k$ và $H\le12\min(4k,12)$.
:::

::: solution
**Câu (a).**

```python
from do_thi import bien_the_c_cut
from mot_vong_mapreduce import chia_khoi

print(chia_khoi(bien_the_c_cut(), [["A", "B"], ["C", "D"]]))
```

Chương trình in `{(1, 1): [('A', 3, ['B']), ('B', 2, ['A'])], (1, 2): [('D', 2, ['B'])], (2, 1): [('A', 3, ['C', 'D']), ('B', 2, ['D'])], (2, 2): [('D', 2, ['C'])]}`, đúng bốn khối của Bài tập 03.3; khóa $(a,b)$ là khối $M_{ab}$. C không có bản ghi trong khối nào.

**Câu (b).** Với $k=4$, chương trình chia mỗi trang thành một đoạn. Các số in ra:

| $k$ | $R$ | $S_{\text{blocks}}$ | $I$ | $B_{\text{task}}-B_{\text{buf}}$ |
|---|---|---|---|---|
| 1 | 4 | 64 | 96 | 64 |
| 2 | 7 | 88 | 152 | 32 |
| 4 | 8 | 96 | 224 | 16 |

Cột cuối là bộ nhớ một tác vụ không kể bộ đệm. Hai cách cho cùng $R$, $S_{\text{blocks}}$, $I$ và bộ nhớ; chỉ $H$ khác nhau:

| $k$ | $H$ với $k^2$ khối | $H$ theo hàng khối |
|---|---|---|
| 1 | 48 | 48 |
| 2 | 96 | 48 |
| 4 | 144 | 48 |

Đối chiếu với Mệnh đề 03.27 và 03.29:

- $S_{\text{blocks}}=8R+4m$: $32+32=64$, $56+32=88$, $64+32=96$; $R\le\min(4k,8)$ cho $4$, $7\le8$, $8$;
- $I=S_{\text{blocks}}+8kn$: $64+32=96$, $88+64=152$, $96+128=224$;
- $B_{\text{task}}-B_{\text{buf}}=16n/k$: $64$, $32$, $16$ byte;
- với $k^2$ khối, $H\le12\min(4k,12)$ đạt dấu bằng ở cả ba giá trị $48$, $96$, $144$; theo hàng khối, $H=12n=48$ với mọi $k$.

Tăng $k$ chia bộ nhớ một tác vụ cho $k$ nhưng tăng phần véc-tơ của $I$ thêm $8n=32$ byte cho mỗi đơn vị của $k$. Theo hàng khối, $H$ giữ ở $12n$.

**Kiểm tra lại.** Với $k=2$, các số $R=7$, $S_{\text{blocks}}=88$, $I=152$, $H=96$ và $48$ byte trùng Ví dụ 03.15 và 03.16. Với $k=4$, mỗi khối có không quá một cạnh, và khối chéo $M_{aa}$ không có cạnh vì đồ thị không có khuyên, nên cặp khởi tạo không gặp cặp nào cùng khóa; Combine không gộp được cặp nào và $H=12(n+m)=144$, bằng $H$ không có Combine của Ví dụ 03.14.
:::

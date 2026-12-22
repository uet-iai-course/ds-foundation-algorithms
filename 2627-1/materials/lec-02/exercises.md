# Bài tập Bài 02 — Mô hình tính toán MapReduce

Các bài tập củng cố 02.6–02.14 dưới đây lấy từ bài tập Chương 2 của Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 02.k là của [ghi chú Bài 02](material-viewer.html?doc=materials/lec-02/lecture-note.md&deck=lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html), nơi Bài tập 02.1–02.5 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 02.9 dùng kết quả của Bài tập 02.7. Bốn nhiệm vụ ở mục Thực hành chạy gói mã `materials/lec-02/code/`: Bài tập 02.11 mô phỏng mô hình trong lời giải Bài tập 02.10, Bài tập 02.12 chạy các thuật toán của Bài tập 02.6 và 02.9.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Lập vết một công việc MapReduce trên dữ liệu nhỏ (Mục 1, 2) | câu hỏi tự kiểm tra 1 của Mục 2; câu 1 và 3 của Mục 3 | 02.12 |
| 2. Chứng minh tính đúng của một công việc và của hàm Combine (Mục 2, 3) | — | 02.6, 02.7, 02.9 |
| 3. Tính chi phí truyền thông, thời gian pha và mức tăng tốc của một công việc (Mục 1, 2, 4, 5) | 02.1, 02.3, 02.4; câu hỏi tự kiểm tra 2 của Mục 2 | 02.10, 02.11, 02.13 |
| 4. Thiết kế hàm Map, Combine, Reduce với trạng thái gộp cho thống kê theo khóa (Mục 3) | — | 02.6, 02.7, 02.9, 02.12 |
| 5. Thiết kế công việc nhân ma trận–véc-tơ theo hàng và theo dải, và tính lượng đọc, lượng truyền, bộ nhớ của nó (Mục 4, 5) | 02.2, 02.3 | 02.13 |
| 6. So sánh ba thuật toán nhân hai ma trận bằng tỷ lệ nhân bản và kích thước reducer (Mục 6, 7) | 02.4, 02.5 | 02.8, 02.14 |

## Mức nhận biết

::: exercise Bài tập 02.6 (Số nguyên lớn nhất; Leskovec và cộng sự 2020, Exercise 2.3.1(a), tr. 40)
Một tệp rất lớn chứa $n\ge0$ số nguyên $a_1,\ldots,a_n$, viết thành dãy cặp $X=((1,a_1),\ldots,(n,a_n))$ và chia thành $m$ phần cho $m$ tác vụ Map. Thiết kế thuật toán MapReduce trả số nguyên lớn nhất của tệp; khóa của cặp đầu ra được bỏ đi.

- (a) Nêu hàm Map, Combine, Reduce.
- (b) Với $n\ge1$, chứng minh thuật toán đúng khi không có Combine và khi có Combine.
- (c) Đếm số cặp gửi tới các tác vụ Reduce khi không có Combine, và khi Combine chạy theo Thuật toán 02.20. Nêu cách xử lý tệp rỗng.
:::

::: hint
Dùng một khóa chung $\kappa_0$ như Thuật toán 02.24 để mọi giá trị về một reducer, rồi kiểm phép lấy giá trị lớn nhất theo các giả thiết của Mệnh đề 02.21.
:::

::: solution
**Câu (a).** Map trên $(i,a_i)$ phát $(\kappa_0,a_i)$. Combine và Reduce nhận $(\kappa_0,L)$ và phát $(\kappa_0,\max L)$.

**Câu (b).** *Không có Combine.* Mọi cặp trung gian có khóa $\kappa_0$, nên $L_{\kappa_0}$ là một hoán vị của $(a_1,\ldots,a_n)$, khác rỗng vì $n\ge1$. Kết quả của $\max$ không phụ thuộc thứ tự danh sách, nên giả thiết thứ ba của Mệnh đề 02.13 thỏa. Theo mệnh đề đó, Reduce được gọi đúng một lần, trên $L_{\kappa_0}$, và phát $\max_ia_i$.

*Có Combine.* Phép $x\oplus y=\max(x,y)$ trên $\mathbb Z$:

- giao hoán: $\max(x,y)=\max(y,x)$;
- kết hợp: $\max(\max(x,y),z)$ và $\max(x,\max(y,z))$ đều bằng số lớn nhất trong ba số $x,y,z$;
- với danh sách khác rỗng $L$, $\bigoplus L=\max L$.

Reduce phát $(\kappa_0,\phi(\bigoplus L))$ với $\phi$ là hàm đồng nhất, và Combine phát đúng một cặp $(\kappa_0,\bigoplus L)$. Các giả thiết của Mệnh đề 02.21 thỏa, nên với mọi cách hệ thống gọi Combine, đầu ra như khi không có Combine.

**Câu (c).** Không có Combine, Map phát một cặp cho mỗi số và mỗi cặp được gửi một lần: $H=n$. Với Thuật toán 02.20, phần $X_p$ khác rỗng có đúng một khóa $\kappa_0$, nên theo Mệnh đề 02.22(a) tác vụ $p$ gửi đúng một cặp; $H$ bằng số phần khác rỗng, tức $H=m$ khi mọi phần khác rỗng.

Với tệp rỗng, Map không phát cặp nào, không có nhóm, và Reduce không được gọi; chương trình chính phải báo "không có giá trị lớn nhất". Trả 0 là sai, vì tệp rỗng không có giá trị lớn nhất; dùng 0 làm giá trị khởi tạo của phép lấy giá trị lớn nhất cũng sai với tệp toàn số âm.

**Kiểm tra lại.** Hai tác vụ Map giữ $[2,4]$ và $[9]$: Combine phát $(\kappa_0,4)$ và $(\kappa_0,9)$, Reduce nhận $[4,9]$ và phát 9, đúng số lớn nhất của $2,4,9$; $H=2=m$, so với $H=3=n$ khi không có Combine.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 02.7 (Phép loại bản trùng kết hợp và giao hoán; Leskovec và cộng sự 2020, Exercise 2.3.6, tr. 41)
Một công việc MapReduce nhận một dãy các bộ (tuple), có thể có bộ trùng nhau. Hàm Map phát $(\eta,\eta)$ cho mỗi bộ $\eta$. Hàm Reduce là phép **loại bản trùng** (duplicate elimination): nhận $(\eta,[\eta,\ldots,\eta])$ và phát đúng một cặp $(\eta,\eta)$. Phép loại bản trùng kết hợp và giao hoán, nên một hàm Combine ở mỗi tác vụ Map loại được các bản trùng nằm cùng tác vụ đó (Leskovec và cộng sự 2020, §2.3.5, tr. 36). Chứng minh khẳng định này theo các câu sau.

Gọi $\mathcal F$ là tập các tập hữu hạn khác rỗng gồm các bộ, đồng nhất mỗi bộ $\eta$ với tập $\{\eta\}$. Với dãy khác rỗng $\mathbf u=(\eta_1,\ldots,\eta_\lambda)$, gọi $\Delta(\mathbf u)=\{\eta_1,\ldots,\eta_\lambda\}$ là tập các bộ phân biệt của $\mathbf u$.

- (a) Chứng minh phép hợp $T\cup T'$ đóng, kết hợp và giao hoán trên $\mathcal F$.
- (b) Với $\oplus=\cup$ và phép gộp của dãy theo Định nghĩa 02.6, chứng minh $\Delta(\eta_1,\ldots,\eta_\lambda)=\bigoplus(\{\eta_1\},\ldots,\{\eta_\lambda\})$. Suy ra $\Delta(\mathbf u\cdot\mathbf u')=\Delta(\mathbf u)\cup\Delta(\mathbf u')$ với hai dãy khác rỗng $\mathbf u,\mathbf u'$, và $\Delta(\mathbf u)$ không phụ thuộc thứ tự các phần tử của $\mathbf u$.
- (c) Suy ra dùng hàm Reduce trên làm hàm Combine thì đầu ra của công việc không đổi.
:::

::: hint
Ở câu (a), chứng minh hai tập bằng nhau bằng cách chỉ ra một phần tử thuộc tập này khi và chỉ khi nó thuộc tập kia. Ở câu (b), quy nạp theo $\lambda$ rồi dùng Bổ đề 02.7.
:::

::: solution
**Câu (a).** *Đóng.* Hợp của hai tập hữu hạn khác rỗng là tập hữu hạn khác rỗng.

*Kết hợp.* Với $T,T',T''\in\mathcal F$ và một bộ $x$, viết $\lor$ cho phép "hoặc":
$$
\begin{aligned}
&x\in(T\cup T')\cup T''\\
\Leftrightarrow{}&(x\in T\lor x\in T')\lor x\in T''\\
\Leftrightarrow{}&x\in T\lor(x\in T'\lor x\in T'')\\
\Leftrightarrow{}&x\in T\cup(T'\cup T'').
\end{aligned}
$$
Dòng giữa dùng tính kết hợp của phép $\lor$. Hai tập có cùng các phần tử nên bằng nhau.

*Giao hoán.* $x\in T\cup T'\iff x\in T\lor x\in T'\iff x\in T'\lor x\in T\iff x\in T'\cup T$, vì phép $\lor$ giao hoán.

**Câu (b).** Quy nạp theo $\lambda$. Với $\lambda=1$, $\bigoplus(\{\eta_1\})=\{\eta_1\}=\Delta(\eta_1)$. Giả sử đẳng thức đúng với $\lambda-1\ge1$. Theo Định nghĩa 02.6,
$$
\begin{aligned}
&\textstyle\bigoplus(\{\eta_1\},\ldots,\{\eta_\lambda\})\\
={}&\textstyle\bigoplus(\{\eta_1\},\ldots,\{\eta_{\lambda-1}\})\cup\{\eta_\lambda\}\\
={}&\{\eta_1,\ldots,\eta_{\lambda-1}\}\cup\{\eta_\lambda\}\\
={}&\{\eta_1,\ldots,\eta_\lambda\}.
\end{aligned}
$$

Theo câu (a), $\cup$ kết hợp và giao hoán trên $\mathcal F$, nên Bổ đề 02.7 áp dụng được. Với $\mathbf u=(\eta_1,\ldots,\eta_\lambda)$ và $\mathbf u'=(\eta'_1,\ldots,\eta'_{\lambda'})$, đặt $\mathbf s=(\{\eta_1\},\ldots,\{\eta_\lambda\})$ và $\mathbf s'=(\{\eta'_1\},\ldots,\{\eta'_{\lambda'}\})$; theo đẳng thức vừa chứng minh, $\Delta(\mathbf u)=\bigoplus\mathbf s$ và $\Delta(\mathbf u')=\bigoplus\mathbf s'$.

Bổ đề 02.7(a) cho
$$
\begin{aligned}
\Delta(\mathbf u\cdot\mathbf u')&=\textstyle\bigoplus(\mathbf s\cdot\mathbf s')\\
&=\textstyle\bigoplus\mathbf s\cup\textstyle\bigoplus\mathbf s'\\
&=\Delta(\mathbf u)\cup\Delta(\mathbf u'),
\end{aligned}
$$
và Bổ đề 02.7(b) cho $\Delta$ không đổi khi hoán vị các phần tử của $\mathbf u$.

Loại bản trùng trên từng đoạn của dãy rồi loại bản trùng trên các kết quả cho cùng tập với loại bản trùng trên cả dãy, theo thứ tự bất kỳ: đó là nghĩa của khẳng định "phép loại bản trùng kết hợp và giao hoán".

**Câu (c).** Viết công việc theo dạng của Mệnh đề 02.21 với $E=\mathcal F$:

- Map phát $(\eta,\{\eta\})$, tức cặp $(\eta,\eta)$ khi đồng nhất $\eta$ với $\{\eta\}$;
- mọi giá trị của khóa $\eta$ bằng $\{\eta\}$, nên với mọi danh sách khác rỗng $L$ của khóa $\eta$, $\bigoplus L=\{\eta\}$ theo câu (b);
- Reduce phát đúng một cặp $(\eta,\{\eta\})=(\eta,\phi(\bigoplus L))$ với $\phi$ là hàm đồng nhất;
- dùng Reduce làm Combine: mỗi lần gọi trên $(\eta,L)$ phát đúng một cặp $(\eta,\bigoplus L)$, cùng khóa và cùng kiểu giá trị.

Theo câu (a), $\oplus=\cup$ kết hợp và giao hoán. Các giả thiết của Mệnh đề 02.21 thỏa, nên với mọi cách hệ thống gọi Combine, đầu ra như khi không có Combine. Combine không thay được Reduce: hai bản của cùng một bộ nằm ở hai tác vụ Map chỉ gặp nhau ở Reduce.

**Kiểm tra lại.** Với $\mathbf u=(2,4,2)$ và $\mathbf u'=(4)$: $\Delta(\mathbf u)\cup\Delta(\mathbf u')=\{2,4\}\cup\{4\}=\{2,4\}$, bằng $\Delta(2,4,2,4)=\{2,4\}$. Đổi thứ tự thành $(4,2,2,4)$ vẫn cho $\{2,4\}$.
:::

::: exercise Bài tập 02.8 (Reducer phủ nhiều ô nhất khi nhận số hàng bằng số cột; Leskovec và cộng sự 2020, Exercise 2.6.2(a), tr. 74)
Trong lập luận cận dưới của Nhận xét 02.39 cho thuật toán nhân hai ma trận $N\times N$ bằng một công việc, một reducer nhận $s$ hàng đủ của $A$ và $t$ cột đủ của $B$, $s,t\ge0$ nguyên, với $N(s+t)\le q$; reducer đó tính được $st$ ô của $AB$. Chứng minh rằng với kích thước reducer $q$ cố định, số ô reducer tính được lớn nhất khi nó nhận số hàng của $A$ bằng số cột của $B$, và $st\le q^2/(4N^2)$.
:::

::: hint
Viết $st$ theo tổng $\nu=s+t$ và hiệu $s-t$.
:::

::: solution
Đặt $\nu=s+t$. Từ $(s+t)^2-(s-t)^2=4st$:
$$
st=\frac{\nu^2-(s-t)^2}{4}.
$$

- *Với $\nu$ cố định*, $st$ lớn nhất khi $\lvert s-t\rvert$ nhỏ nhất, tức $s=t=\nu/2$ khi $\nu$ chẵn, và $\lvert s-t\rvert=1$ khi $\nu$ lẻ. Mỗi lần chuyển một cột thành một hàng khi $s<t-1$ (hay ngược lại) làm $\lvert s-t\rvert$ giảm 2 và $st$ tăng.
- *Theo $\nu$*, $st\le\nu^2/4$ tăng theo $\nu$, và điều kiện bộ nhớ cho $\nu\le q/N$.

Vậy $st\le\frac14\big(\frac qN\big)^2=\frac{q^2}{4N^2}$, dấu bằng khi và chỉ khi $s=t$ và $N(s+t)=q$, tức $s=t=q/(2N)$. Với $q$ cố định, mọi cách chia lệch nhận cùng $N(s+t)$ giá trị nhưng tính ít ô hơn cách chia đều.

**Kiểm tra lại.** Với $N=1000$, $q=2\cdot10^4$ của Mục 7: $s+t\le20$. Chia đều $s=t=10$ cho $100=q^2/(4N^2)=4\cdot10^8/(4\cdot10^6)$ ô; chia lệch $s=5$, $t=15$ chỉ cho 75 ô. Reducer của Thuật toán 02.37 nhận $s=t=N/g$, với $q=2N^2/g$: $st=N^2/g^2=q^2/(4N^2)$, đúng dấu bằng.
:::

## Mức vận dụng

::: exercise Bài tập 02.9 (Tập giá trị phân biệt và số giá trị phân biệt; Leskovec và cộng sự 2020, Exercise 2.3.1(c), (d), tr. 40)
Một tệp rất lớn chứa $n$ số nguyên $a_1,\ldots,a_n$, viết thành dãy cặp $X=((1,a_1),\ldots,(n,a_n))$ và chia thành $m$ phần cho $m$ tác vụ Map. Gọi $D$ là số giá trị phân biệt của tệp. Thiết kế thuật toán MapReduce trả:

- (a) chính tập các số nguyên của tệp, mỗi số xuất hiện đúng một lần;
- (b) số $D$.

Khóa của mỗi cặp đầu ra được bỏ đi. Với mỗi câu, nêu hàm Map, Combine, Reduce, chứng minh tính đúng, nêu cách xử lý tệp rỗng, và đếm số cặp gửi tới các tác vụ Reduce cùng số cặp đầu ra của mỗi công việc.
:::

::: hint
Ở câu (a), dùng chính số nguyên làm khóa để các bản trùng gặp nhau ở một reducer; khóa đầu ra bị bỏ, nên giá trị đầu ra phải mang số nguyên. Ở câu (b), đếm các cặp đầu ra của câu (a).
:::

::: solution
**Câu (a).** Map trên $(i,a_i)$ phát $(a_i,a_i)$. Combine và Reduce nhận $(a,L)$ và phát một cặp $(a,a)$; bỏ khóa của cặp đầu ra còn giá trị $a$.

- *Tính đúng.* Khóa của $Z$ là đúng các giá trị phân biệt của tệp. Theo Mệnh đề 02.13, Reduce được gọi đúng một lần cho mỗi giá trị đó và phát đúng một cặp; một số không có trong tệp không là khóa. Vậy đầu ra là tập các giá trị, mỗi giá trị một lần.
- *Combine.* Công việc này là phép loại bản trùng của Bài tập 02.7 với bộ $\eta$ là một số nguyên. Theo Bài tập 02.7(c), dùng Reduce làm Combine không đổi đầu ra.
- *Tệp rỗng.* Không có cặp trung gian nào, đầu ra rỗng, đúng là tập rỗng.
- *Số cặp.* Map phát $n$ cặp. Không có Combine, $H=n$. Với Thuật toán 02.20, theo Mệnh đề 02.22(a), tác vụ $p$ gửi một cặp cho mỗi giá trị phân biệt của phần $X_p$, nên $H$ bằng tổng các số đó và $H\le n$. Đầu ra có $D$ cặp.

**Câu (b).** Dùng hai công việc nối tiếp, như hai công việc của Thuật toán 02.40.

- *Công việc 1* là câu (a).
- *Công việc 2.* Map đổi mỗi cặp $(a,a)$ thành $(\kappa_0,1)$; Combine và Reduce là REDUCE-CỘNG; giá trị của cặp đầu ra là $D$.
- *Tệp rỗng.* Công việc 1 không có đầu ra, công việc 2 không có nhóm và Reduce không được gọi; chương trình chính trả $D=0$.

*Tính đúng.* Theo câu (a), đầu ra của công việc 1 có đúng một cặp cho mỗi giá trị phân biệt, tức $D$ cặp. Ở công việc 2, $L_{\kappa_0}$ gồm $D$ số 1 khi không có Combine. Phép cộng kết hợp, giao hoán, nên theo Mệnh đề 02.21 với $\phi$ đồng nhất và Mệnh đề 02.13, Reduce phát tổng $D$ với mọi cách gọi Combine.

*Số cặp.*

| Công việc | Cặp gửi tới Reduce, không Combine | Cặp gửi tới Reduce, có Combine | Cặp đầu ra |
|---|---|---|---|
| 1 | $n$ | tổng qua $p$ số giá trị phân biệt của $X_p$, $\le n$ | $D$ |
| 2 | $D$ | số phần khác rỗng của đầu vào công việc 2 | 1 |

*Hai cách khác.*

- Một công việc với trạng thái gộp là tập: Map phát $(\kappa_0,\{a_i\})$; Combine và Reduce gộp bằng $\cup$, kết hợp và giao hoán theo Bài tập 02.7(a); hàm hoàn tất là $\phi(T)=\lvert T\rvert$. Theo Mệnh đề 02.21, cách này trả đúng $D$, và có Combine thì mỗi tác vụ Map gửi một cặp. Nhưng một reducer duy nhất phải giữ cả tập $D$ giá trị trong bộ nhớ, và mỗi cặp gửi đi mang cả tập giá trị phân biệt của một phần.
- Cộng số giá trị phân biệt của từng tác vụ Map thì sai khi một giá trị có mặt ở hai tác vụ: $\lvert T\cup T'\rvert<\lvert T\rvert+\lvert T'\rvert$ khi $T\cap T'\ne\varnothing$, nên số lượng không phải một trạng thái gộp được bằng phép cộng.

**Kiểm tra lại.** Tệp $2,4,2$ với hai tác vụ Map giữ $[2,4]$ và $[2]$:

- công việc 1: Reduce nhận khóa 2 với $[2,2]$ và khóa 4 với $[4]$, phát $(2,2)$ và $(4,4)$; tập là $\{2,4\}$;
- công việc 2: nhận 2 cặp, phát $(\kappa_0,2)$, nên $D=2$;
- cộng số giá trị phân biệt của hai phần cho $2+1=3\ne2$.
:::

::: exercise Bài tập 02.10 (Lệch tải giữa các reducer trong đếm từ; Leskovec và cộng sự 2020, Exercise 2.2.1, tr. 30)
Chạy đếm từ theo Thuật toán 02.11 trên một kho lớn như một bản sao của web, với 100 tác vụ Map và một số tác vụ Reduce.

- (a) Không dùng hàm Combine. Đánh giá độ chênh lệch thời gian xử lý danh sách giá trị giữa các reducer, và giải thích.
- (b) Giao ngẫu nhiên các reducer cho 10 tác vụ Reduce. Đánh giá lệch tải (skew) giữa các tác vụ. Làm lại với $10\,000$ tác vụ Reduce.
- (c) Dùng hàm Combine ở 100 tác vụ Map. Đánh giá lệch tải giữa các reducer, và giải thích.
:::

::: hint
Thời gian của reducer cho từ $w$ tỷ lệ với độ dài $\lvert L_w\rvert$. So tải của từ phổ biến nhất với tải trung bình của một tác vụ Reduce; ở câu (c), dùng Mệnh đề 02.22(a).
:::

::: solution
**Mô hình.** Tần suất từ theo phân phối Zipf (Leskovec và cộng sự 2020, §1.3.6, tr. 15–16): từ đứng thứ $\xi$ theo số lần xuất hiện giảm dần có $c(w)\approx\alpha\,\xi^{-1/2}$, với một hằng số $\alpha>0$. Giả sử kho có $\lvert\mathcal W\rvert=10^6$ từ phân biệt. Tổng số lần xuất hiện là
$$
\alpha\sum_{\xi=1}^{10^6}\xi^{-1/2}\approx1\,998{,}5\,\alpha .
$$
Reducer của từ $w$ làm $c(w)-1$ phép cộng; ta lấy $c(w)$ làm tải của nó.

**Câu (a).** Không có Combine, $\lvert L_w\rvert=c(w)$. Từ thứ nhất có danh sách dài $\alpha$, từ thứ $10^6$ có danh sách dài $\alpha\cdot(10^6)^{-1/2}=\alpha/1\,000$. Thời gian các reducer chênh nhau tới $1\,000$ lần, nên lệch tải đáng kể.

**Câu (b).** Mỗi từ được giao cho một tác vụ với xác suất $1/r$, độc lập với các từ khác. Tải của một tác vụ là tổng $c(w)$ của các từ được giao cho nó:

- kỳ vọng: $1\,998{,}5\,\alpha/r$;
- phương sai: $\frac1r\big(1-\frac1r\big)\sum_\xi\alpha^2\xi^{-1}\approx14{,}39\,\alpha^2\cdot\frac1r\big(1-\frac1r\big)$, vì $\sum_{\xi=1}^{10^6}\xi^{-1}\approx\ln10^6+0{,}577\approx14{,}39$.

*Với $r=10$.* Kỳ vọng $199{,}85\,\alpha$; phương sai $14{,}39\cdot0{,}09\,\alpha^2\approx1{,}30\,\alpha^2$, độ lệch chuẩn khoảng $1{,}14\,\alpha$, tức $0{,}57\%$ kỳ vọng. Từ phổ biến nhất chỉ thêm $\alpha$, khoảng $0{,}5\%$ kỳ vọng. Mỗi tác vụ gồm khoảng $10^5$ từ, nên mười tác vụ có tải gần bằng nhau.

Kết luận này dựa trên số mũ $1/2$ của MMDS. Với $c(w)\approx\alpha\,\xi^{-1}$, tổng số lần xuất hiện là $\alpha\sum_\xi\xi^{-1}\approx14{,}39\,\alpha$, và với $r=10$:

- kỳ vọng tải: $1{,}44\,\alpha$;
- tác vụ nhận từ thứ nhất: $\alpha+(14{,}39-1)\,\alpha/10\approx2{,}34\,\alpha$, gấp khoảng $1{,}6$ lần kỳ vọng;
- độ lệch chuẩn: $\sqrt{\sum_\xi\xi^{-2}\cdot0{,}09}\,\alpha\approx\sqrt{1{,}645\cdot0{,}09}\,\alpha\approx0{,}38\,\alpha$, tức $27\%$ kỳ vọng.

Khi đó mười tác vụ đã lệch tải đáng kể.

*Với $r=10\,000$.* Kỳ vọng khoảng $0{,}2\,\alpha$; mỗi tác vụ chỉ gồm khoảng 100 từ. Tác vụ nhận từ phổ biến nhất có tải khoảng $\alpha+0{,}2\,\alpha=1{,}2\,\alpha$, gấp 6 lần kỳ vọng. Theo Định nghĩa 02.16, pha Reduce kéo dài theo tác vụ đó, khoảng 6 lần thời gian của một tác vụ trung bình. Theo Nhận xét 02.18, lệch tải giảm khi số tác vụ lớn hơn nhiều so với số máy, để một máy chạy lần lượt nhiều tác vụ ngắn trong lúc một máy khác chạy tác vụ dài.

**Câu (c).** Theo Mệnh đề 02.22(a), mỗi tác vụ Map gửi đúng một cặp cho mỗi từ có trong phần của nó, nên $\lvert L_w\rvert\le100$ và mỗi reducer làm không quá 99 phép cộng. Danh sách dài nhất có 100 giá trị, so với $\alpha$ giá trị khi không có Combine. Gọi $\tau$ là thời gian một phép cộng, như trong Mệnh đề 02.17; thời gian mỗi reducer không vượt $99\tau$, dù số mũ của luật Zipf là bao nhiêu. Phần lớn phép cộng của từ phổ biến chuyển sang Combine ở các tác vụ Map, và các tác vụ Map đọc những phần kho cùng cỡ.

**Kiểm tra lại.** So tổng với tích phân, $2\sqrt{10^6+1}-2\le\sum_{\xi=1}^{10^6}\xi^{-1/2}\le2\sqrt{10^6}-1$, tức tổng nằm giữa $1\,998{,}0$ và $1\,999$. Với $r=10\,000$ và số mũ $1/2$, độ lệch chuẩn của tải một tác vụ là $\sqrt{14{,}39\cdot10^{-4}}\,\alpha\approx0{,}038\,\alpha$. Tác vụ nhận từ thứ nhất có tải $1{,}2\,\alpha$: riêng từ thứ nhất góp $\alpha$, gấp 5 lần kỳ vọng $0{,}2\,\alpha$, các từ còn lại góp thêm khoảng $0{,}2\,\alpha$. Tải đó cách kỳ vọng $1{,}0\,\alpha\approx26$ độ lệch chuẩn, nên lệch tải ở câu (b) không do dao động ngẫu nhiên của phép giao.
:::

## Thực hành

Các nhiệm vụ dưới đây chạy gói mã `materials/lec-02/code/` (tải [`materials/lec-02/code.zip`](materials/lec-02/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp `practice-README.md` liệt kê các tệp và hàm. Hàm `cong_viec_co_bo_dem` của `mapreduce_mo_phong.py` chạy một công việc và trả kèm bộ đếm: `I`, `H`, `C` theo Định nghĩa 02.2, `q` là độ dài lớn nhất của một danh sách $L_\kappa$, và `tai_cac_tac_vu()` là tổng độ dài các danh sách của mỗi tác vụ Reduce. Tham số `cac_phan` cho trước cách chia đầu vào thành các phần.

::: exercise Bài tập 02.11 (Mô phỏng lệch tải trong đếm từ; Leskovec và cộng sự 2020, Exercise 2.2.1, tr. 30)
Mô phỏng Bài tập 02.10 trên một kho nhỏ theo cùng mô hình Zipf: kho có $\lvert\mathcal W\rvert=1\,000$ từ phân biệt, từ thứ $\xi$ xuất hiện $\operatorname{round}(1\,000/\sqrt\xi)$ lần; các lần xuất hiện được xáo trộn bằng `random.seed(2)` rồi `random.shuffle`, và chia thành 100 phần liền nhau bằng `chia_dau_vao`, mỗi phần là một văn bản của một tác vụ Map.

- (a) Chạy đếm từ không có Combine và có Combine là `reduce_cong`, mỗi trường hợp với $r=10$ và $r=100$ tác vụ Reduce. Ghi $H$, $q$ và tỷ số giữa tải lớn nhất và tải trung bình của các tác vụ Reduce.
- (b) Đối chiếu các số đo với lời giải Bài tập 02.10.
- (c) Khi máy có Docker, chạy đếm từ trên cụm Hadoop của `examples/lec-02/hadoop-compose/` theo tệp README của bộ mã đó. Đối chiếu ba bộ đếm Map output records, Combine output records và Reduce output records với Mệnh đề 02.15, Mệnh đề 02.22(a) và Hệ quả 02.14.
:::

::: hint
Tạo danh sách từ bằng `[w for w, c in dem.items() for _ in range(c)]`, nối mỗi phần thành một chuỗi, và truyền `kich_thuoc=so_tu` để `I` đếm từ.
:::

::: solution
**Câu (a).**

```python
import random
from mapreduce_mo_phong import cong_viec_co_bo_dem, chia_dau_vao
from dem_tu import map_dem_tu, reduce_cong, so_tu

dem = {f"w{xi}": round(1000 / xi ** 0.5) for xi in range(1, 1001)}
tu = [w for w, c in dem.items() for _ in range(c)]
random.seed(2)
random.shuffle(tu)
cac_phan = [[(p, " ".join(phan))] for p, phan in enumerate(chia_dau_vao(tu, 100))]
X = [cap for phan in cac_phan for cap in phan]
print(len(tu))
for combine in (None, reduce_cong):
    for r in (10, 100):
        Y, bd = cong_viec_co_bo_dem(X, map_dem_tu, reduce_cong, 100, r,
                                    combine_fn=combine, cac_phan=cac_phan,
                                    kich_thuoc=so_tu)
        assert sorted(Y) == sorted(dem.items())
        tai = bd.tai_cac_tac_vu()
        print(combine is not None, r, bd.H, bd.q, max(tai),
              round(max(tai) / (sum(tai) / r), 2))
```

Chương trình in `61806` rồi bốn dòng:

| Combine | $r$ | $H$ | $q$ | Tải lớn nhất | Lớn nhất / trung bình |
|---|---:|---:|---:|---:|---:|
| không | 10 | 61 806 | 1 000 | 7 264 | 1,18 |
| không | 100 | 61 806 | 1 000 | 1 533 | 2,48 |
| có | 10 | 41 660 | 100 | 4 807 | 1,15 |
| có | 100 | 41 660 | 100 | 827 | 1,99 |

**Câu (b).**

- *Không có Combine.* $q=1\,000=c(w_1)$, còn từ hiếm nhất có $c=\operatorname{round}(1\,000/\sqrt{1\,000})=32$: danh sách dài nhất gấp khoảng 31 lần danh sách ngắn nhất, như câu (a) của Bài tập 02.10.
- *Số tác vụ Reduce.* Riêng từ thứ nhất chiếm $1\,000/61\,806$ tổng tải, nên tỷ số giữa tải của nó và tải trung bình một tác vụ là $r\cdot1\,000/61\,806$: khoảng $0{,}16$ với $r=10$ và $1{,}6$ với $r=100$. Với $r=10$, mỗi tác vụ nhận khoảng 100 từ và tải lớn nhất chỉ hơn trung bình $18\%$; với $r=100$, mỗi tác vụ nhận khoảng 10 từ, tác vụ nhận từ thứ nhất vượt trung bình ngay từ một từ, và tải lớn nhất gấp $2{,}48$ lần trung bình. Câu (b) của Bài tập 02.10 có cùng xu hướng: tỷ số đó là $0{,}005$ với $r=10$ và 5 với $r=10\,000$.
- *Có Combine.* $q=100$, đúng bằng số tác vụ Map, như câu (c) của Bài tập 02.10; $H$ giảm từ $61\,806$ xuống $41\,660$, khoảng $33\%$.

**Câu (c).** Trên hai tệp chứa $d_1=$ "mèo chó mèo" và $d_2=$ "chó chim", với $r=2$, đầu ra là chim 1, chó 2, mèo 2. Khi Combine chạy một lần ở mỗi tác vụ Map, ba bộ đếm là:

- Map output records $=\sum_i\ell_i=3+2=5$ (Mệnh đề 02.15);
- Combine output records $=\sum_p\lvert\mathcal W(X_p)\rvert=2+2=4$ (Mệnh đề 02.22(a));
- Reduce output records $=\lvert\mathcal W\rvert=3$ (Hệ quả 02.14).

Hadoop có thể gọi Combine theo cách khác ở lần chạy khác. Lượng $H$ gửi tới các tác vụ Reduce luôn nằm giữa 4 và 5 (Mệnh đề 02.22(b)); bộ đếm Combine output records còn tính cả các lần gọi Combine ở phía tác vụ Reduce, nếu có (Nhận xét 02.26), nên có thể khác 4. Không có Docker, ống lệnh `printf 'mèo chó mèo\nchó chim\n' | python3 mapper.py | sort | python3 reducer.py` trong gói mã cho cùng đầu ra.

**Kiểm tra lại.** Không có Combine, $H=61\,806$ bằng số từ của kho, đúng Mệnh đề 02.15. Có Combine, theo Mệnh đề 02.22(a), $H=41\,660$ là tổng qua 100 phần số từ phân biệt của mỗi phần, và $q=100$ bằng số tác vụ Map. Dòng `assert` không báo lỗi ở cả bốn lần chạy: đầu ra bằng từ điển `dem`.
:::

::: exercise Bài tập 02.12 (Chạy các thuật toán số lớn nhất và giá trị phân biệt; Leskovec và cộng sự 2020, Exercise 2.3.1(a), (c), (d), tr. 40)
Tệp gồm 16 số nguyên là các phần tử của ma trận $A$ trong Ví dụ 02.3, chia thành $m=4$ phần theo bốn khối con của Ví dụ 02.11:

- phần 1 ($A_{11}$): $1,2,0,1$;
- phần 2 ($A_{12}$): $0,1,2,0$;
- phần 3 ($A_{21}$): $2,0,1,1$;
- phần 4 ($A_{22}$): $1,1,0,2$.

- (a) Lập vết bằng tay công việc 1 của Bài tập 02.9(b) có Combine theo Thuật toán 02.20: các cặp mỗi phần gửi đi sau Combine, danh sách $L_\kappa$ của mỗi khóa và đầu ra.
- (b) Viết các hàm Map, Combine, Reduce của Bài tập 02.6 và Bài tập 02.9 bằng Python, chạy chúng bằng `cong_viec_co_bo_dem` với $r=2$, không có và có Combine; công việc 2 của Bài tập 02.9(b) chạy với $m=r=1$.
- (c) Ghi đầu ra và $H$ của mỗi công việc, cùng $q$ của công việc 1 trong Bài tập 02.9(b). Đối chiếu với các công thức đếm của hai bài đó.
:::

::: hint
Ở câu (a), Combine của mỗi phần phát một cặp cho mỗi giá trị phân biệt của phần đó. Ở câu (b), đánh số các phần tử từ 1 đến 16 theo thứ tự trên để tạo các cặp $(i,a_i)$, và truyền bốn phần qua `cac_phan`.
:::

::: solution
**Câu (a).** Map phát $(a,a)$ cho mỗi số $a$; Combine của mỗi phần giữ một cặp cho mỗi giá trị phân biệt, theo thứ tự gặp lần đầu:

| Phần | Số | Gửi đi sau Combine |
|---|---|---|
| 1 | $1,2,0,1$ | $(1,1)$, $(2,2)$, $(0,0)$ |
| 2 | $0,1,2,0$ | $(0,0)$, $(1,1)$, $(2,2)$ |
| 3 | $2,0,1,1$ | $(2,2)$, $(0,0)$, $(1,1)$ |
| 4 | $1,1,0,2$ | $(1,1)$, $(0,0)$, $(2,2)$ |

Nhóm theo khóa cho $L_0=[0,0,0,0]$, $L_1=[1,1,1,1]$, $L_2=[2,2,2,2]$; Reduce phát $(0,0)$, $(1,1)$, $(2,2)$. Công việc gửi $H=4\cdot3=12$ cặp, và mỗi danh sách dài $q=4$.

**Câu (b).**

```python
from mapreduce_mo_phong import cong_viec_co_bo_dem
from dem_tu import reduce_cong

K0 = "k0"
map_max = lambda i, a: [(K0, a)]
reduce_max = lambda k, L: [(k, max(L))]
map_khoa_so = lambda i, a: [(a, a)]
reduce_loai_trung = lambda k, L: [(k, k)]
map_mot = lambda k, a: [(K0, 1)]

khoi = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
cac_phan = [[(4 * p + t + 1, a) for t, a in enumerate(B)] for p, B in enumerate(khoi)]
for co in (False, True):
    Y, bd = cong_viec_co_bo_dem(None, map_max, reduce_max, 4, 2,
                                combine_fn=reduce_max if co else None,
                                cac_phan=cac_phan)
    Y1, bd1 = cong_viec_co_bo_dem(None, map_khoa_so, reduce_loai_trung, 4, 2,
                                  combine_fn=reduce_loai_trung if co else None,
                                  cac_phan=cac_phan)
    Y2, bd2 = cong_viec_co_bo_dem(Y1, map_mot, reduce_cong, 1, 1,
                                  combine_fn=reduce_cong if co else None)
    print(co, Y, bd.H, sorted(Y1), bd1.H, bd1.q, Y2, bd2.H)
```

Chương trình in

```
False [('k0', 2)] 16 [(0, 0), (1, 1), (2, 2)] 16 7 [('k0', 3)] 3
True [('k0', 2)] 4 [(0, 0), (1, 1), (2, 2)] 12 4 [('k0', 3)] 1
```

**Câu (c).**

- *Số lớn nhất* (Bài tập 02.6): đầu ra 2. Không có Combine, $H=n=16$; có Combine, $H=m=4$ vì cả bốn phần khác rỗng.
- *Tập giá trị phân biệt* (Bài tập 02.9(a)): đầu ra $\{0,1,2\}$, $D=3$. Không có Combine, $H=16$ và $q=7$: số 1 xuất hiện $2+1+2+2=7$ lần. Có Combine, mỗi phần chứa cả ba giá trị 0, 1, 2, nên $H=3+3+3+3=12$, và mỗi khóa nhận một cặp từ mỗi phần: $q=4$.
- *Số giá trị phân biệt* (Bài tập 02.9(b)): công việc 2 trả 3. Nó nhận $D=3$ cặp; không có Combine $H=D=3$, có Combine $H=1$, bằng số phần khác rỗng của đầu vào công việc 2.

**Kiểm tra lại.** Ba giá trị xuất hiện $5$, $7$ và $4$ lần, tổng $5+7+4=16=n$; mọi phần có đủ ba giá trị, nên Combine chỉ bớt được $16-12=4$ cặp ở công việc 1.
:::

::: exercise Bài tập 02.13 (Đo chi phí truyền thông của nhân ma trận–véc-tơ; Leskovec và cộng sự 2020, Exercise 2.5.1(a), tr. 59)
Dùng ma trận và véc-tơ của Ví dụ 02.3,
$$
A=\begin{bmatrix}1&2&0&1\\0&1&2&0\\2&0&1&1\\1&1&0&2\end{bmatrix},
$$
$v=(1,2,3,4)$, ma trận lưu đủ $n=16$ bản ghi, với $m=4$ tác vụ Map. Đo $I$, $H$ và $C$ bằng `do_nhan_ma_tran_vec_to` và `do_nhan_theo_dai` của `ma_tran_vec_to.py`, không có và có Combine, cho bốn cách chạy:

- Thuật toán 02.27, mỗi phần là một khối con $2\times2$ (`ban_ghi_theo_khoi(A, 2)`);
- Thuật toán 02.27, mỗi phần là một hàng (`ban_ghi_theo_hang(A)`);
- Thuật toán 02.31 với $\beta=2$, mỗi dải hai phần;
- Thuật toán 02.31 với $\beta=4$, mỗi dải một phần.

- (a) Lập bảng các số đo và đối chiếu với Mệnh đề 02.30, Mệnh đề 02.32 và Bài tập 02.3.
- (b) Chọn cách chạy có $C$ nhỏ nhất khi có Combine, và giải thích bằng hai phần $I$ và $H$.
:::

::: hint
$I$ chỉ phụ thuộc số phần và độ dài đoạn $v$ mỗi tác vụ đọc; $H$ có Combine phụ thuộc số hàng phân biệt trong mỗi phần.
:::

::: solution
**Câu (a).**

```python
from ma_tran_vec_to import (do_nhan_ma_tran_vec_to, do_nhan_theo_dai,
                            ban_ghi_theo_khoi, ban_ghi_theo_hang)

A = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
v = [1, 2, 3, 4]
for co in (False, True):
    y, a = do_nhan_ma_tran_vec_to(ban_ghi_theo_khoi(A, 2), v, m=4, combine=co)
    y, b = do_nhan_ma_tran_vec_to(ban_ghi_theo_hang(A), v, m=4, combine=co)
    y, c = do_nhan_theo_dai(ban_ghi_theo_khoi(A, 2), v, beta=2, m_moi_dai=2, combine=co)
    y, d = do_nhan_theo_dai(ban_ghi_theo_khoi(A, 2), v, beta=4, m_moi_dai=1, combine=co)
    print(co, y, [(x.I, x.H, x.C) for x in (a, b, c, d)])
```

Mọi lần chạy cho $y=(9,8,9,11)$. Các bộ $(I,H,C)$:

| Cách chạy | $I$ | $H$, không Combine | $C$, không Combine | $H$, có Combine | $C$, có Combine |
|---|---:|---:|---:|---:|---:|
| theo hàng, phần là khối con | 32 | 16 | 48 | 8 | 40 |
| theo hàng, phần là một hàng | 32 | 16 | 48 | 4 | 36 |
| dải, $\beta=2$ | 24 | 16 | 40 | 8 | 32 |
| dải, $\beta=4$ | 20 | 16 | 36 | 16 | 36 |

Đối chiếu:

- $I=n+mN=16+4\cdot4=32$ (Mệnh đề 02.30(a)); $I=n+mN/\beta$ cho $16+4\cdot2=24$ và $16+4\cdot1=20$ (Mệnh đề 02.32).
- Không có Combine, $H=n=16$ ở mọi cách (Mệnh đề 02.30(b)), và $C=2n+mN/\beta$ cho $48$, $40$, $36$ với $\beta=1,2,4$ (Bài tập 02.3, với $\beta=1$ là Thuật toán 02.27).
- Có Combine, $H$ là tổng qua các phần số hàng phân biệt của phần (Mệnh đề 02.30(b)): khối con cắt 2 hàng, $4\cdot2=8$; một hàng, $4\cdot1=4$; dải $\beta=2$ có cùng bốn khối, $8$; dải $\beta=4$ mỗi phần là một cột, cắt 4 hàng, $4\cdot4=16$.

**Câu (b).** Dải $\beta=2$ cho $C=32$, nhỏ nhất. Hai cách còn lại mỗi cách tối ưu một phần: chia theo hàng cho $H=4$ nhỏ nhất nhưng mỗi tác vụ đọc cả $v$, $I=32$; dải $\beta=4$ cho $I=20$ nhỏ nhất nhưng mỗi phần chỉ có một phần tử của mỗi hàng, nên Combine không gộp được gì và $H=16$. Dải $\beta=2$ giảm $I$ đi 8 mà vẫn để mỗi phần chứa hai phần tử của mỗi hàng nó cắt, nên Combine còn giảm $H$ một nửa.

**Kiểm tra lại.** Mỗi dòng có $C=I+H$, chẳng hạn $24+8=32$. Dòng dải $\beta=4$ có Combine trùng câu hỏi tự kiểm tra 2 của Mục 5 trong ghi chú: $I=20$, $H=16$.
:::

::: exercise Bài tập 02.14 (Ba thuật toán nhân hai ma trận ở cấp 12; Leskovec và cộng sự 2020, Exercise 2.5.1(d), tr. 59, và Exercise 2.6.2, tr. 74)
Sinh hai ma trận $A,B\in\mathbb Z^{12\times12}$ bằng `random.seed(1)` và `random.randint(0, 9)` cho từng phần tử, theo thứ tự hàng của $A$ rồi hàng của $B$; các số đếm dưới đây không phụ thuộc giá trị phần tử.

- (a) Chạy `do_mot_cong_viec`, `do_theo_nhom` và `do_hai_cong_viec` của `nhan_ma_tran.py` với $g\in\{2,3,4,6\}$, so tích với `nhan_truc_tiep`, và ghi $H$, $q$ của mỗi lần chạy; với hai công việc, ghi $H_1+H_2$ và $q$ của công việc 1.
- (b) Đối chiếu các số đo với Mệnh đề 02.36, Mệnh đề 02.38 và Mệnh đề 02.41.
- (c) Với $q=32$, kích thước reducer của công việc 1 khi $g=3$, tính cận dưới của $H$ cho mọi thuật toán một công việc theo Nhận xét 02.39 (Bài tập 02.5), và so với $H_1+H_2$ đo được.
:::

::: hint
Với $N=12$, đầu vào có $2N^2=288$ phần tử; $g$ chia hết 12 là điều kiện của cả hai thuật toán theo nhóm.
:::

::: solution
**Câu (a).**

```python
import random
from nhan_ma_tran import (do_mot_cong_viec, do_theo_nhom, do_hai_cong_viec,
                          nhan_truc_tiep)

random.seed(1)
N = 12
A = [[random.randint(0, 9) for _ in range(N)] for _ in range(N)]
B = [[random.randint(0, 9) for _ in range(N)] for _ in range(N)]
dung = nhan_truc_tiep(A, B)
C, bd = do_mot_cong_viec(A, B)
print("một công việc", C == dung, bd.H, bd.q)
for g in (2, 3, 4, 6):
    C, bd = do_theo_nhom(A, B, g)
    C2, bd1, bd2 = do_hai_cong_viec(A, B, g)
    print(g, C == dung, bd.H, bd.q, C2 == dung, bd1.H + bd2.H, bd1.q)
```

Mọi tích bằng `nhan_truc_tiep`. Thuật toán 02.34 cho $H=3\,456$, $q=24$; hai thuật toán theo nhóm cho:

| $g$ | Nhóm hàng–nhóm cột: $H$ | $q$ | Hai công việc: $H_1+H_2$ | $q$ của công việc 1 |
|---:|---:|---:|---:|---:|
| 2 | 576 | 144 | 864 | 72 |
| 3 | 864 | 96 | 1 296 | 32 |
| 4 | 1 152 | 72 | 1 728 | 18 |
| 6 | 1 728 | 48 | 2 592 | 8 |

**Câu (b).**

- Thuật toán 02.34 (Mệnh đề 02.36): $H=2N^3=3\,456$, $q=2N=24$.
- Nhóm hàng–nhóm cột (Mệnh đề 02.38): $H=2gN^2=288g$ và $q=2N^2/g=288/g$; chẳng hạn $g=3$ cho $864$ và $96$.
- Hai công việc (Mệnh đề 02.41): $H_1+H_2=3gN^2=432g$ và $q=2N^2/g^2=288/g^2$; chẳng hạn $g=3$ cho $1\,296$ và $32$.

Ở cùng $g$, hai công việc gửi nhiều hơn, nhưng với $q$ nhỏ hơn $g$ lần. So ở cùng $q=72$: nhóm hàng–nhóm cột với $g=4$ gửi $1\,152$ cặp, hai công việc với $g=2$ gửi $864$, tỷ số $1\,152/864=4/3$.

**Câu (c).** Theo Nhận xét 02.39 và Bài tập 02.5, mọi thuật toán một công việc với $q=32$ có $\rho\ge2N^2/q=288/32=9$, nên $H\ge9\cdot288=2\,592$. Hai công việc với $g=3$ gửi $1\,296$ cặp, bằng một nửa cận dưới đó. Trong các thuật toán một công việc đã chạy, chỉ Thuật toán 02.34 có $q\le32$, và nó gửi $3\,456$ cặp.

**Kiểm tra lại.** Mệnh đề 02.41(c) cho $3\sqrt2\,N^3/\sqrt q=3\sqrt2\cdot1\,728/\sqrt{32}=3\cdot1\,728/4=1\,296$. Với $g=4$ và $g=6$, $q=18$ và $q=8$ nhỏ hơn $2N=24$: không thuật toán một công việc nào làm được với các $q$ đó, vì một reducer phải nhận ít nhất một hàng đủ và một cột đủ.
:::

# Bài tập Bài 08 — Dòng dữ liệu: mô hình, lấy mẫu và lọc

Các bài tập củng cố 08.8–08.18 dưới đây có gợi ý và lời giải. Bài tập 08.8–08.15 lấy từ bài tập của hai giáo trình *Foundations of Data Science* của Blum, Hopcroft và Kannan (viết tắt BHK) và *Mining of Massive Datasets* của Leskovec, Rajaraman và Ullman (viết tắt MMDS). Ba nhiệm vụ 08.16–08.18 ở mục Thực hành chạy gói mã `materials/lec-08/code/` trên dữ kiện của các bài sách đó và của các ví dụ trong ghi chú. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 08.k là của [ghi chú Bài 08](material-viewer.html?doc=materials/lec-08/lecture-note.md&deck=lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html), nơi Bài tập 08.1–08.7 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 08.9 dùng kết quả của Bài tập 08.8; Bài tập 08.11 dùng thuật toán của Bài tập 08.10; Bài tập 08.13 dùng các số của Bài tập 08.12; Bài tập 08.18 kiểm lại bằng máy các số của Bài tập 08.14. Năm bài 08.9, 08.10, 08.12, 08.14 và 08.15 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 08](lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html). Bài tập 08.8–08.15 xếp theo ba mức; 08.16–08.18 ở mục Thực hành.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Đặc tả một thuật toán dòng một lượt bằng trạng thái, phép cập nhật và chi phí theo phần tử (Mục 1) | 08.1 | 08.10, 08.11 |
| 2. Chứng minh lấy mẫu từng bộ làm lệch tỷ lệ lặp, còn mẫu theo khóa giữ trọn mỗi khóa với cùng một xác suất (Mục 2) | 08.2, 08.3 | 08.15 |
| 3. Duy trì mẫu theo khóa dưới một ngân sách cố định bằng ngưỡng giảm dần (Mục 3) | 08.5 | — |
| 4. Chứng minh lấy mẫu hồ chứa giữ mỗi phần tử với cùng một xác suất (Mục 3) | 08.4 | 08.8, 08.9, 08.10, 08.11, 08.16 |
| 5. Xây, kiểm tra bộ lọc Bloom và chứng minh nó không có âm giả (Mục 4) | 08.6 | — |
| 6. Tính xác suất dương giả, chọn số hàm băm và định cỡ mảng bit (Mục 4, 5) | 08.7 | 08.12, 08.13, 08.14, 08.17, 08.18 |

## Mức nhận biết

::: exercise Bài tập 08.8 (Chọn hàng qua một phần tử; BHK, §6.6, bài 6.3, tr. 204)
Mỗi phần tử ở hàng $i$, cột $\ell$ của một ma trận được chọn với xác suất $\pi_{i\ell}\ge0$, với $\sum_{i,\ell}\pi_{i\ell}=1$. Xét cách chọn hàng sau: chọn một phần tử theo xác suất của nó, rồi lấy hàng chứa phần tử đó. Tính xác suất cách này chọn hàng $i$, rồi so với tổng $\sum_\ell\pi_{i\ell}$ của các xác suất trong hàng.
:::

::: hint
Với mỗi cột $\ell$, xét biến cố phần tử được chọn nằm ở hàng $i$, cột $\ell$.
:::

::: solution
Gọi $E_{i\ell}$ là biến cố phần tử được chọn nằm ở hàng $i$, cột $\ell$, và $H_i$ là biến cố hàng $i$ được lấy. Mỗi lần chọn cho đúng một phần tử, nên các biến cố $E_{i\ell}$ với các cột $\ell$ khác nhau rời nhau. $H_i$ xảy ra khi và chỉ khi một trong các $E_{i\ell}$ xảy ra, nên

$$
\Pr[H_i]=\sum_\ell\Pr[E_{i\ell}]=\sum_\ell\pi_{i\ell}.
$$

Cách chọn qua một phần tử cho đúng tổng xác suất của hàng.

**Kiểm tra lại.** Với ma trận $\begin{pmatrix}0{,}1&0{,}2\\0{,}3&0{,}4\end{pmatrix}$, hàng 1 được chọn khi phần tử được chọn không nằm ở hàng 2, nên với xác suất $1-(0{,}3+0{,}4)=0{,}3$, bằng tổng $0{,}1+0{,}2$ của hàng 1.
:::

::: exercise Bài tập 08.9 (Chọn một từ theo số lần xuất hiện; BHK, §6.6, bài 6.2, tr. 204)
Một cuốn sách rất lớn được đọc một lượt, từ đầu đến cuối. Xây dựng cách chọn một từ sao cho xác suất chọn mỗi từ tỷ lệ với số lần từ đó xuất hiện trong sách, và nêu bộ nhớ cần dùng.
:::

::: hint
Coi mỗi lần xuất hiện của một từ là một phần tử của dòng, và mỗi từ là một hàng như ở Bài tập 08.8.
:::

::: solution
*Thuật toán.* Coi sách là dòng $x_1,\ldots,x_r$, mỗi phần tử là một lần xuất hiện của một từ, và chạy HỒ-CHỨA (Thuật toán 08.16) với $s=1$, trường hợp biên của thuật toán đó: phần tử thứ $r$ thay ô duy nhất với xác suất $1/r$.

*Tính đúng.* Theo Định lý 08.17 với $s=1$, sau $r$ phần tử, ô duy nhất của hồ chứa phần tử ở vị trí $i$ với xác suất $1/r$, với mọi $i\le r$. Gọi $f_w$ là số lần từ $w$ xuất hiện. Theo Bài tập 08.8, với các vị trí làm phần tử và các từ làm hàng, $w$ được chọn với xác suất bằng tổng xác suất của $f_w$ vị trí của nó, tức $f_w\cdot\frac1r$, tỷ lệ với $f_w$.

*Bộ nhớ.* Trạng thái gồm từ đang nằm trong hồ và bộ đếm $r$; bộ đếm cần $\lceil\log_2(r+1)\rceil$ bit (Mục 1.3). Mỗi phần tử tốn một phép rút và tối đa một phép ghi.

**Kiểm tra lại.** Trên dòng `a`, `x`, `c`, `y`, `z`, `k`, `c` của Ví dụ 08.9, từ `c` xuất hiện ở vị trí 3 và 7. Tính theo từng bước của HỒ-CHỨA: vị trí 3 được nhận với xác suất $\frac13$ và không bị thay ở $r=4,5,6,7$ với xác suất $\frac34\cdot\frac45\cdot\frac56\cdot\frac67=\frac37$, nên ở lại với xác suất $\frac13\cdot\frac37=\frac17$; vị trí 7 được nhận với xác suất $\frac17$. Vậy `c` được chọn với xác suất $\frac27=f_{\mathrm c}/r$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 08.10 (Chọn một vị trí theo bình phương giá trị; BHK, §6.6, bài 6.1, câu 2, tr. 204)
Cho dòng $x_1,x_2,\ldots$, mỗi phần tử là một số nguyên trong $\{1,\ldots,d\}$, với độ dài chưa biết trước. Xây dựng thuật toán một lượt sao cho sau $r$ phần tử, vị trí $i\le r$ được chọn với xác suất tỷ lệ với $x_i^2$. Chứng minh tính đúng và nêu bộ nhớ.
:::

::: hint
Viết xác suất vị trí $i$ được giữ sau $r$ phần tử thành xác suất nhận nó ở bước $i$ nhân các xác suất không bị thay ở các bước sau, rồi chọn xác suất nhận ở mỗi bước để tích rút gọn còn $x_i^2$ chia cho một đại lượng chung của mọi $i$.
:::

::: solution
*Thuật toán.* Thủ tục HỒ-CHỨA-TRỌNG-SỐ giữ bộ đếm $r$, tổng $V_r=\sum_{i\le r}x_i^2$, với $V_0=0$, và một vị trí $I$ cùng giá trị $x_I$. Khi $x_r$ đến, đặt $V_r\leftarrow V_{r-1}+x_r^2$, lấy số rút $J\leftarrow$ RÚT-VỊ-TRÍ($V_r$), tức một số nguyên đều trên $\{1,\ldots,V_r\}$, và khi $J\le x_r^2$ thì đặt $I\leftarrow r$, $x_I\leftarrow x_r$. Như vậy $x_r$ được nhận với xác suất $x_r^2/V_r$; ở $r=1$, xác suất này bằng 1.

*Tính đúng.* Vị trí $i$ là $I$ sau bước $r\ge i$ khi nó được nhận ở bước $i$ và không bị thay ở các bước $\ell=i+1,\ldots,r$. Ở bước $\ell$, xác suất không thay là $1-x_\ell^2/V_\ell=V_{\ell-1}/V_\ell$. Các lần rút độc lập, nên tích các xác suất rút gọn từng cặp:

$$
\begin{aligned}
\Pr[I=i]&=\frac{x_i^2}{V_i}\prod_{\ell=i+1}^{r}\frac{V_{\ell-1}}{V_\ell}\\
&=\frac{x_i^2}{V_i}\cdot\frac{V_i}{V_r}=\frac{x_i^2}{V_r}.
\end{aligned}
$$

Khi mọi $x_i^2$ bằng nhau, xác suất nhận ở bước $r$ là $1/r$, và thuật toán trùng HỒ-CHỨA với $s=1$.

*Bộ nhớ.* $V_r\le rd^2$, nên trạng thái gồm $V_r$, bộ đếm $r$, $I\le r$ và $x_I\le d$, tức $O(\log r+\log d)$ bit, hay bốn từ máy theo Định nghĩa 08.3. Mỗi phần tử tốn một phép nhân, một phép cộng, một phép rút và tối đa một phép ghi.

**Kiểm tra lại.** Với ba số đầu $1,5,2$ của dòng Ví dụ 08.1: $V_1,V_2,V_3=1,26,30$. Tính theo từng bước: vị trí 1 được nhận rồi không bị thay ở bước 2 và bước 3 với xác suất $1\cdot\frac1{26}\cdot\frac{26}{30}=\frac1{30}$; vị trí 2: $\frac{25}{26}\cdot\frac{26}{30}=\frac{25}{30}$; vị trí 3: $\frac4{30}$. Ba xác suất bằng $x_i^2/30$ và có tổng 1.
:::

::: exercise Bài tập 08.11 (Nhiều mẫu độc lập theo trọng số; BHK, §6.6, bài 6.4, tr. 204)
Cho dòng $x_1,x_2,\ldots$ các số nguyên dương, với độ dài chưa biết trước. Xây dựng thuật toán một lượt sao cho sau $r$ phần tử, thuật toán rút $t$ chỉ số độc lập $I_1,\ldots,I_t$, mỗi chỉ số bằng $i\le r$ với xác suất tỷ lệ với $x_i$; một chỉ số có thể được rút nhiều lần. Nêu bộ nhớ của thuật toán.
:::

::: hint
Một chỉ số theo trọng số $x_i$ là bài toán của Bài tập 08.10 với trọng số khác; với $t$ chỉ số độc lập, xét phần nào của trạng thái dùng chung được.
:::

::: solution
*Thuật toán.* Giữ bộ đếm $r$, tổng $T_r=\sum_{i\le r}x_i$ như trạng thái tổng của Ví dụ 08.2, dùng chung cho mọi bản sao, và $t$ chỉ số $I_1,\ldots,I_t$. Khi $x_r$ đến, đặt $T_r\leftarrow T_{r-1}+x_r$; với mỗi bản sao $u=1,\ldots,t$, lấy một số mới RÚT-VỊ-TRÍ($T_r$), độc lập với mọi lần rút khác, và đặt $I_u\leftarrow r$ khi số rút không vượt $x_r$.

*Tính đúng.* Mỗi bản sao là thuật toán của Bài tập 08.10 với trọng số $x_i$ thay cho $x_i^2$, nên cùng tích rút gọn cho $\Pr[I_u=i]=x_i/T_r$ với mọi $u$. Các bản sao dùng những số rút độc lập, nên $I_1,\ldots,I_t$ độc lập. Hai bản sao có thể giữ cùng một chỉ số: đây là rút có hoàn lại, khác hồ chứa cỡ $s$, nơi hồ luôn là một tập $s$ vị trí khác nhau (Mệnh đề 08.18).

*Bộ nhớ.* $t$ chỉ số, mỗi chỉ số $\lceil\log_2(r+1)\rceil$ bit, cộng bộ đếm $r$ và tổng $T_r$, $\lceil\log_2(T_r+1)\rceil$ bit: $t+2$ từ máy. Mỗi phần tử tốn $t$ phép rút, nên chi phí cập nhật tăng theo $t$ nhưng không tăng theo $r$.

**Kiểm tra lại.** Với hai số đầu $1,5$ của dòng Ví dụ 08.1 và $t=2$: $T_2=6$. Mỗi bản sao giữ vị trí 1 với xác suất $1\cdot\bigl(1-\frac56\bigr)=\frac16$ và vị trí 2 với xác suất $\frac56$. Hai bản sao trùng chỉ số với xác suất $\bigl(\frac16\bigr)^2+\bigl(\frac56\bigr)^2=\frac{26}{36}=\frac{13}{18}$, còn hồ chứa $s=2$ trên cùng dòng luôn giữ cả hai vị trí.
:::

::: exercise Bài tập 08.12 (Ba và bốn hàm băm trên ví dụ lọc thư; MMDS, §4.3.4, bài 4.3.1)
Với ví dụ lọc thư, $n=8\cdot10^9$ bit và tập $S$ gồm $m=10^9$ địa chỉ, tính xác suất dương giả:

- (a) khi dùng ba hàm băm;
- (b) khi dùng bốn hàm băm.
:::

::: hint
Tính xấp xỉ chuẩn $p(k)=(1-e^{-km/n})^k$ với $km/n=k/8$, rồi kẹp $p_{FP}$ giữa hai cận của Mệnh đề 08.27(b) và (c).
:::

::: solution
Trên mảng $8\cdot10^9$ bit, ta không tính $p_{FP}=\mathbb E[(X/n)^k]$ của Mệnh đề 08.27(a) trực tiếp; ta tính xấp xỉ chuẩn $p(k)$, một cận dưới của $p_{FP}$ theo phần (b), và cận trên của phần (c).

**Câu (a).** $1-e^{-3/8}\approx0{,}312711$, nên $p(3)=(1-e^{-3/8})^3\approx0{,}030579$. Phần (c) cho $p_{FP}\le(1-e^{-3m/(n-1)})^3+3/(2\sqrt n)$. Số hạng đầu lớn hơn $p(3)$ không quá $10^{-10}$, vì $3m/(n-1)$ chỉ khác $3/8$ ở chữ số thứ mười một; số hạng sau là $3/(2\sqrt{8\cdot10^9})\approx1{,}68\cdot10^{-5}$. Do đó cận trên xấp xỉ $0{,}0305794+0{,}0000168=0{,}0305962$, và

$$
0{,}03057\le p_{FP}\le0{,}03060 .
$$

**Câu (b).** $1-e^{-1/2}\approx0{,}393469$, nên $p(4)=(1-e^{-1/2})^4\approx0{,}023969$. Số hạng $4/(2\sqrt{8\cdot10^9})\approx2{,}24\cdot10^{-5}$ cho cận trên xấp xỉ $0{,}0239687+0{,}0000224=0{,}0239911$, nên

$$
0{,}02396\le p_{FP}\le0{,}02400 .
$$

Cận trên $0{,}02400$ của bốn hàm băm nhỏ hơn cận dưới $0{,}03057$ của ba hàm băm, nên $p_{FP}$ với bốn hàm băm nhỏ hơn $p_{FP}$ với ba hàm băm. Điều này khớp Định lý 08.28: $4<k^*=8\ln2\approx5{,}545$, và $p$ giảm trên $(0,k^*]$.

**Kiểm tra lại.** Bảy số hạng đầu của chuỗi Taylor cho $e^{-3/8}\approx1-0{,}375+0{,}0703125-0{,}0087891+0{,}0008240-0{,}0000618+0{,}0000039=0{,}6872895$, nên $1-e^{-3/8}\approx0{,}312711$, khớp câu (a); số hạng bỏ đi nhỏ hơn $3\cdot10^{-7}$. Cả $p(3)$ và $p(4)$ lớn hơn giá trị nhỏ nhất $2^{-k^*}=2^{-5{,}545}\approx0{,}02142$ của Định lý 08.28.
:::

::: exercise Bài tập 08.13 (Số hàm băm tối ưu; MMDS, §4.3.4, bài 4.3.3)
Cho $n$ là số bit và $m$ là số khóa của $S$; dùng xấp xỉ chuẩn $p(k)=(1-e^{-km/n})^k$ của xác suất dương giả.

- (a) Với $k$ thực dương, xác định số hàm băm làm $p$ nhỏ nhất, theo $n$ và $m$.
- (b) Xác định số hàm băm nguyên tốt nhất.
:::

::: hint
Lấy đạo hàm của $\ln p(k)$ theo $k$, rồi viết kết quả theo $\theta=e^{-km/n}$.
:::

::: solution
**Câu (a).** Đặt $\beta=n/m$ và $\theta=e^{-k/\beta}\in(0,1)$; khi đó $k/\beta=-\ln\theta$ và $d\theta/dk=-\theta/\beta$. Đặt $L(k)=\ln p(k)=k\ln(1-\theta)$. Đạo hàm của $L$ là

$$
\begin{aligned}
L'(k)&=\ln(1-\theta)+\frac{k\theta}{\beta(1-\theta)}\\
&=\ln(1-\theta)-\frac{\theta\ln\theta}{1-\theta}\\
&=\frac{\varphi(\theta)}{1-\theta},
\end{aligned}
$$

với $\varphi(\theta)=(1-\theta)\ln(1-\theta)-\theta\ln\theta$. Hàm $\varphi$ dương trên $(0,1/2)$ (chứng minh Định lý 08.28), và $\varphi(1-\theta)=-\varphi(\theta)$, nên $\varphi$ âm trên $(1/2,1)$. Mặt khác $\theta<1/2$ khi và chỉ khi $k>\beta\ln2$. Do đó $p$ giảm chặt khi $k<\beta\ln2$, tăng chặt khi $k>\beta\ln2$, và nhỏ nhất tại

$$
\begin{aligned}
k^*&=\frac nm\ln2,\\
p(k^*)&=2^{-k^*}\approx0{,}6185^{\,n/m},
\end{aligned}
$$

trùng Định lý 08.28.

**Câu (b).** Theo câu (a) và Hệ quả 08.29, số nguyên tốt nhất là CHỌN-K($n/m$): số cho $p$ nhỏ hơn trong $\lfloor k^*\rfloor$ và $\lceil k^*\rceil$ khi $k^*\ge1$, và $1$ khi $k^*<1$.

**Kiểm tra lại.** Với $n/m=8$ và $k=4$: $\theta=e^{-1/2}\approx0{,}6065>1/2$ và $\varphi(\theta)\approx0{,}3935\ln0{,}3935-0{,}6065\ln0{,}6065\approx-0{,}0637<0$, nên $p$ giảm tại $k=4$, khớp $p(3)\approx0{,}0306>p(4)\approx0{,}0240$ ở Bài tập 08.12. Với $k=6$: $\theta=e^{-3/4}\approx0{,}4724<1/2$ và $\varphi(\theta)\approx0{,}5276\ln0{,}5276-0{,}4724\ln0{,}4724\approx0{,}0169>0$, nên $p$ tăng tại $k=6$. Vậy $k^*$ nằm giữa 4 và 6, khớp $k^*=8\ln2\approx5{,}545$.
:::

## Mức vận dụng

::: exercise Bài tập 08.14 (Chia mảng bit; MMDS, §4.3.4, bài 4.3.2)
Có $n$ bit bộ nhớ và tập $S$ gồm $m$ khóa. Thay cho $k$ hàm băm vào một mảng, chia $n$ bit thành $k$ mảng con và băm mỗi khóa một lần vào mỗi mảng con. Giả sử $k$ chia hết $n$, và các hàm băm theo mô hình phi tiêu: mỗi giá trị băm rơi đều trên mảng con của nó, độc lập với mọi giá trị băm khác.

- (a) Tính xác suất dương giả theo $n$, $m$, $k$.
- (b) So sánh với $k$ hàm băm vào một mảng chung.

![Trái: một mảng 64 bit, chỉ số 0 đến 63, khóa v được băm bằng bốn hàm h1 đến h4 vào bất kỳ vị trí nào của cả mảng, ở đây h2 và h3 rơi vào cùng một bit. Phải: 64 bit chia thành bốn mảng, mỗi mảng 16 bit; h1 chỉ băm vào mảng 1, h2 vào mảng 2, h3 vào mảng 3, h4 vào mảng 4; bit bị trúng có nền đậm.](img/lec-08/chia-mang-bit.svg)

Hình dựng bài toán với $n=64$, $k=4$: bên trái, bốn hàm băm của mảng chung có thể trúng cùng một bit; bên phải, mỗi hàm chỉ băm vào mảng con của nó, nên bốn vị trí luôn khác nhau.
:::

::: hint
Câu (a): một mảng con có $n/k$ bit và nhận $m$ phi tiêu, mỗi khóa của $S$ một phi tiêu.
:::

::: solution
**Câu (a).** Gọi $k$ mảng con là $B_1,\ldots,B_k$. Thủ tục XÂY-CHIA($S$) đặt mọi bit của $B_1,\ldots,B_k$ bằng 0, rồi với mỗi $v\in S$ và mỗi $i$ đặt bit $h_i(v)$ của $B_i$ bằng 1. Thủ tục KIỂM-TRA-CHIA($y$) trả "loại" khi có $i$ để bit $h_i(y)$ của $B_i$ bằng 0, và trả "cho qua" khi cả $k$ bit đều bằng 1. Xét mảng con thứ $i$, gồm $n/k$ bit. Một bit cố định của nó bằng 0 khi không khóa nào của $S$ băm vào bit đó; mỗi khóa trượt bit đó với xác suất $1-k/n$, nên xác suất là $(1-k/n)^m$. Với khóa $y\notin S$, $h_i(y)$ rơi đều trong mảng con thứ $i$, độc lập với các phi tiêu của $S$, nên bit nó đọc bằng 1 với xác suất $1-(1-k/n)^m$. Trạng thái của mảng con thứ $i$ chỉ phụ thuộc các giá trị của $h_i$, và các hàm băm độc lập, nên $k$ phép đọc độc lập, và xác suất dương giả của mảng chia phần

$$
p_{\parallel}=\bigl[1-(1-k/n)^m\bigr]^k
$$

là giá trị chính xác dưới mô hình này.

**Câu (b).** Ở mảng chung, $k$ phép đọc cùng đọc một mảng có số bit 1 ngẫu nhiên $X$, nên theo Mệnh đề 08.27, $p_{FP}=\mathbb E[(X/n)^k]$ và $q^k=[1-(1-1/n)^{km}]^k$ là một cận dưới. Theo bất đẳng thức Bernoulli, $(1-x)^k\ge1-kx$ với $0\le x\le1$ và $k$ nguyên dương; với $x=1/n$, $(1-1/n)^k\ge1-k/n$, nên $(1-1/n)^{km}\ge(1-k/n)^m$: một bit cố định của mảng chia bằng 0 với xác suất không lớn hơn một bit cố định của mảng chung, và $p_{\parallel}\ge q^k$.

Để so $p_{FP}$ với $p_{\parallel}$, ta tính cả hai trên hai cỡ mảng.

- *Mảng nhỏ.* Với $n=8$, $m=2$, $k=2$, tức tám bit và bốn phi tiêu như Ví dụ 08.14. Bốn phi tiêu trúng đúng $x$ bit trong $\binom8x$ cách chọn bit nhân số cách phủ $x$ bit đã chọn: $1$, $14$, $36$, $24$ với $x=1,2,3,4$. Trên $8^4=4096$ kết cục, $\Pr[X=1,2,3,4]$ lần lượt là $8$, $28\cdot14=392$, $56\cdot36=2016$, $70\cdot24=1680$ phần $4096$, tổng $4096$. Do đó $\mathbb E[X^2]=(8\cdot1+392\cdot4+2016\cdot9+1680\cdot16)/4096=46\,600/4096$, và theo Mệnh đề 08.27(a),
  $$
  \begin{aligned}
p_{FP}&=\mathbb E\Bigl[\Bigl(\frac X8\Bigr)^2\Bigr]=\frac{\mathbb E[X^2]}{64}\\
&=\frac{46\,600}{262\,144}=\frac{5825}{32\,768}\\
&\approx0{,}177765 .
\end{aligned}
  $$
  Với $q^2=\bigl(1-(7/8)^4\bigr)^2\approx0{,}171246$ và $p_{\parallel}=\bigl(1-(3/4)^2\bigr)^2=49/256\approx0{,}191406$, ta có $q^2<p_{FP}<p_{\parallel}$: mảng chung có $p_{FP}$ nhỏ hơn mảng chia.
- *Ví dụ lọc thư.* Với $n=8\cdot10^9$, $m=10^9$, $k=4$, $p_{\parallel}$ và $q^4$ trùng tới chín chữ số có nghĩa, $0{,}0239686508\ldots$, với $q^4\le p_{\parallel}<q^4+10^{-10}$. Theo bước "Độ lệch khỏi $q^k$" của chứng minh Mệnh đề 08.27, $q^4\le p_{FP}\le q^4+4/(2\sqrt n)$. Hai số cùng nằm trong khoảng $[q^4,\,q^4+4/(2\sqrt n)]$, dài $4/(2\sqrt{8\cdot10^9})\approx2{,}24\cdot10^{-5}$, nên cách nhau không quá $2{,}24\cdot10^{-5}$.

Trên ví dụ lọc thư, hai cách cho xác suất dương giả gần như bằng nhau; trên mảng tám bit, mảng chung tốt hơn.

**Kiểm tra lại.** Với $n=8$, $k=2$, mỗi mảng con có 4 bit và nhận 2 phi tiêu: hai phi tiêu trùng bit với xác suất $\frac14$, nên số bit 1 kỳ vọng là $\frac14\cdot1+\frac34\cdot2=\frac74$, và một vị trí đều trúng bit 1 với xác suất $\frac74/4=\frac7{16}$. Hai mảng con độc lập cho $\bigl(\frac7{16}\bigr)^2=\frac{49}{256}$, khớp câu (a). Bất đẳng thức Bernoulli ở đây là $(7/8)^2=\frac{49}{64}\ge1-\frac28=\frac{48}{64}$.
:::

::: exercise Bài tập 08.15 (Chọn khóa lấy mẫu; MMDS, §4.2.5, bài 4.2.1)
Dòng có lược đồ `Grades(university, courseID, studentID, grade)`, gồm trường, mã học phần, mã sinh viên và điểm. Mã trường là duy nhất; mã học phần và mã sinh viên chỉ duy nhất trong một trường.

![Hai khối trường U1 và trường U2; mỗi khối có hộp học phần CS101 và hộp sinh viên 123; đường nối hai hộp CS101 ghi cùng mã CS101, hai học phần khác nhau; đường nối hai hộp 123 ghi cùng mã 123, hai sinh viên khác nhau.](img/lec-08/grades-hai-truong.svg)

Hình minh họa giả thiết của đề: ở hai trường U1 và U2, cùng mã học phần CS101 là hai học phần khác nhau, và cùng mã sinh viên 123 là hai sinh viên khác nhau.

Với một mẫu $1/20$ của dữ liệu, chọn các thuộc tính khóa để ước lượng:

- (a) với mỗi trường, số sinh viên trung bình của một học phần;
- (b) tỷ lệ sinh viên có điểm trung bình từ 3,5 trở lên;
- (c) tỷ lệ học phần có ít nhất một nửa số sinh viên đạt điểm "A".
:::

::: hint
Với mỗi câu, xác định thống kê gộp các bộ theo đơn vị nào, như bảng khóa ở cuối Mục 2.1, rồi chọn các thuộc tính nhận diện duy nhất đơn vị đó.
:::

::: solution
**Câu (a).** Đơn vị là học phần, khóa `(university, courseID)`. Theo Mệnh đề 08.10(a), mọi bộ của một học phần cùng có mặt hoặc cùng vắng mặt trong mẫu, nên số sinh viên của mỗi học phần có mặt được đếm đúng (Nhận xét 08.7), và trung bình trên các học phần có mặt của một trường ước lượng trung bình của trường đó. Khóa `university` cũng cho mẫu trọn khóa, nhưng chỉ khoảng $1/20$ số trường có mặt, và các trường còn lại không có ước lượng. Lấy mẫu từng bộ giữ khoảng $1/20$ số sinh viên của mỗi học phần, nên số đếm nhỏ đi khoảng 20 lần.

**Câu (b).** Đơn vị là sinh viên, khóa `(university, studentID)`: điểm trung bình của một sinh viên cần mọi bộ của sinh viên đó.

**Câu (c).** Đơn vị là học phần, khóa `(university, courseID)`: tỷ lệ đạt "A" của một học phần cần mọi bộ của học phần đó.

Cả ba khóa chứa `university`, vì mã học phần và mã sinh viên chỉ duy nhất trong một trường; khóa nhiều thành phần được băm trên cả bộ giá trị (Thuật toán 08.9, trường hợp biên). Thiếu `university`, hai học phần cùng mã ở hai trường thành một khóa: chúng cùng có mặt hoặc cùng vắng mặt, và câu (c) tính tỷ lệ đạt "A" trên hợp sinh viên của cả hai học phần.

**Kiểm tra lại.** Trên hình, khóa `(university, studentID)` cho hai sinh viên mã 123 hai khóa khác nhau (U1, 123) và (U2, 123). Khóa `studentID` gộp họ thành một khóa 123, và điểm trung bình tính trên mẫu khi đó là điểm trung bình chung của hai người.
:::

## Thực hành

Ba nhiệm vụ dưới đây chạy gói mã `materials/lec-08/code/` ([tải `code.zip`](materials/lec-08/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp [`practice-README.md`](materials/lec-08/code/practice-README.md) liệt kê các tệp và các hàm của ghi chú, và `python3 check_practice.py` kiểm mọi con số của ghi chú. Tệp `ho_chua.py` chứa HỒ-CHỨA cùng hàm `liet_ke_ho_chua(s, r)` liệt kê mọi dãy số rút; tệp `chon_k.py` chứa $p(k)$, CHỌN-K, mật độ $q$, cận trên của Mệnh đề 08.27(c) và $p_{FP}$ đúng trên mảng nhỏ; tệp `du_lieu.py` trả dữ liệu các ví dụ của ghi chú.

::: exercise Bài tập 08.16 (Chọn từ trên dòng bảy phần tử; BHK, §6.6, bài 6.2, tr. 204)
Dòng `a`, `x`, `c`, `y`, `z`, `k`, `c` của Ví dụ 08.9 do `du_lieu.dong_bay_phan_tu()` trả; coi mỗi chữ là một từ, nên từ `c` xuất hiện hai lần.

- (a) Dùng `ho_chua.liet_ke_ho_chua(1, 7)` liệt kê mọi dãy số rút của HỒ-CHỨA với $s=1$ trên các vị trí 1 đến 7. Tính xác suất chọn mỗi từ và đối chiếu với lời giải Bài tập 08.9.
- (b) Chạy `ho_chua.ho_chua(dong, 1, rng)` $70\,000$ lần với `rng = random.Random(8)`, rồi so tần suất chọn mỗi từ với câu (a).
:::

::: hint
`liet_ke_ho_chua` trả số kết cục, phân phối của tập vị trí trong hồ và số lần ghi kỳ vọng; với $s=1$, mỗi tập có đúng một vị trí $i$, ứng với từ `dong[i - 1]`.
:::

::: solution
**Câu (a).**

```python
import random
import ho_chua as hc
from du_lieu import dong_bay_phan_tu

dong = dong_bay_phan_tu()                     # a x c y z k c
so, pp, _ = hc.liet_ke_ho_chua(1, 7)          # mọi dãy số rút, s = 1, vị trí 1..7
xac_suat = {}
for A, p in pp.items():
    tu = dong[min(A) - 1]                     # A có đúng một vị trí
    xac_suat[tu] = xac_suat.get(tu, 0) + p
print(so, dict(sorted(xac_suat.items())))
```

Chương trình in `5040` cùng các xác suất $1/7$ cho `a`, `k`, `x`, `y`, `z` và $2/7$ cho `c`. Mỗi vị trí có xác suất $1/7$, như Định lý 08.17 với $s=1$, $r=7$, và từ `c` gộp hai vị trí, như Bài tập 08.8, nên `c` được chọn với xác suất $f_{\mathrm c}/r=2/7$, khớp Bài tập 08.9.

**Câu (b).**

```python
rng = random.Random(8)
lan = 70_000
dem = {}
for _ in range(lan):
    tu = hc.ho_chua(dong, 1, rng)[0]
    dem[tu] = dem.get(tu, 0) + 1
print({tu: round(c / lan, 4) for tu, c in sorted(dem.items())})
```

Chương trình in `{'a': 0.1405, 'c': 0.2868, 'k': 0.1419, 'x': 0.1444, 'y': 0.1431, 'z': 0.1433}`. Độ lệch chuẩn của tần suất một từ có xác suất $\pi$ là $\sqrt{\pi(1-\pi)/70\,000}$: khoảng $0{,}0013$ với $\pi=1/7\approx0{,}1429$ và $0{,}0017$ với $\pi=2/7\approx0{,}2857$. Mọi tần suất lệch khỏi xác suất của câu (a) ít hơn hai độ lệch chuẩn; lệch lớn nhất là của `a`, $0{,}1429-0{,}1405=0{,}0024$, dưới $2\cdot0{,}0013=0{,}0026$.

**Kiểm tra lại.** Số kết cục là $2\cdot3\cdot4\cdot5\cdot6\cdot7=5\,040$, vì ở mỗi $r=2,\ldots,7$, RÚT-VỊ-TRÍ($r$) có $r$ giá trị đồng khả năng. Sáu xác suất có tổng $5\cdot\frac17+\frac27=1$.
:::

::: exercise Bài tập 08.17 (Bảng xác suất dương giả của ví dụ lọc thư; MMDS, §4.3.4, bài 4.3.1 và 4.3.3)
Với $n=8\cdot10^9$ bit và $m=10^9$ địa chỉ:

- (a) Dùng `chon_k.p_mu(k, n, m)`, `chon_k.mat_do_q(n, m, k)` và `chon_k.can_tren(n, m, k)` in $p(k)$, $q^k$ và cận trên của Mệnh đề 08.27(c) với $k=1,\ldots,10$. Đối chiếu hai hàng $k=3$, $k=4$ với Bài tập 08.12.
- (b) Xác định số nguyên $k\in\{1,\ldots,10\}$ cho $p(k)$ nhỏ nhất, rồi so với `chon_k.chon_k(n / m)` và Bài tập 08.13(b).
:::

::: hint
`mat_do_q` trả $q=1-(1-1/n)^{km}$; lũy thừa bậc $k$ của nó là cận dưới $q^k$ của Mệnh đề 08.27(b).
:::

::: solution
**Câu (a).**

```python
import chon_k as ck

n, m = 8 * 10**9, 10**9
for k in range(1, 11):
    print(k, f"{ck.p_mu(k, n, m):.6f}", f"{ck.mat_do_q(n, m, k) ** k:.6f}",
          f"{ck.can_tren(n, m, k):.6f}")
```

Năm trong mười dòng in ra:

| $k$ | $p(k)$ | $q^k$ | cận trên |
|---:|---:|---:|---:|
| 3 | 0,030579 | 0,030579 | 0,030596 |
| 4 | 0,023969 | 0,023969 | 0,023991 |
| 5 | 0,021679 | 0,021679 | 0,021707 |
| 6 | 0,021577 | 0,021577 | 0,021611 |
| 7 | 0,022930 | 0,022930 | 0,022969 |

Hai hàng $k=3$, $k=4$ khớp $p(3)\approx0{,}030579$, $p(4)\approx0{,}023969$ và hai khoảng của Bài tập 08.12. Ở mọi hàng, $p(k)$ và $q^k$ trùng tới sáu chữ số thập phân, và $p_{FP}$ nằm giữa cột $q^k$ và cột cận trên.

**Câu (b).**

```python
print(min(range(1, 11), key=lambda k: ck.p_mu(k, n, m)), ck.chon_k(n / m))
```

Chương trình in `6 6`. Dãy $p(k)$ giảm tới $k=6$ rồi tăng từ $k=7$, đúng Bài tập 08.13(a) với $k^*=8\ln2\approx5{,}545$; CHỌN-K so $p(5)$ với $p(6)$ và trả $6$, như Bài tập 08.13(b).

**Kiểm tra lại.** Ở hàng $k=6$, cận trên trừ $p(6)$ được $0{,}021611-0{,}021577=0{,}000034$, bằng số hạng $k/(2\sqrt n)=6/(2\sqrt{8\cdot10^9})\approx3{,}4\cdot10^{-5}$ của cận trên; phần do thay $n$ bằng $n-1$ nhỏ hơn $10^{-6}$.
:::

::: exercise Bài tập 08.18 (Mảng chia trên tám bit; MMDS, §4.3.4, bài 4.3.2)
Xét hai bộ tham số: $n=8$, $m=2$, $k=2$, tức tám bit và bốn phi tiêu như Ví dụ 08.14; và $n=16$, $m=2$, $k=2$ như câu hỏi tự kiểm tra 2 của Mục 4.

- (a) Viết hàm `p_chia(n, m, k)` trả $\bigl[1-(1-k/n)^m\bigr]^k$ của Bài tập 08.14(a) dạng `Fraction`, và hàm `p_chia_liet_ke(n, m, k)` liệt kê mọi kết cục: $m$ phi tiêu cho mỗi mảng con $n/k$ bit, rồi một vị trí truy vấn trong mỗi mảng con. Kiểm hai hàm cho cùng kết quả với hai bộ tham số.
- (b) Với hai bộ tham số, in $q^k$, $p_{FP}$ đúng của mảng chung (`chon_k.p_fp_chinh_xac`) và $p_{\parallel}$; xếp ba số theo thứ tự.
:::

::: hint
Phi tiêu của mảng con thứ $i$ là đoạn `phi_tieu[i*m:(i+1)*m]` của một bộ $km$ số; khóa truy vấn lọt qua khi, với mọi $i$, vị trí thứ $i$ của nó trùng một phi tiêu của mảng con $i$.
:::

::: solution
**Câu (a).**

```python
import itertools
from fractions import Fraction
import chon_k as ck


def p_chia(n, m, k):
    """Xác suất dương giả khi chia n bit thành k mảng con, mỗi khóa băm một lần vào mỗi mảng."""
    return (1 - (1 - Fraction(k, n)) ** m) ** k


def p_chia_liet_ke(n, m, k):
    """Liệt kê mọi kết cục: m phi tiêu cho mỗi mảng con n/k bit, rồi k vị trí truy vấn."""
    L = n // k
    lot = tong = 0
    for phi_tieu in itertools.product(range(L), repeat=k * m):
        mang = [set(phi_tieu[i * m:(i + 1) * m]) for i in range(k)]
        for y in itertools.product(range(L), repeat=k):
            lot += all(y[i] in mang[i] for i in range(k))
            tong += 1
    return Fraction(lot, tong)
```

Với $n=8$, phép liệt kê duyệt $4^4=256$ kết cục phi tiêu và $4^2=16$ vị trí truy vấn; với $n=16$, $8^4\cdot8^2$ trường hợp. Cả hai lần, `p_chia_liet_ke(n, m, k) == p_chia(n, m, k)` cho `True`: $49/256$ và $225/4096$.

**Câu (b).**

```python
for n, m, k in ((8, 2, 2), (16, 2, 2)):
    print(n, round(ck.mat_do_q(n, m, k) ** k, 6),
          round(float(ck.p_fp_chinh_xac(n, m, k)), 6), round(float(p_chia(n, m, k)), 6))
```

Chương trình in `8 0.171246 0.177765 0.191406` và `16 0.051767 0.052873 0.054932`. Với cả hai bộ tham số, $q^k<p_{FP}<p_{\parallel}$: hai bất đẳng thức $q^k\le p_{FP}$ (Mệnh đề 08.27(b)) và $q^k\le p_{\parallel}$ (Bài tập 08.14(b)) đúng, và trên hai mảng nhỏ này còn có $p_{FP}<p_{\parallel}$. Giá trị $5825/32768$ ở $n=8$ trùng phép đếm tay trong lời giải Bài tập 08.14.

**Kiểm tra lại.** Với $n=16$: $q=1-(15/16)^4\approx0{,}2275$ và $q^2\approx0{,}0518$, khớp lời giải câu hỏi tự kiểm tra 2 của Mục 4; $p_{\parallel}=\bigl(1-(7/8)^2\bigr)^2=\bigl(\frac{15}{64}\bigr)^2=\frac{225}{4096}$.
:::

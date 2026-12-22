# Bài tập Bài 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ

Các bài tập củng cố 06.11–06.31 dưới đây lấy từ bài tập cuối các mục 3.4–3.8 của Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020; viết tắt MMDS), Chương 3, kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 06.k là của [ghi chú Bài 06](material-viewer.html?doc=materials/lec-06/lecture-note.md&deck=lecture-06-tim-cap-tuong-dong-bang-lsh.html), nơi Bài tập 06.1–06.10 đứng ngay sau các mục; số hiệu 02.k là của [ghi chú Bài 02](material-viewer.html?doc=materials/lec-02/lecture-note.md&deck=lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html); ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập xếp theo ba mức, rồi đến hai nhiệm vụ thực hành chạy gói mã `materials/lec-06/code/`.

- Bài trên lớp (recitation) của [bộ trang chiếu Bài 06](lecture-06-tim-cap-tuong-dong-bang-lsh.html): 06.15, 06.16, 06.17, 06.19, 06.20 và 06.28, tức MMDS Bài 3.4.1, 3.4.2, 3.6.1, 3.7.2, 3.7.5(a–c) và 3.8.2.
- Bài dùng phần đọc thêm của ghi chú: 06.23.
- Bài dùng kết quả bài khác: 06.16 dùng ba cấu hình của Bài tập 06.15; 06.18 dùng khoảng cách Hamming của Bài tập 06.14; 06.24 dùng mô hình MapReduce của Bài 02; 06.25 dùng góc thật của Bài tập 06.19; 06.26 dùng ba điểm của Bài tập 06.20; 06.29 dùng hai xác suất của Bài tập 06.28; 06.30 và 06.31 chạy lại Bài tập 06.15, 06.16 và 06.25 bằng mã.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Lập vết phân dải chữ ký và xác minh ứng viên (Mục 2) | 06.1 | 06.24 |
| 2. Tính xác suất, số ứng viên và chi phí (Mục 2, 3) | 06.1, 06.2, 06.4, 06.10 | 06.15, 06.30 |
| 3. Chọn số dải và số hàng theo ngưỡng (Mục 3) | 06.3 | 06.16, 06.30 |
| 4. Tính bộ tham số của họ sau phép ghép (Mục 4) | 06.6, 06.7 | 06.12, 06.17, 06.28, 06.29 |
| 5. Chứng minh xác suất cùng dấu theo góc giữa hai véc-tơ (Mục 5) | 06.8 | 06.13, 06.19, 06.22, 06.25, 06.31 (tính theo Định lý 06.30; MMDS không có bài chứng minh định lý, nên phần chứng minh dựa vào chứng minh trong ghi chú và câu hỏi tự kiểm tra Mục 5) |
| 6. Chọn họ băm theo độ đo của dữ liệu (Mục 5) | 06.5, 06.7, 06.9, 06.10 | 06.11, 06.14, 06.18, 06.20, 06.21, 06.26 |
| Tình huống áp dụng: đối sánh hồ sơ (Tình huống 06.1) | — | 06.27 |
| Đọc thêm: khoảng cách chỉnh sửa | — | 06.23 |

## Mức nhận biết

::: exercise Bài tập 06.11 (Khoảng cách $L_1$ và $L_2$; MMDS Bài 3.5.2, §3.5.7, tr.102)
Cho hai điểm $x=(5,6,7)$ và $y=(8,2,4)$ trong $\mathbb R^3$. Tính khoảng cách $L_1$ và khoảng cách Euclid $\lVert x-y\rVert_2$ giữa $x$ và $y$.
:::

::: hint
Tính trị tuyệt đối của hiệu từng tọa độ trước, rồi thế vào Định nghĩa 06.16 với $q=1$ và $q=2$.
:::

::: solution
Hiệu theo ba tọa độ có trị tuyệt đối $\lvert5-8\rvert=3$, $\lvert6-2\rvert=4$, $\lvert7-4\rvert=3$. Do đó
$$
\begin{aligned}
\lVert x-y\rVert_1&=3+4+3=10,\\
\lVert x-y\rVert_2&=\sqrt{9+16+9}\\
&=\sqrt{34}\approx5{,}831.
\end{aligned}
$$

**Kiểm tra lại.** Với ba tọa độ, bất đẳng thức Cauchy–Schwarz cho $\lVert x-y\rVert_1\le\sqrt3\,\lVert x-y\rVert_2$, tức $\lVert x-y\rVert_2\ge10/\sqrt3\approx5{,}774$; giá trị $5{,}831$ thỏa điều này và không vượt $\lVert x-y\rVert_1=10$.
:::

::: exercise Bài tập 06.12 (Khoảng cách Jaccard của hai cặp tập; MMDS Bài 3.5.4, §3.5.7, tr.102)
Cho hai cặp tập:

- $S=\{1,2,3,4\}$ và $T=\{2,3,4,5\}$;
- $S'=\{1,2,3\}$ và $T'=\{4,5,6\}$.

Với từng cặp:

- (a) tính khoảng cách Jaccard $d_J$;
- (b) tính xác suất hai tập có cùng MinHash khi hoán vị chọn đều;
- (c) tính xác suất hai tập trùng ở ít nhất một nhóm khi ghép đồng thời bậc 2 rồi ghép ít nhất một bậc 2 các hàm MinHash rút độc lập.
:::

::: hint
Câu (b) là Mệnh đề 06.17; câu (c) áp $p\mapsto p^2$ rồi $q\mapsto1-(1-q)^2$ (Mệnh đề 06.24).
:::

::: solution
**Câu (a).** Cặp thứ nhất: $S\cap T=\{2,3,4\}$ có 3 phần tử, $S\cup T=\{1,2,3,4,5\}$ có 5 phần tử, nên $\mathrm{SIM}(S,T)=3/5$ và $d_J(S,T)=1-3/5=2/5$. Cặp thứ hai: giao rỗng, hợp có 6 phần tử, nên $\mathrm{SIM}(S',T')=0$ và $d_J(S',T')=1$.

**Câu (b).** Theo Mệnh đề 06.17, xác suất cùng MinHash là $1-d_J$: $3/5$ cho cặp thứ nhất, $0$ cho cặp thứ hai.

**Câu (c).** Cặp thứ nhất: một nhóm hai hàm trùng với xác suất $(3/5)^2=9/25$; hai nhóm độc lập cho
$$
\begin{aligned}
1-\Bigl(1-\tfrac9{25}\Bigr)^2&=1-\tfrac{256}{625}\\
&=\tfrac{369}{625}=0{,}5904.
\end{aligned}
$$
Cặp thứ hai: $0^2=0$ và $1-(1-0)^2=0$.

**Kiểm tra lại.** Hai tập khác nhau ở các phần tử của hiệu đối xứng $\{1,5\}$, nên $d_J(S,T)=2/5$ cũng bằng số phần tử của hiệu đối xứng chia số phần tử của hợp. Với câu (c), công thức hợp hai biến cố độc lập cho $\tfrac9{25}+\tfrac9{25}-\bigl(\tfrac9{25}\bigr)^2=\tfrac{450-81}{625}=\tfrac{369}{625}$.
:::

::: exercise Bài tập 06.13 (Cosin và góc của bốn cặp véc-tơ; MMDS Bài 3.5.5, §3.5.7, tr.102)
Cho bốn cặp véc-tơ khác $0$:

- (a) $(3,-1,2)$ và $(-2,3,1)$;
- (b) $(1,2,3)$ và $(2,4,6)$;
- (c) $(5,0,-4)$ và $(-1,-6,2)$;
- (d) $(0,1,1,0,1,1)$ và $(0,0,1,0,0,0)$.

Với từng cặp, tính độ tương đồng cosin $\cos\theta$, góc $\theta$ (Định nghĩa 06.18) và xác suất một hàm dấu với pháp tuyến đẳng hướng cho hai véc-tơ cùng dấu.
:::

::: hint
Tính tích vô hướng và bình phương hai chuẩn trước, rồi lấy $\arccos$. Xác suất cùng dấu là $1-\theta/\pi$ (Định lý 06.30).
:::

::: solution
| Cặp | $x\cdot y$ | $\lVert x\rVert_2^2$; $\lVert y\rVert_2^2$ | $\cos\theta$ | $\theta$ | $1-\theta/\pi$ |
|---|---|---|---|---|---|
| (a) | $-7$ | $14$; $14$ | $-1/2$ | $2\pi/3=120^\circ$ | $1/3$ |
| (b) | $28$ | $14$; $56$ | $1$ | $0$ | $1$ |
| (c) | $-13$ | $41$; $41$ | $-13/41\approx-0{,}3171$ | $\approx108{,}486^\circ$ | $\approx0{,}3973$ |
| (d) | $1$ | $4$; $1$ | $1/2$ | $\pi/3=60^\circ$ | $2/3$ |

**Câu (a).** $x\cdot y=-6-3+2=-7$ và $\sqrt{14\cdot14}=14$, nên $\cos\theta=-1/2$.

**Câu (b).** $x\cdot y=2+8+18=28$ và $\sqrt{14\cdot56}=\sqrt{784}=28$, nên $\cos\theta=1$.

**Câu (c).** $x\cdot y=-5+0-8=-13$ và $\sqrt{41\cdot41}=41$; $\theta=\arccos(-13/41)\approx108{,}486^\circ$, và $1-108{,}486/180\approx0{,}3973$.

**Câu (d).** Chỉ tọa độ thứ ba cho tích khác $0$, nên $x\cdot y=1$; $\sqrt{4\cdot1}=2$, nên $\cos\theta=1/2$.

**Kiểm tra lại.** Ở (a), $x-y=(5,-4,1)$ có $\lVert x-y\rVert_2^2=25+16+1=42$, và định lý cosin cho $14+14-2\cdot(-7)=42$. Ở (b), véc-tơ thứ hai bằng $2$ lần véc-tơ thứ nhất, nên hai véc-tơ cùng hướng và mọi hàm dấu cho chúng cùng giá trị, khớp xác suất $1$.
:::

::: exercise Bài tập 06.14 (Khoảng cách Hamming của bốn véc-tơ bit; MMDS Bài 3.5.10, §3.5.7, tr.103)
Cho bốn véc-tơ bit $\mathrm A=000000$, $\mathrm B=110011$, $\mathrm C=010101$, $\mathrm D=011100$. Tính khoảng cách Hamming $d_H$ (Định nghĩa 06.19) của sáu cặp AB, AC, AD, BC, BD, CD.
:::

::: hint
So hai véc-tơ theo từng vị trí và đếm các vị trí khác nhau. Khoảng cách tới $\mathrm A$ là số bit 1 của véc-tơ kia.
:::

::: solution
| Cặp | Vị trí khác nhau | $d_H$ |
|---|---|---|
| AB | 1, 2, 5, 6 | 4 |
| AC | 2, 4, 6 | 3 |
| AD | 2, 3, 4 | 3 |
| BC | 1, 4, 5 | 3 |
| BD | 1, 3, 4, 5, 6 | 5 |
| CD | 3, 6 | 2 |

Cặp CD gần nhất, cặp BD xa nhất.

**Kiểm tra lại.** Đếm theo vị trí: nếu $k$ trong bốn véc-tơ có bit 1 ở một vị trí, vị trí đó góp $k(4-k)$ cặp khác nhau. Sáu vị trí có $k=1,3,1,2,1,2$, góp $3+3+3+4+3+4=20$, bằng tổng $4+3+3+3+5+2=20$ của bảng.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 06.15 (Đường xác suất của ba cấu hình; MMDS Bài 3.4.1, §3.4.4, tr.96)
Xác suất thành ứng viên của một cặp có Jaccard $s$ là $P_{b,r}(s)=1-(1-s^r)^b$ (Định lý 06.8). Tính $P_{b,r}(s)$ tại $s=0{,}1;\ 0{,}2;\ \ldots;\ 0{,}9$ cho ba cấu hình:

- $r=3$ hàng mỗi dải, $b=10$ dải;
- $r=6$, $b=20$;
- $r=5$, $b=50$.
:::

::: hint
Tính $s^r$, rồi $(1-s^r)^b$, rồi lấy phần bù; chỉ làm tròn kết quả cuối.
:::

::: solution
Mỗi ô tính theo ba bước. Chẳng hạn với $s=0{,}5$, $r=3$, $b=10$: $s^r=0{,}125$; $(1-0{,}125)^{10}=0{,}875^{10}\approx0{,}263076$; $P\approx1-0{,}263076=0{,}736924$.

| $s$ | $r=3$, $b=10$ | $r=6$, $b=20$ | $r=5$, $b=50$ |
|---|---|---|---|
| 0,1 | 0,009955120 | 0,000020000 | 0,000499878 |
| 0,2 | 0,077180588 | 0,001279222 | 0,015875200 |
| 0,3 | 0,239448893 | 0,014479467 | 0,114539882 |
| 0,4 | 0,483870732 | 0,078809323 | 0,402283952 |
| 0,5 | 0,736924424 | 0,270187144 | 0,795550630 |
| 0,6 | 0,912267475 | 0,615414636 | 0,982533828 |
| 0,7 | 0,985015105 | 0,918185997 | 0,999898996 |
| 0,8 | 0,999234054 | 0,997712125 | 0,999999998 |
| 0,9 | 0,999997864 | 0,999999740 | $1-0{,}40951^{50}\approx1-4{,}1\cdot10^{-20}$ |

Ô cuối dùng $0{,}9^5=0{,}59049$. Tại $s=0{,}5$, cấu hình $r=6$, $b=20$ mới cho xác suất $0{,}27$, còn hai cấu hình kia đã vượt $0{,}73$: đường xác suất của cấu hình này tăng muộn nhất theo $s$.

**Kiểm tra lại.** Với $s=0{,}1$, $r=3$, $b=10$: $s^r=0{,}001$, và khai triển nhị thức cho $(1-0{,}001)^{10}\approx1-0{,}01+45\cdot10^{-6}-120\cdot10^{-9}=0{,}99004488$, nên $P\approx0{,}00995512$, khớp ô đầu của bảng.
:::

::: exercise Bài tập 06.16 (Ngưỡng một nửa so với xấp xỉ; MMDS Bài 3.4.2, §3.4.4, tr.96)
Với từng cấu hình $(r,b)=(3,10)$, $(6,20)$, $(5,50)$ của Bài tập 06.15, tính ngưỡng một nửa $s_{1/2}$, tức giá trị $s$ có $1-(1-s^r)^b=1/2$, và lập bảng so $s_{1/2}$ với xấp xỉ $(1/b)^{1/r}$.
:::

::: hint
Dùng công thức của Mệnh đề 06.12(b), với $b$ là số dải và $r$ là số hàng mỗi dải.
:::

::: solution
Theo Mệnh đề 06.12(b), $s_{1/2}=\bigl(1-2^{-1/b}\bigr)^{1/r}$. Cột cuối là giá trị của đường xác suất tại xấp xỉ.

| $r$ | $b$ | $s_{1/2}$ | $(1/b)^{1/r}$ | Hiệu | $P_{b,r}\bigl((1/b)^{1/r}\bigr)$ |
|---|---|---|---|---|---|
| 3 | 10 | 0,406088 | 0,464159 | 0,0581 | 0,6513 |
| 6 | 20 | 0,569353 | 0,606962 | 0,0376 | 0,6415 |
| 5 | 50 | 0,424394 | 0,457305 | 0,0329 | 0,6358 |

Cả ba xấp xỉ lớn hơn ngưỡng một nửa, đúng như Mệnh đề 06.12(c), và tại xấp xỉ đường xác suất đã vượt $0{,}63$.

**Kiểm tra lại.** Với $(r,b)=(3,10)$: $0{,}406088^3\approx0{,}066967$ và $1-2^{-1/10}\approx0{,}066967$; $(1-0{,}066967)^{10}\approx0{,}5000$, nên $P_{10,3}(0{,}406088)=1/2$.
:::

::: exercise Bài tập 06.17 (Bốn chuỗi phép ghép trên họ MinHash; MMDS Bài 3.6.1, §3.6.4, tr.108)
Bắt đầu từ họ MinHash, gọi $p$ là xác suất một hàm MinHash cho hai tập cùng giá trị. Các hàm của mọi phép ghép rút độc lập. Với mỗi chuỗi phép ghép dưới đây, áp từ trái sang phải, viết xác suất hai tập được nhận dưới dạng hàm của $p$, kèm xác suất sau từng phép:

- (a) ghép đồng thời bậc 2, rồi ghép ít nhất một bậc 3;
- (b) ghép ít nhất một bậc 3, rồi ghép đồng thời bậc 2;
- (c) ghép đồng thời bậc 2, ghép ít nhất một bậc 2, rồi ghép đồng thời bậc 2;
- (d) ghép ít nhất một bậc 2, ghép đồng thời bậc 2, ghép ít nhất một bậc 2, rồi ghép đồng thời bậc 2.
:::

::: hint
Theo Mệnh đề 06.24, ghép đồng thời bậc $k$ thay xác suất $q$ bằng $q^k$, ghép ít nhất một bậc $k$ thay $q$ bằng $1-(1-q)^k$.
:::

::: solution
**Câu (a).** $p\to p^2\to1-(1-p^2)^3$.

**Câu (b).** $p\to1-(1-p)^3\to\bigl[1-(1-p)^3\bigr]^2$.

**Câu (c).** $p\to p^2\to1-(1-p^2)^2\to\bigl[1-(1-p^2)^2\bigr]^2$.

**Câu (d).** $p\to q_1=1-(1-p)^2\to q_2=q_1^2\to q_3=1-(1-q_2)^2\to q_3^2$.

Tại hai giá trị $p=0{,}8$ và $p=0{,}4$ của Ví dụ 06.13:

| Chuỗi | $p=0{,}8$ | $p=0{,}4$ | Hiệu |
|---|---|---|---|
| (a) | 0,9533 | 0,4073 | 0,546 |
| (b) | 0,9841 | 0,6147 | 0,369 |
| (c) | 0,7576 | 0,0867 | 0,671 |
| (d) | 0,9877 | 0,4244 | 0,563 |

Ba chuỗi (a), (b), (d) nâng cả hai xác suất, và (b) nâng $p=0{,}4$ nhiều nhất; chuỗi (c) hạ cả hai và tách chúng xa nhất. Tại $p=1/2$, (a) cho $37/64$ còn (b) cho $49/64$: hai chuỗi dùng cùng sáu hàm, chỉ khác thứ tự, cho hai xác suất khác nhau.

**Kiểm tra lại.** Tại $p=0$ cả bốn biểu thức bằng $0$, tại $p=1$ cả bốn bằng $1$. Kiểm (b) qua phần bù: hai tập bị loại khi ít nhất một trong hai nhóm loại, và một nhóm ghép ít nhất một bậc 3 loại với xác suất $(1-p)^3$. Tại $p=0{,}8$: $0{,}2^3=0{,}008$, và hai biến cố "nhóm 1 loại", "nhóm 2 loại" độc lập vì hai nhóm dùng các hàm rút độc lập, nên theo bao hàm–loại trừ, xác suất bị loại là $0{,}008+0{,}008-0{,}008^2=0{,}015936$. Xác suất được nhận là $1-0{,}015936=0{,}984064$, khớp $0{,}9841$ của bảng.
:::

::: exercise Bài tập 06.18 (Họ chọn tọa độ trên sáu bit; MMDS Bài 3.7.1, §3.7.6, tr.113)
Họ chọn tọa độ trên $\{0,1\}^6$ gồm sáu hàm $f_i(x)=x_i$, $i=1,\ldots,6$ (Định nghĩa 06.27). Xét bốn véc-tơ $\mathrm A=000000$, $\mathrm B=110011$, $\mathrm C=010101$, $\mathrm D=011100$ của Bài tập 06.14.

- (a) Với mỗi cặp AB, AC, AD, BC, BD, CD, xác định các hàm $f_i$ làm cặp đó thành ứng viên.
- (b) So số hàm tìm được với khoảng cách Hamming của Bài tập 06.14.
:::

::: hint
Hàm $f_i$ làm một cặp thành ứng viên khi hai véc-tơ có cùng bit ở vị trí $i$.
:::

::: solution
**Câu (a).**

| Cặp | Hàm làm cặp thành ứng viên | $d_H$ (Bài tập 06.14) |
|---|---|---|
| AB | $f_3$, $f_4$ | 4 |
| AC | $f_1$, $f_3$, $f_5$ | 3 |
| AD | $f_1$, $f_5$, $f_6$ | 3 |
| BC | $f_2$, $f_3$, $f_6$ | 3 |
| BD | $f_2$ | 5 |
| CD | $f_1$, $f_2$, $f_4$, $f_5$ | 2 |

**Câu (b).** Số hàm bằng $6-d_H$ ở mọi cặp, vì các vị trí trùng là phần bù của các vị trí khác nhau. Chia cho 6 được xác suất trùng $1-d_H/6$ của Mệnh đề 06.28: cặp CD gần nhất có xác suất $4/6$, cặp BD xa nhất chỉ $1/6$.

**Kiểm tra lại.** Đếm theo hàm: nếu $k$ trong bốn véc-tơ có bit 1 ở vị trí $i$, hàm $f_i$ nhận $\binom k2+\binom{4-k}2$ cặp. Sáu vị trí có $k=1,3,1,2,1,2$, nên sáu hàm nhận $3,3,3,2,3,2$ cặp, tổng $16$, bằng $2+3+3+3+1+4=16$ của bảng.
:::

::: exercise Bài tập 06.19 (Chữ ký dấu với bốn pháp tuyến; MMDS Bài 3.7.2, §3.7.6, tr.113–114)
Cho bốn pháp tuyến $v_1=(1,1,1,-1)$, $v_2=(1,1,-1,1)$, $v_3=(1,-1,1,1)$, $v_4=(-1,1,1,1)$ và ba véc-tơ $x=(2,3,4,5)$, $y=(-2,3,-4,5)$, $z=(2,-3,4,-5)$; quy ước $\operatorname{sign}(0)=+1$.

- (a) Tính chữ ký dấu của ba véc-tơ theo CHỮ-KÝ-DẤU (Thuật toán 06.31).
- (b) Với mỗi cặp, tính góc ước lượng $\widehat\theta$ theo ƯỚC-LƯỢNG-GÓC và góc thật.
:::

::: hint
Tính bốn tích vô hướng của mỗi véc-tơ trước khi lấy dấu. Góc thật tính từ $x\cdot y$ và hai chuẩn của hai véc-tơ gốc.
:::

::: solution
**Câu (a).**

| Véc-tơ | Tích với $v_1$, $v_2$, $v_3$, $v_4$ | Chữ ký dấu |
|---|---|---|
| $x$ | $4$, $6$, $8$, $10$ | $(+,+,+,+)$ |
| $y$ | $-8$, $10$, $-4$, $6$ | $(-,+,-,+)$ |
| $z$ | $8$, $-10$, $4$, $-6$ | $(+,-,+,-)$ |

**Câu (b).** Bình phương ba chuẩn đều bằng $54$; $x\cdot y=14$, $x\cdot z=-14$, $y\cdot z=-54$.

| Cặp | Số vị trí khác $\kappa$ | $\widehat\theta=\pi\kappa/4$ | Góc thật |
|---|---|---|---|
| $x$, $y$ | 2 | $\pi/2=90^\circ$ | $\arccos(7/27)\approx74{,}974^\circ$ |
| $x$, $z$ | 2 | $\pi/2=90^\circ$ | $\arccos(-7/27)\approx105{,}026^\circ$ |
| $y$, $z$ | 4 | $\pi=180^\circ$ | $\pi=180^\circ$ |

Bốn pháp tuyến cố định, không rút theo phân phối đẳng hướng, nên Định lý 06.30 không bảo đảm các ước lượng này, như trong Tình huống 06.3.

**Kiểm tra lại.** $z=-y$, nên góc giữa $y$ và $z$ là $\pi$, và mọi tích $v_i\cdot z$ là số đối của $v_i\cdot y$: bốn tích đều khác $0$, nên hai chữ ký ngược nhau ở cả bốn vị trí. Góc của $x$, $z$ bằng $\pi$ trừ góc của $x$, $y$: $180^\circ-74{,}974^\circ=105{,}026^\circ$.
:::

::: exercise Bài tập 06.20 (Chiếu lên ba trục với $a=1$ và $a=2$; MMDS Bài 3.7.5(a–c), §3.7.6, tr.114)
Cho ba điểm $w_1=(1,2,3)$, $w_2=(0,2,4)$, $w_3=(4,3,2)$ trong $\mathbb R^3$. Ba hàm băm là phép chiếu lên ba trục tọa độ, với thùng là các khoảng nửa mở $[ka,(k+1)a)$, $k\in\mathbb Z$, biên cố định như Ví dụ 06.16: điểm có tọa độ thứ $i$ bằng $\xi$ vào thùng $\lfloor\xi/a\rfloor$ của trục $i$. Một cặp là ứng viên khi hai điểm cùng thùng ở ít nhất một trục.

- (a) Gán thùng cho mỗi điểm trên mỗi trục với $a=1$.
- (b) Lặp lại câu (a) với $a=2$.
- (c) Tìm các cặp ứng viên khi $a=1$ và khi $a=2$.
:::

::: hint
Chỉ so thùng trong cùng một trục; số hiệu trục là một phần của khóa, như chỉ số dải trong khóa dải của Định nghĩa 06.5.
:::

::: solution
**Câu (a) và câu (b).** Mỗi ô ghi thùng của điểm trên trục 1, 2, 3; hàng $a=1$ trả lời câu (a), hàng $a=2$ trả lời câu (b).

| $a$ | $w_1$ | $w_2$ | $w_3$ |
|---|---|---|---|
| 1 | $(1,2,3)$ | $(0,2,4)$ | $(4,3,2)$ |
| 2 | $(0,1,1)$ | $(0,1,2)$ | $(2,1,1)$ |

Với $a=1$, thành phần thứ nhất của ba ô là ba thùng $1$, $0$, $4$ của Ví dụ 06.16.

**Câu (c).** Với $a=1$, chỉ $w_1$ và $w_2$ cùng thùng, ở trục 2, nên tập ứng viên là $\{(1,2)\}$. Với $a=2$, cặp $(1,2)$ cùng thùng ở trục 1 và trục 2, cặp $(1,3)$ ở trục 2 và trục 3, cặp $(2,3)$ ở trục 2; tập ứng viên là $\{(1,2),(1,3),(2,3)\}$. Đây là ghép ít nhất một với ba hàm, mỗi hàm một trục, nhưng ba hàm cố định, không rút ngẫu nhiên từ một họ.

**Kiểm tra lại.** Với $a=1$, mọi tọa độ là số nguyên, nên hai điểm cùng thùng ở một trục khi và chỉ khi hai tọa độ ở trục đó bằng nhau. So từng trục: trục 1 có $1,0,4$, trục 2 có $2,2,3$, trục 3 có $3,4,2$; chỉ trục 2 có hai tọa độ bằng nhau, của $w_1$ và $w_2$, nên tập ứng viên là $\{(1,2)\}$. Với $a=2$, hai số nguyên cùng thùng khi và chỉ khi chúng là $2k$ và $2k+1$ hoặc bằng nhau; ở trục 2, các cặp $(2,2)$, $(2,3)$, $(2,3)$ đều thỏa, nên mọi cặp là ứng viên.
:::

::: exercise Bài tập 06.21 (Ba hàm trên số nguyên không âm; MMDS Bài 3.5.1, §3.5.7, tr.101–102)
Trên tập các số nguyên không âm, xét ba hàm:

- (a) $\max(x,y)$, số lớn hơn trong hai số;
- (b) $\lvert x-y\rvert$;
- (c) $x+y$.

Xác định hàm nào là độ đo khoảng cách theo Định nghĩa 06.2. Với hàm là độ đo, chứng minh bốn điều kiện của định nghĩa; với hàm không là độ đo, chỉ ra một điều kiện bị vi phạm bằng một phản ví dụ.
:::

::: hint
Kiểm lần lượt bốn điều kiện của Định nghĩa 06.2 cho từng hàm, bắt đầu từ điều kiện "$d(x,y)=0$ khi và chỉ khi $x=y$".
:::

::: solution
**Câu (a).** Không là độ đo: $\max(1,1)=1\ne0$, nên điều kiện "$d(x,y)=0$ khi và chỉ khi $x=y$" bị vi phạm.

**Câu (b).** Là độ đo. Hàm nhận giá trị không âm. $\lvert x-y\rvert=0$ khi và chỉ khi $x=y$. $\lvert x-y\rvert=\lvert y-x\rvert$. Với mọi $x,y,z$,
$$
\begin{aligned}
\lvert x-z\rvert&=\lvert(x-y)+(y-z)\rvert\\
&\le\lvert x-y\rvert+\lvert y-z\rvert
\end{aligned}
$$
theo bất đẳng thức tam giác của giá trị tuyệt đối. $\square$

**Câu (c).** Không là độ đo: $1+1=2\ne0$, nên điều kiện thứ hai bị vi phạm.

**Kiểm tra lại.** Hai hàm ở (a) và (c) thỏa ba điều kiện còn lại: chúng không âm, đối xứng, và $\max(x,z)\le\max(x,y)+\max(y,z)$ vì $\max(x,z)$ bằng $x$ hoặc $z$, còn $x+z\le(x+y)+(y+z)$ vì $y\ge0$. Điều kiện thứ hai là điều kiện duy nhất chúng vi phạm, và tại $x=y=0$ cả ba hàm bằng $0$, nên phản ví dụ phải dùng $x=y>0$.
:::

::: exercise Bài tập 06.22 (Góc giữa hai véc-tơ bit; MMDS Bài 3.5.6, §3.5.7, tr.102)
Cho hai véc-tơ $x,y\in\{0,1\}^D$ khác $0$.

- (a) Chứng minh góc $\theta(x,y)$ của Định nghĩa 06.18 không vượt $\pi/2$, tức $90^\circ$.
- (b) Suy ra một cận dưới của xác suất một hàm dấu với pháp tuyến đẳng hướng cho $x$ và $y$ cùng dấu.
:::

::: hint
Viết $x\cdot y=\sum_ix_iy_i$ và xét các giá trị có thể của từng tích $x_iy_i$.
:::

::: solution
**Câu (a).** Mỗi tích $x_iy_i$ bằng $1$ khi cả hai tọa độ bằng $1$ và bằng $0$ trong các trường hợp khác. Do đó $x\cdot y$ là số vị trí mà cả hai véc-tơ có bit 1, nên $x\cdot y\ge0$. Hai véc-tơ khác $0$ nên $\lVert x\rVert_2,\lVert y\rVert_2>0$, và $\cos\theta=x\cdot y/(\lVert x\rVert_2\lVert y\rVert_2)\ge0$. Hàm $\arccos$ giảm trên $[-1,1]$ và $\arccos0=\pi/2$, nên $\theta\le\pi/2$. Dấu bằng xảy ra khi và chỉ khi hai véc-tơ không có vị trí nào cùng bit 1. $\square$

**Câu (b).** Theo Định lý 06.30, xác suất cùng dấu là $1-\theta/\pi\ge1-1/2=1/2$.

**Kiểm tra lại.** Cặp (d) của Bài tập 06.13 gồm hai véc-tơ bit có một vị trí cùng bit 1: góc $60^\circ\le90^\circ$ và xác suất cùng dấu $2/3\ge1/2$.
:::

::: exercise Bài tập 06.23 (Khoảng cách chỉnh sửa của ba cặp chuỗi; đọc thêm; MMDS Bài 3.5.7, §3.5.7, tr.102)
Chỉ dùng phép chèn và phép xóa một ký tự (Định nghĩa 06.37), tính khoảng cách chỉnh sửa $d_E$ của từng cặp chuỗi:

- (a) `abcdef` và `bdaefc`;
- (b) `abccdabc` và `acbdcab`;
- (c) `abcdef` và `baedfc`.
:::

::: hint
Tìm một dãy con chung dài nhất, rồi dùng $d_E(x,y)=\lvert x\rvert+\lvert y\rvert-2\operatorname{lcs}(x,y)$ (Mệnh đề 06.38).
:::

::: solution
**Câu (a).** Dãy con chung dài nhất là `bdef`, $\operatorname{lcs}=4$, nên $d_E=6+6-2\cdot4=4$.

**Câu (b).** Dãy con chung dài nhất là `abcab`, $\operatorname{lcs}=5$, nên $d_E=8+7-2\cdot5=5$.

**Câu (c).** Dãy con chung dài nhất là `bdf`, $\operatorname{lcs}=3$, nên $d_E=6+6-2\cdot3=6$.

**Kiểm tra lại.** Mỗi câu có một dãy phép sửa đúng số phép đã tính:

- (a) xóa `a`, `c` được `bdef`; chèn `a` sau `d` và chèn `c` ở cuối được `bdaefc`: 4 phép;
- (b) xóa chữ `c` thứ hai, chữ `d` và chữ `c` cuối được `abcab`; chèn `c` sau chữ `a` đầu và chèn `d` sau chữ `b` thứ nhất được `acbdcab`: 5 phép;
- (c) xóa `a`, `c`, `e` được `bdf`; chèn `a`, `e` sau `b` và chèn `c` ở cuối được `baedfc`: 6 phép.
:::

## Mức vận dụng

::: exercise Bài tập 06.24 (Phân dải bằng MapReduce; MMDS Bài 3.4.4, §3.4.4, tr.96)
Cài phân dải (Định nghĩa 06.5) của ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$, $n=br$, bằng các công việc MapReduce (Định nghĩa 02.8, 02.9). Ma trận lưu theo cột: mỗi phần tử đầu vào là một cặp khóa–giá trị, khóa là số hiệu cột $c$ và giá trị là cả cột $(\mathrm{SIG}_{1,c},\ldots,\mathrm{SIG}_{n,c})$.

- (a) Viết hàm Map và hàm Reduce của một công việc cho ra các thùng của mọi dải.
- (b) Viết hàm Map và hàm Reduce của một công việc thứ hai biến đầu ra của câu (a) thành danh sách các cặp cần so: với mỗi cột $c$, danh sách các cột $c'>c$ cần so với $c$.
:::

::: hint
Một lần gọi Map có thể phát nhiều cặp khóa–giá trị: với mỗi cột, phát một cặp cho mỗi dải.
:::

::: solution
**Nhắc lại:** từ ghi chú Bài 02, hàm Map nhận một cặp đầu vào và phát một dãy cặp trung gian khóa–giá trị (Định nghĩa 02.8); hệ thống nhóm các cặp theo khóa (Định nghĩa 02.10), và hàm Reduce nhận một khóa cùng danh sách mọi giá trị của khóa đó (Định nghĩa 02.9).

**Câu (a).**

- MAP-DẢI($c$, cột): với $j=1,\ldots,b$, lập bộ $z_{j,c}$ từ các hàng $(j-1)r+1,\ldots,jr$ của cột và phát $\bigl((j,z_{j,c}),c\bigr)$.
- REDUCE-THÙNG($(j,z)$, $L$): phát $\bigl((j,z),L\bigr)$.

Theo Định nghĩa 02.10, reducer của khóa $(j,z)$ nhận danh sách gồm mọi cột đã phát khóa đó. Mỗi cột phát đúng một cặp cho mỗi dải, nên danh sách này là $\{c:z_{j,c}=z\}$, đúng danh sách của khóa $(j,z)$ trong bảng LẬP-THÙNG của dải $j$ (Thuật toán 06.6). Chỉ số $j$ trong khóa giữ các dải tách nhau: hai cột có cùng bộ ở hai dải khác nhau không chung thùng.

**Câu (b).**

- MAP-CẶP($(j,z)$, $L$): với mỗi cặp $c<c'$ trong $L$, phát $(c,c')$; danh sách một phần tử không phát gì.
- REDUCE-GOM($c$, $L'$): phát $c$ cùng tập các phần tử phân biệt của $L'$.

Hàm Map phát đúng các lượt *phát cặp* của PHÁT-CẶP, nên công việc thứ hai có $Q$ cặp trung gian, với $Q$ của Mệnh đề 06.10. Reducer của khóa $c$ nhận mọi $c'>c$ chung thùng với $c$ ở ít nhất một dải, mỗi $c'$ một lần cho mỗi dải chung thùng; lấy tập các phần tử phân biệt là bước *khử lặp*. Hợp các đầu ra là tập ứng viên $\mathcal C$ của Định nghĩa 06.5; cột không chung thùng với cột nào lớn hơn không có mặt trong đầu ra.

**Kiểm tra lại.** Với chữ ký bốn hàng của Ví dụ 06.4, $b=2$, $r=2$, công việc thứ nhất phát $bC=8$ cặp và cho bảy thùng: $(1,(1,0))\!:[1,4]$, $(1,(3,2))\!:[2]$, $(1,(0,0))\!:[3]$ ở dải 1 và $(2,(0,3))\!:[1]$, $(2,(3,0))\!:[2]$, $(2,(0,1))\!:[3]$, $(2,(0,0))\!:[4]$ ở dải 2. Hai khóa $(1,(0,0))$ và $(2,(0,0))$ khác nhau nhờ chỉ số dải. Công việc thứ hai phát một cặp $(1,4)$ và cho đầu ra $(1,\{4\})$, khớp $\mathcal C=\{(1,4)\}$ và $Q=1$ của Ví dụ 06.4.
:::

::: exercise Bài tập 06.25 (Chữ ký dấu với 16 pháp tuyến $\pm1$; MMDS Bài 3.7.3, §3.7.6, tr.114)
Dùng ba véc-tơ $x=(2,3,4,5)$, $y=(-2,3,-4,5)$, $z=(2,-3,4,-5)$ của Bài tập 06.19 và lấy cả 16 véc-tơ của $\mathbb R^4$ có tọa độ $\pm1$ làm pháp tuyến; quy ước $\operatorname{sign}(0)=+1$.

- (a) Tính chữ ký dấu 16 vị trí của ba véc-tơ.
- (b) Với mỗi cặp, tính góc ước lượng $\widehat\theta$ và so với góc thật của Bài tập 06.19.
:::

::: hint
Liệt kê 16 pháp tuyến theo một thứ tự cố định và tính 16 tích vô hướng cho mỗi véc-tơ; chú ý các tích bằng $0$.
:::

::: solution
**Câu (a).** Chữ ký dấu của mỗi véc-tơ là cột dấu tương ứng, theo thứ tự các hàng.

| Pháp tuyến $v$ | $v\cdot x$ | $v\cdot y$ | $v\cdot z$ | Dấu của $x$, $y$, $z$ |
|---|---|---|---|---|
| $(1,1,1,1)$ | $14$ | $2$ | $-2$ | $+,+,-$ |
| $(1,1,1,-1)$ | $4$ | $-8$ | $8$ | $+,-,+$ |
| $(1,1,-1,1)$ | $6$ | $10$ | $-10$ | $+,+,-$ |
| $(1,1,-1,-1)$ | $-4$ | $0$ | $0$ | $-,+,+$ |
| $(1,-1,1,1)$ | $8$ | $-4$ | $4$ | $+,-,+$ |
| $(1,-1,1,-1)$ | $-2$ | $-14$ | $14$ | $-,-,+$ |
| $(1,-1,-1,1)$ | $0$ | $4$ | $-4$ | $+,+,-$ |
| $(1,-1,-1,-1)$ | $-10$ | $-6$ | $6$ | $-,-,+$ |
| $(-1,1,1,1)$ | $10$ | $6$ | $-6$ | $+,+,-$ |
| $(-1,1,1,-1)$ | $0$ | $-4$ | $4$ | $+,-,+$ |
| $(-1,1,-1,1)$ | $2$ | $14$ | $-14$ | $+,+,-$ |
| $(-1,1,-1,-1)$ | $-8$ | $4$ | $-4$ | $-,+,-$ |
| $(-1,-1,1,1)$ | $4$ | $0$ | $0$ | $+,+,+$ |
| $(-1,-1,1,-1)$ | $-6$ | $-10$ | $10$ | $-,-,+$ |
| $(-1,-1,-1,1)$ | $-4$ | $8$ | $-8$ | $-,+,-$ |
| $(-1,-1,-1,-1)$ | $-14$ | $-2$ | $2$ | $-,-,+$ |

Tích bằng $0$ xảy ra với $x$ tại $\pm(1,-1,-1,1)$, với $y$ và $z$ tại $\pm(1,1,-1,-1)$; theo quy ước, các vị trí đó mang dấu $+$.

**Câu (b).**

| Cặp | Số vị trí khác $\kappa$ | $\widehat\theta=\pi\kappa/16$ | Góc thật |
|---|---|---|---|
| $x$, $y$ | 6 | $67{,}5^\circ$ | $\approx74{,}974^\circ$ |
| $x$, $z$ | 10 | $112{,}5^\circ$ | $\approx105{,}026^\circ$ |
| $y$, $z$ | 14 | $157{,}5^\circ$ | $180^\circ$ |

Với bốn pháp tuyến của Bài tập 06.19, ba góc ước lượng là $90^\circ$, $90^\circ$, $180^\circ$. Mười sáu pháp tuyến đưa hai cặp đầu lại gần góc thật hơn, sai số giảm từ khoảng $15^\circ$ xuống khoảng $7{,}5^\circ$, nhưng cặp $y$, $z$ sai $22{,}5^\circ$: tại hai pháp tuyến vuông góc với $y$, cả $y$ và $z=-y$ mang dấu $+$. Như trong Tình huống 06.3, phân phối đều trên 16 véc-tơ $\pm1$ không đẳng hướng, nên Định lý 06.30 không bảo đảm các ước lượng này.

**Kiểm tra lại.** Vì $z=-y$, ở 14 pháp tuyến có $v\cdot y\ne0$, dấu của $z$ ngược dấu của $y$, nên $y$, $z$ khác nhau ở đúng 14 vị trí, và ở mỗi vị trí đó $x$ khác đúng một trong hai véc-tơ. Ở hai pháp tuyến còn lại, $y$ và $z$ cùng dấu $+$, còn $x$ có một dấu $+$ và một dấu $-$. Do đó số vị trí khác của hai cặp đầu cộng lại là $14+2=16=6+10$.
:::

::: exercise Bài tập 06.26 (Mọi độ dài thùng $a$ cho từng cặp; MMDS Bài 3.7.5(d), §3.7.6, tr.114)
Dùng ba điểm $w_1=(1,2,3)$, $w_2=(0,2,4)$, $w_3=(4,3,2)$ và ba phép chiếu lên ba trục tọa độ của Bài tập 06.20. Thùng là các khoảng nửa mở $[ka,(k+1)a)$, $k\in\mathbb Z$, với độ dài thùng $a>0$ tùy ý và biên cố định; một cặp là ứng viên khi hai điểm cùng thùng ở ít nhất một trục. Với mỗi cặp điểm, tìm mọi giá trị $a$ làm cặp đó thành ứng viên.
:::

::: hint
Hai số không âm $\alpha<\beta$ cùng thùng khi $\lfloor\alpha/a\rfloor=\lfloor\beta/a\rfloor$. Xét riêng thùng chung số $0$ và thùng chung số $k\ge1$.
:::

::: solution
**Cặp $(1,2)$.** Hai điểm có cùng tọa độ thứ hai, bằng $2$, nên luôn cùng thùng ở trục 2: cặp là ứng viên với mọi $a>0$.

**Cặp $(1,3)$ và $(2,3)$ ở trục 2.** Hai tọa độ là $2$ và $3$. Thùng chung số $0$ khi $a>3$. Thùng chung số $k\ge1$ khi đồng thời $ka\le2$ và $3<(k+1)a$, tức
$$
\frac3{k+1}<a\le\frac2k.
$$
Khoảng này khác rỗng chỉ khi $3k<2(k+1)$, tức $k<2$, nên chỉ có $k=1$ và $a\in(3/2,2]$.

**Các trục còn lại.** Ở trục 3, cặp $(1,3)$ có hai tọa độ $3$ và $2$, lặp lại điều kiện của trục 2. Ở trục 1, cặp $(1,3)$ có hai tọa độ $1$ và $4$; thùng chung số $k\ge1$ cần $4/(k+1)<a\le1/k$, rỗng vì $4k<k+1$ sai với mọi $k\ge1$. Cặp $(2,3)$ có hai tọa độ $0$ và $4$ ở trục 1, chỉ có thùng chung số $0$; ở trục 3 có $4$ và $2$, và thùng chung số $k\ge1$ cần $4/(k+1)<a\le2/k$, rỗng vì $4k<2(k+1)$ sai với mọi $k\ge1$. Vậy ở trục 1 của hai cặp và ở trục 3 của cặp $(2,3)$, hai điểm chỉ cùng thùng khi $a>4$, đã nằm trong $(3,\infty)$.

**Kết luận.** Mỗi cặp $(1,3)$, $(2,3)$ là ứng viên đúng khi
$$
a\in(3/2,\,2]\cup(3,\,\infty).
$$

**Kiểm tra lại.** Tại $a=3/2$: $\lfloor3/1{,}5\rfloor=2\ne\lfloor2/1{,}5\rfloor=1$. Tại $a=2$: hai tọa độ $2$ và $3$ cùng thùng $1$. Tại $a=3$: $\lfloor3/3\rfloor=1\ne\lfloor2/3\rfloor=0$. Với $a=1$ và $a=2$, kết quả khớp câu (c) của Bài tập 06.20: chỉ cặp $(1,2)$ khi $a=1$, cả ba cặp khi $a=2$.
:::

::: exercise Bài tập 06.27 (Kiểm tra đối sánh mục trích dẫn bằng năm xuất bản; MMDS Bài 3.8.1, §3.8.7, tr.121)
Một hệ đối sánh hồ sơ (entity resolution) trên các mục trích dẫn (bibliographic reference) chấm điểm mỗi cặp mục theo độ tương đồng của tiêu đề, danh sách tác giả và nơi xuất bản. Mọi mục có năm xuất bản, và năm này đồng khả năng là một trong mười năm gần nhất. Trong các cặp đạt điểm tối đa, độ lệch năm xuất bản trung bình là $0{,}1$. Các cặp ở một mức điểm cố định có độ lệch năm xuất bản trung bình là $2$.

- (a) Tính chính xác độ lệch năm trung bình của một cặp hai mục chọn ngẫu nhiên.
- (b) Tính tỷ phần $f$ các cặp ở mức điểm đó thực sự chỉ cùng một công trình.
:::

::: hint
Với hai năm độc lập, mỗi năm đều trên mười giá trị, độ lệch bằng $k\in\{1,\ldots,9\}$ với xác suất $2(10-k)/100$. Câu (b) dùng cách tách nhóm cặp thành cặp đúng và cặp ngẫu nhiên như Tình huống 06.1.
:::

::: solution
**Câu (a).** Hai năm của một cặp ngẫu nhiên độc lập và đều trên mười giá trị, nên có $100$ cặp năm có thứ tự, đồng khả năng. Có $2(10-k)$ cặp năm với độ lệch $k\ge1$, nên
$$
\begin{aligned}
\sum_{k=1}^{9}k\cdot\frac{2(10-k)}{100}&=\frac{2\cdot165}{100}\\
&=3{,}3.
\end{aligned}
$$

**Câu (b).** Như Tình huống 06.1, coi nhóm cặp ở mức điểm này gồm tỷ phần $f$ cặp đúng, độ lệch trung bình $0{,}1$ như các cặp điểm tối đa, và tỷ phần $1-f$ cặp ghép ngẫu nhiên, độ lệch trung bình $3{,}3$. Khi đó
$$
\begin{aligned}
2&=0{,}1f+3{,}3(1-f),\\
f&=\frac{3{,}3-2}{3{,}3-0{,}1}=\frac{13}{32}\approx0{,}406.
\end{aligned}
$$

**Kiểm tra lại.** $\sum_{k=1}^9k(10-k)=10\cdot45-285=165$, với $45=\sum k$ và $285=\sum k^2$. Thế ngược: $0{,}1\cdot\tfrac{13}{32}+3{,}3\cdot\tfrac{19}{32}=\tfrac{1{,}3+62{,}7}{32}=2$.
:::

::: exercise Bài tập 06.28 (Ghép ít nhất một 2 048 hàm so với hai nhóm 1 024 hàm; MMDS Bài 3.8.2, §3.8.7, tr.121)
Xét kho ảnh vân tay theo mô hình của Tình huống 06.2: mỗi ô của lưới có điểm đặc trưng với xác suất $0{,}2$; với hai ảnh cùng ngón, ô có điểm đặc trưng ở ảnh này thì có ở ảnh kia với xác suất $0{,}8$. Mỗi hàm băm chọn ba ô, và hai ảnh vào thùng chung của hàm khi cả hai có điểm đặc trưng ở cả ba ô. Dùng các giả thiết độc lập của Tình huống 06.2.

- (a) Với phép ghép ít nhất một 2 048 hàm, tính xác suất hai ảnh khác ngón thành ứng viên và xác suất bỏ sót hai ảnh cùng ngón.
- (b) So hai xác suất đó với cách chia cùng 2 048 hàm thành hai nhóm, mỗi nhóm ghép ít nhất một 1 024 hàm, rồi ghép đồng thời hai nhóm.
:::

::: hint
Tính xác suất một hàm đưa hai ảnh khác ngón, hai ảnh cùng ngón vào thùng chung trước, rồi áp Mệnh đề 06.24.
:::

::: solution
Như Tình huống 06.2, một hàm đưa hai ảnh khác ngón vào thùng chung với xác suất $p_F=(0{,}2^3)^2=0{,}000064$ và hai ảnh cùng ngón với xác suất $p_T=0{,}2^3\cdot0{,}8^3=0{,}004096$.

**Câu (a).** Theo Mệnh đề 06.24(b), hai ảnh khác ngón thành ứng viên với xác suất $1-(1-p_F)^{2048}\approx0{,}122849$; hai ảnh cùng ngón bị bỏ sót với xác suất $(1-p_T)^{2048}\approx0{,}000224$.

**Câu (b).** Một nhóm 1 024 hàm cho $1-(1-p_F)^{1024}\approx0{,}0634366$ và $1-(1-p_T)^{1024}\approx1-0{,}0149519$. Ghép đồng thời hai nhóm (Mệnh đề 06.24(a)):

| Cách ghép | Khác ngón thành ứng viên | Bỏ sót cùng ngón |
|---|---|---|
| Ít nhất một 2 048 hàm | $0{,}122849$ | $0{,}000224$ |
| Đồng thời hai nhóm, mỗi nhóm ít nhất một 1 024 hàm | $0{,}0634366^2\approx0{,}004024$ | $1-(1-0{,}0149519)^2\approx0{,}029680$ |

Cùng 2 048 hàm, cách thứ nhất cho ảnh khác ngón thành ứng viên với xác suất gấp khoảng 30 lần cách thứ hai, và xác suất bỏ sót của nó bằng khoảng $1/130$ của cách thứ hai. Theo Tình huống 06.2, giả thiết độc lập bị vi phạm và hàm $\xi\mapsto(1-\xi)^{2048}$ lồi, nên xác suất bỏ sót thật của cách thứ nhất không nhỏ hơn $0{,}000224$.

**Kiểm tra lại.** Với $p$ nhỏ, $(1-p)^m\approx e^{-mp}$: $e^{-2048\cdot0{,}000064}=e^{-0{,}131072}\approx0{,}87715$, cho $1-0{,}87715=0{,}12285$. Hai nhóm 1 024 hàm ghép ít nhất một với nhau là 2 048 hàm, nên $(1-p_T)^{2048}=0{,}0149519^2\approx0{,}000224$.
:::

::: exercise Bài tập 06.29 (Số hàm tốt nhất của phép ghép ít nhất một cho vân tay; MMDS Bài 3.8.5, §3.8.7, tr.122)
Với hai xác suất $p_F=0{,}000064$ và $p_T=0{,}004096$ của Bài tập 06.28, xét phép ghép ít nhất một $b$ hàm rút độc lập. Tìm $b$ làm tổng của xác suất hai ảnh khác ngón thành ứng viên và xác suất bỏ sót hai ảnh cùng ngón nhỏ nhất.
:::

::: hint
Viết tổng thành một hàm $\Psi(b)$ rồi xét dấu của $\Psi(b+1)-\Psi(b)$.
:::

::: solution
Theo Mệnh đề 06.24(b),
$$
\begin{aligned}
\Psi(b)&=1-(1-p_F)^b\\
&\quad+(1-p_T)^b.
\end{aligned}
$$
Hiệu hai giá trị liên tiếp là $\Psi(b+1)-\Psi(b)=p_F(1-p_F)^b-p_T(1-p_T)^b$, nên
$$
\begin{aligned}
&\Psi(b+1)\ge\Psi(b)\\
&\iff\Bigl(\frac{1-p_F}{1-p_T}\Bigr)^b\ge\frac{p_T}{p_F}=64\\
&\iff b\ge\frac{\ln64}{\ln\frac{1-p_F}{1-p_T}}\approx1\,029{,}32.
\end{aligned}
$$
Vì $(1-p_F)/(1-p_T)>1$, vế trái tăng theo $b$: $\Psi(b+1)<\Psi(b)$ khi $b\le1\,029$ và $\Psi(b+1)\ge\Psi(b)$ khi $b\ge1\,030$. Giá trị nhỏ nhất đạt tại $b=1\,030$: $\Psi(1\,030)\approx0{,}0783844$, gồm xác suất khác ngón thành ứng viên $\approx0{,}063796$ và xác suất bỏ sót $\approx0{,}014588$.

**Kiểm tra lại.** Thay $(1-p)^b$ bằng $e^{-bp}$, điều kiện đạo hàm bằng 0 là $p_Fe^{-bp_F}=p_Te^{-bp_T}$, cho $b=\ln64/(p_T-p_F)=4{,}1589/0{,}004032\approx1\,031$, gần $1\,030$. Phép ghép 1 024 hàm của Tình huống 06.2 cho $\Psi(1\,024)\approx0{,}0783885$, lớn hơn $\Psi(1\,030)$ chưa tới $5\cdot10^{-6}$.
:::

## Thực hành

Hai nhiệm vụ dưới đây chạy gói mã `materials/lec-06/code/` ([tải `code.zip`](materials/lec-06/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp `practice-README.md` liệt kê các tệp và các hàm, và `python3 check_practice.py` kiểm mọi con số của ghi chú. Tệp `chon_tham_so.py` chứa `duong_xac_suat`, `nguong_mot_nua`, `chon_so_dai` của Mục 3.2 và `xap_xi_nguong`, tính $(1/b)^{1/r}$; tệp `ba_ho.py` chứa `chu_ky_dau`, `uoc_luong_goc` của Mục 5.2 và `phap_tuyen_pm1(D)`, trả $2^D$ pháp tuyến có tọa độ $\pm1$. Các hàm của Mục 3.2 và `xap_xi_nguong` nhận $b$ trước $r$.

::: exercise Bài tập 06.30 (Đường xác suất và chọn số dải bằng mã; MMDS Bài 3.4.1 và 3.4.2, §3.4.4, tr.96)
Dùng ba cấu hình $(r,b)=(3,10)$, $(6,20)$, $(5,50)$ của Bài tập 06.15.

- (a) Dùng `duong_xac_suat` tính lại bảng của Bài tập 06.15, làm tròn sáu chữ số.
- (b) Dùng `nguong_mot_nua` và `xap_xi_nguong` tính lại hai cột $s_{1/2}$ và $(1/b)^{1/r}$ của Bài tập 06.16.
- (c) Với mỗi cấu hình, đặt $n=br$ và $t$ bằng xấp xỉ $(1/b)^{1/r}$ của cấu hình đó; chạy `chon_so_dai(n, t)` và giải thích kết quả bằng cách so sai lệch $\lvert s_{1/2}-t\rvert$ của cấu hình đã cho với sai lệch của cấu hình gần thứ hai.
:::

::: hint
Đề ghi cấu hình theo thứ tự $(r,b)$, còn các hàm nhận $(b,r)$. Câu (c): hàm `cac_cau_hinh(n)` của `chon_tham_so.py` liệt kê mọi cấu hình $(b,r)$ với $br=n$.
:::

::: solution
**Câu (a).**

```python
from chon_tham_so import duong_xac_suat

cac_s = [k / 10 for k in range(1, 10)]
for r, b in ((3, 10), (6, 20), (5, 50)):
    print(r, b, [round(P, 6) for P in duong_xac_suat(b, r, cac_s)])
```

Chương trình in

```text
3 10 [0.009955, 0.077181, 0.239449, 0.483871, 0.736924, 0.912267, 0.985015, 0.999234, 0.999998]
6 20 [2e-05, 0.001279, 0.014479, 0.078809, 0.270187, 0.615415, 0.918186, 0.997712, 1.0]
5 50 [0.0005, 0.015875, 0.11454, 0.402284, 0.795551, 0.982534, 0.999899, 1.0, 1.0]
```

khớp bảng của Bài tập 06.15 sau khi làm tròn; `1.0` là các giá trị lớn hơn $0{,}9999995$.

**Câu (b) và câu (c).** Một chương trình in cả hai phần.

```python
from chon_tham_so import nguong_mot_nua, xap_xi_nguong, chon_so_dai

for r, b in ((3, 10), (6, 20), (5, 50)):
    u, v = nguong_mot_nua(b, r), xap_xi_nguong(b, r)
    print(r, b, round(u, 6), round(v, 6), chon_so_dai(b * r, v))
```

Chương trình in

```text
3 10 0.406088 0.464159 (10, 3)
6 20 0.569353 0.606962 (20, 6)
5 50 0.424394 0.457305 (50, 5)
```

Cột thứ ba và thứ tư khớp hai cột $s_{1/2}$, $(1/b)^{1/r}$ của Bài tập 06.16, trả lời câu (b).

**Câu (c).** Cột cuối cho thấy `chon_so_dai` trả lại đúng cấu hình ban đầu trong cả ba trường hợp. Với $n=30$, cấu hình $(10,3)$ cách $t=0{,}4642$ một khoảng $0{,}0581$, cấu hình gần thứ hai là $(6,5)$ với $s_{1/2}=0{,}6420$, cách $0{,}1779$. Với $n=120$, $(20,6)$ cách $0{,}0376$, gần thứ hai là $(15,8)$ với $0{,}6790$, cách $0{,}0720$. Với $n=250$, $(50,5)$ cách $0{,}0329$, gần thứ hai là $(25,10)$ với $0{,}6977$, cách $0{,}2404$. Ở cả ba giá trị $n$, xấp xỉ nằm gần ngưỡng một nửa của chính cấu hình đó hơn ngưỡng một nửa của mọi cấu hình khác, nên CHỌN-SỐ-DẢI chọn lại cấu hình đã cho.

**Kiểm tra lại.** `duong_xac_suat(b, r, [nguong_mot_nua(b, r)])` trả $0{,}5$ với sai số dưới $10^{-12}$ cho cả ba cấu hình, đúng định nghĩa của ngưỡng một nửa.
:::

::: exercise Bài tập 06.31 (Chữ ký dấu với 16 pháp tuyến bằng mã; MMDS Bài 3.7.3, §3.7.6, tr.114)
Dùng ba véc-tơ $x=(2,3,4,5)$, $y=(-2,3,-4,5)$, $z=(2,-3,4,-5)$ của Bài tập 06.25.

- (a) Dùng `phap_tuyen_pm1(4)`, `chu_ky_dau` và `uoc_luong_goc` tính lại ba chữ ký dấu và ba góc ước lượng của Bài tập 06.25.
- (b) Viết một bản của `chu_ky_dau` với quy ước $\operatorname{sign}(0)=-1$, tính lại ba chữ ký và ba góc ước lượng, và giải thích vì sao số vị trí khác dấu của mỗi cặp không đổi.
:::

::: hint
`phap_tuyen_pm1(4)` liệt kê pháp tuyến theo đúng thứ tự các hàng trong bảng của Bài tập 06.25. Câu (b): các vị trí thay đổi chỉ là các vị trí có tích vô hướng bằng $0$.
:::

::: solution
**Câu (a).**

```python
import math
from ba_ho import phap_tuyen_pm1, chu_ky_dau, uoc_luong_goc

V = phap_tuyen_pm1(4)
x, y, z = (2, 3, 4, 5), (-2, 3, -4, 5), (2, -3, 4, -5)
sx, sy, sz = (chu_ky_dau(w, V) for w in (x, y, z))
for s in (sx, sy, sz):
    print(''.join('+' if bit > 0 else '-' for bit in s))
for a, e in ((sx, sy), (sx, sz), (sy, sz)):
    print(round(math.degrees(uoc_luong_goc(a, e)), 2))
```

Chương trình in ba chữ ký `+++-+-+-+++-+---`, `+-++--+-+-+++-+-`, `-+-+++-+-+--++-+` và ba góc `67.5`, `112.5`, `157.5`, khớp hai bảng của Bài tập 06.25.

**Câu (b).**

```python
def chu_ky_dau_am(w, V):
    """Chữ ký dấu với quy ước sign(0) = -1."""
    return [1 if sum(vi * wi for vi, wi in zip(v, w)) > 0 else -1 for v in V]

tx, ty, tz = (chu_ky_dau_am(w, V) for w in (x, y, z))
```

Ba chữ ký mới là `+++-+---+-+-+---`, `+-+---+-+-++--+-`, `-+--++-+-+---+-+`; mỗi chữ ký đổi đúng hai vị trí so với câu (a), và ba góc ước lượng vẫn là $67{,}5^\circ$, $112{,}5^\circ$, $157{,}5^\circ$.

Các tích bằng $0$ đi theo cặp pháp tuyến đối nhau. Tại $\pm(1,-1,-1,1)$, tích với $x$ bằng $0$ còn tích với $y$ là $4$ và $-4$, với $z$ là $-4$ và $4$: theo mọi quy ước, $x$ mang cùng một dấu ở hai vị trí, còn $y$ và $z$ mang hai dấu ngược nhau, nên ở hai vị trí này $x$ khác $y$ đúng một lần và khác $z$ đúng một lần. Tại $\pm(1,1,-1,-1)$, tích với $y$ và $z$ cùng bằng $0$, nên $y$, $z$ cùng dấu ở cả hai vị trí theo mọi quy ước, còn tích với $x$ là $-4$ và $4$, nên $x$ khác mỗi véc-tơ kia đúng một lần. Đổi quy ước chỉ đổi dấu ở các vị trí này, nên số vị trí khác dấu của mỗi cặp không đổi.

**Kiểm tra lại.** Đếm số vị trí đổi giữa `sx` và `tx`, `sy` và `ty`, `sz` và `tz` bằng `sum(a != e for a, e in zip(sx, tx))` cho $2$, $2$, $2$, đúng hai tích bằng $0$ của mỗi véc-tơ trong bảng của Bài tập 06.25.
:::

# Bài tập Bài 04 — PageRank theo chủ đề, liên kết rác và HITS

Các bài tập củng cố 04.6–04.11 dưới đây lấy từ bài tập Chương 5 của Leskovec, Rajaraman và Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020; viết tắt MMDS), kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 04.k là của [ghi chú Bài 04](material-viewer.html?doc=materials/lec-04/lecture-note.md&deck=lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html), nơi Bài tập 04.1–04.5 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 04.6, 04.7 và 04.8 là ba phần (a), (c), (b) của MMDS Bài 5.4.1 trên cùng một cụm thao túng; Bài tập 04.7 và 04.8 so kết quả với Bài tập 04.6. Hai nhiệm vụ ở mục Thực hành chạy gói mã `materials/lec-04/code/`: Bài tập 04.10 dùng kết quả của Bài tập 04.5 và 04.9, Bài tập 04.11 dùng kết quả của Bài tập 04.4. Bốn bài 04.6–04.9, tức MMDS Bài 5.4.1(a), 5.4.1(c), 5.4.1(b) và 5.5.2, là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 04](lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html). Bài tập xếp theo ba mức.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Tính PageRank theo một tập chủ đề (Mục 2) | 04.1 | 04.11 |
| 2. Ghép véc-tơ chủ đề cho một truy vấn (Mục 3) | 04.2 | — |
| 3. Tính điểm trang đích của cụm thao túng (Mục 4) | — | 04.6, 04.7, 04.8 |
| 4. Tính TrustRank và khối lượng rác (Mục 4, 5) | 04.3, 04.4 | 04.11 |
| 5. Chạy tay hai vòng HITS (Mục 6) | 04.5 | 04.9, 04.10 |
| 6. Chọn phương pháp theo đầu ra cần có (Tóm tắt chương) | câu hỏi ôn cuối chương (câu 1) | — |

## Mức nhận biết

::: exercise Bài tập 04.6 (Trang hỗ trợ chỉ trỏ tới chính nó; MMDS Bài 5.4.1(a), §5.4.6, tr.203–204)
Đồ thị web $G$ có $n$ trang và không có nút cụt; $0<\beta<1$ và $b=(1-\beta)/n$. $G$ chứa một cụm gồm một trang đích và $m\ge1$ trang hỗ trợ, với ba điều kiện:

- trang đích trỏ tới mọi trang hỗ trợ và không trỏ tới trang nào khác;
- mỗi trang hỗ trợ chỉ trỏ tới chính nó;
- mỗi trang hỗ trợ chỉ nhận liên kết từ trang đích và từ chính nó; mọi liên kết từ ngoài cụm vào cụm kết thúc ở trang đích.

Gọi $y$ là PageRank của trang đích, $p$ là PageRank của một trang hỗ trợ và $x=\sum_{j\in J}\beta r^*_j/d_j$ là đóng góp từ ngoài vào trang đích, với $J$ là tập các trang ngoài cụm trỏ tới trang đích.

- (a) Viết phương trình điểm cố định của $p$ và của $y$.
- (b) Giải ra $y$ và $p$ theo $x$, $m$, $n$, $\beta$.
- (c) So sánh hệ số của $x$ trong $y$ với hệ số khuếch đại $1/(1-\beta^2)$ của Hệ quả 04.13.
:::

![Biến thể (a) của MMDS Bài 5.4.1: trang đích trỏ tới m trang hỗ trợ; mỗi trang hỗ trợ H có một khuyên H → H và không có liên kết về trang đích.](img/lec-04/ho-tro-tu-khuyen.svg)

::: hint
Như trong chứng minh Mệnh đề 04.12, viết $r^*_i=\beta\sum_{j\to i}r^*_j/d_j+b$ tại một trang hỗ trợ rồi tại trang đích, sau khi liệt kê các trang trỏ tới mỗi trang và bậc ra của chúng.
:::

::: solution
**Câu (a).** $G$ không có nút cụt, nên mọi trang $i$ có $r^*_i=\beta\sum_{j\to i}r^*_j/d_j+b$. Một trang hỗ trợ được trỏ tới bởi trang đích, bậc ra $m$, và bởi chính nó, bậc ra 1:
$$
p=\frac{\beta y}m+\beta p+b .
$$
Trang đích được trỏ tới bởi các trang của $J$, với tổng đóng góp $x$, và không được trang hỗ trợ nào trỏ tới:
$$
y=x+b .
$$

**Câu (b).** Phương trình thứ hai đã cho $y=x+b$. Chuyển $\beta p$ của phương trình thứ nhất sang vế trái rồi chia cho $1-\beta>0$:
$$
\begin{aligned}
p&=\frac{\beta y/m+b}{1-\beta}\\
&=\frac{\beta(x+b)/m+b}{1-\beta} .
\end{aligned}
$$

**Câu (c).** Hệ số của $x$ trong $y$ là 1, so với $1/(1-\beta^2)$ của cụm dạng đơn giản, bằng $400/111\approx3{,}60$ khi $\beta=0{,}85$ (Ví dụ 04.8). Cụm không khuếch đại $x$, và vì $m$ không có mặt trong $y$, thêm trang hỗ trợ không tăng điểm của trang đích. Mỗi trang hỗ trợ là một bẫy liên kết (Định nghĩa 03.5): điểm vào trang chỉ rời đi qua bước dịch chuyển, nên $p$ có mẫu số $1-\beta$.

**Kiểm tra lại.** Trong đồ thị bảy trang (Ví dụ 04.2), thay hai liên kết $\mathrm P_1\to\mathrm Y$, $\mathrm P_2\to\mathrm Y$ bằng hai khuyên $\mathrm P_1\to\mathrm P_1$, $\mathrm P_2\to\mathrm P_2$; $n=7$, $m=2$, $\beta=4/5$, $b=1/35$. Không liên kết nào từ cụm tới A, B, C, D, nên bốn phương trình của bốn trang này giữ nguyên, $r^*_{\mathrm C}=19/203$ và $x=38/1015$. Công thức cho
$$
\begin{aligned}
y&=\tfrac{38}{1015}+\tfrac{29}{1015}=\tfrac{67}{1015}\approx0{,}066,\\
p&=5\big(\tfrac25\cdot\tfrac{67}{1015}+\tfrac1{35}\big)\\
&=5\cdot\tfrac{134+145}{5075}=\tfrac{279}{1015}\approx0{,}275,
\end{aligned}
$$
Tổng các điểm bằng 1: bốn trang A, B, C, D giữ PageRank của Ví dụ 04.2, tổng $\tfrac3{29}+3\cdot\tfrac{19}{203}=\tfrac{78}{203}=\tfrac{390}{1015}$, và $y+2p=\tfrac{67+558}{1015}=\tfrac{625}{1015}$. Cụm dạng đơn giản trên cùng đồ thị cho Y điểm $9/29\approx0{,}310$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 04.7 (Trang hỗ trợ trỏ tới chính nó và tới trang đích; MMDS Bài 5.4.1(c), §5.4.6, tr.203–204)
Đồ thị web $G$ có $n$ trang và không có nút cụt; $0<\beta<1$ và $b=(1-\beta)/n$. $G$ chứa một cụm gồm một trang đích và $m\ge1$ trang hỗ trợ, với ba điều kiện:

- trang đích trỏ tới mọi trang hỗ trợ và không trỏ tới trang nào khác;
- mỗi trang hỗ trợ trỏ tới đúng hai trang: chính nó và trang đích;
- mỗi trang hỗ trợ chỉ nhận liên kết từ trang đích và từ chính nó; mọi liên kết từ ngoài cụm vào cụm kết thúc ở trang đích.

Gọi $y$, $p$ là PageRank của trang đích và của một trang hỗ trợ, $x=\sum_{j\in J}\beta r^*_j/d_j$ là đóng góp từ ngoài vào trang đích.

- (a) Viết phương trình điểm cố định của $p$ và của $y$.
- (b) Giải ra $y$ theo $x$, $m$, $n$, $\beta$, viết thành tổng ba số hạng như Hệ quả 04.13.
- (c) Với $\beta=0{,}85$, so sánh hệ số của $x$ và hệ số của $m/n$ trong $y$ với hai hệ số tương ứng của cụm dạng đơn giản (Hệ quả 04.13) và của Bài tập 04.6.
:::

![Biến thể (c) của MMDS Bài 5.4.1: trang đích trỏ tới m trang hỗ trợ; mỗi trang hỗ trợ H có một khuyên H → H và một liên kết về trang đích.](img/lec-04/ho-tro-khuyen-va-dich.svg)

::: hint
Mỗi trang hỗ trợ có bậc ra 2, nên mỗi liên kết ra của nó mang $\beta p/2$. Giải $p$ theo $y$ từ phương trình của trang hỗ trợ trước.
:::

::: solution
**Câu (a).** $G$ không có nút cụt, nên mọi trang $i$ có $r^*_i=\beta\sum_{j\to i}r^*_j/d_j+b$. Một trang hỗ trợ nhận $\beta y/m$ từ trang đích và $\beta p/2$ từ khuyên của chính nó. Trang đích nhận $x$ từ các trang của $J$ và $\beta p/2$ từ mỗi trang trong $m$ trang hỗ trợ:
$$
\begin{gathered}
p=\frac{\beta y}m+\frac{\beta p}2+b,\\
y=x+\frac{\beta mp}2+b .
\end{gathered}
$$

**Câu (b).** Phương trình thứ nhất cho $(2-\beta)p=2\beta y/m+2b$, nên
$$
\frac{\beta mp}2=\frac{\beta^2y+\beta mb}{2-\beta} .
$$
Thế vào phương trình thứ hai và nhân hai vế với $2-\beta$:
$$
\begin{aligned}
(2-\beta)y&=(2-\beta)(x+b)\\
&\quad+\beta^2y+\beta mb .
\end{aligned}
$$
Ta có $2-\beta-\beta^2=(1-\beta)(2+\beta)>0$, nên
$$
y=\frac{(2-\beta)(x+b)+\beta mb}{(1-\beta)(2+\beta)} .
$$
Thay $b=(1-\beta)/n$ vào hai số hạng có $b$:
$$
\begin{aligned}
y&=\frac{2-\beta}{(1-\beta)(2+\beta)}\,x\\
&\quad+\frac{\beta}{2+\beta}\cdot\frac mn+\frac{2-\beta}{n(2+\beta)} .
\end{aligned}
$$
Ba số hạng ứng với ba nguồn điểm như Hệ quả 04.13: đóng góp từ ngoài được nhân lên, phần dịch chuyển vào $m$ trang hỗ trợ, phần dịch chuyển vào chính trang đích.

**Câu (c).** Với $\beta=0{,}85=17/20$, Hệ quả 04.13 cho hai hệ số $1/(1-\beta^2)$ và $\beta/(1+\beta)$, câu (b) cho $\tfrac{2-\beta}{(1-\beta)(2+\beta)}$ và $\beta/(2+\beta)$:

| Cụm | Hệ số của $x$ | Hệ số của $m/n$ |
|---|---|---|
| dạng đơn giản | $400/111\approx3{,}60$ | $17/37\approx0{,}46$ |
| khuyên, liên kết về trang đích | $460/171\approx2{,}69$ | $17/57\approx0{,}30$ |
| chỉ khuyên (Bài tập 04.6) | $1$ | $0$ |

Cụm vẫn khuếch đại $x$, nhưng ít hơn cụm dạng đơn giản: trong phương trình của trang đích, mỗi trang hỗ trợ góp $\beta p/2$ thay cho $\beta p$, vì nửa còn lại đi theo khuyên về chính nó. Bài tập 04.6 là trường hợp không trả gì về trang đích.

**Kiểm tra lại.** Trong đồ thị bảy trang, cho $\mathrm P_1$ trỏ tới $\mathrm P_1$, Y và $\mathrm P_2$ trỏ tới $\mathrm P_2$, Y; $n=7$, $m=2$, $\beta=4/5$. Như Bài tập 04.6, bốn trang A, B, C, D không nhận điểm từ cụm, nên $x=38/1015$. Với $\beta=4/5$, ba hệ số là $\tfrac{2-\beta}{(1-\beta)(2+\beta)}=\tfrac{6/5}{(1/5)(14/5)}=\tfrac{15}7$, $\tfrac{\beta}{2+\beta}=\tfrac27$ và $\tfrac{2-\beta}{2+\beta}=\tfrac37$, nên
$$
\begin{aligned}
y&=\tfrac{15}7\cdot\tfrac{38}{1015}+\tfrac27\cdot\tfrac27+\tfrac37\cdot\tfrac17\\
&=\tfrac{114}{1421}+\tfrac4{49}+\tfrac3{49}\\
&=\tfrac{114+203}{1421}=\tfrac{317}{1421}\approx0{,}223 .
\end{aligned}
$$

Phương trình thứ nhất cho $p=\tfrac56\big(\tfrac45\cdot\tfrac{317}{1421}+\tfrac2{35}\big)=\tfrac56\cdot\tfrac{1268+406}{7105}=\tfrac{279}{1421}\approx0{,}196$. Tổng các điểm bằng 1: A, B, C, D có tổng $\tfrac{78}{203}=\tfrac{546}{1421}$ như Bài tập 04.6, và $y+2p=\tfrac{317+558}{1421}=\tfrac{875}{1421}$.
:::

::: exercise Bài tập 04.8 (Trang hỗ trợ không có liên kết ra; MMDS Bài 5.4.1(b), §5.4.6, tr.203–204)
Đồ thị web $G$ có $n$ trang; $0<\beta<1$ và $b=(1-\beta)/n$. $G$ chứa một cụm gồm một trang đích và $m$ trang hỗ trợ, $1\le m<n$, với ba điều kiện:

- trang đích trỏ tới mọi trang hỗ trợ và không trỏ tới trang nào khác;
- trang hỗ trợ không trỏ tới trang nào;
- mỗi trang hỗ trợ chỉ nhận liên kết từ trang đích; mọi liên kết từ ngoài cụm vào cụm kết thúc ở trang đích.

Ngoài các trang hỗ trợ, $G$ không có nút cụt. PageRank $r^*$ là điểm cố định của $F(r)=\beta\bar Mr+(1-\beta)u$ (Định nghĩa 03.11, Mệnh đề 03.13(a)): điểm của nút cụt được chia đều cho $n$ trang. Gọi $y$, $p$ là PageRank của trang đích và của một trang hỗ trợ, $x=\sum_{j\in J}\beta r^*_j/d_j$ là đóng góp từ ngoài vào trang đích.

- (a) Viết phương trình điểm cố định của $p$ và của $y$.
- (b) Giải ra $y$ theo $x$, $m$, $n$, $\beta$.
- (c) Xác định giới hạn của hệ số của $x$ trong $y$ khi $n\to\infty$, rồi so sánh cụm này với cụm dạng đơn giản và với Bài tập 04.6, 04.7.
:::

![Biến thể (b) của MMDS Bài 5.4.1: một mũi tên nhãn x vào trang đích; trang đích trỏ tới các trang hỗ trợ; các trang hỗ trợ có viền nét đứt và nhãn không có liên kết ra.](img/lec-04/note-ho-tro-nut-cut.svg)

::: hint
Các trang hỗ trợ là các nút cụt duy nhất, nên tổng điểm trên nút cụt là $\delta=mp$, và mọi trang, kể cả trang đích, nhận thêm phần bù $\beta\delta/n=\beta mp/n$.
:::

::: solution
**Câu (a).** Theo Định nghĩa 03.10–03.11, mọi trang $i$ có $r^*_i=\beta\sum_{j\to i}r^*_j/d_j+\beta\delta/n+b$, với $\delta=mp$. Một trang hỗ trợ nhận $\beta y/m$ từ trang đích; trang đích nhận $x$ từ các trang của $J$ và không nhận gì theo liên kết từ trang hỗ trợ:
$$
\begin{gathered}
p=\frac{\beta y}m+\frac{\beta mp}n+b,\\
y=x+\frac{\beta mp}n+b .
\end{gathered}
$$

**Câu (b).** Phương trình thứ nhất cho $p\,(n-\beta m)/n=\beta y/m+b$, với $n-\beta m>0$ vì $m<n$. Nhân hai vế với $\beta mn/(n-\beta m)$:
$$
\frac{\beta mp}n=\frac{\beta^2y+\beta mb}{n-\beta m} .
$$
Thế vào phương trình thứ hai và nhân hai vế với $n-\beta m$:
$$
\begin{gathered}
(n-\beta m-\beta^2)\,y\\
=(x+b)(n-\beta m)+\beta mb .
\end{gathered}
$$
Vế phải có $b(n-\beta m)+\beta mb=bn=1-\beta$. Vì $n\ge m+1$, $n-\beta m-\beta^2\ge m(1-\beta)+(1-\beta^2)>0$, nên
$$
\begin{aligned}
y&=\frac{n-\beta m}{n-\beta m-\beta^2}\,x\\
&\quad+\frac{1-\beta}{n-\beta m-\beta^2} .
\end{aligned}
$$

**Câu (c).** Hệ số của $x$ bằng $1+\dfrac{\beta^2}{n-\beta m-\beta^2}$. Với $m\le n-1$, mẫu số $n-\beta m-\beta^2\ge(1-\beta)(n+\beta)$, nên hệ số này không quá $1+\dfrac{\beta^2}{(1-\beta)(n+\beta)}$ và tiến về 1 khi $n\to\infty$. Số hạng thứ hai không quá $\dfrac{1}{n+\beta}$, nhỏ hơn điểm trung bình $1/n$ của một trang. Vậy với $n$ lớn, $y\approx x$. Như ở Bài tập 04.6, cụm không khuếch đại đóng góp từ ngoài; hệ số gần 1 của $x$ nhỏ hơn cả $460/171\approx2{,}69$ của Bài tập 04.7 khi $\beta=0{,}85$. Phần điểm trang đích gửi tới các trang hỗ trợ dừng ở đó, rồi được chia đều cho cả $n$ trang, nên trang đích chỉ nhận lại phần $1/n$ của nó.

Với các số của Ví dụ 04.8, $\beta=0{,}85$, $n=10^9$, $m=10^6$: $n-\beta m-\beta^2=999\,149\,999{,}2775$, hệ số của $x$ là khoảng $1+7{,}2\cdot10^{-10}$ và số hạng thứ hai khoảng $1{,}5\cdot10^{-10}$, so với $400/111\approx3{,}60$ và $4{,}6\cdot10^{-4}$ của cụm dạng đơn giản.

**Kiểm tra lại.** Trong đồ thị bảy trang, bỏ hai liên kết $\mathrm P_1\to\mathrm Y$, $\mathrm P_2\to\mathrm Y$; $n=7$, $m=2$, $\beta=4/5$. Phần bù đi tới cả A, B, C, D, nên phải giải đủ bảy phương trình: $r^*_{\mathrm C}=\tfrac{475}{2843}$, $x=\tfrac45\cdot\tfrac12\cdot\tfrac{475}{2843}=\tfrac{190}{2843}$, $y=\tfrac{335}{2843}\approx0{,}118$, $p=\tfrac{279}{2843}$. Công thức của câu (b), với $n-\beta m=\tfrac{27}5$ và $n-\beta m-\beta^2=\tfrac{119}{25}$, cho
$$
\begin{aligned}
y&=\Big(\tfrac{27}5\cdot\tfrac{190}{2843}+\tfrac15\Big)\cdot\tfrac{25}{119}\\
&=\tfrac{5130+2843}{14215}\cdot\tfrac{25}{119}=\tfrac{335}{2843} .
\end{aligned}
$$
Phương trình thứ nhất cũng đúng: $\tfrac25\cdot\tfrac{335}{2843}+\tfrac{8}{35}\cdot\tfrac{279}{2843}+\tfrac1{35}=\tfrac{4690+2232+2843}{99505}=\tfrac{279}{2843}$.
:::

## Mức vận dụng

::: exercise Bài tập 04.9 (HITS trên chuỗi có khuyên; MMDS Bài 5.5.2, §5.5.3, tr.208; Hình 5.9, tr.189)
Đồ thị là một chuỗi $n\ge1$ trang $1,\dots,n$: khuyên $1\to1$ và các liên kết $i\to i+1$ với $1\le i<n$; trang $n$ không có liên kết ra khi $n\ge2$.

- (a) Lập $LL^{\mathsf T}$ với $n\ge2$.
- (b) Tính $h^t$ và $a^t$ của Thuật toán 04.24 theo $t$ và $n$.
- (c) Tìm hai giới hạn $h^*$, $a^*$, kể cả hai trường hợp $n=1$ và $n=2$, rồi đối chiếu với Định lý 04.28.
:::

![Chuỗi có khuyên tại trang 1: liên kết 1 → 1 và các liên kết i → i + 1; dấu chấm lửng thay các trang giữa; trang n không có liên kết ra.](img/lec-04/chuoi-co-khuyen.svg)

::: hint
Chạy một vòng từ $h^0=\mathbf 1$, đoán dạng của $h^t$ rồi chứng minh bằng quy nạp theo $t$. Ở câu (a), hai hàng khác nhau của $L$ có số 1 ở các cột khác nhau.
:::

::: solution
**Câu (a).** Với $n\ge2$, hàng 1 của $L$ có số 1 ở cột 1 và cột 2; hàng $i$, $2\le i\le n-1$, có một số 1 ở cột $i+1$; hàng $n$ toàn 0. Phần tử $(i,k)$ của $LL^{\mathsf T}$ là số trang mà cả $i$ và $k$ cùng trỏ tới, và hai hàng khác nhau không có cột chung chứa số 1, nên
$$
LL^{\mathsf T}=\mathrm{diag}(2,\underbrace{1,\ldots,1}_{n-2},0).
$$

**Câu (b).** Xét $n\ge3$. *Vòng 1.* Mỗi trang có đúng một liên kết vào: trang 1 từ khuyên, trang $i+1$ từ trang $i$. Do đó $L^{\mathsf T}\mathbf 1=\mathbf 1$ và $a^1=\mathbf 1$. Điểm trung tâm chưa chuẩn hóa là số liên kết ra, $(2,1,\ldots,1,0)$; chia cho 2 được $h^1=(1,1/2,\ldots,1/2,0)$.

*Quy nạp.* Giả sử $h^t=(1,2^{-t},\ldots,2^{-t},0)$ với $t\ge1$, trong đó các trang $2,\dots,n-1$ có điểm $2^{-t}$.

- Lượt uy tín: trang 1 và trang 2 cùng nhận $h^t_1=1$ từ trang 1; trang $i\ge3$ nhận $h^t_{i-1}=2^{-t}$. Phần tử lớn nhất là 1, nên $a^{t+1}=(1,1,2^{-t},\ldots,2^{-t})$.
- Lượt trung tâm: trang 1 cộng điểm uy tín của trang 1 và trang 2, được 2; trang $i$, $2\le i\le n-1$, nhận $a^{t+1}_{i+1}=2^{-t}$; trang $n$ được 0. Chia cho 2 được $h^{t+1}=(1,2^{-(t+1)},\ldots,2^{-(t+1)},0)$.

Vậy với mọi $t\ge1$,
$$
\begin{aligned}
h^t&=(1,\underbrace{2^{-t},\ldots,2^{-t}}_{n-2},0),\\
a^t&=(1,1,\underbrace{2^{-(t-1)},\ldots,2^{-(t-1)}}_{n-2}).
\end{aligned}
$$
Với $t=1$, công thức của $a^t$ cho $\mathbf 1$, đúng vòng 1.

**Câu (c).** Khi $t\to\infty$, $2^{-t}\to0$, nên với $n\ge3$
$$
\begin{gathered}
h^*=(1,0,\ldots,0),\\
a^*=(1,1,0,\ldots,0).
\end{gathered}
$$
Với $n=2$, không có trang giữa: $L=\begin{pmatrix}1&1\\0&0\end{pmatrix}$, $a^t=(1,1)$ và $h^t=(1,0)$ từ vòng 1. Với $n=1$, khuyên $1\to1$ là liên kết duy nhất, $L=(1)$ và $h^t=a^t=(1)$ ở mọi vòng; Mệnh đề 04.26 áp dụng được vì $\ell=1$.

*Đối chiếu.* Với $n\ge2$, câu (a) cho $\lambda_1=2$ là trị riêng đơn, với véc-tơ riêng $\psi_1=e_1$, véc-tơ đơn vị của trang 1. Định lý 04.28 cho $h^*=N(\psi_1)=(1,0,\ldots,0)$ và $a^*=N(L^{\mathsf T}e_1)=N(1,1,0,\ldots,0)$, vì $L^{\mathsf T}e_1$ là hàng 1 của $L$. Trang 1 là trang trung tâm duy nhất vì chỉ nó trỏ tới hai trang; trang 1 và trang 2 là hai trang uy tín vì cùng được trang 1 trỏ tới.

**Kiểm tra lại.** Với $n=4$, ba vòng đầu cho $h=(1,\tfrac12,\tfrac12,0)$, $(1,\tfrac14,\tfrac14,0)$, $(1,\tfrac18,\tfrac18,0)$ và $a=(1,1,1,1)$, $(1,1,\tfrac12,\tfrac12)$, $(1,1,\tfrac14,\tfrac14)$, đúng công thức với $t=1,2,3$. Khi $n\ge3$, $\lambda_2=1$, và các thành phần giữa của $h^t$ bằng $(\lambda_2/\lambda_1)^t=2^{-t}$, đúng thừa số của các số hạng $i\ge2$ trong chứng minh Định lý 04.28.
:::

## Thực hành

Các nhiệm vụ dưới đây chạy gói mã `materials/lec-04/code/` ([tải `code.zip`](materials/lec-04/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp `practice-README.md` liệt kê các tệp và các hàm. Mỗi hàm đồ thị của `do_thi.py` trả một từ điển trang → danh sách đích. Hàm `in_diem(r, chu_so)` của `ham_bai_03.py` in một véc-tơ điểm.

::: exercise Bài tập 04.10 (Viết lượt trung tâm và chạy HITS; MMDS Bài 5.5.1 và 5.5.2, §5.5.3, tr.208)
Hai đồ thị của nhiệm vụ:

- `do_thi_bon_trang()`: đồ thị bốn trang, $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm A$; $\mathrm D\to\mathrm B,\mathrm C$;
- `chuoi_co_khuyen(n)`: chuỗi $n$ trang $1,\dots,n$ với khuyên $1\to1$ và các liên kết $i\to i+1$, $1\le i<n$.

- (a) Viết thân hàm `luot_trung_tam(G, a)` trong `hits_sinh_vien.py` theo LƯỢT-TRUNG-TÂM của Thuật toán 04.24, rồi chạy `python3 check_practice.py --sinh-vien`. Ghi số vòng chương trình in cho đồ thị bốn trang với $\tau=10^{-3}$.
- (b) Gọi `hits(G, 1e-3, 100, 1.0)` của `hits.py` trên đồ thị bốn trang. So sánh $h$, $a$ trả về với giới hạn $h^*$, $a^*$ của Bài tập 04.5.
- (c) Gọi `hits(chuoi_co_khuyen(n), 1e-3, 100, 1.0)` với $n=1,\dots,5$. Giải thích số vòng và các thành phần giữa của $h$, $a$ bằng công thức của Bài tập 04.9.
:::

::: hint
LƯỢT-TRUNG-TÂM duyệt danh sách đích của mỗi trang, như `luot_uy_tin`, nhưng cộng về nguồn. Ở câu (c), tính $\Delta_t=\max_i\lvert h^{t+1}_i-h^t_i\rvert$ từ công thức của $h^t$.
:::

::: solution
**Câu (a).** Mỗi trang $i$ cộng điểm uy tín của các đích của nó; trang không có liên kết ra được tổng rỗng, bằng 0:

```python
def luot_trung_tam(G, a):
    return {i: sum(a[j] for j in dich) for i, dich in G.items()}
```

Hàm trả một từ điển mới và không sửa `G`, `a`. Chương trình in `luot_trung_tam đạt; HITS trên đồ thị bốn trang dừng sau 10 vòng với tau = 0.001`.

**Câu (b).**

```python
from do_thi import do_thi_bon_trang
from hits import hits
from ham_bai_03 import in_diem

h, a, so_vong = hits(do_thi_bon_trang(), 1e-3, 100, 1.0)
print(so_vong, in_diem(h, 4), in_diem(a, 4))
```

Chương trình in 10 vòng, `A=1.0000, B=0.3928, C=0.1033, D=0.7105` và `A=0.2907, B=1.0000, C=1.0000, D=0.8148`. So với $h^*\approx(1;\,0{,}3919;\,0{,}1028;\,0{,}7108)$ và $a^*\approx(0{,}2892;\,1;\,1;\,0{,}8136)$ của Bài tập 04.5, các hiệu lớn nhất ở $h_{\mathrm B}$ và $a_{\mathrm A}$. Để trừ đúng, in năm chữ số bằng `in_diem(h, 5)`, `in_diem(a, 5)`, và tính lại hai thành phần giới hạn với năm chữ số theo các công thức của Bài tập 04.5 với $\lambda_1\approx4{,}8136$:

| | Chạy | Giới hạn | Hiệu |
|---|---|---|---|
| $h_{\mathrm B}$ | $0{,}39275$ | $0{,}39194$ | $0{,}00081$ |
| $a_{\mathrm A}$ | $0{,}29074$ | $0{,}28917$ | $0{,}00157$ |

Hiệu ở $a$ lớn hơn $\tau=10^{-3}$, vì với HITS, $\Delta\le\tau$ không cho cận sai số (đoạn sau Mệnh đề 04.29).

**Câu (c).**

```python
from do_thi import chuoi_co_khuyen

for n in range(1, 6):
    h, a, so_vong = hits(chuoi_co_khuyen(n), 1e-3, 100, 1.0)
    print(n, so_vong, in_diem(h, 4), in_diem(a, 4))
```

Chương trình in:

- $n=1$: 1 vòng, $h=a=(1)$. Ta có $h^1=h^0=(1)$, nên $\Delta_0=0$.
- $n=2$: 2 vòng, $h=(1;\,0)$, $a=(1;\,1)$. $h^1=(1,0)$ cho $\Delta_0=1$ ở trang 2; $h^2=h^1$ cho $\Delta_1=0$.
- $n=3,4,5$: 10 vòng; $h$ bằng 1 ở trang 1, $0{,}0010$ ở các trang giữa, 0 ở trang $n$; $a$ bằng 1 ở trang 1, 2 và $0{,}0020$ ở các trang còn lại. $\Delta_0=1$ ở trang $n$. Với $t\ge1$, theo Bài tập 04.9, các trang giữa đổi từ $2^{-t}$ sang $2^{-(t+1)}$, nên $\Delta_t=2^{-(t+1)}$. $\Delta_8=2^{-9}\approx0{,}00195>\tau$ và $\Delta_9=2^{-10}\approx0{,}00098\le\tau$, nên hàm trả $h^{10}$, $a^{10}$: các trang giữa có $h=2^{-10}\approx0{,}0010$ và $a=2^{-9}\approx0{,}0020$, đúng công thức của Bài tập 04.9 với $t=10$.

**Kiểm tra lại.** Với số học chính xác, `hits(do_thi_bon_trang(), 0, 2)` trả $h=(1,8/15,1/5,2/3)$ và $a=(3/5,1,1,1)$, đúng vòng 2 tính tay của Bài tập 04.5; `hits(chuoi_co_khuyen(4), 0, 3)` trả $h=(1,1/8,1/8,0)$ và $a=(1,1,1/4,1/4)$, đúng công thức của Bài tập 04.9 với $t=3$.
:::

::: exercise Bài tập 04.11 (Khối lượng rác bằng gói mã; câu (a): MMDS Bài 5.4.2, §5.4.6, tr.204; câu (b), (c): nhiệm vụ chạy mã trên đồ thị bảy trang của ghi chú)
Hai đồ thị của nhiệm vụ:

- `do_thi_bon_trang()`: đồ thị bốn trang, $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm A$; $\mathrm D\to\mathrm B,\mathrm C$;
- `do_thi_bay_trang()`: đồ thị bảy trang, tức đồ thị bốn trang thêm ba trang Y, $\mathrm P_1$, $\mathrm P_2$ và các liên kết $\mathrm C\to\mathrm Y$ (liên kết bình luận), $\mathrm Y\to\mathrm P_1,\mathrm P_2$, $\mathrm P_1\to\mathrm Y$, $\mathrm P_2\to\mathrm Y$.

Dùng `khoi_luong_rac(G, T, beta, tau, K, mot)` của `lien_ket_rac.py`, với $\beta=0{,}8$, $\tau=10^{-12}$, $K=1000$ và kiểu số thực (`mot=1.0`).

- (a) Tính khối lượng rác trên đồ thị bốn trang với tập tin cậy $T=\{\mathrm B\}$, rồi so với Bài tập 04.4.
- (b) Tính khối lượng rác trên đồ thị bảy trang với $T=\{\mathrm B,\mathrm D\}$ và với $T=\{\mathrm C\}$. Xếp các trang theo khối lượng rác giảm dần trong mỗi trường hợp.
- (c) Giải thích sự khác nhau giữa hai thứ tự của câu (b) bằng giả thiết cách ly gần đúng (Mục 4.2) và Mệnh đề 04.17.
:::

::: hint
Trang C của đồ thị bảy trang có liên kết bình luận $\mathrm C\to\mathrm Y$. Ở câu (c), tính đóng góp $x_\rho=\beta\rho_{\mathrm C}/2$ vào trang đích Y với mỗi tập tin cậy.
:::

::: solution
**Câu (a).**

```python
from do_thi import do_thi_bon_trang, do_thi_bay_trang
from lien_ket_rac import khoi_luong_rac
from ham_bai_03 import in_diem

s = khoi_luong_rac(do_thi_bon_trang(), {"B"}, 0.8, 1e-12, 1000, 1.0)
print(in_diem(s, 3))
```

Chương trình in `A=0.162, B=-0.582, C=0.302, D=0.050`, đúng $s=(17/105,-387/665,201/665,33/665)$ của Bài tập 04.4 tới ba chữ số; hiệu lớn nhất với các phân số đó cỡ $2\cdot10^{-13}$.

**Câu (b).**

```python
G = do_thi_bay_trang()
for T in ({"B", "D"}, {"C"}):
    s = khoi_luong_rac(G, T, 0.8, 1e-12, 1000, 1.0)
    print(sorted(G, key=lambda i: -s[i]), in_diem(s, 2))
```

| Trang | $s$ với $T=\{\mathrm B,\mathrm D\}$ | $s$ với $T=\{\mathrm C\}$ |
|---|---|---|
| A | $-0{,}40$ | $-0{,}20$ |
| B, D | $-1{,}47$ | $0{,}41$ |
| C | $-0{,}40$ | $-1{,}73$ |
| Y | $0{,}53$ | $0{,}09$ |
| $\mathrm P_1$, $\mathrm P_2$ | $0{,}62$ | $0{,}26$ |

Theo khối lượng rác giảm dần:

- $T=\{\mathrm B,\mathrm D\}$: $\mathrm P_1=\mathrm P_2$, Y, A = C, B = D;
- $T=\{\mathrm C\}$: B = D, $\mathrm P_1=\mathrm P_2$, Y, A, C.

**Câu (c).** Với $T=\{\mathrm B,\mathrm D\}$, không trang tin cậy nào trỏ thẳng tới cụm; tin cậy tới Y qua liên kết bình luận của C, trang ngoài $T$. Giả thiết cách ly gần đúng thỏa, $x_\rho=\tfrac45\cdot\tfrac12\cdot\tfrac{19}{145}=\tfrac{38}{725}$, và Mệnh đề 04.17 cho $y_\rho=\tfrac{38}{725}\cdot\tfrac{25}9=\tfrac{38}{261}$, nhỏ hơn PageRank $9/29$ của Y. Ba trang của cụm có $s>0$ và đứng đầu.

Với $T=\{\mathrm C\}$, trang tin cậy C trỏ thẳng tới Y: giả thiết bị vi phạm. C có bậc ra 2, nên một nửa phần tin cậy C chuyển theo liên kết đi vào cụm, $x_\rho=\tfrac45\cdot\tfrac12\cdot\tfrac{37}{145}=\tfrac{74}{725}$. Cụm nhân phần này lên $25/9$ lần, $y_\rho=\tfrac{74}{261}\approx0{,}284$, gần PageRank $0{,}310$ của Y, nên $s_{\mathrm Y}=7/81\approx0{,}09$. Tin cậy vào B và D chỉ đi qua A, nên $\rho_{\mathrm B}=\rho_{\mathrm D}=8/145\approx0{,}055$, nhỏ hơn PageRank $19/203\approx0{,}094$, và hai trang tốt này đứng đầu thứ tự nghi vấn. Đó là Tình huống 04.3.

**Kiểm tra lại.** Với $T=\{\mathrm C\}$, tổng có trọng số của Mệnh đề 04.21 bằng 0:
$$
\begin{aligned}
\textstyle\sum_ir^*_is_i&=-\tfrac3{145}+\tfrac{78}{1015}\\
&\quad-\tfrac{164}{1015}+\tfrac7{261}\\
&\quad+\tfrac{718}{9135}\\
&=\tfrac{1665-1665}{9135}=0 .
\end{aligned}
$$
Trên mẫu số chung $9135$, các số hạng dương có tử $702+245+718=1665$, các số hạng âm có tử $189+1476=1665$.
:::

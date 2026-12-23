# Bài tập Bài 09 — Dòng dữ liệu: đếm, mômen và cửa sổ

Các bài tập củng cố 09.7–09.21 dưới đây có gợi ý và lời giải. Bài tập 09.7–09.16 lấy từ bài tập của hai giáo trình *Mining of Massive Datasets* của Leskovec, Rajaraman và Ullman (viết tắt MMDS) và *Foundations of Data Science* của Blum, Hopcroft và Kannan (viết tắt BHK). Năm nhiệm vụ 09.17–09.21 ở mục Thực hành chạy gói mã `materials/lec-09/code/` trên dữ kiện của các bài sách đó và của các ví dụ trong ghi chú. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 09.k là của [ghi chú Bài 09](material-viewer.html?doc=materials/lec-09/lecture-note.md&deck=lecture-09-dong-du-lieu-dem-momen-va-cua-so.html), nơi Bài tập 09.1–09.6 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 09.9 và 09.10 dùng dòng của Bài tập 09.7, và 09.10 dùng các bộ đếm của 09.9; Bài tập 09.14 dùng bảng của Bài tập 09.8; Bài tập 09.12 bắt đầu từ trạng thái cuối của Ví dụ 09.11. Các nhiệm vụ thực hành kiểm lại bằng máy các bài trước: 09.17 kiểm Bài tập 09.8 và 09.14; 09.18 kiểm 09.16; 09.19 kiểm 09.9 và 09.10; 09.21 kiểm 09.11 và 09.12; nhiệm vụ 09.20 chạy Count-Min với các hàm hằng. Sáu bài 09.7, 09.8, 09.9, 09.11, 09.12 và 09.15 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 09](lecture-09-dong-du-lieu-dem-momen-va-cua-so.html). Bài tập 09.7–09.16 xếp theo ba mức; 09.17–09.21 ở mục Thực hành.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Đặc tả hai bài toán đếm trên dòng và chọn thuật toán theo đại lượng cần đếm (Mục 1, Tóm tắt chương) | 09.1 | 09.7, 09.15 |
| 2. Chạy thuật toán Flajolet–Martin và chứng minh cận sai số của nó, kể cả khi gộp nhiều hàm băm (Mục 2, 3.1) | 09.2, 09.3 | 09.8, 09.14, 09.16, 09.17, 09.18 |
| 3. Chạy biến AMS và chứng minh nó ước lượng không chệch mômen bậc hai (Mục 3.2) | — | 09.9, 09.10, 09.19 |
| 4. Chọn tham số của phác thảo Count-Min và chứng minh bảo đảm sai số của nó (Mục 3.3) | 09.4 | 09.20 |
| 5. Duy trì biểu diễn DGIM và chứng minh bộ nhớ $O(\log^2N)$ bit, sai số tương đối 50% (Mục 4) | 09.5 | 09.11, 09.12, 09.13, 09.21 |
| 6. Cập nhật cửa sổ suy giảm mũ và chặn số điểm của thuật toán phần tử phổ biến (Mục 5) | 09.6 | — |

## Mức nhận biết

::: exercise Bài tập 09.7 (Số bất ngờ và mômen bậc ba; MMDS, §4.5.6, bài 4.5.1)
Cho dòng $3,1,4,1,3,4,2,1,2$.

- (a) Tính số bất ngờ $F_2$ của dòng.
- (b) Tính mômen bậc ba $F_3$ của dòng.
:::

::: hint
Lập bảng tần suất $f_u$ của bốn phần tử.
:::

::: solution
**Câu (a).** Các phần tử 1, 2, 3, 4 lần lượt nằm ở các vị trí $\{2,4,8\}$, $\{7,9\}$, $\{1,5\}$, $\{3,6\}$. Do đó $f_1=3$, $f_2=f_3=f_4=2$ và theo Định nghĩa 09.1,
$$
\begin{aligned}F_2&=3^2+3\cdot2^2\\&=9+12=21 .\end{aligned}
$$

**Câu (b).**
$$
\begin{aligned}F_3&=3^3+3\cdot2^3\\&=27+24=51 .\end{aligned}
$$

**Kiểm tra lại.** $F_2$ đếm các cặp có thứ tự $(i,i')$ với $x_i=x_{i'}$: có 9 cặp với $i=i'$, và các cặp $i\ne i'$ gồm $2\binom32=6$ cặp của phần tử 1 cùng $2\binom22=2$ cặp của mỗi phần tử còn lại, tổng $9+6+3\cdot2=21$. Tương tự, $f^3=f+6\binom f2+6\binom f3$ đếm các bộ ba vị trí có thứ tự mang cùng phần tử theo số vị trí khác nhau trong bộ, nên $F_3=9+6\cdot6+6\cdot1=51$, với $\sum_u\binom{f_u}2=3+1+1+1=6$ và $\sum_u\binom{f_u}3=1$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 09.8 (Độ dài đuôi dưới ba hàm băm; MMDS, §4.4.5, bài 4.4.1)
Dòng gồm các số nguyên $3,1,4,1,5,9,2,6,5$. Các hàm băm có dạng $h(x)=\alpha x+\beta\bmod32$, và kết quả được coi là một số nhị phân 5 bit. Xác định độ dài đuôi của mỗi phần tử và ước lượng $2^R$ của số phần tử phân biệt khi hàm băm là

- (a) $h(x)=2x+1\bmod32$;
- (b) $h(x)=3x+7\bmod32$;
- (c) $h(x)=4x\bmod32$.
:::

::: hint
Phần tử lặp có cùng giá trị băm, nên chỉ cần tính trên bảy phần tử phân biệt.
:::

::: solution
Dòng có 7 phần tử phân biệt $1,2,3,4,5,6,9$. Mỗi ô của bảng ghi giá trị băm 5 bit của một phần tử phân biệt, rồi sau dấu · là độ dài đuôi $\rho$ của nó (Định nghĩa 09.6).

| $x$ | (a) | (b) | (c) |
|---:|---|---|---|
| 1 | 00011 · 0 | 01010 · 1 | 00100 · 2 |
| 2 | 00101 · 0 | 01101 · 0 | 01000 · 3 |
| 3 | 00111 · 0 | 10000 · 4 | 01100 · 2 |
| 4 | 01001 · 0 | 10011 · 0 | 10000 · 4 |
| 5 | 01011 · 0 | 10110 · 1 | 10100 · 2 |
| 6 | 01101 · 0 | 11001 · 0 | 11000 · 3 |
| 9 | 10011 · 0 | 00010 · 1 | 00100 · 2 |

**Câu (a).** $R=0$ nên ước lượng là $2^0=1.$

**Câu (b).** $R=4$, đạt ở phần tử 3, nên ước lượng là $2^4=16.$

**Câu (c).** $R=4$, đạt ở phần tử 4, nên ước lượng là $2^4=16.$

**Kiểm tra lại.** Ở (a), $2x+1$ luôn lẻ nên mọi đuôi bằng 0. Ở (b), đuôi bằng 5 chỉ khi $3x+7\equiv0\pmod{32}$, tức $x\equiv19\pmod{32}$ vì $3\cdot11=33\equiv1$; không phần tử nào của dòng thỏa, nên $R\le4$, và $3\cdot3+7=16=10000_2$ cho $R=4$. Ở (c), đuôi bằng 5 chỉ khi $8\mid x$, không phần tử nào thỏa, và $4\cdot4=16$ cho $R=4$.
:::

::: exercise Bài tập 09.9 (Giá trị các biến AMS; MMDS, §4.5.6, bài 4.5.3)
Thuật toán AMS ước lượng số bất ngờ của dòng $3,1,4,1,3,4,2,1,2$ của Bài tập 09.7, độ dài $r=9$, với một biến mở ở mỗi vị trí $i=1,\ldots,9$.

- (a) Xác định bộ đếm của biến mở ở vị trí $i$ khi dòng kết thúc.
- (b) Tính ước lượng $9(2v-1)$ của từng biến và trung bình của chín ước lượng.
:::

::: hint
Bộ đếm đếm cả vị trí mở biến.
:::

::: solution
**Câu (a).** Biến mở ở vị trí $i$ có bộ đếm $v_i$, số lần $x_i$ xuất hiện trong $x_i,\ldots,x_9$ (Định nghĩa 09.17).

| $i$ | $x_i$ | các vị trí $i'\ge i$ mang $x_i$ | $v_i$ |
|---:|---:|---|---:|
| 1 | 3 | 1, 5 | 2 |
| 2 | 1 | 2, 4, 8 | 3 |
| 3 | 4 | 3, 6 | 2 |
| 4 | 1 | 4, 8 | 2 |
| 5 | 3 | 5 | 1 |
| 6 | 4 | 6 | 1 |
| 7 | 2 | 7, 9 | 2 |
| 8 | 1 | 8 | 1 |
| 9 | 2 | 9 | 1 |

**Câu (b).** Với $v=1,2,3$, ước lượng $9(2v-1)$ bằng $9,27,45$. Các ước lượng theo vị trí là $27,45,27,27,9,9,27,9,9$, tổng 189, trung bình $189/9=21$. Trung bình trên mọi vị trí là kỳ vọng của $X$ khi $I$ đều trên $\{1,\ldots,9\}$, nên đúng bằng $F_2=21$ của Bài tập 09.7 theo Định lý 09.19.

**Kiểm tra lại.** Các vị trí của phần tử $u$ có bộ đếm $f_u,f_u-1,\ldots,1$, nên $\sum_iv_i=\sum_uf_u(f_u+1)/2=6+3+3+3=15$, khớp tổng cột $v_i$ của bảng: $2+3+2+2+1+1+2+1+1=15$.
:::

::: exercise Bài tập 09.10 (Mômen bậc ba từ các biến AMS; MMDS, §4.5.6, bài 4.5.4)
Lặp lại Bài tập 09.9 khi các biến dùng để ước lượng mômen bậc ba của dòng $3,1,4,1,3,4,2,1,2$.

- (a) Xác định phần tử và bộ đếm của mỗi biến khi dòng kết thúc.
- (b) Tính ước lượng mômen bậc ba của từng biến.
- (c) So trung bình các ước lượng với $F_3$ của dòng.
:::

::: hint
(a) Thuật toán 09.18 cập nhật bộ đếm như nhau, dù biến dùng cho mômen bậc nào.
:::

::: solution
**Câu (a).** Biến mở ở vị trí $i$ giữ phần tử $x_i$ và bộ đếm $v_i$, như bảng của Bài tập 09.9: các bộ đếm theo vị trí là $2,3,2,2,1,1,2,1,1$.

**Câu (b).** Theo Hệ quả 09.20 với $p=3$, ước lượng là $9\bigl(v^3-(v-1)^3\bigr)=9(3v^2-3v+1)$:

- $v=1$: $9\cdot1=9$;
- $v=2$: $9\cdot7=63$;
- $v=3$: $9\cdot19=171$.

Các ước lượng theo vị trí là $63,171,63,63,9,9,63,9,9$.

**Câu (c).** Tổng là 459, trung bình $459/9=51$, bằng $F_3=51$ của Bài tập 09.7: khi $I$ đều trên chín vị trí, trung bình các ước lượng là kỳ vọng mà Hệ quả 09.20 cho bằng $F_3$.

**Kiểm tra lại.** Phần tử 1 ở vị trí 2, 4, 8 có bộ đếm $3,2,1$ và góp $171+63+9=243=9\cdot3^3$; mỗi phần tử còn lại góp $63+9=72=9\cdot2^3$. Tổng $243+3\cdot72=459$.
:::

::: exercise Bài tập 09.11 (Hai truy vấn trên trạng thái của Ví dụ 09.10; MMDS, §4.6.8, bài 4.6.1)
Cửa sổ như ở Ví dụ 09.10: các thùng (cỡ, mốc phải) từ cũ sang mới là $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$; hai mươi lăm bit cuối, từ vị trí $r-24$ tới $r$, là `1011011000101110110010110`.

- (a) Ước lượng số bit 1 trong $k=5$ vị trí cuối.
- (b) Ước lượng số bit 1 trong $k=15$ vị trí cuối.

Với mỗi câu, tính sai lệch của ước lượng so với giá trị đúng.
:::

::: hint
Giá trị đúng đếm trực tiếp trên hai mươi lăm bit; ước lượng chỉ dùng các thùng.
:::

::: solution
**Câu (a).** Các vị trí $r-4,\ldots,r$ là `10110`, nên $y_5=3$. *Tìm thùng biên:* các thùng có mốc phải $\ge r-4$ là $(2,r-4)$, $(1,r-2)$, $(1,r-1)$, nên $b^*=(2,r-4)$. *Cộng thùng:* $T=1+1=2$ và $\widehat y_5=2+2/2=3$. Ước lượng đúng, sai lệch 0.

**Câu (b).** Các vị trí $r-14,\ldots,r$ là `101110110010110`, có 9 bit 1, ở $r-14$, $r-12$, $r-11$, $r-10$, $r-8$, $r-7$, $r-4$, $r-2$, $r-1$, nên $y_{15}=9$. *Tìm thùng biên:* $b^*=(4,r-14)$, và trong thùng này chỉ bit 1 ở mốc phải nằm trong hậu tố. *Cộng thùng:* $T=4+2+1+1=8$ và $\widehat y_{15}=8+4/2=10$. Ước lượng thừa 1, sai số tương đối $1/9\approx11\%$.

**Kiểm tra lại.** Theo Định lý 09.34, ước lượng nằm trong $[y_k/2,\ 3y_k/2]$: $3\in[1{,}5;\ 4{,}5]$ và $10\in[4{,}5;\ 13{,}5]$. Tách hậu tố thành các thùng mới hơn $b^*$ và phần của $b^*$ trong hậu tố cho $y_5=2+1$ và $y_{15}=8+1$, khớp số đếm trực tiếp.
:::

::: exercise Bài tập 09.12 (Ba bit 1 sau Ví dụ 09.11; MMDS, §4.6.8, bài 4.6.3)
Ba bit 1 nữa đi vào cửa sổ có trạng thái sau cập nhật của Ví dụ 09.11. Gọi $r$ là vị trí hiện tại; các thùng (cỡ, mốc phải) từ cũ sang mới là $(8,r-23)$, $(4,r-15)$, $(4,r-9)$, $(2,r-5)$, $(2,r-2)$, $(1,r)$. Không bit 1 nào của các thùng này rời cửa sổ. Ngoài $(8,r-23)$, cửa sổ có thể còn thùng cỡ 8 cũ hơn.

- (a) Mô tả các thùng sau mỗi bit 1 mới khi $(8,r-23)$ là thùng cỡ 8 duy nhất.
- (b) Mô tả các thùng khi cửa sổ còn một thùng cỡ 8 cũ hơn $(8,r-23)$.
:::

::: hint
Đặt ba bit 1 ở các vị trí $r+1$, $r+2$, $r+3$; các bit 0 xen giữa chỉ dời các mốc phải.
:::

::: solution
**Câu (a).** Áp CẬP-NHẬT-DGIM (Thuật toán 09.31) ba lần.

1. **Bit 1 ở $r+1$.** *Thêm thùng* $(1,r+1)$; hai thùng cỡ 1, không gộp. Các cỡ từ cũ sang mới: $8,4,4,2,2,1,1$.
2. **Bit 1 ở $r+2$.** *Thêm thùng* $(1,r+2)$. *Gộp dây chuyền:*
   - ba thùng cỡ 1, mốc $r$, $r+1$, $r+2$: gộp hai thùng cũ nhất thành $(2,r+1)$;
   - ba thùng cỡ 2, mốc $r-5$, $r-2$, $r+1$: gộp thành $(4,r-2)$;
   - ba thùng cỡ 4, mốc $r-15$, $r-9$, $r-2$: gộp thành $(8,r-9)$;
   - hai thùng cỡ 8, mốc $r-23$ và $r-9$: dừng.

   Các cỡ: $8,8,4,2,1$.
3. **Bit 1 ở $r+3$.** *Thêm thùng* $(1,r+3)$; hai thùng cỡ 1, không gộp.

Trạng thái cuối: $(8,r-23)$, $(8,r-9)$, $(4,r-2)$, $(2,r+1)$, $(1,r+2)$, $(1,r+3)$.

**Câu (b).** Bit ở $r+1$ và ba lượt gộp ở cỡ 1, 2, 4 khi bit ở $r+2$ đến diễn ra như câu (a). Sau khi tạo $(8,r-9)$, cửa sổ có ba thùng cỡ 8, nên *gộp dây chuyền* gộp hai thùng cỡ 8 cũ nhất thành một thùng cỡ 16 có mốc phải $r-23$. Nếu khi đó có ba thùng cỡ 16, hai thùng cũ nhất lại được gộp, và cứ thế ở các cỡ lớn hơn; phần này phụ thuộc các thùng cũ hơn $(8,r-23)$, mà đề không cho. Bit ở $r+3$ diễn ra như câu (a). Phần trạng thái cuối từ mốc $r-23$ trở về sau là $(16,r-23)$, $(8,r-9)$, $(4,r-2)$, $(2,r+1)$, $(1,r+2)$, $(1,r+3)$.

**Kiểm tra lại.** Ở (a), tổng cỡ tăng từ $8+4+4+2+2+1=21$ lên $8+8+4+2+1+1=24$, đúng ba bit 1 mới; số thùng tăng 3 do *thêm thùng* và giảm 3 do ba lượt gộp, nên vẫn là 6. Ở (b), thùng $(16,r-23)$ chứa 8 bit 1 của $(8,r-23)$ và 8 bit 1 của thùng cỡ 8 cũ hơn.
:::

::: exercise Bài tập 09.13 (Các cách chia một dòng bit thành thùng; MMDS, §4.6.8, bài 4.6.2)
Dòng bit `1001011011101`, vị trí 1 (cũ nhất, bên trái) tới 13 (mới nhất, bên phải), là toàn bộ dòng đã đọc và nằm trọn trong cửa sổ. Tìm mọi cách chia dòng này thành thùng thỏa sáu quy tắc của Định nghĩa 09.30.
:::

::: hint
Xác định trước cỡ các thùng từ số bit 1 và các quy tắc 4, 5, 6.
:::

::: solution
**Cỡ các thùng.** Dòng có 8 bit 1, ở các vị trí 1, 4, 6, 7, 9, 10, 11, 13. Theo quy tắc 4 và 5, nếu cỡ lớn nhất là $2^J$ thì mỗi cỡ $2^\iota$, $0\le\iota\le J$, có $n_\iota\in\{1,2\}$ thùng, và theo quy tắc 2, 3, $\sum_\iota n_\iota2^\iota=8$.

- $J\le1$: tổng không quá $2\cdot1+2\cdot2=6<8$.
- $J\ge3$: tổng ít nhất $1+2+4+8=15>8$.
- $J=2$: $n_0+2n_1+4n_2=8$ có nghiệm duy nhất $n_0=2$, $n_1=n_2=1$, vì $n_2=2$ cho tổng ít nhất $1+2+8=11$, và $n_2=1$, $n_1=2$ cho $n_0=0$.

Theo quy tắc 6, đi từ mới về cũ các thùng có cỡ $1,1,2,4$; giữa hai thùng liền nhau không có bit 1 nào (quy tắc 2), nên chúng lần lượt chứa các bit 1 ở vị trí $\{13\}$, $\{11\}$, $\{9,10\}$ và $\{1,4,6,7\}$.

**Các đoạn.** Mỗi thùng là một đoạn vị trí liên tiếp kết thúc ở bit 1 (quy tắc 1) và không có vị trí chung với thùng khác (quy tắc 3).

- Thùng cỡ 4 bắt đầu ở vị trí 1, nơi dòng bắt đầu, và kết thúc ở 7: đoạn $[1,7]$, chứa cả các bit 0 ở vị trí 2, 3, 5.
- Thùng $\{11\}$ là đoạn $[11,11]$, vì vị trí 10 thuộc thùng $\{9,10\}$.
- Bit 0 ở vị trí 8 thuộc thùng $\{9,10\}$ hoặc không thuộc thùng nào.
- Bit 0 ở vị trí 12 thuộc thùng $\{13\}$ hoặc không thuộc thùng nào.

Vậy có $2\cdot2=4$ cách chia. Viết từ cũ sang mới, mỗi cặp ngoặc là một thùng, bit 0 ngoài ngoặc không thuộc thùng nào:

- $(1001011)\,0\,(11)\,(1)\,0\,(1)$;
- $(1001011)\,0\,(11)\,(1)\,(01)$;
- $(1001011)\,(011)\,(1)\,0\,(1)$;
- $(1001011)\,(011)\,(1)\,(01)$.

Cả bốn cách có cùng các mốc phải 7, 10, 11, 13 và cùng cỡ, nên cùng một biểu diễn DGIM, vì biểu diễn chỉ lưu mốc phải và cỡ.

**Kiểm tra lại.** Chạy CẬP-NHẬT-DGIM trên dòng: sau vị trí 1, 4, 6, 7, 9, 10 các thùng là $(2,4)$, $(2,7)$, $(1,9)$, $(1,10)$; bit 1 ở vị trí 11 gây hai lượt gộp, cho $(4,7)$, $(2,10)$, $(1,11)$; bit 1 ở vị trí 13 cho thêm $(1,13)$. Thuật toán cho cùng các mốc phải 7, 10, 11, 13 và cùng các cỡ $4,2,1,1$.
:::

## Mức vận dụng

::: exercise Bài tập 09.14 (Chọn hàm băm $\alpha x+\beta\bmod2^L$; MMDS, §4.4.5, bài 4.4.2)
Ba hàm băm của Bài tập 09.8 thuộc họ $h(x)=\alpha x+\beta\bmod2^L$ với $L=5$ và $\alpha,\beta$ nguyên.

- (a) Chỉ ra vấn đề của các hàm trong họ này khi $\alpha$ chẵn và khi $\alpha$ lẻ, đối chiếu với bảng của Bài tập 09.8.
- (b) Nêu lời khuyên cho người định dùng một hàm của họ này trong Thuật toán 09.9.
:::

::: hint
(a) Xét các bit thấp của $\alpha x+\beta$ khi $\alpha$ chia hết cho 2, cho 4.
:::

::: solution
**Câu (a).** *Khi $\alpha$ chẵn.* Viết $\alpha=2^\sigma\alpha'$ với $\alpha'$ lẻ, $\sigma\ge1$; với $\alpha\equiv0\pmod{2^L}$, lấy $\sigma=L$, khi đó $h$ là hàm hằng $\beta\bmod2^L$. Trong mọi trường hợp, $\alpha x$ chia hết cho $2^\sigma$, nên $\sigma$ bit thấp của $h(x)$ bằng $\sigma$ bit thấp của $\beta$ với mọi $x$.

- Nếu $\beta\bmod2^\sigma\ne0$, mọi phần tử có cùng độ dài đuôi, bằng số bit 0 ở cuối của $\beta$ và nhỏ hơn $\sigma$, nên ước lượng không phụ thuộc dòng. Hàm $2x+1$ có $\sigma=1$, $\beta=1$, nên ước lượng luôn là 1, như câu (a) của Bài tập 09.8.
- Nếu $\beta\bmod2^\sigma=0$, mọi đuôi dài ít nhất $\sigma$, nên ước lượng ít nhất $2^\sigma$ kể cả khi $d=1$. Hàm $4x$ có $\sigma=2$, nên ước lượng ít nhất 4 trên mọi dòng; ở câu (c) của Bài tập 09.8, mọi đuôi đều $\ge2$. Hàm này còn đưa hai phần tử khác nhau về cùng giá trị: $h(1)=4=36\bmod32=h(9)$.

Với $\alpha$ chẵn cố định, kể cả khi $\beta$ được chọn ngẫu nhiên, $\sigma$ bit thấp của mọi giá trị băm trùng nhau, nên các giá trị băm của các phần tử phân biệt không độc lập và mô hình băm lý tưởng (Định nghĩa 09.7) bị vi phạm. Cận của Định lý 09.11(b) hỏng: với $\sigma=1$ và $\beta$ lẻ, $R=0$ trên mọi dòng, nên khi $d\ge\lambda$, $\Pr[2^R\le d/\lambda]=1$ thay cho cận $e^{-\lambda/2}$.

*Khi $\alpha$ lẻ.* Phép $x\mapsto\alpha x+\beta\bmod2^L$ là song ánh trên $\{0,\ldots,2^L-1\}$, nên các phần tử phân biệt dưới $2^L$ có giá trị băm phân biệt. Các giá trị băm vẫn không độc lập: hiệu $h(x)-h(x')\equiv\alpha(x-x')\pmod{2^L}$ không phụ thuộc $\beta$, nên các bit thấp của $h$ lặp lại cấu trúc bit thấp của dữ liệu. Chẳng hạn, nếu mọi phần tử của dòng là bội của 4 thì $h(x)\equiv\beta\pmod4$ với mọi $x$; khi $\beta\bmod4\ne0$, mọi đuôi không quá 1 và ước lượng không vượt 2, dù dòng có bao nhiêu phần tử phân biệt.

**Câu (b).**

- Chọn $\alpha$ lẻ, vì $\alpha$ chẵn cố định các bit thấp (câu (a)).
- Chọn $L$ với $2^L$ không nhỏ hơn số phần tử của tập vũ trụ, để phép băm với $\alpha$ lẻ không gộp hai phần tử và giả thiết $d\le2^L$ của Định lý 09.11 thỏa.
- Một hàm của họ này xa mô hình băm lý tưởng (Định nghĩa 09.7), nên chạy nhiều hàm với $\alpha$, $\beta$ chọn ngẫu nhiên độc lập và gộp các ước lượng bằng Thuật toán 09.14.

**Kiểm tra lại.** Với $\alpha=3$, $\beta=7$, bảy phần tử phân biệt $1,2,3,4,5,6,9$ có giá trị băm $10,13,16,19,22,25,2$, đôi một khác nhau, đúng tính song ánh khi $\alpha$ lẻ. Với $\alpha=2$, $\beta=1$, mọi giá trị băm ở cột (a) của bảng trong Bài tập 09.8 có bit cuối bằng 1.
:::

::: exercise Bài tập 09.15 (Số bất ngờ nhỏ nhất và lớn nhất; MMDS, §4.5.6, bài 4.5.2)
Một dòng có $r$ phần tử, trong đó $d$ phần tử phân biệt, $1\le d\le r$.

- (a) Xác định số bất ngờ $F_2$ lớn nhất có thể theo $d$ và $r$.
- (b) Xác định số bất ngờ $F_2$ nhỏ nhất có thể theo $d$ và $r$.
- (c) Áp hai công thức với $r=100$, $d=11$ và với $r=15$, $d=4$.
:::

::: hint
So $F_2$ trước và sau khi một lần xuất hiện của phần tử $u$ đổi thành phần tử $u'$.
:::

::: solution
Bài toán chỉ phụ thuộc các tần suất: $d$ số nguyên $f_u\ge1$ có tổng $r$. Có hữu hạn bộ tần suất như vậy, nên $F_2$ đạt cực đại và cực tiểu. Chuyển một lần xuất hiện từ $u$ sang $u'$ đổi $F_2$ một lượng
$$
\begin{aligned}&(f_u-1)^2+(f_{u'}+1)^2\\&\quad-f_u^2-f_{u'}^2\\&\ =2(f_{u'}-f_u)+2 ,\end{aligned}
$$
và giữ $d$ khi $f_u\ge2$.

**Câu (a).** Giả sử ở cực đại có hai phần tử $u$, $u'$ với $f_{u'}\ge f_u\ge2$. Phép chuyển từ $u$ sang $u'$ giữ $d$ và tăng $F_2$ ít nhất 2, mâu thuẫn. Vậy ở cực đại nhiều nhất một phần tử có tần suất lớn hơn 1; tần suất đó là $r-(d-1)$, và
$$
F_2^{\max}=(r-d+1)^2+(d-1).
$$

**Câu (b).** Giả sử ở cực tiểu có $f_u\ge f_{u'}+2$. Khi đó $f_u\ge3$, và phép chuyển từ $u$ sang $u'$ giữ $d$, làm $F_2$ giảm $2(f_u-f_{u'}-1)\ge2$, mâu thuẫn. Vậy ở cực tiểu, mọi tần suất hơn kém nhau nhiều nhất 1: chúng thuộc $\{\phi,\phi+1\}$ với $\phi$ là tần suất nhỏ nhất, và có $\psi$ phần tử tần suất $\phi+1$, $0\le\psi<d$. Từ $r=\phi d+\psi$, phép chia có dư cho $\phi=Q=\lfloor r/d\rfloor$ và $\psi=Q'=r-Qd$. Do đó
$$
\begin{aligned}F_2^{\min}&=Q'(Q+1)^2\\&\quad+(d-Q')Q^2 .\end{aligned}
$$

**Câu (c).** Với $r=100$, $d=11$: $Q=9$, $Q'=1$,
$$
\begin{aligned}F_2^{\min}&=1\cdot10^2+10\cdot9^2=910,\\F_2^{\max}&=90^2+10=8\,110,\end{aligned}
$$
khớp hai dòng của Ví dụ 09.2. Với $r=15$, $d=4$: $Q=3$, $Q'=3$,
$$
\begin{aligned}F_2^{\min}&=3\cdot4^2+1\cdot3^2=57,\\F_2^{\max}&=12^2+3=147.\end{aligned}
$$

**Kiểm tra lại.** Dòng của Ví dụ 09.1 có $r=15$, $d=4$ và $F_2=59$, nằm giữa 57 và 147. Ở hai trường hợp biên, hai công thức trùng nhau: với $d=1$ cả hai bằng $r^2$, với $d=r$ cả hai bằng $r$.
:::

::: exercise Bài tập 09.16 (Nâng xác suất của một ước lượng; BHK, §6.6, bài 6.6, tr. 204)
Một thuật toán dùng một hàm băm ngẫu nhiên và cho ước lượng $\hat x$ của giá trị thật $x\ge0$. Theo phép chọn hàm băm, $x/4\le\hat x\le4x$ với xác suất ít nhất $0{,}6$.

- (a) Xây dựng từ nhiều lần chạy độc lập một ước lượng thỏa $x/4\le\hat x\le4x$ với xác suất ít nhất $0{,}8$.
- (b) Xác định số lần chạy lẻ nhỏ nhất mà phép phân tích ở câu (a) bảo đảm được xác suất $0{,}8$.
:::

::: hint
Không biết phương sai của $\hat x$, nên trung bình của nhiều lần chạy có thể bị một lần chạy rất lớn kéo đi; dùng một hàm của các lần chạy chỉ phụ thuộc vào số lần chạy rơi ra ngoài khoảng.
:::

::: solution
**Câu (a).** Chạy thuật toán $q$ lần, $q$ lẻ, mỗi lần với một hàm băm chọn độc lập, được $\hat x_1,\ldots,\hat x_q$; trả trung vị $M$ của chúng, tức Thuật toán 09.14 với $g=q$. Đặt $G=[x/4,4x]$. Mỗi $\hat x_\gamma$ nằm ngoài $G$ với xác suất $\eta_\gamma\le0{,}4$, các lần chạy độc lập. Theo bước đầu của chứng minh Bổ đề 09.15, nếu $M\notin G$ thì ít nhất $g_0=(q+1)/2$ giá trị nằm ngoài $G$.

Cận $(4\eta)^{q/2}$ của Bổ đề 09.15 không dùng được: với $\eta=0{,}4$, $4\eta=1{,}6>1$. Ta tính trực tiếp. Xác suất có ít nhất $g_0$ lần chạy ra ngoài không giảm khi một $\eta_\gamma$ tăng. Tách theo lần chạy $\gamma$: xác suất đó bằng xác suất có ít nhất $g_0$ lần chạy khác ra ngoài, cộng $\eta_\gamma$ nhân xác suất có đúng $g_0-1$ lần chạy khác ra ngoài, và hệ số của $\eta_\gamma$ không âm. Thay mọi $\eta_\gamma$ bằng $0{,}4$ cho
$$
\begin{aligned}&\Pr[M\notin G]\\&\quad\le\sum_{\iota=g_0}^{q}\binom q\iota0{,}4^\iota\,0{,}6^{q-\iota}.\end{aligned}
$$

**Câu (b).** Vế phải theo $q$ lẻ:

| $q$ | vế phải |
|---:|---:|
| 1 | $0{,}4$ |
| 3 | $0{,}352$ |
| 5 | $0{,}3174$ |
| 7 | $0{,}2898$ |
| 9 | $0{,}2666$ |
| 11 | $0{,}2465$ |
| 13 | $0{,}2288$ |
| 15 | $0{,}2131$ |
| 17 | $0{,}1989$ |

Với mọi $q$ lẻ từ 1 đến 15, vế phải lớn hơn $0{,}2$; với $q=17$, nó bằng $0{,}1989\le0{,}2$. Vậy $q=17$ là số lần chạy lẻ nhỏ nhất mà phép phân tích bảo đảm: trung vị của 17 lần chạy nằm trong $[x/4,4x]$ với xác suất ít nhất $1-0{,}1989=0{,}8011\ge0{,}8$.

**Kiểm tra lại.** Với $q=17$, $g_0=9$, các số hạng $\iota=9,10,11,12$ xấp xỉ $0{,}1070$, $0{,}0571$, $0{,}0242$, $0{,}0081$, và các số hạng $\iota=13,\ldots,17$ có tổng xấp xỉ $0{,}0025$; tổng $0{,}1989$. Cận dưới của xác suất thành công là $0{,}6$ với $q=1$, đúng bằng dữ kiện, và xấp xỉ $0{,}787<0{,}8$ với $q=15$; hai số này đạt khi mỗi lần chạy thất bại với xác suất đúng $0{,}4$.
:::

## Thực hành

Năm nhiệm vụ dưới đây chạy gói mã `materials/lec-09/code/` ([tải `code.zip`](materials/lec-09/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp [`practice-README.md`](materials/lec-09/code/practice-README.md) liệt kê các tệp và các hàm của ghi chú, và `python3 check_practice.py` kiểm mọi con số của ghi chú. Tệp `flajolet_martin.py` chứa ĐỘ-DÀI-ĐUÔI, hàm `chay_fm` chạy Thuật toán 09.9 trên cả dòng, và xác suất trung vị ra ngoài một khoảng; `ams.py` chứa AMS-BIẾT-ĐỘ-DÀI cùng các bộ đếm $v_i$, mômen và kỳ vọng đúng của ước lượng; `count_min.py` chứa lớp `CountMin`, hàm định cỡ `dinh_co` và xác suất đúng trên họ mọi hàm; `dgim.py` chứa lớp `DGIM` và lớp `DGIMDem` có bộ đếm lượt gộp; `du_lieu.py` chứa dữ liệu các ví dụ của ghi chú.

::: exercise Bài tập 09.17 (Độ dài đuôi trên mọi hàm $\alpha x+\beta\bmod32$; MMDS, §4.4.5, bài 4.4.1 và 4.4.2)
Dòng $3,1,4,1,5,9,2,6,5$ của Bài tập 09.8 có $d=7$ phần tử phân biệt.

- (a) Dùng `flajolet_martin.do_dai_duoi` và `flajolet_martin.chay_fm` in độ dài đuôi của từng phần tử và ước lượng $2^R$ dưới ba hàm băm của Bài tập 09.8.
- (b) Với mỗi cặp $(\alpha,\beta)\in\{0,\ldots,31\}^2$, chạy `chay_fm` với $h(x)=\alpha x+\beta\bmod32$, $L=5$, rồi đếm số hàm cho mỗi ước lượng, tách riêng $\alpha$ chẵn và $\alpha$ lẻ. So kết quả với $d=7$ và với Bài tập 09.14.
:::

::: hint
`chay_fm(dong, h, L)` nhận hàm `h` trả số nguyên $L$ bit; giá trị băm 0 có độ dài đuôi $L$.
:::

::: solution
**Câu (a) và (b).**

```python
from collections import Counter
from flajolet_martin import chay_fm, do_dai_duoi

dong = [3, 1, 4, 1, 5, 9, 2, 6, 5]
for alpha, beta in [(2, 1), (3, 7), (4, 0)]:
    h = lambda x: (alpha * x + beta) % 32
    print(alpha, beta, [do_dai_duoi(h(x), 5) for x in dong], chay_fm(dong, h, 5))

for chan_le in (0, 1):
    uoc = Counter()
    for alpha in range(chan_le, 32, 2):
        for beta in range(32):
            uoc[chay_fm(dong, lambda x: (alpha * x + beta) % 32, 5)] += 1
    print("lẻ" if chan_le else "chẵn", dict(sorted(uoc.items())))
```

Chương trình in:

```text
2 1 [0, 0, 0, 0, 0, 0, 0, 0, 0] 1
3 7 [4, 1, 0, 1, 1, 1, 0, 0, 1] 16
4 0 [2, 2, 4, 2, 2, 2, 3, 3, 2] 16
chẵn {1: 256, 2: 64, 4: 16, 8: 36, 16: 49, 32: 91}
lẻ {4: 128, 8: 160, 16: 112, 32: 112}
```

**Câu (a).** Ba dòng đầu khớp bảng và ba ước lượng 1, 16, 16 của Bài tập 09.8.

**Câu (b).** Mỗi nhóm có $16\cdot32=512$ hàm.

- Với $\alpha$ chẵn, 256 hàm cho ước lượng 1, đúng số cặp có $\beta$ lẻ, vì khi đó mọi giá trị băm lẻ (Bài tập 09.14); 91 hàm cho 32, ước lượng lớn nhất. Chỉ $16+36=52$ hàm, khoảng 10%, cho 4 hoặc 8, hai lũy thừa của 2 gần $d=7$ nhất.
- Với $\alpha$ lẻ, $128+160=288$ hàm, khoảng 56%, cho 4 hoặc 8, và không hàm nào cho ước lượng dưới 4. Dòng chứa bốn số liên tiếp $1,2,3,4$, và $\alpha$ lẻ khả nghịch theo modulo 4, nên $\alpha x+\beta$ với $x=1,\ldots,4$ nhận đủ bốn số dư theo modulo 4; một giá trị băm chia hết cho 4 và có đuôi ít nhất 2.

Kết quả ủng hộ lời khuyên chọn $\alpha$ lẻ của Bài tập 09.14; với $\alpha$ lẻ, ước lượng vẫn có thể lệch tới 32, nên vẫn cần gộp nhiều hàm.

**Kiểm tra lại.** Tổng các số đếm của mỗi nhóm: $256+64+16+36+49+91=512$ và $128+160+112+112=512$. Với $\alpha$ chẵn và $\beta$ chẵn, mọi giá trị băm chẵn nên ước lượng ít nhất 2; vì vậy số hàm cho ước lượng 1 đúng bằng $16\cdot16=256$.
:::

::: exercise Bài tập 09.18 (Số lần chạy cho trung vị; BHK, §6.6, bài 6.6, tr. 204)
Trong trường hợp xấu nhất của Bài tập 09.16, mỗi lần chạy rơi ra ngoài $[x/4,4x]$ với xác suất $0{,}4$.

- (a) Dùng hàm `xs_trung_vi_ngoai(0.4, q)` của `flajolet_martin.py` in vế phải của Bài tập 09.16 với $q=1,3,\ldots,19$, cùng cận `can_meo_trung_vi(0.4, q)` của Bổ đề 09.15.
- (b) Tìm bằng vòng lặp số $q$ lẻ nhỏ nhất cho vế phải không vượt $0{,}2$, rồi đối chiếu với Bài tập 09.16.
:::

::: hint
`xs_trung_vi_ngoai(eta, g)` trả xác suất có ít nhất $(g+1)/2$ trong $g$ biến độc lập ra ngoài, mỗi biến với xác suất `eta`.
:::

::: solution
```python
from flajolet_martin import can_meo_trung_vi, xs_trung_vi_ngoai

for q in range(1, 20, 2):
    print(q, f"{xs_trung_vi_ngoai(0.4, q):.4f}", f"{can_meo_trung_vi(0.4, q):.1f}")
q = 1
while xs_trung_vi_ngoai(0.4, q) > 0.2:      # q lẻ nhỏ nhất với vế phải <= 0.2
    q += 2
print(q)
```

Chương trình in:

```text
1 0.4000 1.3
3 0.3520 2.0
5 0.3174 3.2
7 0.2898 5.2
9 0.2666 8.3
11 0.2465 13.3
13 0.2288 21.2
15 0.2131 34.0
17 0.1989 54.3
19 0.1861 86.9
17
```

**Câu (a).** Cột thứ hai khớp bảng của Bài tập 09.16. Cột thứ ba là $1{,}6^{q/2}$, lớn hơn 1 với mọi $q$ và tăng theo $q$, nên Bổ đề 09.15 không cho thông tin khi $\eta=0{,}4\ge1/4$.

**Câu (b).** Vòng lặp dừng ở $q=17$, khớp Bài tập 09.16.

**Kiểm tra lại.** Với $q=1$, vế phải là $0{,}4$, đúng cận của xác suất thất bại một lần chạy; với $q=3$, $3\cdot0{,}4^2\cdot0{,}6+0{,}4^3=0{,}288+0{,}064=0{,}352$.
:::

::: exercise Bài tập 09.19 (Biến AMS trên dòng chín phần tử; MMDS, §4.5.6, bài 4.5.3 và 4.5.4)
Dòng $3,1,4,1,3,4,2,1,2$ của Bài tập 09.7, với một biến mở ở mỗi vị trí $1,\ldots,9$.

- (a) Dùng `ams.hau_to` và `ams.ams_biet_do_dai` in các bộ đếm, các ước lượng $9(2v-1)$ và trung bình của chúng.
- (b) Dùng `ams.momen(dong, p)` và `ams.ky_vong_ams(dong, p)` in $F_p$ và kỳ vọng của $r\bigl(v_I^{\,p}-(v_I-1)^p\bigr)$ với $p=2,3$. In thêm phương sai `ams.phuong_sai_ams(dong)` của một biến ước lượng $F_2$ và so độ lệch chuẩn với $F_2$.
:::

::: hint
`ams_biet_do_dai(dong, vi_tri)` nhận các vị trí rút sẵn, đánh số từ 1; `ky_vong_ams` tính kỳ vọng với $I$ đều trên $\{1,\ldots,r\}$.
:::

::: solution
```python
from ams import ams_biet_do_dai, hau_to, ky_vong_ams, momen, phuong_sai_ams

dong = [3, 1, 4, 1, 3, 4, 2, 1, 2]
print(hau_to(dong))
print(ams_biet_do_dai(dong, range(1, 10)))    # một biến mở ở mỗi vị trí 1..9
for p in (2, 3):
    print(p, momen(dong, p), ky_vong_ams(dong, p))
print(phuong_sai_ams(dong))
```

Chương trình in:

```text
[2, 3, 2, 2, 1, 1, 2, 1, 1]
([27, 45, 27, 27, 9, 9, 27, 9, 9], 21.0)
2 21 21
3 51 51
144
```

**Câu (a).** Hai dòng đầu khớp bảng $v_i$ và các ước lượng của Bài tập 09.9, trung bình 21.

**Câu (b).** Hai dòng tiếp theo cho kỳ vọng bằng mômen với $p=2,3$: $F_2=21$ và $F_3=51$, như Bài tập 09.7 và 09.10. Phương sai 144 cho độ lệch chuẩn 12, khoảng 57% của $F_2=21$; trung bình của $s$ biến độc lập có phương sai $144/s$.

**Kiểm tra lại.** Phương sai tính tay: trung bình của $X^2$ trên chín vị trí là $(4\cdot27^2+45^2+4\cdot9^2)/9=5\,265/9=585$, và $585-21^2=144$.
:::

::: exercise Bài tập 09.20 (Count-Min với các hàm hằng; BHK, §6.6, bài 6.7, tr. 204)
Dòng `du_lieu.DONG_15` của Ví dụ 09.1, phần tử được hỏi là $\mathrm a$ với $f_{\mathrm a}=5$; tham số của Định lý 09.27 là $\kappa=1$, $\varepsilon=2/3$, $\delta=1/4$.

- (a) Gọi `count_min.dinh_co(1, Fraction(2, 3), Fraction(1, 4))` tìm $m$, $t$, với $\varepsilon$ và $\delta$ truyền dạng `Fraction`, rồi tính ngưỡng $\varepsilon r/\kappa$.
- (b) Cho mỗi hàng của `count_min.CountMin` một hàm hằng $h_a(u)=a$, $a\in\{0,\ldots,m-1\}$; họ các hàm hằng cho $h(u)$ đều trên $\{0,\ldots,m-1\}$ nhưng không phổ dụng. Chạy trên mọi bộ $t$ hàm hằng, in các ước lượng của $\mathrm a,\mathrm b,\mathrm c,\mathrm d$ và tỷ lệ các bộ cho $\widehat f_{\mathrm a}\ge f_{\mathrm a}+\varepsilon r/\kappa$; so tỷ lệ đó với $\delta$.
- (c) Dùng `count_min.xs_vuot` tính cùng xác suất khi mỗi hàng rút đều từ họ mọi hàm $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d\}\to\{0,\ldots,m-1\}$, một họ băm phổ dụng.
:::

::: hint
Một hàm hằng $h_a$ viết bằng `lambda x, a=a: a`; mọi bộ $t$ hằng số lấy từ `itertools.product(range(m), repeat=t)`.
:::

::: solution
```python
import itertools
from fractions import Fraction
from count_min import CountMin, dinh_co, xs_vuot
from du_lieu import DONG_15

kappa, eps, delta = 1, Fraction(2, 3), Fraction(1, 4)
m, t = dinh_co(kappa, eps, delta)
nguong = eps * len(DONG_15) / kappa                    # epsilon r / kappa
print(m, t, nguong)

vuot = tong = 0
for hang in itertools.product(range(m), repeat=t):     # hằng số của từng hàng
    cm = CountMin([lambda x, a=a: a for a in hang], m)
    for x in DONG_15:
        cm.cap_nhat(x)
    uoc = [cm.truy_van(u) for u in "abcd"]
    vuot += uoc[0] >= 5 + nguong                         # f_a = 5
    tong += 1
print(uoc, Fraction(vuot, tong))

f = {"a": 5, "b": 4, "c": 3, "d": 3}
print(xs_vuot(f, "a", m, t, nguong))
```

Chương trình in:

```text
3 2 10
[15, 15, 15, 15] 1
1/729
```

**Câu (a).** $m=\lceil2\cdot1/(2/3)\rceil=3$, $t=\lceil\log_24\rceil=2$, ngưỡng $\tfrac23\cdot15=10$.

**Câu (b).** Với hàm hằng, mỗi hàng cộng cả 15 phần tử vào một ô, nên mọi ước lượng bằng $r=15$. Với cả 9 bộ hàm, $\widehat f_{\mathrm a}=15\ge5+10$, nên tỷ lệ là 1, lớn hơn $\delta=1/4$: bảo đảm của Định lý 09.27 không còn đúng. Bước hỏng là cận $\mathbb E[Z_j]\le(r-f_{\mathrm a})/m=10/3$ của Bổ đề 09.26, bước duy nhất dùng tính phổ dụng: ở đây $Z_j=10$ với mọi hàm.

**Câu (c).** Với họ mọi hàm, một hàng có $Z_j\ge10$ khi cả $\mathrm b$, $\mathrm c$, $\mathrm d$ cùng ô với $\mathrm a$, xác suất $(1/3)^3=1/27$; hai hàng độc lập cho $1/729\le1/4$.

**Kiểm tra lại.** Mỗi hàng có tổng các ô bằng $r=15$ (Định nghĩa 09.23); với hàm hằng, tổng đó nằm trọn trong một ô. Ở câu (c), $1/27\le1/2$, khớp cận Markov của Bổ đề 09.26 cho một hàng.
:::

::: exercise Bài tập 09.21 (Truy vấn và cập nhật DGIM bằng máy; MMDS, §4.6.8, bài 4.6.1 và 4.6.3)
- (a) Dựng trạng thái của Ví dụ 09.10 tại $r=25$ bằng `dgim.tu_trang_thai` và `du_lieu.trang_thai_dgim`. In ước lượng và giá trị đúng (`dgim.dem_that`) với $k=5$, $k=15$, rồi tỷ số ước lượng trên giá trị đúng nhỏ nhất và lớn nhất trên $k=2,\ldots,25$.
- (b) Từ trạng thái cuối của Ví dụ 09.11, tại $r=26$, cho ba bit 1 vào một đối tượng `dgim.DGIMDem` và in các thùng sau mỗi bit cùng tổng số lượt gộp.
:::

::: hint
Thùng trong gói là cặp `[cỡ, mốc phải]`, từ cũ sang mới; trạng thái này là dòng in cuối của khối mã DGIM trong ghi chú.
:::

::: solution
```python
from dgim import DGIMDem, dem_that, tu_trang_thai
from du_lieu import BIT_25, THUNG_VI_DU_09_10, trang_thai_dgim

bit = [int(b) for b in BIT_25]
d = tu_trang_thai(10**9, 25, trang_thai_dgim(THUNG_VI_DU_09_10, 25))   # Ví dụ 09.10, r = 25
for k in (5, 15):
    print(k, d.truy_van(k), dem_that(bit, k))
ti_le = [d.truy_van(k) / dem_that(bit, k) for k in range(2, 26)]        # y_1 = 0
print(d.truy_van(1), min(ti_le), f"{max(ti_le):.4f}")

e = DGIMDem(10**9)
e.r, e.thung = 26, [[8, 3], [4, 11], [4, 17], [2, 21], [2, 24], [1, 26]]   # sau Ví dụ 09.11, r = 26
for _ in range(3):
    e.cap_nhat(1)
    print(e.r, e.thung)
print(e.bo_dem["lượt gộp"])
```

Chương trình in:

```text
5 3.0 3
15 10.0 9
0 0.5 1.2308
27 [[8, 3], [4, 11], [4, 17], [2, 21], [2, 24], [1, 26], [1, 27]]
28 [[8, 3], [8, 17], [4, 24], [2, 27], [1, 28]]
29 [[8, 3], [8, 17], [4, 24], [2, 27], [1, 28], [1, 29]]
3
```

**Câu (a).** Hai dòng đầu khớp Bài tập 09.11: ước lượng 3 và 10 so với 3 và 9. Với $k=1$, bit cuối là 0 và ước lượng là 0. Trên $k=2,\ldots,25$, tỷ số nằm trong $[0{,}5;\ 1{,}2308]$, trong khoảng $[1/2,\ 3/2]$ của Định lý 09.34. Tỷ số $0{,}5$ đạt ở $k=2$: $y_2=1$, thùng biên là $(1,r-1)$, và ước lượng chỉ cộng một nửa thùng đó.

**Câu (b).** Với $r=26$ là vị trí hiện tại của Bài tập 09.12, mốc phải $3,17,24,27,28,29$ của trạng thái cuối là $r-23$, $r-9$, $r-2$, $r+1$, $r+2$, $r+3$, khớp câu (a) của Bài tập 09.12; tổng số lượt gộp là 3, cả ba ở bit thứ hai.

**Kiểm tra lại.** Tỷ số lớn nhất $1{,}2308\approx16/13$: với $k=23$, thùng biên là $(8,r-22)$, ước lượng $12+4=16$, và 23 vị trí cuối có 13 bit 1. Ở câu (b), tổng cỡ sau bit cuối là $8+8+4+2+1+1=24=21+3$.
:::

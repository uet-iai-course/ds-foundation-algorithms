# Bài tập Bài 10 — Nén dữ liệu không mất thông tin

Các bài tập củng cố 10.8–10.19 dưới đây có gợi ý và lời giải. Bài tập 10.9–10.11, 10.13 và 10.14 lấy từ bài tập 1a (Assignment 1a) của học phần CMU 15-499 *Algorithms in the Real World* (viết tắt CMU-A1); Bài tập 10.8 và 10.12 lấy từ hai ví dụ của sách *The Data Compression Book* của Nelson và Gailly (viết tắt NG): mã Huffman A–E và các lần tăng chữ A trên cây Huffman thích nghi. Năm nhiệm vụ 10.15–10.19 ở mục Thực hành chạy gói mã `materials/lec-10/code/` trên dữ kiện của các bài đó và của các ví dụ trong ghi chú. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 10.k là của [ghi chú Bài 10](material-viewer.html?doc=materials/lec-10/lecture-note.md&deck=lecture-10-nen-du-lieu-khong-mat-thong-tin.html), nơi Bài tập 10.1–10.7 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 10.8 dùng cây Huffman của Ví dụ 10.8; Bài tập 10.12 bắt đầu từ trạng thái cuối của Ví dụ 10.13. Các nhiệm vụ thực hành kiểm lại bằng máy các bài trước: 10.15 kiểm Bài tập 10.9; 10.16 kiểm 10.11; 10.17 kiểm 10.8; 10.18 kiểm 10.12; 10.19 kiểm 10.13. Sáu bài 10.8, 10.9, 10.11, 10.12, 10.13 và 10.14 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 10](lecture-10-nen-du-lieu-khong-mat-thong-tin.html). Bài tập 10.8–10.14 xếp theo ba mức; 10.15–10.19 ở mục Thực hành.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Đặc tả hai bài toán nén và tính lượng tin của một thông điệp (Mục 1) | 10.1 | 10.14 |
| 2. Dựng mã tiền tố bằng bất đẳng thức Kraft và chặn độ dài trung bình bằng entropy (Mục 2) | 10.2, 10.3 | 10.9, 10.10, 10.11, 10.15, 10.16 |
| 3. Chạy thuật toán Huffman bằng cấu trúc heap và chứng minh mã Huffman tối ưu (Mục 2) | 10.4 | 10.8, 10.17 |
| 4. Cập nhật cây Huffman thích nghi và chứng minh phép tăng–đổi giữ tính chất anh em (Mục 3) | 10.5 | 10.12, 10.18 |
| 5. Mã hóa bằng khoảng chuỗi và chặn độ dài của mã số học (Mục 4) | 10.6 | 10.13, 10.19 |
| 6. Chạy bộ mã số học nguyên với chuẩn hóa, bit chờ và điều kiện trên số đếm (Mục 5) | 10.7 | 10.19 |

## Mức nhận biết

::: exercise Bài tập 10.8 (Gán bit trên cây Huffman A–E; NG, Chương 3, tr. 34–37, 62–63)
Cây Huffman của Ví dụ 10.8 có bốn nút trong: gốc 39 (hai con A15 và nút 24), nút 24 (hai con 11 và 13), nút 11 (hai con D, E) và nút 13 (hai con B, C). Từ mã của một lá là dãy bit trên đường từ gốc tới lá; ở mỗi nút trong, con được lấy ra khỏi heap trước trong lượt tạo ra nút đó nhận bit 0, con kia nhận bit 1. Các lượt ghép, kể cả việc lấy D trước C ở lượt 1, như Ví dụ 10.8; quy tắc gán bit này thay cho DỰNG-MÃ của Ví dụ 10.8.

- (a) Theo quy tắc trên, đọc từ mã của năm ký hiệu và tính tổng số bit.
- (b) Đếm số cách chọn con nhận bit 0 ở bốn nút trong, số mã khác nhau thu được và tổng số bit của mỗi mã.
- (c) Chỉ ra cách chọn cho bảng mã A = `0`, B = `100`, C = `101`, D = `110`, E = `111` của NG (tr. 36). Nêu điều bên nhận cần biết, ngoài bộ độ dài từ mã, khi hai phía đọc từ mã từ cây theo một quy tắc gán bit.
:::

::: hint
Ở lượt 1 của Ví dụ 10.8, E5 được lấy ra trước D6, nên E nhận bit 0 dưới nút 11.
:::

::: solution
**Câu (a).** Bốn lượt lấy ra trước lần lượt E (lượt 1), C (lượt 2), nút 11 (lượt 3) và A (lượt 4); các nút này nhận bit 0. Đọc từ gốc:

- A = `0`;
- E = `100`, D = `101`;
- C = `110`, B = `111`.

Độ dài vẫn là 1, 3, 3, 3, 3, nên tổng số bit là $15\cdot1+(7+6+6+5)\cdot3=87$.

**Câu (b).** Mỗi nút trong có hai cách chọn, nên có $2^4=16$ cách. Hai cách khác nhau ở một nút $v$ cho mọi lá dưới $v$ một bit khác nhau ở vị trí ngay sau $v$, nên 16 mã đôi một khác nhau. Mọi cách chọn giữ hình dạng cây, nên bộ độ dài giữ là $(1,3,3,3,3)$ và mỗi mã tốn 87 bit.

**Câu (c).** Bảng mã tr. 36 cho bit 0 tới A ở gốc, tới nút 13 ở nút 24, tới B ở nút 13 và tới D ở nút 11. Đây cũng là mã do DỰNG-MÃ cho trong Ví dụ 10.8. Bộ độ dài $(1,3,3,3,3)$ ứng với cả 16 mã của Câu (b), nên khi đọc từ mã từ cây, bên nhận cần cùng cây và cùng quy tắc chọn bit, một phần của quy tắc mã (Nhận xét 10.4, thành phần 3). Với DỰNG-MÃ, bộ độ dài và thứ tự ký hiệu là đủ.

**Kiểm tra lại.** Mã ở Câu (a) và mã ở Câu (c) cùng chọn A ở gốc và khác nhau ở ba nút còn lại. Theo đó A giữ từ mã `0`, còn mỗi ký hiệu B–E đổi đúng hai bit cuối: E là `100` và `111`, D là `101` và `110`, C là `110` và `101`, B là `111` và `100`. Tổng Kraft của cả hai mã là $\tfrac12+4\cdot\tfrac18=1$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 10.9 (Mã giải mã duy nhất không là mã tiền tố; CMU-A1, bài 2, tr. 1)
Sau Mệnh đề 10.9, mã `0`, `01` trên hai ký hiệu là ví dụ một mã giải mã duy nhất nhưng không là mã tiền tố.

- (a) Với mỗi $k\ge3$, dựng một mã ký hiệu trên bảng chữ cái $\{\varsigma_1,\ldots,\varsigma_k\}$ giải mã duy nhất nhưng không là mã tiền tố, và chứng minh đầy đủ hai tính chất đó.
- (b) Với mã ở Câu (a) khi $k=3$, đọc dòng $c^*(\varsigma_1\varsigma_2\varsigma_3)$ từng bit và ghi, sau mỗi bit, các ký hiệu bộ giải mã đã xác định chắc chắn. So với Mệnh đề 10.9(c).
:::

::: hint
Trong mã `0`, `01`, một bit cố định đánh dấu chỗ bắt đầu mỗi từ mã; tìm $k$ từ mã có cùng tính chất đó.
:::

::: solution
**Câu (a).** Đặt $c(\varsigma_i)=1\,0^{i-1}$, tức `1`, `10`, `100`, …, gọi là mã một-ngôi (unary code); với $k=2$, đổi vai bit 0 và bit 1 của nó được mã `0`, `01`.

- *Không là mã tiền tố.* Mã có hai từ mã `1` và `10`, và `1` là tiền tố của `10`, trái điều kiện của Định nghĩa 10.5.
- *Giải mã duy nhất.* Mỗi từ mã có đúng một bit 1, ở đầu. Trong $c^*(x)$, các bit 1 vì thế đánh dấu đúng đầu các từ mã. Ký hiệu thứ $t$ là $\varsigma_i$, với $i-1$ là số bit 0 giữa bit 1 thứ $t$ và bit 1 thứ $t+1$, hoặc cuối dòng. Vậy $c^*(x)$ xác định $x$, tức $c^*$ là đơn ánh (Định nghĩa 10.1).

**Câu (b).** Dòng bit là $c^*(\varsigma_1\varsigma_2\varsigma_3)=$ `110100`.

| Bit thứ | Đã đọc | Ký hiệu đã chắc chắn |
|---|---|---|
| 1 | `1` | chưa có |
| 2 | `11` | $\varsigma_1$ |
| 3 | `110` | $\varsigma_1$ |
| 4 | `1101` | $\varsigma_1\varsigma_2$ |
| 5 | `11010` | $\varsigma_1\varsigma_2$ |
| 6 | `110100` | $\varsigma_1\varsigma_2\varsigma_3$ |

Sau bit 1, `1` có thể là $\varsigma_1$ hoặc phần đầu của $\varsigma_2$, $\varsigma_3$; chỉ bit 1 tiếp theo mới cho biết từ mã đã kết thúc. Với $i<k$, ký hiệu $\varsigma_i$ được xác định chậm một bit sau bit cuối của từ mã, khi gặp bit 1 kế tiếp, hoặc ở cuối dòng nếu là ký hiệu cuối. Ký hiệu $\varsigma_k$ được xác định ngay ở bit cuối, vì không từ mã nào dài hơn $1\,0^{k-1}$ và bắt đầu bằng nó; ở đây $\varsigma_3$ được xác định ở bit 6. Độ trễ không quá một bit, còn với mã tiền tố, Mệnh đề 10.9(c) cho mọi ký hiệu được nhận ra ngay ở bit cuối của từ mã.

**Kiểm tra lại.** Tổng Kraft của mã một-ngôi là $\sum_{i=1}^{k}2^{-i}=1-2^{-k}\le1$, khớp bất đẳng thức McMillan (Nhận xét 10.44). Theo Định lý 10.11(b), cùng bộ độ dài $(1,2,\ldots,k)$ có mã tiền tố; với $k=3$, DỰNG-MÃ cho `0`, `10`, `110`.
:::

::: exercise Bài tập 10.10 (Bất đẳng thức Kraft bằng quy nạp trên cây mã; CMU-A1, bài 4A, tr. 1)
Cho $C$ là tập hữu hạn khác rỗng các chuỗi bit khác rỗng, trong đó không chuỗi nào là tiền tố thực sự của chuỗi khác, và $\ell_{\max}$ là độ dài lớn nhất của các chuỗi trong $C$. Chứng minh
$$
\sum_{u\in C}2^{-\lvert u\rvert}\le1
$$
bằng quy nạp theo $\ell_{\max}$, dùng cây mã (Định nghĩa 10.5) thay cho khoảng mã của chứng minh Định lý 10.11(a).
:::

::: hint
Tách $C$ theo bit đầu thành hai tập, ứng với hai cây con của gốc.
:::

::: solution
**Cơ sở $\ell_{\max}=1$.** $C\subseteq\{\texttt 0,\texttt 1\}$, nên tổng không quá $\tfrac12+\tfrac12=1$.

**Bước quy nạp.** Giả sử khẳng định đúng với mọi tập có độ dài lớn nhất nhỏ hơn $\ell_{\max}\ge2$. Với $b\in\{0,1\}$, gọi $C_b$ là tập các chuỗi của $C$ bắt đầu bằng bit $b$, tức các từ mã trong cây con có gốc là nút $b$. Ta chứng minh $\sum_{u\in C_b}2^{-\lvert u\rvert}\le\tfrac12$ trong ba trường hợp.

- $C_b$ rỗng: tổng bằng 0.
- Chuỗi một bit $b$ thuộc $C$: chuỗi đó là tiền tố của mọi chuỗi trong $C_b$, nên $C_b=\{b\}$ và tổng bằng $\tfrac12$.
- Còn lại: mọi chuỗi của $C_b$ dài ít nhất 2 bit. Bỏ bit đầu được tập $C_b'$ khác rỗng, gồm các chuỗi khác rỗng dài không quá $\ell_{\max}-1$. Nếu $u'$ là tiền tố thực sự của $v'$ trong $C_b'$ thì $bv'$ bắt đầu bằng $bu'$ trong $C$, vô lý. Theo giả thiết quy nạp,
$$
\sum_{u\in C_b}2^{-\lvert u\rvert}=\frac12\sum_{u'\in C_b'}2^{-\lvert u'\rvert}\le\frac12.
$$

Cộng hai tập $C_0$, $C_1$ được $\sum_{u\in C}2^{-\lvert u\rvert}\le1$. $\square$

**Kiểm tra lại.** Với mã `0`, `10`, `110`, `111` của Bài tập 10.3, $C_0=\{\texttt 0\}$ góp $\tfrac12$. Bỏ bit đầu của $C_1$ được $\{\texttt 0,\texttt{10},\texttt{11}\}$; tập này tách tiếp thành $\{\texttt 0\}$ góp $\tfrac12$ và $\{\texttt{10},\texttt{11}\}$ góp $\tfrac12\cdot(\tfrac12+\tfrac12)=\tfrac12$, tổng 1. Vậy $C_1$ góp $\tfrac12$, và tổng của $C$ bằng 1, đúng tổng Kraft tính trực tiếp $\tfrac12+\tfrac14+\tfrac18+\tfrac18$.
:::

::: exercise Bài tập 10.11 (Một từ mã ngắn buộc hai từ mã dài; CMU-A1, bài 4B, tr. 1)
Một mã tiền tố có $2^\gamma$ từ mã, $\gamma\ge1$, trong đó có một từ mã ngắn hơn $\gamma$ bit. Chứng minh có ít nhất hai từ mã dài hơn $\gamma$ bit.
:::

::: hint
Phản chứng và dùng Định lý 10.11(a).
:::

::: solution
Giả sử có nhiều nhất một từ mã dài hơn $\gamma$ bit. Từ mã ngắn $u$ có $\lvert u\rvert\le\gamma-1$, nên góp ít nhất $2^{1-\gamma}$ vào tổng Kraft $K$; mỗi từ mã dài không quá $\gamma$ bit góp ít nhất $2^{-\gamma}$. Có hai trường hợp.

- Không từ mã nào dài hơn $\gamma$ bit:
$$
K\ge2^{1-\gamma}+(2^\gamma-1)\,2^{-\gamma}=1+2^{-\gamma}>1.
$$
- Đúng một từ mã $u'$ dài hơn $\gamma$ bit:
$$
\begin{aligned}
K&\ge2^{1-\gamma}+(2^\gamma-2)\,2^{-\gamma}+2^{-\lvert u'\rvert}\\
&=1+2^{-\lvert u'\rvert}>1.
\end{aligned}
$$

Cả hai trường hợp trái với Định lý 10.11(a). $\square$

**Kiểm tra lại.** Mã `0`, `10`, `110`, `111` của Bài tập 10.3 có $4=2^2$ từ mã, nên $\gamma=2$. Từ mã `0` ngắn hơn 2 bit, và đúng hai từ mã `110`, `111` vượt 2 bit, với $K=\tfrac12+\tfrac14+\tfrac18+\tfrac18=1$. Do đó cận "ít nhất hai" là chặt.
:::

::: exercise Bài tập 10.12 (Tăng A từ 5 lên 7; NG, Chương 4, Hình 4.2–4.4, tr. 68–72)
Sau lần tăng A từ 4 lên 5 ở Ví dụ 10.13, danh sách vị trí của cây Huffman thích nghi là D2, B2, C2, (D, B)4, A5, (C, #4)6, E10, (A, #6)11, gốc 21; từ mã đọc theo quy ước bit của Ví dụ 10.11.

- (a) Chạy CẬP-NHẬT-CÂY (Thuật toán 10.23) với $s=\mathrm A$, tăng A từ 5 lên 6. Ghi từng lượt (tìm cuối khối, đổi, tăng, lên cha) và danh sách sau lần tăng.
- (b) Làm như Câu (a) cho lần tăng A từ 6 lên 7, rồi so từ mã của A, B, C, D trước và sau lần tăng này, cả về bit lẫn về độ dài.
- (c) Tăng A tiếp, mỗi lần thêm 1. Tìm trọng số của A khi A lần đầu có từ mã 1 bit, và phép đổi tạo ra điều đó.
:::

::: hint
Ở Câu (a), A ở #5 là nút duy nhất nặng 5, vì #4 nặng 4 và #6 nặng 6.
:::

::: solution
**Câu (a).**

| $v$ (trọng số) | tìm cuối khối | đổi | tăng | lên cha |
|---|---|---|---|---|
| A ở #5 (5) | #5 | không | A: 6 | #8 |
| #8 (11) | #8 | không | 12 | gốc |

Gốc thành 22. Danh sách: D2, B2, C2, (D, B)4, A6, (C, #4)6, E10, (A, #6)12, gốc 22.

**Câu (b).**

| $v$ (trọng số) | tìm cuối khối | đổi | tăng | lên cha |
|---|---|---|---|---|
| A ở #5 (6) | khối #5–#6, cuối là (C, #4) ở #6 | A sang #6, (C, #4) sang #5 | A: 7 | #8 |
| #8 (12) | #8 | không | 13 | gốc |

Gốc thành 23. Danh sách: D2, B2, C2, (D, B)4, (C, #4)6, A7, E10, (#5, A)13, gốc 23. Nút (C, #4) là anh em của A, cùng cha #8, nên phép đổi chỉ hoán vị hai con của #8 và giữ hình dạng cây. Theo quy ước bit của Ví dụ 10.11, E ở #7 có từ mã `1` và nút #8 có từ mã `0`.

| Ký hiệu | trước | sau |
|---|---|---|
| A | `01` | `00` |
| C | `001` | `011` |
| B | `0000` | `0100` |
| D | `0001` | `0101` |

Mọi từ mã dưới #8 đổi bit thứ hai, còn độ dài giữ nguyên: A 2, C 3, B và D 4 bit.

**Câu (c).** Sau Câu (b), A ở #6 và nút kế tiếp là E ở #7, nặng 10. Khi A nặng 7, 8 hoặc 9, khối của A chỉ có A, cha #8 là nút duy nhất có trọng số của nó, nên các lần tăng 7 lên 8, 8 lên 9, 9 lên 10 không có phép đổi. Ở lần tăng 10 lên 11, khối trọng số 10 gồm A ở #6 và E ở #7; A đổi chỗ với E, sang #7 với cha là gốc, rồi tăng thành 11. Vậy A lần đầu có từ mã 1 bit khi nặng 11, sau phép đổi với E; E xuống độ sâu 2.

**Kiểm tra lại.** Sau Câu (b), tổng Kraft là $\tfrac12+\tfrac14+\tfrac18+2\cdot\tfrac1{16}=1$, và mỗi nút trong nặng bằng tổng hai con: $(\mathrm D,\mathrm B)=2+2=4$, $(\mathrm C,\#4)=2+4=6$, $\#8=6+7=13$, gốc $=10+13=23$. Ở Câu (c), danh sách cuối D2, B2, C2, (D, B)4, (C, #4)6, E10, A11, (#5, E)16, gốc 27 không giảm, và $16=6+10$, $27=11+16$.
:::

::: exercise Bài tập 10.13 (Giải mã số học bốn chữ; CMU-A1, bài 3, tr. 1)
Mô hình tĩnh $p(\mathrm a)=0{,}1$, $p(\mathrm b)=0{,}2$, $p(\mathrm c)=0{,}7$ theo thứ tự a, b, c, nên $F(\mathrm a)=0$, $F(\mathrm b)=0{,}1$, $F(\mathrm c)=0{,}3$. Dòng `01001110110` là mã số học của một thông điệp bốn chữ; độ dài 4 được truyền kèm (Nhận xét 10.4, thành phần 4).

- (a) Giải mã dòng bit.
- (b) Mã độ dài cố định 2 bit mỗi chữ tốn 8 bit, trong khi entropy của mô hình khoảng $1{,}157$ bit mỗi chữ. Giải thích vì sao dòng bit dài hơn 8 bit.
:::

::: hint
Đổi dòng bit thành số: $0{,}01001110110_2=630/2048$.
:::

::: solution
**Câu (a).** $\zeta=630/2048=0{,}3076171875$. Bộ giải mã của Thuật toán 10.32 chạy bốn lượt rồi dừng, thay cho bước dừng ở `EOS`; mỗi lượt tìm khoảng ký hiệu chứa $\zeta$ rồi đưa về $[0;1)$ bằng $\zeta\gets(\zeta-F(s))/p_s$, cho giá trị $\zeta$ của hàng sau.

| $\zeta$ | khoảng chứa $\zeta$ | chữ |
|---|---|---|
| $0{,}30762$ | $[0{,}3;\,1)$ | c |
| $0{,}01088$ | $[0;\,0{,}1)$ | a |
| $0{,}10882$ | $[0{,}1;\,0{,}3)$ | b |
| $0{,}04408$ | $[0;\,0{,}1)$ | a |

Thông điệp là caba. Khoảng chuỗi lần lượt là $[0{,}3;\,1)$, $[0{,}3;\,0{,}37)$, $[0{,}307;\,0{,}321)$ và $[0{,}307;\,0{,}3084)$, với độ rộng cuối $0{,}7\cdot0{,}1\cdot0{,}2\cdot0{,}1=0{,}0014$.

**Câu (b).** Theo Mệnh đề 10.31(b),
$$
\begin{aligned}
I(\mathrm{caba})&=-\log_20{,}0014\\
&\approx0{,}51+3{,}32\\
&\quad+2{,}32+3{,}32\\
&\approx9{,}48\ \text{bit}.
\end{aligned}
$$
Hai chữ a và một chữ b có xác suất nhỏ nên góp phần lớn của tổng. Theo Định lý 10.34(c), mọi chuỗi bit có khoảng mã nằm trong khoảng chuỗi dài ít nhất $I(\mathrm{caba})$, tức ít nhất 10 bit, hơn 8 bit. CHỌN-ĐIỂM dùng $\lambda=\lceil9{,}48\rceil+1=11$ bit, đúng độ dài của dòng. Entropy chỉ chặn số bit trung bình: với thông điệp bốn chữ độc lập theo mô hình, Hệ quả 10.35 cho số bit kỳ vọng dưới $4H+2\approx6{,}63$, ít hơn 8, còn caba là thông điệp ít gặp, với xác suất $0{,}0014$.

**Kiểm tra lại.** Mã hóa lại caba bằng CHỌN-ĐIỂM: trung điểm $0{,}307+0{,}0007=0{,}3077$, nhân $2^{11}$ được $630{,}17$, phần nguyên $630$ viết 11 bit là `01001110110`, đúng dòng của đề. Ngoài ra $\lambda=11<I(\mathrm{caba})+2\approx11{,}48$.
:::

## Mức vận dụng

::: exercise Bài tập 10.14 (Entropy có điều kiện của xích Markov hai trạng thái; CMU-A1, bài 1, tr. 1; định nghĩa: CMU 15-499, *Data Compression*, trang chiếu 15)
Một dòng điểm ảnh $X_1X_2\cdots$ nhận giá trị trắng ($\mathrm w$) hoặc đen ($\mathrm b$) và là xích Markov với xác suất chuyển

- $\Pr[X_{t+1}=\mathrm w\mid X_t=\mathrm w]=0{,}9$, $\Pr[X_{t+1}=\mathrm b\mid X_t=\mathrm w]=0{,}1$;
- $\Pr[X_{t+1}=\mathrm w\mid X_t=\mathrm b]=0{,}2$, $\Pr[X_{t+1}=\mathrm b\mid X_t=\mathrm b]=0{,}8$.

Xích này cho một mô hình bậc 1 (Định nghĩa 10.3): phân phối của $X_{t+1}$ chỉ phụ thuộc $X_t$. Entropy có điều kiện (conditional entropy) là
$$
H(X_{t+1}\mid X_t)=\sum_{x}\Pr[X_t=x]\,H(X_{t+1}\mid X_t=x),
$$
trong đó $H(X_{t+1}\mid X_t=x)$ là entropy của phân phối của $X_{t+1}$ khi biết $X_t=x$.

- (a) Tìm phân phối dừng $(\pi_{\mathrm w},\pi_{\mathrm b})$, tức phân phối của $X_t$ không đổi theo $t$.
- (b) Tính $H(X_{t+1}\mid X_t)$ khi $X_t$ có phân phối dừng.
- (c) Tính entropy $H(X_t)$ theo phân phối dừng và tỷ số $H(X_t)/H(X_{t+1}\mid X_t)$, tức số lần giảm khi dùng entropy có điều kiện thay cho entropy không điều kiện.
:::

::: hint
Phân phối dừng là nghiệm của $\pi=\pi P$, với $P$ là ma trận xác suất chuyển, cùng điều kiện tổng hai xác suất bằng 1.
:::

::: solution
**Câu (a).** Từ $\pi_{\mathrm w}=0{,}9\,\pi_{\mathrm w}+0{,}2\,\pi_{\mathrm b}$ suy ra $0{,}1\,\pi_{\mathrm w}=0{,}2\,\pi_{\mathrm b}$, tức $\pi_{\mathrm w}=2\pi_{\mathrm b}$. Cùng với $\pi_{\mathrm w}+\pi_{\mathrm b}=1$ được $\pi_{\mathrm w}=2/3$, $\pi_{\mathrm b}=1/3$.

**Câu (b).** Hai entropy theo trạng thái trước là

- $H(X_{t+1}\mid X_t=\mathrm w)=-0{,}9\log_20{,}9-0{,}1\log_20{,}1\approx0{,}469$ bit;
- $H(X_{t+1}\mid X_t=\mathrm b)=-0{,}2\log_20{,}2-0{,}8\log_20{,}8\approx0{,}722$ bit.

Do đó
$$
\begin{aligned}
H(X_{t+1}\mid X_t)&\approx\tfrac23\cdot0{,}469+\tfrac13\cdot0{,}722\\
&\approx0{,}553\ \text{bit}.
\end{aligned}
$$

**Câu (c).** $H(X_t)=\tfrac23\log_2\tfrac32+\tfrac13\log_23\approx0{,}918$ bit, nên tỷ số là $0{,}918/0{,}553\approx1{,}66$. Theo Định nghĩa 10.7, lượng tin dưới mô hình bậc 1 cộng $-\log_2\Pr[X_{t+1}=x_{t+1}\mid X_t=x_t]$ trên từng vị trí. Khi $X_t$ có phân phối dừng, kỳ vọng của mỗi số hạng là $H(X_{t+1}\mid X_t)\approx0{,}553$ bit, còn mô hình bậc 0 với phân phối $(\tfrac23,\tfrac13)$ cho $H(X_t)\approx0{,}918$ bit mỗi điểm ảnh.

**Kiểm tra lại.** Hai phương trình dừng: $0{,}1\cdot\tfrac23=0{,}2\cdot\tfrac13=\tfrac1{15}$, và $0{,}1\cdot\tfrac23+0{,}8\cdot\tfrac13=\tfrac13=\pi_{\mathrm b}$. Entropy có điều kiện $0{,}553$ là trung bình có trọng số của $0{,}469$ và $0{,}722$, nên nằm giữa hai số đó.
:::

## Thực hành

Năm nhiệm vụ dưới đây chạy gói mã `materials/lec-10/code/` ([tải `code.zip`](materials/lec-10/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp [`practice-README.md`](materials/lec-10/code/practice-README.md) liệt kê các tệp và các hàm của ghi chú, và `python3 check_practice.py` kiểm mọi con số của ghi chú. Tệp `huffman.py` chứa DỰNG-MÃ, thuật toán Huffman tĩnh, tổng Kraft, phép kiểm điều kiện tiền tố và mọi cách đọc một dòng bit; `huffman_thich_nghi.py` chứa lớp `Cay`, CẬP-NHẬT-CÂY có bộ đếm, phép dựng cây theo thứ tự lấy ra khỏi heap và phép kiểm tính chất anh em; `ma_so_hoc.py` chứa mã số học với số thực, khoảng chuỗi, bộ giải mã dừng sau $n$ ký hiệu và chuỗi bit ngắn nhất trong một khoảng; `ma_so_nguyen.py` chứa mã số học nguyên và cận của Mệnh đề 10.41; `du_lieu.py` chứa dữ liệu các ví dụ của ghi chú.

::: exercise Bài tập 10.15 (Kiểm giải mã duy nhất bằng máy; CMU-A1, bài 2, tr. 1)
Mã một-ngôi a = `1`, b = `10`, c = `100`, d = `1000` là mã của lời giải Bài tập 10.9 với $k=4$.

- (a) Dùng `la_ma_tien_to` và `tong_kraft` của `huffman.py` kiểm điều kiện tiền tố và tính tổng Kraft của mã.
- (b) Với mọi thông điệp dài từ 1 đến 6 ký hiệu, nối các từ mã thành dòng bit rồi đếm bằng `moi_cach_doc` số thông điệp cho cùng dòng bit đó; in số thông điệp và số cách đọc lớn nhất. Làm như vậy với mã a = `1`, b = `01`, c = `101`, d = `011` của Mục 1.1 (`MA_ABCD` trong `du_lieu.py`).
- (c) In mọi cách đọc dòng `110100` dưới mã một-ngôi.
:::

::: hint
`moi_cach_doc(ma, bit)` trả danh sách mọi thông điệp $x$ có $c^*(x)$ bằng `bit`.
:::

::: solution
```python
import itertools
from du_lieu import MA_ABCD
from huffman import la_ma_tien_to, moi_cach_doc, tong_kraft

ma = {"a": "1", "b": "10", "c": "100", "d": "1000"}
print(la_ma_tien_to(ma), tong_kraft([len(u) for u in ma.values()]))
for c in (ma, MA_ABCD):
    so_cach = [len(moi_cach_doc(c, "".join(c[s] for s in x)))
               for n in range(1, 7) for x in itertools.product(c, repeat=n)]
    print(len(so_cach), max(so_cach))
print(moi_cach_doc(ma, "110100"))
```

Chương trình in:

```text
False 15/16
5460 1
5460 233
[['a', 'b', 'c']]
```

**Câu (a).** Mã một-ngôi không là mã tiền tố, và tổng Kraft là $\tfrac{15}{16}=1-2^{-4}$, như Bài tập 10.9 với $k=4$.

**Câu (b).** Có $4+4^2+\cdots+4^6=5\,460$ thông điệp. Dưới mã một-ngôi, mỗi dòng bit chỉ có một cách đọc, khớp tính giải mã duy nhất của Bài tập 10.9 trên các thông điệp này. Dưới mã a, b, c, d của Mục 1.1, có dòng bit đọc được theo 233 cách, dù mã đó cũng có tổng Kraft 1.

**Câu (c).** Dòng `110100` chỉ đọc được là abc, như Câu (b) của Bài tập 10.9.

**Kiểm tra lại.** $\tfrac12+\tfrac14+\tfrac18+\tfrac1{16}=\tfrac{15}{16}$, và $\sum_{n=1}^{6}4^n=(4^7-4)/3=5\,460$.
:::

::: exercise Bài tập 10.16 (Duyệt mọi bộ độ dài cho Bài tập 10.11; CMU-A1, bài 4B, tr. 1)
Với $\gamma=2$ và $\gamma=3$, duyệt mọi bộ $2^\gamma$ độ dài không giảm lấy trong $\{1,\ldots,\gamma+4\}$ có tổng Kraft không quá 1 và có độ dài nhỏ nhất dưới $\gamma$. Với mỗi bộ, dựng mã bằng `dung_ma`, kiểm điều kiện tiền tố bằng `la_ma_tien_to`, rồi đếm các từ mã vượt $\gamma$ bit. In số bộ theo số đếm đó.
:::

::: hint
Hàm `combinations_with_replacement` của `itertools` sinh mọi bộ độ dài không giảm từ một dãy giá trị.
:::

::: solution
```python
import itertools
from collections import Counter
from huffman import dung_ma, la_ma_tien_to, tong_kraft

for g in (2, 3):
    dem = Counter()
    for bo in itertools.combinations_with_replacement(range(1, g + 5), 2 ** g):
        if tong_kraft(bo) <= 1 and bo[0] < g:          # có mã tiền tố, có từ mã ngắn
            assert la_ma_tien_to(dung_ma(dict(enumerate(bo))))
            dem[sum(l > g for l in bo)] += 1
    print(g, dict(sorted(dem.items())))
```

Chương trình in:

```text
2 {2: 10, 3: 20}
3 {2: 10, 3: 36, 4: 114, 5: 241, 6: 323, 7: 240}
```

Theo Định lý 10.11(b), mỗi bộ có tổng Kraft không quá 1 là bộ độ dài của một mã tiền tố, và `dung_ma` dựng đúng mã đó. Với cả hai giá trị $\gamma$, số đếm nhỏ nhất là 2, như Bài tập 10.11, và có 10 bộ đạt đúng 2, nên cận chặt. Với $\gamma=3$, số đó lớn nhất là 7, khi mọi từ mã trừ từ mã ngắn đều dài hơn 3 bit.

**Kiểm tra lại.** Với $\gamma=2$, mọi bộ có dạng $(1,\ell_2,\ell_3,\ell_4)$, vì hai độ dài 1 đã cho tổng Kraft 1. Bộ có đúng hai độ dài lớn hơn 2 là $(1,2,\ell_3,\ell_4)$ với $3\le\ell_3\le\ell_4\le6$, tổng Kraft không quá $\tfrac12+\tfrac14+\tfrac18+\tfrac18=1$; có $\binom{5}{2}=10$ cặp $(\ell_3,\ell_4)$. Bộ có ba độ dài lớn hơn 2 là $(1,\ell_2,\ell_3,\ell_4)$ với $3\le\ell_2\le\ell_3\le\ell_4\le6$; có $\binom{6}{3}=20$ bộ.
:::

::: exercise Bài tập 10.17 (Mười sáu cách gán bit trên cây A–E; NG, Chương 3, tr. 34–37, 62–63)
- (a) Dựng lại cây của Ví dụ 10.8 bằng `dung_cay_huffman` của `huffman_thich_nghi.py`, với các lá theo thứ tự E, D, C, B, A. Trong cây này, `cay.con[u][0]` là con lấy ra trước của nút trong `u`. Viết hàm đọc từ mã theo quy tắc của Bài tập 10.8 (ở mỗi nút trong, con lấy ra trước nhận bit 0) và in mã.
- (b) Lật lựa chọn ở mọi tập con các nút trong; in số mã, số mã khác nhau và tập các tổng số bit, và kiểm mọi mã là mã tiền tố.
- (c) Kiểm mã do `dung_ma` cho từ bộ độ dài $(1,3,3,3,3)$ nằm trong các mã ở Câu (b).
:::

::: hint
`cay.la[s]` là chỉ số lá của ký hiệu `s`, `cay.cha[v]` là chỉ số cha của nút `v`, và gốc có `cay.cha` bằng `None`.
:::

::: solution
```python
import itertools
from du_lieu import SO_DEM_AE, THU_TU_AE
from huffman import chi_phi, dung_ma, la_ma_tien_to
from huffman_thich_nghi import dung_cay_huffman

cay = dung_cay_huffman([SO_DEM_AE[s] for s in THU_TU_AE], THU_TU_AE)

def doc_ma(s, lat=()):
    """Từ mã của s: con lấy ra trước nhận bit 0, trừ khi cha nằm trong lat."""
    bit, v = "", cay.la[s]
    while cay.cha[v] is not None:
        u = cay.cha[v]
        bit = str(int((v != cay.con[u][0]) != (u in lat))) + bit
        v = u
    return bit

print({s: doc_ma(s) for s in "ABCDE"})
trong = [i for i, c in enumerate(cay.con) if c]
moi_ma = [{s: doc_ma(s, lat) for s in "ABCDE"}
          for r in range(5) for lat in itertools.combinations(trong, r)]
print(len(moi_ma), len({tuple(m.values()) for m in moi_ma}),
      {chi_phi(m, SO_DEM_AE) for m in moi_ma}, all(map(la_ma_tien_to, moi_ma)))
print(dung_ma({s: len(c) for s, c in moi_ma[0].items()}) in moi_ma)
```

Chương trình in:

```text
{'A': '0', 'B': '111', 'C': '110', 'D': '101', 'E': '100'}
16 16 {87} True
True
```

**Câu (a).** Mã A = `0`, E = `100`, D = `101`, C = `110`, B = `111` khớp Câu (a) của Bài tập 10.8.

**Câu (b).** Bốn nút trong cho $2^4=16$ cách chọn và 16 mã khác nhau; mọi mã là mã tiền tố và tốn 87 bit, như Câu (b) của Bài tập 10.8.

**Câu (c).** Mã của DỰNG-MÃ, tức bảng mã NG tr. 36, là một trong 16 mã đó.

**Kiểm tra lại.** Số tập con của bốn nút trong là $\sum_{r=0}^{4}\binom4r=16$, bằng số mã in ra; mỗi mã có tổng số bit $15\cdot1+24\cdot3=87$.
:::

::: exercise Bài tập 10.18 (Tăng A tới khi A có từ mã 1 bit; NG, Chương 4, tr. 68–72)
Bắt đầu từ cây của Ví dụ 10.11 (`cay_vi_du_10_11()` trong `du_lieu.py`), chạy CẬP-NHẬT-CÂY với $s=\mathrm A$ cho tới khi A có từ mã 1 bit. Sau mỗi lần, dùng `cap_nhat_cay_co_dem` in trọng số mới của A, số lượt (số lần gọi NÚT-CUỐI-KHỐI), số lần ĐỔI-NÚT, độ dài từ mã của A, B, C, D, E và kết quả của `kiem_anh_em`. Cuối cùng, so chi phí của cây với chi phí của mã Huffman tĩnh trên cùng các trọng số lá.
:::

::: hint
`do_dai_ma(cay)` trả từ điển ký hiệu → độ dài từ mã; `BoDem()` đếm số lần gọi theo tên hàm.
:::

::: solution
```python
from bo_dem import BoDem
from du_lieu import cay_vi_du_10_11
from huffman import chi_phi, huffman
from huffman_thich_nghi import cap_nhat_cay_co_dem, do_dai_ma, kiem_anh_em

cay = cay_vi_du_10_11()
while do_dai_ma(cay)["A"] > 1:
    bo_dem = BoDem()
    cap_nhat_cay_co_dem(cay, "A", bo_dem)
    d = do_dai_ma(cay)
    print(cay.w[cay.la["A"]], bo_dem["nut_cuoi_khoi"], bo_dem["doi_nut"],
          "".join(str(d[s]) for s in "ABCDE"), kiem_anh_em(cay))
w = {s: cay.w[cay.la[s]] for s in "ABCDE"}
print(w, chi_phi(do_dai_ma(cay), w), chi_phi(huffman(w, list("ABCDE")), w))
```

Chương trình in:

```text
2 3 0 33331 True
3 3 1 33331 True
4 3 0 33331 True
5 2 2 24341 True
6 2 0 24341 True
7 2 1 24341 True
8 2 0 24341 True
9 2 0 24341 True
10 2 0 24341 True
11 1 1 14342 True
{'A': 11, 'B': 2, 'C': 2, 'D': 2, 'E': 10} 53 53
```

Cột thứ tư ghi năm độ dài từ mã theo thứ tự A, B, C, D, E.

- Bốn dòng đầu là lần tăng A từ 1 lên 2 ở Mục 3.2 và ba lần tăng của Ví dụ 10.12, 10.13.
- Dòng thứ năm và thứ sáu khớp Câu (a), (b) của Bài tập 10.12: không đổi, rồi một phép đổi với anh em (C, #4), độ dài giữ 24341.
- Ba lần tăng tiếp không có phép đổi; lần tăng 10 lên 11 có một phép đổi, với E, và cho A từ mã 1 bit, như Câu (c) của Bài tập 10.12. Mười lần tăng có năm phép đổi.

Số lượt của mỗi lần bằng độ dài từ mã mới của A: mỗi lượt xử lý một nút trên đường từ lá A lên gốc, và các phép đổi mang cả cây con chứa A theo. Sau mọi lần, `kiem_anh_em` cho `True`, đúng Định lý 10.25.

**Kiểm tra lại.** Chi phí của cây cuối là $11\cdot1+10\cdot2+2\cdot3+2\cdot4+2\cdot4=53$, bằng chi phí của mã Huffman tĩnh trên A11, B2, C2, D2, E10. Theo Định lý 10.25 và 10.22, cây sau mọi lần cập nhật là cây Huffman, nên hai chi phí bằng nhau.
:::

::: exercise Bài tập 10.19 (Giải mã caba bằng máy và mã lại bằng số nguyên; CMU-A1, bài 3, tr. 1)
- (a) Dùng `giai_ma_n` của `ma_so_hoc.py` giải mã dòng `01001110110` của Bài tập 10.13 với độ dài 4 và in bốn giá trị $\zeta$; tính khoảng chuỗi và lượng tin của caba bằng `khoang_chuoi` và `luong_tin`.
- (b) In chuỗi bit do `ma_hoa_so_hoc` cho caba và chuỗi bit ngắn nhất có khoảng mã nằm trong khoảng chuỗi (`chuoi_ngan_nhat`).
- (c) Mô hình nguyên a 1, b 2, c 7 của Ví dụ 10.20 cho đúng các xác suất của Bài tập 10.13. Mã hóa caba bằng `ma_hoa_nguyen` với $R=16$, giải mã lại bằng `giai_ma_nguyen` và so độ dài dòng bit với cận của Mệnh đề 10.41(b) (`can_menh_de_10_41`).
:::

::: hint
Mô hình số thực dựng bằng `mo_hinh_so_thuc` của `du_lieu.py` từ từ điển xác suất kiểu `Fraction`; mô hình nguyên là `F_CBB`, `G_CBB`, `N_CBB`.
:::

::: solution
```python
from fractions import Fraction
from du_lieu import F_CBB, G_CBB, N_CBB, mo_hinh_so_thuc
from ma_so_hoc import chuoi_ngan_nhat, giai_ma_n, khoang_chuoi, luong_tin, ma_hoa_so_hoc
from ma_so_nguyen import can_menh_de_10_41, giai_ma_nguyen, ma_hoa_nguyen

p, F = mo_hinh_so_thuc({"a": Fraction(1, 10), "b": Fraction(2, 10), "c": Fraction(7, 10)})
x, cac_zeta = giai_ma_n(Fraction(0b01001110110, 2 ** 11), p, F, 4)
print("".join(x), [round(float(z), 5) for z in cac_zeta[:4]])
a, w = khoang_chuoi("caba", p, F)
print(float(a), float(w), round(luong_tin("caba", p), 2))
print(ma_hoa_so_hoc("caba", p, F), chuoi_ngan_nhat(a, w))
bit = ma_hoa_nguyen("caba", G_CBB, F_CBB, N_CBB)
print(bit, giai_ma_nguyen(bit, G_CBB, F_CBB, N_CBB, 4),
      round(can_menh_de_10_41("caba", F_CBB, N_CBB)[2], 2))
```

Chương trình in:

```text
caba [0.30762, 0.01088, 0.10882, 0.04408]
0.307 0.0014 9.48
01001110110 01001110101
01001110101 caba 11.48
```

**Câu (a).** Thông điệp và bốn giá trị $\zeta$ khớp bảng của Bài tập 10.13; khoảng chuỗi là $[0{,}307;\,0{,}3084)$ và $I(\mathrm{caba})\approx9{,}48$ bit.

**Câu (b).** CHỌN-ĐIỂM cho đúng dòng của đề. Chuỗi ngắn nhất `01001110101` cũng dài 11 bit: Định lý 10.34(c) chỉ cho cận dưới 10 bit, và không khoảng mã 10 bit nào lọt vào khoảng chuỗi.

**Câu (c).** Bộ mã nguyên phát 11 bit `01001110101`, khác hai bit cuối so với dòng của CHỌN-ĐIỂM, và bộ giải mã nguyên trả lại caba. Độ dài 11 nằm dưới cận $11{,}48$ của Mệnh đề 10.41(b).

**Kiểm tra lại.** Bội nhỏ nhất của $2^{-10}$ không nhỏ hơn $0{,}307$ là $315/1024\approx0{,}30762$, và $316/1024\approx0{,}30859>0{,}3084$, nên không khoảng mã 10 bit nào nằm trong khoảng chuỗi. Chuỗi `01001110101` biểu diễn $629/2048\approx0{,}30713$, và $630/2048\le0{,}3084$, nên khoảng mã của nó nằm trong $[0{,}307;\,0{,}3084)$.
:::

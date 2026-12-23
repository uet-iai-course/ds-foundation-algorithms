# Bài tập Bài 01 — Bài toán dữ liệu lớn và mô hình thuật toán

Các bài tập củng cố 01.10–01.11 dưới đây lấy từ mục bài tập §1.2.4 của sách *Mining of Massive Datasets* (ấn bản 3) của Leskovec, Rajaraman và Ullman (viết tắt MMDS), kèm gợi ý và lời giải. Số hiệu và ký hiệu theo [ghi chú Bài 01](material-viewer.html?doc=materials/lec-01/lecture-note.md&deck=lecture-01-bai-toan-du-lieu-lon-va-mo-hinh-thuat-toan.html), nơi Bài tập 01.1–01.9 đứng ngay sau các mục. Hai bài 01.10 và 01.11 dùng mô hình lưu trú không phối hợp và bất đẳng thức Markov của phần đọc thêm "Mẫu trùng ngẫu nhiên và suy luận" (Định nghĩa 01.21 – Nhận xét 01.26), và là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 01](lecture-01-bai-toan-du-lieu-lon-va-mo-hinh-thuat-toan.html).

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Đặc tả một bài toán dữ liệu bằng đầu vào, đầu ra và ngân sách tài nguyên (Mục 1) | 01.1, 01.2 | — |
| 2. Tính số khối và số lần truyền khối của các lượt quét (Mục 2) | 01.3 | — |
| 3. Chứng minh thuật toán xét mọi cặp trả đúng tập $R$ và đếm chi phí của nó (Mục 3) | 01.4, 01.5 | — |
| 4. Chứng minh bước xác minh trả đủ $R$ khi và chỉ khi $R\subseteq A$ (Mục 4) | 01.6 | — |
| 5. Gắn mỗi giới hạn tài nguyên với nhóm bài xử lý nó (Mục 5) | 01.7, 01.8 | — |
| Phần đọc thêm: tính kỳ vọng số biến cố trùng ngẫu nhiên, chỉ ra chỗ dùng độc lập và chỗ dùng tuyến tính của kỳ vọng, chặn xác suất có ít nhất một biến cố trùng bằng kỳ vọng (bất đẳng thức Markov) | 01.9 | 01.10, 01.11 |

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 01.10 (Thay đổi quy mô và tiêu chuẩn trùng; MMDS, Bài 1.2.1, §1.2.4, tr. 8)
Dùng mô hình lưu trú không phối hợp của Định nghĩa 01.21 với $P=10^9$ người, $T=1000$ ngày, $H=10^5$ khách sạn và $q=0{,}01$; với các số này, Ví dụ 01.12 cho $\mathbb E[X]=249\,749{,}99975025$. Tính kỳ vọng số biến cố trùng nếu áp dụng **từng thay đổi riêng** dưới đây, các số khác giữ nguyên.

- (a) Số ngày quan sát tăng lên $2000$.
- (b) Số người được quan sát tăng lên $2\cdot10^9$, và vì vậy có $2\cdot10^5$ khách sạn.
- (c) Chỉ báo một cặp người khi họ ở cùng một khách sạn trong ba ngày khác nhau; khách sạn có thể khác nhau giữa các ngày, điều kiện trùng xét trong từng ngày.

Với mỗi câu, ghi số phép thử, xác suất của một phép thử, kỳ vọng, và điều Hệ quả 01.25 cho biết.
:::

::: hint
Ở Câu (a), (b), phép thử vẫn như Định nghĩa 01.22 và chỉ các số đổi. Ở Câu (c), một phép thử là một cặp người cùng một bộ ba ngày khác nhau; đếm các phép thử, tính xác suất của một phép thử bằng độc lập giữa các ngày, rồi cộng như chứng minh Mệnh đề 01.23.
:::

::: solution
**Câu (a).** Số phép thử $\binom{10^9}{2}\binom{2000}{2}=499\,999\,999\,500\,000\,000\cdot1\,999\,000$; xác suất mỗi phép thử vẫn là $p^2=10^{-18}$. Theo Mệnh đề 01.23,
$$
\begin{aligned}
\mathbb E[X_a]&=\binom{10^9}{2}\binom{2000}{2}10^{-18}\\
&=999\,499{,}9990005\\
&\approx999\,500 .
\end{aligned}
$$
So với Ví dụ 01.12, kỳ vọng nhân với $\binom{2000}{2}/\binom{1000}{2}=1\,999\,000/499\,500=3998/999\approx4{,}002$, lớn hơn 4 một chút vì $999\cdot4=3996<3998$.

**Câu (b).** Xác suất trùng trong một ngày đổi thành $p=q^2/H=10^{-4}/(2\cdot10^5)=5\cdot10^{-10}$, nên $p^2=2{,}5\cdot10^{-19}$. Số cặp người là $\binom{2\cdot10^9}{2}$, số cặp ngày vẫn $\binom{1000}{2}=499\,500$. Theo Mệnh đề 01.23,
$$
\begin{aligned}
\mathbb E[X_b]&=\binom{2\cdot10^9}{2}\binom{1000}{2}\\
&\quad\cdot\left(5\cdot10^{-10}\right)^2\\
&=249\,749{,}999875125\\
&\approx249\,750 .
\end{aligned}
$$
Số cặp người tăng $\binom{2\cdot10^9}{2}/\binom{10^9}{2}=3\,999\,999\,998/999\,999\,999\approx4{,}000000002$ lần, lớn hơn 4 một chút, còn xác suất mỗi phép thử giảm đúng 4 lần. Vì vậy kỳ vọng nhân với khoảng $1+5\cdot10^{-10}$, gần như không đổi.

**Câu (c).** Một phép thử là một cặp người cùng một bộ ba ngày khác nhau; có $\binom{10^9}{2}\binom{1000}{3}$ phép thử, với $\binom{1000}{3}=166\,167\,000$. Theo độc lập giữa các ngày, xác suất trùng trong cả ba ngày là $p^3=10^{-27}$. Tính tuyến tính của kỳ vọng cho
$$
\begin{aligned}
\mathbb E[X_c]&=\binom{10^9}{2}\binom{1000}{3}10^{-27}\\
&=0{,}0830834999169165\\
&\approx0{,}0831 .
\end{aligned}
$$

**Điều Hệ quả 01.25 cho biết.** Ở Câu (a) và (b), kỳ vọng lớn hơn 1 nên cận $\Pr(X\ge1)\le\mathbb E[X]$ không cho thông tin. Ở Câu (c), xác suất có ít nhất một biến cố trùng ba ngày trong mô hình không phối hợp không quá $0{,}0831$. Kết luận này nói về dữ liệu sinh theo mô hình không phối hợp.

**Kiểm tra lại.** Câu (a): $249\,749{,}99975025\cdot3998/999=999\,499{,}9990005$. Câu (c): so với Ví dụ 01.12, số phép thử nhân với $\binom{1000}{3}/\binom{1000}{2}=998/3$ và xác suất mỗi phép thử nhân với $p=10^{-9}$, nên $249\,749{,}99975025\cdot\frac{998}{3}\cdot10^{-9}=0{,}0830834999169165$.
:::

## Mức vận dụng

::: exercise Bài tập 01.11 (Trùng tập mặt hàng; MMDS, Bài 1.2.2, §1.2.4, tr. 8)
Có thông tin mua sắm của $10^8$ người. Mỗi người đi siêu thị $100$ lần trong một năm và mỗi lần mua $10$ trong $1000$ mặt hàng mà siêu thị bán. Giả thuyết làm việc là một cặp khủng bố sẽ mua đúng cùng một tập $10$ mặt hàng vào một lần nào đó trong năm. Một hệ thống tìm các cặp người đã mua cùng một tập mặt hàng.

Đánh giá khả năng những người tìm được thực sự là khủng bố: lập mô hình nền, xác định một phép thử, tính kỳ vọng số biến cố trùng, rồi kết luận và nêu giả thiết mà kết luận cần.
:::

::: hint
Dựng mô hình nền theo cách của Định nghĩa 01.21: mỗi lần mua chọn đều một tập 10 mặt hàng, độc lập với các lần mua khác.
:::

::: solution
**Mô hình nền.** Như Định nghĩa 01.21 với hồ sơ lưu trú: mỗi lần mua chọn đều một trong $\binom{1000}{10}$ tập 10 mặt hàng, các lần mua của mọi người độc lập. Một giỏ là một tập: đổi thứ tự mua không tạo tập mới.

**Phép thử.** Một cặp người không thứ tự và một cặp gồm một lần mua của mỗi người; hai lần mua không cần có cùng số thứ tự. Có $\binom{10^8}{2}=4\,999\,999\,950\,000\,000$ cặp người và $100\cdot100=10^4$ cặp lần mua cho mỗi cặp người. Gọi $Y$ là số phép thử có hai tập mặt hàng bằng nhau.

**Xác suất một phép thử.** Cố định tập của lần mua thứ nhất; lần mua thứ hai chọn đúng tập đó với xác suất $1/\binom{1000}{10}$, với $\binom{1000}{10}=263\,409\,560\,461\,970\,212\,832\,400\approx2{,}634\times10^{23}$.

**Kỳ vọng.** Theo tính tuyến tính của kỳ vọng, như phần cộng trên mọi phép thử trong chứng minh Mệnh đề 01.23,
$$
\begin{aligned}
\mathbb E[Y]&=\frac{\binom{10^8}{2}\cdot10^4}{\binom{1000}{10}}\\
&\approx0{,}000189818469\\
&\approx1{,}90\times10^{-4}.
\end{aligned}
$$

**Xác suất có ít nhất một trùng ngẫu nhiên.** $Y$ nhận giá trị nguyên không âm, nên theo Hệ quả 01.25, $\Pr(Y\ge1)\le\mathbb E[Y]\approx1{,}90\times10^{-4}$.

**Kết luận và giả thiết cần.** Nhận xét 01.26 khuyên chỉ tìm những mẫu hiếm đến mức khó xuất hiện trong dữ liệu ngẫu nhiên. Trùng tập mặt hàng thuộc loại này: kỳ vọng số trùng ngẫu nhiên chỉ khoảng $1{,}90\times10^{-4}$, so với khoảng $249\,750$ biến cố trùng của hồ sơ lưu trú (Ví dụ 01.12). Vì xác suất có ít nhất một trùng ngẫu nhiên không quá $1{,}90\times10^{-4}$, nếu có ít nhất một cặp khủng bố thật mua đúng như giả thuyết làm việc thì trong mô hình nền một cặp tìm được gần như chắc chắn không do ngẫu nhiên.

Để nói xác suất một cặp tìm được thật sự là khủng bố, cần thêm tỷ lệ nền và mô hình mua hàng của nhóm cần tìm; $\mathbb E[Y]$ không cho hai thông tin đó. Lần mua thực cũng không nhất thiết chọn đều và độc lập, nên giả thiết của mô hình nền phải được kiểm trước khi áp dụng kết luận cho dữ liệu thật.

**Kiểm tra lại.** $\binom{1000}{10}<1000^{10}/10!=10^{30}/3\,628\,800\approx2{,}756\times10^{23}$, nên $\mathbb E[Y]>4{,}99999995\times10^{19}/(2{,}756\times10^{23})\approx1{,}814\times10^{-4}$, cùng bậc và nhỏ hơn một chút so với $1{,}898\times10^{-4}$.
:::

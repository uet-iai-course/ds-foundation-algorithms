# Bài 10 — Nén dữ liệu không mất thông tin

Mã ASCII ghi mỗi ký tự bằng 8 bit, dù có chữ xuất hiện hàng trăm lần và có chữ chỉ xuất hiện một lần. Câu hỏi trung tâm của chương: khi biết ký hiệu nào hay gặp, một tệp có thể ghi bằng ít bit nhất là bao nhiêu mà vẫn đọc lại đúng từng ký hiệu? Chúng ta trả lời bằng năm đối tượng:

- mã mà không từ mã nào là phần đầu của từ mã khác, vẽ được thành cây, cùng giới hạn của độ dài các từ mã;
- lượng tin của một thông điệp, đo bằng bit, làm cận dưới cho mọi mã như vậy;
- thuật toán Huffman, ghép dần hai ký hiệu ít gặp nhất, cho mã ngắn nhất khi bảng tần suất cố định;
- cây Huffman được sửa sau từng ký hiệu, để nén một lượt mà không gửi bảng tần suất;
- mã số học (arithmetic coding), biểu diễn cả thông điệp bằng một khoảng con của $[0;1)$, cài bằng số nguyên có số bit cố định.

[Bộ trang chiếu Bài 10](lecture-10-nen-du-lieu-khong-mat-thong-tin.html) trình bày cùng chủ đề; [tệp bài tập Bài 10](material-viewer.html?doc=materials/lec-10/exercises.md&deck=lecture-10-nen-du-lieu-khong-mat-thong-tin.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Đặc tả hai bài toán nén và tính lượng tin của một thông điệp (Mục 1).
2. Dựng mã tiền tố bằng bất đẳng thức Kraft và chặn độ dài trung bình bằng entropy (Mục 2).
3. Chạy thuật toán Huffman bằng cấu trúc heap và chứng minh mã Huffman tối ưu (Mục 2).
4. Cập nhật cây Huffman thích nghi và chứng minh phép tăng–đổi giữ tính chất anh em (Mục 3).
5. Mã hóa bằng khoảng chuỗi và chặn độ dài của mã số học (Mục 4).
6. Chạy bộ mã số học nguyên với chuẩn hóa, bit chờ và điều kiện trên số đếm (Mục 5).

<!-- note-topic-id: lec-10-topic-01 -->
## Kiến thức tiên quyết

Số hiệu `08.k` chỉ ghi chú Bài 08; tương tự với `01.k`, `09.k`. CTDL là học phần Cấu trúc dữ liệu và giải thuật. NG, CMU, EE398A là ba tài liệu đầu của danh mục cuối chương.

- **Thuật toán dòng một lượt** (Định nghĩa 08.1). Thuật toán đọc mỗi phần tử đúng một lần và cập nhật trạng thái sau mỗi phần tử.
- **Số bit của một giá trị** (Toán rời rạc). Để đánh số $k$ giá trị bằng $0,\ldots,k-1$ cần $\lceil\log_2k\rceil$ bit.
- **Bảo đảm của Count-Min** (Định lý 09.27). Bảng Count-Min ước lượng tần suất trên dòng với sai số một phía, bằng bộ nhớ không phụ thuộc độ dài dòng.
- **Cây nhị phân** (CTDL). Độ sâu của một nút là số cạnh từ gốc tới nút. Cây nhị phân *đầy đủ* (full binary tree) có mọi nút trong đúng hai con; nếu có $k$ lá thì có $k-1$ nút trong.
- **Cấu trúc heap** (CTDL). Trên heap nhỏ nhất $q$ phần tử, VUN-HEAP dựng heap tốn $O(q)$; LẤY-ĐỈNH lấy ra phần tử có khóa nhỏ nhất và ĐẨY-VÀO chèn một phần tử, mỗi phép tốn $O(\log q)$.
- **Xác suất rời rạc** (Xác suất). Kỳ vọng của tổng bằng tổng các kỳ vọng; xác suất của một chuỗi ký hiệu độc lập bằng tích các xác suất.
- **Logarit và phần nguyên** (Giải tích 1). Với mọi $\xi>0$, $\ln\xi\le\xi-1$, dấu bằng khi và chỉ khi $\xi=1$. Với số thực $\upsilon$, $\upsilon\le\lceil\upsilon\rceil<\upsilon+1$ và $\upsilon-1<\lfloor\upsilon\rfloor\le\upsilon$.
- **Phân số nhị phân** (Toán rời rạc). Chuỗi bit $b_1\cdots b_\ell$ biểu diễn số $\sum_{i=1}^{\ell}b_i2^{-i}$, một bội của $2^{-\ell}$ trong $[0;1)$.
- **Nguyên lý Dirichlet** (Toán rời rạc). Không có đơn ánh từ tập $A$ vào tập $B$ khi $\lvert A\rvert>\lvert B\rvert$.
- **Bất biến vòng lặp** (chứng minh Mệnh đề 01.12). Bất biến đúng trước lượt đầu, được giữ qua mỗi lượt và cho kết luận khi vòng lặp dừng.

**Câu hỏi ôn nhanh.**

1. Năm giá trị khác nhau cần bao nhiêu bit nếu mọi giá trị dùng cùng số bit?
2. Một heap có 5 phần tử. Sau hai lần LẤY-ĐỈNH và một lần ĐẨY-VÀO, heap còn bao nhiêu phần tử?
3. Tính $\log_2(1/8)$ và $\lfloor 2^5\cdot0{,}45\rfloor$.

::: solution Lời giải câu hỏi ôn nhanh
1. $\lceil\log_25\rceil=3$ bit, vì $2^2=4<5\le8=2^3$.
2. $5-2+1=4$ phần tử.
3. $\log_2(1/8)=-3$; $2^5\cdot0{,}45=14{,}4$, nên phần nguyên là $14$.
:::

## Bảng ký hiệu

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $\Sigma$; $s$; $k$ | bảng chữ cái; một ký hiệu; $k=\lvert\Sigma\rvert$ | thứ tự cố định; $k\ge2$ |
| $x=x_1\cdots x_n$ | thông điệp có $n$ ký hiệu | $x_t\in\Sigma$ |
| $c$; $c(s)$; $\ell_s$ | mã ký hiệu; từ mã của $s$; độ dài từ mã | $c:\Sigma\to\{0,1\}^+$; $\ell_s\ge1$ |
| $f_s$ | số đếm của $s$ | số nguyên không âm |
| $p_s$; $P$ | xác suất của $s$; phân phối $(p_s)_{s\in\Sigma}$ | $\sum_sp_s=1$ |
| $I(s)$; $I(x)$ | tự thông tin của ký hiệu; lượng tin của thông điệp | bit |
| $H(P)$; $\bar\ell(c)$ | entropy của $P$; độ dài trung bình $\sum_sp_s\ell_s$ | bit mỗi ký hiệu |
| $K$; $J(u)$ | tổng Kraft; khoảng mã của chuỗi bit $u$ | $J(u)\subseteq[0;1)$ |
| $T$; $\operatorname{cost}(T)$ | cây mã; tổng $\sum_sf_s\,\operatorname{depth}_T(s)$ | số nguyên không âm |
| `ESCAPE`; `EOS` | ký hiệu thoát; ký hiệu kết thúc dòng | |
| $F(s)$ | xác suất tích lũy trước $s$, $\sum_{s'<s}p_{s'}$ | $[0;1)$ |
| $[a_t;\,a_t+w_t)$ | khoảng chuỗi sau $t$ ký hiệu | $a_0=0$, $w_0=1$ |
| $\lambda$ | số bit mã số học phát ra | số nguyên dương |
| $R$; $Q$ | số bit của thanh ghi; $Q=2^{R-2}$ | $Q=16\,384$ khi $R=16$ |
| $G(s)$; $N$ | số đếm tích lũy trước $s$; tổng số đếm | $0\le G(s)<N$ |

Chuỗi bit viết dạng `0101`, bit cao bên trái; ký hiệu trong ví dụ viết chữ đứng (A, b).

<!-- note-topic-id: lec-10-topic-02 -->
## 1. Nén không mất thông tin: mô hình, bộ mã và hai bài toán

Bảng Count-Min của Bài 09 ước lượng tần suất trên dòng bằng bộ nhớ nhỏ (Định lý 09.27), nhưng không dựng lại được chính dòng. Lưu một kho nhật ký hay truyền một tệp văn bản đòi bên nhận khôi phục đúng từng bit: đó là nén không mất thông tin (lossless compression), khác nén mất thông tin (lossy compression), loại chỉ cần bản khôi phục gần bản gốc. Một thông điệp 39 ký hiệu trên năm chữ cái A–E tốn 312 bit với ASCII, 117 bit với mã 3 bit; chúng ta đưa nó xuống 87 bit.

![Sơ đồ Bài 10: Mục 1 ở trên; cột trái là bài toán mã tiền tố tối ưu với Mục 2 thuật toán Huffman rồi Mục 3 Huffman thích nghi; cột phải là bài toán mã cả thông điệp với Mục 4 mã số học rồi Mục 5 thanh ghi hữu hạn; mũi tên nét đứt từ Mục 3 sang cột phải.](img/lec-10/note-cau-truc-chuong-10.svg)

Mỗi cột là một bài toán, với thuật toán chính ở ô giữa, cải tiến ở ô dưới và giới hạn mà cải tiến khắc phục ghi nghiêng trên mũi tên; mũi tên nét đứt ghi lý do cần cột phải.

### 1.1 Mã ký hiệu và giới hạn của nén

::: example Ví dụ 10.1 (Thông điệp A–E với mã độ dài cố định)
**Dữ kiện.** Thông điệp gồm $n=39$ ký hiệu trên $\{\mathrm A,\mathrm B,\mathrm C,\mathrm D,\mathrm E\}$ với số đếm A: 15, B: 7, C: 6, D: 6, E: 5.

**ASCII.** 8 bit mỗi ký hiệu: $39\cdot8=312$ bit.

**Mã độ dài cố định.** Năm ký hiệu cần $\lceil\log_25\rceil=3$ bit mỗi ký hiệu: $39\cdot3=117$ bit.
:::

A chiếm $38\%$ thông điệp nhưng nhận 3 bit như E. Cho A từ mã ngắn hơn thì tổng số bit giảm, nhưng bộ giải mã không còn cắt dòng bit thành các đoạn dài bằng nhau.

::: definition Định nghĩa 10.1 (Mã ký hiệu và giải mã duy nhất)
- **Bảng chữ cái** (alphabet) $\Sigma$ là tập hữu hạn gồm $k\ge2$ **ký hiệu** (symbol), có một thứ tự cố định. Một **thông điệp** (message) là chuỗi hữu hạn $x=x_1\cdots x_n$ với $x_t\in\Sigma$; $\Sigma^*$ là tập mọi thông điệp.
- Một **mã ký hiệu** (symbol code) là ánh xạ $c:\Sigma\to\{0,1\}^+$ gán cho mỗi ký hiệu $s$ một chuỗi bit khác rỗng $c(s)$, gọi là **từ mã** (codeword), độ dài $\ell_s=\lvert c(s)\rvert$.
- **Mở rộng** (extension) của $c$ là ánh xạ $c^*:\Sigma^*\to\{0,1\}^*$ nối các từ mã, $c^*(x_1\cdots x_n)=c(x_1)\cdots c(x_n)$.
- $c$ là **mã giải mã duy nhất** (uniquely decodable code) khi $c^*$ là đơn ánh: hai thông điệp khác nhau cho hai dòng bit khác nhau.
:::

Mã 3 bit giải mã duy nhất. Mã $\mathrm a=$ `1`, $\mathrm b=$ `01`, $\mathrm c=$ `101`, $\mathrm d=$ `011` thì không: dòng `1011` bằng $c^*(\mathrm{aba})$, $c^*(\mathrm{ad})$ và $c^*(\mathrm{ca})$. Một bộ nén nhận mọi chuỗi $n$ bit làm dữ liệu vào không rút ngắn được tất cả các chuỗi đó:

::: proposition Mệnh đề 10.2 (Không đơn ánh nào rút ngắn mọi chuỗi $n$ bit)
**Giả thiết.** $n\ge1$; $\varphi$ là một đơn ánh từ $\{0,1\}^n$, tập các chuỗi $n$ bit, vào $\{0,1\}^*$.

**Kết luận.** Có ít nhất một chuỗi $u\in\{0,1\}^n$ với $\lvert\varphi(u)\rvert\ge n$.
:::

::: proof
Số chuỗi bit có độ dài nhỏ hơn $n$, kể cả chuỗi rỗng, là $\sum_{j=0}^{n-1}2^j=2^n-1$. Nếu mọi $u\in\{0,1\}^n$ có $\lvert\varphi(u)\rvert<n$ thì $\varphi$ là đơn ánh từ tập $2^n$ phần tử vào tập $2^n-1$ phần tử, trái nguyên lý Dirichlet. $\square$
:::

Với $n=3$, có 8 chuỗi 3 bit nhưng chỉ 7 chuỗi ngắn hơn.

### 1.2 Mô hình xác suất và bộ mã

Theo Mệnh đề 10.2, bộ nén phải chọn trước những thông điệp nó rút ngắn, qua xác suất nó gán cho từng ký hiệu.

::: example Ví dụ 10.2 (Xác suất của chữ u theo hai mô hình)
**Dữ kiện.** Trong văn bản tiếng Anh, giả sử mô hình không nhìn ký tự trước gán cho u xác suất $0{,}01$, còn mô hình nhìn ký tự trước gán $0{,}95$ khi ký tự trước là q.

**Số bit.** Ta gán cho ký hiệu xác suất $p$ số bit $-\log_2p$:
$$
\begin{aligned}
-\log_20{,}01&\approx6{,}64\ \text{bit},\\
-\log_20{,}95&\approx0{,}074\ \text{bit}.
\end{aligned}
$$
:::

::: definition Định nghĩa 10.3 (Mô hình xác suất và bộ mã)
- Một **mô hình xác suất** (statistical model) cho, trước mỗi vị trí $t$, một phân phối $P_t=(p_{t,s})_{s\in\Sigma}$ trên $\Sigma$, tính từ các ký hiệu $x_1,\ldots,x_{t-1}$ đã xử lý và các dữ kiện hai phía đã thống nhất trước.
- Mô hình là **tĩnh** (static model) khi $P_t=P$ không đổi theo $t$; bảng xác suất được truyền cho bên nhận hoặc thống nhất từ trước.
- Mô hình là **thích nghi** (adaptive model) khi $P_t$ được cập nhật sau mỗi ký hiệu theo một quy tắc tất định mà hai phía cùng chạy.
- Mô hình có **bậc** (order) $d$ khi $P_t$ chỉ phụ thuộc $d$ ký hiệu ngay trước vị trí $t$ cùng các số đếm đã có.
- Một **bộ mã** (coder) là thủ tục tất định nhận dãy phân phối $P_1,P_2,\ldots$ và thông điệp $x$ rồi phát dòng bit; bộ giải mã tương ứng nhận cùng dãy phân phối và dòng bit rồi trả lại $x$.
:::

Hai mô hình của Ví dụ 10.2 có bậc 0 và bậc 1. Một bộ nén là một cặp mô hình–bộ mã, và so hai bộ mã chỉ có nghĩa khi chúng nhận cùng một mô hình.

::: remark Nhận xét 10.4 (Trong thực hành: bốn thành phần dùng chung của một định dạng nén)
Hai phía khôi phục đúng chỉ khi dùng chung bốn thành phần, và mỗi định dạng nén chuẩn hóa cả bốn:

1. bảng chữ cái và cách biểu diễn một ký hiệu chưa có trong mô hình;
2. mô hình tĩnh đã truyền hoặc đã ghi sẵn, như độ dài từ mã ở đầu mỗi đoạn nén mã động (DEFLATE block) (RFC 1951, §3.2.7), hoặc quy tắc khởi tạo và cập nhật của mô hình thích nghi;
3. quy tắc mã, gồm quy tắc phá hòa (tie-breaking rule) khi dựng cây và quy tắc làm tròn khi chia khoảng;
4. cách dừng: một ký hiệu kết thúc dòng `EOS` (end of stream), hoặc độ dài $n$ truyền kèm.

Thiếu một thành phần, bộ giải mã có thể đọc sai dù nhận đúng từng bit.
:::

### 1.3 Bài toán mã tiền tố tối ưu

Trong mã a, b, c, d ở trên, từ mã `1` của a là phần đầu của `101` của c: sau bit `1`, bộ giải mã không biết đã hết một từ mã hay chưa.

::: definition Định nghĩa 10.5 (Mã tiền tố và cây mã)
- Chuỗi bit $u$ là **tiền tố** (prefix) của chuỗi bit $u'$ khi $u'$ là $u$ nối thêm một chuỗi bit, có thể rỗng.
- Mã ký hiệu $c$ là **mã tiền tố** (prefix code, còn gọi là prefix-free code hay mã tức thời, instantaneous code) khi với mọi hai ký hiệu $s\ne s'$, $c(s)$ không là tiền tố của $c(s')$.
- **Cây mã** (code tree) của $c$ là cây nhị phân có các nút là mọi tiền tố của mọi từ mã; gốc là chuỗi rỗng, con trái của nút $u$ là $u0$, con phải là $u1$, khi chuỗi đó là tiền tố của một từ mã. Độ sâu của nút $u$ bằng $\lvert u\rvert$.
:::

Các từ mã của một mã tiền tố đôi một khác nhau. Mã 3 bit là mã tiền tố; mã a, b, c, d thì không.

::: example Ví dụ 10.3 (Một mã tiền tố cho A–E)
**Dữ kiện.** Mã A = `0`, B = `100`, C = `101`, D = `110`, E = `111`: `0` là từ mã duy nhất bắt đầu bằng bit 0, bốn từ mã còn lại cùng dài 3 bit.

**Giải mã `0101100111`.** Cắt ngay khi phần đã đọc là một từ mã: `0` là A; `1`, `10` chưa là từ mã, `101` là C; `100` là B; `111` là E.
:::

Bài toán thứ nhất của chương là tìm mã tiền tố tốn ít bit nhất khi bảng số đếm đã biết.

::: definition Định nghĩa 10.6 (Bài toán mã tiền tố tối ưu)
- **Đầu vào.** Bảng chữ cái $\Sigma$ có $k\ge2$ ký hiệu và số đếm $f_s\ge0$ của mỗi ký hiệu, tức một mô hình tĩnh bậc 0.
- **Đầu ra.** Một mã tiền tố $c$ làm nhỏ nhất $\sum_sf_s\ell_s$; tương đương, một cây mã $T$ có các lá là các ký hiệu, làm nhỏ nhất $\operatorname{cost}(T)=\sum_sf_s\operatorname{depth}_T(s)$, trong đó $\operatorname{depth}_T(s)$ là độ sâu của lá $s$. Mã đó gọi là **mã tiền tố tối ưu** (optimal prefix code).
- **Giới hạn tài nguyên.** Thời gian $O(k\log k)$ để dựng mã; bộ giải mã nhận bảng số đếm hoặc bộ độ dài từ mã, gọi là **đầu mục** (header).
:::

Bảng dưới đếm số bit của bốn mã tiền tố trên thông điệp A–E.

| Mã | Độ dài A, B, C, D, E | Tổng số bit |
|---|---|---:|
| mã 3 bit | 3, 3, 3, 3, 3 | $39\cdot3=117$ |
| `00`, `010`, `011`, `100`, `101` | 2, 3, 3, 3, 3 | $15\cdot2+24\cdot3=102$ |
| `00`, `01`, `10`, `110`, `111` | 2, 2, 2, 3, 3 | $28\cdot2+11\cdot3=89$ |
| mã của Ví dụ 10.3 | 1, 3, 3, 3, 3 | $15\cdot1+24\cdot3=87$ |

Mã tiền tố dựng từ bảng số đếm là thành phần của các định dạng sau:

| Hệ thống | Vai trò của mã tiền tố |
|---|---|
| DEFLATE của gzip, zlib, PNG (RFC 1951) | đoạn nén mã động: hai mã tiền tố (ký tự/độ dài, khoảng cách) cho bằng dãy độ dài từ mã (§3.2.2, §3.2.7); đoạn nén mã cố định: mã ghi sẵn (§3.2.6) |
| HPACK của HTTP/2 (RFC 7541) | một mã tiền tố cố định ghi sẵn trong đặc tả, không gửi kèm (§5.2, Phụ lục B) |
| `pack(1)` (illumos) | mã tiền tố theo byte, dựng từ số đếm của tệp; cây giải mã đứng đầu mỗi tệp nén |
| `compact(1)` (4.2BSD) | mã tiền tố thích nghi một lượt, không gửi cây |

### 1.4 Bài toán mã cả thông điệp

Để đo một thông điệp cần bao nhiêu bit, chúng ta cộng số bit $-\log_2p$ của Ví dụ 10.2 trên từng vị trí.

::: definition Định nghĩa 10.7 (Tự thông tin, lượng tin, entropy và độ dài trung bình)
Cho phân phối $P=(p_s)_{s\in\Sigma}$ với mọi $p_s>0$.

- **Tự thông tin** (self-information) của ký hiệu $s$ là $I(s)=-\log_2p_s$ bit.
- **Lượng tin** (information content) của thông điệp $x=x_1\cdots x_n$ dưới mô hình có phân phối $P_t$ ở vị trí $t$ là
$$
I(x)=\sum_{t=1}^{n}-\log_2p_{t,x_t};
$$
với mô hình tĩnh, $I(x)=\sum_tI(x_t)=-\log_2\prod_tp_{x_t}$.
- **Entropy** (Shannon entropy) của $P$ là kỳ vọng của tự thông tin, $H(P)=\sum_sp_sI(s)$.
- **Độ dài trung bình** (average code length) của mã ký hiệu $c$ theo $P$ là $\bar\ell(c)=\sum_sp_s\ell_s$.
:::

Khi $p_s=f_s/n$ lấy từ chính thông điệp,
$$
\begin{aligned}
\textstyle\sum_sf_s\ell_s&=n\,\bar\ell(c),\\
I(x)&=n\,H(P).
\end{aligned}
$$
trong đó $\sum_sf_s\ell_s$ là số bit của $c^*(x)$.

::: example Ví dụ 10.4 (Lượng tin của thông điệp A–E)
**Dữ kiện.** A: 15, B: 7, C: 6, D: 6, E: 5, $n=39$; mô hình $p_s=f_s/39$.

**Tự thông tin và phần đóng góp.**

| $s$ | $f_s$ | $I(s)=\log_2(39/f_s)$ | $f_sI(s)$ |
|---|---:|---:|---:|
| A | 15 | $1{,}38$ | $20{,}68$ |
| B | 7 | $2{,}48$ | $17{,}35$ |
| C | 6 | $2{,}70$ | $16{,}20$ |
| D | 6 | $2{,}70$ | $16{,}20$ |
| E | 5 | $2{,}96$ | $14{,}82$ |

**Lượng tin và entropy.** $I(x)\approx85{,}25$ bit; $H(P)=85{,}25/39\approx2{,}186$ bit mỗi ký hiệu.
:::

Mã của Ví dụ 10.3 tốn 87 bit, hơn $I(x)$ chưa tới 2 bit; khi một ký hiệu có xác suất gần 1, khoảng cách lớn hơn nhiều. Bài toán thứ hai cho một chuỗi bit đại diện cả thông điệp.

::: definition Định nghĩa 10.8 (Bài toán mã cả thông điệp)
- **Đầu vào.** Thông điệp $x=x_1\cdots x_n$ có `EOS` ở cuối và chỉ ở đó; mô hình $P_t$ mà hai phía cùng tính được.
- **Đầu ra.** Chuỗi bit $c(x)$, không là tiền tố của $c(y)$ với mọi $y\ne x$, có phần thừa $\lvert c(x)\rvert-I(x)$ bị chặn bởi một hằng số không phụ thuộc $n$.
- **Giới hạn tài nguyên.** $O(1)$ phép tính trên số nguyên có số bit cố định cho mỗi ký hiệu và mỗi bit phát ra, cộng việc tìm ký hiệu ở bộ giải mã.
:::

::: example Ví dụ 10.5 (Bảy chữ A và EOS)
**Dữ kiện.** Mô hình tĩnh $p_{\mathrm A}=0{,}9$, $p_{\texttt{EOS}}=0{,}1$; thông điệp gồm bảy chữ A rồi `EOS`.

**Lượng tin.** $I(x)=-7\log_20{,}9-\log_20{,}1\approx7\cdot0{,}152+3{,}322\approx4{,}386$ bit.

**Mã ký hiệu.** Mọi từ mã có ít nhất 1 bit: 8 bit, gần gấp đôi $I(x)$.
:::

Mã số học, lời giải của bài toán này, là thành phần của các định dạng sau:

| Hệ thống | Vai trò của mã số học |
|---|---|
| LZMA, LZMA2 của định dạng xz (đặc tả LZMA, "Range Decoder") | mã số học trên từng bit nhị phân; mô hình thích nghi cập nhật xác suất sau mỗi bit |
| chuẩn nén video AV1 (đặc tả AV1, "Symbol decoder") | mã số học trên ký hiệu; mô hình thích nghi cập nhật sau mỗi ký hiệu |

::: exercise Bài tập 10.1 (Hai quy tắc phá hòa)
Từ cùng bảng số đếm A–E, bên nén dùng mã của Ví dụ 10.3, bên nhận dùng mã đổi từ mã của B và E cho nhau, do hai quy tắc phá hòa khác nhau. Giải mã `100111` ở bên nhận, so với thông điệp gốc, và chỉ ra thành phần của Nhận xét 10.4 mà hai phía chưa thống nhất.
:::

::: solution
**So sánh.** Thông điệp gốc là BE; bên nhận đọc `100` thành E, `111` thành B, được EB.

**Thành phần thiếu.** Quy tắc phá hòa, một phần của quy tắc mã (thành phần 3), khác nhau.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 10.2, vì sao phải đếm cả chuỗi rỗng trong số các chuỗi ngắn hơn $n$ bit?
2. Mô hình tĩnh gán $p_{\mathrm A}=0{,}5$, $p_{\mathrm B}=p_{\mathrm C}=0{,}25$. Tính lượng tin của thông điệp AABC.

::: solution Lời giải câu hỏi tự kiểm tra
1. $\varphi$ được phép gán chuỗi rỗng cho một chuỗi $n$ bit; đếm thiếu nó thì lập luận bỏ sót các $\varphi$ như vậy.
2. $I(x)=1+1+2+2=6$ bit.
:::

Không phải bộ độ dài nào cũng dựng được mã tiền tố: với độ dài $(1,1,2)$, hai từ mã 1 bit là `0` và `1`, và mọi chuỗi 2 bit nhận một trong hai làm tiền tố.

<!-- note-topic-id: lec-10-topic-03 -->
## 2. Mã tiền tố tối ưu: thuật toán Huffman

Bài toán mã tiền tố tối ưu (Định nghĩa 10.6) trên A–E: với số đếm 15, 7, 6, 6, 5, tìm bộ độ dài dựng được mã tiền tố có $\sum_sf_s\ell_s$ nhỏ nhất.

### 2.1 Bất đẳng thức Kraft và cận entropy

::: proposition Mệnh đề 10.9 (Mã tiền tố, cây mã và giải mã tức thời)
**Giả thiết.** $c$ là một mã ký hiệu trên $\Sigma$.

**Kết luận.**

- (a) $c$ là mã tiền tố khi và chỉ khi $c$ là đơn ánh và các lá của cây mã của $c$ đúng là các từ mã.
- (b) Nếu $c$ là mã tiền tố thì $c$ giải mã duy nhất.
- (c) Nếu $c$ là mã tiền tố, thủ tục đi từ gốc theo từng bit, phát ký hiệu khi tới một lá rồi quay về gốc, giải đúng mọi dòng $c^*(x)$, và nhận ra mỗi ký hiệu ngay ở bit cuối của từ mã của nó.
:::

::: proof
**Phần (a).** Nút $u$ của cây mã là nút trong khi và chỉ khi $u$ là tiền tố thực sự của một từ mã. Một lá không có hậu duệ, nên lá là chính một từ mã. Vậy các lá đúng là các từ mã khi và chỉ khi không từ mã nào là tiền tố thực sự của từ mã khác; cùng với tính đơn ánh, đó là điều kiện tiền tố.

**Phần (b).** Quy nạp theo $\lvert x\rvert+\lvert y\rvert$, với $c^*(x)=c^*(y)$. Mọi từ mã khác rỗng, nên nếu một thông điệp rỗng thì cả hai rỗng. Nếu không, $c(x_1)$ và $c(y_1)$ cùng là phần đầu của một dòng bit, nên một chuỗi là tiền tố của chuỗi kia và $x_1=y_1$; bỏ từ mã chung rồi dùng giả thiết quy nạp.

**Phần (c).** Từ gốc, các bit $c(x_t)$ dẫn qua các tiền tố thực sự của $c(x_t)$, là các nút trong theo (a), tới lá $c(x_t)$ đúng ở bit cuối; quy nạp theo $t$. $\square$
:::

Thủ tục ở (c) đi xuống một cạnh cho mỗi bit đọc vào, nên giải mã $c^*(x)$ tốn $\lvert c^*(x)\rvert$ bước. Chiều ngược của (b) sai: mã `0`, `01` giải mã duy nhất (mỗi bit 0 mở đầu một từ mã) nhưng không là mã tiền tố.

::: definition Định nghĩa 10.10 (Khoảng mã và tổng Kraft)
- Với chuỗi bit $u=b_1\cdots b_\ell$, đặt $z(u)=\sum_{i=1}^{\ell}b_i2^{-i}$. **Khoảng mã** (code interval) của $u$ là khoảng nửa mở $J(u)=[z(u);\,z(u)+2^{-\ell})$.
- **Tổng Kraft** (Kraft sum) của bộ độ dài nguyên dương $(\ell_s)_{s\in\Sigma}$ là $K=\sum_{s\in\Sigma}2^{-\ell_s}$.
:::

Khoảng mã $J(u)$ gồm các số trong $[0;1)$ có khai triển nhị phân bắt đầu bằng $u$; tổng Kraft của một mã bằng tổng độ rộng các khoảng mã của nó.

![Cây mã của mã A–E ở Ví dụ 10.3, đường tới C tô đậm; bên dưới, đoạn từ 0 tới 1 chia thành năm khoảng mã của năm từ mã.](img/lec-10/note-cay-ma-khoang-kraft.svg)

Năm từ mã của Ví dụ 10.3 là năm lá của cây, và năm khoảng mã của chúng rời nhau, phủ kín $[0;1)$: $K=1/2+4\cdot1/8=1$.

::: theorem Định lý 10.11 (Bất đẳng thức Kraft)
**Giả thiết.** $(\ell_s)_{s\in\Sigma}$ là bộ số nguyên dương, $K=\sum_s2^{-\ell_s}$.

**Kết luận.**

- (a) Nếu $c$ là mã tiền tố với $\lvert c(s)\rvert=\ell_s$ thì $K\le1$.
- (b) Nếu $K\le1$ thì có mã tiền tố $c$ với $\lvert c(s)\rvert=\ell_s$ cho mọi $s$: sắp các ký hiệu thành $\varsigma_1,\ldots,\varsigma_k$ với $\ell_1\le\cdots\le\ell_k$, đặt $z_i=\sum_{j<i}2^{-\ell_j}$, và lấy $c(\varsigma_i)$ là chuỗi $\ell_i$ bit biểu diễn số nguyên $2^{\ell_i}z_i$.
:::

::: proof
**Tiền tố và khoảng mã.** Nếu $u$ là tiền tố của $u'$ thì $z(u')=z(u)+e\,2^{-\lvert u'\rvert}$ với $e$ là số nguyên của các bit thêm, $0\le e\le2^{\lvert u'\rvert-\lvert u\rvert}-1$, nên $J(u')\subseteq J(u)$. Nếu không chuỗi nào là tiền tố của chuỗi kia, với $\lvert u\rvert\le\lvert u'\rvert$, gọi $u''$ là $\lvert u\rvert$ bit đầu của $u'$: $u''\ne u$, nên $J(u)$ và $J(u'')$ là hai khoảng khác nhau trong các khoảng rời nhau $[j2^{-\lvert u\rvert};\,(j+1)2^{-\lvert u\rvert})$, và $J(u')\subseteq J(u'')$ không giao $J(u)$. Vậy một tập chuỗi bit có điều kiện tiền tố khi và chỉ khi các khoảng mã của chúng đôi một rời nhau.

**Phần (a).** Các khoảng mã của $c$ đôi một rời nhau và nằm trong $[0;1)$, nên tổng độ rộng $K\le1$.

**Phần (b).** Với $j<i$, $2^{-\ell_j}$ là bội của $2^{-\ell_i}$, nên $2^{\ell_i}z_i$ là số nguyên. Từ $z_i+2^{-\ell_i}=z_{i+1}\le z_{k+1}=K\le1$ suy ra $0\le2^{\ell_i}z_i\le2^{\ell_i}-1$, nên $c(\varsigma_i)$ có đúng $\ell_i$ bit và $J(c(\varsigma_i))=[z_i;\,z_{i+1})$. Các khoảng này nằm liền nhau nên rời nhau, và theo đoạn đầu, $c$ là mã tiền tố. $\square$
:::

Cách dựng ở (b), gọi là DỰNG-MÃ, chỉ cần bộ độ dài và thứ tự ký hiệu, nên hai phía biết cùng bộ độ dài có cùng mã; DEFLATE dựng mã theo cách này (RFC 1951, §3.2.2).

::: example Ví dụ 10.6 (Bốn tổng Kraft và một mã dựng từ độ dài)
**Tổng Kraft.**
$$
\begin{aligned}
(1,1,2):&\ \tfrac12+\tfrac12+\tfrac14=1{,}25\\
(1,3,3,3,3):&\ \tfrac12+4\cdot\tfrac18=1\\
(2,2,2,3,3):&\ 3\cdot\tfrac14+2\cdot\tfrac18=1\\
(2,3,3,3,3):&\ \tfrac14+4\cdot\tfrac18=0{,}75
\end{aligned}
$$

**Dựng mã cho $(2,3,3,3,3)$.**

| $i$ | $\ell_i$ | $z_i$ | $2^{\ell_i}z_i$ | từ mã | khoảng mã |
|---|---|---|---|---|---|
| 1 | 2 | $0$ | 0 | `00` | $[0;\,0{,}25)$ |
| 2 | 3 | $1/4$ | 2 | `010` | $[0{,}25;\,0{,}375)$ |
| 3 | 3 | $3/8$ | 3 | `011` | $[0{,}375;\,0{,}5)$ |
| 4 | 3 | $1/2$ | 4 | `100` | $[0{,}5;\,0{,}625)$ |
| 5 | 3 | $5/8$ | 5 | `101` | $[0{,}625;\,0{,}75)$ |

Phần $[0{,}75;1)$ còn trống là khoảng mã của `11`, nên đổi `101` thành `11` vẫn cho mã tiền tố.
:::

Mã a, b, c, d của Mục 1.1 có $K=1$ nhưng không là mã tiền tố, và dòng `1011` có ba cách đọc; $K\le1$ bảo đảm có một mã tiền tố cùng bộ độ dài, ở đây `0`, `10`, `110`, `111`. Phần (a) còn đúng cho mọi mã giải mã duy nhất (bất đẳng thức McMillan; EE398A, bài 1, trang chiếu 13), nên tìm mã ngắn nhất chỉ cần xét mã tiền tố.

::: theorem Định lý 10.12 (Cận dưới entropy)
**Giả thiết.** $P=(p_s)_{s\in\Sigma}$ là phân phối với mọi $p_s>0$; $c$ là mã tiền tố trên $\Sigma$ với độ dài $\ell_s$.

**Kết luận.** $\bar\ell(c)\ge H(P)$, dấu bằng khi và chỉ khi $p_s=2^{-\ell_s}$ với mọi $s$. Khi $p_s=f_s/n$, $\sum_sf_s\ell_s\ge I(x)$.
:::

::: proof
**Gộp hai tổng.** Vì $\ell_s=-\log_22^{-\ell_s}$,
$$
H(P)-\bar\ell(c)=\sum_sp_s\log_2\frac{2^{-\ell_s}}{p_s}.
$$

**Chặn từng logarit.** Đặt $\xi_s=2^{-\ell_s}/p_s>0$. Theo $\log_2\xi=\ln\xi/\ln2$ và $\ln\xi\le\xi-1$,
$$
\begin{aligned}
&\sum_sp_s\log_2\xi_s\\
&\le\frac1{\ln2}\sum_sp_s(\xi_s-1)\\
&=\frac1{\ln2}\Bigl(\sum_s2^{-\ell_s}-\sum_sp_s\Bigr)\\
&=\frac{K-1}{\ln2}.
\end{aligned}
$$

**Dùng Kraft.** Định lý 10.11(a) cho $K\le1$, nên $H(P)-\bar\ell(c)\le0$.

**Dấu bằng.** Cả hai bất đẳng thức là đẳng thức khi và chỉ khi $\xi_s=1$ với mọi $s$ (mọi $p_s>0$), tức $p_s=2^{-\ell_s}$; khi đó $K=\sum_sp_s=1$. Nhân với $n$ được dạng thứ hai. $\square$
:::

Theo bất đẳng thức McMillan, cận dưới đúng với cả mã giải mã duy nhất. Bỏ cả giả thiết đó thì cận sai: với $P=(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$, mã `0`, `01`, `10`, `11` có $\bar\ell=1{,}5<H(P)=1{,}75$ và $K=1{,}25>1$.

::: theorem Định lý 10.13 (Cận trên: độ dài Shannon)
**Giả thiết.** $P=(p_s)_{s\in\Sigma}$ là phân phối với mọi $p_s>0$, $k\ge2$; $\ell_s=\lceil I(s)\rceil$, gọi là **độ dài Shannon** (Shannon code length) của $s$.

**Kết luận.** Có mã tiền tố $c$ với đúng các độ dài $\ell_s$, và $\bar\ell(c)<H(P)+1$.
:::

::: proof
Vì $k\ge2$, mỗi $p_s<1$, nên $\ell_s\ge1$. Từ $\ell_s\ge-\log_2p_s$ suy ra $2^{-\ell_s}\le p_s$, nên $K\le\sum_sp_s=1$ và Định lý 10.11(b) cho mã tiền tố. Từ $\ell_s<-\log_2p_s+1$, nhân với $p_s$ rồi cộng, $\bar\ell(c)<H(P)+1$. $\square$
:::

::: example Ví dụ 10.7 (Độ dài Shannon cho A–E)
**Tính.** Làm tròn lên các tự thông tin $1{,}38$; $2{,}48$; $2{,}70$; $2{,}70$; $2{,}96$ của Ví dụ 10.4 được $(2,3,3,3,3)$, bộ độ dài của Ví dụ 10.6:
$$
\begin{aligned}
&15\cdot2+(7+6+6+5)\cdot3\\
&=30+72=102\ \text{bit}.
\end{aligned}
$$

**Hai cận.** $I(x)\approx85{,}25\le102<85{,}25+39=124{,}25$.
:::

Hai định lý kẹp mã tiền tố tối ưu trong $[H(P);\,H(P)+1)$ bit mỗi ký hiệu. Mã có độ dài Shannon không tối ưu: mã của Ví dụ 10.3 tốn 87 bit, ít hơn 102.

### 2.2 Thuật toán Huffman

Mã Shannon–Fano (Shannon–Fano coding) dựng cây từ gốc xuống: chia danh sách ký hiệu, sắp theo số đếm giảm dần, thành hai nhóm có tổng số đếm gần nhau nhất, gán bit 0 và 1, rồi chia tiếp từng nhóm. Trên A–E, lần chia đầu cho $\{\mathrm A,\mathrm B\}$ (22) và $\{\mathrm C,\mathrm D,\mathrm E\}$ (17), nên A nhận 2 bit; mã có độ dài $(2,2,2,3,3)$, tốn 89 bit.

Thuật toán Huffman dựng cây từ các lá lên gốc. Trong một cây tối ưu, hai ký hiệu ít gặp nhất có thể đặt làm hai lá anh em sâu nhất (Bổ đề 10.16); ghép chúng thành một ký hiệu có số đếm bằng tổng, ta được bài toán cùng loại với ít hơn một ký hiệu. Mỗi lượt lấy ra hai nút nhẹ nhất, nên các nút chưa có cha nằm trong một cấu trúc heap nhỏ nhất. Khi nhiều nút cùng trọng số, cách chọn là tùy ý; Thuật toán 10.14 cố định một cách chọn.

::: algorithm Thuật toán 10.14 (Huffman tĩnh)
**Đầu vào.** Bảng chữ cái $\Sigma$ có $k\ge2$ ký hiệu theo thứ tự cố định; số đếm $f_s\ge0$ của mỗi ký hiệu.

**Đầu ra.** Mã tiền tố $c$ trên $\Sigma$.

**Giả thiết.** Mỗi nút mang khóa (trọng số, số thứ tự). Các lá nhận số thứ tự $0,\ldots,k-1$ theo một danh sách cố định mà hai phía cùng biết, mỗi nút trong mới tạo nhận số tiếp theo; heap so khóa theo thứ tự từ điển, nên trong hai nút cùng trọng số, nút có số thứ tự nhỏ hơn được lấy trước.

**Các bước.**

1. VUN-HEAP: dựng heap nhỏ nhất từ $k$ lá $(f_s,i,s)$.
2. Lặp $k-1$ lượt:
   - *lấy hai đỉnh:* $a\gets$ LẤY-ĐỈNH, $b\gets$ LẤY-ĐỈNH;
   - *ghép:* GHÉP$(a,b)$ tạo nút trong có trọng số $\operatorname{wt}(a)+\operatorname{wt}(b)$ và hai con $a$, $b$;
   - *đẩy vào:* ĐẨY-VÀO nút vừa tạo.
3. Gốc $T\gets$ LẤY-ĐỈNH, nút duy nhất còn lại.
4. ĐỘ-SÂU-LÁ$(T)$: duyệt cây từ gốc, ghi $\ell_s=\operatorname{depth}_T(s)$ cho mỗi lá.
5. DỰNG-MÃ$(\ell)$: sắp các ký hiệu theo cặp (độ dài, thứ tự trong $\Sigma$) và gán từ mã như Định lý 10.11(b); trả $c$.

**Dừng.** Mỗi lượt giảm số nút trong heap đi 1, nên sau $k-1$ lượt heap còn đúng một nút.

**Trường hợp biên.** Lá có $f_s=0$ vào heap như mọi lá và nhận từ mã.

**Chi phí.** $O(k\log k)$ (Mệnh đề 10.20).
:::

::: example Ví dụ 10.8 (Chạy tay Huffman cho A–E)
**Dữ kiện.** A: 15, B: 7, C: 6, D: 6, E: 5; lá được đánh số thứ tự 0 đến 4 theo thứ tự E, D, C, B, A. Nút trong mới nhận số 5, 6, 7, 8.

**Bốn lượt.** Cột heap ghi các nút trước lượt, dạng tên trọng số.

| Lượt | Heap trước lượt | lấy hai đỉnh | ghép, đẩy vào |
|---|---|---|---|
| 1 | E5, D6, C6, B7, A15 | E5, D6 | #5: 11 |
| 2 | C6, B7, #5 11, A15 | C6, B7 | #6: 13 |
| 3 | #5 11, #6 13, A15 | #5 11, #6 13 | #7: 24 |
| 4 | A15, #7 24 | A15, #7 24 | #8: 39 |

D và C cùng nặng 6; D được lấy ở lượt 1 vì đứng trước C trong danh sách lá.

**Độ sâu.** A 1; B, C, D, E 3.

**DỰNG-MÃ.** Thứ tự (độ dài, ký hiệu): A, B, C, D, E; $z=0,\ \tfrac12,\ \tfrac58,\ \tfrac34,\ \tfrac78$ cho đúng mã của Ví dụ 10.3.

**Số bit.** $15\cdot1+(7+6+6+5)\cdot3=87$ bit.
:::

![Cây Huffman của A–E: gốc 39 có lá A 15 và nút 24; nút 24 có con 13 (B, C) và 11 (D, E); mỗi nút trong ghi lượt ghép tạo ra nó.](img/lec-10/note-huffman-a-e.svg)

D, E ghép ở lượt 1 nằm sâu nhất; A nối vào gốc ở lượt cuối.

Cài đặt dưới đây dùng `heapq` cho ba phép heap; mỗi nút là bộ (trọng số, số thứ tự, nội dung), nội dung của lá là ký hiệu, của nút trong là cặp hai con.

```python fold
import heapq
from fractions import Fraction

def vun_heap(ds):
    """VUN-HEAP: biến danh sách thành heap nhỏ nhất, O(q)."""
    heapq.heapify(ds)
    return ds

def lay_dinh(heap):
    """LẤY-ĐỈNH: lấy phần tử có khóa nhỏ nhất, O(log q)."""
    return heapq.heappop(heap)

def day_vao(heap, nut):
    """ĐẨY-VÀO: chèn một phần tử, O(log q)."""
    heapq.heappush(heap, nut)

def ghep(a, b, so_thu_tu):
    """GHÉP: nút trong có trọng số wt(a) + wt(b) và hai con a, b."""
    return (a[0] + b[0], so_thu_tu, (a, b))

def do_sau_la(goc):
    """ĐỘ-SÂU-LÁ: trả từ điển ký hiệu -> độ sâu."""
    do_sau, ngan_xep = {}, [(goc, 0)]
    while ngan_xep:
        (_, _, noi_dung), d = ngan_xep.pop()
        if isinstance(noi_dung, tuple):            # nút trong
            ngan_xep += [(noi_dung[0], d + 1), (noi_dung[1], d + 1)]
        else:
            do_sau[noi_dung] = d
    return do_sau
```

```python fold
def dung_ma(do_dai):
    """DỰNG-MÃ: sắp theo (độ dài, ký hiệu); từ mã thứ i là l_i bit đầu của z_i."""
    ma, z = {}, Fraction(0)
    for s in sorted(do_dai, key=lambda s: (do_dai[s], s)):
        l = do_dai[s]
        ma[s] = format(int(z * 2 ** l), f"0{l}b")   # z * 2^l là số nguyên
        z += Fraction(1, 2 ** l)
    return ma

def huffman(f, thu_tu):
    """HUFFMAN: f là từ điển ký hiệu -> số đếm; thu_tu là danh sách đánh số lá."""
    heap = vun_heap([(f[s], i, s) for i, s in enumerate(thu_tu)])
    so_nut = len(thu_tu)
    for _ in range(len(thu_tu) - 1):
        a = lay_dinh(heap)                         # lấy hai đỉnh
        b = lay_dinh(heap)
        day_vao(heap, ghep(a, b, so_nut))          # ghép, đẩy vào
        so_nut += 1
    goc = lay_dinh(heap)
    return dung_ma(do_sau_la(goc))

# huffman({"A": 15, "B": 7, "C": 6, "D": 6, "E": 5}, list("EDCBA"))
# -> {'A': '0', 'B': '100', 'C': '101', 'D': '110', 'E': '111'}
```

Số thứ tự làm hai khóa luôn khác nhau; thiếu nó, hai nút cùng trọng số khiến Python so một ký hiệu với một cặp và báo lỗi.

### 2.3 Tính đúng và chi phí

::: example Ví dụ 10.9 (Đổi chỗ hai lá trên cây A–E)
**Đổi A với E** trên cây Huffman A–E (chi phí 87):
$$
\begin{aligned}
&15\cdot3+(7+6+6)\cdot3+5\cdot1\\
&=45+57+5=107\ \text{bit}.
\end{aligned}
$$

**Công thức.** Đổi hai lá $s$, $s'$ ở độ sâu $d_s$, $d_{s'}$ làm chi phí thay đổi
$$
\begin{aligned}
\Delta&=f_sd_{s'}+f_{s'}d_s\\
&\quad-f_sd_s-f_{s'}d_{s'}\\
&=(f_s-f_{s'})(d_{s'}-d_s).
\end{aligned}
$$
Với A, E: $\Delta=(15-5)(3-1)=20=107-87$. Hiệu $\Delta\le0$ khi ký hiệu nặng hơn được đưa lên nông hơn.
:::

Theo Mệnh đề 10.9(a), một mã tiền tố ứng với một cây có $k$ lá mang tên các ký hiệu, với $\operatorname{cost}(T)=\sum_sf_s\ell_s$. **Cây tối ưu** là cây có chi phí nhỏ nhất; chi phí là số nguyên không âm, nên cây tối ưu tồn tại.

::: lemma Bổ đề 10.15 (Cây tối ưu là cây đầy đủ)
**Giả thiết.** Mọi $f_s\ge1$; $T$ là cây tối ưu.

**Kết luận.** Mọi nút trong của $T$ có đúng hai con.
:::

::: proof
Nếu nút trong $v$ chỉ có một con $v'$, nối $v'$ vào chỗ của $v$: mọi lá dưới $v'$ lên nông hơn 1, các lá khác giữ nguyên. Dưới $v'$ có ít nhất một lá $s$, nên chi phí giảm ít nhất $f_s\ge1$, trái tính tối ưu. $\square$
:::

::: lemma Bổ đề 10.16 (Hai ký hiệu ít gặp nhất là anh em sâu nhất)
**Giả thiết.** $k\ge2$, mọi $f_s\ge1$; $s_1$ có số đếm nhỏ nhất, $s_2$ có số đếm nhỏ nhất trong $\Sigma\setminus\{s_1\}$, với hòa phá tùy ý.

**Kết luận.** Có một cây tối ưu trong đó $s_1$, $s_2$ là hai lá anh em ở độ sâu lớn nhất.
:::

::: proof
**Hai lá anh em sâu nhất.** Lấy một cây tối ưu $T$, gọi $d$ là độ sâu lớn nhất của lá và $\sigma$ là một lá ở độ sâu $d$. Theo Bổ đề 10.15, cha của $\sigma$ có con thứ hai $\sigma'$, và $\sigma'$ là lá, vì một nút trong ở độ sâu $d$ có một lá hậu duệ ở độ sâu lớn hơn $d$.

**Đặt tên.** Nếu $s_1$ nằm ở một trong hai lá đó, gọi lá chứa $s_1$ là $\sigma$; nếu chỉ $s_2$ nằm ở đó, gọi lá chứa $s_2$ là $\sigma'$. Khi đó lá $\sigma$ không chứa $s_2$, và lá $\sigma'$ chứa $s_2$ hoặc một ký hiệu khác $s_1$.

**Đổi $s_1$ với $\sigma$.** Theo công thức của Ví dụ 10.9, $\Delta_1=(f_{s_1}-f_\sigma)(d-d_{s_1})\le0$, vì $f_{s_1}\le f_\sigma$ và $d\ge d_{s_1}$. Phép đổi không di chuyển $s_2$.

**Đổi $s_2$ với $\sigma'$.** Nếu ký hiệu $s'$ ở $\sigma'$ khác $s_2$ thì $s'\ne s_1$, nên $f_{s'}\ge f_{s_2}$ và $\Delta_2=(f_{s_2}-f_{s'})(d-d_{s_2})\le0$. Cây sau hai phép đổi có chi phí không lớn hơn $\operatorname{cost}(T)$, nên tối ưu, và có $s_1$, $s_2$ là anh em ở độ sâu $d$. $\square$
:::

::: lemma Bổ đề 10.17 (Co một cặp anh em)
**Giả thiết.** $T$ là cây mã trên $\Sigma$, $s_1$, $s_2$ là hai lá anh em với cha $v$; $\Sigma'=(\Sigma\setminus\{s_1,s_2\})\cup\{s_{12}\}$ với $f_{s_{12}}=f_{s_1}+f_{s_2}$; $T'$ là cây thu được khi bỏ $s_1$, $s_2$ và đặt tên $s_{12}$ cho $v$.

**Kết luận.** $\operatorname{cost}(T)=\operatorname{cost}(T')+f_{s_1}+f_{s_2}$. Ngược lại, gắn hai con $s_1$, $s_2$ vào lá $s_{12}$ của một cây bất kỳ trên $\Sigma'$ cho một cây trên $\Sigma$ thỏa cùng đẳng thức.
:::

::: proof
Nếu $v$ ở độ sâu $d$, hai lá $s_1$, $s_2$ ở độ sâu $d+1$ và mọi lá khác giữ độ sâu, nên $\operatorname{cost}(T)-\operatorname{cost}(T')=(f_{s_1}+f_{s_2})(d+1)-(f_{s_1}+f_{s_2})d=f_{s_1}+f_{s_2}$. Phép gắn là phép ngược của phép co. $\square$
:::

::: theorem Định lý 10.18 (Huffman cho mã tiền tố tối ưu)
**Giả thiết.** $k\ge2$, mọi $f_s\ge1$; $T_{\mathrm H}$ là cây do thuật toán Huffman tạo, với quy tắc phá hòa bất kỳ giữa các nút cùng trọng số (Thuật toán 10.14 là một quy tắc như vậy).

**Kết luận.** $\operatorname{cost}(T_{\mathrm H})\le\operatorname{cost}(T)$ với mọi cây mã $T$ trên $\Sigma$; mã Huffman là mã tiền tố tối ưu.
:::

::: proof
Quy nạp theo $k$.

**Cơ sở $k=2$.** Hai lá ở độ sâu 1, chi phí $f_{s_1}+f_{s_2}$; mọi cây có mọi $\ell_s\ge1$, nên chi phí không nhỏ hơn.

**Lượt đầu.** Với $k\ge3$, gọi $s_1$, $s_2$ là hai lá lấy ra ở lượt 1, theo thứ tự lấy; $s_1$ có số đếm nhỏ nhất, $s_2$ nhỏ nhất trong phần còn lại. Từ lượt 2, thuật toán chạy như thuật toán Huffman trên $\Sigma'$ của Bổ đề 10.17, với nút ghép đóng vai lá $s_{12}$; gọi $T'_{\mathrm H}$ là cây nó tạo trên $\Sigma'$. Cây $T_{\mathrm H}$ là $T'_{\mathrm H}$ gắn thêm $s_1$, $s_2$ vào $s_{12}$, và giả thiết quy nạp cho $T'_{\mathrm H}$ tối ưu trên $\Sigma'$.

**So với một cây tối ưu.** Bổ đề 10.16 cho cây tối ưu $T^*$ có $s_1$, $s_2$ là anh em; co cặp đó được $T^{*\prime}$ trên $\Sigma'$. Áp dụng Bổ đề 10.17 hai lần:
$$
\begin{aligned}
&\operatorname{cost}(T^*)\\
&=\operatorname{cost}(T^{*\prime})+f_{s_1}+f_{s_2}\\
&\ge\operatorname{cost}(T'_{\mathrm H})+f_{s_1}+f_{s_2}\\
&=\operatorname{cost}(T_{\mathrm H}).
\end{aligned}
$$
Vậy $T_{\mathrm H}$ tối ưu. $\square$
:::

Mọi quy tắc phá hòa cho cùng chi phí tối ưu nhưng có thể cho bộ độ dài khác; quy tắc cố định của Thuật toán 10.14 để hai phía dựng cùng một mã (Nhận xét 10.4, thành phần 3).

::: corollary Hệ quả 10.19 (Cận entropy của mã Huffman)
**Giả thiết.** Như Định lý 10.18, với $p_s=f_s/n$; $c_{\mathrm H}$ là mã Huffman.

**Kết luận.** $H(P)\le\bar\ell(c_{\mathrm H})<H(P)+1$; nhân với $n$, $I(x)\le\operatorname{cost}(T_{\mathrm H})<I(x)+n$.
:::

::: proof
Cận dưới là Định lý 10.12. Định lý 10.13 cho mã tiền tố $c$ với $\bar\ell(c)<H(P)+1$, và Định lý 10.18 cho $\bar\ell(c_{\mathrm H})\le\bar\ell(c)$. $\square$
:::

::: example Ví dụ 10.10 (Hệ quả 10.19 trên A–E)
**Tính.** $\bar\ell(c_{\mathrm H})=87/39\approx2{,}231$ và $2{,}186\le2{,}231<3{,}186$. Mã Huffman thừa $1{,}75$ bit trên cả thông điệp, trong khi Hệ quả 10.19 cho phép thừa gần 39 bit.
:::

::: proposition Mệnh đề 10.20 (Chi phí của Huffman tĩnh)
**Giả thiết.** Mô hình chi phí đếm phép heap và phép so sánh; heap nhị phân có tối đa $k$ phần tử.

**Kết luận.** Thuật toán 10.14 tốn $O(k\log k)$ thời gian trong mọi trường hợp và $2k-1$ nút bộ nhớ. Cả bộ nén tĩnh, gồm lượt đếm, dựng mã và lượt mã hóa, tốn $O(n+k\log k+\operatorname{cost}(T))$ thời gian và đọc dữ liệu hai lần.
:::

::: proof
VUN-HEAP tốn $O(k)$. Có $k-1$ lượt, mỗi lượt ba phép heap $O(\log k)$; thêm một LẤY-ĐỈNH cuối. ĐỘ-SÂU-LÁ thăm $2k-1$ nút. DỰNG-MÃ sắp $k$ ký hiệu bằng $O(k\log k)$ phép so sánh, rồi tính mỗi từ mã $2^{\ell_i}z_i=2^{\ell_i-\ell_{i-1}}\bigl(2^{\ell_{i-1}}z_{i-1}+1\bigr)$ bằng $O(1)$ phép số học. Lượt đếm đọc $n$ ký hiệu, lượt mã hóa ghi $\operatorname{cost}(T)$ bit. $\square$
:::

Với $k=257$ ký hiệu (256 byte và `EOS`): 256 lượt, 513 LẤY-ĐỈNH (kể cả lần lấy gốc) và 256 ĐẨY-VÀO. Thay heap bằng phép quét mảng nút tốn $O(k^2)$ cho cả cây.

::: exercise Bài tập 10.2 (Kiểm và dựng theo tổng Kraft)
Với mỗi bộ độ dài sau, tính tổng Kraft, cho biết có mã tiền tố với các độ dài đó không, và nếu có thì dựng mã bằng DỰNG-MÃ:

- $(2,2,2,2,3)$;
- $(1,3,3,3,4)$;
- $(2,2,2,3,4,4)$, bộ độ dài của mã `00`, `01`, `10`, `111`, `1100`, `1101` (EE398A, bài 1, trang chiếu 15).
:::

::: hint
Lập bảng $z_i$ như Ví dụ 10.6.
:::

::: solution
**Bộ $(2,2,2,2,3)$.** $K=4\cdot\tfrac14+\tfrac18=\tfrac98>1$; theo Định lý 10.11(a), không có mã tiền tố nào.

**Bộ $(1,3,3,3,4)$.** $K=\tfrac12+3\cdot\tfrac18+\tfrac1{16}=\tfrac{15}{16}$. Các điểm đầu $0,\ \tfrac12,\ \tfrac58,\ \tfrac34,\ \tfrac78$ cho `0`, `100`, `101`, `110`, `1110`; khoảng $[\tfrac{15}{16};1)$ còn trống.

**Bộ $(2,2,2,3,4,4)$.** $K=3\cdot\tfrac14+\tfrac18+2\cdot\tfrac1{16}=1$; DỰNG-MÃ cho `00`, `01`, `10`, `110`, `1110`, `1111`.
:::

::: exercise Bài tập 10.3 (Trường hợp dấu bằng)
Cho $P=(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$ (EE398A, bài 1, trang chiếu 17). Tính $H(P)$, độ dài Shannon, mã do DỰNG-MÃ cho và $\bar\ell$; kiểm điều kiện dấu bằng của Định lý 10.12.
:::

::: hint
$-\log_2p_s$ đã là số nguyên.
:::

::: solution
$H(P)=\tfrac12+\tfrac24+\tfrac68=1{,}75$ bit. Độ dài Shannon $(1,2,3,3)$; DỰNG-MÃ cho `0`, `10`, `110`, `111`, với $\bar\ell=1{,}75=H(P)$, đúng điều kiện $p_s=2^{-\ell_s}$.
:::

::: exercise Bài tập 10.4 (Huffman cho năm ký hiệu lệch)
Số đếm E: 20, A: 20, X: 3, Y: 3, Z: 2 (NG, tr. 23), lá đánh số theo thứ tự E, A, X, Y, Z. Chạy Thuật toán 10.14, cho mã và tổng số bit; so với $I(x)$, $p_s=f_s/48$.
:::

::: hint
Lượt 1 ghép Z với một trong hai ký hiệu trọng số 3.
:::

::: solution
**Các lượt.** Z2 và X3 thành 5; Y3 và 5 thành 8; 8 và E20 thành 28 (E có số thứ tự nhỏ hơn A); A20 và 28 thành gốc 48.

**Độ dài và mã.** A 1, E 2, Y 3, X 4, Z 4; DỰNG-MÃ cho A = `0`, E = `10`, Y = `110`, X = `1110`, Z = `1111`. Tổng
$$
\begin{aligned}
&20\cdot1+20\cdot2+3\cdot3\\
&\quad+3\cdot4+2\cdot4=89\ \text{bit}.
\end{aligned}
$$

**Lượng tin.** $I(x)\approx40\cdot1{,}263+6\cdot4+2\cdot4{,}585\approx83{,}69$ bit; Huffman thừa xấp xỉ $5{,}3$ bit.
:::

**Câu hỏi tự kiểm tra.**

1. Bộ độ dài $(1,2,2)$ có dựng được mã tiền tố không? Nếu có, viết mã mà DỰNG-MÃ cho.
2. Trong Ví dụ 10.8, nếu lượt 1 lấy E và C thay cho E và D, tổng số bit có đổi không?
3. Trong chứng minh Định lý 10.18, kết quả nào cho phép coi hai lá lấy ra ở lượt 1 là anh em trong một cây tối ưu?

::: solution Lời giải câu hỏi tự kiểm tra
1. $K=\tfrac12+\tfrac14+\tfrac14=1$, nên có; DỰNG-MÃ cho `0`, `10`, `11`.
2. Không. Định lý 10.18 đúng với mọi quy tắc phá hòa, nên mọi lần chạy cho cùng chi phí tối ưu 87 bit.
3. Bổ đề 10.16: có một cây tối ưu trong đó hai ký hiệu có số đếm nhỏ nhất là anh em ở độ sâu lớn nhất.
:::

Bộ nén tĩnh đọc dữ liệu hai lần, nên không dùng được cho dòng chỉ đọc một lần (Định nghĩa 08.1), và gửi bảng số đếm trước phần dữ liệu đã mã: 256 byte với mô hình bậc 0, $65\,536$ byte với mô hình bậc 1 (NG, tr. 24). Nếu bậc 1 rút ngắn phần dữ liệu đã mã 5%, phần đầu mục thêm $65\,280$ byte chỉ được bù khi phần dữ liệu đã mã dài hơn $65\,280/0{,}05=1\,305\,600$ byte.

<!-- note-topic-id: lec-10-topic-04 -->
## 3. Huffman thích nghi

Mô hình thích nghi bỏ cả lượt đọc thứ hai lẫn phần đầu mục: hai phía bắt đầu từ cùng một cây và cùng tăng số đếm sau mỗi ký hiệu. Thay cho chạy lại Thuật toán 10.14, tốn $O(k\log k)$ mỗi ký hiệu, chúng ta sửa cây trên đường từ lá lên gốc; điều đó cần một đặc trưng của cây Huffman kiểm được trên chính cây.

### 3.1 Tính chất anh em

::: example Ví dụ 10.11 (Danh sách nút của một cây Huffman)
**Dữ kiện.** Trọng số A: 1, B: 2, C: 2, D: 2, E: 10 (NG, tr. 68), lá đánh số theo thứ tự A, B, C, D, E. Thuật toán 10.14 ghép A, B thành 3; C, D thành 4; hai nút đó thành 7; 7 và E thành gốc 17. Danh sách các nút theo thứ tự bị lấy ra khỏi cấu trúc heap:

| Vị trí | #1 | #2 | #3 | #4 | #5 | #6 | #7 | #8 | #9 |
|---|---|---|---|---|---|---|---|---|---|
| Nút | A | B | C | D | (A, B) | (C, D) | (#5, #6) | E | gốc |
| Trọng số | 1 | 2 | 2 | 2 | 3 | 4 | 7 | 10 | 17 |

Trọng số không giảm, và các cặp (#1, #2), (#3, #4), (#5, #6), (#7, #8) là anh em.

**Quy ước bit.** Trong mỗi cặp, nút ở vị trí lẻ nhận bit 1, nút ở vị trí chẵn nhận bit 0. Đọc từ gốc: E = `0`, D = `100`, C = `101`, B = `110`, A = `111`.
:::

::: definition Định nghĩa 10.21 (Cây có trọng số và tính chất anh em)
- Một **cây có trọng số** (weighted tree) là cây nhị phân đầy đủ có $k'\ge2$ lá, mỗi lá mang một ký hiệu và một trọng số nguyên không âm, mỗi nút trong có trọng số $\operatorname{wt}$ bằng tổng trọng số hai con.
- Cây có trọng số có **tính chất anh em** (sibling property) khi các nút xếp được thành danh sách $v_1,\ldots,v_{2k'-1}$ với $\operatorname{wt}(v_1)\le\cdots\le\operatorname{wt}(v_{2k'-1})$ và với mỗi $j=1,\ldots,k'-1$, hai nút $v_{2j-1}$, $v_{2j}$ là anh em. Vị trí của $v_i$ viết là $\#i$; gốc ở vị trí cuối.
- Một **cây Huffman** cho một bộ trọng số lá là cây mà thuật toán Huffman có thể tạo ra trên các trọng số đó khi phá hòa tùy ý giữa các nút cùng trọng số, kể cả nút trong.
:::

Cây có gốc với hai con là lá A1 và một nút nặng 6, nút này có hai con là lá B2 và nút (C2, D2), cho danh sách trọng số $1,2,2,2,4,6,7$ không giảm. Nhưng #1 phải là A, lá duy nhất nặng 1, và #2 phải là một nút nặng 2, trong khi anh em của A nặng 6, nên không danh sách nào thỏa Định nghĩa 10.21. Cây này tốn $1+4+6+6=17$, còn cây Huffman tốn $2\cdot(1+2+2+2)=14$.

::: theorem Định lý 10.22 (Tính chất anh em đặc trưng cây Huffman)
**Giả thiết.** $T$ là cây có trọng số với $k'\ge2$ lá.

**Kết luận.** Nếu $T$ là cây Huffman thì $T$ có tính chất anh em. Khi mọi lá có trọng số ít nhất 1, điều ngược lại cũng đúng.
:::

::: proof
**Chiều thuận.** Ở lượt $r$, thuật toán lấy ra $\mu_r$ rồi $\nu_r$ và tạo cha của chúng. Mỗi nút khác gốc vào heap đúng một lần và ra đúng một lần, nên $\mu_1,\nu_1,\ldots,\mu_{k'-1},\nu_{k'-1}$, gốc là một danh sách mọi nút, với các cặp anh em ở đúng vị trí. Trong một lượt, $\operatorname{wt}(\mu_r)\le\operatorname{wt}(\nu_r)$. Sau lượt $r$, mọi nút còn trong heap nặng ít nhất $\operatorname{wt}(\nu_r)$, và nút mới nặng $\operatorname{wt}(\mu_r)+\operatorname{wt}(\nu_r)\ge\operatorname{wt}(\nu_r)$; vậy danh sách không giảm.

**Chiều ngược.** Mọi lá nặng ít nhất 1 nên mỗi nút trong nặng hơn hẳn từng con, và trong danh sách không giảm mỗi con đứng trước cha. Do đó $v_1$, $v_2$ là lá: một nút trong ở #1 hay #2 cần hai con đứng trước nó. Hai lá anh em này nhẹ nhất trong mọi nút, nên một lần chạy có thể phá hòa để lấy $v_1$ rồi $v_2$ ở lượt đầu. Bỏ $v_1$, $v_2$ và coi cha của chúng là một lá, ta được cây có $k'-1$ lá với danh sách $v_3,\ldots,v_{2k'-1}$ vẫn có tính chất anh em. Quy nạp theo $k'$, với cơ sở $k'=2$ là hai lá dưới gốc, cho một lần chạy tạo ra cây rút gọn; heap sau lượt đầu chứa đúng các lá của cây rút gọn, nên nối lượt đầu với lần chạy đó được $T$. $\square$
:::

Cài đặt lưu các nút trong một mảng theo vị trí, hai con của một nút ở hai chỉ số liền nhau, nên mảng chính là danh sách của Định nghĩa 10.21.

![Cây của Ví dụ 10.11 với vị trí #1 đến #9 trên mỗi nút; bên dưới là danh sách trọng số 1, 2, 2, 2, 3, 4, 7, 10, 17 với ngoặc nối các cặp anh em.](img/lec-10/note-tinh-chat-anh-em.svg)

Mỗi ngoặc dưới danh sách nối hai nút ở #$(2j-1)$, #$2j$, đúng các cặp anh em của Định nghĩa 10.21.

### 3.2 Phép tăng–đổi

Đọc thêm một A làm lá A và mọi tổ tiên của nó nặng thêm 1. Ở Ví dụ 10.11, tăng A từ 1 lên 2 cho danh sách $2,2,2,2,4,4,8,10,18$, vẫn không giảm; tăng tiếp lên 3 thì A ở #1 nặng 3 trước B, C, D nặng 2. Cách sửa là đưa nút sắp tăng tới cuối **khối** (block) của nó, đoạn liên tiếp các vị trí cùng trọng số, rồi mới tăng. Hai nút đổi chỗ cùng trọng số, nên không cha nào bị sai tổng.

::: algorithm Thuật toán 10.23 (Tăng–đổi)
**Đầu vào.** Cây có trọng số có tính chất anh em cùng danh sách vị trí; ký hiệu $s$ có lá trong cây.

**Đầu ra.** Cùng cây sau khi trọng số lá $s$ tăng 1.

**Giả thiết.** Trong danh sách, mỗi nút khác gốc đứng trước cha; mọi lá nặng ít nhất 1, trừ có thể lá $s$ mới thêm với trọng số 0.

**Các bước.**

- CẬP-NHẬT-CÂY$(s)$:
  1. $v\gets$ lá của $s$.
  2. Trong khi $v$ chưa là gốc:
     - *tìm cuối khối:* $\hat v\gets$ NÚT-CUỐI-KHỐI$(v)$, nút cuối khối (block leader), ở vị trí lớn nhất có trọng số bằng $\operatorname{wt}(v)$;
     - *đổi:* nếu $\hat v\ne v$, ĐỔI-NÚT$(v,\hat v)$ đổi chỗ hai cây con gốc $v$ và $\hat v$, mỗi vị trí giữ cha của nó;
     - *tăng:* $\operatorname{wt}(v)\gets\operatorname{wt}(v)+1$;
     - *lên cha:* $v\gets$ cha hiện tại của $v$.
  3. Tăng trọng số gốc thêm 1.

**Dừng.** Cha đứng sau vị trí mới của $v$ (Định lý 10.25), nên vị trí của $v$ tăng ngặt và vòng lặp dừng sau không quá $2k'-2$ lượt.
:::

::: example Ví dụ 10.12 (Tăng A từ 2 lên 3)
**Dữ kiện.** Danh sách sau lần tăng A từ 1 lên 2: A2, B2, C2, D2, (A, B)4, (C, D)4, #7 8, E10, gốc 18.

| $v$ (trọng số) | tìm cuối khối | đổi | tăng | lên cha |
|---|---|---|---|---|
| A ở #1 (2) | khối #1–#4, cuối là D ở #4 | A sang #4, D sang #1 | A: 3 | #6 |
| #6 (4) | khối #5–#6, cuối là #6 | không | 5 | #7 |
| #7 (8) | #7 | không | 9 | gốc |

Gốc thành 19. Danh sách D2, B2, C2, A3, (D, B)4, (C, A)5, #7 9, E10, gốc 19 không giảm, bốn cặp vẫn là anh em.
:::

::: example Ví dụ 10.13 (Tăng A từ 3 lên 5)
**Lần tăng 3 lên 4.** A ở #4 là nút duy nhất nặng 3; A, #6, #7, gốc tăng thành 4, 6, 10, 20, không phép đổi nào.

**Lần tăng 4 lên 5.**

| $v$ (trọng số) | tìm cuối khối | đổi | tăng | lên cha |
|---|---|---|---|---|
| A ở #4 (4) | khối #4–#5, cuối là nút (D, B) ở #5 | A sang #5, (D, B) sang #4 | A: 5 | #7 |
| #7 (10) | khối #7–#8, cuối là E ở #8 | #7 sang #8, E sang #7 | 11 | gốc |

Gốc thành 21. Danh sách D2, B2, C2, (D, B)4, A5, (C, #4)6, E10, (A, #6)11, gốc 21; độ dài từ mã E 1, A 2, C 3, B và D 4 bit.
:::

![Hai cây: sau lần tăng thứ hai, với phép đổi A và D; sau lần tăng thứ tư, với hai phép đổi, A lên độ sâu 2.](img/lec-10/note-tang-doi-a.svg)

Chỉ phép đổi làm thay đổi hình dạng cây: ở cây dưới, A lên độ sâu 2, cây con (D, B) xuống độ sâu 3. Nút cuối khối có thể là nút trong, như (D, B); phép đổi chỉ có nghĩa khi nó không chứa $v$.

Cài đặt dưới đây lưu cây theo vị trí, chỉ số 0 ứng với #1: trọng số `w`, ký hiệu của lá `ky_hieu`, cặp chỉ số hai con `con`, chỉ số cha `cha`.

```python fold
class Cay:
    """Cây có trọng số lưu theo vị trí; chỉ số cuối là gốc."""
    def __init__(self, w, ky_hieu, con):
        self.w, self.ky_hieu, self.con = list(w), list(ky_hieu), list(con)
        self.dung_cha()

    def dung_cha(self):
        """Tính cha của mọi nút và vị trí lá của mọi ký hiệu."""
        self.cha = [None] * len(self.w)
        for i, c in enumerate(self.con):
            if c:
                self.cha[c[0]] = self.cha[c[1]] = i
        self.la = {s: i for i, s in enumerate(self.ky_hieu) if s is not None}

def nut_cuoi_khoi(cay, v):
    """NÚT-CUỐI-KHỐI: vị trí lớn nhất có cùng trọng số với v; quét lên."""
    u = v
    while u + 1 < len(cay.w) and cay.w[u + 1] == cay.w[v]:
        u += 1
    return u

def doi_nut(cay, v, u):
    """ĐỔI-NÚT: đổi hai cây con ở vị trí v, u; mỗi vị trí giữ cha của nó."""
    for ds in (cay.w, cay.ky_hieu, cay.con):
        ds[v], ds[u] = ds[u], ds[v]
    cay.dung_cha()                             # O(k); cài đặt thật sửa O(1) con trỏ
```

```python fold
def cap_nhat_cay(cay, s):
    """CẬP-NHẬT-CÂY: tăng lá s và các tổ tiên, giữ tính chất anh em."""
    v, goc = cay.la[s], len(cay.w) - 1
    while v != goc:
        u = nut_cuoi_khoi(cay, v)              # tìm cuối khối
        if u != v:
            doi_nut(cay, v, u)                 # đổi
            v = u
        cay.w[v] += 1                          # tăng
        v = cay.cha[v]                         # lên cha
    cay.w[goc] += 1

def ma_tu(cay, s):
    """Từ mã của s: trong mỗi cặp, vị trí lẻ (#1, #3, ...) nhận bit 1."""
    bit, v = [], cay.la[s]
    while cay.cha[v] is not None:
        bit.append("1" if v % 2 == 0 else "0")   # chỉ số chẵn = vị trí lẻ
        v = cay.cha[v]
    return "".join(reversed(bit))

# Ví dụ 10.11: #1 A, #2 B, #3 C, #4 D, #5 (A,B), #6 (C,D), #7, #8 E, #9 gốc
# cay = Cay([1, 2, 2, 2, 3, 4, 7, 10, 17], list("ABCD") + [None] * 3 + ["E", None],
#           [None] * 4 + [(0, 1), (2, 3), (4, 5), None, (6, 7)])
# sau bốn lần cap_nhat_cay(cay, "A"): cay.w == [2, 2, 2, 4, 5, 6, 10, 11, 21]
```

::: lemma Bổ đề 10.24 (Nút cuối khối không là tổ tiên)
**Giả thiết.** Ở đầu một lượt của CẬP-NHẬT-CÂY trên cây thỏa giả thiết của Thuật toán 10.23, $v\ne$ gốc có trọng số $q$; mọi nút trong khác $v$ nặng bằng tổng hai con, và danh sách hiện thời vẫn đặt mỗi nút khác gốc trước cha.

**Kết luận.** Nút cuối khối $\hat v$ của $v$ không là tổ tiên, cũng không là hậu duệ thực sự của $v$.
:::

::: proof
Anh em $\sigma$ của $v$ có cây con không chứa $v$, nên nặng ít nhất 1. Cha của $v$ nặng $q+\operatorname{wt}(\sigma)\ge q+1$, và mỗi tổ tiên xa hơn nặng không ít hơn một tổ tiên gần hơn; vậy không tổ tiên nào nặng $q$. Mọi hậu duệ thực sự của $v$ đứng trước $v$, còn $\hat v$ đứng ở vị trí không nhỏ hơn vị trí của $v$. $\square$
:::

::: theorem Định lý 10.25 (Phép tăng–đổi giữ tính chất anh em)
**Giả thiết.** Cây và ký hiệu $s$ thỏa đầu vào và giả thiết của Thuật toán 10.23.

**Kết luận.** Sau CẬP-NHẬT-CÂY$(s)$, tính chất anh em được giữ, lá $s$ nặng thêm 1, các lá khác giữ nguyên. Khi mọi lá nặng ít nhất 1, cây là cây Huffman (Định lý 10.22), nên mã của nó tối ưu (Định lý 10.18).
:::

::: proof
Bất biến ở đầu mỗi lượt, với $v$ là nút sắp xử lý:

- (I1) trọng số không giảm theo vị trí;
- (I2) với mọi $j$, hai nút ở #$(2j-1)$, #$2j$ là anh em;
- (I3) mọi nút trong khác $v$ nặng bằng tổng hai con; nếu $v$ là nút trong, nó nhẹ hơn tổng hai con đúng 1;
- (I4) mọi nút đứng trước cha của nó.

**Khởi tạo.** Với $v$ là lá $s$, giả thiết cho (I1), (I2), (I4); (I3) đúng vì chưa trọng số nào đổi.

**Duy trì: tìm cuối khối và đổi.** Theo Bổ đề 10.24, hai cây con gốc $v$, $\hat v$ rời nhau. Hai nút cùng trọng số $q$ nên (I1), (I3) giữ nguyên, và mỗi vị trí giữ cha nên (I2) giữ nguyên. Về (I4): mỗi nút trong hai nút sang vị trí có cha đứng sau vị trí đó; các con của $v$ đứng trước vị trí cũ của $v$, nên trước vị trí mới; các con của $\hat v$ nặng dương và có tổng $q$, nên nhẹ hơn $q$ và đứng trước cả khối, tức trước vị trí cũ của $v$.

**Duy trì: tăng và lên cha.** $v$ đang ở cuối khối trọng số $q$; nút kế tiếp nặng ít nhất $q+1$, nên tăng $v$ thành $q+1$ giữ (I1). Giờ $v$ nặng đúng tổng hai con, còn cha của $v$ nhẹ hơn tổng hai con đúng 1, nên (I3) đúng với $v$ mới; không vị trí nào đổi.

**Kết thúc.** Khi $v$ là gốc, (I3) nói gốc thiếu đúng 1, và bước cuối tăng gốc. Cùng (I1), (I2), cây có tính chất anh em; chỉ lá $s$ đổi trọng số. $\square$
:::

Bất biến (I3) mô tả trạng thái giữa chừng ở Ví dụ 10.12: sau khi A thành 3, nút #6 vẫn ghi 4 dù hai con có tổng 5.

### 3.3 Ký hiệu mới, co và dựng lại, đồng bộ hai phía

Cây khởi tạo có hai lá trọng số 1 dưới gốc trọng số 2: **ký hiệu thoát** (escape symbol) `ESCAPE` ở #1 và `EOS` ở #2; hai lá này không bao giờ được tăng. Một byte chưa có lá được gửi bằng từ mã của `ESCAPE` rồi 8 bit thô; sau đó THÊM-LÁ tách nút nhẹ nhất ở #1 thành lá mới trọng số 0 và nút cũ.

Trọng số chỉ tăng, mà trọng số và độ dài từ mã phải vừa biến nguyên của cài đặt, nên khi gốc đạt ngưỡng $W_{\max}$ (`0x8000` $=32\,768$, NG, tr. 88), mọi lá $\omega$ được co (rescaling) thành $\lfloor(\omega+1)/2\rfloor$ rồi cây được dựng lại (rebuilding). Giữ hình dạng cũ có thể làm mất tính chất anh em với cả hai cách co; Bài tập 10.5 cho cách chia đôi bỏ phần lẻ.

Với cách làm tròn lên, cây Huffman của $1,1,3,3,6$ là $(6,(3,(3,(1,1))))$. Phép co cho các lá $1,1,2,2,3$ và các nút trong $2,4,6,9$; danh sách không giảm đặt nút 4 và nút 6 ở #7, #8, nhưng anh em của nút 4 là lá 2.

::: algorithm Thuật toán 10.26 (Huffman thích nghi: THÊM-LÁ, CO-VÀ-DỰNG-LẠI, MÃ-HÓA-THÍCH-NGHI, GIẢI-MÃ-THÍCH-NGHI)
**Đầu vào.** Bộ mã: thông điệp byte $x_1\cdots x_n$. Bộ giải mã: dòng bit.

**Đầu ra.** Bộ mã: dòng bit. Bộ giải mã: $x_1\cdots x_n$.

**Giả thiết.** Hai phía dùng cùng cây khởi tạo, quy ước bit của Ví dụ 10.11, ngưỡng $W_{\max}$, các thủ tục dưới đây và CẬP-NHẬT-CÂY của Thuật toán 10.23.

**Các bước.**

- THÊM-LÁ$(s)$:
  1. *dời:* mọi nút ở #$i$ với $i\ge2$ sang #$(i+2)$.
  2. *tách #1:* nút cũ ở #1 sang #2; lá mới $s$ nặng 0 vào #1; một nút trong mới ở #3, nặng như nút cũ, nhận hai nút đó làm con và thay nút cũ làm con của cha nó.
- CO-VÀ-DỰNG-LẠI:
  1. *co:* giữ các lá, bỏ mọi nút trong, thay mỗi trọng số lá $\omega$ bằng $\lfloor(\omega+1)/2\rfloor$.
  2. *đánh số lá:* đánh số các lá theo vị trí của chúng trong danh sách cũ, #1 trước.
  3. *dựng lại:* chạy VUN-HEAP, các lượt lấy hai đỉnh–ghép–đẩy vào và LẤY-ĐỈNH gốc của Thuật toán 10.14 trên mọi lá, kể cả lá nặng 0; danh sách vị trí mới là thứ tự các nút bị lấy ra khỏi heap, gốc ở cuối.
- MÃ-HÓA-THÍCH-NGHI$(x)$:
  1. Khởi tạo cây.
  2. Với mỗi $t=1,\ldots,n$:
     - *phát:* nếu $x_t$ có lá, phát từ mã của nó; nếu không, phát từ mã của `ESCAPE` rồi 8 bit của $x_t$, và THÊM-LÁ$(x_t)$;
     - *cập nhật:* nếu gốc nặng $W_{\max}$, CO-VÀ-DỰNG-LẠI; rồi CẬP-NHẬT-CÂY$(x_t)$.
  3. Phát từ mã của `EOS`.
- GIẢI-MÃ-THÍCH-NGHI:
  1. Khởi tạo cây.
  2. Lặp:
     - *đọc từ mã:* đi từ gốc theo từng bit tới một lá; nếu lá là `EOS` thì dừng;
     - *ký hiệu:* nếu lá là `ESCAPE`, đọc 8 bit thành $s$ và THÊM-LÁ$(s)$; nếu không, $s$ là ký hiệu của lá; phát $s$;
     - *cập nhật:* như bước *cập nhật* của bộ mã.

**Dừng.** Bộ mã dừng sau $n$ ký hiệu; bộ giải mã dừng ở từ mã của `EOS`.

**Trường hợp biên.** Thông điệp rỗng thành một bit `0`, từ mã của `EOS` ở #2 trên cây khởi tạo; byte đầu tiên luôn đi qua `ESCAPE`. Phép co giữ `ESCAPE`, `EOS` nặng 1 và giữ lá vừa thêm nặng 0.
:::

::: example Ví dụ 10.14 (Thêm E vào cây A1, B2, C2, D3)
**Dữ kiện.** Bỏ qua `ESCAPE`, `EOS`: danh sách A1, B2, C2, D3, (A, B)3, (C, D)5, gốc 8. Ký hiệu tiếp theo là E, mã ASCII $69$: phát từ mã của `ESCAPE`, rồi `01000101`.

**THÊM-LÁ.** Vị trí của A thành nút trong trọng số 1 với hai con E0 ở #1 và A1 ở #2; mọi vị trí cũ lùi 2: E0, A1, (E, A)1, B2, C2, D3, (#3, B)3, (C, D)5, gốc 8.

**CẬP-NHẬT-CÂY.** E là nút duy nhất nặng 0, tăng thành 1; cha #3 là cuối khối trọng số 1, tăng thành 2; cha #7 là cuối khối trọng số 3, tăng thành 4; gốc thành 9. Danh sách $1,1,2,2,2,3,4,5,9$; theo quy ước bit của Ví dụ 10.11, E = `111`, A = `110`.
:::

![Hai cây: trước khi thêm E; sau khi thêm E dưới vị trí cũ của A và cập nhật, đường từ E tới gốc tô đậm.](img/lec-10/note-them-la-trong-so-0.svg)

Trong các lá cũ chỉ A, lá nhẹ nhất, dài thêm 1 bit.

::: example Ví dụ 10.15 (Dựng lại cây từ bốn lá)
**Dữ kiện.** Sau khi co, A: 1, B: 3, C: 5, D: 7 (NG, tr. 86), theo thứ tự vị trí cũ A, B, C, D.

**Dựng lại.** A1 và B3 thành 4; (A, B)4 và C5 thành 9; D7 và 9 thành gốc 16. Danh sách A1, B3, (A, B)4, C5, D7, 9, gốc 16; độ sâu D 1, C 2, A 3, B 3.
:::

```python fold
def them_la(cay, s):
    """THÊM-LÁ: #1 thành nút trong có hai con: lá mới s (trọng số 0) ở #1, nút cũ ở #2."""
    dich = lambda c: c and (c[0] + 2, c[1] + 2)       # mọi vị trí cũ lùi 2
    cay.w = [0, cay.w[0]] + cay.w
    cay.ky_hieu = [s, cay.ky_hieu[0], None] + cay.ky_hieu[1:]
    cay.con = [None, dich(cay.con[0]), (0, 1)] + [dich(c) for c in cay.con[1:]]
    cay.dung_cha()

def ma_hoa_thich_nghi(x):
    """MÃ-HÓA-THÍCH-NGHI, bỏ qua bước co (gốc chưa đạt W_max)."""
    cay, ra = Cay([1, 1, 2], ["ESCAPE", "EOS", None], [None, None, (0, 1)]), []
    for s in x:
        if s in cay.la:
            ra.append(ma_tu(cay, s))
        else:
            ra.append(ma_tu(cay, "ESCAPE") + format(ord(s), "08b"))
            them_la(cay, s)
        cap_nhat_cay(cay, s)
    return "".join(ra) + ma_tu(cay, "EOS")

def giai_ma_thich_nghi(bit):
    """GIẢI-MÃ-THÍCH-NGHI, bỏ qua bước co như bộ mã."""
    cay, ra, i = Cay([1, 1, 2], ["ESCAPE", "EOS", None], [None, None, (0, 1)]), [], 0
    while True:
        v = len(cay.w) - 1                     # đọc từ mã: đi từ gốc tới lá
        while cay.con[v]:
            chan, le = sorted(cay.con[v])      # chỉ số chẵn nhận bit 1
            v = chan if bit[i] == "1" else le
            i += 1
        s = cay.ky_hieu[v]
        if s == "EOS":
            return "".join(ra)
        if s == "ESCAPE":                      # ký hiệu mới: 8 bit thô
            s, i = chr(int(bit[i:i + 8], 2)), i + 8
            them_la(cay, s)
        ra.append(s)
        cap_nhat_cay(cay, s)                   # cập nhật như bộ mã

# giai_ma_thich_nghi("1011000011") -> 'a'
```

Theo chứng minh chiều thuận của Định lý 10.22, danh sách sau bước *dựng lại* có tính chất anh em, kể cả khi có lá nặng 0, nên Thuật toán 10.23 chạy tiếp được.

::: proposition Mệnh đề 10.27 (Đồng bộ hai phía)
**Giả thiết.** Hai phía chạy Thuật toán 10.26 với cùng giả thiết; dòng bit truyền không lỗi.

**Kết luận.** Trước ký hiệu thứ $t$, với mọi $t=1,\ldots,n+1$ (ký hiệu thứ $n+1$ là `EOS`), hai phía có cùng cây; bộ giải mã trả đúng $x_1\cdots x_n$.
:::

::: proof
Quy nạp theo $t$. Với $t=1$, hai phía có cùng cây khởi tạo. Nếu hai phía có cùng cây $T_t$, mã của nó là mã tiền tố, nên theo Mệnh đề 10.9(c), bộ giải mã tới đúng lá mà bộ mã đã dùng. Hai phía biết cùng $x_t$, và các thủ tục cập nhật là tất định, nên hai phía có cùng $T_{t+1}$. $\square$
:::

::: proposition Mệnh đề 10.28 (Chi phí của Huffman thích nghi)
**Giả thiết.** Cây có $k'\le258$ lá (256 byte, `ESCAPE`, `EOS`); $W_{\max}=32\,768$; NÚT-CUỐI-KHỐI và ĐỔI-NÚT dùng con trỏ tới cuối mỗi khối, mỗi phép $O(1)$ (Knuth, 1985).

**Kết luận.**

- (a) Không kể phép dựng lại, mỗi ký hiệu tốn $O(k')$ thời gian trong trường hợp xấu nhất; $O(k'^2)$ nếu NÚT-CUỐI-KHỐI quét tuyến tính.
- (b) Giữa hai lần dựng lại có ít nhất $16\,255$ ký hiệu, nên một lần dựng lại, tốn $O(k'\log k')$, khấu hao còn $O(k'\log k'/W_{\max})$ mỗi ký hiệu.
:::

::: proof
**Phần (a).** Đi cây và CẬP-NHẬT-CÂY mỗi việc qua không quá $k'-1$ nút, vì cây có $k'-1$ nút trong.

**Phần (b).** Sau một lần co, gốc nặng $\sum_\omega\lfloor(\omega+1)/2\rfloor\le(W_{\max}+k')/2\le16\,513$. Mỗi ký hiệu tăng gốc đúng 1, nên gốc cần ít nhất $32\,768-16\,513=16\,255$ ký hiệu để lại đạt $W_{\max}$. Một lần dựng lại tốn $O(k'\log k')$ theo Mệnh đề 10.20. $\square$
:::

::: remark Nhận xét 10.29 (Trong thực hành: Huffman thích nghi trong compact(1))
Lệnh `compact(1)` của 4.2BSD là bộ nén Huffman thích nghi một lượt: tệp nén không mang theo cây giải mã. Tính đúng của định dạng chỉ dựa vào Mệnh đề 10.27.
:::

::: exercise Bài tập 10.5 (Chia đôi bỏ phần lẻ và làm tròn lên)
Cây Huffman của A: 3, B: 3, C: 6, D: 6 có (A, B) và (C, D) dưới gốc 18 (NG, Hình 4.7, tr. 76). (a) Chia đôi bỏ phần lẻ, giữ hình dạng cũ, kiểm tính chất anh em; rồi dựng cây Huffman cho các trọng số mới. (b) Co bằng $\lfloor(\omega+1)/2\rfloor$, giữ hình dạng cũ, kiểm tính chất anh em.
:::

::: hint
Trong danh sách không giảm, nút trọng số 2 phải đứng ở #3.
:::

::: solution
**(a)** A1, B1, C3, D3; (A, B) nặng 2, (C, D) nặng 6. Danh sách không giảm buộc A1, B1, (A, B)2, C3, D3: cặp #3, #4 không là anh em. Dựng lại: A1, B1 thành 2; 2, C3 thành 5; D3, 5 thành 8; danh sách $1,1,2,3,3,5,8$.

**(b)** A2, B2, C3, D3; nút trong 4, 6, gốc 10. Danh sách $2,2,3,3,4,6,10$ với các cặp (A, B), (C, D), (4, 6): cây giữ tính chất anh em.
:::

**Câu hỏi tự kiểm tra.**

1. Ở lần tăng thứ hai của Ví dụ 10.12, vì sao A đổi với D mà không đổi với B?
2. Thông điệp gồm một byte `a` (mã ASCII 97). Viết dòng bit mà MÃ-HÓA-THÍCH-NGHI phát.
3. Trong chứng minh Bổ đề 10.24, vì sao nút cuối khối của $v$ không thể là cha của $v$?

::: solution Lời giải câu hỏi tự kiểm tra
1. NÚT-CUỐI-KHỐI chọn vị trí lớn nhất trong khối trọng số 2, tức #4, nơi D đứng. Đổi với B thì A sang #2 và sau khi tăng, A3 đứng trước C2, D2, nên danh sách có chỗ giảm (3 rồi 2).
2. `ESCAPE` ở #1 có từ mã `1`, rồi 8 bit `01100001`. THÊM-LÁ cho a0, `ESCAPE`1, (a, `ESCAPE`)1, `EOS`1, gốc 2. CẬP-NHẬT-CÂY tăng a; nút (a, `ESCAPE`) ở #3 đổi với `EOS` ở #4, cuối khối trọng số 1, rồi tăng thành 2. `EOS` giờ ở #3, con của gốc: từ mã `1`. Dòng bit `1` `01100001` `1`.
3. Anh em của $v$ nặng ít nhất 1, nên cha của $v$ nặng ít nhất $q+1$, không cùng khối trọng số $q$ với $v$.
:::

Hai mã Huffman cho mỗi ký hiệu một từ mã có số nguyên bit, không dưới 1 bit. Với nguồn nhị phân phát 0 với xác suất $0{,}9$, entropy là $H\approx0{,}469$ bit mỗi ký hiệu, nên mọi mã ký hiệu thừa ít nhất $1-H\approx0{,}531$ bit mỗi ký hiệu, nhiều hơn chính $H$.

<!-- note-topic-id: lec-10-topic-05 -->
## 4. Mã cả thông điệp: mã số học

Với bảy chữ A và `EOS` của Ví dụ 10.5, bài toán mã cả thông điệp (Định nghĩa 10.8) đòi xấp xỉ $4{,}386$ bit cộng một hằng số, thay cho 8 bit.

Mã số học coi cả thông điệp là một ký hiệu, nhưng không liệt kê $k^n$ thông điệp. Nó gán cho mỗi thông điệp một khoảng con của $[0;1)$ có độ rộng bằng xác suất của thông điệp; các khoảng rời nhau, nên một số nhị phân ngắn nằm trong khoảng đủ để nhận ra thông điệp, và số bit cần xấp xỉ $-\log_2w$ với $w$ là độ rộng, tức $I(x)$.

### 4.1 Khoảng của một chuỗi

::: definition Định nghĩa 10.30 (Xác suất tích lũy và khoảng chuỗi)
Cho mô hình tĩnh $P$ với mọi $p_s>0$ và thứ tự cố định trên $\Sigma$.

- **Xác suất tích lũy** (cumulative probability) trước $s$ là $F(s)=\sum_{s'<s}p_{s'}$; **khoảng ký hiệu** (symbol interval) của $s$ là $[F(s);\,F(s)+p_s)$.
- **Khoảng chuỗi** (sequence interval) của $x_1\cdots x_t$ là $[a_t;\,a_t+w_t)$ với $a_0=0$, $w_0=1$ và
$$
\begin{aligned}
a_t&=a_{t-1}+w_{t-1}F(x_t),\\
w_t&=w_{t-1}\,p_{x_t}.
\end{aligned}
$$
:::

Các khoảng là nửa mở, nên điểm $0{,}2$ dưới đây thuộc B chứ không thuộc A.

::: example Ví dụ 10.16 (Khoảng chuỗi của BILL GATES)
**Dữ kiện.** Mười ký hiệu kể cả khoảng trắng (viết ␣), mô hình tĩnh (NG, tr. 97):

| Ký hiệu | ␣ | A | B | E | G | I | L | S | T |
|---|---|---|---|---|---|---|---|---|---|
| $p_s$ | $0{,}1$ | $0{,}1$ | $0{,}1$ | $0{,}1$ | $0{,}1$ | $0{,}1$ | $0{,}2$ | $0{,}1$ | $0{,}1$ |
| $F(s)$ | $0$ | $0{,}1$ | $0{,}2$ | $0{,}3$ | $0{,}4$ | $0{,}5$ | $0{,}6$ | $0{,}8$ | $0{,}9$ |

**Thu hẹp.**

| $t$ | $x_t$ | $a_t$ | $w_t$ |
|---|---|---|---|
| 1 | B | $0{,}2$ | $10^{-1}$ |
| 2 | I | $0{,}2+0{,}1\cdot0{,}5=0{,}25$ | $10^{-2}$ |
| 3 | L | $0{,}25+0{,}01\cdot0{,}6=0{,}256$ | $2\cdot10^{-3}$ |
| 4 | L | $0{,}256+0{,}002\cdot0{,}6=0{,}2572$ | $4\cdot10^{-4}$ |
| 5 | ␣ | $0{,}2572$ | $4\cdot10^{-5}$ |
| 6 | G | $0{,}2572+4\cdot10^{-5}\cdot0{,}4=0{,}257216$ | $4\cdot10^{-6}$ |
| 7 | A | $0{,}2572164$ | $4\cdot10^{-7}$ |
| 8 | T | $0{,}25721676$ | $4\cdot10^{-8}$ |
| 9 | E | $0{,}257216772$ | $4\cdot10^{-9}$ |
| 10 | S | $0{,}2572167752$ | $4\cdot10^{-10}$ |

Độ rộng cuối $0{,}1^8\cdot0{,}2^2=4\cdot10^{-10}$ cho $I(x)\approx31{,}22$ bit.
:::

![Ba thanh chia thành chín khoảng ký hiệu; thanh dưới phóng to ô B, rồi ô I của thanh trên; sau B, I, L, khoảng là từ 0,256 tới 0,258.](img/lec-10/note-khoang-bill-gates.svg)

Mỗi thanh dưới phóng to ô được tô ở thanh trên, với cùng phép chia.

::: proposition Mệnh đề 10.31 (Khoảng chuỗi lồng nhau, độ rộng bằng xác suất, phân hoạch)
**Giả thiết.** Mô hình tĩnh $P$ với mọi $p_s>0$.

**Kết luận.**

- (a) $[a_t;\,a_t+w_t)\subseteq[a_{t-1};\,a_{t-1}+w_{t-1})$ với mọi $t\ge1$.
- (b) $w_n=\prod_{t=1}^{n}p_{x_t}$, nên $-\log_2w_n=I(x)$.
- (c) Với mỗi $n$, khoảng chuỗi của $k^n$ thông điệp độ dài $n$ đôi một rời nhau và có hợp bằng $[0;1)$.

Với mô hình thích nghi, thay $p_{x_t}$, $F$ bằng phân phối ở vị trí $t$; kết luận giữ nguyên.
:::

::: proof
**Phần (a), (b).** Từ $0\le F(x_t)$ và $F(x_t)+p_{x_t}\le1$: $a_t\ge a_{t-1}$ và $a_t+w_t=a_{t-1}+w_{t-1}(F(x_t)+p_{x_t})\le a_{t-1}+w_{t-1}$. Công thức của $w_t$ với $w_0=1$ cho (b).

**Phần (c).** Quy nạp theo $n$; với $n=0$, chuỗi rỗng có khoảng $[0;1)$. Với chuỗi $y$ độ dài $n-1$ có khoảng $[a;\,a+w)$ và các ký hiệu $\varsigma_1<\cdots<\varsigma_k$, các khoảng của $y\varsigma_i$ là $[a+wF(\varsigma_i);\,a+wF(\varsigma_{i+1}))$, quy ước $F(\varsigma_{k+1})=1$. Chúng nằm liền nhau từ $a$ tới $a+w$, nên rời nhau và có hợp $[a;\,a+w)$; lấy hợp theo mọi $y$. $\square$
:::

### 4.2 Mã hóa và giải mã số học

Bộ mã phát một số nhị phân ngắn trong khoảng cuối. Bộ giải mã xem số đó thuộc khoảng ký hiệu nào, rồi đưa nó về thang $[0;1)$ để tìm ký hiệu tiếp theo.

::: algorithm Thuật toán 10.32 (Mã số học với số thực)
**Đầu vào.** Mô hình tĩnh $P$, $F$ với mọi $p_s>0$. Bộ mã: thông điệp $x_1\cdots x_n$ kết thúc bằng `EOS`. Bộ giải mã: chuỗi bit.

**Đầu ra.** Bộ mã: chuỗi bit. Bộ giải mã: $x_1\cdots x_n$.

**Giả thiết.** Phép tính số thực chính xác; hai phía dùng cùng $P$ và cùng thứ tự ký hiệu.

**Các bước.**

- THU-HẸP$(a,w,s)$: trả $a+wF(s)$ và $w\,p_s$.
- CHỌN-ĐIỂM$(a,w)$:
  1. $\lambda\gets\lceil-\log_2w\rceil+1$.
  2. Trả $\lambda$ bit đầu của khai triển nhị phân của trung điểm $a+w/2$.
- MÃ-HÓA-SỐ-HỌC$(x)$:
  1. $a\gets0$, $w\gets1$.
  2. Với mỗi $t=1,\ldots,n$: *thu hẹp* $(a,w)\gets$ THU-HẸP$(a,w,x_t)$.
  3. Phát CHỌN-ĐIỂM$(a,w)$.
- TÌM-KÝ-HIỆU$(\zeta)$: trả ký hiệu $s$ có $F(s)\le\zeta<F(s)+p_s$.
- GIẢI-MÃ-SỐ-HỌC:
  1. $\zeta\gets$ số nhị phân đã nhận.
  2. Lặp:
     - *tìm ký hiệu:* $s\gets$ TÌM-KÝ-HIỆU$(\zeta)$; phát $s$;
     - *dừng:* nếu $s=$ `EOS` thì dừng;
     - *đưa về $[0;1)$:* $\zeta\gets(\zeta-F(s))/p_s$.

**Dừng.** Bộ mã dừng sau $n$ ký hiệu; bộ giải mã dừng khi phát `EOS`.

**Trường hợp biên.** Khi $\zeta$ trùng cận dưới của một khoảng ký hiệu, $\zeta$ thuộc khoảng đó. Ký hiệu có $p_s=0$ có khoảng rỗng và không mã được.
:::

::: example Ví dụ 10.17 (Mã hóa và giải mã bảy chữ A và EOS)
**Dữ kiện.** A: $0{,}9$, `EOS`: $0{,}1$ theo thứ tự đó: $F(\mathrm A)=0$, $F(\texttt{EOS})=0{,}9$; thông điệp gồm bảy chữ A rồi `EOS`.

**Thu hẹp.** Với A, $a$ giữ 0 và $w$ nhân $0{,}9$: $w$ lần lượt bằng $0{,}9$; $0{,}81$; $0{,}729$; $0{,}6561$; $0{,}59049$; $0{,}531441$; $0{,}4782969$. Với `EOS`:
$$
\begin{aligned}
a_8&=0{,}4782969\cdot0{,}9\\
&=0{,}43046721,\\
w_8&=0{,}4782969\cdot0{,}1\\
&=0{,}04782969.
\end{aligned}
$$

**CHỌN-ĐIỂM.** $I(x)=-\log_2w_8\approx4{,}386$, nên $\lambda=\lceil4{,}386\rceil+1=6$. Trung điểm $0{,}43046721+0{,}02391485\approx0{,}45438$, nhân $2^6$ được $29{,}08$; phần nguyên $29$ viết 6 bit là `011101`.

**Giải mã.** Khi $\zeta<0{,}9$, ký hiệu là A và $\zeta\gets\zeta/0{,}9$. Từ $\zeta=29/64=0{,}453125$, bảy lượt cho A với $\zeta$ lần lượt bằng $0{,}453125$; $0{,}503472$; $0{,}559414$; $0{,}621571$; $0{,}690634$; $0{,}767371$; $0{,}852635$, rồi $\zeta=0{,}947372\ge0{,}9$ cho `EOS` và dừng.
:::

Theo CHỌN-ĐIỂM, BILL GATES cần $\lambda=\lceil31{,}22\rceil+1=33$ bit. Bảng chữ của nó không có `EOS`: giải mã $\zeta=a_{10}$ cho đúng mười ký hiệu rồi $\zeta=0$, vẫn thuộc khoảng của ␣, nên bộ giải mã phát thêm ký hiệu.

```python fold
from fractions import Fraction

def thu_hep(a, w, s, p, F):
    """THU-HẸP: [a; a + w) thành khoảng con của ký hiệu s."""
    return a + w * F[s], w * p[s]

def chon_diem(a, w):
    """CHỌN-ĐIỂM: lambda = ceil(-log2 w) + 1 bit đầu của trung điểm a + w/2."""
    L = 0
    while Fraction(1, 2 ** L) > w:             # L = ceil(-log2 w)
        L += 1
    lam = L + 1
    return format(int((a + w / 2) * 2 ** lam), f"0{lam}b")

def ma_hoa_so_hoc(x, p, F):
    a, w = Fraction(0), Fraction(1)
    for s in x:
        a, w = thu_hep(a, w, s, p, F)          # thu hẹp
    return chon_diem(a, w)

def tim_ky_hieu(zeta, p, F):
    """TÌM-KÝ-HIỆU: ký hiệu s có F(s) <= zeta < F(s) + p(s); quét, O(k)."""
    for s in F:
        if F[s] <= zeta < F[s] + p[s]:
            return s

def giai_ma_so_hoc(bit, p, F):
    zeta, x = Fraction(int(bit, 2), 2 ** len(bit)), []
    while not x or x[-1] != "EOS":
        s = tim_ky_hieu(zeta, p, F)            # tìm ký hiệu
        x.append(s)
        zeta = (zeta - F[s]) / p[s]            # đưa về [0; 1)
    return x

# p = {"A": Fraction(9, 10), "EOS": Fraction(1, 10)}; F = {"A": 0, "EOS": Fraction(9, 10)}
# ma_hoa_so_hoc(["A"] * 7 + ["EOS"], p, F) -> '011101'
# giai_ma_so_hoc('011101', p, F) -> ['A'] * 7 + ['EOS']
```

### 4.3 Ký hiệu kết thúc và độ dài mã

Bước *đưa về $[0;1)$* đúng vì $\zeta\mapsto(\zeta-F(x_1))/p_{x_1}$ đưa khoảng chuỗi của $x$ về khoảng chuỗi của $x_2\cdots x_n$; quy nạp theo $n$.

Với `EOS`, các thông điệp có độ dài khác nhau, và khoảng chuỗi của chúng vẫn rời nhau:

::: proposition Mệnh đề 10.33 (Thông điệp kết thúc bằng EOS)
**Giả thiết.** $p_{\texttt{EOS}}>0$; $x\ne y$ là hai thông điệp, mỗi thông điệp có `EOS` ở vị trí cuối và chỉ ở đó.

**Kết luận.** Khoảng chuỗi của $x$ và của $y$ rời nhau.
:::

::: proof
Nếu $x$ là phần đầu của $y$ thì `EOS` cuối của $x$ nằm giữa $y$, vô lý; tương tự khi đổi vai. Vậy có vị trí đầu tiên $t$ với $x_t\ne y_t$. Theo Mệnh đề 10.31(c), khoảng của $x_1\cdots x_t$ và $y_1\cdots y_t$ rời nhau, và theo (a), khoảng của $x$, $y$ nằm trong hai khoảng đó. $\square$
:::

::: example Ví dụ 10.18 (Chuỗi bit ngắn hơn cho bảy chữ A và EOS)
**Dữ kiện.** Khoảng chuỗi cuối của Ví dụ 10.17 là $[0{,}43046721;\,0{,}4782969)$; chuỗi `011101` có khoảng mã $[0{,}453125;\,0{,}46875)$.

**Chuỗi ngắn hơn.** `01110` có khoảng mã $[0{,}4375;\,0{,}46875)$, nằm trong khoảng cuối; `0111` có khoảng mã $[0{,}4375;\,0{,}5)$, vượt cận trên $0{,}4783$.
:::

![Khoảng chuỗi từ 0,4305 tới 0,4783 của bảy chữ A và EOS; khoảng mã của 01110 và 011101 nằm trong nó; khoảng mã của 0111 vượt cận trên.](img/lec-10/note-khoang-ma-trong-khoang-chuoi.svg)

Khi khoảng mã nằm trọn trong khoảng chuỗi, mọi cách nối thêm bit vẫn chỉ vào khoảng chuỗi đó. Chuỗi `0111` biểu diễn $0{,}4375$, nằm trong khoảng chuỗi, nhưng nối thêm `1111` cho $127/256\approx0{,}496$, nằm ngoài.

::: theorem Định lý 10.34 (Khoảng mã trong khoảng chuỗi và cận độ dài)
**Giả thiết.** Khoảng chuỗi cuối $[a_n;\,a_n+w_n)$ với $w_n>0$; $\lambda=\lceil-\log_2w_n\rceil+1$ và $b_1\cdots b_\lambda$ là $\lambda$ bit đầu của $a_n+w_n/2$, tức $z=0{,}b_1\cdots b_\lambda=2^{-\lambda}\lfloor2^\lambda(a_n+w_n/2)\rfloor$.

**Kết luận.**

- (a) $J(b_1\cdots b_\lambda)=[z;\,z+2^{-\lambda})\subseteq[a_n;\,a_n+w_n)$.
- (b) Khi các khoảng chuỗi đôi một rời nhau (cùng độ dài, hoặc cùng kết thúc bằng `EOS`), các chuỗi bit tạo thành mã tiền tố.
- (c) $I(x)\le\lambda<I(x)+2$, và mọi chuỗi bit có khoảng mã nằm trong khoảng chuỗi dài ít nhất $I(x)$.
:::

::: proof
**Bước lưới.** $\lambda\ge-\log_2w_n+1$ cho $2^{-\lambda}\le w_n/2$.

**Hai đầu.** Từ $\lfloor\upsilon\rfloor>\upsilon-1$: $z>a_n+w_n/2-2^{-\lambda}\ge a_n$. Từ $\lfloor\upsilon\rfloor\le\upsilon$: $z+2^{-\lambda}\le a_n+w_n/2+2^{-\lambda}\le a_n+w_n$. Vì $a_n+w_n\le1$, $2^\lambda z$ là số nguyên trong $[0;\,2^\lambda)$; vậy (a) đúng.

**Phần (b).** Khoảng mã của mỗi chuỗi nằm trong khoảng chuỗi của nó, nên các khoảng mã đôi một rời nhau, và theo chứng minh Định lý 10.11, các chuỗi có điều kiện tiền tố.

**Phần (c).** $\lambda<-\log_2w_n+2=I(x)+2$ và $\lambda\ge I(x)+1$. Một chuỗi $\lambda'$ bit có khoảng mã trong khoảng chuỗi thì $2^{-\lambda'}\le w_n$, tức $\lambda'\ge I(x)$. $\square$
:::

::: corollary Hệ quả 10.35 (Độ dài kỳ vọng của mã số học)
**Giả thiết.** $X=X_1\cdots X_n$ gồm $n$ ký hiệu độc lập cùng phân phối $P$; mã số học dùng đúng $P$, độ dài $n$ đã biết.

**Kết luận.** $nH(P)\le\mathbb E[\lambda(X)]<nH(P)+2$.
:::

::: proof
$\mathbb E[I(X)]=\sum_t\mathbb E[-\log_2p_{X_t}]=nH(P)$; lấy kỳ vọng hai vế của Định lý 10.34(c). $\square$
:::

Phần thừa của mã Huffman là $n(\bar\ell(c_{\mathrm H})-H(P))$, tăng tuyến tính theo $n$ khi các xác suất không đều là lũy thừa của $\tfrac12$; của mã số học dưới 2 bit cho cả thông điệp. Mỗi ký hiệu tốn một lần THU-HẸP, và bộ giải mã thêm một lần TÌM-KÝ-HIỆU, $O(\log k)$ khi tìm nhị phân trên $F$.

::: exercise Bài tập 10.6 (Ba ký hiệu và một số thập phân)
Mô hình $p(\mathrm a)=0{,}2$, $p(\mathrm b)=0{,}5$, $p(\mathrm c)=0{,}3$ theo thứ tự a, b, c (CMU, trang chiếu 39–44). Tính khoảng chuỗi của bac, chuỗi bit theo CHỌN-ĐIỂM và chuỗi bit ngắn nhất có khoảng mã trong khoảng chuỗi. Giải mã $0{,}49$ khi thông điệp có 3 ký hiệu.
:::

::: hint
$F(\mathrm a)=0$, $F(\mathrm b)=0{,}2$, $F(\mathrm c)=0{,}7$.
:::

::: solution
**Khoảng chuỗi.** b cho $[0{,}2;\,0{,}7)$; a cho $[0{,}2;\,0{,}3)$; c cho $a_3=0{,}2+0{,}1\cdot0{,}7=0{,}27$, $w_3=0{,}03$: $[0{,}27;\,0{,}3)$.

**Chuỗi bit.** $I=-\log_20{,}03\approx5{,}06$, nên $\lambda=7$. Trung điểm $0{,}285$ nhân $2^7$ được $36{,}48$: chuỗi `0100100`, khoảng mã $[0{,}28125;\,0{,}2890625)$. Chuỗi 6 bit `010010` có khoảng mã $[0{,}28125;\,0{,}296875)$, cũng nằm trong; mọi chuỗi 5 bit có khoảng rộng $1/32>0{,}03$. Chuỗi ngắn nhất có 6 bit.

**Giải mã $0{,}49$.** $0{,}49$ cho b, $\zeta\gets0{,}58$; $0{,}58$ cho b, $\zeta\gets0{,}76$; $0{,}76$ cho c. Thông điệp là bbc.
:::

**Câu hỏi tự kiểm tra.**

1. Với mô hình của Ví dụ 10.16, tính khoảng chuỗi của LL.
2. Vì sao CHỌN-ĐIỂM lấy trung điểm, không lấy cận dưới $a_n$?

::: solution Lời giải câu hỏi tự kiểm tra
1. L cho $[0{,}6;\,0{,}8)$; L tiếp theo cho $a_2=0{,}6+0{,}2\cdot0{,}6=0{,}72$, $w_2=0{,}04$: $[0{,}72;\,0{,}76)$.
2. Cắt $a_n$ còn $\lambda$ bit cho một số không lớn hơn $a_n$, có thể nằm dưới khoảng chuỗi; trung điểm cách hai đầu $w_n/2\ge2^{-\lambda}$, nên khoảng mã sau khi cắt vẫn nằm trong khoảng chuỗi.
:::

Với thông điệp dài, $a$ và $w$ cần số bit tăng tuyến tính theo $I(x)$: với mô hình của BILL GATES, mỗi ký hiệu xác suất $0{,}1$ thêm $\log_210\approx3{,}32$ bit, nên 20 ký hiệu như vậy đã vượt 64 bit của một thanh ghi.

<!-- note-topic-id: lec-10-topic-06 -->
## 5. Mã số học với thanh ghi hữu hạn

Bài toán của mục: mã hóa BILL GATES bằng hai thanh ghi năm chữ số, rồi 16 bit. Hai thanh ghi số nguyên $R$ bit đủ để chạy mã số học, vì các chữ số đầu của khoảng chuỗi dần cố định và phát ra sớm được.

### 5.1 Phát chữ số chung và tràn dưới

::: example Ví dụ 10.19 (Thanh ghi năm chữ số thập phân cho BILL GATES)
**Dữ kiện.** Hai thanh ghi năm chữ số `high` = 99999, `low` = 00000, mô hình của Ví dụ 10.16; $\texttt{range}=\texttt{high}-\texttt{low}+1$ (NG, tr. 101–102).

**Quy tắc.** Khi chữ số đầu của `high` và `low` bằng nhau, phát chữ số đó, dịch hai thanh ghi sang trái, đưa 9 vào cuối `high`, 0 vào cuối `low`.

| Ký hiệu | `high`, `low` sau thu hẹp | phát | sau dịch |
|---|---|---|---|
| B | 29999, 20000 | 2 | 99999, 00000 |
| I | 59999, 50000 | 5 | 99999, 00000 |
| L | 79999, 60000 | | |
| L | 75999, 72000 | 7 | 59999, 20000 |
| ␣ | 23999, 20000 | 2 | 39999, 00000 |
| G | 19999, 16000 | 1 | 99999, 60000 |
| A | 67999, 64000 | 6 | 79999, 40000 |
| T | 79999, 76000 | 7 | 99999, 60000 |
| E | 75999, 72000 | 7 | 59999, 20000 |
| S | 55999, 52000 | 5 | 59999, 20000 |

Cuối cùng phát hai chữ số đầu của `low`, 2 và 0: dòng $0{,}25721677520$, khớp $a_{10}$ của Ví dụ 10.16.
:::

Khoảng chỉ co lại, nên chữ số đầu chung của `high` và `low` không còn đổi. Quy tắc này có thể kẹt: với `high` = 40344, `low` = 39810, chữ số đầu là 4 và 3, và khoảng có thể co quanh $0{,}4$ tới khi không ký hiệu nào còn khoảng con; hiện tượng này gọi là **tràn dưới** (underflow).

Tràn dưới sắp xảy ra khi chữ số đầu của `high`, `low` là $d+1$, $d$ và chữ số thứ hai là 0, 9. Khi đó ta xóa chữ số thứ hai của hai thanh ghi và đếm số lần xóa: $40344\to43449$, $39810\to38100$; khi chữ số đầu được quyết định, các chữ số bị xóa được phát sau nó, 9 nếu chữ số đầu là 3, 0 nếu là 4. Trên hệ nhị phân, chúng là các **bit chờ** (pending bits).

::: definition Định nghĩa 10.36 (Thanh ghi và chuẩn hóa)
Cho $R\ge2$, $Q=2^{R-2}$; mô hình nguyên có số đếm $f_s\ge1$, **số đếm tích lũy** $G(s)=\sum_{s'<s}f_{s'}$ và $N=\sum_sf_s$.

- Hai **thanh ghi** (register) `low` $\le$ `high` trong $\{0,\ldots,2^R-1\}$ biểu diễn **khoảng thực** $[\texttt{low}/2^R;\,(\texttt{high}+1)/2^R)$; $\texttt{range}=\texttt{high}-\texttt{low}+1$; khởi tạo `low` $=0$, `high` $=2^R-1$.
- Ba trường hợp **chuẩn hóa** (renormalization): **nửa dưới** khi $\texttt{high}<2Q$, bit đầu là 0; **nửa trên** khi $\texttt{low}\ge2Q$, bit đầu là 1; **khoảng giữa** khi $Q\le\texttt{low}$ và $\texttt{high}<3Q$, bit đầu chưa biết nhưng hai bit đầu khác nhau.
- $m$ là số bit chờ; mỗi bit chờ được phát ngay sau bit đầu được quyết định, với giá trị ngược với bit đó.
:::

![Ba trục số từ 0 tới 1 cho ba trường hợp chuẩn hóa: nửa dưới, nửa trên, khoảng giữa, mỗi trục ghi bit phát ra và phép phóng to.](img/lec-10/note-ba-nhanh-chuan-hoa.svg)

Mỗi trường hợp phóng to khoảng gấp đôi quanh một điểm cố định: $\eta\mapsto2\eta$, $\eta\mapsto2\eta-1$, $\eta\mapsto2\eta-\tfrac12$.

### 5.2 Mã hóa và giải mã nguyên

::: algorithm Thuật toán 10.37 (Mã số học nguyên: mã hóa và giải mã)
**Đầu vào.** Bộ mã: thông điệp $x_1\cdots x_n$. Bộ giải mã: dòng bit do bộ mã phát. Hai phía: $f_s$, $G(s)$, $N$.

**Đầu ra.** Bộ mã: dòng bit. Bộ giải mã: $x_1\cdots x_n$.

**Giả thiết.** $f_s\ge1$ với mọi $s$ và $N\le Q$; tích $\texttt{range}\cdot N$ vừa một số nguyên $2R$ bit; hai phía dùng cùng $R$, cùng thứ tự ký hiệu và cùng cách dừng (Nhận xét 10.4, thành phần 4).

**Các bước.**

- THU-HẸP-NGUYÊN$(s)$:
  1. $\texttt{range}\gets\texttt{high}-\texttt{low}+1$.
  2. $\texttt{high}\gets\texttt{low}+\lfloor\texttt{range}\,(G(s)+f_s)/N\rfloor-1$.
  3. $\texttt{low}\gets\texttt{low}+\lfloor\texttt{range}\,G(s)/N\rfloor$.
- PHÁT-BIT$(b)$: phát $b$, rồi $m$ bit $1-b$; đặt $m\gets0$.
- CHUẨN-HÓA: lặp
  - *nửa dưới:* nếu $\texttt{high}<2Q$, PHÁT-BIT$(0)$;
  - *nửa trên:* nếu $\texttt{low}\ge2Q$, PHÁT-BIT$(1)$ và trừ $2Q$ khỏi hai thanh ghi;
  - *khoảng giữa:* nếu $Q\le\texttt{low}$ và $\texttt{high}<3Q$, $m\gets m+1$ và trừ $Q$ khỏi hai thanh ghi;
  - *dừng:* nếu không trường hợp nào đúng, dừng;
  - *nhân đôi:* sau mỗi trường hợp, $\texttt{low}\gets2\,\texttt{low}$, $\texttt{high}\gets2\,\texttt{high}+1$.
- KẾT-THÚC-DÒNG: $b\gets$ bit thứ hai của `low`; $m\gets m+1$; PHÁT-BIT$(b)$.
- MÃ-HÓA-NGUYÊN$(x)$:
  1. `low` $\gets0$, `high` $\gets2^R-1$, $m\gets0$.
  2. Với mỗi $t=1,\ldots,n$: THU-HẸP-NGUYÊN$(x_t)$, rồi CHUẨN-HÓA.
  3. KẾT-THÚC-DÒNG.
- TÌM-SỐ-ĐẾM: trả $\lfloor((\texttt{code}-\texttt{low}+1)N-1)/\texttt{range}\rfloor$.
- GIẢI-MÃ-NGUYÊN:
  1. `low`, `high` như bộ mã; nạp $R$ bit đầu của dòng vào thanh ghi `code`.
  2. Lặp:
     - *tìm số đếm:* $\texttt{count}\gets$ TÌM-SỐ-ĐẾM; chọn $s$ với $G(s)\le\texttt{count}<G(s)+f_s$; phát $s$;
     - *dừng:* theo cách dừng đã thống nhất;
     - *thu hẹp:* THU-HẸP-NGUYÊN$(s)$;
     - *chuẩn hóa:* CHUẨN-HÓA, nhưng thay PHÁT-BIT và bước đếm $m$ bằng: `code` chịu cùng phép trừ và nhân đôi như hai thanh ghi, rồi nhận thêm một bit đọc vào.

**Dừng.** Mỗi lượt của CHUẨN-HÓA nhân `range` lên 2, mà $\texttt{range}\le2^R$, nên vòng lặp dừng; khi dừng, $\texttt{low}<2Q\le\texttt{high}$ và ($\texttt{low}<Q$ hoặc $\texttt{high}\ge3Q$). Bộ giải mã dừng khi phát `EOS`, hoặc sau $n$ ký hiệu khi $n$ được truyền kèm.

**Trường hợp biên.** Khi dòng bit hết, bộ giải mã đọc bit 0.
:::

KẾT-THÚC-DÒNG chọn một điểm trong khoảng, và $m+1$ bit $1-b$ gồm $m$ bit chờ và bit thứ hai của điểm đó: nếu bit thứ hai của `low` là 0 thì $\texttt{low}<Q$ và điểm $\tfrac14$ (`01`) nằm trong khoảng; nếu là 1 thì $\texttt{high}\ge3Q$ và điểm $\tfrac12$ (`10`) nằm trong khoảng.

::: example Ví dụ 10.20 (Vết 16 bit cho cbb)
**Dữ kiện.** $R=16$, $Q=16\,384$; $f_{\mathrm a}=1$, $f_{\mathrm b}=2$, $f_{\mathrm c}=7$, $G=(0,1,3)$, $N=10$; thông điệp cbb, $n=3$ được truyền kèm. Khoảng chuỗi: c cho $[0{,}3;1)$, b cho $[0{,}37;\,0{,}51)$, b cho $[0{,}384;\,0{,}412)$.

**Vết.** Mỗi hàng ghi hai thanh ghi trước thao tác của hàng đó.

| Bước | `low` | `high` | thao tác | phát | $m$ |
|---|---|---|---|---|---|
| c: thu hẹp | `0100110011001100` ($19\,660$) | `1111111111111111` ($65\,535$) | dừng | | 0 |
| b: thu hẹp | `0101111010110111` ($24\,247$) | `1000001010001101` ($33\,421$) | khoảng giữa | | 1 |
| | `0011110101101110` | `1000010100011011` | dừng | | 1 |
| b: thu hẹp | `0100010010011001` ($17\,561$) | `0101001011101110` ($21\,230$) | nửa dưới | `01` | 0 |
| | `1000100100110010` | `1010010111011101` | nửa trên | `1` | 0 |
| | `0001001001100100` | `0100101110111011` | nửa dưới | `0` | 0 |
| | `0010010011001000` | `1001011101110111` | dừng | | 0 |

**KẾT-THÚC-DÒNG.** Bit thứ hai của `low` là 0, $m=0$: phát `0` rồi `1`.

**Kết quả.** Dòng `011001` biểu diễn $0{,}390625\in[0{,}384;\,0{,}412)$.
:::

Ở ký hiệu b thứ nhất, khoảng chứa $2Q=32\,768$ nhưng nằm trong $[Q;\,3Q)$, nên một bit vào hàng chờ; ký hiệu b thứ hai đưa khoảng vào nửa dưới, và bit `0` được phát cùng bit chờ `1`.

Bộ giải mã đọc dòng `011001`, đệm bit 0, `code` $=25\,600$. Ký hiệu đầu: $\texttt{count}=\lfloor(25\,601\cdot10-1)/65\,536\rfloor=3$, và $G(\mathrm c)=3\le3<10$ cho c. Sau THU-HẸP-NGUYÊN, `low` $=19\,660$, $\texttt{range}=45\,876$; $\texttt{count}=\lfloor(5\,941\cdot10-1)/45\,876\rfloor=1$ cho b.

```python fold
R = 16
Q = 2 ** (R - 2)

def thu_hep_nguyen(tt, G, f, N, s):
    """THU-HẸP-NGUYÊN: high tính trước, từ giá trị cũ của low."""
    rng = tt["high"] - tt["low"] + 1
    tt["high"] = tt["low"] + rng * (G[s] + f[s]) // N - 1
    tt["low"] = tt["low"] + rng * G[s] // N

def phat_bit(tt, b, ra):
    """PHÁT-BIT: phát b rồi m bit 1 - b; đặt m về 0."""
    ra.append(b)
    ra.extend([1 - b] * tt["m"])
    tt["m"] = 0

def chuan_hoa(tt, ra):
    """CHUẨN-HÓA: lặp ba trường hợp, sau mỗi trường hợp nhân đôi khoảng."""
    while True:
        if tt["high"] < 2 * Q:                          # nửa dưới
            phat_bit(tt, 0, ra)
        elif tt["low"] >= 2 * Q:                        # nửa trên
            phat_bit(tt, 1, ra)
            tt["low"] -= 2 * Q; tt["high"] -= 2 * Q
        elif tt["low"] >= Q and tt["high"] < 3 * Q:     # khoảng giữa
            tt["m"] += 1
            tt["low"] -= Q; tt["high"] -= Q
        else:
            return
        tt["low"] = 2 * tt["low"]
        tt["high"] = 2 * tt["high"] + 1
```

```python fold
def ket_thuc_dong(tt, ra):
    """KẾT-THÚC-DÒNG: phát bit thứ hai của low rồi m + 1 bit ngược với nó."""
    b = (tt["low"] >> (R - 2)) & 1
    tt["m"] += 1
    phat_bit(tt, b, ra)

def ma_hoa_nguyen(x, G, f, N):
    tt, ra = {"low": 0, "high": 2 ** R - 1, "m": 0}, []
    for s in x:
        thu_hep_nguyen(tt, G, f, N, s)                  # thu hẹp
        chuan_hoa(tt, ra)                               # chuẩn hóa
    ket_thuc_dong(tt, ra)
    return "".join(map(str, ra))

def tim_so_dem(code, low, high, N):
    """TÌM-SỐ-ĐẾM: count = floor(((code - low + 1) N - 1) / range)."""
    return ((code - low + 1) * N - 1) // (high - low + 1)

# ma_hoa_nguyen("cbb", {"a": 0, "b": 1, "c": 3}, {"a": 1, "b": 2, "c": 7}, 10) -> '011001'
```

```python fold
def giai_ma_nguyen(bit, G, f, N, n):
    """GIẢI-MÃ-NGUYÊN, dừng sau n ký hiệu; dòng bit được đệm bit 0."""
    dong = iter(bit)
    doc = lambda: int(next(dong, "0"))
    tt, x = {"low": 0, "high": 2 ** R - 1}, []
    code = 0
    for _ in range(R):
        code = 2 * code + doc()
    while len(x) < n:
        count = tim_so_dem(code, tt["low"], tt["high"], N)    # tìm số đếm
        s = next(s for s in G if G[s] <= count < G[s] + f[s])
        x.append(s)
        thu_hep_nguyen(tt, G, f, N, s)                        # thu hẹp
        while True:                                           # chuẩn hóa
            if tt["high"] < 2 * Q:
                tru = 0
            elif tt["low"] >= 2 * Q:
                tru = 2 * Q
            elif tt["low"] >= Q and tt["high"] < 3 * Q:
                tru = Q
            else:
                break
            tt["low"] = 2 * (tt["low"] - tru)
            tt["high"] = 2 * (tt["high"] - tru) + 1
            code = 2 * (code - tru) + doc()
    return "".join(x)

# giai_ma_nguyen("011001", {"a": 0, "b": 1, "c": 3}, {"a": 1, "b": 2, "c": 7}, 10, 3) -> 'cbb'
```

### 5.3 Tính đúng và chi phí

::: lemma Bổ đề 10.38 (Bit phát ra và bit chờ là đúng)
**Giả thiết.** Tại một thời điểm có $m=0$, khoảng thực của hai thanh ghi là $\mathcal I_0$. Sau đó thuật toán thực hiện các phép thu hẹp xen với đúng $m'$ lần khoảng giữa, rồi một lần nửa dưới hoặc nửa trên; $\mathcal I_1$ là khoảng thực ngay trước lần đó. Đặt $\psi(\eta)=2^{m'}(\eta-\tfrac12)+\tfrac12$.

**Kết luận.** $\psi^{-1}(\mathcal I_1)\subseteq\mathcal I_0$, và mọi điểm của $\psi^{-1}(\mathcal I_1)$ có khai triển nhị phân bắt đầu bằng $0\,1^{m'}$ (nửa dưới) hoặc $1\,0^{m'}$ (nửa trên), đúng các bit PHÁT-BIT phát ra.
:::

Ý tưởng chứng minh: $\psi$ là hợp của $m'$ phép khoảng giữa, nên $\psi^{-1}$ đưa khoảng hiện thời về thang của $\mathcal I_0$. Trên Ví dụ 10.20, $\psi^{-1}(\mathcal I_1)\approx[0{,}38398;\,0{,}41198)$ nằm trong khoảng mã $[0{,}25;\,0{,}5)$ của `01`.

::: lemma Bổ đề 10.39 (Khoảng con nguyên không rỗng)
**Giả thiết.** $f_s\ge1$ với mọi $s$ và $N\le Q$; `low`, `high` là trạng thái khởi tạo hoặc trạng thái khi CHUẨN-HÓA dừng.

**Kết luận.** $\texttt{range}\ge Q+2$, và với mọi $s$, THU-HẸP-NGUYÊN cho $\texttt{low}\le\texttt{high}$ với khoảng mới nằm trong khoảng cũ.
:::

::: proof
**Độ rộng.** Khởi tạo, $\texttt{range}=4Q$. Khi CHUẨN-HÓA dừng, $\texttt{low}<2Q\le\texttt{high}$; nếu $\texttt{low}\le Q-1$ thì $\texttt{range}\ge2Q-(Q-1)+1=Q+2$, nếu $\texttt{high}\ge3Q$ thì $\texttt{range}\ge3Q-(2Q-1)+1=Q+2$.

**Khoảng con khác rỗng.** Với $\alpha=\texttt{range}(G(s)+f_s)/N$, $\beta=\texttt{range}\,G(s)/N$, khoảng mới có $\texttt{high}-\texttt{low}=\lfloor\alpha\rfloor-\lfloor\beta\rfloor-1$, và
$$
\begin{aligned}
\lfloor\alpha\rfloor-\lfloor\beta\rfloor&\ge\lfloor\alpha-\beta\rfloor\\
&=\Bigl\lfloor\frac{\texttt{range}\,f_s}{N}\Bigr\rfloor\\
&\ge\Bigl\lfloor\frac{Q+2}{Q}\Bigr\rfloor=1.
\end{aligned}
$$

**Nằm trong khoảng cũ.** Ta có $\beta\ge0$, và $G(s)+f_s\le N$ cho $\lfloor\alpha\rfloor\le\texttt{range}$, nên `high` mới không vượt $\texttt{low}+\texttt{range}-1$, là `high` cũ. $\square$
:::

::: proposition Mệnh đề 10.40 (Bộ giải mã nguyên đồng bộ với bộ mã)
**Giả thiết.** Hai phía chạy Thuật toán 10.37 với cùng mô hình; $f_s\ge1$, $N\le Q$.

**Kết luận.** Trước mỗi ký hiệu, hai phía có cùng `low`, `high`, và bộ giải mã chọn đúng ký hiệu đã mã.
:::

Ý tưởng chứng minh: bộ giải mã thực hiện đúng các phép thu hẹp và chuẩn hóa của bộ mã trên cùng số nguyên, nên khi nó chọn đúng ký hiệu, hai phía có cùng `low`, `high` ở bước sau. Để nó chọn đúng, `code` phải nằm trong khoảng con của ký hiệu đang mã; điều này dùng Bổ đề 10.38 và tính đơn điệu của phép làm tròn trong công thức `count` (Witten, Neal và Cleary, 1987).

::: proposition Mệnh đề 10.41 (Chi phí và phần thừa do làm tròn)
**Giả thiết.** Như Thuật toán 10.37; phép toán trên số nguyên $2R$ bit tốn $O(1)$; $I(x)$ tính theo $p_s=f_s/N$.

**Kết luận.**

- (a) Bộ mã tốn $O(n+\lvert c(x)\rvert)$ thời gian và bộ nhớ $O(k)$; bộ giải mã thêm $O(\log k)$ mỗi ký hiệu để chọn $s$ bằng tìm nhị phân trên mảng $G$.
- (b) Với $\delta_s=-\log_2\bigl(1-N/(f_s(Q+2))\bigr)$, ta có $\lvert c(x)\rvert\le I(x)+\sum_t\delta_{x_t}+2$.
:::

::: proof
**Phần (a).** Mỗi ký hiệu tốn hai phép nhân và hai phép chia; mỗi lượt CHUẨN-HÓA đóng góp đúng một bit vào dòng ra, ngay hoặc trễ qua bit chờ.

**Một ký hiệu.** Gọi $r_{t-1}$ là `range` trước ký hiệu thứ $t$, $r'_t$ là `range` sau THU-HẸP-NGUYÊN, $b_t$ là số lượt CHUẨN-HÓA sau đó. Theo Bổ đề 10.39, $r_{t-1}\ge Q+2$. Từ $\lfloor\alpha\rfloor-\lfloor\beta\rfloor>\alpha-\beta-1$:
$$
\begin{aligned}
r'_t&>\frac{r_{t-1}f_{x_t}}{N}-1\\
&\ge\frac{r_{t-1}f_{x_t}}{N}\Bigl(1-\frac{N}{f_{x_t}(Q+2)}\Bigr).
\end{aligned}
$$
Mỗi lượt nhân `range` lên 2, nên $r_t=2^{b_t}r'_t$, và $b_t<\log_2r_t-\log_2r_{t-1}-\log_2p_{x_t}+\delta_{x_t}$.

**Cộng lại.** Tổng theo $t$ cho $\sum_tb_t<I(x)+\sum_t\delta_{x_t}+\log_2r_n-\log_2r_0$, với $r_0=2^R\ge r_n$. KẾT-THÚC-DÒNG phát $m+2$ bit, trong đó $m$ bit chờ đã tính trong $\sum_tb_t$. $\square$
:::

Cận $\sum_t\delta_{x_t}$ tăng tuyến tính theo $n$. Với $R=16$, $N=Q$, hai ký hiệu a, z với $G(\mathrm a)=0$, $f_{\mathrm a}=3$, $f_{\mathrm z}=Q-3$, và $1\,000$ chữ a: $I(x)\approx12\,415$, $\delta_{\mathrm a}\approx0{,}585$, cận là $13\,002$ bit, còn dòng ra dài $12\,501$ bit.

::: remark Nhận xét 10.42 (Trong thực hành: mã số học nguyên trong LZMA và AV1)
Mã khoảng (range coding) của LZMA và LZMA2 (định dạng xz) là mã số học nguyên với `Range`, `Code` 32 bit không dấu, chuẩn hóa theo byte khi `Range` nhỏ hơn $2^{24}$, xác suất mỗi bit lưu bằng 11 bit. AV1 giữ khoảng trong `SymbolRange` 16 bit, cập nhật xác suất tích lũy sau mỗi ký hiệu khi `disable_cdf_update` bằng 0. Hai phía phải làm tròn giống hệt nhau, như ở Thuật toán 10.37.
:::

::: exercise Bài tập 10.7 (Bảng số đếm tích lũy)
Mô hình nguyên có số đếm A: 5, B: 2, C: 3, D: 3, E: 8 (NG, tr. 107). Lập bảng $G(s)$ và $N$, kiểm $N\le Q$ với $R=16$. Ở trạng thái khởi tạo, tìm ký hiệu bằng TÌM-SỐ-ĐẾM khi `code` $=24\,576$ và khi `code` $=40\,960$ (NG, tr. 113–114).
:::

::: hint
$\texttt{range}=65\,536$ ở trạng thái khởi tạo.
:::

::: solution
$G(\mathrm A)=0$, $G(\mathrm B)=5$, $G(\mathrm C)=7$, $G(\mathrm D)=10$, $G(\mathrm E)=13$, $N=21\le Q=16\,384$.

`code` $=24\,576$: $\lfloor(24\,577\cdot21-1)/65\,536\rfloor=\lfloor516\,116/65\,536\rfloor=7$, và $7\le7<10$ cho C. `code` $=40\,960$: $\lfloor(40\,961\cdot21-1)/65\,536\rfloor=\lfloor860\,180/65\,536\rfloor=13$ cho E.

:::

**Câu hỏi tự kiểm tra.**

1. Với $R=16$, trạng thái `low` $=20\,000$, `high` $=45\,000$ rơi vào trường hợp chuẩn hóa nào?
2. Vì sao Bổ đề 10.39 cần $N\le Q$ chứ không chỉ $N\le2^R$?

::: solution Lời giải câu hỏi tự kiểm tra
1. $\texttt{high}=45\,000\ge2Q=32\,768$ nên không là nửa dưới; $\texttt{low}<2Q$ nên không là nửa trên; $Q=16\,384\le20\,000$ và $45\,000<3Q=49\,152$, nên là khoảng giữa.
2. Sau chuẩn hóa, `range` chỉ được bảo đảm ít nhất $Q+2$; một ký hiệu có $f_s=1$ nhận $\lfloor\texttt{range}/N\rfloor$ đơn vị, bằng 0 khi $N>\texttt{range}$, chẳng hạn $\texttt{range}=16\,386$ và $N=20\,000$.
:::

Mọi bộ mã của chương chỉ đạt gần $I(x)$ của mô hình nó nhận. Với thông điệp ab lặp 500 lần, mô hình bậc 0 có $p_{\mathrm a}=p_{\mathrm b}=\tfrac12$ cho $I(x)=1\,000$ bit, còn mô hình bậc 1 gán xác suất $0{,}99$ cho b sau a và cho a sau b, nên $I(x)\approx1+999\cdot0{,}0145\approx15{,}5$ bit.

<!-- note-topic-id: lec-10-topic-07 -->
<!-- note-collapsed -->
## Đọc thêm: ngưỡng Fibonacci, chứng minh bit chờ và các mở rộng

### Độ dài từ mã của cây Huffman thích nghi

Đặt $\mathrm{fib}(0)=\mathrm{fib}(1)=1$, $\mathrm{fib}(i)=\mathrm{fib}(i-1)+\mathrm{fib}(i-2)$. Khi phá hòa ưu tiên nút vừa tạo, sáu lá $1,1,1,2,3,5$ cho cây Huffman lệch với các nút trong $2,3,5,8,13$ và từ mã dài nhất 5 bit, gốc $13=\mathrm{fib}(6)$ (NG, tr. 74–75).

::: remark Nhận xét 10.43 (Ngưỡng Fibonacci và $W_{\max}$)
Nếu mọi lá nặng ít nhất 1 và cây Huffman có một từ mã dài $\ell$ bit, gốc nặng ít nhất $\mathrm{fib}(\ell+1)$ (NG, tr. 74–75). Ngưỡng $W_{\max}=32\,768$ nằm giữa $\mathrm{fib}(22)=28\,657$ và $\mathrm{fib}(23)=46\,368$, nên từ mã dài tới 21 bit, vừa một số nguyên 32 bit không dấu.
:::

### Chứng minh Bổ đề 10.38

::: proof
**Thu hẹp và khoảng giữa.** Phép thu hẹp cho khoảng con của khoảng hiện thời, vì $0\le G(s)$ và $G(s)+f_s\le N$. Phép khoảng giữa $\eta\mapsto2\eta-\tfrac12$ giữ $\tfrac12$ và nhân khoảng cách tới $\tfrac12$ lên 2, nên hợp của $j$ phép như vậy là $\psi_j(\eta)=2^j(\eta-\tfrac12)+\tfrac12$, một ánh xạ tăng. Quy nạp theo số thao tác: sau $j$ phép khoảng giữa và các phép thu hẹp xen giữa, khoảng hiện thời là $\psi_j(\mathcal I)$ với $\mathcal I\subseteq\mathcal I_0$, vì một phép lấy khoảng con trên thang hiện thời ứng qua $\psi_j^{-1}$ với một phép lấy khoảng con trên thang của $\mathcal I_0$. Với $j=m'$, $\psi^{-1}(\mathcal I_1)=\mathcal I\subseteq\mathcal I_0$.

**Nửa dưới.** $\mathcal I_1\subseteq[0;\tfrac12)$, nên với $\eta\in\psi^{-1}(\mathcal I_1)$, $0\le\psi(\eta)<\tfrac12$ cho $\tfrac12-2^{-(m'+1)}\le\eta<\tfrac12$. Đoạn này là khoảng mã của $0\,1^{m'}$, vì $z(0\,1^{m'})=\sum_{i=2}^{m'+1}2^{-i}=\tfrac12-2^{-(m'+1)}$ và độ rộng là $2^{-(m'+1)}$.

**Nửa trên.** $\mathcal I_1\subseteq[\tfrac12;1)$ cho $\tfrac12\le\eta<\tfrac12+2^{-(m'+1)}$, khoảng mã của $1\,0^{m'}$.

**Các bit phát.** PHÁT-BIT phát $0\,1^{m'}$ ở nửa dưới, $1\,0^{m'}$ ở nửa trên. Sau phép phóng to cuối, khoảng mới là ảnh của $\psi^{-1}(\mathcal I_1)$ qua phép bỏ $m'+1$ bit đầu và $m$ trở về 0, nên lập luận lặp lại cho các bit tiếp theo. $\square$
:::

### Giới hạn độ dài từ mã và các họ mã khác

::: remark Nhận xét 10.44 (Giới hạn độ dài, McMillan, ANS)
- Định dạng thật đặt trần cho độ dài từ mã: DEFLATE ghi độ dài bằng các giá trị 0–15 (RFC 1951, §3.2.7), Zstandard giới hạn ở 11 bit (RFC 8878, §4.2.1). Khi cây của Thuật toán 10.14 sâu hơn trần, định dạng dựng một mã tiền tố khác thỏa trần, bằng một thuật toán riêng.
- Bất đẳng thức McMillan: mọi mã giải mã duy nhất có $K\le1$ (EE398A, bài 1, trang chiếu 13).
- Zstandard mã các ký tự nguyên văn (literal) bằng mã Huffman, còn các mã độ dài và khoảng cách bằng FSE (Finite State Entropy), một mã thuộc họ ANS (asymmetric numeral systems) với trạng thái là một số nguyên thay cho một khoảng (RFC 8878, §4).
:::

<!-- note-topic-id: lec-10-topic-08 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 10.1 (Nguồn nhị phân lệch)
**Bài toán.** Một dòng điểm ảnh của ảnh hai màu gồm $100\,000$ số 0 rồi `EOS`, với mô hình tĩnh số đếm $16\,382$ cho 0 và 1 cho `EOS` (NG, tr. 104).

**Mô hình và giả thiết.** Mô hình tĩnh, các ký hiệu độc lập; hai phía dùng chung mô hình này.

**Áp dụng và chi phí.** Lượng tin là $100\,000\log_2(16\,383/16\,382)+\log_2 16\,383\approx8{,}81+14{,}00=22{,}81$ bit; theo CHỌN-ĐIỂM, mã số học với số thực dùng $\lambda=\lceil22{,}81\rceil+1=24$ bit (Định lý 10.34(c)). Mọi mã ký hiệu cần ít nhất 1 bit mỗi ký hiệu, tức ít nhất $100\,001$ bit.

**Giới hạn.** Thuật toán 10.37 cần $N=16\,383\le Q$ (Bổ đề 10.39), đúng với $R=16$; mô hình lệch hơn cần $R$ lớn hơn.
:::

::: application Tình huống 10.2 (Giá trị ngẫu nhiên trong trường tiêu đề HTTP của HPACK)
**Bài toán.** HPACK mã chuỗi trong các trường tiêu đề HTTP (header field) của HTTP/2 bằng một mã Huffman cố định 257 từ mã (RFC 7541, Phụ lục B). Giá trị của một trường tiêu đề là chuỗi byte ngẫu nhiên.

**Mô hình và giả thiết.** Định lý 10.18 bảo đảm tối ưu cho số đếm dùng để dựng mã; chuỗi byte phân phối đều vi phạm giả thiết đó.

**Áp dụng và chi phí.** Theo bảng của Phụ lục B, các byte 128–255 có từ mã dài 19–28 bit, trung bình $23{,}52$ bit; trên 256 byte đều nhau, trung bình $18{,}20$ bit mỗi byte, hơn 8 bit của byte thô.

**Giới hạn.** Theo Mệnh đề 10.2, không mã nào rút ngắn mọi chuỗi; HPACK đặt một bit H trước mỗi chuỗi để bên gửi chọn gửi chuỗi đã mã hay chuỗi thô (RFC 7541, §5.2).
:::

::: application Tình huống 10.3 (Bộ giải mã thích nghi thiếu phép đổi)
**Bài toán.** Bộ giải mã được cài CẬP-NHẬT-CÂY không gọi ĐỔI-NÚT; bộ mã chạy đúng. Hai phía bắt đầu từ cây của Ví dụ 10.11, thông điệp bắt đầu bằng AAA.

**Mô hình và giả thiết.** Mệnh đề 10.27 cần hai phía chạy cùng thủ tục cập nhật: giả thiết này bị vi phạm.

**Áp dụng và chi phí.** Hai chữ A đầu được giải đúng, vì lần tăng thứ nhất không cần đổi nút. Ở lần tăng thứ hai, bộ mã đổi A với D (Ví dụ 10.12), nên A ở #4 có từ mã `100`; bộ giải mã giữ D ở #4 và đọc chữ A thứ ba thành D. Từ đó hai cây khác nhau, và các ký hiệu sau đó có thể bị đọc sai.

**Giới hạn.** Không bit nào bị lỗi trên kênh; lỗi nằm ở thủ tục, và chỉ lộ ra khi giải nén lại rồi so với bản gốc.
:::

<!-- note-topic-id: lec-10-topic-09 -->
## Tóm tắt chương

- Không bộ nén nào rút ngắn mọi chuỗi $n$ bit (Mệnh đề 10.2); một bộ nén gồm mô hình xác suất và bộ mã, hai phía dùng chung bốn thành phần (Định nghĩa 10.3, Nhận xét 10.4).
- Có mã tiền tố với bộ độ dài $(\ell_s)$ đúng khi $K=\sum_s2^{-\ell_s}\le1$; DỰNG-MÃ dựng mã đó chỉ từ độ dài (Định lý 10.11).
- Mọi mã tiền tố tốn ít nhất $I(x)$ bit; độ dài Shannon tốn dưới $I(x)+n$ (Định lý 10.12, 10.13).
- Thuật toán Huffman ghép hai nút nhẹ nhất bằng cấu trúc heap, tốn $O(k\log k)$, và cho mã tiền tố tối ưu với $H\le\bar\ell<H+1$ (Định lý 10.18, Hệ quả 10.19, Mệnh đề 10.20).
- Huffman thích nghi giữ tính chất anh em bằng phép tăng–đổi (Định lý 10.22, 10.25), một lượt, không đầu mục, đúng khi hai phía cập nhật giống nhau (Mệnh đề 10.27).
- Mã số học gán cho thông điệp một khoảng có độ rộng bằng xác suất của nó và phát dưới $I(x)+2$ bit (Mệnh đề 10.31, Định lý 10.34).
- Với thanh ghi $R$ bit, các bit phát ra và bit chờ là đúng, mọi ký hiệu có khoảng con khác rỗng khi $f_s\ge1$, $N\le2^{R-2}$, và dòng ra không quá $I(x)+\sum_t\delta_{x_t}+2$ bit (Bổ đề 10.38, 10.39, Mệnh đề 10.41).
- Trên A–E: ASCII 312, mã 3 bit 117, độ dài Shannon 102, Shannon–Fano 89, Huffman 87 bit, $I(x)\approx85{,}25$ (Ví dụ 10.1, 10.4, 10.7, 10.8).

**Câu hỏi ôn cuối chương.**

1. Mô hình gán $p=(0{,}5;\,0{,}25;\,0{,}25)$ cho a, b, c. Tính $H(P)$, mã Huffman và độ dài trung bình của nó.
2. Với $p(\mathrm a)=0{,}95$, $p(\mathrm b)=0{,}05$ và thông điệp 20 chữ a, so số bit của mã Huffman với $I(x)$.
3. Vì sao mã số học nguyên cần $N\le2^{R-2}$?
4. Vì sao Huffman thích nghi cần ngưỡng $W_{\max}$?

::: solution Lời giải câu hỏi ôn cuối chương
1. $H=0{,}5\cdot1+2\cdot0{,}25\cdot2=1{,}5$ bit. Huffman ghép b, c rồi ghép với a: a = `0`, b = `10`, c = `11`; $\bar\ell=1{,}5=H$, vì mọi xác suất là lũy thừa của $\tfrac12$.
2. Huffman dùng 1 bit mỗi ký hiệu: 20 bit. $I(x)=20\cdot(-\log_20{,}95)\approx20\cdot0{,}074=1{,}48$ bit.
3. Sau chuẩn hóa, $\texttt{range}\ge Q+2$ với $Q=2^{R-2}$; khi $N\le Q$, mỗi ký hiệu có $f_s\ge1$ nhận ít nhất một đơn vị, nên khoảng con của nó khác rỗng (Bổ đề 10.39).
4. Trọng số chỉ tăng; phép co khi gốc đạt $W_{\max}$ giữ gốc không quá $W_{\max}$, nên mọi trọng số vừa biến nguyên của cài đặt (Mục 3.3).
:::

## Bài tập củng cố

Các bài tập củng cố của chương nằm trong [tệp bài tập Bài 10](material-viewer.html?doc=materials/lec-10/exercises.md&deck=lecture-10-nen-du-lieu-khong-mat-thong-tin.html), cùng gợi ý và lời giải.

## Hướng dẫn đọc thêm và tài liệu tham khảo

- Nelson, M. và Gailly, J.-L. (1996). *The Data Compression Book*, ấn bản 2, M&T Books (NG; số trang theo tệp PDF). Chương 2–3 (Mục 1, Mục 2), Chương 4 (Mục 3), Chương 5 (Mục 4, Mục 5).
- Blelloch, G. CMU 15-499, *Algorithms in the Real World: Data Compression*, phần 1–2, trang chiếu 20–56; Assignment 1a, bài 3: Ví dụ 10.20.
- Girod, B. Stanford EE398A, *Entropy and Lossless Coding*, trang chiếu 3–23 (bài 1); *Arithmetic Coding*, trang chiếu 2–16 (bài 3): Mục 2, Mục 4, Mục 5.
- Witten, I. H., Neal, R. M. và Cleary, J. G. (1987). Arithmetic Coding for Data Compression. *Communications of the ACM* 30(6), 520–540: Mệnh đề 10.40.
- Knuth, D. E. (1985). Dynamic Huffman Coding. *Journal of Algorithms* 6(2), 163–180: con trỏ tới cuối mỗi khối, Mệnh đề 10.28.
- Tài liệu chính thức (đọc ngày 2026-12-23):
  - [RFC 1951, DEFLATE](https://www.rfc-editor.org/rfc/rfc1951), §3.2.1, §3.2.2, §3.2.5–3.2.7;
  - [RFC 7541, HPACK](https://www.rfc-editor.org/rfc/rfc7541), §5.2, Phụ lục B;
  - [RFC 8878, Zstandard](https://www.rfc-editor.org/rfc/rfc8878), §4, §4.2.1;
  - Pavlov, I. [LZMA specification](https://www.7-zip.org/sdk.html) (trong LZMA SDK), phần "Range Decoder";
  - [AV1 Bitstream and Decoding Process Specification](https://aomediacodec.github.io/av1-spec/), mục "Symbol decoder";
  - trang hướng dẫn `compact(1)` của 4.2BSD và `pack(1)` của illumos.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. Chương 6 (cấu trúc heap), §15.3 (mã Huffman).

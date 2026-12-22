# Bài tập Bài 07 — Chỉ mục hàng xóm gần đúng

Các bài tập củng cố 07.12–07.19 dưới đây có gợi ý và lời giải. Bài tập 07.12–07.16 lấy từ học phần Princeton COS 597A *Vector Search*: bài giảng 8 *Quantization* (viết tắt P8) và sổ thực hành `class-08-runbook-for-students.ipynb` đi kèm (gọi tắt là sổ; ô đánh số từ 0, kể cả ô chữ). Ba nhiệm vụ 07.17–07.19 ở mục Thực hành chạy gói mã `materials/lec-07/code/` trên dữ kiện của P8, của sổ và của ghi chú. Mọi số hiệu Định nghĩa, Mệnh đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 07.k là của [ghi chú Bài 07](material-viewer.html?doc=materials/lec-07/lecture-note.md&deck=lecture-07-chi-muc-hang-xom-gan-dung.html), nơi Bài tập 07.1–07.11 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 07.14 dùng lượng tử hóa tích của Bài tập 07.12; Bài tập 07.17 dùng kết quả của Bài tập 07.13 (c); Bài tập 07.19 lặp vòng $\mathit{nprobe}$ của Bài tập 07.16 trên mười sáu điểm của Ví dụ 07.19. Các câu tính được của Bài tập 07.12–07.16 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 07](lecture-07-chi-muc-hang-xom-gan-dung.html); các câu ghi "(làm ở nhà)" cần chạy sổ và làm ở nhà. Bài tập 07.12–07.16 xếp theo ba mức; 07.17–07.19 ở mục Thực hành.

Các câu làm ở nhà chạy sổ với Python, NumPy, Matplotlib và Faiss bản CPU. Ô 1 đặt 32 luồng theo máy của tác giả sổ; đặt lại theo máy đang dùng, và ghi phiên bản Faiss, số luồng, phần cứng cùng kết quả, vì thời gian đo phụ thuộc chúng. Trước mỗi câu, chạy các ô 0–4, 17 và 21. Sai số bình phương trung bình (mean squared error, MSE) là trung bình của $\lVert y-\hat y\rVert^2$ trên các véc-tơ được mã hóa, như đại lượng mà k-means cực tiểu ở Nhận xét 07.22. MSE, thời gian và `nok` là số đo của máy chạy; lời giải các câu làm ở nhà nêu cách đọc kết quả và điều kiểm được.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Phát biểu hai bài toán hàng xóm gần đúng và tính độ thu hồi tại $K$ (Mục 1) | 07.1, 07.2 | 07.16, 07.19 |
| 2. Chạy tay tìm kiếm chùm (beam search) trên đồ thị lân cận và chứng minh điều nó bảo đảm (Mục 2) | 07.3, 07.4 | — |
| 3. Chạy truy vấn và phép chèn trên đồ thị phân tầng (HNSW), tính phân phối tầng và bộ nhớ (Mục 3) | 07.5, 07.6 | — |
| 4. Mã hóa véc-tơ bằng lượng tử hóa tích (product quantization, PQ) và chấm mã bằng bảng tra (Mục 4) | 07.7, 07.8 | 07.12, 07.14, 07.15, 07.18 |
| 5. Chạy truy vấn tệp đảo (inverted file, IVF) trên phần dư và ước lượng chi phí theo số danh sách mở (Mục 5) | 07.9, 07.10 | 07.13, 07.16, 07.17, 07.19 |
| 6. Chọn chỉ mục cho một ngân sách thời gian và bộ nhớ (Mục 6) | 07.11 | 07.13, 07.15, 07.16, 07.17 |

## Mức nhận biết

::: exercise Bài tập 07.12 (Cỡ mã PQ trên dữ liệu tổng hợp; sổ, ô 82–95; ô 6–9)
Ô 2 tạo dữ liệu tổng hợp $D=64$ chiều: `xt` gồm $10^6$ véc-tơ huấn luyện, kho `xb` gồm $N=10^4$ véc-tơ, `xq` gồm 100 truy vấn. Ô 83 tạo lượng tử hóa tích `pq = faiss.ProductQuantizer(d, 4, 8)`, tức $m=4$ đoạn, 8 bit mỗi chỉ số, $k^*=256$; ô 85 học nó trên `xt`; ô 86 tính mã của kho `xb_codes = pq.compute_codes(xb)`; ô 87 giải mã; ô 88 in MSE trên kho. Ô 92 lấy các bộ mã con `pq_centroids`, với bố cục (số đoạn, số tâm mỗi đoạn, số chiều mỗi đoạn) theo ô 94. Ô 89 ghi rằng MSE này tốt hơn MSE của lượng tử hóa véc-tơ (vector quantization, VQ) 4096 tâm, mã 12 bit, học bằng k-means ở ô 6–9.

- (a) Dự đoán `pq.code_size` (byte, ô 84), `pq_centroids.shape` (ô 93) và `xb_codes.shape` (ô 86).
- (b) So sánh độ dài mã, số điểm tái dựng khác nhau và số thực trong bộ mã của lượng tử hóa tích này và của lượng tử hóa véc-tơ 4096 tâm, theo Định nghĩa 07.21 và Mệnh đề 07.24.
- (c) (Làm ở nhà) Chạy ô 83–95 và đối chiếu với Câu (a); ghi MSE của ô 88 và của ô 9, rồi đối chiếu với nhận định của ô 89.
:::

::: hint
Theo Mệnh đề 07.24 (b), mã dài $m\lceil\log_2k^*\rceil$ bit.
:::

::: solution
**Câu (a).** `code_size` $=4\cdot8/8=4$ byte; `pq_centroids.shape` $=(m,k^*,D/m)=(4,256,16)$; `xb_codes.shape` $=(N,\texttt{code\_size})=(10\,000,4)$, với phần tử `xb_codes[i, j]` là chỉ số tâm con của đoạn thứ $j+1$ của véc-tơ $i$.

**Câu (b).** Lượng tử hóa tích $4\times8$: mã 32 bit, $256^4=2^{32}$ điểm tái dựng (Mệnh đề 07.24 (a)), bộ mã con $k^*D=256\cdot64=16\,384$ số (Mệnh đề 07.24 (b)). Lượng tử hóa véc-tơ 4096 tâm: mã $\log_24096=12$ bit, $4096$ điểm tái dựng, bộ mã $4096\cdot64=262\,144$ số (Định nghĩa 07.21). Lượng tử hóa tích dùng mã dài gần gấp ba, có nhiều điểm tái dựng hơn $2^{20}$ lần với bộ mã nhỏ hơn 16 lần. Hai cách không cùng độ dài mã, nên phép so không cho biết cách nào tốt hơn ở cùng số bit.

**Câu (c).** Ô 84, 86, 93 phải in đúng ba giá trị của Câu (a). Ô 88 in trung bình của $\lVert y-\hat y\rVert^2$ trên $10^4$ véc-tơ của kho; ô 9 in MSE của k-means trên tập huấn luyện. Hai tập khác nhau nhưng cùng phân phối, nên hai số so được với nhau; nhận định của ô 89 đúng trên máy chạy khi số của ô 88 nhỏ hơn số của ô 9. Với $2^{32}$ điểm tái dựng so với 4096, điểm tái dựng gần nhất của một véc-tơ có thể gần nó hơn, phù hợp nhận định đó.

**Kiểm tra lại.** Theo khối Chi phí của Thuật toán 07.27, kho mã chiếm $N\,m\lceil\log_2k^*\rceil/8=10^4\cdot4\cdot8/8=40\,000$ byte, bằng `code_size` nhân $N$. Ở Câu (b), $2^{32}/2^{12}=2^{20}$ và $16\,384\cdot16=262\,144$.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 07.13 (Số tâm thô tối ưu khi cố định $\mathit{nprobe}$; P8, tr.22; sổ, ô 49–50)
Theo P8 (tr.22), với tệp đảo $k_c$ tâm thô trên kho $N$ véc-tơ, bước lượng tử hóa thô tốn $k_c$ phép tính khoảng cách, và khi các danh sách cân bằng, bước quét tốn $\mathit{nprobe}\cdot N/k_c$ phép tính khoảng cách (P8 viết $k$, $n$ cho $k_c$, $N$). Mô hình này đếm mỗi điểm được quét là một khoảng cách, như Tình huống 07.2, và bỏ chi phí lập bảng của Mệnh đề 07.33 (b). P8 đặt bài tập: tìm $k_c$ tối ưu như một hàm của $N$ khi cố định $\mathit{nprobe}$. Ô 50 vẽ tổng chi phí

$$
F(k_c)=k_c+\frac{\mathit{nprobe}\cdot N}{k_c}
$$

với $\mathit{nprobe}=15$, $k_c\in\{64,256,1024,4096\}$ và $N=2^{10},2^{11},\ldots,2^{24}$.

- (a) Với $\mathit{nprobe}$ và $N$ cố định, coi $k_c$ là số thực dương; tìm $k_c^{\mathrm{opt}}$ làm $F$ nhỏ nhất và giá trị $F(k_c^{\mathrm{opt}})$.
- (b) Với $\mathit{nprobe}=15$ và $N=2^{20}$, tính $k_c^{\mathrm{opt}}$, $F(k_c^{\mathrm{opt}})$ và $F$ tại bốn giá trị $k_c$ của ô 50; xác định giá trị tốt nhất trong bốn giá trị đó.
- (c) Với hai giá trị liền nhau $k_c$ và $4k_c$ của ô 50, tìm $N$ tại đó hai chi phí bằng nhau, rồi xác định khoảng số nguyên $N$ mà mỗi giá trị là tốt nhất trong bốn giá trị.
:::

::: hint
Đặt $\lambda=\mathit{nprobe}\cdot N$ và áp bất đẳng thức giữa trung bình cộng và trung bình nhân cho hai số hạng của $F$.
:::

::: solution
**Câu (a).** Với mọi $k_c>0$, $k_c+\lambda/k_c-2\sqrt\lambda=(\sqrt{k_c}-\sqrt{\lambda/k_c})^2\ge0$, dấu bằng khi và chỉ khi $k_c=\lambda/k_c$. Do đó

$$
\begin{aligned}
k_c^{\mathrm{opt}}&=\sqrt{\mathit{nprobe}\cdot N},\\
F(k_c^{\mathrm{opt}})&=2\sqrt{\mathit{nprobe}\cdot N}.
\end{aligned}
$$

Tại $k_c^{\mathrm{opt}}$, chi phí lượng tử hóa thô bằng chi phí quét.

**Câu (b).** $k_c^{\mathrm{opt}}=\sqrt{15\cdot2^{20}}=1024\sqrt{15}\approx3\,965{,}9$ và $F(k_c^{\mathrm{opt}})\approx7\,931{,}9$. Tại bốn giá trị của ô 50:

| $k_c$ | $15\cdot2^{20}/k_c$ | $F(k_c)$ |
|---|---|---|
| 64 | $245\,760$ | $245\,824$ |
| 256 | $61\,440$ | $61\,696$ |
| 1024 | $15\,360$ | $16\,384$ |
| 4096 | $3\,840$ | $7\,936$ |

Giá trị tốt nhất là $k_c=4096$, gần $k_c^{\mathrm{opt}}$ nhất.

**Câu (c).** $F(4k_c)-F(k_c)=3k_c-\frac{3\lambda}{4k_c}$, nên $F(4k_c)<F(k_c)$ khi và chỉ khi $\lambda>4k_c^2$, tức $N>4k_c^2/15$. Ba ranh giới là $1\,092{,}3$ (giữa 64 và 256), $17\,476{,}3$ (giữa 256 và 1024), $279\,620{,}3$ (giữa 1024 và 4096); chúng tăng dần, nên với mỗi $N$, giá trị tốt nhất là giá trị mà $N$ đã vượt mọi ranh giới phía dưới và chưa tới ranh giới phía trên. Với $N$ nguyên: $k_c=64$ tốt nhất khi $N\le1\,092$; $k_c=256$ khi $1\,093\le N\le17\,476$; $k_c=1024$ khi $17\,477\le N\le279\,620$; $k_c=4096$ khi $N\ge279\,621$.

**Kiểm tra lại.** Tại $N=1\,092$: $F(64)=64+15\cdot1\,092/64\approx319{,}94$ và $F(256)=256+15\cdot1\,092/256\approx319{,}98$, nên 64 còn tốt hơn; $N=2^{20}\approx1{,}05\cdot10^6\ge279\,621$, khớp Câu (b). Với dữ kiện của Tình huống 07.2 ($N=10^4$, $\mathit{nprobe}=13$), $k_c^{\mathrm{opt}}=\sqrt{1{,}3\cdot10^5}\approx361$, nhỏ hơn nhiều $k_c=4096$ của sổ.
:::

::: exercise Bài tập 07.14 (Tái dựng véc-tơ thứ 123 từ mã PQ; sổ, ô 83–97, nhiệm vụ ở ô 96)
Lượng tử hóa tích của Bài tập 07.12 có $D=64$, $m=4$, $k^*=256$ (ô 83). Ô 86 tính mã `xb_codes` của kho; ô 87 giải mã `pq_reconstruction = pq.decode(xb_codes)`; ô 92 lấy các bộ mã con `pq_centroids` với bố cục $(4,256,16)$. Ô 96 để trống vế phải:

```python
# reconstruct vector no 123 -- TODO implement the re-construction!
xb123_recons =
```

và ô 97 kiểm `np.all(pq_reconstruction[123] == xb123_recons)`.

- (a) Viết vế phải của ô 96 theo Định nghĩa 07.23, không gọi `decode`.
- (b) Giải thích vì sao ô 97 in `True` với phép so bằng nhau chính xác.
- (c) (Làm ở nhà) Chạy ô 83–97 với vế phải của Câu (a).
:::

::: hint
Phần tử `xb_codes[123, j]` là chỉ số tâm con của đoạn thứ $j+1$ trong mã của véc-tơ 123 (biến `j` của mã đếm từ 0).
:::

::: solution
**Câu (a).** `xb123_recons = np.hstack([pq_centroids[j, xb_codes[123, j]] for j in range(pq.M)])`. Với mỗi `j`, biểu thức lấy tâm con có chỉ số `xb_codes[123, j]` trong bộ mã con của đoạn thứ $j+1$, rồi ghép bốn tâm con theo thứ tự đoạn, đúng $\hat y=(c_{1,i_1}\,|\,\cdots\,|\,c_{4,i_4})$ của Định nghĩa 07.23; `np.concatenate` cho cùng kết quả.

**Câu (b).** Theo Định nghĩa 07.23, điểm tái dựng của lượng tử hóa tích là phép ghép các tâm con, nên `decode` chép nguyên các số thực của tâm con, không qua phép tính nào. Hai mảng gồm cùng các số thực ở cùng vị trí, nên phép so bằng nhau chính xác đúng ở mọi tọa độ.

**Câu (c).** Ô 97 in `True`. Khi ô in `False`, `np.abs(pq_reconstruction[123] - xb123_recons).max()` cho sai lệch lớn nhất: ghép đúng cho 0; ghép sai thứ tự đoạn hay lấy sai chỉ số làm lệch cả một khối 16 tọa độ.

**Kiểm tra lại.** Kết quả có $4\cdot16=64$ tọa độ, bằng $D$. Cùng biểu thức áp cho mã $(0,1)$ của Ví dụ 07.14, với $\mathcal C_1=\{(0;2),(2;0)\}$ và $\mathcal C_2=\{(0;0),(3;0)\}$, cho $(0;2\,|\,3;0)$, đúng $\hat x$ của ví dụ đó.
:::

## Mức vận dụng

::: exercise Bài tập 07.15 (Ba cấu hình cùng ngân sách 6 byte; sổ, ô 98–99; P8, tr.32–33)
Trên dữ liệu tổng hợp của ô 2 ($D=64$, tập huấn luyện `xt` $10^6$ véc-tơ, kho `xb` $10^4$ véc-tơ), ô 99 giữ ngân sách 6 byte, tức 48 bit, mỗi véc-tơ và thử $m\in\{4,8,16\}$ với `nbits` $=48/m$. Với mỗi cấu hình, ô in `dsub`, `ksub`, `code_size`, học bộ mã trên `xt`, đo thời gian mã hóa cộng giải mã `xb`, rồi in MSE. P8 (tr.33) ghi rằng với cùng độ dài mã, $k^*$ lớn hơn và $m$ nhỏ hơn cho độ chính xác cao hơn nhưng bảng tâm lớn hơn và chậm hơn, với đầu mút $m=1$ là k-means trên cả véc-tơ.

- (a) Dự đoán `dsub` $=D/m$, `ksub` $=k^*$ và `code_size` của ba cấu hình.
- (b) Dự đoán thứ hạng thời gian của ba cấu hình bằng chi phí mã hóa của Thuật toán 07.27, và thứ hạng MSE theo nhận định của P8 (tr.33).
- (c) (Làm ở nhà) Chạy ô 99, ghi MSE và thời gian, rồi so thứ hạng đo được với Câu (b).
:::

::: hint
Xem khối Chi phí của Thuật toán 07.27 cho MÃ-HÓA-PQ.
:::

::: solution
**Câu (a).**

| $m$ | `nbits` | `dsub` | `ksub` | `code_size` |
|---|---|---|---|---|
| 4 | 12 | 16 | 4096 | 6 |
| 8 | 6 | 8 | 64 | 6 |
| 16 | 3 | 4 | 8 | 6 |

**Câu (b).** Theo khối Chi phí của Thuật toán 07.27, MÃ-HÓA-PQ tốn $k^*D$ phép nhân cộng cho mỗi véc-tơ, vì mỗi đoạn đo $k^*$ tâm con, mỗi lần $D/m$ phép nhân cộng; P8 (tr.32) ghi cùng chi phí lượng tử hóa $k\cdot d$. Với $m=4,8,16$, đó là $262\,144$; $4\,096$; $512$ phép nhân cộng, nên mô hình dự đoán thời gian giảm theo $m$, cấu hình $4\times12$ chậm nhất. Giải mã chép $m$ tâm con, tổng $D$ số, như nhau cho cả ba. Nhận định của P8 dự đoán MSE tăng theo $m$, cấu hình $4\times12$ có MSE nhỏ nhất.

**Câu (c).** Với mỗi $m$, ô 99 in một dòng `PQ 4x12` (số đoạn × `nbits`), một dòng `Sub-vector size 16 K=4096 code size 6` và một dòng `MSE=… encode-decode time: … ms`. Ba giá trị `dsub`, `ksub`, `code_size` phải trùng Câu (a). Thời gian gồm mã hóa và giải mã $10^4$ véc-tơ của kho, không gồm huấn luyện. Thứ hạng đo được so với hai dự đoán của Câu (b); thứ hạng lệch dự đoán thì ghi cùng phiên bản Faiss và phần cứng.

**Kiểm tra lại.** Theo Mệnh đề 07.24 (b), $m\lceil\log_2k^*\rceil=4\cdot12=8\cdot6=16\cdot3=48$ bit ở cả ba dòng; tỷ lệ chi phí mã hóa giữa hai dòng liền nhau là $4096/64=64$ và $64/8=8$.
:::

::: exercise Bài tập 07.16 (Chỉ mục IVF-PQ và số danh sách mở; sổ, ô 148–155)
Ô 2 tạo dữ liệu tổng hợp $D=64$ chiều: `xt` $10^6$ véc-tơ huấn luyện, kho `xb` $N=10^4$ véc-tơ, `xq` 100 truy vấn; ô 21 tính `gt`, chỉ số 10 hàng xóm đúng của mỗi truy vấn. Ô 149–151 xây chỉ mục:

```python
index = faiss.index_factory(d, "IVF200,PQ16x8np")   # ô 149
index.train(xt)                                     # ô 150
index.add(xb)                                       # ô 151
```

Ô 155 chạy với $\mathit{nprobe}\in\{2,5,10,20,50\}$:

```python
for nprobe in 2, 5, 10, 20, 50:
    index.nprobe = nprobe
    t0 = time.time()
    for _ in range(50):
        D, I = index.search(xq, 10)
    t1 = time.time()
    nok = (I[:, 0] == gt[:, 0]).sum()
    print(f"{nprobe=:} {nok=:} {(t1 - t0)*1000:.3f} ms")
```

Hậu tố `np` của chuỗi cấu hình tắt bước huấn luyện mã đa nghĩa (polysemous codes); nó không phải giá trị $\mathit{nprobe}$.

- (a) Từ chuỗi cấu hình và dữ liệu, xác định $k_c$, $m$, số bit mỗi chỉ số, số byte mã mỗi véc-tơ và cỡ danh sách trung bình; nêu việc ô 150 và ô 151 làm theo Định nghĩa 07.30 và Mệnh đề 07.31.
- (b) Với mỗi giá trị $\mathit{nprobe}$ của ô 155, tính số mã được chấm khi danh sách cân bằng và số phép tính của một truy vấn theo Mệnh đề 07.33 (b).
- (c) Giải thích vì sao khi $\mathit{nprobe}$ tăng, số truy vấn có hàng xóm gần nhất nằm ngoài mọi danh sách mở không tăng, nhưng `nok/100` vẫn có thể giảm.
- (d) (Làm ở nhà) Chạy ô 149–155 và điền bảng: $\mathit{nprobe}$; `nok/100`; tổng mili giây; mili giây trung bình mỗi truy vấn. Vẽ `nok/100` theo thời gian trung bình mỗi truy vấn và so xu hướng thời gian với Câu (b).
:::

::: hint
`nok/100` là $\overline{\operatorname{recall@}1}$ trên 100 truy vấn (Định nghĩa 07.1 với $K=1$); vòng lặp trong của ô 155 chạy 50 lượt, mỗi lượt 100 truy vấn.
:::

::: solution
**Câu (a).** `IVF200` cho $k_c=200$; `PQ16x8` cho $m=16$, 8 bit mỗi chỉ số ($k^*=256$), mã 16 byte cho phần dư mỗi véc-tơ, cộng mã định danh 8 byte trong danh sách (Nhận xét 07.34); cỡ danh sách trung bình $N/k_c=10^4/200=50$. Ô 150 học 200 tâm thô và lượng tử hóa tích của phần dư trên `xt`; ô 151 gán mỗi véc-tơ của `xb` vào danh sách của tâm thô gần nhất (Định nghĩa 07.30) và lưu mã PQ của phần dư $e(y)$ (Mệnh đề 07.31).

**Câu (b).** Khi danh sách cân bằng, $n_c=50\,\mathit{nprobe}$. Theo Mệnh đề 07.33 (b), mỗi truy vấn tốn $k_cD=12\,800$ phép nhân cộng chọn danh sách, $\mathit{nprobe}\cdot k^*D=16\,384\,\mathit{nprobe}$ phép nhân cộng lập bảng và $m\,n_c=800\,\mathit{nprobe}$ lần tra, tổng $12\,800+17\,184\,\mathit{nprobe}$:

| $\mathit{nprobe}$ | 2 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|
| Số mã được chấm | $100$ | $250$ | $500$ | $1\,000$ | $2\,500$ |
| Số phép tính | $47\,168$ | $98\,720$ | $184\,640$ | $356\,480$ | $872\,000$ |

Số phép tính tăng gần tuyến tính theo $\mathit{nprobe}$.

**Câu (c).** CHỌN-DANH-SÁCH mở $\mathit{nprobe}$ tâm gần $q$ nhất, nên khi $\mathit{nprobe}$ tăng, tập $P$ các danh sách mở chỉ lớn thêm. Hàng xóm gần nhất đã nằm trong một danh sách mở vẫn nằm trong danh sách mở, nên số truy vấn thiếu vì điều kiện thứ nhất của Mệnh đề 07.33 (a) (danh sách chứa hàng xóm không được mở) không tăng. Một mã trong danh sách vừa mở thêm có thể có $\widetilde d$ nhỏ hơn $\widetilde d$ của hàng xóm gần nhất và chiếm vị trí đầu, theo điều kiện thứ hai, nên `nok/100` không nhất thiết tăng theo $\mathit{nprobe}$.

**Câu (d).** Mỗi dòng của ô 155 in `nprobe=…`, `nok=…` (số truy vấn trong 100 có kết quả đầu là hàng xóm gần nhất thật) và tổng mili giây của $50\cdot100=5\,000$ lần tìm. Thời gian trung bình mỗi truy vấn bằng tổng mili giây chia $5\,000$; đây là thời gian trung bình khi chạy theo lô với nhiều luồng, không là độ trễ của một truy vấn đơn lẻ. Điều kiểm được: $0\le$ `nok` $\le100$; thời gian tăng theo $\mathit{nprobe}$; tỷ số thời gian giữa $\mathit{nprobe}=50$ và $\mathit{nprobe}=2$ được so với tỷ số $872\,000/47\,168\approx18{,}5$ của Câu (b), và mô hình không đếm chi phí nào ngoài ba bước của Thuật toán 07.32. Khi `nok/100` giảm giữa hai dòng liền nhau, Câu (c) giải thích điều đó.

**Kiểm tra lại.** Với $\mathit{nprobe}=50$, chỉ mục mở $50/200=25\%$ số danh sách và chấm $2\,500$ trên $10^4$ mã, cũng 25%. Cột số mã chỉ đúng khi danh sách cân bằng; Tình huống 07.2 cho thấy trên cùng dữ liệu với $4\,096$ tâm thô, mỗi danh sách được mở chứa trung bình $8{,}15$ véc-tơ, gấp khoảng $3{,}34$ lần $N/k_c\approx2{,}44$.
:::

## Thực hành

Ba nhiệm vụ dưới đây chạy gói mã `materials/lec-07/code/` ([tải `code.zip`](materials/lec-07/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp `practice-README.md` liệt kê các tệp và các hàm, và `python3 check_practice.py` kiểm mọi con số của ghi chú. Tệp `uoc_tinh.py` chứa các công thức chi phí của ghi chú; `pq.py` và `ivf_pq.py` chứa các hàm của Thuật toán 07.27 và 07.32 cùng bản có bộ đếm; `du_lieu.py` trả dữ liệu các ví dụ của ghi chú.

::: exercise Bài tập 07.17 (Chi phí tệp đảo trên lưới cỡ kho; P8, tr.22; sổ, ô 50)
Dùng mô hình của P8 (tr.22) và lưới của ô 50: một truy vấn tốn $F(k_c)=k_c+\mathit{nprobe}\cdot N/k_c$ phép tính khoảng cách, với $\mathit{nprobe}=15$, $k_c\in\{64,256,1024,4096\}$ và $N=2^{10},2^{11},\ldots,2^{24}$. Hàm `uoc_tinh.ivf_pq(N, D, k_c, nprobe, m, k_sao, s_id, toc_do)` trả một từ điển, trong đó `chon` $=k_cD$ là số phép nhân cộng chọn danh sách và `n_c` $=\mathit{nprobe}\cdot N/k_c$ là số mã được chấm khi danh sách cân bằng.

- (a) Viết hàm `F(N, k_c)` dùng `uoc_tinh.ivf_pq` với $D=64$, rồi in $F$ của bốn giá trị $k_c$ tại mỗi $N$ của lưới.
- (b) Với mỗi $N$ của lưới, xác định $k_c$ cho $F$ nhỏ nhất; đối chiếu với các khoảng của Bài tập 07.13 (c).
:::

::: hint
Đối chiếu từng số hạng của $F$ với các khóa `chon`, `n_c`; một khoảng cách tới tâm thô tốn $D$ phép nhân cộng.
:::

::: solution
**Câu (a).**

```python
import uoc_tinh as ut

def F(N, k_c, nprobe=15, D=64):
    c = ut.ivf_pq(N, D, k_c, nprobe, 1, 256, 8, 1)
    return c["chon"] / D + c["n_c"]

for e in range(10, 25):
    N = 2 ** e
    gia_tri = {k_c: F(N, k_c) for k_c in (64, 256, 1024, 4096)}
    print(e, gia_tri, min(gia_tri, key=gia_tri.get))
```

Các tham số `m`, `k_sao`, `s_id`, `toc_do` không ảnh hưởng hai khóa `chon`, `n_c`. Ba dòng trong mười lăm dòng in ra:

| $N$ | $F(64)$ | $F(256)$ | $F(1024)$ | $F(4096)$ |
|---|---|---|---|---|
| $2^{10}$ | $304$ | $316$ | $1\,039$ | $4\,099{,}75$ |
| $2^{14}$ | $3\,904$ | $1\,216$ | $1\,264$ | $4\,156$ |
| $2^{20}$ | $245\,824$ | $61\,696$ | $16\,384$ | $7\,936$ |

**Câu (b).** $k_c=64$ tốt nhất tại $N=2^{10}$; $k_c=256$ tại $N=2^{11},\ldots,2^{14}$; $k_c=1024$ tại $N=2^{15},\ldots,2^{18}$; $k_c=4096$ tại $N=2^{19},\ldots,2^{24}$. Theo Bài tập 07.13 (c), ba khoảng nguyên đổi giá trị tốt nhất sau $1\,092$, $17\,476$, $279\,620$; các số này nằm giữa $2^{10}$ và $2^{11}$, giữa $2^{14}$ và $2^{15}$, giữa $2^{18}$ và $2^{19}$, khớp các bước chuyển trên lưới.

**Kiểm tra lại.** Dòng $N=2^{20}$ trùng bảng của Bài tập 07.13 (b). Tại $N=2^{14}=16\,384$, gần ranh giới $17\,476$, tính tay $F(256)=256+15\cdot64=1\,216$ và $F(1024)=1024+15\cdot16=1\,264$, chênh nhau 48.
:::

::: exercise Bài tập 07.18 (Tái dựng bằng ghép tâm con trên dữ liệu nhỏ; sổ, ô 87–97)
Hàm `du_lieu.hai_doan()` trả `(bo_ma, x, q, bon_ma)` của Ví dụ 07.14, 07.16 và 07.17: hai bộ mã con $\mathcal C_1=\{(0;2),(2;0)\}$, $\mathcal C_2=\{(0;0),(3;0)\}$, véc-tơ $x=(0{,}2;1{,}8\,|\,2{,}7;0{,}1)$, truy vấn $q$ và bốn mã $(0,1)$, $(1,0)$, $(0,0)$, $(1,1)$. Ví dụ 07.14 cho mã của $x$ là $(0,1)$ và $\hat x=(0;2\,|\,3;0)$.

- (a) Viết hàm `tai_dung_tay(ma, bo_ma)` ghép các tâm con theo Định nghĩa 07.23, như vế phải của ô 96, rồi in điểm tái dựng của bốn mã; đối chiếu điểm tái dựng của mã $(0,1)$ với $\hat x$ của Ví dụ 07.14.
- (b) Tính bình phương khoảng cách từ $x$ tới bốn điểm tái dựng bằng `pq.binh_phuong`, như sai số của ô 88 trên một véc-tơ; xác định mã cho giá trị nhỏ nhất và so với `pq.ma_hoa_pq(x, bo_ma)`, hàm chọn tâm con gần nhất ở từng đoạn.
:::

::: hint
`bo_ma[j]` là danh sách tâm con của đoạn $j$ (đếm từ 0), nên `bo_ma[j][ma[j]]` là tâm con mà mã chọn ở đoạn đó.
:::

::: solution
**Câu (a).**

```python
import pq
from du_lieu import hai_doan

def tai_dung_tay(ma, bo_ma):
    kq = []
    for j, i in enumerate(ma):
        kq += bo_ma[j][i]          # nối tâm con i của đoạn j
    return tuple(kq)

bo_ma, x, q, bon_ma = hai_doan()
for ma in bon_ma:
    x_mu = tai_dung_tay(ma, bo_ma)
    print(ma, x_mu, pq.binh_phuong(x, x_mu))
print(pq.ma_hoa_pq(x, bo_ma))
```

Bốn điểm tái dựng là $(0;2\,|\,3;0)$, $(2;0\,|\,0;0)$, $(0;2\,|\,0;0)$, $(2;0\,|\,3;0)$; điểm của mã $(0,1)$ trùng $\hat x$ của Ví dụ 07.14.

**Câu (b).** Bình phương khoảng cách từ $x$ tới bốn điểm tái dựng là $0{,}18$; $13{,}78$; $7{,}38$; $6{,}58$ (chương trình in `0.17999999999999988`, `13.780000000000001`, `7.380000000000001` cho ba giá trị đầu, do sai số làm tròn của số thực). Nhỏ nhất là mã $(0,1)$, đúng mã mà `pq.ma_hoa_pq(x, bo_ma)` trả: chọn riêng ở từng đoạn cho cùng kết quả với vét cạn bốn điểm của tập tích, như Mệnh đề 07.24 (a).

**Kiểm tra lại.** Mỗi giá trị là tổng hai đoạn, với bình phương khoảng cách mỗi đoạn lấy từ Ví dụ 07.14: $0{,}08+0{,}1=0{,}18$; $6{,}48+7{,}3=13{,}78$; $0{,}08+7{,}3=7{,}38$; $6{,}48+0{,}1=6{,}58$.
:::

::: exercise Bài tập 07.19 (Số danh sách mở và bộ đếm chi phí; sổ, ô 155; P8, tr.21–22)
Hàm `du_lieu.muoi_sau_diem()` trả dữ liệu của Ví dụ 07.19: bốn tâm thô $\mu_0=(2;2)$, $\mu_1=(8;2)$, $\mu_2=(2;8)$, $\mu_3=(8;8)$; mười sáu điểm $y_1=(1;1{,}5)$, $y_2=(2{,}5;1)$, $y_3=(4{,}5;3{,}8)$, $y_4=(1{,}5;3{,}2)$, $y_5=(7;1)$, $y_6=(9;1{,}5)$, $y_7=(8{,}5;3)$, $y_8=(6{,}5;2{,}5)$, $y_9=(1;7)$, $y_{10}=(3;7{,}5)$, $y_{11}=(2;9)$, $y_{12}=(3{,}5;8{,}8)$, $y_{13}=(7;7)$, $y_{14}=(9;8{,}5)$, $y_{15}=(8;9{,}2)$, $y_{16}=(6{,}5;8)$, chia thành $L_0=\{y_1,\ldots,y_4\}$, $L_1=\{y_5,\ldots,y_8\}$, $L_2=\{y_9,\ldots,y_{12}\}$, $L_3=\{y_{13},\ldots,y_{16}\}$; truy vấn $q=(6;3{,}5)$. Như Ví dụ 07.21, bộ mã một đoạn chứa đúng mười sáu phần dư, nên giá trị chấm là bình phương khoảng cách đúng:

```python
from du_lieu import muoi_sau_diem
from ivf_pq import hieu, ma_vq, lap_tep_dao, tim_ivf_pq_co_dem

tam, Y, q = muoi_sau_diem()
bo_ma = [[hieu(y, tam[ma_vq(y, tam)]) for y in Y]]
danh_sach = lap_tep_dao(Y, tam, bo_ma)
```

Hàm `tim_ivf_pq_co_dem(q, K, nprobe, tam, danh_sach, bo_ma)` trả cặp (kết quả, bộ đếm); bộ đếm có các khóa `"khoảng cách tới tâm thô"`, `"lập bảng"`, `"chấm mã"`, `"phép tra"`.

- (a) Như vòng lặp của ô 155, chạy với $K=3$ và $\mathit{nprobe}=1,2,3,4$; điền bảng: $\mathit{nprobe}$; tập trả; $\operatorname{recall@}1(q)$, tức `nok` của một truy vấn; $\operatorname{recall@}3(q)$; bốn số đếm.
- (b) Đổi bốn số đếm ra số phép tính theo Mệnh đề 07.33 (b), với $k_c=4$, $D=2$, $m=1$, $k^*=16$, và so với công thức.
:::

::: hint
Ba điểm gần $q$ nhất của kho là $y_8$, $y_3$, $y_7$ (Ví dụ 07.19). Mỗi bảng tra có $k^*=16$ ô, mỗi ô $D/m=2$ phép nhân cộng.
:::

::: solution
**Câu (a).**

```python
dung = {8, 3, 7}
for nprobe in 1, 2, 3, 4:
    kq, dem = tim_ivf_pq_co_dem(q, 3, nprobe, tam, danh_sach, bo_ma)
    tra = [t for _, t in kq]
    print(nprobe, tra, int(tra[0] == 8), len(set(tra) & dung), "/ 3",
          dem["khoảng cách tới tâm thô"], dem["lập bảng"], dem["chấm mã"], dem["phép tra"])
```

| $\mathit{nprobe}$ | Tập trả | $\operatorname{recall@}1$ | $\operatorname{recall@}3$ | Tâm thô | Lập bảng | Chấm mã | Phép tra |
|---|---|---|---|---|---|---|---|
| 1 | $\{y_8,y_7,y_5\}$ | 1 | $2/3$ | 4 | 1 | 4 | 4 |
| 2 | $\{y_8,y_3,y_7\}$ | 1 | 1 | 4 | 2 | 8 | 8 |
| 3 | $\{y_8,y_3,y_7\}$ | 1 | 1 | 4 | 3 | 12 | 12 |
| 4 | $\{y_8,y_3,y_7\}$ | 1 | 1 | 4 | 4 | 16 | 16 |

**Câu (b).** Mỗi danh sách có 4 điểm, đúng $N/k_c=16/4$, nên các danh sách cân bằng và $n_c=4\,\mathit{nprobe}$. Chọn danh sách: 4 khoảng cách, $k_cD=8$ phép nhân cộng. Lập bảng: $\mathit{nprobe}$ bảng, mỗi bảng $k^*D=32$ phép nhân cộng, tổng $32\,\mathit{nprobe}$. Chấm mã: $m\,n_c=4\,\mathit{nprobe}$ lần tra, bằng cột phép tra. Tổng $8+36\,\mathit{nprobe}$: $44$; $80$; $116$; $152$ với $\mathit{nprobe}=1,2,3,4$, tăng tuyến tính như Mệnh đề 07.33 (b) dự đoán.

**Kiểm tra lại.** Dòng $\mathit{nprobe}=2$ trùng Ví dụ 07.21: tập trả $\{y_8,y_3,y_7\}$ sau 8 lần chấm. Dòng $\mathit{nprobe}=1$ có $\operatorname{recall@}1=1$ nhưng $\operatorname{recall@}3=2/3$, vì $y_3$ nằm trong $L_0$ chưa mở: `nok` của ô 155 chỉ đo hàng xóm gần nhất.
:::

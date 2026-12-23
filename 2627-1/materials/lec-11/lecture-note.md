# Bài 11 — Nén bằng từ điển và nén mất dữ liệu

Một văn bản phải được giải nén đúng từng byte, còn một ảnh chụp chỉ cần giải nén gần đúng. Câu hỏi trung tâm của chương là nén mỗi loại dữ liệu đó bằng cách nào để còn ít bit nhất. Chúng ta trả lời bằng bốn đối tượng:

- nén cửa sổ trượt LZ77 (sliding-window compression), thay một cụm vừa lặp lại bằng một tham chiếu lùi về lần xuất hiện trước của nó;
- hai cải tiến dùng từ điển cụm (phrase dictionary): LZ78 nhớ các cụm đã gặp ở bất kỳ khoảng cách nào, LZW chỉ phát mã của cụm;
- nén ảnh theo khối bằng biến đổi cosine rời rạc (discrete cosine transform, DCT) và lượng tử hóa (quantization), với cận sai số theo bước lượng tử;
- hai cải tiến của nén ảnh: tính biến đổi bằng nhân ma trận, và chọn hệ số chất lượng theo ngưỡng sai số.

[Bộ trang chiếu Bài 11](lecture-11-nen-bang-tu-dien-va-nen-mat-du-lieu.html) trình bày cùng chủ đề; [tệp bài tập Bài 11](material-viewer.html?doc=materials/lec-11/exercises.md&deck=lecture-11-nen-bang-tu-dien-va-nen-mat-du-lieu.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Tính tốc độ bit và sai số RMS của một bộ nén (Mục 1).
2. Mã hóa, giải mã LZ77 và chứng minh bộ giải mã khôi phục đúng chuỗi (Mục 2).
3. Mã hóa, giải mã LZ78 và LZW, kể cả khi mã đọc vào chưa có trong từ điển (Mục 3).
4. Nén một khối $8\times8$ điểm ảnh và chặn sai số tái tạo theo bước lượng tử (Mục 4).
5. Đếm phép nhân của biến đổi cosine và chọn hệ số chất lượng theo ngưỡng sai số (Mục 5).
6. Chọn phương pháp nén theo đặc tả khôi phục, dạng dư thừa của dữ liệu và bộ nhớ (Mục 6).

<!-- note-topic-id: lec-11-topic-01 -->
## Kiến thức tiên quyết

Số hiệu `10.k` chỉ ghi chú Bài 10; Bài 08 được dẫn theo mục. Các mục có ghi CTDL nhắc lại kiến thức của học phần Cấu trúc dữ liệu và giải thuật.

- **Mã giải mã duy nhất** (Định nghĩa 10.1). Một mã ký hiệu gán cho mỗi ký hiệu một chuỗi bit; mã giải mã duy nhất khi phép nối các từ mã là đơn ánh.
- **Không mã nào rút ngắn mọi thông điệp** (Mệnh đề 10.2). Mọi đơn ánh $\varphi$ từ tập chuỗi $n$ bit vào tập chuỗi bit có một $u$ với $\lvert\varphi(u)\rvert\ge n$.
- **Mô hình, bộ mã và cách dừng** (Định nghĩa 10.3, Nhận xét 10.4). Hai phía khôi phục đúng chỉ khi dùng chung bảng chữ cái, mô hình, quy tắc mã và cách dừng (ký hiệu kết thúc dòng `EOS` hoặc độ dài truyền kèm).
- **Mã Huffman** (Thuật toán 10.14, Hệ quả 10.19). Mã Huffman là mã tiền tố tối ưu cho số đếm của từng ký hiệu, với độ dài trung bình $H\le\bar\ell<H+1$, với $H$ là entropy của mô hình (Định nghĩa 10.7).
- **Số bit của một bộ đếm** (Bài 08, Mục 1.3). Một đại lượng nhận các giá trị $0,1,\ldots,r$ cần $\lceil\log_2(r+1)\rceil$ bit.
- **Bất biến vòng lặp** (CTDL). Bất biến đúng trước lượt đầu, được giữ qua mỗi lượt và cho điều cần chứng minh khi dừng.
- **Bảng băm** (CTDL). Dưới giả thiết băm đều (uniform hashing) và hệ số tải (load factor) hằng, một phép tra hay chèn trên bảng băm tốn thời gian kỳ vọng $O(1)$.
- **Ma trận trực chuẩn, vết, tích ma trận** (Đại số tuyến tính). Ma trận vuông thực $X$ là trực chuẩn (orthonormal) khi $XX^{\top}=I$; khi đó $X^{\top}X=I$. Vết thỏa $\operatorname{tr}(XY)=\operatorname{tr}(YX)$, và $\operatorname{tr}(XX^{\top})=\sum_{i,j}X_{ij}^2$. Phần tử $(i,j)$ của tích $XY$ là $\sum_kX_{ik}Y_{kj}$.
- **Biến tích thành tổng** (toán phổ thông). $2\cos\theta\cos\omega=\cos(\theta-\omega)+\cos(\theta+\omega)$ và $2\sin\theta\cos\omega=\sin(\omega+\theta)-\sin(\omega-\theta)$.

**Câu hỏi ôn nhanh.**

1. Độ dài khớp $\ell$ nhận các giá trị $0$, $1$, $2$, $3$, $4$. Cần bao nhiêu bit để ghi $\ell$?
2. Có bao nhiêu chuỗi bit có độ dài nhỏ hơn 8, kể cả chuỗi rỗng?
3. Tích hai ma trận $8\times8$ tính theo định nghĩa tốn bao nhiêu phép nhân?

::: solution Lời giải câu hỏi ôn nhanh
1. $r=4$, nên cần $\lceil\log_25\rceil=3$ bit.
2. $\sum_{j=0}^{7}2^j=2^8-1=255$.
3. Mỗi phần tử của tích là tổng 8 tích, và tích có 64 phần tử: $64\cdot8=8^3=512$ phép nhân.
:::

## Bảng ký hiệu

Mỗi ký hiệu giữ một nghĩa trong cả chương; $i$, $j$, $t$ còn làm chỉ số chạy, và ký hiệu chỉ dùng trong một mục được gọi tên ở nơi dùng.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $\Sigma$ | bảng chữ cái | 256 giá trị byte |
| $x=x_1\cdots x_n$; $x[i..j]$ | chuỗi đầu vào; đoạn $x_i\cdots x_j$, rỗng khi $i>j$ | $x_i\in\Sigma$ |
| $\varphi$; $\psi$; $y$ | bộ nén; bộ giải nén; dữ liệu tái tạo | ánh xạ; chuỗi hoặc ảnh |
| $m$; $m_{\mathrm h}$, $m_{\mathrm w}$ | số mẫu của dữ liệu; số hàng, số cột của ảnh | $m=m_{\mathrm h}m_{\mathrm w}$ với ảnh |
| $R$; $E_{\mathrm{RMS}}$; $\varepsilon$ | tốc độ bit; sai số căn bình phương trung bình; ngưỡng sai số | bit mỗi mẫu; mức xám; $\varepsilon\ge0$ |
| $p$; $W$; $L$ | con trỏ (số ký tự đã mã hóa); cỡ cửa sổ; độ dài khớp tối đa | $0\le p\le n$; $W,L\ge1$ |
| $(d,\ell,c)$ | bộ ba LZ77: khoảng lùi, độ dài khớp, ký tự kế | $0\le d\le W$, $0\le\ell\le L$, $c\in\Sigma$ |
| $\tau$ | số đơn vị mã (bộ ba, cặp hoặc mã) bộ mã hóa phát | số nguyên không âm |
| $D$, $D[i]$ | từ điển, cụm mang mã $i$ | ánh xạ từ mã sang chuỗi |
| $M$; $b$ | số mục tối đa của từ điển; số bit mỗi mã | $M=2^b$ |
| `EOS` | ký hiệu kết thúc dòng | ngoài $\Sigma$ |
| $P$; $A$ | khối điểm ảnh $8\times8$; khối sau dịch mức, $A_{\xi\eta}=P_{\xi\eta}-128$ | hàng $\xi$, cột $\eta\in\{0,\ldots,7\}$ |
| $T$; $F$ | ma trận DCT; hệ số DCT $F=TAT^{\top}$ | trực chuẩn; $u,v\in\{0,\ldots,7\}$ |
| $Q$; $q$ | ma trận lượng tử; hệ số chất lượng | $Q_{uv}=1+(1+u+v)q$; số nguyên $q\ge1$ |
| $\hat F$; $\tilde F$ | số nguyên lượng tử; hệ số giải lượng tử $\tilde F_{uv}=Q_{uv}\hat F_{uv}$ | số nguyên |
| $\tilde A$; $\tilde P$ | khối tái tạo trước; sau khi cộng 128, làm tròn và cắt | thực; $\{0,\ldots,255\}$ |
| $\beta(q)$ | cận sai số RMS của một khối | mức xám |

Số thập phân viết dấu phẩy, trừ trong khối mã. Chuỗi ký tự viết trong khối mã (`aabaacabcabcb`), một ký tự đứng riêng viết chữ đứng ($\mathrm a$, $\mathrm b$), dấu cách viết `␣`; mã của một byte là giá trị byte, $\mathrm a\mapsto97$, $\mathrm b\mapsto98$, $\mathrm c\mapsto99$. Ma trận và khối đánh chỉ số từ 0, hàng trước cột.

## 1. Nén chuỗi có cụm lặp và nén ảnh có ngưỡng sai số

Bài 10 mã từng ký hiệu theo một mô hình đếm, với trung bình dưới $H+1$ bit mỗi ký hiệu (Hệ quả 10.19). Hai kho dữ liệu sau cần cách làm khác:

- một kho văn bản đọc một lượt, có cả cụm ký tự lặp lại: trên `aacaacabcabaaac`, mã Huffman trả cho lần lặp thứ hai của `aac` đúng số bit như lần đầu;
- một danh mục $1\,000$ ảnh xám chụp, rộng 320, cao 200 điểm, mỗi điểm 1 byte, tổng 64 MB (Nelson và Gailly 1996, Chương 11); biểu đồ tần suất (histogram) điểm ảnh gần phẳng nên mã thống kê ít lợi, nhưng mắt người không nhận ra vài điểm lệch một hai mức xám.

Kho văn bản phải giải nén ra đúng từng byte; kho ảnh được phép giải nén ra gần đúng. Chương dựng một thuật toán chính cho mỗi kho và cải tiến nó theo giới hạn có số.

![Sơ đồ cấu trúc chương: cột chuỗi đi từ LZ77 (Mục 2) qua mũi tên "cụm ngoài cửa sổ" tới LZ78, LZW (Mục 3); cột ảnh đi từ DCT và lượng tử hóa (Mục 4) qua mũi tên "8 192 phép nhân mỗi khối" tới Mục 5; hai cột gặp nhau ở Mục 6.](img/lec-11/note-cau-truc-chuong-11.svg)

Mỗi cột của hình là một bài toán; nhãn trên mũi tên là giới hạn của thuật toán phía trên.

<!-- note-topic-id: lec-11-topic-02 -->
### 1.1 Bộ nén và hai đặc tả khôi phục

Để cho phép bộ nén trả lại ảnh gần đúng, ta cần một thước đo độ nén, một thước đo độ lệch và hai đặc tả cho bộ giải nén.

::: definition Định nghĩa 11.1 (Bộ nén, hai đặc tả khôi phục, tốc độ bit, sai số RMS)
- Dữ liệu là một bộ $m$ mẫu $x=(x_1,\ldots,x_m)$ thuộc một tập hữu hạn $\mathcal X$: $m$ điểm ảnh với $x_i\in\{0,\ldots,255\}$, hay một chuỗi $n=m$ ký tự trên $\Sigma$. Một **bộ nén** là ánh xạ $\varphi:\mathcal X\to\{0,1\}^*$ vào tập các chuỗi bit hữu hạn; một **bộ giải nén** là ánh xạ $\psi:\{0,1\}^*\to\mathcal X$; $y=\psi(\varphi(x))$ là dữ liệu tái tạo.
- **Tốc độ bit** (bit rate) của $\varphi$ trên $x$ là $R(x)=\lvert\varphi(x)\rvert/m$ bit mỗi mẫu, với $\lvert\varphi(x)\rvert$ là số bit của dòng nén; với ảnh, đơn vị là bit mỗi điểm ảnh (bits per pixel, bpp).
- **Sai số căn bình phương trung bình** (root mean squared error, RMS) giữa $x$ và $y$ là
$$
E_{\mathrm{RMS}}(x,y)=\sqrt{\frac1m\sum_{i=1}^{m}(x_i-y_i)^2}.
$$
- Cặp $(\varphi,\psi)$ thỏa **đặc tả khôi phục đúng** (exact reconstruction) khi $\psi(\varphi(x))=x$ với mọi $x\in\mathcal X$; nén theo đặc tả này là nén không mất dữ liệu (lossless compression).
- Với ngưỡng $\varepsilon\ge0$, cặp $(\varphi,\psi)$ thỏa **đặc tả khôi phục gần đúng** (approximate reconstruction) khi $E_{\mathrm{RMS}}(x,\psi(\varphi(x)))\le\varepsilon$ với mọi $x\in\mathcal X$; nén theo đặc tả này với $\varepsilon>0$ là nén mất dữ liệu (lossy compression).
:::

Ví dụ: một hàng 8 điểm ảnh $140$, $144$, $147$, $140$, $140$, $155$, $179$, $175$ được tái tạo thành $142$, $143$, $155$, $141$, $133$, $154$, $179$, $179$. Hiệu từng điểm là $-2$, $1$, $-8$, $-1$, $7$, $1$, $0$, $-4$, tổng bình phương $136$, nên $E_{\mathrm{RMS}}=\sqrt{17}\approx4{,}12$ mức xám. Cặp này không khôi phục đúng, nhưng đạt ngưỡng $\varepsilon$ trên hàng đó với mọi $\varepsilon\ge\sqrt{17}$.

Sai số $E_{\mathrm{RMS}}(x,y)$ bằng 0 khi và chỉ khi $x_i=y_i$ với mọi $i$, nên đặc tả khôi phục đúng là trường hợp $\varepsilon=0$ của đặc tả khôi phục gần đúng.

![Hai đặc tả: văn bản x qua φ, ψ thành y = x; khối ảnh P qua φ, ψ thành P̃ với sai số RMS không quá ε.](img/lec-11/note-hai-dac-ta.svg)

Ở hàng trên của hình $\varphi$ phải là đơn ánh, ở hàng dưới $\varphi$ được gộp nhiều khối vào một dòng bit.

<!-- note-topic-id: lec-11-topic-03 -->
### 1.2 Nén chuỗi có cụm lặp

Bài toán thứ nhất giữ đặc tả khôi phục đúng và đặt giới hạn bộ nhớ, vì kho văn bản dài hơn nhiều so với bộ nhớ.

::: definition Định nghĩa 11.2 (Bài toán nén chuỗi có cụm lặp)
- **Đầu vào.** Chuỗi $x=x_1\cdots x_n$ trên $\Sigma$, đọc từ trái sang phải một lượt.
- **Đầu ra.** Dòng bit $\varphi(x)$ và bộ giải nén $\psi$ với $\psi(\varphi(x))=x$; mục tiêu là $\lvert\varphi(x)\rvert$ nhỏ khi $x$ có nhiều cụm lặp lại.
- **Giới hạn tài nguyên.** Mỗi phía giữ một lượng dữ liệu không tăng theo $n$: tối đa $W$ ký tự đã đọc gần nhất, hoặc một từ điển tối đa $M$ mục; thời gian xử lý mỗi ký tự không phụ thuộc $n$.
:::

::: example Ví dụ 11.1 (Cụm lặp trong chuỗi aacaacabcabaaac)
**Dữ kiện.** Chuỗi $x=$ `aacaacabcabaaac`, $n=15$, 8 bit mỗi ký tự, tức $120$ bit thô. Số lần xuất hiện: $\mathrm a$ 9 lần, $\mathrm c$ 4 lần, $\mathrm b$ 2 lần.

**Mã Huffman bậc 0.** Thuật toán 10.14 cho từ mã $\mathrm a=$ `0`, $\mathrm b=$ `10`, $\mathrm c=$ `11`.

**Hai lần xuất hiện của `aac`.** Ở vị trí 1–3, cụm tốn $1+1+2=4$ bit. Ở vị trí 4–6, cụm lại tốn $1+1+2=4$ bit, vì mô hình bậc 0 gán cho $x_4$ cùng xác suất như cho $x_1$.

**Kết luận.** Mỗi lần lặp của một cụm tốn tổng độ dài từ mã của các ký tự trong cụm, tức số bit tỷ lệ với độ dài cụm.
:::

Trên dữ liệu thật, cụm lặp dài hơn và xa nhau hơn: tên "Jacob Ziv" lặp lại rải rác trong một cuốn sách, họ "Jones" ở nhiều dòng liên tiếp của một danh bạ (Nelson và Gailly 1996, Chương 9).

Nén chuỗi có cụm lặp là phần chính của các định dạng nén không mất dữ liệu thông dụng:

- DEFLATE nén bằng LZ77 rồi mã Huffman; một tham chiếu lùi chép lại cụm dài 3 tới 258 byte, cách vị trí hiện tại tối đa $32\,768$ byte (RFC 1951, §2, §3.2.5);
- zlib, gzip và ảnh PNG đều chứa dữ liệu DEFLATE; PNG nén dữ liệu điểm ảnh đã lọc (RFC 1950, §2.2; RFC 1952, §2.3.1; đặc tả PNG 1.2, Chương 5);
- PDF có hai bộ lọc giải nén `FlateDecode` cho DEFLATE và `LZWDecode` cho LZW (ISO 32000-1, Bảng 6, §7.4.4);
- ảnh GIF dùng LZW (Library of Congress, fdd000133), cũng như chương trình `compress` của UNIX và chuẩn modem V.42bis (Nelson và Gailly 1996, Chương 7, Chương 9).

<!-- note-topic-id: lec-11-topic-04 -->
### 1.3 Nén ảnh có ngưỡng sai số

Bài toán thứ hai đổi đặc tả thành khôi phục gần đúng; ảnh được đọc từ trên xuống, từng dải 8 hàng điểm ảnh.

::: definition Định nghĩa 11.3 (Bài toán nén ảnh có ngưỡng sai số)
- **Đầu vào.** Ảnh xám $m_{\mathrm h}\times m_{\mathrm w}$ điểm, mỗi điểm một byte, $m=m_{\mathrm h}m_{\mathrm w}$; ngưỡng $\varepsilon\ge0$ mức xám.
- **Đầu ra.** Dòng bit $\varphi(x)$ và bộ giải nén $\psi$ với $E_{\mathrm{RMS}}(x,\psi(\varphi(x)))\le\varepsilon$; mục tiêu là tốc độ bit $R(x)$ nhỏ.
- **Giới hạn tài nguyên.** Mỗi phía giữ một dải 8 hàng, tức $8m_{\mathrm w}$ điểm ảnh; thời gian tỷ lệ với $m$.
:::

Với ảnh $320\times200$ điểm, một dải 8 hàng có $2\,560$ điểm, bằng $4\,\%$ ảnh.

::: example Ví dụ 11.2 (Hai ảnh xám ở tám hệ số chất lượng)
**Dữ kiện.** Hai ảnh xám CHEETAH.GS và CLOWN.GS, mỗi ảnh $64\,000$ điểm 1 byte, được nén bằng chương trình DCT.C với tham số nguyên $q$, gọi là hệ số chất lượng (quality factor); $q$ càng lớn thì nén càng mạnh (Nelson và Gailly 1996, Hình 11.14):

| $q$ | CHEETAH.GS: byte | CHEETAH.GS: RMS | CLOWN.GS: byte | CLOWN.GS: RMS |
|---:|---:|---:|---:|---:|
| 1 | $27\,809$ | $4{,}3$ | $20\,835$ | $3{,}7$ |
| 2 | $18\,367$ | $6{,}9$ | $14\,243$ | $5{,}6$ |
| 3 | $14\,084$ | $8{,}6$ | $11\,323$ | $6{,}9$ |
| 4 | $11\,731$ | $9{,}9$ | $9\,674$ | $7{,}9$ |
| 5 | $10\,232$ | $10{,}9$ | $8\,636$ | $8{,}6$ |
| 10 | $7\,167$ | $13{,}6$ | $6\,355$ | $10{,}9$ |
| 15 | $6\,074$ | $15{,}2$ | $5\,513$ | $12{,}3$ |
| 25 | $5\,094$ | $17{,}4$ | $4\,811$ | $14{,}1$ |

**Tốc độ bit.** $R=8\cdot(\text{số byte})/64\,000$; CHEETAH.GS ở $q=1$, $2$, $25$ có $3{,}48$; $2{,}30$; $0{,}64$ bpp, so với 8 bpp của ảnh gốc.

**Kết luận.** Từ $q=1$ tới $q=25$, số byte của CHEETAH.GS giảm $27\,809/5\,094\approx5{,}5$ lần, còn sai số tăng $17{,}4/4{,}3\approx4{,}0$ lần; không mức nào trả lại đúng ảnh gốc.
:::

Nén ảnh có ngưỡng sai số là phần lõi của các định dạng ảnh chụp:

- JPEG, chuẩn ISO/IEC 10918-1 của Nhóm chuyên gia ảnh chụp chung (Joint Photographic Experts Group), là định dạng ảnh mất dữ liệu dựa trên DCT (`jpeg.org`);
- bộ lọc `DCTDecode` của PDF giải nén JPEG, trong đó phép lượng tử hóa 64 hệ số của mỗi khối $8\times8$ làm mất dữ liệu (ISO 32000-1, §7.4.8);
- trong thư viện libjpeg-turbo, hàm `jpeg_set_quality` dựng bảng bước lượng tử từ thang chất lượng 0–100 (`libjpeg.txt`).

::: exercise Bài tập 11.1 (Đọc bảng kết quả nén)
Dùng bảng của Ví dụ 11.2. (a) Tính tốc độ bit của hai ảnh ở $q=3$, $4$, $5$. (b) Ở mỗi hệ số đó, ảnh nào có tốc độ bit nhỏ hơn, và ảnh nào có sai số RMS nhỏ hơn?
:::

::: hint
Tốc độ bit bằng 8 nhân số byte rồi chia cho $64\,000$.
:::

::: solution
**Câu (a).** CHEETAH.GS: $1{,}76$; $1{,}47$; $1{,}28$ bpp. CLOWN.GS: $1{,}42$; $1{,}21$; $1{,}08$ bpp.

**Câu (b).** Ở cả ba hệ số, CLOWN.GS có tốc độ bit nhỏ hơn và sai số RMS nhỏ hơn: cùng một $q$, hai ảnh cho hai cặp $(R,E_{\mathrm{RMS}})$ khác nhau.
:::

**Câu hỏi tự kiểm tra.**

1. Một khối $8\times8$ được tái tạo theo hai cách: cách thứ nhất làm mọi điểm lệch 2 mức xám; cách thứ hai giữ đúng 60 điểm và làm 4 điểm lệch 8 mức. Tính $E_{\mathrm{RMS}}$ của hai cách. Với những ngưỡng $\varepsilon$ nào, ngưỡng nhận cả hai cách?
2. Một bộ nén chuỗi ghi lại mỗi ký tự bằng đúng 8 bit. Tính tốc độ bit của nó, và cho biết nó thỏa đặc tả nào của Định nghĩa 11.1.

::: solution Lời giải câu hỏi tự kiểm tra
1. Cách thứ nhất: $\sqrt{64\cdot2^2/64}=2$. Cách thứ hai: $\sqrt{4\cdot8^2/64}=2$. Mọi ngưỡng $\varepsilon\ge2$ nhận cả hai, dù cách thứ hai tạo một đốm lệch 8 mức nhìn thấy được.
2. $R=8$ bit mỗi ký tự. Bộ giải nén đọc lại từng nhóm 8 bit nên trả đúng $x$: cặp này khôi phục đúng.
:::

Với mã Huffman, mỗi lần lặp của một cụm $\ell$ ký tự tốn số bit tỷ lệ với $\ell$; để lần lặp tốn một số bit không phụ thuộc $\ell$, bộ nén cần trỏ ngược về lần xuất hiện trước của cụm.

## 2. Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77

Cần nén chuỗi `aacaacabcabaaac` theo Định nghĩa 11.2 khi bộ mã hóa chỉ giữ $W=6$ ký tự đã mã hóa gần nhất và so khớp tối đa $L=4$ ký tự một lần; bộ giải mã chỉ nhận dòng nén và phải dựng lại đúng 15 ký tự.

<!-- note-topic-id: lec-11-topic-05 -->
### 2.1 Tính chất của bài toán: tham chiếu lùi và chép tuần tự

Ba tính chất của bài toán quyết định cách giải.

- Theo Mệnh đề 10.2, bộ nén khôi phục đúng chỉ rút ngắn những chuỗi có dư thừa mà nó nhận ra; dư thừa của Định nghĩa 11.2 là các cụm lặp lại.
- Một lệnh "lùi $d$ ký tự, chép $\ell$ ký tự" với $1\le d\le W$ và $0\le\ell\le L$ ghi được bằng $\lceil\log_2W\rceil+\lceil\log_2(L+1)\rceil$ bit (Bài 08, Mục 1.3), không phụ thuộc $\ell$. Với $W=6$ và $L=4$, lệnh tốn $3+3=6$ bit, trong khi 4 ký tự thô tốn 32 bit.
- Bên giải mã chép trên chính phần chuỗi nó đã dựng, và lệnh vẫn đúng khi đoạn nguồn chồng lên đoạn đích, miễn là chép từng ký tự từ trái sang phải.

Tính chất thứ ba cần chứng minh, vì khi $\ell>d$ một phần đoạn nguồn chưa có lúc bắt đầu chép.

::: lemma Bổ đề 11.4 (Chép tuần tự)
**Giả thiết.** Chuỗi $x=x_1\cdots x_n$; số nguyên $p$, $d$, $\ell$ với $1\le d\le p$, $\ell\ge1$, $p+\ell\le n$ và $x_{p+j}=x_{p+j-d}$ với $j=1,\ldots,\ell$; chuỗi $y$ với $y[1..p]=x[1..p]$. Phép chép gán $y_{p+j}\leftarrow y_{p+j-d}$ lần lượt với $j=1,2,\ldots,\ell$.

**Kết luận.** Sau phép chép, $y[1..p+\ell]=x[1..p+\ell]$, kể cả khi $\ell>d$.
:::

::: proof
Quy nạp theo $j$, với khẳng định "sau $j$ phép gán, $y[1..p+j]=x[1..p+j]$".

**Cơ sở.** Với $j=0$, đó là giả thiết $y[1..p]=x[1..p]$.

**Nguồn đã được ghi.** Giả sử khẳng định đúng với $j-1$, $1\le j\le\ell$. Vì $d\ge1$, vị trí nguồn thỏa $p+j-d\le p+j-1$; vì $d\le p$, nó thỏa $p+j-d\ge j\ge1$. Vậy $y_{p+j-d}$ đã được ghi, và theo giả thiết quy nạp $y_{p+j-d}=x_{p+j-d}$.

**Ký tự chép đúng.** Phép gán thứ $j$ cho $y_{p+j}=x_{p+j-d}$, và $x_{p+j-d}=x_{p+j}$ theo giả thiết. Vậy $y[1..p+j]=x[1..p+j]$; với $j=\ell$ ta được kết luận. $\square$
:::

Ví dụ: $x=$ `aacaacab`, $p=3$, $d=3$, $\ell=4$. Bốn phép gán là $y_4\leftarrow y_1$, $y_5\leftarrow y_2$, $y_6\leftarrow y_3$, $y_7\leftarrow y_4$; phép cuối đọc $y_4$, ô vừa được ghi ở phép đầu, và cho $y[1..7]=$ `aacaaca`.

Một nhầm lẫn thường gặp là cho rằng lệnh chép chỉ hợp lệ khi $\ell\le d$. Bổ đề 11.4 không cần điều kiện đó, nhưng cần chép lần lượt theo $j$ tăng: một lệnh chép khối đọc ô nguồn $y_4$ của ví dụ trên trước khi ô này được ghi.

<!-- note-topic-id: lec-11-topic-06 -->
### 2.2 Cửa sổ trượt, bộ ba và hai thuật toán mã hóa, giải mã

Mỗi đơn vị mã của LZ77 là một lệnh "lùi $d$, chép $\ell$, viết thêm $c$" trỏ vào chính phần văn bản vừa mã hóa. Từ điển của LZ77 là $W$ ký tự đã mã hóa gần nhất; ký tự $c$ đi kèm mỗi lệnh để bộ mã hóa luôn tiến được, kể cả khi ký tự kế chưa từng xuất hiện.

::: definition Định nghĩa 11.5 (Cửa sổ, vùng nhìn trước và bộ ba LZ77)
Cho chuỗi $x=x_1\cdots x_n$ trên $\Sigma$, hai số nguyên $W,L\ge1$ và con trỏ (cursor) $p$ với $0\le p<n$.

- **Cửa sổ trượt** (sliding window) tại $p$ gồm **lịch sử** (search buffer) $x[\max(1,p-W+1)..p]$ và **vùng nhìn trước** (look-ahead buffer) $x[p+1..\min(p+L,n)]$.
- Một **bộ ba** (token) tại $p$ là $(d,\ell,c)$ gồm **khoảng lùi** (distance, offset) $d$, **độ dài khớp** (match length) $\ell$ và **ký tự kế** $c$, thỏa ba điều kiện:
  - $0\le\ell\le L$ và $p+\ell+1\le n$;
  - nếu $\ell=0$ thì $d=0$; nếu $\ell\ge1$ thì $1\le d\le\min(W,p)$ và $x_{p+j}=x_{p+j-d}$ với $j=1,\ldots,\ell$;
  - $c=x_{p+\ell+1}$.
- Bộ ba mô tả đoạn $x[p+1..p+\ell+1]$; sau bộ ba, con trỏ lên $p+\ell+1$.
:::

Ví dụ: trên `aacaacabcabaaac`, bộ ba $(3,4,\mathrm b)$ hợp lệ tại $p=3$: $3+4+1=8\le15$; $1\le3\le\min(6,3)$ và $x[4..7]=x[1..4]=$ `aaca`; $x_8=\mathrm b$. Phi ví dụ: bộ ba $(3,4,\mathrm a)$ tại $p=2$ thỏa điều kiện thứ nhất và thứ ba ($x_7=\mathrm a$) nhưng vi phạm $d\le p$, vì vị trí nguồn đầu tiên là $x_0$.

Điều kiện $p+\ell+1\le n$ giữ cho bộ ba cuối có một ký tự kế thật, nên dòng bộ ba không cần `EOS`.

![Chuỗi aacaacabcabaaac với con trỏ p = 3, vùng nhìn trước ô 4–7, mũi tên lùi d = 3 và bộ ba (3, 4, b).](img/lec-11/note-lz77-cua-so.svg)

Trên hình, mũi tên cong là khoảng lùi $d=3$: ô 4 được so với ô 1, …, ô 7 với ô 4, và ô 4 đã nằm trong chính đoạn đang mã hóa.

Bộ mã hóa tham lam (greedy) thử mọi khoảng lùi tại mỗi con trỏ, giữ khoảng lùi cho đoạn khớp dài nhất, $d$ nhỏ nhất khi hòa, rồi phát bộ ba; bộ giải mã chỉ đọc $d$ đã phát nên không cần biết quy tắc chọn.

::: algorithm Thuật toán 11.6 (Mã hóa LZ77: MÃ-HÓA-LZ77, TÌM-KHỚP-DÀI-NHẤT)
**Đầu vào.** Chuỗi $x=x_1\cdots x_n$ trên $\Sigma$; cỡ cửa sổ $W\ge1$; độ dài khớp tối đa $L\ge1$.

**Đầu ra.** Dãy bộ ba $(d_1,\ell_1,c_1),\ldots,(d_\tau,\ell_\tau,c_\tau)$ theo Định nghĩa 11.5.

**Giả thiết.** Hai phía dùng chung $W$; dòng bộ ba được đóng khung, tức bộ giải mã biết khi nào hết bộ ba (Nhận xét 10.4).

**Các bước.**

- MÃ-HÓA-LZ77($x$, $W$, $L$):
  1. Đặt $p\leftarrow0$.
  2. Trong khi $p<n$:
     - *tìm khớp:* $(d,\ell)\leftarrow$ TÌM-KHỚP-DÀI-NHẤT($x$, $p$, $W$, $L$);
     - *phát bộ ba:* phát $(d,\ell,x_{p+\ell+1})$;
     - *tiến con trỏ:* $p\leftarrow p+\ell+1$.
- TÌM-KHỚP-DÀI-NHẤT($x$, $p$, $W$, $L$):
  1. Đặt $g\leftarrow\min(L,n-p-1)$, $d^*\leftarrow0$, $\ell^*\leftarrow0$.
  2. Với $d=1,\ldots,\min(W,p)$: đặt $\ell\leftarrow0$; trong khi $\ell<g$ và $x_{p+\ell+1}=x_{p+\ell+1-d}$, tăng $\ell$; nếu $\ell>\ell^*$, đặt $(d^*,\ell^*)\leftarrow(d,\ell)$.
  3. Trả $(d^*,\ell^*)$.

**Dừng.** Mỗi lượt tăng $p$ ít nhất 1 và giữ $p\le n$ vì $\ell\le n-p-1$; vòng lặp dừng khi $p=n$, sau không quá $n$ lượt.

**Trường hợp biên.** Với $p=0$, TÌM-KHỚP-DÀI-NHẤT không thử khoảng lùi nào và trả $(0,0)$, nên bộ ba đầu là $(0,0,x_1)$. Gần cuối chuỗi, $g=n-p-1$ chừa lại ký tự kế.

**Chi phí.** Mô hình: số phép so hai ký tự ở bước 2 của TÌM-KHỚP-DÀI-NHẤT, trường hợp xấu nhất.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| tìm khớp | $\tau$ | tối đa $\min(W,p)(\ell+1)$ phép so | tối đa $W\sum_t(\ell_t+1)=nW$ |
| phát bộ ba, tiến con trỏ | $\tau$ | $O(1)$ | $O(\tau)$ |
:::

::: example Ví dụ 11.3 (Ba bộ ba đầu của chuỗi aacaacabcabaaac)
**Dữ kiện.** $x=$ `aacaacabcabaaac`, $n=15$, $W=6$, $L=4$.

**Lượt 1, $p=0$.** Không có khoảng lùi để thử, nên bộ ba là $(0,0,\mathrm a)$ và $p=1$.

**Lượt 2, $p=1$.** *Tìm khớp:* $g=4$; với $d=1$, $x_2=x_1=\mathrm a$ rồi $x_3=\mathrm c\ne x_2$, nên $\ell=1$. *Phát bộ ba* $(1,1,x_3)=(1,1,\mathrm c)$. *Tiến con trỏ:* $p=3$.

**Lượt 3, $p=3$.** *Tìm khớp* với $g=4$ và ba khoảng lùi:

| $d$ | Các phép so | $\ell$ |
|---|---|---|
| 1 | $x_4=\mathrm a$ khác $x_3=\mathrm c$ | 0 |
| 2 | $x_4=x_2=\mathrm a$; $x_5=\mathrm a$ khác $x_3=\mathrm c$ | 1 |
| 3 | $x_4=x_1$, $x_5=x_2$, $x_6=x_3$, $x_7=x_4$; dừng vì $\ell=g$ | 4 |

Khoảng lùi $d=3$ cho đoạn khớp dài nhất. *Phát bộ ba* $(3,4,x_8)=(3,4,\mathrm b)$. *Tiến con trỏ:* $p=8$.

**Kết luận.** Ba bộ ba mô tả $1+2+5=8$ ký tự đầu `aacaacab`; bộ ba thứ ba tốn cùng số bit như bộ ba đầu nhưng mô tả năm ký tự.
:::

Bộ giải mã không so khớp: nó đọc bộ ba, chép theo Bổ đề 11.4, rồi viết ký tự kế.

::: algorithm Thuật toán 11.7 (Giải mã LZ77: GIẢI-MÃ-LZ77, CHÉP-TUẦN-TỰ)
**Đầu vào.** Dãy bộ ba $(d_1,\ell_1,c_1),\ldots,(d_\tau,\ell_\tau,c_\tau)$.

**Đầu ra.** Chuỗi $y$.

**Giả thiết.** Dòng bộ ba được đóng khung và không bị hỏng trên đường truyền.

**Các bước.**

- GIẢI-MÃ-LZ77($(d_t,\ell_t,c_t)_{t=1}^{\tau}$):
  1. Đặt $y$ là chuỗi rỗng.
  2. Với $t=1,\ldots,\tau$:
     - *chép:* CHÉP-TUẦN-TỰ($y$, $d_t$, $\ell_t$);
     - *ghi ký tự kế:* nối $c_t$ vào cuối $y$.
  3. Trả $y$.
- CHÉP-TUẦN-TỰ($y$, $d$, $\ell$), với $p=\lvert y\rvert$:
  1. Nếu $\ell\ge1$ và ($d<1$ hoặc $d>p$), báo dòng hỏng và dừng.
  2. Với $j=1,\ldots,\ell$ theo thứ tự tăng, gán $y_{p+j}\leftarrow y_{p+j-d}$.

**Dừng.** Sau đúng $\tau$ lượt, hoặc khi gặp bộ ba hỏng.

**Trường hợp biên.** Bộ ba có $\ell_t=0$ chỉ ghi $c_t$. Khi $\ell_t>d_t$, các vị trí nguồn $p+j-d_t$ với $j>d_t$ là các ô vừa ghi trong cùng lần gọi CHÉP-TUẦN-TỰ.

**Chi phí.** Mô hình: số ký tự được ghi.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| chép | $\tau$ | $\ell_t$ phép ghi | $\sum_t\ell_t$ |
| ghi ký tự kế | $\tau$ | 1 phép ghi | $\tau$ |
:::

::: example Ví dụ 11.4 (Giải mã bộ ba $(3,4,\mathrm b)$ sau aac)
**Dữ kiện.** Sau hai bộ ba đầu của Ví dụ 11.3, bản giải mã là $y=$ `aac`, $p=3$. Bộ ba kế là $(3,4,\mathrm b)$.

**Chép.** CHÉP-TUẦN-TỰ($y$, 3, 4) có $1\le d=3\le p=3$ và gán lần lượt $y_4\leftarrow y_1$, $y_5\leftarrow y_2$, $y_6\leftarrow y_3$, $y_7\leftarrow y_4$, được `aacaaca`.

**Ghi ký tự kế.** Nối $\mathrm b$: $y=$ `aacaacab` $=x[1..8]$.
:::

![Giải mã (3, 4, b) sau aac: bốn phép gán y4 ← y1 tới y7 ← y4, ô nguồn y4 vừa được ghi, rồi ghi b.](img/lec-11/note-lz77-chep-chong-lan.svg)

Hàng $j=4$ của hình là bước "nguồn đã được ghi" của Bổ đề 11.4.

<!-- note-topic-id: lec-11-topic-07 -->
### 2.3 Cài đặt LZ77

Bốn hàm cài Thuật toán 11.6 và 11.7; chuỗi Python đánh chỉ số từ 0, nên $x_{p+1}$ là `x[p]`. Hàm `chep_tuan_tu` chép từng ký tự bằng `y.append(y[-d])`, theo thứ tự mà Bổ đề 11.4 yêu cầu.

```python fold
def tim_khop_dai_nhat(x, p, W, L):
    """TÌM-KHỚP-DÀI-NHẤT: trả (d, l) cho đoạn bắt đầu sau con trỏ p.

    x là chuỗi, chỉ số Python từ 0: ký tự x_{p+1} của ghi chú là x[p].
    Thử d = 1, ..., min(W, p); so tới lần đầu không khớp hoặc tới giới hạn.
    Hòa thì giữ d nhỏ nhất; không khớp thì trả (0, 0).
    """
    gioi_han = min(L, len(x) - p - 1)      # chừa ký tự kế
    d_tot, l_tot = 0, 0
    for d in range(1, min(W, p) + 1):
        l = 0
        while l < gioi_han and x[p + l] == x[p + l - d]:
            l += 1                           # nguồn x[p+l-d] có thể nằm sau con trỏ
        if l > l_tot:
            d_tot, l_tot = d, l
    return d_tot, l_tot
```

```python fold
def ma_hoa_lz77(x, W, L):
    """MÃ-HÓA-LZ77: trả danh sách bộ ba (d, l, c)."""
    bo_ba, p = [], 0
    while p < len(x):
        d, l = tim_khop_dai_nhat(x, p, W, L)   # tìm khớp
        bo_ba.append((d, l, x[p + l]))         # phát bộ ba
        p += l + 1                             # tiến con trỏ
    return bo_ba
```

```python fold
def chep_tuan_tu(y, d, l):
    """CHÉP-TUẦN-TỰ: nối vào y (danh sách ký tự) l ký tự, mỗi ký tự lùi d.

    Chép từng ký tự theo thứ tự tăng, nên đúng cả khi l > d (Bổ đề 11.4).
    """
    if l > 0 and not 1 <= d <= len(y):
        raise ValueError("khoảng lùi không hợp lệ")
    for _ in range(l):
        y.append(y[-d])                      # y[-d] có thể vừa được ghi ở vòng trước
```

```python fold
def giai_ma_lz77(bo_ba):
    """GIẢI-MÃ-LZ77: trả chuỗi tái tạo từ danh sách bộ ba."""
    y = []
    for d, l, c in bo_ba:
        chep_tuan_tu(y, d, l)                # chép
        y.append(c)                          # ghi ký tự kế
    return "".join(y)
```

Gọi `ma_hoa_lz77("aacaacabcabaaac", 6, 4)` cho năm bộ ba `(0, 0, 'a'), (1, 1, 'c'), (3, 4, 'b'), (3, 3, 'a'), (1, 2, 'c')`, và `giai_ma_lz77` trả lại đúng chuỗi.

<!-- note-topic-id: lec-11-topic-08 -->
### 2.4 Tính đúng và chi phí

Tính đúng của LZ77 gồm hai khẳng định: bộ mã hóa chỉ phát bộ ba hợp lệ, và bộ giải mã dựng lại đúng đoạn mà mỗi bộ ba hợp lệ mô tả.

::: theorem Định lý 11.8 (LZ77 khôi phục đúng)
**Giả thiết.** $x\in\Sigma^n$, $n\ge0$; $W,L\ge1$; $(d_t,\ell_t,c_t)_{t=1}^{\tau}$ là dãy bộ ba mà bộ ba thứ $t$ hợp lệ tại $p_t$ theo Định nghĩa 11.5, với $p_1=0$, $p_{t+1}=p_t+\ell_t+1$ và $p_{\tau+1}=n$; Thuật toán 11.7 giải dãy đó.

**Kết luận.** (a) Thuật toán 11.6 phát một dãy như vậy. (b) Thuật toán 11.7 trả về $y=x$.
:::

::: proof
**Bộ mã hóa phát bộ ba hợp lệ.** Bất biến của MÃ-HÓA-LZ77: trước mỗi lượt, các bộ ba đã phát lần lượt hợp lệ tại $p_1,\ldots$ và mô tả nối tiếp đúng $x[1..p]$.

- *Khởi tạo:* với $p=0$, dãy rỗng mô tả đoạn rỗng.
- *Duy trì:* TÌM-KHỚP-DÀI-NHẤT chỉ thử $d\le\min(W,p)$, chỉ tăng $\ell$ khi $x_{p+\ell+1}=x_{p+\ell+1-d}$, và giữ $\ell\le g=\min(L,n-p-1)$; nếu không $d$ nào khớp, nó trả $(0,0)$. Vậy bộ ba $(d,\ell,x_{p+\ell+1})$ thỏa ba điều kiện của Định nghĩa 11.5 tại $p$, và sau bước *tiến con trỏ* bất biến đúng với $p+\ell+1$.
- *Kết thúc:* vòng lặp dừng khi $p=n$, nên dãy đã phát có $p_{\tau+1}=n$. Đó là (a).

**Bộ giải mã dựng đúng.** Bất biến của GIẢI-MÃ-LZ77: trước lượt $t$, $y=x[1..p_t]$.

- *Khởi tạo:* $y$ rỗng và $p_1=0$.
- *Duy trì:* giả sử $y=x[1..p_t]$. Nếu $\ell_t\ge1$, bộ ba hợp lệ cho $1\le d_t\le p_t$ và $x_{p_t+j}=x_{p_t+j-d_t}$ với $j\le\ell_t$, nên CHÉP-TUẦN-TỰ không báo hỏng, và Bổ đề 11.4 cho $y=x[1..p_t+\ell_t]$; nếu $\ell_t=0$, bước *chép* không làm gì. Bước *ghi ký tự kế* nối $c_t=x_{p_t+\ell_t+1}$, nên $y=x[1..p_{t+1}]$.
- *Kết thúc:* sau lượt $\tau$, $y=x[1..p_{\tau+1}]=x$. Đó là (b). $\square$
:::

Phần (b) chỉ dùng tính hợp lệ của từng bộ ba, nên mọi bộ mã hóa phát bộ ba hợp lệ, kể cả bộ mã hóa không tham lam, dùng được cùng bộ giải mã.

::: proposition Mệnh đề 11.9 (Chi phí của LZ77)
**Giả thiết.** $x\in\Sigma^n$ với $n\ge1$, $\lvert\Sigma\rvert=256$; Thuật toán 11.6 phát $\tau$ bộ ba; mỗi trường của bộ ba được ghi với độ rộng cố định. Mô hình: đếm phép so hai ký tự khi mã hóa, phép ghi một ký tự khi giải mã.

**Kết luận.**

- (a) $1+\lceil(n-1)/(L+1)\rceil\le\tau\le n$.
- (b) Lượt $t$ của Thuật toán 11.6 dùng không quá $\min(W,p_t)(\ell_t+1)\le W(L+1)$ phép so, và cả thuật toán dùng không quá $nW$ phép so.
- (c) Thuật toán 11.7 dùng đúng $n$ phép ghi.
- (d) Bộ mã hóa giữ $W+L+1$ ký tự (lịch sử, vùng nhìn trước, ký tự kế); bộ giải mã giữ $W$ ký tự.
- (e) Mỗi bộ ba tốn $\lceil\log_2W\rceil+\lceil\log_2(L+1)\rceil+8$ bit.
:::

::: proof
**Số bộ ba.** Bộ ba đầu có $p=0$ nên mô tả đúng một ký tự; mỗi bộ ba sau mô tả từ 1 tới $L+1$ ký tự. Tổng các đoạn là $n$, nên $1+(\tau-1)(L+1)\ge n$ và $\tau\le n$. Đó là (a).

**Phép so.** Ở lượt $t$, TÌM-KHỚP-DÀI-NHẤT thử tối đa $\min(W,p_t)$ khoảng lùi. Với mỗi khoảng lùi, mỗi phép so khớp tăng $\ell$, và $\ell$ không vượt độ dài $\ell_t$ được chọn, nên có tối đa $\ell_t$ phép so khớp và một phép so hỏng. Cộng theo $t$, với tổng các đoạn $\sum_t(\ell_t+1)=n$ như ở (a), được tổng không quá $nW$. Đó là (b).

**Phép ghi.** Lượt $t$ của Thuật toán 11.7 ghi $\ell_t+1$ ký tự, và $\sum_t(\ell_t+1)=p_{\tau+1}=n$. Đó là (c).

**Bộ nhớ.** Bộ mã hóa chỉ đọc lịch sử, vùng nhìn trước và ký tự kế; bộ giải mã chỉ đọc lại $W$ ký tự cuối. Đó là (d).

**Số bit.** Khi $\ell\ge1$, khoảng lùi $d\in\{1,\ldots,W\}$ được ghi dưới dạng $d-1$, cần $\lceil\log_2W\rceil$ bit; khi $\ell=0$, trường này ghi 0. Độ dài $\ell\in\{0,\ldots,L\}$ cần $\lceil\log_2(L+1)\rceil$ bit (Bài 08, Mục 1.3), ký tự cần 8 bit. Đó là (e). $\square$
:::

Cận dưới của (a) đạt khi $x$ là một ký tự lặp lại: từ $p=1$, khoảng lùi $d=1$ luôn khớp tới giới hạn; 100 chữ A với $L=15$ cho $1+\lceil99/16\rceil=8$ bộ ba. Khi mỗi byte khác $W$ byte đứng trước nó, $\tau=n$, dòng nén dài hơn chuỗi gốc, và mọi khoảng lùi hỏng ở phép so đầu, nên số phép so là $\sum_{p=0}^{n-2}\min(W,p)$, gần $nW$ khi $n\gg W$.

Trên chuỗi của Ví dụ 11.3, năm bộ ba của Thuật toán 11.6 tốn 29 phép so và $5\cdot14=70$ bit theo (e), so với $120$ bit thô. Tổng các cận từng lượt $\min(W,p_t)(\ell_t+1)$ của Mệnh đề 11.9(b) là $0+2+15+24+18=59$, chặt hơn cận $nW=15\cdot6=90$. LZ77 chỉ có lợi khi các bộ ba trung bình mô tả hơn $14/8=1{,}75$ ký tự; ở đây chúng mô tả $15/5=3$ ký tự.

::: remark Nhận xét 11.10 (Trong thực hành: tìm khớp bằng bảng băm trong DEFLATE)
Bộ nén DEFLATE thay bước *tìm khớp* bằng một bảng băm chuỗi (chained hash table) với khóa là mỗi dãy 3 byte, và cắt các danh sách quá dài (RFC 1951, §4); phép cắt có thể bỏ sót đoạn khớp dài nhất, nhưng Định lý 11.8(b) vẫn áp dụng vì mỗi tham chiếu vẫn hợp lệ. Biến thể LZSS ghi mỗi đơn vị bằng 1 bit cờ rồi một ký tự rời 8 bit hoặc một cặp gồm khoảng lùi 12 bit và độ dài 4 bit (Nelson và Gailly 1996, Chương 8). DEFLATE cũng phát xen kẽ ký tự rời và cặp (độ dài, khoảng lùi), nhưng mã chúng bằng mã Huffman (RFC 1951, §3.2.5).
:::

::: exercise Bài tập 11.2 (Số bit của một bộ ba và điểm hòa vốn)
Một cấu hình dùng cửa sổ $W=4\,096$ byte và độ dài khớp tối đa $L=15$; một cấu hình lớn hơn dùng $W=65\,536$ và $L=1\,023$ (Nelson và Gailly 1996, Chương 8, Chương 9). (a) Tính số bit một bộ ba theo Mệnh đề 11.9(e) cho hai cấu hình. (b) Với mỗi cấu hình, các bộ ba phải mô tả trung bình hơn bao nhiêu ký tự thì dòng nén ngắn hơn chuỗi gốc? (c) Theo Mệnh đề 11.9(b), cận $W(L+1)$ phép so mỗi lượt và cận $nW$ phép so cả chuỗi tăng bao nhiêu lần khi chuyển từ cấu hình nhỏ sang cấu hình lớn?
:::

::: hint
Dòng nén ngắn hơn khi số bit mỗi bộ ba nhỏ hơn 8 nhân số ký tự trung bình mà một bộ ba mô tả.
:::

::: solution
**Câu (a).** Cấu hình nhỏ: $12+\lceil\log_216\rceil+8=12+4+8=24$ bit. Cấu hình lớn: $16+\lceil\log_21\,024\rceil+8=16+10+8=34$ bit.

**Câu (b).** Gọi $\lambda$ là số ký tự trung bình một bộ ba mô tả. Cần $24<8\lambda$, tức $\lambda>3$ ký tự mỗi bộ ba, với cấu hình nhỏ; cần $34<8\lambda$, tức $\lambda>4{,}25$, với cấu hình lớn.

**Câu (c).** Cận mỗi lượt tăng $\dfrac{65\,536\cdot1\,024}{4\,096\cdot16}=16\cdot64=1\,024$ lần. Cận $nW$ chỉ phụ thuộc cửa sổ nên tăng $16$ lần.
:::

**Câu hỏi tự kiểm tra.**

1. Bước "nguồn đã được ghi" trong chứng minh Bổ đề 11.4 dùng $d\ge1$. Với $d=0$, phép gán $y_{p+1}\leftarrow y_{p+1-d}$ đọc ô nào, và vì sao kết luận hỏng?
2. Với $W=6$ và $L=4$, chạy Thuật toán 11.6 trên `abababab`. Vì sao bộ ba cuối có $\ell=0$ dù ký tự cuối lặp lại một ký tự trong cửa sổ?

::: solution Lời giải câu hỏi tự kiểm tra
1. Với $d=0$, phép gán đọc chính ô $y_{p+1}$, ô chưa được ghi, nên giá trị chép không xác định; bất đẳng thức $p+j-d\le p+j-1$ cần $d\ge1$.
2. Dãy bộ ba là $(0,0,\mathrm a)$, $(0,0,\mathrm b)$, $(2,4,\mathrm a)$, $(0,0,\mathrm b)$. Ở $p=1$, $d=1$ so $x_2=\mathrm b$ với $x_1=\mathrm a$, không khớp. Ở $p=2$, $d=2$ khớp đủ $g=4$ ký tự $x[3..6]$, ký tự kế là $x_7=\mathrm a$. Ở $p=7$, $g=\min(4,8-7-1)=0$: ký tự cuối phải đi làm ký tự kế, nên bộ ba là $(0,0,x_8)$.
:::

LZ77 khôi phục đúng chuỗi (Định lý 11.8) với bộ nhớ $W+L+1$ ký tự, nhưng chỉ dùng lại được cụm còn nằm trong $W$ ký tự cuối, như tên "Jacob Ziv" lặp cách nhau nhiều chương sách. Tăng cửa sổ từ $4\,096$ lên $65\,536$ thêm 4 bit cho trường khoảng lùi của mọi bộ ba và tăng cận $nW$ 16 lần.

## 3. Từ điển cụm LZ78 và từ điển nạp sẵn LZW

Cần nén chuỗi `aabaacabcabcb` ($n=13$, $104$ bit thô) khi mỗi phía chỉ giữ một từ điển tối đa $M$ mục, và một cụm đã vào từ điển được dùng lại ở mọi khoảng cách. Trên chuỗi này, các lần lặp của `ab`, `abc` cách lần trước 3 hoặc 5 ký tự. Với $L=4$, LZ77 cho:

| Cửa sổ | Số bộ ba | Bộ ba có $\ell=0$ | Bit mỗi bộ ba | Tổng |
|---:|---:|---:|---:|---:|
| $W=2$ | 10 | 7 | $1+3+8=12$ | 120 bit |
| $W=6$ | 5 | 1 | $3+3+8=14$ | 70 bit |
| $W=4\,096$ | 5 | 1 | $12+3+8=23$ | 115 bit |

Với $W=2$ và $W=4\,096$, dòng nén dài hơn chuỗi gốc.

<!-- note-topic-id: lec-11-topic-09 -->
### 3.1 Từ điển cụm LZ78

LZ78 bỏ cửa sổ và giữ một danh sách các cụm đã gặp, mỗi cụm mang một mã. Bộ mã hóa kéo dài cụm hiện tại chừng nào cụm còn trong danh sách; ký tự làm cụm ra khỏi danh sách được phát cùng mã của cụm, và cụm nối ký tự ấy thành mục mới. Bộ giải mã thêm đúng mục đó sau mỗi cặp, nên dựng lại cùng danh sách mà không cần truyền nó.

::: definition Định nghĩa 11.11 (Từ điển cụm, cặp LZ78 và cây từ điển)
- Một **từ điển cụm** là ánh xạ $D$ từ tập mã $\{0,1,\ldots,\lvert D\rvert-1\}$ vào các chuỗi trên $\Sigma$, với $D[0]$ là chuỗi rỗng.
- Một **cặp** LZ78 là $(i,c)$ với $0\le i<\lvert D\rvert$ và $c\in\Sigma$; cặp mô tả chuỗi $D[i]\,c$, và sau cặp cả hai phía **thêm mục** $D[\lvert D\rvert]\leftarrow D[i]\,c$. Cặp cuối của dòng có thể là $(i,\texttt{EOS})$; cặp đó mô tả $D[i]$ và không thêm mục.
- **Cây từ điển** (dictionary tree, còn gọi là trie) có các nút là các mã, gốc là mã 0; mục $j$ thêm từ cặp $(i,c)$ là con của nút $i$ qua cạnh nhãn $c$.
:::

Mỗi mục mới là một mục đã có nối thêm một ký tự, nên cụm của nút $j$ là dãy nhãn cạnh trên đường từ gốc tới $j$. Cặp không cần trường độ dài, vì độ dài của $D[i]$ xác định bởi mã $i$.

::: algorithm Thuật toán 11.12 (LZ78: MÃ-HÓA-LZ78, GIẢI-MÃ-LZ78, TRA-CON, THÊM-NÚT, ĐỌC-CỤM)
**Đầu vào.** Mã hóa: chuỗi $x=x_1\cdots x_n$. Giải mã: dãy cặp $(i_1,c_1),\ldots,(i_\tau,c_\tau)$.

**Đầu ra.** Mã hóa: dãy cặp; chỉ cặp cuối có thể chứa `EOS`. Giải mã: chuỗi $y$.

**Giả thiết.** Từ điển không bị giới hạn số mục; mỗi nút $j\ge1$ lưu (mã cha, ký tự); dòng cặp được đóng khung.

**Các bước.**

- MÃ-HÓA-LZ78($x$):
  1. Đặt $D$ chỉ gồm $D[0]$ rỗng; nút hiện tại $i\leftarrow0$.
  2. Với mỗi ký tự $c=x_1,\ldots,x_n$:
     - *tra con:* $j\leftarrow$ TRA-CON($i$, $c$); nếu có $j$, đặt $i\leftarrow j$;
     - nếu không có: *phát cặp* $(i,c)$, *thêm nút* THÊM-NÚT($i$, $c$), rồi đặt $i\leftarrow0$.
  3. Nếu $i\ne0$, phát $(i,\texttt{EOS})$.
- GIẢI-MÃ-LZ78($(i_t,c_t)_{t=1}^{\tau}$):
  1. Đặt $D$ chỉ gồm $D[0]$ rỗng, $y$ rỗng.
  2. Với $t=1,\ldots,\tau$: nếu $i_t\ge\lvert D\rvert$, báo dòng hỏng; *đọc cụm:* $w\leftarrow$ ĐỌC-CỤM($i_t$); nếu $c_t=\texttt{EOS}$, nối $w$ vào $y$ và dừng; nếu không, nối $w\,c_t$ vào $y$ và *thêm nút* THÊM-NÚT($i_t$, $c_t$).
  3. Trả $y$.
- TRA-CON($i$, $c$): trả mã của con của nút $i$ qua cạnh $c$, hoặc "không có"; tra trong một bảng băm với khóa $(i,c)$.
- THÊM-NÚT($i$, $c$): cấp mã $\lvert D\rvert$ cho nút mới, lưu (cha $i$, ký tự $c$), ghi khóa $(i,c)$ vào bảng băm.
- ĐỌC-CỤM($i$): đi từ nút $i$ lên gốc theo mã cha, ghi các ký tự gặp trên đường, rồi đảo thứ tự.

**Dừng.** Mã hóa sau $n$ lượt; giải mã sau $\tau$ cặp, ở cặp `EOS` hoặc khi gặp mã không tồn tại.

**Trường hợp biên.** Ký tự chưa từng gặp luôn cho cặp $(0,c)$. Khi chuỗi kết thúc ngay sau một cặp thường, $i=0$ và không có cặp `EOS`.

**Chi phí.** Mô hình: số lần tra con, thêm nút và ghi ký tự.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| tra con | $n$ | 1 phép tra | $n$ phép tra |
| phát cặp, thêm nút | $\tau$ | 1 phép thêm | $\tau$ phép thêm |
| đọc cụm và nối vào $y$ | $\tau$ | $\lvert D[i_t]\rvert+1$ phép ghi | $n$ phép ghi |
:::

::: example Ví dụ 11.5 (LZ78 trên sáu ký tự đầu của aabaacabcabcb)
**Dữ kiện.** $x=$ `aabaacabcabcb`; từ điển ban đầu chỉ có mã 0, chuỗi rỗng.

**Mã hóa.** Mỗi hàng là một lượt của MÃ-HÓA-LZ78:

| $c$ | TRA-CON($i$, $c$) | Cặp phát | Mục thêm | $i$ sau lượt |
|---|---|---|---|---|
| $x_1=\mathrm a$ | (0, a): không có | $(0,\mathrm a)$ | 1 = `a` | 0 |
| $x_2=\mathrm a$ | (0, a): mã 1 | | | 1 |
| $x_3=\mathrm b$ | (1, b): không có | $(1,\mathrm b)$ | 2 = `ab` | 0 |
| $x_4=\mathrm a$ | (0, a): mã 1 | | | 1 |
| $x_5=\mathrm a$ | (1, a): không có | $(1,\mathrm a)$ | 3 = `aa` | 0 |
| $x_6=\mathrm c$ | (0, c): không có | $(0,\mathrm c)$ | 4 = `c` | 0 |

**Giải mã.** Với mỗi cặp, ĐỌC-CỤM rồi THÊM-NÚT: $(0,\mathrm a)$ xuất `a`, thêm 1 = `a`; $(1,\mathrm b)$ đọc $D[1]=$ `a`, xuất `ab`, thêm 2 = `ab`; $(1,\mathrm a)$ xuất `aa`; $(0,\mathrm c)$ xuất `c`.

**Kết luận.** Bản giải mã là `aabaac` $=x[1..6]$, và bốn mục bộ giải mã thêm trùng bốn mục bộ mã hóa thêm.
:::

![Cây từ điển LZ78 sau bốn cặp đầu: gốc 0, nút 1 = a, 2 = ab, 3 = aa, 4 = c.](img/lec-11/note-lz78-cay.svg)

Bộ mã hóa đi xuống cây khi đọc ký tự; ĐỌC-CỤM(2) đi lên gốc, gặp $\mathrm b$, $\mathrm a$, đảo lại thành `ab`.

Thuật toán 11.12 được cài bằng bốn hàm; mỗi nút lưu (cha, ký tự), và bảng băm `con` cho TRA-CON với khóa $(i,c)$.

```python fold
def tao_tu_dien():
    """Từ điển cụm rỗng: nút 0 là chuỗi rỗng; mỗi nút j lưu (cha, ký tự)."""
    return {"nut": [(None, "")], "con": {}}


def tra_con(td, i, c):
    """TRA-CON: mã con của nút i qua cạnh c, hoặc None."""
    return td["con"].get((i, c))


def them_nut(td, i, c):
    """THÊM-NÚT: cấp mã mới cho cụm D[i] c, làm con của i qua c."""
    j = len(td["nut"])
    td["nut"].append((i, c))
    td["con"][(i, c)] = j
    return j


def doc_cum(td, i):
    """ĐỌC-CỤM: đi từ nút i lên gốc, đảo thứ tự các ký tự."""
    ky_tu = []
    while i != 0:
        i, c = td["nut"][i]
        ky_tu.append(c)
    return "".join(reversed(ky_tu))
```

```python fold
def ma_hoa_lz78(x):
    """MÃ-HÓA-LZ78: trả danh sách cặp (i, c); cặp cuối có thể là (i, "EOS")."""
    td, i, cap = tao_tu_dien(), 0, []
    for c in x:
        j = tra_con(td, i, c)                # tra con
        if j is not None:
            i = j                            # đi xuống cây
        else:
            cap.append((i, c))               # phát cặp
            them_nut(td, i, c)               # thêm nút
            i = 0
    if i != 0:
        cap.append((i, "EOS"))
    return cap
```

```python fold
def giai_ma_lz78(cap):
    """GIẢI-MÃ-LZ78: trả chuỗi tái tạo từ danh sách cặp."""
    td, y = tao_tu_dien(), []
    for i, c in cap:
        if i >= len(td["nut"]):
            raise ValueError("mã chưa có trong từ điển")
        w = doc_cum(td, i)                   # đọc cụm
        if c == "EOS":
            y.append(w)
            break
        y.append(w + c)
        them_nut(td, i, c)                   # thêm nút, như bộ mã hóa
    return "".join(y)
```

Gọi `ma_hoa_lz78("aabaacabcabcb")` cho sáu cặp `(0, 'a'), (1, 'b'), (1, 'a'), (0, 'c'), (2, 'c'), (5, 'b')`.

Tính đúng của LZ78 dựa trên một bất biến của từ điển: hai phía luôn có cùng từ điển trước mỗi cặp.

::: theorem Định lý 11.13 (Đồng bộ từ điển và khôi phục đúng của LZ78)
**Giả thiết.** $x\in\Sigma^n$; dãy cặp $(i_t,c_t)_{t=1}^{\tau}$ do MÃ-HÓA-LZ78 sinh từ $x$ được giải bằng GIẢI-MÃ-LZ78; $p_t$ là số ký tự mà $t$ cặp đầu mô tả, $p_0=0$.

**Kết luận.** Với mọi $t=0,\ldots,\tau$, sau cặp thứ $t$, hai từ điển có cùng số mục và cùng cụm ở mỗi mã, và $y=x[1..p_t]$; nói riêng, khi dừng $y=x$.
:::

::: proof
Quy nạp theo $t$; với $t=0$, hai từ điển chỉ có chuỗi rỗng và $y$ rỗng. Giả sử khẳng định đúng sau cặp $t-1$. Bất biến của MÃ-HÓA-LZ78 là $D[i]$ bằng đoạn đã đọc kể từ vị trí $p_{t-1}$, vì mỗi lần đi xuống cây nối đúng ký tự vừa đọc; nên $x[p_{t-1}+1..p_t]=D[i_t]\,c_t$ (với cặp `EOS`, đoạn đó là $D[i_t]$). Theo giả thiết quy nạp, mã $i_t$ có trong từ điển của bộ giải mã với cùng cụm, nên ĐỌC-CỤM($i_t$) trả $D[i_t]$ và bộ giải mã nối đúng đoạn đó vào $y$. Hai phía cùng gọi THÊM-NÚT($i_t$, $c_t$) với cùng mã mới $\lvert D\rvert$, nên hai từ điển vẫn trùng nhau. $\square$
:::

::: proposition Mệnh đề 11.14 (Chi phí của LZ78)
**Giả thiết.** $x\in\Sigma^n$ với $\lvert\Sigma\rvert=256$; MÃ-HÓA-LZ78 phát $\tau$ cặp, với $\tau+1\le M$; TRA-CON và THÊM-NÚT dùng bảng băm với khóa (mã cha, ký tự), dưới giả thiết băm đều và hệ số tải hằng.

**Kết luận.**

- (a) $\tau\le n$.
- (b) Mã hóa tốn $n$ phép tra con và không quá $\tau$ phép thêm, thời gian kỳ vọng $O(n)$; nếu mỗi nút giữ danh sách con thay cho bảng băm, xấu nhất là $O(n\lvert\Sigma\rvert)$ phép so.
- (c) Giải mã tốn đúng $n$ phép ghi ký tự và $O(\tau)$ phép thêm, tức $O(n)$.
- (d) Mỗi cặp tốn $\lceil\log_2M\rceil+9$ bit: trường ký tự nhận 257 giá trị, kể cả `EOS`.
:::

::: proof
Các cụm khác rỗng của các cặp nối lại thành $x$, nên $\tau\le n$. Mỗi ký tự gây đúng một phép tra con, mỗi cặp thường một phép thêm, và mỗi phép tốn kỳ vọng $O(1)$ dưới giả thiết băm đều; với danh sách con, một phép tra so với tối đa $\lvert\Sigma\rvert$ con. ĐỌC-CỤM($i_t$) đi $\lvert D[i_t]\rvert$ bước, nên tổng phép ghi bằng tổng độ dài các đoạn, tức $n$. Từ điển có tối đa $\tau+1\le M$ mục, nên mã nhận tối đa $M$ giá trị; ký tự nhận $257$ giá trị, cần $\lceil\log_2M\rceil$ và $\lceil\log_2257\rceil=9$ bit (Bài 08, Mục 1.3). $\square$
:::

LZ78 dùng $n$ phép tra con, thời gian kỳ vọng $O(n)$, so với cận $nW$ phép so của LZ77. Trên `aabaacabcabcb`, LZ78 tốn 13 phép tra con và sáu cặp với $M=8$ tốn $6\cdot12=72$ bit mà không giữ văn bản nào, so với 120 bit của LZ77 với $W=2$. Mỗi cặp vẫn mang một ký tự thô: với $M=4\,096$, cặp $21$ bit có 9 bit là ký tự và chỉ có lợi khi mô tả hơn $21/8=2{,}625$ ký tự.

<!-- note-topic-id: lec-11-topic-10 -->
### 3.2 Từ điển nạp sẵn LZW

LZW giữ cách dựng từ điển của LZ78 nhưng bỏ trường ký tự: từ điển được nạp sẵn 256 cụm một byte, mã $0,\ldots,255$ là chính giá trị byte, nên bộ mã hóa chỉ phát mã cụm. Ký tự phá khớp trở thành ký tự đầu của cụm kế, nên bộ giải mã chậm một mục: mục mới chỉ biết được khi đã đọc mã kế. Ký hiệu $\operatorname{first}(s)$ là ký tự đầu của chuỗi $s$.

::: definition Định nghĩa 11.15 (Từ điển nạp sẵn và mã kế tiếp)
- **Từ điển nạp sẵn** (preloaded dictionary) LZW ban đầu có $D[k]$ là ký tự mang giá trị byte $k$, với $k=0,\ldots,255$.
- **Mã kế tiếp** $\texttt{next\_code}$ là mã chưa cấp nhỏ nhất, ban đầu 256. Mỗi lần **thêm mục** $s$, hai phía gán $D[\texttt{next\_code}]\leftarrow s$ rồi tăng $\texttt{next\_code}$; mục mới luôn có dạng $D[k]\,c$ với $k<\texttt{next\_code}$ và $c\in\Sigma$.
:::

Hai phía gọi là đồng bộ khi chúng giữ cùng các mục ở cùng mã. Phi ví dụ: một bộ giải mã thêm mục ngay khi đọc mã đầu 97 phải thêm $256=\mathrm a$ nối ký tự kế, ký tự nó chưa đọc tới, nên không giữ được mục 256 của bộ mã hóa.

::: algorithm Thuật toán 11.16 (Mã hóa LZW: MÃ-HÓA-LZW, TRA-CỤM, THÊM-MỤC)
**Đầu vào.** Chuỗi $x=x_1\cdots x_n$ trên $\Sigma$, $n\ge1$.

**Đầu ra.** Dãy mã $k_1,\ldots,k_\tau$.

**Giả thiết.** Từ điển không đầy; dòng mã được đóng khung bằng số mã $\tau$.

**Các bước.**

- MÃ-HÓA-LZW($x$):
  1. Nạp sẵn $D$ theo Định nghĩa 11.15; cụm hiện tại $w\leftarrow x_1$.
  2. Với mỗi ký tự $c=x_2,\ldots,x_n$:
     - *tra cụm:* nếu TRA-CỤM($w$, $c$) có, đặt $w\leftarrow w\,c$;
     - nếu không có: *phát mã* của $w$; *thêm mục* THÊM-MỤC($w$, $c$); đặt $w\leftarrow c$.
  3. Phát mã của $w$.
- TRA-CỤM($w$, $c$): trả mã của cụm $w\,c$ nếu có trong $D$; tra trong bảng băm với khóa (mã của $w$, $c$).
- THÊM-MỤC($w$, $c$): $D[\texttt{next\_code}]\leftarrow w\,c$, ghi khóa (mã của $w$, $c$), tăng $\texttt{next\_code}$.

**Dừng.** Sau $n-1$ lượt *tra cụm*.

**Chi phí.** Mô hình: số lần tra cụm và thêm mục.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| tra cụm | $n-1$ | 1 phép tra | $n-1$ phép tra |
| phát mã, thêm mục | $\tau-1$ | 1 phép thêm | $\tau-1$ phép thêm |
:::

::: algorithm Thuật toán 11.17 (Giải mã LZW: GIẢI-MÃ-LZW)
**Đầu vào.** Dãy mã $k_1,\ldots,k_\tau$, $\tau\ge1$.

**Đầu ra.** Chuỗi $y$.

**Giả thiết.** Dòng mã do Thuật toán 11.16 sinh và không bị hỏng.

**Các bước.**

1. Nạp sẵn $D$; $w\leftarrow D[k_1]$; $y\leftarrow w$.
2. Với $t=2,\ldots,\tau$, đặt $k\leftarrow k_t$:
   - *mã đã có:* nếu $k<\texttt{next\_code}$, đặt $e\leftarrow D[k]$;
   - *mã chưa có:* nếu $k=\texttt{next\_code}$, đặt $e\leftarrow w\,\operatorname{first}(w)$;
   - nếu $k>\texttt{next\_code}$, báo dòng hỏng và dừng;
   - *xuất:* nối $e$ vào $y$;
   - *thêm mục:* THÊM-MỤC($w$, $\operatorname{first}(e)$); đặt $w\leftarrow e$.
3. Trả $y$.

**Dừng.** Sau $\tau-1$ lượt đọc mã, hoặc khi gặp mã hỏng.

**Trường hợp biên.** Mã đầu tiên luôn là một byte, vì cụm đầu của bộ mã hóa là $x_1$; mục đầu tiên được thêm ở lượt $t=2$.

**Chi phí.** Mô hình: số ký tự được ghi; mỗi lượt ghi $\lvert e\rvert$ ký tự ra $y$ và $\lvert w\rvert+1$ ký tự cho mục mới, tổng $O(n)$ khi mục mới được lưu dạng (mã của $w$, ký tự).
:::

::: example Ví dụ 11.6 (LZW trên chuỗi aabaacabcabcb)
**Dữ kiện.** $x=$ `aabaacabcabcb`, $n=13$; mã byte $\mathrm a=97$, $\mathrm b=98$, $\mathrm c=99$; $\texttt{next\_code}=256$.

**Mã hóa.** Mỗi hàng là một lần *phát mã*; cột $c$ là ký tự làm TRA-CỤM thất bại:

| $w$ | $c$ | Mã phát | Mục thêm |
|---|---|---|---|
| `a` | $\mathrm a$ | 97 | 256 = `aa` |
| `a` | $\mathrm b$ | 97 | 257 = `ab` |
| `b` | $\mathrm a$ | 98 | 258 = `ba` |
| `aa` | $\mathrm c$ | 256 | 259 = `aac` |
| `c` | $\mathrm a$ | 99 | 260 = `ca` |
| `ab` | $\mathrm c$ | 257 | 261 = `abc` |
| `ca` | $\mathrm b$ | 260 | 262 = `cab` |
| `b` | $\mathrm c$ | 98 | 263 = `bc` |
| `c` | $\mathrm b$ | 99 | 264 = `cb` |
| `b` | (hết chuỗi) | 98 | |

**Giải mã.** Mỗi hàng là một lượt của GIẢI-MÃ-LZW; mục thêm là $w\,\operatorname{first}(e)$:

| $k$ | $e$ | Mục thêm |
|---|---|---|
| 97 | `a` | |
| 97 | `a` | 256 = `aa` |
| 98 | `b` | 257 = `ab` |
| 256 | `aa` | 258 = `ba` |
| 99 | `c` | 259 = `aac` |
| 257 | `ab` | 260 = `ca` |
| 260 | `ca` | 261 = `abc` |
| 98 | `b` | 262 = `cab` |
| 99 | `c` | 263 = `bc` |
| 98 | `b` | 264 = `cb` |

**Kết luận.** Nối cột $e$ được `aabaacabcabcb`. Mục 256 được bộ mã hóa thêm khi phát mã đầu, còn bộ giải mã thêm nó ở lượt đọc mã thứ hai; ở hàng mã 260, mục 260 vừa được thêm ở lượt trước, nên mã đã có.
:::

::: example Ví dụ 11.7 (Mã chưa có trong từ điển của bộ giải mã)
**Dữ kiện.** $x=$ `abababa`. MÃ-HÓA-LZW phát $97$, $98$, $256$, $258$ và thêm $256=$ `ab`, $257=$ `ba`, $258=$ `aba`.

**Giải mã ba mã đầu.** $97$ cho $w=$ `a`. Mã $98$ đã có: $e=$ `b`, thêm $256=$ `ab`. Mã $256$ đã có: $e=$ `ab`, thêm $257=$ `ba`, $w=$ `ab`, $\texttt{next\_code}=258$.

**Mã chưa có.** Mã thứ tư là $258=\texttt{next\_code}$: bộ giải mã chưa có mục 258. Nhánh *mã chưa có* đặt $e=w\,\operatorname{first}(w)=$ `ab`·`a` $=$ `aba`, xuất `aba` và thêm $258=$ `aba`.

**Kết luận.** $y=$ `a`·`b`·`ab`·`aba` $=$ `abababa`. Mã 258 đến khi bộ giải mã mới có tới mục 257 vì bộ mã hóa dùng mục 258 ngay ở lần phát mã sau khi thêm nó.
:::

![LZW trên abababa: bộ giải mã thêm mỗi mục chậm một cột so với bộ mã hóa; mã cuối 258 bằng next_code, giải thành aba.](img/lec-11/note-lzw-ma-chua-co.svg)

Mũi tên chéo trên hình cho thấy mỗi mục đến bộ giải mã chậm một cột; ở cột cuối, mã 258 đến cùng lúc với mục của chính nó.

Thuật toán 11.16 và 11.17 ứng với hai hàm sau. Bộ mã hóa giữ `w` là mã của cụm hiện tại, và bảng băm `D` chứa các mục từ 256 với khóa (mã của `w`, ký tự) của TRA-CỤM.

```python fold
def ma_hoa_lzw(x):
    """MÃ-HÓA-LZW: trả danh sách mã; mã 0..255 là các cụm một byte.

    w giữ mã của cụm hiện tại; D chỉ chứa các mục từ 256, khóa (mã w, c),
    nên mỗi lần TRA-CỤM là một phép tra bảng băm.
    """
    D, next_code, w, ma = {}, 256, None, []
    for c in x:
        if w is None:
            w = ord(c)                       # cụm một ký tự, có sẵn
            continue
        j = D.get((w, c))                    # tra cụm
        if j is not None:
            w = j
        else:
            ma.append(w)                     # phát mã của w
            D[(w, c)] = next_code            # thêm mục
            next_code += 1
            w = ord(c)
    if w is not None:
        ma.append(w)
    return ma
```

```python fold
def giai_ma_lzw(ma):
    """GIẢI-MÃ-LZW: trả chuỗi tái tạo; xử lý mã chưa có (Ví dụ 11.7)."""
    if not ma:
        return ""
    D = {k: chr(k) for k in range(256)}
    next_code = 256
    w = D[ma[0]]
    y = [w]
    for k in ma[1:]:
        if k in D:
            e = D[k]
        elif k == next_code:                 # mã chưa có
            e = w + w[0]
        else:
            raise ValueError("dòng mã hỏng")
        y.append(e)
        D[next_code] = w + e[0]              # thêm mục chậm một bước
        next_code += 1
        w = e
    return "".join(y)
```

Gọi `ma_hoa_lzw("aabaacabcabcb")` cho `[97, 97, 98, 256, 99, 257, 260, 98, 99, 98]`; `giai_ma_lzw([97, 98, 256, 258])` dùng nhánh `elif` ở mã 258 và trả `"abababa"`.

<!-- note-topic-id: lec-11-topic-11 -->
### 3.3 Tính đúng và chi phí của LZW

Tính đúng của LZW dựa vào việc mã chưa có của Ví dụ 11.7 chỉ xảy ra ở một dạng, khôi phục được.

::: proposition Mệnh đề 11.18 (Mã chưa có trong từ điển của bộ giải mã)
**Giả thiết.** $k_1,\ldots,k_\tau$ do Thuật toán 11.16 sinh từ $x$; $w_t=D[k_t]$ là cụm mà bộ mã hóa phát ở lần thứ $t$; trước lượt $t\ge2$, bộ giải mã có đúng các mục mà bộ mã hóa thêm ở $t-2$ lần phát mã đầu, và $w=w_{t-1}$.

**Kết luận.** $k_t\le\texttt{next\_code}$ của bộ giải mã. Nếu $k_t=\texttt{next\_code}$ thì $w_t=w\,\operatorname{first}(w)$; khi đó, với $\chi=\operatorname{first}(w)$ và $w=\chi S$, chuỗi $x$ chứa đoạn liên tiếp $\chi S\chi S\chi$.
:::

::: proof
**Đếm mục.** Bộ mã hóa thêm một mục sau mỗi lần phát mã trừ lần cuối. Khi phát $k_t$, nó đã thêm $t-1$ mục, mã $256,\ldots,254+t$; bộ giải mã đã thêm $t-2$ mục, nên $\texttt{next\_code}=254+t$. Mọi mã bộ mã hóa dùng đều có trong từ điển của nó, nên $k_t\le254+t=\texttt{next\_code}$.

**Mục chưa có.** Nếu $k_t=254+t$, đó là mục bộ mã hóa thêm ngay sau lần phát $w_{t-1}$, có dạng $w_{t-1}\,c$ với $c$ là ký tự đứng ngay sau $w_{t-1}$ trong $x$, tức $c=\operatorname{first}(w_t)$. Vậy $w_t=w_{t-1}\,c$; vì $w_{t-1}$ khác rỗng, ký tự đầu của $w_t$ là ký tự đầu của $w_{t-1}$, nên $c=\operatorname{first}(w)$ và $w_t=w\,\operatorname{first}(w)$.

**Dạng chuỗi.** $w_{t-1}=\chi S$ và $w_t=\chi S\chi$ đứng liền nhau trong $x$, cho đoạn $\chi S\chi S\chi$. $\square$
:::

Ở Ví dụ 11.7, $w=$ `ab`, $\chi=\mathrm a$, $S=\mathrm b$, và đoạn $\chi S\chi S\chi=$ `ababa` nằm ở vị trí 3–7 của `abababa`. Một nhầm lẫn thường gặp là cho rằng bộ giải mã LZW luôn có sẵn mục của mã vừa đọc; theo mệnh đề, mục đó có thể chưa có, nhưng chỉ khi nó là mục kế tiếp, và nội dung của nó suy được từ $w$.

::: theorem Định lý 11.19 (LZW khôi phục đúng)
**Giả thiết.** $x\in\Sigma^n$, $n\ge1$; $k_1,\ldots,k_\tau$ do Thuật toán 11.16 sinh từ $x$ được giải bằng Thuật toán 11.17.

**Kết luận.** Thuật toán 11.17 không báo hỏng và trả $y=x$.
:::

::: proof
Quy nạp theo $t$ như chứng minh Định lý 11.13, với từ điển của bộ giải mã chậm một mục: sau lượt xử lý $k_t$, $y=w_1\cdots w_t$, $w=w_t$, và bộ giải mã có đúng $t-1$ mục đầu của bộ mã hóa. Với $t=1$, $k_1$ là một byte. Nếu $k_t<\texttt{next\_code}$, giả thiết quy nạp cho $D[k_t]=w_t$; nếu không, Mệnh đề 11.18 cho $k_t=\texttt{next\_code}$ và $e=w\,\operatorname{first}(w)=w_t$. Bộ giải mã nối $w_t$ vào $y$ và thêm $w_{t-1}\operatorname{first}(w_t)$, đúng mục thứ $t-1$ của bộ mã hóa. Khi $t=\tau$, $y=w_1\cdots w_\tau=x$. $\square$
:::

::: proposition Mệnh đề 11.20 (Chi phí của LZW)
**Giả thiết.** $x\in\Sigma^n$, $n\ge1$; Thuật toán 11.16 phát $\tau$ mã; từ điển có tối đa $M=2^b$ mục và mỗi mã ghi bằng $b$ bit; TRA-CỤM dùng bảng băm dưới giả thiết băm đều và hệ số tải hằng.

**Kết luận.** (a) $\tau\le n$. (b) Mã hóa tốn $n-1$ phép tra cụm và $\tau-1$ phép thêm, thời gian kỳ vọng $O(n)$. (c) Giải mã tốn $O(n)$ phép ghi. (d) Dòng nén dài $b\tau$ bit, ngắn hơn $8n$ bit thô khi các mã mô tả trung bình hơn $b/8$ ký tự.
:::

::: proof
Như Mệnh đề 11.14, $\tau\le n$. Vòng *tra cụm* của Thuật toán 11.16 chạy $n-1$ lần, mỗi lần một phép tra kỳ vọng $O(1)$, và thêm mục ở $\tau-1$ lần phát mã đầu. Bộ giải mã ghi mỗi ký tự của $y$ một lần, tổng $n$, và mỗi mục mới lưu dạng (mã của $w$, ký tự) tốn $O(1)$. Dòng $\tau$ mã $b$ bit ngắn hơn $8n$ khi $b\tau<8n$, tức $n/\tau>b/8$. $\square$
:::

Điểm hòa vốn là $9/8=1{,}125$ ký tự mỗi mã với $b=9$ và $1{,}5$ với $b=12$, so với $2{,}625$ ký tự mỗi cặp LZ78 với $M=4\,096$.

::: remark Nhận xét 11.21 (Trong thực hành: từ điển đầy và độ rộng mã)
Thuật toán 11.16 giả thiết từ điển không đầy. Bộ lọc `LZWDecode` của PDF dùng mã 9 tới 12 bit, mã 256 xóa bảng, 257 kết thúc, mục mới từ 258 tới 4095, và bộ mã hóa phát mã xóa bảng khi bảng đầy (ISO 32000-1, §7.4.4.2). Chương trình `compress` của UNIX xóa từ điển khi tỷ lệ nén xấu đi (Nelson và Gailly 1996, Chương 9).
:::

::: exercise Bài tập 11.3 (LZW cho chuỗi ␣WED␣WE␣WEE␣WEB␣WET)
Chuỗi gồm 19 ký tự `␣WED␣WE␣WEE␣WEB␣WET`, mã byte của `␣` là 32, $\mathrm B=66$, $\mathrm D=68$, $\mathrm E=69$, $\mathrm T=84$, $\mathrm W=87$ (Nelson và Gailly 1996, Chương 9). (a) Chạy Thuật toán 11.16, cho dãy mã và các mục thêm. (b) Giải mã dãy mã bằng Thuật toán 11.17 và chỉ ra lượt nào, nếu có, gặp mã chưa có. (c) Tính số bit với mã 9 bit.
:::

::: hint
Mục 256 là `␣W` và được dùng lại mỗi khi gặp `␣W`.
:::

::: solution
**Câu (a).** Mười hai mã $32$, $87$, $69$, $68$, $256$, $69$, $260$, $261$, $257$, $66$, $260$, $84$ và mười một mục $256=$ `␣W`, $257=$ `WE`, $258=$ `ED`, $259=$ `D␣`, $260=$ `␣WE`, $261=$ `E␣`, $262=$ `␣WEE`, $263=$ `E␣W`, $264=$ `WEB`, $265=$ `B␣`, $266=$ `␣WET`.

**Câu (b).** Các mã xuất lần lượt `␣`, `W`, `E`, `D`, `␣W`, `E`, `␣WE`, `E␣`, `WE`, `B`, `␣WE`, `T`. Không lượt nào gặp mã chưa có: chẳng hạn mã 260 ở lượt 7 đã được thêm ở lượt 6 (`␣W` nối `E`).

**Câu (c).** $12\cdot9=108$ bit so với $152$ bit thô.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 11.18, vì sao ký tự đầu của $w_t$ bằng ký tự đầu của $w_{t-1}$ khi $k_t=\texttt{next\_code}$?
2. Một bộ giải mã LZW bỏ nhánh *mã chưa có* và báo hỏng mỗi khi $k\ge\texttt{next\_code}$. Bộ giải mã đó có giải được dòng mã của chuỗi `aaaa` không?

::: solution Lời giải câu hỏi tự kiểm tra
1. Khi $k_t=\texttt{next\_code}$, cụm $w_t$ chính là mục $w_{t-1}c$ vừa được bộ mã hóa thêm, nên $w_t$ bắt đầu bằng $w_{t-1}$, và $w_{t-1}$ khác rỗng.
2. Không. MÃ-HÓA-LZW phát $97$, $256$, $97$ với $256=$ `aa`. Khi đọc $256$, bộ giải mã có $\texttt{next\_code}=256$ và chưa có mục 256, nên bộ giải mã thiếu nhánh này báo hỏng; nhánh *mã chưa có* cho $e=$ `a`·`a` $=$ `aa`.
:::

LZ78 và LZW nhớ cụm ở mọi khoảng cách với chi phí kỳ vọng $O(n)$ và tối đa $M$ mục, nhưng cả ba bộ nén của Mục 2 và Mục 3 chỉ dùng lại cụm khớp đúng từng byte. Trên ảnh chụp, trong khoảng 20 điểm ảnh liền nhau thường có một hai điểm lệch một mức xám so với lần xuất hiện trước, nên cụm khớp ngắn (Nelson và Gailly 1996, Chương 11).

## 4. Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa

Cần nén ảnh xám CHEETAH.GS, $64\,000$ điểm ảnh 8 bit, xuống ít bit nhất sao cho sai số RMS của ảnh tái tạo không vượt ngưỡng $\varepsilon$, khi bộ nén chỉ giữ vài hàng điểm ảnh và thời gian tỷ lệ với số điểm ảnh.

<!-- note-topic-id: lec-11-topic-12 -->
### 4.1 Tính chất của bài toán: mất dữ liệu là bắt buộc, biến đổi giữ sai số

Tính chất thứ nhất cho biết vì sao bài toán chỉ đòi sai số nhỏ thay vì khôi phục đúng.

::: proposition Mệnh đề 11.22 (Rút ngắn mọi ảnh buộc phải tái tạo sai)
**Giả thiết.** Bộ nén $\varphi$ biến mỗi ảnh $m$ điểm 8 bit thành một chuỗi bit ngắn hơn $8m$ bit; bộ giải nén $\psi$ là một hàm.

**Kết luận.** Tồn tại ảnh $x$ với $\psi(\varphi(x))\ne x$.
:::

::: proof
Theo lập luận của Mệnh đề 10.2, có $2^{8m}$ ảnh nhưng chỉ $2^{8m}-1$ chuỗi bit ngắn hơn $8m$ bit, nên hai ảnh $x\ne x'$ có cùng $\varphi(x)=\varphi(x')$; $\psi$ trả cùng một ảnh cho cả hai, và ảnh đó khác ít nhất một trong hai. $\square$
:::

Tính chất thứ hai đến từ dữ liệu: trên ảnh chụp, các điểm ảnh kề nhau thường gần bằng nhau, nên một khối $8\times8$ gần với độ sáng trung bình của nó cộng vài biến thiên chậm. DCT viết lại khối thành 64 hệ số, mỗi hệ số đo khối giống một mẫu cosine tới mức nào. Gọi **năng lượng** của khối $A$ là $\sum_{\xi,\eta}A_{\xi\eta}^2$; khi năng lượng dồn vào vài hệ số, các hệ số nhỏ ghi với bước lớn mà sai số ảnh vẫn nhỏ.

::: definition Định nghĩa 11.23 (Dịch mức, ma trận DCT, DCT và IDCT)
- **Dịch mức** (level shift) khối điểm ảnh $P=(P_{\xi\eta})$, $P_{\xi\eta}\in\{0,\ldots,255\}$, cho $A=P-128$, tức $A_{\xi\eta}=P_{\xi\eta}-128$.
- **Ma trận DCT** $T=(T_{u\xi})$, $u,\xi\in\{0,\ldots,7\}$, có $T_{u\xi}=\gamma(u)\cos\frac{(2\xi+1)u\pi}{16}$ với $\gamma(0)=1/\sqrt8$ và $\gamma(u)=1/2$ khi $u\ge1$.
- **Biến đổi cosine rời rạc** (discrete cosine transform, DCT) của $A$ là ma trận hệ số $F=TAT^{\top}$:
$$
F_{uv}=\sum_{\xi=0}^{7}\sum_{\eta=0}^{7}T_{u\xi}\,A_{\xi\eta}\,T_{v\eta}.
$$
- **Biến đổi ngược** (inverse DCT, IDCT) của ma trận $G$ là $T^{\top}GT$.
:::

Ví dụ: hàng 0 của $T$ là tám số $1/\sqrt8$, nên $F_{00}=\tfrac18\sum_{\xi,\eta}A_{\xi\eta}$ là tám lần độ sáng trung bình của khối sau dịch mức. Phi ví dụ: bỏ hệ số $\gamma(u)$, tức lấy $T'_{u\xi}=\cos\frac{(2\xi+1)u\pi}{16}$, cho một ma trận có các hàng vẫn đôi một vuông góc nhưng hàng 0 dài $\sqrt8$ thay vì 1; biến đổi $T'AT'^{\top}$ không giữ tổng bình phương.

![Tám ô, ô thứ u vẽ hàng u của ma trận DCT: hàng 0 hằng số, hàng u đổi dấu u lần.](img/lec-11/note-dct-ham-co-so.svg)

Hàng $u$ của $T$ là một mẫu cosine lấy tại tám điểm: hàng 0 là hằng số, hàng $u$ đổi dấu $u$ lần. Hệ số $F_{uv}$ đo khối giống mẫu tần số $u$ theo chiều dọc và tần số $v$ theo chiều ngang tới mức nào; ô $(0,0)$ là tần số thấp nhất.

::: proposition Mệnh đề 11.24 (DCT trực chuẩn và giữ tổng bình phương)
**Giả thiết.** $T$ là ma trận DCT; $A$, $G$ là ma trận thực $8\times8$ và $F=TAT^{\top}$; tính toán trên số thực.

**Kết luận.** (a) $TT^{\top}=T^{\top}T=I$. (b) $T^{\top}FT=A$. (c) $\sum_{u,v}F_{uv}^2=\sum_{\xi,\eta}A_{\xi\eta}^2$, và tổng bình phương các phần tử của $T^{\top}GT$ bằng của $G$.
:::

::: proof
**Tổng cosine.** Với $\mu\in\{1,\ldots,15\}$ và $\theta=\mu\pi/16$, ta có $\sin\theta\ne0$ và, theo công thức biến tích thành tổng, $2\sin\theta\cos((2\xi+1)\theta)=\sin((2\xi+2)\theta)-\sin(2\xi\theta)$. Cộng theo $\xi=0,\ldots,7$, các số hạng giữa triệt tiêu, còn $\sin16\theta-\sin0=\sin\mu\pi=0$. Vậy $\sum_{\xi=0}^{7}\cos\frac{(2\xi+1)\mu\pi}{16}=0$.

**Tích hai hàng.** Phần tử $(u,v)$ của $TT^{\top}$ là $\sum_\xi T_{u\xi}T_{v\xi}$. Với $u=v=0$, tổng là $8\cdot\tfrac18=1$. Với $u=0<v$, tổng là $\tfrac1{2\sqrt8}\sum_\xi\cos\frac{(2\xi+1)v\pi}{16}=0$ theo tổng cosine. Với $u,v\ge1$, công thức $2\cos\alpha\cos\beta=\cos(\alpha-\beta)+\cos(\alpha+\beta)$ cho
$$
\sum_\xi T_{u\xi}T_{v\xi}=\frac18\sum_\xi\cos\frac{(2\xi+1)(u-v)\pi}{16}+\frac18\sum_\xi\cos\frac{(2\xi+1)(u+v)\pi}{16}.
$$
Vì $2\le u+v\le14$, tổng thứ hai bằng 0. Nếu $u\ne v$, tổng thứ nhất cũng bằng 0 vì $1\le\lvert u-v\rvert\le6$ và cosin là hàm chẵn; nếu $u=v$, nó bằng 8 và phần tử bằng 1. Vậy $TT^{\top}=I$; với ma trận vuông, điều đó kéo theo $T^{\top}T=I$, đó là (a).

**Đảo ngược.** $T^{\top}FT=(T^{\top}T)A(T^{\top}T)=A$, đó là (b).

**Tổng bình phương.** Dùng $\sum_{i,j}X_{ij}^2=\operatorname{tr}(XX^{\top})$, $\operatorname{tr}(XY)=\operatorname{tr}(YX)$ và $T^{\top}T=I$: $\operatorname{tr}(FF^{\top})=\operatorname{tr}(TAA^{\top}T^{\top})=\operatorname{tr}(AA^{\top}T^{\top}T)=\operatorname{tr}(AA^{\top})$. Thay $T$ bằng $T^{\top}$, cũng trực chuẩn, được khẳng định cho $T^{\top}GT$. $\square$
:::

DCT không mất thông tin và cũng không rút ngắn khối: với $A$ nguyên trong $[-128;127]$, các hệ số nằm trong $[-1\,024;1\,023]$ và cần tới 11 bit mỗi hệ số (Nelson và Gailly 1996, Chương 11).

::: example Ví dụ 11.8 (Năng lượng của một khối CHEETAH.GS)
**Dữ kiện.** Khối $P$ của ảnh CHEETAH.GS (Nelson và Gailly 1996, Hình 11.9):
$$
P=\begin{bmatrix}
140&144&147&140&140&155&179&175\\
144&152&140&147&140&148&167&179\\
152&155&136&167&163&162&152&172\\
168&145&156&160&152&155&136&160\\
162&148&156&148&140&136&147&162\\
147&167&140&155&155&140&136&162\\
136&156&123&167&162&144&140&147\\
148&155&136&155&152&147&147&136
\end{bmatrix}.
$$

**Hệ số $F_{00}$.** Tổng các điểm ảnh là $9\,680$, nên tổng của $A=P-128$ là $9\,680-64\cdot128=1\,488$ và $F_{00}=1\,488/8=186$.

**Ma trận hệ số.** DCT của $A$, làm tròn tới số nguyên để in:
$$
F\approx\begin{bmatrix}
186&-18&15&-9&23&-9&-14&-19\\
21&-34&26&-9&-11&11&14&7\\
-10&-24&-2&6&-18&3&-20&-1\\
-8&-5&14&-15&-8&-3&-3&8\\
-3&10&8&1&-11&18&18&15\\
4&-2&-18&8&8&-4&1&-7\\
9&1&-3&4&-1&-7&-1&-2\\
0&-8&-2&2&1&4&-6&0
\end{bmatrix}.
$$

**Năng lượng.** $\sum A_{\xi\eta}^2=43\,372$, bằng $\sum F_{uv}^2$ tính với $F$ chính xác (Mệnh đề 11.24(c)). Riêng $F_{00}^2=34\,596$, tức $79{,}8\,\%$; sáu hệ số có $u+v\le2$ giữ $84{,}9\,\%$; hai mươi tám hệ số có $u+v\ge8$ chỉ giữ $4{,}6\,\%$.

**Kết luận.** 64 điểm ảnh gần ngang nhau thành một hệ số lớn và nhiều hệ số nhỏ.
:::

<!-- note-topic-id: lec-11-topic-13 -->
### 4.2 Lượng tử hóa, mã hệ số và thuật toán nén theo khối

Để nén, mỗi hệ số được chia cho một bước rồi làm tròn, sai số không quá nửa bước. Hệ số tần số cao vốn nhỏ và ít ảnh hưởng tới mắt, nên được chia cho bước lớn hơn và phần lớn thành 0 (Nelson và Gailly 1996, Chương 11).

::: definition Định nghĩa 11.25 (Ma trận lượng tử, lượng tử hóa, giải lượng tử)
- Với **hệ số chất lượng** (quality factor) $q\ge1$ nguyên, **ma trận lượng tử** (quantization matrix) có **bước lượng tử** $Q_{uv}=1+(1+u+v)\,q$.
- **Lượng tử hóa** (quantization) cho $\hat F_{uv}=\operatorname{round}(F_{uv}/Q_{uv})$, với $\operatorname{round}$ làm tròn tới số nguyên gần nhất, phần lẻ đúng $\tfrac12$ làm tròn xa số 0.
- **Giải lượng tử** (dequantization) cho $\tilde F_{uv}=Q_{uv}\hat F_{uv}$.
:::

Ví dụ với $q=2$: $Q_{01}=5$, $F_{01}=-18$; $-18/5=-3{,}6$ làm tròn thành $-4$, giải lượng tử được $-20$, lệch 2, không quá $Q_{01}/2=2{,}5$. Phi ví dụ: cắt cụt thương thay cho làm tròn, như phép chia nguyên, cho $-3$ và $\tilde F_{01}=-15$, lệch 3, vượt nửa bước. Mọi $F_{01}$ trong $(-22{,}5;-17{,}5]$, chẳng hạn $-18$ và $-21$, cho cùng $\hat F_{01}=-4$: lượng tử hóa là ánh xạ nhiều–một và là bước làm mất dữ liệu.

::: definition Định nghĩa 11.26 (Thứ tự zigzag và mã loạt–biên độ)
- **Thứ tự zigzag** (zigzag order) xếp 64 ô của khối theo đường chéo $s=u+v$ tăng dần, $s$ chẵn đi từ dưới trái lên trên phải, $s$ lẻ đi ngược lại: $(0,0)$, $(0,1)$, $(1,0)$, $(2,0)$, $(1,1)$, $(0,2)$, …, $(7,7)$, đánh vị trí $1,\ldots,64$. Hệ số $F_{00}$ gọi là **hệ số DC**, 63 hệ số còn lại là **hệ số AC**.
- **Mã loạt–biên độ** đọc dãy zigzag và ghi:
  - một **loạt** $r$ số 0 liên tiếp, $1\le r\le16$, bằng `00` nối 4 bit của $r-1$;
  - một số $h\ne0$ có $\kappa$ bit ở dạng nhị phân của $\lvert h\rvert$ ($1\le\kappa\le10$) bằng tiền tố số bit, 3 bit của $\kappa+1$ nếu $\kappa<3$ và 4 bit của $\kappa+5$ nếu $\kappa\ge3$, rồi $\kappa$ bit biên độ của $h$ khi $h>0$ hoặc của $h+2^\kappa-1$ khi $h<0$.
:::

Ba ví dụ: $62$ có $\kappa=6$, ghi `1011` rồi `111110`, 10 bit; $-4$ có $\kappa=3$, ghi `1000` rồi 3 bit của $-4+7=3$, tức `1000011`; ba số 0 liên tiếp ghi `000010`. Mã loạt bắt đầu bằng `00`, mã số có $\kappa<3$ bằng `01`, mã số có $\kappa\ge3$ bằng `1`, nên bộ đọc biết ngay loại mã từ các bit đầu.

![Đường ống nén theo khối: DỊCH-MỨC, DCT-KHỐI, LƯỢNG-TỬ (bước làm mất dữ liệu), GHI-HỆ-SỐ; giải nén đi ngược bằng ĐỌC-HỆ-SỐ, GIẢI-LƯỢNG-TỬ, IDCT-KHỐI, CỘNG-128-LÀM-TRÒN-CẮT.](img/lec-11/note-jpeg-duong-ong.svg)

Hàng trên của hình là bộ nén và hàng dưới là bộ giải nén. Mỗi hàm ở hàng dưới đảo ngược hàm đứng trên nó, trừ LƯỢNG-TỬ: từ $\hat F$ chỉ dựng lại được $\tilde F=Q\hat F$.

::: algorithm Thuật toán 11.27 (Nén ảnh theo khối: NÉN-ẢNH, GIẢI-NÉN-ẢNH)
**Đầu vào.** Nén: ảnh xám $x$ cỡ $m_{\mathrm h}\times m_{\mathrm w}$ điểm, hai cạnh là bội của 8; hệ số chất lượng $q\ge1$. Giải nén: dòng bit do NÉN-ẢNH sinh.

**Đầu ra.** Nén: dòng bit gồm $q$, $m_{\mathrm h}$, $m_{\mathrm w}$ rồi mã các khối. Giải nén: ảnh $y$ cùng cỡ.

**Giả thiết.** Các khối $8\times8$ được duyệt theo từng dải 8 hàng, trái sang phải; bộ đếm loạt mang từ khối này sang khối sau.

**Các bước.**

- NÉN-ẢNH($x$, $q$): ghi $q$, $m_{\mathrm h}$, $m_{\mathrm w}$; đặt bộ đếm loạt $r\leftarrow0$; với mỗi khối $P$ của ảnh:
  1. *dịch mức:* $A\leftarrow$ DỊCH-MỨC($P$);
  2. *biến đổi:* $F\leftarrow$ DCT-KHỐI($A$), tính $F_{uv}$ theo tổng kép của Định nghĩa 11.23;
  3. *lượng tử:* $\hat F\leftarrow$ LƯỢNG-TỬ($F$, $q$);
  4. *ghi hệ số:* $r\leftarrow$ GHI-HỆ-SỐ($\hat F$, $r$): duyệt 64 ô theo zigzag; số 0 tăng $r$, và khi $r=16$ gọi GHI-LOẠT($16$) rồi đặt $r\leftarrow0$; số $h\ne0$ gọi GHI-LOẠT($r$) nếu $r>0$, đặt $r\leftarrow0$, rồi ghi mã của $h$.

  Sau khối cuối, nếu $r>0$, gọi GHI-LOẠT($r$).
- GHI-LOẠT($r$), $1\le r\le16$: ghi `00` rồi 4 bit của $r-1$ (Định nghĩa 11.26).
- GIẢI-NÉN-ẢNH: đọc $q$, $m_{\mathrm h}$, $m_{\mathrm w}$; đặt số 0 còn nợ $r\leftarrow0$; với mỗi khối:
  1. *đọc hệ số:* $(\hat F,r)\leftarrow$ ĐỌC-HỆ-SỐ($r$): lặp tới khi đủ 64 số theo zigzag: nếu $r>0$, thêm một số 0 và giảm $r$ đi 1; nếu không, đọc một mã: mã loạt đặt $r$ bằng độ dài loạt và chưa thêm số nào, mã số thêm một số khác 0;
  2. *giải lượng tử:* $\tilde F\leftarrow$ GIẢI-LƯỢNG-TỬ($\hat F$, $q$);
  3. *biến đổi ngược:* $\tilde A\leftarrow$ IDCT-KHỐI($\tilde F$);
  4. *cộng 128:* khối ra $\leftarrow$ CỘNG-128-LÀM-TRÒN-CẮT($\tilde A$), làm tròn $\tilde A_{\xi\eta}+128$ rồi cắt về $[0;255]$.

**Dừng.** Sau $m_{\mathrm h}m_{\mathrm w}/64$ khối.

**Trường hợp biên.** Một khối toàn số 0 không ghi gì riêng; 64 số 0 của nó chỉ tăng bộ đếm loạt.

**Chi phí.** Mô hình: số phép nhân số thực mỗi khối.

| Hàm | Số lần mỗi khối | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| DCT-KHỐI | 64 hệ số | 64 số hạng, 2 phép nhân | $8\,192$ |
| LƯỢNG-TỬ | 64 hệ số | 1 phép chia | 64 phép chia |
| GHI-HỆ-SỐ | 64 ô | $O(1)$ | $O(64)$ |
:::

::: example Ví dụ 11.9 (Nén và giải nén khối CHEETAH.GS với q = 2)
**Dữ kiện.** Khối $P$ và ma trận $F$ của Ví dụ 11.8; $q=2$, nên $Q_{uv}=3+2(u+v)$: $Q_{00}=3$, $Q_{01}=Q_{10}=5$, $Q_{11}=7$, …, $Q_{77}=31$.

**Lượng tử.** Một số ô: $186/3=62$; $-18/5=-3{,}6\mapsto-4$; $-34{,}09/7\approx-4{,}87\mapsto-5$; $-18{,}94/17\approx-1{,}11\mapsto-1$. Cả khối cho
$$
\hat F=\begin{bmatrix}
62&-4&2&-1&2&-1&-1&-1\\
4&-5&3&-1&-1&1&1&0\\
-1&-3&0&0&-1&0&-1&0\\
-1&0&1&-1&0&0&0&0\\
0&1&1&0&-1&1&1&1\\
0&0&-1&0&0&0&0&0\\
1&0&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0
\end{bmatrix},
$$
gồm 30 số khác 0 và 34 số 0.

**Ghi hệ số.** Dãy zigzag mở đầu bằng $62$, $-4$, $4$, $-1$, $-5$, $2$, $-1$, $3$, $-3$, $-1$, $0$, $0$, $0$, $-1$, $2$, …; số khác 0 cuối cùng ở vị trí 55, sau nó là 9 số 0. GHI-HỆ-SỐ phát:

| Đoạn của dãy | Mã | Số bit |
|---|---|---|
| $62$ | `1011` `111110` | 10 |
| $-4$ | `1000` `011` | 7 |
| $4$, $-1$, $-5$, $2$, $-1$, $3$, $-3$, $-1$ | tám mã số | 41 |
| ba số 0 ở vị trí 11–13 | `00` `0010` | 6 |
| phần còn lại tới vị trí 55 | 20 mã số, 9 mã loạt | 135 |
| 9 số 0 cuối | `00` `1000`, ghi khi khối sau mở bằng số khác 0 | 6 |

Tổng là 30 mã số dài $139$ bit và 11 mã loạt dài $66$ bit, tức $205$ bit so với $512$ bit thô, $3{,}20$ bit mỗi điểm. Trên khối này, ghi theo từng hàng tốn $199$ bit, ít hơn zigzag 6 bit: cùng 30 mã số, nhưng thứ tự hàng gom 34 số 0 thành 10 loạt, zigzag thành 11.

**Giải nén.** ĐỌC-HỆ-SỐ trả đúng $\hat F$. Hàng 0 của $\tilde F=Q\hat F$ là $186$, $-20$, $14$, $-9$, $22$, $-13$, $-15$, $-17$. Sau IDCT, cộng 128, làm tròn và cắt, hàng 0 của $\tilde P$ là hàng tái tạo của ví dụ sau Định nghĩa 11.1.

**Sai số.** Trước khi làm tròn điểm ảnh, $E_{\mathrm{RMS}}(A,\tilde A)=\sqrt{\tfrac1{64}\sum(F_{uv}-\tilde F_{uv})^2}=4{,}18$. Sau làm tròn và cắt, $E_{\mathrm{RMS}}(P,\tilde P)=4{,}21$; điểm lệch nhiều nhất lệch 11 mức xám.
:::

![Lưới 8 × 8 hệ số đã lượng tử của khối CHEETAH.GS với q = 2 và đường zigzag; ô khác 0 dồn về góc trên trái, ô khác 0 cuối cùng ở vị trí 55.](img/lec-11/note-zigzag-khoi-luong-tu.svg)

Các ô tô cam dồn về góc trên trái, đúng nơi DCT dồn năng lượng ở Ví dụ 11.8, và đường zigzag đi qua góc đó trước. Thứ tự zigzag được chọn để kéo dài các loạt số 0, vì dãy đi từ các hệ số thường lớn tới các hệ số thường nhỏ (Nelson và Gailly 1996, Chương 11); ở khối này, ô vị trí 55 khác 0 cắt ngắn loạt cuối.

<!-- note-topic-id: lec-11-topic-14 -->
### 4.3 Cài đặt nén ảnh theo khối

Năm khối mã cài các hàm con của Thuật toán 11.27 cho một khối, là danh sách 8 hàng. Hàm `lam_tron` làm tròn phần lẻ $\tfrac12$ xa số 0 như Định nghĩa 11.25 (hàm `round` của Python làm tròn về số chẵn).

```python fold
import math


def phan_tu_T(u, xi):
    """Phần tử T[u][xi] của ma trận DCT 8x8."""
    if u == 0:
        return 1 / math.sqrt(8)
    return 0.5 * math.cos((2 * xi + 1) * u * math.pi / 16)


def lam_tron(z):
    """Làm tròn tới số nguyên gần nhất, phần lẻ 1/2 làm tròn xa số 0."""
    return int(math.copysign(math.floor(abs(z) + 0.5), z))


def dich_muc(P):
    """DỊCH-MỨC: A = P - 128."""
    return [[p - 128 for p in hang] for hang in P]
```

```python fold
def dct_khoi(A):
    """DCT-KHỐI theo định nghĩa: mỗi F[u][v] là tổng 64 số hạng."""
    F = [[0.0] * 8 for _ in range(8)]
    for u in range(8):
        for v in range(8):
            for xi in range(8):
                for eta in range(8):
                    F[u][v] += phan_tu_T(u, xi) * A[xi][eta] * phan_tu_T(v, eta)
    return F


def idct_khoi(G):
    """IDCT-KHỐI theo định nghĩa: A = T^T G T."""
    A = [[0.0] * 8 for _ in range(8)]
    for xi in range(8):
        for eta in range(8):
            for u in range(8):
                for v in range(8):
                    A[xi][eta] += phan_tu_T(u, xi) * G[u][v] * phan_tu_T(v, eta)
    return A
```

```python fold
def luong_tu(F, q):
    """LƯỢNG-TỬ: chia cho Q[u][v] = 1 + (1 + u + v) q rồi làm tròn."""
    return [[lam_tron(F[u][v] / (1 + (1 + u + v) * q)) for v in range(8)]
            for u in range(8)]


def giai_luong_tu(F_mu, q):
    """GIẢI-LƯỢNG-TỬ: nhân lại với Q[u][v]."""
    return [[F_mu[u][v] * (1 + (1 + u + v) * q) for v in range(8)]
            for u in range(8)]


def cong_128_lam_tron_cat(A):
    """CỘNG-128-LÀM-TRÒN-CẮT: điểm ảnh tái tạo trong [0, 255]."""
    return [[min(255, max(0, lam_tron(a + 128))) for a in hang] for hang in A]
```

```python fold
# Thứ tự zigzag: theo đường chéo s = u + v; s chẵn đi lên, s lẻ đi xuống.
ZIGZAG = sorted(((u, v) for u in range(8) for v in range(8)),
                key=lambda o: (o[0] + o[1], o[0] if (o[0] + o[1]) % 2 else -o[0]))


def ghi_loat(bit, loat):
    """Mã loạt: '00' rồi 4 bit của (loat - 1), với 1 <= loat <= 16."""
    bit.append("00" + format(loat - 1, "04b"))


def ghi_he_so(F_mu, bit, loat):
    """GHI-HỆ-SỐ: nối mã của một khối vào bit; trả bộ đếm loạt mang sang khối sau."""
    for u, v in ZIGZAG:
        h = F_mu[u][v]
        if h == 0:
            loat += 1                                   # đếm số 0
            if loat == 16:
                ghi_loat(bit, 16)
                loat = 0
            continue
        if loat > 0:                                    # đóng loạt số 0
            ghi_loat(bit, loat)
            loat = 0
        b = abs(h).bit_length()                         # số bit của biên độ
        tien_to = format(b + 1, "03b") if b < 3 else format(b + 5, "04b")
        bien_do = h if h > 0 else h + (1 << b) - 1      # số âm cộng 2^b - 1
        bit.append(tien_to + format(bien_do, "0%db" % b))
    return loat
```

```python fold
def doc_he_so(chuoi, vt, con_lai):
    """ĐỌC-HỆ-SỐ: đọc một khối từ chuỗi bit tại vị trí vt.

    con_lai là số số 0 của loạt đọc dở từ khối trước; trả (khối, vt, con_lai).
    """
    day = []
    while len(day) < 64:
        if con_lai > 0:
            day.append(0)
            con_lai -= 1
        elif chuoi[vt:vt + 2] == "00":                  # mã loạt
            con_lai = int(chuoi[vt + 2:vt + 6], 2) + 1
            vt += 6
        else:                                           # mã số khác 0
            if chuoi[vt] == "0":
                b, vt = int(chuoi[vt:vt + 3], 2) - 1, vt + 3
            else:
                b, vt = int(chuoi[vt:vt + 4], 2) - 5, vt + 4
            a, vt = int(chuoi[vt:vt + b], 2), vt + b
            day.append(a if a >= 1 << (b - 1) else a - (1 << b) + 1)
    khoi = [[0] * 8 for _ in range(8)]
    for (u, v), h in zip(ZIGZAG, day):
        khoi[u][v] = h
    return khoi, vt, con_lai
```

Với khối $P$ của Ví dụ 11.8, `luong_tu(dct_khoi(dich_muc(P)), 2)` trả $\hat F$ của Ví dụ 11.9; `ghi_he_so` phát 40 mã và trả bộ đếm loạt 9, thêm mã loạt cuối được 205 bit, và `doc_he_so` đọc lại đúng $\hat F$.

<!-- note-topic-id: lec-11-topic-15 -->
### 4.4 Sai số tái tạo và chi phí

Ở Ví dụ 11.9, sai số trên khối bằng đúng sai số trên hệ số; sai số chỉ sinh ra ở LƯỢNG-TỬ và bị chặn bởi bước lượng tử.

::: proposition Mệnh đề 11.28 (Sai số mỗi hệ số và mã hệ số khôi phục đúng)
**Giả thiết.** $F_{uv}$ thực, $Q_{uv}\ge1$; $\hat F$, $\tilde F$ như Định nghĩa 11.25; $q\ge1$ và $\lvert F_{uv}\rvert\le1\,024$.

**Kết luận.** (a) $\lvert F_{uv}-\tilde F_{uv}\rvert\le Q_{uv}/2$; mỗi giá trị $h$ của $\hat F_{uv}$ ứng với đúng một khoảng $[(h-\tfrac12)Q_{uv};(h+\tfrac12)Q_{uv}]$ của $F_{uv}$, nửa mở theo quy tắc làm tròn; $\hat F_{uv}=0$ khi $\lvert F_{uv}\rvert<Q_{uv}/2$. (b) Với dãy khối $\hat F^{(1)},\ldots,\hat F^{(K)}$ của một ảnh, các lần gọi ĐỌC-HỆ-SỐ lần lượt trên dòng bit do NÉN-ẢNH ghi, kể cả mã loạt cuối, trả đúng dãy khối đó.
:::

::: proof
**Nửa bước.** Với mọi $z$, $\lvert z-\operatorname{round}(z)\rvert\le\tfrac12$; nhân với $Q_{uv}$ với $z=F_{uv}/Q_{uv}$ được $\lvert F_{uv}-\tilde F_{uv}\rvert\le Q_{uv}/2$. $\operatorname{round}(z)=h$ đúng khi $z$ thuộc khoảng dài 1 quanh $h$, tức $F_{uv}$ thuộc khoảng dài $Q_{uv}$ quanh $hQ_{uv}$; và $\lvert z\rvert<\tfrac12$ cho $\operatorname{round}(z)=0$.

**Mã đọc được.** Sau dịch mức, $\lvert A_{\xi\eta}\rvert\le128$. Mỗi hàng của $T$ có độ dài 1 và 8 thành phần, nên theo bất đẳng thức Cauchy–Schwarz $\sum_\xi\lvert T_{u\xi}\rvert\le\sqrt8$; do đó $\lvert F_{uv}\rvert\le128\cdot\sqrt8\cdot\sqrt8=1\,024$, và hệ số DCT của mọi khối thỏa giả thiết. Vì $Q_{uv}\ge2$, $\lvert\hat F_{uv}\rvert\le512$, nên $1\le\kappa\le10$ và tiền tố $\kappa+5\le15$ vừa 4 bit. Các bit đầu cho biết loại mã, và loại mã cùng tiền tố cho biết độ dài phần còn lại, nên ĐỌC-HỆ-SỐ tách đúng các mã. Với một $\kappa$ cố định, số dương $h\in[2^{\kappa-1};2^\kappa-1]$ được ghi bằng chính nó, có bit đầu 1, còn số âm $h\in[-(2^\kappa-1);-2^{\kappa-1}]$ được ghi bằng $h+2^\kappa-1\in[0;2^{\kappa-1}-1]$, có bit đầu 0; nhánh đọc biên độ đảo đúng phép gán này.

**Cả dòng.** Nối các dãy zigzag của $K$ khối thành một dãy $64K$ số. Bộ ghi biến mỗi số khác 0 thành một mã số, và mỗi đoạn số 0 liên tiếp, kể cả đoạn vắt qua ranh giới khối và đoạn sau khối cuối, thành các mã loạt dài 1 tới 16 có tổng bằng độ dài đoạn. ĐỌC-HỆ-SỐ khai triển mỗi mã số thành một số và mỗi mã loạt thành $r$ số 0, nên các lần gọi liên tiếp trả đúng dãy $64K$ số. Ranh giới khối chỉ là các vị trí $64k$: tại đó bộ đọc dừng và chuyển số 0 còn nợ sang lần gọi sau qua $r$. $\square$
:::

::: theorem Định lý 11.29 (Sai số tái tạo bị chặn bởi bước lượng tử)
**Giả thiết.** $A$ là khối sau dịch mức; $F=TAT^{\top}$ và $\tilde A=T^{\top}\tilde FT$ tính trên số thực; $\hat F$, $\tilde F$ theo Định nghĩa 11.25 với $Q_{uv}=1+(1+u+v)q$.

**Kết luận.**
$$
E_{\mathrm{RMS}}(A,\tilde A)=\sqrt{\frac1{64}\sum_{u,v}\big(F_{uv}-\tilde F_{uv}\big)^2}\le\beta(q):=\frac12\sqrt{\frac1{64}\sum_{u,v}Q_{uv}^2}.
$$
Khối $\tilde P$ sau CỘNG-128-LÀM-TRÒN-CẮT thỏa $E_{\mathrm{RMS}}(P,\tilde P)\le\beta(q)+\tfrac12$.
:::

::: proof
**Đẳng thức.** Theo Mệnh đề 11.24(b), $A-\tilde A=T^{\top}(F-\tilde F)T$, và theo Mệnh đề 11.24(c), tổng bình phương hai vế bằng $\sum_{u,v}(F_{uv}-\tilde F_{uv})^2$. Chia cho 64 và lấy căn.

**Bất đẳng thức.** Mệnh đề 11.28(a) cho $(F_{uv}-\tilde F_{uv})^2\le Q_{uv}^2/4$; cộng lại, chia cho 64, lấy căn.

**Làm tròn và cắt.** Cắt về $[0;255]$ không làm một điểm xa $P_{\xi\eta}\in[0;255]$ hơn; làm tròn đổi mỗi điểm không quá $\tfrac12$, nên theo bất đẳng thức tam giác cho chuẩn Euclid của véc-tơ 64 sai số, RMS tăng không quá $\tfrac12$. $\square$
:::

Với $q=2$, $\sum_{u,v}Q_{uv}^2=21\,184$, nên $\beta(2)=\tfrac12\sqrt{21\,184/64}\approx9{,}10$; với $q=1$ và $q=3$, $\beta(1)\approx4{,}78$ và $\beta(3)\approx13{,}41$. Khối của Ví dụ 11.9 có sai số $4{,}18\le9{,}10$; cận chỉ đạt khi mọi hệ số lệch đúng nửa bước.

::: proposition Mệnh đề 11.30 (Chi phí của nén theo khối)
**Giả thiết.** Ảnh $m=m_{\mathrm h}m_{\mathrm w}$ điểm, $q\ge1$; DCT-KHỐI và IDCT-KHỐI tính theo tổng kép.

**Kết luận.** (a) Mỗi khối tốn $8\,192$ phép nhân cho DCT-KHỐI và bằng chừng ấy cho IDCT-KHỐI; cả ảnh tốn $128m$ phép nhân cho mỗi chiều biến đổi. (b) LƯỢNG-TỬ tốn 64 phép chia và GHI-HỆ-SỐ $O(64)$ bước mỗi khối. (c) Bộ nhớ là một dải $8m_{\mathrm w}$ điểm ảnh cùng vài khối 64 số. (d) Mỗi mã số dài tối đa $4+10=14$ bit.
:::

::: proof
Mỗi hệ số là tổng $8\cdot8=64$ số hạng $T_{u\xi}A_{\xi\eta}T_{v\eta}$, mỗi số hạng hai phép nhân, nên 64 hệ số tốn $64\cdot64\cdot2=8\,192$ phép nhân; IDCT có cùng dạng. Ảnh có $m/64$ khối, nên $8\,192\cdot m/64=128m$. Các bước khác duyệt 64 ô mỗi khối. Bộ nén chỉ cần các hàng của dải đang xử lý. Mã số dài nhất có tiền tố 4 bit và biên độ $\kappa\le10$ bit. $\square$
:::

Ảnh CHEETAH.GS có $1\,000$ khối, nên DCT tốn $8\,192\,000$ phép nhân, bất kể nội dung ảnh.

::: remark Nhận xét 11.31 (Trong thực hành: phép chia của DCT.C và mã hệ số của JPEG)
DCT.C lượng tử bằng phép chia nguyên, tức cắt cụt thương (Nelson và Gailly 1996, chương trình DCT.C, hàm `WriteDCTData`); khi đó Mệnh đề 11.28(a) chỉ cho $\lvert F_{uv}-\tilde F_{uv}\rvert<Q_{uv}$ và cận của Định lý 11.29 nhân đôi. JPEG ghi hệ số DC bằng hiệu với hệ số DC của khối trước, rồi nén các mã bằng mã Huffman hoặc mã số học (Nelson và Gailly 1996, Chương 11).
:::

::: exercise Bài tập 11.4 (Một khối phẳng)
Khối $A$ có mọi phần tử bằng 10. (a) Tính $F=TAT^{\top}$. (b) Với $q=2$, tính $\hat F$ và các mã GHI-HỆ-SỐ phát cho khối, với bộ đếm loạt ban đầu bằng 0; bộ đếm loạt cuối khối bằng bao nhiêu? (c) Tính $\tilde A$ và $E_{\mathrm{RMS}}(P,\tilde P)$ với $P=A+128$.
:::

::: hint
Hàng $u\ge1$ của $T$ vuông góc với hàng 0, nên tổng các phần tử của nó bằng 0.
:::

::: solution
**Câu (a).** $F_{uv}=10\big(\sum_\xi T_{u\xi}\big)\big(\sum_\eta T_{v\eta}\big)$. Tổng hàng 0 là $8/\sqrt8=\sqrt8$, tổng hàng $u\ge1$ là 0. Vậy $F_{00}=10\cdot8=80$ và mọi hệ số khác bằng 0.

**Câu (b).** $\hat F_{00}=\operatorname{round}(80/3)=\operatorname{round}(26{,}67)=27$, còn lại 63 số 0. $27=11011_2$ có $\kappa=5$, mã `1010` `11011`, 9 bit. Ba loạt 16 số 0, mỗi loạt `001111`, 18 bit; 15 số 0 còn lại mang sang khối sau, nên bộ đếm loạt cuối khối là 15. Khối tốn 27 bit cộng 6 bit khi loạt được ghi.

**Câu (c).** $\tilde F_{00}=81$, nên $\tilde A_{\xi\eta}=81/8=10{,}125$ ở mọi ô; cộng 128 và làm tròn được 138 $=P_{\xi\eta}$, nên $E_{\mathrm{RMS}}(P,\tilde P)=0$, dù $E_{\mathrm{RMS}}(A,\tilde A)=0{,}125$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Định lý 11.29, bước nào cần $T$ trực chuẩn, và bước nào cần làm tròn thay cho cắt cụt?
2. Một hệ số $F_{uv}=7$ với $Q_{uv}=14$. Tính $\hat F_{uv}$, $\tilde F_{uv}$ và so sai số với cận của Mệnh đề 11.28(a).

::: solution Lời giải câu hỏi tự kiểm tra
1. Đẳng thức cần $T$ trực chuẩn (Mệnh đề 11.24(c) cho $T^{\top}$); bất đẳng thức cần làm tròn, vì nó dùng cận nửa bước của Mệnh đề 11.28(a).
2. $7/14=0{,}5$ làm tròn xa số 0 thành 1, nên $\tilde F_{uv}=14$, lệch $7=Q_{uv}/2$: cận đạt dấu bằng.
:::

Nén theo khối đạt ngưỡng sai số với bộ nhớ một dải ảnh, nhưng DCT theo định nghĩa tốn $8\,192$ phép nhân mỗi khối, và một $q$ chung cho cả danh mục phải đạt ngưỡng trên ảnh khó nhất.

## 5. Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng

Cần nén danh mục $1\,000$ ảnh xám cỡ CHEETAH.GS sao cho mỗi ảnh có sai số RMS không quá $\varepsilon=10$ mức xám và tổng số byte nhỏ nhất, với ít hơn $8\,192$ phép nhân cho mỗi lần nén một khối.

<!-- note-topic-id: lec-11-topic-16 -->
### 5.1 Biến đổi cosine bằng nhân ma trận

Trong tổng kép $F_{uv}=\sum_\xi\sum_\eta T_{u\xi}A_{\xi\eta}T_{v\eta}$, tổng trong theo $\eta$ không phụ thuộc $u$, nên tính một lần cho mỗi $(\xi,v)$. Tổng trong là phần tử $(\xi,v)$ của $B=AT^{\top}$, tổng ngoài là $F=TB$.

::: algorithm Thuật toán 11.32 (DCT bằng nhân ma trận: DCT-MA-TRẬN, IDCT-MA-TRẬN, NHÂN-MA-TRẬN)
**Đầu vào.** Khối $A$ (hoặc $G$) $8\times8$; ma trận $T$ và $T^{\top}$ tính sẵn.

**Đầu ra.** $F=TAT^{\top}$ (hoặc $T^{\top}GT$).

**Giả thiết.** Tính toán trên số thực.

**Các bước.**

- DCT-MA-TRẬN($A$): *tích thứ nhất* $B\leftarrow$ NHÂN-MA-TRẬN($A$, $T^{\top}$); *tích thứ hai* $F\leftarrow$ NHÂN-MA-TRẬN($T$, $B$).
- IDCT-MA-TRẬN($G$): $\tilde A\leftarrow$ NHÂN-MA-TRẬN($T^{\top}$, NHÂN-MA-TRẬN($G$, $T$)).
- NHÂN-MA-TRẬN($X$, $Y$): phần tử $(i,j)$ là $\sum_{k=0}^{7}X_{ik}Y_{kj}$.

Hai hàm này thay DCT-KHỐI và IDCT-KHỐI trong Thuật toán 11.27.

**Dừng.** Sau hai tích.

**Trường hợp biên.** Không có: mọi khối thực $8\times8$ đều hợp lệ.

**Chi phí.** Đơn vị đếm là phép nhân, cho một khối.

| Bước | Số phần tử | Phép nhân mỗi phần tử | Đóng góp |
|---|---|---|---|
| tích thứ nhất | 64 | 8 | 512 |
| tích thứ hai | 64 | 8 | 512 |
:::

![Hai tích ma trận 8 × 8, A nhân Tᵀ cho B rồi T nhân B cho F: 1 024 phép nhân mỗi khối.](img/lec-11/note-dct-nhan-ma-tran.svg)

Các ô tô cam trên hình là các hàng và cột dùng cho $F_{00}$: hàng $\xi$ của $A$ nhân cột 0 của $T^{\top}$ cho $B_{\xi0}$, rồi hàng 0 của $T$ nhân cột 0 của $B$ cho $F_{00}$.

::: example Ví dụ 11.10 (Hệ số DC bằng hai tích ma trận)
**Dữ kiện.** Khối $A=P-128$ của Ví dụ 11.8; tổng tám hàng của $A$ là $196$, $193$, $235$, $208$, $175$, $178$, $151$, $152$.

**Tích thứ nhất.** Cột 0 của $T^{\top}$ gồm tám số $1/\sqrt8$, nên $B_{\xi0}$ là tổng hàng $\xi$ chia $\sqrt8$:
$$
(B_{00},\ldots,B_{70})=(69{,}30;\ 68{,}24;\ 83{,}09;\ 73{,}54;\ 61{,}87;\ 62{,}93;\ 53{,}39;\ 53{,}74).
$$
**Tích thứ hai.**
$$
F_{00}=\sum_{\xi=0}^{7}\frac{1}{\sqrt8}B_{\xi0}=\frac{1}{\sqrt8}\cdot\frac{1\,488}{\sqrt8}=186.
$$

**Dùng lại cột 0 của $B$.** Hàng 1 của $T$ là
$$
(T_{10},\ldots,T_{17})=(0{,}490;\ 0{,}416;\ 0{,}278;\ 0{,}098;\ -0{,}098;\ -0{,}278;\ -0{,}416;\ -0{,}490),
$$
nên 8 phép nhân cho $F_{10}=\sum_\xi T_{1\xi}B_{\xi0}\approx20{,}54$; với $q=2$, $Q_{10}=5$ và $\hat F_{10}=\operatorname{round}(20{,}54/5)=4$.

**Kết luận.** Cùng giá trị với Ví dụ 11.8, và cả 64 hệ số của hai cách tính lệch nhau dưới $10^{-13}$; CHEETAH.GS tốn $1\,024\,000$ phép nhân thay cho $8\,192\,000$.
:::

Hàm `nhan_ma_tran` cài NHÂN-MA-TRẬN; `dct_ma_tran` và `idct_ma_tran` cài hai hàm còn lại của Thuật toán 11.32 với $T$ và $T^{\top}$ tính sẵn.

```python fold
def nhan_ma_tran(X, Y):
    """NHÂN-MA-TRẬN: tích hai ma trận 8x8, 8 phép nhân mỗi phần tử."""
    return [[sum(X[i][k] * Y[k][j] for k in range(8)) for j in range(8)]
            for i in range(8)]


T = [[phan_tu_T(u, xi) for xi in range(8)] for u in range(8)]
T_CHUYEN_VI = [[T[xi][u] for xi in range(8)] for u in range(8)]


def dct_ma_tran(A):
    """DCT-MA-TRẬN: B = A T^T rồi F = T B, tổng 1 024 phép nhân."""
    return nhan_ma_tran(T, nhan_ma_tran(A, T_CHUYEN_VI))


def idct_ma_tran(G):
    """IDCT-MA-TRẬN: T^T G T."""
    return nhan_ma_tran(T_CHUYEN_VI, nhan_ma_tran(G, T))
```

::: proposition Mệnh đề 11.33 (Tính đúng và chi phí của DCT-MA-TRẬN)
**Giả thiết.** $A$ là ma trận thực $8\times8$; ảnh có $m$ điểm.

**Kết luận.** DCT-MA-TRẬN trả $F=TAT^{\top}$ với $2\cdot8^3=1\,024$ phép nhân mỗi khối, tức $16m$ phép nhân cho cả ảnh, so với $128m$ theo định nghĩa.
:::

::: proof
Với $B=AT^{\top}$, $B_{\xi v}=\sum_\eta A_{\xi\eta}T_{v\eta}$, nên $(TB)_{uv}=\sum_\xi T_{u\xi}\sum_\eta A_{\xi\eta}T_{v\eta}$, đúng tổng kép của Định nghĩa 11.23. Mỗi tích có 64 phần tử, mỗi phần tử 8 phép nhân; hai tích tốn $1\,024$, và $m/64$ khối tốn $16m$. $\square$
:::

<!-- note-topic-id: lec-11-topic-17 -->
### 5.2 Chọn hệ số chất lượng theo ngưỡng sai số

Bảng của Ví dụ 11.2 cho số byte và sai số RMS của hai ảnh ở tám giá trị $q$. Với $\varepsilon=10$, ảnh dễ hơn đạt ngưỡng ở $q$ lớn hơn. Hệ số $q$ nằm ở đầu tệp nén, nên chọn riêng $q$ cho từng ảnh không đổi bộ giải nén. Có hai cách chọn, nhờ mắt người hoặc đo sai số (Nelson và Gailly 1996, Chương 11); Thuật toán 11.34 đo sai số.

::: algorithm Thuật toán 11.34 (Chọn hệ số chất lượng: CHỌN-HỆ-SỐ)
**Đầu vào.** Ảnh $x$; ngưỡng $\varepsilon$; tập ứng viên $\mathcal Q$.

**Đầu ra.** $q\in\mathcal Q$ và dòng nén của $x$ với $q$ đó.

**Giả thiết.** Ít nhất một $q\in\mathcal Q$ đạt ngưỡng.

**Các bước.** Với $q\in\mathcal Q$ theo thứ tự giảm dần:

1. *nén thử:* $C\leftarrow$ NÉN-ẢNH($x$, $q$);
2. *đo sai số:* nếu ĐO-SAI-SỐ($x$, GIẢI-NÉN-ẢNH($C$)) $\le\varepsilon$, trả $(q,C)$.

**Chi phí.** Đơn vị đếm là phép nhân của DCT và IDCT dạng ma trận.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| nén thử, đo sai số | $\le\lvert\mathcal Q\rvert$ | $16m+16m$ phép nhân, $O(m)$ việc khác | $\le32m\lvert\mathcal Q\rvert$ |
:::

Với bộ lượng tử làm tròn và $\varepsilon\ge\beta(1)+\tfrac12$, giá trị $q_\beta$ lớn nhất có $\beta(q)+\tfrac12\le\varepsilon$ luôn đạt ngưỡng, vì Định lý 11.29 chặn từng khối và bình phương RMS của ảnh là trung bình bình phương RMS của các khối (Định nghĩa 11.1); đưa $q_\beta$ vào $\mathcal Q$ bảo đảm giả thiết.

::: example Ví dụ 11.11 (Chọn q cho CHEETAH.GS và CLOWN.GS)
**Dữ kiện.** $\varepsilon=10$, $\mathcal Q=\{1,2,3,4,5,10,15,25\}$; sai số đo theo bảng của Ví dụ 11.2. Các số đo do DCT.C cắt cụt thương sinh ra (Nhận xét 11.31), nên ví dụ không dùng $q_\beta$.

**CHEETAH.GS.** Thử $q=25$: $17{,}4$; $q=15$: $15{,}2$; $q=10$: $13{,}6$; $q=5$: $10{,}9$; $q=4$: $9{,}9\le10$, trả $q=4$ sau 5 lần thử, $11\,731$ byte.

**CLOWN.GS.** Thử $q=25$: $14{,}1$; $q=15$: $12{,}3$; $q=10$: $10{,}9$; $q=5$: $8{,}6\le10$, trả $q=5$ sau 4 lần thử, $8\,636$ byte.

**Kết luận.** Tổng $11\,731+8\,636=20\,367$ byte. Một $q=4$ chung cho cả hai ảnh tốn $11\,731+9\,674=21\,405$ byte; chọn riêng ít hơn $1\,038$ byte ($4{,}8\,\%$).
:::

![Số byte theo sai số RMS của CHEETAH.GS và CLOWN.GS ở tám giá trị q, với đường ε = 10.](img/lec-11/note-cheetah-byte-rms.svg)

Trên hình, chấm lớn của mỗi ảnh là điểm phải nhất còn nằm bên trái đường $\varepsilon=10$; đường của CLOWN.GS nằm dưới và bên trái, nên với cùng ngưỡng nó dùng được $q$ lớn hơn.

Hàm `chon_he_so` cài Thuật toán 11.34, với ba hàm của đường ống nén làm tham số.

```python fold
def chon_he_so(x, epsilon, ung_vien, nen_anh, giai_nen_anh, do_sai_so):
    """CHỌN-HỆ-SỐ: thử q giảm dần, trả (q, dòng nén) đầu tiên đạt ngưỡng.

    nen_anh, giai_nen_anh, do_sai_so là ba hàm của đường ống nén theo khối.
    """
    for q in sorted(ung_vien, reverse=True):
        dong = nen_anh(x, q)                          # nén thử
        if do_sai_so(x, giai_nen_anh(dong)) <= epsilon:   # đo sai số
            return q, dong
    raise ValueError("không q nào trong tập ứng viên đạt ngưỡng")
```

::: proposition Mệnh đề 11.35 (Tính đúng và chi phí của CHỌN-HỆ-SỐ)
**Giả thiết.** Như Thuật toán 11.34; ảnh có $m$ điểm.

**Kết luận.** $q$ trả về đạt $\varepsilon$ và là $q$ lớn nhất của $\mathcal Q$ đạt $\varepsilon$; thuật toán chạy tối đa $\lvert\mathcal Q\rvert$ lượt nén và giải nén, tức tối đa $32m\lvert\mathcal Q\rvert$ phép nhân cho biến đổi.
:::

::: proof
Thuật toán trả $q$ chỉ khi sai số đo được không quá $\varepsilon$. Các $q$ lớn hơn trong $\mathcal Q$ đã được thử trước và đều vượt ngưỡng, nên $q$ trả về lớn nhất; lập luận này không cần sai số tăng theo $q$. Giả thiết bảo đảm vòng lặp trả trước khi hết $\mathcal Q$. Mỗi lượt gồm một DCT-MA-TRẬN và một IDCT-MA-TRẬN trên $m/64$ khối, $16m+16m$ phép nhân (Mệnh đề 11.33). $\square$
:::

::: exercise Bài tập 11.5 (Chọn q với ngưỡng 8)
Dùng bảng của Ví dụ 11.2 và Thuật toán 11.34 với $\varepsilon=8$ và cùng $\mathcal Q$. (a) Tìm $q$ và số lần thử cho từng ảnh. (b) So tổng số byte với khi dùng một $q$ chung. (c) Cận của Định lý 11.29 bảo đảm những $q$ nào?
:::

::: hint
Một $q$ chung phải đạt ngưỡng trên cả hai ảnh.
:::

::: solution
**Câu (a).** CHEETAH.GS vượt ngưỡng ở $q=25$ tới $q=3$ và đạt ở $q=2$ ($6{,}9$): 7 lần thử, $18\,367$ byte. CLOWN.GS vượt ngưỡng ở $q=25$ tới $q=5$ và đạt ở $q=4$ ($7{,}9$): 5 lần thử, $9\,674$ byte.

**Câu (b).** Riêng: $18\,367+9\,674=28\,041$ byte. Chung $q=2$: $18\,367+14\,243=32\,610$ byte, nhiều hơn $4\,569$ byte ($16{,}3\,\%$).

**Câu (c).** $\beta(1)+\tfrac12\approx5{,}28\le8$ nhưng $\beta(2)+\tfrac12\approx9{,}60>8$, nên cận chỉ bảo đảm $q=1$ khi lượng tử hóa làm tròn.
:::

**Câu hỏi tự kiểm tra.**

1. Với khối $N\times N$, DCT theo định nghĩa và theo hai tích ma trận tốn bao nhiêu phép nhân? Tính cho $N=16$.
2. Nếu CHỌN-HỆ-SỐ duyệt $\mathcal Q$ theo thứ tự tăng dần và dừng ở $q$ đầu tiên vượt ngưỡng, trả $q$ ngay trước đó, kết quả có luôn đúng không?

::: solution Lời giải câu hỏi tự kiểm tra
1. Theo định nghĩa: $N^2$ hệ số, mỗi hệ số $N^2$ số hạng hai phép nhân, tức $2N^4=131\,072$ với $N=16$. Hai tích: $2N^3=8\,192$.
2. Không, trừ khi sai số tăng theo $q$: nếu sai số ở một $q$ vượt ngưỡng còn ở một $q$ lớn hơn lại đạt ngưỡng, cách duyệt tăng dần bỏ sót $q$ lớn hơn đó. Duyệt giảm dần không cần giả thiết này (Mệnh đề 11.35).
:::

CHỌN-HỆ-SỐ cần tới 8 lượt nén và giải nén mỗi ảnh, tức tối đa $8\cdot2\,048\,000=16\,384\,000$ phép nhân trên CHEETAH.GS, so với $131\,072\,000$ khi DCT tính theo định nghĩa. Nó chỉ bảo đảm ngưỡng RMS.

<!-- note-topic-id: lec-11-topic-18 -->
## 6. Chọn phương pháp nén

Ba kho cần nén: (i) nhật ký văn bản của một máy chủ, các dòng liền nhau thường lặp cùng tên dịch vụ; (ii) các tệp thực thi, mỗi tệp gồm phần mã lệnh rồi phần dữ liệu (Nelson và Gailly 1996, Chương 9); (iii) danh mục $1\,000$ ảnh xám của Mục 5. Mỗi kho cần một bộ nén của chương, kèm kết quả bảo đảm và chi phí.

::: example Ví dụ 11.12 (Ba bộ nén chuỗi trên aabaacabcabcb)
**Dữ kiện.** $x=$ `aabaacabcabcb`, $n=13$, $104$ bit thô.

**LZ77, $W=6$, $L=4$.** Thuật toán 11.6 cho năm bộ ba $(0,0,\mathrm a)$, $(1,1,\mathrm b)$, $(3,2,\mathrm c)$, $(5,2,\mathrm c)$, $(3,3,\mathrm b)$, mỗi bộ ba $3+3+8=14$ bit, tổng $70$ bit.

**LZ78, $M=8$.** Sáu cặp $(0,\mathrm a)$, $(1,\mathrm b)$, $(1,\mathrm a)$, $(0,\mathrm c)$, $(2,\mathrm c)$, $(5,\mathrm b)$, mỗi cặp $3+9=12$ bit, tổng $72$ bit.

**LZW, mã 9 bit.** Mười mã của Ví dụ 11.6, tổng $90$ bit.

**Kết luận.** Một đơn vị mã mô tả trung bình $2{,}6$ ký tự với LZ77, $2{,}17$ với LZ78 và $1{,}3$ với LZW, đều trên điểm hòa vốn $1{,}75$; $1{,}5$; $1{,}125$; LZW tốn nhiều nhất vì bảy trong mười mã là một ký tự. Mã Huffman $\mathrm a\mapsto0$, $\mathrm b\mapsto10$, $\mathrm c\mapsto11$ chỉ tốn $20$ bit, chưa kể bảng mã: cụm lặp ở đây quá ngắn. Mọi lần lặp cách lần trước không quá 5 ký tự, nên cửa sổ $W=6$ không bỏ sót cụm nào.
:::

| Phương pháp | Đặc tả | Dư thừa dùng được | Bộ nhớ | Bảo đảm | Chi phí |
|---|---|---|---|---|---|
| LZ77 | khôi phục đúng | cụm lặp trong $W$ ký tự cuối | $W+L+1$ ký tự | $y=x$ (Định lý 11.8) | mã hóa $\le nW$ phép so, giải mã $n$ phép ghi (Mệnh đề 11.9) |
| LZ78 | khôi phục đúng | cụm lặp ở mọi khoảng cách | $\le M$ mục | $y=x$ (Định lý 11.13) | kỳ vọng $O(n)$; cặp $\lceil\log_2M\rceil+9$ bit (Mệnh đề 11.14) |
| LZW | khôi phục đúng | như LZ78, không ghi ký tự thô | $\le M$ mục | $y=x$ (Định lý 11.19) | kỳ vọng $O(n)$; mã $b$ bit (Mệnh đề 11.20) |
| Nén theo khối | sai số RMS $\le\varepsilon$ | năng lượng dồn về tần số thấp | một dải 8 hàng | $E_{\mathrm{RMS}}\le\beta(q)+\tfrac12$ (Định lý 11.29) | $16m$ phép nhân mỗi chiều (Mệnh đề 11.33) |

::: exercise Bài tập 11.6 (Chọn phương pháp cho ba kho)
Với ba kho (i), (ii), (iii) ở đầu Mục 6 (Nelson và Gailly 1996, Chương 9, 11): (a) chọn cho mỗi kho một bộ nén của chương và nêu kết quả bảo đảm; (b) loại cho mỗi kho ít nhất một phương án, có lý do.
:::

::: hint
Kho (ii) có hai phần với thống kê khác nhau; xem Nhận xét 11.21 về xóa từ điển.
:::

::: solution
**Câu (a).** Kho (i): LZ77, vì cụm lặp nằm gần nhau; Định lý 11.8 bảo đảm khôi phục đúng. Kho (ii): LZW xóa từ điển khi tỷ lệ nén xấu đi, như `compress`; Định lý 11.19 áp dụng cho từng đoạn giữa hai lần xóa. Kho (iii): Thuật toán 11.27 với DCT dạng ma trận và $q$ chọn bằng Thuật toán 11.34; Định lý 11.29 chặn sai số với bộ lượng tử làm tròn.

**Câu (b).** Kho (i), (ii): loại nén mất dữ liệu, vì một byte sai làm hỏng nhật ký hay chương trình; kho (ii) cũng loại từ điển không bao giờ xóa, vì nó giữ cụm của phần mã lệnh khi đã sang phần dữ liệu. Kho (iii): loại nén bằng từ điển, vì cụm điểm ảnh hiếm khi lặp đúng từng byte.
:::

**Câu hỏi tự kiểm tra.**

1. Ở Ví dụ 11.12, mỗi bộ ba LZ77 tốn 14 bit, nhiều hơn một mã LZW 9 bit. Vì sao LZ77 vẫn tốn ít bit hơn trên chuỗi này?
2. Một kho phải khôi phục đúng từng byte, có cụm lặp cách nhau khoảng $100\,000$ ký tự. Chọn giữa LZ77 với $W=32\,768$ và LZW với $M=4\,096$, và nêu điều kiện để lựa chọn có lợi.

::: solution Lời giải câu hỏi tự kiểm tra
1. Mỗi bộ ba LZ77 ứng với $2{,}6$ ký tự, mỗi mã LZW chỉ $1{,}3$: LZ77 dùng được ngay mọi cụm trong cửa sổ, còn từ điển LZW mới có các cụm ngắn.
2. LZW: cụm lặp nằm ngoài cửa sổ $32\,768$ ký tự nên LZ77 không dùng lại được. LZW dùng lại được cụm chỉ khi cụm đã vào từ điển và từ điển không bị xóa giữa hai lần xuất hiện; mỗi mã thêm một mục, nên với cụm vài ký tự, $4\,096$ mục đầy sau khoảng $10^4$ ký tự.
:::

<!-- note-topic-id: lec-11-topic-20 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 11.1 (Danh mục 1 000 ảnh)
**Bài toán.** Một danh mục bán hàng có $1\,000$ ảnh xám $64\,000$ điểm, tổng 64 MB (Nelson và Gailly 1996, Chương 11); yêu cầu $E_{\mathrm{RMS}}\le10$ trên mỗi ảnh.

**Áp dụng và chi phí.** Thuật toán 11.27 với DCT dạng ma trận, $q$ chọn bằng Thuật toán 11.34. Nếu mọi ảnh có số đo như CHEETAH.GS, cả kho còn khoảng $1\,000\cdot11\,731$ byte, tức $11{,}7$ MB (Ví dụ 11.11), và tốn tối đa $1\,000\cdot16\,384\,000\approx1{,}6\cdot10^{10}$ phép nhân.

**Giới hạn.** Khi $q$ lớn hơn 5, biên giữa các khối $8\times8$ hiện thành ô vuông, và RMS không thay được đánh giá bằng mắt (Nelson và Gailly 1996, Chương 11).
:::

::: application Tình huống 11.2 (Nén ảnh chụp bằng LZ77)
**Bài toán.** Nén ảnh CHEETAH.GS, $64\,000$ byte, bằng LZ77 với $W=4\,096$, $L=15$.

**Mô hình và giả thiết.** Định lý 11.8 vẫn bảo đảm khôi phục đúng, nhưng mỗi bộ ba $24$ bit chỉ có lợi khi mô tả hơn 3 ký tự (Bài tập 11.2). Trên ảnh chụp, giả thiết cụm khớp dài **bị vi phạm**: trong một đường nét, vài điểm lệch một mức xám so với hàng trước (Nelson và Gailly 1996, Chương 11).

**Áp dụng và chi phí.** Nếu mỗi bộ ba mô tả 2 điểm ảnh, $32\,000$ bộ ba tốn $96\,000$ byte, gấp $1{,}5$ ảnh gốc; với LZSS, ghi mỗi điểm thành ký tự rời 9 bit tốn $72\,000$ byte, vẫn hơn ảnh gốc $12{,}5\,\%$. Bộ mã hóa tốn tối đa $nW=64\,000\cdot4\,096\approx2{,}6\cdot10^8$ phép so theo Mệnh đề 11.9(b).

**Giới hạn.** Theo Mệnh đề 10.2, ảnh chụp nằm trong nhóm đầu vào mà mô hình "cụm lặp đúng từng byte" không rút ngắn được.
:::

<!-- note-topic-id: lec-11-topic-21 -->
## Tóm tắt chương

- Rút ngắn mọi đầu vào buộc mất dữ liệu (Mệnh đề 11.22); bài toán chuỗi đòi $y=x$, bài toán ảnh đòi $E_{\mathrm{RMS}}\le\varepsilon$ (Định nghĩa 11.1).
- LZ77 phát bộ ba $(d,\ell,c)$ và giải mã chép tuần tự, đúng cả khi $\ell>d$ (Định lý 11.8); mã hóa tốn $\le nW$ phép so, mỗi bộ ba $\lceil\log_2W\rceil+\lceil\log_2(L+1)\rceil+8$ bit (Mệnh đề 11.9).
- LZ78 phát cặp $(i,c)$ và hai phía cùng thêm $D[i]\,c$, thời gian kỳ vọng $O(n)$ (Định lý 11.13, Mệnh đề 11.14).
- LZW chỉ phát mã; mã chưa có luôn là $\texttt{next\_code}$ và giải thành $w\,\operatorname{first}(w)$ (Mệnh đề 11.18); dòng $\tau$ mã $b$ bit có lợi khi $n/\tau>b/8$ (Mệnh đề 11.20).
- DCT trực chuẩn giữ tổng bình phương, nên $E_{\mathrm{RMS}}(A,\tilde A)\le\beta(q)=\tfrac12\sqrt{\tfrac1{64}\sum Q_{uv}^2}$ (Mệnh đề 11.24, Định lý 11.29).
- Khối CHEETAH.GS với $q=2$ còn $205$ bit thay cho $512$, sai số $4{,}21$ (Ví dụ 11.9); DCT dạng $T(AT^{\top})$ tốn $1\,024$ phép nhân mỗi khối thay cho $8\,192$ (Mệnh đề 11.33).
- CHỌN-HỆ-SỐ trả $q$ lớn nhất của $\mathcal Q$ đạt $\varepsilon$, không cần sai số đơn điệu (Mệnh đề 11.35); với $\varepsilon=10$, CHEETAH.GS và CLOWN.GS tốn $20\,367$ byte thay cho $21\,405$ (Ví dụ 11.11).

**Câu hỏi ôn cuối chương.**

1. Chạy MÃ-HÓA-LZ77 với $W=6$, $L=4$ trên `abcabcabcd` và giải mã lại bộ ba có $\ell>d$.
2. Một kho ảnh chụp $64\,000$ byte mỗi ảnh phải khôi phục đúng từng điểm ảnh. Chọn giữa LZW mã 12 bit và Thuật toán 11.27 với $q=1$, có lý do và số.
3. Với $q=1$, tính $Q_{00}$, $Q_{77}$ và $\beta(1)$ biết $\sum_{u,v}Q_{uv}^2=5\,856$; một ảnh tái tạo có sai số tối đa bao nhiêu theo Định lý 11.29?

::: solution Lời giải câu hỏi ôn cuối chương
1. Sau $(0,0,\mathrm a)$, $(0,0,\mathrm b)$, $(0,0,\mathrm c)$, tại $p=3$, $d=3$ khớp $\min(L,n-p-1)=4$ ký tự `abca`, phát $(3,4,\mathrm b)$; tại $p=8$, $d=3$ khớp `c`, phát $(3,1,\mathrm d)$. Giải mã $(3,4,\mathrm b)$ từ `abc`: chép $y_4\leftarrow y_1$, …, $y_7\leftarrow y_4$, trong đó $y_4$ vừa được ghi, được `abcabca`, rồi ghi $\mathrm b$.
2. LZW. Thuật toán 11.27 với $q=1$ vẫn mất dữ liệu: CHEETAH.GS có $E_{\mathrm{RMS}}=4{,}3$ (Ví dụ 11.2). LZW bảo đảm $y=x$ (Định lý 11.19), nhưng dòng nén chỉ ngắn hơn ảnh gốc khi mỗi mã mô tả trung bình hơn $12/8=1{,}5$ điểm ảnh (Mệnh đề 11.20), điều ảnh chụp có cụm khớp ngắn không bảo đảm.
3. $Q_{00}=2$, $Q_{77}=16$; $\beta(1)=\tfrac12\sqrt{5\,856/64}\approx4{,}78$; sau làm tròn điểm ảnh, $E_{\mathrm{RMS}}\le4{,}78+0{,}5=5{,}28$.
:::

<!-- note-topic-id: lec-11-topic-22 -->
## Bài tập củng cố

Bài tập 11.7–11.17 nằm trong [tệp bài tập Bài 11](material-viewer.html?doc=materials/lec-11/exercises.md&deck=lecture-11-nen-bang-tu-dien-va-nen-mat-du-lieu.html), cùng gợi ý và lời giải.

<!-- note-topic-id: lec-11-topic-23 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

Số trang của sách Nelson và Gailly là số trang của tệp PDF; tên chương giúp tra trên bản in. Số trang chiếu của CMU là số in dưới mỗi trang chiếu.

- Nelson, M. và Gailly, J.-L. (1996). *The Data Compression Book*, ấn bản 2, M&T Books.
  - Chương 7 "Dictionary-Based Compression", tr. 170–172: các ứng dụng ở Mục 1.2.
  - Chương 8 "Sliding Window Compression", tr. 174–207: Mục 2, Nhận xét 11.10, Bài tập 11.2.
  - Chương 9 "LZ78 Compression", tr. 208–226: Mục 1.2, Mục 3, Mục 6, Nhận xét 11.21, Bài tập 11.3.
  - Chương 11 "Lossy Graphics Compression", tr. 245–289 (khối Hình 11.9, tr. 258; Hình 11.14, tr. 287; chương trình DCT.C, tr. 265–286): Mục 1.3, Mục 4, Mục 5, Mục 6, Tình huống 11.1, 11.2.
- Blelloch, G. CMU 15-499, *Algorithms in the Real World: Data Compression*: phần nén bằng từ điển, trang chiếu 3–20 (Mục 2, 3); phần nén mất dữ liệu, trang chiếu 7–17 (Mục 4).
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. Chương 2 (bất biến vòng lặp): Định lý 11.8; Chương 11 (bảng băm): Mệnh đề 11.14, 11.20.
- Bài báo gốc: Ziv, J. và Lempel, A. (1977), "A Universal Algorithm for Sequential Data Compression", *IEEE Transactions on Information Theory* 23(3); Ziv, J. và Lempel, A. (1978), "Compression of Individual Sequences via Variable-Rate Coding", *IEEE Transactions on Information Theory* 24(5); Welch, T. (1984), "A Technique for High-Performance Data Compression", *IEEE Computer* 17(6).
- Đặc tả và tài liệu hệ thống (đọc ngày 2026-12-23):
  - [RFC 1950](https://www.rfc-editor.org/rfc/rfc1950) (zlib), [RFC 1951](https://www.rfc-editor.org/rfc/rfc1951) (DEFLATE), [RFC 1952](https://www.rfc-editor.org/rfc/rfc1952) (gzip): Mục 1.2, Nhận xét 11.10.
  - [PNG 1.2, Chương 5](http://www.libpng.org/pub/png/spec/1.2/PNG-Compression.html): Mục 1.2.
  - Library of Congress, [GIF 89a, fdd000133](https://www.loc.gov/preservation/digital/formats/fdd/fdd000133.shtml): Mục 1.2.
  - ISO 32000-1:2008, [bản Adobe công bố](https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/PDF32000_2008.pdf), §7.4.4 (`LZWDecode`, `FlateDecode`), §7.4.8 (`DCTDecode`): Mục 1, Nhận xét 11.21.
  - Ủy ban JPEG, [trang JPEG](https://jpeg.org/jpeg/): Mục 1.3.
  - libjpeg-turbo, [`libjpeg.txt`](https://raw.githubusercontent.com/libjpeg-turbo/libjpeg-turbo/main/doc/libjpeg.txt): Mục 1.3.
- Ghi chú Bài 10 (Định nghĩa 10.1, 10.3, 10.7, Mệnh đề 10.2, Nhận xét 10.4, Thuật toán 10.14, Hệ quả 10.19) và Bài 08 (Mục 1.3): các kết quả nhắc lại ở phần kiến thức tiên quyết.

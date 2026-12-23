# Bài tập Bài 11 — Nén bằng từ điển và nén mất dữ liệu

Các bài tập củng cố 11.7–11.17 dưới đây có gợi ý và lời giải. Bài tập 11.7–11.12 lấy từ các câu hỏi trên trang chiếu của bài giảng *Algorithms in the Real World: Data Compression* của Blelloch cho học phần CMU 15-499: phần nén bằng từ điển (viết tắt CMU-LZ) và phần nén mất dữ liệu (viết tắt CMU-L); số trang chiếu là số in dưới mỗi trang. Năm nhiệm vụ 11.13–11.17 ở mục Thực hành chạy gói mã `materials/lec-11/code/` trên dữ kiện của các bài đó. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Nhận xét, Thuật toán, Ví dụ và Tình huống 11.k là của [ghi chú Bài 11](material-viewer.html?doc=materials/lec-11/lecture-note.md&deck=lecture-11-nen-bang-tu-dien-va-nen-mat-du-lieu.html), nơi Bài tập 11.1–11.6 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 11.8, 11.9 và 11.11 dùng chuỗi `aacaacabcabaaac` của Ví dụ 11.3; Bài tập 11.10 tiếp tục Ví dụ 11.5; Bài tập 11.12 dùng khối CHEETAH.GS của Ví dụ 11.8. Các nhiệm vụ thực hành kiểm lại bằng máy các bài trước: 11.13 kiểm Bài tập 11.7 và 11.8; 11.14 kiểm 11.9; 11.15 kiểm 11.10; 11.16 kiểm 11.11; 11.17 kiểm 11.12. Năm bài 11.7, 11.8, 11.10, 11.11 và 11.12 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 11](lecture-11-nen-bang-tu-dien-va-nen-mat-du-lieu.html). Bài tập 11.7–11.12 xếp theo ba mức; 11.13–11.17 ở mục Thực hành.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Tính tốc độ bit và sai số RMS của một bộ nén (Mục 1) | 11.1 | — |
| 2. Mã hóa, giải mã LZ77 và chứng minh bộ giải mã khôi phục đúng chuỗi (Mục 2) | 11.2 | 11.7, 11.8, 11.9, 11.13, 11.14 |
| 3. Mã hóa, giải mã LZ78 và LZW, kể cả khi mã đọc vào chưa có trong từ điển (Mục 3) | 11.3 | 11.10, 11.11, 11.15, 11.16 |
| 4. Nén một khối $8\times8$ điểm ảnh và chặn sai số tái tạo theo bước lượng tử (Mục 4) | 11.4 | 11.12, 11.17 |
| 5. Đếm phép nhân của biến đổi cosine và chọn hệ số chất lượng theo ngưỡng sai số (Mục 5) | 11.5 | 11.12, 11.17 |
| 6. Chọn phương pháp nén theo đặc tả khôi phục, dạng dư thừa của dữ liệu và bộ nhớ (Mục 6) | 11.6 | — |

## Mức nhận biết

::: exercise Bài tập 11.7 (Bộ ba có độ dài khớp lớn hơn khoảng lùi; CMU-LZ, trang chiếu 6)
Bộ giải mã LZ77 (Thuật toán 11.7) đã dựng bản giải mã $y=$ `abcd`, tức $p=4$, và đọc bộ ba kế tiếp $(d,\ell,c)=(2,9,\mathrm e)$.

- (a) Giải mã bộ ba: ghi phép gán ở từng bước chép $j=1,\ldots,9$ của CHÉP-TUẦN-TỰ và cho bản giải mã sau bộ ba.
- (b) Xác định các bước chép đọc một ô được ghi ngay trong lần gọi CHÉP-TUẦN-TỰ này.
:::

::: hint
Viết vị trí nguồn của bước chép thứ $j$ theo $p$, $j$ và $d$, rồi so vị trí đó với $p$.
:::

::: solution
**Câu (a).** Bước 1 của CHÉP-TUẦN-TỰ không báo hỏng, vì $\ell=9\ge1$ và $1\le d=2\le p=4$. Bước 2 gán $y_{4+j}\leftarrow y_{2+j}$ với $j=1,\ldots,9$, theo thứ tự tăng:

| $j$ | Phép gán | Ký tự ghi |
|---|---|---|
| 1 | $y_5\leftarrow y_3$ | $\mathrm c$ |
| 2 | $y_6\leftarrow y_4$ | $\mathrm d$ |
| 3 | $y_7\leftarrow y_5$ | $\mathrm c$ |
| 4 | $y_8\leftarrow y_6$ | $\mathrm d$ |
| 5 | $y_9\leftarrow y_7$ | $\mathrm c$ |
| 6 | $y_{10}\leftarrow y_8$ | $\mathrm d$ |
| 7 | $y_{11}\leftarrow y_9$ | $\mathrm c$ |
| 8 | $y_{12}\leftarrow y_{10}$ | $\mathrm d$ |
| 9 | $y_{13}\leftarrow y_{11}$ | $\mathrm c$ |

Bước *ghi ký tự kế* của GIẢI-MÃ-LZ77 nối $y_{14}=\mathrm e$. Bản giải mã là `abcdcdcdcdcdce`, 14 ký tự.

**Câu (b).** Vị trí nguồn $2+j$ vượt $p=4$ khi $j\ge3$. Bảy bước $j=3,\ldots,9$ đọc ô $y_{2+j}$ được ghi ở bước $j-2$ của chính lần gọi này; chẳng hạn bước 3 đọc $y_5$, ô ghi ở bước 1. Hai bước đầu đọc $y_3$, $y_4$, hai ô đã có trước bộ ba.

**Kiểm tra lại.** Bản giải mã dài $4+9+1=14$ ký tự. Chín ký tự chép `cdcdcdcdc` lặp đoạn `cd` $=y_3y_4$ với chu kỳ $d=2$, đúng phép gán $y_{4+j}=y_{2+j}$ ở mọi bước.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 11.8 (Hoàn tất vết LZ77; CMU-LZ, trang chiếu 5)
Chuỗi $x=$ `aacaacabcabaaac`, $n=15$, được mã hóa bằng Thuật toán 11.6 với cỡ cửa sổ $W=6$ và độ dài khớp tối đa $L=4$. Thuật toán phát năm bộ ba $(0,0,\mathrm a)$, $(1,1,\mathrm c)$, $(3,4,\mathrm b)$, $(3,3,\mathrm a)$, $(1,2,\mathrm c)$ (Mục 2.3); sau ba bộ ba đầu, con trỏ ở $p=8$.

- (a) Tại $p=8$ và $p=12$, ghi lịch sử, vùng nhìn trước, cận $g$ và độ khớp $\ell(d)$ của từng khoảng lùi $d$; giải thích vì sao TÌM-KHỚP-DÀI-NHẤT trả đúng khoảng lùi và độ dài của hai bộ ba cuối.
- (b) Giải mã hai bộ ba đó bằng Thuật toán 11.7, tiếp từ $y=$ `aacaacab`. Với bộ ba có $\ell>d$, chỉ ra bước chép đọc một ô được ghi trong cùng bộ ba.
- (c) Đếm số phép so hai ký tự ở hai lượt tìm khớp của câu (a) và so với cận $\min(W,p_t)(\ell_t+1)$ của Mệnh đề 11.9(b).
:::

::: hint
Tại $p=8$, lịch sử gồm sáu ký tự $x[3..8]$. Với mỗi $d=1,\ldots,6$, so $x_9,x_{10},\ldots$ lần lượt với $x_{9-d},x_{10-d},\ldots$ tới lần đầu không khớp hoặc tới cận $g$.
:::

::: solution
**Câu (a).** Tại $p=8$, lịch sử là $x[3..8]=$ `caacab`, vùng nhìn trước là $x[9..12]=$ `caba` và $g=\min(4,15-8-1)=4$. Bước 2 của TÌM-KHỚP-DÀI-NHẤT cho:

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $\ell(d)$ tại $p=8$ | 0 | 0 | 3 | 0 | 0 | 2 |
| $\ell(d)$ tại $p=12$ | 2 | 0 | 1 | 0 | 0 | 1 |

Tại $p=8$, $d=3$ cho độ khớp lớn nhất: $x_9x_{10}x_{11}=$ `cab` khớp $x_6x_7x_8$, còn $x_{12}=\mathrm a$ khác $x_9=\mathrm c$. Khoảng lùi duy nhất đạt độ khớp lớn nhất là $d=3$, nên bộ ba thứ tư là $(3,3,x_{12})=(3,3,\mathrm a)$, và con trỏ lên $8+3+1=12$.

Tại $p=12$, lịch sử là $x[7..12]=$ `abcaba`, vùng nhìn trước là $x[13..15]=$ `aac` và $g=\min(4,15-12-1)=2$, chừa $x_{15}$ làm ký tự kế. Với $d=1$, $x_{13}=x_{12}=\mathrm a$ và $x_{14}=x_{13}=\mathrm a$, rồi phép so dừng vì $\ell=g$; các khoảng lùi khác cho độ khớp không quá 1. Bộ ba thứ năm là $(1,2,x_{15})=(1,2,\mathrm c)$; con trỏ lên $15=n$ và thuật toán dừng.

**Câu (b).** GIẢI-MÃ-LZ77 xử lý hai bộ ba:

- $(3,3,\mathrm a)$: chép $y_{8+j}\leftarrow y_{5+j}$ với $j=1,2,3$, rồi ghi $y_{12}\leftarrow\mathrm a$; bản giải mã là `aacaacabcaba`;
- $(1,2,\mathrm c)$: chép $y_{12+j}\leftarrow y_{11+j}$ với $j=1,2$, rồi ghi $y_{15}\leftarrow\mathrm c$; bản giải mã là `aacaacabcabaaac`.

Bộ ba $(3,3,\mathrm a)$ có $\ell=d$, nên ba ô nguồn $y_6$, $y_7$, $y_8$ đều có trước khi chép. Bộ ba $(1,2,\mathrm c)$ có $\ell=2>d=1$: bước $j=2$ đọc $y_{13}$, ô ghi ở bước $j=1$.

**Câu (c).** Một khoảng lùi tốn $\ell(d)+1$ phép so khi dừng ở một ký tự không khớp, và $\ell(d)=g$ phép so khi dừng vì chạm cận.

- Tại $p=8$: $d=3$ tốn $3+1=4$ phép so, $d=6$ tốn $2+1=3$, bốn khoảng lùi còn lại mỗi khoảng 1. Tổng $4+3+4=11$, dưới cận $\min(6,8)(3+1)=24$.
- Tại $p=12$: $d=1$ tốn $2$ phép so vì chạm cận $g=2$, $d=3$ và $d=6$ mỗi khoảng $1+1=2$, ba khoảng lùi còn lại mỗi khoảng 1. Tổng $2+2+2+3=9$, dưới cận $\min(6,12)(2+1)=18$.

**Kiểm tra lại.** Năm bộ ba phủ $1+2+5+4+3=15=n$ ký tự. Ba lượt đầu tốn $0$, $2$ và $1+2+4=7$ phép so (Ví dụ 11.3), nên cả chuỗi tốn $0+2+7+11+9=29$ phép so, đúng số ghi chú nêu sau Mệnh đề 11.9.
:::

::: exercise Bài tập 11.9 (LZSS với ngưỡng độ dài 3; CMU-LZ, trang chiếu 7)
Biến thể LZSS của Nhận xét 11.10 phát một trong hai dạng mục, với chữ số đầu là bit cờ:

- $(0,d,\ell)$: chép $\ell$ ký tự từ khoảng lùi $d$, rồi tiến con trỏ $\ell$ ký tự;
- $(1,c)$: ghi một ký tự rời $c$, rồi tiến con trỏ 1 ký tự.

Tại con trỏ $p$, bộ mã hóa tìm độ khớp dài nhất $\ell$ và khoảng lùi $d$ như TÌM-KHỚP-DÀI-NHẤT (Thuật toán 11.6), với cận $\ell\le\min(L,n-p)$ thay cho $\min(L,n-p-1)$, vì mục không mang ký tự kế. Nó phát $(0,d,\ell)$ khi $\ell\ge3$ và $(1,x_{p+1})$ khi $\ell<3$. Chuỗi $x=$ `aacaacabcabaaac`, $n=15$, được mã hóa với $W=6$, $L=4$; ba mục đầu là $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm c)$.

- (a) Xác định mục thứ tư.
- (b) Hoàn tất dãy mục tới hết chuỗi và đếm số mục của mỗi dạng.
- (c) Bit cờ chiếm 1 bit, $d$ và $\ell$ chiếm độ rộng của Mệnh đề 11.9(e), ký tự rời chiếm 8 bit. Tính số bit của dãy mục và so với 70 bit của năm bộ ba LZ77 trên cùng chuỗi.
:::

::: hint
Sau ba mục đầu, $p=3$ và lịch sử là $x[1..3]=$ `aac`; thử $d=1,2,3$.
:::

::: solution
**Câu (a).** Tại $p=3$, cận là $\min(4,15-3)=4$. Với $d=1$, $x_4=\mathrm a$ khác $x_3=\mathrm c$, nên $\ell(1)=0$. Với $d=2$, $x_4$ khớp $x_2$ nhưng $x_5=\mathrm a$ khác $x_3$, nên $\ell(2)=1$. Với $d=3$, $x[4..7]=$ `aaca` khớp $x[1..4]$, nên $\ell(3)=4$; ô nguồn $x_4$ nằm ngay trong đoạn đang mã. Độ khớp $4\ge3$, nên mục thứ tư là $(0,3,4)$ và con trỏ lên $p=7$.

**Câu (b).** Các mục tiếp theo:

| $p$ | Độ khớp lớn nhất | Mục | $p$ mới |
|---|---|---|---|
| 7 | 0: $x_8=\mathrm b$ không có trong $x[2..7]$ | $(1,\mathrm b)$ | 8 |
| 8 | 3 với $d=3$; $\ell(6)=2$ | $(0,3,3)$ | 11 |
| 11 | 1, với $d=2$ và $d=5$ | $(1,\mathrm a)$ | 12 |
| 12 | 2 với $d=1$; $x_{15}\ne x_{14}$ | $(1,\mathrm a)$ | 13 |
| 13 | 1, với $d=1,2,4$ | $(1,\mathrm a)$ | 14 |
| 14 | 1 với $d=6$, cận $\min(4,1)=1$ | $(1,\mathrm c)$ | 15 |

Dãy gồm 10 mục: $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm c)$, $(0,3,4)$, $(1,\mathrm b)$, $(0,3,3)$, $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm c)$. Có 2 mục dạng thứ nhất và 8 mục dạng thứ hai. Tại $p=12$, độ khớp 2 nhỏ hơn ngưỡng 3, nên bộ mã hóa ghi ký tự rời.

**Câu (c).** Theo Mệnh đề 11.9(e), $d$ chiếm $\lceil\log_26\rceil=3$ bit và $\ell$ chiếm $\lceil\log_25\rceil=3$ bit. Một mục $(0,d,\ell)$ tốn $1+3+3=7$ bit, một mục $(1,c)$ tốn $1+8=9$ bit. Dãy tốn $2\cdot7+8\cdot9=86$ bit, nhiều hơn 70 bit của LZ77 và ít hơn $15\cdot8=120$ bit thô. LZSS tốn một mục 9 bit cho mỗi ký tự ngoài hai đoạn khớp, tám mục trên chuỗi này; mỗi bộ ba LZ77 vừa chép một đoạn vừa mang một ký tự kế, nên năm bộ ba phủ cả 15 ký tự.

**Kiểm tra lại.** Các mục phủ $4+3+8\cdot1=15=n$ ký tự. Hai mục dạng thứ nhất có $1\le d\le p$ và thỏa $x_{p+j}=x_{p+j-d}$ với $j=1,\ldots,\ell$, đúng giả thiết của Bổ đề 11.4, nên chép tuần tự cho lại đúng hai đoạn; cùng tám ký tự rời, bộ giải mã dựng lại $x$.
:::

::: exercise Bài tập 11.10 (Hoàn tất vết LZ78 trên cây từ điển; CMU-LZ, trang chiếu 13)
Chuỗi $x=$ `aabaacabcabcb`, $n=13$, được mã hóa bằng MÃ-HÓA-LZ78 (Thuật toán 11.12). Thuật toán phát sáu cặp $(0,\mathrm a)$, $(1,\mathrm b)$, $(1,\mathrm a)$, $(0,\mathrm c)$, $(2,\mathrm c)$, $(5,\mathrm b)$ (Ví dụ 11.12); bốn cặp đầu mô tả $x[1..6]=$ `aabaac`, và sau chúng nút hiện tại là gốc 0.

- (a) Lập vết bước 2 từ $x_7$ tới hết chuỗi: với mỗi ký tự đọc, ghi nút hiện tại và kết quả TRA-CON, rồi chỉ ra ký tự làm phát mỗi cặp $(2,\mathrm c)$, $(5,\mathrm b)$.
- (b) Vẽ cây từ điển sau cặp cuối, ghi nhãn cạnh, và ghi các nút mà ĐỌC-CỤM(6) đi qua từ nút 6 lên gốc.
- (c) GIẢI-MÃ-LZ78 nhận lần lượt hai cặp $(2,\mathrm c)$, $(5,\mathrm b)$ sau bốn cặp đầu. Với mỗi cặp đó, ghi cụm ĐỌC-CỤM trả về, đoạn nối vào $y$ và nút được thêm, rồi kiểm kết luận của Định lý 11.13 sau cặp.
:::

::: hint
Cặp thứ $t$ thêm nút $t$ dưới nút $i_t$ qua cạnh $c_t$ (Định nghĩa 11.11). Dựng cây sau bốn cặp đầu, rồi từ $x_7$ đi xuống từ gốc.
:::

::: solution
**Câu (a).** Bốn cặp đầu dựng nút 1 = `a` và nút 4 = `c` dưới gốc, nút 2 = `ab` và nút 3 = `aa` dưới nút 1. Từ $x_7$:

| Ký tự đọc | Nút hiện tại | TRA-CON | Cặp phát, nút thêm |
|---|---|---|---|
| $x_7=\mathrm a$ | 0 | nút 1 | |
| $x_8=\mathrm b$ | 1 | nút 2 | |
| $x_9=\mathrm c$ | 2 | không có | $(2,\mathrm c)$, nút 5 = `abc` |
| $x_{10}=\mathrm a$ | 0 | nút 1 | |
| $x_{11}=\mathrm b$ | 1 | nút 2 | |
| $x_{12}=\mathrm c$ | 2 | nút 5 | |
| $x_{13}=\mathrm b$ | 5 | không có | $(5,\mathrm b)$, nút 6 = `abcb` |

Sau mỗi cặp, nút hiện tại trở về gốc. Chuỗi hết với $i=0$, nên bước 3 không phát cặp `EOS`.

**Câu (b).** Cây từ điển có gốc 0 và sáu nút:

- gốc 0: cạnh $\mathrm a$ tới nút 1, cạnh $\mathrm c$ tới nút 4;
- nút 1: cạnh $\mathrm a$ tới nút 3, cạnh $\mathrm b$ tới nút 2;
- nút 2: cạnh $\mathrm c$ tới nút 5;
- nút 5: cạnh $\mathrm b$ tới nút 6.

Các nút 3, 4, 6 là lá. ĐỌC-CỤM(6) đi qua các nút 6, 5, 2, 1 rồi tới gốc, gặp lần lượt các ký tự $\mathrm b$, $\mathrm c$, $\mathrm b$, $\mathrm a$; đảo thứ tự được `abcb`.

**Câu (c).** Trước cặp thứ năm, theo Ví dụ 11.5, $y=$ `aabaac` và từ điển của bộ giải mã có các nút 1–4 như bộ mã hóa.

- $(2,\mathrm c)$: ĐỌC-CỤM(2) đi qua các nút 2, 1 và trả `ab`; bộ giải mã nối `abc`, được $y=$ `aabaacabc`, và thêm nút 5 với cha 2, cạnh $\mathrm c$;
- $(5,\mathrm b)$: ĐỌC-CỤM(5) đi qua các nút 5, 2, 1 và trả `abc`; bộ giải mã nối `abcb`, được $y=$ `aabaacabcabcb`, và thêm nút 6 với cha 5, cạnh $\mathrm b$.

Sau cặp thứ năm, hai từ điển có cùng sáu mục $D[0],\ldots,D[5]$, kể cả mục rỗng $D[0]$, vì nút 5 của bộ giải mã có cùng cha và cùng nhãn cạnh như nút 5 bộ mã hóa thêm ở câu (a); và $y=x[1..9]$. Sau cặp thứ sáu, hai từ điển có cùng bảy mục $D[0],\ldots,D[6]$ và $y=x[1..13]=x$. Đó là kết luận của Định lý 11.13 với $t=5$ và $t=6$.

**Kiểm tra lại.** Câu (a) dùng 7 phép tra con, cộng 6 phép của sáu lượt ở Ví dụ 11.5 được 13, bằng số phép tra con ghi chú nêu sau Mệnh đề 11.14. Sáu cụm dài $1+2+2+1+3+4=13=n$ ký tự.
:::

::: exercise Bài tập 11.11 (Đoạn $\chi S\chi S\chi$ và mã chưa có của LZW; CMU-LZ, trang chiếu 16, chuỗi của trang chiếu 5)
Xét lượt mà bộ giải mã LZW đọc một mã chưa có trong từ điển của nó (Mệnh đề 11.18). Chuỗi $x=$ `aacaacabcabaaac`, $n=15$, chứa hai đoạn dạng $\chi S\chi S\chi$ của Mệnh đề 11.18: $x[1..7]=$ `aacaaca` với $\chi=\mathrm a$, $S=$ `ac`, và $x[12..14]=$ `aaa` với $\chi=\mathrm a$ và $S$ rỗng. Mã byte là $\mathrm a=97$, $\mathrm b=98$, $\mathrm c=99$.

- (a) Chạy MÃ-HÓA-LZW (Thuật toán 11.16) trên $x$: ghi dãy mã, các mục thêm và vị trí bắt đầu của mỗi cụm phát.
- (b) Giải dãy mã bằng GIẢI-MÃ-LZW (Thuật toán 11.17). Ở mỗi lượt, so mã đọc với $\texttt{next\_code}$ và xác định lượt nào đi nhánh *mã chưa có*.
- (c) Với mỗi đoạn $\chi S\chi S\chi$ ở trên, xác định hai cụm phát liên tiếp cần có để bộ giải mã gặp mã chưa có, theo chứng minh Mệnh đề 11.18, và giải thích vì sao các cụm phát ở câu (a) không có dạng đó.
:::

::: hint
Mã đầu tiên là một byte; mỗi lần phát mã trừ lần cuối, bộ mã hóa thêm cụm vừa phát nối ký tự làm TRA-CỤM thất bại.
:::

::: solution
**Câu (a).** Mỗi hàng là một lần *phát mã*; cột $c$ là ký tự làm TRA-CỤM thất bại:

| Vị trí | $w$ | $c$ | Mã phát | Mục thêm |
|---|---|---|---|---|
| 1 | `a` | $\mathrm a$ | 97 | 256 = `aa` |
| 2 | `a` | $\mathrm c$ | 97 | 257 = `ac` |
| 3 | `c` | $\mathrm a$ | 99 | 258 = `ca` |
| 4 | `aa` | $\mathrm c$ | 256 | 259 = `aac` |
| 6 | `ca` | $\mathrm b$ | 258 | 260 = `cab` |
| 8 | `b` | $\mathrm c$ | 98 | 261 = `bc` |
| 9 | `cab` | $\mathrm a$ | 260 | 262 = `caba` |
| 12 | `aa` | $\mathrm a$ | 256 | 263 = `aaa` |
| 14 | `ac` | (hết chuỗi) | 257 | |

Dãy mã gồm chín mã $97$, $97$, $99$, $256$, $258$, $98$, $260$, $256$, $257$.

**Câu (b).** Khi đọc $k_t$ với $t\ge2$, bộ giải mã đã thêm $t-2$ mục, nên $\texttt{next\_code}=254+t$:

| $t$ | $k_t$ | $\texttt{next\_code}$ | $e$ | Mục thêm |
|---|---|---|---|---|
| 1 | 97 | 256 | `a` | |
| 2 | 97 | 256 | `a` | 256 = `aa` |
| 3 | 99 | 257 | `c` | 257 = `ac` |
| 4 | 256 | 258 | `aa` | 258 = `ca` |
| 5 | 258 | 259 | `ca` | 259 = `aac` |
| 6 | 98 | 260 | `b` | 260 = `cab` |
| 7 | 260 | 261 | `cab` | 261 = `bc` |
| 8 | 256 | 262 | `aa` | 262 = `caba` |
| 9 | 257 | 263 | `ac` | 263 = `aaa` |

Mọi lượt có $k_t<\texttt{next\_code}$, nên không lượt nào đi nhánh *mã chưa có*. Hai lượt $t=5$ và $t=7$ có $k_t=\texttt{next\_code}-1$: mục 258 và mục 260 vừa được thêm ở lượt liền trước, nên mã đã có.

**Câu (c).** Theo chứng minh Mệnh đề 11.18, $k_t=\texttt{next\_code}$ khi và chỉ khi $w_t$ là mục bộ mã hóa thêm ngay sau lần phát $w_{t-1}$, tức $w_t=w_{t-1}\operatorname{first}(w_{t-1})$. Chiều ngược đúng vì mục đó là $w_{t-1}$ nối ký tự đầu của $w_t$, và mỗi cụm có một mã. Với $w_{t-1}=\chi S$, bộ giải mã gặp mã chưa có khi và chỉ khi hai cụm phát liên tiếp là $\chi S$ rồi $\chi S\chi$, cụm đầu bắt đầu ở đầu đoạn.

- Đoạn $x[1..7]$ cần cụm `aac` ở vị trí 1 rồi cụm `aaca` ở vị trí 4. Cụm ở vị trí 1 là `a`, vì lúc đó từ điển chỉ có các cụm một byte; mục `aac` chỉ được thêm ở lần phát thứ tư.
- Đoạn $x[12..14]$ cần cụm `a` ở vị trí 12 rồi cụm `aa` ở vị trí 13. Mục 256 = `aa` đã có, nên TRA-CỤM kéo cụm ở vị trí 12 thành `aa`, và cụm kế bắt đầu ở vị trí 14.

Trong tám cặp cụm liên tiếp của câu (a), không cặp nào có $w_t=w_{t-1}\operatorname{first}(w_{t-1})$. Đoạn $\chi S\chi S\chi$ là điều kiện cần của mã chưa có, không phải điều kiện đủ: vị trí các cụm phát còn phải rơi đúng vào đầu đoạn. Ở Ví dụ 11.7, hai cụm phát liên tiếp `ab` (vị trí 3) và `aba` (vị trí 5) có đúng dạng đó, nên mã 258 chưa có.

**Kiểm tra lại.** Nối cột $e$ được `a`·`a`·`c`·`aa`·`ca`·`b`·`cab`·`aa`·`ac` $=x$. Tám mục bộ giải mã thêm ở câu (b) trùng tám mục bộ mã hóa thêm ở câu (a).
:::

## Mức vận dụng

::: exercise Bài tập 11.12 (Biến đổi trên toàn ảnh và mã hóa theo khối; CMU-L, trang chiếu 11)
Một phép biến đổi tuyến tính dùng để nén ảnh được chọn theo ba mục tiêu:

1. khử tương quan (decorrelate): các điểm ảnh gần nhau có giá trị tương quan, tức giúp đoán nhau, còn các hệ số sau biến đổi không còn tương quan với nhau;
2. làm cho nhiều hệ số có giá trị nhỏ;
3. có những hàm cơ sở (basis function) mà mắt bỏ qua được; với DCT của Định nghĩa 11.23, hàm cơ sở là các mẫu cosine dựng từ các hàng của ma trận $T$, và mỗi hệ số là trọng số của một mẫu.

Dựa trên ba mục tiêu trên và chi phí tính toán, trả lời các câu sau và dẫn số hiệu các kết quả của ghi chú được dùng.

- (a) Giải thích vì sao áp dụng biến đổi cosine một lần trên toàn bộ ảnh là cách làm kém.
- (b) Nêu cách khắc phục.
- (c) Ảnh CHEETAH.GS có $m_{\mathrm h}=200$ hàng và $m_{\mathrm w}=320$ cột. Biến đổi trên toàn ảnh là $F=T_{\mathrm h}AT_{\mathrm w}^{\top}$, với $T_{\mathrm h}$ và $T_{\mathrm w}$ là ma trận DCT cỡ $m_{\mathrm h}$ và cỡ $m_{\mathrm w}$. Đếm số phép nhân của biến đổi này theo tổng kép và theo hai tích ma trận, rồi so với cách làm ở câu (b) theo Mệnh đề 11.30 và 11.33.
:::

::: hint
Xét lại từng mục tiêu khi vùng biến đổi lớn dần, rồi xét số số hạng của mỗi hệ số.
:::

::: solution
**Câu (a).** Gọi $m=m_{\mathrm h}m_{\mathrm w}$ là số điểm của ảnh.

- Mục tiêu 1 và 2. Các điểm cách nhau mười lăm, hai mươi vị trí hầu như không giúp đoán nhau, nên một khối $64\times64$ có thể không nén tốt hơn nhiều so với bốn khối $16\times16$ (Nelson và Gailly 1996, Chương 11, tr. 255). Tương quan mà phép biến đổi khử, cũng là nguồn của các hệ số nhỏ, nằm giữa các điểm gần nhau; vùng biến đổi lớn hơn khối nhỏ thêm được ít cho cả hai mục tiêu.
- Mục tiêu 3. Ma trận $T$ của khối $8\times8$ đã có các mẫu từ hằng số tới mẫu đổi dấu 7 lần (Định nghĩa 11.23), và bước lượng tử tăng theo tần số (Định nghĩa 11.25) áp dụng như nhau trong từng khối. Mục tiêu này không đòi vùng biến đổi lớn.
- Chi phí và bộ nhớ. Mỗi hệ số là tổng trên mọi điểm của vùng biến đổi (Định nghĩa 11.23 với vùng $8\times8$). Trên cả ảnh, $m$ hệ số, mỗi hệ số $m$ số hạng hai phép nhân, tổng $2m^2$ phép nhân, so với $128m$ khi chia khối (Mệnh đề 11.30), tức gấp $m/64$ lần. Phép biến đổi trên cả ảnh còn phải giữ cả $m$ điểm, trái giới hạn một dải $8m_{\mathrm w}$ điểm của Định nghĩa 11.3.

Vậy biến đổi trên cả ảnh lợi ít về ba mục tiêu, nhưng tốn gấp $m/64$ lần số phép nhân và phải giữ cả ảnh trong bộ nhớ.

**Câu (b).** Chia ảnh thành các khối $8\times8$ và biến đổi cosine từng khối, tức mã hóa theo khối (block coding), như Thuật toán 11.27 với DCT-MA-TRẬN của Thuật toán 11.32.

- Mục tiêu 1. Hai điểm cùng khối cách nhau không quá 7 vị trí theo mỗi chiều, gần hơn mười lăm, hai mươi vị trí.
- Mục tiêu 2. Trên khối của Ví dụ 11.8, hệ số $F_{00}$ giữ $79{,}8\,\%$ năng lượng, sáu hệ số có $u+v\le2$ giữ $84{,}9\,\%$, còn hai mươi tám hệ số có $u+v\ge8$ giữ $4{,}6\,\%$. DCT giữ tổng bình phương (Mệnh đề 11.24(c)), nên đặt hai mươi tám hệ số đó bằng 0 làm mất $4{,}6\,\%$ năng lượng của khối.
- Mục tiêu 3. Bước lượng tử $Q_{uv}=1+(1+u+v)q$ tăng theo tần số, nên hệ số của các mẫu tần số cao bị chia cho bước lớn và phần lớn về 0: với $q=2$, khối ở Ví dụ 11.9 còn 30 hệ số khác 0 trong 64, và hàng $u=7$ toàn số 0. Sai số của khối bị chặn bởi $\beta(q)$ (Định lý 11.29); khối đó có sai số $4{,}18\le\beta(2)\approx9{,}10$.
- Chi phí và bộ nhớ. DCT-MA-TRẬN tốn $1\,024$ phép nhân mỗi khối, $16m$ cho cả ảnh (Mệnh đề 11.33); bộ nén giữ một dải $8m_{\mathrm w}$ điểm (Mệnh đề 11.30(c)).

Đổi lại, khi $q$ lớn hơn 5, biên giữa các khối $8\times8$ hiện thành ô vuông (Tình huống 11.1).

**Câu (c).** Với $m=200\cdot320=64\,000$:

| Cách tính | Số phép nhân | Giá trị |
|---|---|---|
| toàn ảnh, tổng kép | $2m^2$ | $8\,192\,000\,000$ |
| toàn ảnh, hai tích | $m(m_{\mathrm h}+m_{\mathrm w})$ | $33\,280\,000$ |
| theo khối, tổng kép | $128m$ | $8\,192\,000$ |
| theo khối, hai tích | $16m$ | $1\,024\,000$ |

Hai tích của toàn ảnh là $B=AT_{\mathrm w}^{\top}$ với $200\cdot320$ phần tử, mỗi phần tử 320 phép nhân, tức $20\,480\,000$, và $F=T_{\mathrm h}B$ với $200\cdot320$ phần tử, mỗi phần tử 200 phép nhân, tức $12\,800\,000$. Theo tổng kép, toàn ảnh tốn gấp $m/64=1\,000$ lần cách chia khối; theo hai tích, gấp $(m_{\mathrm h}+m_{\mathrm w})/16=32{,}5$ lần. Biến đổi toàn ảnh bằng hai tích vẫn tốn hơn biến đổi từng khối theo tổng kép, $33\,280\,000$ so với $8\,192\,000$.

**Kiểm tra lại.** $m/64=1\,000$ bằng số khối $25\cdot40$ của CHEETAH.GS. $20\,480\,000+12\,800\,000=33\,280\,000=64\,000\cdot520$. Ở Ví dụ 11.8, $34\,596/43\,372\approx0{,}798$.
:::

## Thực hành

Năm nhiệm vụ dưới đây chạy gói mã `materials/lec-11/code/` ([tải `code.zip`](materials/lec-11/code.zip); Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó; tệp [`practice-README.md`](materials/lec-11/code/practice-README.md) liệt kê các tệp và các hàm của ghi chú, và `python3 check_practice.py` kiểm mọi con số của ghi chú. Tệp `lz77.py` cài Thuật toán 11.6 và 11.7, vết một lượt tìm khớp, bộ mã hóa có bộ đếm phép so và phép chép khối; `lz78.py` cài Thuật toán 11.12, vết từng lượt mã hóa và từ điển dựng từ một dãy cặp; `lzw.py` cài Thuật toán 11.16, 11.17 và hai bản có vết; `nen_khoi.py` cài Thuật toán 11.27 và cận $\beta(q)$; `bien_doi_ma_tran.py` chứa Thuật toán 11.32 và bộ đếm phép nhân; `du_lieu.py` chứa ba chuỗi mẫu và khối CHEETAH.GS.

::: exercise Bài tập 11.13 (Vết LZ77 bằng máy; CMU-LZ, trang chiếu 5, 6)
- (a) Dùng `vet_tim_khop` của `lz77.py` in độ khớp của mọi khoảng lùi tại $p=8$ và $p=12$ trên chuỗi `CHUOI_LZ77` của `du_lieu.py`, với $W=6$, $L=4$.
- (b) Dùng `dem_phep_so` in hai bộ ba cuối, số phép so của hai lượt cuối và tổng số phép so; kiểm bằng `giai_ma_lz77` rằng năm bộ ba giải lại đúng chuỗi.
- (c) Tiếp từ `abcd`, chép theo bộ ba $(2,9,\mathrm e)$ của Bài tập 11.7 bằng `chep_tuan_tu` và bằng phép chép khối `chep_khoi`. In hai kết quả và số ký tự phép chép khối ghi được.
:::

::: hint
`vet_tim_khop` trả một bộ (d, l, số phép so) cho mỗi khoảng lùi; `dem_phep_so` trả thêm danh sách (p, số phép so của lượt, l).
:::

::: solution
```python
from du_lieu import CHUOI_LZ77
from lz77 import chep_khoi, chep_tuan_tu, dem_phep_so, giai_ma_lz77, vet_tim_khop

for p in (8, 12):
    print(p, [(d, l) for d, l, _ in vet_tim_khop(CHUOI_LZ77, p, 6, 4)])
bo_ba, tong, luot = dem_phep_so(CHUOI_LZ77, 6, 4)
print(bo_ba[3:], luot[3:], tong)
print(giai_ma_lz77(bo_ba) == CHUOI_LZ77)
y, z = list("abcd"), list("abcd")
chep_tuan_tu(y, 2, 9)
chep_khoi(z, 2, 9)
print("".join(y) + "e", "".join(z), len(z) - 4)
```

Chương trình in:

```text
8 [(1, 0), (2, 0), (3, 3), (4, 0), (5, 0), (6, 2)]
12 [(1, 2), (2, 0), (3, 1), (4, 0), (5, 0), (6, 1)]
[(3, 3, 'a'), (1, 2, 'c')] [(8, 11, 3), (12, 9, 2)] 29
True
abcdcdcdcdcdce abcdcd 2
```

**Câu (a).** Hai dòng đầu trùng bảng $\ell(d)$ của Bài tập 11.8(a).

**Câu (b).** Hai bộ ba cuối là $(3,3,\mathrm a)$ và $(1,2,\mathrm c)$; hai lượt cuối tốn 11 và 9 phép so, cả chuỗi 29, như Bài tập 11.8(c). Năm bộ ba giải lại đúng chuỗi.

**Câu (c).** CHÉP-TUẦN-TỰ cho `abcdcdcdcdcdce` như Bài tập 11.7(a). Phép chép khối đọc cả đoạn nguồn $y[3..11]$ trước khi ghi, nhưng lúc đó $y$ có 4 ký tự, nên nó ghi được 2 ký tự `cd` và thiếu 7 ký tự.

**Kiểm tra lại.** Ở câu (b), $11\le24$ và $9\le18$, đúng cận $\min(W,p_t)(\ell_t+1)$ của Mệnh đề 11.9(b). Ở câu (c), số ký tự thiếu bằng số bước $j=3,\ldots,9$ mà Bài tập 11.7(b) chỉ ra.
:::

::: exercise Bài tập 11.14 (LZSS bằng máy; CMU-LZ, trang chiếu 7)
- (a) Viết hàm `ma_hoa_lzss(x, W, L, nguong)` theo quy tắc của Bài tập 11.9 và chạy trên `CHUOI_LZ77` với $W=6$, $L=4$ và ngưỡng 3.
- (b) Đếm số mục của mỗi dạng và số bit với độ rộng của Bài tập 11.9(c).
- (c) Viết bộ giải mã cho dãy mục và kiểm rằng nó trả lại đúng chuỗi.
:::

::: hint
Cận của độ khớp là `min(L, len(x) - p)`; mục dạng thứ nhất tiến con trỏ `l` ký tự, không phải `l + 1`.
:::

::: solution
```python
from du_lieu import CHUOI_LZ77


def ma_hoa_lzss(x, W, L, nguong=3):
    """Mục (0, d, l) khi độ khớp l >= nguong, mục (1, c) khi l < nguong."""
    muc, p = [], 0
    while p < len(x):
        gioi_han, d_tot, l_tot = min(L, len(x) - p), 0, 0
        for d in range(1, min(W, p) + 1):
            l = 0
            while l < gioi_han and x[p + l] == x[p + l - d]:
                l += 1
            if l > l_tot:
                d_tot, l_tot = d, l
        if l_tot >= nguong:
            muc.append((0, d_tot, l_tot))
            p += l_tot
        else:
            muc.append((1, x[p]))
            p += 1
    return muc


def giai_ma_lzss(muc):
    y = []
    for m in muc:
        if m[0] == 0:
            for _ in range(m[2]):
                y.append(y[-m[1]])
        else:
            y.append(m[1])
    return "".join(y)


muc = ma_hoa_lzss(CHUOI_LZ77, 6, 4)
print(muc)
so_cap = sum(1 for m in muc if m[0] == 0)
print(so_cap, len(muc) - so_cap, so_cap * (1 + 3 + 3) + (len(muc) - so_cap) * 9)
print(giai_ma_lzss(muc) == CHUOI_LZ77)
```

Chương trình in:

```text
[(1, 'a'), (1, 'a'), (1, 'c'), (0, 3, 4), (1, 'b'), (0, 3, 3), (1, 'a'), (1, 'a'), (1, 'a'), (1, 'c')]
2 8 86
True
```

**Câu (a).** Dãy mười mục trùng Bài tập 11.9(b).

**Câu (b).** 2 mục dạng thứ nhất, 8 mục dạng thứ hai, 86 bit, như Bài tập 11.9(c).

**Câu (c).** Bộ giải mã chép từng ký tự bằng `y.append(y[-m[1]])`, như `chep_tuan_tu`, nên đúng cả với mục $(0,3,4)$ có $\ell>d$.

**Kiểm tra lại.** Với cận `min(L, len(x) - p - 1)` của TÌM-KHỚP-DÀI-NHẤT, mọi độ khớp trên chuỗi này giữ nguyên, trừ tại $p=14$, nơi cận bằng 0; độ khớp 1 tại đó vẫn dưới ngưỡng, nên dãy mục không đổi.
:::

::: exercise Bài tập 11.15 (Cây từ điển LZ78 bằng máy; CMU-LZ, trang chiếu 13)
- (a) Dùng `vet_lz78` của `lz78.py` in các lượt mã hóa từ $x_7$ của chuỗi `CHUOI_TU_DIEN`; mỗi hàng gồm ký tự đọc, nút hiện tại, kết quả TRA-CON, cặp phát, mục thêm và nút hiện tại sau lượt.
- (b) Dùng `tu_dien_sau` và `cac_muc` in các mục của từ điển sau cặp cuối. Đi từ nút 6 lên gốc theo trường cha của `td["nut"]`, in các nút đi qua và so với `doc_cum(td, 6)`.
:::

::: hint
Lượt thứ $k$ của `vet_lz78` là phần tử chỉ số $k-1$, nên các lượt từ $x_7$ là `vet_lz78(x)[6:]`.
:::

::: solution
```python
from du_lieu import CHUOI_TU_DIEN
from lz78 import cac_muc, doc_cum, ma_hoa_lz78, tu_dien_sau, vet_lz78

for c, i, j, cap, muc, i_sau in vet_lz78(CHUOI_TU_DIEN)[6:]:
    print(c, i, j, cap, muc, i_sau)
td = tu_dien_sau(ma_hoa_lz78(CHUOI_TU_DIEN))
print(cac_muc(td))
j, duong = 6, []
while j != 0:
    duong.append(j)
    j = td["nut"][j][0]
print(duong, doc_cum(td, 6))
```

Chương trình in:

```text
a 0 1 None None 1
b 1 2 None None 2
c 2 None (2, 'c') (5, 'abc') 0
a 0 1 None None 1
b 1 2 None None 2
c 2 5 None None 5
b 5 None (5, 'b') (6, 'abcb') 0
{1: 'a', 2: 'ab', 3: 'aa', 4: 'c', 5: 'abc', 6: 'abcb'}
[6, 5, 2, 1] abcb
```

**Câu (a).** Bảy hàng khớp từng dòng với vết ở Bài tập 11.10(a); hai hàng phát cặp $(2,\mathrm c)$ và $(5,\mathrm b)$.

**Câu (b).** `cac_muc` in sáu mục khác rỗng $D[1],\ldots,D[6]$; cùng mục rỗng $D[0]$, từ điển có bảy mục như Bài tập 11.10(c), và sáu mục đó trùng sáu nút của cây ở Bài tập 11.10(b); đường đi 6, 5, 2, 1 cho `abcb`.

**Kiểm tra lại.** Nút hiện tại sau lượt cuối là 0, nên không có cặp `EOS`, như Bài tập 11.10(a).
:::

::: exercise Bài tập 11.16 (Mã chưa có của LZW bằng máy; CMU-LZ, trang chiếu 16)
- (a) Dùng `vet_ma_hoa_lzw` của `lzw.py` in dãy mã của `CHUOI_LZ77` và vị trí bắt đầu của mỗi cụm phát.
- (b) Dùng `vet_giai_ma_lzw` giải dãy mã, kiểm kết quả và đếm số lần nhánh *mã chưa có* được dùng.
- (c) Với mọi chuỗi trên $\{\mathrm a,\mathrm b\}$ dài từ 1 tới 8 ký tự, ghi hai tính chất: chuỗi chứa một đoạn $\chi S\chi S\chi$, và dòng mã LZW của chuỗi có một mã mà bộ giải mã đọc khi từ điển của nó chưa có mục đó. Đếm số chuỗi theo từng cặp giá trị của hai tính chất.
:::

::: hint
Đoạn bắt đầu ở vị trí $i$ với $\lvert S\rvert=s$ có dạng $\chi S\chi S\chi$ khi nó bằng đoạn $\chi S$ dài $s+1$ lặp hai lần, nối thêm $\chi$.
:::

::: solution
```python
from itertools import product
from du_lieu import CHUOI_LZ77
from lzw import ma_hoa_lzw, vet_giai_ma_lzw, vet_ma_hoa_lzw

ma, hang, so_tra = vet_ma_hoa_lzw(CHUOI_LZ77)
vt, cum = 1, []
for w, c, k, muc in hang:
    cum.append((vt, w))
    vt += len(w)
print(ma)
print(cum)
y, hang_giai = vet_giai_ma_lzw(ma)
print(y == CHUOI_LZ77, [h[3] for h in hang_giai].count("chưa có"))


def co_doan(x):
    """x có một đoạn liên tiếp dạng chi S chi S chi."""
    return any(x[i:i + 2 * s + 3] == (x[i:i + s + 1] * 2 + x[i])
               for i in range(len(x)) for s in range((len(x) - i - 3) // 2 + 1))


dem = {}
for n in range(1, 9):
    for t in product("ab", repeat=n):
        x = "".join(t)
        chua_co = any(h[3] == "chưa có" for h in vet_giai_ma_lzw(ma_hoa_lzw(x))[1])
        dem[co_doan(x), chua_co] = dem.get((co_doan(x), chua_co), 0) + 1
print(co_doan(CHUOI_LZ77), sorted(dem.items()))
```

Chương trình in:

```text
[97, 97, 99, 256, 258, 98, 260, 256, 257]
[(1, 'a'), (2, 'a'), (3, 'c'), (4, 'aa'), (6, 'ca'), (8, 'b'), (9, 'cab'), (12, 'aa'), (14, 'ac')]
True 0
True [((False, False), 110), ((True, False), 104), ((True, True), 296)]
```

**Câu (a).** Chín mã và chín vị trí là hai cột của bảng ở Bài tập 11.11(a).

**Câu (b).** Bộ giải mã trả lại đúng chuỗi, và mọi mã đọc vào đều đã có trong từ điển của nó, như Bài tập 11.11(b).

**Câu (c).** Trong 510 chuỗi, 110 chuỗi không chứa đoạn $\chi S\chi S\chi$ và không gặp mã chưa có; 296 chuỗi chứa đoạn đó và gặp mã chưa có; 104 chuỗi chứa đoạn đó mà không gặp mã chưa có, cùng nhóm với `CHUOI_LZ77`. Không chuỗi nào gặp mã chưa có mà không chứa đoạn, đúng Mệnh đề 11.18.

**Kiểm tra lại.** Có $\sum_{n=1}^{8}2^n=510$ chuỗi, và $110+104+296=510$.
:::

::: exercise Bài tập 11.17 (Phép nhân và hệ số khác 0 bằng máy; CMU-L, trang chiếu 11)
- (a) Dùng `so_phep_nhan` của `bien_doi_ma_tran.py` đếm phép nhân của `dct_khoi` và `dct_ma_tran` trên khối CHEETAH.GS sau dịch mức.
- (b) Lượng tử hệ số DCT của khối với $q=2$ bằng `luong_tu`. Với mỗi đường chéo $s=u+v$, $s=0,\ldots,14$, đếm số hệ số khác 0; in thêm $\beta(2)$.
- (c) Tính bốn số phép nhân của Bài tập 11.12(c) với $m_{\mathrm h}=200$, $m_{\mathrm w}=320$, hai tỷ lệ giữa toàn ảnh và theo khối, số điểm $m$ và số điểm $8m_{\mathrm w}$ của một dải.
:::

::: hint
Khối CHEETAH.GS là `KHOI_CHEETAH` của `du_lieu.py`; `dich_muc` trừ 128 ở mọi ô.
:::

::: solution
```python
from bien_doi_ma_tran import dct_ma_tran, so_phep_nhan
from du_lieu import KHOI_CHEETAH
from nen_khoi import beta, dct_khoi, dich_muc, luong_tu

A = dich_muc(KHOI_CHEETAH)
print(so_phep_nhan(dct_khoi, A), so_phep_nhan(dct_ma_tran, A))
F_mu = luong_tu(dct_khoi(A), 2)
khac_0 = [sum(1 for u in range(8) for v in range(8) if u + v == s and F_mu[u][v] != 0)
          for s in range(15)]
print(khac_0, sum(khac_0), round(beta(2), 2))
m_h, m_w = 200, 320
m = m_h * m_w
print(2 * m * m, m * (m_h + m_w), 128 * m, 16 * m)
print(2 * m * m // (128 * m), m * (m_h + m_w) / (16 * m), m, 8 * m_w)
```

Chương trình in:

```text
8192 1024
[1, 2, 3, 4, 2, 4, 6, 3, 2, 1, 1, 1, 0, 0, 0] 30 9.1
8192000000 33280000 8192000 1024000
1000 32.5 64000 2560
```

**Câu (a).** $8\,192$ và $1\,024$ phép nhân, đúng Mệnh đề 11.30(a) và 11.33.

**Câu (b).** 22 trong 28 ô có $u+v\le6$ khác 0, so với 8 trong 36 ô có $u+v\ge7$; ba đường chéo cuối toàn số 0. Tổng 30 hệ số khác 0 như Ví dụ 11.9, và $\beta(2)\approx9{,}10$.

**Câu (c).** Bốn số trùng bảng của Bài tập 11.12(c); hai tỷ lệ là $1\,000$ và $32{,}5$. Một dải giữ $2\,560$ trong $64\,000$ điểm.

**Kiểm tra lại.** Đường chéo $s$ có $\min(s+1,15-s)$ ô, nên các đường chéo $s\le6$ có $\sum_{s=0}^{6}(s+1)=28$ ô, các đường chéo còn lại $64-28=36$ ô.
:::

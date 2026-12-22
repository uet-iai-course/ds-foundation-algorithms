# Bài tập Bài 13 — Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối

Các bài tập củng cố 13.6–13.15 dưới đây lấy từ bài tập cuối Chương 15 của Silberschatz, Korth và Sudarshan, *Database System Concepts*, ấn bản 7 (2019), kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán, Ví dụ và Tình huống 13.k là của [ghi chú Bài 13](material-viewer.html?doc=materials/lec-13/lecture-note.md&deck=lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html), nơi Bài tập 13.1–13.5 đứng ngay sau các mục; ký hiệu và quy ước chi phí dùng như trong bảng ký hiệu của ghi chú. Bài tập 13.7 và 13.8 là hai phần của cùng bài 15.17 của sách, và Bài tập 13.8 dùng số đếm của Bài tập 13.7. Bài tập 13.9 dùng tiếp dữ kiện của Bài tập 13.1. Ba nhiệm vụ ở mục Thực hành chạy gói mã `materials/lec-13/code/` trên dữ kiện của các Bài tập 13.7–13.9 và trên hai quan hệ nhỏ của Ví dụ 13.3. Ba bài 13.7, 13.8 và 13.9 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 13](lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html). Bài tập xếp theo ba mức.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Tính số lượt trộn và chi phí của sắp xếp–trộn ngoài bộ nhớ (external sort–merge) (Mục 1, 2) | 13.2 | 13.7, 13.8, 13.13 |
| 2. Chọn số khối đệm cho mỗi đoạn và giải thích vì sao chọn thay thế (replacement selection) tạo đoạn dài hơn (Mục 3) | 13.3 | 13.6, 13.7, 13.8, 13.13 |
| 3. Chứng minh tính đúng và tính chi phí của kết nối vòng lặp lồng theo khối (block nested-loop join) (Mục 1, 4) | 13.1, 13.4 | 13.9 (phần chi phí) |
| 4. Tính chi phí của kết nối dùng chỉ mục (indexed nested-loop join), kết nối trộn (merge join) và kết nối băm (hash join) (Mục 5) | 13.5 | 13.9, 13.10, 13.11, 13.12, 13.14, 13.15 |
| 5. Chọn thuật toán kết nối theo kích thước quan hệ, bộ nhớ và chỉ mục sẵn có (Mục 6) | — | 13.9, 13.10, 13.14 |

## Mức nhận biết

::: exercise Bài tập 13.6 (Tăng số khối đệm cho mỗi đoạn; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.9, tr. 738)
Sắp xếp–trộn ngoài bộ nhớ sắp một quan hệ $b_r$ khối với $M$ khối bộ nhớ. Tăng số khối đệm $b_b$ cho mỗi đoạn đã sắp (run, sorted run) trong khi tổng bộ nhớ dành cho các đoạn giữ nguyên.

- (a) Xác định ảnh hưởng tới số lần định vị (seek) và số lần truyền khối (block transfer) của một lượt trộn (merge pass).
- (b) Xác định ảnh hưởng tới số đoạn trộn được trong một lượt và tới số lượt trộn.
- (c) Nêu cách chọn $b_b$.
:::

::: hint
Viết hai kết luận của Mệnh đề 13.13 và xem $b_b$ xuất hiện ở đâu.
:::

::: solution
**Câu (a).** Một lượt trộn không phải lượt cuối đọc mỗi khối một lần và ghi mỗi khối một lần, nên tốn $2b_r$ lần truyền, không phụ thuộc $b_b$. Theo chứng minh Mệnh đề 13.13, lượt đó đọc $\lceil b_r/b_b\rceil$ lô và ghi $\lceil b_r/b_b\rceil$ lô, mỗi lô một lần định vị: $2\lceil b_r/b_b\rceil$ lần định vị. Lượt cuối chỉ đọc: $b_r$ lần truyền, $\lceil b_r/b_b\rceil$ lần định vị. Tăng $b_b$ làm số lần định vị của mỗi lượt giảm gần tỉ lệ nghịch với $b_b$.

**Câu (b).** Bộ nhớ $M$ khối chia thành các phần $b_b$ khối, một phần cho khối ra, nên số đường trộn là $K=\lfloor M/b_b\rfloor-1$; $K$ giảm khi $b_b$ tăng. Số lượt $p=\lceil\log_K(b_r/M)\rceil$ không giảm khi $K$ giảm, và có thể tăng. Mỗi lượt thêm tốn thêm $2b_r$ lần truyền và $2\lceil b_r/b_b\rceil$ lần định vị.

**Câu (c).** Chọn $b_b$ làm nhỏ nhất tổng thời gian của Mệnh đề 13.13,
$$
\begin{aligned}
&b_r(2p+1)\,t_T\\
&+\Bigl(2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)\Bigr)\,t_S,
\end{aligned}
$$
với $p=\lceil\log_K(b_r/M)\rceil$ và $K=\lfloor M/b_b\rfloor-1$.
Hai thành phần đi ngược chiều: $b_b$ lớn làm giảm số lần định vị mỗi lượt nhưng có thể thêm lượt. Với mỗi số lượt $p$, trong các $b_b$ cho cùng $p$ lượt, $b_b$ lớn nhất cho ít lần định vị nhất. Vậy:

1. với mỗi $p=1,2,\ldots$, lấy $b_b$ lớn nhất có $K^p\ge\lceil b_r/M\rceil$, với $K=\lfloor M/b_b\rfloor-1$;
2. tính tổng thời gian của các ứng viên đó và chọn giá trị nhỏ nhất.

**Kiểm tra lại.** Với $b_r=400$, $M=25$ của Ví dụ 13.7, $\lceil b_r/M\rceil=16$. Ứng viên của các số lượt:

- $p=1$ cần $K\ge16$: $b_b=1$, $1\,848$ ms;
- $p=2$ cần $K\ge4$: $b_b=5$, $1\,288$ ms;
- $p=3$ cần $K\ge3$: $b_b=6$, $1\,748$ ms;
- $p=4$ cần $K\ge2$: $b_b=8$, $1\,888$ ms.

Mọi số trên tính theo công thức của Mệnh đề 13.13. Ứng viên nhỏ nhất là $b_b=5$, đúng dòng nhỏ nhất của bảng trong Ví dụ 13.7. Các dòng $b_b=2,6,8$ của bảng đó là số đếm trên đĩa mô phỏng, vì 25 không chia hết cho $b_b$, nên lệch đôi chút so với công thức.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 13.7 (Sắp quan hệ 40 GB trên đĩa từ; Silberschatz và cộng sự 2019, Chương 15, Exercises, bài 15.17(a)(b), tr. 739)
Sắp một quan hệ 40 GB, khối 4 KB, bộ nhớ 40 MB, bằng sắp xếp–trộn ngoài bộ nhớ. Đĩa có thời gian một lần định vị 5 ms và tốc độ truyền 40 MB/s. Dùng đơn vị thập phân: $1$ GB $=10^9$ B, $1$ MB $=10^6$ B, $1$ KB $=10^3$ B. Không tính lần ghi kết quả cuối.

- (a) Tính thời gian sắp, theo giây, với $b_b=1$ và với $b_b=100$.
- (b) Tính số lượt trộn trong mỗi trường hợp.
:::

::: hint
Đổi dữ kiện ra $b_r$, $M$ và $t_T$ trước. Với $b_b=1$ dùng Định lý 13.10, với $b_b=100$ dùng Mệnh đề 13.13.
:::

::: solution
Đổi dữ kiện:

- số khối: $b_r=4\cdot10^{10}/(4\cdot10^3)=10^7$;
- bộ nhớ: $M=4\cdot10^7/(4\cdot10^3)=10^4$ khối;
- số đoạn: $D=\lceil b_r/M\rceil=10^7/10^4=1\,000$, mỗi đoạn $10^4$ khối;
- thời gian truyền một khối: $t_T=4\cdot10^3/(4\cdot10^7)$ s $=10^{-4}$ s $=0{,}1$ ms; $t_S=5$ ms.

**Câu (a).** *Với $b_b=1$.* $K=M-1=9\,999\ge D=1\,000$, nên $p=1$. Theo Định lý 13.10:

- số lần truyền: $b_r(2p+1)=3\cdot10^7$;
- số lần định vị: $2D+b_r(2p-1)=2\,000+10^7=10\,002\,000$;
- thời gian: $3\cdot10^7\cdot0{,}1+10\,002\,000\cdot5=3\cdot10^6+50\,010\,000=53\,010\,000$ ms $=53\,010$ s.

*Với $b_b=100$.* $K=\lfloor10^4/100\rfloor-1=99$; vì $99<1\,000\le99^2=9\,801$, nên $p=\lceil\log_{99}1\,000\rceil=2$. Mỗi đoạn dài $10^4$ khối, chia hết cho 100, nên Mệnh đề 13.13 áp dụng được:

- số lần truyền: $b_r(2p+1)=5\cdot10^7$;
- số lần định vị: $2D+\lceil b_r/b_b\rceil(2p-1)=2\,000+10^5\cdot3=302\,000$;
- thời gian: $5\cdot10^7\cdot0{,}1+302\,000\cdot5=5\cdot10^6+1\,510\,000=6\,510\,000$ ms $=6\,510$ s.

Với $b_b=100$, sắp xếp thêm một lượt, tức thêm $2\cdot10^7$ lần truyền, nhưng bớt gần $9{,}7\cdot10^6$ lần định vị, nên nhanh hơn khoảng $53\,010/6\,510\approx8{,}1$ lần.

**Câu (b).** Theo các phép tính ở câu (a), phép sắp cần $p=1$ lượt trộn với $b_b=1$ và $p=2$ lượt trộn với $b_b=100$.

**Kiểm tra lại.** Với $b_b=1$, lần định vị chiếm $50\,010/53\,010\approx94\%$ thời gian. Với đơn vị nhị phân ($b_r=10\,485\,760$, $M=10\,240$, $D=1\,024$), số lượt vẫn là 1 và 2.
:::

::: exercise Bài tập 13.8 (Cùng phép sắp trên bộ nhớ flash; Silberschatz và cộng sự 2019, Chương 15, Exercises, bài 15.17(c), tr. 739)
Sắp quan hệ 40 GB của Bài tập 13.7 (khối 4 KB, bộ nhớ 40 MB, không tính lần ghi kết quả cuối) trên một thiết bị nhớ flash thay cho đĩa từ. Thiết bị có độ trễ 20 µs cho mỗi lần truy cập không liền khối trước và tốc độ truyền 400 MB/s. Tính thời gian sắp, theo giây, với $b_b=1$ và với $b_b=100$.
:::

::: hint
Số lần truyền và số lần định vị chỉ phụ thuộc $b_r$, $M$, $b_b$, nên giữ nguyên số đếm của Bài tập 13.7; chỉ đổi $t_T$ và $t_S$.
:::

::: solution
Thời gian truyền một khối: $t_T=4\cdot10^3/(4\cdot10^8)$ s $=10^{-5}$ s $=0{,}01$ ms. Độ trễ 20 µs đóng vai một lần định vị: $t_S=0{,}02$ ms.

*Với $b_b=1$.* Bài tập 13.7 cho $3\cdot10^7$ lần truyền và $10\,002\,000$ lần định vị:

- truyền: $3\cdot10^7\cdot0{,}01=3\cdot10^5$ ms $=300$ s;
- định vị: $10\,002\,000\cdot0{,}02=200\,040$ ms $=200{,}04$ s;
- tổng: $500{,}04$ s.

*Với $b_b=100$.* Bài tập 13.7 cho $5\cdot10^7$ lần truyền và $302\,000$ lần định vị:

- truyền: $5\cdot10^7\cdot0{,}01=5\cdot10^5$ ms $=500$ s;
- định vị: $302\,000\cdot0{,}02=6\,040$ ms $=6{,}04$ s;
- tổng: $506{,}04$ s.

Trên flash, $b_b=1$ nhanh hơn $b_b=100$ khoảng $1{,}2\%$, ngược với đĩa từ. Một lần định vị trên flash chỉ tốn bằng hai lần truyền khối ($t_S/t_T=2$, so với $50$ trên đĩa từ), nên bớt lần định vị không bù được lượt trộn thêm của $b_b=100$.

**Kiểm tra lại.** Hiệu thời gian bằng giá của lượt thêm trừ phần lần định vị bớt được: $2\cdot10^7\cdot0{,}01-(10\,002\,000-302\,000)\cdot0{,}02=200\,000-194\,000=6\,000$ ms $=6$ s, đúng bằng $506{,}04-500{,}04$.
:::

::: exercise Bài tập 13.9 (Ba chiến lược kết nối trên cùng hai quan hệ; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.3(b)–(d), tr. 736–737)
Quan hệ $r_1(A,B,C)$ có $20\,000$ bản ghi, 25 bản ghi mỗi khối; quan hệ $r_2(C,D,E)$ có $45\,000$ bản ghi, 30 bản ghi mỗi khối. Bộ nhớ dành cho phép kết nối có $M$ khối, $3\le M<800$; bước sắp và bước phân hoạch (partition) đọc, ghi từng khối một ($b_b=1$). Ước lượng, dưới dạng hàm của $M$, số lần truyền khối và số lần định vị khi tính $r_1\bowtie r_2$ bằng các cách sau.

- (a) Kết nối vòng lặp lồng theo khối, lần lượt với $r_1$ và với $r_2$ làm quan hệ ngoài (outer relation).
- (b) Kết nối trộn, khi hai quan hệ chưa sắp theo $C$ và các bản ghi cùng một giá trị $C$ luôn vừa bộ nhớ.
- (c) Kết nối băm với $r_1$ làm quan hệ dựng (build input, build relation) và $r_2$ làm quan hệ dò (probe input, probe relation); xác định các giá trị $M$ không cần phân hoạch đệ quy (recursive partitioning).
- (d) So sánh kết nối theo khối với $r_1$ làm quan hệ ngoài và kết nối băm của câu (c), trước hết theo số lần truyền, sau đó theo thời gian với $t_S=4$ ms, $t_T=0{,}1$ ms.
:::

::: hint
Với $b_1=800$ và $b_2=1\,500$ khối, câu (a) dùng Mệnh đề 13.22, câu (b) dùng Định lý 13.10 và Mệnh đề 13.28(c), câu (c) dùng Mệnh đề 13.32 và Nhận xét 13.33.
:::

::: solution
Số khối: $b_1=20\,000/25=800$, $b_2=45\,000/30=1\,500$.

**Câu (a).** Theo Mệnh đề 13.22, quan hệ ngoài được chia thành nhóm $M-2$ khối.

- $r_1$ ngoài, $\ell_1=\lceil800/(M-2)\rceil$: $1\,500\,\ell_1+800$ lần truyền, $2\ell_1$ lần định vị.
- $r_2$ ngoài, $\ell_2=\lceil1\,500/(M-2)\rceil$: $800\,\ell_2+1\,500$ lần truyền, $2\ell_2$ lần định vị.

Số hạng chính của cả hai đều gần $1\,200\,000/(M-2)$, nên phần làm tròn quyết định cách nào ít lần truyền hơn. Với $M=8$, $\ell_1=\lceil800/6\rceil=134$ cho $201\,800$, còn $\ell_2=\lceil1\,500/6\rceil=250$ cho $201\,500$ lần truyền. Hệ quả 13.23 chỉ bảo đảm $r_1$ ngoài không tốn hơn khi $M-2$ chia hết $800$.

**Câu (b).** Vì $M<800$, cả hai quan hệ lớn hơn bộ nhớ. Đặt $p_1=\lceil\log_{M-1}(800/M)\rceil$ và $p_2=\lceil\log_{M-1}(1\,500/M)\rceil$. Theo Mệnh đề 13.28(c), mỗi quan hệ tốn chi phí sắp của Định lý 13.10 cộng chi phí ghi bản đã sắp; bước trộn đọc mỗi khối một lần, mỗi khối một lần định vị khi $b_b=1$.

| Phần | Số lần truyền | Số lần định vị |
|---|---|---|
| sắp và ghi $r_1$ | $800(2p_1+1)+800=1\,600p_1+1\,600$ | $2\lceil800/M\rceil+800(2p_1-1)+800=2\lceil800/M\rceil+1\,600p_1$ |
| sắp và ghi $r_2$ | $1\,500(2p_2+1)+1\,500=3\,000p_2+3\,000$ | $2\lceil1\,500/M\rceil+3\,000p_2$ |
| trộn | $800+1\,500=2\,300$ | $2\,300$ |

Tổng: $1\,600p_1+3\,000p_2+6\,900$ lần truyền và $2\lceil800/M\rceil+2\lceil1\,500/M\rceil+1\,600p_1+3\,000p_2+2\,300$ lần định vị.

**Câu (c).** $r_1$ là quan hệ dựng (vai $s$ của Thuật toán 13.31), $r_2$ là quan hệ dò, $n_h=\lceil800/M\rceil$. Với $b_b=1$, Mệnh đề 13.32 cần $\lceil800/M\rceil+1\le M$:

- $M=28$: $\lceil800/28\rceil+1=30>28$, không thỏa;
- $M=29$: $\lceil800/29\rceil+1=29\le29$, thỏa; với $M>29$, $\lceil800/M\rceil\le28$ nên vẫn thỏa.

Vậy không cần phân hoạch đệ quy khi và chỉ khi $M\ge29$. Khi đó, theo Mệnh đề 13.32(b)(c):

- số lần truyền: nhiều nhất $3(800+1\,500)+4\lceil800/M\rceil=6\,900+4\lceil800/M\rceil$;
- số lần định vị: nhiều nhất $2(800+1\,500)+4\lceil800/M\rceil=4\,600+4\lceil800/M\rceil$.

Khi $3\le M\le28$, theo Nhận xét 13.33 cần $q=\lceil\log_{M-1}(800/M)\rceil$ lượt phân hoạch, mỗi lượt đọc và ghi cả hai quan hệ. Bỏ khối chưa đầy và lần định vị của bước dựng, dò: $4\,600q+2\,300$ lần truyền và $4\,600q$ lần định vị. Ví dụ, $M=10$ cho $q=2$ vì $9<80\le81$: $11\,500$ lần truyền, $9\,200$ lần định vị.

**Câu (d).** *Theo số lần truyền.*

- $M\le28$: $\ell_1\ge\lceil800/26\rceil=31$, nên kết nối theo khối tốn ít nhất $1\,500\cdot31+800=47\,300$ lần truyền; kết nối băm tốn nhiều nhất $4\,600\cdot9+2\,300=43\,700$ (bỏ khối chưa đầy), vì $q\le9$ (giá trị ở $M=3$). Kết nối băm ít hơn.
- $M\ge29$: kết nối băm tốn từ $6\,900$ tới $6\,900+4\cdot28=7\,012$ lần truyền. Kết nối theo khối tốn $1\,500\,\ell_1+800$: ít nhất $8\,300$ khi $\ell_1\ge5$, nhiều nhất $6\,800$ khi $\ell_1\le4$. Mà $\ell_1\le4$ khi và chỉ khi $800/(M-2)\le4$, tức $M\ge202$.

Kết nối băm ít lần truyền hơn khi $M\le201$, kết nối theo khối ít hơn khi $M\ge202$.

*Theo thời gian, với giả thiết $b_b=1$ của đề.* Kết nối theo khối tốn $0{,}1(1\,500\,\ell_1+800)+4\cdot2\ell_1=158\,\ell_1+80$ ms. Kết nối băm tốn ít nhất $19\,090$ ms ở mọi $M$:

- $M\ge29$: ít nhất $6\,900\cdot0{,}1+4\,600\cdot4=690+18\,400=19\,090$ ms;
- $M\le28$: $(4\,600q+2\,300)\cdot0{,}1+4\,600q\cdot4=18\,860q+230\ge19\,090$ ms.

Khi $M\ge9$, $\ell_1\le\lceil800/7\rceil=115$, nên kết nối theo khối tốn nhiều nhất $158\cdot115+80=18\,250$ ms, nhanh hơn. Với $3\le M\le8$:

| $M$ | $\ell_1$ | Theo khối (ms) | $q$ | Băm (ms) |
|---:|---:|---:|---:|---:|
| 3 | 800 | 126 480 | 9 | 169 970 |
| 4 | 400 | 63 280 | 5 | 94 530 |
| 5 | 267 | 42 266 | 4 | 75 670 |
| 6 | 200 | 31 680 | 4 | 75 670 |
| 7 | 160 | 25 360 | 3 | 56 810 |
| 8 | 134 | 21 252 | 3 | 56 810 |

Vậy với $b_b=1$, kết nối theo khối nhanh hơn ở mọi $M$: kết nối băm trả một lần định vị cho mỗi khối đọc, ghi ở bước phân hoạch, ít nhất $4\,600$ lần, tức $18\,400$ ms.

Khi $M$ đủ lớn để $(n_h+1)\,b_b\le M$ với $b_b>1$, số lần định vị của kết nối băm giảm như Ví dụ 13.16: với $M=100$, $b_b=11$, kết nối băm còn $452$ lần định vị và $2\,501{,}2$ ms. Cũng với $M=100$, kết nối theo khối chỉ tốn $1\,502$ ms, vì $r_1$ chỉ có 800 khối.

**Kiểm tra lại.** Thế $M=30$:

- (a) $\ell_1=\lceil800/28\rceil=29$: $44\,300$ lần truyền, $58$ lần định vị, $4\,662$ ms; $\ell_2=\lceil1\,500/28\rceil=54$: $44\,700$ lần truyền, $108$ lần định vị;
- (b) $p_1=1$ vì $29\ge800/30\approx26{,}7$, $p_2=2$ vì $29<50\le841$: $1\,600+6\,000+6\,900=14\,500$ lần truyền, $54+100+1\,600+6\,000+2\,300=10\,054$ lần định vị, $41\,666$ ms;
- (c) $n_h=27$, $28\le30$: nhiều nhất $7\,008$ lần truyền, $4\,708$ lần định vị, $19\,532{,}8$ ms.
:::

## Mức vận dụng

::: exercise Bài tập 13.10 (Kết nối dùng chỉ mục không phân cụm khi khóa trùng; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.4, tr. 737)
Kết nối dùng chỉ mục (Thuật toán 13.25) tra một B+-Tree không phân cụm (nonclustering index, secondary index) trên thuộc tính kết nối của quan hệ trong (inner relation) $s$, và nhiều bản ghi của $s$ có cùng giá trị thuộc tính kết nối. Kết nối trộn lai (hybrid merge join) trộn quan hệ ngoài $r$ đã sắp theo thuộc tính kết nối với các mục ở lá của chỉ mục đó, sắp các cặp thu được theo địa chỉ bản ghi của $s$, rồi đọc $s$ theo thứ tự vật lý.

- (a) Giải thích vì sao kết nối dùng chỉ mục trong trường hợp này kém hiệu quả.
- (b) Mô tả một cách dùng sắp xếp để giảm chi phí lấy các bản ghi của quan hệ trong.
- (c) Xác định điều kiện để cách ở câu (b) hiệu quả hơn kết nối trộn lai.
:::

::: hint
Viết thời gian một lần tra khi có $m$ bản ghi khớp nằm ở $m$ khối khác nhau, như Ví dụ 13.12.
:::

::: solution
**Câu (a).** Với chỉ mục không phân cụm, các bản ghi của $s$ có cùng giá trị thuộc tính kết nối nằm rải trên các khối khác nhau. Một lần tra có $m$ bản ghi khớp đọc các nút của chỉ mục rồi $m$ khối bản ghi, mỗi khối một lần định vị. Cùng một khối của $s$ bị đọc lại ở nhiều lần tra khác nhau.

Trên hai bảng mẫu (Ví dụ 13.12), bảng đăng ký học chỉ có 400 khối, nhưng $5\,000$ lần tra đọc $10\,000$ khối bản ghi: trung bình mỗi khối bị đọc 25 lần, tốn $10\,000\cdot4{,}1=41\,000$ ms.

**Câu (b).** Tách việc tra chỉ mục khỏi việc lấy bản ghi:

1. *Kết nối với lá.* Với mỗi $t_r\in r$, tra chỉ mục tới lá và ghi ra tệp các cặp ($t_r$, địa chỉ bản ghi khớp của $s$), chưa đọc khối nào của $s$.
2. *Sắp cặp.* Sắp tệp cặp theo địa chỉ bản ghi bằng Thuật toán 13.8.
3. *Quét $s$.* Đọc tệp cặp theo thứ tự đó; mỗi khối cần dùng của $s$ được đọc một lần, theo thứ tự địa chỉ tăng dần, và xuất các bản ghi $t_r\cdot t_s$.

Trên hai bảng mẫu, giả sử các nút trong của chỉ mục nằm trong bộ đệm (Nhận xét 12.20) còn các lá thì không. Chưa tính lần ghi tệp $10\,000$ cặp ở bước 1 và chi phí sắp nó ở bước 2:

- bước 1 đọc bảng sinh viên và một lá cho mỗi lần tra: $100\cdot4{,}1+5\,000\cdot4{,}1=410+20\,500=20\,910$ ms;
- bước 3 đọc nhiều nhất 400 khối của bảng đăng ký học: nhiều nhất $400\cdot4{,}1=1\,640$ ms.

Với cùng giả thiết bộ đệm, kết nối dùng chỉ mục tốn $61\,910$ ms (Ví dụ 13.12). Cách ở câu (b) rẻ hơn khi việc ghi và sắp tệp cặp tốn ít hơn $61\,910-20\,910-1\,640=39\,360$ ms.

**Câu (c).** Bước 2 và bước 3 của hai cách giống nhau. Hai cách chỉ khác ở cách tìm các mục lá khớp:

- cách ở câu (b) đọc $r$ theo bất kỳ thứ tự nào và tra chỉ mục $n_r$ lần; khi lá không nằm trong bộ đệm, mỗi lần tra đọc ít nhất một lá, tổng ít nhất $n_r(t_S+t_T)$;
- kết nối trộn lai cần $r$ đã sắp, nên khi $r$ chưa sắp phải trả thêm chi phí sắp của Định lý 13.10; sau đó nó đọc mọi lá của chỉ mục một lần theo chuỗi lá.

Đặt:

- $c_\ell$: thời gian một lần tra từ gốc tới lá, gồm mọi nút trên đường đi không nằm trong bộ đệm; khi chỉ các nút trong nằm trong bộ đệm, $c_\ell=t_S+t_T$;
- $C_r$: thời gian sắp $r$ theo Định lý 13.10; $C_r=0$ khi $r$ đã sắp hoặc vừa bộ nhớ;
- $\lambda_s$: số lá của chỉ mục; $L_s$: thời gian đọc mọi lá theo chuỗi lá, bằng $t_S+\lambda_s t_T$ khi các lá nằm trên các khối liền nhau và $\lambda_s(t_S+t_T)$ khi mỗi lá cần một lần định vị.

Cách ở câu (b) hiệu quả hơn khi
$$
n_r\,c_\ell<C_r+L_s.
$$
Hai trường hợp thỏa bất đẳng thức này:

- *Quan hệ ngoài còn ít bản ghi*: vế trái $n_r\,c_\ell$ nhỏ, còn vế phải có ít nhất $L_s$, chi phí đọc mọi lá.
- *Mọi nút của chỉ mục trên $s$, kể cả các lá, nằm trong bộ đệm, và $r$ chưa sắp và không vừa bộ nhớ*: $c_\ell=0$, vế trái bằng 0, còn kết nối trộn lai vẫn phải trả $C_r>0$.

Ngược lại, khi $r$ có nhiều bản ghi và các lá không nằm trong bộ đệm, kết nối trộn lai rẻ hơn.

**Kiểm tra lại.** Thế số của hai bảng mẫu. B+-Tree bậc 20 trên `ID` của bảng đăng ký học (Ví dụ 13.1) có $10\,000$ mục, mỗi lá khác gốc chứa từ 10 tới 19 mục (Định nghĩa 12.13), nên $527\le\lambda_s\le1\,000$ và
$$
4+527\cdot0{,}1\le L_s\le1\,000\cdot4{,}1,
$$
tức $L_s$ từ $56{,}7$ ms tới $4\,100$ ms.

- $n_r=3$ sinh viên sau một phép chọn, vừa bộ nhớ nên $C_r=0$: với $c_\ell=t_S+t_T=4{,}1$ ms, vế trái $3\cdot4{,}1=12{,}3$ ms, nhỏ hơn vế phải ít nhất $56{,}7$ ms; cách ở câu (b) thắng.
- Cả bảng sinh viên, $n_r=5\,000$, $M=3$: vế trái $5\,000\cdot4{,}1=20\,500$ ms; $C_r=1\,300\cdot0{,}1+1\,168\cdot4=4\,802$ ms (Ví dụ 13.14), nên vế phải nhiều nhất $4\,802+4\,100=8\,902$ ms; kết nối trộn lai thắng, kể cả khi mỗi lá cần một lần định vị.
:::

::: exercise Bài tập 13.11 (Nửa kết nối và phản nửa kết nối; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.10, tr. 738)
Cho hai quan hệ $r$, $s$, mỗi quan hệ là một đa tập (một bản ghi có thể xuất hiện nhiều lần), và một điều kiện $\theta$ trên cặp bản ghi.

- **Nửa kết nối** (semijoin) $r\ltimes_\theta s$: nếu bản ghi $t$ xuất hiện $n$ lần trong $r$ và có ít nhất một bản ghi $t_s\in s$ sao cho $t$, $t_s$ thỏa $\theta$, thì $t$ xuất hiện đúng $n$ lần trong kết quả; ngược lại $t$ không xuất hiện.
- **Phản nửa kết nối** (anti-semijoin) $r\mathbin{\overline{\ltimes}}_\theta s$: nếu $t$ xuất hiện $n$ lần trong $r$ và không có bản ghi $t_s\in s$ nào sao cho $t$, $t_s$ thỏa $\theta$, thì $t$ xuất hiện đúng $n$ lần trong kết quả; ngược lại $t$ không xuất hiện.

Mô tả cách tính mỗi phép toán:

- (a) bằng sắp xếp;
- (b) bằng băm.
:::

::: hint
So với kết nối trộn và kết nối băm, chỉ cần biết $t_r$ có ít nhất một bản ghi khớp hay không, không cần ghép $t_r$ với từng bản ghi khớp.
:::

::: solution
Sắp xếp và băm chỉ đưa các bản ghi khớp nhau lại gần nhau khi $\theta$ là phép so bằng; xét $\theta$ là $r.A=s.A$. Mỗi bản sao của $t$ trong $r$ là một bản ghi riêng, được đọc một lần và xuất nhiều nhất một lần, nên kết quả giữ đúng $n$ bản sao. Kết nối thì khác: $t_r$ xuất hiện một lần cho mỗi bản ghi khớp của $s$.

**Câu (a).** Sắp $r$ và $s$ theo $A$ bằng Thuật toán 13.8, rồi chạy một lượt song song như KẾT-NỐI-TRỘN. Với mỗi nhóm bản ghi của $r$ có cùng giá trị $A=v$:

1. đưa con trỏ trên $s$ qua mọi bản ghi có $A<v$;
2. nếu bản ghi hiện tại của $s$ có $A=v$: nửa kết nối xuất mọi bản ghi của nhóm, phản nửa kết nối bỏ qua nhóm;
3. nếu không (gồm cả khi $s$ đã hết): nửa kết nối bỏ qua nhóm, phản nửa kết nối xuất mọi bản ghi của nhóm.

Chỉ cần biết giá trị $v$ có trong $s$ hay không, nên không phải giữ nhóm $G_s$ trong bộ nhớ như Mệnh đề 13.28. Chi phí: sắp và ghi hai quan hệ như Mệnh đề 13.28(c), cộng $b_r+b_s$ lần truyền cho lượt song song.

**Câu (b).** Phân hoạch $r$ và $s$ theo $h(A)$ (Định nghĩa 13.29). Với mỗi $i$:

1. đọc $s_i$ và dựng trong bộ nhớ tập $W_i$ các giá trị $A$ khác nhau của $s_i$; mỗi giá trị giữ một lần;
2. đọc $r_i$; với mỗi $t_r$, nửa kết nối xuất $t_r$ khi $t_r.A\in W_i$, phản nửa kết nối xuất $t_r$ khi $t_r.A\notin W_i$.

Theo Hệ quả 13.30, mọi bản ghi của $s$ khớp $t_r$ đều nằm trong $s_i$, nên "$t_r.A\notin W_i$" tương đương "không có bản ghi nào của $s$ khớp $t_r$". Chi phí như Mệnh đề 13.32: nhiều nhất $3(b_r+b_s)+4n_h$ lần truyền; $W_i$ chỉ chứa giá trị, nên nhỏ hơn bảng băm của kết nối băm.

**Điều kiện $\theta$ bất kỳ.** Sắp xếp và băm không dùng được; dùng Thuật toán 13.20 với một bit cho mỗi bản ghi của nhóm ngoài, bật khi bản ghi đó khớp một $t_s$. Sau khi nhóm đi qua hết $s$, nửa kết nối xuất các bản ghi có bit bật, phản nửa kết nối xuất các bản ghi có bit tắt. Chi phí như Mệnh đề 13.22.

**Kiểm tra lại.** Với $r$, $s$ của Ví dụ 13.3: nửa kết nối gồm a3, b1, d8, d13, m5; phản nửa kết nối gồm f7, q6. Hai kết quả chia $r$ thành hai phần rời nhau, $5+2=7$ bản ghi. Thêm vào $s$ bản ghi dP: kết nối có 4 bản ghi với giá trị d, vì d8 và d13 mỗi bản ghi ghép với cả dN và dP, còn nửa kết nối vẫn chỉ có d8, d13, mỗi bản ghi một lần.
:::

::: exercise Bài tập 13.12 (Kết nối băm cho kết nối ngoài; Silberschatz và cộng sự 2019, Chương 15, Exercises, bài 15.21, tr. 739)
Thuật toán 13.31 tính kết nối tự nhiên (natural join) $r\bowtie s$, với $s$ là quan hệ dựng và $r$ là quan hệ dò. Kết nối ngoài trái tự nhiên (natural left outer join) của $r$ với $s$ gồm $r\bowtie s$ và mỗi bản ghi của $r$ không khớp bản ghi nào của $s$, bổ sung giá trị rỗng (null) cho các thuộc tính chỉ có ở $s$. Kết nối ngoài phải tự nhiên (natural right outer join) giữ theo cách đó các bản ghi không khớp của $s$; kết nối ngoài đầy đủ tự nhiên (natural full outer join) giữ các bản ghi không khớp của cả hai quan hệ.

- (a) Mô tả cách mở rộng kết nối băm để tính kết nối ngoài trái, kết nối ngoài phải và kết nối ngoài đầy đủ của $r$ với $s$.
- (b) Chạy thử ba thuật toán của câu (a) trên hai quan hệ nhỏ của sách, kết nối theo `ID`: quan hệ dựng $s$ là quan hệ `student` 13 bản ghi (Hình 4.1, tr. 125), quan hệ dò $r$ là quan hệ `takes` 22 bản ghi (Hình 4.2, tr. 126). Quan hệ `student` này khác bảng sinh viên $5\,000$ bản ghi của Ví dụ 13.1. Bảng dưới chép bốn thuộc tính của `student` và số bản ghi `takes` có cùng `ID`; mọi bản ghi của `takes` đều có `ID` trong bảng.

| `ID` | `name` | `dept_name` | `tot_cred` | Số bản ghi `takes` |
|---|---|---|---:|---:|
| 00128 | Zhang | Comp. Sci. | 102 | 2 |
| 12345 | Shankar | Comp. Sci. | 32 | 4 |
| 19991 | Brandt | History | 80 | 1 |
| 23121 | Chavez | Finance | 110 | 1 |
| 44553 | Peltier | Physics | 56 | 1 |
| 45678 | Levy | Physics | 46 | 3 |
| 54321 | Williams | Comp. Sci. | 54 | 2 |
| 55739 | Sanchez | Music | 38 | 1 |
| 70557 | Snow | Physics | 0 | 0 |
| 76543 | Brown | Comp. Sci. | 58 | 2 |
| 76653 | Aoi | Elec. Eng. | 60 | 1 |
| 98765 | Bourikas | Elec. Eng. | 98 | 2 |
| 98988 | Tanaka | Biology | 120 | 2 |

Các thuộc tính còn lại của `takes` là `course_id`, `sec_id`, `semester`, `year`, `grade`.
:::

::: hint
Với mỗi loại kết nối ngoài, xác định bản ghi không khớp của quan hệ nào được phát hiện ngay ở bước dò, và của quan hệ nào chỉ biết được sau khi dò hết $r_i$.
:::

::: solution
**Câu (a).** Bước phân hoạch giữ nguyên; chỉ bước dựng và bước dò thay đổi.

- *Kết nối ngoài trái (giữ bản ghi của quan hệ dò $r$).* Ở bước dò, khi $t_r\in r_i$ không tìm được bản ghi nào trong $W_i$ cùng giá trị $A$, xuất $t_r$ kèm giá trị rỗng. Theo Hệ quả 13.30, mọi bản ghi của $s$ khớp $t_r$ đều nằm trong $s_i$, nên không khớp trong $W_i$ nghĩa là không khớp trong $s$.
- *Kết nối ngoài phải (giữ bản ghi của quan hệ dựng $s$).* Ở bước dựng, mỗi bản ghi $t_s$ đưa vào $W_i$ kèm một bit *đã khớp*, đặt bằng 0. Ở bước dò, mỗi khi $t_s$ khớp một $t_r$, đặt bit của nó bằng 1. Sau khi dò hết $r_i$, quét $W_i$ và xuất mỗi $t_s$ có bit 0 kèm giá trị rỗng. Cũng theo Hệ quả 13.30, mọi bản ghi của $r$ khớp $t_s$ đều nằm trong $r_i$, nên khi $r_i$ đã dò hết, bit của $t_s$ không đổi nữa.
- *Kết nối ngoài đầy đủ.* Làm cả hai việc trên.

Bit nằm trong bộ nhớ, nên số lần truyền và số lần định vị giữ như Mệnh đề 13.32; bộ nhớ cần thêm một bit cho mỗi bản ghi của $s_i$. Với kết nối băm lai (hybrid hash join), bit của $W_0$ chỉ được quét sau khi đã đọc hết $r$. Khi phân hoạch đệ quy hay giải quyết tràn (overflow resolution), cùng cách làm áp dụng cho từng cặp phân hoạch con.

**Câu (b).** Kết nối tự nhiên có $22$ bản ghi, vì mỗi bản ghi của `takes` khớp đúng một bản ghi của `student` (Hình 4.3, tr. 128).

- *Kết nối ngoài trái* của `takes` với `student`: mọi bản ghi dò đều khớp, nên không thêm bản ghi nào; 22 bản ghi.
- *Kết nối ngoài phải* của `takes` với `student`: sau bước dò, bit của 12 sinh viên bằng 1; riêng Snow (`ID` 70557) có 0 bản ghi `takes`, nên bit vẫn bằng 0. Kết quả thêm bản ghi (70557, Snow, Physics, 0) kèm giá trị rỗng ở `course_id`, `sec_id`, `semester`, `year`, `grade`: 23 bản ghi, như Hình 4.5 (tr. 134).
- *Kết nối ngoài đầy đủ*: hợp hai phần thêm trên, 23 bản ghi.

**Kiểm tra lại.** Cột cuối của bảng có tổng $2+4+1+1+1+3+2+1+0+2+1+2+2=22$, đúng số bản ghi của `takes`, và chỉ dòng 70557 bằng 0. Số bản ghi của kết nối ngoài đầy đủ bằng số bản ghi của kết nối tự nhiên cộng số bản ghi không khớp của hai bên: $22+0+1=23$.
:::

## Thực hành

Các nhiệm vụ dưới đây chạy gói mã `materials/lec-13/code/` (Python 3.10 trở lên, chỉ thư viện chuẩn), từ thư mục đó. Tệp `chi_phi.py` chứa các công thức chi phí của ghi chú; hàm `thoi_gian(b, S, t_S, t_T)` đổi số lần truyền $b$ và số lần định vị $S$ ra mili giây.

::: exercise Bài tập 13.13 (Chọn $b_b$ cho phép sắp 40 GB; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises bài 15.9 và Exercises bài 15.17, tr. 738–739)
Dùng dữ kiện của Bài tập 13.7 và 13.8: $b_r=10^7$, $M=10^4$; đĩa từ $t_S=5$ ms, $t_T=0{,}1$ ms; bộ nhớ flash $t_S=0{,}02$ ms, $t_T=0{,}01$ ms.

- (a) Dùng `chi_phi.sap_xep(b_r, M, b_b)` và `chi_phi.thoi_gian` tính lại bốn thời gian của Bài tập 13.7 và 13.8.
- (b) Tính thời gian sắp với mọi $b_b$ chia hết $10^4$ và có $K=\lfloor M/b_b\rfloor-1\ge2$, trên đĩa từ và trên flash. Xác định $b_b$ cho thời gian nhỏ nhất trong mỗi trường hợp. Điều kiện chia hết làm mỗi đoạn ban đầu, dài $10^4$ khối, chia hết cho $b_b$, đúng giả thiết của Mệnh đề 13.13 mà `sap_xep` dùng.
:::

::: hint
Theo Bài tập 13.6(c), với mỗi số lượt $p$, tìm $K$ nhỏ nhất có $K^p\ge1\,000$, rồi ước lớn nhất của $10^4$ cho số đường $K$ đó.
:::

::: solution
**Câu (a).**

```python
import chi_phi as cp

b_r, M = 10**7, 10**4
for b_b in (1, 100):
    p, b, S = cp.sap_xep(b_r, M, b_b)
    dia_tu = cp.thoi_gian(b, S, 5.0, 0.1) / 1000      # giây
    flash = cp.thoi_gian(b, S, 0.02, 0.01) / 1000
    print(b_b, p, b, S, dia_tu, flash)
```

Chương trình in `1 1 30000000 10002000 53010.0 500.04` và `100 2 50000000 302000 6510.0 506.04`, khớp Bài tập 13.7 và 13.8.

**Câu (b).**

```python
for t_S, t_T in ((5.0, 0.1), (0.02, 0.01)):
    bang = []
    for b_b in range(1, M // 3 + 1):
        if M % b_b == 0:
            p, b, S = cp.sap_xep(b_r, M, b_b)
            bang.append((cp.thoi_gian(b, S, t_S, t_T) / 1000, b_b, p))
    print(min(bang))
```

Chương trình in `(5610.0, 250, 2)` cho đĩa từ và `(325.04, 8, 1)` cho flash.

- *Đĩa từ.* $b_b=250$: $K=39$; $39<1\,000\le39^2=1\,521$, nên $p=2$. Số lần truyền $5\cdot10^7$; số lần định vị $2\,000+40\,000\cdot3=122\,000$. Thời gian $5\,000+610=5\,610$ s. Hai lượt cần $K\ge32$ (vì $31^2=961<1\,000\le32^2$), tức $b_b\le303$; $250$ là ước lớn nhất của $10^4$ không vượt $303$.
- *Flash.* $b_b=8$: $K=1\,249\ge1\,000$, nên $p=1$. Số lần truyền $3\cdot10^7$; số lần định vị $2\,000+1\,250\,000=1\,252\,000$. Thời gian $300+25{,}04=325{,}04$ s. Một lượt cần $K\ge1\,000$, tức $b_b\le9$; $8$ là ước lớn nhất của $10^4$ không vượt $9$.

Cả hai kết quả là ứng viên của quy tắc ở Bài tập 13.6(c); trên đĩa từ, ứng viên của $p=3$ là $b_b=625$ ($K=15$), tốn $7\,410$ s. Trên đĩa từ, lần định vị đắt nên chấp nhận thêm một lượt để có $b_b$ lớn; trên flash, lượt thêm đắt hơn phần lần định vị bớt được, nên giữ một lượt.

**Kiểm tra lại.** Trên flash, $b_b=250$ tốn $500+122\,000\cdot0{,}02\cdot10^{-3}=502{,}44$ s, chậm hơn $325{,}04$ s. Trên đĩa từ, $b_b=8$ tốn $3\,000+1\,252\,000\cdot5\cdot10^{-3}=9\,260$ s, chậm hơn $5\,610$ s.
:::

::: exercise Bài tập 13.14 (Ba chiến lược kết nối theo bộ nhớ; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.3, tr. 736–737)
Dùng dữ kiện và giả thiết của Bài tập 13.9: $b_1=800$, $b_2=1\,500$, $b_b=1$, $t_S=4$ ms, $t_T=0{,}1$ ms.

- (a) Viết hàm `chi_phi_ket_noi(M)` trả số lần truyền và số lần định vị của kết nối theo khối ($r_1$ ngoài), kết nối trộn (hai quan hệ chưa sắp) và kết nối băm ($r_1$ dựng), dùng `theo_khoi`, `tron_chua_sap`, `bam`, `bam_de_quy` của `chi_phi.py`; `bam_de_quy` trả bộ ba (số lượt phân hoạch, số lần truyền, số lần định vị). In kết quả với $M=30$.
- (b) Với mọi $M$ từ 3 tới 799, xác định chiến lược ít lần truyền nhất và chiến lược nhanh nhất.
:::

::: hint
Kết nối băm cần phân hoạch đệ quy khi và chỉ khi điều kiện không đệ quy của Bài tập 13.9(c) không thỏa.
:::

::: solution
**Câu (a).**

```python
import chi_phi as cp

def chi_phi_ket_noi(M):
    n_h = cp.tran(800, M)
    if n_h + 1 <= M:
        bam = cp.bam(1_500, 800, n_h, 1)
    else:
        bam = cp.bam_de_quy(1_500, 800, M)[1:]
    return {"theo khối": cp.theo_khoi(800, 1_500, M),
            "trộn": cp.tron_chua_sap(1_500, 800, M),
            "băm": bam}

for ten, (b, S) in chi_phi_ket_noi(30).items():
    print(ten, b, S, cp.thoi_gian(b, S))
```

Với $M=30$: kết nối theo khối $44\,300$ lần truyền, $58$ lần định vị, $4\,662$ ms; kết nối trộn $14\,500$, $10\,054$, $41\,666$ ms; kết nối băm $7\,008$, $4\,708$, $19\,532{,}8$ ms, khớp phần kiểm tra lại của Bài tập 13.9.

**Câu (b).**

```python
it_truyen, nhanh = {}, {}
for M in range(3, 800):
    c = chi_phi_ket_noi(M)
    it_truyen[M] = min(c, key=lambda ten: c[ten][0])
    nhanh[M] = min(c, key=lambda ten: cp.thoi_gian(*c[ten]))
```

- Ít lần truyền nhất: kết nối băm với $3\le M\le201$, kết nối theo khối với $202\le M\le799$; kết nối trộn không lần nào ít nhất. Với $M\le28$, phép sắp $r_1$ cần $p_1=q$ lượt và phép sắp $r_2$ cần $p_2\ge q$ lượt, nên kết nối trộn tốn ít nhất $4\,600q+6\,900$ lần truyền, hơn $4\,600q+2\,300$ của kết nối băm; với $M\ge29$, nó tốn ít nhất $11\,500$, hơn $7\,012$.
- Nhanh nhất: kết nối theo khối ở mọi $M$, đúng như Bài tập 13.9(d) với $b_b=1$.

**Kiểm tra lại.** `chi_phi_ket_noi(201)` cho kết nối theo khối $8\,300$ và kết nối băm $6\,916$ lần truyền; `chi_phi_ket_noi(202)` cho $6\,800$ và $6\,916$: ranh giới nằm đúng giữa $M=201$ và $M=202$. Với $b_b=11$ và $M=100$, `cp.bam(1_500, 800, 8, 11)` cho $(6\,932, 452)$, tức $2\,501{,}2$ ms, như phần cuối lời giải Bài tập 13.9(d).
:::

::: exercise Bài tập 13.15 (Kết nối ngoài bằng kết nối băm trên đĩa mô phỏng; Silberschatz và cộng sự 2019, Chương 15, Exercises, bài 15.21, tr. 739)
Viết hàm `ket_noi_ngoai_bam(dia, tep_r, tep_s, h, n_h, f_r, giu_r, giu_s)` theo lời giải Bài tập 13.12, dùng `phan_hoach` và `ghep` của `ket_noi.py`, mỗi bản ghi là một tuple như `("a", 3)`: `giu_r` giữ các bản ghi không khớp của quan hệ dò $r$, `giu_s` giữ các bản ghi không khớp của quan hệ dựng $s$, `None` thay giá trị rỗng. Chạy hàm trên hai quan hệ của Ví dụ 13.3, $r$: a3, b1, d8, d13, f7, m5, q6 và $s$: aA, bG, cL, dN, mB, mỗi khối 2 bản ghi, với $h(v)$ là thứ tự của chữ cái $v$ chia lấy dư cho 3, $n_h=3$.

- (a) Ghi số bản ghi kết quả với bốn tổ hợp của `giu_r`, `giu_s`.
- (b) So số lần truyền và số lần định vị với hàm `ket_noi_bam` của `ket_noi.py` (kết nối băm thường) trên cùng dữ liệu.
:::

::: hint
Lưu mỗi mục của bảng băm dưới dạng danh sách `[t_s, False]` để bước dò sửa được bit *đã khớp*.
:::

::: solution
**Câu (a).**

```python
from dem_khoi import Dia
from ket_noi import phan_hoach, ghep

def ket_noi_ngoai_bam(dia, tep_r, tep_s, h, n_h, f_r, giu_r, giu_s):
    s_p = phan_hoach(dia, tep_s, h, n_h, f_r)
    r_p = phan_hoach(dia, tep_r, h, n_h, f_r)
    kq = []
    for i in range(n_h):
        bang_bam = {}                    # dựng: mỗi mục [t_s, đã khớp]
        for k in s_p[i]:
            for t_s in dia.doc(k):
                bang_bam.setdefault(t_s[0], []).append([t_s, False])
        for k in r_p[i]:                 # dò
            for t_r in dia.doc(k):
                khop = bang_bam.get(t_r[0], [])
                for muc in khop:
                    kq.append(ghep(t_r, muc[0]))
                    muc[1] = True
                if giu_r and not khop:
                    kq.append(t_r + (None,))
        if giu_s:                        # quét W_i sau khi dò hết r_i
            for cac_muc in bang_bam.values():
                for t_s, da_khop in cac_muc:
                    if not da_khop:
                        kq.append((t_s[0], None) + t_s[1:])
    return kq
```

Hàm `tao_tep` của `dem_khoi.py` ghi các bản ghi lên các khối liền nhau và đặt lại bộ đếm:

```python
from dem_khoi import tao_tep

R = [("a", 3), ("b", 1), ("d", 8), ("d", 13), ("f", 7), ("m", 5), ("q", 6)]
S = [("a", "A"), ("b", "G"), ("c", "L"), ("d", "N"), ("m", "B")]
h = lambda v: (ord(v) - ord("a") + 1) % 3

for giu_r, giu_s in ((False, False), (True, False),
                     (False, True), (True, True)):
    dia = Dia()
    tep_r, tep_s = tao_tep(dia, R, 2), tao_tep(dia, S, 2)
    kq = ket_noi_ngoai_bam(dia, tep_r, tep_s, h, 3, 2, giu_r, giu_s)
    print(giu_r, giu_s, len(kq), dia.so_truyen, dia.so_dinh_vi)
```

Bảng dưới ghi số bản ghi mà chương trình in cho bốn tổ hợp, cùng các bản ghi thêm vào kết nối tự nhiên:

| `giu_r` | `giu_s` | Số bản ghi | Bản ghi thêm vào kết nối tự nhiên |
|---|---|---:|---|
| `False` | `False` | 5 | — |
| `True` | `False` | 7 | (f, 7, None), (q, 6, None) |
| `False` | `True` | 6 | (c, None, L) |
| `True` | `True` | 8 | cả ba bản ghi trên |

**Câu (b).**

```python
from ket_noi import ket_noi_bam

dia = Dia()
tep_r, tep_s = tao_tep(dia, R, 2), tao_tep(dia, S, 2)
ket_noi_bam(dia, tep_r, tep_s, h, 3, 2)
print(dia.so_truyen, dia.so_dinh_vi)
```

Cả bốn tổ hợp và `ket_noi_bam` đều tốn $23$ lần truyền và $21$ lần định vị trên đĩa mô phỏng: bit *đã khớp* nằm trong bộ nhớ, không thêm lần đọc ghi khối nào.

**Kiểm tra lại.** Năm bản ghi của dòng `False`, `False` là kết nối tự nhiên của Ví dụ 13.3. Hàm xuất theo thứ tự phân hoạch, nên ở các dòng khác, (f, 7, None) và (c, None, L) của phân hoạch 0 đứng đầu danh sách `kq`. Các bản ghi f7, q6 và cL đúng là các bản ghi không khớp mà Ví dụ 13.3 đã chỉ ra, nên kết nối ngoài đầy đủ có $5+2+1=8$ bản ghi.
:::

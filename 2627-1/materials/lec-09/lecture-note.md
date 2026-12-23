# Bài 09 — Dòng dữ liệu: đếm, mômen và cửa sổ

Một trang web muốn biết trong tháng có bao nhiêu người dùng khác nhau ghé thăm, mỗi người nhận diện bằng một địa chỉ IPv4, và một URL được truy cập bao nhiêu lần trong $10^9$ lượt truy cập gần nhất. Câu hỏi trung tâm của chương: đọc dòng một lượt với vài trăm byte, ta đếm gần đúng được với sai số bao nhiêu? Chúng ta trả lời bằng năm đối tượng:

- số phần tử khác nhau: thuật toán Flajolet–Martin và phép gộp nhiều hàm băm;
- mômen bậc hai: biến AMS;
- tần suất từng phần tử: phác thảo Count-Min (Count-Min sketch);
- số bit 1 gần đây: thuật toán DGIM;
- phần tử phổ biến gần đây: cửa sổ suy giảm mũ.

[Bộ trang chiếu Bài 09](lecture-09-dong-du-lieu-dem-momen-va-cua-so.html) trình bày cùng chủ đề; [tệp bài tập Bài 09](material-viewer.html?doc=materials/lec-09/exercises.md&deck=lecture-09-dong-du-lieu-dem-momen-va-cua-so.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Đặc tả hai bài toán đếm trên dòng và chọn thuật toán theo đại lượng cần đếm (Mục 1, Tóm tắt chương).
2. Chạy thuật toán Flajolet–Martin và chứng minh cận sai số của nó, kể cả khi gộp nhiều hàm băm (Mục 2, 3.1).
3. Chạy biến AMS và chứng minh nó ước lượng không chệch mômen bậc hai (Mục 3.2).
4. Chọn tham số của phác thảo Count-Min và chứng minh bảo đảm sai số của nó (Mục 3.3).
5. Duy trì biểu diễn DGIM và chứng minh bộ nhớ $O(\log^2N)$ bit, sai số tương đối 50% (Mục 4).
6. Cập nhật cửa sổ suy giảm mũ và chặn số điểm của thuật toán phần tử phổ biến (Mục 5).

<!-- note-topic-id: lec-09-topic-01 -->
## Kiến thức tiên quyết

Các mục có ghi CTDL nhắc lại kiến thức của học phần Cấu trúc dữ liệu và giải thuật.

- **Thuật toán dòng một lượt** (Định nghĩa 08.1, Thuật toán 08.2). Mỗi phần tử được đọc đúng một lần; CẬP-NHẬT nhận trạng thái sau $r-1$ phần tử cùng $x_r$ và trả trạng thái sau $r$ phần tử; TRẢ-LỜI chỉ đọc trạng thái.
- **Chi phí của thuật toán dòng** (Định nghĩa 08.3; Bài 08, Mục 1.3). Chi phí gồm bộ nhớ, số phép toán mỗi phần tử, số lượt đọc và sai số. Một bộ đếm nhận các giá trị $0,1,\ldots,r$ cần $\lceil\log_2(r+1)\rceil$ bit.
- **Hàm băm** (Định nghĩa 01.20; giả thiết $h$ cố định của Mệnh đề 08.10). Một hàm băm đã chọn cho cùng giá trị trên cùng khóa ở mọi lần gọi.
- **Lấy mẫu hồ chứa** (Thuật toán 08.16, Định lý 08.17). Hồ có $s$ ô. Phần tử thứ $r\le s$ vào ô $r$; với $r>s$, RÚT-VỊ-TRÍ($r$) trả $j$ đều trên $\{1,\ldots,r\}$, độc lập với các lần rút trước, và phần tử thứ $r$ thay ô $j$ khi $j\le s$. Sau $r\ge s$ phần tử, mỗi phần tử đã đọc có mặt trong hồ với xác suất $s/r$.
- **Bất đẳng thức Markov** (Bổ đề 01.24). Với biến ngẫu nhiên $Z\ge0$ và $\alpha>0$, $\Pr[Z\ge\alpha]\le\mathbb E[Z]/\alpha$.
- **Công cụ xác suất** (học phần Xác suất thống kê). Kỳ vọng của tổng bằng tổng các kỳ vọng, không cần độc lập; biến chỉ báo (indicator variable) $\mathbf 1[E]$ của biến cố $E$ có $\mathbb E[\mathbf 1[E]]=\Pr[E]$. Cận hợp (union bound): $\Pr[E_1\cup\cdots\cup E_n]\le\Pr[E_1]+\cdots+\Pr[E_n]$. Với các biến cố độc lập, xác suất của giao bằng tích các xác suất. Trung bình của $n$ biến độc lập cùng phân phối có phương sai bằng phương sai của một biến chia cho $n$ (chứng minh Mệnh đề 05.18).
- **Hai bất đẳng thức và một tổng** (Giải tích). $1-z\le e^{-z}$ với mọi số thực $z$; $\binom{q}{j}\le2^q$; với $z\ne1$, $1+z+\cdots+z^{n-1}=(1-z^n)/(1-z)$.
- **Nguyên lý chuồng bồ câu** (pigeonhole principle). Đặt $n+1$ vật vào $n$ ngăn thì có một ngăn chứa ít nhất hai vật.
- **Chi phí khấu hao** (CTDL). Chi phí khấu hao của một phép toán trong một dãy phép toán là tổng chi phí của cả dãy chia cho số phép toán; một phép đơn lẻ có thể tốn hơn mức này.

**Câu hỏi ôn nhanh.**

1. Một bộ đếm phải nhận mọi giá trị từ $0$ tới $10^9$. Nó cần bao nhiêu bit?
2. Hồ chứa có $s=2$ ô đã đọc 5 phần tử. Phần tử thứ 3 có mặt trong hồ với xác suất nào?
3. Biến $Z\ge0$ có $\mathbb E[Z]=4$. Chặn $\Pr[Z\ge8]$ bằng bất đẳng thức Markov.

::: solution Lời giải câu hỏi ôn nhanh
1. $\lceil\log_2(10^9+1)\rceil=30$, vì $2^{29}=536\,870\,912<10^9+1\le2^{30}=1\,073\,741\,824$.
2. $s/r=2/5$ theo Định lý 08.17.
3. $\Pr[Z\ge8]\le4/8=1/2$.
:::

## Bảng ký hiệu

Mỗi ký hiệu trong bảng giữ một nghĩa trong cả chương; $i$, $j$ làm chỉ số chạy, các ký hiệu chỉ dùng trong một mục được gọi tên ở nơi định nghĩa.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $x_1,x_2,\ldots$; $x_i$ | các phần tử của dòng theo thứ tự đến; phần tử ở vị trí $i$, còn gọi là mốc thời gian (timestamp) $i$ | phần tử của $\mathcal U$; ở Mục 4 là bit |
| $r$ | số phần tử đã đọc, cũng là mốc thời gian của phần tử mới nhất | số nguyên không âm |
| $\mathcal U$; $u$ | tập vũ trụ gồm mọi phần tử có thể đến; một phần tử của nó | tập hữu hạn |
| $f_u$ | tần suất của $u$ trong $x_1,\ldots,x_r$ | số nguyên không âm |
| $F_p$; $p$ | mômen bậc $p$ của dòng; bậc của mômen | số nguyên không âm |
| $d$ | số phần tử phân biệt đã đọc, $d=F_0$ | số nguyên không âm |
| $h$; $h^{(j)}$; $L$ | hàm băm của thuật toán Flajolet–Martin; hàm thứ $j$ khi chạy nhiều hàm; số bit của giá trị băm | $\mathcal U\to\{0,1\}^L$ |
| $\rho(\mathbf s)$; $\ell$ | độ dài đuôi của chuỗi bit $\mathbf s$; một ngưỡng độ dài đuôi | $\{0,\ldots,L\}$ |
| $R$; $R_j$ | độ dài đuôi lớn nhất đã thấy ($-1$ khi chưa đọc phần tử nào); của hàm thứ $j$ | $\{-1,0,\ldots,L\}$ |
| $\lambda$ | hệ số sai trong cận hai phía của Flajolet–Martin | số thực, $\lambda\ge2$ |
| $q$; $Y_j$ | số hàm băm chạy song song; ước lượng $2^{R_j}$ của hàm thứ $j$ | số nguyên dương |
| $N$; $k$ | độ dài cửa sổ; độ dài hậu tố được hỏi | $1\le k\le N$ |
| $y_k$; $\widehat y_k$ | số bit 1 trong $k$ vị trí cuối; ước lượng DGIM của nó | số nguyên; bội của $1/2$ |
| $\Pr$; $\mathbb E$; $\operatorname{Var}$; $\mathbf 1[E]$ | xác suất; kỳ vọng; phương sai; biến chỉ báo của biến cố $E$ | |

Số thập phân dùng dấu phẩy, ví dụ $0{,}135$; số lớn nhóm ba chữ số bằng khoảng trắng hẹp, ví dụ $8\,110$. Chuỗi bit viết bit cao bên trái, nên "đuôi" là các bit bên phải. Tên phần tử trong ví dụ viết chữ đứng, như $\mathrm a,\mathrm b,\mathrm c,\mathrm d$, để không lẫn với thùng $b$ của Mục 4.
<!-- note-topic-id: lec-09-topic-02 -->
## 1. Đếm trên dòng dữ liệu với bộ nhớ nhỏ

Bài 08 cho hai công cụ: hồ chứa giữ một mẫu đều, trong đó mỗi phần tử đã đọc có mặt với xác suất $s/r$ (Định lý 08.17); bộ lọc Bloom trả lời "khóa $v$ đã được chèn chưa" và không loại nhầm khóa đã chèn (Định lý 08.25). Không công cụ nào cho số phần tử khác nhau của dòng. Đếm chính xác số địa chỉ IPv4 khác nhau bằng một véc-tơ đánh dấu từng địa chỉ cần $2^{32}$ bit, tức 512 MiB cho mỗi trang web; một nghìn trang cần 500 GiB. Ta thay các lời giải chính xác bằng ước lượng có cận sai số, bảo đảm theo xác suất hoặc tất định, với bộ nhớ nhỏ hơn nhiều so với số phần tử khác nhau và độ dài đoạn được hỏi.

![Sơ đồ cấu trúc Bài 09: Mục 1 ở trên; cột trái, đếm trên toàn dòng, gồm Mục 2 và Mục 3; cột phải, đếm trong cửa sổ trượt, gồm Mục 4 và Mục 5.](img/lec-09/note-cau-truc-chuong-09.svg)

Cột trái của hình đếm trên toàn dòng, cột phải đếm trong đoạn gần đây. Nhãn trên mỗi mũi tên là giới hạn của thuật toán phía trên. Mục 3 khắc phục giới hạn của Mục 2 bằng phép gộp, rồi thêm hai đại lượng $F_2$ và $f_u$; Mục 5 đổi cửa sổ có biên cứng thành trọng số giảm theo tuổi.

### 1.1 Tần suất và mômen

::: example Ví dụ 09.1 (Dòng mười lăm phần tử)
**Dữ kiện.** Dòng gồm mười lăm phần tử, theo thứ tự đến (Leskovec và cộng sự 2020, Ví dụ 4.7):
$$
\begin{aligned}&\mathrm{a},\mathrm{b},\mathrm{c},\mathrm{b},\mathrm{d},\mathrm{a},\mathrm{c},\mathrm{d},\\&\mathrm{a},\mathrm{b},\mathrm{d},\mathrm{c},\mathrm{a},\mathrm{a},\mathrm{b}.\end{aligned}
$$

**Tính.** Các vị trí của từng phần tử:

| Phần tử | Vị trí | Số lần |
|---|---|---:|
| $\mathrm a$ | 1, 6, 9, 13, 14 | 5 |
| $\mathrm b$ | 2, 4, 10, 15 | 4 |
| $\mathrm c$ | 3, 7, 12 | 3 |
| $\mathrm d$ | 5, 8, 11 | 3 |

Từ bảng: dòng có 4 phần tử khác nhau; $\mathrm a$ xuất hiện 5 lần; tổng bình phương số lần xuất hiện là $5^2+4^2+3^2+3^2=59$. Ba số này chỉ cần cột "Số lần". Trong 8 phần tử cuối, ở vị trí 8 đến 15, $\mathrm a$ xuất hiện 3 lần, ở vị trí 9, 13, 14; số này cần thêm cột vị trí.
:::

::: definition Định nghĩa 09.1 (Tần suất và mômen bậc $p$)
Cho dòng $x_1,\ldots,x_r$ gồm các phần tử của tập vũ trụ (universal set) $\mathcal U$.

- **Tần suất** (frequency) của $u\in\mathcal U$ là số vị trí mang $u$:
$$
f_u=\bigl\lvert\{i\le r: x_i=u\}\bigr\rvert .
$$
- **Mômen bậc $p$** (moment of order $p$), với $p$ nguyên không âm, là
$$
F_p=\sum_{u\in\mathcal U}f_u^{\,p},
$$
với quy ước $0^0=0$.

Mômen $F_0$ là **số phần tử phân biệt** (number of distinct elements), ký hiệu $d$; mômen $F_1=r$ là độ dài dòng; mômen $F_2$ còn gọi là **số bất ngờ** (surprise number).
:::

Quy ước $0^0=0$ khiến $F_0$ chỉ đếm các phần tử đã xuất hiện. Trên Ví dụ 09.1, độ dài dòng là $F_1=15$, không phải $F_0=4$, và $F_2=59$ khác $F_1^2=225$.

Với cùng độ dài và cùng số phần tử phân biệt, phân phối càng lệch thì $F_2$ càng lớn, nên $F_2$ đo mức lặp lại mà $F_0$ không thấy.

::: example Ví dụ 09.2 (Hai phân phối cùng độ dài, cùng số phần tử phân biệt)
**Dữ kiện.** Hai dòng dài $r=100$, mỗi dòng có $d=11$ phần tử phân biệt (Leskovec và cộng sự 2020, Ví dụ 4.6).

**Tính.** Ở dòng đều nhất, một phần tử xuất hiện 10 lần và mười phần tử xuất hiện 9 lần:
$$
\begin{aligned}F_2&=10^2+10\cdot9^2\\&=100+810=910 .\end{aligned}
$$
Ở dòng lệch nhất, một phần tử xuất hiện 90 lần và mười phần tử xuất hiện 1 lần:
$$
\begin{aligned}F_2&=90^2+10\cdot1^2\\&=8\,100+10=8\,110 .\end{aligned}
$$
Hai dòng có cùng $F_0=11$ và $F_1=100$, còn $F_2$ chênh gần 9 lần.
:::

### 1.2 Bài toán đếm trên toàn dòng

Bài toán thứ nhất hỏi ba số đầu của Ví dụ 09.1 khi bảng tần suất không vừa bộ nhớ.

::: definition Định nghĩa 09.2 (Bài toán đếm trên toàn dòng)
**Đầu vào.** Dòng $x_1,x_2,\ldots$ trên tập vũ trụ $\mathcal U$, đọc một lượt (Định nghĩa 08.1); một truy vấn có thể đến sau phần tử thứ $r$ bất kỳ.

**Đầu ra.** Ước lượng của một trong ba đại lượng của $x_1,\ldots,x_r$: số phần tử phân biệt $d=F_0$; mômen bậc hai $F_2$; tần suất $f_u$ của phần tử $u$ được hỏi. Kèm theo là một bảo đảm dạng "sai không quá một hệ số hay một lượng cho trước, với xác suất ít nhất $1-\delta$", với $\delta\in(0,1)$ cho trước.

**Giới hạn.** Bộ nhớ nhỏ hơn nhiều so với $d$ phần tử và so với $\lvert\mathcal U\rvert$ bit; số phép toán mỗi phần tử không tăng theo $r$.
:::

::: remark Nhận xét 09.3 (Chi phí của lời giải chính xác)
| Đại lượng | Lời giải chính xác | Bộ nhớ |
|---|---|---|
| $F_0=d$ | bảng băm chứa các phần tử đã gặp, hoặc véc-tơ bit đánh dấu từng phần tử của $\mathcal U$ | $d$ phần tử, hoặc $\lvert\mathcal U\rvert$ bit |
| $f_u$ với mọi $u$ | một bộ đếm cho mỗi phần tử đã gặp | $d$ bộ đếm |
| $F_2$ | như trên, rồi cộng bình phương các bộ đếm | $d$ bộ đếm |
:::

**Ứng dụng.** Các hệ thống sau chấp nhận sai số để đổi lấy bộ nhớ nhỏ.

- Redis (`PFADD`, `PFCOUNT`, `PFMERGE`), Google BigQuery (nhóm hàm `HLL_COUNT.*`) và Apache Spark SQL (hàm `approx_count_distinct`) ước lượng số phần tử khác nhau bằng HyperLogLog hoặc HyperLogLog++; ca dùng mẫu của Redis là đếm số người khác nhau ghé thăm một trang web (tài liệu Redis, *HyperLogLog*; tài liệu BigQuery, *HyperLogLog++ functions*; tài liệu Spark SQL, *Aggregate functions*).
- Redis, kiểu Count-min sketch: ước lượng tần suất từng phần tử (`CMS.INCRBY`, `CMS.QUERY`), có thể đếm thừa do va chạm (tài liệu Redis, *Count-min sketch*).

### 1.3 Bài toán đếm trong cửa sổ trượt

Số cuối của Ví dụ 09.1 chỉ đếm 8 vị trí cuối. Khi một phần tử mới đến, đoạn 8 vị trí cuối dịch sang phải, nên số này có thể đổi ngay cả khi phần tử mới không phải $\mathrm a$. Thay mỗi phần tử bằng bit $1$ nếu nó là $\mathrm a$ và bit $0$ nếu không, câu hỏi thành đếm bit 1.

::: definition Định nghĩa 09.4 (Cửa sổ trượt và bài toán đếm bit 1)
Cho dòng $x_1,\ldots,x_r$ và số nguyên $N\ge1$. **Cửa sổ trượt** (sliding window) độ dài $N$ là đoạn $x_{r-N+1},\ldots,x_r$ (cả dòng nếu $r<N$); vị trí $i$ **còn trong cửa sổ** khi $r-N+1\le i\le r$.

**Đầu vào.** Dòng bit $x_1,x_2,\ldots\in\{0,1\}$, đọc một lượt; độ dài cửa sổ $N$ cố định trước khi dòng bắt đầu; truy vấn là một số nguyên $k$ với $1\le k\le N$.

**Đầu ra.** Ước lượng $\widehat y_k$ của $y_k$, số bit 1 trong $x_{r-k+1},\ldots,x_r$, với sai số tương đối chặn trước.

**Giới hạn.** Bộ nhớ nhỏ hơn nhiều so với $N$ bit; mỗi bit đến được xử lý trước bit sau.
:::

::: example Ví dụ 09.3 (Dòng bit của $\mathrm a$)
**Dữ kiện.** Dòng mười lăm phần tử của Ví dụ 09.1, bit $1$ ở vị trí của $\mathrm a$; $N=8$.

**Tính.** Dòng bit là `100001001000110`. Cửa sổ là vị trí 8 đến 15, tức `01000110`, có 3 bit 1, nên $y_8=3$. Nếu bit thứ 16 là $0$, cửa sổ thành vị trí 9 đến 16, tức `10001100`, vẫn có 3 bit 1; nếu thêm một bit $0$ nữa, bit 1 ở vị trí 9 rời cửa sổ và $y_8=2$.

**Diễn giải.** Bit 1 ở vị trí 9 bị trừ khỏi câu trả lời khi bit thứ 17 đến, nên trạng thái phải biết vị trí của bit này, không chỉ số bit 1.
:::

Lời giải chính xác giữ $N$ bit cuối trong một bộ đệm vòng (circular buffer), bit mới ghi đè ô của bit cũ nhất. Chẳng hạn, đếm số lượt truy cập một URL trong $N=10^9$ lượt gần nhất cần một dòng bit cho mỗi URL, và mỗi dòng bit cần $10^9/8$ byte $=125$ MB (Ullman 2017, *Mining Data Streams* phần 1, trang chiếu 13).

Hệ xử lý dòng Apache Flink gặp đúng bài toán này. Khi hàm cửa sổ cần mọi phần tử (`ProcessWindowFunction`), Flink lưu một bản của mỗi phần tử cho mỗi cửa sổ chứa nó, nên cửa sổ dài một ngày trượt mỗi giây lưu mỗi phần tử trong $86\,400$ cửa sổ; khi hàm cửa sổ gộp dần (`ReduceFunction`, `AggregateFunction`), Flink giữ một giá trị cho mỗi cửa sổ (tài liệu Apache Flink, *Windows*).

::: exercise Bài tập 09.1 (Các mômen của dòng mười lăm phần tử)
(a) Với dòng của Ví dụ 09.1, tính $F_0$, $F_1$, $F_3$.

(b) Câu hỏi "trong 5 phần tử cuối, $\mathrm b$ xuất hiện mấy lần" có trả lời được từ bảng tần suất $f_u$ không? Giải thích.
:::

::: hint
Dùng bảng vị trí của Ví dụ 09.1; với câu hỏi cuối, tìm một dòng khác có cùng bảng tần suất.
:::

::: solution
**Câu (a).** $f_{\mathrm a}=5$, $f_{\mathrm b}=4$, $f_{\mathrm c}=f_{\mathrm d}=3$. Do đó $F_0=4$, $F_1=5+4+3+3=15$ và $F_3=125+64+27+27=243$.

**Câu (b).** Không. Trên dòng đã cho, 5 phần tử cuối là $\mathrm d,\mathrm c,\mathrm a,\mathrm a,\mathrm b$, đáp số 1. Dòng $\mathrm a,\mathrm c,\mathrm d,\mathrm a,\mathrm c,\mathrm d,\mathrm a,\mathrm d,\mathrm c,\mathrm a,\mathrm a,\mathrm b,\mathrm b,\mathrm b,\mathrm b$ có cùng bảng tần suất $5,4,3,3$ nhưng đáp số 4.
:::

**Câu hỏi tự kiểm tra.**

1. Dòng $\mathrm a,\mathrm a,\mathrm b$ có $F_0$, $F_1$, $F_2$ bằng bao nhiêu? So $F_2$ với $F_1^2$.
2. Vì sao số bit 1 trong $k$ vị trí cuối không tính được từ một bộ đếm tổng số bit 1 đã đọc?
3. Một trang web có $d=1\,000$ địa chỉ IPv4 khác nhau trong tháng. Lời giải chính xác nào của Nhận xét 09.3 tốn ít bộ nhớ hơn, và vì sao?

::: solution Lời giải câu hỏi tự kiểm tra
1. $f_{\mathrm a}=2$, $f_{\mathrm b}=1$: $F_0=2$, $F_1=3$, $F_2=5$, còn $F_1^2=9$.
2. Bộ đếm tổng không biết bit 1 nào đã rời cửa sổ: hai dòng `10` và `01` có cùng tổng 1, nhưng với $k=1$ đáp số là 0 và 1 (Ví dụ 09.3).
3. Bảng băm: nó giữ $1\,000$ địa chỉ 32 bit, khoảng $32\,000$ bit cộng phần ô trống, còn véc-tơ bit cần $2^{32}$ bit vì mỗi địa chỉ có một bit dù có xuất hiện hay không.
:::

Các lời giải chính xác của Nhận xét 09.3 và bộ đệm vòng cần bộ nhớ tỷ lệ với $d$, $\lvert\mathcal U\rvert$ hoặc $N$, tức hàng trăm MB cho mỗi dòng ở hai ví dụ địa chỉ IPv4 và URL.

<!-- note-topic-id: lec-09-topic-03 -->
## 2. Đếm phần tử phân biệt: thuật toán Flajolet–Martin

Bài toán của mục này là trường hợp $F_0$ của Định nghĩa 09.2: sau mỗi phần tử, ước lượng số phần tử phân biệt $d$ đã đọc.

### 2.1 Tính chất của bài toán

Mọi thuật toán tất định trả đúng $d$ phải nhớ đủ thông tin để phân biệt các tập phần tử đã gặp.

::: proposition Mệnh đề 09.5 (Đếm chính xác tất định cần $\lvert\mathcal U\rvert$ bit)
**Giả thiết.** Một thuật toán dòng tất định, sau mọi tiền tố của mọi dòng trên $\mathcal U$, trả đúng số phần tử phân biệt của tiền tố đó.

**Kết luận.** Có một dòng trên đó trạng thái của thuật toán chiếm ít nhất $\lvert\mathcal U\rvert$ bit.
:::

![Hai tập S = {a, b} và S' = {b, c} cùng dẫn tới trạng thái σ. Đọc thêm a, đáp số đúng là 2 và 3, nhưng thuật toán tất định trả một số.](img/lec-09/note-fm-dem-tap-con.svg)

Hình cho ý chứng minh trên hai tập nhỏ: hai tập khác nhau cùng trạng thái $\sigma$, và phần tử $\mathrm a$ thêm vào làm hai đáp số đúng khác nhau.

::: proof
Phản chứng: giả sử mọi trạng thái chiếm ít hơn $\lvert\mathcal U\rvert$ bit. Khi đó có ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái.

**Hai tập cho cùng một trạng thái.** Với mỗi tập con $S\subseteq\mathcal U$, cho thuật toán đọc các phần tử của $S$, mỗi phần tử một lần, theo một thứ tự cố định. Có $2^{\lvert\mathcal U\rvert}$ tập con, nhiều hơn số trạng thái, nên theo nguyên lý chuồng bồ câu có hai tập $S\ne S'$ dẫn tới cùng một trạng thái $\sigma$.

**Một phần tử phân biệt hai tập.** Nếu $\lvert S\rvert\ne\lvert S'\rvert$, thuật toán trả cùng một số từ $\sigma$ cho hai đáp số đúng khác nhau, nên sai ở một dòng. Nếu $\lvert S\rvert=\lvert S'\rvert$, chọn $u\in S\setminus S'$; phần tử này tồn tại vì hai tập khác nhau có cùng số phần tử. Đọc thêm $u$, tập của dòng thứ nhất vẫn là $S$, có $\lvert S\rvert$ phần tử, còn tập của dòng thứ hai là $S'\cup\{u\}$, có $\lvert S\rvert+1$ phần tử. Thuật toán tất định nên từ cùng $\sigma$ và cùng $u$ nó đi tới cùng một trạng thái và trả cùng một số, sai ở một trong hai dòng. Cả hai trường hợp mâu thuẫn với giả thiết. $\square$
:::

### 2.2 Ý tưởng, giả mã và chạy tay

Muốn ít bộ nhớ hơn $\lvert\mathcal U\rvert$ bit, thuật toán tất định phải được phép sai. Thuật toán Flajolet–Martin được phép sai và dùng thêm một hàm băm chọn ngẫu nhiên; nó đọc độ dài dãy bit 0 ở cuối giá trị băm.

::: definition Định nghĩa 09.6 (Độ dài đuôi và ước lượng Flajolet–Martin)
Cho hàm băm $h:\mathcal U\to\{0,1\}^L$.

- **Độ dài đuôi** (tail length) của chuỗi $\mathbf s\in\{0,1\}^L$ là số bit 0 liên tiếp ở cuối $\mathbf s$, ký hiệu $\rho(\mathbf s)$; với chuỗi toàn 0, $\rho(0^L)=L$.
- Sau dòng $x_1,\ldots,x_r$ với $r\ge1$, **độ dài đuôi lớn nhất** là $R=\max_{1\le i\le r}\rho(h(x_i))$.
- **Ước lượng Flajolet–Martin** của $d$ là $2^R$; với dòng rỗng, ước lượng là 0.
:::

Chẳng hạn $\rho(01100)=2$, $\rho(01011)=0$ và $\rho(10000)=4$. Ước lượng $2^R$ luôn là lũy thừa của 2. Một hàm băm làm hỏng đại lượng này nếu các bit cuối của nó không ngẫu nhiên: với $h(x)=2x\bmod32$ trên mã số nguyên, mọi giá trị băm chẵn, nên $R\ge1$ và $2^R\ge2$ kể cả khi dòng chỉ có một phần tử. Mô hình băm lý tưởng loại trường hợp này.

::: definition Định nghĩa 09.7 (Mô hình băm lý tưởng)
Hàm $h:\mathcal U\to\{0,1\}^L$ được chọn ngẫu nhiên trước khi dòng bắt đầu. Dưới **mô hình băm lý tưởng** (ideal hash model), với mọi tập phần tử phân biệt $u_1,\ldots,u_d$, các giá trị $h(u_1),\ldots,h(u_d)$ độc lập và mỗi giá trị đều trên $\{0,1\}^L$. Xác suất lấy theo phép chọn $h$; dòng cố định.
:::

Mô hình nói về các phần tử khác nhau; với cùng một phần tử, $h$ đã chọn vẫn tất định và cho cùng giá trị ở mọi lần xuất hiện. Trong thực tế $h$ là một hàm băm cụ thể, và mô hình là giả thiết của phép phân tích.

::: lemma Bổ đề 09.8 (Xác suất một đuôi dài)
**Giả thiết.** $h(u)$ đều trên $\{0,1\}^L$; $\ell$ nguyên, $0\le\ell\le L$.

**Kết luận.** $\Pr[\rho(h(u))\ge\ell]=2^{-\ell}$.
:::

::: proof
Biến cố $\rho(h(u))\ge\ell$ xảy ra khi và chỉ khi $\ell$ bit cuối của $h(u)$ đều bằng 0; với $\ell=L$, điều này gồm chuỗi $0^L$, có $\rho=L$. Có đúng $2^{L-\ell}$ chuỗi như vậy, vì $L-\ell$ bit đầu tùy ý, nên xác suất là $2^{L-\ell}/2^L=2^{-\ell}$. $\square$
:::

Theo Bổ đề 09.8, mỗi phần tử phân biệt có đuôi dài ít nhất $\ell$ với xác suất $2^{-\ell}$, nên trong $d$ phần tử phân biệt, số kỳ vọng các phần tử có đuôi dài ít nhất $\ell$ là $d\,2^{-\ell}$. Số này xấp xỉ 1 khi $2^\ell\approx d$, nên đuôi dài nhất $R$ thường gần $\log_2d$ và $2^R$ cho đúng bậc độ lớn của $d$. Phần tử lặp lại cho cùng giá trị băm nên không làm $R$ tăng.

::: example Ví dụ 09.4 (Đuôi băm của bốn phần tử)
**Dữ kiện.** Dòng mười lăm phần tử của Ví dụ 09.1, $d=4$; một hàm băm $h^{(1)}$ cho bốn giá trị 5 bit.

| Phần tử | $\mathrm a$ | $\mathrm b$ | $\mathrm c$ | $\mathrm d$ |
|---|---|---|---|---|
| $h^{(1)}$ | $10110$ | $01011$ | $11100$ | $00111$ |
| độ dài đuôi | 1 | 0 | 2 | 0 |

**Tính.** Số phần tử có đuôi dài ít nhất $\ell$, so với số kỳ vọng $4\cdot2^{-\ell}$:

| $\ell$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| quan sát | 2 ($\mathrm a$, $\mathrm c$) | 1 ($\mathrm c$) | 0 |
| kỳ vọng $4\cdot2^{-\ell}$ | 2 | 1 | 0,5 |

Đuôi dài nhất là 2, ở ngưỡng mà số kỳ vọng bằng 1, và $2^2=4=d$.
:::

Thuật toán chỉ giữ $R$ và cập nhật nó theo khuôn của Thuật toán 08.2.

::: algorithm Thuật toán 09.9 (Flajolet–Martin với một hàm băm: FLAJOLET-MARTIN, KHỞI-TẠO-FM, CẬP-NHẬT-FM, ĐỘ-DÀI-ĐUÔI, ƯỚC-LƯỢNG-FM)
**Đầu vào.** Dòng $x_1,x_2,\ldots$ trên $\mathcal U$; hàm băm $h:\mathcal U\to\{0,1\}^L$ chọn trước khi dòng bắt đầu.

**Đầu ra.** Khi có truy vấn, ước lượng $2^R$ của $d$, hoặc 0 với dòng rỗng.

**Giả thiết.** $h$ tất định trong suốt dòng.

**Các bước.**

- FLAJOLET-MARTIN($x_1,x_2,\ldots$; $h$):
  1. *khởi tạo:* $R\leftarrow$ KHỞI-TẠO-FM().
  2. Khi $x_r$ đến: $R\leftarrow$ CẬP-NHẬT-FM($R$, $x_r$).
  3. Khi có truy vấn: trả ƯỚC-LƯỢNG-FM($R$).
- KHỞI-TẠO-FM(): trả $-1$, giá trị nghĩa là chưa đọc phần tử nào.
- CẬP-NHẬT-FM($R$, $x$):
  1. *băm:* $\mathbf s\leftarrow h(x)$.
  2. *đo đuôi:* $\ell\leftarrow$ ĐỘ-DÀI-ĐUÔI($\mathbf s$).
  3. *giữ đuôi dài nhất:* trả $\max(R,\ell)$.
- ĐỘ-DÀI-ĐUÔI($\mathbf s$): nếu $\mathbf s=0^L$, trả $L$; nếu không, trả số bit 0 liên tiếp ở cuối $\mathbf s$.
- ƯỚC-LƯỢNG-FM($R$): trả 0 nếu $R=-1$, trả $2^R$ nếu $R\ge0$.

**Dừng.** Mỗi phần tử qua một lần CẬP-NHẬT-FM, và ĐỘ-DÀI-ĐUÔI đọc không quá $L$ bit.

**Trường hợp biên.** Dòng rỗng cho ước lượng 0; giá trị băm $0^L$ cho đuôi $L$.

**Chi phí.**

| Bước | Số lần sau $r$ phần tử | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *băm* | $r$ | 1 phép băm | $r$ |
| *đo đuôi* | $r$ | tối đa $L$ phép đọc bit | tối đa $rL$ |
| *giữ đuôi dài nhất* | $r$ | 1 phép so | $r$ |

Bộ nhớ: một số $R\in\{-1,0,\ldots,L\}$, cộng phần mô tả $h$. Số $R$ nhận $L+2$ giá trị nên chiếm $\lceil\log_2(L+2)\rceil$ bit, tức 7 bit khi $L=64$; mỗi truy vấn tốn $O(1)$ phép.
:::

::: example Ví dụ 09.5 (Chạy Flajolet–Martin với $h^{(1)}$)
**Dữ kiện.** Hàm $h^{(1)}$ của Ví dụ 09.4, $L=5$, trên dòng của Ví dụ 09.1.

**Tính.** KHỞI-TẠO-FM cho $R=-1$.

| $r$ | $x_r$ | *băm* | *đo đuôi* $\ell$ | *giữ đuôi dài nhất* $R$ |
|---:|---|---|---:|---:|
| 1 | $\mathrm a$ | $10110$ | 1 | $\max(-1,1)=1$ |
| 2 | $\mathrm b$ | $01011$ | 0 | $\max(1,0)=1$ |
| 3 | $\mathrm c$ | $11100$ | 2 | $\max(1,2)=2$ |
| 4 | $\mathrm b$ | $01011$ | 0 | $2$ |
| 5 | $\mathrm d$ | $00111$ | 0 | $2$ |
| 6–15 | lặp lại $\mathrm a,\mathrm b,\mathrm c,\mathrm d$ | như trên | $\le2$ | $2$ |

ƯỚC-LƯỢNG-FM trả $2^2=4$. Từ $r=3$, $R$ không đổi: $\mathrm d$ ở $r=5$ có đuôi 0, và mười phần tử từ $r=6$ đều đã gặp, với cùng giá trị băm.
:::

Giá trị băm là số nguyên $L$ bit; `R = -1` là trạng thái dòng rỗng.

```python fold
def do_dai_duoi(gia_tri, L):
    """ĐỘ-DÀI-ĐUÔI: số bit 0 liên tiếp ở cuối gia_tri (số nguyên L bit); bằng L khi gia_tri = 0."""
    if gia_tri == 0:
        return L
    dem = 0
    while gia_tri % 2 == 0:
        gia_tri //= 2
        dem += 1
    return dem


class FlajoletMartin:
    """FLAJOLET-MARTIN với một hàm băm h: phần tử -> số nguyên L bit."""

    def __init__(self, h, L):
        self.h, self.L = h, L
        self.khoi_tao()

    def khoi_tao(self):
        """KHỞI-TẠO-FM: R = -1 nghĩa là chưa đọc phần tử nào."""
        self.R = -1

    def cap_nhat(self, x):
        """CẬP-NHẬT-FM: băm, đo đuôi, giữ đuôi dài nhất."""
        self.R = max(self.R, do_dai_duoi(self.h(x), self.L))

    def uoc_luong(self):
        """ƯỚC-LƯỢNG-FM: 0 với dòng rỗng, ngược lại 2^R."""
        return 0 if self.R < 0 else 2 ** self.R


h1 = {"a": 0b10110, "b": 0b01011, "c": 0b11100, "d": 0b00111}
fm = FlajoletMartin(h1.__getitem__, L=5)
for x in "abcbdacdabdcaab":
    fm.cap_nhat(x)
print(fm.uoc_luong())  # 4, như Ví dụ 09.5
```

### 2.3 Đánh giá: bất biến, cận sai số và chi phí

::: proposition Mệnh đề 09.10 (Bất biến và phép gộp của $R$)
**Giả thiết.** $h$ tất định. Ký hiệu $\mathcal S_r=\{u\in\mathcal U: f_u>0\}$ là tập phần tử phân biệt sau $r$ phần tử, và quy ước max trên tập rỗng là $-1$.

**Kết luận.**

(a) Sau $r\ge0$ phần tử, Thuật toán 09.9 giữ $R=\max_{u\in\mathcal S_r}\rho(h(u))$; do đó $R$ chỉ phụ thuộc tập $\mathcal S_r$, không phụ thuộc thứ tự hay số lần lặp.

(b) Nếu hai dòng được xử lý riêng bằng cùng hàm $h$ và cho $R'$, $R''$, thì giá trị $R$ của dòng ghép hai dòng bằng $\max(R',R'')$.
:::

::: proof
**Bất biến, quy nạp theo $r$.** Với $r=0$, $\mathcal S_0=\varnothing$ và *khởi tạo* cho $R=-1$. Giả sử bất biến đúng sau $r-1$ phần tử. Bước *giữ đuôi dài nhất* thay $R$ bằng
$$
\begin{aligned}
&\max\bigl(R,\ \rho(h(x_r))\bigr)\\
&\ =\max\Bigl(\max_{u\in\mathcal S_{r-1}}\rho(h(u)),\\
&\qquad\ \rho(h(x_r))\Bigr)\\
&\ =\max_{u\in\mathcal S_{r-1}\cup\{x_r\}}\rho(h(u))\\
&\ =\max_{u\in\mathcal S_r}\rho(h(u)),
\end{aligned}
$$
theo giả thiết quy nạp và $\mathcal S_r=\mathcal S_{r-1}\cup\{x_r\}$. Vế phải là một hàm của tập $\mathcal S_r$, vì $h$ tất định cho cùng $\rho(h(u))$ ở mọi lần $u$ xuất hiện.

**Phép gộp.** Tập phần tử phân biệt của dòng ghép là $\mathcal S'\cup\mathcal S''$, nên theo (a), $R=\max_{u\in\mathcal S'\cup\mathcal S''}\rho(h(u))=\max(R',R'')$. $\square$
:::

Bỏ tính tất định thì (a) sai: nếu mỗi lần gọi $h$ trả một chuỗi ngẫu nhiên mới, một phần tử xuất hiện $10^6$ lần có $10^6$ cơ hội cho đuôi dài, và $R$ đo độ dài dòng thay cho $d$.

::: theorem Định lý 09.11 (Ngưỡng hai phía của $2^R$)
**Giả thiết.** Dòng có $d\ge1$ phần tử phân biệt, $d\le2^L$; $h$ theo mô hình băm lý tưởng (Định nghĩa 09.7); số thực $\lambda\ge2$.

**Kết luận.** Với mọi số nguyên $0\le\ell\le L$, $\Pr[R<\ell]=(1-2^{-\ell})^d$. Hơn nữa,

(a) $\Pr[2^R\ge\lambda d]\le1/\lambda$;

(b) $\Pr[2^R\le d/\lambda]\le e^{-\lambda/2}$;

(c) $\Pr[d/\lambda<2^R<\lambda d]\ge1-1/\lambda-e^{-\lambda/2}$.
:::

::: proof
Gọi $u_1,\ldots,u_d$ là các phần tử phân biệt; theo Mệnh đề 09.10(a), $R=\max_i\rho(h(u_i))$.

**Phân phối của $R$.** Biến cố $R<\ell$ xảy ra khi và chỉ khi $\rho(h(u_i))<\ell$ với mọi $i$. Các biến cố này độc lập vì các giá trị băm độc lập, và mỗi biến cố có xác suất $1-2^{-\ell}$ theo Bổ đề 09.8; nhân lại được $(1-2^{-\ell})^d$.

**Phần (a), bằng cận hợp.** Đặt $\ell_1=\lceil\log_2(\lambda d)\rceil$. Vì $R$ nguyên, $2^R\ge\lambda d$ khi và chỉ khi $R\ge\ell_1$. Nếu $\ell_1>L$, biến cố không xảy ra vì $R\le L$. Nếu $\ell_1\le L$, $R\ge\ell_1$ khi có ít nhất một $i$ với $\rho(h(u_i))\ge\ell_1$, nên theo cận hợp và Bổ đề 09.8,
$$
\Pr[R\ge\ell_1]\le d\,2^{-\ell_1}\le\frac{d}{\lambda d}=\frac1\lambda,
$$
trong đó bất đẳng thức thứ hai dùng $2^{\ell_1}\ge\lambda d$.

**Phần (b), bằng tính độc lập.** Nếu $d/\lambda<1$ thì $2^R\ge1>d/\lambda$ và xác suất bằng 0. Nếu $d/\lambda\ge1$, đặt $\ell_2=\lfloor\log_2(d/\lambda)\rfloor+1$; khi đó $2^R\le d/\lambda$ khi và chỉ khi $R<\ell_2$. Vì $\lambda\ge2$, $\ell_2\le\log_2(d/\lambda)+1\le\log_2d\le L$, nên công thức phân phối áp dụng được; và $2^{\ell_2}\le2d/\lambda$, tức $d\,2^{-\ell_2}\ge\lambda/2$. Do đó
$$
\begin{aligned}\Pr[R<\ell_2]&=(1-2^{-\ell_2})^d\\&\le e^{-d\,2^{-\ell_2}}\le e^{-\lambda/2},\end{aligned}
$$
với bất đẳng thức thứ nhất dùng $1-z\le e^{-z}$ cho $z=2^{-\ell_2}$.

**Phần (c).** Biến cố ở (c) là phần bù của hợp hai biến cố ở (a) và (b); theo cận hợp, hợp có xác suất không quá $1/\lambda+e^{-\lambda/2}$. $\square$
:::

Phần (a) chỉ dùng tính đều của từng giá trị băm, phần (b) dùng thêm tính độc lập. Cận của xác suất ước lượng thấp quá $\lambda$ lần giảm theo hàm mũ của $\lambda$, còn cận của xác suất cao quá $\lambda$ lần chỉ giảm như $1/\lambda$.

::: example Ví dụ 09.6 (Định lý 09.11 với $d=1\,000$, $\lambda=4$)
**Dữ kiện.** $d=1\,000$ phần tử phân biệt; $L=64$; $\lambda=4$.

**Cận của định lý.** $\Pr[2^R\ge4\,000]\le1/4=0{,}25$; $\Pr[2^R\le250]\le e^{-2}\approx0{,}135$; xác suất nằm giữa ít nhất $1-0{,}25-0{,}135=0{,}615$.

**Giá trị đúng theo công thức phân phối.** $\ell_1=\lceil\log_24\,000\rceil=12$:
$$
\begin{aligned}&\Pr[R\ge12]\\&\ =1-(1-2^{-12})^{1\,000}\\&\ \approx0{,}217 .\end{aligned}
$$
Với $\ell_2=\lfloor\log_2250\rfloor+1=8$:
$$
\begin{aligned}&\Pr[R<8]\\&\ =(1-2^{-8})^{1\,000}\\&\ \approx0{,}020 .\end{aligned}
$$
Xác suất nằm giữa là $1-0{,}217-0{,}020=0{,}763$, lớn hơn cận dưới $0{,}615$; định lý chỉ bảo đảm con số thứ hai.
:::

![Cột xác suất R lớn hơn hoặc bằng ℓ theo ℓ, với d bằng 1000: gần 1 tới ℓ bằng 8, rồi giảm qua 0,62 tại 10 xuống 0,11 tại 13. Đường nét đứt tại log2 d xấp xỉ 9,97.](img/lec-09/fm-nguong-hai-phia.svg)

Các cột $\Pr[R\ge\ell]$ giảm từ 0,98 xuống 0,11 trong năm bước $\ell=8,\ldots,13$ quanh đường nét đứt $\log_2d\approx9{,}97$: $R$ tập trung quanh $\log_2d$, nhưng mỗi bước của $R$ nhân $2^R$ lên 2 lần.

::: remark Nhận xét 09.12 (Trong thực hành)
Redis, Google BigQuery và Apache Spark SQL cài HyperLogLog hoặc HyperLogLog++. HyperLogLog chia các giá trị băm thành nhiều nhóm theo vài bit đầu, giữ một $R$ cho mỗi nhóm và gộp các nhóm bằng trung bình điều hòa (Flajolet và cộng sự 2007); HyperLogLog++ cải tiến nó (Heule và cộng sự 2013). Phép gộp bằng max của Mệnh đề 09.10(b) có bản tương ứng là `PFMERGE` của Redis và `HLL_COUNT.MERGE_PARTIAL` của BigQuery: cấu trúc của từng ngày được gộp thành cấu trúc của cả tháng mà không đọc lại dòng (tài liệu Redis, *HyperLogLog*; tài liệu BigQuery, *HyperLogLog++ functions*).
:::

::: exercise Bài tập 09.2 (Phần tử lặp)
Trên một dòng, phần tử $u$ xuất hiện $10^6$ lần. Vì sao $u$ chỉ góp một giá trị vào $R$ của Thuật toán 09.9?
:::

::: hint
Dùng Mệnh đề 09.10(a).
:::

::: solution
Hàm $h$ tất định, nên mọi lần xuất hiện của $u$ cho cùng $\rho(h(u))$; theo Mệnh đề 09.10(a), $R$ là max trên tập phần tử phân biệt, trong đó $u$ có mặt một lần.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 09.5, vì sao phải xét riêng trường hợp $\lvert S\rvert=\lvert S'\rvert$, và phần tử thêm vào được chọn ở đâu?
2. Khi các giá trị băm đều nhưng không độc lập, phần nào của Định lý 09.11 còn đúng, và vì sao?
3. Thuật toán 09.9 chạy trên dòng $\mathrm b,\mathrm b,\mathrm b$ với $h^{(1)}$ của Ví dụ 09.4. Ước lượng là bao nhiêu, và nó sai bao nhiêu lần so với $d$?

::: solution Lời giải câu hỏi tự kiểm tra
1. Khi $\lvert S\rvert\ne\lvert S'\rvert$, hai đáp số đúng đã khác nhau ở chính trạng thái $\sigma$. Khi hai tập có cùng số phần tử, cần một phần tử $u\in S\setminus S'$: thêm $u$ giữ nguyên đáp số của dòng thứ nhất và tăng đáp số của dòng thứ hai thêm 1.
2. Phần (a): chứng minh chỉ dùng cận hợp và Bổ đề 09.8 cho từng phần tử. Phần (b) có thể sai, vì chứng minh nhân các xác suất: nếu mọi phần tử nhận cùng một giá trị băm, $R$ có phân phối như khi $d=1$, và với $d=1\,024$, $\lambda=4$, $\Pr[2^R\le256]=1-2^{-9}\approx0{,}998$, vượt xa $e^{-2}$.
3. $\rho(01011)=0$, nên $R=0$ và ước lượng $2^0=1=d$; ước lượng đúng.
:::

Với $\lambda=4$, Định lý 09.11 chỉ bảo đảm $2^R$ nằm trong $(d/4,4d)$ với xác suất ít nhất $0{,}615$ (với $d=1\,000$, xác suất đúng là $0{,}763$), và mỗi ước lượng là một lũy thừa của 2.

<!-- note-topic-id: lec-09-topic-04 -->
## 3. Gộp ước lượng, biến AMS và phác thảo Count-Min

Trên dòng mười lăm phần tử, ba hàm băm khác $h^{(1)}$ cho $2^R$ bằng 2, 8 và 16, trong khi $d=4$: một hàm ước lượng thấp một nửa, hai hàm cao gấp 2 và gấp 4.

### 3.1 Gộp nhiều hàm băm

Chạy $q$ hàm băm độc lập cho $q$ ước lượng $Y_j=2^{R_j}$. Lấy trung bình của chúng là cách gộp đầu tiên, nhưng các giá trị lớn hiếm gặp kéo trung bình đi xa; Mệnh đề 09.13 đo mức kéo đó khi $d=1$.

::: proposition Mệnh đề 09.13 (Kỳ vọng của $2^R$ khi $d=1$)
**Giả thiết.** Như Định lý 09.11, với $d=1$.

**Kết luận.** $\mathbb E[2^R]=L/2+1$.
:::

::: proof
Với $d=1$, $R=\rho(h(u))$ của một phần tử. Theo Bổ đề 09.8, với $0\le\ell<L$, $\Pr[R=\ell]=2^{-\ell}-2^{-(\ell+1)}=2^{-(\ell+1)}$, và $\Pr[R=L]=2^{-L}$. Do đó
$$
\begin{aligned}\mathbb E[2^R]&=\sum_{\ell=0}^{L-1}2^\ell\cdot2^{-(\ell+1)}\\&\quad+2^L\cdot2^{-L}\\&=\frac L2+1 .\end{aligned}
$$
$\square$
:::

Với $L=64$ và một phần tử, kỳ vọng của ước lượng là 33 thay cho $d=1$, nên trung bình của nhiều $Y_j$ tiến về 33, không về $d$.

Trung vị của một số lẻ giá trị không bị một giá trị cực lớn kéo đi, nhưng nó là một trong các giá trị, nên trung vị của các lũy thừa của 2 cũng là lũy thừa của 2. Với $d=400$, hai lũy thừa của 2 gần nhất là 256 và 512, nên trung vị sai ít nhất $\min(144,112)/400=28\%$ dù dùng bao nhiêu hàm băm.

Ý tưởng là gộp hai phép: trung bình trong từng nhóm nhỏ không bị giới hạn ở lũy thừa của 2, và một giá trị quá lớn chỉ làm hỏng nhóm chứa nó; trung vị của các nhóm bỏ qua nhóm hỏng đó.

::: algorithm Thuật toán 09.14 (Gộp ước lượng: GỘP-ƯỚC-LƯỢNG, TRUNG-BÌNH-NHÓM, TRUNG-VỊ)
**Đầu vào.** Các ước lượng $Y_1,\ldots,Y_q$ của $q$ lần chạy Thuật toán 09.9 với các hàm $h^{(1)},\ldots,h^{(q)}$ chọn độc lập; số nhóm $g$ lẻ, chia hết $q$.

**Đầu ra.** Ước lượng gộp $\widehat d$.

**Các bước.**

- GỘP-ƯỚC-LƯỢNG($Y_1,\ldots,Y_q$; $g$):
  1. *trung bình nhóm:* $(\bar Y_1,\ldots,\bar Y_g)\leftarrow$ TRUNG-BÌNH-NHÓM($Y_1,\ldots,Y_q$; $g$).
  2. *trung vị:* trả $\widehat d\leftarrow$ TRUNG-VỊ($\bar Y_1,\ldots,\bar Y_g$).
- TRUNG-BÌNH-NHÓM($Y_1,\ldots,Y_q$; $g$): chia dãy thành $g$ nhóm liên tiếp, mỗi nhóm $q/g$ giá trị; trả trung bình $\bar Y_\gamma$ của nhóm $\gamma$, $\gamma=1,\ldots,g$.
- TRUNG-VỊ($\bar Y_1,\ldots,\bar Y_g$): sắp tăng dần, trả giá trị đứng ở vị trí $(g+1)/2$.

**Trường hợp biên.** Với $g=1$, thuật toán trả trung bình thuần; với $g=q$, nó trả trung vị thuần.

**Chi phí.**

| Bước | Số lần mỗi truy vấn | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *trung bình nhóm* | $q$ | 1 phép cộng | $q$ |
| *trung vị* | 1 | sắp $g$ số | $O(g\log g)$ |

Trên dòng, mỗi phần tử qua $q$ lần CẬP-NHẬT-FM.
:::

::: example Ví dụ 09.7 (Gộp sáu ước lượng)
**Dữ kiện.** Sáu hàm băm trên dòng mười lăm phần tử, $d=4$; $h^{(1)}$ là hàm của Ví dụ 09.4.

| Hàm | $\mathrm a$ | $\mathrm b$ | $\mathrm c$ | $\mathrm d$ | độ dài đuôi | $Y_j$ |
|---|---|---|---|---|---|---:|
| $h^{(1)}$ | $10110$ | $01011$ | $11100$ | $00111$ | $1,0,2,0$ | 4 |
| $h^{(2)}$ | $01101$ | $10100$ | $00111$ | $11010$ | $0,2,0,1$ | 4 |
| $h^{(3)}$ | $11001$ | $00110$ | $01011$ | $10101$ | $0,1,0,0$ | 2 |
| $h^{(4)}$ | $00011$ | $11000$ | $10101$ | $01110$ | $0,3,0,1$ | 8 |
| $h^{(5)}$ | $10001$ | $01010$ | $10000$ | $01111$ | $0,1,4,0$ | 16 |
| $h^{(6)}$ | $01001$ | $10111$ | $11010$ | $01100$ | $0,0,1,2$ | 4 |

Số nhóm $g=3$.

**Tính.** *Trung bình nhóm:* ba nhóm $(4,4)$, $(2,8)$, $(16,4)$ cho $\bar Y_1=4$, $\bar Y_2=5$, $\bar Y_3=10$. *Trung vị:* sắp tăng $4,5,10$, giá trị giữa là $\widehat d=5$. Trung bình thuần của sáu số là $38/6\approx6{,}33$.

Giá trị 16 đến từ đuôi dài 4 của $\mathrm c$ dưới $h^{(5)}$, biến cố có xác suất $1/16$ cho một phần tử. Nó chỉ làm lệch nhóm thứ ba, và trung vị bỏ qua nhóm đó; kết quả 5 không phải lũy thừa của 2.
:::

![Sáu ước lượng 4, 4, 2, 8, 16, 4 chia ba nhóm; trung bình nhóm 4, 5, 10; trung vị 5, trung bình thuần 6,33, giá trị thật 4. Ô 16 và ô 10 tô cam.](img/lec-09/note-gop-nhom-trung-vi.svg)

Trong hình, màu cam theo giá trị 16 từ ô của nó xuống trung bình nhóm 10, và trung vị chọn ô 5 ở giữa, bỏ qua ô cam.

```python fold
def trung_binh_nhom(Y, g):
    """TRUNG-BÌNH-NHÓM: chia Y thành g nhóm liên tiếp bằng nhau, trả trung bình từng nhóm."""
    c = len(Y) // g
    return [sum(Y[i * c:(i + 1) * c]) / c for i in range(g)]


def trung_vi(Z):
    """TRUNG-VỊ: giá trị đứng giữa của Z (số phần tử lẻ) sau khi sắp tăng."""
    Z = sorted(Z)
    return Z[len(Z) // 2]


def gop_uoc_luong(Y, g):
    """GỘP-ƯỚC-LƯỢNG: trung bình trong g nhóm, rồi trung vị của g trung bình."""
    assert g % 2 == 1 and len(Y) % g == 0
    return trung_vi(trung_binh_nhom(Y, g))


print(gop_uoc_luong([4, 4, 2, 8, 16, 4], 3))  # 5.0, như Ví dụ 09.7
```

Mẹo trung vị (median trick) chặn xác suất trung vị của các đại lượng độc lập rơi ra ngoài một khoảng; ký hiệu $W_1,\ldots,W_g$ chỉ dùng trong Bổ đề 09.15.

::: lemma Bổ đề 09.15 (Mẹo trung vị)
**Giả thiết.** $g$ là số nguyên dương lẻ; $W_1,\ldots,W_g$ là các biến ngẫu nhiên độc lập; $G$ là một khoảng của trục số, và $\Pr[W_\gamma\notin G]\le\eta$ với mọi $\gamma$, $0\le\eta\le1$.

**Kết luận.** Trung vị $M$ của $W_1,\ldots,W_g$ thỏa $\Pr[M\notin G]\le(4\eta)^{g/2}$.
:::

::: proof
Đặt $g_0=(g+1)/2$, vị trí của $M$ khi sắp tăng dần.

**Trung vị ra ngoài kéo theo $g_0$ giá trị ra ngoài.** Nếu $M$ nằm bên trái $G$, thì $M$ và $g_0-1$ giá trị đứng trước nó đều không lớn hơn $M$, nên đều nằm bên trái $G$. Trường hợp bên phải đối xứng. Vì $G$ là một khoảng, một điểm ngoài $G$ nằm bên trái hoặc bên phải nó. Vậy nếu $M\notin G$ thì có một tập chỉ số $\Gamma$ gồm đúng $g_0$ phần tử với $W_\gamma\notin G$ cho mọi $\gamma\in\Gamma$.

**Cận hợp trên các tập $\Gamma$.** Theo cận hợp và tính độc lập,
$$
\begin{aligned}&\Pr[M\notin G]\\&\ \le\sum_{\lvert\Gamma\rvert=g_0}\ \prod_{\gamma\in\Gamma}\Pr[W_\gamma\notin G]\\&\ \le\binom{g}{g_0}\eta^{g_0}.\end{aligned}
$$

**Rút gọn.** $\binom g{g_0}\le2^g$, và vì $\eta\le1$, $g_0\ge g/2$, nên $\eta^{g_0}\le\eta^{g/2}$. Do đó $\Pr[M\notin G]\le2^g\eta^{g/2}=(4\eta)^{g/2}$. $\square$
:::

Cận có nội dung khi $\eta<1/4$; khi đó nó giảm theo hàm mũ của $g$. Bỏ tính độc lập thì bổ đề sai: nếu mọi $W_\gamma$ bằng nhau, $\Pr[M\notin G]=\Pr[W_1\notin G]$, không giảm theo $g$.

::: corollary Hệ quả 09.16 (Trung vị của các ước lượng Flajolet–Martin độc lập)
**Giả thiết.** $q$ lẻ; $h^{(1)},\ldots,h^{(q)}$ được chọn độc lập, mỗi hàm thỏa giả thiết của Định lý 09.11 với cùng $d$; $\lambda\ge6$.

**Kết luận.** Trung vị $M$ của $Y_1,\ldots,Y_q$, tức Thuật toán 09.14 với $g=q$, thỏa
$$
\begin{gathered}\Pr\bigl[M\notin(d/\lambda,\lambda d)\bigr]\le(4\eta)^{q/2},\\ \eta=\frac1\lambda+e^{-\lambda/2}<\frac14 .\end{gathered}
$$
Trạng thái chiếm $q\lceil\log_2(L+2)\rceil$ bit, cộng phần mô tả $q$ hàm băm.
:::

::: proof
Các $Y_j$ độc lập vì các hàm băm độc lập. Theo Định lý 09.11(a), (b) và cận hợp, mỗi $Y_j$ nằm ngoài $G=(d/\lambda,\lambda d)$ với xác suất không quá $\eta$; hàm $\eta(\lambda)$ giảm theo $\lambda$ và $\eta(6)=1/6+e^{-3}\approx0{,}216<1/4$. Bổ đề 09.15 với $g=q$, $W_j=Y_j$ cho cận xác suất. Bộ nhớ là $q$ lần bộ nhớ của Thuật toán 09.9. $\square$
:::

Với $\lambda=8$, $\eta=1/8+e^{-4}\approx0{,}1433$ và $4\eta\approx0{,}573$. Với $q=21$, xác suất trung vị lệch quá 8 lần không quá $0{,}573^{10{,}5}\approx0{,}0029$, và 21 hàm băm với $L=64$ chiếm $21\cdot7=147$ bit. Với nhóm nhiều hơn một ước lượng, Bổ đề 09.15 cho cùng cận khi mỗi trung bình nhóm nằm ngoài $G$ với xác suất không quá $\eta<1/4$.

### 3.2 Mômen bậc hai: biến AMS

Hai dòng của Ví dụ 09.2 có cùng $d=11$ nhưng $F_2$ là 910 và $8\,110$, nên Flajolet–Martin không phân biệt được chúng; lời giải chính xác cho $F_2$ giữ $d$ bộ đếm (Nhận xét 09.3).

Ý tưởng của biến Alon–Matias–Szegedy (AMS): chọn một vị trí ngẫu nhiên của dòng, rồi đếm số lần phần tử ở vị trí đó xuất hiện từ vị trí đó trở về sau. Phần tử xuất hiện nhiều vừa dễ được chọn, vì nó chiếm nhiều vị trí, vừa có bộ đếm lớn, nên một hàm tăng của bộ đếm đo được $\sum_uf_u^2$ chứ không chỉ $\sum_uf_u$.

::: definition Định nghĩa 09.17 (Số lần xuất hiện ở hậu tố và biến AMS)
Cho dòng $x_1,\ldots,x_r$, $r\ge1$.

- Với mỗi vị trí $i$, **số lần xuất hiện ở hậu tố** của $x_i$ là $v_i=\bigl\lvert\{i'\ge i: x_{i'}=x_i\}\bigr\rvert$.
- Một **biến AMS** chọn vị trí $I$ đều trên $\{1,\ldots,r\}$, giữ phần tử $x_I$ cùng bộ đếm $v_I$, và cho ước lượng $X=r\,(2v_I-1)$.
:::

Số $v_i$ đếm cả vị trí $i$, nên lần xuất hiện cuối của một phần tử có $v_i=1$ và lần đầu có $v_i=f_{x_i}$. Trên dòng của Ví dụ 09.1, vị trí 6 mang $\mathrm a$, và $\mathrm a$ xuất hiện ở 6, 9, 13, 14 từ đó về sau, nên $v_6=4$, dù $f_{\mathrm a}=5$.

::: algorithm Thuật toán 09.18 (AMS khi biết độ dài dòng: AMS-BIẾT-ĐỘ-DÀI, TĂNG-ĐẾM, MỞ-BIẾN, ƯỚC-LƯỢNG-AMS)
**Đầu vào.** Dòng $x_1,\ldots,x_r$ với $r$ biết trước; số biến $s\ge1$.

**Đầu ra.** $s$ ước lượng $X_1,\ldots,X_s$ của $F_2$ và trung bình của chúng.

**Giả thiết.** Các vị trí $I_1,\ldots,I_s$ được rút độc lập, mỗi vị trí đều trên $\{1,\ldots,r\}$, trước khi dòng bắt đầu.

**Các bước.**

- AMS-BIẾT-ĐỘ-DÀI($x_1,\ldots,x_r$; $s$):
  1. Rút $I_1,\ldots,I_s$; danh sách biến $\mathcal V$ rỗng.
  2. Với $i=1,\ldots,r$: TĂNG-ĐẾM($\mathcal V$, $x_i$), rồi MỞ-BIẾN($\mathcal V$, $i$, $x_i$).
  3. Trả ƯỚC-LƯỢNG-AMS($\mathcal V$, $r$).
- TĂNG-ĐẾM($\mathcal V$, $x$): *tăng đếm:* với mỗi biến $(u,v)\in\mathcal V$ có $u=x$, đặt $v\leftarrow v+1$.
- MỞ-BIẾN($\mathcal V$, $i$, $x$): *mở biến:* với mỗi lần rút có vị trí bằng $i$, thêm biến $(x,1)$ vào $\mathcal V$.
- ƯỚC-LƯỢNG-AMS($\mathcal V$, $r$): *ước lượng:* trả $r(2v-1)$ cho mỗi biến $(u,v)$ và trung bình của chúng.

**Trường hợp biên.** Hai vị trí rút trùng nhau cho hai biến giống nhau.

**Chi phí.** Mỗi phần tử tốn tối đa $2s$ phép so: $s$ ở *tăng đếm*, $s$ ở *mở biến*. Bộ nhớ: $s$ cặp (phần tử, bộ đếm), mỗi bộ đếm $\lceil\log_2(r+1)\rceil$ bit.
:::

::: example Ví dụ 09.8 (Ba biến trên dòng mười lăm phần tử)
**Dữ kiện.** Ba vị trí rút được là $3$, $8$, $13$; dòng có $r=15$, $F_2=59$ (Leskovec và cộng sự 2020, Ví dụ 4.7).

**Tính.** Chỉ ghi các vị trí làm đổi một biến.

| $i$ | $x_i$ | bước | biến 1 | biến 2 | biến 3 |
|---:|---|---|---|---|---|
| 3 | $\mathrm c$ | *mở biến* | $(\mathrm c,1)$ | — | — |
| 7 | $\mathrm c$ | *tăng đếm* | $(\mathrm c,2)$ | — | — |
| 8 | $\mathrm d$ | *mở biến* | $(\mathrm c,2)$ | $(\mathrm d,1)$ | — |
| 11 | $\mathrm d$ | *tăng đếm* | $(\mathrm c,2)$ | $(\mathrm d,2)$ | — |
| 12 | $\mathrm c$ | *tăng đếm* | $(\mathrm c,3)$ | $(\mathrm d,2)$ | — |
| 13 | $\mathrm a$ | *mở biến* | $(\mathrm c,3)$ | $(\mathrm d,2)$ | $(\mathrm a,1)$ |
| 14 | $\mathrm a$ | *tăng đếm* | $(\mathrm c,3)$ | $(\mathrm d,2)$ | $(\mathrm a,2)$ |

*Ước lượng:* $15\cdot(2\cdot3-1)=75$, $15\cdot(2\cdot2-1)=45$, $15\cdot(2\cdot2-1)=45$; trung bình $(75+45+45)/3=55$, trong khi $F_2=59$.
:::

![Dòng mười lăm vị trí với ô 3, 8, 13 tô đậm; mũi tên đánh dấu các lần xuất hiện về sau. Ba ước lượng 75, 45, 45, trung bình 55, F2 bằng 59.](img/lec-09/ams-ba-bien.svg)

Biến 3 chỉ đếm $\mathrm a$ ở vị trí 13 và 14, không đếm các vị trí 1, 6, 9 trước vị trí được chọn.

```python fold
def tang_dem(bien, x):
    """TĂNG-ĐẾM: tăng bộ đếm của mọi biến đang giữ phần tử x."""
    for b in bien:
        if b[0] == x:
            b[1] += 1


def mo_bien(bien, i, x, vi_tri):
    """MỞ-BIẾN: mở biến (x, 1) cho mỗi vị trí đã rút bằng i."""
    for I in vi_tri:
        if I == i:
            bien.append([x, 1])


def uoc_luong_ams(bien, r):
    """ƯỚC-LƯỢNG-AMS: trả các ước lượng r(2v - 1) và trung bình của chúng."""
    X = [r * (2 * v - 1) for _, v in bien]
    return X, sum(X) / len(X)


def ams_biet_do_dai(dong, vi_tri):
    """AMS-BIẾT-ĐỘ-DÀI: vi_tri là các vị trí I_1, ..., I_s (đánh số từ 1) rút trước dòng."""
    bien = []
    for i, x in enumerate(dong, start=1):
        tang_dem(bien, x)
        mo_bien(bien, i, x, vi_tri)
    return uoc_luong_ams(bien, len(dong))


print(ams_biet_do_dai("abcbdacdabdcaab", [3, 8, 13]))  # ([75, 45, 45], 55.0)
```

Bất biến của vòng đọc dòng: sau $x_1,\ldots,x_i$, biến mở ở vị trí $I\le i$ giữ $x_I$ và số lần $x_I$ xuất hiện trong $x_I,\ldots,x_i$; *tăng đếm* chạy trước *mở biến*, nên biến mới không tự đếm hai lần. Khi $i=r$, bộ đếm bằng $v_I$. Trung bình 55 của Ví dụ 09.8 khác 59, nhưng trung bình trên mọi cách chọn vị trí bằng đúng 59.

::: theorem Định lý 09.19 (Biến AMS không chệch)
**Giả thiết.** Dòng $x_1,\ldots,x_r$ cố định, $r\ge1$; $I$ đều trên $\{1,\ldots,r\}$; bộ đếm của biến bằng $v_I$.

**Kết luận.** $\mathbb E[X]=\mathbb E[r(2v_I-1)]=F_2$.
:::

::: proof
**Kỳ vọng theo vị trí.** Vị trí $I$ nhận mỗi giá trị $i$ với xác suất $1/r$, nên $\mathbb E[X]=\sum_{i=1}^{r}\frac1r\cdot r(2v_i-1)=\sum_{i=1}^{r}(2v_i-1)$.

**Nhóm các vị trí theo phần tử.** Với $u$ có $f_u\ge1$, gọi các vị trí mang $u$ là $i_1<\cdots<i_{f_u}$. Đoạn $x_{i_\iota},\ldots,x_r$ chứa đúng các lần xuất hiện $i_\iota,\ldots,i_{f_u}$ của $u$, nên $v_{i_\iota}=f_u-\iota+1$; khi $\iota$ chạy từ $f_u$ về 1, $v_{i_\iota}$ chạy từ 1 lên $f_u$.

**Tổng các số lẻ.** Do đó các vị trí của $u$ góp $\sum_{v=1}^{f_u}(2v-1)=1+3+\cdots+(2f_u-1)=f_u^2$; đẳng thức cuối đúng với $f_u=1$, và nếu đúng với $f$ thì $f^2+(2f+1)=(f+1)^2$. Cộng theo $u$, mỗi vị trí thuộc đúng một phần tử, được $\mathbb E[X]=\sum_uf_u^2=F_2$. $\square$
:::

Trên dòng mười lăm phần tử, các giá trị $2v_i-1$ ở vị trí 1 đến 15 là $9,7,5,5,5,7,3,3,5,3,1,1,3,1,1$, tổng 59. Một biến có phương sai $\tfrac1{15}\sum_i\bigl(15(2v_i-1)\bigr)^2-59^2=1\,304$, độ lệch chuẩn khoảng 61% của $F_2$; trung bình của $s$ biến độc lập có phương sai $1\,304/s$.

Chứng minh Định lý 09.19 chỉ dùng $\sum_{v=1}^{f}(2v-1)=f^2$. Viết $2v-1=v^2-(v-1)^2$ rồi đổi bình phương thành lũy thừa bậc $p$, ta được ước lượng cho mọi mômen.

::: corollary Hệ quả 09.20 (Ước lượng mômen bậc $p$)
**Giả thiết.** Như Định lý 09.19; $p\ge2$ nguyên.

**Kết luận.** $X_p=r\bigl(v_I^{\,p}-(v_I-1)^p\bigr)$ thỏa $\mathbb E[X_p]=F_p$.
:::

::: proof
Hai bước đầu của chứng minh Định lý 09.19 không dùng dạng của hàm $2v-1$, nên $\mathbb E[X_p]=\sum_u\sum_{v=1}^{f_u}\bigl(v^p-(v-1)^p\bigr)$. Tổng trong là tổng lồng nhau (telescoping), bằng $f_u^{\,p}-0^p=f_u^{\,p}$. $\square$
:::

::: remark Nhận xét 09.21 (Biến AMS khi chưa biết độ dài dòng)
Thuật toán 09.18 rút vị trí trước dòng nên cần biết $r$. Khi chưa biết $r$, các vị trí của $s$ biến được giữ như các phần tử của hồ chứa trong Thuật toán 08.16: phần tử thứ $r\le s$ mở biến thứ $r$; với $r>s$, RÚT-VỊ-TRÍ($r$) trả $j$, và khi $j\le s$, biến thứ $j$ được thay bằng $(x_r,1)$. Ở mỗi bước, *tăng đếm* chạy trước khi mở hay thay biến. Theo Định lý 08.17, sau $r\ge s$ phần tử, mỗi vị trí $i\le r$ có mặt với xác suất $s/r$, nên theo tuyến tính kỳ vọng, trung bình $\bar X$ của $s$ biến thỏa
$$
\begin{aligned}\mathbb E[\bar X]&=\frac1s\sum_{i=1}^{r}\frac sr\cdot r\,(2v_i-1)\\&=F_2\end{aligned}
$$
của tiền tố $x_1,\ldots,x_r$, dù các biến không độc lập (Leskovec và cộng sự 2020, §4.5.5).
:::

### 3.3 Tần suất từng phần tử: phác thảo Count-Min

Mômen $F_2$ cho biết dòng lặp lại nhiều đến đâu nhưng không cho biết phần tử nào lặp lại; tần suất $f_u$ chính xác cần $d$ bộ đếm (Nhận xét 09.3), tức $10^6$ bộ đếm khi dòng có $10^6$ phần tử khác nhau. Ý tưởng là cho nhiều phần tử dùng chung một bộ đếm qua một hàm băm: bộ đếm của $u$ bằng $f_u$ cộng tần suất của các phần tử va chạm với nó, nên không nhỏ hơn $f_u$. Với nhiều mảng và nhiều hàm băm, mỗi ô của $u$ là một cận trên của $f_u$, và bộ đếm nhỏ nhất là cận trên tốt nhất: ba ô 104, 78, 90 cho $f_u\le78$ (Musco 2021, bài 10, trang chiếu 16).

Phân tích cần cận cho xác suất hai phần tử khác nhau trùng ô. Tính đều của từng giá trị băm không đủ: gán cùng một ô ngẫu nhiên đều cho mọi phần tử thỏa tính đều mà làm mọi cặp trùng nhau.

::: definition Định nghĩa 09.22 (Họ băm phổ dụng)
Cho họ $\mathcal H$ các hàm $\mathcal U\to\{0,\ldots,m-1\}$, và $h$ được chọn đều từ $\mathcal H$. Họ $\mathcal H$ là **họ băm phổ dụng** (universal hash family) nếu với mọi $u\ne u'$ thuộc $\mathcal U$, $\Pr_h[h(u)=h(u')]\le1/m$.
:::

Họ gồm mọi hàm $\mathcal U\to\{0,\ldots,m-1\}$ là họ băm phổ dụng, vì hai giá trị độc lập và đều trùng nhau với xác suất đúng $1/m$. Với $m\ge2$, họ chỉ gồm một hàm hằng không phổ dụng: mọi cặp trùng với xác suất 1.

::: definition Định nghĩa 09.23 (Phác thảo Count-Min)
Cho $m\ge1$ và $t\ge1$. Một **phác thảo Count-Min** (Count-Min Sketch) gồm $t$ hàm băm $h_1,\ldots,h_t:\mathcal U\to\{0,\ldots,m-1\}$ và $t$ mảng $A_1,\ldots,A_t$, mỗi mảng $m$ số nguyên. Sau dòng $x_1,\ldots,x_r$, ô $a$ của hàng $j$ bằng
$$
A_j[a]=\sum_{u\in\mathcal U:\ h_j(u)=a}f_u ,
$$
và **ước lượng tần suất** của $u$ là $\widehat f_u=\min_{1\le j\le t}A_j[h_j(u)]$.
:::

Tổng các ô của một hàng bằng $r$.

::: algorithm Thuật toán 09.24 (Count-Min: COUNT-MIN, KHỞI-TẠO-CM, CẬP-NHẬT-CM, TRUY-VẤN-CM)
**Đầu vào.** Dòng $x_1,x_2,\ldots$; tham số $m$, $t$; hàm băm $h_1,\ldots,h_t$ chọn trước khi dòng bắt đầu.

**Đầu ra.** Khi được hỏi về $u$, ước lượng $\widehat f_u$.

**Giả thiết.** Mỗi phần tử của dòng cộng đúng 1 vào tần suất của nó.

**Các bước.**

- COUNT-MIN($x_1,x_2,\ldots$; $m$, $t$, $h_1,\ldots,h_t$):
  1. *khởi tạo:* KHỞI-TẠO-CM($m$, $t$).
  2. Khi $x_r$ đến: CẬP-NHẬT-CM($x_r$).
  3. Khi được hỏi về $u$: trả TRUY-VẤN-CM($u$).
- KHỞI-TẠO-CM($m$, $t$): đặt $A_j[a]\leftarrow0$ với mọi $j$, $a$.
- CẬP-NHẬT-CM($x$): *cộng ô:* với $j=1,\ldots,t$, $A_j[h_j(x)]\leftarrow A_j[h_j(x)]+1$.
- TRUY-VẤN-CM($u$): *lấy cực tiểu:* trả $\min_{1\le j\le t}A_j[h_j(u)]$.

**Trường hợp biên.** Phần tử chưa xuất hiện có $f_u=0$ nhưng có thể nhận ước lượng dương do va chạm.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *khởi tạo* | 1 | $mt$ phép ghi | $mt$ |
| *cộng ô* | mỗi phần tử | $t$ phép băm và cộng | $t$ mỗi phần tử |
| *lấy cực tiểu* | mỗi truy vấn | $t$ phép băm và so | $t$ mỗi truy vấn |

Bộ nhớ: $mt$ bộ đếm, mỗi bộ đếm $\lceil\log_2(r+1)\rceil$ bit, cộng phần mô tả $t$ hàm băm.
:::

::: example Ví dụ 09.9 (Bảng $2\times3$ trên dòng mười lăm phần tử)
**Dữ kiện.** Bảng $t=2$ hàng, $m=3$ ô, chạy trên dòng của Ví dụ 09.1; hai hàm băm cho $h_1$: $\mathrm a\mapsto0$, $\mathrm b\mapsto1$, $\mathrm c\mapsto2$, $\mathrm d\mapsto0$ và $h_2$: $\mathrm a\mapsto1$, $\mathrm b\mapsto2$, $\mathrm c\mapsto1$, $\mathrm d\mapsto0$.

**Tính.** *Cộng ô* ở năm bước đầu:

| $r$ | $x_r$ | $A_1$ | $A_2$ |
|---:|---|---|---|
| 1 | $\mathrm a$ | $[1,0,0]$ | $[0,1,0]$ |
| 2 | $\mathrm b$ | $[1,1,0]$ | $[0,1,1]$ |
| 3 | $\mathrm c$ | $[1,1,1]$ | $[0,2,1]$ |
| 4 | $\mathrm b$ | $[1,2,1]$ | $[0,2,2]$ |
| 5 | $\mathrm d$ | $[2,2,1]$ | $[1,2,2]$ |

Cuối dòng, $A_1=[f_{\mathrm a}+f_{\mathrm d},f_{\mathrm b},f_{\mathrm c}]=[8,4,3]$ và $A_2=[f_{\mathrm d},f_{\mathrm a}+f_{\mathrm c},f_{\mathrm b}]=[3,8,4]$. *Lấy cực tiểu:*

- $\widehat f_{\mathrm a}=\min(8,8)=8$, thật là 5;
- $\widehat f_{\mathrm b}=\min(4,4)=4$; $\widehat f_{\mathrm c}=\min(3,8)=3$; $\widehat f_{\mathrm d}=\min(8,3)=3$, đều đúng.

Phần tử $\mathrm a$ va chạm với $\mathrm d$ ở hàng 1 và với $\mathrm c$ ở hàng 2, nên cả hai ô của nó thừa 3. Hai phần tử $\mathrm c$ và $\mathrm d$ có một hàng không va chạm, và phép lấy cực tiểu chọn đúng hàng đó.
:::

Hàm Python đánh số hàng từ 0.

```python fold
class CountMin:
    """COUNT-MIN: t hàng, mỗi hàng m ô; ham_bam[j](x) trả ô của x ở hàng j."""

    def __init__(self, ham_bam, m):
        """KHỞI-TẠO-CM: mọi ô bằng 0."""
        self.ham_bam = ham_bam
        self.A = [[0] * m for _ in ham_bam]

    def cap_nhat(self, x):
        """CẬP-NHẬT-CM: cộng 1 vào ô của x ở mỗi hàng."""
        for j, h in enumerate(self.ham_bam):
            self.A[j][h(x)] += 1

    def truy_van(self, u):
        """TRUY-VẤN-CM: cực tiểu của t ô của u."""
        return min(self.A[j][h(u)] for j, h in enumerate(self.ham_bam))


h1 = {"a": 0, "b": 1, "c": 2, "d": 0}
h2 = {"a": 1, "b": 2, "c": 1, "d": 0}
cm = CountMin([h1.__getitem__, h2.__getitem__], m=3)
for x in "abcbdacdabdcaab":
    cm.cap_nhat(x)
print([cm.truy_van(u) for u in "abcd"])  # [8, 4, 3, 3], như Ví dụ 09.9
```

::: lemma Bổ đề 09.25 (Ô không nhỏ hơn tần suất)
**Giả thiết.** Thuật toán 09.24 trên dòng $x_1,\ldots,x_r$.

**Kết luận.** Với mọi $j$, $A_j[h_j(u)]=f_u+Z_j$ với
$$
Z_j=\sum_{u'\ne u,\ h_j(u')=h_j(u)}f_{u'}\ \ge0,
$$
và $\widehat f_u=f_u+\min_jZ_j\ge f_u$.
:::

::: proof
**Bất biến ô, quy nạp theo $r$.** Với $r=0$, mọi ô và mọi tần suất bằng 0. Khi $x_r$ đến, $f_{x_r}$ tăng 1 và *cộng ô* tăng đúng ô $h_j(x_r)$ ở mỗi hàng, ô có tổng chứa $f_{x_r}$; nên $A_j[a]=\sum_{u:\,h_j(u)=a}f_u$ được giữ.

**Tách số hạng của $u$.** Trong tổng của ô $h_j(u)$ có số hạng $f_u$; phần còn lại $Z_j$ là tổng các tần suất, nên không âm, và lấy cực tiểu theo $j$ cho kết luận. $\square$
:::

::: lemma Bổ đề 09.26 (Nhiễu của một hàng)
**Giả thiết.** Như Bổ đề 09.25; $h_j$ được chọn đều từ một họ băm phổ dụng; $u$ cố định; $r\ge1$.

**Kết luận.** $\mathbb E[Z_j]\le(r-f_u)/m\le r/m$ và $\Pr[Z_j\ge2r/m]\le1/2$.
:::

::: proof
**Kỳ vọng.** Dòng cố định, chỉ $h_j$ ngẫu nhiên. Theo tuyến tính kỳ vọng và Định nghĩa 09.22,
$$
\begin{aligned}\mathbb E[Z_j]&=\sum_{u'\ne u}f_{u'}\\&\qquad\cdot\Pr[h_j(u')=h_j(u)]\\&\le\frac1m\sum_{u'\ne u}f_{u'}\\&=\frac{r-f_u}{m}.\end{aligned}
$$

**Markov.** $Z_j\ge0$ theo Bổ đề 09.25, nên bất đẳng thức Markov với ngưỡng $2r/m$ cho $\Pr[Z_j\ge2r/m]\le(r/m)/(2r/m)=1/2$. $\square$
:::

Ở Ví dụ 09.9 hai hàm băm đã cố định và nhiễu của $\mathrm a$ là $Z_1=Z_2=3$; nếu hàm băm được chọn từ một họ phổ dụng, Bổ đề 09.26 cho $\mathbb E[Z_j]\le(15-5)/3=10/3$.

Một hàng thất bại với xác suất không quá $1/2$, và các hàng độc lập nhân các xác suất thất bại lại. Trong Định lý 09.27, $\kappa$ đặt ngưỡng tham chiếu $r/\kappa$, ngưỡng của những phần tử chiếm từ $1/\kappa$ dòng trở lên, và $\varepsilon$ là tỷ lệ sai cho phép so với ngưỡng đó. Chẳng hạn, với $\kappa=1\,000$ và $\varepsilon=0{,}5$, ngưỡng là $0{,}1\%$ của dòng và sai số cho phép là nửa ngưỡng, tức $0{,}0005\,r$.

::: theorem Định lý 09.27 (Bảo đảm của Count-Min)
**Giả thiết.** Dòng $x_1,\ldots,x_r$ cố định, $r\ge1$, mỗi phần tử cộng 1 vào tần suất của nó. Tham số $\kappa\ge1$, $0<\varepsilon\le1$, $0<\delta<1$; $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$. Các hàm $h_1,\ldots,h_t$ được chọn độc lập, mỗi hàm đều từ một họ băm phổ dụng $\mathcal U\to\{0,\ldots,m-1\}$.

**Kết luận.** Với mỗi $u\in\mathcal U$ cố định, $\widehat f_u\ge f_u$ chắc chắn, và
$$
\Pr\Bigl[\widehat f_u\ge f_u+\frac{\varepsilon r}{\kappa}\Bigr]\le2^{-t}\le\delta .
$$
:::

::: proof
**Cận dưới.** Bổ đề 09.25 cho $\widehat f_u\ge f_u$ với mọi hàm băm.

**Đổi về nhiễu của từng hàng.** $\widehat f_u\ge f_u+\varepsilon r/\kappa$ khi và chỉ khi mọi $Z_j\ge\varepsilon r/\kappa$. Vì $m\ge2\kappa/\varepsilon$, $2r/m\le\varepsilon r/\kappa$, nên mỗi $Z_j\ge\varepsilon r/\kappa$ kéo theo $Z_j\ge2r/m$.

**Tích trên các hàng.** $Z_j$ chỉ phụ thuộc $h_j$ và các $h_j$ độc lập, nên theo Bổ đề 09.26,
$$
\begin{aligned}&\Pr\Bigl[\widehat f_u\ge f_u+\frac{\varepsilon r}\kappa\Bigr]\\&\quad\le\prod_{j=1}^{t}\Pr[Z_j\ge2r/m]\\&\quad\le2^{-t}\le\delta,\end{aligned}
$$
với bất đẳng thức cuối dùng $2^t\ge1/\delta$. $\square$
:::

Bỏ tính độc lập giữa các hàng thì xác suất không giảm theo $t$: nếu hàng 2 của Ví dụ 09.9 dùng lại $h_1$, các ước lượng thành $8,4,3,8$. Sai số tính theo $r$, nên phần tử có $f_u$ nhỏ hơn nhiều $\varepsilon r/\kappa$ có thể bị ước lượng gấp nhiều lần.

::: remark Nhận xét 09.28 (Trong thực hành)
Redis tạo phác thảo Count-min bằng `CMS.INITBYPROB` với hai tham số `error` (sai số cho phép theo tỷ lệ tổng số lần đếm, quyết định số ô mỗi hàng) và `probability` (xác suất thừa quá mức đó, quyết định số hàm băm), đúng vai của $\varepsilon/\kappa$ và $\delta$ trong Định lý 09.27; với `error` bằng $0{,}001$, mỗi hàng có $2\,000$ ô. Redis khuyên bỏ qua các kết quả dưới `error` nhân tổng số lần đếm, vì ở mức đó nhiễu va chạm có thể lớn hơn tần suất thật. `CMS.MERGE` chỉ gộp các phác thảo cùng độ rộng và độ sâu, nên cùng hàm băm, bằng cách cộng từng ô; phép gộp đúng vì mỗi ô là một tổng tần suất (Bổ đề 09.25) (tài liệu Redis, *Count-min sketch*).
:::

::: exercise Bài tập 09.3 (Gộp ước lượng và mẹo trung vị)
Chín ước lượng $2,4,4,8,4,64,4,2,8$ được tính trên dòng có $d=4$.

(a) Tính ước lượng gộp của Thuật toán 09.14 với $g=1$, $g=3$ và $g=9$.

(b) Với $\lambda=8$, dùng Hệ quả 09.16 chặn xác suất trung vị của $q=11$ ước lượng độc lập lệch quá 8 lần. Số lẻ $q$ nhỏ nhất nào làm cận này không vượt $10^{-3}$?
:::

::: hint
(b) Giải $0{,}5733^{q/2}\le10^{-3}$ theo $q$.
:::

::: solution
**Câu (a).** $g=1$: trung bình $100/9\approx11{,}1$. $g=3$: các nhóm $(2,4,4)$, $(8,4,64)$, $(4,2,8)$ có trung bình $10/3$, $76/3$, $14/3$; trung vị $14/3\approx4{,}67$. $g=9$: trung vị thuần 4.

**Câu (b).** $4\eta\approx0{,}5733$; với $q=11$, cận là $0{,}5733^{5{,}5}\approx0{,}047$. Điều kiện $0{,}5733^{q/2}\le10^{-3}$ tương đương $q\ge2\ln(10^{-3})/\ln0{,}5733\approx24{,}8$, nên $q=25$.

**Kiểm tra lại.** $0{,}5733^{12{,}5}\approx9{,}5\cdot10^{-4}\le10^{-3}<0{,}5733^{11{,}5}\approx1{,}7\cdot10^{-3}$.
:::

::: exercise Bài tập 09.4 (Chọn tham số Count-Min)
Chọn $m$, $t$ và số bộ đếm cho $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$ theo Định lý 09.27. Sai số cho phép bằng bao nhiêu phần của $r$?
:::

::: hint
Dùng $m=\lceil2\kappa/\varepsilon\rceil$ và $t=\lceil\log_2(1/\delta)\rceil$.
:::

::: solution
$m=\lceil2\cdot100/0{,}1\rceil=2\,000$; $t=\lceil\log_2100\rceil=7$, vì $2^6=64<100\le128=2^7$. Bảng có $2\,000\cdot7=14\,000$ bộ đếm. Sai số cho phép là $\varepsilon r/\kappa=0{,}001\,r$.

**Kiểm tra lại.** $2^{-7}=1/128\approx0{,}0078\le0{,}01$.
:::

**Câu hỏi tự kiểm tra.**

1. Bước nào trong chứng minh Bổ đề 09.15 dùng giả thiết $G$ là một khoảng?
2. Nếu bộ đếm của biến AMS là tần suất $f_{x_I}$ của cả dòng thay cho $v_I$, kỳ vọng của $r(2f_{x_I}-1)$ trên dòng mười lăm phần tử bằng bao nhiêu?
3. Trong chứng minh Định lý 09.27, tính độc lập giữa các hàng được dùng ở đâu, và tính phổ dụng của từng hàng được dùng ở đâu?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước đầu: từ $M\notin G$ suy ra $M$ nằm bên trái hoặc bên phải $G$, rồi mọi giá trị đứng trước (hoặc sau) $M$ cũng ra ngoài $G$. Với $G$ là hợp hai khoảng rời, một giá trị nằm giữa hai khoảng có thể là trung vị trong khi các giá trị khác thuộc $G$.
2. $\mathbb E=\sum_u\frac{f_u}{r}\,r(2f_u-1)=2F_2-F_1=118-15=103$, không bằng $F_2=59$.
3. Độc lập dùng ở bước tích trên các hàng, để xác suất mọi hàng cùng thất bại bằng tích các xác suất. Tính phổ dụng dùng trong Bổ đề 09.26, ở cận $\Pr[h_j(u')=h_j(u)]\le1/m$.
:::

Cả ba cấu trúc của mục này đếm trên toàn dòng: một phần tử xuất hiện nhiều cách đây một năm vẫn được tính như hôm nay. Trên Ví dụ 09.1, $f_{\mathrm a}=5$ trên cả dòng, nhưng $\mathrm a$ chỉ xuất hiện 3 lần trong 8 vị trí cuối.

<!-- note-topic-id: lec-09-topic-05 -->
## 4. Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM

Bài toán của mục này là Định nghĩa 09.4: trên dòng bit của một URL ở Mục 1.3, với $N=10^9$ và mọi $k\le N$, ước lượng số bit 1 trong $k$ vị trí cuối mà không giữ cả cửa sổ.

### 4.1 Tính chất của bài toán

Lập luận đếm của Mệnh đề 09.5 áp dụng cho cửa sổ: hai cửa sổ khác nhau cùng một trạng thái thì một truy vấn nào đó phân biệt được chúng.

::: proposition Mệnh đề 09.29 (Đếm chính xác trong cửa sổ cần $N$ bit)
**Giả thiết.** Một thuật toán dòng tất định đọc dòng bit và giữ trạng thái ít hơn $N$ bit.

**Kết luận.** Có một dòng mà thuật toán trả sai $y_N$, số bit 1 trong cả cửa sổ; do đó nó cũng sai với một truy vấn $k\le N$ nào đó.
:::

::: proof
**Hai cửa sổ cùng trạng thái.** Có $2^N$ dòng gồm đúng $N$ bit, mỗi dòng là một cửa sổ; trạng thái ít hơn $N$ bit nhận ít hơn $2^N$ giá trị. Theo nguyên lý chuồng bồ câu, có hai cửa sổ $\mathbf w\ne\mathbf w'$ cùng một trạng thái.

**Đẩy chỗ khác nhau tới biên trái.** Gọi $\nu$ là vị trí, tính từ phải, của bit khác nhau đầu tiên của $\mathbf w$ và $\mathbf w'$. Cho cả hai đọc thêm $N-\nu$ bit 0. Phép cập nhật chỉ phụ thuộc trạng thái và bit mới, nên hai dòng vẫn cùng trạng thái. Lúc này bit thứ $\nu$ cũ là bit trái cùng của cửa sổ, các bit cũ hơn đã ra khỏi cửa sổ, và $N-1$ bit còn lại trùng nhau. Hai cửa sổ có số bit 1 hơn kém nhau 1, nhưng thuật toán trả cùng một số, nên sai ở một trong hai. Chẳng hạn với $N=4$, hai cửa sổ $1001$ và $0101$ có cùng 2 bit 1 và khác nhau ở $\nu=3$; đọc thêm một bit 0, chúng thành $0010$ và $1010$, có 1 và 2 bit 1. $\square$
:::

### 4.2 Thùng và sáu quy tắc

Ý tưởng của thuật toán Datar–Gionis–Indyk–Motwani (DGIM) là chia các bit 1 gần đây thành những nhóm liên tiếp theo thời gian, mỗi nhóm chứa một lũy thừa của 2 bit 1, nhóm càng cũ càng lớn, và chỉ lưu vị trí bit 1 mới nhất cùng số bit 1 của mỗi nhóm. Truy vấn cắt ngang nhiều nhất một nhóm; các nhóm mới hơn được cộng đủ và chứa nhiều bit 1, nên phần đoán sai nhỏ so với đáp số.

::: example Ví dụ 09.10 (Sáu nhóm bit 1)
**Dữ kiện.** Hai mươi lăm bit cuối của một dòng, từ cũ sang mới, ở các vị trí $r-24,\ldots,r$, là `1011011000101110110010110` (Leskovec và cộng sự 2020, Hình 4.2).

**Tính.** Đọc từ mới về cũ, các nhóm và số bit 1:

| Nhóm | Các bit 1 | Số bit 1 | Vị trí bit 1 mới nhất |
|---|---|---:|---|
| 1 | $r-1$ | 1 | $r-1$ |
| 2 | $r-2$ | 1 | $r-2$ |
| 3 | $r-7$, $r-4$ | 2 | $r-4$ |
| 4 | $r-12$, $r-11$, $r-10$, $r-8$ | 4 | $r-8$ |
| 5 | $r-21$, $r-19$, $r-18$, $r-14$ | 4 | $r-14$ |
| 6 | $r-24$, $r-22$ và 6 bit 1 cũ hơn, ngoài phần đã viết | 8 | $r-22$ |

Từ mới về cũ, số bit 1 các nhóm là $1,1,2,4,4,8$, không giảm, và mỗi số xuất hiện một hoặc hai lần. Nhóm 3 phủ bốn vị trí $r-7,\ldots,r-4$ nhưng chỉ chứa 2 bit 1.
:::

![Hai mươi lăm ô bit; sáu khung nhóm chứa 8, 4, 4, 2, 1, 1 bit 1 từ cũ sang mới, khung trái cùng bị cắt ở mép trái. Đường nét đứt trước r trừ 9 đánh dấu mười vị trí cuối.](img/lec-09/dgim-trang-thai.svg)

Số trên mỗi khung là số bit 1, không phải số ô; khung chứa 2 bit 1 phủ bốn ô $1001$. Mỗi khung bắt đầu ở bit 1 cũ nhất của nhóm.

::: definition Định nghĩa 09.30 (Thùng và biểu diễn DGIM)
Cho cửa sổ độ dài $N$ và vị trí hiện tại $r$.

- Một **thùng** (bucket) $b$ là một đoạn vị trí liên tiếp của dòng kết thúc ở một bit 1. **Mốc phải** (right end) $\tau_b$ của thùng là vị trí cuối của đoạn; **cỡ** $\lvert b\rvert$ là số bit 1 trong đoạn. Thùng được lưu bằng hai số $\tau_b\bmod N$ và $\log_2\lvert b\rvert$; đầu trái của đoạn không được lưu.
- Một **biểu diễn DGIM** của cửa sổ là một dãy thùng có mốc phải trong cửa sổ, thỏa sáu quy tắc:
  1. mốc phải của mỗi thùng là một vị trí có bit 1;
  2. mọi bit 1 trong cửa sổ thuộc một thùng;
  3. không vị trí nào thuộc hai thùng;
  4. mỗi cỡ có một hoặc hai thùng, từ cỡ 1 tới một cỡ lớn nhất;
  5. mọi cỡ là lũy thừa của 2;
  6. đi về quá khứ, cỡ các thùng không giảm.
:::

Ví dụ 09.10 là một biểu diễn DGIM với các cỡ $1,1,2,4,4,8$. Ba thùng cỡ 1 vi phạm quy tắc 4; một thùng cỡ 2 mới hơn một thùng cỡ 1 vi phạm quy tắc 6. Theo quy tắc 2, giữa hai thùng liền nhau theo thời gian không có bit 1 nào. Theo quy tắc 3, một thùng không phải cũ nhất bắt đầu sau mốc phải của thùng liền trước, mà mốc này nằm trong cửa sổ, nên chỉ thùng cũ nhất có thể vắt qua biên trái của cửa sổ.

### 4.3 Giả mã và chạy tay

Bit 1 mới là một thùng cỡ 1. Nếu khi đó có ba thùng cỡ 1, hai thùng cũ nhất hợp thành một thùng cỡ 2; việc này có thể tạo ba thùng cỡ 2, và phép hợp lan lên như phép nhớ khi cộng 1 vào một số nhị phân. Truy vấn cộng đủ các thùng mới hơn thùng cắt ngang biên và cộng một nửa thùng đó.

::: algorithm Thuật toán 09.31 (DGIM: CẬP-NHẬT-DGIM, XÓA-THÙNG-HẾT-HẠN, THÊM-THÙNG, GỘP-DÂY-CHUYỀN, TRUY-VẤN-DGIM)
**Đầu vào.** Dòng bit $x_1,x_2,\ldots$; độ dài cửa sổ $N$; truy vấn $k$ với $1\le k\le N$.

**Đầu ra.** Sau mỗi bit, một biểu diễn DGIM; khi có truy vấn, ước lượng $\widehat y_k$.

**Giả thiết.** Các thùng giữ trong một danh sách theo thời gian; ban đầu danh sách rỗng.

**Các bước.**

- CẬP-NHẬT-DGIM($x$):
  1. $r\leftarrow r+1$; bit mới là $x_r=x$.
  2. *xóa thùng hết hạn:* XÓA-THÙNG-HẾT-HẠN($r$).
  3. Nếu $x_r=1$: *thêm thùng:* THÊM-THÙNG($r$); *gộp dây chuyền:* GỘP-DÂY-CHUYỀN().
- XÓA-THÙNG-HẾT-HẠN($r$): nếu thùng cũ nhất có $\tau_b\le r-N$, xóa nó.
- THÊM-THÙNG($r$): thêm thùng cỡ 1, mốc phải $r$, ở cuối danh sách.
- GỘP-DÂY-CHUYỀN(): $\chi\leftarrow0$; trong khi có ba thùng cỡ $2^\chi$: thay hai thùng cũ nhất trong ba bằng một thùng cỡ $2^{\chi+1}$ có mốc phải là mốc của thùng mới hơn trong hai; $\chi\leftarrow\chi+1$.
- TRUY-VẤN-DGIM($k$):
  1. *tìm thùng biên:* gọi $b^*$ là thùng cũ nhất có $\tau_b\ge r-k+1$; nếu không có, trả 0.
  2. *cộng thùng:* trả $\widehat y_k=T+\lvert b^*\rvert/2$, với $T$ là tổng cỡ các thùng mới hơn $b^*$.

**Dừng.** Mỗi lượt gộp giảm số thùng đi 1, nên GỘP-DÂY-CHUYỀN dừng.

**Trường hợp biên.** Mỗi bước có nhiều nhất một thùng hết hạn, vì các mốc phải khác nhau và trước bước $r$ đều $\ge r-N$.

**Chi phí.**

| Bước | Số lần mỗi bit | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *xóa thùng hết hạn* | 1 | $O(1)$ | $O(1)$ |
| *thêm thùng* | tối đa 1 | $O(1)$ | $O(1)$ |
| *gộp dây chuyền* | tối đa $\lfloor\log_2N\rfloor+1$ lượt | $O(1)$ mỗi lượt | Mệnh đề 09.35 |
| *tìm thùng biên*, *cộng thùng* | mỗi truy vấn | duyệt các thùng | $O(\log N)$ |
:::

::: example Ví dụ 09.11 (Một bit 1 mới)
**Dữ kiện.** Các thùng (cỡ, mốc phải) của Ví dụ 09.10: $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$. Bit 1 đến ở vị trí $r+1$; $N$ đủ lớn để không thùng nào hết hạn (Leskovec và cộng sự 2020, Ví dụ 4.13).

**Tính.**

1. *Xóa thùng hết hạn:* không có.
2. *Thêm thùng:* $(1,r+1)$. Có ba thùng cỡ 1, mốc $r-2$, $r-1$, $r+1$.
3. *Gộp dây chuyền*, $\chi=0$: gộp hai thùng cũ nhất, mốc $r-2$ và $r-1$, thành $(2,r-1)$.
4. *Gộp dây chuyền*, $\chi=1$: hai thùng cỡ 2, mốc $r-4$ và $r-1$; dừng.

Theo vị trí hiện tại $r'=r+1$, trạng thái mới là $(8,r'-23)$, $(4,r'-15)$, $(4,r'-9)$, $(2,r'-5)$, $(2,r'-2)$, $(1,r')$.

Các cỡ từ mới về cũ là $1,2,2,4,4,8$, vẫn thỏa quy tắc 4 và 6.
:::

![Trước khi gộp: cỡ 8, 4, 4, 2, 1, 1, 1, thùng cuối là bit 1 mới. Hai thùng cỡ 1 cũ nhất gộp thành một thùng cỡ 2. Sau cập nhật: cỡ 8, 4, 4, 2, 2, 1.](img/lec-09/note-dgim-cap-nhat.svg)

Hai khung viền nét đứt trong hình là hai thùng cỡ 1 cũ nhất. Phép gộp phải chọn hai thùng cũ nhất: với các cỡ từ cũ sang mới $2,2,2,1$, gộp hai thùng cỡ 2 mới nhất cho $2,4,1$, và đi về quá khứ cỡ giảm từ 4 xuống 2, phá quy tắc 6.

::: example Ví dụ 09.12 (Truy vấn mười vị trí cuối)
**Dữ kiện.** Trạng thái của Ví dụ 09.10; $k=10$, tức các vị trí $r-9,\ldots,r$, bên phải đường nét đứt của hình trạng thái (Leskovec và cộng sự 2020, Ví dụ 4.12).

**Tính.** *Tìm thùng biên:* các thùng có mốc phải $\ge r-9$ là $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$; thùng cũ nhất trong số đó là $b^*=(4,r-8)$. *Cộng thùng:* $T=2+1+1=4$, và $\widehat y_{10}=4+4/2=6$.

Mười bit cuối là $0110010110$, có 5 bit 1, nên ước lượng thừa 1. Thùng $(4,r-8)$ có bit 1 ở $r-12$, $r-11$, $r-10$ ngoài hậu tố và chỉ mốc phải $r-8$ trong hậu tố, nên phần đoán một nửa, 2, thừa 1.
:::

Danh sách `thung` lưu các cặp `[cỡ, mốc phải]` từ cũ sang mới.

```python fold
class DGIM:
    """DGIM cho cửa sổ độ dài N; thung: danh sách [cỡ, mốc phải] từ cũ sang mới."""

    def __init__(self, N):
        self.N, self.r, self.thung = N, 0, []

    def xoa_thung_het_han(self):
        """XÓA-THÙNG-HẾT-HẠN: bỏ thùng cũ nhất nếu mốc phải đã ra khỏi cửa sổ."""
        if self.thung and self.thung[0][1] <= self.r - self.N:
            self.thung.pop(0)

    def them_thung(self):
        """THÊM-THÙNG: thùng cỡ 1 cho bit 1 ở vị trí r."""
        self.thung.append([1, self.r])

    def gop_day_chuyen(self):
        """GỘP-DÂY-CHUYỀN: khi có ba thùng cùng cỡ, gộp hai thùng cũ nhất."""
        co = 1
        while True:
            cung_co = [i for i, (c, _) in enumerate(self.thung) if c == co]
            if len(cung_co) < 3:
                return
            i, j = cung_co[0], cung_co[1]       # i cũ hơn j
            self.thung[j] = [2 * co, self.thung[j][1]]
            del self.thung[i]
            co *= 2

    def cap_nhat(self, bit):
        """CẬP-NHẬT-DGIM: xóa thùng hết hạn; với bit 1, thêm thùng rồi gộp."""
        self.r += 1
        self.xoa_thung_het_han()
        if bit == 1:
            self.them_thung()
            self.gop_day_chuyen()

    def truy_van(self, k):
        """TRUY-VẤN-DGIM: cộng đủ các thùng mới hơn b*, cộng một nửa b*."""
        trong = [c for c, tau in self.thung if tau >= self.r - k + 1]
        return sum(trong[1:]) + trong[0] / 2 if trong else 0


d = DGIM(N=10**9)
d.r, d.thung = 25, [[8, 3], [4, 11], [4, 17], [2, 21], [1, 23], [1, 24]]  # Ví dụ 09.10
print(d.truy_van(10))   # 6.0, như Ví dụ 09.12
d.cap_nhat(1)
print(d.thung)          # [[8, 3], [4, 11], [4, 17], [2, 21], [2, 24], [1, 26]], như Ví dụ 09.11
```

Hàm `gop_day_chuyen` duyệt cả danh sách ở mỗi lượt gộp; bảng chi phí giả thiết mỗi lượt $O(1)$, đạt được khi giữ một danh sách cho mỗi cỡ.

### 4.4 Đánh giá: tính đúng, bộ nhớ, sai số và chi phí

::: theorem Định lý 09.32 (CẬP-NHẬT-DGIM giữ sáu quy tắc)
**Giả thiết.** Trước bước $r$, các thùng là một biểu diễn DGIM của cửa sổ $r-N,\ldots,r-1$.

**Kết luận.** Sau CẬP-NHẬT-DGIM($x_r$), các thùng là một biểu diễn DGIM của cửa sổ $r-N+1,\ldots,r$.
:::

::: proof
**Xóa thùng hết hạn.** Chỉ thùng cũ nhất có thể có $\tau_b=r-N$, và mọi bit 1 của nó nằm ngoài cửa sổ mới, nên xóa nó không phá quy tắc 2. Thùng cũ nhất có cỡ lớn nhất (quy tắc 6), nên xóa nó giữ quy tắc 4; các quy tắc khác không bị ảnh hưởng.

**Bit 0 và thêm thùng.** Với $x_r=0$, không gì đổi. Với $x_r=1$, thùng $(1,r)$ thỏa quy tắc 1, 5, phủ bit mới (quy tắc 2, 3) và là thùng mới nhất với cỡ nhỏ nhất (quy tắc 6).

**Bất biến của vòng gộp.** Xét $\mathcal I_\chi$: quy tắc 1, 2, 3, 5, 6 thỏa; mỗi cỡ $2^i$ với $i<\chi$ có một hoặc hai thùng; cỡ $2^\chi$ có một đến ba thùng; các cỡ lớn hơn giữ số thùng như sau bước xóa. $\mathcal I_0$ đúng sau *thêm thùng*. Nếu cỡ $2^\chi$ có ba thùng $b'$, $b''$, $b'''$ từ cũ sang mới, chúng liền nhau theo thời gian (quy tắc 6), và giữa $b'$, $b''$ không có bit 1 (quy tắc 2); thùng gộp là đoạn từ đầu $b'$ tới $\tau_{b''}$, chứa đúng $2^{\chi+1}$ bit 1 và có mốc phải là bit 1. Mọi thùng cũ hơn $b'$ có cỡ ít nhất $2^{\chi+1}$, nên quy tắc 6 giữ. Sau lượt gộp, cỡ $2^\chi$ còn một thùng và cỡ $2^{\chi+1}$ thêm một thùng, nên $\mathcal I_{\chi+1}$ đúng.

**Kết thúc.** Vòng lặp dừng khi cỡ $2^\chi$ có một hoặc hai thùng; khi đó $\mathcal I_\chi$ cho quy tắc 4, và mọi mốc phải nằm trong cửa sổ mới. $\square$
:::

::: proposition Mệnh đề 09.33 (Số thùng và bộ nhớ)
**Giả thiết.** Một biểu diễn DGIM của cửa sổ độ dài $N\ge1$.

**Kết luận.** Cỡ lớn nhất không vượt $2^{\lfloor\log_2N\rfloor}$, có nhiều nhất $2(\lfloor\log_2N\rfloor+1)$ thùng, mỗi thùng lưu bằng $\lceil\log_2N\rceil+\lceil\log_2(\lfloor\log_2N\rfloor+1)\rceil$ bit; tổng bộ nhớ là $O(\log^2N)$ bit, cộng $\lceil\log_2N\rceil$ bit cho $r\bmod N$.
:::

::: proof
Gọi $b$ là một thùng cỡ lớn nhất $2^J$. Theo quy tắc 4 và 6, mỗi cỡ $2^0,\ldots,2^{J-1}$ có ít nhất một thùng mới hơn $b$, nằm trọn trong cửa sổ vì đứng sau $\tau_b$; chúng chứa ít nhất $1+2+\cdots+2^{J-1}=2^J-1$ bit 1. Cộng bit 1 ở $\tau_b$, cửa sổ có ít nhất $2^J$ bit 1, nên $2^J\le N$. Có nhiều nhất $\lfloor\log_2N\rfloor+1$ cỡ, mỗi cỡ hai thùng. Mốc phải lưu theo modulo $N$ cần $\lceil\log_2N\rceil$ bit, và cùng với $r\bmod N$ xác định vị trí thật vì cửa sổ có đúng $N$ vị trí liên tiếp; số mũ của cỡ cần $\lceil\log_2(\lfloor\log_2N\rfloor+1)\rceil$ bit. $\square$
:::

Với $N=10^9$: $\lfloor\log_2N\rfloor=29$, nhiều nhất 60 thùng, mỗi thùng $30+5=35$ bit, tổng $60\cdot35+30=2\,130$ bit, khoảng 266 byte so với 125 MB.

::: theorem Định lý 09.34 (Cận sai số 50%)
**Giả thiết.** Một biểu diễn DGIM; $1\le k\le N$.

**Kết luận.** Nếu $y_k=0$ thì $\widehat y_k=0$. Nếu $y_k>0$ thì $\tfrac12\,y_k\le\widehat y_k\le\tfrac32\,y_k$.
:::

::: proof
**Hậu tố gồm các thùng mới hơn và một phần của $b^*$.** Nếu $y_k=0$, không thùng nào có mốc phải trong hậu tố (quy tắc 1), và *tìm thùng biên* trả 0. Nếu $y_k>0$, bit 1 trong hậu tố thuộc một thùng có mốc phải sau nó (quy tắc 2), nên $b^*$ tồn tại. Các thùng mới hơn $b^*$ nằm trọn trong hậu tố, các thùng cũ hơn có mốc phải trước $r-k+1$, nên $y_k=T+\pi$, với $\pi$ là số bit 1 của $b^*$ trong hậu tố; theo quy tắc 1, $1\le\pi\le\lvert b^*\rvert=2^\mu$.

**Phần cộng đủ lớn.** Theo quy tắc 4 và 6, mỗi cỡ $2^0,\ldots,2^{\mu-1}$ có ít nhất một thùng mới hơn $b^*$, nên $T\ge2^\mu-1$ và $y_k\ge2^\mu$.

**Phần đoán sai ít.** $\widehat y_k-y_k=2^{\mu-1}-\pi$, nên $\lvert\widehat y_k-y_k\rvert\le2^{\mu-1}\le\frac12y_k$. $\square$
:::

Ước lượng thừa nhiều nhất khi $\pi=1$, như Ví dụ 09.12, và thiếu nhiều nhất khi $\pi=2^\mu$. Bảo đảm này tất định, đúng cho mọi dòng.

::: proposition Mệnh đề 09.35 (Chi phí của CẬP-NHẬT-DGIM)
**Giả thiết.** Thuật toán 09.31 chạy từ danh sách rỗng trên $x_1,\ldots,x_r$; mỗi lượt gộp tốn $O(1)$ phép.

**Kết luận.**

(a) Một bit 0 tốn $O(1)$ phép; một bit 1 gây nhiều nhất $\lfloor\log_2N\rfloor+1$ lượt gộp, tức $O(\log N)$ phép ở trường hợp xấu nhất.

(b) Tổng số lượt gộp sau $r$ bit không vượt số bit 1 đã đến; chi phí khấu hao là nhiều nhất một lượt gộp cho mỗi bit 1.

(c) Một truy vấn tốn $O(\log N)$ phép.
:::

::: proof
**Phần (a).** Bit 0 chỉ chạy *xóa thùng hết hạn*. Một lượt gộp ở mức $\chi$ cần ba thùng cỡ $2^\chi$, ít nhất hai trong đó có từ trước bước $r$, nên $2^\chi$ không vượt cỡ lớn nhất của biểu diễn trước, tức $\chi\le\lfloor\log_2N\rfloor$ theo Mệnh đề 09.33; mỗi mức gộp nhiều nhất một lượt.

**Phần (b), đếm số thùng.** Mỗi bit 1 tạo đúng một thùng; mỗi lượt gộp và mỗi lần hết hạn giảm số thùng đi 1. Số thùng sau $r$ bit bằng số bit 1 trừ số lượt gộp trừ số lần hết hạn, và không âm, nên số lượt gộp không vượt số bit 1.

**Phần (c).** Truy vấn duyệt nhiều nhất $2(\lfloor\log_2N\rfloor+1)$ thùng (Mệnh đề 09.33). $\square$
:::

::: exercise Bài tập 09.5 (Hai bit 1 liên tiếp)
Một biểu diễn DGIM có các thùng (cỡ, mốc phải), từ cũ sang mới: $(4,r-9)$, $(2,r-6)$, $(2,r-3)$, $(1,r-1)$; cửa sổ đủ dài để không thùng nào hết hạn. Bit 1 đến ở vị trí $r+1$ rồi $r+2$. Ghi trạng thái sau mỗi bit và các lượt gộp.
:::

::: hint
Sau bit thứ nhất có hai thùng cỡ 1. Sau bit thứ hai, *gộp dây chuyền* đi qua hai mức.
:::

::: solution
**Bit 1 ở $r+1$.** *Thêm thùng* $(1,r+1)$; có hai thùng cỡ 1, không gộp. Trạng thái: $(4,r-9)$, $(2,r-6)$, $(2,r-3)$, $(1,r-1)$, $(1,r+1)$.

**Bit 1 ở $r+2$.** *Thêm thùng* $(1,r+2)$; ba thùng cỡ 1 có mốc $r-1$, $r+1$, $r+2$; gộp hai thùng cũ nhất thành $(2,r+1)$. Nay ba thùng cỡ 2 có mốc $r-6$, $r-3$, $r+1$; gộp hai thùng cũ nhất thành $(4,r-3)$. Hai thùng cỡ 4, dừng. Trạng thái: $(4,r-9)$, $(4,r-3)$, $(2,r+1)$, $(1,r+2)$.

**Kiểm tra lại.** Tổng cỡ tăng từ $4+2+2+1=9$ lên $4+4+2+1=11$, đúng hai bit 1 mới; hai lượt gộp làm số thùng từ $4+2$ xuống $4$.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Mệnh đề 09.29, vì sao phải đọc thêm $N-\nu$ bit trước khi so hai cửa sổ ở truy vấn $k=N$?
2. Trong chứng minh Định lý 09.34, quy tắc nào cho $T\ge2^\mu-1$? Nếu bỏ quy tắc đó, cận nào hỏng?

::: solution Lời giải câu hỏi tự kiểm tra
1. Hai cửa sổ cùng trạng thái có thể có cùng tổng số bit 1, như $1001$ và $0101$. Đọc thêm $N-\nu$ bit đẩy bit khác nhau đầu tiên tới biên trái và đẩy mọi bit cũ hơn ra ngoài, nên hai tổng hơn kém nhau đúng 1.
2. Quy tắc 4 (mọi cỡ nhỏ hơn có mặt) cùng quy tắc 6 (các thùng đó mới hơn $b^*$). Bỏ quy tắc 4, với một thùng cỡ 8 và một thùng cỡ 1 mới hơn, hậu tố chứa thùng cỡ 1 và đúng mốc phải của thùng cỡ 8 có $y_k=2$ nhưng $\widehat y_k=1+4=5$: cận 50% hỏng.

:::

Mỗi phần tử cần một biểu diễn DGIM riêng, nên theo dõi $10^8$ sản phẩm với $N=10^9$ tốn khoảng 266 byte nhân $10^8$, tức 26,6 GB. Cửa sổ còn có biên cứng: bit ở vị trí $r-N+1$ nặng như bit mới nhất, còn bit ở vị trí $r-N$ không được tính.

<!-- note-topic-id: lec-09-topic-06 -->
## 5. Cửa sổ suy giảm mũ và phần tử phổ biến

Một cửa hàng có $10^8$ sản phẩm muốn biết sản phẩm nào đang được mua nhiều gần đây. Lượt mua càng cũ càng ít trọng số, và bộ nhớ không được tăng theo số sản phẩm.

::: example Ví dụ 09.13 (Mười tuần so với một tuần)
**Dữ kiện.** Phim A bán 1 nghìn vé mỗi tuần trong 10 tuần gần nhất; phim B bán 2 nghìn vé tuần gần nhất và không bán trước đó.

**Tính.** Cửa sổ một tuần cho A là 1, B là 2. Nếu thay cửa sổ bằng trọng số $0{,}9^i$ cho tuần cách đây $i$ tuần, A có
$$
\begin{aligned}&1+0{,}9+\cdots+0{,}9^9\\&\ =\frac{1-0{,}9^{10}}{0{,}1}\approx6{,}51,\end{aligned}
$$
còn B vẫn có 2. Cửa sổ một tuần xếp B trên A; trọng số giảm theo tuổi xếp A trên B, vì A bán đều suốt mười tuần.
:::

![Cột theo tuần, từ tuần −9 tới tuần hiện nay: phim A mười cột cao 1, phim B một cột cao 2 ở tuần hiện nay. Khung nét đứt bao tuần hiện nay.](img/lec-09/suy-giam-hai-phim.svg)

Trong hình, khung một tuần chỉ thấy cột 2 của B và một cột 1 của A; chín cột còn lại của A nằm ngoài khung.

::: definition Định nghĩa 09.36 (Cửa sổ suy giảm mũ)
Cho dòng số thực không âm $x_1,x_2,\ldots$ và hằng số suy giảm (decay constant) $c$ với $0<c<1$. **Cửa sổ suy giảm mũ** (exponentially decaying window) gán trọng số $(1-c)^i$ cho phần tử có tuổi $i$, tức $x_{r-i}$; tổng có trọng số sau $r$ phần tử là
$$
D_r=\sum_{i=0}^{r-1}x_{r-i}\,(1-c)^i,
$$
với $D_0=0$.
Với dòng phần tử của $\mathcal U$, **điểm** của $u$, ký hiệu $D_r(u)$, là $D_r$ tính trên dòng $\mathbf 1[x_1=u],\mathbf 1[x_2=u],\ldots$.
:::

Phần tử càng cũ càng nhẹ nhưng không bị cắt hẳn. Ví dụ 09.13 là trường hợp $c=0{,}1$; khi $c\to0$, $D_r(u)$ tiến về $f_u$.

::: proposition Mệnh đề 09.37 (Truy hồi và tổng trọng số)
**Giả thiết.** Như Định nghĩa 09.36; $r\ge1$.

**Kết luận.**

(a) $D_r=(1-c)\,D_{r-1}+x_r$.

(b) $\sum_{i=0}^{r-1}(1-c)^i=\bigl(1-(1-c)^r\bigr)/c<1/c$; do đó nếu mọi $x_i\in[0,1]$ thì $D_r<1/c$.

(c) Với dòng phần tử, $\sum_{u\in\mathcal U}D_r(u)=\bigl(1-(1-c)^r\bigr)/c<1/c$.
:::

::: proof
**Phần (a).** Tách số hạng $i=0$ rồi rút thừa số $1-c$: $D_r=x_r+(1-c)\sum_{i=1}^{r-1}x_{r-i}(1-c)^{i-1}=x_r+(1-c)D_{r-1}$.

**Phần (b).** Tổng cấp số nhân công bội $1-c\ne1$, nhỏ hơn $1/c$ vì $(1-c)^r>0$; mỗi số hạng của $D_r$ không vượt $(1-c)^i$ khi $x_i\le1$.

**Phần (c).** Đổi thứ tự tổng: $\sum_uD_r(u)=\sum_{i=0}^{r-1}(1-c)^i\sum_u\mathbf 1[x_{r-i}=u]$, và tổng trong bằng 1 vì mỗi vị trí mang đúng một phần tử. $\square$
:::

Theo (a), cập nhật $D_r$ tốn một phép nhân và một phép cộng, không cần biết phần tử nào rời đi. Với $x_i=1$ và $c=0{,}1$, $D_r=10(1-0{,}9^r)$ tăng tới 10 mà không đạt.

![Cột trọng số theo tuổi với c bằng 0,1: 1 ở tuổi 0, 0,35 ở tuổi 10, 0,04 ở tuổi 30. Khung nét đứt cao 1 phủ 10 tuổi cuối.](img/lec-09/cua-so-suy-giam.svg)

Với cùng tổng trọng số $1/c=10$, cửa sổ trượt cho trọng số 1 bên trong và 0 bên ngoài, còn cửa sổ suy giảm trải tổng đó lên mọi tuổi; ở tuổi 10 trọng số còn $0{,}9^{10}\approx0{,}35$.

::: example Ví dụ 09.14 (Điểm của bốn phần tử)
**Dữ kiện.** $c=1/2$, $r=15$; phần tử ở vị trí $i$ của Ví dụ 09.1 có tuổi $15-i$ và trọng số $2^{-(15-i)}$.

**Tính.** Phần tử $\mathrm a$ ở vị trí 1, 6, 9, 13, 14, tuổi 14, 9, 6, 2, 1:
$$
\begin{aligned}D_{15}(\mathrm a)&=2^{-1}+2^{-2}+2^{-6}\\&\quad+2^{-9}+2^{-14}\\&=\frac{12\,577}{16\,384}\approx0{,}768 .\end{aligned}
$$
Phần tử $\mathrm b$ ở vị trí 2, 4, 10, 15, tuổi 13, 11, 5, 0: $D_{15}(\mathrm b)=1+2^{-5}+2^{-11}+2^{-13}=8\,453/8\,192\approx1{,}032$. Tương tự $D_{15}(\mathrm c)=2^{-3}+2^{-8}+2^{-12}\approx0{,}129$ và $D_{15}(\mathrm d)=2^{-4}+2^{-7}+2^{-10}\approx0{,}071$.

Phần tử $\mathrm b$ đứng đầu dù $f_{\mathrm a}=5>f_{\mathrm b}=4$, vì $\mathrm b$ vừa xuất hiện ở vị trí cuối. Tổng bốn điểm là $2(1-2^{-15})<2=1/c$, đúng Mệnh đề 09.37(c).
:::

Bài toán **phần tử phổ biến** (popular elements) với ngưỡng $\theta$: sau mỗi phần tử, liệt kê các phần tử có $D_r(u)\ge\theta$ cùng điểm của chúng. Giữ $D_r(u)$ cho mọi $u$ tốn $d$ số. Theo Mệnh đề 09.37(c), tổng mọi điểm nhỏ hơn $1/c$, nên ít hơn $1/(c\theta)$ phần tử có điểm từ $\theta$ trở lên; thuật toán chỉ giữ các điểm đạt ngưỡng $\theta$ và quên phần còn lại, chấp nhận mất phần điểm nhỏ đó.

::: algorithm Thuật toán 09.38 (Phần tử phổ biến: PHẦN-TỬ-PHỔ-BIẾN, NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG)
**Đầu vào.** Dòng $x_1,x_2,\ldots$ trên $\mathcal U$; hằng số suy giảm $c\in(0,1)$; ngưỡng $\theta\in(0,1)$.

**Đầu ra.** Khi có truy vấn, các phần tử đang được theo dõi cùng điểm được giữ $\widehat D_r(u)$.

**Giả thiết.** Các điểm giữ trong một bảng băm; mỗi phép nhân, cộng, tra, xóa tốn $O(1)$.

**Các bước.**

- PHẦN-TỬ-PHỔ-BIẾN($x_1,x_2,\ldots$; $c$, $\theta$): bảng điểm ban đầu rỗng; khi $x_r$ đến:
  1. *nhân suy giảm:* NHÂN-SUY-GIẢM($c$).
  2. *cộng điểm:* CỘNG-ĐIỂM($x_r$).
  3. *xóa dưới ngưỡng:* XÓA-DƯỚI-NGƯỠNG($\theta$).
- NHÂN-SUY-GIẢM($c$): nhân mọi điểm đang giữ với $1-c$.
- CỘNG-ĐIỂM($x$): nếu $x$ đang được theo dõi, cộng 1 vào điểm của nó; nếu không, tạo điểm $1$ cho $x$.
- XÓA-DƯỚI-NGƯỠNG($\theta$): xóa mọi điểm nhỏ hơn $\theta$.

**Trường hợp biên.** Phần tử vừa tạo có điểm $1>\theta$, nên không bị xóa ở bước của chính nó.

**Chi phí.** Với $\Lambda$ điểm đang giữ:

| Bước | Số lần mỗi phần tử | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *nhân suy giảm* | $\Lambda$ | 1 phép nhân | $\Lambda$ |
| *cộng điểm* | 1 | 1 phép tra và cộng | 1 |
| *xóa dưới ngưỡng* | $\Lambda+1$ | 1 phép so | $\Lambda+1$ |

Bộ nhớ: nhiều nhất $\Lambda+1$ cặp (phần tử, điểm) trong một bước; Định lý 09.39 chặn $\Lambda$ sau mỗi bước.
:::

::: example Ví dụ 09.15 (Chạy với $c=\theta=1/2$)
**Dữ kiện.** Dòng của Ví dụ 09.1; $c=1/2$; $\theta=1/2$.

**Tính.**

| $r$ | $x_r$ | sau *nhân suy giảm* và *cộng điểm* | *xóa dưới ngưỡng* | điểm được giữ |
|---:|---|---|---|---|
| 1 | $\mathrm a$ | $\mathrm a:1$ | — | $\mathrm a:1$ |
| 2 | $\mathrm b$ | $\mathrm a:1/2$, $\mathrm b:1$ | — | $\mathrm a:1/2$, $\mathrm b:1$ |
| 3 | $\mathrm c$ | $\mathrm a:1/4$, $\mathrm b:1/2$, $\mathrm c:1$ | $\mathrm a$ | $\mathrm b:1/2$, $\mathrm c:1$ |
| 4 | $\mathrm b$ | $\mathrm b:5/4$, $\mathrm c:1/2$ | — | $\mathrm b:5/4$, $\mathrm c:1/2$ |
| 5 | $\mathrm d$ | $\mathrm b:5/8$, $\mathrm c:1/4$, $\mathrm d:1$ | $\mathrm c$ | $\mathrm b:5/8$, $\mathrm d:1$ |
| 6 | $\mathrm a$ | $\mathrm b:5/16$, $\mathrm d:1/2$, $\mathrm a:1$ | $\mathrm b$ | $\mathrm d:1/2$, $\mathrm a:1$ |
| 7–13 | $\mathrm c,\mathrm d,\mathrm a,\mathrm b,\mathrm d,\mathrm c,\mathrm a$ | điểm $1/4$, $1/2$, $1$ | điểm $1/4$ | phần tử trước: $1/2$; phần tử vừa đến: $1$ |
| 14 | $\mathrm a$ | $\mathrm c:1/4$, $\mathrm a:3/2$ | $\mathrm c$ | $\mathrm a:3/2$ |
| 15 | $\mathrm b$ | $\mathrm a:3/4$, $\mathrm b:1$ | — | $\mathrm a:3/4$, $\mathrm b:1$ |

Thuật toán giữ nhiều nhất 2 điểm sau mỗi bước. Cuối dòng, điểm được giữ của $\mathrm b$ là 1 và của $\mathrm a$ là $3/4$, so với điểm thật $1{,}032$ và $0{,}768$ ở Ví dụ 09.14: phần điểm nhỏ mất khi điểm bị xóa rồi tạo lại.
:::

```python fold
def nhan_suy_giam(diem, c):
    """NHÂN-SUY-GIẢM: nhân mọi điểm đang giữ với 1 - c."""
    for u in diem:
        diem[u] *= 1 - c


def cong_diem(diem, x):
    """CỘNG-ĐIỂM: cộng 1 vào điểm của x; tạo điểm 1 nếu x chưa được theo dõi."""
    diem[x] = diem.get(x, 0) + 1


def xoa_duoi_nguong(diem, theta):
    """XÓA-DƯỚI-NGƯỠNG: bỏ mọi điểm nhỏ hơn theta."""
    for u in [u for u, v in diem.items() if v < theta]:
        del diem[u]


def phan_tu_pho_bien(dong, c, theta):
    """PHẦN-TỬ-PHỔ-BIẾN: bảng điểm được giữ sau khi đọc cả dòng."""
    diem = {}
    for x in dong:
        nhan_suy_giam(diem, c)
        cong_diem(diem, x)
        xoa_duoi_nguong(diem, theta)
    return diem


print(phan_tu_pho_bien("abcbdacdabdcaab", 0.5, 0.5))  # {'a': 0.75, 'b': 1}, như Ví dụ 09.15
```

::: theorem Định lý 09.39 (Số điểm được giữ)
**Giả thiết.** Thuật toán 09.38 với $c\in(0,1)$, $\theta\in(0,1)$, chạy trên dòng $x_1,\ldots,x_r$.

**Kết luận.**

(a) Với mọi $u$ đang được theo dõi, $\widehat D_r(u)\le D_r(u)$.

(b) Sau mỗi bước, số phần tử được theo dõi nhỏ hơn $1/(c\theta)$.
:::

::: proof
**Điểm được giữ không vượt điểm thật, quy nạp theo $r$.** Nếu $u$ được theo dõi từ trước, *nhân suy giảm* và *cộng điểm* cho
$$
\begin{aligned}\widehat D_r(u)&=(1-c)\widehat D_{r-1}(u)\\&\quad+\mathbf 1[x_r=u]\\&\le(1-c)D_{r-1}(u)\\&\quad+\mathbf 1[x_r=u]\\&=D_r(u),\end{aligned}
$$
theo giả thiết quy nạp và Mệnh đề 09.37(a). Nếu $u$ được tạo ở bước $r$, thì $u=x_r$ và $\widehat D_r(u)=1\le D_r(u)$. *Xóa dưới ngưỡng* không đổi các điểm còn lại.

**Đếm.** Sau *xóa dưới ngưỡng*, mọi điểm được giữ đều $\ge\theta$. Gọi $\mathcal T$ là tập $\Lambda$ phần tử được theo dõi; theo (a) và Mệnh đề 09.37(c),
$$
\begin{aligned}\Lambda\theta&\le\sum_{u\in\mathcal T}\widehat D_r(u)\\&\le\sum_{u\in\mathcal U}D_r(u)<\frac1c,\end{aligned}
$$
nên $\Lambda<1/(c\theta)$. $\square$
:::

Với $c=\theta=1/2$, cận là $\Lambda<4$, còn Ví dụ 09.15 giữ nhiều nhất 2 điểm. Với $c=10^{-6}$ và $\theta=1/2$, thuật toán giữ ít hơn $2\cdot10^6$ điểm bất kể $d$; với $10^8$ sản phẩm, đó là ít hơn $2\%$ số sản phẩm. Bỏ *nhân suy giảm* thì điểm thành tần suất, và trên dòng gồm $r$ phần tử phân biệt thuật toán giữ $r$ điểm.

::: remark Nhận xét 09.40 (Trong thực hành)
Nhân Linux tính tải trung bình bằng truy hồi `a1 = a0 * e + a * (1 - e)` trên số tác vụ `nr_running + nr_uninterruptible`, với hệ số `e` bằng $1-c$; đó là truy hồi của Mệnh đề 09.37(a) với số đo mới nhân thêm $c$, nên giá trị bằng $c\,D_r$ (mã nguồn Linux, `kernel/sched/loadavg.c`).
:::

::: exercise Bài tập 09.6 (Ngưỡng $1/4$)
Thuật toán 09.38 chạy với $\theta=1/4$ và $c=1/2$ trên dòng $\mathrm a,\mathrm b,\mathrm c,\mathrm b,\mathrm d$. Ghi các điểm được giữ sau mỗi bước.
:::

::: hint
Một điểm bị xóa khi nhỏ hơn $1/4$; điểm bằng đúng $1/4$ được giữ.
:::

::: solution
Sau $r=1$: $\mathrm a:1$. Sau $r=2$: $\mathrm a:1/2$, $\mathrm b:1$. Sau $r=3$: $\mathrm a:1/4$, $\mathrm b:1/2$, $\mathrm c:1$; điểm $1/4$ không nhỏ hơn $1/4$ nên giữ. Sau $r=4$: $\mathrm a:1/8$ bị xóa, $\mathrm b:1/4+1=5/4$, $\mathrm c:1/2$. Sau $r=5$: $\mathrm b:5/8$, $\mathrm c:1/4$, $\mathrm d:1$.

**Kiểm tra lại.** Tổng điểm sau $r=5$ là $5/8+1/4+1=15/8<2=1/c$; số điểm 3 nhỏ hơn cận $1/(c\theta)=8$.
:::

**Câu hỏi tự kiểm tra.**

1. Nếu mỗi phần tử $x_r$ cộng vào điểm của nó một trọng số $w_r\ge0$ tùy ý thay cho 1, bước nào trong chứng minh Định lý 09.39 hỏng, và vì sao?
2. Vì sao điểm được giữ của $\mathrm a$ ở Ví dụ 09.15 nhỏ hơn điểm thật?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước đếm. Mệnh đề 09.37(c) dùng việc mỗi vị trí góp đúng 1 vào tổng các điểm; với trọng số $w_r$, tổng thành $\sum_{i=0}^{r-1}w_{r-i}(1-c)^i$, không bị chặn bởi $1/c$ khi các $w_r$ lớn tùy ý, nên $\Lambda\theta$ không còn bị chặn.
2. Điểm của $\mathrm a$ bị xóa sau $r=3$, $8$ và $11$, mỗi lần khi xuống $1/4$, rồi được tạo lại bằng 1. Điểm cuối $3/4=2^{-2}+2^{-1}$ chỉ còn phần của hai lần xuất hiện ở vị trí 13 và 14; phần $2^{-14}+2^{-9}+2^{-6}$ của các vị trí 1, 6, 9 đã mất.
:::

Điểm được giữ có thể nhỏ hơn điểm thật, như $3/4$ so với $0{,}768$ của $\mathrm a$ ở Ví dụ 09.15; khi phần thiếu đó đủ lớn, một phần tử có $D_r(u)\ge\theta$ có điểm được giữ dưới $\theta$ và bị xóa.
<!-- note-collapsed -->
<!-- note-topic-id: lec-09-topic-07 -->
## Đọc thêm: giảm sai số của DGIM

::: remark Nhận xét 09.41 (Giảm sai số của DGIM)
Thay quy tắc 4 bằng quy tắc sau, với $\omega\ge3$: mỗi cỡ có $\omega-1$ hoặc $\omega$ thùng, trừ cỡ 1 và cỡ lớn nhất đang có, mỗi cỡ này có từ 1 đến $\omega$ thùng; khi có $\omega+1$ thùng cùng cỡ thì gộp hai thùng cũ nhất (Leskovec và cộng sự 2020, §4.6.6). Số thùng của một cỡ chỉ giảm trong hai trường hợp: khi gộp, và sau đó còn $\omega-1$ thùng; khi thùng cũ nhất hết hạn, và thùng đó có cỡ lớn nhất. Một cỡ lớn hơn chỉ xuất hiện qua một lần gộp như vậy, nên mọi cỡ nhỏ hơn cỡ lớn nhất có ít nhất $\omega-1$ thùng.

Truy vấn cộng đủ thùng biên $b^*$ khi nó có cỡ 1 và cộng một nửa khi cỡ lớn hơn. Khi $b^*$ có cỡ $2^\mu\ge2$, nó góp sai số tối đa $2^{\mu-1}$; các thùng mới hơn có cỡ $1,2,\ldots,2^{\mu-1}$, mỗi cỡ ít nhất $\omega-1$ thùng, nên chứa ít nhất $(\omega-1)(2^\mu-1)$ bit 1, cộng thêm ít nhất 1 bit 1 của $b^*$. Do đó sai số tương đối không vượt
$$
\frac{2^{\mu-1}}{(\omega-1)(2^\mu-1)+1}\le\frac1{\omega-1}.
$$
Nếu thùng biên cỡ 1 vẫn chỉ được cộng một nửa, sai số đạt $1/2$ với mọi $\omega$: hậu tố chỉ chứa bit 1 của thùng đó cho $y_k=1$, $\widehat y_k=1/2$. Bộ nhớ là $O(\omega\log^2N)$ bit.
:::

<!-- note-topic-id: lec-09-topic-08 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 09.1 (Số đỉnh lân cận trong mạng xã hội)
**Bài toán và dữ liệu.** Mức ảnh hưởng của người dùng $\mathrm E$ được đo bằng số đỉnh lân cận $\lvert\mathcal N(\mathrm E,\Delta)\rvert$, số người cách $\mathrm E$ không quá $\Delta$ bước (Ullman 2017, *Mining Data Streams* phần 2, trang chiếu 32–38). Đồ thị bảy đỉnh có các cạnh $\mathrm A$–$\mathrm B$, $\mathrm A$–$\mathrm C$, $\mathrm B$–$\mathrm C$, $\mathrm B$–$\mathrm D$, $\mathrm D$–$\mathrm E$, $\mathrm D$–$\mathrm F$, $\mathrm D$–$\mathrm G$, $\mathrm E$–$\mathrm F$, $\mathrm F$–$\mathrm G$. Lân cận của $\mathrm E$ là $\{\mathrm E\}$, $\{\mathrm D,\mathrm E,\mathrm F\}$, $\{\mathrm B,\mathrm D,\mathrm E,\mathrm F,\mathrm G\}$ và cả bảy đỉnh khi $\Delta=0,1,2,3$, tức $1,3,5,7$ đỉnh. Trên đồ thị hàng tỷ đỉnh, giữ và hợp các tập lân cận tốn bộ nhớ tỷ lệ với số đỉnh của chúng.

**Mô hình và giả thiết.** Số đỉnh lân cận là $F_0$ của tập đỉnh trong lân cận. Viết $u'\sim u$ khi $u'$ kề $u$. Vì $\mathcal N(u,\Delta)=\{u\}\cup\bigcup_{u'\sim u}\mathcal N(u',\Delta-1)$ và trạng thái Flajolet–Martin của một hợp là cực đại các trạng thái (Mệnh đề 09.10), độ dài đuôi lớn nhất thỏa
$$
\begin{aligned}R(u,\Delta)&=\max\bigl(\rho(h(u)),\\&\qquad M(u,\Delta)\bigr),\end{aligned}
$$
với $M(u,\Delta)=\max_{u'\sim u}R(u',\Delta-1)$, và ước lượng là $2^{R(\mathrm E,\Delta)}$. Mọi đỉnh dùng cùng một hàm $h$ tất định; xác suất của Định lý 09.11 lấy theo phép chọn $h$ trước khi chạy.

**Áp dụng và chi phí.** Với giá trị băm 5 bit $00110$, $00111$, $01000$, $01001$, $01010$, $01011$, $01100$ của $\mathrm A,\ldots,\mathrm G$, độ dài đuôi là $\mathrm A:1$, $\mathrm B:0$, $\mathrm C:3$, $\mathrm D:0$, $\mathrm E:1$, $\mathrm F:0$, $\mathrm G:2$. Truy hồi cho $R(\mathrm E,\Delta)=1,1,2,3$, ước lượng $2,2,4,8$ so với số đỉnh thật $1,3,5,7$. Mỗi mức $\Delta$ là một lượt qua mọi cạnh, mỗi cạnh một phép max cho mỗi hàm băm; mỗi đỉnh giữ $2q$ số nhỏ cho hai mức liên tiếp, mỗi số $\lceil\log_2(L+2)\rceil$ bit (Thuật toán 09.9).

**Giới hạn.** Một hàm băm cho số đỉnh đúng bậc độ lớn nhưng lệch tới 2 lần ở dữ liệu này; gộp $q$ hàm bằng Thuật toán 09.14 giảm sai lệch.
:::

::: application Tình huống 09.2 (Biến AMS khi vị trí chỉ được chọn một lần)
**Bài toán và dữ liệu.** Để khỏi rút số ngẫu nhiên cho mọi phần tử, một hệ thống ước lượng $F_2$ bằng các biến AMS có vị trí chọn đều trong $r_0$ phần tử đầu rồi giữ mãi. Dòng là dòng của Ví dụ 09.1, $r_0=5$, truy vấn tại $r=15$, $F_2=59$.

**Mô hình và giả thiết.** Định lý 09.19 cần vị trí đều trên $\{1,\ldots,r\}$ tại thời điểm hỏi; ở đây vị trí đều trên $\{1,\ldots,5\}$, nên giả thiết bị vi phạm.

**Áp dụng và chi phí.** Năm vị trí đầu mang $\mathrm a,\mathrm b,\mathrm c,\mathrm b,\mathrm d$, với số lần xuất hiện từ vị trí đó tới cuối dòng là $v_1,\ldots,v_5=5,4,3,3,3$. Kỳ vọng của một biến là
$$
\begin{aligned}\mathbb E[X]&=\frac15\sum_{i=1}^{5}15\,(2v_i-1)\\&=3\,(9+7+5+5+5)\\&=93,\end{aligned}
$$
lớn hơn $F_2=59$ khoảng $58\%$. Cách giữ vị trí bằng hồ chứa của Nhận xét 09.21 sửa điều này với thêm một lần rút ngẫu nhiên và nhiều nhất một lần ghi cho mỗi phần tử, và trung bình các biến của nó có kỳ vọng đúng $F_2$ ở mọi $r\ge s$.

**Giới hạn.** Lấy trung bình nhiều biến chọn trong $r_0$ vị trí đầu không sửa được độ lệch, vì mọi biến có cùng kỳ vọng 93.
:::

<!-- note-topic-id: lec-09-topic-09 -->
## Tóm tắt chương

- Đếm chính xác $F_0$ cần $\lvert\mathcal U\rvert$ bit ở trường hợp xấu nhất (Mệnh đề 09.5), và đếm chính xác bit 1 trong cửa sổ cần $N$ bit (Mệnh đề 09.29).
- Flajolet–Martin giữ độ dài đuôi lớn nhất $R$ trong $\lceil\log_2(L+2)\rceil$ bit, gộp hai dòng bằng phép lấy cực đại (Mệnh đề 09.10), và $\Pr[2^R\ge\lambda d]\le1/\lambda$, $\Pr[2^R\le d/\lambda]\le e^{-\lambda/2}$ (Định lý 09.11).
- Khi $d=1$, $\mathbb E[2^R]=L/2+1$ (Mệnh đề 09.13), nên các ước lượng được gộp bằng trung bình trong nhóm rồi trung vị; trung vị của $q$ ước lượng độc lập, mỗi ước lượng lệch với xác suất không quá $\eta<1/4$, lệch với xác suất không quá $(4\eta)^{q/2}$ (Hệ quả 09.16).
- Biến AMS $X=r(2v_I-1)$ có $\mathbb E[X]=F_2$ (Định lý 09.19), và $X_p=r\bigl(v_I^{\,p}-(v_I-1)^p\bigr)$ có $\mathbb E[X_p]=F_p$ (Hệ quả 09.20).
- Count-Min trả $\widehat f_u=\min_jA_j[h_j(u)]\ge f_u$, và với $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$, $\Pr[\widehat f_u\ge f_u+\varepsilon r/\kappa]\le\delta$ (Định lý 09.27).
- DGIM giữ nhiều nhất $2(\lfloor\log_2N\rfloor+1)$ thùng, tức $O(\log^2N)$ bit (Mệnh đề 09.33), và trả $\widehat y_k=T+\lvert b^*\rvert/2$ với $\tfrac12y_k\le\widehat y_k\le\tfrac32y_k$ (Định lý 09.34); tính khấu hao, mỗi bit 1 gây nhiều nhất một lượt gộp.
- Cửa sổ suy giảm mũ cập nhật $D_r=(1-c)D_{r-1}+x_r$ (Mệnh đề 09.37); thuật toán phần tử phổ biến giữ ít hơn $1/(c\theta)$ điểm (Định lý 09.39).

| Thuật toán | Đại lượng và đầu vào | Bảo đảm | Bộ nhớ và thời gian mỗi phần tử |
|---|---|---|---|
| Flajolet–Martin gộp (Thuật toán 09.9, 09.14) | $F_0$ trên toàn dòng | xác suất, hai phía, theo phép chọn hàm băm (Định lý 09.11, Hệ quả 09.16) | $q\lceil\log_2(L+2)\rceil$ bit; $q$ phép băm |
| Biến AMS (Thuật toán 09.18, Nhận xét 09.21) | $F_2$, $F_p$ trên toàn dòng | kỳ vọng đúng (Định lý 09.19, Hệ quả 09.20) | $s$ cặp (phần tử, bộ đếm); $O(s)$ phép so |
| Count-Min (Thuật toán 09.24) | $f_u$ trên dòng chỉ cộng | không bao giờ thấp; thừa quá $\varepsilon r/\kappa$ với xác suất $\le\delta$ (Định lý 09.27) | $mt$ bộ đếm; $t$ phép băm và cộng |
| DGIM (Thuật toán 09.31) | $y_k$, $k\le N$, trên một dòng bit | tất định, sai số tương đối $\le50\%$ (Định lý 09.34) | $O(\log^2N)$ bit; khấu hao $O(1)$ lượt gộp |
| Phần tử phổ biến (Thuật toán 09.38) | $D_r(u)$ trên cửa sổ suy giảm | tất định, $\widehat D_r(u)\le D_r(u)$, ít hơn $1/(c\theta)$ điểm (Định lý 09.39) | ít hơn $1/(c\theta)$ cặp; thời gian tỷ lệ với số điểm |

**Câu hỏi ôn cuối chương.**

1. Flajolet–Martin với một hàm băm, $L=64$, chạy trên dòng có $d=10^6$ phần tử phân biệt. Với $\lambda=16$, chặn xác suất $2^R$ lệch quá 16 lần về mỗi phía.
2. Một trang web cần (a) số địa chỉ IP phân biệt trong tháng, (b) số lần một địa chỉ cho trước gửi yêu cầu, (c) số yêu cầu của một địa chỉ trong $10^9$ yêu cầu gần nhất. Chọn thuật toán cho mỗi yêu cầu.

::: solution Lời giải câu hỏi ôn cuối chương
1. Giả thiết $d\le2^L$ thỏa vì $10^6<2^{64}$. Theo Định lý 09.11, $\Pr[2^R\ge16d]\le1/16=0{,}0625$ và $\Pr[2^R\le d/16]\le e^{-8}\approx0{,}000\,34$; $2^R$ nằm trong $(d/16,16d)$ với xác suất ít nhất $0{,}937$.
2. (a) $F_0$: Flajolet–Martin gộp. (b) $f_u$ trên toàn dòng: Count-Min. (c) Số bit 1 trong cửa sổ của dòng bit "yêu cầu là của địa chỉ này": DGIM.
:::

<!-- note-topic-id: lec-09-topic-10 -->
## Bài tập củng cố

Bài tập 09.7–09.21 nằm trong [tệp bài tập Bài 09](material-viewer.html?doc=materials/lec-09/exercises.md&deck=lecture-09-dong-du-lieu-dem-momen-va-cua-so.html), cùng gợi ý và lời giải.

<!-- note-topic-id: lec-09-topic-11 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, Chương 4. Sách và trang chiếu tại [http://www.mmds.org](http://www.mmds.org); phần lớn sườn, ví dụ và bài tập của chương dựa trên nguồn này.
  - §4.4.1–4.4.4 (Flajolet–Martin, gộp ước lượng): Mục 2, 3.1.
  - §4.5.1–4.5.5 (mômen, biến AMS, dòng vô hạn; Ví dụ 4.6–4.9): Mục 1, 3.2.
  - §4.6.1–4.6.5 (DGIM; Hình 4.2, 4.3, Ví dụ 4.10–4.13): Mục 4. §4.6.6: Đọc thêm.
  - §4.7 (cửa sổ suy giảm mũ, phần tử phổ biến): Mục 5.
  - Bài 4.4.1, 4.4.2, 4.5.1–4.5.4, 4.5.6, 4.6.1–4.6.3: xem tệp bài tập.
- Ullman, J. D. (2017). Stanford CS246, *Mining Data Streams* phần 1 (bài toán URL với $N=10^9$, cận 50%): Mục 1.3, 4, 5; phần 2 (Flajolet–Martin, biến AMS, số đỉnh lân cận trong đồ thị): Mục 2, 3, Tình huống 09.1.
- Musco, C. (2021). UMass CS514, bài 8 (mẹo trung vị, phác thảo gộp được): Mục 3.1; bài 10 (Count-Min Sketch, trang chiếu 8–19): Mục 3.3.
- Blum, A., Hopcroft, J. và Kannan, R., *Foundations of Data Science*, bản ngày 04/01/2018. §6.2.1, tr. 183–185 (cận dưới cho đếm chính xác; họ băm độc lập từng cặp, mạnh hơn Định nghĩa 09.22): Mệnh đề 09.5, Định nghĩa 09.22; §6.2.4 ước lượng $F_2$ bằng tổng có dấu $\pm1$, một cách khác của cùng bài báo Alon–Matias–Szegedy; Bài 6.1, 6.6, 6.7: xem tệp bài tập.
- Flajolet, P. và Martin, G. N. (1985). Probabilistic counting algorithms for data base applications. *Journal of Computer and System Sciences* 31(2), 182–209. Bản gốc dùng một bảng bit và hệ số hiệu chỉnh; ước lượng $2^R$ của Mục 2 là bản đơn giản của MMDS.
- Flajolet, P., Fusy, É., Gandouet, O. và Meunier, F. (2007). HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm. *Proceedings of AofA 2007*, 137–156. Heule, S., Nunkesser, M. và Hall, A. (2013). HyperLogLog in practice: algorithmic engineering of a state of the art cardinality estimation algorithm. *Proceedings of EDBT 2013*, 683–692: Nhận xét 09.12.
- Cormode, G. và Muthukrishnan, S. (2005). An improved data stream summary: the count-min sketch and its applications. *Journal of Algorithms* 55(1), 58–75. Bài gốc chọn $m=\lceil e/\varepsilon\rceil$, $t=\lceil\ln(1/\delta)\rceil$, khác hằng số của Định lý 09.27 (theo Musco 2021).
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. §2.1 (bất biến vòng lặp): Định lý 09.32; Chương 16 (phân tích khấu hao): Mệnh đề 09.35.
- Tài liệu chính thức của các hệ thống (đọc ngày 2026-12-23):
  - Redis: [HyperLogLog](https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/); [Count-min sketch](https://redis.io/docs/latest/develop/data-types/probabilistic/count-min-sketch/).
  - Google BigQuery: [HyperLogLog++ functions](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/hll_functions).
  - Apache Spark SQL: [Aggregate functions](https://spark.apache.org/docs/latest/api/sql/agg-functions/).
  - Apache Flink: [Windows](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/operators/windows/).
  - Linux: [`kernel/sched/loadavg.c`](https://github.com/torvalds/linux/blob/master/kernel/sched/loadavg.c).

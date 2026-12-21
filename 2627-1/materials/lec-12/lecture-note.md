# Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

Trên đĩa từ, đọc một khối ở vị trí mới tốn khoảng $4{,}1$ ms. Câu hỏi trung tâm của chương: cấu trúc nào cho phép tìm các bản ghi thỏa một điều kiện trong một bảng 400 khối mà chỉ đọc vài khối? Chúng ta xây bốn đối tượng:

- một mô hình chi phí đếm số khối được đọc và số lần định vị;
- B+-Tree, một chỉ mục (index) có thứ tự cho tra cứu theo một giá trị và theo một khoảng giá trị;
- chỉ mục băm, tĩnh và mở rộng, cho tra cứu theo một giá trị;
- Bitmap Index (chỉ mục bitmap) cho điều kiện trên thuộc tính ít giá trị, và chỉ mục đảo cho truy vấn theo từ khóa.

[Bộ trang chiếu Bài 12](lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html) trình bày cùng chủ đề; [tệp bài tập Bài 12](material-viewer.html?doc=materials/lec-12/exercises.md&deck=lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Tính thời gian đọc khối của quét tuyến tính và tìm nhị phân, tách số lần truyền khối và số lần định vị (Mục 1).
2. Tra cứu theo giá trị, theo khoảng và chèn trên B+-Tree; chứng minh cận chiều cao và đếm số nút phải đọc (Mục 2).
3. Tra cứu và chèn trên băm tĩnh và băm mở rộng; chứng minh bất biến của bảng địa chỉ thùng (Mục 3).
4. Trả lời truy vấn nhiều điều kiện bằng phép toán trên bitmap và truy vấn từ khóa bằng trộn danh sách đảo, kèm chi phí (Mục 4).
5. Chọn B+-Tree, chỉ mục băm, Bitmap Index hay chỉ mục đảo cho một loại truy vấn và nêu giả thiết làm lựa chọn đó hỏng (Mục 5).

<!-- note-topic-id: lec-12-topic-01 -->
## Kiến thức tiên quyết

Số hiệu `01.k` chỉ ghi chú Bài 01; tương tự với `05.k`, `08.k`, `10.k`. Ba mục ghi CTDL nhắc lại kiến thức của học phần Cấu trúc dữ liệu và giải thuật (CTDL).

- **Khối và lần truyền khối** (Định nghĩa 01.4, Nhận xét 01.6). Đĩa trao đổi dữ liệu với bộ nhớ chính theo từng khối; thời gian đọc ghi bằng số lần truyền khối nhân $t_T$ cộng số lần dịch chuyển đầu đọc nhân $t_S$; với đĩa từ và khối 4 KB, $t_T=0{,}1$ ms, $t_S=4$ ms.
- **Hàm băm và chỉ mục băm** (Định nghĩa 01.8). Hàm băm $h$ đưa mỗi giá trị khóa vào một thùng trong $\{0,\ldots,n_B-1\}$; chỉ mục băm đặt bản ghi khóa $v$ vào thùng $h(v)$.
- **Bảng băm dùng chuỗi** (CTDL). Băm đều (uniform hashing) $N_k$ khóa vào $n_B$ thùng thì số khóa kỳ vọng trong một thùng là $N_k/n_B$.
- **Tìm nhị phân** (CTDL). Trên đoạn $s$ phần tử, số lần so không quá $\lfloor\log_2s\rfloor+1=\lceil\log_2(s+1)\rceil$, số chữ số nhị phân của $s$.
- **Hàng đợi ưu tiên** (CTDL; Thuật toán 10.14). Trên đống nhị phân (binary heap) $q$ phần tử, lấy ra phần tử nhỏ nhất hay chèn tốn $O(\log q)$; vun đống tốn $O(q)$.
- **Phép toán trên từ máy** (Định nghĩa 08.3). Mỗi phép AND, OR, NOT từng bit trên một từ $w$ bit là một phép toán.
- **Bất biến vòng lặp** (chứng minh Mệnh đề 05.19). Bất biến vòng lặp (loop invariant) đúng trước lượt đầu, được giữ qua mỗi lượt và cho kết luận khi vòng lặp dừng.

**Câu hỏi ôn nhanh.**

1. Tính $\lfloor\log_2400\rfloor+1$.
2. Tính AND từng bit của hai từ 8 bit `10110010` và `01100110`.
3. Băm đều $10\,000$ khóa vào $480$ thùng dùng chuỗi. Tính hệ số tải.

::: solution Lời giải câu hỏi ôn nhanh
1. Vì $2^8=256\le400<512=2^9$ nên $\lfloor\log_2400\rfloor=8$ và kết quả là $9$.
2. Bit 1 chỉ ở vị trí 3 và 7 tính từ trái, nơi cả hai từ có bit 1: `00100010`.
3. Hệ số tải là $10\,000/480\approx20{,}8$ khóa mỗi thùng.
:::

## Bảng ký hiệu

Mỗi chữ trong bảng giữ một nghĩa trong cả chương; $i$, $j$ còn làm chỉ số chạy; $k$ làm chỉ số chạy ngoài Mục 4.3.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $r$; $A$ | quan hệ; thuộc tính dùng làm khóa tìm kiếm | |
| $n_r$ | số bản ghi của $r$ | số nguyên dương |
| $f_r$ | hệ số khối: số bản ghi trong một khối | số nguyên dương |
| $b_r$ | số khối chứa $r$; $b_r=\lceil n_r/f_r\rceil$ khi các khối đầy | số nguyên dương |
| $t_T$; $t_S$ | thời gian truyền một khối; thời gian định vị một khối | ms |
| $b$; $S$ | số lần truyền khối; số lần định vị trong một phép toán | số nguyên không âm |
| $v$ | giá trị cần tìm của khóa tìm kiếm | miền của $A$ |
| $m$ | số bản ghi thỏa truy vấn | số nguyên không âm |
| $n$ | số con trỏ tối đa của một nút B+-Tree | số nguyên, $n\ge3$ |
| $h_i$ | chiều cao B+-Tree: số nút trên đường từ gốc tới lá | số nguyên dương |
| $h$ | hàm băm | từ miền của $A$ vào tập số thùng |
| $n_B$; $c$ | số thùng; số thùng tràn nối sau một thùng | số nguyên dương; số nguyên không âm |
| $w$ | số bit của một từ máy | 32 hoặc 64 |
| $x_1,\ldots,x_q$; $q$ | các từ khóa của truy vấn; số từ khóa | chuỗi; số nguyên dương |
| $k$ (Mục 4.3) | số từ khóa ít nhất một tài liệu phải chứa | $1\le k\le q$ |

## 1. Mô hình chi phí I/O và phép chọn

Bài 01 tính thời gian đọc ghi bằng số lần truyền khối nhân $t_T=0{,}1$ ms cộng số lần định vị nhân $t_S=4$ ms (Định nghĩa 01.4, Nhận xét 01.6). Bảng đăng ký học `takes` của Bài 01 có $10\,000$ bản ghi nằm liền nhau trên $400$ khối; đọc cả bảng tốn $t_S+400\,t_T=4+40=44$ ms.

Giờ cao điểm có $100$ truy vấn mỗi giây, mỗi truy vấn tìm vài bản ghi. Nếu truy vấn nào cũng quét cả bảng, mỗi giây cần $100\cdot44=4\,400$ ms thời gian đĩa. Chúng ta cần cấu trúc chỉ ra khối chứa bản ghi cần tìm, cho bốn loại điều kiện truy vấn.

![Sơ đồ cấu trúc chương: ô trên cùng là mô hình chi phí đọc khối của Mục 1; bốn ô loại điều kiện truy vấn: một giá trị (Mục 2, Mục 3), một khoảng (Mục 2), nhiều điều kiện trên thuộc tính ít giá trị (Mục 4.1), từ khóa (Mục 4.2, 4.3); ô dưới cùng: chọn cấu trúc theo loại truy vấn (Mục 5).](img/lec-12/chapter-structure.svg)

Mỗi ô giữa của hình là một loại điều kiện, kèm một điều kiện mẫu và mục trả lời nó; điều kiện một giá trị có hai mục vì B+-Tree và chỉ mục băm cùng trả lời được.

<!-- note-topic-id: lec-12-topic-02 -->
### 1.1 Quan hệ, bản ghi và tệp trên khối

::: example Ví dụ 12.1 (Bảng giảng viên mười hai bản ghi)
Quan hệ `instructor` gồm 12 bản ghi, mỗi bản ghi có bốn thuộc tính: mã giảng viên `ID`, tên `name`, khoa `dept_name`, lương `salary`. Các bản ghi xếp theo `ID` tăng dần và được đánh số 1 tới 12 theo thứ tự đó.

| Số | `ID` | `name` | `dept_name` | `salary` |
|---:|---|---|---|---:|
| 1 | 10101 | Srinivasan | Comp. Sci. | 65 000 |
| 2 | 12121 | Wu | Finance | 90 000 |
| 3 | 15151 | Mozart | Music | 40 000 |
| 4 | 22222 | Einstein | Physics | 95 000 |
| 5 | 32343 | El Said | History | 60 000 |
| 6 | 33456 | Gold | Physics | 87 000 |
| 7 | 45565 | Katz | Comp. Sci. | 75 000 |
| 8 | 58583 | Califieri | History | 62 000 |
| 9 | 76543 | Singh | Finance | 80 000 |
| 10 | 76766 | Crick | Biology | 72 000 |
| 11 | 83821 | Brandt | Comp. Sci. | 92 000 |
| 12 | 98345 | Kim | Elec. Eng. | 80 000 |

(Silberschatz và cộng sự 2019, Hình 14.1, tr. 625.)
:::

::: definition Định nghĩa 12.1 (Quan hệ, bản ghi, thuộc tính, khóa)
- Một **quan hệ** (relation) $r$ là một tập hữu hạn các **bản ghi** (record, tuple) có cùng danh sách **thuộc tính** (attribute).
- Một **khóa chính** (primary key) của $r$ là một thuộc tính hay một tập thuộc tính mà hai bản ghi khác nhau của $r$ luôn có giá trị khác nhau.
- Một **khóa tìm kiếm** (search key) $A$ là thuộc tính hay tập thuộc tính dùng để tra cứu bản ghi; nhiều bản ghi có thể chung một giá trị khóa tìm kiếm.
:::

Trong Ví dụ 12.1, `ID` là khóa chính vì 12 mã đôi một khác nhau. `dept_name` dùng được làm khóa tìm kiếm nhưng không là khóa chính: ba bản ghi 1, 7, 11 cùng giá trị Comp. Sci.

::: definition Định nghĩa 12.2 (Tệp trên khối)
- Quan hệ $r$ có $n_r$ bản ghi được lưu trong một **tệp** (file) gồm các khối; **hệ số khối** (blocking factor) $f_r$ là số bản ghi trong một khối, nên tệp chiếm $b_r=\lceil n_r/f_r\rceil$ khối khi mọi khối trừ khối cuối đều đầy.
- Một **tệp không thứ tự** (heap file) đặt bản ghi vào bất kỳ khối nào còn chỗ.
- Một **tệp tuần tự** (sequential file) theo khóa tìm kiếm $A$ xếp các bản ghi theo $A$ tăng dần, trong mỗi khối và từ khối này sang khối kế tiếp.
- Một **con trỏ bản ghi** (record identifier) là cặp (số khối, vị trí trong khối); từ con trỏ, đọc đúng một khối là lấy được bản ghi.
:::

::: example Ví dụ 12.2 (Số khối của hai quan hệ)
**Bảng giảng viên.** Giả sử mỗi khối chứa 3 bản ghi, $f_r=3$. Với $n_r=12$, $b_r=\lceil12/3\rceil=4$. Tệp tuần tự theo `ID` gồm bốn khối:

- khối 1: 10101, 12121, 15151;
- khối 2: 22222, 32343, 33456;
- khối 3: 45565, 58583, 76543;
- khối 4: 76766, 83821, 98345.

**Bảng đăng ký học.** `takes`(`ID`, `course_id`, `sec_id`, `semester`, `year`, `grade`) ghi mỗi lần đăng ký của sinh viên (Silberschatz và cộng sự 2019, Hình 2.8, tr. 45). Khóa chính là (`ID`, `course_id`, `sec_id`, `semester`, `year`); một `ID` khớp mọi bản ghi đăng ký của một sinh viên. Bảng có $n_r=10\,000$ và $f_r=25$, nên $b_r=10\,000/25=400$ khối.
:::

<!-- note-topic-id: lec-12-topic-03 -->
### 1.2 Thời gian đọc khối tuần tự và ngẫu nhiên

Sau một lần định vị, các khối liền kề đi qua đầu đọc mà không cần định vị nữa; vì vậy đọc 400 khối liền nhau và 400 khối rải rác tốn thời gian khác nhau nhiều lần.

::: definition Định nghĩa 12.3 (Mô hình chi phí I/O)
Một phép toán trên đĩa truyền $b$ khối và định vị $S$ lần. **Thời gian I/O** của phép toán là
$$
b\,t_T+S\,t_S,
$$
trong đó $t_T$ là thời gian truyền một khối và $t_S$ là **thời gian định vị một khối** (block-access time), gồm thời gian dịch chuyển đầu đọc (seek) và độ trễ quay (rotational latency). Mô hình bỏ qua thời gian tính toán của bộ xử lý và thời gian ghi kết quả ra đĩa. Đọc $b$ khối liền nhau tốn một lần định vị; đọc $b$ khối rải rác tốn $b$ lần định vị.
:::

Đây là công thức thời gian của Nhận xét 01.6; điểm mới là $t_S$ gộp cả độ trễ quay, nên $S$ đếm mọi lần nhảy tới một vị trí mới.

::: example Ví dụ 12.3 (400 khối liền nhau và 400 khối rải rác)
**Dữ kiện.** Đĩa từ có $t_S=4$ ms, $t_T=0{,}1$ ms; đọc $b=400$ khối.

**Đọc tuần tự.** Một lần định vị rồi truyền liên tiếp: $t_S+400\,t_T=4+400\cdot0{,}1=44$ ms.

**Đọc ngẫu nhiên.** Định vị riêng cho từng khối: $400(t_S+t_T)=400\cdot4{,}1=1\,640$ ms.

**Diễn giải.** Chậm hơn $1\,640/44\approx37$ lần.
:::

![Hai thanh thời gian cùng tỷ lệ cho 400 khối: đọc tuần tự 44 ms với một lần định vị; đọc ngẫu nhiên 1 640 ms với 400 lần định vị.](img/lec-12/io-seq-random.svg)

Phần tô đậm của mỗi thanh là số hạng $S\,t_S$, với $S=1$ và $S=400$; phần nhạt $b\,t_T=40$ ms giống nhau.

::: remark Nhận xét 12.4 (Trong thực hành: khối đã có trong bộ đệm)
**Bộ đệm** (buffer) là vùng bộ nhớ chứa các khối vừa đọc; khối đã nằm trong bộ đệm không tốn lần truyền hay lần định vị nào, nên các khối dùng ở mọi truy vấn, như nút gần gốc của một chỉ mục, chỉ đọc từ đĩa một lần. Mọi phép đếm của chương giả sử bộ đệm rỗng, trừ khi ghi rõ điều ngược lại.
:::

Trên đĩa từ, một lần đọc ngẫu nhiên tốn bằng $4{,}1/0{,}1=41$ lần truyền tuần tự, nên một phép chọn tốt phải giảm cả $b$ lẫn $S$.

<!-- note-topic-id: lec-12-topic-04 -->
### 1.3 Phép chọn bằng quét tuyến tính và tìm nhị phân

Một **phép chọn** (selection) trả mọi bản ghi của $r$ thỏa một điều kiện, ví dụ $\texttt{ID}=v$; trên tệp tuần tự, nó làm được mà không cần cấu trúc nào ngoài chính tệp.

::: example Ví dụ 12.4 (Tìm mã 76766 trên bốn khối)
**Dữ kiện.** Bốn khối của Ví dụ 12.2: [10101, 12121, 15151], [22222, 32343, 33456], [45565, 58583, 76543], [76766, 83821, 98345]; $t_S=4$ ms, $t_T=0{,}1$ ms; $v=76766$.

**Quét tuyến tính.** Đọc khối 1, 2, 3, 4 liền nhau và kiểm từng bản ghi; bản ghi đầu của khối 4 có mã 76766, nên dừng sau khối 4. Một lần định vị và 4 lần truyền: $t_S+4\,t_T=4+0{,}4=4{,}4$ ms.

**Tìm nhị phân.** Giữ đoạn khối $[lo,hi]$ có thể chứa $v$, bắt đầu từ $[1,4]$; mỗi vòng đọc khối giữa $\mathit{mid}=\lfloor(lo+hi)/2\rfloor$ và so $v$ với khóa nhỏ nhất $\underline K$, khóa lớn nhất $\overline K$ của khối đó:

| Vòng | $lo$ | $hi$ | $\mathit{mid}$ | $\underline K$, $\overline K$ | thu hẹp đoạn |
|---:|---:|---:|---:|---|---|
| 1 | 1 | 4 | 2 | 22222, 33456 | $\overline K<v$, đặt $lo\leftarrow3$ |
| 2 | 3 | 4 | 3 | 45565, 76543 | $\overline K<v$, đặt $lo\leftarrow4$ |
| 3 | 4 | 4 | 4 | 76766, 98345 | $\underline K\le v\le\overline K$: thấy trong khối 4 |

Mỗi vòng chỉ biết khối kế sau khi so $v$ với khối vừa đọc, nên mỗi khối tốn một lần định vị và một lần truyền: $3(t_S+t_T)=3\cdot4{,}1=12{,}3$ ms.

**Diễn giải.** Tìm nhị phân đọc ít khối hơn nhưng chậm gần gấp ba.
:::

![Bốn khối của bảng giảng viên. Quét tuyến tính: một lần định vị, đọc liền bốn khối, 4,4 ms. Tìm nhị phân: nhảy tới khối 2, 3, 4, 12,3 ms.](img/lec-12/instructor-blocks-search.svg)

Đường quét có một mũi tên định vị; đường tìm nhị phân có ba, ứng với ba hàng của bảng vết.

::: algorithm Thuật toán 12.5 (Quét tuyến tính)
**Đầu vào.** Tệp của $r$ gồm $b_r$ khối; điều kiện chọn $P$.

**Đầu ra.** Mọi bản ghi của $r$ thỏa $P$.

**Giả thiết.** Các khối $1,\ldots,b_r$ nằm liền nhau trên đĩa.

**Các bước.**

1. Định vị khối 1.
2. Với $k=1,\ldots,b_r$: đọc khối $k$; xuất mọi bản ghi của khối thỏa $P$.
3. Nếu $P$ là $A=v$ với $A$ là khóa chính và bản ghi đã được xuất, dừng sớm.

**Dừng.** Sau khối $b_r$, hoặc sớm hơn ở bước 3.

**Chi phí.** Trường hợp xấu nhất.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 1, định vị | 1 | $t_S$ | $t_S$ |
| 2, đọc khối | $b_r$ | $t_T$ | $b_r\,t_T$ |
:::

::: algorithm Thuật toán 12.6 (Tìm nhị phân trên khối)
**Đầu vào.** Tệp tuần tự theo $A$ gồm $b_r$ khối; giá trị $v$.

**Đầu ra.** Bản ghi có $A=v$, hoặc thông báo không có.

**Giả thiết.** Tệp tuần tự theo $A$ (Định nghĩa 12.2): mọi bản ghi nằm trong dãy khối xếp theo $A$; $A$ là khóa chính.

**Các bước.**

1. Đặt $lo\leftarrow1$, $hi\leftarrow b_r$.
2. Trong khi $lo\le hi$:
   1. *Đọc khối giữa:* đặt $\mathit{mid}\leftarrow\lfloor(lo+hi)/2\rfloor$, định vị và đọc khối $\mathit{mid}$.
   2. *So với khoảng khóa của khối:* gọi $\underline K$, $\overline K$ là khóa nhỏ nhất và lớn nhất của khối $\mathit{mid}$. Nếu $\underline K\le v\le\overline K$, tìm $v$ trong khối, trả bản ghi nếu thấy, nếu không thì trả "không có"; dừng.
   3. *Thu hẹp đoạn:* nếu $v<\underline K$, đặt $hi\leftarrow\mathit{mid}-1$; nếu $v>\overline K$, đặt $lo\leftarrow\mathit{mid}+1$.
3. Trả "không có".

**Dừng.** Mỗi vòng hoặc dừng ở bước 2.2, hoặc làm đoạn $[lo,hi]$ ngắn đi ít nhất một khối.

**Trường hợp biên.** $v$ lớn hơn khóa lớn nhất của một khối và nhỏ hơn khóa nhỏ nhất của khối kế tiếp: bước *thu hẹp đoạn* làm đoạn rỗng, và bước 3 trả "không có".

**Chi phí.** Trường hợp xấu nhất; $R(b_r)$ là số vòng.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 2.1, đọc khối giữa | $R(b_r)\le\lfloor\log_2b_r\rfloor+1$ | $t_S+t_T$ | $R(b_r)(t_S+t_T)$ |
| 2.2–2.3, so và thu hẹp | $R(b_r)$ | trong bộ nhớ | 0 |
:::

::: proposition Mệnh đề 12.7 (Tính đúng và chi phí của hai phép chọn)
**Giả thiết.** Mô hình chi phí của Định nghĩa 12.3; bộ đệm ban đầu rỗng. Ở (b), thêm giả thiết của Thuật toán 12.6.

**Kết luận.**

- (a) Quét tuyến tính trả đúng các bản ghi thỏa $P$ và tốn $t_S+b_r\,t_T$.
- (b) Tìm nhị phân trả đúng bản ghi có $A=v$ hoặc báo đúng là không có, và đọc nhiều nhất $\lfloor\log_2b_r\rfloor+1=\lceil\log_2(b_r+1)\rceil$ khối, mỗi khối $t_S+t_T$.
:::

::: proof
**Quét.** Thuật toán 12.5 kiểm mọi bản ghi, và dừng sớm chỉ khi khóa chính đã khớp, nên trả đúng; nó định vị một lần rồi đọc liền $b_r$ khối.

**Tìm nhị phân: bất biến.** Nếu $v$ có trong tệp thì $v$ nằm ở một khối có số thứ tự thuộc $[lo,hi]$.

- Khởi tạo: $[lo,hi]=[1,b_r]$ chứa mọi khối.
- Duy trì: bước *thu hẹp đoạn* với $v<\underline K$ bỏ các khối từ $\mathit{mid}$ trở đi; mọi khóa ở đó không nhỏ hơn $\underline K>v$ vì tệp xếp tăng dần. Trường hợp $v>\overline K$ đối xứng.
- Kết thúc: khi $\underline K\le v\le\overline K$, các khối khác chỉ chứa khóa nhỏ hơn $\underline K$ hoặc lớn hơn $\overline K$, vì $A$ là khóa và tệp xếp tăng dần; nên $v$, nếu có, nằm trong khối $\mathit{mid}$. Khi $lo>hi$, đoạn rỗng, nên theo bất biến $v$ không có trong tệp.

**Tìm nhị phân: số lần đọc.** Mỗi vòng đọc khối giữa, bỏ khối đó và giữ một phía của nó, đúng như tìm nhị phân trên đoạn $b_r$ phần tử; theo kiến thức tiên quyết, số vòng không quá $\lfloor\log_2b_r\rfloor+1=\lceil\log_2(b_r+1)\rceil$. Mỗi vòng đọc một khối ở vị trí mới, tốn $t_S+t_T$. $\square$
:::

Ví dụ 12.4 đạt đúng cận của (b): $\lfloor\log_24\rfloor+1=3$ lần đọc.

::: example Ví dụ 12.5 (Hai phép chọn trên bảng đăng ký học)
**Dữ kiện.** `takes` là tệp tuần tự theo khóa chính, $b_r=400$; $t_S=4$ ms, $t_T=0{,}1$ ms.

**Quét, xấu nhất.** $t_S+400\,t_T=4+40=44$ ms.

**Tìm nhị phân, xấu nhất.** Tính số khối phải đọc theo Mệnh đề 12.7(b), thời gian, và hiệu thời gian so với quét.
:::

::: solution Lời giải bước tìm nhị phân
Số khối là $\lceil\log_2401\rceil=9$, vì $2^8=256<401\le512=2^9$; thời gian $9\cdot4{,}1=36{,}9$ ms. Tìm nhị phân nhanh hơn quét $44-36{,}9=7{,}1$ ms.
:::

::: remark Nhận xét 12.8 (Hai giới hạn của tìm nhị phân)
Chèn (32222, Verdi, Music, 48 000) vào tệp của Ví dụ 12.2 (Hình 13.8 trong Silberschatz và cộng sự 2019, tr. 599): khối 2 đã đủ 3 bản ghi, nên bản ghi vào một **khối tràn** (overflow block) ở cuối tệp. Tìm $v=32222$: khối 2 có $\underline K=22222\le v\le\overline K=33456$, Thuật toán 12.6 không thấy trong khối 2 và trả "không có", dù bản ghi tồn tại. Tìm theo khoa trên tệp xếp theo `ID` cũng không dùng được tìm nhị phân.
:::

::: exercise Bài tập 12.1 (Tệp lớn trên các khối liên tiếp; Silberschatz và cộng sự 2019, Chương 12, Practice Exercises, bài 12.7, tr. 583)
Lưu mọi khối của một tệp lớn trên các khối đĩa liên tiếp làm số lần định vị khi đọc tuần tự tệp đó nhỏ nhất.

- (a) Giải thích vì sao cách lưu này không thực tế.
- (b) Nêu cách hệ điều hành làm thay để giảm số lần định vị khi đọc tuần tự.
:::

::: hint
Xét điều xảy ra khi tệp lớn lên sau khi đã được cấp chỗ, trên một đĩa đã chứa nhiều tệp khác.
:::

::: solution
**Câu (a).** Khi tạo tệp, hệ thống chưa biết kích thước cuối cùng của nó. Cấp sẵn một vùng lớn thì lãng phí chỗ; cấp vừa đủ thì khi tệp lớn lên, các khối kế tiếp có thể đã thuộc tệp khác, và muốn giữ tính liên tiếp phải chép cả tệp sang vùng mới, tốn $2b_r$ lần truyền khối.

**Câu (b).** Hệ điều hành cấp chỗ theo từng **dải** (extent) gồm nhiều khối liên tiếp. Với dải dài $e$ khối, đọc tuần tự tệp $b_r$ khối tốn khoảng $\lceil b_r/e\rceil$ lần định vị thay cho $b_r$ lần.

**Kiểm tra lại.** Với $b_r=400$ và $e=100$: $4$ lần định vị, $4\cdot4+400\cdot0{,}1=56$ ms, so với $44$ ms khi cả tệp liền nhau.
:::

**Câu hỏi tự kiểm tra.**

1. Bước *thu hẹp đoạn* của Thuật toán 12.6 đặt $lo\leftarrow\mathit{mid}+1$. Thay bằng $lo\leftarrow\mathit{mid}$, chạy lại Ví dụ 12.4 với $v=76766$ từ đoạn $[3,4]$, và chỉ ra phần nào của Thuật toán 12.6 hay của chứng minh Mệnh đề 12.7 không còn đúng.
2. Với $t_S=4$ ms và $t_T=0{,}1$ ms, tìm số khối nhỏ nhất $b_r$ để tìm nhị phân trong trường hợp xấu nhất nhanh hơn quét cả tệp.

::: solution Lời giải câu hỏi tự kiểm tra
1. Đoạn $[3,4]$ cho $\mathit{mid}=\lfloor7/2\rfloor=3$; khối 3 có $\overline K=76543<v$, nên $lo\leftarrow3$ và đoạn vẫn là $[3,4]$. Vòng lặp đọc lại khối 3 mãi. Mục **Dừng** hỏng, vì đoạn không ngắn đi; cận số lần đọc cũng hỏng, vì phía được giữ chứa cả khối vừa đọc.
2. Với $256\le b_r\le511$, tìm nhị phân tốn $9\cdot4{,}1=36{,}9$ ms, quét tốn $4+0{,}1\,b_r>36{,}9$ khi $b_r\ge330$. Với $2^{k-1}\le b_r<2^k$, $k\le8$, quét tốn không quá $4+0{,}1(2^k-1)\le4{,}1k$, nên không chậm hơn tìm nhị phân. Vậy $b_r=330$.
:::

## 2. Chỉ mục có thứ tự và B+-Tree

Trên bảng đăng ký học, tìm nhị phân đọc 9 khối ở 9 vị trí khác nhau, $36{,}9$ ms. Một bảng 400 dòng "khóa đầu của khối $k$ → $k$", 100 dòng mỗi khối, chiếm 4 khối liền nhau: đọc nó tốn $4+4\cdot0{,}1=4{,}4$ ms, rồi đọc đúng một khối dữ liệu, $4{,}1$ ms, tổng $8{,}5$ ms.

<!-- note-topic-id: lec-12-topic-05 -->
### 2.1 Chỉ mục dày, chỉ mục thưa và chỉ mục nhiều mức

::: definition Định nghĩa 12.9 (Chỉ mục có thứ tự)
- Một **mục chỉ mục** (index entry) là cặp (giá trị khóa tìm kiếm, con trỏ), con trỏ trỏ tới một bản ghi hoặc một khối.
- Một **chỉ mục có thứ tự** (ordered index) trên khóa tìm kiếm $A$ là tệp các mục chỉ mục xếp theo giá trị khóa tăng dần.
- Chỉ mục là **chỉ mục phân cụm** (clustering index, còn gọi là chỉ mục chính, primary index) khi tệp dữ liệu là tệp tuần tự theo chính $A$; ngược lại là **chỉ mục không phân cụm** (nonclustering index, còn gọi là chỉ mục phụ, secondary index).
:::

Chỉ mục có thứ tự là một chỉ mục theo Định nghĩa 01.8; khác chỉ mục băm, các giá trị kề nhau nằm ở các mục kề nhau.

Chỉ mục chính không nhất thiết là chỉ mục trên khóa chính: nếu tệp giảng viên xếp theo `dept_name`, chỉ mục trên `dept_name` là chỉ mục phân cụm dù ba giảng viên cùng khoa Comp. Sci., còn chỉ mục trên `ID` là chỉ mục không phân cụm.

::: definition Định nghĩa 12.10 (Chỉ mục dày và chỉ mục thưa)
- **Chỉ mục dày** (dense index) có một mục cho mỗi giá trị khóa tìm kiếm xuất hiện trong tệp.
- **Chỉ mục thưa** (sparse index) chỉ có mục cho một số giá trị; trong chương này, mỗi khối dữ liệu một mục, gồm khóa của bản ghi đầu khối và số khối.
:::

::: example Ví dụ 12.6 (Hai chỉ mục trên mã giảng viên)
**Dữ kiện.** Tệp tuần tự theo `ID` của Ví dụ 12.2, bốn khối, $f_r=3$.

**Chỉ mục dày.** 12 mục, mỗi mã một mục trỏ tới bản ghi.

**Chỉ mục thưa.** 4 mục: (10101, 1), (22222, 2), (45565, 3), (76766, 4).

**Tìm 58583 bằng chỉ mục thưa.** Mục có khóa lớn nhất không vượt 58583 là (45565, 3); đọc khối 3 [45565, 58583, 76543] và thấy bản ghi. Ngoài chỉ mục, chỉ đọc một khối dữ liệu.
:::

![Chỉ mục dày 12 mục trỏ tới từng bản ghi và chỉ mục thưa 4 mục trỏ tới đầu từng khối của tệp xếp theo mã; đường tìm 58583 qua mục 45565 tới khối 3.](img/lec-12/dense-sparse-index.svg)

Đường tô đậm trên hình là bước chọn mục có khóa lớn nhất không vượt $v$.

Phép tra chỉ mục thưa tìm mục $(K,k)$ có $K$ lớn nhất thỏa $K\le v$, đọc khối $k$ và các khối sau, xuất các bản ghi có $A=v$ và dừng ở bản ghi đầu tiên có $A>v$. Khi tệp tuần tự theo $A$, mọi khối trước khối $k$ chỉ chứa khóa nhỏ hơn $K\le v$, nên không bản ghi nào bị bỏ sót; với chỉ mục trong bộ nhớ, phép tra tốn một lần định vị cộng một lần truyền cho mỗi khối dữ liệu đọc.

Bỏ giả thiết "tệp tuần tự theo $A$" thì phép tra hỏng. Chỉ mục thưa theo `name` trên tệp xếp theo `ID` của Ví dụ 12.2 gồm (Crick, 4), (Einstein, 2), (Katz, 3), (Srinivasan, 1). Tìm Mozart: mục chọn là (Katz, 3); khối 3 chứa Katz, Califieri, Singh, và Singh > Mozart nên phép tra dừng, trả rỗng, dù Mozart nằm ở khối 1.

::: remark Nhận xét 12.11 (Chỉ mục không phân cụm phải dày)
Vì phép tra thưa hỏng khi tệp không xếp theo khóa của chỉ mục, chỉ mục không phân cụm phải dày và mục trỏ tới từng bản ghi: theo `dept_name` trên tệp xếp theo `ID`, mục Comp. Sci. trỏ tới ba bản ghi ở khối 1, 3, 4.
:::

::: example Ví dụ 12.7 (Chỉ mục của một triệu bản ghi)
**Dữ kiện.** Tệp có $10^6$ bản ghi; một khối 4 KB chứa 100 mục chỉ mục (Silberschatz và cộng sự 2019, §14.2.2, tr. 628–630); $t_S=4$ ms, $t_T=0{,}1$ ms.

**Chỉ mục dày.** $10^6/100=10\,000$ khối chỉ mục.

**Tìm nhị phân trên chỉ mục.** $\lceil\log_2 10\,001\rceil=14$ lần đọc, $14\cdot4{,}1=57{,}4$ ms.

**Thêm mức.** Một chỉ mục thưa trên $10\,000$ khối chỉ mục có $10\,000$ mục, chiếm $100$ khối; một chỉ mục thưa nữa trên 100 khối đó có 100 mục, vừa 1 khối.

**Tra cứu.** Một khối mỗi mức: 3 lần đọc, $3\cdot4{,}1=12{,}3$ ms; cả hai số chưa tính khối dữ liệu.
:::

::: definition Định nghĩa 12.12 (Chỉ mục nhiều mức)
Một **chỉ mục nhiều mức** (multilevel index) gồm các mức $1,2,\ldots,\ell_{\max}$: mức 1 là chỉ mục trên tệp dữ liệu; mức $\ell+1$ là chỉ mục thưa trên các khối của mức $\ell$; mức $\ell_{\max}$ nằm trong một khối. Tra cứu đọc một khối ở mỗi mức, từ mức $\ell_{\max}$ xuống mức 1.
:::

![Bốn tầng rộng dần: 1 khối, 100 khối, 10 000 khối chỉ mục, một triệu bản ghi; đường tra cứu đi qua một khối ở mỗi tầng.](img/lec-12/multilevel-index.svg)

Mỗi tầng của hình là một mức; đường tra cứu đọc một khối mỗi tầng. Chỉ mục nhiều mức là cấu trúc tĩnh: sau nhiều lần chèn, các khối chỉ mục đầy và phải thêm khối tràn như ở Nhận xét 12.8.

<!-- note-topic-id: lec-12-topic-06 -->
### 2.2 Cấu trúc B+-Tree và cận chiều cao

Chúng ta cần một chỉ mục nhiều mức tự giữ cân bằng khi chèn. B+-Tree nới điều kiện "mỗi khối chỉ mục đầy" thành "mỗi nút đầy từ một nửa tới đầy hẳn": nút quá đầy chia đôi, và cây chỉ cao thêm khi gốc chia đôi, nên mọi lá ở cùng độ sâu.

::: definition Định nghĩa 12.13 (B+-Tree)
Cho số nguyên $n\ge3$ và khóa tìm kiếm $A$ có các giá trị đôi một khác nhau. Một **B+-Tree** bậc $n$ trên $A$ là một cây có gốc, mỗi nút nằm trong một khối, thỏa các điều kiện sau.

- **Lá.** Mỗi lá khác gốc chứa các khóa $K_1<\cdots<K_k$ với $\lceil(n-1)/2\rceil\le k\le n-1$; khóa $K_i$ đi kèm con trỏ tới bản ghi có $A=K_i$; con trỏ cuối $P_n$ trỏ tới lá kế tiếp theo thứ tự khóa.
- **Nút trong.** Một **nút trong** (nonleaf node) có $p$ con trỏ con $P_1,\ldots,P_p$ và $p-1$ khóa $K_1<\cdots<K_{p-1}$; nút trong khác gốc có $\lceil n/2\rceil\le p\le n$.
- **Gốc.** Gốc là lá thì có từ 0 tới $n-1$ khóa; gốc là nút trong thì có từ 2 tới $n$ con.
- **Cân bằng.** Mọi lá có cùng độ sâu. **Chiều cao** $h_i$ là số nút trên đường từ gốc tới một lá.
- **Tính chất khoảng.** Tại nút trong, mọi khóa trong cây con $P_1$ nhỏ hơn $K_1$; mọi khóa trong cây con $P_j$ với $2\le j\le p-1$ thỏa $K_{j-1}\le\text{khóa}<K_j$; mọi khóa trong cây con $P_p$ không nhỏ hơn $K_{p-1}$.

Gọi $N$ là tổng số khóa ở các lá; với khóa không trùng, $N=n_r$.
:::

::: example Ví dụ 12.8 (B+-Tree theo tên giảng viên, $n=4$)
**Dữ kiện.** Mười hai tên của Ví dụ 12.1, xếp theo thứ tự chữ cái từ Brandt tới Wu; $n=4$.

**Cây.** Gốc [Mozart]; hai nút trong [Einstein | Gold] và [Srinivasan]; năm lá [Brandt, Califieri, Crick], [Einstein, El Said], [Gold, Katz, Kim], [Mozart, Singh], [Srinivasan, Wu], nối nhau theo thứ tự đó (Silberschatz và cộng sự 2019, tr. 636, Hình 14.9).

**Kiểm từng điều kiện.**

- Lá: mỗi lá có 2 hoặc 3 khóa, trong khoảng $\lceil3/2\rceil=2$ tới $n-1=3$.
- Nút trong: [Einstein | Gold] có 3 con, [Srinivasan] có 2 con, trong khoảng $\lceil4/2\rceil=2$ tới 4.
- Gốc: 2 con.
- Cân bằng: mọi lá ở độ sâu 3, nên $h_i=3$.
- Tính chất khoảng: dưới [Einstein | Gold], lá đầu chỉ có tên nhỏ hơn Einstein, lá giữa có tên từ Einstein tới trước Gold, lá cuối có tên từ Gold trở đi; dưới gốc, cây con trái chứa tám tên nhỏ hơn Mozart, cây con phải chứa bốn tên từ Mozart trở đi.
:::

![B+-Tree ba mức theo tên, n bằng 4: gốc Mozart, hai nút trong, năm lá nối nhau theo thứ tự chữ cái; mỗi nút ghi số khóa hoặc số con.](img/lec-12/bplus-instructor.svg)

Nhãn nhỏ dưới mỗi nút là số khóa hay số con, đại lượng mà điều kiện độ đầy chặn.

Đổi chỗ hai con trỏ $P_2$ và $P_3$ của nút [Einstein | Gold] thì cây vẫn đúng độ đầy và cân bằng nhưng hỏng tính chất khoảng: cây con $P_2$ giờ chứa Gold, Katz, Kim, không nằm trong $[\text{Einstein},\text{Gold})$. Tìm Katz trên cây này: Katz nhỏ hơn Mozart nên đi xuống [Einstein | Gold]; Katz không nhỏ hơn Gold nên theo $P_3$, tới lá [Einstein, El Said], và báo không có Katz.

![Cây của Ví dụ 12.8 với hai con trỏ thứ hai và thứ ba của nút Einstein, Gold đổi chỗ; đường tìm Katz dừng sai ở lá Einstein, El Said.](img/lec-12/bplus-nonexample.svg)

Mũi tên đứt trên hình là đường tìm Katz. Khi đủ các điều kiện, chiều cao của cây tăng theo logarit cơ số $\lceil n/2\rceil$ của số khóa.

::: theorem Định lý 12.14 (Cận chiều cao của B+-Tree)
**Giả thiết.** B+-Tree bậc $n\ge4$ theo Định nghĩa 12.13, có $N\ge2$ khóa ở các lá.

**Kết luận.** $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$.
:::

::: proof
Chứng minh bằng đếm cận dưới số khóa theo chiều cao; ý chính là bất đẳng thức $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$ khi $n\ge4$. Đặt $\delta=\lceil n/2\rceil\ge2$.

**Cây một mức.** Nếu $h_i=1$, cả cây là một lá; vì $N\ge2$ và $\delta\ge2$, $\log_\delta N>0$ nên $\lceil\log_\delta N\rceil\ge1=h_i$.

**Số lá khi $h_i\ge2$.** Gốc có ít nhất 2 con; mỗi nút trong ở các mức $2,\ldots,h_i-1$ có ít nhất $\delta$ con. Vậy số nút ở mức $h_i$, tức số lá, ít nhất là $2\delta^{h_i-2}$.

**Số khóa.** Mỗi lá khác gốc có ít nhất $\lceil(n-1)/2\rceil$ khóa, nên
$$
\begin{aligned}
N&\ge2\delta^{h_i-2}\Bigl\lceil\frac{n-1}2\Bigr\rceil&&\text{[độ đầy của lá]}\\
&>\delta^{h_i-2}\cdot\delta=\delta^{h_i-1}.&&\text{[$2\lceil(n-1)/2\rceil\ge n-1>\tfrac{n+1}2\ge\delta$ khi $n\ge4$]}
\end{aligned}
$$

**Lấy logarit.** $\log_\delta N>h_i-1$, nên $\lceil\log_\delta N\rceil\ge h_i$. $\square$
:::

Giả thiết $n\ge4$ không bỏ được. Với $n=3$, cây có gốc 2 con, hai nút trong mỗi nút 2 con và bốn lá mỗi lá 1 khóa thỏa Định nghĩa 12.13: lá có từ $\lceil2/2\rceil=1$ tới 2 khóa, nút trong từ 2 tới 3 con. Cây đó có $N=4$ và $h_i=3>\lceil\log_24\rceil=2$. Ở bước "số khóa", $2\lceil(n-1)/2\rceil=2=\delta$, nên bất đẳng thức chặt không còn.

::: example Ví dụ 12.9 (Cận chiều cao bằng số)
Với $n=100$, $N=10^6$: $\lceil n/2\rceil=50$, $50^3=125\,000<10^6\le50^4=6\,250\,000$, nên $\lceil\log_{50}10^6\rceil=4$ và $h_i\le4$. Cây nhị phân cân bằng trên cùng số khóa cao 20 mức.
:::

<!-- note-topic-id: lec-12-topic-07 -->
### 2.3 Truy vấn điểm và truy vấn khoảng trên B+-Tree

Tìm người tên Katz là một **truy vấn điểm** (point query); tìm mọi tên từ El Said tới Kim là một **truy vấn khoảng** (range query), đi xuống như truy vấn điểm rồi sang phải dọc chuỗi lá.

::: example Ví dụ 12.10 (Tìm Katz)
**Dữ kiện.** Cây của Ví dụ 12.8: gốc [Mozart]; con trái của gốc là [Einstein | Gold], có lá thứ ba [Gold, Katz, Kim]; $v=$ Katz; $t_S=4$ ms, $t_T=0{,}1$ ms.

| Nút $C$ | So $v$ với các khóa của $C$ | Bước | Con trỏ chọn |
|---|---|---|---|
| [Mozart] | Katz < Mozart | chọn con | $P_1$ |
| [Einstein \| Gold] | Katz $\ge$ Gold | chọn con | $P_3$ |
| [Gold, Katz, Kim] | Katz $=K_2$ | tìm trong lá | con trỏ bản ghi của Katz |

**Chi phí.** 3 nút và 1 khối bản ghi, mỗi khối ở một vị trí riêng: $4\cdot4{,}1=16{,}4$ ms.
:::

::: algorithm Thuật toán 12.15 (Tìm một khóa)
**Đầu vào.** B+-Tree theo Định nghĩa 12.13; giá trị $v$.

**Đầu ra.** Con trỏ tới bản ghi có $A=v$, hoặc "không có".

**Giả thiết.** Cây có ít nhất một khóa.

**Các bước.**

1. Đặt $C\leftarrow$ gốc.
2. Trong khi $C$ là nút trong, *chọn con*: với các khóa $K_1<\cdots<K_{p-1}$ của $C$ và quy ước $K_0=-\infty$, $K_p=+\infty$, chọn $j$ duy nhất có $K_{j-1}\le v<K_j$ và đặt $C\leftarrow P_j$.
3. *Tìm trong lá:* nếu lá $C$ có khóa $K_i=v$, trả con trỏ đi kèm $K_i$; nếu không, trả "không có".

**Dừng.** Mỗi lần *chọn con* xuống một mức; sau $h_i-1$ lần, $C$ là lá.

**Chi phí.** Không nút nào có sẵn trong bộ đệm.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 2, chọn con | $h_i-1$ | $t_S+t_T$ | $(h_i-1)(t_S+t_T)$ |
| 3, tìm trong lá | 1 | $t_S+t_T$ | $t_S+t_T$ |
:::

Trong Ví dụ 12.10, hai dòng đầu là bước *chọn con*, dòng cuối là bước *tìm trong lá*.

::: example Ví dụ 12.11 (Tên từ El Said tới Kim)
**Dữ kiện.** Cây của Ví dụ 12.8 như ở Ví dụ 12.10, lá [Gold, Katz, Kim] nối sang lá [Mozart, Singh]; khoảng $[lb,ub]=[\text{El Said},\text{Kim}]$, hai đầu mút đều lấy.

**Tìm lá đầu.** Như Ví dụ 12.10 với $v=lb$: gốc [Mozart] → $P_1$; [Einstein | Gold], Einstein $\le$ El Said < Gold → $P_2$; tới lá [Einstein, El Said].

**Quét lá.** Bỏ Einstein vì nhỏ hơn $lb$; xuất El Said.

**Sang lá kế.** Lá [Gold, Katz, Kim]: xuất Gold, Katz, Kim. Lá [Mozart, Singh]: Mozart > Kim, dừng.

**Đếm.** 2 nút trong và 3 lá, tổng 5 nút; $m=4$ tên.
:::

![Cây của Ví dụ 12.8 với đường tìm lá đầu tới lá Einstein, El Said và ba lá được đi qua dọc chuỗi lá; bốn tên khớp được tô, Mozart đánh dấu dừng.](img/lec-12/bplus-find-range.svg)

Đường dọc trên hình là bước *tìm lá đầu*, các mũi tên ngang là bước *sang lá kế*.

::: algorithm Thuật toán 12.16 (Tìm khoảng)
**Đầu vào.** B+-Tree theo Định nghĩa 12.13; khoảng $[lb,ub]$ với $lb\le ub$.

**Đầu ra.** Các khóa $K$ trong cây với $lb\le K\le ub$, theo thứ tự tăng, kèm con trỏ bản ghi.

**Giả thiết.** Cây có ít nhất một khóa.

**Các bước.**

1. *Tìm lá đầu:* chạy bước 1–2 của Thuật toán 12.15 với $v=lb$, được lá $C$.
2. *Quét lá:* duyệt các khóa $K$ của $C$ theo thứ tự; bỏ $K<lb$; xuất $K$ khi $lb\le K\le ub$; nếu gặp $K>ub$, dừng.
3. *Sang lá kế:* nếu $C$ có lá kế tiếp, đặt $C\leftarrow$ lá đó, đọc nó và quay lại bước 2; nếu không, dừng.

**Dừng.** Chuỗi lá hữu hạn, mỗi lá đọc một lần.

**Chi phí.** $\lambda$ là số lá được đọc.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 1, tìm lá đầu | $h_i$ nút | $t_S+t_T$ | $h_i(t_S+t_T)$ |
| 3, sang lá kế | $\lambda-1$ lá | $t_S+t_T$ | $(\lambda-1)(t_S+t_T)$ |
:::

::: proposition Mệnh đề 12.17 (Tính đúng và chi phí tra cứu trên B+-Tree)
**Giả thiết.** B+-Tree bậc $n$ chiều cao $h_i$ theo Định nghĩa 12.13; không nút nào có sẵn trong bộ đệm; mỗi nút, mỗi khối bản ghi đọc với một lần định vị.

**Kết luận.**

- (a) Thuật toán 12.15 trả đúng bản ghi có $A=v$ hoặc báo đúng là không có; Thuật toán 12.16 xuất đúng mọi khóa trong $[lb,ub]$.
- (b) Truy vấn điểm đọc $h_i$ nút và 1 khối bản ghi, tốn $(h_i+1)(t_S+t_T)$.
- (c) Truy vấn khoảng có $m$ khóa khớp đọc nhiều nhất $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút. Để lấy bản ghi, chỉ mục phân cụm cần thêm $t_S+b\,t_T$ cho $b$ khối dữ liệu liền nhau; chỉ mục không phân cụm cần thêm tới $m(t_S+t_T)$.
:::

::: proof
**Tìm một khóa đúng.** Bất biến: nếu $v$ có trong cây thì $v$ nằm trong cây con gốc $C$. Bất biến đúng tại gốc; bước *chọn con* giữ nó, vì theo tính chất khoảng, mọi khóa ngoài cây con $P_j$ nhỏ hơn $K_{j-1}$ hoặc không nhỏ hơn $K_j$. Sau $h_i-1$ lần *chọn con*, $C$ là một lá, và bước *tìm trong lá* trả lời đúng.

**Tìm khoảng đúng.** Mọi khóa ở các lá đứng trước lá đầu $C$ nhỏ hơn $lb$ [tính chất khoảng]. Chuỗi lá đi theo khóa tăng, nên *quét lá* và *sang lá kế* gặp mọi khóa từ $lb$ trở đi theo thứ tự, và sau khóa đầu tiên lớn hơn $ub$ mọi khóa đều lớn hơn $ub$.

**Truy vấn điểm.** Một nút mỗi mức, rồi một khối bản ghi, mỗi lần $t_S+t_T$.

**Số lá của truy vấn khoảng.** Các lá được đọc liên tiếp trong chuỗi lá. Mọi lá trừ lá đầu và lá cuối chỉ chứa khóa khớp và có ít nhất $\lceil(n-1)/2\rceil$ khóa [độ đầy của lá], nên
$$
(\lambda-2)\Bigl\lceil\frac{n-1}2\Bigr\rceil\le m,\qquad\text{tức}\qquad \lambda\le\Bigl\lfloor m\Big/\Bigl\lceil\frac{n-1}2\Bigr\rceil\Bigr\rfloor+2.
$$
Cộng $h_i-1$ nút trong trên đường tìm lá đầu được số nút $\le h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$.

**Khối bản ghi.** Với chỉ mục phân cụm, các bản ghi khớp nằm liền nhau trong $b$ khối, đọc với một lần định vị. Với chỉ mục không phân cụm, mỗi bản ghi lấy qua một con trỏ là một lần đọc ngẫu nhiên, vì khối đọc trước đó không được giữ trong bộ đệm. $\square$
:::

Ví dụ 12.11 đọc 5 nút, dưới cận $3+\lfloor4/2\rfloor+1=6$.

::: remark Nhận xét 12.18 (Trong thực hành: nút trong nằm trong bộ đệm)
B+-Tree có $n=100$, cao 4 có không quá $1+100+100^2=10\,101$ nút trong, trong khi số lá có thể tới $100^3$. Khi bộ đệm (Nhận xét 12.4) giữ các nút trong, truy vấn điểm chỉ đọc lá và khối bản ghi.
:::

::: example Ví dụ 12.12 (Truy vấn điểm trên bảng đăng ký học)
**Dữ kiện.** `takes` ($n_r=10\,000$, $b_r=400$) có B+-Tree phân cụm trên khóa chính, bậc $n=20$; truy vấn khớp một bản ghi; $t_S=4$ ms, $t_T=0{,}1$ ms.

**Chiều cao.** Định lý 12.14 với $\lceil n/2\rceil=10$: $h_i\le\lceil\log_{10}10\,000\rceil=4$; ta dùng $h_i=4$ (Silberschatz và cộng sự 2019, §15.5.3, tr. 708).

**Không có bộ đệm.** Theo Mệnh đề 12.17(b): $(4+1)\cdot4{,}1=20{,}5$ ms, so với $36{,}9$ ms của tìm nhị phân và $44$ ms của quét.

**Ba mức trên nằm trong bộ đệm.** Chỉ đọc lá và khối bản ghi: $2\cdot4{,}1=8{,}2$ ms.
:::

::: remark Nhận xét 12.19 (Chỉ mục không phân cụm và phép quét)
Qua chỉ mục không phân cụm, mỗi bản ghi khớp là một lần đọc ngẫu nhiên, nên khi các khóa khớp nằm trên một lá, chi phí $(h_i+m)(t_S+t_T)$ tăng tuyến tính theo $m$, còn quét tốn $t_S+b_r\,t_T$ không phụ thuộc $m$. Trên bảng đăng ký học ($h_i=4$, $b_r=400$), chỉ mục rẻ hơn khi $(4+m)\cdot4{,}1\le44$, tức $m\le6$: $m=6$ tốn $41$ ms, $m=7$ tốn $45{,}1$ ms.
:::

Khi $A$ có giá trị trùng, như `ID` của bảng đăng ký học, cây dùng khóa ghép ($A$, con trỏ bản ghi), có giá trị đôi một khác nhau; phần thêm vào gọi là **thuộc tính phân biệt** (uniquifier). Tìm mọi bản ghi có $A=v$ khi đó là một truy vấn khoảng trên khóa ghép, từ $(v,-\infty)$ tới $(v,+\infty)$ (Silberschatz và cộng sự 2019, §14.3.5, tr. 649).

<!-- note-topic-id: lec-12-topic-08 -->
### 2.4 Chèn và tách nút

Chèn giảng viên Adams: theo thứ tự chữ cái, Adams thuộc lá [Brandt, Califieri, Crick], đã đủ $n-1=3$ khóa, nên lá phải chia đôi và nút cha nhận thêm một con.

::: example Ví dụ 12.13 (Chèn Adams)
**Dữ kiện.** Cây của Ví dụ 12.8, $n=4$: gốc [Mozart]; nút trong [Einstein | Gold] với lá đầu [Brandt, Califieri, Crick], rồi [Einstein, El Said] và [Gold, Katz, Kim]; nút trong [Srinivasan] với hai lá [Mozart, Singh], [Srinivasan, Wu]. Chèn Adams (Silberschatz và cộng sự 2019, tr. 642, Hình 14.13–14.14).

**Tìm lá.** Adams < Mozart → $P_1$; Adams < Einstein → $P_1$; lá [Brandt, Califieri, Crick].

**Chèn vào lá.** Lá tạm có $n=4$ khóa: Adams, Brandt, Califieri, Crick, vượt $n-1=3$.

**Tách lá.** Lá cũ giữ $\lceil n/2\rceil=2$ khóa đầu: [Adams, Brandt]; lá mới nhận [Califieri, Crick] và được nối vào chuỗi lá ngay sau lá cũ. Khóa nhỏ nhất của lá mới, Califieri, được *chép* lên cha, và vẫn ở lại trong lá.

**Đưa lên cha.** [Einstein | Gold] nhận Califieri thành [Califieri | Einstein | Gold] với 4 con, không vượt $n=4$; dừng.
:::

![Trước và sau khi chèn Adams: lá Brandt, Califieri, Crick tách thành hai lá; Califieri được chép lên cha, cha có bốn con.](img/lec-12/bplus-insert-adams.svg)

Califieri có mặt cả ở lá lẫn ở cha vì bước *tách lá* chép khóa lên. Khi cha cũng đầy, bước tách lặp ở mức trên, nhưng khóa giữa của nút trong được *chuyển* lên, không ở lại.

::: algorithm Thuật toán 12.20 (Chèn vào B+-Tree)
**Đầu vào.** B+-Tree bậc $n$; khóa $v$ chưa có trong cây, kèm con trỏ bản ghi.

**Đầu ra.** B+-Tree chứa các khóa cũ và $v$.

**Giả thiết.** Cây thỏa Định nghĩa 12.13 và bộ đệm giữ các nút trên đường đi trong suốt phép chèn.

**Các bước.**

1. *Tìm lá:* chạy bước 1–2 của Thuật toán 12.15 với $v$, ghi lại đường đi; được lá $C$.
2. *Chèn vào lá:* đặt $v$ vào $C$ theo thứ tự. Nếu $C$ có không quá $n-1$ khóa, dừng.
3. *Tách lá:* lá $C$ có $n$ khóa và giữ $\lceil n/2\rceil$ khóa đầu; lá mới $C'$ nhận các khóa còn lại và được nối vào chuỗi lá ngay sau $C$. Đặt $K'\leftarrow$ khóa nhỏ nhất của $C'$ (*chép* lên). Sang bước 5.
4. *Tách nút trong:* nút $C$ có $n+1$ con trỏ $P_1,\ldots,P_{n+1}$ và $n$ khóa $K_1,\ldots,K_n$. Đặt $t=\lceil(n+1)/2\rceil$. Nút $C$ giữ $P_1,\ldots,P_t$ và $K_1,\ldots,K_{t-1}$; nút mới $C'$ nhận $P_{t+1},\ldots,P_{n+1}$ và $K_{t+1},\ldots,K_n$; đặt $K'\leftarrow K_t$ (*chuyển* lên, không ở lại nút nào của mức này).
5. *Đưa lên cha:* nếu $C$ là gốc, sang bước 6. Nếu không, chèn khóa $K'$ và con trỏ tới $C'$ vào cha của $C$, ngay sau con trỏ tới $C$. Nếu cha có không quá $n$ con trỏ, dừng; nếu không, đặt $C\leftarrow$ cha và quay lại bước 4.
6. *Tạo gốc mới:* gốc mới có hai con $C$, $C'$ và một khóa $K'$; dừng.

**Dừng.** Mỗi lần quay lại bước 4, $C$ lên một mức, nên vòng lặp chạy nhiều nhất $h_i-1$ lần.

**Chi phí.** Mỗi lần đọc hay ghi một nút tốn $t_S+t_T$.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 1, tìm lá | $h_i$ nút | 1 lần đọc | $h_i$ lần đọc |
| 3 hoặc 4, tách một nút | $\le h_i$ mức | 2 lần ghi, $C$ và $C'$ | $\le2h_i$ lần ghi |
| 2, 5 hoặc 6, ghi nút cuối | 1 | 1 lần ghi | 1 lần ghi |
:::

Bốn đoạn của Ví dụ 12.13 là bước 1, 2, 3 và 5; bước 4 không chạy vì cha còn chỗ.

::: proposition Mệnh đề 12.21 (Phép chèn giữ B+-Tree)
**Giả thiết.** Cây đầu vào là B+-Tree bậc $n\ge3$ theo Định nghĩa 12.13; $v$ chưa có trong cây.

**Kết luận.** Sau Thuật toán 12.20, cây là B+-Tree bậc $n$ chứa đúng các khóa cũ và $v$:

- (a) các khóa trong mỗi nút tăng dần và tính chất khoảng được giữ;
- (b) mọi nút thỏa điều kiện độ đầy;
- (c) mọi lá có cùng độ sâu.
:::

::: proof
Bất biến của vòng đi lên: mọi nút dưới mức đang xét thỏa Định nghĩa 12.13; nút đang xét $C$ cũng vậy, trừ việc có thể thừa đúng một khóa hoặc một con trỏ. Sau bước *chèn vào lá*, bất biến đúng.

**Thứ tự và tính chất khoảng.** Ở bước *tách lá*, mọi khóa của $C$ nhỏ hơn $K'$ và mọi khóa của $C'$ không nhỏ hơn $K'$. Nếu con trỏ tới $C$ ở cha phủ khoảng $[K_{j-1},K_j)$, sau bước *đưa lên cha* con trỏ tới $C$ phủ $[K_{j-1},K')$ và con trỏ tới $C'$ phủ $[K',K_j)$, nên tính chất khoảng được giữ. Ở bước *tách nút trong*, cây con $P_1,\ldots,P_t$ chứa khóa nhỏ hơn $K_t=K'$, các cây con còn lại chứa khóa không nhỏ hơn $K'$.

**Độ đầy.** Ở bước *tách lá*, $n$ khóa chia thành $\lceil n/2\rceil$ và $n-\lceil n/2\rceil=\lfloor n/2\rfloor=\lceil(n-1)/2\rceil$ khóa; cả hai nằm trong $[\lceil(n-1)/2\rceil,n-1]$ khi $n\ge3$. Ở bước *tách nút trong*, $n+1$ con trỏ chia thành $t=\lceil(n+1)/2\rceil$ và $n+1-t=\lfloor(n+1)/2\rfloor=\lceil n/2\rceil$ con trỏ; cả hai nằm trong $[\lceil n/2\rceil,n]$. Mỗi lần tách khôi phục độ đầy ở mức đang xét và đẩy nhiều nhất một con trỏ thừa lên cha, nên bất biến được giữ ở mức trên; gốc mới có đúng 2 con.

**Cân bằng.** Mỗi lần tách tạo $C'$ cùng mức với $C$; chỉ bước *tạo gốc mới* làm mọi lá cùng sâu thêm 1. $\square$
:::

::: example Ví dụ 12.14 (Chèn Lamport sau Adams)
**Dữ kiện.** Cây sau Ví dụ 12.13, $n=4$: gốc [Mozart]; nút trong [Califieri | Einstein | Gold] với bốn lá [Adams, Brandt], [Califieri, Crick], [Einstein, El Said], [Gold, Katz, Kim]; nút trong [Srinivasan] với hai lá [Mozart, Singh], [Srinivasan, Wu]. Chèn Lamport (Hình 14.15 của Silberschatz và cộng sự 2019, tr. 643).

**Tìm lá.** Lamport < Mozart → $P_1$; Lamport $\ge$ Gold → $P_4$; lá [Gold, Katz, Kim], đã đủ 3 khóa.

**Tách lá.** Tính hai lá sau khi tách và khóa $K'$ chép lên cha.

**Tách nút trong.** Cha nhận thêm khóa $K'$ và một con trỏ, thành 5 con trỏ với 4 khóa Califieri, Einstein, Gold, $K'$, vượt $n=4$. Với $t=\lceil5/2\rceil=3$: nút trái giữ 3 con trỏ đầu và hai khóa [Califieri | Einstein]; khóa $K_3=$ Gold chuyển lên; nút phải giữ 2 con trỏ cuối và khóa [$K'$].

**Đưa lên cha.** Gốc [Mozart] nhận Gold thành [Gold | Mozart] với 3 con, không vượt 4; không cần tạo gốc mới.

**Kiểm độ đầy.** Các lá mới có 2 khóa; các nút trong có 3, 2, 2 con, gốc 3 con; chiều cao vẫn là 3.
:::

::: solution Lời giải bước tách lá
Lá tạm có 4 khóa Gold, Katz, Kim, Lamport. Lá cũ giữ $\lceil4/2\rceil=2$ khóa: [Gold, Katz]; lá mới [Kim, Lamport]; $K'=$ Kim được chép lên cha. Vì vậy nút phải ở bước tách nút trong là [Kim], với hai con [Gold, Katz] và [Kim, Lamport].
:::

![Cây sau khi chèn Lamport: gốc Gold, Mozart; ba nút trong; bảy lá. Kim được chép lên từ lá, Gold được chuyển lên từ nút trong.](img/lec-12/bplus-insert-lamport.svg)

Trên hình, Kim có mặt ở cả lá lẫn nút trong vì được chép lên; Gold rời mức nút trong vì được chuyển lên.

::: proposition Mệnh đề 12.22 (Chi phí của phép chèn)
**Giả thiết.** B+-Tree chiều cao $h_i$; không nút nào có sẵn trong bộ đệm trước phép chèn.

**Kết luận.** Thuật toán 12.20 đọc $h_i$ nút và ghi nhiều nhất $2h_i+1$ nút.
:::

::: proof
Cộng ba dòng của bảng chi phí trong Thuật toán 12.20. Các nút cha cần ở bước *đưa lên cha* nằm trên đường đã đọc ở bước *tìm lá*, nên không đọc lại; sau mức tách cuối chỉ một nút nữa được ghi, cha nhận $K'$ hoặc gốc mới. $\square$
:::

::: exercise Bài tập 12.2 (Độ đầy của lá khi chèn theo thứ tự; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.7, tr. 680)
Các mục chỉ mục được chèn vào một B+-Tree bậc $n$ theo thứ tự khóa tăng dần.

- (a) Xác định số khóa của mỗi lá sau khi chèn xong.
- (b) Giải thích vì sao.
:::

::: hint
Mỗi khóa mới lớn hơn mọi khóa đã có. Xét lá nhận khóa mới và lá bên trái sau mỗi lần *tách lá*.
:::

::: solution
**Câu (a).** Mọi lá trừ lá cuối có đúng $\lceil n/2\rceil$ khóa, khoảng một nửa sức chứa $n-1$ khi $n$ lớn. Khi đã có ít nhất một lần tách, lá cuối có từ $\lfloor n/2\rfloor$ tới $n-1$ khóa.

**Câu (b).** Mỗi khóa mới lớn hơn mọi khóa đã có, nên luôn vào lá cuối. Khi lá cuối nhận khóa thứ $n$, bước *tách lá* của Thuật toán 12.20 để lại $\lceil n/2\rceil$ khóa ở lá trái và chuyển $\lfloor n/2\rfloor$ khóa sang lá mới, lá này thành lá cuối. Lá trái không bao giờ nhận thêm khóa, vì mọi khóa sau đều lớn hơn khóa của nó.

**Kiểm tra lại.** Chèn 2, 3, 5, 7, 11, 17, 19, 23, 29, 31 với $n=4$: lá tách khi có 4 khóa, cho các lá [2, 3], [5, 7], [11, 17], [19, 23], [29, 31]; mỗi lá trừ lá cuối có $\lceil4/2\rceil=2$ khóa, lá cuối có $\lfloor4/2\rfloor=2$ khóa.
:::

**Câu hỏi tự kiểm tra.**

1. Chứng minh Định lý 12.14 dùng $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$. Tính hai vế với $n=5$ và $n=6$. Với $n=6$, dùng bất đẳng thức ở bước "số khóa" để tìm chiều cao lớn nhất của một B+-Tree có $N=20$ khóa, rồi so với cận của Định lý 12.14.

::: solution Lời giải câu hỏi tự kiểm tra
1. Với $n=5$: $2\lceil4/2\rceil=4>\lceil5/2\rceil=3$; với $n=6$: $2\lceil5/2\rceil=6>3$. Với $n=6$, $\delta=3$ và mỗi lá khác gốc có ít nhất 3 khóa, nên $N\ge2\cdot3^{h_i-2}\cdot3=2\cdot3^{h_i-1}$. Chiều cao 3 cần $N\ge18$, chiều cao 4 cần $N\ge54$; với $N=20$, chiều cao lớn nhất là 3, đúng bằng cận $\lceil\log_320\rceil=3$ vì $9<20\le27$.
:::

Khi không có bộ đệm, một truy vấn điểm trên bảng đăng ký học vẫn đọc $h_i+1=5$ khối.

## 3. Chỉ mục băm

Băm bảng đăng ký học theo khóa chính vào các thùng, mỗi thùng một khối, thì truy vấn điểm tính $h(v)$ rồi đọc 1 khối, $4{,}1$ ms. Cần xử lý thùng đầy và tệp lớn dần trong khi số thùng cố định.

<!-- note-topic-id: lec-12-topic-09 -->
### 3.1 Băm tĩnh và tràn thùng

::: definition Định nghĩa 12.23 (Chỉ mục băm tĩnh và tràn thùng)
- Một **chỉ mục băm tĩnh** (static hashing) trên khóa $A$ gồm $n_B$ **thùng** (bucket) cố định và hàm băm $h$ từ miền của $A$ vào $\{0,\ldots,n_B-1\}$; mỗi thùng là một khối chứa tối đa $f_r$ bản ghi, và bản ghi có $A=v$ được đặt vào thùng $h(v)$.
- **Tràn thùng** (bucket overflow) xảy ra khi thùng $h(v)$ đã đầy; khi đó một **thùng tràn** (overflow bucket) được nối vào sau thùng, tạo thành **chuỗi tràn** (overflow chain).
- Với **hệ số dự phòng** (fudge factor) $d>0$, số thùng là $n_B=(n_r/f_r)(1+d)$.
:::

Đây là chỉ mục băm của Định nghĩa 01.8, với mỗi thùng là một khối trên đĩa.

::: example Ví dụ 12.15 (Chỉ mục băm theo mã giảng viên)
**Dữ kiện.** Mười hai mã của Ví dụ 12.1; $n_B=8$; mỗi thùng chứa 2 bản ghi; $h(\texttt{ID})$ là tổng các chữ số của mã, lấy phần dư khi chia cho 8; chèn theo thứ tự mã tăng dần.

**Tính $h(v)$.** Ví dụ $h(15151)=(1+5+1+5+1)\bmod8=13\bmod8=5$. Mười hai giá trị:

- thùng 0: 76766 (tổng 32);
- thùng 1: 45565 (25), 76543 (25);
- thùng 2: 22222 (10);
- thùng 3: 10101 (3);
- thùng 4: rỗng;
- thùng 5: 15151 (13), 33456 (21), 58583 (29), 98345 (29);
- thùng 6: 83821 (22);
- thùng 7: 12121 (7), 32343 (15).

**Đi theo chuỗi tràn khi chèn.** Thùng 5 nhận bốn bản ghi nhưng chứa được 2: [15151, 33456] ở thùng 5, [58583, 98345] ở một thùng tràn nối sau.

**Đọc thùng khi tra cứu.** Tìm 22222: đọc thùng 2, 1 khối. Tìm 98345: đọc thùng 5 rồi thùng tràn, 2 khối.
:::

![Tám thùng của chỉ mục băm theo mã, mỗi thùng hai ô; thùng 4 rỗng, thùng 5 đầy và nối một thùng tràn chứa 58583, 98345.](img/lec-12/static-hash-id.svg)

Thùng 4 rỗng trong khi thùng 5 cần một thùng tràn ($c=1$): tổng chữ số không rải đều 12 mã lên 8 thùng.

::: algorithm Thuật toán 12.24 (Tra cứu và chèn trên băm tĩnh)
**Đầu vào.** Chỉ mục băm tĩnh theo Định nghĩa 12.23; giá trị $v$, hoặc bản ghi mới có $A=v$.

**Đầu ra.** Các bản ghi có $A=v$; hoặc chỉ mục đã chứa bản ghi mới.

**Giả thiết.** Hàm băm $h$ tính được trong bộ nhớ.

**Các bước.**

1. *Tính $h(v)$.*
2. *Đọc thùng* $h(v)$.
3. *Đi theo chuỗi tràn:* tra cứu thì xuất các bản ghi có $A=v$ trong thùng và mọi thùng tràn của nó; chèn thì đặt bản ghi vào khối cuối của chuỗi còn chỗ, hết chỗ thì nối thêm một thùng tràn.

**Dừng.** Chuỗi tràn hữu hạn.

**Chi phí.** $c$ là số thùng tràn của chuỗi.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 2–3, đọc thùng và chuỗi | $1+c$ khối | $t_S+t_T$ | $(1+c)(t_S+t_T)$ |
:::

::: proposition Mệnh đề 12.25 (Băm tĩnh: tính đúng và chi phí)
**Giả thiết.** Chỉ mục băm tĩnh theo Định nghĩa 12.23, chỉ thay đổi bằng Thuật toán 12.24.

**Kết luận.**

- (a) Mọi bản ghi có $A=v$ nằm trong chuỗi của thùng $h(v)$, nên tra cứu trả đúng.
- (b) Tra cứu đọc $1+c$ khối; trong trường hợp xấu nhất mọi khóa rơi vào một thùng và chuỗi có $\lceil n_r/f_r\rceil$ khối.
- (c) Nếu thêm giả thiết băm đều và $n_B=(n_r/f_r)(1+d)$ với $d>0$, số bản ghi kỳ vọng của mỗi thùng là $f_r/(1+d)<f_r$.
:::

::: proof
**Bất biến vị trí.** Phép chèn chỉ đặt bản ghi $A=v$ vào chuỗi của thùng $h(v)$ và không di chuyển bản ghi giữa các chuỗi; tra cứu đọc đúng chuỗi đó.

**Số khối.** Tra cứu đọc thùng và $c$ thùng tràn, mỗi khối một lần định vị. Khi $h$ đưa mọi khóa về một thùng, chuỗi dài $\lceil n_r/f_r\rceil$ khối.

**Kỳ vọng.** Theo kết quả về bảng băm dùng chuỗi, mỗi thùng chứa kỳ vọng $n_r/n_B=n_r\big/\bigl((n_r/f_r)(1+d)\bigr)=f_r/(1+d)$, nhỏ hơn $f_r$ khi $d>0$. $\square$
:::

::: example Ví dụ 12.16 (Băm tĩnh cho bảng đăng ký học)
**Dữ kiện.** $n_r=10\,000$, $f_r=25$; giả sử $d=0{,}2$.

**Số thùng.** $n_B=(10\,000/25)\cdot1{,}2=480$.

**Tải.** Kỳ vọng $10\,000/480\approx20{,}8<25$ bản ghi mỗi thùng; khi không có chuỗi tràn, tra cứu đọc 1 khối, $4{,}1$ ms, so với $20{,}5$ ms của B+-Tree cao 4 không có bộ đệm và $8{,}2$ ms khi ba mức trên đã ở bộ đệm.
:::

::: remark Nhận xét 12.26 (Trong thực hành: khóa lệch)
Phần (c) của Mệnh đề 12.25 cần băm đều, giả thiết hỏng khi nhiều bản ghi cùng giá trị khóa, như ba giảng viên Comp. Sci. khi băm theo `dept_name`, hoặc khi hàm băm phân phối lệch (skew), như tổng chữ số ở Ví dụ 12.15. Chuỗi tràn khi đó dài ra, và chi phí tiến về trường hợp xấu nhất của phần (b).
:::

Số thùng $n_B$ cố định khi tạo chỉ mục. Nếu bảng đăng ký học tăng lên $100\,000$ bản ghi mà vẫn 480 thùng, mỗi thùng chứa kỳ vọng $100\,000/480\approx208{,}3$ bản ghi, tức chuỗi dài $\lceil208{,}3/25\rceil=9$ khối.

<!-- note-topic-id: lec-12-topic-10 -->
### 3.2 Băm mở rộng

Băm lại cả tệp với $n_B$ mới phải đọc và ghi mọi khối. **Băm mở rộng** (extendable hashing) chọn thùng bằng $g$ bit đầu của giá trị băm; thùng nào tràn thì dùng thêm một bit để chia nó làm hai, và bảng địa chỉ chỉ nhân đôi khi cần, bằng cách chép con trỏ.

::: example Ví dụ 12.17 (Ba lần chèn đầu)
**Dữ kiện.** Băm bảng giảng viên theo `dept_name`, chèn theo số thứ tự bản ghi của Ví dụ 12.1; giá trị băm dài 32 bit, bốn bit đầu là: Biology 0010, Comp. Sci. 1111, Elec. Eng. 0100, Finance 1010, History 1100, Music 0011, Physics 1001 (Hình 24.9 của Silberschatz và cộng sự 2019, tr. 1198). Mỗi thùng chứa 2 bản ghi. Lúc đầu dùng $g=0$ bit: bảng có $2^0=1$ mục trỏ tới một thùng rỗng.

**Chèn Srinivasan và Wu.** Cả hai vào thùng duy nhất.

**Chèn Mozart.** Thùng đầy và chỉ dùng 0 bit. Dùng thêm 1 bit: bảng có 2 mục, 0 và 1. Bản ghi có bit đầu 1 sang thùng mới: Srinivasan (1111), Wu (1010). Thùng cũ giữ bit đầu 0 và nhận Mozart (0011).

**Kết quả.** $g=1$; mục 0 → [Mozart], mục 1 → [Srinivasan, Wu]; mỗi thùng phân biệt bản ghi bằng 1 bit đầu.
:::

::: definition Định nghĩa 12.27 (Bảng địa chỉ thùng, độ sâu toàn cục và độ sâu cục bộ)
Cho hàm băm $h$ cho giá trị 32 bit. Một cấu trúc băm mở rộng gồm:

- **bảng địa chỉ thùng** (bucket address table) có $2^g$ mục, đánh chỉ số bằng các chuỗi $g$ bit, mỗi mục trỏ tới một thùng; số nguyên $0\le g\le32$ là **độ sâu toàn cục** (global depth);
- mỗi thùng $j$ chứa tối đa $f_r$ bản ghi và có **độ sâu cục bộ** (local depth) $g_j$, một số nguyên.

Một bản ghi khóa $v$ được tra bằng mục có chỉ số là $g$ bit đầu của $h(v)$. Cấu trúc hợp lệ khi ba điều kiện sau đúng với mọi thùng $j$:

- **(I1)** $g_j\le g$;
- **(I2)** các mục trỏ tới thùng $j$ là đúng $2^{g-g_j}$ mục liên tiếp, có chung $g_j$ bit đầu, gọi là tiền tố của thùng $j$;
- **(I3)** mọi bản ghi trong thùng $j$ có $g_j$ bit đầu của giá trị băm bằng tiền tố của thùng $j$.
:::

Trạng thái cuối của Ví dụ 12.17 thỏa định nghĩa: hai thùng có $g_j=g=1$, mỗi thùng một mục, và bit đầu của mỗi bản ghi bằng tiền tố của thùng chứa nó. Đổi nội dung thành [Srinivasan] ở mục 0 và [Mozart, Wu] ở mục 1 thì chỉ (I3) hỏng, và tra Mozart đọc mục 0, gặp [Srinivasan], báo không có.

::: algorithm Thuật toán 12.28 (Chèn vào bảng băm mở rộng)
**Đầu vào.** Cấu trúc băm mở rộng hợp lệ; bản ghi mới có khóa $v$.

**Đầu ra.** Cấu trúc hợp lệ chứa thêm bản ghi đó.

**Giả thiết.** Bảng địa chỉ thùng nằm trong bộ nhớ.

**Các bước.**

1. *Lấy tiền tố:* $\pi\leftarrow$ $g$ bit đầu của $h(v)$. *Tra bảng:* $j\leftarrow$ thùng của mục $\pi$. *Đọc thùng* $j$.
2. *Chèn khi còn chỗ:* nếu thùng $j$ có ít hơn $f_r$ bản ghi, chèn bản ghi vào đó; dừng.
3. *Kiểm luật dừng:* nếu mọi bản ghi của thùng $j$ và bản ghi mới có cùng giá trị băm 32 bit, hoặc $g_j=32$, nối một thùng tràn vào thùng $j$ và chèn vào đó; dừng.
4. *Nhân đôi bảng:* nếu $g_j=g$, thay mỗi mục $\pi'$ bằng hai mục $\pi'0$, $\pi'1$ cùng trỏ tới thùng của $\pi'$; đặt $g\leftarrow g+1$.
5. *Tách thùng:* đặt $\beta\leftarrow g_j+1$ và tạo thùng mới $z$. Trong $2^{g-g_j}$ mục liên tiếp đang trỏ tới $j$, nửa sau (bit thứ $\beta$ bằng 1) chuyển sang trỏ tới $z$. Đặt $g_j\leftarrow\beta$, $g_z\leftarrow\beta$. Đưa mỗi bản ghi của thùng $j$ có bit thứ $\beta$ của giá trị băm bằng 1 sang $z$.
6. *Thử lại:* quay lại bước 1.

**Dừng.** Mỗi lần *thử lại*, độ sâu cục bộ của thùng chứa $v$ tăng 1; bước 3 dừng khi độ sâu đó tới 32.

**Chi phí.** Bảng địa chỉ trong bộ nhớ; mỗi lần đọc hay ghi một thùng là một lần truyền khối.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 1–2, đọc thùng, chèn | 1 mỗi lần thử | 1 lần đọc, 1 lần ghi | 2 lần truyền khối |
| 4–5, nhân đôi, tách | 0 hoặc 1 mỗi lần thử | $2^{g+1}$ mục trong bộ nhớ; $\le f_r$ bản ghi | 2 lần ghi |
:::

Lần chèn Mozart ở Ví dụ 12.17 đi qua bước 1, 2, 3, rồi *nhân đôi bảng*, *tách thùng* theo bit đầu và *thử lại*.

::: proposition Mệnh đề 12.29 (Bất biến của băm mở rộng)
**Giả thiết.** Cấu trúc được tạo với $g=0$, một thùng rỗng có $g_j=0$, và chỉ thay đổi bằng Thuật toán 12.28.

**Kết luận.** Sau mọi bước, (I1), (I2), (I3) của Định nghĩa 12.27 đúng. Do đó mọi bản ghi khóa $v$ nằm trong thùng (hoặc chuỗi tràn của thùng) mà mục có chỉ số là $g$ bit đầu của $h(v)$ trỏ tới.
:::

::: proof
Quy nạp theo số bước 2–5 đã thực hiện. Lúc tạo, $g=g_j=0$, một mục trỏ tới thùng rỗng: ba điều kiện đúng.

**Chèn khi còn chỗ, luật dừng.** Mục $\pi$, gồm $g$ bit đầu của $h(v)$, trỏ tới $j$, nên theo (I2) $h(v)$ mang tiền tố của $j$, và (I3) được giữ.

**Nhân đôi bảng.** Mỗi mục thành hai mục liền nhau, nên thùng $k$ có $2^{g+1-g_k}$ mục liên tiếp vẫn chung tiền tố: (I2) đúng với $g$ mới; (I1), (I3) hiển nhiên.

**Tách thùng.** Bước này chạy khi $g_j<g$ (nếu $g_j=g$, bước 4 đã tăng $g$). Theo (I2), $2^{g-g_j}\ge2$ mục liên tiếp trỏ tới $j$, chung tiền tố $\pi_j$; nửa đầu có bit thứ $\beta=g_j+1$ bằng 0, nửa sau bằng 1. Sau bước 5, thùng $j$ có $2^{g-\beta}$ mục liên tiếp với tiền tố $\pi_j0$, thùng $z$ có $2^{g-\beta}$ mục liên tiếp với tiền tố $\pi_j1$: (I2) đúng. Mỗi bản ghi được đặt theo bit thứ $\beta$ của giá trị băm của nó: (I3) đúng. $\beta\le g$: (I1) đúng.

**Tra cứu.** Bản ghi khóa $v$ trong thùng $j$ có $h(v)$ mang tiền tố của $j$ (I3), và mọi mục mang tiền tố đó trỏ tới $j$ (I2). $\square$
:::

::: example Ví dụ 12.18 (Chèn Einstein, El Said, Gold, Katz)
**Dữ kiện.** Trạng thái cuối của Ví dụ 12.17: $g=1$; mục 0 → [Mozart] ($g_j=1$); mục 1 → [Srinivasan, Wu] ($g_j=1$). Bốn bit đầu: Comp. Sci. 1111, Finance 1010, History 1100, Music 0011, Physics 1001. Mỗi thùng chứa 2 bản ghi.

**Einstein (Physics, 1001).** Mục 1, thùng [Srinivasan, Wu] đầy, $g_j=g=1$. *Nhân đôi bảng:* $g=2$, mục 00, 01 trỏ [Mozart], mục 10, 11 trỏ thùng đầy. *Tách thùng* theo bit thứ hai: 10 → [Wu] (1010), 11 → [Srinivasan] (1111), cả hai $g_j=2$. *Thử lại:* tiền tố 10, chèn được: 10 → [Wu, Einstein].

**El Said (History, 1100).** Tiền tố 11, thùng [Srinivasan] còn chỗ: 11 → [Srinivasan, El Said].

**Gold (Physics, 1001).** Tính thùng bị tách, $g$ mới, và nội dung các thùng tiền tố 100, 101.

**Katz (Comp. Sci., 1111).** Dùng trạng thái sau bước Gold. Mục 110, 111 cùng trỏ [Srinivasan, El Said] với $g_j=2$. Thùng đầy, nên *tách thùng* không nhân đôi: 110 → [El Said] (1100), 111 → [Srinivasan] (1111), cả hai $g_j=3$. *Thử lại:* 111 → [Srinivasan, Katz].
:::

::: solution Lời giải bước chèn Gold
Tiền tố 10 trỏ [Wu, Einstein], thùng đầy với $g_j=g=2$. *Nhân đôi bảng:* $g=3$; 100, 101 trỏ thùng đầy; 000, 001, 010, 011 trỏ [Mozart] ($g_j=1$); 110, 111 trỏ [Srinivasan, El Said] ($g_j=2$). *Tách thùng* theo bit thứ ba: 100 → [Einstein] (1001), 101 → [Wu] (1010). *Thử lại:* 100 → [Einstein, Gold].
:::

![Bốn trạng thái của bảng băm mở rộng sau 3, 4, 6 và 7 lần chèn, độ sâu toàn cục tăng từ 1 lên 3; mỗi thùng ghi độ sâu cục bộ.](img/lec-12/extendable-hash-steps.svg)

Trên các trạng thái này (Silberschatz và cộng sự 2019, tr. 1199–1202, các Hình 24.11–24.16), số nhỏ trên mỗi thùng là $g_j$, và số mũi tên đến một thùng bằng $2^{g-g_j}$, đúng (I2).

Năm bản ghi còn lại:

- Califieri (1100) → [El Said, Califieri]; Singh (1010) → [Wu, Singh]; Crick (0010) → [Mozart, Crick];
- Brandt tới thùng 111 đầy [Srinivasan, Katz]; ba bản ghi Comp. Sci. cùng giá trị băm 32 bit, nên *kiểm luật dừng* nối thùng tràn chứa Brandt;
- Kim (0100) tới [Mozart, Crick] đầy, $g_j=1<g=3$: *tách thùng* thành 00 → [Mozart, Crick] và 01 → [Kim], cả hai $g_j=2$.

![Trạng thái cuối, độ sâu toàn cục 3: tám mục trỏ tới sáu thùng, thùng 111 có thêm thùng tràn chứa Brandt.](img/lec-12/extendable-hash-final.svg)

Hai thùng 00 và 01 có $g_j=2$ nên mỗi thùng nhận $2^{3-2}=2$ mục.

::: proposition Mệnh đề 12.30 (Chi phí của băm mở rộng)
**Giả thiết.** Bảng địa chỉ thùng nằm trong bộ nhớ; thùng không có chuỗi tràn.

**Kết luận.** Tra cứu đọc 1 thùng. Chèn không tách đọc 1 và ghi 1 thùng. Mỗi lần tách băm lại nhiều nhất $f_r$ bản ghi của một thùng và ghi 2 thùng. Mỗi lần nhân đôi ghi $2^{g+1}$ mục trong bộ nhớ và không đọc ghi khối nào.
:::

::: proof
Mỗi ý là một dòng của phần chi phí trong Thuật toán 12.28: thùng đầy chứa nhiều nhất $f_r$ bản ghi, và bước nhân đôi chỉ chép con trỏ. $\square$
:::

<!-- note-topic-id: lec-12-topic-11 -->
### 3.3 Chỉ mục băm và truy vấn khoảng

::: remark Nhận xét 12.31 (Chỉ mục băm và truy vấn khoảng)
Xét truy vấn "mã từ 10 000 tới 20 000" trên chỉ mục băm của Ví dụ 12.15. Ba mã 10101, 12121, 15151 cùng nằm trong khoảng $[10\,000,20\,000]$ nhưng rơi vào thùng 3, 7, 5, vì tổng chữ số của chúng là 3, 7, 13. Không có thùng "kế tiếp theo thứ tự khóa", nên khi khoảng chứa quá nhiều giá trị để băm từng giá trị, truy vấn đọc mọi $n_B$ thùng. Với 480 thùng liền nhau của Ví dụ 12.16, việc đó tốn $4+480\cdot0{,}1=52$ ms, hơn 44 ms của quét cả bảng. B+-Tree trả lời cùng truy vấn bằng cách đi dọc chuỗi lá (Mệnh đề 12.17(c)).
:::

Vì truy vấn khoảng, vì giá nhân đôi bảng địa chỉ khi tệp lớn và vì phép xóa khi khóa trùng, phần lớn hệ cơ sở dữ liệu dùng B+-Tree cho chỉ mục trên đĩa và chỉ dùng chỉ mục băm cho chỉ mục trong bộ nhớ, như trong phép nối băm (Silberschatz và cộng sự 2019, §24.5, tr. 1203).

::: exercise Bài tập 12.3 (Bảng băm tĩnh trên nhiều dải khối; Silberschatz và cộng sự 2019, Chương 24, Exercises, bài 24.15, tr. 1206)
Mô tả băm tĩnh giả sử có thể cấp cho bảng băm một dải lớn các khối đĩa liên tiếp. Giả sử mỗi lần chỉ cấp được $C$ khối liên tiếp, trong khi bảng băm có thể lớn hơn $C$ khối nhiều lần.

- (a) Đề xuất cách cài đặt bảng băm.
- (b) Giải thích vì sao truy cập một thùng vẫn hiệu quả.
:::

::: hint
Tính khối chứa thùng $j$ từ $j$ và $C$; xét cần lưu thêm gì.
:::

::: solution
**Câu (a).** Cấp $n_D=\lceil n_B/C\rceil$ dải, mỗi dải $C$ khối liên tiếp, và lưu một **bảng dải** gồm $n_D$ địa chỉ khối đầu $a_0,\ldots,a_{n_D-1}$. Thùng $j$ nằm ở dải $\lfloor j/C\rfloor$, tại khối $a_{\lfloor j/C\rfloor}+(j\bmod C)$.

**Câu (b).** Bảng dải có $n_D$ địa chỉ, ít hơn số thùng khoảng $C$ lần, nên được giữ trong bộ nhớ. Tìm thùng $h(v)$ tốn một phép chia, một lần tra bảng dải và một lần đọc khối, như khi cả bảng nằm trên một dải.

**Kiểm tra lại.** Với $n_B=480$ thùng của Ví dụ 12.16 và $C=100$: $n_D=\lceil480/100\rceil=5$ dải. Thùng 237 nằm ở dải $\lfloor237/100\rfloor=2$, tại khối $a_2+37$; mỗi lần tra cứu đọc 1 khối nếu thùng chưa tràn.
:::

**Câu hỏi tự kiểm tra.**

1. Bỏ bước 4 của Thuật toán 12.28, tức tách thùng cả khi $g_j=g$. Chạy lần chèn Einstein của Ví dụ 12.18 theo cách đó và chỉ ra điều kiện nào của Định nghĩa 12.27 hỏng, cùng bản ghi nào không còn tra được.
2. Từ trạng thái cuối trên hình, chèn một bản ghi khoa Music (bốn bit đầu 0011). Nêu từng bước của Thuật toán 12.28 đã chạy, $g$ mới và nội dung các thùng có tiền tố bắt đầu bằng 00.

::: solution Lời giải câu hỏi tự kiểm tra
1. Thùng [Srinivasan, Wu] có $g_j=g=1$ và chỉ một mục, mục 1, trỏ tới nó; không có nửa sau để giao cho thùng mới $z$. Tách theo bit thứ hai đặt Srinivasan (1111) vào $z$ với $g_z=2>g=1$: (I1) hỏng, và (I2) hỏng vì $z$ có 0 mục thay cho $2^{g-g_z}$. Không mục nào trỏ tới $z$, nên tra Srinivasan đọc mục 1, gặp [Wu, Einstein], và báo không có.
2. Tiền tố 001 trỏ [Mozart, Crick], đầy, $g_j=2<g=3$: *tách thùng* theo bit thứ ba; cả 0011 và 0010 có bit đó bằng 1, nên 000 → [ ], 001 → [Mozart, Crick], $g_j=3$. *Thử lại:* thùng 001 đầy, $g_j=g=3$; *nhân đôi bảng*, $g=4$; *tách thùng* theo bit thứ tư: 0010 → [Crick], 0011 → [Mozart], $g_j=4$. *Thử lại:* 0011 → [Mozart, Music]. Mục 0000, 0001 trỏ thùng rỗng ($g_j=3$).
:::

## 4. Bitmap Index và chỉ mục đảo

Chọn giảng viên khoa Finance có lương 80 000 bằng hai chỉ mục thì phải lấy hai tập con trỏ rồi giao chúng. Với thuộc tính ít giá trị, chúng ta viết mỗi giá trị thành một hàng $n_r$ bit, và điều kiện hội, tuyển, phủ định trở thành AND, OR, NOT trên các hàng bit.

<!-- note-topic-id: lec-12-topic-12 -->
### 4.1 Bitmap Index

::: example Ví dụ 12.19 (Finance và lương 80 000)
**Dữ kiện.** Bảng giảng viên của Ví dụ 12.1, bản ghi đánh số 1 tới 12 theo thứ tự `ID`. Khoa Finance ở bản ghi 2 (Wu) và 9 (Singh); lương 80 000 ở bản ghi 9 (Singh) và 12 (Kim).

**Hai hàng bit.** Finance: `010000001000`. Lương 80 000: `000000001001`.

**AND từng bit.** `000000001000`: chỉ bit 9 bằng 1.

**Kết quả.** Chỉ khối chứa bản ghi 9, Singh, phải đọc.
:::

::: definition Định nghĩa 12.32 (Bitmap và Bitmap Index)
Các bản ghi của $r$ được đánh số liên tiếp $1,\ldots,n_r$, và từ số thứ tự tính được (số khối, vị trí trong khối).

- **Bitmap** của giá trị $a$ trên thuộc tính $A$ là véc-tơ $B_a$ gồm $n_r$ bit, bit $j$ bằng 1 khi và chỉ khi bản ghi $j$ tồn tại và có $A=a$.
- **Bitmap Index** (chỉ mục bitmap, bitmap index) trên $A$ là tập các bitmap $B_a$, một bitmap cho mỗi giá trị $a$ của $A$ xuất hiện trong $r$, kể cả một bitmap cho giá trị rỗng (null) khi có.
- **Bitmap tồn tại** (existence bitmap) $E$ có bit $j$ bằng 1 khi và chỉ khi bản ghi $j$ tồn tại; bản ghi bị xóa để lại số thứ tự trống với bit 0.
:::

::: example Ví dụ 12.20 (Bitmap Index của bảng giảng viên)
**Dữ kiện.** Mười hai bản ghi của Ví dụ 12.1, theo thứ tự `ID`.

**Theo khoa.**

- Comp. Sci.: `100000100010`; Physics: `000101000000`; Finance: `010000001000`; History: `000010010000`;
- Music: `001000000000`; Biology: `000000000100`; Elec. Eng.: `000000000001`.

**Theo hai khoảng lương.** Dưới 80 000: `101010110100`; từ 80 000 trở lên: `010101001011`.

**Kiểm định nghĩa.** Mỗi vị trí $j$ có đúng một bit 1 trong bảy bitmap khoa và đúng một trong hai bitmap lương; $E$ = `111111111111`.
:::

Biến thể "một bit cho mỗi khối" vi phạm điều kiện "một bit cho mỗi bản ghi": trên 4 khối của Ví dụ 12.2, Comp. Sci. AND lương từ 80 000 là `1011` AND `1111` = `1011`, ba khối phải đọc, trong khi AND theo Định nghĩa 12.32 cho `000000000010`, chỉ Brandt.

::: algorithm Thuật toán 12.33 (Phép toán trên bitmap)
**Đầu vào.** Hai bitmap $X$, $Y$ dài $n_r$ bit, chia thành $\lceil n_r/w\rceil$ từ máy; bitmap tồn tại $E$.

**Đầu ra.** $X\wedge Y$, $X\vee Y$ hoặc $\overline X\wedge E$.

**Giả thiết.** Hai bitmap dùng cùng cách đánh số bản ghi.

**Các bước.**

1. *AND từng từ:* với $t=1,\ldots,\lceil n_r/w\rceil$, từ thứ $t$ của kết quả là AND của từ thứ $t$ của $X$ và $Y$.
2. *OR từng từ:* như bước 1 với OR.
3. *Bù và AND với $E$:* bù từng từ của $X$ rồi AND với từ tương ứng của $E$; nếu có bitmap giá trị rỗng $B_{\text{null}}$, AND thêm với $\overline{B_{\text{null}}}$.

**Dừng.** Mỗi bước duyệt một lần các từ.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 1–3, phép trên từ | $\lceil n_r/w\rceil$ từ | 1 tới 4 phép toán | $O(n_r/w)$ |
:::

Thuật toán đúng vì phép trên từ máy tính đúng phép logic trên từng vị trí bit. Bước 3 cần AND với $E$ vì bản ghi bị xóa có bit 0 trong $X$, thành bit 1 sau phép bù.

::: example Ví dụ 12.21 (Ba truy vấn bitmap)
**Dữ kiện.** Bitmap của Ví dụ 12.20: Comp. Sci. `100000100010`, Physics `000101000000`, lương từ 80 000 `010101001011`.

**(a) Comp. Sci. hoặc Physics.** *OR từng từ:* `100000100010` OR `000101000000` = `100101100010`: các bản ghi 1, 4, 6, 7, 11.

**(b) Thêm điều kiện lương từ 80 000.** Tính AND của kết quả (a) với `010101001011` và đếm số bản ghi.

**(c) Không thuộc Comp. Sci., sau khi xóa bản ghi 4 (Einstein).** Xóa bản ghi 4 đặt bit 4 về 0 ở $E$ và ở mọi bitmap có bit 4 bằng 1, tức Physics và lương từ 80 000: $E$ = `111011111111`. *Bù và AND với $E$:* bù Comp. Sci. là `011111011101`; AND với $E$ được `011011011101`, 8 bit 1, khớp 11 bản ghi còn lại trừ 3 bản ghi Comp. Sci.
:::

::: solution Lời giải câu (b)
`100101100010` AND `010101001011` = `000101000010`: bit 4, 6, 11, tức Einstein, Gold, Brandt; đếm được 3.
:::

![Chín bitmap theo khoa và khoảng lương trên mười hai cột bản ghi, trước khi xóa; bên dưới là kết quả OR, kết quả AND, bitmap tồn tại sau khi xóa bản ghi 4, và kết quả bù AND với bitmap tồn tại.](img/lec-12/bitmap-ops.svg)

Mỗi hàng trên là một bitmap trước khi xóa, mỗi cột một bản ghi; bốn hàng dưới là kết quả bước 2, bước 1, bitmap tồn tại sau khi xóa bản ghi 4, và kết quả bước 3 của Thuật toán 12.33.

::: proposition Mệnh đề 12.34 (Kích thước và chi phí của Bitmap Index)
**Giả thiết.** Thuộc tính $A$ có $n_A$ giá trị khác nhau, không có giá trị rỗng; từ máy $w$ bit; khối 4 KB.

**Kết luận.**

- (a) Các bitmap giá trị chiếm $n_A\,n_r$ bit; cùng bitmap tồn tại, Bitmap Index chiếm $(n_A+1)\,n_r$ bit.
- (b) AND hay OR hai bitmap tốn $\lceil n_r/w\rceil$ phép toán trên từ máy; mỗi bitmap chiếm $\lceil n_r/(8\cdot4096)\rceil$ khối.
:::

::: proof
Đếm trực tiếp. Mỗi bitmap có $n_r$ bit; có $n_A$ bitmap giá trị và một bitmap tồn tại, nên (a) đúng. Bitmap $n_r$ bit chia thành $\lceil n_r/w\rceil$ từ, mỗi từ một phép toán (Định nghĩa 08.3); một khối 4 KB chứa $8\cdot4096$ bit, nên (b) đúng. $\square$
:::

Với bảng đăng ký học ($n_r=10\,000$, $w=32$), một phép AND tốn $\lceil10\,000/32\rceil=313$ phép toán, và một bitmap $1\,250$ byte vừa một khối.

::: remark Nhận xét 12.35 (Trong thực hành: thuộc tính nhiều giá trị)
Một danh sách số thứ tự bản ghi, mỗi số 64 bit, gọn hơn bitmap khi số bản ghi khớp $m$ thỏa $64m<n_r$, tức ít hơn $1/64$ số bản ghi. Vì vậy Bitmap Index hợp với thuộc tính ít giá trị, mỗi giá trị khớp nhiều bản ghi.
:::

Với từ khóa có mặt trong ít hơn $1/64$ số tài liệu của kho, theo Nhận xét 12.35, danh sách định danh gọn hơn bitmap.

<!-- note-topic-id: lec-12-topic-13 -->
### 4.2 Chỉ mục đảo và trộn danh sách đảo

Hai danh sách đã xếp được giao hay hợp bằng một lượt đi song song, như bước trộn của sắp xếp trộn.

::: example Ví dụ 12.22 (Ba tài liệu)
**Dữ kiện.** Tài liệu 1 là "data clean", tài liệu 2 là "data base", tài liệu 3 là "clean base" (Silberschatz và cộng sự 2019, Bài tập 10.13, tr. 515).

**Danh sách theo từ.** data: $[1,2]$; clean: $[1,3]$; base: $[2,3]$.
:::

::: definition Định nghĩa 12.36 (Chỉ mục đảo)
Cho một kho tài liệu có định danh là số nguyên. **Chỉ mục đảo** (inverted index) gán cho mỗi từ khóa $x$ một **danh sách đảo** (inverted list) $L(x)$ gồm định danh các tài liệu chứa $x$, xếp tăng nghiêm ngặt. Truy vấn $x$ AND $y$, $x$ OR $y$, $x$ AND NOT $y$ có kết quả lần lượt là $L(x)\cap L(y)$, $L(x)\cup L(y)$, $L(x)\setminus L(y)$.
:::

Ba danh sách của Ví dụ 12.22 thỏa định nghĩa. Phép giao bằng hai con trỏ so hai phần tử đang chỉ, xuất khi chúng bằng nhau và tăng con trỏ ở phía nhỏ hơn. Ghi $L(\text{data})=[2,1]$ thì chỉ điều kiện "tăng nghiêm ngặt" hỏng, và phép giao với $[1,3]$ so 2 với 1, 2 với 3, 1 với 3 rồi hết danh sách: kết quả rỗng thay cho $\{1\}$. Mỗi từ khóa được tra trong một từ điển, ở đây là một B+-Tree theo từ khóa có mục trỏ tới vị trí danh sách trên đĩa.

::: example Ví dụ 12.23 (Ba truy vấn trên ba tài liệu)
**Dữ kiện.** $L_1=L(\text{data})=[1,2]$, $L_2=L(\text{clean})=[1,3]$, $L(\text{base})=[2,3]$.

**data AND clean.**

| $i$ | $j$ | $L_1[i]$ | $L_2[j]$ | Bước | Xuất |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | bằng nhau, tăng cả hai | 1 |
| 2 | 2 | 2 | 3 | $L_1[i]$ nhỏ hơn, tăng $i$ | — |
| 3 | 2 | hết | 3 | dừng | — |

Kết quả $\{1\}$.

**data OR base.** Lập bảng vết cùng dạng.

**data AND NOT clean.** $i=j=1$: bằng nhau, bỏ 1, tăng cả hai. $i=2$, $j=2$: $2<3$, xuất 2, tăng $i$. Hết $L_1$. Kết quả $\{2\}$.
:::

::: solution Lời giải câu data OR base
Với $L_1=[1,2]$, $L_2=L(\text{base})=[2,3]$:

| $i$ | $j$ | $L_1[i]$ | $L_2[j]$ | Bước | Xuất |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2 | $L_1[i]$ nhỏ hơn, tăng $i$ | 1 |
| 2 | 1 | 2 | 2 | bằng nhau, tăng cả hai | 2 |
| 3 | 2 | hết | 3 | xử lý phần còn lại | 3 |

Kết quả $\{1,2,3\}$.
:::

![Hai danh sách L(data) và L(clean) với hai con trỏ i, j qua ba bước của phép giao; ô xuất được tô.](img/lec-12/posting-merge.svg)

Mỗi bước của hình là một dòng của bảng vết data AND clean; ô tô xanh lục là định danh được xuất.

::: algorithm Thuật toán 12.37 (Trộn hai danh sách đã xếp)
**Đầu vào.** Hai danh sách $L_1$, $L_2$ tăng nghiêm ngặt; phép toán $\cap$, $\cup$ hoặc $\setminus$.

**Đầu ra.** $L_1\cap L_2$, $L_1\cup L_2$ hoặc $L_1\setminus L_2$, tăng nghiêm ngặt.

**Giả thiết.** Mỗi danh sách lưu liền nhau trên đĩa, đọc tuần tự.

**Các bước.**

1. Đặt $i\leftarrow1$, $j\leftarrow1$.
2. Trong khi cả hai danh sách còn phần tử, so $L_1[i]$ với $L_2[j]$:
   - *bằng nhau:* với $\cap$, $\cup$ xuất $L_1[i]$; với $\setminus$ bỏ qua; tăng cả $i$ và $j$;
   - *$L_1[i]$ nhỏ hơn:* với $\cup$, $\setminus$ xuất $L_1[i]$; tăng $i$;
   - *$L_2[j]$ nhỏ hơn:* với $\cup$ xuất $L_2[j]$; tăng $j$.
3. *Xử lý phần còn lại:* với $\cup$ xuất phần còn lại của cả hai danh sách; với $\setminus$ xuất phần còn lại của $L_1$.

**Dừng.** Mỗi lần lặp tăng ít nhất một con trỏ.

**Chi phí.** $b_1$, $b_2$ là số khối của hai danh sách.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 2, so sánh | $\le\lvert L_1\rvert+\lvert L_2\rvert$ | 1 phép so sánh | $\le\lvert L_1\rvert+\lvert L_2\rvert$ |
| đọc hai danh sách | 2 danh sách | $t_S$ và $b_k\,t_T$ | $2t_S+(b_1+b_2)\,t_T$ |
:::

::: proposition Mệnh đề 12.38 (Tính đúng và chi phí của phép trộn)
**Giả thiết.** $L_1$, $L_2$ tăng nghiêm ngặt, lưu liền nhau trong $b_1$, $b_2$ khối.

**Kết luận.** Thuật toán 12.37 cho đúng kết quả, tăng nghiêm ngặt, sau nhiều nhất $\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh, với $2t_S+(b_1+b_2)\,t_T$ thời gian đọc.
:::

::: proof
Chứng minh bằng bất biến của bước 2: (i) mọi phần tử đứng trước vị trí $i$ của $L_1$ và trước vị trí $j$ của $L_2$ nhỏ hơn $\min(L_1[i],L_2[j])$; (ii) các phần tử đó đã được xuất khi và chỉ khi thuộc kết quả, mỗi giá trị một lần, theo thứ tự tăng.

**Khởi tạo.** Với $i=j=1$, không có phần tử nào đứng trước.

**Duy trì.** Trường hợp *bằng nhau*: $u=L_1[i]=L_2[j]$ thuộc cả hai danh sách; vì hai danh sách tăng nghiêm ngặt, $u$ không xuất hiện lại ở vị trí sau, nên không bị xuất hai lần. Trường hợp *$L_1[i]$ nhỏ hơn*: các phần tử của $L_2$ từ $j$ trở đi không nhỏ hơn $L_2[j]>u=L_1[i]$, các phần tử trước $j$ nhỏ hơn $u$ theo (i), nên $u\notin L_2$, và $u$ được xuất đúng với $\cup$, $\setminus$. Trường hợp còn lại đối xứng. Phần tử vừa vượt qua nhỏ hơn hai phần tử mới đang chỉ, nên (i) được giữ.

**Kết thúc.** Khi một danh sách hết, theo (i) mọi phần tử còn lại của danh sách kia không thuộc danh sách đã hết; bước 3 xuất chúng đúng với $\cup$ và $\setminus$.

**Chi phí.** Mỗi phép so sánh tăng ít nhất một con trỏ; mỗi danh sách đọc tuần tự với một lần định vị. $\square$
:::

Ở Ví dụ 12.23, mỗi danh sách hai định danh nằm trong một khối, nên $b_1=b_2=1$ và phép trộn data AND clean đọc trong $2\cdot4+2\cdot0{,}1=8{,}2$ ms.

<!-- note-topic-id: lec-12-topic-14 -->
### 4.3 Ít nhất $k$ trong $q$ từ khóa

Truy vấn "tài liệu chứa ít nhất $k$ trong $q$ từ khóa" cần trộn $q$ danh sách có tổng độ dài $T$. Khi $q$ danh sách cùng dài $T/q$, trộn lần lượt từng danh sách vào một danh sách đếm tốn tới $T(q+1)/2$ phép so sánh: trước lần trộn thứ $i$, danh sách đếm dài tối đa $(i-1)T/q$, nên lần trộn đó tốn tối đa $iT/q$ phép so sánh theo Mệnh đề 12.38. Một đống nhỏ nhất chứa một phần tử của từng danh sách trộn cả $q$ danh sách trong một lượt.

::: example Ví dụ 12.24 (Ba từ khóa, $k=2$)
**Dữ kiện.** $L(\text{data})=[1,2]$, $L(\text{clean})=[1,3]$, $L(\text{base})=[2,3]$; $q=3$, $k=2$.

| Đống (định danh, danh sách) | Lấy ra | Đếm | Xuất |
|---|---|---|---|
| (1, data), (1, clean), (2, base) | 1 từ data, 1 từ clean | 2 | 1 |
| (2, data), (2, base), (3, clean) | 2 từ data, 2 từ base | 2 | 2 |
| (3, clean), (3, base) | 3 từ clean, 3 từ base | 2 | 3 |

Kết quả $\{1,2,3\}$.
:::

![Đống nhỏ nhất giữ phần tử đầu của ba danh sách data, clean, base; hai phần tử bằng 1 được lấy ra cùng nhau, bộ đếm ghi 2.](img/lec-12/kofq-heap.svg)

Hình là dòng đầu của bảng vết: đống giữ một phần tử của mỗi danh sách.

::: algorithm Thuật toán 12.39 (Ít nhất $k$ trong $q$ danh sách bằng đống)
**Đầu vào.** $q$ danh sách đảo $L(x_1),\ldots,L(x_q)$ tăng nghiêm ngặt; số nguyên $1\le k\le q$. Đặt $T=\sum_i\lvert L(x_i)\rvert$.

**Đầu ra.** Các định danh có mặt trong ít nhất $k$ danh sách, theo thứ tự tăng.

**Giả thiết.** Mỗi danh sách lưu liền nhau trên đĩa; đống nhỏ nhất theo định danh.

**Các bước.**

1. *Khởi tạo đống:* vun đống từ phần tử đầu của mỗi danh sách khác rỗng, kèm chỉ số danh sách.
2. Trong khi đống khác rỗng:
   - *lấy ra:* đặt $u\leftarrow$ định danh nhỏ nhất của đống và đếm $\leftarrow0$; trong khi đỉnh đống có định danh $u$, lấy đỉnh ra, tăng đếm 1 và *đẩy phần tử kế* của danh sách của nó vào đống, nếu còn;
   - *xuất:* nếu đếm $\ge k$, xuất $u$.

**Dừng.** Mỗi lần lấy ra bớt một phần tử chưa xử lý trong $T$ phần tử.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| 1, khởi tạo | 1 lần vun đống, $\le q$ phần tử | $O(q)$ | $O(q)$ |
| 2, lấy ra, đẩy | $T$ | $O(\log(q+1))$ | $O(T\log(q+1))$ |
| đọc danh sách | $q$ danh sách | $t_S$ và $b_i\,t_T$ | $q\,t_S+\sum_ib_i\,t_T$ |
:::

::: proposition Mệnh đề 12.40 (Tính đúng và chi phí khi trộn bằng đống)
**Giả thiết.** Như Thuật toán 12.39.

**Kết luận.** Thuật toán xuất đúng các định danh có mặt trong ít nhất $k$ danh sách, theo thứ tự tăng, với $O(q+T\log(q+1))$ phép toán và thời gian đọc $q\,t_S+\sum_ib_i\,t_T$.
:::

::: proof
Chứng minh bằng bất biến: đống chứa đúng phần tử nhỏ nhất chưa lấy ra của mỗi danh sách còn phần tử.

**Khởi tạo.** Bước *khởi tạo đống* đưa vào phần tử đầu của mỗi danh sách khác rỗng.

**Duy trì.** Mỗi lần *lấy ra* một phần tử của danh sách $\ell$, bước *đẩy phần tử kế* đưa vào phần tử kế của $\ell$, tức phần tử đầu của phần còn lại của $\ell$; các danh sách khác không đổi.

**Đếm đúng.** Theo bất biến và vì mỗi danh sách tăng, đỉnh đống bé nhất trong mọi phần tử còn lại của $q$ danh sách, nên các định danh ra theo thứ tự không giảm. Khi $u$ ra lần đầu, mọi phần tử nhỏ hơn $u$ đã ra, nên mỗi danh sách chứa $u$ (đúng một lần, vì tăng nghiêm ngặt) có $u$ đứng đầu phần còn lại, tức $u$ nằm trong đống. Vậy bước *lấy ra* đếm đúng số danh sách chứa $u$.

**Kết thúc.** Đống rỗng khi mọi danh sách đã hết, tức mọi định danh đã được lấy ra và xét đúng một lần.

**Chi phí.** Mỗi trong $T$ phần tử vào và ra khỏi đống đúng một lần, mỗi lần $O(\log(q+1))$, cộng $O(q)$ cho vun đống. $\square$
:::

::: exercise Bài tập 12.4 (Tính bitmap tồn tại; Silberschatz và cộng sự 2019, Chương 14, Exercises, bài 14.24, tr. 683)
Bitmap tồn tại có một bit cho mỗi vị trí bản ghi, bằng 1 nếu bản ghi tồn tại và bằng 0 nếu vị trí đó không có bản ghi, chẳng hạn vì bản ghi đã bị xóa.

- (a) Chỉ ra cách tính bitmap tồn tại từ các bitmap khác.
- (b) Bảo đảm cách tính vẫn đúng khi thuộc tính có giá trị rỗng, bằng cách dùng một bitmap cho giá trị rỗng.
:::

::: hint
Mỗi bản ghi tồn tại có đúng một giá trị, hoặc giá trị rỗng, trên thuộc tính $A$.
:::

::: solution
**Câu (a).** Lấy Bitmap Index trên một thuộc tính $A$ bất kỳ, gồm các bitmap $B_{a_1},\ldots,B_{a_k}$, và đặt $E=B_{a_1}\vee\cdots\vee B_{a_k}$. Một bản ghi tồn tại có đúng một giá trị trên $A$, nên bit của nó bằng 1 trong đúng một bitmap và bằng 1 trong $E$. Một vị trí không có bản ghi có bit 0 trong mọi bitmap, nên bit 0 trong $E$.

**Câu (b).** Khi $A$ có giá trị rỗng, bản ghi có $A$ rỗng có bit 0 trong mọi $B_{a_i}$ và bị cách tính ở câu (a) coi là không tồn tại. Thêm bitmap $B_{\text{null}}$ cho giá trị rỗng:
$$
E=B_{a_1}\vee\cdots\vee B_{a_k}\vee B_{\text{null}}.
$$
Mỗi bản ghi tồn tại có bit 1 trong đúng một bitmap của vế phải, nên lập luận của câu (a) đúng trở lại.

**Kiểm tra lại.** Với bảy bitmap khoa của Ví dụ 12.20, OR của chúng là `111111111111`, đúng $E$ khi không bản ghi nào bị xóa.
:::

**Câu hỏi tự kiểm tra.**

1. Cho $L_1=[1,2,2,5]$, không tăng nghiêm ngặt, và $L_2=[2,5]$. Chạy Thuật toán 12.37 với phép $\cup$ và chỉ ra chỗ trong chứng minh Mệnh đề 12.38 dùng tính tăng nghiêm ngặt mà kết quả này vi phạm.
2. Ở Ví dụ 12.21(c), giả sử không bản ghi nào bị xóa nhưng khoa của bản ghi 4 là rỗng, với $B_{\text{null}}$ = `000100000000`. Tính kết quả của truy vấn "không thuộc Comp. Sci." theo bước 3 của Thuật toán 12.33 và đếm số bản ghi.

::: solution Lời giải câu hỏi tự kiểm tra
1. So 1 với 2: xuất 1, tăng $i$. So 2 với 2: bằng nhau, xuất 2, tăng cả hai. So 2 với 5: xuất 2, tăng $i$. So 5 với 5: xuất 5. Kết quả $[1,2,2,5]$ xuất 2 hai lần và không tăng nghiêm ngặt. Chứng minh dùng tính tăng nghiêm ngặt ở trường hợp *bằng nhau*: $u$ không xuất hiện lại ở vị trí sau, điều mà $L_1$ ở đây vi phạm.
2. Khi không xóa bản ghi nào, $E$ = `111111111111`. Bù Comp. Sci. là `011111011101`; AND với $E$ không đổi; bù $B_{\text{null}}$ là `111011111111`; AND được `011011011101`, 8 bản ghi. Không có bước AND với $\overline{B_{\text{null}}}$, bản ghi 4 với khoa rỗng sẽ bị trả, thành 9 bản ghi.
:::

Mỗi cấu trúc trên chỉ rẻ cho một loại điều kiện: Bitmap Index trên khóa của bảng đăng ký học cần $10^4$ bitmap, mỗi bitmap $10^4$ bit, còn chỉ mục băm đọc mọi thùng cho một truy vấn khoảng.

<!-- note-topic-id: lec-12-topic-15 -->
## 5. Chọn cấu trúc theo loại truy vấn

Chúng ta so các cấu trúc của Mục 2–4 trên bảng đăng ký học, với mốc là lượt quét 44 ms.

| Loại truy vấn | Cấu trúc | Chi phí | Giả thiết không được bỏ |
|---|---|---|---|
| điểm: một giá trị trên khóa | B+-Tree; chỉ mục băm | $h_i+1$ khối; $1+c$ khối | băm đều; chỉ mục băm trong bộ nhớ hoặc hệ hỗ trợ băm trên đĩa |
| khoảng | B+-Tree | $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút, cộng $t_S+b\,t_T$ khi phân cụm | tệp xếp theo khóa của chỉ mục; nếu không, $m$ nhỏ |
| nhiều điều kiện, thuộc tính ít giá trị | Bitmap Index | $\lceil n_r/w\rceil$ phép toán mỗi AND, OR | ít giá trị khác nhau; bản ghi đánh số liên tiếp |
| từ khóa | chỉ mục đảo | $q$ lần tra từ điển, cộng $q\,t_S+\sum_ib_i\,t_T$ | danh sách lưu liền nhau, xếp theo định danh |
| khớp phần lớn quan hệ | quét tuyến tính | $t_S+b_r\,t_T$ | số bản ghi khớp lớn |

![Mô hình chi phí đọc khối dẫn tới bốn cấu trúc, mỗi nhánh ghi loại truy vấn và chi phí; ô quét tuyến tính ghi 44 ms cho bảng 400 khối.](img/lec-12/structure-costs.svg)

Nhánh B+-Tree của hình ứng với hai dòng đầu của bảng, nhánh chỉ mục băm với dòng đầu, hai nhánh còn lại với dòng thứ ba và thứ tư; ô quét là dòng cuối.

**Câu hỏi tự kiểm tra.**

1. Hệ đăng ký cần ba truy vấn trên bảng đăng ký học: (a) bản ghi có khóa chính cho trước; (b) mọi bản ghi của một sinh viên, tức các bản ghi có `ID` cho trước, kèm số nút B+-Tree tối đa phải đọc khi sinh viên có 8 bản ghi; (c) các bản ghi thỏa đồng thời một điều kiện trên `semester` và một điều kiện trên `grade`, hai thuộc tính chỉ có vài giá trị. Chọn cấu trúc cho từng truy vấn và nêu một giả thiết làm lựa chọn đó hỏng.

::: solution Lời giải câu hỏi tự kiểm tra
1. (a) B+-Tree phân cụm trên khóa chính: 5 khối, $20{,}5$ ms, hay $8{,}2$ ms nếu bộ đệm giữ ba mức trên; chỉ mục băm (1 thùng) chỉ là lựa chọn khi chỉ mục nằm trong bộ nhớ hoặc hệ hỗ trợ băm trên đĩa, và hỏng khi hàm băm lệch (Nhận xét 12.26). (b) `ID` là thành phần đầu của khóa chính, nên các bản ghi của một sinh viên nằm liền nhau: truy vấn khoảng trên B+-Tree phân cụm, với 8 bản ghi đọc nhiều nhất $4+\lfloor8/10\rfloor+1=5$ nút, cộng $t_S+2t_T$ cho tối đa 2 khối bản ghi liền nhau (Mệnh đề 12.17(c)); hỏng khi chỉ mục không phân cụm và sinh viên có hơn 6 bản ghi (Nhận xét 12.19). (c) Bitmap Index trên hai thuộc tính: 2 khối bitmap, 313 phép toán cho phép AND; hỏng khi thuộc tính có nhiều giá trị (Nhận xét 12.35).
:::

Mọi số trên tính cho đĩa từ. Trên SSD với $t_S\approx0{,}09$ ms, $t_T\approx0{,}01$ ms (Silberschatz và cộng sự 2019, tr. 693), quét 400 khối tốn $4{,}09$ ms, tìm nhị phân $9\cdot0{,}1=0{,}9$ ms, và chỉ mục không phân cụm rẻ hơn quét khi $(4+m)\cdot0{,}1\le4{,}09$, tức tới $m=36$ thay cho $m=6$.

<!-- note-topic-id: lec-12-topic-16 -->
<!-- note-collapsed -->
## Đọc thêm: Xóa trên B+-Tree, B-Tree và băm tuyến tính

### Xóa trên B+-Tree

Trên cây sau Ví dụ 12.13 ($n=4$), phép xóa đi tới lá và bỏ khóa. Nút thiếu được **gộp** (coalesce) với một nút anh em kề khi cả hai vừa một nút, và khóa phân cách ở cha bị bỏ; nếu không, nút thiếu được **phân phối lại** (redistribute): mượn một khóa hay một con của anh em và sửa khóa phân cách.

- **Xóa Srinivasan.** Lá [Wu] còn 1 khóa, dưới mức tối thiểu 2. Gộp với [Mozart, Singh] thành [Mozart, Singh, Wu]. Nút [Srinivasan] còn 1 con; anh em [Califieri | Einstein | Gold] có 4 con, gộp sẽ thành 5 con, nên phân phối lại: lá [Gold, Katz, Kim] chuyển sang nút phải [Mozart], và khóa phân cách ở gốc thành Gold.
- **Xóa tiếp Singh, Wu rồi Gold.** Sau khi xóa Singh và Wu, lá [Mozart] thiếu khóa và mượn Kim của lá anh em [Gold, Katz, Kim]; xóa Gold gộp hai lá rồi gộp hai nút trong, gốc còn một con bị bỏ và cây thấp đi một mức.

### B-Tree, nạp hàng loạt và băm tuyến tính

- **B-Tree** lưu mỗi khóa đúng một lần, nút trong mang cả con trỏ bản ghi; nút trong chứa ít con hơn nên cây cao hơn.
- **Nạp hàng loạt** (bulk loading) xếp các mục theo khóa bằng sắp xếp ngoài rồi dựng cây từ lá lên, mỗi mức ghi tuần tự, thay cho một lần đọc và một lần ghi ngẫu nhiên cho mỗi mục khi chèn từng mục.
- **Băm tuyến tính** (linear hashing) tăng số thùng từng thùng một, không cần bảng địa chỉ nhân đôi.

<!-- note-topic-id: lec-12-topic-17 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 12.1 (Hệ đăng ký môn học)
**Bài toán.** Giờ cao điểm có 100 truy vấn mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính trên bảng đăng ký học ($b_r=400$ khối) trên đĩa từ, $t_S=4$ ms, $t_T=0{,}1$ ms.

**Mô hình và giả thiết.** B+-Tree phân cụm bậc $n=20$ trên khóa chính, $h_i=4$ (Ví dụ 12.12). Mệnh đề 12.17(b) giả sử bộ đệm rỗng; Nhận xét 12.18 bỏ giả thiết đó khi bộ đệm giữ ba mức trên.

**Áp dụng và chi phí.** Thời gian đĩa cho 100 truy vấn của một giây:

- quét: $100\cdot44=4\,400$ ms, vượt 1 000 ms có trong một giây;
- B+-Tree, không bộ đệm: $100\cdot20{,}5=2\,050$ ms, vẫn vượt;
- B+-Tree, ba mức trên nằm trong bộ đệm: $100\cdot8{,}2=820$ ms, vừa trong một giây.

**Giới hạn.** Cả bảng chỉ chiếm $400\cdot4$ KB, khoảng $1{,}6$ MB; khi bộ đệm giữ được cả bảng, không truy vấn nào đọc đĩa.
:::

::: application Tình huống 12.2 (Chỉ mục không phân cụm khi nhiều bản ghi khớp)
**Bài toán.** Bảng đăng ký học có B+-Tree không phân cụm bậc $n=20$, cao $h_i=4$, trên `grade` (khóa làm duy nhất bằng con trỏ bản ghi). Điều kiện `grade` bằng một điểm phổ biến khớp $m=2\,000$ bản ghi rải trên các khối.

**Mô hình và giả thiết.** Chỉ mục đọc ít nhất $h_i=4$ nút và nhiều nhất $4+\lfloor2\,000/\lceil19/2\rceil\rfloor+1=205$ nút (Mệnh đề 12.17(c)), và mỗi bản ghi khớp lấy qua chỉ mục tốn một lần định vị riêng. Giả thiết "$m$ nhỏ" của Nhận xét 12.19, tức $m\le6$ trên bảng này, bị vi phạm.

**Áp dụng và chi phí.** Qua chỉ mục: ít nhất $(4+2\,000)\cdot4{,}1=8\,216{,}4$ ms, nhiều nhất $(205+2\,000)\cdot4{,}1=9\,040{,}5$ ms; quét: 44 ms. Chỉ mục chậm hơn quét ít nhất $8\,216{,}4/44\approx187$ lần.

**Giới hạn.** Xếp các con trỏ theo số khối trước khi đọc thì mỗi khối chỉ đọc một lần, nhiều nhất $\min(m,b_r)=400$ khối: $400\cdot4{,}1=1\,640$ ms, vẫn chậm hơn quét.
:::

<!-- note-topic-id: lec-12-topic-18 -->
## Tóm tắt chương

- Thời gian đọc $b$ khối với $S$ lần định vị là $b\,t_T+S\,t_S$; quét tốn $t_S+b_r\,t_T$, tìm nhị phân tốn tối đa $\lceil\log_2(b_r+1)\rceil(t_S+t_T)$ (Định nghĩa 12.3, Mệnh đề 12.7).
- B+-Tree bậc $n\ge4$ với $N\ge2$ khóa có $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (Định lý 12.14).
- Truy vấn điểm đọc $h_i+1$ khối; truy vấn khoảng đọc tối đa $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút (Mệnh đề 12.17).
- Phép chèn giữ B+-Tree, đọc $h_i$ nút và ghi tối đa $2h_i+1$ nút (Mệnh đề 12.21, 12.22).
- Băm tĩnh đọc $1+c$ khối; với băm đều và $n_B=(n_r/f_r)(1+d)$, mỗi thùng chứa kỳ vọng $f_r/(1+d)<f_r$ bản ghi (Mệnh đề 12.25).
- Băm mở rộng giữ $2^{g-g_j}$ mục trỏ tới thùng $j$; tra cứu đọc 1 thùng, mỗi lần tách băm lại tối đa $f_r$ bản ghi (Mệnh đề 12.29, 12.30).
- Bitmap Index trên thuộc tính $n_A$ giá trị dùng $n_A\,n_r$ bit, thêm $n_r$ bit cho bitmap tồn tại $E$; AND, OR tốn $\lceil n_r/w\rceil$ phép toán; NOT là $\overline{B_a}\wedge E$ (Thuật toán 12.33, Mệnh đề 12.34).
- Trộn hai danh sách đảo tốn tối đa $\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh; ít nhất $k$ trong $q$ từ khóa tốn $O(q+T\log(q+1))$ phép toán (Mệnh đề 12.38, 12.40).

**Câu hỏi ôn cuối chương.**

1. Bảng đăng ký học nhận chủ yếu truy vấn điểm trên khóa, thỉnh thoảng truy vấn khoảng, và tăng gấp mười trong một năm. So sánh B+-Tree phân cụm, băm tĩnh 480 thùng và băm mở rộng theo số khối đọc cho truy vấn điểm, khả năng trả lời truy vấn khoảng và chi phí khi bảng tăng.
2. Bảng đăng ký học tăng lên $n_r=100\,000$ bản ghi trên $4\,000$ khối, và máy dùng từ 64 bit. Truy vấn "học kỳ bằng một giá trị và điểm chữ bằng một giá trị" dùng Bitmap Index trên hai thuộc tính. Tính số khối bitmap phải đọc, thời gian đọc khi mỗi bitmap lưu liền nhau, và số phép AND trên từ máy, rồi so với quét.

::: solution Lời giải câu hỏi ôn cuối chương
1. Truy vấn điểm: B+-Tree 5 khối ($20{,}5$ ms), băm tĩnh $1+c$ khối, băm mở rộng 1 thùng. Với $100\,000$ bản ghi, băm tĩnh 480 thùng chứa trung bình $100\,000/480\approx208{,}3$ bản ghi mỗi thùng, tức chuỗi $\lceil208{,}3/25\rceil=9$ khối; băm mở rộng chỉ tách thùng tràn; B+-Tree cao nhiều nhất $\lceil\log_{10}10^5\rceil=5$ theo Định lý 12.14, tức thêm nhiều nhất một khối mỗi truy vấn điểm. Chỉ B+-Tree trả lời truy vấn khoảng mà không đọc mọi thùng, và phần lớn hệ chỉ dùng B+-Tree cho chỉ mục trên đĩa, nên chọn B+-Tree phân cụm.
2. Mỗi bitmap $100\,000$ bit $=12\,500$ byte, chiếm $\lceil12\,500/4\,096\rceil=4$ khối; hai bitmap: 8 khối với 2 lần định vị, $2\cdot4+8\cdot0{,}1=8{,}8$ ms. AND tốn $\lceil100\,000/64\rceil=1\,563$ phép toán. Quét $4\,000$ khối tốn $4+4\,000\cdot0{,}1=404$ ms.
:::

<!-- note-topic-id: lec-12-topic-19 -->
## Bài tập củng cố

Các bài tập củng cố của chương nằm trong [tệp bài tập Bài 12](material-viewer.html?doc=materials/lec-12/exercises.md&deck=lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html), cùng gợi ý và lời giải.

<!-- note-topic-id: lec-12-topic-20 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

- Silberschatz, A., Korth, H. F. và Sudarshan, S. (2019). *Database System Concepts*, ấn bản 7, McGraw-Hill.
  - Chương 2, Hình 2.8, tr. 45; §12.3, tr. 565–567; §13.2–13.3, §13.5, tr. 588–606 (đĩa, tệp, bộ đệm): Mục 1.
  - §14.1–14.3, tr. 623–650 (chỉ mục có thứ tự, B+-Tree, xóa, khóa không duy nhất); §14.4.4–14.4.5, tr. 653–656 (B-Tree, nạp hàng loạt): Mục 2, vùng đọc thêm.
  - §15.2–15.3, tr. 692–700 (chi phí phép chọn, SSD); §15.5.3, tr. 704–708; Note 15.1, tr. 721 (trộn danh sách): Mục 1, 2, 4, 5.
  - §14.5, §14.9, §24.3, §24.5, tr. 658–672, 1183–1203 (băm, bitmap): Mục 3, Mục 4.1.
  - Các bài 12.7, 14.7, 24.15, 14.24 của sách: Bài tập 12.1–12.4.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. Chương 2 (bất biến vòng lặp), Chương 18 (B-Tree).

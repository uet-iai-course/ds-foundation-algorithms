# Bài tập Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

Các bài tập củng cố 12.5–12.18 dưới đây lấy từ bài tập cuối các Chương 10, 13, 14, 15 và 24 của Silberschatz, Korth và Sudarshan, *Database System Concepts*, ấn bản 7 (2019), kèm gợi ý và lời giải. Mọi số hiệu Định nghĩa, Định lý, Mệnh đề, Nhận xét, Thuật toán, Ví dụ và Tình huống 12.k là của [ghi chú Bài 12](material-viewer.html?doc=materials/lec-12/lecture-note.md&deck=lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html), nơi Bài tập 12.1–12.4 đứng ngay sau các mục; ký hiệu dùng như trong bảng ký hiệu của ghi chú. Bài tập 12.10 và 12.14 dùng cây dựng ở Bài tập 12.9, Bài tập 12.12 dùng cấu trúc dựng ở Bài tập 12.11, Bài tập 12.8 dùng kết luận của Bài tập 12.5. Bài tập 12.13 dùng bảng giảng viên của Ví dụ 12.1. Bốn bài 12.9, 12.11, 12.13 và 12.15 là bài tập trên lớp (recitation) của [bộ trang chiếu Bài 12](lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html). Bài tập xếp theo ba mức.

## Mục tiêu và bài tập

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong tệp này |
|---|---|---|
| 1. Tính thời gian đọc khối (block) của quét tuyến tính (linear search) và tìm nhị phân (binary search), tách số lần truyền khối (block transfer) và số lần định vị (seek) (Mục 1, 2) | 12.1 | 12.14, 12.16 |
| 2. Thực hiện tra cứu, kể cả truy vấn khoảng (range query), và chèn trên B+-Tree, chứng minh cận chiều cao của nó (Mục 2) | 12.2 | 12.5, 12.9, 12.10, 12.14, 12.16, 12.17 |
| 3. Thực hiện chèn trên băm tĩnh (static hashing) và băm mở rộng (extendable hashing), chứng minh bất biến của bảng địa chỉ thùng (bucket address table) (Mục 3) | 12.3 | 12.6, 12.7, 12.11, 12.12 |
| 4. Tính giao, hợp, hiệu của các tập định danh bằng phép trộn (merge), phép toán trên chỉ mục bitmap (Bitmap Index) và danh sách đảo (inverted list, posting list), kèm chi phí (Mục 4, 5) | 12.4 | 12.13, 12.15, 12.18 |
| 5. Chọn B+-Tree, chỉ mục băm, chỉ mục bitmap hay chỉ mục đảo cho một loại truy vấn và nêu giả thiết làm lựa chọn đó hỏng (Mục 6) | — | 12.8, 12.16, 12.17 |

## Mức nhận biết

::: exercise Bài tập 12.5 (Hai chỉ mục phân cụm trên một quan hệ; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.2, tr. 679)
Xét một quan hệ $r$ và các khóa tìm kiếm khác nhau của $r$.

- (a) Xác định số chỉ mục phân cụm (clustering index) lớn nhất, trên các khóa tìm kiếm khác nhau, mà $r$ có thể có trong trường hợp tổng quát.
- (b) Giải thích kết luận ở câu (a).
:::

::: hint
Theo Định nghĩa 12.9, chỉ mục trên $A$ là chỉ mục phân cụm khi tệp dữ liệu là tệp tuần tự theo chính $A$.
:::

::: solution
**Câu (a).** Một. Trong trường hợp tổng quát, một quan hệ lưu trong một tệp có nhiều nhất một chỉ mục phân cụm; với hai khóa tìm kiếm khác nhau $A$, $B$, không thể có đồng thời chỉ mục phân cụm trên $A$ và chỉ mục phân cụm trên $B$.

**Câu (b).** Theo Định nghĩa 12.9, chỉ mục trên $A$ phân cụm khi tệp xếp các bản ghi theo $A$ tăng dần, trong mỗi khối và từ khối này sang khối kế tiếp (Định nghĩa 12.2); chỉ mục trên $B$ phân cụm khi tệp xếp theo $B$. Một tệp có một thứ tự vật lý duy nhất. Hai thứ tự theo $A$ và theo $B$ thường khác nhau, nên tệp không thể tuần tự theo cả hai.

Bảng giảng viên của Ví dụ 12.1, lưu thành tệp tuần tự theo `ID` ở Ví dụ 12.2. Đọc theo thứ tự đó, dãy `dept_name` là Comp. Sci., Finance, Music, Physics, History, …, không tăng, vì Physics đứng trước History. Vì vậy chỉ mục trên `ID` là chỉ mục phân cụm, còn chỉ mục trên `dept_name` là chỉ mục không phân cụm.

Hai chỉ mục phân cụm chỉ có được trong hai trường hợp:

- thứ tự theo $A$ trùng thứ tự theo $B$ trên mọi bản ghi của $r$, điều mà một lần chèn sau có thể phá;
- quan hệ được lưu hai lần, một bản xếp theo $A$ và một bản xếp theo $B$, tốn gấp đôi chỗ và mỗi lần cập nhật phải ghi cả hai bản.

**Kiểm tra lại.** Theo Nhận xét 12.11, chỉ mục không phân cụm trên `dept_name` có mục Comp. Sci. trỏ tới ba bản ghi ở khối 1, 3, 4: các bản ghi cùng khoa không nằm liền nhau, đúng với việc tệp không tuần tự theo `dept_name`.
:::

::: exercise Bài tập 12.6 (Nguyên nhân tràn thùng; Silberschatz và cộng sự 2019, Chương 24, Exercises, bài 24.13, tr. 1206)
Xét một chỉ mục băm (Định nghĩa 12.23).

- (a) Nêu các nguyên nhân gây tràn thùng (bucket overflow).
- (b) Nêu các cách giảm số lần tràn thùng.
:::

::: hint
Xét Định nghĩa 12.23 và Nhận xét 12.26.
:::

::: solution
**Câu (a).** Có hai nguyên nhân:

- thiếu thùng: khi $n_B<n_r/f_r$, tổng sức chứa $n_B f_r$ của các thùng nhỏ hơn số bản ghi $n_r$;
- phân phối lệch (skew): nhiều bản ghi trùng giá trị khóa, hoặc hàm băm dồn nhiều giá trị khóa khác nhau vào ít thùng (Nhận xét 12.26).

**Câu (b).** Có ba cách:

- chọn $n_B=(n_r/f_r)(1+d)$ với hệ số dự phòng $d>0$ (Định nghĩa 12.23), như $d=0{,}2$ ở Ví dụ 12.17;
- chọn hàm băm rải đều các giá trị khóa đang có lên các thùng;
- khi tệp lớn dần, dùng băm mở rộng thay cho số thùng cố định.

Tràn do nhiều bản ghi trùng giá trị khóa không tránh được bằng hàm băm, vì các bản ghi đó luôn vào cùng một thùng; chuỗi tràn xử lý trường hợp này.

**Kiểm tra lại.** Ở Ví dụ 12.16, $n_B f_r=8\cdot2=16\ge12$, nên thùng 5 tràn vì phân phối lệch, không vì thiếu thùng; thùng 4 rỗng trong khi thùng 5 nhận 4 bản ghi.
:::

::: exercise Bài tập 12.7 (Tìm khối trong bộ đệm; Silberschatz và cộng sự 2019, Chương 13, Practice Exercises, bài 13.5, tr. 619)
Hệ cơ sở dữ liệu cần biết nhanh một khối có nằm trong bộ đệm (buffer) hay không, và nếu có thì nằm ở đâu trong bộ đệm. Bộ đệm của hệ cơ sở dữ liệu rất lớn.

- (a) Chọn một cấu trúc dữ liệu trong bộ nhớ cho việc này.
- (b) Giải thích vì sao cấu trúc đó vẫn tra cứu nhanh khi bộ đệm rất lớn.
:::

::: hint
Khóa tra cứu là định danh của khối, gồm tệp và số khối trong tệp, và mỗi lần tra cứu là một truy vấn điểm.
:::

::: solution
Gọi $M$ là số **khung** (frame) của bộ đệm, mỗi khung chứa một khối.

**Câu (a).** Dùng một bảng băm dùng chuỗi trong bộ nhớ:

- khóa là định danh khối (tệp, số khối);
- giá trị là số khung đang chứa khối đó;
- khi một khối được nạp vào bộ đệm, chèn cặp (định danh, khung); khi khối bị đẩy ra, xóa cặp đó.

Khối không có trong bảng là khối không nằm trong bộ đệm.

**Câu (b).** Bảng có nhiều nhất $M$ khóa. Chọn số thùng $n_B$ tỉ lệ với $M$, chẳng hạn $n_B=M$. Theo kết quả về bảng băm dùng chuỗi, với băm đều, mỗi thùng chứa kỳ vọng $M/n_B=1$ khóa, nên tra cứu, chèn và xóa tốn thời gian kỳ vọng hằng số, không tăng theo $M$. Cả bảng nằm trong bộ nhớ, nên không tốn lần truyền khối nào.

**Kiểm tra lại.** Khi bộ đệm tăng gấp đôi lên $2M$ khung và số thùng tăng theo thành $2M$, hệ số tải vẫn là $2M/(2M)=1$ khóa mỗi thùng, nên thời gian tra kỳ vọng không đổi. Tìm nhị phân trên danh sách định danh đã xếp thì tốn tới $\lceil\log_2(M+1)\rceil$ phép so, tăng thêm 1 khi $M$ tăng gấp đôi.
:::

::: exercise Bài tập 12.8 (Chỉ mục trên mọi thuộc tính; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.1, tr. 679)
Chỉ mục làm phép xử lý truy vấn nhanh hơn. Giải thích vì sao tạo chỉ mục trên mọi thuộc tính và mọi tổ hợp thuộc tính có thể dùng làm khóa tìm kiếm thường là một lựa chọn tồi.
:::

::: hint
Xét điều phải làm với mỗi chỉ mục khi một bản ghi được chèn, xóa hay sửa.
:::

::: solution
Gọi $k$ là số chỉ mục B+-Tree của quan hệ $r$, mỗi cây cao $h_i$.

**Chi phí cập nhật.** Mỗi lần chèn một bản ghi vào $r$, mọi chỉ mục phải nhận thêm một mục. Theo Mệnh đề 12.22, mỗi phép chèn vào một B+-Tree đọc $h_i$ nút và ghi từ 1 tới $2h_i+1$ nút, nên $k$ chỉ mục tốn ít nhất $k(h_i+1)$ lần truy cập khối, ngoài các lần đọc ghi khối dữ liệu. Xóa bản ghi cũng phải xóa một mục ở mọi chỉ mục. Sửa giá trị một thuộc tính phải sửa mọi chỉ mục có thuộc tính đó trong khóa; khóa chính hiếm khi bị sửa, nhưng các thuộc tính khác thì có.

**Số chỉ mục.** Một quan hệ có $a$ thuộc tính có $2^a-1$ tập thuộc tính khác rỗng. Khóa ghép còn phân biệt thứ tự: B+-Tree trên $(A,B)$ xếp các mục theo $A$ trước, nên các mục cùng giá trị $B$ nằm rải rác, và cây đó không thay được cây trên $(B,A)$ cho điều kiện chỉ trên $B$. Số khóa có thứ tự gồm $j$ thuộc tính phân biệt là $a!/(a-j)!$. Với `instructor`(`ID`, `name`, `dept_name`, `salary`), $a=4$:

- chỉ tính tập thuộc tính: $k=2^4-1=15$;
- tính cả thứ tự: $k=4+12+24+24=64$.

**Chỗ lưu.** Nhiều nhất một chỉ mục là phân cụm (Bài tập 12.5); các chỉ mục còn lại không phân cụm nên phải dày (Nhận xét 12.11), mỗi chỉ mục một mục cho mỗi bản ghi. Vậy $k$ chỉ mục giữ ít nhất $(k-1)\,n_r$ mục; với $k=15$ là ít nhất $14\,n_r$ mục, trong khi tệp dữ liệu có $n_r$ bản ghi.

**Lợi ích giảm dần.** Một truy vấn có điều kiện trên nhiều thuộc tính có thể dùng chỉ mục của một điều kiện để thu hẹp tập bản ghi, rồi kiểm các điều kiện còn lại trên các bản ghi đã đọc. Chỉ mục không phân cụm trên một thuộc tính khớp nhiều bản ghi còn chậm hơn quét (Nhận xét 12.21, Tình huống 12.2). Vì vậy mỗi chỉ mục thêm vào giúp ít truy vấn hơn chỉ mục trước, trong khi chi phí cập nhật và chỗ lưu tăng tuyến tính theo $k$.

Chỉ mục nên tạo cho các thuộc tính và tổ hợp xuất hiện trong điều kiện của các truy vấn thường gặp và chọn lọc, theo bảng chọn cấu trúc ở Mục 6.

**Kiểm tra lại.** $\sum_{j=1}^{4}4!/(4-j)!=4+4\cdot3+4\cdot3\cdot2+4\cdot3\cdot2\cdot1=64$. Với $k=15$ và mỗi cây cao $h_i=3$ như cây của Ví dụ 12.9, mỗi lần chèn tốn ít nhất $15\cdot(3+1)=60$ lần truy cập khối, tức $60\cdot4{,}1=246$ ms trên đĩa từ, so với $2\cdot4{,}1=8{,}2$ ms để đọc và ghi lại một khối dữ liệu.
:::

## Mức tính toán hoặc chứng minh

::: exercise Bài tập 12.9 (Dựng B+-Tree bậc 4 rồi chèn ba khóa; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.3(a) và 14.4(a)–(c), tr. 679–680)
Một B+-Tree ban đầu rỗng, mỗi nút chứa tối đa $n=4$ con trỏ. Các khóa 2, 3, 5, 7, 11, 17, 19, 23, 29, 31 được chèn lần lượt theo thứ tự tăng dần bằng Thuật toán 12.16.

- (a) Dựng cây sau khi chèn đủ mười khóa; ghi cây sau mỗi lần tách nút (node split).
- (b) Chèn 9 vào cây ở câu (a) và ghi cây kết quả.
- (c) Chèn 10 vào cây ở câu (b) và ghi cây kết quả.
- (d) Chèn 8 vào cây ở câu (c) và ghi cây kết quả.
:::

::: hint
Với $n=4$, một lá chứa tối đa $n-1=3$ khóa. Lá nhận khóa thứ tư thì tách: lá cũ giữ $\lceil4/2\rceil=2$ khóa đầu, khóa nhỏ nhất của lá mới được chép lên cha. Nút trong nhận con trỏ thứ năm thì tách với $t=\lceil5/2\rceil=3$, và khóa $K_3$ chuyển lên.
:::

::: solution
Ký hiệu: nút trong viết các khóa cách nhau bởi dấu |, như [5 | 11]; lá viết các khóa cách nhau bởi dấu phẩy, như [2, 3]; mũi tên → đi từ một nút trong tới các con của nó, theo thứ tự con trỏ.

**Câu (a).** Mỗi khóa mới lớn hơn mọi khóa đã có, nên TÌM-LÁ luôn dẫn tới lá cuối của chuỗi lá. Các lần chèn:

- 2, 3, 5: chèn vào lá gốc, được [2, 3, 5].
- 7: lá tạm [2, 3, 5, 7] có 4 khóa. TÁCH-LÁ: [2, 3] và [5, 7], chép 5. Gốc là lá, nên gọi TẠO-GỐC-MỚI. Cây: [5] → [2, 3], [5, 7].
- 11: lá thành [5, 7, 11].
- 17: lá tạm [5, 7, 11, 17]. TÁCH-LÁ: [5, 7] và [11, 17], chép 11; gốc nhận 11. Cây: [5 | 11] → [2, 3], [5, 7], [11, 17].
- 19: lá thành [11, 17, 19].
- 23: lá tạm [11, 17, 19, 23]. TÁCH-LÁ: [11, 17] và [19, 23], chép 19; gốc thành [5 | 11 | 19] với 4 con, không vượt $n=4$. Cây: [5 | 11 | 19] → [2, 3], [5, 7], [11, 17], [19, 23].
- 29: lá thành [19, 23, 29].
- 31: lá tạm [19, 23, 29, 31]. TÁCH-LÁ: [19, 23] và [29, 31], chép 29.

Khi chèn 31, gốc nhận 29 và có 5 con trỏ $P_1,\ldots,P_5$ trỏ tới [2, 3], [5, 7], [11, 17], [19, 23], [29, 31], cùng 4 khóa $K_1,\ldots,K_4=5,11,19,29$, vượt $n=4$. TÁCH-NÚT-TRONG với $t=\lceil5/2\rceil=3$:

- nút trái giữ $P_1,P_2,P_3$ và $K_1,K_2$: [5 | 11];
- nút phải nhận $P_4,P_5$ và $K_4$: [29];
- $K_3=19$ chuyển lên; nút vừa tách là gốc, nên TẠO-GỐC-MỚI cho gốc [19].

Cây sau câu (a):

- gốc [19];
- nút trong [5 | 11] → [2, 3], [5, 7], [11, 17];
- nút trong [29] → [19, 23], [29, 31].

**Câu (b).** Chèn 9. TÌM-LÁ: $9<19$ → $P_1$ của gốc; ở [5 | 11], $5\le9<11$ → $P_2$; lá [5, 7]. *Chèn vào lá:* [5, 7, 9] có 3 khóa, không vượt $n-1=3$; dừng. Cây:

- gốc [19];
- nút trong [5 | 11] → [2, 3], [5, 7, 9], [11, 17];
- nút trong [29] → [19, 23], [29, 31].

**Câu (c).** Chèn 10. TÌM-LÁ: $10<19$ → $P_1$; $5\le10<11$ → $P_2$; lá [5, 7, 9], đã đủ 3 khóa. TÁCH-LÁ: lá tạm [5, 7, 9, 10]; lá cũ giữ $\lceil4/2\rceil=2$ khóa [5, 7]; lá mới [9, 10] nối ngay sau; $K'=9$ chép lên. *Đưa lên cha:* [5 | 11] nhận 9 ngay sau con trỏ tới [5, 7], thành [5 | 9 | 11] với 4 con, không vượt $n=4$; dừng. Cây:

- gốc [19];
- nút trong [5 | 9 | 11] → [2, 3], [5, 7], [9, 10], [11, 17];
- nút trong [29] → [19, 23], [29, 31].

**Câu (d).** Chèn 8. TÌM-LÁ: $8<19$ → $P_1$; ở [5 | 9 | 11], $5\le8<9$ → $P_2$; lá [5, 7]. *Chèn vào lá:* [5, 7, 8], 3 khóa; dừng. Cây:

- gốc [19];
- nút trong [5 | 9 | 11] → [2, 3], [5, 7, 8], [9, 10], [11, 17];
- nút trong [29] → [19, 23], [29, 31].

**Kiểm tra lại.** Đọc chuỗi lá của cây cuối được 2, 3, 5, 7, 8, 9, 10, 11, 17, 19, 23, 29, 31: đủ 13 khóa, tăng dần. Các điều kiện của Định nghĩa 12.13 với $n=4$:

- mỗi lá có 2 hoặc 3 khóa, trong khoảng $\lceil3/2\rceil=2$ tới $n-1=3$;
- [5 | 9 | 11] có 4 con, [29] có 2 con, trong khoảng $\lceil4/2\rceil=2$ tới 4; gốc có 2 con;
- mọi lá ở độ sâu 3, và $h_i=3\le\lceil\log_2 13\rceil=4$, đúng Định lý 12.19 với $\lceil n/2\rceil=2$.
:::

::: exercise Bài tập 12.10 (Cây bậc 6, bậc 8 và hai truy vấn trên ba cây; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.3(b)(c), và Exercises, bài 14.18, tr. 680, 682)
Các khóa 2, 3, 5, 7, 11, 17, 19, 23, 29, 31 được chèn theo thứ tự tăng dần, bằng Thuật toán 12.16, vào một B+-Tree ban đầu rỗng. Gọi $T_4$ là cây với $n=4$ dựng ở câu (a) của Bài tập 12.9, $T_6$ và $T_8$ là hai cây với $n=6$ và $n=8$.

- (a) Dựng $T_6$.
- (b) Dựng $T_8$.
- (c) Trên mỗi cây $T_4$, $T_6$, $T_8$, nêu các bước tìm bản ghi có khóa 11 bằng Thuật toán 12.14 và đếm số nút đọc.
- (d) Trên mỗi cây, nêu các bước tìm các bản ghi có khóa từ 7 tới 17, kể cả hai đầu, bằng Thuật toán 12.15; đếm số nút đọc và so với cận của Mệnh đề 12.18(c).
:::

::: hint
Với $n$ con trỏ, một lá chứa tối đa $n-1$ khóa và tách khi nhận khóa thứ $n$, lá cũ giữ $\lceil n/2\rceil$ khóa. Khóa chèn tăng dần luôn vào lá cuối.
:::

::: solution
Ký hiệu nút như ở Bài tập 12.9. Cây $T_4$ (câu (a) của Bài tập 12.9): gốc [19]; nút trong [5 | 11] → [2, 3], [5, 7], [11, 17]; nút trong [29] → [19, 23], [29, 31].

**Câu (a).** Với $n=6$, lá chứa tối đa 5 khóa và lá cũ giữ $\lceil6/2\rceil=3$ khóa khi tách.

- Chèn 2, 3, 5, 7, 11: lá gốc [2, 3, 5, 7, 11].
- Chèn 17: lá tạm [2, 3, 5, 7, 11, 17] có 6 khóa; tách thành [2, 3, 5] và [7, 11, 17], chép 7; gốc mới [7].
- Chèn 19, 23: lá [7, 11, 17, 19, 23].
- Chèn 29: lá tạm [7, 11, 17, 19, 23, 29]; tách thành [7, 11, 17] và [19, 23, 29], chép 19; gốc thành [7 | 19], 3 con, không vượt 6.
- Chèn 31: lá [19, 23, 29, 31].

Cây $T_6$: gốc [7 | 19] → [2, 3, 5], [7, 11, 17], [19, 23, 29, 31].

**Câu (b).** Với $n=8$, lá chứa tối đa 7 khóa và lá cũ giữ $\lceil8/2\rceil=4$ khóa khi tách.

- Chèn 2, 3, 5, 7, 11, 17, 19: lá gốc [2, 3, 5, 7, 11, 17, 19].
- Chèn 23: lá tạm 8 khóa; tách thành [2, 3, 5, 7] và [11, 17, 19, 23], chép 11; gốc mới [11].
- Chèn 29, 31: lá [11, 17, 19, 23, 29, 31].

Cây $T_8$: gốc [11] → [2, 3, 5, 7], [11, 17, 19, 23, 29, 31].

**Câu (c).** Bước *chọn con* chọn $P_j$ với $K_{j-1}\le v<K_j$, quy ước $K_0=-\infty$, $K_p=+\infty$; $v=11$.

| Cây | Nút đọc | So $v$ với các khóa | Bước |
|---|---|---|---|
| $T_4$ | gốc [19] | $11<19$ | chọn con $P_1$ |
| | [5 \| 11] | $11\ge11=K_2$ | chọn con $P_3$ |
| | lá [11, 17] | $11=K_1$ | tìm trong lá: trả con trỏ của 11 |
| $T_6$ | gốc [7 \| 19] | $7\le11<19$ | chọn con $P_2$ |
| | lá [7, 11, 17] | $11=K_2$ | tìm trong lá: trả con trỏ của 11 |
| $T_8$ | gốc [11] | $11\ge11=K_1$ | chọn con $P_2$ |
| | lá [11, 17, 19, 23, 29, 31] | $11=K_1$ | tìm trong lá: trả con trỏ của 11 |

Số nút đọc bằng chiều cao: 3 nút trên $T_4$, 2 nút trên $T_6$ và $T_8$; mỗi cây đọc thêm 1 khối bản ghi (Mệnh đề 12.18(b)).

**Câu (d).** $[lb,ub]=[7,17]$. Bước *tìm lá đầu* chạy như câu (c) với $v=7$.

- $T_4$: gốc [19], $7<19$ → $P_1$; [5 | 11], $5\le7<11$ → $P_2$; lá [5, 7]. *Quét lá:* bỏ 5, xuất 7. *Sang lá kế* [11, 17]: xuất 11, 17. *Sang lá kế* [19, 23]: $19>17$, dừng. Đọc 2 nút trong và 3 lá, tổng 5 nút.
- $T_6$: gốc [7 | 19], $7\le7<19$ → $P_2$; lá [7, 11, 17]: xuất 7, 11, 17. *Sang lá kế* [19, 23, 29, 31]: $19>17$, dừng. Đọc 1 nút trong và 2 lá, tổng 3 nút.
- $T_8$: gốc [11], $7<11$ → $P_1$; lá [2, 3, 5, 7]: bỏ 2, 3, 5, xuất 7. *Sang lá kế* [11, 17, 19, 23, 29, 31]: xuất 11, 17; $19>17$, dừng. Đọc 1 nút trong và 2 lá, tổng 3 nút.

Cả ba cây xuất $m=3$ khóa 7, 11, 17. Cận $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ của Mệnh đề 12.18(c):

| Cây | $h_i$ | $\lceil(n-1)/2\rceil$ | Cận | Số nút đọc |
|---|---|---|---|---|
| $T_4$ | 3 | 2 | $3+\lfloor3/2\rfloor+1=5$ | 5 |
| $T_6$ | 2 | 3 | $2+\lfloor3/3\rfloor+1=4$ | 3 |
| $T_8$ | 2 | 4 | $2+\lfloor3/4\rfloor+1=3$ | 3 |

$T_4$ và $T_8$ đạt đúng cận; $T_6$ đọc ít hơn cận 1 nút vì ba khóa khớp nằm trọn trong một lá.

**Kiểm tra lại.** Điều kiện độ đầy của Định nghĩa 12.13: ở $T_6$, các lá có 3, 3, 4 khóa, trong khoảng $\lceil5/2\rceil=3$ tới 5; ở $T_8$, các lá có 4 và 6 khóa, trong khoảng $\lceil7/2\rceil=4$ tới 7. Theo Định lý 12.19 với $N=10$: $T_6$ có $h_i=2\le\lceil\log_3 10\rceil=3$, vì $9<10\le27$; $T_8$ có $h_i=2\le\lceil\log_4 10\rceil=2$, vì $4<10\le16$.
:::

::: exercise Bài tập 12.11 (Băm mở rộng cho mười khóa; Silberschatz và cộng sự 2019, Chương 24, Practice Exercises, bài 24.6, tr. 1205)
Một tệp chứa các bản ghi có giá trị khóa tìm kiếm 2, 3, 5, 7, 11, 17, 19, 23, 29, 31. Tệp được tổ chức bằng băm mở rộng với hàm băm $h(x)=x\bmod8$, và mỗi thùng chứa tối đa 3 bản ghi.

**Quy ước.** Giá trị $h(x)$ viết thành chuỗi 3 bit, chẳng hạn $h(11)=3$ viết là 011. Bảng địa chỉ thùng dùng $g$ bit đầu của chuỗi này, nên $g\le3$, và bước *kiểm luật dừng* của Thuật toán 12.28 dùng điều kiện $g_j=3$ thay cho $g_j=32$.

- (a) Tính $h(x)$ của mười khóa, viết dạng 3 bit.
- (b) Chèn mười khóa theo thứ tự đã liệt kê bằng Thuật toán 12.28, bắt đầu từ $g=0$ và một thùng (bucket) rỗng có độ sâu cục bộ (local depth) 0. Sau mỗi lần tách thùng, ghi $g$, các mục của bảng địa chỉ thùng, nội dung và độ sâu cục bộ của từng thùng.
- (c) Ghi cấu trúc cuối cùng.
:::

::: hint
Thùng đầy với $g_j=g$ thì phải nhân đôi bảng trước khi tách; thùng đầy với $g_j<g$ thì tách mà không nhân đôi. Khi tách, bản ghi nào có bit thứ $g_j+1$ bằng 1 chuyển sang thùng mới.
:::

::: solution
Các thùng được gọi theo thứ tự tạo: A, B, C, D, E. Trạng thái ghi dạng "mục → thùng [nội dung] ($g_j$)".

**Câu (a).**

| $x$ | $h(x)=x\bmod8$ | 3 bit |
|---:|---:|---|
| 2 | 2 | 010 |
| 3 | 3 | 011 |
| 5 | 5 | 101 |
| 7 | 7 | 111 |
| 11 | 3 | 011 |
| 17 | 1 | 001 |
| 19 | 3 | 011 |
| 23 | 7 | 111 |
| 29 | 5 | 101 |
| 31 | 7 | 111 |

**Câu (b).** Lúc đầu $g=0$, một mục trỏ tới thùng A rỗng, $g_A=0$.

*Chèn 2, 3, 5.* Thùng A còn chỗ: A [2, 3, 5].

*Chèn 7 (111).* Thùng A đầy, $g_A=g=0$, và bốn giá trị băm không trùng nhau nên luật dừng không áp dụng. NHÂN-ĐÔI-BẢNG: $g=1$, mục 0 và 1 cùng trỏ A. TÁCH-THÙNG theo bit thứ nhất: mục 1 sang thùng mới B; 5 (101) có bit thứ nhất bằng 1 nên sang B. *Thử lại:* tiền tố 1 trỏ B, còn chỗ.

| $g=1$ | Thùng | Nội dung | $g_j$ |
|---|---|---|---|
| 0 | A | 2, 3 | 1 |
| 1 | B | 5, 7 | 1 |

*Chèn 11 (011).* Tiền tố 0 trỏ A [2, 3], còn chỗ: A [2, 3, 11].

*Chèn 17 (001).* Tiền tố 0 trỏ A, đầy, $g_A=g=1$. NHÂN-ĐÔI-BẢNG: $g=2$; mục 00, 01 trỏ A; mục 10, 11 trỏ B. TÁCH-THÙNG A theo bit thứ hai: mục 01 sang thùng mới C; 2 (010), 3 (011), 11 (011) đều có bit thứ hai bằng 1 nên sang C, A rỗng. *Thử lại:* tiền tố 00 trỏ A, còn chỗ.

| $g=2$ | Thùng | Nội dung | $g_j$ |
|---|---|---|---|
| 00 | A | 17 | 2 |
| 01 | C | 2, 3, 11 | 2 |
| 10, 11 | B | 5, 7 | 1 |

*Chèn 19 (011).* Tiền tố 01 trỏ C, đầy, $g_C=g=2$. NHÂN-ĐÔI-BẢNG: $g=3$; 000, 001 trỏ A; 010, 011 trỏ C; 100, 101, 110, 111 trỏ B. TÁCH-THÙNG C theo bit thứ ba: mục 011 sang thùng mới D; 3 (011) và 11 (011) có bit thứ ba bằng 1 nên sang D, 2 (010) ở lại. *Thử lại:* tiền tố 011 trỏ D [3, 11], còn chỗ: D [3, 11, 19].

| $g=3$ | Thùng | Nội dung | $g_j$ |
|---|---|---|---|
| 000, 001 | A | 17 | 2 |
| 010 | C | 2 | 3 |
| 011 | D | 3, 11, 19 | 3 |
| 100, 101, 110, 111 | B | 5, 7 | 1 |

*Chèn 23 (111).* Tiền tố 111 trỏ B [5, 7], còn chỗ: B [5, 7, 23].

*Chèn 29 (101).* Tiền tố 101 trỏ B, đầy, $g_B=1<g=3$: không nhân đôi. TÁCH-THÙNG B theo bit thứ hai: trong bốn mục 100, 101, 110, 111, nửa sau 110, 111 sang thùng mới E; 7 (111) và 23 (111) có bit thứ hai bằng 1 nên sang E, 5 (101) ở lại. *Thử lại:* tiền tố 101 trỏ B [5], còn chỗ: B [5, 29].

| $g=3$ | Thùng | Nội dung | $g_j$ |
|---|---|---|---|
| 000, 001 | A | 17 | 2 |
| 010 | C | 2 | 3 |
| 011 | D | 3, 11, 19 | 3 |
| 100, 101 | B | 5, 29 | 2 |
| 110, 111 | E | 7, 23 | 2 |

*Chèn 31 (111).* Tiền tố 111 trỏ E [7, 23], còn chỗ: E [7, 23, 31].

**Câu (c).** Cấu trúc cuối cùng có $g=3$, tám mục, năm thùng:

| Mục | Thùng | Nội dung | $g_j$ |
|---|---|---|---|
| 000, 001 | A | 17 | 2 |
| 010 | C | 2 | 3 |
| 011 | D | 3, 11, 19 | 3 |
| 100, 101 | B | 5, 29 | 2 |
| 110, 111 | E | 7, 23, 31 | 2 |

Cấu trúc này không phụ thuộc thứ tự chèn. Không có phép xóa, nên số khóa mang một tiền tố chỉ tăng, và thùng ứng với một tiền tố bị tách đúng khi có hơn 3 khóa mang tiền tố đó. Số khóa theo tiền tố: tiền tố 0 và 1 mỗi tiền tố 5 khóa, tiền tố 01 có 4 khóa, nên ba thùng đó bị tách; tiền tố 00, 10, 11, 010, 011 có 1, 2, 3, 1, 3 khóa, nên giữ nguyên.

**Kiểm tra lại.** Ba điều kiện của Định nghĩa 12.27 với $g=3$:

- (I1) mọi $g_j\in\{2,3\}$ không vượt $g=3$;
- (I2) số mục trỏ tới mỗi thùng là $2^{3-g_j}$: 2 mục cho A, B, E ($g_j=2$), 1 mục cho C, D ($g_j=3$), tổng $2+1+1+2+2=8=2^3$;
- (I3) mọi khóa trong thùng mang tiền tố của thùng: A có 17 (001), tiền tố 00; B có 5, 29 (101), tiền tố 10; E có 7, 23, 31 (111), tiền tố 11.

Năm thùng chứa $1+1+3+2+3=10$ khóa, đủ mười khóa.
:::

::: exercise Bài tập 12.12 (Xóa và chèn trên băm mở rộng; Silberschatz và cộng sự 2019, Chương 24, Practice Exercises, bài 24.7, tr. 1205–1206)
Xuất phát từ cấu trúc băm mở rộng ở câu (c) của Bài tập 12.11: $h(x)=x\bmod8$ viết thành chuỗi 3 bit, mỗi thùng chứa tối đa 3 bản ghi, $g=3$, và

| Mục | Nội dung thùng | $g_j$ |
|---|---|---|
| 000, 001 | 17 | 2 |
| 010 | 2 | 3 |
| 011 | 3, 11, 19 | 3 |
| 100, 101 | 5, 29 | 2 |
| 110, 111 | 7, 23, 31 | 2 |

**Quy ước.** Để xóa bản ghi có khóa $v$, hệ thống tra cứu như khi tìm $v$ và tới một thùng $j$. Hệ thống bỏ khóa khỏi thùng $j$ và bỏ bản ghi khỏi tệp. Nếu thùng $j$ trở thành rỗng, thùng cũng bị bỏ. Lúc đó có thể gộp một số thùng và giảm bảng địa chỉ thùng xuống một nửa. Phép chèn dùng Thuật toán 12.28.

Thực hiện lần lượt bốn bước sau và ghi cấu trúc sau mỗi bước:

- (a) xóa 11;
- (b) xóa 31;
- (c) chèn 1;
- (d) chèn 15.
:::

::: hint
Với mỗi bước, tính $h(x)$ dạng 3 bit rồi tra mục có chỉ số là 3 bit đó. Một thùng chỉ bị bỏ khi trở thành rỗng.
:::

::: solution
Trạng thái ghi theo các mục của bảng; mục không nêu thì không đổi.

**Câu (a).** $h(11)=3$, chuỗi 011. Mục 011 trỏ thùng [3, 11, 19]; bỏ 11, thùng còn [3, 19], không rỗng. $g=3$ và mọi $g_j$ giữ nguyên.

**Câu (b).** $h(31)=7$, chuỗi 111. Mục 111 trỏ thùng [7, 23, 31]; bỏ 31, thùng còn [7, 23], không rỗng.

**Câu (c).** $h(1)=1$, chuỗi 001. Mục 001 trỏ thùng [17], còn chỗ: thùng thành [17, 1].

**Câu (d).** $h(15)=7$, chuỗi 111. Mục 111 trỏ thùng [7, 23], còn chỗ: thùng thành [7, 23, 15].

Cấu trúc sau bốn bước, $g=3$:

| Mục | Nội dung thùng | $g_j$ |
|---|---|---|
| 000, 001 | 17, 1 | 2 |
| 010 | 2 | 3 |
| 011 | 3, 19 | 3 |
| 100, 101 | 5, 29 | 2 |
| 110, 111 | 7, 23, 15 | 2 |

Không thùng nào trở thành rỗng, nên theo quy ước không thùng nào bị bỏ và không có bước gộp thùng nào.

**Kiểm tra lại.** Tệp có $10-2+2=10$ khóa, và năm thùng chứa $2+1+2+2+3=10$ khóa. Mỗi khóa mang tiền tố của thùng chứa nó: 1 (001) và 17 (001) ở thùng tiền tố 00; 15 (111) ở thùng tiền tố 11. Số mục trỏ tới mỗi thùng vẫn là $2^{3-g_j}$, đúng (I2).
:::

::: exercise Bài tập 12.13 (Chỉ mục bitmap trên lương theo bốn khoảng; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.13, tr. 681)
Quan hệ `instructor` gồm 12 bản ghi, đánh số 1 tới 12:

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

- (a) Dựng chỉ mục bitmap trên thuộc tính `salary`, chia giá trị lương thành bốn khoảng: dưới 50 000; từ 50 000 tới dưới 60 000; từ 60 000 tới dưới 70 000; từ 70 000 trở lên.
- (b) Một truy vấn hỏi mọi giảng viên khoa Finance có lương từ 80 000 trở lên. Nêu các bước trả lời truy vấn, kèm mọi bitmap trung gian và bitmap cuối cùng.
:::

::: hint
Xếp từng mức lương vào đúng một khoảng.
:::

::: solution
Bit thứ $j$ tính từ trái ứng với bản ghi $j$ (Định nghĩa 12.34).

**Câu (a).** Xếp từng bản ghi vào khoảng của nó:

- dưới 50 000: bản ghi 3 (40 000);
- từ 50 000 tới dưới 60 000: không bản ghi nào;
- từ 60 000 tới dưới 70 000: bản ghi 1 (65 000), 5 (60 000), 8 (62 000);
- từ 70 000 trở lên: bản ghi 2, 4, 6, 7, 9, 10, 11, 12.

Gọi $S_1,S_2,S_3,S_4$ là bốn bitmap theo thứ tự trên:

| Bitmap | Bit 1–12 |
|---|---|
| $S_1$ | `001000000000` |
| $S_2$ | `000000000000` |
| $S_3$ | `100010010000` |
| $S_4$ | `010101101111` |

**Câu (b).** Các bước:

1. Lấy bitmap của khoa Finance từ chỉ mục bitmap trên `dept_name`, dựng từ cột `dept_name` của bảng: Finance ở bản ghi 2 và 9, nên $B_{\text{Finance}}=$ `010000001000`.
2. Lương từ 80 000 trở lên thì thuộc khoảng $S_4$, nên tính $B_{\text{Finance}}\wedge S_4$ bằng VÀ của Thuật toán 12.35: `010000001000` AND `010101101111` = `010000001000`. Với $n_r=12$ bit, mười hai bit nằm trong một từ máy, nên phép AND tốn 1 phép toán.
3. Bitmap trung gian `010000001000` chỉ ra hai ứng viên, bản ghi 2 và 9. Khoảng $S_4$ gồm cả lương từ 70 000 tới dưới 80 000, nên bitmap không phân biệt được ngưỡng 80 000; đọc hai bản ghi này và kiểm lương: Wu 90 000 $\ge$ 80 000, Singh 80 000 $\ge$ 80 000.
4. Cả hai ứng viên thỏa điều kiện, nên bitmap cuối cùng là `010000001000`: kết quả gồm Wu và Singh.

**Kiểm tra lại.** Bốn bitmap lương có tổng số bit 1 là $1+0+3+8=12=n_r$, và mỗi vị trí có đúng một bit 1 trong bốn bitmap, vì mỗi bản ghi thuộc đúng một khoảng. Trong bảng, khoa Finance chỉ có Wu và Singh, cả hai có lương từ 80 000 trở lên, khớp kết quả.
:::

::: exercise Bài tập 12.14 (Chi phí dựng chỉ mục bằng chèn từng bản ghi; Silberschatz và cộng sự 2019, Chương 14, Practice Exercises, bài 14.8(a)(b), tr. 680)
Cần dựng một B+-Tree không phân cụm trên một quan hệ $r$ có $n_r$ bản ghi, bằng cách chèn từng mục chỉ mục một (Thuật toán 12.16). Giả sử trung bình mỗi lá chứa $f_\ell$ mục chỉ mục, và mọi mức của cây ở trên mức lá luôn nằm trong bộ nhớ.

- (a) Lập công thức cho chi phí dựng chỉ mục, tính bằng số lần truy cập ngẫu nhiên khối đĩa.
- (b) Mỗi lần truy cập ngẫu nhiên một khối tốn 10 ms. Tính thời gian dựng chỉ mục trên một quan hệ có 10 triệu bản ghi.
:::

::: hint
Chỉ mục không phân cụm nhận các mục theo thứ tự bản ghi trong tệp, không theo thứ tự khóa. Xác định những bước của Thuật toán 12.16 đọc hoặc ghi đĩa khi mọi nút trong nằm trong bộ nhớ.
:::

::: solution
**Câu (a).** Xét một lần chèn theo Thuật toán 12.16.

- TÌM-LÁ: các nút trong nằm trong bộ nhớ, nên chỉ lá phải đọc từ đĩa: 1 lần truy cập ngẫu nhiên. Mục chỉ mục đến theo thứ tự bản ghi trong tệp, nên lá cần đọc không liên quan tới lá vừa đọc ở lần trước.
- *Chèn vào lá* không tách: ghi lại lá, 1 lần truy cập.
- TÁCH-LÁ: ghi hai lá $C$ và $C'$ thay cho một, thêm 1 lần truy cập; cha nằm trong bộ nhớ, nên CHÈN-VÀO-CHA không tốn lần truy cập nào.

Cây bắt đầu với một lá, và mỗi lần tách thêm đúng một lá. Cây cuối có khoảng $n_r/f_\ell$ lá, nên số lần tách là $n_r/f_\ell-1$. Tổng số lần truy cập ngẫu nhiên gồm $n_r$ lần đọc lá, $n_r$ lần ghi lá và $n_r/f_\ell-1$ lần ghi thêm khi tách, tức $n_r+n_r+(n_r/f_\ell-1)\approx n_r(2+1/f_\ell)$. Mỗi lần truy cập ngẫu nhiên tốn $t_S+t_T$ (Định nghĩa 12.3), nên thời gian dựng là $n_r(2+1/f_\ell)(t_S+t_T)$. Phép đếm này lấy các dòng mức lá trong bảng chi phí của Thuật toán 12.16: đọc 1 lá, ghi 1 lá, ghi thêm 1 lá khi tách.

**Câu (b).** Với $n_r=10^7$ và $t_S+t_T=10$ ms:

- đọc và ghi lá: $2\cdot10^7\cdot10$ ms $=2\cdot10^8$ ms $=2\cdot10^5$ s;
- ghi thêm khi tách: $(10^7/f_\ell)\cdot10$ ms $=10^5/f_\ell$ s.

Tổng là $2\cdot10^5\,(1+1/(2f_\ell))$ s. Số hạng chính $2\cdot10^5$ s $=2\cdot10^5/3\,600$ giờ $\approx55{,}6$ giờ; phần tách lá thêm $1/(2f_\ell)$ lần số hạng chính.

**Kiểm tra lại.** Đếm trực tiếp trên vết câu (a) của Bài tập 12.9, coi mọi nút trong nằm trong bộ nhớ: 10 lần chèn, mỗi lần đọc 1 lá và ghi 1 lá; lá tách 4 lần, khi chèn 7, 17, 23 và 31, mỗi lần ghi thêm 1 lá. Tổng là $10+10+4=24$ lần truy cập. Cây cuối có 5 lá, nên $f_\ell=10/5=2$, và công thức câu (a) cho $10+10+(10/2-1)=24$, khớp.
:::

::: exercise Bài tập 12.15 (Tài liệu chứa ít nhất $k$ trong $q$ từ khóa; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.13, tr. 738)
Cần tìm các tài liệu chứa ít nhất $k$ trong $q$ từ khóa cho trước $x_1,\ldots,x_q$, với $1\le k\le q$. Một chỉ mục từ khóa cho, với mỗi từ khóa $x$, danh sách $L(x)$ các định danh tài liệu chứa $x$, đã xếp tăng. Đặt $T=\sum_{i=1}^{q}\lvert L(x_i)\rvert$.

- (a) Đề xuất một thuật toán hiệu quả tìm tập tài liệu đó và giải thích vì sao thuật toán cho đúng kết quả.
- (b) Tính chi phí của thuật toán theo $q$ và $T$.
:::

::: hint
Định danh $u$ thuộc kết quả khi và chỉ khi số danh sách chứa $u$ không nhỏ hơn $k$. Duyệt $q$ danh sách cùng lúc theo thứ tự định danh tăng.
:::

::: solution
**Câu (a).** Chạy Thuật toán 12.40 trên $L(x_1),\ldots,L(x_q)$ với ngưỡng $k$. Mỗi tài liệu có mặt nhiều nhất một lần trong một danh sách, nên các danh sách tăng nghiêm ngặt (Định nghĩa 12.38), đúng giả thiết của thuật toán. Theo Mệnh đề 12.41, thuật toán xuất đúng các định danh có mặt trong ít nhất $k$ danh sách. Số danh sách chứa $u$ là số từ khóa trong $x_1,\ldots,x_q$ mà tài liệu $u$ chứa, nên kết quả là đúng tập tài liệu cần tìm.

**Câu (b).** Theo Mệnh đề 12.41, thuật toán tốn $O(q+T\log(q+1))$ phép toán và $q\,t_S+\sum_ib_i\,t_T$ thời gian đọc, với $b_i$ là số khối của $L(x_i)$.

Lời giải của sách là Thuật toán 12.39 (TRỘN-LẦN-LƯỢT): giữ một danh sách $C$ các cặp (định danh, số lần) xếp theo định danh, khởi tạo $C$ bằng $L(x_1)$, rồi trộn lần lượt $L(x_2),\ldots,L(x_q)$ vào $C$, rồi xuất các định danh có số lần $\ge k$; sách nêu cận thời gian tỉ lệ với $q\,T$. Trước lần trộn thứ $i$, $C$ dài tối đa $\sum_{j<i}\lvert L(x_j)\rvert$, nên lần trộn đó tốn tối đa $\sum_{j\le i}\lvert L(x_j)\rvert$ phép so sánh. Có $q-1$ lần trộn, $i=2,\ldots,q$; khi $q$ danh sách cùng dài $T/q$, tổng là $\sum_{i=2}^{q}iT/q=T(q+1)/2-T/q$. Với $q=2$, tổng là $3T/2-T/2=T$, đúng một lần TRỘN. Hai cách khác nhau ở hai điểm:

- số phép so sánh: cấu trúc heap tốn $O(T\log(q+1))$, Thuật toán 12.39 tốn tới $T(q+1)/2-T/q$; với các danh sách cùng dài, tỉ số hai chi phí không phụ thuộc $T$. Khi $q$ lớn, $(q+1)/2$ vượt xa $\log_2(q+1)$ nên heap tốn ít phép so sánh hơn. Khi $q$ nhỏ, hai cách cùng cỡ $T$; mỗi lần vun xuống trên heap so sánh hai lần ở mỗi tầng, nên Thuật toán 12.39 có thể tốn ít phép so sánh hơn;
- bộ nhớ: heap giữ $q$ phần tử, còn $C$ dài tới $T$ cặp. Khi $C$ không vừa bộ nhớ, mỗi lần trộn phải đọc và ghi lại $C$ trên đĩa, tức $q-1$ lượt qua $C$, trong khi Thuật toán 12.40 đọc mỗi danh sách đúng một lượt.

Đếm cụ thể số phép so sánh hai định danh, cùng đơn vị với cận của Thuật toán 12.39. Heap có tối đa $q$ phần tử, cao $\lfloor\log_2q\rfloor$. LẤY-ĐỈNH vun xuống, tốn tối đa $2\lfloor\log_2q\rfloor$ phép so sánh; ĐẨY-VÀO vun lên, tốn tối đa $\lfloor\log_2q\rfloor$; có $T$ lần LẤY-ĐỈNH và $T-q$ lần ĐẨY-VÀO. Bước *lấy ra* so đỉnh với $u$ tối đa $c_u+1$ lần cho định danh $u$ có mặt trong $c_u$ danh sách, tổng tối đa $2T$. Bản thay đỉnh gộp LẤY-ĐỈNH và ĐẨY-VÀO kế tiếp từ cùng danh sách: đặt phần tử kế vào đỉnh rồi vun xuống một lần. Bảng chưa kể VUN-HEAP (tối đa $2q$ phép so sánh):

| $q$ | $\lfloor\log_2q\rfloor$ | Thuật toán 12.39 | Heap, tối đa | Heap thay đỉnh, tối đa |
|---|---|---|---|---|
| 32 | 5 | $33T/2-T/32\approx16{,}5T$ | $10T+5T+2T=17T$ | $10T+2T=12T$ |
| $1\,000$ | 9 | $1\,001T/2-T/1\,000\approx500T$ | $18T+9T+2T=29T$ | $18T+2T=20T$ |

Với $q=32$, cận của heap thường ngang cận của Thuật toán 12.39, chỉ bản thay đỉnh có cận nhỏ hơn; với $q=1\,000$, cận của heap nhỏ hơn khoảng 17 lần.

**Kiểm tra lại.** Với ba danh sách của Ví dụ 12.26 và $k=3$: Ví dụ 12.26 cho định danh 1, 2 giá trị đếm 2 và định danh 3, 4 giá trị đếm 1, đều nhỏ hơn 3, nên thuật toán trả tập rỗng. Đọc thẳng bốn tài liệu "data clean", "data base", "clean", "base": mỗi tài liệu chứa nhiều nhất hai trong ba từ, khớp. Với $k=1$, thuật toán trả $\{1,2,3,4\}$, đúng kết quả của data OR clean OR base.
:::

## Mức vận dụng

::: exercise Bài tập 12.16 (Phép chọn có phủ định; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.6(a)(b), tr. 737)
Cơ sở dữ liệu của một ngân hàng có quan hệ `branch`(`branch_name`, `branch_city`, `assets`) với khóa chính `branch_name`. Quan hệ `branch` có một B+-Tree trên `branch_city` và không có chỉ mục nào khác. Chuỗi được so theo thứ tự từ điển. Liệt kê các cách khác nhau để thực hiện mỗi phép chọn sau:

- (a) chọn các bản ghi của `branch` thỏa $\neg(\texttt{branch\_city}<\text{"Brooklyn"})$;
- (b) chọn các bản ghi của `branch` thỏa $\neg(\texttt{branch\_city}=\text{"Brooklyn"})$.
:::

::: hint
Viết mỗi điều kiện phủ định thành một hay hai điều kiện khoảng, rồi so chi phí quét của Mệnh đề 12.7(a) với chi phí qua chỉ mục của Mệnh đề 12.18(c).
:::

::: solution
Nhiều chi nhánh có thể cùng một thành phố, nên `branch_city` không duy nhất, và cây dùng khóa ghép (`branch_city`, con trỏ bản ghi) với thuộc tính phân biệt. Gọi $b_r$ là số khối của `branch`, $h_i$ là chiều cao cây, $m$ là số bản ghi thỏa điều kiện.

**Câu (a).** Điều kiện tương đương với $\texttt{branch\_city}\ge\text{"Brooklyn"}$, một khoảng không có cận trên. Có hai cách:

- *Quét tuyến tính* (Thuật toán 12.5): kiểm điều kiện trên mọi bản ghi, tốn $t_S+b_r\,t_T$ (Mệnh đề 12.7(a)).
- *Qua B+-Tree:* chạy Thuật toán 12.15 với khóa bắt đầu (Brooklyn, $-\infty$), đi dọc chuỗi lá tới lá cuối và xuất mọi mục gặp được. Số nút đọc nhiều nhất là $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (Mệnh đề 12.18(c)). Để lấy bản ghi:
  - nếu chỉ mục phân cụm, các bản ghi khớp là phần đuôi của tệp, nằm liền nhau trong $b$ khối: thêm $t_S+b\,t_T$, và cách này bỏ qua $b_r-b$ khối đứng trước Brooklyn;
  - nếu chỉ mục không phân cụm, mỗi bản ghi một lần đọc ngẫu nhiên: thêm tới $m(t_S+t_T)$, nên cách này chỉ rẻ hơn quét khi $m$ nhỏ (Nhận xét 12.21).

**Câu (b).** Điều kiện tương đương với $\texttt{branch\_city}<\text{"Brooklyn"}\ \vee\ \texttt{branch\_city}>\text{"Brooklyn"}$. Gọi $m_{\mathrm B}$ là số chi nhánh ở Brooklyn; số bản ghi khớp là $m=n_r-m_{\mathrm B}$, thường gần $n_r$. Có hai cách:

- *Quét tuyến tính:* bỏ các bản ghi có `branch_city` = "Brooklyn", tốn $t_S+b_r\,t_T$.
- *Qua B+-Tree, hai khoảng:* khoảng thứ nhất đi từ lá đầu của chuỗi lá tới mục đầu tiên có `branch_city` = "Brooklyn"; khoảng thứ hai bắt đầu từ khóa (Brooklyn, $+\infty$) và đi tới lá cuối. Hai khoảng phủ gần hết các lá.
  - Nếu chỉ mục không phân cụm, phải đọc ngẫu nhiên $n_r-m_{\mathrm B}$ bản ghi, tới $(n_r-m_{\mathrm B})(t_S+t_T)$, gấp nhiều lần chi phí quét.
  - Nếu chỉ mục phân cụm, khoảng thứ nhất là phần đầu tệp và đọc tuần tự được mà không cần cây; cây chỉ dùng để nhảy qua $b_{\mathrm B}$ khối của Brooklyn. Cách này tiết kiệm $b_{\mathrm B}\,t_T$ thời gian truyền nhưng tốn thêm một lần định vị $t_S$ và $h_i$ lần đọc nút, nên chỉ lợi khi $b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)$. Trên đĩa từ, riêng điều kiện $b_{\mathrm B}\,t_T>t_S$ đã cần $b_{\mathrm B}>t_S/t_T=4/0{,}1=40$ khối Brooklyn.

Vì vậy, với câu (b), quét tuyến tính là lựa chọn hợp lý, trừ khi chỉ mục phân cụm và Brooklyn chiếm nhiều khối.

**Kiểm tra lại.** Trường hợp biên $m_{\mathrm B}=0$: không chi nhánh nào ở Brooklyn, và câu (b) chọn cả $n_r$ bản ghi. Qua chỉ mục không phân cụm, cách thứ hai tốn ít nhất $n_r(t_S+t_T)>t_S+b_r\,t_T$; qua chỉ mục phân cụm, $b_{\mathrm B}=0$ nên điều kiện $b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)$ không thỏa. Cả hai trường hợp đều chọn quét, đúng kết luận. Thay số của bảng đăng ký học ($b_r=400$, $h_i=4$, $t_S=4$ ms, $t_T=0{,}1$ ms): chỉ mục không phân cụm rẻ hơn quét chỉ khi $(4+m)\cdot4{,}1\le44$, tức $m\le6$ (Nhận xét 12.21); chỉ mục phân cụm có lợi ở câu (b) chỉ khi $b_{\mathrm B}>(4+4\cdot4{,}1)/0{,}1=204$ khối, hơn nửa bảng 400 khối.
:::

::: exercise Bài tập 12.17 (B+-Tree trên khóa ghép; Silberschatz và cộng sự 2019, Chương 14, Exercises, bài 14.20, tr. 682)
Quan hệ $r(A,B,C)$ có một B+-Tree bậc $n$, chiều cao $h_i$, với khóa tìm kiếm ghép (composite search key) $(A,B)$. Khóa ghép xếp theo thứ tự từ điển: $(a,b)<(a',b')$ khi $a<a'$, hoặc khi $a=a'$ và $b<b'$.

- (a) Tính chi phí trong trường hợp xấu nhất để tìm các bản ghi thỏa $10<A<50$ bằng chỉ mục này, theo số bản ghi lấy ra $m_1$ và chiều cao $h_i$ (cùng bậc $n$ của cây).
- (b) Tính chi phí trong trường hợp xấu nhất để tìm các bản ghi thỏa $10<A<50\wedge5<B<10$ bằng chỉ mục này, theo số bản ghi $m_2$ thỏa điều kiện đó, cùng $m_1$ và $h_i$ ở câu (a).
- (c) Xác định điều kiện trên $m_1$ và $m_2$ để chỉ mục là cách hiệu quả tìm các bản ghi thỏa $10<A<50\wedge5<B<10$.
:::

::: hint
Viết theo thứ tự từ điển vài khóa có $A=11$ và $A=12$ với các giá trị $B$ khác nhau.
:::

::: solution
Trường hợp xấu nhất là chỉ mục không phân cụm: mỗi bản ghi lấy qua một con trỏ là một lần đọc ngẫu nhiên (Mệnh đề 12.18(c)). Mỗi nút và mỗi khối bản ghi tốn $t_S+t_T$. Đặt $\delta=\lceil(n-1)/2\rceil$, số khóa tối thiểu của một lá.

**Câu (a).** Mọi khóa $(a,b)$ với $10<a<50$ lớn hơn mọi khóa có $A\le10$ và nhỏ hơn mọi khóa có $A\ge50$, nên $m_1$ mục khớp nằm liền nhau trong chuỗi lá. Thuật toán 12.15 tìm lá đầu với khóa $(10,+\infty)$, bỏ các mục có $A\le10$, xuất các mục có $10<A<50$ và dừng ở mục đầu tiên có $A\ge50$. Theo Mệnh đề 12.18(c) với $m=m_1$, cây đọc nhiều nhất $h_i+\lfloor m_1/\delta\rfloor+1$ nút; lấy bản ghi tốn thêm $m_1$ lần đọc. Chi phí xấu nhất là $h_i+\lfloor m_1/\delta\rfloor+1+m_1$ lần đọc, tức $(h_i+\lfloor m_1/\delta\rfloor+1+m_1)(t_S+t_T)$.

**Câu (b).** Các mục thỏa cả $5<B<10$ không liền nhau: với mỗi giá trị $a$ của $A$ trong $(10,50)$, chúng là một đoạn con, ngăn cách bởi các mục có $B\le5$ hoặc $B\ge10$. Phép tra vì vậy vẫn đi qua cả $m_1$ mục của câu (a). $B$ là thành phần của khóa, nên điều kiện $5<B<10$ được kiểm ngay trong lá, và chỉ $m_2$ bản ghi khớp được đọc. Chi phí xấu nhất là $h_i+\lfloor m_1/\delta\rfloor+1+m_2$ lần đọc, tức $(h_i+\lfloor m_1/\delta\rfloor+1+m_2)(t_S+t_T)$.

So với câu (a), số nút đọc không đổi, còn số lần đọc bản ghi giảm từ $m_1$ xuống $m_2$.

**Câu (c).** Chỉ mục hiệu quả khi chi phí ở câu (b) không vượt chi phí quét tuyến tính $t_S+b_r\,t_T$, tức khi $(h_i+\lfloor m_1/\delta\rfloor+1+m_2)(t_S+t_T)\le t_S+b_r\,t_T$.

Hai điều kiện cùng phải đúng:

- $m_2$ nhỏ: mỗi bản ghi khớp tốn một lần đọc ngẫu nhiên, nên cần $m_2(t_S+t_T)$ nhỏ hơn hẳn $t_S+b_r\,t_T$;
- số lá chứa $m_1$ mục, khoảng $m_1/\delta$, nhỏ: điều kiện trên $A$ không quá rộng.

$m_1$ có thể lớn hơn $m_2$ nhiều mà chỉ mục vẫn hiệu quả, vì mỗi $\delta$ mục của $m_1$ chỉ tốn một lần đọc lá, còn mỗi bản ghi của $m_2$ tốn một lần đọc riêng.

**Kiểm tra lại.** Khi $m_2=m_1$, mọi bản ghi có $10<A<50$ đều có $5<B<10$, và công thức (b) trùng công thức (a). Khi $m_1$ mục khớp và mục dừng cùng nằm trên một lá, cây đọc $h_i$ nút, và chi phí (b) thành $(h_i+m_2)(t_S+t_T)$, đúng biểu thức của Nhận xét 12.21 với $m=m_2$.
:::

::: exercise Bài tập 12.18 (Dựng chỉ mục đảo bằng MapReduce; Silberschatz và cộng sự 2019, Chương 10, Exercises, bài 10.13, tr. 515)
Khung MapReduce (Định nghĩa 02.6–02.8) dùng được để dựng chỉ mục đảo (inverted index) cho một tập tài liệu. Chỉ mục đảo lưu, với mỗi từ, danh sách định danh mọi tài liệu chứa từ đó; bỏ qua vị trí của từ trong tài liệu. Chẳng hạn, với ba tài liệu

- tài liệu 1: data clean,
- tài liệu 2: data base,
- tài liệu 3: clean base,

các danh sách đảo là data: 1, 2; clean: 1, 3; base: 2, 3.

Hàm map được gọi một lần cho mỗi dòng của một tài liệu, và định danh của tài liệu lấy được bằng hàm `context.getDocumentID()`. Danh sách đảo đầu ra của mỗi từ là các định danh tài liệu cách nhau bởi dấu phẩy; không cần xếp các định danh.

- (a) Viết giả mã các hàm map và reduce dựng chỉ mục đảo cho một tập tệp cho trước, mỗi tệp là một tài liệu.
- (b) Chạy tay giả mã ở câu (a) trên ba tài liệu trên: ghi các cặp map phát ra, danh sách giá trị của từng khóa sau bước nhóm theo khóa, và đầu ra của reduce.
:::

::: hint
Khóa trung gian là từ, giá trị trung gian là định danh tài liệu. Một từ có thể xuất hiện nhiều lần trong một tài liệu.
:::

::: solution
**Câu (a).** Map nhận vị trí $p$ của dòng, không dùng tới, và nội dung dòng. Reduce nhận một từ $w$ và danh sách $L$ các định danh đã nhóm theo khóa $w$, tức $L_w$ của Định nghĩa 02.8.

```text
Map(p, dòng):
    d = context.getDocumentID()
    với mỗi từ w trong dòng:
        phát (w, d)

Reduce(w, L):
    D = tập rỗng
    với mỗi d trong L:
        thêm d vào D
    phát (w, nối các phần tử của D
             bằng dấu phẩy)
```

Map phát một cặp cho mỗi lần xuất hiện của từ, nên một từ xuất hiện hai lần trong cùng tài liệu, ở một dòng hay ở hai dòng, cho hai cặp cùng định danh. Tập $D$ của Reduce bỏ các định danh trùng đó. Định nghĩa 02.8 không quy định thứ tự của $L$, nên thứ tự các định danh ở đầu ra tùy ý, đúng yêu cầu của đề. Muốn danh sách tăng nghiêm ngặt như Định nghĩa 12.38, Reduce xếp $D$ tăng dần trước khi phát.

**Câu (b).** Mỗi tài liệu có một dòng, nên Map được gọi ba lần:

| Lần gọi | `context.getDocumentID()` | Cặp phát ra |
|---|---|---|
| dòng "data clean" | 1 | (data, 1), (clean, 1) |
| dòng "data base" | 2 | (data, 2), (base, 2) |
| dòng "clean base" | 3 | (clean, 3), (base, 3) |

Nhóm theo khóa cho ba danh sách, sai khác một hoán vị: data → [1, 2]; clean → [1, 3]; base → [2, 3]. Reduce phát (data, "1, 2"), (clean, "1, 3"), (base, "2, 3").

**Kiểm tra lại.** Sáu cặp trung gian ứng với sáu lần xuất hiện của từ trong ba tài liệu. Ba danh sách đầu ra trùng ba danh sách của đề; tổng độ dài $2+2+2=6$ bằng số cặp trung gian, vì không tài liệu nào chứa một từ hai lần.
:::

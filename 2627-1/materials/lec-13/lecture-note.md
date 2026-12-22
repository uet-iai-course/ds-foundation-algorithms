# Bài 13 — Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối

Bảng đăng ký học của Bài 12 chiếm 400 khối, còn một truy vấn có thể chỉ được cấp 3 khối bộ nhớ chính. Câu hỏi trung tâm của chương: xử lý một bảng lớn hơn bộ nhớ chính, như sắp xếp nó hay ghép nó với một bảng khác, phải đọc và ghi đĩa bao nhiêu lần? Chúng ta trả lời bằng bốn đối tượng:

- sắp xếp–trộn ngoài bộ nhớ (external sort–merge, external merge sort): tạo các đoạn (run) đã sắp vừa bộ nhớ rồi trộn chúng qua vài lượt;
- hai cải tiến của nó: đọc nhiều khối liền nhau mỗi lần, và chọn thay thế (replacement selection) để có đoạn dài hơn;
- kết nối vòng lặp lồng theo khối (block nested-loop join), cách kết nối (join) dùng được với mọi điều kiện;
- các cách kết nối nhanh hơn trong từng trường hợp: kết nối dùng chỉ mục (indexed nested-loop join) khi chỉ mục trả lời được điều kiện, kết nối trộn (merge join) và kết nối băm (hash join) khi điều kiện là phép so bằng.

[Bộ trang chiếu Bài 13](lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html) trình bày cùng chủ đề; [tệp bài tập Bài 13](material-viewer.html?doc=materials/lec-13/exercises.md&deck=lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Tính số lượt trộn và chi phí của sắp xếp–trộn ngoài bộ nhớ (Mục 1, 2).
2. Chọn số khối đệm cho mỗi đoạn và giải thích vì sao chọn thay thế tạo đoạn dài hơn (Mục 3).
3. Chứng minh tính đúng và tính chi phí của kết nối vòng lặp lồng theo khối (Mục 1, 4).
4. Tính chi phí của kết nối dùng chỉ mục, kết nối trộn và kết nối băm (Mục 5).
5. Chọn thuật toán kết nối theo kích thước quan hệ, bộ nhớ và chỉ mục sẵn có (Mục 6).

<!-- note-topic-id: lec-13-topic-01 -->
## Kiến thức tiên quyết

Số hiệu `01.k` chỉ ghi chú Bài 01; tương tự với `02.k`, `08.k`, `12.k`. Các mục có ghi CTDL nhắc lại kiến thức của học phần Cấu trúc dữ liệu và giải thuật (CTDL).

- **Khối và lượt quét** (Định nghĩa 01.4, Mệnh đề 01.5). Bộ nhớ chính chứa $M$ khối; một lượt đọc và ghi lại một tệp $b_r$ khối tốn $2b_r$ lần truyền khối (block transfer).
- **Quan hệ và tệp trên khối** (Định nghĩa 12.1, 12.2). Quan hệ $r$ có $n_r$ bản ghi, hệ số khối (blocking factor) $f_r$ bản ghi mỗi khối, chiếm $b_r=\lceil n_r/f_r\rceil$ khối.
- **Mô hình chi phí I/O** (Định nghĩa 12.3, Ví dụ 12.3). Một phép toán truyền $b$ khối và định vị (seek) $S$ lần tốn $b\,t_T+S\,t_S$; trên đĩa từ với khối 4 KB, $t_T=0{,}1$ ms, $t_S=4$ ms.
- **Bộ đệm** (Nhận xét 12.4). Khối đã nằm trong bộ đệm không tốn lần truyền hay lần định vị nào.
- **Tra cứu trên B+-Tree** (Thuật toán 12.14 TÌM(gốc, $v$), 12.15 TÌM-KHOẢNG(gốc, $lb$, $ub$), Mệnh đề 12.18, Nhận xét 12.20). Một lần tra trên B+-Tree cao $h_i$ đọc $h_i$ nút rồi các khối chứa bản ghi khớp; khi các nút trong nằm trong bộ đệm, chỉ còn nút lá và các khối bản ghi.
- **Chỉ mục băm tĩnh** (Định nghĩa 12.23, Thuật toán 12.24 TRA-BĂM-TĨNH, Nhận xét 12.26). Hàm băm đưa giá trị khóa vào một thùng; số thùng được tăng theo hệ số dự phòng (fudge factor) $d>0$; khóa lệch làm một số thùng dài hơn trung bình.
- **Trộn danh sách đã sắp** (Thuật toán 12.32 TRỘN, Mệnh đề 12.33, Mệnh đề 12.41). Hai danh sách đã sắp trộn được trong một lượt song song; với $q$ danh sách, một cấu trúc heap giữ phần tử nhỏ nhất chưa lấy của mỗi danh sách, và các phần tử ra theo thứ tự không giảm.
- **Cấu trúc heap và sắp xếp trong bộ nhớ** (CTDL; Thuật toán 12.40). Trên heap nhỏ nhất $q$ phần tử, VUN-HEAP tốn $O(q)$, LẤY-ĐỈNH và ĐẨY-VÀO tốn $O(\log(q+1))$; sắp xếp nhanh (quicksort) hay sắp xếp trộn (merge sort) sắp các bản ghi trong bộ nhớ mà không đọc ghi đĩa.

**Câu hỏi ôn nhanh.**

1. Tính $\lceil\log_2(400/3)\rceil$.
2. Đọc 100 khối liền nhau, rồi 400 khối liền nhau ở một chỗ khác trên đĩa. Tính thời gian theo mô hình chi phí I/O.
3. B+-Tree cao $h_i=4$, bộ đệm rỗng. Tính thời gian một truy vấn điểm khớp một bản ghi.

::: solution Lời giải câu hỏi ôn nhanh
1. $400/3\approx133{,}3$; vì $2^7=128<133{,}3\le256=2^8$ nên kết quả là $8$.
2. Hai lần định vị và $500$ lần truyền: $2\cdot4+500\cdot0{,}1=58$ ms.
3. Đọc 4 nút và 1 khối bản ghi, mỗi khối một lần định vị: $5\cdot4{,}1=20{,}5$ ms.
:::

## Bảng ký hiệu

Mỗi ký hiệu trong bảng giữ một nghĩa trong cả chương; $i$, $j$, $k$ làm chỉ số chạy, các ký hiệu chỉ dùng trong một khối được gọi tên ở nơi dùng.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $r$, $s$ | hai quan hệ; vòng lặp lồng: $r$ ngoài, $s$ trong; kết nối băm: $s$ dựng, $r$ dò | |
| $A$ | thuộc tính sắp xếp, hay thuộc tính kết nối chung của $r$ và $s$ | |
| $n_r$, $f_r$, $b_r$ | số bản ghi, hệ số khối, số khối của $r$; tương tự $n_s$, $f_s$, $b_s$ | số nguyên dương |
| $t_T$; $t_S$ | thời gian truyền một khối; thời gian một lần định vị | ms |
| $b$; $S$ | số lần truyền khối; số lần định vị của một phép toán | số nguyên không âm |
| $M$ | số khối bộ nhớ dành cho phép toán | số nguyên, $M\ge3$ |
| $D$ | số đoạn đã sắp sau bước tạo đoạn | số nguyên dương |
| $L$ | dãy các đoạn đã sắp hiện có trong sắp xếp ngoài | |
| $b_b$ | số khối của một lô: các khối liền nhau đọc hay ghi mỗi lần cho một đoạn hay một phân hoạch | $1\le b_b\le M/3$ |
| $K$; $p$ | số đường trộn của một lượt, $K=\lfloor M/b_b\rfloor-1$; số lượt trộn | $K\ge2$; $p\ge0$ |
| $m$; $E$ | số bản ghi cấu trúc heap giữ trong chọn thay thế; ngăn bản ghi để dành | $m=M f_r$ |
| $\theta$; $t_r\cdot t_s$ | điều kiện kết nối; bản ghi ghép từ $t_r\in r$ và $t_s\in s$ | |
| $\ell$ | số nhóm khối của quan hệ ngoài, $\ell=\lceil b_r/(M-2)\rceil$ | số nguyên dương |
| $g$ | một hàm trên miền của $A$ dùng để chia các bản ghi theo giá trị | |
| $h_i$; $c_s$ | chiều cao B+-Tree; thời gian tìm trên $s$ các bản ghi khớp một bản ghi của $r$ | ms cho $c_s$ |
| $G_s$ | nhóm các bản ghi của $s$ có cùng một giá trị $A$ (kết nối trộn) | |
| $h$; $n_h$; $r_i$, $s_i$ | hàm băm phân hoạch; số phân hoạch; phân hoạch thứ $i$ của $r$, của $s$ | $0\le i\le n_h-1$ |
| $b_{r_0}$, $b_{s_0}$ | số khối của phân hoạch 0 của $r$, của $s$ (kết nối băm lai) | |

## 1. Sắp xếp và kết nối quan hệ lớn hơn bộ nhớ

Bài 12 tìm vài bản ghi theo khóa bằng vài lần đọc khối: một truy vấn điểm trên B+-Tree của bảng đăng ký học tốn $20{,}5$ ms (Mệnh đề 12.18). Hai truy vấn sau đọc mọi bản ghi của bảng, nên đọc qua chỉ mục từng bản ghi một không rút ngắn được:

- liệt kê mọi bản ghi của bảng đăng ký học theo mã sinh viên `ID`;
- ghép mỗi bản ghi đăng ký với bản ghi của sinh viên có cùng `ID`.

Với 3 khối bộ nhớ cho một bảng 400 khối, cả hai truy vấn phải đọc bảng từng phần và ghi kết quả trung gian ra đĩa. Bài 01 (§2.4, Tình huống 01.2) đã nêu hai cách: sắp từng phần vừa bộ nhớ rồi trộn, và phép nối theo khối, tốn $2\,500$ lần truyền khi $M=20$. Chúng ta chứng minh các cách đó đúng, đếm thêm lần định vị và tìm cách nhanh hơn.

![Sơ đồ cấu trúc chương gồm hai cột. Cột trái, bài toán sắp xếp: sắp xếp–trộn ngoài bộ nhớ (Mục 2), rồi khối đệm và chọn thay thế (Mục 3). Cột phải, bài toán kết nối: vòng lặp lồng (Mục 1), vòng lặp lồng theo khối (Mục 4), rồi dùng chỉ mục, trộn, băm, băm lai (Mục 5). Mũi tên "sắp trước khi trộn" từ sắp xếp–trộn sang Mục 5. Ô dưới cùng: chọn thuật toán kết nối (Mục 6).](img/lec-13/cau-truc-bai-13.svg)

Mỗi cột đi từ thuật toán chính tới các cải tiến của nó; mũi tên ngang chỉ kết nối trộn dùng thuật toán sắp xếp của cột trái.

<!-- note-topic-id: lec-13-topic-02 -->
### 1.1 Bộ nhớ của phép toán và hai quan hệ mẫu

::: example Ví dụ 13.1 (Bảng sinh viên và bảng đăng ký học)
**Bảng sinh viên.** `student`(`ID`, `name`, `dept_name`, `tot_cred`) có một bản ghi cho mỗi sinh viên: $5\,000$ bản ghi, $50$ bản ghi mỗi khối, $5\,000/50=100$ khối (Silberschatz và cộng sự 2019, §15.5, tr. 704).

**Bảng đăng ký học.** `takes`(`ID`, `course_id`, `sec_id`, `semester`, `year`, `grade`) có một bản ghi cho mỗi lần đăng ký một lớp học phần: $10\,000$ bản ghi, $25$ bản ghi mỗi khối, $10\,000/25=400$ khối (Ví dụ 12.2).

**Thuộc tính chung.** `ID` là khóa chính của bảng sinh viên và là thành phần đầu của khóa chính bảng đăng ký học; mỗi sinh viên có trung bình $10\,000/5\,000=2$ bản ghi đăng ký.

**Lưu trữ.** Cả hai bảng lưu theo thứ tự chèn, khác tệp phân cụm của Ví dụ 12.15. Bảng đăng ký học có một B+-Tree không phân cụm (nonclustering index) trên `ID`, bậc 20, cao $h_i=4$; các bản ghi cùng `ID` thường nằm ở các khối khác nhau.

**Thiết bị.** Đĩa từ, khối 4 KB, $t_S=4$ ms, $t_T=0{,}1$ ms. Bảng đăng ký học chiếm $400\cdot4=1\,600$ KB.
:::

::: definition Định nghĩa 13.1 (Bộ nhớ của một phép toán)
Hệ quản trị cơ sở dữ liệu cấp cho mỗi phép toán của một truy vấn một vùng bộ nhớ chính riêng. **Bộ nhớ của phép toán** gồm $M$ khối; phép toán chỉ giữ dữ liệu trong $M$ khối đó, kể cả các khối đệm đọc vào và ghi ra, và phải ghi phần còn lại ra đĩa.
:::

Với $M=3$, phép toán chỉ giữ được $3/400=0{,}75\%$ bảng đăng ký học cùng lúc; với $M=25$, giữ được $6{,}25\%$.

**Mô hình đếm lần định vị.** Các thuật toán của chương đọc và ghi xen kẽ nhiều tệp, nên ta đếm một lần định vị cho mỗi lần đọc hay ghi một khối, hay một lô $b_b$ khối liền nhau, kể cả khi lần trước vừa đọc khối đứng ngay trước trong cùng tệp. Đọc trọn một đoạn đã sắp hay một phân hoạch, vốn nằm trên các khối liền nhau, liền một mạch chỉ tốn một lần định vị.

<!-- note-topic-id: lec-13-topic-03 -->
### 1.2 Sắp xếp một quan hệ lớn hơn bộ nhớ

::: definition Định nghĩa 13.2 (Bài toán sắp xếp ngoài bộ nhớ)
- **Đầu vào:** quan hệ $r$ trên $b_r$ khối; thuộc tính sắp xếp $A$; bộ nhớ $M$ khối với $M<b_r$.
- **Đầu ra:** các bản ghi của $r$ theo $A$ không giảm, phát ra tuần tự cho phép toán kế tiếp hoặc ghi ra đĩa trên các khối liền nhau.
- **Chi phí:** thời gian I/O $b\,t_T+S\,t_S$ của Định nghĩa 12.3, với $S$ đếm theo mô hình đếm lần định vị ở trên; không tính lần ghi kết quả cuối cùng, vì kết quả có thể được chuyển thẳng cho phép toán kế tiếp.

Bài toán gọi là **sắp xếp ngoài bộ nhớ** (external sorting), hay gọi tắt là sắp xếp ngoài.
:::

Ví dụ nhỏ dùng trong cả chương là mười hai bản ghi chữ–số của Silberschatz và cộng sự (2019, Hình 15.4, tr. 703), mỗi bản ghi một chữ cái và một số, theo thứ tự vào g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14. Sắp theo cặp (chữ cái, số), đầu ra là a14, a19, b14, c33, d7, d21, d31, e16, g24, m3, p2, r16.

Đầu ra đòi đọc được theo thứ tự trên các khối liền nhau. Một chỉ mục B+-Tree trên `ID` chỉ cho thứ tự logic: đi qua các lá từ trái sang phải là gặp các con trỏ bản ghi theo `ID` tăng dần. Với chỉ mục không phân cụm, hai con trỏ kề nhau ở lá thường trỏ tới hai khối khác nhau.

::: example Ví dụ 13.2 (Sắp bảng đăng ký học qua chỉ mục)
**Dữ kiện.** Bảng đăng ký học của Ví dụ 13.1 với B+-Tree không phân cụm trên `ID`; các nút lá đã nằm trong bộ đệm.

**Đọc theo thứ tự lá.** Mỗi trong $10\,000$ con trỏ dẫn tới một khối ở vị trí mới: một lần định vị và một lần truyền cho mỗi bản ghi:
$$
10\,000\,(t_S+t_T)=10\,000\cdot4{,}1=41\,000\text{ ms}.
$$

**Một lượt quét.** Đọc 400 khối liền nhau: $t_S+400\,t_T=4+40=44$ ms.

**Diễn giải.** Đọc theo chỉ mục chậm hơn một lượt quét $41\,000/44\approx932$ lần, vì mỗi bản ghi tốn một lần định vị riêng.
:::

Sắp xếp ngoài chạy trong nhiều loại hệ thống:

- hệ cơ sở dữ liệu quan hệ dùng nó cho `ORDER BY`, cho bước chuẩn bị của kết nối trộn, cho loại bản ghi trùng (`DISTINCT`) và gom nhóm (`GROUP BY`) (Silberschatz và cộng sự 2019, §15.4, tr. 701; §15.6, tr. 719–723), và khi nạp hàng loạt một B+-Tree, để mỗi nút lá chỉ được ghi một lần (§14.4.4, tr. 653–654);
- trong PostgreSQL 19, phép sắp vượt `work_mem` (mặc định 4 MB) ghi tệp tạm ra đĩa (tài liệu PostgreSQL 19, §19.4.1); `tuplesort.c` tạo đoạn bằng sắp xếp nhanh hay sắp xếp cơ số trong bộ nhớ, rồi trộn nhiều đường bằng cấu trúc heap;
- trong MapReduce, khung xử lý sắp các cặp khóa–giá trị của bước Map theo khóa trước bước Reduce (Leskovec và cộng sự 2020, §2.2, tr. 25); Hadoop ghi các đoạn đã sắp ra đĩa rồi trộn chúng (tài liệu Hadoop MapReduce).

<!-- note-topic-id: lec-13-topic-04 -->
### 1.3 Kết nối hai quan hệ

::: definition Định nghĩa 13.3 (Kết nối)
Cho hai quan hệ $r$, $s$ và một điều kiện $\theta$ trên cặp bản ghi.

- Với $t_r\in r$ và $t_s\in s$, **bản ghi ghép** $t_r\cdot t_s$ là bản ghi gồm các thuộc tính của $t_r$ nối với các thuộc tính của $t_s$.
- **Kết nối theta** (theta join) $r\bowtie_\theta s$ là tập các bản ghi ghép $t_r\cdot t_s$ với $\theta(t_r,t_s)$ đúng.
- Khi $\theta$ có dạng $r.A=s.A$, phép toán là **kết nối bằng** (equi-join). **Kết nối tự nhiên** (natural join) $r\bowtie s$ là kết nối bằng trên mọi thuộc tính chung, và mỗi thuộc tính chung chỉ giữ một lần trong bản ghi ghép.
- Trong một thuật toán duyệt hai quan hệ bằng hai vòng lặp lồng nhau, quan hệ của vòng ngoài là **quan hệ ngoài** (outer relation), quan hệ của vòng trong là **quan hệ trong** (inner relation).

Bài toán kết nối có đầu vào $r$, $s$, $\theta$ và bộ nhớ $M$ khối; đầu ra là $r\bowtie_\theta s$; chi phí đo như ở Định nghĩa 13.2 và không tính lần ghi kết quả. Bài 01 gọi phép toán này là phép nối.
:::

::: example Ví dụ 13.3 (Kết nối hai quan hệ nhỏ)
**Dữ kiện.** $r(A,B)$ có bảy bản ghi, $s(A,C)$ có năm bản ghi (Silberschatz và cộng sự 2019, Hình 15.8, tr. 710); viết a3 cho bản ghi $(a,3)$ của $r$ và aA cho bản ghi $(a,A)$ của $s$:

- $r$: a3, b1, d8, d13, f7, m5, q6;
- $s$: aA, bG, cL, dN, mB.

**Kết nối tự nhiên theo $A$.** Năm bản ghi ghép: (a, 3, A), (b, 1, G), (d, 8, N), (d, 13, N), (m, 5, B).

**Bản ghi không ghép.** f7, q6 của $r$ và cL của $s$ không có bản ghi cùng giá trị $A$ ở quan hệ kia, nên không xuất hiện trong kết quả.
:::

Cách làm thô, **kết nối vòng lặp lồng** (nested-loop join), xét mọi cặp bản ghi: với mỗi bản ghi của quan hệ ngoài, quét cả quan hệ trong.

::: algorithm Thuật toán 13.4 (Kết nối vòng lặp lồng, VÒNG-LẶP-LỒNG)
**Đầu vào.** Quan hệ $r$, $s$; điều kiện $\theta$; một khối bộ nhớ cho $r$, một khối cho $s$, một khối ra.

**Đầu ra.** $r\bowtie_\theta s$.

**Giả thiết.** $\theta$ tính được trên một cặp bản ghi; không cần chỉ mục hay thứ tự.

**Các bước.** VÒNG-LẶP-LỒNG($r$, $s$, $\theta$):

1. Đọc lần lượt từng khối của $r$; với mỗi bản ghi $t_r$ trong khối:
   - quét $s$ từ khối đầu; với mỗi bản ghi $t_s$ của $s$, nếu $\theta(t_r,t_s)$ đúng, thêm $t_r\cdot t_s$ vào khối ra.

**Dừng.** Vòng ngoài chạy $n_r$ lần, mỗi lần quét $b_s$ khối.

**Chi phí.** Trường hợp xấu nhất: $n_r\,b_s+b_r$ lần truyền, $n_r+b_r$ lần định vị. Mỗi lần quét $s$ tốn một lần định vị; mỗi khối của $r$ cũng vậy, vì đầu đọc vừa rời khỏi $s$.
:::

::: example Ví dụ 13.4 (Vòng lặp lồng trên bảng sinh viên và bảng đăng ký học)
**Dữ kiện.** Ví dụ 13.1; mỗi quan hệ có một khối bộ nhớ.

**Bảng sinh viên làm quan hệ ngoài.** $n_r=5\,000$, $b_r=100$, $b_s=400$:

- số lần truyền: $5\,000\cdot400+100=2\,000\,100$;
- số lần định vị: $5\,000+100=5\,100$;
- thời gian: $2\,000\,100\cdot0{,}1+5\,100\cdot4=200\,010+20\,400=220\,410$ ms.

**Đổi vai hai bảng.** $n_r=10\,000$, $b_r=400$, $b_s=100$: $10\,000\cdot100+400=1\,000\,400$ lần truyền, $10\,000+400=10\,400$ lần định vị, $100\,040+41\,600=141\,640$ ms.

**Trường hợp tốt nhất.** Nếu bộ nhớ đủ chứa quan hệ trong, mỗi bảng chỉ đọc một lần, liền nhau: $500$ lần truyền, $2$ lần định vị, $50+8=58$ ms.

**Diễn giải.** Cách tốt hơn trong hai cách xếp vẫn chậm hơn trường hợp tốt nhất $141\,640/58\approx2\,442$ lần; thời gian đến từ $n_r$ lần quét lại quan hệ trong.
:::

Kết nối là phép toán chính khi một truy vấn đọc dữ liệu từ nhiều bảng:

- bộ thực thi truy vấn chọn cho mỗi phép kết nối một thuật toán theo chi phí ước lượng bằng số lần truyền khối và số lần định vị (Silberschatz và cộng sự 2019, §15.1–15.2, tr. 690–692);
- PostgreSQL 19 có ba kiểu nút kết nối: vòng lặp lồng (Nested Loop), có thể quét quan hệ trong bằng chỉ mục, kết nối trộn (Merge Join) và kết nối băm (Hash Join) (tài liệu PostgreSQL 19, §51.5.1);
- MySQL dùng vòng lặp lồng theo khối với bộ đệm kết nối (join buffer) khi không dùng được chỉ mục; từ bản 8.0.18, kết nối bằng không có chỉ mục dùng kết nối băm, và từ bản 8.0.20, kết nối băm thay hẳn vòng lặp lồng theo khối (tài liệu MySQL 8.0, §10.2.1.7, "Hash Join Optimization");
- Apache Spark SQL 4.3.0 gửi trọn bảng nhỏ hơn 10 MB tới mọi máy rồi kết nối băm tại chỗ (broadcast hash join) (tài liệu Spark SQL, "Performance Tuning");
- MapReduce kết nối hai quan hệ bằng cách dùng giá trị thuộc tính chung làm khóa, nên các bản ghi cùng giá trị gặp nhau ở một tác vụ Reduce (Leskovec và cộng sự 2020, §2.3.7, tr. 37).

::: exercise Bài tập 13.1 (Kết nối vòng lặp lồng; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.3, tr. 736)
Quan hệ $r_1(A,B,C)$ có $20\,000$ bản ghi, 25 bản ghi mỗi khối; quan hệ $r_2(C,D,E)$ có $45\,000$ bản ghi, 30 bản ghi mỗi khối. Ước lượng số lần truyền khối và số lần định vị khi tính $r_1\bowtie r_2$ bằng kết nối vòng lặp lồng, với mỗi quan hệ một khối bộ nhớ.

- (a) $r_1$ làm quan hệ ngoài.
- (b) $r_2$ làm quan hệ ngoài.
:::

::: hint
Tính số khối $b_1$, $b_2$ trước, rồi dùng công thức chi phí của Thuật toán 13.4 với $n_r$ là số bản ghi của quan hệ ngoài.
:::

::: solution
Số khối: $b_1=20\,000/25=800$, $b_2=45\,000/30=1\,500$.

**Câu (a).** $n_r=20\,000$: $20\,000\cdot1\,500+800=30\,000\,800$ lần truyền; $20\,000+800=20\,800$ lần định vị.

**Câu (b).** $n_r=45\,000$: $45\,000\cdot800+1\,500=36\,001\,500$ lần truyền; $45\,000+1\,500=46\,500$ lần định vị.

**Kiểm tra lại.** Số hạng chính $n_1\,b_2=3\cdot10^7$ của (a) nhỏ hơn $n_2\,b_1=3{,}6\cdot10^7$ của (b), khớp hai kết quả.
:::

**Câu hỏi tự kiểm tra.**

1. Giả sử bảng đăng ký học lưu phân cụm theo `ID` như Ví dụ 12.15, các nút lá của chỉ mục đã nằm trong bộ đệm. Tính thời gian đọc mọi bản ghi theo thứ tự lá, và so với Ví dụ 13.2.
2. Ở Ví dụ 13.4, đặt bảng đăng ký học (nhiều bản ghi hơn) làm quan hệ ngoài làm giảm số lần truyền nhưng tăng số lần định vị. Giải thích bằng hai số hạng của công thức chi phí.

::: solution Lời giải câu hỏi tự kiểm tra
1. Tệp phân cụm theo `ID` đặt các bản ghi theo đúng thứ tự lá trên 400 khối liền nhau, nên đọc theo thứ tự lá là một lượt quét: $t_S+400\,t_T=44$ ms, so với $41\,000$ ms khi chỉ mục không phân cụm.
2. Số hạng chính của số lần truyền là $n_r\,b_s$: $10\,000\cdot100=10^6$ nhỏ hơn $5\,000\cdot400=2\cdot10^6$. Số lần định vị là $n_r+b_r$, tăng theo $n_r$: $10\,400$ so với $5\,100$.
:::

Hai cách làm thô trả giá cho mỗi bản ghi: sắp qua chỉ mục tốn một lần định vị cho mỗi bản ghi, vòng lặp lồng quét lại bảng đăng ký học $5\,000$ lần. Muốn nhanh hơn, mỗi khối phải được đọc ít lần, theo các khối liền nhau.

## 2. Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ

Cần sắp 400 khối của bảng đăng ký học theo `ID` với $M=3$ hay $M=25$ khối bộ nhớ; đọc qua chỉ mục tốn $41\,000$ ms (Ví dụ 13.2).

<!-- note-topic-id: lec-13-topic-05 -->
### 2.1 Tính chất của bài toán sắp xếp ngoài

Bốn tính chất của bài toán và của thiết bị dẫn tới thuật toán:

- đọc khối liền nhau rẻ hơn đọc khối rải rác: 400 khối liền nhau tốn $44$ ms, 400 khối rải rác tốn $1\,640$ ms (Ví dụ 12.3);
- $M$ khối bản ghi nằm trong bộ nhớ được sắp mà không tốn lần đọc ghi đĩa nào;
- trộn $K$ dãy đã sắp chỉ cần biết bản ghi nhỏ nhất chưa lấy của mỗi dãy, nên mỗi dãy chỉ cần một khối trong bộ nhớ;
- mỗi lần trộn $K$ dãy thành một dãy, số dãy giảm $K$ lần.

::: definition Định nghĩa 13.5 (Đoạn đã sắp, lượt trộn $K$ đường)
- Một **đoạn đã sắp** (run, sorted run), gọi tắt là **đoạn**, là một dãy bản ghi theo $A$ không giảm, lưu trên các khối liền nhau của đĩa.
- **Trộn $K$ đường** ($K$-way merge) là phép biến $K$ đoạn thành một đoạn chứa đúng các bản ghi của chúng.
- Một **lượt trộn** (merge pass) chia dãy các đoạn hiện có thành các nhóm $K$ đoạn liền nhau (nhóm cuối có thể ít hơn) và trộn mỗi nhóm thành một đoạn mới. Mỗi lượt trộn đọc mỗi khối của quan hệ một lần.
:::

Ví dụ: với mười hai bản ghi chữ–số, mỗi khối một bản ghi, [a19, d31, g24] và [b14, c33, e16] là hai đoạn đã sắp; trộn hai đường cho đoạn [a19, b14, c33, d31, e16, g24].

Phi ví dụ: chia mười hai bản ghi thành bốn nhóm ba bản ghi liền nhau mà không sắp trong nhóm. Hai nhóm đầu [g24, a19, d31] và [c33, b14, e16] vi phạm điều kiện "theo $A$ không giảm". Trộn chúng bằng cùng cách so bản ghi đầu của mỗi nhóm cho c33, b14, e16, g24, a19, d31: c33 ra trước b14, nên kết quả không sắp.

::: proposition Mệnh đề 13.6 (Trộn $q$ đoạn với $q+1$ khối bộ nhớ)
**Giả thiết.** $q\ge1$ đoạn đã sắp nằm trên đĩa, tổng cộng $T$ bản ghi, $f_r$ bản ghi mỗi khối; bộ nhớ có một khối đệm cho mỗi đoạn, một khối ra, và một cấu trúc heap giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn còn bản ghi.

**Kết luận.** Lấy lặp đỉnh heap, rồi đẩy vào bản ghi kế của cùng đoạn, cho ra $T$ bản ghi theo $A$ không giảm. Mỗi khối đầu vào được đọc đúng một lần, khi khối trước của cùng đoạn đã hết; số khối ghi ra là $\lceil T/f_r\rceil$.
:::

::: proof
**Thứ tự ra.** Heap luôn giữ đúng bản ghi nhỏ nhất chưa lấy của mỗi đoạn còn bản ghi: ban đầu nó giữ bản ghi đầu của mỗi đoạn; khi đỉnh thuộc đoạn $j$ được lấy, bản ghi kế của đoạn $j$ được đẩy vào, và vì đoạn $j$ đã sắp, bản ghi đó nhỏ nhất trong phần chưa lấy của đoạn $j$. Vậy đỉnh heap nhỏ nhất trong các bản ghi đầu của những phần còn lại. Mỗi phần còn lại đã sắp, nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy, và các bản ghi ra theo thứ tự không giảm.

**Đếm.** Mỗi bản ghi vào và ra khỏi heap đúng một lần. Bản ghi kế của một đoạn chỉ cần khi bản ghi trước của nó vừa ra khỏi heap, nên một khối chỉ được đọc khi khối trước của cùng đoạn đã hết, và mỗi khối được đọc đúng một lần. Khối ra được ghi mỗi khi đầy và một lần cuối: $\lceil T/f_r\rceil$ khối. $\square$
:::

![Bộ nhớ M khối khi trộn: K = M − 1 khối đệm vào, mỗi khối nối với một đoạn trên đĩa, và một khối ra nối với đoạn mới trên đĩa.](img/lec-13/bo-nho-tron.svg)

Hình là bộ nhớ của Mệnh đề 13.6 với $M=K+1$: mỗi đoạn chiếm một khối, nên $M$ khối trộn được $M-1$ đoạn một lúc.

::: lemma Bổ đề 13.7 (Số lượt trộn)
**Giả thiết.** $D\ge2$ đoạn; mỗi lượt trộn $K\ge2$ đường như Định nghĩa 13.5.

**Kết luận.** Sau lượt thứ $j$ còn $\lceil D/K^j\rceil$ đoạn; số lượt cho tới khi còn một đoạn là $p=\lceil\log_KD\rceil$.
:::

::: proof
**Quy nạp theo $j$.** Với $j=0$ có $D=\lceil D/K^0\rceil$ đoạn. Giả sử sau lượt $j$ còn $D_j=\lceil D/K^j\rceil$ đoạn. Lượt $j+1$ chia $D_j$ đoạn thành các nhóm $K$ đoạn, nhóm cuối có thể ít hơn, nên tạo $\lceil D_j/K\rceil$ đoạn. Với số thực $x>0$ và số nguyên dương $K$, $\lceil\lceil x\rceil/K\rceil=\lceil x/K\rceil$, nên $D_{j+1}=\lceil D/K^{j+1}\rceil$.

**Số lượt.** Số đoạn $D_j$ bằng 1 khi và chỉ khi $D\le K^j$, tức $j\ge\log_KD$. Số nguyên nhỏ nhất thỏa điều đó là $\lceil\log_KD\rceil$. $\square$
:::

<!-- note-topic-id: lec-13-topic-06 -->
### 2.2 Tạo đoạn đã sắp và trộn nhiều đường

Thuật toán tương tự sắp xếp trộn trong bộ nhớ, nhưng khác ở ba điểm: các đoạn ban đầu dài $M$ khối thay cho một phần tử, mỗi đoạn nằm trên đĩa, và mỗi lượt trộn $M-1$ đoạn một lúc thay cho hai. Với $b_r$ khối, bước đầu tạo $D=\lceil b_r/M\rceil$ đoạn, và Bổ đề 13.7 cho số lượt $\lceil\log_{M-1}D\rceil$.

::: algorithm Thuật toán 13.8 (Sắp xếp–trộn ngoài bộ nhớ: SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN, TRỘN-NHIỀU-ĐƯỜNG)
**Đầu vào.** Quan hệ $r$ trên $b_r$ khối liền nhau; thuộc tính sắp xếp $A$; bộ nhớ $M\ge3$ khối.

**Đầu ra.** Các bản ghi của $r$ theo $A$ không giảm.

**Giả thiết.** Mỗi đoạn có một khối đệm vào, nên số đường trộn là $K=M-1$; sắp xếp trong bộ nhớ và cấu trúc heap không tốn I/O.

**Các bước.**

- SẮP-XẾP-NGOÀI($r$, $M$):
  1. *tạo đoạn:* $L\leftarrow$ TẠO-ĐOẠN($r$, $M$).
  2. *lượt trộn $j$:* trong khi $L$ có hơn $K$ đoạn, $L\leftarrow$ MỘT-LƯỢT-TRỘN($L$, $K$).
  3. *lượt cuối:* TRỘN-NHIỀU-ĐƯỜNG($L$), chuyển các bản ghi ra thẳng cho phép toán kế tiếp, không ghi ra đĩa.
- TẠO-ĐOẠN($r$, $M$): lặp cho tới khi đọc hết $r$:
  1. đọc $M$ khối kế tiếp (hay phần còn lại) vào bộ nhớ;
  2. sắp các bản ghi trong bộ nhớ theo $A$;
  3. ghi chúng ra các khối liền nhau thành một đoạn mới và thêm đoạn vào $L$.
- MỘT-LƯỢT-TRỘN($L$, $K$):
  1. Chia $L$ thành các nhóm $K$ đoạn liền nhau, nhóm cuối có thể ít hơn;
  2. với mỗi nhóm, gọi TRỘN-NHIỀU-ĐƯỜNG và ghi đoạn kết quả ra đĩa;
  3. trả dãy các đoạn mới.
- TRỘN-NHIỀU-ĐƯỜNG($L_1,\ldots,L_q$), $q\le K$, là cách trộn của Mệnh đề 13.6:
  1. *nạp khối đầu:* đọc khối đầu của mỗi đoạn vào khối đệm của nó; VUN-HEAP trên bản ghi đầu của mỗi đoạn.
  2. Trong khi heap khác rỗng:
     - *lấy bản ghi nhỏ nhất:* LẤY-ĐỈNH ra bản ghi $t$ của đoạn $L_i$, thêm $t$ vào khối ra; khối ra đầy thì ghi ra đĩa;
     - *nạp khối kế tiếp:* nếu khối đệm của $L_i$ đã hết và $L_i$ còn khối, đọc khối kế tiếp của $L_i$;
     - nếu $L_i$ còn bản ghi, ĐẨY-VÀO heap bản ghi kế của $L_i$.
  3. Ghi khối ra cuối cùng nếu còn bản ghi.

**Dừng.** Mỗi lượt đưa $D$ đoạn về $\lceil D/K\rceil<D$ đoạn vì $K\ge2$; trong mỗi lần trộn, mỗi lần LẤY-ĐỈNH bớt một bản ghi chưa xuất.

**Trường hợp biên.** Khi $b_r\le M$, TẠO-ĐOẠN cho một đoạn, và một lần sắp trong bộ nhớ là xong.

**Chi phí.** $b_r(2p+1)$ lần truyền với $p=\lceil\log_{M-1}(b_r/M)\rceil$.
:::

::: example Ví dụ 13.5 (Sắp mười hai bản ghi với ba khối bộ nhớ)
**Dữ kiện.** Mười hai bản ghi chữ–số theo thứ tự g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14; $f_r=1$, nên $b_r=12$; $M=3$, nên $K=2$.

**Tạo đoạn.** TẠO-ĐOẠN đọc 3 khối một lần và sắp trong bộ nhớ:

| Khối đọc vào | Đoạn ghi ra |
|---|---|
| g24, a19, d31 | [a19, d31, g24] |
| c33, b14, e16 | [b14, c33, e16] |
| r16, d21, m3 | [d21, m3, r16] |
| p2, d7, a14 | [a14, d7, p2] |

Bước tạo đoạn cho $D=\lceil12/3\rceil=4$ đoạn. Vì $4>K=2$, chạy MỘT-LƯỢT-TRỘN.

**Lượt trộn 1.** Hai nhóm, mỗi nhóm hai đoạn. Vết TRỘN-NHIỀU-ĐƯỜNG của nhóm đầu:

| Heap trước | Lấy bản ghi nhỏ nhất | Nạp khối kế tiếp; đẩy vào | Đoạn mới đến lúc này |
|---|---|---|---|
| a19, b14 | a19 | d31 | a19 |
| b14, d31 | b14 | c33 | a19, b14 |
| c33, d31 | c33 | e16 | a19, b14, c33 |
| d31, e16 | d31 | g24 | a19, b14, c33, d31 |
| e16, g24 | e16 | đoạn 2 hết | a19, b14, c33, d31, e16 |
| g24 | g24 | đoạn 1 hết | a19, b14, c33, d31, e16, g24 |

Nhóm sau trộn [d21, m3, r16] với [a14, d7, p2] thành [a14, d7, d21, m3, p2, r16]. Còn 2 đoạn, không còn hơn $K$.

**Lượt cuối.** TRỘN-NHIỀU-ĐƯỜNG trên hai đoạn cho a14, a19, b14, c33, d7, d21, d31, e16, g24, m3, p2, r16, chuyển thẳng ra ngoài.

**Kiểm tra lại.** Bổ đề 13.7: $p=\lceil\log_24\rceil=2$ lượt, khớp lượt 1 và lượt cuối.
:::

![Sắp mười hai bản ghi với M = 3. Cột trái: mười hai bản ghi theo thứ tự vào. Cột thứ hai: bốn đoạn sau bước tạo đoạn. Cột thứ ba: hai đoạn sau lượt 1, mỗi đoạn tô cùng màu với hai đoạn đã trộn thành nó. Cột phải: dãy đã sắp sau lượt cuối.](img/lec-13/sap-xep-12-ban-ghi.svg)

Cột thứ hai và thứ ba của hình là dãy $L$ sau bước tạo đoạn và sau lượt 1; số đoạn giảm $4\to2\to1$ như Bổ đề 13.7.

<!-- note-topic-id: lec-13-topic-07 -->
### 2.3 Cài đặt sắp xếp–trộn ngoài bộ nhớ

Gói thực hành của chương (`materials/lec-13/code/`) chạy Thuật toán 13.8 trên một đĩa mô phỏng:

- lớp `Dia` trong `dem_khoi.py` đếm lần truyền và lần định vị; `doc_ngau_nhien`, `ghi_ngau_nhien` luôn tính một lần định vị;
- heap của TRỘN-NHIỀU-ĐƯỜNG là `heapq`, phần tử là bộ (khóa, chỉ số đoạn, bản ghi);
- `doc_lo`, `ghi_lo` đọc, ghi một lô $b_b$ khối liền nhau với một lần định vị; Thuật toán 13.8 ứng với $b_b=1$.

```python fold
def tao_doan(dia, tep, M, f_r, khoa):
    """TẠO-ĐOẠN: đọc M khối một lần, sắp trong bộ nhớ, ghi thành một đoạn.

    Trả danh sách đoạn; mỗi đoạn là danh sách số hiệu khối trên đĩa.
    Mỗi đoạn tốn một lần định vị để đọc và một lần định vị để ghi.
    """
    cac_doan = []
    for i in range(0, len(tep), M):
        nhom = tep[i:i + M]                      # M khối kế tiếp, hoặc phần còn lại
        dia.dinh_vi(nhom[0])
        bo_nho = [t for k in nhom for t in dia.doc(k)]
        bo_nho.sort(key=khoa)                    # sắp trong bộ nhớ, không tốn I/O
        so_khoi = -(-len(bo_nho) // f_r)
        dau = dia.cap_khoi(so_khoi)
        doan = list(range(dau, dau + so_khoi))
        dia.dinh_vi(dau)
        for j, k in enumerate(doan):             # ghi đoạn ra các khối liền nhau
            dia.ghi(k, bo_nho[j * f_r:(j + 1) * f_r])
        cac_doan.append(doan)
    return cac_doan
```

```python fold
def doc_lo(dia, doan, vi_tri, b_b):
    """ĐỌC-LÔ: đọc tối đa b_b khối liền nhau của đoạn từ vị trí vi_tri.

    Một lần định vị cho cả lô. Trả (các bản ghi của lô, vị trí khối kế tiếp).
    """
    lo = doan[vi_tri:vi_tri + b_b]
    dia.dinh_vi(lo[0])
    return [t for k in lo for t in dia.doc(k)], vi_tri + len(lo)


def ghi_lo(dia, ban_ghi, f_r):
    """Ghi các bản ghi ra khối mới cấp, liền nhau; một lần định vị. Trả số hiệu khối."""
    so_khoi = -(-len(ban_ghi) // f_r)
    dau = dia.cap_khoi(so_khoi)
    dia.dinh_vi(dau)
    for j in range(so_khoi):
        dia.ghi(dau + j, ban_ghi[j * f_r:(j + 1) * f_r])
    return list(range(dau, dau + so_khoi))
```

```python fold
def tron_nhieu_duong(dia, cac_doan, f_r, khoa, b_b=1, ghi_ra=True):
    """TRỘN-NHIỀU-ĐƯỜNG: trộn q đoạn đã sắp bằng một cấu trúc heap, b_b khối đệm
    mỗi đoạn. ghi_ra=False (lượt cuối): không ghi ra đĩa. Trả (đoạn mới, dãy đã trộn)."""
    dem, vi_tri, H = [], [], []
    for i, doan in enumerate(cac_doan):          # nạp khối đầu
        lo, vt = doc_lo(dia, doan, 0, b_b)
        dem.append(lo[::-1])                     # đảo để lấy bản ghi đầu bằng pop()
        vi_tri.append(vt)
        t = dem[i].pop()
        H.append((khoa(t), i, t))
    heapq.heapify(H)                             # VUN-HEAP
    ra, doan_moi, da_phat = [], [], []
    while H:
        _, i, t = heapq.heappop(H)               # lấy bản ghi nhỏ nhất: LẤY-ĐỈNH
        ra.append(t)
        da_phat.append(t)
        if ghi_ra and len(ra) == b_b * f_r:      # khối ra đầy: ghi một lô
            doan_moi += ghi_lo(dia, ra, f_r)
            ra = []
        if not dem[i] and vi_tri[i] < len(cac_doan[i]):   # nạp khối kế tiếp
            lo, vi_tri[i] = doc_lo(dia, cac_doan[i], vi_tri[i], b_b)
            dem[i] = lo[::-1]
        if dem[i]:
            t = dem[i].pop()
            heapq.heappush(H, (khoa(t), i, t))   # ĐẨY-VÀO
    if ghi_ra and ra:
        doan_moi += ghi_lo(dia, ra, f_r)
    return (doan_moi if ghi_ra else None), da_phat
```

```python fold
def mot_luot_tron(dia, cac_doan, K, f_r, khoa, b_b=1):
    """MỘT-LƯỢT-TRỘN: trộn từng nhóm K đoạn liền nhau thành một đoạn mới.

    Nhóm cuối có thể ít hơn K đoạn, kể cả một đoạn (khi đó đoạn được chép).
    """
    moi = []
    for i in range(0, len(cac_doan), K):
        doan, _ = tron_nhieu_duong(dia, cac_doan[i:i + K], f_r, khoa, b_b)
        moi.append(doan)
    return moi


def sap_xep_ngoai(dia, tep, M, f_r, khoa, b_b=1, vet=None):
    """SẮP-XẾP-NGOÀI: trả (dãy bản ghi đã sắp, số lượt trộn p).

    Số đường trộn K = floor(M / b_b) - 1. Lượt cuối không ghi kết quả ra đĩa.
    vet (nếu có) nhận nội dung các đoạn sau bước tạo đoạn và sau mỗi lượt.
    """
    if len(tep) <= M:                            # vừa bộ nhớ: sắp một lần
        dia.dinh_vi(tep[0])
        return sorted((t for k in tep for t in dia.doc(k)), key=khoa), 0
    K = M // b_b - 1
    if K < 2:
        raise ValueError("cần M >= 3 b_b để trộn ít nhất hai đường")
    L = tao_doan(dia, tep, M, f_r, khoa)         # tạo đoạn
    p = 0
    while len(L) > K:                            # lượt trộn j
        if vet is not None:
            vet.append([doc_tep(dia, d) for d in L])
        L = mot_luot_tron(dia, L, K, f_r, khoa, b_b)
        p += 1
    if vet is not None:
        vet.append([doc_tep(dia, d) for d in L])
    _, ket_qua = tron_nhieu_duong(dia, L, f_r, khoa, b_b, ghi_ra=False)   # lượt cuối
    return ket_qua, p + 1
```

Chạy `python3 sap_xep_ngoai.py` in bốn đoạn, hai đoạn và dãy kết quả của Ví dụ 13.5, cùng số lần truyền và lần định vị đếm trên đĩa mô phỏng.

<!-- note-topic-id: lec-13-topic-08 -->
### 2.4 Tính đúng và chi phí

::: proposition Mệnh đề 13.9 (Tính đúng của sắp xếp–trộn ngoài bộ nhớ)
**Giả thiết.** Quan hệ $r$ trên $b_r>M$ khối; $M\ge3$.

**Kết luận.** Thuật toán 13.8 dừng sau $p=\lceil\log_{M-1}D\rceil$ lượt, $D=\lceil b_r/M\rceil$, và xuất mọi bản ghi của $r$ theo $A$ không giảm, mỗi bản ghi đúng một lần.
:::

::: proof
Bất biến: trước mỗi lượt, mỗi đoạn trong $L$ đã sắp, và các đoạn của $L$ chia tập bản ghi của $r$ thành các phần rời nhau (mỗi bản ghi nằm trong đúng một đoạn).

**Khởi tạo.** Bước *tạo đoạn* chia $r$ thành các nhóm $M$ khối rời nhau và sắp mỗi nhóm, nên $L$ gồm $D$ đoạn đã sắp, rời nhau, phủ $r$.

**Duy trì.** Bước *lượt trộn $j$* thay mỗi nhóm $K$ đoạn bằng một đoạn. Theo Mệnh đề 13.6, đoạn mới đã sắp và chứa đúng các bản ghi của các đoạn trong nhóm; các nhóm rời nhau, nên các đoạn mới vẫn rời nhau và phủ $r$.

**Kết thúc.** Theo Bổ đề 13.7, sau $p-1$ lượt còn $\lceil D/K^{p-1}\rceil$ đoạn, không quá $K$ đoạn và hơn một đoạn. Bước *lượt cuối* trộn chúng; Mệnh đề 13.6 cho dãy ra đã sắp gồm mọi bản ghi của $r$, mỗi bản ghi một lần. $\square$
:::

::: theorem Định lý 13.10 (Chi phí của sắp xếp–trộn ngoài bộ nhớ)
**Giả thiết.** $b_r>M\ge3$; mỗi đoạn một khối đệm ($b_b=1$); đọc và ghi một khối có cùng giá; không tính lần ghi kết quả cuối.

**Kết luận.** Với $p=\lceil\log_{M-1}(b_r/M)\rceil$ lượt trộn, thuật toán tốn

- $b_r(2p+1)$ lần truyền;
- $2\lceil b_r/M\rceil+b_r(2p-1)$ lần định vị.
:::

::: proof
**Số lượt.** Bổ đề 13.7 với $D=\lceil b_r/M\rceil$ và $K=M-1$ cho $p=\lceil\log_{M-1}\lceil b_r/M\rceil\rceil$. Vì $(M-1)^p$ là số nguyên, $(M-1)^p\ge\lceil b_r/M\rceil$ khi và chỉ khi $(M-1)^p\ge b_r/M$, nên $p=\lceil\log_{M-1}(b_r/M)\rceil$.

**Tạo đoạn.** Mỗi khối được đọc một lần và ghi một lần: $2b_r$ lần truyền (Mệnh đề 01.5(b)). Mỗi đoạn được đọc liền một mạch và ghi liền một mạch: $2\lceil b_r/M\rceil$ lần định vị.

**Lượt $1$ tới $p-1$.** Mỗi lượt đọc và ghi mỗi khối một lần: $2b_r$ lần truyền. Lượt trộn đọc xen kẽ các đoạn và ghi xen kẽ với các lần đọc, nên mỗi khối đọc vào và mỗi khối ghi ra tốn một lần định vị: $2b_r$ lần định vị mỗi lượt.

**Lượt cuối.** Chỉ đọc: $b_r$ lần truyền, $b_r$ lần định vị.

**Cộng lại.** Số lần truyền $2b_r+2b_r(p-1)+b_r=b_r(2p+1)$. Số lần định vị $2\lceil b_r/M\rceil+2b_r(p-1)+b_r=2\lceil b_r/M\rceil+b_r(2p-1)$. $\square$
:::

Số lượt tăng theo logarit cơ số $M-1$ của số đoạn: tăng $M$ thì cả số đoạn lẫn số lượt đều không tăng.

::: example Ví dụ 13.6 (Chi phí sắp bảng đăng ký học)
**Dữ kiện.** $b_r=400$; $t_S=4$ ms, $t_T=0{,}1$ ms.

**$M=3$.** $D=\lceil400/3\rceil=134$; $K=2$; $p=\lceil\log_2134\rceil=8$ vì $2^7=128<134\le256$.

- số lần truyền: $400\,(2\cdot8+1)=6\,800$;
- số lần định vị: $2\cdot134+400\,(2\cdot8-1)=268+6\,000=6\,268$;
- thời gian: $6\,800\cdot0{,}1+6\,268\cdot4=680+25\,072=25\,752$ ms.

**$M=25$.** $D=\lceil400/25\rceil=16$; $K=24$; $p=\lceil\log_{24}16\rceil=1$.

- số lần truyền: $400\,(2+1)=1\,200$;
- số lần định vị: $2\cdot16+400\cdot1=432$;
- thời gian: $120+1\,728=1\,848$ ms.

**Diễn giải.** So với $41\,000$ ms của Ví dụ 13.2, sắp xếp–trộn nhanh hơn $1{,}6$ lần khi $M=3$ và $22$ lần khi $M=25$. Với $M=3$, lần định vị chiếm $25\,072$ trong $25\,752$ ms, khoảng $97\%$.
:::

::: remark Nhận xét 13.11 (Khi nào một lượt trộn là đủ)
Chi phí của Định lý 13.10 chỉ phụ thuộc $b_r$ và $M$, không phụ thuộc thứ tự đầu vào. Khi $M<b_r\le M(M-1)$, có $D\le M-1$ đoạn, nên $p=1$: một lần đọc ghi để tạo đoạn và một lần đọc để trộn. Một lượt là đủ khi $M$ cỡ $\sqrt{b_r}$: với $b_r=400$, cần $M\ge21$.
:::

::: exercise Bài tập 13.2 (Các đoạn qua từng lượt; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.1, tr. 736)
Giả sử mỗi khối chứa một bản ghi và bộ nhớ chứa nhiều nhất ba khối. Viết các đoạn được tạo ở mỗi lượt khi sắp xếp–trộn ngoài bộ nhớ sắp các bản ghi sau theo thuộc tính thứ nhất: (kangaroo, 17), (wallaby, 21), (emu, 1), (wombat, 13), (platypus, 3), (lion, 8), (warthog, 4), (zebra, 11), (meerkat, 6), (hyena, 9), (hornbill, 2), (baboon, 12).
:::

::: hint
Với $M=3$ và một khối đệm cho mỗi đoạn, mỗi lần trộn nhận hai đoạn. Viết bốn đoạn của bước tạo đoạn trước.
:::

::: solution
**Tạo đoạn.** Bốn nhóm ba bản ghi theo thứ tự vào, mỗi nhóm sắp trong bộ nhớ: [emu, kangaroo, wallaby], [lion, platypus, wombat], [meerkat, warthog, zebra], [baboon, hornbill, hyena].

**Lượt 1.** $K=M-1=2$: trộn hai đoạn đầu thành [emu, kangaroo, lion, platypus, wallaby, wombat]; trộn hai đoạn sau thành [baboon, hornbill, hyena, meerkat, warthog, zebra].

**Lượt 2.** Trộn hai đoạn còn lại: baboon, emu, hornbill, hyena, kangaroo, lion, meerkat, platypus, wallaby, warthog, wombat, zebra.

Sách giải bài này bằng trộn ba đường, dùng cả ba khối làm khối vào, nên lượt 1 cho hai đoạn 9 và 3 bản ghi; Thuật toán 13.8 giữ một khối ra nên trộn hai đường. Cả hai cách đều cần 2 lượt.

**Kiểm tra lại.** Dãy cuối có đủ mười hai tên theo thứ tự chữ cái; $D=4$ cho $p=\lceil\log_24\rceil=2$ lượt.
:::

**Câu hỏi tự kiểm tra.**

1. Trong chứng minh Bổ đề 13.7, câu "Lượt $j+1$ chia $D_j$ đoạn thành các nhóm $K$ đoạn" dùng điều kiện nào của lượt trộn?
2. Với $b_r=1\,000$ và $M=30$, tính số lượt trộn và số lần truyền theo Định lý 13.10.

::: solution Lời giải câu hỏi tự kiểm tra
1. Mỗi nhóm của lượt gồm đúng $K$ đoạn liền nhau, trừ nhóm cuối; vì vậy $D_j$ đoạn cho $\lceil D_j/K\rceil$ đoạn.
2. $D=\lceil1\,000/30\rceil=34>K=29$, và $29^2=841\ge34$, nên $p=2$; số lần truyền $1\,000\,(2\cdot2+1)=5\,000$.
:::

Sắp xếp–trộn ngoài bộ nhớ sắp bảng đăng ký học trong $25\,752$ ms với $M=3$ và $1\,848$ ms với $M=25$. Hai phần của chi phí còn lớn: mỗi khối đọc ở một lượt trộn tốn một lần định vị, và số lượt $\lceil\log_{M-1}D\rceil$ tăng theo số đoạn $D$.

## 3. Khối đệm cho mỗi đoạn và chọn thay thế

Với $M=25$, sắp bảng đăng ký học tốn $1\,848$ ms, trong đó $432\cdot4=1\,728$ ms là thời gian định vị; với $M=3$, sắp cần 8 lượt trộn.

<!-- note-topic-id: lec-13-topic-09 -->
### 3.1 Đọc nhiều khối liền nhau cho mỗi đoạn

Nếu mỗi lần nạp, ta đọc một lô $b_b$ khối liền nhau của một đoạn, một lần định vị phục vụ $b_b$ khối. Đổi lại, mỗi đoạn chiếm $b_b$ khối bộ nhớ, khối ra cũng vậy, nên chỉ còn $K=\lfloor M/b_b\rfloor-1$ đoạn trộn được cùng lúc, và số lượt có thể tăng.

![Bộ nhớ M khối khi mỗi đoạn có b_b khối đệm: mỗi đoạn trên đĩa nối với một lô b_b khối vào, khối ra cũng gồm b_b khối, nên số đoạn trộn cùng lúc giảm còn ⌊M/b_b⌋ − 1.](img/lec-13/bo-nho-lo.svg)

::: algorithm Thuật toán 13.12 (Trộn nhiều đường theo lô: TRỘN-NHIỀU-ĐƯỜNG với lô $b_b$, ĐỌC-LÔ)
**Đầu vào.** Như Thuật toán 13.8, thêm số khối $b_b$ của một lô, với $\lfloor M/b_b\rfloor-1\ge2$.

**Đầu ra.** Như Thuật toán 13.8.

**Các bước.** SẮP-XẾP-NGOÀI và MỘT-LƯỢT-TRỘN giữ nguyên với $K=\lfloor M/b_b\rfloor-1$. TRỘN-NHIỀU-ĐƯỜNG($L_1,\ldots,L_q$; $b_b$) đổi hai bước, và $b_b=1$ cho lại Thuật toán 13.8:

- *nạp khối đầu* và *nạp khối kế tiếp* gọi ĐỌC-LÔ($L_i$): đọc tối đa $b_b$ khối liền nhau kế tiếp của $L_i$ với một lần định vị;
- khối ra gồm $b_b$ khối, ghi ra đĩa liền một mạch khi đầy.

**Chi phí.** $b_r(2p+1)$ lần truyền với $p=\lceil\log_K(b_r/M)\rceil$; mỗi lô đọc hay ghi trong lượt trộn tốn một lần định vị.
:::

::: proposition Mệnh đề 13.13 (Chi phí với $b_b$ khối đệm)
**Giả thiết.** $b_r>M$; mỗi đoạn và khối ra có $b_b$ khối đệm, $K=\lfloor M/b_b\rfloor-1\ge2$; số khối của mỗi đoạn chia hết cho $b_b$.

**Kết luận.** Với $p=\lceil\log_K(b_r/M)\rceil$ lượt trộn, thuật toán tốn

- $b_r(2p+1)$ lần truyền;
- $2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$ lần định vị.
:::

::: proof
Đếm như chứng minh Định lý 13.10, với hai thay đổi. Số lượt là $\lceil\log_K(b_r/M)\rceil$ theo Bổ đề 13.7 với $K=\lfloor M/b_b\rfloor-1$. Trong mỗi lượt trộn, các khối được đọc theo lô $b_b$ khối liền nhau của cùng một đoạn, mỗi lô một lần định vị; vì số khối mỗi đoạn chia hết cho $b_b$, mỗi lượt đọc $\lceil b_r/b_b\rceil$ lô, và ghi cũng $\lceil b_r/b_b\rceil$ lô. Số lần truyền không đổi vì mỗi khối vẫn được đọc và ghi đúng một lần mỗi lượt. Bước tạo đoạn giữ $2\lceil b_r/M\rceil$ lần định vị. Cộng lại: $2\lceil b_r/M\rceil+2\lceil b_r/b_b\rceil(p-1)+\lceil b_r/b_b\rceil$. $\square$
:::

::: example Ví dụ 13.7 (Chọn $b_b$ cho bảng đăng ký học, $M=25$)
**Dữ kiện.** $b_r=400$, $M=25$, nên $D=16$ đoạn; $t_S=4$ ms, $t_T=0{,}1$ ms.

**Dòng $b_b=5$, tính đủ.** $K=\lfloor25/5\rfloor-1=4$; $p=\lceil\log_416\rceil=2$.

- số lần truyền: $400\,(2\cdot2+1)=2\,000$;
- số lần định vị: $2\cdot16+\lceil400/5\rceil\cdot3=32+240=272$;
- thời gian: $200+272\cdot4=200+1\,088=1\,288$ ms.

**Các dòng khác.** Mỗi đoạn ban đầu dài 25 khối, chia hết cho $b_b$ chỉ khi $b_b\in\{1,5\}$; hai dòng này tính theo Mệnh đề 13.13. Với $b_b=2,4,6,8$, lô cuối của mỗi đoạn ngắn hơn $b_b$ khối và tốn thêm lần định vị, nên số lần định vị trong bảng là số đếm trực tiếp trên đĩa mô phỏng của gói thực hành:

| $b_b$ | $K$ | $p$ | Số lần truyền | Số lần định vị | Thời gian (ms) |
|---:|---:|---:|---:|---:|---:|
| 1 | 24 | 1 | 1 200 | $32+400=432$ | 1 848 |
| 2 | 11 | 2 | 2 000 | 642 (đếm) | 2 768 |
| 4 | 5 | 2 | 2 000 | 350 (đếm) | 1 600 |
| 5 | 4 | 2 | 2 000 | $32+80\cdot3=272$ | 1 288 |
| 6 | 3 | 3 | 2 800 | 388 (đếm) | 1 832 |
| 8 | 2 | 4 | 3 600 | 412 (đếm) | 2 008 |

**Diễn giải.** Với $b_b=2$, $K=11<D=16$, nên thêm một lượt và thời gian tăng từ $1\,848$ lên $2\,768$ ms. Trong các $b_b$ cùng $p=2$, $b_b=5$ nhỏ nhất; từ $b_b=6$, thêm lượt lại làm chậm.
:::

![Biểu đồ cột thời gian sắp bảng đăng ký học với M = 25 theo b_b = 1, 2, 4, 5, 6, 8; mỗi cột chia hai phần: thời gian định vị (đậm) và thời gian truyền (nhạt); số lượt p ghi trên đầu cột; cột thấp nhất ở b_b = 5, 1 288 ms.](img/lec-13/thoi-gian-theo-bb.svg)

Với $M=3$, không dùng được $b_b\ge2$ vì $\lfloor3/b_b\rfloor-1<2$, nên phép sắp vẫn cần 8 lượt trộn. Với $D\le11$ đoạn, $b_b=2$ chỉ cần một lượt; số đoạn $D=\lceil b_r/M\rceil$ chỉ giảm khi mỗi đoạn dài hơn $M$ khối.

<!-- note-topic-id: lec-13-topic-10 -->
### 3.2 Chọn thay thế

Ý tưởng của **chọn thay thế** (replacement selection): giữ $m$ bản ghi trong một cấu trúc heap, $m=M f_r$ bản ghi chiếm $M$ khối, mỗi lần xuất bản ghi nhỏ nhất ra đoạn hiện tại và đọc một bản ghi mới thế chỗ. Bản ghi mới không nhỏ hơn bản ghi vừa xuất vẫn vào được đoạn hiện tại; bản ghi nhỏ hơn được **để dành** cho đoạn sau. Đoạn hiện tại chỉ dừng khi heap không còn bản ghi nào dùng được, nên đoạn có thể dài hơn $M$ khối. Ta bỏ qua khối đệm vào và khối ra khi đếm bộ nhớ.

::: algorithm Thuật toán 13.14 (Chọn thay thế, CHỌN-THAY-THẾ)
**Đầu vào.** Quan hệ $r$ đọc tuần tự; số bản ghi $m$ mà heap giữ được.

**Đầu ra.** Dãy các đoạn đã sắp chứa đúng các bản ghi của $r$; mọi đoạn trừ đoạn cuối có ít nhất $m$ bản ghi.

**Giả thiết.** Heap nhỏ nhất theo $A$ với VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO; heap và danh sách để dành $E$ cùng nằm trong $m$ chỗ bản ghi.

**Các bước.** CHỌN-THAY-THẾ($r$, $m$):

1. Đọc $m$ bản ghi đầu (hay mọi bản ghi, nếu $r$ ít hơn $m$) vào heap $H$; VUN-HEAP($H$); $E\leftarrow\emptyset$; mở đoạn 1.
2. Trong khi $H$ khác rỗng:
   - *xuất:* $x\leftarrow$ LẤY-ĐỈNH($H$); ghi $x$ vào cuối đoạn hiện tại;
   - nếu $r$ còn bản ghi, đọc bản ghi kế $y$:
     - *nhận vào đoạn hiện tại:* nếu $y.A\ge x.A$, ĐẨY-VÀO($H$, $y$);
     - *để dành:* ngược lại, thêm $y$ vào $E$;
   - *mở đoạn mới:* nếu $H$ rỗng và $E$ khác rỗng, đóng đoạn hiện tại, $H\leftarrow E$, VUN-HEAP($H$), $E\leftarrow\emptyset$, mở đoạn mới.
3. Đóng đoạn cuối.

**Dừng.** Mỗi lần *xuất* bớt một bản ghi chưa xuất trong $n_r$ bản ghi.

**Chi phí.** Đọc $r$ một lần và ghi các đoạn một lần: khoảng $2b_r$ lần truyền, nhiều nhất $2b_r+D$ vì khối cuối của mỗi đoạn có thể chưa đầy; $O(n_r\log m)$ phép toán trên heap.
:::

::: example Ví dụ 13.8 (Chọn thay thế trên mười hai bản ghi chữ–số)
**Dữ kiện.** Thứ tự vào g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14; khóa là cặp (chữ cái, số); heap giữ $m=3$ bản ghi, tức $M=3$ khối.

| Heap $H$ trước | Xuất | Đọc $y$ | Nhận hay để dành | $E$ sau |
|---|---|---|---|---|
| a19, d31, g24 | a19 | c33 | nhận | — |
| c33, d31, g24 | c33 | b14 | để dành | b14 |
| d31, g24 | d31 | e16 | nhận | b14 |
| e16, g24 | e16 | r16 | nhận | b14 |
| g24, r16 | g24 | d21 | để dành | b14, d21 |
| r16 | r16 | m3 | để dành | b14, d21, m3 |
| *mở đoạn mới:* b14, d21, m3 | b14 | p2 | nhận | — |
| d21, m3, p2 | d21 | d7 | để dành | d7 |
| m3, p2 | m3 | a14 | để dành | d7, a14 |
| p2 | p2 | hết đầu vào | — | d7, a14 |
| *mở đoạn mới:* a14, d7 | a14 | — | — | — |
| d7 | d7 | — | — | — |

**Kết quả.** Ba đoạn: [a19, c33, d31, e16, g24, r16], [b14, d21, m3, p2], [a14, d7], dài 6, 4, 2.

**So với Ví dụ 13.5.** TẠO-ĐOẠN cho 4 đoạn dài 3. Với 3 đoạn và $K=2$, vẫn cần $\lceil\log_23\rceil=2$ lượt.
:::

```python fold
def chon_thay_the(dia, tep, m, khoa):
    """CHỌN-THAY-THẾ: tạo đoạn bằng một heap giữ m bản ghi.

    Bản ghi mới không nhỏ hơn bản ghi vừa xuất thì vào đoạn hiện tại; nhỏ hơn
    thì để dành cho đoạn sau. Trả danh sách đoạn, mỗi đoạn là dãy bản ghi.
    """
    vao = (t for k in tep for t in dia.doc(k))   # đọc tuần tự từng khối
    H = [(khoa(t), n, t) for n, t in zip(range(m), vao)]
    heapq.heapify(H)                             # VUN-HEAP
    n, doan, cac_doan, de_danh = len(H), [], [], []
    while H:
        _, _, t = heapq.heappop(H)               # xuất: LẤY-ĐỈNH
        doan.append(t)
        moi = next(vao, None)
        if moi is not None:
            n += 1
            if khoa(moi) >= khoa(t):             # nhận vào đoạn hiện tại: ĐẨY-VÀO
                heapq.heappush(H, (khoa(moi), n, moi))
            else:                                # để dành cho đoạn sau
                de_danh.append((khoa(moi), n, moi))
        if not H:                                # mở đoạn mới
            cac_doan.append(doan)
            doan, H, de_danh = [], de_danh, []
            heapq.heapify(H)
    return cac_doan
```

::: proposition Mệnh đề 13.15 (Tính chất của chọn thay thế)
**Giả thiết.** Thuật toán 13.14 chạy trên $n_r$ bản ghi với heap $m$ bản ghi.

**Kết luận.**

- (a) Mỗi đoạn đã sắp.
- (b) Mọi đoạn trừ đoạn cuối có ít nhất $m$ bản ghi; vì vậy số đoạn không quá $\lceil n_r/m\rceil$, tức không quá số đoạn của TẠO-ĐOẠN với cùng bộ nhớ.
- (c) Nếu đầu vào đã sắp theo $A$, thuật toán cho đúng một đoạn.
:::

::: proof
**(a) Bất biến:** mọi bản ghi trong $H$ không nhỏ hơn bản ghi cuối của đoạn hiện tại. Khi mở một đoạn, đoạn chưa có bản ghi nào nên bất biến đúng. Bước *xuất* lấy $x$ nhỏ nhất trong $H$, nên mọi bản ghi còn lại trong $H$ không nhỏ hơn $x$, bản ghi cuối mới. Bước *nhận vào đoạn hiện tại* chỉ đẩy $y$ với $y.A\ge x.A$. Vậy mỗi bản ghi xuất ra không nhỏ hơn bản ghi xuất trước nó trong cùng đoạn.

**(b) Đếm chỗ.** Trong khi đầu vào còn bản ghi, mỗi lần *xuất* đi kèm một lần đọc, nên $\lvert H\rvert+\lvert E\rvert=m$. Vì vậy một đoạn mở khi đầu vào còn bản ghi (kể cả đoạn 1, khi $n_r\ge m$) bắt đầu với $\lvert H\rvert=m$, và cả $m$ bản ghi đó được xuất trong đoạn ấy, vì bản ghi chỉ rời $H$ qua bước *xuất*. Đoạn mở sau khi đầu vào đã hết không để dành bản ghi nào, nên là đoạn cuối. Với $D$ đoạn, $(D-1)m<n_r$, tức $D\le\lceil n_r/m\rceil$.

**(c)** Khi đầu vào đã sắp, bản ghi $y$ đọc vào không nhỏ hơn mọi bản ghi đọc trước nó, trong đó có $x$ vừa xuất, nên bước *để dành* không bao giờ xảy ra, $E$ luôn rỗng và chỉ có một đoạn. $\square$
:::

::: remark Nhận xét 13.16 (Độ dài đoạn trung bình $2M$)
Khi các khóa đến theo thứ tự ngẫu nhiên và số đoạn lớn, mỗi đoạn của chọn thay thế dài trung bình $2m$ bản ghi, tức $2M$ khối, nên số đoạn khoảng $b_r/(2M)$, một nửa số đoạn của TẠO-ĐOẠN (Knuth 1998, §5.4.1).

Hình ảnh xe ủi tuyết (snowplow) giải thích hệ số 2. Tuyết rơi đều lên một đường tròn; một xe ủi chạy vòng quanh với tốc độ đều. Tuyết rơi trước xe được dọn trong vòng hiện tại, như bản ghi được nhận vào đoạn hiện tại; tuyết rơi sau xe chờ vòng sau, như bản ghi để dành. Khi ổn định, độ dày tuyết tại một điểm tỉ lệ với thời gian từ lúc xe đi qua: bằng 0 ngay sau xe, dày nhất ngay trước xe. Lớp tuyết trên đường có dạng tam giác, bằng nửa lượng tuyết rơi trong một vòng, trong khi mỗi vòng xe dọn trọn lượng đó. Lớp tuyết ứng với $m$ bản ghi trong bộ nhớ, nên mỗi vòng, tức mỗi đoạn, dài khoảng $2m$ bản ghi.
:::

![Chọn thay thế với heap ba bản ghi. Hàng trên: dãy đầu vào còn e16 tới a14; heap của đoạn hiện tại chứa d31, g24 và ngăn để dành chứa b14; mũi tên "nhận" khi y ≥ c33 vào heap, mũi tên "để dành" khi y < c33 vào ngăn để dành; đoạn hiện tại a19, c33 bên phải. Hàng dưới: xe ủi tuyết trên đường tròn, phần tuyết trước xe là đoạn hiện tại, phần sau xe là bản ghi để dành.](img/lec-13/chon-thay-the.svg)

Hàng trên của hình là trạng thái sau dòng thứ hai của bảng ở Ví dụ 13.8: c33 vừa xuất, b14 nhỏ hơn c33 nên vào ngăn để dành. Hàng dưới đặt hai ngăn đó lên đường tròn: heap của đoạn hiện tại là phần tuyết trước xe, ngăn để dành là phần tuyết sau xe.

::: remark Nhận xét 13.17 (Trong thực hành: hai cải tiến trong PostgreSQL)
- Khi trộn, `tuplesort.c` đọc trước liền một mạch cho mỗi đoạn khoảng `work_mem` chia cho số đoạn đang trộn, đúng vai của $b_b$ (mã nguồn PostgreSQL, `tuplesort.c`).
- PostgreSQL 9.6 và 10 có tham số `replacement_sort_tuples`: khi số bản ghi cần sắp nhỏ hơn giá trị đó, đoạn đầu được tạo bằng chọn thay thế, và có thể thành một đoạn dài không cần trộn (tài liệu PostgreSQL 9.6, §19.4.1). PostgreSQL 11 bỏ tham số này; từ đó các đoạn được tạo bằng sắp xếp trong bộ nhớ (ghi chú phát hành PostgreSQL 11).
:::

::: exercise Bài tập 13.3 (Chọn thay thế trên dữ liệu của bài 15.1)
Chạy chọn thay thế với heap ba bản ghi trên mười hai bản ghi của Bài tập 13.2, theo đúng thứ tự cho trong đề, khóa là thuộc tính thứ nhất.

- (a) Viết các đoạn được tạo.
- (b) So số đoạn và số lượt trộn hai đường với Bài tập 13.2.
:::

::: hint
Lập bảng vết như Ví dụ 13.8: sau mỗi lần xuất, so bản ghi đọc vào với bản ghi vừa xuất.
:::

::: solution
**Câu (a).** Heap ban đầu {emu, kangaroo, wallaby}; đầu vào còn wombat, platypus, lion, warthog, zebra, meerkat, hyena, hornbill, baboon.

| Heap $H$ trước | Xuất | Đọc $y$ | Nhận hay để dành | $E$ sau |
|---|---|---|---|---|
| emu, kangaroo, wallaby | emu | wombat | nhận | — |
| kangaroo, wallaby, wombat | kangaroo | platypus | nhận | — |
| platypus, wallaby, wombat | platypus | lion | để dành | lion |
| wallaby, wombat | wallaby | warthog | nhận | lion |
| warthog, wombat | warthog | zebra | nhận | lion |
| wombat, zebra | wombat | meerkat | để dành | lion, meerkat |
| zebra | zebra | hyena | để dành | lion, meerkat, hyena |
| *mở đoạn mới:* hyena, lion, meerkat | hyena | hornbill | để dành | hornbill |
| lion, meerkat | lion | baboon | để dành | hornbill, baboon |
| meerkat | meerkat | hết đầu vào | — | hornbill, baboon |
| *mở đoạn mới:* baboon, hornbill | baboon | — | — | — |
| hornbill | hornbill | — | — | — |

Ba đoạn: [emu, kangaroo, platypus, wallaby, warthog, wombat, zebra], [hyena, lion, meerkat], [baboon, hornbill], dài 7, 3, 2.

**Câu (b).** TẠO-ĐOẠN cho 4 đoạn dài 3; chọn thay thế cho 3 đoạn. Trộn hai đường vẫn cần $\lceil\log_23\rceil=2$ lượt.

**Kiểm tra lại.** $7+3+2=12$ bản ghi; hai đoạn đầu dài ít nhất 3, đúng Mệnh đề 13.15(b).
:::

**Câu hỏi tự kiểm tra.**

1. Với $b_r=400$, $M=25$, $b_b=3$: tính $K$, $p$, số lần truyền, và cho biết Mệnh đề 13.13 có cho đúng số lần định vị không.
2. Đầu vào gồm 12 bản ghi có khóa 2, 3, …, 12, 1 theo thứ tự đó, heap giữ 3 bản ghi. Chọn thay thế tạo những đoạn nào?

::: solution Lời giải câu hỏi tự kiểm tra
1. $K=\lfloor25/3\rfloor-1=7<D=16\le7^2$, nên $p=2$ và số lần truyền là $400\cdot5=2\,000$. Đoạn 25 khối không chia hết cho 3, nên giả thiết của Mệnh đề 13.13 không thỏa: công thức cho $32+134\cdot3=434$ lần định vị, còn gói thực hành đếm $446$, vì lô cuối của mỗi đoạn chỉ có một khối.
2. Khóa 2 tới 12 tăng dần, nên mọi bản ghi đọc vào đều được nhận; khóa 1 đọc cuối, nhỏ hơn bản ghi vừa xuất nên bị để dành. Hai đoạn: [2, 3, …, 12] và [1].
:::

Với $M=25$, khối đệm $b_b=5$ sắp bảng đăng ký học trong $1\,288$ ms thay cho $1\,848$ ms. Với $M=3$, chọn thay thế trên đầu vào ngẫu nhiên cho đoạn trung bình 6 khối, tức khoảng $\lceil400/6\rceil=67$ đoạn, $p=\lceil\log_267\rceil=7$ lượt và $400\cdot15=6\,000$ lần truyền thay cho $6\,800$.

## 4. Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối

Vòng lặp lồng của Ví dụ 13.4 quét bảng đăng ký học $5\,000$ lần, mỗi lần cho một bản ghi sinh viên, và tốn $220\,410$ ms; với $M=20$ khối, bộ nhớ giữ được 18 khối, tức 900 bản ghi sinh viên, cùng lúc.

<!-- note-topic-id: lec-13-topic-11 -->
### 4.1 Tính chất của bài toán kết nối

Ba tính chất của bài toán:

- với điều kiện $\theta$ tùy ý, như một hàm $f(t_r,t_s)$ do người dùng viết, khi không có chỉ mục hay thứ tự nào trả lời được $\theta$, một cặp bản ghi chỉ được loại sau khi xét chính cặp đó, nên mọi cặp phải được xét;
- giá trị $\theta(t_r,t_s)$ chỉ phụ thuộc hai bản ghi, không phụ thuộc vị trí của chúng, nên một khối của $s$ trong bộ nhớ ghép được với mọi bản ghi của $r$ đang nằm trong bộ nhớ;
- với kết nối bằng $r.A=s.A$, hai bản ghi chỉ khớp khi chúng có cùng giá trị $A$.

Hai mệnh đề sau viết hai tính chất cuối thành công thức.

::: proposition Mệnh đề 13.18 (Phân rã theo nhóm khối)
**Giả thiết.** Chia các khối của $r$ thành các nhóm rời nhau $B_1,\ldots,B_\ell$ và chia $s$ thành các khối $C_1,\ldots,C_{b_s}$; coi mỗi nhóm, mỗi khối là tập bản ghi của nó.

**Kết luận.** $r\bowtie_\theta s=\bigcup_{j=1}^{\ell}\bigcup_{k=1}^{b_s}\bigl(B_j\bowtie_\theta C_k\bigr)$, và các tập $B_j\bowtie_\theta C_k$ đôi một rời nhau.
:::

::: proof
Mỗi bản ghi $t_r$ của $r$ nằm trong đúng một nhóm $B_j$ và mỗi bản ghi $t_s$ của $s$ nằm trong đúng một khối $C_k$, nên mỗi cặp $(t_r,t_s)$ thuộc đúng một tích $B_j\times C_k$. Bản ghi ghép $t_r\cdot t_s$ thuộc $r\bowtie_\theta s$ khi và chỉ khi $\theta(t_r,t_s)$ đúng, tức khi và chỉ khi nó thuộc $B_j\bowtie_\theta C_k$ của đúng cặp $(j,k)$ đó. $\square$
:::

::: proposition Mệnh đề 13.19 (Phân rã kết nối bằng theo một hàm của giá trị kết nối)
**Giả thiết.** $g$ là một hàm bất kỳ trên miền của $A$; với mỗi giá trị $i$ của $g$, đặt $r_i=\{t\in r: g(t.A)=i\}$ và $s_i=\{t\in s: g(t.A)=i\}$.

**Kết luận.** $r\bowtie_{r.A=s.A}s=\bigcup_i\bigl(r_i\bowtie_{r.A=s.A}s_i\bigr)$, các tập trong hợp đôi một rời nhau.
:::

::: proof
Nếu $t_r.A=t_s.A$ thì $g(t_r.A)=g(t_s.A)$; gọi giá trị chung là $i$, ta có $t_r\in r_i$ và $t_s\in s_i$, nên $t_r\cdot t_s$ thuộc vế phải. Ngược lại, mỗi bản ghi của $r_i\bowtie s_i$ ghép hai bản ghi cùng giá trị $A$, nên thuộc vế trái. Mỗi $t_r$ nằm trong đúng một $r_i$, nên các tập trong hợp rời nhau. $\square$
:::

Mệnh đề 13.19 chỉ đúng cho kết nối bằng; kết nối vòng lặp lồng theo khối chỉ cần Mệnh đề 13.18, nên dùng được với mọi $\theta$.

<!-- note-topic-id: lec-13-topic-12 -->
### 4.2 Ghép từng nhóm khối của quan hệ ngoài với quan hệ trong

Thuật toán **kết nối vòng lặp lồng theo khối**, gọi tắt là kết nối theo khối, tương tự vòng lặp lồng, nhưng mỗi lần quét $s$ phục vụ cả một nhóm $M-2$ khối của $r$ thay cho một bản ghi. Bộ nhớ gồm $M-2$ khối cho nhóm của $r$, một khối đệm cho $s$ và một khối ra; theo Mệnh đề 13.18, ghép mỗi nhóm với mọi khối của $s$ là đủ.

::: algorithm Thuật toán 13.20 (Kết nối vòng lặp lồng theo khối: KẾT-NỐI-THEO-KHỐI, NẠP-NHÓM, GHÉP-KHỐI)
**Đầu vào.** Quan hệ $r$ (ngoài) trên $b_r$ khối liền nhau, $s$ (trong) trên $b_s$ khối liền nhau; điều kiện $\theta$; bộ nhớ $M\ge3$ khối.

**Đầu ra.** $r\bowtie_\theta s$.

**Các bước.**

- KẾT-NỐI-THEO-KHỐI($r$, $s$, $\theta$, $M$): với $j=1,\ldots,\ell$, $\ell=\lceil b_r/(M-2)\rceil$:
  1. *nạp nhóm $j$:* $B_j\leftarrow$ NẠP-NHÓM($r$, $j$);
  2. *quét $s$:* định vị tới khối đầu của $s$; với $k=1,\ldots,b_s$, đọc khối $C_k$ vào khối đệm của $s$ rồi *ghép khối:* GHÉP-KHỐI($B_j$, $C_k$).
- NẠP-NHÓM($r$, $j$): đọc tối đa $M-2$ khối liền nhau kế tiếp của $r$ với một lần định vị.
- GHÉP-KHỐI($B$, $C$): với mỗi $t_r\in B$ và mỗi $t_s\in C$, nếu $\theta(t_r,t_s)$ đúng, thêm $t_r\cdot t_s$ vào khối ra; khối ra đầy thì chuyển cho phép toán kế tiếp.

**Dừng.** Vòng ngoài chạy đúng $\ell$ lần, vòng trong đúng $b_s$ lần.

**Trường hợp biên.** Với $M=3$, mỗi nhóm là một khối của $r$, và mỗi lần quét $s$ phục vụ một khối của quan hệ ngoài.

**Chi phí.** $\ell\,b_s+b_r$ lần truyền, $2\ell$ lần định vị.
:::

::: example Ví dụ 13.9 (Kết nối theo khối trên hai quan hệ nhỏ)
**Dữ kiện.** Hai quan hệ của Ví dụ 13.3, kết nối tự nhiên theo $A$. Mỗi khối 2 bản ghi, $M=4$, nên mỗi nhóm có $M-2=2$ khối.

- $r$: [a3, b1], [d8, d13], [f7, m5], [q6]; $b_r=4$, $\ell=\lceil4/2\rceil=2$ nhóm.
- $s$: $C_1$ = [aA, bG], $C_2$ = [cL, dN], $C_3$ = [mB]; $b_s=3$.

| Nhóm $j$ | Khối $C_k$ | GHÉP-KHỐI xuất |
|---|---|---|
| 1: a3, b1, d8, d13 | $C_1$: aA, bG | (a, 3, A), (b, 1, G) |
| 1 | $C_2$: cL, dN | (d, 8, N), (d, 13, N) |
| 1 | $C_3$: mB | — |
| 2: f7, m5, q6 | $C_1$ | — |
| 2 | $C_2$ | — |
| 2 | $C_3$ | (m, 5, B) |

**Kết quả.** Năm bản ghi của Ví dụ 13.3.

**Chi phí.** Đọc $r$ một lần (4 khối) và quét $s$ hai lần ($2\cdot3$ khối): $4+6=10$ lần truyền. Mỗi nhóm một lần định vị để nạp nhóm và một lần để bắt đầu quét $s$: $2\cdot2=4$ lần định vị.
:::

![Lưới hai hàng (nhóm 1, nhóm 2 của r) và ba cột (khối C1, C2, C3 của s). Mỗi ô là một lần GHÉP-KHỐI; ô có kết quả ghi bản ghi xuất: ô (1, C1) có a3A, b1G; ô (1, C2) có d8N, d13N; ô (2, C3) có m5B; các ô khác trống. Mũi tên dọc theo mỗi hàng chỉ một lần quét s.](img/lec-13/luoi-theo-khoi.svg)

Sáu ô của lưới là sáu tập $B_j\bowtie C_k$ của Mệnh đề 13.18; thuật toán đi hết từng hàng, nên không bỏ ô nào.

Phi ví dụ: quét $s$ đúng một lần và chia các khối của $s$ cho các nhóm theo thứ tự, nhóm 1 chỉ gặp $C_1$, nhóm 2 gặp $C_2$ và $C_3$. Cách này vi phạm điều kiện "mỗi nhóm gặp mọi khối của $s$". Nhóm 1 cho (a, 3, A), (b, 1, G); nhóm 2 cho (m, 5, B). Hai cặp (d, 8, N), (d, 13, N) nằm ở ô (1, $C_2$) bị bỏ sót.

<!-- note-topic-id: lec-13-topic-13 -->
### 4.3 Cài đặt kết nối vòng lặp lồng theo khối

Tệp `ket_noi.py` của gói thực hành cài các thuật toán kết nối: thuộc tính kết nối là thành phần đầu của mỗi bản ghi, điều kiện $\theta$ là một hàm hai đối số, như `bang` cho kết nối bằng, và tham số `vet` ghi từng dòng của bảng ở Ví dụ 13.9.

```python fold
def nap_nhom(dia, tep_r, j, M):
    """NẠP-NHÓM: đọc nhóm thứ j gồm tối đa M - 2 khối liền nhau của r; một lần định vị."""
    nhom = tep_r[j * (M - 2):(j + 1) * (M - 2)]
    dia.dinh_vi(nhom[0])
    return [dia.doc(k) for k in nhom]


def ghep_khoi(nhom, khoi_s, theta, kq):
    """GHÉP-KHỐI: ghép mọi bản ghi của nhóm với mọi bản ghi của một khối của s."""
    for khoi_r in nhom:
        for t_r in khoi_r:
            for t_s in khoi_s:
                if theta(t_r, t_s):
                    kq.append(ghep(t_r, t_s))
```

```python fold
def ket_noi_theo_khoi(dia, tep_r, tep_s, M, theta, vet=None):
    """KẾT-NỐI-THEO-KHỐI: M - 2 khối cho nhóm của r, 1 khối cho s, 1 khối ra.

    vet (nếu có) nhận các bộ (j, số thứ tự khối của s, các bản ghi mới xuất).
    """
    kq = []
    so_nhom = -(-len(tep_r) // (M - 2))          # số nhóm ℓ
    for j in range(so_nhom):
        nhom = nap_nhom(dia, tep_r, j, M)        # nạp nhóm j
        dia.dinh_vi(tep_s[0])                    # quét s
        for i, k in enumerate(tep_s, start=1):
            truoc = len(kq)
            ghep_khoi(nhom, dia.doc(k), theta, kq)   # ghép khối
            if vet is not None:
                vet.append((j + 1, i, kq[truoc:]))
    return kq
```

<!-- note-topic-id: lec-13-topic-14 -->
### 4.4 Tính đúng, chi phí và chọn quan hệ ngoài

::: proposition Mệnh đề 13.21 (Tính đúng của kết nối vòng lặp lồng theo khối)
**Giả thiết.** $M\ge3$; $\theta$ là một điều kiện bất kỳ trên cặp bản ghi.

**Kết luận.** Thuật toán 13.20 xuất đúng các bản ghi của $r\bowtie_\theta s$, mỗi bản ghi một lần.
:::

::: proof
Gọi $B_1,\ldots,B_\ell$ là các nhóm do NẠP-NHÓM đọc. Bất biến: sau nhóm thứ $j$, đầu ra là $(B_1\cup\cdots\cup B_j)\bowtie_\theta s$, mỗi bản ghi một lần.

**Khởi tạo.** Với $j=0$, đầu ra rỗng, bằng $\emptyset\bowtie_\theta s$.

**Duy trì.** Bước *quét $s$* của nhóm $j$ đọc mọi khối $C_1,\ldots,C_{b_s}$, và bước *ghép khối* với $C_k$ xuất đúng $B_j\bowtie_\theta C_k$. Theo Mệnh đề 13.18, hợp của chúng theo $k$ là $B_j\bowtie_\theta s$ và rời với các phần của nhóm trước, nên không bản ghi nào xuất hai lần.

**Kết thúc.** Sau $\ell$ nhóm, $B_1\cup\cdots\cup B_\ell=r$, nên đầu ra là $r\bowtie_\theta s$. $\square$
:::

::: proposition Mệnh đề 13.22 (Chi phí của kết nối vòng lặp lồng theo khối)
**Giả thiết.** $r$, $s$ mỗi quan hệ nằm trên các khối liền nhau; $M\ge3$; không tính lần ghi kết quả.

**Kết luận.** Với $\ell=\lceil b_r/(M-2)\rceil$ nhóm, thuật toán tốn

- $\ell\,b_s+b_r$ lần truyền;
- $2\ell$ lần định vị.

Khi $b_r\le M-2$: $b_r+b_s$ lần truyền và 2 lần định vị.
:::

::: proof
NẠP-NHÓM đọc mỗi khối của $r$ đúng một lần: $b_r$ lần truyền, mỗi nhóm một lần định vị vì nhóm nằm liền nhau. Mỗi nhóm quét $s$ một lần, liền một mạch: $b_s$ lần truyền và một lần định vị. Với $\ell$ nhóm: $b_r+\ell\,b_s$ lần truyền, $2\ell$ lần định vị. Khi $b_r\le M-2$, $\ell=1$. $\square$
:::

::: corollary Hệ quả 13.23 (Chọn quan hệ ngoài)
**Giả thiết.** $b_r\le b_s$, và $b_r\le M-2$ hoặc $M-2$ chia hết $b_r$.

**Kết luận.** Đặt quan hệ ít khối hơn, $r$, làm quan hệ ngoài tốn không quá số lần truyền và số lần định vị của cách đặt $s$ làm quan hệ ngoài. Khi $b_r\le M-2$, cách đó đạt $b_r+b_s$ lần truyền, ít nhất có thể vì mỗi khối phải được đọc ít nhất một lần, và 2 lần định vị.
:::

::: proof
Khi $M-2$ chia hết $b_r$, đặt $r$ ngoài tốn $\frac{b_r}{M-2}b_s+b_r$ lần truyền. Đặt $s$ ngoài tốn
$$
\Bigl\lceil\frac{b_s}{M-2}\Bigr\rceil b_r+b_s\ \ge\ \frac{b_s\,b_r}{M-2}+b_s\ \ge\ \frac{b_r\,b_s}{M-2}+b_r,
$$
với bất đẳng thức sau từ $b_s\ge b_r$. Số lần định vị: $2b_r/(M-2)\le2\lceil b_s/(M-2)\rceil$. Khi $b_r\le M-2$, $\ell=1$ cho $b_r+b_s$ lần truyền và 2 lần định vị, còn đặt $s$ ngoài tốn $\lceil b_s/(M-2)\rceil b_r+b_s\ge b_r+b_s$ lần truyền và $2\lceil b_s/(M-2)\rceil\ge2$ lần định vị; mọi thuật toán kết nối phải đọc mỗi khối của $r$, $s$ ít nhất một lần. $\square$
:::

Không có giả thiết chia hết, quy tắc có thể sai: với $b_r=19$, $b_s=36$, $M=20$, đặt $r$ ngoài cần $\lceil19/18\rceil=2$ nhóm, $2\cdot36+19=91$ lần truyền; đặt $s$ ngoài cũng cần $2$ nhóm, $2\cdot19+36=74$ lần truyền.

::: example Ví dụ 13.10 (Kết nối theo khối trên bảng sinh viên và bảng đăng ký học)
**Dữ kiện.** Ví dụ 13.1: bảng sinh viên 100 khối, bảng đăng ký học 400 khối; $t_S=4$ ms, $t_T=0{,}1$ ms.

**$M=3$, bảng sinh viên làm quan hệ ngoài.** $\ell=\lceil100/1\rceil=100$:

- số lần truyền: $100\cdot400+100=40\,100$;
- số lần định vị: $2\cdot100=200$;
- thời gian: $4\,010+800=4\,810$ ms.

**$M=3$, bảng đăng ký học làm quan hệ ngoài.** $\ell=400$: $400\cdot100+400=40\,400$ lần truyền, $800$ lần định vị, $4\,040+3\,200=7\,240$ ms.

**$M=20$.** Nhóm $18$ khối. Bảng sinh viên ngoài: $\ell=\lceil100/18\rceil=6$, $6\cdot400+100=2\,500$ lần truyền, $12$ lần định vị, $250+48=298$ ms. Bảng đăng ký học ngoài: $\ell=\lceil400/18\rceil=23$, $23\cdot100+400=2\,700$ lần truyền, $46$ lần định vị, $270+184=454$ ms.

**Diễn giải.** So với vòng lặp lồng ($220\,410$ ms, Ví dụ 13.4), $M=3$ đã nhanh hơn khoảng 46 lần, vì $s$ được quét $100$ lần thay cho $5\,000$ lần. Với $M=20$, kết quả $2\,500$ lần truyền là con số của Tình huống 01.2.
:::

::: remark Nhận xét 13.24 (Trong thực hành: bộ đệm kết nối của MySQL)
Trước bản 8.0.20, MySQL gom các cột cần dùng của bảng ngoài vào bộ đệm kết nối cỡ `join_buffer_size` và quét bảng trong một lần cho mỗi lượt nạp bộ đệm (tài liệu MySQL 8.0, §10.2.1.7). Với bộ đệm $M-2$ khối, số lần quét là $\ell=\lceil b_r/(M-2)\rceil$ của Mệnh đề 13.22.
:::

::: exercise Bài tập 13.4 (Kết nối với bộ nhớ không giới hạn; Silberschatz và cộng sự 2019, Chương 15, Practice Exercises, bài 15.5, tr. 737)
Hai quan hệ $r$, $s$ không có chỉ mục và chưa sắp. Giả sử bộ nhớ không giới hạn. Cách nào tính $r\bowtie s$ với ít thao tác I/O nhất? Thuật toán đó cần bao nhiêu bộ nhớ?
:::

::: hint
Dùng trường hợp $\ell=1$ của Mệnh đề 13.22 và Hệ quả 13.23.
:::

::: solution
Giữ cả quan hệ nhỏ hơn trong bộ nhớ, đọc quan hệ lớn hơn từng khối một và ghép mỗi khối với mọi bản ghi trong bộ nhớ. Đó là Thuật toán 13.20 với quan hệ nhỏ hơn làm quan hệ ngoài và một nhóm duy nhất.

Số lần truyền: $b_r+b_s$, nhỏ nhất vì mỗi khối phải được đọc ít nhất một lần. Bộ nhớ: $\min(b_r,b_s)+2$ khối, gồm cả quan hệ nhỏ hơn, một khối đệm cho quan hệ lớn hơn và một khối ra.

**Kiểm tra lại.** Với hai bảng của Ví dụ 13.1: $M=102$ khối, $58$ ms, như trường hợp tốt nhất của Ví dụ 13.4.
:::

**Câu hỏi tự kiểm tra.**

1. Bước nào của chứng minh Mệnh đề 13.21 cần "mỗi nhóm gặp mọi khối của $s$"?
2. Với $M=3$, giải thích vì sao đặt bảng đăng ký học làm quan hệ ngoài tốn $7\,240$ ms so với $4\,810$ ms.

::: solution Lời giải câu hỏi tự kiểm tra
1. Bước duy trì: hợp các tập $B_j\bowtie_\theta C_k$ theo $k$ bằng $B_j\bowtie_\theta s$ chỉ khi $k$ chạy qua mọi khối của $s$ (Mệnh đề 13.18).
2. Với $M=3$, mỗi nhóm một khối, nên số lần quét quan hệ trong bằng số khối của quan hệ ngoài: 400 lần quét 100 khối thay cho 100 lần quét 400 khối. Số lần truyền gần bằng nhau ($40\,400$ và $40\,100$), nhưng số lần định vị là $2\ell$: $800$ so với $200$.
:::

Kết nối theo khối tính $r\bowtie_\theta s$ với mọi $\theta$ và đọc hai bảng mẫu trong $298$ ms khi $M=20$. Nó còn hai giới hạn I/O. Khi quan hệ ngoài sau một phép chọn chỉ còn 2 bản ghi sinh viên, nó vẫn quét trọn bảng đăng ký học, ít nhất $44$ ms. Khi cả hai quan hệ lớn, như quan hệ ngoài $10\,000$ khối và quan hệ trong $40\,000$ khối với $M=200$, nó quét quan hệ trong $\ell=\lceil10\,000/198\rceil=51$ lần: $2\,050\,000$ lần truyền, khoảng $205$ s.

## 5. Kết nối dùng chỉ mục, kết nối trộn, kết nối băm và kết nối băm lai

Với $M=3$, kết nối theo khối đọc $40\,100$ khối, tốn $4\,810$ ms, để lấy $10\,000$ bản ghi ghép, vì mỗi bản ghi đăng ký khớp đúng một sinh viên. Ba cách tìm các cặp khớp mà không quét lại quan hệ trong là tra chỉ mục có sẵn, sắp cả hai quan hệ, và phân hoạch bằng hàm băm; mỗi cách cần thêm một điều kiện.

<!-- note-topic-id: lec-13-topic-15 -->
### 5.1 Kết nối vòng lặp lồng dùng chỉ mục

Sau phép chọn sinh viên theo tên, quan hệ ngoài còn 2 bản ghi, nhưng kết nối theo khối vẫn quét trọn 400 khối của bảng đăng ký học. Khi $s$ có một chỉ mục trả lời được điều kiện kết nối, **kết nối vòng lặp lồng dùng chỉ mục** (indexed nested-loop join), gọi tắt là kết nối dùng chỉ mục, thay việc quét $s$ bằng một lần tra cho mỗi bản ghi $t_r$. Với kết nối bằng, đây là Mệnh đề 13.19 với $g(v)=v$: chỉ mục trả đúng $s_i$.

::: algorithm Thuật toán 13.25 (Kết nối vòng lặp lồng dùng chỉ mục, KẾT-NỐI-DÙNG-CHỈ-MỤC)
**Đầu vào.** Quan hệ $r$ (ngoài); quan hệ $s$ (trong) có chỉ mục trên thuộc tính $A$; điều kiện $\theta$ mà chỉ mục trả lời được như một phép chọn trên $s$ khi biết $t_r$: phép so bằng $r.A=s.A$ với B+-Tree hay chỉ mục băm, phép so khoảng như $s.A\le t_r.B$ với B+-Tree.

**Đầu ra.** $r\bowtie_\theta s$.

**Các bước.** KẾT-NỐI-DÙNG-CHỈ-MỤC($r$, $s$): đọc lần lượt từng khối của $r$; với mỗi bản ghi $t_r$ trong khối:

1. *tra:* tìm các bản ghi $t_s$ của $s$ thỏa $\theta(t_r,t_s)$, bằng TÌM(gốc, $t_r.A$) (Thuật toán 12.14) khi $\theta$ là phép so bằng và $A$ là khóa của $s$; bằng TÌM-KHOẢNG(gốc, $lb$, $ub$) (Thuật toán 12.15) với $lb$, $ub$ lấy từ $\theta$ và $t_r$, như $lb=ub=t_r.A$ khi nhiều bản ghi của $s$ cùng giá trị; hoặc bằng TRA-BĂM-TĨNH (Thuật toán 12.24) khi $\theta$ là phép so bằng trên chỉ mục băm;
2. *ghép:* với mỗi bản ghi $t_s$ tìm được, thêm $t_r\cdot t_s$ vào khối ra.

**Dừng.** Mỗi bản ghi của $r$ được tra đúng một lần.

**Chi phí.** $b_r(t_T+t_S)+n_r\,c_s$, với $c_s$ là thời gian một lần tra.
:::

::: example Ví dụ 13.11 (Kết nối dùng chỉ mục trên hai quan hệ nhỏ)
**Dữ kiện.** Hai quan hệ của Ví dụ 13.3, điều kiện $r.A=s.A$, chỉ mục trên $s.A$.

| $t_r$ | *tra* trả | *ghép* xuất |
|---|---|---|
| a3 | aA | (a, 3, A) |
| b1 | bG | (b, 1, G) |
| d8 | dN | (d, 8, N) |
| d13 | dN | (d, 13, N) |
| f7 | rỗng | — |
| m5 | mB | (m, 5, B) |
| q6 | rỗng | — |

**Kết quả.** 7 lần tra, 5 lần có kết quả, cùng năm bản ghi như Ví dụ 13.3; bản ghi cL của $s$ không bao giờ được đọc.
:::

```python fold
def ket_noi_dung_chi_muc(dia, tep_r, tim, c_s):
    """KẾT-NỐI-DÙNG-CHỈ-MỤC: với mỗi bản ghi của r, tra các bản ghi khớp của s.

    tim(v) trả các bản ghi t_s của s có t_s[0] = v. Mỗi khối của r đọc ở một
    vị trí riêng; mỗi lần tra tốn c_s ms. Trả (kết quả, số lần tra, thời gian ms).
    """
    kq, so_tra = [], 0
    for k in tep_r:
        for t_r in dia.doc_ngau_nhien(k):        # t_T + t_S cho mỗi khối của r
            so_tra += 1                          # tra
            for t_s in tim(t_r[0]):              # ghép
                kq.append(ghep(t_r, t_s))
    return kq, so_tra, round(dia.thoi_gian() + so_tra * c_s, 9)
```

Gói thực hành truyền vào `tim` một từ điển Python thay cho B+-Tree, nên `c_s` là thời gian giả định của một lần tra.

::: proposition Mệnh đề 13.26 (Tính đúng và chi phí của kết nối dùng chỉ mục)
**Giả thiết.** Mỗi lần tra trả đúng các bản ghi $t_s$ của $s$ thỏa $\theta(t_r,t_s)$ và tốn $c_s$ ms; giữa hai khối của $r$ đầu đọc đi tới chỉ mục, nên mỗi khối của $r$ được đọc ở một vị trí riêng.

**Kết luận.** Thuật toán 13.25 xuất đúng $r\bowtie_\theta s$, mỗi bản ghi một lần, trong thời gian $b_r(t_T+t_S)+n_r\,c_s$.
:::

::: proof
**Tính đúng.** Với mỗi $t_r$, bước *tra* trả đúng tập $\{t_s\in s:\theta(t_r,t_s)\}$ và bước *ghép* xuất mọi bản ghi $t_r\cdot t_s$ của tập đó. Mỗi $t_r$ được xét một lần, nên đầu ra là $r\bowtie_\theta s$, mỗi bản ghi một lần.

**Chi phí.** Mỗi khối của $r$ được đọc một lần với một lần định vị: $b_r(t_T+t_S)$. Mỗi trong $n_r$ bản ghi của $r$ tốn một lần tra: $n_r\,c_s$. $\square$
:::

::: example Ví dụ 13.12 (Bảng sinh viên ngoài, B+-Tree trên bảng đăng ký học)
**Dữ kiện.** Bảng sinh viên là $r$, quan hệ ngoài ($n_r=5\,000$, $b_r=100$); bảng đăng ký học là $s$, có B+-Tree không phân cụm trên `ID`, $h_i=4$ (Ví dụ 13.1). Mỗi sinh viên có trung bình 2 bản ghi đăng ký, và vì tệp theo thứ tự chèn, mỗi bản ghi nằm trong một khối riêng.

**Bộ đệm rỗng.** Một lần tra đọc 4 nút và trung bình 2 khối bản ghi: $c_s=(h_i+2)(t_S+t_T)=6\cdot4{,}1=24{,}6$ ms trung bình.

- số lần truy cập khối: $100+5\,000\cdot6=30\,100$;
- thời gian: $100\cdot4{,}1+5\,000\cdot24{,}6=410+123\,000=123\,410$ ms.

**Nút trong nằm trong bộ đệm** (Nhận xét 12.20). Mỗi lần tra chỉ đọc lá và 2 khối bản ghi: $c_s=3\cdot4{,}1=12{,}3$ ms; $100+5\,000\cdot3=15\,100$ lần truy cập, $410+61\,500=61\,910$ ms.

**Diễn giải.** Kết nối theo khối với $M=3$ tốn $4\,810$ ms (Ví dụ 13.10), nhanh hơn cả hai trường hợp, vì có $5\,000$ lần tra, mỗi lần trung bình ba lần định vị trở lên. Kết nối dùng chỉ mục thắng khi quan hệ ngoài còn ít bản ghi: với 2 sinh viên và nút trong nằm trong bộ đệm, hai lần tra tốn $2\cdot12{,}3=24{,}6$ ms, còn một lần quét bảng đăng ký học tốn $400\cdot0{,}1+4=44$ ms.
:::

<!-- note-topic-id: lec-13-topic-16 -->
### 5.2 Kết nối trộn

Kết nối dùng chỉ mục trả ít nhất một lần định vị cho mỗi bản ghi ngoài: $123{,}41$ s trong Ví dụ 13.12. Kết nối theo khối quét quan hệ trong $\ell=\lceil b_r/(M-2)\rceil$ lần, nên với $M=3$ bảng đăng ký học bị quét 100 lần. Nếu cả hai quan hệ đã sắp theo $A$, các bản ghi cùng giá trị nằm liền nhau, và một lượt song song như TRỘN của Thuật toán 12.32 đi qua các giá trị theo thứ tự tăng, tại mỗi giá trị ghép nhóm bản ghi của $r$ với nhóm bản ghi của $s$; mỗi quan hệ chỉ được đọc một lần. Cách làm này là **kết nối trộn** (merge join, sort-merge join). Quan hệ chưa sắp được sắp trước bằng Thuật toán 13.8.

::: algorithm Thuật toán 13.27 (Kết nối trộn: KẾT-NỐI-TRỘN, LẤY-NHÓM, BỎ-QUA-NHỎ-HƠN, GHÉP-NHÓM)
**Đầu vào.** $r$, $s$ đã sắp theo $A$, mỗi quan hệ trên các khối liền nhau; điều kiện $r.A=s.A$.

**Đầu ra.** $r\bowtie_{r.A=s.A}s$.

**Giả thiết.** Mỗi nhóm cùng giá trị $G_s$, tức các bản ghi của $s$ có cùng một giá trị $A$, vừa bộ nhớ. Nhóm nào không vừa thì được ghép với các bản ghi cùng giá trị của $r$ bằng kết nối theo khối.

**Các bước.**

- KẾT-NỐI-TRỘN($r$, $s$): đặt con trỏ $u_r$, $u_s$ ở bản ghi đầu của $r$, $s$. Trong khi cả $r$ lẫn $s$ còn bản ghi:
  1. *lấy nhóm:* $(G_s, u_s)\leftarrow$ LẤY-NHÓM($s$, $u_s$); gọi $v$ là giá trị $A$ của nhóm;
  2. *bỏ qua:* $u_r\leftarrow$ BỎ-QUA-NHỎ-HƠN($r$, $u_r$, $v$);
  3. *ghép nhóm:* $u_r\leftarrow$ GHÉP-NHÓM($r$, $u_r$, $G_s$, $v$).
- LẤY-NHÓM($s$, $u_s$): đọc từ $u_s$ mọi bản ghi liên tiếp có cùng giá trị $A$ với bản ghi tại $u_s$ vào bộ nhớ thành $G_s$; trả $G_s$ và vị trí ngay sau nhóm.
- BỎ-QUA-NHỎ-HƠN($r$, $u_r$, $v$): trong khi bản ghi tại $u_r$ có $A<v$, tăng $u_r$; trả $u_r$.
- GHÉP-NHÓM($r$, $u_r$, $G_s$, $v$): trong khi bản ghi $t_r$ tại $u_r$ có $A=v$, xuất $t_r\cdot t_s$ với mọi $t_s\in G_s$ và tăng $u_r$; trả $u_r$.

**Dừng.** Mỗi vòng tăng $u_s$ ít nhất 1; $u_r$ không bao giờ giảm.

**Chi phí.** $b_r+b_s$ lần truyền khi $r$, $s$ đã sắp.
:::

::: example Ví dụ 13.13 (Kết nối trộn hai quan hệ nhỏ)
**Dữ kiện.** Hai quan hệ của Ví dụ 13.3, đã sắp theo $A$; các bản ghi a3, b1, d8, d13, f7, m5, q6 của $r$ ở vị trí 1 tới 7.

| *lấy nhóm* $G_s$ | $u_r$ trước | *bỏ qua* tới | *ghép nhóm* xuất | $u_r$ sau |
|---|---:|---:|---|---:|
| aA | 1 | 1 | (a, 3, A) | 2 |
| bG | 2 | 2 | (b, 1, G) | 3 |
| cL | 3 | 3 | — (bản ghi 3 là d8) | 3 |
| dN | 3 | 3 | (d, 8, N), (d, 13, N) | 5 |
| mB | 5 | 6 (bỏ f7) | (m, 5, B) | 7 |

**Dừng.** $s$ hết bản ghi; q6 không được xét với bản ghi nào của $s$.

**Kết quả.** Năm bản ghi như Ví dụ 13.3.
:::

![Hai cột bản ghi đã sắp: r bên trái (a3, b1, d8, d13, f7, m5, q6), s bên phải (aA, bG, cL, dN, mB). Ngoặc nhọn bao nhóm G_s = {dN}; con trỏ u_r ở d8, con trỏ u_s ở mB, ngay sau nhóm; đường nối d8–dN, d13–dN tô đậm là hai bản ghi xuất ở bước ghép nhóm.](img/lec-13/ket-noi-tron.svg)

Hình chụp dòng thứ tư của bảng vết: LẤY-NHÓM đã đưa $u_s$ tới mB, con trỏ $u_r$ dừng ở d8 sau bước *bỏ qua*, và cả hai bản ghi d của $r$ ghép với nhóm $G_s$ chỉ có dN.

```python fold
def lay_nhom(s, u_s):
    """LẤY-NHÓM: các bản ghi của s từ vị trí u_s có cùng giá trị kết nối.

    Trả (nhóm G_s, vị trí đầu tiên sau nhóm).
    """
    v, q = s[u_s][0], u_s
    while q < len(s) and s[q][0] == v:
        q += 1
    return s[u_s:q], q


def ket_noi_tron(r, s, vet=None):
    """KẾT-NỐI-TRỘN: r, s là dãy bản ghi đã sắp theo thành phần đầu.

    vet (nếu có) nhận các bộ (G_s, u_r trước khi bỏ qua, u_r sau khi bỏ qua, bản ghi xuất),
    với vị trí trong r đánh từ 1 như bảng vết của Ví dụ 13.13.
    """
    kq, u_r, u_s = [], 0, 0
    while u_r < len(r) and u_s < len(s):
        G_s, u_s = lay_nhom(s, u_s)              # lấy nhóm G_s
        v, dau = G_s[0][0], u_r
        while u_r < len(r) and r[u_r][0] < v:    # bỏ qua bản ghi nhỏ hơn
            u_r += 1
        bo_qua, truoc = u_r, len(kq)
        while u_r < len(r) and r[u_r][0] == v:   # ghép nhóm
            kq.extend(ghep(r[u_r], t_s) for t_s in G_s)
            u_r += 1
        if vet is not None:
            vet.append(([t[0] + str(t[1]) for t in G_s], dau + 1, bo_qua + 1, kq[truoc:]))
    return kq
```

Trong mã, hai vòng `while` sau *lấy nhóm* là BỎ-QUA-NHỎ-HƠN và GHÉP-NHÓM; $r$, $s$ nằm trong bộ nhớ, nên chi phí đọc khối được tính bằng công thức.

::: proposition Mệnh đề 13.28 (Tính đúng và chi phí của kết nối trộn)
**Giả thiết.** $r$, $s$ đã sắp theo $A$; mỗi nhóm $G_s$ vừa bộ nhớ; $b_b$ khối đệm cho mỗi quan hệ.

**Kết luận.**

- (a) Thuật toán 13.27 xuất đúng $r\bowtie_{r.A=s.A}s$, mỗi bản ghi một lần.
- (b) Thuật toán tốn $b_r+b_s$ lần truyền và $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ lần định vị.
- (c) Khi $r$, $s$ chưa sắp, cộng thêm cho mỗi quan hệ chi phí sắp của Định lý 13.10 (hay Mệnh đề 13.13) và chi phí ghi bản đã sắp ra đĩa: $b_r$ lần truyền và $\lceil b_r/b_b\rceil$ lần định vị cho $r$, $b_s$ và $\lceil b_s/b_b\rceil$ cho $s$.
:::

::: proof
**(a) Bất biến.** Gọi $v_1<v_2<\cdots$ là các giá trị $A$ khác nhau của $s$. Trước vòng xử lý $v_k$: đầu ra gồm đúng các bản ghi ghép có giá trị $A$ thuộc $\{v_1,\ldots,v_{k-1}\}$; mọi bản ghi của $r$ trước $u_r$ có $A\le v_{k-1}$, mọi bản ghi từ $u_r$ trở đi có $A>v_{k-1}$.

- *Khởi tạo:* $k=1$, đầu ra rỗng, $u_r$ ở đầu $r$.
- *Duy trì:* vì $s$ đã sắp, bước *lấy nhóm* lấy đúng mọi bản ghi của $s$ có giá trị $v_k$. Bước *bỏ qua* vượt các bản ghi của $r$ có $v_{k-1}<A<v_k$, không khớp bản ghi nào của $s$. Vì $r$ đã sắp, các bản ghi có $A=v_k$ nằm liền nhau ngay sau đó, và bước *ghép nhóm* xuất đúng các bản ghi ghép có giá trị $v_k$, để $u_r$ ở bản ghi đầu tiên có $A>v_k$.
- *Kết thúc:* nếu $s$ hết, mọi giá trị của $s$ đã xử lý; nếu $r$ hết, các giá trị còn lại của $s$ không còn bản ghi nào của $r$ để ghép. Trong cả hai trường hợp, đầu ra là $r\bowtie s$.

**(b)** Vì $G_s$ nằm trong bộ nhớ trong lúc bước *ghép nhóm* chạy, không khối nào của $s$ được đọc lại; $u_r$ không lùi, nên không khối nào của $r$ được đọc lại. Mỗi quan hệ được đọc theo lô $b_b$ khối liền nhau, và hai quan hệ đọc xen kẽ nhau, nên mỗi lô tốn một lần định vị.

**(c)** Bản đã sắp được ghi ra đĩa rồi đọc lại ở (b); mỗi lần ghi theo lô $b_b$ khối tốn một lần định vị. $\square$
:::

::: example Ví dụ 13.14 (Kết nối trộn trên bảng sinh viên và bảng đăng ký học)
**Dữ kiện.** Bảng đăng ký học là $r$ ($b_r=400$), bảng sinh viên là $s$ ($b_s=100$), nên mỗi nhóm $G_s$ có một bản ghi; $b_b=1$; $t_S=4$ ms, $t_T=0{,}1$ ms.

**Đã sắp.** $400+100=500$ lần truyền, $500$ lần định vị: $50+2\,000=2\,050$ ms.

**Chưa sắp, $M=3$.** Bảng đăng ký học: $6\,800$ lần truyền, $6\,268$ lần định vị (Ví dụ 13.6). Bảng sinh viên: $D=\lceil100/3\rceil=34$, $p=\lceil\log_2(100/3)\rceil=6$ vì $2^5=32<33{,}3\le64$; theo Định lý 13.10, $100\cdot13=1\,300$ lần truyền, $2\cdot34+100\cdot11=1\,168$ lần định vị. Cộng phần sắp, phần ghi bản đã sắp của mỗi bảng, rồi phần trộn:

- số lần truyền: $6\,800+400+1\,300+100+500=9\,100$;
- số lần định vị: $6\,268+400+1\,168+100+500=8\,436$;
- thời gian: $910+33\,744=34\,654$ ms.

**Chưa sắp, $M=25$.** Bảng đăng ký học: $1\,200$ lần truyền, $432$ lần định vị (Ví dụ 13.6). Bảng sinh viên: $D=4$, $p=1$, $300$ lần truyền, $8+100=108$ lần định vị. Tổng: $1\,200+400+300+100+500=2\,500$ lần truyền; $432+400+108+100+500=1\,540$ lần định vị; $250+6\,160=6\,410$ ms.

**Trộn thẳng.** Khi tổng số đoạn của hai quan hệ trước lượt trộn cuối không quá $M-1$, lượt trộn cuối của hai phép sắp đưa bản ghi thẳng vào kết nối trộn và bớt $2(b_r+b_s)$ lần truyền (Yu 2021, trang chiếu 22–23); với $M=25$, $16+4=20\le24$, nên kết nối trộn hai bảng chưa sắp còn $1\,500$ lần truyền, $2\,310$ ms.

**Diễn giải.** Kết nối trộn thắng kết nối theo khối ($4\,810$ ms với $M=3$, Ví dụ 13.10) khi hai bảng đã sắp ($2\,050$ ms) và thua xa khi phải sắp với $M=3$: phần sắp và ghi chiếm $8\,600$ trong $9\,100$ lần truyền.
:::

<!-- note-topic-id: lec-13-topic-17 -->
### 5.3 Kết nối băm

Kết nối trộn trên hai bảng chưa sắp tốn $9\,100$ lần truyền khi $M=3$, phần lớn cho việc sắp. Kết nối bằng chỉ cần các bản ghi cùng giá trị gặp nhau, không cần thứ tự giữa các giá trị: theo Mệnh đề 13.19 với $g=h$ là một hàm băm, chỉ cần kết nối từng cặp phần cùng chỉ số, mỗi cặp đủ nhỏ để kết nối trong bộ nhớ.

::: definition Định nghĩa 13.29 (Phân hoạch băm; quan hệ dựng, quan hệ dò)
Cho hàm băm $h$ từ miền của $A$ vào $\{0,1,\ldots,n_h-1\}$.

- **Phân hoạch băm** (hash partitioning) của $r$ theo $h$ là các tập $r_i=\{t\in r: h(t.A)=i\}$, $0\le i\le n_h-1$; mỗi $r_i$ là một **phân hoạch** (partition) và được ghi thành một tệp riêng. Phân hoạch $s_i$ của $s$ dùng cùng hàm $h$.
- Trong **kết nối băm** (hash join), quan hệ $s$ là **quan hệ dựng** (build input): mỗi phân hoạch $s_i$ được nạp vào bộ nhớ và dựng thành một bảng băm. Quan hệ $r$ là **quan hệ dò** (probe input): mỗi bản ghi của $r_i$ tra bảng băm của $s_i$.
:::

Ví dụ: với hai quan hệ nhỏ của Ví dụ 13.3, đặt $h(v)$ bằng thứ tự của chữ cái $v$ trong bảng chữ cái, chia lấy dư cho 3. Ta có $h(a)=1$, $h(b)=2$, $h(c)=0$, $h(d)=1$, $h(f)=0$, $h(m)=13\bmod3=1$, $h(q)=17\bmod3=2$, nên

- $s_0=\{\text{cL}\}$, $s_1=\{\text{aA},\text{dN},\text{mB}\}$, $s_2=\{\text{bG}\}$;
- $r_0=\{\text{f7}\}$, $r_1=\{\text{a3},\text{d8},\text{d13},\text{m5}\}$, $r_2=\{\text{b1},\text{q6}\}$.

Phi ví dụ: phân hoạch $r$ bằng $h$ nhưng phân hoạch $s$ bằng $h_2(v)$ = thứ tự của $v$ chia lấy dư cho 2. Cách này vi phạm điều kiện "cùng hàm $h$". Bản ghi bG có $h_2(b)=0$ nên vào $s_0$, còn b1 có $h(b)=2$ nên vào $r_2$; hai bản ghi khớp nằm ở hai chỉ số khác nhau và cặp (b, 1, G) bị bỏ sót, cũng như (d, 8, N) và (d, 13, N).

::: corollary Hệ quả 13.30 (Cặp khớp nằm trong cùng cặp phân hoạch)
**Giả thiết.** $r$ và $s$ được phân hoạch bằng cùng một hàm $h$.

**Kết luận.** $r\bowtie_{r.A=s.A}s=\bigcup_{i=0}^{n_h-1}\bigl(r_i\bowtie_{r.A=s.A}s_i\bigr)$, các phần đôi một rời nhau.
:::

::: proof
Áp dụng Mệnh đề 13.19 với $g=h$: hai bản ghi khớp có cùng giá trị $A$, nên cùng giá trị $h(A)$, và nằm trong $r_i$, $s_i$ của cùng chỉ số $i$. $\square$
:::

Chiều ngược lại của Hệ quả 13.30 không đúng: a, d, m cùng nằm trong $s_1$ nhưng có giá trị khác nhau, nên bảng băm trong bộ nhớ phải so chính giá trị $A$.

::: algorithm Thuật toán 13.31 (Kết nối băm: KẾT-NỐI-BĂM, PHÂN-HOẠCH, DỰNG, DÒ)
**Đầu vào.** Quan hệ dò $r$, quan hệ dựng $s$; điều kiện $r.A=s.A$; hàm băm $h$ vào $\{0,\ldots,n_h-1\}$; bộ nhớ $M$ khối.

**Đầu ra.** $r\bowtie_{r.A=s.A}s$.

**Giả thiết.** $(n_h+1)\,b_b\le M$, để có một lô đệm vào và một lô đệm ra cho mỗi phân hoạch; mỗi $s_i$ cùng bảng băm của nó vừa bộ nhớ.

**Các bước.**

- KẾT-NỐI-BĂM($r$, $s$):
  1. *phân hoạch:* $s_0,\ldots,s_{n_h-1}\leftarrow$ PHÂN-HOẠCH($s$); $r_0,\ldots,r_{n_h-1}\leftarrow$ PHÂN-HOẠCH($r$).
  2. Với $i=0,\ldots,n_h-1$: *dựng:* $W_i\leftarrow$ DỰNG($s_i$); *dò:* DÒ($r_i$, $W_i$).
- PHÂN-HOẠCH($x$): đọc $x$ theo lô $b_b$ khối; mỗi bản ghi $t$ vào lô ra số $h(t.A)$; lô ra nào đầy thì ghi nối vào tệp của phân hoạch đó; cuối cùng ghi các lô ra còn bản ghi.
- DỰNG($s_i$): đọc $s_i$ và chèn mỗi bản ghi vào bảng băm $W_i$ trong bộ nhớ, dùng một hàm băm $h'$ khác $h$.
- DÒ($r_i$, $W_i$): đọc $r_i$; với mỗi $t_r$, tra $W_i$ theo $h'(t_r.A)$ và xuất $t_r\cdot t_s$ với mọi $t_s$ tìm được có $t_s.A=t_r.A$.

**Dừng.** PHÂN-HOẠCH đọc mỗi quan hệ một lần; vòng dựng, dò chạy đúng $n_h$ lần, mỗi lần đọc $s_i$ và $r_i$ một lần.

**Chi phí.** Nhiều nhất $3(b_r+b_s)+4n_h$ lần truyền.
:::

Hàm $h'$ khác $h$ vì mọi bản ghi của $s_i$ có cùng $h(A)=i$: bảng băm dùng lại $h$ sẽ dồn cả phân hoạch vào một thùng.

::: example Ví dụ 13.15 (Kết nối băm hai quan hệ nhỏ)
**Dữ kiện.** $r$, $s$ của Ví dụ 13.3; $h(v)$ = thứ tự của $v$ chia lấy dư cho 3, $n_h=3$. Bước *phân hoạch* cho các phân hoạch đã tính sau Định nghĩa 13.29.

| $i$ | *dựng* $W_i$ từ $s_i$ | *dò* bằng $r_i$ | Xuất |
|---:|---|---|---|
| 0 | cL | f7: không có f | — |
| 1 | aA, dN, mB | a3, d8, d13, m5 | (a, 3, A), (d, 8, N), (d, 13, N), (m, 5, B) |
| 2 | bG | b1, q6: không có q | (b, 1, G) |

**Kết quả.** Năm bản ghi như Ví dụ 13.3. Trong $W_1$, a3 chỉ ghép với aA dù dN, mB cùng phân hoạch, vì DÒ so chính giá trị $A$.
:::

![Phân hoạch băm hai quan hệ nhỏ với h = thứ tự chữ cái mod 3. Bên trái: s chia thành s0 (cL), s1 (aA, dN, mB), s2 (bG); bên phải: r chia thành r0 (f7), r1 (a3, d8, d13, m5), r2 (b1, q6). Mỗi cặp si, ri nối bằng một mũi tên "dựng rồi dò"; không có mũi tên chéo giữa các chỉ số khác nhau.](img/lec-13/phan-hoach-bam.svg)

Không có mũi tên chéo trong hình chính là Hệ quả 13.30: không cặp khớp nào nằm ở hai chỉ số khác nhau.

```python fold
def phan_hoach(dia, tep, h, n_h, f_r):
    """PHÂN-HOẠCH: chia tệp thành n_h phân hoạch theo h(giá trị kết nối).

    Một khối vào, mỗi phân hoạch một khối ra (b_b = 1); khối ra đầy thì ghi
    ra đĩa, cuối cùng ghi các khối chưa đầy. Mỗi phân hoạch có một vùng khối
    liền nhau riêng, nên DỰNG và DÒ đọc mỗi phân hoạch với một lần định vị.
    Trả n_h tệp (danh sách số hiệu khối).
    """
    ra = [[] for _ in range(n_h)]
    tep_ra = [[] for _ in range(n_h)]
    vung = [dia.cap_khoi(len(tep)) for _ in range(n_h)]   # vùng của mỗi phân hoạch
    for k in tep:
        for t in dia.doc_ngau_nhien(k):
            i = h(t[0])
            ra[i].append(t)
            if len(ra[i]) == f_r:                # khối ra của phân hoạch i đầy
                ghi_khoi_ra(dia, vung[i], tep_ra[i], ra[i])
                ra[i] = []
    for i in range(n_h):                         # khối chưa đầy
        if ra[i]:
            ghi_khoi_ra(dia, vung[i], tep_ra[i], ra[i])
    return tep_ra


def ghi_khoi_ra(dia, dau_vung, tep_i, khoi):
    """Ghi khối ra vào khối kế tiếp trong vùng của phân hoạch: một lần định vị."""
    k_moi = dau_vung + len(tep_i)
    dia.ghi_ngau_nhien(k_moi, khoi)
    tep_i.append(k_moi)
```

```python fold
def dung(dia, s_i):
    """DỰNG: đọc phân hoạch s_i, dựng bảng băm trong bộ nhớ (hàm băm khác h)."""
    bang_bam = {}
    for k in s_i:
        for t_s in dia.doc(k):
            bang_bam.setdefault(t_s[0], []).append(t_s)
    return bang_bam


def do(dia, r_i, bang_bam, kq):
    """DÒ: với mỗi bản ghi của r_i, ghép với các bản ghi của s_i có cùng giá trị.

    Từ điển so giá trị thật, nên hai giá trị cùng h không bị ghép nhầm.
    """
    for k in r_i:
        for t_r in dia.doc(k):
            for t_s in bang_bam.get(t_r[0], []):
                kq.append(ghep(t_r, t_s))


def ket_noi_bam(dia, tep_r, tep_s, h, n_h, f_r):
    """KẾT-NỐI-BĂM: s là quan hệ dựng, r là quan hệ dò. Trả (kết quả, s_i, r_i)."""
    s_p = phan_hoach(dia, tep_s, h, n_h, f_r)    # phân hoạch s
    r_p = phan_hoach(dia, tep_r, h, n_h, f_r)    # phân hoạch r
    kq = []
    for i in range(n_h):
        bang_bam = dung(dia, s_p[i])             # dựng
        do(dia, r_p[i], bang_bam, kq)            # dò
    return kq, s_p, r_p
```

Gói thực hành dùng $b_b=1$; mỗi phân hoạch có một vùng khối liền nhau riêng, mỗi lần ghi một khối ra tốn một lần định vị, và DỰNG, DÒ đọc mỗi phân hoạch với một lần định vị. Bảng băm của DỰNG là từ điển Python, có hàm băm riêng, khác $h$.

::: proposition Mệnh đề 13.32 (Tính đúng và chi phí của kết nối băm khi $s$ vừa một lượt phân hoạch)
**Giả thiết.** $n_h\ge\lceil b_s/M\rceil$ và băm đều, nên mỗi $s_i$ có không quá $M$ khối (bỏ qua chỗ của bảng băm và khối đệm của bước dò); $(n_h+1)\,b_b\le M$; không có tràn bảng băm.

**Kết luận.**

- (a) Thuật toán 13.31 xuất đúng $r\bowtie_{r.A=s.A}s$, mỗi bản ghi một lần.
- (b) Thuật toán tốn nhiều nhất $3(b_r+b_s)+4n_h$ lần truyền.
- (c) Thuật toán tốn nhiều nhất $2\bigl(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil\bigr)+4n_h$ lần định vị.
- (d) Khi mọi phân hoạch gồm các khối đầy và số khối của mỗi phân hoạch chia hết cho $b_b$, thuật toán tốn đúng $3(b_r+b_s)$ lần truyền và $2\bigl(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil\bigr)+2n_h$ lần định vị.

Hai giả thiết về bộ nhớ cùng thỏa khi và chỉ khi $\lceil b_s/M\rceil+1\le\lfloor M/b_b\rfloor$; điều này kéo theo $M^2\ge b_s\,b_b+M\,b_b$, nên $M$ phải cỡ $\sqrt{b_s\,b_b}$ trở lên. Với $b_b=1$, điều kiện là $M\ge\lceil b_s/M\rceil+1$.
:::

::: proof
**(a)** Hai quan hệ được phân hoạch bằng cùng hàm $h$, nên theo Hệ quả 13.30, $r\bowtie s$ là hợp rời của các $r_i\bowtie s_i$. Với mỗi $i$, DỰNG đưa mọi bản ghi của $s_i$ vào $W_i$, và DÒ xuất với mỗi $t_r\in r_i$ đúng các bản ghi $t_s\in s_i$ có $t_s.A=t_r.A$, tức đúng $r_i\bowtie s_i$. Vòng chạy qua mọi $i$ một lần.

**(b), (c) Phân hoạch.** Đọc $r$ và $s$ một lần: $b_r+b_s$ lần truyền, theo lô $b_b$ khối, $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ lần định vị. Ghi các phân hoạch: mỗi bản ghi được ghi một lần, nên phân hoạch $r_i$ gồm $x_i$ khối đầy và nhiều nhất một khối chưa đầy, với $\sum_ix_i\le b_r$; tổng cộng nhiều nhất $b_r+b_s+2n_h$ khối. Các lô ra ghi xen kẽ với các lần đọc, nên mỗi lô tốn một lần định vị. Phân hoạch $r_i$ cần nhiều nhất $\lceil(x_i+1)/b_b\rceil\le x_i/b_b+1$ lô, nên các phân hoạch của $r$ cần nhiều nhất $b_r/b_b+n_h\le\lceil b_r/b_b\rceil+n_h$ lô; tương tự với $s$.

**Dựng và dò.** Đọc mỗi phân hoạch một lần, liền một mạch: nhiều nhất $b_r+b_s+2n_h$ lần truyền, và một lần định vị cho mỗi trong $2n_h$ phân hoạch.

**Cộng lại.** Nhiều nhất $3(b_r+b_s)+4n_h$ lần truyền và $2(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil)+4n_h$ lần định vị.

**(d)** Không còn khối chưa đầy, nên mỗi bước đọc hay ghi đúng $b_r+b_s$ khối. Phân hoạch $r_i$ có $x_i$ khối, $b_b$ chia hết $x_i$, nên cần đúng $x_i/b_b$ lô, và các phân hoạch của $r$ cần $b_r/b_b=\lceil b_r/b_b\rceil$ lô; tương tự với $s$. Cộng với $2n_h$ lần định vị của bước dựng, dò, ta được kết luận. $\square$
:::

::: example Ví dụ 13.16 (Kết nối băm trên bảng sinh viên và bảng đăng ký học)
**Dữ kiện.** Bảng sinh viên là $s$, quan hệ dựng ($b_s=100$); bảng đăng ký học là $r$, quan hệ dò ($b_r=400$); $t_S=4$ ms, $t_T=0{,}1$ ms; bỏ qua chỗ của bảng băm.

**$M=20$.** $n_h=\lceil100/20\rceil=5$ phân hoạch, mỗi $s_i$ 20 khối và mỗi $r_i$ 80 khối. Bước phân hoạch cần $n_h+1=6$ lô (một lô vào, năm lô ra), nên lô lớn nhất là $b_b=\lfloor M/(n_h+1)\rfloor=\lfloor20/6\rfloor=3$.

- số lần truyền, theo Mệnh đề 13.32(b): nhiều nhất $3(400+100)+4\cdot5=1\,520$;
- số lần định vị, theo (c): nhiều nhất $2(\lceil400/3\rceil+\lceil100/3\rceil)+4\cdot5=2(134+34)+20=356$;
- thời gian: nhiều nhất $152+1\,424=1\,576$ ms.

**$M=25$.** $n_h=\lceil100/25\rceil=4$; $b_b=\lfloor25/5\rfloor=5$: nhiều nhất $3\cdot500+16=1\,516$ lần truyền, $2(80+20)+16=216$ lần định vị, $151{,}6+864=1\,015{,}6$ ms.

**Diễn giải.** Với $M=20$, kết nối theo khối tốn $298$ ms (Ví dụ 13.10), nhanh hơn kết nối băm: bảng sinh viên chỉ cần 6 nhóm 18 khối, nên bảng đăng ký học chỉ bị quét 6 lần, còn kết nối băm luôn đọc ghi mỗi khối ba lần. Kết nối băm thắng khi số lần quét $\ell=\lceil b_r/(M-2)\rceil$ của kết nối theo khối lớn hơn nhiều 3.
:::

::: remark Nhận xét 13.33 (Phân hoạch đệ quy, tràn bảng băm và khóa lệch)
- **Phân hoạch đệ quy** (recursive partitioning). Khi $n_h+1>M/b_b$, một lượt không đủ lô ra cho mọi phân hoạch; mỗi lượt chia mỗi phần thành tối đa $\lfloor M/b_b\rfloor-1$ phần nhỏ hơn bằng một hàm băm mới, cho tới khi mỗi phân hoạch của $s$ vừa bộ nhớ, sau $\lceil\log_{\lfloor M/b_b\rfloor-1}(b_s/M)\rceil$ lượt. Với $M=3$, bảng sinh viên cần $\lceil\log_2(100/3)\rceil=6$ lượt; mỗi lượt đọc ghi cả hai bảng, tổng cộng $2\cdot500\cdot6+500=6\,500$ lần truyền và $2\cdot500\cdot6=6\,000$ lần định vị, $24\,650$ ms (bỏ qua khối chưa đầy và lần định vị của bước dựng, dò).
- **Tràn bảng băm** (hash-table overflow). Khi nhiều bản ghi của $s$ cùng giá trị $A$, hay $h$ không đều, phân hoạch **lệch** (skewed) và một $s_i$ có thể vượt bộ nhớ. Tăng số phân hoạch thêm một **hệ số dự phòng** (fudge factor) khoảng 20%, như $d$ của Định nghĩa 12.23, xử lý được độ lệch nhỏ.
- **Giải quyết tràn** (overflow resolution) chia tiếp $s_i$ quá lớn và $r_i$ bằng một hàm băm khác; **tránh tràn** (overflow avoidance) chia $s$ thành nhiều phân hoạch nhỏ rồi gộp cho vừa bộ nhớ. Khi rất nhiều bản ghi cùng giá trị, cả hai cách thất bại, và phân hoạch đó được kết nối theo khối (Silberschatz và cộng sự 2019, §15.5.5.2–15.5.5.3, tr. 714–715).
:::

<!-- note-topic-id: lec-13-topic-18 -->
### 5.4 Kết nối băm lai

Với $M=25$, $b_b=1$ và $n_h=5$ phân hoạch 20 khối gồm các khối đầy, kết nối băm tốn $1\,500$ lần truyền và $2\cdot500+2\cdot5=1\,010$ lần định vị, $4\,190$ ms (Mệnh đề 13.32(d)); bước phân hoạch chỉ dùng 6 khối, 19 khối để trống. **Kết nối băm lai** (hybrid hash join) dùng bộ nhớ đó để giữ nguyên $s_0$: 20 khối cho $s_0$, 1 khối vào, 4 khối ra cho $s_1,\ldots,s_4$. Khi đó $s_0$ không phải ghi ra rồi đọc lại, và mỗi bản ghi của $r_0$ dò bảng băm của $s_0$ ngay khi đọc tới.

::: algorithm Thuật toán 13.34 (Kết nối băm lai, PHÂN-HOẠCH-LAI)
**Đầu vào.** Như Thuật toán 13.31.

**Đầu ra.** $r\bowtie_{r.A=s.A}s$.

**Giả thiết.** $s_0$ cùng bảng băm của nó vừa $M-n_h\,b_b$ khối; $n_h\,b_b$ khối còn lại gồm $b_b$ khối đệm vào và $(n_h-1)\,b_b$ khối ra cho các phân hoạch $1,\ldots,n_h-1$; các giả thiết khác như Thuật toán 13.31.

**Các bước.** KẾT-NỐI-BĂM giữ nguyên, với PHÂN-HOẠCH thay bằng PHÂN-HOẠCH-LAI và vòng dựng, dò chỉ chạy $i=1,\ldots,n_h-1$:

- PHÂN-HOẠCH-LAI($s$): như PHÂN-HOẠCH, nhưng bản ghi có $h=0$ được *giữ $s_0$*: chèn vào bảng băm $W_0$ trong bộ nhớ, không ghi ra đĩa.
- PHÂN-HOẠCH-LAI($r$): như PHÂN-HOẠCH, nhưng bản ghi $t_r$ có $h=0$ được *dò $r_0$*: tra $W_0$ và xuất ngay các bản ghi ghép, không ghi ra đĩa.

**Dừng.** Như Thuật toán 13.31, với $n_h-1$ cặp phân hoạch trong vòng dựng, dò.

**Chi phí.** Ít hơn Thuật toán 13.31 $2(b_{r_0}+b_{s_0})$ lần truyền, vì $r_0$, $s_0$ không được ghi ra rồi đọc lại.
:::

Trên hai quan hệ nhỏ với $h$ của Ví dụ 13.15, $s_0=\{\text{cL}\}$ ở lại bộ nhớ, f7 dò ngay và không khớp; hai cặp phân hoạch 1, 2 cho năm bản ghi như trước.

::: proposition Mệnh đề 13.35 (Chi phí của kết nối băm lai)
**Giả thiết.** Như Mệnh đề 13.32, thêm giả thiết của Thuật toán 13.34; mọi phân hoạch gồm các khối đầy và số khối của mỗi phân hoạch chia hết cho $b_b$, như Mệnh đề 13.32(d); $s_0$, $r_0$ chiếm $b_{s_0}$, $b_{r_0}$ khối.

**Kết luận.**

- (a) Thuật toán 13.34 xuất đúng $r\bowtie_{r.A=s.A}s$, mỗi bản ghi một lần.
- (b) Thuật toán tốn $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ lần truyền.
- (c) Thuật toán tốn $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil+\lceil(b_r-b_{r_0})/b_b\rceil+\lceil(b_s-b_{s_0})/b_b\rceil+2(n_h-1)$ lần định vị.
:::

::: proof
**(a)** Khi PHÂN-HOẠCH-LAI đọc $r$, mọi bản ghi của $s_0$ đã nằm trong $W_0$, nên mỗi $t_r\in r_0$ dò $W_0$ và xuất đúng các bản ghi ghép với $s_0$: phần $r_0\bowtie s_0$. Các cặp $i\ge1$ được xử lý như kết nối băm. Theo Hệ quả 13.30, hợp của các phần là $r\bowtie s$.

**(b), (c)** So với Mệnh đề 13.32(d): mỗi khối của $r_0$ và $s_0$ không được ghi ở bước phân hoạch và không được đọc lại ở bước dựng, dò, nên bớt $2(b_{r_0}+b_{s_0})$ lần truyền. Về định vị, việc đọc $r$, $s$ giữ nguyên; việc ghi chỉ còn các phân hoạch $1,\ldots,n_h-1$; bước dựng, dò còn $n_h-1$ cặp phân hoạch, mỗi phân hoạch một lần định vị. $\square$
:::

::: example Ví dụ 13.17 (Kết nối băm lai trên bảng sinh viên và bảng đăng ký học, $M=25$)
**Dữ kiện.** $b_s=100$, $b_r=400$; $b_b=1$; $n_h=5$ phân hoạch, mỗi $s_i$ 20 khối và mỗi $r_i$ 80 khối. Bộ nhớ: 20 khối giữ $s_0$, 1 khối vào, 4 khối ra; $20+1+4=25$. Giả thiết của Mệnh đề 13.35.

**Số lần truyền.** $3(400+100)-2(80+20)=1\,500-200=1\,300$, so với $1\,500$ của kết nối băm cùng 5 phân hoạch; giảm $200/1\,500\approx13{,}3\%$.

**Số lần định vị.** $400+100$ để đọc, $320+80$ để ghi các phân hoạch $1$ tới $4$, $2\cdot4$ cho bước dựng, dò: $500+400+8=908$, so với $2\cdot500+2\cdot5=1\,010$ của kết nối băm cùng $b_b=1$ và 5 phân hoạch.

**Thời gian.** $130+3\,632=3\,762$ ms, so với $150+4\,040=4\,190$ ms.

**Diễn giải.** Kết nối băm của Ví dụ 13.16 với cùng $M=25$ dùng bộ nhớ dư cho lô $b_b=5$ và tốn nhiều nhất $1\,015{,}6$ ms. Trên bảng nhỏ này, dùng bộ nhớ dư để giảm lần định vị có lợi hơn giữ $s_0$: kết nối băm lai đáng dùng khi $M$ lớn hơn nhiều $\sqrt{b_s\,b_b}$; nếu kết nối băm lai cũng dùng lô $b_b=5$, ngưỡng đó là $\sqrt{100\cdot5}\approx22{,}4$, gần $M=25$. Kết nối theo khối với $M=25$ còn nhanh hơn cả hai: bảng sinh viên vừa $\lceil100/23\rceil=5$ nhóm, nên tốn $5\cdot400+100=2\,100$ lần truyền, $10$ lần định vị, $250$ ms.
:::

![Bộ nhớ 25 khối của kết nối băm lai: một dải 20 khối ghi "s0 và bảng băm", một khối "vào", bốn khối "ra 1" tới "ra 4". Mũi tên từ khối vào: bản ghi có h = 0 đi vào dải s0 (khi đọc s) hoặc dò dải s0 rồi đi thẳng ra kết quả (khi đọc r); bản ghi có h ≠ 0 đi vào khối ra tương ứng rồi xuống đĩa.](img/lec-13/bo-nho-bam-lai.svg)

Hình là bộ nhớ của Ví dụ 13.17 trong lúc PHÂN-HOẠCH-LAI đọc $r$; hai mũi tên tới dải $s_0$ là hai thao tác *giữ $s_0$* và *dò $r_0$*.

::: remark Nhận xét 13.36 (Trong thực hành: kết nối băm lai trong PostgreSQL)
Tệp `nodeHashjoin.c` của PostgreSQL cài kết nối băm dựa trên kết nối băm lai. Khi các bản ghi phía trong không vừa bộ nhớ, phép kết nối chạy thành nhiều đợt (batch), mỗi đợt là một cặp phân hoạch; đợt đầu được giữ trong bộ nhớ như $s_0$. Khi một đợt vẫn quá lớn, số đợt được gấp đôi, một dạng giải quyết tràn (mã nguồn PostgreSQL, `nodeHashjoin.c`).
:::

::: exercise Bài tập 13.5 (Kết nối băm lai với bộ nhớ lớn hơn)
Kết nối bảng sinh viên ($b_s=100$, quan hệ dựng) với bảng đăng ký học ($b_r=400$) bằng kết nối băm lai, $M=45$, $b_b=1$. Phân hoạch $s_0$ có 40 khối và được giữ trong bộ nhớ; bốn phân hoạch còn lại mỗi phân hoạch 15 khối. Giả sử $h$ chia bảng đăng ký học theo cùng tỉ lệ. Bỏ qua các khối chưa đầy và chỗ của bảng băm.

- (a) Kiểm tra bộ nhớ đủ cho cách phân hoạch này.
- (b) Tính số lần truyền và so với kết nối băm thường.
- (c) Tính số lần định vị và thời gian.
:::

::: hint
Phân hoạch $r_0$ chiếm cùng tỉ lệ $40/100$ của bảng đăng ký học. Dùng Mệnh đề 13.35.
:::

::: solution
**Câu (a).** 40 khối giữ $s_0$, 1 khối vào, 4 khối ra: $40+1+4=45=M$. Mỗi $s_i$ khác có 15 khối, vừa bộ nhớ ở bước dựng.

**Câu (b).** $b_{r_0}=400\cdot40/100=160$. Số lần truyền: $3\cdot500-2(160+40)=1\,500-400=1\,100$, giảm $400/1\,500\approx26{,}7\%$ so với $1\,500$.

**Câu (c).** Đọc: $400+100=500$; ghi các phân hoạch 1 tới 4: $(400-160)+(100-40)=300$; dựng, dò: $2\cdot4=8$. Tổng $808$ lần định vị; thời gian $1\,100\cdot0{,}1+808\cdot4=110+3\,232=3\,342$ ms.

**Kiểm tra lại.** Mỗi phân hoạch khác của $r$ có $(400-160)/4=60$ khối; $160+4\cdot60=400$ và $40+4\cdot15=100$.
:::

**Câu hỏi tự kiểm tra.**

1. Bảng đăng ký học và bảng sinh viên đã sắp theo `ID`, $M=11$, $b_b=5$. Tính số lần truyền, số lần định vị và thời gian của kết nối trộn, và so với kết nối theo khối với cùng $M$.
2. Với $b_s=100$ và $b_b=4$, tìm $M$ nhỏ nhất để kết nối băm không cần phân hoạch đệ quy.
3. Điều kiện kết nối là $r.A\le s.B$, và $s$ có B+-Tree trên $B$. Kết nối dùng chỉ mục có dùng được không? Nếu có, viết lời gọi tra cho bản ghi $t_r$.

::: solution Lời giải câu hỏi tự kiểm tra
1. Theo Mệnh đề 13.28(b): $400+100=500$ lần truyền, $\lceil400/5\rceil+\lceil100/5\rceil=80+20=100$ lần định vị, $50+400=450$ ms. Kết nối theo khối với bảng sinh viên ngoài: $\ell=\lceil100/9\rceil=12$, $12\cdot400+100=4\,900$ lần truyền, $24$ lần định vị, $490+96=586$ ms. Kết nối trộn nhanh hơn.
2. Cần $n_h\ge\lceil100/M\rceil$ và $(n_h+1)\cdot4\le M$. Với $M=23$: $n_h\ge5$ nhưng $6\cdot4=24>23$. Với $M=24$: $n_h=5$, $6\cdot4=24\le24$, mỗi $s_i$ 20 khối. Vậy $M=24$; giá trị xấp xỉ $\sqrt{b_s\,b_b}=20$ thấp hơn vì bỏ số hạng $M\,b_b$ của $M^2\ge b_s\,b_b+M\,b_b$ và bỏ phần làm tròn.
3. Dùng được: với mỗi $t_r$, các bản ghi khớp là các $t_s$ có $t_s.B\ge t_r.A$, trả bằng TÌM-KHOẢNG(gốc, $t_r.A$, $+\infty$). Kết nối trộn và kết nối băm không dùng được vì điều kiện không là phép so bằng.
:::

Mỗi cải tiến đòi một điều kiện mà kết nối theo khối không cần, và thắng nó trong một trường hợp riêng. Kết nối dùng chỉ mục cần một chỉ mục trả lời được $\theta$, và thắng khi quan hệ ngoài còn vài bản ghi. Kết nối trộn tốn $2\,050$ ms khi hai bảng mẫu đã sắp, $34\,654$ ms khi phải sắp với $M=3$. Kết nối băm với bảng sinh viên làm quan hệ dựng và $b_b=1$ không cần phân hoạch đệ quy khi $M\ge\lceil100/M\rceil+1$, tức $M\ge11$; với $M=3$, nó tốn $24\,650$ ms, chậm hơn $4\,810$ ms của kết nối theo khối.

<!-- note-topic-id: lec-13-topic-19 -->
## 6. Chọn thuật toán kết nối theo kích thước, bộ nhớ và chỉ mục

Trên hai bảng mẫu với $M=20$, thời gian kết nối trải từ $298$ ms tới $141\,640$ ms tùy thuật toán. Chúng ta đặt năm thuật toán kết nối lên cùng hai bảng và cùng ba mức bộ nhớ. Bảng 1 lấy số từ các Ví dụ 13.4, 13.10, 13.12, 13.14, 13.16, 13.17 và Nhận xét 13.33; kết nối băm lấy cận trên của Mệnh đề 13.32 khi $M=20$, $M=25$, và bỏ qua khối chưa đầy khi phân hoạch đệ quy ở $M=3$.

**Bảng 1.** Thời gian kết nối bảng sinh viên với bảng đăng ký học (ms).

| Thuật toán | $M=3$ | $M=20$ | $M=25$ |
|---|---:|---:|---:|
| vòng lặp lồng, bảng đăng ký học ngoài | 141 640 | 141 640 | 141 640 |
| theo khối, bảng sinh viên ngoài | 4 810 | 298 | 250 |
| dùng chỉ mục, B+-Tree, bộ đệm rỗng | 123 410 | 123 410 | 123 410 |
| trộn, hai bảng chưa sắp | 34 654 | 9 730 | 6 410 |
| băm, bảng sinh viên dựng | 24 650 | 1 576 | 1 015,6 |

Với $M=20$, kết nối trộn sắp bảng đăng ký học trong 2 lượt ($D=20>K=19$), tổng $9\,730$ ms.

![Biểu đồ cột thời gian, trục dọc thang logarit từ 100 ms tới 1 000 000 ms, ba nhóm cột M = 3, M = 20, M = 25; trong mỗi nhóm năm cột: vòng lặp lồng, theo khối, dùng chỉ mục, trộn, băm. Cột theo khối thấp nhất ở cả ba nhóm.](img/lec-13/so-sanh-ket-noi.svg)

Trên hai bảng này, kết nối theo khối thắng ở mọi $M$, vì bảng sinh viên chỉ có 100 khối.

::: example Ví dụ 13.18 (Hai quan hệ lớn gấp 100 lần)
**Dữ kiện.** Quan hệ nhỏ có $10\,000$ khối, quan hệ lớn có $40\,000$ khối, gấp 100 lần hai bảng mẫu; $t_S=4$ ms, $t_T=0{,}1$ ms. Trong kết nối theo khối, quan hệ nhỏ là $r$, quan hệ ngoài; trong kết nối băm, quan hệ nhỏ là $s$, quan hệ dựng.

**$M=200$, theo khối.** $\ell=\lceil10\,000/198\rceil=51$:

- số lần truyền: $51\cdot40\,000+10\,000=2\,050\,000$;
- số lần định vị: $2\cdot51=102$;
- thời gian: $205\,000+408=205\,408$ ms.

**$M=200$, băm.** $n_h=\lceil10\,000/200\rceil=50$; $b_b=\lfloor200/51\rfloor=3$:

- số lần truyền: nhiều nhất $3\cdot50\,000+4\cdot50=150\,200$;
- số lần định vị: nhiều nhất $2(\lceil40\,000/3\rceil+\lceil10\,000/3\rceil)+200=2(13\,334+3\,334)+200=33\,536$;
- thời gian: nhiều nhất $15\,020+134\,144=149\,164$ ms.

**$M=400$.** Theo khối: $\ell=\lceil10\,000/398\rceil=26$, $1\,050\,000$ lần truyền, $52$ lần định vị, $105\,208$ ms. Băm: $n_h=25$, $b_b=\lfloor400/26\rfloor=15$, nhiều nhất $150\,100$ lần truyền, $2(2\,667+667)+100=6\,768$ lần định vị, $15\,010+27\,072=42\,082$ ms.

**Diễn giải.** Kết nối theo khối quét quan hệ lớn $\ell$ lần, $\ell$ tỉ lệ với $10\,000/M$; kết nối băm đọc ghi mỗi khối ba lần, không phụ thuộc $M$. Khi số lần quét $\ell$ lớn hơn nhiều 3, kết nối băm thắng: với $M=400$, nhanh hơn $105\,208/42\,082\approx2{,}5$ lần.
:::

**Bảng 2.** Năm thuật toán kết nối.

| Thuật toán | Điều kiện kết nối | Đòi hỏi | Số lần truyền | Chọn khi |
|---|---|---|---|---|
| vòng lặp lồng | mọi $\theta$ | — | $n_r\,b_s+b_r$ | quan hệ trong vừa bộ nhớ, hoặc quan hệ ngoài chỉ vài bản ghi |
| theo khối | mọi $\theta$ | $M\ge3$ | $\lceil b_r/(M-2)\rceil\,b_s+b_r$ | $\theta$ không là phép so bằng; quan hệ nhỏ hơn vừa vài nhóm $M-2$ khối |
| dùng chỉ mục | bằng; khoảng với B+-Tree | chỉ mục trên $s$ trả lời được $\theta$ | $b_r$, cộng $n_r$ lần tra, mỗi lần $c_s$ ms | quan hệ ngoài còn ít bản ghi |
| trộn | bằng | hai quan hệ đã sắp, hoặc chi phí sắp; mỗi $G_s$ vừa bộ nhớ | $b_r+b_s$, cộng chi phí sắp | hai quan hệ đã sắp; kết quả cần sắp theo $A$ |
| băm, băm lai | bằng | $M$ cỡ $\sqrt{b_s\,b_b}$ trở lên; phân hoạch không lệch | nhiều nhất $3(b_r+b_s)+4n_h$; bớt $2(b_{r_0}+b_{s_0})$ với băm lai | hai quan hệ lớn, chưa sắp, không có chỉ mục |

::: remark Nhận xét 13.37 (Trong thực hành: chọn thuật toán lúc chạy)
Khi quan hệ ngoài là kết quả của một phép chọn, số bản ghi của nó chỉ biết chắc lúc chạy, trong khi kết nối dùng chỉ mục chỉ rẻ hơn kết nối băm khi số đó nhỏ. Một số hệ chọn giữa hai thuật toán sau khi đếm số bản ghi của quan hệ ngoài (Silberschatz và cộng sự 2019, tr. 717). Từ SQL Server 2017, phép kết nối thích ứng (adaptive join) hoãn lựa chọn giữa kết nối băm và vòng lặp lồng tới khi đầu vào thứ nhất đã được đọc xong (tài liệu SQL Server, "Joins").
:::

**Câu hỏi tự kiểm tra.**

1. Với hai quan hệ $10\,000$ và $40\,000$ khối của Ví dụ 13.18 và $M=1\,000$, tính số lần truyền của kết nối theo khối và của kết nối băm (bỏ qua khối chưa đầy). Thuật toán nào ít lần truyền hơn?
2. Sau một phép chọn, quan hệ ngoài chỉ còn 3 bản ghi sinh viên, đã nằm trong bộ nhớ; bảng đăng ký học có B+-Tree không phân cụm trên `ID` với $h_i=4$, bộ đệm rỗng. Chọn thuật toán kết nối và tính thời gian.

::: solution Lời giải câu hỏi tự kiểm tra
1. Theo khối: $\ell=\lceil10\,000/998\rceil=11$, $11\cdot40\,000+10\,000=450\,000$ lần truyền. Băm: $n_h=\lceil10\,000/1\,000\rceil=10$, $10+1\le1\,000$ nên không cần phân hoạch đệ quy; $3\cdot50\,000=150\,000$ lần truyền. Kết nối băm ít hơn 3 lần.
2. Kết nối dùng chỉ mục: 3 lần tra, mỗi lần trung bình $24{,}6$ ms (Ví dụ 13.12), tổng $73{,}8$ ms. Kết nối theo khối với 3 bản ghi trong một nhóm quét bảng đăng ký học một lần: $400\cdot0{,}1+4=44$ ms. Chọn kết nối theo khối.
:::

Trên hai bảng mẫu, kết nối theo khối nhanh nhất ở cả ba mức bộ nhớ; với hai quan hệ gấp 100 lần và $M=400$, kết nối băm nhanh hơn nó $2{,}5$ lần.

<!-- note-topic-id: lec-13-topic-20 -->
<!-- note-collapsed -->
## Đọc thêm: Kết nối trộn lai, điều kiện kết nối phức hợp và bộ lọc bit

### Kết nối trộn lai

Khi $r$ đã sắp theo $A$ còn $s$ chưa sắp nhưng có B+-Tree phụ trên $A$, **kết nối trộn lai** (hybrid merge join) trộn $r$ với các mục ở lá của chỉ mục, cho các bản ghi của $r$ kèm địa chỉ bản ghi khớp của $s$. Sắp kết quả theo địa chỉ rồi đọc $s$ theo thứ tự vật lý, mỗi khối cần dùng của $s$ được đọc một lần, thay cho một lần định vị mỗi bản ghi như Ví dụ 13.2 (Silberschatz và cộng sự 2019, §15.5.4.3, tr. 712).

### Điều kiện kết nối phức hợp

Với điều kiện hội $\theta_1\wedge\theta_2\wedge\cdots\wedge\theta_n$, chọn một điều kiện $\theta_i$ có thuật toán nhanh, như một phép so bằng cho kết nối băm, tính $r\bowtie_{\theta_i}s$, và giữ các bản ghi ghép thỏa các điều kiện còn lại. Với điều kiện tuyển $\theta_1\vee\cdots\vee\theta_n$, kết quả là hợp của các $r\bowtie_{\theta_i}s$, sau khi loại bản ghi trùng (Silberschatz và cộng sự 2019, §15.5.6, tr. 718). Khi không điều kiện con nào là phép so bằng hay phép so khoảng có chỉ mục, chỉ còn vòng lặp lồng và kết nối theo khối.

### Bộ lọc bit trong kết nối băm

**Bộ lọc bit** (bitmap filter, Babb array) là một mảng bit. Khi phân hoạch quan hệ dựng, ta bật bit ứng với giá trị băm của mỗi bản ghi; khi phân hoạch quan hệ dò, bản ghi có bit bằng 0 không khớp bản ghi nào của quan hệ dựng nên bị bỏ ngay, không ghi ra đĩa (Yu 2021, trang chiếu 51). Đây là bộ lọc Bloom một hàm băm (Định nghĩa 08.22): bản ghi qua lọc vẫn phải dò bảng băm.

<!-- note-topic-id: lec-13-topic-21 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 13.1 (Truy vấn ORDER BY với bộ nhớ nhỏ)
**Bài toán.** Một truy vấn `ORDER BY ID` trên bảng đăng ký học (400 khối 4 KB, tức $1{,}6$ MB) chạy trong PostgreSQL 19. Với `work_mem` mặc định 4 MB, cả bảng được sắp trong bộ nhớ; khi `work_mem` được đặt 80 kB (nhỏ nhất là 64 kB), `EXPLAIN ANALYZE` báo phép sắp chạy trên đĩa (tài liệu PostgreSQL 19, §14.1.2, §19.4.1).

**Mô hình và giả thiết.** 80 kB ứng với $M=20$ khối 4 KB, 84 kB ứng với $M=21$; một khối đệm cho mỗi đoạn. Định lý 13.10 cho số lượt và chi phí.

**Áp dụng và chi phí.**

- $M=20$: $D=20>K=19$, nên $p=2$: $400\cdot5=2\,000$ lần truyền, $40+400\cdot3=1\,240$ lần định vị, $200+4\,960=5\,160$ ms;
- $M=21$: $D=\lceil400/21\rceil=20\le K=20$, nên $p=1$: $1\,200$ lần truyền, $40+400=440$ lần định vị, $120+1\,760=1\,880$ ms.

Tăng bộ nhớ thêm một khối bỏ được một lượt trộn, vì $b_r\le M(M-1)$ đúng với $M=21$ và sai với $M=20$ (Nhận xét 13.11).

**Giới hạn.** PostgreSQL tạo đoạn bằng sắp xếp trong bộ nhớ và đọc trước nhiều khối cho mỗi đoạn khi trộn (Nhận xét 13.17); mô hình cho số lượt, không cho thời gian đo được.
:::

::: application Tình huống 13.2 (Kết nối băm với một môn học có rất nhiều lượt đăng ký)
**Bài toán.** Bảng đăng ký học ($b_s=400$) làm quan hệ dựng trong một kết nối băm theo `course_id` với một quan hệ dò lớn hơn; $M=25$, $n_h=\lceil400/25\rceil=16$ phân hoạch, mỗi phân hoạch dự kiến 25 khối. Giả sử một môn bắt buộc chung cho mọi khóa có $3\,000$ trong $10\,000$ lượt đăng ký.

**Mô hình và giả thiết.** Mệnh đề 13.32 giả sử băm đều, nên mỗi $s_i$ vừa bộ nhớ. Mọi bản ghi của môn đó có cùng `course_id`, nên cùng $h(\texttt{course\_id})$: phân hoạch chứa chúng có ít nhất $3\,000/25=120$ khối, gấp gần 5 lần $M$. Giả thiết băm đều **bị vi phạm**.

**Áp dụng và chi phí.** Thêm phân hoạch không tách được các bản ghi cùng giá trị (Nhận xét 13.33), nên phân hoạch đó được kết nối theo khối. Giả sử phân hoạch tương ứng của quan hệ dò có 50 khối và làm quan hệ ngoài: $\lceil50/23\rceil=3$ nhóm, $3\cdot120+50=410$ lần truyền, 6 lần định vị, so với $170$ lần truyền nếu phân hoạch dựng vừa bộ nhớ.

**Giới hạn.** Khi nhiều giá trị lệch, mỗi phân hoạch lệch cần một kết nối theo khối riêng. PostgreSQL ngừng chia thêm đợt khi một đợt gồm toàn bản ghi cùng giá trị băm, vì chia tiếp không làm đợt đó nhỏ đi (mã nguồn PostgreSQL, `nodeHash.c`).
:::

::: application Tình huống 13.3 (Lấy các lượt đăng ký của vài sinh viên)
**Bài toán.** Một truy vấn chọn các sinh viên của một khoa rồi kết nối với bảng đăng ký học theo `ID`. Sau phép chọn còn $n'$ bản ghi sinh viên, đã nằm trong bộ nhớ; bảng đăng ký học có B+-Tree không phân cụm trên `ID`, $h_i=4$, các nút trong nằm trong bộ đệm.

**Mô hình và giả thiết.** Kết nối dùng chỉ mục tốn trung bình $n'\cdot12{,}3$ ms (Ví dụ 13.12; phần đọc quan hệ ngoài bằng 0 vì nó đã trong bộ nhớ). $n'$ bản ghi vừa bộ nhớ, nên kết nối theo khối hay kết nối băm chỉ đọc bảng đăng ký học một lần: $400\cdot0{,}1+4=44$ ms.

**Áp dụng và chi phí.** Kết nối dùng chỉ mục rẻ hơn khi $n'\cdot12{,}3\le44$, tức $n'\le3$: $n'=3$ tốn $36{,}9$ ms, $n'=4$ tốn $49{,}2$ ms. Khi bộ đệm rỗng ($c_s=24{,}6$ ms), mốc là $n'\le1$: $n'=2$ tốn $49{,}2$ ms.

**Giới hạn.** Bộ tối ưu truy vấn chỉ ước lượng được $n'$ trước khi chạy; khi $n'$ thật lớn hơn ước lượng, kết nối dùng chỉ mục chậm dần theo $n'$ (Nhận xét 13.37).
:::

<!-- note-topic-id: lec-13-topic-22 -->
## Tóm tắt chương

- Sắp xếp–trộn ngoài bộ nhớ trộn $\lceil b_r/M\rceil$ đoạn qua $p=\lceil\log_{M-1}(b_r/M)\rceil$ lượt, tốn $b_r(2p+1)$ lần truyền và $2\lceil b_r/M\rceil+b_r(2p-1)$ lần định vị (Định lý 13.10).
- Với $b_b$ khối đệm cho mỗi đoạn và độ dài đoạn chia hết cho $b_b$, mỗi lượt trộn tốn $2\lceil b_r/b_b\rceil$ lần định vị nhưng số đường còn $\lfloor M/b_b\rfloor-1$ (Mệnh đề 13.13).
- Chọn thay thế cho các đoạn đã sắp, mọi đoạn trừ đoạn cuối dài ít nhất $M$ khối (Mệnh đề 13.15); với đầu vào ngẫu nhiên và số đoạn lớn, đoạn dài trung bình $2M$ khối (Nhận xét 13.16).
- Kết nối vòng lặp lồng theo khối đúng với mọi $\theta$, tốn $\lceil b_r/(M-2)\rceil\,b_s+b_r$ lần truyền và $2\lceil b_r/(M-2)\rceil$ lần định vị (Mệnh đề 13.21, 13.22); khi $b_r\le b_s$ và $b_r\le M-2$ hoặc $M-2$ chia hết $b_r$, quan hệ ít khối hơn nên làm quan hệ ngoài (Hệ quả 13.23).
- Với kết nối bằng, chỉ cần ghép các bản ghi có cùng giá trị của một hàm $g$ bất kỳ của $A$ (Mệnh đề 13.19).
- Kết nối dùng chỉ mục đúng với mọi $\theta$ mà chỉ mục trả lời được như một phép chọn, kể cả phép so khoảng trên B+-Tree, và tốn $b_r(t_T+t_S)+n_r\,c_s$ (Mệnh đề 13.26). Kết nối trộn tốn $b_r+b_s$ lần truyền trên hai quan hệ đã sắp khi mỗi nhóm $G_s$ vừa bộ nhớ (Mệnh đề 13.28).
- Kết nối băm tốn nhiều nhất $3(b_r+b_s)+4n_h$ lần truyền khi $M$ cỡ $\sqrt{b_s\,b_b}$ trở lên (Mệnh đề 13.32); kết nối băm lai bớt $2(b_{r_0}+b_{s_0})$ (Mệnh đề 13.35).
- Thuật toán kết nối được chọn theo kích thước, bộ nhớ và chỉ mục: kết nối theo khối khi quan hệ nhỏ hơn vừa vài nhóm $M-2$ khối, kết nối dùng chỉ mục khi quan hệ ngoài chỉ còn vài bản ghi, kết nối băm cho kết nối bằng trên hai quan hệ lớn chưa sắp (Bảng 1, Bảng 2, Ví dụ 13.18).

**Câu hỏi ôn cuối chương.**

1. Bảng đăng ký học được sắp với $M=10$. Tính số đoạn, số lượt, số lần truyền, số lần định vị và thời gian theo Định lý 13.10.
2. Hai quan hệ $r$, $s$ đều 1 000 khối, $M=12$, điều kiện kết nối là $r.A<s.B$. Chọn thuật toán kết nối và tính số lần truyền.
3. Với cùng hai quan hệ nhưng điều kiện $r.A=s.A$ và $M=40$, so số lần truyền của kết nối theo khối và kết nối băm (bỏ qua khối chưa đầy).

::: solution Lời giải câu hỏi ôn cuối chương
1. $D=\lceil400/10\rceil=40$ đoạn; $K=9$; $p=\lceil\log_940\rceil=2$ vì $9<40\le81$. Số lần truyền $400\cdot5=2\,000$; số lần định vị $2\cdot40+400\cdot3=1\,280$; thời gian $200+5\,120=5\,320$ ms.
2. Điều kiện không là phép so bằng và không có chỉ mục trên $s.B$, nên chỉ có vòng lặp lồng và kết nối theo khối; chọn kết nối theo khối. $\ell=\lceil1\,000/10\rceil=100$ nhóm: $100\cdot1\,000+1\,000=101\,000$ lần truyền, 200 lần định vị.
3. Theo khối: $\ell=\lceil1\,000/38\rceil=27$, $27\cdot1\,000+1\,000=28\,000$ lần truyền. Băm: $n_h=\lceil1\,000/40\rceil=25$, $25+1\le40$ nên không cần phân hoạch đệ quy; $3\cdot2\,000=6\,000$ lần truyền, ít hơn khoảng $4{,}7$ lần.
:::

<!-- note-topic-id: lec-13-topic-23 -->
## Bài tập củng cố

Các bài tập củng cố của chương nằm trong [tệp bài tập Bài 13](material-viewer.html?doc=materials/lec-13/exercises.md&deck=lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html), cùng gợi ý và lời giải.

<!-- note-topic-id: lec-13-topic-24 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

- Silberschatz, A., Korth, H. F. và Sudarshan, S. (2019). *Database System Concepts*, ấn bản 7, McGraw-Hill.
  - §15.1–15.2, tr. 689–694 (xử lý truy vấn, mô hình chi phí, bộ nhớ của phép toán): Mục 1.
  - §15.4, tr. 701–704 (sắp xếp–trộn ngoài bộ nhớ, khối đệm $b_b$; Hình 15.4): Mục 2, 3.
  - §15.5.1–15.5.3, tr. 704–708 (vòng lặp lồng, theo khối, dùng chỉ mục): Mục 1, 4, 5.1.
  - §15.5.4–15.5.6, tr. 708–718 (kết nối trộn, kết nối trộn lai, kết nối băm, phân hoạch đệ quy, tràn, kết nối băm lai, điều kiện phức hợp; Hình 15.8): Mục 1, 4, 5, 6, Đọc thêm.
  - §15.6, tr. 719–723 (loại trùng, gom nhóm bằng sắp xếp hoặc băm): Mục 1.
  - §14.4.4, tr. 653–654 (nạp hàng loạt B+-Tree): Mục 1.
  - Bài 15.3 của sách: Bài tập 13.1; bài 15.1: Bài tập 13.2, 13.3; bài 15.5: Bài tập 13.4.
- Knuth, D. E. (1998). *The Art of Computer Programming, Vol. 3: Sorting and Searching*, ấn bản 2, Addison-Wesley. §5.4.1 (chọn thay thế, độ dài đoạn trung bình $2M$): Nhận xét 13.16.
- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, http://www.mmds.org. §2.2, tr. 25; §2.3.7, tr. 37 (sắp theo khóa và kết nối trong MapReduce): Mục 1.
- Yu, X. (2021). CS 764, Lecture 2: Join, University of Wisconsin–Madison, trang chiếu 16–23, 51 (chọn thay thế, trộn thẳng vào kết nối, bộ lọc bit): Mục 3, 5, Đọc thêm.
- Tài liệu chính thức của các hệ thống (đọc ngày 2026-12-22):
  - PostgreSQL 19: [§19.4.1 "Memory"](https://www.postgresql.org/docs/19/runtime-config-resource.html); [§14.1.2 "EXPLAIN ANALYZE"](https://www.postgresql.org/docs/19/using-explain.html); [§51.5.1 "Generating Possible Plans"](https://www.postgresql.org/docs/19/planner-optimizer.html); [PostgreSQL 9.6, §19.4.1](https://www.postgresql.org/docs/9.6/runtime-config-resource.html); [ghi chú phát hành PostgreSQL 11](https://www.postgresql.org/docs/release/11.0/); mã nguồn [`tuplesort.c`](https://doxygen.postgresql.org/tuplesort_8c_source.html), [`nodeHash.c`](https://doxygen.postgresql.org/nodeHash_8c_source.html) và [`nodeHashjoin.c`](https://doxygen.postgresql.org/nodeHashjoin_8c_source.html).
  - MySQL 8.0: [§10.2.1.7 "Nested-Loop Join Algorithms"](https://dev.mysql.com/doc/refman/8.0/en/nested-loop-joins.html); ["Hash Join Optimization"](https://dev.mysql.com/doc/refman/8.0/en/hash-joins.html).
  - SQL Server: ["Joins"](https://learn.microsoft.com/en-us/sql/relational-databases/performance/joins).
  - Apache Spark SQL 4.3.0: ["Performance Tuning"](https://spark.apache.org/docs/4.3.0/sql-performance-tuning.html).
  - Apache Hadoop: ["MapReduce Tutorial"](https://hadoop.apache.org/docs/current/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html).
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. và Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press. Chương 2 (bất biến vòng lặp), Chương 6 (cấu trúc heap).

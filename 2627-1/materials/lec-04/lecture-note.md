# Bài 04 — PageRank theo chủ đề, liên kết rác và HITS

PageRank của Bài 03 cho mỗi trang một điểm duy nhất, dùng chung cho mọi người dùng và mọi truy vấn. Một điểm như vậy không phân biệt người tìm về thể thao với người tìm về động vật, không chống được người dựng hàng nghìn trang chỉ để trỏ về một trang của mình, và không tách trang liệt kê nhiều nguồn tốt khỏi chính các nguồn đó. Câu hỏi trung tâm của chương: ngoài một điểm PageRank chung, liên kết giữa các trang còn cho những điểm xếp hạng nào? Chúng ta trả lời bằng năm đối tượng:

- bước dịch chuyển về một tập trang thuộc chủ đề thay cho về mọi trang;
- phép ghép các véc-tơ điểm theo chủ đề đã tính trước khi trả lời một truy vấn;
- cụm trang dựng để thổi phồng điểm của một trang đích, và điểm tin cậy lan ra từ các trang đã được người kiểm xác nhận;
- phép so điểm tin cậy với PageRank của chính trang, để tìm trang có điểm chủ yếu đến từ liên kết rác;
- hai điểm cho mỗi trang, điểm này tính từ điểm kia.

[Bộ trang chiếu Bài 04](lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html) trình bày cùng chủ đề; [tệp bài tập Bài 04](material-viewer.html?doc=materials/lec-04/exercises.md&deck=lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Tính PageRank theo một tập chủ đề (Mục 2).
2. Ghép véc-tơ chủ đề cho một truy vấn (Mục 3).
3. Tính điểm trang đích của cụm thao túng (Mục 4).
4. Tính TrustRank và khối lượng rác (Mục 4, 5).
5. Chạy tay hai vòng HITS (Mục 6).
6. Chọn phương pháp theo đầu ra cần có (Tóm tắt chương).

## Kiến thức tiên quyết

Số hiệu `01.k`, `03.k` chỉ ghi chú Bài 01, Bài 03.

- **Đồ thị web và ma trận liên kết** (Định nghĩa 03.1, 03.3, Mệnh đề 03.4). Trang $j$ có bậc ra $d_j$ chia đều điểm cho các trang nó trỏ tới; $(M_0)_{ij}=1/d_j$ khi $j\to i$, và một vòng chia điểm là $r'=M_0r$. Đồ thị bốn trang của Ví dụ 03.1 có các liên kết $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm A$; $\mathrm D\to\mathrm B,\mathrm C$.
- **Nút cụt và bẫy liên kết** (Định nghĩa 03.5). Nút cụt là trang không có liên kết ra; bẫy liên kết là tập trang không có liên kết ra khỏi tập.
- **Phép lặp lũy thừa** (Thuật toán 03.6, Mệnh đề 03.9). LẶP-LŨY-THỪA lặp MỘT-VÒNG, đo ĐỘ-THAY-ĐỔI $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$ và dừng khi $\Delta_t\le\tau$ hay sau $K$ vòng; MỘT-VÒNG trả $M_0r$.
- **Bù nút cụt** (Định nghĩa 03.10). $\delta(r)=\sum_{j:\,d_j=0}r_j$ là tổng điểm trên các nút cụt; ma trận $\bar M=M_0+u\,\mathbf 1_{\mathcal D}^{\mathsf T}$ chia đều điểm của nút cụt cho $n$ trang, có mọi cột tổng 1, và $\bar Mr=M_0r+\delta(r)\,u$.
- **PageRank** (Định nghĩa 03.11, Thuật toán 03.12, Mệnh đề 03.13). Với $0<\beta<1$, ánh xạ $F(r)=\beta\bar Mr+(1-\beta)u$ biến phân phối thành phân phối. PAGERANK lặp MỘT-VÒNG-DỊCH-CHUYỂN; hàm này gọi TỔNG-NÚT-CỤT để có $\delta$, cộng cho mọi trang cùng một phần chung $\big((1-\beta)+\beta\delta\big)/n$, và mỗi vòng tốn $4n+\ell$ phép toán, với $\ell$ là số liên kết.
- **Định lý co** (Bổ đề 03.14, Định lý 03.15, Hệ quả 03.16). Ma trận không âm có mọi cột tổng không quá 1 không làm tăng chuẩn $\ell_1$; $F$ co với hệ số $\beta$, có đúng một điểm cố định $r^*$, và $\lVert r^{t+1}-r^*\rVert_1\le\beta\Delta_t/(1-\beta)$.
- **Thao túng số liên kết vào** (đoạn sau Ví dụ 03.2). Người bán áo dựng một *cụm thao túng* một triệu trang, mỗi trang trỏ vào trang bán áo, và cách đếm liên kết vào bị đánh bại.
- **Một vòng bằng MapReduce** (Thuật toán 03.21). Một vòng PageRank trên đồ thị lớn là một công việc MapReduce.
- **Mô hình chi phí và bất biến vòng lặp** (Định nghĩa 01.13, Mệnh đề 01.12). Khối lượng tính và bộ nhớ đếm riêng; một tính chất đúng trước vòng lặp, được mỗi lần lặp giữ, cho kết luận khi vòng lặp dừng.
- **Ma trận đối xứng** (Đại số tuyến tính). Ma trận thực đối xứng có các trị riêng thực và một cơ sở trực chuẩn gồm các véc-tơ riêng; mọi véc-tơ khai triển được theo cơ sở đó.

**Câu hỏi ôn nhanh.**

1. Trên đồ thị bốn trang với $\beta=4/5$, một vòng của Thuật toán 03.12 từ $u$ cho điểm của A bằng bao nhiêu?
2. Trong hiệu $F(x)-F(y)$ của Định lý 03.15, số hạng nào triệt tiêu?
3. Tìm các trị riêng và véc-tơ riêng của $\begin{pmatrix}2&1\\1&2\end{pmatrix}$.

::: solution Lời giải câu hỏi ôn nhanh
1. $M_0u$ có thành phần A bằng $\tfrac12\cdot\tfrac14+\tfrac14=\tfrac38$, $\delta=0$, phần chung bằng $1/20$, nên A có $\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac7{20}$ (Ví dụ 03.9).
2. Số hạng $(1-\beta)u$: nó không phụ thuộc $r$, nên $F(x)-F(y)=\beta\bar M(x-y)$.
3. Trị riêng 3 với véc-tơ riêng $(1,1)$ và trị riêng 1 với véc-tơ riêng $(1,-1)$; hai véc-tơ vuông góc.
:::

## Bảng ký hiệu

Mỗi ký hiệu trong bảng giữ một nghĩa trong cả chương; $i$, $j$ chỉ trang, $q$ chỉ chủ đề, $t$ chỉ vòng lặp. **Quy ước:** $\ell$ là số liên kết (Bài 03 viết $m$), $m$ là số trang hỗ trợ, $k$ là số chủ đề tính trước.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $G=(V,E)$; $n$; $\ell$ | đồ thị web; số trang; số liên kết | $n,\ell$ nguyên dương |
| $M_0$; $\bar M$; $u$; $\delta(r)$ | như Bài 03: ma trận liên kết; ma trận bù nút cụt; phân phối đều; tổng điểm trên các nút cụt | |
| $\beta$; $S$; $v$ | hệ số đi theo liên kết; tập chủ đề; phân phối dịch chuyển | $0<\beta<1$; $v$ phân phối trên $V$ |
| $r$; $F_v$; $r^*_v$ | véc-tơ điểm; ánh xạ một vòng dịch chuyển theo $v$; PageRank theo chủ đề | $r^*_v$ phân phối |
| $\Delta_t$; $\tau$; $K$ | độ thay đổi sau vòng $t$; ngưỡng dừng; số vòng tối đa | $\tau>0$; $K\ge1$ |
| $k$; $w$; $C$; $c$ | số chủ đề tính trước; trọng số chủ đề của truy vấn; tập trang ứng viên; số trang ứng viên | $w$ phân phối trên $k$ chủ đề |
| $g$ | điểm ghép của truy vấn | |
| $x$; $y$; $p$; $m$; $b$ | đóng góp từ ngoài vào trang đích; điểm trang đích; điểm một trang hỗ trợ; số trang hỗ trợ; $(1-\beta)/n$ | |
| $T$; $v_T$; $\rho$ | tập tin cậy; phân phối đều trên $T$; TrustRank | $\rho$ phân phối |
| $r^*$; $s$ | PageRank của Bài 03 (dịch chuyển đều); khối lượng rác $s_i=1-\rho_i/r^*_i$ | $s_i\le1$ |
| $L$; $a$; $h$; $N$ | ma trận kề; điểm uy tín; điểm trung tâm; chuẩn hóa theo giá trị lớn nhất | $L_{ij}\in\{0,1\}$ |
| $\lambda_1$, $\lambda_2$; $\psi_1$ | hai trị riêng lớn nhất của $LL^{\mathsf T}$; véc-tơ riêng ứng với $\lambda_1$ | $\lambda_1\ge\lambda_2\ge0$ |

<!-- note-topic-id: lec-04-topic-01 -->
## 1. Ba bài toán xếp hạng liên kết

Theo Định lý 03.15(b), với mỗi đồ thị web và mỗi $\beta$, PageRank $r^*$ là điểm cố định duy nhất của $F$; trên đồ thị bốn trang với $\beta=4/5$, $r^*=(9/28,19/84,19/84,19/84)$ (Ví dụ 03.11). Một véc-tơ chung ấy không xử lý được ba trường hợp sau:

- một người dùng quan tâm tới B, D cần B, D đứng trước C, nhưng một véc-tơ riêng cho mỗi người trong $10^9$ người dùng chiếm $8\cdot10^{18}$ byte;
- ba trang sở hữu, gắn vào đồ thị bốn trang qua một bình luận trên trang C, đưa trang đích của chúng lên đầu PageRank, gấp 3 lần A;
- trang danh mục môn học cần điểm cho vai trò dẫn đường, trang môn học cần điểm cho nội dung, và một số PageRank không tách được hai vai trò.

Chúng ta dựng cho mỗi trường hợp một bài toán và một thuật toán chính dùng lại phép lặp của Bài 03; hai bài toán đầu có thêm một cải tiến.

![Sơ đồ cấu trúc chương: từ PageRank chung của Bài 03, ba cột bài toán, thuật toán chính, cải tiến. Cột trái: Mục 1.1, Mục 2, Mục 3. Cột giữa: Mục 1.2, Mục 4, Mục 5. Cột phải: Mục 1.3, Mục 6. Mũi tên "dùng lại" từ Mục 2 sang Mục 4.](img/lec-04/note-cau-truc-chuong-04.svg)

Mỗi cột đọc từ trên xuống: bài toán, thuật toán chính, rồi cải tiến. Mũi tên ngang chỉ TrustRank là PageRank theo chủ đề với một phân phối dịch chuyển riêng.

<!-- note-topic-id: lec-04-topic-02 -->
### 1.1 Xếp hạng theo chủ đề

Truy vấn "jaguar" có thể nói về con báo đốm, một hãng ô tô hay một phiên bản hệ điều hành Mac. Nếu máy tìm kiếm biết người dùng quan tâm tới ô tô, nó nên đưa các trang về ô tô lên trước. PageRank của Bài 03 không làm được điều đó, vì điểm $r^*$ chỉ phụ thuộc đồ thị.

**Bài toán xếp hạng theo chủ đề.**

- Đầu vào: đồ thị web $G$ với $n$ trang và $\ell$ liên kết; hệ số $0<\beta<1$; một tập chủ đề $S\subseteq V$ khác rỗng gồm các trang đã biết thuộc chủ đề, hay tổng quát hơn một phân phối $v$ trên $V$.
- Đầu ra: một phân phối điểm trên $V$ đặt cao các trang của $S$ và các trang gần $S$ theo liên kết, cùng thứ tự các trang theo điểm giảm dần.
- Giới hạn tài nguyên: mỗi véc-tơ điểm chiếm $8n$ byte và cần một lần chạy phép lặp trên cả đồ thị.

::: example Ví dụ 04.1 (Một véc-tơ điểm cho mỗi người dùng)
**Dữ kiện.** Một người dùng quan tâm tới chủ đề gồm hai trang B, D của đồ thị bốn trang (Ví dụ 03.1); $\beta=4/5$.

**PageRank chung.** $r^*=(9/28,19/84,19/84,19/84)\approx(0{,}321;\,0{,}226;\,0{,}226;\,0{,}226)$ (Ví dụ 03.11): A đứng đầu, B, C, D đồng hạng.

**Quy mô.** Giả sử Web có $n=10^9$ trang và $10^9$ người dùng. Với 8 byte cho mỗi điểm, một véc-tơ cho mỗi người dùng chiếm
$$
10^9\cdot8\cdot10^9=8\cdot10^{18}\ \text{byte}.
$$
:::

Trong Bài 03, với xác suất $1-\beta$ người lướt dịch chuyển (teleport) tới một trang chọn đều trong $n$ trang. Để điểm nghiêng về chủ đề, ta chỉ đổi nơi đến của bước dịch chuyển: người lướt dịch chuyển tới một trang chọn đều trong $S$. Các trang của $S$ nhận phần dịch chuyển, và các trang mà $S$ trỏ tới nhận phần điểm đi theo liên kết từ $S$.

![Hai nhánh di chuyển từ trang hiện tại. Nhánh liền, xác suất β: đi tới đích của một cạnh ra. Nhánh nét đứt, xác suất 1 − β: dịch chuyển tới tập S.](img/lec-04/hai-nhanh-di-chuyen.svg)

::: definition Định nghĩa 04.1 (Phân phối dịch chuyển và PageRank theo chủ đề)
Cho đồ thị web $G$ với ma trận liên kết $M_0$, ma trận bù nút cụt $\bar M$ và hằng số $0<\beta<1$.

**Phân phối dịch chuyển.** Một **phân phối dịch chuyển** là một phân phối $v$ trên $V$. Với tập chủ đề $S\ne\varnothing$, còn gọi là tập dịch chuyển (teleport set), $v_S$ là phân phối đều trên $S$: $(v_S)_i=1/\lvert S\rvert$ khi $i\in S$ và bằng 0 khi không.

**Ánh xạ một vòng.** Ánh xạ một vòng dịch chuyển theo $v$ là
$$
F_v(r)=\beta\bar Mr+(1-\beta)v,\qquad F_v(r)_i=\beta\sum_{j:\,j\to i}\frac{r_j}{d_j}+\frac{\beta\,\delta(r)}n+(1-\beta)v_i .
$$

**PageRank theo chủ đề.** PageRank theo chủ đề (topic-sensitive PageRank) của $G$ với $v$ là phân phối $r^*_v$ thỏa $r^*_v=F_v(r^*_v)$. Khi $v$ không nhất thiết đều trên một tập, $r^*_v$ còn gọi là *PageRank cá nhân hóa* (personalized PageRank).
:::

Dạng thứ hai của $F_v$ có ba số hạng:

- $\beta\sum_{j\to i}r_j/d_j$: nhánh đi theo liên kết, như Bài 03;
- $\beta\delta(r)/n$: phần bù, điểm của nút cụt chia đều cho $n$ trang, như Bài 03;
- $(1-\beta)v_i$: phần dịch chuyển, chỉ tới các trang có $v_i>0$.

Khi $v=u$, $F_u$ là ánh xạ $F$ của Định nghĩa 03.11, viết dưới dạng của Mệnh đề 03.13(a), và $r^*_u$ là PageRank của Bài 03. Phần điểm của nút cụt vẫn chia đều cho $n$ trang theo quy tắc của Bài 03. $M_0$, tập nút cụt và $\beta$ dùng chung cho mọi chủ đề: đổi chủ đề chỉ đổi số hạng thứ ba, nên đồ thị được lưu một lần.

![Đồ thị bốn trang; B và D có viền đôi, nhãn S, thuộc tập chủ đề.](img/lec-04/hinh-5-15.svg)

Với $S=\{\mathrm B,\mathrm D\}$ trên đồ thị bốn trang, $v=(0,1/2,0,1/2)$ và không có nút cụt. Véc-tơ
$$
r^*_v=\Big(\frac9{35},\frac{59}{210},\frac{19}{105},\frac{59}{210}\Big)\approx(0{,}257;\,0{,}281;\,0{,}181;\,0{,}281)
$$
thỏa $r=F_v(r)$:

- hàng A nhận từ B và C: $\tfrac45\big(\tfrac12\cdot\tfrac{59}{210}+\tfrac{19}{105}\big)=\tfrac45\cdot\tfrac{135}{420}=\tfrac9{35}$, và $v_{\mathrm A}=0$;
- hàng B nhận từ A và D, cộng phần dịch chuyển $\tfrac15\cdot\tfrac12$: $\tfrac45\big(\tfrac13\cdot\tfrac9{35}+\tfrac12\cdot\tfrac{59}{210}\big)+\tfrac1{10}=\tfrac45\cdot\tfrac{19}{84}+\tfrac1{10}=\tfrac{19}{105}+\tfrac1{10}=\tfrac{59}{210}$.

B và D lên đầu, đúng thứ tự người dùng của Ví dụ 04.1 cần. A vẫn có điểm $0{,}257$ dù không thuộc $S$, vì B trỏ tới A.

**Ứng dụng.**

- Hàm `pagerank` của thư viện NetworkX nhận tham số `personalization`, một từ điển nút → trọng số, mặc định là phân phối đều (tài liệu NetworkX, `networkx.pagerank`).
- Dịch vụ gợi ý tài khoản nên theo dõi WTF (Who to Follow) của Twitter tính "vòng tin cậy" của một người dùng bằng một phép đi bộ ngẫu nhiên lấy người đó làm tâm, có xác suất quay về điểm xuất phát, tương tự PageRank cá nhân hóa (Gupta và cộng sự 2013, §5.1).
- Hệ gợi ý Pixie của Pinterest chạy nhiều phép đi bộ ngẫu nhiên ngắn có khởi động lại từ các ghim (pin, ảnh người dùng lưu lại) của truy vấn và đếm số lần ghé mỗi ghim (Eksombatchai và cộng sự 2018, §3.1).

<!-- note-topic-id: lec-04-topic-03 -->
### 1.2 Liên kết rác và cụm thao túng

Một triệu trang dựng ra, mỗi trang trỏ vào trang bán áo, đánh bại cách đếm liên kết vào (đoạn sau Ví dụ 03.2). PageRank cân mỗi liên kết theo điểm của trang nguồn, nhưng người dựng trang vẫn nâng được PageRank của một trang. *Liên kết rác* (link spam) là liên kết được tạo ra chủ yếu để tăng thứ hạng của một trang. Theo quyền của người dựng liên kết rác, các trang của Web chia thành ba vùng:

- trang không tác động được: phần lớn Web;
- trang tác động được: blog, diễn đàn và các trang khác cho phép người dùng đăng bình luận chứa liên kết;
- trang sở hữu: các trang người đó dựng và điều khiển hoàn toàn.

![Ba vùng trang: không tác động được, tác động được, sở hữu. Mũi tên từ vùng giữa vào trang đích; trong vùng sở hữu, trang đích trỏ tới m trang hỗ trợ và mỗi trang hỗ trợ trỏ lại.](img/lec-04/hinh-5-16-cum-thao-tung.svg)

**Bài toán phát hiện liên kết rác.**

- Đầu vào: đồ thị web $G$, hệ số $\beta$; một tập nhỏ $T$ các trang mà người kiểm đã xác nhận là tốt.
- Đầu ra: một điểm cho mỗi trang mà các trang sở hữu không nâng được, cùng thứ tự rà soát với trang nghi vấn nhất đứng đầu.
- Giới hạn tài nguyên: người kiểm chỉ xem được ít trang; người dựng liên kết rác thêm được bao nhiêu trang sở hữu cũng được.

::: example Ví dụ 04.2 (Một cụm thao túng gắn vào đồ thị bốn trang)
**Dữ kiện.** Đồ thị bốn trang, thêm ba trang Y, $\mathrm P_1$, $\mathrm P_2$ và các liên kết $\mathrm C\to\mathrm Y$ (một bình luận trên trang C), $\mathrm Y\to\mathrm P_1$, $\mathrm Y\to\mathrm P_2$, $\mathrm P_1\to\mathrm Y$, $\mathrm P_2\to\mathrm Y$; $n=7$, $\beta=4/5$. C giờ có bậc ra 2. Ta gọi đồ thị này là đồ thị bảy trang.

**PageRank.** Theo thứ tự A, B, C, D, Y, $\mathrm P_1$, $\mathrm P_2$, điểm cố định của Thuật toán 03.12 là
$$
\begin{aligned}
r^*&=\Big(\frac3{29},\frac{19}{203},\frac{19}{203},\frac{19}{203},\frac9{29},\frac{31}{203},\frac{31}{203}\Big)\\
&\approx(0{,}103;\,0{,}094;\,0{,}094;\,0{,}094;\,0{,}310;\,0{,}153;\,0{,}153).
\end{aligned}
$$

**Kết quả.** Y đứng đầu, gấp 3 lần A, dù Y chỉ nhận một liên kết từ bốn trang ban đầu. Trước khi có cụm, A có $9/28\approx0{,}321$.

**Kiểm tra lại.** Tổng là $\tfrac{21+3\cdot19+63+2\cdot31}{203}=1$. Hàng Y: $\tfrac45\big(\tfrac12\cdot\tfrac{19}{203}+2\cdot\tfrac{31}{203}\big)+\tfrac1{35}=\tfrac45\cdot\tfrac{143}{406}+\tfrac1{35}=\tfrac{572+58}{2030}=\tfrac9{29}$.
:::

![Đồ thị bảy trang: đồ thị bốn trang thêm cạnh C → Y màu cam vào cụm Y, P1, P2; nhãn PageRank: A 3/29, B, C, D 19/203, Y 9/29, P1, P2 31/203.](img/lec-04/note-g4-cum-thao-tung.svg)

::: definition Định nghĩa 04.2 (Cụm thao túng)
**Cụm thao túng.** Một *cụm thao túng* (spam farm) là một tập trang sở hữu dựng ra để tăng PageRank của một trang trong tập, gọi là *trang đích* (target page); các trang còn lại của tập là *trang hỗ trợ* (supporting page). Liên kết từ ngoài vào cụm đến từ các trang tác động được.

**Dạng đơn giản.** Một cụm thao túng trong đồ thị web $G$ có *dạng đơn giản* khi nó có $m\ge1$ trang hỗ trợ và thỏa ba điều kiện:

- trang đích trỏ tới mọi trang hỗ trợ và không trỏ tới trang nào khác, nên bậc ra của nó là $m$;
- mỗi trang hỗ trợ chỉ trỏ tới trang đích;
- mỗi trang hỗ trợ chỉ nhận liên kết từ trang đích; mọi liên kết từ ngoài cụm vào cụm kết thúc ở trang đích.
:::

Đồ thị bảy trang có một cụm dạng đơn giản với trang đích Y và $m=2$ trang hỗ trợ $\mathrm P_1$, $\mathrm P_2$; liên kết duy nhất từ ngoài vào cụm là $\mathrm C\to\mathrm Y$, từ trang tác động được C. Một triệu trang trỏ vào trang bán áo của Bài 03 cũng là một cụm thao túng, nhưng không ở dạng đơn giản, vì trang đích không trỏ lại.

**Ứng dụng.**

- Chính sách chống nội dung rác (spam policies) của Google Search định nghĩa liên kết rác là việc tạo liên kết tới hay từ một website chủ yếu để thao túng thứ hạng tìm kiếm, như mua bán liên kết hay bình luận chứa liên kết tối ưu hóa, và đề nghị gắn giá trị `ugc` cho liên kết trong nội dung người dùng tạo, tức trên các trang tác động được (Google Search Central, "Spam policies" và "Qualify your outbound links").
- Một điểm lan từ tập trang tốt do người kiểm chọn, gọi là TrustRank, được đánh giá trên toàn bộ chỉ mục của máy tìm kiếm AltaVista tháng 8/2003, gộp thành khoảng 31 triệu website (Gyöngyi và cộng sự 2004, §6.1).
- Phép so điểm đó với PageRank của chính trang, gọi là khối lượng rác, được đánh giá trên đồ thị máy chủ web (host) của chỉ mục Yahoo! năm 2004, khoảng 73,3 triệu máy chủ (Gyöngyi và cộng sự 2006, §4.1).

<!-- note-topic-id: lec-04-topic-04 -->
### 1.3 Hai vai trò của một trang

Trang danh mục môn học của một khoa trỏ tới trang của từng môn. Trang danh mục có ít thông tin riêng nhưng dẫn tới nhiều trang tốt; trang môn học có nội dung và được nhiều trang danh mục trỏ tới. Thuật toán *tìm kiếm chủ đề dựa trên siêu liên kết* (hyperlink-induced topic search, HITS) gán cho mỗi trang hai điểm: *điểm uy tín* (authority) đo giá trị của nội dung trang, *điểm trung tâm* (hub) đo giá trị của các liên kết trang trỏ ra.

Một trang có điểm uy tín cao khi nhiều trang trung tâm tốt trỏ tới nó; một trang có điểm trung tâm cao khi nó trỏ tới nhiều trang uy tín tốt. PageRank gộp hai vai trò này vào một số.

![Trang danh mục học phần bên trái, nhãn trang trung tâm, có các mũi tên tới các trang học phần bên phải, nhãn trang uy tín.](img/lec-04/cap-vai-tro-hits.svg)

**Bài toán xếp hạng theo hai vai trò.**

- Đầu vào: đồ thị $G$ với $n$ trang và $\ell$ liên kết; trong thiết kế ban đầu của HITS, $G$ là đồ thị con gồm các trang liên quan tới một truy vấn.
- Đầu ra: hai véc-tơ không âm, điểm uy tín $a$ và điểm trung tâm $h$, sao cho $a_j$ tỷ lệ với tổng điểm trung tâm của các trang trỏ tới $j$ và $h_i$ tỷ lệ với tổng điểm uy tín của các trang $i$ trỏ tới.
- Giới hạn tài nguyên: mỗi vòng duyệt danh sách liên kết hai lần, một lần theo mỗi chiều; bộ nhớ giữ hai véc-tơ cùng danh sách liên kết.

::: example Ví dụ 04.3 (Hai vai trò trên đồ thị năm trang)
**Dữ kiện.** Đồ thị của MMDS Hình 5.18 (tr.206) có năm trang và tám liên kết: $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm E$; $\mathrm D\to\mathrm B,\mathrm C$. E là nút cụt. Ta gọi nó là đồ thị năm trang.

**Uy tín từ trung tâm đều.** Cho mọi trang điểm trung tâm 1. Điểm uy tín của mỗi trang khi đó là số trang trỏ tới nó, tức số liên kết vào: A, E được 1, còn B, C, D được 2.

**Trung tâm từ uy tín.** Mỗi trang cộng điểm uy tín của các đích của nó: A được $2+2+2=6$, B được $1+2=3$, C được $1$, D được $2+2=4$, E được 0. Véc-tơ là $(6,3,1,4,0)$.

**Kết quả.** A là trang trung tâm tốt nhất: nó trỏ tới ba trang được trỏ tới nhiều. B, C, D là các trang uy tín tốt nhất. E không trỏ tới trang nào nên có điểm trung tâm 0.

**Kiểm tra lại.** Tổng điểm uy tín $1+2+2+2+1=8$ bằng số liên kết, vì mỗi liên kết chuyển điểm trung tâm 1 của nguồn tới đích.
:::

![Đồ thị năm trang: A tới B, C, D; B tới A, D; C tới E; D tới B, C; E không có cạnh ra.](img/lec-04/hinh-5-18.svg)

**Ứng dụng.**

- Hàm `hits` của NetworkX tính hai điểm bằng phép lặp và ghi rằng phép lặp không bảo đảm hội tụ (tài liệu NetworkX, `networkx.hits`).
- Bước thứ hai của dịch vụ WTF dùng thuật toán SALSA (stochastic approach for link-structure analysis), một phép đi bộ ngẫu nhiên cùng họ với PageRank và HITS, trên đồ thị hai phía: bên trái là các tài khoản trong vòng tin cậy của người dùng, bên phải là các tài khoản họ theo dõi; các tài khoản bên phải có điểm cao được gợi ý (Gupta và cộng sự 2013, §5.2).

**Câu hỏi tự kiểm tra.**

1. Trên đồ thị bốn trang với $S=\{\mathrm A\}$ và $\beta=4/5$, viết $v_S$ và tính thành phần A của $F_{v_S}(u)$.
2. Xếp các trang của đồ thị bảy trang vào ba vùng: không tác động được, tác động được, sở hữu. Cụm của đồ thị này có dạng đơn giản không?
3. Trên đồ thị năm trang, từ điểm trung tâm $(6,3,1,4,0)$ của Ví dụ 04.3, tính điểm uy tín chưa chuẩn hóa của vòng tiếp theo.

::: solution Lời giải câu hỏi tự kiểm tra
1. $v_S=(1,0,0,0)$. $(M_0u)_{\mathrm A}=\tfrac12\cdot\tfrac14+\tfrac14=\tfrac38$ và $\delta=0$, nên $F_{v_S}(u)_{\mathrm A}=\tfrac45\cdot\tfrac38+\tfrac15\cdot1=\tfrac12$.
2. A, B, D không tác động được; C tác động được vì có ô bình luận; Y, $\mathrm P_1$, $\mathrm P_2$ là trang sở hữu. Cụm có dạng đơn giản: Y chỉ trỏ tới $\mathrm P_1$, $\mathrm P_2$, mỗi trang hỗ trợ chỉ trỏ về Y và chỉ nhận liên kết từ Y.
3. Mỗi trang cộng điểm trung tâm của các nguồn: A có nguồn B, được 3; B và C có nguồn A, D, được $6+4=10$; D có nguồn A, B, được 9; E có nguồn C, được 1. Kết quả $(3,10,10,9,1)$.
:::

Trên đồ thị vài trang, $r^*_v$ của Mục 1.1 được kiểm bằng cách thế vào $r=F_v(r)$; với $n=10^9$ trang, việc tính $r^*_v$ cần một phép lặp, một chứng minh hội tụ và một cận số vòng.

<!-- note-topic-id: lec-04-topic-05 -->
## 2. Xếp hạng theo chủ đề: PageRank theo chủ đề

Cho đồ thị $G$ với $n$ trang và $\ell$ liên kết, hệ số $\beta$ và phân phối dịch chuyển $v$, cần $r^*_v$ với sai số $\ell_1$ cho trước; trên Web, $n=10^9$, $\ell=10^{10}$, và mỗi véc-tơ điểm chiếm $8\cdot10^9$ byte. Trên đồ thị bốn trang với $S=\{\mathrm B,\mathrm D\}$, kết quả phải là $(9/35,59/210,19/105,59/210)$.

<!-- note-topic-id: lec-04-topic-06 -->
### 2.1 Tính chất của bài toán xếp hạng theo chủ đề

Ánh xạ $F_v$ khác $F$ của Bài 03 chỉ ở số hạng $(1-\beta)v$, không phụ thuộc $r$.

::: proposition Mệnh đề 04.3 (Ánh xạ một vòng giữ phân phối)
**Giả thiết.** $G$, $\beta$, $F_v$ như Định nghĩa 04.1; $v$ là một phân phối.

**Kết luận.** Nếu $r$ là một phân phối thì $F_v(r)$ là một phân phối.
:::

::: proof
Theo đoạn sau Định nghĩa 03.10, $\bar M$ không âm và mọi cột có tổng 1, nên $\bar Mr\ge0$ và $\sum_i(\bar Mr)_i=\sum_jr_j\sum_i\bar M_{ij}=1$. Do đó $F_v(r)\ge0$ và
$$
\sum_iF_v(r)_i=\beta\cdot1+(1-\beta)\sum_iv_i=1 .
$$
$\square$
:::

Theo Mệnh đề 04.3, phép lặp $r^{t+1}=F_v(r^t)$ bắt đầu từ một phân phối cho một dãy phân phối, như phép lặp của Bài 03.

<!-- note-topic-id: lec-04-topic-07 -->
### 2.2 Ý tưởng và mã giả

PageRank theo chủ đề tương tự Thuật toán 03.12 nhưng khác ở hai chỗ. Phần chung $\big((1-\beta)+\beta\delta\big)/n$ của Thuật toán 03.12 tách làm hai: phần bù $\beta\delta/n$ vẫn chia đều, còn phần dịch chuyển $(1-\beta)v_i$ chỉ tới các trang có $v_i>0$. Phép lặp bắt đầu từ $v$ thay cho $u$. Mọi hàm con khác của Bài 03 được gọi lại nguyên văn.

::: algorithm Thuật toán 04.4 (PageRank theo chủ đề: PAGERANK-THEO-CHỦ-ĐỀ, MỘT-VÒNG-THEO-CHỦ-ĐỀ)
**Đầu vào.** Danh sách kề của $G$ như Thuật toán 03.6; hằng số $0<\beta<1$; phân phối dịch chuyển $v$; ngưỡng $\tau>0$; số vòng tối đa $K\ge1$.

**Đầu ra.** Véc-tơ điểm $r$ và số vòng đã chạy.

**Giả thiết.** Như Thuật toán 03.6; $v$ là một phân phối trên $V$.

**Các bước.**

- PAGERANK-THEO-CHỦ-ĐỀ($G$, $\beta$, $v$, $\tau$, $K$):
  1. *khởi tạo:* $r\leftarrow v$;
  2. với $t=0,1,\dots,K-1$:
     - *một vòng:* $r'\leftarrow$ MỘT-VÒNG-THEO-CHỦ-ĐỀ($G$, $r$, $\beta$, $v$);
     - *đo thay đổi:* $\Delta\leftarrow$ ĐỘ-THAY-ĐỔI($r$, $r'$); $r\leftarrow r'$;
     - *dừng:* nếu $\Delta\le\tau$ thì trả $(r,t+1)$;
  3. trả $(r,K)$.
- MỘT-VÒNG-THEO-CHỦ-ĐỀ($G$, $r$, $\beta$, $v$):
  1. *tổng nút cụt:* $\delta\leftarrow$ TỔNG-NÚT-CỤT($G$, $r$);
  2. *chia điểm:* $z\leftarrow$ MỘT-VÒNG($G$, $r$);
  3. *phần bù:* $e\leftarrow\beta\delta/n$;
  4. *dịch chuyển:* $r'_i\leftarrow\beta z_i+e+(1-\beta)v_i$ với mọi trang $i$; trả $r'$.

**Dừng.** Vòng lặp chạy nhiều nhất $K$ lần; thuật toán trả sớm khi $\Delta\le\tau$.

**Chi phí.** Mô hình đếm phép toán trên số thực trong một vòng:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *tổng nút cụt* | $n$ trang | một phép so–cộng | $n$ |
| *chia điểm* (MỘT-VÒNG) | $n$ trang, $\ell$ liên kết | một phép gán; một phép chia–cộng | $n+\ell$ |
| *phần bù* và *dịch chuyển* | $n$ trang | hai phép nhân–cộng | $2n$ |
| *đo thay đổi* | $n$ trang | một phép trừ–cộng | $n$ |

Mỗi vòng tốn $5n+\ell$ phép toán: nhiều hơn $4n+\ell$ của Thuật toán 03.12 đúng $n$ phép, cho phần dịch chuyển $(1-\beta)v_i$ khác nhau giữa các trang; $e$ và $1-\beta$ tính một lần mỗi vòng. Bộ nhớ $16n$ byte cho $r$ và $r'$, cộng $v$ và danh sách kề.
:::

::: example Ví dụ 04.4 (Chạy tay PageRank theo chủ đề trên bốn trang)
**Dữ kiện.** Tập chủ đề $S=\{\mathrm B,\mathrm D\}$ của Ví dụ 04.1, $v=(0,1/2,0,1/2)$, $\beta=4/5$, $\tau=0{,}1$, $K=10$. Không có nút cụt, nên *tổng nút cụt* luôn cho $\delta=0$ và *phần bù* cho $e=0$.

**Khởi tạo.** $r^0=v=(0,1/2,0,1/2)$.

**Vòng 1.** *Chia điểm:* A nhận từ B; B nhận từ A, D; C nhận từ A, D; D nhận từ A, B:
$$
\begin{aligned}
z_{\mathrm A}&=\tfrac12\cdot\tfrac12+0=\tfrac14,\\
z_{\mathrm B}&=\tfrac13\cdot0+\tfrac12\cdot\tfrac12=\tfrac14,\qquad z_{\mathrm C}=z_{\mathrm D}=\tfrac14 .
\end{aligned}
$$
*Dịch chuyển:* $r^1_{\mathrm A}=r^1_{\mathrm C}=\tfrac45\cdot\tfrac14=\tfrac15$ và $r^1_{\mathrm B}=r^1_{\mathrm D}=\tfrac15+\tfrac15\cdot\tfrac12=\tfrac3{10}$. *Đo thay đổi:* $\Delta_0=4\cdot\tfrac15=\tfrac45>\tau$.

**Vòng 2.** *Chia điểm:*
$$
\begin{aligned}
z_{\mathrm A}&=\tfrac12\cdot\tfrac3{10}+\tfrac15=\tfrac7{20},\\
z_{\mathrm B}&=\tfrac13\cdot\tfrac15+\tfrac12\cdot\tfrac3{10}=\tfrac{13}{60},\qquad z_{\mathrm C}=z_{\mathrm D}=\tfrac{13}{60}.
\end{aligned}
$$
*Dịch chuyển:* $r^2_{\mathrm A}=\tfrac45\cdot\tfrac7{20}=\tfrac7{25}$, $r^2_{\mathrm C}=\tfrac45\cdot\tfrac{13}{60}=\tfrac{13}{75}$, $r^2_{\mathrm B}=r^2_{\mathrm D}=\tfrac{13}{75}+\tfrac1{10}=\tfrac{41}{150}$. *Đo thay đổi:* $\Delta_1=\tfrac2{25}+2\cdot\tfrac2{75}+\tfrac2{75}=\tfrac4{25}>\tau$.

**Các vòng sau.**

| $t$ | $r^t$ | $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$ |
|---|---|---|
| 0 | $(0,1/2,0,1/2)$ | $4/5$ |
| 1 | $(1/5,3/10,1/5,3/10)$ | $4/25$ |
| 2 | $(7/25,41/150,13/75,41/150)$ | $8/125$ |
| 3 | $(31/125,71/250,23/125,71/250)$ | $16/625$ |

*Dừng:* $\Delta_2=8/125=0{,}064\le\tau$, nên thuật toán trả $(r^3,3)$.

**Kiểm tra lại.** Mọi $r^t$ có tổng 1, chẳng hạn $r^3$: $\tfrac{62+71+46+71}{250}=1$.
:::

![Điểm của A, B = D, C qua vòng 0 đến 4 với S = {B, D}; các đường dao động quanh rồi tiến về giới hạn nét đứt 0,257, 0,281, 0,181.](img/lec-04/note-pr-chu-de-cac-vong.svg)

Ở vòng đầu, phần dịch chuyển dồn $1/5$ điểm vào B, D; phần đi theo liên kết đưa điểm sang A, C. Ở vòng thứ ba, thứ tự B = D, A, C đã trùng thứ tự của giới hạn, và mỗi điểm cách giới hạn dưới $0{,}01$.

<!-- note-topic-id: lec-04-topic-08 -->
### 2.3 Cài đặt

Hai hàm dưới đây cài Thuật toán 04.4 với cùng tên hàm con, viết thường không dấu; `tong_nut_cut`, `mot_vong` và `do_thay_doi` là các hàm của Bài 03.

- Đồ thị `G` là từ điển trang → danh sách đích, như Bài 03; nút cụt có danh sách rỗng.
- Phân phối `v` là từ điển có mặt mọi trang, kể cả trang có trọng số 0.
- Truyền `beta` và các trọng số của `v` kiểu `Fraction` để so với số tay, kiểu `float` để chạy nhanh.

```python fold
def mot_vong_theo_chu_de(G, r, beta, v):
    """MỘT-VÒNG-THEO-CHỦ-ĐỀ: trả F_v(r) = beta * M_bar r + (1 - beta) * v.

    v: từ điển trang -> trọng số dịch chuyển, có mặt mọi trang của G.
    """
    n = len(G)
    delta = tong_nut_cut(G, r)                    # tổng nút cụt
    z = mot_vong(G, r)                            # chia điểm
    e = beta * delta * Fraction(1, n)             # phần bù
    he_so = 1 - beta
    return {i: beta * z[i] + e + he_so * v[i]     # dịch chuyển
            for i in G}


def pagerank_theo_chu_de(G, beta, v, tau, K):
    """PAGERANK-THEO-CHỦ-ĐỀ: trả (r, số vòng đã chạy)."""
    r = dict(v)                                   # khởi tạo
    for t in range(K):
        r_moi = mot_vong_theo_chu_de(G, r, beta, v)
        delta = do_thay_doi(r, r_moi)             # đo thay đổi
        r = r_moi
        if delta <= tau:                          # dừng
            return r, t + 1
    return r, K
```

Gọi `pagerank_theo_chu_de(G, Fraction(4, 5), v, Fraction(1, 10), 10)` trên đồ thị bốn trang với `v` của Ví dụ 04.4 trả `r` có A bằng `Fraction(31, 125)` sau 3 vòng. Với số thực, $\tau=10^{-3}$ cho 8 vòng và $\tau=10^{-8}$ cho 21 vòng.

<!-- note-topic-id: lec-04-topic-09 -->
### 2.4 Tính đúng, hội tụ và chi phí

::: proposition Mệnh đề 04.5 (Tính đúng của Thuật toán 04.4)
**Giả thiết.** $G$, $\beta$, $v$, $\tau$, $K$ như Thuật toán 04.4; số học chính xác.

**Kết luận.**

- (a) Sau vòng thứ $t$, $r=r^t$ với $r^0=v$ và $r^{t+1}=F_v(r^t)$, và $r^t$ là một phân phối.
- (b) Nếu thuật toán trả $(r,t+1)$ với $\Delta=0$ thì $r=F_v(r)$, tức $r$ là PageRank theo chủ đề $r^*_v$.
:::

::: proof
**Khởi tạo.** Trước vòng đầu, $r=v=r^0$, một phân phối theo giả thiết.

**Duy trì.** Giả sử $r=r^t$ là một phân phối. Theo Mệnh đề 03.9, MỘT-VÒNG trả $z=M_0r$; hai bước *phần bù* và *dịch chuyển* cho $r'=\beta M_0r+\beta\delta u+(1-\beta)v=\beta\bar Mr+(1-\beta)v=F_v(r^t)=r^{t+1}$, và MỘT-VÒNG-THEO-CHỦ-ĐỀ không ghi vào $r$. Theo Mệnh đề 04.3, $r^{t+1}$ là một phân phối. Phép gán $r\leftarrow r'$ cho $r=r^{t+1}$. Đó là (a).

**Kết thúc.** $\Delta=\lVert r'-r\rVert_1=0$ nghĩa là $r'=r$, tức $F_v(r)=r$ với $r$ là một phân phối. Theo Định nghĩa 04.1, $r$ là PageRank theo chủ đề. $\square$
:::

::: theorem Định lý 04.6 (Hội tụ với mọi phân phối dịch chuyển)
**Giả thiết.** $G$ là đồ thị web, $0<\beta<1$, $v$ là một phân phối, $F_v$ như Định nghĩa 04.1; $r^0$ là một phân phối và $r^{t+1}=F_v(r^t)$ với mọi $t\ge0$; $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$.

**Kết luận.**

- (a) $\lVert F_v(x)-F_v(y)\rVert_1\le\beta\lVert x-y\rVert_1$ với mọi $x,y\in\mathbb R^n$.
- (b) Có đúng một $r^*_v\in\mathbb R^n$ thỏa $r^*_v=F_v(r^*_v)$, và $r^*_v$ là một phân phối.
- (c) $\lVert r^t-r^*_v\rVert_1\le2\beta^t$ với mọi $t\ge0$.
- (d) $\lVert r^{t+1}-r^*_v\rVert_1\le\dfrac{\beta}{1-\beta}\,\Delta_t$ với mọi $t\ge0$.
:::

::: proof
Ta chứng minh $F_v$ co như $F$ của Bài 03, vì hai ánh xạ chỉ khác nhau một số hạng không phụ thuộc $r$, rồi suy ra điểm cố định và tốc độ.

**Tính co.** $F_v(x)-F_v(y)=\beta\bar M(x-y)$: số hạng $(1-\beta)v$ triệt tiêu. Bổ đề 03.14 với $A=\bar M$ cho (a).

**Tồn tại và duy nhất.** $r=F_v(r)$ tương đương với $(\mathrm I-\beta\bar M)r=(1-\beta)v$. Như trong chứng minh Định lý 03.15, $(\mathrm I-\beta\bar M)w=0$ kéo theo $\lVert w\rVert_1\le\beta\lVert w\rVert_1$, nên $w=0$; ma trận $\mathrm I-\beta\bar M$ khả nghịch và hệ có đúng một nghiệm $r^*_v$.

**Phân phối.** Nhân hai vế của $r^*_v=\beta\bar Mr^*_v+(1-\beta)v$ với $\mathbf 1^{\mathsf T}$ và dùng $\mathbf 1^{\mathsf T}\bar M=\mathbf 1^{\mathsf T}$: $\mathbf 1^{\mathsf T}r^*_v=\beta\,\mathbf 1^{\mathsf T}r^*_v+(1-\beta)$, nên tổng bằng 1. Theo (a), $\lVert r^{t+1}-r^*_v\rVert_1\le\beta\lVert r^t-r^*_v\rVert_1$, nên $r^t\to r^*_v$; mọi $r^t$ không âm theo Mệnh đề 04.3, nên $r^*_v\ge0$. Đó là (b).

**Tốc độ.** Quy nạp theo $t$ từ bất đẳng thức trên cho $\lVert r^t-r^*_v\rVert_1\le\beta^t\lVert r^0-r^*_v\rVert_1$, và khoảng cách $\ell_1$ giữa hai phân phối không quá 2. Đó là (c).

**Cận theo $\Delta_t$.** Theo (a) và bất đẳng thức tam giác,
$$
\lVert r^{t+1}-r^*_v\rVert_1\le\beta\lVert r^t-r^*_v\rVert_1\le\beta\big(\Delta_t+\lVert r^{t+1}-r^*_v\rVert_1\big).
$$
Chuyển số hạng cuối sang vế trái và chia cho $1-\beta$ được (d). $\square$
:::

Theo (b), véc-tơ của Mệnh đề 04.5(b) là $r^*_v$ duy nhất. Chứng minh không dùng giá trị của $v$ ngoài việc $v$ là một phân phối, nên hệ số co $\beta$ và các cận (c), (d) giống nhau với mọi chủ đề.

::: example Ví dụ 04.5 (Cận sai số trên bốn trang)
**Dữ kiện.** Dãy của Ví dụ 04.4; $\beta=4/5$, nên $\beta/(1-\beta)=4$.

**Cận.** $\Delta_1=4/25$, nên Định lý 04.6(d) cho $\lVert r^2-r^*_v\rVert_1\le4\cdot\tfrac4{25}=\tfrac{16}{25}$.

**Sai số thật.** $r^2-r^*_v$ có thành phần A bằng $\tfrac7{25}-\tfrac9{35}=\tfrac4{175}$, thành phần B, C, D đều bằng $-\tfrac4{525}$. Do đó
$$
\lVert r^2-r^*_v\rVert_1=\frac4{175}+3\cdot\frac4{525}=\frac8{175}\approx0{,}046 .
$$

**Kết quả.** Cận $16/25=0{,}64$ lớn gấp 14 lần sai số thật; cận đúng với mọi đồ thị có cùng $\beta$.
:::

::: proposition Mệnh đề 04.7 (Chi phí của PageRank theo chủ đề)
**Giả thiết.** Như Thuật toán 04.4; $0<\varepsilon<2$.

**Kết luận.**

- (a) Mỗi vòng tốn $5n+\ell$ phép toán; bộ nhớ ngoài danh sách kề là $16n$ byte cho hai véc-tơ, cộng $v$.
- (b) Sau $K_\varepsilon=\big\lceil\ln(2/\varepsilon)/\ln(1/\beta)\big\rceil$ vòng, $\lVert r^{K_\varepsilon}-r^*_v\rVert_1\le\varepsilon$ với mọi phân phối $v$; tổng chi phí là $K_\varepsilon(5n+\ell)$ phép toán.
:::

::: proof
(a) cộng cột "Đóng góp" của Thuật toán 04.4. Với (b), $t\ge K_\varepsilon$ kéo theo $\beta^t\le\varepsilon/2$, nên Định lý 04.6(c) cho $\lVert r^t-r^*_v\rVert_1\le2\beta^t\le\varepsilon$. $\square$
:::

Với $\beta=4/5$ và $\varepsilon=10^{-8}$, $K_\varepsilon=\lceil\ln(2\cdot10^8)/\ln1{,}25\rceil=86$, như Ví dụ 03.11. Cận $K_\varepsilon$ giống nhau với mọi $v$, còn số vòng thực đổi theo $v$: trên đồ thị bốn trang với $\tau=10^{-8}$, bản số thực dừng sau 20 vòng với $v=u$, 21 vòng với $S=\{\mathrm B,\mathrm D\}$, 22 vòng với $S=\{\mathrm A\}$ và 23 vòng với $S=\{\mathrm C\}$. Trên Web với $n=10^9$ và $\ell=10^{10}$, một véc-tơ chủ đề tốn
$$
86\,(5n+\ell)=86\cdot1{,}5\cdot10^{10}\approx1{,}3\cdot10^{12}\ \text{phép toán}.
$$

::: exercise Bài tập 04.1 (Tập dịch chuyển gồm một trang; MMDS Bài 5.3.1(a), §5.3.5, tr.199)
Trên đồ thị bốn trang, tính PageRank theo chủ đề khi tập dịch chuyển chỉ gồm A, với $\beta=4/5$.
:::

::: hint
Với $v=(1,0,0,0)$, lập hệ $r=F_v(r)$. Trừ hàng D khỏi hàng B để so $r_{\mathrm B}$ với $r_{\mathrm D}$, rồi so hàng B với hàng C.
:::

::: solution
**Hệ phương trình.** Không có nút cụt; với $v=(1,0,0,0)$, Định nghĩa 04.1 cho
$$
\begin{aligned}
r_{\mathrm A}&=\tfrac25r_{\mathrm B}+\tfrac45r_{\mathrm C}+\tfrac15,\\
r_{\mathrm B}&=\tfrac4{15}r_{\mathrm A}+\tfrac25r_{\mathrm D},\\
r_{\mathrm C}&=\tfrac4{15}r_{\mathrm A}+\tfrac25r_{\mathrm D},\\
r_{\mathrm D}&=\tfrac4{15}r_{\mathrm A}+\tfrac25r_{\mathrm B}.
\end{aligned}
$$

**Ba trang bằng nhau.** Trừ hàng D khỏi hàng B: $r_{\mathrm B}-r_{\mathrm D}=\tfrac25(r_{\mathrm D}-r_{\mathrm B})$, nên $r_{\mathrm B}=r_{\mathrm D}$. Hàng B và hàng C có cùng vế phải, nên $r_{\mathrm C}=r_{\mathrm B}$. Gọi giá trị chung là $\theta$; hàng B cho $\theta=\tfrac4{15}r_{\mathrm A}+\tfrac25\theta$, tức $\theta=\tfrac49r_{\mathrm A}$.

**Tổng bằng 1.** $r_{\mathrm A}+3\theta=\tfrac73r_{\mathrm A}=1$, nên
$$
r^*_v=\Big(\frac37,\frac4{21},\frac4{21},\frac4{21}\Big)\approx(0{,}429;\,0{,}190;\,0{,}190;\,0{,}190).
$$

**Kiểm tra lại.** Hàng A: $\tfrac25\cdot\tfrac4{21}+\tfrac45\cdot\tfrac4{21}+\tfrac15=\tfrac{8+16}{105}+\tfrac{21}{105}=\tfrac37$. A có điểm cao hơn $9/28$ của PageRank chung, vì mọi phần dịch chuyển về A.
:::

**Câu hỏi tự kiểm tra.**

1. Từ $r^3$ của Ví dụ 04.4, tính điểm của A ở vòng thứ tư.
2. Với $\beta=4/5$, chọn $\tau$ để khi Thuật toán 04.4 dừng vì $\Delta\le\tau$, sai số $\ell_1$ không quá $10^{-3}$.
3. Đồ thị có $n=10^6$ trang và $\ell=10^7$ liên kết, $\lvert S\rvert=100$. Tính số phép toán mỗi vòng và bộ nhớ của hai véc-tơ điểm.

::: solution Lời giải câu hỏi tự kiểm tra
1. $z_{\mathrm A}=\tfrac12\cdot\tfrac{71}{250}+\tfrac{23}{125}=\tfrac{163}{500}$ và $v_{\mathrm A}=0$, nên $r^4_{\mathrm A}=\tfrac45\cdot\tfrac{163}{500}=\tfrac{163}{625}$.
2. Theo Định lý 04.6(d), sai số không quá $4\tau$; chọn $\tau=2{,}5\cdot10^{-4}$.
3. $5n+\ell=1{,}5\cdot10^7$ phép toán; $16n=1{,}6\cdot10^7$ byte. $\lvert S\rvert$ không đổi hai con số này.
:::

Mỗi truy vấn hay mỗi người dùng có một $v$ riêng: tính lại cho mỗi truy vấn tốn $1{,}3\cdot10^{12}$ phép toán khi người dùng đang chờ, còn lưu sẵn cho mỗi người dùng tốn $8\cdot10^{18}$ byte (Ví dụ 04.1).

<!-- note-topic-id: lec-04-topic-10 -->
## 3. Ghép các véc-tơ chủ đề tính trước

Cho $k$ véc-tơ chủ đề $r^*_{v_1},\dots,r^*_{v_k}$ đã tính trên cùng đồ thị và trọng số $w$ của một truy vấn, cần xếp $c$ trang ứng viên theo PageRank theo chủ đề của $\sum_{q=1}^kw_qv_q$, với vài phép toán cho mỗi trang ứng viên. Trên đồ thị bốn trang, chẳng hạn, $S_1=\{\mathrm C\}$, $S_2=\{\mathrm B,\mathrm D\}$ và $w=(1/2,1/2)$. Với $k=16$ chủ đề cấp một của danh mục web Open Directory (DMOZ), $k$ véc-tơ chiếm $8kn=1{,}28\cdot10^{11}$ byte.

![Hai cách lưu điểm: một véc-tơ toàn web cho mỗi người dùng, hay một véc-tơ cho mỗi chủ đề cùng trọng số chủ đề của mỗi người dùng.](img/lec-04/luu-vector-theo-chu-de.svg)

Hàng trên của hình là $8\cdot10^{18}$ byte của Ví dụ 04.1; hai hàng dưới thay véc-tơ của mỗi người dùng bằng $k$ trọng số. Phép trộn chỉ cần $k$ véc-tơ trong bộ nhớ, nhưng ta cần biết kết quả trộn có phải là PageRank theo chủ đề của một phân phối dịch chuyển nào đó không.

<!-- note-topic-id: lec-04-topic-11 -->
### 3.1 Tính tuyến tính theo phân phối dịch chuyển

::: proposition Mệnh đề 04.8 (Tuyến tính theo phân phối dịch chuyển)
**Giả thiết.** $G$ là đồ thị web, $0<\beta<1$ cố định; $v_1,\dots,v_k$ là các phân phối trên $V$; $w_1,\dots,w_k\ge0$ với $\sum_{q=1}^kw_q=1$.

**Kết luận.**
$$
r^*_{\sum_qw_qv_q}=\sum_qw_q\,r^*_{v_q}.
$$
:::

::: proof
Ta kiểm véc-tơ trộn là một điểm cố định của $F_v$ rồi dùng tính duy nhất.

**Phân phối dịch chuyển ghép.** $v=\sum_qw_qv_q$ không âm và có tổng $\sum_qw_q=1$, nên là một phân phối, và $r^*_v$ xác định theo Định lý 04.6(b).

**Điểm cố định.** Đặt $\bar r=\sum_qw_qr^*_{v_q}$. $\bar M$ không phụ thuộc $v$, nên
$$
\begin{aligned}
F_v(\bar r)&=\beta\bar M\sum_qw_qr^*_{v_q}+(1-\beta)\sum_qw_qv_q\\
&=\sum_qw_q\big(\beta\bar Mr^*_{v_q}+(1-\beta)v_q\big)=\sum_qw_qr^*_{v_q}=\bar r .
\end{aligned}
$$

**Duy nhất.** Theo Định lý 04.6(b), $F_v$ có đúng một điểm cố định, nên $\bar r=r^*_v$. $\square$
:::

Chứng minh dùng hai điều: mọi véc-tơ có cùng $\beta$, và ma trận $\bar M$ chung cho mọi chủ đề. Điều thứ hai đúng vì phần điểm của nút cụt được chia đều theo $u$, không theo $v$.

::: example Ví dụ 04.6 (Bù nút cụt theo phân phối dịch chuyển)
**Dữ kiện.** Biến thể C cụt của Bài 03: đồ thị bốn trang bỏ liên kết $\mathrm C\to\mathrm A$; $\beta=1/2$; $v_{\mathrm A}=(1,0,0,0)$ và $v_{\mathrm C}=(0,0,1,0)$. Thay cho phần bù $\beta\delta(r)u$ của Định nghĩa 04.1, ta chia điểm của nút cụt theo $v$: ánh xạ một vòng là $\beta M_0r+\beta\delta(r)v+(1-\beta)v$.

**Hai véc-tơ thành phần.** Với $v_{\mathrm A}$, điểm cố định là $(3/5,2/15,2/15,2/15)$. Với $v_{\mathrm C}$, điểm cố định là $(0,0,1,0)$: mọi điểm ở C, và C trả cả điểm của mình về C.

**Trộn và tính trực tiếp.** Trung bình hai véc-tơ cho A điểm $\tfrac12\cdot\tfrac35=\tfrac3{10}$. Tính trực tiếp với $v=(1/2,0,1/2,0)$ cho $(18/47,4/47,21/47,4/47)$, A có $18/47\approx0{,}383$.

**Bù theo $u$.** Với quy tắc của Định nghĩa 04.1, $r^*_{v_{\mathrm A}}=(5/9,4/27,4/27,4/27)$, $r^*_{v_{\mathrm C}}=(1/9,7/54,17/27,7/54)$, và cả trung bình lẫn cách tính trực tiếp cho $(1/3,5/36,7/18,5/36)$.

**Kiểm tra lại.** Hàng C của cách tính trực tiếp khi bù theo $v$: C nhận từ A và D, cộng phần bù và phần dịch chuyển $\big(\tfrac12\cdot\tfrac{21}{47}+\tfrac12\big)\cdot\tfrac12$: $\tfrac12\big(\tfrac13\cdot\tfrac{18}{47}+\tfrac12\cdot\tfrac4{47}\big)+\tfrac{68}{188}=\tfrac{4}{47}+\tfrac{17}{47}=\tfrac{21}{47}$.
:::

Khi bù theo $v$, số hạng $\beta\delta(r)v$ là tích của một đại lượng phụ thuộc $r$ với $v$, nên ánh xạ một vòng không còn có dạng $\beta\bar Mr+(1-\beta)v$ với $\bar M$ chung. Chứng minh Mệnh đề 04.8 mất bước "$\bar M$ không phụ thuộc $v$".

<!-- note-topic-id: lec-04-topic-12 -->
### 3.2 Tính trước và trả lời truy vấn

Theo Mệnh đề 04.8, với trọng số $w$ của truy vấn, $\sum_qw_qr^*_{v_q}$ đúng là PageRank theo chủ đề của $\sum_qw_qv_q$. Công việc tách làm hai pha: pha tính trước chạy Thuật toán 04.4 một lần cho mỗi chủ đề; pha truy vấn chỉ cộng có trọng số trên các trang ứng viên, tức các trang chứa từ của truy vấn.

![Hai pha: tính trước véc-tơ chủ đề và lưu; khi truy vấn, ghép điểm đã lưu theo trọng số rồi xếp hạng ứng viên.](img/lec-04/tien-tinh-va-truy-van.svg)

::: algorithm Thuật toán 04.9 (Trả lời truy vấn bằng các véc-tơ chủ đề: TRẢ-LỜI-TRUY-VẤN)
**Đầu vào.** $k$ véc-tơ $R[1],\dots,R[k]$ tính trước; trọng số chủ đề $w=(w_1,\dots,w_k)$ của truy vấn; tập trang ứng viên $C\subseteq V$ với $c=\lvert C\rvert$.

**Đầu ra.** Các trang của $C$ theo điểm ghép $g$ giảm dần.

**Giả thiết.** Pha tính trước chạy $R[q]\leftarrow$ PAGERANK-THEO-CHỦ-ĐỀ($G$, $\beta$, $v_q$, $\tau$, $K$) cho mỗi chủ đề $q$, với cùng $G$, $\beta$, $\tau$, $K$; $w$ là một phân phối trên $k$ chủ đề.

**Các bước.**

- TRẢ-LỜI-TRUY-VẤN($R$, $w$, $C$):
  1. *ghép:* $g_i\leftarrow\sum_qw_q\,R[q][i]$ với mỗi trang $i\in C$;
  2. *xếp hạng:* trả các trang của $C$ theo $g$ giảm dần.

**Dừng.** Sau $c$ phép ghép và một lần sắp xếp.

**Trường hợp biên.** Nếu $w$ dồn cả vào một chủ đề $q$ thì $g=R[q]$ trên $C$.

**Chi phí.** Pha tính trước được đếm một lần cho mọi truy vấn:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| tính trước | $k$ chủ đề | $K(5n+\ell)$ | $kK(5n+\ell)$ |
| *ghép* | $c$ trang | $k$ phép nhân, $k-1$ phép cộng | $c(2k-1)$ |
| *xếp hạng* | một lần | sắp xếp trộn $c$ số | $O(c\log c)$ phép so sánh trong trường hợp xấu nhất |

Bộ nhớ của pha tính trước là $8kn$ byte.
:::

::: example Ví dụ 04.7 (Truy vấn trộn hai chủ đề trên bốn trang)
**Dữ kiện.** Trên đồ thị bốn trang với $\beta=4/5$, hai chủ đề $S_1=\{\mathrm C\}$ và $S_2=\{\mathrm B,\mathrm D\}$ có các véc-tơ tính trước
$$
R[1]=\Big(\frac{12}{35},\frac{16}{105},\frac{37}{105},\frac{16}{105}\Big),\qquad R[2]=\Big(\frac9{35},\frac{59}{210},\frac{19}{105},\frac{59}{210}\Big).
$$
$R[2]$ là $r^*_v$ của Mục 1.1; $R[1]$ thỏa $r=F_v(r)$ với $v=(0,0,1,0)$, chẳng hạn hàng C: $\tfrac45\big(\tfrac13\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac{16}{105}\big)+\tfrac15=\tfrac{16}{105}+\tfrac{21}{105}=\tfrac{37}{105}$. Truy vấn có $w=(1/2,1/2)$ và $C=\{\mathrm A,\mathrm B,\mathrm C,\mathrm D\}$.

**Ghép.**
$$
\begin{aligned}
g_{\mathrm A}&=\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10},\\
g_{\mathrm B}=g_{\mathrm D}&=\tfrac12\cdot\tfrac{16}{105}+\tfrac12\cdot\tfrac{59}{210}=\tfrac{13}{60},\\
g_{\mathrm C}&=\tfrac12\cdot\tfrac{37}{105}+\tfrac12\cdot\tfrac{19}{105}=\tfrac4{15}.
\end{aligned}
$$

**Xếp hạng.** A ($0{,}300$), C ($0{,}267$), B = D ($0{,}217$). Thứ tự này khác cả hai véc-tơ thành phần: $R[1]$ đặt C đầu, $R[2]$ đặt B, D đầu.

**Chi phí.** $c(2k-1)=4\cdot3=12$ phép toán cho bước *ghép*.

**Kiểm tra lại.** Theo Mệnh đề 04.8, $g=r^*_v$ với $v=\tfrac12v_{S_1}+\tfrac12v_{S_2}=(0,1/4,1/2,1/4)$. Hàng A của $r=F_v(r)$: $\tfrac45\big(\tfrac12\cdot\tfrac{13}{60}+\tfrac4{15}\big)=\tfrac45\cdot\tfrac{45}{120}=\tfrac3{10}$, và $v_{\mathrm A}=0$.
:::

::: proposition Mệnh đề 04.10 (Chi phí tính trước và truy vấn)
**Giả thiết.** Như Thuật toán 04.9; mỗi véc-tơ chạy $K$ vòng.

**Kết luận.**

- (a) Pha tính trước tốn $kK(5n+\ell)$ phép toán và $8kn$ byte, một lần cho mọi truy vấn.
- (b) Mỗi truy vấn tốn $c(2k-1)$ phép toán cho bước *ghép* và $O(c\log c)$ phép so sánh trong trường hợp xấu nhất cho bước *xếp hạng*; cả hai không phụ thuộc $n$.
:::

::: proof
(a) là $k$ lần chi phí của Mệnh đề 04.7 cộng $k$ véc-tơ $8n$ byte. (b) đếm theo hai dòng cuối của bảng trong Thuật toán 04.9: mỗi trang ứng viên cần $k$ phép nhân và $k-1$ phép cộng. $\square$
:::

Với $k=16$ chủ đề, $K=86$, $n=10^9$ và $\ell=10^{10}$, pha tính trước tốn $16\cdot86\cdot1{,}5\cdot10^{10}\approx2{,}06\cdot10^{13}$ phép toán và $1{,}28\cdot10^{11}$ byte, thay cho $8\cdot10^{18}$ byte của Ví dụ 04.1. Một truy vấn với $c=1000$ trang ứng viên tốn $1000\cdot31=31\,000$ phép toán cho bước *ghép*.

::: remark Nhận xét 04.11 (Trong thực hành)
- Trọng số $w$ của truy vấn lấy từ lựa chọn của người dùng trên một thực đơn, từ các trang người dùng vừa xem, hoặc từ sở thích người dùng đã khai. Với cách thứ hai, mỗi trang vừa xem được xếp vào chủ đề có tập từ đặc trưng giống nó nhất theo độ tương tự Jaccard, và $w_q$ là tỷ lệ các trang xếp vào chủ đề $q$ (MMDS, §5.3.3–5.3.4, tr.198–199).
- Trong hàm `pagerank` của NetworkX, tham số `dangling` mặc định chia điểm của nút cụt theo véc-tơ `personalization` (tài liệu NetworkX, `networkx.pagerank`). Đó là quy tắc bù theo $v$ của Ví dụ 04.6; truyền `dangling` là phân phối đều thì có quy tắc bù theo $u$ của Định nghĩa 04.1 và phép ghép đúng theo Mệnh đề 04.8.
:::

::: exercise Bài tập 04.2 (Tập dịch chuyển gồm hai trang; MMDS Bài 5.3.1(b), §5.3.5, tr.199)
Cũng trên đồ thị đó với $\beta=4/5$, tính PageRank theo chủ đề khi tập dịch chuyển gồm A và C. Dùng kết quả của Bài tập 04.1 và $R[1]$ của Ví dụ 04.7.
:::

::: hint
$v_{\{\mathrm A,\mathrm C\}}=\tfrac12v_{\{\mathrm A\}}+\tfrac12v_{\{\mathrm C\}}$. Áp Mệnh đề 04.8.
:::

::: solution
**Phân rã.** $v=(1/2,0,1/2,0)=\tfrac12(1,0,0,0)+\tfrac12(0,0,1,0)$. Đồ thị không có nút cụt và cả hai véc-tơ dùng $\beta=4/5$, nên Mệnh đề 04.8 áp dụng được.

**Ghép.** Từ Bài tập 04.1, $r^*_{\{\mathrm A\}}=(3/7,4/21,4/21,4/21)=(45,20,20,20)/105$; từ Ví dụ 04.7, $r^*_{\{\mathrm C\}}=(36,16,37,16)/105$. Trung bình:
$$
r^*_v=\frac1{210}(81,36,57,36)=\Big(\frac{27}{70},\frac6{35},\frac{19}{70},\frac6{35}\Big).
$$

**Kiểm tra lại.** Hàng A của $r=F_v(r)$: $\tfrac25\cdot\tfrac6{35}+\tfrac45\cdot\tfrac{19}{70}+\tfrac15\cdot\tfrac12=\tfrac{12}{175}+\tfrac{38}{175}+\tfrac1{10}=\tfrac27+\tfrac1{10}=\tfrac{27}{70}$. Tổng $\tfrac{81+36+57+36}{210}=1$.
:::

**Câu hỏi tự kiểm tra.**

1. Với $R[1]$, $R[2]$ của Ví dụ 04.7 và $w=(1/4,3/4)$, tính $g_{\mathrm C}$.
2. Nếu $R[1]$ của Ví dụ 04.7 được tính với $\beta=1/2$ còn $R[2]$ với $\beta=4/5$, Mệnh đề 04.8 còn bảo đảm $g$ là PageRank theo chủ đề không?

::: solution Lời giải câu hỏi tự kiểm tra
1. $g_{\mathrm C}=\tfrac14\cdot\tfrac{37}{105}+\tfrac34\cdot\tfrac{19}{105}=\tfrac{37+57}{420}=\tfrac{47}{210}$.
2. Không. Chứng minh Mệnh đề 04.8 áp một ánh xạ $F_v$ cho mọi véc-tơ thành phần, và $F_v$ chứa $\beta$; với hai giá trị $\beta$, bước *điểm cố định* không còn đúng.
:::

Phép ghép chỉ cho các phân phối dịch chuyển dạng $\sum_qw_qv_q$; một sở thích hẹp hơn mọi chủ đề, như của một người dùng cụ thể, cần một phép đi bộ ngẫu nhiên riêng, như dịch vụ WTF và hệ gợi ý Pixie ở Mục 1.1.

<!-- note-topic-id: lec-04-topic-13 -->
## 4. Phát hiện liên kết rác: TrustRank

Trên đồ thị bảy trang, trang đích Y đứng đầu PageRank với $9/29$, gấp 3 lần A (Ví dụ 04.2), và người kiểm đã xác nhận B, D là trang tốt. Cần một điểm cho mỗi trang mà cụm Y, $\mathrm P_1$, $\mathrm P_2$ không nâng được, tính bằng vài phép lặp trên đồ thị $10^9$ trang.

<!-- note-topic-id: lec-04-topic-14 -->
### 4.1 Tính chất của cụm thao túng

Trong một cụm thao túng dạng đơn giản, không liên kết nào rời cụm: cụm là một bẫy liên kết (Định nghĩa 03.5), và điểm chỉ rời cụm qua bước dịch chuyển. Xét một cụm như vậy trong đồ thị web $G$ với $n$ trang, và gọi $r^*$ là PageRank của $G$ với $0<\beta<1$. Đặt $b=(1-\beta)/n$; $y$ là điểm của trang đích; $J$ là tập các trang ngoài cụm trỏ tới trang đích. *Đóng góp từ ngoài* vào trang đích là
$$
x=\sum_{j\in J}\frac{\beta\,r^*_j}{d_j}.
$$
Đóng góp $x$ đã gồm hệ số $\beta$ và phép chia cho bậc ra tại nguồn. Trên đồ thị bảy trang, $J=\{\mathrm C\}$ và $x=\tfrac45\cdot\tfrac12\cdot\tfrac{19}{203}=\tfrac{38}{1015}$.

::: proposition Mệnh đề 04.12 (Điểm của trang đích và trang hỗ trợ)
**Giả thiết.** $G$ không có nút cụt; $0<\beta<1$; $G$ chứa một cụm thao túng dạng đơn giản với $m$ trang hỗ trợ; $r^*$, $b$, $x$, $y$ như đầu Mục 4.1.

**Kết luận.**

- (a) Mọi trang hỗ trợ có cùng điểm $p=\dfrac{\beta y}m+b$.
- (b) $y=x+\beta mp+b$.
- (c) $y=\dfrac{x+\beta mb+b}{1-\beta^2}$.
:::

::: proof
Ta viết phương trình điểm cố định tại trang hỗ trợ và tại trang đích, rồi giải hệ hai ẩn $p$, $y$.

**Phương trình điểm cố định.** $G$ không có nút cụt nên $\delta=0$ và phần chung của Định nghĩa 03.11 là $b$. Với mọi trang $i$, $r^*_i=\beta\sum_{j\to i}r^*_j/d_j+b$.

**Trang hỗ trợ.** Một trang hỗ trợ chỉ nhận liên kết từ trang đích (điều kiện thứ ba của dạng đơn giản), và trang đích có bậc ra $m$ (điều kiện thứ nhất). Tổng chỉ có một số hạng $y/m$, nên mọi trang hỗ trợ có điểm $\beta y/m+b$. Đó là (a).

**Trang đích.** Các trang trỏ tới trang đích là các trang của $J$ và các trang hỗ trợ. Phần từ $J$ là $x$. Mỗi trang hỗ trợ có bậc ra 1 (điều kiện thứ hai) và điểm $p$, nên đóng góp $\beta p$. Cộng phần chung $b$ được (b).

**Giải.** Thế (a) vào (b):
$$
y=x+\beta m\Big(\frac{\beta y}m+b\Big)+b=x+\beta^2y+\beta mb+b .
$$
Chuyển $\beta^2y$ sang vế trái và chia cho $1-\beta^2>0$ được (c). $\square$
:::

Số hạng $\beta^2y$ là phần điểm đi từ trang đích sang các trang hỗ trợ rồi quay lại sau hai bước theo liên kết. Số $m$ triệt tiêu trong số hạng này, vì điểm được chia cho $m$ rồi gom lại từ $m$ trang. Số $m$ còn lại trong $\beta mb$: mỗi trang hỗ trợ nhận phần dịch chuyển $b$ của chính nó và chuyển $\beta b$ về trang đích.

![Ba nguồn điểm vào trang đích y: x từ bên ngoài, βmp từ m trang hỗ trợ, b từ bước dịch chuyển.](img/lec-04/luong-hang-trong-cum.svg)

Trên đồ thị bảy trang, $b=1/35$ và $x=38/1015$. Mệnh đề 04.12(c) cho
$$
y=\frac{\tfrac{38}{1015}+\tfrac85\cdot\tfrac1{35}+\tfrac1{35}}{9/25}=\frac{81}{725}\cdot\frac{25}9=\frac9{29},
$$
và (a) cho $p=\tfrac25\cdot\tfrac9{29}+\tfrac1{35}=\tfrac{31}{203}$, đúng $r^*_{\mathrm Y}$ và $r^*_{\mathrm P_1}$ của Ví dụ 04.2.

::: corollary Hệ quả 04.13 (Hệ số khuếch đại của cụm)
**Giả thiết.** Như Mệnh đề 04.12.

**Kết luận.**
$$
y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\cdot\frac mn+\frac1{n(1+\beta)} .
$$
Số $1/(1-\beta^2)$ gọi là *hệ số khuếch đại* của cụm.
:::

::: proof
Thay $b=(1-\beta)/n$ vào Mệnh đề 04.12(c) và dùng $1-\beta^2=(1-\beta)(1+\beta)$:
$$
\frac{\beta mb}{1-\beta^2}=\frac{\beta}{1+\beta}\cdot\frac mn,\qquad\frac{b}{1-\beta^2}=\frac1{n(1+\beta)} .
$$
Cộng với $x/(1-\beta^2)$ được kết luận. $\square$
:::

Ba số hạng ứng với ba nguồn điểm: đóng góp từ ngoài được nhân lên, phần dịch chuyển vào $m$ trang hỗ trợ, và phần dịch chuyển vào chính trang đích. Ở Ví dụ 04.2, $\beta=4/5$ cho hệ số khuếch đại $25/9$ và
$$
y=\frac{190}{1827}+\frac8{63}+\frac5{63}=\frac9{29}.
$$
Khi $n$ lớn, số hạng cuối nhỏ; trên bảy trang nó bằng $5/63\approx0{,}079$, khoảng một phần tư của $y$.

::: example Ví dụ 04.8 (Khuếch đại trên Web)
**Dữ kiện.** $\beta=0{,}85=17/20$; $n=10^9$ trang; một cụm dạng đơn giản có $m=10^6$ trang hỗ trợ; đồ thị được giả sử không có nút cụt, như Mệnh đề 04.12 cần.

**Hệ số.**
$$
\frac1{1-\beta^2}=\frac1{0{,}2775}=\frac{400}{111}\approx3{,}60,\qquad\frac{\beta}{1+\beta}=\frac{17}{37}\approx0{,}46 .
$$

**Phần do trang hỗ trợ.** $\tfrac{17}{37}\cdot\tfrac{10^6}{10^9}\approx4{,}6\cdot10^{-4}$. Điểm trung bình của một trang là $1/n=10^{-9}$, nên phần này gấp khoảng $4{,}6\cdot10^5$ lần điểm trung bình; số hạng cuối $1/(n(1+\beta))\approx5{,}4\cdot10^{-10}$ nhỏ hơn điểm trung bình.
:::

Mỗi trang hỗ trợ thêm khoảng $0{,}46/n$ vào điểm của trang đích, dù không trang nào ngoài cụm trỏ tới trang hỗ trợ, vì mỗi trang hỗ trợ nhận phần dịch chuyển $b$ như mọi trang khác. Khi bước dịch chuyển chỉ tới một tập trang cho trước, cụm không tới được từ tập đó không nhận phần này:

::: proposition Mệnh đề 04.14 (Trang không tới được từ tập dịch chuyển)
**Giả thiết.** $G$, $\beta$, $v$ như Định nghĩa 04.1; $r^*_v$ là PageRank theo chủ đề, duy nhất theo Định lý 04.6. $U$ là tập các trang tới được từ một trang có $v_i>0$ theo một đường liên kết, kể cả chính các trang đó; $U$ không chứa nút cụt.

**Kết luận.** $(r^*_v)_i=0$ với mọi trang $i\notin U$.
:::

::: proof
Ta chứng minh tổng điểm trên $U$ của $r^*_v$ bằng 1.

**$U$ đóng.** Nếu $j\in U$ và $j\to i$ thì $i$ tới được qua $j$, nên $i\in U$: mọi liên kết ra của một trang trong $U$ ở lại trong $U$.

**Tổng trên $U$.** Với một phân phối $r$, đặt $\sigma(r)=\sum_{i\in U}r_i$. Mỗi trang $j\in U$ có $d_j\ge1$ và chia cả $r_j$ cho các trang trong $U$, nên $\sum_{i\in U}\sum_{j\to i}r_j/d_j\ge\sigma(r)$. Phần bù không âm, và $\sum_{i\in U}v_i=1$ vì mọi trang có $v_i>0$ thuộc $U$. Do đó
$$
\sigma\big(F_v(r)\big)\ge\beta\sigma(r)+(1-\beta).
$$

**Điểm cố định.** Với $r=r^*_v$, $\sigma(r^*_v)\ge\beta\sigma(r^*_v)+(1-\beta)$, tức $(1-\beta)\sigma(r^*_v)\ge1-\beta$ và $\sigma(r^*_v)\ge1$. Tổng mọi điểm bằng 1 và mọi điểm không âm, nên các trang ngoài $U$ có điểm 0. $\square$
:::

::: example Ví dụ 04.9 (Cụm không có liên kết từ ngoài)
**Dữ kiện.** Đồ thị bảy trang bỏ liên kết $\mathrm C\to\mathrm Y$; $\beta=4/5$; $S=\{\mathrm B,\mathrm D\}$.

**Tập tới được.** Từ B và D đi theo liên kết tới được A, B, C, D và không tới được Y, $\mathrm P_1$, $\mathrm P_2$. Bốn trang này không có nút cụt.

**Kết quả.** Theo Mệnh đề 04.14, Y, $\mathrm P_1$, $\mathrm P_2$ có điểm 0. Bốn trang đầu tạo thành đúng đồ thị bốn trang, nên theo tính duy nhất của Định lý 04.6(b), điểm của chúng là $(9/35,59/210,19/105,59/210)$.

**So với dịch chuyển đều.** Với $v=u$, cụm vẫn nhận điểm chỉ nhờ bước dịch chuyển: Mệnh đề 04.12 với $x=0$ cho Y điểm $13/63\approx0{,}206$ và mỗi trang hỗ trợ $1/9$.
:::

Trên Web thật, cụm không có liên kết từ ngoài không được máy thu thập ghé tới, nên người dựng cụm vẫn cần liên kết từ trang tác động được (MMDS, §5.4.1, tr.200).

Mệnh đề cần $U$ không chứa nút cụt. Nếu bỏ thêm liên kết $\mathrm C\to\mathrm A$ để C thành nút cụt, phần bù $\beta\delta/n$ đi tới cả ba trang của cụm, và Y có điểm $988/8235\approx0{,}120$.

<!-- note-topic-id: lec-04-topic-15 -->
### 4.2 Tập tin cậy và giả thiết cách ly gần đúng

Người kiểm xem một tập nhỏ các trang, gọi là *tập hạt giống* (seed set), và giữ lại các trang họ xác nhận là tốt; các trang giữ lại tạo thành tập tin cậy. Từ các trang này, điểm lan theo liên kết như PageRank: trang gần các trang tốt nhận nhiều điểm, trang xa nhận ít, và điểm của một trang chia đều cho các trang nó trỏ tới.

::: definition Định nghĩa 04.15 (Tập tin cậy và TrustRank)
Cho đồ thị web $G$ và $0<\beta<1$. Một **tập tin cậy** (trusted set) là một tập $T\subseteq V$ khác rỗng gồm các trang người kiểm đã xác nhận là tốt. Gọi $v_T$ là phân phối đều trên $T$. **TrustRank** của $G$ với $T$ là PageRank theo chủ đề $\rho=r^*_{v_T}$.
:::

Cách làm dựa trên *giả thiết cách ly gần đúng* (approximate isolation): trang tốt hiếm khi trỏ tới trang rác (MMDS, §5.4.4, tr.202). Khi giả thiết này đúng, các đường từ $T$ tới một cụm thao túng đều phải qua một trang tác động được, như trang có ô bình luận, nên tin cậy tới cụm ít. Vì vậy trang cho phép người dùng đăng liên kết, như C, không được đưa vào tập tin cậy.

![Tập tin cậy và lan truyền điểm. Một khung ghi tập tin cậy T, đánh giá bên ngoài; các liên kết ra từ các trang trong T truyền điểm tới các trang ngoài T.](img/lec-04/tap-tin-cay.svg)

Ngoài phần dịch chuyển, tin cậy chỉ tới một trang ngoài $T$ theo một đường liên kết bắt đầu trong $T$. Trên đồ thị bảy trang với $T=\{\mathrm B,\mathrm D\}$, mọi đường tới Y đi qua liên kết bình luận $\mathrm C\to\mathrm Y$, chẳng hạn $\mathrm D\to\mathrm C\to\mathrm Y$ hay $\mathrm B\to\mathrm A\to\mathrm C\to\mathrm Y$.

<!-- note-topic-id: lec-04-topic-16 -->
### 4.3 Thuật toán và chạy tay

TrustRank là Thuật toán 04.4 với một phân phối dịch chuyển cụ thể; thuật toán chỉ lập $v_T$ rồi gọi lại PAGERANK-THEO-CHỦ-ĐỀ.

::: algorithm Thuật toán 04.16 (TrustRank: TRUSTRANK)
**Đầu vào.** $G$, $\beta$, $\tau$, $K$ như Thuật toán 04.4; tập tin cậy $T\ne\varnothing$.

**Đầu ra.** Véc-tơ TrustRank $\rho$ và số vòng đã chạy.

**Giả thiết.** Như Thuật toán 04.4.

**Các bước.**

- TRUSTRANK($G$, $T$, $\beta$, $\tau$, $K$):
  1. *tập tin cậy:* $v_i\leftarrow1/\lvert T\rvert$ nếu $i\in T$, $v_i\leftarrow0$ nếu không, với mọi trang $i$;
  2. *lan tin cậy:* trả PAGERANK-THEO-CHỦ-ĐỀ($G$, $\beta$, $v$, $\tau$, $K$).

**Dừng.** Như Thuật toán 04.4.

**Trường hợp biên.** Khi $T=V$, $v_T=u$ và $\rho$ là PageRank của Bài 03.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *tập tin cậy* | $n$ trang | một phép gán | $n$ |
| *lan tin cậy* | tối đa $K$ vòng | $5n+\ell$ (Thuật toán 04.4) | $K(5n+\ell)$ |

Ngoài phép tính, người kiểm phải xem mọi trang của tập hạt giống để chọn ra $T$.
:::

::: example Ví dụ 04.10 (Chạy tay TrustRank trên đồ thị bảy trang)
**Dữ kiện.** Tập tin cậy $T=\{\mathrm B,\mathrm D\}$ trên đồ thị bảy trang; $\beta=4/5$; các véc-tơ ghi theo thứ tự của Ví dụ 04.2.

**Tập tin cậy.** $v_T=(0,1/2,0,1/2,0,0,0)=\rho^0$.

**Vòng 1.** Bốn trang đầu giống Ví dụ 04.4: $\rho^1=(1/5,3/10,1/5,3/10,0,0,0)$. Y chưa có điểm vì $\rho^0_{\mathrm C}=0$.

**Vòng 2.** *Chia điểm* tới Y: C có bậc ra 2, nên $z_{\mathrm Y}=\tfrac12\rho^1_{\mathrm C}=\tfrac1{10}$ và $\rho^2_{\mathrm Y}=\tfrac45\cdot\tfrac1{10}=\tfrac2{25}$. A giờ chỉ nhận nửa điểm của C: $\rho^2_{\mathrm A}=\tfrac45\big(\tfrac12\cdot\tfrac3{10}+\tfrac12\cdot\tfrac15\big)=\tfrac15$.

**Vòng 3.** $\rho^3_{\mathrm P_1}=\tfrac45\cdot\tfrac12\cdot\tfrac2{25}=\tfrac4{125}$: tin cậy tới trang hỗ trợ sau ba bước.

| $t$ | $\rho^t$ | $\Delta_t=\lVert\rho^{t+1}-\rho^t\rVert_1$ |
|---|---|---|
| 0 | $(0,1/2,0,1/2,0,0,0)$ | $4/5$ |
| 1 | $(1/5,3/10,1/5,3/10,0,0,0)$ | $4/25$ |
| 2 | $(1/5,41/150,13/75,41/150,2/25,0,0)$ | $16/125$ |
| 3 | $(67/375,197/750,61/375,197/750,26/375,4/125,4/125)$ | $176/1875$ |

**Giới hạn.**
$$
\begin{aligned}
\rho&=\Big(\frac{21}{145},\frac{67}{290},\frac{19}{145},\frac{67}{290},\frac{38}{261},\frac{76}{1305},\frac{76}{1305}\Big)\\
&\approx(0{,}145;\,0{,}231;\,0{,}131;\,0{,}231;\,0{,}146;\,0{,}058;\,0{,}058).
\end{aligned}
$$

**Kết quả.** Giới hạn thỏa $\rho=F_{v_T}(\rho)$, chẳng hạn hàng Y: $\tfrac45\big(\tfrac12\cdot\tfrac{19}{145}+2\cdot\tfrac{76}{1305}\big)=\tfrac45\cdot\tfrac{171+304}{2610}=\tfrac45\cdot\tfrac{475}{2610}=\tfrac{38}{261}$, và $(v_T)_{\mathrm Y}=0$. PageRank của Y là $0{,}310$, đứng đầu; TrustRank của Y là $0{,}146$.
:::

Hàm `trustrank` lập $v_T$ đủ mọi trang rồi gọi `pagerank_theo_chu_de` của Mục 2.3; tham số `mot` chọn kiểu số như Bài 03.

```python fold
def trustrank(G, T, beta, tau, K, mot=Fraction(1)):
    """TRUSTRANK: PageRank theo chủ đề với v đều trên tập tin cậy T."""
    v_T = {i: (mot if i in T else 0 * mot) / len(T) for i in G}  # tập tin cậy
    return pagerank_theo_chu_de(G, beta, v_T, tau, K)   # lan tin cậy
```

Với đồ thị bảy trang và `T = {"B", "D"}`, `trustrank(G, T, Fraction(4, 5), 0, 3)` trả `rho` có Y bằng `Fraction(26, 375)`, như bảng trên. Với số thực và $\tau=10^{-8}$, hàm dừng sau 74 vòng.

<!-- note-topic-id: lec-04-topic-17 -->
### 4.4 TrustRank của cụm thao túng

Theo Mệnh đề 04.5 và Định lý 04.6 với $v=v_T$, Thuật toán 04.16 đúng và hội tụ như Thuật toán 04.4.

::: proposition Mệnh đề 04.17 (TrustRank của trang đích)
**Giả thiết.** Như Mệnh đề 04.12; $T$ không chứa trang nào của cụm; $\rho$ là TrustRank với $T$, $y_\rho$ là TrustRank của trang đích, và $x_\rho=\sum_{j\in J}\beta\rho_j/d_j$.

**Kết luận.**

- (a) Mọi trang hỗ trợ có cùng TrustRank $p_\rho=\beta y_\rho/m$.
- (b) $y_\rho=\dfrac{x_\rho}{1-\beta^2}$.
:::

::: proof
Lập luận của Mệnh đề 04.12 lặp lại, với phần dịch chuyển vào cụm bằng 0.

**Phương trình điểm cố định.** $G$ không có nút cụt, nên $\rho_i=\beta\sum_{j\to i}\rho_j/d_j+(1-\beta)(v_T)_i$. Các trang của cụm không thuộc $T$, nên số hạng cuối bằng 0 tại trang đích và trang hỗ trợ.

**Trang hỗ trợ và trang đích.** Lập luận của Mệnh đề 04.12 lặp lại với $b$ thay bằng 0: mỗi trang hỗ trợ chỉ nhận $\rho$ của trang đích chia cho $m$, nên có $p_\rho=\beta y_\rho/m$; trang đích nhận $x_\rho$ từ $J$ và $\beta p_\rho$ từ mỗi trang hỗ trợ, nên $y_\rho=x_\rho+\beta mp_\rho$.

**Giải.** Thế (a) vào: $y_\rho=x_\rho+\beta^2y_\rho$, nên $y_\rho=x_\rho/(1-\beta^2)$. $\square$
:::

Với cùng $x_\rho$, TrustRank của trang đích không tăng theo $m$: thêm trang hỗ trợ không đem lại tin cậy. Cụm vẫn nhân $x_\rho$ lên $1/(1-\beta^2)$ lần, nên chỗ dựa của TrustRank là giả thiết cách ly gần đúng, giữ $x_\rho$ nhỏ.

::: example Ví dụ 04.11 (Hai cách tính điểm của Y)
**Dữ kiện.** $G$, $T$, $\beta$ như Ví dụ 04.10, với $\rho_{\mathrm C}=19/145$.

**TrustRank.** $x_\rho=\tfrac45\cdot\tfrac12\cdot\tfrac{19}{145}=\tfrac{38}{725}$. Mệnh đề 04.17 cho
$$
y_\rho=\frac{38}{725}\cdot\frac{25}9=\frac{38}{261},\qquad p_\rho=\frac25\cdot\frac{38}{261}=\frac{76}{1305},
$$
đúng giới hạn của Ví dụ 04.10.

**PageRank.** Theo Hệ quả 04.13, $y=\tfrac{190}{1827}+\tfrac8{63}+\tfrac5{63}$. Hai số hạng sau, tổng $13/63\approx0{,}206$, là phần dịch chuyển đều rơi vào cụm, và $\tfrac{190}{1827}+\tfrac{13}{63}=\tfrac{567}{1827}=\tfrac9{29}$. TrustRank không có hai số hạng này.
:::

TrustRank của Y giảm từ $0{,}310$ xuống $0{,}146$. Xếp các trang theo TrustRank tăng dần: $\mathrm P_1=\mathrm P_2$ ($0{,}058$), C ($0{,}131$), A ($0{,}145$), Y ($0{,}146$), B = D ($0{,}231$).

Một quy tắc ngưỡng đánh dấu mọi trang có TrustRank dưới một ngưỡng là rác. Ngưỡng nào bắt được Y cũng bắt A và C, hai trang tốt.

![Trục số TrustRank với T = {B, D}: P1, P2 0,058; C 0,131; A 0,145; Y 0,146; B, D 0,231. Ngưỡng 0,16 đánh dấu cả A và C.](img/lec-04/note-trustrank-truc-so.svg)

::: remark Nhận xét 04.18 (Trong thực hành)
- Có hai cách chọn tập hạt giống. Cách thứ nhất cho người kiểm xem các trang có PageRank cao nhất, vì trang rác ít khi đứng đầu. Cách thứ hai lấy các miền mà việc cấp tên có kiểm soát, như `.edu`, `.gov`, `.mil`, và các miền tương ứng của từng nước (MMDS, §5.4.4, tr.202–203).
- Tập hạt giống cần nhỏ để người kiểm xem hết, và đủ lớn để mọi trang tốt tới được từ một trang tin cậy bằng một đường ngắn.
:::

::: exercise Bài tập 04.3 (TrustRank với một trang tin cậy; MMDS Bài 5.4.2(a), §5.4.6, tr.204)
Giả sử chỉ B là trang tin cậy của đồ thị bốn trang. Tính TrustRank của mỗi trang với $\beta=4/5$.
:::

::: hint
TrustRank là PageRank theo chủ đề với $v_T=(0,1,0,0)$. Hàng C và hàng B có cùng phần theo liên kết.
:::

::: solution
**Hệ phương trình.** Với $v_T=(0,1,0,0)$, hệ $\rho=\tfrac45M_0\rho+\tfrac15v_T$ là
$$
\begin{aligned}
\rho_{\mathrm A}&=\tfrac45\big(\tfrac12\rho_{\mathrm B}+\rho_{\mathrm C}\big),\\
\rho_{\mathrm B}&=\tfrac45\big(\tfrac13\rho_{\mathrm A}+\tfrac12\rho_{\mathrm D}\big)+\tfrac15,\\
\rho_{\mathrm C}&=\tfrac45\big(\tfrac13\rho_{\mathrm A}+\tfrac12\rho_{\mathrm D}\big),\\
\rho_{\mathrm D}&=\tfrac45\big(\tfrac13\rho_{\mathrm A}+\tfrac12\rho_{\mathrm B}\big).
\end{aligned}
$$

**Khử ẩn.** Hàng C bằng hàng B trừ $\tfrac15$, nên $\rho_{\mathrm C}=\rho_{\mathrm B}-\tfrac15$. Đặt $\theta=\rho_{\mathrm B}$. Hàng D cho $\rho_{\mathrm D}=\tfrac4{15}\rho_{\mathrm A}+\tfrac25\theta$; thế vào hàng B:
$$
\theta=\tfrac4{15}\rho_{\mathrm A}+\tfrac25\big(\tfrac4{15}\rho_{\mathrm A}+\tfrac25\theta\big)+\tfrac15,\qquad\text{tức}\qquad\theta=\tfrac49\rho_{\mathrm A}+\tfrac5{21}.
$$
Hàng A cho $\rho_{\mathrm A}=\tfrac45\big(\tfrac32\theta-\tfrac15\big)=\tfrac65\theta-\tfrac4{25}$; thế $\theta$ vào: $\tfrac7{15}\rho_{\mathrm A}=\tfrac27-\tfrac4{25}=\tfrac{22}{175}$.

**Kết quả.**
$$
\rho=\Big(\frac{66}{245},\frac{263}{735},\frac{116}{735},\frac{158}{735}\Big)=\frac1{735}(198,263,116,158).
$$

**Kiểm tra lại.** Tổng $\tfrac{198+263+116+158}{735}=1$. B có TrustRank cao nhất; C thấp nhất vì B không trỏ tới C, và tin cậy tới C chỉ qua A và D.
:::

**Câu hỏi tự kiểm tra.**

1. Với $\beta=0{,}9$, tính hệ số khuếch đại $1/(1-\beta^2)$ và hệ số $\beta/(1+\beta)$ của Hệ quả 04.13.
2. Trong Ví dụ 04.9, giả sử B có thêm liên kết $\mathrm B\to\mathrm Y$. Mệnh đề 04.14 còn cho Y điểm 0 không?
3. Với $T=\{\mathrm A\}$ trên đồ thị bảy trang và $\beta=4/5$, sau bao nhiêu vòng của Thuật toán 04.16 thì $\mathrm P_1$ có TrustRank dương lần đầu, và giá trị đó là bao nhiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. $1-0{,}81=0{,}19$, nên $1/(1-\beta^2)=100/19\approx5{,}26$; $\beta/(1+\beta)=9/19\approx0{,}47$.
2. Không. Y tới được từ B, nên Y, $\mathrm P_1$, $\mathrm P_2$ thuộc $U$, và $U$ không có nút cụt; Y nhận điểm theo liên kết từ B.
3. Đường ngắn nhất từ A tới $\mathrm P_1$ là $\mathrm A\to\mathrm C\to\mathrm Y\to\mathrm P_1$, ba liên kết, nên $\mathrm P_1$ có TrustRank dương lần đầu sau 3 vòng. A có bậc ra 3, C và Y có bậc ra 2: $\rho^1_{\mathrm C}=\tfrac45\cdot\tfrac13=\tfrac4{15}$, $\rho^2_{\mathrm Y}=\tfrac45\cdot\tfrac12\cdot\tfrac4{15}=\tfrac8{75}$, $\rho^3_{\mathrm P_1}=\tfrac45\cdot\tfrac12\cdot\tfrac8{75}=\tfrac{16}{375}$.
:::

TrustRank thấp có hai nguyên nhân, trang ở xa $T$ hay trang là rác, và một con số không tách được hai nguyên nhân này.

<!-- note-topic-id: lec-04-topic-18 -->
## 5. Khối lượng rác

Trên đồ thị bảy trang, Y có PageRank $9/29$ và TrustRank $38/261$; A có $3/29$ và $21/145$. Cần một điểm mà một ngưỡng tách được Y, $\mathrm P_1$, $\mathrm P_2$ khỏi A, C. Một trang ở xa $T$ có PageRank nhỏ, và phần lớn PageRank đó đến từ các trang tốt; một trang trong cụm có PageRank lớn, mà phần lớn không đến từ $T$. So TrustRank với PageRank của chính trang khử được yếu tố khoảng cách.

::: definition Định nghĩa 04.19 (Khối lượng rác)
Cho đồ thị web $G$, $0<\beta<1$ và tập tin cậy $T$. Gọi $r^*$ là PageRank của $G$ (Định nghĩa 03.11) và $\rho$ là TrustRank với $T$ (Định nghĩa 04.15), cùng hệ số $\beta$. **Khối lượng rác** (spam mass) của trang $i$ là
$$
s_i=\frac{r^*_i-\rho_i}{r^*_i}=1-\frac{\rho_i}{r^*_i}.
$$
:::

Điểm $r^*_i\ge(1-\beta)/n>0$ vì mọi trang nhận phần dịch chuyển đều, nên $s_i$ xác định. Hiệu $r^*_i-\rho_i$ là phần PageRank của trang $i$ vượt quá phần nhận được khi mọi bước dịch chuyển đi tới $T$, và $s_i$ là tỷ lệ của phần đó trong $r^*_i$.

Trang có $s_i$ gần 1, tức hầu hết PageRank không đến từ $T$, là trang nghi vấn; trang có $s_i$ âm hay gần 0 không nghi vấn (MMDS, §5.4.5, tr.203). Khối lượng rác âm khi trang nhận nhiều tin cậy hơn PageRank của nó.

::: algorithm Thuật toán 04.20 (Khối lượng rác: KHỐI-LƯỢNG-RÁC)
**Đầu vào.** Như Thuật toán 04.16.

**Đầu ra.** Véc-tơ khối lượng rác $s$.

**Giả thiết.** Như Thuật toán 04.4; hai phép lặp dùng cùng $\beta$.

**Các bước.**

- KHỐI-LƯỢNG-RÁC($G$, $T$, $\beta$, $\tau$, $K$):
  1. *PageRank:* $r^*\leftarrow$ PAGERANK($G$, $\beta$, $\tau$, $K$) của Thuật toán 03.12;
  2. *TrustRank:* $\rho\leftarrow$ TRUSTRANK($G$, $T$, $\beta$, $\tau$, $K$);
  3. *so sánh:* $s_i\leftarrow1-\rho_i/r^*_i$ với mọi trang $i$; trả $s$.

**Dừng.** Hai phép lặp dừng như Thuật toán 04.4; bước *so sánh* duyệt $n$ trang.

**Trường hợp biên.** Khi $T=V$, hai phép lặp trùng nhau, $\rho=r^*$ và $s=0$.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *PageRank* | tối đa $K$ vòng | $4n+\ell$ (Thuật toán 03.12) | $K(4n+\ell)$ |
| *TrustRank* | tối đa $K$ vòng | $5n+\ell$, cộng $n$ cho bước *tập tin cậy* | $K(5n+\ell)+n$ |
| *so sánh* | $n$ trang | một phép chia–trừ | $n$ |

Tổng $K(9n+2\ell)+2n$ phép toán; bộ nhớ $24n$ byte cho $r^*$, $\rho$, $s$, cộng các véc-tơ làm việc của phép lặp.
:::

::: example Ví dụ 04.12 (Khối lượng rác trên đồ thị bảy trang)
**Dữ kiện.** PageRank $r^*$ của Ví dụ 04.2 và TrustRank $\rho$ của Ví dụ 04.10, cùng $\beta=4/5$.

**So sánh.**

| Trang | $r^*_i$ | $\rho_i$ | $\rho_i/r^*_i$ | $s_i$ |
|---|---|---|---|---|
| A | $3/29$ | $21/145$ | $7/5$ | $-2/5=-0{,}40$ |
| B, D | $19/203$ | $67/290$ | $469/190$ | $-279/190\approx-1{,}47$ |
| C | $19/203$ | $19/145$ | $7/5$ | $-2/5=-0{,}40$ |
| Y | $9/29$ | $38/261$ | $38/81$ | $43/81\approx0{,}53$ |
| $\mathrm P_1$, $\mathrm P_2$ | $31/203$ | $76/1305$ | $532/1395$ | $863/1395\approx0{,}62$ |

Chẳng hạn, hàng A: $\tfrac{21}{145}\cdot\tfrac{29}3=\tfrac{609}{435}=\tfrac75$; hàng Y: $\tfrac{38}{261}\cdot\tfrac{29}9=\tfrac{38}{81}$, và $1-\tfrac{38}{81}=\tfrac{43}{81}$.

**Kết quả.** Ba trang của cụm có $s_i>0$; bốn trang ban đầu có $s_i<0$. Ngưỡng $s_i>0$ đánh dấu đúng Y, $\mathrm P_1$, $\mathrm P_2$. A và C, bị ngưỡng TrustRank bắt nhầm, giờ có $s=-0{,}40$.
:::

![Đồ thị bảy trang với T = {B, D} và khối lượng rác: A, C −0,40; B, D −1,47; Y 0,53; P1, P2 0,62; cạnh bình luận C → Y tô cam.](img/lec-04/note-g4-cum-tin-cay.svg)

Hình đặt khối lượng rác lên đồ thị bảy trang: dấu của $s$ đổi đúng ở liên kết bình luận $\mathrm C\to\mathrm Y$.

Hàm `khoi_luong_rac` gọi lại `pagerank` của Bài 03 và `trustrank` của Mục 4.3:

```python fold
def khoi_luong_rac(G, T, beta, tau, K, mot=Fraction(1)):
    """KHỐI-LƯỢNG-RÁC: trả s với s_i = 1 - rho_i / r_i."""
    r, _ = pagerank(G, beta, tau, K, mot)                 # PageRank
    rho, _ = trustrank(G, T, beta, tau, K, mot)           # TrustRank
    return {i: 1 - rho[i] / r[i] for i in G}              # so sánh
```

::: proposition Mệnh đề 04.21 (Tổng có trọng số của khối lượng rác)
**Giả thiết.** $r^*$, $\rho$, $s$ như Định nghĩa 04.19.

**Kết luận.** $s_i\le1$ với mọi $i$, và $\sum_ir^*_is_i=0$. Do đó có ít nhất một trang với $s_i\le0$.
:::

::: proof
$\rho_i\ge0$ và $r^*_i>0$ nên $s_i=1-\rho_i/r^*_i\le1$. $r^*_is_i=r^*_i-\rho_i$, và $r^*$, $\rho$ đều là phân phối, nên $\sum_ir^*_is_i=1-1=0$. Nếu mọi $s_i>0$ thì tổng các số dương $r^*_is_i$ dương, mâu thuẫn. $\square$
:::

Chứng minh chỉ dùng việc $r^*$ và $\rho$ là phân phối, nên đẳng thức $\sum_ir^*_is_i=0$ đúng cả khi hai véc-tơ dùng hai hệ số khác nhau.

::: remark Nhận xét 04.22 (Cùng hệ số $\beta$)
Định nghĩa 04.19 dùng cùng $\beta$ cho $r^*$ và $\rho$. Khi $T=V$, $\rho=r^*$ và mọi $s_i=0$: không trang nào nghi vấn khi mọi trang được tin cậy. Với hai hệ số khác nhau, kết luận này sai. Trên đồ thị bốn trang với $T=V$, TrustRank với $\beta=4/5$ là $(9/28,19/84,19/84,19/84)$, còn điểm cố định của $M_0$, tức phép lặp không dịch chuyển ($\beta=1$), là $(1/3,2/9,2/9,2/9)$, nên $s_{\mathrm A}=1-\tfrac{27}{28}=\tfrac1{28}\ne0$.
:::

::: exercise Bài tập 04.4 (Khối lượng rác với một trang tin cậy; MMDS Bài 5.4.2(b), §5.4.6, tr.204)
Với tập tin cậy $\{\mathrm B\}$ và $\beta=4/5$ của Bài tập 04.3, tính khối lượng rác của mỗi trang, dùng PageRank với cùng $\beta=4/5$ và TrustRank của Bài tập 04.3.
:::

::: hint
PageRank của đồ thị bốn trang với $\beta=4/5$ có ở Ví dụ 03.11. Tính $\rho_i/r^*_i$ cho từng trang.
:::

::: solution
**Hai véc-tơ.** $r^*=(9/28,19/84,19/84,19/84)$ (Ví dụ 03.11) và $\rho=(66/245,263/735,116/735,158/735)$ (Bài tập 04.3).

**So sánh.**

| Trang | $r^*_i$ | $\rho_i$ | $s_i$ |
|---|---|---|---|
| A | $9/28$ | $66/245$ | $17/105\approx0{,}162$ |
| B | $19/84$ | $263/735$ | $-387/665\approx-0{,}582$ |
| C | $19/84$ | $116/735$ | $201/665\approx0{,}302$ |
| D | $19/84$ | $158/735$ | $33/665\approx0{,}050$ |

Chẳng hạn, $\rho_{\mathrm A}/r^*_{\mathrm A}=\tfrac{66}{245}\cdot\tfrac{28}9=\tfrac{88}{105}$, nên $s_{\mathrm A}=\tfrac{17}{105}$. B, trang tin cậy, có khối lượng rác âm. C có khối lượng rác lớn nhất vì B không trỏ tới C. Cả bốn giá trị gần 0 hơn gần 1, nên không trang nào nghi vấn.

**Kiểm tra lại.** $\sum_ir^*_is_i=\tfrac9{28}\cdot\tfrac{17}{105}+\tfrac{19}{84}\cdot\tfrac{-387+201+33}{665}=\tfrac{153}{2940}-\tfrac{153}{2940}=0$, đúng Mệnh đề 04.21.
:::

**Câu hỏi tự kiểm tra.**

1. Người kiểm nhầm Y là trang tốt, nên $T=\{\mathrm B,\mathrm D,\mathrm Y\}$ trên đồ thị bảy trang; khi đó $\rho_{\mathrm Y}=221/783$. Tính $s_{\mathrm Y}$ và so với Ví dụ 04.12.
2. Trong Ví dụ 04.12, $s_{\mathrm B}\approx-1{,}47<-1$. Điều đó có mâu thuẫn với Mệnh đề 04.21 không, và khi nào $s_i<-1$?
3. Người kiểm thử hai tập tin cậy trên Web với $n=10^9$, $\ell=10^{10}$, $K=86$. Gọi Thuật toán 04.20 hai lần tốn bao nhiêu phép toán, và bao nhiêu nếu PageRank chỉ tính một lần?

::: solution Lời giải câu hỏi tự kiểm tra
1. $\rho_{\mathrm Y}/r^*_{\mathrm Y}=\tfrac{221}{783}\cdot\tfrac{29}9=\tfrac{221}{243}$, nên $s_{\mathrm Y}=\tfrac{22}{243}\approx0{,}09$, so với $0{,}53$: Y nhận phần dịch chuyển trực tiếp và gần như hết nghi vấn. Cùng lúc, A và C có $s=1/15>0$, nên ngưỡng $s>0$ đánh dấu nhầm hai trang tốt.
2. Không. Mệnh đề 04.21 chỉ chặn trên, $s_i\le1$. $s_i<-1$ khi và chỉ khi $\rho_i>2r^*_i$; với B, $\rho_{\mathrm B}/r^*_{\mathrm B}=469/190\approx2{,}47$.
3. Mỗi lần gọi tốn $86\,(4n+\ell)+86\,(5n+\ell)+2n\approx1{,}204\cdot10^{12}+1{,}29\cdot10^{12}+2\cdot10^9\approx2{,}50\cdot10^{12}$, hai lần $\approx4{,}99\cdot10^{12}$. Tính PageRank một lần: $1{,}204\cdot10^{12}+2\,(1{,}29\cdot10^{12}+2\cdot10^9)\approx3{,}79\cdot10^{12}$.
:::

Khối lượng rác chỉ chỉ ra cụm khi $T$ thỏa giả thiết cách ly gần đúng, và mỗi tập tin cậy cần thêm một phép lặp TrustRank, $K(5n+\ell)$ phép toán.

<!-- note-topic-id: lec-04-topic-19 -->
## 6. Xếp hạng theo hai vai trò: HITS

Cho đồ thị $G$ với $n$ trang và $\ell$ liên kết, cần hai véc-tơ không âm $a$, $h$, mỗi véc-tơ tỷ lệ với tổng điểm của véc-tơ kia theo liên kết, bằng vài lượt duyệt danh sách liên kết. Trên đồ thị năm trang, lặp không chia các cặp lượt của Ví dụ 04.3 đưa điểm trung tâm của A lên 6, 29 rồi 139.

<!-- note-topic-id: lec-04-topic-20 -->
### 6.1 Ma trận kề và chuẩn hóa

::: definition Định nghĩa 04.23 (Ma trận kề, chuẩn hóa và hai vai trò)
Cho đồ thị $G=(V,E)$ với $n$ trang.

**Ma trận kề.** $L\in\{0,1\}^{n\times n}$ có $L_{ij}=1$ khi $i\to j$ và $L_{ij}=0$ khi không.

**Chuẩn hóa theo giá trị lớn nhất.** Với $z\in\mathbb R^n$, $z\ge0$ và $\max_iz_i>0$, đặt $N(z)=z/\max_iz_i$.

**Điểm uy tín và điểm trung tâm.** Một cặp véc-tơ không âm $(a,h)$ là cặp điểm uy tín và điểm trung tâm của $G$ khi
$$
a=N(L^{\mathsf T}h),\qquad h=N(La).
$$
:::

Thành phần $j$ của $L^{\mathsf T}h$ là $\sum_{i:\,i\to j}h_i$ và thành phần $i$ của $La$ là $\sum_{j:\,i\to j}a_j$, đúng hai tổng của bài toán. Sau $N$, phần tử lớn nhất của $a$ và của $h$ bằng 1. Trên đồ thị năm trang,
$$
L=\begin{pmatrix}0&1&1&1&0\\1&0&0&1&0\\0&0&0&0&1\\0&1&1&0&0\\0&0&0&0&0\end{pmatrix}.
$$

$L$ khác ma trận liên kết $M_0$ của Bài 03 ở hai chỗ. Thứ nhất, $(M_0)_{ij}=1/d_j$ khi $j\to i$, nên $M_0$ đặt nguồn ở cột, còn $L$ đặt nguồn ở hàng. Thứ hai, $L$ không chia cho bậc ra: trong PageRank, A chia điểm của mình làm ba phần cho B, C, D; trong HITS, A chuyển nguyên điểm trung tâm $h_{\mathrm A}$ tới mỗi trang trong ba trang đó.

Lặp ba lần cặp lượt của Ví dụ 04.3 từ điểm trung tâm $(1,1,1,1,1)$, sau lần thứ ba điểm uy tín là $(12,49,49,41,1)$ và điểm trung tâm là $(139,53,1,98,0)$. Chia cho phần tử lớn nhất được $(12/49,1,1,41/49,1/49)$ và $(1,53/139,1/139,98/139,0)$. Chuẩn hóa chỉ đổi thang đo; tỷ số giữa các trang giữ nguyên.

<!-- note-topic-id: lec-04-topic-21 -->
### 6.2 Ý tưởng và mã giả

HITS tương tự phép lặp lũy thừa của Thuật toán 03.6 nhưng khác ở ba chỗ:

- hai véc-tơ cập nhật xen kẽ thay cho một;
- mỗi liên kết chuyển nguyên điểm của nguồn, không chia cho bậc ra: $L$ thay cho $M_0$;
- sau mỗi lượt, phần tử lớn nhất của véc-tơ được đưa về 1, thay cho giữ tổng bằng 1.

Cả hai lượt duyệt cùng một danh sách liên kết: lượt uy tín cộng từ nguồn sang đích, lượt trung tâm cộng từ đích về nguồn.

::: algorithm Thuật toán 04.24 (HITS: HITS, LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM, CHUẨN-HÓA-MAX, ĐỘ-THAY-ĐỔI-MAX)
**Đầu vào.** Danh sách kề của $G$ như Thuật toán 03.6; ngưỡng $\tau>0$; số vòng tối đa $K\ge1$.

**Đầu ra.** Điểm trung tâm $h$, điểm uy tín $a$ và số vòng đã chạy.

**Giả thiết.** $G$ có ít nhất một liên kết.

**Các bước.**

- HITS($G$, $\tau$, $K$):
  1. *khởi tạo:* $h_i\leftarrow1$ với mọi trang $i$;
  2. với $t=0,1,\dots,K-1$:
     - *lượt uy tín:* $a\leftarrow$ CHUẨN-HÓA-MAX(LƯỢT-UY-TÍN($G$, $h$));
     - *lượt trung tâm:* $h'\leftarrow$ CHUẨN-HÓA-MAX(LƯỢT-TRUNG-TÂM($G$, $a$));
     - *đo thay đổi:* $\Delta\leftarrow$ ĐỘ-THAY-ĐỔI-MAX($h$, $h'$); $h\leftarrow h'$;
     - *dừng:* nếu $\Delta\le\tau$ thì trả $(h,a,t+1)$;
  3. trả $(h,a,K)$.
- LƯỢT-UY-TÍN($G$, $h$): $a_j\leftarrow0$ với mọi $j$; với mỗi liên kết $i\to j$: $a_j\leftarrow a_j+h_i$; trả $a$.
- LƯỢT-TRUNG-TÂM($G$, $a$): $h_i\leftarrow\sum_{j:\,i\to j}a_j$ với mọi $i$; trả $h$.
- CHUẨN-HÓA-MAX($z$): *chuẩn hóa:* $\mu\leftarrow\max_iz_i$; trả $z/\mu$.
- ĐỘ-THAY-ĐỔI-MAX($h$, $h'$): trả $\max_i\lvert h'_i-h_i\rvert$.

**Dừng.** Vòng lặp chạy nhiều nhất $K$ lần.

**Trường hợp biên.** Đồ thị không có liên kết cho $\mu=0$ ở lượt uy tín đầu tiên; giả thiết loại trường hợp này.

**Chi phí.** Một vòng, cùng mô hình với Thuật toán 04.4:

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| LƯỢT-UY-TÍN | $n$ trang, $\ell$ liên kết | một phép gán; một phép cộng | $n+\ell$ |
| LƯỢT-TRUNG-TÂM | $n$ trang, $\ell$ liên kết | một phép gán; một phép cộng | $n+\ell$ |
| *chuẩn hóa* (hai lần) | $n$ trang | một phép so sánh, một phép chia | $4n$ |
| *đo thay đổi* | $n$ trang | một phép trừ, một phép so sánh | $2n$ |

Mỗi vòng tốn $8n+2\ell$ phép toán; bộ nhớ $24n$ byte cho $h$, $a$, $h'$, cộng danh sách kề.
:::

![Một cạnh i → j trong hai lượt HITS: lượt uy tín cộng h_i vào a_j, lượt trung tâm cộng a_j mới vào h_i.](img/lec-04/dong-gop-hits.svg)

Lượt trung tâm dùng $a$ vừa chuẩn hóa ở cùng vòng, không dùng $a$ của vòng trước.

::: example Ví dụ 04.13 (Chạy tay hai vòng HITS trên đồ thị năm trang)
**Dữ kiện.** Đồ thị năm trang, thứ tự A, B, C, D, E; $\tau=10^{-3}$.

**Khởi tạo.** $h^0=(1,1,1,1,1)$.

**Vòng 1.** *Lượt uy tín:* mỗi trang nhận tổng $h$ của các trang trỏ tới nó, được $(1,2,2,2,1)$; *chuẩn hóa* chia cho 2. *Lượt trung tâm:* A được $1+1+1=3$, B được $\tfrac12+1=\tfrac32$, C được $\tfrac12$, D được $1+1=2$, E được 0; *chuẩn hóa* chia cho 3. *Đo thay đổi:* $\Delta_0=\lvert0-1\rvert=1$ ở trang E.

**Vòng 2.** *Lượt uy tín* từ $h^1$: A nhận từ B $\tfrac12$; B và C nhận từ A, D $1+\tfrac23=\tfrac53$; D nhận từ A, B $1+\tfrac12=\tfrac32$; E nhận từ C $\tfrac16$. *Chuẩn hóa* chia cho $\tfrac53$. *Lượt trung tâm:* A được $1+1+\tfrac9{10}=\tfrac{29}{10}$; *chuẩn hóa* chia cho $\tfrac{29}{10}$.

| Lượt | trước chuẩn hóa | sau chuẩn hóa |
|---|---|---|
| uy tín, vòng 1 | $(1,2,2,2,1)$ | $a^1=(1/2,1,1,1,1/2)$ |
| trung tâm, vòng 1 | $(3,3/2,1/2,2,0)$ | $h^1=(1,1/2,1/6,2/3,0)$ |
| uy tín, vòng 2 | $(1/2,5/3,5/3,3/2,1/6)$ | $a^2=(3/10,1,1,9/10,1/10)$ |
| trung tâm, vòng 2 | $(29/10,6/5,1/10,2,0)$ | $h^2=(1,12/29,1/29,20/29,0)$ |

*Đo thay đổi:* $\Delta_1=\lvert\tfrac1{29}-\tfrac16\rvert=\tfrac{23}{174}\approx0{,}13>\tau$ ở trang C.

**Kết quả.** A là trang trung tâm lớn nhất; B và C là hai trang uy tín lớn nhất. Điểm trung tâm của C giảm vì C chỉ trỏ tới E, trang có điểm uy tín nhỏ.

**Vòng thứ ba.** $a^3=(12/49,1,1,41/49,1/49)$ và $h^3=(1,53/139,1/139,98/139,0)$, đúng các tỷ số của phép lặp không chuẩn hóa ở Mục 6.1.
:::

E là nút cụt nhưng không cản phép lặp: E chỉ có điểm trung tâm 0. Bản số thực với $\tau=10^{-3}$ dừng sau 7 vòng.

<!-- note-topic-id: lec-04-topic-22 -->
### 6.3 Cài đặt

Năm hàm dưới đây cài Thuật toán 04.24 với cùng tên hàm con. Cả hai lượt duyệt từ điển `G` theo nguồn, nên không cần lập danh sách liên kết ngược.

```python fold
def luot_uy_tin(G, h):
    """LƯỢT-UY-TÍN: a_j = tổng h_i trên các liên kết i -> j."""
    a = {j: 0 for j in G}
    for i, dich in G.items():
        for j in dich:
            a[j] += h[i]
    return a


def luot_trung_tam(G, a):
    """LƯỢT-TRUNG-TÂM: h_i = tổng a_j trên các liên kết i -> j."""
    return {i: sum(a[j] for j in dich) for i, dich in G.items()}


def chuan_hoa_max(z):
    """CHUẨN-HÓA-MAX: chia mọi thành phần cho thành phần lớn nhất (cần mu > 0)."""
    mu = max(z.values())
    return {i: z_i / mu for i, z_i in z.items()}


def do_thay_doi_max(h, h_moi):
    """ĐỘ-THAY-ĐỔI-MAX: max_i |h'_i - h_i|."""
    return max(abs(h_moi[i] - h[i]) for i in h)


def hits(G, tau, K, mot=Fraction(1)):
    """HITS: trả (h, a, số vòng đã chạy)."""
    h = {i: mot for i in G}                                  # khởi tạo
    for t in range(K):
        a = chuan_hoa_max(luot_uy_tin(G, h))                 # lượt uy tín
        h_moi = chuan_hoa_max(luot_trung_tam(G, a))          # lượt trung tâm
        delta = do_thay_doi_max(h, h_moi)                    # đo thay đổi
        h = h_moi
        if delta <= tau:                                     # dừng
            return h, a, t + 1
    return h, a, K
```

Gọi `hits(G, 0, 2)` trên đồ thị năm trang trả `h` có B bằng `Fraction(12, 29)` và `a` có D bằng `Fraction(9, 10)`, như Ví dụ 04.13.

::: remark Nhận xét 04.25 (Trong thực hành)
- Kleinberg chạy HITS khi xử lý truy vấn, trên một đồ thị con: 200 trang đứng đầu của một máy tìm kiếm văn bản, mọi trang chúng trỏ tới và tối đa 50 trang trỏ tới mỗi trang đó, tổng cộng khoảng 1000–5000 trang; mỗi véc-tơ được chuẩn hóa để tổng bình phương bằng 1 (Kleinberg 1999, §2–3).
- Hàm `hits` của NetworkX mặc định chia mỗi véc-tơ cho tổng của nó. Hai cách chuẩn hóa chỉ khác nhau một hệ số dương, nên cho cùng thứ tự trang (tài liệu NetworkX, `networkx.hits`).
- Hàm `luot_uy_tin` đẩy (push) điểm từ nguồn sang đích, nên chỉ cần danh sách kề theo nguồn. Một hệ cho mỗi nút kéo (pull) điểm từ các nút trỏ tới nó cần thêm chỉ mục theo chiều ngược; thủ tục HITS của Neo4j cần chỉ mục này (tài liệu Neo4j, "HITS").
:::

<!-- note-topic-id: lec-04-topic-23 -->
### 6.4 Tính đúng, giới hạn và chi phí

Ký hiệu $h^0=\mathbf 1$, và $a^t$, $h^t$ là $a$, $h$ sau vòng thứ $t$ của Thuật toán 04.24, tức $a^{t+1}=N(L^{\mathsf T}h^t)$ và $h^{t+1}=N(La^{t+1})$.

::: proposition Mệnh đề 04.26 (Phép chuẩn hóa luôn xác định)
**Giả thiết.** $\ell\ge1$; $h^0=\mathbf 1$; số học chính xác.

**Kết luận.** Với mọi $t\ge1$:

- (a) $L^{\mathsf T}h^{t-1}$ và $La^t$ có phần tử lớn nhất dương, nên mọi phép chia của CHUẨN-HÓA-MAX xác định;
- (b) $a^t_j>0$ với mọi trang $j$ có liên kết vào, và $h^t_i>0$ với mọi trang $i$ có liên kết ra;
- (c) $a^t\ge0$, $h^t\ge0$, và phần tử lớn nhất của mỗi véc-tơ bằng 1.
:::

::: proof
Ta chứng minh bằng quy nạp mệnh đề $P(t)$: $h^t\ge0$ và $h^t_i>0$ với mọi trang $i$ có liên kết ra. $P(0)$ đúng vì $h^0=\mathbf 1$.

**Lượt uy tín.** Giả sử $P(t)$. Mọi số hạng của $(L^{\mathsf T}h^t)_j=\sum_{i\to j}h^t_i$ không âm. Nếu $j$ có liên kết vào $i\to j$ thì $i$ có liên kết ra, nên $(L^{\mathsf T}h^t)_j\ge h^t_i>0$. $G$ có ít nhất một liên kết, nên phần tử lớn nhất dương; $a^{t+1}$ xác định, không âm, có phần tử lớn nhất 1 và dương ở mọi trang có liên kết vào.

**Lượt trung tâm.** Nếu $i$ có liên kết ra $i\to j$ thì $j$ có liên kết vào, nên $(La^{t+1})_i\ge a^{t+1}_j>0$. Do đó phần tử lớn nhất của $La^{t+1}$ dương, $h^{t+1}$ xác định, không âm, có phần tử lớn nhất 1, và $P(t+1)$ đúng. $\square$
:::

::: lemma Bổ đề 04.27 (Hướng của $h^t$)
**Giả thiết.** Như Mệnh đề 04.26.

**Kết luận.** Với mọi $t\ge1$, $h^t=N\big((LL^{\mathsf T})^th^0\big)$.
:::

::: proof
**Chuẩn hóa bỏ qua hệ số dương.** Với $z\ge0$ có phần tử lớn nhất dương và $\alpha>0$, $N(\alpha z)=\alpha z/(\alpha\max_iz_i)=N(z)$.

**Quy nạp.** Ta chứng minh $h^t=\alpha_t(LL^{\mathsf T})^th^0$ với một số $\alpha_t>0$; với $t=0$, $\alpha_0=1$. Giả sử điều đó đúng với $t$. Theo Mệnh đề 04.26(a), $a^{t+1}=L^{\mathsf T}h^t/\mu_t$ và $h^{t+1}=La^{t+1}/\mu'_t$ với $\mu_t,\mu'_t>0$, nên $h^{t+1}=\tfrac{\alpha_t}{\mu_t\mu'_t}(LL^{\mathsf T})^{t+1}h^0$.

**Kết luận.** Với $t\ge1$, $h^t$ có phần tử lớn nhất 1, nên $h^t=N(h^t)=N\big((LL^{\mathsf T})^th^0\big)$. $\square$
:::

Theo Bổ đề 04.27, HITS là phép lặp lũy thừa trên ma trận đối xứng $LL^{\mathsf T}$, chuẩn hóa sau mỗi vòng. Phần tử $(i,k)$ của $LL^{\mathsf T}$ là số trang mà cả $i$ và $k$ cùng trỏ tới. Thuật toán 04.24 không lập $LL^{\mathsf T}$, vì ma trận này có thể dày hơn $L$ nhiều; nhân lần lượt với $L^{\mathsf T}$ và $L$ chỉ duyệt $\ell$ liên kết hai lần (MMDS, §5.5.2, tr.206). Tại một giới hạn $(a,h)$, $h$ tỷ lệ dương với $La$ và $a$ tỷ lệ dương với $L^{\mathsf T}h$, nên $h$ tỷ lệ dương với $LL^{\mathsf T}h$: $h$ là một véc-tơ riêng của $LL^{\mathsf T}$.

::: theorem Định lý 04.28 (Giới hạn của HITS)
**Giả thiết.** Như Mệnh đề 04.26; $LL^{\mathsf T}$ có các trị riêng $\lambda_1>\lambda_2\ge\dots\ge\lambda_n\ge0$, tức trị riêng lớn nhất là đơn, với một cơ sở trực chuẩn gồm các véc-tơ riêng $\psi_1,\dots,\psi_n$.

**Kết luận.**

- (a) Có thể chọn dấu để $\psi_1\ge0$; khi đó $\gamma_1=\psi_1^{\mathsf T}h^0>0$.
- (b) $h^t\to h^*=N(\psi_1)$ và $a^t\to a^*=N(L^{\mathsf T}\psi_1)$ khi $t\to\infty$.
- (c) $LL^{\mathsf T}h^*=\lambda_1h^*$, $L^{\mathsf T}La^*=\lambda_1a^*$, $a^*=N(L^{\mathsf T}h^*)$ và $h^*=N(La^*)$.
:::

::: proof
Ta khai triển $h^0$ theo cơ sở véc-tơ riêng của $LL^{\mathsf T}$ và chia cho $\lambda_1^t$; mọi số hạng trừ số hạng đầu tiến về 0.

**Khai triển.** $LL^{\mathsf T}$ đối xứng và $x^{\mathsf T}LL^{\mathsf T}x=\lVert L^{\mathsf T}x\rVert_2^2\ge0$, nên các trị riêng thực, không âm. Viết $h^0=\sum_i\gamma_i\psi_i$ với $\gamma_i=\psi_i^{\mathsf T}h^0$; khi đó $(LL^{\mathsf T})^th^0=\sum_i\gamma_i\lambda_i^t\psi_i$.

**Trị riêng lớn nhất dương.** Với một liên kết $i\to j$, $(LL^{\mathsf T})_{ii}=d_i\ge1$. Vết của $LL^{\mathsf T}$, bằng tổng các trị riêng, ít nhất bằng 1, nên $\lambda_1>0$.

**Véc-tơ riêng không âm.** Với $\lVert z\rVert_2=1$ và $z=\sum_i\xi_i\psi_i$, $z^{\mathsf T}LL^{\mathsf T}z=\sum_i\lambda_i\xi_i^2\le\lambda_1$, dấu bằng khi và chỉ khi $\xi_i=0$ với mọi $i\ge2$. Gọi $\lvert\psi_1\rvert$ là véc-tơ trị tuyệt đối. Mọi phần tử của $LL^{\mathsf T}$ không âm, nên $\lvert\psi_1\rvert^{\mathsf T}LL^{\mathsf T}\lvert\psi_1\rvert\ge\psi_1^{\mathsf T}LL^{\mathsf T}\psi_1=\lambda_1$. Vì $\lVert\lvert\psi_1\rvert\rVert_2=1$, dấu bằng xảy ra, nên $\lvert\psi_1\rvert=\pm\psi_1$; chọn dấu để $\psi_1=\lvert\psi_1\rvert\ge0$. $\psi_1\ne0$ và $h^0=\mathbf 1$, nên $\gamma_1=\sum_i\psi_{1,i}>0$. Đó là (a).

**Giới hạn của $h$.** Chia cho $\lambda_1^t$:
$$
\frac{(LL^{\mathsf T})^th^0}{\lambda_1^t}=\gamma_1\psi_1+\sum_{i\ge2}\gamma_i\Big(\frac{\lambda_i}{\lambda_1}\Big)^t\psi_i\longrightarrow\gamma_1\psi_1,
$$
vì $0\le\lambda_i/\lambda_1<1$ khi $i\ge2$. Theo Bổ đề 04.27, $h^t=N\big((LL^{\mathsf T})^th^0/\lambda_1^t\big)$. $N$ liên tục tại mọi véc-tơ có phần tử lớn nhất dương, nên $h^t\to N(\gamma_1\psi_1)=N(\psi_1)$.

**Giới hạn của $a$.** $L^{\mathsf T}\psi_1\ge0$ và $\lVert L^{\mathsf T}\psi_1\rVert_2^2=\psi_1^{\mathsf T}LL^{\mathsf T}\psi_1=\lambda_1>0$, nên $L^{\mathsf T}h^*$ có phần tử lớn nhất dương. $a^{t+1}=N(L^{\mathsf T}h^t)$ và tính liên tục cho $a^t\to N(L^{\mathsf T}h^*)=N(L^{\mathsf T}\psi_1)$. Đó là (b).

**Phương trình tại giới hạn.** $h^*$ là bội dương của $\psi_1$, nên $LL^{\mathsf T}h^*=\lambda_1h^*$. Đặt $\phi=L^{\mathsf T}\psi_1$; $L^{\mathsf T}L\phi=L^{\mathsf T}(\lambda_1\psi_1)=\lambda_1\phi$, và $a^*$ là bội dương của $\phi$. $La^*$ là bội dương của $L\phi=\lambda_1\psi_1$, nên $N(La^*)=h^*$. Đó là (c). $\square$
:::

::: example Ví dụ 04.14 (Giới hạn trên đồ thị năm trang)
**Dữ kiện.** Đồ thị năm trang với $L$ của Mục 6.1. A và D cùng trỏ tới B, C, nên phần tử (A, D) bằng 2:
$$
LL^{\mathsf T}=\begin{pmatrix}3&1&0&2&0\\1&2&0&0&0\\0&0&1&0&0\\2&0&0&2&0\\0&0&0&0&0\end{pmatrix}.
$$

**Lập hệ.** $LL^{\mathsf T}h=\nu h$ cho $\nu h_{\mathrm C}=h_{\mathrm C}$, $\nu h_{\mathrm E}=0$, $\nu h_{\mathrm B}=h_{\mathrm A}+2h_{\mathrm B}$, $\nu h_{\mathrm D}=2h_{\mathrm A}+2h_{\mathrm D}$, $\nu h_{\mathrm A}=3h_{\mathrm A}+h_{\mathrm B}+2h_{\mathrm D}$. Với $\nu\notin\{0,1,2\}$: $h_{\mathrm C}=h_{\mathrm E}=0$, $h_{\mathrm B}=h_{\mathrm A}/(\nu-2)$, $h_{\mathrm D}=2h_{\mathrm A}/(\nu-2)$.

**Trị riêng lớn nhất.** Thế vào hàng A và chia cho $h_{\mathrm A}\ne0$: $\nu=3+5/(\nu-2)$, tức $\nu^2-5\nu+1=0$. Nghiệm lớn là
$$
\lambda_1=\frac{5+\sqrt{21}}2\approx4{,}791 .
$$
Các trị riêng khác là $2$, $1$, $(5-\sqrt{21})/2$ và $0$, nên $\lambda_1$ đơn; với $\nu=2$, $1$, $0$, các véc-tơ riêng là $(0,-2,0,1,0)$, $e_{\mathrm C}$ và $e_{\mathrm E}$.

**Giới hạn.** Với $h_{\mathrm A}=1$, $\lambda_1-2=(1+\sqrt{21})/2$:
$$
\begin{aligned}
h^*&=\Big(1,\frac{\sqrt{21}-1}{10},0,\frac{\sqrt{21}-1}5,0\Big)\approx(1;\,0{,}358;\,0;\,0{,}717;\,0),\\
a^*&=\Big(\frac{5-\sqrt{21}}2,1,1,\frac{\sqrt{21}-3}2,0\Big)\approx(0{,}209;\,1;\,1;\,0{,}791;\,0).
\end{aligned}
$$
$a^*$ tính từ $L^{\mathsf T}h^*$: B và C nhận $1+h^*_{\mathrm D}$, lớn nhất; A nhận $h^*_{\mathrm B}$; D nhận $1+h^*_{\mathrm B}$; E nhận $h^*_{\mathrm C}=0$.

**Kiểm tra lại.** Hàng A: $3+0{,}358+2\cdot0{,}717=4{,}792\approx\lambda_1$. $h^3$ của Ví dụ 04.13, $(1;\,0{,}381;\,0{,}007;\,0{,}705;\,0)$, đã gần $h^*$.
:::

Điểm uy tín và điểm trung tâm cho hai thứ tự khác nhau: A có điểm trung tâm lớn nhất là 1 nhưng điểm uy tín chỉ $0{,}209$.

::: example Ví dụ 04.15 (Trị riêng lớn nhất không đơn)
**Dữ kiện.** Bốn trang A, B, C, D chỉ có hai liên kết $\mathrm A\to\mathrm B$ và $\mathrm C\to\mathrm D$; $LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$, có $\lambda_1=\lambda_2=1$.

**Hai véc-tơ khởi tạo.** Từ $h^0=(1,1,1,1)$, $h^1=(1,0,1,0)$ và dãy dừng ở đó. Từ $h^0=(1,1,1/2,1)$, $h^1=(1,0,1/2,0)$ và dãy cũng dừng ở đó.

**Kết quả.** Giới hạn phụ thuộc véc-tơ khởi tạo: giả thiết "$\lambda_1$ đơn" của Định lý 04.28 không bỏ được. Thuật toán 04.24 luôn bắt đầu từ $\mathbf 1$ nên trả một kết quả xác định, nhưng kết quả đó coi hai thành phần ngang nhau chỉ vì véc-tơ khởi tạo.
:::

::: proposition Mệnh đề 04.29 (Chi phí một vòng HITS)
**Giả thiết.** Như Thuật toán 04.24.

**Kết luận.** Một vòng tốn $8n+2\ell$ phép toán và $24n$ byte bộ nhớ ngoài danh sách kề, gấp đôi số phép toán $4n+\ell$ của một vòng PageRank (Thuật toán 03.12).
:::

::: proof
Tổng cột "Đóng góp" của bảng chi phí trong Thuật toán 04.24: hai lượt $2(n+\ell)$, hai lần chuẩn hóa $4n$, đo thay đổi $2n$. $\square$
:::

Khác Định lý 04.6, HITS không có hệ số co chọn trước, và $\Delta$ nhỏ không cho cận sai số. Trên đồ thị năm trang, $\max_i\lvert h^t_i-h^*_i\rvert$ là $0{,}167$, $0{,}056$, $0{,}023$ sau vòng 1, 2, 3; từ đó mỗi vòng nhân sai số với khoảng $0{,}42$, gần tỷ số $\lambda_2/\lambda_1=5-\sqrt{21}\approx0{,}417$.

::: exercise Bài tập 04.5 (HITS trên đồ thị bốn trang; MMDS Bài 5.5.1, §5.5.3, tr.208)
Tính hai điểm HITS của mỗi trang trong đồ thị bốn trang: chạy hai vòng của Thuật toán 04.24, rồi tìm giới hạn bằng hệ $LL^{\mathsf T}h=\nu h$ như Ví dụ 04.14, với bốn chữ số thập phân.
:::

::: hint
Mỗi trang của đồ thị bốn trang có đúng hai liên kết vào. Ở phần giới hạn, biểu diễn $h_{\mathrm B}$, $h_{\mathrm C}$, $h_{\mathrm D}$ theo $h_{\mathrm A}$ và $\nu$; phương trình bậc ba thu được đổi dấu trên $[4,5]$.
:::

::: solution
**Vòng 1.** $L^{\mathsf T}\mathbf 1=(2,2,2,2)$, nên $a^1=(1,1,1,1)$. $La^1$ là số liên kết ra: $(3,2,1,2)$, nên $h^1=(1,2/3,1/3,2/3)$.

**Vòng 2.** Uy tín thô: A có $h_{\mathrm B}+h_{\mathrm C}=\tfrac23+\tfrac13=1$; B, C và D đều có $\tfrac53$. Chia cho $\tfrac53$: $a^2=(3/5,1,1,1)$. A trỏ tới B, C, D: 3; B tới A, D: $\tfrac85$; C tới A: $\tfrac35$; D tới B, C: 2. Chia cho 3: $h^2=(1,8/15,1/5,2/3)$.

**Hệ phương trình.**
$$
LL^{\mathsf T}=\begin{pmatrix}3&1&0&2\\1&2&1&0\\0&1&1&0\\2&0&0&2\end{pmatrix}.
$$
Hàng C và D cho $h_{\mathrm C}=h_{\mathrm B}/(\nu-1)$ và $h_{\mathrm D}=2h_{\mathrm A}/(\nu-2)$; hàng B cho $h_{\mathrm B}=h_{\mathrm A}(\nu-1)/(\nu^2-3\nu+1)$. Thế vào hàng A và khử mẫu được $\nu(\nu^3-8\nu^2+17\nu-8)=0$, đúng đa thức đặc trưng $\nu^4-8\nu^3+17\nu^2-8\nu$ của $LL^{\mathsf T}$.

**Trị riêng lớn nhất.** $f(\nu)=\nu^3-8\nu^2+17\nu-8$ có $f(4)=-4<0$, $f(5)=2>0$; chia đôi trên $[4,5]$ cho $\lambda_1\approx4{,}8136$. Hai nghiệm còn lại xấp xỉ $2{,}5293$ và $0{,}6571$, nên $\lambda_1$ đơn và Định lý 04.28 áp dụng được.

**Giới hạn.** Với $h_{\mathrm A}=1$: $h_{\mathrm D}=2/(\lambda_1-2)\approx0{,}7108$, $h_{\mathrm B}\approx3{,}8136/9{,}7300\approx0{,}3919$, $h_{\mathrm C}=h_{\mathrm B}/(\lambda_1-1)\approx0{,}1028$. $L^{\mathsf T}h^*=(0{,}4947;\,1{,}7108;\,1{,}7108;\,1{,}3919)$, chia cho $1{,}7108$:
$$
h^*\approx(1;\,0{,}3919;\,0{,}1028;\,0{,}7108),\qquad a^*\approx(0{,}2892;\,1;\,1;\,0{,}8136).
$$

**Kiểm tra lại.** Hàng A: $3+0{,}3919+2\cdot0{,}7108=4{,}8135\approx\lambda_1$. Theo Bổ đề 04.27, $h^2=N\big((LL^{\mathsf T})^2\mathbf 1\big)$: $LL^{\mathsf T}\mathbf 1=(6,4,2,4)$, $LL^{\mathsf T}(6,4,2,4)=(30,16,6,20)$, chia cho 30 được $(1,8/15,1/5,2/3)$.
:::

**Câu hỏi tự kiểm tra.**

1. Bỏ liên kết $\mathrm C\to\mathrm E$ khỏi đồ thị năm trang. Tính $h^1$ của Thuật toán 04.24.
2. Thêm liên kết $\mathrm E\to\mathrm A$ vào đồ thị năm trang. Tính $h^1$; E còn có điểm trung tâm 0 không?
3. Theo Bổ đề 04.27, tính $h^2$ của Ví dụ 04.13 từ $(LL^{\mathsf T})^2\mathbf 1$, với $LL^{\mathsf T}$ của Ví dụ 04.14.

::: solution Lời giải câu hỏi tự kiểm tra
1. Điểm uy tín thô là $(1,2,2,2,0)$: E không còn nguồn. $a^1=(1/2,1,1,1,0)$. Lượt trung tâm cho A $3$, B $\tfrac12+1=\tfrac32$, C $0$, D $2$, E $0$; chia cho 3: $h^1=(1,1/2,0,2/3,0)$.
2. Điểm uy tín thô là $(2,2,2,2,1)$: A có thêm nguồn E. $a^1=(1,1,1,1,1/2)$. Lượt trung tâm cho A $3$, B $2$, C $\tfrac12$, D $2$, E $1$; chia cho 3: $h^1=(1,2/3,1/6,2/3,1/3)$. E có điểm trung tâm $1/3>0$ vì E không còn là nút cụt.
3. $LL^{\mathsf T}\mathbf 1=(6,3,1,4,0)$, là tổng các hàng. $LL^{\mathsf T}(6,3,1,4,0)=(18+3+8,\,6+6,\,1,\,12+8,\,0)=(29,12,1,20,0)$; chia cho 29: $h^2=(1,12/29,1/29,20/29,0)$, đúng Ví dụ 04.13.
:::

<!-- note-topic-id: lec-04-topic-24 -->
<!-- note-collapsed -->
## Đọc thêm: Tốc độ hội tụ của HITS

Trên đồ thị năm trang, sai số của $h^t$ giảm khoảng $0{,}42$ lần mỗi vòng, gần tỷ số $\lambda_2/\lambda_1$. Cận sau đúng cả khi trị riêng lớn nhất không đơn. Đặt $\hat h^0=h^0/\lVert h^0\rVert_2$, $\hat\gamma_i=\psi_i^{\mathsf T}\hat h^0$ và $z_t=(LL^{\mathsf T})^t\hat h^0/\lVert(LL^{\mathsf T})^t\hat h^0\rVert_2$.

::: theorem Định lý 04.30 (Phép lặp lũy thừa với khoảng cách trị riêng)
**Giả thiết.** $LL^{\mathsf T}$ có các trị riêng $\lambda_1\ge\dots\ge\lambda_n\ge0$, $\lambda_1>0$, với cơ sở trực chuẩn véc-tơ riêng $\psi_1,\dots,\psi_n$; $\lvert\hat\gamma_1\rvert\ge\eta>0$; $0<\kappa<1$; $W$ là không gian sinh bởi các $\psi_i$ có $\lambda_i>\kappa\lambda_1$.

**Kết luận.** Với mọi $t\ge1$, thành phần của $z_t$ vuông góc với $W$ có độ dài không quá $\kappa^t/\eta$. Khi $\lambda_1>\lambda_2>0$ và $\kappa=\lambda_2/\lambda_1$, $W$ là đường thẳng sinh bởi $\psi_1$.
:::

::: proof
**Cận dưới của độ dài.** Các $\psi_i$ trực chuẩn và $\sum_i\hat\gamma_i^2=1$, nên $\lVert(LL^{\mathsf T})^t\hat h^0\rVert_2^2=\sum_i\hat\gamma_i^2\lambda_i^{2t}\ge\eta^2\lambda_1^{2t}$.

**Cận trên của phần vuông góc.** Thành phần vuông góc với $W$ là $\sum_{i:\,\lambda_i\le\kappa\lambda_1}\hat\gamma_i\lambda_i^t\psi_i$, có bình phương độ dài không quá $\kappa^{2t}\lambda_1^{2t}\sum_i\hat\gamma_i^2=\kappa^{2t}\lambda_1^{2t}$.

**Tỷ số.** Chia căn bậc hai của cận trên cho căn bậc hai của cận dưới được $\kappa^t/\eta$. Khi $\lambda_1>\lambda_2>0$ và $\kappa=\lambda_2/\lambda_1$, chỉ $\lambda_1$ lớn hơn $\kappa\lambda_1$. $\square$
:::

Cận giảm theo cấp số nhân với công bội $\kappa$, và $W$ phụ thuộc $\kappa$. Hằng số $1/\eta$ đo mức véc-tơ khởi tạo lệch khỏi $\psi_1$. Khi trị riêng lớn nhất là bội, gọi $\lambda'$ là trị riêng lớn nhất nhỏ hơn $\lambda_1$; với mọi $\kappa\in(0,1)$ thỏa $\lambda'\le\kappa\lambda_1$, $W$ là không gian riêng của $\lambda_1$: phép lặp đưa $z_t$ về không gian đó, nhưng vị trí trong không gian do $h^0$ quyết định, như Ví dụ 04.15, nơi $\lambda'=0$ và mọi $\kappa\in(0,1)$ đều dùng được.

::: example Ví dụ 04.16 (Số vòng trên đồ thị năm trang)
**Dữ kiện.** $\lambda_1=(5+\sqrt{21})/2$, $\lambda_2=2$ (Ví dụ 04.14), $h^0=\mathbf 1$.

**Hằng số.** $\kappa=\lambda_2/\lambda_1=5-\sqrt{21}\approx0{,}4174$. Véc-tơ riêng đơn vị $\psi_1\approx(0{,}7805;\,0{,}2796;\,0;\,0{,}5592;\,0)$ và $\hat h^0=\mathbf 1/\sqrt5$ cho $\eta=\psi_1^{\mathsf T}\hat h^0\approx0{,}7242$.

**Số vòng.** $\kappa^t/\eta\le10^{-3}$ khi $t\ge\ln(0{,}7242\cdot10^{-3})/\ln0{,}4174\approx8{,}3$, nên 9 vòng đủ để thành phần của $z_t$ vuông góc với $\psi_1$ không quá $10^{-3}$.

**Kiểm tra lại.** $\kappa^9/\eta\approx5{,}3\cdot10^{-4}\le10^{-3}$ và $\kappa^8/\eta\approx1{,}27\cdot10^{-3}$. Thành phần vuông góc thật sau 9 vòng là khoảng $1{,}1\cdot10^{-4}$.
:::

<!-- note-topic-id: lec-04-topic-25 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 04.1 (Mười sáu véc-tơ chủ đề cho một tỷ trang)
**Bài toán.** Một máy tìm kiếm xếp hạng theo chủ đề cho Web $n=10^9$ trang, $\ell=10^{10}$ liên kết, với $k=16$ chủ đề cấp một của DMOZ; mỗi truy vấn có khoảng $c=1000$ trang ứng viên.

**Mô hình và giả thiết.** $\beta=4/5$; mọi véc-tơ dùng cùng $\beta$ và cùng quy tắc bù nút cụt theo $u$, như Mệnh đề 04.8 cần; mỗi véc-tơ chạy $K=86$ vòng, đủ cho sai số $10^{-8}$ theo Mệnh đề 04.7.

**Áp dụng và chi phí.**

- Tính trước: $16\cdot86\cdot(5n+\ell)\approx2{,}06\cdot10^{13}$ phép toán, một lần. Nếu mỗi vòng là một công việc MapReduce như Thuật toán 03.21, pha này gồm $16\cdot86=1376$ công việc.
- Mỗi truy vấn: $c(2k-1)=1000\cdot31=31\,000$ phép toán cho bước *ghép* (Mệnh đề 04.10).

**Giới hạn.** Truy vấn chỉ nhận được phân phối dịch chuyển dạng $\sum_qw_qv_q$; sở thích hẹp hơn 16 chủ đề không biểu diễn được.
:::

::: application Tình huống 04.2 (Khối lượng rác với hai tập tin cậy)
**Bài toán.** Trên đồ thị bảy trang, người kiểm có thể xác nhận một trang (B) hay hai trang (B, D). Chọn trang nghi vấn bằng khối lượng rác trong cả hai trường hợp.

**Mô hình và giả thiết.** $\beta=4/5$ cho cả PageRank và TrustRank; B và D không có ô bình luận, nên giả thiết cách ly gần đúng thỏa.

**Áp dụng và chi phí.**

| Trang | $s$ với $T=\{\mathrm B\}$ | $s$ với $T=\{\mathrm B,\mathrm D\}$ |
|---|---|---|
| A | $-23/35\approx-0{,}66$ | $-0{,}40$ |
| B | $-224/95\approx-2{,}36$ | $-1{,}47$ |
| C | $-21/95\approx-0{,}22$ | $-0{,}40$ |
| D | $-79/95\approx-0{,}83$ | $-1{,}47$ |
| Y | $335/567\approx0{,}59$ | $43/81\approx0{,}53$ |
| $\mathrm P_1$, $\mathrm P_2$ | $931/1395\approx0{,}67$ | $863/1395\approx0{,}62$ |

Ngưỡng $s>0$ đánh dấu đúng Y, $\mathrm P_1$, $\mathrm P_2$ trong cả hai trường hợp. PageRank không phụ thuộc $T$ nên chỉ tính một lần; mỗi tập tin cậy cần thêm một phép lặp TrustRank. Hai tập tin cậy tốn ba phép lặp, $K(4n+\ell)+2\big(K(5n+\ell)+2n\big)$ phép toán.

**Giới hạn.** Thêm D vào $T$ làm $s$ của các trang trong cụm giảm, nhưng không đổi dấu. Với $T=\{\mathrm B\}$, TrustRank của Y là $8/63\approx0{,}127$, vẫn trên C ($4/35\approx0{,}114$): ngưỡng TrustRank vẫn bắt nhầm C.
:::

::: application Tình huống 04.3 (Tập tin cậy chứa trang có ô bình luận)
**Bài toán.** Người kiểm chọn $T=\{\mathrm C\}$ trên đồ thị bảy trang, vì nội dung của C tốt. C có ô bình luận chứa liên kết $\mathrm C\to\mathrm Y$.

**Mô hình và giả thiết.** Giả thiết cách ly gần đúng **bị vi phạm**: một trang tin cậy trỏ thẳng tới trang đích. Trang cho phép người dùng đăng liên kết không được đưa vào tập tin cậy (Mục 4.2).

**Áp dụng và chi phí.** TrustRank cho Y $74/261\approx0{,}284$, cao nhất đồ thị, trên cả C ($37/145\approx0{,}255$). Khối lượng rác:

- B, D: $39/95\approx0{,}41$;
- $\mathrm P_1$, $\mathrm P_2$: $359/1395\approx0{,}26$;
- Y: $7/81\approx0{,}09$;
- A: $-0{,}20$; C: $-164/95\approx-1{,}73$.

Hai trang tốt B, D đứng đầu thứ tự nghi vấn.

Chi phí giống Thuật toán 04.20 với một tập tin cậy: $K(9n+2\ell)+2n$ phép toán.

**Giới hạn.** Mệnh đề 04.17 vẫn đúng vì C không thuộc cụm, nhưng $x_\rho=\tfrac45\cdot\tfrac12\cdot\tfrac{37}{145}=\tfrac{74}{725}$ lớn: C trỏ thẳng tới Y. Cách sửa là loại khỏi $T$ các trang có nội dung do người dùng đăng, như các trang có liên kết gắn `ugc` (Mục 1.2).
:::

<!-- note-topic-id: lec-04-topic-26 -->
## Tóm tắt chương

- PageRank theo chủ đề đổi phần dịch chuyển $(1-\beta)u$ thành $(1-\beta)v$, giữ phần bù nút cụt theo $u$; $F_v$ giữ phân phối, co với hệ số $\beta$ và có điểm cố định duy nhất $r^*_v$ (Định nghĩa 04.1, Mệnh đề 04.3, Định lý 04.6). Trên bốn trang với $S=\{\mathrm B,\mathrm D\}$, $r^*_v=(9/35,59/210,19/105,59/210)$.
- Thuật toán 04.4 gọi lại các hàm con của Bài 03, tốn $5n+\ell$ phép toán mỗi vòng, và có cùng một cận số vòng cho mọi $v$ (Mệnh đề 04.5, 04.7).
- $r^*_v$ tuyến tính theo $v$ khi mọi véc-tơ dùng cùng $\beta$ và bù nút cụt theo $u$, nên trả lời truy vấn bằng cách ghép $k$ véc-tơ tính trước, $c(2k-1)$ phép toán mỗi truy vấn (Mệnh đề 04.8, Thuật toán 04.9).
- Cụm thao túng có $y=x/(1-\beta^2)+\tfrac{\beta}{1+\beta}\cdot\tfrac mn+\tfrac1{n(1+\beta)}$; với $\beta=0{,}85$, đóng góp từ ngoài được nhân khoảng $3{,}6$ lần (Mệnh đề 04.12, Hệ quả 04.13).
- TrustRank là PageRank theo chủ đề với $v$ đều trên tập tin cậy; khi các trang tới được từ $T$ không có nút cụt, trang không tới được từ $T$ có điểm 0, và TrustRank của trang đích $x_\rho/(1-\beta^2)$ không tăng theo $m$ (Mệnh đề 04.14, 04.17).
- Khối lượng rác $s_i=1-\rho_i/r^*_i$ khử yếu tố khoảng cách tới $T$; $\sum_ir^*_is_i=0$ (Định nghĩa 04.19, Mệnh đề 04.21). Trên đồ thị bảy trang, ngưỡng $s>0$ đánh dấu đúng ba trang của cụm.
- HITS lặp $a=N(L^{\mathsf T}h)$, $h=N(La)$; $h^t$ là phép lặp lũy thừa trên $LL^{\mathsf T}$ và hội tụ về véc-tơ riêng của trị riêng lớn nhất khi trị riêng đó đơn; mỗi vòng tốn $8n+2\ell$ (Thuật toán 04.24, Bổ đề 04.27, Định lý 04.28, Mệnh đề 04.29).

| Thuật toán | Đầu vào | Đầu ra | Bảo đảm | Chi phí mỗi vòng |
|---|---|---|---|---|
| PAGERANK-THEO-CHỦ-ĐỀ | $G$, $\beta$, $v$ | $r^*_v$ | co hệ số $\beta$, sai số $\le2\beta^t$ | $5n+\ell$ |
| TRẢ-LỜI-TRUY-VẤN | $k$ véc-tơ, $w$, $C$ | thứ tự trên $C$ | đúng $r^*_{\sum_q w_qv_q}$ khi cùng $\beta$, bù theo $u$ | $c(2k-1)$ mỗi truy vấn |
| TRUSTRANK | $G$, $\beta$, $T$ | $\rho$ | như PageRank theo chủ đề; cụm ngoài tầm $T$ có điểm 0 khi không có nút cụt tới được từ $T$ | $5n+\ell$ |
| KHỐI-LƯỢNG-RÁC | $G$, $\beta$, $T$ | $s$ | $\sum_ir^*_is_i=0$ | $(4n+\ell)+(5n+\ell)$ |
| HITS | $G$ có liên kết | $h$, $a$ | hội tụ khi $\lambda_1$ của $LL^{\mathsf T}$ đơn | $8n+2\ell$ |

**Câu hỏi ôn cuối chương.**

1. Một cổng thông tin cần ba danh sách: (a) trang xếp cho người dùng chọn chủ đề "thể thao"; (b) trang nghi vấn để người kiểm xem; (c) trang tổng hợp liên kết tốt cho một truy vấn. Chọn phương pháp cho mỗi danh sách và nêu đầu ra dùng tới.
2. Trên đồ thị bảy trang, $\beta=4/5$, tập chủ đề $S=\{\mathrm B,\mathrm D\}$ cho Y PageRank theo chủ đề bằng bao nhiêu?
3. Với $n=10^9$, $\ell=10^{10}$ và 86 vòng, so số phép toán của Thuật toán 04.20 với 86 vòng HITS.

::: solution Lời giải câu hỏi ôn cuối chương
1. (a) Ghép véc-tơ chủ đề tính trước (Thuật toán 04.9) với trọng số dồn vào chủ đề thể thao, hay $r^*_v$ của chủ đề đó. (b) Khối lượng rác (Thuật toán 04.20), xếp trang có $s$ lớn lên đầu. (c) HITS trên đồ thị con của truy vấn (Thuật toán 04.24), xếp theo điểm trung tâm $h$.
2. Đó là TrustRank với $T=\{\mathrm B,\mathrm D\}$: $38/261\approx0{,}146$ (Ví dụ 04.10).
3. Thuật toán 04.20: $86\,(9n+2\ell)+2n\approx2{,}50\cdot10^{12}$. HITS: $86\,(8n+2\ell)\approx2{,}41\cdot10^{12}$. Hai con số gần nhau, vì một vòng HITS, $8n+2\ell$, gần bằng một vòng PageRank cộng một vòng TrustRank, $9n+2\ell$.
:::

## Bài tập củng cố

Các bài tập củng cố của chương nằm trong [tệp bài tập Bài 04](material-viewer.html?doc=materials/lec-04/exercises.md&deck=lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html), cùng gợi ý và lời giải.

## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press. Sách và trang chiếu của các tác giả: http://www.mmds.org.
  - §5.3.1–5.3.2, tr.195–197 (người dùng và chủ đề, tập dịch chuyển; Ví dụ 5.9–5.10, Hình 5.15): Mục 1.1, 2.
  - §5.3.3–5.3.4, tr.197–199 (tính trước và trộn véc-tơ chủ đề): Mục 3, Nhận xét 04.11, Tình huống 04.1.
  - §5.4.1–5.4.2, tr.199–201 (ba vùng trang, cụm thao túng, máy thu thập; Hình 5.16, Ví dụ 5.11): Mục 1.2, 4.1.
  - §5.4.3–5.4.4, tr.202–203 (TrustRank, giả thiết cách ly gần đúng, chọn tập hạt giống): Mục 4, Nhận xét 04.18, Tình huống 04.3.
  - §5.4.5, tr.203 (khối lượng rác; Ví dụ 5.12, Hình 5.17): Mục 5, Nhận xét 04.22.
  - §5.5–5.5.2, tr.204–208 (trang trung tâm và trang uy tín, HITS; Ví dụ 5.13–5.15, Hình 5.18–5.20): Mục 1.3, 6.
  - Bài 5.3.1, 5.4.2, 5.5.1: Bài tập 04.1–04.5.
- Gyöngyi, Z., Garcia-Molina, H. và Pedersen, J. (2004). Combating Web Spam with TrustRank. *Proceedings of VLDB 2004*, §6.1: Mục 1.2.
- Gyöngyi, Z., Berkhin, P., Garcia-Molina, H. và Pedersen, J. (2006). Link Spam Detection Based on Mass Estimation. *Proceedings of VLDB 2006*, §4.1: Mục 1.2.
- Blum, A., Hopcroft, J. và Kannan, R. *Foundations of Data Science*, bản ngày 04/01/2018. §3.7, tr.51–53, Định lý 3.11: Định lý 04.28, 04.30.
- Kleinberg, J. M. (1999). Authoritative Sources in a Hyperlinked Environment. *Journal of the ACM* 46(5), 604–632: Mục 1.3, Nhận xét 04.25.
- Gupta, P., Goel, A., Lin, J., Sharma, A., Wang, D. và Zadeh, R. (2013). WTF: The Who to Follow Service at Twitter. *Proceedings of WWW 2013*, §5.1–5.2: Mục 1.1, 1.3.
- Eksombatchai, C., Jindal, P., Liu, J. Z., Liu, Y., Sharma, R., Sugnet, C., Ulrich, M. và Leskovec, J. (2018). Pixie: A System for Recommending 3+ Billion Items to 200+ Million Users in Real-Time. *Proceedings of WWW 2018*, §3.1: Mục 1.1.
- Tài liệu chính thức của các hệ thống:
  - NetworkX, `networkx.pagerank` (`personalization`, `dangling`) và `networkx.hits`: Mục 1.1, 1.3, Nhận xét 04.11, 04.25.
  - Neo4j Graph Data Science, "HITS": Nhận xét 04.25.
  - Google Search Central, "Spam policies for Google web search" (mục "Link spam") và "Qualify your outbound links to Google" (`ugc`): Mục 1.2.
- Ghi chú Bài 01: Định nghĩa 01.13; Mệnh đề 01.12. Ghi chú Bài 03: Định nghĩa 03.1, 03.3, 03.5, 03.10, 03.11; Mệnh đề 03.4, 03.9, 03.13; Thuật toán 03.6, 03.12, 03.21; Bổ đề 03.14; Định lý 03.15; Hệ quả 03.16; Ví dụ 03.1, 03.2, 03.9, 03.11.

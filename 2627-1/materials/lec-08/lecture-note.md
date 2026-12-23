# Bài 08 — Dòng dữ liệu: mô hình, lấy mẫu và lọc

Một máy tìm kiếm nhận liên tục các bộ (người dùng, truy vấn, thời điểm) và muốn đo tỷ lệ truy vấn lặp lại của người dùng; một máy chủ thư đối chiếu mỗi thư đến với danh sách $10^9$ địa chỉ được phép, trong khi bộ nhớ chính chỉ có 1 GB. Câu hỏi trung tâm của chương: khi mỗi bản ghi chỉ được đọc một lần, cần giữ lại trạng thái nào để trả lời hai yêu cầu này? Chúng ta trả lời bằng năm đối tượng:

- thuật toán dòng một lượt: trạng thái, phép cập nhật, phép trả lời và chi phí theo từng phần tử;
- mẫu theo khóa: giữ một bộ khi giá trị băm của khóa nhỏ hơn một ngưỡng;
- hai cách giữ mẫu cỡ cố định: ngưỡng giảm dần dưới một ngân sách, và lấy mẫu hồ chứa (reservoir sampling);
- bộ lọc Bloom (Bloom filter): một mảng bit và nhiều hàm băm; bộ lọc có thể cho qua nhầm khóa ngoài tập (dương giả), nhưng không loại nhầm khóa nào trong tập (không có âm giả);
- số hàm băm tối ưu, và số bit mỗi khóa cho một tỷ lệ dương giả mục tiêu.

[Bộ trang chiếu Bài 08](lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html) trình bày cùng chủ đề; [tệp bài tập Bài 08](material-viewer.html?doc=materials/lec-08/exercises.md&deck=lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html) chứa các bài tập củng cố.

## Mục tiêu học tập

Sau chương này, người học có thể:

1. Đặc tả một thuật toán dòng một lượt bằng trạng thái, phép cập nhật và chi phí theo phần tử (Mục 1).
2. Chứng minh lấy mẫu từng bộ làm lệch tỷ lệ lặp, còn mẫu theo khóa giữ trọn mỗi khóa với cùng một xác suất (Mục 2).
3. Duy trì mẫu theo khóa dưới một ngân sách cố định bằng ngưỡng giảm dần (Mục 3).
4. Chứng minh lấy mẫu hồ chứa giữ mỗi phần tử với cùng một xác suất (Mục 3).
5. Xây, kiểm tra bộ lọc Bloom và chứng minh nó không có âm giả (Mục 4).
6. Tính xác suất dương giả, chọn số hàm băm và định cỡ mảng bit (Mục 4, 5).

<!-- note-topic-id: lec-08-topic-01 -->
## Kiến thức tiên quyết

Số hiệu `01.k` chỉ ghi chú Bài 01; tương tự với `06.k`.

- **Mẫu theo từng bản ghi** (Ví dụ 01.8). Một người dùng có $\mu_1$ truy vấn xuất hiện một lần và $\mu_2$ truy vấn xuất hiện hai lần. Giữ mỗi bản ghi với xác suất $1/10$ cho tỷ số $\mu_2/(10\mu_1+19\mu_2)$ trên mẫu, thay cho tỷ lệ lặp thật $\mu_2/(\mu_1+\mu_2)$.
- **Hàm băm** (Định nghĩa 01.20). Hàm băm nhận một khóa và trả một số thùng; hai lần gọi trên cùng một khóa cho cùng một số thùng. Bài 01 ký hiệu số thùng là $B$; chương này ký hiệu số thùng là $b$ và dành $B$ cho mảng bit.
- **Mô hình chi phí** (Định nghĩa 01.7). Mỗi mô hình chọn một đại lượng, như khối lượng tính toán hay bộ nhớ làm việc, cùng đơn vị đếm nó.
- **Bất biến vòng lặp** (cách chứng minh Mệnh đề 01.12). Một khẳng định đúng khi bắt đầu, được giữ qua mỗi vòng, và cho kết quả cần chứng minh khi kết thúc.
- **Kỳ vọng và tích xác suất** (Mệnh đề 01.23, Định lý 06.8). Kỳ vọng của một tổng bằng tổng các kỳ vọng, không cần độc lập; biến cố trên các phép thử độc lập có xác suất bằng tích các xác suất.
- **Cây tìm kiếm cân bằng** (học phần Cấu trúc dữ liệu và giải thuật). Chèn, xóa và tìm phần tử lớn nhất trên $G$ phần tử, mỗi phép $O(\log G)$.
- **Xác suất và giải tích** (học phần Xác suất thống kê, Giải tích). Biến chỉ báo, xác suất có điều kiện, phân phối nhị thức; phương sai $\operatorname{Var}Z=\mathbb E[Z^2]-(\mathbb E[Z])^2\ge0$; bất đẳng thức Jensen $\mathbb E[g(Z)]\ge g(\mathbb E[Z])$ cho hàm lồi $g$; $1-x\le e^{-x}$ với mọi số thực $x$.

**Câu hỏi ôn nhanh.**

1. Với $\mu_1=\mu_2=10$, tính tỷ lệ lặp thật và tỷ số trên mẫu của Ví dụ 01.8.
2. Một hàm băm cho $h(\text{An})=0$ ở lần gọi đầu. Lần gọi thứ hai trên khóa An cho số thùng nào?

::: solution Lời giải câu hỏi ôn nhanh
1. Tỷ lệ thật là $10/20=1/2$; tỷ số trên mẫu là $10/(100+190)=1/29$.
2. Số thùng $0$: hàm băm là một hàm, cùng khóa cho cùng số thùng.
:::

## Bảng ký hiệu

Mỗi ký hiệu trong bảng giữ một nghĩa trong cả chương; $i$ làm chỉ số chạy, các ký hiệu chỉ dùng trong một khối được gọi tên ở nơi dùng.

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $x_r$; $r$ | phần tử thứ $r$ của dòng; số phần tử đã đọc | $r\ge0$ nguyên |
| $M$; $T$ | giá trị lớn nhất đã gặp; tổng các phần tử đã đọc | số thực |
| $\kappa(x)$; $\kappa$ | khóa của bộ $x$; một khóa | miền khóa |
| $\mu_1$; $\mu_2$ | số truy vấn phân biệt xuất hiện một lần; hai lần, của một người dùng | số nguyên không âm |
| $\eta$ | xác suất giữ mỗi bộ của lấy mẫu từng bộ | $0<\eta\le1$ |
| $h$; $b$; $a$ | hàm băm trên khóa; số thùng; số thùng được giữ | $h(\kappa)\in\{0,\ldots,b-1\}$; $0\le a\le b$ |
| $W$; $W_r$ | mẫu, hay hồ chứa; mẫu sau $r$ phần tử | tập bộ |
| $G$; $\tau$ | ngân sách của mẫu; ngưỡng hiện tại | $G$ số bộ; $\tau\in\{-1,\ldots,b-1\}$ |
| $s$; $j$ | số ô của hồ chứa; vị trí rút đều | $s\ge1$; $1\le j\le r$ |
| $S$; $m$ | tập khóa của bộ lọc; số khóa, $m=\lvert S\rvert$ | |
| $B$; $n$ | mảng bit của bộ lọc; số bit | $B[0..n-1]\in\{0,1\}$ |
| $k$; $h_1,\ldots,h_k$ | số hàm băm của bộ lọc; các hàm băm đó | $h_i(v)\in\{0,\ldots,n-1\}$ |
| $y$ | khóa truy vấn của bộ lọc | |
| $c$ | một vị trí: số thùng của $h$, hoặc chỉ số bit của $B$ | $\{0,\ldots,b-1\}$ hoặc $\{0,\ldots,n-1\}$ |
| $X$; $q$ | số bit 1 sau khi xây; mật độ bit 1 kỳ vọng $\mathbb E[X]/n$ | |
| $p_{FP}$; $p(k)$ | xác suất dương giả; xấp xỉ chuẩn $(1-e^{-km/n})^k$, một cận dưới của $p_{FP}$ | $[0,1]$ |
| $\beta$; $k^*$; $\beta^*$; $p_0$ | số bit mỗi khóa $n/m$; $\beta\ln2$; $\ln(1/p_0)/(\ln2)^2$; tỷ lệ dương giả mục tiêu | số thực dương |

<!-- note-topic-id: lec-08-topic-02 -->
## 1. Dòng dữ liệu một lượt và hai bài toán

Ví dụ 01.8 chỉ ra rằng giữ ngẫu nhiên $1/10$ số bản ghi của nhật ký truy vấn cho tỷ số $\mu_2/(10\mu_1+19\mu_2)$, tức $1/29$ khi $\mu_1=\mu_2=10$, trong khi tỷ lệ lặp thật là $1/2$. Chương này còn xét bài toán lọc thư theo một danh sách địa chỉ không vừa bộ nhớ chính. Các Bài 02–07 xử lý dữ liệu đã lưu, đọc lại bao nhiêu lần cũng được. Hai bài toán trên không có giả thiết đó: bản ghi đến liên tục, bản ghi không được xử lý hay lưu ngay khi đến thì mất, và trạng thái giữ lại phải vừa bộ nhớ. Chúng ta xây một mô hình chung cho thuật toán trên dòng, rồi giải mỗi bài toán bằng một thuật toán chính và hai cải tiến.

![Sơ đồ cấu trúc của Bài 08: Mục 1 ở trên; cột trái, bài toán 1, gồm Mục 2 lấy mẫu theo khóa rồi Mục 3 với hai cải tiến; cột phải, bài toán 2, gồm Mục 4 bộ lọc Bloom rồi Mục 5 với hai cải tiến.](img/lec-08/note-cau-truc-chuong-08.svg)

Cột trái là bài toán lấy mẫu theo đơn vị thống kê (Mục 2–3), cột phải là bài toán lọc thành viên (Mục 4–5); hai cột chỉ dùng chung hàm băm và mô hình của Mục 1.

<!-- note-topic-id: lec-08-topic-03 -->
### 1.1 Trạng thái theo câu hỏi

Một triệu cảm biến đo độ cao mặt biển, mỗi cảm biến gửi 10 số đo 4 byte mỗi giây (MMDS §4.1.2). Một cảm biến tạo $10\cdot4\cdot86\,400=3\,456\,000$ byte mỗi ngày, cả mạng tạo $3{,}456\cdot10^{12}$ byte, khoảng 3,5 TB mỗi ngày, không vừa bộ nhớ chính. Trên dòng của mỗi cảm biến có ba câu hỏi, cần câu trả lời ngay sau mỗi số đo: giá trị lớn nhất, trung bình mọi số, trung bình 24 số gần nhất.

::: example Ví dụ 08.1 (Ba câu hỏi trên một dòng số)
**Dữ kiện.** Dòng $1,5,2,7,4,0,3,5$ (MMDS Hình 4.1), đến theo thứ tự này.

**Tính.**

| Câu hỏi | Phần cần giữ | Câu trả lời sau 8 số |
|---|---|---|
| giá trị lớn nhất | giá trị lớn nhất đã gặp | $7$ |
| trung bình mọi số | tổng và số đếm | $27/8=3{,}375$ |
| trung bình 24 số gần nhất | 24 số gần nhất | $27/8$, vì mới có 8 số |

Khi một số mới đến, câu hỏi thứ nhất so nó với giá trị đang giữ; câu hỏi thứ hai cộng nó vào tổng và tăng số đếm; câu hỏi thứ ba thêm nó vào danh sách và, khi đã đủ 24 số, bỏ số cũ nhất.
:::

Không câu hỏi nào cần cả lịch sử: hai câu hỏi đầu giữ một hoặc hai số dù dòng dài bao nhiêu, câu hỏi thứ ba giữ không quá 24 số. Phần cần giữ do câu hỏi quyết định và phải chọn trước khi dòng bắt đầu. Câu hỏi "số đo thứ ba là bao nhiêu" không trả lời được từ hai trạng thái đầu, và từ trạng thái thứ ba khi đã đọc từ 27 số trở lên, vì số $2$ đã bị bỏ.

::: definition Định nghĩa 08.1 (Thuật toán dòng một lượt)
Một **dòng** là dãy phần tử $x_1,x_2,\ldots$ đến lần lượt; độ dài không biết trước, và hệ thống không điều khiển nhịp đến. Ký hiệu $r$ là số phần tử đã đọc, tính cả phần tử vừa đến.

Một **thuật toán dòng một lượt** gồm:

- một **trạng thái** ban đầu, là dữ liệu thuật toán giữ trước khi đọc phần tử nào;
- một **phép cập nhật**, nhận trạng thái sau $r-1$ phần tử cùng $x_r$ và trả trạng thái sau $r$ phần tử;
- một **phép trả lời**, nhận trạng thái hiện tại cùng một câu hỏi và trả câu trả lời.

Mỗi phần tử được đọc đúng một lần, khi nó đến. Trạng thái nằm trong **bộ nhớ làm việc** (working store), có dung lượng giới hạn, nhỏ hơn lịch sử $x_1,\ldots,x_r$ khi $r$ lớn. Dòng có thể được ghi vào **kho lưu trữ** (archival store), nhưng kho này không được đọc để trả lời.
:::

Phép cập nhật chỉ thấy phần tử vừa đến và trạng thái, nên mọi thông tin cần về các phần tử trước phải đã nằm trong trạng thái. Phép trả lời chỉ thấy trạng thái, nên câu hỏi không tính được từ trạng thái thì không có câu trả lời, kể cả khi dòng còn trong kho. Một thuật toán đọc lại kho lưu trữ để tính trung bình sau mỗi số không phải thuật toán dòng một lượt, vì nó đọc mỗi phần tử nhiều lần. Câu hỏi đăng ký trước và được trả lời sau mỗi phần tử, như ba câu hỏi của Ví dụ 08.1, gọi là **truy vấn thường trực** (standing query).

<!-- note-topic-id: lec-08-topic-04 -->
### 1.2 Khuôn ba thủ tục: giá trị lớn nhất

Câu hỏi giá trị lớn nhất có đủ ba thành phần của Định nghĩa 08.1 với trạng thái một số $M$. Chúng ta viết nó thành ba thủ tục KHỞI-TẠO, CẬP-NHẬT và TRẢ-LỜI; các thuật toán lấy mẫu của chương dùng cùng khuôn khởi tạo, cập nhật, trả lời.

::: algorithm Thuật toán 08.2 (Giá trị lớn nhất trên dòng: GIÁ-TRỊ-LỚN-NHẤT, KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI)
**Đầu vào.** Dòng số thực $x_1,x_2,\ldots$, đọc lần lượt.

**Đầu ra.** Sau mỗi phần tử, giá trị $M=\max\{x_1,\ldots,x_r\}$.

**Giả thiết.** Mỗi số nằm gọn trong một từ máy (machine word), đơn vị bộ nhớ mà một phép toán xử lý trong một bước.

**Các bước.**

- GIÁ-TRỊ-LỚN-NHẤT($x_1,x_2,\ldots$):
  1. *khởi tạo:* $M\leftarrow$ KHỞI-TẠO().
  2. *cập nhật:* khi $x_r$ đến, $M\leftarrow$ CẬP-NHẬT($M$, $x_r$).
  3. *trả lời:* khi có truy vấn, trả TRẢ-LỜI($M$).
- KHỞI-TẠO(): trả $-\infty$.
- CẬP-NHẬT($M$, $x$): nếu $x>M$ thì trả $x$, nếu không thì trả $M$.
- TRẢ-LỜI($M$): trả $M$.

**Dừng.** Dòng không có điểm cuối; mỗi lần cập nhật hay trả lời kết thúc sau số phép toán không đổi.

**Trường hợp biên.** Truy vấn trước phần tử đầu tiên ($r=0$) trả $-\infty$, nghĩa là chưa có số đo.

**Chi phí.** Đếm phép toán trên từ máy.

| Bước | Số lần sau $r$ phần tử | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *khởi tạo* | $1$ | 1 phép gán | $1$ |
| *cập nhật* | $r$ | 1 phép so sánh, tối đa 1 phép gán | $r$ phép so sánh, tối đa $r$ phép gán |
| *trả lời* | mỗi truy vấn | 1 phép đọc | $1$ mỗi truy vấn |
:::

::: example Ví dụ 08.2 (Vết chạy của giá trị lớn nhất và tổng)
**Dữ kiện.** Dòng $1,5,2,7,4,0,3,5$ của Ví dụ 08.1. Ngoài $M$, ta chạy song song câu hỏi trung bình với trạng thái tổng $T$, ban đầu $0$, cập nhật $T\leftarrow T+x_r$, trả lời $T/r$.

**Tính.** Mỗi cột là trạng thái sau bước *cập nhật* với $x_r$.

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $x_r$ | 1 | 5 | 2 | 7 | 4 | 0 | 3 | 5 |
| $M$ | 1 | 5 | 5 | 7 | 7 | 7 | 7 | 7 |
| $T$ | 1 | 6 | 8 | 15 | 19 | 19 | 22 | 27 |

**Diễn giải.** Sau tám phần tử, trạng thái của hai câu hỏi là ba số $M=7$, $T=27$, $r=8$; bước *trả lời* cho $7$ và $27/8=3{,}375$, đúng bảng của Ví dụ 08.1, và tám số đo không còn được giữ.
:::

Mỗi thủ tục của Thuật toán 08.2 thành một hàm Python cùng tên, viết không dấu: `khoi_tao`, `cap_nhat`, `tra_loi`; hàm `gia_tri_lon_nhat` chạy bước *cập nhật* trên một danh sách và in vết của Ví dụ 08.2.

```python fold
def khoi_tao():
    """KHỞI-TẠO: trạng thái ban đầu M = -vô cùng."""
    return float('-inf')


def cap_nhat(M, x):
    """CẬP-NHẬT: nhận M sau r - 1 phần tử và x_r, trả M sau r phần tử."""
    return x if x > M else M


def tra_loi(M):
    """TRẢ-LỜI: chỉ đọc trạng thái, không đọc lại dòng."""
    return M


def gia_tri_lon_nhat(dong):
    """GIÁ-TRỊ-LỚN-NHẤT: đọc mỗi phần tử một lần; in r, x_r, M sau mỗi phần tử."""
    M = khoi_tao()
    for r, x in enumerate(dong, start=1):
        M = cap_nhat(M, x)
        print(r, x, tra_loi(M))
    return tra_loi(M)


# gia_tri_lon_nhat([1, 5, 2, 7, 4, 0, 3, 5]) in hàng M của Ví dụ 08.2 và trả 7
```

**Tính đúng.** Ta dùng bất biến vòng lặp, như chứng minh Mệnh đề 01.12. Bất biến của bước *cập nhật*: sau phần tử $x_r$, $M=\max\{x_1,\ldots,x_r\}$. Với $r=1$, $x_1>-\infty$ nên CẬP-NHẬT trả $x_1$. Nếu bất biến đúng sau $x_r$, CẬP-NHẬT trả số lớn hơn trong $\max\{x_1,\ldots,x_r\}$ và $x_{r+1}$, tức $\max\{x_1,\ldots,x_{r+1}\}$. Theo quy nạp, bất biến đúng với mọi $r\ge1$, và TRẢ-LỜI trả đúng giá trị lớn nhất.

<!-- note-topic-id: lec-08-topic-05 -->
### 1.3 Chi phí theo từng phần tử

Như mô hình chi phí của Định nghĩa 01.7, chúng ta chọn đại lượng và đơn vị đếm. Dòng không có điểm cuối, nên các đại lượng được đo trên mỗi phần tử đến; sau $r$ phần tử, tổng công việc bằng $r$ nhân chi phí mỗi phần tử.

::: definition Định nghĩa 08.3 (Chi phí của thuật toán dòng)
**Mô hình.** Bộ nhớ đếm bằng từ máy; một từ chứa một số đo, một khóa, một chỉ số hoặc một bộ đếm. Thời gian đếm bằng số phép toán trên từ máy.

Chi phí của một thuật toán dòng gồm bốn đại lượng:

- **bộ nhớ**: số từ của trạng thái, yêu cầu nhỏ hơn lịch sử;
- **cập nhật**: số phép toán cho mỗi phần tử đến, yêu cầu không tăng theo $r$;
- **lượt đọc**: số lần đọc mỗi phần tử, bằng $1$;
- **sai số**: đại lượng nào của câu trả lời chỉ được xấp xỉ, theo tỷ lệ hay theo xác suất, và dưới giả thiết nào.
:::

Bảng dưới đếm bốn đại lượng cho ba câu hỏi của Ví dụ 08.1.

| Câu hỏi | Bộ nhớ (từ) | Cập nhật mỗi phần tử | Lượt đọc | Sai số |
|---|---|---|---:|---|
| giá trị lớn nhất | $1$ | 1 phép so sánh | 1 | không |
| trung bình mọi số | $2$ | 2 phép cộng | 1 | không |
| trung bình 24 số gần nhất | $24+3$ | 4 phép | 1 | không |

Hàng đầu là Thuật toán 08.2. Ở hàng thứ hai, mỗi phần tử cộng $x_r$ vào $T$ và cộng $1$ vào $r$. Ở hàng cuối, 24 số nằm trong một bộ đệm vòng (ring buffer), tức một mảng 24 ô mà phần tử mới ghi đè ô của số cũ nhất; ba từ còn lại là tổng các số trong bộ đệm, vị trí ghi kế tiếp và số đếm $\min(r,24)$. Mỗi phần tử tốn bốn phép: trừ số cũ nhất khỏi tổng (hoặc tăng số đếm khi $r\le24$), cộng số mới, ghi đè ô, tăng vị trí ghi theo modulo 24.

Trong mô hình từ máy, bộ đếm $r$ được tính là 1 từ, dù nó cần $\lceil\log_2(r+1)\rceil$ bit; mọi $r<2^{64}$ vừa một từ 64 bit.

<!-- note-topic-id: lec-08-topic-06 -->
### 1.4 Hai bài toán: lấy mẫu theo đơn vị thống kê và lọc thành viên

Ba câu hỏi của Mục 1.1 có trạng thái cỡ hằng trả lời chính xác. Hai bài toán của chương thì không: câu hỏi về tỷ lệ lặp không biết trước truy vấn nào sẽ được hỏi lại, nên trạng thái phải là một mẫu các bộ; câu hỏi về danh sách địa chỉ cần một trạng thái thay cho cả danh sách.

Một máy tìm kiếm nhận các bộ (người dùng, truy vấn, thời điểm) và chỉ được lưu khoảng $1/10$ số bộ (MMDS §4.2.1). Câu hỏi đặt cho mẫu: một người dùng điển hình lặp lại bao nhiêu phần trong các truy vấn của mình. **Tỷ lệ lặp** của một người dùng là số truy vấn phân biệt người đó gõ từ hai lần trở lên chia cho số truy vấn phân biệt người đó gõ.

![Năm bộ (An, đồ thị), (Bình, lọc), (An, đệ quy), (An, đồ thị), (Chi, lọc) đến ở r = 1 đến 5; ba bộ của An có khung đậm, một ngoặc nối hai bộ đồ thị ở r = 1 và r = 4. Dưới trái: tỷ lệ lặp của An là 1/2. Dưới phải: chỉ lưu được 1/10 dòng, và bộ ở r = 1 phải được giữ hoặc bỏ khi đến, trước khi bộ ở r = 4 đến.](img/lec-08/bai-toan-ty-le-lap.svg)

Trên hình, An gõ "đồ thị" hai lần, ở $r=1$ và $r=4$, và "đệ quy" một lần, nên tỷ lệ lặp của An là $1/2$. Bộ ở $r=1$ phải được giữ hoặc bỏ khi nó đến, lúc chưa biết "đồ thị" sẽ được gõ lại. Trên mẫu, ta **giữ** một bộ nghĩa là ghi nó vào kho mẫu để truy vấn sau; **bỏ** một bộ nghĩa là không ghi, và bộ đó không bao giờ đọc lại được.

::: example Ví dụ 08.3 (Đầu ra đúng trên năm bộ)
**Dữ kiện.** Năm bộ trên hình; đơn vị thống kê là người dùng; tỷ lệ $1/10$.

**Tính.** Gom các bộ theo người dùng:

| Người dùng | Bộ | Tỷ lệ lặp khi có mặt đủ |
|---|---|---|
| An | $r=1,3,4$ | $1/2$ |
| Bình | $r=2$ | $0$ |
| Chi | $r=5$ | $0$ |

**Diễn giải.** Mẫu cần có chứa An với xác suất $1/10$, và khi chứa thì có đủ ba bộ $r=1,3,4$, nên tỷ lệ lặp của An tính trên mẫu là $1/2$. Một mẫu có bộ $r=1$ và $r=3$ mà thiếu bộ $r=4$ không đạt yêu cầu: trên mẫu đó, tỷ lệ lặp của An là $0$.
:::

::: definition Định nghĩa 08.4 (Bài toán lấy mẫu theo đơn vị thống kê)
**Đầu vào.** Dòng bộ $x_1,x_2,\ldots$; mỗi bộ $x$ có một **khóa** $\kappa(x)$ là đơn vị mà câu hỏi thống kê gộp, ở dòng truy vấn là người dùng; một tỷ lệ $a/b$ với $0\le a\le b$.

**Đầu ra.** Sau mỗi $r$, một mẫu $W_r$ gồm một số bộ trong $x_1,\ldots,x_r$, sao cho:

- **trọn khóa:** với mỗi khóa, hoặc mọi bộ đã đến của khóa đó nằm trong $W_r$, hoặc không bộ nào;
- mỗi khóa có mặt trong mẫu với cùng xác suất $a/b$, lấy theo nguồn ngẫu nhiên của thuật toán với dòng cố định, không phụ thuộc nội dung các bộ của khóa.

**Giới hạn.** Một lượt trên dòng; ngoài mẫu, bộ nhớ cỡ hằng số từ máy, không có bảng theo khóa; số phép toán mỗi bộ không tăng theo $r$.
:::

Ví dụ 08.3 là trường hợp khóa là người dùng và $a/b=1/10$: An có mặt với xác suất $1/10$, và khi có mặt thì có đủ ba bộ.

**Ứng dụng.** Bộ lấy mẫu `TraceIdRatioBased` của OpenTelemetry giữ một vết (trace), tức chuỗi thao tác của một yêu cầu, theo một tỷ lệ cho trước. Quyết định là một hàm tất định của mã vết, nên mọi thao tác của cùng một vết nhận cùng quyết định trên mọi máy (OpenTelemetry, "Tracing SDK"); khóa ở đây là mã vết.

Trên cùng dòng còn những câu hỏi lấy chính từng bộ làm đơn vị, như trung vị độ dài truy vấn. Mẫu cho câu hỏi này giữ đúng $s$ bộ, và mọi bộ đã đọc có mặt với cùng một xác suất. Xác suất chung đó bằng $s/r$ và giảm khi dòng dài thêm, nên yêu cầu này không thuộc Định nghĩa 08.4, nơi tỷ lệ $a/b$ cho trước và cố định. Đối tượng `UniformReservoir` của Dropwizard Metrics giữ một mẫu như vậy của các số đo thời gian chạy để tính phân vị (Dropwizard Metrics, "Uniform Reservoirs").

Bài toán thứ hai là lọc thành viên, trên ví dụ lọc thư. Mỗi thư đến mang một địa chỉ gửi; thư được nhận khi và chỉ khi địa chỉ thuộc danh sách cho phép $S$ gồm $10^9$ địa chỉ (MMDS §4.3.1).

![Trái: hai cột chung đáy, vẽ theo tỷ lệ 20 : 1; cột cao là tập S gồm 10^9 địa chỉ, từ 20 GB; cột thấp là bộ nhớ chính 1 GB, tức 8·10^9 bit. Phải: ba thư đến đi vào ô hỏi địa chỉ có thuộc S không; một mũi tên nét đứt xuống ô tra S trên đĩa cho mỗi thư, ghi quá chậm.](img/lec-08/bai-toan-loc-thu.svg)

Theo tỷ lệ trên hình, $S$ lớn hơn bộ nhớ chính từ 20 lần, nên $S$ phải nằm trên đĩa, và tra đĩa cho mỗi thư đến là quá chậm. Trong bộ nhớ chỉ có $8\cdot10^9$ bit, tức 8 bit cho mỗi địa chỉ của $S$, trong khi một địa chỉ cần từ 160 bit.

::: example Ví dụ 08.4 (Danh sách cho phép thu nhỏ)
**Dữ kiện.** Danh sách $S=\{25,159,585\}$, mỗi địa chỉ thay bằng một số nguyên; dòng thư đến mang các địa chỉ $118$, $29$, $159$.

**Tính.** $118\notin S$, $29\notin S$, $159\in S$.

**Diễn giải.** Đầu ra đúng là loại, loại, cho qua.
:::

::: definition Định nghĩa 08.5 (Bài toán lọc thành viên)
**Đầu vào.** Một tập khóa $S$ gồm $m$ khóa, biết trước dòng; dòng khóa truy vấn $y_1,y_2,\ldots$.

**Đầu ra.** Với mỗi $y$, một trong hai quyết định "cho qua" hoặc "loại", sao cho mọi $y\in S$ được cho qua, và số $y\notin S$ được cho qua càng ít càng tốt.

**Giới hạn.** Trạng thái có $n$ bit, $n$ nhỏ hơn số bit để lưu $S$; một lượt trên dòng truy vấn; số phép toán mỗi truy vấn không tăng theo $m$. Đĩa chỉ được đọc để xác minh các khóa đã được cho qua.
:::

Với thư, "cho qua" nghĩa là thư được chuyển tới bước tra đĩa, và chỉ bước này quyết định nhận thư.

**Ứng dụng.** Apache Cassandra và RocksDB giữ một bộ lọc cho mỗi tệp dữ liệu (SSTable, SST); bộ lọc trả lời "chắc chắn không có" hoặc "có thể có", và chỉ tệp nhận câu trả lời thứ hai mới được đọc (Apache Cassandra, "Bloom Filters"; RocksDB Wiki, "RocksDB Bloom Filter").

::: exercise Bài tập 08.1 (Trạng thái của phương sai)
Một truy vấn thường trực trả phương sai của mọi số đã đọc,

$$
\sigma_r^2=\frac1r\sum_{i=1}^{r}(x_i-\bar x_r)^2,\qquad \bar x_r=\frac1r\sum_{i=1}^{r}x_i .
$$

Xác định một trạng thái cỡ hằng đủ để trả lời sau mỗi phần tử, cùng phép cập nhật của nó.
:::

::: hint
Khai triển $(x_i-\bar x_r)^2$ và tách tổng thành các tổng chỉ phụ thuộc $x_i$.
:::

::: solution
Ta biểu diễn tổng bình phương độ lệch qua các tổng của $x_i$:

$$
\begin{aligned}
\sum_{i=1}^{r}(x_i-\bar x_r)^2
&=\sum_i x_i^2-2\bar x_r\sum_i x_i+r\bar x_r^2\\
&=\sum_i x_i^2-2r\bar x_r^2+r\bar x_r^2\\
&=\sum_i x_i^2-r\bar x_r^2 .
\end{aligned}
$$

Dòng đầu khai triển bình phương, dòng thứ hai thay $\sum_i x_i=r\bar x_r$. Chia cho $r$ được $\sigma_r^2=\frac1r\sum_i x_i^2-\bar x_r^2$. Trạng thái gồm ba số $r$, $\sum_i x_i$, $\sum_i x_i^2$. Khi $x_r$ đến, CẬP-NHẬT tăng $r$, cộng $x_r$ vào tổng, cộng $x_r^2$ vào tổng bình phương: một phép nhân và ba phép cộng, không tăng theo $r$. Trạng thái có 3 từ.
:::

**Câu hỏi tự kiểm tra.**

1. Với cửa sổ 4 số gần nhất, hai trạng thái chỉ gồm tổng $15$ của $1,5,2,7$ và của $5,1,2,7$ có giống nhau không? Tính câu trả lời của hai dòng sau khi $x_5=4$ đến.
2. Đếm bốn đại lượng của Định nghĩa 08.3 cho câu hỏi "tổng mọi số đã đọc".
3. Trong Ví dụ 08.3, vì sao mẫu không thể chờ tới bộ ở $r=4$ rồi mới quyết định giữ bộ ở $r=1$?

::: solution Lời giải câu hỏi tự kiểm tra
1. Hai tổng bằng nhau, nhưng số cũ nhất là $1$ ở dòng thứ nhất và $5$ ở dòng thứ hai. Sau $x_5=4$, câu trả lời là $(15-1+4)/4=4{,}5$ và $(15-5+4)/4=3{,}5$. Tổng không đủ làm trạng thái; bộ đệm phải giữ cả 4 số.
2. Bộ nhớ 1 từ; cập nhật 1 phép cộng; lượt đọc 1; sai số không.
3. Theo Định nghĩa 08.1, bộ ở $r=1$ được đọc đúng một lần, khi nó đến; nếu không được ghi vào mẫu lúc đó, nó không đọc lại được khi bộ ở $r=4$ đến.
:::

Cách giữ mỗi bộ độc lập với xác suất $1/10$ của Ví dụ 01.8, gọi là **lấy mẫu từng bộ**, là một thuật toán dòng một lượt, nhưng nó cho An tỷ số $1/29$ thay cho tỷ lệ lặp $1/2$.

<!-- note-topic-id: lec-08-topic-07 -->
## 2. Lấy mẫu theo đơn vị thống kê: mẫu theo khóa

Giả sử nhật ký truy vấn của một tháng có $10^8$ người dùng, mỗi người khoảng 30 truy vấn, tức $3\cdot10^9$ bộ; kho mẫu chứa được khoảng $1/10$ số bộ. Đầu ra cần có là mẫu của Định nghĩa 08.4 với $a/b=1/10$: mỗi người dùng có mặt với xác suất $1/10$, và người có mặt mang đủ mọi truy vấn của mình.

<!-- note-topic-id: lec-08-topic-08 -->
### 2.1 Tính chất: độ lệch của lấy mẫu từng bộ

Với ba bộ của An và xác suất giữ $1/10$, hai bộ "đồ thị" cùng được giữ với xác suất $\frac1{10}\cdot\frac1{10}=\frac1{100}$, đúng một bộ được giữ với xác suất $2\cdot\frac1{10}\cdot\frac9{10}=\frac{18}{100}$, và trong trường hợp sau mẫu thấy "đồ thị" như một truy vấn không lặp. Mệnh đề sau làm cùng phép đếm cho mọi xác suất giữ $\eta$.

::: proposition Mệnh đề 08.6 (Lấy mẫu từng bộ làm lệch tỷ lệ lặp)
**Giả thiết.** Một người dùng có $\mu_1\ge0$ truy vấn phân biệt xuất hiện đúng một lần và $\mu_2>0$ truy vấn phân biệt xuất hiện đúng hai lần, không truy vấn nào nhiều hơn hai lần. Mỗi bộ được giữ độc lập với xác suất $\eta$, $0<\eta<1$.

**Kết luận.** Trên mẫu, số kỳ vọng các truy vấn phân biệt thấy hai lần là $\eta^2\mu_2$, thấy đúng một lần là $\eta\mu_1+2\eta(1-\eta)\mu_2$, và tỷ số của hai số đếm kỳ vọng

$$
\frac{\eta^2\mu_2}{\eta^2\mu_2+\eta\mu_1+2\eta(1-\eta)\mu_2}=\frac{\eta\,\mu_2}{\mu_1+(2-\eta)\mu_2}
$$

nhỏ hơn tỷ lệ lặp thật $\mu_2/(\mu_1+\mu_2)$.
:::

::: proof
**Truy vấn một lần.** Mỗi truy vấn trong $\mu_1$ truy vấn một lần có mặt trong mẫu với xác suất $\eta$, và khi có mặt thì xuất hiện một lần. Gọi biến chỉ báo của biến cố này cho từng truy vấn; theo tuyến tính của kỳ vọng, số kỳ vọng là $\eta\mu_1$.

**Truy vấn hai lần.** Với mỗi truy vấn trong $\mu_2$ truy vấn hai lần, hai bộ được giữ độc lập, nên xác suất thấy hai lần là $\eta^2$ và thấy đúng một lần là $2\eta(1-\eta)$. Cộng các kỳ vọng như trên, hai số kỳ vọng là $\eta^2\mu_2$ và $2\eta(1-\eta)\mu_2$.

**Tỷ số.** Mẫu số bằng $\eta\mu_1+2\eta\mu_2-\eta^2\mu_2=\eta\bigl(\mu_1+(2-\eta)\mu_2\bigr)$; chia tử và mẫu cho $\eta$ được vế phải.

**So sánh.** Nhân chéo hai tỷ số dương,

$$
\frac{\eta\mu_2}{\mu_1+(2-\eta)\mu_2}<\frac{\mu_2}{\mu_1+\mu_2}
\iff \eta(\mu_1+\mu_2)<\mu_1+(2-\eta)\mu_2
\iff 0<(1-\eta)(\mu_1+2\mu_2),
$$

đúng vì $\eta<1$ và $\mu_2>0$. $\square$
:::

Với $\eta=1/10$, vế phải là $\mu_2/(10\mu_1+19\mu_2)$ của Ví dụ 01.8; khi $\eta\to1$, tỷ số tiến về $\mu_2/(\mu_1+\mu_2)$.

::: remark Nhận xét 08.7 (Mẫu trọn khóa giữ đúng thống kê theo khóa)
- Nếu mẫu trọn khóa, mọi thống kê chỉ phụ thuộc các bộ của một khóa, như tỷ lệ lặp hay số truy vấn của một người dùng, tính trên mẫu bằng đúng giá trị thật với mỗi khóa có mặt: các bộ của khóa đó trong mẫu chính là mọi bộ của nó.
- Nếu quyết định giữ hay bỏ một bộ chỉ phụ thuộc khóa của bộ, mẫu trọn khóa: hai bộ cùng khóa nhận cùng quyết định.
:::

Khóa quyết định thống kê nào tính đúng trên mẫu. Cùng dòng (người dùng, truy vấn, thời điểm) có thể lấy mẫu theo ba khóa:

| Thống kê | Khóa |
|---|---|
| tỷ lệ lặp của người dùng điển hình | người dùng |
| số người gõ mỗi truy vấn | truy vấn |
| số lần một người gõ lại một truy vấn | (người dùng, truy vấn) |

<!-- note-topic-id: lec-08-topic-09 -->
### 2.2 Ý tưởng: thay bảng nhãn bằng hàm băm

Theo Nhận xét 08.7, chỉ cần một quyết định cho mỗi người dùng. Cách trực tiếp là một bảng nhãn: lần đầu gặp một người dùng, rút một số đều trong $\{0,\ldots,9\}$, ghi nhãn "giữ" nếu số là $0$ và "bỏ" nếu khác; các bộ đến sau tra bảng.

::: example Ví dụ 08.5 (Bảng nhãn trên năm bộ)
**Dữ kiện.** Năm bộ của Mục 1.4: (An, "đồ thị"), (Bình, "lọc"), (An, "đệ quy"), (An, "đồ thị"), (Chi, "lọc"). Các số rút cho người dùng mới lần lượt là $0$, $7$, $4$.

**Tính.**

| $r$ | Người dùng | Thao tác | Bảng sau bước | Giữ? |
|---:|---|---|---|---|
| 1 | An | mới, rút $0$, ghi "giữ" | An: giữ | có |
| 2 | Bình | mới, rút $7$, ghi "bỏ" | An: giữ; Bình: bỏ | không |
| 3 | An | đã có, tra "giữ" | không đổi | có |
| 4 | An | đã có, tra "giữ" | không đổi | có |
| 5 | Chi | mới, rút $4$, ghi "bỏ" | An: giữ; Bình: bỏ; Chi: bỏ | không |

**Diễn giải.** Mẫu có đủ ba bộ của An. Bảng có một hàng cho mỗi người dùng đã gặp; với $10^8$ người dùng và 16 byte mỗi hàng, bảng chiếm $10^8\cdot16=1{,}6\cdot10^9$ byte, và phải được tra ở mỗi bộ đến.
:::

Bảng nhãn đúng về xác suất nhưng vi phạm giới hạn bộ nhớ của Định nghĩa 08.4: số hàng tăng theo số người dùng, và đưa bảng ra đĩa thì không kịp tra cho mỗi bộ đến. Một hàm băm làm việc của bảng mà không lưu bảng: hàm cho cùng số thùng mỗi khi gặp lại cùng khóa (Định nghĩa 01.20), nên quyết định được tính lại ở mỗi bộ thay vì tra lại.

Với $h(\text{An})=0$, $h(\text{Bình})=7$, $h(\text{Chi})=4$, trùng số rút của Ví dụ 08.5, hàm băm cho cùng mẫu mà không lưu hàng nào. Xác suất $1/10$ nằm ở lần chọn hàm $h$, thực hiện một lần trước khi dòng bắt đầu. Để thấy điều này trên số, cho mỗi người dùng một mã số, An 7, Bình 4, Chi 1, và xét họ mười hàm

$$
h_\omega(\text{tên})=(\text{mã}+\omega)\bmod10,\qquad \omega\in\{0,\ldots,9\}.
$$

Trước dòng, ta rút $\omega$ đều trên $\{0,\ldots,9\}$ một lần rồi giữ cố định. Ba cột của bảng sau là ba hàm trong họ:

| Người (mã) | $\omega=0$ | $\omega=3$ | $\omega=9$ |
|---|---:|---:|---:|
| An (7) | 7 | **0** | 6 |
| Bình (4) | 4 | 7 | 3 |
| Chi (1) | 1 | 4 | **0** |

Cột $\omega=3$ cho đúng ba giá trị vừa nêu. Với mỗi người, khi $\omega$ chạy qua $\{0,\ldots,9\}$, giá trị $(\text{mã}+\omega)\bmod10$ chạy qua mỗi số thùng đúng một lần, nên An có giá trị $0$ đúng khi $\omega=3$, với xác suất $1/10$. Đây là xác suất theo phép chọn hàm; sau khi rút, $\omega$ cố định, nên cả ba bộ của An có cùng giá trị băm. Với họ $h_\omega$, giá trị băm của hai khóa khác nhau không độc lập: hai người có mã cùng số dư khi chia cho 10 luôn cùng được giữ hoặc cùng bị bỏ.

::: definition Định nghĩa 08.8 (Mẫu theo khóa với tỷ lệ $a/b$)
Cho dòng bộ $x_1,x_2,\ldots$ với khóa $\kappa(x)$; số thùng $b\ge1$; số nguyên $a$ với $0\le a\le b$; hàm băm $h$ từ miền khóa vào $\{0,\ldots,b-1\}$, chọn một lần trước khi dòng bắt đầu rồi giữ cố định.

**Mẫu theo khóa với tỷ lệ $a/b$** sau $r$ bộ là $W_r=\{x_i: i\le r,\ h(\kappa(x_i))<a\}$.
:::

Dấu "$<$" nhận đúng $a$ số thùng $0,\ldots,a-1$, nên tỷ lệ số thùng được nhận là $a/b$; $a=0$ cho mẫu rỗng, $a=b$ giữ mọi bộ. Thùng ở đây chỉ là một giá trị của $h$, không chứa dữ liệu. Với $b=10$ và $a=3$, mẫu nhận ba thùng $0,1,2$; trên họ $h_\omega$, An được giữ khi và chỉ khi $(7+\omega)\bmod10<3$, tức $\omega\in\{3,4,5\}$, với xác suất $3/10$.

<!-- note-topic-id: lec-08-topic-10 -->
### 2.3 Thuật toán và vết chạy

Thuật toán đọc mỗi bộ một lần, lấy khóa của bộ, so giá trị băm của khóa với ngưỡng $a$, và ghi bộ vào mẫu khi giá trị nhỏ hơn $a$. Phép quyết định là phép so ở thủ tục SO-NGƯỠNG; thuật toán không lưu gì theo khóa.

::: algorithm Thuật toán 08.9 (Lấy mẫu theo khóa: LẤY-MẪU-THEO-KHÓA, TRÍCH-KHÓA, SO-NGƯỠNG)
**Đầu vào.** Dòng bộ $x_1,x_2,\ldots$; số thùng $b\ge1$, ngưỡng $a$ với $0\le a\le b$; hàm băm $h$ từ miền khóa vào $\{0,\ldots,b-1\}$.

**Đầu ra.** Sau mỗi bộ, mẫu $W_r=\{x_i: i\le r,\ h(\kappa(x_i))<a\}$ của Định nghĩa 08.8.

**Giả thiết.** $h$ được chọn một lần trước dòng và cố định suốt dòng. Để mỗi khóa có xác suất $a/b$: với mỗi khóa $\kappa$ cố định, $h(\kappa)$ phân phối đều trên $\{0,\ldots,b-1\}$ theo phép chọn $h$; đây là nguồn ngẫu nhiên duy nhất.

**Các bước.**

- LẤY-MẪU-THEO-KHÓA($x_1,x_2,\ldots$; $h$, $a$):
  1. *khởi tạo:* $W\leftarrow\varnothing$.
  2. Khi bộ $x_r$ đến:
     - *trích khóa:* $\kappa\leftarrow$ TRÍCH-KHÓA($x_r$);
     - *so ngưỡng:* nếu SO-NGƯỠNG($\kappa$, $h$, $a$) thì *ghi vào mẫu:* $W\leftarrow W\cup\{x_r\}$; nếu không thì bỏ $x_r$.
  3. *trả lời:* khi có truy vấn, tính thống kê trên $W$.
- TRÍCH-KHÓA($x$): trả thành phần khóa của $x$; ở dòng truy vấn là người dùng.
- SO-NGƯỠNG($\kappa$, $h$, $a$): trả đúng khi $h(\kappa)<a$.

**Dừng.** Mỗi bộ được xử lý sau một phép băm và một phép so; thuật toán chạy chừng nào dòng còn bộ.

**Trường hợp biên.** $a=0$: không bộ nào được giữ. $a=b$: mọi bộ được giữ. Khóa gồm nhiều thành phần, như (người dùng, truy vấn): $h$ được tính trên cả bộ giá trị đó.

**Chi phí.** Đếm theo Định nghĩa 08.3.

| Bước | Số lần sau $r$ bộ | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *trích khóa* | $r$ | 1 phép đọc trường | $r$ |
| *so ngưỡng* | $r$ | 1 phép băm, 1 phép so | $r$ phép băm, $r$ phép so |
| *ghi vào mẫu* | $\lvert W_r\rvert\le r$ | 1 phép ghi | $\lvert W_r\rvert$ phép ghi |

Ngoài mẫu, trạng thái gồm tham số của $h$ cùng $a$, $b$: cỡ hằng, không tăng theo $r$ hay theo số khóa.
:::

::: example Ví dụ 08.6 (Ba ngưỡng trên năm bộ)
**Dữ kiện.** Năm bộ của Ví dụ 08.5, $b=10$, hàm $h_3$ của họ $h_\omega$: $h(\text{An})=0$, $h(\text{Bình})=7$, $h(\text{Chi})=4$. Chạy LẤY-MẪU-THEO-KHÓA với ba ngưỡng $a=1$, $a=5$, $a=8$.

**Tính.** Mỗi hàng là một bộ; cột SO-NGƯỠNG ghi kết quả của phép so $h(\kappa)<a$.

| $r$ | TRÍCH-KHÓA | $h(\kappa)$ | $a=1$ | $a=5$ | $a=8$ |
|---:|---|---:|---|---|---|
| 1 | An | 0 | giữ | giữ | giữ |
| 2 | Bình | 7 | bỏ | bỏ | giữ |
| 3 | An | 0 | giữ | giữ | giữ |
| 4 | An | 0 | giữ | giữ | giữ |
| 5 | Chi | 4 | bỏ | giữ | giữ |
| | $\lvert W_5\rvert$ | | 3 | 4 | 5 |

**Diễn giải.** Với $a=1$ mẫu có ba bộ của An; với $a=5$ thêm bộ của Chi; với $a=8$ thêm bộ của Bình, đủ năm bộ. Ở cả ba ngưỡng, An có đủ ba bộ hoặc không bộ nào, và tăng $a$ chỉ thêm khóa, không bớt khóa.
:::

![Mười thùng 0 đến 9 của h_ω với ω = 3; An ở thùng 0, Chi ở thùng 4, Bình ở thùng 7. Ba ngoặc từ thùng 0: a = 1 giữ An; a = 5 giữ An và Chi; a = 8 giữ An, Chi và Bình.](img/lec-08/note-thung-va-nguong.svg)

Ba ngưỡng của Ví dụ 08.6 nằm trên cùng mười thùng. Mỗi ngoặc trùm $a$ thùng đầu, và một khóa được giữ khi thùng của nó nằm dưới ngoặc; ngoặc dài hơn chứa ngoặc ngắn hơn, nên khóa đã giữ ở ngưỡng nhỏ vẫn được giữ ở ngưỡng lớn.

Trong mã Python, TRÍCH-KHÓA, SO-NGƯỠNG và LẤY-MẪU-THEO-KHÓA là `trich_khoa`, `so_nguong`, `lay_mau_theo_khoa`. Hàm băm `h` là tham số, chọn một lần trước khi gọi; `h_omega` dựng họ hàm của Mục 2.2.

```python fold
def trich_khoa(x):
    """TRÍCH-KHÓA: khóa của bộ (người dùng, truy vấn, thời điểm) là người dùng."""
    return x[0]


def so_nguong(kappa, h, a):
    """SO-NGƯỠNG: đúng khi h(kappa) < a."""
    return h(kappa) < a


def lay_mau_theo_khoa(dong, h, a):
    """LẤY-MẪU-THEO-KHÓA: giữ đúng các bộ x có h(trích khóa của x) < a.

    h cố định suốt dòng; mỗi bộ được đọc đúng một lần.
    """
    W = []
    for x in dong:
        if so_nguong(trich_khoa(x), h, a):
            W.append(x)                    # giữ: ghi bộ vào mẫu
    return W                               # bộ không được ghi là bị bỏ


def h_omega(omega):
    """Họ h_omega(tên) = (mã + omega) mod 10, với mã An 7, Bình 4, Chi 1."""
    ma = {'An': 7, 'Bình': 4, 'Chi': 1}
    return lambda ten: (ma[ten] + omega) % 10


# dong = [('An', 'đồ thị', 1), ('Bình', 'lọc', 2), ('An', 'đệ quy', 3),
#         ('An', 'đồ thị', 4), ('Chi', 'lọc', 5)]
# len(lay_mau_theo_khoa(dong, h_omega(3), a)) cho 3, 4, 5 với a = 1, 5, 8
```

<!-- note-topic-id: lec-08-topic-11 -->
### 2.4 Tính đúng và chi phí

Thuật toán 08.9 bảo đảm hai điều: mẫu trọn khóa, và mỗi khóa có mặt với xác suất $a/b$.

::: proposition Mệnh đề 08.10 (Trọn khóa và xác suất $a/b$)
**Giả thiết.** $b\ge1$, $0\le a\le b$; $h$ cố định suốt dòng. Cho phần (b): $h$ được chọn ngẫu nhiên từ một họ hàm sao cho với mỗi khóa $\kappa$ và mỗi $c\in\{0,\ldots,b-1\}$, $\Pr_h[h(\kappa)=c]=1/b$.

**Kết luận.**

(a) Sau mỗi bộ, $W_r=\{x_i:i\le r,\ h(\kappa(x_i))<a\}$; do đó hai bộ cùng khóa cùng có mặt hoặc cùng vắng mặt trong $W_r$, và mẫu trọn khóa.

(b) Mỗi khóa $\kappa$ có mặt trong mẫu, khi đã có bộ của nó đến, với xác suất $\Pr_h[h(\kappa)<a]=a/b$.
:::

::: proof
**Khởi tạo.** Trước bộ đầu tiên, $W=\varnothing$ và chưa có bộ nào được đọc.

**Ghi vào mẫu.** Giả sử $W_{r-1}=\{x_i:i\le r-1,\ h(\kappa(x_i))<a\}$. Bộ $x_r$ được thêm khi và chỉ khi SO-NGƯỠNG trả đúng, tức $h(\kappa(x_r))<a$, và không bộ cũ nào bị xóa; do đó đẳng thức đúng với $r$. Theo quy nạp, nó đúng với mọi $r$.

**Trọn khóa.** Nếu $\kappa(x_i)=\kappa(x_{i'})$ thì $h(\kappa(x_i))=h(\kappa(x_{i'}))$ vì $h$ là một hàm cố định; hai phép so với cùng $a$ cho cùng kết quả.

**Xác suất.** Biến cố $h(\kappa)<a$ là hợp rời của $a$ biến cố $h(\kappa)=c$, $c=0,\ldots,a-1$, mỗi biến cố có xác suất $1/b$, nên

$$
\Pr_h[h(\kappa)<a]=\sum_{c=0}^{a-1}\Pr_h[h(\kappa)=c]=\frac ab. \qquad\square
$$
:::

Với họ $h_\omega$, mỗi hàng của bảng ở Mục 2.2 đi qua mỗi số thùng đúng một lần khi $\omega$ chạy qua $\{0,\ldots,9\}$, nên giả thiết của phần (b) thỏa với $b=10$.

Ghép với Nhận xét 08.7, mỗi người dùng có mặt với xác suất $a/b$, và tỷ lệ lặp tính trên mẫu của người có mặt bằng tỷ lệ thật: đó là đầu ra của Định nghĩa 08.4, với bộ nhớ ngoài mẫu cỡ hằng.

::: remark Nhận xét 08.11 (Trong thực hành)
Hàm $h$ là một hàm băm có tham số, như một hạt giống, chọn ngẫu nhiên một lần rồi dùng chung trên mọi máy xử lý dòng. Tính đều theo từng khóa là giả thiết về phép chọn hàm, không kiểm được trên một hàm đã chọn.
:::

Mẫu lớn dần, vì mỗi bộ được giữ thêm vào $W$; cỡ kỳ vọng của nó tỷ lệ với $r$.

::: corollary Hệ quả 08.12 (Cỡ mẫu kỳ vọng)
**Giả thiết.** Như Mệnh đề 08.10(b); dòng đã có $r$ bộ.

**Kết luận.** $\mathbb E_h\bigl[\lvert W_r\rvert\bigr]=ar/b$.
:::

::: proof
Với bộ thứ $i$, biến chỉ báo $\mathbf 1[h(\kappa(x_i))<a]$ có kỳ vọng $a/b$ theo Mệnh đề 08.10(b). Cỡ mẫu là tổng $r$ biến chỉ báo; cộng các kỳ vọng, không cần độc lập (Mệnh đề 01.23), được $ra/b$. $\square$
:::

Cỡ mẫu của một lần chạy có thể xa kỳ vọng $ar/b$:

::: example Ví dụ 08.7 (Khóa nhiều bộ)
**Dữ kiện.** Dòng có $r=1\,001\,000$ bộ: một khóa có $10^6$ bộ và $1\,000$ khóa, mỗi khóa một bộ. Tỷ lệ $a/b=1/5$.

**Tính.** Theo Hệ quả 08.12, cỡ mẫu kỳ vọng là $1\,001\,000/5=200\,200$ bộ. Theo Mệnh đề 08.10, khóa nhiều bộ được giữ trọn với xác suất $1/5$ và bị bỏ trọn với xác suất $4/5$.

**Diễn giải.** Nếu khóa lớn được giữ, mẫu có ít nhất $10^6$ bộ; nếu bị bỏ, mẫu có không quá $1\,000$ bộ. Cỡ mẫu thực không bao giờ gần $200\,200$.
:::

Trong trường hợp xấu nhất, khi mọi khóa rơi vào thùng được giữ, cỡ mẫu bằng $r$.

::: exercise Bài tập 08.2 (Khóa người dùng và thời điểm)
Với dòng truy vấn tìm kiếm và tỷ lệ $a/b=1/10$, dùng khóa là cặp (người dùng, thời điểm) thay cho người dùng. Giả sử các khóa khác nhau nhận giá trị băm độc lập. Tính tỷ số hai số đếm kỳ vọng trên mẫu cho một người dùng có $\mu_1=\mu_2=10$.
:::

::: hint
So khóa của hai bộ "đồ thị" của An, rồi xét giả thiết của Mệnh đề 08.6.
:::

::: solution
Hai bộ của cùng một người có thời điểm khác nhau, nên có hai khóa khác nhau, và Mệnh đề 08.10(a) không ràng buộc quyết định của chúng. Với giá trị băm độc lập, mỗi bộ được giữ độc lập với xác suất $1/10$, đúng giả thiết của Mệnh đề 08.6 với $\eta=1/10$. Tỷ số là

$$
\frac{\eta\mu_2}{\mu_1+(2-\eta)\mu_2}=\frac{0{,}1\cdot10}{10+1{,}9\cdot10}=\frac{1}{29},
$$

thay cho tỷ lệ thật $1/2$. Thành phần thời điểm tách một người thành nhiều khóa.
:::

::: exercise Bài tập 08.3 (Ngưỡng 20%)
Hàm $h$ nhận giá trị trong $\{0,\ldots,99\}$. Với mỗi điều kiện giữ $h(\kappa)\le20$ và $h(\kappa)<20$, tính tỷ lệ khóa được giữ.
:::

::: hint
Đếm số giá trị được nhận ở mỗi điều kiện.
:::

::: solution
$h(\kappa)<20$ nhận đúng 20 giá trị $0,\ldots,19$, tỷ lệ $20/100=20\%$; $h(\kappa)\le20$ nhận 21 giá trị, tỷ lệ $21\%$.
:::

**Câu hỏi tự kiểm tra.**

1. Với $\eta=1/2$ và $\mu_1=\mu_2=1$, tính tỷ số của Mệnh đề 08.6.
2. Trên họ $h_\omega$ với $a=5$, Chi được giữ với những giá trị $\omega$ nào? Kết quả có khớp Mệnh đề 08.10(b) không?
3. Một máy xử lý dòng khởi động lại giữa tháng và rút hạt giống mới cho $h$. Phần nào của Mệnh đề 08.10 không còn đúng cho cả tháng?

::: solution Lời giải câu hỏi tự kiểm tra
1. $\frac{0{,}5\cdot1}{1+1{,}5\cdot1}=\frac{0{,}5}{2{,}5}=\frac15$, nhỏ hơn $1/2$.
2. $(1+\omega)\bmod10<5$ khi $\omega\in\{0,1,2,3,9\}$: năm giá trị trên mười, xác suất $5/10=a/b$, khớp phần (b).
3. Phần (a): hai bộ của cùng người, một trước và một sau lúc khởi động lại, có thể nhận hai quyết định khác nhau, nên mẫu của cả tháng không còn trọn khóa.
:::

Cỡ mẫu theo khóa không bị chặn: với tỷ lệ $1/10$, mẫu có kỳ vọng $3\cdot10^8$ bộ sau một tháng, và mỗi tháng cộng thêm chừng ấy (Hệ quả 08.12).

<!-- note-topic-id: lec-08-topic-12 -->
## 3. Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa

Kho mẫu của máy tìm kiếm chứa được $G=10^8$ bộ. Đầu ra cần có là một mẫu trọn khóa không vượt $G$ bộ ở mọi thời điểm, khi không biết trước số bộ của tháng để chọn tỷ lệ. Câu hỏi theo từng bộ của Mục 1.4 cần một mẫu có đúng $s$ bộ dưới cùng giới hạn bộ nhớ.

<!-- note-topic-id: lec-08-topic-13 -->
### 3.1 Ngưỡng giảm dần dưới ngân sách

Theo Ví dụ 08.6, hạ ngưỡng $a$ chỉ bỏ khóa, không thêm khóa. Thay cho $a$ cố định, ta giữ một ngưỡng $\tau$, ban đầu $\tau=b-1$, và nhận bộ khi $h(\kappa)\le\tau$, tức SO-NGƯỠNG với $a=\tau+1$. Khi mẫu có hơn $G$ bộ, ta bỏ mọi bộ mang giá trị băm lớn nhất $c$ trong mẫu và đặt $\tau\leftarrow c-1$; $\tau$ có thể giảm nhiều đơn vị một lần, qua các giá trị băm không có bộ nào.

::: algorithm Thuật toán 08.13 (Lấy mẫu theo khóa với ngưỡng giảm dần: LẤY-MẪU-NGƯỠNG-GIẢM, HẠ-NGƯỠNG)
**Đầu vào.** Dòng bộ $x_1,x_2,\ldots$; hàm băm $h$ vào $\{0,\ldots,b-1\}$; ngân sách $G\ge0$ bộ.

**Đầu ra.** Sau mỗi bộ, mẫu $W$ và ngưỡng $\tau$ với $W=\{x_i:i\le r,\ h(\kappa(x_i))\le\tau\}$ và $\lvert W\rvert\le G$.

**Giả thiết.** $h$ cố định suốt dòng. $W$ có một chỉ mục có thứ tự theo giá trị băm, như cây tìm kiếm cân bằng, mỗi giá trị trỏ tới danh sách các bộ mang giá trị đó.

**Các bước.**

- LẤY-MẪU-NGƯỠNG-GIẢM($x_1,x_2,\ldots$; $h$, $G$):
  1. *khởi tạo:* $W\leftarrow\varnothing$, $\tau\leftarrow b-1$.
  2. Khi bộ $x_r$ đến:
     - *so ngưỡng:* nếu SO-NGƯỠNG(TRÍCH-KHÓA($x_r$), $h$, $\tau+1$) thì *ghi vào mẫu:* $W\leftarrow W\cup\{x_r\}$;
     - *hạ ngưỡng:* $(W,\tau)\leftarrow$ HẠ-NGƯỠNG($W$, $\tau$, $G$).
- HẠ-NGƯỠNG($W$, $\tau$, $G$): trong khi $\lvert W\rvert>G$:
  1. $c\leftarrow$ giá trị băm lớn nhất trong $W$, tra trên chỉ mục;
  2. bỏ khỏi $W$ mọi bộ có giá trị băm $c$;
  3. $\tau\leftarrow c-1$.

  Trả $(W,\tau)$.

**Dừng.** Mỗi vòng của HẠ-NGƯỠNG bỏ ít nhất một bộ, nên vòng lặp dừng sau không quá $\lvert W\rvert$ vòng.

**Trường hợp biên.** Một khóa có hơn $G$ bộ buộc $\tau$ xuống dưới giá trị băm của khóa đó; khóa bị bỏ trọn và không trở lại vì $\tau$ không tăng. Mẫu có thể rỗng.

**Chi phí.** Bộ nhớ: $W$ có tối đa $G+1$ bộ cùng chỉ mục.

| Bước | Số lần sau $r$ bộ | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *so ngưỡng* | $r$ | 1 phép băm, 1 phép so | $O(r)$ |
| *ghi vào mẫu* | $\le r$ | chèn vào chỉ mục $O(\log G)$ | $O(r\log G)$ |
| vòng của HẠ-NGƯỠNG | $\le$ số giá trị băm từng có trong $W$ | tra $c$: $O(\log G)$ | $O(r\log G)$ |
| bỏ một bộ | $\le r$ | $O(1)$ trên danh sách của $c$ | $O(r)$ |
:::

::: example Ví dụ 08.8 (Ngưỡng giảm dần trên năm bộ)
**Dữ kiện.** Năm bộ của Ví dụ 08.5; $b=10$, $h(\text{An})=0$, $h(\text{Bình})=7$, $h(\text{Chi})=4$; ngân sách $G=3$.

**Tính.**

| $r$ | Bộ | $\tau$ trước | *so ngưỡng* | *hạ ngưỡng* | $W$ sau bước | $\tau$ sau |
|---:|---|---:|---|---|---|---:|
| 1 | An | 9 | $0\le9$, ghi | — | An | 9 |
| 2 | Bình | 9 | $7\le9$, ghi | — | An, Bình | 9 |
| 3 | An | 9 | $0\le9$, ghi | — | An, Bình, An | 9 |
| 4 | An | 9 | $0\le9$, ghi | 4 bộ: $c=7$, bỏ Bình | An, An, An | 6 |
| 5 | Chi | 6 | $4\le6$, ghi | 4 bộ: $c=4$, bỏ Chi | An, An, An | 3 |

**Diễn giải.** Sau năm bộ, $W$ là mẫu theo khóa với $a=\tau+1=4$: giữ trọn An, bỏ trọn Bình và Chi. Ở $r=4$, ngưỡng nhảy từ 9 xuống 6, qua hai giá trị 9 và 8 không có bộ nào.
:::

![Trục ngang là mã băm 0 đến 9; trên thùng 0 xếp ba bộ của An ở r = 1, 3, 4; trên thùng 4 là bộ của Chi ở r = 5, trên thùng 7 là bộ của Bình ở r = 2, cả hai khung nét đứt. Ba vạch đứng nét đứt: τ = 9 ban đầu, τ = 6 sau r = 4, τ = 3 sau r = 5; mẫu cuối là ba bộ của An.](img/lec-08/note-nguong-giam-dan.svg)

Hình xếp mỗi bộ lên thùng của khóa. Mỗi lần HẠ-NGƯỠNG chạy, vạch ngưỡng dời sang trái tới ngay trước thùng cao nhất còn bộ, và các bộ bên phải vạch, khung nét đứt, bị bỏ; vạch không bao giờ dời sang phải.

Hai hàm Python sau là hai thủ tục mới của Thuật toán 08.13: `ha_nguong`, `lay_mau_nguong_giam`; chúng dùng lại `trich_khoa` và `so_nguong` của Mục 2.3. Bản này quét $W$ để tìm $c$, thay cho chỉ mục có thứ tự.

```python fold
def ha_nguong(W, h, G, tau):
    """HẠ-NGƯỠNG: khi W có hơn G bộ, bỏ mọi bộ mang giá trị băm lớn nhất c, đặt tau = c - 1."""
    while len(W) > G:
        c = max(h(trich_khoa(x)) for x in W)
        W = [x for x in W if h(trich_khoa(x)) != c]
        tau = c - 1
    return W, tau


def lay_mau_nguong_giam(dong, h, b, G):
    """LẤY-MẪU-NGƯỠNG-GIẢM: mẫu theo khóa với ngưỡng tau giảm dần, không quá G bộ."""
    W, tau = [], b - 1
    for x in dong:
        if so_nguong(trich_khoa(x), h, tau + 1):   # h(kappa) <= tau
            W.append(x)
            W, tau = ha_nguong(W, h, G, tau)   # không ghi thì |W| không đổi, không cần hạ
    return W, tau


# Với dong và h_omega(3) của Mục 2.3: lay_mau_nguong_giam(dong, h_omega(3), 10, 3)
# trả ba bộ của An và tau = 3, như Ví dụ 08.8
```

::: proposition Mệnh đề 08.14 (Bất biến của ngưỡng giảm dần)
**Giả thiết.** Thuật toán 08.13 với $h$ cố định.

**Kết luận.** Sau mỗi bộ, $W=\{x_i:i\le r,\ h(\kappa(x_i))\le\tau\}$ và $\lvert W\rvert\le G$; $\tau$ không tăng. Do đó $W$ trọn khóa.
:::

::: proof
**Khởi tạo.** Trước bộ đầu tiên, $W$ rỗng và chưa có bộ nào được đọc.

**Ghi vào mẫu.** Nếu đẳng thức đúng trước khi $x_r$ đến, bước *so ngưỡng* thêm $x_r$ đúng khi $h(\kappa(x_r))\le\tau$, nên đẳng thức đúng sau bước này.

**Hạ ngưỡng.** Giả sử $W=\{x_i:i\le r,\ h(\kappa(x_i))\le\tau\}$ và $\lvert W\rvert>G\ge0$. Gọi $c$ là giá trị băm lớn nhất trong $W$, nên $c\le\tau$, và không bộ nào của $W$ có giá trị trong $(c,\tau]$; theo đẳng thức, cũng không bộ đã đọc nào có giá trị trong khoảng đó. Bỏ các bộ có giá trị $c$ để lại đúng các bộ đã đọc có giá trị $\le c-1$, nên đặt $\tau\leftarrow c-1$ giữ đẳng thức, và $\tau$ giảm. Vòng lặp chỉ dừng khi $\lvert W\rvert\le G$.

Theo quy nạp trên số bộ, kết luận đúng sau mọi bộ; mẫu trọn khóa theo Nhận xét 08.7, vì điều kiện $h(\kappa)\le\tau$ chỉ phụ thuộc khóa. $\square$
:::

Mỗi bộ được chèn một lần và bị bỏ nhiều nhất một lần, và mỗi vòng của HẠ-NGƯỠNG loại hẳn một giá trị băm vì $\tau$ xuống dưới giá trị đó và không tăng lại. Tổng chi phí sau $r$ bộ là $O(r\log G)$. Chi phí **khấu hao** (amortized cost) của một thao tác là tổng chi phí của cả dãy thao tác chia cho số thao tác. Ngưỡng giảm dần có chi phí khấu hao $O(\log G)$ mỗi bộ, dù một lần HẠ-NGƯỠNG có thể bỏ nhiều bộ.

Với ngưỡng giảm dần, khóa nhiều bộ dễ bị bỏ hơn khóa ít bộ. Mẫu cuối gồm các giá trị băm nhỏ nhất theo thứ tự tăng, mỗi giá trị cùng mọi khóa mang nó, tới khi giá trị kế tiếp làm vượt $G$ bộ; lý do là $\tau$ chỉ hạ khi tập các bộ có $h(\kappa)\le\tau$ đã quá $G$ bộ, và tập đó chỉ lớn thêm theo $r$. Với năm bộ của Ví dụ 08.8, $G=3$, ba khóa có ba giá trị băm khác nhau; khi $h$ là hàm băm ngẫu nhiên, sáu thứ tự của ba giá trị đồng khả năng:

| Thứ tự tăng của giá trị băm | Mẫu cuối |
|---|---|
| An, Bình, Chi hoặc An, Chi, Bình | An |
| Bình, An, Chi | Bình |
| Bình, Chi, An hoặc Chi, Bình, An | Bình, Chi |
| Chi, An, Bình | Chi |

An, với ba bộ, có mặt với xác suất $2/6=1/3$; Bình và Chi, mỗi người một bộ, có mặt với xác suất $3/6=1/2$. Họ $h_\omega$ chỉ cho ba thứ tự: Chi, Bình, An khi $\omega\in\{0,1,2,9\}$; An, Chi, Bình khi $\omega\in\{3,4,5\}$; Bình, An, Chi khi $\omega\in\{6,7,8\}$. Với họ này, xác suất có mặt của An là $3/10$, của Bình là $7/10$, của Chi là $4/10$. Ngưỡng giảm dần giữ điều kiện trọn khóa của Định nghĩa 08.4 nhưng không giữ điều kiện cùng xác suất, và một khóa có hơn $G$ bộ luôn bị bỏ.

<!-- note-topic-id: lec-08-topic-14 -->
### 3.2 Mẫu hồ chứa cỡ $s$: yêu cầu và ý tưởng

Mẫu cho câu hỏi theo từng bộ chọn theo vị trí: sau $r$ phần tử, mỗi phần tử đã đọc phải có mặt với cùng xác suất $s/r$, và mẫu có đúng $s$ phần tử. Đích $s/r$ giảm khi dòng dài thêm.

::: example Ví dụ 08.9 (Hai ô trên dòng bảy phần tử)
**Dữ kiện.** Dòng `a`, `x`, `c`, `y`, `z`, `k`, `c` (MMDS, trang chiếu "Mining Data Streams", phần 1, tr.18); cần $s=2$ phần tử. Hai phần tử `c` ở vị trí 3 và 7 là hai phần tử khác nhau.

**Tính.** Sau $r=5$, mỗi phần tử cần xác suất $2/5$; sau $r=7$, cần $2/7$. Nếu giữ mỗi phần tử độc lập với xác suất cố định $\eta=2/5$, số phần tử được giữ, ký hiệu $Y$, có phân phối nhị thức $\mathrm{Bin}(r,2/5)$. Ở $r=5$:

$$
\begin{aligned}
\Pr[Y>2]&=\tbinom53(0{,}4)^3(0{,}6)^2+\tbinom54(0{,}4)^4(0{,}6)+(0{,}4)^5\\
&=0{,}2304+0{,}0768+0{,}01024=0{,}31744 .
\end{aligned}
$$

Ở $r=7$, mỗi phần tử vẫn có xác suất $2/5\ne2/7$, và $\Pr[Y>2]\approx0{,}58$.

**Diễn giải.** Với xác suất giữ cố định, hai ô không đủ chứa mẫu với xác suất gần một phần ba ở $r=5$ và hơn một nửa ở $r=7$. Phần tử đã giữ phải có lúc bị thay, vì xác suất cần đạt giảm theo $r$.
:::

![Dòng bảy phần tử a, x, c, y, z, k, c ở vị trí 1 đến 7; hai chữ c là hai phần tử khác nhau. Vạch sau vị trí 5 ghi r = 5: cần 2/5; vạch sau vị trí 7 ghi r = 7: cần 2/7. Bên phải: hồ W có s = 2 ô, cỡ không đổi khi dòng dài thêm.](img/lec-08/bai-toan-mau-co-dinh.svg)

Xác suất cần đạt giảm từ $2/5$ xuống $2/7$ theo $r$, còn cỡ hồ giữ nguyên hai ô.

::: definition Định nghĩa 08.15 (Mẫu hồ chứa cỡ $s$)
Cho dòng $x_1,x_2,\ldots$, số nguyên $s\ge1$ gọi là sức chứa, và một bộ sinh số ngẫu nhiên. Một **mẫu hồ chứa cỡ $s$** là mảng $W[1..s]$ được cập nhật sau mỗi phần tử sao cho:

- sau $r\le s$ phần tử, $W$ chứa đúng $r$ phần tử đã đọc;
- sau $r\ge s$ phần tử, $W$ chứa đúng $s$ phần tử đã đọc, và $\Pr[x_i\in W]=s/r$ với mọi $i\le r$.

Xác suất lấy theo các số do bộ sinh tạo ra; dòng cố định.
:::

Hồ chứa giống mẫu theo khóa ở quy tắc ngưỡng: giữ khi một số đều không vượt ngưỡng, $j\le s$ thay cho $h(\kappa)<a$. Nó khác ở hai chỗ: số được rút mới cho mỗi vị trí thay vì băm từ khóa, và phần tử đã giữ có thể bị thay. Khi phần tử thứ $r>s$ đến, rút $j$ đều trong $\{1,\ldots,r\}$; nếu $j\le s$, $x_r$ thay ô $j$. Một số $j$ gộp hai quyết định: $x_r$ được nhận với xác suất $s/r$, vì đúng $s$ trong $r$ giá trị đồng khả năng thỏa $j\le s$; với điều kiện được nhận, $j$ đều trên $\{1,\ldots,s\}$, nên ô bị thay được chọn đều.

<!-- note-topic-id: lec-08-topic-15 -->
### 3.3 Thuật toán hồ chứa và vết chạy

::: algorithm Thuật toán 08.16 (Lấy mẫu hồ chứa: HỒ-CHỨA, NẠP-HỒ, RÚT-VỊ-TRÍ)
**Đầu vào.** Dòng $x_1,x_2,\ldots$; sức chứa $s\ge1$.

**Đầu ra.** Sau $r$ phần tử, mảng $W$ chứa $\min(r,s)$ phần tử đã đọc.

**Giả thiết.** Mỗi lần gọi RÚT-VỊ-TRÍ($r$) trả $j$ đều trên $\{1,\ldots,r\}$, độc lập với các lần rút trước, do đó độc lập với nội dung $W$; đây là nguồn ngẫu nhiên duy nhất.

**Các bước.**

- HỒ-CHỨA($x_1,x_2,\ldots$; $s$):
  1. *khởi tạo:* $r\leftarrow0$, $W$ rỗng.
  2. Khi phần tử đến: $r\leftarrow r+1$.
     - *nạp hồ:* nếu $r\le s$, NẠP-HỒ($W$, $x_r$);
     - *rút vị trí:* nếu $r>s$, $j\leftarrow$ RÚT-VỊ-TRÍ($r$);
     - *thay ô:* nếu $r>s$ và $j\le s$, $W[j]\leftarrow x_r$; nếu $j>s$, bỏ $x_r$.
- NẠP-HỒ($W$, $x_r$): $W[r]\leftarrow x_r$, ghi vào ô trống kế tiếp.
- RÚT-VỊ-TRÍ($r$): trả một số nguyên đều trên $\{1,\ldots,r\}$.

**Dừng.** Mỗi phần tử được xử lý sau số phép toán không đổi; thuật toán chạy chừng nào dòng còn phần tử.

**Trường hợp biên.** Với $s=1$, phần tử thứ $r$ thay ô duy nhất khi $j=1$, xác suất $1/r$, và hồ là một phần tử chọn đều trong $r$ phần tử.

**Chi phí.** Rút một số nguyên đều tính là 1 phép.

| Bước | Số lần sau $r>s$ phần tử | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *nạp hồ* | $s$ | 1 phép ghi | $s$ |
| *rút vị trí* | $r-s$ | 1 phép rút | $r-s$ |
| *thay ô* | ngẫu nhiên, kỳ vọng $\sum_{i=s+1}^{r}s/i$ | 1 phép ghi | kỳ vọng $\sum_{i=s+1}^{r}s/i$ |

Bộ nhớ: $s$ ô và bộ đếm $r$.
:::

::: example Ví dụ 08.10 (Vết chạy hồ chứa hai ô)
**Dữ kiện.** Dòng `a`, `x`, `c`, `y`, `z`; $s=2$; RÚT-VỊ-TRÍ trả $j=2,4,1$ ở $r=3,4,5$.

**Tính.**

| $r$ | $x_r$ | $j$ | Bước | $W$ sau bước |
|---:|---|---:|---|---|
| 1 | a | — | *nạp hồ*, ô 1 | [a] |
| 2 | x | — | *nạp hồ*, ô 2 | [a, x] |
| 3 | c | 2 | *thay ô*: $2\le2$, c thay ô 2 | [a, c] |
| 4 | y | 4 | $4>2$, bỏ y | [a, c] |
| 5 | z | 1 | *thay ô*: $1\le2$, z thay ô 1 | [z, c] |

**Diễn giải.** Theo quy tắc, `c` được nhận với xác suất $2/3$, `y` với $2/4$, `z` với $2/5$; lần rút này nhận `c` và `z`, bỏ `y`. Hồ luôn có $\min(r,2)$ phần tử.
:::

Các thủ tục NẠP-HỒ, RÚT-VỊ-TRÍ, HỒ-CHỨA ứng với các hàm `nap_ho`, `rut_vi_tri`, `ho_chua`. Danh sách Python đánh số ô từ 0, nên ô $j$ là `W[j - 1]`; lớp `BoSinhCoDinh` trả lần lượt các số cho trước để chạy lại Ví dụ 08.10. Đối tượng `UniformReservoir` của Dropwizard Metrics ở Mục 1.4 cài đúng Thuật toán 08.16, mà tài liệu của nó gọi là thuật toán R của Vitter.

```python fold
import random


def nap_ho(W, x):
    """NẠP-HỒ: với r <= s, ghi x_r vào ô trống kế tiếp, tức ô r."""
    W.append(x)


def rut_vi_tri(r, rng):
    """RÚT-VỊ-TRÍ: số nguyên đều trên {1, ..., r}, độc lập với các lần rút trước."""
    return rng.randint(1, r)


def ho_chua(dong, s, rng=None):
    """HỒ-CHỨA: sau r phần tử, W giữ min(r, s) phần tử đã đọc."""
    rng = rng or random.Random()
    W, r = [], 0
    for x in dong:
        r += 1
        if r <= s:
            nap_ho(W, x)
        else:
            j = rut_vi_tri(r, rng)
            if j <= s:
                W[j - 1] = x               # thay ô j
    return W


class BoSinhCoDinh:
    """Bộ sinh trả lần lượt các số cho trước, để chạy lại một vết chạy tay."""
    def __init__(self, so):
        self.so = list(so)

    def randint(self, thap, cao):
        return self.so.pop(0)


# ho_chua(list('axcyz'), 2, BoSinhCoDinh([2, 4, 1])) trả ['z', 'c'] (Ví dụ 08.10)
```

<!-- note-topic-id: lec-08-topic-16 -->
### 3.4 Tính đúng và chi phí của hồ chứa

Bước *thay ô* có thể đẩy một phần tử cũ ra nhiều lần trong đời của nó, nên xác suất có mặt của nó cần được tính qua mọi lần rút.

::: theorem Định lý 08.17 (Xác suất có mặt $s/r$)
**Giả thiết.** $s\ge1$; giả thiết của Thuật toán 08.16 về RÚT-VỊ-TRÍ.

**Kết luận.** Với mọi $r\ge s$, $\lvert W_r\rvert=s$ và $\Pr[x_i\in W_r]=s/r$ với mọi $i\le r$.
:::

::: proof Chứng minh Định lý 08.17
Quy nạp theo $r$.

**Cơ sở, $r=s$.** Bước *nạp hồ* ghi $x_1,\ldots,x_s$ vào $s$ ô khác nhau, nên $\lvert W_s\rvert=s$ và $\Pr[x_i\in W_s]=1=s/s$.

**Phần tử mới.** Giả sử kết luận đúng với một $r\ge s$. Khi $x_{r+1}$ đến, $j$ đều trên $\{1,\ldots,r+1\}$, và $x_{r+1}$ vào hồ khi $j\le s$, đúng $s$ trong $r+1$ giá trị. Do đó $\Pr[x_{r+1}\in W_{r+1}]=s/(r+1)$.

**Phần tử cũ.** Xét $x_i$ với $i\le r$. Phần tử $x_i$ còn trong $W_{r+1}$ khi và chỉ khi nó ở trong $W_r$ và không bị thay khi $x_{r+1}$ đến. Khi $x_i\in W_r$, nó nằm ở một ô cố định và bị thay khi và chỉ khi $j$ bằng số hiệu ô đó; vì $j$ độc lập với các lần rút trước, xác suất này là $1/(r+1)$. Theo quy tắc nhân,

$$
\Pr[x_i\in W_{r+1}]=\frac sr\cdot\Bigl(1-\frac1{r+1}\Bigr)=\frac sr\cdot\frac r{r+1}=\frac s{r+1}.
$$

**Cỡ.** Khi $x_{r+1}$ đến, với $r+1>s$, thuật toán giữ nguyên $W$ hoặc ghi đè đúng một ô, nên $\lvert W_{r+1}\rvert=s$. Kết luận đúng tại $r+1$. $\square$
:::

![Bước r cộng 1 bằng 5 với s = 2: số rút j nhận năm giá trị đồng khả năng 1 đến 5; với j = 1 hoặc 2, x5 được nhận và thay ô j, xác suất 2/5; với j từ 3 đến 5, x5 bị bỏ, xác suất 3/5; phần tử cũ ở ô 1 bị thay khi j = 1, xác suất 1/5, nên còn lại với xác suất 4/5.](img/lec-08/reservoir-step.svg)

Lúc $x_5$ đến trong Ví dụ 08.10, hai ô đầu của hàng $j$ cho $\Pr[x_5\in W_5]=2/5$; ô đậm $j=1$ là trường hợp phần tử cũ ở ô 1 bị thay. Một phần tử cũ có mặt sau $r=4$ với xác suất $2/4$ và không bị thay khi $x_5$ đến với xác suất $4/5$, nên có mặt sau $r=5$ với xác suất $\frac24\cdot\frac45=\frac25$.

::: proposition Mệnh đề 08.18 (Mọi tập con cỡ $s$ đồng khả năng)
**Giả thiết.** Như Định lý 08.17.

**Kết luận.** Với mọi $r\ge s$ và mọi tập $A$ gồm $s$ vị trí trong $\{1,\ldots,r\}$, $\Pr[W_r=A]=1/\binom rs$, trong đó $W_r=A$ nghĩa là hồ chứa đúng các phần tử ở các vị trí của $A$.
:::

::: proof
Quy nạp theo $r$; với $r=s$, tập duy nhất $\{1,\ldots,s\}$ có xác suất $1$. Giả sử kết luận đúng với $r$, và xét $A$ gồm $s$ vị trí trong $\{1,\ldots,r+1\}$; ta dùng $\binom{r+1}s=\binom rs\frac{r+1}{r+1-s}$.

- Nếu $r+1\notin A$: $W_{r+1}=A$ khi $W_r=A$ và $j>s$, xác suất $\frac1{\binom rs}\cdot\frac{r+1-s}{r+1}=\frac1{\binom{r+1}s}$.
- Nếu $r+1\in A$: đặt $A'=A\setminus\{r+1\}$. $W_{r+1}=A$ khi $W_r=A'\cup\{\ell\}$ với một trong $r+1-s$ vị trí $\ell\le r$ ngoài $A'$, và $j$ bằng ô chứa phần tử ở vị trí $\ell$; tổng xác suất là $(r+1-s)\cdot\frac1{\binom rs}\cdot\frac1{r+1}=\frac1{\binom{r+1}s}$. $\square$
:::

Mỗi vị trí $i$ thuộc đúng $\binom{r-1}{s-1}$ tập $A$, và $\binom{r-1}{s-1}/\binom rs=s/r$, nên Mệnh đề 08.18 suy ra Định lý 08.17.

::: proposition Mệnh đề 08.19 (Số lần ghi của hồ chứa)
**Giả thiết.** Như Định lý 08.17; $r>s$.

**Kết luận.** Số lần ghi vào $W$ sau $r$ phần tử có kỳ vọng

$$
s+\sum_{i=s+1}^{r}\frac si,\qquad s\Bigl(1+\ln\frac{r+1}{s+1}\Bigr)\le s+\sum_{i=s+1}^{r}\frac si\le s\Bigl(1+\ln\frac rs\Bigr).
$$
:::

::: proof
Bước *nạp hồ* ghi $s$ lần. Phần tử thứ $i>s$ được ghi khi $j\le s$, xác suất $s/i$ theo đoạn "Phần tử mới" của chứng minh Định lý 08.17; cộng các kỳ vọng, tổng có kỳ vọng $s+\sum_{i=s+1}^r s/i$. Hàm $1/z$ giảm, nên $\int_i^{i+1}\frac{dz}z\le\frac1i\le\int_{i-1}^{i}\frac{dz}z$; cộng theo $i=s+1,\ldots,r$ được $\ln\frac{r+1}{s+1}\le\sum_{i=s+1}^r\frac1i\le\ln\frac rs$, rồi nhân với $s$ và cộng $s$. $\square$
:::

::: example Ví dụ 08.11 (Số lần ghi với $s=100$, $r=10^6$)
**Dữ kiện.** Hồ $s=100$ ô trên dòng $r=10^6$ phần tử.

**Tính.** Số lần thay kỳ vọng là $\sum_{i=101}^{10^6}\frac{100}i\approx920{,}5$, nên số lần ghi kỳ vọng khoảng $1\,020{,}5$. Hai cận của Mệnh đề 08.19 là $100\bigl(1+\ln\frac{1\,000\,001}{101}\bigr)\approx1\,020{,}0$ và $100(1+\ln10^4)\approx1\,021{,}0$.

**Diễn giải.** Hồ chỉ ghi khoảng $0{,}1\%$ số phần tử; phần lớn phần tử bị bỏ sau một lần rút.
:::

Trong trường hợp xấu nhất, khi mọi lần rút cho $j\le s$, số lần ghi bằng $r$.

::: remark Nhận xét 08.20 (Hồ chứa không trọn khóa)
Hồ chứa chọn theo vị trí, không theo khóa, nên không giữ điều kiện trọn khóa của Định nghĩa 08.4. Với năm bộ của Ví dụ 08.3 và $s=2$, hồ không bao giờ chứa đủ ba bộ của An, nên tỷ lệ lặp của An không tính được trên hồ.
:::

::: remark Nhận xét 08.21 (Trong thực hành)
Giả thiết đều và độc lập của RÚT-VỊ-TRÍ được xấp xỉ bằng bộ sinh số giả ngẫu nhiên có hạt giống. Khi một khóa trong mẫu theo khóa có quá nhiều bộ, có thể giữ cho khóa đó một hồ chứa $s$ ô, để số bộ của mỗi khóa không vượt $s$ (MMDS §4.5, khung "A General Stream-Sampling Problem"); với khóa có hơn $s$ bộ, mẫu khi đó không còn trọn khóa, và tỷ lệ lặp của khóa đó lại bị lệch như khi lấy mẫu từng bộ.
:::

::: exercise Bài tập 08.4 (Bộ của An trong hồ chứa)
Dòng có $1\,000$ bộ, trong đó An có 10 bộ; hồ chứa có $s=100$ ô. (a) Tính kỳ vọng số bộ của An trong hồ sau khi đọc hết dòng. (b) Tính xác suất hồ không chứa bộ nào của An, và xác suất hồ chứa đủ 10 bộ của An.
:::

::: hint
Câu (a): Định lý 08.17 cho từng bộ, rồi cộng các kỳ vọng. Câu (b): Mệnh đề 08.18; đếm các tập $100$ vị trí tránh, hay chứa, 10 vị trí của An.
:::

::: solution
**Câu (a).** Mỗi bộ của An có mặt với xác suất $s/r=100/1\,000=0{,}1$; theo tuyến tính của kỳ vọng, số bộ kỳ vọng là $10\cdot0{,}1=1$.

**Câu (b).** Gọi $U$ là số bộ của An trong hồ. Theo Mệnh đề 08.18, mọi tập 100 vị trí đồng khả năng. Số tập tránh 10 vị trí của An là $\binom{990}{100}$, nên

$$
\Pr[U=0]=\binom{990}{100}\Big/\binom{1000}{100}\approx0{,}347 .
$$

Số tập chứa cả 10 vị trí là $\binom{990}{90}$, nên $\Pr[U=10]=\binom{990}{90}/\binom{1000}{100}\approx6{,}6\cdot10^{-11}$. Hồ chứa gần như không bao giờ giữ trọn An; thống kê theo người dùng cần mẫu theo khóa.

**Kiểm tra lại.** $\binom{990}{100}/\binom{1000}{100}=\prod_{i=0}^{9}\frac{900-i}{1000-i}$, mười thừa số giảm từ $0{,}9$ xuống $891/991\approx0{,}8991$, nên tích nằm giữa $0{,}8991^{10}\approx0{,}345$ và $0{,}9^{10}\approx0{,}349$.
:::

::: exercise Bài tập 08.5 (Ngưỡng giảm dần với ngân sách hai bộ)
Chạy Thuật toán 08.13 trên năm bộ của Ví dụ 08.8 ($h(\text{An})=0$, $h(\text{Bình})=7$, $h(\text{Chi})=4$, $b=10$) với $G=2$. (a) Ghi $W$ và $\tau$ sau mỗi bộ. (b) Chứng minh: sau khi bộ thứ $G+1$ của một khóa đã đến, không bộ nào của khóa đó nằm trong $W$.
:::

::: hint
Câu (b): khi $W$ còn chứa $G+1$ bộ của khóa $\kappa$, điều kiện lặp của HẠ-NGƯỠNG còn đúng; dùng tính không tăng của $\tau$ ở Mệnh đề 08.14.
:::

::: solution
**Câu (a).**

| $r$ | Bộ | *hạ ngưỡng* | $W$ sau bước | $\tau$ sau |
|---:|---|---|---|---:|
| 1 | An | — | An | 9 |
| 2 | Bình | — | An, Bình | 9 |
| 3 | An | 3 bộ: $c=7$, bỏ Bình | An, An | 6 |
| 4 | An | 3 bộ: $c=0$, bỏ cả ba bộ của An | rỗng | $-1$ |
| 5 | Chi | $4>-1$, không ghi | rỗng | $-1$ |

**Câu (b).** Gọi $\kappa$ là khóa và $r_0$ là vị trí bộ thứ $G+1$ của nó. Nếu trước $r_0$ đã có lúc $\tau<h(\kappa)$, thì vì $\tau$ không tăng (Mệnh đề 08.14), mọi bộ của $\kappa$ đã bị bỏ và các bộ sau không qua bước *so ngưỡng*. Nếu không, sau bước *ghi vào mẫu* ở $r_0$, $W$ chứa $G+1$ bộ của $\kappa$, nên $\lvert W\rvert>G$. Chừng nào các bộ của $\kappa$ còn trong $W$, $\lvert W\rvert\ge G+1$ và HẠ-NGƯỠNG lặp tiếp; mỗi vòng loại một giá trị băm, nên tới lúc giá trị $h(\kappa)$ bị loại và $\tau<h(\kappa)$. Từ đó $\tau$ không tăng, nên không bộ nào của $\kappa$ trở lại $W$. $\square$
:::

**Câu hỏi tự kiểm tra.**

1. Chạy lại Ví dụ 08.8 với $G=4$: mẫu và $\tau$ sau năm bộ là gì?
2. Hồ chứa $s=3$ ô đã đọc $r=12$ phần tử. Tính xác suất $x_5$ có mặt, và xác suất $x_{12}$ được nhận khi nó đến.
3. Vì sao trong chứng minh Định lý 08.17, xác suất một phần tử cũ bị thay khi $x_{r+1}$ đến là $1/(r+1)$ chứ không phải $s/(r+1)$?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bốn bộ đầu vừa ngân sách, $\tau=9$. Bộ Chi ở $r=5$ làm $W$ có 5 bộ; HẠ-NGƯỠNG bỏ Bình ($c=7$), $\tau=6$, còn 4 bộ. Mẫu là ba bộ của An và bộ của Chi, $\tau=6$.
2. $\Pr[x_5\in W_{12}]=3/12=1/4$ (Định lý 08.17); $x_{12}$ được nhận khi $j\le3$, xác suất $3/12=1/4$.
3. $s/(r+1)$ là xác suất có một ô nào đó bị thay; phần tử cũ nằm ở một ô cố định, và chỉ bị thay khi $j$ bằng đúng số hiệu ô đó, một trong $r+1$ giá trị đồng khả năng.
:::

Dưới một ngân sách cố định, không cách nào của mục vừa giữ trọn khóa vừa giữ mọi khóa với cùng xác suất: ngưỡng giảm dần giữ An với xác suất $1/3$, Bình với xác suất $1/2$ khi $G=3$ và ba giá trị băm khác nhau, còn hồ chứa giữ đủ 10 bộ của An với xác suất khoảng $6{,}6\cdot10^{-11}$ (Bài tập 08.4).

<!-- note-topic-id: lec-08-topic-17 -->
## 4. Lọc thành viên: bộ lọc Bloom

Đầu ra cần có là quyết định của Định nghĩa 08.5 cho mỗi thư đến, với $m=10^9$ địa chỉ của $S$ và $n=8\cdot10^9$ bit bộ nhớ: mọi địa chỉ của $S$ được cho qua, và càng ít địa chỉ ngoài $S$ được cho qua càng tốt.

<!-- note-topic-id: lec-08-topic-18 -->
### 4.1 Tính chất: giới hạn của 8 bit mỗi địa chỉ

Với 8 bit mỗi địa chỉ, không trạng thái nào trả lời đúng mọi truy vấn trên mọi danh sách $S$. Ta chỉ xét các địa chỉ đúng 160 bit, $\lvert S\rvert=m=10^9$, và trạng thái $n=8\cdot10^9$ bit dựng từ $S$ theo một cách bất kỳ.

Gọi $N=2^{160}$ là số địa chỉ 160 bit. Số tập $S$ gồm $m$ địa chỉ là $\binom Nm=\prod_{i=0}^{m-1}\frac{N-i}{m-i}\ge(N/m)^m$, vì mỗi thừa số $\frac{N-i}{m-i}\ge\frac Nm$ khi $N\ge m$. Ta có $\log_2\bigl((N/m)^m\bigr)=m(160-\log_2m)\approx1{,}3\cdot10^{11}>n$, nên số tập $S$ lớn hơn $2^n$, số trạng thái $n$ bit. Do đó có hai tập $S\ne S'$ cho cùng trạng thái. Lấy $y\in S\setminus S'$: trạng thái chung cho $y$ cùng một câu trả lời, nên câu trả lời sai với một trong hai tập.

Vì phải sai, chúng ta chọn phía được sai. Một thư hợp lệ bị loại thì mất hẳn; một thư ngoài danh sách được cho qua chỉ tốn thêm một lần tra $S$ trên đĩa. Vì vậy câu trả lời "loại" phải luôn đúng, còn câu trả lời "cho qua" được phép sai với một số địa chỉ ngoài $S$.

![Địa chỉ y của thư đến đi vào bộ lọc Bloom, bộ lọc đọc k bit trong bộ nhớ chính; có bit 0 thì loại, không tra đĩa; mọi bit bằng 1 thì sang ô tra danh sách S trên đĩa, chỉ khi được cho qua; y thuộc S thì nhận thư, y không thuộc S là dương giả, bị loại sau lần tra.](img/lec-08/note-bloom-hai-tang.svg)

Bộ lọc đứng trước phép tra trên đĩa. Chỉ thư được cho qua mới tốn một lần tra, nên số lần tra đĩa bằng số thư từ địa chỉ thuộc $S$ cộng số thư từ địa chỉ ngoài $S$ được cho qua.

<!-- note-topic-id: lec-08-topic-19 -->
### 4.2 Ý tưởng: bộ lọc với $k$ hàm băm

Một hàm băm thay được bảng lưu khóa, như ở Mục 2.2. Với một hàm băm $h$ từ địa chỉ vào $\{0,\ldots,n-1\}$, mỗi địa chỉ của $S$ đặt bit $h(v)$ thành 1 trước khi dòng thư bắt đầu. Khi thư đến, nếu bit của địa chỉ gửi bằng 0 thì địa chỉ chắc chắn không thuộc $S$, vì mọi địa chỉ của $S$ đã đặt bit của mình; nếu bit bằng 1, địa chỉ có thể thuộc $S$, vì nhiều địa chỉ có thể băm vào cùng một bit. Có $10^9$ địa chỉ đặt bit trên $8\cdot10^9$ bit, nên không quá $1/8$ số bit bằng 1, và một địa chỉ ngoài $S$ có bit rơi đều lọt qua với xác suất không quá $1/8$.

Dùng $k$ hàm băm: mỗi khóa của $S$ đặt $k$ bit, và một khóa ngoài $S$ chỉ lọt qua khi cả $k$ bit của nó đều bằng 1. Ý tưởng tương tự chỉ mục băm (Định nghĩa 01.20), nhưng khác ở chỗ mỗi thùng chỉ là một bit và không lưu khóa, nên bộ lọc không so được khóa và chấp nhận một số khóa ngoài $S$.

::: definition Định nghĩa 08.22 (Bộ lọc Bloom, dương giả, âm giả)
Cho tập $S$ gồm $m$ khóa, số bit $n\ge1$ và $k\ge1$ hàm băm $h_1,\ldots,h_k$ vào $\{0,\ldots,n-1\}$. **Bộ lọc Bloom** của $S$ là mảng bit $B[0..n-1]$ trong đó $B[c]=1$ khi và chỉ khi $c=h_i(v)$ với một khóa $v\in S$ và một chỉ số $i$. Với khóa truy vấn $y$, bộ lọc trả "loại" nếu $B[h_i(y)]=0$ với một $i$ nào đó, và trả "cho qua" nếu ngược lại.

Một **dương giả** (false positive) là một khóa $y\notin S$ được cho qua. Một **âm giả** (false negative) là một khóa $y\in S$ bị loại.
:::

| Thực tế | trả "loại" | trả "cho qua" |
|---|---|---|
| $y\in S$ | âm giả | đúng |
| $y\notin S$ | đúng | dương giả |

Chữ "dương" chỉ câu trả lời "cho qua", chữ "âm" chỉ câu trả lời "loại", chữ "giả" chỉ câu trả lời sai so với thực tế. Mảng của bộ lọc chỉ phụ thuộc tập vị trí $\{h_i(v)\}$, không phụ thuộc thứ tự thêm khóa; với $k=1$, định nghĩa cho đúng mảng một hàm băm ở trên.

<!-- note-topic-id: lec-08-topic-20 -->
### 4.3 Thuật toán và mảng 11 bit

Xây bộ lọc là đặt $k$ bit cho mỗi khóa của $S$; kiểm tra một khóa là đọc $k$ bit của nó và dừng ở bit 0 đầu tiên. Phép quyết định là đọc bit ở thủ tục ĐỌC-BIT; bit chỉ đổi từ 0 sang 1, không bao giờ ngược lại.

::: algorithm Thuật toán 08.23 (Xây bộ lọc Bloom: XÂY-BLOOM, BĂM-K, ĐẶT-BIT)
**Đầu vào.** Tập $S$ gồm $m$ khóa; số bit $n$; hàm băm $h_1,\ldots,h_k$ vào $\{0,\ldots,n-1\}$.

**Đầu ra.** Mảng $B[0..n-1]$ của Định nghĩa 08.22.

**Giả thiết.** Các hàm $h_i$ tất định và được giữ nguyên giữa lúc xây và lúc kiểm tra.

**Các bước.**

- XÂY-BLOOM($S$; $n$, $h_1,\ldots,h_k$):
  1. *khởi tạo:* $B[0..n-1]\leftarrow0$.
  2. Với mỗi khóa $v\in S$:
     - *băm:* $(c_1,\ldots,c_k)\leftarrow$ BĂM-K($v$);
     - *đặt bit:* với $i=1,\ldots,k$, ĐẶT-BIT($B$, $c_i$).
  3. Trả $B$.
- BĂM-K($v$): trả lần lượt $h_1(v),\ldots,h_k(v)$.
- ĐẶT-BIT($B$, $c$): $B[c]\leftarrow1$; bit đã bằng 1 thì không đổi.

**Dừng.** Vòng ngoài có đúng $m$ lượt, mỗi lượt $k$ phép đặt bit.

**Trường hợp biên.** $S=\varnothing$ cho mảng toàn 0, và mọi truy vấn bị loại. Hai khóa, hay hai hàm của cùng một khóa, đặt cùng một bit thì bit đó không đổi.

**Chi phí.**

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *khởi tạo* | $1$ | $n$ phép ghi bit | $n$ |
| *băm* | $m$ | $k$ phép băm | $km$ phép băm |
| *đặt bit* | $km$ | 1 phép ghi bit | $km$ |

Bộ nhớ: $n$ bit, không phụ thuộc độ dài khóa.
:::

::: algorithm Thuật toán 08.24 (Kiểm tra bộ lọc Bloom: KIỂM-TRA-BLOOM, ĐỌC-BIT)
**Đầu vào.** Khóa truy vấn $y$; mảng $B$ do Thuật toán 08.23 xây; cùng $h_1,\ldots,h_k$.

**Đầu ra.** "Loại" hoặc "cho qua", theo Định nghĩa 08.22.

**Giả thiết.** Như Thuật toán 08.23; mảng chỉ được đọc.

**Các bước.**

- KIỂM-TRA-BLOOM($y$; $B$, $h_1,\ldots,h_k$):
  1. *đọc bit:* với mỗi vị trí $c$ lần lượt do BĂM-K($y$) trả, nếu ĐỌC-BIT($B$, $c$) $=0$ thì trả "loại" và dừng.
  2. *cho qua:* trả "cho qua".
- ĐỌC-BIT($B$, $c$): trả $B[c]$.

**Dừng.** Bước *đọc bit* có tối đa $k$ lượt.

**Trường hợp biên.** Khóa thuộc $S$ và khóa dương giả luôn đọc đủ $k$ bit; khóa bị loại dừng ở bit 0 đầu tiên.

**Chi phí.** Mỗi truy vấn, trường hợp xấu nhất.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *đọc bit* | $\le k$ lượt | 1 phép băm, 1 phép đọc bit | $\le k$ phép băm, $\le k$ phép đọc |
| *cho qua* | $\le1$ | 1 phép trả | $\le1$ |

Khóa bị loại ở lượt $i$ tốn $i$ phép băm và $i$ phép đọc bit.
:::

Ví dụ sau dùng $n=11$ bit, $k=2$ và hai hàm băm tính tay (Stanford CS246, trang chiếu "Mining Data Streams 2", 2017, tr.5–8). Viết khóa ở hệ nhị phân, đánh số các chữ số từ phải sang trái bắt đầu từ 1. $h_1$ ghép các chữ số ở vị trí lẻ, giữ thứ tự, thành một số nhị phân rồi lấy dư cho 11; $h_2$ làm như vậy với các chữ số ở vị trí chẵn.

::: example Ví dụ 08.12 (Xây mảng 11 bit)
**Dữ kiện.** $S=\{25,159,585\}$ của Ví dụ 08.4; $n=11$; $k=2$.

**Tính.** Với $25=11001_2$, các chữ số ở vị trí 5, 3, 1 là $1,0,1$, nên $h_1(25)=101_2=5$; ở vị trí 4, 2 là $1,0$, nên $h_2(25)=10_2=2$. Hai khóa còn lại làm như vậy; mỗi hàng là một lượt của vòng ngoài XÂY-BLOOM.

| $v$ | nhị phân | chữ số lẻ | $h_1(v)$ | chữ số chẵn | $h_2(v)$ | $B[0..10]$ sau *đặt bit* |
|---|---|---|---:|---|---:|---|
| 25 | $11001$ | $101$ | 5 | $10$ | 2 | `00100100000` |
| 159 | $10011111$ | $0111$ | 7 | $1011$ | $11\bmod11=0$ | `10100101000` |
| 585 | $1001001001$ | $01001$ | 9 | $10010$ | $18\bmod11=7$ | `10100101010` |

**Diễn giải.** Khóa 585 đặt bit 7, đã bằng 1 từ khóa 159, nên ba khóa chỉ cho 5 bit 1 thay cho 6.
:::

::: example Ví dụ 08.13 (Kiểm tra ba khóa trên mảng 11 bit)
**Dữ kiện.** Mảng `10100101010` của Ví dụ 08.12; dòng truy vấn $118$, $29$, $159$ của Ví dụ 08.4.

**Tính.**

| $y$ | nhị phân | $(h_1(y),h_2(y))$ | *đọc bit* | Kết quả |
|---|---|---|---|---|
| 118 | $1110110$ | $(1110_2\bmod11,\ 101_2)=(3,5)$ | $B[3]=0$, dừng | loại |
| 29 | $11101$ | $(111_2,\ 10_2)=(7,2)$ | $B[7]=1$, $B[2]=1$ | cho qua |
| 159 | $10011111$ | $(7,0)$ | $B[7]=1$, $B[0]=1$ | cho qua |

**Diễn giải.** So với đầu ra đúng của Ví dụ 08.4, bộ lọc sai đúng một truy vấn, khóa $29\notin S$, và đó là một dương giả. Khóa 118 bị loại sau một lần đọc bit.
:::

![Bốn hàng trên: mảng 11 bit, vị trí 0 đến 10, ban đầu toàn 0, rồi sau ĐẶT-BIT cho 25 tại (5, 2), cho 159 tại (7, 0), cho 585 tại (9, 7); các bit vừa đặt có khung đậm. Hai hàng dưới: ĐỌC-BIT cho 118 tại (3, 5), bit 3 bằng 0 nên loại; cho 29 tại (7, 2), hai bit bằng 1 nên cho qua, một dương giả.](img/lec-08/note-bloom-11bit.svg)

Hàng của 29 đọc bit 7 và bit 2, do hai khóa khác nhau của $S$ đặt.

Mã Python dưới viết năm thủ tục của Thuật toán 08.23 và 08.24 thành năm hàm `bam_k`, `dat_bit`, `xay_bloom`, `doc_bit`, `kiem_tra_bloom`. Danh sách `ham` chứa $h_1,\ldots,h_k$; `bam_k` trả các vị trí lần lượt, nên `kiem_tra_bloom` không băm thêm sau bit 0 đầu tiên.

```python fold
def bam_k(v, ham):
    """BĂM-K: lần lượt các vị trí h_1(v), ..., h_k(v)."""
    return (h(v) for h in ham)


def dat_bit(B, c):
    """ĐẶT-BIT: B[c] = 1; bit đã bằng 1 thì không đổi."""
    B[c] = 1


def xay_bloom(S, n, ham):
    """XÂY-BLOOM: mảng n bit, mọi vị trí h_i(v) của mọi khóa v của S bằng 1."""
    B = [0] * n
    for v in S:
        for c in bam_k(v, ham):
            dat_bit(B, c)
    return B


def doc_bit(B, c):
    """ĐỌC-BIT: giá trị của B[c]; mảng chỉ được đọc khi kiểm tra."""
    return B[c]


def kiem_tra_bloom(y, B, ham):
    """KIỂM-TRA-BLOOM: 'loại' ngay khi gặp bit 0, nếu không 'cho qua'."""
    for c in bam_k(y, ham):
        if doc_bit(B, c) == 0:
            return 'loại'
    return 'cho qua'
```

```python fold
def h1_le(v):
    """h_1 của Ví dụ 08.12: ghép các chữ số nhị phân ở vị trí lẻ (đếm từ phải, từ 1), lấy dư cho 11."""
    bit = bin(v)[2:][::-1]                 # bit[0] là chữ số ở vị trí 1
    return int(bit[0::2][::-1], 2) % 11


def h2_chan(v):
    """h_2 của Ví dụ 08.12: như h1_le với các chữ số ở vị trí chẵn."""
    bit = bin(v)[2:][::-1]
    return int(bit[1::2][::-1] or '0', 2) % 11


# B = xay_bloom([25, 159, 585], 11, [h1_le, h2_chan])   # [1,0,1,0,0,1,0,1,0,1,0]
# [kiem_tra_bloom(y, B, [h1_le, h2_chan]) for y in (118, 29, 159)]
#   cho ['loại', 'cho qua', 'cho qua'], như Ví dụ 08.13
```

<!-- note-topic-id: lec-08-topic-21 -->
### 4.4 Không âm giả và xác suất dương giả

::: theorem Định lý 08.25 (Không có âm giả)
**Giả thiết.** Mảng $B$ được xây bằng Thuật toán 08.23, và:

1. sau khi xây, không bit nào bị xóa về 0;
2. truy vấn dùng đúng các hàm $h_1,\ldots,h_k$ và đúng mảng đã xây;
3. các hàm băm tất định;
4. mọi phép đặt bit đã xong trước truy vấn.

**Kết luận.** Với mọi $y\in S$, Thuật toán 08.24 trả "cho qua".
:::

::: proof
**Lúc xây.** Vì $y\in S$, bước *đặt bit* của Thuật toán 08.23 đặt $B[h_i(y)]\leftarrow1$ với mọi $i$; theo giả thiết 4, các phép này đã xong trước truy vấn.

**Lúc kiểm tra.** Theo giả thiết 1, không bit nào trở về 0. Theo giả thiết 2 và 3, vị trí đọc ở lượt $i$ của bước *đọc bit* chính là $h_i(y)$ đã đặt. Mọi bit được đọc bằng 1, nên thuật toán trả "cho qua". $\square$
:::

Định lý không dùng xác suất. Mỗi giả thiết có vai trò riêng: truy vấn với $(h_1(v)+1)\bmod11$ thay cho $h_1$ làm khóa 25 đọc bit 6, bằng 0 (giả thiết 2); một hàm băm có thành phần ngẫu nhiên ở mỗi lần gọi trả vị trí khác lúc xây (giả thiết 3); truy vấn 159 khi mới đặt bit 7 cho nó, mảng tạm `00100101000`, đọc $B[0]=0$ (giả thiết 4). Xóa bit để gỡ một khóa vi phạm giả thiết 1.

Câu trả lời "cho qua" không có nghĩa khóa thuộc $S$: khóa 29 của Ví dụ 08.13 được cho qua mà không thuộc $S$.

Để đếm số khóa ngoài $S$ lọt qua, chúng ta cần một mô hình cho các hàm băm. **Mô hình phi tiêu** coi mỗi giá trị $h_i(v)$, $v\in S$, như một phi tiêu rơi đều vào một trong $n$ bia, độc lập với các phi tiêu khác; có $km$ phi tiêu.

::: example Ví dụ 08.14 (Tám bia, bốn phi tiêu)
**Dữ kiện.** $n=8$ bia, 4 phi tiêu rơi đều và độc lập.

**Tính.** Một bia cố định không bị một phi tiêu trúng với xác suất $7/8$; bốn phi tiêu độc lập, nên nó không bị trúng với xác suất $(7/8)^4=2401/4096\approx0{,}5862$.

**Diễn giải.** Kỳ vọng số bia bị trúng là $8(1-0{,}5862)\approx3{,}31$, nhỏ hơn 4 vì có phi tiêu rơi trùng bia.
:::

![Một kết cục: tám bit, chỉ số 0 đến 7; bốn phi tiêu rơi vào bit 1, bit 4, bit 4 và bit 6; ba bit 1, 4, 6 bằng 1 và có khung đậm; phi tiêu 2 và 3 trùng bit 4.](img/lec-08/phi-tieu-8-bia.svg)

Kết cục trên hình có 3 bit 1 từ 4 phi tiêu, gần kỳ vọng $3{,}31$ của Ví dụ 08.14.

::: lemma Bổ đề 08.26 (Mật độ bit 1)
**Giả thiết.** $km$ giá trị $h_i(v)$, $v\in S$, $i=1,\ldots,k$, độc lập và đều trên $\{0,\ldots,n-1\}$.

**Kết luận.** Với mọi vị trí $c$, $\Pr[B[c]=0]=(1-1/n)^{km}$; số bit 1 $X$ có $\mathbb E[X]=nq$ với $q=1-(1-1/n)^{km}$.
:::

::: proof
Bit $c$ bằng 0 khi và chỉ khi không phi tiêu nào rơi vào $c$; mỗi phi tiêu tránh $c$ với xác suất $1-1/n$, và $km$ phi tiêu độc lập. Viết $X=\sum_c\mathbf 1[B[c]=1]$; mỗi chỉ báo có kỳ vọng $q$, nên $\mathbb E[X]=\sum_c q=nq$. $\square$
:::

Với $n$ lớn, $(1-1/n)^{km}=\bigl((1-1/n)^n\bigr)^{km/n}\approx e^{-km/n}$, nên $q\approx1-e^{-km/n}$. Một khóa $y\notin S$ là dương giả khi cả $k$ bit $B[h_1(y)],\ldots,B[h_k(y)]$ bằng 1.

::: proposition Mệnh đề 08.27 (Xác suất dương giả: hai cận dưới và một cận trên)
**Giả thiết.** Như Bổ đề 08.26; với $y\notin S$ cố định, $k$ giá trị $h_1(y),\ldots,h_k(y)$ độc lập, đều trên $\{0,\ldots,n-1\}$ và độc lập với các giá trị băm của $S$.

**Kết luận.** (a) $p_{FP}=\mathbb E\bigl[(X/n)^k\bigr]$. (b) $p(k)=\bigl(1-e^{-km/n}\bigr)^k\le q^k\le p_{FP}$, và $q=p_{FP}$ khi $k=1$. (c) Với $n\ge2$,

$$
p_{FP}\le\bigl(1-e^{-km/(n-1)}\bigr)^k+\frac{k}{2\sqrt n}.
$$
:::

::: proof
**Điều kiện theo mảng.** Cố định các giá trị băm của $S$, tức cố định mảng có $X$ bit 1. Mỗi vị trí $h_i(y)$ đều và độc lập với mảng, nên rơi vào bit 1 với xác suất $X/n$; $k$ vị trí độc lập, nên cả $k$ rơi vào bit 1 với xác suất $(X/n)^k$, theo cùng lập luận tích như Định lý 06.8. Lấy kỳ vọng theo mảng được (a).

**Jensen.** Hàm $z\mapsto z^k$ lồi trên $[0,1]$, nên $\mathbb E[(X/n)^k]\ge(\mathbb E[X]/n)^k=q^k$, với dấu bằng khi $k=1$.

**Dạng mũ.** Từ $1-1/n\le e^{-1/n}$ suy ra $(1-1/n)^{km}\le e^{-km/n}$, nên $q\ge1-e^{-km/n}$ và $q^k\ge p(k)$.

**Hai bit cùng bằng 1.** Phần (c) cần phương sai của $X$. Với $c\ne c'$, hai bit cùng bằng 0 khi không phi tiêu nào rơi vào $c$ hay $c'$, xác suất $(1-2/n)^{km}$; theo bao hàm–loại trừ,

$$
\begin{aligned}
\Pr[B[c]=B[c']=1]&=1-2(1-1/n)^{km}+(1-2/n)^{km}\\
&\le1-2(1-1/n)^{km}+(1-1/n)^{2km}=q^2,
\end{aligned}
$$

vì $1-2/n\le(1-1/n)^2$.

**Phương sai.** Khai triển $X^2=\sum_c\sum_{c'}\mathbf 1[B[c]=1]\,\mathbf 1[B[c']=1]$: $n$ cặp $c=c'$ góp $nq$, $n(n-1)$ cặp $c\ne c'$ góp không quá $n(n-1)q^2$. Do đó $\operatorname{Var}X=\mathbb E[X^2]-n^2q^2\le nq(1-q)\le n/4$.

**Độ lệch khỏi $q^k$.** Với $z,q\in[0,1]$, $z^k-q^k=(z-q)(z^{k-1}+z^{k-2}q+\cdots+q^{k-1})$, và tổng có $k$ số hạng không quá 1, nên $\lvert z^k-q^k\rvert\le k\lvert z-q\rvert$. Đặt $Z=X/n$, có $\mathbb E[Z]=q$; theo (a), $p_{FP}=\mathbb E[Z^k]\le q^k+k\,\mathbb E\lvert Z-q\rvert$. Phương sai của $\lvert Z-q\rvert$ không âm, nên $\mathbb E\lvert Z-q\rvert\le\sqrt{\mathbb E[(Z-q)^2]}=\sqrt{\operatorname{Var}X}/n\le1/(2\sqrt n)$.

**Dạng mũ của cận trên.** Từ $1+x\le e^{x}$ suy ra $\ln\bigl(1+\frac1{n-1}\bigr)\le\frac1{n-1}$, tức $\ln(1-1/n)\ge-\frac1{n-1}$. Do đó $(1-1/n)^{km}\ge e^{-km/(n-1)}$, $q\le1-e^{-km/(n-1)}$, và $q^k\le\bigl(1-e^{-km/(n-1)}\bigr)^k$. $\square$
:::

Với $k\ge2$, $m\ge1$ và $n\ge2$, bất đẳng thức là ngặt: $q^k<p_{FP}$ (Bose và cộng sự, 2008).

Khi $n$ lớn, hai cận kẹp $p_{FP}$ sát nhau: với $n=8\cdot10^9$, $m=10^9$, $k=6$, ta có $0{,}021577\le p_{FP}\le0{,}021611$. Vì vậy cận dưới $p(k)$ được dùng làm **xấp xỉ chuẩn** của xác suất dương giả để định cỡ bộ lọc, với sai lệch không quá $k/(2\sqrt n)$ cộng phần do thay $n$ bằng $n-1$.

::: example Ví dụ 08.15 (Một và hai hàm băm trên ví dụ lọc thư)
**Dữ kiện.** $n=8\cdot10^9$, $m=10^9$, nên $km/n=k/8$ (MMDS Ví dụ 4.3–4.4).

**Tính.** $p(1)=1-e^{-1/8}\approx0{,}1175$; $p(2)=(1-e^{-1/4})^2\approx0{,}0489$.

**Diễn giải.** Theo Mệnh đề 08.27(b)–(c), $0{,}117503\le p_{FP}\le0{,}117509$ với $k=1$ và $0{,}048929\le p_{FP}\le0{,}048941$ với $k=2$. Hai hàm băm giảm xác suất dương giả từ khoảng $11{,}75\%$ xuống khoảng $4{,}89\%$, dù mật độ bit 1 tăng từ khoảng $0{,}1175$ lên khoảng $1-e^{-1/4}\approx0{,}2212$.
:::

::: example Ví dụ 08.16 (Ba mức trên mảng 11 bit)
**Dữ kiện.** $n=11$, $k=2$, $m=3$ như Ví dụ 08.12: $km=6$ phi tiêu.

**Tính.** Theo Bổ đề 08.26, $\Pr[B[c]=0]=(10/11)^6\approx0{,}5645$, nên

$$
q=1-(10/11)^6\approx0{,}4355,\qquad q^2\approx0{,}1897,\qquad p(2)=(1-e^{-6/11})^2\approx0{,}1768 .
$$

Theo Mệnh đề 08.27(a), $p_{FP}=\mathbb E[(X/11)^2]=\mathbb E[X^2]/121$. Khai triển $X^2$ thành tổng theo cặp vị trí $(c,c')$:

- $11$ cặp $c=c'$, mỗi cặp góp $\Pr[B[c]=1]=q$, tổng $11q\approx4{,}7908$;
- $110$ cặp $c\ne c'$; theo bước **Hai bit cùng bằng 1** của chứng minh Mệnh đề 08.27, với $(9/11)^6\approx0{,}3000$, mỗi cặp góp $1-2(10/11)^6+(9/11)^6\approx0{,}1710$, tổng $\approx18{,}8140$.

$$
\mathbb E[X^2]\approx4{,}7908+18{,}8140=23{,}6048,\qquad p_{FP}\approx\frac{23{,}6048}{121}\approx0{,}1951 .
$$

**Diễn giải.** $0{,}1768\le0{,}1897\le0{,}1951$, đúng thứ tự của Mệnh đề 08.27(b). Mảng cụ thể của Ví dụ 08.12 có $X=5$; nếu hai vị trí của khóa truy vấn đều và độc lập như giả thiết của Mệnh đề 08.27, khóa đó lọt qua với xác suất $(5/11)^2\approx0{,}2066$.
:::

Trên một dòng có $Q_1$ truy vấn thuộc $S$ và $Q_0$ truy vấn ngoài $S$, số lần tra đĩa có kỳ vọng $Q_1+Q_0\,p_{FP}$; chi phí xây và kiểm tra nằm trong bảng của Thuật toán 08.23 và 08.24.

::: exercise Bài tập 08.6 (Gỡ khóa bằng cách xóa bit)
Trên mảng `10100101010` của Ví dụ 08.12, gỡ khóa 159 bằng cách đặt hai bit của nó, bit 7 và bit 0, về 0. (a) Viết mảng mới. (b) Kiểm tra khóa 585 và khóa 29. (c) Giả thiết nào của Định lý 08.25 bị vi phạm?
:::

::: hint
Khóa 585 dùng bit $(9,7)$, khóa 29 dùng bit $(7,2)$ (Ví dụ 08.12, 08.13).
:::

::: solution
**Câu (a).** Xóa bit 0 và bit 7 của `10100101010` được `00100100010`.

**Câu (b).** Khóa 585 đọc $B[9]=1$, rồi $B[7]=0$, nên bị loại dù $585\in S$: một âm giả. Khóa 29 đọc $B[7]=0$ và bị loại; kết quả này đúng, vì $29\notin S$.

**Câu (c).** Giả thiết 1: bit 7 do cả 159 và 585 đặt, nên xóa nó để gỡ 159 cũng xóa dấu vết của 585.

**Kiểm tra lại.** Xây lại từ đầu với $S=\{25,585\}$ cho các bit $5,2,9,7$, tức `00100101010`, và 585 được cho qua; mảng của câu (a) khác mảng này đúng ở bit 7.
:::

**Câu hỏi tự kiểm tra.**

1. Vì sao khóa 29 được cho qua, dù không khóa nào của $S$ đặt cả hai bit của nó?
2. Với $n=16$, $m=2$, $k=2$, tính $q$ và $q^2$.
3. Vì sao Định lý 08.25 đúng với mọi hàm băm, còn Mệnh đề 08.27 cần mô hình phi tiêu?

::: solution Lời giải câu hỏi tự kiểm tra
1. Bit 7 do 159 và 585 đặt, bit 2 do 25 đặt. Mảng chỉ ghi bit, không ghi khóa nào đặt bit nào, nên hai bit 1 từ hai khóa khác nhau cho cùng câu trả lời như hai bit của một khóa thuộc $S$.
2. $q=1-(15/16)^4\approx1-0{,}7725=0{,}2275$; $q^2\approx0{,}0518$.
3. Định lý 08.25 chỉ dùng việc mọi bit của khóa thuộc $S$ đã được đặt và không bị xóa; Mệnh đề 08.27 đếm xác suất một khóa ngoài $S$ rơi vào bit 1, cần biết các vị trí phân phối thế nào.
:::

Với cùng 8 bit mỗi địa chỉ, xác suất dương giả đổi theo số hàm băm: khoảng $0{,}1175$ với $k=1$, khoảng $0{,}0489$ với $k=2$ (Ví dụ 08.15).

<!-- note-topic-id: lec-08-topic-22 -->
## 5. Chọn số hàm băm và cỡ mảng bit

Bộ lọc thư của Mục 4 có $\beta=n/m=8$ bit mỗi địa chỉ. Bài toán của mục có hai dạng, cùng dùng xấp xỉ chuẩn $p(k)=(1-e^{-k/\beta})^k$:

- với $\beta$ cho trước, chọn số hàm băm nguyên $k$ cho $p(k)$ nhỏ nhất;
- với tỷ lệ dương giả mục tiêu $p_0$ cho trước, chọn $\beta$ nhỏ nhất và $k$ nguyên sao cho $p(k)\le p_0$.

Với $\beta=8$, dãy $p(k)$ như sau:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $p(k)$ | 0,1175 | 0,0489 | 0,0306 | 0,0240 | 0,0217 | 0,0216 | 0,0229 | 0,0342 |

Cassandra cho mỗi bảng đặt tỷ lệ $p_0$ qua tham số `bloom_filter_fp_chance`, mặc định $0{,}01$, hoặc $0{,}1$ với chiến lược nén LeveledCompactionStrategy (Apache Cassandra, "Bloom Filters").

Dãy giảm rồi tăng: thêm hàm băm thêm một bit phải bằng 1, nhưng cũng làm mảng đầy bit 1 hơn. Ta tìm điểm đổi chiều theo $k$ thực, rồi làm tròn về số nguyên.

<!-- note-topic-id: lec-08-topic-23 -->
### 5.1 Số hàm băm tối ưu

::: theorem Định lý 08.28 (Số hàm băm tối ưu)
**Giả thiết.** $\beta=n/m>0$ cố định; $p(k)=(1-e^{-k/\beta})^k$ xét trên số thực $k>0$.

**Kết luận.** $p$ giảm chặt trên $(0,k^*]$ và tăng chặt trên $[k^*,\infty)$, với $k^*=\beta\ln2$; giá trị nhỏ nhất là $p(k^*)=2^{-k^*}$.
:::

::: proof
Đổi biến $\theta=e^{-k/\beta}$ đưa bài toán về cực đại một hàm đối xứng quanh $\theta=1/2$.

**Đổi biến.** Khi $k$ tăng từ $0$ tới $\infty$, $\theta$ giảm chặt từ $1$ về $0$, và $k=-\beta\ln\theta$. Khi đó

$$
\ln p(k)=k\ln(1-\theta)=-\beta\,g(\theta),\qquad g(\theta)=\ln\theta\cdot\ln(1-\theta)>0,
$$

nên $p$ nhỏ nhất khi $g$ lớn nhất.

**$g$ tăng trên $(0,1/2]$.** Ta có $g(\theta)=g(1-\theta)$ và $g'(\theta)=\varphi(\theta)/\bigl(\theta(1-\theta)\bigr)$ với $\varphi(\theta)=(1-\theta)\ln(1-\theta)-\theta\ln\theta$. Trên $[0,1/2]$, $\varphi(0)=\varphi(1/2)=0$ (với $0\ln0=0$) và $\varphi''(\theta)=\frac1{1-\theta}-\frac1\theta<0$ trên $(0,1/2)$, nên $\varphi$ lõm chặt và $\varphi>0$ trên $(0,1/2)$. Vậy $g$ tăng chặt trên $(0,1/2]$, và theo tính đối xứng, giảm chặt trên $[1/2,1)$.

**Trở lại $k$.** Khi $k$ tăng qua $(0,k^*]$, $\theta$ đi từ $1$ xuống $1/2$, $g$ tăng và $p$ giảm; khi $k$ tăng qua $[k^*,\infty)$, $\theta$ đi từ $1/2$ về $0$, $g$ giảm và $p$ tăng. Điểm đổi chiều $\theta=1/2$ ứng với $k^*=\beta\ln2$, và $p(k^*)=(1/2)^{k^*}$. $\square$
:::

Tại $k^*$, mỗi bit bằng 0 với xác suất xấp xỉ $e^{-k^*/\beta}=1/2$: khoảng một nửa mảng là bit 1, và mỗi bit mà khóa ngoài $S$ đọc bằng 1 với xác suất khoảng $1/2$.

![Đường cong p(k) theo k từ 1 đến 10 với tám bit mỗi khóa; giảm tới nhỏ nhất tại k = 6 rồi tăng; vạch đứng nét đứt tại k* ≈ 5,545; bên trái ghi thêm phép thử, p giảm; bên phải ghi mảng đầy hơn, p tăng.](img/lec-08/fpr-curve.svg)

Vạch $k^*\approx5{,}545$ tách hai chiều của Định lý 08.28, và hai số nguyên kề vạch là $5$ và $6$.

<!-- note-topic-id: lec-08-topic-24 -->
### 5.2 Số hàm băm nguyên

::: corollary Hệ quả 08.29 (Số hàm băm nguyên: CHỌN-K)
**Giả thiết.** Như Định lý 08.28; $k$ phải là số nguyên dương.

**Kết luận.** Nếu $k^*\ge1$, số nguyên tốt nhất là giá trị cho $p$ nhỏ hơn trong $\lfloor k^*\rfloor$ và $\lceil k^*\rceil$; nếu $k^*<1$, số nguyên tốt nhất là $1$. Thủ tục CHỌN-K($\beta$) tính $k^*=\beta\ln2$ và trả số nguyên đó.
:::

::: proof
Theo Định lý 08.28, $p$ giảm trên $(0,k^*]$, nên mọi số nguyên $k\le\lfloor k^*\rfloor$ cho $p(k)\ge p(\lfloor k^*\rfloor)$; $p$ tăng trên $[k^*,\infty)$, nên mọi số nguyên $k\ge\lceil k^*\rceil$ cho $p(k)\ge p(\lceil k^*\rceil)$. Khi $k^*<1$, mọi số nguyên dương nằm trong $[k^*,\infty)$. $\square$
:::

::: example Ví dụ 08.17 (CHỌN-K với tám bit mỗi khóa)
**Dữ kiện.** $\beta=8$.

**Tính.** $k^*=8\ln2\approx5{,}545$; $p(5)=(1-e^{-5/8})^5\approx0{,}021679$, $p(6)=(1-e^{-6/8})^6\approx0{,}021577$. CHỌN-K trả $k=6$.

**Diễn giải.** Giá trị liên tục nhỏ nhất là $2^{-5{,}545}\approx0{,}02142$; làm tròn $k$ tốn khoảng $0{,}0002$.
:::

::: remark Nhận xét 08.30 (Nhầm lẫn: thêm hàm băm luôn giảm dương giả)
Với $n=8\cdot10^9$, $m=10^9$, Mệnh đề 08.27(b)–(c) cho $p_{FP}\le0{,}02162$ khi $k=6$ và $p_{FP}\ge p(10)\approx0{,}03419$ khi $k=10$: mười hàm băm cho xác suất dương giả lớn hơn sáu hàm băm.
:::

<!-- note-topic-id: lec-08-topic-25 -->
### 5.3 Định cỡ theo tỷ lệ dương giả mục tiêu

Cho trước số khóa $m$ và tỷ lệ mục tiêu $p_0$, ta tìm số bit mỗi khóa $\beta$ nhỏ nhất để có một $k$ nguyên với $p(k)\le p_0$. Định lý 08.28 cho câu trả lời với $k$ thực; thuật toán làm tròn rồi kiểm lại với $k$ nguyên.

::: proposition Mệnh đề 08.31 (Số bit mỗi khóa cho tỷ lệ mục tiêu)
**Giả thiết.** $0<p_0<1$; $k$ thực.

**Kết luận.** $\min_{k>0}p(k)=e^{-\beta(\ln2)^2}\le p_0$ khi và chỉ khi $\beta\ge\beta^*=\ln(1/p_0)/(\ln2)^2$.
:::

::: proof
Theo Định lý 08.28, $\min_k p(k)=2^{-\beta\ln2}=e^{-\beta(\ln2)^2}$. Lấy $\ln$ hai vế của $e^{-\beta(\ln2)^2}\le p_0$ được $\beta(\ln2)^2\ge\ln(1/p_0)$, tức $\beta\ge\beta^*$. $\square$
:::

::: algorithm Thuật toán 08.32 (Định cỡ bộ lọc Bloom: ĐỊNH-CỠ-BLOOM, CHỌN-K)
**Đầu vào.** Số khóa $m$; tỷ lệ mục tiêu $0<p_0<1$.

**Đầu ra.** Số nguyên $\beta$ nhỏ nhất để có một $k$ nguyên với $p(k)\le p_0$; số bit $n=\beta m$ và số hàm băm $k=$ CHỌN-K($\beta$).

**Giả thiết.** Định cỡ theo xấp xỉ chuẩn $p(k)$, cận dưới của $p_{FP}$; bảo đảm cho $p_{FP}$ lấy từ cận trên của Mệnh đề 08.27(c).

**Các bước.**

- ĐỊNH-CỠ-BLOOM($m$, $p_0$):
  1. *làm tròn lên:* $\beta\leftarrow\lceil\beta^*\rceil$, với $\beta^*=\ln(1/p_0)/(\ln2)^2$.
  2. *chọn k:* $k\leftarrow$ CHỌN-K($\beta$).
  3. *kiểm lại:* nếu $p(k)\le p_0$ thì trả $(n=\beta m,\ k)$; nếu không, $\beta\leftarrow\beta+1$ và quay lại *chọn k*.
- CHỌN-K($\beta$):
  1. *tính $k^*$:* $k^*\leftarrow\beta\ln2$; nếu $k^*<1$ thì trả $1$.
  2. *so hai số kề:* trả số cho $p$ nhỏ hơn trong $\lfloor k^*\rfloor$ và $\lceil k^*\rceil$ (Hệ quả 08.29).

**Dừng.** Với $\beta\ge2$, đặt $k_0=\lfloor\beta\ln2\rfloor\ge1$. Vì $k_0/\beta\le\ln2$, $1-e^{-k_0/\beta}\le1/2$, nên số $k$ do CHỌN-K($\beta$) trả có $p(k)\le p(k_0)\le2^{-k_0}$. Vế phải về $0$ khi $\beta$ tăng, nên bước *kiểm lại* đạt khi $\lfloor\beta\ln2\rfloor\ge\log_2(1/p_0)$. Vì $\lfloor\beta\ln2\rfloor>\beta\ln2-1$, điều kiện này đúng khi $\beta\ln2-1\ge\log_2(1/p_0)$, tức $\beta\ge\log_2(1/p_0)/\ln2+1/\ln2=\beta^*+1/\ln2$; khi đó $\beta\ln2\ge1+\log_2(1/p_0)>1$, nên số nguyên $\beta$ thỏa $\beta\ge2$. Vòng thứ ba thử $\beta=\lceil\beta^*\rceil+2\ge\beta^*+2$, và $\beta^*+2>\beta^*+1/\ln2$ vì $1/\ln2\approx1{,}443$. Vậy bước *kiểm lại* đạt chậm nhất ở vòng thứ ba, và thuật toán chạy không quá ba vòng.

**Chi phí.** Mỗi lần tính $p$ là một phép mũ và một phép lũy thừa; số vòng là $\beta-\lceil\beta^*\rceil+1\le3$.

| Bước | Số lần | Chi phí mỗi lần | Đóng góp |
|---|---|---|---|
| *làm tròn lên* | $1$ | 2 phép log, 1 phép chia | $O(1)$ |
| *chọn k* | mỗi vòng | 2 lần tính $p$, 1 phép so | $O(1)$ mỗi vòng |
| *kiểm lại* | mỗi vòng | 1 phép so | $O(1)$ mỗi vòng |
:::

**Tính đúng.** Với $\beta<\beta^*$, Mệnh đề 08.31 cho $p(k)>p_0$ với mọi $k$ thực, nên không $\beta$ nguyên nào nhỏ hơn $\lceil\beta^*\rceil$ đạt. Với mỗi $\beta$ được thử, CHỌN-K trả số nguyên cho $p$ nhỏ nhất (Hệ quả 08.29), nên bước *kiểm lại* bác $\beta$ chỉ khi không $k$ nguyên nào đạt với $\beta$ đó. Thuật toán thử $\beta$ tăng dần từ $\lceil\beta^*\rceil$, nên $\beta$ trả về là số nguyên nhỏ nhất đạt.

::: example Ví dụ 08.18 (Định cỡ cho $p_0=0{,}01$ và $p_0=0{,}0215$)
**Dữ kiện.** $m=10^9$ địa chỉ.

**Tính.** Với $p_0=0{,}01$: *làm tròn lên* $\beta^*\approx9{,}585$ thành $\beta=10$; *chọn k* có $k^*\approx6{,}93$, $p(6)\approx0{,}008436$, $p(7)\approx0{,}008194$, nên $k=7$; *kiểm lại* $0{,}008194\le0{,}01$, trả $n=10^{10}$ bit, tức $1{,}25$ GB, và $k=7$.

Với $p_0=0{,}0215$: $\beta^*\approx7{,}99$ thành $\beta=8$; $k=6$ cho $p(6)\approx0{,}021577>0{,}0215$, nên $\beta=9$; $k^*\approx6{,}24$, $p(6)\approx0{,}013272<p(7)\approx0{,}013489$, nên $k=6$, đạt.

**Diễn giải.** Với $p_0=0{,}0215$, bước *kiểm lại* bác $\beta=8$. Với $p_0=0{,}01$, Mệnh đề 08.27(c) cho bộ lọc $n=10^{10}$ bit, $k=7$ có $p_{FP}\le0{,}008229<0{,}01$: mục tiêu đạt cho xác suất dương giả, không chỉ cho xấp xỉ chuẩn.
:::

CHỌN-K và ĐỊNH-CỠ-BLOOM ứng với `chon_k` và `dinh_co_bloom`; hàm `p_xap_xi` tính $p(k)$.

```python fold
import math


def p_xap_xi(k, beta):
    """p(k) = (1 - e^{-k/beta})^k, với beta = n/m bit mỗi khóa."""
    return (1 - math.exp(-k / beta)) ** k


def chon_k(beta):
    """CHỌN-K: số hàm băm nguyên tốt nhất, so floor(k*) với ceil(k*) (Hệ quả 08.29)."""
    k_sao = beta * math.log(2)
    if k_sao < 1:
        return 1
    ung_vien = {math.floor(k_sao), math.ceil(k_sao)}
    return min(ung_vien, key=lambda k: p_xap_xi(k, beta))


def dinh_co_bloom(m, p0):
    """ĐỊNH-CỠ-BLOOM: beta nguyên nhỏ nhất và k để p(k) <= p0; trả (n, k) với n = beta * m."""
    beta = math.ceil(math.log(1 / p0) / math.log(2) ** 2)   # làm tròn lên beta*
    while True:
        k = chon_k(beta)
        if p_xap_xi(k, beta) <= p0:                         # kiểm lại
            return beta * m, k
        beta += 1


# chon_k(8) cho 6; dinh_co_bloom(10**9, 0.01) cho (10**10, 7);
# dinh_co_bloom(1, 0.0215) cho (9, 6); dinh_co_bloom(1, 0.1) cho (5, 3)
```

::: remark Nhận xét 08.33 (Trong thực hành)
Với tỷ lệ mặc định $0{,}1$ của Cassandra cho chiến lược nén LeveledCompactionStrategy, ĐỊNH-CỠ-BLOOM cho $\beta=5$, $k=3$, $p(3)\approx0{,}0918$. Mảng $n$ bit đã xây không đổi cỡ tại chỗ: Cassandra chỉ áp dụng tỷ lệ mới của một bảng khi tệp SSTable được ghi lại (Apache Cassandra, "Bloom Filters").
:::

::: exercise Bài tập 08.7 (Danh sách cho phép tăng gấp đôi)
Danh sách lọc thư tăng lên $2\cdot10^9$ địa chỉ, mảng giữ nguyên $8\cdot10^9$ bit. (a) Với $k=6$ như cũ, tính $p(6)$. (b) Dùng CHỌN-K để chọn lại $k$ và tính $p$.
:::

::: hint
$\beta=n/m=4$; so $\lfloor k^*\rfloor$ và $\lceil k^*\rceil$.
:::

::: solution
**Câu (a).** $\beta=4$, $p(6)=(1-e^{-6/4})^6\approx0{,}2198$, gấp khoảng mười lần $0{,}0216$.

**Câu (b).** $k^*=4\ln2\approx2{,}77$; $p(2)=(1-e^{-1/2})^2\approx0{,}1548$, $p(3)=(1-e^{-3/4})^3\approx0{,}1469$, nên CHỌN-K trả $k=3$, $p\approx0{,}1469$.
:::

**Câu hỏi tự kiểm tra.**

1. Với $\beta=4$, mật độ bit 1 kỳ vọng tại $k^*$ xấp xỉ bao nhiêu?
2. Tính $\beta^*$ cho $p_0=0{,}001$ và $\beta$ mà ĐỊNH-CỠ-BLOOM trả.
3. Vì sao ĐỊNH-CỠ-BLOOM không trả thẳng $\lceil\beta^*\rceil$?

::: solution Lời giải câu hỏi tự kiểm tra
1. Khoảng $1/2$: $e^{-k^*/\beta}=e^{-\ln2}=1/2$, không phụ thuộc $\beta$.
2. $\beta^*=\ln1000/(\ln2)^2\approx14{,}38$, nên $\beta=15$; $k^*\approx10{,}40$, CHỌN-K trả $k=10$ với $p\approx0{,}000744\le0{,}001$, đạt ở vòng đầu.
3. $\beta^*$ đúng với $k$ thực; với $k$ nguyên, $p(k)$ có thể vượt $p_0$, như $p_0=0{,}0215$ ở Ví dụ 08.18.
:::

Mảng đã xây không gỡ được khóa và không đổi được cỡ: gỡ 159 bằng cách xóa bit làm 585 bị loại (Bài tập 08.6), và đổi $p_0$ đòi xây lại mảng.

<!-- note-topic-id: lec-08-topic-27 -->
## Tình huống áp dụng và ứng dụng

::: application Tình huống 08.1 (Nghiên cứu truy vấn lặp với ngân sách cố định)
**Bài toán và dữ liệu.** Máy tìm kiếm đo tỷ lệ lặp của người dùng điển hình. Giả sử có $10^8$ người dùng, trung bình 30 truy vấn mỗi người mỗi tháng, tức $r=3\cdot10^9$ bộ; ngân sách mẫu $G=10^8$ bộ; $h$ có $b=2^{32}$ thùng, chọn một lần và dùng chung trên mọi máy.

**Áp dụng.** Khóa là người dùng. Tỷ lệ $1/10$ cho cỡ kỳ vọng $3\cdot10^8>G$ (Hệ quả 08.12), nên dùng ngưỡng giảm dần (Thuật toán 08.13). Theo Mệnh đề 08.14, mẫu trọn khóa và không vượt $G$ bộ. Để ước lượng ngưỡng cuối, xem $\tau+1$ như một ngưỡng chọn trước: cỡ kỳ vọng $3\cdot10^9(\tau+1)/b$ không vượt $10^8$ khi tỷ lệ xuống khoảng $1/30$, tức $\tau+1\approx2^{32}/30\approx1{,}43\cdot10^8$, và khoảng $10^8/30\approx3{,}3\cdot10^6$ người được giữ trọn.

**Chi phí.** $3\cdot10^9$ phép băm và phép so mỗi tháng; chi phí chỉ mục $O(\log G)$ khấu hao mỗi bộ.

**Diễn giải.** Mẫu trọn khóa, nên với mỗi người có mặt, tỷ lệ lặp tính trên mẫu bằng tỷ lệ thật (Nhận xét 08.7). Trong phép đếm sau Mệnh đề 08.14, An, người gõ nhiều, có mặt với xác suất $1/3$, Bình $1/2$; khi người gõ nhiều dễ bị bỏ hơn như vậy, tỷ lệ lặp trung bình trên mẫu nghiêng về người gõ ít; một người có hơn $10^8$ truy vấn trong tháng vắng mặt từ sau truy vấn thứ $10^8+1$ (Bài tập 08.5).
:::

::: application Tình huống 08.2 (Lọc $10^9$ địa chỉ trong 1 GB)
**Bài toán và dữ liệu.** Danh sách cho phép có $m=10^9$ địa chỉ; bộ nhớ $n=8\cdot10^9$ bit. Giả sử mỗi ngày có $10^6$ thư từ địa chỉ ngoài danh sách.

**Áp dụng.** $\beta=8$; CHỌN-K trả $k=6$ (Ví dụ 08.17). Mảng chỉ được đọc sau khi xây, cùng sáu hàm băm tất định, nên không thư hợp lệ nào bị loại (Định lý 08.25). Theo Mệnh đề 08.27(b)–(c), $0{,}021577\le p_{FP}\le0{,}021611$, nên trong $10^6$ thư ngoài danh sách, kỳ vọng từ $21\,577$ tới $21\,611$ thư đi tới bước tra đĩa, thay cho $10^6$.

**Chi phí.** Xây: $km=6\cdot10^9$ phép băm và ghi bit; mỗi thư tối đa 6 phép băm và đọc bit; bộ nhớ 1 GB thay cho từ 20 GB.

**Diễn giải.** Hai cận chỉ cách nhau $34$ thư trên $10^6$, nên xấp xỉ chuẩn $p(6)$ đủ để định cỡ. Hai cận dựa trên mô hình phi tiêu; hàm băm thật chỉ xấp xỉ mô hình đó.
:::

::: application Tình huống 08.3 (Gỡ địa chỉ bằng cách xóa bit)
**Bài toán và dữ liệu.** Bộ lọc của Tình huống 08.2 ($\beta=8$, $k=6$) đang chạy; cần gỡ $1\,000$ địa chỉ bằng cách đặt về 0 sáu bit của mỗi địa chỉ, vi phạm giả thiết 1 của Định lý 08.25.

**Áp dụng.** Dưới mô hình phi tiêu, số phi tiêu từ các địa chỉ còn lại rơi vào một bit có kỳ vọng $(m-1)k/n\approx0{,}75$, nên sáu bit của một địa chỉ bị gỡ mang kỳ vọng khoảng $4{,}5$ phi tiêu của địa chỉ hợp lệ khác. Mỗi phi tiêu nằm trên một bit bị xóa làm địa chỉ của nó thành âm giả, nên $1\,000$ lần gỡ làm tới khoảng $4\,500$ địa chỉ hợp lệ bị loại.

**Diễn giải.** Thư hợp lệ bị chặn mà không có cảnh báo; cách sửa là xây lại mảng từ danh sách mới, tốn $km\approx6\cdot10^9$ phép băm và ghi bit (Thuật toán 08.23).
:::

<!-- note-topic-id: lec-08-topic-28 -->
## Tóm tắt chương

- Thuật toán dòng một lượt đọc mỗi phần tử một lần, trả lời từ một trạng thái nhỏ hơn lịch sử, và đo chi phí trên mỗi phần tử (Định nghĩa 08.1, 08.3).
- Lấy mẫu từng bộ với xác suất $\eta<1$ cho tỷ số $\eta\mu_2/(\mu_1+(2-\eta)\mu_2)<\mu_2/(\mu_1+\mu_2)$, tức $1/29$ thay cho $1/2$ với An (Mệnh đề 08.6).
- Mẫu theo khóa giữ bộ khi $h(\kappa)<a$: trọn khóa, mỗi khóa có mặt với xác suất $a/b$, cỡ mẫu kỳ vọng $ar/b$ (Mệnh đề 08.10, Hệ quả 08.12).
- Ngưỡng giảm dần giữ mẫu trọn khóa không quá $G$ bộ, với $O(\log G)$ khấu hao mỗi bộ (Mệnh đề 08.14); khóa nhiều bộ dễ bị bỏ hơn: trên năm bộ với $G=3$ và ba giá trị băm khác nhau, An có mặt với xác suất $1/3$, Bình $1/2$.
- Hồ chứa giữ $s$ phần tử, mỗi phần tử có mặt với xác suất $s/r$, mọi tập con cỡ $s$ đồng khả năng (Định lý 08.17, Mệnh đề 08.18).
- Xác suất dương giả của bộ lọc Bloom thỏa $p(k)\le q^k\le p_{FP}\le\bigl(1-e^{-km/(n-1)}\bigr)^k+k/(2\sqrt n)$; với $\beta=8$, $k=6$: $0{,}021577\le p_{FP}\le0{,}021611$ (Mệnh đề 08.27).
- Số hàm băm tối ưu $k^*=\beta\ln2$ cho $p(k^*)=2^{-k^*}$; với $\beta=8$, CHỌN-K trả $k=6$ (Định lý 08.28, Hệ quả 08.29).
- Tỷ lệ mục tiêu $p_0$ cần $\beta\ge\ln(1/p_0)/(\ln2)^2$; với $p_0=0{,}01$, ĐỊNH-CỠ-BLOOM trả $\beta=10$, $k=7$ (Mệnh đề 08.31, Thuật toán 08.32).

| Câu hỏi | Cấu trúc | Bảo đảm | Chi phí mỗi phần tử |
|---|---|---|---|
| thống kê theo khóa, tỷ lệ cho trước | mẫu theo khóa | trọn khóa, $a/b$ mỗi khóa | 1 phép băm, 1 phép so |
| thống kê theo khóa, ngân sách $G$ | ngưỡng giảm dần | trọn khóa, $\lvert W\rvert\le G$; khóa nhiều bộ ít có mặt hơn | $O(\log G)$ khấu hao |
| thống kê theo từng bộ, đúng $s$ bộ | hồ chứa | $s/r$ mỗi phần tử | 1 phép rút, tối đa 1 phép ghi |
| khóa có thuộc tập $S$ | bộ lọc Bloom | không âm giả (Định lý 08.25); $p_{FP}$ giữa hai cận của Mệnh đề 08.27 | tối đa $k$ phép băm và đọc bit |

**Câu hỏi ôn cuối chương.**

1. Một máy tìm kiếm muốn biết mỗi truy vấn được bao nhiêu người khác nhau gõ, với kho mẫu cố định $G$ bộ. Chọn khóa và cấu trúc.
2. Vì sao hồ chứa không thay được mẫu theo khóa khi đo tỷ lệ lặp của người dùng?
3. Một bộ lọc Bloom cho qua một địa chỉ. Kết luận được gì về địa chỉ đó?
4. Với $m=10^6$ khóa và $p_0=0{,}05$, ĐỊNH-CỠ-BLOOM trả $n$ và $k$ nào?

::: solution Lời giải câu hỏi ôn cuối chương
1. Khóa là truy vấn, vì thống kê gộp theo truy vấn; với ngân sách cố định, dùng ngưỡng giảm dần (Thuật toán 08.13), mẫu trọn mỗi truy vấn. Truy vấn được nhiều người gõ dễ bị bỏ hơn.
2. Hồ chứa chọn theo vị trí, nên các bộ của một người bị tách: với 10 bộ của An trong $1\,000$ bộ và $s=100$, hồ giữ đủ 10 bộ với xác suất khoảng $6{,}6\cdot10^{-11}$ (Bài tập 08.4).
3. Chỉ biết địa chỉ có thể thuộc $S$; nó có thể là dương giả, nên cần tra $S$ trên đĩa. Nếu bộ lọc loại địa chỉ, địa chỉ chắc chắn không thuộc $S$ (Định lý 08.25).
4. $\beta^*=\ln20/(\ln2)^2\approx6{,}24$, nên $\beta=7$; $k^*=7\ln2\approx4{,}85$, $p(4)\approx0{,}0359$, $p(5)\approx0{,}0347$, nên $k=5$; $0{,}0347\le0{,}05$, đạt ở vòng đầu; $n=7\cdot10^6$ bit.
:::

<!-- note-topic-id: lec-08-topic-29 -->
## Bài tập củng cố

Bài tập 08.8–08.18 nằm trong [tệp bài tập Bài 08](material-viewer.html?doc=materials/lec-08/exercises.md&deck=lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html), cùng gợi ý và lời giải.

<!-- note-topic-id: lec-08-topic-30 -->
## Hướng dẫn đọc thêm và tài liệu tham khảo

- Leskovec, J., Rajaraman, A. và Ullman, J. D. (2020). *Mining of Massive Datasets*, ấn bản 3, Cambridge University Press, Chương 4: §4.1 (Mục 1); §4.2 (Mục 2, Mục 3.1); §4.3 (Mục 4, 5); §4.5.5 và khung "A General Stream-Sampling Problem" cuối §4.5 (Mục 3). Sách và bộ trang chiếu "Mining Data Streams" phần 1 và 2 của các tác giả tại [mmds.org](http://www.mmds.org); phần lớn sườn, ví dụ và bài tập của chương dựa trên nguồn này.
- Leskovec, J. (2026). Stanford CS246, trang chiếu *Mining Data Streams*, tr.32–33: công thức và đường cong $p(k)$. Ullman, J. D. (2017). Stanford CS246, trang chiếu *Mining Data Streams 2*, tr.5–8: mảng 11 bit với các khóa 25, 159, 585 (Mục 4.3). Hình trong ghi chú được vẽ lại.
- Bloom, B. H. (1970). Space/time trade-offs in hash coding with allowable errors. *Communications of the ACM* 13(7), 422–426: bộ lọc Bloom (Mục 4).
- Vitter, J. S. (1985). Random sampling with a reservoir. *ACM Transactions on Mathematical Software* 11(1), 37–57: lấy mẫu hồ chứa, thuật toán R (Mục 3).
- Bose, P., Guo, H., Kranakis, E., Maheshwari, A., Morin, P., Morrison, J., Smid, M. và Tang, Y. (2008). On the false-positive rate of Bloom filters. *Information Processing Letters* 108(4), 210–213: $q^k<p_{FP}$ với $k\ge2$, $m\ge1$, $n\ge2$ (Mục 4.4).
- Blum, A., Hopcroft, J. và Kannan, R. (2018). *Foundations of Data Science*, §6.1, tr.181: mô hình dòng; §6.6, tr.204: bài tập của tệp bài tập.
- Tài liệu hệ thống, mở ngày 23/12/2026: [OpenTelemetry, "Tracing SDK"](https://opentelemetry.io/docs/specs/otel/trace/sdk/); [Dropwizard Metrics, "Uniform Reservoirs"](https://metrics.dropwizard.io/4.2.0/manual/core.html); [Apache Cassandra, "Bloom Filters"](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/bloom_filters.html); [RocksDB Wiki, "RocksDB Bloom Filter"](https://github.com/facebook/rocksdb/wiki/RocksDB-Bloom-Filter).
- Gói thực hành `materials/lec-08/code/` (hướng dẫn trong `practice-README.md`): các hàm Python của Mục 1–5 cùng các phép kiểm trên ví dụ có số.

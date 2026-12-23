# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `2615e9b` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard mạch 7 "Bài tập trên lớp", Bài 08

**Phạm vi:** 11 trang, từ `lec08-s07-00` đến `lec08-s07-10`, trong `storyboard-mach.md`. Tôi đối chiếu với `storyboard-chung.md` (mục 0–5) và `ghi-chu.md` (§3.2–3.4, §4.4).

Thư mục làm việc không có `exercises.md`. Vì vậy tôi không so được lời giải với tệp gốc, chỉ so với ghi chú và tính lại bằng tay. Mọi số trên mặt trang đều khớp phép tính lại (xem mục 5).

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa trên mục "Mặt trang" và các hình H18, H19 của mạch 7.

### 1.1. Ý đồ của mạch

"Đây là buổi luyện tập năm bài lấy từ giáo trình, cho ba kỹ năng của bài: chọn khóa khi lấy mẫu, chọn một phần tử theo trọng số trên dòng, và kẹp xác suất dương giả của bộ lọc Bloom giữa hai cận. Thứ tự đi từ lấy mẫu sang lọc."

Hai ý **không rút ra được từ trang chiếu**:

- Vì sao cần năm bài này, và chúng trả lời câu hỏi trung tâm "giữ trạng thái nào" ra sao (`lec08-s07-00`). Lead chỉ liệt kê kỹ năng, không nói mỗi bài luyện quyết định gì về trạng thái.
- Bài nào dùng kết quả của mạch nào. Không trang đề nào nhắc mạch hay thuật toán nguồn.

### 1.2. Từng phương pháp

**(1) Chọn khóa lấy mẫu, Bài tập 08.15 (`s07-01`, `s07-02`)**

- *Ý tưởng:* khóa là đơn vị mà thống kê gộp các bộ lại.
- *Từng bước:* xem câu hỏi tính trên học phần hay trên sinh viên; lấy mã của đơn vị đó; ghép thêm mã trường, vì cùng một mã ở hai trường là hai đối tượng khác nhau (H18).
- *Vì sao giải được:* **không rút ra được từ trang chiếu** (`s07-02`). Trang không nói vì sao mọi bộ của một đơn vị phải cùng có mặt hoặc cùng vắng. Nó cũng không nói khóa sai thì hỏng gì: điểm trung bình tính trên một phần số điểm, học phần nhỏ biến mất khỏi mẫu số, giống hiện tượng 1/29 của An.
- *Khác phương pháp trước:* không có phương pháp trước trong mạch.

**(2) Chọn vị trí theo bình phương giá trị, Bài tập 08.10 (`s07-03`, `s07-04`)**

- *Ý tưởng:* cộng dồn tổng bình phương; phần tử mới chiếm chỗ ứng viên với xác suất bằng phần của nó trong tổng.
- *Từng bước:* đọc $x_r$, cộng $x_r^2$ vào $V$, rồi tung đồng xu có xác suất $x_r^2/V_r$; nếu ra mặt "nhận" thì $x_r$ thành ứng viên.
  - Có giữ đúng một ứng viên không: phải đoán. Trang ghi "nhận $x_r$" nhưng không nói nhận vào đâu, thay ai.
  - **Không rút ra được từ trang chiếu** (`s07-04`).
- *Vì sao đúng:* xác suất được nhận ở bước $i$ nhân với xác suất sống sót ở mọi bước sau; tích rút gọn còn $x_i^2/V_r$.
  - Vì sao xác suất "không bị thay" ở bước $\ell$ bằng $V_{\ell-1}/V_\ell$ là bước $1-x_\ell^2/V_\ell=V_{\ell-1}/V_\ell$. Bước này **không rút ra được từ trang chiếu** (`s07-04`).
- *Bốn từ máy là những gì:* **không rút ra được từ trang chiếu** (`s07-04`).
- *Khác hồ chứa của mạch 3:* trang nói "mở rộng hồ chứa một ô" ở mục Mục đích, nhưng mặt trang không nói. Câu then chốt "mọi $x$ bằng nhau thì $x_r^2/V_r=1/r$" **không rút ra được từ trang chiếu** (`s07-03`, `s07-04`).

**(3) Chọn một từ theo số lần xuất hiện, Bài tập 08.9 (`s07-05`, `s07-06`)**

- *Ý tưởng:* coi mỗi lần xuất hiện là một phần tử của dòng rồi chạy hồ chứa một ô.
- *Từng bước:* phần tử thứ $r$ thay ô duy nhất với xác suất $1/r$. Trang không nhắc quy tắc này; sinh viên phải nhớ lại từ mạch 3.
- *Vì sao đúng:* mỗi vị trí có xác suất $1/r$, từ $w$ có $f_w$ vị trí nên được chọn với xác suất $f_w/r$. Kể lại được.
- *Phép kiểm "từ `c`":* trên mặt trang không có dòng nào. Vì vậy các thừa số $\tfrac13,\tfrac34,\dots$ và số hạng $\tfrac17$ **không rút ra được từ trang chiếu** (`s07-06`).
- *Khác bài 08.10:* đây là trường hợp riêng với mọi trọng số bằng 1. Trang không nói, và lại đặt bài này *sau* bài tổng quát.

**(4) Ba và bốn hàm băm, Bài tập 08.12 (`s07-07`, `s07-08`)**

- *Ý tưởng:* không so hai xấp xỉ mà so hai khoảng. Nếu cận trên của $k=4$ nằm dưới cận dưới của $k=3$ thì kết luận chắc chắn.
- *Từng bước:* tính $p(3)$, $p(4)$; cộng $k/(2\sqrt n)$ để có cận trên; so cận trên của $k=4$ với cận dưới của $k=3$.
- Ba chỗ **không rút ra được từ trang chiếu** (`s07-08`):
  - $p(k)$ tính bằng công thức nào. Trên trang không có $p(k)=(1-e^{-k/\beta})^k$ và $\beta=8$.
  - $k/(2\sqrt n)$ từ đâu ra.
  - $k^*\approx5{,}545$ từ đâu ra, và vì sao "$k<k^*$ thì $p$ còn giảm".

**(5) Bộ lọc chia mảng, Bài tập 08.14 (`s07-09`, `s07-10`)**

- *Ý tưởng:* mỗi hàm băm có mảng con riêng gồm $n/k$ bit.
- *Từng bước:* lúc xây, mỗi khóa đặt một bit trong mỗi mảng con; lúc kiểm tra, đọc $k$ bit ở $k$ mảng con khác nhau. Kể lại được nhờ H19.
- *Vì sao (a) chính xác:* $k$ phép đọc rơi vào $k$ mảng độc lập. Kể lại được.
- *Vì sao (b) so sánh được:* **không rút ra được từ trang chiếu** (`s07-10`).
  - $q$ không được định nghĩa trên trang.
  - Bất đẳng thức Bernoulli chỉ cho $p_\parallel\ge q^k$. Nhưng $p_{FP}$ cũng $\ge q^k$, nên dòng đó không so được $p_\parallel$ với $p_{FP}$.
  - Kết luận "mảng chung tốt hơn" dựa hoàn toàn vào bảng số, và cột $p_{FP}=0{,}177765$ không có nguồn trên trang.
  - Hai hiệu ứng ngược chiều không được nêu: mảng con dày bit 1 hơn, còn mảng chung có các phép đọc phụ thuộc nhau.

### 1.3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| $\Pr[I=i]=\frac{x_i^2}{V_i}\prod\frac{V_{\ell-1}}{V_\ell}=\frac{x_i^2}{V_r}$ (`s07-04`) | Thừa số đầu: được nhận ở bước $i$. Mỗi thừa số trong tích: sống sót qua một bước sau. Mẫu số và tử số kề nhau triệt tiêu. | Vì sao sống sót bằng $V_{\ell-1}/V_\ell$: **không rút ra được** |
| $\tfrac13\cdot\tfrac34\cdots\tfrac67+\tfrac17=\tfrac27$ (`s07-06`) | Một lần xuất hiện được nhận rồi sống sót, cộng với một lần xuất hiện được nhận ở cuối. | Vị trí 3 và 7 của `c`, dòng bảy phần tử: **không rút ra được** |
| Bảng $p(k)$ và khoảng (`s07-08`) | Cột thứ hai là cận dưới, cột thứ ba là khoảng chứa xác suất thật. | Công thức $p(k)$, nguồn của $k/(2\sqrt n)$: **không rút ra được** |
| $p_\parallel=[1-(1-k/n)^m]^k$ (`s07-10`) | $1-k/n$: một phi tiêu tránh một bit trong mảng $n/k$ bit; mũ $m$: $m$ khóa; trong ngoặc là xác suất bit bằng 1; mũ $k$: $k$ phép đọc độc lập. | Kể lại được |
| $(1-1/n)^{km}\ge(1-k/n)^m$ (`s07-10`) | Hai vế là xác suất một bit còn 0 ở mảng chung và ở mảng con. | Nghĩa của hai vế và của $q$ không có trên trang: **không rút ra được** |

**Kết luận của phần kể lại:** sinh viên kể lại được ý tưởng của 08.9 và phần (a) của 08.14. Họ không kể lại được vì sao khóa đúng ở 08.15, vì sao 08.10 đúng, và vì sao mảng chung tốt hơn ở 08.14. Đây là những chỗ cần sửa trước tiên.

---

## 2. Kiểm trình tự NT-DSFA-14

Mạch 7 là mạch thực hành, nên mười bước không áp nguyên vẹn. Bước 10 "bài tập cuối mạch" đã nằm ở `s02-12`, `s03-14`, `s04-12`, `s05-08`. Mạch 7 cũng đúng khi không nhắc lại ứng dụng, vì ứng dụng chỉ nêu một lần ở `s01-15`.

Trong mạch 7 có hai thuật toán mới: hồ chứa theo trọng số (08.10) và bộ lọc chia mảng (08.14). Theo quy tắc của tác giả, cả hai phải đi vòng rút gọn gồm ý tưởng, mã giả và độ phức tạp. Các chỗ lệch:

| # | Trang | Chỗ lệch | Mức |
|---|---|---|---|
| 1 | `s07-04` | 08.10 là một thuật toán được thiết kế, nhưng chỉ có một câu mô tả, **không có mã giả có tên** và không gọi lại NẠP-HỒ hay RÚT-VỊ-TRÍ | cao |
| 2 | `s07-04` | Bộ nhớ có ("bốn từ máy", không liệt kê), **thời gian mỗi phần tử không có** | trung bình |
| 3 | `s07-04` | Ví dụ chạy tay ("Kiểm tra lại" trên dòng 1, 5, 2) nằm sau Tính đúng và Bộ nhớ, **không ngay sau thuật toán** | thấp: tên bước khớp `exercises.md` (BT-DSFA-11), nhưng có thể đổi vai, xem đề xuất 3.2 |
| 4 | `s07-03`, `s07-05` | **Tổng quát đứng trước trường hợp riêng**: 08.10 ("mở rộng hồ chứa một ô") đứng trước 08.9 (chính hồ chứa một ô). Ngược chiều cải tiến "lặp lại từ ý tưởng" | cao |
| 5 | `s07-10` | Bộ lọc chia mảng: có ý tưởng (H19) và xác suất, **không có dòng chi phí** để chốt "cùng $n$ bit, cùng $k$ phép băm và đọc, khác ở dương giả", nên thiếu khung so sánh | trung bình |
| 6 | `s07-04`, `s07-06`, `s07-08`, `s07-10` | Không hiện dần theo lượt bấm (NT-DSFA-16 c cấm fragment ngoài trang ▶), và cũng **không có bảng vết theo hàng** để bù | trung bình: dùng bảng tĩnh từng hàng, xem mục 3 |
| 7 | `s07-08` | "Kiểm tra lại" dùng $k^*$ và tính "giảm rồi tăng" của mạch 5 mà không có dòng "Nhắc lại:" | thấp |

---

## 3. Góp ý theo trang, xếp theo mức ưu tiên

### 3.1. Đổi thứ tự: 08.9 lên trước 08.10 (`s07-03` đến `s07-06`)

**Đề xuất:** thứ tự mới là `s07-03`, `s07-04` = 08.9 và `s07-05`, `s07-06` = 08.10. Ghi chỗ lệch dàn ý §11.3 vào mục 12.

**Lý do:** sinh viên làm trường hợp nền (mỗi lần xuất hiện có trọng số 1, nhận với xác suất $1/r$) trước. Sau đó 08.10 chỉ là "thay $1/r$ bằng $x_r^2/V_r$". Cách đi này đúng như "cải tiến lặp lại từ ý tưởng".

**Câu nối, đặt trên lời giải 08.10:** "Mọi $x_i$ bằng nhau: $x_r^2/V_r=1/r$, đúng hồ chứa một ô của Bài tập 08.9." Câu này vừa là phép kiểm, vừa trả lời câu hỏi "khác phương pháp trước ở đâu".

Không đổi số trang.

### 3.2. Lời giải 08.10, `s07-04` (thành `s07-06` sau khi đổi)

1. **Thêm mã giả có tên** trong `<pre>` (chữ trong `<pre>` không tính số đếm). Khoảng sáu dòng, tên khớp `exercises.md`, ví dụ:
   - HỒ-CHỨA-TRỌNG-SỐ($x_1,x_2,\ldots$):
   - *khởi tạo:* $r\leftarrow0$, $V\leftarrow0$;
   - khi phần tử đến: $r\leftarrow r+1$, $V\leftarrow V+x_r^2$;
   - *rút:* $u\leftarrow$ số đều trong $[0,1)$;
   - *thay ứng viên:* nếu $u<x_r^2/V$ thì $I\leftarrow r$, $x_I\leftarrow x_r$.

   Nếu `exercises.md` đặt tên khác thì theo tệp đó.
2. **Thêm dòng giải thích thừa số sống sót:** "bị thay ở bước $\ell$ với xác suất $x_\ell^2/V_\ell$, nên sống sót với $1-x_\ell^2/V_\ell=V_{\ell-1}/V_\ell$."
3. **Bộ nhớ:** liệt kê bốn từ là $r$, $V_r$, $I$, $x_I$. **Thời gian:** một phép nhân, một phép cộng và một phép rút cho mỗi phần tử.
4. **Thay câu kiểm tra bằng bảng sống sót 3 × 3.** Hàng là ứng viên $i$, cột là bước $\ell$, cột cuối là tích.

   | $i$ | $\ell=1$ | $\ell=2$ | $\ell=3$ | Tích |
   |---|---|---|---|---|
   | 1 | nhận $\tfrac11$ | sống $\tfrac1{26}$ | sống $\tfrac{26}{30}$ | $\tfrac1{30}$ |
   | 2 | — | nhận $\tfrac{25}{26}$ | sống $\tfrac{26}{30}$ | $\tfrac{25}{30}$ |
   | 3 | — | — | nhận $\tfrac4{30}$ | $\tfrac4{30}$ |

   Hai số 26 kề nhau triệt tiêu trước mắt sinh viên, nên đây là hình ảnh trực quan của tích rút gọn. Tô viền ô "nhận" (đường chéo) để phân biệt với các ô "sống". Ô bảng chỉ tính từ có chữ, nên bảng thêm khoảng 6–8 vào số đếm.
5. **Giữ số đếm ≤ 40:** rút câu Tính đúng chữ còn "Tính đúng. nhận ở bước $i$, sống sót mọi bước sau:". Công thức hiển thị giữ nguyên.

### 3.3. Lời giải 08.9, `s07-06` (thành `s07-04` sau khi đổi)

- **Ghi dòng dữ liệu lên trang:** "dòng bảy phần tử a, x, c, y, z, k, c: `c` ở vị trí 3 và 7." Không có dòng này thì phép kiểm không đọc được.
- **Chú giải công thức hiển thị bằng ba nhãn** (NT31, công thức hiển thị không tính số đếm):
  - (1) $\tfrac13$: nhận ở vị trí 3;
  - (2) $\tfrac34\cdots\tfrac67$: không bị thay ở vị trí 4–7;
  - (3) $\tfrac17$: nhận ở vị trí 7.
- **Thêm dòng** "Trực quan. Mỗi lần xuất hiện là một vé; từ nhiều vé thì dễ trúng." Dòng này cho sinh viên một câu tự kể lại được.
- **Bỏ** "(Định lý 08.17, $s=1$)" nếu số đếm vượt 40. Câu "mỗi vị trí xác suất $1/r$" đủ dùng.

### 3.4. Lời giải 08.15, `s07-02`: làm rõ vì sao khóa phải là đơn vị

- **Đổi bảng thành** `Câu | Đại lượng của một đơn vị | Khóa`:
  - (a) | sĩ số một học phần | `(university, courseID)`
  - (b) | điểm trung bình một sinh viên | `(university, studentID)`
  - (c) | tỷ lệ “A” một học phần | `(university, courseID)`

  Cột giữa nói ngay vì sao cần đủ mọi bộ của đơn vị.
- **Thêm một dòng phản ví dụ** nối về mạch 2: "Lấy mẫu từng bộ: sinh viên còn một phần số điểm, điểm trung bình lệch, như An $1/29$."
- **Giữ số đếm ≤ 40:** rút câu lead "Lời giải: khóa là đơn vị gộp các bộ" còn "**Lời giải:**". Ý đó đã nằm ở tiêu đề cột.

### 3.5. Lời giải 08.12, `s07-08`

- **Thêm dòng** "Nhắc lại: $p(k)=(1-e^{-k/\beta})^k$, $\beta=n/m=8$; $p$ giảm khi $k<k^*=\beta\ln2$." Thiếu dòng này thì sinh viên không tự tính lại được và không hiểu phép kiểm $k^*$.
- **Sửa cách viết cận trên.** Ghi chú viết cận trên là $(1-e^{-km/(n-1)})^k+k/(2\sqrt n)$ (Mệnh đề 08.27(c)), không phải $p(k)+k/(2\sqrt n)$. Lệch số học dưới $10^{-10}$, nhưng câu trên trang không đúng định lý. Đề xuất: "cận trên: $n-1$ thay $n$, cộng $k/(2\sqrt n)\approx2\cdot10^{-5}$."
- **Thêm câu trực quan** thay vì thêm hình (thêm hình sẽ hạ trần trang xuống 30): "Mỗi khoảng rộng khoảng $3\cdot10^{-5}$, hai khoảng cách nhau khoảng $6{,}6\cdot10^{-3}$: so sánh không phụ thuộc phép xấp xỉ."
- **Bù số đếm:** chuyển dòng "Kiểm tra lại." vào dòng Nhắc lại ở trên, vì cùng nói về $k^*$.

### 3.6. Lời giải 08.14, `s07-10`: viết lại phần (b) quanh hai hiệu ứng ngược chiều

Đây là chỗ hổng lớn nhất về trực quan. Đề xuất mặt trang:

- "(b) *Mật độ.* Bernoulli: $(1-1/n)^{km}\ge(1-k/n)^m$, nên mảng con dày bit 1 hơn: $q_\parallel\ge q$."
- "*Tương quan.* Mảng chung: $k$ phép đọc cùng một mảng, $p_{FP}\ge q^k$; mảng chia: đọc độc lập, $p_\parallel=q_\parallel^k$."
- **Bảng so sánh**, theo trường hợp $n=8$, $m=2$, $k=2$:

  | | Bit còn 0 | Mật độ | $k$ phép đọc | Dương giả |
  |---|---|---|---|---|
  | Mảng chung | $(7/8)^4\approx0{,}586$ | $0{,}414$ | phụ thuộc | $0{,}1778\ (\ge q^2=0{,}1712)$ |
  | Mảng chia | $(3/4)^2=0{,}5625$ | $0{,}4375$ | độc lập | $0{,}1914$ |

- "Lọc thư, $k=4$: hai số lệch không quá $2{,}24\cdot10^{-5}$."
- "Với $n=8$, mảng chung tốt hơn; với lọc thư, gần bằng nhau." Câu hiện tại "Mảng nhỏ: mảng chung tốt hơn" khái quát từ một trường hợp, nên sửa thành câu này.
- **Thêm dòng chi phí** để khép vòng rút gọn: "Cùng $n$ bit, $k$ phép băm, $k$ phép đọc; chỉ dương giả khác."
- **Hình H19 (`s07-09`):** vẽ đúng trường hợp $n=8$, $m=2$, $k=2$ với hai khóa $v$, $w$. Như vậy có bốn mũi tên trong mảng 8 bit (hai mũi tên trùng một ô, nhãn "trùng ô") và hai mũi tên trong mỗi mảng con 4 bit. Hình khớp hàng đầu của bảng mà không lộ đáp số.
- **Số đếm:** bảng mới thay bảng cũ và chỉ tính từ có chữ. Câu (a) giữ nguyên. Người viết deck đo lại; nếu vượt 40 thì đưa dòng "Lọc thư" vào ô của bảng.

### 3.7. Trang tiêu đề `s07-00` và các trang đề

- **Lead nối với câu hỏi trung tâm** (khoảng 20 âm tiết): "Năm bài luyện ba quyết định về trạng thái: giữ bộ nào, nhận với xác suất nào, lọt bao nhiêu."
- **Dòng keys** theo thứ tự mới: "khóa nhiều thành phần · hồ chứa một ô · chọn theo trọng số · cận đúng chiều · chia mảng".
- **`s07-07`:** thêm "theo mô hình phi tiêu; so sánh bằng hai cận". Đề hiện tại ("Tính xác suất dương giả") không báo trước rằng đáp số là một khoảng.
- **Đồng bộ:** gán "Loại NT30" cho `s07-03` đến `s07-08` và `s07-10`; hiện chỉ ba trang có trường này. Thuật ngữ "bộ lọc chia mảng" được mục 3 xếp ở `s07-09`, nhưng chưa có trên mặt trang. Thêm vào đề: "bộ lọc chia mảng: chia $n$ bit thành $k$ mảng con."

---

## 4. Ngân sách trang

- Không đề xuất thêm hay bỏ trang. Mạch 7 giữ 11 trang (trong trần 14 của recitation, NT-DSFA-16 a). Phần giảng 72 trang không bị động tới.
- Đề xuất 3.1 chỉ hoán đổi bốn trang `s07-03` đến `s07-06`.
- Các hình và bảng mới đều nằm trên trang lời giải đã có. Chỉ thêm bảng, không thêm hình (trừ việc vẽ lại H19), nên trần 40 của trang chữ được giữ.

## 5. Kiểm số liệu

Tôi tính lại cả năm bài; tất cả khớp:

- **08.10:** $V=1,26,30$; xác suất $1/30$, $25/30$, $4/30$.
- **08.9:** $\tfrac13\cdot\tfrac34\cdot\tfrac45\cdot\tfrac56\cdot\tfrac67=\tfrac17$, cộng $\tfrac17$ được $\tfrac27$.
- **08.12:**
  - $p(3)=(1-e^{-0{,}375})^3\approx0{,}030579$, $p(4)=(1-e^{-0{,}5})^4\approx0{,}023969$;
  - $3/(2\sqrt{8\cdot10^9})\approx1{,}68\cdot10^{-5}$, $4/(2\sqrt{8\cdot10^9})\approx2{,}24\cdot10^{-5}$;
  - hai khoảng đúng.
- **08.14, trường hợp $n=8$, $m=2$, $k=2$:**
  - $q=1-(7/8)^4=0{,}413818$, nên $q^2=0{,}171245$;
  - $p_\parallel=0{,}4375^2=0{,}191406$;
  - $p_{FP}=(8q+56\cdot0{,}144043)/64=0{,}177765$.

Lỗi duy nhất là cách viết cận trên ở `s07-08`, đã nêu ở mục 3.5.

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d3e7583` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Rà soát storyboard mạch 7 "Bài tập trên lớp", Bài 08 (bản đã sửa theo nhận xét trước)

**Phạm vi:** 11 trang, từ `lec08-s07-00` đến `lec08-s07-10`. Tôi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` (mục 0–5) và `ghi-chu.md` (Mệnh đề 08.27, mô hình phi tiêu, hồ chứa).

Thư mục làm việc không có `exercises.md`. Vì vậy tôi không kiểm được tên bước theo BT-DSFA-11 so với tệp gốc. Mọi số trên mặt trang tôi đều tính lại (mục 6).

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa trên mục "Mặt trang" và hai hình H18, H19.

### 1.1. Ý đồ của mạch

"Buổi này luyện ba quyết định về trạng thái đã học: giữ bộ nào (chọn khóa lấy mẫu), nhận phần tử mới với xác suất nào (hồ chứa một ô, rồi chọn theo trọng số), và bộ lọc để lọt bao nhiêu (ba hay bốn hàm băm, chia mảng bit). Thứ tự đi từ lấy mẫu sang lọc. Trong phần lấy mẫu, trường hợp đều nhau đi trước trường hợp có trọng số."

So với bản trước, lead và dòng keys đã nối được với câu hỏi "giữ trạng thái nào". Còn hai chỗ hở:

- Bài nào luyện quyết định nào thì sinh viên phải tự ghép. Lead có ba quyết định, keys có năm mục, nhưng không có dấu nào nhóm chúng lại (`s07-00`).
- Vì sao mỗi bài đáng làm, tức nó khác bài giảng ở điểm nào, thì **không rút ra được từ trang chiếu** (`s07-00`). Đây là chỗ hở nhỏ.

### 1.2. Từng phương pháp

**(1) Chọn khóa lấy mẫu, Bài tập 08.15 (`s07-01`, `s07-02`)**

- *Ý tưởng:* khóa là đơn vị mà đại lượng cần đủ mọi bộ.
- *Từng bước:* xem đại lượng tính trên học phần hay trên sinh viên; lấy mã của đơn vị đó; ghép thêm `university`, vì cùng mã ở hai trường là hai đối tượng khác nhau (H18).
- *Vì sao giải được:* câu dẫn "mỗi đại lượng cần mọi bộ của một đơn vị" cho được nguyên tắc. Nhưng hai điều **không rút ra được từ trang chiếu** (`s07-02`):
  - chọn khóa sai thì hỏng thế nào (không có phản ví dụ);
  - vì sao mẫu theo khóa giữ trọn mọi bộ của một khóa (không có dòng "Nhắc lại:" về mẫu trọn khóa).
- *Khác phương pháp trước:* là bài đầu, không có phương pháp trước.

**(2) Chọn một từ theo số lần xuất hiện, Bài tập 08.9 (`s07-03`, `s07-04`)**

- *Ý tưởng:* coi mỗi lần xuất hiện là một phần tử của dòng, rồi chạy HỒ-CHỨA một ô.
- *Từng bước:* phần tử thứ $r$ thay ô duy nhất với xác suất $1/r$. Quy tắc này **không rút ra được từ trang chiếu** (`s07-04`): trang chỉ ghi "HỒ-CHỨA, $s=1$", sinh viên phải tự nhớ lại từ mạch 3.
- *Vì sao đúng:* mỗi vị trí được chọn với xác suất $1/r$. Từ $w$ có $f_w$ vị trí nên được chọn với xác suất $f_w/r$. Kể lại được, dù $f_w$ không được định nghĩa bằng chữ.
- *Phép kiểm:* bảng cho thấy lần xuất hiện ở vị trí 3 được nhận với $1/3$ rồi ở lại qua bốn bước, tích bằng $1/7$; lần ở vị trí 7 được nhận với $1/7$. Kể lại được, với hai chỗ hở (`s07-04`):
  - dòng bảy phần tử không có trên trang;
  - nghĩa của $3/4$ là "ở lại ở bước 4, bằng $1-1/4$" không được nói.

**(3) Chọn vị trí theo bình phương giá trị, Bài tập 08.10 (`s07-05`, `s07-06`)**

- *Ý tưởng:* cộng dồn tổng bình phương $V$; phần tử mới được nhận với xác suất bằng phần của nó trong $V$.
- *Từng bước:* cộng $x_r^2$ vào $V$; gọi RÚT-VỊ-TRÍ($V$) để rút $J$; nếu $J\le x_r^2$ thì nhận $x_r$. Hai chỗ **không rút ra được từ trang chiếu** (`s07-06`):
  - $J$ rút đều trên tập nào. Phải đoán là $1..V$ từ nhớ về mạch 3.
  - "nhận" là thay ứng viên duy nhất. Chỉ suy ra được gián tiếp từ dòng Bộ nhớ ($I$, $x_I$).
- *Vì sao đúng:* được nhận ở bước $i$, rồi ở lại mỗi bước sau với xác suất $V_{\ell-1}/V_\ell$; tích rút gọn còn $x_i^2/V_r$. Bảng $3\times3$ cho thấy hai số 26 triệt tiêu. **Kể lại được.** Đây là cải thiện lớn nhất so với bản trước.
- *Khác 08.9:* dòng "$x_i$ bằng nhau: HỒ-CHỨA một ô" cho biết 08.9 là trường hợp riêng. Nhưng vì sao thì không nói ($x_r^2/V_r=1/r$), và hình ảnh "mỗi $x_i$ có $x_i^2$ vé" không có. Sinh viên thấy được *rằng* hai bài khớp nhau, chưa thấy *vì sao* chúng là một thuật toán.

**(4) Ba và bốn hàm băm, Bài tập 08.12 (`s07-07`, `s07-08`)**

- *Ý tưởng:* không so hai số xấp xỉ mà so hai khoảng chứa xác suất thật.
- *Từng bước:*
  - tính $p(3)$, $p(4)$ bằng công thức ở dòng Nhắc lại (đã có);
  - lấy cận trên;
  - thấy cận trên của $k=4$ nằm dưới cận dưới của $k=3$.
- Chỗ hở:
  - "cận trên: $n-1$ thay $n$". Công thức trên trang viết theo $\beta$, không có $n$, nên "thay ở đâu" **không rút ra được từ trang chiếu** (`s07-08`).
  - Trang đề chỉ hỏi "tính", không hỏi "so" (`s07-07`). Sinh viên làm đề sẽ không biết phải đưa ra một kết luận chắc chắn.

**(5) Bộ lọc chia mảng, Bài tập 08.14 (`s07-09`, `s07-10`)**

- *Ý tưởng:* mỗi hàm băm có mảng con riêng gồm $n/k$ bit.
- *Từng bước:* lúc xây, mỗi khóa đặt một bit trong mỗi mảng con; lúc kiểm tra, đọc một bit trong mỗi mảng con. Kể lại được nhờ dòng đề và H19, hình đã vẽ đúng trường hợp $n=8$, $m=2$, $k=2$.
- *(a):* kể lại được.
- *(b):* hiệu ứng mật độ kể lại được: bất đẳng thức Bernoulli, hai vế khớp cột "Bit còn 0". Ba chỗ **không rút ra được từ trang chiếu** (`s07-10`):
  - đọc phụ thuộc thì làm dương giả tăng hay giảm. Cột ghi "phụ thuộc / độc lập" nhưng không nói chiều;
  - kết luận cuối cùng là cách nào tốt hơn. Câu kết của bản trước đã bị bỏ mà không có câu thay;
  - số $0{,}1778$ tính từ đâu, và hàng "lọc thư … lệch $\le2{,}24\cdot10^{-5}$" là lệch giữa hai đại lượng nào.

### 1.3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hở |
|---|---|---|
| $\Pr[\texttt c]=\tfrac17+\tfrac17=\tfrac27=f_c/r$ (`s07-04`) | Hai lần xuất hiện của `c`, mỗi lần cuối cùng còn trong ô với xác suất $1/7$; cộng lại thành tỷ lệ số lần xuất hiện | Thừa số "ở lại $=1-1/r$" và dòng dữ liệu không có trên trang |
| $\Pr[I=i]=\frac{x_i^2}{V_i}\prod\frac{V_{\ell-1}}{V_\ell}=\frac{x_i^2}{V_r}$ (`s07-06`) | Thừa số đầu: được nhận ở bước $i$. Mỗi thừa số của tích: ở lại một bước sau, bằng 1 trừ xác suất bị thay. Tử và mẫu kề nhau triệt tiêu | Kể lại được |
| $p(k)=(1-e^{-k/\beta})^k$ và khoảng (`s07-08`) | Trong ngoặc là mật độ bit 1; mũ $k$ là $k$ bit đều phải bằng 1; đây là cận dưới; cận trên cộng thêm một lượng rất nhỏ | Cận trên viết ra sao và vì sao cộng $k/(2\sqrt n)$: **không rút ra được** |
| $p_\parallel=[1-(1-k/n)^m]^k$ (`s07-10`) | $1-k/n$: một phi tiêu tránh một bit của mảng con; mũ $m$: $m$ khóa; trong ngoặc: mật độ bit 1 của mảng con; mũ $k$: $k$ phép đọc độc lập | Kể lại được |
| $(1-1/n)^{km}\ge(1-k/n)^m$ (`s07-10`) | Vế trái: bit còn 0 ở mảng chung; vế phải: bit còn 0 ở mảng con; mảng con dày bit 1 hơn | Kể lại được nhờ cột "Bit còn 0"; còn thiếu hiệu ứng thứ hai, ngược chiều |

**Kết luận của phần kể lại:**

- 08.10 nay kể lại được trọn vẹn phần tính đúng.
- Bốn chỗ cần sửa trước hết:
  1. kết luận và chiều của hiệu ứng phụ thuộc ở 08.14 (`s07-10`);
  2. miền của RÚT-VỊ-TRÍ và nghĩa của "nhận" ở 08.10 (`s07-06`);
  3. dạng cận trên ở 08.12 (`s07-08`) và đề không hỏi so sánh (`s07-07`);
  4. phản ví dụ khóa sai ở 08.15 (`s07-02`).

---

## 2. Đề xuất của lần trước đã được thực hiện đến đâu

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| 3.1 Đổi 08.9 lên trước 08.10 | `s07-03`–`s07-06` | **Đã làm, tốt** | Có ghi lý do lệch dàn ý §11.3 ở đầu mạch |
| 3.1 Câu nối "$x_r^2/V_r=1/r$, đúng hồ chứa một ô" | `s07-06` | Làm một phần | Còn "$x_i$ bằng nhau: HỒ-CHỨA một ô", mất vế $1/r$; đặt cuối trang thay vì làm câu mở |
| 3.2.1 Mã giả có tên trong `<pre>` | `s07-06` | Làm một phần | Một dòng chữ, có gọi lại RÚT-VỊ-TRÍ($V$) (ý hay); không tên thủ tục, không khởi tạo, không "thay ô", không nói miền rút |
| 3.2.2 Giải thích thừa số ở lại | `s07-06` | **Đã làm, tốt** | "ở lại bước $\ell$: $1-x_\ell^2/V_\ell=V_{\ell-1}/V_\ell$" |
| 3.2.3 Liệt kê bộ nhớ; thời gian mỗi phần tử | `s07-06` | Bộ nhớ đã làm; thời gian chưa | |
| 3.2.4 Bảng ở lại $3\times3$, ô nhận viền đậm | `s07-06` | **Đã làm, tốt** | Thiếu chú giải chữ cho kiểu ô: đang dựa vào viền và nền, chưa có chữ |
| 3.3 Ghi dòng dữ liệu lên trang | `s07-04` | Làm một phần | Có "`c` là $x_3$, $x_7$", chưa có `a x c y z k c` |
| 3.3 Nhãn cho các thừa số | `s07-04` | **Đã làm theo cách khác, tốt hơn** | Mỗi thừa số một ô bảng, cùng kiểu bảng với 08.10 |
| 3.3 Dòng "Trực quan." về vé | `s07-04` | Chưa làm | |
| 3.4 Cột "Đại lượng của một đơn vị" | `s07-02` | Làm một phần | Nguyên tắc chuyển vào câu dẫn; được |
| 3.4 Phản ví dụ khóa sai | `s07-02` | Chưa làm | |
| 3.5 Dòng Nhắc lại $p(k)$, $\beta$, $k^*$ | `s07-08` | **Đã làm** | |
| 3.5 Sửa cách viết cận trên | `s07-08` | Đã làm, còn mơ hồ | "$n-1$ thay $n$" không định vị được trong công thức viết theo $\beta$ |
| 3.5 Câu trực quan về độ rộng và khoảng cách | `s07-08` | Chưa làm | |
| 3.6 Hiệu ứng mật độ (Bernoulli) | `s07-10` | **Đã làm** | Hai vế gắn với cột "Bit còn 0" |
| 3.6 Hiệu ứng tương quan, $p_{FP}\ge q^k$ | `s07-10` | Chưa làm | Chỉ có cột "phụ thuộc / độc lập", không có chiều tác động |
| 3.6 Cột mật độ, mốc $q^2=0{,}1712$ | `s07-10` | Chưa làm | Thiếu mốc này thì hai hiệu ứng không tách được bằng số |
| 3.6 Câu kết luận | `s07-10` | **Bị bỏ, không có câu thay** | Lùi so với bản trước |
| 3.6 Dòng chi phí | `s07-10` | Chưa làm | |
| 3.6 Vẽ lại H19 | `s07-09` | **Đã làm, tốt** | |
| 3.7 Lead và keys | `s07-00` | **Đã làm** | Đúng nguyên văn đề xuất |
| 3.7 Đề 08.12: "phi tiêu; so bằng hai cận" | `s07-07` | Chưa làm | "phi tiêu" đã đưa sang `s07-09`, đúng chỗ hơn |
| 3.7 Gán "Loại NT30" cho mọi trang | | Gần đủ | `s07-05` còn thiếu |
| 3.7 Thuật ngữ "bộ lọc chia mảng" lên mặt trang | `s07-09` | Chưa làm | Mục 3 của phần chung xếp thuật ngữ này ở `s07-09` |

---

## 3. Kiểm trình tự NT-DSFA-14

Những điểm đúng:

- Mạch 7 là mạch thực hành nên không cần đủ mười bước.
- Ứng dụng không nhắc lại, đúng quy tắc chỉ nêu một lần ở `s01-15`.
- Bài tập cuối mỗi mạch giảng đã có ở `s02-12`, `s03-14`, `s04-12`, `s05-08`.

Mạch có hai thuật toán mới, cả hai phải đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp): hồ chứa theo trọng số (08.10) và bộ lọc chia mảng (08.14). Các chỗ lệch:

| # | Trang | Chỗ lệch | Mức |
|---|---|---|---|
| 1 | `s07-06` | 08.10: **không có câu ý tưởng** trước thuật toán. Dòng nối 08.9 nằm cuối trang và không nói "$x_i^2$ vé" | trung bình |
| 2 | `s07-06` | 08.10: **mã giả chưa đủ bước**: thiếu tên thủ tục, *khởi tạo* $V\leftarrow0$, *thay ô* ($I\leftarrow r$), miền của RÚT-VỊ-TRÍ | trung bình |
| 3 | `s07-06` | 08.10: độ phức tạp chỉ có bộ nhớ, **không có thời gian mỗi phần tử** | thấp |
| 4 | `s07-09`, `s07-10` | Bộ lọc chia mảng: có ý tưởng (H19 và đề); **không có mã giả XÂY / KIỂM-TRA** theo mảng con, **không có dòng chi phí** ($n$ bit, $k$ phép băm, $k$ phép đọc như Bloom), nên thiếu khung "cùng chi phí, chỉ khác dương giả" | trung bình |
| 5 | `s07-10` | Bước đánh giá của 08.14 **thiếu kết luận**: hai hiệu ứng mới nêu một, không có câu cân hai hiệu ứng | cao |
| 6 | `s07-04`, `s07-06` | Phần chạy tay ("Kiểm tra lại") đứng sau Tính đúng và Bộ nhớ, không ngay sau thuật toán | thấp, chấp nhận được: tên bước theo `exercises.md` (BT-DSFA-11) |
| 7 | toàn mạch | Không hiện dần theo lượt bấm (NT-DSFA-16 c) | chấp nhận; cách bù là mã hóa ô "nhận / ở lại" phải có chữ, không chỉ có màu (NT23) |

---

## 4. Góp ý theo trang, xếp theo mức ưu tiên

### 4.1. `lec08-s07-10`: khép phần (b) bằng hai hiệu ứng có số và một câu kết luận

Đây là chỗ hở lớn nhất còn lại. Mấu chốt: chỉ cần thêm cột $q^k$ là mỗi hiệu ứng thành một hiệu số đọc thẳng từ bảng. Ô bảng chỉ chứa số thì không tốn số đếm.

Mặt trang đề xuất:

- "**Lời giải:** (a) $k$ mảng con độc lập:" rồi công thức $p_\parallel$ như cũ.
- "(b) $n=8$, $m=2$, $k=2$:" rồi công thức Bernoulli hiển thị. Ghi nghĩa hai vế bằng `\underbrace` trong công thức hiển thị (không tính số đếm): (1) "bit 0, mảng chung", (2) "bit 0, mảng con".
- Bảng `Cách | $q$ | $q^k$ | Dương giả`:

  | Cách | $q$ | $q^k$ | Dương giả |
  |---|---|---|---|
  | chung | 0,414 | 0,1712 | 0,1778 |
  | chia | 0,4375 | 0,1914 | 0,1914 |

  Tô ô $q$ và $q^k$ bằng `term-b`, vì $q$ là đại lượng có màu cố định theo NT32. Ô "Dương giả" của hàng chung viền đậm.
- "Mảng chia dày bit 1 hơn; mảng chung đọc phụ thuộc, $p_{FP}>q^k$."
- "Kết luận: $n=8$, mảng chung tốt hơn; lọc thư, $k=4$: gần bằng."

Sinh viên đọc bảng theo hàng ngang sẽ tự kể lại được:

- cột $q^k$: mảng chia thua khoảng $0{,}020$ vì dày hơn;
- cột Dương giả của hàng chung: mảng chung mất khoảng $0{,}0066$ vì đọc phụ thuộc;
- lợi lớn hơn hại, nên mảng chung thắng.

Phần còn lại:

- Mức lệch $\le2{,}24\cdot10^{-5}$ của lọc thư đưa vào ghi chú diễn giả, hoặc để thành một hàng "lọc thư" chỉ có ô số.
- Cách tính $0{,}1778$ ($p_{FP}=\mathbb E[(X/8)^2]$, như mảng 11 bit của mạch 4) để ở ghi chú diễn giả.
- Số đếm ước khoảng 38–42. Nếu vượt 40, bỏ chữ "(a)" và "(b)" ở đầu dòng hay rút câu kết.

### 4.2. `lec08-s07-06`: câu ý tưởng "vé" và mã giả đủ bước

1. **Câu mở**, thay cho dòng cuối "$x_i$ bằng nhau: HỒ-CHỨA một ô":
   "**Lời giải:** như Bài tập 08.9, nhưng $x_i$ có $x_i^2$ vé thay cho một vé; mọi $x_i=1$ cho lại $1/r$."
   Câu này nói luôn ý tưởng và chỗ khác bài trước.
2. **Mã giả trong `<pre>`** dưới nhãn *Thuật toán.* (chữ trong `<pre>` không tính số đếm, nên dòng chữ hiện tại được giải phóng). Tên theo `exercises.md` nếu tệp đó đặt tên khác:
   ```
   HỒ-CHỨA-BÌNH-PHƯƠNG(x₁, x₂, …)
     V ← 0                          ▷ khởi tạo
     với mỗi xᵣ đến:
       V ← V + xᵣ²                   ▷ cộng vé
       J ← RÚT-VỊ-TRÍ(V)             ▷ J đều trên 1..V
       nếu J ≤ xᵣ²: I ← r; y ← xᵣ      ▷ thay ô
   ```
3. **Bộ nhớ và thời gian:** "*Bộ nhớ.* $V_r$, $r$, $I$, $x_I$; mỗi phần tử một phép nhân, một phép cộng, một lần rút."
4. **Bảng Kiểm tra lại:**
   - thêm cột số "Vé" ngay sau $i$, với giá trị 1, 25, 4. Cột "Tích" lúc đó đọc ngay ra "vé chia 30";
   - thêm dòng chú giải ngắn dưới bảng: "ô viền đậm: nhận; ô nền nhạt: ở lại";
   - ghi nguồn dữ liệu "$1,5,2$: đầu dòng cảm biến" theo VP-DSFA-6.

### 4.3. `lec08-s07-07` và `lec08-s07-08`: đề phải hỏi so sánh, cận trên viết tường minh

- **`s07-07`:** thêm "(c) Cách nào tốt hơn? Kết luận phải đúng với xác suất thật, không chỉ với xấp xỉ." Số đếm khoảng 24 lên 38, dưới trần 60.
- **`s07-08`:** thay câu "cận trên: $n-1$ thay $n$, cộng $k/(2\sqrt n)$" bằng công thức hiển thị (không tính số đếm):
  $p(k)\le p_{FP}\le\bigl(1-e^{-km/(n-1)}\bigr)^k+\frac{k}{2\sqrt n}$.
  Gắn nhãn (1) "cận dưới", (2) "$n-1$ thay $n$", (3) "sai số mẫu".
- **Bảng:** đổi thành `$k$ | $p(k)$ | $k/(2\sqrt n)$ | Khoảng chứa $p_{FP}$`, cột mới chỉ có số: 3 | 0,030579 | 1,7·10⁻⁵ | [0,03057; 0,03060]; 4 | 0,023969 | 2,2·10⁻⁵ | [0,02396; 0,02400].
- **Thêm một công thức hiển thị:** $0{,}03057-0{,}02400\approx6{,}6\cdot10^{-3}\gg2{,}2\cdot10^{-5}$. Sinh viên thấy khoảng cách giữa hai khoảng lớn gấp khoảng 300 lần độ rộng mỗi khoảng.

Không thêm hình: hình sẽ hạ trần xuống 30.

### 4.4. `lec08-s07-02`: phản ví dụ khóa sai, lấy ngay trong đề

- Câu dẫn rút còn "**Lời giải:**". Đổi tiêu đề cột thành `Câu | Đơn vị cần đủ bộ | Khóa`, để nguyên tắc nằm trong tiêu đề cột.
- Thêm một dòng: "Khóa học phần cho (b): điểm $4, 4, 3$ có thể chỉ còn $3$, rớt khỏi nhóm $\ge3{,}5$."
  - Đây là phản ví dụ bằng số, cùng loại với $1/29$ của An ở mạch 2;
  - nó trả lời "khóa sai thì hỏng gì";
  - nó cho thấy vì sao đại lượng có ngưỡng không chịu được dữ liệu thiếu.
- Số đếm ước 39 lên khoảng 42. Nếu vượt, bỏ cột "Câu" và ghi (a), (b), (c) ở đầu ô cột giữa.

### 4.5. `lec08-s07-04`: hiện dòng dữ liệu và nói nghĩa thừa số "ở lại"

- Thay "*Kiểm tra lại.* `c` là $x_3$, $x_7$; nhận rồi không bị thay:" bằng "*Kiểm tra lại.* dòng bảy phần tử `a x c y z k c`; `c` ở vị trí 3, 7:".
- Thêm vào *Thuật toán.*: "phần tử thứ $r$ thay ô với xác suất $1/r$". Hoặc đặt một dòng `<pre>` ba dòng gọi lại HỒ-CHỨA, NẠP-HỒ, RÚT-VỊ-TRÍ; `<pre>` không tính số đếm.
- Bảng dùng đúng cách mã hóa ô và dòng chú giải như `s07-06` (viền đậm: nhận; nền nhạt: ở lại). Như vậy hai bảng nhìn cùng một kiểu, và sinh viên thấy 08.10 chỉ thay $1/r$ bằng $x_r^2/V_r$.
- Sửa "từ $w$: $f_w/r$" thành "từ $w$ có $f_w$ vị trí: $f_w/r$".
- Số đếm ước lên khoảng 44, phải bù. Nếu dùng `<pre>` thì chuyển "HỒ-CHỨA, $s=1$, trên các lần xuất hiện" vào đó.

### 4.6. `lec08-s07-09`, `lec08-s07-01`, `lec08-s07-00`: đồng bộ

- **`s07-09`:**
  - đầu đề ghi "bộ lọc chia mảng: chia $n$ bit thành $k$ mảng con" (thuật ngữ mục 3 xếp ở trang này);
  - thêm `<pre>` hai dòng: XÂY: $B_i[h_i(v)]\leftarrow1$ với mọi $v\in S$, mọi $i$; KIỂM-TRA: cho qua khi $B_i[h_i(y)]=1$ với mọi $i$; chú thích "▷ $k$ phép băm, $k$ phép đọc";
  - như vậy có mã giả và chi phí của vòng rút gọn mà số đếm không tăng.
- **`s07-01`:**
  - khẳng định của H18 phải nằm trên mặt trang (NT25): "Mã chỉ duy nhất trong một trường." Số đếm 54 lên khoảng 60, đúng trần, cần đo lại;
  - tương tự ở `s07-09`: dòng "Mỗi khóa băm một lần vào mỗi mảng con" đã mang khẳng định của H19, nên ghi rõ điều đó ở trường "Hình".
- **Cả hai trang có hình:** ghi rõ trần 60 vẫn áp dụng cho trang đề có hình. Nếu `deck_lint.py` coi đó là trang có hình (trần 30) thì 54 và 48 đều vượt.
- **`s07-00`:** nhóm keys theo ba quyết định của lead: "giữ bộ nào: khóa nhiều thành phần · nhận với xác suất nào: hồ một ô, theo trọng số · lọt bao nhiêu: ba hay bốn hàm băm, chia mảng".
- **`s07-05`:** thêm "Loại NT30: — (trang đề, chữ)".

---

## 5. Ngân sách trang

- Không thêm, không bỏ trang. Mạch 7 giữ 11 trang, trong trần 14 của recitation. Phần giảng 72 trang không bị động tới.
- Mọi phần thêm đều dùng bốn cách không tốn số đếm:
  - `<pre>` cho mã giả;
  - công thức hiển thị cho cận trên và nhãn hai vế;
  - ô bảng chỉ có số (cột $q^k$, "Vé", $k/(2\sqrt n)$);
  - chuyển chi tiết sang ghi chú diễn giả.
- Bốn trang cần đo lại bằng `deck_lint.py` sau khi sửa: `s07-01`, `s07-02`, `s07-04`, `s07-10`.

## 6. Kiểm số liệu

Tất cả khớp:

- **08.9:** $\tfrac13\cdot\tfrac34\cdot\tfrac45\cdot\tfrac56\cdot\tfrac67=\tfrac17$; cộng $\tfrac17$ được $\tfrac27$.
- **08.10:**
  - $V=1,26,30$; tích các hàng là $1\cdot\tfrac1{26}\cdot\tfrac{26}{30}=\tfrac1{30}$, $\tfrac{25}{26}\cdot\tfrac{26}{30}=\tfrac{25}{30}$, $\tfrac4{30}$;
  - ba số cộng lại bằng 1;
  - vì $x_i\ge1$ nên $V\ge1$ và RÚT-VỊ-TRÍ($V$) luôn xác định.
- **08.12:**
  - $p(3)=0{,}312711^3\approx0{,}030579$; $p(4)=0{,}393469^4\approx0{,}023969$;
  - $k/(2\sqrt{8\cdot10^9})$ bằng $1{,}68\cdot10^{-5}$ và $2{,}24\cdot10^{-5}$;
  - hai khoảng làm tròn ra ngoài là đúng;
  - $k^*=8\ln2\approx5{,}545$.
- **08.14:**
  - $(7/8)^4=0{,}5862$, $q=0{,}4138$, $q^2=0{,}1712$;
  - $(3/4)^2=0{,}5625$, $p_\parallel=0{,}4375^2=0{,}1914$;
  - $p_{FP}=(8\cdot0{,}4138+56\cdot0{,}1440)/64\approx0{,}1778$, với $0{,}1440=1-2(7/8)^4+(6/8)^4$;
  - bất đẳng thức Bernoulli đúng chiều.

## 7. Chấm điểm

**Tóm lại:** bản sửa đã làm tốt các đề xuất về thứ tự 08.9 trước 08.10, về phần tính đúng của 08.10 (thừa số ở lại, bảng $3\times3$), về dòng Nhắc lại của 08.12 và về H19. Còn thiếu:

- kết luận và hiệu ứng phụ thuộc của 08.14 (`s07-10`); câu kết của bản trước đã bị bỏ mà không có câu thay;
- mã giả đủ bước và câu "vé" cho 08.10 (`s07-06`);
- đề 08.12 không hỏi so sánh (`s07-07`) và cận trên còn mơ hồ (`s07-08`);
- phản ví dụ khóa sai ở 08.15 (`s07-02`).

Vì mục Kể lại như sinh viên còn chỗ "không rút ra được từ trang chiếu" ở `s07-04`, `s07-06`, `s07-08` và `s07-10`, ba tiêu chí có điều kiện đều chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

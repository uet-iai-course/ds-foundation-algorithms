# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát storyboard mạch 7 "Bài tập trên lớp", Bài 08 (vòng 3, bản đã sửa theo nhận xét vòng 2)

**Phạm vi:** 11 trang, từ `lec08-s07-00` đến `lec08-s07-10`. Tôi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` (mục 0–5) và `ghi-chu.md` (Mệnh đề 08.27 cùng chứng minh, mô hình phi tiêu, hồ chứa).

Thư mục làm việc không có `exercises.md`, nên tôi không kiểm được lời đề và tên bước so với tệp gốc (BT-DSFA-11). Tôi tính lại mọi số trên mặt trang (mục 6).

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa trên mục "Mặt trang" và hai hình H18, H19.

### 1.1. Ý đồ của mạch

"Buổi này luyện ba quyết định về trạng thái đã học:
- giữ bộ nào: chọn khóa nhiều thành phần khi lấy mẫu;
- nhận phần tử mới với xác suất nào: hồ chứa một ô, rồi chọn theo trọng số;
- bộ lọc để lọt bao nhiêu: ba hay bốn hàm băm, chia mảng bit.

Thứ tự đi từ lấy mẫu sang lọc. Trong phần lấy mẫu, trường hợp đều nhau đi trước trường hợp có trọng số."

Nay dòng keys đã nhóm theo ba quyết định của lead, nên sinh viên tự ghép được bài nào luyện quyết định nào. Chỉ còn một chỗ hở nhỏ: mỗi bài thêm gì so với bài giảng thì **không rút ra được từ trang chiếu** (`s07-00`). Ví dụ, ở 08.12 điểm mới là so bằng hai cận chứ không bằng xấp xỉ. Ở 08.14 điểm mới là một biến thể của Bloom.

### 1.2. Từng phương pháp

**(1) Chọn khóa lấy mẫu, Bài tập 08.15 (`s07-01`, `s07-02`)**

- *Ý tưởng:* khóa là đơn vị mà đại lượng cần đủ mọi bộ. Tiêu đề cột "Đơn vị cần đủ bộ" nói đúng điều này.
- *Từng bước:* xem đại lượng tính trên học phần hay trên sinh viên; lấy mã của đơn vị đó; ghép thêm `university`, vì mã chỉ duy nhất trong một trường (dòng dưới H18).
- *Vì sao giải được:* nay có phản ví dụ "Khóa học phần cho (b): điểm 4, 4, 3 có thể chỉ còn 3". Sinh viên thấy được chọn khóa sai thì hỏng gì. Hai chỗ còn phải tự nhớ hay tự suy:
  - mẫu theo khóa giữ trọn hay bỏ trọn mọi bộ của một khóa. Đây là lý do khóa phải là đơn vị, và trang không nhắc lại điều này (`s07-02`, mức nhẹ);
  - "chỉ còn 3" nghĩa là chỉ học phần thứ ba được vào mẫu. Sinh viên phải tự suy ra, vì trang không có hình hay bảng nhỏ nào cho thấy ba học phần, mỗi học phần một số phận (`s07-02`).
- *Khác phương pháp trước:* là bài đầu, không có phương pháp trước.

**(2) Chọn một từ theo số lần xuất hiện, Bài tập 08.9 (`s07-03`, `s07-04`)**

- *Ý tưởng:* coi mỗi lần xuất hiện là một phần tử, rồi chạy hồ chứa một ô.
- *Từng bước:* phần tử thứ $r$ thay ô với xác suất $1/r$. Nay quy tắc này đã có trên trang. **Kể lại được.**
- *Vì sao đúng:* mỗi vị trí cuối cùng còn trong ô với xác suất $1/r$. Từ có $f_w$ vị trí thì được chọn với xác suất $f_w/r$. **Kể lại được.** Riêng vì sao mỗi vị trí được $1/r$ thì sinh viên phải nhớ lại Định lý 08.17 với $s=1$, hoặc đọc ngược từ bảng.
- *Phép kiểm:* lần xuất hiện ở vị trí 3 được nhận với $1/3$ rồi sống qua bốn bước; lần ở vị trí 7 được nhận với $1/7$. Hai chỗ **không rút ra được từ trang chiếu** (`s07-04`):
  - dòng bảy phần tử `a x c y z k c` không có trên trang. Sinh viên không tự kiểm được rằng `c` nằm ở vị trí 3 và 7, và rằng $r=7$;
  - các ô $\tfrac34,\tfrac45,\ldots$ chỉ có nền nhạt, không có chữ. Nghĩa "ở lại ở bước $\ell$, bằng $1-1/\ell$" không được nói ở đâu, trong khi `s07-06` có đúng dòng đó cho trường hợp trọng số.

**(3) Chọn vị trí theo bình phương giá trị, Bài tập 08.10 (`s07-05`, `s07-06`)**

- *Ý tưởng:* như 08.9, nhưng $x_i$ có $x_i^2$ vé thay vì một vé. Câu mở của lời giải nói đúng điều này. **Kể lại được.**
- *Từng bước* (theo `<pre>`):
  - khởi tạo tổng vé $V=0$;
  - mỗi phần tử đến thì cộng vé của nó vào $V$;
  - rút một số đều trong $1..V$ bằng RÚT-VỊ-TRÍ, thủ tục quen từ mạch 3;
  - nếu số rút rơi vào phần vé của phần tử mới thì phần tử mới thay ô.

  **Kể lại được.** Chỗ ở bản trước còn hở (rút trên miền nào, "nhận" nghĩa là gì) nay đã rõ.
- *Vì sao đúng:* phần tử được nhận ở bước $i$, rồi ở lại mỗi bước sau với xác suất $V_{\ell-1}/V_\ell$. Tích rút gọn còn $x_i^2/V_r$. Bảng $3\times3$ có cột "Vé" 1, 25, 4 cho thấy cột "Tích" chính là vé chia 30. **Kể lại được.**
- *Khác 08.9:* sinh viên thấy được "như 08.9 nhưng nhiều vé". Riêng điều mọi $x_i=1$ thì $V_\ell=\ell$ và công thức về lại $1/r$ chỉ suy ra được gián tiếp (`s07-06`). Hai bảng lại dùng chỉ số khác nhau ($r$ ở `s07-04`, $\ell$ ở `s07-06`), và bảng 08.9 không có cột "Vé". Vì vậy sinh viên chưa *nhìn* thấy hai bài là một thuật toán.
- *Chỗ lệch ký hiệu:* `<pre>` lưu `y ← xᵣ`, còn dòng Bộ nhớ ghi $x_I$. Đây là hai tên cho một đại lượng.

**(4) Ba và bốn hàm băm, Bài tập 08.12 (`s07-07`, `s07-08`)**

- *Ý tưởng:* không so hai số xấp xỉ mà so hai khoảng chứa xác suất thật.
- *Từng bước:* tính $p(3)$, $p(4)$; cộng độ lệch $k/(2\sqrt n)$ để được cận trên; thấy cận trên của $k=4$ nằm dưới cận dưới của $k=3$. Khoảng cách giữa hai khoảng là $6{,}6\cdot10^{-3}$, lớn hơn rất nhiều so với độ rộng mỗi khoảng. **Kể lại được.** Đây là cải thiện rõ nhất của vòng này.
- Hai chỗ còn hở:
  - nhãn (2) "$n-1$ thay $n$" đứng trong công thức viết theo $km/(n-1)$, còn dòng Nhắc lại viết $p(k)$ theo $\beta$. Trang không ghi $\beta=n/m$, nên sinh viên không nối được $k/\beta$ với $km/n$ (`s07-08`);
  - nhãn (3) "độ lệch $X/n$ khỏi $q$" dùng $X$ và $q$, nhưng trang không nói đó là tỷ lệ bit 1 thật và kỳ vọng của nó. Nghĩa của nhãn này **không rút ra được từ trang chiếu** nếu sinh viên quên mạch 4 (`s07-08`).
- Trang đề vẫn chỉ hỏi "tính", không hỏi "so" (`s07-07`). Kết luận "bốn hàm băm tốt hơn" vì thế là phần thêm của lời giải.

**(5) Bộ lọc chia mảng, Bài tập 08.14 (`s07-09`, `s07-10`)**

- *Ý tưởng:* mỗi hàm băm có mảng con riêng.
- *Từng bước:* lúc xây, mỗi khóa đặt một bit trong mỗi mảng con; lúc kiểm tra, đọc một bit trong mỗi mảng con. Chi phí là $k$ phép băm và $k$ phép đọc, như Bloom. **Kể lại được** nhờ `<pre>` và H19.
  - Trang không ghi cỡ mảng con $n/k$. Sinh viên chỉ suy ra được từ hình (8 bit thành 4 + 4), trong khi công thức $(1-k/n)^m$ cần đúng con số này (`s07-09`).
  - Tên "bộ lọc chia mảng" vẫn chưa có trên mặt trang (`s07-09`).
- *(a):* **kể lại được.**
- *(b):* cả hai hiệu ứng nay đọc được từ bảng.
  - Mảng con dày bit 1 hơn: $q$ là 0,4375 so với 0,414.
  - Mảng chung đọc phụ thuộc: dương giả 0,1778 lớn hơn $q^k=0{,}1712$.
  - Với $n=8$, mảng chung tốt hơn.

  Ba chỗ hở:
  - số 0,1778 tính từ đâu **không rút ra được từ trang chiếu** (`s07-10`);
  - câu (b) hỏi so sánh tổng quát theo $n,m,k$, nhưng trang chỉ trả lời cho $n=8$. Hàng "lọc thư" của bản trước đã bị bỏ. Sinh viên dễ khái quát sai thành "mảng chung luôn tốt hơn rõ rệt", trong khi với $n$ lớn hai cách gần như bằng nhau (`s07-10`);
  - H19 ghi "trùng ô" ở mảng chung. Trang lời giải không nói rằng chính sự trùng này làm mảng chung thưa bit 1 hơn, tức là vế (1) lớn hơn vế (2) của bất đẳng thức Bernoulli. Sinh viên dễ đọc "trùng ô" là điều xấu (`s07-09`, `s07-10`).

### 1.3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hở |
|---|---|---|
| $\Pr[\texttt c]=\tfrac17+\tfrac17=\tfrac27=f_c/r$ (`s07-04`) | Hai lần xuất hiện của `c`, mỗi lần cuối cùng còn trong ô với xác suất $1/7$; cộng lại được tỷ lệ số lần xuất hiện | Dòng dữ liệu và nghĩa "ở lại $1-1/\ell$" của các thừa số không có trên trang |
| $\Pr[I=i]=\frac{x_i^2}{V_i}\prod\frac{V_{\ell-1}}{V_\ell}=\frac{x_i^2}{V_r}$ (`s07-06`) | Thừa số đầu: được nhận ở bước $i$. Mỗi thừa số của tích: ở lại một bước sau. Tử và mẫu kề nhau triệt tiêu, còn vé chia tổng vé | Kể lại được |
| $p(k)\le p_{FP}\le(1-e^{-km/(n-1)})^k+\frac{k}{2\sqrt n}$ (`s07-08`) | (1) xấp xỉ chuẩn là cận dưới; (2) cận trên đổi $n$ thành $n-1$ trong số mũ; (3) cộng thêm phần do số bit 1 thật lệch khỏi kỳ vọng | Thiếu $\beta=n/m$ để nối với dòng Nhắc lại; nghĩa của $X$, $q$ trong nhãn (3) |
| $0{,}03057-0{,}02400\gg2{,}2\cdot10^{-5}$ (`s07-08`) | Hai khoảng cách nhau xa hơn nhiều lần độ rộng của chúng, nên kết luận đúng cho xác suất thật | Kể lại được |
| $p_\parallel=[1-(1-k/n)^m]^k$ (`s07-10`) | $1-k/n$: một khóa tránh một bit của mảng con; mũ $m$: $m$ khóa; trong ngoặc: mật độ bit 1 của mảng con; mũ $k$: $k$ phép đọc độc lập | Cỡ $n/k$ chỉ có trên hình |
| $(1-1/n)^{km}\ge(1-k/n)^m$ (`s07-10`) | Vế trái: bit còn 0 ở mảng chung; vế phải: bit còn 0 ở mảng con; mảng con dày bit 1 hơn (khớp cột $q$) | Kể lại được |
| Ô "Dương giả" 0,1778 (`s07-10`) | Dương giả thật của mảng chung, lớn hơn $q^k$ | Cách tính **không rút ra được từ trang chiếu** |

**Kết luận của phần kể lại:** 08.10 và 08.12 nay kể lại được gần trọn. Bốn chỗ cần sửa trước hết:

1. trả lời (b) của 08.14 cho $n$ lớn, và nguồn của 0,1778 (`s07-10`);
2. dòng dữ liệu và nghĩa "ở lại" ở 08.9 (`s07-04`);
3. $\beta=n/m$ và nghĩa của $X$, $q$ ở 08.12 (`s07-08`);
4. thuật ngữ "bộ lọc chia mảng" và cỡ $n/k$ (`s07-09`).

---

## 2. Đề xuất của vòng 2 đã được thực hiện đến đâu

| Đề xuất vòng 2 | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| 4.1 Bảng `Cách \| q \| q^k \| Dương giả`, tô `term-b`, viền ô | `s07-10` | **Đã làm, tốt** | Hai hiệu ứng đọc thẳng từ bảng. Ô $q^k$ cũng tô `term-b`, trong khi NT32 chỉ gán màu này cho $q$ (lỗi nhỏ) |
| 4.1 Nhãn hai vế Bernoulli bằng `\underbrace` | `s07-10` | **Đã làm** | |
| 4.1 Câu "đọc phụ thuộc, $p_{FP}>q^k$" | `s07-10` | Làm một phần | Kết luận ghi "chung đọc phụ thuộc" nhưng không ghi chiều. Chiều chỉ đọc được từ bảng |
| 4.1 Kết luận "$n=8$: chung tốt hơn; lọc thư, $k=4$: gần bằng" | `s07-10` | Làm một phần | Mất vế "lọc thư: gần bằng". Đây là câu trả lời tổng quát của (b) |
| 4.2.1 Câu mở "vé" | `s07-06` | **Đã làm** | Mất vế "mọi $x_i=1$ cho lại $1/r$" |
| 4.2.2 Mã giả trong `<pre>` | `s07-06` | **Đã làm, khá** | Có khởi tạo, cộng vé, miền rút, thay ô. Còn thiếu dòng tên thủ tục và dòng trả kết quả; lệch tên `y` với $x_I$; chưa đặt dưới nhãn *Thuật toán.* |
| 4.2.3 Thời gian mỗi phần tử | `s07-06` | **Đã làm** | "$O(1)$ mỗi phần tử" |
| 4.2.4 Cột "Vé" | `s07-06` | **Đã làm, tốt** | |
| 4.2.4 Dòng chú giải kiểu ô | `s07-04`, `s07-06` | Thay bằng chữ "nhận" trong ô | Được cho ô nhận. Ô ở lại vẫn chỉ có nền nhạt, không có chữ |
| 4.2.4 Ghi nguồn "1, 5, 2: đầu dòng cảm biến" (VP-DSFA-6) | `s07-06` | Chưa làm | |
| 4.3 Đề 08.12 hỏi so sánh | `s07-07` | Chưa làm | Xem 4.6: phụ thuộc lời đề của `exercises.md` |
| 4.3 Cận trên tường minh, ba nhãn, cột $k/(2\sqrt n)$, công thức hiệu | `s07-08` | **Đã làm, tốt** | |
| 4.4 Tiêu đề cột "Đơn vị cần đủ bộ"; phản ví dụ khóa sai | `s07-02` | **Đã làm** | Phản ví dụ còn ở dạng chữ, xem 4.5 |
| 4.5 Quy tắc $1/r$ trên trang | `s07-04` | **Đã làm** | |
| 4.5 Sửa "$f_w$ vị trí" | `s07-04` | **Đã làm** | |
| 4.5 Dòng bảy phần tử `a x c y z k c` | `s07-04` | **Chưa làm** | Mới có "`c` ở vị trí 3, 7" |
| 4.5 Bảng cùng kiểu với `s07-06` | `s07-04` | Làm một phần | Cùng cách tô ô, nhưng khác chỉ số ($r$ và $\ell$) và không có cột "Vé" |
| 4.6 `<pre>` XÂY / KIỂM-TRA, chi phí | `s07-09` | **Đã làm, tốt** | |
| 4.6 Thuật ngữ "bộ lọc chia mảng" lên mặt trang | `s07-09` | **Chưa làm** (lần thứ hai) | Mục 3 của phần chung xếp thuật ngữ này ở `s07-09` |
| 4.6 Khẳng định H18 trên trang; trần 60 cho trang đề có hình | `s07-01`, `s07-09` | **Đã làm** | `s07-01` đúng 60, không còn chỗ dư (mục 5). Mục 5 của phần chung còn ghi khẳng định cũ của H18 |
| 4.6 Nhóm keys | `s07-00` | **Đã làm** | |
| 4.6 Loại NT30 cho `s07-05` | `s07-05` | **Đã làm** | |

Tóm lại, khoảng 15 trên 22 đề xuất đã làm đủ, 5 làm một phần, 2 chưa làm. Hai đề xuất chưa làm cùng vế bị mất ở `s07-10` là những chỗ còn hở chính.

---

## 3. Kiểm trình tự NT-DSFA-14

Những điểm đúng:
- Mạch 7 là mạch thực hành nên không phải đi đủ mười bước.
- Ứng dụng không nêu lại, đúng quy tắc chỉ nêu một lần ở `s01-15`. Không nên thêm ứng dụng của lấy mẫu theo trọng số.
- Bài tập cuối mỗi mạch giảng đã có ở `s02-12`, `s03-14`, `s04-12`, `s05-08`.
- Ngân sách trang không đổi.

Mạch có hai thuật toán mới, cả hai đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp):

| Thuật toán | Ý tưởng | Mã giả | Độ phức tạp | Chạy tay |
|---|---|---|---|---|
| Hồ chứa theo bình phương (08.10, `s07-06`) | có ("vé") | có, thiếu tên và dòng trả | có ($O(1)$, bộ nhớ) | có (bảng $3\times3$) |
| Bộ lọc chia mảng (08.14, `s07-09`) | có (đề và H19) | có | có ($k$ băm, $k$ đọc, $n$ bit) | không cần ở vòng rút gọn; trường hợp $n=8$ thay chỗ |

Các chỗ lệch còn lại:

| # | Trang | Chỗ lệch | Mức |
|---|---|---|---|
| 1 | `s07-06` | `<pre>` ghi ở cuối mục mặt trang, sau bảng. Không có nhãn *Thuật toán.* như `s07-04`, nên vị trí của mã giả trên trang không xác định và lệch với tên bước của 08.9 | trung bình |
| 2 | `s07-06` | Mã giả không có dòng tên thủ tục và không có dòng trả $(I,y)$. Các listing của bài đều có tên viết hoa (mục 0.4 của phần chung) | thấp |
| 3 | `s07-04`, `s07-06` | Bước "Kiểm tra lại" đứng sau Tính đúng và Bộ nhớ, không ngay sau mã giả | thấp, chấp nhận được vì theo tên bước của `exercises.md` (BT-DSFA-11) |
| 4 | `s07-10` | Bước đánh giá của 08.14 chỉ trả lời cho $n=8$, chưa trả lời phần tổng quát của câu (b) | cao |
| 5 | `s07-07` / `s07-08` | Lời giải kết luận "so sánh" trong khi đề chỉ hỏi "tính" | thấp, phụ thuộc `exercises.md` |
| 6 | toàn mạch | Không hiện dần theo lượt bấm | chấp nhận, vì NT-DSFA-16 c không cho fragment ở recitation. Cách bù là mọi kiểu ô phải có chữ (NT23): ô "ở lại" cần được gọi tên ở dòng Tính đúng |

---

## 4. Góp ý theo trang, xếp theo mức ưu tiên

### 4.1. `lec08-s07-10`: trả lời (b) cho $n$ lớn và nối với "trùng ô" của H19

1. **Thêm hai hàng "lọc thư" vào bảng.** Ô bảng chỉ tính từ có chữ cái, nên số đếm chỉ thêm khoảng 4.

   | Cách | $q$ | $q^k$ | Dương giả |
   |---|---|---|---|
   | chung, $n=8$ | 0,414 | 0,1712 | 0,1778 |
   | chia, $n=8$ | 0,4375 | 0,1914 | 0,1914 |
   | chung, lọc thư | 0,3935 | 0,02397 | $\le0{,}02400$ |
   | chia, lọc thư | 0,3935 | 0,02397 | 0,02397 |

   Với $m=10^9$, $k=4$, hiệu số mũ của hai cách là $mk(k-1)/(2n^2)\approx10^{-10}$. Vì vậy hai giá trị $q$ trùng nhau tới chữ số thứ chín. Mảng chung nằm trong khoảng $[0{,}02396;\ 0{,}02400]$ của `s07-08`.
2. **Thay câu kết** bằng: "**Kết luận:** $n=8$: chung tốt hơn; lọc thư: gần bằng." Hai hiệu ứng đã đọc được từ bảng. Muốn nói chiều của hiệu ứng phụ thuộc thì đổi tiêu đề cột thành "Dương giả $\mathbb E[(X/n)^k]$". Công thức trong tiêu đề chỉ tính một đơn vị, và nó cho biết luôn nguồn của 0,1778: đó là $p_{FP}$ thật của mạch 4. Phép khai triển $(8q+56\cdot0{,}1440)/64$ để ở ghi chú diễn giả.
3. **Nối với H19:** thêm vào chú giải của Bernoulli "(1) mảng chung: trùng ô, thưa hơn". Như vậy nhãn "trùng ô" của H19 có nghĩa. Ở trang đề, sinh viên thấy trùng ô. Ở trang lời giải, sinh viên thấy trùng ô làm mảng chung thưa bit 1 hơn, tức là có lợi.
4. **Màu:** chỉ ô $q$ mang `term-b` (NT32). Ô $q^k$ để thường.
5. **Số đếm:** khoảng 40 thành 42–44. Bù bằng cách đưa "bit còn 0; $n=8$, $m=2$, $k=2$:" vào một công thức hiển thị (không tính số đếm), hoặc bỏ "(a)", "(b)" ở đầu dòng.

### 4.2. `lec08-s07-04` và `lec08-s07-06`: làm hai bảng thành một khuôn

Mục đích của đề xuất này: sinh viên *nhìn* thấy 08.10 chỉ đổi "một vé" thành "$x_i^2$ vé".

- **`s07-04`:**
  - Đặt dòng dữ liệu trong một công thức hiển thị (không tính số đếm): $x_1..x_7=\texttt{a, x, c, y, z, k, c}$, và ghi tên "dòng bảy phần tử" (VP-DSFA-6). Lựa chọn khác là đặt dòng dữ liệu thành hàng đầu của bảng, nhưng khi đó các chữ cái a, x, c… bị tính là từ.
  - Sửa dòng Tính đúng cho song song với `s07-06`: "*Tính đúng.* ở lại bước $\ell$: $1-1/\ell$; mỗi vị trí $1/r$; $f_w$ vị trí: $f_w/r$." Ô nền nhạt nhờ đó có tên.
  - Đổi tiêu đề cột từ $r=3..7$ thành $\ell=3..7$. Thêm cột "Vé", ghi 1 ở cả hai hàng.
  - Số đếm khoảng 39 thành 43. Bù bằng cách rút "*Bộ nhớ.* một từ và $r$." thành "*Bộ nhớ.* từ và $r$." và bỏ dấu hai chấm thừa. Cần đo lại.
- **`s07-06`:**
  - Đặt nhãn *Thuật toán.* ở dòng đầu: "*Thuật toán.* như 08.9, nhưng $x_i$ có $x_i^2$ vé:", ngay dưới đó là `<pre>`. Mã giả thêm dòng đầu `HỒ-CHỨA-BÌNH-PHƯƠNG(x₁, x₂, …)` (hay tên mà `exercises.md` dùng) và dòng cuối `trả (I, y)`. Đổi $x_I$ ở dòng Bộ nhớ thành $y$, hoặc ngược lại.
  - Sau công thức $\Pr[I=i]$, thêm một công thức hiển thị: $x_i=1\ \text{với mọi } i:\ V_\ell=\ell,\ \tfrac{V_{\ell-1}}{V_\ell}=1-\tfrac1\ell$. Dòng này nói đúng câu "08.9 là trường hợp riêng" mà không tốn số đếm.
  - Ghi "$1,5,2$: đầu dòng cảm biến" để đúng VP-DSFA-6.

### 4.3. `lec08-s07-09`: thuật ngữ và cỡ mảng con

- Dòng đề: "**Câu hỏi (Bài tập 08.14):** bộ lọc chia mảng: chia $n$ bit thành $k$ mảng con, mỗi mảng $n/k$ bit." Thêm khoảng 6, thành 54 trên trần 60. Tiếng Anh "partitioned Bloom filter" để ở ghi chú diễn giả (mục 3 của phần chung).
- Thêm `Bᵢ[0..n/k−1] ← 0` làm dòng khởi tạo trong `<pre>`. Chữ trong `<pre>` không tính số đếm.

### 4.4. `lec08-s07-08`: nối $\beta$ với $n$, gọi tên $X$ và $q$

- Đổi "$\beta=8$" ở dòng Nhắc lại thành "$\beta=n/m=8$". Vẫn một công thức, số đếm không đổi.
- Đổi chú giải (3) thành "(3) bit 1 thật $X/n$ lệch $q$". Thêm khoảng 2. Bù bằng cách rút câu cuối thành "Cận trên $k=4$ dưới cận dưới $k=3$: bốn hàm băm tốt hơn."
- Trang này dễ có một hình rất trực quan: trục số với hai đoạn ngắn tại 0,0240 và 0,0306, khe giữa chúng ghi "$6{,}6\cdot10^{-3}$", kèm ô phóng to một đoạn ghi "rộng $\approx2\cdot10^{-5}$". Nhưng có hình thì trần hạ xuống 30, mà trang đang ở 40. Vì vậy tôi **không đề xuất** hình ở trang này. Công thức hiệu đã làm đúng việc đó.

### 4.5. `lec08-s07-02`: cho phản ví dụ một dạng nhìn được

Dòng "điểm 4, 4, 3 có thể chỉ còn 3" buộc sinh viên tự dựng ba học phần trong đầu. Nên thay bằng một bảng nhỏ ba cột, chỉ có số và dấu, đặt cạnh bảng chính:

| Học phần | CS101 | CS102 | CS103 |
|---|---|---|---|
| Điểm | 4 | 4 | 3 |
| Trong mẫu | — | — | ✓ |

Câu đi kèm: "Khóa học phần cho (b): trung bình $3$ thay $3{,}67$, rớt dưới $3{,}5$." Số đếm gần như không đổi, vì bảng chỉ thêm khoảng 5 từ có chữ, còn câu chữ ngắn đi. Nếu còn chỗ, thêm "**Nhắc lại:** khóa giữ hay bỏ trọn." (khoảng 6), để nối với Mệnh đề 08.10(a).

### 4.6. `lec08-s07-07`: đề và lời giải phải cùng một việc

- Nếu `exercises.md` (theo MMDS bài 4.3.1) chỉ hỏi "tính" thì giữ nguyên đề. Khi đó đổi trường Mục đích của `s07-07` thành "tính", và ghi ở ghi chú diễn giả `s07-08` rằng phần so sánh là mở rộng.
- Nếu muốn giữ phần so sánh như một yêu cầu thì phải sửa `exercises.md` trước, rồi mới thêm "(c) Cách nào tốt hơn với xác suất thật?". Không nên để trang chiếu lệch tệp bài tập (BT-DSFA-11).

### 4.7. Đồng bộ nhỏ

- **`s07-00`:** có thể cho keys nói luôn điểm mới của mỗi bài: "… · lọt bao nhiêu: so ba và bốn hàm băm bằng hai cận, chia mảng hay mảng chung". Trang tiêu đề mạch không tính số đếm.
- **`storyboard-chung.md`, mục 5, hàng H18:** sửa khẳng định thành "Mã chỉ duy nhất trong trường." cho khớp `s07-01`.
- **`s07-01`:** số đếm đúng 60. Phần chung ghi trần 30 cho trang có hình và trần 60 cho trang "Bài tập …" không có "Lời giải:", nhưng không nói trần nào thắng khi một trang thuộc cả hai loại. Cần chạy `deck_lint.py` trước khi dựng. Nếu cần bù, rút "dòng `Grades(…)`" thành "`Grades(…)`".

---

## 5. Ngân sách trang

- Không thêm, không bỏ trang. Mạch 7 giữ 11 trang, trong trần 14 của recitation. Phần giảng 72 trang không bị động tới.
- Mọi phần thêm dùng những cách không tốn hay tốn ít số đếm: công thức hiển thị (dòng dữ liệu, trường hợp $x_i=1$), ô bảng chỉ có số (hàng lọc thư, cột "Vé" của 08.9, bảng phản ví dụ), `<pre>`, và ghi chú diễn giả (cách tính 0,1778).
- Trang cần đo lại bằng `deck_lint.py` sau khi sửa: `s07-01` (đang 60, đúng trần), `s07-02`, `s07-04`, `s07-08`, `s07-09`, `s07-10`.

## 6. Kiểm số liệu

Mọi số tôi kiểm đều khớp.

- **08.9:** $\tfrac13\cdot\tfrac34\cdot\tfrac45\cdot\tfrac56\cdot\tfrac67=\tfrac17$; cộng $\tfrac17$ được $\tfrac27$.
- **08.10:** $V=1,\ 26,\ 30$. Tích theo hàng: $1\cdot\tfrac1{26}\cdot\tfrac{26}{30}=\tfrac1{30}$; $\tfrac{25}{26}\cdot\tfrac{26}{30}=\tfrac{25}{30}$; $\tfrac4{30}$. Ba tích cộng lại bằng 1. Vì $x_i\ge1$ nên phần tử đầu luôn được nhận và $I$ luôn xác định.
- **08.12:** $p(3)=0{,}312711^3\approx0{,}030579$; $p(4)=0{,}393469^4\approx0{,}023969$; $k/(2\sqrt{8\cdot10^9})$ bằng $1{,}68\cdot10^{-5}$ với $k=3$ và $2{,}24\cdot10^{-5}$ với $k=4$. Phần do thay $n$ bằng $n-1$ cỡ $10^{-11}$, nên không đáng kể. Hai khoảng làm tròn ra ngoài là đúng. Hiệu $0{,}03057-0{,}02400=0{,}00657$. $k^*=8\ln2\approx5{,}545$.
- **08.14:**
  - $(7/8)^4=0{,}5862$, $q=0{,}4138$, $q^2=0{,}1712$;
  - $p_{FP}=(8\cdot0{,}4138+56\cdot0{,}1440)/64\approx0{,}1777$, với $0{,}1440=1-2(7/8)^4+(6/8)^4$;
  - $(3/4)^2=0{,}5625$, $p_\parallel=0{,}4375^2\approx0{,}1914$;
  - bất đẳng thức Bernoulli $(1-1/n)^k\ge1-k/n$, nâng lên lũy thừa $m$, đúng chiều;
  - hàng lọc thư đề xuất ở 4.1: $q\approx1-e^{-1/2}=0{,}3935$, $q^4\approx0{,}02397$.

## 7. Chấm điểm

**Tóm lại:** vòng này làm tốt phần lớn đề xuất:
- 08.10 có ý tưởng "vé", mã giả, cột "Vé" và thời gian mỗi phần tử;
- 08.12 có cận trên tường minh, ba nhãn và công thức hiệu;
- 08.14 có bảng hai hiệu ứng và mã giả chi phí;
- 08.15 có phản ví dụ.

Còn ba nhóm việc:
- câu trả lời tổng quát của 08.14(b) và nguồn của 0,1778 (`s07-10`);
- dòng dữ liệu và nghĩa "ở lại" ở 08.9, cùng khuôn chung của hai bảng hồ chứa (`s07-04`, `s07-06`);
- $\beta=n/m$, nghĩa của $X$ và $q$ (`s07-08`), thuật ngữ và cỡ $n/k$ (`s07-09`).

Mục Kể lại như sinh viên còn chỗ "không rút ra được từ trang chiếu" ở `s07-04`, `s07-08`, `s07-09` và `s07-10`, và ý 3 còn hở ở ô 0,1778 và nhãn (3). Vì vậy ba tiêu chí có điều kiện chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

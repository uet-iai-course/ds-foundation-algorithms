# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `9ecd293` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Đã đọc xong storyboard mạch 3, phần chung và §3 của ghi chú. Phần dưới là báo cáo. Mã trang viết tắt là `s03-xx`, tức `lec08-s03-xx`.

---

# Rà soát storyboard mạch 3 (Bài 08): Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến H6, H21, H7, H8, H9.)*

### 1.1. Ý đồ của mạch

Ở mạch 2, mẫu theo khóa dùng một tỷ lệ cố định nên mẫu cứ lớn dần. Với tỷ lệ 1/10, mẫu đã vượt kho $G=10^8$ bộ ngay trong tháng đầu (H6, `s03-01`), mà không biết trước số bộ của tháng thì không chọn được $a$. Phần đầu của mạch giữ mẫu dưới một ngân sách cố định bằng cách hạ ngưỡng dần, và vẫn trọn khóa. Cái giá là khóa nhiều bộ dễ bị bỏ hơn (`s03-07`). Phần sau chuyển sang mẫu có đúng $s$ phần tử, mỗi phần tử cùng xác suất $s/r$: đó là hồ chứa.

**Không rút ra được từ trang chiếu (`s03-08`): vì sao lại cần "mẫu đúng $s$ phần tử, mỗi phần tử $s/r$".** Trang không nêu mẫu này phục vụ câu hỏi nào (câu hỏi theo từng bộ, như trung vị độ dài truy vấn), cũng không nói khóa còn quan trọng nữa hay không. Đọc liền sau `s03-07`, sinh viên sẽ hiểu hồ chứa là cách chữa giới hạn "khóa nhiều bộ dễ bị bỏ". Hiểu như vậy là sai, vì `s03-14` lại cho thấy hồ chứa còn tệ hơn về trọn khóa.

**Không rút ra được từ trang chiếu (cả mạch): kết luận chung của mạch.** Bảng mạch ghi rằng dưới ngân sách cố định, không cách nào vừa trọn khóa vừa giữ cùng xác suất, nhưng không trang nào nói câu này.

### 1.2. Từng phương pháp

**(a) Mẫu theo khóa với tỷ lệ cố định: giới hạn (`s03-01`).** Mẫu tăng tuyến tính theo $r$ và cắt đường kho $G$. Sinh viên kể lại được. Tuy vậy, hình chỉ có một tỷ lệ (1/10), nên dễ có người nghĩ chỉ cần chọn $a$ nhỏ hơn là xong. Ý "mọi tỷ lệ cố định rồi cũng vượt kho, vì $r$ không bị chặn" thì **không rút ra được từ trang chiếu (`s03-01`)**.

**(b) Ngưỡng giảm dần (`s03-02` đến `s03-07`).**
- *Ý tưởng trong một câu:* giữ một ngưỡng $\tau$ chỉ được giảm, và mỗi khi mẫu vượt $G$ thì bỏ trọn nhóm bộ có giá trị băm lớn nhất.
- *Từng bước:* khi bộ đến, tính băm của khóa. Băm không lớn hơn $\tau$ thì ghi vào mẫu. Nếu mẫu có hơn $G$ bộ thì tìm giá trị băm lớn nhất $c$ trong mẫu, bỏ mọi bộ mang giá trị đó, đặt $\tau$ ngay dưới $c$, và lặp lại tới khi mẫu vừa ngân sách. Chạy trên năm bộ (H7) thì kể lại được: ở $r=4$ bỏ Bình, vạch $\tau$ về 6; ở $r=5$ nhận Chi rồi bỏ ngay, vạch về 3.
- *Vì sao giải được vấn đề:* bỏ theo giá trị băm tức là bỏ trọn khóa, nên mẫu vẫn trọn khóa (khẳng định của H21). Mẫu không bao giờ vượt $G$.
- *Khác mẫu theo khóa ở đâu:* ngưỡng tự điều chỉnh thay cho $a$ cố định.
- Những chỗ **không rút ra được từ trang chiếu**:
  - `s03-02`, `s03-03`: quan hệ giữa $\tau$ và $a$. Mạch 2 giữ bộ khi $h<a$, mạch này giữ khi $h\le\tau$, còn listing lại gọi SO-NGƯỠNG với $\tau+1$. Trang không nói $a=\tau+1$.
  - `s03-02`, `s03-04`: ý then chốt là "lúc nào $W$ cũng đúng bằng mẫu theo khóa của mạch 2 với $a=\tau+1$". Ghi chú có câu này (diễn giải Ví dụ 08.8: "mẫu theo khóa với $a=4$"), mặt trang thì không.
  - `s03-04`: vì sao đặt $\tau\leftarrow c-1$ chứ không phải $\tau-1$, tức ngưỡng nhảy qua các giá trị băm không có bộ nào (9 → 6).
  - `s03-06`: "chi phí khấu hao" nghĩa là gì, và vì sao số vòng HẠ-NGƯỠNG không quá $r$. Lý lẽ "mỗi bộ chèn một lần, bị bỏ nhiều nhất một lần" không có trên mặt trang.
  - `s03-07`: vì sao Bình có mặt "khi băm nhỏ hơn An". Cơ chế là An có đúng $3=G$ bộ, nên An đi cùng bất kỳ khóa nào khác cũng vượt $G$. Trang không nói điều này. "Sáu thứ tự" cũng không rõ là thứ tự đến hay thứ tự của giá trị băm.

**(c) Lấy mẫu hồ chứa (`s03-08` đến `s03-14`).**
- *Ý tưởng trong một câu:* với mỗi phần tử mới, rút một số $j$ đều từ 1 tới $r$. Nếu $j\le s$ thì phần tử mới thay ô $j$, nếu không thì bỏ nó.
- *Từng bước:* $s$ phần tử đầu nạp thẳng vào hồ. Từ phần tử thứ $s+1$ trở đi, mỗi phần tử rút một số $j$: $j$ rơi vào $s$ ô đầu thì phần tử được nhận và đẩy phần tử đang ở ô $j$ ra, $j$ lớn hơn $s$ thì phần tử bị bỏ. Kể lại được nhờ H9 và bảng vết `s03-11`.
- *Vì sao giải được vấn đề:* phần tử mới được nhận với xác suất $s/r$ (H9: 2/5). Phần tử cũ ở lại nếu đã có mặt và không bị thay, nên vẫn còn $s/(r+1)$ (`s03-12`).
- *Khác ngưỡng giảm dần ở đâu:* **không rút ra được từ trang chiếu (`s03-09`).** Ghi chú có câu so sánh "giống quy tắc ngưỡng ($j\le s$ thay cho $h(\kappa)<a$), nhưng số được rút mới cho từng vị trí chứ không băm từ khóa, và phần tử đã giữ có thể bị thay". Đây chính là lý do hồ chứa mất trọn khóa (`s03-14`), nhưng mặt trang không có câu này.
- **Không rút ra được từ trang chiếu (`s03-08`): vì sao phải có lúc thay phần tử đã giữ.** Mục đích của trang nêu điều này, nhưng mặt trang chỉ có con số 0,31744.

### 1.3. Từng công thức chính

1. **Bất biến (`s03-05`), $W=\{x_i: i\le r,\ h(\kappa(x_i))\le\tau\}$, $|W|\le G$:**
   - $i\le r$ là các bộ đã đọc.
   - $h(\kappa(x_i))\le\tau$ là băm của khóa còn dưới ngưỡng.
   - $|W|\le G$ là ngân sách.
   - Kể lại được: "mẫu là mọi bộ đã đọc có băm khóa không vượt ngưỡng".
   - Bước 2 ("không bộ đã đọc nào có giá trị băm trong $(c,\tau]$") được khẳng định mà không có lý do, nên **không rút ra được từ trang chiếu (`s03-05`)**. Lý do là $c$ lớn nhất trong $W$ và $W$ chứa mọi bộ đã đọc có băm $\le\tau$.
   - Bước khởi tạo không có trên trang.
2. **Chi phí khấu hao $O(\log G)$ (`s03-06`):** đọc bảng thì biết mỗi bước tốn bao nhiêu. Nhưng vì sao cộng lại vẫn $O(\log G)$ mỗi bộ, dù một lần hạ ngưỡng có thể bỏ nhiều bộ, thì **không rút ra được từ trang chiếu**.
3. **Xác suất 1/3 và 1/2 (`s03-07`):** biết con số, nhưng cách đếm ra con số **không rút ra được từ trang chiếu**, vì các thứ tự không được liệt kê.
4. **0,31744 (`s03-08`):** hiểu được đây là xác suất giữ quá hai phần tử. Cách tính (nhị thức $\mathrm{Bin}(5;2/5)$) không có trên trang. Chỗ này chấp nhận được, vì con số chỉ để minh họa.
5. **$\Pr[x_i\in W_{r+1}]=\frac sr\cdot(1-\frac1{r+1})$ (`s03-12`):**
   - (1) là xác suất có mặt sau $r$ bước, (2) là xác suất không bị thay. Dòng thay số $2/4\cdot4/5=2/5$ kể lại được.
   - Vì sao xác suất bị thay là $1/(r+1)$ chứ không phải $s/(r+1)$: đây là đúng câu hỏi trong "Việc của sinh viên", nhưng **không rút ra được từ trang chiếu (`s03-12`)**. H9 ở `s03-09` có nhãn "ô 1 bị thay: 1/5" nhưng không đặt cạnh công thức.
   - Trường hợp phần tử mới ($s/(r+1)$) không có trên trang.
   - Vì sao được nhân hai xác suất (do $j$ độc lập với các lần rút trước) cũng không có.
6. **Số lần ghi $s+\sum s/i$ (`s03-13`):**
   - (1) là số lần nạp hồ, (2) là số lần thay ô, với phần tử thứ $i$ được ghi với xác suất $s/i$. Kể lại được.
   - Hai cận theo $\ln$ đo gì, và ý "chỉ khoảng $s\ln(r/s)$ lần ghi, tăng theo logarit" **không rút ra được từ trang chiếu**.
   - Dòng thay số dùng $s=100$, $r=10^6$, tách rời khỏi vết chạy `s03-11`.
7. **$\binom{990}{100}/\binom{1000}{100}$ (`s03-14`):**
   - Sinh viên phải tự hiểu tử số là "số tập 100 vị trí tránh 10 vị trí của An".
   - Câu "mọi tập 100 vị trí đồng khả năng" (Mệnh đề 08.18) chưa xuất hiện trên trang nào trước đó, nên **không rút ra được từ trang chiếu (`s03-14`)** là nó đến từ đâu.

---

## 2. Đối chiếu trình tự NT-DSFA-14

Mạch 3 gồm hai cải tiến của thuật toán chính ở mạch 2. Theo quy tắc, mỗi cải tiến đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Storyboard làm nhiều hơn mức đó: có chạy tay, bất biến và giới hạn. Dư như vậy không trái quy tắc. Những chỗ lệch:

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| L1 | **Cải tiến 2 không phải cải tiến của cải tiến 1.** `s03-07` kết bằng giới hạn "khóa nhiều bộ dễ bị bỏ", nhưng hồ chứa không chữa giới hạn này: nó đổi câu hỏi (đơn vị thống kê là từng bộ). Theo trình tự, "cải tiến lặp lại từ ý tưởng" phải xuất phát từ giới hạn vừa nêu. Ở đây thực chất là một bài toán con mới, nên cần mở bằng bước *bài toán* và nói rõ là đổi câu hỏi. | `s03-07` → `s03-08` | nặng |
| L2 | **Bài toán (Định nghĩa 08.15) đứng sau ví dụ** và gộp với ý tưởng ở `s03-09`. Trình tự yêu cầu bài toán đứng trước ví dụ. Dòng 1 của `s03-08` gần như trùng nguyên văn định nghĩa ở `s03-09`. | `s03-08`, `s03-09` | vừa |
| L3 | **Đánh giá của ngưỡng giảm dần thiếu:** không có bộ nhớ ($G+1$ bộ cùng chỉ mục); không có tốt nhất/xấu nhất (bộ bị loại tốn $O(1)$; một lần hạ ngưỡng có thể bỏ tới cỡ $G$ bộ); thiếu hàng "bỏ một bộ" của bảng ghi chú, mà hàng này là nền của lý lẽ khấu hao. | `s03-06` | vừa |
| L4 | **Đánh giá của hồ chứa chỉ đếm số lần ghi:** không có thời gian mỗi phần tử ($O(1)$: một phép rút, nhiều nhất một phép ghi); không có bộ nhớ ($s$ ô và bộ đếm $r$); không có xấu nhất ($r$ lần ghi khi mọi lần rút đều $\le s$) và tốt nhất ($s$ lần ghi). | `s03-13` | vừa |
| L5 | **Tính chất dùng mà chưa nêu:** lời giải bài tập dựa trên Mệnh đề 08.18, nhưng mệnh đề này chỉ nằm ở ghi chú diễn giả của `s03-12`. | `s03-14` | vừa |
| L6 | **Câu hỏi của mạch lộ đáp án của lượt 2:** câu hỏi đứng sẵn "Chi đến với $\tau=6$" cho biết $\tau$ sau $r=4$ trước khi lượt 2 hiện. | `s03-04` | nhẹ |
| L7 | **Khẳng định của hình không nằm trên mặt trang**, trái với tuyên bố ở mục 0 điểm 12 và mục 5 của phần chung: H6 ("Tỷ lệ cố định cho mẫu vượt kho từ tháng đầu.") thiếu ở `s03-01`; H8 ("Xác suất cần đạt giảm theo $r$; hồ giữ hai ô.") thiếu ở `s03-08`; H9 ("Một số $j$ quyết định nhận $x_5$ và ô bị thay.") được ghi là "dòng 2 của mặt trang", nhưng dòng 2 thực tế là quy tắc rút $j$. | `s03-01`, `s03-08`, `s03-09` | nhẹ (nhất quán) |
| L8 | **Cài đặt:** cả hai cải tiến chuyển điểm cài đặt sang ghi chú diễn giả. Vòng rút gọn cho phép điều này. "Mô hình: chỉ mục có thứ tự" ở `s03-06` là điểm cài đặt duy nhất còn trên mặt trang. Không phải lệch, chỉ ghi để xác nhận. | — | không |
| L9 | **Ứng dụng:** mạch 3 không lặp ứng dụng (UniformReservoir đã ở `s01-15`), đúng quy tắc. Nhưng `s03-08` cũng không nhắc lại *câu hỏi* mà hồ chứa phục vụ (xem L1). Nhắc câu hỏi thì không vi phạm quy tắc "ứng dụng nêu một lần". | `s03-08` | nối với L1 |

Các bước còn lại đúng trình tự: listing → chạy tay liền sau (`s03-03` → `s03-04`, `s03-10` → `s03-11`); hàm con có tên và được gọi lại (TRÍCH-KHÓA, SO-NGƯỠNG, HẠ-NGƯỠNG, NẠP-HỒ, RÚT-VỊ-TRÍ); fragment hiện theo lượt; bất biến/chứng minh đứng trước chi phí; bài tập cuối mạch.

---

## 3. Đề xuất theo trang

Mọi đề xuất dưới đây sửa ngay trên trang có sẵn, **không thêm trang**. Mạch giữ 15 trang, phần giảng giữ 72. Số đếm cần đo lại bằng `deck_lint.py`; mỗi chỗ có thể vượt trần đều kèm chỗ cắt.

### `s03-01`: cho thấy mọi tỷ lệ cố định đều vượt kho
- **Hình H6:** vẽ thêm đường thứ hai "kỳ vọng r/30" bằng nét khác. Hai đường cắt "kho G = 10⁸" tại hai chấm, nhãn "1/3 tháng" và "1 tháng". Khẳng định đổi thành: "Tỷ lệ nào cố định thì mẫu rồi cũng vượt kho." Hình khi đó trả lời luôn câu sinh viên sẽ hỏi: "sao không chọn $a$ nhỏ hơn?"
- **Mặt trang:** đặt khẳng định này dưới hình (sửa L7). Thêm dòng yêu cầu mới: "**Đầu ra:** mẫu trọn khóa, không quá $G$ bộ ở mọi lúc." Để giữ ≤ 30, bỏ dòng "Không biết trước số bộ của tháng để chọn $a$.", vì hình hai đường đã nói ý đó.

### `s03-02`: nói rõ "ngưỡng giảm dần là mẫu theo khóa tự lùi $a$"
- Dòng 2 đổi thành: "Giữ ngưỡng $\tau$, ban đầu $b-1$; nhận bộ khi $h(\kappa)\le\tau$, tức $a=\tau+1$."
- Khẳng định dưới hình đổi thành: "Bỏ trọn giá trị băm lớn nhất: $W$ vẫn là mẫu theo khóa, với $a=\tau+1$." Câu này cũng là bất biến của `s03-05` viết bằng lời, nên khi sang `s03-05` sinh viên đã hiểu ý.
- **H21:** thêm nhãn "nhảy qua ô trống" giữa vạch $\tau$ cũ và $c$, để thấy vì sao đặt $c-1$ chứ không phải $\tau-1$.
- Bù số đếm: rút "**Nhắc lại:** hạ $a$ chỉ bỏ khóa." thành "Hạ $a$ chỉ bỏ khóa (mạch 2)."

### `s03-03`: listing
- Chú thích dòng so ngưỡng: `▷ so ngưỡng: h(κ) ≤ τ`, để không ai phải nhớ quy ước $<a$ của SO-NGƯỠNG. Chữ trong `<pre>` không tính vào số đếm.

### `s03-04`: chạy tay (câu hỏi của mạch)
- **Câu hỏi (L6):** đổi thành "**Câu hỏi:** sau bộ thứ năm (Chi), $\tau$ bằng $6$, $4$ hay $3$?" Bỏ cụm "với $\tau=6$" để lượt 2 còn là điều cần đoán. Ba phương án vẫn giữ hai nhiễu tốt: 6 là "không đổi", 4 là "đặt $\tau\leftarrow c$".
- **H7:** mỗi lớp thêm một ô đếm cạnh nhãn "G = 3":
  - lớp 1: "|W| = 3";
  - lớp 2: "|W| = 4 > 3", rồi "còn 3";
  - lớp 3: tương tự lớp 2.

  Có ô đếm thì sinh viên thấy *vì sao* hạ ngưỡng, chứ không chỉ thấy *rằng* hạ ngưỡng.
- **H7, số nhãn:** ở trạng thái cuối, hình có khoảng 10 phần tử có nhãn (An, Chi, Bình, G = 3, ba vạch $\tau$, ba nhãn bước), vượt mức ≤ 7 của mục 5. Đề xuất bỏ nhãn "ghi vào mẫu" ở lớp 1, vì nhãn bước đã có trong listing. Gộp nhãn vạch với bước: "τ = 6: bỏ Bình", "τ = 3: bỏ Chi". Vạch $\tau=9$ của lớp 0 vẽ nét mảnh, để khi các lớp chồng lên, vạch mới đậm nhất.
- **Lời giải:** "$c=4$, nên $\tau=3$; bỏ Chi. Mẫu cuối: ba bộ của An, như mẫu theo khóa với $a=4$." Câu này nối với H5 của `s02-06`. Trang ở 25/30 nên còn chỗ.

### `s03-05`: tính đúng
- Thêm bước "*Khởi tạo:* $W=\varnothing$, chưa đọc bộ nào." lên đầu.
- Bước 2 viết kèm lý do: "*Hạ ngưỡng:* $c$ lớn nhất trong $W$, $W$ chứa mọi bộ đã đọc có băm $\le\tau$, nên khoảng $(c,\tau]$ trống."
- Gộp bước 3 vào bước 2 ("… nên bỏ $c$ và đặt $\tau\leftarrow c-1$ giữ bất biến") để giữ ≤ 50.
- Nếu còn chỗ, thêm dưới công thức một trục băm nhỏ dựng bằng chữ trong KaTeX (không tính số đếm): $\ \cdots\ c\ \underbrace{\ \ \ \ }_{\text{trống}}\ \tau$. Không dùng hình mới, vì thêm hình thì trần xuống 30.

### `s03-06`: chi phí khấu hao (sửa L3)
- Thay bảng ba hàng bằng bảng bốn hàng như ghi chú, thêm hàng "bỏ một bộ | $\le r$ | $O(1)$".
- Thêm dòng lý do khấu hao: "Mỗi bộ chèn một lần, bị bỏ nhiều nhất một lần; mỗi vòng hạ ngưỡng loại hẳn một giá trị băm."
- Thêm dòng ví dụ nối với `s03-04`: "Năm bộ: 5 lần chèn, 2 lần bỏ, 2 vòng hạ ngưỡng."
- Thêm "**Bộ nhớ:** $G+1$ bộ cùng chỉ mục."
- Thêm "Một lần hạ ngưỡng có thể bỏ nhiều bộ; cả dãy thì không." (xấu nhất của một lần so với tổng).
- Bù số đếm: ô "1 phép băm, 1 phép so" rút thành "$O(1)$"; định nghĩa khấu hao viết ngắn "tổng chi phí chia số bộ" ngay trong dòng kết.

### `s03-07`: giới hạn của ngưỡng giảm dần
- Bảng ba hàng mất phần kiểm được mà "Việc của sinh viên" yêu cầu. Khôi phục bảng bốn hàng của ghi chú, cột 1 "Thứ tự tăng của băm" (A, B, C hoặc A, C, B → An; B, A, C → Bình; B, C, A hoặc C, B, A → Bình, Chi; C, A, B → Chi), cột 2 "Mẫu cuối". Đếm trên bảng ra ngay: An 2/6, Bình 3/6, Chi 3/6.
- Dòng 1 sửa thành "… sáu thứ tự **của giá trị băm** đồng khả năng."
- Thêm dòng cơ chế: "An có $3=G$ bộ: còn khóa nào băm nhỏ hơn An là An bị bỏ."
- Thêm "**Kết luận:** trọn khóa, nhưng khóa không cùng xác suất." Đây là trang trả lời câu hỏi của mạch, nên kết luận phải có trên mặt trang.
- Nếu vượt 40 thì bỏ cột "Số bộ" và ghi số bộ vào dòng cơ chế.

### `s03-08`: mở bài toán con mới (sửa L1, L2, L9)
- **Dòng mở (bước chuyển):** "Ngưỡng giảm dần chọn theo khóa. Câu hỏi theo từng bộ (trung vị độ dài truy vấn, mạch 1) chọn theo vị trí."
- **Dòng bài toán:** chuyển Định nghĩa 08.15 từ `s03-09` sang đây, thay dòng 1 hiện tại, vì hai câu gần như trùng nhau.
- **H8:** thêm dải "bậc thang" cho phần tử `a` (vị trí 1). Đây là xác suất `a` *phải* còn trong hồ sau mỗi $r$: 1, 1, 2/3, 1/2, 2/5, 1/3, 2/7. Đặt nhãn "a đã vào hồ" ở $r=1$ và "phải giảm" ở đoạn đi xuống, cùng khẳng định "Phần tử đã giữ phải có lúc bị thay." Hình khi đó chở đúng mục đích của trang (hiện chưa có trên mặt trang) và sửa L7.
- **Bù số đếm:** dòng "Giữ độc lập … 0,31744" chuyển vào hình thành nhãn "giữ độc lập 2/5: tràn 0,32" (≤ 5 âm tiết mỗi nhãn, tách hai nhãn). Con số chính xác 0,31744 để ở ghi chú diễn giả.

### `s03-09`: ý tưởng hồ chứa
- Định nghĩa đã chuyển sang `s03-08`. Chỗ trống dùng cho dòng so sánh mà sinh viên cần để kể "khác ở đâu": "Như mẫu theo khóa: nhận khi $j\le s$. Khác: $j$ rút mới cho từng phần tử, và phần tử cũ có thể bị thay."
- Dòng 2 giữ quy tắc. Thêm khẳng định của H9 ngay dưới hình (sửa L7).

### `s03-10`: listing
- **Đầu ra** thêm cam kết chính: "$W$ có $\min(r,s)$ phần tử đã đọc, mỗi phần tử có mặt với xác suất $s/r$ khi $r\ge s$." Nếu thiếu thì listing chỉ hứa về cỡ.

### `s03-11`: chạy tay hồ chứa
- Thêm cột "Xác suất nhận" với giá trị —, —, 2/3, 2/4, 2/5. Cột này là cầu nối trực tiếp tới `s03-12` (phần tử mới $s/r$) và `s03-13` (số hạng $s/i$).
- Viền đậm ô bị thay giữ như kế hoạch. Thêm ở hàng 5 nhãn "c còn lại", để `s03-12` có thể chỉ lại.

### `s03-12`: ý tưởng chứng minh
- Thêm dòng phần tử mới: "*Phần tử mới:* nhận khi $j\le s$, xác suất $s/(r+1)$."
- Chú giải (2) đổi thành "(2) $j$ khác số ô của $x_i$", để trả lời luôn câu "vì sao $1/(r+1)$". Có thể đặt lại H9 thu nhỏ bên phải (trang khi đó thành trang có hình, trần 30). Nếu không muốn vậy, dòng "Trực quan." đổi thành: "**Trực quan.** $x_i$ nằm ở một ô; chỉ một trong $r+1$ giá trị của $j$ đẩy nó ra."
- Dòng thay số gắn với vết chạy: "c sau $r=4$: $\frac24$; z đến, c còn lại với $\frac45$: $\frac25$."
- Thêm một dòng cho Mệnh đề 08.18 (sửa L5): "Mạnh hơn: mọi tập $s$ vị trí có cùng xác suất $1/\binom rs$." Bù số đếm bằng cách bỏ "Quy nạp theo $r$;" và giữ "Cơ sở $r=s$: xác suất 1."

### `s03-13`: chi phí hồ chứa (sửa L4)
- Thêm bảng ba hàng như ghi chú: *nạp hồ* $s$; *rút vị trí* $r-s$; *thay ô* kỳ vọng $\sum s/i$, xấu nhất $r-s$.
- Thêm "**Bộ nhớ:** $s$ ô và bộ đếm $r$; mỗi phần tử $O(1)$."
- Giữ một dòng thay số và đổi sang vết chạy `s03-11`: "$s=2$, $r=5$: $2+\frac23+\frac24+\frac25\approx3{,}57$; vết chạy ghi 4 lần (a, x, c, z)." Cận tương ứng là $[3{,}39;\ 3{,}83]$, đã tính: $2(1+\ln2)\approx3{,}386$ và $2(1+\ln2{,}5)\approx3{,}833$. Dòng $s=100$, $r=10^6$ để làm "**Ví dụ.**" ngắn: "khoảng 0,1% phần tử được ghi".
- Hai cận $\ln$ rút còn một ý trực quan: "khoảng $s\ln(r/s)$ lần thay". Chứng minh bằng tích phân đã ở ghi chú diễn giả.
- Thêm một dòng vì sao số lần ghi đáng đếm: ghi vào $W$ là thao tác đắt khi hồ nằm trên bộ nhớ ngoài hay khi phần tử là bản ghi lớn. Ghi chú không nói điều này, nên tác giả cần xác nhận trước khi đưa lên trang. Nếu không xác nhận được thì bỏ.

### `s03-14`: bài tập
- "**Lời giải:** theo Mệnh đề 08.18, mọi tập 100 vị trí đồng khả năng."
- Thêm chú giải dưới công thức, kiểu `formula-legend`: "tử trên: tránh cả 10 vị trí của An · tử dưới: chứa cả 10."
- Dòng kết đổi thành "Hồ cùng xác suất nhưng không trọn khóa." để khép đối xứng với kết luận của `s03-07`. Nếu vượt 40 thì bỏ "(một hộp, hai đoạn)", vốn chỉ là chỉ dẫn dựng, không tính vào số đếm, nên phải bù bằng cách rút câu hỏi: "$1\,000$ bộ, An 10, $s=100$".

---

## 4. Tóm tắt ưu tiên

1. **Bước chuyển sang hồ chứa (`s03-07` → `s03-08`):** nêu câu hỏi theo từng bộ, đưa định nghĩa lên trước, thêm H8 dạng bậc thang. Chưa sửa chỗ này thì sinh viên không kể được ý đồ nửa sau của mạch.
2. **Cụm "$W$ là mẫu theo khóa với $a=\tau+1$"** ở `s03-02`, `s03-04`: nối mạch 2 với cải tiến 1 và làm bất biến `s03-05` dễ hiểu.
3. **Lý lẽ trên mặt trang cho ba con số khó:** khấu hao (`s03-06`), 1/3 và 1/2 (`s03-07`), $1/(r+1)$ (`s03-12`).
4. **Đánh giá đủ** thời gian, bộ nhớ, tốt nhất/xấu nhất ở `s03-06`, `s03-13`, kèm dòng thay số lấy từ chính vết chạy.
5. **Sửa nhất quán:** khẳng định của H6, H8, H9 phải có trên mặt trang; H7 vượt số nhãn; câu hỏi `s03-04` lộ đáp án.

---

## 5. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong bốn tệp: storyboard mạch 3, nhận xét trước, phần chung và §3 của ghi chú. Báo cáo ở dưới. Mã `s03-xx` là viết tắt của `lec08-s03-xx`. Tôi không ghi tệp nào.

---

# Rà soát lần 3: storyboard mạch 3 (Bài 08), Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và các hình dự kiến H6, H21, H7, H8, H9.)*

### 1.1. Ý đồ của mạch

Ở mạch trước, mẫu theo khóa giữ một tỷ lệ cố định nên mẫu cứ lớn dần theo dòng. Tỷ lệ 1/10 cho $3\cdot10^8$ bộ mỗi tháng, trong khi kho chỉ chứa $G=10^8$ bộ. Hình H6 cho thấy tỷ lệ 1/30 cũng chạm kho sau một tháng, nên tỷ lệ cố định nào rồi cũng vượt kho (`s03-01`).

Mạch này đi tìm mẫu có cỡ cố định, qua hai nửa:
- **Nửa đầu, ngưỡng giảm dần.** Ngưỡng tự hạ dần, nên mẫu luôn trọn khóa và không bao giờ quá $G$ bộ. Cái giá phải trả: khóa nhiều bộ dễ bị bỏ hơn (`s03-07`).
- **Nửa sau, hồ chứa.** Câu hỏi đổi sang loại lấy từng bộ làm đơn vị, như trung vị độ dài truy vấn. Hồ chứa giữ đúng $s$ phần tử, mỗi phần tử có cùng xác suất $s/r$. Cái giá phải trả: hồ không trọn khóa (`s03-14`).

Những chỗ còn hở:
- **Kết luận chung của mạch chỉ rút ra được một phần (`s03-07`, `s03-14`, `s03-00`).** Hai nửa câu trả lời nằm ở hai trang, nhưng không trang nào ghép thành "không cách nào của mạch được cả hai". `s03-07` cũng không nói thẳng "trọn khóa, khác xác suất", dù bảng mạch ghi rằng trang này trả lời đúng câu đó.
- **"Cùng xác suất" mang hai đơn vị (`s03-07`, `s03-14`).** Ở `s03-07`, "khác xác suất" nói về từng *khóa*. Ở `s03-00` và `s03-14`, "cùng xác suất" nói về từng *bộ*. Dòng "đơn vị là bộ, không là khóa" ở `s03-08` gỡ được phần lớn chỗ này. Nhưng dòng kết "Hồ cùng xác suất, không trọn khóa." ở `s03-14` không ghi đơn vị, nên sinh viên dễ hiểu là hồ chứa đã sửa được chỗ "khác xác suất" của `s03-07`, rồi lại thấy nó mất trọn khóa.

### 1.2. Từng phương pháp

**(a) Tỷ lệ cố định, phần giới hạn (`s03-01`).** Sinh viên kể lại được nhờ hai đường trên H6, hai giao điểm và câu khẳng định dưới hình.

**(b) Ngưỡng giảm dần (`s03-02` đến `s03-07`).**
- *Ý tưởng trong một câu:* giữ một ngưỡng chỉ được hạ. Khi mẫu vượt ngân sách thì bỏ trọn nhóm bộ có giá trị băm lớn nhất, rồi đặt ngưỡng ngay dưới giá trị đó.
- *Từng bước:*
  - bộ đến thì băm khóa, giá trị băm không vượt ngưỡng thì ghi vào mẫu;
  - nếu mẫu quá $G$ bộ thì tìm giá trị băm lớn nhất đang có, bỏ hết các bộ mang giá trị ấy, hạ ngưỡng xuống ngay dưới nó, rồi lặp lại tới khi vừa ngân sách;
  - trên H7: bộ thứ tư làm mẫu thành 4 bộ, Bình bị bỏ, vạch nhảy từ 9 về 6 và qua hai ô trống (H21); bộ thứ năm là Chi, Chi vào rồi bị bỏ ngay, vạch về 3; cột đếm "3; 4 → 3; 4 → 3" khớp với hình.
- *Vì sao giải được vấn đề:* điều kiện giữ chỉ phụ thuộc khóa nên mẫu trọn khóa, và vòng lặp không cho mẫu quá $G$ bộ. Bỏ giá trị *lớn nhất* thì phần còn lại vẫn là "mọi bộ có băm $\le\tau$", tức vẫn là một mẫu theo khóa với $a=\tau+1$ (`s03-02`). Nay sinh viên kể được lý do này.
- *Khác mẫu theo khóa ở đâu:* ngưỡng tự hạ thay cho $a$ cố định.
- Chỗ **không rút ra được từ trang chiếu**:
  - `s03-06`: **vì sao chi phí phải tính theo khấu hao.** Trang không nói một lần hạ ngưỡng có thể bỏ nhiều bộ, nên sinh viên không thấy bước nào đắt. Trang cũng không nói mỗi vòng HẠ-NGƯỠNG bỏ ít nhất một bộ, nên số vòng bị chặn bởi số lần bỏ. Thiếu hai ý này, sinh viên không tự cộng ra được $O(\log G)$.
  - `s03-07`: **quy luật của mẫu cuối chỉ rút ra được một phần.** Câu "An có $G$ bộ: còn khi $A$ nhỏ nhất" là một gợi ý. Quy luật chung thì không có trên trang: mẫu cuối gồm các khóa có băm nhỏ nhất, thêm dần theo băm tăng cho tới khi vượt $G$. Muốn đoán mẫu cuối cho một thứ tự băm mới, sinh viên phải chạy lại thuật toán.

**(c) Hồ chứa (`s03-08` đến `s03-14`).**
- *Ý tưởng trong một câu:* mỗi phần tử mới rút một số $j$ đều. Nếu $j$ rơi vào $s$ ô đầu thì phần tử mới thay ô $j$, nếu không thì bị bỏ.
- *Từng bước:* $s$ phần tử đầu được nạp thẳng vào hồ. Từ phần tử thứ $s+1$, mỗi phần tử rút $j$ trong khoảng từ 1 tới $r$: $j\le s$ thì thay ô $j$, ngược lại thì bỏ. Hình H9, listing và bảng vết `s03-11` đủ để kể lại.
- *Vì sao giải được vấn đề:*
  - trên bậc thang H8, phần tử `a` chắc chắn ở trong hồ khi $r=2$, nhưng ở $r=3$ chỉ được có mặt với xác suất 2/3; nhãn "phải tụt: 1/3" cho thấy phần tử đã giữ buộc phải có lúc bị đẩy ra;
  - theo H9, mỗi phần tử mới được nhận với xác suất 2/5, còn mỗi ô bị thay với xác suất 1/5.
- *Khác phương pháp trước ở đâu:* $j$ được rút mới, không băm từ khóa, và mỗi lần chỉ thay một ô (`s03-09`). Nay sinh viên kể được điểm này.
- Chỗ **rút ra được một phần** (`s03-08`):
  - Nhãn "độ dài truy vấn" đặt dưới một dải chữ `a x c y z k c`. Sinh viên sẽ hỏi "`a` là độ dài truy vấn à?".
  - Hai nhãn "giữ độc lập 2/5" và "tràn: 0,32" chưa có vị trí trong đặc tả. Có thể chúng sẽ lẫn vào bậc thang, và sinh viên không nhận ra đây là lý lẽ thứ hai: giữ mỗi phần tử với một xác suất cố định thì hồ có thể tràn.

### 1.3. Từng công thức chính

1. **$3\cdot10^8$ so với $G=10^8$ (`s03-01`).** Số bộ kỳ vọng mỗi tháng so với sức chứa của kho. Kể lại được.
2. **Bất biến $W=\{x_i:\ i\le r,\ h(\kappa(x_i))\le\tau\}$, $\lvert W\rvert\le G$ (`s03-05`).**
   - $i\le r$ là các bộ đã đọc, $h\le\tau$ là điều kiện băm dưới ngưỡng, $\lvert W\rvert\le G$ là ngân sách.
   - Bước 2 có lý do "khoảng $(c,\tau]$ trống", bước 4 nói vì sao mẫu trọn khóa. Kể lại được.
3. **Khấu hao $O(\log G)$ (`s03-06`).**
   - Kể lại được định nghĩa: tổng chi phí chia cho số bộ.
   - Bảng chỉ cho chi phí *mỗi lần*, không cho *số lần*. Hàng "vòng HẠ-NGƯỠNG" không có cận cho số vòng, nên sinh viên không cộng được tổng. **Không rút ra được từ trang chiếu.**
4. **An 2/6; Bình, Chi 3/6 (`s03-07`).** Đếm được trên bảng bốn hàng, và câu kết luận có nêu điều kiện. Quy luật chung thì thiếu (xem 1.2b).
5. **"Tràn: 0,32" (`s03-08`).** Hiểu được nghĩa: giữ độc lập với xác suất 2/5 thì có khoảng 32% khả năng hồ phải chứa quá hai phần tử. Cách tính không có trên trang, chấp nhận được vì đây là số minh họa.
6. **$\Pr[x_i\in W_{r+1}]=\frac sr\cdot\bigl(1-\frac1{r+1}\bigr)$ (`s03-12`).**
   - (1) là xác suất có mặt sau $r$ phần tử, (2) là xác suất $j$ khác ô của $x_i$. Dòng thay số $\frac24\cdot\frac45=\frac25$ giúp kiểm lại.
   - **Vì sao được nhân hai xác suất:** chỉ rút ra được một phần. Giả thiết độc lập có trên `s03-10`, nhưng `s03-12` không nhắc tới nó. Dòng "Trực quan." nay lặp lại nguyên ý của chú giải (2).
7. **$s+\sum_{i=s+1}^r s/i$ và hai cận (`s03-13`).**
   - (1) là các lần nạp hồ. (2) là các lần thay ô: phần tử thứ $i$ được ghi với xác suất $s/i$.
   - Dòng $s=2$, $r=5$ cộng đúng các số $2/3, 2/4, 2/5$ của cột $s/r$ ở `s03-11`, nên nối được với vết chạy. Dòng "$\approx0{,}1\%\cdot r$" cho thấy hồ hầu như không ghi.
   - Chưa có trên trang: trường hợp xấu nhất ($r$ lần ghi), và ý rằng số lần ghi chỉ tăng theo $\ln r$.
8. **$\binom{1000-10}{100}\big/\binom{1000}{100}$ và $\binom{1000-10}{100-10}\big/\binom{1000}{100}$ (`s03-14`).**
   - Viết "$-10$" giúp đoán được ý: bỏ 10 vị trí của An để tránh An, hoặc lấy đủ 10 vị trí của An rồi chọn thêm 90.
   - Chữ "mọi tập như nhau" chưa nói *như nhau về cái gì*.
   - **Lời giải câu (a), $\mathbb E[U]=1$, không có trên mặt trang: không rút ra được từ trang chiếu.**

---

## 2. Đề xuất lần trước: đã thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s03-00` | Móc câu hỏi "Có cách nào được cả hai?" | Chưa làm | Đây là chỗ không tốn số đếm. |
| `s03-01` | Nhãn H6 "tỷ lệ 1/10", "tỷ lệ 1/30" | Làm ở mục 5, chưa đồng bộ | Hàng H6 ở mục 5 đã sửa, nhưng trường "Hình" của `s03-01` vẫn ghi "kỳ vọng r/30". |
| `s03-02` | Khẳng định "$W$ vẫn là mẫu theo khóa, $a=\tau+1$"; rút dòng 2 | **Làm tốt** | Lý do "vì sao lớn nhất" nay đúng. Cột "Khẳng định" của H21 ở mục 5 vẫn ghi câu cũ "mẫu vẫn trọn khóa". |
| mục 3 chung | Bỏ "Nhắc lại:" | **Làm** | |
| `s03-04` | Cột đếm không đè nhau; ≤ 7 nhãn; bỏ r1…r5 | **Làm tốt** | Hết mâu thuẫn "4 > 3". Đặc tả hình (ở trang và ở mục 5) vẫn chồng ba đời sửa (gốc, vòng 1, vòng 2), dễ khiến người vẽ dựng nhầm. |
| `s03-04` | Câu hỏi 6/4/3; lời giải "mẫu theo khóa $a=4$" | **Làm tốt** | Bảng mạch vẫn giữ câu hỏi cũ ("đến với $\tau=6$"). |
| `s03-06` | Định nghĩa khấu hao | **Làm** | |
| `s03-06` | Bộ nhớ $G+1$ | Làm một phần | Nằm trong dòng "Mô hình:" nhưng không gọi là bộ nhớ. |
| `s03-06` | Hàng "bỏ một bộ $O(1)$" | Chưa làm | Thiếu hàng này thì không cộng ra được tổng khấu hao. |
| `s03-07` | Cơ chế trong kết luận | Làm một phần | "An có $G$ bộ: còn khi $A$ nhỏ nhất" là gợi ý tốt. Thiếu "Trọn khóa, khác xác suất." |
| `s03-07` | Sửa trường Quyết định "ba hàng" | Chưa làm | Bảng có bốn hàng. |
| `s03-08` | Dòng chuyển sang câu hỏi theo từng bộ | **Làm khá** | "Đơn vị là bộ, không là khóa" gọn và đúng ý. |
| `s03-08` | Đặc tả H8: bảy bậc, nhãn "phải tụt: 1/3", bỏ nhãn cũ | **Làm tốt** | Nhãn "độ dài truy vấn" đặt sai chỗ (dưới dải chữ cái). Hai nhãn tràn chưa có vị trí. |
| `s03-09` | So với ngưỡng giảm dần; sửa H9 ở mục 5 | **Làm tốt** | |
| `s03-10` | Giả thiết độc lập | **Làm tốt** | |
| `s03-12` | Chú giải (2) "$j\ne$ ô của $x_i$" | **Làm** | Hệ quả: dòng "Trực quan." nay trùng ý với chú giải. |
| `s03-13` | $O(1)$ mỗi phần tử, $s$ ô nhớ; "$\approx0{,}1\%\cdot r$" | **Làm tốt** | |
| `s03-13` | Xấu nhất $r$ lần ghi; bộ đếm $r$ | Chưa làm | Trang còn chỗ (30/40). |
| `s03-14` | Tử số dạng $1000-10$ | **Làm tốt** | |
| `s03-14` | Dòng kết "Hồ cùng xác suất, không trọn khóa." | **Làm** | Thiếu đơn vị "mỗi bộ" (1.1). |
| `s03-14` | Dòng dẫn "cùng xác suất" | Làm một phần | Đã viết thành "mọi tập như nhau", vẫn mơ hồ. |
| `s03-14` | Số đếm ≤ 40 | **Chưa đạt** | Số đếm ghi 45. Trang "Bài tập" có "Lời giải:" thì trần là 40 (mục 2 phần chung), và mục 6 không ghi ngoại lệ. |
| cả mạch | Câu kết chung | Chưa làm | |

**Tóm lại:** các chỗ ưu tiên 1 của lần trước đã được sửa đúng hướng: lý do "vì sao lớn nhất" ở `s03-02`, cột đếm H7, bước chuyển ở `s03-08`, giả thiết độc lập, cách viết tử số. Phần còn thiếu dồn vào ba chỗ:
- **`s03-06`:** chưa có số lần của từng bước, nên lý lẽ khấu hao chưa khép.
- **Câu kết của mạch:** `s03-00`, `s03-07`, `s03-14`.
- **Đồng bộ và số đếm:** `s03-14` vượt trần; các mục đồng bộ liệt kê ở hàng T12 mục 3.

---

## 3. Đối chiếu trình tự NT-DSFA-14

Cải tiến 1 đi theo thứ tự: giới hạn (`s03-01`) → ý tưởng → mã giả → chạy tay → bất biến → chi phí → giới hạn (`s03-07`). Hồ chứa đi theo thứ tự: bài toán con, ví dụ và tính chất (`s03-08`) → ý tưởng → mã giả → chạy tay → chứng minh → chi phí → bài tập.

Những chỗ đã đúng trình tự:
- mã giả có hàm con đặt tên và dùng lại TRÍCH-KHÓA, SO-NGƯỠNG;
- chạy tay đứng ngay sau mã giả, hiện dần theo lượt bấm;
- không có mã Python trên mặt trang;
- ứng dụng (`UniformReservoir`) không lặp lại.

Những chỗ còn lệch:

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| T1 | Dòng mở của storyboard gọi hồ chứa là "cải tiến của mẫu theo khóa". Nó thực ra giải một câu hỏi khác và mất trọn khóa. Mặt trang `s03-08` đã đánh dấu đúng, chỉ dòng mở và cột "Mạch / bước" cần đổi thành "bài toán con: câu hỏi theo từng bộ". | dòng mở, `s03-08` | nhẹ |
| T2 | Bài toán, ví dụ và tính chất của bài toán con dồn vào một trang và một hình 7 nhãn. Chấp nhận được với vòng rút gọn, nhưng hình phải tách rõ hai lý lẽ (xem 4). | `s03-08` | nhẹ |
| T3 | **Đánh giá ngưỡng giảm dần thiếu số lần mỗi bước**, cận số vòng hạ ngưỡng và tương phản "một lần hạ đắt, cả dòng rẻ". Tốt nhất ($O(1)$ khi bộ bị loại ở *so ngưỡng*) chỉ ẩn trong bảng. | `s03-06` | vừa |
| T4 | Đánh giá hồ chứa thiếu trường hợp xấu nhất ($r$ lần ghi) và bộ đếm $r$ trong bộ nhớ. | `s03-13` | nhẹ |
| T5 | Chứng minh dùng phép nhân mà không nhắc giả thiết độc lập tại chỗ. | `s03-12` | nhẹ |
| T6 | Tính chất Mệnh đề 08.18 chỉ được nêu bằng "mọi tập như nhau". | `s03-14` | nhẹ |
| T7 | **Bài tập cuối mạch thiếu lời giải câu (a) trên mặt trang**, trong khi mục 0 điểm 9 yêu cầu mỗi bài có "Lời giải:". | `s03-14` | vừa |
| T8 | **Câu hỏi của mạch chưa được trả lời gọn trên mặt trang:** `s03-07` thiếu "trọn khóa, khác xác suất", không trang nào ghép hai nửa. | `s03-07`, `s03-14`, `s03-00` | vừa |
| T9 | Cài đặt của hai cải tiến chỉ ở ghi chú diễn giả, theo quyết định ở phần chung. Điểm cài đặt ảnh hưởng tới chi phí (chỉ mục có thứ tự) đã lên `s03-06`. | — | không |
| T10 | **Số đếm `s03-14` 45 > 40**, không có ngoại lệ ghi trong trang. | `s03-14` | vừa |
| T11 | Bài tập cuối mạch chỉ luyện hồ chứa. Ngưỡng giảm dần có bài 08.5 ở bài tập về nhà. | `s03-14` | không |
| T12 | Đồng bộ: câu hỏi mạch 3 ở bảng mạch; trường Quyết định `s03-07` ("ba hàng"); cột "Khẳng định" của H21; trường "Hình" `s03-01` ("kỳ vọng r/30"); đặc tả H7 còn lịch sử sửa; nhãn H7 ở mục 5 ghi "\|W\| ≤ G = 3", ở trang ghi "G = 3". | phần chung, `s03-01`, `s03-04`, `s03-07` | nhẹ |

---

## 4. Đề xuất theo trang

Không đề xuất thêm trang: mạch giữ 15 trang, phần giảng giữ 72. Số đếm dưới đây là ước lượng, cần đo lại bằng `deck_lint.py`.

### `s03-00`: móc cho câu kết
- Thêm vào cuối lead (trang tiêu đề mạch, không tính số đếm): "Có cách nào vừa trọn khóa, vừa cùng xác suất?" Sửa vế sau của lead thành "hồ chứa giữ $s$ bộ, mỗi bộ cùng xác suất" để cố định đơn vị ngay từ đầu.

### `s03-01`
- Sửa trường "Hình" cho khớp mục 5: "tỷ lệ 1/30".

### `s03-02` (tùy chọn)
- "Giữ ngưỡng $\tau$, ban đầu $b-1$ (nhận mọi bộ); …" (+3, khoảng 27/30). Sinh viên khỏi phải nhớ lại $b$ là số thùng.
- Sửa cột "Khẳng định" của H21 ở mục 5 theo câu mới.

### `s03-04`: viết lại đặc tả H7 chỉ theo trạng thái cuối
Thay đoạn "vòng 1 …; vòng 2 …" bằng một đặc tả duy nhất:
- **Lớp 0:** trục thùng 0…9; tên An, Chi, Bình trên thùng 0, 4, 7; vạch "τ = 9" nét mảnh ở mép phải thùng 9; đầu cột đếm bên phải: "G = 3".
- **Lớp 1:** hai bộ An trên thùng 0, một bộ Bình trên thùng 7; cột đếm thêm dòng "3".
- **Lớp 2:** bộ An thứ ba; bộ Bình chuyển nét đứt; vạch "τ = 6: bỏ Bình" (`term-a`, đậm) ở mép phải thùng 6; cột đếm "4 → 3".
- **Lớp 3:** bộ Chi trên thùng 4, nét đứt; vạch "τ = 3: bỏ Chi"; cột đếm "4 → 3".
- **Khung cuối có 7 nhãn:** An, Bình, Chi, "τ = 9", "G = 3", "τ = 6: bỏ Bình", "τ = 3: bỏ Chi".

Đặt vạch ở *mép phải* thùng $\tau$ để hình nói đúng điều kiện "nhận khi $h\le\tau$". Sửa luôn bảng mạch: "$r=5$, Chi ($h=4$): $\tau$ bằng 6, 4 hay 3 (`s03-04` ▶) / lượt 3–4".

### `s03-06`: cho sinh viên tự cộng ra khấu hao (≈ 40/40)
- "**Mô hình:** chỉ mục theo băm; nhớ $G+1$ bộ."
- Bảng `Bước | Số lần | Năm bộ | Chi phí`:

  | Bước | Số lần | Năm bộ | Chi phí |
  |---|---|---|---|
  | *so ngưỡng* | $r$ | 5 | $O(1)$ |
  | *ghi vào mẫu* | $\le r$ | 5 | $O(\log G)$ |
  | vòng HẠ-NGƯỠNG | $\le$ lần bỏ | 2 | $O(\log G)$ |
  | bỏ một bộ | $\le r$ | 2 | $O(1)$ |

  Cột "Năm bộ" lấy từ vết chạy `s03-04`. Số trong ô bảng không tính số đếm, nên cột này gần như không tốn chữ, mà nối thẳng ví dụ với phép đếm.
- "**Khấu hao** (amortized cost): tổng chi phí chia $r$: $O(\log G)$ mỗi bộ."
- Câu "một lần hạ có thể bỏ nhiều bộ" nên lên mặt trang, vì đây là lý do phải dùng khấu hao. Nếu vượt 40, bỏ cột "Năm bộ" chứ không bỏ cột "Số lần", vì cột "Số lần" là thứ làm lý lẽ khép lại.

### `s03-07`: quy luật của mẫu cuối và nửa câu trả lời (≈ 40/40)
- "**Kết luận:** An $2/6$; Bình, Chi $3/6$: trọn khóa, khác xác suất."
- "**Trực quan.** Thêm khóa theo băm tăng dần tới khi vượt $G$."

  Từ quy luật này cùng "An có 3 bộ", sinh viên tự suy ra An chỉ còn khi đứng đầu. Câu "An có $G$ bộ…" cũ chuyển sang ghi chú diễn giả.
- In đậm hàng $A<C<B$ và thêm "(năm bộ)" vào ô của hàng đó. Đây đúng là trường hợp của vết chạy `s03-04`, nên ví dụ nối thẳng với bảng xác suất.
- Tiêu đề cột "Thứ tự băm (khác nhau, đều)". Sửa trường Quyết định thành "bốn hàng".

### `s03-08`: tách hai lý lẽ trên H8
- Đổi nhãn "độ dài truy vấn" dưới dải chữ thành "mỗi ô: một bộ". Ý "độ dài truy vấn" đã có ở dòng chữ trên mặt trang.
- Ghi rõ bố cục:
  - bậc thang ở nửa trái, giá trị các bậc đọc trên vạch chia trục dọc (1, 2/3, 1/2, 2/5, 1/3, 2/7), không gắn nhãn từng bậc;
  - nhãn "phải tụt: 1/3" ở bậc $2\to3$, nhãn "r = 5: 2/5", "r = 7: 2/7" trên hai bậc đó;
  - nửa phải là hồ hai ô "s = 2 ô"; dưới hồ một hàng năm ô ($r=5$) có ba ô tô, mũi tên tràn ra ngoài hồ, nhãn "giữ độc lập 2/5" và "tràn: 0,32".

  Như vậy sinh viên thấy hai lý do riêng: xác suất cần đạt phải giảm dần, và giữ với xác suất cố định thì hồ tràn. Hình vẫn có 7 nhãn.

### `s03-11` (tùy chọn)
- Tiêu đề cột "$s/r$" đổi thành "nhận" hoặc "$s/r$ (nhận)", để không lẫn với xác suất có mặt.

### `s03-12`: dòng "Trực quan." mang giả thiết độc lập (≈ 50/50)
- Thay bằng "**Trực quan.** $j$ không nhìn hồ: mỗi ô bị trúng $1/(r+1)$." Chú giải (2) đã nói cơ chế; dòng mới nói căn cứ của phép nhân và trả lời câu "vì sao $1/(r+1)$ chứ không $s/(r+1)$". Số đếm giữ nguyên.

### `s03-13`: đủ đánh giá (≈ 40/40)
- "**Mô hình:** đếm lần ghi; $O(1)$ mỗi phần tử; $s$ ô và bộ đếm $r$."
- Thêm "Xấu nhất: mọi $j\le s$, $r$ lần ghi."

### `s03-14`: về trần 40, đủ lời giải, câu kết có đơn vị
- Câu hỏi: "$r=1000$, An 10 bộ, $s=100$; $U$: bộ của An trong hồ." "(a) $\mathbb E[U]$; (b) $\Pr[U=0]$, $\Pr[U=10]$."
- Thêm dòng đầu vào khối `aligned` (công thức hiển thị, không tính số đếm): $\mathbb E[U]=10\cdot\tfrac{100}{1000}=1$. Có dòng này, sinh viên thấy tương phản: trung bình 1 bộ, nhưng đủ 10 bộ gần như không bao giờ xảy ra.
- Dòng dẫn: "**Lời giải** (Mệnh đề 08.18): mọi tập 100 vị trí cùng xác suất:"
- Dòng kết: "Mỗi bộ cùng xác suất; An không trọn khóa."
- Ước lượng khoảng 39–40. Nếu vẫn vượt, chuyển "(Mệnh đề 08.18)" vào ghi chú diễn giả.

---

## 5. Thứ tự ưu tiên

1. **`s03-14`:** về trần 40, thêm lời giải (a), sửa "mọi tập như nhau" và dòng kết có đơn vị.
2. **`s03-06`:** cột "Số lần" (cùng cột "Năm bộ" nếu còn chỗ), câu "một lần hạ có thể bỏ nhiều bộ".
3. **Câu trả lời của mạch:** `s03-07` (kết luận "trọn khóa, khác xác suất" và dòng "Trực quan." nêu quy luật), móc ở `s03-00`.
4. **Hình:** H8 (nhãn "mỗi ô: một bộ", bố cục hai lý lẽ); đặc tả H7 viết lại theo trạng thái cuối.
5. **`s03-12`, `s03-13`:** dòng "Trực quan." mang giả thiết độc lập; trường hợp xấu nhất.
6. **Đồng bộ:** bảng mạch, H21, `s03-01`, trường Quyết định `s03-07`, dòng mở của storyboard (T1).

---

## 6. Chấm điểm

Bản này tiến rõ so với lần trước: lý do "vì sao bỏ lớn nhất" đã đúng, H7 hết mâu thuẫn, bước chuyển sang hồ chứa có đơn vị, giả thiết độc lập đã có, công thức `s03-14` tự đọc được. Mục Kể lại vẫn còn chỗ "không rút ra được" ở `s03-06` (khấu hao), `s03-14` (lời giải (a)) và ở câu kết chung, cùng chỗ chỉ rút ra được một phần ở `s03-07` và `s03-08`. Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9. Ý 3 còn hở ở `s03-06` và `s03-14`, nên "Liên kết ví dụ–toán" cũng chưa được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

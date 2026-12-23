# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `701f9c4` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Đã đọc xong storyboard mạch 3, nhận xét lần trước, phần chung và §3 của ghi chú. Báo cáo ở dưới. Mã `s03-xx` là viết tắt của `lec08-s03-xx`.

---

# Rà soát lần 2: storyboard mạch 3 (Bài 08), Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến H6, H21, H7, H8, H9.)*

### 1.1. Ý đồ của mạch

Ở mạch 2, mẫu theo khóa giữ một tỷ lệ cố định nên mẫu cứ lớn theo dòng. Tỷ lệ 1/10 cho $3\cdot10^8$ bộ mỗi tháng, trong khi kho chỉ chứa $10^8$. Trên H6, đường tỷ lệ 1/30 cũng chạm kho sau một tháng, nên tỷ lệ cố định nào rồi cũng vượt kho (`s03-01`). Nửa đầu mạch thay tỷ lệ cố định bằng một ngưỡng tự hạ, để mẫu không bao giờ quá $G$ bộ mà vẫn trọn khóa. Cái giá phải trả là khóa nhiều bộ dễ bị bỏ hơn (`s03-07`). Nửa sau làm một mẫu có đúng $s$ phần tử, mỗi phần tử cùng xác suất $s/r$: đó là hồ chứa. Bài tập cuối cho thấy hồ chứa không giữ trọn khóa (`s03-14`).

- **Không rút ra được trọn vẹn từ trang chiếu (`s03-08`): hồ chứa trả lời một câu hỏi khác, hay sửa giới hạn của `s03-07`.** Dòng "Trung vị độ dài: chọn theo vị trí, không theo khóa." mới gợi ý. Sinh viên không biết "độ dài" là độ dài của cái gì, và không thấy được rằng đây là câu hỏi theo từng bộ. Đọc liền sau "trọn khóa, khác xác suất" ở `s03-07`, sinh viên dễ hiểu hồ chứa là cách sửa chỗ "khác xác suất". Đến `s03-14` thì cách hiểu đó bị lật.
- **Không rút ra được từ trang chiếu (cả mạch): kết luận chung.** Câu "dưới ngân sách cố định, không cách nào của mạch vừa trọn khóa vừa cùng xác suất" có ở bảng mạch và ở câu cuối §3 của ghi chú, nhưng không trang nào nói ra.

### 1.2. Từng phương pháp

**(a) Mẫu theo khóa với tỷ lệ cố định, phần giới hạn (`s03-01`).** Sinh viên kể lại được. Hai đường 1/10 và 1/30 cắt đường kho ở "1/3 tháng" và "1 tháng", khẳng định nằm ngay dưới hình. Câu hỏi "sao không chọn $a$ nhỏ hơn" đã có hình trả lời.

**(b) Ngưỡng giảm dần (`s03-02` đến `s03-07`).**
- *Ý tưởng trong một câu:* giữ một ngưỡng $\tau$ chỉ được hạ. Mỗi khi mẫu vượt $G$ bộ thì bỏ trọn nhóm bộ có giá trị băm lớn nhất và đặt ngưỡng ngay dưới giá trị đó.
- *Từng bước:* bộ đến thì băm khóa. Giá trị băm không vượt $\tau$ thì ghi vào mẫu. Nếu mẫu quá $G$ bộ thì tìm giá trị băm lớn nhất $c$ đang có, bỏ hết các bộ mang $c$, đặt $\tau=c-1$, rồi lặp lại tới khi vừa ngân sách. Trên H7: ở bộ thứ tư mẫu có 4 bộ, quá 3, nên bỏ Bình và vạch về 6, nhảy qua các ô trống 9 và 8 (H21). Ở bộ thứ năm Chi vào, mẫu lại quá 3, Chi bị bỏ và vạch về 3.
- *Vì sao giải được vấn đề:* bỏ theo giá trị băm là bỏ cả khóa, nên mẫu vẫn trọn khóa, và mẫu không bao giờ quá $G$.
- *Khác mẫu theo khóa ở đâu:* ngưỡng tự hạ thay cho $a$ cố định, với $a=\tau+1$ (`s03-02`).
- Những chỗ **không rút ra được từ trang chiếu**:
  - `s03-02`: **vì sao phải bỏ giá trị *lớn nhất***. Khẳng định "Bỏ trọn giá trị băm lớn nhất: mẫu vẫn trọn khóa." gắn chữ "lớn nhất" với "trọn khóa". Thật ra bỏ *bất kỳ* giá trị băm nào cũng giữ trọn khóa. Chọn giá trị lớn nhất là để $W$ vẫn có dạng "mọi bộ có băm $\le\tau$", tức vẫn là một mẫu theo khóa với $a=\tau+1$. Đọc trang này, sinh viên rút ra một lý do sai.
  - `s03-04`: ở trạng thái cuối, ô đếm ghi "$\lvert W\rvert = 4 > 3$" trong khi hình chỉ còn ba bộ của An. Hai thông tin trên cùng trang chọi nhau.
  - `s03-06`: "chi phí khấu hao" nghĩa là gì. Trang chỉ có nhãn tiếng Anh, không có định nghĩa.
  - `s03-07`: **cơ chế**. Đếm trên bảng thì ra 2/6 và 3/6, nhưng trang không cho biết *vì sao*: An có $3=G$ bộ nên chỉ còn trong mẫu khi băm của An nhỏ nhất, còn Bình hay Chi có mặt khi băm của mình nhỏ hơn băm của An.

**(c) Lấy mẫu hồ chứa (`s03-08` đến `s03-14`).**
- *Ý tưởng trong một câu:* mỗi phần tử mới rút một số $j$ đều từ 1 tới $r$. Nếu $j\le s$, phần tử mới thay ô $j$, nếu không thì bị bỏ.
- *Từng bước:* $s$ phần tử đầu được nạp thẳng vào hồ. Từ phần tử thứ $s+1$, mỗi phần tử rút $j$: rơi vào $s$ ô đầu thì được nhận và đẩy phần tử ở ô $j$ ra, rơi ngoài thì bị bỏ. H9 và bảng vết `s03-11` (có cột $s/r$) đủ để kể lại.
- *Vì sao giải được vấn đề:* trên bậc thang H8, phần tử `a` chắc chắn đã vào hồ, nhưng xác suất có mặt của nó phải tụt dần xuống $2/5$ rồi $2/7$, nên phần tử đã giữ phải có lúc bị đẩy ra. Theo H9, phần tử mới được nhận với xác suất 2/5, còn ô 1 bị thay với xác suất 1/5.
- *Khác phương pháp trước ở đâu:* **chỉ rút ra được một phần (`s03-09`).** Trang so với *mẫu theo khóa* ("$j$ rút mới… phần tử cũ có thể bị thay"). Phương pháp đứng ngay trước lại là *ngưỡng giảm dần*, và phương pháp đó cũng bỏ phần tử cũ (Bình bị bỏ ở `s03-04`). Hai điểm khác thật sự là: hồ chứa thay đúng một ô chọn ngẫu nhiên, không bỏ cả một nhóm cùng băm; và $j$ không lấy từ khóa. Điểm thứ hai giải thích vì sao hồ mất trọn khóa ở `s03-14`.
- `s03-08`: hình dự kiến chỉ ghi "dải bậc thang", **không ghi các bậc** (1, 1, 2/3, 2/4, 2/5, 2/6, 2/7) và không có nhãn chỉ chỗ "phải tụt". Nếu hình chỉ có dải mà không có số, sinh viên không đọc ra được lý lẽ "phải có lúc thay".

### 1.3. Từng công thức chính

1. **Bất biến (`s03-05`), $W=\{x_i: i\le r,\ h(\kappa(x_i))\le\tau\}$, $\lvert W\rvert\le G$:**
   - $i\le r$ là các bộ đã đọc, $h\le\tau$ là băm của khóa dưới ngưỡng, $\lvert W\rvert\le G$ là ngân sách.
   - Bước 2 nay có lý do ("$W$ chứa mọi bộ đã đọc có băm $\le\tau$: $(c,\tau]$ trống"). Kể lại được.
2. **Chi phí khấu hao $O(\log G)$ (`s03-06`):**
   - Kể được rằng mỗi bộ chèn một lần, bị bỏ nhiều nhất một lần.
   - Khấu hao đo cái gì (tổng chi phí chia số bộ), và vì sao nó khác chi phí của *một* lần hạ ngưỡng: **không rút ra được từ trang chiếu**.
   - Bảng không có hàng "bỏ một bộ", nên câu "bị bỏ tối đa một lần" nói về một chi phí không có trong bảng.
3. **An 2/6, Bình và Chi 3/6 (`s03-07`):** đếm được trên bảng bốn hàng. Cơ chế thì không (xem 1.2b).
4. **"Tràn: 0,32" (`s03-08`):** hiểu được là giữ độc lập mỗi phần tử với xác suất 2/5 thì có 32% khả năng quá hai phần tử. Cách tính không có trên trang. Chấp nhận được, vì đây là số minh họa.
5. **$\Pr[x_i\in W_{r+1}]=\frac sr\cdot(1-\frac1{r+1})$ (`s03-12`):**
   - (1) là xác suất có mặt sau $r$ phần tử, (2) là xác suất không bị thay. Dòng "Chỉ $j$ bằng ô của $x_i$ đẩy nó ra" giúp suy ra được $1/(r+1)$.
   - **Vì sao được nhân hai xác suất** ($j$ độc lập với các lần rút trước): **không rút ra được từ trang chiếu (`s03-10`, `s03-12`)**.
6. **Số lần ghi $s+\sum s/i$ (`s03-13`):**
   - (1) là lần nạp hồ, (2) là lần thay ô. Dòng $s=2$, $r=5$ cộng đúng các số $2/3, 2/4, 2/5$ ở cột $s/r$ của `s03-11`, nên sinh viên tự nối được với vết chạy. Đây là điểm tốt.
   - Hai cận $\ln$ nói lên điều gì (số lần ghi chỉ tăng theo logarit của $r$, tức khoảng 0,1% phần tử với $s=100$, $r=10^6$): **không rút ra được từ trang chiếu**.
7. **$\binom{990}{100}/\binom{1000}{100}$ và $\binom{990}{90}/\binom{1000}{100}$ (`s03-14`):** tử số đếm cái gì (tập tránh 10 vị trí của An, tập chứa đủ 10 vị trí): **không rút ra được từ trang chiếu**. Chữ "tập 100 vị trí đều" cũng mơ hồ: "đều" theo nghĩa nào?

---

## 2. Đề xuất lần trước: đã thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s03-01` | H6 thêm đường r/30, hai giao điểm; khẳng định "Tỷ lệ nào cố định…" dưới hình | **Làm tốt** | Hình trả lời luôn câu "sao không chọn $a$ nhỏ hơn". |
| `s03-01` | Thêm dòng "Đầu ra: mẫu trọn khóa, không quá $G$ bộ ở mọi lúc" | Chưa làm | Đã bỏ dòng "không biết trước số bộ" nhưng chưa thêm yêu cầu mới. Lead `s03-00` bù được một phần. |
| `s03-02` | "tức $a=\tau+1$" | **Làm tốt** | |
| `s03-02` | Nhãn H21 "nhảy qua ô trống" | **Làm tốt** | |
| `s03-02` | Khẳng định "$W$ vẫn là mẫu theo khóa, với $a=\tau+1$" | Chưa làm | Câu hiện tại gắn "lớn nhất" với "trọn khóa", dẫn tới lý do sai (1.2b). |
| `s03-02` | Rút gọn dòng "Nhắc lại" | Làm quá tay | Dòng này bị xóa hẳn, trong khi mục 3 của phần chung vẫn ghi "$a$ nhắc ở `s03-02` (“Nhắc lại:”)". |
| `s03-03` | Chú thích `▷ so ngưỡng: h(κ) ≤ τ` | Chưa làm | Nhẹ. Đã có $a=\tau+1$ ở `s03-02`. |
| `s03-04` | Câu hỏi không lộ $\tau=6$ | **Làm tốt** | Hai nhiễu 6 và 4 đều có ý nghĩa. Bảng mạch ở phần chung vẫn giữ câu cũ ("đến với $\tau=6$"). |
| `s03-04` | Ô đếm $\lvert W\rvert$ | Làm một phần | Thiếu "→ 3" sau khi hạ ngưỡng, nên trạng thái cuối mâu thuẫn. Chưa nói cách chồng ba ô đếm khi fragment chỉ thêm, không ẩn (mục 2 phần chung): ba nhãn ở cùng chỗ sẽ đè nhau. |
| `s03-04` | Giảm nhãn H7 xuống ≤ 7 | Làm một phần | Trạng thái cuối còn khoảng 8 phần tử có nhãn: An, Bình, Chi, "G = 3", "τ = 9", ô đếm, hai nhãn vạch, chưa tính nhãn "r1… r5" trên ô bộ. |
| `s03-04` | Lời giải nối với "mẫu theo khóa $a=4$" | Chưa làm | Mất cầu nối với H5 của mạch 2 và với bất biến. |
| `s03-05` | Khởi tạo; lý do của bước hạ ngưỡng | **Làm tốt** | Khởi tạo đặt trong dòng "Bất biến:", gọn. |
| `s03-06` | Bảng bốn hàng; định nghĩa khấu hao; ví dụ năm bộ; bộ nhớ $G+1$; xấu nhất của một lần | **Hầu như chưa làm** | Chỉ còn câu "mỗi bộ chèn một lần, bị bỏ tối đa một lần". Đây là trang yếu nhất của mạch. |
| `s03-07` | Bảng bốn hàng theo thứ tự băm, đếm được 2/6, 3/6; kết luận trên mặt trang | **Làm tốt** | Cách viết $A<B<C$ gọn hơn đề xuất cũ. Trường Quyết định còn ghi "gộp thành ba hàng", sai với bảng. |
| `s03-07` | Dòng cơ chế "An có $3=G$ bộ…" | Chưa làm | Chỉ có trong "Việc của sinh viên". Sinh viên phải tự nghĩ ra. |
| `s03-08` | Dòng chuyển sang câu hỏi theo từng bộ | Làm một phần | "Trung vị độ dài" thiếu chữ "truy vấn" và thiếu "câu hỏi theo từng bộ". |
| `s03-08` | Đưa Định nghĩa 08.15 lên `s03-08`; H8 dạng bậc thang; 0,31744 thành nhãn | **Làm khá** | Đặc tả H8 chưa ghi giá trị các bậc. Hàng H8 ở mục 5 trộn nhãn cũ ("r = 5: 2/5", "r = 7: 2/7", "s = 2 ô") với nhãn mới mà không nói nhãn nào bị bỏ. |
| `s03-09` | Dòng so sánh "khác ở đâu" | Làm một phần | So với mẫu theo khóa, không so với ngưỡng giảm dần. Ý "phần tử cũ có thể bị thay" không phân biệt được hai phương pháp. |
| `s03-09` | Khẳng định H9 | Chưa đồng bộ | Mục 5 phần chung vẫn ghi "khẳng định ở dòng 2", nhưng dòng 2 nay là dòng so sánh. Tiêu đề thực ra đã chở khẳng định, nên chỉ cần sửa mục 5. |
| `s03-10` | Đầu ra nêu $s/r$ | Chưa làm | Chấp nhận được, vì ghi chú cũng chỉ hứa về cỡ. Thiếu nặng hơn là giả thiết *độc lập* của RÚT-VỊ-TRÍ. |
| `s03-11` | Cột xác suất nhận | **Làm tốt** | Cột $s/r$ nối thẳng sang `s03-13`. |
| `s03-11` | Nhãn "c còn lại" | Chưa làm | Nhẹ. |
| `s03-12` | Dòng phần tử mới; trực quan cho $1/(r+1)$ | **Làm tốt** | Chọn phương án "Trực quan." thay vì sửa chú giải. Hợp lý. |
| `s03-12` | Dòng thay số gắn vết chạy; Mệnh đề 08.18 | Chưa làm / chuyển chỗ | Mệnh đề 08.18 được nêu ngắn ngay chỗ dùng ở `s03-14`. Chấp nhận được nếu viết rõ (xem mục 5). |
| `s03-13` | Bảng ba hàng; bộ nhớ; $O(1)$ mỗi phần tử; tốt nhất và xấu nhất | **Chưa làm** | Trang còn trống 15 trên 40, nên không có lý do về số đếm. |
| `s03-13` | Dòng thay số theo vết chạy hai ô | **Làm tốt** | Số đã kiểm: $2+\frac23+\frac24+\frac25\approx3{,}567$; hai cận $2(1+\ln2)\approx3{,}386$ và $2(1+\ln2{,}5)\approx3{,}833$. |
| `s03-14` | Dẫn Mệnh đề 08.18 | Làm một phần | Chữ "đều" mơ hồ. |
| `s03-14` | Chú giải tử số; dòng kết "cùng xác suất, không trọn khóa" | Chưa làm | Bảng mạch nói trang trả lời là "dòng kết `s03-14` (hồ chứa: cùng xác suất, không trọn khóa)", nhưng mặt trang chỉ có "Hồ không giữ trọn khóa." |
| cả mạch | Câu kết chung "không cách nào vừa… vừa…" | Chưa làm | |

**Tóm lại:** khoảng hai phần ba đề xuất đã được làm, phần lớn làm tốt (H6, H21, câu hỏi `s03-04`, bảng `s03-07`, bước chuyển và H8 ở `s03-08`, cột $s/r$, `s03-12`). Phần còn thiếu dồn vào ba chỗ: **đánh giá** (`s03-06`, `s03-13`), **cơ chế** (`s03-02` "vì sao lớn nhất", `s03-07` "vì sao An bị bỏ") và **câu kết** (`s03-14`, cả mạch).

---

## 3. Đối chiếu trình tự NT-DSFA-14 (bản sửa)

Cấu trúc hiện tại có hai nhánh:
- Cải tiến 1: giới hạn (`s03-01`) → ý tưởng → mã giả → chạy tay → bất biến → chi phí → giới hạn.
- Bài toán con hồ chứa: bài toán, ví dụ và tính chất (`s03-08`) → ý tưởng → mã giả → chạy tay → chứng minh → chi phí → bài tập.

Ứng dụng không lặp lại (`UniformReservoir` ở `s01-15`), đúng quy tắc. Mã giả có hàm con đặt tên và được gọi lại. Chạy tay đứng ngay sau mã giả, hiện dần theo lượt bấm. Những chỗ còn lệch:

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| T1 | **Bước "bài toán" của hồ chứa chưa nói rõ đây là câu hỏi khác** (câu hỏi theo từng bộ). Theo trình tự, "cải tiến" đi ra từ giới hạn vừa nêu. Ở đây giới hạn của `s03-07` không được hồ chứa sửa, nên phải đánh dấu đây là bài toán con mới. | `s03-07` → `s03-08` | vừa (đã đỡ hơn) |
| T2 | **Đánh giá ngưỡng giảm dần thiếu bộ nhớ ($G+1$ bộ cùng chỉ mục)** và thiếu tương phản giữa xấu nhất của một lần (bỏ nhiều bộ) với khấu hao. Hàng "bỏ một bộ" là nền của lý lẽ khấu hao mà vẫn vắng. | `s03-06` | vừa |
| T3 | **Đánh giá hồ chứa chỉ có trung bình:** thiếu thời gian mỗi phần tử $O(1)$, bộ nhớ $s$ ô cộng bộ đếm, tốt nhất $s$ lần ghi, xấu nhất $r$ lần ghi (ghi chú có câu này ngay sau Ví dụ 08.11). | `s03-13` | vừa |
| T4 | **Giả thiết dùng trong chứng minh chưa nêu:** RÚT-VỊ-TRÍ đều và *độc lập* (Giả thiết của Thuật toán 08.16) là căn cứ của phép nhân ở `s03-12`. | `s03-10`, `s03-12` | vừa |
| T5 | **Tính chất Mệnh đề 08.18 chỉ xuất hiện ở chỗ dùng.** Với kết quả phụ thì chấp nhận được, nhưng phát biểu phải chính xác. | `s03-14` | nhẹ |
| T6 | **Thiếu câu trả lời chung cho câu hỏi của mạch** ("Giữ mẫu nào khi kho cố định?"). Có hai nửa ở `s03-07` và `s03-14`, nhưng nửa ở `s03-14` chưa đúng như bảng mạch ghi, và không trang nào ghép hai nửa. | `s03-14`, `s03-00` | vừa |
| T7 | **Cài đặt:** hồ chứa được ghi là "vòng gần đầy đủ" nhưng các điểm cài đặt (ô đánh số từ 0, bộ sinh có hạt giống, Nhận xét 08.21) đều ở ghi chú diễn giả. Phần chung đã quyết định như vậy, nên chỉ ghi để xác nhận. | — | không |
| T8 | **Nhất quán:** câu hỏi của mạch ở bảng mạch đã cũ; H9 "dòng 2"; trường Quyết định `s03-07` ghi "ba hàng"; mục 3 ghi "Nhắc lại" ở `s03-02`; H8 trộn nhãn cũ với nhãn mới. | phần chung, `s03-07` | nhẹ |

---

## 4. Đề xuất theo trang (không thêm trang; mạch giữ 15, phần giảng giữ 72)

Số đếm dưới đây là ước lượng. Cần đo lại bằng `deck_lint.py`. Chỗ nào có thể vượt trần đều kèm chỗ cắt.

### `s03-00`: đặt móc cho câu kết
- Thêm vào cuối lead một câu hỏi: "Có cách nào được cả hai?" (trang tiêu đề mạch, không tính số đếm). Câu này cho sinh viên một câu hỏi để mang theo suốt mạch, và `s03-14` sẽ trả lời nó.

### `s03-01`
- Đổi nhãn H6 "kỳ vọng r/10", "kỳ vọng r/30" thành "tỷ lệ 1/10", "tỷ lệ 1/30". Trục ngang là tháng, nên $r$ trong nhãn không có nghĩa với người mới học. Nhãn mới cũng khớp với dòng chữ "Tỷ lệ $1/10$" trên mặt trang.

### `s03-02`: sửa lý do "vì sao lớn nhất"
- Khẳng định dưới hình: "Bỏ trọn giá trị băm lớn nhất: $W$ vẫn là mẫu theo khóa, $a=\tau+1$."
- Dòng 2 rút thành "Giữ ngưỡng $\tau$, ban đầu $b-1$; nhận bộ khi $h(\kappa)\le\tau$." ($a=\tau+1$ đã chuyển xuống khẳng định). Số đếm khoảng 25/30.
- Sửa mục 3 phần chung: $a$ được nhắc qua "$a=\tau+1$", không còn dòng "Nhắc lại:".

### `s03-04`: H7 và lời giải
- **Ô đếm, cách chồng lớp khi fragment chỉ thêm:** gộp "G = 3" vào đầu một cột đếm nhỏ bên phải trục. Mỗi lớp thêm một dòng *bên dưới* dòng trước: lớp 1 "3", lớp 2 "4 → 3", lớp 3 "4 → 3". Các dòng không đè nhau, và trạng thái cuối không còn mâu thuẫn với hình.
- **Nhãn H7 ≤ 7:** An, Bình, Chi, "τ = 9", cột đếm "|W| ≤ G = 3", "τ = 6: bỏ Bình", "τ = 3: bỏ Chi". Bỏ nhãn "r1… r5" trên ô bộ, vì thứ tự xếp chồng trong mỗi thùng đã cho biết thứ tự đến.
- **Câu hỏi:** "sau Chi ($r=5$), $\tau$ bằng $6$, $4$ hay $3$?"
- **Lời giải:** "$c=4$ nên $\tau=3$: mẫu theo khóa $a=4$." Hai thay đổi này giữ trang trong khoảng 26–28/30.
- Sửa bảng mạch phần chung cho khớp câu hỏi mới.

### `s03-06`: viết lại cho đủ đánh giá (≈ 40)
- "Chỉ mục có thứ tự; bộ nhớ $G+1$ bộ."
- Bảng `Bước | Chi phí` (bỏ cột "Số lần"): *so ngưỡng* | $O(1)$; *ghi vào mẫu* | $O(\log G)$; vòng HẠ-NGƯỠNG | $O(\log G)$; bỏ một bộ | $O(1)$.
- "Khấu hao (amortized cost): tổng chi phí chia số bộ; mỗi bộ chèn một, bỏ tối đa một lần: $O(\log G)$."
- Ví dụ "năm bộ: 5 lần chèn, 2 lần bỏ" và câu "một lần hạ có thể bỏ nhiều bộ" để ở ghi chú diễn giả. Định nghĩa khấu hao và bộ nhớ thì bắt buộc phải lên mặt trang.

### `s03-07`: đưa cơ chế lên mặt trang
- Kết luận viết lại: "**Kết luận:** An có $3=G$ bộ nên chỉ còn khi băm nhỏ nhất: $2/6$; Bình, Chi còn khi băm nhỏ hơn An: $3/6$. Trọn khóa, khác xác suất."
- Bù số đếm: dòng 1 rút thành "$G=3$; $A,B,C$: băm của An, Bình, Chi." Đưa "đồng khả năng" vào tiêu đề cột bảng: "Thứ tự băm (đồng khả năng)".
- Sửa trường Quyết định: bảng có bốn hàng.

### `s03-08`: nói rõ đây là câu hỏi khác
- Dòng chuyển: "Câu hỏi theo từng bộ: chọn theo vị trí, không theo khóa." Chuyển "độ dài truy vấn" thành nhãn H8 đặt dưới dải bảy ô (4 âm tiết, không tính số đếm).
- Định nghĩa: "… cỡ $s$: $s$ phần tử, cùng xác suất $s/r$." (ngắn hơn bản hiện tại 2 từ, bù cho dòng chuyển).
- **Đặc tả H8:** ghi rõ bảy bậc 1, 1, 2/3, 2/4, 2/5, 2/6, 2/7. Đặt một nhãn "phải tụt: 1/3" ở bậc $r=2\to3$: đây chính là chỗ "phần tử đã giữ phải bị đẩy ra". Nhãn "r = 5: 2/5", "r = 7: 2/7" trùng với hai bậc. Giữ "s = 2 ô", "giữ độc lập 2/5", "tràn: 0,32". Tổng không quá 7 phần tử có nhãn. Hàng H8 ở mục 5 cần viết lại, bỏ nhãn cũ.

### `s03-09`: so với phương pháp đứng ngay trước
- Thay dòng so sánh bằng: "Khác ngưỡng giảm dần: $j$ rút mới, không băm từ khóa; chỉ một ô bị thay." Số đếm tương đương.
- Sửa mục 5 phần chung: khẳng định của H9 do tiêu đề chở.

### `s03-10`
- Thêm "**Giả thiết:** mỗi lần rút đều, độc lập với lần trước." (khoảng 15 → 25). Dòng này làm căn cứ cho phép nhân ở `s03-12`.

### `s03-12`
- Chú giải (2) đổi thành "(2) $j\ne$ ô của $x_i$" (số đếm như cũ). Như vậy công thức tự nói cơ chế, còn dòng "Trực quan." nói lý do có $1/(r+1)$.

### `s03-13`: đủ đánh giá (khoảng 25 → 39)
- Thêm "Mỗi phần tử $O(1)$; bộ nhớ $s$ ô và bộ đếm $r$."
- Thêm "Xấu nhất: $r$ lần ghi."
- Trong dòng thay số $s=100$, nối thêm $\approx0{,}1\%\cdot r$ ngay trong KaTeX (không tính số đếm). Sinh viên thấy ngay ý "hồ hầu như không ghi".

### `s03-14`: chú giải không tốn chữ và câu kết đúng bảng mạch
- Viết tử số dạng $\binom{1000-10}{100}$ và $\binom{1000-10}{100-10}$. Phép trừ 10 (bỏ 10 vị trí của An) hiện ngay trong công thức hiển thị, không tốn số đếm.
- Dòng dẫn: "**Lời giải** (Mệnh đề 08.18): mọi tập 100 vị trí cùng xác suất:"
- Dòng kết: "Hồ cùng xác suất, không trọn khóa." Câu này cùng `s03-07` và móc ở `s03-00` khép câu hỏi của mạch. Nếu vượt 40 thì rút "An 10 bộ" thành "An: 10".

---

## 5. Thứ tự ưu tiên

1. **Cơ chế trên mặt trang:** `s03-02` (vì sao bỏ giá trị *lớn nhất*: để $W$ vẫn là mẫu theo khóa) và `s03-07` (An chỉ còn khi băm nhỏ nhất). Đây là hai chỗ sinh viên hiện rút ra lý do sai hoặc không có lý do.
2. **Đánh giá:** `s03-06` (định nghĩa khấu hao, bộ nhớ, hàng "bỏ"); `s03-13` (thời gian, bộ nhớ, xấu nhất; trang còn chỗ).
3. **Bước chuyển và câu kết:** `s03-08` nói rõ "câu hỏi theo từng bộ"; `s03-14` dòng kết "cùng xác suất, không trọn khóa"; móc ở `s03-00`.
4. **Hình:** H7 (cột đếm không đè nhau khi chồng lớp, ≤ 7 nhãn, "4 → 3"); H8 (ghi số các bậc, nhãn "phải tụt").
5. **Căn cứ phép nhân và chú giải:** giả thiết độc lập ở `s03-10`; viết tử số dạng $1000-10$ ở `s03-14`.
6. **Đồng bộ phần chung:** câu hỏi của mạch ở bảng mạch, H9, "Nhắc lại" ở mục 3, trường Quyết định `s03-07`, hàng H8 ở mục 5.

---

## 6. Chấm điểm

Mục Kể lại vẫn còn chỗ "không rút ra được" ở `s03-02`, `s03-06`, `s03-07`, `s03-08`, `s03-09` và ở câu kết, nên hai tiêu chí đầu chưa được 9. Ý 3 còn hở ở `s03-12` (phép nhân), `s03-13` (hai cận) và `s03-14` (tử số), nên "Liên kết ví dụ–toán" cũng chưa được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

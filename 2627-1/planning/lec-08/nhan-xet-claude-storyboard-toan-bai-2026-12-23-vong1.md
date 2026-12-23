# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `168253a` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 08, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo rà storyboard Bài 08: kế hoạch chung và mạch truyện cả bài

Phạm vi: `storyboard-chung.md` (mục 0–5), mặt trang và hình dự kiến của mọi mạch trong `storyboard-cac-mach.md`, đối chiếu với `ghi-chu.md`.

---

## 1. Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến. Chỗ không kể lại được ghi **không rút ra được từ trang chiếu** kèm mã trang.*

### 1.1 Ý đồ của bài

Dữ liệu đến thành dòng và mỗi bản ghi chỉ đọc được một lần, nên phải chọn trước một trạng thái nhỏ để giữ lại. Bài có hai việc cần làm. Việc thứ nhất là đo "tỷ lệ lặp" trên một mẫu, sao cho kết quả trên mẫu khớp với dữ liệu thật. Việc thứ hai là lọc thư theo $10^9$ địa chỉ trong khi chỉ có 1 GB bộ nhớ, tức 8 bit cho mỗi địa chỉ (`s01-05`, `s01-13`). Bài đi từ mô hình dòng một lượt (trạng thái, cập nhật, trả lời) sang hai bài toán. Bài toán lấy mẫu đi qua ba bước: mẫu theo khóa, rồi ngưỡng giảm dần, rồi hồ chứa. Bài toán lọc đi từ bộ lọc Bloom tới việc chọn $k$ và số bit.

Có ba chỗ trong ý đồ mà tôi không kể lại được:

- "Tỷ lệ lặp" là gì, và của ai: **không rút ra được từ trang chiếu** (`s01-05`, `s01-11`). Trang `s01-05` hỏi "đo tỷ lệ lặp" mà không nói đó là nhật ký truy vấn của máy tìm kiếm. Không trang nào định nghĩa "số truy vấn phân biệt gõ từ hai lần chia cho số truy vấn phân biệt". Từ nhãn "An: 1/2" và ngoặc "cùng truy vấn" của H2, sinh viên chỉ đoán được.
- "Mẫu trọn khóa" nghĩa là gì: **không rút ra được từ trang chiếu** (`s01-11`). Dòng "Đầu ra: mẫu trọn khóa" dùng thuật ngữ mà không định nghĩa. Ý "có khóa thì có đủ mọi bộ, nếu không thì vắng hẳn" phải đoán ngược từ lời giải `s01-12`.
- Ở `s01-02`, trong $\frac{\mu_2}{10\mu_1+19\mu_2}<\frac{\mu_2}{\mu_1+\mu_2}$, vế nào là "trên mẫu", vế nào là "thật": **không rút ra được từ trang chiếu**.

### 1.2 Từng phương pháp, thuật toán

| Phương pháp | Ý tưởng một câu | Chạy thế nào (bằng lời) | Vì sao giải được | Khác cách trước ở đâu | Chỗ không rút ra được |
|---|---|---|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`) | Giữ một số thay cho cả lịch sử. | Bắt đầu từ âm vô cùng. Mỗi số đến thì so với số đang giữ và giữ số lớn hơn. Khi được hỏi thì đọc số đang giữ. | Bất biến: số đang giữ là số lớn nhất đã gặp. | Là thuật toán đầu tiên, đặt khuôn ba thủ tục. | — |
| Lấy mẫu từng bộ (`s02-01`, `s02-02`) | Tung đồng xu cho từng bộ. | Mỗi bộ được giữ độc lập với xác suất 1/10. | Không giải được: cặp "đồ thị" thường bị tách (18/100 so với 1/100). | Là cách ngây thơ, dùng để chỉ ra vấn đề. | — |
| Bảng nhãn (`s02-04`) | Rút một lần cho mỗi người dùng. | Gặp người mới thì rút một số từ 0 đến 9 và ghi nhãn. Gặp lại thì tra bảng. | Mỗi người có một quyết định, nên mẫu trọn khóa. | Quyết định theo khóa thay vì theo bộ. | Ý "hàm băm thay được bảng vì cùng khóa cho cùng số" không có trên `s02-04`. Dòng "Nhắc lại: cùng khóa, cùng thùng" nằm tận `s01-02`. Phần này chỉ **rút ra được một nửa**. |
| LẤY-MẪU-THEO-KHÓA (`s02-05`–`s02-08`) | Một hàm băm, chọn trước dòng, quyết định giữ hay bỏ cả người dùng. | Mỗi bộ: lấy khóa, băm, giữ nếu giá trị băm nhỏ hơn ngưỡng $a$. | Cùng khóa thì cùng giá trị băm, nên mẫu trọn khóa. Mỗi khóa rơi đều vào $b$ thùng, nên xác suất là $a/b$. | Không lưu bảng; ngẫu nhiên nằm ở một lần rút $\omega$. | Bộ nhớ (một số $\omega$ so với $1{,}6\cdot10^9$ byte của bảng nhãn) không được nói trên trang nào sau `s02-04`. |
| LẤY-MẪU-NGƯỠNG-GIẢM (`s03-01`–`s03-07`) | Khi mẫu vượt kho thì bỏ trọn nhóm có giá trị băm lớn nhất. | Nhận bộ nếu giá trị băm ≤ τ. Khi mẫu quá G bộ: tìm giá trị băm lớn nhất c trong mẫu, bỏ mọi bộ mang c, đặt τ = c − 1, lặp tới khi vừa kho. | Mẫu luôn là "mọi bộ có giá trị băm ≤ τ", nên vẫn trọn khóa và không vượt G. | Ngưỡng thay đổi được, chỉ đi xuống; không cần biết trước số bộ. | Vì sao An ba bộ có mặt với xác suất 1/3 còn Bình là 1/2 (`s03-07`): bảng chỉ ghi "băm nhỏ nhất", "băm nhỏ hơn An", không có cơ chế "mẫu cuối là các giá trị băm nhỏ nhất tới khi vượt G". **Không rút ra được từ trang chiếu.** |
| HỒ-CHỨA (`s03-08`–`s03-13`) | Một số rút gộp hai quyết định: có nhận phần tử mới không, và thay ô nào. | Nạp s phần tử đầu vào s ô. Với phần tử thứ r, rút j đều từ 1 đến r; nếu j ≤ s thì thay ô j, nếu không thì bỏ. | Mỗi phần tử có mặt với xác suất s/r (`s03-12`). | Chọn theo vị trí, không theo khóa; phần tử đã giữ có thể bị thay. | (a) Vì sao giờ cần mẫu "đúng s phần tử, mỗi phần tử cùng xác suất", tức là đã đổi sang câu hỏi theo từng bộ như trung vị độ dài: **không rút ra được từ trang chiếu** (`s03-08`). (b) Vì sao xác suất bị thay là $1/(r+1)$: **không rút ra được từ trang chiếu** (`s03-12`). |
| XÂY/KIỂM-TRA-BLOOM (`s04-01`–`s04-08`) | Bit 0 là bằng chứng vắng mặt. | Xây: mỗi khóa của S bật k bit. Kiểm tra: đọc k bit của y; gặp bit 0 thì loại, đều là 1 thì cho qua. | Khóa của S đã bật đủ bit của mình và bit không bao giờ tắt, nên không có âm giả. | Mỗi "thùng" chỉ là một bit, không lưu khóa. | Vì sao dùng k bit mà không dùng 1 bit (với một hàm băm: tối đa 1/8 số bit là 1, lọt tối đa 1/8): **không rút ra được từ trang chiếu** (`s04-02`; ý này đã bị chuyển xuống ghi chú diễn giả). Cách tính $h_1(25)=5$, $h_2(25)=2$: dòng "chữ số nhị phân ở vị trí lẻ, chẵn" thiếu "đếm từ phải, bắt đầu từ 1" (`s04-05`). |
| CHỌN-K (`s05-01`–`s05-05`) | Có điểm cân bằng giữa "thêm bit phải là 1" và "mảng đầy hơn". | Tính $k^*=\beta\ln2$, thử hai số nguyên kề, lấy số cho p nhỏ hơn. | p giảm rồi tăng, nên số nguyên tốt nhất nằm cạnh $k^*$. | Chọn tham số thay vì cố định $k$. | — |
| ĐỊNH-CỠ-BLOOM (`s05-04`–`s05-06`) | Lật bài toán: cho $p_0$, tìm số bit mỗi khóa. | Làm tròn $\beta^*$ lên, chọn k, kiểm lại với k nguyên; nếu chưa đạt thì tăng β. | $\beta<\beta^*$ thì không k nào đạt; CHỌN-K tối ưu cho mỗi β. | Có vòng lặp vì k phải nguyên. | Chi phí và số vòng: **không có trên mặt trang** (`s05-05`). |

### 1.3 Công thức chính

| Trang | Công thức | Kể lại bằng lời | Đủ chưa |
|---|---|---|---|
| `s01-02` | $\mu_2/(10\mu_1+19\mu_2)<\mu_2/(\mu_1+\mu_2)$ | $\mu_1$, $\mu_2$ là số truy vấn gõ một lần, hai lần. Hai vế thì không biết vế nào đo cái gì. | **Không rút ra được** vế "trên mẫu" và vế "thật". |
| `s02-02` | Mệnh đề 08.6 | Tử là số kỳ vọng truy vấn thấy hai lần. Mẫu cộng thêm số thấy đúng một lần. Tỷ số luôn nhỏ hơn tỷ lệ thật; η tiến về 1 thì hết lệch. | Đủ cho trực giác. Vế phải "<" thiếu nhãn "tỷ lệ thật"; chứng minh phép so không có. |
| `s02-06` | $W_r=\{x_i: h(\kappa(x_i))<a\}$ | Giữ bộ nếu thùng của khóa nằm trong a thùng đầu. | Đủ. |
| `s02-10` | $\Pr[h(\kappa)<a]=\sum\Pr[h=c]=a/b$ | Mỗi thùng có xác suất 1/b, có a thùng được giữ. | Đủ. |
| `s02-11` | $\mathbb E|W_r|=ar/b$ | r bộ, mỗi bộ được giữ với xác suất kỳ vọng a/b. | Đủ. Thiếu "một lần chạy có thể xa kỳ vọng". |
| `s03-05` | $W=\{h\le\tau\}$, $|W|\le G$ | Mẫu luôn là các bộ dưới vạch τ. | Đủ. |
| `s03-12` | $\frac sr\cdot(1-\frac1{r+1})=\frac s{r+1}$ | (1) có mặt sau r bước, (2) không bị thay. | **Không rút ra được** vì sao bị thay là $\frac1{r+1}$, tức $\frac{s}{r+1}\cdot\frac1s$. Thiếu trường hợp phần tử mới $x_{r+1}$. |
| `s03-13` | $s+\sum s/i$ cùng hai cận ln | Lần ghi gồm phần nạp hồ cộng phần thay ô; phần tử thứ i được ghi với xác suất s/i. | Phần chính đủ. Hai cận ln thì **không rút ra được** (chấp nhận được). |
| `s04-09` | $(1-1/n)^{km}$, $q$ | Mỗi phi tiêu tránh bit c với xác suất 1−1/n; có km phi tiêu. | Đủ, khớp H13. |
| `s04-10`, `s04-11` | $p(k)\le q^k\le p_{FP}=\mathbb E[(X/n)^k]$ | Xác suất thật là trung bình của $(X/n)^k$ trên các mảng; Jensen cho dấu ≤ giữa; $e^{-x}$ cho dấu ≤ đầu. | Đủ cho ý tưởng. |
| `s05-02` | $p(k)=(1-e^{-k/\beta})^k$ | (1) mật độ bit 1, (2) số bit phải bằng 1. Tại $k^*$, nửa mảng là bit 1. | Đủ. |
| `s05-03` | $g(\theta)=\ln\theta\ln(1-\theta)$ | Đổi biến rồi dùng đối xứng: đỉnh tại 1/2. | **Không rút ra được** θ là gì (tỷ lệ bit 0), nên đối xứng θ ↔ 1−θ không có nghĩa trực quan. |
| `s05-04` | $\beta^*=\ln(1/p_0)/(\ln2)^2$ | Mục tiêu càng nhỏ thì cần càng nhiều bit. | Một nửa: chuỗi $p(k^*)=2^{-\beta\ln2}=e^{-\beta(\ln2)^2}\le p_0$ không có trên trang. |

**Tóm lại:** mọi thuật toán đều có chạy tay nên sinh viên kể được *cách chạy*. Chỗ hổng nằm ở *ý đồ* (tỷ lệ lặp, trọn khóa, lý do đổi sang hồ chứa) và ở *vì sao* của một số bước (k hàm băm thay một, $1/(r+1)$, θ).

---

## 2. Mạch truyện cả bài

### 2.1 Thứ tự mạch

Thứ tự 1 → 2 → 3 → 4 → 5 khớp hai cột của ghi chú (lấy mẫu ở mạch 2–3, lọc ở mạch 4–5). Mỗi mạch mở bằng giới hạn có số của mạch trước: 1/29 ở `s02-01`, $3\cdot10^8>G$ ở `s03-01`, $p(1)$ và $p(10)$ ở `s05-01`. Đây là điểm mạnh nhất của storyboard.

Có ba điểm yếu khi nhìn từ phía sinh viên:

1. **Mạch 1 đi vòng dài trước khi gặp bài toán.** `s01-05` đặt câu hỏi về tỷ lệ lặp và lọc thư. Sau đó năm trang (`s01-06`–`s01-10`) nói về cảm biến và giá trị lớn nhất. Không có câu nào nói vì sao, dù ghi chú §1.4 có sẵn câu nối: "ba câu hỏi này có trạng thái cỡ hằng trả lời chính xác; hai bài toán thì không". Câu nối này không có trên `s01-10` hay `s01-11`.
2. **Mạch 3 gộp hai lời đáp cho hai câu hỏi khác nhau.** Ngưỡng giảm dần trả lời bài toán 1 dưới ngân sách. Hồ chứa trả lời một yêu cầu khác: mẫu theo từng bộ, đúng s phần tử. Bảng mạch và §0.3 gọi hồ chứa là "cải tiến 2" của bài toán lấy mẫu theo đơn vị thống kê. Sinh viên sẽ hỏi vì sao một "cải tiến" lại làm mất trọn khóa (`s03-14`: "Hồ không giữ trọn khóa"). Ghi chú cũng gọi đây là cải tiến, nên không cần đổi khung; nhưng `s03-08` phải nói rõ đơn vị đã đổi từ khóa sang từng bộ.
3. **Chuyển từ mạch 3 sang mạch 4 không có cầu nối trên mặt trang.** `s03-14` kết bằng hồ chứa, rồi `s04-00` vào thẳng "Bit 0 là bằng chứng vắng mặt". Ràng buộc 8 bit cho mỗi địa chỉ 160 bit (ở liên kết 3 → 4 của bảng mạch) chỉ còn trong tiêu đề `s04-01`, và thiếu con số 160 bit.

### 2.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi | Nhận xét |
|---|---|---|
| 1 | `s01-12` | Tốt: đi thẳng vào điều kiện trọn khóa. Nhưng câu hỏi này đang phải gánh luôn việc định nghĩa "trọn khóa" (xem §1.1). |
| 2 | `s02-05` → `s02-06` | Tốt: sinh viên tự tìm $\{3,4,5\}$, tự thấy xác suất 3/10. |
| 3 | `s03-04` ▶ | Tốt cho ngưỡng giảm dần. Hồ chứa không có câu hỏi riêng; ví dụ một câu hỏi tại lượt rút $j=4$ của `s03-11`: "bỏ hay thay ô nào?". |
| 4 | `s04-06` ▶ | Tốt: dương giả gặp ngay trong vết chạy. |
| 5 | `s05-06` ▶ | Tốt: sinh viên thấy *kiểm lại* bác $\beta=8$. |

Đầu ra trong bảng mạch, hàng mạch 3, viết "không cách nào vừa trọn khóa vừa cùng xác suất dưới ngân sách cố định". Câu này mạnh hơn ghi chú: dòng 1023 nói "không cách nào **của mục**". Nên sửa lại cho đúng với ghi chú, kẻo người viết deck biến nó thành một định lý bất khả.

### 2.3 Liên kết giữa các mạch

Các liên kết 1 → 2, 2 → 3, 4 → 5 và 5 → 6 có số và đều nằm trên mặt trang. Liên kết 3 → 4 thiếu (xem 2.1). Câu trả lời cho vấn đề trung tâm ở `s06-03` khớp `s01-05` và có số. Tuy vậy, nếu `s01-05` không nói "tỷ lệ lặp của ai, đo trên dữ liệu nào", vòng khép này yếu đi.

---

## 3. Kiểm trình tự NT-DSFA-14

| Thuật toán (vòng) | Bước có đủ | Chỗ lệch |
|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT (phụ, rút gọn) | ý tưởng và mã giả `s01-08`, chạy tay `s01-09` (có bất biến), chi phí `s01-10` | Không lệch. |
| Bài toán 1, LẤY-MẪU-THEO-KHÓA (chính, đầy đủ) | bài toán `s01-11`, ví dụ `s01-12`, ứng dụng `s01-15`, tính chất `s02-01`–`s02-03`, ý tưởng `s02-04`–`s02-06`, mã giả `s02-07` (TRÍCH-KHÓA, SO-NGƯỠNG), chạy tay `s02-08`, cài đặt `s02-09`, bất biến `s02-10`, thời gian `s02-11`, bài tập `s02-12` | (a) **Tính chất không có chứng minh trên mặt trang** (`s02-02`). Dòng "Chứng minh." đã chuyển xuống ghi chú diễn giả, trong khi §4 của storyboard chung vẫn ghi "dòng 'Chứng minh.' trên trang". (b) **Đánh giá thiếu bộ nhớ.** Đây chính là lý do thay bảng nhãn, vậy mà không trang nào ghi. (c) **Thiếu tốt nhất và xấu nhất của cỡ mẫu**: chỉ có kỳ vọng $ar/b$; cỡ một lần chạy có thể từ 0 tới r. |
| LẤY-MẪU-NGƯỠNG-GIẢM (cải tiến, rút gọn, có bất biến) | giới hạn `s03-01`, ý tưởng `s03-02`, mã giả `s03-03` (gọi lại hàm con), chạy tay `s03-04`, bất biến `s03-05`, chi phí khấu hao `s03-06`, giới hạn `s03-07` | Bộ nhớ (G+1 bộ cùng chỉ mục) không có trên mặt trang; lỗi nhẹ. |
| HỒ-CHỨA (cải tiến 2, gần đầy đủ) | tính chất `s03-08`, ý tưởng `s03-09`, mã giả `s03-10`, chạy tay `s03-11`, chứng minh `s03-12`, chi phí `s03-13`, bài tập `s03-14` | (a) **Bài toán đứng sau tính chất.** `s03-08` nêu yêu cầu bằng lời và con số tràn 0,31744; Định nghĩa 08.15 (phát biểu bài toán) mới đến ở `s03-09`, chung trang với ý tưởng. (b) **Ứng dụng đứng trước bài toán và bị dán nhãn sai.** Dropwizard ở `s01-15` mang nhãn "lấy mẫu" như mẫu theo khóa, trong khi bài toán con (mẫu đúng s bộ) chưa xuất hiện ở mạch 1. |
| Bài toán 2, XÂY/KIỂM-TRA-BLOOM (chính, đầy đủ) | bài toán `s01-13`, ví dụ `s01-14`, ứng dụng `s01-15`, tính chất `s04-01`, ý tưởng `s04-02`, mã giả `s04-04`, chạy tay `s04-05` và `s04-06`, cài đặt `s04-07`, tính đúng `s04-08`, xác suất `s04-09`–`s04-11`, bài tập `s04-12` | (a) **Ý tưởng thiếu bước một hàm băm** (`s04-02`): ý tưởng không "lặp lại" từ đơn giản đến đầy đủ. (b) **Định nghĩa dương giả và âm giả (`s04-03`) thuộc bước bài toán** nhưng lại đứng sau ý tưởng. (c) **Chi phí đứng trước bất biến** (`s04-07` trước `s04-08`); các mạch 2 và 3 làm đúng thứ tự. (d) Cài đặt chỉ có một điểm. |
| CHỌN-K, ĐỊNH-CỠ-BLOOM (cải tiến, rút gọn) | ý tưởng `s05-01`, định lý và chứng minh `s05-02`, `s05-03`, mã giả `s05-05`, chạy tay `s05-06`, tính đúng `s05-07`, bài tập `s05-08` | **Thiếu độ phức tạp trên mặt trang**, một trong ba bước bắt buộc của vòng rút gọn. Ghi chú có sẵn: O(1) mỗi vòng, số vòng $\beta-\lceil\beta^*\rceil+1$. |
| Bài tập cuối mạch | `s02-12`, `s03-14`, `s04-12`, `s05-08` | Mạch 1 không có bài tập cuối mạch, dù có một thuật toán phụ (08.1 để về nhà). Chấp nhận được với mạch giới thiệu, nhưng §12 phải ghi đây là chỗ lệch. Ngưỡng giảm dần không có bài tập trên lớp (08.5 để về nhà). |
| Cài đặt không có mã | mọi trang | Không lệch. |
| Ứng dụng nêu một lần ở mạch 1 | `s01-15` | Đúng vị trí. Nhưng cột "Vai" ("trọn vết", "$s$ số đo") quá cô đặc để sinh viên thấy vai của thuật toán trong hệ thống (xem đề xuất 3). |

---

## 4. Đề xuất (theo thứ tự ưu tiên; mọi đề xuất giữ tổng 72 trang)

**1. Đặt kịch bản và định nghĩa tỷ lệ lặp ngay từ đầu (`s01-05`, `s01-11`; không thêm trang).**
- `s01-05`: viết lại đoạn hai thành "Máy tìm kiếm: đo phần truy vấn mỗi người gõ lại. Máy chủ thư: lọc theo $10^9$ địa chỉ, bộ nhớ 1 GB. Giữ trạng thái nào?" (khoảng 35 chữ, trần 40).
- H2 (`s01-11`): dưới ba ô của An thêm hai nhãn, "đồ thị: gõ lại" và "đệ quy: một lần". Đổi nhãn góc "An: 1/2" thành "lặp: 1 trên 2". Như vậy định nghĩa nằm ngay trong hình, không tốn chữ trên trang. Nhãn đều ≤ 5 âm tiết.
- `s01-11`: dòng "Đầu ra:" đổi thành "mỗi khóa đủ mọi bộ hay vắng hẳn (trọn khóa), có mặt với xác suất $a/b$". Giữ được trong trần nếu dòng "Mô hình:" rút còn "một lượt, không bảng theo khóa" như hiện tại.
- `s01-02`: thêm nhãn dưới hai vế của công thức, "trên mẫu" và "thật".

**2. Mạch 4: dựng lại ý tưởng theo hai bước, một hàm băm rồi k hàm băm (gộp `s04-03` vào `s01-14`, dùng chỗ trống cho trang ý tưởng mới).**
- `s01-14`: thay bảng ba hàng bằng bảng 2×2 mang dữ liệu ví dụ: cột "trả loại" và "trả cho qua"; hàng "$y\in S$ (159)" ghi "âm giả (false negative): cấm" và "đúng"; hàng "$y\notin S$ (118, 29)" ghi "đúng" và "dương giả (false positive): được phép". Trang vẫn khoảng 30 chữ. Ví dụ lúc này chính là định nghĩa hai loại lỗi, đúng chỗ của bước bài toán.
- Trang `s04-03` được giải phóng, đổi thành **"Một hàm băm: bit 0 chứng minh vắng mặt"**, đặt trước trang k hàm băm. Hình mới: mảng 16 ô, hai khóa của S mỗi khóa bật một ô, nhãn "bit của S". Khóa hỏi $y_1$ rơi vào ô 0, nhãn "chắc chắn vắng". Khóa hỏi $y_2$ rơi vào ô 1, nhãn "có thể có". Góc phải ghi "≤ 1/8 là bit 1". Dòng trên trang: "$10^9$ khóa bật tối đa $10^9$ trong $8\cdot10^9$ bit: lọt tối đa 1/8." Sau trang này, `s04-02` (k hàm băm, H20) trả lời được câu "vì sao cần k bit".
- `s04-01`: thêm số vào phép đếm: "$\log_2(\text{số tập }S)\approx1{,}3\cdot10^{11}>n=8\cdot10^9$" (khoảng +6 chữ, trần 30). Lead của `s04-00` mở bằng "Quay lại lọc thư: 8 bit cho mỗi địa chỉ 160 bit" để làm cầu nối 3 → 4.

**3. Bảng ứng dụng `s01-15` nói rõ vai trò (không thêm trang).** Đổi cột thành `Hệ thống | Bài toán | Khóa hay S | Thuật toán làm gì`:
- OpenTelemetry | lấy mẫu theo khóa | mã vết | giữ trọn một yêu cầu trên mọi máy
- Dropwizard | mẫu đúng s bộ | số đo thời gian | tính phân vị
- Cassandra, RocksDB | lọc | khóa trong tệp | "chắc chắn không có": bỏ đọc tệp
- máy tìm kiếm | lấy mẫu theo khóa | người dùng | 1/10 người dùng

Ô nào cũng ≤ 6 chữ. Hàng Dropwizard nêu luôn bài toán con của hồ chứa ngay ở mạch 1.

**4. `s03-08`: nói rõ đơn vị đã đổi, và đưa định nghĩa lên trước ý tưởng (không thêm trang).** Dòng 1 thành "Câu hỏi theo từng bộ (trung vị độ dài): mẫu đúng s bộ, mỗi bộ xác suất $s/r$." Đưa "Định nghĩa 08.15" từ `s03-09` sang đây. Con số tràn đưa vào nhãn H8 ("tràn: 0,32", ≤ 5 âm tiết) để giữ trần 30. `s03-09` chỉ còn ý tưởng "một số j gộp hai quyết định" cùng H9.

**5. `s03-07`: thay bảng bằng hình sáu thứ tự (không thêm trang).** Hình gồm sáu hàng nhỏ, mỗi hàng là ba cột thùng xếp theo một thứ tự giá trị băm của An, Bình, Chi: An là ba bộ chồng, Bình và Chi mỗi người một bộ. Một vạch ngân sách G = 3 cắt ngang; bộ nằm dưới vạch tô nền, bộ vượt vạch nét đứt. Bên phải mỗi hàng ghi "mẫu: An", "mẫu: Bình, Chi", … Dưới hình là dòng khẳng định: "An có mặt 2/6, Bình 3/6: khóa nhiều bộ dễ bị bỏ." Sinh viên đếm được trực tiếp, không phải tin bảng.

**6. `s03-12`: cho thấy $1/(r+1)$ (không thêm trang).** Chú giải (2) thành "không bị thay: $1-\frac{s}{r+1}\cdot\frac1s$". Dòng cơ sở thành "Cơ sở $r=s$: 1. Phần tử mới: nhận với $s/(r+1)$." (khoảng 49 chữ, trần 50). Thêm một dòng "như H9: ô 1 bị thay 1/5" để nối với hình đã xem ở `s03-09`.

**7. Mạch 2: thêm bộ nhớ và độ dao động (không thêm trang).**
- `s02-04`: thêm cột "$h_3$" cạnh cột "Số rút" (0, 7, 4, trùng nhau từng ô) cùng dòng "$h_3$ cho đúng cột rút, không lưu hàng nào." Hai cột giống hệt nhau là hình ảnh trực quan nhất cho ý "hàm băm thay bảng". Nếu vượt 40 thì rút dòng $10^8$ hàng thành "$10^8$ người: $1{,}6\cdot10^9$ byte".
- `s02-09`: thêm điểm "Bộ nhớ ngoài mẫu: một số $\omega$, thay $1{,}6\cdot10^9$ byte của bảng nhãn." Sửa "hạt giống" thành "hạt giống $\omega$".
- `s02-11`: dòng thay số thêm "vết $h_3$ ở `s02-08` có 4 bộ". Thêm "xấu nhất 0 hay r bộ" nếu còn chỗ; nếu không còn, đưa câu này vào dòng *trả lời* của `s02-08` (26 chữ).
- `s02-02`: đưa lại một dòng "Chứng minh." (biến chỉ báo cộng tuyến tính kỳ vọng) cho khớp §4. Nếu không, sửa §4.

**8. Mạch 5: nghĩa của θ và độ phức tạp (không thêm trang).**
- H16 (`s05-03`): nhãn trục ngang "θ: tỷ lệ bit 0". Thêm hai chấm đối xứng nhãn "ít bit 1" và "nhiều bit 1" ở hai phía đỉnh. Lúc đó đối xứng có nghĩa: mảng quá thưa hay quá đầy đều tệ như nhau.
- `s05-04`: thêm dòng "$p(k^*)=2^{-\beta\ln2}=e^{-\beta(\ln2)^2}\le p_0$" trước công thức $\beta^*$.
- `s05-05` (12 chữ): thêm "**Chi phí:** O(1) mỗi vòng; số vòng $\beta-\lceil\beta^*\rceil+1$, ở ví dụ là 1 hay 2."

**9. Mạch 4: thứ tự đánh giá và hàm băm của ví dụ (không thêm trang).**
- Đổi chỗ `s04-07` và `s04-08`: tính đúng (không âm giả) đi ngay sau vết chạy có 159 được cho qua, rồi mới đến "Cài đặt và chi phí". Nhãn "Lưu ý: cùng $h_1..h_k$" lúc này đọc như hệ quả của giả thiết vừa chứng minh.
- H11 lớp 1 (`s04-05`): viết `1 1 0 0 1`, tô các chữ số ở vị trí lẻ và chẵn (đếm từ phải) bằng hai kiểu nét, nhãn "lẻ: 101 = 5", "chẵn: 10 = 2". Dòng trên trang thêm "đếm từ phải, từ 1".

**10. Câu nối mạch 1 (không thêm trang).** `s01-10`: thêm dòng "Ba câu hỏi này đều chính xác với trạng thái cỡ hằng; hai bài toán sau thì không." (`s01-10` đang 38 chữ; nếu vượt 40 thì đưa dòng này lên làm câu đầu của `s01-11`, thay dòng "Mô hình:".)

**Cân đối trang:** chỉ đề xuất 2 đổi nội dung trang (`s04-03` gộp vào `s01-14`, trang trống thành ý tưởng một hàm băm). Các đề xuất khác đều sửa tại chỗ. Phần giảng giữ 72 trang.

---

## 5. Chỗ không khớp bên trong storyboard

- §4 "Kết quả chính" ghi `s02-02` có dòng "Chứng minh." và `s04-09` có "một dòng Chứng minh.". Mặt trang của cả hai không có dòng này.
- Bảng mạch hàng 3 ghi lời giải ở "fragment 5 của `s03-04`", nhưng `s03-04` chỉ có bốn lượt (lời giải ở lượt 4).
- Bảng mạch hàng 3, cột "Đầu ra": "không cách nào …" mạnh hơn ghi chú, cần thêm "của mạch này".
- Mục 3 (thuật ngữ) ghi "tỷ lệ lặp" xuất hiện lần đầu ở `s01-11`, nhưng mặt trang `s01-11` không có cụm này. Cụm này xuất hiện trước đó, không định nghĩa, ở `s01-05`.

---

## 6. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại có chỗ không rút ra được ở `s01-05`, `s01-11`, `s03-08`, `s04-02`, `s03-12`. "Liên kết ví dụ–toán" dưới 9 vì ý 3 hổng ở `s01-02`, `s03-12`, `s05-03`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

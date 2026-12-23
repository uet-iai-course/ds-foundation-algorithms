# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `022f7c2` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 6 "Tổng kết", Bài 09

## Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" của `s06-00` … `s06-06` và hình H18.

### 1. Ý đồ của phần này

Bài học muốn đếm trên dòng dữ liệu bằng rất ít bộ nhớ. Hai ví dụ là số địa chỉ IPv4 khác nhau và số lượt trong $10^9$ lượt cuối. Lời giải chính xác tốn 512 MiB và 125 MB, còn cấu trúc của bài chỉ tốn 147 bit và 266 byte (`s06-03`). Cái giá là chấp nhận sai số và giữ một giả thiết cho mỗi bảo đảm (`s06-00`, `s06-01`). Phần tổng kết đặt năm cấu trúc cạnh nhau rồi cho chọn cấu trúc theo yêu cầu (`s06-04`).

Chỗ hở:
- "$10^9$ lượt cuối" là lượt gì, và 266 byte tính cho một URL hay cho cả hệ thống: **không rút ra được từ trang chiếu (`s06-03`)**.
- 147 bit gồm những gì (21 hàm băm, mỗi hàm 7 bit): **không rút ra được từ trang chiếu (`s06-03`)**.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Làm gì, từng bước | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| Flajolet–Martin (một hàm) | **không rút ra được từ trang chiếu (`s06-01`, `s06-02`)**: không trang nào nói giữ "độ dài đuôi lớn nhất $R$" | **không rút ra được (`s06-02`)**: chỉ đọc được "$q$ phép băm" | đoán được là "xác suất, hai phía", nhưng không biết vì sao | — |
| Gộp, mẹo trung vị | lấy trung vị của nhiều ước lượng độc lập (đoán từ tên hàng "mẹo trung vị", `s06-01`) | **không rút ra được (`s06-01`, `s06-02`)**: thứ tự "trung bình nhóm rồi trung vị" không có trên mặt trang | đọc được là xác suất lệch giảm theo hàm mũ của $g$ | so với một hàm: nhiều hàm hơn, sai ít hơn. Ngoài câu này **không rút ra được (`s06-01`)** |
| AMS | **không rút ra được (`s06-02`)**: "$s$ cặp" là cặp gì? | **không rút ra được** | "kỳ vọng đúng" | đếm $F_2$ thay cho $F_0$. Phải biết $F_2$ là gì: **không rút ra được, không có lời nhắc (`s06-01`, `s06-02`)** |
| Count-Min | một bảng $m\times t$ bộ đếm, $t$ phép băm, đáp số "không thấp" | **không rút ra được (`s06-02`)**: không trang nào nói "cộng vào ô của mỗi hàng, trả ô nhỏ nhất" | "không thấp" cùng xác suất thừa $\le 2^{-t}$ | cho tần suất từng phần tử |
| DGIM | **không rút ra được (`s06-01`, `s06-02`)**: "quy tắc 4, 6" là quy tắc gì? Thùng là gì? | **không rút ra được** | "tất định, 50%" | đếm trong cửa sổ, không đếm trên toàn dòng |
| Phần tử phổ biến | giữ các "điểm", bỏ điểm dưới $\theta$ (`s06-02`) | **không rút ra được**: không trang nào nói "nhân suy giảm, cộng 1, xóa dưới ngưỡng" | số điểm được giữ dưới $1/(c\theta)$ | cửa sổ suy giảm thay cho cửa sổ cứng: **không rút ra được (`s06-02`)** |

### 3. Từng công thức chính

- $\Pr[2^R\le d/\lambda]\le e^{-\lambda/2}$ (`s06-01`): $d$ có lẽ là số phần tử khác nhau. $R$ và $\lambda$ **không rút ra được (`s06-01`)**. Tên hàng là "ngưỡng hai phía" nhưng công thức chỉ có một phía; phía cao $1/\lambda$ không có trên trang.
- $\Pr[M\notin G]\le(4\eta)^{g/2}$ (`s06-01`): $M$, $G$, $\eta$, $g$ **không rút ra được (`s06-01`)**.
- $\mathbb E[X]=F_2$ (`s06-01`): $X$ và $F_2$ **không rút ra được (`s06-01`)**.
- $\Pr[\widehat f_u\ge f_u+\varepsilon r/\kappa]\le2^{-t}$ (`s06-01`): đoán được $\widehat f_u$ là ước lượng của $f_u$, và $t$ là số hàng (từ "$t$ phép băm" ở `s06-02`). $\varepsilon r/\kappa$ đo gì thì **không rút ra được**.
- $\lvert\widehat y_k-y_k\rvert\le y_k/2$: kể lại được ("sai $\le50\%$", `s06-03`).
- $\Lambda<1/(c\theta)$: đoán được $\theta$ là ngưỡng điểm. $\Lambda$ và $c$ **không rút ra được (`s06-01`, `s06-02`)**.
- Các công thức chi phí $q\lceil\log_2(L+2)\rceil$, $mt$, $O(\log^2N)$ (`s06-02`): $L$, $m$, $N$ **không rút ra được**. Trang cũng không thay số, dù 147 bit ở `s06-03` chính là $21\cdot7$.

**Kết luận của phần kể lại.** Sinh viên kể được ý đồ ở mức "bộ nhớ nhỏ đổi lấy sai số có cận". Họ không kể được ý tưởng của từng cấu trúc, và gần như không đọc được thành phần nào của các công thức. Hai bảng `s06-01` và `s06-02` là bảng tra cho người đã thuộc bài, chưa phải bản tổng kết giúp người học dựng lại bài. Đây là chỗ cần sửa trước hết.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 là mạch tổng kết, không có thuật toán mới, nên mười bước không áp trọn. Những gì kiểm được:

| Điểm kiểm | Kết quả | Trang |
|---|---|---|
| Không đoạn mã trên mặt trang | đạt | cả mạch |
| Ứng dụng nêu một lần, ở mạch 1 | đạt: mạch 6 không nhắc Redis, BigQuery, Spark hay Flink. Tình huống trang web ở `s06-04` là câu hỏi, không phải trang ứng dụng | `s06-04`, `s06-06` |
| Không khái niệm mới | đạt về khái niệm. Riêng tỉ số "400 nghìn lần" không có trong ghi chú; storyboard nói đã tính ở mục 9, cần ghi phép tính vào ghi chú diễn giả | `s06-03` |
| Bài tập cuối mạch có "Lời giải:" trên mặt trang | `s06-04` đạt. `s06-05` để lời giải ở ghi chú diễn giả, sinh viên không tự đối chiếu được | `s06-05` |
| Số liệu hiện dần theo lượt bấm | **lệch**: ba lời giải (a), (b), (c) hiện cùng một lượt, và không lời giải nào kèm lý do | `s06-04` |
| Tổng kết theo cấu trúc chính, cải tiến, phụ (mục 0, điểm 3) | **lệch**: hai bảng xếp năm cấu trúc ngang hàng. Sinh viên không thấy FM và DGIM là hai thuật toán chính, gộp ước lượng và phần tử phổ biến là hai cải tiến, AMS và Count-Min là hai thuật toán phụ của bài toán 1 | `s06-01`, `s06-02` |
| Thứ tự trong mạch | **lệch về sư phạm**: bảng thuật toán `s06-02` (đại lượng ứng với thuật toán) đứng ngay trước câu hỏi chọn thuật toán `s06-04`, nên câu hỏi thành việc tra bảng | `s06-02`, `s06-04` |
| Nhắc ký hiệu (NT9, quá năm trang nội dung) | **lệch**: `s06-01` và `s06-02` dùng $R,\lambda,q,L,M,G,\eta,g,X,F_2,s,m,t,\varepsilon,\kappa,N,\Lambda,c,\theta$ mà không có dòng "Ký hiệu:" hay "Nhắc lại:" | `s06-01`, `s06-02` |

---

## Vấn đề và đề xuất theo trang

### `s06-01`: bảng giả thiết

Vấn đề:
1. **Việc của sinh viên không có đáp án trên trang.** Trang yêu cầu "nêu phản ví dụ của mỗi giả thiết", nhưng bảng chỉ có cột công thức. Ghi chú có sẵn phản ví dụ cho hầu hết các hàng.
2. **Hàng FM thiếu giả thiết quan trọng nhất là "$h$ tất định".** Ghi chú, ngay sau Mệnh đề 09.10, nêu: nếu mỗi lần gọi $h$ cho một chuỗi mới thì $R$ đo độ dài dòng thay cho $d$. "Độc lập" ở hàng này cũng mơ hồ: độc lập giữa phần tử nào với phần tử nào? Hàng tên "hai phía" nhưng công thức chỉ ghi phía thấp.
3. **Hàng mẹo trung vị thiếu "$G$ là một khoảng".** Câu hỏi tự kiểm tra 1 của §3 hỏi đúng điểm này.
4. **Hàng Count-Min thiếu "mỗi phần tử cộng 1"**, là giả thiết của Định lý 09.27 cho tính chất "không thấp".
5. **Hàng đầu đảo nghĩa của bảng.** "Đếm đúng $F_0$, $y_N$" là cận dưới, không phải bảo đảm của một thuật toán. "Mọi tiền tố" là giả thiết của Mệnh đề 09.5, còn Mệnh đề 09.29 không có giả thiết đó.
6. **Cột công thức đầy ký hiệu chưa nhắc** (xem Kể lại, ý 3).

Đề xuất: đổi cột thứ ba thành **"Bỏ đi thì"**, hiện bằng fragment theo từng hàng để sinh viên đoán trước. Fragment ở mạch Tổng kết được NT-DSFA-16 c cho phép. Công thức đã có ở các trang tính đúng của mạch 2–5, nên bỏ khỏi bảng này.

| Kết quả (bằng chữ) | Giả thiết không được bỏ | Bỏ đi thì (fragment) |
|---|---|---|
| đếm đúng cần nhiều bộ nhớ | tất định, luôn đúng | cho phép sai và ngẫu nhiên: 147 bit |
| $R$ giữ đuôi dài nhất, gộp bằng max | $h$ cho cùng giá trị mỗi lần gọi | $R$ đo độ dài dòng, không đo $d$ |
| trung vị ít lệch | ước lượng độc lập; $G$ là khoảng | mọi ước lượng bằng nhau: không giảm theo $g$ |
| AMS không chệch | vị trí đều trên cả dòng | chọn trong 5 vị trí đầu: kỳ vọng 93, thật 59 |
| Count-Min ít thừa | hàng độc lập; cộng 1 | hàng 2 dùng lại $h_1$: 8, 4, 3, 8 |
| DGIM sai $\le50\%$ | mỗi cỡ một hoặc hai thùng, cỡ không giảm về quá khứ | ghi chú chưa có ví dụ. Ghi "—", hoặc bổ sung ví dụ vào ghi chú trước |
| ít điểm được giữ | mỗi phần tử cộng 1 | trọng số tùy ý: tổng điểm không bị chặn |

- Viết rõ quy tắc 4 và 6 thay cho số hiệu "quy tắc 4, 6", vì sinh viên không nhớ số hiệu.
- Sau khi đổi, cần đo lại số chữ với `deck_lint.py` (trần 60). Nếu vượt, rút gọn cột giữa trước.

### `s06-02`: bảng thuật toán

Vấn đề:
1. **Câu hỏi "chỉ hai cấu trúc có bảo đảm tất định" có hai đáp án.** Count-Min có phần tất định ($\widehat f_u\ge f_u$ chắc chắn). Phần tử phổ biến chỉ chắc chắn về bộ nhớ và về chiều điểm ($\widehat D\le D$): nó vẫn có thể sót phần tử đang phổ biến, như ví dụ $3/4$ so với $0{,}768$.
2. **Chi phí chỉ có công thức, không thay số.**
3. **Cột "Đại lượng" ghi ký hiệu ($F_0$, $f_u$, $y_k$)**, không nói đại lượng đó trả lời câu hỏi gì.

Đề xuất:
- Đổi cột thành `Câu hỏi bằng lời | Thuật toán | Bảo đảm | Bộ nhớ, với số của bài`.
- Chia hàng thành hai nhóm "Trên toàn dòng" và "Trong cửa sổ". Ghi vai sau tên: FM (chính), gộp (cải tiến), AMS và Count-Min (phụ), DGIM (chính), phổ biến (cải tiến).
- Ô bộ nhớ thay số theo ví dụ của bài:
  - FM gộp: "21 hàm, $L=64$: 147 bit";
  - Count-Min: "$\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$: 14 000 bộ đếm";
  - DGIM: "$N=10^9$: 2 130 bit";
  - phổ biến: "$c=10^{-6}$, $\theta=1/2$: dưới $2\cdot10^6$ điểm";
  - AMS: "$s$ cặp (phần tử, bộ đếm)".

  Ô Bảo đảm của Count-Min ghi "không thấp: chắc chắn; thừa nhiều: xác suất $\le\delta$". Ô của phần tử phổ biến ghi "điểm không vượt điểm thật; có thể sót".
- Đổi việc của sinh viên thành: "Chỉ phần nào của mỗi bảo đảm là chắc chắn."

### `s06-03` và H18: vấn đề trung tâm

Vấn đề:
1. **Hai cặp thanh dùng hai thang log khác nhau**, nên độ dài thanh không cho so sánh được.
2. **Bốn đơn vị khác nhau** (MiB, MB, bit, byte).
3. **Câu "trên 400 nghìn lần" không kiểm được bằng mắt.** Thực tế hai tỉ số khác hẳn nhau: khoảng 29 triệu lần và khoảng 470 nghìn lần.
4. **Mặt trang thiếu điều kiện của câu trả lời** (FM cần băm lý tưởng; DGIM thì chắc chắn) và thiếu chữ "mỗi URL". Bỏ "mỗi URL" làm sinh viên quên giới hạn 26,6 GB đã mở mạch 5.

Đề xuất vẽ lại H18:
- một trục ngang log chung theo bit, vạch $10^2$, $10^4$, $10^6$, $10^8$, $10^{10}$;
- bốn thanh: "21 hàm: 147 bit", "DGIM: 2 130 bit", "chính xác: $10^9$ bit" (tức 125 MB), "chính xác: $2^{32}$ bit" (tức 512 MiB);
- hai ngoặc tỉ số "≈ 29 triệu lần" và "≈ 470 nghìn lần";
- tổng cộng 7 phần tử có nhãn.

Đề xuất sửa mặt trang:
- "Số IPv4 khác nhau: 21 hàm băm, 147 bit; với băm lý tưởng, lệch quá 8 lần với xác suất $\le0{,}0029$."
- "Lượt truy cập một URL trong $10^9$ lượt cuối: 266 byte mỗi URL, sai $\le50\%$ chắc chắn."

Việc của sinh viên: "Đọc tỉ số trên hình; mỗi cấu trúc dựa vào giả thiết nào?"

### `s06-04`: câu hỏi tổng hợp

Vấn đề:
1. **Hai yêu cầu (b) và (c) hiểu ngầm hai điều ngược nhau.**
   - (b) chỉ cần Count-Min khi IP được hỏi **tùy ý, sau khi dòng đã chạy**. Nếu IP cho trước thì một bộ đếm là đủ và đúng tuyệt đối.
   - (c) chỉ dùng được DGIM khi IP **cho trước**: chạy DGIM trên dòng bit "yêu cầu có phải của IP này không". Nếu IP tùy ý thì cần một DGIM cho mỗi IP, đúng giới hạn 26,6 GB.

   Sinh viên giỏi sẽ cãi được cả hai đáp án.
2. **Lời giải chỉ ghi tên thuật toán, không có lý do**, và hiện cả ba trong một lượt.
3. **Chỉ dùng ba trên năm cấu trúc**: không có AMS, không có phần tử phổ biến.

Đề xuất:
- Sửa đề:
  - "(b) số yêu cầu của một IP bất kỳ, hỏi sau;"
  - "(c) số yêu cầu của một IP cho trước trong $10^9$ yêu cầu cuối;"
  - tùy chọn: "(d) IP nào đang gửi nhiều gần đây." Câu (d) cần thêm vào lời giải câu hỏi ôn trong ghi chú để giữ nguồn P1.
- Lời giải là bảng `Yêu cầu | Đếm gì | Phạm vi | Thuật toán`, mỗi hàng một fragment:
  - (a) số phần tử khác nhau, toàn dòng, Flajolet–Martin gộp;
  - (b) tần suất, toàn dòng, Count-Min;
  - (c) bit 1 của dòng "yêu cầu của IP này", cửa sổ, DGIM;
  - (d) điểm suy giảm, cửa sổ suy giảm, phần tử phổ biến.
- Chuyển `s06-04` lên trước `s06-02` để sinh viên tự nhớ lại trước khi thấy bảng (xem thứ tự mới bên dưới).

### Trang mới "Năm cấu trúc trong một hình" (H19)

Trang này sửa đúng chỗ hở lớn nhất của phần Kể lại: ý tưởng một câu của từng cấu trúc.

Mô tả hình H19:
- Hai cột tiêu đề "toàn dòng" và "cửa sổ", cùng bố cục với hình cấu trúc chương của ghi chú.
- Năm thẻ, mỗi thẻ một ảnh thu nhỏ của hình đã gặp và một nhãn tối đa 5 âm tiết:
  - FM gộp: H5 (bit 0 cuối), nhãn "đuôi dài nhất · trung vị";
  - AMS: H9 (cung từ vị trí $I$), nhãn "đếm từ $I$ về sau";
  - Count-Min: H10 (ba ô, ô 78 viền đậm), nhãn "lấy ô nhỏ nhất";
  - DGIM: H12 (thùng 1, 1, 2, 4, 4, 8), nhãn "thùng gấp đôi dần";
  - phổ biến: H17 (trọng số theo tuổi), nhãn "điểm giảm theo tuổi".
- Tổng cộng 7 phần tử có nhãn.

Mặt trang chỉ cần một dòng: "Mỗi cấu trúc giữ một bản tóm tắt nhỏ; cột trái đếm cả dòng, cột phải đếm gần đây." Đo lại với trần 30 của trang có hình. Ghi chú diễn giả kể lại thao tác cập nhật và truy vấn của từng cấu trúc.

### `s06-05`: câu hỏi tự kiểm tra

- Câu 2 và câu 3 trùng với hai hàng "Bỏ đi thì" đề xuất cho `s06-01`.
- Câu 1 thiếu "một hàm băm, $L=64$", là điều cần để kiểm $d\le2^L$.

Đề xuất: **gộp `s06-05` vào `s06-01`**. Câu 1 chuyển xuống dòng bài tập về nhà ở `s06-06`, ghi là "câu hỏi ôn 1 cuối chương", có thêm "$L=64$".

### `s06-00` và `s06-06`

Hai trang đạt. Câu lead của `s06-00` nên khớp với trang H19: "năm cấu trúc · giả thiết · bộ nhớ" giữ nguyên là được.

---

## Thứ tự mới và số trang

Thứ tự đề xuất:
1. `s06-00`
2. `s06-03` (vấn đề trung tâm với H18 vẽ lại)
3. `s06-04` (câu hỏi chọn thuật toán, fragment từng hàng)
4. trang mới H19 (ý tưởng của năm cấu trúc, đồng thời giải thích lời giải)
5. `s06-02` (bảng thuật toán, có số)
6. `s06-01` (bảng giả thiết, đã gộp `s06-05`)
7. `s06-06`

Đánh lại `data-slide-id` theo NT-DSFA-16 g.

Nếu khung NT15 bắt buộc hai bảng đứng đầu, giữ thứ tự đó nhưng đặt trang H19 ngay trước `s06-04`, và bỏ cột "Thuật toán" khỏi phần sinh viên nhìn thấy trước khi trả lời.

**Số trang:** thêm 1 (H19) và gộp `s06-05` vào `s06-01` (bớt 1). Mạch 6 vẫn 7 trang, phần giảng vẫn 71 trên trần 72.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6 |

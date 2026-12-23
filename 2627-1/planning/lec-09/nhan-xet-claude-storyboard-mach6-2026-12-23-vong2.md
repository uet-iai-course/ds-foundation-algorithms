# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát lần 2: storyboard mạch 6 "Tổng kết", Bài 09

Báo cáo dựa trên `storyboard-mach.md`, đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md`. Mã trang viết gọn `s06-xx`, tức `lec09-s06-xx`.

---

## Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" của `s06-00` … `s06-06` và hình H18.

### 1. Ý đồ của phần này

Một trang web cần hai con số. Thứ nhất là số địa chỉ IPv4 khác nhau. Thứ hai là một số đếm trong $10^9$ lượt cuối. Nếu đếm chính xác thì tốn $2^{32}$ bit và $10^9$ bit. Bài học trả lời bằng hai cấu trúc chỉ tốn 147 bit và 2 130 bit, đổi lại phải chịu sai số: lệch quá 8 lần với xác suất $\le0{,}0029$, hoặc sai $\le50\%$ chắc chắn (`s06-01`). Phần tổng kết đi theo thứ tự: nêu con số trả lời, cho sinh viên tự chọn thuật toán cho ba yêu cầu (`s06-02`), xếp năm cấu trúc theo phạm vi "toàn dòng" và "cửa sổ" (`s06-03`, `s06-04`), rồi chỉ ra giả thiết nào không được bỏ (`s06-05`).

Chỗ hở:
- "$10^9$ lượt cuối" là lượt gì, và 2 130 bit tính cho một URL hay cho cả trang web: **không rút ra được từ trang chiếu (`s06-01`)**. Vì vậy sinh viên cũng không thấy giới hạn 26,6 GB mở mạch 5.
- Thanh nào trên H18 là cấu trúc nào, thanh nào là "đếm chính xác": nhãn hình chỉ có số ("147 bit", "10^9 bit" …), không có tên. Sinh viên phải ghép số trên hình với dòng chữ. Phần ghép này **không rút ra được trực tiếp từ hình (`s06-01`, H18)**.
- Con số $0{,}0029$ đúng với điều kiện gì (21 hàm, băm lý tưởng): **không rút ra được từ trang chiếu (`s06-01`)**. Con số "21 hàm" chỉ xuất hiện ba trang sau, ở `s06-03`.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Làm gì, từng bước | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| Flajolet–Martin gộp | "đuôi dài nhất, trung vị nhóm" (`s06-03`). Đuôi của cái gì thì **không rút ra được (`s06-03`)**. Chỉ đoán được có băm, nhờ dòng "$h$ cố định" ở `s06-05` | **không rút ra được (`s06-03`)**: không trang nào nói băm từng phần tử, đếm bit 0 cuối, giữ số lớn nhất, trả $2^R$. Thứ tự "trung bình trong nhóm rồi trung vị" cũng không có: "trung vị nhóm" đọc được thành "trung vị của các nhóm" mà không biết trong nhóm làm gì | một phần: `s06-05` nói nếu $h$ không cố định thì "$R$ đo độ dài dòng". Từ đó đoán được rằng phần tử lặp không làm $R$ lớn thêm. Vì sao đuôi dài nhất cho biết số phần tử khác nhau thì **không rút ra được** | 147 bit thay cho $2^{32}$ bit (H18) |
| AMS | "đếm từ vị trí ngẫu nhiên về sau" (`s06-03`) | chọn một vị trí đều (từ "vị trí đều", `s06-05`) rồi đếm phần tử ở vị trí đó từ đấy về sau. Số đếm biến thành ước lượng bằng cách nào thì **không rút ra được (`s06-03`)** | "$\mathbb E[X]=F_2$": $X$ và $F_2$ là gì thì **không rút ra được (`s06-03`)**. AMS không có trong câu hỏi `s06-02`, nên sinh viên không biết nó trả lời yêu cầu nào | **không rút ra được (`s06-02`, `s06-03`)** |
| Count-Min | "ô chung, lấy ô nhỏ nhất" (`s06-03`) | nhiều hàng (từ "hàng độc lập", `s06-05`), mỗi phần tử rơi vào một ô mỗi hàng, ô bị phần tử khác dùng chung, trả ô nhỏ nhất. Bước "cộng 1 vào ô" thì **không rút ra được** | "không thấp: chắc chắn" suy được từ "ô chung": ô chứa đếm của mình cộng đếm của phần tử khác. "$\varepsilon r/\kappa$" đo gì thì **không rút ra được (`s06-03`)** | cho tần suất từng IP (`s06-02`) |
| DGIM | "thùng gấp đôi về quá khứ, đoán nửa thùng biên" (`s06-04`) | truy vấn: cộng các thùng, thùng biên chỉ tính một nửa. Thùng chứa gì (bit 1) và cập nhật thế nào (ba thùng cùng cỡ thì gộp hai thùng cũ nhất) thì **không rút ra được (`s06-04`)** | "sai $\le50\%$, chắc chắn". Vì sao phần đoán nhỏ so với đáp số thì **không rút ra được**. Phản ví dụ "đoán 5 khi thật 2" (`s06-05`) không cho biết số 5 từ đâu ra | đếm trong cửa sổ. Yêu cầu (c) của `s06-02` hỏi số yêu cầu của một IP, tức không phải bit, mà đáp án lại là $y_k$. Bước biến yêu cầu thành bit **không rút ra được (`s06-02`)** |
| Phần tử phổ biến | "trọng số giảm theo tuổi, xóa điểm dưới $\theta$" (`s06-04`) | mỗi phần tử cộng 1 (`s06-05`), điểm giảm dần, xóa điểm dưới ngưỡng. Phép giảm làm gì ở mỗi bước, và $c$ là gì, thì **không rút ra được (`s06-04`)** | "dưới $2\cdot10^6$ điểm" đọc được. Vì sao "có thể sót" thì **không rút ra được (`s06-04`)**, dù đây chính là việc trang giao cho sinh viên | khác DGIM ở đâu (không cần một DGIM cho mỗi phần tử, không có biên cứng): **không rút ra được (`s06-04`)** |

### 3. Từng công thức chính

So với vòng 1, phần lớn công thức đã được thay bằng số, nên phần này ngắn hơn.

- "lệch quá 8 lần, xác suất $\le0{,}0029$" (`s06-01`): kể lại được. Ở `s06-03` cùng bảo đảm đó lại ghi "lệch quá $\lambda$ lần: xác suất nhỏ": $\lambda$ **không rút ra được**, và chữ "nhỏ" yếu hơn con số đã có ở `s06-01`.
- "sai $\le50\%$, chắc chắn" (`s06-01`, `s06-04`): kể lại được.
- $\mathbb E[X]=F_2$ (`s06-03`): $X$, $F_2$ **không rút ra được**.
- "thừa quá $\varepsilon r/\kappa$: xác suất $\le\delta$" với $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$ (`s06-03`): $r$ không được nhắc là độ dài dòng, nên sinh viên không tự tính ra "thừa quá $0{,}001\,r$". Vai của $\kappa$ và $\varepsilon$ **không rút ra được**. 14 000 bộ đếm là $2\,000\times7$: **không rút ra được**.
- "$c=10^{-6}$, $\theta=1/2$: dưới $2\cdot10^6$ điểm" (`s06-04`): đọc được con số, nhưng $c$ và quan hệ $1/(c\theta)$ **không rút ra được**.
- "21 hàm, $L=64$: 147 bit" (`s06-03`): $147=21\cdot7$ và 7 bit đến từ đâu: **không rút ra được**.
- $F_0$, $f_u$, $y_k$ ở `s06-02`: ba ký hiệu này đứng một mình, không có lời nhắc. Sinh viên nhớ bài thì đọc được, người quên thì **không rút ra được (`s06-02`)**.

**Kết luận của phần kể lại.** Bản này tiến bộ rõ. Sinh viên kể được ý đồ, kể được "khi nào dùng cấu trúc nào", và mỗi bảo đảm giờ đi kèm số của bài. Cái còn thiếu là cách từng cấu trúc **chạy**: giữ gì, cập nhật ra sao, trả lời thế nào. Thiếu nữa là **vì sao** cấu trúc sau ra đời từ giới hạn của cấu trúc trước. Cột "Ý tưởng" mới chỉ là nhãn 4–6 từ, đủ gợi nhớ cho người đã học nhưng chưa đủ để dựng lại thuật toán.

---

## Đề xuất vòng 1 đã thực hiện đến đâu

| Đề xuất vòng 1 | Trạng thái | Đánh giá |
|---|---|---|
| Bảng giả thiết đổi cột công thức thành "Bỏ đi thì", hiện theo hàng | **Đã làm** (`s06-05`) | Tốt. Phản ví dụ DGIM "đoán 5 khi thật 2" lấy đúng ghi chú (lời giải câu hỏi tự kiểm tra 2, §4). Vòng 1 nói ghi chú chưa có ví dụ này; tác giả tìm ra là đúng. Quy tắc 4, 6 đã viết thành lời. Còn thiếu: cột kết quả bị bỏ, nên không biết giả thiết bảo vệ bảo đảm nào; thiếu "$G$ là khoảng" của mẹo trung vị và "mỗi phần tử cộng 1" của Count-Min (nhỏ) |
| Gộp trang tự kiểm tra cũ vào bảng giả thiết; câu 1 xuống bài về nhà | **Đã làm** (`s06-05`, `s06-06`) | Tốt |
| H18 vẽ lại trên một trục log chung, hai ngoặc tỷ số | **Đã làm** (`s06-01`) | Tốt về thang. Nhưng nhãn thanh mất tên cấu trúc, và câu khẳng định mới sai nhẹ về số (xem `s06-01` bên dưới) |
| Mặt trang `s06-01` thêm "21 hàm băm", "với băm lý tưởng", "mỗi URL" | **Chưa làm** | Việc của sinh viên ("nêu giả thiết của mỗi câu trả lời") vì thế không có đáp án trên trang |
| Bảng thuật toán: thêm số, chia toàn dòng và cửa sổ, sửa ô bảo đảm Count-Min và phần tử phổ biến, đổi việc của sinh viên | **Đã làm** (`s06-03`, `s06-04`) | Tốt. Tác giả thêm cột "Ý tưởng", vượt đề xuất |
| Ghi vai chính / cải tiến / phụ sau tên thuật toán | **Chưa làm** | Vẫn lệch mục 0, điểm 3 |
| Câu hỏi tổng hợp chuyển lên trước bảng, lời giải hiện theo hàng, có lý do | **Đã làm phần lớn** (`s06-02`) | Lý do chỉ là ký hiệu cộng phạm vi. Lý do quan trọng nhất của (c), "dòng bit ‘yêu cầu của IP này’", có sẵn trong lời giải của ghi chú, nhưng bị bỏ |
| Sửa đề (b) "IP bất kỳ, hỏi sau" và (c) "IP cho trước" | **Không làm** (chủ ý giữ lời ghi chú) | Lỗi nội dung vẫn còn (xem `s06-02`) |
| Câu (d) cho phần tử phổ biến | Không làm | Chấp nhận được, vì vòng 1 ghi là tùy chọn. Nhưng AMS và phần tử phổ biến vẫn vắng mặt trong câu hỏi |
| Trang mới "Năm cấu trúc trong một hình" | **Không làm**, thay bằng cột "Ý tưởng" | Thay thế một phần. Đây là nguyên nhân chính khiến tiêu chí "Hiểu trực quan thuật toán" còn thấp |
| Nhắc ký hiệu (NT9) | Làm gián tiếp: bớt công thức | Còn $F_0$, $f_u$, $y_k$, $F_2$, $X$, $\lambda$, $\varepsilon$, $\kappa$, $\delta$, $r$, $c$, $\theta$, $t$, $h_1$ chưa nhắc |

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có thuật toán mới, nên chỉ kiểm các bước áp được cho mạch tổng kết.

| Điểm kiểm | Kết quả | Trang |
|---|---|---|
| Không đoạn mã trên mặt trang | đạt | cả mạch |
| Ứng dụng nêu một lần, ở mạch 1 | đạt: không nhắc Redis, BigQuery, Flink. IPv4 và $10^9$ lượt là câu hỏi trung tâm, không phải trang ứng dụng | `s06-01`, `s06-02` |
| Không khái niệm mới | đạt | — |
| Fragment chỉ ở trang được phép (NT-DSFA-16 c) | đạt | `s06-02`, `s06-05` |
| Bài tập cuối mạch có lời giải trên mặt trang | đạt về hình thức | `s06-02` |
| Vị trí của bài tập cuối mạch | **lệch có chủ ý**: câu hỏi đứng trước các bảng để sinh viên tự nhớ lại. Lệch này chấp nhận được, với điều kiện lời giải tự đủ lý do mà không cần bảng phía sau. Hiện lời giải chưa tự đủ | `s06-02` |
| Tổng kết theo vai chính, cải tiến, phụ | **lệch**: bảng xếp theo phạm vi, không ghi vai. Sinh viên không thấy gộp ước lượng sửa giới hạn nào của Flajolet–Martin, hay phần tử phổ biến sửa giới hạn nào của DGIM | `s06-03`, `s06-04` |
| Bước "đánh giá": thời gian cùng với bộ nhớ | **lệch**: bảng của ghi chú có cột "Bộ nhớ và thời gian mỗi phần tử" ($q$ phép băm; $t$ phép băm và cộng; khấu hao $O(1)$ lượt gộp; thời gian tỷ lệ số điểm). Bảng của mạch bỏ hẳn phần thời gian | `s06-03`, `s06-04` |
| Nhắc ký hiệu (NT9, quá năm trang nội dung) | **lệch** (xem Kể lại, ý 3) | `s06-02` … `s06-05` |
| Siêu dữ liệu mục tiêu (NT34) | **lệch nhỏ**: `s06-05` có hàng AMS và hàng DGIM nhưng ghi "Mục tiêu: 1, 2, 4, 6", thiếu 3 và 5 | `s06-05` |

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây giữ nguyên 7 trang của mạch 6, nên phần giảng vẫn 72 trên trần 72.

### `s06-01`: vấn đề trung tâm và H18

Vấn đề:
1. **Câu khẳng định sai nhẹ về số.** $10^9/2\,130\approx469\,484$, tức *dưới* 470 nghìn, nên câu "Nhỏ hơn đếm chính xác trên 470 nghìn lần" không đúng. Nên viết "gần 470 nghìn lần" hoặc "trên 460 nghìn lần". Nhãn "≈ 470 nghìn lần" trên hình thì đúng.
2. **Thanh không có tên.** Bốn nhãn chỉ có số, nên hình không tự nói thanh nào là cấu trúc, thanh nào là đếm chính xác, và cặp nào so với cặp nào.
3. **Chữ thiếu điều kiện.** Ba chữ "mỗi URL", "21 hàm" và "băm lý tưởng" vẫn chưa có. Việc của sinh viên hỏi giả thiết nhưng trang không có đáp án.

Đề xuất:
- Mặt trang:
  - "Số IPv4 khác nhau: 21 hàm băm, 147 bit; với băm lý tưởng, lệch quá 8 lần với xác suất $\le0{,}0029$."
  - "Lượt truy cập một URL trong $10^9$ lượt cuối: 2 130 bit mỗi URL, sai $\le50\%$ chắc chắn."
  - "Nhỏ hơn đếm chính xác gần 470 nghìn lần."
- H18 giữ trục log chung theo bit, vạch $10^2$, $10^4$, $10^6$, $10^8$, $10^{10}$, nhưng xếp thành **hai hàng theo bài toán**:
  - hàng trên: thanh ngắn viền đậm "FM: 147 bit", thanh dài nền nhạt "đếm đúng: 2^32 bit", ngoặc nối hai thanh "≈ 29 triệu lần";
  - hàng dưới: thanh "DGIM: 2 130 bit", thanh "đếm đúng: 10^9 bit", ngoặc "≈ 470 nghìn lần".

  Tổng cộng 6 nhãn, không tính số trên trục. Nhãn đặt ở đầu thanh, mỗi nhãn một $x$ khác nhau để tránh `SVGLABEL5`.
- Nếu không muốn trả lời giả thiết ở trang này thì đổi việc của sinh viên thành "Đọc hai tỷ số; đoán giả thiết, đối chiếu ở trang giả thiết".

### `s06-02`: câu hỏi tổng hợp

Vấn đề:
1. **Lời giải (c) bỏ mất bước then chốt.** Lời giải trong ghi chú viết: "số bit 1 trong cửa sổ của dòng bit ‘yêu cầu là của địa chỉ này’: DGIM". Ô "$y_k$, cửa sổ" bỏ đúng câu này. Sinh viên thấy DGIM đếm bit mà yêu cầu thì là IP, nên không hiểu vì sao DGIM áp được.
2. **(b) và (c) vẫn hiểu ngầm hai điều ngược nhau.** (b) chỉ cần Count-Min khi IP được hỏi sau khi dòng đã chạy; nếu IP cho trước thì một bộ đếm là đủ. (c) chỉ dùng được một DGIM khi IP cho trước. Tác giả giữ lời ghi chú cho cột "Yêu cầu", vẫn có cách sửa ở cột lời giải (xem đề xuất).
3. **Cột "Đại lượng" chỉ có ký hiệu**, và câu hỏi chỉ dùng ba trên năm cấu trúc. Sinh viên không phải loại AMS hay phần tử phổ biến, nên không phải phân biệt gì.

Đề xuất. Không sửa cột "Yêu cầu", để giữ lời ghi chú:
- Thêm một dòng dưới hộp câu hỏi: "Chọn trong: Flajolet–Martin gộp, AMS, Count-Min, DGIM, phần tử phổ biến." Dòng này khoảng 8 từ đếm. Nó nhắc tên năm cấu trúc, và biến câu hỏi thành bài phân biệt thật, có hai phương án nhiễu.
- Đổi ô "Đại lượng" sang lời, mỗi hàng vẫn hiện một lượt:
  - (a) "số IP khác nhau ($F_0$), toàn dòng";
  - (b) "tần suất ($f_u$) của IP bất kỳ, hỏi sau, toàn dòng";
  - (c) "bit 1 của dòng ‘yêu cầu của IP này’ ($y_k$), cửa sổ".
- Đo lại với trần 40. Nếu vượt, bỏ ký hiệu trong ngoặc trước.
- Ghi vào mục 12 của storyboard rằng chữ "cho trước" ở câu hỏi ôn 2 của ghi chú cần sửa ở lần cập nhật ghi chú tới. Đây là lỗi của nguồn P1, không phải chuyện văn phong.

### `s06-03` và `s06-04`: hai bảng tổng kết

Vấn đề:
1. Cột "Ý tưởng" là nhãn gợi nhớ, chưa cho biết cấu trúc **giữ gì, cập nhật ra sao, trả gì**. Đây là chỗ hở lớn nhất của phần Kể lại.
2. Không ghi vai (chính, cải tiến, phụ), không nêu cấu trúc này sinh ra để sửa giới hạn nào của cấu trúc trước.
3. Bảo đảm của Flajolet–Martin gộp ("lệch quá $\lambda$ lần: xác suất nhỏ") yếu hơn con số đã có ở `s06-01`. Ô Count-Min dùng $\varepsilon r/\kappa$ không giải thích. Ô AMS dùng $\mathbb E[X]=F_2$ không giải thích.
4. Không có thời gian mỗi phần tử (xem bảng trình tự).
5. Việc của sinh viên ở `s06-04` ("vì sao phần tử phổ biến có thể sót") không có đáp án trên trang.

Đề xuất. Giữ bốn cột, đổi tiêu đề cột thành `Thuật toán (vai) | Giữ gì; trả gì | Bảo đảm | Bộ nhớ, số của bài`.

`s06-03`, toàn dòng:
- **Flajolet–Martin (chính) và gộp (cải tiến)** | băm mỗi phần tử, giữ số bit 0 cuối lớn nhất; trả $2^R$; 21 hàm: trung bình trong nhóm rồi trung vị | lệch quá 8 lần: $\le0{,}0029$ | 21 hàm × 7 bit = 147 bit
- **AMS (phụ: mức lặp $F_2$)** | chọn vị trí đều, đếm phần tử ở đó từ vị trí ấy về sau | kỳ vọng đúng $F_2$ (dòng mười lăm phần tử: 59) | $s$ cặp (phần tử, bộ đếm)
- **Count-Min (phụ: tần suất từng phần tử)** | mỗi hàng một hàm băm, cộng 1 vào ô của phần tử; trả ô nhỏ nhất | không thấp: chắc chắn; thừa quá $0{,}1\%$ độ dài dòng: $\le0{,}01$ | 2 000 ô × 7 hàng = 14 000 bộ đếm

`s06-04`, cửa sổ:
- **DGIM (chính)** | bit 1 gom thành thùng cỡ 1, 2, 4, …; ba thùng cùng cỡ thì gộp hai thùng cũ nhất; trả tổng các thùng mới hơn cộng nửa thùng biên | sai $\le50\%$, chắc chắn | 60 thùng: 2 130 bit mỗi URL
- **Phần tử phổ biến (cải tiến: không cần một DGIM cho mỗi phần tử, không biên cứng)** | mỗi bước nhân mọi điểm với $1-c$, cộng 1 cho phần tử mới, xóa điểm dưới $\theta$ | điểm giữ $\le$ điểm thật, có thể sót | $c=10^{-6}$, $\theta=1/2$: dưới $2\cdot10^6$ điểm
- Thêm một dòng dưới bảng: "**Lưu ý:** điểm bị xóa rồi tạo lại thì mất phần cũ: $\mathrm a$ giữ $3/4$, thật $0{,}768$." Dòng này trả lời đúng việc của sinh viên, bằng ví dụ của mạch 5.

Số đếm: các ô mới dài hơn, dễ vượt trần 60. Thứ tự cắt khi vượt: (1) bỏ phần phân tích bộ nhớ "× 7 bit", "× 7 hàng"; (2) bỏ ví dụ "59" của AMS; (3) rút ngắn nhãn vai. Thời gian mỗi phần tử ghép vào ô bộ nhớ chỉ khi còn chỗ, ví dụ "147 bit; 21 phép băm", "khấu hao một lượt gộp". Nếu không còn chỗ thì đưa vào ghi chú diễn giả và ghi rõ chỗ lệch này ở mục 12.

Tùy chọn trực quan hơn, không thêm trang: thêm một cột hình thu nhỏ, hình mới H20, vì mã H19 đã dùng cho `s07-11`. Mỗi hàng một biểu tượng không chữ, lấy từ hình đã gặp:
- FM: chuỗi `…1000` có ba bit 0 cuối tô `term-a`;
- AMS: dải ô có cung từ một ô viền đậm về bên phải;
- Count-Min: ba hàng ô, ô nhỏ nhất viền đậm;
- DGIM: khung 8, 4, 4, 2, 1, 1, có vạch cắt qua một khung;
- phần tử phổ biến: cột thấp dần về quá khứ, có vạch ngưỡng ngang.

Trước khi làm cần kiểm `deck_lint.py`: trang có hình nhận trần 30 hay vẫn nhận trần 60 nhờ tiêu đề "Bảng tổng kết". Nếu thành trần 30 thì bỏ phương án này.

### `s06-05`: giả thiết không được bỏ

Vấn đề:
1. **Thiếu cột kết quả.** "Flajolet–Martin: $h$ cố định | $R$ đo độ dài dòng" không nói bảo đảm nào hỏng. Tương tự, "sai không giảm" không nói không giảm theo gì.
2. Một số ô cần ngữ cảnh mới đọc được:
   - "93 thay 59": 93 và 59 là gì;
   - "đoán 5 khi thật 2": cấu hình thùng nào;
   - "tăng $t$ vô ích": ký hiệu $t$ chưa xuất hiện ở mạch 6;
   - $h_1$ cũng chưa xuất hiện.
3. Mục tiêu ghi thiếu 3 và 5.

Đề xuất. Ba cột `Bảo đảm | Cần | Bỏ đi thì`, cột cuối vẫn hiện theo hàng, sáu lượt:
- FM: $R$ đếm phần tử khác nhau | $h$ cho cùng giá trị mỗi lần gọi | phần tử lặp được băm lại: $R$ đo độ dài dòng
- trung vị lệch $\le0{,}0029$ | các ước lượng độc lập | mọi ước lượng bằng nhau: thêm hàm không giảm sai
- AMS kỳ vọng đúng | vị trí đều trên cả dòng | chỉ 5 vị trí đầu: kỳ vọng 93, thật 59
- Count-Min thừa nhiều hiếm | các hàng băm độc lập | hai hàng chung một hàm: thêm hàng vô ích
- DGIM sai $\le50\%$ | đủ mọi cỡ nhỏ hơn, cỡ không giảm về quá khứ | thùng 8 cạnh thùng 1: đoán 5, thật 2
- phổ biến ít điểm | mỗi phần tử cộng 1 | trọng số tùy ý: số điểm không bị chặn

Cột "Bảo đảm" cố ý viết ngắn, vì bảo đảm đầy đủ đã có ở `s06-03` và `s06-04`. Đo lại với trần 60. Nếu vượt, rút cột "Cần" trước. Sửa mục tiêu thành "1–6".

### `s06-00` và `s06-06`

- `s06-00` đạt.
- `s06-06`: "09.1–09.6 cuối các mục; 09.7–09.21 … trừ bài đã làm trên lớp" bắt sinh viên tự trừ. Nên ghi thẳng danh sách: "Về nhà: câu hỏi ôn 1; 09.1, 09.3, 09.10, 09.13, 09.14, 09.16–09.21". Danh sách này là 09.1–09.6 trừ các bài cuối mạch 09.2, 09.4, 09.5, 09.6, cộng 09.7–09.21 trừ các bài recitation 09.7, 09.8, 09.9, 09.11, 09.12, 09.15.

---

## Thứ tự trang và số trang

Thứ tự hiện tại hợp lý và nên giữ: `s06-00`, `s06-01` (con số trả lời), `s06-02` (tự chọn thuật toán), `s06-03`, `s06-04` (hai bảng), `s06-05` (giả thiết), `s06-06`. Mọi đề xuất trên chỉ sửa nội dung trang hoặc thêm cột trong trang có sẵn. Không thêm trang, không bỏ trang. Mạch 6 vẫn 7 trang, phần giảng vẫn 72 trên trần 72.

Ưu tiên sửa:
1. Lời giải (c) và cột "Đại lượng" bằng lời ở `s06-02`.
2. Cột "Giữ gì; trả gì" và vai ở `s06-03`, `s06-04`.
3. Tên thanh trên H18 và câu "gần 470 nghìn" ở `s06-01`.
4. Cột "Bảo đảm" ở `s06-05`.

---

## Chấm điểm

Phần Kể lại vẫn còn nhiều chỗ "không rút ra được", nhất là cách từng cấu trúc chạy và nghĩa của $\varepsilon r/\kappa$, $\mathbb E[X]=F_2$. Vì vậy hai tiêu chí đầu và tiêu chí "Liên kết ví dụ–toán" chưa đủ điều kiện lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

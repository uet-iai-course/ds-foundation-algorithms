# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 08, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Báo cáo rà storyboard Bài 08 (vòng 3): kế hoạch chung và mạch truyện cả bài

**Tóm tắt.** Bản vòng 3 sửa tốt các cầu nối giữa mạch (tiêu đề `s01-10`, lead `s04-00`) và các phần "vì sao" của mạch 2 và mạch 4. Chỗ cần sửa trước hết:

- mâu thuẫn giữa "$a=\tau+1$" và xác suất khác nhau ở mạch 3;
- nhãn (2) ở `s05-04` viết sai nghĩa;
- `s03-14` vượt trần;
- vài chỗ đặc tả trong storyboard không khớp nhau.

Mọi đề xuất giữ đúng 72 trang phần giảng.

Tôi đã đọc `storyboard-chung.md` (mục 0–5) và mặt trang cùng hình dự kiến của bảy mạch trong `storyboard-cac-mach.md`, kể cả mục 7–20. Tôi đối chiếu với `ghi-chu.md` (§1.4, §3.1, §4.1–§4.2, Tình huống 08.1) và `nhan-xet-truoc.md`. Mã trang viết gọn `sKK-mm` (đủ là `lec08-sKK-mm`).

Tôi đã tính lại tay các số sau, và tất cả đều khớp:

- $1/29$ và $1/19$ ở `s01-02`;
- bảng $\lvert W_5\rvert$ theo $\omega$ và nhãn H5 với $\omega=9$;
- vết $\tau$ với $G=3$ và sáu thứ tự băm ở `s03-07`;
- vết hồ chứa $j=2,4,1$;
- năm cặp băm của mảng 11 bit (25, 159, 585, 118, 29) và mảng `10100101010`;
- Bài tập 08.6;
- $(10/11)^6$ và $p(2)$ của mảng 11 bit;
- $p(4)$, $p(5)$ ở $\beta=7$ trên `s06-04`.

---

## 1. Kể lại như sinh viên

*Chỉ dựa vào "Mặt trang" và hình dự kiến.*

### 1.1 Ý đồ của bài

Dữ liệu đến thành dòng rất lớn (3,5 TB mỗi ngày), và mỗi bản ghi chỉ đọc được một lần. Vì vậy phải chọn trước một trạng thái nhỏ để giữ lại (`s01-05`, H1). Giá trị lớn nhất hay trung bình chỉ cần vài số. Hai việc của bài thì không có trạng thái cỡ hằng như vậy (`s01-10`):

- đo tỷ lệ lặp của từng người dùng trên một mẫu mà không làm lệch;
- lọc thư theo $10^9$ địa chỉ trong 1 GB, tức 8 bit cho mỗi địa chỉ (`s01-11` … `s01-14`).

Bài đi từ khuôn ba thủ tục sang lấy mẫu (từng bộ, theo khóa, ngưỡng giảm dần, rồi hồ chứa cho câu hỏi theo từng bộ), rồi sang lọc (Bloom, chọn $k$, định cỡ). Bài khép ở `s06-01` bằng hai đáp số có số.

Chỗ còn hổng:

- **Vì sao hai bài toán không có trạng thái cỡ hằng.** Tiêu đề `s01-10` nói "không" và hàng cuối của bảng có "?". Lý do thì chưa có: không biết trước truy vấn nào sẽ được gõ lại nên phải giữ một mẫu bộ; danh sách địa chỉ cần một trạng thái thay cho cả danh sách (ghi chú dòng 227). Lý do này **không rút ra được từ trang chiếu** (`s01-10`). Chỗ hổng đã nhẹ hơn vòng trước: sinh viên biết là "không", chỉ chưa biết vì sao.
- **Bài toán 1 có được giải trọn không.** `s06-01` ghi "giữ trọn khóa người dùng, ngưỡng giảm dần" như một lời giải trọn. Hệ quả của việc An có mặt với 1/3 còn Bình với 1/2 (tỷ lệ lặp trung bình trên mẫu nghiêng về người gõ ít, ghi chú dòng 1573) **không rút ra được từ trang chiếu** (`s03-07`, `s06-01`).
- **Câu hỏi theo từng bộ ở mạch 1.** `s01-15` ghi "mẫu đúng $s$ bộ", nhưng $s$ chưa có nghĩa, và bài toán này chỉ được phát biểu ở `s03-08`. Ở mạch 1 nó **không rút ra được từ trang chiếu** (`s01-15`).

### 1.2 Từng phương pháp, thuật toán

| Phương pháp | Ý tưởng một câu | Chạy thế nào (bằng lời) | Vì sao giải được | Khác cách trước | Chỗ hổng |
|---|---|---|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`) | Giữ một số thay cho cả lịch sử. | Bắt đầu từ âm vô cùng. Mỗi số đến thì so với số đang giữ và giữ số lớn hơn. Khi được hỏi thì đọc số đang giữ. | Số đang giữ luôn là số lớn nhất đã gặp, vì lượt nào cũng so. | Là khuôn ba thủ tục của cả bài. | — |
| Lấy mẫu từng bộ (`s02-01`, `s02-02`) | Tung đồng xu riêng cho từng bộ. | Mỗi bộ được giữ độc lập với 1/10. | Không giải được: cặp “đồ thị” bị tách với 18/100, còn đủ hai lần chỉ 1/100. Cặp bị tách chỉ góp vào mẫu số nên tỷ số tụt. | Cách ngây thơ. | H4 theo đặc tả ở §5 không có $\eta$, nên bước từ $1/100$, $18/100$ sang $\eta^2$, $2\eta(1-\eta)$ phải tự đoán (mục 6). |
| Bảng nhãn (`s02-04`) | Rút một lần cho mỗi người. | Người mới thì rút một số từ 0 đến 9, giữ khi ra 0; người cũ thì tra bảng. | Mỗi người chỉ có một quyết định nên mẫu trọn khóa, nhưng bảng tốn $1{,}6\cdot10^9$ byte. | Quyết định theo khóa thay vì theo bộ. | — |
| LẤY-MẪU-THEO-KHÓA (`s02-05` … `s02-11`) | Hàm băm tính lại nhãn, không cần lưu bảng. | Mỗi bộ: trích khóa, băm, giữ nếu giá trị băm nhỏ hơn $a$. | Cùng khóa thì cùng kết quả so; khóa rơi đều trên $b$ thùng nên có mặt với $a/b$. Ngoài mẫu chỉ cần hạt giống (`s02-09`). | Không lưu bảng; phần ngẫu nhiên nằm ở lần rút $\omega$. | — (bộ nhớ ngoài mẫu đã có) |
| LẤY-MẪU-NGƯỠNG-GIẢM (`s03-01` … `s03-07`) | Vượt kho thì bỏ trọn giá trị băm lớn nhất. | Nhận bộ có giá trị băm ≤ τ. Khi mẫu quá G bộ: tìm giá trị c lớn nhất, bỏ mọi bộ mang c, đặt τ = c − 1 (nhảy qua ô trống), rồi lặp lại. | Mẫu luôn là "mọi bộ có băm ≤ τ", nên trọn khóa và không quá G bộ. | Ngưỡng tự hạ, không cần biết trước số bộ. | `s03-02` và `s03-04` nói "mẫu theo khóa, $a=\tau+1$", còn `s03-07` cho An 2/6, Bình 3/6. Sinh viên sẽ hỏi: mẫu theo khóa thì mỗi khóa có $a/b$, sao lại khác nhau? Lý do (τ cuối do chính các giá trị băm quyết định, nên $a$ không được chọn trước) **không rút ra được từ trang chiếu**. |
| HỒ-CHỨA (`s03-08` … `s03-13`) | Một số rút $j$ gộp hai quyết định: nhận hay không, thay ô nào. | Nạp s phần tử đầu. Với phần tử thứ r: rút j đều trên 1..r; nếu j ≤ s thì thay ô j, không thì bỏ. | Mỗi phần tử có mặt với s/r. Phần tử cũ chỉ bị đẩy ra khi j trúng đúng ô của nó. | So với giữ độc lập (H8, "tràn: 0,32"): cỡ mẫu cố định. So với ngưỡng giảm dần: j rút mới, không băm từ khóa. | — |
| XÂY/KIỂM-TRA-BLOOM (`s04-01` … `s04-08`) | Bit 0 là bằng chứng vắng mặt. | Xây: mỗi khóa của S bật k bit. Kiểm tra: đọc k bit của y; gặp bit 0 thì loại và dừng; đều là 1 thì cho qua. | Bit không bao giờ tắt và hàm băm tất định, nên không có âm giả. Dương giả xảy ra khi các bit của y do khóa khác đặt (H20, `s04-06`). | Thùng chỉ là một bit, không lưu khóa. | Bậc một hàm băm chỉ là một dòng chữ ở `s04-03`, không có hình: rút ra được nhưng không trực quan. |
| CHỌN-K (`s05-01` … `s05-03`, `s05-05`) | Cân hai hiệu ứng ngược chiều. | Tính k*, so p ở hai số nguyên kề, lấy số cho p nhỏ hơn. | p giảm rồi tăng; đáy nằm ở chỗ nửa mảng là bit 1. | Chọn tham số thay vì cố định k. | — |
| ĐỊNH-CỠ-BLOOM (`s05-04` … `s05-07`) | Lật bài toán: cho $p_0$, tìm số bit mỗi khóa. | Làm tròn β* lên, chọn k, kiểm lại; nếu chưa đạt thì tăng β. | β < β* thì không k nào đạt. k nguyên có thể thiếu một chút (chuỗi bốn số ở `s05-06`). | Có vòng lặp vì k phải nguyên. | — |

### 1.3 Công thức chính

| Trang | Công thức | Kể lại bằng lời | Đủ chưa |
|---|---|---|---|
| `s01-02` | $\mu_2/(10\mu_1+19\mu_2)<\mu_2/(\mu_1+\mu_2)$ | Vế (1) là tỷ số đo trên mẫu, vế (2) là tỷ lệ lặp thật của một người; $\mu_1$, $\mu_2$ là số truy vấn gõ một lần, hai lần. | Đủ. Hai số 10 và 19 để đến `s02-02` mới giải thích, chấp nhận được. |
| `s02-02` | Mệnh đề 08.6 | (1) cặp giữ đủ, có ở cả tử và mẫu; (2) truy vấn gõ một lần; (3) cặp bị tách, chỉ có ở mẫu. Vì vậy tỷ số nhỏ hơn tỷ lệ thật. | Đủ cho trực giác. Để thấy vì sao có $\eta^2$ và $2\eta(1-\eta)$ thì cần nhãn $\eta$ trên H4. |
| `s02-06`, `s02-10`, `s02-11` | $W_r$; $a/b$; $ar/b$ | Thùng của khóa so với số thùng giữ; $a$ thùng, mỗi thùng $1/b$; $r$ bộ, mỗi bộ kỳ vọng $a/b$. Bảng theo $\omega$ cho trung bình 2,5. | Đủ. |
| `s03-05`, `s03-12` | bất biến; $\frac sr(1-\frac1{r+1})$ | Mẫu luôn là các bộ dưới vạch τ, khoảng (c, τ] trống. Phần tử cũ ở lại khi có mặt sau r bước và j không trúng ô của nó. | Đủ. |
| `s03-13` | $s+\sum s/i$ và hai cận | Phần nạp hồ cộng phần thay ô; phần tử thứ $i$ được ghi với $s/i$. | Phần chính đủ. Hai cận ln không biết từ đâu ra (tổng $1/i\approx\ln$); chấp nhận được ở mức ý tưởng. |
| `s04-01` | $\binom Nm\ge(N/m)^m>2^n$ | $N=2^{160}$ là số địa chỉ có thể (nhờ nhãn "địa chỉ: 160 bit" của H3). Số tập S nhiều hơn số trạng thái, nên hai tập chung một trạng thái và một tập bị trả sai. | **Đủ (đã sửa).** |
| `s04-09`, `s04-10`, `s04-11` | $q$; $p(k)\le q^k\le p_{FP}$ | Phi tiêu tránh bit c; đường cong lồi nên trung bình nằm trên tiếp tuyến; hai cận sát nhau. | Đủ. |
| `s05-02`, `s05-03` | $p(k)$; $g(\theta)$ | (1) mật độ bit 1, (2) số bit thử; θ là tỷ lệ bit 0; g đối xứng quanh 1/2. | Đủ. |
| `s05-04` | $\beta^*=\log_2(1/p_0)/\ln2$ | (1) số bit thử cần có, mỗi bit lọt 1/2: đúng. (2) đặt dưới $\ln2$ với nhãn "bit mỗi bit thử". Nhưng $\ln2\approx0{,}693=k^*/\beta$ là **số bit thử trên một bit mảng**. Đại lượng "bit mỗi bit thử" là $1/\ln2\approx1{,}4427$, chính là số mà dòng thay số nhân vào. | **Nhãn dẫn sinh viên kể ngược nghĩa** (`s05-04`). |

**Tóm lại**, đây là các chỗ cần sửa trước hết:

1. $a=\tau+1$ mâu thuẫn với xác suất khác nhau (`s03-02`/`s03-07`);
2. hệ quả cho tỷ lệ lặp (`s03-07`, `s06-01`);
3. nhãn (2) của `s05-04`;
4. lý do không có trạng thái cỡ hằng (`s01-10`);
5. câu hỏi theo từng bộ ở `s01-15`;
6. $\eta$ trên H4;
7. bậc một hàm băm (`s04-03`).

---

## 2. Đề xuất vòng trước đã làm đến đâu

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. Tên lỗi về bước bài toán, trang cho một hàm băm | không làm (§20, chờ tác giả) | Chỗ lệch còn nguyên. Mục 5 đưa phương án B chỉ sửa trong mạch 4, không cần quyết định cấu trúc. |
| 2. Đổi chỗ `s04-07` và `s04-08` | không làm, có lý do | Lý do mới hợp lý: NT-DSFA-14 đặt cài đặt trước đánh giá, và ghi chú cũng xếp chi phí (§4.3) trước tính đúng (§4.4). Bất biến "bit chỉ đổi 0 sang 1" đã có từ `s04-04`. Tôi đồng ý giữ nguyên; chỉ cần ghi chỗ lệch nhỏ này vào §12.1 (hiện mới có ở §20). |
| 3. Tiêu đề `s01-10` | **làm tốt** | Có thêm cột "Lượt đọc", đủ bốn đại lượng như bảng mạch. Còn thiếu "vì sao" (1.1). |
| 4. Lead `s04-00` | làm, nhưng sinh lệch mới | Lead nói luôn ý tưởng ("bit 0 chứng minh vắng mặt") trước trang tính chất `s04-01`, nên ý tưởng đứng trước tính chất. |
| 5. Giá của ngưỡng giảm dần | làm một phần | `s03-07` nêu được cơ chế; nhãn H17 "giữ trọn: 1/30 số người" tốt. Hệ quả cho tỷ lệ lặp chưa lên trang; `s06-01` chưa có điều kiện. |
| 6. `s04-01` cho $N$ một nghĩa | **làm tốt** | — |
| 7. Mạch 2: bộ nhớ, ý tưởng chứng minh 08.6 | làm phần lớn | Bộ nhớ làm tốt: `s02-09` khép vòng với `s02-04`, `s02-11` ghi "ngoài mẫu: $h$, $a$, $b$". Chú giải `s02-02` đủ. **H4 có $\eta$**: §19.5 ghi "làm", nhưng đặc tả H4 ở §5 (người vẽ dùng bảng này) vẫn ghi "giữ 1/10", "bỏ 9/10". |
| 8. Câu hỏi theo từng bộ trước khi dùng | làm một phần | `s03-08` tốt. `s01-15` vẫn dùng $s$ chưa định nghĩa và một bài toán chưa phát biểu. |
| 9. Trọn khóa đủ hai nửa | **làm tốt** | H2, `s01-02`, Đầu ra `s01-11`, Lời giải `s01-12`. |
| 10. Lời giải `s05-06` | **làm tốt** | Chuỗi bốn số rất rõ. |
| Mục 6 (chỗ không khớp) | làm gần hết | Còn sót và phát sinh mới: xem mục 6. |

---

## 3. Mạch truyện cả bài

### 3.1 Thứ tự mạch

Thứ tự 1 → 7 vẫn là điểm mạnh. Mỗi mạch nội dung mở bằng một giới hạn có số: $1/29$, $3\cdot10^8>G$, 8 bit mỗi địa chỉ, $p(1)$/$p(6)$/$p(10)$. Hai chỗ thiếu cầu nối của vòng trước (mạch 1 sang hai bài toán, mạch 3 sang 4) nay đã có trên mặt trang.

Còn hai điểm yếu khi nhìn từ phía sinh viên:

1. **Mạch 3 chứa hai bài toán, bài thứ hai không được gieo ở mạch 1.** Ghi chú §1.4 (dòng 264) giới thiệu câu hỏi theo từng bộ ngay ở mục hai bài toán, kèm Dropwizard. Deck chỉ để lại một ô bảng ở `s01-15`. Đây cũng là chỗ có một ý rất đáng nói với sinh viên: lấy mẫu từng bộ ở `s02-01` sai với thống kê theo người dùng nhưng **đúng đơn vị** với câu hỏi theo từng bộ, chỉ có cỡ mẫu là tăng theo $r$ (H8, "tràn: 0,32"). Nói như vậy thì hồ chứa đọc thành "lấy mẫu từng bộ, cỡ cố định", và hàng HỒ-CHỨA (theo bộ) của `s06-02` khớp ngay.
2. **Bài toán 1 khép mà chưa nói giá phải trả** (`s06-01`), như ở 1.1.

### 3.2 Câu hỏi và đầu ra của từng mạch

Câu hỏi của các mạch 1–5 đều tốt: mỗi câu là một bước tính, phương án sai mang một hiểu nhầm thật. Đầu ra mạch 1 nay khớp `s01-10` (bốn đại lượng).

Đầu ra mạch 3 ("không cách nào vừa trọn khóa vừa cùng xác suất") không nằm trên một trang nào của mạch 3. Nó chỉ hiện ra khi đặt cạnh nhau hai hàng của `s06-02`, chấp nhận được.

Một lỗi quy ước: `s04-06` cho dòng "Lời giải:" ở lượt 3 rồi mới hiện khóa 159 ở lượt 4. Điều này trái với §2 ("Lời giải là fragment cuối").

### 3.3 Liên kết giữa các mạch

| Liên kết | Trên mặt trang | Nhận xét |
|---|---|---|
| 1 → 2 | `s01-10`, `s01-12`, `s02-00`, `s02-01` | tốt; thiếu "vì sao" ở `s01-10` |
| 2 → 3 | `s02-11`, `s03-01` (H6) | tốt |
| 3 → 4 | lead `s04-00` | đã có, nhưng lộ ý tưởng trước tính chất |
| 4 → 5 | `s04-11`, `s05-01` | tốt |
| 5 → 6 | `s06-01`, H17 | tốt về số; thiếu điều kiện "người gõ nhiều dễ vắng" |
| 6 → 7 | lead `s07-00` | tốt |

---

## 4. Kiểm trình tự NT-DSFA-14 (mọi chỗ lệch)

| Thuật toán (vòng) | Có đủ | Chỗ lệch |
|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT (phụ, rút gọn) | bài toán `s01-06`, ý tưởng và listing `s01-08`, chạy tay `s01-09` (có bất biến), chi phí `s01-10` | Không lệch. Không có bài tập cuối mạch, đã ghi ở §12.1. |
| Bài toán 1, LẤY-MẪU-THEO-KHÓA (chính, đầy đủ) | bài toán `s01-11`, ví dụ `s01-12`, ứng dụng `s01-15`, tính chất `s02-01` … `s02-03`, ý tưởng `s02-04` … `s02-06`, listing `s02-07`, chạy tay `s02-08`, cài đặt `s02-09`, bất biến `s02-10`, chi phí và bộ nhớ `s02-11`, bài tập `s02-12` | (a) Mệnh đề 08.6 là kết quả chính nhưng không có ý tưởng chứng minh riêng (NT6). Cây H4 gánh được vai này nếu mang $\eta$. Đặc tả hiện chưa mang. (b) "Tốt nhất 0 bộ" không nêu: nhẹ. |
| LẤY-MẪU-NGƯỠNG-GIẢM (cải tiến, rút gọn) | giới hạn `s03-01`, ý tưởng `s03-02`, listing `s03-03`, chạy tay `s03-04`, bất biến `s03-05`, chi phí và bộ nhớ $G+1$ `s03-06`, giới hạn `s03-07` | Không lệch bước. Có mâu thuẫn nội dung giữa $a=\tau+1$ và xác suất khác nhau (1.2). |
| HỒ-CHỨA (cải tiến, gần đầy đủ) | bài toán và định nghĩa `s03-08`, ý tưởng `s03-09`, listing `s03-10`, chạy tay `s03-11`, chứng minh `s03-12`, chi phí và $s$ ô `s03-13`, bài tập `s03-14` | (a) **Ứng dụng đứng trước bài toán**, và ở `s01-15` dùng $s$ chưa định nghĩa. (b) Xấu nhất $r$ lần ghi chỉ có ở ghi chú diễn giả: chấp nhận với vòng rút gọn. |
| Bài toán 2, BLOOM (chính, đầy đủ) | bài toán `s01-13`, ví dụ `s01-14`, ứng dụng `s01-15`, tính chất `s04-01`, tên lỗi `s04-02`, ý tưởng và định nghĩa `s04-03`, listing `s04-04`, chạy tay `s04-05`, `s04-06`, cài đặt và chi phí `s04-07`, tính đúng `s04-08`, xác suất `s04-09` … `s04-11`, bài tập `s04-12` | (a) Tên lỗi thuộc bước bài toán nhưng đứng sau tính chất. (b) Ý tưởng chưa đi từ một hàm băm lên $k$ hàm băm: bậc một chỉ có một dòng. (c) Chi phí đứng trước tính đúng: theo đúng thứ tự của ghi chú, chấp nhận, nhưng cần ghi §12.1. (d) Lead `s04-00` đưa ý tưởng lên trước tính chất (mới). |
| CHỌN-K, ĐỊNH-CỠ-BLOOM (cải tiến, rút gọn) | giới hạn `s05-01`, định lý và chứng minh `s05-02`, `s05-03`, mệnh đề `s05-04`, listing có ý tưởng và chi phí `s05-05`, chạy tay `s05-06`, tính đúng `s05-07`, bài tập `s05-08` | Không lệch. |
| Chạy tay hiện dần | `s01-09`, `s02-08`, `s03-04`, `s03-11`, `s04-05`, `s04-06`, `s05-06` | Đủ, mỗi trang ngay sau listing của nó. Lỗi thứ tự fragment ở `s04-06` (3.2). |
| Không mã trên trang; ứng dụng một lần ở mạch 1 | toàn deck; `s01-15` | Đúng. Xem lệch (a) của HỒ-CHỨA. |

---

## 5. Đề xuất (theo thứ tự ưu tiên; không đề xuất nào thêm trang, phần giảng giữ 72)

**1. Hòa giải "$a=\tau+1$" với xác suất khác nhau, và nói giá phải trả.**

- `s03-07`: đổi tiêu đề thành **"Khóa nhiều bộ dễ bị bỏ: tỷ lệ lặp nghiêng về người gõ ít"**. Tiêu đề không được đếm; ý này có trong ghi chú, Tình huống 08.1.
- `s03-07`, dòng Kết luận: "**Kết luận:** $\tau$ cuối do chính các giá trị băm quyết định: An ($G$ bộ) còn khi $A$ nhỏ nhất, $2/6$; Bình, Chi $3/6$." Số chữ gần như cũ (39–40/40), vì bảng đã chở phần "Bình, Chi còn khi băm nhỏ hơn $A$".
- `s06-01`, dòng 1: "Tỷ lệ lặp: ngưỡng giảm dần trên khóa người dùng; người gõ nhiều dễ vắng." Bù số chữ ở dòng 2: "Lọc thư: chỉ bit, Bloom $k=6$; không loại nhầm." Giữ trong khoảng 30/30.

**2. Sửa nhãn (2) ở `s05-04`.** Viết công thức thành tích để khớp dòng thay số $6{,}644\cdot1{,}4427$:

$\beta^*=\underbrace{\log_2(1/p_0)}_{(1)}\cdot\underbrace{1/\ln2}_{(2)}=\dfrac{\ln(1/p_0)}{(\ln2)^2}$

Chú giải: "(1) số bit thử, mỗi bit lọt 1/2 · (2) bit mảng cho mỗi bit thử". Sửa theo ở bảng công thức trung tâm, mục 4.

**3. Bloom: bậc một hàm băm trước bậc $k$ hàm băm.**

- **Phương án B** (chỉ sửa trong mạch 4, không cần tác giả quyết cấu trúc; khuyên làm ngay):
  - `s04-02` đổi tiêu đề thành **"Một hàm băm chỉ sinh dương giả"**;
  - giữ bảng 2×2 (24) và thêm dòng "Một hàm băm: bit 0 thì chắc vắng; $10^9$ bit 1 trên $8\cdot10^9$: dương giả $\le1/8$." Khoảng 38–40/40, trang không hình;
  - `s04-03` bỏ dòng "$k=1$: …", thay bằng "Muốn lọt ít hơn: khóa lạ phải trúng cả $k$ bit 1." Số chữ như cũ, 28/30;
  - chỗ lệch "tên lỗi sau tính chất" còn lại thì ghi vào §12.1.
- **Phương án A** (khi tác giả đồng ý; xóa hẳn chỗ lệch):
  - cột "Trả sai" của `s01-14` mang tên lỗi: "dương giả (false positive): tra đĩa, được" ở hai hàng, "âm giả (false negative): mất thư, cấm" ở hàng 159. Khoảng 40/40; nếu vượt thì dời tên tiếng Anh sang `s04-02`;
  - `s04-02` thành trang "Một hàm băm: bit 0 chứng minh vắng mặt", có hình H22:
    - mảng 16 ô; hai khóa $v_1$, $v_2\in S$ mỗi khóa tô một ô;
    - $y_1$ rơi vào ô 0, nhãn "y₁: loại đúng";
    - $y_2$ rơi vào ô của $v_2$, nhãn "y₂: dương giả";
    - góc khung ghi "2 trên 16" (cùng tỷ lệ $1/8$ của lọc thư); 5 nhãn.
  - Mặt trang: "Mỗi khóa của $S$ đặt bit $h(v)$; khóa hỏi đọc bit $h(y)$." "$10^9$ bit 1 trên $8\cdot10^9$: khóa lạ lọt $\le1/8$; không âm giả." Khoảng 26/30. Bảng 2×2 bỏ, vì tên đã có ở `s01-14`.

**4. Gieo câu hỏi theo từng bộ ở `s01-15`.** Hàng Dropwizard thành "Dropwizard | theo bộ, cỡ cố định | số đo | tính phân vị"; ô "Bài toán" của OpenTelemetry thành "theo khóa". Số chữ gần như không đổi (40/40), và $s$ không còn xuất hiện trước định nghĩa. Ghi chú diễn giả `s03-08` nối lại: lấy mẫu từng bộ đúng đơn vị cho câu hỏi này, chỉ có cỡ mẫu là tràn (H8).

**5. Lead `s04-00` không lộ ý tưởng.** "Quay lại lọc thư, 8 bit mỗi địa chỉ: không tránh được sai, nên chỉ cho phép cho qua nhầm." (20 âm tiết.) Ý "bit 0" để `s04-02`/`s04-03` mở.

**6. Lý do ở `s01-10`.** Tách hàng cuối thành hai hàng: "tỷ lệ lặp | mẫu: ? | ? | 1 | ?" và "lọc thư | thay $S$: ? | ? | 1 | ?". Thêm khoảng 2 chữ, lên khoảng 38/40. Sinh viên thấy được loại trạng thái cần giữ (một mẫu bộ; một vật thay cho danh sách), tức lý do của ghi chú dòng 227.

**7. H4 mang $\eta$** (không tốn chữ):

- hai nhánh tầng 1 ghi "giữ: η", "bỏ: 1 − η";
- bốn lá ghi "η²", "η(1−η)", "η(1−η)", "(1−η)²" cạnh số;
- bỏ nhãn trên nhánh tầng 2 để giữ ≤ 7 phần tử có nhãn. Đặc tả hiện đã vượt 7: hai nhãn tầng, nhãn nhánh, bốn lá, hai nhãn phụ.

Có hình này, `s02-02` có ý tưởng chứng minh nhìn thấy được.

**8. `s03-14` về trần 40** (mục 6): "**Lời giải:** mọi tập 100 vị trí đồng khả năng:" thay dòng hiện có. Tên "Mệnh đề 08.18" chuyển xuống ghi chú diễn giả. Tiết kiệm khoảng 5 chữ, về khoảng 40.

**9. `s04-06`:** lượt 3 hiện khóa 159, lượt 4 hiện "Lời giải:". Lời giải có thể thêm "159 cũng cho qua: chỉ đĩa phân biệt" nếu còn chỗ. Sửa theo ở bảng mạch hàng 4 và §8.

**10.** (Tùy chọn) Chú giải `s03-13`: "(2) thay ô; tổng $1/i\approx\ln$".

**Cân đối trang:** không đề xuất nào thêm hay bỏ trang. Phương án A của đề xuất 3 chỉ đổi nội dung `s04-02`. Mạch 1 vẫn 15 trang, mạch 4 vẫn 13, phần giảng 72.

---

## 6. Chỗ không khớp bên trong storyboard

- **Fragment:** §0 điểm 5, §2 ("Fragment ngoài trang ▶ … Không trang nào khác dùng fragment") và §11 (`STRUCT`) chỉ nêu `s01-12`, `s06-04`. Nhưng `s01-06`, `s01-14` đã có fragment từ vòng 2.
- **`s03-14` vượt trần:** §10 ghi trần 60. Theo quy tắc ở §2, trang "Bài tập …" **có** "Lời giải:" chỉ có trần 40 (như `s02-12`, `s04-12`, `s05-08`), nên 45 là vượt. §17.3 còn ghi "trang ở 40/40".
- **H4:** §19.5 ghi đã thêm $\eta$, nhưng đặc tả ở §5 không có; số phần tử có nhãn cũng vượt 7.
- **`s04-06`:** thứ tự fragment trái với §2 (Lời giải không phải fragment cuối).
- **Nhãn hình ở trường "Hình" chưa cập nhật:** `s01-07` còn tách "trạng thái" và "vài từ" (§5 H1 đã gộp); `s01-13` còn tách "bộ nhớ: 1 GB" và "8·10⁹ bit" (§5 H3 đã gộp thành "1 GB = 8·10⁹ bit").
- **§4:** chú giải `s02-06` thiếu "trên $b$ thùng" so với mặt trang. `s05-04` cần sửa theo đề xuất 2.
- **Thuật ngữ:** `s06-03` ghi "(1) tỷ lệ bit 1", còn mục 3 và `s05-02` dùng "mật độ bit 1".
- **§0 điểm 11:** câu đếm hình chồng nhiều lớp ("20 trang … thành 21 trang có hình, 30 tệp"); nên viết lại một số cuối: 21 hình, 21 trang, 30 tệp.
- **§12.1:** thiếu dòng "mạch 4: chi phí (`s04-07`) trước tính đúng (`s04-08`), theo thứ tự §4.3–§4.4 của ghi chú".

---

## 7. Chấm điểm

Bản vòng 3 sửa tốt các cầu nối giữa mạch (tiêu đề `s01-10`, lead `s04-00`), các chỗ "vì sao" của mạch 2 (bộ nhớ ngoài mẫu) và mạch 4 ($N$ ở `s04-01`), cùng lời giải `s05-06`. "Mạch dẫn dắt" lên 9.

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" còn dưới 9, vì mục Kể lại còn chỗ không rút ra được:

- lý do ở `s01-10`;
- hệ quả ở `s03-07`/`s06-01`;
- mâu thuẫn $a=\tau+1$ ở `s03-02`/`s03-07`;
- câu hỏi theo từng bộ ở `s01-15`.

"Liên kết ví dụ–toán" dưới 9 vì ý 3 bị nhãn sai ở `s05-04` dẫn kể ngược nghĩa. "Cân bằng trực giác–chứng minh" còn thiếu ý tưởng chứng minh nhìn thấy được của Mệnh đề 08.6 (H4 chưa có $\eta$). "Trực quan hóa" giữ 8,5: bậc một hàm băm chưa có hình, H4 vượt số nhãn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

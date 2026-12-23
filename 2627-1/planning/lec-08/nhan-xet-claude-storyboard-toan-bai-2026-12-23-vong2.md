# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `1985b98` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Báo cáo rà storyboard Bài 08 (vòng 2): kế hoạch chung và mạch truyện cả bài

Tôi đã đọc `storyboard-chung.md` (mục 0–5), mặt trang và hình dự kiến của bảy mạch trong `storyboard-cac-mach.md` (kể cả mục 7–18), đối chiếu với `ghi-chu.md` và `nhan-xet-truoc.md`. Mã trang viết gọn `sKK-mm` (đủ là `lec08-sKK-mm`). Tôi đã tính lại các số trên mặt trang có chạy tay hay dòng thay số: $1/29$, bảng $\lvert W_5\rvert$ theo $\omega$, sáu thứ tự băm, vết $\tau$, vết hồ chứa, năm cặp băm của mảng 11 bit, Bài tập 08.6, $p(k)$ ở $\beta=7,8,9$, $\beta^*$. Mọi số đều khớp.

---

## 1. Kể lại như sinh viên

*Chỉ dựa vào "Mặt trang" và hình dự kiến.*

### 1.1 Ý đồ của bài

Dữ liệu đến thành dòng, mỗi bản ghi chỉ đọc được một lần, khi nó đến (`s01-05`, H1 ở `s01-07`). Vì vậy phải chọn trước một trạng thái nhỏ để giữ lại. Bài có hai việc:

- đo tỷ lệ lặp, tức phần truy vấn được gõ lại trong số truy vấn khác nhau (`s01-02`, H2), trên một mẫu mà không làm lệch;
- lọc thư theo $10^9$ địa chỉ với 1 GB bộ nhớ, tức 8 bit cho mỗi địa chỉ 160 bit (`s01-13`, H3).

Bài đi từ khuôn ba thủ tục (giá trị lớn nhất) sang bài toán lấy mẫu: từng bộ, rồi theo khóa, rồi ngưỡng giảm dần; hồ chứa phục vụ câu hỏi theo từng bộ. Sau đó là bài toán lọc: bộ lọc Bloom, rồi chọn $k$ và số bit. Bài kết bằng hai đáp số có số ở `s06-01`.

Chỗ còn hổng:

- Vì sao rời ba câu hỏi về dòng cảm biến để sang hai bài toán, tức vì sao hai bài toán này không có trạng thái cỡ hằng cho câu trả lời đúng: **không rút ra được từ trang chiếu** (`s01-10` → `s01-11`). Câu nối của ghi chú §1.4 (dòng 227) vẫn chỉ nằm ở ghi chú diễn giả.
- Tỷ lệ lặp "của ai": chú giải `s01-02` không nói "của một người dùng", còn `s01-12` lại tính "của An". Đoán được, nhưng chỉ **rút ra được một nửa** (`s01-02`, `s01-05`).
- Đáp số cho tỷ lệ lặp ở `s06-01` là ngưỡng giảm dần, khóa người dùng. Hệ quả của "khác xác suất" (người gõ nhiều dễ vắng, nên tỷ lệ lặp trung bình nghiêng về người gõ ít; ghi chú dòng 1573) thì **không rút ra được từ trang chiếu** (`s03-07`, `s06-01`). Sinh viên dễ tưởng bài toán 1 đã giải trọn.

### 1.2 Từng phương pháp, thuật toán

| Phương pháp | Ý tưởng một câu | Chạy thế nào (bằng lời) | Vì sao giải được | Khác cách trước | Chỗ hổng |
|---|---|---|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`) | Giữ một số thay cho cả lịch sử. | Bắt đầu từ âm vô cùng. Mỗi số đến thì so với số đang giữ và giữ số lớn hơn. Khi được hỏi thì đọc số đang giữ. | Bất biến: số giữ là số lớn nhất đã gặp, vì mỗi lượt đều so. | Là khuôn ba thủ tục của cả bài. | — |
| Lấy mẫu từng bộ (`s02-01`, `s02-02`) | Tung đồng xu riêng cho từng bộ. | Mỗi bộ được giữ độc lập với $1/10$. | Không giải được: cặp "đồ thị" bị tách với xác suất 18/100, còn đủ hai lần chỉ 1/100. | Cách ngây thơ. | Vì sao dấu "<" luôn đúng với mọi $\eta$ thì chỉ có dòng "Cặp bị tách làm lệch" (xem 1.3). |
| Bảng nhãn (`s02-04`) | Rút một lần cho mỗi người. | Người mới thì rút một số 0–9, giữ khi ra 0; gặp lại thì tra bảng. | Mỗi người chỉ có một quyết định, nên mẫu trọn khóa. | Quyết định theo khóa thay vì theo bộ. | — (cột "ω = 3 (bảng nhãn)" ở `s02-05` nối được sang hàm băm) |
| LẤY-MẪU-THEO-KHÓA (`s02-05`–`s02-11`) | Hàm băm rút một lần tính lại nhãn, không cần lưu. | Mỗi bộ: trích khóa, băm, giữ nếu giá trị băm nhỏ hơn $a$. | Cùng khóa thì cùng kết quả so; mỗi khóa đều trên $b$ thùng nên có mặt với $a/b$. | Không lưu bảng; ngẫu nhiên nằm ở lần rút $\omega$. | Bộ nhớ ngoài mẫu (chỉ hạt giống, thay cho $1{,}6\cdot10^9$ byte) **không được nói trên trang nào** sau `s02-04`; `s02-11` chỉ có cỡ mẫu. |
| LẤY-MẪU-NGƯỠNG-GIẢM (`s03-01`–`s03-07`) | Vượt kho thì bỏ trọn giá trị băm lớn nhất. | Nhận bộ nếu giá trị băm ≤ τ. Nếu mẫu quá G bộ: tìm giá trị lớn nhất c, bỏ mọi bộ mang c, đặt τ = c − 1, lặp lại. | Mẫu luôn là "mọi bộ có giá trị băm ≤ τ", nên trọn khóa và ≤ G. | Ngưỡng tự hạ, không cần biết trước số bộ. | Cơ chế đọc bảng `s03-07` ("giữ các khóa băm nhỏ, cộng dồn tới khi vượt G") phải ghép từ `s03-05`. **Rút ra được một nửa.** |
| HỒ-CHỨA (`s03-08`–`s03-13`) | Một số rút $j$ gộp hai quyết định: nhận hay không, thay ô nào. | Nạp s phần tử đầu. Với phần tử thứ r: rút j đều trên 1..r; j ≤ s thì thay ô j, ngược lại bỏ. | Mỗi phần tử có mặt với s/r. Phần tử cũ chỉ bị đẩy khi j trúng đúng ô của nó. | Chọn theo vị trí, không theo khóa; phần tử đã giữ có thể bị thay. | "Trung vị độ dài" của gì (độ dài truy vấn) không ghi (`s03-08`). |
| XÂY/KIỂM-TRA-BLOOM (`s04-01`–`s04-08`) | Bit 0 là bằng chứng vắng mặt. | Xây: mỗi khóa của S bật k bit. Kiểm tra: đọc k bit của y; gặp bit 0 thì loại, đều là 1 thì cho qua. | Bit không bao giờ tắt và hàm băm tất định, nên không có âm giả. | Thùng chỉ là một bit, không lưu khóa. | Bước một hàm băm chỉ còn một dòng ở `s04-03`, không hình. Vì sao "phải sai" thì $N$ ở `s04-01` không có nghĩa trên trang. |
| CHỌN-K (`s05-01`–`s05-05`) | Cân hai hiệu ứng: thêm bit phải là 1, và mảng đầy hơn. | Tính $k^*=\beta\ln2$, so hai số nguyên kề, lấy số cho p nhỏ hơn. | p giảm rồi tăng (`s05-02`), nên số nguyên tốt nhất nằm cạnh $k^*$. | Chọn tham số thay vì cố định k. | — |
| ĐỊNH-CỠ-BLOOM (`s05-04`–`s05-07`) | Lật bài toán: cho $p_0$, tìm số bit mỗi khóa. | Làm tròn $\beta^*$ lên, chọn k, kiểm lại với k nguyên; chưa đạt thì tăng β. | $\beta<\beta^*$ thì không k nào đạt; k nguyên có thể thiếu một chút, nên cần vòng lặp. | Có vòng lặp vì k phải nguyên. | Câu lời giải `s05-06` "k thực đạt 0,02142" thiếu "ở β = 8", đọc dễ nhầm. |

### 1.3 Công thức chính

| Trang | Công thức | Kể lại bằng lời | Đủ chưa |
|---|---|---|---|
| `s01-02` | $\mu_2/(10\mu_1+19\mu_2)<\mu_2/(\mu_1+\mu_2)$ | Vế (1) là tỷ số đo trên mẫu, vế (2) là tỷ lệ lặp thật; μ₁, μ₂ là số truy vấn gõ một, hai lần. | Đủ (đã sửa). Thiếu "của một người". |
| `s02-02` | Mệnh đề 08.6 | (1) truy vấn còn đủ hai lần, (2) truy vấn gõ một lần, (3) cặp bị tách. Tử chỉ đếm (1), mẫu đếm cả ba, nên tỷ số nhỏ hơn. | Đủ cho trực giác. Lý do mỗi số hạng là $\eta^2$, $\eta$, $2\eta(1-\eta)$ phải tự nối với cây H4, mà H4 chỉ ghi số $1/100$, $9/100$, không ghi $\eta$. |
| `s02-06`, `s02-10`, `s02-11` | $W_r$; $\Pr=a/b$; $\mathbb E\lvert W_r\rvert=ar/b$ | Thùng của khóa so với số thùng giữ; a thùng, mỗi thùng 1/b; r bộ, mỗi bộ kỳ vọng a/b; bảng theo ω cho trung bình 2,5, một lần chạy từ 1 đến 4. | Đủ. |
| `s03-05` | $W=\{h\le\tau\}$, $\lvert W\rvert\le G$ | Mẫu luôn là các bộ dưới vạch τ; khoảng (c, τ] trống nên hạ vạch không làm mất bộ nào ở dưới. | Đủ. |
| `s03-12` | $\frac sr(1-\frac1{r+1})=\frac s{r+1}$ | (1) có mặt sau r bước; (2) không bị thay, vì chỉ đúng một giá trị j trong r + 1 giá trị đẩy nó ra; phần tử mới vào với s/(r+1). | **Đủ (đã sửa tốt).** |
| `s03-13` | $s+\sum s/i$ và hai cận | Phần nạp hồ cộng phần thay ô; phần tử thứ i được ghi với s/i; thay số trên vết hai ô: 3,57. | Phần chính đủ; hai cận ln thì chấp nhận được. |
| `s04-01` | $\binom Nm\ge(N/m)^m\approx2^{1{,}3\cdot10^{11}}>2^{n}$ | Số tập S có thể nhiều hơn số trạng thái n bit, nên hai tập chung một trạng thái. | $N$ là gì: **không rút ra được từ trang chiếu**. Bước "nhiều tập hơn trạng thái" phải tự đoán từ dòng sau. |
| `s04-09` | $(1-1/n)^{km}$, $q$ | Mỗi phi tiêu tránh bit c với 1 − 1/n; có km phi tiêu; mảng 11 bit có kỳ vọng 4,79 bit 1, hình có 5. | Đủ. |
| `s04-10`, `s04-11` | $p(k)\le q^k\le p_{FP}=\mathbb E[(X/n)^k]$ | Xác suất thật là trung bình của $(X/11)^2$ trên các mảng có thể; đường cong lồi nên trung bình nằm trên giá trị tại $\mathbb E[X]$ (H14); $1-1/n\le e^{-1/n}$ cho dấu ≤ đầu. | **Đủ (H14 mới chở được lý do).** |
| `s05-02`, `s05-03` | $p(k)=(1-e^{-k/\beta})^k$; $g(\theta)$ | (1) mật độ bit 1, (2) số bit phải bằng 1; θ là tỷ lệ bit 0; đổi vai bit 0 và bit 1 thì g không đổi, nên đỉnh ở 1/2. | **Đủ (đã sửa).** |
| `s05-04` | $\beta^*=\ln(1/p_0)/(\ln2)^2$ | Cần $\log_2(1/p_0)$ bit thử, mỗi bit lọt 1/2; mỗi khóa cho $\ln2$ bit thử trên một bit mảng. | **Đủ (đã sửa).** |

**Tóm lại:** so với vòng trước, phần "vì sao" của các bước đã kể lại được gần hết ($1/(r+1)$, θ, $p_{FP}\ge q^k$, $\beta^*$). Còn sáu chỗ hổng, đây là chỗ cần sửa trước hết:

1. câu nối từ ba câu hỏi cảm biến sang hai bài toán (`s01-10`/`s01-11`);
2. hệ quả của "khác xác suất" (`s03-07`, `s06-01`);
3. $N$ và phép đếm ở `s04-01`;
4. bộ nhớ ngoài mẫu của mẫu theo khóa;
5. câu hỏi "theo từng bộ" ở `s03-08` và `s01-15`;
6. bước một hàm băm của Bloom.

---

## 2. Đề xuất vòng trước đã làm đến đâu

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. Kịch bản và định nghĩa tỷ lệ lặp (`s01-05`, H2, `s01-11`, `s01-02`) | làm một phần | `s01-02` **tốt**: nhãn (1) trên mẫu, (2) tỷ lệ lặp, nghĩa μ, dòng $1/29<1/2$. H2 làm khác đề xuất ("khóa: người dùng", "trọn khóa: đủ ba bộ", "chỉ lưu 1/10"): cho được nửa "có đủ", thiếu nửa "hay vắng hẳn". `s01-05` chưa nói máy tìm kiếm, người dùng. `s01-11` "Đầu ra:" giữ nguyên. |
| 2. Bloom: một hàm băm rồi k hàm băm; gộp tên lỗi vào `s01-14` | làm một phần | Tên lỗi đổi lên trước định nghĩa nhưng vẫn ở mạch 4 (`s04-02`), sau tính chất. Bước một hàm băm chỉ còn một dòng ở `s04-03`. H20 vẽ lại với $v_1$, $v_2$: **tốt**, thấy nguồn của dương giả. `s04-01` thêm phép đếm: làm. Cầu nối ở `s04-00`: chưa làm. |
| 3. `s01-15` nói rõ vai | làm một phần | Có cột "Quyết định". Hàng Dropwizard ("mẫu cỡ cố định", "giữ số đo nào") vẫn chưa cho thấy vai trò (tính phân vị), và dùng tên một bài toán chưa được phát biểu. |
| 4. `s03-08` đơn vị đổi, định nghĩa lên trước | làm | Định nghĩa 08.15 lên `s03-08`, H8 vẽ lại có "tràn: 0,32". Còn thiếu "truy vấn" sau "trung vị độ dài". |
| 5. `s03-07` hình sáu thứ tự | làm khác đề xuất | Bảng bốn hàng gom sáu thứ tự: kiểm được từng hàng, nhưng chưa nêu quy tắc "cộng dồn từ băm nhỏ". Lý do không vẽ hình (quá nhãn) hợp lý. |
| 6. `s03-12` cho thấy $1/(r+1)$ | **làm tốt** | Dòng cơ sở và phần tử mới, "Trực quan. Chỉ j bằng ô của $x_i$ đẩy nó ra." |
| 7. Mạch 2: bộ nhớ, độ dao động, chứng minh | làm một phần | Bảng $\lvert W_5\rvert$ theo ω: **rất tốt**. Cột $h_3$ ở `s02-04` không làm, nhưng tiêu đề cột "ω = 3 (bảng nhãn)" ở `s02-05` thay được. **Bộ nhớ không làm**: §17 ghi "bộ nhớ ở `s02-11`", nhưng mặt trang `s02-11` không có. Dòng "Chứng minh.": chọn sửa §4, nhưng §4 chưa đồng bộ hết (mục 6). |
| 8. Mạch 5: θ, chuỗi $\beta^*$, chi phí | **làm đủ** | H16, `s05-04`, dòng chi phí `s05-05`. |
| 9. Đổi chỗ `s04-07`, `s04-08`; H11 | làm một phần | H11 có dải chữ số, vị trí lẻ và chẵn: tốt. Không đổi chỗ, lý do ghi "tách cần thêm một trang". Lý do này không khớp với đề xuất: đề xuất chỉ đổi thứ tự hai trang, không tách trang. |
| 10. Câu nối `s01-10` | không làm (đưa vào ghi chú diễn giả) | Ghi chú diễn giả không có trên trang sinh viên đọc lại, nên chỗ hổng 1.1 còn nguyên. Mục 5 (đề xuất 3) có cách làm không tốn chữ. |
| §5 bốn chỗ không khớp | làm | Đã sửa cả bốn, nhưng phát sinh chỗ không khớp mới (mục 6). |

---

## 3. Mạch truyện cả bài

### 3.1 Thứ tự mạch

Thứ tự 1 → 2 → 3 → 4 → 5 → 6 → 7 vẫn là điểm mạnh nhất. Mỗi mạch nội dung mở bằng một giới hạn có số của mạch trước: $1/29$ (`s02-01`), $3\cdot10^8>G$ (`s03-01`), 8 bit mỗi địa chỉ (`s04-01`), $p(1)$, $p(6)$, $p(10)$ (`s05-01`). Mạch 6 nay mở bằng vấn đề trung tâm có số (`s06-01`), khép vòng với `s01-05`.

Ba điểm còn yếu khi nhìn từ phía sinh viên:

1. **Mạch 1 đi vòng năm trang qua dòng cảm biến mà không có câu nối** (`s01-06`–`s01-10`). Sinh viên học xong khuôn ba thủ tục nhưng không được nói vì sao hai bài toán cần thứ khác.
2. **Mạch 3 → 4 không có cầu nối.** `s03-14` kết bằng "Hồ không giữ trọn khóa.", rồi `s04-00` vào thẳng "Bit 0 là bằng chứng vắng mặt". Câu "bài toán lấy mẫu xong; quay lại lọc thư" của bảng mạch không nằm trên trang nào.
3. **Bài toán 1 khép mà chưa nói giá phải trả.** Bảng mạch hàng 3 và `s06-02` ghi "An 1/3, Bình 1/2", nhưng không trang nào nói điều đó làm gì với tỷ lệ lặp trung bình.

### 3.2 Câu hỏi và đầu ra của từng mạch

Câu hỏi của các mạch 1–5 (`s01-12`, `s02-05`, `s03-04` ▶, `s04-06` ▶, `s05-06` ▶) đều tốt: mỗi câu là một bước tính có phương án sai mang hiểu nhầm thật. Đầu ra mạch 3 đã sửa đúng theo ghi chú ("trong các cách của mạch này").

Một điểm nhỏ: bảng mạch hàng 1 ghi đầu ra "bốn đại lượng chi phí", nhưng `s01-10` chỉ có ba cột (bộ nhớ, phép mỗi phần tử, sai số). "Lượt đọc" của Định nghĩa 08.3 không có trên trang.

### 3.3 Liên kết giữa các mạch

| Liên kết | Có số trên mặt trang? | Nhận xét |
|---|---|---|
| 1 → 2 | có (`s01-02`, `s02-01`) | tốt |
| 2 → 3 | có (`s03-01`, H6 có thêm đường r/30) | tốt |
| 3 → 4 | **không** | chỉ còn trong tiêu đề `s04-01`; xem đề xuất 4 |
| 4 → 5 | có (`s05-01`) | tốt |
| 5 → 6 | có (`s06-01`, H17) | nhãn "3,3·10⁶ người" không suy được từ trang nào (ghi chú: tỷ lệ cuối khoảng 1/30) |
| 6 → 7 | lead `s07-00` | tốt |

---

## 4. Kiểm trình tự NT-DSFA-14 (mọi chỗ lệch)

| Thuật toán (vòng) | Có đủ | Chỗ lệch |
|---|---|---|
| GIÁ-TRỊ-LỚN-NHẤT (phụ, rút gọn) | ý tưởng và listing `s01-08`, chạy tay `s01-09` (có bất biến), chi phí `s01-10` | Không lệch về bước. Mạch 1 không có bài tập cuối mạch (08.1 để về nhà), và §12.1 **vẫn chưa ghi** chỗ lệch này. |
| Bài toán 1, LẤY-MẪU-THEO-KHÓA (chính, đầy đủ) | bài toán `s01-11`, ví dụ `s01-12`, ứng dụng `s01-15`, tính chất `s02-01`–`s02-03`, ý tưởng `s02-04`–`s02-06`, listing `s02-07`, chạy tay `s02-08`, cài đặt `s02-09`, bất biến `s02-10`, chi phí và cỡ mẫu `s02-11`, bài tập `s02-12` | (a) **Tính chất chính không có chứng minh hay ý tưởng chứng minh trên mặt trang** (`s02-02`), trái với chính quy tắc NT6 mà §4 dẫn ("kết quả chính có trang tính đúng hay ý tưởng chứng minh riêng"). (b) **Đánh giá thiếu bộ nhớ ngoài mẫu.** (c) Tốt nhất và xấu nhất chỉ có trên ví dụ (1 đến 4 bộ); dạng chung "0 đến r" không có (nhẹ). (d) Ứng dụng đứng sau cả bài toán 2: chấp nhận được, vì quy tắc gom ứng dụng một lần ở mạch 1. |
| LẤY-MẪU-NGƯỠNG-GIẢM (cải tiến, rút gọn có bất biến) | giới hạn `s03-01`, ý tưởng `s03-02`, listing `s03-03`, chạy tay `s03-04`, bất biến `s03-05`, khấu hao `s03-06`, giới hạn `s03-07` | Bộ nhớ ($\le G+1$ bộ cùng chỉ mục) không có trong mạch 3, chỉ có ở `s06-02` (nhẹ). |
| HỒ-CHỨA (cải tiến, gần đầy đủ) | bài toán con và định nghĩa `s03-08`, ý tưởng `s03-09`, listing `s03-10`, chạy tay `s03-11`, chứng minh `s03-12`, chi phí `s03-13`, bài tập `s03-14` | (a) **Ứng dụng đứng trước bài toán**: Dropwizard ở `s01-15` mang nhãn "mẫu cỡ cố định", trong khi bài toán này chỉ được phát biểu ở `s03-08`. (b) Bộ nhớ s ô không có trong mạch 3. (c) Cài đặt (bộ sinh có hạt giống) chỉ ở ghi chú diễn giả: chấp nhận được với vòng rút gọn. |
| Bài toán 2, XÂY/KIỂM-TRA-BLOOM (chính, đầy đủ) | bài toán `s01-13`, ví dụ `s01-14`, ứng dụng `s01-15`, tính chất `s04-01`, tên lỗi `s04-02`, ý tưởng và định nghĩa `s04-03`, listing `s04-04`, chạy tay `s04-05`, `s04-06`, cài đặt và chi phí `s04-07`, tính đúng `s04-08`, xác suất `s04-09`–`s04-11`, bài tập `s04-12` | (a) **Tên hai loại lỗi thuộc bước bài toán** nhưng đứng sau tính chất (`s04-02` sau `s04-01`). `s01-14` đã có đúng hai loại lỗi đó ("tra đĩa thừa", "mất thư") mà không gọi tên. (b) **Ý tưởng không đi từ đơn giản tới đầy đủ**: bước một hàm băm chỉ là một dòng trong trang k hàm băm. (c) **Chi phí đứng trước bất biến và tính đúng** (`s04-07` trước `s04-08`); mạch 2 làm đúng thứ tự. (d) Cài đặt chỉ một điểm, và điểm đó chính là giả thiết (2) của Định lý 08.25. (e) Tốt nhất của kiểm tra (một phép đọc) chỉ ở ghi chú diễn giả. |
| CHỌN-K, ĐỊNH-CỠ-BLOOM (cải tiến, rút gọn) | ý tưởng `s05-01`, định lý và chứng minh `s05-02`, `s05-03`, mệnh đề `s05-04`, listing kèm ý tưởng và chi phí `s05-05`, chạy tay `s05-06`, tính đúng `s05-07`, bài tập `s05-08` | Không lệch (đủ ý tưởng, mã giả, độ phức tạp). |
| Cài đặt không có mã | mọi trang | Không lệch. |
| Ứng dụng một lần ở mạch 1 | `s01-15` | Đúng vị trí. Xem lệch (a) của HỒ-CHỨA. Hàng máy tìm kiếm đã bỏ: không sao, vì đó là ví dụ chạy suốt bài. |

---

## 5. Đề xuất (theo thứ tự ưu tiên; phần giảng giữ 72 trang)

**1. Bloom: tên lỗi về bước bài toán, trang trống dành cho ý tưởng một hàm băm** (gộp `s04-02` vào `s01-14`; dùng ô trống làm trang mới; tổng không đổi).

- `s01-14`: đổi cột "Nếu trả sai" thành "Lỗi nếu trả sai". Các ô thành "dương giả (false positive): tra đĩa thừa" (118), "dương giả: tra đĩa thừa" (29), "âm giả (false negative): mất thư" (159). Thêm khoảng 10 chữ, lên khoảng 40, đúng trần; nếu vượt thì bỏ chữ "thừa". Mục 3 dời trang đầu tiên của "dương giả; âm giả" về `s01-14`.
- `s04-01`: câu cuối thành "Không được âm giả; dương giả được phép."
- `s04-02` mới, **"Một hàm băm: bit 0 chứng minh vắng mặt"**, có hình H22:
  - mảng 16 ô;
  - ba khóa $v_1, v_2, v_3\in S$, mỗi khóa tô một ô, nhãn "bit của S";
  - khóa hỏi $y_1$ rơi vào một ô 0, nhãn "chắc chắn vắng";
  - khóa hỏi $y_2$ rơi vào ô của $v_2$, nhãn "có thể có";
  - góc phải ghi "≤ 1/8 bit 1".

  Mặt trang: "Mỗi địa chỉ của $S$ đặt một bit $h(v)$." "$10^9$ bit 1 trên $8\cdot10^9$: khóa lạ lọt $\le1/8$." (khoảng 20, trần 30.)
- `s04-03` bỏ dòng "$k=1$: …" và mở bằng "Muốn lọt ít hơn: buộc khóa lạ trúng cả $k$ bit." Với sinh viên, ý tưởng lúc này đi đúng hai bậc, và H20 (hai khóa cùng góp bit cho $y_2$) đọc thành câu trả lời cho "giá của việc thêm bit".

**2. Đổi chỗ `s04-07` và `s04-08`** (không thêm trang). Tính đúng đứng ngay sau vết có 159 được cho qua. Trang "Cài đặt và chi phí" đi sau, và dòng "Lưu ý: cùng $h_1..h_k$" lúc đó đọc như hệ quả của giả thiết (2) vừa chứng minh. Chỗ lệch còn lại (cài đặt sau tính đúng) chỉ là một dòng; ghi vào §12.1.

**3. Câu nối mạch 1 đặt ở tiêu đề `s01-10`** (không tốn chữ, vì tiêu đề không được đếm). Đổi "Chi phí theo từng phần tử" thành tiêu đề khẳng định **"Ba câu hỏi đủ trạng thái cỡ hằng; hai bài toán sau thì không"**. Bảng giữ nguyên. Tiện thì thêm cột "Lượt đọc" (cả ba hàng là 1) cho khớp "bốn đại lượng"; nếu vượt trần thì gom "(từ máy)" vào tiêu đề cột "Bộ nhớ" và bỏ dòng "Mô hình:".

**4. Cầu nối 3 → 4** (không thêm trang). Lead `s04-00`: "Quay lại lọc thư với 8 bit mỗi địa chỉ: bit 0 chứng minh vắng mặt, nên chỉ cho qua nhầm, không loại nhầm." (khoảng 24 âm tiết.)

**5. Nói giá của ngưỡng giảm dần** (không thêm trang).

- `s03-07`: "Kết luận:" thành "An 2/6, Bình và Chi 3/6: người gõ nhiều dễ vắng." Số chữ như cũ, vì "trọn khóa" đã ở `s03-05`.
- Dòng đầu `s03-07`: "$G=3$; An 3 bộ; giữ khóa băm nhỏ, cộng dồn tới $G$." Chữ "sáu thứ tự đồng khả năng" vào tiêu đề cột "Thứ tự băm (6, đều)". Như vậy sinh viên kiểm được từng hàng bảng.
- H17 (`s06-01`): nhãn "3,3·10⁶ người" thành "giữ trọn: 1/30". Nhãn cột trái thêm "người gõ nhiều dễ vắng" nếu còn chỗ (giới hạn bảy nhãn mỗi khung).

**6. `s04-01`: cho $N$ một nghĩa** (không thêm trang). Trước công thức ghi "Có $N=2^{160}$ địa chỉ:". Dòng 2 rút thành "Số tập $S$ vượt số trạng thái: hai tập chung trạng thái, một tập bị trả sai." Tổng giữ khoảng 28/30.

**7. Mạch 2: bộ nhớ ngoài mẫu và chứng minh Mệnh đề 08.6** (không thêm trang).

- `s02-09` dòng 1: "Hạt giống $\omega$ của $h$: rút một lần, dùng chung mọi máy; thay bảng $1{,}6\cdot10^9$ byte." (27 → khoảng 33/40.) Câu này khép vòng với `s02-04` ngay trên mặt trang.
- H4 (`s02-01`, không tốn chữ): nhánh ghi thêm "η" và "1 − η"; bốn lá thêm "η²", "η(1−η)", "η(1−η)", "(1−η)²" cạnh số.
- Chú giải `s02-02`: "(1) lá “hai lần” · (2) gõ một lần · (3) hai lá “một lần”" (độ dài như cũ). Sinh viên dựng lại được chứng minh: mỗi truy vấn gõ hai lần góp $\eta^2$ vào tử và $\eta^2+2\eta(1-\eta)$ vào mẫu, rồi cộng trên $\mu_2$ truy vấn. Đó là ý tưởng chứng minh mà NT6 đòi.

**8. Câu hỏi theo từng bộ xuất hiện trước khi dùng** (không thêm trang).

- `s01-15` hàng Dropwizard: "mẫu đúng $s$ bộ | số đo thời gian | giữ $s$ số đo, tính phân vị". Nếu vượt 40 thì rút "giữ hay bỏ cả vết" thành "giữ trọn vết".
- `s03-08`: "Trung vị độ dài truy vấn: đơn vị là bộ, không là khóa." Định nghĩa rút còn "$s$ phần tử, cùng xác suất $s/r$" để giữ 30/30.

**9. Định nghĩa trọn khóa đủ hai nửa** (không thêm trang).

- Nhãn H2 "trọn khóa: đủ ba bộ" đổi thành "trọn khóa: ba hoặc không" (5 âm tiết).
- Chú giải `s01-02`: "$\mu_1$, $\mu_2$: số truy vấn một người gõ một, hai lần" (thêm 2 chữ, khoảng 40/40; nếu vượt thì bỏ "kỳ vọng tuyến tính" ở dòng Nhắc lại, vì `s02-11` đã nêu).

**10. `s05-06` lời giải** (không thêm trang): "Tăng lên $\beta=9$: ở $\beta=8$, $k$ thực cho $0{,}02142$ nhưng $k=6$ cho $0{,}021577>p_0$."

**Cân đối trang:** chỉ đề xuất 1 đổi nội dung trang (`s04-02` cũ gộp vào `s01-14`, ô trống thành trang một hàm băm). Mọi đề xuất khác sửa tại chỗ. Phần giảng giữ 72 trang; mạch 1 vẫn 15, mạch 4 vẫn 13.

---

## 6. Chỗ không khớp bên trong storyboard (phát sinh ở vòng 1)

- **`s04-10`:** trường "Quyết định" vẫn ghi "bỏ hình H14 …, trang thành trần 40; bỏ màu", và "Số đếm: 29 (trần 40, không hình)". Nhưng trang có trường "Hình" H14, công thức dùng `\tB`, còn §10 ghi trần 30, có hình. Cần viết lại cho đúng: H14 làm lại, trần 30, `\tB` được tô vì H14 có vạch $q^2$ cùng màu.
- **§12.1:** hàng "Hình trục số ba mức dương giả (H14) | bỏ" mâu thuẫn với hàng "Hình H14 bỏ ở cổng | làm lại". Nên xóa hàng cũ.
- **`s04-03`, "Quyết định":** ghi bước một hàm băm "chuyển xuống ghi chú diễn giả", trong khi mặt trang có dòng "$k=1$: …".
- **§4 "Công thức trung tâm" chưa đồng bộ với mặt trang:**
  - `s02-02`: §4 có chú giải hai nhãn, mặt trang có ba;
  - `s02-11`: §4 ghi Trực quan "Cỡ mẫu tỷ lệ với r" và dòng thay số "lần chạy $h_3$ ở ghi chú diễn giả", mặt trang có "Trung bình 2,5; một lần chạy: 1 đến 4" và bảng;
  - `s04-10`: §4 ghi "Mảng đầy lọt nhiều hơn", mặt trang ghi "$z^k$ lồi";
  - `s05-04`: §4 ghi chú giải dạng (c), mặt trang đánh số (1), (2).
- **§10 "Kết quả" và §11:** §10 ghi "trung vị phần giảng 29", "sáu trang … 44–49", trong khi §0 ghi 30 và bảng §10 ghi 50, 50, 50, 50, 49, 50. §11 `SYLL40` ghi `s03-12` (49), `s05-07` (49), bảng ghi 50.
- **§17, hàng mạch 2:** ghi "bộ nhớ ở `s02-11`", nhưng mặt trang `s02-11` không có bộ nhớ ngoài mẫu.
- **Bảng mạch hàng 1:** "bốn đại lượng chi phí", `s01-10` có ba.
- **§12.1:** chưa ghi "mạch 1 không có bài tập cuối mạch".
- **§16:** câu "khoảng $3\cdot10^{-5}$" là của $k=6$; mặt trang `s04-11` ($k=2$, cách nhau $1{,}1\cdot10^{-5}$) ghi "khoảng $10^{-5}$" là đúng. Chỉ cần sửa nhật ký.

---

## 7. Chấm điểm

Bản sửa tiến rõ: mọi chỗ hổng về "vì sao" trong công thức của vòng trước ($1/(r+1)$, θ, $p_{FP}\ge q^k$, $\beta^*$) đã kể lại được. Trực quan hóa có thêm H14 mới, H16, H15, H11, bảng $\lvert W_5\rvert$.

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" còn dưới 9 vì mục Kể lại có chỗ không rút ra được ở `s01-10`/`s01-11`, `s03-07`/`s06-01`, `s03-08`, `s04-01`, `s04-03` và bộ nhớ của mạch 2. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn hổng ở `s04-01`. "Cân bằng trực giác–chứng minh" còn thiếu ý tưởng chứng minh của Mệnh đề 08.6 trên mặt trang. "Từ lý thuyết đến thuật toán" đạt 9: listing có hàm con, chạy tay ngay sau, CHỌN-K và ĐỊNH-CỠ-BLOOM dẫn trực tiếp từ định lý; chỉ còn lệch thứ tự chi phí ở mạch 4.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

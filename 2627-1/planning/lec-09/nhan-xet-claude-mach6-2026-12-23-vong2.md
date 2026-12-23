# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 7 trang (lec09-s06-00, lec09-s06-01, lec09-s06-02, lec09-s06-03, lec09-s06-04, lec09-s06-05, lec09-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec09-s06-00, lec09-s06-01, lec09-s06-02, lec09-s06-03, lec09-s06-04, lec09-s06-05, lec09-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 6 "Tổng kết" (lec09-s06-00 … lec09-s06-06)

## Kể lại như sinh viên

*Tôi chỉ đọc mặt 7 trang của mạch này. Tôi dùng những gì đã học ở mạch 1–5 khi cần nhớ lại ký hiệu, nhưng ghi rõ chỗ nào trang chưa tự đủ.*

### 1. Ý đồ của phần này

Bài học mở đầu bằng một dòng yêu cầu gửi tới máy chủ, mỗi yêu cầu mang một địa chỉ IP, và cần trả lời ba câu: có bao nhiêu IP khác nhau, một IP có bao nhiêu lượt, và một IP có bao nhiêu lượt trong 10⁹ lượt cuối. Đếm đúng thì tốn 512 MiB, tới 2³² bộ đếm, hoặc 125 MB. Phần tổng kết dùng một hình trên trục log để trả lời câu hỏi "nhớ ít hơn bao nhiêu, sai bao nhiêu". Mỗi yêu cầu có một cấu trúc nhỏ hơn hàng trăm nghìn tới hàng chục triệu lần, và đổi lại sai có cận: FM và Count-Min sai với một xác suất, DGIM chắc chắn sai không quá 50% (lec09-s06-01). Sau đó phần này tóm tắt cách chạy và lý do đúng (lec09-s06-02, lec09-s06-03), chi phí (lec09-s06-04), và các giả thiết không được bỏ (lec09-s06-05).

Các chỗ trang chưa tự đủ:
- **"Vì sao cần giải quyết"** chỉ rút được một nửa. Trang ghi "đếm đúng: 2³² bit" như chi phí của một cách làm. Trang không nói rằng mọi thuật toán tất định luôn đúng *buộc phải* tốn chừng ấy (cận dưới, chuồng bồ câu, lec09-s02-01, lec09-s04-01). Vì vậy ý "phải chấp nhận sai" **không rút ra được từ trang chiếu (lec09-s06-01)**.
- **"Nhớ ít hơn bao nhiêu"** chỉ có số cho DGIM ("> 469 nghìn lần"). Với FM và Count-Min, sinh viên phải tự chia: **không rút ra được từ trang chiếu (lec09-s06-01)**.

### 2. Từng thuật toán

**Flajolet–Martin (F₀)**
- *Ý tưởng:* đuôi 0 dài thì hiếm, nên đuôi dài nhất cho biết cỡ số phần tử khác nhau.
- *Các bước:* băm từng phần tử, đếm số bit 0 ở cuối, giữ số lớn nhất R, trả 2^R. Chạy nhiều hàm băm, lấy trung bình theo nhóm rồi lấy trung vị. Hình 11100 với đuôi 00 cho R = 2 đọc được.
- *Vì sao giải được:* phần tử lặp lại không đổi R. Số phần tử có đuôi dài ít nhất ℓ giảm một nửa mỗi bậc.
- *Chỗ hổng:*
  - Bước suy luận "còn khoảng 1 phần tử khi 2^ℓ ≈ d, nên 2^R ≈ d" không có trên trang. Sinh viên phải tự nối. **Không rút ra được từ trang chiếu (lec09-s06-02).**
  - Vì sao dùng trung vị thay cho trung bình, và vì sao phải trung bình nhóm trước: **không rút ra được từ trang chiếu (lec09-s06-02)**. Hai lý do này có ở lec09-s03-01.

**AMS (F₂)**
- *Ý tưởng:* chọn ngẫu nhiên một vị trí, đếm phần tử ở đó còn lặp bao nhiêu lần, rồi phóng lên cả dòng.
- *Các bước:* rút vị trí I đều, đếm v là số lần phần tử ở I xuất hiện từ I về sau, trả r(2v − 1).
- *Vì sao giải được:* các vị trí của u cho 1, 3, 5, …, cộng lại được f_u². Nhân r để bù xác suất 1/r chọn trúng mỗi vị trí. Hai ý này giờ đã đọc được.
- *Khác FM:* FM đo số phần tử khác nhau, AMS đo mức dồn. AMS dùng vị trí ngẫu nhiên chứ không dùng băm.
- *Chỗ hổng:* hình nhỏ ra 105. Trang không nhắc F₂ thật bằng 59, cũng không nói phải trung bình nhiều biến và thu hẹp được bao nhiêu. Sinh viên dễ tưởng 105 là sai. **Không rút ra được từ trang chiếu (lec09-s06-02).**

**Count-Min (f_u)**
- *Ý tưởng:* nhiều hàng bộ đếm dùng chung, ô nhỏ nhất ít nhiễu nhất.
- *Các bước:* bảng t hàng, m ô. Mỗi phần tử đến thì cộng 1 vào một ô ở mỗi hàng. Khi hỏi về u thì trả ô nhỏ nhất.
- *Vì sao giải được:* "mỗi hàng ≤ 1/2; t hàng độc lập: ≤ 2^(−t)". Tôi đoán đây là một xác suất. Nhưng "≤ 1/2" là xác suất của biến cố gì (nhiễu của hàng vượt 2r/m) thì **không rút ra được từ trang chiếu (lec09-s06-02)**. Ý "không thấp" vì nhiễu ≥ 0 chỉ đoán được qua phần gạch chéo trong hình nhỏ.
- *Khác AMS:* Count-Min trả lời cho từng phần tử.
- *Chỗ hổng:* ε, κ, δ không được định nghĩa. Mối nối "εr/κ = 0,1% r khi ε = 0,1, κ = 100" với nhãn ở lec09-s06-01 **không rút ra được từ trang chiếu (lec09-s06-02)**.

**DGIM (y_k)**
- *Ý tưởng:* gom các bit 1 vào thùng có cỡ là lũy thừa của 2, thùng gần thì nhỏ, thùng xa thì lớn.
- *Các bước:* gặp bit 1 thì thêm thùng. Khi có ba thùng cùng cỡ thì gộp hai thùng cũ nhất. Khi hỏi thì cộng đủ các thùng mới hơn thùng biên, thêm nửa thùng biên.
- *Vì sao giải được:* các thùng mới hơn có đủ mọi cỡ nhỏ hơn, nên phần đoán không quá nửa đáp số.
- *Khác ba thuật toán trước:* DGIM nhớ vị trí và bảo đảm chắc chắn, không theo xác suất.
- *Chỗ hổng:*
  - Bước bỏ thùng đã ra khỏi cửa sổ không có, nên sinh viên không thấy cửa sổ "trượt" ở đâu. **Không rút ra được từ trang chiếu (lec09-s06-03).**
  - T chỉ được chỉ bằng một ngoặc trong hình nhỏ. Các thùng không ghi cỡ, nên "T = 4" không tách được thành 2 + 1 + 1.

**Suy giảm mũ và phần tử phổ biến**
- *Ý tưởng:* mỗi phần tử có một điểm nhạt dần theo thời gian, và chỉ giữ những điểm đủ lớn.
- *Các bước:* mỗi lượt nhân mọi điểm với 1 − c, cộng 1 cho phần tử vừa đến, xóa các điểm dưới θ.
- *Vì sao giải được:* điểm giữ không vượt điểm thật. Tổng điểm nhỏ hơn 1/c nên số điểm được giữ dưới 1/(cθ).
- *Chỗ hổng:*
  - Vì sao tổng nhỏ hơn 1/c (cấp số nhân 1 + (1 − c) + (1 − c)² + …) **không rút ra được từ trang chiếu (lec09-s06-03)**.
  - Vì sao 1/(cθ): mỗi điểm giữ ít nhất θ thì số điểm nhỏ hơn tổng chia θ. Bước này không được viết ra.
  - Vì sao cần thuật toán này sau DGIM: mỗi sản phẩm một DGIM tốn 26,6 GB, và cửa sổ cứng có biên cắt đứng. **Không rút ra được từ trang chiếu (lec09-s06-03).**

**Mối nối giữa các thuật toán:** trang không nói vì sao bài đi từ FM sang gộp ước lượng, rồi AMS, Count-Min, DGIM, suy giảm mũ. Mỗi bước sửa một giới hạn của bước trước. **Không rút ra được từ trang chiếu (lec09-s06-02, lec09-s06-03).**

### 3. Công thức và con số chính

| Công thức / số | Kể lại được? |
|---|---|
| 147 bit, ≤ 2 130 bit, 14 000 bộ đếm (lec09-s06-01) | Đọc được là bộ nhớ. Gốc của chúng (21 × 7; 60 × 35 + 30; 2 000 × 7) **không rút ra được từ trang chiếu (lec09-s06-01, lec09-s06-04)**. lec09-s06-04 có công thức chung nhưng không thay số. |
| lệch ≥ 8 lần: ≤ 0,0029; thừa ≥ 0,1% r: ≤ 0,01 (lec09-s06-01) | Đọc được ý nghĩa: ngưỡng sai và xác suất vượt ngưỡng. |
| 2^R; d·2^(−ℓ) (lec09-s06-02) | Đọc được: d phần tử, mỗi phần tử có đuôi dài ít nhất ℓ với xác suất 2^(−ℓ). |
| r(2v − 1); 1 + 3 + ⋯ = f_u² (lec09-s06-02) | Đọc được: r bù xác suất, 2v − 1 là số lẻ của vị trí. |
| 2^(−t); εr/κ ≤ δ (lec09-s06-02) | 2^(−t) đọc được nếu hiểu "≤ 1/2" là xác suất. ε, κ, δ: **không rút ra được (lec09-s06-02)**. |
| T + \|b*\|/2 (lec09-s06-03) | b* là thùng biên, \|b*\|/2 là nửa thùng biên. T chỉ có trong ngoặc của hình, không có định nghĩa chữ. |
| 1 − c, θ, 1/c, 1/(cθ) (lec09-s06-03) | Đọc được vai trò của c và θ. Gốc của 1/c và bước chia θ: **không rút ra được (lec09-s06-03)**. |
| q⌈log₂(L+2)⌉, Λ, ⌊log₂N⌋+1 (lec09-s06-04) | q, L, Λ không được định nghĩa trên trang. Vì sao có L + 2 (R chạy từ −1 tới L): **không rút ra được (lec09-s06-04)**. |
| 0,143 thay 0,0029 (lec09-s06-05) | Hiểu là "sai không giảm". Gốc 1/8 + e^(−4) **không rút ra được (lec09-s06-05)**. |
| kỳ vọng 93, thật 59 (lec09-s06-05) | 93 = 15·(9+7+5+5+5)/5: **không rút ra được (lec09-s06-05)**. |
| đoán 5, thật 2 (lec09-s06-05) | Tự suy được 1 + 8/2 = 5. "Thật 2" phải đoán ra là 1 + 1. Kết luận "sai 150% > 50%" không có. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| Lộ đáp án câu hỏi tổng hợp; dời câu hỏi xuống cuối (Đề xuất 1) | **Làm theo cách khác**: gộp câu hỏi vào lec09-s06-01; thanh cấu trúc hiện dần ở bấm 1–3, lời giải ở bấm 4 | Tốt. Hết lộ đáp án và tiết kiệm một trang. Câu hỏi vẫn quá dễ (ba yêu cầu ứng một–một với ba cấu trúc) và không bao giờ có đáp án AMS hay phần tử phổ biến. |
| Từ khóa trang tiêu đề khớp nội dung | Làm: "trả lời vấn đề · tính đúng, chi phí · giả thiết" | Tốt. Hai trang "chạy, vì sao" (lec09-s06-02, lec09-s06-03) chưa có từ khóa. |
| lec09-s06-01 đủ ba khung (Đề xuất 2) | Làm: thêm khung Count-Min | Tốt. Khung Count-Min chưa có mũi tên tỉ lệ, chưa có số byte, và tính bằng "bộ đếm" trong khi hai khung kia tính bằng bit. |
| Mũi tên tỉ lệ cho cả ba khung | Chỉ DGIM có | Chưa làm. |
| Màu riêng cho "xác suất" và "chắc chắn" | Chỉ có câu lời giải bằng chữ | Làm một phần. Phân biệt "sai theo hệ số" với "sai cộng thêm" chưa có. |
| Ghi gốc của 147 / 14 000 / 2 130 | Không | Chưa làm. Đây là chỗ hổng lớn nhất của ý 3. |
| Chuyển "FM: băm lý tưởng" khỏi lec09-s06-01 | Làm: chuyển sang lec09-s06-05, kèm phản ví dụ 2x mod 32 | Tốt. |
| FM có 2^R và gộp nhóm (Đề xuất 3) | Làm | Tốt. |
| AMS ghi 2v − 1, "r bù xác suất 1/r" | Làm: r(2v − 1) = 105 | Tốt. Còn thiếu "F₂ = 59" và số lệch chuẩn 61% → 6%. |
| Viết lại phần "vì sao" của Count-Min, định nghĩa tham số | Làm một phần: "mỗi hàng ≤ 1/2; t hàng độc lập: ≤ 2^(−t)" | Chưa nói "≤ 1/2" là xác suất của biến cố gì. ε, κ, δ, m, t vẫn chưa định nghĩa. |
| Sửa nhãn ngược trong hình DGIM | Làm: T = 4 trên các thùng mới, + 4/2 dưới thùng biên | Tốt. Thùng vẫn không ghi cỡ, vạch k = 10 gần như không thấy. |
| Nêu b*, bước xóa thùng hết hạn | b* = "thùng biên" có; bước xóa hết hạn không | Làm một phần. |
| Đổi tên hàng phổ biến, chuyển bất biến sang cột "vì sao" | Làm: "suy giảm mũ: phần tử phổ biến"; thêm "có thể sót" | Tốt. Hàng này vẫn thiếu ký hiệu đại lượng (D_r(u) ≥ θ). Hình nhỏ không có số. |
| Cột bộ nhớ, thời gian, bất biến | Làm bằng trang mới lec09-s06-04 | Tốt, đúng bước "đánh giá". Chưa thay số của bài vào công thức. |
| Chuỗi cải tiến (dòng xám nêu giới hạn của thuật toán trước) | Không | Chưa làm. |
| Hiện từng hàng bảng theo lượt bấm, phóng to hình nhỏ | Không | Chưa làm. lec09-s06-03 và lec09-s06-04 còn gần nửa trang trống. |
| lec09-s06-05: số đối chiếu (Đề xuất 4) | 0,143 thay 0,0029 và 1/2 thay 2^(−t): làm | Tốt. Còn thiếu: số cho dòng "băm lại", gốc của 93, hình và "150%" cho DGIM, hệ quả của "tổng không chặn", giả thiết "phổ dụng" của Count-Min. |
| Câu hỏi phân biệt có bẫy (Đề xuất 5) | Không | Chưa làm. |
| Ghi rõ nội dung câu hỏi ôn (Đề xuất 6) | Làm: "cận hai phía khi λ = 16" | Tốt. |
| Lỗi ngắt dòng sau "(" | Hết ở FM, **mới xuất hiện ở Count-Min** ("Count-Min (" rồi xuống dòng "f_u)") | Cần sửa. |

---

## Nhận xét từng trang

### lec09-s06-00
- Câu chủ đề vẫn tốt.
- Từ khóa nên có thêm "chạy và vì sao" để khớp với lec09-s06-02 và lec09-s06-03.

### lec09-s06-01
- **Điểm mạnh:**
  - Một hình duy nhất trả lời cả hai nửa câu hỏi.
  - Trục log chung làm khoảng cách 5–7 bậc lộ ra ngay.
  - Thanh cấu trúc hiện dần, nên trang vừa là câu hỏi vừa là lời giải.
  - "Chưa kể hàm băm" là chú thích trung thực.
- **Vấn đề:**
  1. Trục không ghi đơn vị. Khung 1 và 3 tính bằng bit, khung 2 tính bằng bộ đếm. Đặt chung một trục thì lẫn đơn vị.
  2. Chỉ DGIM có mũi tên tỉ lệ. FM ấn tượng nhất (2³²/147 ≈ 29 triệu lần) lại không có số.
  3. Count-Min cũng cần 7 hàm băm, nhưng chỉ FM có ghi "chưa kể hàm băm".
  4. "Đếm đúng: 2³² bit" nên đọc là *cận dưới* chứ không phải *một cách làm*. Đó chính là "tính chất của bài toán" đã chứng minh ở lec09-s02-01 và lec09-s04-01.
  5. Ký hiệu không thống nhất: ở đây ghi "lệch ≥ 8 lần" và "thừa ≥", còn lec09-s06-02 ghi "lệch quá" và "thừa quá". Đơn vị cũng lẫn MiB với MB.
  6. "≤ 2³² bộ đếm" dùng ≤, trong khi hai khung kia dùng =.

### lec09-s06-02
- **Điểm mạnh:** cột "Vì sao" nén mỗi chứng minh còn một dòng mà vẫn đọc được với FM và AMS.
- **Vấn đề:**
  1. Ô "Count-Min (" bị ngắt dòng ngay sau dấu ngoặc.
  2. Hình nhỏ chỉ rộng khoảng 1/10 trang. 15 ô AMS không ghi chữ, nên không thấy các ô tô màu là a. Ba cột Count-Min chỉ ghi 78, không có 104 và 90, đáy không ghi f_u.
  3. AMS ra 105 mà không đối chiếu với F₂ = 59. Cột Bảo đảm chỉ ghi "không chệch", thiếu số 61% → 6% đã có ở lec09-s03-09.
  4. Count-Min: "mỗi hàng ≤ 1/2" thiếu chủ ngữ. ε, κ, δ không được định nghĩa.
  5. Không có lượt bấm: ba hàng hiện cùng lúc.

### lec09-s06-03
- Bảng chỉ hai hàng, còn gần nửa trang trống. Hình nhỏ DGIM và suy giảm mũ hoàn toàn có thể to gấp 3.
- Hình DGIM không ghi cỡ trong thùng. Vạch k = 10 nét đứt xanh mảnh, gần như không thấy.
- Thiếu bước "xóa thùng có mốc ≤ r − N". Không có bước này thì DGIM trên trang là đếm trên toàn dòng.
- Hàng phổ biến:
  - thiếu ký hiệu đại lượng, trong khi các hàng khác đều có F₀, F₂, f_u, y_k;
  - hình không có số 1/4, 1/2, 1 và không có nhãn θ;
  - không có gốc của "tổng < 1/c".

### lec09-s06-04 (trang mới)
- **Điểm mạnh:** đúng bước "đánh giá" của NT-DSFA-14. Có bất biến và cách giữ, thời gian, bộ nhớ. FM có tốt nhất và xấu nhất (đuôi 1 tới L bit). DGIM có xấu nhất và khấu hao.
- **Vấn đề:**
  1. q, L, s, m, t, N, Λ không được định nghĩa trên trang.
  2. Chưa thay số của bài vào công thức. Chỉ cần một cột "Số của bài" là nối được với lec09-s06-01: 21 · 7 = 147 bit; 2 000 · 7 = 14 000; 60 · 35 + 30 = 2 130 bit.
  3. Bộ nhớ DGIM tính bằng thùng, còn lec09-s06-01 tính bằng bit. Thiếu "35 bit mỗi thùng".
  4. Thiếu thời gian truy vấn (DGIM O(log N), Count-Min t phép, FM sắp q giá trị để lấy trung vị).
  5. Bất biến "điểm giữ ≤ điểm thật" lặp lại nguyên văn ở lec09-s06-03. "Ô ≥ f_u" và "không thấp" là cùng một ý nhưng viết hai kiểu.
  6. Ô "khấu hao 1" bị ngắt, số "1" rơi xuống dòng riêng.

### lec09-s06-05
- **Điểm mạnh:** vẫn là trang có giá trị nhất. Mỗi giả thiết có một phản ví dụ hiện dần. Đã có số cho trung vị và Count-Min. Đã có dòng băm lý tưởng của FM.
- **Vấn đề:**
  1. "Băm lại: R theo độ dài" chưa có số. lec09-s02-12 có sẵn: u lặp 10⁶ lần.
  2. "Kỳ vọng 93" chưa có phép tính.
  3. "DGIM: đủ cỡ, không giảm" là bất biến do thuật toán tự giữ chứ không phải giả thiết đầu vào. Sinh viên sẽ hỏi "ai bỏ nó?". Nên nói rõ là cài sai bước gộp: gộp hai thùng mới nhất phá quy tắc 6 (lec09-s04-05). Dòng này cũng thiếu kết luận "sai 150% > 50%".
  4. "Tổng không chặn" thiếu hệ quả: số điểm giữ không còn dưới 1/(cθ).
  5. Count-Min thiếu giả thiết "phổ dụng".
  6. Trang chưa nói giả thiết nào bảo vệ nhãn nào ở lec09-s06-01. Đây là mối nối dễ thêm nhất.

### lec09-s06-06
- Đã ghi nội dung câu hỏi ôn.
- Trang còn hơn một nửa trống, đủ chỗ cho 2–3 câu tự kiểm tra (xem Đề xuất 5).

---

## Kiểm trình tự trình bày (NT-DSFA-14)

Mạch tổng kết không giới thiệu thuật toán mới. Vắng mã giả, chạy tay và cài đặt là đúng. Ứng dụng không bị nhắc lại, đúng quy tắc "ứng dụng nêu một lần ở mạch 1". Thứ tự hiện tại là vấn đề (lec09-s06-01) → cách chạy và vì sao (lec09-s06-02, lec09-s06-03) → đánh giá (lec09-s06-04) → giả thiết (lec09-s06-05) → về nhà (lec09-s06-06). Thứ tự này khớp khung tác giả.

Các chỗ lệch còn lại:
1. **"Tính chất của bài toán" chỉ hiện như chi phí, không như cận dưới** (lec09-s06-01). Thanh "đếm đúng" phải được đọc là "mọi cách đếm đúng đều cần ít nhất chừng này". Chính điều đó buộc phải dùng ước lượng.
2. **Thiếu bước "cải tiến (lặp lại từ ý tưởng)"** (lec09-s06-02, lec09-s06-03). Năm cấu trúc đứng như năm thứ độc lập. Chuỗi giới hạn → cải tiến bị mất: FM trả lũy thừa của 2 → gộp ước lượng; F₀ không thấy mức dồn → AMS; F₂ không chỉ ra phần tử → Count-Min; toàn dòng không biết vị trí → DGIM; mỗi phần tử một DGIM thì tốn và cắt cứng → suy giảm mũ. AMS khi chưa biết độ dài (hồ chứa, lec09-s03-10) cũng không còn dấu vết.
3. **Đánh giá chưa đủ ba trường hợp** (lec09-s06-04). Tốt nhất và xấu nhất chỉ có ở FM và DGIM. Thời gian truy vấn không có.
4. **Bài tập cuối mạch**: câu hỏi nằm ở đầu (lec09-s06-01) và không phân biệt được các cấu trúc. Trang cuối (lec09-s06-06) chỉ có danh sách bài về nhà. Mạch 7 ngay sau là bài tập trên lớp nên chỗ lệch này nhẹ. Tuy vậy nên có một câu chọn cấu trúc có bẫy ở cuối mạch.

---

## Trần trang (NT-DSFA-16)

Mạch vẫn có 7 trang. Bỏ trang câu hỏi cũ và thêm lec09-s06-04 nên tổng phần giảng vẫn là 72, đúng bằng trần. **Mọi đề xuất dưới đây giữ nguyên 7 trang**, chỉ thay nội dung trong trang. Chỗ trống có sẵn ở lec09-s06-03, lec09-s06-04 và lec09-s06-06 đủ dùng.

---

## Đề xuất (xếp theo mức ưu tiên)

### 1. lec09-s06-04: thêm cột "Số của bài" để nối với lec09-s06-01

Đây là sửa rẻ nhất mà lấp nhiều chỗ hổng nhất của ý 3.

| Thuật toán | Bộ nhớ (công thức) | Số của bài |
|---|---|---|
| FM | q⌈log₂(L+2)⌉ bit | q = 21, L = 64: 21 · 7 = **147 bit** |
| AMS | s cặp | s = 100: lệch chuẩn 6% |
| Count-Min | mt bộ đếm | m = ⌈2κ/ε⌉ = 2 000, t = ⌈log₂(1/δ)⌉ = 7: **14 000** |
| DGIM | ≤ 2(⌊log₂N⌋+1) thùng × 35 bit + 30 | N = 10⁹: 60 · 35 + 30 = **2 130 bit** |
| phổ biến | ≤ Λ + 1 cặp | c = θ = 1/2: Λ < 4, chạy tay giữ 2 |

- Dưới bảng, thêm một dòng ký hiệu: "q hàm băm · L bit băm · s biến · t hàng × m ô · N cửa sổ · Λ điểm đang giữ".
- Mỗi số in đậm tô cùng màu với thanh tương ứng ở lec09-s06-01.
- Thêm cột nhỏ "Truy vấn": FM sắp q số; AMS O(s); Count-Min t ô; DGIM O(log N); phổ biến O(Λ).

### 2. lec09-s06-01: làm đủ "nhớ ít hơn bao nhiêu" cho cả ba khung

- **Một đơn vị cho cả trục:** ghi "bit" dưới trục.
  - Count-Min: 14 000 × 30 bit = 420 000 bit (khoảng 10^5,6).
  - Đếm đúng: 2³² × 30 bit ≈ 1,3·10¹¹ bit ≈ 16 GiB.
- **Mũi tên tỉ lệ cho cả ba khung:** "> 29 triệu lần" (2³²/147), "> 300 nghìn lần" (1,3·10¹¹/420 000), "> 469 nghìn lần".
- **Dòng nhỏ dưới mỗi thanh:** "21 hàm × 7 bit", "2 000 × 7 ô", "60 thùng × 35 bit + 30". Ghi "chưa kể 7 hàm băm" cho Count-Min.
- **Nhãn thanh đếm đúng:** "đếm đúng, tất định: cần ≥ 2³² bit". Tương tự "cần ≥ 10⁹ bit" cho khung 3.
- **Màu cho nhãn bảo đảm:** cam kèm biểu tượng xúc xắc cho "có xác suất" (FM, Count-Min), xanh kèm biểu tượng khóa cho "chắc chắn" (DGIM).
- **Lời giải (bấm 4):** "Nhớ ít hơn 5–7 bậc. FM sai theo hệ số, Count-Min thừa một lượng: có xác suất. DGIM sai ≤ 50%: chắc chắn."
- **Ký hiệu:** thống nhất "lệch quá", "thừa quá" với lec09-s06-02.

### 3. lec09-s06-02 và lec09-s06-03: phóng to hình, hiện từng hàng, nối thành chuỗi

**Chung cho hai trang**
- Mỗi hàng hiện ở một lượt bấm. Hình nhỏ cao khoảng 1/5 trang.
- Dưới tên thuật toán thêm một dòng xám, nêu giới hạn của thuật toán trước:
  - AMS: "F₀ không thấy mức dồn"
  - Count-Min: "F₂ không chỉ ra phần tử"
  - DGIM: "toàn dòng không biết vị trí"
  - Phổ biến: "mỗi phần tử một DGIM: 26,6 GB, biên cứng"
- Sửa ngắt dòng: "Count-Min" một dòng, "(f_u)" dòng dưới.

**FM**
- Cột "Vì sao" thêm "→ còn khoảng 1 khi 2^ℓ ≈ d, nên 2^R ≈ d".
- Cột "Chạy" thêm "trung vị: một hàm lệch không kéo theo cả kết quả".

**AMS**
- Hình 15 ô có ghi chữ a b c b d a c d a b d c a a b.
- Ô 6 viền đậm, cung nối tới các ô 9, 13, 14.
- Nhãn: "v = 4 → 15·(2·4 − 1) = 105; F₂ thật = 59".
- Cột Bảo đảm: "không chệch; 1 biến lệch chuẩn 61%, 100 biến 6%".

**Count-Min**
- Ba cột ghi 104, 78, 90. Đáy cao bằng nhau ghi f_u, phần gạch chéo ghi "nhiễu ≥ 0".
- Cột "Vì sao": "nhiễu ≥ 0: không thấp. Mỗi hàng: nhiễu ≥ 2r/m với xác suất ≤ 1/2. t hàng độc lập: ≤ 2^(−t)".
- Cột Bảo đảm: "thừa quá εr/κ (κ = 100, ε = 0,1: 0,1% r)".

**DGIM**
- Thùng vẽ rộng theo tỉ lệ, có số 8, 4, 4, 2, 1, 1 bên trong.
- Vạch k = 10 đậm.
- Ngoặc "T = 2 + 1 + 1 = 4". Thùng biên (4, r − 8) tô xanh lục, ghi "+ 4/2 = 2 → 6; thật 5".
- Cột "Chạy" thêm "bỏ thùng có mốc ≤ r − N".

**Phổ biến**
- Tên hàng: "suy giảm mũ: phần tử phổ biến (D_r(u) ≥ θ)".
- Hình: ba cột a 1/4, b 1/2, c 1. Vạch θ = 1/2 có nhãn. Cột a gạch đỏ.
- Cột "Vì sao": "tổng ≤ 1 + (1−c) + (1−c)² + ⋯ < 1/c; mỗi điểm giữ ≥ θ ⇒ số điểm < 1/(cθ)".

### 4. lec09-s06-05: bổ sung số và mối nối với lec09-s06-01

| Giả thiết | Bỏ đi thì (số đối chiếu) |
|---|---|
| FM: h cố định | u lặp 10⁶ lần: R ≈ 20, đoán khoảng 10⁶ dù d = 1 |
| trung vị: độc lập | ≤ 1/8 + e^(−4) ≈ 0,143 thay ≤ 0,0029 |
| AMS: vị trí đều | 15·(9+7+5+5+5)/5 = 93, thật 59 |
| Count-Min: hàng độc lập, **phổ dụng** | ≤ 1/2 thay 2^(−t); băm kém: hai phần tử trùng ô ở mọi hàng |
| DGIM: **gộp hai cũ nhất** (đủ cỡ, không giảm) | thùng 8 cạnh thùng 1, π = 1: đoán 1 + 8/2 = 5, thật 1 + 1 = 2, **sai 150% > 50%** |
| phổ biến: mỗi lượt cộng 1 | tổng không chặn → số điểm giữ không còn < 1/(cθ) |

- Hình nhỏ cho dòng DGIM: hai thùng [8][1], vạch hỏi cắt thùng 8 sát mốc phải. Phần đoán 4 tô đỏ, phần thật 1 tô xanh.
- Thêm cột hẹp "Hỏng nhãn", trỏ về nhãn tương ứng ở lec09-s06-01 (cùng màu cam hoặc xanh).

### 5. lec09-s06-06: thêm "Tự kiểm tra" vào phần trống

Thêm ba câu, đáp án hiện theo lượt bấm. Đây là bài tập cuối mạch thật sự và phân biệt được cả năm cấu trúc.
- "Lưu lượng dồn vào ít IP hay trải đều?" → AMS (F₂; như 910 với 8 110 ở lec09-s01-09).
- "Trong 10⁸ sản phẩm, sản phẩm nào đang được mua nhiều?" → suy giảm mũ, phần tử phổ biến.
- **Câu bẫy:** "Số lượt của một IP trong 10⁹ lượt cuối, IP chỉ biết lúc hỏi" → không có cấu trúc nào vừa nhỏ vừa đúng. Một DGIM cho mỗi IP là khoảng 2³² × 2 130 bit ≈ 1,1 TB; cần đổi mô hình sang suy giảm mũ.

Có thể rút tài liệu tham khảo còn một dòng hoặc chuyển sang "Ghi chú bài giảng".

### 6. lec09-s06-00
Từ khóa: "trả lời vấn đề · chạy và vì sao · chi phí · giả thiết".

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang: còn thiếu gốc của 147, 14 000 và 2 130, các ký hiệu ε, κ, δ, q, L, Λ, mối nối giữa các thuật toán, và bước xóa thùng hết hạn. Vì vậy ba tiêu chí có điều kiện đều dưới 9. So với lần trước, mọi tiêu chí đều tăng 0,5–1 điểm.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

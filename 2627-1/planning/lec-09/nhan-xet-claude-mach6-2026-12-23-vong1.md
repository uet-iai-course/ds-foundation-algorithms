# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 7 trang (lec09-s06-00, lec09-s06-01, lec09-s06-02, lec09-s06-03, lec09-s06-04, lec09-s06-05, lec09-s06-06).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 6,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/6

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
# Báo cáo góp ý mạch 6 "Tổng kết" (lec09-s06-00 … lec09-s06-06)

## Kể lại như sinh viên

*Tôi chỉ dùng mặt 7 trang của mạch này, cộng với những gì đã học ở mạch 1–5.*

### 1. Ý đồ của phần này

Bài học bắt đầu từ một dòng yêu cầu gửi tới máy chủ, mỗi yêu cầu mang một địa chỉ IP. Ta muốn đếm ba thứ: số IP khác nhau, số lượt của một IP, và số lượt của một IP trong 10⁹ lượt gần nhất. Đếm đúng thì tốn hàng trăm MB. Phần tổng kết trả lời câu hỏi "nhớ ít hơn bao nhiêu thì sai bao nhiêu". FM giữ 147 bit thay cho 512 MiB, DGIM giữ 2 130 bit thay cho 125 MB (lec09-s06-01). Sau đó phần này cho chọn thuật toán cho từng yêu cầu, tóm tắt năm cấu trúc theo bốn cột "cách chạy, vì sao đúng, bảo đảm", rồi nhắc rằng mỗi bảo đảm cần một giả thiết.

Câu hỏi gốc "nhớ ít hơn nhiều thì sai bao nhiêu?" (lec09-s01-05) không được nhắc lại trên lec09-s06-01. Sinh viên phải tự nhớ rằng trang này là lời giải. Với Count-Min, trang chỉ có một dòng chữ "14 000 ô", không có đầu "đếm đúng" để so: **không rút ra được từ trang chiếu (lec09-s06-01)** Count-Min tiết kiệm bao nhiêu lần.

### 2. Từng thuật toán

**Flajolet–Martin**
- *Ý tưởng:* đuôi 0 dài thì hiếm, nên đuôi dài nhất cho biết cỡ số phần tử khác nhau.
- *Các bước:* băm mỗi phần tử, đếm số bit 0 ở cuối, giữ số lớn nhất R. Phần tử lặp lại băm ra cùng giá trị nên không làm R đổi. Dùng 21 hàm băm rồi lấy trung vị.
- *Vì sao giải được:* phải có khoảng 2^ℓ phần tử khác nhau mới thấy một đuôi dài ℓ.
- *Chỗ hổng:* trang không nói đầu ra là 2^R. Nó cũng không nói vì sao lấy trung vị mà không lấy trung bình, và bỏ bước "trung bình nhóm rồi trung vị" của GỘP-ƯỚC-LƯỢNG. **Không rút ra được từ trang chiếu (lec09-s06-03).**

**AMS**
- *Ý tưởng:* chọn ngẫu nhiên một vị trí, đếm phần tử ở đó còn lặp bao nhiêu lần, rồi phóng lên cả dòng.
- *Các bước:* rút một vị trí đều. Đếm v là số lần phần tử ở vị trí đó xuất hiện từ đó về sau. Trả độ dài dòng × (2v − 1).
- *Vì sao giải được:* các vị trí của u góp 1 + 3 + … = f_u².
- *Khác FM:* FM đếm số phần tử khác nhau, AMS đo mức lặp.
- *Chỗ hổng:* hình nhỏ ghi "15·7 = 105", nhưng không nói 7 = 2·4 − 1. Trang không nói vì sao nhân với độ dài dòng (để bù xác suất 1/r). Trang cũng không nói vì sao 105 khác xa F₂ = 59 và vì sao phải lấy trung bình nhiều biến. **Không rút ra được từ trang chiếu (lec09-s06-03).**

**Count-Min**
- *Ý tưởng:* nhiều hàng bộ đếm dùng chung, ô nhỏ nhất ít nhiễu nhất.
- *Các bước:* mỗi phần tử đến thì cộng 1 vào một ô ở mỗi hàng. Khi hỏi thì trả ô nhỏ nhất.
- *Vì sao giải được:* mỗi ô bằng tần suất cộng phần va chạm nên không bao giờ thấp. Muốn sai nhiều thì mọi hàng cùng phải nhiễu lớn.
- *Khác AMS:* Count-Min trả lời cho từng phần tử.
- *Chỗ hổng:* cụm "mọi hàng lớn: ≤ 2^{−t}" khó đọc. Trang không định nghĩa t, ε, κ, δ và không nêu cách chọn m, t. **Không rút ra được từ trang chiếu (lec09-s06-03).**

**DGIM**
- *Ý tưởng:* gom các bit 1 vào thùng có cỡ là lũy thừa của 2, thùng gần thì nhỏ, thùng xa thì lớn.
- *Các bước:* khi có ba thùng cùng cỡ thì gộp hai thùng cũ nhất. Khi hỏi thì cộng các thùng mới hơn và thêm nửa thùng biên.
- *Vì sao giải được:* các thùng mới hơn có đủ mọi cỡ nhỏ hơn, nên phần đoán không quá nửa đáp số.
- *Khác ba thuật toán trước:* DGIM nhớ vị trí, chỉ đếm trong cửa sổ, và bảo đảm chắc chắn chứ không theo xác suất.
- *Chỗ hổng:* trang không định nghĩa b*, không có bước thêm thùng mới, không có bước xóa thùng hết hạn. **Không rút ra được từ trang chiếu (lec09-s06-04).** Trong hình nhỏ, nhãn "T = 4" nằm trên thùng cũ nhất, còn "+4/2" nằm dưới các thùng mới. Nếu đọc theo hình, tôi sẽ hiểu sai T là gì.

**Phần tử phổ biến**
- *Ý tưởng:* mỗi phần tử có một điểm, điểm nhạt dần theo thời gian, chỉ giữ điểm đủ lớn.
- *Các bước:* mỗi lượt nhân mọi điểm với 1 − c, cộng 1 cho phần tử vừa đến, xóa điểm dưới ngưỡng θ.
- *Vì sao giải được:* tổng điểm nhỏ hơn 1/c nên có ít hơn 1/(cθ) điểm.
- *Chỗ hổng:* mạch này không hề nhắc "cửa sổ suy giảm mũ". Trang không nói điểm là gì (tổng trọng số (1 − c)^tuổi) và không nói thuật toán khác DGIM ở đâu (không cắt cứng, chạy cho mọi phần tử). 0,768 trong "3/4 < 0,768" là gì cũng không rõ. **Không rút ra được từ trang chiếu (lec09-s06-04).**

**Điểm chung bị thiếu:** trang không nói vì sao bài đi từ thuật toán này sang thuật toán kia. Chuỗi giới hạn → cải tiến là FM → gộp → AMS → Count-Min → DGIM → suy giảm mũ. **Không rút ra được từ trang chiếu (cả mạch).**

### 3. Các công thức và con số chính

- **"147 bit"** (lec09-s06-01): **không rút ra được từ trang chiếu**. Thực ra đó là 21 hàm × 7 bit.
- **"≤ 2 130 bit"** (lec09-s06-01): **không rút ra được từ trang chiếu**. Thực ra đó là 60 thùng × 35 bit + 30 bit.
- **"> 469 nghìn lần"** (lec09-s06-01): tự suy được là 10⁹ / 2 130.
- **"14 000 ô"** (lec09-s06-01): **không rút ra được từ trang chiếu**. Thực ra đó là 2 000 × 7.
- **"0,1%" và "0,01"** (lec09-s06-01): đọc được là ngưỡng thừa và xác suất. Gốc của chúng (κ = 100, ε = 0,1) **không rút ra được từ trang chiếu**.
- **"lệch > 8 lần: ≤ 0,0029"** (lec09-s06-01, lec09-s06-03): đọc được ý nghĩa. Nguồn gốc (mẹo trung vị) **không rút ra được từ trang chiếu**.
- **"độ dài × (2v − 1)"** (lec09-s06-03): độ dài dòng nhân với một số lẻ ứng với vị trí. Tổng các số lẻ của u ra f_u². Vai trò của thừa số "độ dài" **không rút ra được từ trang chiếu**.
- **"εr/κ", "2^{−t}", "δ"** (lec09-s06-03): **không rút ra được từ trang chiếu**, vì không ký hiệu nào được định nghĩa.
- **"T + |b*|/2"** (lec09-s06-04): T là "thùng mới hơn". Trang không nói T là tổng cỡ hay số thùng, và |b*| không được định nghĩa: **không rút ra được từ trang chiếu**.
- **"tổng < 1/c: dưới 1/(cθ) điểm"** (lec09-s06-04): mỗi điểm giữ lại ít nhất θ, nên số điểm nhỏ hơn tổng chia θ. Vì sao tổng nhỏ hơn 1/c (cấp số nhân) **không rút ra được từ trang chiếu**.
- **"5 vị trí đầu: kỳ vọng 93, thật 59"** (lec09-s06-05): cách ra 93 = 15 × 31/5 **không rút ra được từ trang chiếu**.
- **"thùng 8 cạnh 1: đoán 1 + 8/2 = 5, thật 2"** (lec09-s06-05): đọc được 1 là thùng mới hơn và 8/2 là nửa thùng biên. "Thật 2" là 1 cộng một bit của thùng 8: phải đoán mới ra.

---

## Nhận xét từng trang

### lec09-s06-00 (trang tiêu đề)
- Câu chủ đề "mỗi đại lượng một cấu trúc, mỗi bảo đảm một giả thiết" tốt.
- Từ khóa "bộ nhớ" không có cột tương ứng trong hai bảng tổng kết (lec09-s06-03, lec09-s06-04).

### lec09-s06-01 (vấn đề trung tâm)
- **Hình hay:** trục log chung làm khoảng cách 5–7 bậc lộ ra ngay. Nhưng trang **không đối xứng**: lec09-s01-05 có ba yêu cầu, hình chỉ có hai khung. Count-Min chỉ có một dòng chữ phía trên.
- Câu "Giả thiết: FM: băm lý tưởng." đứng giữa dòng Count-Min và hình nên khó biết nó gắn với cái gì. Giả thiết của Count-Min (hàng độc lập, phổ dụng) không có.
- Câu kết chỉ nêu DGIM (469 nghìn lần). FM còn ấn tượng hơn: 2³²/147 ≈ 29 triệu lần, nhưng không được nêu.
- Hai loại sai số đặt cạnh nhau mà không giải thích. "Lệch 8 lần" là sai theo hệ số và chỉ đúng với một xác suất. "Sai 50%" là sai tương đối và luôn đúng. Đây là điểm đáng nhấn nhất của trang, nên tô màu hai loại khác nhau.
- Trang ghi sẵn FM, DGIM, Count-Min cho đúng ba yêu cầu mà lec09-s06-02 hỏi ngay sau đó. **Câu hỏi tổng hợp bị lộ đáp án.**

### lec09-s06-02 (câu hỏi tổng hợp)
- Câu hỏi nêu năm lựa chọn nhưng chỉ có ba dòng. AMS và phần tử phổ biến không bao giờ là đáp án, nên sinh viên không luyện được việc phân biệt.
- Trang chỉ có cột "Chọn", không có lý do. Các bài tập ở mạch khác đều có "Lời giải".
- **Dòng 3 mơ hồ.** "Như trên" kế thừa "hỏi sau", tức không biết trước IP nào sẽ được hỏi. Khi đó phải giữ một DGIM cho mỗi IP, khoảng 2³² × 2 130 bit ≈ 1,1 TB, mâu thuẫn với "≤ 2 130 bit" ở lec09-s06-01 (vốn ghi "một IP"). Đúng chỗ này lec09-s05-01 đã chỉ ra "10⁸ DGIM: 26,6 GB" và dẫn sang suy giảm mũ.

### lec09-s06-03 (đếm trên toàn dòng)
- Cột "Vì sao đúng" là ý hay: mỗi chứng minh rút còn một dòng.
- Ô "Flajolet–Martin (F₀)" bị ngắt dòng ngay sau dấu "(".
- Các hình nhỏ chỉ rộng khoảng 1/10 trang. Trên máy chiếu không đọc được 15 ô AMS hay ba cột Count-Min.
- "15·7 = 105" làm mất liên hệ với 2v − 1. Con số 105 khác xa F₂ = 59 mà không có lời nào. Cột Bảo đảm của AMS chỉ ghi "không chệch", trong khi lec09-s03-09 đã có số: một biến lệch chuẩn 61%, trung bình 100 biến còn 6%.
- Count-Min ghi "mọi hàng lớn: ≤ 2^{−t}" quá nén. Ký hiệu t, ε, κ, δ không được định nghĩa, và trang thiếu m = ⌈2κ/ε⌉, t = ⌈log₂(1/δ)⌉.

### lec09-s06-04 (đếm trong cửa sổ)
- **Lỗi hình:** "T = 4" đặt trên thùng cỡ 8 (cũ nhất), còn "+4/2" đặt dưới các thùng 2, 1, 1. Hai nhãn nằm ngược với thứ chúng chỉ. Vạch k = 10 gần như không thấy.
- b* không được định nghĩa. Bước "xóa thùng hết hạn" và cấu trúc "thùng = (cỡ, mốc phải)" bị bỏ.
- Dòng "phần tử phổ biến" thiếu đại lượng (các dòng khác đều có F₀, F₂, f_u, y_k). Khái niệm "cửa sổ suy giảm mũ" không xuất hiện.
- Ô "Vì sao đúng" của dòng này thực ra là cận bộ nhớ. Tính đúng (điểm giữ ≤ điểm thật, lec09-s05-06) lại nằm lẫn trong cột Bảo đảm.

### lec09-s06-05 (giả thiết không được bỏ)
- Đây là trang có giá trị nhất về sư phạm: mỗi giả thiết đi kèm một phản ví dụ, hiện dần theo lượt bấm.
- Tuy vậy, mọi ô đều là chữ nén và thiếu số đối chiếu:
  - "băm lại: R theo độ dài" nên viết rõ hơn: u lặp 10⁶ lần thì R ≈ 20, ước lượng khoảng 10⁶ dù d = 1 (nối lec09-s02-12).
  - "trùng: sai không giảm" nên có số: ≤ 0,143 thay vì ≤ 0,0029.
  - "chung hàm: thêm hàng vô ích" nên có số: ≤ 1/2 thay vì 2^{−t}.
  - "thùng 8 cạnh 1" thiếu hình và thiếu kết luận "sai 150% > 50%".
  - "tổng không chặn" thiếu hệ quả: số điểm không còn bị chặn bởi 1/(cθ).
- Thiếu giả thiết băm lý tưởng của FM (đang lạc sang lec09-s06-01). Phản ví dụ có sẵn ở lec09-s02-03: "2x mod 32 luôn chẵn, 2^R ≥ 2 dù d = 1".
- Thiếu giả thiết "phổ dụng" của Count-Min.

### lec09-s06-06 (tài liệu tham khảo)
- "Câu 1 của câu hỏi ôn cuối chương" không cho biết nội dung câu đó.
- Trang không có bài tập cuối mạch đúng nghĩa (xem mục dưới).

---

## Kiểm trình tự trình bày (NT-DSFA-14)

Mạch tổng kết không giới thiệu thuật toán mới. Vì vậy không cần các bước ví dụ, mã giả, chạy tay hay cài đặt, và việc vắng các bước đó **không** tính là lệch. Ứng dụng thực tế không bị nhắc lại, **đúng** quy tắc "ứng dụng nêu một lần ở mạch 1".

Các chỗ lệch:

1. **Bài tập cuối mạch đặt sai chỗ.** Câu hỏi tổng hợp ở lec09-s06-02 nằm giữa mạch, trước các bảng tổng kết, và đáp án của nó đã hiện ở lec09-s06-01. Trang cuối lec09-s06-06 chỉ là danh sách bài về nhà.
2. **Bước "đánh giá" không được tổng kết đủ.**
   - Hai bảng ở lec09-s06-03 và lec09-s06-04 thiếu cột bộ nhớ và thời gian mỗi phần tử. Bộ nhớ chỉ có cho FM và DGIM ở lec09-s06-01.
   - Bất biến chỉ xuất hiện gián tiếp: "lặp không đổi R" có, nhưng bất biến "điểm giữ ≤ điểm thật" của phần tử phổ biến thì không.
   - Không nhắc trường hợp tốt nhất và xấu nhất, ví dụ DGIM gộp xấu nhất 30 lượt nhưng khấu hao 1 lượt.
3. **Chuỗi "cải tiến (lặp lại từ ý tưởng)" bị mất.** Bài thật ra là một chuỗi, mỗi bước sửa giới hạn của bước trước:
   - FM trả lũy thừa của 2 và hay lệch → gộp bằng trung bình nhóm và trung vị.
   - F₀ không phân biệt dòng đều với dòng lệch → AMS.
   - F₂ không chỉ ra phần tử nào → Count-Min.
   - Đếm toàn dòng không biết vị trí → DGIM.
   - Mỗi phần tử một DGIM thì quá tốn và cắt cứng → suy giảm mũ.

   Hai bảng xếp năm cấu trúc như năm thứ độc lập. Gộp ước lượng chỉ còn chữ "trung vị". AMS khi chưa biết độ dài dòng (hồ chứa) bị bỏ hẳn.
4. **Giả thiết đặt lệch chỗ:** "FM: băm lý tưởng" nằm ở lec09-s06-01 chứ không ở bảng giả thiết lec09-s06-05.

---

## Trần trang (NT-DSFA-16)

Phần giảng hiện có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang**, đúng bằng trần. Mọi đề xuất dưới đây **giữ nguyên 7 trang** của mạch: chỉ sắp lại thứ tự và thay nội dung trong trang. Nếu muốn có một trang riêng cho sơ đồ chọn thuật toán, có thể **gộp lec09-s06-06 vào trang câu hỏi tổng hợp**: chuyển tài liệu tham khảo sang "Ghi chú bài giảng" và đặt dòng "Về nhà / Bài 10" dưới đáy trang câu hỏi.

---

## Đề xuất (xếp theo mức ưu tiên)

### Đề xuất 1. Sắp lại thứ tự, không thêm trang

Thứ tự mới:

lec09-s06-00 → lec09-s06-01 → lec09-s06-03 → lec09-s06-04 → lec09-s06-05 → **lec09-s06-02 (chuyển xuống cuối)** → lec09-s06-06

Câu hỏi tổng hợp trở thành bài tập cuối mạch, đúng NT-DSFA-14. Từ khóa trên lec09-s06-00 sửa thành "trả lời vấn đề · chọn cấu trúc · giả thiết".

### Đề xuất 2. lec09-s06-01: "Trả lời vấn đề trung tâm", đủ ba khung

**Dòng đầu** nhắc lại câu hỏi của lec09-s01-05, trích nguyên văn: "Nhớ ít hơn nhiều thì sai bao nhiêu?"

**Hình:** ba khung xếp dọc trên một trục log từ 10² tới 10¹², mỗi khung hiện ở một lượt bấm.

| Khung | Thanh gần đúng | Thanh đếm đúng | Mũi tên tỉ lệ | Nhãn bảo đảm |
|---|---|---|---|---|
| IPv4 khác nhau | FM: 21 × 7 = 147 bit | 2³² bit = 512 MiB | "> 29 triệu lần" | "lệch > 8 lần: ≤ 0,0029", màu cam, biểu tượng xúc xắc, ghi "giả thiết: băm lý tưởng, 21 hàm độc lập" |
| Lượt một IP, hỏi sau | Count-Min: 2 000 × 7 ô × 30 bit = 420 000 bit ≈ 52,5 KB | mỗi IP một bộ đếm 30 bit: 2³² × 30 bit ≈ 1,3·10¹¹ bit ≈ 16 GB | "≈ 307 nghìn lần" | "thừa > 0,1% r: ≤ 0,01", màu cam, ghi "hàng độc lập, phổ dụng" |
| Một IP biết trước, 10⁹ lượt cuối | DGIM: 60 thùng × 35 bit + 30 = 2 130 bit | 10⁹ bit = 125 MB | "> 469 nghìn lần" | "sai ≤ 50%, luôn đúng", màu xanh, biểu tượng khóa, ghi "tất định, không cần giả thiết" |

**Chú thích màu:** cam là "đúng với xác suất", xanh là "luôn đúng". Ghi thêm "FM: sai theo hệ số; DGIM, Count-Min: sai theo lượng cộng thêm".

**Câu kết:** "Nhớ ít hơn 5–7 bậc; đổi lại là sai có cận, và với FM, Count-Min chỉ đúng với một xác suất."

### Đề xuất 3. lec09-s06-03 và lec09-s06-04: bảng đủ "đánh giá" và nối thành chuỗi cải tiến

**Cột mới:** Thuật toán | Giữ gì, làm gì (kèm hình) | Vì sao đúng (bất biến) | Bảo đảm · bộ nhớ.

**Dưới tên mỗi thuật toán** thêm một dòng xám ghi giới hạn của thuật toán trước:
- AMS: "F₀ không tách dòng đều với dòng lệch"
- Count-Min: "F₂ không chỉ ra phần tử"
- DGIM: "toàn dòng không biết vị trí"
- Phổ biến: "mỗi phần tử một DGIM: 26,6 GB, biên cứng"

**Hiện từng hàng theo lượt bấm**, để hình mỗi hàng được cao khoảng 1/5 trang.

**FM**
- Hình: dãy 5 bit 11100, đuôi 00 tô cam, bên cạnh ô thanh ghi "R = 2 → 2^R = 4".
- Bên dưới: 21 ô R, mũi tên "trung vị", vì trung bình bị một giá trị lớn kéo lệch.
- Bộ nhớ: 7 bit mỗi hàm.

**AMS**
- Hình: 15 ô cỡ đủ đọc, ô 6 viền đậm, các ô 9, 13, 14 nối cung.
- Nhãn: "v = 4 → 15·(2·4 − 1) = 105; F₂ thật = 59".
- Ghi chú: "một biến lệch chuẩn 61%; trung bình 100 biến: 6%".
- Bộ nhớ: s cặp (phần tử, bộ đếm).

**Count-Min**
- Hình: ba cột chồng 104, 78, 90, mỗi cột có đáy f_u cùng cao và phần nhiễu gạch chéo.
- Viết lại "vì sao đúng" thành: "nhiễu ≥ 0 nên không thấp; mỗi hàng nhiễu lớn với xác suất ≤ 1/2; t hàng độc lập: ≤ 2^{−t}".
- Ghi kèm: m = ⌈2κ/ε⌉, t = ⌈log₂(1/δ)⌉; ε: phần được sai, κ: mức phần tử chiếm 1/κ dòng.
- Bộ nhớ: mt bộ đếm.

**DGIM**
- Hình: thùng vẽ tỉ lệ theo cỡ 8, 4, 4, 2, 1, 1, vạch k = 10 đậm.
- Sửa nhãn: ngoặc "T = 2 + 1 + 1 = 4" **phía trên các thùng 2, 1, 1**; "+ |b*|/2 = 4/2" **dưới thùng biên (4, r−8)** tô xanh lục.
- Ghi chú: "b*: thùng cũ nhất còn chạm đoạn hỏi".
- Chú thích thêm: thêm thùng (1, r); xóa thùng có mốc ≤ r − N.
- Bộ nhớ: O(log² N), 2 130 bit khi N = 10⁹.

**Phần tử phổ biến**
- Đổi tên hàng thành "Suy giảm mũ → phần tử phổ biến (D_r(u) ≥ θ)".
- Hình: ba cột a 1/4, b 1/2, c 1 có nhãn phần tử, vạch θ = 1/2, cột a gạch đỏ "xóa".
- Bất biến: "điểm giữ ≤ điểm thật", đặt ở cột "vì sao đúng".
- Cận "< 1/(cθ) điểm" chuyển sang cột bộ nhớ.
- Ghi rõ: "a: giữ 3/4, thật 0,768".

### Đề xuất 4. lec09-s06-05: thêm cột "Số đối chiếu" và hình nhỏ cho DGIM

**Hai cột hiện ở hai lượt bấm:** "Bỏ đi thì" và "Số đối chiếu".

| Giả thiết | Bỏ đi thì | Số đối chiếu |
|---|---|---|
| FM: băm lý tưởng (dòng mới) | băm có cấu trúc làm lệch đuôi | 2x mod 32 luôn chẵn: 2^R ≥ 2 dù d = 1 |
| FM: h cố định | mỗi lần lặp là một lần thử mới | u lặp 10⁶ lần: R ≈ 20, ước lượng khoảng 10⁶, d = 1 |
| Trung vị: các ước lượng độc lập | 21 ước lượng như một | ≤ 0,143 thay vì ≤ 0,0029 |
| AMS: vị trí đều | vị trí đầu có v lớn nên thừa | 15 × (9+7+5+5+5)/5 = 93, thật 59 |
| Count-Min: hàng độc lập, phổ dụng | t hàng như một hàng | ≤ 1/2 thay vì 2^{−t} |
| DGIM: đủ cỡ, không giảm | phần cộng đủ quá nhỏ | thùng 8 cạnh thùng 1, π = 1: đoán 5, thật 2, sai 150% |
| Phổ biến: mỗi lượt cộng 1 | tổng không chặn | số điểm không còn < 1/(cθ) |

**Hình nhỏ cho dòng DGIM:** hai thùng [8][1], vạch hỏi cắt thùng 8 ngay sát mốc phải. Phần đoán 4 tô đỏ, phần thật 1 tô xanh.

### Đề xuất 5. lec09-s06-02 (chuyển xuống cuối): câu hỏi phân biệt thật sự, có lời giải

Đổi sang tình huống mới để không trùng đáp án lec09-s06-01. Mỗi dòng hiện "Chọn" và "Vì sao" ở cùng một lượt bấm.

| Yêu cầu | Chọn | Vì sao |
|---|---|---|
| Số người dùng khác nhau của hai máy chủ, gộp lại | FM | gộp bằng max(R′, R″) |
| Lưu lượng dồn vào ít IP hay trải đều? | AMS | đo F₂, như 910 với 8 110 ở lec09-s01-09 |
| Số lượt của URL x, x biết lúc hỏi | Count-Min | — |
| Số yêu cầu lỗi trong 10⁶ yêu cầu cuối | DGIM | trên dòng bit "lỗi" |
| Mọi sản phẩm đang được mua nhiều | phần tử phổ biến | — |
| **Dòng bẫy:** số lượt của một IP trong 10⁹ lượt cuối, IP chỉ biết lúc hỏi | không có cấu trúc nào trong bài vừa nhỏ vừa đúng | DGIM cho mọi IP tốn khoảng 1,1 TB; đổi sang suy giảm mũ |

**Lượt bấm cuối** hiện một cây quyết định nhỏ:
- Nút gốc: "đếm trên toàn dòng hay gần đây?"
- Nhánh toàn dòng: F₀ → FM, F₂ → AMS, f_u → Count-Min.
- Nhánh gần đây: cửa sổ cứng, một dòng bit → DGIM; trọng số giảm dần, mọi phần tử → phổ biến.

Lá ghi tên thuật toán, một con số bộ nhớ và nhãn màu cam hoặc xanh như ở lec09-s06-01.

### Đề xuất 6. lec09-s06-06
Ghi rõ nội dung "câu 1 của câu hỏi ôn cuối chương", hoặc thay bằng mã bài tập cụ thể.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

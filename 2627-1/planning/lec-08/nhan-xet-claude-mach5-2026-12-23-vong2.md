# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chọn số hàm băm và cỡ mảng bit", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 9 trang (lec08-s05-00, lec08-s05-01, lec08-s05-02, lec08-s05-03, lec08-s05-04, lec08-s05-05, lec08-s05-06, lec08-s05-07, lec08-s05-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chọn số hàm băm và cỡ mảng bit" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 9 trang của phần này, đúng thứ tự trình chiếu (lec08-s05-00, lec08-s05-01, lec08-s05-02, lec08-s05-03, lec08-s05-04, lec08-s05-05, lec08-s05-06, lec08-s05-07, lec08-s05-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 5 (lec08-s05): Chọn số hàm băm và cỡ mảng bit. Nhận xét bản sau chỉnh sửa

Tôi đã đọc 9 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Các số trên trang đã được tính lại và đều đúng: p(5), p(6) với β = 8; p(6), p(7) với β = 9 và β = 10; β* ứng với p₀ = 0,01 và p₀ = 0,0215; 0,008229; cận "≤ 3 vòng"; bài tập 08.7.

**Tóm tắt.** Tác giả sửa đúng ba chỗ hụt lớn nhất về lý lẽ của bản trước:
- nghĩa của hai thừa số trong g(θ) ở lec08-s05-03;
- lý do của điều kiện dừng và cận số vòng ở lec08-s05-07;
- vì sao phải kiểm lại sau khi làm tròn ở lec08-s05-05.

Gần như chưa đề xuất nào về **hình** và **cấu trúc** được làm. Còn thiếu: số trong ô phóng to, nhãn hai lực, trục số, hình bậc thang, khung Đầu vào/Đầu ra, trang Cài đặt, phần Cải tiến và bài tập cho thuật toán chính. Bản sửa còn làm nảy sinh hai chỗ dễ gây hiểu sai: chữ "kiểm lại" mang hai nghĩa, và "mọi k trượt" ở lec08-s05-07.

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang. Ký hiệu lấy từ mạch 4: m là số khóa, n là số bit, k là số hàm băm, p_FP là tỷ lệ cho qua nhầm.*

### 1. Ý đồ của phần này

Mạch 4 cho công thức p(k), một cận dưới của tỷ lệ cho qua nhầm, nhưng chưa nói nên dùng bao nhiêu hàm băm và bao nhiêu bit. Mạch này trả lời hai câu hỏi:
- **Câu thuận:** biết số bit mỗi khóa β, chọn k thế nào? Với lọc thư (β = 8) thì chọn k = 6, và khoảng 2,16 % thư lạ lọt.
- **Câu ngược:** muốn tỷ lệ lọt không quá p₀ thì cần ít nhất bao nhiêu bit mỗi khóa? Ví dụ p₀ = 1 % cần 1,25 GB.

Mạch đi theo thứ tự: đồ thị p theo k (s05-01), định lý về k tối ưu và chứng minh (s05-02, s05-03), bài toán ngược (s05-04), rồi thuật toán ĐỊNH-CỠ-BLOOM, ví dụ, tính đúng và bài tập (s05-05 → s05-08).

Chỗ hụt:
- "β = 8: lọc thư" chỉ là một nhãn trong hình. Sinh viên phải tự nhớ rằng 1 GB chia cho 10⁹ địa chỉ thì được 8 bit mỗi khóa.
- Câu "1 % cần 1,25 GB, vượt ngân sách 1 GB của mạch 1" không có trên trang.
- **Không rút ra được từ trang chiếu (lec08-s05-04, s05-05, s05-07): ĐỊNH-CỠ-BLOOM bảo đảm p_FP thật ≤ p₀, hay chỉ bảo đảm cận dưới p(k) ≤ p₀.** Trang s05-04 nói "đủ khi cận trên ≤ p₀, kiểm lại", nhưng dòng "▷ kiểm lại" trong mã giả ở s05-05 lại kiểm p(k).

### 2. Các phương pháp và thuật toán

**(a) Chọn k khi biết β (Định lý 08.28, Hệ quả 08.29, CHỌN-K)**
- **Ý tưởng:** chọn k sao cho khoảng nửa mảng là bit 1.
- **Cách làm:**
  1. Tính k* bằng β nhân ln 2.
  2. Nếu k* nhỏ hơn 1 thì lấy k = 1.
  3. Nếu không, tính p ở hai số nguyên kề k* và lấy số cho p nhỏ hơn.
- **Vì sao giải được:** có hai lực ngược chiều (câu cuối của s05-01).
  - Thêm một hàm băm thì khóa lạ phải trúng thêm một bit 1, nên p giảm.
  - Nhưng mảng cũng đầy hơn, nên p tăng.
  - p giảm rồi tăng, nên số nguyên tốt nhất nằm ngay cạnh đáy. Dải dưới của hình cho thấy đáy rơi đúng chỗ mật độ bit 1 bằng 1/2.
- **Khác trước:** mạch 4 cố định k = 1 hoặc 2 rồi tính p; ở đây k được chọn theo β.
- **Kể lại được.** Chỉ có hai nhãn "thêm bit thử" và "mảng đầy hơn" trên hình là quá cụt. Ô phóng to không có số và phóng đại chênh lệch: chấm 5 trông cao hơn chấm 6 rất nhiều, trong khi thực tế chỉ chênh khoảng 0,5 %.

**(b) Chứng minh qua đổi biến θ (s05-03)**
- **Ý tưởng:** viết ln p thành −β nhân tích (log tỷ lệ bit 0) × (log tỷ lệ bit 1). Đổi vai bit 0 và bit 1 thì tích không đổi, nên tích lớn nhất ở giữa, tức nửa mảng là 0.
- **Cách làm:**
  1. Đặt θ là tỷ lệ bit 0.
  2. Viết ln p = −β·g(θ). Hai thừa số của g nay có nhãn ln Pr[bit=0] và ln Pr[bit=1].
  3. g đối xứng quanh 1/2.
  4. g tăng trên nửa trái, nên đỉnh nằm ở 1/2, suy ra k* = β ln 2.
- **Kể lại được.** Đây là chỗ sửa tốt nhất của bản này. Còn yếu một điểm: bước 3 chỉ dựa vào "(hình)". Sinh viên thấy được *rằng* g tăng nhưng không có lý do *vì sao* tích cân bằng thì lớn nhất. Một câu kiểu "giống x(1−x): một thừa số lớn thì thừa số kia nhỏ" sẽ đủ.

**(c) Bài toán ngược (Mệnh đề 08.31)**
- **Ý tưởng:** ở k tốt nhất, mỗi lần thử lọt 1/2. Vậy cần log₂(1/p₀) lần thử, và mỗi lần thử tốn khoảng 1,44 bit mỗi khóa.
- **Cách làm:** đếm số lần "chia đôi" để xuống tới p₀, rồi nhân với 1,44. Muốn p₀ nhỏ đi 10 lần thì thêm khoảng 4,8 bit mỗi khóa.
- **Vì sao giải được:** sinh viên phải tự nối với s05-02 (p nhỏ nhất bằng (1/2)^{k*}). Trang chỉ bắt đầu bằng "2^{−k*} ≤ p₀" mà không nói vì sao xét 2^{−k*}.
- **Khác (a):** đầu vào là p₀, không phải β.
- **Chỗ hụt:**
  - Chú thích (2) "bit mỗi bit thử" vẫn bắt sinh viên tự suy β = k*/ln 2. Chữ "bit" đang mang hai nghĩa.
  - **Không rút ra được từ trang chiếu (lec08-s05-04): "cận trên" trong dòng "Đủ cho p_FP ≤ p₀: cận trên ≤ p₀" là cận nào.** Công thức q^k + k/(2√n) chỉ có ở mạch 4.

**(d) ĐỊNH-CỠ-BLOOM**
- **Ý tưởng:** lấy β* làm tròn lên, chọn k nguyên, kiểm lại; chưa đạt thì thêm một bit mỗi khóa.
- **Cách làm:**
  1. Làm tròn β* lên.
  2. Gọi CHỌN-K.
  3. Nếu p(k) ≤ p₀ thì trả n = β·m và k.
  4. Nếu không, tăng β thêm 1 và lặp lại.
- **Vì sao cần kiểm lại:** β* chỉ đúng khi k là số thực. Với k nguyên, p cao hơn đáy một chút. p₀ = 0,0215 rơi đúng vào khe ấy (chuỗi 0,02142 < 0,0215 < 0,021577), nên β = 8 trượt.
- **Vì sao dừng nhanh:** khi β ≥ β* + 1,44, lấy k₀ = ⌊β ln 2⌋ thì mật độ không quá 1/2 và p ≤ 2^{−k₀} ≤ p₀. Do đó chạy không quá 3 vòng (s05-07).
- **Khác (c):** (c) chỉ cho cận dưới của β; (d) cho một cặp (β, k) dùng được.
- **Chỗ hụt:**
  - Bước "β ≥ β* + 1/ln 2 ⇒ k₀ ≥ log₂(1/p₀) ⇒ đạt" bị nén thành một dòng. Sinh viên khá tự nối được, sinh viên trung bình thì không.
  - Mục 3 của s05-07, "k tốt nhất trượt thì mọi k trượt", **sai nếu đọc theo nghĩa k thực.** Với β = 8, k* = 5,545 cho 0,02142 ≤ 0,0215, tức k thực vẫn đạt. Phải là "mọi k **nguyên**".
  - Tính đúng hiện nói về p(k), không phải p_FP (xem ý 1).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| p(k) = (1 − e^{−k/β})^k (s05-01, s05-02) | (1) mật độ bit 1, là xác suất một lần thử trúng bit 1; (2) số lần thử; lũy thừa: khóa lạ phải trúng cả k lần | Được |
| k* = β ln 2, p(k*) = (1/2)^{k*} (s05-02) | Ở k*, nửa mảng là 1, mỗi lần thử lọt 1/2, thử k* lần | Được |
| ln p = −β·ln θ·ln(1−θ) (s05-03) | θ là tỷ lệ bit 0; hai thừa số là log xác suất bit 0 và bit 1; −β là hệ số; p nhỏ nhất khi tích lớn nhất | Được (mới sửa). Chưa rõ vai trò "k = β·ln(1/θ): thêm hàm băm thì ít bit 0 hơn" |
| β* = log₂(1/p₀)·(1/ln 2) (s05-04) | (1) số lần thử cần, mỗi lần lọt 1/2; (2) số bit mỗi khóa cho một lần thử | (1) được; (2) phải tự suy |
| "Chia p₀ cho 10: thêm 3,32·1,44 ≈ 4,8 bit" (s05-04) | log₂10 lần thử, mỗi lần 1,44 bit | Được |
| "β − ⌈β*⌉ + 1 vòng" (s05-05) | Số giá trị β đã thử | Được |
| k₀ = ⌊β ln 2⌋, p ≤ 2^{−k₀}, β ≥ β* + 1/ln 2, ≤ 3 vòng (s05-07) | k₀ không vượt k* nên mật độ ≤ 1/2, mỗi lần thử lọt ≤ 1/2 | Được một phần. Phép suy "β ≥ β* + 1/ln 2 ⇒ k₀ ≥ log₂(1/p₀)" và "⇒ ≤ 3 vòng" không có trên trang |
| p_FP ≤ 0,008229 (s05-07) | Cận trên của p_FP với β = 10, k = 7 | **Không rút ra được từ trang chiếu (lec08-s05-07)**: không có công thức hay phép cộng 0,008194 + 7/(2·10⁵) |

---

## Đối chiếu với nhận xét trước

| # | Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Chú thích hai thừa số của g | s05-03 | **Đã làm, tốt** | Nhãn ≈ ln Pr[bit=0], ≈ ln Pr[bit=1]. Đối xứng nay nói bằng lời ("đổi vai bit 0 và bit 1, hai thừa số đổi chỗ"). Các bước được đánh số 1–3 |
| 2 | Lý do cận 2^{−⌊β ln 2⌋} ở điều kiện dừng | s05-07 | **Đã làm** | "mật độ ≤ 1/2, p ≤ 2^{−k₀}". Đã thêm cận "≤ 3 vòng" (đúng: ⌈β*⌉ + 2 > β* + 1/ln 2), nhưng phép suy còn nén quá |
| 3 | Câu ý tưởng nói rõ khe làm tròn | s05-05 | **Đã làm, tốt hơn** | "chỉ đủ khi k thực; k nguyên thì kiểm lại, thiếu thì tăng β". Chưa có số hay hình của khe |
| 4 | Điều kiện đủ cho p_FP thật | s05-04, s05-07 | Một phần | Có "Đủ cho p_FP ≤ p₀: cận trên ≤ p₀, kiểm lại" và "Lưu ý". Chưa nêu cận nào; mã giả vẫn kiểm p(k); chữ "kiểm lại" thành hai nghĩa |
| 5 | Dòng bài toán ở s05-01 | s05-01 | Một phần | Có nhãn "β = 8: lọc thư" trong hình; chưa có câu bài toán |
| 6 | Tên "xấp xỉ chuẩn" so với "dạng mũ" | s05-01 | Một phần | Đã thêm "cận dưới của p_FP"; tên vẫn khác lec08-s04-10 |
| 7 | Nửa câu "p nhỏ nhất bằng 2^{−k*}" | s05-04 | Một phần | Dòng dẫn bắt đầu bằng 2^{−k*}, không ghi lý do |
| 8 | Chuỗi bất đẳng thức thành trục số | s05-06 | Một phần | Đã có nhãn k*, p₀, k=6, k=5 dưới từng số; chưa phải trục số, chưa có "khe" |
| 9 | Nối 1 GB với 1,25 GB | s05-06 | Một phần | "1,25 GB" có trong bảng; không so với ngân sách 1 GB |
| 10 | Tốt nhất, xấu nhất, trung bình | s05-07 | Một phần | Có "≤ 3 vòng"; không nêu tốt nhất và trung bình |
| 11 | Ô phóng to ghi ba số, nhãn "phóng đại" | s05-01 | **Chưa** | Ảnh vẫn chỉ có nhãn 5 và 6. Mô tả hình trong `mach.md` nói có số, nên mô tả và ảnh đang lệch nhau |
| 12 | Nhãn hai lực thay "thêm bit thử", "mảng đầy hơn" | s05-01 | **Chưa** | |
| 13 | Ghi hai đầu dải mật độ (0,12; 0,71) | s05-01 | **Chưa** | |
| 14 | Đổi "bit thử" thành "lần thử" | s05-01, 02, 04 | **Chưa** | |
| 15 | Gộp s05-02 vào s05-01 | | **Chưa** | |
| 16 | Dòng khép 1 GB: k = 6, 2,16 %, khoảng 21 600 lần tra đĩa | s05-02 | **Chưa** | Con số 21 600 ở lec08-s06-01 vẫn chưa được tính ở đâu |
| 17 | Khung Đầu vào/Đầu ra cho bài toán ngược | s05-04 | **Chưa** | |
| 18 | Chú thích (2) thành "β = k*/ln 2" | s05-04 | **Chưa** | |
| 19 | Hình β theo p₀ | s05-04 | **Chưa** | |
| 20 | Chuyển "Chi phí" sang trang đánh giá | s05-05 | **Chưa** | |
| 21 | Bảng ví dụ theo vòng lặp, tô dòng mã giả | s05-06 | **Chưa** | Đã viền ô "β = 9" (điểm cộng nhỏ) |
| 22 | Hình bậc thang | s05-07 | **Chưa** | Trang vẫn chỉ có 5 dòng chữ |
| 23 | Mục 3 dẫn Hệ quả 08.29 | s05-07 | **Chưa** | |
| 24 | Tiêu đề "β nguyên nhỏ nhất" | s05-07 | **Chưa** | Vẫn ghi "số bit nhỏ nhất" |
| 25 | Câu (c) luyện ĐỊNH-CỠ-BLOOM | s05-08 | **Chưa** | |
| 26 | Trang Cài đặt và Cải tiến | | **Chưa** | |

**Đánh giá chung:** 3 đề xuất làm tốt, 7 làm một phần, 16 chưa làm. Phần đã sửa tập trung vào lý lẽ bằng chữ và làm đúng chỗ. Phần chưa sửa gần như toàn bộ là hình và cấu trúc, nên điểm Trực quan hóa và Mạch dẫn dắt gần như không đổi.

---

## Vấn đề còn lại, xếp theo mức ưu tiên

1. **ĐỊNH-CỠ-BLOOM bảo đảm cái gì (s05-04, s05-05, s05-07).**
   - "kiểm lại" ở s05-04 nghĩa là kiểm cận trên của p_FP; "▷ kiểm lại" ở s05-05 kiểm p(k), tức cận dưới.
   - "Đầu ra … β nguyên nhỏ nhất **đạt**" không nói đạt điều kiện nào.
   - Sinh viên không biết bộ lọc trả về có thật sự cho p_FP ≤ p₀ hay không.
2. **Mục 2 và 3 ở s05-07 lẫn k thực với k nguyên.**
   - Mục 2: "Lúc đầu: β < β*" dễ đọc thành "β ban đầu < β*", trong khi β ban đầu là ⌈β*⌉ ≥ β*. Ý đúng là "mọi số nguyên dưới ⌈β*⌉ đều nhỏ hơn β*".
   - Mục 3: "mọi k trượt" sai với k thực (xem 2d). Phải là "mọi k nguyên (Hệ quả 08.29)".
3. **Ô phóng to (s05-01) không có số** và phóng đại chênh lệch 0,5 % thành chênh lệch lớn trên hình.
4. **Hệ quả 08.29 không khép câu hỏi 1 GB** (k = 6, 2,16 %, khoảng 21 600 lần tra đĩa).
5. **Thiếu Cài đặt và Cải tiến; Chi phí đặt trước ví dụ** (xem bảng trình tự).
6. **Thiếu hình cho ý tưởng của ĐỊNH-CỠ-BLOOM.** Khe làm tròn chỉ là một chuỗi bất đẳng thức.
7. **"bit thử"**: chữ "bit" mang hai nghĩa (s05-01, 02, 04 và cả lec08-s06-03).
8. **Lỗi nhỏ:**
   - Mã giả dùng β* mà không có dòng tính β* (nên thêm "β* ← ln(1/p₀)/(ln 2)²").
   - Số hiệu nhảy từ 08.29 sang 08.31.

---

## Kiểm trình tự NT-DSFA-14

Mạch có **bài toán thuận** (biết β, chọn k; thuật toán phụ CHỌN-K, đi vòng rút gọn) và **bài toán ngược** (biết p₀, chọn β và k; thuật toán chính ĐỊNH-CỠ-BLOOM, đi đủ vòng).

| Bước | Hiện trạng | Lệch? |
|---|---|---|
| Bài toán | Bài toán thuận không có câu phát biểu hay Đầu vào/Đầu ra; s05-01 vào thẳng đồ thị, chỉ có nhãn "β = 8: lọc thư". Bài toán ngược có tên ở tiêu đề s05-04, nhưng Đầu vào/Đầu ra chỉ xuất hiện ở trang mã giả s05-05, sau mệnh đề | **Lệch** (s05-01, s05-04) |
| Ví dụ | Thuận: β = 8 ở s05-01, tốt. Ngược: p₀ = 0,01 chỉ xuất hiện sau mệnh đề, như minh họa công thức, không đặt bài toán trước | Lệch nhẹ (s05-04) |
| Ứng dụng | Đã nêu một lần ở lec08-s01-15 (Cassandra, RocksDB); mạch này không lặp lại | Đúng quy ước |
| Tính chất và chứng minh | Định lý 08.28, Hệ quả 08.29, ý tưởng chứng minh, Mệnh đề 08.31 đều có. Đơn điệu của g chỉ dựa vào hình. Mệnh đề 08.31 không dẫn lại "p nhỏ nhất bằng 2^{−k*}" | Lệch nhẹ |
| Ý tưởng (ĐỊNH-CỠ) | Một câu ở đầu s05-05, đã rõ hơn; không có hình, không có số của khe | Lệch nhẹ (s05-05) |
| Mã giả | Đủ bước; CHỌN-K có tên, được gọi lại; p(k) có định nghĩa. Thiếu dòng tính β* | Đạt (thiếu nhỏ) |
| Ví dụ chạy tay ngay sau mã giả, hiện theo lượt bấm | s05-06 có 5 lượt bấm, nhãn hàng khớp chú thích mã giả. Không có hình hiện dần; bảng xếp theo "bước" chứ không theo vòng lặp | Lệch nhẹ (s05-06) |
| Cài đặt | **Không có** | **Thiếu** |
| Đánh giá | Bất biến và cách giữ ở s05-07, nhưng mục 2–3 diễn đạt lẫn k thực với k nguyên. Thời gian và bộ nhớ đặt **trước** ví dụ (s05-05). Có xấu nhất (≤ 3 vòng); thiếu tốt nhất (1 vòng); không nói trung bình (đầu vào tất định nên không áp dụng; cần ghi rõ) | **Lệch** (s05-05, s05-07) |
| Cải tiến | **Không có.** Ứng viên sẵn có: kiểm bằng cận trên, hiện bị đẩy thành dòng "Lưu ý" ở s05-07 | **Thiếu** |
| Bài tập cuối mạch | Có (s05-08) nhưng chỉ luyện CHỌN-K, không luyện thuật toán chính | Lệch nhẹ |
| CHỌN-K (vòng rút gọn) | Ý tưởng (s05-01, s05-02) và mã giả (s05-05) có; độ phức tạp riêng (2 lần tính p, O(1)) không nêu | Lệch nhẹ |

---

## Góp ý theo trang

### lec08-s05-01 (đề xuất gộp với s05-02)
- **Dòng bài toán** ngay dưới tiêu đề: "Bài toán: biết β, chọn k cho p nhỏ nhất. Lọc thư: 10⁹ địa chỉ trong 1 GB, β = 8."
- **Ô phóng to, hình đề xuất:**
  - Giữ đường cong. Ghi ba vạch ngang có số: đáy 0,02142 (tại k* ≈ 5,545), k = 6: 0,021577, k = 5: 0,021679.
  - Góc ô ghi "trục dọc phóng đại; 5 và 6 chỉ chênh 0,5 %".
  - Sửa mô tả hình trong `mach.md` cho khớp ảnh, hoặc sửa ảnh cho khớp mô tả.
- **Nhãn hai lực**, thay "thêm bit thử" và "mảng đầy hơn":
  - Mũi tên ở vùng trái: "thêm 1 hàm băm → khóa lạ phải trúng thêm 1 bit 1 → p giảm".
  - Mũi tên ở vùng phải: "mảng đầy hơn → mỗi lần thử dễ trúng → p tăng".
  - Hai mũi tên gặp nhau ở vạch k*. Khi có hai nhãn này, câu cuối trang có thể bỏ.
- **Dải dưới:** ghi 0,12 ở k = 1 và 0,71 ở k = 10.
- **Đổi "bit thử" thành "lần thử"** trong cả mạch (và ở lec08-s06-03 nếu tác giả sửa đồng bộ).

### lec08-s05-02
- Ba dòng số (k* ≈ 5,545; 0,02142; p(5) > p(6)) trùng với ô phóng to → gộp vào s05-01 (xem kế hoạch trang).
- Hệ quả 08.29 thêm dòng khép bài toán: "**Lọc thư 1 GB: k = 6, p ≈ 2,16 %; 10⁶ thư lạ → khoảng 21 600 lần tra đĩa.**"

### lec08-s05-03
- Giữ các nhãn mới; đây là chỗ sửa tốt.
- Thay "(hình)" ở bước 3 bằng một câu trực giác: "Tích hai số dương ln(1/θ)·ln(1/(1−θ)): một số tăng thì số kia giảm; đổi chỗ không đổi tích, nên tích lớn nhất khi hai số bằng nhau. Giống x(1−x)."
- Tùy chọn: dưới nhãn ln θ thêm "= −k/β: thêm hàm băm, ít bit 0", để sinh viên thấy k nằm ở đâu trong tích.

### lec08-s05-04
- Khung ngay dưới tiêu đề: "**Đầu vào:** p₀ (và m). **Đầu ra:** β nhỏ nhất (và k)."
- Dòng dẫn thêm lý do: "p nhỏ nhất bằng 2^{−k*} (Định lý 08.28), nên có k đạt ⇔ 2^{−k*} ≤ p₀".
- Chú thích (2) đổi thành "**số bit mỗi khóa cho một lần thử: β = k*/ln 2**".
- Dòng cuối ghi rõ cận nào: "Đủ cho p_FP ≤ p₀: q^k + k/(2√n) ≤ p₀ (lec08-s04-11)".
- **Hình đề xuất "thước đôi"** (thay dòng "Trực quan" vì hình đã gánh ý ấy; nằm gọn một dải ngang):
  - Thước trên: β = 4,8 · 8 · 9,6 · 10 · 14,4.
  - Thước dưới, thẳng hàng, thang log: p = 10 % · 2,14 % · 1 % · 0,82 % · 0,1 %.
  - Hai mốc tô màu: "1 GB: β = 8 → 2,14 %" và "1,25 GB: β = 10 → 0,82 %".
  - Ngoặc trên đoạn 4,8 → 9,6, nhãn "+4,8 bit/khóa = p chia 10".

### lec08-s05-05
- Câu ý tưởng ghi số của khe: "β = 8: k thực cho 0,02142, k = 6 cho 0,021577. p₀ rơi vào khe thì ⌈β*⌉ trượt, tăng β."
- Mã giả:
  - Thêm dòng đầu "β* ← ln(1/p₀)/(ln 2)²".
  - Chú thích dòng kiểm đổi thành "▷ kiểm p(k)", để không trùng chữ "kiểm lại" ở s05-04.
- Đầu ra: "β nguyên nhỏ nhất **có p(k) ≤ p₀**, và k".
- Chuyển dòng "Chi phí" sang s05-07. Chỗ trống dùng cho câu ý tưởng có số ở trên.

### lec08-s05-06
- Sắp lại bảng theo vòng lặp:
  - Mỗi hàng là một vòng; cột: β, k*, p(⌊k*⌋), p(⌈k*⌉), k, "p(k) ≤ p₀?".
  - Khối p₀ = 0,01 có 1 vòng; khối p₀ = 0,0215 có 2 vòng.
  - Mỗi lượt bấm hiện một hàng.
- **Lượt bấm 5: trục số thay chuỗi bất đẳng thức**:
  - Đoạn 0,0213–0,0218 với bốn vạch: 0,02142 (đáy, k*), 0,0215 (p₀, nét đứt đỏ), 0,021577 (k = 6), 0,021679 (k = 5).
  - Ngoặc nối đáy với k = 6, nhãn "khe do làm tròn k"; mũi tên từ p₀ vào khe, nhãn "rơi vào khe → tăng β".
- Một dòng nối mạch 1: "1 % cần 1,25 GB, vượt ngân sách 1 GB; giữ 1 GB thì chấp nhận khoảng 2,16 %."

### lec08-s05-07 → "Đánh giá ĐỊNH-CỠ-BLOOM"
- **Tiêu đề:** "…trả **β nguyên** nhỏ nhất có p(k) ≤ p₀".
- **Sửa bất biến:**
  - Mục 2: "Lúc đầu: mọi số nguyên dưới ⌈β*⌉ đều nhỏ hơn β*, nên không k thực nào đạt."
  - Mục 3: "Khi tăng: k của CHỌN-K là k nguyên tốt nhất (Hệ quả 08.29); nó trượt thì mọi **k nguyên** trượt."
- **Mục 4 tách hai dòng:**
  - "β ≥ β* + 1/ln 2 ⇒ k₀ = ⌊β ln 2⌋ ≥ log₂(1/p₀) ⇒ p ≤ 2^{−k₀} ≤ p₀."
  - "⌈β*⌉ + 2 > β* + 1,44, nên ≤ 3 vòng."
- **Chi phí** (chuyển từ s05-05): mỗi vòng O(1) (hai lần tính p), bộ nhớ O(1). Tốt nhất 1 vòng (p₀ = 0,01), ví dụ 2 vòng (p₀ = 0,0215), xấu nhất ≤ 3. Không có "trung bình" vì đầu vào tất định; nên ghi rõ câu này.
- **Hình bậc thang** (nửa phải trang, đang trống):
  - Trục ngang β = 7, 8, 9, 10; trục dọc p.
  - Chấm rỗng là đáy với k thực: 0,0346; 0,02142; 0,01325; 0,00819. Chấm đặc là mức với k nguyên tốt nhất: 0,0347; 0,021577; 0,013272; 0,008194.
  - Hai đường ngang nét đứt p₀ = 0,0215 và p₀ = 0,01. Ô phóng to quanh β = 8 cho thấy chấm rỗng nằm dưới p₀, chấm đặc nằm trên p₀.
  - Vùng bên trái β* tô xám, nhãn "bất biến: mọi β nguyên ở đây trượt".
- **Cải tiến (vòng rút gọn), thay dòng "Lưu ý":**
  - Ý tưởng: kiểm bằng cận trên q^k + k/(2√n) thì bảo đảm p_FP ≤ p₀.
  - Mã giả: chỉ đổi dòng "nếu p(k) ≤ p₀" thành "nếu CẬN-TRÊN(k, β, n) ≤ p₀".
  - Độ phức tạp: không đổi.
  - Số: β = 10, k = 7: 0,008194 + 7/(2·10⁵) = 0,008229 ≤ 0,01.

### lec08-s05-08
Thêm câu (c) để luyện thuật toán chính:

> (c) Muốn p ≤ 0,0216 cho 2·10⁹ địa chỉ thì ĐỊNH-CỠ-BLOOM cần bao nhiêu bit?

Đáp: β* ≈ 7,98 nên β = 8; k = 6; p(6) ≈ 0,021577 ≤ 0,0216; n = 1,6·10¹⁰ bit = 2 GB. Số khóa gấp đôi thì bộ nhớ gấp đôi. Trang còn đủ chỗ.

### Trang mới: Cài đặt, điểm cần lưu ý (đặt sau s05-06; không có mã)
- Tính p qua log, tức k·ln(1 − e^{−k/β}), để không mất chính xác khi p₀ rất nhỏ.
- Trường hợp k* < 1 trả k = 1. Nếu k* là số nguyên thì ⌊k*⌋ = ⌈k*⌉, chỉ tính một lần.
- m là số khóa dự báo. Danh sách lớn lên thì β thực tế giảm (nối sang bài tập s05-08).
- Nếu được chọn n tùy ý (β không nguyên) thì có thể dừng ở β thực nhỏ hơn. Ví dụ p₀ = 0,0215: β = 8,0 đã đạt với k thực nhưng chưa đạt với k = 6.

---

## Kế hoạch trang (trần 72 trang, NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng (mạch 1–6) có 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, đã chạm trần. Mọi thay đổi dưới đây giữ mạch ở 9 trang:

| Thay đổi | Số trang |
|---|---|
| **Gộp s05-02 vào s05-01:** đồ thị hai dải và ô phóng to có số ở bên trái. Cột phải: dòng bài toán, Định lý 08.28 với công thức chú thích (1)/(2), p(k*) = (1/2)^{k*}, Hệ quả 08.29 kèm dòng khép 1 GB. Bỏ dòng "β = 8: p(1), p(6), p(10)" (đã là nhãn chấm trên hình), dòng p(5) > p(6) (đã có trong ô phóng to) và câu cuối trang (đã thành nhãn hai lực) | −1 |
| **Trang mới "Cài đặt: điểm cần lưu ý"** đặt giữa s05-06 và s05-07 | +1 |
| Thước đôi trên s05-04 thay dòng "Trực quan" | 0 |
| Trục số thay chuỗi bất đẳng thức ở s05-06 | 0 |
| s05-07: hình bậc thang, Chi phí (từ s05-05), Cải tiến (thay "Lưu ý") | 0 |
| Câu (c) thêm vào s05-08 | 0 |

**Tổng: 9 trang, không đổi; phần giảng vẫn 72 trang.**

Thứ tự sau khi sửa: bài toán thuận, ví dụ, định lý (s05-01) → chứng minh (s05-03) → bài toán ngược (s05-04) → ý tưởng và mã giả (s05-05) → ví dụ chạy tay (s05-06) → cài đặt (mới) → đánh giá và cải tiến (s05-07) → bài tập (s05-08).

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ từ mặt trang (bảo đảm cho p_FP, cận trên ở s05-04, số 0,008229 ở s05-07). Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đủ điều kiện lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

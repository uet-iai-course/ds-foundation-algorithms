# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chọn số hàm băm và cỡ mảng bit", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 9 trang (lec08-s05-00, lec08-s05-01, lec08-s05-02, lec08-s05-03, lec08-s05-04, lec08-s05-05, lec08-s05-06, lec08-s05-07, lec08-s05-08).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chọn số hàm băm và cỡ mảng bit" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/5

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
Mình đã đọc xong 9 trang và hai tệp văn bản, giờ viết báo cáo.

# Mạch 5 (lec08-s05): Chọn số hàm băm và cỡ mảng bit — góp ý từ góc nhìn sinh viên

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang. Ký hiệu đã học từ mạch 4: m là số khóa, n là số bit, k là số hàm băm.*

### 1. Ý đồ của phần này

Mạch 4 dừng ở chỗ: có công thức gần đúng p(k) cho tỷ lệ cho qua nhầm, nhưng chưa biết nên dùng bao nhiêu hàm băm và bao nhiêu bit. Mạch này trả lời hai câu. Câu thuận: biết số bit mỗi khóa β, chọn k để p nhỏ nhất. Câu ngược: biết tỷ lệ nhầm chấp nhận được p₀, cần ít nhất bao nhiêu bit mỗi khóa. Mạch đi từ đồ thị p theo k (lec08-s05-01), qua định lý về k tối ưu và chứng minh (s05-02, s05-03), sang bài toán ngược (s05-04), rồi tới thuật toán ĐỊNH-CỠ-BLOOM, ví dụ, tính đúng và bài tập (s05-05 → s05-08).

Một chỗ hụt: không trang nào nói thẳng rằng β = 8 chính là bộ lọc thư 1 GB của mạch 1. Con số "21 600 lần tra đĩa" ở lec08-s06-01 cũng không được tính ra ở mạch này. **Không rút ra được từ trang chiếu (lec08-s05-01, s05-02): mạch này trả lời câu hỏi trung tâm "10⁹ địa chỉ trong 1 GB" ra sao.**

### 2. Các phương pháp và thuật toán

**(a) Chọn k khi β cho trước (Định lý 08.28, Hệ quả 08.29, thủ tục CHỌN-K)**
- **Ý tưởng:** chọn k sao cho khoảng nửa mảng là bit 1.
- **Cách làm:**
  1. Tính k* bằng β nhân ln 2.
  2. Nếu k* nhỏ hơn 1 thì lấy k bằng 1.
  3. Nếu không, xét hai số nguyên kề k*, tính p của từng số và lấy số cho p nhỏ hơn.
- **Vì sao giải được:** có hai lực ngược nhau.
  - Thêm một hàm băm thì khóa lạ phải trúng thêm một bit 1, nên khó lọt hơn.
  - Nhưng mảng cũng có nhiều bit 1 hơn, nên mỗi lần thử dễ trúng hơn.
  - Vì p giảm rồi tăng, số nguyên tốt nhất phải nằm ngay cạnh đáy.
- **Khác cách trước:** mạch 4 cố định k = 1 hoặc 2 rồi tính p. Ở đây k được chọn theo β.
- **Chỗ hụt:** sinh viên thấy *trên hình* rằng đáy rơi đúng chỗ nửa mảng là 1 (dải dưới của s05-01). Nhưng **không rút ra được từ trang chiếu (lec08-s05-01, s05-03) vì sao "nửa mảng" lại là điểm cân bằng.** Trang chứng minh chỉ nói "g không đổi khi đổi vai bit 0 và bit 1", mà không nói g đo cái gì.

**(b) Chứng minh qua đổi biến θ (s05-03)**
- **Ý tưởng:** đổi biến sang θ, tỷ lệ bit 0. Khi đó ln p bằng −β nhân một hàm g(θ) đối xứng quanh 1/2, nên đỉnh của g nằm ở 1/2.
- **Cách làm:**
  1. Đổi biến từ k sang θ.
  2. Viết ln p thành −β·g(θ).
  3. g đối xứng quanh 1/2.
  4. g tăng trên nửa trái, nên lớn nhất ở 1/2.
  5. Suy ra k* = β ln 2.
- **Chỗ hụt:**
  - Bước 4 chỉ dựa vào hình ("(hình)"). **Không rút ra được từ trang chiếu (lec08-s05-03) lý do g tăng trên (0, 1/2].**
  - **Không rút ra được từ trang chiếu (lec08-s05-03) ý nghĩa của hai thừa số ln θ và ln(1−θ).**

**(c) Bài toán ngược (Mệnh đề 08.31)**
- **Ý tưởng:** ở k tốt nhất, mỗi lần thử lọt với xác suất 1/2. Vậy cần log₂(1/p₀) lần thử, và mỗi lần thử tốn khoảng 1,44 bit mỗi khóa.
- **Cách làm:** lấy p₀, đếm số lần "chia đôi" cần để xuống tới p₀, rồi nhân với 1,44.
- **Vì sao giải được:** p nhỏ nhất bằng (1/2)^{k*}. Nếu cả mức tốt nhất ấy còn vượt p₀ thì không k nào đạt.
- **Khác (a):** đầu vào là p₀ chứ không phải β.
- **Chỗ hụt:**
  - Sinh viên phải tự suy từ k* = β ln 2 mới hiểu chú thích "(2) bit mỗi bit thử". Chữ "bit" ở đây mang hai nghĩa: bit của mảng và "bit thử" (một lần hàm băm đọc), nên đọc lần đầu dễ rối.
  - Dòng cuối "β ≥ β* cần, chưa đủ cho p_FP ≤ p₀" để lại câu hỏi "vậy cái gì là đủ?". **Không rút ra được từ trang chiếu (lec08-s05-04, s05-05) điều kiện đủ cho p_FP thật.** Chỉ có một dòng kiểm tay ở s05-07.

**(d) ĐỊNH-CỠ-BLOOM**
- **Ý tưởng:** lấy β* làm tròn lên, chọn k nguyên, kiểm lại; chưa đạt thì thêm một bit mỗi khóa.
- **Cách làm:**
  1. Tính β* rồi làm tròn lên.
  2. Gọi CHỌN-K.
  3. Nếu p(k) ≤ p₀ thì trả n = β·m và k.
  4. Nếu không, tăng β thêm 1 và lặp lại.
- **Vì sao cần kiểm lại:** β* chỉ đúng khi k được là số thực. Với k nguyên, p luôn hơi cao hơn đáy. Ví dụ p₀ = 0,0215 rơi đúng vào khe này nên β = 8 trượt.
- **Khác (c):** (c) chỉ cho cận dưới của β, còn (d) cho một cặp (β, k) dùng được.
- **Chỗ hụt:**
  - **Không rút ra được từ trang chiếu (lec08-s05-05, s05-07) vòng lặp chạy tối đa bao nhiêu lần.** Chi phí chỉ ghi theo đầu ra là "β − ⌈β*⌉ + 1 vòng".
  - **Không rút ra được từ trang chiếu (lec08-s05-07, mục 4) vì sao p(k) ≤ 2^{−⌊β ln 2⌋}.**

### 3. Các công thức chính

- **p(k) = (1 − e^{−k/β})^k** (s05-01, s05-02):
  - Phần trong ngoặc là mật độ bit 1, tức xác suất một lần thử trúng bit 1.
  - Số mũ k là số lần thử.
  - Lũy thừa nghĩa là khóa lạ phải trúng cả k lần.
  - Kể lại được.
- **k* = β ln 2, p(k*) = (1/2)^{k*}** (s05-02): ở k*, mật độ bằng 1/2, nên mỗi lần thử lọt một nửa. Kể lại được.
- **ln p = −β·g(θ), với g = ln θ · ln(1−θ)** (s05-03):
  - θ là tỷ lệ bit 0 (hình có ghi). Kể lại được phần này.
  - **Không rút ra được từ trang chiếu (lec08-s05-03): mỗi thừa số của g đo gì.** Không có chú thích (1)/(2) như các trang khác.
- **β* = log₂(1/p₀) · (1/ln 2)** (s05-04): (1) là số lần thử, mỗi lần lọt 1/2; (2) là số bit mỗi khóa cho một lần thử. Kể lại được, nhưng (2) phải tự suy (xem 2c).
- **Chi phí "β − ⌈β*⌉ + 1 vòng"** (s05-05): đọc được là số vòng tính theo đầu ra, nhưng không cho cận trên.
- **p(k) ≤ 2^{−⌊β ln 2⌋}** (s05-07): **không rút ra được từ trang chiếu.**

---

## Các chỗ cần sửa trước

| # | Trang | Chỗ sinh viên không tự kể lại được |
|---|---|---|
| 1 | lec08-s05-03 | g(θ) đo gì; vì sao cân bằng ở 1/2 |
| 2 | lec08-s05-04, s05-05, s05-07 | Thuật toán kiểm **cận dưới** p(k), trong khi mục tiêu là p_FP thật. Cái gì đủ cho p_FP ≤ p₀ chỉ nằm ở một dòng "Lưu ý" |
| 3 | lec08-s05-05, s05-07 | Vòng lặp chạy tối đa bao nhiêu lần (tốt nhất, xấu nhất) |
| 4 | lec08-s05-07 | Lý do của cận 2^{−⌊β ln 2⌋} ở điều kiện dừng |
| 5 | lec08-s05-01, s05-02 | Mạch không khép lại câu hỏi 1 GB của mạch 1 (k = 6, khoảng 2,16 %, khoảng 21 600 lần tra đĩa) |

---

## Kiểm trình tự NT-DSFA-14

Mạch có hai bài toán: **thuận** (biết β, chọn k; thuật toán phụ CHỌN-K) và **ngược** (biết p₀, chọn β và k; thuật toán chính ĐỊNH-CỠ-BLOOM).

| Bước | Hiện trạng | Lệch? |
|---|---|---|
| Bài toán | Bài toán thuận không có câu phát biểu hay khung Đầu vào/Đầu ra; s05-01 đi thẳng vào đồ thị. Bài toán ngược có tên ở tiêu đề s05-04, nhưng Đầu vào/Đầu ra chỉ xuất hiện ở trang mã giả s05-05 | **Lệch** (s05-01, s05-04) |
| Ví dụ | β = 8 với p(1), p(6), p(10) ở s05-01 là ví dụ tốt, nhưng không nói đó là bộ lọc thư 1 GB | Lệch nhẹ (s05-01) |
| Ứng dụng | Đã nêu ở lec08-s01-15 (Cassandra, RocksDB). Theo quy ước thì không cần trang ứng dụng ở đây | Đúng quy ước |
| Tính chất và chứng minh | Định lý 08.28, Hệ quả 08.29, ý tưởng chứng minh và Mệnh đề 08.31 đều có. Tính đơn điệu của g chỉ "chứng minh bằng hình" (s05-03). Mệnh đề 08.31 thiếu nửa câu "vì p nhỏ nhất bằng 2^{−k*}" | Lệch nhẹ |
| Ý tưởng (ĐỊNH-CỠ) | Chỉ một câu ở đầu s05-05, không có hình. Trường hợp cho thấy vì sao phải kiểm lại (p₀ = 0,0215) chỉ xuất hiện sau mã giả | **Lệch** (s05-05) |
| Mã giả | Đủ bước, hàm con CHỌN-K có tên và được gọi lại, p(k) có định nghĩa | Đạt |
| Ví dụ chạy tay ngay sau mã giả, hiện theo lượt bấm | s05-06 có 5 lượt bấm. Nhưng các cột không khớp biến của mã giả, và không có hình hiện dần (chuỗi bất đẳng thức cuối trang đáng ra là một trục số) | Lệch nhẹ (s05-06) |
| Cài đặt | **Không có trang hay mục nào** | **Thiếu** |
| Đánh giá | Bất biến có (s05-07). Chi phí lại đặt **trước** ví dụ (s05-05). Không có tốt nhất, xấu nhất, trung bình; số vòng không có cận | **Lệch** (s05-05, s05-07) |
| Cải tiến | **Không có.** Ứng viên tự nhiên: kiểm lại bằng cận trên của p_FP; cho n tùy ý thay vì β nguyên | **Thiếu** |
| Bài tập cuối mạch | Có (s05-08), nhưng chỉ luyện CHỌN-K, không luyện thuật toán chính | Lệch nhẹ |
| Thuật toán phụ CHỌN-K (vòng rút gọn) | Ý tưởng (s05-01, s05-02) và mã giả (s05-05) có. Độ phức tạp của riêng CHỌN-K không nêu (2 lần tính p, O(1)) | Lệch nhẹ |

Lỗi nhỏ khác:
- Tiêu đề s05-07 ghi "trả **số bit nhỏ nhất**" là nói quá. Thuật toán chỉ trả **β nguyên** nhỏ nhất. Với p₀ = 0,0215, một β thực trong khoảng (8; 9) vẫn có thể đạt với k = 6.
- s05-00 gọi p(k) là "xấp xỉ chuẩn", còn mạch 4 gọi là "dạng mũ, cận dưới". Nên dùng một tên.
- Số hiệu nhảy từ 08.29 sang 08.31. Nếu 08.30 chỉ có trong ghi chú bài giảng thì không sao, nhưng nên kiểm lại.

---

## Góp ý theo trang

### lec08-s05-01: p giảm rồi tăng
- **Thêm một dòng bài toán ở đầu trang:** "Bài toán: lọc thư 1 GB, 10⁹ địa chỉ, β = 8. Chọn k để p nhỏ nhất."
- **Ô phóng to đang gây hiểu lầm.**
  - Ảnh không có số nào, chỉ có nhãn 5 và 6.
  - Đường cong bị phóng đại nên chấm 5 trông cao hơn chấm 6 rất nhiều, trong khi thực tế chỉ chênh khoảng 0,5 %.
  - Đề xuất ghi ba số 0,02142 (đáy), 0,021679 (k = 5), 0,021577 (k = 6), kèm nhãn "trục dọc phóng đại".
- **Nhãn "thêm bit thử" và "mảng đầy hơn" quá cụt.** Đề xuất dùng hai mũi tên lực:
  - Vùng trái: "mỗi hàm băm thêm một lần phải trúng bit 1 → khó lọt hơn (thắng ở bên trái k*)".
  - Vùng phải: "nhiều hàm băm → mật độ bit 1 cao → mỗi lần thử dễ trúng (thắng ở bên phải k*)".
- **Dải dưới chỉ có vạch 1/2.** Nên ghi thêm hai đầu 0,12 và 0,71 (mô tả có nhưng ảnh không hiện).
- **Đổi thuật ngữ "bit thử" thành "lần thử"** ở cả mạch (s05-01, s05-02, s05-04), để chữ "bit" chỉ còn nghĩa là bit của mảng.

### lec08-s05-02: Số hàm băm tối ưu
- Gần như toàn bộ số liệu (k* ≈ 5,545; 0,02142; p(5) và p(6)) trùng với ô phóng to của s05-01. **Đề xuất gộp s05-02 vào s05-01** (xem phần kế hoạch trang).
- Thêm vào Hệ quả 08.29 dòng khép bài toán: "Lọc thư 1 GB: k = 6, p ≈ 2,16 %. 10⁶ thư lạ cho khoảng 21 600 lần tra đĩa." Con số này đang được dùng ở lec08-s06-01 mà chưa được tính ra ở đâu.

### lec08-s05-03: Ý tưởng chứng minh
- **Chú thích hai thừa số của g** theo đúng kiểu (1)/(2) của tác giả, viết với dấu dương:

  ln(1/p) = β · ln(1/θ) · ln(1/(1−θ))

  - (1) ln(1/θ) = k/β: số lần thử ứng với mỗi bit mỗi khóa.
  - (2) ln(1/(1−θ)): độ khó lọt của mỗi lần thử.

  Tăng k thì (1) tăng và (2) giảm. Biểu thức không đổi khi đổi θ với 1−θ, nên tích lớn nhất khi hai thừa số bằng nhau, tức θ = 1/2. Câu này cho sinh viên một lý do trực quan, chứ không chỉ "vì hình đối xứng".
- **Thay "(hình)" ở bước 3** bằng một dòng lý do, hoặc ghi rõ "chứng minh đầy đủ: Ghi chú bài giảng, Định lý 08.28". Hình hiện tại vẫn đáng giữ: ba chấm k = 1, k*, k = 10 kèm giá trị p và mũi tên "k tăng" rất tốt.

### lec08-s05-04: Bài toán ngược
- Thêm khung **Đầu vào: m, p₀. Đầu ra: β (và k).** ngay dưới tiêu đề.
- Bổ sung vào dòng đầu của chứng minh: "p nhỏ nhất tại k*, bằng 2^{−k*}, nên…".
- Đổi chú thích (2) thành **"bit mỗi khóa cho một lần thử: β = k*/ln 2"**.
- **Hình đề xuất** (thay cho dòng "p(k) ≤ p_FP…"; chuyển dòng này sang s05-07):
  - Trục ngang là β, các mốc 5, 8, 10, 15. Trục dọc là p₀ theo thang log, các mốc 10⁻¹, 10⁻², 10⁻³.
  - Một đường thẳng p = 2^{−β ln 2}.
  - Các mốc trên đường: 4,8 bit → 10 %; 9,6 bit → 1 %; 14,4 bit → 0,1 %. Nhãn "mỗi 4,8 bit/khóa chia p₀ cho 10".
  - Hai chấm đặt tên: "1 GB: β = 8 → 2,14 %" và "1,25 GB: β = 10 → 0,82 %".

  Hình này gánh luôn câu "Trực quan" đang có.

### lec08-s05-05: Thuật toán ĐỊNH-CỠ-BLOOM
- Chuyển dòng "Chi phí" sang s05-07, để đánh giá đứng sau ví dụ đúng trình tự.
- Câu ý tưởng ở đầu trang nên nói rõ khe hở: "k nguyên làm p cao hơn đáy 2^{−k*} một chút. Nếu p₀ rơi vào khe đó thì ⌈β*⌉ chưa đủ."
- Ghi chú dòng kiểm lại: "kiểm cận dưới p(k); để bảo đảm p_FP thật, xem cải tiến".

### lec08-s05-06: Ví dụ chạy tay
- **Sắp lại bảng theo biến của mã giả:** mỗi hàng là một vòng lặp, các cột là β, k*, (⌊k*⌋, p), (⌈k*⌉, p), k, "p(k) ≤ p₀?", kết quả. Hai tỷ lệ p₀ thành hai khối hàng (khối 0,01 có 1 vòng, khối 0,0215 có 2 vòng). Lượt bấm hiện từng hàng. Mỗi lượt bấm nên tô dòng mã giả tương ứng (in nhỏ ở lề), để sinh viên thấy "đang ở dòng nào".
- **Thay chuỗi bất đẳng thức cuối trang bằng trục số** hiện ở lượt bấm 5:
  - Bốn vạch: 0,02142 (đáy, k*), 0,0215 (p₀, nét đứt đỏ), 0,021577 (k = 6), 0,021679 (k = 5).
  - Ngoặc "khe làm tròn k" nối đáy với k = 6. Chú thích "p₀ rơi vào khe → tăng β".
- Thêm một dòng nối với mạch 1: "1 % cần 1,25 GB, vượt ngân sách 1 GB. Giữ 1 GB thì phải chấp nhận khoảng 2,16 %."

### lec08-s05-07: Tính đúng
Trang đang trống khoảng một nửa. Đề xuất biến nó thành trang **Đánh giá** đầy đủ:
- **Hình bậc thang** (chính là hình cho ý tưởng của thuật toán):
  - Trục ngang là β = 7, 8, 9, 10. Trục dọc là p.
  - Chấm rỗng là đáy liên tục: 0,0346; 0,02142; 0,01325; 0,00819.
  - Chấm đặc là mức với k nguyên: 0,0347; 0,021577; 0,013272; 0,008194.
  - Đường ngang p₀ = 0,0215, với ô phóng to quanh β = 8 vì khe chỉ khoảng 0,7 %.
  - Vùng bên trái β* tô xám, nhãn "bất biến: mọi β ở đây đều trượt".
- **Mục 3:** dẫn "theo Hệ quả 08.29, CHỌN-K cho k nguyên tốt nhất".
- **Mục 4:** thêm lý do "k = ⌊β ln 2⌋ ≤ k* nên mật độ ≤ 1/2, mỗi lần thử lọt ≤ 1/2".
- **Chi phí:**
  - Mỗi vòng O(1) (hai lần tính p), bộ nhớ O(1).
  - **Tốt nhất 1 vòng** (p₀ = 0,01).
  - **Xấu nhất 2 vòng** (p₀ = 0,0215). Lý do: thêm 1 bit/khóa nhân đáy với 2^{−ln 2} ≈ 0,62, còn làm tròn k chỉ làm p tăng dưới 1 % khi β ≥ 8 (β = 8: tăng 0,7 %). Cận "dưới 1 %" mình ước lượng bằng khai triển bậc hai quanh k*, chưa phải chứng minh chặt; nếu đưa lên trang nên ghi đúng như vậy.
- Đổi tiêu đề thành "…trả **β nguyên** nhỏ nhất".

### lec08-s05-08: Bài tập
Thêm câu (c) để luyện thuật toán chính:

> (c) Muốn giữ p ≤ 0,0216 cho 2·10⁹ địa chỉ thì ĐỊNH-CỠ-BLOOM cần bao nhiêu bit?

Đáp: β* ≈ 7,98 nên β = 8, k = 6, p(6) ≈ 0,021577 ≤ 0,0216, n = 1,6·10¹⁰ bit = 2 GB. Kết luận: số khóa gấp đôi thì bộ nhớ phải gấp đôi. Trang còn đủ chỗ.

### Cài đặt và cải tiến (hiện thiếu)
**Cài đặt, điểm cần lưu ý:**
- Tính p qua log (k·log1p(−e^{−k/β})) để không mất chính xác khi p₀ rất nhỏ.
- Trường hợp k* < 1.
- m là số khóa dự báo. Nếu danh sách lớn lên thì β giảm, nối thẳng sang bài tập s05-08.
- β nguyên hay n tùy ý.

**Cải tiến (vòng rút gọn): kiểm lại bằng cận trên.**
- **Ý tưởng:** thay phép kiểm p(k) ≤ p₀ bằng CẬN-TRÊN(k, β, m) = q^k + k/(2√n) ≤ p₀ (cận đã có ở lec08-s04-11). Khi đó bảo đảm nói về p_FP thật.
- **Mã giả:** chỉ đổi một dòng.
- **Độ phức tạp:** không đổi.
- **Ví dụ:** p₀ = 0,01, β = 10 cho 0,008229 ≤ 0,01. Câu này thay cho dòng "Lưu ý" ở s05-07.

---

## Kế hoạch trang (trần 72 trang, NT-DSFA-16)

Đếm từ `cac-mach-khac.md`, phần giảng (mạch 1–6) có 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, tức đã chạm trần. Mọi thay đổi dưới đây giữ nguyên 9 trang của mạch:

| Thay đổi | Số trang |
|---|---|
| **Gộp s05-01 và s05-02:** giữ đồ thị hai dải và ô phóng to (có số). Thêm dòng bài toán, Định lý 08.28 và công thức có chú thích (1)/(2). Hệ quả 08.29 kèm dòng "1 GB: k = 6, khoảng 21 600 lần tra đĩa". Bỏ hai dòng số trùng | −1 |
| **Trang mới "Cài đặt và cải tiến"** đặt sau s05-07: bốn điểm cần lưu ý, cải tiến kiểm cận trên (ý tưởng, một dòng mã giả, độ phức tạp) | +1 |
| Hình β*–p₀ đặt trên s05-04; dòng "cần, chưa đủ" chuyển sang s05-07 | 0 |
| Hình bậc thang và chi phí tốt nhất/xấu nhất đặt trên s05-07 (đang trống nửa trang); dòng "Chi phí" rời s05-05 | 0 |
| Trục số thay chuỗi bất đẳng thức ở s05-06; câu (c) thêm vào s05-08 | 0 |

**Tổng: 9 trang, không đổi; phần giảng giữ 72 trang.**

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

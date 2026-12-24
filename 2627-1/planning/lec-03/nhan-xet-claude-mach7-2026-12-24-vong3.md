# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad`; 14 trang (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10, lec03-s07-11, lec03-s07-12, lec03-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10, lec03-s07-11, lec03-s07-12, lec03-s07-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 7 "Bài tập trên lớp" (bản v3): nhận xét

Tôi đã đọc 14 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`, rồi tính lại mọi số trên trang.

**Tóm tắt.** Mọi số trên trang đều đúng. Nhưng vòng sửa này thay đổi rất ít. So với mô tả trong nhận xét trước, tôi chỉ thấy hai chỗ đổi:

- **lec03-s07-05** có thêm dòng "Trực quan. r* = 0,2u + 0,8M₀r*: trộn với phân phối đều, kéo về gần 1/3". Câu cũ "kéo cả ba" đã bỏ.
- **lec03-s07-03** có thêm cụm "khuyên ở a (chu trình độ dài 1)".

Gần như mọi đề xuất khác vẫn chưa làm:
- Năm trang lời giải vẫn hiện hết một lúc.
- Không trang nào dẫn lại các trang đã chứng minh.
- Lưới k = 2 vẫn thiếu cặp (D, 0).
- Các hằng số byte vẫn không được giải thích.
- Mạch vẫn 14 trang mà không nêu trang bù.

Lần đọc này tôi thấy thêm hai chỗ hổng mới:
- lec03-s07-07 không viết ra đáp số ‖r¹ − r*‖₁ = 24/405. Số này chỉ có trên cột của biểu đồ.
- Dòng "Trực quan" mới ở lec03-s07-05 dễ bị đọc thành một công thức tính sai.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Mạch này cho mình tự làm lại các phần chính của bài trên đồ thị nhỏ:
- chạy phép lặp lũy thừa trên đồ thị (b) ba trang, rồi giải thẳng điểm cố định;
- cũng đồ thị đó nhưng có dịch chuyển β = 0,8, rồi đem sai số thật so với hai cận đã học;
- cuối cùng chuyển sang chuyện lưu trữ: danh sách liên kết ra, ngưỡng lưu thưa, byte khi chia khối.

Mạch đi từ "tính điểm" sang "tính trên đồ thị lớn".

**Không rút ra được từ trang chiếu (lec03-s07-00):**
- Mỗi bài ôn mục nào. Mình chỉ biết điều này khi tra bảng ở lec03-s06-07.
- Vì sao các bài này đứng sau Tổng kết và Tài liệu tham khảo.
- Bài 03.8 đếm **bit**, còn 03.6 và 03.12(b) đếm **byte**. Trang không báo trước điều này.

### 2. Từng phương pháp

**a) Phép lặp lũy thừa, MỘT-VÒNG (lec03-s07-01, s07-02)**
- *Ý tưởng:* mỗi vòng, mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
- *Cách làm:*
  - Lúc đầu mỗi trang có 1/3.
  - a có ba cạnh ra (kể cả khuyên) nên gửi 1/9 trên mỗi cạnh. b và c mỗi trang có hai cạnh ra nên gửi 1/6.
  - Mỗi trang cộng các phần nhận được, ra r¹. Lặp lại với r¹ để ra r².
  - Sau mỗi vòng đo tổng chênh lệch Δ. Δ giảm từ 2/9 xuống 5/54, tức là đang tiến tới điểm cố định.
- *Hình:* các nhãn trên cạnh hiện theo lượt bấm, nên mình kể lại được cách chạy.
- *Chỗ chưa đủ:*
  - Câu "khuyên tính vào bậc ra" vẫn chỉ có ở lec03-s07-09. Ở đây mình phải tự suy ra từ ô (a, a) = 1/3 của M₀.
  - Hình không ghi bậc ra d cạnh mỗi nút.

**b) Giải thẳng r = M₀r (lec03-s07-03)**
- *Ý tưởng:* điểm cố định là điểm mà một vòng chia điểm giữ nguyên.
- *Cách làm:* hàng a cho r_b theo r_a; hàng b cho r_c theo r_a; điều kiện tổng bằng 1 cho r_a; hàng c dùng để kiểm.
- *Khác phép lặp:* ra đáp số đúng ngay. Biểu đồ cho thấy r² đã sát r*.
- Câu mới "khuyên ở a (chu trình độ dài 1)" giúp mình nhớ lại điều kiện ở lec03-s02-11.
- **Không rút ra được từ trang chiếu (lec03-s07-03):**
  - Khâu "chu trình độ dài 1 ⇒ ƯCLN các độ dài chu trình bằng 1". Trang không nói ƯCLN, cũng không dẫn trang nào.
  - Vì sao chỉ cần hai hàng. Hàng c thừa vì mỗi cột của M₀ có tổng bằng 1, nhưng trang không nói.

**c) PageRank β = 0,8, giải điểm cố định (lec03-s07-05)**
- *Ý tưởng:* mỗi trang nhận 4/5 phần đi theo liên kết, cộng phần chung 1/15.
- *Cách làm:* viết hàng a và hàng b, thay r_c = 1 − r_a − r_b, nhân 15, được hệ hai phương trình rồi giải.
- *Khác bài 03.7:* biểu đồ cột đôi cho thấy điểm được kéo về phía đường 1/3. Dòng "Trực quan" mới cho mình lý do: r* trộn 0,2 phần phân phối đều.
- *Chỗ chưa đủ:*
  - **Không rút ra được từ trang chiếu (lec03-s07-05):** c = 1/15 lấy từ đâu. Trang chỉ ghi "δ = 0, c = 1/15". Công thức của c đến lec03-s07-06 mới xuất hiện.
  - Bước "243r_a = 63" không ghi là lấy 21·(1) + 6·(2).
  - Mình dễ hiểu sai câu "trộn với phân phối đều" thành r* = 0,2u + 0,8·(3/13, 4/13, 6/13). Cách hiểu đó cho r_a ≈ 0,251, trong khi đáp số là 21/81 ≈ 0,259. Thứ được trộn với u là M₀r*, chứ không phải r* của bài 03.7.
  - **Không rút ra được từ trang chiếu (lec03-s07-05):** vì sao cột b gần như không đổi (4/13 ≈ 0,308 so với 25/81 ≈ 0,309).

**d) MỘT-VÒNG-DỊCH-CHUYỂN (lec03-s07-06)**
- Mình kể lại được đủ bốn bước: δ = 0 vì không có nút cụt; z = M₀u; c = 1/15; r¹ = βz + c. Sau đó đo Δ₀ = 8/45.
- Trang không có hình. Mình không thấy r¹ đứng ở đâu so với r*, trong khi câu 3 hỏi đúng điều đó.

**e) Cận co và cận hệ quả (lec03-s07-07)**
- Kể lại được:
  - (1) mỗi vòng, sai số nhân nhiều nhất β;
  - (2) cận hệ quả chỉ cần Δ₀ đo được, nhưng lỏng: 288 so với 24 (đơn vị 1/405).
- **Không rút ra được từ trang chiếu (lec03-s07-07):**
  - Đáp số ‖r¹ − r*‖₁ = 24/405 không có trong lời giải. Nó chỉ nằm trên cột "r¹ cách r*". Mình cũng không biết 80 và 24 tính ra sao, vì trang không viết u, r¹, r* theo đơn vị 1/405.
  - "Co thật 0,3": trang không ghi đó là 24/80.
  - Vì sao co thật nhỏ hơn β nhiều như vậy. Thẻ ở lec03-s03-10 đã có ý "bốn trang co 0,4, đồ thị đường co đúng 0,8", nhưng trang này không dẫn lại.
  - Δ₀ ở đây là 8/45, khác Δ₀ = 2/9 của bài 03.7 ở ba trang trước. Hai giá trị cùng một tên.

**f) Danh sách liên kết ra (lec03-s07-08, s07-09)**
- Kể lại được: mỗi nguồn một dòng gồm bậc và danh sách đích; khuyên tính vào bậc ra; m là tổng cột d_j (8 và 7).
- **Không rút ra được từ trang chiếu (lec03-s07-09):**
  - Hằng số 8 và 4 trong 8n² và 4(n + m) đo gì. Mô hình này ở lec03-s04-02 và trang không nhắc.
  - Vì sao dòng E (bậc 0) phải giữ.

**g) Ngưỡng lưu ma trận thưa (lec03-s07-10, s07-11)**
- Kể lại được: so một bit mỗi ô với hai mã vị trí cho mỗi số 1, chia hai vế cho n² ra ngưỡng. Với bốn trang, ρ = 1/2 vượt ngưỡng 1/4 nên cách 1 rẻ hơn; với một tỷ trang thì ngược lại.
- *Chỗ chưa đủ:* thanh "trục log" không có vạch chia. Nhìn hình, cách 1 chỉ dài gấp khoảng 3 lần cách 2, trong khi thật ra gấp khoảng 1,7·10⁶ lần.
- **Không rút ra được từ trang chiếu (lec03-s07-11):** bài này đếm bit, khác mô hình 4 byte của 03.6.

**h) Byte theo số đoạn (lec03-s07-12, s07-13)**
- Kể lại được:
  - R là số viền bo trên lưới: 4, 7, 8.
  - Tăng k thì bộ nhớ chia k và I tăng.
  - H theo hàng khối giữ 48.
- **Không rút ra được từ trang chiếu:**
  - (lec03-s07-12) Gợi ý "I = S_blocks + 32k" và "H ≤ 12·min(4k, 12)" từ đâu ra. Đây là 8kn và min(kn, n + m) với n = 4, m = 8 (lec03-s05-05), nhưng trang không nói.
  - (lec03-s07-13) Vì sao q = 8 khi k = 2. Trên lưới k = 2, đếm số cặp (hàng, khối) có chấm chỉ được 7. Cặp (D, 0) của khối M₂₂ không được vẽ, dù lưới k = 4 có vẽ ô "0". Chú thích "ô chéo: cặp (i, 0)" làm mình tưởng chỉ k = 4 mới có các cặp này.
  - (lec03-s07-13) H = 12q không được viết ra. Mình phải tự nối q ở dưới lưới với cột H trong bảng.
  - (lec03-s07-12) "So với chi phí của hai cách" là hai cách nào: có/không Combine, hay k² khối/hàng khối?
  - (lec03-s07-13) Vì sao k = 1 cho S_blocks = 64, lớn hơn S_adj = 48 ở lec03-s04-09. Lý do là bản ghi khối phải ghi thêm mã nguồn.

### 3. Công thức chính, kể bằng lời

| Công thức (trang) | Kể lại | Thiếu gì |
|---|---|---|
| M₀, ô = 1/d_j (s07-02) | Cột là trang nguồn chia điểm, hàng là trang đích nhận. | Câu "khuyên tính vào d_j" chỉ có ở s07-09. |
| r′ᵢ = Σ r_j/d_j (s07-02) | Điểm mới bằng tổng các phần chảy vào; thấy được trên cạnh của hình. | Đủ. |
| Δ₀, Δ₁ (s07-02) | Tổng độ lệch tuyệt đối giữa hai vòng liên tiếp. | Đủ. |
| r = M₀r, tổng bằng 1 (s07-03) | Mỗi hàng: điểm bằng phần nhận được; tổng bằng 1 chọn ra một nghiệm. | **Không rút ra được** vì sao hàng c thừa. |
| r = βM₀r + c (s07-05) | 4/5 phần theo liên kết cộng phần chung. | **Không rút ra được** c = 1/15 từ đâu (s07-05). |
| r* = 0,2u + 0,8M₀r* (s07-05) | Trộn với phân phối đều. | Dễ hiểu sai thành trộn với r* của bài 03.7; không giải thích được cột b. |
| c = ((1−β)+βδ)/n, r¹ = βz + c (s07-06) | Phần nộp quỹ chia đều cho mọi trang; δ = 0 vì không có nút cụt. | Đủ. |
| β‖r⁰−r*‖₁ và β/(1−β)·Δ₀ (s07-07) | (1) mỗi vòng co β; (2) tổng chuỗi β + β² + …, chỉ cần Δ đo được. | **Không rút ra được** ‖r¹−r*‖₁ = 24/405 và các khoảng cách tính thế nào. |
| S_dense = 8n², S_adj = 4(n+m) (s07-09) | Số ô nhân số byte; số bản ghi cộng số cạnh. | **Không rút ra được** 8 và 4 đo gì. |
| 2m⌈log₂n⌉ < n² ⇔ ρ < 1/(2⌈log₂n⌉) (s07-11) | Hai mã vị trí cho mỗi số 1, so với một bit mỗi ô. | Đủ. |
| 16n/k, S_blocks + 32k, 12·min(4k, 12), 8R + 4m (s07-12) | Chỉ thay số được. | **Không rút ra được** 8 byte mỗi bản ghi (mã nguồn, bậc); 32k = 8kn; 12 byte mỗi cặp; min(kn, n+m). |

---

## Kiểm tra số liệu

Tôi đã tính lại và mọi số đều đúng:
- **03.7:**
  - M₀;
  - r¹ = (5/18, 5/18, 4/9), r² = (25/108, 17/54, 49/108);
  - nhãn trên cạnh 5/54, 5/36, 2/9;
  - Δ₀ = 2/9, Δ₁ = 5/54;
  - r* = (3, 4, 6)/13.
- **03.9:**
  - hệ 11r_a − 6r_b = 1 và 2r_a + 21r_b = 7, suy ra 243r_a = 63 và r* = (21, 25, 35)/81;
  - r¹ = (13, 13, 19)/45, Δ₀ = 8/45;
  - theo đơn vị 1/405: u = (135, 135, 135), r¹ = (117, 117, 171), r* = (105, 125, 175), nên các khoảng cách là 80 và 24, hai cận là 64 và 288.
- **03.6:** 200/52 và 72/40.
- **03.8:** ngưỡng 1/4 và 1/60; 32 bit; 6·10¹¹ bit.
- **03.12(b):** R = 4/7/8, S_blocks = 64/88/96, I = 96/152/224, bộ nhớ 64/32/16, H = 48/96/144 và 48.

Lỗi trình bày còn lại: ở lec03-s07-11, dòng "cách 2: 32 bit" vẫn chạm chân trang.

---

## Các đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| s07-02: ghi d cạnh nút; đưa "khuyên tính vào bậc ra" lên; tô màu cạnh theo nguồn; ghi tổng tại đích | **Chưa** | Hình không đổi. |
| s07-03: dẫn ƯCLN và lec03-s02-11 | **Một phần, tốt** | Có thêm "chu trình độ dài 1", nhưng chưa có "ƯCLN = 1" và chưa dẫn trang. "không cụt" nên viết đủ là "không nút cụt". |
| s07-03: "hàng c thừa"; nhãn Δ trên biểu đồ | **Chưa** | |
| s07-05: dòng Trực quan "trung bình có trọng số với u" | **Đã làm** | Đúng hướng và ngắn. Còn mơ hồ: xem mục 2c. |
| s07-05: viết c = (1−β)/n; bước 21·(1) + 6·(2); độ dịch từng cột; câu "không hỏng nhưng đổi đáp số" | **Chưa** | |
| s07-06: hình cột chồng r¹ so với r* | **Chưa** | |
| s07-07: hiện dần; câu "β là cận cho mọi đồ thị" (lec03-s03-10) | **Chưa** | |
| s07-09: nhãn dòng E; nhắc mô hình 8 và 4 byte | **Chưa** | |
| s07-11: vạch chia trục log; ghi chú bit khác byte; bỏ dòng "n = 4" | **Chưa** | Dòng chữ vẫn chạm chân trang. |
| s07-12: gợi ý hiện theo lượt bấm; mở rộng Nhắc lại; nói rõ "hai cách" | **Chưa** | |
| s07-13: vẽ (D, 0) ở k = 2; cột tác vụ Map; nối với lec03-s04-09; gọi tên hàm | **Chưa** | |
| s07-00 và tiêu đề: ghi "(ôn mục k)" | **Chưa** | |
| Chuyển mạch 7 lên trước Tổng kết | **Chưa** | |
| Gộp ba cặp trang để bù +3 trang | **Chưa** | Mạch vẫn 14 trang. |

---

## Lệch trình tự NT-DSFA-14

Mạch này không có thuật toán mới, nên không phải đi vòng đầy đủ. Những điểm đã đúng quy tắc:
- không lặp lại ứng dụng;
- không có đoạn mã trên trang;
- mỗi lời giải đi từ đề → tính → kết luận.

Các chỗ còn lệch:

1. **Bài tập không nằm cuối mạch của nó.**
   - Mỗi mạch 2–5 đã có một bài cuối mạch: 03.1 ở lec03-s02-12, 03.2 ở lec03-s03-13, lec03-s04-11, 03.3 ở lec03-s05-11.
   - Bài thứ hai của mỗi mục (03.7, 03.9, 03.6, 03.8, 03.12(b)) lại dồn vào mạch 7. Theo bảng ở lec03-s06-07, chúng thuộc các mục 2, 3, 4, 4, 5.
   - Đưa các bài về cuối từng mạch sẽ làm phần giảng vượt trần 72 trang, nên giữ mạch 7 riêng là chấp nhận được. Khi đó tiêu đề mỗi bài phải ghi "(ôn mục k)".
2. **Mạch 7 đứng sau Tổng kết và Tài liệu tham khảo** (mục lục ở lec03-s01-04, lec03-s06-07). Thứ tự nên là bài tập → Tổng kết.
3. **Ví dụ chạy tay không hiện dần** ở lec03-s07-03, s07-05, s07-07, s07-09, s07-11.
4. **Lời giải 03.12(b) không gọi tên hàm** MAP-KHỐI hay MỘT-VÒNG-THEO-HÀNG-KHỐI (lec03-s07-13). Trong khi đó, lời giải 03.7 và 03.9 đã gọi đúng tên MỘT-VÒNG và MỘT-VÒNG-DỊCH-CHUYỂN.
5. **Không nối lại tính chất đã chứng minh:**
   - s07-03 không dẫn lec03-s02-11.
   - s07-07 không dẫn lec03-s03-10 và lec03-s03-12 (hệ quả).
   - s07-13 không dẫn lec03-s04-09 và lec03-s05-05. Hàng k = 2 (88; 152; 96) trùng hệt bảng ở lec03-s05-05 mà không có câu nào nhắc.
6. **Thứ tự trong 03.9:** câu 1 dùng c = 1/15 (s07-05), nhưng đến câu 2 c mới được tính (s07-06).
7. **Gợi ý của 03.12(b) hiện ngay cùng đề** (s07-12), nên bài biến thành thay số.

---

## Đề xuất (theo mã trang, ưu tiên trước)

Mọi đề xuất dưới đây chỉ thêm hoặc thay chữ và hình trên trang có sẵn, **không thêm trang**.

### Ưu tiên 1: lấp các chỗ "không rút ra được"

**lec03-s07-07**
- Thêm một dòng ngay dưới "Lời giải", hiện ở lượt bấm 1:
  "Đơn vị 1/405: u = (135, 135, 135), r¹ = (117, 117, 171), r* = (105, 125, 175) ⇒ ‖r⁰−r*‖₁ = 30+10+40 = 80, ‖r¹−r*‖₁ = 12+8+4 = 24."
- Sửa kết luận thành: "co thật 24/80 = 0,3 < β: β là cận cho mọi đồ thị; đồ thị đường co đúng β (lec03-s03-10)."
- Ghi "Δ₀ = 8/45 (câu 2)" trong dòng của cận hệ quả, để không lẫn với Δ₀ = 2/9 của 03.7. Thêm "(hệ quả, lec03-s03-12)".
- Hiện dần theo bốn lượt: 80 → cận co 64 → sai số thật 24 → cận hệ quả 288.

**lec03-s07-05**
- Ở dòng dẫn, viết "c = (1−β)/n = 0,2/3 = 1/15 (δ = 0)". Viết "21·(1) + 6·(2): 243r_a = 63".
- **Thay** dòng "Trực quan" hiện có bằng dạng khai triển. Dạng này chính xác hơn và nối thẳng với biểu đồ ở s07-03:
  "Trực quan. Thay r* vào chính nó: r* = 0,2·r⁰ + 0,16·r¹ + 0,128·r² + … (trọng số 0,2·0,8ᵗ, r^t của 03.7): trung bình các vòng lặp, nặng ở vòng đầu gần u = 1/3."
  - Câu này giải thích được cả cột b: r⁰_b = 0,333 cao hơn r*, còn r¹_b = 0,278 thấp hơn, hai phần bù trừ nhau nên b gần như không đổi.
  - Kiểm bằng số: với a, 0,2·0,333 + 0,16·0,278 + 0,128·0,231 + 0,512·≈0,231 ≈ 0,259 = 21/81.
- Ghi độ dịch trên đầu mỗi cặp cột: a +0,028, b +0,001, c −0,030.

**lec03-s07-03**
- Sửa dòng kết luận thành: "Liên thông mạnh, không nút cụt; khuyên a→a là chu trình độ dài 1 ⇒ ƯCLN = 1 ⇒ hội tụ (lec03-s02-11)."
- Thêm "Hàng c thừa: mỗi cột tổng 1" ngay trước "Kiểm hàng c".
- Thêm nhãn trên biểu đồ: "Δ: 2/9 → 5/54".

**lec03-s07-13**
- Vẽ ô "0" nét đứt ở ô (D, D) của lưới k = 2. Đổi chú thích thành "khối chéo: cặp (i, 0)". Dưới lưới k = 2 ghi "q = 2+2+2+2; M₂₂: C, (D, 0)", như lec03-s05-04 đã làm.
- Đổi tiêu đề cột thành "H = 12q, k² khối" và "H = 12n, hàng khối". Ghi "chung hai cách" dưới tiêu đề cột I và cột bộ nhớ.
- Thêm vào kết luận, hiện ở lượt bấm 3:
  - "k = 1 ≡ MapReduce có Combine, 1 tác vụ (48); k = 4: mỗi cạnh một khối, H = 12(n+m) = 144 ≡ không Combine (lec03-s04-09)";
  - "k = 2: như lec03-s05-05";
  - "S_blocks(k=1) = 64 > S_adj = 48: bản ghi khối ghi thêm mã nguồn".
- Dòng "Lời giải" ghi tên hàm: "MAP-KHỐI (k² khối), MỘT-VÒNG-THEO-HÀNG-KHỐI".

**lec03-s07-12**
- Viết gợi ý ở dạng tổng quát rồi mới thay số: "I = S_blocks + 8kn = S_blocks + 32k; H = 12q, q ≤ min(kn, n+m) = min(4k, 12); bản ghi khối 8 byte (mã nguồn, bậc), mỗi đích 4 byte."
- Cho gợi ý hiện ở lượt bấm 1.
- Đổi "So với chi phí của hai cách" thành "So với MapReduce có/không Combine (lec03-s04-09)".

**lec03-s07-09**
- Thêm "Nhắc lại (lec03-s04-02): số thực 8 byte; bậc, mã đích 4 byte; m = tổng cột d_j."
- Gắn nhãn cho dòng E: "nút cụt vẫn có bản ghi (E, 0, [ ]): cần cho δ (lec03-s04-07)."

**lec03-s07-11**
- Thêm vạch 10⁹, 10¹², 10¹⁵, 10¹⁸ cho trục log, hoặc ghi giữa hai thanh "chênh ≈ 1,7·10⁶ lần".
- Thêm dòng "Đếm bit: mã ⌈log₂n⌉ bit (03.6 đếm byte, mã 4 byte)."
- Bỏ dòng chữ "n = 4: …" vì lưới đã thể hiện. Như vậy dòng "cách 2: 32 bit" không còn chạm chân trang.

**lec03-s07-02**
- Ghi "d = 3", "d = 2", "d = 2" cạnh các nút. Dưới M₀ thêm "khuyên tính vào bậc ra".
- Tô màu cạnh theo nguồn, mỗi nguồn một màu: ba cạnh của a một màu, hai cạnh của b, hai cạnh của c. Khi đó nhãn 5/36 và 2/9 trên hai mũi tên song song b↔c không còn lẫn.

### Ưu tiên 2: hình cho lec03-s07-06

Thêm hình bên phải trang: **ba thước số nằm ngang**, mỗi trang a, b, c một thước, đơn vị 1/405.
- Trên mỗi thước đánh ba chấm: u = 135 (rỗng), r¹ (đặc), r* (vạch đứng nét đứt).
- Mũi tên từ u tới r¹, ghi khoảng cách tới r* trước → sau:
  - a: 30 → 12;
  - b: 10 → 8, có nhãn "vượt qua r*", vì 117 < 125 < 135;
  - c: 40 → 4.
- Chú thích dưới hình: "tổng: 80 → 24 (câu 3)".

Hình này cho câu 3 một ví dụ để nhìn: mỗi trang co theo một tỷ lệ khác nhau, b thậm chí vượt qua r*, và tổng chỉ co 0,3. Nó thay được biểu đồ cột chồng đề xuất lần trước. Nếu trang chật, chuyển dòng "Trực quan" của trang lên dòng "Lời giải".

### Ưu tiên 3: mạch dẫn dắt

- **lec03-s07-00:** đổi dòng từ khóa thành "Ôn mục 2 → 5: phép lặp (2) · PageRank, cận co (3) · lưu đồ thị: byte, bit (4) · chia khối (5)".
- **Tiêu đề từng bài:** thêm "(ôn mục k)".
- **Vị trí mạch:** chuyển mạch 7 lên trước Tổng kết. Việc này không đổi số trang.

---

## Trần 72 trang (NT-DSFA-16)

- Mạch 1–6 có đúng 72 trang (đếm trong `cac-mach-khac.md`). Mạch 7 có 14 trang, toàn bài 86 trang.
- Nếu trần chỉ tính phần giảng, mạch 7 nằm ngoài trần. Dù vậy, mạch 7 tăng từ 11 lên 14 trang mà chưa nêu trang bù.
- Đề xuất bớt 3 trang, đưa mạch 7 về 11 trang:
  1. **Gộp lec03-s07-08 vào lec03-s07-09.**
     - Bỏ hình đồ thị (b), vì sinh viên đã thấy nó ở s07-01, s07-02, s07-04.
     - Giữ đồ thị (a) thu nhỏ bên trái và đề một dòng ở trên.
     - Hai bảng và dòng S hiện theo lượt bấm.
  2. **Gộp lec03-s07-10 vào lec03-s07-11.**
     - Khung đề rút thành hai dòng ở đầu trang.
     - Lời giải hiện theo lượt bấm.
     - Bỏ dòng "n = 4: …" để có chỗ.
  3. **Gộp lec03-s07-12 vào lec03-s07-13.**
     - Đề hai dòng ở trên.
     - Gợi ý hiện ở lượt bấm 1, bảng và ba lưới (thu nhỏ khoảng 20%) hiện ở các lượt sau.
     - Vì hàng k = 2 trùng lec03-s05-05, có thể cho hàng này hiện ngay kèm nhãn "đã tính ở lec03-s05-05". Cách này bớt một lượt bấm.

---

## Chấm điểm

Mục Kể lại như sinh viên vẫn còn nhiều chỗ "không rút ra được": s07-03, s07-05, s07-07, s07-09, s07-11, s07-12, s07-13. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa thể lên 9. Hai chỗ sửa (s07-03, s07-05) đi đúng hướng, nhưng chưa đủ để đổi điểm so với lần trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

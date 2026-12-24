# Nhận xét của Claude CLI (thay Codex): mạch 3 "Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 14 trang (lec03-s03-00, lec03-s03-01, lec03-s03-02, lec03-s03-03, lec03-s03-04, lec03-s03-05, lec03-s03-06, lec03-s03-07, lec03-s03-08, lec03-s03-09, lec03-s03-10, lec03-s03-11, lec03-s03-12, lec03-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,7; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,8; Cân bằng trực giác–chứng minh 8,7; Từ lý thuyết đến thuật toán 8,2. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bù nút cụt và bước dịch chuyển" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec03-s03-00, lec03-s03-01, lec03-s03-02, lec03-s03-03, lec03-s03-04, lec03-s03-05, lec03-s03-06, lec03-s03-07, lec03-s03-08, lec03-s03-09, lec03-s03-10, lec03-s03-11, lec03-s03-12, lec03-s03-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét lần 4: Mạch 3 "Bù nút cụt và bước dịch chuyển" (lec03-s03-00 … lec03-s03-13)

Tôi đã đọc 14 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`, rồi tính tay lại các số mới hoặc vừa sửa:

- **s03-03:** dòng (M̄e)_A = ½e_B + ¼e_B = −¼e_A đúng, vì e_A = −3e_B và e_C = e_B. Hàng B cũng cho −¼e_B, nên "Δ chia 4" đúng.
- **s03-06:** tổng 7/20 và 13/60 ở hai cột "bốn trang"; 1/5 và 4/15 ở hai cột "C cụt".
- **s03-12, bốn trang, β = 4/5:** τ = ε/4 = 2,5·10⁻⁹. Δ₂₀ = ⅕·0,4²⁰ ≈ 2,2·10⁻⁹ ≤ τ, còn Δ₁₉ ≈ 5,5·10⁻⁹ > τ, nên vòng 21 đúng.
- **s03-12, β = 0,85:** τ ≈ 1,76·10⁻⁹. 2β^(t+1) ≤ τ khi và chỉ khi t ≥ 128, nên vòng 129 đúng.
- Các r* ở s03-09 và các số 86, 118, 1/7, 8/27 ở s03-10 vẫn đúng.

**Mọi số trên trang đều đúng.**

**Tóm tắt.** Vòng này sửa đúng những chỗ "không rút ra được" lớn nhất của lần trước:

- s03-12 có phép tính ra 21 và 129;
- s03-03 có dòng lý do của −¼;
- thẻ ở s03-10 có tiêu đề "β × hệ số lệch" và lý do cho "mọi trang cụt";
- ý "Có nghiệm" ở s03-11 đã gỡ chỗ nén;
- s03-06 ghi tổng và nhãn "r¹ ≠ r*";
- s03-05 có nhãn "dịch chuyển" và dòng "chỉ bù: Δ = 2/3 mãi".

Còn ba nhóm chưa động tới:

1. **Cấu trúc:** định lý vẫn đứng sau mã giả; không có trang Cài đặt hay Đánh giá; s03-04 vẫn là trang dôi.
2. **s03-01:** không có câu nêu vấn đề; mũi tên bù vẫn chồng lên cạnh gốc.
3. **s03-12:** K chọn thế nào, K và τ phối hợp thế nào; chưa có mã giả cho phần cải tiến, chưa có hình.

---

## A. Kể lại như sinh viên

### 1. Ý đồ của phần này

Cuối Mạch 2, phép lặp lũy thừa hỏng trên ba đồ thị: C cụt làm tổng điểm tụt dần, bẫy C hút hết điểm về C, đồ thị đường làm điểm dao động mãi. Mạch này sửa theo hai bước:

- **Phép bù:** chia đều điểm đang nằm ở nút cụt cho mọi trang, nên tổng luôn bằng 1. Phép bù không cứu được bẫy C và đồ thị đường.
- **Bước dịch chuyển:** với xác suất 1 − β, người lướt nhảy tới một trang bất kỳ.

Sau đó mạch chứng minh ánh xạ F co. Vì vậy PageRank tồn tại, duy nhất trên mọi đồ thị, và sai số giảm ít nhất β lần mỗi vòng. Cuối cùng mạch chỉ cách đổi sai số mong muốn ε thành ngưỡng dừng τ.

Tôi kể được ý đồ này, nhưng **nhờ nhớ s02-11**. Trang s03-01 vào thẳng "Định nghĩa". Tiêu đề mới "Điểm ở nút cụt được chia đều" nói *cách sửa*, chưa nói *cái gì hỏng*. Dấu vết duy nhất của vấn đề là nhãn "mất 1/4" trong hình. **Lý do phải sửa chỉ rút ra được một phần từ trang chiếu (lec03-s03-00, lec03-s03-01).**

### 2. Các phương pháp

**(a) Phép bù: MỘT-VÒNG-BÙ (s03-01 → s03-04)**

- *Ý tưởng:* người lướt ở trang không có liên kết ra thì chọn đều một trang để đi tiếp. Nhờ vậy điểm ở nút cụt được chia đều chứ không mất.
- *Từng bước:*
  1. cộng điểm của mọi nút cụt;
  2. chia điểm theo liên kết như Mạch 2;
  3. cộng vào mỗi trang phần tổng ấy chia cho số trang.
- *Vì sao giải được:* hàng 1_Dᵀ = (0, 0, 1, 0) đặt dưới ma trận cho tôi thấy cột C được thay bằng cột đều 1/4. Mọi cột tổng 1, nên điểm không mất. Hình cột ở s03-03 chạm mức 1 mỗi vòng, còn cột gạch "không bù" tụt 3/4 → 13/24 → 19/48.
- *Khác Mạch 2:* thêm một lượt tính tổng nút cụt và một lượt cộng bù, nên 4n + m phép toán thay vì 2n + m.
- *Giới hạn:* (1/5, 4/15, 4/15, 4/15). Lệch nhân −¼ mỗi vòng, nay có dòng kiểm ở hàng A (mới, tốt). Một chỗ nhỏ: số hạng "¼e_B" thật ra là phần bù từ C (¼e_C); trang không nói e_C = e_B.
- *Hạn chế:* bẫy C không có nút cụt, nên phần bù bằng 0 (s03-04, s03-05).

**(b) PageRank: PAGERANK và MỘT-VÒNG-DỊCH-CHUYỂN (s03-05 → s03-09)**

- *Ý tưởng:* mỗi bước, với xác suất β người lướt đi theo liên kết; với xác suất 1 − β nhảy tới một trang chọn đều. Nhờ vậy không trang nào giữ người lướt mãi, và nhịp chẵn lẻ bị phá.
- *Từng bước* (kể được đủ từ mã giả s03-07):
  1. khởi tạo điểm đều;
  2. mỗi vòng, tính tổng điểm ở nút cụt;
  3. chia điểm theo liên kết, được z;
  4. tính phần chung mọi trang cùng nhận: phần dịch chuyển cộng β lần phần bù, chia n;
  5. ghi đè z bằng β lần z cộng phần chung;
  6. đo độ thay đổi; nếu không quá τ thì dừng, nếu không thì sang vòng sau, tối đa K vòng.
- *Vì sao giải được:* hình s03-05 cho thấy ở bẫy C, khoảng 5 bước người lướt rời C một lần; ở đồ thị đường, một lần nhảy làm B rơi vào bước lẻ. Hình s03-09 cho thấy cả ba đồ thị đều đã sửa.
- *Khác phép bù:* phần theo liên kết nhân β, có thêm phần chung; đặt β = 1 thì quay về phép bù.
- **Một phần (lec03-s03-06):** vì sao phần bù (2) cũng nhân β. Tôi phải tự suy ra rằng ở nút cụt người lướt nhận β·(1/n) + (1−β)·(1/n) = 1/n mỗi trang, tức nút cụt luôn "nhảy đều".
- **Một phần (lec03-s03-08):** ví dụ chạy tay chỉ có δ = 0, nên vế βδ của dòng 3 chưa bao giờ chạy bằng số. Các số 1/10 + 1/20 + 1/20 của cột "C cụt" ở s03-06 có, nhưng c = 1/10 không được tính ra.
- **Không rút ra được từ trang chiếu (lec03-s03-07, lec03-s03-08):** K và τ chọn thế nào. Ở s03-08, τ = 0,1 là số tùy ý.

**(c) Định lý co (s03-10, s03-11)**

- *Kể được:* lấy hiệu F(x) − F(y) thì phần chung trừ nhau mất; phép chia điểm không làm lệch lớn lên vì điểm trái dấu dồn về cùng trang thì triệt nhau; nhân β thì lệch co lại. Hình s03-11 cho thấy điều này bằng số: 4/3 → 4/3 → 16/15. Ý "Có nghiệm" nay đọc được (v = βM̄v nên ‖v‖ ≤ β‖v‖, vậy v = 0).
- **Một phần (lec03-s03-10):** thẻ "β × hệ số lệch: bốn trang 4/5 · 1/2". Trang không định nghĩa "hệ số lệch" và không nói ½ lấy từ s02-06. Ở dòng "mọi trang cụt: cột M̄ đều là u, 4/5 · 0", tôi phải tự viết M̄e = u·(tổng e) = 0.
- **Không rút ra được từ trang chiếu (lec03-s03-10, lec03-s03-12):** vì sao chọn β = 0,85. Số này xuất hiện ở chú giải và ở s03-12 mà không có lời nào.

**(d) Chọn ngưỡng dừng từ ε (s03-12)**

- *Ý tưởng:* các bước sau nhỏ dần theo cấp số nhân β, nên quãng còn lại tới r* không quá tổng của chúng. Vì vậy đo Δ là đủ để biết sai số thật.
- *Kể được:* τ = ε/4. Δ₂₀ ≈ 2,2·10⁻⁹ ≤ τ, nên dừng vòng 21. Với β = 0,85: Δ₀ ≤ 2β, mỗi vòng nhân β, nên không quá vòng 129.
- **Một phần:** công thức Δ_t = ⅕·0,4ᵗ phải tự ghép từ Δ₀ = 1/5 (s03-08) và hệ số 0,4 (s03-10). "Δ₂₀ ≤ τ nên vòng 21" cần nhớ dòng 6 của mã giả (trả t + 1).
- **Không rút ra được từ trang chiếu (lec03-s03-12):**
  - K đặt bằng bao nhiêu;
  - dừng theo τ (xấu nhất 129) so với chạy K = 118 vòng (s03-10) thế nào: τ "tệ hơn" hay "tốt hơn"?;
  - con số "bốn trang: 23" ở s06-01 (β = 0,85) không có ở mạch này.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời, chỉ từ mặt trang | Trang | Kể được? |
|---|---|---|---|
| δ = Σ_{j∈D} r_j | điểm đang nằm ở nút cụt, tức phần sẽ "mất 1/4" nếu không bù | s03-01 | ✓ |
| M̄ = M₀ + u·1_Dᵀ | 1_Dᵀ chỉ ra cột nút cụt (hàng 0, 0, 1, 0 trong hình); cột đó thay bằng u | s03-01 | ✓ (mới) |
| M̄r = M₀r + δu | (1) nhận theo liên kết; (2) tổng điểm cụt chia đều | s03-01 | ✓ |
| a = b/2 + b/4, a + 3b = 1 | A nhận nửa điểm của B, cộng phần bù bằng ¼ điểm của C | s03-03 | ✓ |
| (M̄e)_A = ½e_B + ¼e_B = −¼e_A | lệch đổi dấu, nhỏ đi 4 lần mỗi vòng. Số hạng ¼ là phần bù từ C, nhưng trang ghi e_B | s03-03 | ✓ (mới) |
| F(r)_i = β(Σ r_j/d_j + δ/n) + (1−β)/n | (1) theo liên kết; (2) bù; (3) dịch chuyển, mọi trang như nhau. Vì sao (2) nằm trong ngoặc β thì không có | s03-06 | (2) một phần |
| c = ((1−β)+βδ)/n; z_i ← βz_i + c | gộp (2) và (3) thành hằng chung; ghi đè z | s03-07 | ✓ (vế βδ chưa chạy bằng số) |
| F(r) = βM̄r + (1−β)u; tổng = β + (1−β) = 1 | dạng ma trận; F giữ phân phối. Không nối với ba phần màu ở s03-06 | s03-09 | một phần |
| ‖F(x)−F(y)‖₁ ≤ β‖x−y‖₁; ‖rᵗ−r*‖₁ ≤ 2βᵗ | mỗi vòng lệch co β lần; lệch ban đầu ≤ 2 | s03-10, s03-11 | ✓ |
| 4/5·½ = 0,4; 4/5·1 = 0,8; 4/5·0 = 0 | tốc độ thật = β × hệ số lệch một vòng; ½ và 1 lấy từ đâu thì không ghi | s03-10 | một phần |
| ‖r^{t+1}−r*‖₁ ≤ β/(1−β)·Δ_t | (1) β + β² + …; (2) đo được | s03-12 | ✓ |
| τ = (1−β)ε/β | đổi sai số mong muốn thành ngưỡng dừng | s03-12 | ✓ |
| Δ₂₀ = ⅕·0,4²⁰; Δ_t ≤ 2β^{t+1} | nguồn của 21 và 129 | s03-12 | ✓ / một phần (mới) |
| K | — | s03-07 | **không rút ra được** |
| 4n + m; 16n; 8n² | thêm n cho δ, n cho phần chung; hai véc-tơ; ma trận của F đặc | s03-02, s03-07 | ✓ |

**Chỗ cần sửa trước hết:**

1. s03-12: cách chọn K; K và τ phối hợp thế nào (cùng bảo đảm ε, τ dừng sớm).
2. s03-01: một câu nêu vấn đề trước Định nghĩa.
3. s03-06: lý do (2) nằm trong ngoặc β.
4. s03-08: chạy vế βδ ≠ 0 bằng số.
5. s03-10: nguồn ½, định nghĩa "hệ số lệch"; lý do β = 0,85.

---

## B. Đề xuất lần trước: đã thực hiện đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| E1: nguồn 21, 129; hình thước; mã giả CHỌN-DỪNG; viết lại kết luận về K và τ | s03-12 | **một phần, phần làm thì tốt** | Có τ = ε/4, Δ₂₀ ≤ τ và chuỗi Δ₀ ≤ 2β → Δ_t ≤ 2β^{t+1} → t ≥ 128, sạch và đúng. Câu dễ gây hiểu lầm "cận cần 118" đã bỏ. **Chưa làm:** hình, mã giả CHỌN-DỪNG, cách đặt K, quan hệ K và τ, dòng Δ_t = Δ₀·0,4ᵗ, dòng Δ₁₉ > τ. |
| E2: câu mở vấn đề, Trực quan lên đầu, chú 1_D, mũi tên bù không chồng cạnh gốc | s03-01 | **một phần** | Hàng 1_Dᵀ = (0, 0, 1, 0) dưới ma trận là cách chú hay hơn cả đề xuất. Tiêu đề thành câu khẳng định. **Chưa làm:** câu mở vấn đề; Trực quan vẫn ở cuối; ở hình "phép bù", đoạn A–C và C–D vẫn là nét đứt xanh hai đầu mũi tên, trông như cạnh hai chiều, và cạnh gốc A→C, D→C bị che. |
| E3: dòng lý do −¼; số trên mũ vòng 2, 3; chuyển "Bảo đảm" về | s03-03 | **một phần** | Dòng lý do đã có ở lượt bấm 8. Mũ vòng 2, 3 vẫn không ghi 13/48, 17/64. "Bảo đảm" vẫn ở s03-04. |
| E4: dòng C cụt (δ ≠ 0) ở s03-08 | s03-08 | **chưa làm** | Bảng vẫn chỉ có δ = 0. |
| E5: thẻ tốc độ có công thức chung và lý do | s03-10 | **phần lớn, làm tốt** | Tiêu đề "β × hệ số lệch"; dòng "cột M̄ đều là u … r¹ = u = r*". Thiếu nguồn ½ (s02-06) và 1 (s02-11), và bước M̄e = u·Σe = 0. Thẻ che mất chữ "vòng" của trục. |
| E6: hình s03-11 hiện dần; gỡ chỗ nén "Có nghiệm" | s03-11 | **một phần** | "Có nghiệm" đã sửa đúng. Hình vẫn hiện một lần, không có lượt bấm. |
| E7: trang Cài đặt và trang Đánh giá | — | **chưa làm** | |
| E7 (tách từ lần 2): gỡ trùng 1/5, 4/15; tổng hai cột bốn trang | s03-06 | **đã làm** | Nhãn "C cụt: r¹ ≠ r*" và tổng 7/20, 13/60 đã có. Gọn và đủ. |
| E8 s03-05: nhãn "dịch chuyển", "chỉ bù: Δ = 2/3 mãi" | s03-05 | **đã làm** | Cả hai đúng ý. |
| E8 s03-06: khung Bài toán; chuyển Mệnh đề dạng ma trận về đây | s03-06 | **chưa làm** | |
| E8 s03-07: đánh dấu chỗ khác LẶP-LŨY-THỪA; câu ý tưởng; sửa câu β = 1 | s03-07 | **phần lớn** | "Đặt β = 1: dòng 3–4 thành MỘT-VÒNG-BÙ" đã sửa. Có chú "▷ chỗ khác LẶP-LŨY-THỪA", nhưng là một dòng chú riêng không đánh số, khác quy ước "chữ đậm" của Mạch 5. Chú "▷ đo thay đổi" cũng bị đẩy lên một dòng riêng. Chưa có câu ý tưởng. |
| E8 s03-09: chỗ xuống dòng của Mệnh đề; đánh t thống nhất | s03-09 | **đã làm** | Mệnh đề nay hai dòng gọn; ba ô cùng "vòng 1–3". "gạch: trước" vẫn chỉ có dưới ô đầu. |
| F: sắp lại trình tự; gộp s03-04; thêm Cài đặt và Đánh giá | toàn mạch | **chưa làm** | Thứ tự 14 trang giữ nguyên. |

**Đánh giá chung:** lần này tác giả chọn đúng chỗ đau nhất về *nội dung*: phép tính 21 và 129, lý do −¼, lý do "mọi trang cụt", ý "Có nghiệm". Phần đã làm thì làm gọn và đúng. Các đề xuất *cấu trúc* (F, E7) và *hình* (s03-01, s03-11, s03-12) vẫn đứng yên qua hai vòng. Phần lớn số điểm còn thiếu nằm ở đây.

---

## C. Đối chiếu trình tự NT-DSFA-14

Phân vai các thuật toán:

- **PageRank** là thuật toán chính, phải đi đủ vòng.
- **Phép bù** là cải tiến của phép lặp lũy thừa, đi vòng rút gọn. Vòng này đã đủ: ý tưởng s03-01, mã giả s03-02, độ phức tạp s03-02, chạy tay s03-03.
- **Chọn τ theo ε** là cải tiến tiêu chí dừng, đi vòng rút gọn.

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán PageRank | "PageRank: phân phối r* = F(r*)" lồng giữa s03-06; không có khung Đầu vào/Đầu ra. Mạch 1 (s01-06, s01-12) và Mạch 4, 5 đều có khung này | **L1** (còn) |
| Ví dụ | ba đồ thị hỏng, s03-05 ✓ | — |
| Ứng dụng | nêu một lần ở s01-11, không lặp ✓ | — |
| Tính chất, có chứng minh | Mệnh đề "F giữ phân phối" ở s03-09 và Định lý co ở s03-10, s03-11 đều đứng **sau** mã giả và chạy tay. Vế "r* là phân phối" của chứng minh lại dựa vào Mệnh đề ở s03-09 | **L2** (còn) |
| Ý tưởng (phép bù) | s03-01: Định nghĩa đứng trước Trực quan; không có câu nêu vấn đề | **L3** (còn) |
| Ý tưởng (thuật toán PageRank) | "lặp F; mỗi vòng chỉ cần z, δ, c; không lập ma trận" chỉ có ở đáy s03-07, **sau** mã giả | **L4** (còn) |
| Mã giả, hàm con có tên, có gọi lại | s03-02 ✓, s03-07 ✓ | — |
| Chạy tay ngay sau mã giả, hiện dần | s03-03 ✓ (8 lượt bấm), s03-08 ✓ (6 lượt bấm); vế βδ chưa chạy | **L5** (nhẹ) |
| Cài đặt | không có trang; hai lưu ý ở đáy s03-07. Mạch 2 (s02-07) và Mạch 4 (s04-07) đều có trang Cài đặt | **L6** (còn) |
| Đánh giá: bất biến | "F giữ phân phối" ở s03-09; không có bảng khởi tạo / duy trì / kết thúc như s02-08 | **L7** (còn) |
| Đánh giá: thời gian, bộ nhớ, tốt nhất / xấu nhất / trung bình | rải ở bốn trang: 4n+m và 16n (s03-07); tốt nhất (thẻ s03-10); xấu nhất 86, 118 (s03-10) và 129 (s03-12); thực tế 21 (s03-12). Không có trang nào gom lại, dù s06-05 tổng kết như thể đã có | **L8** (còn) |
| Cải tiến, vòng rút gọn | s03-12 có ý tưởng và số vòng; **thiếu mã giả** (đặt τ, K, gọi PAGERANK) | **L9** (còn) |
| Bài tập | s03-13 ✓ | — |
| Không dôi trang | s03-04 chỉ có một dòng "Bảo đảm" và một câu hỏi | **L10** (còn) |

---

## D. Vấn đề cụ thể theo trang

[còn] = đã nêu, chưa sửa. [mới] = lần này mới nêu.

- **lec03-s03-01**
  - [còn] Không có câu nêu vấn đề; Định nghĩa đứng trước Trực quan.
  - [còn] Ở hình "phép bù", A–C và C–D là nét đứt xanh có mũi tên ở cả hai đầu. Cạnh gốc A→C và D→C bị che, nên trông như cạnh hai chiều.
- **lec03-s03-03**
  - [còn] Mũ vòng 2, 3 không ghi số.
  - [mới, nhẹ] "¼e_B" nên ghi "¼e_C = ¼e_B" để thấy đây là phần bù từ C.
- **lec03-s03-04** [còn]: trang dôi. Tiêu đề "giới hạn" dễ đọc thành limit, đúng lúc trang trước vừa dùng "Giới hạn (a, b, b, b)".
- **lec03-s03-06** [còn]
  - Không có lý do phần bù (2) nằm trong ngoặc β.
  - Không có khung Bài toán.
- **lec03-s03-07**
  - [mới, nhẹ] Hai chú thích "▷ chỗ khác LẶP-LŨY-THỪA" và "▷ đo thay đổi" thành dòng riêng không đánh số. Trông như hai câu lệnh, lệch kiểu chú cuối dòng ở s02-05.
  - [còn] Không có câu ý tưởng trước mã giả.
- **lec03-s03-08**
  - [còn] Chỉ chạy δ = 0.
  - [còn] τ = 0,1 tùy ý, không nối với s03-12.
- **lec03-s03-09**
  - [còn] Mệnh đề dạng ma trận không tô màu theo (1), (2), (3) của s03-06.
  - [còn, nhẹ] Chú "gạch: trước" chỉ có dưới ô đầu.
- **lec03-s03-10**
  - [mới, nhẹ] Thẻ che mất chữ "vòng" của trục ngang.
  - [còn] "Hệ số lệch" chưa định nghĩa, không dẫn nguồn ½ và 1.
  - [mới] β = 0,85 xuất hiện ở chú giải mà không có lời nào.
- **lec03-s03-11**
  - [còn] Hình năm hàng hiện một lần.
  - [mới, nhẹ] Công thức trong các gạch đầu dòng bị ngắt giữa biểu thức ("(I −" / "βM̄)r"; "v =" / "βM̄v"), khó đọc.
- **lec03-s03-12**
  - [còn] Không có K; không có quan hệ K và τ; không có mã giả; không có hình.
  - [mới, nhẹ] "dừng không quá vòng" / "129." bị ngắt dòng.
  - [mới] s06-01 nhắc "bốn trang: 23" (β = 0,85) nhưng mạch này không có số đó. Tôi đã kiểm: hệ số 0,85·½ = 0,425 và Δ₀ = 0,85·¼ = 0,2125, nên Δ₂₁ ≈ 3,3·10⁻⁹ > τ và Δ₂₂ ≈ 1,4·10⁻⁹ ≤ τ, PAGERANK dừng ở vòng 23.
- **lec03-s03-13:** tốt.

---

## E. Đề xuất, theo thứ tự ưu tiên

### E1. s03-12: cho thấy K và τ cùng bảo đảm ε, τ dừng sớm (ưu tiên cao nhất)

**Hình mới**: một trục ngang "vòng" từ 0 đến 130, hai hàng mốc.

- **Hàng β = 4/5, bốn trang:**
  - mốc **18**, nhạt: "sai số thật ≤ ε (phải biết r*)", vì 1/7·0,4ᵗ ≤ 10⁻⁸ khi t ≥ 18;
  - mốc **21**, đậm: "Δ₂₀ ≤ τ: PAGERANK trả (r²¹, 21)";
  - mốc **86**, gạch: "K từ định lý co, đúng cho mọi đồ thị".
- **Hàng β = 0,85:** mốc **23** "bốn trang, theo τ", mốc **118** "K", mốc **129** "xấu nhất theo τ".
- **Chú thích dưới hình:** "τ trễ 3 vòng so với thật (giá của việc không biết r*), nhưng sớm hơn K 65 vòng".

Tại vòng 21 của hàng trên, có thể thêm một thước nhỏ ba vạch:

- thật ‖r²¹ − r*‖₁ ≈ 6,3·10⁻¹⁰;
- cận hệ quả 4·Δ₂₀ ≈ 8,8·10⁻⁹;
- ε = 10⁻⁸.

Thước này cho thấy cận lỏng khoảng 14 lần nhưng vẫn an toàn.

**Thay câu ở dòng β = 0,85** bằng: "Hai cách cùng bảo đảm sai số ≤ ε: **K = 118** chắc chắn, không cần đo; **τ** đo Δ. Xấu nhất τ chậm hơn K 11 vòng, vì τ nhỏ hơn ε β/(1−β) lần, nhưng thường dừng sớm hơn nhiều. Gọi PAGERANK với cả hai; dừng ở điều kiện nào đến trước cũng được."

**Mã giả rút gọn**, ba dòng, đặt cạnh hình:

```
CHỌN-DỪNG(β, ε)
1 τ ← (1 − β) ε / β            ▷ hệ quả
2 K ← ⌈ln(ε/2) / ln β⌉          ▷ cận 2βᵗ ≤ ε
3 trả (τ, K)                     ▷ rồi gọi PAGERANK(G, β, τ, K)
```

Kèm dòng chi phí: "O(1); số vòng ≤ K, mỗi vòng 4n + m". Tôi đã kiểm: dòng 2 cho 86 với β = 4/5 và 118 với β = 0,85.

Để có chỗ, chuyển ba dòng chứng minh "129" sang trang Đánh giá (E5).

### E2. s03-01: nêu vấn đề trước và sửa hình bù

- **Lượt bấm 0:** "Mạch 2: C cụt làm tổng tụt 1 → 3/4 → 13/24 → 19/48. **Trực quan.** Người lướt ở nút cụt chọn đều một trang để đi tiếp." Đưa Định nghĩa xuống lượt bấm 1.
- **Hình "phép bù":**
  - giữ các cạnh gốc bằng nét liền xám, đúng như hình "không bù";
  - vẽ bốn mũi tên bù thành **cung cong xanh đi vòng phía ngoài** từ C tới A (vòng trái), tới D (vòng dưới), tới B (đường chéo hiện có) và khuyên C → C;
  - mỗi cung ghi "1/16".

  Như vậy không cung nào trùng cạnh A→C hay D→C.

### E3. s03-06: một dòng lý do cho phần bù nằm trong β, và khung Bài toán

- Thay câu Trực quan bằng: "**Trực quan.** Mỗi trang nhận ≥ (1−β)/n. Ở nút cụt: β·(1/n) + (1−β)·(1/n) = 1/n, tức nút cụt luôn nhảy đều."
- Thêm khung ở lượt bấm 0: "**Bài toán PageRank.** Đầu vào: G, β ∈ (0, 1). Đầu ra: phân phối r* với r* = F(r*)."
- Chuyển Mệnh đề "F(r) = βM̄r + (1−β)u, tổng 1" từ s03-09 về đây, tô màu: βM̄r ứng với (1) + (2) trong ngoặc, (1−β)u ứng với (3).

### E4. s03-08: chạy vế βδ và nối τ với ε

- **Lượt bấm 7**, một dòng dưới bảng: "C cụt, t = 0: δ = 1/4, c = (1/5 + 1/5)/4 = 1/10; r¹ = (1/5, 4/15, 4/15, 4/15) (cột phải s03-06); Δ₀ = 1/10 ≤ τ: trả (r¹, 1)." Tôi đã kiểm: khoảng cách tới r* = (15, 19, 19, 19)/72 là 1/60.
- **Lượt bấm 8:** "τ = 0,1 ứng với ε = 4τ = 0,4 (s03-12): bảo đảm nhưng lỏng; thật ≈ 0,023 (vòng tròn ở s03-10)."

### E5. Trang Cài đặt và trang Đánh giá (bù bằng trang gộp ở F)

**Trang "Cài đặt: PageRank"**, bảng Đúng / Sai / Hậu quả theo mẫu s04-07, không có mã. Các số đều tính trên C cụt, r = u, β = 4/5 (tôi đã kiểm):

| Đúng | Sai | Hậu quả |
|---|---|---|
| c = ((1−β) + βδ)/n | quên nhân β: ((1−β) + δ)/n | tổng 1 + (1−β)δ = 21/20 |
| δ đọc mọi nút cụt | danh sách thiếu C | c = 1/20 thay 1/10, tổng 4/5 (khớp s04-07) |
| δ, z tính từ r cũ; z là mảng mới | ghi đè r giữa vòng | như s02-07: đọc nhầm điểm mới |
| không lập ma trận của F | lập ma trận đặc | 8n² byte (chuyển từ s03-07) |
| kiểm Σr = 1 mỗi vòng | bỏ qua | không phát hiện được hai lỗi đầu |
| τ, K từ CHỌN-DỪNG | τ tùy ý | không biết sai số thật |

**Trang "Đánh giá: PageRank"**, thay s03-10. Giữ hình log và thẻ, thêm bảng gọn bên dưới:

- **Bất biến:** rᵗ là phân phối (khởi tạo: u; duy trì: Mệnh đề; kết thúc: trả phân phối), và ‖rᵗ − r*‖₁ ≤ 2βᵗ.
- **Một vòng:** 4n + m phép toán, 16n byte.
- **Tốt nhất:** 1 vòng, khi mọi trang cụt; thêm dòng lý do "M̄e = u·(Σe) = 0".
- **Xấu nhất:** chạy K = 86 hoặc 118 vòng; theo τ thì ≤ 129, kèm ba dòng chứng minh chuyển từ s03-12. Đồ thị đường đạt đúng tốc độ β.
- **Thực tế:** bốn trang dừng ở vòng 21 (β = 4/5) hoặc 23 (β = 0,85); web cỡ 50 vòng (s01-13).
- **Chọn β:** β nhỏ thì nhanh nhưng r* bị kéo về phân phối đều; β lớn thì giữ cấu trúc liên kết nhưng chậm, và bẫy giữ nhiều hơn (bẫy C: 95/148 ≈ 64% với β = 4/5, toàn bộ với β = 1). Thực tế thường dùng 0,85.

Thẻ tốc độ thêm dòng "hệ số lệch: lệch nhân bao nhiêu sau một vòng chia điểm (s02-06: −½; s02-11: −1; s03-03: −¼)" và đặt lệch khỏi trục.

### E6. Sửa hình và chữ nhỏ

- **s03-11:** sáu lượt bấm
  1. x, y;
  2. phần chung, "trừ nhau: mất";
  3. x − y, 4/3;
  4. chia điểm, "không giãn";
  5. × β, 16/15;
  6. ô "vì sao không giãn".

  Đặt các đẳng thức của ý "Có nghiệm" thành dòng riêng để không bị ngắt giữa biểu thức.
- **s03-03:** ghi 13/48, 17/64 trên mũ; đổi "¼e_B" thành "¼e_C = ¼e_B"; chuyển dòng "Bảo đảm" về đây, đúng lúc hình cột chạm 1.
- **s03-07:** in đậm dòng 3 (theo quy ước của Mạch 5) thay dòng chú riêng; đưa "▷ đo thay đổi" về cuối dòng 4. Thêm câu ý tưởng ở đầu trang: "Lặp F như Mạch 2; mỗi vòng chỉ cần z = M₀r, δ và hằng c."
- **s03-09:** thêm "gạch: trước" dưới ba ô. Ô trống do chuyển Mệnh đề đi (E3) dùng cho dòng "bất biến: tổng luôn 1, đã kiểm ở ô C cụt".

---

## F. Trình tự đề xuất và ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 13 + 13 + 14 + 12 + 12 + 8 = **72 trang**, đã chạm trần. Đề xuất **giữ đúng 14 trang**:

- **Gộp s03-04** (dòng "Bảo đảm" về s03-03, câu hỏi vào s03-05). Trang rảnh dùng cho **Cài đặt**.
- **Tách s03-10 không tốn trang**: phát biểu định lý chuyển vào trang chứng minh (thay ý "Tốc độ", ý này sang Đánh giá); hình log ở lại làm trang **Đánh giá**.

| Mới | Nội dung | Nguồn | Vai trò |
|---|---|---|---|
| 1 | Tiêu đề | s03-00 | — |
| 2 | Vấn đề → Trực quan → Định nghĩa bù, hình sửa (E2) | s03-01 | vấn đề, ý tưởng (bù) |
| 3 | Mã giả bù, 4n + m | s03-02 | mã giả, chi phí (bù) |
| 4 | Chạy tay bù, lý do −¼, "Bảo đảm" (E6) | s03-03 + dòng "Bảo đảm" của s03-04 | chạy tay, tính chất (bù) |
| 5 | Câu hỏi bẫy C (lượt bấm 0) → lời giải → β, 1−β, ba cột hình | s03-04 + s03-05 | hạn chế của bù; ví dụ; ý tưởng dịch chuyển |
| 6 | Khung Bài toán, F ba phần, Mệnh đề dạng ma trận, lý do (2) trong β (E3) | s03-06 + Mệnh đề của s03-09 | bài toán PageRank |
| 7 | Định lý co: phát biểu + ý tưởng chứng minh, hình hiện dần | phát biểu của s03-10 + s03-11 | tính chất có chứng minh, **trước** mã giả |
| 8 | Câu ý tưởng + mã giả PAGERANK | s03-07 | ý tưởng, mã giả |
| 9 | Chạy tay, thêm C cụt và τ ↔ ε (E4) | s03-08 | chạy tay |
| 10 | Ba đồ thị hỏng đã sửa, bảng r* | s03-09 | kiểm chứng |
| 11 | **Cài đặt: PageRank** (E5) | trang rảnh từ s03-04 | cài đặt |
| 12 | **Đánh giá:** hình log, thẻ, bất biến, tốt nhất / xấu nhất / thực tế, chọn β, chứng minh 129 (E5) | s03-10 + ý "Tốc độ" của s03-11 + phần "129" của s03-12 | đánh giá |
| 13 | Ngưỡng dừng: hệ quả, 21, hình mốc 18 / 21 / 86 và 23 / 118 / 129, CHỌN-DỪNG (E1) | s03-12 | cải tiến (vòng rút gọn) |
| 14 | Bài tập 03.2 | s03-13 | bài tập |

**Phương án tối thiểu**, nếu không muốn dời trang: làm E1–E4 trong các trang hiện có. Các ô "không rút ra được" và phần lớn ô "một phần" ở mục A sẽ hết. Vẫn còn lệch L2 (định lý sau mã giả), L6–L8 (không có Cài đặt, đánh giá rải rác) và L10 (trang dôi s03-04).

---

## G. Chấm điểm

Mục Kể lại đầy hơn rõ rệt: 21, 129, −¼, "mọi trang cụt" và ý "Có nghiệm" nay kể được từ mặt trang. Nhưng vẫn còn:

- ô "không rút ra được": K và quan hệ K với τ; β = 0,85;
- ô "một phần": câu mở ở s03-01, lý do (2) trong β ở s03-06, vế βδ ở s03-08, hệ số ½ ở s03-10.

Vì vậy ba tiêu chí có điều kiện vẫn dưới 9, dù hai tiêu chí tăng nhẹ:

- "Hiểu trực quan thuật toán" tăng nhờ s03-12 và thẻ s03-10;
- "Liên kết ví dụ–toán" tăng nhờ dòng −¼, phép tính 21 và nhãn r¹ ≠ r*.

"Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" gần như đứng yên: trình tự chưa sửa, chưa có trang Cài đặt và Đánh giá, phần cải tiến chưa có mã giả, K vẫn không có nguồn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,8 |
| Cân bằng trực giác–chứng minh | 8,7 |
| Từ lý thuyết đến thuật toán | 8,2 |

# Nhận xét của Claude CLI (thay Codex): mạch 3 "Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `378d244`; 14 trang (lec03-s03-00, lec03-s03-01, lec03-s03-02, lec03-s03-03, lec03-s03-04, lec03-s03-05, lec03-s03-06, lec03-s03-07, lec03-s03-08, lec03-s03-09, lec03-s03-10, lec03-s03-11, lec03-s03-12, lec03-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét lần 3: Mạch 3 "Bù nút cụt và bước dịch chuyển" (lec03-s03-00 … lec03-s03-13)

Tôi đã đọc 14 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Tôi tính tay lại mọi số liệu mới hoặc vừa sửa:

- bảng s03-03, kể cả lời giải a = b/2 + b/4 ⇒ (1/5, 4/15, 4/15, 4/15);
- bảng s03-08 (13/40, 9/40, 31/100, 23/100, Δ₁ = 2/25);
- ba véc-tơ r* và cột "chỉ bù" ở s03-09;
- dãy 0,53 → 0,43 → 0,34 ở s03-09;
- dãy 4/3 → 4/3 → 16/15 và ô (+1, 0, −1) → 0 ở s03-11;
- thẻ 0,4 và 0,8, vòng tròn r² = 1/7 · 0,4² ≈ 0,023, các mốc 86 và 118 ở s03-10;
- vòng 21 (β = 4/5) và vòng 129 (β = 0,85) ở s03-12.

**Mọi số trên trang đều đúng.** Lỗi nhãn ở hình s03-08 đã hết.

**Tóm tắt.** Lần này sửa thật, khác hẳn vòng trước:

- mã giả PAGERANK viết đủ;
- hình s03-08 sửa nhãn, bảng chạy tay dàn lại;
- s03-05 có tiêu đề cột khớp hình và bốn mũi tên dịch chuyển;
- hình s03-11 vẽ lại có số, có tên đồ thị, có ba hàng "phần chung / chia điểm / × β";
- câu Trực quan ở s03-10 có vế "nhân β co lại", thêm thẻ "sai số nhân mỗi vòng";
- bảng s03-09 ghi β = 4/5 và có thêm cột "chỉ bù".

Còn ba nhóm chưa làm:
1. **Trình tự:** định lý vẫn đứng sau mã giả; không có trang cài đặt hay đánh giá; s03-04 vẫn đứng riêng.
2. **Trang mở đầu s03-01:** Định nghĩa vẫn đứng trước Trực quan; ký hiệu 1_D chưa định nghĩa; mũi tên bù vẫn chồng lên cạnh gốc.
3. **Trang s03-12:** các số 21 và 129 chỉ nêu kết quả; phần cải tiến chưa có mã giả.

---

## A. Kể lại như sinh viên

### 1. Ý đồ của phần này

Cuối Mạch 2, phép lặp lũy thừa hỏng trên ba đồ thị:
- C cụt làm tổng điểm tụt dần;
- bẫy C hút hết điểm về C;
- đồ thị đường làm điểm dao động mãi.

Mạch này sửa theo hai bước:
1. **Phép bù:** chia đều điểm đang nằm ở nút cụt cho mọi trang, nhờ đó tổng luôn bằng 1.
2. **Bước dịch chuyển:** phép bù không cứu được bẫy và nhịp chẵn lẻ, nên thêm bước "với xác suất 1−β nhảy tới một trang bất kỳ".

Sau đó mạch chứng minh ánh xạ mới F co. Vì vậy PageRank tồn tại, duy nhất trên mọi đồ thị, và sai số giảm ít nhất β lần mỗi vòng. Cuối cùng mạch chỉ cách chọn ngưỡng dừng τ từ sai số mong muốn ε.

Tôi kể lại được ý đồ này, nhưng **nhờ nhớ s02-11**. Trang s03-01 vào thẳng "Định nghĩa", không có câu nào nhắc vì sao phải sửa. Gợi ý duy nhất là nhãn "mất 1/4" trong hình. Phụ đề s03-00 chỉ là một danh sách từ khóa. *Lý do cần sửa chỉ rút ra được một phần từ trang chiếu (lec03-s03-00, lec03-s03-01).*

### 2. Các phương pháp

**(a) Bù nút cụt: MỘT-VÒNG-BÙ (s03-01 → s03-04)**
- *Ý tưởng:* người lướt đứng ở trang không có liên kết ra thì chọn đều một trang để đi tiếp. Nhờ vậy điểm của nút cụt được chia đều, không mất.
- *Từng bước:*
  1. cộng điểm của mọi trang cụt;
  2. chia điểm theo liên kết như Mạch 2;
  3. cộng vào mỗi trang tổng điểm cụt chia cho số trang.
- *Vì sao giải được:* cột của trang cụt trở thành cột đều (ma trận M̄ ở s03-01, cột C toàn 1/4), nên mọi cột có tổng 1 và điểm không mất. Hình s03-03 cho thấy cột tổng luôn chạm 1, trong khi các cột gạch "không bù" tụt dần 3/4 → 13/24 → 19/48.
- *Khác Mạch 2:* thêm một lượt tính tổng nút cụt và một lượt cộng bù, nên tốn 4n+m phép toán thay vì 2n+m.
- *Giới hạn:* điểm tiến tới (1/5, 4/15, 4/15, 4/15), vì a = b/2 (B gửi A) + b/4 (phần bù từ C). Độ thay đổi Δ chia 4 mỗi vòng.
- **Không rút ra được từ trang chiếu (lec03-s03-03):** vì sao lệch thỏa M̄e = −¼e. Mạch 2 (s02-06) có dòng "Hàng A của M₀e …" để sinh viên tự kiểm; trang này thì không.
- *Hạn chế:* bẫy C không có nút cụt, nên phần bù bằng 0 và C vẫn hút hết (s03-04, s03-05).

**(b) PageRank: PAGERANK và MỘT-VÒNG-DỊCH-CHUYỂN (s03-05 → s03-09)**
- *Ý tưởng:* mỗi bước, với xác suất β người lướt đi theo liên kết; với xác suất 1−β người lướt nhảy tới một trang chọn đều.
- *Từng bước:*
  1. khởi tạo điểm đều;
  2. mỗi vòng tính tổng điểm cụt;
  3. chia điểm theo liên kết, được z;
  4. tính phần chung mọi trang cùng nhận: phần dịch chuyển cộng phần bù đã nhân β, chia cho n;
  5. ghi đè z bằng β lần z cộng phần chung;
  6. đo độ thay đổi; nếu không quá τ thì dừng, nếu không thì sang vòng sau, tối đa K vòng.

  Mã giả s03-07 cho tôi kể lại đủ các bước này.
- *Vì sao giải được:*
  - ở bẫy C, cứ khoảng 5 bước người lướt rời C một lần;
  - ở đồ thị đường, một lần nhảy phá nhịp chẵn lẻ;
  - mọi trang nhận ít nhất (1−β)/n;
  - s03-09 cho thấy cả ba đồ thị đều đã sửa.
- *Khác phép bù:* phần theo liên kết nhân β, và có thêm phần chung; β = 1 thì quay về phép bù.
- **Một phần (lec03-s03-06):** vì sao phần bù (2) cũng nhân β. Tôi phải tự suy ra rằng chỉ người lướt "đi theo liên kết" mới gặp tình huống cụt.
- **Một phần (lec03-s03-08):** ví dụ chạy tay có δ = 0, nên dòng 1 và vế βδ của dòng 3 chưa bao giờ được chạy với số khác 0. Nhánh này chỉ hiện trong hình cột s03-06.
- **Gây bối rối (lec03-s03-06 / s03-09):** cột "C cụt: vòng 1" cho (1/5, 4/15), trùng đúng giới hạn của phép bù. Trong khi đó bảng s03-09 ghi PageRank của C cụt là (15, 19, 19, 19)/72. Hai trang không nói đây là trùng hợp.

**(c) Định lý co (s03-10, s03-11)**
- Kể được:
  - lấy hiệu F(x) − F(y) thì phần chung trừ nhau mất;
  - còn lại phép chia điểm, vốn không làm tổng lệch lớn lên vì điểm trái dấu dồn vào cùng một trang thì triệt nhau;
  - rồi nhân β nên lệch co lại.

  Hình s03-11 cho thấy điều này bằng số: 4/3 → 4/3 → 16/15.
- Từ đó suy ra có đúng một điểm cố định, và sai số không quá 2βᵗ.
- **Một phần (lec03-s03-10):** thẻ "bốn trang: 4/5 · 1/2 = 0,4". Tôi phải tự nhớ rằng 1/2 là hệ số lệch ở s02-06; trang không nói "tốc độ thật = β × hệ số lệch của một vòng chia điểm".
- **Không rút ra được từ trang chiếu (lec03-s03-10):** dòng "mọi trang cụt: 0: r¹ = u = r*", tức vì sao khi mọi trang cụt thì F(r) = u với mọi r.
- **Một phần (lec03-s03-11):** ý "Có nghiệm" bị nén. Muốn hiểu "(I − βM̄)v = 0 cho ‖v‖ ≤ β‖v‖", tôi phải tự viết v = βM̄v.

**(d) Chọn ngưỡng dừng từ sai số mong muốn (s03-12)**
- *Ý tưởng:* các bước sau nhỏ dần theo cấp số nhân β, nên quãng còn lại tới r* không quá tổng của chúng. Vì vậy chỉ cần nhìn Δ là biết sai số thật.
- *Khác Mạch 2:* τ không còn chọn tùy ý (10⁻³ ở s02-06), mà tính từ ε.
- **Không rút ra được từ trang chiếu (lec03-s03-12):**
  - "Bốn trang, β = 4/5, ε = 10⁻⁸: dừng vòng 21": không có τ = ε/4 và Δ_t = (1/5) · 0,4ᵗ;
  - "không quá 129 vòng": không có Δ_t ≤ 2β^{t+1};
  - K và τ phối hợp thế nào, và vì sao dừng theo τ lại "chậm hơn" cận 118;
  - vì sao chọn β = 0,85.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời, chỉ từ mặt trang | Trang | Kể được? |
|---|---|---|---|
| δ = Σ_{j∈D} r_j | điểm đang nằm ở nút cụt, tức phần sẽ mất nếu không bù | s03-01 | ✓ |
| M̄ = M₀ + u·1_Dᵀ | thay cột 0 của trang cụt bằng cột đều 1/n. Hình "cột C: u" giúp hiểu, nhưng 1_D chưa định nghĩa | s03-01 | một phần |
| M̄r = M₀r + δu | (1) phần nhận theo liên kết; (2) tổng điểm cụt chia đều | s03-01 | ✓ |
| a = b/2 + b/4, a + 3b = 1 | A nhận nửa điểm của B, cộng phần bù bằng 1/4 điểm của C | s03-03 | ✓ (mới) |
| M̄e = −¼e | lệch đổi dấu, nhỏ đi 4 lần mỗi vòng; vì sao là −¼ thì không thấy | s03-03 | một phần |
| F(r)ᵢ = β Σ r_j/d_j + βδ/n + (1−β)/n | (1) theo liên kết, nhân β; (2) phần bù, nhân β (lý do không ghi); (3) phần dịch chuyển, giống nhau ở mọi trang | s03-06 | ✓ / (2) một phần |
| c = ((1−β)+βδ)/n; zᵢ ← βzᵢ + c | gộp (2) và (3) thành hằng số chung; ghi đè lên z | s03-07 | ✓ |
| F(r) = βM̄r + (1−β)u | dạng ma trận, tổng bằng β + (1−β) = 1. Trang không nối dạng này với ba phần ở s03-06 | s03-09 | một phần |
| ‖F(x)−F(y)‖₁ ≤ β‖x−y‖₁; ‖rᵗ−r*‖₁ ≤ 2βᵗ | sau mỗi vòng, lệch giữa hai véc-tơ co β lần; sai số ban đầu ≤ 2 | s03-10, s03-11 | ✓ (mới đầy đủ) |
| 4/5 · 1/2 = 0,4; 4/5 · 1 = 0,8 | β nhân hệ số lệch của một vòng chia điểm (phải tự nhớ Mạch 2) | s03-10 | một phần |
| (I − βM̄) khả nghịch | điểm cố định là nghiệm một hệ tuyến tính; bước suy luận bị nén | s03-11 | một phần |
| ‖r^{t+1}−r*‖₁ ≤ β/(1−β) · Δ_t | (1) tổng β + β² + …; (2) Δ đo được | s03-12 | ✓ |
| τ = (1−β)ε/β | đổi sai số mong muốn thành ngưỡng dừng | s03-12 | ✓ |
| 21 vòng; 129 vòng | — | s03-12 | **không rút ra được** |
| 4n+m; 16n; 8n² | thêm n cho tổng nút cụt và n cho phần chung; hai véc-tơ r, z; ma trận của F đặc | s03-02, s03-07 | ✓ |

**Chỗ cần sửa trước hết:**
1. s03-12: nguồn của 21 và 129; cách K và τ phối hợp.
2. s03-03: lý do của M̄e = −¼e.
3. s03-10: lý do "mọi trang cụt"; nguồn của hệ số 1/2.
4. s03-01: câu mở vấn đề; ký hiệu 1_D.
5. s03-08: chưa chạy nhánh δ ≠ 0.
6. s03-06: sự trùng 1/5, 4/15.

---

## B. Đề xuất lần trước: đã thực hiện đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| E1: sửa nhãn hình, tách bảng, thêm hàng C cụt, ẩn dụ "quỹ" thành chữ | s03-08 | **phần lớn, làm tốt** | Nhãn đúng (31/100, 23/100). Bảng dạng hàng z_A, z_B, r_A, r_B, Δ_t theo cột t = 0, 1 rất dễ đọc. Chỉ số Δ_t đã khớp s03-12. Câu "Trực quan. Mỗi trang giữ 4/5 …, quỹ chung chia đều" đã lên mặt trang. **Chưa làm:** hàng C cụt (δ ≠ 0). |
| E2: tách dải tình trạng, bốn mũi tên 1/20, lý do (B) bằng chữ | s03-05 | **làm tốt** | Ba tiêu đề "bẫy C: chưa sửa / cách sửa: dịch chuyển / đường: chưa sửa" khớp với hình bên dưới; lỗi lệch nhãn đã hết. Có bốn mũi tên tới A, B, C, D kèm "mỗi trang 1/20", có "β: ở lại C". Lý do (B) có chữ: "bẫy C không cụt, bù bằng 0". Còn một chỗ nhỏ, xem D. |
| E3: trực giác "co" và hình ba hàng | s03-10, s03-11 | **làm tốt** | Câu Trực quan đủ ba vế: trừ mất, không giãn, co β. Hình s03-11 có tên đồ thị, số liệu, chuẩn 4/3 → 4/3 → 16/15 và ô "vì sao không giãn". Chưa hiện dần theo lượt bấm. |
| E4: nối tốc độ với Mạch 2; tên trục; tính ra vòng 21; K và τ | s03-10, s03-12 | **một phần** | Có thẻ "sai số nhân mỗi vòng" (0,4; 0,8; 0), có trục "sai số" và "vòng", nhãn "bốn trang", và β, ε ở dòng vòng 21. **Thiếu:** câu chung "β × hệ số lệch một vòng (s02-06, s02-11)"; phép tính ra 21; giải thích 129; cách phối hợp K và τ. Dòng "thực tế cỡ 50" lại bị bỏ. |
| E5: mã giả PAGERANK đủ bước; z ghi đè; ma trận đặc | s03-07 | **làm tốt** | Đủ 7 dòng. Dòng 4 "zᵢ ← β zᵢ + c, ghi đè z" khớp với 16n. Có dòng "Không lập ma trận của F: 8n²". Chưa đánh dấu chỗ khác LẶP-LŨY-THỪA, trong khi Mạch 5 có quy ước "Chữ đậm: chỗ khác". |
| E6: trang Cài đặt và trang Đánh giá | — | **chưa làm** | Lưu ý cài đặt chỉ có hai dòng cuối s03-07. Đánh giá vẫn rải ở s03-07, s03-09, s03-10, s03-12. |
| E7: gỡ sự trùng 1/5, 4/15 | s03-06, s03-09 | **một phần** | s03-09 đã có cột "chỉ bù" và tiêu đề "r*, β = 4/5". s03-06 chưa có chú thích sự trùng. |
| E8 s03-00: bỏ "rò" | s03-00 | **đã làm** | Phụ đề nay là danh sách từ khóa, không nêu vấn đề. |
| E8 s03-01: Trực quan lên đầu; chú 1_D; mũi tên bù không chồng cạnh gốc | s03-01 | **chưa làm** | Mũi tên đứt C→A vẫn chồng lên A→C, C→D vẫn chồng lên D→C, nên trông như cạnh hai chiều. |
| E8 s03-03: số trên mũ vòng 2, 3; lý do B = C = D | s03-03 | **một phần** | Có "B, C, D cùng công thức" và lời giải giới hạn (tốt). Mũ vòng 2, 3 vẫn không ghi 13/48, 17/64. |
| F: sắp lại trình tự, gộp s03-04 vào s03-05, thêm trang cài đặt | toàn mạch | **chưa làm** | Thứ tự 14 trang giữ nguyên. |

**Đánh giá chung:** các đề xuất *trong từng trang* (E1, E2, E3, E5) được làm kỹ và đúng tinh thần, tức cho sinh viên **thấy** lý do chứ không chỉ đọc kết quả. Các đề xuất *về cấu trúc* (E6, F) và hai trang đầu và cuối (s03-01, s03-12) gần như chưa động tới.

---

## C. Đối chiếu trình tự NT-DSFA-14

Phân vai các thuật toán:
- **Bù nút cụt** là cải tiến của phép lặp lũy thừa, đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Vòng này đã đủ.
- **PageRank** là thuật toán chính, phải đi đủ vòng.
- **Chọn τ theo ε** là cải tiến tiêu chí dừng, đi vòng rút gọn.

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán PageRank | "PageRank: phân phối r* = F(r*)" lồng giữa s03-06, không có khung Đầu vào/Đầu ra của bài toán. Khung Đầu vào/Đầu ra ở s03-07 là của thuật toán. | **L1** (còn) |
| Ví dụ | ba đồ thị hỏng ở s03-05 ✓ | — |
| Ứng dụng | không lặp lại; đã nêu ở s01-11 ✓ | — |
| Tính chất, có chứng minh | Định lý co (tồn tại, duy nhất) ở s03-10, s03-11 đứng **sau** mã giả s03-07, chạy tay s03-08 và kiểm chứng s03-09 | **L2** (còn) |
| Ý tưởng (bù) | s03-01: Định nghĩa đứng trước Trực quan; không có câu nêu vấn đề | **L3** (còn) |
| Ý tưởng (thuật toán PageRank) | "lặp F; mỗi vòng chỉ cần z, δ, c, không lập ma trận" không được nói thành một câu ý tưởng trước mã giả | **L3'** (mới tách ra) |
| Mã giả, hàm con có tên, có gọi lại | s03-02 ✓; s03-07 ✓ (đã sửa) | — |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s03-03 ✓ (8 bấm), s03-08 ✓ (6 bấm); δ = 0 nên nhánh bù chưa chạy | **L5** (nhẹ) |
| Cài đặt | không có trang riêng; hai lưu ý nằm cuối s03-07 | **L6** (còn) |
| Đánh giá: bất biến | "F giữ phân phối" ở s03-09; không có khởi tạo / duy trì / kết thúc như s02-08 | **L7** (còn) |
| Đánh giá: thời gian, bộ nhớ, tốt nhất / xấu nhất / trung bình | 4n+m và 16n ở s03-07; "tốt nhất" ở thẻ s03-10 (không lý do); xấu nhất 118/129 ở s03-12; trung bình hay thực tế: không có | **L8** (còn) |
| Cải tiến, vòng rút gọn | s03-12 có ý tưởng và số vòng; **thiếu mã giả** (đặt τ, K) và cách gọi PAGERANK | **L9** (còn) |
| Bài tập cuối mạch | s03-13 ✓ | — |
| Không dôi trang | s03-04 chỉ có một câu hỏi và một dòng "Bảo đảm" | **L10** (còn) |

Một ghi chú sư phạm cho L2: trình tự hiện tại (chạy thử, thấy cả ba đồ thị đều được sửa, rồi mới hỏi "vì sao luôn đúng") cũng tự nhiên. Nhưng nó lệch quy tắc của tác giả, và tách rời "PageRank là *gì*" (điểm cố định duy nhất) khỏi lúc định nghĩa bài toán. Cách sửa ít tốn nhất là **tách s03-10 làm hai**:
- phần phát biểu cộng chứng minh (s03-11) lên trước mã giả;
- hình log tốc độ ở lại sau, làm trang đánh giá.

Hình s03-11 chỉ dùng đồ thị đường và β = 4/5, không phụ thuộc mã giả, nên chuyển lên được.

---

## D. Vấn đề cụ thể theo trang

[còn] = đã nêu lần trước, chưa sửa. [mới] = lần trước chưa nêu.

- **lec03-s03-00** [mới, nhẹ]: phụ đề chỉ liệt kê từ khóa, không nói mạch sửa ba chỗ hỏng nào.
- **lec03-s03-01**
  - [còn] Không có câu mở vấn đề. Định nghĩa đứng trước Trực quan. 1_D chưa định nghĩa.
  - [còn] Mũi tên bù C→A, C→D chồng lên cạnh gốc A→C, D→C, nên trông như cạnh hai chiều; cạnh gốc biến mất. Mũi tên bù C→B và khuyên C→C thì rõ.
- **lec03-s03-03**
  - [còn] Mũ vòng 2, 3 không ghi số.
  - [còn] M̄e = −¼e không có dòng kiểm như s02-06.
  - [mới, nhẹ] Cột "vòng 1 … Δ = 1/8" là Δ₀ theo cách đánh số ở s03-08, s03-12. Hai trang đánh chỉ số khác nhau.
- **lec03-s03-04** [còn]: trang dôi. Tiêu đề "giới hạn" dễ đọc thành limit, trong khi trang trước dùng "Giới hạn" theo nghĩa limit.
- **lec03-s03-05**
  - [mới] Ở hàng "có một lần dịch chuyển", mũi tên đứt từ B (bước 2) tới B (bước 3) không có nhãn. Đồ thị đường không có khuyên, nên sinh viên dễ tưởng đó là một cạnh B→B. Cần chú "dịch chuyển, rơi đúng vào B".
  - [mới, nhẹ] "vẫn Δ = 2/3" khó hiểu: "vẫn" so với cái gì? Nên ghi "chỉ bù: Δ = 2/3 mãi".
- **lec03-s03-06**
  - [còn] Hai cột "bốn trang" không ghi tổng (7/20, 13/60), trong khi hai cột C cụt có ghi (1/5, 4/15).
  - [còn] Sự trùng (1/5, 4/15) với giới hạn của phép bù không được chú thích.
  - [mới] Không nói vì sao phần bù (2) nhân β.
- **lec03-s03-07**
  - [mới, nhẹ] PAGERANK chỉ khác LẶP-LŨY-THỪA ở dòng 3 nhưng không đánh dấu, khác quy ước "chữ đậm: chỗ khác" của Mạch 5.
  - [mới, nhẹ] Đầu vào ghi β ∈ (0,1), ngay dưới lại ghi "β = 1: MỘT-VÒNG-BÙ". Nên ghi "đặt β = 1, dòng 3–4 thành MỘT-VÒNG-BÙ".
- **lec03-s03-08**
  - [còn] Chưa chạy nhánh δ ≠ 0.
  - [mới] τ = 0,1 xuất hiện như con số tùy ý, chưa nối với s03-12. Theo hệ quả, τ = 0,1 tương ứng ε = 0,4, và ‖r² − r*‖₁ ≤ 4 · 2/25 = 0,32. Sai số thật là 0,023, chính là vòng tròn "r² chạy tay" ở s03-10. Đây là cầu nối có sẵn số mà chưa dùng.
- **lec03-s03-09**
  - [còn] Mệnh đề F(r) = βM̄r + (1−β)u không nối với ba phần màu ở s03-06.
  - [mới, nhẹ] Dòng Mệnh đề xuống dòng xấu: "(1 − β) ·" ở cuối dòng, "1." rơi xuống dòng riêng.
  - [mới, nhẹ] Ô "đường" đánh t = 0, 1, 2, hai ô kia đánh t = 1, 2, 3. Chú "gạch: trước" chỉ có ở ô đầu.
- **lec03-s03-10**
  - [còn] Thẻ "mọi trang cụt: 0" không có lý do.
  - [mới] Thẻ thiếu dòng tiêu đề cho công thức chung và nguồn của hệ số ½ (s02-06) và 1 (s02-11).
- **lec03-s03-11**
  - [mới] Hình năm hàng hiện cùng lúc. Nên hiện dần theo lượt bấm, khớp với thứ tự lập luận "trừ mất → không giãn → co".
  - [còn] Ý "Có nghiệm" bị nén.
- **lec03-s03-12**
  - [còn] Không có nguồn cho 21 và 129. Không có mã giả cho phần cải tiến.
  - [mới] Câu Kết luận "cận cần 118 vòng; theo τ … không quá 129 vòng" khiến τ trông *tệ hơn* K. Thực ra hai cơ chế dùng chung: PAGERANK nhận cả τ lẫn K = 118, dừng ở điều kiện đến trước, và cả hai đều bảo đảm sai số ≤ ε. Lợi ích của τ là dừng sớm, ví dụ bốn trang dừng ở vòng 21 thay vì 86.
  - [mới] Không có hình. Đây là trang duy nhất của mạch (trừ s03-02, s03-07) không có hình, dù có sẵn số liệu từ s03-08.
- **lec03-s03-13**: tốt. Hình có N = 4 và chú "X: nút cụt"; gợi ý đủ.

---

## E. Đề xuất, theo thứ tự ưu tiên

### E1. s03-12: cho sinh viên tự ra được 21, 129 và hiểu K với τ (ưu tiên cao nhất)

**Hình mới**, đặt bên phải, dùng lại ví dụ s03-08:
- Một thước ngang "khoảng cách", bắt đầu tại r².
- Các đoạn nối tiếp nhau, dài dần ngắn lại: Δ₂, Δ₃, Δ₄, …, chú "mỗi bước ≤ β × bước trước".
- Ngoặc dưới cả dãy ghi "≤ (β + β² + …)Δ₁ = 4 · 2/25 = 0,32".
- Một vạch đậm ngắn "thật: ‖r² − r*‖₁ ≈ 0,023 (vòng tròn ở s03-10)".
- Chú thích: "τ = 0,1 ở s03-08 ứng với ε = 0,4: bảo đảm, nhưng lỏng".

**Thay dòng "Bốn trang … dừng vòng 21"** bằng hai lượt bấm:
1. "β = 4/5, ε = 10⁻⁸: τ = ε/4 = 2,5 · 10⁻⁹. Bốn trang: Δ_t = (1/5) · 0,4ᵗ (s03-08: 1/5 → 2/25)."
2. "Δ₁₉ ≈ 5,5 · 10⁻⁹ > τ, Δ₂₀ ≈ 2,2 · 10⁻⁹ ≤ τ ⇒ trả (r²¹, 21); cận định lý: 86."

**Mã giả rút gọn cho phần cải tiến** (ba dòng):
```
CHỌN-DỪNG(β, ε)
1 τ ← (1 − β) ε / β
2 K ← ⌈ln(ε/2) / ln β⌉      ▷ cận định lý co
3 trả (τ, K)                 ▷ rồi gọi PAGERANK(G, β, τ, K)
```
Kèm dòng chi phí: "thêm O(1); số vòng ≤ K; mỗi vòng 4n+m".

**Viết lại Kết luận:** "β = 0,85, ε = 10⁻⁸: K = 118 bảo đảm sai số ≤ ε trên mọi đồ thị. Dừng theo τ cũng bảo đảm ≤ ε; nếu chỉ dựa vào τ thì chậm nhất 129 vòng, vì Δ_t ≤ 2β^{t+1}, nhưng thường dừng sớm hơn nhiều (bốn trang: 21 thay vì 86). Dừng ở điều kiện nào đến trước cũng được."

### E2. s03-01: mở vấn đề và sửa hình bù

- **Dòng đầu trang** (bấm 0): "Mạch 2: C cụt làm tổng tụt 1 → 3/4 → 13/24 → 19/48. **Trực quan.** Người lướt ở nút cụt chọn đều một trang để đi tiếp." Đưa Định nghĩa xuống sau.
- Thêm chú: "1_D: bằng 1 ở nút cụt, 0 ở trang khác".
- **Hình "phép bù":** giữ nguyên bốn cạnh gốc vào C và ra từ các trang khác, nét liền xám. Vẽ bốn mũi tên bù thành **cung cong màu xanh đi vòng phía ngoài** đồ thị, từ C tới A, B, D và khuyên C→C. Mỗi cung ghi "1/16". Như vậy không cung nào trùng với cạnh A→C hay D→C.

### E3. s03-03: lý do của M̄e = −¼e

Thêm ở lượt bấm 8 một dòng giống s02-06: "Hàng A của M̄e: ½e_B + ¼e_C = ¾e_B, mà e_A = −3e_B". Ghi "13/48", "17/64" trên mũ của cột vòng 2, 3. Chuyển dòng "Bảo đảm: mọi cột của M̄ tổng 1" từ s03-04 về đây (bấm 9); dòng này khớp với hình "cột tổng luôn chạm 1".

### E4. s03-08: chạy nhánh δ ≠ 0 bằng một lượt bấm, đồng thời gỡ sự trùng ở s03-06

Thêm bấm 7, một dòng dưới bảng: "C cụt, t = 0: δ = 1/4, c = (1/5 + 1/5)/4 = 1/10; r¹ = (1/5, 4/15, 4/15, 4/15) (cột phải s03-06); Δ₀ = 1/10 ≤ τ: trả (r¹, 1), cách r* = (15, 19, 19, 19)/72 đúng 1/60, nhỏ hơn ε = 0,4."

Dòng này đi qua mọi dòng của MỘT-VÒNG-DỊCH-CHUYỂN và cho thấy (1/5, 4/15) chỉ là r¹, không phải r*. Nhờ đó sinh viên tự gỡ được sự trùng ở s03-06. Ở s03-06 chỉ cần thêm tổng 7/20, 13/60 trên hai cột bốn trang.

### E5. s03-10: thẻ tốc độ có công thức chung và lý do

Thẻ "sai số nhân mỗi vòng":
- Tiêu đề: "= β × hệ số lệch của một vòng chia điểm".
- Bốn trang: lệch × (−½) (s02-06) ⇒ 4/5 · ½ = 0,4.
- Đồ thị đường: lệch × (−1) (s02-11) ⇒ 0,8 = β, trường hợp xấu nhất.
- C cụt chỉ bù (β = 1): × ¼, đúng "Δ ÷ 4" ở s03-03.
- Mọi trang cụt: M̄ = u·1ᵀ ⇒ M̄r = u với mọi r ⇒ F(r) = u ⇒ r⁰ = u = r*, dừng sau 1 vòng.

### E6. s03-11: hiện dần và gỡ chỗ nén

- Đặt các lượt bấm: (1) x, y → (2) phần chung, "trừ nhau: mất" → (3) x − y, 4/3 → (4) chia điểm, 4/3, "không giãn" → (5) × β, 16/15 → (6) ô "vì sao không giãn".
- Sửa ý "Có nghiệm": "nếu (I − βM̄)v = 0 thì v = βM̄v, nên ‖v‖₁ ≤ β‖v‖₁ ⇒ v = 0".

### E7. Cài đặt và Đánh giá (dùng trang gộp được từ s03-04, xem F)

**Trang Cài đặt: PageRank** (bảng, không có mã):

| Điểm | Lưu ý |
|---|---|
| không lập ma trận của F | ma trận đặc 8n² byte; dùng δ và c, chỉ thêm 2n phép (chuyển từ s03-07) |
| danh sách nút cụt phải đủ | C cụt mà thiếu C: c = 1/20 thay vì 1/10, tổng F(u) = 9/10 (nối với s04-07) |
| δ tính từ r cũ | trước khi có điểm mới |
| ghi βz + c đè lên z | giữ 16n byte |
| kiểm tổng mỗi vòng | Σ = 1; lệch nghĩa là thiếu nút cụt hoặc sai số làm tròn |

(Tôi đã kiểm: C cụt, β = 4/5, thiếu δ thì F(u) = 4/5 · 3/4 + 1/5 = 4/5 · 3/4 + 4 · 1/20 = 0,6 + 0,2 = 0,8 theo phần liên kết và dịch chuyển, cộng phần bù bị mất 4/5 · 1/4 = 0,2. Vậy tổng thiếu là 0,8, không phải 0,9. Dòng thứ hai của bảng nên ghi **"tổng F(u) = 4/5"**, khớp với đề xuất vòng trước.)

**Trang Đánh giá: PageRank** (thay s03-10, giữ hình log và thẻ E5), thêm bảng gọn:
- *Bất biến:* rᵗ luôn là phân phối. Khởi tạo: u là phân phối. Duy trì: Mệnh đề "F giữ phân phối". Kết thúc: trả phân phối. Kèm ‖rᵗ − r*‖₁ ≤ 2βᵗ.
- *Một vòng:* 4n+m phép toán, 16n byte.
- *Tốt nhất:* 1 vòng (mọi trang cụt, có lý do như E5).
- *Xấu nhất:* K = 86 (β = 4/5) hoặc 118 (β = 0,85); đồ thị đường đạt đúng β.
- *Thực tế:* bốn trang 21 vòng; web cỡ 50 vòng (s01-13).
- *Đánh đổi β:* β nhỏ hội tụ nhanh nhưng r* bị kéo về phân phối đều; β lớn giữ cấu trúc liên kết nhưng chậm, và bẫy giữ nhiều hơn (bẫy C: β = 1 giữ toàn bộ, β = 4/5 giữ 95/148 ≈ 64%). Thực tế chọn 0,85.

### E8. Các sửa nhỏ
- s03-05: ghi nhãn "dịch chuyển" cho mũi tên B → B; đổi "vẫn Δ = 2/3" thành "chỉ bù: Δ = 2/3 mãi". Nếu gộp s03-04 vào, thêm lượt bấm: câu hỏi → lời giải → hình.
- s03-06: thêm khung "**Bài toán.** Đầu vào: G, β ∈ (0,1). Đầu ra: phân phối r* = F(r*)". Chuyển Mệnh đề dạng ma trận từ s03-09 về đây, tô màu: βM̄r = (1) + (2), (1−β)u = (3).
- s03-07: đánh dấu dòng 3 là chỗ khác LẶP-LŨY-THỪA. Thêm một câu ý tưởng ở đầu trang: "Lặp F như Mạch 2; mỗi vòng chỉ cần z = M₀r, δ và hằng c".
- s03-09: sửa chỗ xuống dòng của Mệnh đề (hoặc chuyển Mệnh đề đi như trên); đánh t thống nhất ở ba ô.

---

## F. Trình tự đề xuất và ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 13 + 13 + 14 + 12 + 12 + 8 = **72 trang**, đã chạm trần. Đề xuất dưới đây **giữ đúng 14 trang**. Trang thêm duy nhất (Cài đặt) được bù bằng việc **gộp s03-04 vào s03-05**.

| Mới | Nội dung | Nguồn | Vai trò |
|---|---|---|---|
| 1 | Tiêu đề | s03-00 | — |
| 2 | Vấn đề C cụt → Trực quan → Định nghĩa bù, hình sửa (E2) | s03-01 | bài toán, ví dụ, ý tưởng (bù) |
| 3 | Mã giả bù, 4n+m | s03-02 | mã giả, chi phí (bù) |
| 4 | Chạy tay bù, lý do −¼, "Bảo đảm" (E3) | s03-03 + dòng "Bảo đảm" của s03-04 | ví dụ, tính chất (bù) |
| 5 | **Gộp:** câu hỏi bẫy C (bấm 0) → lời giải → β / 1−β, ba cột hình | s03-04 + s03-05 | hạn chế của bù; mô hình dịch chuyển |
| 6 | F ba phần, khung Bài toán, dạng ma trận (E8) | s03-06 + Mệnh đề của s03-09 | bài toán PageRank |
| 7 | **Định lý co** (phát biểu) + ý tưởng chứng minh, hình hiện dần (E6) | phát biểu của s03-10 + s03-11 | tính chất có chứng minh, **trước** mã giả |
| 8 | Ý tưởng một dòng + mã giả PAGERANK | s03-07 | ý tưởng, mã giả |
| 9 | Chạy tay, thêm dòng C cụt (E4) | s03-08 | ví dụ chạy tay |
| 10 | Ba đồ thị hỏng đã sửa + bảng r* | s03-09 | kiểm chứng |
| 11 | **Cài đặt: PageRank** (E7) | trang gộp được ở dòng 5 | cài đặt |
| 12 | **Đánh giá:** hình log, thẻ tốc độ (E5), bất biến, tốt nhất / xấu nhất / thực tế, đánh đổi β | s03-10 (hình log) + vế "Tốc độ" của s03-11 | đánh giá |
| 13 | Ngưỡng dừng: hệ quả, hình thước, 21 / 129, mã giả CHỌN-DỪNG (E1) | s03-12 | cải tiến (vòng rút gọn) |
| 14 | Bài tập 03.2 | s03-13 | bài tập |

**Phương án tối thiểu**, nếu không muốn dời trang: giữ thứ tự hiện tại, chỉ làm E1–E5. Khi đó vẫn còn lệch L2 (định lý sau mã giả), L6–L8 (không có cài đặt, đánh giá rải rác) và L10 (trang dôi s03-04).

---

## G. Chấm điểm

Mục Kể lại đã đầy hơn rõ rệt so với lần trước: mã giả, trực giác co và hình s03-11 nay kể lại được trọn vẹn. Nhưng vẫn còn ô "không rút ra được" ở s03-12 (21, 129, K với τ) và s03-10 (mọi trang cụt), cùng các ô "một phần" ở s03-01, s03-03, s03-06. Vì vậy ba tiêu chí có điều kiện vẫn dưới 9.

Các tiêu chí khác tăng nhờ:
- s03-05 khớp nhãn với hình;
- s03-08 sạch, đúng số;
- s03-11 có số và ba hàng lập luận;
- mã giả PAGERANK đủ bước.

Điểm "Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" tăng ít hơn: trình tự chưa sửa, không có trang cài đặt và đánh giá, phần cải tiến chưa có mã giả.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |

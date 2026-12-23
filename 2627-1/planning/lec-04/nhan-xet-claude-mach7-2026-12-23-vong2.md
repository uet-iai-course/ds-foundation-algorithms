# Nhận xét của Claude CLI (thay Codex): mạch 7 "Tổng kết", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 8 trang (lec04-s07-00, lec04-s07-01, lec04-s07-02, lec04-s07-03, lec04-s07-04, lec04-s07-05, lec04-s07-06, lec04-s07-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec04-s07-00, lec04-s07-01, lec04-s07-02, lec04-s07-03, lec04-s07-04, lec04-s07-05, lec04-s07-06, lec04-s07-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: mạch 7 "Tổng kết", Bài 04

Tôi đã đọc 8 ảnh trang (lec04-s07-00 đến lec04-s07-07), `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Một số số liệu mới xuất hiện ở mạch này, tôi tính tay lại trên đồ thị bảy trang. Kết quả: T = {B, D, Y} cho s_A = s_C = 1/15 là đúng. Với T = {B}, ρ_Y = 8/63 ≈ 0,127 lớn hơn ρ_C = 4/35 ≈ 0,114, và s_Y ≈ 0,59, s_C ≈ −0,22. Các con số 86(4n+ℓ) ≈ 1,2·10¹² và K(9n+2ℓ) ≈ 2,5·10¹² cũng đúng.

**Tóm tắt:**
- **Đã sửa tốt:**
  - Bản đồ chương đã lên đầu mạch.
  - Ô HITS và ô Ghép trên bản đồ đã kể được từng bước.
  - Bảng có thêm hai cột "Vì sao" và "Bỏ giả thiết thì".
  - Câu sai "luôn có trang s ≤ 0" đã bỏ.
  - Bài tập hiện lời giải theo lượt bấm.
- **Chưa sửa:**
  - Chưa có trang "một công thức, đổi nơi dịch chuyển". Vì vậy các số hạng của công thức y vẫn không có nhãn, và sinh viên chưa thấy vì sao Y giảm từ 0,310 xuống 0,146.
  - Giả thiết "cách ly gần đúng" đã biến mất khỏi cả mạch. Đây là chỗ hỏng nặng nhất: lời giải "đưa C vào T: không" ở lec04-s07-05 không còn căn cứ nào trên trang.
  - Hai trang bảng vẫn ngắt dòng xấu.
  - Tài liệu tham khảo vẫn đứng sau bài tập.
- **Mới phát sinh:** mạch có thêm 1 trang, nên phần giảng đúng bằng **72/72 trang**. Từ nay mọi đề xuất thêm trang đều phải gộp trang khác.

---

## Kể lại như sinh viên

*Tôi chỉ dựa vào mặt 8 trang lec04-s07-00 … lec04-s07-07.*

### 1. Ý đồ của phần này

Bài 04 đi ra từ PageRank chung, nơi người lướt dịch chuyển đều tới mọi trang. Từ đó bài trả lời câu hỏi "liên kết còn cho những điểm xếp hạng nào?" bằng ba bài toán:
- sở thích mỗi người một khác thì dịch chuyển về tập chủ đề S;
- cụm trang thổi điểm thì dịch chuyển về tập trang đã kiểm T, rồi so với PageRank chung;
- trang dẫn đường khác trang có nội dung thì tách mỗi trang thành hai điểm (lec04-s07-01).

Phần tổng kết đi theo thứ tự: bản đồ → kết quả kèm giả thiết và hậu quả khi bỏ giả thiết (lec04-s07-02, -03) → tính đúng và chi phí (lec04-s07-04) → luyện chọn phương pháp (lec04-s07-05, -06).

Tôi kể lại được ý này. Câu "vì sao giả thiết không được bỏ" giờ đã đọc được từ cột "Bỏ giả thiết thì". Còn chỗ vì sao PageRank chung *không đủ* cho từng bài toán thì chỉ có nhãn ba chữ trên mũi tên ("sở thích khác nhau", "cụm thổi điểm"). Tôi chấp nhận được, vì mạch 1 đã dạy phần này.

### 2. Từng phương pháp

**PageRank theo chủ đề**
- **Ý tưởng:** như PageRank, nhưng người lướt nhảy về S thay vì nhảy đều (lec04-s07-01).
- **Từng bước:** **không rút ra được từ trang chiếu (lec04-s07-01, lec04-s07-02).**
  - Một vòng gồm chia điểm theo liên kết, bù nút cụt chia đều, rồi cộng phần dịch chuyển (1−β)/|S| cho trang thuộc S. Không trang nào nói điều này.
  - lec04-s07-02 viết "F_v co hệ số β", nhưng F_v không được viết ra ở trang nào trong mạch.
  - Từ "quên chia |S|: tổng 2", tôi chỉ đoán được rằng mỗi trang S nhận 1/|S| phần dịch chuyển.
- **Vì sao giải được bài toán:** chỉ đoán được rằng trang S được thêm điểm. Việc trang S trỏ tới cũng lên điểm thì **không rút ra được**.
- **Khác PageRank chung:** "dịch chuyển đều" đổi thành "dịch chuyển về S". Đọc được.

**Ghép véc-tơ (TRẢ-LỜI-TRUY-VẤN)**
- **Ý tưởng và từng bước:** tính trước k véc-tơ chủ đề. Khi có truy vấn, cộng chúng theo trọng số w rồi xếp hạng (lec04-s07-01). Kể được.
- **w lấy từ đâu:** chỉ đoán từ "thể thao và xe → w = (½, ½)" ở lec04-s07-05.
- **Vì sao ghép đúng:** "r*_v tuyến tính theo v" (lec04-s07-02). Đọc được.
- **Vì sao cần bù chia đều:** "bù theo v: 18/47 ≠ 3/10". Đây là điểm của trang nào, trên đồ thị nào, với β bao nhiêu: **không rút ra được (lec04-s07-02).**
- **Khác phương pháp trước:** không lặp khi trả lời, chỉ tốn c(2k−1) phép toán (lec04-s07-04). Đọc được.

**TrustRank**
- **Ý tưởng và từng bước:** PageRank theo chủ đề với v = v_T, tức dịch chuyển về các trang đã kiểm (lec04-s07-01, lec04-s07-04). Kể được.
- **Vì sao cụm không nâng được điểm:** trang ghi "dịch chuyển không vào cụm", và công thức y_ρ không còn m (lec04-s07-03). Có hai chỗ **không rút ra được (lec04-s07-02, -03):**
  - Hai số hạng bị mất trong công thức y chính là hai phần dịch chuyển, vì các số hạng không có nhãn.
  - Vì sao Y giảm từ 0,310 xuống 0,146, khi mà phần "từ ngoài" lại tăng (x_ρ > x).
- **Khi nào không được đưa trang vào T:** lec04-s07-05 trả lời "đưa C vào T: không". Nhưng giả thiết duy nhất trên trang là "T ngoài cụm", mà C không thuộc cụm. Vì sao C bị loại thì **không rút ra được (lec04-s07-01, -03, -05).**

**Khối lượng rác**
- **Ý tưởng:** s = 1 − ρ/r*. Bản đồ có mũi tên "gọi" sang TrustRank và "gọi" lên PageRank chung (lec04-s07-01).
- **Từng bước:** chạy PageRank chung, chạy TrustRank, so từng trang. Kể được.
- **Nghĩa của s:** "phần PageRank không đến từ T". Tôi chỉ đoán được từ đẳng thức r*s = r* − ρ (lec04-s07-03).
- **Vì sao tốt hơn TrustRank đơn thuần:** lec04-s07-05 cho s_Y = 0,53 và s_A = −0,40. Nhưng trang không cho thấy ρ_Y ≈ ρ_A, nên lý do TrustRank một mình không tách được Y với A thì **không rút ra được (lec04-s07-05).**
- **Ngưỡng:** "s > 0 chưa chắc là rác … chỉ nghi khi s gần 1" (lec04-s07-03). Đọc được. Tuy vậy ví dụ đi kèm đặt **Y (trang rác) vào T**, ngay dưới dòng giả thiết "T ngoài cụm", nên tôi bối rối.

**HITS**
- **Ý tưởng:** mỗi trang có hai điểm, tính lẫn nhau (lec04-s07-01).
- **Từng bước:** a nhận tổng h của các trang trỏ vào, h nhận tổng a của các trang mình trỏ tới, rồi chia cho max, không có dịch chuyển (lec04-s07-01). **Kể được.** Đây là tiến bộ rõ nhất so với bản trước.
- **Vì sao giải được bài toán:** trang tổng hợp là trang có h cao (lec04-s07-05). Đọc được.
- **Khác các phương pháp trước:** hai điểm, không dịch chuyển (câu chân trang lec04-s07-01). Đọc được.
- **Vì sao hội tụ:** "hai lượt là nhân LL^T" thì đọc được. Còn LL^T đếm gì, và hội tụ nhanh hay chậm (λ₂/λ₁) thì **không rút ra được (lec04-s07-03, -04).**

### 3. Từng công thức chính

- **‖r^{t+1} − r*_v‖₁ ≤ β/(1−β)·Δ_t** (lec04-s07-02).
  - Vế trái là khoảng cách tới đáp số.
  - Δ_t là gì thì **không rút ra được (lec04-s07-02)**: cả mạch không định nghĩa Δ_t.
  - Hệ số β/(1−β) bằng 4 khi β = 4/5, và hệ quả "đo được thay đổi thì biết sai số ≤ 4Δ_t": **không rút ra được.**
- **r*_{Σw_q v_q} = Σ w_q r*_{v_q}** (lec04-s07-02): PageRank của phân phối trộn bằng trộn các véc-tơ chủ đề. Đọc được.
- **y = x/(1−β²) + β/(1+β)·m/n + 1/(n(1+β))** (lec04-s07-02).
  - Câu "vòng Y→P→Y giữ β²" giải thích được mẫu 1−β² nếu tôi nhớ chuỗi hình học.
  - x là gì (điểm từ ngoài vào Y), số hạng hai là dịch chuyển vào trang hỗ trợ và tăng theo m, số hạng ba là dịch chuyển vào đích: **không rút ra được (lec04-s07-02).**
  - "P cụt: hệ số ≈ 1": hệ số nào, và vì sao ≈ 1, thì **không rút ra được**. Kết quả này cũng chưa có ở mạch nào trước.
- **y_ρ = x_ρ/(1−β²)** (lec04-s07-03): x_ρ chưa được định nghĩa. Chỉ hiểu được nếu biết hai số hạng bị bỏ là phần dịch chuyển (xem trên).
- **s_i = 1 − ρ_i/r*_i, Σ r*_i s_i = 0, s_i ≤ 1** (lec04-s07-01, -03).
  - Đọc được. Lý do được ghi rõ là r*_i s_i = r*_i − ρ_i.
  - Ô "Bỏ giả thiết thì: luôn đúng, kể cả khác β" nói về β, trong khi giả thiết ghi ở dòng này là "r*, ρ là phân phối". Bỏ giả thiết nào thì **không rút ra được.**
- **h^t → N(ψ₁), ψ₁ của LL^T** (lec04-s07-03): N là "chia cho max" (bản đồ). "λ₁ kép: tùy h⁰" đọc được. Nghĩa của LL^T: **không rút ra được.**
- **Chi phí** (lec04-s07-04):
  - 5n+ℓ, 8n+2ℓ, c(2k−1) so sánh được với nhau.
  - Trong 2β⁸⁶ ≤ ε, số 2 ở đâu ra: **không rút ra được.**
  - Ở lec04-s07-06, đáp án 86(4n+ℓ) dùng chi phí một vòng PageRank chung 4n+ℓ. Con số này **không có ở trang nào của mạch**, vì bảng chỉ ghi 5n+ℓ. Tách K(9n+2ℓ) thành PageRank, TrustRank và so sánh cũng không có trên trang.

**Nhận xét chung:** tôi kể lại được ý đồ, kể được từng bước của HITS, Ghép, TrustRank và Khối lượng rác. Tôi chưa kể được một vòng PageRank theo chủ đề, và chưa thấy *bằng hình* vì sao TrustRank vô hiệu hóa cụm. Các công thức vẫn không có nhãn thành phần.

---

## Đối chiếu với nhận xét trước

| Đề xuất / vấn đề trước | Trạng thái | Đánh giá |
|---|---|---|
| **L1 + Đề xuất 1:** bản đồ lên đầu | ✅ Đã làm (lec04-s07-01) | Tốt. Bản đồ hiện dần (4 lớp ảnh, câu kết ở bấm 4). Có mũi tên "gọi" và "tính trước k lần" cho thấy hàm nào gọi hàm nào. |
| Đề xuất 1: dòng "mỗi vòng" trong ô thuật toán | ⚠️ Một phần | HITS, Ghép, Khối lượng rác làm tốt. **PageRank theo chủ đề vẫn chỉ ghi "dịch chuyển về S"**: thiếu "chia theo liên kết · bù chia đều · mỗi trang S nhận (1−β)/\|S\|". |
| Đề xuất 1: hàng "đầu ra" trên bản đồ | ❌ Chưa làm | Bù lại phần nào nhờ câu chân trang "cột ba tách mỗi trang thành hai điểm". |
| Đề xuất 1: nhãn "bỏ thì" | ✅ Làm theo cách khác | Chuyển thành cột "Bỏ giả thiết thì" ở lec04-s07-02, -03. Cách này hợp lý. |
| Đề xuất 1: tách giả thiết TrustRank thành "T không chứa trang cụm" và "T ít trỏ vào cụm" | ❌ **Làm ngược** | Chỉ giữ "T ngoài cụm". Câu "cách ly gần đúng" biến khỏi toàn mạch, nên lời giải ở lec04-s07-05 mất căn cứ (xem N1). |
| **Đề xuất 2:** trang "Một công thức, đổi nơi dịch chuyển" (thanh xếp chồng của Y, 0,310 → 0,146) | ❌ Chưa làm | Đây là lý do chính khiến mục 3 vẫn có nhiều chỗ "không rút ra được". |
| **Đề xuất 3:** bảng tổng kết có câu trực quan, sửa "s ≤ 0" | ⚠️ Một phần | Cột "Vì sao" sửa được L3. Câu "s ≤ 0" đã thay bằng "s > 0 chưa chắc là rác … gần 1" (tốt). **Nhưng hai bảng không gộp mà tách thành 2 trang**, và câu lời cho cận sai số ("≤ 4Δ_t") chưa có. |
| Đề xuất 3 / L2: số vòng tốt nhất, xấu nhất, thường gặp; bất biến | ⚠️ Một phần | Đã có cột "Bất biến" và "Số vòng". Còn thiếu cách giữ bất biến, số vòng thường gặp của PageRank theo chủ đề (20–23), số vòng xấu nhất của HITS, và bộ nhớ của TrustRank. |
| Sai lệch: TRẢ-LỜI-TRUY-VẤN tính "mỗi vòng" | ✅ Đã sửa | Đã đổi thành "mỗi truy vấn". Vẫn thiếu O(c log c), chi phí tính trước kK(5n+ℓ) và 8kn byte. |
| **Đề xuất 4:** bài tập có bẫy giả thiết | ⚠️ Một phần | Đổi "Danh sách" thành "Tình huống" (✅); đổi "thể thao" thành "thể thao và xe", hai chủ đề (✅); thêm một dòng bẫy "đưa C vào T" (✅). Nhưng tình huống vẫn chỉ là nhãn 2–4 chữ, câu hỏi chưa đòi nêu giả thiết, chưa có bẫy "bù theo v", chưa có bản đồ thu nhỏ. |
| **Đề xuất 5:** tự kiểm tra rõ đề, có đáp án | ⚠️ Một phần | Có đáp án theo lượt bấm (✅), câu 1 rõ (✅). Câu 2 không ghi đồ thị nào và không có số. Câu 3 không ghi n, ℓ, và dùng 4n+ℓ chưa có trên trang. Không có dòng "căn cứ: trang …". |
| **Đề xuất 6 / L5:** tài liệu ghi đủ tên, chuyển lên trước bài tập | ⚠️ Một phần | Tên đủ cho 4/5 mục; **"Pixie." vẫn cụt**. Trang vẫn đứng cuối (lec04-s07-07), L5 chưa sửa. |
| L6: tiêu đề trùng lec04-s01-05 | ✅ Chấp nhận được | Tiêu đề mới "ba câu trả lời cho vấn đề trung tâm" là chủ ý gọi lại câu hỏi mở bài. |
| Ngắt dòng xấu trong ô bảng | ❌ **Nặng hơn** | Xem mục "Vấn đề trình bày". |
| Ngân sách trang | ⚠️ | Đề xuất trước giữ 7 trang. Bản sửa có 8 trang, tổng phần giảng 12+11+9+12+8+12+8 = **72 = trần**. |

---

## Kiểm trình tự (NT-DSFA-14)

Mạch tổng kết không phải mạch thuật toán. Tôi kiểm xem mạch có đi lại đúng trục bài toán → ý tưởng → thuật toán → tính chất → đánh giá → bài tập hay không.

| # | Chỗ lệch | Trang |
|---|---|---|
| T1 | **Bài tập không nằm cuối mạch:** tài liệu tham khảo đứng sau hai trang bài tập (chưa sửa từ L5). | lec04-s07-07 |
| T2 | **Thiếu tầng "ý tưởng":** bản đồ đi thẳng từ bài toán tới thuật toán. Ý tưởng chung ("một công thức F_v, chỉ đổi số hạng dịch chuyển") chỉ có một câu chân trang. Bảng lại dùng F_v mà không viết F_v ra. | lec04-s07-01, -02 |
| T3 | **Đánh giá chưa đủ:** bất biến chưa có cách giữ; thiếu số vòng thường gặp (PageRank theo chủ đề) và xấu nhất (HITS: không có cận, tùy λ₂/λ₁); "cộng n" của TrustRank (một lần, lập v_T) đặt nhầm vào cột mỗi vòng; thiếu bộ nhớ TrustRank; bộ nhớ không ghi đơn vị byte. | lec04-s07-04 |
| T4 | **Tổng kết đưa kết quả chưa dạy:** "P cụt: hệ số ≈ 1" (mạch 4 không có) và ví dụ T = {B, D, Y}, s = 1/15 (không có ở mạch 5). Tổng kết nên nhắc lại điều đã học, không mở kết quả mới mà không có chỗ giải thích. | lec04-s07-02, -03 |
| T5 | **Bảng không bám màu cột của bản đồ:** thứ tự dòng thì đúng theo cột (chủ đề → rác → HITS), nhưng không có dấu hiệu trực quan nào nối dòng bảng với cột bản đồ. | lec04-s07-02, -03, -04 |
| T6 | **Bài tập chưa đòi nêu giả thiết**, dù lec04-s07-00 hứa "nêu giả thiết không được bỏ". Chỉ dòng 3 của lec04-s07-05 chạm tới giả thiết, và giả thiết đó lại không có trên trang. | lec04-s07-00, -05 |
| ✓ | Không nhắc lại ứng dụng (đúng quy ước mạch 1). Không có đoạn mã. Lời giải bài tập hiện theo lượt bấm. Dòng mục lục lec04-s07-00 khớp các trang. | toàn mạch |

---

## Sai lệch nội dung

**N1. Mất giả thiết cách ly gần đúng (nặng nhất).**
- lec04-s04-04 và lec04-s05-06 dạy rằng TrustRank cần *trang tốt ít trỏ vào cụm*, và T = {C} vi phạm điều này.
- Bản sửa chỉ ghi "T ngoài cụm" ở lec04-s07-01 và lec04-s07-03. Nhưng C **không** thuộc cụm: với T = {C}, công thức y_ρ = x_ρ/(1−β²) vẫn đúng, chỉ có x_ρ trở nên lớn.
- Hệ quả: lời giải "đưa C vào T: không: ρ_Y = 0,284" ở lec04-s07-05 không dựa được vào giả thiết nào trên trang.
- Sinh viên sẽ rút ra kết luận sai: "C ngoài cụm thì đưa vào T được".

**N2. Ví dụ "s > 0 chưa chắc là rác" ở lec04-s07-03 tự mâu thuẫn.**
- Ví dụ dùng T = {B, D, Y}, tức đặt trang đích rác Y vào tập tin cậy, ngay dưới dòng giả thiết "T ngoài cụm".
- Con số 1/15 đúng (tôi đã tính lại), nhưng sinh viên chưa thấy nó ở mạch nào, và sẽ hỏi vì sao lại tin Y.
- Có ví dụ sạch hơn, xem Đề xuất B.

**N3. Ô "Bỏ giả thiết thì" của dòng Σr*s = 0 lệch với ô "Giả thiết"** (lec04-s07-03).
- Giả thiết ghi "r*, ρ là phân phối", còn ô bỏ giả thiết nói "kể cả khác β".
- Chỗ "cùng β" thật sự quan trọng là ở định nghĩa s: T = V phải cho s = 0 (lec04-s05-03). Giả thiết này lại không được ghi.

**N4. "P cụt: hệ số ≈ 1"** (lec04-s07-02).
- Kết quả này đúng: khi P cụt, điểm của P chia đều cho n trang, nên x chỉ được nhân 1/(1−β²/n), bằng khoảng 1,10 khi n = 7 và gần 1 khi n lớn.
- Nhưng chưa mạch nào dạy, và "hệ số" không nói là hệ số của x.

**N5. Câu 3 ở lec04-s07-06 dùng 4n+ℓ** (một vòng PageRank chung). Con số này không có trên trang nào của mạch, vì lec04-s07-04 chỉ ghi 5n+ℓ.

---

## Vấn đề trình bày

- **Ngắt dòng ở hai trang bảng (lec04-s07-02, -03):**
  - "0 < β <" / "1";
  - "quên chia |S|: tổng" / "2";
  - "18/47 ≠" / "3/10";
  - công thức y rơi số hạng 1/(n(1+β)) xuống dòng riêng;
  - "giữ" / "β²";
  - "Y: 0,310 →" / "0,146".

  Trong khi đó phía trên mỗi trang trống khoảng 200 px và phía dưới khoảng 180 px. Cột "Kết quả" rộng mà công thức vẫn tràn, vì phân số trong dòng chữ bị thu nhỏ.
- **Hai trang bảng và trang chi phí hiện cả bảng một lúc**, không có lượt bấm. Mỗi trang 3 dòng công thức dày đặc, không có câu dẫn ("mỗi kết quả đứng nhờ giả thiết nào?").
- **lec04-s07-05 và lec04-s07-06 trống khoảng 40% diện tích** (nửa phải lec04-s07-06, phần dưới lec04-s07-05). Chỗ trống này đủ cho một hình.
- **Tình huống ở lec04-s07-05 là nhãn, không phải tình huống.** "trang nghi rác" không nói cần đầu ra gì (danh sách rà soát? ngưỡng?). Câu hỏi "chọn phương pháp và đầu ra" không hợp với dòng 3, vốn là câu hỏi có/không về T.

---

## Đề xuất

### Ngân sách trang (NT-DSFA-16)

Phần giảng hiện có **72/72 trang**. Mọi đề xuất dưới đây **giữ nguyên 8 trang**:

| Vị trí | Nội dung | Nguồn |
|---|---|---|
| lec04-s07-00 | Mở mạch; mục lục thêm "một công thức" | giữ, sửa một dòng |
| lec04-s07-01 | Bản đồ (Đề xuất A) | giữ, sửa |
| lec04-s07-02 | **Mới:** "Một công thức, chỉ đổi nơi dịch chuyển" (Đề xuất C) | thay chỗ của lec04-s07-02 cũ |
| lec04-s07-03 | **Bảng tổng kết gộp, 6 dòng** (Đề xuất B) | **gộp** lec04-s07-02 và lec04-s07-03 cũ |
| lec04-s07-04 | Tính đúng và chi phí (Đề xuất D) | giữ, sửa |
| lec04-s07-05 | Tài liệu tham khảo (Đề xuất G) | chuyển từ lec04-s07-07 |
| lec04-s07-06 | Chọn phương pháp (Đề xuất E) | lec04-s07-05 cũ, sửa |
| lec04-s07-07 | Tự kiểm tra (Đề xuất F) | lec04-s07-06 cũ, sửa |

Gộp hai bảng vẫn khả thi: hiện mỗi trang chỉ có 3 dòng và trống gần nửa chiều cao. Bỏ công thức y đầy đủ (đã có hình ở Đề xuất C) và rút gọn chữ thì 6 dòng, mỗi dòng một hàng, cao khoảng 60 px, vừa một trang.

### A. Bản đồ (lec04-s07-01): sửa hai ô

- **Ô "PageRank theo chủ đề":** thêm một dòng "mỗi vòng: chia theo liên kết · bù cụt chia đều · trang S nhận (1−β)/|S|".
- **Ô giả thiết cột giữa:** tách thành hai dòng.
  - "T không chứa trang cụm" (cho công thức y_ρ);
  - "**T ít trỏ vào cụm**" (giữ x_ρ nhỏ), tô đỏ.

  Sửa này làm lời giải "đưa C vào T" ở lec04-s07-05 có căn cứ (N1).
- **Câu chân trang:** giữ nguyên. Đây là câu tốt nhất của mạch.

### B. Bảng gộp (lec04-s07-03 mới), mỗi dòng có dải màu theo cột bản đồ

- **Dải màu:** mép trái mỗi dòng có dải xanh, cam hoặc lục, khớp với cột trên bản đồ.
- **Hiện dần:** mỗi lượt bấm hiện các dòng của một cột.

| Kết quả | Giả thiết | Vì sao | Bỏ giả thiết thì |
|---|---|---|---|
| sai số ≤ 4Δ_t (β = 4/5), Δ_t = thay đổi một vòng | v phân phối | F_v co hệ số β | quên chia \|S\|: tổng 2 |
| ghép = trộn véc-tơ | cùng β, bù chia đều | r*_v tuyến tính theo v | bù theo v: **điểm A** 18/47 ≠ 3/10 (C cụt, β = ½) |
| TrustRank: y_ρ = x_ρ/(1−β²), không còn m | không cụt; T không chứa trang cụm | dịch chuyển không vào cụm | C cụt: Y vẫn 0,120 |
| ρ_Y nhỏ | **T ít trỏ vào cụm** | cửa vào cụm chỉ qua liên kết | T = {C}: ρ_Y = 0,284, cao nhất |
| Σr*s = 0, s ≤ 1 | **cùng β** | r*s = r* − ρ | khác β: T = V vẫn cho s ≠ 0 |
| HITS: h^t → N(ψ₁) | ℓ ≥ 1, λ₁ đơn | hai lượt = nhân LL^T (đếm đích chung) | λ₁ kép (A→B, C→D): tùy h⁰ |

- **Dòng chú thích dưới bảng:** thay ví dụ T = {B, D, Y} (N2) bằng số liệu sinh viên đã gặp: "T = {C}: B, D là trang tốt nhưng s = 0,41, bị nghi nhất (lec04-s05-06) → chỉ nghi khi s gần 1".
  - Một cách mạnh hơn: dùng đồ thị bốn trang, vốn không có cụm nào, với T = {B}. Khi đó A, C, D đều có s > 0 (C ≈ 0,30). Nhưng cách này lộ đáp án Bài tập 04.4, nên chỉ nên ghi "xem Bài tập 04.4".
- **Bỏ** công thức y đầy đủ và ô "P cụt: hệ số ≈ 1" (N4). Phần này chuyển thành hình ở Đề xuất C.
- **Định dạng:** công thức để `white-space: nowrap`. Cột Kết quả khoảng 34%, ba cột còn lại khoảng 22% mỗi cột. Đẩy tiêu đề lên sát mép trên như lec04-s07-01.

### C. Trang mới (lec04-s07-02): "Một công thức, chỉ đổi nơi dịch chuyển"

- **Đầu trang:** F_v(r)_i = β·Σ_{j→i} r_j/d_j + β·δ(r)/n + (1−β)·v_i.
  - Ba ngoặc dưới, ghi nhãn (1) theo liên kết, (2) bù nút cụt, chia đều, (3) dịch chuyển.
  - Số hạng (3) tô màu, ghi nhãn "chỉ chỗ này đổi".
- **Hàng giữa:** ba ô nhỏ, hiện theo ba lượt bấm. Mỗi ô có đồ thị bốn trang thu nhỏ, mũi tên dịch chuyển nét đứt, bốn cột điểm A, B, C, D.
  1. **v = u:** 0,321 / 0,226 / 0,226 / 0,226.
  2. **v = v_{B,D}:** 0,257 / 0,281 / 0,181 / 0,281. Nhãn: "B, D vượt C".
  3. **v = ½v_C + ½v_{B,D}:** A = 3/10, C = 4/15, B = D = 13/60. Nhãn: "trung bình hai véc-tơ; A đứng đầu dù không đầu chủ đề nào".
- **Hàng dưới, lượt bấm 4:** hai thanh ngang của Y trên đồ thị bảy trang.
  - *PageRank 0,310* = 0,104 (từ ngoài, gạch chéo, nhãn "×25/9: vòng Y→P→Y giữ β²") + 0,127 (dịch chuyển vào trang hỗ trợ, chấm, nhãn "tăng theo m") + 0,079 (dịch chuyển vào đích, nền nhạt).
  - *TrustRank 0,146:* chỉ còn đoạn gạch chéo, nhưng **dài hơn**, vì x_ρ = 0,052 > x = 0,037. Nhãn: "mất hai phần dịch chuyển → m vô tác dụng".
- **Chân trang:** "HITS: bỏ hẳn (3), tách mỗi trang thành h và a".
- **Lợi ích:** trang này gỡ được các chỗ "không rút ra được" về các bước của PageRank theo chủ đề, nghĩa của x, ba số hạng của y, và lý do 0,310 → 0,146. Mọi số liệu đều đã có ở lec04-s01-07, lec04-s03-06, lec04-s04-02 và lec04-s04-09, nên không phải tính thêm.

### D. Tính đúng và chi phí (lec04-s07-04)

- **Đổi cột "Bất biến"** thành "Bất biến · cách giữ":
  - PageRank theo chủ đề: "r^t phân phối · r⁰ = v; F_v giữ phân phối";
  - HITS: "h^t = N((LL^T)^t 1) · h⁰ = 1; N(cz) = N(z)".
- **Thêm dòng PAGERANK chung:** "4n+ℓ; 16n byte". Câu 3 ở lec04-s07-06 cần con số này (N5).
- **Dòng TRUSTRANK:** "5n+ℓ; 16n byte + v_T" và ghi riêng "lập v_T: n, một lần".
- **Cột "Số vòng" ghi đủ ba mức:**
  - PageRank theo chủ đề: "1 · 86 · bốn trang 20–23";
  - HITS: "1 · không có cận, tùy λ₂/λ₁ ≈ 0,42 · năm trang 7".
- **Gạch đầu dòng:**
  - "2β⁸⁶ ≤ ε, với 2 = khoảng cách lớn nhất giữa hai phân phối";
  - "KHỐI-LƯỢNG-RÁC = K(4n+ℓ) [PageRank] + K(5n+ℓ)+n [TrustRank] + n [so sánh]";
  - "TRẢ-LỜI-TRUY-VẤN: c(2k−1) + O(c log c) mỗi truy vấn; tính trước kK(5n+ℓ) một lần; 8kn byte".

### E. Chọn phương pháp (vị trí lec04-s07-06)

- **Câu hỏi:** "Chọn phương pháp, đầu ra, **và giả thiết phải kiểm**". Thêm cột thứ ba "Giả thiết phải kiểm".
- **Tình huống viết thành câu:**
  1. "Người vừa xem trang thể thao và xe; xếp 1000 ứng viên" → ghép g, w = (½, ½) · cùng β, bù chia đều.
  2. "Lập danh sách cho người kiểm rà soát" → khối lượng rác, vì ρ_Y = 0,146 ≈ ρ_A = 0,145 nên TrustRank không tách được. s_Y = 0,53, s_A = −0,40 · T ít trỏ vào cụm.
  3. "Định đưa C (có ô bình luận) vào T" → không: vi phạm "T ít trỏ vào cụm"; ρ_Y = 0,284.
  4. **Mới:** "Hệ thống bù nút cụt theo v, muốn ghép" → không ghép được: 18/47 ≠ 3/10.
  5. "Cần trang tổng hợp" → HITS, h · λ₁ đơn.
- **Hình ở phần trống dưới bảng:** bản đồ thu nhỏ ba cột. Mỗi lượt bấm tô sáng ô đúng phương pháp và ô giả thiết bên dưới.

### F. Tự kiểm tra (vị trí lec04-s07-07)

- **Câu 2:** "Đồ thị bảy trang, T = {B}: ngưỡng ρ hay ngưỡng s tách được cụm?" Đáp án: "ρ_Y ≈ 0,127 > ρ_C ≈ 0,114, nên ngưỡng ρ bắt Y thì bắt cả C; s_Y ≈ 0,59, s_C ≈ −0,22, nên s > 0 tách đúng".
- **Câu 3:** ghi rõ "n = 10⁹, ℓ = 10¹⁰, K = 86, hai lần KHỐI-LƯỢNG-RÁC".
- **Hình ở nửa phải trống:** hai hộp KHỐI-LƯỢNG-RÁC (T₁, T₂) cùng nối vào **một** hộp PAGERANK. Hộp thứ hai bị gạch, nhãn "−86(4n+ℓ)".
- **Mỗi đáp án** thêm dòng nhỏ "căn cứ: lec04-s04-06", "lec04-s05-04", "lec04-s05-03".

### G. Tài liệu tham khảo

- Chuyển lên trước hai trang bài tập (sửa T1).
- Ghi đủ tên: "Pixie: A System for Recommending 3+ Billion Items to 200+ Million Users in Real-Time" (WWW 2018).
- Thêm nơi đăng cho các mục: VLDB 2004/2006, J. ACM 1999, WWW 2013.

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang: còn thiếu các bước của PageRank theo chủ đề, nghĩa của x và các số hạng của y, giả thiết cách ly, và Δ_t. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

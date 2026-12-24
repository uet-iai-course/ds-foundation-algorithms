# Nhận xét của Claude CLI (thay Codex): mạch 7 "Tổng kết", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 8 trang (lec04-s07-00, lec04-s07-01, lec04-s07-02, lec04-s07-03, lec04-s07-04, lec04-s07-05, lec04-s07-06, lec04-s07-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Đã đọc xong 8 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo ở dưới.

# Nhận xét bản sửa: mạch 7 "Tổng kết", Bài 04

Tôi đã tính tay lại các số mới xuất hiện trên trang:
- **Đúng:**
  - Đồ thị bốn trang, T = {B}: s_C ≈ 0,30. Hai trang A và D cũng có s > 0 (s_A ≈ 0,16, s_D ≈ 0,05).
  - Đồ thị bảy trang, T = {B}: ρ_Y = 8/63 ≈ 0,127, lớn hơn ρ_C = 4/35 ≈ 0,114. s_Y ≈ 0,59, s_P ≈ 0,67, còn A, B, C, D đều có s < 0. Vậy ở lec04-s07-06, đáp án "s > 0 tách cụm, ngưỡng ρ bắt cả C" là đúng.
  - 86(4n+ℓ) ≈ 1,2·10¹² và K(9n+2ℓ) ≈ 2,5·10¹² đúng với n = 10⁹, ℓ = 10¹⁰.
- **Thiếu dữ kiện:** "bốn trang, khác β: s_A = 1/28" (lec04-s07-03) chỉ khớp khi r* tính với **β = 1** (không dịch chuyển) và ρ tính với β = 4/5, vì khi đó r*_A = 1/3 và ρ_A = 9/28. Trang không ghi hai giá trị β này, và β = 1 nằm ngoài cách dùng của bài.

## Tóm tắt
- **Đã sửa tốt:**
  - Công thức F_v có ba ngoặc và nhãn "(3) chỉ v đổi", đặt ở đầu lec04-s07-02. Nhờ đó sinh viên kể lại được một vòng PageRank theo chủ đề.
  - Giả thiết "ít trỏ vào cụm" đã trở lại bản đồ. Lời giải "đưa C vào T: không" giờ có lý do: "C trỏ vào Y".
  - Số 2 trong 2β^t đã được giải thích. Thêm dòng PAGERANK chung (4n+ℓ), nên câu 3 ở lec04-s07-06 có căn cứ.
  - Bỏ ví dụ T = {B, D, Y} và công thức y đầy đủ. Dòng "cùng β" đã đặt đúng chỗ, là điều kiện để T = V cho s = 0.
- **Chưa sửa:**
  - Hai trang bảng vẫn ngắt dòng xấu.
  - Tài liệu tham khảo vẫn đứng sau bài tập; mục "Pixie." vẫn cụt.
  - Chưa có hình cho thấy vì sao Y giảm từ 0,310 xuống 0,146.
  - Trang chi phí còn thiếu số vòng xấu nhất của HITS, bộ nhớ của TrustRank, và đơn vị byte.
- **Mới phát sinh:**
  - Hai ô trên trang đưa sẵn đáp án bài tập: "P cụt: ≈ 1 (Bài tập 04.8)" là đáp án câu (c) của một bài ở mạch 8, mạch đứng sau mạch này; "C (0,30, bốn trang, T = {B})" là đáp án Bài tập 04.4.
  - Phản ví dụ "khác β: s_A = 1/28" không ghi hai giá trị β.
  - Câu 2 ở lec04-s07-06 không ghi đồ thị nào. Ngay trước đó, lec04-s07-03 vừa nói "bốn trang, T = {B}", nên sinh viên dễ hiểu nhầm là đồ thị bốn trang, đồ thị không có cụm nào.
- **Ngân sách trang:** vẫn 8 trang, phần giảng đúng 72/72. Mọi đề xuất dưới đây giữ nguyên 8 trang.

---

## Kể lại như sinh viên

*Tôi chỉ dựa vào mặt 8 trang, từ lec04-s07-00 đến lec04-s07-07.*

### 1. Ý đồ của phần này

PageRank chung cho mỗi trang một điểm, với người lướt dịch chuyển đều. Bài hỏi liên kết còn cho những điểm xếp hạng nào, và trả lời bằng ba nhu cầu:
- sở thích khác nhau: dịch chuyển về tập chủ đề S;
- cụm trang thổi điểm: dịch chuyển về tập trang đã kiểm T, rồi so với PageRank chung;
- trang dẫn đường khác trang nội dung: tách mỗi trang thành hai điểm.

Phần tổng kết đi theo thứ tự:
1. bản đồ (lec04-s07-01);
2. một công thức F_v, trong đó chỉ v đổi, và bảng "kết quả, giả thiết, vì sao, bỏ giả thiết thì" (lec04-s07-02, -03);
3. tính đúng và chi phí (lec04-s07-04);
4. luyện chọn phương pháp (lec04-s07-05, -06).

**Kể được.** Mục lục ở lec04-s07-00 không nhắc trang chi phí, nhưng đây là lỗi nhỏ.

### 2. Từng phương pháp

**PageRank theo chủ đề**
- **Ý tưởng:** như PageRank, nhưng người lướt nhảy về S (lec04-s07-01).
- **Từng bước** (đọc từ F_v ở lec04-s07-02): mỗi vòng, trang i nhận ba phần.
  1. Điểm của các trang trỏ tới i, chia đều theo số liên kết ra, nhân β.
  2. Phần điểm kẹt ở nút cụt, chia đều cho mọi trang.
  3. Phần dịch chuyển (1−β)·v_i. Chỉ trang thuộc S có phần này, mỗi trang 1/|S|. Điều này tôi suy ra từ "quên chia |S|: tổng |S|".

  Khởi tạo r⁰ = v (lec04-s07-04). **Kể được.** Riêng điều kiện dừng (Δ ≤ τ) thì **không rút ra được từ trang chiếu (lec04-s07-04)**, vì trang chỉ ghi "1 đến K".
- **Vì sao giải được bài toán:** S nhận dịch chuyển qua phần (3). Điểm đó đi tiếp theo liên kết qua phần (1), nên trang mà S trỏ tới cũng lên điểm. Tôi ghép được ý này từ ba nhãn.
- **Khác PageRank chung:** chỉ phần (3) đổi. Đọc được.

**Ghép véc-tơ (TRẢ-LỜI-TRUY-VẤN)**
- **Ý tưởng và từng bước:** tính trước k véc-tơ chủ đề; khi có truy vấn, cộng chúng theo trọng số w rồi xếp hạng (lec04-s07-01). Kể được.
- **Vì sao đúng:** r*_v tuyến tính theo v (lec04-s07-02). Kể được.
- **Vì sao phải bù chia đều:** trang ghi "bốn trang, C cụt: 18/47 ≠ 3/10". Đây là điểm của trang nào, với β bao nhiêu, và chỗ nào bị đổi (bù theo v): **không rút ra được (lec04-s07-02).**
- **w lấy từ đâu:** chỉ đoán được từ "thể thao và xe → w = (½, ½)" (lec04-s07-05).

**TrustRank**
- **Ý tưởng và từng bước:** PageRank theo chủ đề với v = v_T (lec04-s07-01, -04). Kể được.
- **Vì sao cụm hết thổi điểm:** v_T bằng 0 trên cụm, nên phần (3) của Y và của các trang hỗ trợ mất. Y chỉ còn phần đến từ ngoài qua liên kết, nhân 1/(1−β²) (lec04-s07-02, -03). Kể được bằng lời.
- **Hai chỗ không rút ra được (lec04-s07-03):**
  - Phần mất lớn cỡ nào (dịch chuyển chiếm khoảng 2/3 điểm của Y).
  - Vì sao Y giảm mạnh trong khi phần đến từ ngoài lại *tăng* (x_ρ > x).
- **Khi nào không đưa trang vào T:** lec04-s07-01 có "ít trỏ vào cụm", lec04-s07-05 có "C trỏ vào Y". Kể được. Đây là tiến bộ rõ so với bản trước.

**Khối lượng rác**
- **Từng bước:** chạy PageRank chung, chạy TrustRank, rồi lấy s = 1 − ρ/r* cho từng trang; s gần 1 thì nghi (lec04-s07-01). Kể được.
- **Vì sao cần, khi đã có TrustRank:** câu 2 ở lec04-s07-06 gợi ý rằng ngưỡng ρ bắt cả C. Nhưng vì câu này không ghi đồ thị nên chỉ đọc được một nửa. Ví dụ chính của bài (bảy trang, T = {B, D}, ρ_Y = 0,146 gần bằng ρ_A = 0,145) **không có trên trang (lec04-s07-05).**
- **Vì sao cần cùng β:** T = V phải cho s = 0 (lec04-s07-03). Kể được. Phản ví dụ "khác β: s_A = 1/28" thì **không rút ra được**, vì không biết hai giá trị β.

**HITS**
- **Ý tưởng và từng bước:** a nhận tổng h của các trang trỏ vào, h nhận tổng a của các trang mình trỏ tới, chia cho max, không dịch chuyển (lec04-s07-01). Kể được.
- **Vì sao giải được bài toán:** trang tổng hợp là trang có h cao (lec04-s07-05).
- **Vì sao hội tụ và hội tụ nhanh đến đâu:** "hai lượt: nhân LL^T" thì đọc được. Còn LL^T đếm gì, ψ₁ là gì, và tốc độ λ₂/λ₁: **không rút ra được (lec04-s07-03, -04).**

### 3. Từng công thức chính

- **F_v(r)_i** (lec04-s07-02):
  - (1) điểm theo liên kết, chia cho bậc ra, nhân β;
  - (2) phần nút cụt chia đều cho n trang, nhân β;
  - (3) phần dịch chuyển (1−β) theo v.

  Đọc được. Nhãn (3) ghi "chỉ v đổi" mà không ghi "dịch chuyển"; tôi phải đối chiếu với bản đồ mới hiểu.
- **‖r^t − r*_v‖₁ ≤ 2β^t:**
  - vế trái là khoảng cách tới đáp số;
  - 2 là khoảng cách lớn nhất giữa hai phân phối (lec04-s07-04);
  - mỗi vòng khoảng cách co lại theo hệ số β (lec04-s07-02).

  Đọc được, nhưng lời giải thích nằm rải ở hai trang.
- **Ghép r*_{Σwv} = Σ w r*_v:** đọc được.
- **"cụm: x nhân 1/(1−β²)":** vòng Y→P→Y giữ β² thì đọc được. Còn **x là gì: không rút ra được (lec04-s07-02).**
- **y_ρ = x_ρ/(1−β²):** **x_ρ là gì: không rút ra được (lec04-s07-03).**
- **s = 1 − ρ/r*:** đọc được.
- **Σ r*_i s_i = 0:** nghĩa là trung bình có trọng số của s bằng 0, nên có trang âm thì có trang dương. Đọc được. Lý do r*s = r* − ρ đã bị bỏ khỏi trang, nhưng sinh viên tự suy được.
- **h^t → N(ψ₁):** N là chia cho max (bản đồ). **ψ₁ là gì: không rút ra được (lec04-s07-03).**
- **Chi phí** (lec04-s07-04):
  - 4n+ℓ, 5n+ℓ, 8n+2ℓ so sánh được với nhau.
  - "cộng n" thuộc mỗi vòng hay chỉ một lần: **không rút ra được.**
  - Con số "Web: 2,5·10¹²" và câu 3 ở lec04-s07-06 cần n = 10⁹, ℓ = 10¹⁰. Hai giá trị này **không có trên trang nào của mạch.**

**Nhận xét chung:**
- Kể lại được ý đồ.
- Kể lại được từng bước của năm phương pháp, bao gồm PageRank theo chủ đề. Đây là chỗ bản trước còn thiếu.
- Còn thiếu: hình về lượng điểm Y mất, nghĩa của x, x_ρ, ψ₁, LL^T, và hai phản ví dụ chưa đủ dữ kiện (18/47, 1/28).

---

## Đối chiếu với nhận xét trước

| Đề xuất / vấn đề trước | Trạng thái | Đánh giá |
|---|---|---|
| A: ô PageRank theo chủ đề có dòng "mỗi vòng" | ⚠️ Làm theo cách khác | Bản đồ không đổi, nhưng F_v có nhãn ở lec04-s07-02 bù lại đủ. Chấp nhận được. |
| A / N1: tách giả thiết "T ít trỏ vào cụm" | ✅ Phần lớn | Có nhãn cam "ít trỏ vào cụm" trên đường nối tới ô "T ngoài cụm" (lec04-s07-01). Nhưng nhãn nằm trên dây nối, không nằm trong ô. Dòng TrustRank ở lec04-s07-03 vẫn chỉ ghi "T ngoài cụm". |
| B: gộp hai bảng, dải màu theo cột, hiện dần | ❌ Chưa làm | Vẫn hai trang, không có dải màu, cả bảng hiện một lúc. |
| B: dòng sai số dùng Δ_t | ✅ Thay bằng 2β^t | Gọn hơn và khớp với lec04-s07-04. |
| B: ô "bù theo v: điểm A, β = ½" | ⚠️ Một phần | Đã ghi "bốn trang, C cụt". Còn thiếu "bù theo v", "điểm A" và "β = ½". |
| B / N4: bỏ "P cụt ≈ 1" | ⚠️ Làm ngược ý | Vẫn giữ, có thêm "(Bài tập 04.8)". Nhưng như vậy là **đưa sẵn đáp án** của bài tập ở mạch 8. |
| B / N2: thay ví dụ T = {B, D, Y} | ⚠️ Một phần | Đã bỏ T = {B, D, Y}. Nhưng thay bằng "C 0,30, bốn trang, T = {B}", đúng phương án mà nhận xét trước đã cảnh báo là lộ đáp án Bài tập 04.4. |
| N3: "cùng β" | ✅ Tốt | Có dòng riêng "T = V thì mọi s_i = 0 · cùng β". Phản ví dụ 1/28 chưa ghi β. |
| B: định dạng không ngắt dòng (nowrap) | ❌ | Xem mục "Vấn đề trình bày". |
| C: trang "một công thức, đổi nơi dịch chuyển" | ⚠️ Một phần | F_v có ngoặc và nhãn đặt ở đầu lec04-s07-02 (tốt, không tốn trang). Chưa có ba ô ví dụ, chưa có thanh điểm của Y (0,310 → 0,146). |
| D: cột "cách giữ" | ⚠️ | Có cho PageRank theo chủ đề và HITS. Dòng PAGERANK chưa có. |
| D / N5: dòng PAGERANK 4n+ℓ | ✅ | Câu 3 ở lec04-s07-06 giờ có căn cứ. |
| D: số 2 trong 2β^t | ✅ | "hai phân phối cách nhau ≤ 2". |
| D: TrustRank "cộng n", bộ nhớ, đơn vị byte | ❌ | Chưa sửa. |
| D: số vòng tốt nhất, xấu nhất, thường gặp | ❌ Lùi lại | PageRank theo chủ đề chỉ còn "1 đến K", mất "20–23". HITS vẫn chưa có số vòng xấu nhất. |
| D: chú thích từng số hạng của KHỐI-LƯỢNG-RÁC; TRẢ-LỜI-TRUY-VẤN | ❌ | Chưa có. |
| E: thêm cột "giả thiết phải kiểm", tình huống viết thành câu | ⚠️ | Dòng 3 có lý do "C trỏ vào Y" (✅). Dòng 1 và dòng 4 có ghi giả thiết. Tình huống vẫn chỉ là nhãn ngắn. Chưa có bẫy "bù theo v". Còn khoảng 35% trang trống. |
| F: tự kiểm tra ghi rõ đồ thị và số liệu | ❌ | Câu 2 không ghi đồ thị, câu 3 không ghi n, ℓ, chưa có dòng "căn cứ". |
| G: tài liệu tham khảo lên trước bài tập, ghi đủ tên | ❌ | Vẫn ở cuối, "Pixie." vẫn cụt. |

---

## Kiểm trình tự (NT-DSFA-14)

Đây là mạch tổng kết. Tôi kiểm xem mạch có đi lại đúng trục bài toán → ý tưởng → thuật toán → tính chất → đánh giá → bài tập hay không.

| # | Chỗ lệch | Trang |
|---|---|---|
| T1 | **Bài tập không nằm cuối mạch:** tài liệu tham khảo vẫn đứng sau hai trang bài tập. | lec04-s07-07 |
| T2 | **Tầng ý tưởng còn ngầm:** F_v có mặt nhưng chưa nói "một công thức, chỉ đổi v". Không dòng nào kể v = u, v_S, v_T, Σw_q v_q cho từng phương pháp. Tiêu đề trang vẫn là "Bảng tổng kết". | lec04-s07-02 |
| T3 | **Tính chất đưa kết quả chưa học, lộ đáp án:** "P cụt ≈ 1 (Bài tập 04.8)", trong khi mạch 8 đứng sau; "C 0,30, bốn trang, T = {B}" là đáp án Bài tập 04.4; "khác β: 1/28" chưa có ở mạch nào và thiếu dữ kiện. | lec04-s07-02, -03 |
| T4 | **Đánh giá chưa đủ ba mức:** thiếu số vòng thường gặp của PageRank theo chủ đề và số vòng xấu nhất của HITS; "cộng n" đặt sai cột; thiếu bộ nhớ của TrustRank; PAGERANK chưa có cách giữ bất biến. | lec04-s07-04 |
| T5 | **Bảng không nối với cột của bản đồ:** không có màu hay ký hiệu nào cho biết dòng nào thuộc cột nào. Các dòng cũng không trỏ về (1), (2), (3) của F_v ngay phía trên. | lec04-s07-02, -03, -04 |
| T6 | **Bài tập chưa đòi nêu giả thiết**, dù lec04-s07-00 hứa "giả thiết của từng bảo đảm". | lec04-s07-05 |
| T7 | **Bảng hiện cả một lúc:** ba trang bảng không có lượt bấm, khó dẫn từng dòng khi giảng. | lec04-s07-02, -03, -04 |
| ✓ | Không nhắc lại ứng dụng (đúng quy ước mạch 1). Không có đoạn mã. Lời giải bài tập hiện theo lượt bấm. Bản đồ có các mũi tên "gọi", "dùng lại", "tính trước k lần". | toàn mạch |

---

## Vấn đề trình bày

- **Ngắt dòng, vẫn còn:**
  - lec04-s07-02: công thức ghép bị tách thành "r*_{Σwv} =" và "Σ w r*"; "18/47 ≠" và "3/10"; "cụm đơn" và "giản"; "giữ" và "β²".
  - lec04-s07-03: "bảy trang: Y" và "0,310 → 0,146"; "ρ =" và "r*"; "nhân" và "LL^T"; "khác β:" và "s_A = 1/28".
  - Trong khi đó lec04-s07-03 trống khoảng 190 px phía trên và 150 px phía dưới.
- **Trùng số thứ tự:** sinh viên đã gặp (1), (2), (3) của công thức y ở mạch 4 (từ ngoài, vào hỗ trợ, vào đích). Giờ (1), (2), (3) của F_v lại có nghĩa khác (liên kết, nút cụt, dịch chuyển). Nếu thêm hình về Y, phải ghi nhãn theo F_v để khỏi lẫn.
- **lec04-s07-05 và lec04-s07-06 vẫn trống khoảng 35–45% diện tích** (phần dưới lec04-s07-05, nửa phải lec04-s07-06).

---

## Đề xuất (giữ 8 trang, 72/72)

| Vị trí | Nội dung | Nguồn |
|---|---|---|
| lec04-s07-00 | Mở mạch; mục lục thêm "một công thức · chi phí" | giữ, sửa |
| lec04-s07-01 | Bản đồ (Đề xuất 1) | giữ, sửa nhỏ |
| lec04-s07-02 | F_v và bảng chủ đề, ghép (Đề xuất 2) | giữ, sửa |
| lec04-s07-03 | Bảng rác và HITS, thêm hình thanh điểm của Y (Đề xuất 3) | giữ, thay ghi chú chân bảng bằng hình |
| lec04-s07-04 | Tính đúng và chi phí (Đề xuất 4) | giữ, sửa |
| lec04-s07-05 | Tài liệu tham khảo (Đề xuất 7) | chuyển từ lec04-s07-07 |
| lec04-s07-06 | Chọn phương pháp (Đề xuất 5) | lec04-s07-05 cũ |
| lec04-s07-07 | Tự kiểm tra (Đề xuất 6) | lec04-s07-06 cũ |

### 1. Bản đồ (lec04-s07-01)
- **Đưa "ít trỏ vào cụm" vào trong ô giả thiết**, thành hai dòng: "T ngoài cụm" và "T ít trỏ vào cụm" (tô cam). Bỏ nhãn trên dây nối.
- **Thêm một hàng mảnh "đầu ra" dưới ô giả thiết:** "véc-tơ r_S" · "s, danh sách rà" · "h, a". Tiêu đề bài tập là "theo đầu ra", nên bản đồ cần nói đầu ra của từng phương pháp.

### 2. F_v và bảng 1 (lec04-s07-02)
- **Đổi nhãn (3)** thành "(3) dịch chuyển: chỉ v đổi". Ngay dưới, thêm một dòng nhỏ: "chung: v = u · chủ đề: v = v_S · TrustRank: v = v_T · ghép: v = Σw_q v_q · HITS: bỏ (3)". Chỉ một dòng, nhưng nói rõ ý tưởng chung của cả bài (sửa T2).
- **Đổi tiêu đề** thành "Một công thức, chỉ đổi nơi dịch chuyển".
- **Dòng ghép, cột "Bỏ giả thiết thì":** "bù theo v (bốn trang, C cụt, β = ½): điểm A 18/47 ≠ 3/10".
- **Dòng cụm:**
  - cột Kết quả: "điểm từ ngoài x vào Y nhân 1/(1−β²)";
  - cột "Bỏ giả thiết thì": bỏ "≈ 1", thay bằng "cụm dạng khác: hệ số khác (Bài tập 04.6–04.8)", không ghi đáp án.
- **Dải màu bên trái** mỗi dòng theo cột của bản đồ (xanh, cam, lục). Mỗi dòng hiện ở một lượt bấm.
- **Định dạng:** công thức không ngắt dòng; cột Kết quả rộng khoảng 34%, ba cột còn lại khoảng 22% mỗi cột.

### 3. Bảng 2 và thanh điểm của Y (lec04-s07-03)
- **Dòng TrustRank:**
  - cột Kết quả: "y_ρ = x_ρ/(1−β²): x_ρ là điểm từ ngoài theo TrustRank";
  - cột Giả thiết: thêm "T ít trỏ vào cụm";
  - cột "Vì sao": "(3) = 0 trên cụm".
- **Dòng "cùng β":** ghi rõ "bốn trang, r* với β = 4/5, ρ với β = ½, T = V: s_A = 1/15 > 0, A bị nghi oan". Tôi đã tính: 1 − (3/10)/(9/28) = 1/15. β = ½ sinh viên đã dùng ở mạch 3. Cách này thay cho "1/28", con số cần β = 1.
- **Dòng HITS:** "hai lượt = nhân LL^T (đếm đích chung)"; "ψ₁: véc-tơ riêng của λ₁".
- **Thay ghi chú chân bảng bằng hình**, đặt vào chỗ trống dưới bảng. Đẩy tiêu đề lên sát mép trên.
  - Hai thanh ngang của Y trên đồ thị bảy trang.
  - *PageRank 0,310:* đoạn gạch chéo 0,104, nhãn "(1) liên kết từ ngoài, x = 0,037 × 25/9"; đoạn chấm 0,206, nhãn "(3) dịch chuyển vào cụm".
  - *TrustRank 0,146:* chỉ còn đoạn gạch chéo, nhưng dài hơn: "x_ρ = 0,052 × 25/9". Nhãn: "mất (3), vì v_T = 0 trên cụm; x_ρ > x vì T gần C".
  - Mọi số đều đã có ở lec04-s04-02 và lec04-s04-09.
- **Câu Σr*s = 0:** dùng ví dụ đã học: "T = {C}: B, D là trang tốt mà s = 0,41 (lec04-s05-06), nên chỉ nghi khi s gần 1". Bỏ "C 0,30, bốn trang" để khỏi lộ đáp án Bài tập 04.4.

### 4. Tính đúng và chi phí (lec04-s07-04)
- **Dòng PAGERANK:** thêm cách giữ bất biến "r⁰ = u; F giữ phân phối".
- **Dòng TRUSTRANK:** đổi thành "5n+ℓ; 16n byte + v_T". Dưới bảng ghi "lập v_T: n, một lần".
- **Cột Số vòng:**
  - PageRank theo chủ đề: "tốt nhất 1 · xấu nhất 86 · bốn trang 20–23";
  - HITS: "tốt nhất 1 · xấu nhất: không có cận, sai số giảm ×λ₂/λ₁ ≈ 0,42 mỗi vòng · năm trang 7".
- **Đơn vị:** ghi "byte" cho cột bộ nhớ.
- **KHỐI-LƯỢNG-RÁC:** chú thích dưới từng số hạng: K(4n+ℓ) là PageRank; K(5n+ℓ)+n là TrustRank, kể cả lập v_T; n là bước so sánh. Ghi luôn "n = 10⁹, ℓ = 10¹⁰" cho con số Web.
- **TRẢ-LỜI-TRUY-VẤN:** "c(2k−1) + O(c log c) mỗi truy vấn; tính trước kK(5n+ℓ) một lần; 8kn byte".

### 5. Chọn phương pháp (vị trí lec04-s07-06)
- **Câu hỏi:** "Chọn phương pháp, đầu ra và giả thiết phải kiểm". Tách lời giải thành hai cột.
- **Viết tình huống thành câu:**
  - "Người vừa xem trang thể thao và xe; xếp 1000 ứng viên" → ghép g, w = (½, ½); cùng β, bù chia đều.
  - "Lập danh sách cho người kiểm rà" → khối lượng rác. Thêm vế "TrustRank không đủ: ρ_Y = 0,146 ≈ ρ_A = 0,145".
- **Thêm dòng bẫy:** "hệ thống bù nút cụt theo v, muốn ghép" → không ghép được, vì 18/47 ≠ 3/10.
- **Hình ở phần trống:** bản đồ thu nhỏ ba cột. Mỗi lượt bấm tô sáng ô phương pháp và ô giả thiết ứng với dòng vừa hiện.

### 6. Tự kiểm tra (vị trí lec04-s07-07)
- **Câu 2:** ghi "Đồ thị **bảy trang**, T = {B}". Đáp án ghi số: "ρ_Y ≈ 0,127 > ρ_C ≈ 0,114, nên ngưỡng ρ bắt Y thì bắt cả C; s_Y ≈ 0,59, s_P ≈ 0,67, các trang khác s < 0".
- **Câu 3:** ghi "n = 10⁹, ℓ = 10¹⁰, K = 86".
- **Hình ở nửa phải:** hai hộp KHỐI-LƯỢNG-RÁC (T₁, T₂) cùng nối vào **một** hộp PAGERANK. Hộp PAGERANK thứ hai bị gạch, nhãn "−86(4n+ℓ)".
- **Mỗi đáp án** thêm dòng nhỏ "căn cứ: lec04-s04-06 / lec04-s05-04 / lec04-s05-03".

### 7. Tài liệu tham khảo
- Chuyển lên trước hai trang bài tập (sửa T1).
- Ghi đủ tên: "Pixie: A System for Recommending 3+ Billion Items to 200+ Million Users in Real-Time" (WWW 2018).

---

## Chấm điểm

Mục Kể lại như sinh viên đã tiến bộ rõ: sinh viên kể lại được một vòng của cả năm phương pháp. Nhưng vẫn còn chỗ "không rút ra được":
- nghĩa của x, x_ρ, ψ₁, LL^T;
- lượng điểm Y mất;
- hai phản ví dụ thiếu dữ kiện (18/47, 1/28);
- n, ℓ cho các con số Web.

Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,0 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,0 |

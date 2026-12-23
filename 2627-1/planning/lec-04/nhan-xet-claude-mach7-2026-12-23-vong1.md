# Nhận xét của Claude CLI (thay Codex): mạch 7 "Tổng kết", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 7 trang (lec04-s07-00, lec04-s07-01, lec04-s07-02, lec04-s07-03, lec04-s07-04, lec04-s07-05, lec04-s07-06).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,0; Trực quan hóa 6,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/7

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec04-s07-00, lec04-s07-01, lec04-s07-02, lec04-s07-03, lec04-s07-04, lec04-s07-05, lec04-s07-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 7 "Tổng kết" (Bài 04)

## Kể lại như sinh viên

*Tôi chỉ dựa vào 7 trang lec04-s07-00 … lec04-s07-06. Tôi đã học các mạch trước, nhưng chỉ kể những gì đọc được trên các trang này.*

### 1. Ý đồ của phần này

Bài 04 xuất phát từ PageRank chung, trong đó người lướt dịch chuyển đều tới mọi trang. Từ đó bài đi sang ba bài toán mà một điểm chung không giải được: sở thích mỗi người một khác, cụm trang thổi điểm, và trang chỉ đường khác trang có nội dung (lec04-s07-03). Phần tổng kết gom lại các kết quả, các thuật toán và giả thiết của từng cột. Cuối cùng phần này cho tôi luyện cách chọn phương pháp theo đầu ra cần có (lec04-s07-00, lec04-s07-04).

Ý này kể lại được. Riêng câu "vì sao giả thiết không được bỏ" thì **không rút ra được từ trang chiếu (lec04-s07-01, lec04-s07-03)**: trang chỉ liệt kê giả thiết, không cho biết bỏ đi thì kết quả sai thế nào.

### 2. Từng phương pháp

**PageRank theo chủ đề**
- **Ý tưởng:** giống PageRank nhưng người lướt chỉ nhảy về tập chủ đề S thay vì nhảy đều (lec04-s07-03).
- **Từng bước:** đầu vào là G, β, v. Thuật toán lặp tối đa K vòng và dừng khi độ thay đổi Δ ≤ τ (chú thích ở lec04-s07-02).
  - Một vòng gồm những bước nào (chia điểm theo liên kết, bù nút cụt, cộng phần dịch chuyển): **không rút ra được từ trang chiếu (lec04-s07-02, lec04-s07-03)**.
  - v lập từ S thế nào: **không rút ra được (lec04-s07-02)**. Trang chỉ ghi "v", không ghi 1/|S|.
- **Vì sao giải được bài toán:** chỉ đoán được rằng trang S được nhận thêm điểm. Việc trang S trỏ tới cũng lên điểm thì **không rút ra được**.
- **Khác PageRank chung ở đâu:** "dịch chuyển đều" đổi thành "dịch chuyển về S". Phần này đọc được.

**Ghép véc-tơ (TRẢ-LỜI-TRUY-VẤN)**
- **Ý tưởng:** tính trước k véc-tơ chủ đề, rồi khi có truy vấn thì cộng chúng theo trọng số w.
- **Từng bước:** với mỗi trang ứng viên trong C, cộng có trọng số k điểm của trang đó. Bước xếp hạng sau khi cộng, và w lấy từ đâu, đều **không rút ra được (lec04-s07-02)**.
- **Vì sao giải được bài toán:** chỉ tốn 31 000 phép toán, trong khi tính lại tốn 1,3·10¹² (lec04-s07-04).
- **Khác phương pháp trước:** không lặp lúc trả lời truy vấn.
- Vì sao cần điều kiện "bù nút cụt chia đều": **không rút ra được (lec04-s07-01)**.

**TrustRank**
- **Ý tưởng:** dùng lại PageRank theo chủ đề, cho người lướt dịch chuyển về T là các trang đã được kiểm (lec04-s07-03).
- **Vì sao cụm không nâng được điểm:** "thêm trang hỗ trợ không tăng y_ρ" (lec04-s07-02), và công thức y_ρ không còn m (lec04-s07-01).
  - Hai số hạng bị mất chính là phần dịch chuyển vào cụm: **không rút ra được (lec04-s07-01)**, vì các số hạng không có nhãn.
- **Khác PageRank theo chủ đề:** chỉ khác nghĩa của tập (T là trang đã kiểm, thay cho S là trang chủ đề).

**Khối lượng rác**
- **Ý tưởng:** so TrustRank ρ với PageRank r* của chính trang đó, s = 1 − ρ/r*. Thuật toán gọi TrustRank và PageRank chung (lec04-s07-03).
- **Vì sao giải được bài toán:** lec04-s07-04 cho thấy ρ_Y ≈ ρ_A nên TrustRank không phân biệt được Y với A, còn s_Y = 0,53 và s_A = −0,40 thì phân biệt được. Ý này kể lại được.
- **Ngưỡng:** ngưỡng nào thì nghi (s > 0 hay s gần 1) thì **không rút ra được**. lec04-s07-01 lại ghi "luôn có trang s ≤ 0". Câu này dẫn tôi ra một kết luận vô ích; điều cần nhớ là luôn có trang s > 0, kể cả trang tốt.

**HITS**
- **Ý tưởng:** mỗi trang có hai điểm, trung tâm h và uy tín a, tính lẫn nhau, rồi chia cho số lớn nhất (lec04-s07-03).
- **Từng bước:** **không rút ra được từ trang chiếu (lec04-s07-03)**. Trang không cho biết lượt uy tín cộng h của các trang trỏ vào, còn lượt trung tâm cộng a của các trang mình trỏ tới.
- **Vì sao giải được bài toán:** trang tổng hợp là trang có h cao (lec04-s07-04).
- **Khác ba phương pháp trước:** cho hai điểm thay vì một. Việc HITS không có dịch chuyển, và vì sao "không cận sai số từ Δ", thì **không rút ra được (lec04-s07-02)**.

### 3. Từng công thức chính

- **‖r^{t+1} − r*_v‖₁ ≤ β/(1−β)·Δ_t** (lec04-s07-01): vế trái là khoảng cách từ kết quả hiện tại tới đáp số. Chỉ đoán được Δ_t là "thay đổi" nhờ chú thích ở lec04-s07-02.
  - Hệ số β/(1−β) đo gì (tổng các vòng sau, bằng 4 khi β = 4/5): **không rút ra được (lec04-s07-01)**.
- **r*_{Σ w_q v_q} = Σ w_q r*_{v_q}** (lec04-s07-01): PageRank với phân phối trộn bằng tổ hợp các véc-tơ chủ đề với cùng trọng số. Đọc được. Vai trò của "bù chia đều" thì **không rút ra được**.
- **y = x/(1−β²) + (β/(1+β))·(m/n) + 1/(n(1+β))** (lec04-s07-01): biết x là phần từ ngoài và m là số trang hỗ trợ. Có hai chỗ **không rút ra được (lec04-s07-01)**:
  - x/(1−β²) là phần từ ngoài được khuếch đại 25/9 lần;
  - hai số hạng sau là phần dịch chuyển vào trang hỗ trợ và vào trang đích.
  - y_ρ = x_ρ/(1−β²) cho thấy m biến mất. Nhưng vì sao Y giảm từ 0,310 xuống 0,146 (mất phần dịch chuyển, trong khi x_ρ còn lớn hơn x) thì **không rút ra được**.
- **s_i = 1 − ρ_i/r*_i; Σ r*_i s_i = 0** (lec04-s07-01): s đo phần PageRank không đến từ T. Ý này chỉ đoán được từ số liệu ở lec04-s07-04. Hệ quả "luôn có trang s > 0, nên chỉ nghi khi s gần 1" **không rút ra được** vì trang ghi ngược thành "s ≤ 0".
- **h* = N(ψ₁), ψ₁ của LL^T** (lec04-s07-01): N là chia cho số lớn nhất (lec04-s07-03).
  - LL^T đếm gì (số đích chung của hai trang), vì sao cần λ₁ đơn, và tốc độ λ₂/λ₁: **không rút ra được (lec04-s07-01, lec04-s07-02)**.
- **Chi phí 5n+ℓ, 9n+2ℓ, 8n+2ℓ, c(2k−1)** (lec04-s07-02): so sánh được với nhau. Số vòng tốt nhất và xấu nhất thì **không có trên trang**.

**Nhận xét chung:** tôi kể lại được ý đồ, nhưng chưa kể lại được bất kỳ thuật toán nào theo từng bước chỉ từ các trang tổng kết. Các công thức không có nhãn thành phần và không có ví dụ số đi kèm, trừ Y và A.

---

## Kiểm tra trình tự (NT-DSFA-14)

Mạch tổng kết không phải mạch thuật toán, nên không cần đi đủ vòng. Tôi kiểm xem phần này có phản ánh đúng trình tự và giữ đúng các quy ước của tác giả không.

| # | Chỗ lệch | Trang |
|---|---|---|
| L1 | **Thứ tự ngược.** Hai bảng chi tiết (kết quả, thuật toán) đứng trước bản đồ chương. Trình tự chuẩn là bài toán → ý tưởng → thuật toán → tính chất/đánh giá, nên bản đồ (bài toán → thuật toán chính → cải tiến) phải đứng đầu, sau đó mới tới bảng. | lec04-s07-01, -02, -03 |
| L2 | **Đánh giá thiếu.** "Bảng thuật toán" chỉ có chi phí mỗi vòng và bộ nhớ. Thiếu số vòng tốt nhất, xấu nhất và thường gặp (1 / 86 / 21; TrustRank 74; HITS phụ thuộc λ₂/λ₁, ví dụ dừng ở vòng 7). Cũng không nhắc bất biến (r^t là phân phối; h^t = N((LL^T)^t·1)). | lec04-s07-02 |
| L3 | **Tính chất tách khỏi ý tưởng.** Bảng kết quả chỉ có công thức, không có câu trực quan nào. Mạch 2–6 đều có dòng "Trực quan", nhưng tổng kết bỏ hết. | lec04-s07-01 |
| L4 | **Hứa mà không làm.** lec04-s07-00 hứa "nêu giả thiết không được bỏ". Bài tập lec04-s07-04 chỉ hỏi chọn phương pháp, không có tình huống nào mà giả thiết bị vi phạm. | lec04-s07-00, -04 |
| L5 | **Bài tập không nằm cuối mạch.** Trang tài liệu tham khảo đứng sau hai trang bài tập. | lec04-s07-06 |
| L6 | **Trùng tiêu đề.** "Vấn đề trung tâm" lặp nguyên tiêu đề và câu hỏi của lec04-s01-05, trong khi nội dung trang thực chất là bản đồ chương. | lec04-s07-03 |
| ✓ | Không nêu lại ứng dụng (đúng quy ước "ứng dụng nêu một lần ở mạch 1"). Không có mã giả hay đoạn mã. | toàn mạch |

### Sai lệch nội dung so với các mạch trước

- **lec04-s07-01, dòng khối lượng rác:** trang ghi "luôn có trang s ≤ 0". lec04-s05-05 lại nhấn mạnh "luôn có trang s_i > 0, có thể là trang tốt; nghi vấn khi s_i gần 1". Cả hai câu đều đúng khi s ≠ 0, nhưng trang tổng kết giữ câu không dùng được để ra quyết định.
- **Giả thiết của TrustRank nói hai kiểu khác nhau:**
  - lec04-s07-01 ghi "T ngoài cụm" (đúng với lec04-s04-09: T không chứa trang của cụm, nên b = 0);
  - lec04-s07-03 ghi "T không trỏ vào cụm" (là cách ly gần đúng, làm x_ρ nhỏ).
  - Đây là hai giả thiết khác nhau, nhưng sinh viên sẽ tưởng là một.
- **lec04-s07-02, dòng TRUSTRANK:** bảo đảm "thêm trang hỗ trợ không tăng y_ρ" được ghi mà không kèm điều kiện "không nút cụt". lec04-s04-07 đã cho thấy khi có nút cụt, phần bù chia đều vẫn rót điểm vào cụm (Y được 0,120).
- **lec04-s07-01, dòng cụm thao túng:** công thức y (PageRank) và y_ρ (TrustRank) chung một ô, chung một cột giả thiết. Trong khi đó "T ngoài cụm" chỉ cần cho y_ρ.
- **lec04-s07-02, cột "Chi phí mỗi vòng":** dòng TRẢ-LỜI-TRUY-VẤN tính theo truy vấn, không theo vòng. Dòng này cũng thiếu O(c log c) cho bước xếp hạng và chi phí tính trước kK(5n+ℓ).

### Vấn đề trình bày

- lec04-s07-01 và lec04-s07-02 **trùng nhau nhiều**: ghép véc-tơ, y_ρ, Σ r*s = 0 và h* = N(ψ₁) đều xuất hiện ở cả hai bảng.
- Ô công thức ở lec04-s07-01 bị ngắt dòng xấu ("Y:" ở cuối dòng, "0,310 → 0,146" ở dòng sau; r*_v trong cột đầu cũng rơi xuống dòng riêng).
- lec04-s07-04 và lec04-s07-05 bỏ trống khoảng nửa trang, không có hình.
- Cột "Danh sách" ở lec04-s07-04 có tên không rõ nghĩa.
- Tình huống "chủ đề «thể thao»" chỉ có một chủ đề, nên không cần ghép (chỉ cần tra R[q]).
- Các câu ở lec04-s07-05 không nói rõ đồ thị nào và không có đáp án hay chỗ tra căn cứ.
- Tài liệu ở lec04-s07-06 ghi tên rút gọn ("WTF.", "Pixie.", "Authoritative Sources."), khó tra cứu.

---

## Đề xuất

### Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 7 = **71 trang** (mạch 8 là bài tập trên lớp). Như vậy chỉ còn dư 1 trang so với trần 72. Đề xuất dưới đây **giữ nguyên 7 trang**: thêm 1 trang mới và gộp 2 bảng thành 1.

| Vị trí mới | Nội dung | Nguồn |
|---|---|---|
| lec04-s07-00 | Trang mở mạch. Sửa dòng mục lục: bản đồ · một công thức · bảng tổng kết · chọn phương pháp · tự kiểm tra | giữ, sửa |
| lec04-s07-01 | Bản đồ chương (Đề xuất 1) | chuyển từ lec04-s07-03 |
| lec04-s07-02 | **Mới:** "Một công thức, đổi nơi dịch chuyển" (Đề xuất 2) | trang thêm |
| lec04-s07-03 | Bảng tổng kết gộp (Đề xuất 3) | **gộp** lec04-s07-01 và lec04-s07-02 cũ |
| lec04-s07-04 | Tài liệu tham khảo (Đề xuất 6) | chuyển từ lec04-s07-06, sửa L5 |
| lec04-s07-05 | Chọn phương pháp, có bẫy giả thiết (Đề xuất 4) | sửa lec04-s07-04 cũ |
| lec04-s07-06 | Tự kiểm tra, có đáp án hiện theo lượt bấm (Đề xuất 5) | sửa lec04-s07-05 cũ |

### Đề xuất 1: Bản đồ đứng đầu, mỗi ô nói được thuật toán chạy thế nào (lec04-s07-03 → vị trí -01)

- **Tiêu đề mới:** "Bản đồ chương: đổi nơi dịch chuyển, hoặc tách hai vai trò" (lấy câu dẫn của lec04-s01-01, bỏ chỗ trùng với lec04-s01-05).
- **Hiện dần 4 lượt bấm:**
  - bấm 1: ô PageRank chung;
  - bấm 2: cột Theo chủ đề;
  - bấm 3: cột Liên kết rác;
  - bấm 4: cột Hai vai trò.
- **Thêm vào mỗi ô thuật toán một dòng lời "mỗi vòng":**
  - **PageRank theo chủ đề:** "chia điểm theo liên kết · bù nút cụt chia đều · (1−β) về S, mỗi trang 1/|S|";
  - **TrustRank:** "như trái, S ← T";
  - **HITS** (dùng khoảng trống đang có giữa "h, a tính lẫn nhau" và "h: trung tâm"): "① a_j ← cộng h của trang trỏ vào j · ② h_i ← cộng a của trang i trỏ tới · ③ chia cho max · không dịch chuyển";
  - **Ghép:** "g_i = Σ w_q·R[q][i] trên ứng viên, rồi xếp";
  - **Khối lượng rác:** "s gần 1: nghi; luôn có trang s > 0".
- **Thêm một hàng "đầu ra"** ngay trên hàng giả thiết: "một véc-tơ r*_v" · "ρ, rồi s" · "hai véc-tơ h, a".
- **Mỗi ô giả thiết thêm một nhãn đỏ nhỏ "bỏ thì:"**, dùng phản ví dụ đã có ở các mạch trước:
  - cột trái: "bù theo v: điểm A 3/10 → 18/47";
  - cột giữa: tách làm hai dòng, "T không chứa trang cụm" (cho công thức y_ρ) và "trang T ít trỏ vào cụm"; nhãn "T = {C}: ρ_Y = 0,284, cao nhất";
  - cột phải: "λ₁ kép (A→B, C→D): giới hạn tùy h⁰".
- **Lợi ích:** sinh viên tự kể được từng bước của thuật toán và hậu quả khi bỏ giả thiết. Điều này giải quyết phần lớn các chỗ "không rút ra được" ở mục 2 và sửa L1, L4, L6.

### Đề xuất 2 (trang mới, lec04-s07-02): "Một công thức, đổi véc-tơ dịch chuyển"

- **Đầu trang:** công thức F_v(r)_i = β·(Σ_{j→i} r_j/d_j + δ(r)/n) + (1−β)·v_i. Số hạng (1−β)·v_i tô màu và gắn nhãn "chỉ chỗ này đổi".
- **Hình small multiples, 5 ô hiện theo 5 lượt bấm,** mỗi ô là đồ thị bốn trang thu nhỏ: mũi tên dịch chuyển nét đứt, dưới là bốn cột điểm A, B, C, D.
  1. **v = u** (mũi tên tới cả 4 trang): A 0,321; B = C = D 0,226.
  2. **v = v_{B,D}:** 0,257; 0,281; 0,181; 0,281. Nhãn: "B, D vượt C".
  3. **v = v_{C}:** 0,343; 0,152; 0,352; 0,152.
  4. **v = ½v_C + ½v_{B,D}:** 0,300; 0,217; 0,267; 0,217. Nhãn: "= trung bình cột 2 và 3; A đứng đầu dù không đứng đầu chủ đề nào".
  5. **Đồ thị bảy trang, v = v_T với T = {B, D}:** thanh xếp chồng của Y.
     - Bên trái là PageRank 0,310 = 0,104 (từ ngoài, gạch chéo) + 0,127 (dịch chuyển vào trang hỗ trợ, chấm) + 0,079 (dịch chuyển vào đích, nền nhạt).
     - Bên phải là TrustRank 0,146: chỉ còn phần gạch chéo, và phần này *dài hơn* vì x_ρ = 0,052 > x = 0,037.
     - Nhãn: "mất hai phần dịch chuyển → m không còn tác dụng".
- **Chân trang:** "HITS: bỏ hẳn dịch chuyển, tách mỗi trang thành hai điểm" (trỏ sang cột phải của bản đồ).
- **Lợi ích:** nối mọi công thức ở mục 3 với số liệu sinh viên đã tính tay. Trang này cũng giải thích bằng hình ba số hạng của y và lý do 0,310 → 0,146 (hiện đang "không rút ra được").

### Đề xuất 3: Gộp hai bảng thành một bảng theo cột của bản đồ (lec04-s07-01 + lec04-s07-02 → vị trí -03)

- **Năm dòng**, mỗi dòng một thuật toán, nền tô theo màu cột của bản đồ (xanh, cam, lục).
- **Các cột:** Thuật toán | Bảo đảm (một công thức và một câu lời) | Giả thiết | Mỗi vòng; bộ nhớ | Số vòng (tốt nhất / xấu nhất / ví dụ).
- **Sửa nội dung:**
  - **PageRank theo chủ đề:** "‖r^{t+1} − r*‖ ≤ 4Δ_t khi β = 4/5: đo được thay đổi thì biết sai số". Số vòng: 1 / 86 / 21.
  - **TRẢ-LỜI-TRUY-VẤN:** "không lặp". Chi phí: c(2k−1) + O(c log c) mỗi truy vấn, cộng tính trước kK(5n+ℓ); bộ nhớ 8kn.
  - **TrustRank:** "y_ρ = x_ρ/(1−β²): không phụ thuộc m", giả thiết "không nút cụt, T không chứa trang cụm". Số vòng: 1 / 86 / 74.
  - **Khối lượng rác:** "Σ r*s = 0 ⇒ luôn có trang s > 0, có thể là trang tốt → chỉ nghi khi s gần 1 (Y 0,53; P 0,62)". Không lặp riêng, gọi lại hai thuật toán trên.
  - **HITS:** "h* = N(ψ₁), ψ₁ của LL^T (đếm đích chung); sai số giảm λ₂/λ₁ mỗi vòng, không có cận từ Δ". Ví dụ dừng ở vòng 7 (τ = 10⁻³).
- **Bỏ:** công thức y đầy đủ (đã có hình ở Đề xuất 2) và dòng chú thích «cộng».
- **Kết quả:** sửa L2 và L3, đồng thời sửa mâu thuẫn "s ≤ 0" và "T ngoài cụm / T không trỏ vào cụm".

### Đề xuất 4: Chọn phương pháp, có bẫy giả thiết (lec04-s07-04 → vị trí -05)

- **Đổi tiêu đề cột** "Danh sách" thành "Nhu cầu (đầu ra cần có)".
- **Đổi câu hỏi** thành: "Chọn phương pháp, đầu ra, và giả thiết phải kiểm".
- **Năm tình huống**, mỗi lượt bấm hiện một lời giải và tô sáng cột tương ứng trên bản đồ thu nhỏ ở góc trang:
  1. Người vừa xem trang thể thao và động vật (w = ½, ½), cần xếp 1000 ứng viên → ghép, g; 31 000 ≪ 1,3·10¹².
  2. Như trên, nhưng hệ thống bù nút cụt theo v → **không ghép đúng được** (3/10 so với 18/47) → phải đổi sang bù chia đều.
  3. Lập danh sách cho người kiểm rà soát → khối lượng rác. Không dùng ngưỡng TrustRank vì ρ_Y ≈ ρ_A; s_Y = 0,53, s_A = −0,40.
  4. Định đưa một diễn đàn có ô bình luận vào T → **vi phạm cách ly**: T = {C} cho ρ_Y = 0,284, cao nhất.
  5. Cần trang tổng hợp cho truy vấn → HITS, h; cần trang nội dung → a. Kiểm λ₁ đơn.
- Không nêu lại tên hệ thống ứng dụng, để giữ quy ước của mạch 1.

### Đề xuất 5: Tự kiểm tra rõ đề, có căn cứ (lec04-s07-05 → vị trí -06)

- **Câu 1:** "Đồ thị bảy trang, S = {B, D}: Y được bao nhiêu điểm, trùng với số nào đã gặp?" Đáp án hiện khi bấm: 0,146 = ρ_Y, vì TrustRank là PageRank theo chủ đề với S = T.
- **Câu 2:** ghi rõ "đồ thị bảy trang, T = {B}". Đáp án là gợi ý hướng làm: chạy lại TRUSTRANK, so ngưỡng ρ và ngưỡng s > 0 như ở mạch 5.
- **Câu 3:** "Hai tập tin cậy, n = 10⁹, ℓ = 10¹⁰, K = 86: dùng chung r* tiết kiệm bao nhiêu?" Đáp án khi bấm: K(4n+ℓ) ≈ 1,2·10¹² phép toán.
- **Dòng cuối mỗi câu:** "căn cứ: trang …" (mã trang ở mạch 4–5).
- Dùng phần trống nửa dưới trang cho một thẻ nhỏ "bất biến cần nhớ": r^t luôn là phân phối; h^t = N((LL^T)^t·1).

### Đề xuất 6: Tài liệu tham khảo ghi đủ tên (lec04-s07-06 → vị trí -04)

- Ghi đủ tên bài:
  - "Combating Web Spam with TrustRank" (VLDB 2004);
  - "Link Spam Detection Based on Mass Estimation" (VLDB 2006);
  - "Authoritative Sources in a Hyperlinked Environment" (J. ACM 1999);
  - "WTF: The Who to Follow Service at Twitter" (WWW 2013);
  - "Pixie: A System for Recommending 3+ Billion Items to 200+ Million Users in Real-Time" (WWW 2018).
- Chuyển trang này lên trước hai trang bài tập để bài tập nằm cuối mạch (sửa L5).

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 5,0 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 6,0 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 7,0 |

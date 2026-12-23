# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 8 trang (lec03-s06-00, lec03-s06-01, lec03-s06-02, lec03-s06-03, lec03-s06-04, lec03-s06-05, lec03-s06-06, lec03-s06-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec03-s06-00, lec03-s06-01, lec03-s06-02, lec03-s06-03, lec03-s06-04, lec03-s06-05, lec03-s06-06, lec03-s06-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 6 "Tổng kết" (lec03-s06-00 … lec03-s06-07), bản sau chỉnh sửa: nhận xét

## Kể lại như sinh viên

*Phần này chỉ dựa vào ảnh và chữ trên 8 trang của mạch 6. Sinh viên đã học mạch 1–5, nhưng chỗ nào trang của mạch này không tự kể lại được thì ghi rõ.*

### 1. Ý đồ của phần này

Bài trả lời hai câu hỏi ở lec03-s06-01. Thứ nhất, chỉ dựa vào liên kết thì chấm điểm một tỷ trang thế nào. Thứ hai, tính các điểm đó thế nào khi một máy không chứa nổi đồ thị (n = 10⁹ trang, m = 10¹⁰ cạnh). Câu trả lời có ba ý:
- Điểm PageRank là điểm cố định duy nhất của vòng chia điểm có dịch chuyển.
- Cận sai số bảo đảm đạt ε = 10⁻⁸ sau 118 vòng.
- Mỗi vòng tính theo hàng khối với k = 5, tức 5 tác vụ. Mỗi tác vụ cần 3,3·10⁹ byte, dưới B_max, và lượng byte gửi vào Reduce (H) nhỏ hơn cách k² khối 5 lần.

Phần này đi theo thứ tự: câu hỏi kèm hình trả lời (s06-01), bảng kết quả toán (s06-02), bảng thuật toán chấm điểm (s06-03), bảng thuật toán tính một vòng (s06-04), bảng tính đúng và chi phí (s06-05), câu hỏi tự kiểm tra (s06-06), tài liệu (s06-07).

Ý đồ giờ kể lại được, tốt hơn hẳn bản trước. Còn hai chỗ hổng:
- Trang dùng hai con số cho cùng một việc. s06-01 ghi "118 vòng, mọi đồ thị", còn s06-05 ghi "theo τ: không quá 129 vòng". Sinh viên không biết con số nào là số vòng phải chạy, và vì sao lại có hai số: **không rút ra được từ trang chiếu (lec03-s06-01, lec03-s06-05)**.
- Nhãn "dừng theo τ, bốn trang: 23" ở s06-01 mâu thuẫn với điều đã học ở lec03-s03-12: "Bốn trang: dừng vòng 21". Số 23 ứng với β = 0,85, số 21 ứng với β = 4/5, nhưng trang không nói vậy: **không rút ra được từ trang chiếu (lec03-s06-01)**.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Chạy thế nào, kể bằng lời | Vì sao giải được, khác cách trước ở đâu | Chỗ không kể lại được |
|---|---|---|---|---|
| Phép lặp lũy thừa (s06-03, s06-05) | Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới, rồi lặp lại. | Hình s06-01 có nhãn "÷3" cạnh A, ký hiệu zᵢ ở s06-02 cho thấy mỗi trang nhận tổng các phần gửi tới. Thuật toán dừng khi độ thay đổi ≤ τ hoặc hết K vòng (s06-05 ghi "hết K vòng"). | Đây là cách gốc. Nó hỏng trên ba loại đồ thị: có nút cụt, có bẫy, có chu kỳ. | Điểm xuất phát (chia đều 1/n) và nghĩa của Δₜ không có trên trang. Mỗi kiểu hỏng trông thế nào (rò, hút, dao động) cũng không có; chỉ chữ "rò" xuất hiện ở Kết luận. **Không rút ra được từ trang chiếu (lec03-s06-03)**. |
| Bù nút cụt (s06-03, s06-02) | Điểm ở nút cụt được chia đều cho mọi trang. | Ký hiệu "M̄: M₀ có cột cụt thay bằng u" cho thấy nút cụt chia đều điểm của nó. | Tổng điểm giữ bằng 1. Bẫy và chu kỳ vẫn hỏng. Cách này thêm 2n phép toán so với lặp gốc. | Trang không định nghĩa δ (tổng điểm đang nằm ở nút cụt), dù δ có trong c và trong dòng 4 của s06-02. Cũng không nói vì sao 4n chứ không phải 2n. **Không rút ra được từ trang chiếu (lec03-s06-02, lec03-s06-03)**. |
| PageRank (s06-01, s06-02, s06-03) | Với xác suất 1−β, người lướt dịch chuyển tới một trang chọn đều. | Mỗi trang giữ phần β của điểm nhận theo liên kết, phần 1−β được chia đều. Trên bốn trang, A được 27/84, B, C, D mỗi trang 19/84. | Thuật toán có đúng một điểm cố định vì F co với hệ số β. Sai số ≤ 2βᵗ. Bẫy C chỉ còn giữ 64%. | Vì sao F co thì trang không nói, nhưng mạch tổng kết chấp nhận được. Con số "64%" không cho biết là của cái gì và so với gì (95/148, so với gần 1 khi không dịch chuyển). Các vạch tím nét đứt ở bốn góc s06-01 không có đích, nên dễ đọc thành "điểm rò ra ngoài", giống mũi tên rò ở lec03-s03-01. |
| Một vòng MapReduce (s06-04) | Mỗi tác vụ giữ cả véc-tơ r. | Mỗi cạnh phát một cặp. Mỗi trang có thêm cặp (i, 0). Cuối cùng tính β·zᵢ + c (s06-02). | Kết quả đúng là F(r), nhưng 16n + B_buf vượt B_max. | Ai cộng các cặp (Combine) và ai tính βz + c (Reduce) thì trang không nói. Số 16n gồm những gì và q là gì cũng không có. **Không rút ra được từ trang chiếu (lec03-s06-04)**. |
| k² khối (s06-04, s06-01) | Chia trang thành k đoạn; mỗi tác vụ giữ một khối và một đoạn r. | Lưới 5×5 tô một ô: một tác vụ. Có 25 tác vụ. | Bộ nhớ chia cho k. Đổi lại, một trang có thể nhận tới k cặp. | Trang không định nghĩa M_ab. Vì sao q ≤ kn (mỗi trang nhận cặp từ k khối trên hàng của nó) cũng không có. **Không rút ra được từ trang chiếu (lec03-s06-04)**. |
| Hàng khối (s06-04, s06-05, s06-01) | Một tác vụ cộng xong cả một hàng khối. | Lưới tô cả một hàng: 5 tác vụ. Kết luận ghi "đọc r k lần". | H = 12n, bằng 1/5 của k² khối (thanh xanh ở s06-01). Đổi lại chỉ có k tác vụ. | Trang không tả cơ chế giữ z_a rồi thay lần lượt từng r_b. V_b ở s06-05 không được định nghĩa. **Không rút ra được từ trang chiếu (lec03-s06-04, lec03-s06-05)**. |

### 3. Công thức chính

- **Σᵢ(M₀r)ᵢ = Σⱼrⱼ** (s06-02): tổng điểm sau một vòng bằng tổng trước đó khi mọi trang có liên kết ra, vì mỗi cột có tổng 1. Kể lại được.
- **F(r) = βM̄r + (1−β)u** (s06-02): phần β đi theo liên kết (đã bù nút cụt), phần 1−β chia đều. Kể lại được nhờ dòng Ký hiệu.
- **‖rᵗ − r\*‖₁ ≤ 2βᵗ** (s06-02, s06-05, hình s06-01): số 2 là khoảng cách lớn nhất lúc đầu (nhãn "≤ 2: xa nhất"), βᵗ là co β mỗi vòng. Kể lại được. Trang không gọi tên r\* và ‖·‖₁, nhưng sinh viên đã biết từ mạch 1–3.
- **‖r^{t+1} − r\*‖₁ ≤ β/(1−β)·Δₜ** và **τ ≤ (1−β)ε/β** (s06-02): Δₜ đo được và chặn sai số mà ta không biết. Đặt vế phải ≤ ε thì ra τ. Nghĩa của Δₜ (độ thay đổi giữa hai vòng) không có trên trang: **không rút ra được từ trang chiếu (lec03-s06-02)**.
- **F(r)ᵢ = βzᵢ + c, c = ((1−β) + βδ)/n** (s06-02): zᵢ là phần trang i nhận theo liên kết, c là phần chung mọi trang cùng nhận. Thiếu định nghĩa δ.
- **16n/k + B_buf ≤ B_max ⇒ k ≥ 4,1** (s06-01): công thức này nay đã có trên hình (bản trước thiếu). Số 16 = 8 byte × hai mảng (r và mảng tổng) thì vẫn **không rút ra được từ trang chiếu (lec03-s06-01, lec03-s06-04)**.
- **H = 12q, q ≤ min(kn, n+m)**; **H = 12n** (s06-04): 12 là số byte của một cặp. q không được định nghĩa.
- **2n + m, 4n + m** (s06-03): từng số hạng đếm việc gì (đặt 0, cộng theo cạnh, đo Δ, tính δ, bù) thì không có trên trang.
- **129 vòng** (s06-05): **không rút ra được từ trang chiếu**. Con số đúng, lấy từ Δₜ ≤ 2β^{t+1} ≤ τ với β = 0,85, ε = 10⁻⁸, nhưng chưa bao giờ xuất hiện trong mạch 3.
- **× 118 vòng: 1,4·10¹²** (s06-01): bằng 1,2·10¹⁰ × 118. Kể lại được.

**Cần sửa trước hết:**
1. Nối 118 với 129 (s06-01, s06-05), và ghi β cho số 23 (s06-01).
2. Định nghĩa δ, Δₜ (s06-02) và q, M_ab, V_a (s06-04).
3. Vẽ đích "chọn đều" cho các vạch dịch chuyển (s06-01).

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| Đưa "Vấn đề trung tâm" lên ngay sau tiêu đề | **Đã làm, tốt** | Thứ tự giờ là câu hỏi → kết quả → thuật toán → đánh giá → tự kiểm tra. |
| Ô "chấm": "÷3" cạnh A, dịch chuyển từ cả bốn trang, 27/84 | **Đã làm phần lớn** | "÷3" và 27/84, 19/84 ổn. Vạch dịch chuyển đã ra từ cả bốn trang nhưng không có đích "chọn đều", nên dễ đọc thành rò. Chưa có chú "nghiệm của r = F(r), tổng 84/84". Nhãn "ví dụ: β = 4/5" và "khi 0 < β < 1" tốt. |
| Ô "số vòng": tên trục, nhãn ε, bỏ chấm rỗng trên đường cận | **Đã làm phần lớn** | Có "cận sai số (log)", "ε = 10⁻⁸", "β = 0,85"; chấm rỗng đã bỏ. Nhãn mới "bốn trang: 23" thì gây xung đột với số 21 ở mạch 3 (đã nêu ở trên). |
| Ô "tính": hai lưới 5×5, k = 5, thanh H, bất đẳng thức chọn k | **Đã làm, nội dung tốt** | Giờ thấy được vì sao chọn hàng khối. Còn lỗi dàn trang (xem s06-01 bên dưới). |
| Ô "tính": chia lượt bấm 1–4 | **Chưa rõ / có lẽ chưa** | `mach.md` không có ⟨bấm⟩ nào cho s06-01. Hình có ba lớp, nhưng không thấy ba ô hiện dần. |
| s06-00: "không quá 118 vòng (β = 0,85)" | **Làm khác** | Câu tiêu đề bỏ hẳn số vòng, dù dòng từ khóa vẫn ghi "số vòng". Chấp nhận được. |
| Thêm cột "Vì sao" và định nghĩa M̄, u, ε | **Đã làm, tốt** (s06-02) | Thiếu δ và Δₜ. Lý do ở dòng 4 ("mỗi cạnh một cặp") hơi cụt. |
| Tách "Bảo đảm" và "Còn hỏng" | **Chưa** (s06-03) | Vẫn ghi "Bảo đảm: hỏng: …". |
| Thống nhất từ "dịch chuyển" | **Đã làm** | |
| Đơn vị cột chi phí ("phép toán/vòng") | **Đã làm** | Bộ nhớ 16n byte của nửa chấm điểm vẫn vắng. |
| "64%" → "95/148 ≈ 64% (không dịch chuyển: → 1)" | **Một phần** | Chỉ thêm "(β = 4/5)". |
| Lưới tình trạng 3×3 (thuật toán × đồ thị hỏng) | **Chưa** | s06-03 vẫn là bảng chữ, khoảng 40% trang trống. |
| s06-04: bỏ "Bảo đảm" lặp; ghi đúng H = 12q, q ≤ min(kn, n+m); định nghĩa B_buf; câu đánh đổi I | **Đã làm** | Giờ khớp với lec03-s05-05. |
| s06-04: sửa lỗi ngắt dòng "12(n + / m)" | **Chưa** | Vẫn ngắt, và thêm một chỗ "q ≤ / min(…)". |
| s06-04: cột I, cột bốn trang và tỷ trang, chuỗi mũi tên cải tiến | **Chưa** | Kết luận nói "I tăng" nhưng bảng không có cột I. |
| s06-04: điều kiện "Combine chỉ cộng" | **Chưa** | |
| Trang mới "Tính đúng và chi phí" | **Đã làm** (s06-05) | Chưa đủ: thiếu "cách giữ", thiếu cột điển hình hoặc trung bình, thiếu dòng k² khối. Cột tốt nhất và xấu nhất trộn đơn vị (xem bên dưới). |
| Chuyển 03.12(b) sang mạch 7 và sửa đề | **Đã làm, tốt** | lec03-s07-12/13 đã ghi cách chia đoạn, có (i, 0) ở ô chéo và câu "I tăng". |
| Đáp án theo lượt bấm cho câu tự kiểm tra; thêm câu về nửa "tính" | **Đã làm** | Có câu 3 về k. Chưa có câu về H. Đáp án cụt, không kèm một dòng tính. |

Tóm lại, 10 trên khoảng 17 đề xuất đã làm tốt hoặc gần đủ. Những việc còn tồn đọng đều thuộc phần trực quan: lưới tình trạng, chuỗi cải tiến, lượt bấm, sửa dàn trang.

---

## Nhận xét từng trang (bản hiện tại)

**lec03-s06-00.** Câu tóm tắt gọn. "Điểm cố định duy nhất" là điểm cố định của cái gì thì câu không nói. Có thể thêm "của một vòng có dịch chuyển". Việc này không bắt buộc.

**lec03-s06-01.** Đây là trang mạnh nhất của mạch. Còn các lỗi sau:
- *Dàn trang ô "tính":*
  - Số mũ "10¹⁰" của "MapReduce 1,6·10¹⁰" bị viền đứt cắt.
  - Số mũ của "k² khối: H ≤ 6·10¹⁰" đè lên viền.
  - Chỉ số "max" của "B_max = 4·10⁹" rơi xuống dòng dưới và chạm "16n/k + B_buf".
  - "k ≥ 4,1" đứng lẻ loi ở mép phải, xa bất đẳng thức của nó.
- *Hai thang ngầm:* thanh bộ nhớ và thanh H dùng hai tỷ lệ khác nhau. Hộp 1,6·10¹⁰ (bộ nhớ) dài gần bằng hộp 6·10¹⁰ (H). Sinh viên sẽ so nhầm độ dài giữa hai nhóm.
- *Ô "chấm":* bốn vạch tím nét đứt chĩa ra ngoài, không có đích. Ở lec03-s03-01, mũi tên nét đứt ra khỏi C nghĩa là "mất 1/4". Ở đây cùng kiểu nét lại nghĩa là "dịch chuyển".
- *Ô "số vòng":* xem các mục "118/129" và "23/21" ở phần trên.
- *Lượt bấm:* không thấy dấu ⟨bấm⟩. Ba ô hiện cùng lúc là quá tải cho trang mở đầu.

**lec03-s06-02.**
- Thiếu δ và Δₜ trong dòng Ký hiệu.
- Dòng 1 ghi giả thiết "mọi dⱼ > 0" nhưng không nói M̄ và F giữ tổng 1 mà không cần giả thiết này. Đó lại chính là lý do có phép bù.
- Cột "Vì sao" của dòng 4 nên ghi "mỗi cạnh j → i phát đúng một cặp rⱼ/dⱼ; Combine chỉ cộng". Cột giả thiết nên thêm "Combine chỉ cộng" (lec03-s04-08).
- Bảng không có số liệu bốn trang nào, nên ví dụ chạy suốt bài không được nối với công thức.

**lec03-s06-03.**
- Cột "Đầu vào" lặp "G, τ, K" ba lần, gần như không mang thông tin.
- Cột "Bảo đảm" chứa cả điều hỏng.
- "64%" không rõ nghĩa.
- Không có số liệu ví dụ; khoảng 40% trang trống. Chuỗi "lặp → bù → dịch chuyển" chỉ hiện ra qua một câu Kết luận.

**lec03-s06-04.**
- Hai lỗi ngắt dòng giữa biểu thức.
- q, M_ab, V_a chưa định nghĩa.
- Cột "Bảo đảm" của MapReduce ghi "tác vụ giữ cả r", đó là giả thiết hay giới hạn chứ không phải bảo đảm.
- Kết luận nhắc I nhưng bảng không có cột I.
- Cột "Đầu vào" trộn đầu vào của cả thuật toán (L, r, β) với đầu vào của một tác vụ (M_ab, r_b).

**lec03-s06-05.**
- *Gán bất biến sai chỗ:* "r′ᵢ: tổng trên cạnh đã xét" là bất biến của MỘT-VÒNG (lec03-s02-08), không phải của LẶP-LŨY-THỪA.
- *Trộn đơn vị:* cột "Tốt nhất/Xấu nhất" ghi số vòng ở hai dòng đầu, byte H ở dòng 3. Dòng 4 thì tốt nhất là H, còn xấu nhất là thời gian Map. Thực ra H của hàng khối luôn bằng 12n, nên không có tốt nhất hay xấu nhất về H.
- *Thiếu:* cột trung bình hoặc điển hình (NT-DSFA-14), "cách giữ" bất biến, các dòng MỘT-VÒNG-BÙ, MỘT-VÒNG-DỊCH-CHUYỂN và MỘT-VÒNG-THEO-KHỐI.
- *Không thống nhất tên:* trang này dùng tên hàm in hoa, còn s06-03 và s06-04 dùng tên thường ("bù nút cụt", "k² khối").
- *Số 129:* xem phần trên.

**lec03-s06-06.**
- Câu 2 mơ hồ: "số vòng" theo cận 2βᵗ là 138, còn theo phép thử Δ ≤ τ sẽ nhiều hơn (cùng kiểu với 118 và 129). Nên ghi rõ "theo cận 2βᵗ".
- Đáp án chỉ có một con số. Nên thêm một dòng tính, ví dụ "2·0,9ᵗ ≤ 10⁻⁶ ⇒ t ≥ 137,7" hoặc "16·10⁹/k + 10⁸ ≤ 4·10⁹ ⇒ k ≥ 4,1".
- Chưa có câu về H.

**lec03-s06-07.** Ổn. Dòng "Bài 04: …" sát chân trang. Tên NetworkX, Neo4j… ở đây chỉ là trích nguồn, không phải nêu lại ứng dụng, nên đúng quy tắc.

---

## Đối chiếu trình tự (NT-DSFA-14)

Mạch tổng kết không giới thiệu thuật toán mới. Tôi đối chiếu vai trò ôn lại của nó với khung chuẩn:

1. **Đã khớp:** bài toán (s06-01) → tính chất (s06-02) → thuật toán (s06-03, s06-04) → đánh giá (s06-05) → bài tập (s06-06). Lỗi "câu trả lời đứng trước câu hỏi" của bản trước đã được sửa.
2. **Lệch: hình không hiện dần theo lượt bấm** ở s06-01, trang duy nhất có hình.
3. **Lệch: phần đánh giá chưa đủ** (s06-05):
   - thiếu cách giữ bất biến;
   - thiếu trường hợp trung bình hoặc điển hình (bốn trang 21 vòng; web cỡ 50 vòng, lec03-s01-13);
   - bộ nhớ của nửa chấm điểm (16n byte) không có ở đâu;
   - thiếu dòng cho k² khối và các hàm vòng (bù, dịch chuyển).
4. **Lệch: chuỗi cải tiến chỉ hiện ngầm.** "Bước sau sửa lỗi gì của bước trước" chỉ nằm trong hai câu Kết luận (s06-03, s06-04). Không có hình hay mũi tên nào cho thấy chuỗi này.
5. **Lệch: thiếu ví dụ trong các bảng.** Ví dụ bốn trang chỉ có ở s06-01; các bảng s06-02 đến s06-05 thuần ký hiệu.
6. **Đúng quy tắc:** không có đoạn mã trên trang; ứng dụng không nêu lại.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng gồm mạch 1–6:

| Cách đếm | Mạch 1 | Mạch 2 | Mạch 3 | Mạch 4 | Mạch 5 | Mạch 6 | Tổng |
|---|---|---|---|---|---|---|---|
| Tính trang bìa s01-01 | 13 | 13 | 14 | 12 | 12 | 8 | **72** (đúng trần) |
| Không tính trang bìa | 12 | 13 | 14 | 12 | 12 | 8 | **71** |

Vì có thể đã chạm trần, **mọi đề xuất dưới đây giữ nguyên 8 trang**: chỉ sửa trong trang, không thêm trang.

---

## Đề xuất cụ thể

**1. lec03-s06-01: chia lượt bấm, sửa nhãn và dàn trang (không thêm trang).**
- Lượt 0: hai câu hỏi. Lượt 1: ô "chấm". Lượt 2: ô "số vòng". Lượt 3: lưới và thanh bộ nhớ. Lượt 4: thanh H và dòng "× 118 vòng".
- Ô "chấm":
  - bốn vạch tím đổ về một ô nhỏ "chọn đều: (1−β)/4 mỗi trang", từ ô đó có bốn mũi tên mảnh quay về A, B, C, D;
  - dùng màu tím và đầu mũi tên tròn để phân biệt với mũi tên rò;
  - dưới cột ghi "r = F(r): 27 + 3·19 = 84".
- Ô "số vòng":
  - đổi nhãn thành "bốn trang, β = 0,85: phép thử Δ ≤ τ dừng ở vòng 23 (β = 4/5: 21)";
  - nếu được, vẽ thêm một đường chấm mờ: sai số thật của bốn trang, cắt ε ở khoảng vòng 23;
  - dưới số 118 thêm dòng nhỏ: "cận sai số; phép thử τ có thể cần tới 129".
- Ô "tính":
  - tách hai nhóm thanh, mỗi nhóm có tiêu đề riêng: "bộ nhớ một tác vụ (byte)" và "H một vòng (byte)", kèm chú "thang khác nhau";
  - đặt "k ≥ 4,1 ⇒ k = 5" ngay sau bất đẳng thức;
  - thêm chú nhỏ "16n = r cũ + mảng tổng, 8 byte mỗi số";
  - nới khung viền đứt để số mũ không bị cắt, dời "B_max = 4·10⁹" lên cạnh vạch đứt.

**2. lec03-s06-02: đủ ký hiệu, thêm cột ví dụ.**
- Ký hiệu thêm: "δ: tổng điểm ở nút cụt; Δₜ = ‖r^{t+1} − rᵗ‖₁ (đo được); r\*: điểm cố định".
- Thêm cột thứ năm "Bốn trang":

  | Dòng | Ví dụ bốn trang |
  |---|---|
  | tổng 1 | 3/8 + 3·5/24 = 1 |
  | duy nhất | r\* = (27, 19, 19, 19)/84 |
  | dừng theo τ | β = 4/5: dừng vòng 21, cận cho 86 |
  | một vòng | F(u)_A = 4/5·3/8 + 1/20 = 7/20 |

  Muốn đủ chỗ thì rút cột "Giả thiết" về ký hiệu ngắn.
- Dòng 4: cột "Vì sao" ghi "mỗi cạnh j → i đúng một cặp rⱼ/dⱼ"; cột giả thiết thêm "Combine chỉ cộng".
- Dòng 1: thêm chú "M̄ và F giữ tổng 1 không cần giả thiết này".

**3. lec03-s06-03: thay bảng chữ bằng lưới tình trạng 3×3 (không thêm trang).**
- Hàng là ba thuật toán, cột là ba đồ thị hỏng: C cụt, bẫy C, đường. Mỗi ô có ✓ hoặc ✗ kèm một số đã học:

  | Thuật toán | C cụt | Bẫy C | Đường |
  |---|---|---|---|
  | Lặp lũy thừa | ✗ tổng còn 19/48 sau 3 vòng (rò) | ✗ C → 1 (hút) | ✗ B dao động 1/3 ↔ 2/3 |
  | Bù nút cụt | ✓ (3, 4, 4, 4)/15 | ✗ | ✗ |
  | PageRank, β = 4/5 | ✓ (15, 19, 19, 19)/72 | ✓ C = 95/148 ≈ 64% | ✓ (7, 13, 7)/27 |

- Giữa các hàng có mũi tên ghi phép sửa: "+δ/n cho mọi trang", rồi "×β, +(1−β)/n".
- Cột phải "phép toán/vòng" kèm phân rã: 2n + m = đặt 0 (n) + cộng (m) + đo Δ (n); 4n + m thêm δ (n) và bù (n). Ghi chung "bộ nhớ 16n byte".
- Mỗi lượt bấm hiện một hàng. Bỏ cột "Đầu vào".

**4. lec03-s06-04: sửa dàn trang và nối với ví dụ.**
- Bỏ cột "Đầu vào", thay bằng cột "Một tác vụ giữ": cả r / M_ab, r_b / một hàng M_a·, z_a, lần lượt r_b.
- Tách "Chi phí" thành ba cột: "Bộ nhớ", "I", "H". Như vậy hết lỗi ngắt dòng.
- Thêm cột "bốn trang (I; H)": 112; 96 / 152; 96 / 152; 48.
- Ký hiệu chân trang: "q: số khóa phân biệt gửi đi, cộng qua các tác vụ; V_a: đoạn a; M_ab: cạnh từ V_b tới V_a".
- Đầu bảng thêm chuỗi mũi tên: "MapReduce → *chia r và các tổng thành k đoạn* → k² khối → *một tác vụ cộng xong cả hàng* → hàng khối".

**5. lec03-s06-05: đủ khung đánh giá.**
- Đổi tên cột thành "Bất biến và cách giữ | Tốt nhất | Xấu nhất | Điển hình", và ghi đơn vị trong từng ô.
- Gợi ý nội dung:

  | Thuật toán | Bất biến và cách giữ | Tốt nhất | Xấu nhất | Điển hình |
  |---|---|---|---|---|
  | MỘT-VÒNG (trong LẶP-LŨY-THỪA) | r′ᵢ = tổng cạnh đã xét; chỉ ghi r′, không ghi r | 1 vòng (M₀u = u) | K vòng | bốn trang: 9 vòng |
  | MỘT-VÒNG-DỊCH-CHUYỂN / PAGERANK | t = 0: ≤ 2; mỗi vòng nhân ≤ β | 1 vòng (mọi trang cụt) | cận 118 vòng; phép thử τ ≤ 129 | bốn trang: 21; web cỡ 50 |
  | MỘT-VÒNG-MAPREDUCE | tổng khóa i = (M₀r)ᵢ; Combine chỉ cộng | H = 12n | H = 12(n+m) | bốn trang, 2 tác vụ: 96 |
  | MỘT-VÒNG-THEO-KHỐI (dòng mới) | mỗi cạnh ở đúng một khối | H = 12n (mọi cạnh ở khối chéo) | H = 12·min(kn, n+m) | — |
  | MỘT-VÒNG-THEO-HÀNG-KHỐI | z_i đủ phần từ V₁ … V_b; mỗi M_ab cộng đúng một lần | thời gian Map: hàng khối nhẹ | thời gian Map: hàng khối nặng nhất | H luôn = 12n |

- Thêm một dòng giải thích 129: "Δₜ ≤ 2β^{t+1}; cần ≤ τ = (1−β)ε/β ⇒ ≤ 129 vòng; cận sai số đạt ε sớm hơn (118)".

**6. lec03-s06-06.**
- Câu 2 ghi rõ "theo cận 2βᵗ".
- Mỗi đáp án thêm một dòng tính (đã nêu ở phần nhận xét trang).
- Thêm câu 4: "k = 5: H của k² khối và của hàng khối?" Đáp án: ≤ 6·10¹⁰ và 1,2·10¹⁰, kèm lý do "mỗi trang tới k cặp / đúng 1 cặp".

**7. lec03-s06-07.** Giữ nguyên; giãn khoảng trống phía trên dòng "Bài 04".

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang: còn chỗ hổng 118/129, 23/21, δ, Δₜ, q, M_ab và cơ chế hàng khối. Vì vậy hai tiêu chí đầu chưa được từ 9. Ý 3 còn các công thức 16n, q, 129 không kể lại được, nên "Liên kết ví dụ–toán" cũng dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

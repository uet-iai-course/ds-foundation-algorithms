# Nhận xét của Claude CLI (thay Codex): mạch 3 "Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `9ecd293` cộng thay đổi chưa commit; 14 trang (lec03-s03-00, lec03-s03-01, lec03-s03-02, lec03-s03-03, lec03-s03-04, lec03-s03-05, lec03-s03-06, lec03-s03-07, lec03-s03-08, lec03-s03-09, lec03-s03-10, lec03-s03-11, lec03-s03-12, lec03-s03-13).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bù nút cụt và bước dịch chuyển" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/3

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
# Báo cáo: Mạch 3 — Bù nút cụt và bước dịch chuyển (lec03-s03-00 … lec03-s03-13)

Tôi đã đọc 14 ảnh trang, `mach.md` và `cac-mach-khac.md`. Tôi đã tính tay lại mọi số liệu trên trang: các bảng của s03-03 và s03-08, hình s03-06, ba véc-tơ r* ở s03-09, các số 86, 118 và 21 vòng. Tất cả đều đúng. Lỗi số duy nhất nằm ở **nhãn bị cắt trong hình s03-08** (xem mục C).

---

## A. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở Mạch 2, phép lặp lũy thừa hỏng trên ba đồ thị. Với C cụt, điểm bị mất. Với bẫy C, C hút gần hết điểm. Với đồ thị đường, điểm dao động mãi. Mạch này sửa lần lượt từng chỗ hỏng. Trước hết, điểm ở nút cụt được chia đều cho mọi trang (phép bù), nhờ vậy tổng điểm không mất. Nhưng phép bù không cứu được bẫy và chu kỳ. Vì thế mạch thêm bước "thỉnh thoảng nhảy tới trang bất kỳ". Ánh xạ mới F có đúng một điểm cố định trên mọi đồ thị, và mỗi vòng sai số co lại ít nhất β lần. Do đó số vòng tính được trước: 118 vòng khi β = 0,85, ε = 10⁻⁸. Sinh viên kể được ý này, chủ yếu nhờ trang tiêu đề s03-00 và dải tình trạng ở s03-05 ("C cụt: đã sửa / bẫy C: chưa / đường: chưa").

Chỗ hở: s03-01 vào thẳng định nghĩa, không nhắc lại vì sao cần sửa. Từ "rò" ở s03-00 chưa được định nghĩa: Mạch 2 dùng "mất phần ở C" và "vi phạm nút cụt". Sinh viên phải tự nhớ lại s02-11.

### 2. Các phương pháp

**(a) Bù nút cụt (MỘT-VÒNG-BÙ, s03-01 → s03-04)**
- *Ý tưởng:* người lướt đứng ở trang không có liên kết ra thì chọn đều một trang bất kỳ. Nhờ vậy điểm của trang cụt được chia đều, không bị mất.
- *Kể từng bước:* cộng điểm của mọi trang cụt lại. Chia điểm theo liên kết như Mạch 2. Cộng thêm vào mỗi trang một phần bằng tổng điểm cụt chia cho số trang.
- *Vì sao giải được:* mỗi cột của ma trận mới có tổng 1, nên tổng điểm luôn bằng 1. Bảng s03-03 cho thấy điều này qua ba vòng; hình đặt cạnh các cột "không bù" 3/4, 13/24, 19/48.
- *Khác Mạch 2:* thêm hai lượt quét (tìm tổng cụt, cộng bù), tức 4n+m thay vì 2n+m phép toán. Với bẫy C, phép bù không có tác dụng gì vì không có nút cụt, phần bù bằng 0 (câu hỏi s03-04, hình s03-05).
- Còn thiếu: vì sao Δ chia 4 mỗi vòng và giới hạn (1/5, 4/15, 4/15, 4/15) từ đâu ra: **không rút ra được từ trang chiếu (lec03-s03-03)**.

**(b) PageRank — một vòng có dịch chuyển (MỘT-VÒNG-DỊCH-CHUYỂN, s03-05 → s03-08)**
- *Ý tưởng:* mỗi bước, người lướt đi theo liên kết với xác suất β. Với xác suất 1−β, người lướt nhảy tới một trang chọn đều.
- *Kể từng bước:* tính tổng điểm cụt. Chia điểm theo liên kết, được z. Tính một "phần chung" mọi trang đều nhận: phần dịch chuyển cộng phần bù đã nhân β, chia đều cho n trang. Điểm mới của mỗi trang bằng β lần phần nhận theo liên kết cộng phần chung.
- *Vì sao giải được:* ở bẫy C, khoảng 1 trong 5 bước người lướt thoát khỏi C, nên C không giữ hết điểm. Ở đồ thị đường, một lần nhảy làm mất nhịp chẵn lẻ. Mọi trang nhận ít nhất (1−β)/n. Định lý co (s03-10) bảo đảm hội tụ trên mọi đồ thị.
- *Khác phép bù:* phần theo liên kết nhân β, thêm phần dịch chuyển. Khi β = 1 thì quay về phép bù (s03-07).
- Chưa kể được bằng trực giác **vì sao** thêm dịch chuyển làm phép lặp co lại. "Mỗi trang nhận ≥ (1−β)/n" chỉ giải thích vì sao điểm dương, không giải thích vì sao hội tụ. Sinh viên phải tự biến đổi đại số trên s03-11 để thấy phần (1−β)u triệt tiêu: **không rút ra được trực giác từ trang chiếu (lec03-s03-10, lec03-s03-11)**.
- Bộ nhớ 16n byte trong khi mã giả dùng ba véc-tơ r, z, r': **không rút ra được từ trang chiếu (lec03-s03-07)**.
- Lý do chọn β = 0,85 trong thực tế, và β nhỏ hay lớn thì được gì, mất gì: **không rút ra được từ trang chiếu**. Con số 0,85 chỉ xuất hiện đột ngột ở s03-10 và s03-12.

**(c) Chọn ngưỡng dừng theo sai số mong muốn (hệ quả, s03-12)**
- *Ý tưởng:* từ độ thay đổi Δ đo được, suy ra khoảng cách thật tới r*.
- *Kể:* các bước sau mỗi bước nhỏ đi β lần, nên quãng đường còn lại không quá tổng một cấp số nhân. Muốn sai số ≤ ε thì đặt τ = (1−β)ε/β.
- *Khác Mạch 2:* ở Mạch 2, τ = 10⁻³ chọn tùy ý, không bảo đảm sai số thật.
- Con số "dừng ở vòng 21" (bốn trang): **không rút ra được từ trang chiếu (lec03-s03-12)**. Muốn có nó phải biết Δ giảm theo tỷ số 0,4, mà tỷ số này chỉ suy ra được nếu tự so 1/5 → 2/25 ở s03-08.
- Quan hệ giữa K = 118 và dừng theo τ, cũng như vì sao 118 vòng khác "cỡ 50 vòng" ở s01-12: **không rút ra được từ trang chiếu**.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời (chỉ từ trang) | Trang |
|---|---|---|
| δ = Σ_{j∈D} r_j | tổng điểm đang nằm ở các nút cụt, chính là phần sẽ bị mất nếu không bù | s03-01 ✓ |
| M̄ = M₀ + u·1_Dᵀ | lấy ma trận liên kết, thay cột toàn 0 của trang cụt bằng cột đều 1/n. Kể được nhờ hình "cột C: u"; ký hiệu 1_D chưa được giải thích | s03-01 (hình đủ, ký hiệu thiếu) |
| M̄r = M₀r + δu | (1) phần nhận theo liên kết; (2) tổng điểm cụt chia đều cho mọi trang | s03-01 ✓ |
| F(r)ᵢ = β·Σ r_j/d_j + βδ/n + (1−β)/n | (1) β lần phần nhận theo liên kết; (2) phần bù, cũng nhân β vì chỉ người lướt "đi tiếp" mới gặp nút cụt; (3) phần dịch chuyển, giống nhau ở mọi trang | s03-06 ✓; vì sao (2) có β thì phải suy từ s03-05 |
| c = ((1−β)+βδ)/n | gộp (2) và (3) thành một hằng số chung cho mọi trang | s03-07 ✓ |
| F(r) = βM̄r + (1−β)u | dạng ma trận của F, tổng β·1 + (1−β)·1 = 1 | s03-09: kể được; trang không nối tường minh với dạng thành phần |
| ‖F(x)−F(y)‖₁ ≤ β‖x−y‖₁ | hai véc-tơ bất kỳ, sau một vòng, khoảng cách giữa chúng nhỏ đi ít nhất β lần | s03-10 ✓ |
| ‖rᵗ−r*‖₁ ≤ βᵗ·2 | sai số ban đầu không quá 2, mỗi vòng nhân β | s03-10 ✓ |
| (I−βM̄)r = (1−β)u, khả nghịch | điểm cố định là nghiệm một hệ tuyến tính; hệ thuần nhất chỉ có nghiệm 0 vì ‖v‖ ≤ β‖v‖ | s03-11: bước v = βM̄v bị nén, sinh viên khá mới tự bổ sung được |
| ‖r^{t+1}−r*‖₁ ≤ β/(1−β)·Δ_t | (1) tổng cấp số nhân β+β²+…; (2) Δ đo được | s03-12 ✓; chỉ số Δ_t lệch với cột "vòng" ở s03-08 |
| τ = (1−β)ε/β | đổi sai số mong muốn thành ngưỡng dừng | s03-12 ✓ |
| 4n+m phép toán, 16n byte | n tìm tổng cụt + (2n+m) của Mạch 2 + n cộng bù | s03-02 ✓; 16n: **không rút ra được (s03-07)** |

**Tóm tắt các chỗ cần sửa trước hết** (sinh viên chưa tự kể lại được):
1. Trực giác vì sao dịch chuyển làm F co (s03-10, s03-11).
2. Hình s03-11 không ghi x, y là gì, trên đồ thị nào, cột nào ứng với trang nào.
3. Trục dọc của s03-10 không có tên. Sinh viên không biết vì sao bốn trang co theo 0,4, nhanh hơn β, và vì sao "tốt nhất 1 vòng".
4. Nhãn hình s03-08 bị cắt và mâu thuẫn với bảng.
5. Vòng 21 (s03-12), 118 so với 50 vòng, vai trò của K so với τ.
6. Δ chia 4 và giới hạn (1/5, 4/15, …) ở s03-03.
7. Bảng r* ở s03-09 không ghi β.
8. Bộ nhớ 16n (s03-07); lý do chọn β = 0,85.

---

## B. Đối chiếu trình tự của tác giả (NT-DSFA-14)

Cách xếp vai: **bù nút cụt** là cải tiến của phép lặp lũy thừa, nên đi vòng rút gọn. **PageRank** (MỘT-VÒNG-DỊCH-CHUYỂN) là thuật toán chính, phải đi đủ vòng.

| Bước chuẩn | Bù nút cụt (rút gọn) | PageRank (đủ vòng) | Lệch |
|---|---|---|---|
| Bài toán | ngầm trong s03-01 | không có trang hay khung riêng; "r* = F(r*)" lồng trong s03-06 | **L1**: không có trang mở mạch nêu vấn đề (ba đồ thị hỏng); bài toán mới (tìm điểm cố định duy nhất của F trên mọi đồ thị) không có khung Đầu vào/Đầu ra |
| Ví dụ | hình "mất 1/4" s03-01 ✓ | dải ba đồ thị s03-05 ✓ | — |
| Ứng dụng | không lặp lại ✓ | không lặp lại ✓ | đúng quy tắc: ứng dụng chỉ nêu ở s01-10 |
| Tính chất (có chứng minh) | "cột tổng 1" s03-04 (lặp lại s03-03 bấm 7) | Định lý co s03-10, chứng minh s03-11, **đặt sau mã giả và ví dụ** | **L2**: "mọi đồ thị có đúng một điểm cố định" là tính chất của bài toán, phải đứng trước ý tưởng và mã giả. Phần tốc độ thuộc đánh giá, cũng đang dồn chung một trang |
| Ý tưởng | s03-01 ✓ (nhưng định nghĩa đứng trước "Trực quan") | s03-05 ✓ (chung trang với lời giải câu hỏi) | **L3**: trong s03-01, định nghĩa đứng trước trực giác; ý tưởng PageRank ở dưới dòng "Lời giải: (B)" |
| Mã giả đủ bước, hàm con có tên | s03-02 ✓ (gọi LẶP-LŨY-THỪA bằng lời: chấp nhận được cho vòng rút gọn) | s03-07: PAGERANK chỉ có một dòng "trả LẶP-LŨY-THỪA(G, τ, K), chia điểm bằng …" | **L4**: LẶP-LŨY-THỪA (s02-05) không có tham số cho hàm một vòng hay β; biến r tự do; vòng lặp, ĐỘ-THAY-ĐỔI và điều kiện dừng không hiện ra. Mã giả thuật toán chính chưa đầy đủ các bước |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s03-03 ✓ (7 bấm, 6 khung hình) | s03-08 ✓ (6 bấm, 5 khung hình) | **L5**: ví dụ PageRank có δ = 0, nên dòng 1 và phần βδ của dòng 3 trong mã giả không được chạy thử |
| Cài đặt (lưu ý, không mã) | không có (chấp nhận được với vòng rút gọn) | **không có** | **L6**: thiếu hẳn. Mạch 2 có s02-07 |
| Đánh giá: bất biến và cách giữ | "cột tổng 1" | Mệnh đề ở s03-09 (F giữ phân phối) | **L7**: không có bảng khởi tạo / duy trì / kết thúc như s02-08 |
| Đánh giá: thời gian, bộ nhớ, tốt nhất/xấu nhất/trung bình | 4n+m ✓ | 4n+m, 16n (một dòng ở s03-07); "tốt nhất 1 vòng" (thẻ trong hình s03-10); "118 vòng" (s03-12); trung bình không có | **L8**: rải ba trang, không có bảng như s02-09; trường hợp trung bình hay thực tế không được nêu |
| Cải tiến (vòng rút gọn) | — | hệ quả chọn τ theo ε (s03-12) đóng vai cải tiến tiêu chí dừng | **L9**: thiếu mã giả rút gọn (τ ← (1−β)ε/β; K ← ⌈ln(ε/2)/ln β⌉) và độ phức tạp đi kèm. Cải tiến về quy mô ở Mạch 4–5 thì hợp lý |
| Bài tập cuối mạch | — | s03-13 ✓ | — |
| Vòng rút gọn không dôi trang | s03-04 dôi ra một trang chỉ có một câu hỏi | — | **L10**: có thể gộp |

---

## C. Vấn đề cụ thể theo trang

- **lec03-s03-00**: "Sửa rò" — "rò" là từ mới. Nên viết "Sửa mất điểm (nút cụt), bẫy và chu kỳ". Mạch 2 dùng "chu trình độ dài 2", ở đây là "chu kỳ": nên thống nhất một từ.
- **lec03-s03-01**: định nghĩa (cột trái) đứng trên "Trực quan" (dòng cuối). Sinh viên nên đọc trực giác trước. Ký hiệu 1_D chưa định nghĩa; nên chú "1_D: bằng 1 ở nút cụt, 0 ở trang khác".
- **lec03-s03-03**:
  - Phần mũ trong hình chỉ ghi số cho vòng 1 (1/4); vòng 2, 3 (13/48, 17/64) không có nhãn.
  - "Δ ÷ 4 mỗi vòng" và giới hạn (1/5, 4/15, 4/15, 4/15) được nêu mà không có lý do.
  - Gộp cột r_B, r_C, r_D không giải thích vì sao ba trang bằng nhau. Chỉ cần thêm "như Bài tập 03.1: cột C mới đều nên B = C = D".
- **lec03-s03-04**:
  - Tiêu đề "bảo đảm và **giới hạn**" dễ hiểu nhầm. Ở s03-03, "giới hạn" là limit; ở đây ý là hạn chế (limitation). Nên đổi thành "hạn chế".
  - Dòng "Bảo đảm" lặp lại s03-03 bấm 7. Cả trang chỉ còn một câu hỏi.
- **lec03-s03-05**:
  - "Lời giải: (B)" chiếm đầu trang ý tưởng mà không có lý do bằng chữ. Lý do ("không cụt: bù = 0") chỉ nằm trong hình.
  - Mũi tên dịch chuyển từ C chỉ tới "trang bất kỳ", không thấy rằng điểm đích có thể là chính C. Nên vẽ bốn mũi tên A, B, C, D, mỗi mũi tên 1/20.
- **lec03-s03-06**:
  - Hai cột "bốn trang" không ghi tổng (7/20, 13/60), trong khi hai cột C cụt có ghi (1/5, 4/15).
  - Chưa nêu giá trị β dùng trong thực tế.
- **lec03-s03-07**:
  - Mã giả PAGERANK một dòng, xem L4.
  - "Bộ nhớ 16n" không khớp với ba véc-tơ r, z, r' trong mã giả.
  - Không nói vì sao phải tính δ và c riêng thay vì lập ma trận βM̄ + (1−β)/n. Đây là điểm cài đặt quan trọng nhất: ma trận đó đặc, 8n² byte, tức 8·10¹⁸ byte theo s01-12.
- **lec03-s03-08**:
  - **Lỗi hiển thị trong hình:** nhãn cạnh nút bị cắt. A hiện "1/100" (đúng là 31/100), B và D hiện "23/10" (đúng là 23/100), C hiện "3/100" (đúng là 23/100). Ba nhãn này mâu thuẫn trực tiếp với bảng.
  - Cột "βz + c: A; B, C, D" xuống dòng lộn xộn: phân số 4/5 nằm chồng ngay trên 5/24, đọc như một phân số tầng; "2/25 ≤" và "τ" tách hai dòng.
  - Cột Δ ghi "vòng 1" nhưng giá trị là Δ₀ theo định nghĩa ở s02-08. Hệ quả ở s03-12 dùng Δ_t, nên sinh viên phải tự dịch chỉ số.
- **lec03-s03-09**:
  - Bảng r* không ghi β = 4/5.
  - Chưa đặt r* của C cụt, (15,19,19,19)/72, cạnh giới hạn khi chỉ bù, (1/5, 4/15, 4/15, 4/15) ở s03-03. Đó là chỗ tự nhiên để thấy dịch chuyển kéo điểm về phía đều.
  - Mệnh đề (bất biến) nằm chung trang với ví dụ.
- **lec03-s03-10**:
  - Trục dọc không có tên (ý là ‖rᵗ − r*‖₁).
  - Đường chấm "× 0,4: nhanh hơn" không ghi "bốn trang". Các nhãn "2·0,8ᵗ", "đường: co đúng β", "r² chạy tay" đè lên đường vẽ.
  - Thẻ "tốt nhất: 1 vòng, mọi trang cụt" không có lý do.
- **lec03-s03-11**:
  - Hình không ghi đồ thị nào (đường), x và y bằng bao nhiêu, cột nào là A/B/C; hai đường nét đứt (7/27, 13/27) cũng không có số.
  - Chú thích "x: xám, y: nhạt" không khớp với hình: hai màu gần như như nhau, khác biệt thật là viền liền so với viền đứt.
  - Trên trang không ghi rằng phần (1−β)u triệt tiêu khi lấy F(x) − F(y).
- **lec03-s03-12**:
  - "Dừng ở vòng 21" không có nguồn.
  - Kết luận "118 vòng" không nêu ε = 10⁻⁸ và không nối với "cỡ 50 vòng" ở s01-12.
  - Không nói rõ hai cơ chế dừng: K từ định lý (chặn trên) và τ từ hệ quả (dừng sớm). Nếu chỉ dùng τ thì trong trường hợp xấu nhất cần khoảng 129 vòng, vì 2βᵗ ≤ (1−β)ε/β, chứ không phải 118. Nên phát biểu: đặt K = 118 và τ = (1−β)ε/β; dừng theo điều kiện nào đến trước thì sai số vẫn ≤ ε.

---

## D. Đề xuất (theo thứ tự ưu tiên)

### D1. Cho thấy bằng hình vì sao dịch chuyển làm phép lặp co (s03-10, s03-11)

Thay hình cột ở s03-11 bằng một hình có ba hàng, dùng đồ thị đường A–B–C quen thuộc:
- **Hàng 1 — hai điểm xuất phát:** x = (2/3, 0, 1/3) màu cam, y = (0, 2/3, 1/3) màu xanh, cột có nhãn A, B, C và số.
- **Hàng 2 — tách F thành hai phần:** khối "β·M̄r" (khác nhau giữa x và y) và khối "(1−β)u = 1/15 mỗi trang" (giống hệt nhau, tô cùng một màu tím, có chú "phần giống nhau, trừ nhau thì mất").
- **Hàng 3 — hiệu x − y:** (+2/3, −2/3, 0), ‖·‖ = 4/3 → (−1/3, +2/3, −1/3)·4/5, ‖·‖ = 16/15. Chú thích: "chia điểm không làm hiệu lớn lên (ô 'vì sao không giãn'); phần quên 1−β làm hiệu nhỏ đi β lần".

Câu "Trực quan" ở s03-10 nên đổi thành: "Mỗi vòng, một phần 1−β của điểm bị 'quên' và thay bằng cùng một phân phối đều, nên hai điểm xuất phát bất kỳ giống nhau thêm".

### D2. Nối tốc độ thực tế với các con số của Mạch 2 (s03-10 hoặc trang đánh giá)

Thêm vào hình log một hộp nhỏ "tốc độ thật = β × hệ số lệch của một vòng chia điểm":
- Bốn trang: lệch nhân −1/2 (s02-06), nên 4/5 · 1/2 = **0,4**.
- Đường: lệch nhân −1 (s02-11), nên 4/5 · 1 = **0,8**, co đúng β.
- C cụt chỉ bù: lệch nhân −1/4, nên **Δ ÷ 4** (giải thích luôn hình ở s03-03).

Từ đó s03-12 viết được: "bốn trang: Δ_t = (1/5)·0,4ᵗ (bảng s03-08: 1/5 → 2/25) ≤ ε/4 ⇒ dừng ở vòng 21; cận chung: 86". Đây là sợi dây ví dụ–toán đang thiếu.

### D3. Sửa hình và bảng s03-08; chạy thêm nhánh có nút cụt

- Mở rộng hộp nhãn: A 31/100, B 23/100, C 23/100, D 23/100.
- Tách bảng thành các cột: `t | z_A | z_B = z_C = z_D | r_A | r_B | Δ_t`, với t = 0, 1 để khớp Δ_t ở s03-12.
- Thêm một bấm cuối, hàng "C cụt, vòng 1": δ = 1/4, c = (1/5 + 1/5)/4 = 1/10, z_A = 1/8 → 1/10 + 1/10 = 1/5, z_B = 5/24 → 1/6 + 1/10 = 4/15. Các số này đã có trong hình s03-06. Như vậy mọi dòng của mã giả, kể cả nhánh δ ≠ 0, đều được chạy tay.
- Giữ ẩn dụ "mỗi trang giữ 4/5, nộp 1/5 vào quỹ, quỹ chia đều 1/20" (đang chỉ có trong các khung hình động) thành một dòng chữ cố định "Trực quan" trên trang.

### D4. Viết đủ mã giả PAGERANK (s03-07)

Khung trái còn chỗ cho khoảng 7 dòng: khởi tạo rᵢ ← 1/n; vòng lặp t = 0..K−1 gọi MỘT-VÒNG-DỊCH-CHUYỂN(G, r, β) rồi ĐỘ-THAY-ĐỔI; dừng khi Δ ≤ τ; trả (r, K). Cách khác là sửa LẶP-LŨY-THỪA ở s02-05 để nhận tham số "hàm một vòng" và nói rõ β được truyền qua đó. Ghi chú dưới: "ghi r' đè lên z ⇒ chỉ hai véc-tơ, 16n byte".

### D5. Thêm trang "Cài đặt: PageRank" (bảng, không có mã)

| Điểm | Lưu ý |
|---|---|
| không lập ma trận βM̄ + (1−β)/n | ma trận đó đặc: 8n² = 8·10¹⁸ byte (s01-12). Dùng δ và c: chỉ thêm 2n phép |
| nút cụt phải có trong danh sách | thiếu thì δ sai. C cụt mà bỏ phần bù: tổng F(u) = 4/5 |
| δ tính từ r cũ | trước khi ghi điểm mới |
| ghi r' đè z | giữ 16n byte |
| kiểm tổng mỗi vòng | Σr' = 1; lệch là dấu hiệu thiếu nút cụt hoặc trôi số thực |
| chọn K và τ | K = ⌈ln(ε/2)/ln β⌉, τ = (1−β)ε/β: dừng theo điều kiện nào trước thì sai số vẫn ≤ ε |

### D6. Gom đánh giá thành một chỗ (s03-10 sau khi sắp xếp lại, xem E)

Bảng "Chi phí: PageRank", theo mẫu s02-09:
- **Một vòng:** 4n+m phép toán, 16n byte.
- **Tốt nhất:** 1 vòng, khi u đã là điểm cố định (ví dụ mọi trang cụt thì F(r) = u).
- **Xấu nhất theo cận:** 86 vòng (β = 0,8), 118 vòng (β = 0,85), ε = 10⁻⁸; đồ thị đường đạt đúng tốc độ β.
- **Thực tế:** tùy tỷ số co của từng đồ thị. Bốn trang: 21 vòng. Web: cỡ 50 vòng (s01-12).
- Một dòng về **đánh đổi β**: β nhỏ hội tụ nhanh nhưng điểm sát phân phối đều; β lớn giữ cấu trúc liên kết nhưng chậm. Thực tế chọn 0,85.

Mệnh đề bất biến ở s03-09 nên kèm ba ô "khởi tạo: u là phân phối / duy trì: F giữ không âm và tổng 1 / kết thúc: r trả về là phân phối".

### D7. Mở mạch bằng dải tình trạng (s03-01), không thêm trang

Đưa dải ba ô ở s03-05 lên đầu s03-01 ("C cụt: **đang sửa** · bẫy C: chưa · đường: chưa"), mỗi ô có hình thu nhỏ lấy từ s02-11. Lặp lại dải này ở s03-05 ("đã sửa / đang sửa / đang sửa") và s03-09 (cả ba "đã sửa"). Trong s03-01, đặt "Trực quan" lên trước định nghĩa.

### D8. Các sửa nhỏ

- Ghi β = 4/5 cho bảng r* ở s03-09; đặt (1/5, 4/15, …) của s03-03 cạnh (15,19,19,19)/72.
- Thêm nhãn trục dọc s03-10: "sai số ‖rᵗ − r*‖₁".
- Đổi "giới hạn" thành "hạn chế" ở tiêu đề s03-04/05.

---

## E. Trình tự đề xuất và ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng (Mạch 1–6, không kể Mạch 7 "Bài tập trên lớp") hiện có 12 + 13 + 14 + 12 + 12 + 8 = **71 trang**, gần sát trần 72. Đề xuất dưới đây **giữ nguyên 14 trang** cho mạch này.

| Mới | Nội dung | Nguồn | Vai trò |
|---|---|---|---|
| 1 | Tiêu đề (sửa "rò") | s03-00 | — |
| 2 | Vấn đề + ý tưởng bù (dải tình trạng, trực quan trước) | s03-01 | bài toán/ví dụ/ý tưởng (bù) |
| 3 | Mã giả bù + 4n+m | s03-02 | mã giả, độ phức tạp (bù) |
| 4 | Chạy tay bù (thêm nhãn mũ, lý do Δ ÷ 4) | s03-03 | ví dụ (bù) |
| 5 | **Gộp** câu hỏi bẫy C (bấm 0) → lời giải → β / 1−β và dải ba đồ thị | s03-04 + s03-05 | ý tưởng PageRank. **Gộp được 1 trang** |
| 6 | Ánh xạ F = bài toán PageRank (khung Đầu vào/Đầu ra, quỹ 1/5, β ≈ 0,85) | s03-06 | bài toán |
| 7 | Định lý co (phát biểu) + ý tưởng chứng minh, hình D1 | s03-10 (phát biểu) + s03-11 | tính chất có chứng minh, đứng trước mã giả |
| 8 | Mã giả PAGERANK đủ bước | s03-07 | mã giả |
| 9 | Chạy tay (sửa nhãn, thêm hàng C cụt) | s03-08 | ví dụ chạy tay |
| 10 | **Mới: Cài đặt PageRank** | dùng trang được gộp ở dòng 5 | cài đặt |
| 11 | Ba đồ thị hỏng + bất biến | s03-09 | đánh giá: bất biến, kiểm chứng |
| 12 | Số vòng và chi phí: hình log (từ s03-10) + bảng D6 + hộp tốc độ D2 | s03-10 (hình) | đánh giá |
| 13 | Ngưỡng dừng theo ε: hệ quả + mã giả rút gọn (τ, K) + vòng 21 | s03-12 | cải tiến (vòng rút gọn) |
| 14 | Bài tập 03.2 | s03-13 | bài tập |

Trang mới duy nhất (Cài đặt) được bù bằng việc gộp s03-04 vào s03-05. Phát biểu định lý ở s03-10 chuyển lên trang 7, nhập với phần chứng minh của s03-11; bullet "Tốc độ" của s03-11 chuyển sang trang 12 để trang 7 đủ chỗ. Tổng vẫn 14 trang, phần giảng vẫn 71.

---

## F. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

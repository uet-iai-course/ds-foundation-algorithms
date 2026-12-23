# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 14 trang (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10, lec03-s07-11, lec03-s07-12, lec03-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong1.md`.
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
# Mạch 7 "Bài tập trên lớp", bản sau chỉnh sửa: nhận xét

Tôi đã đọc lần lượt 14 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`, rồi tính lại mọi số trên trang.

**Tóm tắt.** Bản này sửa được phần lớn góp ý lần trước, và sửa tốt:
- Thứ tự bài giờ đi theo mục 2 → 3 → 4 → 5.
- Các bài đều đánh số "câu 1, 2, 3".
- Có thêm năm hình: đồ thị ghi phần điểm trên cạnh, ba biểu đồ cột và lưới 4×4.
- Lời giải đã gọi tên MỘT-VÒNG và MỘT-VÒNG-DỊCH-CHUYỂN.

Còn ba nhóm việc:
- Một số chỗ sinh viên vẫn không tự kể lại được: vì sao có khuyên thì hội tụ, các công thức byte của 03.12(b), cách đếm q khi k = 2.
- Năm trang lời giải còn hiện hết một lúc.
- Mạch dài thêm 3 trang mà không nêu bù bằng trang nào.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Mạch này cho mình tự chạy lại cả bài trên đồ thị nhỏ:
- phép lặp lũy thừa trên đồ thị (b) ba trang (không dịch chuyển), rồi giải thẳng điểm cố định;
- cũng đồ thị đó nhưng có dịch chuyển với β = 0,8, đem sai số thật so với hai cận đã học;
- cuối cùng chuyển sang chuyện lưu trữ và byte: danh sách liên kết ra, ngưỡng lưu thưa tính bằng bit, byte theo số đoạn khi chia khối.

Mạch đi từ "tính điểm" sang "tính trên đồ thị lớn", đúng thứ tự của bài.

**Không rút ra được từ trang chiếu (lec03-s07-00):**
- Mỗi bài ôn mục nào. Mình chỉ biết khi xem bảng ở lec03-s06-07.
- Vì sao làm các bài này sau Tổng kết.
- Cụm "byte, bit và byte theo khối" khó hiểu: trang không nói bài 03.6 đếm byte, còn 03.8 đếm bit.

### 2. Từng phương pháp

**a) Phép lặp lũy thừa trên đồ thị (b) (lec03-s07-01, s07-02)**
- *Ý tưởng:* bắt đầu từ 1/3 mỗi trang. Mỗi vòng, mỗi trang chia đều điểm của mình cho các trang nó trỏ tới, kể cả chính nó nếu có khuyên.
- *Cách làm:* ở vòng 1, a gửi 1/9 trên mỗi cạnh, b và c gửi 1/6. Mỗi trang cộng các phần nhận được. Vòng 2 lặp lại với điểm mới. Sau mỗi vòng đo tổng độ lệch Δ; Δ giảm từ 2/9 xuống 5/54.
- *Hình:* trên đồ thị có số ghi trên cạnh và ô điểm, hiện theo lượt bấm. Hình này làm mình hiểu được cách chạy.
- *Chỗ chưa đủ (lec03-s07-02):*
  - Vì sao a gửi 1/9 chứ không 1/6, tức khuyên a→a có tính vào bậc ra không. Câu "khuyên tính vào bậc ra" chỉ có ở lec03-s07-09, ba bài sau. Ở đây mình phải tự suy ra từ ô (a, a) = 1/3 của M₀.
  - Hai cặp mũi tên song song a↔b và b↔c mang nhãn đặt sát nhau. Mình khó biết "5/36" và "2/9" thuộc mũi tên nào.

**b) Giải thẳng r = M₀r (lec03-s07-03)**
- *Ý tưởng:* điểm cố định là điểm mà một vòng chia điểm giữ nguyên.
- *Cách làm:*
  - hàng a cho r_b theo r_a;
  - hàng b cho r_c theo r_a;
  - điều kiện tổng bằng 1 cho r_a;
  - hàng c dùng để kiểm.
- *Khác phép lặp ở đâu:* ra đáp số đúng ngay. Biểu đồ cho thấy hai vòng lặp đã sát đích.
- **Không rút ra được từ trang chiếu (lec03-s07-03):**
  - Vì sao "có khuyên" lại làm phép lặp hội tụ. Phải nhớ điều kiện ƯCLN độ dài chu trình bằng 1 ở lec03-s02-11.
  - Vì sao chỉ cần hai hàng. Hàng c thừa vì mỗi cột tổng bằng 1, nhưng trang không nói.

**c) PageRank β = 0,8, giải điểm cố định (lec03-s07-05)**
- *Ý tưởng:* mỗi trang nhận 4/5 phần đi theo liên kết, cộng 1/15 từ dịch chuyển.
- *Cách làm:* viết hàng a, hàng b, thay r_c = 1 − r_a − r_b, nhân 15, được hai phương trình và giải.
- *Khác bài 03.7 ở đâu:* biểu đồ cột đôi cho thấy điểm bị kéo về gần đường 1/3.
- *Chỗ chưa đủ:*
  - Bước "243r_a = 63" không ghi lấy 21·(1) + 6·(2).
  - Giá trị c = 1/15 xuất hiện trước khi được tính. Nó chỉ được tính ở trang sau (lec03-s07-06).
  - **Không rút ra được từ trang chiếu (lec03-s07-05):** vì sao dịch chuyển kéo điểm về 1/3. Lý do là r* là trung bình có trọng số giữa phân phối đều u (trọng số 0,2) và phần nhận theo liên kết (trọng số 0,8).
  - Trên biểu đồ, cột b gần như không đổi: 0,308 so với 0,309. Câu "kéo cả ba" làm mình tưởng b cũng dịch rõ.

**d) MỘT-VÒNG-DỊCH-CHUYỂN, một vòng (lec03-s07-06)**
- Kể lại được đủ bốn bước theo mã giả: δ = 0 vì không có nút cụt, z = M₀u, c = 1/15, r¹ = βz + c. Sau đó đo Δ₀.
- Trang không có hình, nên mình chưa thấy r¹ đứng ở đâu so với r*.

**e) Cận co và cận hệ quả (lec03-s07-07)**
- Kể lại được:
  - (1) mỗi vòng sai số nhân tối đa β;
  - (2) cận hệ quả chỉ cần Δ₀ đo được, nhưng lỏng: 288 so với sai số thật 24, theo đơn vị 1/405;
  - co thật là 0,3, nhỏ hơn β = 0,8.
- **Không rút ra được từ trang chiếu (lec03-s07-07):** vì sao co thật nhỏ hơn β nhiều như vậy. Ý cần nói: β chỉ là cận cho mọi đồ thị, và đồ thị đường ở lec03-s03-10 co đúng β.

**f) Danh sách liên kết ra (lec03-s07-08, s07-09)**
- Kể lại được: mỗi nguồn một dòng gồm bậc và danh sách đích; khuyên tính vào bậc ra; m là tổng bậc.
- **Không rút ra được từ trang chiếu (lec03-s07-09):**
  - Vì sao dòng E (bậc 0) phải giữ. Dòng này chỉ được in đậm.
  - Hằng số 8 và 4 trong 8n² và 4(n + m) đo gì (số thực 8 byte, mã trang 4 byte).

**g) Ngưỡng lưu thưa (lec03-s07-10, s07-11)**
- Kể lại được:
  - cách 1 tốn một bit mỗi ô;
  - cách 2 tốn hai mã vị trí cho mỗi số 1;
  - chia hai vế cho n² ra ngưỡng;
  - với bốn trang, ρ = 1/2 vượt ngưỡng 1/4 nên cách 1 rẻ hơn;
  - với một tỷ trang thì ngược lại.
- *Chỗ chưa đủ:*
  - Thanh "trục log" không có vạch chia. Nhìn hình, mình tưởng cách 1 chỉ gấp khoảng 3 lần cách 2, trong khi thật ra gấp khoảng 1,7·10⁶ lần.
  - **Không rút ra được từ trang chiếu (lec03-s07-11):** bài này đếm bit cho mã vị trí, khác mô hình 4 byte của 03.6.

**h) Byte theo số đoạn (lec03-s07-12, s07-13)**
- Kể lại được: R là số viền bo trên lưới. Tăng k thì bộ nhớ chia k, I tăng, H theo hàng khối giữ 48.
- **Không rút ra được từ trang chiếu (lec03-s07-13):**
  - Vì sao q = 8 khi k = 2. Lưới k = 2 không vẽ cặp (i, 0) của khối chéo, trong khi lưới k = 4 có vẽ. Mình đếm khóa trên hình chỉ được 7.
  - "So với chi phí của hai cách" là so hai cách nào.
  - Vì sao H theo hàng khối không đổi: mỗi tác vụ hàng khối cộng xong tại chỗ nên mỗi trang chỉ phát một cặp.

### 3. Công thức chính, kể bằng lời

| Công thức (trang) | Kể lại | Thiếu gì |
|---|---|---|
| M₀, ô = 1/d_j (s07-02) | Cột là trang nguồn chia điểm, hàng là trang đích nhận. | Đủ. Riêng chuyện khuyên tính vào d_j chỉ nói ở s07-09. |
| r′ᵢ = Σ r_j/d_j (s07-02) | Điểm mới bằng tổng các phần chảy vào, thấy được trên cạnh của hình. | Đủ. |
| Δ₀, Δ₁ (s07-02) | Tổng độ lệch tuyệt đối giữa hai vòng. | Đủ. |
| r = M₀r, tổng bằng 1 (s07-03) | Mỗi hàng: điểm bằng phần nhận được; tổng 1 chọn ra nghiệm. | Không nói vì sao hàng c thừa. |
| r = βM₀r + c (s07-05) | 4/5 phần theo liên kết cộng phần chung 1/15. | c chưa được tính trên trang này. |
| c = ((1−β)+βδ)/n, r¹ = βz + c (s07-06) | Phần nộp quỹ chia đều; δ = 0 vì không có nút cụt. | Đủ. |
| β‖r⁰−r*‖₁ và β/(1−β)·Δ₀ (s07-07) | (1) co mỗi vòng; (2) tổng chuỗi β + β² + …, chỉ cần Δ đo được. | Đủ. |
| S_dense = 8n², S_adj = 4(n+m) (s07-09) | Số ô nhân số byte; số bản ghi cộng số cạnh. | **Không rút ra được** hằng 8 và 4 đo gì. |
| 2m⌈log₂n⌉ < n² ⇔ ρ < 1/(2⌈log₂n⌉) (s07-11) | Hai mã vị trí cho mỗi số 1, so với một bit mỗi ô. | Đủ. |
| S_blocks = 8R + 4m; I = S_blocks + 32k; H ≤ 12·min(4k, 12) (s07-12) | Chỉ thay số được. | **Không rút ra được**: 8 byte mỗi bản ghi (mã nguồn, bậc); 32k = 8kn vì mỗi r_b đọc k lần; 12 byte mỗi cặp; min(kn, n+m). |

---

## Kiểm tra số liệu

Mọi số đều đúng:
- M₀; r¹ = (5/18, 5/18, 4/9), r² = (25/108, 17/54, 49/108); Δ₀ = 2/9, Δ₁ = 5/54; r* = (3, 4, 6)/13.
- Hệ 11r_a − 6r_b = 1 và 2r_a + 21r_b = 7 cho 243r_a = 63, r* = (21, 25, 35)/81.
- r¹ = (13, 13, 19)/45, Δ₀ = 8/45; các khoảng cách 80, 24, 64, 288 (đơn vị 1/405).
- 200/52 và 72/40; ngưỡng 1/4 và 1/60; 6·10¹¹ bit.
- Bảng k = 1, 2, 4: R = 4/7/8, S_blocks = 64/88/96, I = 96/152/224, bộ nhớ 64/32/16, H = 48/96/144 và 48.

Hai ghi chú nhỏ:
- 21/81 rút gọn được thành 7/27. Giữ mẫu 81 cho dễ so là hợp lý.
- Ở lec03-s07-11, dòng "cách 2: 32 bit" chạm chân trang.

---

## Các đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| Thứ tự 03.7 → 03.9 → 03.6 → 03.8 | **Đã làm**, thêm 03.12(b) của mục 5 ở cuối | Tốt. Hai bài trên đồ thị (b) giờ liền nhau, và 03.9 dùng lại M₀u của 03.7 (s07-04). |
| Ghi nhãn "ôn mục 2/3/4" trên tiêu đề; đổi lời dẫn s07-00 | **Một phần** | Lời dẫn và từ khóa ở s07-00 đã theo đúng thứ tự trang, nhưng không nêu mục, tiêu đề cũng không. |
| Đặt mạch 7 trước Tổng kết, hoặc đưa bài về cuối từng mạch | **Chưa** | Xem mục Lệch trình tự. |
| Thống nhất "câu 1, 2, 3"; "Hàng a của r = M₀r" | **Đã làm tốt** | Tiêu đề "LỜI GIẢI CÂU 1, 2", "CÂU 3" rõ ràng, không còn nhầm với phương án (A), (B). |
| M₀ dạng bảng có nhãn | **Đã làm tốt** | s07-02 có thêm dòng "cột là nguồn, hàng là đích". |
| Đồ thị (b) ghi phần điểm trên cạnh, hiện theo lượt bấm | **Đã làm** | Rất có ích. Chỉ hai lượt bấm, mỗi lượt hiện cả một vòng; ở trạng thái cuối, nhãn vòng 1 mất. Nhãn trên hai cặp mũi tên song song khó đọc. |
| Ghi đủ số hạng cho r_b (t = 1), r_c (t = 2) | **Một phần** | Thay bằng nhãn trên cạnh; dòng công thức vẫn chỉ có đáp số. |
| Dòng "liên thông mạnh, không nút cụt, có khuyên ⇒ hội tụ" | **Một phần** | Có dòng này, nhưng thiếu khâu "khuyên là chu trình độ dài 1 ⇒ ƯCLN = 1" và mã trang lec03-s02-11. |
| Biểu đồ r⁰, r¹, r², r* (s07-03) | **Đã làm tốt** | Có đường nét đứt ở r*. Thiếu nhãn Δ: 2/9 → 5/54. |
| Định nghĩa m, ρ; lưới 4×4; thanh log; kết luận ρ = 1/2 | **Đã làm** | Thanh log không có vạch chia, dễ đọc sai tỷ lệ. |
| Ghi chú bit (03.8) khác byte (03.6) | **Chưa** | |
| Viết phương trình gốc của 03.9(a); biểu đồ cột đôi có đường 1/3 | **Đã làm tốt** | Thiếu bước 21·(1) + 6·(2) và lý do của "kéo về 1/3". |
| r¹ theo các bước của MỘT-VÒNG-DỊCH-CHUYỂN | **Đã làm tốt** | s07-06 hiện dần qua 3 lượt bấm, đúng tên hàm và đúng các bước. Trang không có hình. |
| Dạng tổng quát của hai cận; biểu đồ đơn vị 1/405; kết luận co 0,3 | **Đã làm rất tốt** | s07-07 là trang tốt nhất của mạch. Còn hiện hết một lúc. |
| Công thức S có thay số; ghi chú khuyên và m | **Đã làm** | |
| Dòng E: nhãn "nút cụt vẫn giữ bản ghi" | **Một phần** | Chỉ in đậm, không có chữ giải thích. |
| Bỏ "tự làm" của câu (d), (e) | **Đã làm** | |
| Lời giải hiện dần | **Một phần** | Có ở s07-02, s07-06, s07-13. Chưa có ở s07-03, s07-05, s07-07, s07-09, s07-11. |
| Gộp trang để giữ trần (s07-06 cũ vào s07-07 cũ; s07-01 cũ vào s07-02 cũ) | **Chưa**; mạch còn tăng từ 11 lên 14 trang | Xem mục Trần trang. |

---

## Lệch trình tự NT-DSFA-14

Mạch này không có thuật toán mới, nên không cần đi vòng đầy đủ. Các lời giải không có đoạn mã, cũng không lặp lại ứng dụng. Những chỗ còn lệch:

1. **Bài tập không nằm cuối mạch của nó.**
   - 03.7 thuộc mục 2, 03.9 thuộc mục 3, 03.6 và 03.8 thuộc mục 4, 03.12(b) thuộc mục 5 (bảng ở lec03-s06-07).
   - Cả năm bài vẫn dồn vào mạch 7.
   - Tác giả đã chọn phương án giữ mạch 7. Nếu giữ, ít nhất mỗi tiêu đề phải ghi "(ôn mục k)".
2. **Mạch 7 vẫn đứng sau Tổng kết và Tài liệu tham khảo** (mục lục lec03-s01-04, lec03-s06-07).
3. **Ví dụ chạy tay chưa hiện dần đủ:** lec03-s07-03, s07-05, s07-07, s07-09 và s07-11 hiện hết lời giải cùng lúc.
4. **Lời giải 03.12(b) không gọi tên hàm** MAP-KHỐI hay MỘT-VÒNG-THEO-HÀNG-KHỐI (lec03-s07-13). Nó cũng không chỉ cột nào ứng với dòng nào của mã giả, dù các lời giải 03.7 và 03.9 đã làm được việc này.
5. **Lời giải không nối lại tính chất đã chứng minh:**
   - s07-03 không dẫn điều kiện ƯCLN ở lec03-s02-11.
   - s07-07 không dẫn trường hợp co đúng β ở lec03-s03-10.
   - s07-13 không dẫn lec03-s04-09. Hàng k = 1 trùng "có Combine, 1 tác vụ: 48"; hàng k = 4 trùng "không Combine: 144".
6. **Thứ tự trong 03.9:** câu 1 dùng c = 1/15 (s07-05), nhưng c đến câu 2 mới được tính (s07-06).
7. **Gợi ý của 03.12(b) hiện ngay cùng đề** (s07-12). Bài biến thành thay số trước khi sinh viên kịp nghĩ.

---

## Đề xuất (theo mã trang, ưu tiên trước)

### Ưu tiên 1: lấp các chỗ "không rút ra được"

**lec03-s07-02**
- Ghi cạnh mỗi nút trên hình: "d = 3", "d = 2", "d = 2".
- Đưa câu "khuyên tính vào bậc ra" từ s07-09 lên đây, vì 03.7 giờ là bài đầu tiên.
- Tô màu cạnh theo nguồn, mỗi nguồn một màu, giống "chia tại nguồn" ở lec03-s01-09: ba cạnh ra của a một màu, hai cạnh của b một màu, hai cạnh của c một màu. Khi đó nhãn 5/36 và 2/9 trên hai mũi tên song song không còn lẫn.
- Ghi tổng tại đích dưới mỗi ô điểm, ví dụ "c: 5/54 + 5/36 + 2/9 = 49/108".

**lec03-s07-03**
- Thay dòng kết luận bằng: "Liên thông mạnh, không nút cụt; khuyên a→a là chu trình độ dài 1 nên ƯCLN độ dài chu trình bằng 1 ⇒ hội tụ (lec03-s02-11)."
- Thêm "hàng c thừa: mỗi cột tổng 1".
- Thêm nhãn trên biểu đồ: "Δ: 2/9 → 5/54".

**lec03-s07-05**
- Ở dòng dẫn, viết "c = (1−β)/n = 0,2/3 = 1/15 (không nút cụt, δ = 0)".
- Ghi bước "21·(1) + 6·(2): 243r_a = 63".
- Thêm dòng Trực quan: "r* = 0,2·u + 0,8·(M₀r*): trung bình có trọng số với phân phối đều, nên bị kéo về 1/3."
- Trên biểu đồ, ghi độ dịch cạnh mỗi cặp cột: a +0,028, b +0,001, c −0,030.
- Thêm kết luận: "Đồ thị (b) không hỏng, nhưng dịch chuyển vẫn đổi đáp số."

**lec03-s07-09**
- Gắn nhãn cho dòng E: "nút cụt vẫn có bản ghi (j, 0, [ ]), thiếu nó thì sai δ (lec03-s04-07)".
- Thêm "Nhắc lại: số thực 8 byte; mã trang, bậc 4 byte; m = tổng cột d_j".

**lec03-s07-11**
- Thêm vạch chia cho trục log (10⁹, 10¹², 10¹⁵, 10¹⁸), hoặc ghi giữa hai thanh "chênh 1,7·10⁶ lần".
- Thêm dòng: "03.6 đếm byte, mã trang 4 byte; bài này đếm bit, mã ⌈log₂n⌉ bit."
- Thêm kết luận: "Web: ρ = 10⁻⁸, dưới ngưỡng 1/60 khoảng 1,7·10⁶ lần ⇒ lưu danh sách."
- Bỏ dòng chữ "n = 4: …", vì lưới đã thể hiện. Như vậy dòng "cách 2: 32 bit" không còn chạm chân trang.

**lec03-s07-12**
- Cho gợi ý hiện ở lượt bấm 1.
- Mở rộng dòng Nhắc lại: "bản ghi khối 8 byte (mã nguồn, bậc), mỗi đích 4 byte; mỗi cặp 12 byte; bộ nhớ 16n/k = r_b và mảng tổng; mỗi r_b đọc k lần nên I có thêm 8kn".
- Đổi "So với chi phí của hai cách" thành câu nêu rõ: "So với MapReduce có Combine và không Combine (lec03-s04-09)".

**lec03-s07-13**
- Vẽ ô "0" nét đứt trên khối chéo cho cả k = 1 và k = 2, như đã làm ở k = 4. Với k = 2, dưới lưới ghi "q = 2 + 2 + 2 + 2: M₂₂ gửi C và (D, 0)".
- Thêm cột "tác vụ Map: k², k".
- Ghi "I, bộ nhớ: chung hai cách" ở tiêu đề cột.
- Thêm vào kết luận: "k = 1 ≡ MapReduce có Combine một tác vụ (48); k = n: mỗi cạnh một khối, H = 12(n + m) = 144 ≡ không Combine."
- Thêm "mã giả: MAP-KHỐI, MỘT-VÒNG-THEO-HÀNG-KHỐI" ở dòng Lời giải.

### Ưu tiên 2: trực quan hóa và hiện dần

**lec03-s07-06.** Thêm hình bên phải: mỗi trang một cột chồng hai phần.
- Phần đi theo liên kết βz = 10/45, 10/45, 16/45.
- Phần dịch chuyển 3/45 mỗi trang.
- Tổng là r¹ = 13/45, 13/45, 19/45.
- Một vạch nét đứt ở r* = 21/81, 25/81, 35/81, tức 105/405, 125/405, 175/405.
- Nhãn "a vượt r*, b và c còn thiếu". Hình này nối sang câu 3.

**lec03-s07-07.** Hiện dần theo bốn lượt: cột 80 (khoảng cách ban đầu) → cận co 64 → sai số thật 24 → cận hệ quả 288. Thêm câu: "Co thật 0,3 < β: β là cận cho mọi đồ thị; đồ thị đường co đúng β (lec03-s03-10)."

**lec03-s07-03, s07-05, s07-09.** Hiện từng dòng của phép giải hoặc từng bảng theo lượt bấm.

### Ưu tiên 3: mạch dẫn dắt

**lec03-s07-00.** Đổi lời dẫn thành: "Ôn mục 2 → 5 trên đồ thị (b) ba trang và đồ thị bốn trang: phép lặp (mục 2), PageRank và cận co (mục 3), dung lượng lưu (mục 4), byte khi chia khối (mục 5)."

**Tiêu đề từng bài.** Thêm "(ôn mục k)" vào tiêu đề mỗi bài.

**Vị trí mạch.** Chuyển mạch 7 lên trước Tổng kết (không đổi số trang), hoặc đưa từng bài về cuối mạch của nó như đã đề xuất lần trước.

---

## Trần 72 trang (NT-DSFA-16)

- Mạch 1–6 hiện có 72 trang theo `cac-mach-khac.md`, tức đúng bằng trần.
- Mạch 7 tăng từ 11 lên 14 trang:
  - 03.9 tách lời giải câu 2 và câu 3 ra hai trang: +1;
  - thêm 03.12(b): +2.

  Không trang nào được gộp hay bỏ để bù. Nếu trần tính cả mạch 7, toàn bài là 86 trang. Nếu không tính, mạch 7 vẫn nên gọn lại.
- Mọi đề xuất ở trên chỉ thêm chữ hoặc hình vào trang có sẵn, **không thêm trang**.
- Để bù +3 trang:
  - **Gộp lec03-s07-08 vào lec03-s07-09:** hai đồ thị đứng chỗ hai bảng, bấm thì bảng thay đồ thị. Bớt 1 trang.
  - **Gộp lec03-s07-10 vào lec03-s07-11:** khung đề gọn thành hai dòng ở đầu trang, lời giải hiện theo lượt bấm. Bỏ dòng "n = 4" để đủ chỗ. Bớt 1 trang.
  - **Gộp lec03-s07-12 vào lec03-s07-13:** đề hai dòng ở trên, gợi ý và bảng hiện theo lượt bấm, ba lưới thu nhỏ. Bớt 1 trang. Nếu trang quá chật thì bỏ lec03-s07-00 khi đưa bài về các mạch.

  Ba việc này đưa mạch 7 về lại 11 trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

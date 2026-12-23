# Nhận xét của Claude CLI (thay Codex): mạch 3 "Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 14 trang (lec03-s03-00, lec03-s03-01, lec03-s03-02, lec03-s03-03, lec03-s03-04, lec03-s03-05, lec03-s03-06, lec03-s03-07, lec03-s03-08, lec03-s03-09, lec03-s03-10, lec03-s03-11, lec03-s03-12, lec03-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Báo cáo nhận xét lần 2: Mạch 3 "Bù nút cụt và bước dịch chuyển" (lec03-s03-00 … lec03-s03-13)

Tôi đã đọc 14 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. Mọi số liệu trên trang đều được tôi tính tay lại:
- hai bảng s03-03 và s03-08;
- các cột của s03-06;
- ba véc-tơ r* và các cột 0,42/0,51/0,57 và 0,53/0,43/0,34 ở s03-09;
- dãy 4/3 → 16/15 → 64/75 ở s03-11;
- các số 86, 118 và 21 vòng.

Tất cả đều đúng. Lỗi số duy nhất là **các nhãn bị cắt trong hình s03-08**. Lỗi này lần trước đã được chỉ ra và **vẫn còn**.

**Tóm tắt.** Bản sửa chỉ thêm vài câu chữ:
- dòng "Lệch e … Δ chia 4" ở s03-03;
- "16n byte vì z ghi vào r′" ở s03-07;
- câu Trực quan mới ở s03-10;
- "Δ co 0,4" và "ε = 10⁻⁸; thực tế cỡ 50" ở s03-12.

Bản sửa chưa làm phần lớn đề xuất lần trước: sắp lại trình tự, viết đủ mã giả, thêm trang cài đặt, gom phần đánh giá, sửa hình s03-08 và s03-11, gộp s03-04. Thứ tự và bố cục 14 trang giữ nguyên.

---

## A. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở Mạch 2, phép lặp lũy thừa hỏng trên ba đồ thị:
- C cụt làm điểm rơi mất;
- bẫy C hút hết điểm về C;
- đồ thị đường làm điểm dao động mãi.

Mạch này sửa lần lượt từng chỗ hỏng:
1. Chia đều điểm của nút cụt (phép bù), nhờ vậy tổng luôn bằng 1.
2. Thấy phép bù không cứu được bẫy và chu kỳ, thêm bước "thỉnh thoảng nhảy tới trang bất kỳ" với xác suất 1−β.
3. Chứng minh ánh xạ mới F co. Vì F co nên có đúng một điểm cố định trên mọi đồ thị, và số vòng cần cho sai số ε tính được trước.

Sinh viên kể được ý đồ này, chủ yếu nhờ phụ đề s03-00 và dải "đã sửa / chưa" ở s03-05. Vẫn còn hai chỗ hở:
- s03-01 vào thẳng "Định nghĩa", không nhắc vì sao cần sửa.
- Từ "rò" ở s03-00 chưa được định nghĩa.

### 2. Các phương pháp

**(a) Bù nút cụt: MỘT-VÒNG-BÙ (s03-01 → s03-04)**
- *Ý tưởng:* người lướt đứng ở trang không có liên kết ra thì nhảy tới một trang chọn đều. Nhờ vậy điểm của trang cụt được chia đều chứ không mất.
- *Từng bước:* cộng điểm của mọi trang cụt; chia điểm theo liên kết như Mạch 2; cộng vào mỗi trang phần bằng tổng điểm cụt chia cho số trang.
- *Vì sao giải được:* mỗi cột của ma trận mới có tổng 1, nên tổng điểm giữ bằng 1. Bảng và hình s03-03 cho thấy cột tổng luôn chạm 1, trong khi các cột gạch "không bù" tụt dần 3/4 → 13/24 → 19/48.
- *Khác Mạch 2:* thêm hai lượt quét, nên tốn 4n+m phép toán thay vì 2n+m.
- *Hạn chế:* bẫy C không có nút cụt, nên phần bù bằng 0 và C vẫn hút hết điểm (s03-04, s03-05).
- Còn thiếu: giới hạn (1/5, 4/15, 4/15, 4/15) từ đâu ra; vì sao lệch thỏa M̄e = −¼e; vì sao được gộp ba cột B, C, D: **không rút ra được từ trang chiếu (lec03-s03-03)**.

**(b) PageRank: MỘT-VÒNG-DỊCH-CHUYỂN (s03-05 → s03-09)**
- *Ý tưởng:* mỗi bước, với xác suất β người lướt đi theo liên kết; với xác suất 1−β người lướt nhảy tới một trang chọn đều.
- *Từng bước:* tính tổng điểm cụt; chia điểm theo liên kết, được z; tính phần chung mọi trang cùng nhận (phần dịch chuyển cộng phần bù đã nhân β, chia n); điểm mới của mỗi trang là β lần z cộng phần chung.
- *Vì sao giải được:*
  - Ở bẫy C, khoảng 1 trong 5 bước người lướt rời C.
  - Ở đồ thị đường, một lần nhảy phá nhịp chẵn lẻ.
  - Mọi trang nhận ít nhất (1−β)/n.
  - s03-09 cho thấy cả ba đồ thị đều hết hỏng.
- *Khác phép bù:* phần liên kết nhân β và có thêm phần dịch chuyển; β = 1 thì quay về phép bù (s03-07).
- Vòng lặp ngoài (khởi tạo, đo Δ, dừng) chạy thế nào khi gọi MỘT-VÒNG-DỊCH-CHUYỂN với tham số β: mã giả PAGERANK chỉ có một dòng ghép bằng lời; LẶP-LŨY-THỪA ở s02-05 không nhận β, cũng không nhận "hàm chia điểm": **không rút ra được từ trang chiếu (lec03-s03-07)**.
- Vì sao chỉ cần 16n byte khi mã giả có ba tên véc-tơ r, z, r′: câu "vì z ghi vào r′" có nói, nhưng mã giả không thể hiện (dòng 4 vẫn ghi sang r′ riêng): **chỉ rút ra được một phần (lec03-s03-07)**.
- Ví dụ chạy tay có δ = 0, nên nhánh δ ≠ 0 của dòng 1 và dòng 3 chưa bao giờ được chạy trên bảng. Sinh viên chỉ thấy nó trong hình cột s03-06.

**(c) Định lý co (s03-10, s03-11): vì sao lặp F luôn hội tụ**
- Kể được: khoảng cách giữa hai véc-tơ bất kỳ nhỏ đi ít nhất β lần sau mỗi vòng, nên sai số ≤ 2βᵗ.
- Câu Trực quan mới, "phần chung triệt tiêu; liên kết không tăng tổng lệch", giải thích vì sao F **không giãn**, nhưng **không nói phần co β đến từ đâu**: phần liên kết bị nhân β. Sinh viên phải tự ghép với dòng "Co: F(x) − F(y) = βM̄(x−y)": **trực giác "co" chỉ rút ra được một phần (lec03-s03-10)**.
- Hình s03-11 không ghi đồ thị nào, x và y bằng bao nhiêu, cột nào là A/B/C, hai vạch nét đứt ở mức nào. Chú "x: xám, y: nhạt" không khớp với hình, vì khác biệt thật là viền liền và viền đứt: **không rút ra được từ trang chiếu (lec03-s03-11)**.
- Vì sao bốn trang co theo 0,4, nhanh hơn β, và vì sao "tốt nhất: 1 vòng khi mọi trang cụt": **không rút ra được từ trang chiếu (lec03-s03-10)**.

**(d) Chọn ngưỡng dừng theo sai số mong muốn (s03-12)**
- *Ý tưởng:* từ độ thay đổi Δ đo được, suy ra khoảng cách thật tới r*: các bước sau nhỏ dần theo cấp số nhân, nên quãng còn lại không quá tổng của chúng.
- *Khác Mạch 2:* τ không còn chọn tùy ý (10⁻³) mà tính từ ε.
- Dòng "bốn trang: dừng vòng 21, cận 86; Δ co 0,4" không ghi β = 4/5 và ε = 10⁻⁸, ngay dòng dưới lại chuyển sang β = 0,85. Không có phép tính nào cho ra 21, và 0,4 không được nối với tỷ số ½ của Mạch 2: **không rút ra được từ trang chiếu (lec03-s03-12)**.
- Vì sao 118 vòng mà thực tế chỉ cỡ 50, và K, τ phối hợp thế nào (dừng theo cái nào đến trước): **không rút ra được từ trang chiếu (lec03-s03-12)**.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời, chỉ từ mặt trang | Trang | Kể được? |
|---|---|---|---|
| δ = Σ_{j∈D} r_j | điểm đang nằm ở nút cụt, tức phần sẽ mất nếu không bù | s03-01 | ✓ |
| M̄ = M₀ + u·1_Dᵀ | thay cột 0 của trang cụt bằng cột đều 1/n. Hình "cột C: u" giúp hiểu, nhưng ký hiệu 1_D chưa được định nghĩa | s03-01 | một phần |
| M̄r = M₀r + δu | (1) phần nhận theo liên kết; (2) tổng điểm cụt chia đều | s03-01 | ✓ |
| M̄e = −¼e | lệch đổi dấu và nhỏ đi 4 lần mỗi vòng nên Δ chia 4; nhưng vì sao −¼ thì không thấy | s03-03 | một phần |
| F(r)ᵢ = β Σ r_j/d_j + βδ/n + (1−β)/n | (1) phần đi theo liên kết, nhân β; (2) phần bù, cũng nhân β vì chỉ người lướt "đi tiếp" mới gặp nút cụt (suy từ s03-05); (3) phần dịch chuyển, giống nhau ở mọi trang | s03-06 | ✓ |
| c = ((1−β)+βδ)/n | gộp (2) và (3) thành một hằng số chung | s03-07 | ✓ |
| F(r) = βM̄r + (1−β)u | dạng ma trận; tổng β·1 + (1−β)·1 = 1. Trang không nối dạng này với ba phần ở s03-06 | s03-09 | một phần |
| ‖F(x)−F(y)‖₁ ≤ β‖x−y‖₁; ‖rᵗ−r*‖₁ ≤ 2βᵗ | sau mỗi vòng hai véc-tơ gần nhau thêm β lần; sai số ban đầu ≤ 2 | s03-10 | ✓ |
| (I − βM̄)r = (1−β)u khả nghịch | điểm cố định là nghiệm một hệ tuyến tính. Bước "(I−βM̄)v = 0 ⇒ ‖v‖ ≤ β‖v‖" bị nén, phải tự viết v = βM̄v | s03-11 | một phần |
| ‖r^{t+1}−r*‖₁ ≤ β/(1−β)·Δ_t | (1) tổng β+β²+…; (2) Δ đo được. Chỉ số Δ_t lệch với cột "vòng" của bảng s03-08 | s03-12 | ✓ (lệch chỉ số) |
| τ = (1−β)ε/β | đổi sai số mong muốn thành ngưỡng dừng | s03-12 | ✓ |
| 4n+m phép toán; 16n byte | n tìm tổng cụt + 2n+m của Mạch 2 + n cộng bù; 16n là r và r′, nếu z dùng chung mảng với r′ | s03-02, s03-07 | ✓; 16n một phần |

**Chỗ cần sửa trước hết** (sinh viên chưa tự kể lại được):
1. Hình s03-11 không có nhãn.
2. Trực giác "co" thiếu vế nhân β (s03-10).
3. Không có nguồn cho 0,4 và 21 vòng (s03-12, s03-10).
4. Mã giả PAGERANK một dòng (s03-07).
5. Nhãn sai trong hình s03-08.
6. Giới hạn (1/5, 4/15, …) và M̄e = −¼e (s03-03).

---

## B. Đề xuất lần trước: đã thực hiện đến đâu

Tôi so trang hiện tại với mô tả trong `nhan-xet-truoc.md`. Mục nào trang hiện tại đúng như lần trước mô tả thì tôi ghi "chưa làm".

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| D1: hình ba hàng cho trực giác co; đổi câu Trực quan | s03-10, s03-11 | **một phần** | Có câu Trực quan mới "Phần chung (1−β)u triệt tiêu; liên kết không tăng tổng lệch": đúng hướng nhưng thiếu vế "phần liên kết bị nhân β ⇒ co β". Hình s03-11 giữ nguyên, vẫn chưa có nhãn và chưa tách phần chung 1/15. |
| D2: nối tốc độ với Mạch 2 (0,4 = β·½; 0,8 = β·1; Δ÷4) | s03-10, s03-12, s03-03 | **một phần** | Có "Δ co 0,4" (s03-12) và "M̄e = −¼e: Δ chia 4" (s03-03), nhưng chỉ nêu kết quả. Chưa có hộp "tốc độ = β × hệ số lệch của một vòng chia điểm", chưa có phép tính ra vòng 21. |
| D3: sửa nhãn hình s03-08; tách bảng; thêm hàng C cụt; giữ ẩn dụ "quỹ" | s03-08 | **chưa làm** | Nhãn vẫn hiện "1/100", "23/10", "3/100" (đúng: 31/100, 23/100, 23/100). Cột "βz + c" vẫn xuống dòng lộn xộn ("4/5" chồng lên "5/24"), "2/25 ≤ / τ" vẫn tách dòng. Nhánh δ ≠ 0 vẫn chưa được chạy. |
| D4: viết đủ mã giả PAGERANK; ghi chú 16n | s03-07 | **một phần (ghi chú)** | Có "16n byte vì z ghi vào r′", nhưng mã giả vẫn ghi `z ←` và `r′ᵢ ←` như hai mảng, nên câu ghi chú mâu thuẫn với mã giả. PAGERANK vẫn một dòng. |
| D5: trang "Cài đặt: PageRank" | — | **chưa làm** | |
| D6: gom đánh giá (tốt nhất / xấu nhất / thực tế; đánh đổi β; bất biến ba ô) | — | **chưa làm** | Đánh giá vẫn rải ở s03-07, s03-09, s03-10, s03-12; vẫn không có dòng nào nói vì sao chọn β = 0,85. |
| D7: dải tình trạng mở mạch ở s03-01, lặp lại ở s03-05, s03-09 | s03-01 | **chưa làm** | s03-09 có các tiêu đề "đã sửa" trên từng ô (tốt), nhưng s03-01 vẫn không có dải. |
| D8: ghi β cho bảng r*; đặt (1/5, 4/15, …) cạnh (15, 19, 19, 19)/72; nhãn trục s03-10; "hạn chế" thay "giới hạn" | s03-09, s03-10, s03-04 | **chưa làm** | |
| C-s03-00: bỏ "rò", thống nhất "chu kỳ / chu trình" | s03-00 | **chưa làm** | |
| C-s03-01: Trực quan lên trước định nghĩa; chú 1_D | s03-01 | **chưa làm** | |
| C-s03-03: nhãn phần mũ vòng 2, 3; lý do gộp B = C = D | s03-03 | **chưa làm** | Mũ vòng 2, 3 vẫn không có số (13/48, 17/64). |
| C-s03-05: lý do (B) bằng chữ; bốn mũi tên dịch chuyển, mỗi mũi tên 1/20 | s03-05 | **chưa làm** | Vẫn là ba mũi tên trỏ vào khoảng trống. |
| C-s03-06: ghi tổng cột bốn trang (7/20, 13/60); β thực tế | s03-06 | **chưa làm** | |
| C-s03-12: nêu ε cho 118; nối với "cỡ 50"; nói rõ hai cơ chế dừng K và τ | s03-12 | **một phần** | Đã có "ε = 10⁻⁸; thực tế cỡ 50", nhưng chưa giải thích vì sao 118 khác 50, chưa nói về K và τ. |
| E: sắp lại trình tự (định lý trước mã giả; gộp s03-04 vào s03-05; thêm trang cài đặt) | toàn mạch | **chưa làm** | |

**Đánh giá chung về các thay đổi:** bốn câu thêm vào đều đúng và đúng hướng, nhưng đều dạng "nêu kết quả". Chúng chưa làm điều đề xuất nhắm tới là cho sinh viên **thấy** lý do. Chính vì thế các ô "không rút ra được" ở mục A hầu như không đổi.

---

## C. Đối chiếu trình tự NT-DSFA-14

Phân vai: **bù nút cụt** là cải tiến của phép lặp lũy thừa, đi vòng rút gọn. **PageRank** (MỘT-VÒNG-DỊCH-CHUYỂN trong LẶP-LŨY-THỪA) là thuật toán chính, phải đi đủ vòng. **Chọn τ theo ε** là cải tiến tiêu chí dừng, đi vòng rút gọn.

| Bước chuẩn | Bù nút cụt (rút gọn) | PageRank (đủ vòng) | Lệch |
|---|---|---|---|
| Bài toán | ngầm, chỉ có hình "mất 1/4" ở s03-01 | "PageRank: phân phối r* = F(r*)" lồng trong s03-06, không có khung Đầu vào/Đầu ra cho bài toán | **L1** |
| Ví dụ | hình s03-01 ✓ | dải ba đồ thị s03-05 ✓ | — |
| Ứng dụng | không lặp lại ✓ | không lặp lại ✓ (đã nêu ở s01-11) | — |
| Tính chất (có chứng minh) | "cột tổng 1" (s03-03 bấm 7, lặp lại ở s03-04) | Định lý co s03-10 và chứng minh s03-11 đứng **sau** mã giả, ví dụ và kiểm chứng | **L2**: tồn tại và duy nhất là tính chất của bài toán, phải đứng trước mã giả. Vế "tốc độ" thuộc đánh giá |
| Ý tưởng | s03-01, nhưng "Định nghĩa" đứng trước "Trực quan" | s03-05, chung trang với "Lời giải: (B)" | **L3** |
| Mã giả (hàm con có tên) | s03-02 ✓ | s03-07: PAGERANK một dòng; LẶP-LŨY-THỪA (s02-05) không có tham số β hay hàm một vòng; vòng lặp, ĐỘ-THAY-ĐỔI, điều kiện dừng không hiện ra | **L4** |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s03-03 ✓ (8 bấm) | s03-08 ✓ (6 bấm) | **L5**: δ = 0, nhánh bù chưa chạy; hình có nhãn sai |
| Cài đặt (lưu ý, không mã) | (chấp nhận được với vòng rút gọn) | **không có** (Mạch 2 có s02-07) | **L6** |
| Đánh giá: bất biến | "cột tổng 1" | Mệnh đề "F giữ phân phối" ở s03-09, không có bảng khởi tạo / duy trì / kết thúc | **L7** |
| Đánh giá: thời gian, bộ nhớ, tốt nhất / xấu nhất / trung bình | 4n+m ✓ | rải ở s03-07 (4n+m, 16n), s03-10 (thẻ "tốt nhất"), s03-12 (118, 21, 50); không có dòng "trung bình / thực tế" | **L8** |
| Cải tiến (rút gọn: ý tưởng, mã giả, độ phức tạp) | — | s03-12 có ý tưởng; **thiếu mã giả** (đặt τ, K) và chi phí | **L9** |
| Bài tập cuối mạch | — | s03-13 ✓ | — |
| Không dôi trang | s03-04 dôi ra một trang chỉ có một câu hỏi | — | **L10** |

---

## D. Vấn đề cụ thể theo trang

Các mục **[mới]** là vấn đề lần trước chưa nêu. Các mục **[còn]** đã nêu lần trước nhưng chưa sửa.

- **lec03-s03-00** [còn]: "Sửa rò": "rò" là từ mới. "Chu kỳ" ở đây khác "chu trình độ dài 2" ở s02-11.
- **lec03-s03-01**
  - [còn] Định nghĩa đứng trước Trực quan; 1_D chưa định nghĩa.
  - **[mới]** Trong hình "phép bù", mũi tên đứt C→A chồng lên cạnh liền A→C, mũi tên đứt C→D chồng lên D→C. Kết quả là hai đoạn trông như cạnh hai chiều, còn cạnh gốc A→C, D→C thì biến mất. Sinh viên dễ hiểu nhầm rằng phép bù thay cạnh có sẵn. Mũi tên bù cũng không ghi 1/16 trên từng mũi.
- **lec03-s03-03**
  - [còn] Mũ vòng 2, 3 không có số.
  - [còn] Gộp cột B, C, D không nêu lý do.
  - [còn] Giới hạn (1/5, 4/15, …) không có lý do.
  - Dòng mới "M̄e = −¼e" đúng: tôi đã kiểm với e = (−3b, b, b, b). Nhưng sinh viên không có cách kiểm trên trang.
- **lec03-s03-04** [còn]: tiêu đề "giới hạn" dễ đọc thành limit (ở s03-03 "giới hạn" là limit). Cả trang chỉ có một câu hỏi; dòng "Bảo đảm" lặp lại s03-03.
- **lec03-s03-05**
  - **[mới, quan trọng]** Dải tình trạng nằm ngay trên ba cột hình, nên ô "**C cụt: đã sửa**" làm tiêu đề cho cột trái. Nhưng cột trái lại vẽ **bẫy C** (C có khuyên, chú "không cụt: bù = 0; C: 205/288, tới 1"). Sinh viên đọc theo cột sẽ tưởng đây là C cụt, và "đã sửa" mâu thuẫn với "C tới 1".
  - [còn] "Lời giải: (B)" không có lý do bằng chữ.
  - [còn] Ba mũi tên "trang bất kỳ" chỉ vào khoảng trống, không thấy đích có thể là chính C.
- **lec03-s03-06**
  - [còn] Hai cột "bốn trang" không ghi tổng (7/20, 13/60).
  - **[mới]** Cột "C cụt: vòng 1" cho đúng **(1/5, 4/15)**, trùng với giới hạn của phép bù ở s03-03. Sự trùng này không ngẫu nhiên: với β = 4/5 thì F(u) − r̄ = (1 − β − β/4)e₀ = 0. Nhưng PageRank thật của C cụt là (15, 19, 19, 19)/72 ≠ (14,4; 19,2; …)/72. Sinh viên tinh ý sẽ tưởng "PageRank C cụt = giới hạn của phép bù, đạt sau 1 vòng", rồi bối rối ở s03-09.
- **lec03-s03-07**
  - [còn] PAGERANK một dòng.
  - **[mới]** Câu "16n byte vì z ghi vào r′" mâu thuẫn với mã giả, vốn có hai tên z và r′.
  - [còn] Không nói vì sao phải tính δ, c riêng thay vì lập ma trận βM̄ + (1−β)/n. Ma trận đó đặc, cỡ 8n² byte (s01-13).
- **lec03-s03-08** [còn]:
  - nhãn hình sai (1/100, 23/10, 3/100);
  - cột "βz + c" khó đọc;
  - cột Δ ghi "vòng 1" nhưng giá trị là Δ₀;
  - chưa chạy nhánh δ ≠ 0.
- **lec03-s03-09** [còn]: bảng r* không ghi β = 4/5. Chưa đặt giới hạn của phép bù cạnh r* của C cụt. Đây đúng là chỗ gỡ được sự trùng ở s03-06.
- **lec03-s03-10**
  - [còn] Trục dọc không có tên.
  - [còn] Nhãn "2·0,8ᵗ" và "đường: co đúng β" đè lên đường vẽ.
  - [còn] "× 0,4: nhanh hơn" không ghi "bốn trang".
  - [còn] Thẻ "tốt nhất: 1 vòng" không có lý do.
  - **[mới]** Câu Trực quan mới chỉ nói "không giãn", chưa nói "co".
- **lec03-s03-11** [còn]: hình không có số; chú màu sai; không ghi đồ thị đường A–B–C; hai vạch nét đứt không ghi 7/27, 13/27.
- **lec03-s03-12**
  - **[mới]** Dòng "bốn trang: dừng vòng 21" (β = 4/5) đứng ngay trên kết luận β = 0,85 mà không ghi β, ε. Trong khi đó s06-01 lại ghi "dừng theo τ, bốn trang: 23" (β = 0,85). Hai con số đều đúng (tôi đã tính lại), nhưng sinh viên sẽ thấy 21 và 23 mâu thuẫn.
  - [còn] Chưa nói K = 118 là chặn trên còn τ là để dừng sớm. s06-05 ghi "theo τ: không quá 129 vòng", nhưng con số 129 chưa từng xuất hiện trong Mạch 3.

---

## E. Đề xuất, theo thứ tự ưu tiên

### E1. Sửa hình và bảng s03-08 (lỗi sai số liệu; làm ngay)
- Mở rộng hộp nhãn: A **31/100**, B, C, D **23/100**.
- Tách cột: `t | z_A | z_B = z_C = z_D | r_A | r_B = r_C = r_D | Δ_t`, đánh t = 0, 1 để khớp với Δ_t ở s03-12.
- Thêm một bấm cuối, hàng "**C cụt, t = 0**":
  - δ = 1/4, c = (1/5 + 1/5)/4 = 1/10;
  - z_A = 1/8, nên r_A = 1/10 + 1/10 = 1/5;
  - z_B = 5/24, nên r_B = 1/6 + 1/10 = 4/15.

  Các số này đã có trong hình s03-06, nên chạy tay sẽ đi qua mọi dòng của mã giả.
- Biến ẩn dụ đang chỉ có trong khung hình động thành dòng chữ cố định: "Trực quan. Mỗi trang giữ 4/5, nộp 1/5 vào quỹ chung; quỹ chia đều 1/20 cho mỗi trang".

### E2. Sửa s03-05 (lệch nhãn và hình)
- Tách dải tình trạng thành một hàng riêng, đặt dưới tiêu đề. Mỗi ô có hình thu nhỏ của chính đồ thị đó (C cụt, bẫy C, đường) và trạng thái "C cụt: đã sửa (phép bù) · bẫy C: đang sửa · đường: đang sửa".
- Bên dưới đặt ba cột nội dung với tiêu đề riêng:
  1. "Vì sao (B): bẫy C không cụt, bù = 0; C: 1/4 → 11/24 → 29/48 → 205/288 → 1";
  2. "Thoát bẫy: dịch chuyển";
  3. "Phá nhịp chẵn lẻ".
- Hình giữa: từ C vẽ **bốn** mũi tên đứt tới A, B, C, D, mỗi mũi tên ghi "(1−β)/4 = 1/20", cùng khuyên liền "β: theo liên kết, ở lại C". Giữ dải năm ô "≈ 1 lần mỗi 5 bước".
- Viết lý do (B) thành một dòng chữ trên trang, không để riêng trong hình.

### E3. Trực giác "co" (s03-10, s03-11)
- **Câu Trực quan s03-10:** "Hai điểm xuất phát bất kỳ: phần chung (1−β)u giống nhau nên trừ nhau mất; phần còn lại là βM̄(x−y): chia điểm không làm lệch lớn lên, **nhân β làm lệch nhỏ đi β lần**."
- **Hình s03-11** vẽ lại thành ba hàng trên đồ thị đường A–B–C (ghi rõ tên đồ thị):
  1. **Điểm xuất phát:** x = (2/3, 0, 1/3) viền liền, y = (0, 2/3, 1/3) viền đứt, cột có nhãn A, B, C và số. Sửa chú thích thành "x: viền liền, y: viền đứt".
  2. **Tách F:** mỗi cột F(x), F(y) là cột chồng hai khúc. Khúc "phần chung 1/15" tô cùng một màu tím ở cả hai, chú "giống nhau: trừ nhau mất". Khúc "4/5·M̄x" và "4/5·M̄y" khác nhau. Số: F(x) = (1/15, 13/15, 1/15), F(y) = (1/3, 1/3, 1/3).
  3. **Hiệu:** x − y = (+2/3, −2/3, 0), ‖·‖ = 4/3. Chia điểm cho (−1/3, +2/3, −1/3), ‖·‖ vẫn **4/3**, chú "không giãn". Nhân 4/5 cho ‖·‖ = **16/15**, chú "co β".

  Trên đồ thị đường, bước chia điểm giữ nguyên chuẩn của hiệu, nên toàn bộ phần co đến từ β. Vì thế đường "co đúng β" ở s03-10 là trường hợp xấu nhất.
- Hai vạch nét đứt ghi "r*_A = r*_C = 7/27", "r*_B = 13/27". Giữ ô "vì sao không giãn" (+1, 0, −1 → 0).

### E4. Nối tốc độ với ví dụ và cho ra vòng 21 (s03-10, s03-12)
Thêm vào hình log ở s03-10 một hộp nhỏ: "tốc độ thật = β × hệ số lệch của một vòng chia điểm":
- bốn trang: lệch × (−½) (s02-06), nên 4/5 · ½ = **0,4**;
- đường: lệch × (−1) (s02-11), nên **0,8** = β;
- C cụt chỉ bù: β = 1, lệch × (−¼), nên **Δ ÷ 4** (giải thích luôn dòng mới ở s03-03).

Ghi tên trục dọc "sai số ‖rᵗ − r*‖₁". Thêm "bốn trang:" vào nhãn đường chấm.

Ở s03-12, viết lại dòng ví dụ: "Bốn trang, **β = 4/5, ε = 10⁻⁸**: τ = ε/4; Δ_t = (1/5)·0,4ᵗ (s03-08: 1/5 → 2/25); Δ₂₀ ≤ τ, nên trả ở **vòng 21**; cận định lý: 86." Sau đó viết dòng "β = 0,85" riêng: "K = 118 bảo đảm ε với mọi đồ thị; dừng theo τ thường sớm hơn (bốn trang: 23; web: cỡ 50); dừng theo điều kiện nào đến trước thì sai số vẫn ≤ ε". Dòng này nối luôn với s06-01 và s06-05.

### E5. Mã giả PAGERANK đủ bước (s03-07)
Khung trái còn chỗ cho khoảng 7 dòng:
```
PAGERANK(G, β, τ, K)
1 rᵢ ← 1/n mọi i
2 với t = 0, …, K−1:
3   r' ← MỘT-VÒNG-DỊCH-CHUYỂN(G, r, β)
4   Δ ← ĐỘ-THAY-ĐỔI(r, r')
5   r ← r'
6   nếu Δ ≤ τ: trả (r, t+1)
7 trả (r, K)
```
(Dòng in đậm: chỗ khác LẶP-LŨY-THỪA.) Trong MỘT-VÒNG-DỊCH-CHUYỂN, sửa dòng 4–5 thành "zᵢ ← β zᵢ + c, mọi i; trả z" để khớp với câu "16n byte". Thêm một dòng chú: "không lập ma trận βM̄ + (1−β)/n: ma trận đặc, 8n² byte".

### E6. Cài đặt và đánh giá: gom lại, không thêm trang (xem F)
- **Trang Cài đặt: PageRank** (bảng, không có mã):

  | Điểm | Lưu ý |
  |---|---|
  | không lập ma trận đặc | dùng δ, c, chỉ thêm 2n phép |
  | nút cụt phải có trong danh sách | thiếu thì δ sai; C cụt bỏ bù: tổng F(u) = 4/5 |
  | δ tính từ r cũ | trước khi ghi điểm mới |
  | ghi β z + c đè lên z | giữ 16n byte |
  | kiểm tổng mỗi vòng | Σ = 1; lệch là thiếu nút cụt hoặc trôi số thực |

- **Trang Đánh giá:**
  - bất biến ba ô: khởi tạo u là phân phối / duy trì F giữ không âm, tổng 1 / kết thúc r là phân phối;
  - chi phí một vòng: 4n+m phép toán, 16n byte;
  - tốt nhất 1 vòng, kèm lý do: mọi trang cụt thì M̄ = u·1ᵀ, nên F(r) = u = r*;
  - xấu nhất theo cận: 86 / 118 vòng; đồ thị đường đạt đúng β;
  - thực tế: bốn trang 21; web cỡ 50;
  - một dòng đánh đổi β: β nhỏ hội tụ nhanh nhưng điểm sát phân phối đều; β lớn giữ cấu trúc liên kết nhưng chậm; thực tế chọn 0,85.

### E7. Gỡ sự trùng 1/5, 4/15 (s03-06, s03-09)
Ở s03-09, thêm cột "chỉ bù (β = 1)" vào bảng: C cụt (1/5, 4/15, 4/15, 4/15) = (14,4; 19,2; 19,2; 19,2)/72, đặt cạnh (15, 19, 19, 19)/72. Ghi β = 4/5 trên tiêu đề bảng. Ở s03-06, thêm chú nhỏ dưới cột C cụt: "vòng 1 tình cờ trùng giới hạn của phép bù; vòng sau đổi (s03-09)".

### E8. Các sửa nhỏ
- s03-00: "Sửa mất điểm ở nút cụt, bẫy và chu trình".
- s03-01: đưa Trực quan lên đầu; chú "1_D: bằng 1 ở nút cụt"; vẽ mũi tên bù thành đường cong màu riêng, mỗi mũi ghi 1/16, giữ nguyên các cạnh gốc A→C, D→C.
- s03-03: ghi số 13/48, 17/64 trên mũ vòng 2, 3; một dòng "B = C = D: hàng B, C, D của M̄ khớp với hàng của M₀ ở Bài tập 03.1, thêm ¼ như nhau".

---

## F. Trình tự đề xuất và ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng hiện có 13 (Mạch 1) + 13 + 14 + 12 + 12 + 8 = **72 trang**, không kể Mạch 7, tức **đã chạm trần**. Lần trước con số này được tính là 71. Vì vậy mọi trang thêm phải được bù bằng một trang gộp. Đề xuất dưới đây **giữ đúng 14 trang**.

| Mới | Nội dung | Nguồn | Vai trò |
|---|---|---|---|
| 1 | Tiêu đề (bỏ "rò") | s03-00 | — |
| 2 | Dải tình trạng + vấn đề C cụt + ý tưởng bù (trực quan trước) | s03-01 | bài toán, ví dụ, ý tưởng (bù) |
| 3 | Mã giả bù + 4n+m | s03-02 | mã giả, chi phí (bù) |
| 4 | Chạy tay bù (nhãn mũ, B = C = D, Δ÷4) | s03-03 | ví dụ (bù) |
| 5 | **Gộp**: câu hỏi bẫy C (bấm 0) → lời giải có lý do → β / 1−β, hình E2 | s03-04 + s03-05 | hạn chế của bù; ý tưởng PageRank. **Gộp được 1 trang** |
| 6 | Bài toán PageRank: F ba phần, khung Đầu vào/Đầu ra, dạng ma trận βM̄r + (1−β)u, chú E7 | s03-06 + câu Mệnh đề của s03-09 | bài toán |
| 7 | Định lý co (phát biểu: duy nhất) + ý tưởng chứng minh, hình E3 | s03-10 (phát biểu) + s03-11 | tính chất có chứng minh, đứng **trước** mã giả |
| 8 | Mã giả PAGERANK đủ bước (E5) | s03-07 | mã giả |
| 9 | Chạy tay (E1, thêm hàng C cụt) | s03-08 | ví dụ chạy tay |
| 10 | Ba đồ thị hỏng đã sửa + bảng r* có cột "chỉ bù" | s03-09 (hình, bảng) | kiểm chứng |
| 11 | **Cài đặt: PageRank** (E6) | dùng trang gộp được ở dòng 5 | cài đặt |
| 12 | Đánh giá: bất biến, chi phí, tốt nhất / xấu nhất / thực tế; hình log và hộp tốc độ (E4); đánh đổi β | s03-10 (hình log) + vế "Tốc độ" của s03-11 | đánh giá |
| 13 | Ngưỡng dừng theo ε: hệ quả + mã giả rút gọn (τ ← (1−β)ε/β; K ← ⌈ln(ε/2)/ln β⌉) + vòng 21 + K và τ | s03-12 | cải tiến (vòng rút gọn) |
| 14 | Bài tập 03.2 | s03-13 | bài tập |

Trang mới duy nhất (Cài đặt) được bù bằng việc gộp s03-04 vào s03-05. Phát biểu định lý chuyển lên trang 7. Hình log và vế "tốc độ" chuyển xuống trang 12. Tổng vẫn 14 trang, phần giảng vẫn 72.

---

## G. Chấm điểm

Ý 1 và ý 3 của mục Kể lại chưa làm được đầy đủ chỉ từ mặt trang: còn các ô "không rút ra được" ở s03-03, s03-07, s03-10, s03-11, s03-12. Vì vậy ba tiêu chí bị chặn đều dưới 9. Các câu chữ thêm vào có giúp một chút ở phần liên kết ví dụ–toán và trực giác co. Ngược lại, lỗi nhãn ở s03-08 vẫn còn, và có thêm hai lỗi hình mới (s03-05, s03-01).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

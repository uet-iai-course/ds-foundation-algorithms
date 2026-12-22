# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 9 trang (lec12-s04-00, lec12-s04-00b, lec12-s04-01, lec12-s04-01b, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 9 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-00b, lec12-s04-01, lec12-s04-01b, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-01). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 4: "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (lec12-s04-00 … lec12-s04-06, 9 trang)

## Kể lại như sinh viên

*Tôi đã học mạch 1–3. Ở s01-09 tôi đã gặp ví dụ Finance và lương 80 000: "lọc sau 8,2 ms, giao trước 4,1 ms, chưa kể đọc danh sách". Phần dưới đây tôi chỉ kể lại từ ảnh và chữ trên 9 trang của mạch 4.*

### 1. Ý đồ của phần này

Truy vấn có hai điều kiện: "khoa Comp. Sci." và "lương ≥ 90 000". Mỗi điều kiện có một chỉ mục trả về tập định danh. Bài toán là lấy các bản ghi thỏa cả hai mà đọc ít khối nhất (s04-00).

Trang s04-00b so hai cách:
- **lọc sau:** đọc L₁, rồi đọc khối 1, 3, 4; mất 16,4 ms;
- **giao trước:** đọc L₁ và L₂, giao trong bộ nhớ, rồi chỉ đọc khối 4; mất 12,3 ms.

Hai ngoặc "+1 đọc L₂" và "−2 khối" cho tôi thấy ngay: giao trước tốn thêm một lần đọc để bỏ được hai lần đọc. Muốn giao nhanh thì xếp hai danh sách theo định danh rồi trộn bằng hai con trỏ (TRỘN). Phần này đi theo thứ tự: ví dụ → tính chất → CHỌN-HỘI và LỌC-SAU → TRỘN → chạy tay → mã Python → tính đúng và chi phí → bài tập.

Những chỗ tôi không kể lại được:
- **Khi nào giao trước thắng, khi nào hòa hoặc thua: không rút ra được từ trang chiếu (lec12-s04-00b, lec12-s04-01b, lec12-s04-05).** Tôi chỉ có một ví dụ, và trong ví dụ đó giao trước thắng. Theo kiểu đếm ở s04-00b, tôi tự tính lại ví dụ Finance ở s01-09, có cộng tiền đọc danh sách:
  - lọc sau: L₁ + khối 1, 3 = 3 lần đọc;
  - giao trước: L₁ + L₂ + khối 3 = 3 lần đọc.

  Hai cách hòa nhau. Mạch 6 (s06-01b) cũng ghi "Finance… giao trước: 3 khối, 12,3". Nhưng không trang nào của mạch 4 nói ra điều này.
- **Bài toán chỉ nói "thỏa mọi điều kiện", vậy TRỘN làm ∪ để làm gì: không rút ra được từ trang chiếu (lec12-s04-00, lec12-s04-02).** Với ∖ thì s04-03 có giải thích "Comp. Sci. và không lương từ 90 000". Với ∪ thì không có câu nào.

### 2. Các phương pháp và thuật toán

**(a) LỌC-SAU** (s04-00b, s04-01b), thuật toán phụ
- **Ý tưởng:** đọc mọi khối chứa bản ghi của điều kiện thứ nhất, rồi kiểm điều kiện thứ hai trong bộ nhớ.
- **Các bước:**
  1. Đọc danh sách Comp. Sci. [1, 7, 11].
  2. Đọc khối 1, 3, 4.
  3. Giữ bản ghi 11.
- **Chi phí (mới ở vòng này):** "đọc L₁" cộng "c₁ khối bản ghi". Tôi kể lại được ý nghĩa.
- **Còn thiếu:**
  - Trang không thế số. Thay b₁ = 1, c₁ = 3 để ra 16,4 ms là tôi tự làm. **Việc nối công thức với thanh 16,4 ms: không rút ra được từ trang chiếu (lec12-s04-01b).**
  - Nên chọn điều kiện nào làm φ₁ (chọn c₁ nhỏ): **không rút ra được từ trang chiếu (lec12-s04-01b).**

**(b) CHỌN-HỘI** (s04-01b)
- **Ý tưởng:** giao hai tập định danh trong bộ nhớ, rồi chỉ đọc khối của phần giao.
- **Các bước:**
  1. Lấy L₁, L₂.
  2. Xếp theo định danh.
  3. TRỘN với ∩ được {11}.
  4. Đọc khối 4.
- **Khác LỌC-SAU:** tốn thêm một lần đọc danh sách L₂, bù lại bỏ được các khối không có kết quả.
- **Còn thiếu:**
  - Dòng "▷ xếp theo định danh" vẫn chỉ là chú thích, không phải lời gọi. Tôi không biết nó xếp L₂ hay xếp cả hai danh sách, và xếp tốn bao nhiêu phép so.
  - Hàm không có dòng "trả".
  - LỌC-SAU có công thức chi phí, còn CHỌN-HỘI thì không. **Chi phí tổng của CHỌN-HỘI: không rút ra được từ trang chiếu (lec12-s04-01b).** Tôi phải ghép 8,2 ms ở s04-05 với một lần đọc khối 4 thì mới ra 12,3 ms.

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02 → s04-05), thuật toán chính
- **Ý tưởng:** hai danh sách đều tăng. So hai số đang đứng đầu. Số nhỏ hơn chắc chắn không có ở danh sách kia. Xuất nó hay không tùy phép toán, rồi tiến con trỏ của nó.
- **Các bước:**
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Chừng nào cả hai danh sách còn phần tử thì so hai số đang trỏ:
     - bằng nhau: ∩ và ∪ xuất, tiến cả hai con trỏ;
     - L₁ nhỏ hơn: ∪ và ∖ xuất, tiến i;
     - L₂ nhỏ hơn: chỉ ∪ xuất, tiến j.
  3. Khi một danh sách hết, xuất phần còn lại theo bảng ✓.
- **Chạy tay (s04-03):** tôi theo được đủ năm phép so ①–⑤ nhờ tam giác i, j và cột "i tiến / j tiến". Kết quả là {1, 7} cho ∖ và {11} cho ∩.
- **Vì sao số nhỏ hơn không có ở bên kia:** s04-05 có đủ hai vế, kèm số liệu lần so 4: [2, 4] < 7 < [11]. Tôi kể lại được.
- **Số phép so: không rút ra được từ trang chiếu (lec12-s04-03, lec12-s04-05).**
  - Trang chỉ ghi "5 = 3 + 3 − 1, nhiều nhất".
  - Vì sao có −1, khi nào ít nhất, công thức tổng quát cho hai danh sách bất kỳ: không trang nào nói.
  - Sang mạch 5, tôi gặp ngay "TRỘN tốn tới 10 000 phép so" (s05-00) và "tới |L₁|+|L₂|−1" (s05-03b), nhưng mạch 4 chưa từng dạy kết quả này.

**(d) Phủ định** (s04-01, s04-06)
- "¬φ: định danh còn tồn tại trừ L(φ)" tức là phép ∖ với tập mọi định danh. Tôi hiểu được.
- **Lấy "mọi định danh còn tồn tại" từ đâu: không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-06).** Bitmap tồn tại phải đến mạch 5 mới có.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| Thanh 16,4 / 12,3 ms, ngoặc −2 khối, +1 đọc L₂ (s04-00b) | Mỗi đoạn là một lần đọc rời: 4 ms định vị cộng 0,1 ms truyền. Giao trước bớt 2 đoạn, thêm 1 đoạn. | Vì sao đọc một danh sách chỉ tốn đúng một lần đọc: **không rút ra được (lec12-s04-00b).** |
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương, nên phải xếp lại theo định danh. | Trang không ghi định danh nào có mức lương nào nên tôi không kiểm được. Chi phí của bước xếp: **không rút ra được.** |
| LỌC-SAU: (t_S + b₁t_T) + c₁(t_S + t_T) (s04-01b) | (1) đọc danh sách L₁: định vị một lần, truyền b₁ khối. (2) mỗi khối bản ghi là một lần đọc rời. | b₁ chỉ được định nghĩa ở s04-05. c₁ chỉ có nhãn "khối bản ghi". Trang không thế số để ra 16,4. |
| Bảng ✓ (s04-02) | Kết quả của phép so quyết định có xuất hay không. | Đủ. |
| 5 = 3 + 3 − 1, nhiều nhất (s04-03) | Năm phép so cho hai danh sách dài 3. | Vì sao có −1, vì sao là nhiều nhất: **không rút ra được (lec12-s04-03).** |
| Bất biến (i) "đã xét < min(L₁[i], L₂[j])", (ii) "xuất đúng" (s04-05) | Mọi số đã đi qua đều nhỏ hơn hai số đang trỏ. | (ii) "xuất đúng" là đúng theo nghĩa nào thì không nói. Trang ghi "đã xét", còn s04-03 ghi "đã vượt qua". |
| L₂[..j−1] < L₁[i] < L₂[j..] (s04-05) | L₁[i] nằm giữa phần đã qua và phần chưa qua của L₂, nên không có trong L₂. | Thiếu vế kết "⇒ L₁[i] ∉ L₂". Tôi tự suy ra được. |
| Kết thúc i > \|L₁\| hoặc j > \|L₂\| (s04-05) | Một danh sách đã hết. | Vì sao phần còn lại xuất theo cột < hoặc > là đúng: **không rút ra được (lec12-s04-05).** |
| 2t_S + (b₁+b₂)t_T = 8,2 ms (s04-05) | (1) hai lần định vị, (2) truyền các khối của hai danh sách. | "b_k: khối của L_k" chưa nói rõ là khối danh sách hay khối bản ghi. Ở s04-03, "khối 1, 3, 4" ghi ngay dưới L₁. Việc 8,2 + 4,1 = 12,3 khớp với thanh ở s04-00b: **không rút ra được.** |
| ¬φ = định danh còn tồn tại trừ L(φ) (s04-06) | Phủ định là phép hiệu với tập mọi định danh. | Đủ. |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

Vòng này **sửa rất ít**: chỉ ba thay đổi nhỏ. Phần lớn trang giữ nguyên so với bản được nhận xét lần trước.

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| 1. Đưa lại biên số phép so, có hình lưới đường đi (s04-05) | **Chưa làm** | Đây là chỗ lùi của vòng trước và đến nay vẫn còn. s05-00, s05-03b, s06-02 và s06-04 đều dùng biên này, nhưng mạch 4 chưa từng phát biểu nó. |
| 2. Điều kiện giao trước thắng, ví dụ Finance hòa | **Làm một phần nhỏ** | Đã có hai ngoặc "−2 khối" và "+1 đọc L₂" ở s04-00b. Ngoặc gọn, đặt đúng chỗ, giúp thấy được cán cân. Chưa có dòng tổng quát và hàng Finance. Ghi chú "chưa kể đọc danh sách" ở s01-09 gỡ được một phần mâu thuẫn giữa 4,1 và 12,3, nhưng s04-00b không nói "nay tính cả đọc danh sách". |
| 3. Định nghĩa b_k, giải thích 2t_S, nối 8,2 với 12,3 | **Chưa làm** | Vẫn chỉ ghi "b_k: khối của L_k". |
| 4. Hàm con có tên; chi phí cho LỌC-SAU | **Làm một phần** | Đã thêm công thức LỌC-SAU có ngoặc (1), (2), đúng kiểu ở mạch 1–3. Chú thích đổi thành "▷ xếp theo định danh", rõ hơn chữ "xếp tăng". Còn thiếu: tên TRA-CHỈ-MỤC / XẾP / ĐỌC-KHỐI, dòng "trả", chi phí CHỌN-HỘI, thế số ra 16,4, định nghĩa c₁. |
| 5. Trang cải tiến và câu chuyển sang mạch 5 | **Chưa làm** | |
| 6. Bài toán gồm "và, hoặc, không" (s04-00) | **Chưa làm** | |
| Hiện dần ở s04-00b và s04-05 | **Chưa làm** | Câu hỏi và kết luận ở s04-00b vẫn hiện cùng lúc. |
| Tên người, mũi tên "2 → 11 → 4" | **Chưa làm** | |
| s04-01: cột hệ quả, ví dụ bit Comp. Sci. | **Chưa làm** | |
| Trang ý tưởng vạch quét | **Chưa làm** | |
| s04-03: dải "chỉ ở L₂", lý do "nhiều nhất" | **Chưa làm** | |
| s04-04: một cột, khung lưu ý | **Chưa làm** | |
| s04-05: vế "∉ L₂", lý do kết thúc, bộ nhớ, đổi tiêu đề | **Chưa làm** | |
| s04-06: gợi ý cho câu phần tử trùng | **Chưa làm** | |

---

## Những chỗ cần sửa trước hết

### 1. Số phép so của TRỘN: phát biểu, chứng minh, có hình (s04-05, s04-03, trang ý tưởng mới)

Có một cách nhìn vừa trực quan vừa cho ngay cả hai biên, nên dùng nó làm xương sống.

**Phát biểu:** "Mỗi phép so vượt qua đúng một giá trị *khác nhau* trên trục định danh. TRỘN dừng khi danh sách có số lớn nhất nhỏ hơn đã hết. Vậy số phép so bằng số giá trị khác nhau của L₁ ∪ L₂ không vượt quá min(max L₁, max L₂)."

Kiểm trên các ví dụ:

| Ví dụ | Hợp các giá trị đến ngưỡng | Số phép so |
|---|---|---|
| [1, 7, 11] và [2, 4, 11] | {1, 2, 4, 7, 11} | 5 |
| Finance [2, 9] và lương 80 000 [9, 12] | {2, 9} | 2 |
| [1, 7, 11] và [1, 7, 11] | {1, 7, 11} | 3 |

**Hệ quả, ghi thành hai dòng trên s04-05:**
- **Tốt nhất:** min(|L₁|, |L₂|) phép so, vì danh sách hết trước bị vượt qua trọn vẹn.
- **Xấu nhất:** |L₁| + |L₂| − 1 phép so. Giá trị lớn nhất của danh sách còn lại không bao giờ bị vượt qua, trừ khi nó trùng với giá trị kia; khi trùng thì hai giá trị được đếm một lần.
- Thêm một dòng nối: "takes: 5 000 + 5 000 − 1 = 9 999 (mạch 5)".

**Hình cho trang ý tưởng (mới, đặt trước s04-02):**
- Trục định danh 1…12. Chấm L₁ (1, 7, 11) vẽ trên trục, chấm L₂ (2, 4, 11) vẽ dưới trục.
- Một vạch đứt trượt sang phải qua từng lượt bấm, dừng ở các điểm 1 → 2 → 4 → 7 → 11. Phần bên trái vạch tô xám, ghi "đã vượt qua".
- Đến lượt ④: hiện khung "trái vạch 2, 4 < 7; phải vạch 11 > 7 ⇒ 7 ∉ L₂".
- Lượt cuối: đếm 5 điểm dừng = 5 phép so. Thêm một hàng phụ cho [1, 3, 5] và [2, 4, 6]: vạch dừng ở 1…5 rồi thôi, số 6 không bị chạm ⇒ 3 + 3 − 1.

Hình này cho dòng "duy trì" ở s04-05 một hình đi kèm, và cho dòng "5 = 3 + 3 − 1, nhiều nhất" ở s04-03 một lý do. Ở s04-03 nên đổi thành: "5 = 3 + 3 − 1: mỗi giá trị khác nhau một phép so; nhiều nhất vì hai số cuối trùng nhau".

### 2. Chi phí đầy đủ của hai cách và điều kiện giao trước thắng (s04-01b)

Dưới hai khung mã giả, đặt hai công thức song song cùng màu, cùng kiểu ngoặc:

- CHỌN-HỘI: (2t_S + (b₁+b₂)t_T)₍₁₎ + (c_R(t_S+t_T))₍₂₎. Ví dụ: 8,2 + 4,1 = **12,3 ms**.
- LỌC-SAU: (t_S + b₁t_T)₍₁₎ + (c₁(t_S+t_T))₍₂₎. Ví dụ: 4,1 + 3 · 4,1 = **16,4 ms**.
- Chú thích ký hiệu: "b_k: số khối chứa *danh sách định danh* L_k (3 định danh vừa 1 khối ⇒ b_k = 1; danh sách nằm liền ⇒ 1 lần định vị). c₁, c_R: số khối *bản ghi* chứa bản ghi của L₁ và của R."
- Một dòng kết luận, hiện ở lượt bấm cuối: "giao trước rẻ hơn ⇔ (c₁ − c_R)(t_S+t_T) > t_S + b₂t_T. Với b₂ = 1 thì cần bỏ được ít nhất 2 khối."
- Hai hàng minh họa:
  - Comp. Sci.: 3 − 1 = 2 ⇒ thắng 4,1 ms.
  - Finance (s01-09): 2 − 1 = 1 ⇒ **hòa 12,3 = 12,3**. Ghi kèm "khớp với s06-01b".

Khi đã có các dòng này ở s04-01b, phần chi phí ở s04-05 chỉ còn là số phép so và bộ nhớ, không phải lặp lại.

### 3. Hàm con có tên và chạy tay ngay sau CHỌN-HỘI (s04-01b)

Viết lại CHỌN-HỘI:

```
CHỌN-HỘI(φ₁, φ₂)
  L₁ ← TRA-CHỈ-MỤC(φ₁)
  L₂ ← XẾP(TRA-CHỈ-MỤC(φ₂))   ▷ chỉ mục lương trả theo lương
  R ← TRỘN(L₁, L₂, ∩)          ▷ trang sau
  trả ĐỌC-KHỐI(R)
```

Dưới khung thêm một dòng chạy tay: "L₁ = [1, 7, 11]; XẾP([2, 11, 4]) = [2, 4, 11]; R = {11}; đọc khối 4".

### 4. Trang cải tiến và câu chuyển sang mạch 5 (trang mới trước s04-06)

Trang này đi vòng rút gọn: ý tưởng, mã giả ngắn, độ phức tạp. Nội dung:
- **Danh sách lệch kích thước:** tìm nhị phân từng số của danh sách ngắn trong danh sách dài, khoảng |ngắn| · log₂|dài| phép so.
- **Nhiều hơn hai điều kiện:** bắt đầu giao từ hai danh sách ngắn nhất.
- **Câu chuyển:** "takes: 5 000 + 5 000 ⇒ tới 9 999 phép so. Có cách nhanh hơn không? → mạch 5".

### 5. Bài toán gồm "và, hoặc, không" (s04-00)

Viết lại như s01-09: "điều kiện nối bằng và, hoặc, không". Thêm vào từ khóa: "∩: và · ∪: hoặc · ∖: và không".

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Gọn: tập định danh → bản ghi thỏa, đọc ít khối nhất. | Lệch nhẹ: chỉ có "và", trong khi TRỘN làm cả ∪ và ∖. |
| Ví dụ | s04-00b | Lưới 12 ô, hai thanh thời gian, hai ngoặc mới. | Đạt về vị trí. Không hiện dần. Chưa có tên người. L₁, L₂ xuất hiện trước khi được định nghĩa. |
| Ứng dụng thực tế | s04-00 (từ khóa), s04-00b (kết luận) | Một vế câu: "hệ CSDL giao tập con trỏ…". | **Lệch:** chưa nói được vai trò thật: bộ tối ưu truy vấn chọn giữa hai cách theo chi phí, máy tìm kiếm dùng TRỘN cho "a AND b". Chữ "con trỏ" lẫn với "định danh". |
| Tính chất (có chứng minh) | s04-01 | Năm dòng cụm từ, không đổi. | **Lệch:** không có lập luận, không có hệ quả. Hai dòng "định danh liên tiếp" và "số giá trị" chỉ dùng đến ở mạch 5. |
| Ý tưởng | phụ đề s04-01b, s04-02 | Mỗi thuật toán một câu. | **Lệch:** không có hình ý tưởng cho TRỘN (xem mục cần sửa 1). |
| Mã giả đủ bước, hàm con có tên | s04-01b, s04-02 | CHỌN-HỘI gọi TRỘN; TRỘN đầy đủ, có bảng ✓. | Lệch một phần: hàm con không có tên, không có dòng "trả", bước xếp chỉ là chú thích. |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 (TRỘN) | 6 lượt bấm, i/j, ①–⑤. | Đạt cho TRỘN. **Lệch cho CHỌN-HỘI:** chạy tay chỉ có ở s04-00b, nằm *trước* mã giả. Thiếu dải "chỉ ở L₂". |
| Cài đặt | s04-04 | Python đủ ba nhánh. | Gần đạt: chỉ có một dòng lưu ý. Cột phải mở đầu bằng `else:` thụt sâu nên khó ghép với cột trái. |
| Đánh giá | s04-05 | Bất biến, duy trì có ví dụ, kết thúc, chi phí đọc danh sách. | **Lệch nặng:** không có tốt nhất, xấu nhất, trung bình của số phép so; không có bộ nhớ; (ii) mơ hồ; kết thúc không có lý do; tiêu đề "Tính đúng" mà trang chứa cả chi phí. |
| Cải tiến | — | Không có. | **Lệch.** |
| Bài tập cuối mạch | s04-06 | Hai câu, một gợi ý. | Gần đạt: câu phần tử trùng chưa có gợi ý. |
| Thuật toán phụ (LỌC-SAU), vòng rút gọn | s04-01b | Mã giả, và nay có chi phí. | Gần đạt: chưa có câu ý tưởng riêng (phụ đề là của CHỌN-HỘI), chưa thế số. |

---

## Góp ý theo trang

### lec12-s04-00
- Sửa câu bài toán theo mục cần sửa 5. Từ khóa "hệ CSDL" đổi thành "bộ tối ưu truy vấn của hệ CSDL".

### lec12-s04-00b
- **Hiện dần 4 lượt:**
  1. lưới và hai hàng đánh dấu;
  2. thanh lọc sau;
  3. thanh giao trước, kèm hai ngoặc;
  4. kết luận.
- Ghi tên dưới ô như s01-09, s05-01 (1 Srinivasan … 11 Brandt). Bên phải hàng lương thêm nhãn nhỏ "chỉ mục trả 2 → 11 → 4 (theo lương)".
- Chú giải dưới thanh: "L₁, L₂: danh sách định danh, mỗi danh sách 1 khối; nay tính cả đọc danh sách (s01-09 chưa tính)".
- Kết luận: "tập con trỏ" → "tập định danh". Thêm vế "khi bỏ được nhiều khối hơn số lần đọc thêm cho L₂ (s04-01b)".

### lec12-s04-01
- Thêm cột "Dùng ở", hiện từng dòng:
  - xếp → XẾP trong CHỌN-HỘI;
  - hội khớp ít → điều kiện thắng ở s04-01b. Thay câu đang lặp s04-00b bằng lập luận "R ⊆ L₁ ⇒ c_R ≤ c₁";
  - liên tiếp, số giá trị → mạch 5;
  - phủ định → s04-06.
- Ví dụ bit đổi sang Comp. Sci.: {1, 7, 11} = 100000100010, khớp với s05-03.

### lec12-s04-01b
- Làm mục cần sửa 2 và 3. Định nghĩa b₁ và c₁ ngay trên trang này, vì đây là lần đầu chúng xuất hiện.
- Lưu ý chữ c đã dùng ở mạch 3, trong (1 + c). Có thể đổi thành n₁, n_R ("số khối bản ghi") để tránh trùng.

### Trang mới trước lec12-s04-02: ý tưởng vạch quét
- Mô tả ở mục cần sửa 1.

### lec12-s04-02
- Ngay dưới bảng ✓ ghi: "∩: và · ∪: hoặc · ∖: và không".

### lec12-s04-03
- Thêm dải thứ ba "chỉ ở L₂: 2, 4" và dòng "∪ = gộp ba dải".
- Sửa câu "nhiều nhất" theo mục cần sửa 1.
- Bên cạnh "đọc: khối 4" ghi "12,3 ms"; bên cạnh "lọc sau: khối 1, 3, 4" ghi "16,4 ms".

### lec12-s04-04
- Gộp lại một cột với cỡ chữ nhỏ hơn, hoặc ở đầu cột phải ghi `# (tiếp, trong while)`.
- Khung lưu ý, mỗi ý có đường chỉ vào đúng dòng mã:
  - `<` thay cho `≤` vì chỉ số từ 0;
  - `so` là tham số để đếm phép so, khớp với số 5;
  - `hieu` không đối xứng;
  - mã không kiểm đầu vào có tăng nghiêm ngặt hay không, nối với s04-06.

### lec12-s04-05
- Đổi tiêu đề thành "Tính đúng và chi phí". Hiện dần: bất biến → duy trì → kết thúc → số phép so → bộ nhớ.
- (ii): "kq = các phần tử của L₁ ⊙ L₂ đã vượt qua, theo thứ tự tăng". Đổi "đã xét" thành "đã vượt qua" cho khớp s04-03.
- Duy trì: thêm "⇒ L₁[i] ∉ L₂ ⇒ xuất theo cột <".
- Kết thúc: "L₁ hết ⇒ L₂[j..] > mọi số của L₁ ⇒ xuất theo cột >".
- Thay dòng "phép so" bằng hai biên ở mục cần sửa 1.
- Bộ nhớ: "đọc tuần tự, mỗi danh sách một khối đệm ⇒ trộn được cả danh sách lớn hơn bộ nhớ".

### Trang mới: cải tiến
- Nội dung ở mục cần sửa 4.

### lec12-s04-06
- Gợi ý cho câu đầu: "chạy tay: số 2 được xuất mấy lần? Sau phép so 2 với 2, bất biến 'đã vượt qua < min' còn đúng không?"
- Gợi ý (a): "¬(city < Brooklyn) cũng là city ≥ Brooklyn: dùng B+-Tree theo khoảng (mạch 2)". Như vậy sinh viên không chỉ nghĩ tới phép hiệu.

---

## Đề xuất thứ tự trang

1. s04-00: bài toán (và, hoặc, không).
2. s04-00b: ví dụ, hiện dần.
3. s04-01: tính chất kèm cột "dùng ở".
4. s04-01b: CHỌN-HỘI và LỌC-SAU, hàm con có tên, chạy tay một dòng, hai công thức chi phí, điều kiện thắng, hàng Finance hòa.
5. **Mới:** ý tưởng vạch quét.
6. s04-02: TRỘN.
7. s04-03: chạy tay, ba dải, lý do "nhiều nhất".
8. s04-04: cài đặt có khung lưu ý.
9. s04-05: tính đúng đủ ba bước, biên số phép so, bộ nhớ.
10. **Mới:** cải tiến và câu chuyển sang mạch 5.
11. s04-06: bài tập có gợi ý.

---

## Chấm điểm

Điểm gần như giữ nguyên so với lần trước, vì vòng này chỉ thêm công thức LỌC-SAU và hai ngoặc ở s04-00b. Biên số phép so, chi phí CHỌN-HỘI và điều kiện giao trước thắng vẫn không rút ra được từ trang chiếu, nên ba tiêu chí có điều kiện chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

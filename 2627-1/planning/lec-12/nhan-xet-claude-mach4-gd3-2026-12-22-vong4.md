# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 7 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 4: "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (lec12-s04-00 … lec12-s04-06)

## Kể lại như sinh viên

*Tôi đã học mạch 1–3. Ở s01-09 tôi gặp bài toán 2 với ví dụ Finance và lương 80 000, cùng hai con số "riêng Finance: 8,2 ms", "giao trước: 4,1 ms". Dưới đây tôi chỉ kể từ chữ và hình trên 7 trang của mạch 4.*

### 1. Ý đồ của phần này

Truy vấn có nhiều điều kiện, ví dụ "khoa Comp. Sci. và lương từ 90 000". Mỗi điều kiện có chỉ mục riêng, trả về một tập định danh. Bài toán là tìm các bản ghi thỏa mọi điều kiện mà đọc ít khối nhất (s04-00).

Theo s04-01, nếu lọc sau thì phải đọc khối 1, 3, 4. Nếu giao hai tập định danh trước thì chỉ phải đọc khối 4. Muốn giao nhanh thì xếp hai danh sách tăng dần rồi trộn bằng hai con trỏ. Mạch đi theo thứ tự: tính chất (s04-01), TRỘN (s04-02), chạy tay (s04-03), mã Python (s04-04), tính đúng và chi phí (s04-05), bài tập (s04-06).

Những chỗ tôi không kể lại được:
- **Giao trước có thật sự rẻ hơn lọc sau không, rẻ hơn bao nhiêu mili giây: không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-03, lec12-s04-05).**
  - Trang chỉ cho số khối (3 so với 1).
  - s04-05 chỉ cho 8,2 ms để đọc hai danh sách. Không có tổng của giao trước, cũng không có con số nào cho lọc sau.
  - Tôi còn dễ nhầm, vì "8,2 ms" cũng là con số của "riêng Finance" ở s01-09 và của "B+-Tree có đệm".
- **Bài toán chỉ nói "thỏa mọi điều kiện", tức chỉ có "và". Vậy sao thuật toán lại làm cả ∪ và ∖, và bài tập có phủ định? Không rút ra được từ trang chiếu (lec12-s04-00, lec12-s04-02).** s01-09 thì có nói "và, hoặc, không".
- **Năm dòng ở s04-01, mỗi dòng dẫn tới quyết định gì trong thuật toán: không rút ra được từ trang chiếu (lec12-s04-01).**

### 2. Các phương pháp và thuật toán

**(a) Lọc sau** (chỉ có tên, ở s04-01 và s04-03)
- Ý tưởng tôi đoán: tra chỉ mục Comp. Sci., đọc khối của từng bản ghi, kiểm lương trong bộ nhớ.
- Các bước, chi phí, và vì sao nó kém hơn: **không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-03).** Tôi chỉ khớp được "khối 1, 3, 4" với nhãn khối dưới các ô 1, 7, 11.

**(b) Giao trước** (quy trình của bài toán 2)
- Ý tưởng: lấy hai tập định danh, xếp, trộn, chỉ đọc khối của phần giao.
- Các bước tôi ghép được từ ba trang:
  1. Tra hai chỉ mục.
  2. Xếp lại [2, 11, 4] thành [2, 4, 11] (s04-01).
  3. TRỘN với ∩ được {11} (s04-03).
  4. Đọc khối 4: mũi tên "11 → khối 4, đọc: khối 4" ở s04-03.
- Không có hàm nào gọi lần lượt bốn bước này. XẾP và ĐỌC-KHỐI không có trong mã giả: **không rút ra được từ trang chiếu (lec12-s04-02).**

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02, s04-03, s04-04, s04-05)
- Ý tưởng: hai danh sách đều tăng, nên so hai số đang đứng đầu. Số nhỏ hơn chắc chắn không có ở danh sách kia. Xuất hay không tùy phép toán, rồi tiến con trỏ của số đó.
- Các bước:
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Khi cả hai danh sách còn phần tử, so hai số đang trỏ:
     - bằng nhau: giao và hợp xuất; tiến cả hai con trỏ;
     - số bên L₁ nhỏ hơn: hợp và hiệu xuất; tiến con trỏ L₁;
     - số bên L₂ nhỏ hơn: chỉ hợp xuất; tiến con trỏ L₂.
  3. Khi một danh sách hết, xuất phần còn lại theo bảng ✓.
- s04-03 cho tôi theo được năm phép so nhờ tam giác i, j, các vòng tròn ①–⑤ và cột "i tiến / j tiến". Tôi thấy 1 và 7 rơi vào dải ∖, 11 rơi vào dải ∩, và lời giải là {1, 7}.
- Vì sao số nhỏ hơn không có ở bên kia:
  - Dòng mới "L₂[..j−1] < L₁[i] < L₂[j..]" ở s04-05 cho tôi thấy cần hai vế.
  - Vế phải tôi hiểu: L₂ tăng.
  - Vế trái (vì sao mọi số đã bị vượt qua của L₂ đều nhỏ hơn L₁[i]) thì trang không nói: **không rút ra được từ trang chiếu (lec12-s04-05).**
  - Dòng này cũng không ghi nó dành cho trường hợp nào ("L₁[i] nhỏ hơn"), và không có dòng cho trường hợp đối xứng.
- Mã Python (s04-04): tôi thấy chỉ số từ 0, `so` trả −1/0/1, và phần còn lại được nối bằng `L1[i:]`, `L2[j:]`.
  - Thân ba nhánh lại là `...`, nên tôi không biết mã xuất gì ở mỗi nhánh. Đây là bài tập hay mã bị lược?
  - `so_sanh` và `DemSoSanh` là gì?
  - **Không rút ra được từ trang chiếu (lec12-s04-04).**
- Khác lọc sau ở chỗ TRỘN chỉ làm việc trên định danh trong bộ nhớ, chưa đọc khối bản ghi nào.

**(d) Hàng bit và phủ định** (s04-01, s04-06)
- 010000001000 là {2, 9} viết thành bit.
- "Phủ định: mọi định danh còn tồn tại", nối với gợi ý ở s04-06 "¬φ: định danh còn tồn tại trừ L(φ)". Nay tôi hiểu phủ định là phép hiệu với tập mọi định danh.
- Dòng hàng bit dùng vào việc gì trong mạch này: **không rút ra được từ trang chiếu (lec12-s04-01).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương, nên phải xếp lại theo định danh. | Không có tên người (Wu, Brandt, Einstein) nên tôi không kiểm được. Bước xếp tốn gì: **không rút ra được (lec12-s04-01).** |
| Bảng ✓ (s04-02) | Kết quả so (=, <, >) quyết định từng phép toán có xuất hay không. | Đủ. |
| 5 = 3 + 3 − 1, nhiều nhất (s04-03) | Năm phép so là mức tối đa với hai danh sách dài 3. | Vì sao trừ 1, khi nào đạt mức ít nhất: **không rút ra được (lec12-s04-03).** |
| Khởi tạo i = j = 1; bất biến "đã xét < min(L₁[i], L₂[j]), xuất đúng" (s04-05) | Mọi số nhỏ hơn số bé nhất đang trỏ đã được xét và xuất đúng. | Vì sao bất biến đúng lúc khởi tạo; khi vòng lặp dừng thì bất biến cho kết luận gì: **không rút ra được (lec12-s04-05).** |
| L₂[..j−1] < L₁[i] < L₂[j..] (s04-05, **mới**) | L₁[i] nằm lọt giữa phần đã qua và phần chưa qua của L₂, nên không bằng số nào của L₂. | Dòng này ứng với trường hợp nào; lý do của vế trái; ví dụ bằng số: **không rút ra được (lec12-s04-05).** |
| min(\|L₁\|, \|L₂\|) tới \|L₁\| + \|L₂\| − 1 (s04-05) | Mỗi lần so tiến ít nhất một con trỏ, nên số lần so không vượt tổng độ dài. | Vì sao ít nhất là min, vì sao trừ 1, mỗi biên xảy ra với dữ liệu nào: **không rút ra được (lec12-s04-05).** |
| 2t_S + (b₁ + b₂)t_T = 8,2 ms với b₁ = b₂ = 1 (s04-05) | (1) định vị hai lần, (2) truyền b₁ + b₂ khối. | Vì sao chỉ định vị hai lần? b_k là khối chứa danh sách hay khối bản ghi (ở s04-03, ngay dưới L₁ ghi "khối 1, 3, 4")? Vì sao b_k = 1? Đây mới là một phần chi phí; tổng bao nhiêu, và so với lọc sau ra sao: **không rút ra được (lec12-s04-05).** |
| ¬φ: định danh còn tồn tại trừ L(φ) (s04-06, **mới**) | Phủ định là phép hiệu với tập mọi định danh. | Đủ để bắt đầu bài 12.16. |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| Ưu tiên 5: phát biểu bài toán, tách khỏi lời giải (s04-00) | **Đã làm, khá tốt** | Phụ đề giờ là đúng bài toán: đầu vào là các tập định danh, đầu ra là bản ghi thỏa mọi điều kiện, mục tiêu là đọc ít khối nhất. Lời giải "xếp rồi trộn" đã bỏ khỏi phụ đề. Còn thiếu hai điều. Một là bài toán chỉ nói "mọi điều kiện" (chỉ "và"), trong khi s01-09 và TRỘN có cả hoặc, không. Hai là chưa có câu hỏi dẫn bằng số. |
| Ưu tiên 3: lý do "số nhỏ hơn không ở bên kia", đủ hai phía | **Làm một phần** | s04-05 có thêm dòng "L₂[..j−1] < L₁[i] < L₂[j..]". Đây là đúng hai vế cần chứng minh, một bước tiến về chứng minh. Nhưng dòng này chưa gắn nhãn trường hợp, chưa nói lý do vế trái (lấy từ bất biến), chưa có số liệu ví dụ, và chưa có dòng đối xứng cho nhánh L₂[j] nhỏ hơn. Phụ đề s04-02 vẫn chỉ có câu cũ. |
| s04-04: đoạn mã có lưu ý gắn vào dòng mã | **Làm một phần** | Bảng từ khóa đã thành khung Python có chú thích: chỉ số từ 0, so ba ngả −1/0/1 (đếm một phép so mỗi vòng, khớp số 5), kết quả tăng nghiêm ngặt. Đây là hướng đúng. Nhưng thân ba nhánh là `...`, đúng phần cốt lõi lại bị giấu mà không ghi là bài tập. `so_sanh` và `DemSoSanh` chưa được định nghĩa trong bài. |
| s04-06: gợi ý, nối phủ định với s04-01 | **Làm một phần, tốt** | Gợi ý "¬φ: định danh còn tồn tại trừ L(φ)" nối đúng với dòng "phủ định" ở s04-01. Câu hỏi về phần tử trùng vẫn chưa có gợi ý. |
| s04-02: chú thích chạm mép khung mã | **Đã làm** | "▷ chỉ L₁" đã rút gọn. Dòng "▷ phần còn lại" vẫn sát mép phải, nhưng chấp nhận được. |
| s04-03: dải và nhãn "chỉ ở L₂" | **Làm một phần** | Đã có một nhãn "chỉ ở L₂" đặt giữa dưới ô 2 và ô 4. Vẫn chưa có dải thứ ba, nên "∪: {1,2,4,7,11}" chưa có hình đi kèm. |
| Ưu tiên 1: chi phí đầy đủ, đặt cạnh lọc sau (s04-05) | **Lùi lại** | Dòng tổng 12,3 ms (vòng trước) đã bị gỡ thay vì bổ sung con số 16,4 ms của lọc sau. Bẫy so sánh lệch quy ước không còn, nhưng mạch giờ không có con số mili giây nào cho thấy giao trước thắng. Câu hỏi trung tâm "đọc ít khối nhất" chưa được trả lời bằng thời gian. Con số 8,2 ms còn lại lại trùng với 8,2 ms "riêng Finance" ở s01-09. |
| Ưu tiên 2: định nghĩa b_k, lý do 2t_S | **Chưa làm** | Vẫn chỉ "b_k: số khối của L_k". |
| Ưu tiên 4: CHỌN-HỘI gọi hàm con; LỌC-SAU vòng rút gọn | **Chưa làm** | |
| s04-03: "nhiều nhất" kèm lý do, lượt bấm cho trường hợp ít nhất; thời gian của lọc sau | **Chưa làm** | |
| s04-05: lý do khởi tạo, bước kết thúc, lưới đường đi, bộ nhớ, hiện dần | **Chưa làm** | Dòng "Trực quan. Mỗi lần so tiến con trỏ." không đổi. Trang vẫn hiện một lần. |
| s04-01: cột hệ quả, lập luận "giao ⊆ L₁", tên người, ví dụ bit Comp. Sci. | **Chưa làm** | Trang không đổi. |
| Trang mới: ví dụ và vai trò; ý tưởng (vạch quét); cải tiến và câu chuyển sang mạch 5 | **Chưa làm** | |

**Tóm lại:** vòng này sửa được ba chỗ đáng kể: phát biểu bài toán (s04-00), hai vế của bước duy trì (s04-05) và khung mã Python (s04-04). Cả ba đều mới làm nửa chừng. Thay đổi đáng lo nhất là gỡ con số 12,3 ms mà không thêm 16,4 ms của lọc sau. Mạch nói mục tiêu là "đọc ít khối nhất" nhưng không còn chỗ nào đo xem đã đạt mục tiêu đó chưa. Các đề xuất về cấu trúc (ví dụ và vai trò, ý tưởng, hàm chính, thuật toán phụ, cải tiến) vẫn chưa làm.

---

## Những chỗ cần sửa trước hết

1. **Đưa lại phép so sánh mili giây, cùng một quy ước (s04-05; nhắc tóm ở s04-03).** Hiện dần ba dòng dưới công thức hiện có:
   - giao trước: đọc L₁, L₂ là **8,2**, cộng đọc khối 4 là 4,1, tổng **12,3 ms**;
   - lọc sau: đọc L₁ là 4,1, cộng khối 1, 3, 4 là 3 · 4,1, tổng **16,4 ms**;
   - điều kiện thắng: phần giao nằm trong L₁, nên khối của phần giao là tập con của khối của L₁. Giao trước trả thêm một lần đọc L₂ (t_S + b₂t_T), đổi lại bớt được các khối ngoài phần giao. Nó thắng khi (số khối bớt được)·(t_S + t_T) > t_S + b₂t_T. Ở ví dụ: 2 · 4,1 = 8,2 > 4,1.
   - Ghi một câu nối với s01-09: "s01-09 chưa tính đọc danh sách; từ đây tính đủ". Đổi chú thích 8,2 thành "đọc hai danh sách: 8,2 ms" để khỏi lẫn với 8,2 ms của s01-09.

2. **Hoàn chỉnh bước duy trì (s04-05), có số liệu.**
   - Gắn nhãn dòng hiện có: "L₁[i] < L₂[j]: L₂[..j−1] < L₁[i] < L₂[j..] ⇒ L₁[i] ∉ L₂".
   - Thêm lý do vế trái: "L₂[j−1] bị vượt qua khi nó là min, nên nhỏ hơn mọi số chưa xét, trong đó có L₁[i]". Vế phải: "L₂ tăng".
   - Thêm ví dụ bằng bước ④ của s04-03, là bước có vế trái khác rỗng: "[2, 4] < 7 < [11] ⇒ 7 ∉ L₂, xuất vào ∖".
   - Thêm một dòng "L₂[j] < L₁[i]: đối xứng".
   - Thêm hai dòng bị thiếu:
     - khởi tạo: "chưa xét số nào, bất biến đúng hiển nhiên";
     - kết thúc: "một danh sách hết; mọi số còn lại của danh sách kia không có ở danh sách đã hết, nên xuất theo bảng ✓".

3. **Điền thân ba nhánh ở s04-04, hoặc ghi rõ là bài tập.** Mỗi nhánh chỉ một đến hai dòng:
   - `if c == 0: if phep != "hieu": kq.append(L1[i]); i += 1; j += 1`
   - `elif c < 0: if phep != "giao": kq.append(L1[i]); i += 1`
   - `else: if phep == "hop": kq.append(L2[j]); j += 1`

   Thêm một dòng định nghĩa: "`so_sanh(a, b)` trả −1/0/1; `DemSoSanh` bọc `so_sanh` để đếm phép so: ví dụ s04-03 đếm được 5". Nếu muốn để làm bài tập thì ghi "Câu hỏi: điền ba chỗ `...` theo bảng ✓ ở s04-02".

4. **Hàm chính và thuật toán phụ (s04-02 hoặc một trang ngay sau).**
   - CHỌN-HỘI(φ₁, φ₂):
     - L₁ ← TRA-CHỈ-MỤC(φ₁);
     - L₂ ← XẾP(TRA-CHỈ-MỤC(φ₂));
     - R ← TRỘN(L₁, L₂, ∩);
     - trả ĐỌC-KHỐI(R).
   - LỌC-SAU theo vòng rút gọn: tra φ₁, đọc từng khối, kiểm φ₂ trong bộ nhớ. Chi phí: một danh sách cộng mọi khối của L₁.

5. **Định nghĩa b_k và lý do 2t_S (s04-05):** "b_k: số khối chứa *danh sách định danh* L_k, không phải khối bản ghi. Ba định danh vừa một khối nên b_k = 1. Mỗi danh sách nằm liền nên chỉ định vị một lần, tổng 2t_S. XẾP làm trong bộ nhớ nên không tốn khối."

6. **Bài toán khớp với thuật toán (s04-00):** viết như s01-09, "điều kiện nối bằng và, hoặc, không". Hoặc giữ "và" làm bài toán chính, thêm câu "∪, ∖ dùng cho hoặc, không (s04-06, mạch 5)".

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Phát biểu gọn: tập định danh → bản ghi thỏa mọi điều kiện, đọc ít khối nhất. | Gần đạt. Lệch nhẹ: chỉ có "và", trong khi thuật toán làm ∪, ∖; chưa có ví dụ dẫn bằng số. |
| Ví dụ | s04-01 (dòng đầu bảng) | Hai danh sách số, không tên người, không hình. | **Lệch:** không có trang ví dụ trước tính chất. Hình nối định danh với khối đến s04-03 mới xuất hiện. |
| Ứng dụng thực tế | s04-00 (từ khóa) | "hệ CSDL, máy tìm kiếm". | **Lệch:** không câu nào nói phép trộn đóng vai trò gì trong hệ thật (bộ tối ưu chọn lọc sau hay giao trước; máy tìm kiếm tính a AND b). |
| Tính chất (có chứng minh) | s04-01 | 5 dòng cụm từ, hiện một lần. | **Lệch:** không có hệ quả, không có lập luận "giao ⊆ L₁". Ví dụ bit dùng Finance trong khi cả trang dùng Comp. Sci. |
| Ý tưởng | s04-02 (phụ đề) | Một câu. | **Lệch:** không có hình ý tưởng; lý do hai phía chỉ nằm ở s04-05, dưới dạng công thức. |
| Mã giả đủ bước, hàm con có tên, gọi lại | s04-02 | TRỘN đầy đủ, có Đầu vào/Đầu ra, có bảng ✓. | **Lệch:** không có hàm chính; XẾP, ĐỌC-KHỐI không có tên. |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 | 6 lượt bấm, con trỏ, ①–⑤, câu hỏi, đọc khối 4. | **Đạt.** Còn thiếu dải "chỉ ở L₂", thời gian, và lý do "nhiều nhất". |
| Cài đặt | s04-04 | Khung Python có chú thích. | **Lệch một phần:** thân nhánh bị lược; hàm `so_sanh`, `DemSoSanh` chưa định nghĩa. |
| Đánh giá | s04-05 | Bất biến, hai vế duy trì, biên phép so, chi phí đọc danh sách. | **Lệch:** thiếu kết thúc, lý do khởi tạo, dữ liệu cho tốt nhất/xấu nhất, trung bình, bộ nhớ, tổng chi phí, so với lọc sau. Trang không hiện dần. |
| Cải tiến | — | Không có. | **Lệch:** không bàn danh sách lệch kích thước, nhiều danh sách; không có câu nối sang s05-00 ("TRỘN tốn tới 10 000 phép so"). |
| Bài tập cuối mạch | s04-06 | Hai câu hỏi, có gợi ý cho phủ định. | Gần đạt; câu về phần tử trùng chưa có gợi ý. |
| Thuật toán phụ (vòng rút gọn) | — | Lọc sau chỉ có tên. | **Lệch:** thiếu ý tưởng, mã giả, chi phí. |

---

## Góp ý theo trang

### lec12-s04-00
- Giữ phụ đề mới. Sửa "thỏa mọi điều kiện" như mục cần sửa 6.
- Thêm một dòng câu hỏi dẫn: "Comp. Sci. có 3 người, lương ≥ 90 000 có 3 người, chỉ Brandt thỏa cả hai. Đọc bản ghi rồi lọc, hay giao định danh trước?"

### Trang mới sau s04-00: "Ví dụ và vai trò: lọc sau hay giao trước"
- **Lưới 12 ô** như s05-01: tên giảng viên dưới ô, vạch đậm chia khối 1–4.
  - Hàng Comp. Sci. tô ô 1 Srinivasan, 7 Katz, 11 Brandt.
  - Hàng lương ≥ 90 000 tô ô 2 Wu (90 000), 4 Einstein (95 000), 11 Brandt (92 000). Có mũi tên "chỉ mục trả 2 → 11 → 4". Ô 11 viền đậm.
- **Bên phải, hai thanh thời gian cùng tỉ lệ**, đoạn định vị màu lam, đoạn truyền màu cam như s01-08:
  - lọc sau: [L₁][khối 1][khối 3][khối 4] = 16,4 ms;
  - giao trước: [L₁][L₂][khối 4] = 12,3 ms.
- **Dòng vai trò:** "bộ tối ưu truy vấn chọn giữa hai cách; máy tìm kiếm dùng đúng TRỘN cho a AND b (mạch 5)".

### lec12-s04-01
- Thêm cột "Hệ quả, dùng ở" và hiện dần từng dòng:
  - xếp → bước XẾP trong CHỌN-HỘI;
  - hội khớp ít → giao trước thắng khi … (s04-05);
  - định danh liên tiếp → bitmap (mạch 5);
  - số giá trị → bitmap hay danh sách đảo;
  - phủ định → E ∖ L(φ), bài 12.16.
- Đổi ví dụ bit sang Comp. Sci.: {1, 7, 11} = 100000100010, để cả trang dùng một ví dụ.
- Ghi tên cạnh mức lương: "Wu 90 000 < Brandt 92 000 < Einstein 95 000".

### Trang mới trước s04-02: "Ý tưởng: vạch quét trên trục định danh"
- Trục 1..12. Chấm L₁ (1, 7, 11) vẽ trên trục, chấm L₂ (2, 4, 11) vẽ dưới trục.
- Vạch đứt đặt tại min của hai số đang trỏ, trượt sang phải theo từng lượt bấm. Bên trái vạch tô xám: "đã xét".
- Ở bước ④, khung lập luận: "bên trái vạch: 2, 4 < 7; bên phải: 11 > 7 ⇒ 7 ∉ L₂". Hình này cho dòng duy trì ở s04-05 một hình đi kèm.

### lec12-s04-02
- Thêm khung CHỌN-HỘI và LỌC-SAU (mục cần sửa 4). Nếu trang chật thì tách sang trang riêng, đặt ngay trước s04-03.

### lec12-s04-03
1. Thêm dải thứ ba "chỉ ở L₂: 2, 4" dưới dải ∖. Ghi "∪ = ba dải gộp lại: {1, 2, 4, 7, 11}".
2. Đổi "nhiều nhất" thành "nhiều nhất: mỗi phép so chỉ tiến một con trỏ, trừ phép cuối tiến cả hai". Thêm một lượt bấm: TRỘN([1, 7, 11], [1, 7, 11], ∩) chỉ cần 3 phép so, đúng bằng min.
3. Ghi kèm thời gian: "lọc sau: khối 1, 3, 4 — 16,4 ms" và "đọc: khối 4 — tổng 12,3 ms (s04-05)".

### lec12-s04-04
- Điền ba nhánh, hoặc ghi rõ là bài tập (mục cần sửa 3).
- Thêm một khung lưu ý nhỏ bên phải, mỗi ý chỉ vào một dòng mã:
  - `<` thay cho `≤` vì chỉ số từ 0;
  - một phép so ba ngả cho mỗi vòng, nên đếm khớp với 5;
  - `hieu` không đối xứng, nên thứ tự đối số quan trọng;
  - đầu vào phải tăng nghiêm ngặt, nối với câu đầu của s04-06.

### lec12-s04-05
Hiện dần theo thứ tự bất biến → lưới đường đi → chi phí.
- **Bất biến:** đủ khởi tạo, duy trì, kết thúc (mục cần sửa 2).
- **Hình lưới đường đi** thay dòng "Trực quan. Mỗi lần so tiến con trỏ.":
  - Trục ngang là L₁, trục dọc là L₂. Mỗi phép so là một bước: sang phải, lên trên, hoặc chéo khi bằng nhau.
  - Đường của ví dụ: phải, lên, lên, phải, chéo, tổng 5 bước.
  - Đường xấu nhất là bậc thang dài |L₁| + |L₂| − 1. Đường tốt nhất toàn chéo, dài min.
- **Chi phí:** công thức hiện có, ghi rõ b_k và 2t_S, cộng ba dòng ở mục cần sửa 1.
- **Bộ nhớ:** mỗi danh sách chỉ cần một khối đệm, nên trộn được cả danh sách lớn hơn bộ nhớ. Đây đúng là chủ đề "ngoài bộ nhớ" của bài.

### Trang mới: cải tiến (vòng rút gọn)
- **Danh sách lệch kích thước:** tìm nhị phân từng phần tử của danh sách ngắn trong danh sách dài, tốn khoảng |ngắn| · log|dài|.
- **Nhiều điều kiện:** giao bắt đầu từ danh sách ngắn nhất.
- **Câu chuyển mạch:** "takes: 5 000 + 5 000 định danh, tới 10 000 phép so. Nhanh hơn được không? → mạch 5." Câu này khớp với phụ đề s05-00.

### lec12-s04-06
- Giữ gợi ý phủ định.
- Thêm gợi ý cho câu đầu: "chạy tay; số 2 xuất hiện mấy lần trong kết quả? Vế nào của L₂[..j−1] < L₁[i] < L₂[j..] hỏng?" Gợi ý này nối thẳng với dòng mới ở s04-05.

---

## Đề xuất thứ tự trang

1. s04-00: bài toán và câu hỏi dẫn.
2. **Mới:** ví dụ và vai trò (lưới 12 ô, 16,4 ms so với 12,3 ms).
3. s04-01: tính chất có hệ quả.
4. **Mới:** ý tưởng (vạch quét).
5. s04-02: TRỘN, cộng CHỌN-HỘI và LỌC-SAU.
6. s04-03: chạy tay, thêm dải "chỉ ở L₂", trường hợp ít nhất, thời gian.
7. s04-04: cài đặt đủ thân nhánh.
8. s04-05: bất biến đủ ba bước, lưới đường đi, chi phí hai cách, bộ nhớ.
9. **Mới:** cải tiến và câu chuyển sang mạch 5.
10. s04-06: bài tập có gợi ý.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

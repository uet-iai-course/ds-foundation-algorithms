# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 10 trang (lec12-s04-00, lec12-s04-00b, lec12-s04-01, lec12-s04-01b, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-05b, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong6.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-00b, lec12-s04-01, lec12-s04-01b, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-05b, lec12-s04-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-01). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 4: "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (lec12-s04-00 … lec12-s04-06, 10 trang)

## Kể lại như sinh viên

*Tôi đã học xong mạch 1–3. Tôi biết đơn vị chi phí: một lần đọc rời mất 4,1 ms, gồm 4 ms định vị và 0,1 ms truyền (s01-06). Tôi biết tìm nhị phân trên s phần tử tốn tối đa ⌊log₂ s⌋ + 1 lần so (s01-02). Tôi đã gặp ví dụ Finance với lương 80 000: lọc sau 8,2 ms, giao trước 4,1 ms, và trang ghi "chưa kể đọc danh sách" (s01-09). Phần dưới đây tôi kể lại chỉ từ ảnh và chữ trên 10 trang của mạch 4.*

### 1. Ý đồ của phần này

Truy vấn có hai điều kiện: "khoa Comp. Sci." và "lương ≥ 90 000". Mỗi điều kiện có một chỉ mục, chỉ mục trả về tập định danh. Bài toán là lấy các bản ghi thỏa mọi điều kiện mà đọc ít khối nhất (s04-00).

Trang s04-00b so hai cách đọc. Lọc sau đọc L₁ rồi đọc khối 1, 3, 4, mất 16,4 ms. Giao trước đọc thêm L₂ nhưng chỉ đọc khối 4, mất 12,3 ms. Hai ngoặc cho thấy cán cân: "+1 đọc L₂" đổi lấy "−2 khối".

Muốn giao nhanh thì xếp hai danh sách theo định danh rồi trộn bằng hai con trỏ (TRỘN). Phần này đi theo thứ tự:
1. ví dụ;
2. tính chất;
3. CHỌN-HỘI và LỌC-SAU;
4. TRỘN và chạy tay;
5. các điểm cài đặt;
6. tính đúng và số phép so;
7. cải tiến cho danh sách lệch kích thước;
8. bài tập.

Những chỗ tôi chưa kể lại được:
- **Khi nào giao trước thắng, khi nào hòa: không rút ra được từ trang chiếu (lec12-s04-00b, lec12-s04-01b).** Tôi chỉ có một ví dụ, và giao trước thắng ở ví dụ đó. Tôi tự đếm lại ví dụ Finance (s01-09) theo kiểu thanh ở s04-00b, có cộng tiền đọc danh sách:
  - lọc sau: L₁ + khối 1, 3 = 3 lần đọc;
  - giao trước: L₁ + L₂ + khối 3 = 3 lần đọc.

  Hai cách hòa nhau, nhưng không trang nào của mạch 4 nói ra điều này.
- **Bài toán chỉ nói "thỏa mọi điều kiện", vậy TRỘN làm ∪ để làm gì: không rút ra được từ trang chiếu (lec12-s04-00, lec12-s04-02).** Phép ∖ có câu giải thích ở s04-03. Phép ∪ chỉ có kết quả {1,2,4,7,11}, không có truy vấn nào cần nó.

### 2. Các phương pháp và thuật toán

**(a) LỌC-SAU** (s04-00b, s04-01b), thuật toán phụ
- **Ý tưởng:** đọc mọi khối chứa bản ghi của φ₁, rồi kiểm φ₂ trong bộ nhớ.
- **Các bước trên ví dụ:**
  1. Đọc danh sách Comp. Sci. [1, 7, 11].
  2. Đọc khối 1, 3, 4.
  3. Giữ bản ghi 11.
- **Chi phí:** (1) đọc L₁, cộng (2) c₁ khối bản ghi, mỗi khối một lần đọc rời. Tôi kể lại được.
- **Chỗ còn thiếu:**
  - Muốn ra 16,4 ms thì phải thay b₁ = 1, c₁ = 3. Việc thế số này tôi tự làm: **không rút ra được từ trang chiếu (lec12-s04-01b).**
  - b₁ đến s04-05 mới được giải thích, mà vẫn mơ hồ. c₁ chỉ có nhãn "khối bản ghi".
  - Nên chọn điều kiện nào làm φ₁: **không rút ra được (lec12-s04-01b).**

**(b) CHỌN-HỘI** (s04-01b)
- **Ý tưởng:** giao hai tập định danh trong bộ nhớ, rồi chỉ đọc khối của phần giao.
- **Các bước:**
  1. Lấy L₁, L₂.
  2. Xếp theo định danh.
  3. TRỘN với ∩, được {11}.
  4. Đọc khối 4.
- **Khác LỌC-SAU:** đọc thêm L₂, bù lại bỏ được các khối không có kết quả.
- **Chỗ còn thiếu:**
  - "▷ xếp theo định danh" vẫn chỉ là chú thích. Tôi không biết dòng đó xếp L₂ hay xếp cả hai danh sách, và xếp tốn bao nhiêu.
  - Hàm không có dòng "trả".
  - **Chi phí tổng của CHỌN-HỘI: không rút ra được từ trang chiếu (lec12-s04-01b).** Muốn ra 12,3 ms, tôi phải tự ghép 8,2 ms ở s04-05 với một lần đọc khối 4.

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02 → s04-05), thuật toán chính
- **Ý tưởng:** hai danh sách đều tăng, nên số nhỏ hơn trong hai số đang trỏ chắc chắn không có ở danh sách kia. Xuất nó hay không tùy phép toán, rồi tiến con trỏ của nó.
- **Các bước:**
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Chừng nào cả hai còn phần tử thì so hai số đang trỏ:
     - bằng nhau: ∩ và ∪ xuất, tiến cả hai con trỏ;
     - L₁ nhỏ hơn: ∪ và ∖ xuất, tiến i;
     - L₂ nhỏ hơn: chỉ ∪ xuất, tiến j.
  3. Một danh sách hết thì xuất phần còn lại theo bảng ✓.
- **Chạy tay (s04-03):** tôi theo được đủ năm phép so ①–⑤ nhờ tam giác i, j và cột "i tiến / j tiến". Kết quả: ∖ cho {1, 7}, ∩ cho {11}, rồi đọc khối 4.
- **Vì sao số nhỏ hơn không có ở bên kia:** s04-05 có đủ lý do, kèm số liệu của lần so 4: [2, 4] < 7 < [11]. Tôi kể lại được.
- **Số phép so (mới ở vòng này):** dòng "≤ |L₁|+|L₂|−1: mỗi lần tiến ≥ 1", kèm hình lưới. Trên hình, đường đi từ góc dưới trái, mỗi phép so là một bước sang phải, lên trên hoặc đi chéo, chạm mép thì dừng. Tôi thấy được 5 bước.
  - **Vì sao có −1: không rút ra được từ trang chiếu (lec12-s04-05).** Chỉ từ câu "mỗi lần tiến ≥ 1", tôi suy ra được ≤ |L₁| + |L₂|, chưa ra −1. Phải tự nhìn lưới và nghĩ "muốn chạm mép phải thì tối đa đi lên |L₂| − 1 lần" thì mới hiểu, nhưng trang không nói câu đó.
  - **Trường hợp ít nhất và bộ nhớ: không rút ra được (lec12-s04-05).**

**(d) Cải tiến: danh sách lệch kích thước** (s04-05b, mới)
- **Ý tưởng tôi đoán ra từ hình:** với từng số của danh sách ngắn, tìm nhị phân nó trong danh sách dài. Mỗi lần tìm tốn tới 13 lần so, cả thảy 26 lần, thay cho 5 001 lần nếu dùng TRỘN.
  - Tôi đoán được nhờ đã học s01-02. Trên trang **không có chữ "tìm nhị phân"**, cũng không có câu ý tưởng nào.
- **Không rút ra được từ trang chiếu (lec12-s04-05b):**
  - mã giả;
  - công thức chung, và ngưỡng chuyển từ TRỘN sang tìm nhị phân;
  - cải tiến có làm được ∪ hay không;
  - số khối phải đọc có giảm không, trong khi mục tiêu của bài toán là đọc ít khối nhất.
- **Nhiều điều kiện VÀ:** giao từ danh sách ngắn nhất, vì danh sách trung gian không dài hơn nó. Tôi kể lại được. Trang không nêu lý do "phần giao là tập con của mỗi danh sách", nhưng tôi tự suy ra được.
- **Kết luận "hai danh sách 5 000: TRỘN tới 9 999":** tôi không biết hai danh sách này của truy vấn nào. Tôi cũng không biết vì sao cải tiến vừa học không cứu được trường hợp này. **Không rút ra được (lec12-s04-05b).**

**(e) Phủ định** (s04-01, s04-06)
- "¬φ: định danh còn tồn tại trừ L(φ)" là phép ∖ với tập mọi định danh. Tôi hiểu được.
- **Lấy "mọi định danh còn tồn tại" từ đâu: không rút ra được (lec12-s04-01, lec12-s04-06).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| Thanh 16,4 / 12,3 ms, ngoặc −2 khối và +1 đọc L₂ (s04-00b) | Mỗi đoạn là một lần đọc rời 4,1 ms. Giao trước bớt 2 đoạn, thêm 1 đoạn. | Vì sao đọc một danh sách chỉ tốn đúng một đoạn: **không rút ra được.** |
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương, nên phải xếp lại theo định danh. | Định danh nào có mức lương nào thì trang không ghi, nên tôi không kiểm được. Chi phí của bước xếp: **không rút ra được.** |
| LỌC-SAU: (t_S + b₁t_T) + c₁(t_S + t_T) (s04-01b) | (1) đọc L₁: một lần định vị, truyền b₁ khối. (2) mỗi khối bản ghi là một lần đọc rời. | b₁, c₁ chưa được định nghĩa trên trang. Trang không thế số ra 16,4. |
| Bảng ✓ (s04-02) | Kết quả phép so quyết định có xuất hay không. | Đủ. |
| 5 = 3 + 3 − 1, nhiều nhất (s04-03) | Năm phép so cho hai danh sách dài 3. | Vì sao ví dụ này là nhiều nhất (hai số cuối bằng nhau): **không rút ra được.** |
| Bất biến (i) đã xét < min(L₁[i], L₂[j]); (ii) xuất đúng (s04-05) | Mọi số đã đi qua đều nhỏ hơn hai số đang trỏ. | (ii) đúng theo nghĩa nào thì trang không nói. Trang này ghi "đã xét", còn s04-03 ghi "đã vượt qua". |
| L₂[..j−1] < L₁[i] < L₂[j..] (s04-05) | L₁[i] nằm giữa phần đã qua và phần chưa qua của L₂, nên L₁[i] không có trong L₂. | Thiếu vế kết "⇒ L₁[i] ∉ L₂". Tôi tự suy ra được. |
| Kết thúc i > \|L₁\| hoặc j > \|L₂\| (s04-05) | Một danh sách đã hết. | Vì sao xuất phần còn lại theo cột < hoặc > là đúng: **không rút ra được.** |
| phép so ≤ \|L₁\|+\|L₂\|−1: mỗi lần tiến ≥ 1, kèm lưới (s04-05) | Mỗi phép so đẩy ít nhất một con trỏ. Đường đi trên lưới dừng khi chạm mép. | Lý do của −1 nằm ngầm trong hình, chữ không nói: **không rút ra được.** |
| 2t_S + (b₁+b₂)t_T = 8,2 ms (s04-05) | (1) hai lần định vị, (2) truyền các khối của hai danh sách. | "b_k: khối của L_k" chưa nói rõ là khối danh sách hay khối bản ghi. Việc 8,2 + 4,1 = 12,3 khớp với thanh ở s04-00b: **không rút ra được.** |
| 2(⌊log₂ 5 000⌋+1) = 26 ≪ 2+5 000−1 = 5 001 (s04-05b) | Số 2 là số lần tìm. ⌊log₂ 5 000⌋+1 = 13 là số lần so tối đa của một lần tìm nhị phân (s01-02). 5 001 là biên của TRỘN. | Chỉ có số liệu, không có dạng tổng quát \|L₁\|(⌊log₂\|L₂\|⌋+1) và ngưỡng: **không rút ra được.** |
| ¬φ = định danh còn tồn tại trừ L(φ) (s04-06) | Phủ định là phép hiệu với tập mọi định danh. | Nguồn của tập "còn tồn tại" thì không nói. |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

Vòng này có hai thay đổi đáng kể: **biên số phép so có hình lưới** ở s04-05, và **trang cải tiến mới s04-05b**. Ngoài ra, trang cài đặt s04-04 đã bị thay hoàn toàn (xem dòng s04-04 trong bảng). Các trang còn lại gần như giữ nguyên.

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| 1. Biên số phép so, có hình, kèm tốt nhất / xấu nhất (s04-05) | **Làm phần lớn** | Đã có dòng "≤ \|L₁\|+\|L₂\|−1" và lưới đường đi, đánh số ①–⑤ khớp đúng s04-03. Đây là hình ý tưởng tốt, đúng tinh thần đề xuất. Còn thiếu ba việc:<br>(a) lý do của −1: câu "mỗi lần tiến ≥ 1" chỉ đủ cho ≤ \|L₁\|+\|L₂\|;<br>(b) trường hợp tốt nhất min(\|L₁\|,\|L₂\|) và câu về trung bình;<br>(c) chất lượng hình: hình nhỏ ở góc dưới phải, chữ trên hình rất nhỏ; hai nhãn "1 < 2" và "7 > 2" đè lên nhau thành "7₁>2₂"; câu "Năm bước bằng 3 + 3 − 1" có trong mô tả nhưng không thấy trên ảnh.<br>Dòng "5 = 3+3−1, nhiều nhất" ở s04-03 vẫn chưa có lý do. |
| 2. Điều kiện giao trước thắng, ví dụ Finance hòa (s04-01b) | **Chưa làm** | Vẫn chỉ có hai ngoặc ở s04-00b. |
| 3. Định nghĩa b_k, nối 8,2 với 12,3 | **Chưa làm** | |
| 4. Hàm con có tên, dòng "trả", chi phí CHỌN-HỘI | **Chưa làm** | Riêng LỌC-SAU đã có công thức từ vòng trước, nhưng vẫn chưa thế số. |
| 5. Trang cải tiến và câu chuyển sang mạch 5 | **Làm phần lớn** | s04-05b có đủ bốn phần: hình chia đôi, phép so số 26 ≪ 5 001, quy tắc "giao từ danh sách ngắn nhất", kết luận 9 999. Còn thiếu:<br>• câu ý tưởng, kể cả chữ "tìm nhị phân";<br>• mã giả;<br>• công thức chung và ngưỡng;<br>• câu nói vì sao cải tiến không giúp khi hai danh sách cùng 5 000, kèm "→ mạch 5";<br>• hiện dần.<br>Đây là thuật toán phụ, nên cần đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Hiện vòng này mới có độ phức tạp ở dạng số liệu. |
| 6. Bài toán gồm "và, hoặc, không" (s04-00) | **Chưa làm** | |
| Hiện dần ở s04-00b, s04-05 | **Chưa làm** | Trang mới s04-05b cũng không hiện dần. |
| Tên người, "2 → 11 → 4 theo lương" (s04-00b, s04-01) | **Chưa làm** | |
| s04-01: cột "dùng ở", lập luận cho "hội khớp ít" | **Chưa làm** | |
| s04-03: dải "chỉ ở L₂", dòng ∪ | **Làm một phần** | Đã có nhãn "chỉ ở L₂" dưới ô 2, 4 và dòng "∪: {1,2,4,7,11}". Chưa có dải riêng, nên ∪ chưa thấy là "gộp ba dải". |
| s04-04: một cột mã, khung lưu ý chỉ vào dòng mã | **Làm ngược hướng** | Mã Python đã bị bỏ hẳn, chỉ còn bảng 4 dòng lưu ý. Các lưu ý nhắc tới `phep`, `DemSoSanh`, `so`, `L1[i:]`, nhưng sinh viên không thấy dòng mã nào. Đây là **chỗ lùi** của vòng này (xem mục cần sửa 3). |
| s04-05: vế "∉ L₂", lý do kết thúc, bộ nhớ, đổi tiêu đề | **Chưa làm** | Tiêu đề vẫn là "Tính đúng", trong khi trang chứa cả chi phí và số phép so. |
| s04-06: gợi ý cho câu phần tử trùng, gợi ý (a) | **Chưa làm** | |

---

## Những chỗ cần sửa trước hết

### 1. Hoàn tất lập luận số phép so, làm lưới thành hình chính (s04-05, s04-03)

**Sửa dòng "phép so" thành ba dòng, hiện dần:**
- **xấu nhất:** ≤ |L₁| + |L₂| − 1. Lý do:
  - mỗi lần so tiến ít nhất một con trỏ;
  - khi dừng, một danh sách đã hết, còn số cuối của danh sách kia chưa bị vượt qua;
  - nếu hai số cuối bằng nhau thì lần so cuối tiến cả hai, tức hai số chỉ tốn một lần so.
- **tốt nhất:** min(|L₁|, |L₂|). Ví dụ [1, 2, 3] với [7, 8, 9]: 3 lần so, đường đi thẳng sang phải.
- **bộ nhớ:** ngoài kết quả, chỉ cần hai con trỏ. Đọc tuần tự, mỗi danh sách một khối đệm, nên trộn được cả danh sách lớn hơn bộ nhớ.

**Hình lưới:**
- Phóng to lên khoảng nửa trang và đặt ngay dưới bảng bất biến.
- Hiện dần theo ①–⑤.
- Tách hai nhãn "1 < 2" và "7 > 2" đang đè lên nhau.
- Thêm chú thích chữ dưới hình: "chạm mép phải cần 3 bước sang; trước đó lên được tối đa 2 bước (lên bước thứ 3 là chạm mép trên) ⇒ tối đa 3 + 3 − 1 = 5".
- Ở lượt cuối, vẽ thêm một đường mờ cho trường hợp tốt nhất: ba bước sang phải liền, nhãn "tốt nhất: 3".

**Ở s04-03**, đổi "5 = 3 + 3 − 1, nhiều nhất" thành "5 = 3 + 3 − 1: nhiều nhất, vì hai số cuối bằng nhau (11 = 11), đường đi tới đúng góc (s04-05)".

### 2. Chi phí CHỌN-HỘI và điều kiện giao trước thắng (s04-01b)

Đề xuất này đã nêu ở vòng trước, đến nay vẫn là lỗ hổng lớn nhất về ý đồ.

**Hai công thức song song, cùng kiểu ngoặc:**
- CHỌN-HỘI: 2t_S + (b₁+b₂)t_T + c_R(t_S+t_T). Thế số: 8,2 + 4,1 = **12,3 ms**.
- LỌC-SAU: t_S + b₁t_T + c₁(t_S+t_T). Thế số: 4,1 + 3 · 4,1 = **16,4 ms**.

**Định nghĩa ngay trên trang:**
- b_k: số khối của *danh sách định danh* L_k (3 định danh vừa 1 khối).
- c₁, c_R: số khối *bản ghi* chứa kết quả của L₁ và của R.
- Chữ c đã dùng cho "thùng tràn" ở mạch 3 (s06-02 vẫn chú thích "c: thùng tràn"), nên nên đổi thành k₁, k_R.

**Lượt bấm cuối:**
- Điều kiện: giao trước rẻ hơn ⇔ (c₁ − c_R)(t_S+t_T) > t_S + b₂t_T. Với b₂ = 1: bỏ được ít nhất 2 khối.
- Hai hàng minh họa:
  - Comp. Sci.: bỏ 2 khối, thắng 4,1 ms.
  - Finance (s01-09): bỏ 1 khối, **hòa 12,3 = 12,3**.

**Viết lại mã giả** với hàm con có tên:
- L₁ ← TRA-CHỈ-MỤC(φ₁)
- L₂ ← XẾP(TRA-CHỈ-MỤC(φ₂))
- R ← TRỘN(L₁, L₂, ∩)
- trả ĐỌC-KHỐI(R)

### 3. Đưa mã lại vào trang cài đặt (s04-04)

Bảng hiện tại chỉ dẫn tới mã mà sinh viên không thấy. Hai dòng khó hiểu nhất:
- "truyền DemSoSanh vào so": không biết `so` là gì.
- "khoảng: xếp trước": không biết "khoảng" chỉ cái gì.

Đề xuất làm một trang hai phần:
- **Trái:** mã Python khoảng 15 dòng, chữ nhỏ, một cột: `def tron(L1, L2, phep, so):` … `while i < len(L1) and j < len(L2):` … `kq += L1[i:]`.
- **Phải:** bốn ô lưu ý, mỗi ô có đường nối vào đúng dòng mã:
  - `phep` nhận `'giao'`, `'hop'`, `'hieu'`; `'hieu'` không đối xứng.
  - `so(a, b)` là hàm so có đếm; trên ví dụ s04-03, bộ đếm phải ra 5.
  - `L1[i:]`, `L2[j:]` là phần còn lại, ứng với hai dòng cuối của mã giả.
  - Đầu vào phải tăng nghiêm ngặt. Với điều kiện theo khoảng (lương ≥ 90 000), chỉ mục trả định danh theo lương, nên phải `sorted()` trước (s04-01). Mã không kiểm điều này, nối sang bài tập s04-06.

### 4. Hoàn tất vòng rút gọn cho cải tiến (s04-05b)

**Câu ý tưởng (dòng đầu):** "Danh sách ngắn: với mỗi định danh, tìm nhị phân trong danh sách dài (s01-02), thay vì bước qua từng ô."

**Mã giả ngắn:**
```
GIAO-NHỊ-PHÂN(L₁, L₂)   ▷ |L₁| ≪ |L₂|
  R ← []
  với mỗi x trong L₁:
    nếu TÌM-NHỊ-PHÂN(L₂, x): thêm x vào R
  trả R
```

**Độ phức tạp tổng quát:** |L₁|(⌊log₂|L₂|⌋+1) so với |L₁|+|L₂|−1. Ví dụ hiện có trở thành dòng thế số.

**Hai giới hạn, ghi rõ:**
- Cải tiến chỉ làm được ∩ và L₁ ∖ L₂. Phép ∪ vẫn phải xuất cả L₂.
- Số khối phải đọc không đổi, vì L₂ vẫn phải đọc; cải tiến chỉ bớt phép so trong bộ nhớ. Câu này nối trang với mục tiêu "đọc ít khối" ở s04-00.

**Câu chuyển:** "Hai danh sách cùng 5 000 (mỗi điều kiện khớp một nửa 10 000 bản ghi của takes): tìm nhị phân 5 000 · 13 = 65 000 > 9 999 ⇒ cải tiến không giúp; TRỘN vẫn tới 9 999 phép so ⇒ mạch 5: hàng bit."

**Hiện dần:**
1. hình L₁ và L₂;
2. từng ngoặc ①–④;
3. phép so 26 ≪ 5 001;
4. quy tắc nhiều điều kiện;
5. câu chuyển.

### 5. Bài toán gồm "và, hoặc, không" (s04-00)

Viết lại như s01-09: "điều kiện nối bằng và, hoặc, không". Thêm một dòng ánh xạ: "∩: và · ∪: hoặc · ∖: và không". Ánh xạ này mạch 5 (s05-04) đã dùng, nhưng mạch 4 chưa từng nói.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Gọn. | Lệch nhẹ: chỉ có "và", trong khi TRỘN làm cả ∪ và ∖. |
| Ví dụ | s04-00b | Lưới 12 ô, hai thanh, hai ngoặc. | Không hiện dần. L₁, L₂ xuất hiện trước khi được định nghĩa. Không có tên người. Ghi "tập con trỏ" thay vì "tập định danh". |
| Ứng dụng thực tế | chỉ có từ khóa ở s04-00, một vế câu ở s04-00b | | **Lệch:** chưa có vai trò thật. Cần nói bộ tối ưu truy vấn chọn giữa hai cách theo chi phí, và máy tìm kiếm dùng TRỘN cho "a AND b". |
| Tính chất (có chứng minh) | s04-01 | Năm dòng cụm từ. | **Lệch:** không có lập luận. "Định danh liên tiếp" và "số giá trị" chỉ dùng tới ở mạch 5. |
| Ý tưởng | câu phụ đề ở s04-01b, s04-02 | | **Lệch:** hình ý tưởng (lưới) có rồi nhưng nằm ở phần đánh giá s04-05, không đứng trước mã giả. |
| Mã giả đủ bước, hàm con có tên | s04-01b, s04-02 | TRỘN đầy đủ, có bảng ✓. | CHỌN-HỘI: bước xếp chỉ là chú thích, không có tên hàm con, không có dòng "trả". |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 | 6 lượt bấm, i/j, ①–⑤. | Đạt cho TRỘN. **Lệch cho CHỌN-HỘI:** chạy tay chỉ có ở s04-00b, tức *trước* mã giả. |
| Cài đặt | s04-04 | Bảng 4 lưu ý. | **Lệch, lùi so với vòng trước:** không còn mã nên các lưu ý không có chỗ bám. |
| Đánh giá | s04-05 | Bất biến, duy trì, kết thúc, biên xấu nhất (mới), chi phí đọc danh sách. | Thiếu lý do của −1, trường hợp tốt nhất, trung bình, bộ nhớ, lý do đúng của phần còn lại. Không hiện dần. Tiêu đề chưa khớp nội dung. |
| Cải tiến | s04-05b (mới) | Hình, so sánh số, quy tắc nhiều điều kiện. | Thuật toán phụ thiếu câu ý tưởng, mã giả và công thức tổng quát. Câu chuyển sang mạch 5 chưa trọn. Không hiện dần. |
| Bài tập | s04-06 | Hai câu, một gợi ý. | Gần đạt: câu phần tử trùng chưa có gợi ý. |
| LỌC-SAU (thuật toán phụ, vòng rút gọn) | s04-01b | Có mã giả và công thức. | Thiếu câu ý tưởng riêng: phụ đề trên trang là của CHỌN-HỘI. Công thức chưa thế số. |

---

## Góp ý theo trang

### lec12-s04-00
- Sửa câu bài toán theo mục cần sửa 5. Đổi từ khóa "hệ CSDL" thành "bộ tối ưu truy vấn của hệ CSDL".

### lec12-s04-00b
- Hiện dần 4 lượt:
  1. lưới và hai hàng đánh dấu;
  2. thanh lọc sau;
  3. thanh giao trước, kèm hai ngoặc;
  4. kết luận.
- Ghi tên giảng viên dưới ô, như s01-09 và s05-01.
- Chú giải dưới thanh: "L₁, L₂: danh sách định danh, mỗi danh sách 1 khối; nay tính cả đọc danh sách (s01-09 chưa tính)".
- Kết luận: đổi "tập con trỏ" thành "tập định danh".

### lec12-s04-01
- Dòng "xếp theo định danh": ghi rõ "2: 90 000 · 11: 92 000 · 4: 95 000", khớp với bảng lương ở s07-07. Thêm mũi tên "chỉ mục trả theo lương".
- Dòng "hội khớp ít": thay câu đang lặp ví dụ bằng lập luận "R ⊆ L₁ ⇒ c_R ≤ c₁".
- Thêm cột "dùng ở": XẾP trong CHỌN-HỘI; s04-01b; mạch 5; s04-06.

### lec12-s04-01b
- Làm mục cần sửa 2.

### lec12-s04-02
- Dưới bảng ✓ ghi: "∩: và · ∪: hoặc · ∖: và không".
- Có thể đặt một bản thu nhỏ của lưới (chưa có đường đi) cạnh mã giả, chú thích "mỗi phép so: sang, lên hoặc chéo", để ý tưởng đi trước mã giả.

### lec12-s04-03
- Biến nhãn "chỉ ở L₂" thành dải thứ ba "chỉ ở L₂: 2, 4".
- Ghi "∪ = gộp ba dải: {1, 2, 4, 7, 11}".
- Sửa câu "nhiều nhất" theo mục cần sửa 1.
- Cạnh "đọc: khối 4" ghi "12,3 ms"; cạnh "lọc sau: khối 1, 3, 4" ghi "16,4 ms".

### lec12-s04-04
- Làm mục cần sửa 3.

### lec12-s04-05
- Đổi tiêu đề thành "Tính đúng và chi phí: trộn hai danh sách". Hiện dần: bất biến → duy trì → kết thúc → số phép so → bộ nhớ → chi phí đọc.
- (ii): "kết quả = các phần tử của L₁ ⊙ L₂ đã vượt qua, theo thứ tự tăng". Đổi "đã xét" thành "đã vượt qua" cho khớp s04-03.
- Duy trì: thêm vế "⇒ L₁[i] ∉ L₂ ⇒ xuất theo cột <".
- Kết thúc: "L₁ hết ⇒ mọi số còn lại của L₂ lớn hơn mọi số của L₁ ⇒ xuất theo cột >".
- Số phép so và hình lưới: làm theo mục cần sửa 1.
- Chú thích chi phí: "b_k: số khối của danh sách định danh L_k (không phải khối bản ghi)". Thêm "+ đọc khối 4: 4,1 ⇒ 12,3 ms (s04-00b)".

### lec12-s04-05b
- Làm mục cần sửa 4.
- Sửa nhãn "tới 13 lần so" thành "mỗi số: tới ⌊log₂ 5 000⌋ + 1 = 13 lần so (s01-02)". Như vậy chữ "log₂" có nguồn ngay trên hình.

### lec12-s04-06
- Gợi ý cho câu đầu: "chạy tay: số 2 được xuất mấy lần? Sau lần so 2 với 2, bất biến (i) còn đúng không?"
- Gợi ý (a): "¬(city < Brooklyn) cũng là city ≥ Brooklyn: dùng B+-Tree theo khoảng (mạch 2)".

---

## Chấm điểm

So với vòng trước, có ba thay đổi ảnh hưởng tới điểm:
- **Tăng:** biên số phép so có hình lưới, và trang cải tiến mới. Hai thay đổi này nâng Mạch dẫn dắt, Trực quan hóa, Liên kết ví dụ–toán, Cân bằng trực giác–chứng minh.
- **Giữ nguyên:** Từ lý thuyết đến thuật toán. Phần được của trang cải tiến bị trừ lại vì trang cài đặt mất mã, và vì thuật toán cải tiến chưa có mã giả.
- **Ba tiêu chí có điều kiện chưa lên 9:** vẫn còn nhiều chỗ "không rút ra được từ trang chiếu". Đó là chi phí CHỌN-HỘI, điều kiện giao trước thắng, lý do của −1, và tên cùng ngưỡng của cải tiến.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 10 trang (lec12-s04-00, lec12-s04-00b, lec12-s04-01, lec12-s04-01b, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-05b, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong7.md`.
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

## Tóm tắt

So với `nhan-xet-truoc.md`, vòng này chỉ có hai thay đổi nhỏ, cả hai ở cuối mạch:
- **lec12-s04-05:** dòng "phép so" thêm vế "tốt nhất min(|L₁|,|L₂|)". Trên hình lưới, hai nhãn "1 < 2" và "7 > 2" không còn đè lên nhau.
- **lec12-s04-05b:** kết luận đổi từ "TRỘN tới 9 999" thành "TRỘN tới 10 000 phép so".

Tám trang còn lại giữ nguyên. Vòng trước có năm mục "cần sửa trước hết", chưa mục nào được làm trọn. Vì vậy phần lớn những chỗ "không rút ra được từ trang chiếu" vẫn còn. Ngoài ra vòng này tôi thấy thêm một chỗ hổng mà vòng trước chưa nêu: **chi phí của bước xếp L₂** (xem mục cần sửa 1). Chỗ hổng này làm lung lay cả phép so 26 ≪ 5 001 của trang cải tiến.

---

## Kể lại như sinh viên

*Tôi đã học xong mạch 1–3. Tôi biết một lần đọc rời mất 4,1 ms, gồm 4 ms định vị và 0,1 ms truyền (s01-06). Tìm nhị phân trên s phần tử tốn tối đa ⌊log₂ s⌋ + 1 lần so (s01-02). Ví dụ Finance với lương 80 000 ở s01-09 cho lọc sau 12,3 ms, giao trước cũng 12,3 ms. Phần dưới đây tôi kể lại chỉ từ ảnh và chữ trên 10 trang của mạch 4.*

### 1. Ý đồ của phần này

Một truy vấn có nhiều điều kiện, ví dụ "khoa Comp. Sci." và "lương ≥ 90 000". Mỗi điều kiện có chỉ mục riêng, và chỉ mục trả về một tập định danh. Bài toán là lấy các bản ghi thỏa mọi điều kiện mà đọc ít khối nhất (s04-00).

Trang s04-00b so hai cách làm:
- **Lọc sau:** đọc L₁, rồi đọc khối 1, 3, 4; tổng 16,4 ms.
- **Giao trước:** đọc thêm L₂ (+1 lần đọc) nhưng bỏ được 2 khối, chỉ đọc khối 4; tổng 12,3 ms.

Muốn giao nhanh trong bộ nhớ thì xếp hai danh sách theo định danh, rồi trộn bằng hai con trỏ (TRỘN). Phần này đi theo thứ tự: ví dụ → tính chất → CHỌN-HỘI và LỌC-SAU → TRỘN và chạy tay → cài đặt → tính đúng và số phép so → cải tiến khi hai danh sách lệch kích thước → bài tập.

Những chỗ tôi chưa kể lại được:
- **Khi nào giao trước thắng, khi nào hòa: không rút ra được từ trang chiếu (lec12-s04-00b, lec12-s04-01b).** Tôi chỉ có một ví dụ, và giao trước thắng ở ví dụ đó. Ví dụ Finance ở s01-09 thì hòa (12,3 = 12,3), nhưng mạch 4 không nhắc tới.
- **Bài toán chỉ nói "thỏa mọi điều kiện", vậy TRỘN làm ∪ để làm gì: không rút ra được từ trang chiếu (lec12-s04-00, lec12-s04-02).**
- **Phần này dừng ở vấn đề gì còn bỏ ngỏ: không rút ra được từ trang chiếu (lec12-s04-05b).** Câu "hai danh sách 5 000: TRỘN tới 10 000 phép so" đứng một mình, không nói vì sao cải tiến vừa học không giúp được, cũng không nói gì sẽ đến tiếp.

### 2. Các phương pháp và thuật toán

**(a) LỌC-SAU** (s04-00b, s04-01b)
- **Ý tưởng:** đọc mọi khối chứa bản ghi của điều kiện thứ nhất, rồi kiểm điều kiện thứ hai ngay trong bộ nhớ.
- **Các bước trên ví dụ:** đọc danh sách Comp. Sci. [1, 7, 11]; đọc khối 1, 3, 4; giữ bản ghi 11.
- **Chi phí:** một lần đọc danh sách L₁, cộng mỗi khối bản ghi một lần đọc rời. Tôi kể lại được.
- **Không rút ra được từ trang chiếu (lec12-s04-01b):**
  - Muốn ra 16,4 ms thì phải thay b₁ = 1, c₁ = 3. Trang không thế số; tôi phải tự làm.
  - Trên trang này b₁ chưa được định nghĩa; c₁ chỉ có nhãn "khối bản ghi".
  - Nên chọn điều kiện nào làm φ₁.

**(b) CHỌN-HỘI** (s04-01b)
- **Ý tưởng:** giao hai tập định danh trong bộ nhớ, rồi chỉ đọc khối của phần giao.
- **Các bước:** lấy L₁ và L₂; xếp theo định danh; TRỘN với phép ∩, được {11}; đọc khối 4.
- **Khác LỌC-SAU ở đâu:** tốn thêm một lần đọc L₂, đổi lại bỏ được các khối không chứa kết quả.
- **Không rút ra được từ trang chiếu (lec12-s04-01b):**
  - Chi phí tổng của CHỌN-HỘI. Muốn ra 12,3 ms, tôi phải tự ghép 8,2 ms ở s04-05 với một lần đọc khối 4.
  - Dòng "▷ xếp theo định danh" chỉ là chú thích: xếp L₂ hay xếp cả hai, và tốn bao nhiêu phép so.
  - Hàm không có dòng "trả".

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02 → s04-05), thuật toán chính
- **Ý tưởng:** hai danh sách đều tăng, nên số nhỏ hơn trong hai số đang trỏ chắc chắn không có ở danh sách kia. Xuất nó hay không tùy phép toán, rồi tiến con trỏ của nó.
- **Các bước:**
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Chừng nào cả hai danh sách còn phần tử thì so hai số đang trỏ:
     - bằng nhau: ∩ và ∪ xuất, tiến cả hai con trỏ;
     - số của L₁ nhỏ hơn: ∪ và ∖ xuất, tiến i;
     - số của L₂ nhỏ hơn: chỉ ∪ xuất, tiến j.
  3. Khi một danh sách hết, xuất phần còn lại theo bảng ✓.
- **Chạy tay (s04-03):** tôi theo được đủ năm phép so ①–⑤ nhờ tam giác i, j và cột "i tiến / j tiến". Kết quả: ∖ cho {1, 7}, ∩ cho {11}, rồi đọc khối 4.
- **Vì sao đúng (s04-05):** ví dụ lần so 4, [2, 4] < 7 < [11], cho thấy 7 không có trong L₂. Tôi kể lại được.
- **Số phép so:** mỗi phép so là một bước sang phải, lên hoặc đi chéo trên lưới; chạm mép thì dừng. Tôi thấy được 5 bước.
- **Không rút ra được từ trang chiếu (lec12-s04-05):**
  - **Vì sao có "−1".** Câu "mỗi lần tiến ≥ 1" chỉ cho tôi ≤ |L₁| + |L₂|.
  - **Khi nào đạt "tốt nhất min(|L₁|,|L₂|)".** Vế này mới thêm ở vòng này, nhưng không có ví dụ, cũng không có đường đi nào trên lưới minh họa.
  - **Bộ nhớ cần bao nhiêu.**
  - **Vì sao xuất phần còn lại là đúng.**

**(d) Cải tiến khi hai danh sách lệch kích thước** (s04-05b), thuật toán phụ
- **Ý tưởng tôi đoán từ hình:** với mỗi số của danh sách ngắn, tìm nhị phân trong danh sách dài. Mỗi số tốn tới 13 lần so, hai số tốn 26, thay cho 5 001 phép so của TRỘN. Tôi đoán được nhờ đã học s01-02. **Trên trang không có chữ "tìm nhị phân" và không có câu ý tưởng nào.**
- **Không rút ra được từ trang chiếu (lec12-s04-05b):**
  - mã giả;
  - công thức chung, và với độ dài nào thì nên chuyển từ TRỘN sang cách này;
  - L₂ có phải đã xếp theo định danh sẵn không. Nếu L₂ là danh sách lương như ở s04-01 thì trước hết phải xếp, mà xếp 5 000 số tốn nhiều hơn 26 phép so rất nhiều;
  - cách này có làm được ∪ không;
  - số khối phải đọc có giảm không, trong khi mục tiêu của bài toán là đọc ít khối nhất.
- **Nhiều điều kiện VÀ:** giao từ danh sách ngắn nhất, vì danh sách trung gian không dài hơn nó. Tôi kể lại được.
- **Kết luận "tới 10 000":** ở s04-05 tôi tính được 5 000 + 5 000 − 1 = 9 999. Tôi không biết 10 000 là số làm tròn hay là một biên khác. **Không rút ra được (lec12-s04-05b).**

**(e) Phủ định** (s04-01, s04-06)
- "¬φ: định danh còn tồn tại trừ L(φ)" là phép ∖ với tập mọi định danh. Tôi hiểu được.
- **Lấy tập "mọi định danh còn tồn tại" từ đâu: không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-06).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| Hai thanh 16,4 / 12,3 ms, ngoặc "−2 khối", "+1 đọc L₂" (s04-00b) | Mỗi đoạn là một lần đọc rời 4,1 ms. Giao trước thêm 1 đoạn, bớt 2 đoạn. | Vì sao mỗi danh sách chỉ tốn đúng một đoạn: **không rút ra được.** |
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương, nên phải xếp lại theo định danh. | Định danh nào có mức lương nào: trang không ghi. Chi phí của bước xếp: **không rút ra được.** |
| LỌC-SAU: t_S + b₁t_T + c₁(t_S+t_T) (s04-01b) | (1) đọc L₁: một lần định vị, truyền b₁ khối. (2) mỗi khối bản ghi một lần đọc rời. | b₁, c₁ chưa được định nghĩa; trang không thế số ra 16,4 ms. |
| Bảng ✓ (s04-02) | Kết quả phép so quyết định có xuất hay không. | Đủ. |
| 5 = 3 + 3 − 1, nhiều nhất (s04-03) | Năm phép so cho hai danh sách dài 3. | Vì sao lần chạy này là nhiều nhất: **không rút ra được.** |
| Bất biến (i) đã xét < min(L₁[i], L₂[j]); (ii) xuất đúng (s04-05) | Mọi số đã đi qua đều nhỏ hơn cả hai số đang trỏ. | Vế (ii) mơ hồ. Trang này ghi "đã xét", còn s04-03 ghi "đã vượt qua". |
| L₂[..j−1] < L₁[i] < L₂[j..] (s04-05) | L₁[i] kẹp giữa phần đã qua và phần chưa qua của L₂. | Thiếu vế kết "⇒ L₁[i] ∉ L₂"; tôi tự suy ra được. |
| ≤ \|L₁\|+\|L₂\|−1; tốt nhất min(\|L₁\|,\|L₂\|) (s04-05) | Mỗi phép so tiến ít nhất một con trỏ. | Lý do của −1, và ví dụ cho trường hợp tốt nhất: **không rút ra được.** |
| 2t_S + (b₁+b₂)t_T = 8,2 ms (s04-05) | Hai lần định vị, rồi truyền các khối của hai danh sách. | "b_k: khối của L_k" chưa nói rõ là khối danh sách. 8,2 + 4,1 = 12,3 khớp thanh ở s04-00b: **không rút ra được.** |
| 2(⌊log₂ 5 000⌋+1) = 26 ≪ 5 001 (s04-05b) | 2 lần tìm, mỗi lần tối đa 13 lần so; 5 001 là biên của TRỘN. | Dạng tổng quát, ngưỡng, giả thiết L₂ đã xếp: **không rút ra được.** |
| ¬φ = định danh còn tồn tại trừ L(φ) (s04-06) | Phủ định là phép hiệu với tập mọi định danh. | Không nói nguồn của tập "còn tồn tại". |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| 1. Hoàn tất lập luận số phép so; làm lưới thành hình chính (s04-05, s04-03) | **Làm một phần nhỏ** | Đã thêm chữ "tốt nhất min(\|L₁\|,\|L₂\|)" và tách hai nhãn đang đè nhau. Còn thiếu:<br>• lý do của −1;<br>• ví dụ cho trường hợp tốt nhất, và đường đi mờ tương ứng trên lưới;<br>• bộ nhớ;<br>• phóng to lưới và cho hiện dần theo ①–⑤;<br>• câu chú thích dưới hình (`mach.md` có ghi "Năm bước bằng 3 + 3 − 1" nhưng ảnh không có).<br>Vị trí nhãn mới còn gây nhầm: "1 < 2" nằm sát ② (bước lên), không nằm cạnh ① (bước sang). Câu "5 = 3 + 3 − 1, nhiều nhất" ở s04-03 vẫn chưa có lý do. |
| 2. Chi phí CHỌN-HỘI, điều kiện giao trước thắng, ví dụ Finance hòa (s04-01b) | **Chưa làm** | Đây vẫn là lỗ hổng lớn nhất về ý đồ. |
| 3. Định nghĩa b_k, nối 8,2 ms với 12,3 ms | **Chưa làm** | |
| 4. Hàm con có tên, dòng "trả" | **Chưa làm** | |
| 5. Vòng rút gọn cho cải tiến (ý tưởng, mã giả, công thức chung, giới hạn, câu chuyển, hiện dần) | **Chưa làm; một sửa số làm lệch** | Kết luận đổi 9 999 thành 10 000. Số mới khớp s05-00 và s06-04, nhưng lệch với biên \|L₁\|+\|L₂\|−1 = 9 999 ngay trang trước (s04-05), và lệch với s05-01, s05-03b. Câu kết luận vẫn không nói vì sao cải tiến không cứu được trường hợp này. |
| 6. Bài toán gồm "và, hoặc, không" (s04-00) | **Chưa làm** | |
| Hiện dần ở s04-00b, s04-05, s04-05b | **Chưa làm** | Chỉ s04-03 có lượt bấm (6 lượt). |
| Tên người, lương của từng định danh (s04-00b, s04-01) | **Chưa làm** | |
| s04-01: cột "dùng ở", lập luận cho "hội khớp ít" | **Chưa làm** | |
| s04-03: dải "chỉ ở L₂", ∪ = gộp ba dải | **Giữ như vòng trước** | |
| s04-04: đưa mã trở lại, lưu ý chỉ vào dòng mã | **Chưa làm** | Trang vẫn chỉ có 4 dòng lưu ý không có mã để bám. |
| s04-05: vế "∉ L₂", lý do kết thúc, đổi tiêu đề | **Chưa làm** | |
| s04-06: gợi ý cho câu phần tử trùng, gợi ý cho (a) | **Chưa làm** | |

---

## Những chỗ cần sửa trước hết

### 1. Chi phí đầy đủ của CHỌN-HỘI, gồm cả bước xếp (s04-01b, s04-01, s04-04, s04-05b)

**Điểm mới ở vòng này.** Mô hình chi phí của bài (s01-09) đếm hai thứ: *khối đọc* và *phép so*. Tuy vậy, chưa trang nào tính phép so của bước "xếp theo định danh". Bước này có tồn tại thật: s04-01 cho thấy danh sách lương [2, 11, 4] phải xếp lại.
- Với 3 phần tử, xếp tốn tối đa 3 phép so, không đáng kể.
- Với danh sách 5 000 định danh từ một điều kiện khoảng, xếp tốn cỡ 5 000 · log₂ 5 000 ≈ 60 000 phép so, lớn hơn hẳn 9 999 phép so của TRỘN.

Hệ quả cho trang cải tiến s04-05b: phép so 26 ≪ 5 001 chỉ đúng khi **L₂ đã xếp theo định danh sẵn**. Trường hợp này xảy ra với điều kiện bằng (danh sách định danh dưới một khóa được giữ theo thứ tự) hoặc với danh sách đảo (mạch 5). Nếu L₂ đến từ điều kiện khoảng thì cải tiến mất tác dụng.

**Đề xuất cho s04-01b:**
- Mã giả với hàm con có tên:
  - L₁ ← TRA-CHỈ-MỤC(φ₁)
  - L₂ ← TRA-CHỈ-MỤC(φ₂)
  - nếu φ₂ là khoảng: L₂ ← XẾP(L₂) ▷ ≈ |L₂| log₂|L₂| phép so, không đọc khối
  - R ← TRỘN(L₁, L₂, ∩)
  - trả ĐỌC-KHỐI(R)
- Đặt hai công thức song song, cùng kiểu ngoặc như s04-05:
  - CHỌN-HỘI: 2t_S + (b₁+b₂)t_T + k_R(t_S+t_T) = 8,2 + 4,1 = **12,3 ms**;
  - LỌC-SAU: t_S + b₁t_T + k₁(t_S+t_T) = 4,1 + 3 · 4,1 = **16,4 ms**.
- Ngay dưới, định nghĩa ký hiệu: b_k là số khối của *danh sách định danh* L_k; k₁, k_R là số khối *bản ghi* của L₁ và của R. Nên dùng k thay cho c, vì c đã được dùng cho "thùng tràn" ở mạch 3.
- Lượt bấm cuối nêu điều kiện thắng: "giao trước rẻ hơn khi số khối bỏ được, (k₁ − k_R), vượt chi phí đọc L₂: (k₁ − k_R)(t_S+t_T) > t_S + b₂t_T". Kèm hai hàng ví dụ:
  - Comp. Sci.: bỏ 2 khối, thắng 4,1 ms;
  - Finance (s01-09): bỏ 1 khối, **hòa 12,3 = 12,3**.

**Ở s04-04**, thêm dòng lưu ý: "XẾP chỉ cần cho điều kiện khoảng; với 5 000 định danh, XẾP tốn nhiều phép so hơn TRỘN".

### 2. Viết cải tiến thành "con trỏ j nhảy thay vì bước", có đủ vòng rút gọn (s04-05b)

Hiện trang chỉ có số liệu và hình chia đôi. Tôi đề xuất trình bày cải tiến như một bước lặp lại từ ý tưởng của TRỘN, dùng lại chính hình lưới ở s04-05.

**Hình ý tưởng (trái):**
- Lưới hẹp và cao: 2 cột (L₁ có 2 số), trục dọc ghi "L₂: 5 000".
- Đường đi của TRỘN gần như toàn bước "lên": một cột dài màu cam, nhãn "≈ 5 000 bước lên, mỗi bước một phép so".
- Lượt bấm sau: thay cột cam bằng một mũi tên nhảy màu lam, nhãn "tìm nhị phân: ≤ 13 phép so".
- Câu ý tưởng ở dòng đầu trang: "Khi L₁ ngắn, đường đi gần như chỉ đi lên. Thay mỗi chuỗi bước lên bằng một lần tìm nhị phân trên L₂ (s01-02)."

**Mã giả (phải):**
```
GIAO-NHẢY(L₁, L₂)   ▷ |L₁| ≪ |L₂|, L₂ đã xếp theo định danh
  R ← []; j ← 1
  với mỗi x trong L₁:
    j ← TÌM-NHỊ-PHÂN(L₂[j..], x)   ▷ vị trí đầu tiên ≥ x
    nếu j ≤ |L₂| và L₂[j] = x: thêm x vào R
  trả R
```
Trong mã giả này, j không lùi, đúng như con trỏ của TRỘN. Đó là sợi dây nối cải tiến với thuật toán gốc.

**Độ phức tạp, ghi theo dạng chung rồi mới thế số:**
- |L₁|(⌊log₂|L₂|⌋+1) so với |L₁|+|L₂|−1.
- Với |L₂| = 5 000: 13|L₁| < |L₁| + 4 999 ⇔ **|L₁| ≤ 416**. Đó là ngưỡng chuyển từ TRỘN sang GIAO-NHẢY.

**Hai giới hạn và một giả thiết, ghi rõ trên trang:**
- Cách này chỉ làm được ∩ và L₁ ∖ L₂. Phép ∪ vẫn phải xuất cả L₂.
- Số khối đọc không đổi: L₂ vẫn phải đọc. Cải tiến chỉ bớt phép so trong bộ nhớ.
- L₂ phải đã xếp sẵn (xem mục cần sửa 1).

**Câu chuyển thay cho kết luận hiện tại:** "Hai danh sách cùng 5 000: GIAO-NHẢY tốn 5 000 · 13 = 65 000 > 9 999, nên không giúp được; TRỘN vẫn tới 9 999 ≈ 10 000 phép so → mạch 5: 313 phép AND." Câu này vừa giữ con số 10 000 mà s05-00 dùng, vừa không lệch với biên ở s04-05.

**Hình chia đôi hiện tại:** mũi tên từ L₁[1] đang cắm vào đầu trái thanh L₂, trong khi các ngoặc thu về quanh vị trí ④. Nên cho mũi tên kết thúc tại đúng vạch đứt của ④. Đổi nhãn "tới 13 lần so" thành "④ … ⑬: mỗi số tới ⌊log₂ 5 000⌋+1 = 13 lần so".

### 3. Lý do của −1, ví dụ tốt nhất, bộ nhớ (s04-05, s04-03)

Tách dòng "phép so" thành ba dòng, hiện dần:
- **Xấu nhất:** ≤ |L₁| + |L₂| − 1. Lý do: muốn dừng thì đường đi phải chạm mép. Trước bước cuối, đường đi đứng ở ô cuối của ít nhất một danh sách, nên số con trỏ đã tiến không vượt quá |L₁| + |L₂| − 2; bước cuối thêm 1. Trên lưới: "chạm mép phải cần 3 bước sang, trước đó lên được tối đa 2 bước ⇒ 3 + 3 − 1 = 5".
- **Tốt nhất:** min(|L₁|, |L₂|). Ví dụ [1, 2, 3] với [7, 8, 9]: 3 bước sang phải liền nhau. Vẽ thành đường mờ trên lưới, nhãn "tốt nhất: 3".
- **Bộ nhớ:** ngoài kết quả, chỉ cần hai con trỏ. Mỗi danh sách cần một khối đệm và được đọc tuần tự, nên trộn được cả danh sách lớn hơn bộ nhớ.

Hình lưới: phóng lên khoảng nửa trang, hiện dần theo ①–⑤, và đặt nhãn "1 < 2" cạnh ①.

Ở s04-03, đổi câu "5 = 3 + 3 − 1, nhiều nhất" thành "nhiều nhất, vì hai số cuối bằng nhau (11 = 11): đường đi tới đúng góc (s04-05)".

### 4. Đưa mã trở lại trang cài đặt (s04-04)

Bảng hiện tại nhắc tới `phep`, `DemSoSanh`, `so`, `L1[i:]`, nhưng sinh viên không thấy dòng mã nào. Câu "truyền DemSoSanh vào so" và cụm "khoảng: xếp trước" đều không hiểu được nếu chỉ đọc trang.

Đề xuất bố cục hai cột:
- **Trái:** khoảng 15 dòng Python của `tron(L1, L2, phep, so)`.
- **Phải:** bốn ô lưu ý, mỗi ô có đường nối vào đúng dòng mã:
  - `phep` nhận `'giao'`, `'hop'`, `'hieu'`; `'hieu'` không đối xứng.
  - `so(a, b)` là hàm so có đếm; trên ví dụ s04-03, bộ đếm phải ra 5.
  - `L1[i:]`, `L2[j:]` là phần còn lại, ứng với hai dòng cuối của mã giả.
  - Đầu vào phải tăng nghiêm ngặt. Với điều kiện khoảng, gọi `sorted()` trước, và tính cả chi phí của bước này (mục cần sửa 1). Mã không tự kiểm điều này; câu hỏi đầu ở s04-06 xoay quanh đúng chỗ đó.

### 5. Bài toán, ứng dụng thật, hiện dần (s04-00, s04-00b)

- **s04-00:** viết lại bài toán như s01-09: "điều kiện nối bằng và, hoặc, không". Thêm một dòng ánh xạ "∩: và · ∪: hoặc · ∖: và không"; ánh xạ này mạch 5 (s05-04) đã dùng.
- **Ứng dụng thật, một dòng:** "bộ tối ưu truy vấn của hệ CSDL ước lượng hai chi phí, rồi chọn giữa lọc sau và giao trước; máy tìm kiếm dùng TRỘN cho truy vấn `a AND b`".
- **s04-00b, hiện dần 4 lượt:**
  1. lưới và hai hàng đánh dấu;
  2. thanh lọc sau;
  3. thanh giao trước, kèm hai ngoặc;
  4. kết luận.
- Đổi "tập con trỏ" thành "tập định danh" cho khớp với s04-00.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Gọn. | Chỉ nêu "và", trong khi TRỘN làm cả ∪ và ∖. |
| Ví dụ | s04-00b | Lưới 12 ô, hai thanh, hai ngoặc. | Không hiện dần. Dùng L₁, L₂ trước khi định nghĩa. Ghi "tập con trỏ". |
| Ứng dụng thực tế | chỉ có từ khóa ở s04-00 | | **Lệch:** chưa nói vai trò thật của thuật toán (bộ tối ưu truy vấn, `AND` trong máy tìm kiếm). |
| Tính chất (có chứng minh) | s04-01 | Năm dòng ví dụ. | **Lệch:** không có lập luận nào, kể cả lập luận ngắn "R ⊆ L₁ ⇒ k_R ≤ k₁". Không nói tính chất nào được dùng ở đâu. |
| Ý tưởng | câu phụ đề ở s04-01b, s04-02 | | **Lệch:** hình ý tưởng (lưới) chỉ xuất hiện ở phần đánh giá s04-05, không đứng trước mã giả. |
| Mã giả đủ bước, hàm con có tên | s04-01b, s04-02 | TRỘN đầy đủ, có bảng ✓. | CHỌN-HỘI: bước xếp chỉ là chú thích, không có hàm con có tên, không có dòng "trả". |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 | 6 lượt bấm, i/j, ①–⑤. | Đạt cho TRỘN. **Lệch cho CHỌN-HỘI:** chạy tay duy nhất nằm ở s04-00b, tức *trước* mã giả, và không thế số vào công thức. |
| Cài đặt | s04-04 | Bảng 4 lưu ý. | **Lệch:** không có mã để các lưu ý bám vào; thiếu lưu ý về chi phí xếp. |
| Đánh giá | s04-05 | Bất biến, duy trì, kết thúc, biên xấu nhất, chữ "tốt nhất" (mới), chi phí đọc danh sách. | Thiếu lý do của −1, ví dụ tốt nhất, trung bình, bộ nhớ, lý do đúng của phần còn lại. Không hiện dần. Tiêu đề "Tính đúng" không khớp nội dung (trang còn có chi phí). |
| Cải tiến | s04-05b | Hình chia đôi, phép so số, quy tắc nhiều điều kiện. | **Lệch:** chưa lặp lại từ ý tưởng của TRỘN. Thuật toán phụ thiếu câu ý tưởng, mã giả, công thức chung, giả thiết "L₂ đã xếp". Kết luận 10 000 lệch biên 9 999. Không hiện dần. |
| Bài tập | s04-06 | Hai câu, một gợi ý. | Câu về phần tử trùng chưa có gợi ý. |
| LỌC-SAU, CHỌN-HỘI (thuật toán phụ, vòng rút gọn) | s04-01b | Có mã giả; LỌC-SAU có công thức. | LỌC-SAU thiếu câu ý tưởng riêng và phần thế số. CHỌN-HỘI thiếu công thức chi phí. |

---

## Góp ý theo trang

- **lec12-s04-00:** làm mục cần sửa 5. Đổi từ khóa "hệ CSDL" thành "bộ tối ưu truy vấn".
- **lec12-s04-00b:**
  - hiện dần 4 lượt;
  - ghi tên giảng viên dưới ô, như s01-09;
  - chú giải dưới thanh: "L₁, L₂: danh sách định danh, mỗi danh sách 1 khối; nay tính cả đọc danh sách (s01-09 chưa tính)";
  - đổi "tập con trỏ" thành "tập định danh".
- **lec12-s04-01:**
  - ghi rõ "2: 90 000 · 11: 92 000 · 4: 95 000 (chỉ mục trả theo lương)", thêm "→ XẾP: 3 phép so; 5 000 định danh: ≈ 60 000";
  - dòng "hội khớp ít": thay bằng lập luận "R ⊆ L₁ ⇒ k_R ≤ k₁";
  - thêm cột "dùng ở".
- **lec12-s04-01b:** làm mục cần sửa 1.
- **lec12-s04-02:**
  - dưới bảng ✓ ghi "∩: và · ∪: hoặc · ∖: và không";
  - đặt một bản thu nhỏ của lưới (chưa có đường đi) cạnh mã giả, chú thích "mỗi phép so: sang, lên hoặc chéo".
- **lec12-s04-03:**
  - biến nhãn "chỉ ở L₂" thành dải thứ ba "chỉ ở L₂: 2, 4"; ghi "∪ = gộp ba dải";
  - cạnh "đọc: khối 4" ghi 12,3 ms; cạnh "lọc sau" ghi 16,4 ms;
  - sửa câu "nhiều nhất" theo mục cần sửa 3.
- **lec12-s04-04:** làm mục cần sửa 4.
- **lec12-s04-05:**
  - đổi tiêu đề thành "Tính đúng và chi phí: trộn hai danh sách";
  - vế (ii) của bất biến: "kết quả = các phần tử của L₁ ⊙ L₂ đã vượt qua, theo thứ tự tăng"; dùng "đã vượt qua" như s04-03;
  - dòng duy trì: thêm "⇒ L₁[i] ∉ L₂ ⇒ xuất theo cột <";
  - dòng kết thúc: thêm "L₁ hết ⇒ phần còn lại của L₂ lớn hơn mọi số của L₁ ⇒ xuất theo cột >";
  - làm mục cần sửa 3;
  - chú thích dưới công thức: "b_k: số khối của danh sách định danh L_k; + đọc khối 4 = 12,3 ms (s04-00b)".
- **lec12-s04-05b:** làm mục cần sửa 2. Thống nhất "9 999 (≈ 10 000)".
- **lec12-s04-06:**
  - gợi ý cho câu đầu: "chạy tay: số 2 được xuất mấy lần? Sau lần so 2 với 2, bất biến (i) còn đúng không?";
  - gợi ý cho (a): "¬(city < Brooklyn) chính là city ≥ Brooklyn: dùng B+-Tree theo khoảng (mạch 2)";
  - nêu nguồn của tập "còn tồn tại", ví dụ "bitmap tồn tại E, mạch 5".

---

## Chấm điểm

So với vòng trước, nội dung gần như không đổi:
- Vế "tốt nhất" được thêm nhưng chưa có lý do hay ví dụ.
- Nhãn trên lưới hết đè nhau nhưng còn lệch vị trí.
- Con số 10 000 lệch với biên 9 999 ngay trang trước.

Cộng trừ các điểm trên thì điểm giữ nguyên. Ba tiêu chí có điều kiện chưa lên 9 được, vì mục Kể lại vẫn còn nhiều chỗ "không rút ra được từ trang chiếu": chi phí CHỌN-HỘI, điều kiện giao trước thắng, lý do của −1, tên và ngưỡng của cải tiến, chi phí bước xếp.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

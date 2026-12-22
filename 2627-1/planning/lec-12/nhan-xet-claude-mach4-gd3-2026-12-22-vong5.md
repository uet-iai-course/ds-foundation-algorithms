# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 9 trang (lec12-s04-00, lec12-s04-00b, lec12-s04-01, lec12-s04-01b, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong4.md`.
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

*Tôi đã học mạch 1–3. Ở s01-09 tôi đã gặp bài toán 2 với ví dụ Finance và lương 80 000, kèm hai con số "riêng Finance: 8,2 ms" và "giao trước: 4,1 ms". Dưới đây tôi chỉ kể từ ảnh và chữ trên 9 trang của mạch 4.*

### 1. Ý đồ của phần này

Truy vấn có hai điều kiện, "khoa Comp. Sci." và "lương ≥ 90 000". Mỗi điều kiện có một chỉ mục trả về tập định danh. Bài toán là lấy các bản ghi thỏa cả hai mà đọc ít khối nhất (s04-00).

Trang s04-00b cho tôi thấy hai cách:
- **Lọc sau:** đọc danh sách L₁ rồi đọc các khối 1, 3, 4, tổng 16,4 ms.
- **Giao trước:** đọc L₁, đọc L₂, giao hai danh sách trong bộ nhớ, rồi chỉ đọc khối 4, tổng 12,3 ms.

Giao trước rẻ hơn. Muốn giao nhanh thì xếp hai danh sách tăng dần rồi trộn bằng hai con trỏ. Mạch đi qua: ví dụ, tính chất, CHỌN-HỘI và LỌC-SAU, TRỘN, chạy tay, mã Python, tính đúng và chi phí, rồi bài tập.

Những chỗ tôi không kể lại được:
- **Khi nào giao trước thắng, khi nào thua: không rút ra được từ trang chiếu (lec12-s04-00b, lec12-s04-01, lec12-s04-05).** Tôi chỉ có một ví dụ. Từ hai thanh ở s04-00b tôi tự tính được rằng giao trước trả thêm một lần đọc (L₂) để bớt hai lần (khối 1, 3). Nhưng không trang nào nói nếu L₂ dài nhiều khối, hoặc phần giao chiếm gần hết L₁, thì sao.
- **Vì sao s01-09 nói "giao trước 4,1 ms" mà ở đây lại là 12,3 ms: không rút ra được từ trang chiếu (lec12-s04-00b).**
  - Tôi đoán s01-09 chưa tính tiền đọc hai danh sách.
  - Nếu tính cả tiền đó thì ví dụ Finance ra hòa: lọc sau là L₁ cộng khối 1, 3, tức 12,3 ms; giao trước là L₁, L₂ cộng khối 3, cũng 12,3 ms. Trang không nói điều này.
- **Bài toán chỉ nói "thỏa mọi điều kiện". Vậy TRỘN làm ∪ để làm gì: không rút ra được từ trang chiếu (lec12-s04-00, lec12-s04-01b).** Phép ∖ thì s04-03 đã giải thích: "Comp. Sci. và không lương từ 90 000".
- **Năm dòng ở s04-01, mỗi dòng dẫn tới bước nào của thuật toán: không rút ra được từ trang chiếu (lec12-s04-01).** Riêng dòng "hội khớp ít" thì nay trùng với s04-00b.

### 2. Các phương pháp và thuật toán

**(a) LỌC-SAU** (s04-00b, s04-01b)
- Ý tưởng: dùng chỉ mục của một điều kiện, đọc mọi khối chứa bản ghi của nó, rồi kiểm điều kiện kia trong bộ nhớ.
- Các bước, ở ví dụ:
  1. Tra chỉ mục Comp. Sci. được [1, 7, 11]. Thanh thời gian tính bước này là một lần đọc.
  2. Đọc khối 1, 3, 4.
  3. Giữ bản ghi 11, bản ghi duy nhất có lương ≥ 90 000.
- Vì sao giải được: đúng, nhưng phải đọc cả khối 1 và 3 dù hai khối này không có kết quả.
- Còn thiếu:
  - **Chi phí tổng quát của LỌC-SAU: không rút ra được từ trang chiếu (lec12-s04-01b).** Chỉ có con số 16,4 ms ở s04-00b.
  - **Nên chọn điều kiện nào làm φ₁: không rút ra được từ trang chiếu (lec12-s04-01b).**

**(b) CHỌN-HỘI** (s04-01b)
- Ý tưởng: giao hai tập định danh trong bộ nhớ, rồi chỉ đọc khối của phần giao.
- Các bước:
  1. Lấy L₁, L₂ từ hai chỉ mục.
  2. Xếp tăng.
  3. TRỘN với ∩ được {11}.
  4. Đọc khối 4.
- Khác LỌC-SAU: trả thêm một lần đọc danh sách L₂, bù lại không phải đọc các khối nằm ngoài phần giao.
- Còn thiếu:
  - Dòng "▷ xếp tăng" đứng riêng sau L₂. Tôi không biết dòng này xếp L₂ hay cả hai danh sách, và bước xếp tốn gì. Tôi phải ghép với dòng đầu của s04-01 ([2, 11, 4] → [2, 4, 11]). **Không rút ra được trọn vẹn từ trang chiếu (lec12-s04-01b).**
  - Ba hàm con (tra chỉ mục, xếp, đọc khối) không có tên. Hàm không có dòng "trả" kết quả.

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02, s04-03, s04-04, s04-05)
- Ý tưởng: hai danh sách đều tăng, nên so hai số đang đứng đầu. Số nhỏ hơn chắc chắn không có ở danh sách kia. Xuất hay không là tùy phép toán, rồi tiến con trỏ của số đó.
- Các bước:
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Khi cả hai còn phần tử, so hai số đang trỏ:
     - bằng nhau: ∩ và ∪ xuất, tiến cả hai con trỏ;
     - bên L₁ nhỏ hơn: ∪ và ∖ xuất, tiến i;
     - bên L₂ nhỏ hơn: chỉ ∪ xuất, tiến j.
  3. Khi một danh sách hết, xuất phần còn lại theo bảng ✓.
- Chạy tay ở s04-03 tôi theo được trọn năm phép so ①–⑤ nhờ tam giác i, j, cột "i tiến / j tiến" và hai dải ∩, ∖. Lời giải là {1, 7}.
- Vì sao số nhỏ hơn không có ở bên kia: s04-05 nay cho đủ hai vế.
  - Vế trái: các số đã bị vượt qua của L₂ đều nhỏ hơn L₁[i], do bất biến (i).
  - Vế phải: các số chưa xét của L₂ đều lớn hơn L₁[i], do L₂ tăng.
  - Có số liệu kèm theo: lần so 4, [2, 4] < 7 < [11].
  - Trường hợp bằng nhau và trường hợp đối xứng có ghi một câu. **Tôi kể lại được.**
- Mã Python (s04-04) nay đủ ba nhánh và khớp từng dòng với mã giả. `so_sanh` chưa được định nghĩa nhưng chú thích "so trả −1, 0, 1" là đủ dùng.
- Số phép so:
  - **Vì sao "5 = 3 + 3 − 1" là "nhiều nhất", khi nào ít nhất, nói chung tốn bao nhiêu phép so: không rút ra được từ trang chiếu (lec12-s04-03, lec12-s04-05).**
  - Bản trước, s04-05 có biên "min(|L₁|, |L₂|) tới |L₁| + |L₂| − 1". Bản này đã bỏ.
  - Thế mà s05-00 lại mở đầu bằng câu "TRỘN tốn tới 10 000 phép so".

**(d) Phủ định** (s04-01, s04-06)
- "¬φ: định danh còn tồn tại trừ L(φ)", tức là phép hiệu với tập mọi định danh. Đủ để bắt tay vào bài 12.16.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| Thanh 16,4 ms và 12,3 ms (s04-00b) | Mỗi đoạn là một lần đọc rời: 4 ms định vị cộng 0,1 ms truyền. Lọc sau có 4 đoạn, giao trước có 3. | "L₁", "L₂" xuất hiện trên thanh trước khi được định nghĩa (s04-01b mới định nghĩa). Đọc một danh sách tốn đúng một lần đọc vì sao: **không rút ra được (lec12-s04-00b).** |
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương, nên phải xếp lại theo định danh. | Không có tên người nên không kiểm được định danh nào ứng với mức lương nào. Bước xếp tốn gì: **không rút ra được (lec12-s04-01).** |
| Bảng ✓ (s04-02) | Kết quả so (=, <, >) quyết định từng phép toán có xuất hay không. | Đủ. |
| 5 = 3 + 3 − 1, nhiều nhất (s04-03) | Năm phép so với hai danh sách dài 3. | Vì sao trừ 1, vì sao là nhiều nhất, công thức tổng quát: **không rút ra được (lec12-s04-03, lec12-s04-05).** |
| Bất biến (i) "đã xét < min(L₁[i], L₂[j])", (ii) "xuất đúng" (s04-05) | Mọi số đã bị vượt qua đều nhỏ hơn hai số đang trỏ, và phần đã xuất đúng là phần kết quả ứng với các số đó. | "Đã xét" (s04-05) và "đã vượt qua" (s04-03) là hai tên cho một khái niệm. Vì sao (i) vẫn đúng sau khi i tiến chưa được nói. |
| L₂[..j−1] < L₁[i] < L₂[j..] (s04-05) | L₁[i] lọt giữa phần đã qua và phần chưa qua của L₂, nên không có trong L₂. Ví dụ: [2, 4] < 7 < [11]. | Còn thiếu vế kết "⇒ L₁[i] ∉ L₂ ⇒ xuất theo cột <". Ý đó tự suy ra được. |
| Kết thúc: "phần còn lại ở một danh sách" (s04-05) | Một danh sách hết thì xuất phần còn lại. | Vì sao phần còn lại không có ở danh sách đã hết, nên xuất theo cột < hoặc > là đúng: **không rút ra được (lec12-s04-05).** |
| 2t_S + (b₁ + b₂)t_T = 8,2 ms (s04-05) | (1) định vị hai lần, (2) truyền các khối của hai danh sách. | Đây là khối chứa danh sách hay khối bản ghi? (s04-03 ghi "khối 1, 3, 4" ngay dưới L₁.) Vì sao chỉ định vị 2 lần, vì sao b_k = 1? Con số 8,2 ứng với hai đoạn L₁, L₂ ở s04-00b, và 8,2 + 4,1 = 12,3. Cả ba điều này: **không rút ra được (lec12-s04-05).** |
| ¬φ = định danh còn tồn tại trừ L(φ) (s04-06) | Phủ định là phép hiệu với tập mọi định danh. | Đủ. |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| Ưu tiên 1: so sánh mili giây cùng quy ước | **Đã làm phần lớn, tốt** | Trang mới s04-00b có lưới 12 ô, hai thanh cùng tỉ lệ có màu định vị/truyền, và hai con số 16,4 so với 12,3 ms. Đây là thay đổi đáng giá nhất của vòng này: câu hỏi trung tâm đã được trả lời bằng thời gian. Còn thiếu: điều kiện thắng tổng quát, câu nối với s01-09, và việc gắn 8,2 ms ở s04-05 vào thanh "L₁, L₂". |
| Ưu tiên 2: hoàn chỉnh bước duy trì | **Đã làm, khá tốt** | Đã có khởi tạo, kết thúc, nhãn trường hợp "L₁[i] < L₂[j]", lý do "do (i), L₂ tăng", ví dụ lần so 4, và câu "đối xứng". Còn thiếu vế kết "∉ L₂", lý do của bước kết thúc, và lý do (i) vẫn đúng sau bước. |
| Ưu tiên 3: điền thân ba nhánh Python | **Đã làm** | Mã đủ, khớp mã giả, `DemSoSanh` đã bỏ. Khung lưu ý chỉ vào từng dòng mã chưa có. Mã chia hai cột, cột phải mở đầu bằng `else:` thụt sâu nên khó nhìn ra nó thuộc vòng `while` nào. |
| Ưu tiên 4: hàm chính CHỌN-HỘI, LỌC-SAU rút gọn | **Làm một phần** | Có trang s04-01b với hai khung mã giả. Hàm con chưa có tên (TRA-CHỈ-MỤC, XẾP, ĐỌC-KHỐI). "▷ xếp tăng" là một chú thích lơ lửng chứ không phải lời gọi. LỌC-SAU chưa có dòng chi phí. |
| Ưu tiên 5: định nghĩa b_k, lý do 2t_S | **Chưa làm** | Vẫn chỉ ghi "b_k: khối của L_k". |
| Ưu tiên 6: bài toán khớp với ∪, ∖ | **Làm một phần** | s04-03 giải nghĩa ∖ là "và không". s04-00 vẫn chỉ có "mọi điều kiện". ∪ chưa gắn với "hoặc". |
| Câu hỏi dẫn ở s04-00 | **Đã làm** | Câu hỏi được chuyển sang s04-00b: "đọc rồi lọc, hay giao trước?". |
| Trang ví dụ và vai trò | **Làm một phần** | Có hình. Còn thiếu tên giảng viên, mũi tên "chỉ mục lương trả 2 → 11 → 4", và dòng vai trò (bộ tối ưu chọn cách nào; máy tìm kiếm dùng TRỘN cho a AND b). Trang hiện một lần: câu hỏi và kết luận lộ cùng lúc. |
| s04-01: cột hệ quả, tên người, ví dụ bit Comp. Sci. | **Chưa làm** | Trang không đổi. Dòng "hội khớp ít" nay lặp lại s04-00b. |
| Trang ý tưởng "vạch quét" | **Chưa làm** | |
| s04-03: dải "chỉ ở L₂", lý do "nhiều nhất", trường hợp ít nhất, thời gian | **Chưa làm** | Vẫn chỉ có nhãn "chỉ ở L₂". "∪: {1,2,4,7,11}" chưa có hình đi kèm. |
| s04-05: lưới đường đi, bộ nhớ, hiện dần | **Chưa làm, có lùi** | Dòng "Trực quan. Mỗi lần so tiến con trỏ." và biên "min tới \|L₁\| + \|L₂\| − 1" **đã bị bỏ**. Mạch 4 nay không còn kết quả tổng quát nào về số phép so, trong khi s05-00, s05-03b và s06-02 đều dựa vào biên này. |
| Trang cải tiến và câu chuyển sang mạch 5 | **Chưa làm** | |
| s04-06: gợi ý cho câu phần tử trùng | **Chưa làm** | |

**Tóm lại:** vòng này làm được ba việc lớn: trang ví dụ có thanh thời gian (s04-00b), hàm chính CHỌN-HỘI và LỌC-SAU (s04-01b), và mã Python đủ ba nhánh (s04-04). Bất biến ở s04-05 nay gần đủ ba bước. Có một chỗ lùi: biên số phép so bị bỏ khỏi s04-05. Chưa làm: b_k, trang cải tiến, cột hệ quả ở s04-01, hình cho ý tưởng và hiện dần ở s04-00b và s04-05.

---

## Những chỗ cần sửa trước hết

1. **Đưa lại biên số phép so (s04-05), có hình.** Đây là phần đánh giá thời gian của thuật toán chính, và mạch 5 đang dùng nó.
   - Dòng: "mỗi phép so tiến ít nhất một con trỏ, phép so cuối có thể tiến cả hai ⇒ tối đa |L₁| + |L₂| − 1; tối thiểu min(|L₁|, |L₂|), khi danh sách ngắn trùng với phần đầu danh sách dài".
   - Hình lưới đường đi 4 × 4 điểm: trục ngang là các vị trí của L₁ = [1, 7, 11], trục dọc là của L₂ = [2, 4, 11]. Mỗi phép so là một bước: sang phải nếu i tiến, lên trên nếu j tiến, chéo nếu bằng nhau.
     - Đường của ví dụ ở s04-03: phải, lên, lên, phải, chéo, tổng 5 bước, đánh số ①–⑤ như s04-03.
     - Đường xấu nhất là bậc thang 3 + 3 − 1.
     - Đường tốt nhất toàn chéo: TRỘN([1, 7, 11], [1, 7, 11], ∩), 3 bước.
   - Ở s04-03, đổi "nhiều nhất" thành "nhiều nhất: mỗi phép so tiến một con trỏ, trừ phép cuối tiến cả hai".

2. **Điều kiện để giao trước thắng, và nối với s01-09 (s04-00b hoặc s04-05).**
   - Thêm chú thích ngoặc dưới hai thanh ở s04-00b: "giao trước: +1 lần đọc (L₂), −2 lần đọc (khối 1, 3) ⇒ nhanh hơn 4,1 ms".
   - Thêm dòng tổng quát ở s04-05: "giao trước thắng khi (số khối của L₁ không chứa phần giao) · (t_S + t_T) > t_S + b₂ t_T".
   - Thêm một hàng thanh thứ ba, ví dụ Finance và 80 000 ở s01-09, tính cả tiền đọc danh sách: lọc sau = L₁ + khối 1, 3 = 12,3 ms; giao trước = L₁ + L₂ + khối 3 = 12,3 ms, **hòa**. Kèm câu "s01-09 chưa tính đọc danh sách". Một hàng này vừa gỡ mâu thuẫn 4,1 với 12,3, vừa cho sinh viên thấy giới hạn của giao trước.

3. **Ghi rõ b_k và 2t_S, nối 8,2 với 12,3 (s04-05).**
   - "b_k: số khối chứa *danh sách định danh* L_k (không phải khối bản ghi). Ba định danh vừa một khối ⇒ b_k = 1. Mỗi danh sách nằm liền ⇒ một lần định vị."
   - Dòng tổng: "đọc hai danh sách 8,2 + đọc khối 4 là 4,1 = 12,3 ms, khớp hai đoạn L₁, L₂ và đoạn khối 4 ở s04-00b".
   - Đổi chú thích thành "đọc hai danh sách: 8,2 ms" để không lẫn với 8,2 ms của B+-Tree có đệm và của s01-09.

4. **Đặt tên hàm con trong CHỌN-HỘI và cho LỌC-SAU dòng chi phí (s04-01b).**
   - CHỌN-HỘI:
     - L₁ ← TRA-CHỈ-MỤC(φ₁);
     - L₂ ← XẾP(TRA-CHỈ-MỤC(φ₂)) ▷ chỉ mục lương trả theo lương;
     - R ← TRỘN(L₁, L₂, ∩) ▷ trang sau;
     - trả ĐỌC-KHỐI(R).
   - Dưới mỗi khung một dòng chi phí:
     - CHỌN-HỘI: 2t_S + (b₁ + b₂)t_T + (số khối của R)(t_S + t_T);
     - LỌC-SAU: t_S + b₁t_T + (số khối của L₁)(t_S + t_T); "chọn φ₁ có danh sách ngắn hơn".

5. **Trang cải tiến và câu chuyển mạch (trang mới trước s04-06).** Vòng rút gọn:
   - danh sách lệch kích thước: tìm nhị phân từng phần tử của danh sách ngắn trong danh sách dài, khoảng |ngắn| · log₂|dài| phép so;
   - nhiều hơn hai điều kiện: giao bắt đầu từ hai danh sách ngắn nhất;
   - câu chuyển: "takes: 5 000 + 5 000 định danh ⇒ tới 9 999 phép so. Nhanh hơn? → mạch 5". Câu này khớp với phụ đề s05-00.

6. **Bài toán khớp với ∪ và ∖ (s04-00).** Viết như s01-09: "điều kiện nối bằng và, hoặc, không". Nếu muốn giữ "và" làm bài toán chính thì thêm: "∪ cho hoặc, ∖ cho và không (s04-03, s04-06)".

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Phát biểu gọn: tập định danh → bản ghi thỏa, đọc ít khối nhất. | Lệch nhẹ: chỉ có "và", trong khi thuật toán làm cả ∪, ∖. |
| Ví dụ | s04-00b | Lưới 12 ô, hai thanh thời gian, câu hỏi, kết luận. | **Đạt** về vị trí. Không hiện dần (kết luận lộ cùng câu hỏi), không có tên người, "L₁, L₂" chưa được định nghĩa. |
| Ứng dụng thực tế | s04-00 (từ khóa), s04-00b (kết luận) | "hệ CSDL giao tập con trỏ rồi chỉ đọc phần giao". | Lệch một phần: chưa có vai trò "bộ tối ưu chọn giữa hai cách theo chi phí". Máy tìm kiếm chỉ là một từ khóa. Kết luận dùng "con trỏ" trong khi cả mạch dùng "định danh". |
| Tính chất (có chứng minh) | s04-01 | 5 dòng cụm từ, hiện một lần, không đổi. | **Lệch:** không có hệ quả, không có lập luận (ví dụ "phần giao ⊆ L₁ nên khối của nó là tập con của khối của L₁"). Ví dụ bit dùng Finance, lạc khỏi ví dụ Comp. Sci. |
| Ý tưởng | s04-01b (CHỌN-HỘI), s04-02 (TRỘN) | Mỗi thuật toán một câu phụ đề. | **Lệch:** không có hình ý tưởng cho TRỘN. Lý do "số nhỏ hơn không ở bên kia" chỉ có ở s04-05. |
| Mã giả đủ bước, hàm con có tên | s04-01b, s04-02 | CHỌN-HỘI gọi TRỘN. TRỘN đầy đủ, có bảng ✓. | Lệch một phần: TRA-CHỈ-MỤC, XẾP, ĐỌC-KHỐI không có tên; "▷ xếp tăng" không phải lời gọi. |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 | 6 lượt bấm, i/j, ①–⑤, dải ∩/∖, đọc khối 4. | **Đạt.** Còn thiếu dải "chỉ ở L₂" cho ∪ và lý do "nhiều nhất". |
| Cài đặt | s04-04 | Python đủ ba nhánh, chú thích chỉ số và phép so. | Gần đạt: thiếu lưu ý gắn vào dòng mã (`<` thay `≤`, `hieu` không đối xứng, đầu vào phải tăng nghiêm ngặt). Cột phải khó đọc. |
| Đánh giá | s04-05 | Khởi tạo, bất biến, duy trì có ví dụ, kết thúc, chi phí đọc danh sách. | **Lệch:** mất biên tốt nhất/xấu nhất của số phép so. Không có trung bình, bộ nhớ, tổng chi phí. b_k mơ hồ. Không hiện dần. Trang ghi "Tính đúng" nhưng chứa cả chi phí. |
| Cải tiến | — | Không có. | **Lệch:** không có danh sách lệch kích thước, nhiều danh sách, câu nối sang mạch 5. |
| Bài tập cuối mạch | s04-06 | Hai câu, có gợi ý cho phủ định. | Gần đạt: câu phần tử trùng chưa có gợi ý. |
| Thuật toán phụ (LỌC-SAU), vòng rút gọn | s04-01b | Có ý tưởng (ngầm), có mã giả. | Lệch: thiếu độ phức tạp tổng quát. |

---

## Góp ý theo trang

### lec12-s04-00
- Sửa "thỏa mọi điều kiện" như mục cần sửa 6. Thêm "hệ CSDL" vào từ khóa "bộ tối ưu truy vấn".

### lec12-s04-00b
- **Hiện dần 4 lượt:**
  1. lưới và hai hàng đánh dấu;
  2. thanh lọc sau;
  3. thanh giao trước;
  4. ngoặc "+1 đọc L₂, −2 đọc khối 1, 3" và kết luận.
- Ghi tên dưới ô như s01-09: 1 Srinivasan, 2 Wu, 4 Einstein, 7 Katz, 11 Brandt. Thêm mũi tên nhỏ bên phải hàng lương: "chỉ mục trả 2 → 11 → 4 (theo lương)". Có mũi tên này thì dòng đầu của s04-01 kiểm được.
- Trên thanh, đổi nhãn "L₁", "L₂" thành "danh sách Comp. Sci.", "danh sách lương", hoặc thêm chú giải "L₁, L₂: danh sách định danh, mỗi danh sách 1 khối".
- Thêm hàng Finance hòa 12,3 = 12,3 (mục cần sửa 2), dưới vạch đứt, ghi "s01-09 chưa tính đọc danh sách".
- Kết luận: "tập con trỏ" → "tập định danh". Thêm vế "…khi phần giao bỏ được nhiều khối hơn số khối của L₂".

### lec12-s04-01
- Thêm cột "Hệ quả, dùng ở", hiện từng dòng:
  - xếp → XẾP trong CHỌN-HỘI (s04-01b);
  - hội khớp ít → giao trước thắng khi … (s04-00b, s04-05). Thay câu lặp hiện có bằng lập luận "phần giao ⊆ L₁ ⇒ chỉ bớt khối, không thêm";
  - định danh liên tiếp → hàng bit (mạch 5);
  - số giá trị → bitmap hay danh sách đảo (mạch 5);
  - phủ định → hiệu với tập định danh còn tồn tại (s04-06).
- Đổi ví dụ bit sang Comp. Sci.: {1, 7, 11} = 100000100010.

### lec12-s04-01b
- Hàm con có tên và dòng chi phí (mục cần sửa 4).
- Thêm một dòng chạy tay ngắn ngay dưới hai khung, dùng số của s04-00b:
  - CHỌN-HỘI: L₁ = [1, 7, 11], L₂ = XẾP([2, 11, 4]) = [2, 4, 11], R = {11}, đọc khối 4;
  - LỌC-SAU: đọc khối 1, 3, 4, giữ 11.

### Trang mới trước s04-02: "Ý tưởng: vạch quét trên trục định danh"
- Trục 1..12. Chấm L₁ vẽ trên trục, chấm L₂ vẽ dưới trục.
- Vạch đứt đặt tại số nhỏ hơn trong hai số đang trỏ, trượt sang phải theo từng lượt bấm. Phần trái vạch tô xám, nhãn "đã vượt qua", dùng cùng tên với s04-03 và s04-05.
- Ở bước ④ hiện khung "trái vạch: 2, 4 < 7; phải: 11 > 7 ⇒ 7 ∉ L₂". Hình này cho dòng duy trì ở s04-05 một hình đi kèm trước khi gặp công thức.

### lec12-s04-03
- Thêm dải thứ ba "chỉ ở L₂: 2, 4", ghi "∪ = ba dải gộp: {1, 2, 4, 7, 11}".
- Sửa "nhiều nhất" (mục cần sửa 1). Thêm lượt bấm cho trường hợp ít nhất.
- Bên cạnh "đọc: khối 4" và "lọc sau: khối 1, 3, 4", ghi thời gian: "12,3 ms" và "16,4 ms (s04-00b)".

### lec12-s04-04
- Gộp lại một cột với cỡ chữ nhỏ hơn, hoặc ở đầu cột phải ghi `# (tiếp, trong while)`.
- Khung lưu ý bên phải, mỗi ý có đường chỉ vào đúng dòng mã:
  - `<` thay `≤` vì chỉ số từ 0;
  - một phép so ba ngả mỗi vòng, nên đếm khớp số 5;
  - `hieu` không đối xứng, thứ tự đối số quan trọng;
  - không kiểm đầu vào tăng nghiêm ngặt (nối với s04-06).

### lec12-s04-05
- Hiện dần theo thứ tự: bất biến → duy trì (có ví dụ) → kết thúc → số phép so (lưới đường đi) → chi phí đọc.
- Duy trì: thêm "⇒ L₁[i] ∉ L₂ ⇒ xuất theo cột <", và "sau khi i tiến, L₁[i] cũ < L₂[j] và < L₁[i] mới ⇒ (i) giữ".
- Kết thúc: "L₁ hết ⇒ L₂[j..] > mọi số của L₁ ⇒ không thuộc L₁ ⇒ xuất theo cột >".
- Đổi tên "đã xét" thành "đã vượt qua", trùng với nhãn ở s04-03.
- Bộ nhớ: "mỗi danh sách chỉ cần một khối đệm khi đọc tuần tự ⇒ trộn được danh sách lớn hơn bộ nhớ". Câu này đúng với chủ đề "ngoài bộ nhớ" của bài.
- Đổi tiêu đề thành "Tính đúng và chi phí: trộn hai danh sách".

### Trang mới: cải tiến (mục cần sửa 5)

### lec12-s04-06
- Gợi ý cho câu đầu: "chạy tay: số 2 xuất mấy lần? Sau phép so 2 với 2, bất biến (i) 'đã vượt qua < min' còn đúng không?"

---

## Đề xuất thứ tự trang

1. s04-00: bài toán (và, hoặc, không).
2. s04-00b: ví dụ hiện dần, có hàng Finance hòa.
3. s04-01: tính chất kèm hệ quả.
4. s04-01b: CHỌN-HỘI và LỌC-SAU, hàm con có tên, chi phí, chạy tay một dòng.
5. **Mới:** ý tưởng vạch quét.
6. s04-02: TRỘN.
7. s04-03: chạy tay, ba dải, nhiều nhất/ít nhất, thời gian.
8. s04-04: cài đặt có khung lưu ý.
9. s04-05: tính đúng đủ ba bước, lưới đường đi và biên số phép so, chi phí đủ, bộ nhớ.
10. **Mới:** cải tiến và câu chuyển sang mạch 5.
11. s04-06: bài tập có gợi ý.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

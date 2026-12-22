# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 12 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-11, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong7.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-11, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (Bài 12)

Tôi đã đọc lần lượt 12 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và các trang liên quan trong `cac-mach-khac.md` (s02-00 tới s02-06, s02-17b, s04-00, s04-00b, s06-01, s06-01b, s06-05).

**Tóm tắt:** vòng này chỉ sửa một chỗ, nhưng là chỗ quan trọng nhất của lần trước: **lec12-s01-09**.
- Trang này giờ tính đủ chi phí: lọc sau 12,3 ms, giao trước 12,3 ms, quét 4,4 ms ✓.
- Kết quả nay khớp với lec12-s06-01b, nên mâu thuẫn nội dung với mạch 6 đã hết.
- Hình có thêm tên giảng viên dưới từng ô.

Các trang khác gần như giữ nguyên. Ở lec12-s01-04b, `mach.md` chỉ còn 2 lượt bấm. Vì vậy các chỗ "không rút ra được từ trang chiếu" ở lec12-s01-04b và lec12-s01-07 vẫn còn. Sửa s01-09 cũng làm lộ ra một vấn đề mới ở lec12-s01-10 (mục D).

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và được đọc theo khối. Mỗi lần nhảy tới chỗ mới (định vị) mất 4 ms, còn truyền một khối chỉ mất 0,1 ms. Vì vậy số lần nhảy quyết định thời gian.

Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, tức mỗi truy vấn có 10 ms. Trên bảng `takes` 400 khối, quét mất 44 ms và tìm nhị phân mất 36,9 ms, đều quá chậm. Cần một cấu trúc (chỉ mục) chỉ ra vài khối cần đọc, cho một khóa, một khoảng hay nhiều điều kiện.

Phần này đi qua các bước:
1. mô hình chi phí (s01-02, s01-06);
2. ví dụ 4 khối, nơi quét thắng nhị phân (s01-07, s01-08);
3. bảng 400 khối, nơi cả hai đều trượt mốc 10 ms và chỉ B+-Tree có bộ đệm đạt (s01-04b);
4. bài toán nhiều điều kiện, nơi quét lại thắng trên bảng nhỏ (s01-09);
5. ứng dụng (s01-10), bài tập (s01-11), câu hỏi trung tâm (s01-05).

**Kể lại được.** Tuy vậy:
- Đích 10 ms tới trang thứ 8 (lec12-s01-04b) mới xuất hiện.
- Hai ví dụ nhỏ (s01-08, s01-09) đều kết luận "quét thắng". Trang không có câu nào nói thẳng *"bảng nhỏ thì quét thắng; bảng lớn mới cần chỉ mục"*. Sinh viên phải tự ghép s01-08 với s01-04b mới thấy điều đó.

### 2. Từng phương pháp

**Quét tuyến tính (lec12-s01-06, s01-07, s01-08, s01-04b)**
- Ý tưởng: định vị một lần ở khối đầu, rồi đọc liền mọi khối.
- Từng bước: nhảy tới khối 1, rồi đọc liền tới khối cuối. Hình "liền" ở s01-06 cho thấy một đoạn định vị dài, theo sau là các lát truyền mỏng.
- Vì sao giải được: chỉ tốn một lần định vị.
- Khác nhị phân: không phải chờ so xong mới biết đọc khối nào tiếp.
- Quét có dừng khi gặp khóa không, và trung bình tốn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s01-04b)**. Trang chỉ ghi "xấu nhất".

**Tìm nhị phân trên khối (lec12-s01-07, s01-08)**
- Ý tưởng: đọc khối giữa, so mã cần tìm, bỏ nửa không thể chứa mã.
- Từng bước, đọc được trên hình:
  - ① đoạn [1, 4], đọc khối 2, thấy 76766 > 33456;
  - ② đoạn [3, 4], đọc khối 3, thấy 76766 > 76543;
  - ③ đoạn [4, 4], đọc khối 4, có 76766.
- Vì sao giải được: số khối đọc chỉ tăng theo log.
- Khác quét: đọc ít khối hơn nhưng mỗi khối là một lần định vị riêng (thanh 12,3 ms ở s01-08).
- **Không rút ra được từ trang chiếu (lec12-s01-07)**, vẫn như lần trước:
  - 33456 và 76543 là *khóa lớn nhất* của khối giữa;
  - khi nào thì đi sang trái;
  - "giữa" của [1, 4] là 2 (làm tròn xuống).

  Sinh viên kể được ba bước, chưa kể được *quy tắc*.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được:
  - cây đi qua 5 lần đọc rời, theo hàng nhãn "1: gốc, 2: mức 2, 3: mức 3, 4: lá, 5: bản ghi";
  - khi ba mức trên đã nằm trong bộ đệm ("đệm ô 1–3: 0 ms"), chỉ còn 2 lần, 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao bảng 400 khối cho đúng 4 mức;
  - vì sao mỗi mức chỉ tốn một khối;
  - vì sao ba mức trên vừa bộ đệm;
  - vì sao cây (5 lần) ít hơn nhị phân (9 lần).

  Trang cũng không trỏ sang mạch 2.

**Lọc sau và giao trước (lec12-s01-09), nay kể lại được phần lớn**
- Lọc sau:
  - đọc tập định danh của "khoa = Finance" (L₁ = {2, 9});
  - đọc khối 1 và khối 3 chứa hai bản ghi đó;
  - kiểm lương;
  - tổng 3 lần đọc, 12,3 ms.
- Giao trước:
  - đọc L₁ và L₂ = {9, 12};
  - giao được {9};
  - chỉ đọc khối 3;
  - cũng 3 lần đọc, 12,3 ms.
- Quét: 4 khối liền, 4,4 ms, thắng.
- Còn thiếu, **không rút ra được từ trang chiếu (lec12-s01-09):**
  - "L₁", "L₂" chưa được định nghĩa trên trang. Dòng Đầu vào chỉ nói "tập định danh".
  - Vì sao đọc một tập định danh tốn đúng một lần đọc rời.
  - Giao trước bớt được 1 khối nhưng phải đọc thêm L₂, nên hòa với lọc sau. Vậy giao trước có lợi khi nào? Trang không cho sinh viên lý do để quan tâm tới giao trước.
  - "Hoặc" và "không" có trong Đầu vào nhưng không được chạy.
  - "Định danh" 1–12 khác cột `ID` (10101…) thế nào. Sinh viên vừa thấy `ID = 76766` ở s01-07 rất dễ nhầm "định danh (identifier)" với `ID`.

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10):** chỉ biết cấu trúc nào dùng cho truy vấn nào. Với trang ứng dụng ở phần mở đầu thì chấp nhận được, trừ vấn đề nêu ở mục D.

### 3. Từng công thức chính

**lec12-s01-02**
- **n_r / f_r = b_r**: 10 000 bản ghi chia 25 bản ghi mỗi khối ra 400 khối. Kể lại được. Mỗi dòng `takes` là gì (một lượt đăng ký lớp) thì chưa có lời.
- **⌊log₂ s⌋ + 1**: số lần so tối đa khi mỗi lần bỏ một nửa, 8 → 4 → 2 → 1. Kể lại được.

**lec12-s01-06: b·t_T + S·t_S**
- Phần cam là số khối truyền nhân 0,1 ms. Phần lam là số lần định vị nhân 4 ms. Màu công thức trùng màu hai làn. Kể lại được.
- Vế trái "thời gian đọc" vẫn chưa có.
- Cụm "một lần đọc rời = 4,1 ms" dùng suốt s01-04b và s01-09 nhưng chưa được đặt tên ở đây.

**lec12-s01-08: 3 = ⌊log₂ 4⌋ + 1; 0,4 + 4 = 4,4 < 12,3 = 0,3 + 12**
- Kể lại được: quét truyền 4 khối, định vị 1 lần; nhị phân truyền 3 khối, định vị 3 lần.

**lec12-s01-04b**
- **1 000/100 = 10 ms**: ngân sách cho mỗi truy vấn. Kể lại được.
- Nhãn "≤ 2 lần đọc rời" ở vạch 10 ms: sinh viên phải tự chia 10 cho 4,1.
- **k·(0,1 + 4), với k = 9, 5, 2:**
  - 9 = ⌊log₂ 400⌋ + 1: kể lại được;
  - 2 = 5 − 3: kể lại được;
  - "4" trong "4 + 1": đoán được là 4 mức nhờ hàng nhãn trên hình, nhưng vì sao là 4 thì **không rút ra được từ trang chiếu (lec12-s01-04b)**.

**lec12-s01-09: {2, 9} ∩ {9, 12} = {9}; 12,3 / 12,3 / 4,4 ms**
- Phép giao: kể lại được.
- 12,3 = 3 × 4,1: kể lại được nếu sinh viên coi L₁, L₂ mỗi tập là một lần đọc rời. Vì sao như vậy thì **không rút ra được từ trang chiếu (lec12-s01-09)**.
- "Phép so" trong dòng "Mô hình: khối đọc, phép so" không được đếm ở đâu cả: **không rút ra được từ trang chiếu (lec12-s01-09)**.

**lec12-s01-11: 400(0,1 + 4) = 1 640 ms**
- Kể lại được: mỗi khối một lần đọc rời.

**Sửa trước hết, theo các chỗ "không rút ra được":**
1. lec12-s01-04b: vì sao có 4 mức, mỗi mức một khối, ba mức trên vừa bộ đệm.
2. lec12-s01-07: quy tắc so với khóa lớn nhất và khóa nhỏ nhất của khối giữa.
3. lec12-s01-09:
   - định nghĩa L₁, L₂ và "định danh";
   - đọc một tập định danh = 1 lần đọc rời;
   - giao trước đổi "−1 khối" lấy "+1 đọc L₂".

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

**lec12-s01-09 (ưu tiên 1 lần trước)**
- Tính đủ chi phí, không để quét thua: **Đã làm, đúng.**
  - Ba nhãn "lọc sau: 12,3 ms (L₁ + khối 1, 3)", "giao trước: 12,3 ms (L₁, L₂ + khối 3)", "quét: 4,4 ms ✓ (4 khối liền)".
  - Đã bỏ chữ xám "chưa kể đọc danh sách".
  - Kết quả nay khớp lec12-s06-01b.
- Ba thanh thời gian cùng tỉ lệ như lec12-s04-00b, kèm ngoặc "−1 khối / +1 đọc L₂": **Chưa làm.** Trang dùng nhãn chữ nhỏ thay cho thanh. Sinh viên thấy hai con số 12,3 bằng nhau nhưng không thấy *vì sao* bằng nhau.
- Hiện dần: **Có thể đã làm.** `mach.md` ghi "ba nhãn hiện lần lượt" và hình có nhiều lớp, nhưng không có dấu ⟨bấm⟩, nên tôi không kiểm được thứ tự.
- Sửa ngoặc "Finance" → "khoa = Finance", `salary`=80 000 → "lương = 80 000": **Chưa làm.** Nhãn hàng trong hình đã là "khoa = Finance", "lương = 80 000", còn ngoặc của công thức vẫn là "Finance" và `salary`, hai chỗ không trùng nhau.
- Bỏ hoặc giải thích "phép so" trong dòng Mô hình: **Chưa làm.**
- Kết luận "Bảng nhỏ: quét thắng; giao trước thắng khi nào? → mạch 4": **Chưa làm.**
- Tên giảng viên dưới ô: **Mới thêm.** Phần này tốt, giúp nối với bảng giảng viên ở các mạch sau.

**lec12-s01-04b**
- Ngoặc "4 mức cây + 1 bản ghi", dòng giải thích 4 mức và trỏ mạch 2: **Chưa làm.** Ngoặc vẫn là "4+1".
- Hình cây nhỏ, tên phương pháp ở từng phương trình, câu nối 4 khối → 400 khối: **Chưa làm.**
- Hiện dần: theo `mach.md` nay chỉ còn 2 lượt bấm (quét + nhị phân; rồi hai dòng B+-Tree). Cách ghép này có lý, nhưng gộp "đệm rỗng" với "đệm 3 mức" vào một lượt làm mất khoảnh khắc "bộ đệm cắt 3 ô".

**Các trang còn lại: chưa làm**
- lec12-s01-07: quy tắc so, làm mờ khối bị bỏ, phóng to hình.
- lec12-s01-06: vế trái "Thời gian đọc ="; tên "1 lần đọc rời = 4,1 ms".
- lec12-s01-01: đích 10 ms.
- lec12-s01-02: t_S = 40·t_T; mô tả `takes`; dòng "Hàm băm (mạch 3)".
- lec12-s01-03 và s01-04: "danh sách đảo" vẫn lệch với "chỉ mục đảo".
- lec12-s01-10: chưa có cột "Học ở mạch"; truy vấn chưa cụ thể hơn.
- lec12-s01-11:
  - "Câu hỏi" vẫn là một câu khẳng định, vẫn chưa có gợi ý và câu tự kiểm.
  - Công thức nay không còn chạm mép phải: ổn.
- lec12-s01-05: vẫn đứng sau trang bài tập; "vài khối" chưa được lượng hóa.

**Tóm lại:** lỗi nặng nhất (s01-09 mâu thuẫn với mạch 6) đã được gỡ đúng. Nhưng gỡ bằng con số chứ chưa bằng hình, và các đề xuất về trực giác thuật toán (s01-04b, s01-07) chưa được động tới.

---

## Vấn đề còn lại và vấn đề mới

### A. lec12-s01-09: đã đúng số, cần cho thấy vì sao đúng

Hiện tại sinh viên đọc được ba con số, nhưng chưa có ba điều sau:
- Giao trước "đổi" cái gì lấy cái gì. Đây chính là ý tưởng của bài toán 2.
- Mỗi chữ L₁, L₂ là một lần đọc 4,1 ms.
- Kết luận nên rút ra là gì.

**Đề xuất:**

1. **Định nghĩa ngay ở dòng Đầu vào:**
   - "định danh = số thứ tự bản ghi trong tệp (ô 1–12), *không phải* cột `ID`";
   - "Lᵢ: tập định danh của điều kiện i; đọc Lᵢ từ chỉ mục = 1 lần đọc rời".
2. **Đầu ra thêm mục tiêu:** "…đọc ít khối nhất" (đúng như lec12-s04-00).
3. **Thay dòng Mô hình** bằng: "Chi phí = số lần đọc rời × 4,1 ms; giao trong bộ nhớ ≈ 0 ms".
4. **Thay ba nhãn chữ bằng ba thanh cùng tỉ lệ** (trục 0–13 ms), mỗi ô 4,1 ms gồm phần lam định vị và lát cam truyền, giống lec12-s04-00b:
   - **Bấm 1:** tô hàng "khoa = Finance". Thanh "lọc sau" có ba ô: L₁, khối 1, khối 3, tổng 12,3 ms. Từ ô 2 và ô 9 có mũi tên mảnh lên khối 1 và khối 3.
   - **Bấm 2:** tô hàng "lương = 80 000", ô 9 viền đậm. Thanh "giao trước" có ba ô: L₁, L₂, khối 3, tổng 12,3 ms. Ngoặc dưới L₂ ghi "+1 đọc L₂". Ngoặc dưới chỗ khối 1 bị bỏ ghi "−1 khối".
   - **Bấm 3:** thanh "quét": một đoạn định vị 4 ms và 4 lát truyền, tổng 4,4 ms, viền đậm ✓.
   - **Bấm 4, câu chốt:** *"Bảng 4 khối: quét thắng. Giao trước lời khi phần giao nhỏ hơn hẳn các tập (mạch 4: 12,3 < 16,4 ms)."*
5. **Thống nhất nhãn ngoặc** dưới công thức: "khoa = Finance", "lương = 80 000", trùng nhãn hàng của hình.
6. **Nối với s01-07:** ghi số nhỏ `ID` dưới tên ở ô 10 (Crick, 76766), để sinh viên thấy đây vẫn là bảng giảng viên vừa tìm ở s01-07.

### B. lec12-s01-04b: con số 4 và câu nối từ 4 khối sang 400 khối (chưa làm, giữ nguyên ưu tiên)

1. **Ngoặc dưới "5":** đổi "4+1" thành "4 mức + 1 bản ghi". Thêm một dòng nhỏ: "mỗi nút = 1 khối, ≥ 10 nhánh: ⌈log₁₀ 10 000⌉ = 4 mức; 3 mức trên ≤ 111 nút, vừa bộ đệm (chứng minh: mạch 2)". Số liệu này khớp lec12-s02-15/16.
2. **Hình cây nhỏ** đặt cạnh làn B+-Tree:
   - 4 mức, mỗi mức vài ô vuông (mỗi ô là một khối);
   - một đường đậm đi từ gốc xuống lá, mỗi mức qua đúng một ô, ghi số 1–4 trùng số ô trên làn, rồi mũi tên tới ô "5: bản ghi";
   - ba mức trên nằm trong khung nét đứt nền tím, ghi "bộ đệm", giống hình ở lec12-s02-17b.
3. **Căn hàng nhãn "1: gốc … 5: bản ghi"** thẳng dưới từng ô 1–5. Hiện các nhãn trải tới x ≈ 1 390, còn các ô chỉ nằm trong khoảng 765–1 030, nên sinh viên phải dò theo số.
4. **Ghi tên phương pháp** trước mỗi phương trình bên trái, cùng màu với làn: "quét:", "nhị phân:", "cây, đệm rỗng:", "cây, đệm 3 mức:".
5. **Tách lượt bấm 2 thành hai lượt:** đệm rỗng (20,5 ✗), rồi đệm 3 mức (8,2 ✓). Khi đó tác dụng của bộ đệm thành một khoảnh khắc riêng.
6. **Câu nối ở lượt bấm 1:** *"4 khối: quét thắng (4,4 < 12,3). 400 khối: nhị phân thắng (36,9 < 44), nhưng cả hai > 10 ms."*
7. **Sửa bố cục:** nhãn ngoặc "⌊log₂ 400⌋+1" đang lòi ra trái lề nội dung (bắt đầu ở x ≈ 35, trong khi lề là x ≈ 66).

### C. lec12-s01-07: biến bước chạy thành quy tắc (chưa làm)

1. Dưới mỗi nhãn ghi lý do:
   - ① "76766 > 33456 = khóa lớn nhất khối 2 → bỏ khối 1, 2";
   - ② "76766 > 76543 → bỏ khối 3";
   - ③ "76766 ≤ 98345 → khối 4 chứa".
2. Ba bước hiện ở ba lượt bấm; khối bị bỏ chuyển xám.
3. Cạnh mũi tên quét ghi "1 định vị, đọc liền 4 khối".
4. Hình chiếm chưa tới nửa trang, chữ trong hình chỉ cỡ một nửa chữ thân trang. Nên đặt câu hỏi lên trên, hình xuống dưới chiếm hết bề ngang, và dùng khoảng trắng phía trên tiêu đề.

### D. lec12-s01-10: hai truy vấn mẫu thua quét ngay trên bảng của chúng (vấn đề mới lộ ra)

Bảng ứng dụng gán:
- "tên: El Said tới Kim" cho B+-Tree;
- "Finance, lương 80 000" cho trộn định danh.

Nhưng cả hai truy vấn đều chạy trên bảng giảng viên 4 khối:
- s01-09, ngay trang trước, vừa cho thấy "Finance, lương 80 000" thua quét (12,3 so với 4,4 ms);
- lec12-s06-01b chọn **quét** cho cả hai truy vấn.

Sinh viên đọc liền s01-09 rồi s01-10 sẽ hỏi: *vậy dùng trộn định danh để làm gì?*

**Đề xuất (chọn một):**
- Đổi cột Truy vấn sang quy mô `takes` 400 khối, nơi chỉ mục thắng thật. Ví dụ: "takes: một lượt đăng ký theo khóa chính (8,2 ms)"; "takes: các lượt năm 2017–2019"; "takes: lớp CS-101 **và** grade = A".
- Hoặc giữ truy vấn, thêm cột "Thắng quét khi" với các ý: "bảng lớn, ≤ 6 bản ghi khớp (mạch 2)", "phần giao nhỏ (mạch 4)", "ít giá trị (mạch 5)".

Đồng thời:
- thêm cột "Học ở" (mạch 2, 3, 4, 5);
- cụ thể hóa hai dòng cuối, ví dụ "đếm giảng viên Comp. Sci. hoặc Physics" và "tài liệu có ≥ 2 trong 3 từ data, clean, base".

### E. Thứ tự cuối mạch và lec12-s01-05 (chưa làm)

1. Đưa s01-05 lên ngay sau s01-10, để bài tập s01-11 đứng cuối mạch, đúng NT-DSFA-14.
2. Lượng hóa s01-05: đổi "vài khối" thành "≤ 2 lần đọc rời (10 ms)". Đổi khung chữ thành bảng ba hàng (một khóa / khoảng / nhiều điều kiện) × ba cột (hiện có / đích ≤ 10 ms / học ở mạch), mỗi hàng hiện ở một lượt bấm. Bảng này cũng báo trước lec12-s06-01b, nơi mạch 6 trả lời đúng câu hỏi này.

### F. lec12-s01-11

1. Đổi câu "Câu hỏi" thành câu dẫn: *"Lưu tệp trên các khối liền: đọc tuần tự chỉ 1 định vị (44 ms thay vì 1 640 ms)."*
2. Thêm gợi ý cho ý (b), vốn không có trong bài: "tệp lớn dần, tệp bị xóa để lại lỗ; hệ điều hành cấp theo đoạn nhiều khối liền".
3. Thêm một câu tự kiểm luyện đúng hai phép so của mạch:
   - (i) b_r nhỏ nhất để nhị phân (xấu nhất) nhanh hơn quét (xấu nhất). Đáp số: 330, vì 9·4,1 = 36,9 < 4 + 33 = 37.
   - (ii) "Finance **hoặc** lương = 80 000" đọc những khối nào. Đáp số: định danh {2, 9, 12}, tức khối 1, 3, 4. Tính cả L₁, L₂ là 5 lần đọc rời, 20,5 ms, trong khi quét chỉ 4,4 ms.

### G. Các trang nhỏ

- **lec12-s01-01:** "…thay vì quét cả bảng trong 44 ms; hệ đăng ký cần ≤ 10 ms."
- **lec12-s01-02:**
  - "t_S = 40·t_T; **một lần đọc rời = 4 + 0,1 = 4,1 ms**";
  - "mỗi dòng `takes`: một sinh viên đăng ký một lớp";
  - "Hàm băm (mạch 3)".
- **lec12-s01-06:**
  - vế trái "Thời gian đọc =";
  - Đầu ra thêm "…với thời gian đọc nhỏ nhất";
  - dưới làn "rời" ghi "mỗi ô = 1 lần đọc rời = 4,1 ms".
- **lec12-s01-03:** đổi "danh sách đảo" thành "chỉ mục đảo", cho khớp lec12-s01-04 và lec12-s01-10.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu với hai bài toán. Quét và nhị phân là thuật toán phụ, dùng làm mốc so sánh. Mã giả của chúng nằm ở lec12-s02-02. Các chỗ lệch:

1. **Móc trước bài toán (s01-01 → s01-04):** có "44 ms", nhưng đích 10 ms tới trang thứ 8 (s01-04b) mới có.
2. **Bài toán 1 → ví dụ → ứng dụng (s01-06 → s01-07, s01-08 → s01-04b):** đúng thứ tự. Tuy vậy:
   - s01-04b dùng B+-Tree, "4 mức", bộ đệm trước khi có ý tưởng, và không trỏ mạch 2;
   - thiếu câu nối từ 4 khối sang 400 khối.
3. **Tính chất của bài toán:** "định vị đắt gấp 40 lần truyền" *thấy* được qua hình s01-06 nhưng chưa được phát biểu. Câu này nằm ở lec12-s02-01; nên có một dòng ở s01-02 hoặc s01-06.
4. **Vòng rút gọn của quét và nhị phân** (ý tưởng → mã giả → độ phức tạp):
   - ý tưởng có (s01-02 "so giữa, bỏ nửa");
   - chạy tay (s01-07) đi trước mã giả một mạch, mà không có dòng trỏ "mã giả: lec12-s02-02";
   - quy tắc so với khoảng khóa chưa phát biểu;
   - độ phức tạp chỉ có xấu nhất. Chưa có tốt nhất (1 lần đọc rời, 4,1 ms) và trung bình (quét dừng sớm ≈ 24 ms).
5. **Bài toán 2 (s01-09):**
   - bài toán và ví dụ dồn vào một trang, không có cặp câu hỏi / lời giải như s01-07 / s01-08;
   - Đầu ra không có mục tiêu "đọc ít khối nhất";
   - "hoặc", "không" không có ví dụ;
   - ứng dụng gộp vào bảng chung ở s01-10, và hai truy vấn mẫu ở đó lại thua quét (mục D).
6. **Hiện dần:**
   - s01-04b có 2 lượt bấm;
   - s01-09 có thể hiện dần các nhãn chi phí (không kiểm được);
   - s01-06 và s01-07 chưa có lượt bấm nào ghi trong `mach.md`.
7. **Bài tập cuối mạch:** có (s01-11), nhưng đứng trước s01-05 và chưa luyện hai phép so chính của mạch.

---

## Ưu tiên sửa

1. **lec12-s01-04b:**
   - ngoặc "4 mức + 1 bản ghi", dòng giải thích và trỏ mạch 2, hình cây nhỏ;
   - tên phương pháp ở từng phương trình;
   - câu nối 4 → 400 khối;
   - tách lượt bấm đệm rỗng / đệm 3 mức.
2. **lec12-s01-07:** quy tắc "so với khóa lớn nhất / nhỏ nhất của khối giữa", làm mờ khối bị bỏ, hiện dần ①②③, phóng to hình.
3. **lec12-s01-09:**
   - định nghĩa định danh, L₁, L₂;
   - ba thanh cùng tỉ lệ có ngoặc "−1 khối / +1 đọc L₂";
   - câu chốt;
   - thống nhất nhãn "khoa =", "lương =".
4. **lec12-s01-10:** đổi truy vấn sang quy mô `takes`, hoặc thêm cột "Thắng quét khi"; thêm cột "Học ở".
5. **Cuối mạch:** đưa s01-05 lên trước s01-11 và lượng hóa nó; thêm gợi ý và câu tự kiểm vào s01-11.
6. **lec12-s01-01, s01-02, s01-06:** đích 10 ms; "một lần đọc rời = 4,1 ms"; vế trái "Thời gian đọc ="; mục tiêu ở Đầu ra.

---

## Chấm điểm

- **Liên kết ví dụ–toán tăng (8 → 8,5):** lec12-s01-09 nay tính đủ chi phí và khớp mạch 6. Chưa lên 9 vì ý 3 chưa làm được đầy đủ: con số 4 ở s01-04b và chi phí đọc Lᵢ ở s01-09 vẫn chưa rút ra được từ trang.
- **Ý đồ của mạch và Hiểu trực quan thuật toán giữ nguyên:** vẫn còn chỗ "không rút ra được từ trang chiếu" ở lec12-s01-04b, s01-07 và s01-09.
- **Mạch dẫn dắt giữ nguyên:** sửa s01-09 thì tốt, nhưng s01-10 nay lệch với chính s01-09, và thứ tự s01-11 / s01-05 chưa đổi.
- **Các tiêu chí còn lại không đổi:** các trang tương ứng không có thay đổi đáng kể.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

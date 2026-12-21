# Nhận xét của Claude CLI (thay Codex): mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 8 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-05b, lec12-s02-06, lec12-s02-06b, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-21-gd2-vong3.md`.
- Điểm: Ý đồ của mạch 9,0; Hiểu trực quan thuật toán 9,0; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mô hình chi phí I/O và phép chọn" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-05b, lec12-s02-06, lec12-s02-06b, lec12-s02-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-04). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 2 "Mô hình chi phí I/O và phép chọn" (Bài 12)

Tôi đã đọc lần lượt 8 ảnh trong `trang/`, dùng `mach.md` để đọc đúng công thức, dùng `cac-mach-khac.md` để biết sinh viên đã học gì ở mạch 1, và đối chiếu với `nhan-xet-truoc.md`. `mach.md` không có dấu ⟨bấm k⟩, nên tôi chỉ xét trạng thái cuối của từng trang.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở mạch 1, em biết bảng `takes` có 400 khối và mỗi truy vấn chỉ được 10 ms. Quét cả bảng mất 44 ms, còn đọc 2 khối rời mất 8,2 ms. Mạch này hỏi: muốn tìm một mã thì quét hay tìm nhị phân nhanh hơn? Câu trả lời trái trực giác. Tìm nhị phân đọc ít khối hơn mà vẫn có thể chậm hơn, vì mỗi khối đọc riêng phải trả thêm một lần định vị, và một lần định vị đắt bằng 40 lần truyền.

Mạch đi theo trình tự:
1. Dựng công thức chi phí "truyền + định vị".
2. Chạy hai cách trên bảng giảng viên 4 khối: quét thắng.
3. Viết thuật toán tìm nhị phân trên khối và tính chi phí xấu nhất.
4. Tìm ngưỡng: từ 330 khối, tìm nhị phân mới thắng.
5. Kết luận: ở 400 khối cả hai cách vẫn vượt 10 ms, còn tìm nhị phân có thể tìm sai. Vì vậy cần biết trước khối chứa mã, và đó là việc của chỉ mục.

Phần này em kể lại được đầy đủ từ mặt trang.

### 1.2. Các phương pháp và thuật toán

**A. Đọc liền và đọc riêng từng khối (lec12-s02-03)**
- **Ý tưởng.** Một lần định vị bằng 40 lần truyền, nên đọc một dải khối liền và chỉ trả một lần định vị là rẻ nhất.
- **Cách làm.**
  - Đọc liền: một mũi tên định vị, rồi truyền liên tiếp các khối.
  - Đọc riêng: mỗi khối một "lần nhảy", tức một lần định vị rồi một lần truyền, lặp 400 lần.
- **Vì sao giải được vấn đề.** Hai cách truyền cùng 400 khối. Chúng chỉ khác số lần định vị: 1 so với 400. Thanh 1 640 ms gần như toàn màu xanh (định vị). Khung phóng to của thanh 44 ms giờ vẽ định vị (2) trước, truyền (1) sau, đúng trình tự mũi tên "1 lần định vị" và khớp làn thời gian ở lec12-s01-04b.

**B. Quét tuyến tính (lec12-s02-04, lec12-s02-05)**
- **Ý tưởng.** Đọc lần lượt từ khối 1 tới khi gặp mã.
- **Cách làm.** Định vị một lần xuống khối 1 rồi đọc liền khối 1, 2, 3, 4. Mã 76766 là ô đầu khối 4. Vì "ID duy nhất", thấy là dừng.
- **Vì sao giải được vấn đề.** Bốn khối mà chỉ một lần định vị.

**C. Tìm nhị phân trên khối (lec12-s02-04, lec12-s02-05, lec12-s02-05b)**
- **Ý tưởng.** Đọc khối giữa, so mã cần tìm với mã nhỏ nhất và lớn nhất của khối, rồi bỏ hẳn một phía.
- **Từng bước.**
  1. Vùng còn xét lúc đầu là mọi khối, từ lo = 1 tới hi = số khối.
  2. Chọn khối giữa, làm tròn xuống, rồi đọc nó. Đây là một lần đọc riêng: một lần định vị và một lần truyền.
  3. Mã nhỏ hơn mã nhỏ nhất của khối thì bỏ khối giữa và mọi khối bên phải. Mã lớn hơn mã lớn nhất thì bỏ khối giữa và mọi khối bên trái.
  4. Mã nằm trong khoảng khóa của khối thì tìm trong khối rồi dừng: có thì trả bản ghi, không thì báo "không có".
  5. Vùng còn xét rỗng (lo > hi) thì báo "không có".
- **Ví dụ 76766 (lec12-s02-05).** Bảng rất dễ theo: ô đóng khung là khối đang đọc, số mờ là khối đã loại. Thứ tự đọc là khối 2, 3, 4, tức ba lần đọc riêng và ba lần định vị. Câu "khối kế chỉ biết sau khi so, nên mỗi lần đọc định vị lại" cho em lý do phải định vị lại.
- **Hình lec12-s02-05b.** Em tự xử lý được năm mã:
  - 12121: sang trái;
  - 76766: sang phải;
  - 32343: có;
  - 32222: nằm trong khoảng khóa của khối 2 nhưng không trùng ô nào, nên không có;
  - 40000: lần lại được trọn đường đi. Ở khối 2, 40000 > 33456 nên lo = 3. Khối 3 giờ được vẽ riêng với ô đầu 45565, nên em tự tính mid = ⌊(3+4)/2⌋ = 3 và thấy 40000 < 45565, nên hi = 2. Khi đó lo > hi, kết quả là "không có". Vòng trước em không lần lại được chỗ này; giờ thì được.
- **Khác quét ở đâu.** Tệp đã xếp theo mã nên mỗi lần đọc bỏ được một phía. Đổi lại, mỗi lần đọc phải định vị lại.

**D. Hai giới hạn của tìm nhị phân (lec12-s02-07)**
- **Tìm theo tên.** Dưới mỗi tên giờ có mã: Mozart 15151, Einstein 22222, Katz 45565, Crick 76766. Em thấy tệp xếp theo mã chứ không theo tên. Đọc khối giữa: "M sau E" nên rẽ phải. Thế là Mozart ở khối 1 "bị loại". Câu chữ "loại nhầm nửa" giờ khớp với hình.
- **Khối tràn.** Khối 2 đầy, nên 32222 "lẽ ra ở đây" bị chèn vào khối tràn. Tìm 32222 chỉ đọc khối 2 và báo không có, dù bản ghi "vẫn tồn tại". Chữ "chèn" giúp em phân biệt với "32222: không có" ở lec12-s02-05b: ở đó báo không có là đúng, ở đây là sai.
- **Kết luận.** Xấu nhất, cả hai cách vượt 10 ms, nên cần biết trước khối chứa mã. Đây là động cơ cho chỉ mục.

### 1.3. Các công thức chính

**(1) Thời gian I/O = b·t_T + S·t_S (lec12-s02-03)**
- b là số khối truyền, mỗi khối 0,1 ms; tích là phần truyền (cam).
- S là số lần định vị, mỗi lần 4 ms; tích là phần định vị (xanh).
- Cộng hai phần được thời gian I/O. Đọc liền 400 khối mất 40 + 4 = 44 ms; đọc riêng mất 40 + 1 600 = 1 640 ms.
- Tỉ số 4/0,1 = 40 là "giá đổi" giữa định vị và truyền.
- Rút ra được.

**(2) 4,4 ms và 12,3 ms (lec12-s02-05)**
- Dòng b = 4, S = 1 là quét: 0,4 + 4 = 4,4 ms.
- Dòng b = 3, S = 3 là nhị phân: 0,3 + 12 = 12,3 ms.
- Hiệu 8 − 0,1 nghĩa là nhị phân trả thêm 2 lần định vị (8 ms, xanh) và đỡ được 1 lần truyền (0,1 ms, cam).
- Rút ra được, nhưng em phải tự gắn "quét" và "nhị phân" vào hai dòng b, S.

**(3) lo, hi, mid (lec12-s02-05b)**
- lo và hi là khối đầu và khối cuối của vùng còn xét; mid là khối giữa, làm tròn xuống.
- Mã nhỏ hơn mã nhỏ nhất thì hi lùi về mid − 1; mã lớn hơn mã lớn nhất thì lo tiến lên mid + 1.
- Vòng lặp chạy khi lo ≤ hi. Lối ra "lo > hi: không có" chỉ có trong hình, không có trong khối công thức.
- Rút ra được.

**(4) Tối đa ⌊log₂ b_r⌋ + 1 lần đọc (lec12-s02-06)**
- Dãy 400 → 200 → … → 3 → 1 có 9 số, đánh số 1 tới 9 theo lần đọc. Dãy 4 → 2 → 1 ứng với 3 lần đọc.
- Vì 2⁸ ≤ 400 < 2⁹ nên phần nguyên log là 8, cộng 1 thành 9.
- Dòng mới "hi − mid = ⌈(b−1)/2⌉ = ⌊b/2⌋" cho em lý do còn ⌊b/2⌋ khối: bỏ khối giữa đã đọc, còn b − 1 khối chia hai phía, và phía nhiều hơn có ⌈(b−1)/2⌉ khối.
- Rút ra được, nhưng chỉ qua đại số, và em phải tự suy ra thêm hai điều:
  - "hi − mid" là số khối bên phải khối giữa;
  - phía phải là phía nhiều hơn, vì mid làm tròn xuống.

  Trang chưa có hình nào cho thấy điều này. Trang cũng không nói dãy 4 → 2 → 1 chính là cột "Trước khi đọc" ở lec12-s02-05.

**(5) Ngưỡng 330 (lec12-s02-06b)**
- Với 256 ≤ b_r ≤ 511, nhị phân cần 9 lần đọc: 9·(4 + 0,1) = 4 + 8·4 + 9·0,1.
- Ngoặc 8·4 = 320·0,1 đổi 8 lần định vị thành 320 lần truyền. Vì vậy nhị phân tốn bằng quét 329 khối.
- Quét chậm hơn khi 4 + 0,1·b_r > 36,9, tức b_r ≥ 330.
- Khung phóng to 0–16 cho em thấy ví dụ 4 khối nằm ngay trên đồ thị: quét 4,4, nhị phân 12,3. Phụ đề và nhãn "512: 55,2 > 41" cho em biết lợi thế không đảo ngược sau đó.
- Rút ra được. Câu "giữ lại 1 lần định vị vì quét cũng có, 8 lần còn lại × 40 = 320 lần truyền" em phải tự nói ra.

**(6) So với 10 ms (lec12-s02-07)**
- 44 > 10 và 36,9 > 10.
- 100 · 9 · 4,1 = 3 690 > 1 000 ms.
- Rút ra được nếu nhớ lec12-s01-04b (100 truy vấn mỗi giây). Trang không ghi "100 truy vấn/giây" dưới số 100.

**Tóm lại:** vòng này không còn chỗ nào phải ghi "không rút ra được từ trang chiếu". Ba khoảng trống của vòng trước (40000, ⌊b/2⌋, Mozart) đều đã lấp được ở mức chữ và công thức. Riêng ⌊b/2⌋ mới lấp bằng đại số, chưa có hình.

---

## 2. Đối chiếu với đề xuất lần trước

| Đề xuất (trang) | Mức thực hiện | Nhận xét |
|---|---|---|
| **Ưu tiên 1.** Đường đi của 40000 (s02-05b) | **Phần lớn, tốt** | Khối 3 đã tách khỏi hộp mờ và hiện 45565. Nhãn "> 33456: lo = 3", "< 45565: hi = 2", "lo > hi: không có" đặt đúng chỗ. Còn thiếu: dòng `lo > hi: không có` trong khối công thức; nhãn mid = 3 và số thứ tự lần đọc; câu chốt hai kiểu "không có". Mũi tên của 40000 vẫn chạy qua khối 4 tới mép phải, giống hệt mũi tên của 76766. |
| **Ưu tiên 2.** Vì sao còn ⌊b/2⌋ (s02-06) | **Một phần** | Đã thêm hi − mid = ⌈(b−1)/2⌉ = ⌊b/2⌋, nên có lý do bằng đại số. Chưa có hình hàng ô; chưa nối 4 → 2 → 1 với bảng s02-05. |
| **Ưu tiên 3.** Thứ tự định vị và truyền (s02-03) | **Đã làm** | Khung phóng to vẽ (2) trước (1); "44 = 4 + 40" viết đúng thứ tự. |
| Thanh 1 640 ms xen kẽ xanh–cam (s02-03) | Chưa | Chấp nhận được, vì nhãn "mỗi lần nhảy: định vị" đã đủ ý. |
| Nhãn "quét:", "nhị phân:" và hai thanh thời gian (s02-05) | Chưa | Đây là khoảng trống trực quan lớn nhất còn lại. |
| **Ưu tiên 4.** Ghi mã dưới tên; "M sau E" (s02-07) | **Đã làm tốt** | Sinh viên giờ *thấy* vì sao Mozart ở khối 1 và vì sao rẽ phải. |
| Sửa câu "không loại nửa nào" (s02-07) | **Đã làm** | Câu mới "loại nhầm nửa" khớp với hình. |
| Tách "chậm" và "sai"; mục tiêu 8,2 ms; nhãn "100 truy vấn/giây" (s02-07) | Chưa | Bố cục vẫn đan chéo (xem 3.4). |
| **Ưu tiên 5.** Phóng to b_r từ 0 tới 16 (s02-06b) | **Đã làm tốt** | Có bốn bậc 4,1; 8,2; 12,3; 16,4 và điểm 4,4. Ví dụ 4 khối giờ nằm ngay trên đồ thị ngưỡng. |
| Ghi "quét nhanh hơn" (s02-06b) | **Đã làm** (chỉ nhãn) | Vùng 0–329 chưa tô nhạt như vùng bên phải. |
| Lời cạnh ngoặc 320; mốc 329 hòa; kéo trục qua 512; chú thích trường hợp trung bình (s02-06b) | Chưa | |
| **Ưu tiên 6.** Câu mở dạng câu hỏi (s02-00) | Chưa | Đề xuất này tùy chọn. |

**Tổng quan.** Vòng này xử lý đúng ba khoảng trống mà vòng trước dùng để giữ điểm ở 8,5: đường đi 40000, lý do ⌊b/2⌋ và lý do Mozart bị loại. Thêm vào đó, thứ tự trên thanh thời gian đã đúng và đồ thị có khung phóng to. Những gì còn lại chủ yếu là chất lượng hình ảnh: hai thanh thời gian ở s02-05, hình chia đôi ở s02-06, bố cục s02-07. Không còn lỗ hổng nào trong phần hiểu.

---

## 3. Còn cần sửa, theo thứ tự ưu tiên

### 3.1. Cho ví dụ 4 khối một hình thời gian (lec12-s02-05)

Trang lời giải là nơi nghịch lý "đọc ít khối hơn mà chậm hơn" phải hiện ra bằng mắt, nhưng hiện chỉ có số.

- Ghi **"quét:"** trước dòng `b = 4, S = 1` và **"nhị phân:"** trước dòng `b = 3, S = 3`.
- Thêm hai thanh ngang cùng tỉ lệ 0–13 ms, đặt bên phải ba dòng công thức:
  - Quét: một đoạn xanh 4 ms rồi bốn đoạn cam mảnh 0,1 ms; cuối thanh ghi 4,4.
  - Nhị phân: ba cặp xanh–cam, dưới mỗi cặp ghi "khối 2", "khối 3", "khối 4"; cuối thanh ghi 12,3.
  - Ngoặc phần chênh lệch, ghi **"+2 định vị, −1 truyền = 7,9 ms"**.
- Dùng đúng ngôn ngữ hình của lec12-s02-03 (xanh trước, cam sau). Sinh viên sẽ nhận ra đây là phiên bản thu nhỏ của "đọc liền" và "đọc riêng".

### 3.2. Hoàn tất lec12-s02-05b

- **Khối công thức.** Thêm dòng cuối `lo > hi: không có`, cùng màu với nhãn trong hình. Thuật toán bên trái khi đó tự đủ ba lối ra: thấy; trong khoảng khóa mà không thấy; hết vùng tìm.
- **Mũi tên của 40000.** Cho mũi tên dừng ở khối 3, không chạy qua khối 4 tới mép phải. Hiện nó giống hệt mũi tên của 76766, nên dễ hiểu nhầm là 40000 cũng đi tới khối 4.
- **Đánh số lần đọc.** Trước hai nhãn của 40000, thêm số ①, ② như ở lec12-s02-04:
  - "① khối 2: > 33456, lo = 3"
  - "② khối 3 (mid = 3): < 45565, hi = 2"
- **Câu chốt dưới hình:** *"32222: dừng vì nằm trong khoảng khóa mà không thấy. 40000: dừng vì hết khối để xét."*
- **Tùy chọn.** Năm mã trong một hình hơi dày. Có thể xếp ba nhóm theo lối ra (sang trái/phải; tìm trong khối; hết vùng tìm), mỗi nhóm một màu nhãn.

### 3.3. Đổi đại số ⌊b/2⌋ thành hình (lec12-s02-06)

Dòng `hi − mid = ⌈(b−1)/2⌉ = ⌊b/2⌋` đúng và đủ, nhưng sinh viên phải tự hiểu "hi − mid" là gì.

- Thêm một hình nhỏ ngay dưới dãy 4 → 2 → 1: một hàng 4 ô đánh số 1–4.
  - Ô 2 tô đậm, ghi "đọc, bỏ".
  - Ô 1 có ngoặc "mid − lo = 1".
  - Ô 3–4 có ngoặc "hi − mid = 2 = ⌊4/2⌋, phía nhiều hơn".
  - Ghi chú nhỏ: "mid làm tròn xuống ⇒ phía phải không ít hơn".
- Gắn nhãn **"= cột Trước khi đọc, lec12-s02-05"** vào dãy 4 → 2 → 1. Ví dụ và cận tổng quát khi đó dùng chung một hình.

### 3.4. Sắp lại bố cục lec12-s02-07 theo hai câu hỏi "chậm?" và "sai?"

Hiện cột trái trộn hai gạch đầu dòng "sai" với hai bất đẳng thức "chậm", còn dòng 3 690 ms lại nằm dưới hình "sai".

- Đặt hai cột, hoặc hai lượt bấm:
  - **Sai:** hình Mozart và khối tràn, cùng hai gạch đầu dòng.
  - **Chậm:** 44 > 10, 36,9 > 10, 3 690 > 1 000. Dưới số 100 ghi "100 truy vấn/giây". Thêm một dòng so với đích ở lec12-s01-05: "đích: 2 lần đọc riêng = 8,2 ms; tìm nhị phân cần 9".
- **Ghi mã của Mozart cho nhất quán.** Ba khối kia ghi mã *đầu* khối (22222, 45565, 76766), riêng khối 1 ghi 15151. Ở lec12-s02-04, khối 1 lại bắt đầu bằng 10101. Có hai cách sửa: ghi "Mozart (15151, ô 3)", hoặc vẽ ba ô của khối 1 và đặt Mozart dưới ô thứ ba.
- **Nhỏ.** Thuật toán ở s02-05b so với mã *lớn nhất* của khối giữa. Nếu muốn khớp từng chữ, nhãn nên là "M sau Gold (tên lớn nhất khối 2)". Giữ "M sau E" cũng chấp nhận được, vì kết luận không đổi.

### 3.5. Lời cho ngoặc 320 và vài chi tiết đồ thị (lec12-s02-06b)

- Viết cạnh ngoặc 8·4: **"9 lần định vị, quét cũng có 1; 8 lần thêm × 40 = 320 lần truyền"**.
- Viết dưới vế "4 + 329·0,1": **"= quét 329 khối"**. Bước "⟺ b_r ≥ 330" khi đó hiện ra ngay.
- Tô nhạt vùng 0–329 cho cân với vùng "nhị phân nhanh hơn"; nhãn "quét nhanh hơn" hiện đang lơ lửng phía trên các bậc.
- Kéo trục ngang qua 512 một đoạn ngắn để thấy bậc 41 ms. Nhãn "512: 55,2 > 41" khi đó có chỗ bám trên hình.
- Tùy chọn: một dòng "trung bình, quét dừng giữa chừng: ≈ 24 ms ở 400 khối", để sinh viên không nhớ "xấu nhất" thành "luôn luôn".

### 3.6. Tùy chọn: câu hỏi dự đoán (lec12-s02-00, lec12-s02-03, lec12-s02-04)

Câu hỏi "quét hay tìm nhị phân nhanh hơn?" xuất hiện hai lần, ở s02-03 và s02-04. Trước đó, câu mở ở s02-00 đã nói đáp án, nên lượt bình chọn ở s02-04 gần như không còn bất ngờ. Có thể đổi câu hỏi ở s02-03 thành câu về mô hình chi phí: *"Cùng 400 khối: đọc liền hay đọc riêng tốn hơn, và tốn hơn bao nhiêu?"*. Câu hỏi ở s02-04 khi đó là lần áp dụng đầu tiên.

---

## 4. Đánh giá

Mạch có một trục rõ:
- giá đổi "1 định vị = 40 truyền" (s02-03);
- ví dụ 4 khối, quét thắng (s02-04, s02-05);
- thuật toán với đủ các lối ra (s02-05b);
- cận xấu nhất có lý do cho ⌊b/2⌋ (s02-06);
- ngưỡng 330, dùng lại chính giá đổi đó, với ví dụ 4 khối nằm ngay trên đồ thị (s02-06b);
- hai giới hạn có lý do nhìn thấy được, dẫn sang chỉ mục (s02-07).

Mục Kể lại như sinh viên giờ làm được đầy đủ từ mặt trang, cả ba ý. Vì vậy các tiêu chí có điều kiện được nâng lên 9.

Trực quan hóa vẫn giữ 8,5, vì còn hai chỗ chỉ có số và đại số mà chưa có hình:
- thời gian của ví dụ 4 khối (s02-05);
- vì sao mỗi lần đọc còn ⌊b/2⌋ khối (s02-06).

Thêm vào đó, mũi tên 40000 ở s02-05b dễ đọc nhầm, và bố cục "chậm/sai" ở s02-07 còn đan chéo.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 9 |
| Hiểu trực quan thuật toán | 9 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 9 |

# Nhận xét của Claude CLI (thay Codex): mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 8 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-05b, lec12-s02-06, lec12-s02-06b, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-21-gd2-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 8 ảnh trong `trang/` theo đúng thứ tự, đọc công thức chính xác trong `mach.md`, xem `cac-mach-khac.md` để biết sinh viên đã học gì trước, và đối chiếu với `nhan-xet-truoc.md`. `mach.md` không có dấu ⟨bấm k⟩, nên tôi chỉ đánh giá trạng thái cuối của từng trang. Đề xuất "hiện lần lượt" ở vòng trước vì thế không kiểm được.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở mạch 1, em biết bảng `takes` có 400 khối, mỗi truy vấn chỉ được 10 ms, và quét cả bảng mất 44 ms. Mạch này hỏi: muốn tìm một mã thì quét hay tìm nhị phân nhanh hơn? Câu trả lời trái trực giác: tìm nhị phân đọc ít khối hơn mà vẫn có thể chậm hơn, vì mỗi khối đọc riêng phải trả thêm một lần định vị, và một lần định vị đắt bằng 40 lần truyền.

Mạch đi theo trình tự:
1. Dựng công thức chi phí.
2. Chạy hai cách trên bảng giảng viên 4 khối; quét thắng.
3. Viết thuật toán tìm nhị phân trên khối và chi phí xấu nhất.
4. Tìm ngưỡng 330 khối, từ đó tìm nhị phân mới thắng.
5. Chỉ ra rằng ở 400 khối cả hai cách vẫn vượt 10 ms, và tìm nhị phân có thể tìm sai. Vì vậy cần biết trước khối chứa mã, và đó là việc của mạch 3.

Phần này em kể lại được đầy đủ từ mặt trang.

### 1.2. Các phương pháp và thuật toán

**A. Đọc liền và đọc riêng (lec12-s02-03)**
- **Ý tưởng.** Một lần định vị đắt bằng 40 lần truyền, nên đọc một dải khối liền, chỉ trả một lần định vị, là rẻ nhất.
- **Cách làm.**
  - Đọc liền: định vị một lần (một mũi tên), rồi truyền liên tiếp 400 khối.
  - Đọc riêng từng khối: mỗi khối một lần "nhảy", tức một lần định vị rồi một lần truyền, lặp 400 lần.
- **Vì sao giải được vấn đề.** Hai cách truyền cùng 400 khối, chỉ khác số lần định vị: 1 so với 400. Trên thanh 1 640 ms, gần như toàn bộ là phần xanh (định vị).
- **So với vòng trước.** Nhãn "rải rác" đã đổi thành "đọc riêng từng khối", nên em không còn hiểu nhầm rằng phải trả định vị vì các khối nằm xa nhau. Câu ở lec12-s02-05, "khối kế chỉ biết sau khi so, nên mỗi lần đọc định vị lại", cho em lý do.
- **Chỗ còn vướng (nhỏ).**
  - Trong khung phóng to, đoạn truyền (1) đứng trước đoạn định vị (2). Mũi tên "1 lần định vị" lại ở đầu hàng, và làn thời gian ở lec12-s01-04b vẽ định vị trước.
  - Em phải tự hiểu rằng thanh là tổng cộng dồn chứ không phải trục thời gian.

**B. Quét tuyến tính (lec12-s02-04, lec12-s02-05)**
- **Ý tưởng.** Đọc lần lượt từ khối 1 tới khi gặp mã.
- **Cách làm.** Định vị một lần xuống khối 1, rồi đọc liền khối 1, 2, 3, 4. Mã 76766 nằm ở ô đầu khối 4. Vì "ID duy nhất", thấy là dừng.
- **Vì sao giải được vấn đề.** Bốn khối mà chỉ một lần định vị: 4,4 ms.

**C. Tìm nhị phân trên khối (lec12-s02-04, lec12-s02-05, lec12-s02-05b)**
- **Ý tưởng.** Đọc khối giữa, so mã cần tìm với mã nhỏ nhất và lớn nhất của khối, rồi bỏ hẳn một phía.
- **Từng bước.**
  1. Vùng còn xét lúc đầu là mọi khối.
  2. Chọn khối giữa, làm tròn xuống. Với 4 khối, đó là khối 2.
  3. Đọc khối giữa. Đây là một lần đọc riêng: một lần định vị và một lần truyền.
  4. Mã nhỏ hơn mã nhỏ nhất của khối thì bỏ nửa phải. Mã lớn hơn mã lớn nhất thì bỏ nửa trái.
  5. Mã nằm trong khoảng khóa của khối thì tìm trong khối rồi dừng. Có thì trả bản ghi, không thì báo "không có".
  6. Vùng còn xét rỗng thì báo "không có".
- **Lời giải 76766.** Bảng ở lec12-s02-05 rất dễ theo: khung là khối đang đọc, chữ mờ là khối đã loại. Thứ tự đọc là khối 2, khối 3, khối 4: ba lần đọc riêng, ba lần định vị.
- **Hình lec12-s02-05b.** Em tự xử lý được bốn mã:
  - 12121: sang trái;
  - 76766: sang phải;
  - 32343: có;
  - 32222: nằm trong dải khóa của khối 2 nhưng không trùng ô nào, nên không có.
- **Mã 40000.** Hình ghi "khối 3, rồi" và "lo > hi: không có". Em đoán được là đọc khối 3 rồi hết vùng tìm. Còn **vì sao** đọc khối 3 xong thì lo > hi thì **không rút ra được từ trang chiếu (lec12-s02-05b)**:
  - khối 3 bị vẽ chung một hộp mờ "khối 3, 4", nên em không thấy mã nhỏ nhất 45565 để so;
  - không có giá trị lo, hi, mid nào ghi dọc đường đi;
  - khối công thức bên trái không có dòng "lo > hi: không có". Lối ra này chỉ nằm trong hình.
- **Khác quét ở đâu.** Tệp đã xếp nên mỗi lần đọc bỏ được một phía. Đổi lại, khối kế chỉ biết sau khi so, nên mỗi lần đọc phải định vị lại.

**D. Hai giới hạn của tìm nhị phân (lec12-s02-07)**
- **Tìm theo tên.** Tệp xếp theo mã, tên Mozart, Einstein, Katz, Crick không theo thứ tự chữ cái. Đọc khối giữa (Einstein) thì rẽ phải, trong khi Mozart nằm ở khối 1, khối "bị loại".
  - Các ô khối trong hình để trống. **Vì sao** Mozart ở khối 1 (mã 15151) và vì sao rẽ phải (M đứng sau E) **không rút ra được từ trang chiếu (lec12-s02-07)**. Em phải tự đoán.
  - Câu chữ "không loại nửa nào" còn ngược với hình: hình cho thấy *có* loại, mà loại nhầm.
- **Khối tràn.** Khối 2 đầy, "chèn: lẽ ra ở đây", nên 32222 nằm ở khối tràn cuối tệp. Tìm 32222 chỉ đọc khối 2 và báo không có, dù bản ghi "vẫn tồn tại".
  - Chữ "chèn" giúp em hiểu vì sao ở lec12-s02-05b "32222 không có" là đúng, còn ở đây thì sai.
- **Kết luận.** Xấu nhất, cả hai cách vượt 10 ms, nên cần biết trước khối chứa mã. Em hiểu đây là động cơ cho chỉ mục ở mạch 3.

### 1.3. Các công thức chính

**(1) Thời gian I/O = b·t_T + S·t_S (lec12-s02-03)**
- b là số khối truyền, mỗi khối 0,1 ms; tích là phần truyền (cam).
- S là số lần định vị, mỗi lần 4 ms; tích là phần định vị (xanh).
- Cộng hai phần được thời gian I/O. Ví dụ: 400 khối đọc liền mất 40 + 4 = 44 ms; đọc riêng mất 40 + 1 600 = 1 640 ms.
- Tỉ số 4/0,1 = 40 là "giá đổi" giữa định vị và truyền.
- Rút ra được. Tên hai phần nằm ở chú thích (1), (2), không nằm ngay dưới ngoặc.

**(2) 4,4 ms và 12,3 ms (lec12-s02-05)**
- Quét: 4 khối, 1 lần định vị, được 0,4 + 4 = 4,4 ms.
- Nhị phân: 3 khối, 3 lần định vị, được 0,3 + 12 = 12,3 ms.
- Hiệu 8 − 0,1 nghĩa là tìm nhị phân trả thêm 2 lần định vị (8 ms, xanh) và tiết kiệm 1 lần truyền (0,1 ms, cam).
- Rút ra được. Dòng "b=4, S=1" không ghi "quét", nên em phải tự gắn.

**(3) lo, hi, mid (lec12-s02-05b)**
- lo và hi là khối đầu và khối cuối của vùng còn xét; mid là khối giữa, làm tròn xuống.
- Mã nhỏ hơn mã nhỏ nhất của khối giữa thì hi lùi về mid − 1; lớn hơn mã lớn nhất thì lo tiến lên mid + 1.
- Vòng lặp chạy khi lo ≤ hi.
- Rút ra được, trừ chỗ kết thúc khi lo > hi đã nêu ở 1.2.C.

**(4) Tối đa ⌊log₂ b_r⌋ + 1 lần đọc (lec12-s02-06)**
- Dãy 400 → 200 → … → 3 → 1 có 9 số, ứng với 9 lần đọc. Dãy 4 → 2 → 1 ứng với 3 lần đọc.
- Vì 2⁸ ≤ 400 < 2⁹ nên phần nguyên log là 8, cộng 1 thành 9.
- Dòng "b → ⌊b/2⌋: ⌊25/2⌋ = 12" cho em *luật* làm tròn xuống. **Vì sao** sau một lần đọc còn ⌊b/2⌋ khối chứ không phải ⌈b/2⌉ **không rút ra được từ trang chiếu (lec12-s02-06)**. Lý do là khối giữa đã đọc bị bỏ, và phía lớn hơn còn ⌊b/2⌋ khối, nhưng trang không vẽ điều đó.
- Em cũng không được nhắc rằng dãy 4 → 2 → 1 chính là cột "Trước khi đọc" ở lec12-s02-05.

**(5) Ngưỡng 330 (lec12-s02-06b)**
- Với 256 ≤ b_r ≤ 511, tìm nhị phân cần 9 lần đọc: 9 × (4 + 0,1) = 4 + 8·4 + 9·0,1.
- Ngoặc 8·4 = 320·0,1 đổi 8 lần định vị thêm thành 320 lần truyền. Vì vậy tìm nhị phân tốn bằng một lần quét 329 khối.
- Quét b_r khối chậm hơn khi 4 + 0,1·b_r > 36,9, tức b_r ≥ 330.
- Câu phụ đề "quét thêm 0,1 ms mỗi khối; tìm nhị phân thêm 4,1 ms mỗi khi b_r gấp đôi" và nhãn "512: 55,2 > 41" cho em biết lợi thế không đảo lại sau đó.
- Rút ra được. Câu "8 lần định vị thêm = 320 lần truyền" em phải tự nói ra.

**(6) So với 10 ms (lec12-s02-07)**
- 44 > 10 và 36,9 > 10.
- 100 · 9 · 4,1 = 3 690 > 1 000 ms.
- Rút ra được nếu nhớ lec12-s01-04b (100 truy vấn mỗi giây). Trang không ghi "100 truy vấn" dưới số 100, và không nói rằng đây là cận xấu nhất.

---

## 2. Đối chiếu với đề xuất lần trước

| Đề xuất (trang) | Mức thực hiện | Nhận xét |
|---|---|---|
| Bỏ "rải rác", gọi là "đọc riêng từng khối" (s02-03) | **Đã làm tốt** | Đã gỡ chỗ dễ hiểu sai nhất của vòng trước. |
| Khung quy ước "S = số lần bắt đầu lượt đọc mới" (s02-03) | Chưa | Câu ở lec12-s02-05 bù được phần lớn. |
| Vẽ định vị trước, truyền sau trên thanh (s02-03) | Chưa | Khung phóng to vẫn vẽ (1) truyền trước (2) định vị. |
| Tên ngay dưới ngoặc; nhãn "liền", "riêng" đầu hai dòng 44 và 1 640 (s02-03) | Chưa | |
| Câu hỏi "20 khối liền hay 2 khối riêng?" (s02-03) | Chưa | |
| Thống nhất hướng mũi tên định vị (s02-04) | **Đã làm** | Mọi mũi tên định vị giờ đều chĩa xuống như ở s02-03. Sinh viên đếm được 1 và 3 ngay trên hình. |
| Chú giải "mỗi mũi tên đứng = 1 lần định vị", "mỗi ô là một bản ghi" (s02-04) | Chưa | Chấp nhận được vì cùng ngôn ngữ hình với s02-03. |
| Nhãn "quét"/"nhị phân" trước dòng b, S; thanh thời gian (s02-05) | Chưa | |
| Dòng "lo > hi: không có" trong khối công thức (s02-05b) | Chưa | |
| Ví dụ 40000 dẫn tới vùng tìm rỗng (s02-05b) | **Một phần** | Đã thêm 40000, nhãn lo > hi đã dời khỏi "khối giữa: 2" sang đúng chỗ. Nhưng chỉ ghi "khối 3, rồi", không có trạng thái lo/hi, khối 3 không được vẽ riêng. |
| Câu chốt hai cách kết luận "không có" (s02-05b) | Chưa | |
| Giải thích 25 → 12 (s02-06) | **Một phần** | Có dòng "b → ⌊b/2⌋", nêu luật nhưng chưa nêu lý do, chưa có hình. |
| Nối 4 → 2 → 1 với bảng s02-05 (s02-06) | Chưa | |
| Tiêu đề có "Xấu nhất" (s02-06b) | **Đã làm** | Tiêu đề và kết luận khớp nhau. |
| Chú thích trường hợp trung bình (s02-06b, s02-07) | Chưa | |
| Lời cạnh ngoặc 320; đối chiếu 4 khối; tô vùng "quét nhanh hơn"; phóng to 329/330; kéo trục qua 512 (s02-06b) | Chưa | |
| Chữ "chèn" trên khối tràn (s02-07) | **Đã làm** | "chèn: lẽ ra ở đây". |
| Ghi mã dưới tên; "Mozart > Einstein" (s02-07) | Chưa | |
| Tách "đủ nhanh?" và "có đúng?"; mục tiêu 8,2 ms; chú thích 3 690 (s02-07) | Chưa | |
| Hình dự đoán ở s02-00 | Chưa | Dòng từ khóa không còn gãy giữa "tìm / nhị phân". |

**Tổng quan.** Vòng này sửa đúng bốn chỗ:
- nhãn "rải rác" ở s02-03;
- hướng mũi tên ở s02-04;
- tiêu đề "Xấu nhất" ở s02-06b;
- chữ "chèn" ở s02-07.

Nhờ vậy nghịch lý trung tâm của mạch giờ đứng vững. Hai việc đã bắt đầu nhưng còn dở: ví dụ 40000 và luật ⌊b/2⌋. Cả hai mới có ở dạng nhãn ngắn, sinh viên chưa tự lần lại được từng bước.

---

## 3. Những gì cần sửa, theo thứ tự ưu tiên

### Ưu tiên 1. Cho thấy trọn đường đi của 40000 (lec12-s02-05b)

Đây là khoảng trống còn lại trong phần hiểu thuật toán.

- **Khối công thức bên trái.** Thêm dòng thứ năm, cùng màu với nhãn trong hình: `lo > hi: không có`. Thuật toán khi đó đủ ba lối ra:
  - thấy trong khối;
  - nằm trong khoảng khóa nhưng không thấy;
  - hết vùng tìm.
- **Hình.** Tách hộp mờ "khối 3, 4" thành hai hộp. Khối 3 ghi rõ 45565, 58583, 76543.
- Thay nhãn "khối 3, rồi" bằng một dải nhỏ ba trạng thái dưới hình, mỗi trạng thái một dòng:
  1. `lo=1, hi=4, mid=2`: 40000 > 33456, nên `lo=3`.
  2. `lo=3, hi=4, mid=3`: 40000 < 45565, nên `hi=2`.
  3. `lo=3 > hi=2`: cả 4 khối mờ, ghi **"không có, sau 2 lần đọc"**.
- **Câu chốt dưới hình.** *"32222: dừng vì nằm trong khoảng khóa mà không thấy. 40000: dừng vì hết khối để xét."*

### Ưu tiên 2. Vẽ vì sao còn ⌊b/2⌋ (lec12-s02-06)

- Thêm hình nhỏ: một hàng 25 ô; ô 13 tô đậm, ghi "đọc"; 12 ô mỗi bên; một bên mờ.
- Ngay dưới, một hàng 4 ô: ô 2 đậm, bên trái 1 ô, bên phải 2 ô, phía phải ghi **"phía lớn hơn: ⌊4/2⌋ = 2"**.
- Chốt bằng câu: *"Khối giữa đã đọc thì bỏ; phía lớn hơn còn ⌊b/2⌋ khối."*
- Gắn nhãn "= cột Trước khi đọc ở lec12-s02-05" vào dãy 4 → 2 → 1. Ví dụ và cận tổng quát khi đó nối trực tiếp với nhau.
- Thêm một chú thích nhỏ dưới dãy 400 → … → 1: **"8 mũi tên = 8 lần chia đôi (2⁸ ≤ 400 < 2⁹); thêm 1 lần đọc khối cuối"**. Sinh viên sẽ hiểu vì sao có "+1".

### Ưu tiên 3. Thời gian theo đúng trình tự, và hai thanh ở ví dụ (lec12-s02-03, lec12-s02-05)

**lec12-s02-03**
- Thanh 1 640 ms: vẽ vài cặp đầu xen kẽ *xanh, cam, xanh, cam…* rồi mới gộp lại. Hình sẽ "nói" luôn rằng mỗi khối một cặp.
- Khung phóng to 44 ms: định vị (xanh) trước, truyền (cam) sau, khớp mũi tên "1 lần định vị" và lec12-s01-04b.
- Nếu muốn giữ thứ tự (1), (2) theo công thức, ghi nhỏ "cộng dồn" dưới thanh.

**lec12-s02-05**
- Ghi "quét:" và "nhị phân:" trước hai dòng b, S.
- Thêm hai thanh cùng tỉ lệ 0–13 ms bên phải công thức:
  - Quét: 1 đoạn xanh 4 ms, rồi 4 đoạn cam, tổng 4,4 ms.
  - Nhị phân: 3 cặp xanh–cam, tổng 12,3 ms.
- Đặt chú thích "+2 định vị, −1 truyền" ở phần chênh lệch. Phép trừ "8 − 0,1" khi đó thành thứ nhìn thấy được.

### Ưu tiên 4. Trang cuối: cho thấy lý do và tách hai câu hỏi (lec12-s02-07)

- **Ghi mã dưới tên** trong bốn khối: Mozart 15151, Einstein 22222, Katz 45565, Crick 76766. Sinh viên sẽ *thấy* tệp xếp theo mã.
  - Đổi nhãn thành **"tìm Mozart: M > E, sang phải"**.
- **Sửa câu chữ cho khớp hình.** Thay "không loại nửa nào" bằng **"so tên với khối giữa không cho biết nửa nào chứa Mozart: loại nhầm khối 1"**.
- **Tách hai cột hoặc hai lượt bấm.**
  - Cột "Chậm":
    - thanh thời gian 44 ms; 36,9 ms; và mục tiêu 8,2 ms của lec12-s01-05 (2 khối rời);
    - vạch đứt 10 ms như lec12-s01-04b;
    - dưới số 100 ghi "100 truy vấn/giây".
  - Cột "Sai": Mozart và khối tràn.
- **Câu kết nối sang mạch 3.** *"Đích: ≤ 2 lần đọc riêng; tìm nhị phân cần 9. Cần một khối chỉ đường tới đúng khối dữ liệu."*

### Ưu tiên 5. Đồ thị ngưỡng (lec12-s02-06b)

- **Lời cạnh ngoặc.** Viết bên cạnh ngoặc 320·0,1: **"8 lần định vị thêm = 8 × 40 = 320 lần truyền"**.
  - Thêm một dòng đối chiếu ở 4 khối: "tiết kiệm 1 truyền, tốn thêm 2 × 40 = 80 truyền, quét thắng". Hai ví dụ khi đó dùng chung một luật đổi.
- **Vùng b_r gần 0.** Các điểm 4,4 và 12,3 ở b_r = 4 dính vào trục đứng. Thêm khung phóng to b_r từ 0 tới 16, có bậc 4,1; 8,2; 12,3; 16,4.
- **Tô hai vùng.** Tô nhạt vùng 0–329 và ghi "quét nhanh hơn", cho cân với vùng "nhị phân nhanh hơn".
- **Điểm mốc 329.** Ghi nhỏ cạnh vạch 330: "329: 36,9 = 36,9, hòa".
- **Sau 512.** Kéo trục ngang qua 512 một đoạn ngắn để thấy bậc 41 ms. Nhãn "512: 55,2 > 41" sẽ có chỗ bám trên hình.
- **Phạm vi "xấu nhất".** Thêm một chú thích về trường hợp trung bình, ví dụ "trung bình, quét dừng khi gặp mã: ≈ 24 ms ở 400 khối". Sinh viên sẽ không nhớ nhầm "xấu nhất" thành "luôn luôn".

### Ưu tiên 6 (tùy chọn). Trang mở (lec12-s02-00)

Câu mở nói luôn đáp án ("tìm nhị phân… vẫn chậm hơn") trước khi lec12-s02-04 cho lớp đoán. Nếu muốn giữ tác dụng của câu hỏi dự đoán, có thể đổi thành câu hỏi: *"Đọc ít khối hơn có luôn nhanh hơn không?"*. Các mạch khác của bài cũng mở bằng một câu kết luận, nên có thể giữ nguyên để đồng bộ.

---

## 4. Đánh giá

Mạch giờ có một trục rõ:
- giá đổi "1 định vị = 40 truyền";
- ví dụ 4 khối, quét thắng;
- cận xấu nhất;
- ngưỡng 330, dùng lại chính giá đổi đó;
- hai giới hạn, dẫn sang chỉ mục.

Nghịch lý trung tâm không còn bị nhãn "rải rác" làm lệch. Trang lec12-s02-05 với bảng trạng thái và trang lec12-s02-06b với ngoặc 320·0,1 vẫn là hai điểm mạnh nhất.

Phần kể lại còn ba khoảng trống nhỏ, nên các tiêu chí có điều kiện giữ ở 8,5:
- không lần lại được đường đi của 40000 (lec12-s02-05b);
- không thấy vì sao còn ⌊b/2⌋ (lec12-s02-06);
- không thấy vì sao Mozart ở khối 1 và vì sao rẽ phải (lec12-s02-07).

Phần trực quan hóa còn thiếu thanh thời gian ở ví dụ s02-05, thứ tự định vị và truyền ở s02-03 chưa đúng trình tự, và đồ thị s02-06b dồn các điểm gần 0.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

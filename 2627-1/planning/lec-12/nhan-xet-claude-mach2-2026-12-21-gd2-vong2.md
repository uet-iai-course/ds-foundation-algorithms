# Nhận xét của Claude CLI (thay Codex): mạch 2 "Mô hình chi phí I/O và phép chọn", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 8 trang (lec12-s02-00, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-05b, lec12-s02-06, lec12-s02-06b, lec12-s02-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach2-2026-12-21-gd2-vong1.md`.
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
# Nhận xét sau chỉnh sửa: Mạch 2, "Mô hình chi phí I/O và phép chọn" (Bài 12)

Tôi đã đọc 8 ảnh trong `trang/`, dùng `mach.md` để đọc đúng công thức, dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước, và đối chiếu với `nhan-xet-truoc.md`. `mach.md` không có dấu ⟨bấm k⟩, nên tôi chỉ đánh giá trạng thái cuối của từng trang.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở mạch 1, em đã biết bảng `takes` có 400 khối và mỗi lượt tìm chỉ có trung bình 10 ms. Mạch này hỏi: muốn tìm một mã thì quét hay tìm nhị phân nhanh hơn? Câu trả lời gây bất ngờ: tìm nhị phân đọc ít khối hơn mà vẫn có thể chậm hơn, vì mỗi khối đọc riêng phải trả thêm một lần định vị. Mạch đi theo thứ tự sau:
- dựng công thức chi phí;
- chạy hai cách trên bảng giảng viên 4 khối, quét thắng;
- tổng quát thành thuật toán và chi phí xấu nhất;
- tìm ngưỡng 330 khối, từ đó tìm nhị phân mới thắng;
- chỉ ra rằng ở 400 khối cả hai cách vẫn vượt 10 ms, và tìm nhị phân có thể tìm sai, nên cần biết trước khối chứa mã.

### 1.2. Các phương pháp và thuật toán

**A. Đọc liền nhau và đọc riêng (lec12-s02-03)**
- **Ý tưởng.** Một lần định vị đắt bằng 40 lần truyền, nên đọc một dải khối liền chỉ trả một lần định vị là rẻ nhất.
- **Cách làm.** Đọc liền: định vị một lần tới khối đầu rồi truyền liên tiếp 400 khối. Đọc riêng: với mỗi khối, định vị rồi truyền, lặp lại 400 lần.
- **Vì sao giải được vấn đề.** Hai cách truyền cùng 400 khối. Khác biệt nằm hoàn toàn ở số lần định vị, thanh thời gian cho thấy 1 600 trên 1 640 ms là phần màu xanh.
- **Chỗ còn vướng.** Hình gọi hàng thứ hai là **"rải rác"**, nên em hiểu định vị là do các khối nằm xa nhau. Sang lec12-s02-05, ba khối 2, 3, 4 nằm sát nhau mà vẫn tốn ba lần định vị. Trang lec12-s02-05 có nêu quy tắc ("khối kế chỉ biết sau khi so, nên mỗi lần đọc định vị lại"), nên em nhắc lại được quy tắc. Tuy vậy, vì sao *đọc riêng* chứ không phải *nằm xa* mới là thứ tạo ra lần định vị thì **không rút ra được từ trang chiếu** (lec12-s02-03, lec12-s02-05): chữ "rải rác" gợi ý ngược lại.

**B. Phép chọn theo khóa chính (lec12-s02-04)**
- **Ý tưởng.** Lấy mọi bản ghi thỏa điều kiện. Ở đây điều kiện là ID = 76766, và nhãn "ID duy nhất" cho em biết tìm thấy một bản ghi là đủ.
- Bảng giảng viên có 4 khối xếp theo mã, mỗi khối 3 mã. Hai đường đọc vẽ sẵn trong hình: quét có 1 mũi tên đứng rồi một mũi tên ngang qua cả 4 khối; tìm nhị phân có 3 mũi tên đánh số ①②③ tới khối 2, 3, 4.

**C. Quét tuyến tính (lec12-s02-04, lec12-s02-05)**
- **Ý tưởng.** Đọc lần lượt từ khối 1 tới khi gặp mã.
- **Cách làm.** Định vị một lần, rồi đọc khối 1, 2, 3, 4. Mã 76766 nằm ở ô đầu của khối 4.
- **Vì sao giải được vấn đề.** Bốn khối đọc liền chỉ tốn 1 lần định vị.

**D. Tìm nhị phân trên khối (lec12-s02-05, lec12-s02-05b)**
- **Ý tưởng.** Đọc khối giữa, so mã cần tìm với mã nhỏ nhất và lớn nhất của khối, rồi bỏ hẳn một phía.
- **Cách làm, từng bước:**
  1. Xét toàn bộ dãy khối.
  2. Chọn khối giữa, làm tròn xuống: với 4 khối thì đó là khối 2.
  3. Đọc khối giữa.
  4. Mã cần tìm nhỏ hơn mã nhỏ nhất của khối thì giữ nửa trái; lớn hơn mã lớn nhất thì giữ nửa phải.
  5. Mã nằm trong khoảng của khối thì tìm ngay trong khối rồi dừng: có thì trả bản ghi, không có thì báo không có.
- **Bốn trường hợp em tự xử lý được nhờ hình ở lec12-s02-05b:**
  - 12121: rẽ trái;
  - 76766: rẽ phải;
  - 32343: có trong khối;
  - 32222: nằm trong dải khóa của khối 2 nhưng không trùng ô nào, nên không có.
- **Lời giải 76766 (bảng lec12-s02-05).** Đọc khối 2, còn {3, 4}. Đọc khối 3, còn {4}. Đọc khối 4, thấy. Cột "Trước khi đọc" đóng khung khối đang đọc và làm mờ khối đã loại, rất dễ theo.
- **Khác quét ở đâu.** Bỏ được cả một phía nhờ tệp đã xếp. Đổi lại, mỗi lần đọc là một lần đọc riêng.
- **Chỗ còn vướng.** Hình có nhãn "lo > hi: không có", nhưng nhãn nằm cạnh "khối giữa: 2", là khối không hề dẫn tới tình huống ấy. Trường hợp nào thì vùng tìm trở thành rỗng **không rút ra được từ trang chiếu** (lec12-s02-05b): không có mã ví dụ nào đi tới đó.

**E. Hai giới hạn (lec12-s02-07)**
- **Tìm theo tên.** Tệp xếp theo mã nên tên không theo thứ tự chữ cái. Tìm Mozart: đọc khối giữa thấy Einstein, rẽ phải, trong khi Mozart nằm ở khối 1 vừa bị loại. Em kể lại được, chỉ phải tự suy ra rằng rẽ phải là vì M đứng sau E.
- **Khối tràn.** Khối 2 đầy, 32222 "lẽ ra ở đây" nhưng nằm ở khối tràn cuối tệp. Tìm 32222 chỉ đọc khối 2 nên báo "không có" dù bản ghi "vẫn tồn tại".
- **Chỗ còn vướng.** Ở lec12-s02-05b, chính câu trả lời "32222 không có" lại là đúng. Trang chiếu không ghi rằng giữa hai trang đã có một phép **chèn** 32222. Vì sao cùng một lần tìm mà trước đúng, nay sai **không rút ra được từ trang chiếu** (lec12-s02-07).
- **Kết luận "cần biết trước khối chứa mã".** Em hiểu đây là động cơ cho phần sau. Còn biết trước bằng cách nào thì thuộc mạch 3, chấp nhận được.

### 1.3. Các công thức chính

**(1) Thời gian I/O = b·t_T + S·t_S (lec12-s02-03)**
- b là số khối truyền, mỗi khối mất t_T = 0,1 ms; tích của chúng là phần truyền (màu cam).
- S là số lần định vị, mỗi lần mất t_S = 4 ms; tích của chúng là phần định vị (màu xanh).
- Cộng hai phần được tổng thời gian.
- Ví dụ trên trang: 400 khối đọc liền mất 40 + 4 = 44 ms; đọc riêng 400 lần mất 40 + 1 600 = 1 640 ms. Tỉ số 4/0,1 = 40 cho biết một lần định vị đắt bằng 40 lần truyền.
- Rút ra được đầy đủ từ trang. Chỉ có tên hai phần nằm ở chú thích (1), (2) chứ không nằm ngay dưới ngoặc.

**(2) Chi phí tìm 76766 (lec12-s02-05)**
- Quét: b = 4, S = 1, được 0,4 + 4 = 4,4 ms.
- Tìm nhị phân: b = 3, S = 3, được 0,3 + 12 = 12,3 ms.
- Hiệu 12,3 − 4,4 = 8 − 0,1 = 7,9 ms: tìm nhị phân tiết kiệm một lần truyền (0,1 ms, màu cam) nhưng trả thêm hai lần định vị (8 ms, màu xanh).
- Rút ra được. Hai dòng chỉ ghi "b=4, S=1" và "b=3, S=3", nên em phải tự gắn dòng nào là quét, dòng nào là tìm nhị phân.

**(3) lo, hi, mid và hai phép cập nhật (lec12-s02-05b)**
- lo và hi là khối đầu và khối cuối của vùng còn xét. mid là khối giữa, làm tròn xuống.
- Mã nhỏ hơn K nhỏ nhất của khối thì kéo hi về mid − 1. Mã lớn hơn K lớn nhất thì đẩy lo lên mid + 1.
- Vòng lặp chạy khi lo ≤ hi.
- Rút ra được, trừ lúc lo > hi như đã nói ở 1.2.D.

**(4) Số lần đọc tối đa ⌊log₂ b_r⌋ + 1 và bảng chi phí (lec12-s02-06)**
- Dãy "khối còn xét trước mỗi lần đọc" 400 → 200 → … → 3 → 1 đếm được 9 lần đọc. Dãy 4 → 2 → 1 đếm được 3 lần.
- 2⁸ = 256 ≤ 400 < 512 nên phần nguyên của log₂ 400 là 8, cộng 1 cho lần đọc khối cuối cùng.
- Bảng chi phí: quét gồm 1·t_S + b_r·t_T; tìm nhị phân gồm mỗi lần đọc trả cả t_T và t_S, nhân với số lần đọc.
- Với `takes`: quét 44 ms, tìm nhị phân tối đa 36,9 ms.
- Vì sao 25 khối còn 12 chứ không phải 13 (luật "còn nhiều nhất một nửa, làm tròn xuống") **không rút ra được từ trang chiếu** (lec12-s02-06). Em chỉ chép lại được dãy số.

**(5) Ngưỡng 330 (lec12-s02-06b)**
- Với 256 ≤ b_r ≤ 511, tìm nhị phân cần 9 lần đọc: 9(4 + 0,1) = 4 + 8·4 + 9·0,1. Ngoặc dưới cho biết 8·4 = 320·0,1, tức 8 lần định vị thêm đổi được ra 320 lần truyền. Vì vậy tìm nhị phân "giống" một lần quét gồm 1 định vị và 329 khối.
- Quét b_r khối chậm hơn khi 4 + 0,1·b_r > 36,9, tức b_r ≥ 330.
- Câu phụ đề ("quét thêm 0,1 ms mỗi khối; tìm nhị phân thêm 4,1 ms mỗi khi b_r gấp đôi") và nhãn "512: 55,2 > 41" giúp em tự giải thích vì sao lợi thế không đảo lại sau 512.
- Rút ra được. Mục đích của việc tách "4 +" ra trước thì em phải tự đoán: đó là để viết chi phí tìm nhị phân cùng dạng với chi phí quét.

**(6) So với ngân sách 10 ms (lec12-s02-07)**
- 44 > 10 và 36,9 > 10: trường hợp xấu nhất của cả hai đều vượt ngân sách.
- 100·9·4,1 = 3 690 ms > 1 000 ms: 100 truy vấn, mỗi truy vấn 9 lần đọc riêng, mỗi lần đọc 4,1 ms.
- Rút ra được nếu nhớ lại lec12-s01-04b. Trang không ghi "nếu mọi truy vấn đều rơi vào trường hợp xấu nhất", nên em không phân biệt được đây là cận xấu nhất hay thời gian thật.

---

## 2. Đối chiếu với đề xuất lần trước

| Đề xuất (trang) | Mức thực hiện | Nhận xét |
|---|---|---|
| Câu hỏi và hình dự đoán "3 khối riêng và 4 khối liền" (s02-00) | Chưa | Trang giữ nguyên. Dòng từ khóa vẫn gãy giữa "tìm / nhị phân". |
| Nêu quy ước "mỗi lần đọc riêng tính một lần định vị" (s02-03) | Một phần | Có "mỗi lần nhảy: định vị" và câu ở s02-00. Nhưng nhãn "rải rác" vẫn gợi nguyên nhân sai. |
| Ghi tên trực tiếp dưới ngoặc công thức (s02-03) | Chưa | Vẫn là (1), (2) kèm chú thích tách rời. |
| Ghi rõ khung phóng to (s02-03) | Đã làm | Đã có nhãn "phóng to" và "44 = 40 + 4". |
| Hình đĩa–RAM, câu hỏi "20 khối liền hay 2 khối riêng" (s02-03) | Chưa | |
| Nêu "ID duy nhất" (s02-04) | Đã làm | Nhãn trong hình đã lấp khoảng trống "vì sao được dừng". |
| Ghi "mỗi ô là một bản ghi", thêm bộ đếm định vị (s02-04) | Chưa | |
| Không vừa đóng khung vừa gạch một khối; tách trạng thái trước và sau khi so (s02-05) | Đã làm tốt | Có các cột "Trước khi đọc" (khung và chữ mờ), "Đọc riêng", "So sánh ⇒ tập còn lại". |
| Ghi tên thuật toán cạnh công thức, hai thanh thời gian (s02-05) | Chưa | |
| Điều kiện kết thúc lo > hi (s02-05b) | Một phần | Có nhãn "lo > hi: không có" nhưng đặt sai chỗ, không có ví dụ, không nằm trong khối công thức. |
| Ví dụ 40000 làm vùng tìm rỗng (s02-05b) | Chưa | |
| Giải thích 25 → 12 (s02-06) | Chưa | |
| Dùng lại quy đổi 40 lần truyền (s02-06b) | Đã làm | Ngoặc 8·4 = 320·0,1 và 4 + 329·0,1 là cải tiến đáng giá nhất của vòng này. |
| Phạm vi của tiêu đề 330 (s02-06b) | Một phần | Câu kết luận có "xấu nhất", tiêu đề thì không. |
| Phóng to vùng 328/329/330 (s02-06b) | Chưa | |
| Lập luận sau 512 (s02-06b) | Một phần | Có câu phụ đề và nhãn "512: 55,2 > 41", nhưng đồ thị dừng ở 512 nên không thấy bậc 41. |
| Mozart bị rẽ sai (s02-07) | Đã làm | "tìm Mozart: sang phải", "Mozart bị loại". |
| Khối tràn theo trình tự trạng thái (s02-07) | Một phần | Một hình gộp, có "lẽ ra ở đây", "vẫn tồn tại". Thiếu chữ "chèn". |
| Chú thích phép tính 3 690 ms; tách hiệu năng và tính đúng (s02-07) | Chưa | |
| Câu hỏi tự vận dụng "20 khối" và "100 khối" | Chưa | |

**Tổng quan.** Vòng này sửa đúng các chỗ "nhỏ mà trúng": bảng s02-05, nhãn ID duy nhất, ngoặc 320·0,1, Mozart rẽ sai. Hai thay đổi lớn hơn (ví dụ vùng tìm rỗng, giải thích chia đôi có làm tròn) và các câu hỏi để sinh viên tự làm vẫn chưa có.

---

## 3. Những gì cần sửa, theo thứ tự ưu tiên

### Ưu tiên 1. Bỏ chữ "rải rác" và nói rõ cái gì sinh ra lần định vị (lec12-s02-03, lec12-s02-05)

Đây là điểm mấu chốt của nghịch lý trong mạch, và hiện là chỗ dễ hiểu sai nhất.
- **lec12-s02-03:** đổi nhãn "rải rác" thành **"đọc riêng từng khối"**. Dưới hàng khối, thêm dòng nhỏ: *"các khối có thể nằm sát nhau; mỗi yêu cầu đọc mới là một lần định vị"*.
- Đặt một khung quy ước ngay dưới công thức: **"S = số lần bắt đầu một lượt đọc mới. Đọc tiếp khối kề trong cùng lượt: không định vị thêm."**
- Đảo thứ tự hai đoạn trên thanh thời gian: **định vị (xanh) trước, truyền (cam) sau**, cho đúng trình tự thời gian và khớp với lec12-s01-04b. Hiện cả khung phóng to lẫn thanh 1 640 ms đều vẽ phần truyền trước.
- Ghi tên ngay dưới ngoặc: `b·t_T` (truyền) + `S·t_S` (định vị). Ghi "liền nhau" và "đọc riêng" ở đầu hai dòng 44 ms và 1 640 ms.

### Ưu tiên 2. Cho sinh viên thấy vùng tìm trở nên rỗng (lec12-s02-05b)

- Đưa "lo > hi: không có" vào khối công thức thành dòng thứ năm. Thêm dòng **"K ≤ v ≤ K̄: tìm trong khối, dừng"** để thuật toán đủ cả bốn lối ra.
- Bỏ nhãn "lo > hi" ở cạnh "khối giữa: 2". Thay bằng một dải nhỏ ba trạng thái cho mã **40000**:
  1. lo = 1, hi = 4: đọc khối 2, vì 40000 > 33456 nên lo = 3.
  2. lo = 3, hi = 4: đọc khối 3, vì 40000 < 45565 nên hi = 2.
  3. lo = 3 > hi = 2: cả 4 khối đều mờ, ghi "không có".
- Chốt một câu: *"Có hai cách kết luận không có: nằm trong dải khóa nhưng không thấy (32222), hoặc hết khối để xét (40000)."*

### Ưu tiên 3. Ghi rõ phạm vi "xấu nhất" của mốc 330 và của 10 ms (lec12-s02-06b, lec12-s02-07)

Tính theo đúng mô hình của mạch, trường hợp trung bình cho kết quả khác.
- Quét theo khóa chính trên tệp đã xếp được phép dừng khi gặp mã. Trung bình quét đọc khoảng nửa bảng: 4 + 0,1·200,5 ≈ **24 ms**.
- Tìm nhị phân trên 400 khối: 255 mã cần tối đa 8 lần đọc, 145 mã cần 9 lần. Trung bình khoảng 7,7 lần đọc, tức ≈ **31,8 ms**.

Vậy ở 400 khối, *tính trung bình thì quét vẫn thắng*. Câu tiêu đề "Tìm nhị phân nhanh hơn quét từ 330 khối" chỉ đúng khi so trường hợp xấu nhất. Đề xuất:
- Đổi tiêu đề lec12-s02-06b thành **"Xấu nhất: tìm nhị phân nhanh hơn quét từ 330 khối"**.
- Thêm một chú thích nhỏ: "trung bình, quét dừng khi gặp mã: 24 ms ở 400 khối".
- Ở lec12-s02-07, đặt dưới phép tính 3 690 ms: *"nếu mọi truy vấn đều cần 9 lần đọc; trung bình ≈ 7,7 lần, vẫn ≈ 3 180 ms > 1 000 ms"*. Kết luận "cả hai không đạt" khi đó đứng vững cả trong trường hợp trung bình, và sinh viên không nhớ nhầm "xấu nhất" thành "luôn luôn".

### Ưu tiên 4. Cho thấy vì sao 25 còn 12 (lec12-s02-06)

Thêm hình nhỏ bên cạnh dãy 400 → … → 1: một hàng 25 ô, ô thứ 13 tô đậm ghi "đọc", 12 ô mỗi bên. Một bên mờ đi, ghi "còn ≤ 12".
- Dưới hình chốt luật: **"sau mỗi lần đọc chưa dừng, còn nhiều nhất ⌊số khối/2⌋"**.
- Gắn nhãn "= cột Trước khi đọc ở ví dụ 76766" vào dãy 4 → 2 → 1, để nối trực tiếp với bảng ở lec12-s02-05.

### Ưu tiên 5. Làm rõ trang cuối (lec12-s02-07)

- Ghi mã dưới mỗi tên trong hình (15151 Mozart, 22222 Einstein, 45565 Katz, 76766 Crick) để sinh viên *thấy* tệp xếp theo mã. Thêm "Mozart > Einstein theo chữ cái" vào nhãn "sang phải".
- Thêm chữ **"chèn 32222 sau đó"** lên mũi tên nét đứt từ "lẽ ra ở đây" sang khối tràn. Ghi rõ: *"ở s02-05b, 'không có' là đúng; sau khi chèn, cùng câu trả lời ấy là sai"*.
- Tách hai câu hỏi thành hai lượt bấm hoặc hai cột:
  - "Đủ nhanh chưa?" Thanh thời gian cùng vạch 10 ms như lec12-s01-04b: 8,2 ms (đích của mạch 1: 2 khối riêng), 36,9 ms, 44 ms.
  - "Có tìm đúng không?" Mozart và khối tràn.
- Kết bằng câu: *"Đích: ≤ 2 lần đọc riêng. Tìm nhị phân cần 9. Cần một khối chỉ đường tới đúng khối dữ liệu."* Câu này nối thẳng sang chỉ mục thưa ở lec12-s03-01.

---

## 4. Góp ý ngắn theo trang

- **lec12-s02-00.** Giữ câu mở. Thay dòng từ khóa bằng hình dự đoán: hai hàng 4 khối, hàng trên có 1 mũi tên định vị rồi đọc liền ("Quét: 4 khối"), hàng dưới có 3 mũi tên riêng tới khối 2, 3, 4 ("Nhị phân: 3 khối"), kèm câu hỏi **"Bên nào xong trước?"** và chưa ghi thời gian. Hình này được giải ở lec12-s02-05.
- **lec12-s02-03.** Xem Ưu tiên 1. Thêm câu hỏi kết trang "20 khối liền hay 2 khối riêng?" (6 ms so với 8,2 ms), để sinh viên tự dùng con số "1 định vị = 40 lần truyền".
- **lec12-s02-04.** Thêm chú giải "mỗi mũi tên đứng = 1 lần định vị". Hiện mũi tên định vị của quét chĩa xuống, còn của tìm nhị phân chĩa lên, trong khi lec12-s02-03 dùng mũi tên chĩa xuống. Nên thống nhất hướng để sinh viên *đếm* được 1 và 3 ngay trên hình trước khi chọn đáp án. Thêm dòng "mỗi ô là ID của một bản ghi".
- **lec12-s02-05.** Giữ bảng mới. Thêm nhãn "quét" và "nhị phân" trước hai dòng b, S. Có thể thêm cột "S tích lũy" (1, 2, 3) vào bảng. Nếu còn chỗ, đặt hai thanh thời gian cùng tỉ lệ 0–13 ms: thanh quét gồm 1 đoạn xanh và 4 đoạn cam; thanh nhị phân gồm 3 cặp xanh–cam.
- **lec12-s02-05b.** Xem Ưu tiên 2. Có thể cho bốn mã hiện lần lượt để lớp đoán trước nhãn "sang trái", "sang phải", "có", "không có".
- **lec12-s02-06.** Xem Ưu tiên 4. Bảng chi phí đã gọn.
- **lec12-s02-06b.** Thêm lời cạnh ngoặc 320·0,1: **"8 lần định vị thêm = 8 × 40 = 320 lần truyền"**. Thêm một dòng đối chiếu ở 4 khối: tiết kiệm 1 lần truyền nhưng tốn thêm 2 × 40 = 80, quét thắng. Hai ví dụ khi đó dùng chung một luật. Kéo trục ngang tới 1 024 (hoặc thêm một đoạn ngắn sau 512) để thấy bậc 41 ms. Tô nhạt vùng 0–329 ghi "quét nhanh hơn". Thêm khung phóng to quanh 328/329/330 (36,8; 36,9 = 36,9; 37 so với 36,9).
- **lec12-s02-07.** Xem Ưu tiên 5.

---

## 5. Đánh giá

Phần kể lại giờ đã đi được gần hết mạch chỉ bằng mặt trang. Bảng ở lec12-s02-05 và ngoặc 320·0,1 ở lec12-s02-06b là hai chỗ biến con số thành lập luận. Còn bốn khoảng trống khiến phần kể lại chưa đầy đủ:
- nhãn "rải rác" gợi sai nguyên nhân của lần định vị (lec12-s02-03);
- không có ví dụ nào cho thấy vùng tìm rỗng (lec12-s02-05b);
- không giải thích được 25 → 12 (lec12-s02-06);
- thiếu bước "chèn 32222" (lec12-s02-07).

Vì phần kể lại còn khoảng trống ở thuật toán và công thức, ba tiêu chí có điều kiện giữ dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

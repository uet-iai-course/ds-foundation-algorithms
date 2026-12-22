# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 11 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (Bài 12)

Tôi đã đọc 11 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Trong `mach.md` không có dấu ⟨bấm k⟩ nào, nghĩa là cả mạch không có trang nào hiện dần theo lượt bấm.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và được đọc theo khối. Mỗi lần nhảy tới một chỗ mới tốn 4 ms, mỗi khối truyền về tốn 0,1 ms. Vì vậy thời gian đọc phụ thuộc chủ yếu vào số lần nhảy, ít phụ thuộc vào số khối.

Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms, tức tối đa 2 lần đọc rời. Đọc cả bảng `takes` (44 ms) hay tìm nhị phân (36,9 ms) đều vượt mức này. Ta cần một cấu trúc (chỉ mục) chỉ ra vài khối phải đọc.

Phần này đi qua các bước sau:
- quy ước chi phí;
- bài toán 1 (một khóa hoặc một khoảng) và công thức thời gian;
- ví dụ 4 khối, trong đó quét lại thắng tìm nhị phân;
- tình huống 400 khối với mốc 10 ms;
- bài toán 2 (nhiều điều kiện, giao tập định danh trước);
- bảng ứng dụng;
- câu hỏi trung tâm.

Phần ý đồ giờ **kể lại được trọn vẹn** từ trang chiếu. Đây là tiến bộ rõ so với bản trước: nhãn "≤ 2 lần đọc rời" và "xấu nhất" trên lec12-s01-04b đã nối được mốc 10 ms với số lần đọc.

### 2. Từng phương pháp

**Quét tuyến tính**
- Ý tưởng: nhảy tới khối đầu một lần rồi đọc liền mọi khối.
- Từng bước: định vị khối 1, đọc lần lượt các khối cho tới khi gặp mã cần tìm (lec12-s01-07, mũi tên dài dưới bốn khối).
- Vì sao giải được: chỉ tốn một lần định vị, mà định vị là phần đắt.
- Khác cách khác: không cần so để biết khối tiếp theo.
- Nhãn "xấu nhất" (lec12-s01-04b) cho thấy 44 ms là khi đọc hết bảng. Tuy vậy, quét có dừng sớm khi gặp khóa chính hay không thì **không rút ra được từ trang chiếu (lec12-s01-04b)**.

**Tìm nhị phân trên khối**
- Ý tưởng: đọc khối giữa, bỏ nửa không chứa khóa.
- Từng bước: đọc khối 2, rồi khối 3, rồi khối 4. Phải so xong một khối mới biết khối kế nằm đâu, nên lần đọc nào cũng phải định vị lại (lec12-s01-08). Điều này giờ thấy rõ trên thanh thời gian, vì định vị và truyền được vẽ xen kẽ.
- Vì sao giải được: số khối đọc giảm theo log.
- Khác quét: đọc ít khối hơn nhưng phải định vị nhiều lần hơn.
- **Không rút ra được từ trang chiếu (lec12-s01-07):**
  - vì sao khối giữa là khối 2;
  - so một khóa với cả một khối bằng cách nào (so với khóa nhỏ nhất và lớn nhất của khối);
  - vì sao sau khối 2 lại sang khối 3.

  Trang tiên quyết lec12-s01-02 chỉ nói "so giữa, bỏ nửa" cho *phần tử*, không nói cho *khối*.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được từ trang: tra cứu đi qua 5 khối rời theo thứ tự gốc, mức 2, mức 3, lá, bản ghi. Khi ba mức trên nằm sẵn trong bộ đệm (bộ đệm đã được định nghĩa trên trang) thì chỉ còn đọc lá và bản ghi, tổng 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao 400 khối cho đúng 4 mức;
  - vì sao mỗi mức chỉ tốn một lần đọc;
  - vì sao ba mức trên vừa bộ đệm;
  - vì sao nó đọc ít hơn tìm nhị phân (5 so với 9). Trang chỉ cho thấy kết quả, không cho thấy lý do.

**Giao tập định danh (bài toán 2, lec12-s01-09)**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi. Giao các tập này trước, rồi chỉ đọc khối chứa phần giao.
- Từng bước: điều kiện Finance cho ô 2 và 9 (Wu, Singh), điều kiện "80 000" cho ô 9 và 12. Phần giao là ô 9, nằm ở khối 3, nên chỉ đọc 1 khối (4,1 ms). Nếu chỉ dùng Finance thì phải đọc khối 1 và khối 3 (8,2 ms). Lưới 12 ô chia 4 khối, có tên dưới từng ô, giúp kể lại được phần này.
- **Không rút ra được từ trang chiếu (lec12-s01-09):**
  - "80 000" là thuộc tính gì (lương, mà là "=" hay "≥");
  - bảng này là bảng giảng viên;
  - mỗi chỉ mục trả tập định danh bằng cách nào;
  - tính giao tốn bao nhiêu phép so, trong khi dòng "Mô hình: khối đọc, phép so" lại nhắc tới phép so.

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10)**
- Mỗi cấu trúc giờ đi kèm một truy vấn mẫu cụ thể, nên biết "dùng vào việc gì".
- Ý tưởng và cách chạy của từng cấu trúc: **không rút ra được từ trang chiếu (lec12-s01-10)**. Ở trang ứng dụng mở đầu thì chấp nhận được.

### 3. Từng công thức chính

- **n_r / f_r = b_r** (lec12-s01-02): số bản ghi chia số bản ghi mỗi khối ra số khối; `takes` có 10 000/25 = 400 khối. Kể lại được. Trang có lược đồ `takes(ID, …, grade)` nhưng tới lec12-s01-04b mới biết đó là bảng đăng ký môn học.
- **⌊log₂ s⌋ + 1** (lec12-s01-02): số lần so tối đa khi mỗi lần bỏ một nửa; dãy 8 → 4 → 2 → 1 cho 4 lần. Kể lại được.
- **b·t_T + S·t_S** (lec12-s01-06): phần (1), màu cam, là số khối truyền nhân 0,1 ms. Phần (2), màu xanh, là số lần định vị nhân 4 ms. Kể lại được.
  - Dòng "Trực quan" cho phép ghép dòng b = 10, S = 1 với "khối liền", và dòng b = 10, S = 10 với "khối rời".
  - Tình huống thật nào phải đọc 10 khối rời thì không rút ra được từ trang chiếu (lec12-s01-06).
- **0,4 + 4 = 4,4 < 12,3 = 0,3 + 12** (lec12-s01-08): quét có 4 khối truyền và 1 lần định vị; tìm nhị phân có 3 khối truyền và 3 lần định vị. Kể lại được, có hai thanh thời gian cùng tỉ lệ đi kèm.
- **1 000/100 = 10 ms** (lec12-s01-04b): ngân sách thời gian cho mỗi truy vấn. Kể lại được.
- **k·(0,1 + 4) với k = 9, 5, 2** (lec12-s01-04b): k lần đọc rời, mỗi lần 4,1 ms.
  - Số 9 có nhãn "9 lần đọc rời" trên hình, nhưng phép tính ⌊log₂ 400⌋ + 1 = 9 không có trên trang; sinh viên phải tự nối với lec12-s01-02.
  - Số 5 thì đếm được trên làn (5 ô), nhưng vì sao cây có 4 mức thì **không rút ra được từ trang chiếu**.
  - Bốn phương trình bên trái không có nhãn, phải dò theo giá trị để biết phương trình nào ứng với làn nào.
- **{2, 9} ∩ {9, 12} = {9}** (lec12-s01-09): phần giao là các bản ghi thỏa cả hai điều kiện. Kể lại được.
  - Hai con số 8,2 ms và 4,1 ms suy được nếu tự đếm khối (khối 1, 3 so với khối 3) rồi nhân 4,1, nhưng phép nhân này không ghi trên trang.
  - Chi phí "phép so" nhắc trong dòng "Mô hình" thì không rút ra được từ trang chiếu (lec12-s01-09).

**Những chỗ cần sửa trước hết** (theo các ô "không rút ra được"):
1. lec12-s01-04b: B+-Tree và số mức 4.
2. lec12-s01-07: các bước tìm nhị phân trên khối.
3. lec12-s01-09: nhãn "lương = 80 000", tên bảng, chi phí phép so.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| lec12-s01-01 | Câu móc "quét 44 ms, hệ cần ≤ 10 ms" | Chưa làm | Trang tiêu đề vẫn chỉ có câu định nghĩa |
| lec12-s01-02 | Bỏ hoặc ghi chú dòng "Hàm băm" | Chưa làm | Vẫn là dòng thừa với mạch này |
| lec12-s01-02 | Nói rõ `takes` là bảng gì | Một phần | Có lược đồ cột, chưa có câu "bảng đăng ký học" |
| lec12-s01-02 | Thêm t_S = 40·t_T | Chưa làm | Tính chất cốt lõi vẫn phải đợi tới lec12-s02-01 |
| lec12-s01-04 / s06-05 | Thống nhất tên mạch | Một phần | lec12-s06-05 ghi "Mở đầu: hai bài toán tra cứu", còn trang Nội dung vẫn chỉ ghi "Mở đầu" |
| lec12-s01-06 | Nhãn "Thời gian đọc = …" | Chưa làm | Công thức vẫn không có vế trái, dù chú thích (1), (2) theo màu rất rõ |
| lec12-s01-06 | Gắn tình huống cho ba dòng số | Chưa làm | Chưa có nhãn "quét cả bảng", "10 khối liền", "10 khối rời" |
| lec12-s01-06 | Hình khối liền / khối rời | Chưa làm | "Trực quan" vẫn chỉ là chữ |
| lec12-s01-07 | Ghi tên bảng | Làm, tốt | Hình có "giảng viên, xếp theo ID" |
| lec12-s01-07 | Ghi chú các bước ①②③ | Chưa làm | Vẫn không thấy vì sao đi khối 2 → 3 → 4 |
| lec12-s01-07 | Nhãn "1 lần định vị" trên đường quét | Chưa làm | |
| lec12-s01-08 | Vẽ xen kẽ định vị / truyền | **Làm, tốt** | Ba lát truyền mỏng nằm sau mỗi đoạn định vị, khớp với câu "so xong mới biết khối kế" |
| lec12-s01-08 | Dòng tổng quát "b_r nhỏ thì quét thắng" | Chưa làm | Cầu nối sang lec12-s01-04b vẫn thiếu |
| lec12-s01-04b | Nhãn "xấu nhất" | Làm | Ghi trên làn quét và làn nhị phân, nhưng chữ "xấu nhất" của làn quét **đè lên chú giải "truyền 0,1 ms"** |
| lec12-s01-04b | Nêu "≤ 2 lần đọc rời" | **Làm, tốt** | Đặt ngay trên vạch 10 ms, biến mốc thời gian thành yêu cầu đếm được |
| lec12-s01-04b | Nhãn nguồn gốc cho 9, 5, 2 trên phương trình | Chưa làm | Phương trình bên trái vẫn không có nhãn |
| lec12-s01-04b | Làn đích "?" thay B+-Tree, hoặc hình cây nhỏ | Chưa làm | B+-Tree vẫn xuất hiện mà không có định nghĩa |
| lec12-s01-04b | Ô "0 ms" ở vùng âm | **Sửa, tốt** | Thành chữ "đệm ô 1–3: 0 ms" |
| lec12-s01-04b | Số 1–5 trong ô | Làm | Nhãn "gốc / mức 2 / mức 3 / lá / bản ghi" vẫn so le hai dòng |
| lec12-s01-04b | Thêm chú giải màu | Làm, tốt | Có ô màu "định vị 4 ms" và "truyền 0,1 ms" |
| lec12-s01-04b | Hiện dần theo lượt bấm | Chưa làm | Không có ⟨bấm⟩ nào |
| lec12-s01-09 | Bảng dữ liệu để kiểm {2, 9}, {9, 12} | Một phần | Có lưới 12 ô, 4 khối, có tên và dấu ✓, nhưng không có cột khoa và lương, nên chưa *kiểm* được |
| lec12-s01-09 | Tên dưới từng ô | **Sửa, tốt** | Chữ xoay nghiêng, đúng ô |
| lec12-s01-09 | Ghi "lương = 80 000" | Chưa làm | Nhãn chỉ ghi "80 000" |
| lec12-s01-09 | Đổi ra mili giây | Làm | 8,2 ms và 4,1 ms, nhưng thiếu phép tính "2·4,1" và "1·4,1" |
| lec12-s01-09 | Thêm hợp và hiệu | Chưa làm | |
| lec12-s01-09 | Câu hỏi bấm-trả-lời | Chưa làm | |
| lec12-s01-10 | Đổi cột "Vai trò" thành truy vấn mẫu | **Làm, tốt** | Cột "Truy vấn" cụ thể, dùng lại ví dụ của mạch (El Said tới Kim, ID = 76766, Finance) |
| lec12-s01-10 | Thêm cột "mạch" | Chưa làm | |
| lec12-s01-05 | Lẫn hai bảng | **Sửa** | Bỏ ID và tên khỏi câu hỏi, nên không còn mâu thuẫn |
| lec12-s01-05 | Lỗi dấu "(" | Sửa | |
| lec12-s01-05 | Biến thành bản đồ lộ trình | Chưa làm | Vẫn là một khung chữ |
| Trang mới | "Hai bảng dùng suốt bài" | Chưa làm | |
| Cuối mạch | Bài tập cuối mạch | Chưa làm | Bài 12.1 được gán cho mạch ở lec12-s06-05 nhưng mạch không có trang bài tập |

**Tóm lại:** khoảng 1/3 số đề xuất đã được thực hiện. Đó chủ yếu là các sửa hình và nhãn: thanh xen kẽ, "xấu nhất", "≤ 2 lần đọc rời", lưới s01-09, bảng ứng dụng theo truy vấn. Những chỗ này làm tốt và tăng rõ khả năng kể lại ý đồ.

Ngược lại, các đề xuất đụng tới *giải thích cơ chế* hầu như chưa làm: các bước tìm nhị phân trên khối, nguồn gốc 4 mức của B+-Tree, nhãn thuộc tính lương, hình khối liền/rời, bài tập. Đây lại chính là những chỗ quyết định "Hiểu trực quan thuật toán".

---

## Vấn đề còn lại theo trang

### lec12-s01-01
- Vẫn nên thêm câu móc: *"Quét `takes`: 44 ms. Hệ cần ≤ 10 ms."*

### lec12-s01-02
- Thêm một dòng ngay dưới t_T, t_S: **"t_S = 40·t_T: một lần định vị bằng 40 khối truyền"**. Toàn bộ kết luận "quét thắng nhị phân" ở lec12-s01-08 dựa trên tỉ lệ này.
- Đổi dòng lược đồ thành "takes(…): bảng đăng ký học, mỗi dòng một lượt sinh viên đăng ký một lớp".
- Dòng "Hàm băm": ghi "(dùng ở mạch 3)" hoặc chuyển đi.

### lec12-s01-06
- Viết "**Thời gian đọc** = b·t_T + S·t_S".
- Ghi nhãn bên trái ba dòng số: "quét cả bảng", "10 khối liền", "10 khối rải rác".
- "Nhận thêm bản ghi" trong đầu vào chưa có hệ quả nào trong mạch. Nên thêm nửa câu "cấu trúc phải vẫn đúng sau khi chèn", hoặc bỏ cụm này.
- **Hình đề xuất** thay câu "Trực quan" chỉ có chữ:
  - Hai hàng ô khối, mỗi hàng 10 ô.
  - Hàng trên: 10 ô liền nhau, một mũi tên xanh "định vị" vào ô đầu, rồi một mũi tên cam dài "truyền 10 khối".
  - Hàng dưới: 10 ô rải rác trên một dải dài, mỗi ô có một mũi tên xanh riêng.
  - Bên phải mỗi hàng là một thanh thời gian cùng tỉ lệ: 5 ms và 41 ms.
  - Hiện dần: hàng trên ở lượt bấm 1, hàng dưới ở lượt bấm 2.

### lec12-s01-07
- Đây vẫn là chỗ "chạy tay" duy nhất của tìm nhị phân trong mạch, nhưng ba mũi tên không kèm lý do. Đề xuất chú thích nhỏ cạnh mỗi mũi tên:
  - ① "[1, 4], giữa = 2; 76766 > 33456 (lớn nhất khối 2) → bỏ khối 1–2"
  - ② "[3, 4], giữa = 3; 76766 > 76543 → bỏ khối 3"
  - ③ "[4, 4]: thấy"

  Hiện dần ①, ② rồi ③. Nếu muốn dành chi tiết cho lec12-s02-03 thì ít nhất ghi "so với khóa lớn nhất của khối".
- Ghi "1 lần định vị, đọc liền" cạnh mũi tên quét.
- Lưới ở lec12-s01-09 chính là bảng này: ô 10 (Crick) có mã 76766 và nằm ở khối 4. Nên thêm tên giảng viên dưới mã ở đây, hoặc thêm mã dưới tên ở lec12-s01-09, để sinh viên thấy cùng một bảng xuyên suốt.

### lec12-s01-08
- Chỉ có nhãn "truyền" ở lát cuối. Nên ghi "truyền" mờ ở cả ba lát, hoặc ghi "3 × (4 + 0,1)".
- Thêm dòng kết: *"Bảng nhỏ: định vị chiếm gần hết, đọc liền thắng. Bảng lớn thì sao? → trang sau."*

### lec12-s01-04b
- **Lỗi dàn trang:** chữ "xấu nhất" của làn quét đè lên "truyền 0,1 ms" ở chú giải góc phải. Nên dời chú giải lên trên trục, hoặc dời "xấu nhất" xuống cạnh "44 ms".
- **Phương trình chưa có nhãn.** Đề xuất viết:
  - quét: 400·0,1 + 4 = 44
  - nhị phân: (⌊log₂ 400⌋ + 1)·4,1 = 9·4,1 = 36,9
  - B+-Tree: (4 mức + 1 bản ghi)·4,1 = 20,5
  - đệm 3 mức: 2·4,1 = 8,2

  Mỗi dòng nên hiện cùng lượt bấm với làn tương ứng.
- **B+-Tree vẫn đến trước định nghĩa.** Nếu giữ hai làn B+-Tree, thêm một hình nhỏ ở góc:
  - một cây 4 tầng, mỗi nút là một khối, nhãn "≈ 20 nhánh mỗi nút";
  - ghi "400 khối → 4 mức (mạch 2)";
  - ba tầng trên tô nền "trong bộ đệm".

  Như vậy sinh viên kể được vì sao có 5 lần đọc và vì sao còn 2.
- Nên nêu rõ truy vấn mẫu: "tìm một dòng `takes` theo khóa chính".
- Làn nhị phân và làn B+-Tree vẽ toàn màu xanh, trong khi theo chú giải xanh chỉ là định vị. Nên thêm lát cam mỏng cuối mỗi ô cho khớp với lec12-s01-08.
- Nhãn "gốc / mức 2 / mức 3 / lá / bản ghi" so le hai dòng. Nên đặt chú giải một hàng "1 gốc · 2 mức 2 · 3 mức 3 · 4 lá · 5 bản ghi".
- **Hiện dần:** vạch 10 ms và nhãn "≤ 2 lần đọc rời" → làn quét → làn nhị phân → làn B+-Tree đệm rỗng → làn đệm 3 mức.

### lec12-s01-09
- Ghi "**lương = 80 000**" ở nhãn hàng và dưới dấu ngoặc. Ghi "bảng giảng viên, 12 bản ghi, 4 khối" ở đầu hình.
- Thêm hai hàng nhỏ dưới tên: khoa (Comp. Sci., Finance, Music, …) và lương (65, 90, 40, …, theo lec12-s07-06). Khi đó sinh viên tự *kiểm* được các dấu ✓.
- Viết phép tính dưới hình: "riêng Finance: đọc khối 1, 3: 2·4,1 = 8,2 ms" và "giao trước: khối 3: 1·4,1 = 4,1 ms".
- Dòng "Mô hình: khối đọc, phép so": hoặc thêm một ví dụ đếm phép so ("giao hai tập 2 phần tử: tối đa 3 phép so, trong bộ nhớ, không tốn đọc đĩa"), hoặc bỏ "phép so" để không hứa điều trang không làm.
- Đầu vào nêu "và, hoặc, không" nhưng chỉ minh họa "và". Thêm hai dòng: {2, 9} ∪ {9, 12} = {2, 9, 12}; {2, 9} ∖ {9, 12} = {2}.
- Đề xuất tách đôi trang theo khuôn của bài toán 1:
  - (a) bài toán và bảng dữ liệu, kèm câu hỏi "lọc sau hay giao trước: đọc mấy khối?";
  - (b) lời giải, lưới hiện dần (hàng Finance → hàng lương → ô 9 → khối 3).

### lec12-s01-10
- Thêm cột "Học ở" (mạch 2, 3, 4, 5).
- "2 trong 3 từ khóa" và "đếm bản ghi thỏa" còn mơ hồ. Nên đổi thành "trang có ít nhất 2 trong 3 từ data, clean, base" và "đếm giảng viên Comp. Sci. hoặc Physics, lương ≥ 80 000", là các ví dụ của mạch 5.

### lec12-s01-05
- Câu hỏi đã gọn và đúng. Nên lượng hóa "vài khối" thành "≤ 2 lần đọc rời (10 ms)".
- Vẫn đề xuất biến trang này thành **bản đồ lộ trình**: ba hàng (một khóa / khoảng / nhiều điều kiện), mỗi hàng có bốn cột:
  - cách hiện có (quét 44, nhị phân 36,9, lọc sau 8,2);
  - đích (≤ 10 ms);
  - mạch giải quyết (2–3; 2; 4–5);
  - và một ô "?" sẽ được lấp ở lec12-s06-01.

  Hiện dần từng hàng.

---

## Đối chiếu trình tự NT-DSFA-14

Đây là mạch mở đầu, không có thuật toán chính của riêng nó. Quét và tìm nhị phân đóng vai thuật toán phụ, dùng làm mốc so sánh. Các chỗ lệch:

1. **Bài toán 1 → ví dụ → ứng dụng:** lec12-s01-06 → s01-07/08 → s01-04b đúng thứ tự. Tuy vậy, trang ứng dụng (s01-04b) dùng B+-Tree khi chưa có định nghĩa hay ý tưởng nào, tức tham chiếu tới trước.
2. **Tính chất của bài toán:** tính chất "định vị đắt gấp 40 lần truyền" chỉ ngầm trong số liệu và chỉ được phát biểu ở lec12-s02-01. Nên có một dòng phát biểu ở lec12-s01-02 hoặc s01-08.
3. **Thuật toán phụ (quét, tìm nhị phân) chưa đi đủ vòng rút gọn:**
   - Ý tưởng: có cho phần tử (lec12-s01-02), chưa có cho khối.
   - Mã giả: không có trong mạch. Mã giả nằm ở lec12-s02-02, và trang lec12-s01-02 không trỏ tới đó.
   - Chạy tay: lec12-s01-07 có mũi tên nhưng không có trạng thái [lo, hi] và không hiện dần.
   - Độ phức tạp: có, gồm ⌊log₂ b_r⌋ + 1 lần đọc rời và "xấu nhất". Chưa nói tới tốt nhất và trung bình: quét khóa chính trung bình khoảng 200 khối, tức 24 ms, nhanh hơn 36,9 ms.

   Đề xuất tối thiểu: ghi "mã giả QUÉT, TÌM-NHỊ-PHÂN-KHỐI: lec12-s02-02" ở lec12-s01-02.
4. **Bài toán 2 (lec12-s01-09):** bài toán và ví dụ dồn chung một trang. Không có cặp câu hỏi/lời giải như bài toán 1. Ứng dụng riêng của nó bị gộp vào bảng chung lec12-s01-10. Hai bài toán vì vậy vẫn không đi cùng khuôn.
5. **Số liệu và hình hiện dần theo lượt bấm:** không có ở trang nào của mạch. Mọi hình phức tạp (lec12-s01-04b có 4 làn, lec12-s01-09 có lưới 2 hàng) đều hiện cùng lúc.
6. **Câu hỏi trung tâm đặt ở cuối (lec12-s01-05)**, sau cả hai bài toán. Vai trò "câu hỏi khép mạch, mở các mạch sau" chấp nhận được. Nhưng đầu mạch thiếu câu móc, nên sinh viên gặp quy ước và công thức trước khi biết đích 10 ms.
7. **Không có bài tập cuối mạch.** lec12-s06-05 gán bài 12.1 cho mạch này nhưng mạch không có trang bài tập. Đề xuất (như lần trước):
   - Câu hỏi (a): "Với t_S = 4 ms, t_T = 0,1 ms, tìm b_r nhỏ nhất để tìm nhị phân (xấu nhất) nhanh hơn quét (xấu nhất)." Đáp án: b_r = 330.
   - Câu hỏi (b): "So với quét trung bình trên `takes`, cách nào nhanh hơn?" Đáp án: quét 24 ms so với 36,9 ms.
8. **Lặp với mạch 2:** ví dụ 76766 (4,4 so với 12,3) xuất hiện lại gần nguyên vẹn ở lec12-s02-03. Nên phân vai rõ: mạch 1 dùng ví dụ để đo chi phí, mạch 2 dùng để chạy tay. lec12-s02-03 nên trỏ ngược "đã thấy ở lec12-s01-08".

---

## Ưu tiên sửa

1. **lec12-s01-04b:**
   - hình cây nhỏ "4 mức, mỗi nút 1 khối, 3 mức trên trong đệm";
   - nhãn nguồn gốc 9, 5, 2 trên các phương trình;
   - sửa chữ "xấu nhất" đè chú giải;
   - hiện dần từng làn.
2. **lec12-s01-07:** chú thích [lo, hi], khối giữa, phép so Kmax cho ①②③, hiện dần.
3. **lec12-s01-09:**
   - nhãn "lương = 80 000" và tên bảng;
   - hai hàng khoa và lương để tự kiểm;
   - phép tính 2·4,1 và 1·4,1;
   - tách thành câu hỏi / lời giải.
4. **lec12-s01-06:** hình khối liền / khối rời và nhãn ba dòng số.
5. **lec12-s01-02:** dòng t_S = 40·t_T, câu mô tả `takes`, trỏ tới mã giả ở lec12-s02-02.
6. **Cuối mạch:** trang bài tập 12.1 và bản đồ lộ trình ở lec12-s01-05.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

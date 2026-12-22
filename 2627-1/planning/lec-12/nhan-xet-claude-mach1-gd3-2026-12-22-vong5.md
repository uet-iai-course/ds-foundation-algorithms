# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 11 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã xem lần lượt 11 ảnh trong `trang/` và đọc `mach.md`, `nhan-xet-truoc.md`, `cac-mach-khac.md`.

**Kết luận chính: tôi không thấy thay đổi nào so với bản mà nhận xét trước đã chấm.**
- Hai sửa ghi nhận ở vòng trước vẫn còn và vẫn tốt: nhãn [1, 4] / [3, 4] / [4, 4] ở lec12-s01-07, và hàng nhãn ngang "1: gốc … 5: bản ghi" ở lec12-s01-04b.
- Các đề xuất còn mở (khoảng 25 mục) không mục nào được thực hiện thêm. Chữ, công thức và hình của cả 11 trang khớp với mô tả hiện trạng trong `nhan-xet-truoc.md`.
- `mach.md` vẫn không có dấu ⟨bấm k⟩ nào.

Nếu tác giả đã sửa thật, có thể ảnh chụp hoặc `mach.md` chưa được tạo lại từ bản mới. Nên kiểm điều này trước khi đọc tiếp.

Vòng này tôi cũng tìm thấy hai vấn đề mà nhận xét trước bỏ sót, cả hai ở lec12-s01-09 và lec12-s01-04b (xem mục "Vấn đề mới phát hiện").

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và được đọc theo khối. Nhảy tới một chỗ mới (định vị) mất 4 ms, còn truyền một khối chỉ mất 0,1 ms. Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms, tức khoảng 2 lần đọc rời. Quét bảng `takes` mất 44 ms, tìm nhị phân mất 36,9 ms, cả hai đều quá chậm. Vì vậy cần một chỉ mục chỉ ra vài khối phải đọc, cho một khóa, một khoảng hay nhiều điều kiện.

Phần này đi theo thứ tự: mô hình chi phí → bài toán 1 (tìm theo khóa) → ví dụ 4 khối, nơi quét lại thắng → tình huống 400 khối với mốc 10 ms → bài toán 2 (nhiều điều kiện) → bảng ứng dụng → câu hỏi trung tâm.

Ý đồ **kể lại được**, nhưng phải tới trang thứ 8 (lec12-s01-04b) mới biết đích 10 ms. Bốn trang đầu (lec12-s01-01 → s01-04) chưa nói vì sao cần học phần này.

### 2. Từng phương pháp

**Quét tuyến tính (lec12-s01-07, s01-08, s01-04b)**
- Ý tưởng: định vị một lần ở khối đầu, rồi đọc liền các khối sau.
- Từng bước: nhảy tới khối 1, đọc khối 1, 2, 3, 4 liên tiếp cho tới khi gặp 76766.
- Vì sao giải được: chỉ tốn một lần định vị, mà định vị là phần đắt.
- Khác tìm nhị phân: không cần đọc xong một khối mới biết khối kế.
- Quét có dừng sớm không, và trung bình tốn bao nhiêu khi bảng xếp theo khóa chính: **không rút ra được từ trang chiếu (lec12-s01-04b)**. Trang chỉ ghi "xấu nhất".

**Tìm nhị phân trên khối (lec12-s01-07, s01-08)**
- Ý tưởng: đọc khối giữa, bỏ nửa không thể chứa mã.
- Từng bước, theo nhãn: đoạn [1, 4], giữa là 2 → đoạn [3, 4], giữa là 3 → đoạn [4, 4], đọc khối 4 thì thấy. Mỗi lần phải so xong mới biết khối kế, nên mỗi lần đọc phải định vị lại. Thanh thời gian ở lec12-s01-08 cho thấy rõ ba đoạn định vị.
- Vì sao giải được: số khối phải đọc giảm theo log.
- Khác quét: đọc ít khối hơn nhưng định vị nhiều lần hơn.
- **Không rút ra được từ trang chiếu (lec12-s01-07):**
  - *vì sao* bỏ bên trái: phép so "76766 > 33456, khóa lớn nhất khối 2" không có trên trang;
  - vì sao "giữa" của [1, 4] là 2 (làm tròn xuống);
  - lec12-s01-02 chỉ dạy tìm nhị phân trên *phần tử* ("so giữa"). Việc chuyển sang so với *khoảng khóa của khối* thì trang không nói.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được: 5 lần đọc rời (gốc, mức 2, mức 3, lá, bản ghi). Khi 3 mức trên ở bộ đệm thì còn 2 lần, 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao bảng 400 khối cho cây 4 mức (số 4 trong "4+1");
  - vì sao mỗi mức chỉ tốn một khối;
  - vì sao 3 mức trên vừa bộ đệm;
  - vì sao cây (5 lần) đọc ít hơn nhị phân (9 lần).

**Giao tập định danh trước, so với "riêng Finance" (lec12-s01-09)**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi; giao các tập trước, rồi chỉ đọc khối chứa phần giao.
- Từng bước:
  - hàng "khoa = Finance" đánh dấu ô 2 (Wu) và ô 9 (Singh);
  - hàng "lương = 80 000" đánh dấu ô 9 và ô 12 (Kim);
  - phần giao là ô 9, nằm ở khối 3, nên chỉ đọc 1 khối, 4,1 ms.
- Vì sao giải được: bỏ qua khối chứa bản ghi chỉ thỏa một điều kiện.
- **Không rút ra được từ trang chiếu (lec12-s01-09):**
  - "riêng Finance" làm gì (đọc khối 1, 3 rồi kiểm lương tại chỗ?);
  - đọc tập định danh {2, 9}, {9, 12} có tốn lần đọc nào không;
  - "phép so" trong dòng Mô hình được đếm ở đâu;
  - "hoặc", "không" chạy thế nào;
  - đầu ra là "định danh thỏa", vậy vì sao còn tính chi phí đọc khối 3.

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10):** chỉ biết mỗi cấu trúc dùng cho truy vấn nào. Ở trang ứng dụng mở đầu thì vậy là chấp nhận được.

### 3. Từng công thức chính

- **n_r / f_r = b_r** (lec12-s01-02): số bản ghi chia số bản ghi mỗi khối ra số khối, 10 000/25 = 400. Kể lại được. Nhưng `takes` là gì thì phải tới lec12-s01-04b mới biết.
- **⌊log₂ s⌋ + 1** (lec12-s01-02): số lần so tối đa khi mỗi lần bỏ một nửa, 8 → 4 → 2 → 1. Kể lại được.
- **b·t_T + S·t_S** (lec12-s01-06): phần cam là số khối truyền nhân 0,1 ms, phần lam là số lần định vị nhân 4 ms. Kể lại được. Còn thiếu:
  - dòng "b = 10, S = 10" ứng với tình huống thật nào: **không rút ra được từ trang chiếu (lec12-s01-06)**;
  - đơn vị "0,1 + 4 = 4,1 ms = một lần đọc rời" dùng suốt mạch nhưng chưa được đặt tên.
- **4,4 < 12,3** (lec12-s01-08): quét 4 khối truyền và 1 lần định vị; nhị phân 3 khối và 3 lần định vị. Kể lại được, có thanh thời gian cùng tỉ lệ.
- **1 000/100 = 10 ms** (lec12-s01-04b): ngân sách mỗi truy vấn. Kể lại được.
- **k·(0,1 + 4), với k = 9, 5, 2** (lec12-s01-04b):
  - 9 = ⌊log₂ 400⌋ + 1: kể được;
  - 2 = 5 − 3: kể được;
  - số 4 trong 5 = 4 + 1: **không rút ra được từ trang chiếu (lec12-s01-04b)**;
  - các dòng phương trình không ghi tên phương pháp, phải dò tổng sang hình.
- **{2, 9} ∩ {9, 12} = {9}; 2·4,1 và 1·4,1** (lec12-s01-09): kể được "số khối rời × 4,1". Nhưng vì sao chi phí chỉ đếm khối bản ghi mà không đếm việc đọc hai tập định danh: **không rút ra được từ trang chiếu (lec12-s01-09)**.

**Sửa trước hết, theo các chỗ "không rút ra được":**
1. lec12-s01-04b: nguồn gốc số 4, cơ chế "mỗi mức một khối".
2. lec12-s01-07: phép so với khoảng khóa của khối giữa.
3. lec12-s01-09: nghĩa của "riêng Finance", giả thiết chi phí, "hoặc"/"không".

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Hiện trạng |
|---|---|---|
| lec12-s01-04b | Ngoặc "4 mức + 1 bản ghi"; hình cây nhỏ | Chưa làm |
| lec12-s01-04b | Tên phương pháp ở từng dòng phương trình | Chưa làm |
| lec12-s01-04b | Truy vấn mẫu; hiện dần từng làn | Chưa làm |
| lec12-s01-04b | Lùi "8,2 ms" khỏi viền ô; "trung bình ≈ 24 ms" cho quét | Chưa làm |
| lec12-s01-07 | Phép so với khóa cuối khối giữa; làm mờ khối bị bỏ; hiện dần | Chưa làm |
| lec12-s01-07 | "1 lần định vị" cạnh mũi tên quét; tên giảng viên dưới mã | Chưa làm |
| lec12-s01-08 | Câu nối "bảng 400 khối thì sao?"; nhãn truyền ở cả ba lát | Chưa làm |
| lec12-s01-09 | "riêng Finance" → "lọc sau"; ngoặc "lương = 80 000"; xử lý "phép so"; hợp, hiệu; tách câu hỏi/lời giải | Chưa làm |
| lec12-s01-06 | "Thời gian đọc ="; nhãn ba dòng; hình khối liền/rời | Chưa làm |
| lec12-s01-02 | t_S = 40·t_T; "một lần đọc rời = 4,1 ms"; mô tả `takes`; dòng "Hàm băm"; trỏ tới mã giả | Chưa làm |
| lec12-s01-01 | Câu móc 44 ms / 10 ms | Chưa làm |
| lec12-s01-10 | Cột "Học ở mạch"; truy vấn cụ thể | Chưa làm |
| lec12-s01-05 | Lượng hóa "vài khối"; bản đồ lộ trình | Chưa làm |
| Cuối mạch | Trang bài tập 12.1 | Chưa làm |
| Toàn mạch | Hiện dần theo lượt bấm | Chưa làm |

**Tóm lại:** vòng này không thực hiện đề xuất mới nào. Vì vậy điểm giữ nguyên ở các tiêu chí không bị ảnh hưởng bởi hai vấn đề mới.

---

## Vấn đề mới phát hiện

### A. lec12-s01-09: giả thiết chi phí lệch với mạch 4

lec12-s01-09 chỉ đếm khối bản ghi: "riêng Finance" 8,2 ms so với "giao trước" 4,1 ms. Nhưng lec12-s04-00b lại đếm cả việc đọc tập định danh: lọc sau = L₁ + khối bản ghi; giao trước = L₁ + L₂ + khối bản ghi.

Áp đúng cách đếm đó vào ví dụ của lec12-s01-09:
- lọc sau = L₁ + khối 1 + khối 3 = 3·4,1 = 12,3 ms;
- giao trước = L₁ + L₂ + khối 3 = 3·4,1 = 12,3 ms;
- tức là **hòa**, không phải hơn gấp đôi.

Sinh viên đối chiếu hai trang sẽ thấy mâu thuẫn. Nên chọn một trong hai cách sửa:
- ghi rõ dưới hai dòng chi phí: "chưa kể đọc tập định danh (giả sử đã ở bộ đệm, như lec12-s01-04b)";
- hoặc tính đủ như lec12-s04-00b và để hòa. Kết quả hòa này là chất liệu tốt cho mục tiêu 5 ("nêu giả thiết làm nó hỏng"): trên bảng nhỏ, giao trước chưa chắc thắng.

lec12-s06-01b đang dùng con số 4,1 ms cho truy vấn này, nên chú thích giả thiết cần nhất quán ở cả hai trang.

### B. lec12-s01-09: đầu ra không khớp chi phí

"Đầu ra: định danh thỏa" nhưng chi phí lại tính việc đọc khối 3. lec12-s04-00 phát biểu đúng hơn: "tìm bản ghi thỏa mọi điều kiện, đọc ít khối nhất". Nên đổi đầu ra thành "**bản ghi** thỏa; đọc ít khối nhất".

### C. lec12-s01-04b: nhãn "8,2 ms" bị vạch 10 ms cắt qua

Ô viền đậm kết thúc ngay trước vạch 10 ms, và chữ "8,2 ms" bắt đầu đúng chỗ vạch chạy qua. Nhìn lướt, con số như nằm *trên* mốc 10, trong khi thông điệp chính của trang là "nằm dưới 10".

Cách sửa: đặt "8,2 ms" vào trong làn, bên trái vạch, ví dụ ngay sau ô 5 rồi rút ngắn nhãn "đệm ô 1–3: 0 ms" xuống dòng dưới. Hoặc đặt nhãn sau vạch với một khoảng trống rõ.

---

## Vấn đề còn lại theo trang (giữ từ vòng trước, viết gọn để dễ làm)

- **lec12-s01-01:** thêm một dòng: *"Quét bảng đăng ký học: 44 ms. Hệ cần ≤ 10 ms mỗi truy vấn."*
- **lec12-s01-02:**
  - dưới t_T, t_S ghi "t_S = 40·t_T; một lần đọc rời = 4,1 ms";
  - mô tả `takes` bằng lời: "mỗi dòng là một lần sinh viên đăng ký một lớp";
  - dòng "Hàm băm": ghi "(mạch 3)" hoặc bỏ;
  - thêm dòng nối "nhị phân trên khối: so v với khóa nhỏ nhất, lớn nhất của khối giữa".
- **lec12-s01-06:**
  - viết vế trái "Thời gian đọc =";
  - nhãn ba dòng số: "quét cả `takes`" / "10 khối liền" / "10 khối rải rác, như lọc sau ở lec12-s01-09";
  - **hình đề xuất** thay câu "Trực quan" chỉ có chữ:
    - hàng trên: 10 ô liền, một mũi tên lam "định vị", thanh 5 ms;
    - hàng dưới: 10 ô rải rác, mỗi ô một mũi tên lam, thanh 41 ms;
    - hai thanh cùng tỉ lệ, hiện ở bấm 1 và bấm 2;
    - có thể dùng lại kiểu vẽ ở lec12-s02-01.
- **lec12-s01-07:**
  - dưới mỗi nhãn ghi lý do: ① "76766 > 33456 (cuối khối 2) → bỏ 1–2"; ② "76766 > 76543 → bỏ 3"; ③ "76766 ∈ [76766, 98345] → thấy";
  - làm mờ khối bị bỏ, hiện dần ①②③;
  - ghi "1 lần định vị, đọc liền 4 khối" cạnh mũi tên dài của quét;
  - ghi tên mờ dưới mã (76766: Crick) để nhận ra cùng bảng với lec12-s01-09.
- **lec12-s01-08:**
  - ghi "3 × (4 + 0,1)" cạnh thanh nhị phân;
  - thêm câu nối *"Bảng 4 khối: định vị chiếm gần hết, đọc liền thắng. Bảng 400 khối thì sao?"*
- **lec12-s01-04b:**
  - ngoặc "4 mức + 1 bản ghi";
  - hình cây nhỏ ở góc dưới phải, gồm:
    - 4 tầng, mỗi nút là một khối;
    - một mũi tên đậm đi xuống, mỗi tầng một nút;
    - 3 tầng trên tô nền "trong bộ đệm";
    - dòng "10 000 khóa, ~20 nhánh → 4 mức (lec12-s02-15)";
  - tên phương pháp bên trái từng dòng phương trình, cùng màu với làn;
  - hiện dần: vạch 10 ms → quét → nhị phân → đệm rỗng → đệm 3 mức;
  - "trung bình ≈ 200 khối ≈ 24 ms" cạnh "xấu nhất" của làn quét.
- **lec12-s01-09:**
  - "riêng Finance" → "**lọc sau**: đọc khối 1, 3 rồi kiểm lương", đúng chữ ở lec12-s04-00b;
  - ngoặc "80 000" → "lương = 80 000";
  - "phép so": thêm "giao trong bộ nhớ: ≤ 3 phép so" hoặc bỏ chữ này;
  - thêm hợp {2, 9, 12} → khối 1, 3, 4 và hiệu {2} → khối 1;
  - tách thành trang câu hỏi và trang lời giải, giống khuôn lec12-s01-07/08;
  - sửa mục A, B ở trên.
- **lec12-s01-10:**
  - thêm cột "Học ở" (mạch 2, 3, 4, 5);
  - làm cụ thể truy vấn: "đếm giảng viên Comp. Sci. hoặc Physics, lương ≥ 80 000"; "trang có ≥ 2 trong 3 từ data, clean, base".
- **lec12-s01-05:**
  - "vài khối" → "≤ 2 lần đọc rời (10 ms)";
  - chuyển khung chữ thành bản đồ lộ trình, mỗi hàng hiện ở một lượt bấm:
    - hàng: một khóa / khoảng / nhiều điều kiện;
    - cột: hiện có / đích / mạch giải.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là mở đầu. Quét và tìm nhị phân là thuật toán phụ (mốc so sánh), nên chỉ cần vòng rút gọn. Các chỗ lệch:

1. **Thiếu móc trước bài toán** (lec12-s01-01 → s01-04): tiên quyết, mục tiêu, nội dung đi trước lý do cần học.
2. **Bài toán 1 → ví dụ → ứng dụng** (s01-06 → s01-07/08 → s01-04b) đúng thứ tự, nhưng có hai lệch:
   - lec12-s01-04b dùng B+-Tree trước khi có ý tưởng, mà không trỏ tới mạch 2;
   - thiếu câu nối ở lec12-s01-08.
3. **Tính chất của bài toán:**
   - "định vị đắt gấp 40 lần truyền" chỉ ngầm trong số liệu (tới lec12-s02-01 mới phát biểu);
   - "khối liền / khối rời" (lec12-s01-06) chỉ có chữ, không có hình.
4. **Vòng rút gọn của quét và nhị phân:**
   - ý tưởng trên khối chưa phát biểu;
   - mã giả không có, cũng không trỏ tới lec12-s02-02;
   - chạy tay (lec12-s01-07) **đi trước mã giả một mạch**, ngược trình tự "mã giả rồi chạy tay ngay sau". Nên phân vai: lec12-s01-07 là câu hỏi *đo chi phí*, ghi "(mã giả, chạy tay đủ: lec12-s02-02, s02-03)"; lec12-s02-03 trỏ ngược lại;
   - độ phức tạp mới có xấu nhất, thiếu tốt nhất (1 lần đọc rời) và trung bình (quét ≈ 24 ms).
5. **Bài toán 2 (lec12-s01-09):**
   - bài toán và ví dụ dồn một trang, không có cặp câu hỏi/lời giải;
   - ứng dụng bị gộp vào bảng chung;
   - "hoặc", "không" không có ví dụ;
   - giả thiết chi phí lệch với lec12-s04-00b (mục A).
6. **Hiện dần theo lượt bấm:** không trang nào có. Ba hình nhiều lớp (lec12-s01-07, s01-04b, s01-09) hiện cùng lúc.
7. **Không có bài tập cuối mạch**, dù lec12-s06-05 gán bài 12.1 cho "Mở đầu". Đề xuất một trang gồm:
   - (a) b_r nhỏ nhất để nhị phân (xấu nhất) nhanh hơn quét (xấu nhất); đáp án 330;
   - (b) quét trung bình theo khóa chính so với nhị phân; đáp án ≈ 24 < 36,9 ms;
   - (c) "Finance **hoặc** lương = 80 000", giao trước đọc mấy khối; đáp án khối 1, 3, 4, 12,3 ms.

---

## Ưu tiên sửa (mỗi mục chỉ vài dòng chữ, làm được ngay)

1. **lec12-s01-04b:**
   - ngoặc "4 mức + 1 bản ghi" và dòng "mỗi nút 1 khối, ~20 nhánh: 10 000 khóa → 4 mức (lec12-s02-15)";
   - tên phương pháp ở từng phương trình;
   - dời "8,2 ms" khỏi vạch 10 ms;
   - sau đó mới vẽ hình cây và thêm hiện dần.
2. **lec12-s01-07:** ba dòng phép so dưới ①②③, rồi làm mờ khối bị bỏ và hiện dần.
3. **lec12-s01-09:**
   - đổi "riêng Finance" → "lọc sau";
   - ghi giả thiết "chưa kể đọc tập định danh" (hoặc tính đủ như lec12-s04-00b);
   - đổi đầu ra thành "bản ghi thỏa";
   - đổi ngoặc thành "lương = 80 000".
4. **lec12-s01-02, s01-06:** đặt tên "một lần đọc rời = 4,1 ms", nhãn ba dòng số, hình khối liền/rời.
5. **Đầu và cuối mạch:** câu móc ở lec12-s01-01, lượng hóa ở lec12-s01-05, trang bài tập 12.1.

---

## Chấm điểm

Mặt trang không đổi so với vòng trước. Ô "không rút ra được từ trang chiếu" vẫn còn ở lec12-s01-04b, s01-07, s01-09, nên "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể lên 9. Ý 3 cũng chưa đầy đủ (số 4 ở lec12-s01-04b, giả thiết chi phí ở lec12-s01-09), nên "Liên kết ví dụ–toán" chưa thể lên 9. Tiêu chí này giảm 0,5 vì phát hiện cách tính chi phí ở lec12-s01-09 lệch với lec12-s04-00b.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

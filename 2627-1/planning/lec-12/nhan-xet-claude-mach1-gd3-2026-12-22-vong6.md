# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 11 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Kết luận chính:** vòng này chỉ có **một trang được sửa là lec12-s01-09**. Bốn ý ở trang này đã được làm, gồm cả hai vấn đề mới A và B mà nhận xét trước nêu. Mười trang còn lại không đổi so với mô tả trong `nhan-xet-truoc.md`. `mach.md` vẫn không có dấu ⟨bấm k⟩ nào, nên cả mạch vẫn chưa có trang nào hiện dần theo lượt bấm. Lỗi nhãn "8,2 ms" bị vạch 10 ms cắt ngang ở lec12-s01-04b (vấn đề C) vẫn còn.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và được đọc theo khối. Mỗi lần nhảy tới một chỗ mới (định vị) mất 4 ms, còn truyền một khối chỉ mất 0,1 ms. Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms, tức khoảng 2 lần đọc rời. Quét bảng `takes` mất 44 ms, tìm nhị phân mất 36,9 ms, cả hai đều quá chậm. Vì vậy cần chỉ mục: một cấu trúc chỉ ra vài khối cần đọc, cho một khóa, một khoảng hay nhiều điều kiện.

Phần này đi theo thứ tự: mô hình chi phí (lec12-s01-02, s01-06) → ví dụ 4 khối, nơi quét lại thắng (s01-07/08) → tình huống 400 khối với mốc 10 ms (s01-04b) → bài toán nhiều điều kiện (s01-09) → bảng ứng dụng (s01-10) → câu hỏi trung tâm (s01-05).

Ý đồ **kể lại được**. Nhưng phải tới trang thứ 8 (lec12-s01-04b) sinh viên mới biết đích 10 ms. Bốn trang đầu (lec12-s01-01 → s01-04) chưa nói vì sao cần học phần này.

### 2. Từng phương pháp

**Quét tuyến tính (lec12-s01-07, s01-08, s01-04b)**
- Ý tưởng: định vị một lần ở khối đầu, rồi đọc liền các khối sau.
- Từng bước: nhảy tới khối 1, rồi đọc khối 1, 2, 3, 4 liên tiếp (mũi tên dài dưới bốn khối).
- Vì sao giải được: chỉ tốn một lần định vị, mà định vị là phần đắt.
- Khác tìm nhị phân: không phải đọc xong một khối mới biết khối kế.
- Quét có dừng khi gặp khóa không, và trung bình tốn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s01-04b, s01-07)**. Trang chỉ ghi "xấu nhất", và mũi tên quét chạy hết bốn khối.

**Tìm nhị phân trên khối (lec12-s01-07, s01-08)**
- Ý tưởng: đọc khối giữa, bỏ nửa không thể chứa mã.
- Từng bước: đoạn [1, 4], giữa là 2 → đoạn [3, 4], giữa là 3 → đoạn [4, 4], đọc khối 4 thì thấy. Mỗi lần phải so xong mới biết khối kế, nên mỗi lần đọc phải định vị lại. Thanh thời gian ở lec12-s01-08 cho thấy rõ ba đoạn định vị.
- Vì sao giải được: số khối phải đọc chỉ tăng theo log.
- Khác quét: đọc ít khối hơn nhưng định vị nhiều lần hơn.
- **Không rút ra được từ trang chiếu (lec12-s01-07):**
  - vì sao sau khối 2 lại bỏ bên trái: phép so "76766 > 33456, khóa lớn nhất khối 2" không có trên trang;
  - vì sao "giữa" của [1, 4] là 2 (làm tròn xuống);
  - lec12-s01-02 chỉ dạy "so giữa, bỏ nửa" trên *phần tử*, không nói cách so với *khoảng khóa của một khối*.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được: 5 lần đọc rời (gốc, mức 2, mức 3, lá, bản ghi). Khi 3 mức trên nằm trong bộ đệm thì còn 2 lần, 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao bảng 400 khối cho cây 4 mức (số 4 trong "4+1");
  - vì sao mỗi mức chỉ tốn một khối;
  - vì sao 3 mức trên vừa bộ đệm;
  - vì sao cây (5 lần đọc) ít hơn nhị phân (9 lần).

**Lọc sau và giao trước (lec12-s01-09), phần vừa sửa**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi. *Giao trước* lấy phần chung rồi chỉ đọc khối chứa phần chung. *Lọc sau* đọc mọi khối của điều kiện thứ nhất rồi kiểm điều kiện thứ hai.
- Từng bước:
  - hàng "khoa = Finance" đánh dấu ô 2 (Wu) và ô 9 (Singh);
  - hàng "lương = 80 000" đánh dấu ô 9 và ô 12 (Kim);
  - giao trước: phần chung là ô 9, nằm ở khối 3, nên đọc 1 khối, 4,1 ms;
  - lọc sau: 2·4,1 ms. Tôi *suy* ra đó là khối 1 và khối 3 (chứa ô 2 và ô 9), nhưng trang không ghi số khối, cũng không ghi "rồi kiểm lương".
- Vì sao giải được: bỏ qua khối chỉ chứa bản ghi thỏa một điều kiện.
- So với bản trước, giờ đã kể được nhờ hai nhãn "lọc sau / giao trước" và đầu ra "bản ghi thỏa". Còn lại:
  - đọc tập định danh tốn bao nhiêu: trang chỉ ghi "chưa kể đọc danh sách", không nói bao nhiêu. Sinh viên cũng không biết "danh sách" có phải là "tập định danh" ở dòng Đầu vào hay không. **Không rút ra được từ trang chiếu (lec12-s01-09).**
  - "phép so" trong dòng "Mô hình" được đếm ở đâu: **không rút ra được từ trang chiếu (lec12-s01-09)**.
  - "hoặc", "không" chạy thế nào: **không rút ra được từ trang chiếu (lec12-s01-09)**.

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10):** chỉ biết mỗi cấu trúc dùng cho truy vấn nào. Với một trang ứng dụng ở phần mở đầu thì vậy là chấp nhận được.

### 3. Từng công thức chính

- **n_r / f_r = b_r** (lec12-s01-02): số bản ghi chia số bản ghi mỗi khối ra số khối, 10 000/25 = 400. Kể lại được. Nhưng `takes` chứa gì thì không trang nào nói bằng lời.
- **⌊log₂ s⌋ + 1** (lec12-s01-02): số lần so tối đa khi mỗi lần bỏ một nửa, 8 → 4 → 2 → 1. Kể lại được.
- **b·t_T + S·t_S** (lec12-s01-06): phần cam là số khối truyền nhân 0,1 ms, phần lam là số lần định vị nhân 4 ms. Kể lại được. Còn thiếu:
  - dòng "b = 10, S = 10" ứng với tình huống thật nào: **không rút ra được từ trang chiếu (lec12-s01-06)**;
  - đơn vị "0,1 + 4 = 4,1 ms = một lần đọc rời" dùng suốt mạch (s01-04b, s01-09) nhưng chưa bao giờ được đặt tên.
- **3 = ⌊log₂ 4⌋ + 1; 4,4 < 12,3** (lec12-s01-08): quét truyền 4 khối và định vị 1 lần; nhị phân truyền 3 khối và định vị 3 lần. Kể lại được, có thanh thời gian cùng tỉ lệ.
- **1 000/100 = 10 ms** (lec12-s01-04b): ngân sách mỗi truy vấn. Kể lại được. "≤ 2 lần đọc rời" suy được từ 10/4,1, nhưng phép chia này không có trên trang.
- **k·(0,1 + 4), với k = 9, 5, 2** (lec12-s01-04b):
  - 9 = ⌊log₂ 400⌋ + 1: kể lại được;
  - 2 = 5 − 3: kể lại được;
  - số 4 trong 5 = 4 + 1: **không rút ra được từ trang chiếu (lec12-s01-04b)**;
  - các dòng phương trình không ghi tên phương pháp, phải dò tổng sang hình.
- **{2, 9} ∩ {9, 12} = {9}; 2·4,1 và 1·4,1** (lec12-s01-09): kể được là "số khối rời × 4,1 ms". Dòng chú thích xám "chưa kể đọc danh sách" cho biết đây là chi phí *chưa đủ*. Nhưng nếu kể đủ thì kết quả thế nào: **không rút ra được từ trang chiếu (lec12-s01-09)** (xem mục "Vấn đề còn lại", phần A′).

**Sửa trước hết, theo các chỗ "không rút ra được":**
1. lec12-s01-04b: nguồn gốc số 4 và cơ chế "mỗi mức một khối".
2. lec12-s01-07: phép so với khoảng khóa của khối giữa.
3. lec12-s01-09: chi phí đọc tập định danh, và "hoặc"/"không".

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Hiện trạng |
|---|---|---|
| lec12-s01-09 | Đổi "riêng Finance" → "lọc sau" | **Đã làm, tốt.** Trùng chữ với lec12-s04-00b. Còn thiếu "(khối 1, 3), kiểm lương". |
| lec12-s01-09 | (B) Đầu ra "định danh thỏa" → "bản ghi thỏa" | **Đã làm, đúng.** Khớp với lec12-s04-00 và lec12-s04-01b. |
| lec12-s01-09 | (A) Ghi giả thiết "chưa kể đọc tập định danh" | **Làm một nửa.** Đã có chú thích xám "chưa kể đọc danh sách", nhưng: chữ nhỏ, màu xám, nằm góc phải; dùng chữ "danh sách" trong khi trang gọi là "tập định danh"; không cho con số khi kể đủ (xem A′). |
| lec12-s01-09 | Ngoặc "80 000" → "lương = 80 000" | **Làm một nửa.** Giờ là `salary`=80 000 (tên cột tiếng Anh, phông mã), lệch với nhãn hàng "lương = 80 000" ngay bên dưới. Ngoặc bên trái ghi "Finance" mà không có "khoa =". |
| lec12-s01-09 | Xử lý chữ "phép so"; thêm ví dụ hợp, hiệu; tách thành trang câu hỏi và trang lời giải | Chưa làm |
| lec12-s01-04b | (C) Dời "8,2 ms" khỏi vạch 10 ms | Chưa làm: vạch nét đứt vẫn chạy qua chữ số "8". |
| lec12-s01-04b | Ngoặc "4 mức + 1 bản ghi"; hình cây nhỏ; tên phương pháp ở từng phương trình; hiện dần; "trung bình" cho quét | Chưa làm |
| lec12-s01-07 | Phép so với khóa cuối khối giữa; làm mờ khối bị bỏ; "1 lần định vị" cạnh mũi tên quét; tên giảng viên dưới mã | Chưa làm |
| lec12-s01-08 | Câu nối "bảng 400 khối thì sao?"; "3 × (4 + 0,1)" cạnh thanh nhị phân | Chưa làm |
| lec12-s01-06 | Vế trái "Thời gian đọc ="; nhãn cho ba dòng số; hình khối liền/rời | Chưa làm |
| lec12-s01-02 | "t_S = 40·t_T; một lần đọc rời = 4,1 ms"; mô tả `takes`; dòng "Hàm băm"; dòng nối nhị phân trên khối | Chưa làm |
| lec12-s01-01 | Câu móc 44 ms / 10 ms | Chưa làm |
| lec12-s01-10 | Cột "Học ở mạch"; truy vấn cụ thể | Chưa làm |
| lec12-s01-05 | Lượng hóa "vài khối"; bản đồ lộ trình | Chưa làm |
| Cuối mạch | Trang bài tập 12.1 | Chưa làm |
| Toàn mạch | Hiện dần theo lượt bấm | Chưa làm |

**Tóm lại:** những sửa đã làm đều đúng chỗ. Đây cũng là chỗ dễ gây hiểu sai nhất về nội dung: đầu ra của bài toán 2 và tên của hai cách làm. Nhưng các chỗ "không rút ra được" quan trọng nhất (lec12-s01-04b, s01-07) chưa được động tới.

---

## Vấn đề còn lại và vấn đề mới

### A′. lec12-s01-09: chú thích giả thiết đúng, nhưng thông điệp vẫn lệch với mạch 4 và mạch 6

Trang vẫn cho cảm giác "giao trước nhanh gấp đôi" (8,2 so với 4,1 ms). Nếu tính đủ theo cách của lec12-s04-00b, mỗi tập định danh tốn một lần đọc rời:
- lọc sau = L₁ + khối 1 + khối 3 = 3·4,1 = 12,3 ms;
- giao trước = L₁ + L₂ + khối 3 = 3·4,1 = 12,3 ms;
- tức là **hòa**.

lec12-s06-01b ghi đúng con số kể đủ cho chính truy vấn này: "giao trước: 3 khối, 12,3 ms ✗". Vì vậy sinh viên sẽ gặp 4,1 ms ở mạch 1 rồi 12,3 ms ở mạch 6 cho cùng một truy vấn. Dòng chữ xám chỉ giải thích được sự khác nhau nếu sinh viên để ý thấy nó.

**Đề xuất:** thêm một dòng hiện ở lượt bấm cuối, cùng cỡ chữ với hai dòng chi phí:

> kể đọc L₁, L₂ (mỗi tập 1 lần đọc rời): lọc sau 3·4,1 = 12,3 ms; giao trước 3·4,1 = 12,3 ms → **hòa**. Khi nào giao trước thắng? → mạch 4.

Dòng này bỏ được mâu thuẫn với lec12-s06-01b. Nó cũng là móc tốt sang lec12-s04-00b (ở đó giao trước thắng 12,3 < 16,4) và phục vụ mục tiêu 5 ("nêu giả thiết làm nó hỏng"). Đồng thời đổi "danh sách" thành "tập định danh".

### A″. lec12-s01-09: nhãn chưa thống nhất

- Đổi ngoặc `salary`=80 000 thành "lương = 80 000" và ngoặc "Finance" thành "khoa = Finance", để trùng hẳn với hai nhãn hàng của hình.
- Nhãn "lọc sau" nên ghi rõ: "lọc sau: đọc khối 1, 3 (Wu, Singh), kiểm lương: 2·4,1 = 8,2 ms". Hai ô 2 và 9 ở hàng Finance cũng nên nối bằng mũi tên mảnh lên khối 1 và khối 3.
- Dòng "Mô hình: khối đọc, phép so": hoặc bỏ "phép so", hoặc thêm cạnh phép giao "trong bộ nhớ: ≤ 3 phép so, ≈ 0 ms".

### C. lec12-s01-04b: "8,2 ms" vẫn bị vạch 10 ms cắt qua

Ô viền đậm kết thúc ngay trước vạch, và vạch nét đứt chạy qua chữ số "8". Nhìn lướt, con số như nằm *trên* mốc 10, trong khi thông điệp của trang là "nằm dưới 10". Nên đặt "8,2 ms" vào trong khung viền đậm, hoặc lùi nhãn hẳn sang phải vạch với khoảng trống rõ.

### Các trang chưa sửa (giữ từ vòng trước, gọn để làm được ngay)

- **lec12-s01-01:** thêm một dòng: *"Quét bảng đăng ký học: 44 ms. Hệ cần ≤ 10 ms mỗi truy vấn."*
- **lec12-s01-02:**
  - dưới t_T, t_S ghi "t_S = 40·t_T; **một lần đọc rời = 4 + 0,1 = 4,1 ms**";
  - mô tả `takes` bằng lời: "mỗi dòng: một sinh viên đăng ký một lớp";
  - dòng "Hàm băm" ghi "(dùng ở mạch 3)";
  - thêm dòng "nhị phân trên khối: so v với khóa nhỏ nhất, lớn nhất của khối giữa".
- **lec12-s01-06:**
  - vế trái "Thời gian đọc =";
  - nhãn cho ba dòng số: "quét cả `takes`" / "10 khối liền" / "10 khối rải rác";
  - **hình đề xuất** thay câu "Trực quan" chỉ có chữ:
    - hàng trên: 10 ô liền nhau, một mũi tên lam "định vị", dưới là thanh thời gian 5 ms;
    - hàng dưới: 10 ô rải rác, mỗi ô một mũi tên lam, dưới là thanh 41 ms;
    - hai thanh cùng tỉ lệ, hiện ở bấm 1 và bấm 2.
- **lec12-s01-07:**
  - dưới mỗi nhãn ghi lý do: ① "76766 > 33456 (khóa lớn nhất khối 2) → bỏ khối 1–2"; ② "76766 > 76543 → bỏ khối 3"; ③ "76766 ∈ [76766, 98345] → thấy";
  - khối bị bỏ chuyển sang xám, hiện dần ①②③;
  - ghi "1 lần định vị, đọc liền 4 khối" cạnh mũi tên dài của quét;
  - ghi tên mờ dưới mã (76766: Crick), để nhận ra đây cùng bảng giảng viên với lec12-s01-09.
- **lec12-s01-08:**
  - ghi "3 × (4 + 0,1)" cạnh thanh nhị phân;
  - thêm câu nối *"Bảng 4 khối: định vị chiếm gần hết, đọc liền thắng. Bảng 400 khối thì sao?"*
- **lec12-s01-04b:**
  - ngoặc "4 mức + 1 bản ghi";
  - **hình cây nhỏ** ở góc dưới phải:
    - 4 tầng, mỗi nút là một khối;
    - một mũi tên đậm đi xuống, mỗi tầng qua đúng một nút;
    - 3 tầng trên tô nền tím "trong bộ đệm";
    - chú thích "mỗi nút ≥ 10 nhánh: 10 000 khóa → ≤ 4 mức; 3 mức trên ≤ 111 nút: vừa bộ đệm (mạch 2)";
  - tên phương pháp bên trái từng dòng phương trình, cùng màu với làn;
  - hiện dần: vạch 10 ms → quét → nhị phân → đệm rỗng → đệm 3 mức;
  - "trung bình ≈ 200 khối ≈ 24 ms" cạnh "xấu nhất" của làn quét.
- **lec12-s01-10:**
  - thêm cột "Học ở" (mạch 2, 3, 4, 5);
  - làm cụ thể truy vấn, ví dụ "đếm giảng viên Comp. Sci. hoặc Physics, lương ≥ 80 000"; "tài liệu có ≥ 2 trong 3 từ data, clean, base".
- **lec12-s01-05:**
  - đổi "vài khối" thành "≤ 2 lần đọc rời (10 ms)";
  - đổi khung chữ thành bản đồ lộ trình, mỗi hàng hiện ở một lượt bấm:
    - hàng: một khóa / khoảng / nhiều điều kiện;
    - cột: hiện có (44 / 36,9 ms) / đích (≤ 10 ms) / mạch giải.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu. Quét và tìm nhị phân là thuật toán phụ (mốc so sánh), nên chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Các chỗ lệch:

1. **Thiếu móc trước bài toán** (lec12-s01-01 → s01-04): tiên quyết, mục tiêu, nội dung đi trước lý do cần học. Con số 44 ms / 10 ms tới trang thứ 8 mới xuất hiện.
2. **Bài toán 1 → ví dụ → ứng dụng** (s01-06 → s01-07/08 → s01-04b) đúng thứ tự, nhưng:
   - lec12-s01-04b dùng B+-Tree (5 lần đọc, đệm 3 mức) trước khi có ý tưởng, và không trỏ tới mạch 2;
   - thiếu câu nối giữa s01-08 và s01-04b.
3. **Tính chất của bài toán:**
   - "định vị đắt gấp 40 lần truyền" chỉ ngầm trong số liệu, tới lec12-s02-01 mới phát biểu;
   - "khối liền / khối rời" (lec12-s01-06) chỉ có chữ, không có hình.
4. **Vòng rút gọn của quét và nhị phân:**
   - ý tưởng trên khối chưa phát biểu (so với khoảng khóa);
   - mã giả không có trong mạch, cũng không trỏ tới lec12-s02-02;
   - chạy tay (lec12-s01-07) **đi trước mã giả một mạch**, ngược trình tự "mã giả rồi chạy tay ngay sau". Nên phân vai rõ: lec12-s01-07 là câu hỏi *đo chi phí*, ghi "(mã giả, chạy tay đủ: lec12-s02-02, s02-03)";
   - độ phức tạp mới có xấu nhất, thiếu tốt nhất (1 lần đọc rời, 4,1 ms) và trung bình (quét ≈ 24 ms).
5. **Bài toán 2 (lec12-s01-09):**
   - bài toán và ví dụ dồn vào một trang, không có cặp câu hỏi/lời giải;
   - ứng dụng của bài toán 2 bị gộp vào bảng chung ở lec12-s01-10;
   - "hoặc", "không" có trong đầu vào nhưng không có ví dụ;
   - giả thiết chi phí đã được ghi, nhưng kết quả khi kể đủ (hòa) chưa có (mục A′).
6. **Hiện dần theo lượt bấm:** không trang nào có. Ba hình nhiều lớp (lec12-s01-07, s01-04b, s01-09) hiện cùng lúc.
7. **Không có bài tập cuối mạch**, dù lec12-s06-05 gán bài 12.1 cho "Mở đầu". Đề xuất một trang (đã kiểm lại đáp số):
   - (a) b_r nhỏ nhất để tìm nhị phân (xấu nhất) nhanh hơn quét (xấu nhất). Đáp án: 330, vì 9·4,1 = 36,9 < 4 + 33 = 37;
   - (b) quét có dừng theo khóa chính, trung bình so với nhị phân. Đáp án: ≈ 24 ms < 36,9 ms;
   - (c) "Finance **hoặc** lương = 80 000", giao trước đọc mấy khối. Đáp án: {2, 9, 12} → khối 1, 3, 4, tức 12,3 ms chưa kể tập định danh.

---

## Ưu tiên sửa

1. **lec12-s01-04b** (chỗ "không rút ra được" nặng nhất):
   - ngoặc "4 mức + 1 bản ghi", kèm dòng "mỗi nút 1 khối, ≥ 10 nhánh: 10 000 khóa → ≤ 4 mức (mạch 2)";
   - tên phương pháp ở từng phương trình;
   - dời "8,2 ms" khỏi vạch 10 ms;
   - sau đó mới vẽ hình cây và thêm hiện dần.
2. **lec12-s01-07:** ba dòng phép so dưới ①②③, rồi làm mờ khối bị bỏ và hiện dần.
3. **lec12-s01-09:** dòng kể đủ "12,3 = 12,3 → hòa; mạch 4"; đổi "danh sách" thành "tập định danh"; sửa nhãn ngoặc thành "khoa = Finance", "lương = 80 000"; ghi "khối 1, 3" cho lọc sau.
4. **lec12-s01-02, s01-06:** đặt tên "một lần đọc rời = 4,1 ms"; nhãn cho ba dòng số; hình khối liền/rời.
5. **Đầu và cuối mạch:** câu móc ở lec12-s01-01, lượng hóa ở lec12-s01-05, trang bài tập 12.1.

---

## Chấm điểm

Sửa ở lec12-s01-09 làm bài toán 2 dễ kể lại hơn: đầu ra đúng, hai cách làm có tên, giả thiết chi phí được nói ra. Vì giả thiết đã được nêu, khoản trừ 0,5 ở "Liên kết ví dụ–toán" vòng trước được hoàn lại.

Tuy vậy, ô "không rút ra được từ trang chiếu" vẫn còn ở lec12-s01-04b, s01-07 và s01-09. Vì thế "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể lên 9. Ý 3 cũng chưa làm được đầy đủ (số 4 ở s01-04b, chi phí kể đủ ở s01-09), nên "Liên kết ví dụ–toán" cũng chưa thể lên 9. Các tiêu chí khác giữ nguyên vì các trang tương ứng không đổi.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

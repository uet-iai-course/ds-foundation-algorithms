# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 11 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong3.md`.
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

Tôi đã xem 11 ảnh trong `trang/` theo thứ tự trình chiếu và đọc `mach.md`, `nhan-xet-truoc.md`, `cac-mach-khac.md`. `mach.md` không có dấu ⟨bấm k⟩ nào, nên trong mạch này chưa trang nào hiện dần theo lượt bấm.

**Tóm tắt:** vòng này chỉ sửa hai trang.
- **lec12-s01-07:** thêm nhãn đoạn [1, 4], [3, 4], [4, 4] cho ba bước tìm nhị phân.
- **lec12-s01-04b:** đổi nhãn xiên "gốc … bản ghi" thành một hàng ngang, hết lỗi vạch 10 ms cắt chữ.

Cả hai sửa đều đúng và sạch. Nhưng ba chỗ "không rút ra được" quan trọng nhất của lần trước vẫn còn: số 4 mức của B+-Tree, quy tắc so trong tìm nhị phân, và nghĩa của "riêng Finance". Các trang khác giữ nguyên.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và đọc theo khối. Nhảy tới một chỗ mới (định vị) mất 4 ms, còn truyền một khối chỉ mất 0,1 ms, nên thời gian đọc phụ thuộc chủ yếu vào số lần nhảy. Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, tức mỗi truy vấn có 10 ms, chỉ đủ khoảng 2 lần đọc rời. Quét bảng `takes` mất 44 ms, tìm nhị phân mất 36,9 ms, cả hai đều quá mức. Vì vậy cần một chỉ mục chỉ ra vài khối phải đọc, cho một khóa, một khoảng hay nhiều điều kiện.

Phần này đi theo thứ tự: chi phí đọc đĩa → bài toán 1 (tìm theo khóa) → ví dụ 4 khối, trong đó quét lại thắng → tình huống 400 khối với mốc 10 ms → bài toán 2 (nhiều điều kiện, giao tập định danh trước khi đọc) → bảng ứng dụng → câu hỏi trung tâm.

Ý đồ **kể lại được**, nhưng phải tới trang thứ 8 (lec12-s01-04b) mới biết đích 10 ms. Bốn trang đầu (lec12-s01-01 → s01-04) không có câu móc nào.

### 2. Từng phương pháp

**Quét tuyến tính (lec12-s01-07, s01-08, s01-04b)**
- Ý tưởng: nhảy tới khối đầu một lần, rồi đọc liền các khối tiếp theo.
- Từng bước: định vị khối 1, đọc lần lượt từng khối cho tới khi gặp mã cần tìm.
- Vì sao giải được: chỉ tốn một lần định vị, mà định vị là phần đắt.
- Khác tìm nhị phân: không phải đọc xong một khối mới biết khối kế.
- Quét theo khóa chính có dừng sớm không, và trung bình tốn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s01-04b)**, vì trang chỉ ghi "xấu nhất".

**Tìm nhị phân trên khối (lec12-s01-07, s01-08)**
- Ý tưởng: đọc khối giữa, bỏ nửa không thể chứa mã.
- Từng bước, nhờ nhãn mới: đoạn [1, 4], khối giữa là 2 → đoạn còn [3, 4], khối giữa là 3 → đoạn còn [4, 4], đọc khối 4 thì thấy. Phải so xong một khối mới biết khối kế, nên lần đọc nào cũng phải định vị lại. Thanh thời gian ở lec12-s01-08 cho thấy rõ ba đoạn định vị.
- Vì sao giải được: số khối phải đọc giảm theo log.
- Khác quét: đọc ít khối hơn nhưng phải định vị nhiều lần hơn.
- Nhờ nhãn [lo, hi], sinh viên giờ thấy đoạn co lại. Hai điều sau vẫn **không rút ra được từ trang chiếu (lec12-s01-07)**:
  - *vì sao* bỏ bên trái: phép so "76766 > 33456, khóa lớn nhất của khối 2" không có trên trang. Sinh viên phải tự dò số;
  - "giữa" của [1, 4] là 2 chứ không phải 3, tức quy tắc làm tròn xuống.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được từ trang:
  - tra cứu đi qua 5 lần đọc rời: gốc, mức 2, mức 3, lá, bản ghi. Hàng nhãn ngang mới đọc rất dễ;
  - khi 3 mức trên nằm sẵn trong bộ đệm ("đệm ô 1–3: 0 ms") thì còn 2 lần đọc, mất 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao bảng 400 khối cho cây 4 mức (số 4 trong "4+1" vẫn không có nguồn gốc);
  - vì sao mỗi mức chỉ tốn một lần đọc;
  - vì sao 3 mức trên vừa bộ đệm;
  - vì sao cây (5 lần) đọc ít hơn tìm nhị phân (9 lần).

**Giao tập định danh trước khi đọc (lec12-s01-09)**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi; giao các tập này trước, rồi chỉ đọc khối chứa phần giao.
- Từng bước:
  - hàng "khoa = Finance" đánh dấu ô 2 (Wu) và ô 9 (Singh);
  - hàng "lương = 80 000" đánh dấu ô 9 và ô 12 (Kim);
  - phần giao là ô 9, nằm ở khối 3, nên chỉ đọc 1 khối, mất 4,1 ms.
- Vì sao giải được: không phải đọc khối chứa bản ghi chỉ thỏa một điều kiện.
- **Không rút ra được từ trang chiếu (lec12-s01-09):**
  - "riêng Finance" nghĩa là gì (đọc khối của Finance rồi kiểm lương tại chỗ);
  - tính giao tốn bao nhiêu "phép so", trong khi dòng "Mô hình" có nhắc tới phép so;
  - "hoặc", "không" chạy thế nào;
  - đây có phải cùng bảng 12 mã ở lec12-s01-07 không (một bên chỉ có mã, một bên chỉ có tên).

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10):** chỉ biết mỗi cấu trúc dùng cho truy vấn nào. Ở trang ứng dụng mở đầu thì vậy là chấp nhận được.

### 3. Từng công thức chính

- **n_r / f_r = b_r** (lec12-s01-02): số bản ghi chia số bản ghi mỗi khối ra số khối; 10 000/25 = 400. Kể lại được. Phải tới lec12-s01-04b mới biết `takes` là bảng đăng ký môn học.
- **⌊log₂ s⌋ + 1** (lec12-s01-02): số lần so tối đa khi mỗi lần bỏ một nửa; 8 → 4 → 2 → 1 cho 4 lần. Kể lại được.
- **b·t_T + S·t_S** (lec12-s01-06): phần cam là số khối truyền nhân 0,1 ms, phần xanh là số lần định vị nhân 4 ms. Kể lại được.
  - Ba dòng số chỉ dòng đầu có tên (`takes`).
  - Tình huống thật nào phải đọc "10 khối rời": **không rút ra được từ trang chiếu (lec12-s01-06)**.
  - Cụm (0,1 + 4) = 4,1 ms ("một lần đọc rời") là đơn vị cho mọi phép tính sau, nhưng trang không đặt tên cho nó.
- **3 = ⌊log₂ 4⌋ + 1; 0,4 + 4 = 4,4 < 12,3 = 0,3 + 12** (lec12-s01-08): quét có 4 khối truyền và 1 lần định vị; nhị phân có 3 khối truyền và 3 lần định vị. Kể lại được, có thanh thời gian cùng tỉ lệ.
- **1 000/100 = 10 ms** (lec12-s01-04b): ngân sách cho mỗi truy vấn. Kể lại được.
- **k·(0,1 + 4) với k = 9, 5, 2** (lec12-s01-04b):
  - 9 = ⌊log₂ 400⌋ + 1: kể được, nối với lec12-s01-02;
  - 2 = 5 − 3: kể được;
  - 5 = 4 + 1: số 4 **không rút ra được từ trang chiếu (lec12-s01-04b)**.
  - Các dòng phương trình vẫn không ghi tên phương pháp; sinh viên phải dò tổng (44; 36,9; 20,5; 8,2) sang hình.
- **{2, 9} ∩ {9, 12} = {9}; 2·4,1; 1·4,1** (lec12-s01-09): giao là bản ghi thỏa cả hai điều kiện; chi phí là số khối rời nhân 4,1. Kể lại được. Ngoặc dưới {9, 12} vẫn ghi trơn "80 000".

**Sửa trước hết**, theo các ô "không rút ra được":
1. lec12-s01-04b: nguồn gốc số 4 và cơ chế "mỗi mức một khối".
2. lec12-s01-07: phép so với khóa lớn nhất của khối giữa.
3. lec12-s01-09: nghĩa của "riêng Finance", chữ "phép so", "hoặc" và "không".

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| lec12-s01-04b | Bỏ nhãn xiên, thay bằng hàng chú giải ngang | **Làm, tốt** | "1: gốc · 2: mức 2 · 3: mức 3 · 4: lá · 5: bản ghi" nằm ngang dưới làn đệm rỗng; vạch 10 ms đi qua khoảng trống giữa "1: gốc" và "2: mức 2", không còn cắt chữ |
| lec12-s01-04b | Sửa ngoặc thành "4 mức + 1 bản ghi"; hình cây nhỏ | Chưa làm | Số 4 vẫn không có nguồn gốc |
| lec12-s01-04b | Ghi tên phương pháp ở từng dòng phương trình | Chưa làm | |
| lec12-s01-04b | Ghi truy vấn mẫu; hiện dần từng làn | Chưa làm | |
| lec12-s01-07 | Nhãn [lo, hi] ở ①②③ | **Làm, tốt** | [1, 4], [3, 4], [4, 4] đặt ngay trên số bước, khớp hình ở lec12-s02-03 |
| lec12-s01-07 | Phép so với khóa cuối khối, làm mờ khối bị bỏ, hiện dần | Chưa làm | Thấy đoạn co lại nhưng không thấy vì sao |
| lec12-s01-07 | "1 lần định vị" cạnh mũi tên quét; tên giảng viên dưới mã | Chưa làm | |
| lec12-s01-08 | Câu nối "bảng 400 khối thì sao?"; nhãn truyền ở cả ba lát | Chưa làm | |
| lec12-s01-09 | "riêng Finance" → "lọc sau"; xử lý "phép so"; hợp, hiệu; tách câu hỏi/lời giải; ngoặc "lương = 80 000" | Chưa làm | |
| lec12-s01-06 | "Thời gian đọc ="; nhãn ba dòng; hình khối liền/rời | Chưa làm | |
| lec12-s01-02 | t_S = 40·t_T; mô tả `takes`; dòng "Hàm băm"; trỏ tới mã giả | Chưa làm | |
| lec12-s01-01 | Câu móc 44 ms / 10 ms | Chưa làm | |
| lec12-s01-10 | Cột "Học ở mạch"; truy vấn cụ thể | Chưa làm | |
| lec12-s01-05 | Lượng hóa "vài khối"; bản đồ lộ trình | Chưa làm | |
| Cuối mạch | Trang bài tập 12.1 | Chưa làm | |
| Toàn mạch | Hiện dần theo lượt bấm | Chưa làm | Không có ⟨bấm⟩ nào |

**Tóm lại:** vòng này làm 2 trên khoảng 25 đề xuất còn mở. Hai sửa đó đúng hướng: nhãn [lo, hi] là nửa đầu của đề xuất ưu tiên 2, hàng nhãn ngang sửa lỗi dàn trang ở ưu tiên 1. Các phần mang *cơ chế* thì chưa đụng tới: hình cây, phép so, "lọc sau", hợp/hiệu. Ưu tiên 3–6 giữ nguyên.

---

## Vấn đề còn lại theo trang

### lec12-s01-01
- Thêm một dòng móc dưới câu định nghĩa: *"Quét bảng đăng ký học: 44 ms. Hệ cần ≤ 10 ms mỗi truy vấn."* Sinh viên sẽ biết đích ngay từ trang đầu, khỏi chờ tới trang thứ 8.

### lec12-s01-02
- Dưới t_T, t_S, thêm: **"t_S = 40·t_T; một lần đọc rời = t_S + t_T = 4,1 ms"**. Con số 4,1 dùng ở lec12-s01-04b và s01-09 nhưng chưa trang nào đặt tên. lec12-s02-01 có phát biểu điều này, nhưng muộn hơn mạch này.
- Thay dòng lược đồ bằng "takes(…): bảng đăng ký học, mỗi dòng là một lần sinh viên đăng ký một lớp".
- Dòng "Hàm băm" không dùng trong mạch: ghi "(mạch 3)" hoặc bỏ.
- Thêm một dòng "mã giả QUÉT, TÌM-NHỊ-PHÂN-KHỐI: lec12-s02-02".

### lec12-s01-06
- Viết vế trái: "**Thời gian đọc** = b·t_T + S·t_S".
- Ghi nhãn bên trái ba dòng số:
  - "quét cả `takes`";
  - "10 khối liền";
  - "10 khối rải rác, ví dụ lọc sau ở lec12-s01-09".
- Ghi dưới dòng 3: "0,1 + 4 = 4,1 ms: một lần đọc rời".
- **Hình đề xuất** thay câu "Trực quan" chỉ có chữ:
  - hai hàng, mỗi hàng 10 ô khối;
  - hàng trên: 10 ô liền, một mũi tên xanh "định vị" vào ô đầu, một mũi tên cam dài "truyền 10 khối", thanh 5 ms;
  - hàng dưới: 10 ô rải trên dải dài, mỗi ô một mũi tên xanh, thanh 41 ms;
  - hai thanh cùng tỉ lệ; bấm 1 hiện hàng trên, bấm 2 hiện hàng dưới.

  lec12-s02-01 đã có hình gần giống cho 400 khối, nên có thể dùng lại kiểu vẽ đó.
- "Nhận thêm bản ghi" chưa có hệ quả nào trong mạch: thêm "(mạch 2–3: chèn)" hoặc bỏ.

### lec12-s01-07
- Nhãn [lo, hi] đã có. Bổ sung một dòng nhỏ dưới mỗi nhãn để có *lý do*:
  - ① "76766 > 33456 (cuối khối 2) → bỏ 1–2";
  - ② "76766 > 76543 (cuối khối 3) → bỏ 3";
  - ③ "76766 ∈ [76766, 98345] → thấy".

  Kèm theo: làm mờ khối bị bỏ và hiện dần ①, ②, ③ theo lượt bấm.
- Muốn dành chạy tay chi tiết cho lec12-s02-03 thì ít nhất ghi một dòng chung: "so v với khóa đầu, khóa cuối của khối giữa; giữa = ⌊(lo + hi)/2⌋". Khi đó lec12-s02-03 nên ghi "đã gặp ở lec12-s01-07", để hai trang không lặp mà không nối với nhau.
- Mũi tên dài dưới bốn khối chưa có nhãn: ghi "quét: 1 lần định vị, đọc liền 4 khối".
- Ghi tên mờ dưới mã (76766: Crick) để lưới ở lec12-s01-09 được nhận ra là cùng bảng.

### lec12-s01-08
- Ghi "3 × (4 + 0,1)" cạnh thanh tìm nhị phân. Hiện chỉ lát truyền cuối có chữ "truyền".
- Thêm dòng nối: *"Bảng 4 khối: định vị chiếm gần hết, đọc liền thắng. Bảng 400 khối thì sao?"*

### lec12-s01-04b
- **Nguồn gốc số 4:** sửa ngoặc thành "4 mức + 1 bản ghi". Thêm hình cây nhỏ ở góc dưới phải:
  - bốn tầng, mỗi nút là một ô khối, nhãn "mỗi nút = 1 khối, tới 20 nhánh";
  - mũi tên đậm đi xuống, mỗi tầng một nút;
  - ba tầng trên tô nền "trong bộ đệm (≤ 421 nút)";
  - dòng "10 000 khóa, 20 nhánh → 4 mức (chứng minh: lec12-s02-15)".

  Có hình này, sinh viên kể được vì sao có 5 lần đọc, vì sao còn 2, và vì sao cây thắng nhị phân: mỗi lần đọc chọn 1 trong khoảng 20 nhánh thay vì bỏ một nửa.
- **Ghi tên ở từng dòng phương trình**, bằng chữ nhỏ bên trái cùng màu với làn: "ngân sách", "quét", "nhị phân", "B+-Tree", "có đệm".
- Ghi truy vấn mẫu: "tìm một dòng `takes` theo khóa chính".
- **Hiện dần**, mỗi làn hiện cùng lượt với dòng phương trình của nó: vạch 10 ms → quét → nhị phân → B+-Tree đệm rỗng → đệm 3 mức.
- Dàn trang:
  - "8,2 ms" dính sát viền đậm của ô; nên lùi sang phải.
  - Vạch nét đứt đi rất sát tiêu đề hai làn "B+-Tree, …". Nên kiểm lại khi trình chiếu, hoặc cho vạch dừng ở mép trên mỗi làn.
- Thêm cạnh "xấu nhất" của làn quét một chữ nhỏ: "trung bình ≈ 200 khối ≈ 24 ms". Như vậy sinh viên thấy quét theo khóa chính *trung bình* còn nhanh hơn nhị phân, và hiểu vì sao phải ghi "xấu nhất".

### lec12-s01-09
- Đổi "riêng Finance" thành "**lọc sau** (chỉ dùng chỉ mục khoa): đọc khối 1, 3 rồi kiểm lương". Mạch 4 (lec12-s04-01) dùng đúng cặp chữ "lọc sau / giao trước".
- Ngoặc dưới {9, 12} đổi thành "lương = 80 000". Thêm "bảng giảng viên, 12 bản ghi, 4 khối" ở đầu lưới.
- Dòng "Mô hình: khối đọc, phép so" đang hứa điều trang không làm. Chọn một trong hai:
  - thêm "giao trong bộ nhớ: ≤ 3 phép so, 0 ms đọc đĩa";
  - hoặc bỏ chữ "phép so".
- Đầu vào nêu "và, hoặc, không" mà trang chỉ minh họa "và". Thêm hai dòng:
  - {2, 9} ∪ {9, 12} = {2, 9, 12} → khối 1, 3, 4: 3·4,1 = 12,3 ms;
  - {2, 9} ∖ {9, 12} = {2} → khối 1: 4,1 ms.
- Tách theo khuôn của bài toán 1:
  - (a) bài toán, lưới chưa đánh dấu, câu hỏi "lọc sau hay giao trước: đọc mấy khối?";
  - (b) lời giải, hiện dần: hàng Finance → hàng lương → ô 9 viền đậm → khối 3 → hai dòng chi phí.

### lec12-s01-10
- Thêm cột "Học ở" (mạch 2, 3, 4, 5).
- Làm cụ thể hai truy vấn mơ hồ:
  - "đếm bản ghi thỏa" → "đếm giảng viên Comp. Sci. hoặc Physics, lương ≥ 80 000";
  - "2 trong 3 từ khóa" → "trang có ít nhất 2 trong 3 từ data, clean, base".

### lec12-s01-05
- Lượng hóa "vài khối" thành "≤ 2 lần đọc rời (10 ms)".
- Biến khung chữ thành **bản đồ lộ trình**, hiện dần từng hàng:
  - ba hàng: một khóa / khoảng / nhiều điều kiện;
  - cột "hiện có": quét 44, nhị phân 36,9, lọc sau 8,2;
  - cột "đích": ≤ 10 ms;
  - cột "mạch giải": 2–3 / 2 / 4–5.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch này là mở đầu. Quét và tìm nhị phân đóng vai thuật toán phụ (mốc so sánh), nên chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Các chỗ lệch:

1. **Thiếu móc trước bài toán** (lec12-s01-01 → s01-04): sinh viên gặp tiên quyết, mục tiêu, nội dung trước khi biết vì sao cần học. Câu hỏi trung tâm lại ở cuối (lec12-s01-05).
2. **Bài toán 1 → ví dụ → ứng dụng** (s01-06 → s01-07/08 → s01-04b) đúng thứ tự, với hai lệch:
   - lec12-s01-04b dùng B+-Tree trước khi có ý tưởng hay định nghĩa, tức tham chiếu tới trước mà không trỏ tới mạch 2;
   - thiếu câu nối từ ví dụ sang ứng dụng (lec12-s01-08).
3. **Tính chất của bài toán:**
   - "định vị đắt gấp 40 lần truyền" chỉ ngầm trong số liệu, tới lec12-s02-01 mới phát biểu;
   - "khối liền / khối rời" (lec12-s01-06) có phát biểu nhưng chỉ bằng chữ, không có hình.
4. **Vòng rút gọn của quét và tìm nhị phân:**
   - Ý tưởng: có cho phần tử (lec12-s01-02), chưa có cho khối.
   - Mã giả: không có trong mạch, cũng không trỏ tới lec12-s02-02.
   - Chạy tay (lec12-s01-07): có [lo, hi] và "giữa", chưa có phép so, chưa hiện dần. **Đây là chỗ tiến bộ duy nhất về trình tự trong vòng này.**
   - Độ phức tạp: mới có xấu nhất. Chưa có tốt nhất (1 lần đọc rời, 4,1 ms) và trung bình (quét theo khóa chính ≈ 24 ms).
5. **Bài toán 2 (lec12-s01-09):**
   - bài toán và ví dụ dồn chung một trang, không có cặp câu hỏi/lời giải như bài toán 1;
   - ứng dụng riêng bị gộp vào bảng chung lec12-s01-10;
   - "hoặc", "không" không có ví dụ.

   Hai bài toán vì vậy chưa đi cùng khuôn.
6. **Hiện dần theo lượt bấm:** không trang nào có. Ba hình nhiều lớp đều hiện cùng lúc: s01-07 có 3 bước, s01-04b có 4 làn, s01-09 có 2 hàng cộng phần giao.
7. **Không có bài tập cuối mạch**, dù lec12-s06-05 gán bài 12.1 cho "Mở đầu". Đề xuất một trang:
   - (a) "t_S = 4 ms, t_T = 0,1 ms: b_r nhỏ nhất để tìm nhị phân (xấu nhất) nhanh hơn quét (xấu nhất)?" Đáp án: b_r = 330, vì 9·4,1 = 36,9 < 4 + 33 = 37.
   - (b) "Quét trung bình trên `takes` theo khóa chính so với tìm nhị phân?" Đáp án: ≈ 24 ms < 36,9 ms.
   - (c) "Finance **hoặc** lương = 80 000: giao trước đọc mấy khối?" Đáp án: khối 1, 3, 4; 12,3 ms.
8. **Lặp với mạch 2:** sau khi thêm [lo, hi], hình lec12-s01-07 càng gần hình lec12-s02-03. Nên phân vai rõ: mạch 1 dùng ví dụ để *đo chi phí*, mạch 2 để *chạy tay có bất biến*. lec12-s02-03 nên trỏ ngược về lec12-s01-07/08.

---

## Ưu tiên sửa

1. **lec12-s01-04b:**
   - hình cây nhỏ: 4 mức, mỗi nút một khối, 3 mức trên trong đệm, trỏ tới lec12-s02-15;
   - ngoặc "4 mức + 1 bản ghi";
   - tên phương pháp ở từng phương trình;
   - hiện dần từng làn.
2. **lec12-s01-07:** dòng phép so "76766 > khóa cuối khối giữa" ở ① ②; làm mờ khối bị bỏ; hiện dần.
3. **lec12-s01-09:**
   - "riêng Finance" → "lọc sau";
   - xử lý chữ "phép so";
   - thêm hợp và hiệu;
   - tách trang câu hỏi / lời giải.
4. **lec12-s01-06 và s01-02:**
   - hình khối liền / khối rời;
   - nhãn cho ba dòng số;
   - đặt tên "một lần đọc rời = 4,1 ms" và "t_S = 40·t_T".
5. **Đầu và cuối mạch:** câu móc ở lec12-s01-01, bản đồ lộ trình ở lec12-s01-05, trang bài tập 12.1.

---

## Chấm điểm

Vẫn còn ô "không rút ra được từ trang chiếu" ở lec12-s01-04b, s01-07 và s01-09, nên hai tiêu chí đầu chưa thể lên 9. Ý 3 cũng chưa đầy đủ (số 4 ở lec12-s01-04b), nên "Liên kết ví dụ–toán" chưa thể lên 9. "Hiểu trực quan thuật toán" tăng nhẹ nhờ nhãn [lo, hi].

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

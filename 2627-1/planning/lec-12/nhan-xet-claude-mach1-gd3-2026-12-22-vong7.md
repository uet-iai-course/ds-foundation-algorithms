# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 12 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-11, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc lần lượt 12 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và các phần liên quan của `cac-mach-khac.md` (s02-01 đến s02-03, s04-00b, s06-01b, s06-05).

**Tóm tắt:** vòng này sửa nhiều hơn vòng trước. Năm thay đổi rõ nhất:
- lec12-s01-06 có thêm hình hai làn "liền / rời".
- lec12-s01-04b đã hiện dần theo lượt bấm (4 lượt) và đã dời nhãn "8,2 ms" ra khỏi vạch 10 ms.
- lec12-s01-07 đã ghi phép so ở từng bước nhị phân.
- lec12-s01-01 có câu móc "44 ms".
- Có thêm trang bài tập lec12-s01-11 (Bài tập 12.1).

Có ba trang chưa động tới: lec12-s01-09, lec12-s01-10 và lec12-s01-05. Lỗi nội dung đáng lo nhất vẫn nằm ở lec12-s01-09. Trang này cho "giao trước 4,1 ms", nhỏ hơn "quét 4,4 ms" ở lec12-s01-08. Nhưng lec12-s06-01b kết luận điều ngược lại cho chính truy vấn này: chỉ mục 12,3 ms, quét 4,4 ms, chọn quét.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa, được đọc theo khối. Mỗi lần nhảy tới chỗ mới (định vị) mất 4 ms, còn truyền một khối chỉ mất 0,1 ms. Vì vậy cái đắt là số lần nhảy, không phải số khối. Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, tức mỗi truy vấn chỉ có 10 ms. Trong khi đó, quét bảng `takes` mất 44 ms, tìm nhị phân 36,9 ms, nên cần một cấu trúc (chỉ mục) chỉ ra vài khối cần đọc, cho một khóa, một khoảng hay nhiều điều kiện.

Phần này đi qua các bước:
1. mô hình chi phí (s01-02, s01-06);
2. ví dụ 4 khối, nơi quét lại thắng (s01-07, s01-08);
3. bảng 400 khối với mốc 10 ms (s01-04b);
4. bài toán nhiều điều kiện (s01-09);
5. bảng ứng dụng (s01-10);
6. bài tập (s01-11);
7. câu hỏi trung tâm (s01-05).

Ý đồ **kể lại được**. Câu móc ở s01-01 ("thay vì quét cả bảng trong 44 ms") giúp sinh viên thấy vấn đề sớm hơn. Nhưng đích 10 ms vẫn phải tới trang thứ 8 (lec12-s01-04b) mới xuất hiện. Ở s01-01, con số 44 ms cũng chưa có gì để so: sinh viên chưa biết 44 ms là nhiều hay ít.

### 2. Từng phương pháp

**Quét tuyến tính (lec12-s01-06, s01-07, s01-08, s01-04b)**
- Ý tưởng: định vị một lần ở khối đầu, rồi đọc liền các khối sau.
- Từng bước: nhảy tới khối 1 (mũi tên xuống), rồi đọc liền khối 1 → 4 (mũi tên ngang dài). Hình "liền" ở s01-06 cho thấy cảnh này: một đoạn lam dài rồi 10 lát cam mỏng.
- Vì sao giải được: chỉ tốn một lần định vị.
- Khác nhị phân: không phải chờ so xong mới biết đọc khối nào tiếp.
- Quét có dừng khi gặp khóa không, và trung bình tốn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s01-04b, s01-07)**. Trang chỉ ghi "xấu nhất".

**Tìm nhị phân trên khối (lec12-s01-07, s01-08)**
- Ý tưởng: đọc khối giữa, so mã cần tìm với các khóa của khối đó, rồi bỏ nửa không thể chứa mã.
- Từng bước, nay đã đọc được trên hình:
  - ① đoạn [1, 4], đọc khối 2, thấy 76766 > 33456 nên đi sang phải;
  - ② đoạn [3, 4], đọc khối 3, thấy 76766 > 76543;
  - ③ đoạn [4, 4], đọc khối 4, có 76766.
- Thanh thời gian ở s01-08 cho thấy mỗi bước là một đoạn định vị dài cộng một lát truyền mỏng.
- Vì sao giải được: số khối đọc chỉ tăng theo log.
- Khác quét: đọc ít khối hơn nhưng định vị nhiều lần hơn.
- Còn thiếu, **không rút ra được từ trang chiếu (lec12-s01-07)**:
  - 33456 và 76543 là *khóa lớn nhất* của khối giữa. Sinh viên phải tự nhận ra đó là số cuối của khối.
  - "Giữa" của [1, 4] là 2, tức làm tròn xuống.
  - Nếu mã nhỏ hơn khóa nhỏ nhất của khối giữa thì làm gì.

  Sinh viên kể được các bước, nhưng chưa kể được *quy tắc*.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được: 5 lần đọc rời, theo hàng nhãn "1: gốc, 2: mức 2, 3: mức 3, 4: lá, 5: bản ghi". Nhờ hàng nhãn này, sinh viên đoán được số 4 trong "4+1" là bốn tầng cây. Khi ba tầng trên nằm trong bộ đệm (nhãn "đệm ô 1–3: 0 ms") thì còn 2 lần, 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao 400 khối cho đúng 4 tầng;
  - vì sao mỗi tầng chỉ tốn một khối;
  - vì sao ba tầng trên vừa bộ đệm;
  - vì sao cây (5 lần) ít hơn nhị phân (9 lần).

  Trang cũng không có dòng nào trỏ sang mạch 2.

**Lọc sau và giao trước (lec12-s01-09)**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi.
  - Giao trước: lấy phần chung {9}, chỉ đọc khối 3.
  - Lọc sau: đọc các khối chứa bản ghi Finance (ô 2, 9, tức khối 1 và 3), rồi kiểm lương.
- Kể lại được ở mức "2 khối so với 1 khối". Còn thiếu, **không rút ra được từ trang chiếu (lec12-s01-09)**:
  - Đọc tập định danh tốn bao nhiêu. Chữ xám "chưa kể đọc danh sách" không cho con số, và dùng "danh sách" trong khi dòng Đầu vào gọi là "tập định danh".
  - "Phép so" trong dòng Mô hình được đếm ở đâu.
  - "Hoặc", "không" chạy thế nào.
  - Bảng này chỉ có 4 khối, nên quét chỉ mất 4,4 ms (s01-08). Vậy giao trước có thật sự thắng quét không?

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10):** chỉ biết cấu trúc nào dùng cho truy vấn nào. Với trang ứng dụng ở phần mở đầu thì chấp nhận được.

### 3. Từng công thức chính

**s01-02**
- **n_r / f_r = b_r**: 10 000 bản ghi chia 25 bản ghi mỗi khối ra 400 khối. Kể lại được. `takes` chứa gì thì vẫn chưa có lời mô tả.
- **⌊log₂ s⌋ + 1**: số lần so tối đa khi mỗi lần bỏ một nửa, 8 → 4 → 2 → 1. Kể lại được.

**s01-06: b·t_T + S·t_S**
- Phần cam là số khối truyền nhân 0,1 ms; phần lam là số lần định vị nhân 4 ms. Màu trong công thức trùng màu thanh, nên công thức tự làm chú giải cho hình. Kể lại được.
- Hai dòng "b = 10" nay ứng đúng với hai làn "liền" (5 ms) và "rời" (41 ms). Đây là cải thiện rõ.
- Còn thiếu: "rời" ứng với tình huống thật nào (ví dụ đọc 10 bản ghi rải rác qua chỉ mục). Cụm "một lần đọc rời = 4,1 ms" dùng suốt s01-04b và s01-09 cũng chưa được đặt tên.

**s01-08: 3 = ⌊log₂ 4⌋ + 1; 0,4 + 4 = 4,4 < 12,3 = 0,3 + 12**
- Kể lại được: quét truyền 4 khối, định vị 1 lần; nhị phân truyền 3 khối, định vị 3 lần.

**s01-04b**
- **1 000/100 = 10 ms**: ngân sách cho mỗi truy vấn. Kể lại được. Nhãn "≤ 2 lần đọc rời" ở vạch 10 ms thì phải tự chia 10/4,1.
- **k·(0,1 + 4) với k = 9, 5, 2**:
  - 9 = ⌊log₂ 400⌋ + 1: kể lại được;
  - 2 = 5 − 3: kể lại được;
  - 4 trong "4 + 1": đoán được là 4 tầng nhờ hàng nhãn ở hình, nhưng vì sao là 4 thì **không rút ra được từ trang chiếu (lec12-s01-04b)**;
  - bốn phương trình không ghi tên phương pháp, phải dò tổng sang hình.

**s01-09: {2, 9} ∩ {9, 12} = {9}; 2·4,1 và 1·4,1**
- Kể lại được là "số khối rời × 4,1 ms".
- Khi tính đủ chi phí, và khi so với quét, kết quả thế nào: **không rút ra được từ trang chiếu (lec12-s01-09)**.

**s01-11: S = 400: 400(0,1 + 4) = 1 640 ms**
- Kể lại được: mỗi khối một lần đọc rời.

**Sửa trước hết, theo các chỗ "không rút ra được":**
1. lec12-s01-09: chi phí khi tính đủ, và phép so với quét.
2. lec12-s01-04b: vì sao có 4 tầng, mỗi tầng một khối.
3. lec12-s01-07: quy tắc so với khóa lớn nhất, khóa nhỏ nhất của khối giữa.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Hiện trạng |
|---|---|---|
| lec12-s01-04b | (C) Dời "8,2 ms" khỏi vạch 10 ms | **Đã làm, tốt.** Nhãn "8,2 ms ✓" nằm dưới khung viền đậm, bên trái vạch, có khoảng trống. |
| lec12-s01-04b | Hiện dần | **Làm phần lớn.** Bốn phương trình hiện ở bấm 1–4. `mach.md` không ghi lượt bấm cho các lớp hình, nên tôi không kiểm được từng làn có hiện cùng phương trình của nó hay không. Nếu chưa, nên ghép làn với phương trình. |
| lec12-s01-04b | Ngoặc "4 mức + 1 bản ghi"; hình cây nhỏ; tên phương pháp ở từng phương trình; "trung bình" của quét | Chưa làm. Ngoặc vẫn là "4+1". |
| lec12-s01-06 | Hình khối liền / rời | **Đã làm, tốt.** Hai làn cùng tỉ lệ; màu lam và cam trùng màu công thức; nhãn "1 định vị", "10 định vị", "10 khối". Đây là sửa có giá trị nhất của vòng này. |
| lec12-s01-06 | Vế trái "Thời gian đọc ="; nhãn cho ba dòng số | **Làm một nửa.** Dòng 1 có "takes"; hai dòng sau nối được với làn "liền / rời". Vế trái chưa có. |
| lec12-s01-07 | Phép so dưới ①②③ | **Làm phần lớn.** Có "[1, 4] 76766 > 33456"… nhưng chưa nói 33456 là khóa lớn nhất của khối 2, và chưa ghi "→ bỏ khối 1–2". |
| lec12-s01-07 | Làm mờ khối bị bỏ, hiện dần ①②③; "1 lần định vị" cạnh mũi tên quét; tên giảng viên | Chưa làm. Trang không có lượt bấm. |
| lec12-s01-01 | Câu móc 44 ms / 10 ms | **Làm một nửa.** Có 44 ms, chưa có 10 ms. |
| Cuối mạch | Trang Bài tập 12.1 | **Đã làm.** Có lec12-s01-11, đúng mã bài mà lec12-s06-05 gán cho "Mở đầu". Còn vấn đề về vị trí và gợi ý (mục D). |
| lec12-s01-09 | (A′) Dòng tính đủ "12,3 = 12,3"; "danh sách" → "tập định danh"; nhãn "khoa = Finance", "lương = 80 000"; "khối 1, 3" cho lọc sau; chữ "phép so" | **Chưa làm.** Trang giữ nguyên. |
| lec12-s01-08 | Câu nối "bảng 400 khối thì sao?"; "3 × (4 + 0,1)" | Chưa làm (vế "0,3 + 12" đã tách truyền và định vị ở mức chấp nhận được). |
| lec12-s01-02 | "t_S = 40·t_T; một lần đọc rời = 4,1 ms"; mô tả `takes`; dòng "Hàm băm" | Chưa làm |
| lec12-s01-10 | Cột "Học ở mạch"; truy vấn cụ thể | Chưa làm |
| lec12-s01-05 | Lượng hóa "vài khối"; bản đồ lộ trình | Chưa làm |

**Tóm lại:** các sửa về hình (s01-06, s01-04b) và về bước chạy (s01-07) đều đúng hướng và làm khá kỹ. Nhưng lec12-s01-09 là trang có mâu thuẫn nội dung với mạch 6, và trang này chưa được sửa.

---

## Vấn đề còn lại và vấn đề mới

### A. lec12-s01-09 dạy một kết luận mà mạch 6 phủ định (ưu tiên cao nhất)

Lý do để ưu tiên:
- Trên cùng bảng giảng viên 4 khối, s01-08 vừa cho **quét 4,4 ms**.
- s01-09 cho **giao trước 4,1 ms**, nên sinh viên sẽ hiểu là giao trước thắng quét.
- lec12-s06-01b lại ghi cho đúng truy vấn "Finance, lương 80 000": chỉ mục 12,3 ms, quét 4,4 ms, **chọn quét ✓**.

Tính đủ theo cách của lec12-s04-00b, mỗi tập định danh tốn một lần đọc rời:
- lọc sau = L₁ + khối 1 + khối 3 = 12,3 ms;
- giao trước = L₁ + L₂ + khối 3 = 12,3 ms;
- quét = 4,4 ms.

Dòng chữ xám "chưa kể đọc danh sách" không đủ sức gỡ mâu thuẫn này.

**Đề xuất:** đổi phần dưới hình thành ba thanh thời gian cùng tỉ lệ, giống kiểu lec12-s04-00b, hiện ở 3 lượt bấm:
- **Bấm 1:** "lọc sau: L₁, khối 1, khối 3". Ba ô 4,1 ms, tổng 12,3 ms. Từ ô 2 và ô 9 ở hàng Finance có mũi tên mảnh lên khối 1 và khối 3.
- **Bấm 2:** "giao trước: L₁, L₂, khối 3". Ba ô, tổng 12,3 ms. Ngoặc dưới L₂ ghi "+1 đọc L₂"; ngoặc dưới khối 3 ghi "−1 khối".
- **Bấm 3:** "quét: 1 định vị + 4 khối liền". 4,4 ms, viền đậm ✓. Chú thích: *"Bảng nhỏ: quét thắng. Giao trước thắng khi nào? → mạch 4 (16,4 so với 12,3 ms)."*

Đồng thời sửa nhãn:
- ngoặc dưới tập thứ nhất: "Finance" → "khoa = Finance";
- ngoặc dưới tập thứ hai: `salary`=80 000 → "lương = 80 000", cho trùng với hai nhãn hàng của hình;
- dòng "Mô hình: khối đọc, phép so": bỏ "phép so", hoặc thêm cạnh phép giao "trong bộ nhớ: ≤ 3 phép so ≈ 0 ms".

Thông điệp mới vừa khớp với lec12-s06-01b, vừa phục vụ mục tiêu 5 ở s01-03 ("nêu giả thiết làm nó hỏng").

### B. lec12-s01-04b: con số 4 và câu nối từ 4 khối sang 400 khối

- Ngoặc dưới "5" ghi "4 tầng cây + 1 bản ghi". Thêm dòng nhỏ: "mỗi nút là 1 khối, ≥ 10 nhánh: 10 000 khóa → ≤ 4 tầng; 3 tầng trên ≤ 111 nút, vừa bộ đệm (chứng minh: mạch 2)".
- **Hình cây nhỏ đề xuất**, đặt dưới làn B+-Tree:
  - 4 tầng, mỗi tầng vẽ vài ô;
  - một đường đậm đi từ gốc xuống lá, mỗi tầng qua đúng một ô, ghi số 1–4 trùng số ô trên làn;
  - ba tầng trên tô nền tím, ghi "trong bộ đệm" (giống hình ở lec12-s02-17b).
- Ghi tên phương pháp ở đầu mỗi phương trình, cùng màu với làn: "quét:", "nhị phân:", "cây, đệm rỗng:", "cây, đệm 3 tầng:".
- Thêm một câu ở lượt bấm 2: *"4 khối: quét thắng (4,4 < 12,3). 400 khối: nhị phân thắng (36,9 < 44), nhưng cả hai đều > 10 ms."* Câu này cũng là cầu nối còn thiếu giữa s01-08 và s01-04b.

### C. lec12-s01-07: biến các bước chạy thành quy tắc

- Dưới mỗi nhãn ghi lý do:
  - ① "76766 > 33456 = khóa lớn nhất khối 2 → bỏ khối 1, 2";
  - ② "76766 > 76543 → bỏ khối 3";
  - ③ "33456 < 76766 ≤ 98345 → khối 4 chứa".
- Ba bước hiện ở ba lượt bấm; các khối bị bỏ chuyển sang xám.
- Ghi "1 định vị, đọc liền 4 khối" cạnh mũi tên quét.
- Hình đang chiếm chưa tới nửa trang và chữ trong hình rất nhỏ, khoảng một nửa cỡ chữ thân trang. Nên phóng to hình, đưa câu hỏi lên trên, và dùng khoảng trắng phía trên tiêu đề.

### D. lec12-s01-11: bài tập mới

- Đúng mã 12.1 và đúng vị trí trong bảng lec12-s06-05. Dòng "Nhắc lại" (44 so với 1 640 ms) cho đúng số liệu cần dùng.
- Phần "Câu hỏi" thực ra là một câu khẳng định. Nên viết: *"Lưu tệp trên các khối liền: đọc tuần tự chỉ 1 định vị (44 ms thay vì 1 640 ms)."* Hai câu (a), (b) mới là câu hỏi.
- Ý (b), về cách hệ điều hành cấp phát, không có trong bài giảng. Nên có gợi ý nhỏ: "gợi ý: tệp lớn dần, tệp bị xóa để lại lỗ; cấp theo đoạn nhiều khối liền".
- Công thức dòng "Nhắc lại" chạy sát mép phải, chữ "ms" gần chạm mũi tên điều hướng. Nên xuống hai dòng.
- Bài tập chỉ luyện mô hình chi phí, chưa luyện điều mạch vừa dạy là quét ↔ nhị phân và lọc sau ↔ giao trước. Nên thêm một câu tự kiểm trên lớp. Đáp số đã kiểm:
  - (i) b_r nhỏ nhất để nhị phân (xấu nhất) nhanh hơn quét (xấu nhất). Đáp số: 330, vì 9·4,1 = 36,9 < 4 + 33 = 37;
  - (ii) "Finance **hoặc** lương = 80 000": đọc khối nào? Đáp số: {2, 9, 12} → khối 1, 3, 4, tức 12,3 ms chưa tính đọc tập định danh; quét 4,4 ms vẫn thắng.

### E. Thứ tự cuối mạch

Hiện tại trang bài tập (s01-11) đứng trước "Vấn đề trung tâm" (s01-05). Nên đưa s01-05 lên ngay sau s01-10, để chốt phần mở đầu, và để bài tập đứng cuối mạch đúng như NT-DSFA-14. Đồng thời lượng hóa s01-05:
- đổi "vài khối" thành "≤ 2 lần đọc rời (10 ms)";
- đổi khung chữ thành bảng ba hàng (một khóa / khoảng / nhiều điều kiện) × ba cột (hiện có: 44 hoặc 36,9 ms / đích ≤ 10 ms / học ở mạch nào), mỗi hàng hiện ở một lượt bấm.

### F. Các trang nhỏ còn lại

- **lec12-s01-01:** thêm vế đích: "…44 ms; hệ đăng ký cần ≤ 10 ms."
- **lec12-s01-02:**
  - thêm "t_S = 40·t_T; **một lần đọc rời = 4 + 0,1 = 4,1 ms**";
  - mô tả `takes` bằng lời: "mỗi dòng: một sinh viên đăng ký một lớp";
  - dòng "Hàm băm": ghi "(mạch 3)".
- **lec12-s01-06:**
  - thêm vế trái "Thời gian đọc =";
  - dưới làn "rời" ghi "mỗi ô = 1 lần đọc rời = 4,1 ms". Từ đây đến hết mạch, cụm này đã có tên.
- **lec12-s01-03 và s01-04:** mục tiêu 4 ghi "danh sách đảo", còn mục lục ghi "chỉ mục đảo". Nên thống nhất một tên.
- **lec12-s01-10:** thêm cột "Học ở" (mạch 2, 3, 4, 5). Truy vấn bitmap và chỉ mục đảo nên cụ thể hơn, ví dụ "đếm giảng viên Comp. Sci. hoặc Physics"; "tài liệu có ≥ 2 trong 3 từ data, clean, base".

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu. Quét và nhị phân là thuật toán phụ, dùng làm mốc so sánh; mã giả của chúng nằm ở lec12-s02-02. Các chỗ lệch còn lại:

1. **Móc trước bài toán** (s01-01 → s01-04): đã khá hơn nhờ câu 44 ms, nhưng đích 10 ms vẫn tới trang thứ 8 mới có.
2. **Bài toán 1 → ví dụ → ứng dụng** (s01-06 → s01-07, s01-08 → s01-04b) đúng thứ tự. Tuy vậy:
   - s01-04b dùng B+-Tree, đệm 3 mức và "4 tầng" trước khi có ý tưởng, mà không trỏ tới mạch 2;
   - thiếu câu nối từ 4 khối sang 400 khối (mục B).
3. **Tính chất của bài toán:** "định vị đắt gấp 40 lần truyền" nay *thấy* được qua hình s01-06, nhưng chưa được phát biểu. Câu này nằm ở lec12-s02-01; nên có một dòng ở s01-02 hoặc s01-06.
4. **Vòng rút gọn của quét và nhị phân:**
   - quy tắc so với khoảng khóa chưa phát biểu (s01-07);
   - không có mã giả, cũng không có dòng trỏ "mã giả: lec12-s02-02";
   - chạy tay (s01-07) đi trước mã giả một mạch. Nên ghi rõ s01-07 là câu hỏi *đo chi phí*;
   - chưa có tốt nhất (1 lần đọc rời, 4,1 ms) và trung bình (quét có dừng ≈ 24 ms).
5. **Bài toán 2 (s01-09):**
   - bài toán và ví dụ dồn vào một trang, không có cặp câu hỏi / lời giải như s01-07 / s01-08;
   - "hoặc", "không" có trong đầu vào nhưng không có ví dụ;
   - kết luận ngầm lệch với lec12-s06-01b (mục A);
   - ứng dụng của bài toán 2 bị gộp vào bảng chung ở s01-10.
6. **Hiện dần:** mới có ở s01-04b. Ba trang hình nhiều lớp là s01-06, s01-07, s01-09 vẫn hiện cùng lúc, trong đó s01-07 và s01-09 cần hiện dần nhất.
7. **Bài tập cuối mạch:** đã có (s01-11), nhưng đứng trước s01-05 và chưa luyện hai phép so chính của mạch (mục D, E).

---

## Ưu tiên sửa

1. **lec12-s01-09:** ba thanh "lọc sau 12,3 / giao trước 12,3 / quét 4,4 ✓" hiện dần; sửa nhãn "khoa =", "lương ="; đổi "danh sách" thành "tập định danh".
2. **lec12-s01-04b:** ngoặc "4 tầng cây + 1 bản ghi", kèm dòng giải thích và chỗ trỏ mạch 2; tên phương pháp ở từng phương trình; câu "4 khối: quét thắng; 400 khối: nhị phân thắng, cả hai > 10 ms"; hình cây nhỏ.
3. **lec12-s01-07:** quy tắc "so với khóa lớn nhất / nhỏ nhất của khối giữa", làm mờ khối bị bỏ, hiện dần ①②③, phóng to hình.
4. **Cuối mạch:** đưa s01-05 lên trước s01-11, lượng hóa s01-05; thêm gợi ý và một câu tự kiểm vào s01-11.
5. **lec12-s01-02, s01-06:** đặt tên "một lần đọc rời = 4,1 ms"; thêm vế trái "Thời gian đọc ="; đích 10 ms ở s01-01.

---

## Chấm điểm

Vòng này có tiến bộ thật ở hình và ở bước chạy, nên tăng điểm như sau:
- **Trực quan hóa** tăng: có hình liền / rời ở s01-06, hiện dần ở s01-04b, nhãn 8,2 ms đã sạch.
- **Hiểu trực quan thuật toán** tăng: s01-07 đã có phép so ở từng bước.
- **Mạch dẫn dắt** và **Từ lý thuyết đến thuật toán** tăng: có câu móc ở s01-01 và có trang bài tập.

Tuy vậy, vẫn còn chỗ "không rút ra được từ trang chiếu" ở lec12-s01-04b, s01-07 và s01-09. Vì thế "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể lên 9. Ý 3 cũng chưa làm được đầy đủ: thiếu nguồn gốc số 4 ở s01-04b và chi phí tính đủ ở s01-09. Thêm nữa, s01-09 dạy một so sánh mà lec12-s06-01b đảo ngược, nên "Liên kết ví dụ–toán" giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

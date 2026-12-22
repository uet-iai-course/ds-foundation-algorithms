# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 11 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 11 ảnh trong `trang/` theo đúng thứ tự trình chiếu, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Trong `mach.md` của mạch này không có dấu ⟨bấm k⟩ nào, nên không trang nào hiện dần theo lượt bấm.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và được đọc theo khối. Mỗi lần nhảy tới một chỗ mới (định vị) tốn 4 ms, còn mỗi khối truyền về chỉ tốn 0,1 ms. Vì vậy thời gian đọc phụ thuộc chủ yếu vào số lần nhảy. Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, tức mỗi truy vấn chỉ có 10 ms, nghĩa là tối đa 2 lần đọc rời. Quét bảng `takes` mất 44 ms, tìm nhị phân mất 36,9 ms, cả hai đều vượt mức. Vì vậy cần một cấu trúc (chỉ mục) chỉ ra vài khối phải đọc, cho một khóa, một khoảng hay nhiều điều kiện.

Phần này đi theo thứ tự: quy ước chi phí → bài toán 1 và công thức thời gian → ví dụ 4 khối (quét lại thắng) → tình huống 400 khối với mốc 10 ms → bài toán 2 (giao tập định danh trước khi đọc) → bảng ứng dụng → câu hỏi trung tâm.

Ý đồ **kể lại được** từ trang chiếu. Thiếu duy nhất một câu móc ở đầu mạch: sinh viên chỉ biết đích 10 ms khi tới trang thứ 8 (lec12-s01-04b).

### 2. Từng phương pháp

**Quét tuyến tính (lec12-s01-07, s01-08, s01-04b)**
- Ý tưởng: nhảy tới khối đầu một lần, rồi đọc liền các khối kế tiếp.
- Từng bước: định vị khối 1, đọc lần lượt các khối cho tới khi gặp mã cần tìm. Trên hình là mũi tên "quét" chĩa vào khối 1 và mũi tên dài nằm dưới bốn khối.
- Vì sao giải được: chỉ tốn một lần định vị, mà định vị là phần đắt.
- Khác tìm nhị phân: không cần so xong một khối mới biết khối tiếp theo.
- Nhãn "xấu nhất" (lec12-s01-04b) cho biết 44 ms là trường hợp đọc hết bảng. Quét có dừng sớm khi tìm theo khóa chính hay không, và trung bình tốn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s01-04b)**.

**Tìm nhị phân trên khối (lec12-s01-07, s01-08)**
- Ý tưởng: đọc khối giữa, bỏ nửa không chứa khóa.
- Từng bước, theo các nhãn mới: ① khối giữa là khối 2, ② khối giữa là khối 3, ③ khối 4, thấy. Phải so xong một khối mới biết khối kế, nên mỗi lần đọc phải định vị lại. Thanh thời gian ở lec12-s01-08 cho thấy rõ điều này: ba đoạn định vị, mỗi đoạn có lát truyền nằm ngay sau.
- Vì sao giải được: số khối phải đọc giảm theo log.
- Khác quét: đọc ít khối hơn nhưng phải định vị nhiều lần hơn.
- Nhãn "giữa = 2", "giữa = 3" là tiến bộ: sinh viên thấy được *khối nào* được đọc. Nếu tự đối chiếu số thì có thể đoán được lý do (76766 lớn hơn 33456, khóa cuối khối 2, nên sang phải). Tuy vậy, hai điều sau **không rút ra được từ trang chiếu (lec12-s01-07)**:
  - quy tắc "so v với khóa nhỏ nhất / lớn nhất của khối giữa";
  - đoạn khối còn lại sau mỗi bước ([1, 4] → [3, 4] → [4, 4]), và vì sao giữa của [3, 4] là 3.

  Trang lec12-s01-02 chỉ nói "so giữa, bỏ nửa" cho *phần tử*, chưa nói cho *khối*.

**B+-Tree, đệm rỗng và đệm 3 mức (lec12-s01-04b)**
- Đọc được từ trang:
  - tra cứu đi qua 5 lần đọc rời: gốc, mức 2, mức 3, lá, bản ghi;
  - "5 = 4 + 1" là 4 mức cây cộng 1 khối bản ghi;
  - khi 3 mức trên nằm sẵn trong bộ đệm thì còn "2 = 5 − 3" lần đọc, mất 8,2 ms, dưới mốc 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s01-04b):**
  - B+-Tree là gì;
  - vì sao bảng 400 khối cho cây **4** mức (số 4 trong "4 + 1" không có nguồn gốc);
  - vì sao mỗi mức chỉ tốn một lần đọc;
  - vì sao 3 mức trên vừa bộ đệm;
  - vì sao cây đọc ít hơn tìm nhị phân (5 so với 9).

  Trang cho kết quả nhưng không cho cơ chế.

**Giao tập định danh trước khi đọc (lec12-s01-09)**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi. Giao các tập này trước, rồi chỉ đọc khối chứa phần giao.
- Từng bước, theo lưới:
  - hàng "khoa = Finance" đánh dấu ô 2 (Wu) và ô 9 (Singh);
  - hàng "lương = 80 000" đánh dấu ô 9 và ô 12 (Kim);
  - phần giao là ô 9, nằm ở khối 3, nên chỉ đọc 1 khối (1·4,1 = 4,1 ms);
  - nếu chỉ dùng Finance thì phải đọc khối 1 và khối 3 (2·4,1 = 8,2 ms).

  Nhãn thuộc tính và phép nhân giờ đã có, nên kể lại được trọn phần này.
- **Không rút ra được từ trang chiếu (lec12-s01-09):**
  - "riêng Finance" nghĩa là gì: đọc khối của Finance rồi kiểm lương tại chỗ;
  - mỗi chỉ mục trả tập định danh bằng cách nào;
  - tính giao tốn bao nhiêu "phép so", trong khi dòng "Mô hình" có nhắc tới phép so;
  - "hoặc", "không" chạy thế nào, dù đầu vào có nêu hai phép này;
  - bảng này có phải chính bảng 12 mã ở lec12-s01-07 hay không.

**Băm, trộn định danh, bitmap, chỉ mục đảo (lec12-s01-10)**
- Biết mỗi cấu trúc dùng cho truy vấn nào. Ý tưởng và cách chạy thì **không rút ra được từ trang chiếu (lec12-s01-10)**. Ở một trang ứng dụng mở đầu, điều này chấp nhận được.

### 3. Từng công thức chính

- **n_r / f_r = b_r** (lec12-s01-02): số bản ghi chia số bản ghi một khối ra số khối; `takes` có 10 000/25 = 400 khối. Kể lại được. Tuy nhiên `takes` chỉ có lược đồ cột; phải tới lec12-s01-04b mới biết đó là bảng của hệ đăng ký môn học.
- **⌊log₂ s⌋ + 1** (lec12-s01-02): số lần so tối đa khi mỗi lần bỏ một nửa; dãy 8 → 4 → 2 → 1 cho 4 lần. Kể lại được.
- **b·t_T + S·t_S** (lec12-s01-06): phần (1), màu cam, là số khối truyền nhân 0,1 ms; phần (2), màu xanh, là số lần định vị nhân 4 ms. Kể lại được.
  - Ba dòng số không có nhãn tình huống: chỉ dòng đầu ghi `takes`. Dòng "Trực quan" giúp ghép dòng 2 với "khối liền" và dòng 3 với "khối rời".
  - Tình huống thật nào phải đọc 10 khối rời thì **không rút ra được từ trang chiếu (lec12-s01-06)**.
- **3 = ⌊log₂ 4⌋ + 1; 0,4 + 4 = 4,4 < 12,3 = 0,3 + 12** (lec12-s01-08): quét có 4 khối truyền và 1 lần định vị; tìm nhị phân có 3 khối truyền và 3 lần định vị. Kể lại được, có hai thanh thời gian cùng tỉ lệ đi kèm.
- **1 000/100 = 10 ms** (lec12-s01-04b): ngân sách thời gian cho mỗi truy vấn. Kể lại được.
- **k·(0,1 + 4) với k = 9, 5, 2** (lec12-s01-04b): k lần đọc rời, mỗi lần 4,1 ms.
  - Số 9 giờ có ngoặc "⌊log₂ 400⌋ + 1": nối thẳng với công thức ở lec12-s01-02. **Tốt.**
  - Số 2 có ngoặc "5 − 3": kể được.
  - Số 5 có ngoặc "4 + 1", nhưng số 4 từ đâu ra thì **không rút ra được từ trang chiếu (lec12-s01-04b)**.
  - Các dòng phương trình vẫn không ghi tên phương pháp. Sinh viên phải dò tổng (44; 36,9; 20,5; 8,2) sang hình mới biết dòng nào ứng với làn nào.
- **{2, 9} ∩ {9, 12} = {9}; 2·4,1 = 8,2; 1·4,1 = 4,1** (lec12-s01-09): phần giao là những bản ghi thỏa cả hai điều kiện; chi phí là số khối rời nhân 4,1 ms. Kể lại được. Ngoặc dưới {9, 12} vẫn chỉ ghi "80 000", không khớp nhãn hàng "lương = 80 000".

**Những chỗ cần sửa trước hết**, theo các ô "không rút ra được":
1. lec12-s01-04b: nguồn gốc của "4 mức" và cơ chế "mỗi mức một khối".
2. lec12-s01-07: quy tắc so với khóa lớn nhất của khối và đoạn [lo, hi] còn lại.
3. lec12-s01-09: nghĩa của "riêng Finance", chi phí phép so, cách chạy "hoặc" và "không".

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước (mục ưu tiên) | Hiện trạng | Đánh giá |
|---|---|---|---|
| lec12-s01-04b | Sửa chữ "xấu nhất" đè chú giải | **Sửa, tốt** | Dời xuống dưới "44 ms" và "36,9 ms" |
| lec12-s01-04b | Nhãn nguồn gốc cho 9, 5, 2 | **Làm, khá** | Có ngoặc "⌊log₂ 400⌋+1", "4+1", "5−3". Chưa nói số 4 từ đâu; chưa ghi tên phương pháp ở từng dòng |
| lec12-s01-04b | Lát truyền màu cam cuối mỗi ô | **Làm, tốt** | Màu giờ khớp chú giải và khớp lec12-s01-08 |
| lec12-s01-04b | Hình cây nhỏ "4 mức, 3 mức trên trong đệm" | Chưa làm | B+-Tree vẫn xuất hiện trước định nghĩa |
| lec12-s01-04b | Nhãn "gốc … bản ghi" xếp một hàng | Chưa làm | Vẫn viết xiên. Nhãn "mức 3" bị vạch 10 ms cắt ngang, và khối nhãn xiên chen sát tiêu đề "B+-Tree, đệm 3 mức" (**lỗi dàn trang mới lộ rõ**) |
| lec12-s01-04b | Ghi rõ truy vấn mẫu | Chưa làm | |
| lec12-s01-04b | Hiện dần từng làn | Chưa làm | |
| lec12-s01-07 | Chú thích các bước ①②③ | **Một phần** | Có "giữa = 2", "giữa = 3", "thấy". Chưa có [lo, hi] và phép so với Kmax |
| lec12-s01-07 | "1 lần định vị" trên đường quét | Chưa làm | |
| lec12-s01-07 / s01-09 | Nối mã với tên để thấy cùng một bảng | Chưa làm | |
| lec12-s01-09 | Nhãn "lương = 80 000" | **Làm** | Có ở nhãn hàng; ngoặc dưới công thức vẫn chỉ ghi "80 000" |
| lec12-s01-09 | Phép tính 2·4,1 và 1·4,1 | **Làm, tốt** | |
| lec12-s01-09 | Tên bảng, hàng dữ liệu khoa/lương để tự kiểm | Chưa làm | |
| lec12-s01-09 | Hợp, hiệu; phép so; tách câu hỏi / lời giải | Chưa làm | |
| lec12-s01-06 | "Thời gian đọc =", nhãn ba dòng, hình khối liền/rời | Chưa làm | |
| lec12-s01-02 | t_S = 40·t_T; mô tả `takes`; dòng "Hàm băm"; trỏ tới mã giả | Chưa làm | |
| lec12-s01-01 | Câu móc 44 ms / 10 ms | Chưa làm | |
| lec12-s01-08 | Câu nối "bảng lớn thì sao?"; nhãn "truyền" ở cả ba lát | Chưa làm | |
| lec12-s01-10 | Cột "Học ở mạch"; truy vấn cụ thể hơn | Chưa làm | |
| lec12-s01-05 | Lượng hóa "vài khối"; bản đồ lộ trình | Chưa làm | |
| Cuối mạch | Trang bài tập (12.1) | Chưa làm | |
| Toàn mạch | Hiện dần theo lượt bấm | Chưa làm | Vẫn không có ⟨bấm⟩ nào |

**Tóm lại:** vòng này làm khoảng 7 trên hơn 30 đề xuất, tập trung ở ba trang ưu tiên 1–3 (lec12-s01-04b, s01-07, s01-09). Các sửa đó đúng hướng và làm sạch:
- ngoặc "⌊log₂ 400⌋+1" nối lec12-s01-04b với lec12-s01-02;
- phép nhân 2·4,1 và 1·4,1 làm lec12-s01-09 kể lại được trọn;
- lát cam khiến màu nhất quán giữa các hình.

Nhưng cả ba trang đều mới sửa ở mức *nhãn*, chưa tới mức *cơ chế*: chưa có hình cây, chưa có [lo, hi], chưa có phép so. Các ưu tiên 4–6 (s01-06, s01-02, bài tập, lộ trình) chưa đụng tới.

---

## Vấn đề còn lại theo trang

### lec12-s01-01
- Thêm một dòng móc dưới câu định nghĩa: *"Quét bảng đăng ký học: 44 ms. Hệ cần ≤ 10 ms."* Có dòng này thì sinh viên biết đích ngay từ đầu, thay vì phải chờ tới trang thứ 8.

### lec12-s01-02
- Thêm ngay dưới t_T, t_S dòng **"t_S = 40·t_T: một lần định vị bằng 40 khối truyền"**. Kết luận "quét thắng nhị phân" ở lec12-s01-08 dựa trên đúng tỉ lệ này.
- Thay dòng lược đồ bằng "takes(…): bảng đăng ký học, mỗi dòng là một lần sinh viên đăng ký một lớp".
- Dòng "Hàm băm" không dùng trong mạch: ghi "(mạch 3)" hoặc bỏ.
- Thêm "mã giả QUÉT, TÌM-NHỊ-PHÂN-KHỐI: lec12-s02-02" để vòng rút gọn của thuật toán phụ có chỗ trỏ tới.

### lec12-s01-06
- Viết vế trái: "**Thời gian đọc** = b·t_T + S·t_S".
- Ghi nhãn bên trái ba dòng số: "quét cả `takes`", "10 khối liền", "10 khối rải rác". Có thể ghi thêm cho dòng 3 "(như lọc sau ở lec12-s01-09)", để tình huống khối rời có một ví dụ thật.
- **Hình đề xuất** thay câu "Trực quan" chỉ có chữ:
  - Hai hàng, mỗi hàng 10 ô khối.
  - Hàng trên: 10 ô liền nhau, một mũi tên xanh "định vị" vào ô đầu, một mũi tên cam dài "truyền 10 khối", thanh thời gian 5 ms.
  - Hàng dưới: 10 ô rải rác trên một dải dài, mỗi ô một mũi tên xanh, thanh thời gian 41 ms.
  - Hai thanh vẽ cùng tỉ lệ. Hiện hàng trên ở lượt bấm 1, hàng dưới ở lượt bấm 2.
- "Nhận thêm bản ghi" ở đầu vào chưa có hệ quả nào trong mạch. Thêm "(mạch 2: chèn)" hoặc bỏ cụm này.

### lec12-s01-07
- Nhãn "giữa = 2" mới chỉ nói *đọc khối nào*. Để thấy *vì sao*, đề xuất nhãn ba bước như sau (hiện dần ①, ②, ③, mỗi bước làm mờ các khối bị bỏ):
  - ① "[1, 4], giữa 2: 76766 > 33456 → bỏ khối 1–2"
  - ② "[3, 4], giữa 3: 76766 > 76543 → bỏ khối 3"
  - ③ "[4, 4]: 76766 ∈ [76766, 98345] → thấy"

  Nếu muốn dành chi tiết này cho lec12-s02-03, ít nhất thêm một dòng chung "so v với khóa đầu và khóa cuối của khối giữa".
- Ghi cạnh mũi tên quét: "1 lần định vị, đọc liền 4 khối".
- Thêm tên giảng viên mờ dưới mỗi mã (76766 là Crick). Như vậy lưới ở lec12-s01-09 được nhận ra là *cùng bảng*.

### lec12-s01-08
- Ghi "truyền" (mờ) ở cả ba lát cam của thanh tìm nhị phân, hoặc ghi "3 × (4 + 0,1)" cạnh thanh.
- Thêm dòng nối sang trang sau: *"Bảng 4 khối: định vị chiếm gần hết, đọc liền thắng. Bảng 400 khối thì sao?"*. Hiện chưa có câu nào dẫn sang lec12-s01-04b.

### lec12-s01-04b
- **Lỗi dàn trang:**
  - Vạch 10 ms cắt ngang nhãn xiên "mức 3".
  - Năm nhãn xiên chen vào tiêu đề làn "B+-Tree, đệm 3 mức".

  Đề xuất bỏ nhãn xiên, thay bằng một dòng chú giải ngang dưới làn: "1 gốc · 2 mức 2 · 3 mức 3 · 4 lá · 5 bản ghi". Làn cuối khi đó chỉ cần ghi "4 lá · 5 bản ghi".
- **Nguồn gốc số 4:** sửa ngoặc thành "4 mức + 1 bản ghi". Kèm một hình cây nhỏ ở góc dưới phải:
  - bốn tầng, mỗi nút một ô khối, nhãn "mỗi nút = 1 khối, tới 20 nhánh";
  - mũi tên đậm đi một nút mỗi tầng;
  - ba tầng trên tô nền "trong bộ đệm";
  - dòng "10 000 khóa → 4 mức (chứng minh: lec12-s02-15)".

  Có hình này, sinh viên kể được vì sao có 5 lần đọc, vì sao còn 2, và vì sao cây đọc ít hơn nhị phân (mỗi lần đọc chọn 1 trong ~20 nhánh, thay vì bỏ một nửa).
- **Ghi tên ở từng dòng phương trình**, bằng chữ nhỏ bên trái hoặc cùng màu viền với làn: "ngân sách", "quét", "nhị phân", "B+-Tree", "có đệm".
- Ghi truy vấn mẫu: "tìm một dòng `takes` theo khóa chính".
- **Hiện dần:** vạch 10 ms kèm "≤ 2 lần đọc rời" → làn quét cùng dòng 44 → làn nhị phân cùng dòng 36,9 → làn B+-Tree đệm rỗng → làn đệm 3 mức. Mỗi làn hiện cùng lượt với phương trình của nó.

### lec12-s01-09
- Đổi "riêng Finance" thành "**lọc sau** (chỉ dùng chỉ mục khoa): đọc khối 1, 3 rồi kiểm lương". Mạch 4 (lec12-s04-01) cũng dùng đúng chữ "lọc sau / giao trước", nên hai mạch sẽ nói cùng một ngôn ngữ.
- Ghi "bảng giảng viên, 12 bản ghi, 4 khối" ở đầu lưới. Đổi ngoặc "80 000" trong công thức thành "lương = 80 000".
- Dòng "Mô hình: khối đọc, phép so" đang hứa một điều trang không làm. Có hai cách:
  - thêm "giao hai tập 2 phần tử: ≤ 3 phép so, trong bộ nhớ, 0 ms đọc đĩa";
  - hoặc bỏ chữ "phép so".
- Đầu vào nêu "và, hoặc, không", nhưng trang chỉ minh họa "và". Thêm hai dòng {2, 9} ∪ {9, 12} = {2, 9, 12} → khối 1, 3, 4; {2, 9} ∖ {9, 12} = {2} → khối 1.
- Tách trang theo khuôn của bài toán 1:
  - (a) bài toán, lưới chưa đánh dấu, câu hỏi "lọc sau hay giao trước: đọc mấy khối?";
  - (b) lời giải, hiện dần hàng Finance → hàng lương → ô 9 viền đậm → khối 3 → hai dòng chi phí.

### lec12-s01-10
- Thêm cột "Học ở" (mạch 2, 3, 4, 5).
- Làm cụ thể hai truy vấn còn mơ hồ, lấy đúng ví dụ của mạch 5:
  - "đếm bản ghi thỏa" → "đếm giảng viên Comp. Sci. hoặc Physics, lương ≥ 80 000";
  - "2 trong 3 từ khóa" → "trang có ít nhất 2 trong 3 từ data, clean, base".

### lec12-s01-05
- Lượng hóa "vài khối" thành "≤ 2 lần đọc rời (10 ms)".
- Biến khung chữ thành **bản đồ lộ trình**, hiện dần từng hàng:
  - ba hàng: một khóa / khoảng / nhiều điều kiện;
  - các cột: cách hiện có (quét 44, nhị phân 36,9, lọc sau 8,2), đích (≤ 10 ms), mạch giải quyết (2–3; 2; 4–5);
  - một ô "?" sẽ được lấp ở lec12-s06-01.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch này là mở đầu, không có thuật toán chính của riêng nó. Quét và tìm nhị phân đóng vai thuật toán phụ (mốc so sánh), nên phải đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Các chỗ lệch:

1. **Thiếu móc trước bài toán.** Sinh viên gặp tiên quyết, mục tiêu, nội dung rồi công thức trước khi biết đích 10 ms (lec12-s01-01 → s01-06). Câu hỏi trung tâm lại đặt ở cuối (lec12-s01-05). Vai trò "khép mạch, mở các mạch sau" thì chấp nhận được, nhưng đầu mạch cần ít nhất một câu móc.
2. **Bài toán 1 → ví dụ → ứng dụng** (s01-06 → s01-07/08 → s01-04b): đúng thứ tự. Tuy nhiên bước ứng dụng dùng B+-Tree khi chưa có ý tưởng hay định nghĩa nào, tức tham chiếu tới trước. Giữa ví dụ và ứng dụng cũng thiếu câu nối (lec12-s01-08).
3. **Tính chất của bài toán:** "định vị đắt gấp 40 lần truyền" chỉ ngầm trong số liệu; phải tới lec12-s02-01 mới được phát biểu. Câu "khối liền / khối rời" ở lec12-s01-06 là một tính chất, nhưng chỉ có chữ, không có hình.
4. **Vòng rút gọn của quét và tìm nhị phân chưa đủ:**
   - Ý tưởng: có cho phần tử (lec12-s01-02), chưa có cho khối.
   - Mã giả: không có trong mạch, cũng không trỏ tới lec12-s02-02.
   - Chạy tay: lec12-s01-07 có "giữa = 2, 3", chưa có trạng thái [lo, hi], chưa hiện dần.
   - Độ phức tạp: có xấu nhất (⌊log₂ b_r⌋ + 1 lần đọc rời; quét 44 ms). Chưa có tốt nhất (1 khối, 4,1 ms) và trung bình (quét theo khóa chính khoảng 200 khối ≈ 24 ms, *nhanh hơn* nhị phân 36,9 ms). Đây là điều đáng nói, vì nó cho thấy nhãn "xấu nhất" quan trọng thế nào.
5. **Bài toán 2 (lec12-s01-09):** bài toán và ví dụ dồn chung một trang; không có cặp câu hỏi/lời giải như bài toán 1. Ứng dụng riêng bị gộp vào bảng chung lec12-s01-10, và "hoặc", "không" không có ví dụ. Hai bài toán vì vậy vẫn không đi cùng khuôn.
6. **Hiện dần theo lượt bấm:** không có ở trang nào. Ba hình nhiều lớp (s01-07 có 3 bước, s01-04b có 4 làn, s01-09 có 2 hàng cộng phần giao) đều hiện cùng lúc.
7. **Không có bài tập cuối mạch**, trong khi lec12-s06-05 gán bài 12.1 cho "Mở đầu". Đề xuất một trang bài tập:
   - (a) "Với t_S = 4 ms, t_T = 0,1 ms, tìm b_r nhỏ nhất để tìm nhị phân (xấu nhất) nhanh hơn quét (xấu nhất)." Đáp án: b_r = 330, vì 9·4,1 = 36,9 < 4 + 33 = 37.
   - (b) "Quét trung bình trên `takes` (khóa chính) so với tìm nhị phân?" Đáp án: ≈ 24 ms < 36,9 ms.
8. **Lặp với mạch 2:** cặp 4,4 / 12,3 ms xuất hiện lại ở lec12-s02-03. Nên phân vai rõ: mạch 1 dùng ví dụ để *đo chi phí*, mạch 2 dùng để *chạy tay*. lec12-s02-03 nên trỏ ngược "đã gặp ở lec12-s01-08".

---

## Ưu tiên sửa

1. **lec12-s01-04b:**
   - hình cây nhỏ 4 mức, mỗi nút một khối, 3 mức trên trong đệm;
   - sửa ngoặc thành "4 mức + 1 bản ghi";
   - ghi tên phương pháp ở từng phương trình;
   - bỏ nhãn xiên đang bị vạch 10 ms cắt;
   - hiện dần từng làn.
2. **lec12-s01-07:** nhãn [lo, hi] và phép so với khóa cuối khối ở ①②③; làm mờ các khối bị bỏ; hiện dần.
3. **lec12-s01-09:**
   - đổi "riêng Finance" thành "lọc sau";
   - xử lý chữ "phép so";
   - thêm hợp và hiệu;
   - tách thành trang câu hỏi / lời giải.
4. **lec12-s01-06:** hình khối liền / khối rời; nhãn cho ba dòng số.
5. **lec12-s01-02:** dòng t_S = 40·t_T; câu mô tả `takes`; trỏ tới mã giả ở lec12-s02-02.
6. **Đầu và cuối mạch:** câu móc ở lec12-s01-01, bản đồ lộ trình ở lec12-s01-05, trang bài tập 12.1.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

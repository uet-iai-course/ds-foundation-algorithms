# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fe77637`; 10 trang (lec12-s06-00, lec12-s06-03b, lec12-s06-03, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-gd2-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-03b, lec12-s06-03, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 6 "Tổng kết", Bài 12

Báo cáo dựa trên 10 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Thứ tự trang giữ như lần trước: s06-00 → s06-03b → s06-03 → s06-01 → s06-02 → s06-04 → s06-05 → s06-06 → s06-07 → s06-08. `mach.md` không có dấu ⟨bấm k⟩, nên mỗi trang hiện hết nội dung cùng lúc.

**Bốn thay đổi chính so với bản trước:**
- s06-03b: khối công thức được sắp lại theo chiều suy luận.
- s06-00 và sơ đồ ở s06-03: hai ngân sách "mục tiêu 2 khối rời" và "hòa vốn 10 khối rời" đã có tên.
- Nhánh "khoảng" ở s06-03 thêm ngưỡng "phân cụm: b ≤ 1".
- s06-05: bất đẳng thức tách thành (1) phân cụm và (2) không phân cụm, đặt dưới bảng.

---

## 1. Kể lại như sinh viên

*Mục này chỉ dùng chữ và hình trên 10 trang của mạch 6.*

### 1.1. Ý đồ của phần này

Bảng `takes` có 400 khối và phải phục vụ 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms. Một khối đọc rời tốn 4,1 ms, nên mỗi truy vấn đọc được tối đa 2 khối rời; đó là "mục tiêu 2 khối rời". Trong năm cách ở s06-03b, chỉ B+-Tree giữ ba mức trên trong bộ nhớ và băm không tràn đạt mục tiêu.

Trang s06-03 chuyển sang truy vấn khoảng. Ở đây mốc so là quét (44 ms, tức khoảng 10 lần đọc rời), gọi là "hòa vốn 10 khối rời". Không phân cụm thì chỉ mục chỉ thắng khi m ≤ 6. Sơ đồ bên dưới gom cả bài thành quy tắc "loại truy vấn → cấu trúc → điều kiện". Sau đó là hai bảng tra cứu (s06-01, s06-02), bài tập phép chọn có phủ định (s06-04, s06-05), câu hỏi, bài tập về nhà và tài liệu.

So với lần trước, phần ý đồ nay kể lại được trọn: hai ngân sách có tên ngay từ s06-00, và chuỗi 10 ms → k ≤ 2 đọc theo đúng thứ tự.

**Không rút ra được từ trang chiếu:**
- **Truy vấn khoảng được xét theo ngân sách nào.** Nhánh "một khóa" ghi rõ "10 ms: ≤ 2 khối". Nhánh "khoảng" chỉ ghi "m ≤ 6", "b ≤ 1", không nói đó là ngưỡng hòa vốn với quét (lec12-s06-03).
- **"Phân cụm: b ≤ 1" đến từ đâu.** Xem mục 1.3 và 3.1 (lec12-s06-03).

### 1.2. Các phương pháp và thuật toán

| Phương pháp | Ý tưởng, các bước sinh viên kể lại được | Vì sao giải được vấn đề, khác cách trước ở đâu | Không rút ra được từ trang chiếu |
|---|---|---|---|
| **Quét** (s06-03b, s06-02) | Định vị một lần, đọc liền 400 khối. | Dùng được với mọi điều kiện nên là mốc so: 44 ms mỗi truy vấn. Thanh gần như toàn màu cam (truyền). | (đủ) |
| **Tìm nhị phân** (s06-03b, s06-01, s06-02) | Tệp xếp theo khóa; đọc tối đa 9 khối, mỗi khối một lần định vị. | Đọc ít khối hơn quét nhưng mỗi khối tốn một lần định vị, nên 3 690 ms vẫn vượt 1 giây. | Đọc khối nào, bỏ nửa nào, vì sao đúng 9. Câu 1 ở s06-06 hỏi đúng điều này nhưng không có đáp án (s06-01, s06-06). |
| **B+-Tree tìm điểm, đệm rỗng** (s06-03b) | Gốc → nút trong → nút trong → lá → khối bản ghi: 4 mức, 5 khối rời. | Ít hơn tìm nhị phân (5 so với 9) nhưng 2 050 ms vẫn vượt 1 giây. | Ở mỗi nút chọn nhánh thế nào (s06-01, s06-02). |
| **B+-Tree đệm 3 mức** (s06-03b, s06-03) | Khung "bộ nhớ" bao ba mức trên; chỉ còn đọc lá và khối bản ghi (k = 2). | Bớt 3 lần định vị, lọt dưới vạch 1 giây. | Giữ ba mức tốn bao nhiêu bộ nhớ, tức giá của giả thiết (s06-03b). |
| **Băm không tràn** (s06-03b, s06-02) | Bảng địa chỉ trong bộ nhớ, đọc đúng một thùng: k = 1. | Thanh ngắn nhất, 410 ms. | Tra bảng bằng gì; g, g_j là gì. Hình bên phải chỉ có đường đi của cây, không có đường tra của băm (s06-03b, s06-01). |
| **B+-Tree tìm khoảng, không phân cụm** (s06-03) | Đi 4 lần đọc từ gốc xuống lá, rồi mỗi bản ghi khớp một lần đọc rời. Tổng không quá 10 lần đọc thì m ≤ 6; nếu phải đọc lá kế thì m ≤ 5. | Khác tìm điểm: mỗi bản ghi khớp thêm một lần định vị, nên m lớn thì thua quét. | Dòng Kết luận "từ m = 7" không nhắc trường hợp lá kế, khi đó từ m = 6 đã thua (s06-03). |
| **B+-Tree tìm khoảng, phân cụm** (s06-03, s06-05) | Bản ghi nằm trên b khối liền (chú thích (1) ở s06-05). Ngưỡng ghi "b ≤ 1". | Lẽ ra phải thắng ở khoảng dài, vì đọc liền chỉ tốn một lần định vị. | Vì sao chỉ 1 khối; b ≤ 1 tương ứng bao nhiêu bản ghi; vì sao phân cụm lại có ngưỡng "nhỏ" hơn không phân cụm (m ≤ 6) (s06-03). |
| **B+-Tree chèn** (s06-01) | Chỉ có "n ≥ 3: giữ định nghĩa". | — | Tìm lá, tách, đưa lên cha; định nghĩa gồm điều kiện nào (s06-01). |
| **Bitmap** (s06-01, s06-02, s06-06) | Thuộc tính ít giá trị; phép toán trên bit. | Dải đáy s06-03: kết quả ≤ 10 khối rời mới thắng quét. | Bit j nghĩa là gì; E là gì; ⌈n_r/w⌉ chưa tính việc đọc khối kết quả (s06-01, s06-02, s06-06). |
| **Trộn danh sách** (s06-01, s06-02) | Hai danh sách tăng nghiêm ngặt; số lần so không quá tổng độ dài. | — | Trộn để giao hay hợp; hai con trỏ đi thế nào (s06-01). |
| **Cây chọn cấu trúc** (s06-03) | Loại truy vấn → cấu trúc → điều kiện; mọi nhánh so với quét 44 ms. | Gom cả bài thành một quyết định. | Nhánh tìm nhị phân không có (s06-03). |
| **Phép chọn có phủ định** (s06-04, s06-05) | ¬(x < B) là một khoảng x ≥ B; ¬(x = B) là hai khoảng. (a): (1) hoặc (2) đúng thì dùng chỉ mục. | Dùng lại đúng bất đẳng thức của s06-03. | Vì sao (b) "thường quét"; "tìm hai khoảng" tốn bao nhiêu; "khúc Brooklyn dài" là bao nhiêu khối (s06-05). |

### 1.3. Các công thức chính

| Công thức | Kể lại bằng lời | Không rút ra được từ trang chiếu |
|---|---|---|
| 1 000/100 = 10 ms; k(4 + 0,1) ≤ 10 ⟺ k ≤ 2; 2·4,1 ≤ 10 < 3·4,1 (s06-03b) | Mỗi truy vấn có 10 ms. Mỗi khối rời gồm 4 ms định vị (xanh) và 0,1 ms truyền (cam). 2 khối vừa, 3 khối vượt. | (đủ). Sinh viên vẫn phải tự nhân ra 8,2 và 12,3. |
| 100(4 + 400·0,1) = 4 400; 100k·4,1 = 410k ms (s06-03b) | Tổng của 100 truy vấn: quét thì một lần định vị cộng 400 lần truyền; chỉ mục thì k lần đọc rời. Nhãn k = 9, 5, 2, 1 trên thanh để thay số. | (đủ) |
| (4 + m)·4,1 ≤ 44 ⟺ m ≤ 6 (s06-03) | 4 = h_i lần đọc nút từ gốc tới lá, m lần đọc khối bản ghi, mỗi lần 4,1 ms; tổng không quá giá quét. Thử m = 6 được 41, m = 7 được 45,1. | (đủ) |
| (h_i + m)(t_S + t_T) ≤ t_S + b_r t_T, tức (2) (s06-05) | Dòng trên viết bằng chữ. | Không có b_r, h_i của `branch` nên không thay số được. |
| (h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1)(t_S + t_T) + t_S + b t_T ≤ t_S + b_r t_T, tức (1) (s06-05) | Vế phải là quét. Vế trái gồm đọc nút rồi đọc liền b khối bản ghi. | Mẫu ⌈(n−1)/2⌉ đo gì (số khóa tối thiểu mỗi lá); "+1" là lá nào. Không có gì nối công thức này với "b ≤ 1" ở s06-03 (s06-01, s06-05). |
| "phân cụm: b ≤ 1" (s06-03) | — | **Không rút ra được từ trang chiếu.** Muốn ra số này phải lấy n = 20 (s03-07), f_r = 25 nên m = 25b, giả sử lá chỉ nửa đầy, rồi thay vào (1). Không giả thiết nào trong số này có trên s06-03 (s06-03). |
| h_i ≤ ⌈log_⌈n/2⌉ N⌉; 2^(g−g_j); ⌈n_r/w⌉; ≤ \|L₁\| + \|L₂\| (s06-01) | Cận số mức; số mục trỏ vào thùng j; số phép toán trên từ máy; số lần so. | Vì sao có các cận này; n, N, g, g_j, w là gì (s06-01). |

**Tóm lại:** chuỗi "100 truy vấn/giây → 10 ms → k ≤ 2 → cấu trúc nào đạt → m ≤ 6 → phép phủ định" nay kể lại được liền mạch. Còn hai lỗ hổng:
1. Ngưỡng phân cụm mới thêm (b ≤ 1) không kể lại được.
2. Năm thuật toán ở hai bảng (chèn, băm mở rộng, bitmap, trộn, tìm nhị phân) vẫn chỉ còn tên và công thức.

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Đã thực hiện

| Đề xuất trước | Trang | Đánh giá |
|---|---|---|
| Đảo khối công thức theo chiều suy luận: 10 ms → k ≤ 2 → phép so | s06-03b | **Tốt.** Ba dòng đầu nay đọc liền một mạch. Hai điểm nhỏ còn lại: dòng biện minh 2·4,1 ≤ 10 < 3·4,1 đứng *sau* "⟺ k ≤ 2"; chưa tính sẵn 8,2 và 12,3 như ở lec12-s01-05. |
| Gọi tên hai ngân sách | s06-00, s06-03 | **Tốt.** Dòng từ khóa ở s06-00 nay là "mục tiêu 2 khối rời · hòa vốn 10 khối rời". Nhãn sơ đồ ghi "10 ms: ≤ 2 khối"; dải đáy ghi "hòa vốn: quét 44 ms ≤ 10 khối rời". Chưa có hình thước ô để thấy hai vạch cạnh nhau. |
| Cho trường hợp phân cụm một con số | s06-03 | **Làm nhưng chưa đạt.** Đã có "b ≤ 1", nên không còn ngầm hiểu "phân cụm luôn thắng". Nhưng con số không kèm suy luận, khác đơn vị với m, và mâu thuẫn với dòng cuối s06-05 (mục 3.1). |
| Tách (1) phân cụm và (2) không phân cụm ở s06-05; sửa chỗ xuống dòng | s06-05 | **Tốt.** Hai bất đẳng thức đứng riêng, có ngoặc và chú thích; lỗi ngắt dòng trong ô đã hết. Cột "Chọn" của (a) nay có điều kiện. |

### 2.2. Chưa thực hiện

| Đề xuất trước | Trang |
|---|---|
| Hình thước 10 ô với hai vạch (mục tiêu, hòa vốn) | s06-03 |
| Kết luận tách trường hợp lá kế ("từ m = 6 nếu đọc lá kế") | s06-03 |
| Thời gian mỗi truy vấn cạnh thanh; giá bộ nhớ của giả thiết đệm; đường tra của băm; nhãn "B+-Tree, 3 mức trong bộ nhớ" | s06-03b |
| Phân vai hai bảng ("giả thiết và điều gì xảy ra khi bỏ"; "thao tác chính và chi phí trên takes") | s06-01, s06-02 |
| Tách sơ đồ chọn sang trang riêng, phóng to chữ; nhánh tìm nhị phân | s06-03 |
| Câu mở đầu dạng câu hỏi | s06-00 |
| Hình dãy thành phố tô phần phủ định | s06-04 |
| Số liệu giả định cho `branch`; lý do "(b) thường quét" | s06-05 |
| Đáp án theo lượt bấm; câu hỏi số 4 | s06-06 |
| Câu nối sang Bài 13 | s06-08 |

---

## 3. Vấn đề cần sửa, theo thứ tự ưu tiên

### 3.1. "Phân cụm: b ≤ 1" không kể lại được và mâu thuẫn với s06-05 (lec12-s06-03, s06-05)

Con số này khớp với bất đẳng thức (1) ở s06-05, nhưng chỉ khi chồng thêm ba giả thiết không có trên trang:
- cây của `takes` có n = 20 (lec12-s03-07), nên mỗi lá chỉ chắc chắn có ⌈19/2⌉ = 10 khóa;
- mỗi khối chứa 25 bản ghi, nên m = 25b;
- mỗi lá đọc rời, tốn 4,1 ms.

Khi đó:
- b = 1: (4 + 2 + 1)·4,1 + 4 + 0,1 = 32,8 < 44;
- b = 2: (4 + 5 + 1)·4,1 + 4 + 0,2 = 45,2 > 44.

Như vậy chi phí bị chi phối bởi **việc đi dọc các lá**, không phải bởi đọc khối dữ liệu.

**Ba hệ quả với sinh viên:**
- **Đọc nhầm đơn vị.** Hai nhãn "m ≤ 6" và "b ≤ 1" đặt cạnh nhau khiến phân cụm trông *tệ hơn* không phân cụm. Thực ra b ≤ 1 tương ứng tới 25 bản ghi, còn m ≤ 6 chỉ là 6 bản ghi.
- **Mâu thuẫn với s06-05.** Dòng cuối s06-05 viết "(b) phân cụm, khúc Brooklyn dài: chỉ mục". Theo (1), câu (b) phải đi lá cho mọi bản ghi không phải Brooklyn, nên chỉ mục chỉ thắng khi gần như cả bảng là Brooklyn. Câu này chỉ đúng nếu dùng một cách khác: tệp đã xếp theo thành phố thì đọc liền phần trước Brooklyn, đi xuống cây một lần để nhảy qua khúc Brooklyn, rồi đọc liền phần sau. Cách này không đi lá. Hai trang đang ngầm dùng hai kế hoạch khác nhau.
- **Ngược trực giác.** Chỉ mục phân cụm là trường hợp kinh điển mà chỉ mục thắng ở khoảng dài, vì dữ liệu liền nhau. Trang lại cho thấy điều ngược lại mà không giải thích.

**Đề xuất (khuyến nghị cách B):**
- **Cách A, giữ mô hình đi lá.** Đổi nhãn thành "phân cụm: b ≤ 1 khối (≤ 25 bản ghi)". Thêm một dòng dưới Giả thiết: "phân cụm: lá nửa đầy (10 khóa), mỗi lá một lần đọc rời: b = 1 → 32,8 ms; b = 2 → 45,2 ms". Sửa dòng cuối s06-05 cho khớp.
- **Cách B, khuyến nghị: dùng đúng lợi thế của tệp đã xếp.** Đi xuống cây tới bản ghi đầu tiên rồi đọc liền b khối, không đi lá. Khi đó (1) thành h_i(t_S + t_T) + t_S + b·t_T ≤ t_S + b_r·t_T. Trên `takes`: 16,4 + 4 + 0,1b ≤ 44 ⟺ **b ≤ 236 khối**, tức chỉ mục phải giúp bỏ qua ít nhất 164 trong 400 khối.
  - Nhãn sơ đồ: "phân cụm: b ≤ 236 khối (bỏ qua ≥ 164)".
  - s06-05 (b) có số ngay: đọc liền hai đầu, đi xuống cây một lần để nhảy khúc Brooklyn. Cách này thắng quét khi 20,4 ≤ 0,1·b_Brooklyn, tức khúc Brooklyn chiếm **≥ 204 khối**. Đây chính là nội dung của "khúc Brooklyn dài", và cũng giải thích vì sao bình thường thì "thường quét".
  - Với cả hai cách, ghi rõ đơn vị (khối hay bản ghi) và nói nhánh "khoảng" dùng ngân sách hòa vốn: "hòa vốn: không phân cụm m ≤ 6; phân cụm b ≤ …".

### 3.2. Hình "thước ô đọc" cho s06-03 (vẫn là hình còn thiếu quan trọng nhất)

Hai ngân sách đã có tên; giờ cần một hình để *thấy* chúng. Thay bốn dòng công thức đầu bằng hình sau, giữ dòng cuối làm kết luận đại số:
- **Thước:** 10 ô bằng nhau, mỗi ô ghi "4,1 ms – 1 lần đọc rời". Phía trên là thanh quét 44 ms cùng tỉ lệ (4 xanh + 40 cam). Ô thứ 11 nét đứt, gạch chéo, ghi "45,1 > 44".
- **Hai vạch:** vạch đỏ sau ô 2 ghi "mục tiêu 10 ms"; vạch đen sau ô 10 ghi "hòa vốn với quét".
- **Các hàng điền ô, mỗi lượt bấm một hàng:**
  1. tìm điểm, đệm rỗng: 5 ô, qua vạch đen, trượt vạch đỏ;
  2. tìm điểm, đệm 3 mức: 2 ô, qua cả hai vạch;
  3. khoảng không phân cụm: 4 ô xám (gốc, nút trong, nút trong, lá) rồi 6 ô trắng (bản ghi 1…6), ghi "m ≤ 6";
  4. thêm ô "lá kế" nét đứt, còn 5 ô trắng, ghi "m ≤ 5";
  5. khoảng phân cụm: 4 ô xám, rồi **một** ô dài ghi "1 định vị + b·0,1 ms đọc liền". Nếu theo cách B, ô này dài tới vạch đen khi b = 236. Nếu giữ cách A, vẽ thêm 2 ô "lá" (b = 1) hoặc 5 ô "lá" (b = 2, vượt vạch). Như vậy sinh viên thấy ngay vì sao lá chiếm phần lớn chi phí.
- Sửa dòng Kết luận: "Không phân cụm: từ m = 7 quét thắng (từ m = 6 nếu đọc lá kế)."

Nếu trang chật, chuyển sơ đồ chọn cấu trúc sang một trang riêng ngay sau. Phóng chữ nhãn từ khoảng 15 px lên khoảng 22 px. Thêm nhánh xám "tệp xếp, không chỉ mục: tìm nhị phân, 9 ô, trượt cả hai vạch".

### 3.3. Hai bảng tổng kết vẫn là danh sách công thức (lec12-s06-01, s06-02)

Đây vẫn là nguyên nhân chính khiến "Hiểu trực quan thuật toán" thấp. Đề xuất phân vai từ lần trước vẫn giữ nguyên giá trị:
- **s06-01, đổi thành "Giả thiết và điều gì xảy ra khi bỏ nó".** Mỗi giả thiết kèm một phản ví dụ đã gặp trong bài:
  - tìm nhị phân: tìm Mozart loại nhầm nửa, 32222 bị sót (s02-07);
  - cận chiều cao với n = 3: N = 4 nhưng h_i = 3 (s03-05);
  - băm tràn: Comp. Sci. tốn 8,2 ms (s04-08b);
  - NOT không AND E: đếm 9 thay vì 8 (s05-04).
- **s06-02, đổi cột "Bảo đảm" thành "Thao tác chính", mỗi ô một câu, thêm cột ms trên `takes`:**
  - tìm nhị phân: đọc khối giữa, bỏ nửa, 36,9 ms;
  - B+-Tree: chọn con có K_{j−1} ≤ v < K_j, 20,5 ms hoặc 8,2 ms;
  - băm: g bit đầu của h(v), 4,1 ms;
  - bitmap: AND/OR từng từ máy rồi **đọc khối kết quả**;
  - trộn: bằng thì xuất và tiến cả hai, khác thì tiến con trỏ nhỏ hơn.
- **Thêm hàng "B+-Tree: lấy bản ghi"** ghi đúng kế hoạch đã chọn ở mục 3.1. Hàng này nối thẳng với nhãn "phân cụm" ở s06-03 và s06-05.

### 3.4. Hoàn thiện s06-03b

- Đưa dòng 2·4,1 = 8,2 ≤ 10 < 12,3 = 3·4,1 lên *trước* "⟺ k ≤ 2", và ghi sẵn 8,2 và 12,3.
- Ghi thời gian mỗi truy vấn sau mỗi thanh: 44; 36,9; 20,5; 8,2; 4,1 ms. Kết luận nói "≤ 10 ms", nhưng các thanh đang ghi tổng của 100 truy vấn.
- Cạnh khung "bộ nhớ", ghi giá của giả thiết, ví dụ "giữ sẵn ≈ 30–110 khối nút".
- Thêm đường tra của băm: ô "bảng địa chỉ (g bit đầu)" trong khung bộ nhớ, mũi tên tới ô "thùng", ngoặc "1 khối".
- Đổi nhãn thanh "B+-Tree, đệm" thành "B+-Tree, 3 mức trong bộ nhớ".

### 3.5. s06-04 và s06-05: hình dãy thành phố và số liệu

- **s06-04:** vẽ dãy ô đã xếp theo thành phố: Albany, Boston, Brooklyn ×3, Chicago, Denver.
  - Lượt 1: tô phần "< Brooklyn".
  - Lượt 2: đảo phần tô; (a) là một đoạn liền.
  - Lượt 3: tô phần "≠ Brooklyn"; (b) là hai đoạn ở hai đầu, khúc giữa bị nhảy qua.
- **s06-05:**
  - Đổi "(1) hay (2): chỉ mục" thành "(1) hoặc (2) đúng: chỉ mục; không thì quét". Chữ "hay" dễ đọc thành câu hỏi chọn giữa (1) và (2).
  - Thêm giả định số, ví dụ "giả sử `branch` 400 khối, h_i = 4". Khi đó (2) cho m ≤ 6, và (b) có ngưỡng ≥ 204 khối Brooklyn (theo cách B ở mục 3.1).
  - Viết công thức cho "tìm hai khoảng". Không có nó, chữ "thường quét" không có căn cứ trên trang.

### 3.6. Các trang khác

- **s06-00:** chuyển câu khẳng định thành câu hỏi: "Đã có chỉ mục, khi nào vẫn nên quét 400 khối?".
- **s06-06:** thêm đáp án theo lượt bấm:
  - câu 1: 400 → 200 → … → 1, 9 lần đọc;
  - câu 2: ⌈log₃ 20⌉ = 3;
  - câu 3: ở bản ghi đã xóa, bit bù bằng 1 nhưng E = 0.

  Thêm câu 4 dùng thước ô: "7 bản ghi khớp, không phân cụm: (i) đệm rỗng, (ii) đệm 3 mức?" Đáp án: (i) 11 ô = 45,1 ms, chọn quét; (ii) 8 ô = 32,8 ms, chọn chỉ mục.
- **s06-08:** câu nối "Bài 13: dữ liệu không vừa bộ nhớ, sắp xếp và kết nối cũng được tính bằng số lần định vị và số khối truyền."

---

## 4. Chấm điểm

- **Ý đồ của mạch:** hai ngân sách nay có tên, và 10 ms → k ≤ 2 đọc liền. Mục 1.1 gần như trọn, nhưng mục Kể lại vẫn còn chỗ không rút ra được (b ≤ 1, hai bảng), nên chưa đạt 9.
- **Hiểu trực quan thuật toán:** hai bảng không đổi. Chèn, băm mở rộng, bitmap, trộn và tìm nhị phân vẫn chỉ có tên và công thức. Kế hoạch phân cụm mới thêm cũng không kể lại được.
- **Mạch dẫn dắt:** s06-00 đã báo trước hai ngân sách. Chưa có câu hỏi mở đầu và câu nối cuối.
- **Trực quan hóa:** biểu đồ s06-03b vẫn tốt. Không có hình mới; sơ đồ s06-03 chật hơn và chữ vẫn nhỏ; s06-04 không có hình.
- **Liên kết ví dụ–toán:** (1) và (2) ở s06-05 nay rõ và khớp s06-03. Nhưng b ≤ 1 không nối được với (1) trên mặt trang, và `branch` không có số.
- **Cân bằng trực giác–chứng minh:** giả thiết đã ghi, nhưng không trang nào nói bỏ giả thiết thì hỏng ra sao. Ngưỡng phân cụm ngược trực giác mà không giải thích.
- **Từ lý thuyết đến thuật toán:** đã sửa lỗi "phân cụm luôn thắng" của bản trước. Bù lại có mâu thuẫn mới giữa b ≤ 1 (s06-03) và "khúc Brooklyn dài: chỉ mục" (s06-05), do hai trang ngầm dùng hai kế hoạch khác nhau.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

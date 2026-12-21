# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 10 trang (lec12-s06-00, lec12-s06-03b, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-21-gd2-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-03b, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-01). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Mình đã đọc xong 10 ảnh trang cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Dưới đây là báo cáo.

# Nhận xét sau chỉnh sửa: Mạch 6 "Tổng kết", Bài 12

Thứ tự trang hiện tại: s06-00 → **s06-03b** → s06-01 → s06-02 → s06-03 → s06-04 → s06-05 → s06-06 → s06-07 → s06-08. `mach.md` không có dấu ⟨bấm k⟩, nên mỗi trang hiện toàn bộ nội dung cùng lúc.

---

## 1. Kể lại như sinh viên

*Ở mục này em chỉ dùng chữ và hình trên 10 trang của mạch 6.*

### 1.1. Ý đồ của phần này

Bảng đăng ký học có 400 khối và phải phục vụ 100 truy vấn mỗi giây. Mỗi khối đọc rời tốn 4,1 ms, nên 100 truy vấn chỉ được đọc tổng cộng k ≤ 2 khối rời mỗi truy vấn. Quét (4 400 ms), tìm nhị phân (3 690 ms) và B+-Tree đệm rỗng (2 050 ms) đều vượt 1 giây. Chỉ B+-Tree giữ ba mức trên trong bộ nhớ (820 ms) và băm không tràn (410 ms) là đạt (lec12-s06-03b). Tiếp theo là hai bảng gom giả thiết và chi phí của mọi cấu trúc đã học (s06-01, s06-02). Sau đó trang ngưỡng truy vấn khoảng cho thấy từ m = 7 bản ghi khớp thì quét thắng, kèm cây chọn cấu trúc theo loại truy vấn (s06-03). Mạch kết bằng bài tập phép chọn có phủ định và câu hỏi tự kiểm tra (s06-04 → s06-08).

**Không rút ra được từ trang chiếu:**
- Kết luận ở lec12-s06-03b ghi "đạt ≤ 10 ms", trong khi các dòng công thức trên trang chỉ so tổng 100 truy vấn với 1 000 ms. Phép đổi 1 000/100 = 10 ms mỗi truy vấn không có trên trang.
- Mạch dùng hai ngưỡng: "k ≤ 2" (s06-03b) và "so với quét ≤ 10 khối rời" (dải đáy s06-03). Em không biết lúc nào dùng ngưỡng nào. Ví dụ B+-Tree tìm điểm đọc 5 khối: 5 ≤ 10 nên thắng quét, nhưng 5 > 2 nên không đạt yêu cầu. Trang không nói thẳng điều này (lec12-s06-03).

### 1.2. Các phương pháp và thuật toán

| Phương pháp | Ý tưởng và các bước em kể lại được | Vì sao giải được vấn đề, khác cách trước ở đâu | Không rút ra được từ trang chiếu |
|---|---|---|---|
| **Quét** (s06-02, s06-03b) | Định vị một lần rồi đọc liền cả 400 khối, giữ bản ghi thỏa điều kiện. | Dùng được với mọi điều kiện nên là mốc so sánh. Trên thanh "quét", phần cam (truyền) chiếm gần hết. | (đủ) |
| **Tìm nhị phân** (s06-01, s06-02, s06-03b) | Tệp xếp theo khóa, không có khối tràn; đọc tối đa 9 khối, mỗi khối một lần định vị. | Đọc ít khối hơn quét, nhưng thanh gần như toàn xanh (định vị), vẫn tốn 3 690 ms > 1 giây. | Đọc khối nào, bỏ nửa nào, vì sao là 9 (s06-01, s06-02). Câu 1 ở s06-06 hỏi đúng điều này nhưng không có đáp án. |
| **B+-Tree tìm điểm** (s06-01, s06-03b) | Theo hình phải s06-03b: gốc → nút trong → nút trong → lá → khối bản ghi, tức 4 mức và 5 khối rời. | Ít khối hơn tìm nhị phân (5 so với 9), nhưng 2 050 ms vẫn vượt 1 giây. | Ở mỗi nút chọn nhánh thế nào. Vì sao cây của takes có đúng 4 mức (trang không cho n, N của takes) (s06-01, s06-03b). |
| **B+-Tree giữ ba mức trên trong bộ nhớ** (s06-03b) | Khung "bộ nhớ" bao gốc và hai nút trong, nên chỉ còn đọc lá và khối bản ghi: k = 2, 820 ms. | Bớt 3 lần định vị nên lọt dưới vạch 1 giây. | Giữ ba mức đó tốn bao nhiêu khối bộ nhớ, tức cái giá của giả thiết (s06-03b). |
| **Băm mở rộng** (s06-01, s06-02, s06-03b) | Bảng trong bộ nhớ, không tràn thì đọc đúng 1 thùng = 1 khối: 410 ms. | Thanh ngắn nhất. | Tra bảng bằng gì; g, g_j là gì; vì sao tràn làm hỏng. Hình phải ở s06-03b chỉ vẽ đường đi của B+-Tree, không có đường tra của băm (s06-01, s06-03b). |
| **B+-Tree tìm khoảng** (s06-01, s06-03) | Đi 4 lần đọc từ gốc tới lá, rồi đọc rời m khối bản ghi (không phân cụm). Mỗi lần đọc 4,1 ms. Còn ≤ 10 lần đọc thì thắng quét, nên m ≤ 6. | Đây là trường hợp chỉ mục thua: tìm điểm đọc ít khối, còn tìm khoảng đọc thêm một khối rời cho mỗi bản ghi khớp. | Sang lá kế thế nào, khi nào dừng. Vì sao cần giả thiết "khóa khớp và khóa đầu vượt khoảng cùng một lá": nếu sang lá kế thì sao? Công thức s06-01 có "+1" và ⌊m/…⌋, còn s06-03 không có. "Phân cụm" thay đổi việc lấy bản ghi ra sao (s06-01, s06-03). |
| **B+-Tree chèn** (s06-01) | Chỉ có: n ≥ 3 thì "giữ định nghĩa". | — | Định nghĩa gồm điều kiện nào; các bước tìm lá, tách, đưa lên cha (s06-01). |
| **Bitmap** (s06-01, s06-02, s06-06) | Thuộc tính ít giá trị; làm phép toán trên bit. | — | Bit j nghĩa là gì; kết hợp hai điều kiện thế nào; E là gì. Sau phép bit có phải đọc khối bản ghi không, và chi phí đó so với quét ra sao (s06-01, s06-02, s06-06). |
| **Trộn danh sách / chỉ mục đảo** (s06-01, s06-02, s06-03) | Hai danh sách tăng nghiêm ngặt; số lần so không quá tổng độ dài. | — | Trộn để tìm giao hay hợp; hai con trỏ đi thế nào; vì sao cần "tăng nghiêm ngặt" (s06-01). |
| **Cây chọn cấu trúc** (s06-03) | Một khóa → B+-Tree hoặc băm; khoảng → B+-Tree khi m ≤ 6 hoặc phân cụm; nhiều điều kiện → bitmap; từ khóa → chỉ mục đảo. Mọi nhánh đều phải so với quét. | Gom cả bài thành một quyết định. | Nhánh "một khóa" chỉ ghi điều kiện của băm, không nhắc B+-Tree phải giữ ba mức trong bộ nhớ, dù s06-03b vừa cho thấy B+-Tree đệm rỗng không đạt. "Phân cụm" không có con số. Tìm nhị phân vắng mặt (s06-03). |
| **Phép chọn có phủ định** (s06-04, s06-05) | Đổi ¬(x < B) thành x ≥ B (một khoảng); ¬(x = B) thành x < B hoặc x > B (hai khoảng). Rồi chọn giữa quét và tìm khoảng. | Áp dụng ngưỡng m. | "m nhỏ" ở s06-05 là bao nhiêu: ngưỡng 6 của s06-03 là của takes, còn bảng branch không có số khối. Vì sao (b) "thường quét". "Bỏ qua được nhiều khối Brooklyn" nghĩa là gì (s06-05). |

### 1.3. Các công thức chính

| Công thức | Kể lại bằng lời | Không rút ra được từ trang chiếu |
|---|---|---|
| 100(4 + 400·0,1) = 4 400 ms (s06-03b) | 4 (xanh) là một lần định vị, 400·0,1 (cam) là truyền 400 khối, nhân 100 truy vấn. Màu khớp chú thích của biểu đồ ngay bên cạnh. | (đủ) |
| 100k(4 + 0,1) = 410k ms (s06-03b) | Mỗi khối rời tốn một lần định vị và một lần truyền, tức 4,1 ms. Nhân k khối, nhân 100 truy vấn. Nhãn k = 9, 5, 2, 1 trên thanh cho em thay số. | (đủ) |
| 410k ≤ 1 000 ⟺ k ≤ 2 (s06-03b) | Tổng thời gian phải vừa trong 1 giây. | k phải nguyên (k ≤ 2,43 nên k ≤ 2); phép đổi sang "≤ 10 ms mỗi truy vấn" của dòng kết luận (s06-03b). |
| 4 + 0,1 = 4,1; 4 + 400·0,1 = 44 (s06-03) | Giá một lần đọc rời, và giá quét cả bảng. | (đủ, nhờ s06-03b đã đứng trước) |
| (4 + m)·4,1 ≤ 44 ⟺ 4 + m ≤ 10 ⟺ m ≤ 6 (s06-03) | 4 = h_i lần đọc nút từ gốc tới lá, m lần đọc khối bản ghi, mỗi lần 4,1 ms. Tổng số lần đọc rời không vượt 10 thì không thua quét. Thử m = 6 được 41 < 44, m = 7 được 45,1 > 44. | Vì sao h_i = 4. Vì sao giả thiết "cùng một lá" làm mất số "+1" của công thức tìm khoảng ở s06-01. Số "4" ở dòng 1 là 4 ms (xanh), ở dòng 4 là 4 mức (đen); dấu ngoặc h_i giúp phân biệt nhưng dễ nhầm (s06-03). |
| (⌊log₂ b_r⌋ + 1)(t_S + t_T) (s06-01, s06-02) | Số khối tối đa nhân giá một lần đọc rời. | Vì sao cơ số 2, làm tròn xuống rồi cộng 1 (s06-01). |
| h_i ≤ ⌈log_⌈n/2⌉ N⌉ (s06-01) | Cận trên số mức. | n, N là gì; vì sao cơ số là nửa bậc; vì sao cần n ≥ 4 (s06-01). |
| (h_i + 1)(t_S + t_T) (s06-01, s06-02) | Mỗi mức một khối, thêm một khối bản ghi. Khớp hình 5 ô ở s06-03b. | (đủ) |
| h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1 nút (s06-01) | h_i là đường từ gốc xuống lá. | Mẫu số đo gì; "+1" là nút nào; vì sao chỉ đếm nút mà không đếm khối bản ghi (s06-01). |
| 2^(g−g_j) mục trỏ tới thùng j (s06-01) | Số mục cùng trỏ vào một thùng. | g, g_j; vì sao là lũy thừa của 2 (s06-01). |
| ⌈n_r/w⌉ phép toán (s06-01, s06-02) | Số phép toán trên bit. | w là gì, vì sao chia (s06-01). |
| t_S + b_r t_T; ≤ 2t_S + (b₁ + b₂)t_T (s06-02) | Một (hai) lần định vị cộng truyền liền các khối. | b₁, b₂ là gì (s06-02). |
| ≤ \|L₁\| + \|L₂\| lần so (s06-01) | Số lần so không quá tổng độ dài. | Vì sao có cận này (s06-01). |
| Hai phép đổi phủ định (s06-05) | Đảo điều kiện thành một hoặc hai khoảng. | (đủ) |

**Tóm lại:** so với lần trước, em kể lại được trọn vẹn câu chuyện "100 truy vấn/giây → k ≤ 2 → cấu trúc nào đạt", và ngưỡng m (khi chấp nhận giả thiết). Với B+-Tree chèn, băm mở rộng, bitmap, trộn danh sách, tìm nhị phân và tìm khoảng, em vẫn chỉ thuộc tên, giả thiết và công thức. Em chưa kể được chúng chạy thế nào và vì sao đúng.

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Đã thực hiện

| Đề xuất trước | Trang | Đánh giá |
|---|---|---|
| Dành tiêu đề "Vấn đề trung tâm" cho trang trả lời tình huống; đổi tiêu đề s06-03 | s06-03b, s06-03 | **Tốt.** s06-03b mang đúng tiêu đề của lec12-s01-05, nên sinh viên nhận ra đây là câu trả lời. s06-03 đổi thành "Ngưỡng m của truy vấn khoảng", rõ việc của trang. |
| Đưa s06-03b lên trước | thứ tự | **Tốt.** Biểu đồ có chú thích màu "định vị/truyền khối" nay đứng trước s06-03, nên hai màu xanh, cam ở s06-03 đã được giới thiệu từ trước. |
| Nhãn cho 5 dòng công thức, đơn vị ms | s06-03b | **Tốt hơn đề xuất.** Năm dòng rời được thay bằng một công thức chung 100k·4,1 = 410k ms, và nhãn k = 9, 5, 2, 1 ghi ngay trên từng thanh. Sinh viên tự thay số được, cả ba dòng đều có ms. |
| Đổi ô "bản ghi" thành "khối bản ghi" | s06-03b | **Đã làm.** Ngoặc "4 mức / 5 khối / 2 khối" khớp với k = 5 và k = 2. |
| Kết luận trả lời tình huống | s06-03b | **Làm phần lớn.** Có "k ≤ 2" và tên hai cấu trúc đạt. Còn thiếu phép đổi 1 000/100 = 10 ms để nối với chữ "≤ 10 ms" của dòng kết luận. |
| Bổ sung giả thiết cho ngưỡng m | s06-03 | **Đúng về nội dung.** "Khóa khớp và khóa đầu vượt khoảng cùng một lá" đúng là điều kiện để chỉ đọc h_i nút. Nhưng trang chưa nói vì sao cần nó: nếu phải sang lá kế thì thêm một lần đọc và ngưỡng thành m ≤ 5. Sinh viên vẫn không thấy số "+1" của s06-01 đi đâu. |
| Thay "m nhỏ" bằng số trong sơ đồ; dải đáy nêu "≤ 10 khối rời" | s06-03 | **Đã làm.** Dải đáy "≤ 10 khối rời" khớp với "4 + m ≤ 10" ở trên và với lec12-s05-03. |

### 2.2. Chưa thực hiện

| Đề xuất trước | Trang |
|---|---|
| Hình "thước 10 ô" và tách hai ngân sách (10 ms = 2 khối; không thua quét = 10 khối); con số cho trường hợp phân cụm | s06-03, s06-03b |
| Cái giá của giả thiết "đệm" (số khối giữ trong bộ nhớ); đường tra của băm trong hình | s06-03b |
| Gộp hai bảng; cột "thao tác chính" và "bất biến"; hình gợi nhớ thu nhỏ | s06-01, s06-02 |
| Hoàn tất giả thiết: "khớp một bản ghi", "v chưa có", NOT = bù rồi AND với E; bitmap "+ đọc khối kết quả"; hàng "lấy bản ghi: phân cụm / không phân cụm" | s06-01, s06-02 |
| Tách sơ đồ chọn sang trang riêng, phóng to; nhánh tìm nhị phân; điều kiện B+-Tree ở nhánh "một khóa" | s06-03 |
| Câu mở đầu dạng câu hỏi | s06-00 |
| Dãy thành phố tô phần phủ định; cột "Chọn" ghi theo số | s06-04, s06-05 |
| Đáp án theo lượt bấm; câu hỏi số 4 | s06-06 |
| Câu nối sang Bài 13 | s06-08 |

**Mâu thuẫn mới phát sinh:** s06-03 nay ghi "m ≤ 6 hay phân cụm", nhưng s06-05 vẫn ghi "phân cụm hay m nhỏ: chỉ mục". Hai trang nói cùng một điều bằng hai cách.

---

## 3. Vấn đề cần sửa, theo thứ tự ưu tiên

### 3.1. Hai bảng tổng kết chưa giúp kể lại thuật toán (lec12-s06-01, s06-02)

Đây là lý do chính khiến "Hiểu trực quan thuật toán" còn thấp: 6 phương pháp ở mục 1.2 chỉ còn tên và công thức. Hai bảng lặp nhau khoảng một nửa (tìm nhị phân, tìm điểm, ⌈n_r/w⌉, trộn), và không bảng nào nói thuật toán **làm gì**.

**Đề xuất:**

1. **Gộp thành một bảng** với các cột: Cấu trúc | Thao tác chính (một câu) | Vì sao đúng (bất biến) | Chi phí, có ms cho takes | Giả thiết.

   | Cấu trúc | Thao tác chính | Vì sao đúng | Takes |
   |---|---|---|---|
   | Tìm nhị phân | Đọc khối giữa; so khóa nhỏ nhất, lớn nhất; bỏ nửa không chứa v | v, nếu có, nằm trong [lo, hi] | 9 khối, 36,9 ms |
   | B+-Tree, điểm | Mỗi nút chọn con P_j có K_{j−1} ≤ v < K_j | v, nếu có, nằm dưới nút đang xét | 5 khối, 20,5 ms; đệm 3 mức: 8,2 ms |
   | B+-Tree, khoảng | Xuống lá đầu, đi theo con trỏ lá kế tới khóa vượt khoảng | Lá nối theo thứ tự khóa | (4 + m)·4,1 ms nếu cùng lá |
   | B+-Tree, chèn | Chèn vào lá; đầy thì tách, đưa mốc lên cha, có thể tạo gốc mới | Mọi lá cùng mức; nút đầy từ một nửa | — |
   | Băm mở rộng | Tra g bit đầu của h(v); thùng đầy thì tách, g_j = g thì nhân đôi bảng | Thùng j nhận 2^(g−g_j) mục chung g_j bit đầu | 1 khối, 4,1 ms |
   | Bitmap | AND/OR từng từ máy; NOT = bù rồi AND với E; sau đó đọc khối kết quả | Bit j = 1 ⇔ bản ghi j tồn tại và có A = a | ≤ 10 khối kết quả mới thắng quét |
   | Trộn danh sách | Bằng thì xuất và tiến cả hai; khác thì tiến con trỏ ở số nhỏ hơn | Mọi số đã qua nhỏ hơn hai số đang chỉ | 2 định vị + truyền liền |

2. **Trang thứ hai: 7 hình gợi nhớ thu nhỏ**, mỗi lượt bấm một hình, lấy lại hình đã có trong bài: dãy 400 → 200 → … → 1 (lec12-s02-06); đường tìm Katz (lec12-s03-14); ba lá "lá đầu / lá giữa / lá cuối" (lec12-s03-06); khung tách Lamport (lec12-s03-12); 4 mũi tên vào thùng Mozart (lec12-s04-07); hàng "bù AND E" (lec12-s05-04); hai con trỏ i, j (lec12-s05-07). Mỗi hình kèm một dòng chú thích là cột "thao tác chính" ở trên.

3. **Hoàn tất giả thiết** còn thiếu: "khớp một bản ghi" (tìm điểm), "v chưa có" (chèn), NOT tốn 2⌈n_r/w⌉ (bitmap). Thêm hàng "B+-Tree: lấy bản ghi — phân cụm t_S + b·t_T; không phân cụm ≤ m(t_S + t_T)". Hàng này nối thẳng sang ngưỡng m.

### 3.2. Gọi tên hai ngân sách và vẽ "thước ô đọc" (lec12-s06-03b, s06-03)

Sau lần sửa này, hai con số đã nằm sẵn trên trang: "k ≤ 2" (s06-03b) và "≤ 10 khối rời" (s06-03). Chỉ còn thiếu một câu và một hình để nối chúng.

**Hình đề xuất cho s06-03, thay bốn dòng công thức đầu (giữ dòng cuối làm kết luận đại số):**
- **Thước trên:** thanh quét 4 + 40 = 44 ms. Bên dưới, cùng tỉ lệ, là 10 ô bằng nhau, mỗi ô 4,1 ms (4 xanh + 0,1 cam), ghi "1 lần đọc rời". Ô thứ 11 nét đứt, gạch chéo, ghi "45,1 > 44".
- **Các hàng điền ô**, mỗi lượt bấm một hàng:
  - (a) Cùng lá: 4 ô xám "gốc, nút trong, nút trong, lá", rồi 6 ô trắng "bản ghi 1…6". Ghi "còn 6 ô → m ≤ 6".
  - (b) Sang lá kế: như (a) nhưng chèn ô nét đứt "lá kế" sau ô lá, còn 5 ô, nên m ≤ 5. Hàng này giải thích giả thiết "cùng một lá" và số "+1" ở s06-01.
  - (c) Phân cụm: 4 ô chỉ mục, 1 ô định vị, rồi một dải mảnh liền "0,1 ms/khối" kéo tới vạch 44. Ghi "16,4 + 4 + 0,1·b ≤ 44 ⇔ b ≤ 236 khối ≈ 5 900 bản ghi".
- **Câu chú thích cạnh hình:** "Ngân sách 1 (tình huống, s06-03b): 10 ms = 2 ô. Ngân sách 2 (không thua quét): 44 ms = 10 ô. B+-Tree tìm điểm đọc 5 ô: qua được ngân sách 2 nhưng không qua ngân sách 1."

**Kết luận đề xuất cho s06-03:** "Không phân cụm: m ≤ 6 nếu không phải sang lá kế, m ≤ 5 nếu phải sang; từ m = 7 quét luôn thắng. Phân cụm: chỉ mục thắng tới khoảng 236 khối."

### 3.3. Hoàn thiện s06-03b (lec12-s06-03b)

- **Thêm một dòng ngay dưới công thức:** "1 000 ms / 100 = 10 ms mỗi truy vấn; 3 khối = 12,3 ms > 10". Dòng này nối k ≤ 2 với chữ "≤ 10 ms" của kết luận, và nói luôn vì sao k nguyên dừng ở 2.
- **Ghi thời gian mỗi truy vấn sau mỗi thanh:** 4 400 ms (44 ms/truy vấn), 3 690 (36,9), 2 050 (20,5), 820 (8,2), 410 (4,1). Sinh viên sẽ thấy đúng những con số đã gặp ở các mạch 2–4.
- **Ghi cái giá của giả thiết** cạnh khung "bộ nhớ". Cây của takes có n = 20, N = 10 000, h_i = 4. Số lá nằm trong khoảng 527–1 000, nên ba mức trên gồm khoảng **30–111 khối**, tức 7–28 % của 400 khối dữ liệu. Ghi: "giữ sẵn ≈ 30–111 khối". Chi tiết này đúng tinh thần câu mở đầu ở s06-00 rằng chỉ mục chỉ thắng khi giả thiết đúng.
- **Thêm đường tra của băm** cạnh đường của B+-Tree: ô "bảng địa chỉ, g bit đầu" nằm trong khung bộ nhớ, mũi tên tới một ô "thùng = 1 khối", ngoặc "1 khối".
- **Thống nhất nhãn:** thanh "B+-Tree, đệm" đổi thành "B+-Tree, 3 mức trong bộ nhớ"; thanh "băm, không tràn" đổi thành "băm, bảng trong bộ nhớ, không tràn". Như vậy nhãn khớp với dòng kết luận và với s06-02.

### 3.4. Sơ đồ chọn cấu trúc (lec12-s06-03)

- **Tách sang trang riêng, phóng to.** Chữ nhãn hiện chỉ khoảng 14–16 px trên khung 1 600 px, và trang s06-03 đang phải chứa cả bốn dòng công thức lẫn sơ đồ.
- **Nhánh "một khóa":** ghi "≤ 2 khối rời: B+-Tree 3 mức trong bộ nhớ (8,2 ms) hoặc băm không tràn (4,1 ms)". Hiện nhánh này chỉ ghi điều kiện của băm.
- **Nhánh "khoảng":** "không phân cụm: m ≤ 6; phân cụm: ≤ 236 khối".
- **Thêm nhánh xám "tệp xếp, không chỉ mục":** tìm nhị phân 9 khối rời, 36,9 ms, không đạt 10 ms.
- **Dải đáy đổi thành hai dải:** "tình huống: ≤ 2 khối rời" và "so với quét: ≤ 10 khối rời".

### 3.5. Phép chọn có phủ định (lec12-s06-04, s06-05)

- **s06-05, cột "Chọn":** sửa "m nhỏ" cho khớp s06-03. Ví dụ: "(a) không phân cụm: chỉ mục nếu số bản ghi khớp ≤ (b_r·t_T)/(t_S + t_T) − h_i; với takes là 6". Cách ghi này cũng cho thấy ngưỡng phụ thuộc kích thước bảng, mà đề bài branch không cho.
- **Hình trên s06-04:** một dãy ô đã xếp: Albany, Boston, Brooklyn, Brooklyn, Brooklyn, Chicago, Denver. Lượt 1 tô phần "< Brooklyn". Lượt 2 đảo phần tô: câu (a) còn một đoạn liền ở bên phải. Lượt 3 đảo "= Brooklyn": câu (b) còn hai đoạn ở hai đầu.
- **s06-05, câu cuối:** thay bằng hai thanh 400 khối. Thanh thứ nhất: Brooklyn chiếm 10 khối, nên chọn quét. Thanh thứ hai: Brooklyn chiếm 300 khối, nên dùng chỉ mục phân cụm tìm hai khoảng, tức 2 lần đi xuống cây cộng khoảng 100 khối liền, và bỏ qua khúc giữa.

### 3.6. Câu hỏi tự kiểm tra (lec12-s06-06)

- **Đáp án theo lượt bấm:** câu 1, chuỗi 400 → 200 → … → 1 gồm 9 lần đọc; câu 2, ⌈log₃ 20⌉ = 3; câu 3, ở vị trí đã xóa thì bit bù bằng 1 nhưng E = 0.
- **Thêm câu 4**, kiểm tra đúng ý của mạch: "7 bản ghi khớp. Quét hay chỉ mục khi (i) không phân cụm, đệm rỗng; (ii) không phân cụm, 3 mức trên trong bộ nhớ; (iii) phân cụm?" Đáp án: (i) 11 ô = 45,1 ms, chọn quét; (ii) 1 + 7 = 8 ô = 32,8 ms, chọn chỉ mục; (iii) 16,4 + 4,1 = 20,5 ms, chọn chỉ mục.

### 3.7. Trang mở đầu và trang cuối (lec12-s06-00, s06-08)

- **s06-00:** đổi câu khẳng định thành câu hỏi: "Đã có chỉ mục, vì sao đôi khi vẫn nên quét 400 khối?". Đổi dòng từ khóa thành một chuỗi: "loại truy vấn → số bản ghi khớp → số khối đọc rời → so với 2 ô và 10 ô".
- **s06-08:** đổi dòng "Bài 13: …" thành câu nối, ví dụ "Bài 13: khi dữ liệu không vừa bộ nhớ, sắp xếp và kết nối cũng được tính bằng số lần định vị và số khối truyền."

---

## 4. Trình tự đề xuất

| Bước | Trang | Nội dung |
|---|---|---|
| 1 | s06-00 | Câu hỏi mở đầu |
| 2 | s06-03b | Tình huống 100 truy vấn/giây: 5 thanh, 1 000/100 = 10 ms, ngân sách 2 ô, giá của bộ nhớ |
| 3 | s06-03 (ngay sau s06-03b) | Ngưỡng khoảng bằng thước 10 ô; cùng lá / lá kế / phân cụm |
| 4 | Trang mới | Sơ đồ chọn cấu trúc, phóng to, có số |
| 5 | s06-01 + s06-02 (gộp) và trang hình gợi nhớ | Bảng có cột "thao tác chính" và "vì sao đúng" |
| 6 | s06-04 → s06-08 | Như hiện tại, cộng các bổ sung ở 3.5–3.7 |

Bảng tổng kết hiện đứng giữa s06-03b và s06-03, cắt ngang mạch "ngân sách" vốn đang liền nhau. Đưa s06-03 lên sát s06-03b thì hai ngân sách đứng cạnh nhau, dễ so.

---

## 5. Chấm điểm

- **Ý đồ của mạch:** đã tiến rõ. s06-03b đứng thứ hai, mang tiêu đề "Vấn đề trung tâm", và trả lời đúng câu hỏi của lec12-s01-05 bằng k ≤ 2. Tuy vậy mục 1.1 còn hai chỗ không rút ra được (phép đổi 10 ms, hai ngân sách), và mục Kể lại chưa đầy đủ nên chưa được 9.
- **Hiểu trực quan thuật toán:** B+-Tree tìm điểm, B+-Tree có đệm và ngưỡng m nay kể lại được. Chèn, băm mở rộng, bitmap, trộn, tìm nhị phân, tìm khoảng thì chưa.
- **Mạch dẫn dắt:** vấn đề trung tâm được đưa lên đầu. Bảng tổng kết vẫn chen giữa hai trang ngân sách.
- **Trực quan hóa:** biểu đồ s06-03b tốt hơn nhờ nhãn k và ô "khối bản ghi". Không có hình mới; sơ đồ chọn vẫn nhỏ.
- **Liên kết ví dụ–toán:** công thức chung 410k gắn với nhãn k trên thanh là điểm mạnh, giả thiết ở s06-03 đã đúng. Nhưng ý 3 còn nhiều công thức ở s06-01, s06-02 không kể được, nên chưa được 9.
- **Cân bằng trực giác–chứng minh:** đã có giả thiết đúng cho m ≤ 6, nhưng vẫn không có lý do vì sao cần giả thiết đó. Hai bảng có giả thiết mà không có "vì sao đúng".
- **Từ lý thuyết đến thuật toán:** chuỗi từ ngưỡng đến sơ đồ chọn có số (m ≤ 6, ≤ 10 khối). Phân cụm và nhánh một khóa vẫn chỉ ghi bằng chữ.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |

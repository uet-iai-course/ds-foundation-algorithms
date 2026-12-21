# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 10 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-21-gd2-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa: Mạch 6 "Tổng kết", Bài 12

Tôi đã đọc 10 ảnh trong `trang/` và đối chiếu với `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Trong `mach.md` không có dấu ⟨bấm k⟩, nên mỗi trang hiện toàn bộ nội dung cùng lúc.

---

## 1. Kể lại như sinh viên

*Ở mục này em chỉ dùng những gì có trên 10 trang của mạch 6.*

### 1.1. Ý đồ của phần này

Bảng đăng ký học có 400 khối. Có chỉ mục chưa chắc đã nhanh hơn quét cả bảng: chỉ mục chỉ thắng khi giả thiết của nó đúng với truy vấn. Muốn chọn đúng, em phải xét loại truy vấn, số bản ghi khớp và số khối phải đọc (lec12-s06-00).

Phần này đi theo thứ tự sau:
1. Hai bảng gom các kết quả đã học (lec12-s06-01, lec12-s06-02).
2. Ngưỡng m: từ m = 7 bản ghi khớp, quét nhanh hơn B+-Tree. Sau đó là sơ đồ chọn cấu trúc (lec12-s06-03).
3. Năm thanh thời gian của 100 truy vấn điểm, kết luận chỉ hai cấu trúc giữ được ≤ 10 ms (lec12-s06-03b).
4. Áp dụng vào phép chọn có phủ định, rồi câu hỏi tự kiểm tra và bài tập (lec12-s06-04 → lec12-s06-08).

Không rút ra được từ trang chiếu:
- Vì sao mốc là "≤ 10 ms" và "1 giây". Hai trang của mạch không nhắc đây là yêu cầu của tình huống mở đầu (lec12-s06-03b).
- Trang nào trả lời "vấn đề trung tâm" của bài. Tiêu đề "Vấn đề trung tâm" nằm ở lec12-s06-03 (ngưỡng truy vấn khoảng). Nhưng chính lec12-s06-03b mới trả lời câu hỏi của trang cùng tên ở mạch 1, nên em dễ hiểu nhầm (lec12-s06-03).

### 1.2. Các phương pháp và thuật toán

| Phương pháp | Em kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| **Quét** (lec12-s06-02, s06-03b) | Định vị một lần, đọc liền 400 khối, giữ bản ghi thỏa điều kiện. Dùng được với mọi điều kiện nên là mốc so sánh. Trên thanh "quét", phần cam (truyền khối) chiếm gần hết. | (đủ) |
| **Tìm nhị phân** (s06-01, s06-02, s06-03b) | Tệp xếp theo khóa và không có khối tràn thì đọc tối đa 9 khối. Thanh gần như toàn xanh: đọc ít khối hơn quét nhưng mỗi khối một lần định vị, nên vẫn chậm. | Đọc khối nào, bỏ nửa nào, vì sao bỏ nửa kia vẫn đúng, vì sao là ⌊log₂⌋ + 1 (s06-01, s06-06). |
| **B+-Tree, tìm điểm** (s06-01, s06-03b) | Theo hình bên phải s06-03b: gốc → nút trong → nút trong → lá → bản ghi, tức 4 mức và 5 khối. | Dùng khóa trong nút để chọn nhánh thế nào, vì sao nhánh được chọn chắc chắn chứa khóa (s06-01, s06-03b). |
| **B+-Tree, giữ ba mức trên trong bộ nhớ** (s06-03b) | Gốc và hai nút trong đã nằm trong bộ nhớ, chỉ phải đọc lá và khối bản ghi: 5 khối còn 2, thanh lọt dưới vạch 1 giây. | Phải giữ bao nhiêu khối trong bộ nhớ, tức cái giá của giả thiết "đệm" (s06-03b). |
| **B+-Tree, tìm khoảng** (s06-01, s06-03, s06-05) | Đi xuống lá đầu rồi lấy các khóa trong khoảng. | Cách sang lá kế, khi nào dừng, "phân cụm" thay đổi việc lấy bản ghi ra sao (s06-01, s06-03, s06-05). |
| **B+-Tree, chèn** (s06-01) | Với n ≥ 3 thì "giữ định nghĩa". | Định nghĩa gồm những điều kiện nào. Các bước tìm lá, tách, đưa lên cha (s06-01). |
| **Băm mở rộng** (s06-01, s06-02, s06-03b) | Bảng nằm trong bộ nhớ, không tràn thì đọc 1 khối. Đây là thanh ngắn nhất (410 ms). | Tra bảng bằng gì; g, g_j là gì; vì sao nhiều mục trỏ chung một thùng; khi nào tách hay nhân đôi (s06-01). |
| **Bitmap** (s06-01, s06-02, s06-06) | Dùng phép toán trên bit cho thuộc tính có ít giá trị. | Mỗi bit ứng với gì, kết hợp điều kiện thế nào, có phải đọc khối bản ghi sau đó không, E là gì (s06-01, s06-06). |
| **Trộn danh sách** (s06-01, s06-02) | Hai danh sách tăng nghiêm ngặt, số lần so không quá tổng độ dài. | Tìm giao hay hợp, hai con trỏ đi thế nào, vì sao cần "tăng nghiêm ngặt" (s06-01). |
| **Chọn cấu trúc** (sơ đồ s06-03) | Một khóa → B+-Tree hay băm. Khoảng → B+-Tree. Nhiều điều kiện → bitmap. Từ khóa → chỉ mục đảo. Mọi nhánh đều phải so với quét. | "m nhỏ" là bao nhiêu, có phải là 6 ở trên trang không. Tìm nhị phân không có trong sơ đồ (s06-03). |
| **Phép chọn có phủ định** (s06-04, s06-05) | Đổi phủ định thành một khoảng (≥ Brooklyn) hoặc hai khoảng (< hoặc > Brooklyn), rồi chọn giữa quét và tìm khoảng. | Vì sao (b) "thường quét", và "bỏ qua nhiều khối Brooklyn" giúp được gì (s06-05). |

### 1.3. Các công thức chính

| Công thức | Kể lại bằng lời | Không rút ra được từ trang chiếu |
|---|---|---|
| 4 + 400·0,1 = 44 (s06-03) | 4 (xanh) là một lần định vị, 400·0,1 (nâu) là truyền 400 khối. 44 ms là chi phí của quét, dùng làm mốc. | Màu xanh và nâu ứng với định vị và truyền chỉ được chú thích ở trang sau (s06-03b). |
| (4 + m)·4,1 ≤ 44 ⟺ m ≤ 6 (s06-03) | 4 = h_i lần đọc nút từ gốc tới lá, cộng m lần đọc bản ghi, mỗi lần 4,1 ms. Với m = 6 được 41, với m = 7 được 45,1. | Công thức tìm khoảng ở s06-01 có thêm "+1" (lá cuối), sao ở đây chỉ có 4? Dòng kết luận ghi "khóa khớp trên một lá" nhưng không nói lá đó cũng chứa khóa đầu tiên vượt khoảng (s06-03). |
| (⌊log₂ b_r⌋ + 1)(t_S + t_T) | Số khối đọc tối đa nhân thời gian đọc rời một khối. 400 khối cho 9 lần, mỗi lần 4,1 ms. | Vì sao cơ số 2, vì sao làm tròn xuống rồi cộng 1 (s06-01). |
| h_i ≤ ⌈log_⌈n/2⌉ N⌉ | Cận trên của số mức. | Vì sao cơ số là nửa bậc, vì sao cần n ≥ 4 (s06-01). |
| (h_i + 1)(t_S + t_T) | Mỗi mức đọc một nút, thêm một khối bản ghi. Khớp với hình 5 ô ở s06-03b. | (đủ) |
| h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1 nút | h_i là đường từ gốc xuống lá. | Mẫu số đo gì, "+1" là nút nào (s06-01). |
| 2^(g−g_j) mục trỏ tới thùng j | Số mục cùng trỏ vào một thùng. | g, g_j là gì, vì sao là lũy thừa của 2 (s06-01). |
| ⌈n_r/w⌉ phép toán | Số phép toán trên bit. | n_r, w là gì, vì sao chia (s06-01, s06-02). |
| ≤ \|L₁\| + \|L₂\|; ≤ 2t_S + (b₁ + b₂)t_T | Hai lần định vị cộng truyền các khối của hai danh sách. | b₁, b₂ là gì, vì sao số lần so có cận này (s06-01, s06-02). |
| 100·k·(4 + 0,1), k = 9, 5, 2, 1, và 100·44 (s06-03b) | Số khối đọc rời của mỗi truy vấn, nhân 4,1 ms, nhân 100 truy vấn. | Năm dòng không có tên cấu trúc, phải dò sang thanh bên phải. Chỉ dòng đầu có "ms". Vì sao so với 1 000 (s06-03b). |
| ¬(x < B) ⟺ x ≥ B; ¬(x = B) ⟺ x < B ∨ x > B | Đảo điều kiện thành một hoặc hai khoảng. | (đủ) |

**Tóm lại:** em kể lại được quét, bộ đệm, năm thanh, ngưỡng m (khi chấp nhận giả thiết) và phép phủ định. Với 6 trong 11 phương pháp, em mới thuộc được tên, giả thiết và công thức, chưa kể lại được thuật toán chạy thế nào và vì sao đúng.

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Đã thực hiện

| Đề xuất | Trang | Đánh giá |
|---|---|---|
| Thêm "khóa khớp nằm trong một lá" vào dòng Kết luận của ngưỡng m (mục 3.1 cũ, cách sửa tối thiểu) | lec12-s06-03 | **Làm một nửa.** Kết luận "từ m = 7, quét nhanh hơn" vẫn đúng. Nhưng "⟺ m ≤ 6" chỉ đúng khi không phải đọc lá kế, tức khóa đầu tiên vượt khoảng cũng nằm trên lá đó. Giả thiết mới chưa nói điều này, và trang không cho thấy vì sao "+1" ở s06-01 biến mất. Hình "thanh ngân sách" chưa làm. |
| Kết luận trả lời yêu cầu ≤ 10 ms (mục 3.3 cũ) | lec12-s06-03b | **Tốt nhưng chưa nối.** Câu "chỉ cây có đệm và băm không tràn giữ mỗi truy vấn ≤ 10 ms" là kết luận đúng của cả bài. Tuy vậy, trang không nhắc đây là yêu cầu ở lec12-s01-04b và lec12-s01-05 ("tối đa 2 khối rời"). Câu này cũng chuyển từ tổng 100 truy vấn sang từng truy vấn mà không ghi phép đổi 1 000/100. |
| Thêm giả thiết còn thiếu (mục 3.2 cũ) | lec12-s06-01 | **Làm 2 trên 5.** Đã có "không tràn" (tìm nhị phân) và "chỉ chèn" (băm mở rộng). Còn thiếu "khớp một bản ghi" (tìm điểm), "v chưa có" (chèn), và NOT = 2⌈n_r/w⌉ phải AND với E (bitmap). |
| Đơn vị ms | lec12-s06-03b | Mới có ở dòng đầu. Bốn dòng sau vẫn chưa có. |

### 2.2. Chưa thực hiện

| Đề xuất | Trang |
|---|---|
| Ghi nhãn cấu trúc cạnh 5 dòng công thức; đổi ô "bản ghi" thành "khối bản ghi"; câu dẫn nói về cả 5 thanh (câu hiện tại chỉ giải thích "B+-Tree, đệm") | lec12-s06-03b |
| Hàng "lấy bản ghi: phân cụm t_S + b·t_T / không phân cụm ≤ m(t_S + t_T)"; số liệu ngưỡng khi có phân cụm | lec12-s06-01, s06-03 |
| Đổi tiêu đề "Vấn đề trung tâm"; tách sơ đồ chọn sang trang riêng và phóng to; thay "m nhỏ" bằng số; thêm tìm nhị phân vào sơ đồ | lec12-s06-03 |
| Gộp hai bảng; thêm hình gợi nhớ thao tác của từng thuật toán; bitmap thêm "+ đọc khối kết quả" | lec12-s06-01, s06-02 |
| Câu mở đầu dạng câu hỏi | lec12-s06-00 |
| Dãy thành phố để tô phần phủ định; sửa câu cuối trang | lec12-s06-04, s06-05 |
| Gợi ý và đáp án theo lượt bấm; câu hỏi số 4 | lec12-s06-06 |

Lần chỉnh sửa này chỉ sửa câu chữ trong ba trang (s06-01, s06-03, s06-03b). Không có hình nào được thêm hay sửa. Vì vậy phần "Không rút ra được" ở mục 1.2 gần như giữ nguyên.

---

## 3. Vấn đề cần sửa, theo thứ tự ưu tiên

### 3.1. Gom ba trang thành một quy tắc: "44 ms quét = 10 lần đọc rời" (lec12-s06-03, s06-03b)

Sinh viên đã gặp đúng phép so này ở lec12-s05-03: 10·4,1 = 41 < 44 < 45,1 = 11·4,1. Ngưỡng m ở s06-03 là cùng phép so đó, chỉ trừ đi 4 lần đọc chỉ mục. Hiện không trang nào nói ra quy tắc chung. Vì vậy sinh viên thấy ba con số (41/45,1 ở bitmap, m ≤ 6, ≤ 10 ms) như ba bài riêng.

Mạch còn dùng **hai ngân sách** mà không gọi tên:
- **Ngân sách đề bài**: 10 ms, tức 2 khối rời (lec12-s01-05). s06-03b dùng ngân sách này.
- **Ngân sách "không thua quét"**: 44 ms, tức 10 khối rời. s06-03 dùng ngân sách này.

**Hình đề xuất: "hai ngân sách ô đọc"**, đặt ở s06-03, thay cho bốn dòng công thức:

- **Thước 1 (ngân sách quét).** Một hàng 10 ô bằng nhau, mỗi ô 4,1 ms (4 xanh + 0,1 nâu), ghi "1 lần định vị + 1 khối". Ô thứ 11 nét đứt, gạch chéo, ghi "45,1 > 44". Phía trên là thanh quét 4 + 40 = 44 ms cùng tỉ lệ, vạch đứt dọc ở 44 ms.
- **Các hàng điền ô**, mỗi lượt bấm hiện một hàng:
  - (a) B+-Tree, đệm rỗng: 4 ô "gốc, nút trong, nút trong, lá" màu xám, 6 ô "bản ghi 1…6" màu trắng. Chú thích: "còn 6 ô → m ≤ 6".
  - (b) Cùng hàng (a), chèn thêm ô nét đứt "lá kế" sau ô lá. Chú thích: "khóa vượt khoảng nằm ở lá sau → còn 5 ô → m ≤ 5". Hàng này làm rõ giả thiết mà dòng Kết luận còn thiếu, và giải thích "+1" ở s06-01.
  - (c) Bitmap, bảng bit trong bộ nhớ: 0 ô chỉ mục, 10 ô bản ghi. Chú thích: "đọc tối đa 10 khối rời (lec12-s05-03)".
  - (d) Chỉ mục phân cụm: 4 ô chỉ mục, rồi 1 ô định vị, rồi một dải mảnh liền "0,1 ms/khối" kéo tới vạch 44. Chú thích: "16,4 + 4 + 0,1·b ≤ 44 ⇔ b ≤ 236 khối ≈ 5 900 bản ghi".
- **Thước 2 (ngân sách đề bài).** Ở s06-03b, vẽ một thước 2 ô, ghi "10 ms = 2 ô (lec12-s01-05)". Hàng "B+-Tree, đệm" lấp đúng 2 ô, hàng "băm" lấp 1 ô.

Hình này cho sinh viên đếm ra số 6 trước khi gặp bất phương trình. Nó cũng gỡ chỗ số "4" vừa là 4 ms vừa là 4 mức, và làm hai cụm "phân cụm hay m nhỏ" (s06-03, s06-05) thành hai con số cụ thể: m ≤ 6 và ≤ 236 khối.

**Kết luận đề xuất cho s06-03:**
> Đệm rỗng, không phân cụm: m ≤ 5 chỉ mục chắc thắng; m = 6 thắng nếu không phải đọc lá kế; từ m = 7 quét thắng. Phân cụm: chỉ mục thắng tới khoảng 236 khối.

### 3.2. Trả lời câu hỏi mở đầu bài một cách tường minh (lec12-s06-03b, s06-03)

- **Đổi tiêu đề s06-03** thành câu hỏi riêng của trang: "Truy vấn khoảng: bao nhiêu bản ghi thì quét nhanh hơn?". Dành chữ "vấn đề trung tâm" cho s06-03b.
- **Câu dẫn s06-03b**, thay cho câu hiện tại: "Tình huống mở đầu (lec12-s01-04b): 100 truy vấn điểm mỗi giây, tức mỗi truy vấn ≤ 10 ms ≈ 2 khối rời. Cấu trúc nào đạt?". Chuyển câu "B+-Tree, đệm: …" thành chú thích cạnh khung "bộ nhớ" trong hình.
- **Nhãn cho 5 dòng công thức**, thêm "ms" vào mọi dòng, và cột "khối rời mỗi truy vấn":

  | Nhãn | Khối mỗi truy vấn | Mỗi truy vấn |
  |---|---|---|
  | quét | 1 định vị + 400 khối | 44 ms |
  | tìm nhị phân | 9 rời | 36,9 ms |
  | B+-Tree, đệm rỗng | 5 rời | 20,5 ms |
  | B+-Tree, 3 mức trong bộ nhớ | 2 rời | 8,2 ms |
  | băm, bảng trong bộ nhớ, không tràn | 1 | 4,1 ms |

- **Ghi cái giá của giả thiết "đệm".** Với takes, n = 20 và 10 000 khóa, có khoảng ≥ 527 lá, nên ba mức trên gồm khoảng 30–60 khối. Ghi cạnh khung "bộ nhớ": "≈ 30–60 khối giữ sẵn". Với băm, ghi "bảng địa chỉ trong bộ nhớ". Ghi như vậy khớp đúng thông điệp ở s06-00 rằng chỉ mục chỉ thắng khi giả thiết đúng.
- **Sửa nhãn ô "bản ghi"** trong hình thành "khối bản ghi".
- **Kết luận có trích nguồn:** "Trả lời lec12-s01-05: B+-Tree giữ 3 mức trên trong bộ nhớ, hoặc băm không tràn; cả hai đọc ≤ 2 khối rời mỗi truy vấn (8,2 và 4,1 ms ≤ 10 ms)."

### 3.3. Bảng tổng kết: thêm cột "vì sao đúng" để sinh viên kể lại được thuật toán (lec12-s06-01, s06-02)

Hai bảng hiện lặp nhau khoảng một nửa (tìm nhị phân, tìm điểm, ⌈n_r/w⌉, trộn), và chưa bảng nào nói thuật toán **làm gì**. Bài đã kết thúc bằng một trang về bất biến (lec12-s07-10), nên cách gọn nhất là gộp hai bảng thành một với các cột: **Cấu trúc | Thao tác chính (một câu) | Bất biến làm nó đúng | Chi phí (có đơn vị) | Giả thiết**.

| Cấu trúc | Thao tác chính | Bất biến |
|---|---|---|
| Tìm nhị phân | Đọc khối giữa, so với khóa nhỏ nhất và lớn nhất, bỏ nửa không chứa v | v, nếu có, nằm trong [lo, hi] |
| B+-Tree, tìm | Ở mỗi nút chọn P_j với K_{j−1} ≤ v < K_j | v, nếu có, nằm dưới nút đang xét |
| B+-Tree, khoảng | Xuống lá đầu, đi theo con trỏ lá kế tới khóa vượt khoảng | Lá nối theo thứ tự khóa |
| B+-Tree, chèn | Chèn vào lá; đầy thì tách, đưa mốc lên cha, có thể tạo gốc mới | Mọi lá cùng mức, mỗi nút đầy từ một nửa |
| Băm mở rộng | Tra g bit đầu; thùng đầy thì tách, khi g_j = g thì nhân đôi bảng | Thùng j nhận 2^(g−g_j) mục có chung g_j bit đầu |
| Bitmap | AND/OR từng từ máy; NOT = bù rồi AND với E | Bit j = 1 ⇔ bản ghi j tồn tại và có A = a |
| Trộn danh sách | Bằng thì xuất và tiến cả hai; khác thì tiến con trỏ ở số nhỏ hơn | Số đã qua nhỏ hơn hai số đang chỉ |

Trang thứ hai, sau khi gộp bảng, dùng cho **7 hình gợi nhớ thu nhỏ**, mỗi lượt bấm một hình, lấy lại hình đã có:
- dãy 400 → 200 → … → 1 (lec12-s02-06);
- đường tìm Katz (lec12-s03-14);
- ba lá "lá đầu, lá giữa, lá cuối" (lec12-s03-06);
- ba khung chèn Lamport (lec12-s03-12);
- 4 mũi tên vào thùng Mozart (lec12-s04-07);
- hàng "bù AND E" (lec12-s05-04);
- hai con trỏ i, j (lec12-s05-07).

Cũng ở bảng này:
- **Thêm hàng "B+-Tree: lấy bản ghi"**: phân cụm t_S + b·t_T; không phân cụm ≤ m(t_S + t_T).
- **Hoàn tất giả thiết**: "khớp một bản ghi" (tìm điểm), "v chưa có" (chèn), NOT 2⌈n_r/w⌉ (bitmap).
- **Thêm vào dòng bitmap**: "+ đọc các khối kết quả: so với quét" (lec12-s05-03: 8,2 > 4,4 ms).

### 3.4. Sơ đồ chọn cấu trúc (lec12-s06-03)

- **Tách sang trang riêng và phóng to.** Chữ nhãn hiện khoảng 14 px trên khung 1600 px.
- **Thay chữ bằng số:** "khoảng: không phân cụm m ≤ 6; phân cụm ≤ 236 khối". "Một khóa: đạt 10 ms nếu đệm 3 mức (2 khối) hoặc băm không tràn (1 khối)".
- **Thêm nhánh tìm nhị phân:** "tệp xếp, không tràn: 9 khối rời, 36,9 ms, không đạt 10 ms".
- **Đổi dải đáy** thành "so với quét: ≤ 10 lần đọc rời mới thắng 44 ms", nối với hình ở 3.1.

### 3.5. Phép chọn có phủ định (lec12-s06-04, s06-05)

- **Trên s06-04:** một dãy ô đã xếp: Albany, Boston, Brooklyn, Brooklyn, Brooklyn, Chicago, Denver. Lượt 1 tô phần thỏa "< Brooklyn". Lượt 2 đảo phần tô, câu (a) còn 1 đoạn liền. Câu (b) đảo "= Brooklyn", còn 2 đoạn ở hai đầu.
- **Trên s06-05**, cột "Chọn" ghi theo số từ 3.1:
  - (a) không phân cụm: chỉ mục nếu m ≤ 6; phân cụm: chỉ mục nếu phần cần lấy ≤ 236 khối.
  - (b): hai đoạn cộng lại thường gần cả tệp, nên quét. Chỉ khi Brooklyn chiếm phần lớn các khối, chỉ mục phân cụm mới bỏ qua được khúc giữa.
- **Thêm hình hai phân bố**, mỗi phân bố là một thanh 400 khối: Brooklyn chiếm 10 khối (chọn quét) và Brooklyn chiếm 300 khối (chọn hai khoảng: 2 lần đi xuống cây cộng khoảng 100 khối liền).

### 3.6. Câu hỏi tự kiểm tra (lec12-s06-06)

- **Đáp án theo lượt bấm:**
  - Câu 1: chuỗi 400 → … → 1 gồm 9 lần đọc.
  - Câu 2: ⌈log₃ 20⌉ = 3.
  - Câu 3: tại vị trí đã xóa, E = 0.
- **Câu 4, kiểm tra đúng ý của mạch:** "Cùng 7 bản ghi khớp: (i) không phân cụm, đệm rỗng; (ii) không phân cụm, 3 mức trên trong bộ nhớ; (iii) phân cụm. Quét hay chỉ mục?"
  - (i) 11 ô = 45,1 ms: quét.
  - (ii) 1 + 7 = 8 ô = 32,8 ms: chỉ mục.
  - (iii) 16,4 + 4 + 0,1 = 20,5 ms: chỉ mục.

### 3.7. Trang mở đầu và hai trang cuối (lec12-s06-00, s06-07, s06-08)

- **s06-00:** đổi câu khẳng định thành câu hỏi: "Đã có chỉ mục, vì sao đôi khi vẫn nên quét 400 khối?". Đổi dòng từ khóa thành chuỗi "loại truy vấn → số bản ghi khớp → số khối đọc rời → so với 10 ô".
- **s06-08:** đổi dòng "Bài 13: …" thành câu nối, ví dụ "Bài 13: khi dữ liệu không vừa bộ nhớ, sắp xếp và kết nối cũng được tính bằng số lần định vị và truyền khối."

---

## 4. Trình tự đề xuất

| Bước | Trang | Nội dung |
|---|---|---|
| 1 | s06-00 | Câu hỏi mở đầu |
| 2 | s06-03b (đưa lên trước) | Trả lời tình huống 100 truy vấn/giây bằng 5 thanh có nhãn và thước 2 ô |
| 3 | s06-03 | Ngưỡng khoảng bằng thước 10 ô; so phân cụm với không phân cụm |
| 4 | Trang mới | Sơ đồ chọn cấu trúc, phóng to, có số |
| 5 | s06-01 + s06-02 (gộp) và trang hình gợi nhớ | Bảng có cột "thao tác chính" và "bất biến" |
| 6 | s06-04 → s06-08 | Như hiện tại, cộng các bổ sung ở 3.5–3.7 |

---

## 5. Chấm điểm

- **Ý đồ của mạch:** kết luận mới ở s06-03b nói đúng câu trả lời của bài, nhưng không nối với lec12-s01-05, và tiêu đề "Vấn đề trung tâm" vẫn nằm ở trang khác. Mục 1.1 còn hai chỗ chưa rút ra được, nên chưa đạt 9.
- **Hiểu trực quan thuật toán:** không đổi. 6 trên 11 phương pháp chưa kể lại được.
- **Mạch dẫn dắt:** thứ tự trang không đổi; bảng vẫn đứng trước câu hỏi.
- **Trực quan hóa:** không có hình mới.
- **Liên kết ví dụ–toán:** giả thiết ở s06-03 tốt hơn nhưng chưa đủ để có "⟺ m ≤ 6". Năm dòng ở s06-03b vẫn không có nhãn. Ý 3 chưa làm đủ.
- **Cân bằng trực giác–chứng minh:** bảng có giả thiết nhưng không có lý do vì sao đúng.
- **Từ lý thuyết đến thuật toán:** không đổi.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

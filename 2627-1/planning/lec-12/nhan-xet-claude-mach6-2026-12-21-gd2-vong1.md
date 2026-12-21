# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 10 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-03b, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach6-2026-12-21-vong5.md`.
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

Báo cáo này dựa trên 10 ảnh trong thư mục `trang/`, có đối chiếu với `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Trong `mach.md` không có dấu ⟨bấm k⟩, nên mọi nội dung của một trang hiện ra cùng lúc.

---

## 1. Kể lại như sinh viên

*Ở mục này, em chỉ dùng những gì có trên mặt 10 trang của mạch 6.*

### 1.1. Ý đồ của phần này

Bảng đăng ký học có 400 khối. Dù đã có chỉ mục, chỉ mục chưa chắc nhanh hơn quét cả bảng, vì nó chỉ thắng khi giả thiết của nó đúng với truy vấn. Muốn chọn đúng, em phải xem loại truy vấn, số bản ghi khớp, số khối phải đọc và các giả thiết (lec12-s06-00).

Phần này đi qua các bước sau:

1. Gom các kết quả đã học vào hai bảng (lec12-s06-01, lec12-s06-02).
2. Tính ngưỡng m = 7: từ ngưỡng này trở đi, quét nhanh hơn B+-Tree. Sau đó là sơ đồ chọn cấu trúc theo loại truy vấn (lec12-s06-03).
3. So sánh thời gian đĩa của 100 truy vấn điểm trên năm cấu trúc (lec12-s06-03b).
4. Vận dụng vào phép chọn có phủ định, rồi tự kiểm tra (lec12-s06-04 → lec12-s06-06).

Có hai chỗ em không rút ra được từ trang chiếu:

- Vì sao lại là 100 truy vấn và vạch 1 giây, và trang lec12-s06-03b trả lời câu hỏi nào của bài (lec12-s06-03b).
- Tiêu đề "Vấn đề trung tâm" ở lec12-s06-03 có phải vấn đề của cả bài không (lec12-s06-03).

### 1.2. Các phương pháp và thuật toán

**Quét** (lec12-s06-02, lec12-s06-03b)
- *Ý tưởng:* đọc hết tệp và kiểm tra từng bản ghi.
- *Các bước:* định vị một lần tới đầu tệp, đọc liền 400 khối, giữ lại các bản ghi thỏa điều kiện.
- *Vì sao dùng được:* quét dùng được với mọi điều kiện, nên là mốc để so sánh. Nhìn thanh "quét" ở lec12-s06-03b, em thấy phần xanh (định vị) rất ngắn, còn phần cam (truyền khối) chiếm gần hết.

**Tìm nhị phân** (lec12-s06-01, lec12-s06-02, lec12-s06-03b, lec12-s06-06)
- *Ý tưởng:* tệp đã xếp theo khóa thì không phải đọc hết.
- *Điều em thấy được:* mỗi truy vấn đọc tối đa 9 khối. Thanh "tìm nhị phân" gần như toàn màu xanh, nên em hiểu được vì sao đọc ít khối mà vẫn chậm: mỗi khối phải định vị riêng.
- *Khác quét ở đâu:* đọc ít khối hơn, nhưng tốn nhiều lần định vị hơn.
- *Chưa rút ra được:* chọn khối nào để đọc, loại nửa nào, khi nào dừng, vì sao bỏ nửa kia mà vẫn đúng (lec12-s06-01, lec12-s06-02, lec12-s06-06).

**B+-Tree, tìm điểm** (lec12-s06-01, lec12-s06-02, lec12-s06-03b)
- *Ý tưởng:* dùng cây cân bằng để dẫn đường tới khối chứa bản ghi.
- *Các bước (theo hình bên phải lec12-s06-03b):* gốc → nút trong → nút trong → lá → khối bản ghi, tổng cộng 4 mức và 5 khối.
- *Khác tìm nhị phân:* số khối đọc là số mức cộng 1, không phụ thuộc trực tiếp vào 400 khối.
- *Chưa rút ra được:* dùng khóa trong nút để chọn nhánh thế nào, vì sao nhánh được chọn chắc chắn chứa khóa (lec12-s06-01, lec12-s06-03b).

**Giữ ba mức trên của cây trong bộ nhớ** (lec12-s06-03b)
- *Ý tưởng:* các khối đã có trong bộ nhớ thì không phải đọc lại từ đĩa.
- *Các bước:* đi qua gốc và hai nút trong mà không đọc đĩa, chỉ đọc lá và khối bản ghi. Số khối đọc giảm từ 5 xuống 2, và thanh "B+-Tree, đệm" lọt dưới vạch 1 giây.
- *Mức độ:* em kể lại được trọn vẹn phương pháp này.

**B+-Tree, tìm khoảng** (lec12-s06-01, lec12-s06-03, lec12-s06-05)
- *Ý tưởng:* dùng cây để lấy mọi khóa nằm trong một khoảng.
- *Chưa rút ra được:* cách tìm lá đầu, đi sang lá kế, biết khi nào hết khoảng, và "phân cụm" thay đổi việc lấy bản ghi ra sao (lec12-s06-01, lec12-s06-03, lec12-s06-05).

**B+-Tree, chèn** (lec12-s06-01)
- *Điều em thấy được:* có kết quả "giữ định nghĩa" với n ≥ 3.
- *Chưa rút ra được:* "định nghĩa" gồm những điều kiện nào, và chèn chạy qua những bước nào (tìm lá, tách, đưa lên cha) (lec12-s06-01).

**Băm mở rộng** (lec12-s06-01, lec12-s06-02, lec12-s06-03b)
- *Ý tưởng:* tra bảng trong bộ nhớ để biết ngay phải đọc thùng nào.
- *Điều em thấy được:* mỗi truy vấn đọc 1 khối (410 ms cho 100 truy vấn), nhanh nhất trong năm thanh.
- *Chưa rút ra được:* tra bảng bằng gì, g và g_j là gì, vì sao nhiều mục trỏ cùng một thùng, khi nào bảng "mở rộng", và thùng chứa bản ghi hay chỉ chứa con trỏ (lec12-s06-01, lec12-s06-02, lec12-s06-03b).

**Bitmap** (lec12-s06-01, lec12-s06-02, lec12-s06-03, lec12-s06-06)
- *Ý tưởng:* dùng phép toán trên bit để kết hợp nhiều điều kiện trên các thuộc tính có ít giá trị.
- *Chưa rút ra được:* mỗi bit ứng với gì, kết hợp điều kiện thế nào, sau đó có phải đọc khối bản ghi không, E là gì (lec12-s06-01, lec12-s06-02, lec12-s06-06).

**Trộn danh sách (chỉ mục đảo)** (lec12-s06-01, lec12-s06-02, lec12-s06-03)
- *Điều em thấy được:* hai danh sách tăng nghiêm ngặt, số lần so không vượt tổng độ dài hai danh sách.
- *Chưa rút ra được:* đang tìm giao hay hợp, hai con trỏ di chuyển thế nào, vì sao cần "tăng nghiêm ngặt" (lec12-s06-01, lec12-s06-02).

**Chọn cấu trúc** (lec12-s06-03, sơ đồ)
- *Ý tưởng:* chọn nhánh theo loại truy vấn.
  - Một khóa → B+-Tree hoặc băm (băm cần bảng trong bộ nhớ và không tràn).
  - Khoảng → B+-Tree (cần phân cụm hoặc m nhỏ).
  - Nhiều điều kiện → bitmap (cần ít giá trị).
  - Từ khóa → chỉ mục đảo (cần danh sách tăng).
  - Mọi nhánh đều phải so với quét.
- *Chưa rút ra được:* "m nhỏ" là bao nhiêu, có phải chính là 6 ở phía trên trang không. Tìm nhị phân cũng không có trong sơ đồ (lec12-s06-03).

**Phép chọn có phủ định** (lec12-s06-04, lec12-s06-05)
- *Ý tưởng:* đổi phủ định thành một hoặc hai khoảng để dùng được B+-Tree. Câu (a) thành một khoảng "≥ Brooklyn", câu (b) thành hai khoảng "< Brooklyn" hoặc "> Brooklyn". Sau đó chọn giữa quét và tìm khoảng.
- *Chưa rút ra được:* vì sao câu (b) "thường quét", và vì sao "Brooklyn chiếm nhiều khối" lại có lợi cho chỉ mục (lec12-s06-05).

### 1.3. Các công thức chính

| Công thức | Kể lại bằng lời | Không rút ra được từ trang chiếu |
|---|---|---|
| t_S + b_r·t_T (lec12-s06-02); 4 + 400·0,1 = 44 (lec12-s06-03) | Quét gồm một lần định vị (4) cộng truyền 400 khối, mỗi khối 0,1. Kết quả 44 là mốc để so. | Chú giải màu và đơn vị ms chỉ có ở lec12-s06-03b. Ở lec12-s06-03, số 4 vừa là thời gian định vị vừa là số mức cây. |
| (⌊log₂ b_r⌋ + 1)(t_S + t_T) | Số khối đọc tối đa nhân với thời gian đọc riêng một khối. Với b_r = 400 thì đọc 9 khối, mỗi khối 4,1 ms. | Vì sao cơ số 2, vì sao làm tròn xuống rồi cộng 1 (lec12-s06-01, lec12-s06-06). |
| h_i ≤ ⌈log_{⌈n/2⌉} N⌉ | Cận trên số mức theo bậc n và số khóa N. Bậc 6 cho cơ số 3, và ⌈log₃ 20⌉ = 3. | Vì sao cơ số là nửa bậc, vì sao cần n ≥ 4 (lec12-s06-01). |
| (h_i + 1)(t_S + t_T) | Mỗi mức đọc một nút, cộng thêm một khối bản ghi. Hình 5 ô ở lec12-s06-03b khớp với công thức này. | (đủ) |
| h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1 nút | h_i là đường xuống lá; m là số khóa khớp. | Mẫu số đo gì, số "+1" là nút nào, đã tính khối bản ghi chưa. Biểu thức này cũng không khớp với 4 + m ở lec12-s06-03 (lec12-s06-01). |
| 2^(g − g_j) mục trỏ tới thùng j | Số mục cùng trỏ vào một thùng. | g, g_j, vì sao lấy lũy thừa của 2 (lec12-s06-01). |
| t_S + t_T (băm) | Một lần định vị cộng một khối. | Thùng có chứa luôn bản ghi không (lec12-s06-02). |
| ⌈n_r/w⌉ phép toán | Số phép toán trên bit. | n_r, w là gì; vì sao chia; kết quả so với thời gian đĩa thế nào (lec12-s06-01, lec12-s06-02). |
| ≤ \|L₁\| + \|L₂\| lần so; 2t_S + (b₁ + b₂)t_T | Hai lần định vị cộng truyền các khối của hai danh sách. | Vì sao mỗi lần so lại tiến gần tới lúc dừng; b₁, b₂ là gì (lec12-s06-01, lec12-s06-02). |
| (4 + m)·4,1 ≤ 44 ⟺ m ≤ 6 | 4 lần đọc chỉ mục cộng m lần đọc bản ghi, mỗi lần 4,1 ms, so với 44 ms. Với m = 6 được 41, với m = 7 được 45,1. | Vì sao chỉ có 4 lần đọc chỉ mục trong khi công thức khoảng ở lec12-s06-01 có thêm hạng "+1"; nếu nhiều bản ghi khớp nằm chung một khối thì tính thế nào (lec12-s06-03). |
| 100·k·(4 + 0,1), với k = 9, 5, 2, 1, và 100·44 | Số khối đọc riêng của mỗi truy vấn, nhân 4,1 ms, nhân 100 truy vấn. | Năm dòng công thức không có nhãn tên cấu trúc. Vì sao mốc là 1 000 ms (lec12-s06-03b). |
| ¬(x < B) ⟺ x ≥ B; ¬(x = B) ⟺ x < B ∨ x > B | Đảo điều kiện thành một khoảng hoặc hai khoảng. | (đủ) |

**Tóm lại:** em kể lại được quét, ngưỡng m, bộ đệm, bảng so sánh năm cấu trúc và phép phủ định. Với 6 trong 11 phương pháp, em mới thuộc được tên, giả thiết và công thức, chứ chưa kể lại được thuật toán chạy thế nào.

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Thay đổi nhận thấy được

| Thay đổi | Trang | Đánh giá |
|---|---|---|
| Biểu đồ mở rộng từ 3 lên 5 thanh: quét, tìm nhị phân, B+-Tree, B+-Tree có đệm, băm không tràn. Tiêu đề đổi thành "theo cấu trúc". | lec12-s06-03b | **Tốt.** Bảng chi phí ở lec12-s06-02 lần đầu được thay số trên cùng một tỉ lệ. Hai thanh xanh và cam cho thấy rất rõ: quét tốn thời gian ở phần truyền khối, còn tìm nhị phân tốn ở phần định vị (3 600 trên 3 690 ms). Đây là hình trực quan tốt nhất của mạch. |
| Hàng "B+-Tree: chèn" bỏ cận "ghi ≤ 2h_i + 1" (chưa từng được dạy), thay bằng "n ≥ 3, giữ định nghĩa". | lec12-s06-01 | **Hợp lý nhưng chưa trọn.** Kết quả nay khớp với lec12-s03-13. Còn thiếu giả thiết "v chưa có", và cụm "giữ định nghĩa" chưa nói định nghĩa gồm những gì (lá cùng mức, độ đầy). |

### 2.2. Đề xuất chưa thực hiện

| Đề xuất trước | Trang | Tình trạng |
|---|---|---|
| Ghi nhãn cấu trúc cạnh từng dòng công thức; đổi ô "bản ghi" thành "khối bản ghi"; ghi phần tiết kiệm định lượng; hỏi lại ví dụ 7 bản ghi khi có bộ đệm | lec12-s06-03b | Chưa làm. Việc thiếu nhãn nay **nặng hơn**, vì có 5 dòng thay vì 3. Câu dẫn "Giữ ba mức trên…" chỉ giải thích 1 trong 5 thanh. |
| Hình 7 bản ghi nằm trong 2 khối, 7 khối rời và 7 khối liền; đồ thị ngưỡng; tách sơ đồ chọn sang trang riêng | lec12-s06-03 | Chưa làm. |
| Hình gợi nhớ thao tác cho từng thuật toán; tách đơn vị CPU khỏi I/O; tách tìm điểm khỏi tìm khoảng | lec12-s06-01, lec12-s06-02 | Chưa làm. |
| Câu mở đầu dạng câu hỏi, chuỗi "hỏi gì → khớp bao nhiêu → đọc khối nào → định vị mấy lần" | lec12-s06-00 | Chưa làm. |
| Dãy thành phố để tô phần phủ định; hai phân bố Brooklyn; sửa câu cuối trang | lec12-s06-04, lec12-s06-05 | Chưa làm. |
| Gợi ý và đáp án theo lượt bấm; câu hỏi số 4 về ý chính của mạch | lec12-s06-06 | Chưa làm. |
| Cột năng lực cần đạt; nhóm tài liệu theo chủ đề; câu nối sang Bài 13 | lec12-s06-07, lec12-s06-08 | Chưa làm. |

---

## 3. Vấn đề cần sửa, theo thứ tự ưu tiên

### 3.1. Ngưỡng m ≤ 6 mâu thuẫn với công thức tìm khoảng trên chính mạch này (lec12-s06-03, lec12-s06-01)

Trang lec12-s06-01 ghi số nút tối đa khi tìm khoảng là h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1. Ví dụ ngưỡng ở lec12-s06-03 lại chỉ tính h_i = 4.

Với bảng takes, n = 20 (lec12-s03-07) nên mẫu số là ⌈19/2⌉ = 10:

| m | Số nút theo cận ở lec12-s06-01 | Thời gian xấu nhất | So với quét 44 ms |
|---|---|---|---|
| 5 | 4 + ⌊5/10⌋ + 1 = 5 | (5 + 5)·4,1 = 41 ms | chỉ mục thắng |
| 6 | 4 + ⌊6/10⌋ + 1 = 5 | (5 + 6)·4,1 = 45,1 ms | quét thắng |

Như vậy, "⟺ m ≤ 6" chỉ đúng khi bỏ qua lá cuối: mọi khóa khớp nằm trong lá đầu, và trong lá đó đã thấy một khóa vượt khoảng. Kết luận "từ m = 7, quét nhanh hơn" thì vẫn đúng, vì với m = 7, ngay cả trường hợp tốt nhất cũng thua.

**Sửa tối thiểu:** thêm "khóa khớp nằm trong một lá" vào dòng Kết luận. Hoặc nói đủ cả hai phía: "m ≤ 5: chỉ mục chắc chắn nhanh hơn; m ≥ 7: quét chắc chắn nhanh hơn; m = 6: tùy có phải đọc lá kế không".

**Hình đề xuất ("thanh ngân sách"), thay cho bốn dòng công thức:**
- Thanh trên cùng: quét, gồm 4 ms xanh và 40 ms cam. Một vạch đứt dọc đánh dấu 44 ms.
- Hàng dưới: các ô bằng nhau, mỗi ô 4,1 ms (xanh 4, cam 0,1), ghi "1 lần định vị + 1 khối".
  - 4 ô đầu ghi gốc, nút trong, nút trong, lá.
  - Tiếp theo là các ô "bản ghi 1, 2, …", hiện từng ô qua lượt bấm.
  - Ô thứ 7 vượt vạch 44 thì gạch chéo, giống quy ước ở lec12-s06-03b.
- Chú thích: "44 ms chứa được 10 ô (41 ms), ô thứ 11 vượt (45,1 ms). Trừ 4 ô chỉ mục, còn 6 ô cho bản ghi."
- Lượt bấm cuối: chèn một ô nét đứt "lá kế" sau ô lá. Lúc này m = 6 cũng vượt vạch.

Hình này cho sinh viên đếm ra số 6 trước khi gặp bất phương trình. Nó cũng gỡ chỗ dùng số 4 với hai nghĩa: đơn vị bây giờ là "ô", không còn là "4 ms".

### 3.2. Bảng tổng kết thiếu đúng kết quả mà bài toán trung tâm dùng (lec12-s06-01, lec12-s06-02)

Trang lec12-s06-03 tính "mỗi bản ghi khớp một lần định vị", còn lec12-s06-05 và sơ đồ chọn dựa vào "phân cụm". Cả hai đến từ bảng ở lec12-s03-08: chỉ mục phân cụm tốn t_S + b·t_T để lấy bản ghi, chỉ mục không phân cụm tốn tới m(t_S + t_T). Kết quả này **không có trong hai bảng tổng kết**.

- **Đề xuất:** thêm hàng "B+-Tree: lấy bản ghi | phân cụm: t_S + b·t_T; không phân cụm: ≤ m(t_S + t_T)".
- **Một ví dụ số đáng đưa ngay vào lec12-s06-03:** với chỉ mục phân cụm, chi phí là 4·4,1 + 4 + 0,1·b ≤ 44, tức b ≤ 236 khối. Mỗi khối takes chứa 25 bản ghi (lec12-s01-02), nên ngưỡng khoảng 5 900 bản ghi, so với 6 bản ghi khi không phân cụm. Hai con số đặt cạnh nhau giải thích luôn cụm "phân cụm hay m nhỏ" ở sơ đồ và ở lec12-s06-05.

Cột tên "Giả thiết không được bỏ" cũng đòi hỏi phải đủ giả thiết. Hiện còn thiếu:

| Hàng | Giả thiết còn thiếu | Nguồn |
|---|---|---|
| Tìm nhị phân | "không có khối tràn" | lec12-s02-07: khối tràn bị bỏ sót |
| B+-Tree, tìm điểm | "khớp một bản ghi" | lec12-s03-07 |
| B+-Tree, chèn | "v chưa có" | lec12-s03-13 |
| Băm mở rộng | "chèn theo thuật toán" nên đổi thành "chỉ chèn, không xóa" | lec12-s04-09 |
| Bitmap | NOT tốn 2⌈n_r/w⌉ và phải AND với E | lec12-s05-05 |

Riêng bitmap còn thiếu một bài học khớp đúng ý mạch 6: đếm bit thì nhanh, nhưng đọc các khối kết quả có thể chậm hơn quét (lec12-s05-03: 8,2 ms so với 4,4 ms). Nên thêm ở lec12-s06-02 dòng "+ đọc khối kết quả: so với quét".

### 3.3. Trang lec12-s06-03b đã trả lời câu hỏi của cả bài nhưng không nói ra

Trang lec12-s01-05 đặt vấn đề: mỗi truy vấn không quá 10 ms, tức tối đa 2 khối rời. Trang lec12-s06-03b cho thấy đúng hai cấu trúc đạt yêu cầu này, nhưng trên trang không có câu nào nối hai trang với nhau. Ngoài ra, trang lec12-s06-03 lại dùng tiêu đề "Vấn đề trung tâm" cho một bài toán khác (ngưỡng khoảng), nên sinh viên dễ nhầm.

**Đề xuất cho lec12-s06-03b:**
- **Câu dẫn mới,** thay cho "Giữ ba mức trên…": "Tình huống mở đầu: 100 truy vấn điểm mỗi giây, tức mỗi truy vấn ≤ 10 ms ≈ 2 khối rời."
- **Nhãn cho năm dòng công thức:** quét; tìm nhị phân; B+-Tree, đệm rỗng; B+-Tree, 3 mức trong bộ nhớ; băm, bảng trong bộ nhớ, không tràn. Thêm đơn vị ms cho mọi dòng.
- **Số khối cạnh tên mỗi thanh:**

  | Thanh | Số khối | Thời gian một truy vấn |
  |---|---|---|
  | quét | 1 lần định vị + 400 khối | 44 ms |
  | tìm nhị phân | 9 khối rời | 36,9 ms |
  | B+-Tree, đệm rỗng | 5 khối rời | 20,5 ms |
  | B+-Tree, 3 mức trong bộ nhớ | 2 khối rời | 8,2 ms |
  | băm, không tràn | 1 khối | 4,1 ms |

  Ghi vạch đứt là "1 giây = 100 × 10 ms".
- **Lượt bấm cuối, kết luận:** "Trả lời lec12-s01-05: B+-Tree giữ 3 mức trên trong bộ nhớ, hoặc băm không tràn; cả hai đọc ≤ 2 khối rời."
- **Đổi tiêu đề lec12-s06-03** thành câu hỏi riêng của trang, ví dụ "Truy vấn khoảng: bao nhiêu bản ghi thì quét nhanh hơn?"

### 3.4. Hai bảng trùng nhau, chưa trang nào cho thấy thuật toán chạy thế nào (lec12-s06-01, lec12-s06-02)

Khoảng một nửa nội dung hai bảng lặp lại nhau: tìm nhị phân, tìm điểm B+-Tree, ⌈n_r/w⌉ và trộn danh sách. Đề xuất:

- **Gộp thành một bảng** với các cột: Cấu trúc | Truy vấn | Thao tác chính (một câu) | Khối đọc hoặc phép toán, có đơn vị | Giả thiết.
- **Dùng trang còn trống cho các hình gợi nhớ.** Không cần vẽ mới, có thể thu nhỏ hình đã có ở các mạch trước, hiện mỗi hình một lượt bấm:

| Thuật toán | Hình tái sử dụng | Sinh viên nhìn thấy gì |
|---|---|---|
| Tìm nhị phân | Dãy 400 → 200 → … → 1 có đánh số lần đọc (lec12-s02-06) | Lý do của cơ số 2 và số "+1" |
| Tìm điểm, chiều cao | Cây giảng viên và đường tìm Katz 1 → 4 (lec12-s03-14) | Mỗi mức một khối, cộng khối bản ghi |
| Tìm khoảng | Ba lá "lá đầu, lá giữa, lá cuối" (lec12-s03-06) | Ba hạng của cận số nút, nối với mục 3.1 |
| Chèn | Ba khung chèn Lamport (lec12-s03-12) | Tách lá, tách nút trong, giữ định nghĩa |
| Băm mở rộng | 4 mũi tên vào thùng Mozart khi g = 3, g_j = 1 (lec12-s04-07) | 2^(3−1) = 4 |
| Bitmap | Dòng bù, dòng E, dòng "bù AND E" với ô "đã xóa" (lec12-s05-04) | Trả lời luôn câu 3 ở lec12-s06-06 |
| Trộn danh sách | Ba khung hai con trỏ i, j (lec12-s05-07) | Vì sao cần "tăng nghiêm ngặt" |

Mỗi hình kèm **một câu nói vì sao thao tác đúng**. Ví dụ với tìm nhị phân: "tệp đã xếp, nên nửa bị loại không thể chứa v". Với trộn danh sách: "số nhỏ hơn không thể xuất hiện về sau trong danh sách kia".

### 3.5. Sơ đồ chọn cấu trúc (lec12-s06-03)

- **Tách sang trang riêng và phóng to.** Chữ nhãn hiện khoảng 14 px trên khung 1600 px, khó đọc từ cuối phòng.
- **Thay "m nhỏ" bằng con số cụ thể:** "không phân cụm: m ≤ 6; phân cụm: ≤ 236 khối (400 khối, h_i = 4)".
- **Thêm tìm nhị phân** vào nhánh "một khóa", ghi "tệp xếp, không tràn; đọc 9 khối rời: chậm".
- **Thêm một ô chung trước dải "so với quét":** "đếm số khối đọc và số lần định vị".

### 3.6. Phép chọn có phủ định (lec12-s06-04, lec12-s06-05)

- **Trên lec12-s06-04:** vẽ dãy 6 ô Albany, Boston, Brooklyn, Brooklyn, Chicago, Denver. Sinh viên tô phần thỏa điều kiện bên trong dấu phủ định, rồi đảo phần tô. Câu (a) còn lại 1 đoạn, câu (b) còn lại 2 đoạn.
- **Trên lec12-s06-05:** nối cột "Chọn" với các con số ở mục 3.2. Câu (a), chỉ mục không phân cụm: chọn chỉ mục nếu m ≤ 6. Câu (a), chỉ mục phân cụm: chọn chỉ mục nếu phần cần lấy ≤ 236 khối.
- **Sửa câu cuối trang:** "(b): ước lượng số khối của các thành phố khác Brooklyn. Nếu gần hết tệp thì quét; nếu ít khối thì tính chi phí tìm hai khoảng rồi so với 44 ms."

### 3.7. Câu hỏi tự kiểm tra (lec12-s06-06)

- **Thêm gợi ý và đáp án theo lượt bấm:**
  - Câu 1: chuỗi 400 → … → 1, đủ 9 lần đọc.
  - Câu 2: ⌈log₃ 20⌉ = 3.
  - Câu 3: dòng E tại vị trí đã xóa.
- **Thêm câu 4, kiểm tra đúng ý của mạch:** "Cùng 7 bản ghi khớp: (i) 7 khối rời, đệm rỗng; (ii) 7 khối rời, 3 mức trên trong bộ nhớ; (iii) chỉ mục phân cụm. Chọn gì trong từng trường hợp?" Đáp án lần lượt:
  - (i) 45,1 ms: chọn quét.
  - (ii) (1 + 7)·4,1 = 32,8 ms: chọn cây.
  - (iii) 4·4,1 + 4 + 0,1 = 20,5 ms: chọn cây.

### 3.8. Hai trang cuối (lec12-s06-07, lec12-s06-08)

Hai trang này ổn. Có thể thêm cột "làm được gì sau khi giải" cho từng nhóm bài tập, và đổi dòng "Bài 13: …" thành một câu hỏi nối tiếp về chi phí I/O.

---

## 4. Trình tự đề xuất (ít xáo trộn nhất)

| Bước | Trang | Nội dung |
|---|---|---|
| 1 | lec12-s06-00 | Câu hỏi: đã có chỉ mục, vì sao đôi khi vẫn quét? |
| 2 | lec12-s06-03b (đưa lên trước) | Trả lời bài toán 100 truy vấn/giây từ mở đầu bài, bằng 5 thanh có nhãn. |
| 3 | lec12-s06-03 | Ngưỡng truy vấn khoảng, dùng thanh ngân sách; so phân cụm với không phân cụm. |
| 4 | Trang mới | Sơ đồ chọn cấu trúc, phóng to, có con số cụ thể. |
| 5 | lec12-s06-01 và lec12-s06-02 (gộp) | Bảng tổng kết kèm hình gợi nhớ. |
| 6 | lec12-s06-04 → lec12-s06-08 | Như hiện tại, cộng các bổ sung ở mục 3.6–3.8. |

Đi theo thứ tự này, sinh viên gặp một câu hỏi trước, có câu trả lời bằng số, rồi mới đến phần khái quát và bảng để tra.

---

## 5. Chấm điểm

- **Ý đồ của mạch:** ý đồ rõ, nhưng hai chỗ ở mục 1.1 chưa rút ra được từ trang, và hai trang đặt cùng tiêu đề "Vấn đề trung tâm" cho hai nội dung khác nhau. Vì vậy chưa đạt mức 9.
- **Hiểu trực quan thuật toán:** chưa thay đổi về bản chất. 6 trên 11 phương pháp vẫn chưa kể lại được.
- **Trực quan hóa:** tăng nhờ biểu đồ 5 cấu trúc.
- **Liên kết ví dụ–toán:** có tiến bộ ở lec12-s06-03b, nhưng ngưỡng m ≤ 6 mâu thuẫn với cận tìm khoảng ở lec12-s06-01, và năm dòng công thức không có nhãn. Ý 3 của mục Kể lại chưa làm đủ được.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

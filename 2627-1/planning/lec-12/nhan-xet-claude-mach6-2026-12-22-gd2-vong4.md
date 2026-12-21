# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `0df0fbf`; 10 trang (lec12-s06-00, lec12-s06-03b, lec12-s06-03, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-21-gd2-vong3.md`.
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

Báo cáo dựa trên 10 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

Thứ tự trang hiện tại: s06-00 → s06-03b → **s06-03** → s06-01 → s06-02 → s06-04 → … → s06-08. So với lần trước, trang ngưỡng m (s06-03) đã được đưa lên ngay sau trang vấn đề trung tâm (s06-03b). `mach.md` không có dấu ⟨bấm k⟩, nên mỗi trang hiện toàn bộ nội dung cùng lúc.

---

## 1. Kể lại như sinh viên

*Ở mục này em chỉ dùng chữ và hình trên 10 trang của mạch 6.*

### 1.1. Ý đồ của phần này

Bảng đăng ký học `takes` có 400 khối và phải phục vụ 100 truy vấn theo khóa mỗi giây. Như vậy mỗi truy vấn chỉ có 10 ms. Một khối đọc rời tốn 4,1 ms, nên mỗi truy vấn đọc được nhiều nhất 2 khối rời. Trong năm cách được so ở lec12-s06-03b, chỉ hai cách đạt: B+-Tree giữ ba mức trên trong bộ nhớ (820 ms cho 100 truy vấn) và băm không tràn (410 ms).

Trang s06-03 chuyển sang truy vấn khoảng. Quét cả bảng tốn 44 ms, bằng khoảng 10 lần đọc rời. Đi xuống cây mất 4 lần đọc, nên chỉ còn chỗ cho 6 bản ghi khớp: từ m = 7 thì quét thắng. Sơ đồ bên dưới gom cả bài thành quy tắc "loại truy vấn → cấu trúc → điều kiện". Hai bảng s06-01, s06-02 tóm tắt công thức và giả thiết. Bài tập phép chọn có phủ định áp dụng quy tắc đó (s06-04, s06-05). Mạch kết bằng câu hỏi, bài tập về nhà và tài liệu tham khảo.

**Không rút ra được từ trang chiếu:**
- **Hai ngưỡng.** Sơ đồ ở lec12-s06-03 có cả "≤ 2 khối rời" (nhánh một khóa) lẫn "so với quét ≤ 10 khối rời" (dải đáy), nhưng không nói 2 đến từ mục tiêu 10 ms còn 10 đến từ mức hòa vốn 44 ms với quét. Em không biết truy vấn khoảng có phải đạt 10 ms hay không. B+-Tree đệm rỗng đọc 5 khối: thắng quét nhưng trượt mục tiêu. Trang không nói thẳng điều này (lec12-s06-03).
- **Từ 10 ms ra k ≤ 2.** Dòng 1 000/100 = 10 ms đã có, nhưng đứng sau dòng k ≤ 2 và không nối với nó. Em phải tự chia 1 000/410 ≈ 2,4 rồi làm tròn xuống. Trang không có phép so 8,2 ≤ 10 < 12,3 như ở lec12-s01-05 (lec12-s06-03b).

### 1.2. Các phương pháp và thuật toán

| Phương pháp | Ý tưởng và các bước em kể lại được | Vì sao giải được vấn đề, khác cách trước ở đâu | Không rút ra được từ trang chiếu |
|---|---|---|---|
| **Quét** (s06-03b, s06-02) | Định vị một lần rồi đọc liền 400 khối. | Dùng được với mọi điều kiện nên là mốc so sánh: 44 ms mỗi truy vấn, thanh gần như toàn màu cam (truyền). | (đủ) |
| **Tìm nhị phân** (s06-03b, s06-01, s06-02) | Tệp xếp theo khóa, đọc tối đa 9 khối, mỗi khối một lần định vị. | Đọc ít khối hơn quét, nhưng thanh gần như toàn màu xanh (định vị): 3 690 ms > 1 giây. | Đọc khối nào, bỏ nửa nào, vì sao đúng 9. Câu 1 ở s06-06 hỏi đúng điều này nhưng không có đáp án (s06-01, s06-06). |
| **B+-Tree tìm điểm** (s06-03b, s06-01) | Theo hình bên phải: gốc → nút trong → nút trong → lá → khối bản ghi, tức 4 mức và 5 khối rời. | Ít khối hơn tìm nhị phân (5 so với 9), nhưng 2 050 ms vẫn vượt 1 giây. | Ở mỗi nút chọn nhánh thế nào (s06-01). |
| **B+-Tree giữ 3 mức trong bộ nhớ** (s06-03b, s06-03) | Khung "bộ nhớ" bao gốc và hai nút trong, chỉ còn đọc lá và khối bản ghi: k = 2. Nhánh "một khóa" ở sơ đồ s06-03 nay ghi "cây: đệm 3 mức". | Bớt 3 lần định vị nên lọt dưới vạch 1 giây. | Giữ ba mức đó tốn bao nhiêu khối bộ nhớ, tức cái giá của giả thiết (s06-03b). |
| **Băm (không tràn)** (s06-03b, s06-01, s06-02) | Bảng địa chỉ trong bộ nhớ, đọc đúng một thùng: k = 1, 410 ms. | Thanh ngắn nhất. | Tra bảng bằng gì, g và g_j là gì, tràn làm hỏng ra sao. Hình phải chỉ vẽ đường đi của cây, không có đường tra của băm (s06-03b, s06-01). |
| **B+-Tree tìm khoảng, ngưỡng m** (s06-03) | Đi 4 lần đọc từ gốc tới lá, rồi đọc m khối bản ghi rời. Tổng ≤ 10 lần đọc thì không thua quét, nên m ≤ 6. Nếu phải đọc thêm lá kế thì mất một ô, còn m ≤ 5. | Tìm điểm chỉ đọc 1 khối bản ghi; tìm khoảng đọc một khối rời cho mỗi bản ghi khớp, nên chỉ mục thua khi m lớn. | Trường hợp phân cụm lấy bản ghi ra sao và đến ngưỡng nào thì thua quét: nhánh chỉ ghi chữ "hay phân cụm", không có số. Kết luận "từ m = 7" không nhắc trường hợp lá kế (khi đó từ m = 6 đã thua) (s06-03). |
| **B+-Tree chèn** (s06-01) | Chỉ có: "n ≥ 3 thì giữ định nghĩa". | — | Định nghĩa gồm điều kiện nào; các bước tìm lá, tách, đưa lên cha (s06-01). |
| **Bitmap** (s06-01, s06-02, s06-03, s06-06) | Thuộc tính ít giá trị; làm phép toán trên bit. | Dải đáy s06-03 cho biết kết quả phải ≤ 10 khối rời mới thắng quét. | Bit j nghĩa là gì; kết hợp hai điều kiện thế nào; E là gì. Chi phí ⌈n_r/w⌉ không tính việc đọc khối kết quả (s06-01, s06-02, s06-06). |
| **Trộn danh sách / chỉ mục đảo** (s06-01, s06-02, s06-03) | Hai danh sách tăng nghiêm ngặt; số lần so không quá tổng độ dài. | — | Trộn để tìm giao hay hợp; hai con trỏ đi thế nào; vì sao cần "tăng nghiêm ngặt" (s06-01). |
| **Cây chọn cấu trúc** (s06-03) | Một khóa → B+-Tree đệm 3 mức hoặc băm không tràn; khoảng → B+-Tree khi m ≤ 6 hoặc phân cụm; nhiều điều kiện → bitmap; từ khóa → chỉ mục đảo; mọi nhánh đều phải so với quét. | Gom cả bài thành một quyết định. | Phân cụm có thua quét bao giờ không. Tìm nhị phân vắng mặt (s06-03). |
| **Phép chọn có phủ định** (s06-04, s06-05) | ¬(x < B) thành x ≥ B (một khoảng); ¬(x = B) thành x < B hoặc x > B (hai khoảng). Rồi so chi phí chỉ mục với quét bằng bất đẳng thức ở cột "Chọn". | Áp dụng đúng dòng cuối của s06-03, viết bằng chữ. | Vì sao (b) "thường quét"; "bỏ qua được nhiều khối Brooklyn" là bao nhiêu khối. Ở (a), "phân cụm" được coi là luôn chọn chỉ mục, nhưng câu cuối trang lại nói phân cụm chỉ có lợi khi bỏ qua được nhiều khối (s06-05). |

### 1.3. Các công thức chính

| Công thức | Kể lại bằng lời | Không rút ra được từ trang chiếu |
|---|---|---|
| 100(4 + 400·0,1) = 4 400 ms (s06-03b) | Số 4 (xanh) là một lần định vị; 400·0,1 (cam) là truyền 400 khối; nhân với 100 truy vấn. Màu khớp chú thích của biểu đồ. | (đủ) |
| 100k(4 + 0,1) = 410k ms (s06-03b) | Mỗi khối rời tốn một lần định vị và một lần truyền, tức 4,1 ms; nhân k khối và 100 truy vấn. Nhãn k = 9, 5, 2, 1 trên thanh cho em thay số. | (đủ) |
| 410k ≤ 1 000 ⟺ k ≤ 2; 1 000/100 = 10 ms (s06-03b) | Tổng thời gian đọc phải vừa trong 1 giây, tức mỗi truy vấn 10 ms. | Vì sao dừng ở 2 (k = 3 thì 12,3 ms > 10); dòng 10 ms đứng tách khỏi chuỗi suy luận (s06-03b). |
| 4 + 0,1 = 4,1; 4 + 400·0,1 = 44 (s06-03) | Giá một lần đọc rời; giá quét cả bảng. | (đủ, vì s06-03b đứng ngay trước) |
| (4 + m)·4,1 ≤ 44 ⟺ 4 + m ≤ 10 ⟺ m ≤ 6 (s06-03) | 4 = h_i lần đọc nút từ gốc tới lá, m lần đọc khối bản ghi, mỗi lần 4,1 ms. Tổng số lần đọc rời không quá 10 thì không thua quét. Thử m = 6 được 41 < 44, m = 7 được 45,1 > 44. Số 4 mức khớp với ngoặc "4 mức" ở hình s06-03b. | (đủ cho trường hợp không phân cụm) |
| (h_i + m)(t_S + t_T) ≤ t_S + b_r t_T (s06-05) | Dòng trên viết bằng chữ: vế trái là đi xuống cây rồi đọc rời m khối, vế phải là quét. | Bảng branch không có b_r, h_i, nên em không thay số được (s06-05). |
| (⌊log₂ b_r⌋ + 1)(t_S + t_T) (s06-01, s06-02) | Số khối tối đa nhân giá một lần đọc rời. | Vì sao cơ số 2, làm tròn xuống rồi cộng 1 (s06-01). |
| h_i ≤ ⌈log_⌈n/2⌉ N⌉ (s06-01) | Cận trên số mức. | n, N là gì; vì sao cơ số là nửa bậc; vì sao cần n ≥ 4 (s06-01). |
| (h_i + 1)(t_S + t_T) (s06-01, s06-02) | Mỗi mức một khối, thêm một khối bản ghi; khớp hình 5 ô ở s06-03b. | (đủ) |
| h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1 nút (s06-01) | h_i là đường từ gốc xuống lá. | Mẫu số đo gì; số "+1" là nút nào; vì sao công thức này khác "4 + m" ở s06-03, vì một bên đếm nút lá còn một bên đếm khối bản ghi (s06-01). |
| 2^(g−g_j) mục trỏ tới thùng j (s06-01) | Số mục cùng trỏ vào một thùng. | g, g_j là gì; vì sao là lũy thừa của 2 (s06-01). |
| ⌈n_r/w⌉ phép toán (s06-01, s06-02) | Số phép toán trên bit. | w là gì; vì sao chia; NOT tốn gấp đôi (s06-01). |
| t_S + b_r t_T; ≤ 2t_S + (b₁ + b₂)t_T (s06-02) | Một (hoặc hai) lần định vị cộng truyền liền các khối. | b₁, b₂ là gì (s06-02). |
| ≤ \|L₁\| + \|L₂\| lần so (s06-01) | Số lần so không quá tổng độ dài. | Vì sao có cận này (s06-01). |

**Tóm lại:** chuỗi "100 truy vấn/giây → 10 ms → k ≤ 2 → cấu trúc nào đạt → ngưỡng m cho truy vấn khoảng → áp dụng cho phép phủ định" nay em kể lại được liền một mạch. Đây là bước tiến rõ so với lần trước. Với chèn B+-Tree, băm mở rộng, bitmap, trộn danh sách và tìm nhị phân, em vẫn chỉ thuộc tên, giả thiết và công thức. Hai bảng s06-01, s06-02 không giúp em kể chúng chạy thế nào và vì sao đúng.

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Đã thực hiện

| Đề xuất trước | Trang | Đánh giá |
|---|---|---|
| Đưa s06-03 lên sát s06-03b để hai ngân sách đứng cạnh nhau | thứ tự | **Tốt.** Ba trang s06-03b → s06-03 nay là một mạch liền: biểu đồ có chú thích màu đứng trước, nên 4 (xanh), 0,1 (cam) và "4 mức" ở s06-03 được hiểu ngay. Hai bảng tổng kết lùi về sau, đúng vai trò tra cứu. |
| Thêm 1 000/100 = 10 ms | s06-03b | **Làm một nửa.** Dòng này có, nhưng đứng cuối khối công thức, sau k ≤ 2, nên đọc như một dòng rời. Chưa có "k = 3: 12,3 > 10" để giải thích vì sao dừng ở 2. |
| Nhánh "một khóa" ghi điều kiện của B+-Tree | s06-03 | **Đã làm.** Nhãn "cây: đệm 3 mức; băm: không tràn" nay khớp với kết luận s06-03b. Chữ vẫn nhỏ, khoảng 15 px. |
| Giải thích giả thiết "không đọc lá kế" | s06-03 | **Đã làm phần cốt lõi.** Có "(đọc lá kế: m ≤ 5)", nên sinh viên thấy giả thiết này đổi ngưỡng đi một đơn vị. Chưa có hình, và dòng Kết luận chưa tách hai trường hợp. |
| Sửa "m nhỏ" ở s06-05 cho khớp s06-03 | s06-05 | **Tốt.** Bất đẳng thức (h_i + m)(t_S + t_T) ≤ t_S + b_r t_T chính là dòng cuối s06-03 viết bằng chữ, nên mâu thuẫn trước đã hết. Riêng ô này xuống dòng giữa "≤ t_S +" và "b_r t_T", khó đọc. |

### 2.2. Chưa thực hiện

| Đề xuất trước | Trang |
|---|---|
| Gọi tên hai ngân sách (2 khối cho mục tiêu 10 ms, 10 khối để không thua quét); hình "thước 10 ô"; con số cho trường hợp phân cụm | s06-03 |
| Ghi thời gian mỗi truy vấn cạnh thanh; cái giá của giả thiết đệm; đường tra của băm; đổi nhãn thanh "B+-Tree, đệm" | s06-03b |
| Gộp hoặc phân vai hai bảng; cột "thao tác chính", "vì sao đúng"; hình gợi nhớ thu nhỏ | s06-01, s06-02 |
| Bổ sung giả thiết: "khớp một bản ghi", "v chưa có", NOT = bù rồi AND với E, bitmap "+ đọc khối kết quả" | s06-01, s06-02 |
| Tách sơ đồ chọn sang trang riêng, phóng to; nhánh tìm nhị phân | s06-03 |
| Câu mở đầu dạng câu hỏi | s06-00 |
| Dãy thành phố tô phần phủ định | s06-04 |
| Đáp án theo lượt bấm; câu hỏi số 4 | s06-06 |
| Câu nối sang Bài 13 | s06-08 |

---

## 3. Vấn đề cần sửa, theo thứ tự ưu tiên

### 3.1. Hai bảng tổng kết vẫn chỉ là danh sách công thức (lec12-s06-01, s06-02)

Đây vẫn là lý do chính khiến "Hiểu trực quan thuật toán" thấp. Hai bảng trùng nhau ở bốn hàng (tìm nhị phân, tìm điểm, ⌈n_r/w⌉, trộn), và không bảng nào nói thuật toán **làm gì**. Thay vì gộp, có thể **phân vai** cho hai trang theo đúng chủ đề mà s06-00 nêu ("chỉ mục chỉ thắng khi giả thiết đúng") và mục tiêu học tập thứ 5 ở lec12-s01-03 ("nêu giả thiết làm nó hỏng").

**s06-01, đổi thành "Giả thiết và điều gì xảy ra khi bỏ nó".** Mọi phản ví dụ dưới đây (trừ hàng trộn) đã có trong bài, nên trang này nhắc lại chứ không dạy mới.

| Kết quả | Giả thiết | Bỏ giả thiết thì | Đã gặp ở |
|---|---|---|---|
| Tìm nhị phân ≤ 9 khối | xếp theo khóa, không tràn | tìm Mozart loại nhầm nửa; 32222 trong khối tràn bị sót | lec12-s02-07 |
| Cận chiều cao | n ≥ 4 | n = 3, N = 4: h_i = 3 > ⌈log₂4⌉ = 2 | lec12-s03-05 |
| Tìm điểm h_i + 1 khối | đệm rỗng, khớp một bản ghi | đệm 3 mức: còn 2 khối | lec12-s06-03b |
| Chèn giữ định nghĩa | n ≥ 3, v chưa có | — | lec12-s03-13 |
| Băm 1 khối | không tràn | Comp. Sci. trùng băm: 2 khối, 8,2 ms | lec12-s04-08b |
| NOT trên bitmap | bù rồi AND với E | không AND E: đếm 9 thay vì 8, tính cả bản ghi đã xóa | lec12-s05-04 |
| Trộn ≤ \|L₁\| + \|L₂\| | tăng nghiêm ngặt | [2, 1] ∩ [1, 2] bằng hai con trỏ chỉ ra [2], sót 1 | phản ví dụ mới, một dòng |

**s06-02, đổi thành "Thao tác chính và chi phí trên takes".** Cột "Bảo đảm" hiện mơ hồ ("cân bằng", "đúng từng bit"); thay bằng cột "Thao tác chính", mỗi ô một câu, cộng cột ms cho takes:
- Quét: đọc liền mọi khối, 44 ms.
- Tìm nhị phân: đọc khối giữa, bỏ nửa không chứa v; 9 khối, 36,9 ms.
- B+-Tree: mỗi nút chọn con có K_{j−1} ≤ v < K_j; điểm 20,5 ms, đệm 3 mức 8,2 ms; khoảng (4 + m)·4,1 ms.
- Băm mở rộng: tra g bit đầu của h(v); 4,1 ms.
- Bitmap: AND/OR từng từ máy, rồi **đọc khối kết quả**; ≤ 10 khối kết quả mới thắng quét.
- Trộn: bằng nhau thì xuất và tiến cả hai, khác nhau thì tiến con trỏ ở số nhỏ hơn; 8,2 ms khi mỗi danh sách 1 khối.

Thêm hàng **"B+-Tree: lấy bản ghi"**: phân cụm t_S + b·t_T; không phân cụm ≤ m(t_S + t_T). Hàng này giải thích chữ "phân cụm" ở s06-03 và s06-05.

**Hình gợi nhớ (tùy chọn, mỗi lượt bấm một hình):** dùng lại các hình nhỏ đã có: chuỗi 400 → 200 → … → 1 (s02-06), đường tìm Katz (s03-14), 4 mũi tên vào thùng Mozart (s04-07), hàng "bù AND E" (s05-04), hai con trỏ i, j (s05-07). Mỗi hình đặt cạnh ô "Thao tác chính" tương ứng.

### 3.2. "Phân cụm" đang được coi là luôn thắng (lec12-s06-03, s06-05)

Đây là chỗ sai nội dung mới lộ ra sau khi sơ đồ và s06-05 được viết chính xác hơn. Nhánh "khoảng" ghi "m ≤ 6 hay phân cụm", và (a) ở s06-05 ghi "phân cụm, hay … : chỉ mục". Cả hai khiến sinh viên hiểu rằng có chỉ mục phân cụm thì luôn nên dùng. Thực ra với takes, chỉ mục phân cụm tốn 4 · 4,1 + 4 + 0,1·b ms (4 lần đọc nút, 1 lần định vị, truyền liền b khối). Mức này ≤ 44 ms chỉ khi b ≤ 236 khối, tức chỉ mục phải giúp bỏ qua ít nhất 164 trong 400 khối. Chính câu cuối s06-05 ("trừ khi bỏ qua được nhiều khối Brooklyn") đã nói đúng ý này, nhưng chỉ cho (b).

**Đề xuất:**
- **Nhánh "khoảng" ở s06-03:** "không phân cụm: m ≤ 6 (lá kế: m ≤ 5); phân cụm: ≤ 236 khối khớp".
- **Kết luận s06-03:** "Không phân cụm: từ m = 7 quét thắng (từ m = 6 nếu phải đọc lá kế). Phân cụm: chỉ mục thắng khi bỏ qua ≥ 164 khối."
- **s06-05, cột "Chọn":** tách thành hai dòng. Không phân cụm: dùng bất đẳng thức hiện có. Phân cụm: chỉ mục khi phần bỏ qua (các khối "< Brooklyn" ở (a), các khối "= Brooklyn" ở (b)) đủ lớn. Thêm một giả định số: "giả sử branch cũng 400 khối, h_i = 4". Khi đó (a) cần ≥ 164 khối đứng trước Brooklyn. Ở (b), đọc liền phần trước Brooklyn rồi đi xuống cây để nhảy qua Brooklyn: tổng 24,4 + 0,1·(400 − b_B) ≤ 44 ⟺ Brooklyn chiếm ≥ 204 khối. Con số này trả lời luôn câu "vì sao (b) thường quét".
- **Sửa chỗ xuống dòng** trong ô (a) của s06-05: đặt bất đẳng thức trên một dòng riêng.

### 3.3. Gọi tên hai ngân sách và vẽ "thước ô đọc" (lec12-s06-03)

Hai con số đã có mặt trên trang: "≤ 2 khối rời" và "≤ 10 khối rời". Chỉ còn thiếu tên gọi và một hình để so.

**Hình đề xuất, thay bốn dòng công thức đầu (giữ dòng cuối làm kết luận đại số):**
- **Thước trên:** thanh quét 44 ms (4 xanh + 40 cam). Dưới đó, cùng tỉ lệ, là 10 ô bằng nhau, mỗi ô 4,1 ms, ghi "1 lần đọc rời". Ô thứ 11 nét đứt, gạch chéo, ghi "45,1 > 44".
- **Vạch đỏ sau ô thứ 2**, ghi "mục tiêu 10 ms/truy vấn". Vạch đen sau ô thứ 10, ghi "hòa vốn với quét".
- **Các hàng điền ô**, mỗi lượt bấm một hàng:
  - (1) Tìm điểm, đệm rỗng: 5 ô. Qua vạch đen, trượt vạch đỏ.
  - (2) Tìm điểm, đệm 3 mức: 2 ô. Qua cả hai vạch.
  - (3) Khoảng, cùng lá: 4 ô xám (gốc, nút trong, nút trong, lá) rồi 6 ô trắng (bản ghi 1…6), ghi "m ≤ 6".
  - (4) Khoảng, phải đọc lá kế: chèn ô "lá kế" nét đứt sau ô lá, còn 5 ô, ghi "m ≤ 5".
- **Đổi hai nhãn ở sơ đồ:** "≤ 2 khối rời" thành "mục tiêu 10 ms: ≤ 2 khối rời"; dải đáy thành "hòa vốn với quét (44 ms): ≤ 10 khối rời".

Nếu trang quá chật, tách sơ đồ chọn cấu trúc sang một trang riêng ngay sau s06-03, phóng to chữ nhãn lên khoảng 22 px và thêm nhánh xám "tệp xếp, không chỉ mục: tìm nhị phân, 9 khối, 36,9 ms, trượt cả hai vạch".

### 3.4. Hoàn thiện s06-03b (lec12-s06-03b)

- **Đảo thứ tự khối công thức** theo đúng chiều suy luận: 1 000/100 = 10 ms → 2·4,1 = 8,2 ≤ 10 < 12,3 = 3·4,1 → k ≤ 2. Sau đó mới đến hai dòng 4 400 ms và 410k ms. Dòng giữa lặp lại lec12-s01-05, nên sinh viên nhận ra câu hỏi đầu bài đang được trả lời.
- **Ghi thời gian mỗi truy vấn sau mỗi thanh:** 44; 36,9; 20,5; 8,2; 4,1 ms. Đây đúng là các số đã gặp ở mạch 2–4, và nối thẳng với chữ "≤ 10 ms" của dòng kết luận.
- **Ghi cái giá của giả thiết** cạnh khung "bộ nhớ". Cây takes có n = 20, N = 10 000, nên số lá nằm trong khoảng 527–1 000 và ba mức trên gồm khoảng 30–110 khối. Ghi "giữ sẵn ≈ 30–110 khối trong bộ nhớ".
- **Thêm đường tra của băm** cạnh đường tra của cây: ô "bảng địa chỉ (g bit đầu)" nằm trong khung bộ nhớ, mũi tên tới ô "thùng = 1 khối", ngoặc "1 khối".
- **Thống nhất nhãn thanh:** "B+-Tree, 3 mức trong bộ nhớ"; "băm, bảng trong bộ nhớ, không tràn".

### 3.5. Bài tập phủ định cần hình (lec12-s06-04)

Đặt một dãy ô đã xếp theo thành phố: Albany, Boston, Brooklyn, Brooklyn, Brooklyn, Chicago, Denver.
- Lượt 1: tô phần "< Brooklyn".
- Lượt 2: đảo phần tô. Câu (a) còn một đoạn liền bên phải, nên chỉ cần một lần đi xuống cây.
- Lượt 3: tô phần "≠ Brooklyn". Câu (b) còn hai đoạn ở hai đầu, ở giữa là khúc Brooklyn có thể bỏ qua.

Hình này giúp sinh viên thấy ngay vì sao (a) là một khoảng, (b) là hai khoảng, và "bỏ qua khối Brooklyn" nghĩa là gì.

### 3.6. Câu hỏi tự kiểm tra (lec12-s06-06)

- **Đáp án theo lượt bấm:**
  - Câu 1: 400 → 200 → … → 1 gồm 9 lần đọc (s02-06).
  - Câu 2: ⌈log₃ 20⌉ = 3 (s03-04).
  - Câu 3: ở vị trí đã xóa, bit bù bằng 1 nhưng E = 0 (s05-04).
- **Thêm câu 4** kiểm tra đúng ý của mạch: "7 bản ghi khớp. Quét hay chỉ mục khi (i) không phân cụm, đệm rỗng; (ii) không phân cụm, 3 mức trên trong bộ nhớ?" Đáp án: (i) 11 ô = 45,1 ms > 44, chọn quét; (ii) 1 + 7 = 8 ô = 32,8 ms, chọn chỉ mục. Câu này buộc sinh viên dùng lại thước ô đọc.

### 3.7. Trang mở đầu và trang cuối (lec12-s06-00, s06-08)

- **s06-00:** đổi câu khẳng định thành câu hỏi: "Đã có chỉ mục, khi nào vẫn nên quét 400 khối?". Đổi dòng từ khóa thành chuỗi có mũi tên: "loại truy vấn → số bản ghi khớp → số khối đọc rời → so với 2 ô và 10 ô".
- **s06-08:** đổi dòng "Bài 13: …" thành câu nối: "Bài 13: khi dữ liệu không vừa bộ nhớ, sắp xếp và kết nối cũng được tính bằng số lần định vị và số khối truyền."

---

## 4. Trình tự đề xuất

| Bước | Trang | Nội dung |
|---|---|---|
| 1 | s06-00 | Câu hỏi mở đầu |
| 2 | s06-03b | 10 ms → k ≤ 2; 5 thanh có ms/truy vấn; giá bộ nhớ; đường tra băm |
| 3 | s06-03 | Thước 10 ô, hai vạch; khoảng cùng lá / lá kế / phân cụm có số |
| 4 | (tùy chọn) trang mới | Sơ đồ chọn cấu trúc phóng to, có nhánh tìm nhị phân |
| 5 | s06-01 | Giả thiết và điều gì xảy ra khi bỏ |
| 6 | s06-02 | Thao tác chính và chi phí trên takes |
| 7 | s06-04 → s06-08 | Hình dãy thành phố; cột "Chọn" có số; đáp án và câu 4; câu nối Bài 13 |

---

## 5. Chấm điểm

- **Ý đồ của mạch:** mạch dẫn từ vấn đề trung tâm sang ngưỡng m nay liền và rõ. Mục 1.1 còn hai chỗ không rút ra được (hai ngân sách chưa được gọi tên; 10 ms chưa nối với k ≤ 2), nên chưa đạt 9.
- **Hiểu trực quan thuật toán:** có tiến bộ ở tìm khoảng (giả thiết lá kế, m ≤ 5) và ở nhánh một khóa. Chèn, băm mở rộng, bitmap, trộn và tìm nhị phân vẫn chỉ có tên và công thức.
- **Mạch dẫn dắt:** thứ tự s06-03b → s06-03 → bảng đã đúng. Câu mở đầu và câu nối cuối vẫn chưa có.
- **Trực quan hóa:** biểu đồ s06-03b vẫn tốt. Không có hình mới; sơ đồ chọn vẫn nhỏ; s06-04 không có hình.
- **Liên kết ví dụ–toán:** dòng cuối s06-03 và bất đẳng thức s06-05 nay khớp nhau. Phần lớn công thức ở s06-01, s06-02 vẫn không kể lại được, và phân cụm không có số, nên chưa đạt 9.
- **Cân bằng trực giác–chứng minh:** đã nói giả thiết lá kế đổi ngưỡng thế nào. Hai bảng có giả thiết nhưng không nói bỏ giả thiết thì hỏng ra sao.
- **Từ lý thuyết đến thuật toán:** quy tắc chọn nay có điều kiện cho cả cây lẫn băm, và s06-05 dùng bất đẳng thức chung. Nhưng "phân cụm" bị coi là luôn thắng, sai so với mô hình chi phí của chính bài.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 7 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 6 "Tổng kết" (Bài 12)

*Đọc từ 7 ảnh trong `trang/`, đối chiếu chữ và công thức với `mach.md`, đối chiếu các đề xuất với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học những gì.*

---

## Kể lại như sinh viên

*Phần này chỉ dựa vào mặt trang của lec12-s06-00 … lec12-s06-06.*

### 1. Ý đồ của phần này

Bảng đăng ký học `takes` có 400 khối. Quét cả bảng mất 44 ms, nhưng hệ thống phải chạy 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ được dùng 10 ms. Con số 10 ms chỉ đọc được từ nhãn vạch đứt "10 ms: 100 lượt/giây" ở lec12-s06-01. Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn (lec12-s06-00). Thứ tự đi như sau: biểu đồ so số ms của từng cấu trúc theo loại truy vấn (s06-01), bảng chi phí kèm giả thiết (s06-02), câu hỏi tự kiểm tra, bài 12.8, bài về nhà và tài liệu.

- Câu hỏi trung tâm cụ thể ("một khóa, một khoảng hay nhiều điều kiện", s01-05) không được nhắc lại. Ba truy vấn đã theo suốt bài cũng không được trả lời từng cái một: `ID = 76766`, tên từ El Said tới Kim, Finance ∧ 80 000. → *không rút ra được từ trang chiếu (lec12-s06-01).*
- s06-00 hứa nói về "giả thiết". Nhưng giả thiết sai thì chuyện gì xảy ra, thể hiện bằng số, thì trang chỉ cho đúng một trường hợp: m lớn, ≥ 8 646,9 ms. Các trường hợp còn lại (băm lệch, danh sách có trùng, bộ đệm rỗng) → *không rút ra được từ trang chiếu (lec12-s06-01, s06-02).*

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (từ mặt trang) | Vì sao giải được, khác cách trước ở đâu |
|---|---|---|---|
| Quét | Đọc liền cả bảng. | Định vị 1 lần (4 ms) rồi truyền 400 khối (40 ms). Kể được từ cột 4 + 40 và nhãn "quét: 1 định vị + 400 khối" (s06-01). | Giá cố định, là mốc để so. |
| Tìm nhị phân | Tệp xếp theo khóa, mỗi lần đọc bỏ đi nửa đoạn. | Từ cột 36 + 0,9 suy ra được 9 lần đọc rời. Cách "đọc khối giữa, bỏ nửa" thì *không rút ra được từ trang chiếu (s06-01)*. | Đọc ít khối hơn quét, nhưng mỗi khối tốn một lần định vị nên vẫn mất 36,9 ms. |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá. | Đọc 5 khối ($h_i+1=4+1$). Cách "mỗi mức chọn con theo khoảng khóa" và nghĩa của $h_i$ thì *không rút ra được (s06-01, s06-02)*. | Ít lần định vị hơn tìm nhị phân, nhưng 20,5 ms vẫn vượt 10 ms. |
| B+-Tree, có đệm | Giữ sẵn 3 mức trên trong bộ nhớ. | "đệm ba mức", cột 8 + 0,2, ô "có đệm: 2 khối": kể được. Vì sao 3 mức vừa bộ đệm thì *không rút ra được (s06-02)*. | Cấu trúc đầu tiên xuống dưới 10 ms mà vẫn làm được truy vấn khoảng. |
| Băm | Tính thẳng ra thùng. | Đọc 1 khối, 4,1 ms. **Mới:** gạch đầu dòng "băm khi chỉ tra điểm" cùng nhãn "chỉ điểm; khoảng 52 ms" cho thấy vì sao không dùng băm cho khoảng. Vì sao lại là 52 ms, và $c$ là gì, thì *không rút ra được (s06-01, s06-02)*. | Nhanh nhất nhưng chỉ dùng được cho tra điểm. Bây giờ kể được ý này. |
| B+-Tree cho khoảng | Đi xuống lá đầu rồi đọc dọc các lá. | Khi không phân cụm: 4 nút cộng $m$ lần đọc rời, mỗi lần 4,1 ms, đem so với vạch 44 ms; $m\le6$ thì chỉ mục rẻ hơn. Kể được. **Mới:** "một lá" giải thích vì sao chỉ có 4 nút. Khi phân cụm thì vì sao luôn thắng (bản ghi nằm liền nhau) *không rút ra được (s06-02)*, vì bảng không ghi chi phí lấy bản ghi. | Thắng quét khi ít bản ghi khớp hoặc khi phân cụm. |
| TRỘN | Giao hai danh sách định danh đã xếp. | Cách chạy hai con trỏ *không rút ra được (s06-01, s06-02)*. Số 10 000 phép so lấy từ đâu cũng không rút ra được. | Giả thiết "xếp theo định danh" có ghi. Vì sao cần xếp thì không. |
| Bitmap | Mỗi giá trị một hàng bit, AND từng từ máy. | Số 32 là gì, và vì sao một cột ghi "trong bộ nhớ" lại kèm "2 khối": *không rút ra được (s06-01, s06-02)*. | 313 phép AND ít hơn 10 000 phép so, nhưng không quy được ra ms. |
| Chỉ mục đảo | Mỗi từ khóa một danh sách tăng. | Chỉ có công thức. $q$ và $b_i$ chưa định nghĩa. Chỉ mục đảo khác bitmap ở đâu: *không rút ra được (s06-02)*. Cấu trúc này cũng không có trong ba gạch đầu dòng ở s06-01. | — |

### 3. Từng công thức

- $t_S+400\,t_T=44$ ms (s06-02): một lần định vị và 400 lần truyền. Hai giá trị $t_S=4$, $t_T=0{,}1$ chỉ suy ngược được từ cột 4 + 40 ở s06-01.
- $(4+m)\cdot4{,}1$ (s06-01): 4 nút chỉ mục cộng $m$ lần đọc rời, mỗi lần 4,1 ms, đem so với 44 ms. Kể được đầy đủ. Có điều đường này ngầm giả định **bộ đệm rỗng**, mà trang không nói (xem phần vấn đề ở s06-01).
- $h_i+1=4+1$: 5 khối (s06-02): là "số mức cộng 1 khối bản ghi". *Trang không định nghĩa $h_i$.*
- $1+c=1+0$: 1 khối (s06-02): *không rút ra được nghĩa của $c$* (số thùng tràn).
- $\le4+\lfloor8/10\rfloor+1=5$ nút, $m=8$ (s06-02): *không rút ra được* số 10, vốn là $\lceil(n-1)/2\rceil$ với $n=20$. Ô này lại nằm chung với dòng "không phân cụm: $m\le6$", nên ví dụ $m=8$ trái với giả thiết đứng ngay cạnh.
- "$\min$ tới $|L_1|+|L_2|-1$" (s06-02): *không rút ra được* "min" là min của cái gì. Trang cũng không ghi đơn vị (phép so).
- $\lceil10\,000/32\rceil=313$ AND (s06-02): *không rút ra được* rằng 32 là độ dài từ máy $w$.
- $q\,t_S+\sum_ib_i\,t_T$ (s06-02): đọc được hình dạng "định vị $q$ lần, truyền tổng số khối". Bản này đã bỏ "lần tra", nên công thức không còn trộn đơn vị nữa. Nhưng *$q$ và $b_i$ không được định nghĩa trên trang.*
- "109 = 3 + 106 nút; lá ≤ 19 khóa; ≥ 8 646,9 ms" (s06-01): đoán được 106 = ⌈2 000/19⌉. Nhưng *không rút ra được* hai điều: số 19 đến từ đâu ($n-1$ với $n=20$), và vì sao ra 8 646,9 ($=(109+2\,000)\cdot4{,}1$).
- $2h_i+1$ nút, $h_i=4$: 9 nút (s06-03): kể được, như một kết quả được nhắc lại.

**Kết luận phần kể lại.** So với bản trước, sinh viên kể được thêm hai điều: vì sao không chọn băm cho khoảng, và vì sao đồ thị bên phải tính 4 nút. Ý đồ kể được khoảng hai phần ba, vì vẫn thiếu câu hỏi trung tâm và chưa trả lời từng truy vấn mẫu. Cách từng thuật toán chạy vẫn gần như không kể lại được từ mạch này. Phần lớn ký hiệu trong bảng s06-02 vẫn chưa có chú giải.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. Trang "Trả lời câu hỏi trung tâm" (s06-01a) | **Chưa làm** | Đây vẫn là lỗ hổng lớn nhất của tiêu chí "Ý đồ". |
| 2. Lượt bấm cho s06-01, sửa cột "nhiều điều kiện", thêm băm vào kết luận | **Làm một phần** | *Tốt:* kết luận đã có "băm khi chỉ tra điểm" và "B+-Tree **có đệm**"; cột phải có thêm "trong bộ nhớ" và "chưa kể đọc bản ghi". *Chưa làm:* trang vẫn không có lượt bấm nào. Cột nhiều điều kiện vẫn nằm dưới vạch 10 ms với đơn vị khác. "2 khối" vẫn chưa giải thích, mà nay lại đứng cạnh nhãn "trong bộ nhớ", càng khó hiểu hơn. Chú thích "grade phổ biến" giữ nguyên, chưa có dòng giải thích. Kết luận vẫn đứng trước hình. |
| 3. Làm lại bảng s06-02 (cùng đơn vị, thêm cột "hỏng thì", chú giải, ba lượt bấm) | **Làm một phần** | *Tốt:* dòng B+-Tree điểm không còn để "—"; dòng khoảng được tách thành "phân cụm" và "không phân cụm: $m\le6$, một lá", gỡ được mâu thuẫn 4 nút / 5 nút; công thức chỉ mục đảo bỏ "q lần tra". *Chưa làm:* cột chi phí vẫn trộn khối, nút, phép so, AND, ms. Vẫn chưa có cột "hỏng thì", chưa có chú giải $h_i, c, 10, 32, q, b_i$, chưa có lượt bấm. *Mới phát sinh:* ô "có đệm: 2 khối" đặt ở cột Giả thiết nhưng thực ra là một kết quả. Giả thiết băm mất cụm "trong bộ nhớ". Ô chi phí $m=8$ đứng chung với dòng "$m\le6$". |
| 4. Cây quyết định và mã giả CHỌN-CẤU-TRÚC, chạy tay | **Chưa làm** | Mạch vẫn không có bước "mã giả + chạy tay". |
| 5. Trang "Bất biến và giá phải trả" (chèn, bộ nhớ) | **Chưa làm** | Bài 12.8 vẫn chỉ dựa vào đúng một dòng nhắc $2h_i+1$. |
| 6. Câu hỏi tự kiểm tra (s06-04): câu đầy đủ, lời giải theo lượt bấm, thay câu 3 | **Làm rất ít** | Dòng "trả lời và nêu kết quả đã dùng" là thêm tốt. Ngoài ra các câu vẫn cô đọng, không có lời giải, và câu 3 vẫn đọc thẳng được từ dòng TRỘN ở s06-02. *Đính chính nhận xét trước:* lược đồ `takes(ID, …, grade)` **đã có** ở s01-02, nên chỉ cần nhắc "xếp theo khóa chính, bắt đầu bằng ID" (s01-04b). |
| 7. Bài 12.8 (s06-03): gắn nhãn câu lơ lửng, thêm gợi ý bằng số | **Làm một phần** | Hai câu lơ lửng đã được gộp. Nhưng bây giờ nhãn "**Câu hỏi (Bài tập 12.8):**" lại đứng trước một câu khẳng định ("chỉ mục làm phép xử lý truy vấn nhanh hơn."), còn câu hỏi thật nằm ở dòng sau. Gợi ý bằng số chưa có. |
| 8. Bài về nhà, tài liệu | **Làm một phần** | Tên mục "Mở đầu: hai bài toán tra cứu" đã khớp tên mạch. Tài liệu chưa được nhóm theo mạch, và vẫn lệch với danh sách "Đọc trước" ở s01-04. |

**Nhận định chung.** Bản sửa đã vá các lỗi chữ và các mâu thuẫn nhỏ, và vá đúng chỗ. Nhưng chưa đề xuất nào về cấu trúc được thực hiện: trang trả lời câu hỏi trung tâm, lượt bấm, cột "hỏng thì", cây quyết định có mã giả, trang bất biến và giá chèn. Vì vậy điểm chỉ nhích lên một chút.

---

## Vấn đề còn lại theo trang

### lec12-s06-00
Trang tốt. Phụ đề "loại truy vấn · giả thiết · quét 44 ms" có thể thêm "· mục tiêu 10 ms" để hai mốc mà cả mạch dùng xuất hiện ngay từ đầu.

### lec12-s06-01
1. **Không có câu hỏi và không có ví dụ.** Tiêu đề ghi "Vấn đề trung tâm" nhưng trang mở ngay bằng "Kết luận:".
2. **Không có lượt bấm.** Trên cùng một trang có 3 gạch đầu dòng, 5 cột, một đồ thị, một chú thích tràn khung và một ô chữ. Đây vẫn là trang dày nhất mạch.
3. **Giả thiết bộ đệm không nhất quán.** Gạch "một khóa" dùng bộ đệm 3 mức (2 khối), nhưng đường $(4+m)\cdot4{,}1$ và ngưỡng $m\le6$ lại tính với **đệm rỗng** (4 nút). Nếu có đệm thì chỉ còn đọc lá và $m$ bản ghi: $(1+m)\cdot4{,}1\le44 \iff m\le9$. Sinh viên tinh ý sẽ hỏi: "Có đệm rồi sao vẫn đọc 4 nút?"
4. Tiêu đề ô phải là "Khớp nhiều, không phân cụm", trong khi trục $m$ chạy từ 0 và nửa trái ghi "chỉ mục rẻ hơn". Nội dung ô thực ra là "Khoảng, không phân cụm: $m$ bản ghi khớp".
5. **Chú thích "grade phổ biến"** còn thiếu dòng tính $(109+2\,000)\cdot4{,}1=8\,646{,}9$ và lời giải thích "19 = $n-1$ khi $n=20$". Cách đếm ở đây trải ra nhiều lá, khác với giả định "một lá" của đường bên cạnh, nhưng trang không nói vì sao.
6. **Ô "Nhiều điều kiện"** nằm dưới vạch 10 ms trên trục ms nhưng ghi phép so và phép AND. Cụm "trong bộ nhớ · 2 khối" thì tự mâu thuẫn bề ngoài. "10 000" lệch với cận $|L_1|+|L_2|-1=9\,999$ trong bảng. Thông điệp đáng vẽ lại nằm ngay trong dòng "chưa kể đọc bản ghi": phần chạy trong bộ nhớ gần như không tốn gì, chi phí thật là số khối kết quả phải đọc. Bài đã có sẵn số liệu ở s01-09: lọc sau tốn 8,2 ms (khối 1, 3), giao trước tốn 4,1 ms (khối 3).
7. Gạch kết luận thiếu chỉ mục đảo, dù bảng s06-02 có dòng này.

### lec12-s06-02
1. Cột "Chi phí (takes)" trộn đơn vị, và dòng "từ khóa" không thuộc `takes`.
2. Ký hiệu không có chú giải: $h_i$, $c$, 10, 32, $q$, $b_i$, "min".
3. **Cột Giả thiết bị dùng sai chỗ:**
   - "có đệm: 2 khối" là một kết quả. Giả thiết thật là "421 nút trong vừa bộ đệm" (s02-16).
   - Dòng băm thiếu "chỉ tra điểm" và "bảng địa chỉ trong bộ nhớ" (s03-10).
   - Dòng TRỘN thiếu "tăng nghiêm ngặt, không trùng". Đây chính là giả thiết mà bài ở s04-06 cố tình phá.
   - Dòng chỉ mục đảo thiếu "$m$ nhỏ: $64m<n_r$" (s05-04), là điều làm nó thắng bitmap.
4. **Dòng khoảng:**
   - Ô chi phí ($m=8$, 5 nút) trải qua cả hai dòng giả thiết, nên dòng "không phân cụm: $m\le6$" bị gắn với ví dụ $m=8$.
   - Chi phí khi không phân cụm không phải "5 nút" mà là $(4+m)$ lần đọc rời.
   - Chi phí lấy bản ghi khi phân cụm, $t_S+b\,t_T$ (s02-17), bị bỏ.
5. Trong ảnh, đường kẻ đậm dưới "không phân cụm" chỉ chạy qua cột Giả thiết, trông như nhóm bị cắt ngang. Đây là lỗi hiển thị.
6. Bảng chưa có cột "hỏng thì", chưa có chi phí chèn và bộ nhớ, và thiếu "ít nhất $k$ trong $q$" (TRỘN-LẦN-LƯỢT, s05-05).
7. Không có lượt bấm.

### lec12-s06-04
1. Câu 2 "Sinh viên 8 bản ghi" quá tắt. Ý thật là "lấy mọi bản ghi `takes` của một sinh viên, 8 bản ghi". Câu này nối rất khéo với $m=8$ ở s06-02 và ngưỡng $m\le6$: khi không phân cụm, $(4+8)\cdot4{,}1=49{,}2>44$ nên quét rẻ hơn. Nhưng mối nối đó đang bị giấu.
2. Không có lời giải theo lượt bấm, trong khi s02-12, s03-07, s04-03 đều có.
3. Câu 3 đọc thẳng được từ bảng (từ 3 tới 5), nên không kiểm tra được gì thêm.

### lec12-s06-03
1. Nhãn "Câu hỏi" đứng trước một câu khẳng định. Nên viết lại thành: "**Bài tập 12.8.** Chỉ mục làm truy vấn nhanh hơn. **Câu hỏi:** vì sao tạo chỉ mục trên mọi thuộc tính và mọi tổ hợp … thường là lựa chọn tồi?"
2. Chưa có gợi ý bằng số về quy mô chi phí khi chèn.

### lec12-s06-05, lec12-s06-06
- s06-05 ổn.
- s06-06 không đổi so với bản trước: danh sách mục khác danh sách "Đọc trước" ở s01-04, và chưa ghi mục nào ứng với mạch nào.

---

## Kiểm trình tự NT-DSFA-14

Mạch tổng kết không có thuật toán mới. "Thuật toán" của mạch là **quy tắc chọn cấu trúc theo truy vấn**, nên phải đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Bước | Hiện có, ở trang nào | Chỗ lệch |
|---|---|---|
| Bài toán | Chỉ có tiêu đề, ở s06-01 | Không nhắc lại câu hỏi s01-05. Trang vào thẳng "Kết luận". |
| Ví dụ | Không | Ba truy vấn đã theo suốt bài (s01-10) không được dùng lại. Ví dụ mới "grade phổ biến" xuất hiện mà không có lời dẫn. |
| Ứng dụng thực tế | Không | Không nối lại bảng ứng dụng s01-10. Không nói rằng việc chọn này chính là việc bộ tối ưu truy vấn của hệ CSDL làm: nó ước lượng $m$ từ thống kê cột. |
| Tính chất | Một phần: ngưỡng $m\le6$ trên đồ thị (s06-01) | Không có dòng suy ra ngưỡng. Ngưỡng này ngầm dùng đệm rỗng, trái với gạch "có đệm". |
| Ý tưởng | Có, ở s06-00 | Tốt. |
| Mã giả và chạy tay | **Không** | Chỉ có gạch đầu dòng. Không có thủ tục có tên, không có hàm con, không chạy tay. **Cả mạch không có lượt bấm nào.** |
| Cài đặt | Không | Thiếu các điểm cần lưu ý: lấy $m$ từ thống kê; bộ đệm phải đủ chứa 421 nút; chỉ mục phân cụm chỉ có một cho mỗi bảng. |
| Đánh giá | Một phần, ở s06-02 | Có chi phí tra cứu, nhưng không có bất biến, không có bộ nhớ, không có chi phí chèn. Tốt nhất và xấu nhất chỉ có ở dòng TRỘN và ở dấu "≤" của dòng khoảng. Không có trường hợp trung bình (chẳng hạn băm đều: $c=0$). |
| Cải tiến | Không | Không chỉ sang heap cho bài toán "$k$ trong $q$" ở mạch 7, cũng không chỉ sang chỉ mục phân cụm. |
| Bài tập cuối mạch | Có, ở s06-04 và s06-03 | Không có lời giải hay gợi ý theo lượt bấm. |

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. Trang "Trả lời câu hỏi trung tâm" (chèn s06-01a, ngay sau s06-00)
- Trên cùng chép lại nguyên câu hỏi ở s01-05.
- Bên dưới là bảng 5 cột: **Truy vấn | Cấu trúc | Lần đọc rời | ms | ≤ 10 ms?**. Mỗi hàng hiện ở một lượt bấm:
  - ⟨bấm 1⟩ `ID = 76766`: B+-Tree có đệm 3 mức, 2 lần đọc, 8,2 ms ✓. Ghi chú: băm 4,1 ms ✓ nhưng chỉ dùng được cho tra điểm.
  - ⟨bấm 2⟩ tên từ El Said tới Kim: B+-Tree, TÌM-KHOẢNG theo đúng vết ở s02-09 (5 nút, $m=4$). Trên `takes` thì B+-Tree thắng khi phân cụm, hoặc khi $m\le6$.
  - ⟨bấm 3⟩ Finance ∧ 80 000: AND hai hàng bit, ra {9}, đọc khối 3, 4,1 ms ✓. So với lọc sau: 8,2 ms (s01-09).
  - ⟨bấm 4⟩ `grade = 'A'`, $m=2\,000$: quét 44 ms ✗. Ghi chú: chỉ mục không phân cụm tốn ≥ 8 646,9 ms. Chính hàng này cho thấy "giả thiết hỏng".
- Ô cuối mỗi hàng tô xanh nếu ✓, đỏ nếu ✗.

### Đề xuất 2. Chia s06-01 thành các lượt bấm và sửa ba chỗ số liệu
1. ⟨bấm 1⟩ Chỉ hiện trục, vạch 10 ms ("mục tiêu: 100 lượt/giây"), cột quét 44 ms và vạch 44 ms.
2. ⟨bấm 2–5⟩ Lần lượt hiện bốn cột còn lại. Trên đỉnh mỗi cột ghi số lần đọc rời (9; 5; 2; 1) để sinh viên tự thấy "chiều cao ≈ số lần định vị × 4".
3. ⟨bấm 6⟩ Hiện đồ thị phải, đổi tên ô thành "**Khoảng, không phân cụm, đệm rỗng**". Có thể vẽ thêm đường mảnh nét đứt $(1+m)\cdot4{,}1$, ghi "đệm 3 mức: $m\le9$", để hết vênh với gạch "có đệm".
4. ⟨bấm 7⟩ Hiện chú thích "grade phổ biến", thêm hai dòng: "$n=20$: lá ≤ 19 khóa → ≥ ⌈2 000/19⌉ = 106 lá" và "$(3+106+2\,000)\cdot4{,}1=8\,646{,}9$ ms ≈ 197 lần quét".
5. ⟨bấm 8⟩ Thay ô "Nhiều điều kiện" bằng **một cặp thanh ngang trên trục ms**, ví dụ Finance ∧ 80 000:
   - "lọc sau: 2 lần đọc rời (khối 1, 3), 8,2 ms";
   - "giao trước (TRỘN hay AND, trong bộ nhớ, ≈ 0 ms) + 1 lần đọc (khối 3), 4,1 ms".

   Bên dưới ghi nhỏ: "TRỘN ≤ 9 999 phép so; bitmap 313 AND, $w=32$". Bỏ "2 khối", hoặc ghi rõ "mỗi bitmap 1 khối, s05-02".
6. ⟨bấm 9⟩ Bây giờ mới hiện ba gạch kết luận, thêm "từ khóa hiếm: chỉ mục đảo".

### Đề xuất 3. Sửa bảng s06-02: một đơn vị chung, thêm cột "Hỏng thì", thêm chú giải
Các cột: **Truy vấn | Cấu trúc | Lần đọc rời trên `takes` | ms | Giả thiết | Hỏng thì**.

| Truy vấn | Cấu trúc | Lần đọc rời | ms | Giả thiết | Hỏng thì |
|---|---|---|---|---|---|
| điểm | B+-Tree | $h_i+1=5$; đệm: 2 | 20,5; 8,2 | 421 nút trong vừa bộ đệm | đệm rỗng: 20,5 ms > 10 |
| điểm | băm | $1+c$ | 4,1 | băm đều ($c=0$); chỉ tra điểm | lệch: chuỗi 9 khối (s03-02); khoảng: 52 ms |
| khoảng, phân cụm | B+-Tree | $h_i$ + 1 lần đọc liền | ≈ 20,5 | tệp xếp theo khóa | — |
| khoảng, không phân cụm | B+-Tree | $4+m$ | $(4+m)\cdot4{,}1$ | $m\le6$, một lá | $m=2\,000$: ≥ 8 646,9 ms |
| nhiều điều kiện | TRỘN | 2 định vị + khối kết quả | 8,2 + … | tăng nghiêm ngặt | có trùng $[1,2,2,5]$: sai (s04-06) |
| ít giá trị | bitmap | khối kết quả | 4,1 (Finance ∧ 80 000) | định danh liên tiếp | bộ nhớ $(n_A+1)\,n_r$ bit |
| từ khóa | chỉ mục đảo | $q$ định vị + $\sum b_i$ khối | — | $64m<n_r$ | $m=5\,000$: 320 000 > 10 000 bit |
| khớp nhiều | quét | 1 | 44 | — | — |

Kèm theo bảng:
- **Dòng chú giải ký hiệu** dưới bảng: $h_i$ số mức; $c$ số thùng tràn; $w=32$ bit; $b_i$ số khối của danh sách $i$; $q$ số từ khóa; $\lceil(n-1)/2\rceil=10$ với $n=20$.
- Chuyển ví dụ $m=8$ sang lời giải câu tự kiểm tra 2 (xem Đề xuất 6).
- Sửa đường kẻ đậm cho chạy hết bề ngang bảng.
- Hiện bảng theo ba lượt bấm: một khóa, khoảng, nhiều điều kiện.

### Đề xuất 4. Thêm cột "nhớ lại cách chạy" (cách sửa rẻ nhất cho tiêu chí "Hiểu trực quan")
Thêm vào bảng s06-02, hoặc làm thành một dải chú thích ở s06-01, mỗi cấu trúc một cụm 5–8 chữ kèm mã trang để sinh viên lật lại:
- tìm nhị phân: "đọc khối giữa, bỏ nửa (s02-03)";
- B+-Tree: "gốc → lá, chọn con theo khoảng khóa (s02-08)";
- băm: "tính $h(v)$, đọc thùng (s03-01)";
- TRỘN: "hai con trỏ, tiến bên nhỏ hơn (s04-02)";
- bitmap: "AND từng từ 32 bit (s05-02)";
- chỉ mục đảo: "mỗi từ một danh sách tăng, rồi TRỘN (s05-04)".

### Đề xuất 5. Vòng rút gọn cho quy tắc chọn (trang mới s06-02a)
**Bên trái là cây quyết định**, mỗi lá ghi số ms và mã trang:
- Gốc: "Mấy điều kiện?"
- Một điều kiện, tra điểm: "có bảng băm?" → có: băm, 4,1 ms; không: B+-Tree có đệm, 8,2 ms.
- Một điều kiện, khoảng: "phân cụm, hoặc $m\le6$?" → có: B+-Tree; không: quét, 44 ms.
- Nhiều điều kiện: "ít giá trị?" → có: bitmap AND; không: TRỘN. Riêng từ khóa thì dùng chỉ mục đảo.

**Bên phải là mã giả:**

```
CHỌN-CẤU-TRÚC(Q)
  nếu Q là A = v:
    nếu có bảng băm trên A: trả BĂM            ▷ 1 + c khối
    trả B+-TREE                                ▷ đệm 3 mức: 2 khối
  nếu Q là A ∈ [lb, ub]:
    m ← ƯỚC-LƯỢNG-M(A, lb, ub)                 ▷ thống kê cột
    nếu CHI-PHÍ-CÂY(m) < CHI-PHÍ-QUÉT(): trả B+-TREE
    trả QUÉT
  với mỗi điều kiện Cᵢ: Sᵢ ← TẬP-ĐỊNH-DANH(Cᵢ)  ▷ bitmap hay danh sách
  S ← VÀ(S₁, S₂) hoặc TRỘN(S₁, S₂, ∩)
  đọc các khối chứa S
CHI-PHÍ-CÂY(m)   ▷ không phân cụm: (hᵢ + m)(t_S + t_T)
CHI-PHÍ-QUÉT()   ▷ t_S + b_r·t_T = 44 ms
```

- **Chạy tay ngay sau mã giả** trên bốn truy vấn của Đề xuất 1. Mỗi lượt bấm tô đậm một đường đi trên cây.
- **Một dòng ứng dụng:** "Bộ tối ưu truy vấn của hệ CSDL làm đúng việc này: ước lượng $m$ từ thống kê cột rồi so chi phí."
- **Độ phức tạp:** quyết định tốn $O(1)$ khi đã có thống kê. Chi phí thật nằm ở số lần đọc rời.

### Đề xuất 6. Câu hỏi tự kiểm tra (s06-04): câu đầy đủ và lời giải theo lượt bấm
- Câu 2 viết lại: "`takes` xếp theo khóa chính (bắt đầu bằng ID). Lấy cả 8 bản ghi của một sinh viên: dùng cấu trúc nào, tốn bao nhiêu? Nếu chỉ mục trên ID không phân cụm thì sao?"
  - ⟨bấm⟩ Phân cụm: ≤ 4 + ⌊8/10⌋ + 1 = 5 nút (chính là ví dụ $m=8$ đang nằm trên bảng), sau đó đọc liền.
  - Không phân cụm: $(4+8)\cdot4{,}1=49{,}2>44$, nên quét rẻ hơn.
- Câu 1, ⟨bấm⟩: dùng bitmap. Hỏng khi định danh không liên tiếp, hoặc khi cần tra khoảng trên thuộc tính nhiều giá trị.
- Thay câu 3 bằng một câu cần suy luận, ví dụ: "Hai danh sách 5 000 định danh: TRỘN hay bitmap, vì sao?". Lời giải: 9 999 phép so so với 313 phép AND.

### Đề xuất 7. Bài 12.8 (s06-03)
- Sửa nhãn như đã nêu ở phần vấn đề.
- ⟨bấm⟩ Thêm gợi ý bằng một thanh ngang "chèn 1 bản ghi vào `takes`", ba mức:
  - không có chỉ mục: 1 lần ghi;
  - 6 chỉ mục đơn: ≤ 54 nút, ≈ 221 ms;
  - $2^6-1=63$ chỉ mục tổ hợp: ≤ 567 nút, ≈ 2,3 s.

  Mức cuối đem so với ngân sách 10 ms. Bên cạnh ghi thêm: bộ đệm không giữ nổi 63 × 421 nút trong.

### Đề xuất 8. Tài liệu tham khảo (s06-06)
Nhóm các mục sách theo mạch và thống nhất với danh sách "Đọc trước" ở s01-04.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6 |

# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 7 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6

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
# Báo cáo góp ý mạch 6 — Tổng kết (Bài 12)

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang của 7 trang lec12-s06-00 … lec12-s06-06.*

### 1. Ý đồ của phần này

Bảng đăng ký học `takes` có 400 khối. Quét cả bảng tốn 44 ms, còn hệ thống muốn mỗi truy vấn dưới 10 ms, tức 100 lượt mỗi giây. Con số 10 ms chỉ suy ra được từ nhãn vạch nét đứt "10 ms: 100 lượt/giây" trên hình ở lec12-s06-01. Phần này muốn chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn (lec12-s06-00). Mạch đi từ câu chốt đó, qua biểu đồ so thời gian từng cấu trúc theo loại truy vấn (s06-01) và bảng chi phí kèm giả thiết (s06-02), tới câu hỏi tự kiểm tra, bài tập 12.8, bài về nhà và tài liệu.

- Trang có tiêu đề "Vấn đề trung tâm" (s06-01) nhưng **không nhắc lại câu hỏi trung tâm**: một khóa `ID=76766`, một khoảng `[El Said, Kim]`, nhiều điều kiện. Trang mở ngay bằng "Kết luận:". Vì sao phải đạt 10 ms cũng không có chữ nào nói rõ. → *không rút ra được từ trang chiếu (lec12-s06-01).*

### 2. Từng phương pháp, kể lại từ mặt trang

| Phương pháp | Ý tưởng một câu | Kể từng bước | Vì sao giải được, khác cách trước ở đâu |
|---|---|---|---|
| Quét | Đọc hết bảng một mạch. | Định vị một lần rồi đọc liền 400 khối. Cột trên hình gồm 4 ms định vị và 40 ms truyền. | Giá cố định 44 ms, không phụ thuộc số bản ghi khớp; đây là mốc để so. Kể được từ s06-01. |
| Tìm nhị phân | Tệp xếp theo khóa, mỗi lần đọc bỏ đi nửa đoạn. | Cột 36 + 0,9 cho phép tự chia ra 9 lần đọc rời. Còn "so khối giữa, bỏ nửa" thì *không rút ra được từ trang chiếu (s06-01)*. | Ít khối hơn quét nhưng mỗi khối tốn một lần định vị, nên vẫn trên 10 ms. |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá. | Đọc 5 khối (20 + 0,5; bảng ghi $h_i+1=4+1$). "Mỗi mức đọc một nút, chọn con theo khoảng khóa" thì *không rút ra được* (s06-01, s06-02). Trên trang cũng không có định nghĩa $h_i$. | Ít lần định vị hơn tìm nhị phân, nhưng 20,5 ms vẫn trên 10 ms. |
| B+-Tree, có bộ đệm | Giữ sẵn các mức trên trong bộ nhớ. | Nhãn "đệm ba mức" và cột 8 + 0,2 cho thấy chỉ còn đọc lá và bản ghi, tức 2 lần đọc. | Đây là cấu trúc đầu tiên xuống dưới 10 ms và vẫn làm được truy vấn khoảng. |
| Băm | Tính thẳng thùng chứa khóa. | Đọc 1 khối (4,1 ms). Vì sao truy vấn khoảng tốn 52 ms thì *không rút ra được* (s06-01). Giả thiết "băm đều; trong bộ nhớ" và ký hiệu $c$ không được giải thích (s06-02). | Nhanh nhất, nhưng không có trong gạch đầu dòng kết luận. Sinh viên không biết vì sao cấu trúc nhanh nhất lại không được chọn. |
| B+-Tree cho khoảng, không phân cụm | Đọc 4 nút, sau đó đọc rời từng bản ghi khớp. | $(4+m)\cdot4{,}1$. Kể được từ ngoặc chú thích trên đồ thị phải. | Với $m\le6$ chỉ mục rẻ hơn quét, với $m\ge7$ quét rẻ hơn. Kể được. Còn các số "grade phổ biến, m = 2 000, 109 nút, lá ≤ 19 khóa" thì *không rút ra được* (s06-01). |
| TRỘN | Giao hai danh sách định danh đã xếp. | Cách chạy hai con trỏ *không rút ra được* (s06-01, s06-02). Con số 10 000 phép so lấy từ đâu cũng không rút ra được. | Giả thiết "xếp theo định danh" có ghi, nhưng vì sao cần xếp thì không. |
| Bitmap | Mỗi giá trị một hàng bit; AND từng từ máy. | $\lceil10\,000/32\rceil=313$. Số 32 là gì, "2 khối" là gì: *không rút ra được* (s06-01, s06-02). | 313 phép AND ít hơn 10 000 phép so, nhưng trang không quy được về ms nên không so được với cột bên trái. |
| Chỉ mục đảo | Mỗi từ khóa một danh sách. | Chỉ có một công thức, trong đó $b_i$ và $q$ chưa định nghĩa: *không rút ra được* (s06-02). | Khác bitmap ở đâu (gọn hơn khi $64m<n_r$) thì không có trên trang. |

### 3. Từng công thức, kể lại từ mặt trang

- $t_S+400\,t_T=44$ ms (s06-02): một lần định vị và 400 lần truyền. Giá trị $t_S=4$, $t_T=0{,}1$ chỉ suy ngược được từ cột 4 + 40 ở s06-01. Hai ký hiệu không được nhắc lại trên trang.
- $(4+m)\cdot4{,}1$ (s06-01): 4 nút chỉ mục cộng $m$ lần đọc rời, mỗi lần 4,1 ms. Kết quả đem so với vạch 44 ms. Kể được đầy đủ.
- $h_i+1=4+1$ (s06-02): số mức cây cộng khối bản ghi. *Trên trang không nói $h_i$ là gì.*
- $1+c=1+0$ (s06-02): *không rút ra được nghĩa của $c$.*
- $\le4+\lfloor8/10\rfloor+1=5$ nút (s06-02): *không rút ra được* số 10 (thật ra là $\lceil(n-1)/2\rceil$ với $n=20$), cũng không biết vì sao chọn $m=8$.
- "$\min$ tới $|L_1|+|L_2|-1$" (s06-02): "min" của cái gì? *Không rút ra được.*
- $\lceil10\,000/32\rceil=313$ (s06-02): *không rút ra được* nghĩa của 32 (độ dài từ máy $w$).
- $q$ lần tra $+\,q\,t_S+\sum_ib_i\,t_T$ (s06-02): *không rút ra được* $b_i$ và $q$. Công thức trộn đơn vị đếm ("lần tra") với đơn vị thời gian. Công thức này **chưa xuất hiện ở mạch 5**.
- $2h_i+1$ nút (s06-03): ghi tối đa khi chèn. Kể được như một kết quả nhắc lại.
- "≥ 8 646,9 ms" (s06-01): *không rút ra được* từ trang. Phải tự tính $(\lceil2000/19\rceil+3+2000)\cdot4{,}1$, mà cách đếm này khác với công thức $(4+m)\cdot4{,}1$ ngay bên cạnh.

**Kết luận phần kể lại.** Ý đồ kể được khoảng hai phần ba: câu chốt ở s06-00 tốt, nhưng câu hỏi trung tâm không được nhắc lại. Phần "thuật toán chạy thế nào" gần như không kể được từ mạch này, sinh viên phải dựa vào trí nhớ các mạch 2–5. Với một mạch tổng kết thì điều này có thể chấp nhận một phần. Riêng các công thức trong bảng s06-02 thì phải đọc được ngay trên trang, mà hiện ký hiệu chưa được định nghĩa.

---

## Điểm mạnh

- **lec12-s06-00**: câu chốt "chỉ mục chỉ thắng quét khi giả thiết đúng" là một luận điểm rõ, khớp với mục tiêu cuối ở s01-03 ("nêu giả thiết làm nó hỏng").
- **lec12-s06-01**: biểu đồ cột tách phần định vị và phần truyền, cùng trục ms, có vạch 44 ms và 10 ms kéo qua cả hai ô. Đây là hình tổng kết rất tốt. Người xem thấy ngay rằng định vị mới là phần chi phối, và chỉ hai cột cuối nằm dưới mục tiêu. Đồ thị phải cho thấy điểm giao $m=6/7$ một cách trực quan.
- Số liệu nhất quán với các mạch trước: 44; 36,9; 20,5; 8,2; 4,1; 52; 313; $2h_i+1=9$.
- **lec12-s06-02**: các đường kẻ đậm chia bảng thành ba nhóm, khớp với ba gạch đầu dòng kết luận.

## Vấn đề theo trang

### lec12-s06-01
1. **Không nhắc lại vấn đề.** Trang có tiêu đề "Vấn đề trung tâm" nhưng mở bằng "Kết luận:". Ba truy vấn đã chạy suốt bài (`ID=76766`; `name ∈ [El Said, Kim]`; Finance ∧ 80 000 → {9}) không xuất hiện, nên vòng "câu hỏi ở s01-05 → trả lời ở s06-01" không khép lại.
2. **Kết luận bỏ sót băm.** Trên hình, cột băm thấp nhất (4,1 ms), nhưng gạch đầu dòng chỉ nói "một khóa, khoảng: B+-Tree". Lý do (không làm được khoảng, 52 ms; chỉ hợp chỉ mục trong bộ nhớ) chỉ nằm trong nhãn nhỏ "chỉ điểm; khoảng 52 ms".
3. **Chú thích "grade phổ biến" không tự giải thích được.** Các số m = 2 000, 109 nút, lá ≤ 19 khóa, ≥ 8 646,9 ms là số mới. Ngưỡng lá 19 khóa đến từ giả định $n=20$, chỉ có ở s02-16. Cách đếm 109 nút (3 nút trong + 106 lá) mâu thuẫn với "4 nút" của đường $(4+m)\cdot4{,}1$ ngay bên cạnh.
4. **Cột "Nhiều điều kiện" không cùng đơn vị với trục ms.** Cột này đặt dưới vạch 10 ms nên trông như "dưới 10 ms", nhưng các số là phép so, phép AND, khối. "2 khối" của bitmap chưa từng được giải thích. "10 000 phép so" lệch nhẹ với giá trị tối đa $|L_1|+|L_2|-1=9\,999$ ở s06-02.
5. **Không có lượt bấm.** Trong `mach.md`, trang không có ⟨bấm⟩ nào. Năm cột, một đồ thị, một chú thích tràn khung, một cột chữ và ba gạch đầu dòng hiện cùng lúc. Đây là trang dày nhất mạch.
6. Kết luận đứng trước bằng chứng (gạch đầu dòng ở trên, hình ở dưới). Khi trình chiếu, sinh viên đọc kết luận trước khi thấy lý do.

### lec12-s06-02
1. **Cột "Chi phí" trộn đơn vị**: khối, nút, phép so, AND, một biểu thức thời gian có "lần tra", và ms. Các dòng không so được với nhau và không so được với mục tiêu 10 ms. Tiêu đề "(takes)" lại không áp dụng cho dòng từ khóa.
2. **Ký hiệu không định nghĩa**: $h_i$, $c$, số 10 trong $\lfloor8/10\rfloor$, 32, $b_i$, $q$. Riêng công thức chỉ mục đảo là công thức mới, mạch 5 chỉ có nhãn "q lần tra, q định vị".
3. **Dòng "khoảng" tự mâu thuẫn.**
   - Ví dụ chọn $m=8$, trong khi giả thiết ghi "phân cụm, hay $m\le6$". Vậy dòng ví dụ chỉ đúng khi phân cụm, nhưng trang không nói.
   - Cận trên 5 nút trên cùng dòng cho $(5+6)\cdot4{,}1=45{,}1>44$, nên ngưỡng $m\le6$ chỉ đúng khi $m$ khóa nằm gọn trong một lá (4 nút).
   - Ở s06-01 đồ thị dùng 4 nút, còn bảng dùng tới 5 nút.
4. **Dòng "một khóa: điểm" ghi giả thiết "—"**, trong khi để đạt 10 ms cần bộ đệm giữ 3 mức trên (421 nút trong, s02-16). Đây chính là giả thiết quan trọng nhất của dòng.
5. **Thiếu cột "giả thiết hỏng thì…"**, tức hệ quả bằng số, đúng điều s06-00 hứa. Bài đã có sẵn số liệu cho cột này:
   - băm lệch: chuỗi 9 khối khi $n_r=100\,000$ (s03-02);
   - danh sách có trùng thì TRỘN hỏng ($[1,2,2,5]$, s04-06);
   - không phân cụm, $m$ lớn: ≥ 8 646,9 ms.
6. Bảng chỉ có chi phí tra cứu, **không có chi phí chèn hay bộ nhớ**:
   - chèn: $2h_i+1$ nút; băm mở rộng 1 đọc, 2 ghi;
   - bộ nhớ: bitmap $(n_A+1)\,n_r$ bit; chỉ mục đảo $64m$; bảng địa chỉ $2^g$ mục.

   Trong khi đó bài 12.8 ngay sau lại hỏi đúng về giá của chỉ mục.
7. Thiếu thuật toán "ít nhất $k$ trong $q$" (TRỘN-LẦN-LƯỢT, mạch 5) và băm mở rộng.

### lec12-s06-04 (câu hỏi tự kiểm tra)
1. Câu hỏi quá cô đọng: "semester, grade ít giá trị: cấu trúc nào, hỏng khi?". Lược đồ `takes` (ID, course_id, sec_id, semester, year, grade) chưa từng hiện trên trang chiếu. Sinh viên không biết khóa chính bắt đầu bằng ID, nên không trả lời được câu 2 ("Một sinh viên, 8 bản ghi … Không phân cụm?").
2. Không có lời giải hay gợi ý hiện theo lượt bấm, khác với các trang câu hỏi ở mạch 2–5 (ví dụ s02-12, s04-03 đều có "Lời giải" ở ⟨bấm⟩).
3. Đáp án câu 3 (ít nhất 3, nhiều nhất 5) đọc thẳng được từ dòng TRỘN ở s06-02, nên câu hỏi không kiểm tra thêm được gì.

### lec12-s06-03 (bài tập 12.8)
1. Hai câu "Chỉ mục làm truy vấn nhanh hơn." và "Mỗi tổ hợp dùng được làm khóa tìm kiếm." đứng lơ lửng, không có nhãn. Sinh viên không biết đó là gợi ý, giả thiết đề, hay lập luận phía "ủng hộ".
2. Dòng nhắc lại $2h_i+1=9$ nút là chìa khóa của bài, nhưng chưa có con số nào cho thấy quy mô: bao nhiêu tổ hợp, tổng số lần ghi mỗi lần chèn, so với mục tiêu 100 lượt/giây.

### lec12-s06-05 (bài về nhà)
1. Tên mục lệch tên mạch. Mạch 1 tên "Mở đầu" nhưng bảng ghi "Hai bài toán tra cứu trên đĩa".
2. Bài 12.8 ghi ở cột "Trên lớp" nhưng nằm ở mạch 6, không ở mạch 7 "Bài tập trên lớp". Nên ghi rõ "trên lớp" nghĩa là "có trên trang chiếu".

### lec12-s06-06 (tài liệu)
Danh sách mục (Ch. 2, §12.3, §13.x, §31.x…) dài hơn và khác danh sách "Đọc trước" ở s01-04 (§14.1–14.3, §14.5, §15.3, §24.3, §24.5). Trang cũng không cho biết mục nào ứng với mạch nào.

---

## Kiểm trình tự NT-DSFA-14

Mạch tổng kết không giới thiệu thuật toán mới. Tuy vậy, nó có một "thuật toán phụ" ngầm: **quy tắc chọn cấu trúc theo truy vấn**. Thuật toán phụ phải đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Đối chiếu từng bước:

| Bước | Có không, ở trang nào | Chỗ lệch |
|---|---|---|
| Bài toán | Chỉ có tiêu đề ở s06-01 | Không nhắc lại câu hỏi trung tâm của s01-05; trang vào thẳng "Kết luận". |
| Ví dụ | Không | Ba truy vấn chạy suốt bài không được dùng lại; trang chỉ có số tổng hợp của `takes`. |
| Ứng dụng thực tế | Không | Không nói rằng đây chính là việc bộ tối ưu truy vấn của hệ CSDL làm (dùng thống kê để ước lượng $m$ rồi chọn chỉ mục hay quét). Bảng ứng dụng s01-10 không được nối lại. |
| Tính chất | Một phần, ở s06-01 (đồ thị phải) | Ngưỡng $m\le6$ có hình nhưng không có dòng suy ra; ngưỡng này mâu thuẫn với cận 5 nút ở s06-02. |
| Ý tưởng | Có, ở s06-00 | Tốt. |
| Mã giả và chạy tay | **Không** | Quy tắc chọn chỉ là ba gạch đầu dòng, không có thủ tục có tên (ví dụ CHỌN-CẤU-TRÚC) gọi lại các hàm chi phí của mạch 1–5, cũng không chạy tay trên truy vấn cụ thể. **Không có lượt bấm nào trong cả mạch**, trái quy ước "số liệu và hình hiện dần". |
| Cài đặt | Không | Không có điểm lưu ý thực tế: ước lượng $m$ từ thống kê, bộ đệm đủ chứa 421 nút trong, chỉ mục nào dùng cho khóa ghép. |
| Đánh giá | Một phần, ở s06-02 | Có chi phí, nhưng: không có bất biến của từng cấu trúc; không có bộ nhớ; không có chi phí chèn; tốt nhất/xấu nhất chỉ có ở dòng TRỘN (băm 1 khối đến cả chuỗi tràn; khoảng 4 đến 5 nút đều thiếu); không có trường hợp trung bình. |
| Cải tiến | Không | Không chỉ ra hướng đi tiếp, ví dụ heap cho "$k$ trong $q$" ở mạch 7, hay chỉ mục phân cụm. |
| Bài tập cuối mạch | Có, ở s06-04 và s06-03 | Thứ tự hợp lý. Thiếu gợi ý hoặc lời giải theo lượt bấm. Câu hỏi giả định lược đồ `takes` chưa được trình bày. |

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1 — Khép vòng câu hỏi trung tâm (lec12-s06-01, chèn trang mới s06-01a ngay trước)
**Trang "Trả lời câu hỏi trung tâm"**, nhắc lại nguyên câu hỏi s01-05 ở trên cùng, rồi ba hàng hiện theo ba lượt bấm:
- ⟨bấm 1⟩ `ID = 76766`, một khóa: B+-Tree có đệm 3 mức đọc 2 khối, 8,2 ms ✓. Nếu bảng băm vừa bộ nhớ thì băm 4,1 ms ✓, nhưng không làm được khoảng.
- ⟨bấm 2⟩ `[El Said, Kim]`, khoảng: theo vết đã chạy ở s02-09 (5 nút, $m=4$). Trên `takes` phân cụm: $(4+1)\cdot4{,}1$ cộng đọc liền.
- ⟨bấm 3⟩ Finance ∧ 80 000: TRỘN $\{2,9\}\cap\{9,12\}=\{9\}$ (s01-09), hoặc AND hai hàng bit; đọc đúng 1 khối (khối 3).

Bên phải mỗi hàng là một ô nhỏ "≤ 10 ms?" tô xanh hoặc đỏ. Có trang này, sinh viên tự kể lại được ý đồ: câu hỏi nào, trả lời bằng cấu trúc nào, vì sao.

### Đề xuất 2 — Tách biểu đồ s06-01 thành các lượt bấm, sửa cột "nhiều điều kiện"
- ⟨bấm 1⟩ Chỉ hiện trục, vạch 10 ms ("mục tiêu: 100 lượt/giây") và cột quét 44 ms. Vạch 44 ms kéo ngang, ghi "mốc: quét".
- ⟨bấm 2–5⟩ Lần lượt hiện cột tìm nhị phân, B+-Tree đệm rỗng, B+-Tree có đệm, băm. Mỗi cột ghi số lần đọc rời ngay trên đỉnh (9; 5; 2; 1) để sinh viên thấy "chiều cao cột ≈ số lần định vị × 4". Cột băm kèm một mũi tên nhỏ "khoảng: 52 ms ↑" vươn ra ngoài trục.
- ⟨bấm 6⟩ Hiện đồ thị phải: đường $(4+m)\cdot4{,}1$ với hai chấm $m=6$ (41) và $m=7$ (45,1), rồi tô vùng gạch "quét rẻ hơn".
- ⟨bấm 7⟩ Mũi tên "grade phổ biến". **Đổi thành $(4+2\,000)\cdot4{,}1=8\,216{,}4$ ms ≈ 187 lần quét** cho cùng cách đếm với đường. Nếu muốn giữ con số 8 646,9 thì phải ghi lời giải thích: "lá ≤ 19 khóa ($n=20$) → ≥ 106 lá + 3 nút trong = 109 nút".
- ⟨bấm 8⟩ Cột "Nhiều điều kiện": không đặt dưới vạch 10 ms nữa mà vẽ trong một khung riêng có đơn vị riêng. Hai thanh ngang cùng tỉ lệ: TRỘN 10 000 phép so (vạch mảnh) và bitmap 313 phép AND, ghi "w = 32 bit một phép". Dưới hai thanh là dòng chung "rồi đọc khối của phần giao: Finance ∧ 80 000 → 1 khối, 4,1 ms". Bỏ "2 khối", hoặc giải thích "mỗi bitmap 10 000 bit nằm gọn 1 khối".
- ⟨bấm 9⟩ Mới hiện ba gạch đầu dòng kết luận. Thêm gạch về băm: "chỉ điểm, bảng địa chỉ trong bộ nhớ: băm, 4,1 ms".

### Đề xuất 3 — Làm lại bảng s06-02 cho cùng đơn vị và có cột "hỏng thì"
Các cột: **Truy vấn (ví dụ) | Cấu trúc | Lần đọc rời | ms trên takes | ≤ 10 ms? | Giả thiết | Hỏng thì (số liệu, trang)**.

| Truy vấn | Cấu trúc | Lần đọc rời | ms | ≤ 10? | Giả thiết | Hỏng thì |
|---|---|---|---|---|---|---|
| điểm | B+-Tree, đệm 3 mức | 2 | 8,2 | ✓ | 421 nút trong vừa bộ đệm | đệm rỗng: 5 lần, 20,5 ms |
| điểm | băm | $1+c$ (c: số thùng tràn) | 4,1 | ✓ | băm đều; chỉ điểm | lệch: chuỗi 9 khối (s03-02); khoảng 52 ms |
| khoảng, $m$ khớp | B+-Tree | $4+m$ (không phân cụm) | $(4+m)\cdot4{,}1$ | khi $m\le1$ | phân cụm, hay $m\le6$ để thắng quét | $m=2\,000$: ≥ 8 216 ms |
| nhiều điều kiện | TRỘN | 2 định vị | 8,2 (s04-05) | ✓ | xếp tăng, không trùng | $[1,2,2,5]$: sai kết quả (s04-06) |
| ít giá trị | bitmap | 313 phép AND, trong bộ nhớ | — | — | định danh liên tiếp | bộ nhớ $(n_A+1)\,n_r$ bit |
| từ khóa | chỉ mục đảo | $q$ định vị + tổng khối các danh sách | — | — | $m$ nhỏ: $64m<n_r$ | $m=5\,000$: 320 000 > 10 000 bit |
| khớp nhiều | quét | 1 | 44 | ✗ | — | — |

Kèm theo:
- Ghi chú dưới bảng: định nghĩa $h_i$ (số mức), $\lceil(n-1)/2\rceil=10$ khi $n=20$, $w=32$, $b_i$ (số khối của danh sách $i$).
- Sửa dòng khoảng: hoặc nêu rõ "ngưỡng $m\le6$ khi $m$ khóa nằm trong một lá (4 nút); cận xấu nhất 5 nút cho $m\le5$", hoặc bỏ ví dụ $m=8$ (để dành cho câu tự kiểm tra 2).
- Các dòng xuất hiện theo ba nhóm, mỗi nhóm một lượt bấm.

### Đề xuất 4 — Thêm vòng rút gọn cho "quy tắc chọn cấu trúc" (trang mới s06-02a)
- **Hình cây quyết định**:
  - Gốc: "Truy vấn có mấy điều kiện?"
  - Nhánh một điều kiện chia tiếp "điểm / khoảng".
    - Điểm: hỏi "bảng địa chỉ vừa bộ nhớ?", có thì băm, không thì B+-Tree có đệm.
    - Khoảng: hỏi "phân cụm, hoặc $m\le6$?", có thì B+-Tree, không thì quét.
  - Nhánh nhiều điều kiện: hỏi "ít giá trị?", có thì bitmap, không thì TRỘN. Nếu là từ khóa thì dùng chỉ mục đảo.
  - Mỗi lá ghi ms và số trang tham chiếu.
- **Mã giả** CHỌN-CẤU-TRÚC(truy vấn), gọi các hàm con có tên: ƯỚC-LƯỢNG-M (theo thống kê), CHI-PHÍ-QUÉT, CHI-PHÍ-CÂY, so với 44 ms.
- **Chạy tay ngay sau** trên ba truy vấn ở Đề xuất 1 và trên `grade = 'A'` (m = 2 000 → quét). Đường đi trên cây được tô đậm theo từng lượt bấm.
- **Một dòng ứng dụng**: "Bộ tối ưu truy vấn của hệ CSDL chạy đúng quy tắc này, ước lượng $m$ từ thống kê cột."
- **Độ phức tạp**: mỗi quyết định $O(1)$ khi đã có thống kê.

### Đề xuất 5 — Thêm trang "Bất biến và giá phải trả" (s06-02b) cho bước đánh giá
Bảng bốn cột **Cấu trúc | Bất biến giữ đúng | Chèn tốn | Bộ nhớ**:
- B+-Tree: lá cùng mức, $P_j$ dẫn tới $[K_{j-1},K_j)$; chèn tốn 1 tới $2h_i+1=9$ nút; nút trong ≤ 421.
- Băm mở rộng: (I1)–(I3); chèn tốn 1 đọc, 2 ghi; bảng $2^g$ mục.
- TRỘN: đã xét mọi phần tử $<\min(L_1[i],L_2[j])$; chèn — ; bộ nhớ — .
- Bitmap: $B_a[j]=1$ khi bản ghi $j$ tồn tại và có $A=a$; bộ nhớ $(n_A+1)\,n_r$ bit.

Trang này nối thẳng sang bài 12.8.

### Đề xuất 6 — Câu hỏi tự kiểm tra (lec12-s06-04)
- Thêm một dòng lược đồ: `takes(ID, course_id, sec_id, semester, year, grade)`, khóa chính bắt đầu bằng ID, tệp xếp theo khóa chính.
- Viết câu hỏi thành câu đầy đủ. Ví dụ câu 2: "Lấy 8 bản ghi của một sinh viên: dùng cấu trúc nào, tốn bao nhiêu ms? Nếu tệp không xếp theo ID thì sao?"
- Thêm lời giải theo lượt bấm:
  - câu 1: bitmap; hỏng khi định danh không liên tiếp, hoặc khi cần khoảng trên grade với nhiều giá trị;
  - câu 2: B+-Tree phân cụm, $4\cdot4{,}1$ + 1 định vị + đọc liền; không phân cụm thì $(4+8)\cdot4{,}1=49{,}2>44$, quét rẻ hơn;
  - câu 3: ít nhất 3, nhiều nhất 5.
- Thay câu 3 (đọc thẳng được từ bảng) bằng câu cần suy luận. Ví dụ: "Hai danh sách 5 000 định danh: TRỘN hay bitmap, vì sao?"

### Đề xuất 7 — Bài 12.8 (lec12-s06-03)
- Gắn nhãn cho hai câu lơ lửng: "**Phía lợi:** chỉ mục làm truy vấn nhanh hơn; mỗi tổ hợp dùng được làm khóa tìm kiếm." Câu hỏi trở thành "phía hại là gì?".
- ⟨bấm⟩ Gợi ý bằng hình: một thanh ngang "chèn 1 bản ghi vào takes" có ba mức.
  - Không chỉ mục: 1 lần ghi, 4,1 ms.
  - 6 chỉ mục đơn: ≤ 6·9 = 54 nút, ≈ 221 ms.
  - Mọi tổ hợp của 6 thuộc tính: $2^6-1=63$ chỉ mục, ≤ 567 nút, ≈ 2,3 s, vượt xa ngân sách 10 ms.
  - Bên cạnh ghi thêm: bộ nhớ, và bộ đệm không giữ nổi 63 × 421 nút trong.

### Đề xuất 8 — Bài về nhà và tài liệu (lec12-s06-05, s06-06)
- Đặt tên mục theo đúng tên mạch ("Mở đầu" thay vì "Hai bài toán tra cứu trên đĩa").
- Ghi chú bài 12.8 nằm ở mạch 6.
- Trong tài liệu tham khảo, nhóm các mục sách theo mạch (ví dụ "Mạch 2: §14.3–14.4; Cormen Ch. 18"), và thống nhất với danh sách "Đọc trước" ở s01-04.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6 |

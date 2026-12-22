# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 7 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Tôi đọc 7 ảnh trong `trang/`, đối chiếu chữ và công thức với `mach.md`, đối chiếu các đề xuất với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học những gì.*

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang lec12-s06-00 … lec12-s06-06.*

### 1. Ý đồ của phần này

"Bảng đăng ký học `takes` có 400 khối. Đọc hết một lượt mất 44 ms. Hệ thống phải phục vụ 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ được 10 ms. Con số này tôi chỉ biết nhờ nhãn vạch đứt '10 ms: 100 lượt/giây' ở s06-01. Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn. Phần này đi qua bốn bước: so các cấu trúc trên một biểu đồ ms (s06-01), gom lại thành bảng chi phí kèm giả thiết (s06-02), đặt câu hỏi tự kiểm tra, rồi giao bài tập."

- Câu hỏi trung tâm ở s01-05 ("một khóa, một khoảng hay nhiều điều kiện…") không được nhắc lại. Ba truy vấn theo suốt bài ở s01-10 cũng không được trả lời lần lượt: `ID = 76766`, tên từ El Said tới Kim, và Finance ∧ 80 000. Trang mở bằng chữ "Kết luận:". → *không rút ra được từ trang chiếu (lec12-s06-01).*
- s06-00 hứa nói về "giả thiết". Bảng s06-02 nay ghi giả thiết đúng chỗ, nhưng hậu quả khi giả thiết sai chỉ được cho bằng số ở đúng một trường hợp: grade phổ biến, ≥ 8 646,9 ms. Các trường hợp khác (băm lệch, danh sách có phần tử trùng, bộ đệm rỗng, bitmap trên thuộc tính nhiều giá trị) → *không rút ra được từ trang chiếu (lec12-s06-02).*

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (chỉ từ mặt trang) | Vì sao giải được; khác cách trước ở đâu |
|---|---|---|---|
| Quét | Đọc liền cả bảng. | Định vị 1 lần (4 ms), rồi truyền 400 khối (40 ms). Kể được nhờ cột "4 + 40" và nhãn "quét: 1 định vị + 400 khối" (s06-01). | Giá cố định nên làm mốc. Dùng khi "$m$ lớn" (s06-02, nhãn mới). |
| Tìm nhị phân | Tệp đã xếp, mỗi lần đọc loại đi một nửa. | Từ cột 36 + 0,9 chỉ suy ra được 9 lần đọc rời. Bước "đọc khối giữa, bỏ nửa" thì *không rút ra được (s06-01)*. | Đọc ít khối hơn quét, nhưng mỗi khối tốn một lần định vị nên vẫn 36,9 ms. |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá rồi đọc bản ghi. | "5 khối", 20,5 ms. Bản này đã bỏ $h_i+1=4+1$, nên con số 5 lấy từ đâu càng *không rút ra được (s06-02)*. Cách chọn con ở mỗi mức cũng *không rút ra được*. | Ít lần định vị hơn tìm nhị phân, nhưng vẫn quá 10 ms. |
| B+-Tree, có đệm | Giữ 3 mức trên trong bộ nhớ. | Kể được từ "đệm ba mức", "có đệm: 2" và 8,2 ms. Giả thiết "nút trong vừa đệm" nay nằm đúng cột ✓. Con số 421 nút thì *không rút ra được (s06-02)*. | Cấu trúc đầu tiên xuống dưới 10 ms. |
| Băm | Tính thẳng ra thùng chứa khóa. | 1 khối, 4,1 ms. Nhãn "chỉ điểm; khoảng 52 ms" và giả thiết "băm đều, chỉ điểm" giải thích được vì sao không dùng băm cho khoảng. Số 52 lấy từ đâu và $c$ là gì thì *không rút ra được (s06-01, s06-02)*. | Nhanh nhất nhưng chỉ dùng cho tra điểm. |
| B+-Tree cho khoảng | Xuống lá đầu, rồi đi dọc các lá. | Không phân cụm: 4 nút cộng $m$ lần đọc rời, đem so với 44 ms, ra $m\le6$. Đồ thị kể được. Vì sao chỉ có 4 nút mà không cộng "lá cuối": bản trước còn chữ "một lá", bản này đã bỏ, nên *không rút ra được (s06-01, s06-02)*. Phân cụm thắng vì bản ghi nằm liền nhau: *không rút ra được*, vì bảng không ghi chi phí lấy bản ghi. | Thắng quét khi ít bản ghi khớp, hoặc khi chỉ mục phân cụm. |
| TRỘN | Giao hai danh sách định danh đã xếp. | Cách chạy hai con trỏ: *không rút ra được (s06-01, s06-02)*. Vì sao cần "tăng nghiêm ngặt": *không rút ra được*. | — |
| Bitmap | Mỗi giá trị một hàng bit, AND từng từ máy. | Nhãn "trong bộ nhớ" nay không còn đứng cạnh "2 khối" nữa ✓. Số 32 là gì và tốn bao nhiêu ms: *không rút ra được (s06-01, s06-02)*. | 313 phép AND ít hơn 10 000 phép so. |
| Chỉ mục đảo | Mỗi từ khóa một danh sách tăng. | Trang chỉ có công thức và điều kiện "$64m<n_r$". $q$, $b_i$ và số 64 là gì, và chỉ mục đảo khác bitmap ở đâu: *không rút ra được (s06-02)*. Cấu trúc này vẫn vắng mặt trong phần kết luận ở s06-01. | — |

### 3. Từng công thức

- $t_S+400\,t_T=44$ ms (s06-02): một lần định vị cộng 400 lần truyền. Kể được, vì $t_S=4$, $t_T=0{,}1$ suy ngược được từ cột 4 + 40.
- $(4+m)\cdot4{,}1$ (s06-01) và $(4+m)(t_S+t_T)$ (s06-02): 4 nút chỉ mục cộng $m$ lần đọc bản ghi rời, mỗi lần 4,1 ms; khi chi phí còn dưới 44 ms thì chỉ mục rẻ hơn. Kể được. Vì sao là 4 nút (gốc tới lá, $m$ khóa nằm trong một lá) thì *không rút ra được* sau khi chữ "một lá" bị bỏ.
- "5 khối; có đệm: 2" (s06-02): chỉ còn hai con số, không còn công thức. Hai nhãn "đệm rỗng", "đệm ba mức" giúp đoán $5-3=2$.
- $1+c=1$ khối (s06-02): *không rút ra được* nghĩa của $c$, và vì sao $c=0$.
- $\le4+\lfloor8/10\rfloor+1=5$ nút, $m=8$ (s06-02): *không rút ra được* nghĩa của từng số hạng, nhất là số 10. $m=8$ là ví dụ gì cũng không được nói.
- "$\min$ tới $|L_1|+|L_2|-1$" (s06-02): *không rút ra được* "min" là min của cái gì, cũng không ghi đơn vị là phép so.
- $\lceil10\,000/32\rceil=313$ AND (s06-02): *không rút ra được* rằng 32 là số bit một từ máy.
- $q\,t_S+\sum_i b_i\,t_T$ và $64m<n_r$ (s06-02): đọc được hình dạng "$q$ lần định vị, truyền tổng số khối". Nhưng *$q$, $b_i$, 64 không được định nghĩa*.
- Chú thích grade (s06-01): "109 = 3 + 106 nút; lá ≤ 19 khóa; (109 + 2 000)·4,1; ≥ 8 646,9 ms". **Mới:** dòng tính đã hiện ra, nên sinh viên kiểm lại được $2\,109\cdot4{,}1=8\,646{,}9$ ✓. Nhưng 106 = ⌈2 000/19⌉, 19 = $n-1$ với $n=20$, 3 = số nút trong trên đường đi, và $m=2\,000$ lấy từ đâu thì *không rút ra được*.
- $2h_i+1$, $h_i=4$, ra 9 nút (s06-03): kể được, vì đây là kết quả được nhắc lại.

**Kết luận phần kể lại.** So với vòng trước, sinh viên đọc được thêm hai điều: giả thiết của từng cấu trúc (cột Giả thiết nay toàn là giả thiết thật), và tự kiểm được con số 8 646,9 ms. Sinh viên vẫn chưa trả lời được câu hỏi trung tâm cho từng truy vấn mẫu. Sinh viên cũng vẫn chưa kể lại được cách bất kỳ thuật toán nào chạy, và còn khoảng 8 ký hiệu không có chú giải.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. Trang "Trả lời câu hỏi trung tâm" (s06-01a) | **Chưa làm** | Vẫn là lỗ hổng lớn nhất của "Ý đồ". |
| 2. Lượt bấm và sửa số liệu ở s06-01 | **Làm một phần** | *Tốt:* tiêu đề ô phải đổi thành "Không phân cụm, đệm rỗng", nên giả thiết bộ đệm đã lộ ra. Chú thích grade có thêm dòng "(109 + 2 000)·4,1". Đã bỏ "2 khối" cạnh "trong bộ nhớ". *Chưa làm:* không có lượt bấm nào. "Kết luận" vẫn đứng trước hình. Ô phải vẫn thiếu chữ "khoảng" và thiếu đường cho trường hợp có đệm. Chưa ghi 106 = ⌈2 000/19⌉ và $n=20$. Ô "Nhiều điều kiện" vẫn chỉ có chữ, vẫn nằm dưới vạch 10 ms. Kết luận vẫn thiếu chỉ mục đảo. |
| 3. Làm lại bảng s06-02 | **Làm một phần, tiến rõ** | *Tốt:* "có đệm: 2" đã chuyển sang cột Chi phí; cột Giả thiết có thêm "chỉ điểm", "$64m<n_r$", "$m$ lớn". Hai dòng khoảng nay có chi phí riêng, nên ví dụ $m=8$ không còn đứng cạnh "$m\le6$". Đường kẻ đậm đã chạy hết bề ngang. *Chưa làm:* cột Chi phí vẫn trộn 6 kiểu đơn vị. Chưa có cột "Hỏng thì", chưa có chú giải, chưa có lượt bấm, chưa có chi phí lấy bản ghi khi phân cụm. *Mới phát sinh:* bỏ "$h_i+1$" và "một lá" làm đứt hai mối nối với s02-16 và s02-17. |
| 4. Dải "nhớ lại cách chạy" | **Chưa làm** | Đây là cách rẻ nhất để nâng "Hiểu trực quan". |
| 5. Cây quyết định, mã giả CHỌN-CẤU-TRÚC, chạy tay | **Chưa làm** | Mạch vẫn không có bước mã giả cùng chạy tay. |
| 6. Câu hỏi tự kiểm tra (s06-04) | **Chưa làm** | Trang giữ nguyên như bản trước. |
| 7. Bài 12.8 (s06-03) | **Làm một phần** | Đã sửa nhãn đúng như đề xuất: "**Bài tập 12.8.** … **Câu hỏi:** vì sao…" ✓. Chưa có gợi ý bằng số. |
| 8. Tài liệu (s06-06) | **Chưa làm** | Trang không đổi. |

**Nhận định chung.** Vòng này sửa tốt những chỗ chỉ cần chỉnh nội dung sẵn có: cột giả thiết, nhãn, tiêu đề, đường kẻ. Những đề xuất phải thêm trang hoặc thêm lượt bấm thì chưa làm. Cả mạch vẫn có **0 lượt bấm**, không có trang trả lời câu hỏi trung tâm, không có mã giả. Vì vậy "Hiểu trực quan thuật toán" và "Từ lý thuyết đến thuật toán" chưa nhích lên.

---

## Vấn đề còn lại theo trang

### lec12-s06-00
Không đổi, vẫn tốt. Có thể thêm "· mục tiêu 10 ms" vào phụ đề để hai mốc 10 ms và 44 ms xuất hiện ngay từ đầu.

### lec12-s06-01
1. **Tiêu đề nói "Vấn đề trung tâm" nhưng trang vào thẳng "Kết luận:".** Vấn đề không được phát biểu, cũng không có truy vấn ví dụ nào.
2. **Không có lượt bấm.** Trang này có 3 gạch kết luận, 5 cột, một đồ thị, một chú thích tràn khung và một ô chữ, tất cả hiện cùng lúc.
3. **Hai gạch kết luận dùng hai giả thiết bộ đệm khác nhau.** Gạch 1 chọn "B+-Tree **có đệm**". Gạch 2 ghi "$m\le6$", mà đó là ngưỡng khi **đệm rỗng** (tiêu đề ô phải nay đã ghi rõ, tốt). Nếu có đệm ba mức thì $(1+m)\cdot4{,}1\le44\iff m\le9$. Có hai cách sửa: ghi "$m\le6$ (đệm rỗng)" ngay trong gạch 2, hoặc vẽ thêm đường mảnh $(1+m)\cdot4{,}1$.
4. Ô phải nên đổi tên thành "**Khoảng**, không phân cụm, đệm rỗng". Nhãn "4 nút" nên thêm "gốc → lá; $m$ khóa trong một lá".
5. **Chú thích grade:**
   - Còn thiếu ba dòng nguồn gốc: "$n=20$: lá ≤ 19 khóa", "⌈2 000/19⌉ = 106 lá", "3 nút trong trên đường đi".
   - "$m=2\,000$" nên ghi rõ là giả định (20 % bản ghi).
   - Sinh viên tinh ý sẽ hỏi: s02-07 định nghĩa "khóa ở lá khác nhau", vậy grade lặp 2 000 lần thì sao? Cần một dòng nhỏ: "khóa thực là (grade, ID)".
6. **Ô "Nhiều điều kiện":** vẫn chỉ có chữ. Ô đặt dưới vạch 10 ms nên gợi ý "< 10 ms", trong khi đơn vị là phép so và phép AND. Con số "10 000" lệch với cận "$|L_1|+|L_2|-1$" = 9 999 ở bảng; nên ghi "≤ 9 999" hoặc "≈ 10 000".
7. "khoảng 52 ms" dưới cột băm không ghi nguồn. Nên thêm "(480 thùng liền, s03-10)".
8. Kết luận vẫn thiếu "từ khóa hiếm: chỉ mục đảo".

### lec12-s06-02
1. **Cột Chi phí có 7 dòng mà dùng 6 kiểu đơn vị:** khối, nút, công thức thời gian, phép so, AND, ms. Vì vậy bảng không trả lời được câu mà cả mạch đặt ra: dưới 10 ms hay không. Số liệu để quy hết về ms đã có sẵn trong các mạch trước (xem Đề xuất 3).
2. **Ký hiệu chưa chú giải:** $c$, 10, 32, "min", $q$, $b_i$, 64, $m$. Con số "5 khối" mất nguồn sau khi bỏ $h_i+1$.
3. Dòng khoảng không phân cụm mất chữ "một lá" (s02-17 có). Thiếu nó, sinh viên không hiểu vì sao công thức không có số hạng "lá cuối".
4. **Dòng khoảng phân cụm:**
   - Chỉ đếm nút chỉ mục, không đếm phần lấy bản ghi $t_S+b\,t_T$ (s02-17).
   - Không nói $m=8$ là "8 bản ghi của một sinh viên", trong khi đó chính là câu 2 ở s06-04. Mối nối hay nhất của mạch đang bị giấu.
5. Chưa có cột "Hỏng thì", dù s06-00 hứa nói về "giả thiết".
6. Tiêu đề cột ghi "Chi phí (`takes`)" nhưng dòng chỉ mục đảo không thuộc `takes`.
7. Hai giả thiết còn mơ hồ: "$m$ lớn" nên ghi "$m>6$, không phân cụm"; "nút trong vừa đệm" nên ghi "421 nút trong".
8. Không có lượt bấm.

### lec12-s06-04
Trang không đổi. Còn ba vấn đề:
- Câu 2 quá tắt.
- Không có lời giải theo lượt bấm, trong khi s02-12, s03-07, s04-03, s05-03 đều có.
- Câu 3 đọc thẳng được đáp án từ s05-00 và s06-02 (10 000 phép so so với 313 phép AND), nên không kiểm tra thêm được gì.

### lec12-s06-03
Nhãn đã đúng. Vẫn thiếu gợi ý bằng số về quy mô chi phí khi chèn. `takes` có 6 thuộc tính, tức $2^6-1=63$ tổ hợp.

### lec12-s06-05, lec12-s06-06
- s06-05 ổn.
- s06-06 không đổi: chưa nhóm tài liệu theo mạch, và vẫn lệch với danh sách "Đọc trước" ở s01-04 (ví dụ §15.3 so với §15.3.2–15.3.3; §14.1–14.3 so với §14.1–14.5).

---

## Kiểm trình tự NT-DSFA-14

Mạch tổng kết không có thuật toán mới. "Thuật toán" của mạch là **quy tắc chọn cấu trúc theo truy vấn**, nên đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Các bước bài toán, ví dụ và đánh giá vẫn cần có.

| Bước | Hiện có | Chỗ lệch |
|---|---|---|
| Bài toán | Chỉ có tiêu đề, ở s06-01 | Không chép lại câu hỏi s01-05. Trang mở bằng "Kết luận", tức **kết luận đứng trước bài toán**. |
| Ví dụ | Không có | Bốn truy vấn đã học (s01-10, $m=8$, grade) không được dùng làm ví dụ mở đầu. Ví dụ grade hiện ra mà không có lời dẫn. |
| Ứng dụng thực tế | Không có | Không nói rằng đây chính là việc bộ tối ưu truy vấn làm: ước lượng $m$ từ thống kê cột, rồi so chi phí. |
| Tính chất | Một phần: ngưỡng $m\le6$ trên đồ thị (s06-01) | Không có dòng suy ra ngưỡng. Ngưỡng tính với đệm rỗng nhưng gạch kết luận bên trên chọn "có đệm". |
| Ý tưởng | Có, ở s06-00 | Tốt. |
| Mã giả và chạy tay | **Không có** | Không có thủ tục có tên, không có hàm con, không chạy tay. **Cả mạch không có lượt bấm nào.** |
| Cài đặt | Không có | Thiếu các lưu ý: lấy $m$ từ thống kê; bộ đệm phải chứa đủ 421 nút; mỗi bảng chỉ có một chỉ mục phân cụm; khóa trùng thì phải ghép thêm ID. |
| Đánh giá | Một phần, ở s06-02 | Không cùng đơn vị. Thiếu bất biến (giả thiết nào giữ cho kết quả đúng), thiếu bộ nhớ, thiếu chi phí chèn. Tốt nhất và xấu nhất chỉ có ở dòng TRỘN và ở dấu "≤". |
| Cải tiến | Không có | Không chỉ sang heap cho bài toán "$k$ trong $q$" ở mạch 7, cũng không chỉ sang khóa ghép. |
| Bài tập cuối mạch | Có, ở s06-04 và s06-03 | Không có lời giải hay gợi ý theo lượt bấm. |

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. Gộp đề xuất 1 và 5 cũ thành hai trang: mã giả rồi chạy tay ngay sau

Cách gộp này đi đúng trình tự NT-DSFA-14, và trang chạy tay cũng chính là câu trả lời cho câu hỏi trung tâm.

**s06-01a: bài toán và mã giả.**
- Dòng đầu chép nguyên câu hỏi ở s01-05.
- Dòng thứ hai nêu ứng dụng: "Bộ tối ưu truy vấn của hệ CSDL làm đúng việc này."
- Bên trái là **cây quyết định**:
  - Gốc: "Mấy điều kiện?"
  - Một điều kiện, tra điểm: có bảng băm thì dùng băm (4,1 ms); không có thì dùng B+-Tree có đệm (8,2 ms).
  - Một điều kiện, khoảng: nếu phân cụm hoặc $m\le6$ thì dùng B+-Tree; nếu không thì quét (44 ms).
  - Nhiều điều kiện: ít giá trị thì dùng bitmap; nếu không thì TRỘN. Riêng từ khóa hiếm thì dùng chỉ mục đảo.
- Bên phải là mã giả `CHỌN-CẤU-TRÚC(Q)`, gọi ba hàm con có tên: `ƯỚC-LƯỢNG-M`, `CHI-PHÍ-CÂY(m)` $=(h_i+m)(t_S+t_T)$ và `CHI-PHÍ-QUÉT()` $=t_S+b_r t_T$.

**s06-01b: chạy tay, cũng là trả lời câu hỏi trung tâm.**
- Vẽ bốn làn ngang trên cùng một trục 0–50 ms, giống hình s01-04b. Mỗi lần đọc rời là một ô 4,1 ms. Có vạch đứt ở 10 ms và vạch liền ở 44 ms.
- Mỗi lượt bấm hiện một làn và tô đậm đường đi tương ứng trên cây:
  1. `ID = 76766`: băm, 1 ô, 4,1 ms ✓ (ghi chú: B+-Tree có đệm, 2 ô, 8,2 ms ✓).
  2. 8 bản ghi của một sinh viên: phân cụm thì 5 nút cộng 1 lần đọc liền. Không phân cụm thì $(4+8)\cdot4{,}1=49{,}2>44$, nên quét.
  3. Finance ∧ 80 000: AND hai hàng bit, đọc khối 3, 4,1 ms ✓. So với lọc sau: 8,2 ms (s01-09).
  4. `grade = 'A'`, $m=2\,000$: quét 44 ms ✗. Ô ghi chú: chỉ mục ≥ 8 646,9 ms.
- Ô cuối mỗi làn tô xanh nếu đạt 10 ms, đỏ nếu không đạt.

### Đề xuất 2. s06-01: thêm lượt bấm và sửa mâu thuẫn bộ đệm
1. ⟨bấm 1⟩ Chỉ hiện trục, vạch 10 ms, cột quét và vạch 44 ms.
2. ⟨bấm 2–5⟩ Lần lượt hiện bốn cột còn lại. Trên đỉnh mỗi cột ghi số lần đọc rời: 9; 5; 2; 1.
3. ⟨bấm 6⟩ Hiện đồ thị "Khoảng, không phân cụm, đệm rỗng", kèm đường mảnh nét đứt $(1+m)\cdot4{,}1$, nhãn "đệm ba mức: $m\le9$".
4. ⟨bấm 7⟩ Hiện chú thích grade, có đủ các dòng: $n=20$, lá ≤ 19 khóa, ⌈2 000/19⌉ = 106, khóa (grade, ID).
5. ⟨bấm 8⟩ Thay ô chữ "Nhiều điều kiện" bằng hai thanh ngang trên trục ms: "lọc sau, khối 1 và 3: 8,2 ms" và "giao trước (TRỘN hoặc AND trong bộ nhớ, ≈ 0 ms) rồi đọc khối 3: 4,1 ms".
6. ⟨bấm 9⟩ Bây giờ mới hiện các gạch kết luận, thêm "từ khóa hiếm: chỉ mục đảo".
7. Dưới hình thêm **dải sáu hình thu nhỏ** "nhớ lại cách chạy". Mỗi hình cắt lại từ hình gốc, kèm 5–8 chữ và mã trang:
   - nửa bị loại (s02-03);
   - đường gốc → lá (s02-09);
   - thùng và chuỗi tràn (s03-02);
   - hai con trỏ $i$, $j$ (s04-03);
   - hàng bit AND (s05-01);
   - danh sách đảo (s05-04).

### Đề xuất 3. s06-02: một cột ms, một cột "Hỏng thì", một dòng chú giải

Giữ cột Giả thiết như hiện nay vì đã tốt. Đổi cột Chi phí thành hai cột "Lần đọc" và "ms". Mọi số liệu dưới đây đều đã được dạy ở các mạch trước.

| Truy vấn | Cấu trúc | Lần đọc | ms | Giả thiết | Hỏng thì |
|---|---|---|---|---|---|
| điểm | B+-Tree | $h_i+1=5$; đệm: 2 | 20,5; 8,2 | 421 nút trong vừa đệm | đệm rỗng: 20,5 > 10 |
| điểm | băm | $1+c$ | 4,1 | băm đều; chỉ điểm | lệch: +4,1 ms mỗi thùng tràn; khoảng: 52 ms |
| khoảng, phân cụm ($m=8$) | B+-Tree | ≤ 5 nút + 1 lần đọc liền | ≈ 24,6; đệm: ≈ 12,3 | tệp xếp theo khóa | — |
| khoảng, không phân cụm | B+-Tree | $4+m$, một lá | $(4+m)\cdot4{,}1$ | $m\le6$ | $m=8$: 49,2; $m=2\,000$: ≥ 8 646,9 |
| nhiều điều kiện | TRỘN | 2 định vị + khối kết quả | 8,2 + … | tăng nghiêm ngặt | có trùng $[1,2,2,5]$: sai (s04-06) |
| ít giá trị | bitmap | 2 bitmap × 1 khối + khối kết quả | 8,2 + … | đánh số liền | nhiều giá trị: $(n_A+1)\,n_r$ bit |
| từ khóa | chỉ mục đảo | $q$ định vị + $\sum b_i$ khối | — | $64m<n_r$ | $m=5\,000$: 320 000 > 10 000 bit |
| khớp nhiều | quét | 1 + 400 khối liền | 44 | $m>6$, không phân cụm | — |

- **Dòng chú giải** dưới bảng: $h_i$ = 4 mức ($n=20$); $c$ là số thùng tràn; $10=\lceil(n-1)/2\rceil$; $w=32$ bit một từ máy; 64 bit một định danh; $m$ là số bản ghi khớp; $q$ là số từ khóa; $b_i$ là số khối của danh sách $i$.
- Dòng "khoảng, phân cụm" cho sinh viên thấy một điều bất ngờ đáng nói: kể cả có đệm, truy vấn 8 bản ghi vẫn có thể chạm khoảng 12 ms. Dòng này cũng lấp được ô "tốt nhất / xấu nhất" của bước đánh giá.
- Hiện bảng theo ba lượt bấm: một khóa; khoảng; nhiều điều kiện cùng quét.

### Đề xuất 4. s06-04: viết lại câu hỏi và thêm lời giải theo lượt bấm
- **Câu 1:** chọn bitmap. ⟨bấm⟩ Hỏng khi định danh không liên tiếp, hoặc khi thuộc tính có nhiều giá trị.
- **Câu 2**, viết lại: "`takes` xếp theo khóa chính, bắt đầu bằng ID. Lấy cả 8 bản ghi của một sinh viên thì dùng gì, tốn bao nhiêu? Nếu chỉ mục trên ID không phân cụm thì sao?"
  - ⟨bấm⟩ Phân cụm: ≤ 4 + ⌊8/10⌋ + 1 = 5 nút, chính là dòng $m=8$ trong bảng.
  - ⟨bấm⟩ Không phân cụm: 49,2 > 44, nên quét.
- **Câu 3**, sửa để kiểm được ý "giả thiết đổi thì lựa chọn đổi": "Hai danh sách 5 000 định danh trên `takes`: TRỘN hay bitmap? Nếu bảng có $10^6$ bản ghi và mỗi danh sách chỉ $10^3$ định danh thì sao?"
  - ⟨bấm⟩ Trường hợp đầu: 9 999 phép so so với 313 AND, chọn bitmap.
  - ⟨bấm⟩ Trường hợp sau: ⌈10⁶/32⌉ = 31 250 AND so với ≤ 1 999 phép so, lựa chọn đảo lại.

### Đề xuất 5. s06-03: gợi ý bằng số theo lượt bấm
- ⟨bấm⟩ Vẽ một thanh ngang "chèn 1 bản ghi vào `takes`" với ba mức:
  - không có chỉ mục: 1 lần ghi;
  - 6 chỉ mục đơn: ≤ 54 nút, khoảng 221 ms;
  - 63 chỉ mục tổ hợp: ≤ 567 nút, khoảng 2,3 s.
- Vạch 10 ms vẽ ngay bên cạnh để so.
- Ghi thêm: 63 × 421 nút trong không vừa bộ đệm.

### Đề xuất 6. s06-06
Nhóm các mục tài liệu theo mạch, và thống nhất với danh sách "Đọc trước" ở s01-04.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6 |

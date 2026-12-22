# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 8 trang (lec12-s06-00, lec12-s06-01, lec12-s06-01b, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-01, lec12-s06-01b, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-01b). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 6 "Tổng kết" (Bài 12)

Tôi đã đọc 8 ảnh trong `trang/` theo đúng thứ tự trình chiếu và lấy công thức chính xác từ `mach.md`. Sau đó tôi đối chiếu với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì (s01-04b, s01-07–s01-10, s02-16–s02-17b, s04-00b, s05-03b, s05-04).

**Bản này đổi gì so với vòng trước:**
- **lec12-s06-01:**
  - ô phải có tiêu đề mới "Khoảng, không phân cụm";
  - chú thích grade có thêm "⌈2 000/19⌉ = 106";
  - có thêm dải "nhớ lại cách chạy" gồm sáu hình con (bỏ nửa, gốc → lá, tính thùng, hai con trỏ, AND từng từ, danh sách tăng).
- **lec12-s06-01b:** dòng Finance đổi từ "giao trước 4,1 ✓" thành "giao trước: 3 khối, 12,3 ✗".
- **lec12-s06-02:** viết đủ $\min(\lvert L_1\rvert,\lvert L_2\rvert)$.
- **Không đổi:** s06-00, s06-04, s06-03, s06-05, s06-06. Chưa có trang mã giả.

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang lec12-s06-00 đến lec12-s06-06.*

### 1. Ý đồ của phần này

"Bảng đăng ký học có 400 khối, quét hết mất 44 ms. Hệ thống cần 100 lượt mỗi giây, nên mỗi truy vấn chỉ được 10 ms (nhãn vạch đứt ở s06-01). Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn (s06-00). Trước hết là biểu đồ so chi phí các cấu trúc cho một khóa, cho khoảng và cho nhiều điều kiện, kèm kết luận (s06-01). Sau đó mỗi truy vấn mẫu được gán một cấu trúc và kiểm có dưới 10 ms không (s06-01b). Cuối cùng là bảng chi phí kèm giả thiết (s06-02), rồi câu hỏi và bài tập."

Những chỗ tôi (sinh viên) vướng:

- **Hai tiêu chí bị trộn.** s06-00 và Kết luận ở s06-01 nói về "**thắng quét**" (ngưỡng $m\le6$). s06-01b lại hỏi "**dưới 10 ms**". Trên đồ thị khoảng, đường chỉ mục bắt đầu ở 16,4 ms khi $m=0$, tức là đã trên 10 ms. Vậy "chỉ mục khi $m\le6$" nghĩa là rẻ hơn quét, chứ không phải đạt mục tiêu. Trang không nói rõ điều này. → *không rút ra được từ trang chiếu (lec12-s06-01, lec12-s06-01b).*
- **Mỗi dòng chạy trên bảng nào.** s06-00 nói "trên 400 khối của bảng đăng ký học". Nhưng hai dòng "El Said tới Kim" (quét 4 khối) và "Finance, lương 80 000" chạy trên bảng giảng viên 4 khối, mà s06-01b không ghi điều đó. → *không rút ra được (lec12-s06-01b).*
- **Dòng Finance mâu thuẫn với dòng El Said.** Bảng giảng viên chỉ có 4 khối. Dòng El Said cho thấy quét bảng này mất 4,4 ms ✓. Vậy tại sao dòng Finance lại chọn "giao trước" để rồi tốn 12,3 ms ✗? Nếu "Chọn" là phương án tốt nhất thì ở đây phải là quét 4,4 ✓. Nếu không phải tốt nhất thì trang cần nói ✗ là do chọn sai. → *không rút ra được (lec12-s06-01b), và dễ dẫn tới bài học sai.*
- **Vì sao dòng 1 chọn băm, dòng 4 chọn B+-Tree.** Cả hai đều là truy vấn một khóa. → *không rút ra được (lec12-s06-01b).*
- **Nhiều điều kiện thì chọn gì.** Kết luận ở s06-01 vẫn chỉ nói về một khóa và khoảng.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (chỉ từ mặt trang) | Vì sao giải được; khác cách trước ở đâu |
|---|---|---|---|
| Quét | Định vị một lần rồi đọc liền mọi khối. | "1 định vị + 400 khối", cột 4 + 40 (s06-01) ✓ | Mốc 44 ms. Thắng khi khớp nhiều hoặc bảng nhỏ (s06-01b, dòng El Said) ✓ |
| Tìm nhị phân | Mỗi lần đọc bỏ một nửa tệp đã xếp. | Hình con "bỏ nửa" (dãy 8 ô, nửa trái gạch) cộng "9 lần" ✓ **mới kể được** | Ít khối hơn quét, nhưng mỗi khối một lần định vị nên vẫn 36,9 ms ✓ |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá rồi đọc bản ghi. | Hình con "gốc → lá", "5 lần" ✓ | Ít lần định vị hơn tìm nhị phân, nhưng 20,5 ms vẫn trên 10 ms ✓ |
| B+-Tree có đệm | Các mức trên nằm sẵn trong bộ nhớ. | "đệm ba mức", "2 lần", 8,2 ✓. Cột này không có hình con, nên mức nào ở đệm thì phải nhớ lại từ s02-17b. | Lần đầu xuống dưới 10 ms ✓ |
| Băm | Tính ra thùng chứa khóa. | Hình con "h(v) → thùng", "1 lần" ✓. Nhãn "khoảng 52 ms, 480 thùng liền" nằm lơ lửng ở độ cao khoảng 20 ms trên trục, trong khi giá trị là 52 ms → *không rút ra được nhãn này thuộc cột nào (s06-01)*. | Nhanh nhất, nhưng chỉ dùng được cho truy vấn điểm. |
| B+-Tree cho khoảng | Xuống lá đầu, rồi mỗi bản ghi khớp tốn một lần đọc rời. | Đồ thị $(4+m)\cdot4{,}1$, giao với quét ở 6/7 ✓. Bước "đi dọc chuỗi lá" không có hình con. Hình con "hai con trỏ" lại nằm ngay dưới đồ thị khoảng nên dễ bị hiểu là của khoảng → *không rút ra được (s06-01)*. | Thắng quét khi $m\le6$ ✓. Đạt 10 ms hay không: xem mục 1. |
| Giao trước | Giao hai tập định danh rồi chỉ đọc khối chứa kết quả. | "3 khối, 12,3" ✓ (3 · 4,1). Nhưng 3 khối gồm những gì (đọc $L_1$, $L_2$, khối 3) thì *không rút ra được (s06-01b)*. Giao bằng TRỘN hay bitmap: *không rút ra được*. | Mâu thuẫn với quét 4,4 (mục 1). |
| TRỘN | Hai con trỏ đi trên hai danh sách tăng. | Hình con "hai con trỏ" cộng "10 000 phép so" ✓ (đặt sai chỗ, xem trên). Quy tắc nhích con trỏ nhỏ hơn: *không rút ra được*, nhưng chấp nhận được với một trang nhắc lại. | — |
| Bitmap | AND từng từ máy của hai hàng bit. | Hình con "AND từng từ" cộng "313 AND" ✓. Số 32 trong 313 = ⌈10 000/32⌉: *không rút ra được (s06-02)*. | Ít phép hơn TRỘN khi danh sách dài ✓ |
| Chỉ mục đảo | Mỗi từ khóa một danh sách định danh tăng. | Hình con "danh sách tăng" (1, 3, 7, 9) không ghi tên cấu trúc. Ô "Nhiều điều kiện" không nhắc chỉ mục đảo. Ý nghĩa của $q$, $b_i$ và số 64: *không rút ra được (s06-01, s06-02)*. | Khác bitmap ở đâu: *không rút ra được*. |
| **Quy tắc chọn cấu trúc** (thuật toán của mạch) | Ước lượng chi phí từng ứng viên, chọn rẻ nhất, rồi so với 10 ms. | Chỉ ghép được nhánh một khóa và nhánh khoảng. Thứ tự xét, nhánh nhiều điều kiện, và việc so với quét trên bảng nhỏ: *không rút ra được (s06-01, s06-01b)*. | — |

### 3. Từng công thức

- **Cột "định vị + truyền"** (s06-01): kể được ✓.
- **$(4+m)\cdot4{,}1$ và $(4+m)(t_S+t_T)$** (s06-01, s06-02): 4 nút từ gốc tới lá, cộng $m$ lần đọc rời; so với 44 ms ra ngưỡng 6/7 ✓. Phần còn thiếu:
  - $h_i=4$ lấy từ đâu: kể được nhờ s02-16.
  - Khi có đệm thì ngưỡng là $(1+m)\cdot4{,}1\le44\iff m\le9$. Trang không nói điều này, nên câu 2 ở s06-04 thành mơ hồ (xem dưới).
- **Chú thích grade** (s06-01):
  - "⌈2 000/19⌉ = 106", "109 = 3 + 106" ✓ kể được;
  - thứ tự dòng bị ngược: "n = 20: lá ≤ 19" đứng **sau** chỗ dùng số 19;
  - $m=2\,000$ lấy từ đâu: *không rút ra được (s06-01)*.
- **$1+c=1$ khối** (s06-02): $c$ là gì: *không rút ra được*.
- **$\le4+\lfloor8/10\rfloor+1=5$ nút, $m=8$** (s06-02):
  - kể được nhờ s02-17, nhưng trang không ghi $10=\lceil(n-1)/2\rceil$;
  - phần lấy bản ghi ($t_S+b\,t_T$) không có;
  - đơn vị "nút" không đổi được ra ms để so với 10 ms → *không rút ra được (s06-02)*.
- **$\min(\lvert L_1\rvert,\lvert L_2\rvert)$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$** (s06-02): nay đọc được là khoảng số phép so ✓. Đơn vị "phép so" vẫn chưa ghi.
- **$\lceil10\,000/32\rceil=313$ AND**: 32 là số bit một từ máy: *không rút ra được trên trang*. s05-03b có dạy, nhưng s06-02 không nhắc.
- **$q\,t_S+\sum_ib_i\,t_T$, $64m<n_r$**: $q$, $b_i$, 64: *không rút ra được (s06-02)*.
- **12,3 ms dòng Finance** (s06-01b): kể được là 3 · 4,1 ✓. Thành phần của 3 lần đọc thì không (xem trên).
- **$2h_i+1$, 9 nút** (s06-03): kể được ✓.

**Kết luận phần kể lại.** Dải "nhớ lại cách chạy" giúp sinh viên kể lại được bước chạy của tìm nhị phân, B+-Tree, băm và bitmap. Đây là bước tiến thật. Vẫn còn bốn lỗ hổng chặn việc kể lại:
1. Hai tiêu chí "thắng quét" và "đạt 10 ms" bị trộn.
2. Dòng Finance mâu thuẫn với dòng El Said.
3. Không có quy tắc chọn ở dạng thuật toán.
4. Khoảng 6 ký hiệu ở s06-02 chưa có chú giải.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. s06-01b: cột Bảng, cột Vì sao, tên thật của "giao trước", thêm dòng | **Làm rất ít** | Chỉ sửa số dòng Finance (12,3 ✗). Số mới khớp cách tính ở s04-00b ✓. Nhưng vì không có cột Bảng và cột Vì sao, chính dòng này lại sinh ra mâu thuẫn với quét 4,4. Vẫn chưa có tên "bitmap AND / TRỘN", chưa có dòng chỉ mục đảo, chưa có dòng khoảng thắng quét trên `takes`. |
| 2. Mã giả `CHỌN-CẤU-TRÚC` và cây quyết định | **Chưa làm** | Vẫn là lỗ hổng lớn nhất. |
| 3. s06-01: hoàn tất biểu đồ | **Làm một phần, khá tốt** | *Đã làm:*<br>• tiêu đề "Khoảng" ✓<br>• ⌈2 000/19⌉ ✓<br>• dải "nhớ lại cách chạy" ✓, đúng hướng và gọn<br>*Chưa làm:*<br>• cột ma 52 ms; nhãn vẫn lơ lửng và đặt sai độ cao<br>• "10 000" chưa đổi thành ≤ 9 999<br>• Kết luận chưa có nhánh nhiều điều kiện<br>• chưa nói $m=2\,000$ lấy từ đâu<br>*Lỗi mới:* hình con "hai con trỏ" đặt dưới đồ thị khoảng; "danh sách tăng" không có tên cấu trúc. |
| 4. s06-02: cột ms, cột "Hỏng thì", chú giải | **Làm rất ít** | Chỉ viết đủ $\min$ ✓. Chưa có chú giải, cột ms, "≤ 111 nút", "$m>6$, không phân cụm". |
| 5. s06-04: viết lại đề câu 2, ghi kết quả đã dùng, thêm biến thể | **Chưa làm** | Trang không đổi. |
| 6. s06-03: gợi ý bằng số | **Chưa làm** | Trang không đổi. |
| s06-00: thêm "mục tiêu 10 ms" vào phụ đề | **Chưa làm** | — |

**Nhận định chung.** Vòng này sửa đúng một lỗi số (Finance 4,1 → 12,3) và thêm một lớp trực quan có giá trị (dải "nhớ lại cách chạy"). Nhưng chưa động vào ba việc lớn: lý do trên s06-01b, mã giả, chú giải s06-02. Việc sửa số Finance còn làm lộ rõ hơn chỗ thiếu cột Bảng: giờ trên trang có một dòng ✗ mà chính trang có cách rẻ hơn (quét 4,4 ✓).

---

## Vấn đề còn lại theo trang

### lec12-s06-00
- Câu chủ đề chỉ nói "thắng quét". Nên viết: "Trên bảng đăng ký học 400 khối, chỉ mục chỉ thắng quét khi giả thiết của nó đúng; **và chỉ đạt 10 ms khi kết quả nằm trong ≤ 2 lần đọc rời**."
- Phụ đề nên có thêm "· mục tiêu 10 ms".

### lec12-s06-01
1. **Nhãn "khoảng 52 ms, 480 thùng liền"** đặt ở độ cao khoảng 20 ms trên một trục có chia vạch ms, nên mắt đọc ra 20 chứ không phải 52. Cần thay bằng **cột ma nét đứt** cao 52 ms ngay cạnh cột băm, nhãn "băm cho khoảng: 4 + 48", đỉnh vượt vạch 44 ms.
2. **Dải "nhớ lại cách chạy":**
   - dời "hai con trỏ" sang dưới ô "Nhiều điều kiện", ghi "TRỘN: hai con trỏ";
   - ghi tên dưới "danh sách tăng": "chỉ mục đảo: danh sách tăng";
   - dưới đồ thị khoảng thêm một hình con: một lá viền đậm, rồi mũi tên dọc chuỗi ba lá, nhãn "xuống lá đầu, đi dọc chuỗi lá";
   - dưới cột "B+-Tree có bộ đệm" thêm hình con: ba mức trên trong khung tím nét đứt, nhãn "≤ 111 nút trong ở đệm".
3. **Kết luận:**
   - tách hai ý: "rẻ hơn quét: $m\le6$" và "**dưới 10 ms: chỉ điểm (băm 4,1; B+-Tree có đệm 8,2)**";
   - thêm nhánh thứ ba: "nhiều điều kiện: giao định danh trước (bitmap khi ít giá trị, TRỘN khi danh sách ngắn) rồi đọc khối".
4. **Đồ thị khoảng:** thêm đường thứ hai, nét mảnh, cho trường hợp đệm ba mức: $(1+m)\cdot4{,}1$, giao quét ở $m=9$ (41 ms; $m=10$: 45,1 ms). Như vậy Kết luận "(đệm rỗng)" có hình đối chứng, và câu 2 ở s06-04 có cơ sở.
5. **Chú thích grade:**
   - đưa "n = 20: lá ≤ 19" lên trước dòng ⌈2 000/19⌉;
   - thêm nguồn của $m$: "$m=2\,000$: 20 % của 10 000 bản ghi (giả định)".
6. "TRỘN: 10 000 phép so" → "≤ 9 999 phép so" (khớp s05-03b và s06-04).
7. **Mật độ:** trang có khoảng 45 nhãn. Nếu đã thêm các thứ trên thì nên bỏ bớt dòng "khóa (grade, con trỏ)" và chữ "(109 + 2 000)·4,1", chỉ giữ kết quả "≥ 8 646,9 ms".

### lec12-s06-01b
1. **Mâu thuẫn Finance.** Phải chọn một trong hai cách:
   - (a) ghi "Bảng: giảng viên, 4 khối", ứng viên "giao trước 12,3 · quét 4,4", **chọn quét ✓**, lý do "bảng nhỏ";
   - (b) chuyển truy vấn nhiều điều kiện sang `takes`.

   Cách (a) tốt hơn: dòng này cùng dòng El Said minh họa thẳng câu ở s06-00.
2. **Thiếu cột "Bảng" và cột "Vì sao (giả thiết)".** Thiếu hai cột này thì ✓/✗ chỉ là con số, không thành bài học.
3. **Dòng 1 và dòng 4** cùng loại truy vấn mà chọn khác nhau, không có lý do. Nên ghi dòng 1 "`takes`, có băm trên ID" và dòng 4 "`takes`, chỉ có B+-Tree (cần cả khoảng)".
4. **Dòng grade ✗ chưa dạy được gì thêm.** Nên thêm lý do: "kết quả 2 000 bản ghi ≥ 80 khối: kể cả chỉ mục phân cụm cũng ≥ $t_S+80\,t_T=12$ ms > 10". Đây là một **tính chất của bài toán** (cận dưới theo kích thước kết quả) mà cả mạch còn thiếu.
5. **Thiếu dòng khoảng trên `takes`** (ví dụ $m=5$: chỉ mục 36,9 < 44 nhưng ✗ với 10 ms). Dòng này cho thấy hai tiêu chí khác nhau.
6. **Thiếu dòng từ khóa / chỉ mục đảo** (s01-10: "2 trong 3 từ khóa").
7. **Trực quan:** trang hiện chỉ là bảng số. Xem Đề xuất 1.
8. **"giao trước: 3 khối"** nên ghi "đọc $L_1$, $L_2$, khối 3".

### lec12-s06-02
1. Thêm một dòng chú giải dưới bảng:
   - $c$: số thùng tràn;
   - $10=\lceil(n-1)/2\rceil$, $n=20$;
   - 32: số bit một từ máy;
   - 64: số bit một định danh;
   - $q$: số từ khóa; $b_i$: số khối danh sách $i$;
   - $m$: số bản ghi khớp.
2. Thêm cột **ms**: 20,5/8,2; 4,1; (phân cụm) 20,5 + lấy bản ghi; $(4+m)\cdot4{,}1$; "trong bộ nhớ" cho TRỘN/bitmap; 44.
3. Ghi rõ đơn vị: "phép so" sau dòng TRỘN.
4. Sửa giả thiết:
   - "nút trong vừa đệm" → "≤ 111 nút trong vừa đệm";
   - "$m>6$" → "$m>6$, không phân cụm, đệm rỗng".
5. Dòng phân cụm: thêm "+ $t_S+b\,t_T$ lấy bản ghi; $m=8$: một sinh viên".

### lec12-s06-04
1. **Câu 2 mơ hồ, và lời giải chỉ đúng khi đệm rỗng.** Đệm rỗng: $(4+8)\cdot4{,}1=49{,}2>44$, nên quét. Nhưng chính s06-01 khuyên dùng B+-Tree có đệm, và khi có đệm thì $(1+8)\cdot4{,}1=36{,}9<44$, tức chỉ mục thắng. Đề phải ghi rõ "chỉ mục không phân cụm, **đệm rỗng**". Tốt hơn nữa là hỏi cả hai trường hợp.
2. Lời giải chưa "nêu kết quả đã dùng" như đề yêu cầu. Nên ghi kèm mã trang, ví dụ "s02-17: $(4+m)\cdot4{,}1\le44\iff m\le6$".
3. Câu 3 nên thêm biến thể $n_r=10^6$, mỗi danh sách $10^3$: bitmap tốn 31 250 AND, TRỘN chỉ ≤ 1 999 phép so, nên lựa chọn đảo lại.
4. Lời giải câu 2 "phân cụm: 5 nút" nên đổi ra ms để so với 10 ms.

### lec12-s06-03
Thêm một lượt bấm gợi ý: "`takes` 6 thuộc tính, 63 tổ hợp; chèn 1 bản ghi ≤ 63 · 9 = 567 lần ghi nút ≈ 2,3 s, so với mục tiêu 10 ms".

### lec12-s06-05, lec12-s06-06
Ổn.

---

## Kiểm trình tự NT-DSFA-14

"Thuật toán" của mạch này là **quy tắc chọn cấu trúc theo truy vấn**, ở dạng thuật toán phụ (vòng rút gọn: ý tưởng, mã giả, độ phức tạp). Dù rút gọn, mạch vẫn cần có bài toán, ví dụ, đánh giá và bài tập.

| Bước | Hiện có | Chỗ lệch |
|---|---|---|
| Bài toán | Câu hỏi "mỗi truy vấn có dưới 10 ms không?" (s06-01b) | **Đứng sau Kết luận ở s06-01**: lời giải đến trước câu hỏi. Câu hỏi gốc s01-05 không được nhắc lại. Hai tiêu chí "thắng quét" và "≤ 10 ms" không được tách. |
| Ví dụ | 5 truy vấn (s06-01b) | Thiếu cột Bảng; dòng Finance mâu thuẫn; thiếu truy vấn khoảng trên `takes` và truy vấn từ khóa. |
| Ứng dụng thực tế | Không có | Không nói đây là việc của **bộ tối ưu truy vấn**: ước lượng $m$ từ thống kê cột, tính chi phí từng phương án, chọn rẻ nhất. |
| Tính chất | Ngưỡng $m\le6$ (s06-01) | Thiếu cận dưới theo kích thước kết quả ($t_S+\lceil m/f_r\rceil t_T$) để giải thích vì sao grade ✗ với mọi cấu trúc. Thiếu ngưỡng khi có đệm ($m\le9$). |
| Ý tưởng | s06-00 | Tốt, nhưng chỉ nói về thắng quét. |
| Mã giả, chạy tay | Có chạy tay (s06-01b, theo lượt bấm) | **Không có mã giả** đứng trước chạy tay. Không có hàm con có tên. Lượt bấm không tô bước quyết định nào. |
| Cài đặt | Không có | Thiếu các lưu ý: $m$ lấy từ thống kê; ≤ 111 nút trong phải ở đệm; mỗi bảng chỉ một chỉ mục phân cụm; bảng nhỏ thì quét. |
| Đánh giá | s06-02 | Đơn vị lẫn lộn (khối, nút, phép so, AND, ms). Thiếu bộ nhớ (bitmap $(n_A+1)n_r$ bit), thiếu chi phí chèn. Tốt nhất / xấu nhất chỉ có ở dòng TRỘN. |
| Cải tiến | Không có | Có thể nêu: giữ đệm (ngưỡng từ 6 lên 9); chỉ mục phân cụm cho truy vấn khoảng; đổi $n_r$ thì đổi lựa chọn (biến thể câu 3, s06-04). |
| Bài tập | s06-04, s06-03 | s06-04 câu 2 mơ hồ. s06-03 chưa có gợi ý. |

**Thứ tự nên đổi:** s06-00 → s06-01b **dạng câu hỏi** (chỉ cột Truy vấn và Bảng) → s06-01 (bằng chứng chi phí) → **trang mã giả mới** → s06-01b **dạng lời giải** (mỗi lượt bấm một dòng, có thanh ms) → s06-02 → s06-04 → s06-03 → s06-05 → s06-06.

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. Làm lại s06-01b thành bảng "ứng viên – chọn – vì sao" có thanh ms

Khung câu hỏi ghi: "Bảng 400 khối, 100 truy vấn mỗi giây (s01-05). Với mỗi truy vấn: phương án nào rẻ nhất, và có dưới 10 ms không?"

Mỗi lượt bấm hiện một dòng:

| Truy vấn | Bảng | Ứng viên (ms) | Chọn | Vì sao | ≤ 10 |
|---|---|---|---|---|---|
| ID = 76766 | `takes` 400 khối, có băm | băm 4,1 · quét 44 | băm | một khóa, băm đều | ✓ |
| ID = v (cùng chỉ mục cho khoảng) | `takes`, chỉ B+-Tree | B+-Tree đệm 8,2 · quét 44 | B+-Tree | ≤ 111 nút trong ở đệm | ✓ |
| ID trong khoảng, $m=5$ | `takes` | $(4+5)\cdot4{,}1=36{,}9$ · quét 44 | B+-Tree | $m\le6$: thắng quét | ✗ |
| El Said tới Kim | giảng viên 4 khối | B+-Tree ≥ 20,5 · quét 4,4 | quét | bảng nhỏ | ✓ |
| Finance ∧ 80 000 | giảng viên 4 khối | giao trước 12,3 · quét 4,4 | quét | bảng nhỏ; giao trước có lợi khi bảng lớn | ✓ |
| grade = 'A' | `takes` | chỉ mục ≥ 8 646,9 · quét 44 | quét | $m=2\,000>6$; kết quả ≥ 80 khối nên mọi cách ≥ 12 ms | ✗ |

**Hình cho cột Ứng viên.** Mỗi dòng có hai thanh ngang mảnh trên cùng thang 0–50 ms: thanh trên là phương án chỉ mục, thanh dưới là quét. Hai vạch dọc: nét đứt ở 10 ms, nét liền ở 44 ms. Thanh được chọn viền đậm. Thanh vượt 10 ms tô đỏ nhạt ở phần vượt. Riêng dòng grade, thanh chỉ mục có mũi tên chạy ra ngoài khung, nhãn "≥ 8 646,9".

**Dòng chốt dưới bảng:** "Rẻ hơn quét chưa đủ: chỉ truy vấn điểm có đệm mới dưới 10 ms."

### Đề xuất 2. Trang mới s06-01c: mã giả `CHỌN-CẤU-TRÚC` dựa trên chi phí

Đây là việc bộ tối ưu truy vấn của hệ CSDL làm cho mỗi truy vấn. Mã giả:

```
CHỌN-CẤU-TRÚC(Q, R)
  m ← ƯỚC-LƯỢNG-M(Q, R)                 ▷ thống kê cột
  ứng viên ← {QUÉT} ∪ {chỉ mục I trên R dùng được cho Q}
  c* ← ứng viên có CHI-PHÍ(c, m) nhỏ nhất
  trả c*, và CHI-PHÍ(c*, m) ≤ 10 ms ?
CHI-PHÍ(c, m)                           ▷ mỗi lần đọc rời t_S + t_T = 4,1 ms
  QUÉT:                    t_S + b_r·t_T
  BĂM (A = v):             (1 + c)(t_S + t_T)
  B+-TREE, k mức ở đệm:    (h_i − k + m)(t_S + t_T)   ▷ không phân cụm
  GIAO(φ₁, φ₂):            đọc 2 danh sách/bitmap + số khối của phần giao
```

Bên trái mã giả đặt một cây nhỏ gồm ba nhánh (một khóa / khoảng / nhiều điều kiện). Mỗi lá ghi ms. Bên phải ghi "Bước 4 tách hai câu hỏi: rẻ nhất, và có đạt mục tiêu không."

Lượt bấm cuối là phần chạy tay dòng Finance: ứng viên {quét 4,4; giao 12,3} → quét ✓. Trang s06-01b ở Đề xuất 1 khi đó trở thành phần chạy tay đầy đủ, đặt ngay sau mã giả.

### Đề xuất 3. s06-01: sửa các chỗ còn lại
- Cột ma 52 ms cho băm khi hỏi khoảng.
- Dời hình con "hai con trỏ" và ghi tên cấu trúc dưới mỗi hình con.
- Thêm hình con "đi dọc chuỗi lá" và hình con "đệm ba mức".
- Thêm đường $(1+m)\cdot4{,}1$ (ngưỡng 9).
- Kết luận tách hai tiêu chí và thêm nhánh nhiều điều kiện.
- Sửa "10 000" thành "≤ 9 999".
- Ghi nguồn của $m=2\,000$.

### Đề xuất 4. s06-02: chú giải, cột ms, giả thiết đầy đủ
Làm theo mục 1–5 ở phần lec12-s06-02 bên trên.

### Đề xuất 5. s06-04 và s06-03
- s06-04: ghi rõ "đệm rỗng / có đệm" ở câu 2; ghi kết quả đã dùng kèm mã trang; thêm biến thể $n_r=10^6$.
- s06-03: thêm gợi ý bằng số (567 lần ghi nút, khoảng 2,3 s).

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

**Lý do điểm thay đổi so với vòng trước:**
- **Hiểu trực quan thuật toán tăng 0,5:** dải "nhớ lại cách chạy" giúp sinh viên kể lại được bước chạy.
- **Ý đồ của mạch và Mạch dẫn dắt giảm 0,5:**
  - dòng Finance mới (12,3 ✗) mâu thuẫn với dòng El Said (quét 4,4 ✓) trên cùng bảng 4 khối;
  - tiêu chí "thắng quét" bị trộn với tiêu chí "≤ 10 ms", nên sinh viên không tự kể lại được ý đồ một cách nhất quán.

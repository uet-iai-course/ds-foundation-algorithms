# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 8 trang (lec12-s06-00, lec12-s06-01, lec12-s06-01b, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc lần lượt 8 ảnh trong `trang/` và lấy công thức chính xác từ `mach.md`. Sau đó tôi đối chiếu với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học những gì trước phần này.

So với vòng trước có bốn thay đổi lớn:
- Bảng truy vấn được tách sang một trang riêng, lec12-s06-01b.
- Dòng "El Said tới Kim" được sửa thành "quét 4 khối, 4,4 ms".
- Có thêm cột ✓/✗ cho mốc 10 ms.
- Đã có lượt bấm ở bốn trang: s06-01 có 7 lớp hình và dòng Kết luận hiện ở lượt 7; s06-01b có 5 lượt; s06-02 có 3 lượt; s06-04 có 3 lượt.

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang lec12-s06-00 đến lec12-s06-06.*

### 1. Ý đồ của phần này

"Bảng đăng ký học `takes` có 400 khối, quét hết một lượt mất 44 ms. Hệ thống phải chạy 100 lượt mỗi giây, nên mỗi truy vấn chỉ được 10 ms. Tôi biết điều này từ nhãn vạch đứt '10 ms: 100 lượt/giây' ở s06-01. Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn (s06-00). Đầu tiên là biểu đồ so chi phí các cấu trúc cho một khóa và cho khoảng, kèm kết luận (s06-01). Sau đó, với từng truy vấn mẫu, phần này chọn một cấu trúc và kiểm có dưới 10 ms không (s06-01b). Cuối cùng là bảng chi phí kèm giả thiết (s06-02), câu hỏi tự kiểm tra và bài tập."

Những chỗ sinh viên chưa kể lại được:

- **Mỗi dòng ở s06-01b chạy trên bảng nào.** Chỉ dòng 4 và dòng 5 ghi "`takes`:". Hai dòng "El Said tới Kim" và "Finance, lương 80 000" chạy trên bảng giảng viên 4 khối (s01-09, s02-09), nhưng trang không nói ra. Trong khi đó s06-00 nói "trên 400 khối của bảng đăng ký học". → *không rút ra được từ trang chiếu (lec12-s06-01b).*
- **Vì sao "El Said tới Kim" lại chọn quét.** s01-10 đã gán truy vấn này cho B+-Tree. s06-01b chỉ ghi "quét 4 khối ✓" mà không có lý do (bảng nhỏ nên quét rẻ hơn). Đây lẽ ra là ví dụ rõ nhất cho câu ở s06-00. → *không rút ra được (lec12-s06-01b).*
- **Vì sao dòng 1 chọn băm còn dòng 4 chọn B+-Tree.** Cả hai đều là truy vấn một khóa. → *không rút ra được (lec12-s06-01b).*
- **Nhiều điều kiện thì chọn gì.** Dòng Kết luận ở s06-01 chỉ nói về một khóa và khoảng, bỏ ngỏ loại truy vấn thứ ba của câu hỏi s01-05.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (chỉ từ mặt trang) | Vì sao giải được; khác cách trước ở đâu |
|---|---|---|---|
| Quét | Định vị một lần rồi đọc liền cả bảng. | "quét: 1 định vị + 400 khối", cột 4 + 40 (s06-01). Kể được ✓ | Chi phí cố định 44 ms, dùng làm mốc. Dùng khi khớp nhiều, $m>6$ (s06-02) và khi bảng nhỏ (s06-01b). |
| Tìm nhị phân | Mỗi lần đọc bỏ một nửa tệp đã xếp. | Chỉ đọc được "9 lần" và 36 + 0,9. Bước "đọc khối giữa, bỏ nửa" *không rút ra được (s06-01)*. | Ít khối hơn quét nhưng mỗi khối một lần định vị, nên vẫn 36,9 ms. |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá rồi đọc bản ghi. | "5 lần", $h_i+1=5$ (s06-01, s06-02) ✓. Ở mỗi nút chọn con nào thì *không rút ra được*. | Ít lần định vị hơn tìm nhị phân, nhưng 20,5 ms vẫn quá 10 ms. |
| B+-Tree có đệm | Các mức trên nằm sẵn trong bộ nhớ. | "đệm ba mức", "có đệm: 2", 8,2 ms ✓. | Cấu trúc đầu tiên xuống dưới 10 ms. |
| Băm | Tính thẳng ra thùng chứa khóa. | "1 lần", 4,1 ms, "chỉ điểm" ✓. Băm cho khoảng thì 52 ms, 480 thùng liền: nhãn này nằm lơ lửng giữa hình, không gắn với cột nào. $c$ là gì thì *không rút ra được (s06-02)*. | Nhanh nhất, nhưng mất thứ tự khóa. |
| B+-Tree cho khoảng | Xuống lá đầu, đi dọc chuỗi lá, mỗi bản ghi một lần đọc rời. | Đồ thị bên phải: 4 nút cộng $m$ lần đọc rời, ngưỡng 6 hoặc 7 ✓. Ca phân cụm: số 10 trong $\lfloor 8/10\rfloor$ và phần đọc bản ghi *không rút ra được (s06-02)*. | Thắng quét khi $m\le 6$. Khác băm vì giữ được thứ tự khóa. |
| "Giao trước" | Giao tập định danh rồi chỉ đọc khối chứa kết quả. | Chỉ có "giao trước, 4,1" (s06-01b). Giao bằng gì, và vì sao chỉ 1 lần đọc, *không rút ra được*. | — |
| TRỘN | Hai con trỏ đi trên hai danh sách đã xếp. | "10 000 phép so" (s06-01), "min tới $\lvert L_1\rvert+\lvert L_2\rvert-1$" (s06-02). Cách chạy *không rút ra được*. | — |
| Bitmap | AND từng từ máy của hai hàng bit. | "313 AND", "chưa kể đọc bản ghi". Số 32 *không rút ra được*. | Ít phép hơn TRỘN khi danh sách dài. |
| Chỉ mục đảo | Mỗi từ khóa một danh sách định danh. | Chỉ có một dòng ở s06-02. $q$, $b_i$, 64 *không rút ra được*. Không có ở s06-01 và s06-01b. | Khác bitmap ở đâu: *không rút ra được*. |
| **Quy tắc chọn cấu trúc** (thuật toán của mạch này) | Từ loại truy vấn và $m$ suy ra cấu trúc. | Ghép được từ dòng Kết luận (s06-01) và cột Giả thiết (s06-02). Nhánh nhiều điều kiện, và thứ tự xét các câu hỏi, *không rút ra được*. | — |

### 3. Từng công thức

- **Cột "định vị + truyền"** (s06-01): 4 + 40, 36 + 0,9 … Mỗi cột tách phần định vị và phần truyền. Kể được ✓.
- **$(4+m)\cdot4{,}1$ và $(4+m)(t_S+t_T)$** (s06-01, s06-02): 4 nút từ gốc tới một lá, cộng $m$ lần đọc bản ghi rời, mỗi lần 4,1 ms. Đem so với 44 ms thì ra ngưỡng: $m=6$ cho 41 ms, $m=7$ cho 45,1 ms. Kể được ✓.
- **$(4+8)\cdot4{,}1>44$** (s06-04): kể được ✓.
- **$h_i+1=5$; có đệm: 2** (s06-02): kể được ✓.
- **$t_S+400\,t_T=44$ ms** (s06-02): kể được ✓.
- **$2h_i+1$, $h_i=4$, 9 nút** (s06-03): kể được ✓.
- **Chú thích grade** (s06-01):
  - "$109 = 3 + 106$ nút", "lá ≤ 19": đọc được 3 nút trong, và đoán được $106\approx2\,000/19$ ✓.
  - $m=2\,000$ lấy từ đâu: *không rút ra được*.
- **$1+c=1$ khối** (s06-02): $c$ là số thùng tràn, nhưng *không rút ra được*.
- **$\le4+\lfloor8/10\rfloor+1=5$ nút, $m=8$** (s06-02): *không rút ra được* các điều sau:
  - $10=\lceil(n-1)/2\rceil$ với $n=20$;
  - $m=8$ là 8 bản ghi của một sinh viên;
  - phần chi phí đọc bản ghi.
- **"min tới $\lvert L_1\rvert+\lvert L_2\rvert-1$"** (s06-02): chữ "min" đứng một mình. Min của gì, đơn vị là gì: *không rút ra được*.
- **$\lceil10\,000/32\rceil=313$ AND** (s06-02): 32 bit một từ máy, *không rút ra được*.
- **$q\,t_S+\sum_ib_i\,t_T$ và $64m<n_r$** (s06-02): đọc được dạng "$q$ lần định vị cộng tổng số khối". Nhưng $q$, $b_i$ và 64 bit một định danh thì *không rút ra được*.
- **Dòng "Finance, lương 80 000: 4,1 ms"** (s06-01b): con số này chỉ đúng khi hai danh sách định danh (hoặc hai bitmap) đã nằm trong bộ nhớ. Theo cách tính ở s04-00b và s05-03b ("đọc 2 bitmap: 8,2 ms"), tổng là 8,2 + 4,1 = 12,3 ms, tức là ✗. Ô "trong bộ nhớ" ở s06-01 có ghi giả thiết này, nhưng s06-01b không ghi. → *không rút ra được (lec12-s06-01b)*, và dấu ✓ dễ bị hiểu sai.

**Kết luận phần kể lại.** Sinh viên đã kể được ý đồ và quy tắc chọn cho một khóa và khoảng. Họ cũng thấy được một ca thua, dòng grade ✗. Vẫn còn ba lỗ hổng:
- bảng s06-01b không ghi dòng nào chạy trên bảng dữ liệu nào, và không ghi lý do chọn;
- nhánh nhiều điều kiện chưa thành quy tắc;
- khoảng 7 ký hiệu ở s06-02 chưa có chú giải.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. Bảng chạy tay có cả ca thắng lẫn ca thua | **Làm phần lớn** | *Tốt:*<br>• Có trang riêng s06-01b, câu hỏi đóng khung, mỗi lượt bấm hiện một dòng ✓<br>• Cột "≤ 10" có ✓/✗ ✓<br>• "El Said tới Kim" sửa thành "quét 4 khối, 4,4", khớp s01-08 và s07-07 ✓<br>• Có ca thua "grade = 'A': quét 44 ✗" ✓<br>*Chưa làm:* cột Bảng; lý do chọn; tên thật của "giao trước"; dòng bitmap, chỉ mục đảo và dòng "8 bản ghi một sinh viên"; câu hỏi s01-05 chép nguyên văn. |
| 2. Mã giả `CHỌN-CẤU-TRÚC` và cây quyết định | **Chưa làm** | Đây vẫn là lỗ hổng lớn nhất cho "Từ lý thuyết đến thuật toán". |
| 3. Lượt bấm cho biểu đồ s06-01 | **Làm một phần** | *Tốt:*<br>• 7 lớp hình, Kết luận hiện ở lượt 7 ✓<br>• Có số lần đọc trên đỉnh cột (1, 9, 5, 2, 1 lần) ✓<br>• Ô "Nhiều điều kiện" được tách bằng đường kẻ, có nhãn "trong bộ nhớ" ✓<br>*Chưa làm:*<br>• tiêu đề ô phải chưa có chữ "Khoảng"<br>• chưa có đường "đệm ba mức"<br>• chưa ghi $\lceil2\,000/19\rceil$, chưa nói $m=2\,000$ lấy từ đâu<br>• vẫn ghi "10 000" chứ không phải 9 999<br>• chưa có dải "nhớ lại cách chạy" |
| 4. s06-02: cột ms, cột "Hỏng thì", chú giải | **Chỉ làm lượt bấm** | Ba lượt bấm ✓. Chữ "min" vẫn cụt, ký hiệu vẫn chưa chú giải, đơn vị vẫn lẫn lộn. *Đính chính nhận xét trước:* tôi đã đề nghị ghi "421 nút". Nhưng s02-16 và s02-17b dạy "≤ 111 nút trong vừa bộ đệm", nên nếu ghi thì phải là **111**. |
| 5. s06-04: lời giải theo lượt bấm | **Làm một phần** | Mỗi lời giải hiện ở một lượt ✓. Đề câu 2 vẫn tắt. Lời giải chưa "nêu kết quả đã dùng" như chính đề yêu cầu. Câu 3 chưa có biến thể. |
| 6. s06-03: gợi ý bằng số | **Chưa làm** | Trang không đổi. |
| 7. s06-06 | Không cần | Ổn. |

**Nhận định chung.** Vòng này sửa đúng hai lỗi đáng ngại nhất của vòng trước: cả mạch không có lượt bấm, và dòng "El Said tới Kim" dẫn tới kết luận sai. Câu hỏi "có dưới 10 ms không?" giờ thành câu hỏi kiểm được bằng ✓/✗. Còn thiếu ba thứ:
- lớp lý do ("vì giả thiết nào") trên s06-01b;
- mã giả quy tắc chọn;
- chú giải ký hiệu ở s06-02.

---

## Vấn đề còn lại theo trang

### lec12-s06-00
Ổn. Nên đổi phụ đề thành "loại truy vấn · giả thiết · quét 44 ms · **mục tiêu 10 ms**".

### lec12-s06-01
1. **Tiêu đề ô phải** chỉ ghi "Không phân cụm, đệm rỗng". Nên ghi "**Khoảng**, không phân cụm, đệm rỗng".
2. **Kết luận thiếu nhánh thứ ba.** Nên thêm: "nhiều điều kiện: giao định danh trước (bitmap khi ít giá trị, TRỘN khi danh sách ngắn), rồi mới đọc khối."
3. **Nhãn "khoảng 52 ms, 480 thùng liền"** đang lơ lửng. Nên vẽ một cột ma nét đứt cao 52 ms ngay cạnh cột băm, có mũi tên từ cột băm sang, nhãn "băm cho khoảng: 4 + 48". Cột ma vượt lên trên cả vạch 44 ms, nên sinh viên thấy ngay "băm thua quét khi hỏi khoảng".
4. **Chú thích grade:** ghi "$106=\lceil2\,000/19\rceil$ lá" và "$m=2\,000$: 20 % của 10 000 bản ghi (giả định)".
5. **TRỌN "10 000"** nên ghi "≤ 9 999", cho khớp với s06-04.
6. Chưa xác minh được thứ tự 7 lớp từ ảnh chụp. Thứ tự nên là: trục, vạch 10 ms và cột quét → bốn cột còn lại → đồ thị khoảng → chú thích grade → ô nhiều điều kiện.

### lec12-s06-01b (trang mới)
1. **Thiếu cột "Bảng".** Hiện mới có hai dòng ghi "`takes`:". Nếu thêm cột "giảng viên, 4 khối" hoặc "`takes`, 400 khối", câu ở s06-00 cũng phải đổi thành "chỉ mục chỉ thắng quét khi giả thiết đúng: bảng lớn, khớp ít".
2. **Thiếu cột "Vì sao".** Nếu không có cột này, dòng El Said ✓ chỉ là một con số, không phải bài học. Ví dụ nội dung:
   - "bảng 4 khối: quét 4,4 < B+-Tree ≥ 5 nút = 20,5";
   - "grade: $m=2\,000>6$; chỉ mục ≥ 8 646,9".
3. **Dòng 1 và dòng 4 trùng loại truy vấn** mà chọn khác nhau. Cách sửa: gộp thành "`takes`: ID = 76766 | băm (hoặc B+-Tree có đệm nếu còn hỏi khoảng) | 4,1 (8,2)". Hoặc nói rõ dòng 1 là bảng giảng viên.
4. **"giao trước" không phải tên cấu trúc.** Nên ghi "bitmap AND, rồi đọc khối 3". Kèm giả thiết "bitmap trong bộ nhớ; nếu phải đọc 2 bitmap thì 12,3 ✗".
5. **Thiếu nhánh chỉ mục đảo và bitmap đếm** của s01-10. Nên thêm dòng "2 trong 3 từ khóa: chỉ mục đảo, TRỘN-ĐẾM".
6. **Trực quan:** cột ms chỉ có chữ số. Nên thay bằng một thanh ngang nhỏ, cùng thang 0–50 ms, có vạch đứt ở 10 ms. Thanh ✗ của dòng grade kéo tới 44, kèm mũi tên "chỉ mục: ≥ 8 646,9 →" ra ngoài khung.

### lec12-s06-02
1. Chữ "min" phải viết đủ thành $\min(\lvert L_1\rvert,\lvert L_2\rvert)$ **phép so**.
2. Thêm một dòng chú giải dưới bảng:
   - $c$: số thùng tràn;
   - $10=\lceil(n-1)/2\rceil$, $n=20$;
   - $w=32$ bit một từ máy;
   - 64 bit một định danh;
   - $q$: số từ khóa; $b_i$: số khối danh sách $i$;
   - $m$: số bản ghi khớp.
3. Dòng phân cụm: thêm "+ $t_S+b\,t_T$ lấy bản ghi; $m=8$: một sinh viên".
4. Giả thiết "nút trong vừa đệm" nên ghi "≤ 111 nút trong vừa đệm" (s02-16). Giả thiết "$m>6$" nên ghi "$m>6$, không phân cụm".
5. Cột Chi phí dùng 6 đơn vị khác nhau. Nên thêm cột "ms" (5 dòng đầu và dòng quét đổi được) và cột "Hỏng thì":
   - băm lệch: +4,1 ms mỗi thùng tràn;
   - TRỘN gặp phần tử trùng: sai kết quả (s04-06);
   - bitmap trên thuộc tính nhiều giá trị: $(n_A+1)n_r$ bit.

### lec12-s06-04
- Đề câu 2 nên viết đủ: "Lấy 8 bản ghi của một sinh viên qua chỉ mục **không phân cụm** trên `takes`: dùng chỉ mục hay quét?"
- Mỗi lời giải nên kèm "kết quả đã dùng (mã trang)", ví dụ "s02-17: $(4+m)\cdot4{,}1\le44\iff m\le6$". Đề đã yêu cầu điều này nhưng lời giải chưa làm.
- Câu 3 nên có thêm vế "$n_r=10^6$, mỗi danh sách $10^3$ định danh". Khi đó bitmap tốn 31 250 AND, còn TRỘN chỉ ≤ 1 999 phép so, nên lựa chọn đảo lại.

### lec12-s06-03
Thêm một lượt bấm gợi ý: "`takes` 6 thuộc tính, 63 tổ hợp; chèn 1 bản ghi: ≤ 63 · 9 = 567 nút ≈ 2,3 s, so với mục tiêu 10 ms".

### lec12-s06-05, lec12-s06-06
Ổn.

---

## Kiểm trình tự NT-DSFA-14

"Thuật toán" của mạch này là **quy tắc chọn cấu trúc theo truy vấn**. Đây là thuật toán phụ, nên đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Các bước bài toán, ví dụ, đánh giá và bài tập vẫn cần có.

| Bước | Hiện có | Chỗ lệch |
|---|---|---|
| Bài toán | Câu hỏi "mỗi truy vấn có dưới 10 ms không?" (s06-01b) | **Đứng sau Kết luận ở s06-01**: câu trả lời đến trước câu hỏi. Câu hỏi s01-05 ("cấu trúc nào cho một khóa, một khoảng, nhiều điều kiện") không được chép lại. |
| Ví dụ | 5 truy vấn (s06-01b) | Không ghi dòng nào chạy trên bảng nào. Thiếu truy vấn từ khóa. |
| Ứng dụng thực tế | Không có | Không nói đây là việc của bộ tối ưu truy vấn: ước lượng $m$ từ thống kê cột, rồi so chi phí. |
| Tính chất | Ngưỡng $m\le6$ trên đồ thị (s06-01) | Đủ cho một trang tổng kết. Có thể thêm một dòng "$(4+m)\cdot4{,}1\le44\iff m\le6$ (s02-17)". |
| Ý tưởng | s06-00 | Tốt. |
| Mã giả, chạy tay | Chạy tay có (s06-01b, theo lượt bấm) | **Không có mã giả** đứng trước phần chạy tay. Không có hàm con có tên. Lượt bấm ở s06-01b chưa tô nhánh quyết định nào. |
| Cài đặt | Không có | Thiếu các lưu ý: lấy $m$ từ thống kê; ≤ 111 nút trong phải nằm trong đệm; mỗi bảng chỉ một chỉ mục phân cụm; khóa trùng thì ghép con trỏ. |
| Đánh giá | s06-02 | Đơn vị lẫn lộn. Thiếu "bất biến" (giả thiết nào phải giữ để lựa chọn còn đúng), thiếu bộ nhớ, thiếu chi phí chèn. Tốt nhất và xấu nhất chỉ có ở dòng TRỘN. |
| Cải tiến | Không có | Có thể chỉ sang khóa ghép, hoặc nói "đổi $n_r$ thì đổi lựa chọn" (câu 3 mở rộng ở s06-04). |
| Bài tập | s06-04, s06-03 | s06-04 đã có lời giải theo lượt bấm ✓. s06-03 chưa có gợi ý. |

**Thứ tự nên đổi:** s06-00 → s06-01b ở **dạng câu hỏi** (chỉ hiện cột Truy vấn và Bảng) → s06-01 (bằng chứng chi phí) → **trang mã giả mới** → s06-01b ở **dạng lời giải** (mỗi lượt bấm hiện một dòng và tô một nhánh cây) → s06-02 → s06-04 → s06-03 → s06-05 → s06-06.

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. Làm lại bảng s06-01b, thêm cột "Bảng" và "Vì sao"

Trên bảng, trong khung câu hỏi, chép câu hỏi s01-05 và thêm "≤ 10 ms vì 100 lượt/giây". Bảng hiện mỗi lượt bấm một dòng:

| Truy vấn | Bảng | Chọn | Vì sao (giả thiết) | ms | ≤ 10 |
|---|---|---|---|---|---|
| ID = 76766 | `takes`, 400 khối | băm | một khóa, băm đều | 4,1 | ✓ |
| ID khoảng hẹp | `takes` | B+-Tree, đệm ba mức | cần thứ tự; băm cho khoảng tốn 52 | 8,2 | ✓ |
| El Said tới Kim | giảng viên, 4 khối | quét | bảng nhỏ: B+-Tree ≥ 5 nút = 20,5 | 4,4 | ✓ |
| Finance ∧ 80 000 | giảng viên | bitmap AND, rồi đọc khối 3 | bitmap trong bộ nhớ (đọc 2 bitmap thì 12,3 ✗) | 4,1 | ✓ |
| 2 trong 3 từ khóa | tài liệu | chỉ mục đảo, TRỘN-ĐẾM | từ hiếm: $64m<n_r$ | $q$ định vị | — |
| grade = 'A' | `takes` | quét | $m=2\,000>6$; chỉ mục ≥ 8 646,9 | 44 | ✗ |

Cột ms vẽ thành thanh ngang nhỏ cùng thang 0–50, có vạch đứt ở 10 ms. Thanh ✗ tô đỏ.

Như vậy dòng El Said và dòng grade minh họa trực tiếp câu ở s06-00. Dòng Finance cho sinh viên thấy dấu ✓ phụ thuộc vào giả thiết "trong bộ nhớ".

### Đề xuất 2. Trang mới s06-01c: cây quyết định và mã giả `CHỌN-CẤU-TRÚC`

**Bên trái là cây quyết định.** Gốc là câu hỏi "Loại truy vấn?", có ba nhánh:
- **Một khóa:** có băm thì dùng băm (1 khối); không có thì dùng B+-Tree có đệm (2 khối).
- **Khoảng:** nếu `CHI-PHÍ-CÂY(m) ≤ CHI-PHÍ-QUÉT()` thì dùng B+-Tree; ngược lại thì quét.
- **Nhiều điều kiện:** chọn `GIAO` (bitmap khi ít giá trị, chỉ mục đảo hoặc TRỘN khi danh sách ngắn), rồi đọc khối của phần giao.

Mỗi lá của cây ghi giá trị ms.

**Bên phải là mã giả:**

```
CHỌN-CẤU-TRÚC(Q)
  m ← ƯỚC-LƯỢNG-M(Q)              ▷ thống kê cột
  nếu Q là A = v:
    nếu có băm trên A: trả băm
    trả B+-Tree                   ▷ ≤ 111 nút trong ở đệm
  nếu Q là A ∈ [lb, ub]:
    nếu CHI-PHÍ-CÂY(m) ≤ CHI-PHÍ-QUÉT(): trả B+-Tree
    trả quét
  nếu Q là φ₁ ∧ φ₂:
    trả GIAO(φ₁, φ₂), rồi đọc khối của phần giao
CHI-PHÍ-CÂY(m)   ▷ không phân cụm: (hᵢ + m)(t_S + t_T)
CHI-PHÍ-QUÉT()   ▷ t_S + b_r t_T
GIAO(φ₁, φ₂)     ▷ bitmap nếu ⌈n_r/w⌉ < |L₁|+|L₂|−1; ngược lại TRỘN
```

Dưới mã giả thêm dòng ứng dụng: "Bộ tối ưu truy vấn của hệ CSDL làm đúng việc này cho mỗi truy vấn."

Ở trang lời giải s06-01b, mỗi lượt bấm tô đậm nhánh tương ứng trên một bản thu nhỏ của cây, đặt ở góc trang.

### Đề xuất 3. s06-02: chú giải và sửa số

Làm theo các mục 1–5 ở phần "Vấn đề còn lại theo trang" của s06-02. Ưu tiên nhất:
- viết đủ $\min(\lvert L_1\rvert,\lvert L_2\rvert)$;
- thêm dòng chú giải ký hiệu;
- thêm cột ms.

### Đề xuất 4. s06-01: hoàn tất biểu đồ

- Thêm chữ "Khoảng" vào tiêu đề ô phải.
- Vẽ cột ma 52 ms cho "băm cho khoảng".
- Thêm $\lceil2\,000/19\rceil$ và nguồn của $m=2\,000$ vào chú thích grade.
- Sửa thành "≤ 9 999".
- Kết luận thêm nhánh nhiều điều kiện.

### Đề xuất 5. s06-04 và s06-03

- s06-04: viết lại đề câu 2; ghi "kết quả đã dùng (mã trang)" trong lời giải; thêm biến thể $n_r=10^6$ cho câu 3.
- s06-03: thêm gợi ý bằng số (567 nút, khoảng 2,3 s).

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 7 trang (lec12-s06-00, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 7 ảnh trong `trang/` theo thứ tự trình chiếu, đọc công thức chính xác trong `mach.md`, rồi đối chiếu với `nhan-xet-truoc.md`. Tệp `cac-mach-khac.md` dùng để biết sinh viên đã học những gì (s01-04b, s01-05, s01-09, s01-10, s02-09, s02-16, s02-17, s03-02, s04-05, s05-02, s05-04). Trong `mach.md` không có dấu ⟨bấm⟩ nào, nên **cả mạch vẫn chưa có lượt bấm**.

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang lec12-s06-00 … lec12-s06-06.*

### 1. Ý đồ của phần này

"Bảng đăng ký học có 400 khối, đọc hết một lượt mất 44 ms. Hệ thống phải phục vụ 100 lượt mỗi giây, nên mỗi truy vấn chỉ được 10 ms. Tôi biết con số 10 ms nhờ nhãn vạch đứt ở s06-01. Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn (s06-00). Phần này mở bằng bảng ba truy vấn quen thuộc, mỗi truy vấn kèm cấu trúc nên dùng và số ms. Sau đó là biểu đồ so các cấu trúc (s06-01), bảng chi phí kèm giả thiết (s06-02), câu hỏi tự kiểm tra và bài tập."

Những chỗ sinh viên chưa kể lại được:

- **Ba truy vấn nằm trên bảng nào?** s06-00 nói "trên 400 khối của bảng đăng ký học". Nhưng "Finance, lương 80 000" và "El Said tới Kim" là truy vấn trên bảng giảng viên 12 bản ghi, 4 khối (s01-09, s02-09); `takes` không có cột khoa, lương hay tên. → *không rút ra được từ trang chiếu (lec12-s06-01).*
- **Câu hỏi trung tâm** ở s01-05 vẫn không được chép lại. Trang có tiêu đề "Vấn đề trung tâm" nhưng vào thẳng bảng trả lời.
- **Thiếu hai truy vấn của s01-10.** "Đếm bản ghi thỏa" (bitmap) và "2 trong 3 từ khóa" (chỉ mục đảo) không có trong bảng trả lời. → *không rút ra được (lec12-s06-01).*
- **Hậu quả khi giả thiết sai** chỉ có số ở một trường hợp: grade phổ biến, ≥ 8 646,9 ms. Các trường hợp băm lệch, danh sách có phần tử trùng, bitmap trên thuộc tính nhiều giá trị thì không có. → *không rút ra được (lec12-s06-02).*

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (chỉ từ mặt trang) | Vì sao giải được; khác cách trước ở đâu |
|---|---|---|---|
| Quét | Đọc liền cả bảng. | Định vị một lần rồi truyền 400 khối: cột "4 + 40", nhãn "quét: 1 định vị + 400 khối" (s06-01). Kể được ✓. | Chi phí cố định nên làm mốc so sánh. Dùng khi khớp nhiều, $m>6$ (s06-02). |
| Tìm nhị phân | Tệp đã xếp, mỗi lần đọc loại một nửa. | Từ 36 + 0,9 chỉ suy được 9 lần đọc rời. Bước "đọc khối giữa, bỏ nửa" thì *không rút ra được (s06-01)*. | Đọc ít khối hơn quét, nhưng mỗi khối tốn một lần định vị. |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá. | Nay có lại $h_i+1=5$ khối (s06-02) ✓, nên 5 = 4 mức + 1 bản ghi. Ở mỗi nút chọn con nào thì *không rút ra được*. | Ít lần định vị hơn tìm nhị phân, nhưng 20,5 ms vẫn quá 10 ms. |
| B+-Tree, có đệm | Ba mức trên nằm sẵn trong bộ nhớ. | Kể được từ "đệm ba mức" và "có đệm: 2": 5 − 3 = 2, ra 8,2 ms. Giả thiết "nút trong vừa đệm" có, nhưng con số 421 nút thì *không rút ra được*. | Cấu trúc đầu tiên dưới 10 ms. |
| Băm | Tính thẳng ra thùng. | 1 khối, 4,1 ms. Câu "khoảng 52 ms, 480 thùng liền" nay có nguồn ✓, sinh viên tự tính được 4 + 48. $c$ là gì thì *không rút ra được (s06-02)*. | Nhanh nhất, nhưng chỉ dùng cho tra điểm. |
| B+-Tree cho khoảng | Xuống lá đầu, rồi đi dọc các lá. | Không phân cụm: "4 nút + $m$ lần đọc rời", "một lá" đã được khôi phục ✓. Ngưỡng $m\le6$ đọc được trên đồ thị ✓. Phân cụm: số 10 trong $\lfloor8/10\rfloor$ và chi phí lấy bản ghi thì *không rút ra được (s06-02)*. | Thắng quét khi ít bản ghi khớp hoặc khi chỉ mục phân cụm. |
| "Giao trước" | Giao tập định danh rồi chỉ đọc khối chứa kết quả. | "Finance, lương 80 000: khối 3: 4,1" (s06-01). Giao bằng gì (TRỘN hay bitmap) và so với "lọc sau 8,2 ms" thì *không rút ra được*. | Bớt một lần đọc rời. |
| TRỘN | Giao hai danh sách đã xếp. | Cách chạy hai con trỏ *không rút ra được (s06-01, s06-02)*. "min" là min của gì: *không rút ra được*. | — |
| Bitmap | Mỗi giá trị một hàng bit, AND từng từ máy. | Số 32 là gì: *không rút ra được*. | 313 phép AND ít hơn 10 000 phép so. Nhãn "chưa kể đọc bản ghi" là mới ✓. |
| Chỉ mục đảo | Mỗi từ khóa một danh sách tăng. | $q$, $b_i$, 64 là gì, và khác bitmap ở đâu: *không rút ra được (s06-02)*. Chỉ mục đảo vắng mặt ở s06-01. | — |

### 3. Từng công thức

- **$t_S+400\,t_T=44$ ms** (s06-02): một lần định vị cộng 400 lần truyền. Kể được.
- **$(4+m)\cdot4{,}1$ và $(4+m)(t_S+t_T)$** (s06-01, s06-02): 4 nút chỉ mục (gốc tới một lá) cộng $m$ lần đọc bản ghi rời, mỗi lần 4,1 ms. So với 44 ms thì ra ngưỡng: $m=6$ cho 41 ms, $m=7$ cho 45,1 ms. Kể được ✓. Đây là tiến bộ so với vòng trước nhờ "một lá" được trả lại.
- **$h_i+1=5$ khối; có đệm: 2** (s06-02): kể được.
- **$1+c=1$ khối** (s06-02): *không rút ra được* $c$ là số thùng tràn, cũng không thấy vì sao $c=0$.
- **$\le4+\lfloor8/10\rfloor+1=5$ nút, $m=8$** (s06-02): *không rút ra được* các điều sau:
  - $10=\lceil(n-1)/2\rceil$;
  - ba số hạng là "gốc tới lá, các lá giữa, lá cuối";
  - $m=8$ chính là "8 bản ghi của một sinh viên" (câu 2 ở s06-04).
- **"min tới $|L_1|+|L_2|-1$"** (s06-02): chữ "min" bị cụt, đúng ra là $\min(|L_1|,|L_2|)$. Đơn vị (phép so) cũng không ghi. → *không rút ra được.*
- **$\lceil10\,000/32\rceil=313$ AND** (s06-02): *không rút ra được* rằng 32 là số bit một từ máy.
- **$q\,t_S+\sum_i b_i\,t_T$ và $64m<n_r$** (s06-02): đọc được dạng "$q$ lần định vị cộng tổng số khối". Nhưng $q$, $b_i$ và 64 bit một định danh thì *không rút ra được*.
- **Chú thích grade** (s06-01): nay có thêm "n = 20: lá ≤ 19" và "khóa (grade, con trỏ)" ✓. Sinh viên đã giải thích được vì sao khóa trùng vẫn nằm được trong B+-Tree. Vẫn còn hai chỗ *không rút ra được*:
  - 106 = ⌈2 000/19⌉, và 3 là số nút trong trên đường đi;
  - $m=2\,000$ lấy từ đâu.
- **"El Said tới Kim: 5 nút: 20,5"** (s06-01): sinh viên đọc thành "B+-Tree 20,5 ms < 44 ms, vậy chỉ mục thắng". Thực ra:
  - 5 nút là của cây giảng viên bậc 4 (2 nút trong + 3 lá, s02-09), chưa tính 4 lần đọc bản ghi;
  - trên bảng 4 khối đó, quét chỉ tốn 4,4 ms (s01-08).

  → *không rút ra được, và còn dẫn tới kết luận sai.*
- **$2h_i+1$, $h_i=4$, ra 9 nút** (s06-03): kể được.

**Kết luận phần kể lại.** So với vòng trước, sinh viên đã trả lời được câu hỏi trung tâm cho ba truy vấn mẫu, ghép được "5 = $h_i$+1" và "4 nút, một lá", và tự tính được 52 ms. Vẫn còn ba lỗ hổng:

- không kể lại được cách bất kỳ thuật toán nào chạy;
- còn khoảng 7 ký hiệu không có chú giải;
- bảng ba truy vấn trộn hai bảng dữ liệu mà không nói ra, nên dòng "El Said tới Kim" cho một kết luận ngược với luận điểm của s06-00.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. Hai trang mã giả `CHỌN-CẤU-TRÚC` và chạy tay; trả lời câu hỏi trung tâm | **Làm một phần** | *Tốt:* gạch "Kết luận" được thay bằng bảng ba truy vấn ở đầu s06-01, nên sinh viên thấy ngay mỗi truy vấn mẫu dùng gì, tốn bao nhiêu. *Chưa làm:* không có câu hỏi s01-05, cây quyết định, mã giả hay hàm con; không có lượt bấm tô đường đi. Truy vấn 8 bản ghi và grade cũng chưa thành dòng. *Mới phát sinh:* trộn bảng giảng viên với `takes` (xem s06-01, mục 1). |
| 2. Lượt bấm và sửa số liệu ở s06-01 | **Làm một phần** | *Tốt:* dòng 2 ghi rõ "quét khi $m>6$, đệm rỗng", nên mâu thuẫn bộ đệm của vòng trước không còn ✓. Chú thích grade thêm "n = 20: lá ≤ 19" và "khóa (grade, con trỏ)" ✓. "480 thùng liền" ✓. "chưa kể đọc bản ghi" ✓. *Chưa làm:* 0 lượt bấm; ô phải chưa có chữ "Khoảng" và chưa có đường cho trường hợp có đệm; chưa ghi 106 = ⌈2 000/19⌉; ô "Nhiều điều kiện" vẫn chỉ có chữ và vẫn đặt dưới vạch 10 ms; vẫn "10 000" so với 9 999; chưa có chỉ mục đảo; chưa có dải "nhớ lại cách chạy". |
| 3. Làm lại bảng s06-02 | **Làm một phần** | *Tốt:* khôi phục $h_i+1=5$ và "một lá" ✓, nên hai mối nối với s02-16, s02-17 trở lại. "$m$ lớn" đổi thành "$m>6$" ✓. Tiêu đề cột không còn "(`takes`)" ✓. *Chưa làm:* chưa có cột ms, cột "Hỏng thì", dòng chú giải; chưa ghi 421; chưa tính phần lấy bản ghi khi phân cụm; chưa nói $m=8$ là một sinh viên; chưa có lượt bấm. *Lỗi nhỏ còn đó:* chữ "min" bị cụt. |
| 4. Dải "nhớ lại cách chạy" | **Chưa làm** | Vẫn là cách rẻ nhất để nâng "Hiểu trực quan". |
| 5. Câu hỏi s06-04 có lời giải theo lượt bấm | **Chưa làm** | Trang không đổi. |
| 6. Gợi ý bằng số cho 12.8 (s06-03) | **Chưa làm** | Trang không đổi. |
| 7. Tài liệu s06-06 | **Gần như không cần nữa** | Danh sách "Đọc trước" ở s01-04 nay là tập con của s06-06, nên hết lệch. Chưa nhóm theo mạch, nhưng đây là việc phụ. |

**Nhận định chung.** Vòng này làm đúng điều quan trọng nhất về ý đồ: mở trang trung tâm bằng câu trả lời cho các truy vấn mẫu, và vá các mối nối ký hiệu đã đứt ($h_i+1$, "một lá", $n=20$). Phần cần thêm cấu trúc thì vẫn chưa làm: mã giả, chạy tay theo lượt bấm, lời giải câu hỏi. Bảng mới cũng mang vào một lỗi nhất quán dữ liệu cần sửa ngay.

---

## Vấn đề còn lại theo trang

### lec12-s06-00
Tốt, không đổi. Nên thêm "· mục tiêu 10 ms" vào phụ đề, để mốc 10 ms xuất hiện ngay từ đầu chứ không chỉ nằm trong nhãn biểu đồ.

### lec12-s06-01
1. **Bảng ba truy vấn trộn hai bảng dữ liệu** (lỗi mới, ưu tiên cao).
   - "Finance, lương 80 000" và "El Said tới Kim" chạy trên bảng giảng viên 12 bản ghi, 4 khối. "ID = 76766" với 4,1 / 8,2 ms lại là số liệu của `takes` (s01-04b).
   - Dòng "El Said tới Kim | 5 nút: 20,5" dễ bị đọc là "chỉ mục thắng quét 44 ms". Thực tế trên 4 khối, quét chỉ 4,4 ms. Chỉ mục tên không phân cụm còn tốn thêm tới 4 lần đọc bản ghi, tức tới 9 · 4,1 = 36,9 ms.
   - Đây lại là **ví dụ đẹp nhất cho luận điểm s06-00**: bảng nhỏ thì giả thiết "bảng lớn" sai, nên quét thắng. Nên nói thẳng ra thay vì để mập mờ.
2. **Vẫn chưa phát biểu bài toán.** Thiếu một dòng chép câu hỏi s01-05 trước bảng.
3. **Bảng trả lời còn thiếu ba dòng.** Chưa có dòng chỉ mục đảo ("2 trong 3 từ khóa", s01-10). Cũng chưa có dòng `takes` khớp nhiều ("grade = 'A'": quét 44 ms) và dòng "8 bản ghi một sinh viên". Thiếu hai dòng sau thì bảng chỉ có trường hợp chỉ mục thắng, trong khi s06-00 hứa nói cả lúc chỉ mục thua.
4. **Bảng thiếu cột "đạt 10 ms?".** Dòng El Said 20,5 ms không đạt, nhưng không có dấu gì báo.
5. **"giao trước" không phải tên cấu trúc.** Nên ghi "bitmap AND (hoặc TRỘN), rồi đọc khối 3", kèm "lọc sau: 8,2".
6. **Không có lượt bấm.** Một bảng, năm cột, một đồ thị, một chú thích tràn khung và một ô chữ hiện cùng lúc, quá tải cho một trang.
7. **Ô phải** nên đổi tiêu đề thành "**Khoảng**, không phân cụm, đệm rỗng". Nên thêm đường mảnh $(1+m)\cdot4{,}1$ với nhãn "đệm ba mức: $m\le9$".
8. **Chú thích grade:** thêm "⌈2 000/19⌉ = 106 lá; 3 nút trong", và ghi rõ "$m=2\,000$: giả định 20 % bản ghi".
9. **Ô "Nhiều điều kiện":** vẫn nằm dưới vạch 10 ms dù đơn vị không phải ms. "10 000" nên ghi "≤ 9 999".
10. **Nhất quán với s06-04:** "ID = 76766 → 1 khối" trong khi câu 2 ở s06-04 nói một sinh viên có 8 bản ghi. Nên ghi "8 bản ghi liền, cùng một khối".

### lec12-s06-02
1. Cột Chi phí vẫn dùng 6 kiểu đơn vị (khối, nút, công thức, phép so, AND, ms). Vì vậy bảng không trả lời được câu "dưới 10 ms hay không".
2. Ký hiệu chưa chú giải: $c$, 10, 32, $q$, $b_i$, 64, $m$. Chữ "min" phải viết đủ $\min(|L_1|,|L_2|)$.
3. Dòng phân cụm chưa tính phần lấy bản ghi $t_S+b\,t_T$ (s02-17), và chưa nói $m=8$ là một sinh viên.
4. Giả thiết "nút trong vừa đệm" nên ghi "421 nút trong vừa đệm". "$m>6$" nên ghi "$m>6$, không phân cụm".
5. Chưa có cột "Hỏng thì". Chưa có lượt bấm.

### lec12-s06-04
Trang không đổi.
- Câu 2 quá tắt.
- Không có lời giải theo lượt bấm, trong khi các mạch trước đều có (s02-12, s05-03).
- Câu 3 đọc thẳng được đáp án từ s05-00 và s06-02, nên không kiểm tra thêm được gì.

### lec12-s06-03
Nhãn đã đúng. Vẫn thiếu gợi ý bằng số: `takes` có 6 thuộc tính, tức 63 tổ hợp; mỗi tổ hợp tốn tới 9 nút khi chèn.

### lec12-s06-05, lec12-s06-06
Ổn. s06-06 có thể nhóm tài liệu theo mạch, nhưng không gấp.

---

## Kiểm trình tự NT-DSFA-14

Mạch tổng kết không có thuật toán mới. "Thuật toán" của mạch là **quy tắc chọn cấu trúc theo truy vấn**, nên đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Các bước bài toán, ví dụ và đánh giá vẫn cần có.

| Bước | Hiện có | Chỗ lệch |
|---|---|---|
| Bài toán | Chỉ có tiêu đề (s06-01) | Không chép câu hỏi s01-05. **Câu trả lời (bảng) đứng trước bài toán.** |
| Ví dụ | **Mới:** ba truy vấn mẫu (s06-01) | Trộn bảng giảng viên với `takes` mà không ghi. Thiếu truy vấn từ khóa, truy vấn grade, truy vấn 8 bản ghi. |
| Ứng dụng thực tế | Không có | Không nói đây là việc của bộ tối ưu truy vấn: ước lượng $m$ từ thống kê cột rồi so chi phí. |
| Tính chất | Ngưỡng $m\le6$ trên đồ thị | Không có dòng suy ra $(4+m)\cdot4{,}1\le44\iff m\le6$. Ngưỡng khi có đệm không có. |
| Ý tưởng | s06-00 | Tốt. |
| Mã giả và chạy tay | **Không có** | Không có thủ tục có tên, hàm con hay chạy tay. **0 lượt bấm trong cả mạch.** Bảng ba truy vấn có thể trở thành phần chạy tay, nhưng còn thiếu mã giả đứng trước. |
| Cài đặt | Không có | Thiếu các lưu ý: lấy $m$ từ thống kê; 421 nút phải nằm trong đệm; mỗi bảng chỉ có một chỉ mục phân cụm; khóa trùng thì ghép thêm con trỏ (đã có trong chú thích grade nhưng chưa thành lưu ý). |
| Đánh giá | s06-02 | Không cùng đơn vị. Thiếu bất biến (giả thiết giữ cho lựa chọn đúng), thiếu bộ nhớ, thiếu chi phí chèn. Tốt nhất và xấu nhất chỉ có ở dòng TRỘN. |
| Cải tiến | Không có | Không chỉ sang khóa ghép, cũng không nói "đổi giả thiết thì đổi lựa chọn" (bitmap so với chỉ mục đảo khi $n_r=10^6$). |
| Bài tập cuối mạch | s06-04, s06-03 | Không có lời giải hay gợi ý theo lượt bấm. |

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. Sửa bảng s06-01 thành "chạy tay" có đủ ca thắng và ca thua

Thêm một dòng trên bảng: "**Câu hỏi (s01-05):** bảng 400 khối, 100 truy vấn/giây, mỗi truy vấn ≤ 10 ms. Cấu trúc nào cho một khóa, một khoảng, nhiều điều kiện?"

Bảng mới có 6 cột. Hiện **mỗi dòng một lượt bấm**; ô cuối tô xanh nếu đạt 10 ms, đỏ nếu không.

| Truy vấn | Bảng | Cấu trúc | Lần đọc | ms | ≤ 10? |
|---|---|---|---|---|---|
| ID = 76766 | `takes`, 400 khối | băm; B+-Tree có đệm | 1; 2 | 4,1; 8,2 | ✓ |
| 8 bản ghi của một sinh viên | `takes` | B+-Tree phân cụm; không phân cụm thì quét | ≤ 5 nút + 1; (4+8) = 12 > 10,7 | ≈ 24,6 (đệm: ≈ 12,3); quét 44 | ✗ |
| grade = 'A', $m=2\,000$ | `takes` | quét | 1 + 400 liền | 44 (chỉ mục ≥ 8 646,9) | ✗ |
| El Said tới Kim | giảng viên, 4 khối | **quét** (bảng nhỏ) | 1 + 4 liền | 4,4 (B+-Tree tới 36,9) | ✓ |
| Finance ∧ 80 000 | giảng viên | bitmap AND rồi đọc khối 3 | 1 | 4,1 (lọc sau 8,2) | ✓ |
| 2 trong 3 từ khóa | tài liệu | chỉ mục đảo, TRỘN-ĐẾM | $q$ định vị | — | — |

Dòng "El Said tới Kim" và dòng "grade" chính là hai minh họa cho câu ở s06-00: "chỉ mục chỉ thắng quét khi giả thiết đúng".

### Đề xuất 2. Thêm mã giả và cây quyết định ngay trước bảng chạy tay (trang mới s06-01a)

- **Bên trái là cây quyết định:**
  - Gốc: "Mấy điều kiện?"
  - Một điều kiện, điểm: có bảng băm thì dùng băm; không có thì dùng B+-Tree có đệm.
  - Một điều kiện, khoảng: nếu phân cụm hoặc `CHI-PHÍ-CÂY(m) ≤ CHI-PHÍ-QUÉT()` thì dùng B+-Tree; nếu không thì quét.
  - Nhiều điều kiện: ít giá trị thì dùng bitmap; từ khóa hiếm thì dùng chỉ mục đảo; còn lại dùng TRỘN.
- **Bên phải là mã giả `CHỌN-CẤU-TRÚC(Q)`**, gọi ba hàm con:
  - `ƯỚC-LƯỢNG-M(Q)` (thống kê cột);
  - `CHI-PHÍ-CÂY(m)` $=(h_i+m)(t_S+t_T)$;
  - `CHI-PHÍ-QUÉT()` $=t_S+b_r\,t_T$.
- **Dòng ứng dụng:** "Bộ tối ưu truy vấn của hệ CSDL làm đúng việc này."
- **Khi chạy tay ở s06-01:** mỗi lượt bấm vừa hiện một dòng của bảng, vừa tô đậm đường đi tương ứng trên cây. Như vậy mã giả đi ngay trước ví dụ chạy tay.

### Đề xuất 3. Lượt bấm cho biểu đồ s06-01

1. ⟨bấm 1⟩ Trục, vạch 10 ms, cột quét, vạch 44 ms.
2. ⟨bấm 2–5⟩ Bốn cột còn lại; trên đỉnh mỗi cột ghi số lần đọc rời: 9; 5; 2; 1.
3. ⟨bấm 6⟩ Đồ thị "Khoảng, không phân cụm" cùng đường mảnh "đệm ba mức: $m\le9$".
4. ⟨bấm 7⟩ Chú thích grade, có thêm "⌈2 000/19⌉ = 106 lá, 3 nút trong".
5. ⟨bấm 8⟩ Thay ô chữ "Nhiều điều kiện" bằng hai thanh ngang: "lọc sau, khối 1 và 3: 8,2 ms" và "giao trước, khối 3: 4,1 ms".
6. **Dải sáu hình thu nhỏ "nhớ lại cách chạy"**, mỗi hình kèm vài chữ và mã trang:
   - nửa bị loại (s02-03);
   - đường gốc → lá (s02-09);
   - thùng và chuỗi tràn (s03-02);
   - hai con trỏ $i$, $j$ (s04-03);
   - hàng bit AND (s05-01);
   - danh sách đảo (s05-04).

### Đề xuất 4. s06-02: cột ms, cột "Hỏng thì", dòng chú giải

- Giữ cột Giả thiết như hiện nay. Tách cột Chi phí thành "Lần đọc" và "ms".
- Thêm cột "Hỏng thì", ví dụ:
  - băm lệch: +4,1 ms mỗi thùng tràn;
  - TRỘN gặp $[1,2,2,5]$: kết quả sai (s04-06);
  - bitmap trên thuộc tính nhiều giá trị: $(n_A+1)\,n_r$ bit;
  - chỉ mục đảo với $m=5\,000$: 320 000 bit, lớn hơn 10 000.
- Sửa chữ "min" thành $\min(|L_1|,|L_2|)$.
- Dòng phân cụm ghi "+ $t_S+b\,t_T$ lấy bản ghi; $m=8$: một sinh viên".
- Dòng chú giải dưới bảng: $c$ là số thùng tràn; $10=\lceil(n-1)/2\rceil$ với $n=20$; $w=32$ bit một từ máy; 64 bit một định danh; $q$ là số từ khóa; $b_i$ là số khối của danh sách $i$; 421 nút trong.
- Hiện bảng theo ba lượt bấm: một khóa; khoảng; nhiều điều kiện cùng quét.

### Đề xuất 5. s06-04: lời giải theo lượt bấm

- **Câu 1:** chọn bitmap. ⟨bấm⟩ Hỏng khi định danh không liên tiếp, hoặc khi thuộc tính có nhiều giá trị.
- **Câu 2**, viết lại cho đủ ý: "`takes` xếp theo ID. Lấy cả 8 bản ghi của một sinh viên thì dùng gì, tốn bao nhiêu? Nếu chỉ mục không phân cụm thì sao?"
  - ⟨bấm⟩ Phân cụm: ≤ 5 nút + 1 khối.
  - ⟨bấm⟩ Không phân cụm: $(4+8)\cdot4{,}1=49{,}2>44$, nên quét.
- **Câu 3** thêm vế "nếu $n_r=10^6$, mỗi danh sách $10^3$ định danh?":
  - ⟨bấm⟩ Trường hợp đầu: 9 999 phép so so với 313 AND, chọn bitmap.
  - ⟨bấm⟩ Trường hợp sau: 31 250 AND so với ≤ 1 999 phép so, lựa chọn đảo lại.

### Đề xuất 6. s06-03: gợi ý bằng số

⟨bấm⟩ Vẽ thanh ngang "chèn 1 bản ghi vào `takes`" với ba mức, có vạch 10 ms ở bên cạnh để so:
- không có chỉ mục: 1 lần ghi;
- 6 chỉ mục đơn: ≤ 54 nút, khoảng 221 ms;
- 63 chỉ mục tổ hợp: ≤ 567 nút, khoảng 2,3 s.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6 |

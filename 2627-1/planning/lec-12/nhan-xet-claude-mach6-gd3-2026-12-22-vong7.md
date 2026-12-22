# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 9 trang (lec12-s06-00, lec12-s06-01, lec12-s06-01a, lec12-s06-01b, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong6.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 9 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-01, lec12-s06-01a, lec12-s06-01b, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-01a). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 6 "Tổng kết" (Bài 12), vòng sau

Tôi đã đọc 9 ảnh trong `trang/` theo đúng thứ tự trình chiếu. Công thức lấy từ `mach.md`. Tôi đối chiếu với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này (s01-04b, s01-07–s01-10, s02-09, s02-16–s02-17b, s03-02, s03-10, s04-00b, s04-05b, s05-03a–s05-04).

**Bản này đổi gì so với vòng trước:**
- **Trang mới lec12-s06-01a**, "Thủ tục CHỌN-CẤU-TRÚC: cây quyết định". Gốc là "loại truy vấn?", chia bốn nhánh: một khóa, khoảng, nhiều điều kiện (nhánh này có thêm câu hỏi "ít giá trị?" để chọn bitmap hay TRỘN), từ khóa. Mỗi lá ghi một công thức chi phí. Mọi lá dồn về ô "chi phí ≥ quét?".
- **lec12-s06-01b** được làm lại:
  - các dòng chia nhóm theo bảng (giảng viên / `takes`);
  - có các cột Nhánh, Chỉ mục, Quét, Chọn;
  - dòng Finance nay ghi "12,3 · 4,4 → quét ✓", nên hết mâu thuẫn.
- **lec12-s06-02:** có thêm cột **ms** và một dòng chú giải ($h_i$, $c$, $q$, $b_i$, $m$).
- **Không đổi:** s06-00, s06-01, s06-04, s06-03, s06-05, s06-06.

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang, từ lec12-s06-00 đến lec12-s06-06.*

### 1. Ý đồ của phần này

"Bảng `takes` có 400 khối, quét hết mất 44 ms. Hệ thống phục vụ 100 lượt mỗi giây, nên mỗi truy vấn chỉ có 10 ms (vạch đứt ở s06-01). Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng (s06-00). Trước hết là biểu đồ so chi phí theo từng loại truy vấn (s06-01). Sau đó gói thành một cây quyết định: loại truy vấn → chỉ mục → so với quét (s06-01a). Tiếp theo áp cây cho 5 truy vấn và hỏi 'dưới 10 ms?' (s06-01b). Cuối cùng là bảng tổng kết, câu hỏi và bài tập."

Bản này **kể lại được trọn mạch** nhờ trang s06-01a. Đây là bước tiến rõ so với vòng trước. Những chỗ còn vướng:

- **Hai tiêu chí vẫn chưa được gọi tên.**
  - Cây ở s06-01a dừng ở "chi phí ≥ quét?". Trang s06-01b lại hỏi "dưới 10 ms?".
  - Sinh viên phải tự suy ra ✓/✗ ở cột Chọn nghĩa là "đạt 10 ms" chứ không phải "chọn đúng". Dòng "quét ✗" của grade rất dễ bị đọc thành "chọn quét là sai".
  - → *không rút ra được từ trang chiếu (lec12-s06-01a, lec12-s06-01b).*
- **Câu chủ đề lệch với ví dụ.** s06-00 nói "trên 400 khối của bảng đăng ký học". Nhưng 3/5 dòng ở s06-01b chạy trên bảng giảng viên, và trang không ghi bảng này có bao nhiêu khối.
  - Bài học "bảng nhỏ thì quét" (El Said, Finance) không được nói ra ở đâu.
  - → *không rút ra được (lec12-s06-00, lec12-s06-01b).*
- **Nhánh nhiều điều kiện vẫn thiếu trong Kết luận ở s06-01.** Cây s06-01a đã bù phần nào.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (chỉ từ mặt trang) | Vì sao giải được; khác cách trước ở đâu |
|---|---|---|---|
| Quét | Định vị một lần, rồi đọc liền mọi khối. | "1 định vị + 400 khối", cột 4 + 40 (s06-01) ✓. Lá "quét: $t_S+b_r t_T$" (s06-01a) ✓ | Là mốc so sánh. Thắng khi khớp nhiều hoặc bảng nhỏ (s06-01b) ✓ |
| Tìm nhị phân | Mỗi lần đọc bỏ một nửa tệp đã xếp. | Hình con "bỏ nửa" và "9 lần" ✓ | Mỗi lần đọc tốn một lần định vị, nên vẫn 36,9 ms ✓ |
| B+-Tree, đệm rỗng | Đi gốc → lá rồi đọc bản ghi. | Hình con "gốc → lá", "5 lần" ✓ | 20,5 ms, ít lần định vị hơn tìm nhị phân ✓ |
| B+-Tree có đệm | Các mức trên nằm sẵn trong bộ nhớ. | "đệm ba mức", "2 lần", 8,2 ✓. Cột này không có hình con. **Cây s06-01a không có nhánh đệm**: lá chỉ ghi "$h_i+1$". | Lần đầu xuống dưới 10 ms ✓ |
| Băm | Tính ra thùng chứa khóa. | Hình con "h(v) → thùng" ✓. Nhãn "khoảng 52 ms, 480 thùng liền" vẫn nằm ở độ cao khoảng 20 ms → *không rút ra được nhãn này thuộc cột nào (s06-01)*. | Nhanh nhất, chỉ dùng cho truy vấn điểm ✓ |
| B+-Tree cho khoảng | Xuống lá đầu, mỗi bản ghi khớp tốn một lần đọc rời. | Đồ thị $(4+m)\cdot4{,}1$, ngưỡng 6/7 ✓. Lá $(h_i+m)(t_S+t_T)$ (s06-01a) ✓. Chưa có hình con "đi dọc chuỗi lá". | Thắng quét khi $m\le6$ ✓. Khác điểm ở chỗ: số lần đọc tăng theo $m$. |
| TRỘN | Hai con trỏ đi trên hai danh sách tăng. | Hình con "hai con trỏ" **vẫn nằm dưới đồ thị khoảng** → dễ bị gán cho khoảng *(s06-01)*. Lá TRỘN có ở s06-01a ✓ | Dùng khi "không ít giá trị" (s06-01a) ✓ |
| Bitmap | AND từng từ máy của hai hàng bit. | Hình con "AND từng từ", lá "$\lceil n_r/w\rceil$ AND" ✓. Ý nghĩa của $w$: *không rút ra được trên trang (s06-01a, s06-02)*. | Dùng khi ít giá trị (s06-01a) ✓ |
| Chỉ mục đảo | Mỗi từ khóa một danh sách định danh tăng. | Lá "từ khóa → chỉ mục đảo" ✓ (mới). Hình con "danh sách tăng" ở s06-01 vẫn không ghi tên cấu trúc. | Khác bitmap ở đâu (điều kiện $64m<n_r$): ghi ở s06-02 nhưng *số 64 không rút ra được*. |
| **CHỌN-CẤU-TRÚC** (thuật toán của mạch) | Theo loại truy vấn chọn một chỉ mục, tính chi phí; không rẻ hơn quét thì quét. | **Kể được** theo cây (s06-01a) ✓. Nhưng **chạy tay từng dòng ở s06-01b bằng cây thì không ra được 3/5 dòng** (xem bảng dưới). Bước "so với 10 ms" và bước "biết $m$" không có trên cây. | Mới so với các mạch trước: một thủ tục gộp mọi cấu trúc ✓ |

**Thử chạy cây s06-01a trên từng dòng của s06-01b:**

| Dòng | Đường trên cây | Ra được số trên trang? |
|---|---|---|
| giảng viên, ID = 76766 | một khóa → băm $1+c=1$ khối → 4,1 < 4,4 → băm | ✓ Nhưng 4,4 = $t_S+4t_T$ đòi biết giảng viên có 4 khối, mà trang không ghi. |
| El Said tới Kim | khoảng → $(h_i+m)(t_S+t_T)$ | ✗ Ở s02-09, $h_i=3$, $m=4$, nên theo công thức là $(3+4)\cdot4{,}1=28{,}7$. Trang lại ghi **20,5**, tức 5 nút của s02-09 và chưa đọc bản ghi. Con số này còn trùng với 20,5 của `takes` ở s06-01, gây nhầm. *Không rút ra được (s06-01b).* |
| Finance, lương 80 000 | nhiều điều kiện → ít giá trị? → bitmap/TRỘN | ✗ Lá cây cho **số phép AND hoặc phép so**, không cho ms, nên không so được với quét. 12,3 = đọc $L_1$, $L_2$ và khối 3 (s04-00b) không có trên trang. *Không rút ra được.* |
| `takes`, khóa chính | một khóa → băm · B+-Tree | ✗ Lá ghi $h_i+1=5$ khối, tức 20,5 ms. Trang lại ghi **8,2** (có đệm) và chọn **B+-Tree**, không chọn băm (4,1). Không có lý do. *Không rút ra được.* |
| grade = 'A' | Nhánh ghi "**khớp nhiều**", nhưng cây không có nhánh này. | ✗ Đúng ra phải đi "một khóa" → B+-Tree, chi phí với $m=2\,000$ (s06-01: ≥ 8 646,9) ≥ quét → quét. *Không rút ra được (s06-01b).* |

### 3. Từng công thức

- **Cột "định vị + truyền" và $(4+m)\cdot4{,}1$** (s06-01): kể được ✓. Trang vẫn không nói khi có đệm thì ngưỡng thành $(1+m)\cdot4{,}1\le44\iff m\le9$.
- **Chú thích grade** (s06-01):
  - "⌈2 000/19⌉ = 106", "109 = 3 + 106" kể được ✓;
  - dòng "n = 20: lá ≤ 19" vẫn đứng sau chỗ dùng số 19;
  - nguồn của $m=2\,000$: *không rút ra được (s06-01).*
- **Lá cây s06-01a:**
  - "$1+c$; $h_i+1$": đơn vị là **khối**;
  - $(h_i+m)(t_S+t_T)$: **ms**;
  - $\lceil n_r/w\rceil$: **số phép AND**;
  - $\le|L_1|+|L_2|-1$: **số phép so**;
  - $q\,t_S+\sum b_i t_T$ và $t_S+b_r t_T$: **ms**.

  Ô "chi phí ≥ quét?" đòi so cùng đơn vị, nên với hai lá giữa sinh viên không thực hiện được phép so này. *Không rút ra được (s06-01a).* $w$ là gì: *không rút ra được.*
- **$1+c=1$ khối** (s06-02): nay có chú giải "$c$: thùng tràn" ✓.
- **$\le4+\lfloor8/10\rfloor+1=5$ nút, 24,7 ms** (s06-02):
  - 5 nút kể được nhờ s02-17;
  - 24,7 = 20,5 + ? : phần lấy bản ghi (có lẽ $t_S+2t_T=4{,}2$) không có trên trang → *không rút ra được*;
  - số 10 ($=\lceil(n-1)/2\rceil$) không được chú giải.
- **$(4+m)(t_S+t_T)$, ≤ 41 ($m=6$)** (s06-02): kể được ✓.
- **Cột ms = 8,2 cho TRỘN, bitmap, chỉ mục đảo** (s06-02): sinh viên đoán được là 2 lần đọc rời (2 danh sách hoặc 2 bitmap), nhưng trang không nói. Trang cũng không nói đây mới là phần giao, **chưa đọc khối bản ghi**. Vì vậy 8,2 ở s06-02 và 12,3 ở s06-01b trông như mâu thuẫn. *Không rút ra được.*
- **$\lceil10\,000/32\rceil=313$ AND, $64m<n_r$** (s06-02): 32 bit/từ và 64 bit/định danh vẫn chưa có trong chú giải → *không rút ra được trên trang.*
- **$2h_i+1$, 9 nút** (s06-03): kể được ✓.

**Kết luận phần kể lại.** Cây quyết định giúp sinh viên kể lại được *ý tưởng* của thuật toán chọn cấu trúc. Nhưng *chạy tay* cây trên ví dụ của chính mạch chỉ ra đúng 2/5 dòng. Ba nguyên nhân:
1. đơn vị chi phí ở các lá không thống nhất;
2. cây thiếu nhánh đệm và thiếu bước so với 10 ms;
3. nhãn Nhánh và số liệu ở s06-01b không khớp với cây.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| 1. s06-01b: sửa mâu thuẫn Finance | **Đã làm, tốt** | "12,3 · 4,4 → quét ✓" đúng với cách (a) đã đề xuất. |
| 1. s06-01b: cột Bảng | **Làm một phần** | Có nhóm "giảng viên / `takes`" ✓, nhưng thiếu số khối (4 / 400), nên không kiểm được cột Quét. |
| 1. s06-01b: cột Vì sao, dòng 1 và dòng 4 | **Chưa làm** | Dòng 1 và 4 nay khác bảng, nhưng vẫn không có lý do vì sao `takes` dùng B+-Tree mà không dùng băm. |
| 1. s06-01b: thêm dòng khoảng trên `takes` ($m=5$), dòng từ khóa, thanh ms, câu chốt | **Chưa làm** | Trang vẫn là bảng số thuần. |
| 2. Mã giả `CHỌN-CẤU-TRÚC` và cây quyết định | **Làm một phần, đúng hướng** | Cây s06-01a rõ, đẹp, đọc được ✓. Nhưng: không có mã giả với hàm con có tên (ƯỚC-LƯỢNG-M, CHI-PHÍ); đơn vị lá không thống nhất; thiếu đệm, phân cụm, bước 10 ms; cây chưa chạy ra được bảng s06-01b. |
| 3. s06-01: cột ma 52 ms, dời "hai con trỏ", tên dưới "danh sách tăng", hình con chuỗi lá và đệm, đường $(1+m)\cdot4{,}1$, Kết luận tách hai tiêu chí và thêm nhiều điều kiện, "≤ 9 999", nguồn $m$ | **Chưa làm** | Trang không đổi. |
| 4. s06-02: chú giải, cột ms, đơn vị "phép so", giả thiết đầy đủ, dòng phân cụm | **Làm khá** | Chú giải 5 ký hiệu ✓, cột ms ✓. Chưa có $w=32$, 64, $10=\lceil(n-1)/2\rceil$; chưa có "phép so"; chưa có "≤ 111 nút trong"; "$m>6$" chưa ghi "không phân cụm, đệm rỗng"; 24,7 và 8,2 chưa tách thành phần. |
| 5. s06-04: ghi đệm rỗng/có đệm, nêu kết quả đã dùng, biến thể $n_r=10^6$ | **Chưa làm** | — |
| 6. s06-03: gợi ý bằng số | **Chưa làm** | — |
| s06-00: thêm "mục tiêu 10 ms" | **Chưa làm** | — |

**Nhận định chung.** Vòng này xử lý được hai lỗi lớn nhất của vòng trước:
- **mâu thuẫn Finance**: đã sửa;
- **thiếu thủ tục**: đã có cây quyết định.

Cây và bảng chạy tay ngay sau nó cũng đặt mạch vào đúng khung "ý tưởng → thủ tục → chạy tay". Còn lại: cây chưa đủ để *tính ra* bảng chạy tay, và trang s06-01 (trang dày nhất) chưa được động tới.

---

## Vấn đề còn lại theo trang

### lec12-s06-00
- Câu chủ đề vẫn chỉ nói "thắng quét" và "400 khối". Đề xuất: "Chỉ mục chỉ thắng quét khi giả thiết của nó đúng **và bảng đủ lớn**; **chỉ truy vấn điểm có đệm mới dưới 10 ms**."
- Phụ đề đề xuất: "loại truy vấn · giả thiết · quét 44 ms · mục tiêu 10 ms".

### lec12-s06-01 (không đổi; các việc còn tồn)
1. Nhãn "khoảng 52 ms, 480 thùng liền" vẫn ở độ cao khoảng 20 ms. Thay bằng **cột ma nét đứt** cao 52 ms ngay cạnh cột băm, đỉnh vượt vạch 44 ms, nhãn "băm cho khoảng: 4 + 48 (s03-10)".
2. Dải "nhớ lại cách chạy":
   - dời "hai con trỏ" sang dưới ô Nhiều điều kiện, nhãn "TRỘN: hai con trỏ";
   - đổi "danh sách tăng" thành "chỉ mục đảo: danh sách tăng";
   - thêm hình con "xuống lá đầu, đi dọc chuỗi lá" dưới đồ thị khoảng.
3. Kết luận: tách hai tiêu chí, thêm nhánh nhiều điều kiện, và trỏ sang cây: "rẻ hơn quét: một khóa luôn; khoảng khi $m\le6$; nhiều điều kiện: giao định danh trước. **Dưới 10 ms: chỉ băm 4,1 và B+-Tree có đệm 8,2.**"
4. Thêm đường mảnh $(1+m)\cdot4{,}1$ (đệm ba mức), giao quét ở $m=9$. Nhờ đó "(đệm rỗng)" trong Kết luận có hình đối chứng.
5. Chú thích grade:
   - đưa "n = 20: lá ≤ 19" lên trước dòng ⌈2 000/19⌉;
   - thêm "$m=2\,000$: giả định 20 % của 10 000";
   - nếu chật, bỏ dòng "(109 + 2 000)·4,1".
6. "TRỘN: 10 000 phép so" → "≤ 9 999 phép so" (khớp s04-05b, s05-03b).

### lec12-s06-01a (mới)
1. **Đơn vị lá không thống nhất.** Ô "chi phí ≥ quét?" chỉ có nghĩa khi mọi lá ghi **ms**. Đề xuất ghi mỗi lá hai dòng: công thức, rồi số cho `takes`:
   - một khóa: băm $(1+c)\cdot4{,}1=4{,}1$; B+-Tree $(h_i-k+1)\cdot4{,}1$, với $k$ = số mức ở đệm: 20,5 khi $k=0$, 8,2 khi $k=3$;
   - khoảng: $(h_i-k+m)\cdot4{,}1$;
   - nhiều điều kiện: "đọc 2 bitmap/danh sách 8,2 + $c_\cap\cdot4{,}1$ khối của phần giao". Số AND hoặc phép so ghi nhỏ, kèm nhãn "trong bộ nhớ, ≈ 0 ms".
2. **Thiếu tiêu chí chọn giữa hai lá cùng nhánh:**
   - "băm · B+-Tree": cần ghi "băm nếu chỉ hỏi điểm; B+-Tree nếu cột còn bị hỏi khoảng";
   - nhánh khoảng: thiếu tách "phân cụm / không phân cụm", mà s06-02 và s06-04 có dùng;
   - "ít giá trị?" nên ghi rõ "ít giá trị (danh sách dài, $64m\ge n_r$)?", để nối với s05-03b và s05-04.
3. **Thiếu hai bước của bài toán thật:**
   - đầu vào $m$: thêm ô "ước lượng $m$ (thống kê cột)" ngay dưới gốc;
   - đầu ra "≤ 10 ms?": thêm ô cuối sau "quét / chỉ mục".
4. **Thiếu mã giả theo NT-DSFA-14** (xem Đề xuất 1).
5. Lượt bấm: hiện từng tầng (gốc → bốn nhánh → lá → ô so quét) để giảng viên dẫn dắt được.

### lec12-s06-01b
1. **Ghi số khối**: "giảng viên, 4 khối" và "`takes`, 400 khối". Thiếu số khối thì không kiểm được cột Quét (4,4 và 44).
2. **Dòng El Said:** đổi 20,5 thành $(3+4)\cdot4{,}1=28{,}7$, tức $h_i=3$, $m=4$ theo s02-09. Như vậy khớp công thức lá cây và không trùng với 20,5 của `takes`.
3. **Dòng Finance:** ghi "đọc $L_1$, $L_2$, khối 3: $3\cdot4{,}1=12{,}3$".
4. **Dòng `takes` khóa chính:** ghi giả định "chỉ có B+-Tree trên ID (cần cả khoảng), đệm ba mức: $(4-3+1)\cdot4{,}1=8{,}2$". Nếu không, sinh viên sẽ hỏi "sao không băm 4,1?".
5. **Dòng grade:** đổi Nhánh "khớp nhiều" thành "một khóa, $m=2\,000$". Thêm lý do ✗: "kết quả ≥ 80 khối, nên mọi cách ≥ $t_S+80t_T=12$ ms > 10".
6. **Chú thích ✓/✗:** "✓/✗: phương án chọn có dưới 10 ms không". Tốt hơn là tách thành cột riêng "≤ 10 ms".
7. **Thêm dòng khoảng trên `takes`, $m=5$:** $(4+5)\cdot4{,}1=36{,}9<44$, nên chọn B+-Tree nhưng ✗. Đây là dòng duy nhất cho thấy "rẻ hơn quét" khác "đạt 10 ms".
8. Trực quan: xem Đề xuất 2.

### lec12-s06-02
1. Chú giải thêm: "$w=32$: bit một từ máy · 64: bit một định danh · $10=\lceil(n-1)/2\rceil$, $n=20$".
2. Cột ms:
   - dòng phân cụm: "24,7 = 20,5 + 4,2 (lấy bản ghi, ≤ 2 khối liền)";
   - ba dòng nhiều điều kiện: "8,2 + khối bản ghi" (đọc 2 danh sách/bitmap).
3. Ghi đơn vị "phép so" sau dòng TRỘN.
4. Giả thiết:
   - "nút trong vừa đệm" → "≤ 111 nút trong vừa đệm";
   - "$m>6$" → "$m>6$ (không phân cụm, đệm rỗng)".
5. Lỗi dàn trang: "không phân cụm: $m\le$ / 6" bị xuống dòng giữa công thức. Rút gọn thành "không phân cụm: $m\le6$" hoặc nới cột.

### lec12-s06-04 (không đổi)
1. Câu 2 phải ghi "không phân cụm, **đệm rỗng**". Khi có đệm thì $(1+8)\cdot4{,}1=36{,}9<44$, nên chỉ mục thắng. Lời giải nên ghi ms: "phân cụm: 24,7 ms; không phân cụm, đệm rỗng: $(4+8)\cdot4{,}1=49{,}2>44$ → quét".
2. Lời giải chưa "nêu kết quả đã dùng" như chính đề yêu cầu. Ghi kèm mã trang, ví dụ "(s02-17)", "(s05-03b)".
3. "TRỘN tới 10 000" → "tới 9 999".
4. Thêm biến thể $n_r=10^6$, mỗi danh sách $10^3$: bitmap 31 250 AND, TRỘN ≤ 1 999 phép so, nên chọn TRỘN. Biến thể này cho thấy nhánh "ít giá trị?" của cây.

### lec12-s06-03 (không đổi)
Thêm một lượt bấm gợi ý: "`takes` 6 thuộc tính → 63 tổ hợp; chèn 1 bản ghi ≤ 63 · 9 = 567 lần ghi nút ≈ 2,3 s, so với mục tiêu 10 ms".

### lec12-s06-05, lec12-s06-06
Ổn.

---

## Kiểm trình tự NT-DSFA-14

Thuật toán của mạch là **CHỌN-CẤU-TRÚC**, đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp), có bài toán, ví dụ và bài tập.

| Bước | Hiện có | Chỗ lệch |
|---|---|---|
| Bài toán | Câu hỏi "dưới 10 ms?" ở s06-01b | Đứng **sau** cả bằng chứng (s06-01) lẫn thủ tục (s06-01a). Câu hỏi gốc s01-05 không được nhắc lại. Hai tiêu chí "rẻ hơn quét" và "≤ 10 ms" không được tách thành hai câu hỏi. |
| Ví dụ | 5 truy vấn (s06-01b) | Đóng vai chạy tay, nên không có ví dụ mở đầu. Thiếu số khối; thiếu dòng khoảng trên `takes`; thiếu dòng từ khóa. |
| Ứng dụng thực tế | Không có | Không nói đây là việc của **bộ tối ưu truy vấn**: ước lượng $m$ từ thống kê, tính chi phí từng phương án, chọn rẻ nhất. Chỉ cần một dòng trên s06-01a. |
| Tính chất | Ngưỡng $m\le6$ (s06-01) | Thiếu ngưỡng khi có đệm ($m\le9$). Thiếu cận dưới theo kích thước kết quả ($t_S+\lceil m/f_r\rceil t_T$), cái giải thích vì sao grade ✗ với mọi cấu trúc. Thiếu "bảng nhỏ ($b_r$ nhỏ) thì quét luôn thắng". |
| Ý tưởng | s06-00, Kết luận s06-01a | Tốt. "Chỉ mục không rẻ hơn quét thì quét" ✓ |
| Mã giả, chạy tay | Cây quyết định (s06-01a), rồi bảng chạy (s06-01b) | **Có cây nhưng không có mã giả** với hàm con có tên. Cây không tính ra được 3/5 dòng chạy tay. Lượt bấm ở s06-01b chỉ hiện dòng, không tô đường đi trên cây. |
| Cài đặt | Không có | Thiếu các lưu ý: $m$ lấy từ thống kê; ≤ 111 nút trong phải ở đệm; mỗi bảng chỉ một chỉ mục phân cụm; đổi mọi chi phí ra ms trước khi so. |
| Đánh giá | s06-02 | Có cột ms ✓. Bộ nhớ (bitmap $(n_A+1)n_r$ bit) và chi phí chèn (s06-03) không nằm trong bảng. Tốt nhất / xấu nhất chỉ có ở TRỘN và ở cận $\le$. Chi phí của chính thủ tục chọn (tỉ lệ với số chỉ mục) chưa nêu. |
| Cải tiến | Không có | Có thể nêu: giữ đệm (ngưỡng từ 6 lên 9); chỉ mục phân cụm cho khoảng; dữ liệu lớn hơn thì lựa chọn đổi (biến thể $n_r=10^6$). |
| Bài tập | s06-04, s06-03 | s06-04 câu 2 mơ hồ (đệm). s06-03 chưa có gợi ý bằng số. |

**Thứ tự đề xuất:** s06-00 → **s06-01b dạng câu hỏi** (chỉ cột Truy vấn, Bảng, số khối) → s06-01 (bằng chứng chi phí) → s06-01a (cây + mã giả) → **s06-01b dạng lời giải** (mỗi lượt bấm một dòng, tô đường trên cây) → s06-02 → s06-04 → s06-03 → s06-05 → s06-06.

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. s06-01a: cây bên trái, mã giả bên phải, cùng đơn vị ms

Cây giữ như hiện tại, thu còn khoảng 55 % chiều rộng, và sửa:
- mỗi lá ghi ms cho `takes`;
- thêm ô "ước lượng $m$" dưới gốc;
- thêm ô cuối "≤ 10 ms?";
- nhánh một khóa và nhánh khoảng ghi thêm "$k$ mức ở đệm".

Bên phải đặt mã giả, mỗi dòng mã giả cùng màu với ô tương ứng trên cây:

```
CHỌN-CẤU-TRÚC(Q, R)                 ▷ bộ tối ưu truy vấn của hệ CSDL
  m ← ƯỚC-LƯỢNG-M(Q, R)             ▷ thống kê cột
  tốt ← QUÉT; c* ← t_S + b_r·t_T     ▷ takes 44; giảng viên 4,4
  với mỗi chỉ mục I trên R dùng được cho Q:
    c ← CHI-PHÍ(I, Q, m)            ▷ ms
    nếu c < c*: tốt ← I; c* ← c
  trả tốt, (c* ≤ 10 ms)

CHI-PHÍ(I, Q, m)        ▷ đọc rời 4,1 ms; k mức trên ở đệm
  băm, A = v:          (1 + c)·4,1
  B+-Tree, A = v:      (h_i − k + 1)·4,1
  B+-Tree, khoảng:     (h_i − k + m)·4,1          ▷ không phân cụm
  hội φ₁ ∧ φ₂:         2·4,1 + (khối của GIAO)·4,1
                       ▷ GIAO: bitmap nếu ít giá trị, ngược lại TRỘN
  từ khóa:             q·t_S + Σ b_i·t_T + khối kết quả
```

Dưới cùng ghi một dòng: "Hai câu hỏi tách nhau: *rẻ nhất?* (dòng 5–6) và *đạt mục tiêu?* (dòng cuối)."

### Đề xuất 2. s06-01b: chạy tay cây, mỗi lượt bấm một dòng, có thanh ms

Góc trái trên đặt một **cây thu nhỏ** (bản sao s06-01a, khoảng 30 % kích thước). Ở mỗi lượt bấm, đường đi của dòng đang xét được tô cam. Bảng bên dưới:

| Truy vấn | Bảng | Đường trên cây | Chỉ mục (ms) | Quét | Chọn | ≤ 10 ms |
|---|---|---|---|---|---|---|
| ID = 76766 | giảng viên, 4 khối | một khóa → băm | $1\cdot4{,}1=4{,}1$ | 4,4 | băm | ✓ |
| El Said tới Kim | giảng viên, 4 khối | khoảng → B+-Tree | $(3+4)\cdot4{,}1=28{,}7$ | 4,4 | quét | ✓ (bảng nhỏ) |
| Finance ∧ 80 000 | giảng viên, 4 khối | nhiều điều kiện → giao | $L_1, L_2$, khối 3: 12,3 | 4,4 | quét | ✓ (bảng nhỏ) |
| ID = v | `takes`, 400 khối, chỉ B+-Tree | một khóa → B+-Tree, $k=3$ | $(4-3+1)\cdot4{,}1=8{,}2$ | 44 | B+-Tree | ✓ |
| ID trong khoảng, $m=5$ | `takes` | khoảng → B+-Tree, $k=0$ | $(4+5)\cdot4{,}1=36{,}9$ | 44 | B+-Tree | ✗ |
| grade = 'A' | `takes` | một khóa, $m=2\,000$ | ≥ 8 646,9 | 44 | quét | ✗ |

**Hình trong cột ms:**
- mỗi dòng có hai thanh ngang mảnh trên cùng thang 0–50 ms: thanh trên là chỉ mục, thanh dưới là quét;
- vạch đứt ở 10 ms, vạch liền ở 44 ms;
- thanh được chọn viền đậm; phần vượt 10 ms tô đỏ nhạt;
- dòng grade có mũi tên ra ngoài khung, nhãn "≥ 8 646,9".

**Dòng chốt:** "Bảng nhỏ: quét thắng. Rẻ hơn quét chưa đủ: chỉ truy vấn điểm có đệm mới dưới 10 ms."

### Đề xuất 3. s06-01: làm các việc còn tồn
Các mục 1–6 ở phần lec12-s06-01 bên trên. Ưu tiên cột ma 52 ms, dời "hai con trỏ", và Kết luận tách hai tiêu chí.

### Đề xuất 4. s06-02: hoàn tất chú giải và tách thành phần ms
Các mục 1–5 ở phần lec12-s06-02 bên trên.

### Đề xuất 5. s06-00, s06-04, s06-03
- s06-00: phụ đề có "mục tiêu 10 ms".
- s06-04: ghi đệm ở câu 2, nêu kết quả đã dùng kèm mã trang, thêm biến thể $n_r=10^6$.
- s06-03: thêm gợi ý 567 lần ghi nút, ≈ 2,3 s.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

**Lý do điểm thay đổi so với vòng trước:**
- **Ý đồ của mạch tăng 0,5:** hết mâu thuẫn Finance; cây cho mạch một đích rõ. Chưa tới 9 vì hai tiêu chí (rẻ hơn quét / ≤ 10 ms) và "bảng nhỏ" chưa được nói ra trên trang.
- **Hiểu trực quan thuật toán tăng 0,5, Từ lý thuyết đến thuật toán tăng 1:** có thủ tục CHỌN-CẤU-TRÚC dạng cây. Nhưng chưa có mã giả, và cây chỉ tính ra được 2/5 dòng chạy tay.
- **Mạch dẫn dắt tăng 0,5:** trình tự "bằng chứng → thủ tục → chạy tay" đã thành hình. Bài toán vẫn đứng sau lời giải.
- **Liên kết ví dụ–toán giữ 7,5:** cột ms và chú giải ở s06-02 là bước tiến. Ngược lại, đơn vị lá cây không thống nhất, và các số 20,5 (El Said), 8,2 (`takes`), 24,7 không truy được từ trang, nên ý 3 chưa làm được đầy đủ.
- **Trực quan hóa và Cân bằng trực giác–chứng minh giữ nguyên:** cây là hình tốt, nhưng s06-01 không đổi và s06-01b vẫn là bảng số. Chưa có tính chất mới (cận dưới theo kích thước kết quả, ngưỡng khi có đệm).

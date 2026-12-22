# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 9 trang (lec12-s06-00, lec12-s06-01, lec12-s06-01a, lec12-s06-01b, lec12-s06-02, lec12-s06-04, lec12-s06-03, lec12-s06-05, lec12-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-gd3-2026-12-22-vong7.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa mạch 6 "Tổng kết" (Bài 12)

Tôi đã đọc lần lượt 9 ảnh trong `trang/`, đúng thứ tự trình chiếu. Công thức đọc theo `mach.md`. Tôi đối chiếu với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này: s01-04b, s01-07–s01-09, s02-09, s02-16–s02-17b, s03-10, s04-00b, s04-01b, s04-05, s05-02–s05-04.

**Bản này đổi gì so với vòng trước** (vòng này sửa ít):

- **lec12-s06-01a (cây quyết định):**
  - Lá "khoảng" đổi từ $(h_i+m)(t_S+t_T)$ sang $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$, tức số nút đọc tối đa của s02-17.
  - Lá bitmap và lá TRỘN có thêm dòng "+ $b_i$, khối bản ghi".
  - Ô so sánh đổi từ "chi phí ≥ quét?" thành "đọc ≥ quét?".
  - **Thêm ô cuối "≤ 10 ms?"**, ghi "có: ✓ · không: ✗".
- **lec12-s06-01b:** tiêu đề cột đổi thành "Chọn; ✓: ≤ 10 ms". Các số và nhãn Nhánh giữ nguyên.
- **lec12-s06-02:** sửa lỗi xuống dòng: "không phân cụm: $m\le6$" nay nằm trên một dòng.
- **Không đổi:** s06-00, s06-01, s06-04, s06-03, s06-05, s06-06.

---

## Kể lại như sinh viên

*Chỉ dựa vào mặt trang, từ lec12-s06-00 đến lec12-s06-06.*

### 1. Ý đồ của phần này

"Bảng `takes` có 400 khối, quét hết mất 44 ms. Hệ phục vụ 100 lượt mỗi giây, nên mỗi truy vấn chỉ có 10 ms (vạch đứt ở s06-01). Phần này chốt một ý: chỉ mục chỉ thắng quét khi giả thiết của nó đúng. Trước hết, biểu đồ so chi phí theo loại truy vấn (s06-01). Sau đó gói thành một cây quyết định hỏi hai câu nối tiếp: chỉ mục có rẻ hơn quét không, rồi phương án được chọn có dưới 10 ms không (s06-01a). Tiếp theo áp cây cho 5 truy vấn (s06-01b), rồi tới bảng tổng kết, câu hỏi và bài tập."

Tiến bộ rõ nhất của vòng này: **hai tiêu chí nay đã có tên trên trang** (ô "đọc ≥ quét?" và ô "≤ 10 ms?" ở s06-01a). Ký hiệu ✓ ở s06-01b cũng đã được chú thích, nên "quét ✗" của grade đọc được là "chọn quét nhưng vẫn quá 10 ms". Những chỗ còn vướng:

- **Bài học "bảng nhỏ thì quét" không được nói ra.** 3/5 dòng ở s06-01b chạy trên bảng giảng viên, nhưng câu chủ đề ở s06-00 chỉ nói "400 khối của bảng đăng ký học". Trang không ghi bảng giảng viên có 4 khối. Sinh viên phải tự nhớ s01-07, s01-08 mới hiểu vì sao cột Quét ghi 4,4. → *không rút ra được từ trang chiếu (lec12-s06-00, lec12-s06-01b).*
- **Kết luận ở s06-01 vẫn thiếu nhánh nhiều điều kiện, và chưa tách hai tiêu chí** như cây s06-01a đã tách. → *không rút ra được từ trang chiếu (lec12-s06-01).*

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Kể từng bước (chỉ từ mặt trang) | Vì sao giải được; khác cách trước ở đâu |
|---|---|---|---|
| Quét | Định vị một lần, rồi đọc liền mọi khối. | "1 định vị + 400 khối", cột 4 + 40 (s06-01) ✓. Lá $t_S+b_rt_T$ (s06-01a) ✓ | Là mốc so sánh. Thắng khi khớp nhiều hoặc bảng nhỏ, nhưng điều kiện "bảng nhỏ" *không rút ra được (s06-01b)*. |
| Tìm nhị phân | Mỗi lần đọc bỏ một nửa tệp đã xếp. | Hình con "bỏ nửa", "9 lần" ✓ | Mỗi lần đọc là một lần định vị, nên vẫn 36,9 ms ✓ |
| B+-Tree, đệm rỗng | Đi từ gốc xuống lá rồi đọc bản ghi. | Hình con "gốc → lá", "5 lần" ✓ | 20,5 ms, ít lần định vị hơn tìm nhị phân ✓ |
| B+-Tree có đệm | Các mức trên nằm sẵn trong bộ nhớ. | "đệm ba mức", "2 lần", 8,2 ✓. **Cây s06-01a vẫn không có nhánh đệm.** | Lần đầu xuống dưới 10 ms ✓ |
| Băm | Tính ra thùng chứa khóa. | Hình con "h(v) → thùng" ✓. Nhãn "khoảng 52 ms, 480 thùng liền" vẫn nằm ở độ cao khoảng 20 ms, giữa hai cột B+-Tree. → *không rút ra được nhãn này nói về cột nào (s06-01).* | Nhanh nhất, chỉ dùng cho truy vấn điểm ✓ |
| B+-Tree cho khoảng | Xuống lá đầu, đi dọc chuỗi lá; nếu không phân cụm thì mỗi bản ghi khớp là một lần đọc rời. | Đồ thị $(4+m)\cdot4{,}1$ và ngưỡng 6/7 (s06-01) ✓. **Nhưng lá cây s06-01a nay chỉ đếm nút chỉ mục, không còn phần $m$ lần đọc bản ghi.** Hình con "đi dọc chuỗi lá" vẫn chưa có. | Biểu đồ s06-01 nói chi phí tăng theo $m$. Cây nói chi phí gần như không đổi ($\lfloor m/10\rfloor$). Sinh viên thấy hai trang mâu thuẫn. → *không rút ra được (s06-01 với s06-01a).* |
| TRỘN | Hai con trỏ đi trên hai danh sách tăng. | Hình con "hai con trỏ" **vẫn nằm dưới đồ thị khoảng** (s06-01). Lá TRỘN có ở s06-01a ✓ | Dùng khi "không ít giá trị" ✓ |
| Bitmap | AND từng từ máy của hai hàng bit. | Hình con "AND từng từ", lá $\lceil n_r/w\rceil$ AND ✓. $w$ là gì: *không rút ra được (s06-01a, s06-02)*. | Dùng khi ít giá trị ✓. Ngưỡng "ít" bao nhiêu: *không rút ra được*. |
| Chỉ mục đảo | Mỗi từ khóa một danh sách định danh tăng. | Lá "từ khóa → chỉ mục đảo" ✓. Hình con "danh sách tăng" ở s06-01 vẫn không ghi tên cấu trúc. | Điều kiện $64m<n_r$ (s06-02): con số 64 *không rút ra được*. |
| **CHỌN-CẤU-TRÚC** (thuật toán của mạch) | Theo loại truy vấn chọn một chỉ mục và tính chi phí; không rẻ hơn quét thì quét; cuối cùng xét mốc 10 ms. | Kể được theo cây ✓, nay có cả bước 10 ms ✓. **Chạy tay cây trên s06-01b vẫn chỉ ra đúng 2/5 dòng, và một dòng nay cho ra quyết định ngược** (bảng dưới). | Mới so với các mạch trước: một thủ tục gộp mọi cấu trúc ✓ |

**Thử chạy cây s06-01a trên từng dòng của s06-01b:**

| Dòng | Đường trên cây | Kết quả so với trang |
|---|---|---|
| giảng viên, ID = 76766 | một khóa → băm $1+c=1$ khối → 4,1 < 4,4 → băm → ✓ | Khớp. Riêng 4,4 phải nhớ từ s01-08. |
| El Said tới Kim | khoảng → $3+\lfloor4/\lceil3/2\rceil\rfloor+1=6$ nút → 24,6 ms ≥ 4,4 → quét | Quyết định khớp, nhưng **số lệch**: trang ghi 20,5, tức 5 nút thực tế của s02-17 ($3_a+1_c+1_d$). Trang cũng không ghi cây giảng viên có bậc $n=4$. → *không rút ra được (s06-01b).* |
| Finance, lương 80 000 | nhiều điều kiện → ít giá trị? (7 khoa) → bitmap: 1 AND + 1 khối bản ghi (khối 3) → 1 lần đọc ≈ 4,1 < 4,4 → **chỉ mục** | **Ngược với trang** (trang ghi 12,3 → quét). Lá thiếu 2 lần đọc hai bitmap hoặc hai danh sách (8,2 ms, s05-03a, s04-05). Bản trước chỉ là "không so được"; bản này dẫn tới kết luận sai. |
| `takes`, khóa chính | một khóa → băm 4,1 hoặc B+-Tree 20,5 | Trang ghi **B+-Tree 8,2**. Cây không có đệm, không có lý do bỏ băm. → *không rút ra được.* |
| grade = 'A' | Nhánh "khớp nhiều" không có trên cây. Nếu đi "một khóa": $h_i+1=5$ khối, 20,5 < 44 → **chỉ mục** | **Ngược với trang** (quét). Lá "một khóa" ngầm coi khóa là duy nhất ($m=1$). Nếu đi "khoảng": $4+\lfloor2000/10\rfloor+1=205$ nút, khác số 109 nút ở s06-01. → *không rút ra được.* |

### 3. Từng công thức

- **Cột "định vị + truyền" và $(4+m)\cdot4{,}1$** (s06-01): kể được ✓. Trang vẫn chưa nói khi có đệm thì ngưỡng thành $(1+m)\cdot4{,}1\le44\iff m\le9$.
- **Chú thích grade** (s06-01):
  - "⌈2 000/19⌉ = 106", "109 = 3 + 106" kể được ✓;
  - "n = 20: lá ≤ 19" vẫn đứng sau chỗ dùng số 19;
  - nguồn của $m=2\,000$: *không rút ra được (s06-01)*.
- **Lá cây** (s06-01a), mỗi lá đo một thứ khác nhau:

  | Lá | Đo cái gì |
  |---|---|
  | $1+c$; $h_i+1$ | **số khối** |
  | $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | **số nút chỉ mục**. Ba số hạng là "gốc tới lá, lá giữa, lá cuối" (s02-17), nhưng trang không chú thích; $n$ là bậc cây cũng không ghi. |
  | $\lceil n_r/w\rceil$ AND + $b_i$ | **phép AND cộng với số khối** |
  | $\le\lvert L_1\rvert+\lvert L_2\rvert-1$ + $b_i$ | **phép so cộng với số khối** |
  | $q\,t_S+\sum b_i t_T$; $t_S+b_rt_T$ | **ms** |

  Ô "đọc ≥ quét?" đem một số đếm so với ms. Hệ số "×4,1 ms mỗi lần đọc rời" không có trên trang. → *không rút ra được (s06-01a).*
- **Ký hiệu $b_i$ bị dùng cho hai thứ trên cùng một trang:**
  - ở lá bitmap và lá TRỘN, "$b_i$, khối bản ghi";
  - ở lá chỉ mục đảo $q\,t_S+\sum b_it_T$ và trong chú giải s06-02, "$b_i$: khối $L_i$".

  Sinh viên không biết hiểu theo nghĩa nào. → *không rút ra được (s06-01a, s06-02).*
- **$\le4+\lfloor8/10\rfloor+1=5$ nút, 24,7 ms** (s06-02):
  - 5 nút kể được;
  - $24{,}7=20{,}5+4{,}2$: phần lấy bản ghi không có trên trang;
  - số 10 $=\lceil(n-1)/2\rceil$ chưa được chú giải.

  → *không rút ra được.*
- **8,2⁺ của TRỘN, bitmap, chỉ mục đảo** (s06-02): chú giải ⁺ "chưa kể bản ghi" có ✓. Nhưng 8,2 = đọc hai danh sách hoặc hai bitmap thì trang không nói. Cây s06-01a lại bỏ đúng phần 8,2 này. → *không rút ra được.*
- **$\lceil10\,000/32\rceil=313$ AND; $64m<n_r$** (s06-02): 32 bit một từ máy và 64 bit một định danh vẫn chưa được chú giải. → *không rút ra được.*
- **$2h_i+1$, 9 nút** (s06-03): kể được ✓.

**Kết luận phần kể lại.** Sinh viên nay kể được **ý đồ** và **hai câu hỏi** của thủ tục. Nhưng **chạy tay** cây trên ví dụ của chính mạch thì vẫn hỏng, vì ba lý do:

1. Mỗi lá một đơn vị, và cách đổi sang ms không có trên trang.
2. Lá "một khóa" và lá "khoảng" nay đều không có số hạng $m$ lần đọc bản ghi, trong khi s06-01 và s06-02 chứng minh rằng $m$ quyết định tất cả.
3. Lá nhiều điều kiện thiếu phần đọc hai danh sách. Vì thế dòng Finance và dòng grade cho ra **quyết định ngược** với bảng s06-01b.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| s06-01a: thêm ô cuối "≤ 10 ms?" | **Đã làm, tốt** | Hai tiêu chí nay tách rõ, ✓/✗ có nghĩa ngay trên cây. |
| s06-01a: mọi lá cùng đơn vị ms, kèm số cho `takes` | **Làm theo hướng khác, chưa đạt** | Thêm "+ $b_i$ khối bản ghi" là đúng ý (kể tới bản ghi). Nhưng: lá khoảng chuyển sang đếm nút nên mất $m$; lá nhiều điều kiện vẫn cộng phép toán với khối; không có hệ số 4,1 ms; $b_i$ trùng nghĩa. Đổi "chi phí" thành "đọc" chưa giải quyết được việc lệch đơn vị. |
| s06-01a: ô "ước lượng $m$", nhánh đệm $k$, tách phân cụm, tiêu chí băm hay B+-Tree, ngưỡng "ít giá trị" | **Chưa làm** | Đây chính là các chỗ làm dòng 4 và dòng 5 của s06-01b không chạy được. |
| s06-01a: mã giả `CHỌN-CẤU-TRÚC` có hàm con có tên | **Chưa làm** | — |
| s06-01a: hiện dần theo tầng | **Chưa làm** | `mach.md` không có ⟨bấm⟩ nào trên trang này. |
| s06-01b: chú thích ✓/✗ | **Đã làm** | Gộp vào tiêu đề "Chọn; ✓: ≤ 10 ms". Đủ dùng; tách thành cột riêng sẽ rõ hơn. |
| s06-01b: số khối, El Said 28,7, phân tích Finance, giả định của `takes`, Nhánh của grade, dòng $m=5$, cây thu nhỏ, thanh ms | **Chưa làm** | — |
| s06-01: cột ma 52 ms, dời hình "hai con trỏ", ghi tên dưới "danh sách tăng", đường có đệm, Kết luận hai tiêu chí, nguồn của $m$ | **Chưa làm** | Trang không đổi qua hai vòng. |
| s06-02: sửa dàn trang | **Đã làm** | ✓ |
| s06-02: chú giải $w$, 64, 10; tách 24,7 và 8,2; đơn vị "phép so"; giả thiết của $m>6$ | **Chưa làm** | — |
| s06-00, s06-04, s06-03 | **Chưa làm** | — |

**Nhận định chung.** Vòng này làm đúng một việc quan trọng: tách hai tiêu chí bằng ô "≤ 10 ms?". Nhưng việc đổi lá "khoảng" sang công thức đếm nút là **một bước lùi**. Lá này nay mâu thuẫn với ô phải của s06-01 ("Khoảng, không phân cụm", $(4+m)\cdot4{,}1$) và với dòng thứ hai của mục khoảng ở s06-02. Cây cũng mất khả năng giải thích dòng grade, tức chính ví dụ minh họa câu chủ đề "giả thiết hỏng".

---

## Vấn đề còn lại theo trang

### lec12-s06-00
- Câu chủ đề chỉ nói tới "400 khối". Đề xuất: "Chỉ mục thắng quét khi giả thiết đúng **và bảng đủ lớn**; **chỉ tra điểm có băm hoặc có đệm mới dưới 10 ms**."
- Phụ đề: "loại truy vấn · giả thiết · quét 44 ms · **mục tiêu 10 ms**".

### lec12-s06-01 (không đổi qua hai vòng)
1. Thay nhãn "khoảng 52 ms, 480 thùng liền" bằng một **cột ma nét đứt** cao 52 ms ngay cạnh cột băm, đỉnh vượt vạch 44 ms. Ghi nhãn "băm cho khoảng: 4 + 48 (s03-10)".
2. Dải "nhớ lại cách chạy":
   - dời hình "hai con trỏ" sang dưới ô Nhiều điều kiện, ghi nhãn "TRỘN";
   - đổi nhãn "danh sách tăng" thành "chỉ mục đảo";
   - thêm hình con "xuống lá đầu → đi dọc chuỗi lá → m mũi tên tới các khối rời" dưới đồ thị khoảng.
3. Thêm đường mảnh $(1+m)\cdot4{,}1$ (đệm ba mức), cắt mức quét ở $m=9$.
4. Viết lại Kết luận cho cùng khung với cây: "**Rẻ hơn quét:** một khóa luôn; khoảng khi $m\le6$ (đệm rỗng) hoặc $m\le9$ (có đệm); nhiều điều kiện: giao định danh trước. **Dưới 10 ms:** chỉ băm 4,1 và B+-Tree có đệm 8,2."
5. Chú thích grade: đưa dòng "n = 20: lá ≤ 19" lên đầu. Thêm "$m=2\,000$: giả định 20 % của 10 000". Ghi rõ "lá đầy" để phân biệt với công thức lá nửa đầy của cây.

### lec12-s06-01a
1. **Đổi mọi lá sang ms, cùng một quy tắc:** "chi phí = (số lần đọc rời) × 4,1 ms + phần đọc liền". Ghi quy tắc này một lần ở góc trang. Danh sách lá cụ thể ở Đề xuất 1.
2. **Đưa $m$ trở lại lá:**
   - lá khoảng, không phân cụm: "nút đi qua + $m$ bản ghi rời";
   - lá khoảng, phân cụm: "nút đi qua + $t_S+\lceil m/f_r\rceil t_T$";
   - nhánh "một khóa" tách thành "khóa duy nhất ($m=1$)" và "giá trị lặp (dùng lá khoảng)". Nhờ vậy grade = 'A' có đường đi trên cây.
3. **Lá nhiều điều kiện:** "đọc 2 bitmap hoặc 2 danh sách: $2\cdot4{,}1=8{,}2$ + $b_\cap\cdot4{,}1$ khối của phần giao". Số AND hoặc phép so ghi nhỏ bên dưới, kèm nhãn "trong bộ nhớ, ≈ 0 ms". Đặt tên mới $b_\cap$ để không trùng với $b_i$ = khối $L_i$.
4. **Ô so sánh:** đổi "đọc ≥ quét?" thành "**ms chỉ mục ≥ ms quét?**".
5. **Tiêu chí giữa hai lá cùng nhánh:**
   - "băm nếu cột chỉ bị hỏi điểm; B+-Tree nếu cột còn bị hỏi khoảng";
   - "ít giá trị? ($64m\ge n_r$: bitmap gọn hơn)".
6. **Nhánh đệm:** ghi "$k$ mức trên ở đệm, bỏ $k$ lần đọc" trên hai lá B+-Tree.
7. **Ứng dụng thực tế:** một dòng dưới gốc, "bộ tối ưu truy vấn: ước lượng $m$ từ thống kê cột → tính chi phí mỗi phương án → chọn rẻ nhất".
8. **Lượt bấm:**
   - bấm 1: gốc và bốn nhánh;
   - bấm 2: lá kèm công thức;
   - bấm 3: số ms cho `takes`;
   - bấm 4: ô so với quét;
   - bấm 5: ô 10 ms.

### lec12-s06-01b
1. Thêm số khối: "giảng viên, 4 khối" và "`takes`, 400 khối". Thiếu số khối thì cột Quét (4,4 và 44) không kiểm được.
2. Dòng El Said: ghi nguồn số, ví dụ "5 nút (s02-09) · 4,1 = 20,5". Hoặc theo công thức lá đã sửa: "5 nút + 4 bản ghi rời = 36,9". Cách nào cũng phải khớp với lá cây.
3. Dòng Finance: ghi "$L_1$, $L_2$, khối 3: $3\cdot4{,}1=12{,}3$".
4. Dòng `takes` khóa chính: ghi giả định "chỉ có B+-Tree trên ID (cột còn bị hỏi khoảng), đệm ba mức".
5. Dòng grade: đổi Nhánh "khớp nhiều" (không có trên cây) thành "một khóa, lặp, $m=2\,000$".
6. Đổi nhãn Nhánh "hội" thành "nhiều điều kiện" cho khớp với cây.
7. Thêm dòng khoảng trên `takes` với $m=5$: $(4+5)\cdot4{,}1=36{,}9<44$ → B+-Tree ✗. Đây là dòng duy nhất cho thấy "rẻ hơn quét" khác với "đạt 10 ms".
8. Lượt bấm hiện từng dòng đã có ✓. Thêm cây thu nhỏ có tô đường đi (xem Đề xuất 2).

### lec12-s06-02
1. Chú giải thêm: "$w=32$: bit một từ máy · 64: bit một định danh · $10=\lceil(n-1)/2\rceil$, $n=20$".
2. Cột ms:
   - "24,7 = 20,5 + 4,2 (lấy bản ghi, ≤ 2 khối liền)";
   - "8,2⁺ = đọc 2 danh sách hoặc 2 bitmap".
3. Dòng TRỘN: thêm đơn vị "phép so".
4. Dòng cuối: đổi "khớp nhiều" thành "mọi loại, $m$ lớn". Giả thiết ghi "$m>6$ (không phân cụm, đệm rỗng)".

### lec12-s06-04
1. Câu 2: ghi "không phân cụm, **đệm rỗng**: $(4+8)\cdot4{,}1=49{,}2>44$ → quét". Khi có đệm, $(1+8)\cdot4{,}1=36{,}9<44$ thì chỉ mục thắng.
2. Lời giải chưa "nêu kết quả đã dùng" như chính đề yêu cầu. Ghi kèm mã trang, ví dụ (s02-17), (s05-03b).
3. Thêm biến thể $n_r=10^6$, mỗi danh sách $10^3$: bitmap 31 250 AND, TRỘN ≤ 1 999 phép so → chọn TRỘN. Biến thể này làm nhánh "ít giá trị?" của cây có nghĩa.

### lec12-s06-03
Thêm một lượt bấm gợi ý: "`takes` có 6 thuộc tính → 63 tổ hợp; chèn 1 bản ghi ghi tới $63\cdot9=567$ nút ≈ 2,3 s, so với mục tiêu 10 ms".

### lec12-s06-05, lec12-s06-06
Ổn.

---

## Kiểm trình tự NT-DSFA-14

Thuật toán của mạch là **CHỌN-CẤU-TRÚC**. Đây là thuật toán tổng hợp, đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp), kèm bài toán, ví dụ và bài tập.

| Bước | Hiện có | Chỗ lệch |
|---|---|---|
| Bài toán | Câu hỏi "dưới 10 ms?" ở s06-01b | Đứng **sau** cả bằng chứng (s06-01) lẫn thủ tục (s06-01a). Câu hỏi gốc ở s01-05 ("bảng 400 khối, 100 truy vấn mỗi giây…") không được nhắc lại ở đầu mạch. |
| Ví dụ | 5 truy vấn ở s06-01b | Đóng vai chạy tay, nên mạch không có ví dụ mở đầu. Thiếu số khối, thiếu dòng khoảng trên `takes`, thiếu dòng từ khóa. |
| Ứng dụng thực tế | Không có | Không nói đây là việc của **bộ tối ưu truy vấn** (ước lượng $m$, so chi phí, chọn kế hoạch). |
| Tính chất (có chứng minh) | Ngưỡng $m\le6$ (s06-01) | Thiếu hai tính chất ngắn, có chứng minh một dòng, giải thích đúng hai bài học của s06-01b. **(T1) bảng nhỏ:** mọi phương án cần ≥ 2 lần đọc rời tốn ≥ 8,2 ms; quét tốn $4+0{,}1\,b_r<8{,}2\iff b_r\le41$. Bảng giảng viên 4 khối nên El Said và Finance chọn quét. **(T2) cận dưới theo kích thước kết quả:** mọi cách phải đọc ≥ $\lceil m/f_r\rceil$ khối, nên tốn ≥ $t_S+\lceil m/f_r\rceil t_T$. Với grade, ≥ $4+80\cdot0{,}1=12>10$ ms, nên ✗ với **mọi** cấu trúc. Thiếu cả ngưỡng khi có đệm ($m\le9$). |
| Ý tưởng | s06-00, Kết luận s06-01a | Tốt ✓ |
| Mã giả, chạy tay | Cây (s06-01a), rồi bảng (s06-01b) | **Không có mã giả** với hàm con có tên. Cây không có lượt bấm. Cây chạy ra sai 2/5 dòng. Bảng chạy tay không tô đường đi trên cây. |
| Cài đặt | Không có | Thiếu các lưu ý: $m$ lấy từ thống kê; ≤ 111 nút trong phải nằm ở đệm; mỗi bảng chỉ có một chỉ mục phân cụm; đổi mọi chi phí ra ms trước khi so. |
| Đánh giá | s06-02 | Là bảng chi phí của từng cấu trúc, **không phải đánh giá thủ tục chọn**. Thiếu chi phí của chính thủ tục (tỉ lệ với số chỉ mục dùng được, tính trong bộ nhớ). Thiếu bộ nhớ (bitmap $(n_A+1)n_r$ bit) và chi phí chèn. Tốt nhất / xấu nhất mới chỉ có ở TRỘN. |
| Cải tiến | Không có | Có thể nêu: giữ đệm (ngưỡng từ 6 lên 9); chỉ mục phân cụm cho khoảng; dữ liệu lớn hơn thì lựa chọn đổi (biến thể $n_r=10^6$). |
| Bài tập | s06-04, s06-03 | Câu 2 của s06-04 mơ hồ về đệm. s06-03 chưa có gợi ý bằng số. |

**Thứ tự đề xuất:** s06-00 → s06-01b ở dạng câu hỏi (chỉ cột Truy vấn, Bảng, số khối) → s06-01 (bằng chứng) → trang tính chất T1, T2 (có thể gộp vào s06-01) → s06-01a (cây + mã giả, dòng "bộ tối ưu truy vấn") → s06-01b ở dạng lời giải → s06-02 → s06-04 → s06-03 → s06-05 → s06-06.

---

## Đề xuất (theo thứ tự ưu tiên)

### Đề xuất 1. s06-01a: sửa lá cho chạy ra đúng số, đặt mã giả bên cạnh

**Hình.** Cây giữ bố cục hiện tại, thu về khoảng 55 % chiều rộng ở bên trái. Góc trên ghi quy tắc "1 lần đọc rời = 4,1 ms; đọc liền $b$ khối = $4+0{,}1\,b$". Mỗi lá hai dòng: dòng trên là công thức, dòng dưới là số ms cho `takes` (chữ cam).

| Lá | Công thức | `takes` |
|---|---|---|
| một khóa, duy nhất → băm | $(1+c)\cdot4{,}1$ | 4,1 |
| một khóa, duy nhất → B+-Tree | $(h_i-k+1)\cdot4{,}1$ | 20,5 ($k=0$); 8,2 ($k=3$) |
| khoảng hoặc giá trị lặp, không phân cụm | $(\text{nút đi qua}-k+m)\cdot4{,}1$ | $m=6$: 41; grade: ≥ 8 646,9 |
| khoảng, phân cụm | $\text{nút}\cdot4{,}1+t_S+\lceil m/f_r\rceil t_T$ | $m=8$: 24,7 |
| nhiều điều kiện | $8{,}2+b_\cap\cdot4{,}1$ (AND hoặc phép so ghi nhỏ, ≈ 0 ms) | bitmap 8,2 + … |
| từ khóa | $q\,t_S+\sum b_it_T+b_\cap\cdot4{,}1$ | — |
| quét | $t_S+b_rt_T$ | 44 (giảng viên: 4,4) |

Thêm ô "ước lượng $m$" ngay dưới gốc, và ô "rẻ nhất ≥ quét (ms)?" thay cho "đọc ≥ quét?".

**Mã giả bên phải.** Mỗi dòng cùng màu với ô tương ứng trên cây:

```
CHỌN-CẤU-TRÚC(Q, R)              ▷ bộ tối ưu truy vấn
  m ← ƯỚC-LƯỢNG-M(Q, R)          ▷ thống kê cột
  tốt ← QUÉT; c* ← t_S + b_r·t_T  ▷ takes 44; giảng viên 4,4
  với mỗi chỉ mục I dùng được cho Q:
    c ← CHI-PHÍ(I, Q, m)         ▷ ms, theo bảng lá
    nếu c < c*: tốt ← I; c* ← c
  trả tốt, (c* ≤ 10 ms)          ▷ ✓ / ✗
```

**Dòng dưới cùng:** "Độ phức tạp: một lần CHI-PHÍ cho mỗi chỉ mục, tính trong bộ nhớ, không đọc đĩa."

### Đề xuất 2. s06-01b: chạy tay trên cây thu nhỏ, có thanh ms

**Hình.** Góc trái trên đặt bản sao s06-01a thu nhỏ còn khoảng 30 %. Mỗi lượt bấm hiện một dòng của bảng, và đường đi của dòng đó trên cây được tô cam.

**Bảng:**

| Truy vấn | Bảng | Đường trên cây | Chỉ mục (ms) | Quét | Chọn | ≤ 10 ms |
|---|---|---|---|---|---|---|
| ID = 76766 | giảng viên, 4 khối | một khóa → băm | 4,1 | 4,4 | băm | ✓ |
| El Said tới Kim | giảng viên, 4 khối | khoảng → B+-Tree | ≥ 20,5 | 4,4 | quét | ✓ (T1) |
| Finance ∧ 80 000 | giảng viên, 4 khối | nhiều điều kiện | 8,2 + 4,1 = 12,3 | 4,4 | quét | ✓ (T1) |
| ID = v | `takes`, 400 khối, chỉ B+-Tree, đệm ba mức | một khóa → B+-Tree, $k=3$ | 8,2 | 44 | B+-Tree | ✓ |
| ID trong khoảng, $m=5$ | `takes` | khoảng, $k=0$ | 36,9 | 44 | B+-Tree | ✗ |
| grade = 'A' | `takes` | giá trị lặp, $m=2\,000$ | ≥ 8 646,9 | 44 | quét | ✗ (T2) |

**Cột thanh ms.** Mỗi dòng có hai thanh ngang mảnh trên cùng thang 0–50 ms:
- thanh trên là chỉ mục, thanh dưới là quét;
- vạch đứt ở 10 ms, vạch liền ở 44 ms;
- thanh được chọn viền đậm; phần vượt 10 ms tô đỏ nhạt;
- dòng grade có mũi tên ra ngoài khung, nhãn "≥ 8 646,9".

**Câu chốt:** "Bảng nhỏ: quét thắng (T1). Kết quả lớn: không cấu trúc nào dưới 10 ms (T2). Rẻ hơn quét chưa đủ."

### Đề xuất 3. Trang tính chất (hoặc một dải dưới s06-01)

Hai khung nhỏ, mỗi khung một hình:

- **T1, bảng nhỏ.**
  - Trục ngang là $b_r$ từ 0 tới 60 khối. Đường quét $4+0{,}1\,b_r$; đường ngang 8,2 ("≥ 2 lần đọc rời"); đường ngang 4,1 ("băm, 1 lần đọc").
  - Giao điểm ở $b_r=42$; vùng $b_r\le41$ tô nhạt, ghi "quét thắng mọi cách ≥ 2 lần đọc rời".
  - Chấm "giảng viên, 4 khối" nằm trong vùng tô.
- **T2, cận dưới theo kết quả.**
  - Thanh $t_S+\lceil m/f_r\rceil t_T$ cho grade: 4 + 8 = 12 ms, đỉnh vượt vạch 10 ms.
  - Ghi "mọi kế hoạch phải đọc ít nhất 80 khối kết quả".

### Đề xuất 4. s06-01: làm các việc còn tồn
Các mục 1–5 ở phần lec12-s06-01 bên trên. Ưu tiên: Kết luận viết theo khung hai tiêu chí; cột ma 52 ms; dời hình "hai con trỏ".

### Đề xuất 5. s06-02, s06-00, s06-04, s06-03
Các mục đã liệt kê ở phần theo trang. Ưu tiên chú giải $w=32$, 64, 10 và tách thành phần của 24,7 và 8,2.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

**Lý do so với vòng trước:**

- **Ý đồ của mạch giữ 8,0.** Hai tiêu chí đã có tên trên cây, và ✓ đã có chú thích. Nhưng s06-00 và Kết luận ở s06-01 chưa theo, và bài học "bảng nhỏ thì quét" chưa có trên trang, nên chưa đạt điều kiện từ 9 trở lên.
- **Hiểu trực quan thuật toán giữ 7,5.** Ô 10 ms là điểm cộng. Bù lại, lá khoảng mất $m$, và chạy tay cây nay cho quyết định ngược ở dòng Finance và dòng grade.
- **Liên kết ví dụ–toán giảm 0,5.** Lá khoảng (đếm nút) mâu thuẫn với $(4+m)\cdot4{,}1$ ở s06-01 và s06-02. $b_i$ mang hai nghĩa trên cùng một trang. Các số 20,5 (El Said), 8,2 (`takes`), 24,7, 12,3 vẫn không truy được từ trang, nên ý 3 chưa đầy đủ.
- **Mạch dẫn dắt, Trực quan hóa, Từ lý thuyết đến thuật toán giữ nguyên.** s06-01 và s06-01b gần như không đổi. Vẫn chưa có mã giả và chưa có lượt bấm trên cây.
- **Cân bằng trực giác–chứng minh giữ 6,5.** Chưa có tính chất mới: bảng nhỏ (T1), cận dưới theo kết quả (T2), ngưỡng khi có đệm.

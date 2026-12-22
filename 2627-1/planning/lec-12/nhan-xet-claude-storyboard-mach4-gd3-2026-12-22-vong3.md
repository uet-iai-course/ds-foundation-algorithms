# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard mạch 4, Bài 12 (vòng sau chỉnh sửa): chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp

**Nhận định chung.** Bản này sửa được lỗ hổng lớn nhất của vòng trước. Ý then chốt "số nhỏ hơn không có ở danh sách kia" giờ có ngay trên mặt trang, ở câu ý tưởng `s04-02` và ở hàng "duy trì" của `s04-05`. Mốc so sánh "lọc sau: khối 1, 3, 4; giao trước: khối 4" đã trở lại `s04-01`. Đáp án bài tập không còn lộ ở `s04-04`. Trên hình chạy tay, các nhãn ①–⑤ mang tên nhánh, và `s04-05` thay số của lần so ④ ngay trong ô.

Theo quyết định ĐG6 bác, dải $\cup$ và lượt 7 bị bỏ. Hệ quả là trong cả mạch 4, ba dòng xuất của listing chưa lần nào xuất ra số: `xuất L₂[j]`, `xuất L₁[i..]` và `xuất L₂[j..]`. Phép $\cup$ cũng không gắn với truy vấn nào. Ngoài ra còn ba chỗ hở:

- Lý do "1 định vị mỗi danh sách" đã chuyển xuống ghi chú diễn giả. Mặt trang `s04-05` không nhắc lại, dù cột "Quyết định" ghi là có.
- Lý do $b_1=b_2=1$ không có trên mặt trang.
- Phần giải nghĩa "tăng nghiêm ngặt" đã bị bỏ, trong khi bài tập `s04-06` hỏi đúng giả thiết này.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `lec12-s04-00` … `lec12-s04-06`.)*

### 1.1 Ý đồ của phần này

> Một truy vấn có hai điều kiện, "khoa Comp. Sci." và "lương từ 90 000". Chỉ mục của mỗi điều kiện cho một tập định danh: $[1,7,11]$ và $[2,11,4]$; tập sau phải xếp lại thành $[2,4,11]$. Nếu đọc bản ghi theo một điều kiện rồi lọc, phải đọc khối 1, 3, 4. Nếu giao hai danh sách trước, chỉ phải đọc khối 4. Phép trộn hai con trỏ tính giao, hợp, hiệu trong một lượt. Mạch đi qua: tính chất của bài toán, ý tưởng và mã giả TRỘN, chạy tay, cài đặt, tính đúng và chi phí, rồi bài tập.

Những chỗ sinh viên không kể lại được:

- **Phép hợp dùng cho truy vấn nào.** Truy vấn "hoặc" ứng với $\cup$: không rút ra được từ trang chiếu (`s04-00`, `s04-01`, `s04-02`). Phép hiệu có truy vấn đi kèm ("sau và: hiệu", hàng 5 `s04-01`). Phép giao có truy vấn đi kèm một cách ngầm định, qua tiêu đề cột của `s04-01`. Phép hợp thì không có truy vấn nào.
- **Vì sao chỉ mục lương trả $[2,11,4]$, chưa xếp.** Không rút ra được từ trang chiếu (`s04-01`). Mặt trang không có ba mức lương 90 000, 92 000, 95 000, nên sinh viên không làm được việc "giải thích vì sao danh sách lương phải xếp lại".
- **TRỘN chạy ở đâu trong hệ thật.** Không rút ra được từ trang chiếu của mạch 4 (`s04-00` … `s04-06`). Nội dung này chỉ có ở `s01-10`, cách khoảng 40 trang.
- **Lợi ích "giao trước".** Kể được: 1 khối thay vì 3 (`s04-01`). Đây là chỗ tiến bộ so với vòng trước.

### 1.2 Thuật toán

**TRỘN (thuật toán chính)**

- **Ý tưởng trong một câu.** "Số nhỏ hơn không có ở danh sách kia: xuất theo phép toán, tiến con trỏ của nó." Kể được (`s04-02`). Câu bỏ mất vế lý do ("vì hai danh sách tăng"), nên không nối lại với tính chất "xếp theo định danh" của `s04-01`. Trường hợp bằng nhau chỉ có ở chú thích `▷` của listing.
- **Từng bước, kể bằng lời.**
  - Đặt hai con trỏ ở đầu hai danh sách.
  - Nếu hai số bằng nhau, số đó có ở cả hai danh sách. Giao và hợp xuất nó, hiệu bỏ qua. Cả hai con trỏ tiến.
  - Nếu số bên trái nhỏ hơn, số đó chỉ có ở $L_1$. Hợp và hiệu xuất nó. Con trỏ trái tiến.
  - Nếu số bên phải nhỏ hơn, số đó chỉ có ở $L_2$. Chỉ hợp xuất nó. Con trỏ phải tiến.
  - Khi một danh sách hết: hợp xuất phần còn lại của cả hai danh sách, hiệu xuất phần còn lại của $L_1$.

  Năm bước kể được nhờ listing, ba chú thích `▷` và bảng ✓ (`s04-02`). Hình `merge-run` (`s04-03`) cho thấy bước 1–4 chạy với $\cap$ và $\setminus$. **Không thấy chạy trên trang chiếu** (`s04-03`): việc $\cup$ xuất số ở nhánh "$L_2$ nhỏ hơn" (lượt ②, ③ không xuất gì), và bước *xử lý phần còn lại* với phần còn lại khác rỗng (lớp 6: "cả hai hết"). Sinh viên chỉ đọc được quy tắc từ listing, chưa thấy quy tắc chạy.
- **Vì sao TRỘN giải được bài toán.** Rút ra được một phần (`s04-02`, `s04-05`). Mặt trang có phát biểu "nhỏ hơn: không thuộc bên kia ($7\notin L_2$)" và "($1,2,4<7$)". Chuỗi lập luận còn thiếu nửa sau: các số của $L_2$ từ con trỏ trở đi không nhỏ hơn 11, tức lớn hơn 7, vì danh sách tăng. Vế này không rút ra được từ trang chiếu (`s04-05`).
- **Vì sao đầu vào phải tăng nghiêm ngặt.** Không rút ra được từ trang chiếu (`s04-02`, `s04-04`, `s04-05`). Cụm từ này xuất hiện ba lần nhưng không được giải nghĩa. Trang cũng không chỉ ra bước nào dùng nó (trường hợp bằng nhau: số không lặp lại). Vậy mà `s04-06` hỏi đúng điều này.
- **Khác cách làm trước ở đâu.** Ở mức khối thì kể được: "lọc sau: khối 1, 3, 4" so với "giao trước: khối 4" (`s04-01`). Ở mức phép so thì không rút ra được từ trang chiếu (`s04-03`, `s04-05`): trang không có mốc nào cho biết "5 phép so" là nhiều hay ít.

**Bước phụ "xếp lại danh sách của điều kiện khoảng"** (`s04-01` hàng 1, `s04-04` hàng "đầu vào"). Trang cho biết phải xếp, nhưng không cho biết vì sao (xem 1.1). Cụm "khoảng: xếp trước" ở `s04-04` quá cụt: sinh viên khó hiểu "khoảng" là "danh sách do điều kiện khoảng trả về".

### 1.3 Công thức chính

- **Số phép so, từ $\min(|L_1|,|L_2|)$ tới $|L_1|+|L_2|-1$** (`s04-05`).
  - Cận trên kể được nhờ câu "Trực quan. Mỗi phép so tiến ít nhất một con trỏ."
  - Vì sao trừ 1 (lần so cuối tiến cả hai con trỏ, hoặc để lại ít nhất một số): không rút ra được từ trang chiếu (`s04-05`, `s04-03` lớp 6). Ngoặc "5 = 3 + 3 − 1" trên hình chỉ cho thấy đẳng thức, không cho thấy lý do.
  - Mức ít nhất xảy ra với đầu vào nào (ví dụ $L_1=L_2$): không rút ra được từ trang chiếu (`s04-05`).
- **$2t_S+(b_1+b_2)t_T$** (`s04-05`).
  - (1) "hai định vị": một lần cho mỗi danh sách. Vì sao chỉ một lần, tức danh sách lưu liền nhau: không rút ra được từ trang chiếu (`s04-05`). Hàng "liền nhau: 1 định vị" đã rời `s04-04`, và câu "nhắc ở `s04-05`" ở cột Quyết định không đúng với mặt trang. Đây là bước lùi so với bản trước.
  - (2) "truyền hai danh sách": kể được.
  - Vì sao $b_1=b_2=1$: không rút ra được từ trang chiếu (`s04-05`).
  - 8,2 ms nói về cái gì: kể được là thời gian đọc hai danh sách. So 8,2 ms với gì, và tổng thời gian khi tính cả khối 4: không rút ra được từ trang chiếu (`s04-05`).
- **Bất biến** (`s04-05`).
  - Vế "đã vượt qua $<\min$" kể được. Ví dụ "$1,2,4<7$" ở ngay trong ô, khớp ô xám của hình `s04-03`.
  - Vế "đã xuất đúng" còn mơ hồ: "đúng" ở đây là mỗi giá trị một lần, theo thứ tự tăng. Trang không nói rõ.

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s04-00` | Sửa "danh sách đã xếp", vì mâu thuẫn với $[2,11,4]$ | Đã làm | Tốt. |
| `s04-00` | Thêm vai trò trong hệ thật | Bác (M4-2) | Vẫn lệch bước 3. Xem mục 4 để có cách tốn rất ít chữ. |
| `s04-01` | Nêu câu truy vấn và thứ tự trả về | Làm một phần: truy vấn lên tiêu đề cột | Truy vấn đã rõ. Còn thiếu chữ "và" và lý do $[2,11,4]$ chưa xếp (mức lương). |
| `s04-01` | Đưa lại "lọc sau: khối 1, 3, 4" | Đã làm | Tốt. Ý đồ của mạch giờ kể được. |
| `s04-01` | Hàng 5 nói đủ hai mặt của phủ định | Đã làm, nhưng quá cụt | "riêng: mọi định danh" thiếu động từ, và thiếu chữ "còn tồn tại", là chỗ cốt lõi của tính chất (9 bản ghi, còn 8 sau khi xóa bản ghi 4). |
| `s04-01` | "(mạch 5)"; hình 12 ô | Bác (M4-6, M4-8) | Chấp nhận. Mục 4 đề xuất một dải số khối gắn vào hình có sẵn ở `s04-03`, không thêm hình mới. |
| `s04-01` | "Việc của sinh viên" thành việc thật | Làm một phần | Việc "giải thích vì sao phải xếp lại" là việc thật, nhưng mặt trang không có dữ kiện để làm. "Sản phẩm" ($[2,4,11]$, khối 4) vẫn in sẵn trên bảng. |
| `s04-02` | Câu ý tưởng có lý do | Đã làm | Tốt, là thay đổi quan trọng nhất. Còn thiếu "vì hai danh sách tăng". |
| `s04-02` | Chú thích `▷` cho ba nhánh | Đã làm (ở dòng nhánh, không ở dòng xuất) | Tốt. Fragment gọi cùng tên. |
| `s04-02` | Bỏ "(không trùng)" để bù chữ | Đã làm | Hệ quả xấu: "tăng nghiêm ngặt" không còn giải nghĩa ở đâu (mục 1.2). Trang đang ở khoảng 28/40 chữ, nên không cần bù. |
| `s04-03` | Lượt 7 đảo VD 12.5 để chạy `xuất L₁[i..]` | Bỏ hẳn (ĐG6 bác, P1) | Đúng quy tắc nguồn. Hệ quả: ba dòng xuất không lần nào xuất ra số trong mạch 4. Vết $\cup$ của VD 12.25 ở `s05-04` chỉ chạy `xuất L₂[j..]`. Dòng `xuất L₁[i..]` với phần còn lại khác rỗng không chạy ở đâu trong bài. Mục 4 có cách bù trong khuôn P1. |
| `s04-03` | Nhãn ①–⑤ kèm tên nhánh | Đã làm | Tốt. |
| `s04-03` | Nhãn "lương ≥ 90 000, đã xếp" | Đã làm | Tốt. |
| `s04-03` | Fragment lượt 3 thêm "$j$ tiến"; hỏi dự đoán trước lượt 1 | Chưa làm | Nhỏ: lượt 3 và 4 vẫn thiếu "con trỏ tiến". |
| `s04-04` | Thêm hàng "xếp lại danh sách khoảng" | Đã làm ("khoảng: xếp trước") | Ý đúng nhưng cụm quá cụt. Cột Quyết định ghi "điều kiện khoảng: xếp trước", còn mặt trang ghi "khoảng: xếp trước": hai chỗ không khớp. |
| `s04-04` | Gỡ đáp án trùng với bài tập | Đã làm | Tốt. |
| `s04-04` | Đổi tiêu đề cột | Đã làm | Tốt. |
| `s04-05` | Duy trì đủ vế (ii) | Làm một phần | Có hai trường hợp. Thiếu "không lặp lại" ở trường hợp bằng nhau (chỗ dùng tính tăng nghiêm ngặt). Thiếu nửa sau của lý do "không thuộc bên kia". |
| `s04-05` | Cột ví dụ lần so ④ | Làm theo cách khác: số trong ô | Tốt và tiết kiệm chữ. |
| `s04-05` | Đầu vào của mức tốt nhất; trung bình | Chưa làm | Vẫn lệch bước 8. |
| `s04-05` | Lý do $b=1$; 8,2 ms so với gì | Chuyển xuống ghi chú diễn giả | Người rà và sinh viên đọc bản in không thấy. Còn hở. |
| `s04-05` | Màu NT32 | Chưa xử lý | Trang vẫn không có biểu diễn thứ hai của định vị hay truyền, nên tô `\tA`, `\tB` vẫn sai quy ước của mục 2. |
| `s04-05` | Dòng 10 000 phép so | Chuyển sang câu dẫn `s05-00` | Chấp nhận được: liên kết 4 → 5 vẫn còn. |
| `s04-06` | Câu TRỘN đứng trước 12.16 | Đã làm | Tốt. Cách hỏi cần sửa (mục 4). |

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Trạng thái | Chỗ lệch |
|---|---|---|---|
| 1. Bài toán | `s01-09`; nhắc ở `s04-00`, tiêu đề cột `s04-01` | lệch nhẹ | Mạch 4 không ghép "và / hoặc / và không" với "$\cap$ / $\cup$ / $\setminus$". Phép "hoặc" không xuất hiện ở trang nào của mạch. |
| 2. Ví dụ | VD 12.5 (`s01-09`); VD 12.20 (`s04-01`, `s04-03`) | lệch nhẹ | Mặt trang không nói vì sao mạch đổi từ VD 12.5 sang VD 12.20: điều kiện khoảng cho danh sách chưa xếp. Hàng 3 của `s04-01` lại quay về Finance của VD 12.5. |
| 3. Ứng dụng | chỉ `s01-10` | **lệch** | Mạch 4 không có chữ nào về vai trò của TRỘN trong hệ CSDL hay máy tìm kiếm. |
| 4. Tính chất | `s04-01` | đạt, còn cụt | Không cần chứng minh. Hàng 1 thiếu lý do chưa xếp. Hàng 5 thiếu "còn tồn tại". Hàng 3–4 không phục vụ TRỘN; đây là điều chấp nhận được, vì chúng mở cải tiến ở mạch 5. |
| 5. Ý tưởng | `s04-02`, chung trang listing | đạt | Có lý do. Chưa nối về tính chất "xếp theo định danh". Không có mốc so sánh ở mức phép so. |
| 6. Mã giả và chạy tay | `s04-02`, `s04-03` ▶ | đạt một phần | Listing đủ bước. Chạy tay đứng ngay sau và hiện dần. **Dòng 55, 57, 58 không xuất số lần nào**: phép $\cup$ không chạy, phần còn lại luôn rỗng. |
| 7. Cài đặt | `s04-04` | đạt, thiếu một điểm | Thiếu lệch chỉ số: listing đếm từ 1, `tron` đếm từ 0 (`i, j = 0, 0`, `L1[i:]`). Đây là lỗi hay gặp nhất khi chép listing sang Python. |
| 8. Đánh giá | `s04-05` | đạt một phần | Có bất biến, khởi tạo, duy trì, kết thúc, thời gian, bộ nhớ, xấu nhất (có ví dụ). **Thiếu đầu vào ứng với mức tốt nhất. Thiếu trung bình.** Lý do của $2t_S$ và $b=1$ không có trên mặt trang. |
| 9. Cải tiến | mạch 5, câu dẫn `s05-00` | đạt | Đúng bố cục chung. |
| 10. Bài tập | `s04-06` | đạt | Câu TRỘN đứng trước. Cách hỏi "kết quả vi phạm giả thiết nào" lẫn giả thiết với kết luận. |
| Thuật toán phụ | — | — | Không có. Bước "xếp lại" dùng phép xếp đã học ở CTDL, không cần vòng riêng. |

Một chỗ không khớp ngoài mạch: bảng mạch (`storyboard-chung.md`, mục 1, dòng mạch 4) ghi đầu ra "$\le|L_1|+|L_2|$ phép so sánh" và đầu vào "VD 12.5". Mạch thì dùng cận $|L_1|+|L_2|-1$ (MĐ 12.33) và ví dụ chính VD 12.20. Nên sửa bảng mạch cho khớp.

---

## 4. Góp ý theo trang

### `lec12-s04-00`

- Vai trò trong hệ thật: tôn trọng quyết định M4-2, nhưng có thể đặt vai trò vào dòng từ khóa mà không thêm câu: đổi "… · bất biến" thành "… · hệ CSDL, máy tìm kiếm". Cách này thêm 4 từ, mạch 4 có lại bước 3, và trang tiêu đề không phải gánh thêm câu.

### `lec12-s04-01`

1. **Hàng 1, cho lý do xếp lại bằng số** (số trong ô không tính vào số đếm): "$[2,11,4]$: lương $90\,000<92\,000<95\,000$; $\to[2,4,11]$". Đến lúc đó "Việc của sinh viên" mới có chỗ dựa.
2. **Tiêu đề cột thêm chữ "và"**: "Comp. Sci. $[1,7,11]$ **và** lương $\ge90\,000$ $[2,11,4]$". Thêm 1 từ.
3. **Hàng 5**: "sau 'và': hiệu; đứng riêng: cần mọi định danh còn tồn tại ($9$; xóa bản ghi 4: $8$)". Khoảng 5 từ có chữ cái, trang lên khoảng 44, vượt trần 40. Bù 4 từ bằng cách rút hàng 4 thành "số giá trị | $7$ khoa; từ khóa: rất nhiều" → "$7$ khoa · rất nhiều từ khóa" (ít hơn 1 từ), hoặc bỏ "lọc sau"/"giao trước" ở hàng 2 và dùng ký hiệu "$1,3,4$ khối so với $1$". Đo lại bằng `deck_lint.py`.
4. **Hàng 3** ghi kèm tập: "Finance $\{2,9\}$: `010000001000`". Sinh viên nhìn được bit 2 và bit 9 bằng 1, không phải tự đoán.

### `lec12-s04-02`

1. **Câu ý tưởng mở bằng lý do**: "Hai danh sách tăng, nên số nhỏ hơn không có ở danh sách kia: xuất theo phép toán, tiến con trỏ của nó." Thêm 5 từ, trang khoảng 33/40. Câu này nối tính chất 1 của `s04-01` với ý tưởng.
2. **Trả lại phần giải nghĩa** ở dòng Đầu vào: "tăng nghiêm ngặt (không lặp)". Ở dòng Đầu ra thêm "tăng nghiêm ngặt", để báo trước rằng kết quả dùng được làm đầu vào của lần trộn sau (§4.3, mạch 5).
3. **Bảng ✓ có tên vùng ở đầu hàng**: "= (cả hai)", "< (chỉ $L_1$)", "> (chỉ $L_2$)". Câu "Bảng đọc như hình Venn" hiện chỉ là ghi chú dựng trang, không lên mặt trang. Đặt tên vùng vào đầu hàng giúp sinh viên tự đọc được: $\cap$ lấy một vùng, $\setminus$ một vùng, $\cup$ cả ba vùng. Thêm khoảng 6 từ; tổng với ý 1–2 vẫn ≤ 40.

### `lec12-s04-03` ▶

Đây là trang có thể bù phần thiếu $\cup$ và thiếu ý đồ mà vẫn ở trong khuôn P1, vì không cần số nào ngoài ghi chú:

1. **Hình có đủ ba vùng Venn.**
   - Dải kết quả đổi nhãn thành "$\cap$: cả hai" và "$\setminus$: chỉ ở $L_1$".
   - Ở lượt ② và ③, ô 2 và ô 4 của $L_2$ khi tô xám mang nhãn nhỏ "chỉ ở $L_2$".
   - Lớp 6 thêm một dòng nhãn "$\cup$: cả ba vùng". Không in kết quả $\cup$, để đó thành việc của sinh viên: "đọc $L_1\cup L_2$ từ hình". Như vậy nhánh "$L_2$ nhỏ hơn" có ý nghĩa ngay trong mạch 4, và không phải dựng thêm vết $\cup$ mà ghi chú không có.
2. **Dải số khối dưới hai danh sách, nối với ý đồ.** Đây là phương án thay hình 12 ô (đã bác) mà không thêm hình mới.
   - Dưới mỗi ô định danh ở lớp 0, in nhãn nhỏ số khối theo Ví dụ 12.2: $L_1$: 1, 7, 11 → "k1", "k3", "k4"; $L_2$: 2, 4, 11 → "k1", "k2", "k4".
   - Lớp 6 có mũi tên từ ô 11 ở dải $\cap$ tới một biểu tượng khối duy nhất, nhãn "đọc: khối 4". Bên cạnh, chữ xám nhạt ghi "lọc sau: khối 1, 3, 4".

   Mọi nhãn ≤ 5 âm tiết. Hình khép vòng `s04-01` → `s04-03` → `s04-05`: trộn xong thì biết chỉ phải đọc khối nào.
3. **Lý do của "−1" hiện trên hình.** Ở lớp 5, dưới nhãn "⑤ bằng nhau" thêm "tiến cả hai". Ngoặc ở lớp 6 đổi thành "6 số, 5 phép so: ⑤ lấy 2 số". Sinh viên thấy ngay vì sao là $3+3-1$.
4. **Lớp 6 ghi "phần còn lại: rỗng"** thay cho chỉ ghi "cả hai hết". Sinh viên sẽ biết bước *xử lý phần còn lại* có chạy, chỉ là không xuất gì.
5. Fragment lượt 3 và 4 thêm "$j$ tiến", "$i$ tiến" cho đồng nhất với lượt 1–2.

### `lec12-s04-04`

1. **Thêm hàng "chỉ số | listing từ 1, `tron` từ 0"**: khoảng 6 từ, trang về khoảng 36/40. Đây là điểm cần lưu ý thật khi cài đặt: `i ← 1` của listing thành `i = 0`, còn `L₁[i..]` thành `L1[i:]`.
2. **Hàng "đầu vào"** đổi thành "tăng nghiêm ngặt; điều kiện khoảng: xếp trước" (khớp cột Quyết định). Thêm 2 từ.
3. **Hàng "ba phép toán"** ghi giá trị: "`phep`: 'giao', 'hop', 'hieu'". Có giá trị này, "Việc của sinh viên" (ghép với listing) mới làm được: $\cap$, $\cup$, $\setminus$ ↔ ba chuỗi. Nếu vượt trần thì gộp hàng "đếm phép so" vào hàng này.

### `lec12-s04-05`

Trang đã chạm trần 60, nên các đề xuất dưới đây cân chữ, chủ yếu đặt số và công thức trong ô (không tính):

| Hàng | Hiện tại | Đề xuất | Chữ |
|---|---|---|---|
| bất biến | đã vượt qua $<\min$, đã xuất đúng ($1,2,4<7$) | đã vượt qua $<\min$; đã xuất đúng, mỗi số một lần ($1,2,4<7$) | +3 |
| duy trì | bằng: thuộc cả hai; nhỏ hơn: không thuộc bên kia ($7\notin L_2$) | bằng: thuộc cả hai, không lặp; nhỏ hơn: không thuộc bên kia ($2,4<7<11$) | +2 |
| phép so | $\min$ tới $\dots-1$; $3+3-1=5$ | $\min$ ($L_1=L_2$: $3$) tới $\dots-1$ ($3+3-1=5$) | 0 |
| bộ nhớ | hai chỉ số | $i$, $j$ | −3 |
| chú giải | (1) hai định vị · (2) truyền hai danh sách | (1) mỗi danh sách liền: 1 định vị · (2) truyền; 3 định danh vừa 1 khối | +6 |

- Tổng khoảng +8, vượt trần. Lấy lại bằng cách rút "Trực quan." thành "Trực quan. Mỗi phép so tiến một con trỏ trở lên." (−1), hoặc rút vế "đã xuất đúng" trong hàng bất biến. Nếu vẫn vượt, giữ hàng duy trì và chú giải (1): đây là hai chỗ hở về lập luận. Vế "($2,4<7<11$)" cho sinh viên đủ cả hai nửa của lý do "$7$ không có ở $L_2$". Vế "không lặp" chỉ ra chỗ dùng tính tăng nghiêm ngặt, và bài tập `s04-06` sẽ khai thác đúng chỗ này.
- **Trung bình.** Ghi chú không phân tích, nên mặt trang không thể có số. Có hai lựa chọn. Một là thêm vế "trung bình: tùy độ đan xen" (+4 từ). Hai là ghi rõ ở storyboard rằng bước "trung bình" được miễn cho mạch này, và trình tác giả xác nhận. Hiện storyboard im lặng về bước này, nên người rà vẫn tính là lệch.
- **Màu NT32.** Bỏ `\tA`, `\tB`, hoặc tô cùng màu cho chữ "định vị", "truyền" trong chú giải để có biểu diễn thứ hai. Hiện trang làm trái quy ước của mục 2.

### `lec12-s04-06`

- Viết lại câu hỏi cho khớp với lời giải của ghi chú (§4.3) và với hàng duy trì: "**Câu hỏi:** chạy TRỘN($[1,2,2,5]$, $[2,5]$, $\cup$). Đầu vào vi phạm giả thiết nào, và bước nào của lập luận tính đúng bị hỏng?" Câu hiện tại "kết quả vi phạm giả thiết nào" lẫn giả thiết (đầu vào) với kết luận (đầu ra tăng nghiêm ngặt).
- Câu này cũng là lần duy nhất trong mạch 4 sinh viên tự chạy $\cup$. Nên ghi điều đó vào "Mục đích" của trang để người dựng giữ nó.

---

## 5. Thứ tự ưu tiên sửa

1. **`s04-05`**: chú giải (1) "mỗi danh sách liền: 1 định vị" và lý do $b=1$. Hàng duy trì thêm "($2,4<7<11$)" và "không lặp". Đây là các chỗ "không rút ra được" thuộc công thức trung tâm.
2. **`s04-03`**: nhãn ba vùng Venn trên dải và ô xám, nhãn "$\cup$: cả ba vùng", dải số khối với "đọc: khối 4", nhãn "⑤ lấy 2 số". Các sửa này bù phần $\cup$ bị bỏ và khép ý đồ, không cần dữ liệu ngoài ghi chú.
3. **`s04-02`**: "Hai danh sách tăng, nên …", "(không lặp)", tên vùng ở đầu hàng bảng ✓.
4. **`s04-01`**: mức lương trong hàng 1, chữ "và" ở tiêu đề, "còn tồn tại" ở hàng 5.
5. **`s04-04`** (hàng chỉ số, "điều kiện khoảng"), **`s04-06`** (cách hỏi), **`s04-00`** (từ khóa hệ thật). Sửa thêm bảng mạch (cận $-1$, VD 12.20) và quyết định về bước "trung bình".

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,0 |

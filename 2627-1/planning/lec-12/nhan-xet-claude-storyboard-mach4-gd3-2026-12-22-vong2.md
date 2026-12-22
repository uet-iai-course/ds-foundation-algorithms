# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát storyboard mạch 4, Bài 12 (bản sau chỉnh sửa): chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp

**Nhận định chung.** Bản này sửa được chỗ yếu lớn nhất của bản trước. Phần chạy tay ở `s04-03` giờ là hình hai con trỏ hiện dần, có ba dải $\cap$, $\cup$, $\setminus$ và có một lượt *xử lý phần còn lại* khác rỗng. Trang `s04-05` có khởi tạo, duy trì, kết thúc, số phép so từ $\min$ tới $|L_1|+|L_2|-1$, bộ nhớ, và một dòng mở sang mạch 5. Bảng ✓ ở `s04-02` nối mỗi nhánh của listing với phép toán.

Còn ba chỗ hở, và sinh viên vẫn chưa tự kể lại trọn được:

1. **Ý then chốt của TRỘN không có trên mặt trang.** Khi phần tử của một bên nhỏ hơn, nó không thể có ở danh sách kia. Cả câu ý tưởng (`s04-02`) lẫn hàng "duy trì" (`s04-05`) đều không nói điều này.
2. **Ý đồ "giao trước thì lợi" mất mốc so sánh.** Vế "khối 1, 3, 4" đã chuyển xuống ghi chú diễn giả. Mặt trang không còn cách làm cơ sở nào để so với TRỘN.
3. **Dòng `xuất L₁[i..]` chưa bao giờ chạy với phần còn lại khác rỗng.** Lượt 7 chỉ cho thấy phần còn lại của $L_2$ với phép $\cup$.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-06`.)*

### 1.1 Ý đồ của phần này

> Một truy vấn có nhiều điều kiện, chẳng hạn "khoa Comp. Sci." và "lương từ 90 000". Mỗi điều kiện cho một danh sách định danh: $[1,7,11]$ và $[2,11,4]$, danh sách sau xếp lại thành $[2,4,11]$. Lấy giao hai danh sách trước thì chỉ phải đọc khối 4. Mạch đi theo thứ tự: năm tính chất của bài toán, phép trộn hai con trỏ cho giao, hợp, hiệu, chạy tay, cài đặt, bất biến và chi phí. Mạch khép lại bằng giới hạn "tới 10 000 phép so" và một bài tập về phủ định.

Những chỗ sinh viên không kể lại được:

- **"Chỉ đọc khối 4" lợi hơn cách nào.** Không rút ra được từ trang chiếu (`s04-01`). Bản trước còn có "3 khối so với 1". Bản này chuyển vế "khối 1, 3, 4" xuống ghi chú diễn giả, nên ô "giao trước: chỉ đọc khối 4" không còn mốc để so. Lợi ích là đọc 1 khối thay vì 3, nhưng mặt trang không còn cho thấy điều đó.
- **Khi nào cần phép hợp.** Truy vấn "hoặc" ứng với $\cup$: không rút ra được từ trang chiếu (`s04-00`, `s04-01`, `s04-02`). Chỉ phép hiệu có truy vấn đi kèm ("$A$ và không $B$", hàng 5 của `s04-01`). Phép giao có truy vấn đi kèm một cách ngầm định, qua "giao trước".
- **TRỘN chạy ở đâu trong hệ thật** (hệ CSDL làm phép chọn hội, máy tìm kiếm làm truy vấn AND/OR): không rút ra được từ trang chiếu của mạch 4 (`s04-00`). Nội dung này chỉ có ở `s01-10`.
- **Vì sao chỉ mục lương trả $[2,11,4]$ chưa xếp.** Rút ra được một phần (`s04-01`). Chữ "B+-Tree theo lương" gợi ý được thứ tự theo khóa, nhưng mức lương 90 000, 92 000, 95 000 không có trên trang. Ngoài ra, dòng dẫn `s04-00` ghi "mỗi điều kiện cho một danh sách định danh **đã xếp**", trái với $[2,11,4]$ ngay trang sau.

### 1.2 Thuật toán

**TRỘN (thuật toán chính)**

- **Ý tưởng trong một câu.** "So hai phần tử đang chỉ, xuất theo phép toán, tiến con trỏ nhỏ hơn hay cả hai." Kể được (`s04-02`). Cụm "con trỏ nhỏ hơn" dễ hiểu sai: ý là con trỏ đang chỉ vào phần tử nhỏ hơn.
- **Từng bước, kể bằng lời.**
  - Đặt hai con trỏ ở đầu hai danh sách.
  - Nếu hai phần tử bằng nhau: giao và hợp xuất phần tử đó, hiệu bỏ qua. Cả hai con trỏ tiến.
  - Nếu phần tử bên trái nhỏ hơn: hợp và hiệu xuất nó, giao bỏ qua. Con trỏ trái tiến.
  - Nếu phần tử bên phải nhỏ hơn: chỉ hợp xuất nó. Con trỏ phải tiến.
  - Khi một danh sách hết: hợp xuất phần còn lại của cả hai danh sách, hiệu xuất phần còn lại của $L_1$.

  Kể được nhờ listing, bảng ✓ (`s04-02`) và hình `merge-run` (`s04-03`). Nhánh "*$L_2[j]$ nhỏ hơn*" giờ chạy thật: lượt 2 và 3 đưa số 2 và 4 vào dải $\cup$. Còn một chỗ hở: dòng `nếu ⊙ ≠ ∩: xuất L₁[i..]` chưa từng chạy với phần còn lại khác rỗng. Lượt 7 chỉ cho thấy phần còn lại của $L_2$ với $\cup$. Vì sao phép hiệu xuất phần còn lại của $L_1$: không rút ra được từ trang chiếu (`s04-03`).
- **Vì sao thuật toán giải được vấn đề.** Ý then chốt là: phần tử nhỏ hơn không thể có ở danh sách kia. Các phần tử đứng trước ở danh sách kia đều nhỏ hơn nó; các phần tử từ con trỏ trở đi đều lớn hơn nó. Vì vậy có thể quyết định ngay là xuất hay bỏ phần tử đó. Ý này **không rút ra được từ trang chiếu** (`s04-02`, `s04-05`). Hàng "duy trì" chỉ ghi "vừa vượt qua nhỏ hơn hai số đang chỉ", tức chỉ giữ vế (i), không giải thích vì sao phần tử được xuất là đúng. Bảng ✓ cho biết nhánh nào xuất, nhưng không nói vì sao "$<$" nghĩa là "chỉ có ở $L_1$".
- **Vì sao đầu vào phải tăng nghiêm ngặt.** Rút ra được một phần. Ở `s04-04`, hàng "đầu vào có trùng: 2 xuất hai lần" cho thấy triệu chứng. Trang không chỉ ra bước nào của lập luận bị hỏng, và chính câu này lại là đề bài ở `s04-06` (xem mục 4).
- **Khác phương pháp trước ở đâu.** Không rút ra được từ trang chiếu (`s04-01`, `s04-02`, `s04-05`). Mặt trang không có cách làm cơ sở nào: không có cách so từng cặp, cũng không có cách "đọc theo một điều kiện rồi lọc". Sinh viên thấy "5 phép so" nhưng không biết 5 là nhiều hay ít.

**Bước phụ "xếp lại danh sách của điều kiện khoảng"** ($[2,11,4]$ thành $[2,4,11]$, ở `s04-01`). Trang chỉ nêu đó là một sự kiện, không nói vì sao phải xếp. Không có hàng nào trên `s04-04` nhắc phải xếp trước khi gọi `tron`.

### 1.3 Công thức chính

- **Số phép so từ $\min(|L_1|,|L_2|)$ tới $|L_1|+|L_2|-1$** (`s04-05`).
  - Mỗi lần so, ít nhất một con trỏ tiến, nên số lần so không vượt tổng độ dài hai danh sách. Kể được từ listing.
  - Vì sao trừ 1 (lần so cuối hoặc tiến cả hai con trỏ, hoặc để lại một phần tử): không rút ra được từ trang chiếu (`s04-05`).
  - Mức ít nhất xảy ra với đầu vào nào, ví dụ $L_1=L_2$: không rút ra được từ trang chiếu (`s04-05`).
  - "$3+3-1=5$" cho thấy ví dụ chạm đúng mức xấu nhất. Kể được.
- **$2t_S+(b_1+b_2)t_T$** (`s04-05`).
  - (1) là mỗi danh sách một lần định vị. Lý do có trên `s04-04` ("danh sách liền nhau: mỗi danh sách 1 định vị"). Đây là chỗ tiến bộ so với bản trước.
  - (2) là truyền tổng số khối của hai danh sách. Kể được.
  - Vì sao $b_1=b_2=1$ (ba định danh vừa một khối): không rút ra được từ trang chiếu (`s04-05`).
  - Con số 8,2 ms dùng để so với cái gì, và có gồm việc đọc khối 4 hay không: không rút ra được từ trang chiếu (`s04-05`).
- **Bất biến** (`s04-05`).
  - Vế "đã vượt qua $<\min$" kể được, nhưng phải lật lại hình `s04-03` (ô xám), vì `s04-05` không có hình.
  - Vế "đã xuất đúng" quá mơ hồ. Cách giữ vế này qua ba nhánh: không rút ra được từ trang chiếu (`s04-05`).
  - Hàng "kết thúc" kể được.
- **"Tới 10 000 phép so"** (`s04-05`). Kể được nếu hiểu là $5\,000+5\,000$. Câu "hai điều kiện 5 000 bản ghi" lại dễ hiểu thành "tổng 5 000 bản ghi".

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s04-00` | Dùng thống nhất "hiệu" | Đã làm | Tốt. |
| `s04-00` | Thêm vai trò trong hệ thật | Không làm (lý do: đã có ở `s01-10`) | Còn lệch bước 3. Một vế ngắn ở dòng dẫn vẫn đáng thêm (mục 4). |
| `s04-01` | Dòng "Nhắc lại:" nêu nguồn hai danh sách | Đã làm | Đạt một phần. Dòng này không nói "theo thứ tự lương" và không nêu câu truy vấn "Comp. Sci. **và** lương từ 90 000". |
| `s04-01` | Viết rõ hàng 2 bằng số khối | Làm ngược ý | Vế "khối 1, 3, 4" xuống ghi chú diễn giả, nên mặt trang mất mốc so sánh. Kém hơn "3 khối so với 1" của bản trước. |
| `s04-01` | Nối hàng 5 với phép hiệu | Đã làm | Tốt cho TRỘN, nhưng ý của tính chất (phủ định đứng riêng cần mọi định danh còn tồn tại) đã rời khỏi mặt trang. Cột trái chỉ còn chữ "phủ định", không còn là một tính chất. |
| `s04-01` | Không dùng thuật ngữ mạch 5 trước khi định nghĩa | Đã làm (bỏ cột "Dùng cho") | Đúng quy tắc, nhưng hàng 3–4 giờ không cho biết dùng vào việc gì (mục 4). |
| `s04-01` | Hình "giao trước, đọc sau" | Không làm | Mạch 4 vẫn chỉ có một hình. |
| `s04-01` | Đổi "Việc của sinh viên" | Đã đổi | Việc mới ("xếp $[2,11,4]$, chỉ ra khối 4") có đáp án ngay trên bảng, nên chưa thành việc thật. |
| `s04-02` | Hình Venn hoặc bảng ✓ | Làm bảng ✓ 3 × 3 | Tốt, gọn, không tốn chữ. Bảng cho biết *nhánh nào xuất*, chưa cho biết *vì sao*. |
| `s04-02` | Bỏ chú thích ⊙; giải nghĩa "tăng nghiêm ngặt" | Đã làm | Tốt. |
| `s04-03` | Hình hai con trỏ hiện dần | Đã làm (`merge-run-0..7`) | Tốt nhất trong các thay đổi: có ô xám "đã vượt qua", ba dải kết quả, nhãn phép so. |
| `s04-03` | Thêm cột hoặc dải $\cup$ | Đã làm | Tốt: nhánh *$L_2[j]$ nhỏ hơn* xuất thật. |
| `s04-03` | Phần còn lại khác rỗng (VD 12.5) | Đã làm | Đạt một phần. Lượt 7 chỉ dùng $\cup$ và phần còn lại của $L_2$. Dòng `xuất L₁[i..]` vẫn chưa chạy. Câu trên mặt trang "$\{2,9\}\cup\{9,12\}$ xuất 12" dễ đọc thành "hợp bằng 12". |
| `s04-04` | Thay hàng ít giá trị bằng lỗi hay gặp và giả thiết đọc khối | Làm một phần | Có thêm "đầu vào có trùng" và "liền nhau: 1 định vị". Thiếu "xếp lại danh sách khoảng" dù ghi chú §4.1 có câu này. Hàng "đầu vào có trùng" trả lời sẵn câu hỏi của `s04-06`. |
| `s04-05` | Khởi tạo, duy trì, kết thúc | Đã làm | Hàng "duy trì" mới giữ vế (i). Thiếu lý do phần tử được xuất đúng. |
| `s04-05` | Tốt nhất, xấu nhất, bộ nhớ | Đã làm | Có dải $\min$ … $|L_1|+|L_2|-1$ và hai chỉ số. Thiếu đầu vào ứng với mỗi mức. Thiếu trường hợp trung bình. |
| `s04-05` | Dòng mở sang mạch 5 | Đã làm | Tốt. Câu cần viết rõ hơn. |
| `s04-05` | Lý do $b=1$; khép 8,2 ms với `s04-01` | Không làm | Còn hở (mục 1.3). |
| `s04-05` | Màu $\tA{}$, $\tB{}$ theo NT32 | Không xử lý | Trang không có biểu diễn thứ hai của lần định vị hay lần truyền, nên vẫn chưa đủ điều kiện tô màu. |
| `s04-05` | Tách thành hai trang | Không làm (quyết định của điều phối viên) | Chấp nhận được. Thay bằng bảng đánh giá trần 60 là hợp lý. |
| `s04-06` | Thêm câu chạy TRỘN; gợi ý "(b) là hợp hai khoảng" | Đã làm | Tốt, nhưng đáp án của câu chạy TRỘN đã có ở `s04-04`. |

**Lưu ý nguồn (P1).** Dải $\cup=[1,2,4,7,11]$ và lượt chạy VD 12.5 với $\cup$ không có trong ghi chú hiện tại. Bảng vết của VD 12.20 chỉ có cột $\cap$, $\setminus$, và §4.3 chỉ có một câu hỏi tự kiểm tra. Nhận xét trước dẫn "câu hỏi tự kiểm tra 2 của §4.3", nhưng câu đó không tồn tại. Cần thêm cột $\cup$ vào bảng vết VD 12.20 và thêm lượt VD 12.5 vào §4.2 trước khi dựng hình.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Trạng thái | Chỗ lệch |
|---|---|---|---|
| 1. Bài toán | `s01-09`; nhắc ở `s04-00`, `s04-01` | lệch nhẹ | Mạch 4 không nhắc lại đầu vào, đầu ra của bài toán 2. Không có trang nào ghép "và / hoặc / và không" với "$\cap$ / $\cup$ / $\setminus$". Dòng "Nhắc lại:" chỉ nêu hai danh sách, không nêu câu truy vấn. |
| 2. Ví dụ | VD 12.5 (`s01-09`), VD 12.20 (mạch 4) | lệch nhẹ | Hai ví dụ đan nhau: hàng 3 của `s04-01` và lượt 7 của `s04-03` dùng VD 12.5, phần còn lại dùng VD 12.20. Mặt trang không nói vì sao đổi ví dụ (điều kiện khoảng trả danh sách chưa xếp). |
| 3. Ứng dụng | `s01-10` | lệch | Mạch 4 không có dòng nào nói vai trò của TRỘN trong hệ thật. |
| 4. Tính chất | `s04-01` | đạt, còn rời | Không cần chứng minh. Hàng 3–4 không cho biết phục vụ việc gì. Câu ý tưởng ở `s04-02` không quay lại tính chất "xếp được", nên tính chất chưa dẫn sang ý tưởng. |
| 5. Ý tưởng | `s04-02` (chung trang listing) | lệch về nội dung | Câu ý tưởng nói *làm gì*, không nói *vì sao làm được*. Không đặt TRỘN cạnh một cách làm cơ sở. |
| 6. Mã giả và chạy tay | `s04-02`, `s04-03` ▶ | đạt | Listing đủ bước. Chạy tay đứng ngay sau, hình hiện dần, câu hỏi và lời giải cùng trang. Còn thiếu: dòng `xuất L₁[i..]` chưa chạy; nhãn trên hình chưa mang tên nhánh của listing. |
| 7. Cài đặt | `s04-04` | đạt | Thiếu hàng "xếp lại danh sách khoảng". Hàng "đầu vào có trùng" làm lộ lời giải bài tập. |
| 8. Đánh giá | `s04-05` | đạt một phần | Có bất biến, khởi tạo, kết thúc, thời gian, bộ nhớ, tốt nhất, xấu nhất. **Duy trì chưa đủ**: chỉ giữ vế (i). **Thiếu trung bình.** Thiếu đầu vào ứng với tốt nhất và xấu nhất. |
| 9. Cải tiến | mạch 5; dòng mở ở `s04-05` | đạt | Đúng bố cục chung. |
| 10. Bài tập | `s04-06` | đạt, cần sửa | Câu chạy TRỘN đã có đáp án ở `s04-04`. Câu luyện thuật toán chính đứng sau đề sách. |
| Thuật toán phụ | — | — | Không có thuật toán phụ. Bước "xếp lại" không cần một vòng riêng. |

---

## 4. Góp ý theo trang

### `lec12-s04-00` (trang tiêu đề)

- **Sửa mâu thuẫn với `s04-01`.** Đổi "mỗi điều kiện cho một danh sách định danh đã xếp" thành "…một tập định danh, xếp được thành danh sách tăng".
- **Thêm vai trò trong hệ thật, khoảng 10 từ**, ví dụ: "…trong một lượt; hệ CSDL dùng cho phép chọn hội, máy tìm kiếm dùng cho truy vấn nhiều từ khóa." Một vế này đủ thay bước 3 cho sinh viên vào mạch 4 sau khoảng 40 trang.

### `lec12-s04-01` (năm tính chất)

1. **Dòng "Nhắc lại:" nêu cả câu truy vấn và thứ tự trả về**, ví dụ: "**Nhắc lại:** Comp. Sci. *và* lương từ 90 000; chỉ mục khoa cho $[1,7,11]$, B+-Tree lương trả theo thứ tự lương: $[2,11,4]$."
2. **Đưa mốc so sánh trở lại hàng 2.** Nếu không có số khối của cách cũ, "giao trước" không có nghĩa. Viết: "lọc sau: khối 1, 3, 4; giao trước: khối 4". Ô dài 8 từ thay vì 6; bù lại bằng ý 4.
3. **Hàng 5 nói đủ hai mặt của phủ định.** "phủ định | sau 'và': $L_A\setminus L_B$; đứng riêng: cần mọi định danh." Như vậy "Việc của sinh viên" (chỉ ra tính chất cần tập mọi định danh) mới có chỗ dựa trên mặt trang.
4. **Hàng 3–4 ghi "(mạch 5)"** để sinh viên biết hai hàng này mở cải tiến, không phải điều kiện của TRỘN. Hàng 4 sửa thành "7 khoa · kho văn bản: rất nhiều từ khóa", vì "từ khóa" không có nghĩa gì trên bảng giảng viên. Bỏ "hay rất nhiều" ở cột trái để bù số từ.
5. **Hình đề xuất, dùng lại bố cục `instructor-ids-blocks-slide.svg` của `s01-09`.** Hình đã có sẵn khung nên ít việc dựng.
   - 12 ô số 1–12 chia thành bốn khối.
   - Hàng "Comp. Sci." tô ô 1, 7, 11, nhãn bên phải "khối 1, 3, 4".
   - Hàng "lương ≥ 90 000" tô ô 2, 4, 11, nhãn "khối 1, 2, 4".
   - Ô 11 viền đậm, nhãn "giao: chỉ khối 4".

   Hình thay ý 1–2 bằng thứ nhìn được, và chữ trong nhãn rút được khỏi dòng "Nhắc lại:" để trang về trần 30. Nếu không đủ chỗ, giữ trang chữ và làm ý 2.
6. **"Việc của sinh viên" cần có việc thật.** Đáp án $[2,4,11]$ và khối 4 đang in sẵn trên bảng. Đổi thành: "nói vì sao danh sách khoa đã xếp sẵn còn danh sách lương thì không".

### `lec12-s04-02` (ý tưởng và listing TRỘN)

- **Đưa ý then chốt vào câu ý tưởng.** Ví dụ: "Hai danh sách đã xếp, nên số nhỏ hơn không có ở danh sách kia: xử lý nó rồi tiến con trỏ của nó; bằng nhau thì tiến cả hai." Câu này nối với tính chất "xếp được" của `s04-01` và trả lời câu "vì sao giải được". Câu dài hơn bản hiện tại khoảng 8 từ; bù bằng cách bỏ "(không trùng)" ở dòng Đầu vào, vì `s04-04` đã có hàng "đầu vào có trùng".
- **Ghi nghĩa của mỗi nhánh vào chú thích `▷` ở các dòng xuất** (chữ trong `<pre>` không tính số đếm). Nhãn bước ở các dòng 48, 51, 54 giữ nguyên để fragment gọi đúng tên:
  - dòng `nếu ⊙ ≠ ∖: xuất L₁[i]` thêm `▷ có ở cả hai`;
  - dòng `nếu ⊙ ≠ ∩: xuất L₁[i]` thêm `▷ chỉ có ở L₁`;
  - dòng `nếu ⊙ = ∪: xuất L₂[j]` thêm `▷ chỉ có ở L₂`.

  Với ba chú thích này, bảng ✓ đọc được như một hình Venn: $\cap$ lấy "cả hai", $\setminus$ lấy "chỉ $L_1$", $\cup$ lấy cả ba vùng.
- **Cách làm cơ sở.** Trang hiện không có mốc nào. Đề xuất một nửa dòng ở `s04-05` (hàng phép so): "so từng cặp: $3\cdot3=9$". Số này chưa có trong ghi chú, nên cần thêm vào §4.2 trước (P1).

### `lec12-s04-03` ▶ (chạy tay)

- **Đổi lượt 7 để dòng `xuất L₁[i..]` chạy thật và nối với hàng 5 của `s04-01`.** Đảo thứ tự hai tập của VD 12.5: $L_1=[9,12]$ (lương 80 000), $L_2=[2,9]$ (Finance).
  - So 9 với 2, *$L_2[j]$ nhỏ hơn*: 2 vào $\cup$.
  - So 9 với 9, *bằng nhau*: 9 vào $\cap$, $\cup$; $L_2$ hết.
  - *Xử lý phần còn lại* xuất 12 vào cả $\cup$ và $\setminus$.
  - Kết quả: $\setminus=[12]$, tức "lương 80 000 và không Finance: Kim"; $\cup=[2,9,12]$.

  Một lượt này chạy dòng `xuất L₁[i..]` với cả hai phép, có một ví dụ "$A$ và không $B$" bằng dữ liệu thật, và không tốn thêm trang. Phép tính này cũng cần thêm vào ghi chú §4.2 (P1).
- **Lớp 7 của hình** là hai hàng nhỏ $[9,12]$ và $[2,9]$ có mũi tên $i$, $j$, ô 9 (ở $L_1$) và ô 2, 9 (ở $L_2$) tô xám. Mũi tên $j$ ra sau cuối, nhãn "hết". Ô 12 viền đậm, nhãn "phần còn lại". Ba dải nhỏ: $\cap$: 9; $\cup$: 2 9 12; $\setminus$: 12.
- **Dòng chữ lượt 7 viết rõ kết quả**, tránh "$\{2,9\}\cup\{9,12\}$ xuất 12". Ví dụ: "$[9,12]\setminus[2,9]$: $L_2$ hết, phần còn lại xuất 12."
- **Nhãn phép so trên hình mang tên nhánh của listing**: "1 < 2: $L_1$ nhỏ hơn", "11 = 11: bằng nhau", mỗi nhãn ≤ 5 âm tiết sau ký hiệu. Thêm số thứ tự lần so ①–⑤ cạnh nhãn, để "5 phép so" ở Lời giải và "$3+3-1$" ở `s04-05` đếm được trên hình.
- **Nhãn hàng $L_2$ ghi "lương ≥ 90 000, đã xếp"**, để nối với $[2,11,4]$ ở `s04-01`.
- Ở fragment lượt 3, thêm "$j$ tiến" cho đủ. Ghi vào ghi chú diễn giả: hỏi lớp dự đoán *trước* lượt 1, vì dải $\setminus$ bắt đầu lộ đáp án từ lượt 1.

### `lec12-s04-04` (cài đặt)

- **Thêm hàng "danh sách từ điều kiện khoảng | xếp trước khi gọi `tron`".** Câu này có ở ghi chú §4.1 và nối thẳng với $[2,11,4]$. Để giữ trần 40, gộp hai hàng "ba phép toán" và "đếm phép so" thành một hàng "tham số | `phep`: 'giao', 'hop', 'hieu'; `so`: `DemSoSanh`".
- **Hàng "đầu vào có trùng" không ghi đáp án**, vì `s04-06` hỏi đúng câu đó. Đổi thành "đầu vào có trùng | kết quả sai: xem bài tập".
- Cột "Hàm" ở hàng "liền nhau" không có tên hàm. Đổi tiêu đề cột thành `Điểm | Trong tron_danh_sach.py` hay `Điểm | Lưu ý`.

### `lec12-s04-05` (tính đúng và chi phí)

- **Sửa hàng "duy trì" cho đủ vế (ii)**: "nhỏ hơn: không có ở danh sách kia, xuất đúng; bằng: xuất một lần (tăng nghiêm ngặt)". Đây là chỗ sửa quan trọng nhất của mạch. Nó chứng minh luôn bảng ✓ và giải thích vì sao cần tăng nghiêm ngặt.
- **Thêm cột thứ ba "VD 12.20, lần so ④"** để sinh viên kiểm bất biến ngay trên trang. Trong ô bảng, số và công thức không tính vào số đếm, nên cột gần như không tốn chữ.

  | Phần | Nội dung | VD 12.20, lần so ④ |
  |---|---|---|
  | bất biến | (như hiện tại) | đã vượt qua 1; 2, 4; $\min=7$ |
  | khởi tạo | (như hiện tại) | chưa có ô xám |
  | duy trì | (sửa như trên) | $2,4<7<11$: $7\notin L_2$, xuất 7 vào $\cup$, $\setminus$ |
  | kết thúc | (như hiện tại) | sau ⑤ cả hai hết; lượt 7: 12 |
  | phép so | $\min$ … $\lvert L_1\rvert+\lvert L_2\rvert-1$ | ít nhất: $L_1=L_2$, 3; ví dụ: 5, mức xấu nhất |
  | bộ nhớ | hai chỉ số | $i$, $j$ |

  Cột này thay cho việc lật lại hình `s04-03`, và làm "Việc của sinh viên" khớp với mặt trang.
- **Trung bình.** Ghi chú chưa có. Ghi một nửa dòng "trung bình: giữa hai mức, tùy hai danh sách đan xen", hoặc nêu rõ là chưa phân tích, đồng thời đề nghị tác giả bổ sung §4.3.
- **Lý do $b_1=b_2=1$**: thêm vào chú giải "3 định danh vừa 1 khối".
- **8,2 ms so với cái gì.** Thêm một dòng ghi rõ con số chỉ là chi phí đọc hai danh sách, chưa gồm đọc khối 4. Nếu tác giả đồng ý, thêm một dòng so với cách "lọc sau: 3 khối" của `s04-01`. Với bảng 12 bản ghi, hai cách gần như hòa nhau ($8{,}2+4{,}1$ so với $3\cdot4{,}1$); lợi thế chỉ rõ khi mỗi điều kiện khớp nhiều. Đây là câu sinh viên sẽ hỏi, nên cần có trong ghi chú.
- **Viết lại dòng mạch 5**: "`takes`: mỗi điều kiện khớp 5 000 trong 10 000 bản ghi, tới 10 000 phép so: mỗi định danh vượt qua một phép so."
- **Màu (NT32).** Trang không có hình hay hàng bảng nào biểu diễn lần định vị, lần truyền, nên bỏ $\tA{}$, $\tB{}$, hoặc thêm vào bảng một hàng "đọc" có chữ "định vị", "truyền" cùng màu.

### `lec12-s04-06` (bài tập)

- Đưa câu chạy TRỘN lên trước Bài tập 12.16 (thuật toán chính trước, mở rộng sau). Đáp án của câu này phải được gỡ khỏi `s04-04`.
- Có thể thêm ý "(c) chạy TRỘN với $\setminus$ cho câu (a) nếu có thêm chỉ mục trên `assets`". Ý này không bắt buộc.

---

## 5. Thứ tự ưu tiên sửa

1. `s04-05` hàng "duy trì" và `s04-02` câu ý tưởng cùng chú thích `▷`: đưa ý "số nhỏ hơn không có ở danh sách kia" lên mặt trang. Đây là chỗ hở chính về hiểu thuật toán.
2. `s04-03` lượt 7: đảo VD 12.5 để dòng `xuất L₁[i..]` chạy với $\cup$ và $\setminus$. Thêm tên nhánh và số lần so lên nhãn hình. Bổ sung ghi chú §4.2 (cột $\cup$, lượt VD 12.5) theo P1.
3. `s04-01`: đưa lại mốc "lọc sau: khối 1, 3, 4", nêu câu truy vấn "và", sửa hàng 5 cho đủ hai mặt; có thể thêm hình 12 ô.
4. `s04-05`: cột "VD 12.20, lần so ④", đầu vào của mức tốt nhất, trung bình, lý do $b=1$, màu NT32.
5. `s04-04` và `s04-06`: hàng "xếp lại", gỡ đáp án trùng với bài tập. `s04-00`: sửa "đã xếp", thêm vai trò trong hệ thật.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

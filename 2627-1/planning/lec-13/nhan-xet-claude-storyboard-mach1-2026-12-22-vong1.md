# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard Bài 13, mạch 1 "Mở đầu" (`lec13-s01-01` … `lec13-s01-11`)

Báo cáo viết mã trang dạng rút gọn `s01-kk` (tức `lec13-s01-kk`). Mục 1 đóng vai sinh viên lần đầu học, chỉ đọc mục **Mặt trang** và **Hình** của từng trang. Các mục sau dùng thêm `storyboard-chung.md` và `ghi-chu.md` để đối chiếu.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bài này hỏi: một bảng lớn hơn bộ nhớ thì sắp xếp nó, hoặc ghép nó với bảng khác, tốn bao nhiêu lần đọc ghi đĩa. Ví dụ là bảng đăng ký học 400 khối, bảng sinh viên 100 khối, bộ nhớ chỉ 3 hoặc 25 khối (`s01-05`). Luận đề là "mỗi khối chỉ cần đọc vài lần" (`s01-01`). Mạch 1 nêu hai bài toán: sắp xếp ngoài và kết nối. Sau đó mạch cho thấy hai cách làm "dễ nghĩ ra" tốn rất nhiều thời gian: đọc qua chỉ mục mất 41 000 ms so với 44 ms; vòng lặp lồng mất 220 410 ms hoặc 141 640 ms. Cuối mạch là bảng các hệ thống thật có dùng hai phép toán này.

Những chỗ không kể được:
- **Vì sao cần sắp hoặc ghép cả bảng:** không rút ra được từ trang chiếu (`s01-05`). Trang không có truy vấn SQL nào. Trang cũng không nói lý do B+-Tree của Bài 12 không đủ: nó chỉ nhanh khi tìm vài bản ghi, còn ở đây phải đọc mọi bản ghi.
- **Mạch đi tới đâu, bài học rút ra là gì:** không rút ra được từ trang chiếu (`s01-11`). Mạch dừng ở bảng ứng dụng. Không trang nào nói kết luận "hai cách thô đều trả giá cho từng bản ghi; muốn nhanh thì mỗi khối phải đọc ít lần và đọc liền nhau". Ý này chỉ hiện gián tiếp qua dòng "Trực quan." ở `s01-08`.

### 1.2. Các phương pháp xuất hiện

**(a) Sắp bảng đăng ký học bằng cách đọc qua chỉ mục** (`s01-07`, `s01-08`)
- *Ý tưởng:* lá của B+-Tree đã xếp `ID` tăng dần, nên đi lần lượt các lá và lấy bản ghi theo con trỏ là có thứ tự mà không phải sắp.
- *Từng bước:* đi lá từ trái sang phải. Mỗi khóa ở lá có mũi tên tới một khối nằm rải rác trên đĩa. Mỗi bản ghi phải tới khối của nó, đọc khối đó, rồi sang bản ghi kế.
- *Vì sao giải được bài toán:* thứ tự ra đúng theo `ID`, và không cần bộ nhớ lớn.
- *Khác "một lượt quét" ở đâu:* lượt quét đọc 400 khối liền nhau với 1 lần định vị. Đọc qua chỉ mục thì mỗi bản ghi tốn 1 lần định vị.
- **Những chỗ không rút ra được từ trang chiếu:**
  - Bảng có bao nhiêu bản ghi (`s01-07`). Đáp án "10 000" không suy ra được, vì $n_r=10\,000$ chưa từng hiện trên mặt trang. Ở `s01-08`, con số 10 000 xuất hiện thẳng trong lời giải.
  - Phương án "4" ứng với cái gì (`s01-07`). Chiều cao cây $h_i=4$ không có trên trang, nên sinh viên không hiểu vì sao "4" là một phương án nhiễu.
  - Có tính lần đọc các nút của cây hay không (`s01-07`). Giả thiết "các nút lá đã nằm trong bộ đệm" không có trên trang.
  - Vì sao các bản ghi cùng thứ tự `ID` lại nằm rải rác (`s01-07`). Trang không ghi "lưu theo thứ tự chèn".
  - "Một lượt quét" có cho ra bảng đã sắp hay không (`s01-08`). Bảng hai hàng đặt nó ngang hàng với "qua chỉ mục", nên sinh viên dễ hiểu nhầm rằng quét một lượt cũng sắp được, chỉ trong 44 ms.

**(b) Kết nối vòng lặp lồng** (`s01-10`)
- *Ý tưởng:* với mỗi bản ghi của quan hệ ngoài, quét toàn bộ quan hệ trong và giữ các cặp thỏa $\theta$.
- *Từng bước:* đọc từng khối của $r$. Với mỗi bản ghi trong khối, quay về khối đầu của $s$ và đọc hết $s$; cặp nào thỏa điều kiện thì đưa vào khối ra.
- *Vì sao giải được bài toán:* xét đủ mọi cặp thì không sót cặp nào. Tuy vậy, điều quan trọng là cách này **dùng được với mọi $\theta$, không cần chỉ mục hay thứ tự**, và điều đó không rút ra được từ trang chiếu (`s01-10`).
- *Khác cách trước ở đâu:* đây là bài toán khác (ghép hai bảng). Điểm chung với (a) là cả hai đều trả giá cho từng bản ghi. Nhưng trang không nói điểm chung này ra, nên không rút ra được từ trang chiếu (`s01-10`, `s01-11`).
- **Những chỗ không rút ra được từ trang chiếu:**
  - Bộ nhớ dùng bao nhiêu khối (`s01-10`). Thực ra là 1 khối cho $r$, 1 khối cho $s$, 1 khối ra.
  - Vì sao số lần định vị là $n_r+b_r$ (`s01-10`). Cụ thể: mỗi lần quét $s$ tốn 1 lần, và mỗi khối của $r$ cũng tốn 1 lần vì đầu đọc vừa rời khỏi $s$.
  - Vì sao đổi vai hai bảng làm giảm số lần truyền nhưng tăng số lần định vị (`s01-10`). Thay số để kiểm cần $n_r=5\,000$ và $10\,000$, mà hai số này không có trên mặt trang.
  - Mốc trường hợp tốt nhất 58 ms (`s01-10`). Bảng mạch ghi đây là đầu ra của mạch 1, nhưng mặt trang không có con số này.

**(c) Sắp xếp–trộn ngoài, kết nối theo khối, chỉ mục, trộn, băm** chỉ hiện dưới dạng tên ở `s01-04` và trong bảng `s01-11`. Mạch 1 không đặt mục tiêu giải thích chúng, nên không tính là lỗi. Tuy vậy, `s01-11` dùng các tên đó như thể sinh viên đã biết (xem mục 3).

### 1.3. Các công thức chính

| Công thức | Kể lại được từ mặt trang | Chỗ hổng |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-02`, `s01-06`, `s01-08`) | $b$ là số khối chuyển giữa đĩa và bộ nhớ, mỗi khối mất 0,1 ms. $S$ là số lần đầu đọc phải nhảy tới chỗ mới, mỗi lần mất 4 ms. Cộng hai phần thì ra thời gian. Bảng ở `s01-08` cho thấy phần định vị gần như chiếm hết thời gian của cách đọc qua chỉ mục. | **Quy ước đếm định vị** ("đọc xen kẽ nhiều tệp thì mỗi khối 1 lần; đọc liền một mạch một đoạn thì 1 lần") và **"không tính lần ghi kết quả cuối"**: không rút ra được từ trang chiếu (`s01-06`). Mạch 2 sẽ cần cả hai quy ước này để hiểu $b_r(2p+1)$. |
| $b_r=\lceil n_r/f_r\rceil$ (`s01-02`) | Số khối bằng số bản ghi chia cho số bản ghi mỗi khối, làm tròn lên. | Việc của sinh viên ở trang này là "tính $b_r$ của hai bảng mẫu", nhưng $n_r$ và $f_r$ của hai bảng mẫu không có trên trang: không rút ra được từ trang chiếu (`s01-02`). |
| $M<b_r$ "kể cả khối vào và ra" (`s01-06`) | Bộ nhớ nhỏ hơn bảng. | Con số $M=3$ và tỉ lệ 0,75 % (việc của sinh viên ở trang này) không có trên trang. Ý "khối vào và khối ra cũng chiếm chỗ" không có hình minh họa: không rút ra được từ trang chiếu (`s01-06`). |
| $n_r\,b_s+b_r$ truyền; $n_r+b_r$ định vị (`s01-10`) | Đoán được $n_r\,b_s$ là "mỗi bản ghi ngoài đọc lại $b_s$ khối", còn $b_r$ là "đọc $r$ một lần". | Hai công thức chỉ nằm ở tiêu đề cột bảng, không có nhãn hay dòng "Trực quan.". Số hạng $b_r$ trong số lần định vị: không rút ra được từ trang chiếu (`s01-10`). |
| Hệ số "khoảng 932 lần" (hình `s01-08`) | Bằng 41 000 chia 44. | Không có hổng. |

**Tóm lại:** sinh viên kể được phần "vấn đề" và "cách thô đắt". Họ không kể được *vì sao* hai cách thô đắt (thiếu dữ kiện $n_r$, $h_i$, giả thiết bộ đệm), không biết truy vấn thật nào cần hai phép toán, và không biết mạch kết lại bằng bài học gì.

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Bài toán sắp xếp | Bài toán kết nối | Lệch |
|---|---|---|---|
| 1. Bài toán | `s01-06` | `s01-09` | `s01-06` thiếu hai quy ước của mô hình chi phí (đếm định vị; không tính lần ghi cuối). `s01-09` không ghi $\theta$ của kết nối tự nhiên ($r.A=s.A$) và không định nghĩa $t_r\cdot t_s$. |
| 2. Ví dụ | `s01-07`, `s01-08` | `s01-09` | **Bài toán sắp xếp không có ví dụ cho bài toán**, tức một đầu vào nhỏ và đầu ra của nó. `s01-07`/`s01-08` là ví dụ chi phí của một *cách làm*. Ví dụ mười hai bản ghi (g24 … a14) mà ghi chú dùng ở §1.2 tới mạch 2 mới xuất hiện. |
| 3. Ứng dụng, vai trò trong hệ thống thật | `s01-11` | `s01-11` | (i) Bảng ứng dụng đứng **sau** thuật toán thô `s01-10`. Với bài toán sắp xếp, ứng dụng cách ví dụ của nó tới ba trang kết nối. (ii) **Vai trò của thuật toán** không có trên trang: bộ tối ưu chọn thuật toán kết nối theo chi phí ước lượng $b\,t_T+S\,t_S$ (DSC §15.1–15.2, ghi chú §1.3); các truy vấn `ORDER BY`, `DISTINCT`, `GROUP BY`, nạp B+-Tree cần sắp xếp (ghi chú §1.2). |
| Cách làm thô (thuật toán phụ, vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | (đọc qua chỉ mục, `s01-07`/`s01-08`) | VÒNG-LẶP-LỒNG `s01-10` | Có ý tưởng và mã giả. **Phần độ phức tạp chỉ là tiêu đề cột**: không dẫn giải, không tách hai số hạng, thiếu trường hợp tốt nhất 58 ms (có ở VD 13.4 và ở bảng mạch). Thiếu giả thiết bộ nhớ 3 khối. Nhận xét thêm: cách thô này đứng trước ứng dụng, ngược trình tự bài toán → ví dụ → ứng dụng. |
| 4–9 | ở mạch 2–3 | ở mạch 4–5 | Không lệch: mạch giới thiệu chỉ đi bước 1–3. `s01-08` ("Khối liền nhau chung một lần định vị") đã đặt sẵn tính chất đầu tiên của mạch 2. Đây là điểm tốt. |
| 10. Bài tập cuối mạch | — | — | **Mạch 1 không có bài tập.** Ghi chú có Bài tập 13.1 (DSC 15.3, vòng lặp lồng) nằm đúng cuối §1, nhưng storyboard chỉ đưa nó vào bảng "Bài tập về nhà". |
| Kết mạch và cầu sang mạch sau (NT13) | — | — | Không trang nào nói câu kết của §1: "Hai cách làm thô trả giá cho mỗi bản ghi… mỗi khối phải được đọc ít lần, theo các khối liền nhau". Liên kết 1 → 2 và 3 → 4 trong bảng mạch dựa vào câu này. |

Các lệch phụ:
- `s01-02` nhắc min-heap và TRỘN, nhưng mạch 1 không dùng hai thứ này (mạch 2 mới cần). Ngược lại, thứ mạch 1 cần ngay là hai bảng mẫu với $n_r$, $f_r$, cây không phân cụm, $h_i$, thì lại không có.
- `s01-02` và `s01-06` tô `\tA`/`\tB` cho công thức dù trang không có biểu diễn thứ hai. Điều này trái quy ước NT32 ở mục 2 của chính storyboard: "chỉ tô khi trang có biểu diễn thứ hai".
- Công thức $b\,t_T+S\,t_S$ lặp ba lần (`s01-02`, `s01-06`, `s01-08`), trong khi các quy ước đếm thật sự cần lại không có.

---

## 3. Góp ý theo trang (xếp theo thứ tự cần sửa trước)

### Ưu tiên 1: đưa đủ dữ kiện để sinh viên tự tính

**`s01-05` (Vấn đề trung tâm).** Đây là chỗ hợp lý nhất để đặt hai bảng mẫu (VD 13.1), vì mọi trang sau đều cần chúng.
- Thay hộp chữ bằng **hình H1** (mô tả ở mục 4) và hai câu truy vấn trong `code`:
  - `SELECT * FROM takes ORDER BY ID`
  - `SELECT * FROM takes JOIN student USING (ID)`
- Câu hỏi đổi thành: "**Câu hỏi:** với 3 hoặc 25 khối bộ nhớ, mỗi truy vấn tốn bao nhiêu lần đọc ghi đĩa?"
- Thêm một dòng nối với Bài 12: "Bài 12: tìm một bản ghi qua B+-Tree mất 20,5 ms. Ở đây phải đọc mọi bản ghi." Dòng này trả lời câu "vì sao cần".
- Trang có hình nên trần là 30 chữ. Cần bỏ phần chữ mô tả kích thước bảng, vì hình đã ghi số.

**`s01-07`.**
- Thêm một dòng dữ kiện: "10 000 bản ghi lưu theo thứ tự chèn; cây cao 4, lá đã trong bộ đệm."
- Nhờ vậy ba phương án 4 · 400 · 10 000 thành ba cách hiểu có lý: chiều cao cây, số khối, số bản ghi.
- Trong hình, hàng lá nên ghi nhãn "khóa tăng dần" để nhắc B+-Tree tại chỗ. Khi đó có thể bỏ dòng "Nhắc lại: B+-Tree" ở `s01-02`.

**`s01-08`.**
- Đổi bảng thành bốn cột `Cách đọc | b | S | ms`, để việc "điền $b$, $S$" có ô để điền.
- Đổi tên hàng thứ hai thành "đọc hết bảng một lần (chưa sắp)", để sinh viên khỏi hiểu nhầm lượt quét là một cách sắp 44 ms.
- Thêm một dòng "**Kết luận:** qua chỉ mục, mỗi bản ghi tốn một lần định vị."

**`s01-10`.**
- Ghi giả thiết "Bộ nhớ: 1 khối $r$, 1 khối $s$, 1 khối ra".
- Đưa công thức ra khỏi tiêu đề cột, viết theo NT31:
  $$\underbrace{\tA{n_r\,b_s}}_{(1)}+\underbrace{\tA{b_r}}_{(2)}\ \text{truyền},\qquad \underbrace{\tB{n_r}}_{(3)}+\underbrace{\tB{b_r}}_{(4)}\ \text{định vị}$$
  Chú giải: "(1) quét lại $s$ · (2) đọc $r$ · (3) mỗi lần quét $s$ · (4) quay về $r$". Dòng "**Trực quan.** Mỗi bản ghi ngoài quét lại cả $s$."
- Trong bảng ghi rõ $n_r$ (5 000; 10 000), để phép thay số kiểm được.
- Thêm hàng "tốt nhất: $s$ vừa bộ nhớ | 500 | 2 | 58 ms". Đây là mốc mà bảng mạch đã hứa.

### Ưu tiên 2: sắp lại trình tự và đóng mạch

Đề xuất thứ tự mới, vẫn đủ 11 trang:

| Vị trí | Trang | Ghi chú |
|---|---|---|
| 01–05 | giữ nguyên | `s01-05` sửa như trên |
| 06 | Bài toán sắp xếp | thêm hình H2 |
| 07–08 | Câu hỏi, lời giải sắp qua chỉ mục | |
| 09 | Bài toán kết nối | |
| 10 | **Ứng dụng** (chuyển từ `s01-11` lên) | cả hai bài toán đều xong bước 1–3 trước khi vào cách thô |
| 11 | **Vòng lặp lồng** (chuyển từ `s01-10` xuống) | đóng mạch |

Vòng lặp lồng đặt cuối vì nó là mốc trực tiếp của mạch 4 (bảng mạch: "3 → 4 … cách làm thô 220 410 ms của mạch 1"). Trang cuối mạch mang thêm:
- Dòng "**Kết luận:** hai cách thô trả giá cho từng bản ghi: 10 000 lần định vị; 5 000 lần quét $s$. Cần đọc mỗi khối ít lần, liền nhau." Dòng này là cầu sang mạch 2 và mạch 4.
- Dòng tiêu đề "Bài tập 13.1 (DSC 15.3): vòng lặp lồng, hai cách đặt quan hệ ngoài." Dòng này đáp bước 10 ở mức tối thiểu. Lời giải để ở bảng bài tập về nhà.

Trần chữ sẽ chật nếu trang 11 vừa có hình H4, vừa có công thức nhãn, vừa có kết luận. Có hai cách:
- Rút câu mở dài "Vòng lặp lồng (nested-loop join): mỗi bản ghi…" (khoảng 20 chữ) thành tiêu đề dạng câu "Mỗi bản ghi ngoài quét cả quan hệ trong", và đưa thuật ngữ tiếng Anh vào chú thích hình.
- Hoặc chuyển dòng Bài tập 13.1 lên trang ứng dụng.

### Ưu tiên 3: bổ sung ví dụ đầu vào → đầu ra và quy ước chi phí

**`s01-06`.**
- Dòng "Mô hình:" đã lặp ở `s01-02`. Thay nó bằng hai quy ước mà mạch 2 sẽ cần:
  - "Đọc xen kẽ nhiều tệp: mỗi khối một lần định vị; đọc liền một đoạn: một lần."
  - "Không tính lần ghi kết quả cuối."
- Thêm hình H2 (mười hai bản ghi) để bài toán có ví dụ đầu vào → đầu ra. Đây cũng là dữ liệu của trang chạy tay `s02-06`, nên sinh viên gặp lại dữ liệu quen.
- Trang có hình nên trần là 30 chữ. Cần bỏ "kể cả khối vào và ra" khỏi chữ, chuyển ý này vào nhãn hình.

**`s01-09`.**
- Ghi rõ "$\theta$: $r.A=s.A$". Dòng đầu ra nên nói "$t_r\cdot t_s$: nối hai bản ghi, $A$ giữ một lần".
- Thêm câu nối với bảng mẫu: "Bảng mẫu: ghép đăng ký học với sinh viên theo `ID`."

**`s01-11` (ứng dụng)** đang dùng thuật ngữ sinh viên chưa học: "đoạn", "băm thay theo khối", "phát bảng nhỏ", "khóa chung", và các tên tiếng Anh Merge Join, Hash Join. Hai ô "—" của MySQL và Spark còn gợi ý sai rằng hai hệ thống này không sắp xếp. Đề xuất:
- Đổi cột thành `Nơi dùng | Vì sao cần | Mạch học`, với năm hàng:
  - SQL `ORDER BY`, `GROUP BY`, `DISTINCT`: sắp xếp, mạch 2–3;
  - PostgreSQL: "sắp vượt `work_mem` (4 MB) thì ghi tệp tạm ra đĩa";
  - bộ tối ưu truy vấn: "chọn cách kết nối theo $b\,t_T+S\,t_S$ ước lượng", mạch 4–5;
  - MySQL 8.0: "không có chỉ mục: kết nối theo khối, sau thay bằng băm";
  - MapReduce: "sắp theo khóa trước bước Reduce".
- Hàng "bộ tối ưu" chính là *vai trò của thuật toán trong hệ thống thật* mà bước 3 yêu cầu.
- Nếu còn chỗ, thêm hình H5 (cây kế hoạch thực thi).

### Ưu tiên 4: các trang khung

- **`s01-02`.** Bỏ hai mục "min-heap, TRỘN" (đưa sang trang tiêu đề hoặc trang đầu của mạch 2). Bỏ tô màu `\tA`/`\tB`, vì trang không có biểu diễn thứ hai. Đổi việc của sinh viên thành "đọc ký hiệu" hoặc chuyển việc tính $b_r$ sang `s01-05` có hình H1.
- **`s01-04`.** Nên trình bày thành hai cột theo hai bài toán: "Sắp xếp: mạch 2, 3" và "Kết nối: mạch 1 (thô), 4, 5", với "Tổng kết", "Bài tập" ở dưới. Đây là ý của hình `cau-truc-bai-13.svg` mà storyboard đã bỏ. Danh sách vẫn đánh số khớp `#/N`. Cách này giúp sinh viên thấy ngay hai mạch song song.

---

## 4. Hình đề xuất

**H1. `bang-mau-bo-nho-slide.svg` (`s01-05`)**
- *Thành phần:* ba dải ngang cùng tỉ lệ, mỗi khối là một ô nhỏ.
  - "đăng ký học: 400 khối", ghi phụ "10 000 bản ghi · 25/khối";
  - "sinh viên: 100 khối", ghi phụ "5 000 bản ghi · 50/khối";
  - "bộ nhớ: 3 khối", viền đậm, rất ngắn so với hai dải trên;
  - bên cạnh, một khung nét đứt "hoặc 25 khối".
- *Chú thích:* nhãn "0,75 %" cạnh dải bộ nhớ; nhãn "B+-Tree trên `ID`, không phân cụm, cao 4" gắn vào dải đăng ký học.
- *Tác dụng:* sinh viên *thấy* bộ nhớ nhỏ thế nào so với bảng. Hình cũng thay toàn bộ dữ kiện VD 13.1 mà các trang sau cần.

**H2. `sap-xep-bai-toan-slide.svg` (`s01-06`)**
- *Thành phần:*
  - hàng trên "vào": 12 ô g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14;
  - một khung viền đậm "bộ nhớ: 3 khối" chỉ trùm được ba ô đầu;
  - hàng dưới "ra": a14, a19, b14, c33, d7, d21, d31, e16, g24, m3, p2, r16;
  - mũi tên "theo A không giảm" nối hai hàng.
- *Tác dụng:* đây là ví dụ đầu vào → đầu ra của bài toán. Khung 3 ô cho thấy ngay vì sao không sắp một lần trong bộ nhớ được.

**H3. Sửa `sap-qua-chi-muc-thoi-gian-slide.svg` (`s01-08`)**
- *Vấn đề:* trục logarit không thể hiện đúng tỉ lệ của thanh chồng hai phần. Phần "truyền" 1 000 ms và phần "định vị" 40 000 ms sẽ bị méo.
- *Đề xuất:* trục **tuyến tính** 0–42 000 ms.
  - Thanh "qua chỉ mục": phần truyền 1 000 ms và phần định vị 40 000 ms (tô `term-b`, có nhãn chữ "định vị").
  - Thanh "đọc hết bảng một lần" chỉ là một vạch mảnh, mũi tên chỉ vào ghi "44 ms".
  - Giữ nhãn "khoảng 932 lần".
- *Tác dụng:* thanh 44 ms gần như vô hình chính là thông điệp cần truyền.

**H4. `vong-lap-long-slide.svg` (`s01-10`, chuyển xuống vị trí 11)**
- *Thành phần:* tách hàng trên của `bo-nho-theo-khoi-slide.svg` (`s04-03`) thành bản riêng.
  - bên trái, đĩa với dải "$r$: 100 khối" và "$s$: 400 khối";
  - bên phải, bộ nhớ ba ô "khối $r$", "khối $s$", "ra";
  - một mũi tên vòng từ dải $s$ về ô "khối $s$", nhãn "quét $s$: 5 000 lần";
  - một mũi tên đơn từ dải $r$, nhãn "đọc $r$: 1 lần".
- *Tác dụng:* mạch 4 sẽ đặt hình này cạnh nửa dưới ("quét $s$: $\ell$ lần"), nên sinh viên thấy cải tiến bằng chính hình đã gặp. Nếu muốn nối ví dụ nhỏ với công thức, thêm một dòng chữ dưới hình: "$r$, $s$ của trang trước, 2 bản ghi mỗi khối: $7\cdot3+4=25$ lần truyền". Mạch 4 (VD 13.9) sẽ cho 10 lần truyền trên cùng dữ liệu, thành một cặp so sánh rõ.

**H5 (tùy chọn). `ke-hoach-truy-van-slide.svg` (trang ứng dụng)**
- *Thành phần:* hai cây kế hoạch thực thi dạng sơ đồ, không số đo.
  - cây trái: nút "Sắp theo `ID`" trên nút "Quét đăng ký học";
  - cây phải: nút "Kết nối theo `ID`: chọn cách nào?" với hai con "Quét sinh viên", "Quét đăng ký học";
  - một hộp "bộ tối ưu: so $b\,t_T+S\,t_S$" chỉ vào nút kết nối.
- *Tác dụng:* thể hiện trực tiếp vai trò của thuật toán trong hệ thống thật.

---

## 5. Điểm mạnh nên giữ

- Cặp câu hỏi và lời giải `s01-07`/`s01-08` lộ đúng hiểu nhầm "chỉ mục cho sẵn thứ tự nên rẻ". Dòng "Trực quan." của `s01-08` là cầu tự nhiên sang tính chất đầu của mạch 2.
- Hình `s01-09` (năm đường nối, ba bản ghi xám) cho ví dụ kết nối rõ ràng. Hai quan hệ nhỏ này lại được dùng ở mạch 4 và 5, nên dữ liệu liên tục.
- Luận đề ở `s01-01` ngắn, chỉ dùng từ sinh viên đã biết, và đúng là câu trả lời mà cả bài hướng tới.

---

Ba tiêu chí "Hiểu trực quan thuật toán", "Trực quan hóa", "Từ lý thuyết đến thuật toán" được storyboard miễn ở vòng rà. Bảng dưới vẫn chấm theo yêu cầu. Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại có nhiều chỗ "không rút ra được từ trang chiếu". "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa làm đủ: các con số ở `s01-10` không lần ngược được về dữ kiện, và công thức chi phí không có nhãn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

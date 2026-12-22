# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà lại storyboard Bài 13, mạch 1 "Mở đầu" (`lec13-s01-01` … `lec13-s01-11`), bản đã sửa

Báo cáo viết mã trang dạng rút gọn `s01-kk`, tức `lec13-s01-kk`. Mục 1 chỉ dùng mục **Mặt trang** và hình dự kiến: trường **Hình** của từng trang và các dòng của mạch 1 trong bảng hình §5 của `storyboard-chung.md`. Các mục sau đối chiếu thêm với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md` §1.

**Tóm tắt.** Bản sửa đã làm phần lớn các việc nhỏ về dữ kiện. Các trang giờ có hai bảng mẫu, có 10 000 bản ghi, có bảng điền $b$, $S$, có hàng "tốt nhất 58 ms", bảng ứng dụng gọn hơn, và màu đã bỏ ở trang không có biểu diễn thứ hai. Những việc làm thay đổi cách sinh viên hiểu bài thì gần như chưa làm:
- chưa thêm hình nào trong H1–H5;
- chưa có câu kết mạch, chưa có bài tập cuối mạch;
- công thức chi phí của vòng lặp lồng chưa có nhãn.

Có một chỗ **lùi**: công thức chi phí vòng lặp lồng nay biến mất hẳn khỏi `s01-10`. Có một **lỗi mới**: `s01-09` ghi "$\theta$: cùng `ID`", trong khi hình ví dụ nối theo thuộc tính $A$.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bảng đăng ký học có 400 khối, bảng sinh viên 100 khối, mà bộ nhớ chỉ có 3 hoặc 25 khối (`s01-05`). Phần này hỏi: sắp một bảng, hay ghép hai bảng theo `ID`, thì tốn bao nhiêu lần đọc ghi đĩa? Luận đề cho trước câu trả lời: "nhanh khi mỗi khối qua đĩa ít lần" (`s01-01`).

Mạch đi qua bốn chặng:
1. nêu hai bài toán: sắp xếp ngoài (`s01-06`) và kết nối (`s01-09`);
2. cho thấy hai cách dễ nghĩ ra mà rất đắt: đọc qua chỉ mục 41 000 ms so với quét 44 ms (`s01-07`, `s01-08`), vòng lặp lồng 220 410 hoặc 141 640 ms so với 58 ms (`s01-10`);
3. kết bằng bảng các hệ thống thật (`s01-11`).

Những chỗ chưa kể được:
- **Vì sao phải sắp hoặc ghép cả bảng, vì sao B+-Tree của Bài 12 không đủ:** không rút ra được từ trang chiếu (`s01-05`). Trang không có truy vấn SQL nào. Chỉ đến `s01-11` mới thấy "`ORDER BY` vượt bộ nhớ", tức là sau khi mọi ví dụ đã chạy xong.
- **Bài học chung của mạch:** chỉ đoán được qua luận đề `s01-01` và dòng "Trực quan." của `s01-08`. Ý "hai cách thô đều trả giá theo từng bản ghi, nên mỗi khối phải được đọc ít lần và liền nhau" không rút ra được từ trang chiếu (`s01-10`, `s01-11`). Không trang nào nói mạch 2 sẽ làm gì.

### 1.2. Các phương pháp xuất hiện

**(a) Sắp bảng đăng ký học bằng cách đọc qua chỉ mục** (`s01-07`, `s01-08`)
- *Ý tưởng:* lá B+-Tree đã xếp `ID` tăng dần, nên đi theo lá và lấy bản ghi theo mũi tên là ra thứ tự đúng.
- *Từng bước (theo hình):* đi các lá từ trái sang phải. Mỗi mã `ID` có một mũi tên tới một khối rải rác trong 400 khối. Lần nào cũng phải nhảy tới khối đó để đọc, rồi mới sang mã kế.
- *Vì sao giải được:* kết quả ra đúng thứ tự `ID`.
- *Khác "quét bảng" ở đâu:* quét đọc 400 khối liền nhau, chỉ 1 lần định vị. Qua chỉ mục thì mỗi bản ghi tốn 1 lần định vị. Lần này sinh viên kể được vì sao đáp án là 10 000, vì trang đã ghi "10 000 bản ghi". **Đây là chỗ cải thiện rõ.**
- Những chỗ không rút ra được từ trang chiếu:
  - Phương án "4" ứng với cái gì (`s01-07`). Chiều cao cây chưa có trên trang, nên đây là phương án nhiễu vô nghĩa.
  - Có tính lần đọc các nút lá hay không (`s01-07`). Giả thiết "lá đã trong bộ đệm" chưa có.
  - Quét bảng có cho ra thứ tự hay không (`s01-08`). Hàng "quét bảng" đặt ngang hàng "qua chỉ mục" trong cùng một bảng "sắp". Sinh viên dễ hiểu là quét cũng sắp được, chỉ mất 44 ms.

**(b) Kết nối vòng lặp lồng** (`s01-10`)
- *Ý tưởng:* với mỗi bản ghi của quan hệ ngoài, quét cả quan hệ trong.
- *Từng bước:* đọc từng khối của $r$. Với mỗi $t_r$ trong khối, quay về khối đầu của $s$ và đọc hết $s$. Cặp nào thỏa $\theta$ thì thêm vào khối ra.
- *Vì sao giải được:* xét đủ mọi cặp thì không sót cặp nào.
- *Khác cách trước ở đâu:* đây là bài toán khác. Điểm chung "trả giá theo từng bản ghi" thì không rút ra được từ trang chiếu (`s01-10`, `s01-11`).
- Những chỗ không rút ra được từ trang chiếu (`s01-10`):
  - Bộ nhớ dùng mấy khối. Cột "xấu nhất" xấu so với cái gì.
  - Cách tính 2 000 100 và 5 100. Sinh viên có thể đoán $5\,000\cdot400+100$ nhờ bảng ở `s01-05`. Nhưng ý "+100 lần định vị vì mỗi khối của $r$ phải định vị lại sau khi đầu đọc rời $s$" thì không có đâu cả.
  - Vì sao đổi vai làm giảm số lần truyền mà tăng số lần định vị. Trang cho thấy *sự kiện* này qua số trong bảng, nhưng không cho *lý do*.
  - Cách này dùng được với mọi $\theta$, không cần chỉ mục hay thứ tự. Đây là lý do nó làm mốc cho mạch 4.

**(c) "sắp ngoài; lồng, trộn, băm", "gửi bảng nhỏ", "sắp theo khóa"** (`s01-11`) chỉ hiện dưới dạng tên. Đây là mạch mở đầu nên chấp nhận được. Riêng chữ "lồng" đứng một mình thì sinh viên không đọc ra là "vòng lặp lồng".

### 1.3. Các công thức chính

| Công thức | Kể lại được | Chỗ hổng |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-02`, `s01-06`, `s01-08`) | $b$ là số khối chuyển, mỗi khối 0,1 ms. $S$ là số lần đầu đọc nhảy chỗ, mỗi lần 4 ms. `s01-08` gắn nhãn (1) truyền, (2) định vị và thay số cho hai cách đọc; hình cho thấy phần định vị chiếm gần hết. `s01-06` nay có quy ước "một dãy khối liền nhau: một lần định vị". | Quy ước "đọc xen kẽ nhiều tệp: mỗi khối một lần định vị" và "không tính lần ghi kết quả cuối" không rút ra được từ trang chiếu (`s01-06`). `s01-10` cần quy ước đầu, mạch 2 cần cả hai. |
| $b_r=\lceil n_r/f_r\rceil$ (`s01-02`) | Ghép với bảng ở `s01-05` thì kiểm được: 5 000/50 = 100, 10 000/25 = 400. | Việc "tính $b_r$ của hai bảng mẫu" lại giao ở `s01-02`, trước khi bảng mẫu xuất hiện ở `s01-05`. |
| $M<b_r$ (`s01-06`) | Bộ nhớ nhỏ hơn bảng. | Ý "các khối đệm vào và ra cũng nằm trong $M$" đã bị bỏ khỏi chữ và chưa chuyển vào hình nào: không rút ra được từ trang chiếu (`s01-06`). |
| $r\bowtie_\theta s$ (`s01-09`) | Đầu ra gồm mọi cặp thỏa $\theta$. Hình có năm đường nối và ba bản ghi xám. | $t_r\cdot t_s$ là gì: không rút ra được (`s01-09`). Trang ghi "$\theta$: cùng `ID`", còn hình nối theo $A$ (a3–aA), nên sinh viên không biết điều kiện thật là gì. Ký hiệu "a3" nghĩa là $A=a$, $B=3$ cũng không có trên trang. |
| Chi phí vòng lặp lồng $n_r b_s+b_r$; $n_r+b_r$ (`s01-10`) | Chỉ đoán ngược được từ các số trong bảng. | **Công thức không có trên mặt trang.** Bản trước còn để nó ở tiêu đề cột, bản này bỏ luôn. Trong khi đó "Việc của sinh viên" vẫn là "thay số vào $n_r\,b_s+b_r$". Không rút ra được từ trang chiếu (`s01-10`). |
| Hệ số khoảng 932 (hình `s01-08`) | Bằng 41 000 chia 44. | Không. |

**Tóm lại:** so với lần trước, sinh viên kể được trọn ví dụ sắp qua chỉ mục. Vẫn chưa kể được vì sao vòng lặp lồng đắt theo từng số hạng, chưa biết $\theta$ của ví dụ kết nối là gì, và chưa biết mạch kết lại bằng bài học nào.

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Đưa hai bảng mẫu lên vấn đề trung tâm | `s01-05` | **Đã làm** (bảng 4 cột) | Tốt, mọi trang sau có số để dựa. Nhưng còn thiếu hình H1, hai câu SQL và câu nối Bài 12 ("tìm một bản ghi 20,5 ms; ở đây phải đọc mọi bản ghi"), nên chưa trả lời câu "vì sao cần". |
| Câu hỏi "3 hoặc 25 khối, tốn bao nhiêu lần đọc ghi đĩa" | `s01-05` | **Đã làm** | Tốt. |
| Thêm "10 000 bản ghi, thứ tự chèn; cây cao 4; lá trong bộ đệm" | `s01-07` | **Làm một nửa** | Có 10 000 bản ghi và thứ tự chèn. Thiếu "cây cao 4" và "lá trong bộ đệm", nên phương án "4" vẫn vô nghĩa. |
| Bảng bốn cột để điền $b$, $S$ | `s01-08` | **Đã làm** | Tốt. Ô ms có thay số tô hai màu, hợp với hình hai phần. |
| Đổi tên "quét bảng" thành "đọc hết bảng (chưa sắp)" | `s01-08` | **Chưa làm** | Hiểu nhầm "quét cũng sắp được" vẫn còn. |
| Thêm dòng "Kết luận" | `s01-08` | Thay bằng "Trực quan. Khối liền nhau chung một lần định vị." | Chấp nhận được, vì dòng này là cầu sang tính chất đầu của mạch 2. |
| H3: trục tuyến tính | hình `s01-08` | **Chưa làm** (vẫn trục logarit) | Thanh chồng hai phần trên trục logarit vẫn vẽ sai tỉ lệ (mục 4). |
| Giả thiết bộ nhớ 1 + 1 + 1 khối | `s01-10` | **Chưa làm** | |
| Công thức NT31 có nhãn, dòng "Trực quan." | `s01-10` | **Chưa làm, và lùi** | Công thức không còn trên trang. |
| Ghi $n_r$ trong bảng | `s01-10` | Gián tiếp | $n_r$ đọc được từ bảng ở `s01-05`, chấp nhận được. |
| Hàng "tốt nhất: $s$ vừa bộ nhớ", 58 ms | `s01-10` | **Đã làm** | Tốt, khớp đầu ra của mạch ở bảng mạch. |
| H4: hình bộ nhớ của vòng lặp lồng | `s01-10` | **Chưa làm** | Trang không có trường **Hình**. |
| Chuyển ứng dụng lên trước vòng lặp lồng | `s01-10`, `s01-11` | **Không làm**, ghi là "quyết định của tác giả" | Xem mục 3. |
| Câu kết mạch, cầu sang mạch 2 và 4 | trang cuối | **Chưa làm** | |
| Bài tập 13.1 ở cuối mạch | trang cuối | **Chưa làm** | Mục 0, điểm 9 của `storyboard-chung.md` vẫn ghi "chỉ ở bảng Bài tập về nhà". |
| Hai quy ước đếm định vị | `s01-06` | **Làm một nửa** | Có quy ước "dãy liền nhau: một lần". Thiếu "đọc xen kẽ: mỗi khối một lần" và "không tính lần ghi cuối". |
| H2: mười hai bản ghi vào và ra | `s01-06` | **Chưa làm** | Bài toán sắp xếp vẫn chưa có ví dụ đầu vào và đầu ra. |
| Ghi "$\theta$: $r.A=s.A$", định nghĩa $t_r\cdot t_s$ | `s01-09` | **Làm sai** | Trang ghi "$\theta$: cùng `ID`", trái với hình. $t_r\cdot t_s$ vẫn chưa định nghĩa. |
| Viết lại bảng ứng dụng, bỏ ô "—" và tên tiếng Anh | `s01-11` | **Đã làm phần lớn** | Gọn hơn, không còn ô "—". Nhưng chưa có hàng "bộ tối ưu chọn thuật toán theo chi phí" (vai trò trong hệ thống thật), chưa nối sang mạch học, và chữ "lồng" khó đọc. |
| Bỏ màu `\tA`/`\tB` ở trang nhắc lại | `s01-02`, `s01-06` | **Đã làm** | Tốt. |
| Bỏ min-heap và TRỘN khỏi trang tiên quyết | `s01-02` | Không làm | **Chấp nhận giữ.** Trang tiên quyết của khung NT11 phục vụ cả bài, không chỉ mạch 1. Nhưng nên thêm hai thứ mạch 1 cần ngay (mục 4). |
| Trang "Nội dung" hai cột | `s01-04` | Không làm | Ưu tiên thấp, giữ được. |

Tính chung: khoảng 8 trên 20 đề xuất đã làm trọn, 3 làm một nửa, 1 làm sai, 1 lùi. Phần đã làm là phần thêm dữ kiện. Phần chưa làm là hình, công thức có nhãn và việc đóng mạch, và đây chính là ba thứ quyết định ba tiêu chí trực quan.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Sắp xếp | Kết nối | Lệch còn lại |
|---|---|---|---|
| 1. Bài toán | `s01-06` | `s01-09` | `s01-06` thiếu quy ước "đọc xen kẽ" và "không tính lần ghi cuối". `s01-09` sai $\theta$ và chưa định nghĩa $t_r\cdot t_s$. |
| 2. Ví dụ | `s01-07`, `s01-08` | `s01-09` | **Bài toán sắp xếp vẫn không có ví dụ đầu vào và đầu ra.** `s01-07`/`s01-08` là ví dụ chi phí của một *cách làm*, không phải của *bài toán*. Mười hai bản ghi của ghi chú §1.2 vẫn chưa xuất hiện. Bên kết nối thì có ví dụ đầu vào và đầu ra tốt. |
| Cách làm thô (thuật toán phụ, vòng rút gọn) | đọc qua chỉ mục (`s01-07`, `s01-08`) | VÒNG-LẶP-LỒNG (`s01-10`) | Bên kết nối có ý tưởng và mã giả, nhưng **thiếu bước độ phức tạp ở dạng công thức**: chỉ có số, không có biểu thức, không tách số hạng. Thiếu giả thiết bộ nhớ. |
| 3. Ứng dụng, vai trò trong hệ thống thật | `s01-11` | `s01-11` | (i) Ứng dụng đứng sau thuật toán thô; bên sắp xếp thì cách ví dụ của nó tới ba trang. Tác giả đã ghi đây là quyết định coi cách làm thô thuộc bước 2, và quyết định này nhất quán giữa hai bài toán, nên tôi không đòi đảo trang nữa. Nhưng như vậy trang ứng dụng phải gánh thêm vai trò đóng mạch (mục 4). (ii) **Vai trò của thuật toán** vẫn chưa có trên trang. Bảng chỉ ghi *hệ thống nào có* thuật toán gì, không ghi *ai chọn và chọn theo gì*: bộ tối ưu chọn thuật toán kết nối theo chi phí ước lượng (ghi chú §1.3, gạch đầu dòng đầu). |
| 4–9 | mạch 2–3 | mạch 4–5 | Không lệch. "Trực quan." ở `s01-08` đã gieo tính chất đầu của mạch 2. |
| 10. Bài tập cuối mạch | — | — | **Vẫn thiếu.** Bài tập 13.1 nằm đúng cuối §1 của ghi chú. |
| Kết mạch, cầu sang mạch sau (NT13) | — | — | **Vẫn thiếu** câu kết §1 của ghi chú. Liên kết 1 → 2 và 3 → 4 trong bảng mạch dựa vào chính câu này. |

Lệch phụ về siêu dữ liệu, không hiện trên trang nhưng dễ làm người dựng deck lạc hướng:
- `s01-06` và `s01-10` ghi dữ kiện kế thừa "$b_r=400$", "hai bảng mẫu" là "từ `s01-02`". Thực ra số này ở `s01-05`.
- `s01-03` ghi trong "Quyết định" rằng mục tiêu 5 đã "bỏ 'kích thước, chỉ mục'", trong khi mặt trang vẫn có hai chữ này (vẫn vừa 12 âm tiết). Ghi chú quyết định đã cũ, cần sửa.
- `s01-11` ghi đối tượng trung tâm là bảng `Hệ thống | Sắp xếp ngoài | Kết nối`, trong khi mặt trang dùng `Hệ thống | Cần | Thuật toán`.

---

## 4. Còn cần sửa (xếp theo thứ tự ưu tiên)

### Ưu tiên 1: sửa lỗi và chỗ lùi

**`s01-09`, sửa $\theta$ cho khớp hình.**
- Đổi "$\theta$: cùng `ID`" thành "$\theta$: cùng $A$". Số chữ giữ nguyên.
- Trong hình, thêm nhãn ngắn dưới đầu mỗi cột: "a3: A = a, B = 3" và "aA: A = a, C = A". Hai nhãn này cũng ngầm cho thấy $t_r\cdot t_s$ là bản ghi (a, 3, A). Nhãn hình ≤ 5 âm tiết không tính vào số đếm.
- Nối sang bảng mẫu ở `s01-10`, không phải ở đây. Hàng tiêu đề bảng chi phí ghi "$\theta$: cùng `ID`".
- Đổi việc của sinh viên. Hình đã vẽ sẵn năm đường nối, nên việc "tìm năm bản ghi ghép" không còn gì để làm, mà trang thường không được dùng fragment. Đề xuất: "giải thích vì sao f7, q6, cL không ghép; viết bản ghi ghép của d8".

**`s01-10`, đưa công thức chi phí trở lại, có nhãn.** Trang đang ở 39/40, nên cần lấy chỗ:
- Chuyển ý tưởng lên **tiêu đề dạng câu**, vì tiêu đề không tính vào số đếm: "Vòng lặp lồng: mỗi bản ghi ngoài quét lại cả quan hệ trong". Như vậy bỏ được dòng đầu, khoảng 10 chữ.
- Thêm công thức hiển thị (không tính vào số đếm):
  $$\underbrace{\tA{n_r\,b_s}}_{(1)}+\underbrace{\tA{b_r}}_{(2)}\ \text{truyền};\qquad \underbrace{\tB{n_r}}_{(3)}+\underbrace{\tB{b_r}}_{(4)}\ \text{định vị}$$
  Chú giải: "(1) quét lại $s$ · (2) đọc $r$ · (3) mỗi lần quét · (4) quay về $r$".
- Thêm dòng "**Giả thiết:** 1 khối $r$, 1 khối $s$, 1 khối ra." Câu này giải thích chữ "xấu nhất" và mở đường cho câu hỏi "có $M$ khối thì sao" của mạch 4.
- Cột bảng tô hai màu như `s01-08`: "$\tA{200\,010}+\tB{20\,400}=220\,410$". Nhìn cột này, sinh viên *thấy* ngay vì sao đổi vai làm giảm phần truyền mà tăng phần định vị. Màu hợp lệ theo NT32, vì công thức và bảng là hai biểu diễn của cùng đại lượng.
- Tùy chọn để nối ví dụ nhỏ với công thức: thêm hàng "$r$, $s$ của trang trước, 2 bản ghi/khối | 25 | 11 | —", tức $7\cdot3+4$ và $7+4$. Mạch 4 (VD 13.9) sẽ cho 10 lần truyền, 4 lần định vị trên cùng dữ liệu, thành một cặp so sánh rõ.

### Ưu tiên 2: chặn hiểu nhầm, đủ giả thiết

**`s01-07`.**
- Thay phương án nhiễu "4" bằng "1". Ba phương án 1 · 400 · 10 000 khi đó ứng đúng ba cách nghĩ: "chỉ mục cho sẵn thứ tự nên đọc liền một mạch" (đúng hiểu nhầm mà trang muốn làm lộ), "mỗi khối một lần" và "mỗi bản ghi một lần". Làm vậy thì khỏi phải đưa chiều cao cây lên trang.
- Đưa giả thiết "lá: trong bộ đệm" vào nhãn hình, đặt cạnh hàng lá (4 âm tiết, không tính vào số đếm).

**`s01-08`.**
- Đổi tên hàng "quét bảng" thành "quét, chưa sắp", cả trong bảng lẫn nhãn hình. Hình trong bảng hình §5 đang ghi "một lượt quét", bảng ghi "quét bảng"; cần thống nhất một tên.
- Sửa hình (mục 5, H3).

**`s01-06`.** Trang hiện ở 39/40 và không có hình. Đề xuất biến nó thành trang có hình H2 (mười hai bản ghi), bởi đây là ví dụ đầu vào và đầu ra mà bước 2 đang thiếu:
- giữ ba dòng "Sắp xếp ngoài bộ nhớ (external sorting).", "Đầu vào: …", "Đầu ra: …", khoảng 24 chữ, dưới trần 30;
- bỏ dòng "Mô hình:", vì công thức đã có ở `s01-02` và `s01-08`;
- chuyển quy ước "dãy liền nhau: một lần định vị" sang dòng "Trực quan." ở `s01-08`, nơi nó đã có sẵn;
- chuyển quy ước "đọc xen kẽ: mỗi khối một lần định vị" sang dòng "Giả thiết:" ở `s01-10`, nơi nó được dùng;
- đưa "không tính lần ghi cuối" vào nhãn hình H2 ("ra: chuyển thẳng", 4 âm tiết);
- đưa ý "$M$ kể cả khối vào và ra" vào khung bộ nhớ của H2.

### Ưu tiên 3: đóng mạch, vai trò, bài tập

**`s01-11`, trang cuối mạch.** Trang này giờ phải gánh ba việc:
- *Vai trò trong hệ thống thật:* thay hàng Spark SQL (ghi chú chỉ nêu nó để minh họa phát bảng nhỏ, và bài không dạy cách này) bằng hàng "Bộ tối ưu | mỗi phép kết nối | chọn theo $b\,t_T+S\,t_S$ ước lượng".
- *Nối sang mạch học:* đổi cột "Thuật toán" thành "Thuật toán (mạch)", ví dụ "sắp ngoài (2–3); vòng lặp lồng, trộn, băm (4–5)". Viết đủ "vòng lặp lồng" thay cho "lồng".
- *Kết mạch:* thêm dòng "**Kết luận:** hai cách thô trả giá theo từng bản ghi; cần đọc mỗi khối ít lần, liền nhau."

Ba việc này có thể vượt trần 40. Nếu vượt, giữ dòng "Kết luận" và bỏ hàng MapReduce. Ghi chú §1.2 vẫn còn hàng MapReduce trong ghi chú diễn giả.

**Bài tập cuối mạch.** Có hai cách:
- thêm dòng "Bài tập 13.1 (về nhà): vòng lặp lồng, đổi vai hai quan hệ." ở `s01-11`, nếu còn chỗ sau khi rút bảng;
- hoặc đổi việc của sinh viên ở `s01-10` thành câu hỏi có mặt trên trang: "**Câu hỏi:** đổi vai, vì sao truyền giảm mà định vị tăng?". Lời giải nằm ngay ở hai màu của cột ms. Đây là Câu hỏi tự kiểm tra 2 của ghi chú §1.

Dù chọn cách nào, cần sửa mục 0, điểm 9 của `storyboard-chung.md` cho khớp.

### Ưu tiên 4: trang khung

- **`s01-02`.** Giữ min-heap và TRỘN, vì trang tiên quyết phục vụ cả bài. Thêm hai mục mà mạch 1 cần ngay: "khối trong bộ đệm: không tốn I/O" và "tra B+-Tree cao $h_i$: đọc $h_i$ nút". Muốn có chỗ thì rút "VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO" thành "heap nhỏ nhất (min-heap)", tên thao tác để mạch 2 nhắc lại. Đổi việc của sinh viên thành "đọc ký hiệu". Việc "tính $b_r$" chuyển sang `s01-05`, ở đó sinh viên kiểm cột "Khối" bằng $\lceil n_r/f_r\rceil$.
- **`s01-05`.** Thêm hai câu SQL trong `code` (`… ORDER BY ID`, `… JOIN student USING (ID)`) và câu "Bài 12: một bản ghi 20,5 ms; ở đây phải đọc mọi bản ghi." Nếu dùng hình H1 thì bỏ bảng chữ để còn dưới trần 30.

---

## 5. Hình đề xuất (chỉ các hình còn thiếu hoặc cần sửa)

**H1. `bang-mau-bo-nho-slide.svg` (`s01-05`, thay bảng chữ).**
- *Thành phần:* ba dải ngang cùng tỉ lệ, mỗi khối một ô mảnh:
  - "đăng ký học: 400 khối", nhãn phụ "10 000 · 25/khối";
  - "sinh viên: 100 khối", nhãn phụ "5 000 · 50/khối";
  - "bộ nhớ: 3 khối", viền đậm, gần như một chấm so với hai dải trên;
  - cạnh đó một khung nét đứt "hoặc 25".
- *Chú thích:* "0,75 %" cạnh dải bộ nhớ.
- *Tác dụng:* sinh viên *thấy* vì sao không thể nạp cả bảng vào bộ nhớ. Đây là cảm nhận mà cả bài cần.

**H2. `sap-xep-bai-toan-slide.svg` (`s01-06`).**
- *Thành phần:*
  - hàng "vào": 12 ô g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14;
  - một khung viền đậm "bộ nhớ: 3 khối" trùm ba ô đầu, ghi chú "gồm cả vào, ra";
  - hàng "ra": a14, a19, b14, c33, d7, d21, d31, e16, g24, m3, p2, r16;
  - mũi tên "A không giảm"; nhãn "ra: chuyển thẳng".
- *Tác dụng:* bài toán sắp xếp có ví dụ đầu vào và đầu ra, giống `s01-09` của bài toán kết nối. Dữ liệu này lại là dữ liệu của trang chạy tay `s02-05`.

**H3. Sửa `sap-qua-chi-muc-thoi-gian-slide.svg` (`s01-08`).**
- *Vì sao phải sửa:* trên trục logarit, độ dài của một phần trong thanh chồng không tỉ lệ với giá trị của phần đó. Phần truyền 1 000 ms sẽ chiếm khoảng 3/4,6 chiều dài thanh, nhìn như "truyền chiếm phần lớn". Hình nói ngược lại đúng thông điệp của trang.
- *Đề xuất:* trục **tuyến tính** 0–42 000 ms.
  - Thanh "qua chỉ mục": phần truyền 1 000 (`term-a`, nhãn "truyền") và phần định vị 40 000 (`term-b`, nhãn "định vị").
  - Thanh "quét, chưa sắp" chỉ là một vạch, có mũi tên chú thích "44 ms".
  - Giữ nhãn "khoảng 932 lần".
- *Tác dụng:* thanh 44 ms gần như vô hình, và đó chính là điều cần thấy.

**H4. `vong-lap-long-slide.svg` (`s01-10`, tùy chỗ).**
- *Thành phần:* tách hàng trên của `bo-nho-theo-khoi-slide.svg` (`s04-03`) thành bản riêng:
  - đĩa với hai dải "sinh viên: 100" và "đăng ký học: 400";
  - bộ nhớ ba ô "khối r", "khối s", "ra";
  - mũi tên vòng "quét s: 5 000 lần" và mũi tên đơn "đọc r: 1 lần".
- *Tác dụng:* mỗi mũi tên ứng với một số hạng có nhãn của công thức. Mạch 4 sẽ đặt hàng dưới ("quét s: ℓ lần") cạnh chính hình này.
- *Về số đếm:* `s01-10` là trang listing kèm bảng. Nếu thêm hình mà trang vượt trần, ưu tiên công thức có nhãn và bỏ H4, vì trang `s04-03` đã có hình này.

**H5 (tùy chọn). Cây kế hoạch thực thi (`s01-11`).**
- *Thành phần:* nút "Kết nối theo `ID`: cách nào?" với hai con "Quét sinh viên", "Quét đăng ký học"; một hộp "bộ tối ưu: so $b\,t_T+S\,t_S$" chỉ vào nút kết nối.
- Chỉ nên làm nếu bỏ bảng sang dạng gọn hơn, vì trang có hình có trần 30.

---

## 6. Điểm mạnh nên giữ

- `s01-05` giờ là trang dữ kiện thật: mọi số của mạch (100, 400, 5 000, 10 000, 3, 25) đều truy về được trang này.
- Cặp `s01-07`/`s01-08` kể được trọn vẹn. Bảng điền $b$, $S$ với thay số tô hai màu là cách làm đúng NT31 và NT32.
- Hàng "tốt nhất: $s$ vừa bộ nhớ, 58 ms" ở `s01-10` cho sinh viên một mốc dưới, để thấy khoảng cách 141 640 so với 58.
- Bảng ứng dụng `s01-11` đã gọn, không còn ô "—" gây hiểu sai, không còn tên tiếng Anh chưa giải thích.
- Luận đề `s01-01` ngắn, chỉ dùng từ sinh viên đã biết, và đúng là câu trả lời của cả bài.

---

Ba tiêu chí "Hiểu trực quan thuật toán", "Trực quan hóa", "Từ lý thuyết đến thuật toán" được storyboard miễn ở vòng rà. Bảng dưới vẫn chấm theo yêu cầu.
- "Ý đồ của mạch" tăng nhẹ nhờ `s01-05`, nhưng vẫn dưới 9: mục Kể lại còn chỗ không rút ra được ở "vì sao cần" và "bài học của mạch".
- "Hiểu trực quan thuật toán" và "Từ lý thuyết đến thuật toán" giữ nguyên. Ví dụ sắp qua chỉ mục rõ hơn, nhưng công thức vòng lặp lồng đã mất khỏi trang.
- "Liên kết ví dụ–toán" tăng nhờ bảng điền $b$, $S$ và bảng mẫu, nhưng vẫn dưới 9: ý 3 chưa làm đủ ở `s01-10` (không có công thức), `s01-09` ($\theta$ trái hình) và `s01-06` (thiếu quy ước đếm).
- "Trực quan hóa" giữ nguyên vì chưa thêm hay sửa hình nào.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Ba bài toán trên nhiều máy", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Ba bài toán trên nhiều máy", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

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
Tôi đã đọc xong storyboard mạch 1, nhận xét lần trước, phần chung và §1 của ghi chú. Báo cáo ở dưới.

# Nhận xét storyboard mạch 1 "Ba bài toán trên nhiều máy" (Bài 02), bản đã sửa

Phạm vi: 11 trang từ `lec02-s01-01` đến `lec02-s01-11`. Tôi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và §1 của `ghi-chu.md`.

---

## 1. Kể lại như sinh viên

Phần này viết trong vai sinh viên. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến.

### 1.1 Ý đồ của mạch

Kho web 400 TB: một máy đọc hết mất 132 ngày, 1 000 máy mất 3,2 giờ (`s01-05`). Vì vậy dữ liệu phải nằm trên nhiều máy. Khi đó, mỗi kết quả cần tính là một tổng có số hạng nằm ở nhiều máy. Câu hỏi đặt ra là tính tổng đó cho đúng mà chuyển ít dữ liệu qua mạng nhất (`s01-05`, `s01-11`). Mạch đi từ con số của kho web, qua mô hình cụm máy có bản sao (`s01-06`) và thước đo $C=I+H$ (`s01-07`), tới ba bài toán: đếm từ, $y=Av$, $AB$ (`s01-08`–`s01-10`). Cuối mạch là bảng so sánh và ứng dụng (`s01-11`).

So với bản trước, giờ tôi kể được ý đồ. Còn ba chỗ hở:

- **Vì sao 1 000 máy chỉ mất 3,2 giờ.** Trang không nói mỗi máy đọc phần nằm trên đĩa của chính nó, cùng lúc với các máy khác. Bảng chỉ cho kết quả. Không rút ra được từ trang chiếu (`s01-05`).
- **Mục tiêu là ít dữ liệu "qua mạng" hay $C$ nhỏ.** `s01-05` và bìa `s01-01` nói "ít dữ liệu qua mạng". `s01-07` lại nói đọc đĩa của chính máy cũng tính vào $I$. Hai ý này khớp nhau chỉ khi biết $I$ như nhau với mọi cách làm, còn $H$ do thiết kế quyết định. Vế này đã bị bỏ khỏi `s01-07`. Không rút ra được từ trang chiếu (`s01-07`).
- **Vì sao cần bản sao.** Câu "máy hỏng hằng ngày" nằm ở ghi chú diễn giả. Không rút ra được từ trang chiếu (`s01-02`, `s01-06`).

### 1.2 Các "cách làm" xuất hiện trong mạch

Mạch 1 không có thuật toán. Sinh viên cần kể lại được năm cách làm hay mô hình dưới đây.

| Cách làm | Ý tưởng một câu | Làm gì, từng bước | Vì sao giải được | Khác cách trước ở đâu |
|---|---|---|---|---|
| Đọc trên một máy (`s01-05`, `s01-11`) | Một máy đọc hết kho rồi tính. | Đọc 400 TB, mất 132 ngày. Không biết tốc độ đọc nên không tự tính lại được, nhưng chấp nhận được. | Không giải được, vì quá chậm. | Đây là mốc so sánh. |
| Chia cho 1 000 máy (`s01-05`) | Mỗi máy đọc một phần. | Không rút ra được từ trang chiếu (`s01-05`): không thấy mỗi máy đọc 400 GB tại chỗ và cùng lúc. | Thời gian giảm 1 000 lần, nhưng không biết vì sao. | Không có câu nào cho thấy phép tính được đưa tới chỗ có dữ liệu. |
| Hệ thống tệp phân tán có bản sao (`s01-06`) | Mỗi khối có ba bản ở nhiều máy và nhiều tủ. | Tệp cắt thành khối A, B. Mỗi khối chép ba bản: A ở máy 1, 3, 4; B ở máy 1, 2, 3. Tủ 1 gồm máy 1, 2. Mất máy 1 hay mất cả tủ 1 thì hai khối vẫn còn. Phép tính đọc một bản. | Dữ liệu không mất khi máy hay tủ hỏng. **Vì sao máy hỏng là chuyện thường:** không rút ra được (`s01-06`). **Vì sao chỉ đọc một bản:** nhãn «đọc một bản» chỉ nói đọc một bản, không nói đọc nhiều bản sẽ sai thế nào. Không rút ra được (`s01-06`). | So với một máy: dữ liệu vừa được chia ra vừa được chép thêm. |
| Đo bằng $C=I+H$ (`s01-07`) | Đếm dữ liệu đi vào mọi tác vụ. | (1) Lượng dữ liệu đọc vào Map, kể cả từ đĩa của chính máy. (2) Lượng dữ liệu gửi qua mạng tới Reduce. Đầu ra bị gạch, "không tính". | Có một con số để so các cách làm. **"Tác vụ", "Map", "Reduce" là gì:** chỉ thấy là các hộp trên hình. **Vì sao đĩa của mình cũng tính, vì sao đầu ra không tính:** không rút ra được (`s01-07`). | Đây là thước đo đầu tiên, không có gì để so. |
| Ba bài toán (`s01-08`–`s01-10`) | Mỗi kết quả là một tổng có số hạng ở nhiều máy. | **Đếm từ:** máy 1 có $c_1$(chó)=1, máy 2 có $c_2$(chó)=1, gửi qua mạng, cộng ra 2. **$y=Av$:** hàng 4 nằm ở hai máy; bốn số hạng gom về $y_4=11$; máy nào cũng cần $v$. **$AB$:** số 7 góp vào hai ô, 19 và 43. | Kể lại được cho bài 1 và bài 2. Với bài 3, việc 7 phải đi tới hai nơi trên cụm máy không rút ra được từ trang chiếu (`s01-10`). Trang chỉ là một bài đại số $2\times2$. | **Một bản ghi góp vào 1 tổng hay $N$ tổng:** chỗ so sánh duy nhất là ô "góp $N$ ô", và nó lại nằm trong cột "Giới hạn" (`s01-11`). Không có "1" ở hai hàng kia để so. Không rút ra được (`s01-10`, `s01-11`). |

### 1.3 Các công thức chính

- **$C=I+H$ (`s01-07`).** Kể lại được phần lớn: $I$ là dữ liệu đọc vào Map, kể cả từ đĩa của máy mình; $H$ là dữ liệu gửi tới Reduce; đầu ra không tính. Dòng "Kho web: $I\ge4\cdot10^{14}$ B" cho $I$ một con số. Ba chỗ không rút ra được từ trang chiếu (`s01-07`):
  - vì sao có dấu $\ge$ (cách làm nào cũng phải đọc cả kho);
  - $H$ thì sao, và vì sao cả bài xoay quanh $H$;
  - lý do đọc đĩa của mình vẫn tính (khối vẫn phải vào bộ nhớ, đúng như dòng "quét $F$ khối tốn $F$ lần truyền khối" ở `s01-02`).
- **$c(w)=\sum_i c_i(w)$ (`s01-08`).** Kể lại đầy đủ. $c_i(w)$ là số lần $w$ có trong văn bản $d_i$. Tổng cộng qua các văn bản. Trên hình: 1 + 1 qua mạng thành 2.
- **$y_i=\sum_j a_{ij}v_j$ (`s01-09`).** Kể lại đầy đủ nhờ dòng $y_4=1\cdot1+1\cdot2+0\cdot3+2\cdot4=11$ và hình (hai số hạng ở máy này, hai ở máy kia). Một chỗ dễ hiểu sai: trên hình, mỗi máy giữ một khối $2\times2$, nên chỉ cần $v_j$ của hai cột nó giữ. Khẳng định "máy nào cũng cần $v$" nói quá điều hình cho thấy (xem đề xuất `s01-09`).
- **$(AB)_{ik}=\sum_j a_{ij}b_{jk}$ (`s01-10`).** Kể lại đầy đủ nhờ hai dòng có $\boxed7$ trong lời giải.
- **Bảng thời gian (`s01-05`).** Không còn công thức. 132 ngày và 3,2 giờ là con số cho sẵn, không biết từ đâu ra. Không rút ra được từ trang chiếu (`s01-05`). Mức ưu tiên thấp, vì phép tính đã nằm trong ghi chú diễn giả.

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s01-02` | Thay "Ký hiệu: $m$, $r$, $n$" bằng dòng máy hỏng và chi phí mạng; sửa "Mục đích" | **Một phần.** Bỏ $n$; sửa "Mục đích" (L9 xong). Giữ "Ký hiệu: $m$, $r$" theo NT11. Dòng máy hỏng chuyển xuống ghi chú diễn giả. | Giữ dòng ký hiệu là quyết định hợp lệ. Nhưng $m$, $r$ vẫn chưa có nghĩa, và không dùng ở trang nào của mạch 1. Cầu nối "máy hỏng" tới bản sao ở `s01-06` bị mất khỏi mặt trang. |
| `s01-05` | Hình `doc-kho-web`, nhãn thừa số, viết lại câu hỏi, bỏ dòng "Ví dụ." | **Một phần.** Câu hỏi viết lại đúng ý: giữ vế "tính đúng", không giả định bài toán đã biết. Ba dòng tính và dòng "Ví dụ." chuyển sang ghi chú diễn giả, thay bằng bảng hai cột. Không có hình. | Bảng gọn, đọc nhanh. Nhưng ý chính của hình đề xuất là "mỗi máy đọc tại chỗ, cùng lúc", và ý này mất theo hình. Đây là chỗ hở số 1 ở mục 1.1. "Mục tiêu: 3 (một phần)" không còn phép tính nào để đỡ. |
| `s01-06` | Khẳng định "mất máy 1 hay cả tủ 1"; nhãn «đọc một bản»; rút gọn dòng cụm máy | **Đủ cả ba.** | Tốt. Vai trò của tủ đã rõ. Còn thiếu lý do "vì sao cần bản sao" và "đọc thêm bản thì sao". |
| `s01-07` | Hình $I$/$H$; định nghĩa "tác vụ"; dòng thay số có vế "$H$ do thiết kế quyết định"; Nhận xét lấy từ câu tự kiểm tra 1 | **Phần lớn.** Có hình, có dòng kho web, có dòng "Trực quan." mang ý câu tự kiểm tra 1. **Thiếu:** định nghĩa "tác vụ"; vế về $H$; lý do "đĩa vào bộ nhớ". | Hình là cải tiến lớn nhất của bản này. Nhưng bỏ vế $H$ làm mất câu giải thích vì sao mục tiêu "ít dữ liệu qua mạng" trùng với mục tiêu "$C$ nhỏ". Hộp vẫn ghi "Map/Reduce" chứ không ghi "đợt 1/đợt 2". |
| `s01-08` | Thêm "Giới hạn:"; định nghĩa $c_i(w)$; nhãn hình; sửa bảng ký hiệu §3 | **Gần đủ.** $c_i(w)$, nhãn hình và §3 đã sửa (L10 xong). Giới hạn chuyển sang bảng `s01-11`. | Trang tốt nhất của mạch. Giới hạn ở `s01-11` ghi "132 ngày một máy". Đó là hậu quả của cách làm thô, không phải giới hạn của bài toán. |
| `s01-09` | Hình bốn khối; khẳng định; câu ma trận thưa; giới hạn | **Phần lớn.** Hình và khẳng định đủ. Dòng "$n=16$" bị bỏ hẳn, nên sinh viên không biết vì sao viết $n$ bản ghi chứ không phải $N^2$. Giới hạn chuyển sang `s01-11` với nội dung **sai** (mục 4, `s01-11`). | Hình đúng ý. Khẳng định "máy nào cũng cần $v$" cần nói cho đúng. |
| `s01-10` | Lời giải viết thành công thức hiển thị; nêu "ở $y=Av$ chỉ một"; giới hạn | **Một phần.** Lời giải hiển thị có ô tô: tốt. "Ở $y=Av$ chỉ một" chuyển sang ghi chú diễn giả. Giới hạn chuyển sang `s01-11` thành "góp $N$ ô", sai loại. | Mất phép so sánh 1 với $N$. Đây là phép so sánh mở mạch 6. |
| `s01-11` | Bảng so sánh có cột "góp vào 1/$N$ tổng", vai trò trong hệ thống, dòng khẳng định | **Một phần.** Bảng và dòng khẳng định có. Cột "góp vào" bị gộp vào cột "Giới hạn". Vai trò: PageRank tốt; "chỉ mục đảo" và "nhân theo khối" chưa đạt. Có lỗi gõ. | Xem mục 4. |
| Ngân sách | Giữ 11 trang | **Đạt.** | |

Kết quả: 6 trong 11 mục "không rút ra được" của bản trước đã được lấp, cụ thể là dạng chung, câu hỏi trung tâm, vai trò của tủ, hình $I$/$H$, $c_i(w)$ và "nhiều máy" ở bài 2. Phần còn lại tập trung ở `s01-05`, `s01-07`, `s01-10`, `s01-11`.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 1 nhận bước 1–3 (bài toán, ví dụ, ứng dụng) cho ba bài toán. Bước 4–9 nằm ở mạch 2–7. Những chỗ lệch:

| # | Trang | Lệch | Mức |
|---|---|---|---|
| T1 | `s01-11` | **Bước 1 bị tách và điền sai.** Giới hạn tài nguyên của cả ba bài toán chuyển xuống bảng cuối mạch, cách trang bài toán 1–3 trang. Hai ô trong cột "Giới hạn" không phải giới hạn: "góp $N$ ô" là tính chất (bước 4); "$v$ vượt bộ nhớ" là giả thiết riêng của mạch 5 và trái với mạch 4, nơi mỗi tác vụ giữ cả $v$ (bộ nhớ $N$). Ô của đếm từ là hậu quả của cách làm thô. | Cao |
| T2 | `s01-11` | **Bước 3 gộp ở cuối**, không theo ngay ví dụ của từng bài toán. Chấp nhận được vì `s01-11` là trang tổng hợp. Nhưng hàng đếm từ ghi "chỉ mục đảo": đầu ra là danh sách tài liệu, không phải tổng, nên trái với dòng khẳng định ngay dưới bảng. Ghi chú gắn phép đếm theo khóa với Zeitgeist (đếm truy vấn phổ biến), không gắn với chỉ mục đảo. | Trung bình |
| T3 | `s01-02`, `s01-07` | **Thước đo đứng trước đối tượng được đo.** "Tác vụ" không được định nghĩa trên mặt trang nào. $m$, $r$, Map, Reduce xuất hiện như tên gọi trơn. Mô hình (bước 1) chưa nói một công việc gồm hai đợt tác vụ nối tiếp. | Trung bình |
| T4 | `s01-05`, `s01-06` | **Mô hình của bài toán (bước 1) thiếu hai giả thiết:** dữ liệu được đọc tại chỗ và song song; máy hỏng thường xuyên. Cả hai chỉ có ở ghi chú diễn giả. | Trung bình |
| T5 | `s01-09`, `s01-10` | Khẳng định "hàng 4 ở hai máy" và câu hỏi $b_{21}$ thuộc **bước 4 (tính chất)** nhưng nằm trên trang bước 2. Chấp nhận được, vì đó là câu mồi NT33 và `s04-01`, `s06-01` phát biểu lại đầy đủ. Ứng dụng (bước 3) đứng sau các tính chất này, ngược trình tự. Mức thấp. | Thấp |
| T6 | cuối mạch | **Bước 10:** không có bài tập cuối mạch. §1 của ghi chú chỉ có hai câu tự kiểm tra, và cả hai đã được dùng: câu 1 thành dòng "Trực quan." ở `s01-07`, câu 2 thành câu hỏi `s01-10`. Chấp nhận được. | Thấp |
| T7 | `s01-01` | Luận điểm "chuyển càng ít dữ liệu qua mạng càng tốt" bỏ vế "tính đúng" mà `s01-05` đã giữ. | Thấp |

**Ứng dụng nêu một lần cho mỗi bài toán:** đạt. Mỗi bài toán có một hàng ở `s01-11`. Kho web ở `s01-05`, `s01-07` là ví dụ dẫn nhập và dòng thay số, không phải ứng dụng của một bài toán. Ô "132 ngày một máy" ở `s01-11` lặp lại số của `s01-05`, nên bỏ (mục 4).

---

## 4. Những chỗ cần sửa, theo trang

Xếp theo mức ảnh hưởng tới việc sinh viên tự kể lại được. Không thêm trang nào. Số đếm là ước lượng theo quy tắc ở mục 2 của phần chung và cần đo lại bằng `chk-sb-dem.py`.

### 4.1 `s01-11`: sửa bảng (ưu tiên 1)

Có bốn lỗi:

1. **Lỗi gõ:** "$Npprox10^{12}$" phải là `$N\approx10^{12}$`. Dấu `\a` đã bị nuốt, nên trang sẽ hiện chuỗi sai.
2. Ô "$v$ vượt bộ nhớ" **mâu thuẫn với mạch 4.** Thuật toán theo hàng giữ cả $v$ trong bộ nhớ, và "bộ nhớ $N$" là kết quả của `s04-06`. Giới hạn đúng theo Định nghĩa 02.4 là "bộ nhớ mỗi tác vụ nhỏ hơn nhiều so với $A$". Trường hợp $v$ không vừa bộ nhớ để dành cho dòng dẫn `s05-00`.
3. Ô "góp $N$ ô" là tính chất, không phải giới hạn. Nó cần một cột riêng có "1, 1, $N$" để sinh viên thấy được phép so sánh.
4. Ô "chỉ mục đảo" trái với dòng khẳng định "mỗi đầu ra là một tổng". Ô "nhân theo khối" nói cách làm, không nói hệ thống dùng phép tính đó làm gì.

Bảng đề xuất (mỗi ô ≤ 6 chữ):

| Bài toán | Số hạng ở | Góp vào | Giới hạn | Hệ thống |
|---|---|---|---|---|
| đếm từ | văn bản chứa $w$ | 1 | vượt đĩa một máy | Zeitgeist: đếm truy vấn |
| ma trận–véc-tơ | bản ghi hàng $i$ | 1 | $A$ vượt bộ nhớ | PageRank: lặp $y=Av$, $N\approx10^{12}$ |
| hai ma trận | hàng $i$, cột $k$ | $N$ | $A$, $B$ vượt bộ nhớ | MLlib: khối tới ô cần |

- Dòng khẳng định giữ nguyên: "Mỗi đầu ra là một tổng có số hạng ở nhiều máy."
- Đổi "cột của hàng $i$" thành "bản ghi hàng $i$". Câu cũ đọc như "các cột thuộc hàng $i$".
- Số đếm ước ≈ 58–60, trần 60. Nếu vượt, rút dòng khẳng định thành "Mỗi đầu ra: một tổng, số hạng ở nhiều máy."
- Chi phí truyền thông và thời gian thực là giới hạn chung của cả ba bài toán. Đặt ở ghi chú diễn giả, vì `s01-07` đã có $C$.
- Sửa §0 mục 8 của phần chung cho khớp tên cột mới.

### 4.2 `s01-07`: đưa lý do vào hình, giữ số đếm 30

Mặt trang đang đúng trần, nên đưa ba lý do còn thiếu vào nhãn hình. Nhãn SVG ≤ 5 âm tiết không tính vào số đếm.

**Hình `chi-phi-i-h-slide.svg` sửa:**
- ba hộp đợt 1 ghi «đợt 1: Map», hai hộp đợt 2 ghi «đợt 2: Reduce»;
- mũi tên từ đĩa ngay dưới một hộp Map ghi «đĩa vào bộ nhớ»;
- ngoặc dưới nhóm mũi tên $I$ (`\tA`) ghi «mọi cách: 400 TB»;
- ngoặc dưới nhóm mũi tên $H$ (`\tB`) ghi «tùy thiết kế»;
- mũi tên đầu ra gạch, giữ «không tính», thêm nhãn phụ xám «đếm ở tác vụ sau».

Sau khi sửa, sinh viên kể được ba điều: vì sao có dấu $\ge$; vì sao cả bài xoay quanh $H$, tức vì sao mục tiêu "ít qua mạng" trùng với "$C$ nhỏ"; vì sao đầu ra không tính. Mặt trang không đổi.

### 4.3 `s01-02`: cho "tác vụ", $m$, $r$ một nghĩa

Đổi dòng ký hiệu thành: "**Ký hiệu:** $m$ tác vụ (task) Map, $r$ tác vụ Reduce; tác vụ là việc giao một máy." Thêm khoảng 7 chữ, số đếm ≈ 37/40. Bỏ chữ "(task)" ở `s01-07` và sửa §3: trang đầu của "tác vụ" là `s01-02`. Dòng này cùng với nhãn «đợt 1: Map», «đợt 2: Reduce» ở `s01-07` lấp lệch T3.

### 4.4 `s01-05`: cho thấy vì sao 1 000 máy nhanh

Bảng đổi thành ba hàng (≤ 6 chữ mỗi ô):

| Đọc 400 TB, 35 MB/s | một máy | 1 000 máy đọc song song tại chỗ |
|---|---|---|
| mỗi máy đọc | 400 TB | 400 GB |
| thời gian | 132 ngày | 3,2 giờ |

- Thêm khoảng 10 chữ, số đếm ≈ 39/40.
- Sinh viên thấy được: mỗi máy chỉ đọc một phần nghìn, tại chỗ, cùng lúc, nên thời gian chia cho 1 000. Có thêm tốc độ 35 MB/s, sinh viên tự kiểm được 132 ngày.
- "Mục tiêu 3 (một phần)" lại có một phép tính nhẹ để đỡ.
- Ghi chú diễn giả nói thêm "phép tính được đưa tới máy giữ dữ liệu".

### 4.5 `s01-06`: nói vì sao cần bản sao và vì sao chỉ đọc một bản, bằng hình

Mặt trang giữ nguyên ở ≈ 30. Thêm vào hình `tu-may-ban-sao-slide.svg`:
- dấu X đỏ trên máy 1, nhãn «máy hỏng»;
- tủ 1 viền nét đứt, nhãn «mất cả tủ»;
- các bản sao còn lại của A (máy 3, 4) và của B (máy 3) viền đậm, nhãn «vẫn đọc được»;
- hai bản sao của A không được đọc tô xám, nhãn «đọc thêm: đếm trùng», cạnh nhãn «đọc một bản» đã có.

Câu "khoảng 1 000 máy hỏng mỗi ngày trên cụm triệu máy" để ở ghi chú diễn giả. Hình vẽ máy hỏng như chuyện thường gặp, và nhãn «đếm trùng» chuẩn bị cho phản ví dụ ở mạch 2.

### 4.6 `s01-09`: nói đúng "cần $v$"

Hình đặt mỗi máy giữ một khối $2\times2$, nên máy của cột 1–2 chỉ cần $v_1$, $v_2$. Đề xuất:
- nhãn trên bốn mũi tên từ $v$ đổi từ «cần $v_j$» thành «cần $v_1, v_2$» và «cần $v_3, v_4$», tùy cột khối;
- khẳng định đổi thành "Hàng 4 nằm ở hai máy; máy nào cũng cần một phần $v$." Thêm 2 chữ, ≈ 27/30.

Lợi ích: mạch 4 (mỗi tác vụ đọc cả $v$, $I=n+mN$) thành cách làm dư mà mạch 5 (dải) sửa. Sinh viên thấy được mạch 5 đến từ đâu. Tùy chọn: nêu "ma trận thưa chỉ lưu số khác 0" ở ghi chú diễn giả, gắn với "10–15 số khác 0 mỗi hàng" của PageRank.

### 4.7 `s01-10`: đưa "nhiều máy" vào bài toán 3

Sau công thức lời giải, thêm một dòng: "$b_{21}$ phải gửi tới hai nơi tính hai ô." Thêm khoảng 8 chữ, ≈ 36/40. Tô ô 7 trong $B$ cùng màu với hai ô 19, 43 của tích. Dòng này cho bài 3 câu "không máy nào tự có" giống `s01-08`, `s01-09`, và mở thẳng tỷ lệ nhân bản ở mạch 6. Phép so sánh "ở $y=Av$ chỉ một" đã nằm ở cột "Góp vào" của `s01-11` (mục 4.1).

### 4.8 `s01-01` (nhỏ)

Có thể sửa luận điểm thành "Tính đúng tổng theo khóa trên nhiều máy, chuyển ít dữ liệu qua mạng nhất." Câu này khớp với hộp câu hỏi ở `s01-05`.

### 4.9 Ngân sách trang (NT-DSFA-16)

Mạch 1 vẫn 11 trang, phần giảng vẫn 72/72. Không trang nào được thêm, nên không cần gộp hay bỏ trang nào.

| Thay đổi | Cách bù |
|---|---|
| Lý do của $C$ ở `s01-07`; máy hỏng, đếm trùng ở `s01-06` | Vào nhãn hình, không tăng số đếm. |
| Định nghĩa "tác vụ" ở `s01-02` | Rút "(task)" ở `s01-07`; `s01-02` ≈ 37/40. |
| Bảng ba hàng ở `s01-05`; dòng $b_{21}$ ở `s01-10` | Trang chữ, trần 40; ước 39 và 36. |
| Bảng `s01-11` đổi cột | Thay tại chỗ; bỏ ô lặp "132 ngày", trần 60. |

---

## 5. Sau khi sửa, sinh viên kể lại được gì

- **Ý đồ:** mỗi máy đọc phần của mình tại chỗ và cùng lúc, nên 132 ngày còn 3,2 giờ (`s01-05`). Máy hỏng thường xuyên, nên mỗi khối có bản sao ở tủ khác, và phép tính chỉ đọc một bản (`s01-06`). Cách nào cũng phải đọc 400 TB, nên phần còn chọn được là $H$, lượng gửi qua mạng (`s01-07`).
- **Ba bài toán:** mỗi kết quả là một tổng có số hạng ở nhiều máy. Hình cho thấy chó 1 + 1; hàng 4 ở hai máy và mỗi máy cần một phần $v$; số 7 gửi tới hai nơi.
- **Khác biệt mở các mạch sau:** một bản ghi góp vào 1 tổng hay $N$ tổng (`s01-11`).

---

## 6. Chấm điểm

Tôi chấm bản hiện tại, chưa tính các đề xuất ở mục 4. Mục 1 còn các chỗ "không rút ra được từ trang chiếu" ở `s01-05`, `s01-06`, `s01-07`, `s01-10`, `s01-11`, nên "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9. Ý 3 còn hở ở $C=I+H$ (dấu $\ge$, vai trò của $H$, lý do đọc đĩa của mình vẫn tính), nên "Liên kết ví dụ–toán" dưới 9. So với lần trước, điểm tăng nhờ ba hình mới, nhãn $c_1$, $c_2$, câu hỏi trung tâm viết lại và bảng so sánh. Điểm bị kéo xuống bởi bảng `s01-11`: có ô mâu thuẫn với mạch 4, có ô xếp sai cột và có lỗi gõ.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

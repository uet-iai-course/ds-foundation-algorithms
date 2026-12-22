# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chỉ mục bitmap và chỉ mục đảo", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát lần 3: storyboard mạch 5 "Chỉ mục bitmap và chỉ mục đảo" (Bài 12)

Tôi đã đọc bản sửa, nhận xét lần trước, phần chung, và §1.4, cuối §4.3, §5.1–§5.3 của ghi chú. Trong báo cáo, `s05-xx` là cách viết gọn của mã trang `lec12-s05-xx`. Mọi chuỗi bit, số phép so và cận trên trang tôi đều kiểm lại theo bảng giảng viên và thấy đúng: OR ra `100101100010`, AND ra `000101000010`, bù ra `011111011101` với 9 bit 1, kết quả KHÔNG có 8 bit 1. Số phép so là 2 + 3 = 5, cận là 4 + 6 = 10, và $q=32$ cho khoảng $16{,}5\,T$.

## 1. Kể lại như sinh viên

*Phần này chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-07`.*

### 1.1. Ý đồ của mạch

"Ở mạch trước, TRỘN hai danh sách định danh tốn tới 10 000 phép so (5 000 + 5 000). Mạch này viết mỗi tập thành một hàng bit, để phép giao thành AND trên từ máy: trên `takes` chỉ cần 313 phép, dù bao nhiêu bản ghi khớp. Nhưng nếu từ khóa chỉ có trong $10^3$ của $10^6$ tài liệu thì hàng bit phí chỗ. Khi đó ta giữ danh sách tăng dần cho mỗi từ khóa (chỉ mục đảo), và mỗi truy vấn là một lời gọi TRỘN. Cuối mạch mở rộng sang truy vấn 'ít nhất $k$ trong $q$ từ khóa': trộn lần lượt và đếm số lần. Cách này đúng nhưng chi phí tăng theo $q$."

So với lần trước, em kể được gần trọn ý đồ. Còn ba chỗ vướng:

- **5 000 + 5 000 là của bảng nào.** `s05-01` không nhắc `takes` hay $n_r=10\,000$. Sang `s05-02`, dòng $313\ll10\,000$ để trần số 10 000. Em không biết số này là $n_r$ hay số phép so của TRỘN. Hai số trùng nhau là do mỗi điều kiện khớp đúng nửa bảng. **Không rút ra được từ trang chiếu (`s05-02`).**
- **Mạch trả lời câu hỏi trung tâm "đọc những khối nào" ra sao.** Hình có nhãn "Singh · khối 3", nhưng trang không cho biết đọc một bitmap tốn mấy khối. Ở mạch 6, `s06-01` sẽ ghi "bitmap: 2 khối", và em không biết con số này từ đâu ra. **Không rút ra được từ trang chiếu (`s05-02`).**
- **Mạch đi tiếp đến đâu.** `s05-06` kết bằng điểm yếu "mỗi định danh bị so $q-1$ lần" rồi chuyển sang bài tập về bitmap. Giới hạn của bitmap với thuộc tính nhiều giá trị (khóa của `takes` cần $10^4$ bitmap) là cầu sang mạch 6, nhưng cũng không có trên trang. **Không rút ra được từ trang chiếu (`s05-06`, `s05-07`).**

### 1.2. Từng phương pháp

**Chỉ mục bitmap với VÀ, HOẶC, KHÔNG**

- *Ý tưởng trong một câu:* viết mỗi tập định danh thành một hàng bit, rồi giao hai tập bằng AND từng bit. Câu này lấy từ tiêu đề `s05-01`.
- *Từng bước:*
  - Mỗi giá trị của thuộc tính có một hàng bit, cột $j$ là bản ghi $j$.
  - Hàng bit được cắt thành từng từ máy $w$ bit. Dòng hiển thị có ngoặc "1, 2, …" cho thấy cách cắt.
  - "Và" là AND từng từ, "hoặc" là OR từng từ.
  - "Không" là bù từng từ, rồi AND với $E$ để bỏ bản ghi đã xóa, vì bit 0 của bản ghi đã xóa bị bù thành 1. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao giải được vấn đề:* một phép trên từ máy xử lý $w$ vị trí cùng lúc, nên số phép là $\lceil n_r/w\rceil$ và không phụ thuộc số bản ghi khớp. Trên `takes` là 313 phép.
- *Khác TRỘN:* TRỘN đi qua từng định danh khớp, còn bitmap đi qua từng từ máy của cả bảng.
- *Chạy tay `s05-03`:* em kể lại trọn vẹn được: HOẶC, rồi VÀ ra Einstein, Gold, Brandt, rồi xóa bản ghi 4, bù, AND với $E$, được 8. Bỏ bước AND với $E$ thì ra 9. Nhãn "12 bit: 1 từ máy" và "1 phép" nối ví dụ với công thức.
- *Chỗ em chưa hiểu:*
  - Định nghĩa trên `s05-01` ghi "$B_a[j]=1$ khi bản ghi $j$ có $A=a$" mà thiếu vế "bản ghi $j$ tồn tại". Vì vậy ở `s05-03` lượt 3 em phải tự hiểu vì sao xóa bản ghi 4 thì bit 4 của Physics và "≥ 80 000" cũng về 0.
  - Vì sao bản ghi có giá trị rỗng không được trả. Trang chỉ ghi luật "giá trị rỗng: không trả", không nêu lý do (`s05-02`). Sang `s05-07`(b), $B_{\text{null}}$ lại được *gộp vào* $E$, nên em dễ lẫn hai vai trò của nó.
  - Từ bit 9 tới "khối 3": trên hình, lưới 12 cột không chia khối, nên em phải nhớ lại `s01-09`.

**Chỉ mục đảo**

- *Ý tưởng trong một câu:* lưu cho mỗi từ khóa một danh sách tăng dần các tài liệu chứa nó (tiêu đề `s05-04`). Đạt.
- *Từng bước:* em đọc ngược ba tài liệu thành ba danh sách data $[1,2]$, clean $[1,3]$, base $[2,3]$. Truy vấn AND, OR, AND NOT là ba lời gọi TRỘN với $\cap$, $\cup$, $\setminus$. Em kể được nhờ ba thẻ tài liệu và khối `<pre>`.
- *Vì sao cần:* danh sách tốn 64 bit cho mỗi định danh. Nó gọn hơn bitmap khi $64m<n_r$. Với $10^3$ của $10^6$ thì 64 000 bit nhỏ hơn $10^6$ bit, nhìn thấy trên hai thanh.
- *Khác bitmap:* chi phí theo số định danh khớp, không theo kích thước bảng.
- *Chỗ em chưa hiểu:*
  - Một truy vấn trên chỉ mục đảo tốn bao nhiêu phép so và bao nhiêu lần định vị. Dòng $\le\lvert L_1\rvert+\lvert L_2\rvert$ đã bị bỏ. **Không rút ra được từ trang chiếu (`s05-04`).**
  - $m$ là gì: em đoán là "số định danh khớp" từ cách thay số. Ở mỗi vế, bên nào thắng thì em phải tự suy.

**TRỘN-LẦN-LƯỢT**

- *Ý tưởng trong một câu:* cộng dồn số lần xuất hiện bằng cách trộn từng danh sách vào một danh sách đếm (tiêu đề `s05-05`).
- *Từng bước:*
  - chép danh sách đầu, mỗi định danh có một chấm;
  - trộn từng danh sách sau vào: định danh có ở cả hai thêm một chấm, định danh chỉ ở danh sách mới thì có một chấm, định danh chỉ ở $D$ giữ nguyên;
  - xuất các ô có từ $k$ chấm trở lên.
- *Hình:* cung ①② và ①②③ cho em đếm lại được 2 + 3 = 5 phép so. Nhãn "phần còn lại" giải thích vì sao ô 3 vào $D$ mà không cần so.
- *Vì sao đúng:* nhờ dòng "Bất biến:". Nhưng trang không nói vì sao mỗi lần trộn chỉ cộng đúng 1, tức là mỗi danh sách chứa $u$ nhiều nhất một lần.
- *Khác phương pháp trước:* gọi lại TRỘN $q-1$ lần và đếm số lần, không chỉ giao hay hợp.
- *Chỗ em chưa hiểu:*
  - $D$ chiếm bao nhiêu bộ nhớ, và trường hợp nào rẻ. **Không rút ra được từ trang chiếu (`s05-06`).**
  - $16{,}5\,T$ là nhiều hay ít. **Không rút ra được từ trang chiếu (`s05-06`).**

### 1.3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| $X=\underbrace{x_1\cdots x_w}_{1}\cdots$, $\lceil n_r/w\rceil$ (`s05-02`) | Cắt hàng $n_r$ bit thành các đoạn $w$ bit. Mỗi đoạn là một từ máy và tốn một phép. Làm tròn lên vì đoạn cuối có thể thiếu. | Nhãn ngoặc chỉ là số "1", "2", nên em dễ đọc thành số bit. Nên ghi "từ 1", "từ 2". |
| $\lceil10\,000/32\rceil=313\ll10\,000$ (`s05-02`) | `takes` cần 313 phép AND. | Vế phải 10 000 không có nhãn, nên em không biết đó là $n_r$ hay số phép so của TRỘN. **Không rút ra được (`s05-02`).** |
| $(n_A+1)\,n_r$ bit (`s05-02`) | Có $n_A$ bitmap giá trị, cộng $E$, mỗi bitmap $n_r$ bit. | Không có số nào cho thấy khi nào con số này lớn (khóa của `takes`: $10^8$ bit), nên kết luận "chỉ hợp thuộc tính ít giá trị" không xuất hiện. |
| $64m<n_r$, với hai vế 320 000 > $10^4$ và 64 000 < $10^6$ (`s05-04`) | Danh sách tốn 64 bit cho mỗi định danh khớp, bitmap tốn 1 bit cho mỗi bản ghi. | $m$ không được định nghĩa. Trang không ghi vế nào thắng. |
| $\sum_{i=2}^{q}iT/q=T(q+1)/2-T/q$ (`s05-06`) | (1): lần trộn thứ $i$ so tối đa độ dài của $D$, tức $(i-1)T/q$, cộng độ dài của $L[i]$ là $T/q$. Kể được nhờ chú giải. | Không có bước biến đổi ở giữa, nên em không biết $-T/q$ đến từ chỗ tổng bắt đầu ở $i=2$. **Không rút ra được (`s05-06`).** |
| $4+6=10\ge2+3=5$ (`s05-06`) | Cận của hai lần trộn, so với số phép so đếm được trên cung. | Kể được. |
| $\approx16{,}5\,T$ khi $q=32$ (`s05-06`) | Cận khi trộn 32 danh sách. | Không có cách đọc, ví dụ "trung bình mỗi định danh bị so khoảng 16 lần". |

## 2. Đối chiếu với nhận xét lần trước

| # | Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Đưa 10 000 lên dòng dẫn và trang ý tưởng | `s05-00`, `s05-01` | Đạt phần lớn | Dòng dẫn có 10 000 và 313; `s05-01` có $5\,000+5\,000$. Còn thiếu "`takes`, $n_r=10\,000$". |
| 2 | Đặt 313 cạnh 10 000 | `s05-02` | Đạt về hình thức | Có $313\ll10\,000$, nhưng vế phải không có nhãn nên vẫn lẫn với $n_r$. |
| 3 | Câu ý tưởng cho cả ba cải tiến | `s05-01`, `s05-04`, `s05-05` | Đạt (3/3) | |
| 4 | Lưới có tập cạnh hàng, nhãn "Singh · khối 3" | `s05-01` | Đạt | Lưới chưa chia khối nên chưa *thấy* được "khối 3". |
| 5 | Chú thích $E$: "bỏ bản ghi đã xóa" | `s05-02` | Đạt | |
| 6 | Phân biệt "= 80 000" với "≥ 80 000", nhãn "theo khoảng lương" | `s05-01` | Đạt | |
| 7 | Hình từ máy dạng công thức hiển thị | `s05-02` | Đạt | Nhãn ngoặc "1", "2" nên đổi thành "từ 1", "từ 2". |
| 8 | Chuyển $64m<n_r$ sang `s05-04` | `s05-04` | Đạt | $m$ chưa định nghĩa. |
| 9 | Định nghĩa $n_A$ và $+1$ | `s05-02` | Đạt | |
| 10 | Việc của sinh viên lộ đáp án | `s05-01`, `s05-04` | Một phần | Câu dự đoán đã chuyển về `s05-01`, nhưng chỉ nằm ở trường "Việc của sinh viên", không có trên mặt trang. Việc "dịch ba truy vấn" ở `s05-04` lại có sẵn đáp án trong `<pre>`. |
| 11 | Nhãn "12 bit: 1 từ máy", "1 phép" | `s05-03` | Đạt | Vẫn là trang tốt nhất của mạch. |
| 12 | Hình "đảo" có ba thẻ tài liệu | `s05-04` | Đạt phần lớn | Chỉ có một mũi tên "đọc ngược", chưa nối từ cụ thể tới ô định danh. |
| 13 | Dòng chi phí truy vấn chỉ mục đảo | `s05-04` | **Lùi** | Lần trước đạt, nay bị bỏ. Vòng rút gọn của chỉ mục đảo mất bước độ phức tạp thời gian (mục 3, lệch #3). |
| 14 | Quy tắc $64m<n_r$ với hai chiều | `s05-04` | Đạt | Nên ghi vế nào thắng. |
| 15 | Lý do của bài toán $k$ trong $q$ | `s05-05` | Đạt | |
| 16 | Dòng "Bất biến:" | `s05-05` | Đạt | Thiếu lý do giữ được bất biến. |
| 17 | Ba nhánh trong listing | `s05-05` | Đạt phần lớn | Đã có "chỉ ở D". Dấu ":" sau "theo định danh" cộng thụt lề vẫn trông như một khối lệnh. |
| 18 | Vai trò của $k$ | `s05-06` | Đạt | |
| 19 | Cung so sánh, chấm đếm | `s05-06` | Đạt, tốt | |
| 20 | Nguồn gốc $iT/q$ | `s05-06` | Đạt | Chú giải mới làm việc này. |
| 21 | Tách cận thành $4+6$ | `s05-06` | Đạt | |
| 22 | Mốc cho $16{,}5\,T$ | `s05-06` | Không làm (có chủ ý) | Lý do bác ("so với $T$" là kết quả K-TRONG-Q) hợp lệ. Có một cách đọc không phụ thuộc K-TRONG-Q (mục 4). |
| 23 | Trỏ tới Bài tập 12.15 | `s05-07` | Không làm (có chủ ý) | Lệch bước cải tiến vẫn còn (mục 3). |
| 24 | Câu dẫn `s05-07` | `s05-07` | Đạt | |
| 25 | Ứng dụng thực tế | cả mạch | Bác (M5-2) | Chấp nhận được vì `s01-10` đã có. Có cách gợi lại không tốn chữ (mục 4). |
| 26 | Trường hợp rẻ $k=q$ | `s05-06` | Chưa làm | |

**Tóm lại:** khoảng 20/26 đề xuất đạt hoặc đạt phần lớn, 1 lùi (#13), 5 chưa làm hoặc bị bác có lý do. Phần bitmap và phần TRỘN-LẦN-LƯỢT nay kể lại được bằng hình. Chỗ yếu còn lại nằm ở *đánh giá*: chi phí thời gian của chỉ mục đảo, bộ nhớ, trường hợp tốt nhất, chi phí tính bằng khối, và giới hạn của bitmap.

## 3. Những chỗ lệch trình tự NT-DSFA-14 (bản hiện tại)

| # | Trang | Bước | Lệch |
|---|---|---|---|
| 1 | `s05-02` → `s05-03` | Mã giả, chạy tay ngay sau, rồi mới đánh giá | Chi phí và kích thước bitmap nằm trên trang listing, trước chạy tay. Lệch nhẹ; nhãn "1 phép" ở `s05-03` đã bù một phần. |
| 2 | `s05-01` | Tính chất | Tính chất "bản ghi đánh số liên tiếp, từ số thứ tự tính được khối" và vế "bản ghi tồn tại" của Định nghĩa 12.34 không có trên mặt trang. Đây là lý do có $E$ và lý do bit $j$ dẫn thẳng tới khối. |
| 3 | `s05-04` | Độ phức tạp (vòng rút gọn) | Mới phát sinh: trang chỉ còn chi phí chỗ, không còn chi phí thời gian của một truy vấn (phép so, lần định vị). |
| 4 | `s05-02` | Đánh giá: tính đúng; tốt nhất, xấu nhất | Thiếu câu "phép trên từ máy đúng bằng phép logic trên từng bit". Trang cũng không nói tốt nhất bằng xấu nhất bằng $\lceil n_r/w\rceil$, mà đây chính là điểm khác TRỘN. |
| 5 | `s05-02` | Đánh giá: bộ nhớ, đọc khối | Không có "mỗi bitmap $\lceil n_r/(8\cdot4096)\rceil$ khối" (MĐ 12.36(b)), nên mạch không trả lời câu hỏi trung tâm bằng số khối, và `s06-01` dùng "2 khối" mà chưa có nguồn trên deck. |
| 6 | `s05-05` | Bất biến và cách giữ | Có bất biến, không có cách giữ ("mỗi danh sách chứa $u$ nhiều nhất một lần"). |
| 7 | `s05-06` | Đánh giá: tốt nhất, bộ nhớ | Chỉ có cận xấu nhất. Thiếu trường hợp $k=q$ (giao từ danh sách ngắn nhất, $D$ không dài thêm) và bộ nhớ ($D$ tới $T$ cặp, nằm trong bộ nhớ). Cả hai đều có trong ghi chú. |
| 8 | `s05-06` | Số liệu hiện dần theo lượt | Lượt 5 hiện cùng lúc bốn mục: công thức, thay số, chú giải, "Trực quan.". |
| 9 | `s05-06`, `s05-07` | Cải tiến (lặp lại từ ý tưởng) | Mạch dừng ở điểm yếu mà không trỏ tới cách khắc phục. Lệch có chủ ý (K-TRONG-Q ở recitation), nhưng vẫn là lệch. |
| 10 | `s05-07` (cuối mạch) | Nối sang mạch sau | Giới hạn "bitmap trên khóa của `takes` cần $10^4$ bitmap" (câu cuối §5, liên kết 5 → 6) không có trên trang nào. |
| 11 | `s05-01` | Việc của sinh viên | Câu dự đoán "bitmap hay danh sách gọn hơn" không có trên mặt trang, nên sinh viên đọc lại slide không gặp nó. |
| 12 | cả mạch | Ứng dụng | Không nhắc lại vai trò trong hệ thật. Đã bác có lý do (có ở `s01-10`); chỉ cần gợi lại bằng nhãn hình. |

## 4. Góp ý theo trang (góc nhìn sinh viên)

Trần chữ hiện tại: `s05-01` 28/30, `s05-02` 39/40, `s05-03` 28/30, `s05-04` 30/30, `s05-05` 39/40, `s05-06` 29/30. Vì vậy các đề xuất dưới đây chủ yếu dùng công thức hiển thị, chú thích trong `<pre>` và nhãn hình ≤ 5 âm tiết. Riêng công thức hiển thị: không nên nhồi quá một dòng `\text{}` vào mỗi công thức, vì tuy không tính chữ nhưng sinh viên vẫn phải đọc.

### `s05-00`

Giữ nguyên.

### `s05-01`: viết mỗi tập thành một hàng bit

- **Thay câu "Nhắc lại" bằng nhãn "Nhắc lại:" cộng một công thức hiển thị.** Cách này giảm khoảng 6 chữ và thêm bối cảnh `takes`:
  $$\texttt{takes},\ n_r=10\,000\colon\ \underbrace{5\,000}_{\text{điều kiện 1}}+\underbrace{5\,000}_{\text{điều kiện 2}}=10\,000\ \text{phép so của TRỘN}$$
- **Dùng chỗ vừa giảm cho vế "tồn tại" trong định nghĩa:** "$B_a[j]=1$ khi bản ghi $j$ tồn tại và có $A=a$" (+2 chữ). Có vế này, lượt 3 của `s05-03` (bit 4 về 0 ở mọi hàng) và chú thích $E$ ở `s05-02` có cơ sở.
- **Hình `bitmap-grid-slide.svg`:**
  - chia 12 cột thành 4 nhóm 3 cột bằng vạch dọc đậm, dưới mỗi nhóm ghi "khối 1" … "khối 4", như hình `s01-09`. Khi đó nhãn "Singh · khối 3" *thấy được* trên hình chứ không phải nhớ;
  - thêm nhãn góc "phân tích dữ liệu" (5 âm tiết) để gợi lại hàng ứng dụng của `s01-10`.
- **Câu dự đoán:** nếu còn 1–2 chữ thì đưa lên mặt trang dạng ngắn: "Đoán: khớp 5 000/10 000, bitmap hay danh sách gọn hơn?". Nếu không đủ chỗ, bỏ nó khỏi trường "Việc của sinh viên" và đừng ghi "kiểm ở `s05-04`".

### `s05-02`: phép toán trên bitmap

- **Gắn nhãn cho hai vế của $313\ll10\,000$, và đổi nhãn ngoặc thành "từ 1", "từ 2"** (công thức hiển thị, không tốn chữ):
  $$\underbrace{\lceil10\,000/32\rceil=313}_{\text{phép AND}}\ \ll\ \underbrace{10\,000}_{\text{phép so của TRỘN}}$$
- **Thêm một dòng hiển thị cho phần đánh giá còn thiếu** (lệch #4, #5, #10):
  $$\text{tốt nhất}=\text{xấu nhất}=\lceil n_r/w\rceil;\quad \text{mỗi bitmap }\lceil10\,000/(8\cdot4096)\rceil=1\text{ khối};\quad \text{khóa của }\texttt{takes}\colon\ n_A=10^4\Rightarrow10^8\text{ bit}$$
  Vế đầu nói gọn điểm khác TRỘN. Vế giữa cho biết "đọc 2 bitmap = 2 khối", là nguồn của `s06-01`. Vế cuối cho thấy vì sao bitmap chỉ hợp thuộc tính ít giá trị, và mở đường sang mạch 6.
- **Chú thích $B_{\text{null}}$:** sinh viên sẽ gặp lại $B_{\text{null}}$ ở `s05-07`(b) với vai trò ngược lại (gộp vào $E$). Nên để ghi chú diễn giả nêu rõ: bản ghi có khoa rỗng vẫn *tồn tại* (nên có trong $E$), nhưng không thỏa "không thuộc Comp. Sci." (nên bị loại khỏi KHÔNG). Có thể dùng số của câu tự kiểm tra 1 §5.3: thiếu bước này thì ra 9 thay vì 8.

### `s05-03` ▶: ba truy vấn bitmap

Giữ nguyên. Tùy chọn: nếu lưới ở `s05-01` chia khối thì lưới này cũng chia khối, và ở lượt 2 thêm nhãn "khối 2, 4" dưới ba ô tô (Einstein, Gold thuộc khối 2; Brandt thuộc khối 4). Khi đó ví dụ trả lời luôn "đọc những khối nào".

### `s05-04`: lưu cho mỗi từ khóa một danh sách đảo

- **Khôi phục chi phí thời gian trong `<pre>`** (không tính chữ), để vòng rút gọn đủ bước:
  ```
  ▷ mỗi truy vấn: ≤ |L₁|+|L₂| phép so, 2 lần định vị
  ```
- **Ghi rõ vế nào thắng và định nghĩa $m$ ngay trong dòng hiển thị:**
  $$m\ (\text{số định danh khớp})\colon\ \underbrace{64\cdot5\,000=320\,000>10^4}_{\texttt{takes}\text{: bitmap gọn}};\qquad \underbrace{64\cdot10^3=64\,000<10^6}_{\text{từ hiếm: danh sách gọn}}$$
- **Hình `inverted-index-slide.svg`:** chọn *một* từ để làm rõ phép "đảo". Ví dụ chữ "clean" trong thẻ 1 và thẻ 3 được viền đậm, có hai mũi tên mảnh từ hai chữ đó tới ô 1 và ô 3 của hộp $L(\text{clean})$. Giữ nhãn "đọc ngược". Thêm nhãn trên ba thẻ "máy tìm kiếm" (4 âm tiết) để gợi lại `s01-10`.
- **Việc của sinh viên:** đổi sang một truy vấn không có sẵn đáp án trên trang, chẳng hạn "data AND base" hay "clean OR base". Sinh viên tự gọi TRỘN rồi so với cách viết của ba dòng mẫu.

### `s05-05`: ít nhất $k$ trong $q$ từ khóa

- **Listing:** bỏ dấu ":" sau "theo định danh". Ba chú thích nên mở đầu bằng "▷ nhánh" hoặc đặt cuối dòng, để không trông như khối lệnh con. Trên dòng "bằng nhau" thêm lý do giữ bất biến (trong `<pre>`, không tính chữ):
  ```
  ▷ bằng nhau: số lần + 1   (L[i] chứa u nhiều nhất một lần)
  ```

### `s05-06` ▶: ba từ khóa, $k=2$

- **Tách lượt 5 thành hai lượt:**
  - lượt 5: công thức tổng cùng chú giải (1);
  - lượt 6: dòng thay số $4+6$, dòng $q=32$ và "Trực quan.".
- **Thêm bước biến đổi ở giữa** để sinh viên thấy $-T/q$ đến từ đâu:
  $$\sum_{i=2}^{q}\frac{iT}{q}=\frac Tq\Bigl(\underbrace{1+2+\cdots+q}_{q(q+1)/2}-\underbrace{1}_{i=1\text{: chỉ khởi tạo}}\Bigr)=\frac{T(q+1)}2-\frac Tq$$
- **Cách đọc $16{,}5\,T$** (rút từ chính công thức, không dùng kết quả K-TRONG-Q): "$q=32$: $\approx16{,}5\,T$, tức trung bình mỗi định danh bị so khoảng 16 lần". Ý này khớp với dòng "Trực quan." và câu "chi phí mỗi định danh tăng tuyến tính theo $q$" của ghi chú.
- **Thêm một dòng hiển thị ở lượt 6 cho bộ nhớ và trường hợp rẻ** (lấy từ ghi chú §5.3):
  $$\text{bộ nhớ: }\lvert D\rvert\le T\text{ cặp};\qquad k=q\colon\ \text{giao từ danh sách ngắn nhất, }D\text{ không dài thêm}$$

### `s05-07`: bài tập

- Đề giữ nguyên. Nhãn "mỗi cột một bit 1" ở hình `s05-01` chính là gợi ý cho câu (a). Ghi chú diễn giả nên chỉ lại hình đó.
- Lệch #9 và #10: nếu điều phối viên giữ quyết định không trỏ tới 12.15, thì ít nhất câu cuối ghi chú diễn giả của `s05-06` nên nêu giới hạn và hướng cải tiến. Còn dòng "$10^8$ bit" ở `s05-02` (đề xuất trên) sẽ nối sang mạch 6 thay cho một câu chuyển tiếp.

## 5. Thứ tự ưu tiên khi sửa

1. **`s05-02`: hoàn thiện phần đánh giá của bitmap bằng một dòng hiển thị** (tốt nhất bằng xấu nhất, 1 khối mỗi bitmap, $10^8$ bit cho khóa) và gắn nhãn hai vế của $313\ll10\,000$. Việc này đóng ba lỗ hổng "không rút ra được" của mục 1.1.
2. **`s05-04`: khôi phục chi phí truy vấn trong `<pre>`**, ghi rõ vế thắng của $64m<n_r$, nối một từ cụ thể trên hình, đổi việc của sinh viên.
3. **`s05-06`: bước biến đổi của tổng, cách đọc $16{,}5\,T$, bộ nhớ và $k=q$; tách lượt 5.**
4. **`s05-01`: dòng hiển thị có `takes`, vế "tồn tại" trong định nghĩa, lưới chia khối.**
5. **`s05-05`: lý do giữ bất biến, sửa cách trình bày ba nhánh.** Nhãn ứng dụng trên hình (`s05-01`, `s05-04`).

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chỉ mục bitmap và chỉ mục đảo", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Mình đã đọc xong storyboard mạch 5, phần chung và §4.3–§5.3 của ghi chú. Báo cáo đầy đủ ở dưới.

# Rà soát storyboard mạch 5: Chỉ mục bitmap và chỉ mục đảo (Bài 12)

## 1. Kể lại như sinh viên

*(Phần này chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-07`.)*

### 1.1. Ý đồ của mạch

"Mạch này đưa ra hai cách khác để kết hợp nhiều điều kiện. Thuộc tính có ít giá trị thì dùng hàng bit và phép AND. Từ khóa hiếm thì dùng danh sách đảo và phép trộn. Cuối mạch là bài toán tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa."

Có hai chỗ em không kể được:
- **Vì sao cần cách mới.** Em không biết TRỘN của mạch 4 yếu ở đâu. Không trang nào của mạch 5 nhắc rằng TRỘN tốn tới 10 000 phép so sánh trên `takes`. Vì vậy con số 313 ở `s05-02` không có gì để so: **không rút ra được từ trang chiếu (`s05-00`, `s05-01`)**.
- **Vì sao cần truy vấn "ít nhất $k$ trong $q$".** `s05-05` chỉ phát biểu bài toán, không nói ai cần nó: **không rút ra được từ trang chiếu (`s05-05`)**.

### 1.2. Từng phương pháp

**Chỉ mục bitmap, với các thủ tục VÀ, HOẶC, KHÔNG**
- *Ý tưởng trong một câu:* thay tập định danh bằng một hàng bit, mỗi bản ghi một bit, rồi giao bằng AND từng bit. Em đoán được câu này từ ví dụ Finance AND 80 000 và từ định nghĩa. Trang không có câu nêu ý tưởng.
- *Từng bước:*
  - Mỗi giá trị của thuộc tính có một hàng bit. Bit thứ $j$ bằng 1 khi bản ghi $j$ có giá trị đó.
  - Muốn "và" thì AND hai hàng. Máy làm theo từng từ máy, mỗi lần $w$ bit.
  - Muốn "hoặc" thì OR hai hàng.
  - Muốn "không" thì đảo mọi bit, rồi AND với hàng tồn tại $E$. Có giá trị rỗng thì AND thêm với phần bù của hàng rỗng.
- *Vì sao giải được vấn đề:* AND một từ xử lý cùng lúc $w$ bản ghi (`s05-02`, dòng "Trực quan."). Em hiểu nó nhanh hơn, nhưng không biết nhanh hơn cái gì (xem 1.1).
- *Ở `s05-03` em hiểu được nhờ hình chạy tay:*
  - Sau khi xóa bản ghi 4, phép bù biến bit 4 thành 1. Nếu không AND với $E$, bản ghi đã xóa sẽ bị trả về.
  - Ô viền đỏ ở lượt 4 cho thấy điều này. Tuy vậy, chỉ có màu đỏ, không có nhãn nói đó là "bản ghi đã xóa".
- *Chỗ em không hiểu được:*
  - `s05-01` định nghĩa "một bitmap cho mỗi giá trị". Nhưng `s05-03` dùng hàng "lương từ 80 000", tức một khoảng giá trị. Bitmap cho khoảng giá trị ở đâu ra: **không rút ra được (`s05-01`, `s05-03`)**.
  - "Từ máy", "từ $t$ của X" là gì, và một hàng bit được chia thành từ như thế nào: **không rút ra được (`s05-02`)**. Không có hình nào chia hàng bit thành từ.
  - Bit được đánh số từ trái sang và mỗi bit ứng với ai: em phải tự đếm vị trí. Trên `s05-01` em không biết bit 2 là Wu, vì trang không có bảng giảng viên.
- *Khác phương pháp trước:* TRỘN đi theo từng định danh, còn bitmap đi theo từng từ máy. Trang không đặt hai cách này cạnh nhau.

**Chỉ mục đảo**
- *Ý tưởng trong một câu:* mỗi từ khóa giữ danh sách tăng dần các tài liệu chứa nó. Truy vấn AND, OR, AND NOT trở thành TRỘN với giao, hợp, hiệu.
- *Vì sao cần:* với từ hiếm, bitmap dài $10^6$ bit, còn danh sách chỉ dài 64 000 bit. Phần này kể được.
- *Chỗ em không hiểu được:*
  - $[1,2]$, $[1,3]$, $[2,3]$ lấy từ đâu. Nội dung ba tài liệu ("data clean", "data base", "clean base") không có trên trang: **không rút ra được (`s05-04`)**.
  - Vì sao gọi là "đảo": **không rút ra được (`s05-04`)**.
  - Một truy vấn tốn bao nhiêu: **không rút ra được (`s05-04`)**.
- *Khác phương pháp trước:* bitmap tốn bit cho mọi tài liệu, còn danh sách đảo chỉ tốn chỗ cho tài liệu có từ. Em chưa nối được ý này với quy tắc "$64m<n_r$" ở `s05-02`, vì hai trang không nhắc nhau.

**TRỘN-LẦN-LƯỢT**
- *Ý tưởng trong một câu:* giữ một danh sách đếm, trộn từng danh sách vào đó, mỗi lần gặp lại một định danh thì cộng 1. Em suy ra câu này từ listing, trang không ghi.
- *Từng bước:*
  - Chép danh sách đầu vào $D$, mỗi định danh có số lần 1.
  - Với từng danh sách sau, trộn hợp với $D$. Định danh có ở cả hai thì số lần tăng 1. Định danh mới thì có số lần 1.
  - Cuối cùng xuất định danh có số lần $\ge k$.
- *Vì sao đúng:* số lần chính là số danh sách chứa định danh đó. Em đoán được, trang không nói (không có dòng "Bất biến:").
- *Chỗ em không hiểu được:* $k$ làm gì trong ví dụ. Ở `s05-06`, mọi định danh đều có số lần 2. Với $k=2$, kết quả là cả ba tài liệu, giống hệt $k=1$. Em không thấy bước *xuất* có lọc gì: **không rút ra được vai trò của $k$ (`s05-06`)**.
- *Khác phương pháp trước:* phương pháp này dùng lại TRỘN nhiều lần. Kết luận "định danh của danh sách đầu bị so $q-1$ lần" dẫn tới đâu thì trang không nói. Trang không có câu nào trỏ sang cách làm tốt hơn: **không rút ra được (`s05-06`)**.

### 1.3. Từng công thức

| Công thức | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| $\lceil n_r/w\rceil$ (`s05-02`) | Có $n_r$ bản ghi nên có $n_r$ bit. Mỗi phép toán ăn $w$ bit. Số phép toán bằng số từ, làm tròn lên vì từ cuối có thể chưa đầy. Trên `takes`: 313. | Không so với 10 000 phép so sánh của TRỘN, nên em không thấy 313 là "ít". |
| 1 250 byte, "vừa một khối" (`s05-02`) | 10 000 bit chia 8. | Kích thước cả chỉ mục, $(n_A+1)\,n_r$ bit, không có trên trang. |
| $64m<n_r$ (`s05-02`) | Danh sách có $m$ số, mỗi số 64 bit. Bitmap có $n_r$ bit. Bên nào nhỏ hơn thì gọn hơn. | Kể được. Nhưng `s05-04` không áp quy tắc này vào ví dụ ($64\cdot10^3<10^6$). |
| $10^6$ bit và $64\,000$ bit (`s05-04`) | Bitmap tốn một bit cho mỗi tài liệu. Danh sách tốn 64 bit cho mỗi tài liệu có từ. | Kể được. |
| $\sum_{i=2}^{q} iT/q=T(q+1)/2-T/q$ (`s05-06`) | (1) là số lần so tối đa của lần trộn thứ $i$. Cộng lại được tổng. | **Không rút ra được (`s05-06`):** vì sao lần thứ $i$ so $iT/q$ lần. Trang không ghi giả thiết "các danh sách cùng dài $T/q$", không ghi "$D$ dài tối đa $(i-1)T/q$", không nhắc cận $\lvert L_1\rvert+\lvert L_2\rvert$ của mạch 4. Em cũng không biết $-T/q$ đến từ việc tổng bắt đầu ở $i=2$. "$\approx16{,}5\,T$" không có mốc để so: lớn so với cái gì? |
| 5 phép so sánh, nhỏ hơn hoặc bằng 10 (`s05-06`) | Fragment ghi lần thứ nhất so 2 phép, lần thứ hai so 3 phép. Cận 10 lấy từ công thức. | Kể được nếu hình có cung so sánh. Hiện hình chỉ có hàng $D$. |

## 2. Những chỗ lệch trình tự NT-DSFA-14

Mạch 5 gồm ba cải tiến đi vòng rút gọn. Theo tiêu đề storyboard, vòng rút gọn gồm ý tưởng, mã giả, chạy tay và độ phức tạp.

| # | Trang | Bước của trình tự | Lệch |
|---|---|---|---|
| 1 | `s05-00`, `s05-01` | Bài toán, động lực của cải tiến | Giới hạn của TRỘN (10 000 phép so sánh, theo liên kết 4 → 5 của bảng mạch) không có trên mặt trang nào của mạch 5. Cải tiến bắt đầu mà sinh viên không thấy vấn đề. |
| 2 | `s05-01` | Tính chất của bài toán | Mục "Dữ kiện kế thừa" ghi tính chất "định danh liên tiếp" của `s04-01`, nhưng mặt trang không nhắc. Tính chất "phủ định cần tập mọi định danh còn tồn tại" là lý do có $E$, mà cũng không được nhắc khi định nghĩa $E$. |
| 3 | `s05-01`, `s05-04`, `s05-05` | Ý tưởng | Cả ba cải tiến đều thiếu câu ý tưởng, theo quy ước là câu mở bằng động từ. `s05-01` và `s05-04` nhảy từ ví dụ sang định nghĩa. `s05-05` nhảy từ đầu vào, đầu ra sang listing. |
| 4 | `s05-01`, `s05-04`, `s05-05` | Ứng dụng thực tế | Không trang nào nói bitmap dùng ở đâu (kho dữ liệu, quét bitmap của PostgreSQL ở Tình huống 12.2) hay chỉ mục đảo dùng ở đâu (máy tìm kiếm, DSC Chương 31). Vòng rút gọn không bắt buộc bước này, nhưng chỉ cần nửa dòng hoặc một lời gọi lại hàng tương ứng của `s01-10`. |
| 5 | `s05-02` → `s05-03` | Mã giả, chạy tay ngay sau, rồi đánh giá | Chi phí (313, 1 250 byte, $64m<n_r$) nằm cùng trang listing, trước trang chạy tay. Thứ tự thành mã giả → đánh giá → chạy tay. Lệch nhẹ, nhưng làm `s05-02` quá tải. |
| 6 | `s05-02` | Đánh giá bộ nhớ | Thiếu MĐ 12.36(a): chỉ mục chiếm $(n_A+1)\,n_r$ bit. Thiếu một câu về tính đúng: phép trên từ máy đúng phép logic trên từng vị trí. |
| 7 | `s05-04` | Mã giả, chạy tay, độ phức tạp của chỉ mục đảo | Trang chỉ có bảng kết quả, không có vết TRỘN. Độ phức tạp của truy vấn ($\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so, $2t_S+(b_1+b_2)t_T$) không có trên trang. Như vậy cải tiến 2 không đủ vòng rút gọn mà chính storyboard tự đặt ra. |
| 8 | `s05-05` | Bài toán, ví dụ | Bài toán "ít nhất $k$ trong $q$" không có ví dụ đặt trước listing. Ví dụ chạy tay dùng $k=2$ không lọc được định danh nào (xem 1.2). |
| 9 | `s05-05`, `s05-06` | Đánh giá: bất biến | Không có dòng "Bất biến:" cho TRỘN-LẦN-LƯỢT. Ghi chú có câu này: "sau lần trộn thứ $i$, số lần của $u$ bằng số danh sách trong $L(x_1)..L(x_i)$ chứa $u$". |
| 10 | `s05-06` | Đánh giá: tốt nhất, xấu nhất | Trang chỉ có cận xấu nhất, và cận này cần giả thiết "cùng độ dài" mà trang không ghi. Trường hợp $k=q$ (giao từ danh sách ngắn nhất, rẻ) của ghi chú bị bỏ. |
| 11 | `s05-06` | Cải tiến, lặp lại từ ý tưởng | "Kết luận:" nêu điểm yếu nhưng không trỏ tới K-TRONG-Q (Bài tập 12.15, `s07-08`). Mạch dừng giữa vòng cải tiến. |
| 12 | `s05-07` | Bài tập cuối mạch | Chỉ có bài về bitmap. Chỉ mục đảo và TRỘN-LẦN-LƯỢT không có bài nào trong mạch. Recitation 12.15 có thể bù, nhưng nên ghi một dòng trỏ tới. |

## 3. Góp ý theo từng trang (góc nhìn sinh viên)

### `s05-00`: trang tiêu đề mạch
- Dòng dẫn nên chứa con số làm động lực, ví dụ: "TRỘN tốn tới 10 000 phép so sánh trên `takes`; hàng bit làm cùng việc bằng 313 phép AND." Câu chủ đề §5 của ghi chú đã có số này.

### `s05-01`: chỉ mục bitmap
- **Thêm dòng nhắc lại và câu ý tưởng ở đầu trang:**
  - "Nhắc lại: hai điều kiện mỗi điều kiện khớp 5 000 bản ghi của `takes`; TRỘN so tới 10 000 lần."
  - "Đánh số bản ghi 1..$n_r$ và viết mỗi tập thành một hàng $n_r$ bit; giao hai tập thành AND từng bit."
- **Thay hai chuỗi bit dạng chữ bằng hình** (đề xuất `bitmap-and-slide.svg`):
  - Lưới 12 cột. Đầu cột ghi số 1–12, dưới số ghi tên ngắn (Srin., Wu, …, Kim).
  - Ba hàng: Finance (ô 2 và ô 9 tô), lương 80 000 (ô 9 và ô 12 tô), AND (chỉ ô 9 tô, viền đậm, nhãn "Singh: 1 khối").
  - Bên trái lưới, đặt $\{2,9\}\cap\{9,12\}=\{9\}$ với nhãn "cùng câu hỏi, dạng tập".
  - Sinh viên thấy ngay rằng bit $j$ là bản ghi $j$. Nếu giữ cùng bố cục, hình này cũng dựng sẵn khung cho `s05-03`.
- **Trang có hình thì trần là 30 chữ.** Để vừa, chuyển định nghĩa $E$ sang `s05-02`, đặt ngay trước KHÔNG, dưới dạng "Ký hiệu:" kèm lý do: "phủ định cần biết bản ghi nào còn tồn tại".
- **Thêm vế về khoảng giá trị vào định nghĩa,** vì `s05-03` dùng nó: "…; thuộc tính số có thể chia khoảng, mỗi khoảng một bitmap (ví dụ lương dưới 80 000 hay từ 80 000)". Lấy từ VD 12.22.

### `s05-02`: phép toán trên bitmap
- **Thêm hình nhỏ cho "từ máy":** một dải 10 000 ô cắt thành 313 đoạn, mỗi đoạn 32 bit. Hai dải X, Y chồng lên nhau, một mũi tên "1 phép AND" chỉ vào một đoạn. Có thể kèm dòng "Ở bảng giảng viên: 12 bit vừa một từ, nên chỉ cần một phép AND." Dòng này nối ví dụ nhỏ với công thức.
- **Đặt hai thanh cạnh nhau, cùng tỉ lệ:** TRỘN 10 000 phép so sánh và VÀ 313 phép toán. Đây là kết quả của cải tiến 1 mà hiện trang không cho thấy.
- **Áp quy tắc $64m<n_r$ lên `takes`:** $m=5\,000$, $64m=320\,000>10\,000$, nên bitmap gọn hơn. Như vậy quy tắc có số cụ thể, và `s05-04` sẽ gọi lại nó.
- **Thêm kích thước cả chỉ mục,** $(n_A+1)\,n_r$ bit (MĐ 12.36(a)).
- **Việc của sinh viên đang lộ đáp án,** vì 313 đã in sẵn trên trang. Đổi thành câu hỏi kiểu "w = 64 bit và $n_r=100\,000$ thì bao nhiêu phép?" (đáp số 1 563 có ở câu ôn cuối chương), lời giải để ở ghi chú diễn giả.

### `s05-03` ▶: ba truy vấn bitmap
- Đầu cột ghi tên giảng viên như hình `s05-01`, để lời giải "Einstein, Gold, Brandt" đọc được ngay trên hình.
- Lượt 3 hiện luôn đề câu (c): "Câu (c): không thuộc Comp. Sci., sau khi xóa bản ghi 4?" Hiện nay sinh viên thấy bản ghi 4 bị xóa mà không biết để làm gì.
- Lượt 4: ô bit 4 cần nhãn chữ "bản ghi đã xóa, bù thành 1", không chỉ viền đỏ (quy ước mục 2 yêu cầu "kèm nhãn chữ").
- Lượt 5: thêm cột đối chiếu "bỏ bước VÀ với $E$: 9 bản ghi, sai". Đây là bằng chứng gọn nhất cho dòng KHÔNG của listing.

### `s05-04`: chỉ mục đảo
- **Hình "đảo"** (đề xuất `inverted-build-slide.svg`):
  - Bên trái là ba thẻ tài liệu: 1 "data clean", 2 "data base", 3 "clean base".
  - Bên phải là ba hàng danh sách: data → [1, 2], clean → [1, 3], base → [2, 3].
  - Mũi tên nối từng từ trong thẻ sang ô định danh.
  - Nhãn: "tài liệu → từ" đảo thành "từ → tài liệu".
  - Có thể vẽ thêm một ô "từ điển: B+-Tree theo từ khóa" trỏ vào đầu mỗi hàng. Ô này nối với mạch 2 và nói vai trò của cấu trúc trong hệ thật.
- **Câu đầu trang gọi lại quy tắc của `s05-02`:** "$m=10^3$: $64m=64\,000<10^6=n_r$, danh sách gọn hơn."
- **Thêm dòng chi phí:** "Mỗi truy vấn hai từ: $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh; $2t_S+(b_1+b_2)\,t_T$ (`s04-05`)."
- **Giữ bảng ba truy vấn,** nhưng tô ô giao, hợp, hiệu tương ứng trên hình, để mỗi dòng bảng chỉ được vào hình.

### `s05-05`: ít nhất $k$ trong $q$
- **Thêm một câu vì sao có bài toán này,** ví dụ: truy vấn nhiều từ khóa, đòi đủ cả $q$ từ thì quá ít tài liệu, chỉ cần một từ thì quá nhiều. Nếu ghi chú chưa có câu này, cần bổ sung vào ghi chú trước (P1).
- **Thêm câu ý tưởng:** "Giữ danh sách đếm $D$: mỗi định danh kèm số danh sách đã chứa nó; trộn từng danh sách vào $D$."
- **Thêm "Bất biến:"** sau lần trộn thứ $i$, số lần của $u$ bằng số danh sách trong $L[1..i]$ chứa $u$.
- **Sửa dòng `D ← TRỘN(D, L[i], ∪)` trong listing.** TRỘN của `s04-02` không mang số lần, nên hiện dòng này đang gọi một biến thể không có tên. Chọn một trong hai cách:
  - ghi rõ "TRỘN với ∪, trường hợp *bằng nhau* cộng số lần";
  - hoặc đặt tên hàm con riêng.

  Như vậy listing đúng quy tắc "hàm con có tên, gọi lại".

### `s05-06` ▶: ba từ khóa, $k=2$
- **Ví dụ không cho thấy vai trò của $k$.** Có hai cách sửa:
  - ít nhất, ở lượt 4 thêm một dòng "$k=3$: không định danh nào đạt 3; $k=1$: cả ba";
  - tốt hơn, bổ sung vào ghi chú một tài liệu thứ tư chỉ chứa "data". Khi đó định danh 4 có số lần 1 và bị $k=2$ loại.
- **Hình mỗi lớp nên có hai hàng:**
  - hàng $D$ hiện tại, mỗi ô ghi định danh kèm số lần ở góc;
  - bên dưới là $L[i]$, các cung so sánh đánh số ①②③ nối hai hàng;
  - ô vừa được cộng số lần viền đậm, nhãn "+1".

  Khi đó "2 phép so", "3 phép so" đếm được trên hình.
- **Lượt 5, phần công thức:**
  - thêm "Giả thiết: các danh sách cùng dài $T/q$";
  - đổi chú giải (1) thành "$D$ dài tối đa $(i-1)T/q$, cộng $T/q$ của $L[i]$";
  - thêm một biểu đồ bậc thang nhỏ: số phép so của lần trộn $i=2..q$ tăng tuyến tính, diện tích bậc thang là tổng.
- **Mốc so sánh cho "$\approx16{,}5\,T$":** "mỗi định danh chỉ xét một lần thì cần khoảng $T$".
- **Kết luận nên trỏ tiếp:** "…; cấu trúc heap xét mỗi định danh một lần: Bài tập 12.15 (`s07-08`)".

### `s05-07`: bài tập
- Có thể thêm một dòng trỏ tới Bài tập 12.15 ở recitation cho phần chỉ mục đảo.
- Câu dẫn "…như sau khi xóa" khó đọc. Nên viết: "ví dụ vị trí của bản ghi đã xóa".

## 4. Thứ tự ưu tiên khi sửa

1. Đưa động lực 10 000 phép so sánh và 313 phép AND lên mặt trang (`s05-00` hoặc `s05-01`, cùng hai thanh ở `s05-02`).
2. Thêm câu ý tưởng cho cả ba cải tiến (`s05-01`, `s05-04`, `s05-05`).
3. Thêm hình lưới có tên cho `s05-01`, hình "đảo" cho `s05-04`, hình chia từ máy cho `s05-02`.
4. Cho `s05-06` thấy vai trò của $k$, ghi giả thiết và nguồn gốc của $iT/q$, trỏ sang K-TRONG-Q.
5. Bổ sung chi phí truy vấn của chỉ mục đảo (`s05-04`) và bất biến của TRỘN-LẦN-LƯỢT (`s05-05`).

## 5. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

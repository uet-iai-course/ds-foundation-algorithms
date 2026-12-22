# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chỉ mục bitmap và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Mình đã đọc xong bản sửa, nhận xét lần trước, phần chung và §4.3 (cuối), §5.1–§5.3, §1.4 của ghi chú. Báo cáo đầy đủ ở dưới.

# Rà soát lần 2: storyboard mạch 5 — Chỉ mục bitmap và chỉ mục đảo (Bài 12)

Trong báo cáo, `s05-xx` là cách viết gọn của mã trang `lec12-s05-xx`.

## 1. Kể lại như sinh viên

*Phần này chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-07`.*

### 1.1. Ý đồ của mạch

"Ở mạch trước, TRỘN hai danh sách định danh tốn tới 10 000 phép so. Mạch này thay mỗi danh sách bằng một hàng bit, để phép giao thành phép AND trên từ máy: 313 phép thay cho 10 000. Khi từ khóa hiếm thì hàng bit phí chỗ, nên quay về danh sách (chỉ mục đảo) và trộn bằng TRỘN. Cuối mạch mở rộng sang truy vấn 'ít nhất $k$ trong $q$ từ khóa' bằng cách trộn lần lượt và đếm số lần."

Em kể được phần lớn ý đồ. Còn ba chỗ vướng:

- **10 000 là số gì.** `s05-01` chỉ ghi "TRỘN tới 10 000 phép so", không nói đó là hai điều kiện, mỗi điều kiện khớp 5 000 bản ghi của `takes`. Sang `s05-02` lại gặp $\lceil10\,000/32\rceil=313$, ở đây 10 000 là số bản ghi $n_r$. Hai số trùng nhau nhưng nghĩa khác nhau. Em dễ hiểu nhầm rằng bitmap chỉ "chia số phép so của TRỘN cho 32", và bỏ lỡ điểm mấu chốt: chi phí bitmap **không phụ thuộc số bản ghi khớp**. **Không rút ra được từ trang chiếu (`s05-01`, `s05-02`).**
- **Hệ thống thật nào dùng hai cấu trúc này** (kho dữ liệu, máy tìm kiếm). **Không rút ra được từ trang chiếu (`s05-00` … `s05-06`).**
- **Mạch đi tiếp đến đâu.** `s05-06` kết bằng điểm yếu: mỗi định danh bị so $q-1$ lần. Sau đó không có cách làm tốt hơn hay chỗ để tìm nó. **Không rút ra được từ trang chiếu (`s05-06`, `s05-07`).**

### 1.2. Từng phương pháp

**Chỉ mục bitmap, với các thủ tục VÀ, HOẶC, KHÔNG**

- *Ý tưởng trong một câu:* viết mỗi tập định danh thành một hàng bit, rồi giao hai tập bằng AND từng bit. Câu này lấy từ tiêu đề `s05-01` cùng hình.
- *Từng bước:*
  - Mỗi giá trị của thuộc tính có một hàng 12 bit. Cột $j$ là bản ghi $j$, tên giảng viên ở đầu cột.
  - Muốn "và" thì AND từng từ máy của hai hàng. Muốn "hoặc" thì OR.
  - Muốn "không" thì đảo mọi bit. Bản ghi đã xóa lúc này thành 1, nên phải AND thêm với $E$. Nếu có bitmap giá trị rỗng thì AND thêm với phần bù của nó.
- *Vì sao giải được vấn đề:* mỗi phép toán xử lý $w$ vị trí cùng lúc, nên `takes` chỉ cần 313 phép (`s05-02`, dòng "Trực quan.").
- *Khác TRỘN:* TRỘN đi qua từng định danh. Bitmap đi qua từng từ máy.
- *Chạy tay `s05-03`:* em kể lại trọn vẹn được. HOẶC cho 1, 4, 6, 7, 11. AND với lương từ 80 000 cho Einstein, Gold, Brandt. Khi xóa bản ghi 4, phép bù biến bit 4 thành 1 (có nhãn chữ), nên phải AND với $E$: được 8 bản ghi, bỏ bước này thì ra 9. Đây là trang tốt nhất của mạch.
- *Chỗ em không hiểu được:*
  - "Từ $t$ của X" trông thế nào, hàng bit cắt thành từ ra sao. **Không rút ra được (`s05-02`).**
  - Vì sao phải bỏ bản ghi có giá trị rỗng (dòng $B_{null}$). **Không rút ra được (`s05-02`).** Đến bài tập `s05-07`(b) em mới gặp lại $B_{null}$.
  - Hình `s05-01` có cả hàng "lương 80 000" (đúng giá trị, bên trái) và hàng "≥ 80 000" (khoảng giá trị, bên phải). Em phải tự đoán hàng trái là điều kiện của ví dụ, hàng phải là chỉ mục theo khoảng.
  - Có Singh rồi thì làm gì tiếp (đọc khối nào). Trang không nói.

**Chỉ mục đảo**

- *Ý tưởng trong một câu:* mỗi từ khóa giữ danh sách tăng dần các tài liệu chứa nó, rồi truy vấn AND, OR, AND NOT thành giao, hợp, hiệu của danh sách. Em ghép câu này từ định nghĩa và dòng hiển thị, vì trang không có câu nêu ý tưởng.
- *Vì sao cần:* với một từ có trong $10^3$ của $10^6$ tài liệu, thanh bitmap dài $10^6$ bit, thanh danh sách chỉ 64 000 bit. Phần này kể được nhờ hai thanh.
- *Chi phí:* $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so, như TRỘN. Kể được.
- *Chỗ em không hiểu được:*
  - $[1,2]$, $[1,3]$, $[2,3]$ lấy từ đâu, vì trang không có nội dung ba tài liệu. **Không rút ra được (`s05-04`).**
  - Vì sao gọi là "đảo". **Không rút ra được (`s05-04`).**
  - Dòng hiển thị viết bằng $\cap$, $\cup$, $\setminus$, không gọi TRỘN theo tên. Em phải tự nối với listing của mạch 4.

**TRỘN-LẦN-LƯỢT**

- *Ý tưởng trong một câu:* cộng dồn số lần xuất hiện bằng cách trộn từng danh sách vào một danh sách đếm. Câu này có ở tiêu đề `s05-05`.
- *Từng bước:*
  - Chép danh sách đầu vào $D$, mỗi định danh có số lần 1.
  - Trộn từng danh sách sau vào $D$. Định danh có ở cả hai thì tăng số lần thêm 1. Định danh mới thì có số lần 1.
  - Cuối cùng xuất các định danh có số lần $\ge k$.
- *Vì sao đúng:* dòng "Bất biến:" nói số lần đúng bằng số danh sách chứa định danh đó. Kể được.
- *Vai trò của $k$:* $k=2$ ra cả ba tài liệu, $k=3$ không ra tài liệu nào, $k=1$ ra cả ba. Kể được.
- *Khác phương pháp trước:* gọi lại TRỘN $q-1$ lần, và đếm số lần thay vì chỉ giao hay hợp.
- *Chỗ em không hiểu được:*
  - Định danh chỉ có trong $D$ thì xử lý thế nào. Listing chỉ nêu hai trường hợp (`s05-05`).
  - $T$ là gì. `s05-05` không định nghĩa. Ở `s05-06` em đoán từ nhãn "T = 6" và ba danh sách dài 2 rằng $T$ là tổng độ dài.
  - "2 phép so", "3 phép so" đếm thế nào. Hình chỉ có hàng $D$, không có cặp nào được so với nhau. **Không rút ra được (`s05-06`).**

### 1.3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| $\lceil n_r/w\rceil$ (`s05-02`) | Có $n_r$ bit, mỗi phép toán ăn $w$ bit, làm tròn lên vì từ cuối có thể chưa đầy. `takes`: 313. | 313 không đứng cạnh 10 000. Không có câu "không phụ thuộc số bản ghi khớp". Không có hình từ máy. |
| $(n_A+1)\,n_r$ (`s05-02`) | Mỗi bitmap có $n_r$ bit… | **Không rút ra được (`s05-02`):** $n_A$ là gì, $+1$ là $E$. |
| $64m<n_r$; $64\cdot5\,000=320\,000>10\,000$ (`s05-02`) | Danh sách có $m$ số, mỗi số 64 bit, đem so với $n_r$ bit của bitmap. | $m$ không được định nghĩa trên trang (chỉ có ở trường "Việc của sinh viên"). Kết luận "vậy bitmap gọn hơn" không ghi. Quy tắc không được gọi lại ở `s05-04`, nơi có ví dụ ngược chiều. |
| $10^6$ bit và 64 000 bit (`s05-04`) | Bitmap tốn một bit cho mỗi tài liệu. Danh sách tốn 64 bit cho mỗi tài liệu có từ. | Kể được. |
| $\le\lvert L_1\rvert+\lvert L_2\rvert$ (`s05-04`) | Gọi lại cận của TRỘN. | Kể được. |
| $\sum_{i=2}^{q}iT/q=T(q+1)/2-T/q$ (`s05-06`) | (1) là số phép so tối đa của lần trộn thứ $i$, khi các danh sách cùng dài $T/q$. Cộng lại được tổng. | **Không rút ra được (`s05-06`):** vì sao lần thứ $i$ là $iT/q$ (vì $D$ dài $(i-1)T/q$ cộng $T/q$ của $L[i]$). Số $-T/q$ đến từ chỗ tổng bắt đầu ở $i=2$. Cận 10 tách thành $4+6$ ra sao. |
| $5\le10$ (`s05-06`) | Thực tế 2 + 3 phép, cận 10. | Hình không có cung so sánh nên em không đếm lại được 2 và 3. |
| $\approx16{,}5\,T$ khi $q=32$ (`s05-06`) | Cận khi trộn 32 danh sách. | Không có mốc để so ("so với khoảng $T$ nếu mỗi định danh chỉ xét một lần"). |

## 2. Đối chiếu với nhận xét lần trước

Mã M5-k trong cột "Quyết định" của storyboard khớp với các mục dưới đây.

| # | Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Đưa động lực 10 000 phép so lên mặt trang | `s05-00`, `s05-01` | Một phần | `s05-01` đã có "Nhắc lại:". Dòng dẫn `s05-00` vẫn chưa có số. Thiếu bối cảnh "5 000 + 5 000", nên 10 000 dễ lẫn với $n_r=10\,000$. |
| 2 | Hai thanh 10 000 và 313 cùng tỉ lệ | `s05-02` | Chưa làm | Kết quả của cải tiến 1 vẫn không hiện thành một cặp số đặt cạnh nhau. |
| 3 | Câu ý tưởng cho cả ba cải tiến | `s05-01`, `s05-04`, `s05-05` | 2/3 | Tiêu đề `s05-01` và `s05-05` là câu ý tưởng, đạt. `s05-04` vẫn có tiêu đề danh từ "Chỉ mục đảo". |
| 4 | Hình lưới 12 cột có tên | `s05-01` | Đạt, tốt | Có thêm phần khoảng lương và nhãn "mỗi cột một bit 1". Còn thiếu tập $\{2,9\}\cap\{9,12\}$ đặt cạnh hàng bit, và nhãn khối cho Singh. |
| 5 | Đưa $E$ sang `s05-02`, ngay trước KHÔNG, kèm lý do | `s05-02` | Đạt | Chú thích "bản ghi đã xóa: bù thành 1" nói vấn đề, chưa nói việc VÀ làm ("bỏ bản ghi đã xóa"). |
| 6 | Thêm vế khoảng giá trị | `s05-01` | Đạt qua hình | Đủ dùng. Nên phân biệt nhãn "= 80 000" với "≥ 80 000". |
| 7 | Hình chia từ máy | `s05-02` | Bỏ (trang listing) | Lý do hợp lệ về chỗ, nhưng lỗ hổng vẫn còn. Có cách không tốn chữ (mục 4). |
| 8 | Áp $64m<n_r$ vào `takes` | `s05-02` | Đạt về số | $m$ chưa định nghĩa, kết luận chưa ghi. |
| 9 | $(n_A+1)\,n_r$ | `s05-02` | Đạt về số | $n_A$ và $+1$ chưa giải thích. |
| 10 | Việc của sinh viên lộ đáp án | `s05-02` | Một phần | Đã đổi câu hỏi. Nhưng trang listing không có fragment, nên dòng thay số $64\cdot5\,000$ hiện sẵn: vẫn lộ đáp án. |
| 11 | `s05-03`: tên ở đầu cột, đề (c) ở lượt 3, nhãn chữ thay viền đỏ, dòng "bỏ VÀ với $E$: 9" | `s05-03` | Đạt cả bốn | Phần sửa tốt nhất của vòng này. |
| 12 | Hình "đảo" có ba thẻ tài liệu | `s05-04` | Một phần | Hình mới có danh sách và hai thanh, nhưng không có tài liệu, nên hai câu hỏi "lấy từ đâu", "vì sao đảo" vẫn còn nguyên. |
| 13 | Dòng chi phí truy vấn | `s05-04` | Đạt | Bỏ $2t_S+(b_1+b_2)t_T$: chấp nhận được với vòng rút gọn. |
| 14 | Gọi lại $64m<n_r$ ở `s05-04` | `s05-04` | Một phần | Hai thanh có số, nhưng không nhắc quy tắc. |
| 15 | Câu lý do của bài toán ít nhất $k$ trong $q$ | `s05-05` | Đạt | |
| 16 | Dòng "Bất biến:" | `s05-05` | Đạt | |
| 17 | Sửa dòng `TRỘN(D, L[i], ∪)` | `s05-05` | Một phần | Có chú thích và hai dòng trường hợp, nhưng còn ba điểm: thiếu trường hợp "chỉ ở $D$"; hai dòng thụt lề như khối lệnh con của phép gán; biến thể vẫn không có dấu hiệu là cùng ba nhánh của TRỘN. |
| 18 | Vai trò của $k$ | `s05-06` | Đạt (cách tối thiểu) | |
| 19 | Cung so sánh trên hình | `s05-06` | Chưa làm | |
| 20 | Giả thiết cùng dài $T/q$; nguồn gốc $iT/q$ | `s05-06` | Giả thiết đạt; nguồn gốc chưa | |
| 21 | Biểu đồ bậc thang | `s05-06` | Bỏ | Lý do (ví dụ quá nhỏ) hợp lý. Có cách thay thế bằng số (mục 4). |
| 22 | Mốc cho $\approx16{,}5\,T$ | `s05-06` | Chưa làm | |
| 23 | Trỏ sang K-TRONG-Q, Bài tập 12.15 | `s05-06`, `s05-07` | Bỏ có chủ ý | Quyết định giữ K-TRONG-Q ở phần bài tập trên lớp không cấm một câu trỏ tới. Vẫn nên thêm. |
| 24 | Câu dẫn `s05-07` | `s05-07` | Đạt | |
| 25 | Ứng dụng thực tế (lệch #4 lần trước) | cả mạch | Chưa làm | |
| 26 | Trường hợp $k=q$ là trường hợp rẻ (lệch #10) | `s05-06` | Chưa làm | |

**Tóm lại:** khoảng 14/26 đề xuất đạt, 8 đạt một phần, 4 chưa làm hoặc bị bỏ mà lỗ hổng vẫn còn. Phần bitmap (`s05-01`, `s05-03`) tiến bộ rõ nhất. Phần chỉ mục đảo (`s05-04`) và phần đếm phép so (`s05-06`) vẫn là chỗ yếu.

## 3. Những chỗ lệch trình tự NT-DSFA-14 (bản hiện tại)

| # | Trang | Bước | Lệch |
|---|---|---|---|
| 1 | `s05-00`, `s05-01` | Bài toán / giới hạn của cách cũ | Có "Nhắc lại", nhưng thiếu bối cảnh (5 000 + 5 000 trên `takes`). Không đặt kết quả mới (313) cạnh mốc cũ (10 000). |
| 2 | `s05-01`, `s05-04`, `s05-05` | Ứng dụng thực tế | Không trang nào nói hệ nào dùng. Ghi chú §1.4 có sẵn hai câu: bitmap để đếm trong phân tích dữ liệu (DSC §24.3); máy tìm kiếm trả tài liệu chứa ít nhất $k$ trong $q$ từ rồi xếp hạng (§31.5). Chỉ cần nửa dòng hoặc gọi lại `s01-10`. |
| 3 | `s05-01` | Tính chất | Tính chất "bản ghi đánh số liên tiếp, từ số thứ tự tính được khối" (Định nghĩa 12.34) là lý do bit $j$ dẫn thẳng tới khối cần đọc. Mặt trang không nhắc tính chất này, và kết quả "Singh" không dẫn tới "khối 3". |
| 4 | `s05-04` | Ý tưởng | Thiếu câu ý tưởng: tiêu đề là danh từ, trang mở bằng định nghĩa. |
| 5 | `s05-04` | Mã giả (gọi lại hàm có tên) | Ba truy vấn viết bằng ký hiệu tập, không viết TRỘN(…, $\cap$). Quy tắc "hàm con có tên, gọi lại" chưa hiện trên trang. |
| 6 | `s05-02` → `s05-03` | Mã giả, chạy tay ngay sau, rồi đánh giá | Chi phí, kích thước và $64m<n_r$ vẫn nằm trên trang listing, trước chạy tay. Lệch nhẹ, nhưng làm `s05-02` chạm trần 40 chữ và chặn mọi bổ sung. |
| 7 | `s05-05` | Bài toán, ví dụ, ý tưởng | Không có ví dụ nhỏ trước listing. Chấp nhận được, vì ba danh sách của `s05-04` vừa xuất hiện, nhưng nên có một câu nối "dùng lại data, clean, base". |
| 8 | `s05-06` | Đánh giá: tốt nhất, xấu nhất, bộ nhớ | Chỉ có cận xấu nhất. Thiếu trường hợp rẻ $k=q$ (giao bắt đầu từ danh sách ngắn nhất) và bộ nhớ ($D$ tới $T$ cặp, nằm trong bộ nhớ). |
| 9 | `s05-02` | Đánh giá: tính đúng | Thiếu câu "phép trên từ máy đúng bằng phép logic trên từng vị trí" (ghi chú, ngay sau VD 12.23). Lệch nhẹ. |
| 10 | `s05-06`, `s05-07` | Cải tiến (lặp lại từ ý tưởng) | Mạch dừng ở điểm yếu mà không trỏ tới cách khắc phục (cấu trúc heap, Bài tập 12.15). |
| 11 | `s05-07` | Bài tập cuối mạch | Có. Chỉ về bitmap; chấp nhận được nếu có câu trỏ tới 12.15. |

## 4. Góp ý theo trang (góc nhìn sinh viên)

Mọi đề xuất dưới đây tính đến trần chữ: `s05-01` 29/30, `s05-02` 40/40, `s05-03` 30/30, `s05-04` 27/30, `s05-05` 40/40, `s05-06` 30/30. Vì vậy chúng ưu tiên ba chỗ mà `deck_lint` không đếm: **công thức hiển thị**, **dòng trong `<pre>`**, và **nhãn hình ≤ 5 âm tiết**.

### `s05-00`: trang tiêu đề mạch

- Đổi dòng dẫn sang dạng có số, độ dài như cũ: "TRỘN tốn tới 10 000 phép so; hàng bit làm cùng việc bằng 313 phép AND. Từ khóa hiếm thì quay lại danh sách."
- Nếu còn chỗ, thêm nửa dòng ứng dụng: "kho dữ liệu dùng bitmap; máy tìm kiếm dùng chỉ mục đảo."

### `s05-01`: viết mỗi tập thành một hàng bit

- **Thay dòng "Nhắc lại" bằng nhãn "Nhắc lại:" cộng một công thức hiển thị** (không tốn chữ):
  $$\texttt{takes}\colon\ \underbrace{5\,000}_{\text{Finance}}+\underbrace{5\,000}_{\text{lương}}=10\,000\ \text{phép so của TRỘN}$$
  Có công thức này thì 10 000 là "số phép so", không lẫn với $n_r$.
- **Sửa hình `bitmap-grid-slide.svg`** (thêm nhãn ngắn, không tốn chữ):
  - bên trái mỗi hàng của phần trái ghi tập tương ứng: "{2, 9}", "{9, 12}", "{9}". Sinh viên thấy ngay rằng mỗi hàng bit chỉ là cách viết khác của một tập trong VD 12.5;
  - đổi nhãn hàng thành "= 80 000" để phân biệt với "≥ 80 000" ở phần phải;
  - phần phải có tiêu đề "theo khoảng lương";
  - dưới ô 9 của hàng AND ghi "Singh · khối 3", gọi lại hình `s01-09` ("chỉ đọc khối 3"). Nhãn này nối cải tiến với câu hỏi trung tâm: cấu trúc nào chỉ ra các khối cần đọc.

### `s05-02`: phép toán trên bitmap

- **Chuyển dòng "danh sách 64 bit gọn hơn khi $64m<n_r$" sang `s05-04`.** Ở `s05-04`, quy tắc này mở đường cho chỉ mục đảo (xem dưới). Việc chuyển giải phóng khoảng 12 chữ cho `s05-02`.
- **Dùng chỗ trống để:**
  - định nghĩa ký hiệu: "Kích thước $(n_A+1)\,n_r$ bit: $n_A$ bitmap giá trị, cộng $E$";
  - nói rõ điểm mấu chốt bằng công thức hiển thị:
    $$\lceil\underbrace{n_r}_{\text{số bản ghi}}/w\rceil=\lceil10\,000/32\rceil=313\ \ll\ 10\,000\ \text{phép so của TRỘN}$$
  - thêm vào dòng "Trực quan." bốn chữ: "…, không phụ thuộc số bản ghi khớp."
- **Hình từ máy, bằng công thức hiển thị** (không tốn chữ, hợp với trang listing):
  $$X=\underbrace{x_1\cdots x_{32}}_{\text{từ }1}\ \underbrace{x_{33}\cdots x_{64}}_{\text{từ }2}\ \cdots\ \underbrace{\cdots x_{n_r}}_{\text{từ }\lceil n_r/w\rceil}$$
  Như vậy "từ $t$ của X" trong listing có hình để chỉ vào.
- **Chú thích trong listing** (không tốn chữ):
  - dòng `Z ← VÀ(Z, E)`: "▷ bỏ bản ghi đã xóa (bù làm bit thành 1)";
  - dòng $B_{null}$: "▷ giá trị rỗng: không trả". Câu tự kiểm tra 1 của ghi chú §5.3 cho đúng kết luận này: thiếu bước này thì trả 9 thay vì 8.
- **Việc của sinh viên:** trang không có fragment nên dòng thay số luôn hiện. Đặt câu hỏi dự đoán ở cuối `s05-01`, trước khi chuyển trang, hoặc chuyển nó sang `s05-04` cùng quy tắc $64m<n_r$.

### `s05-03` ▶: ba truy vấn bitmap

- Trang giữ như hiện nay. Chỉ thêm nhãn "12 bit: 1 từ máy" trên lưới ở lớp 0, và "1 phép" cạnh nhãn thủ tục của mỗi hàng kết quả. Hai nhãn này nối ví dụ với $\lceil n_r/w\rceil=\lceil12/32\rceil=1$.
- Tùy chọn, cần bổ sung vào ghi chú trước (P1): chia 12 cột thành ba nhóm 4 cột, ghi "từ 1 | từ 2 | từ 3" với $w=4$. Khi đó mỗi hàng là 3 phép, nhìn thấy được trên hình.

### `s05-04`: chỉ mục đảo

- **Tiêu đề thành câu ý tưởng:** "Mỗi từ khóa giữ danh sách tài liệu chứa nó" (10 âm tiết).
- **Hình "đảo"** (sửa `inverted-index-slide.svg`, mọi nhãn ≤ 5 âm tiết):
  - Cột trái, tiêu đề "tài liệu": ba thẻ "1 · data clean", "2 · data base", "3 · clean base".
  - Cột phải, tiêu đề "từ khóa": data, clean, base, mỗi từ một hộp danh sách $[1,2]$, $[1,3]$, $[2,3]$, nhãn "tăng dần".
  - Mũi tên mảnh nối mỗi lần xuất hiện của một từ trong thẻ tới ô định danh tương ứng; ví dụ chữ "clean" trong thẻ 3 nối tới ô 3 của hộp clean.
  - Nhãn giữa hai cột: "đọc ngược: từ tìm tài liệu". Nhãn này trả lời câu hỏi "vì sao đảo".
  - Hai thanh giữ nguyên, thêm nhãn "64 bit × $10^3$" trên thanh danh sách.
- **Đặt quy tắc ở đây, dưới dạng công thức hiển thị có hai vế ngược chiều:**
  $$64m<n_r\ ?\quad \texttt{takes}\colon\ 320\,000>10^4\ (\text{bitmap});\qquad 10^3\text{ của }10^6\colon\ 64\,000<10^6\ (\text{danh sách})$$
  Sinh viên thấy cùng một quy tắc chọn bitmap cho `takes` và chọn danh sách cho từ khóa hiếm.
- **Ba truy vấn viết thành lời gọi TRỘN:** $\text{TRỘN}([1,2],[1,3],\cap)=[1]$; $\text{TRỘN}([1,2],[2,3],\cup)=[1,2,3]$; $\text{TRỘN}([1,2],[1,3],\setminus)=[2]$. Đây vẫn là một dòng hiển thị, đúng quy tắc gọi lại hàm có tên.

### `s05-05`: ít nhất $k$ trong $q$ từ khóa

- **Listing:** cho phần trộn có đủ ba nhánh như TRỘN ở `s04-02`, viết thành chú thích để không thụt lề như khối lệnh (thêm 1 dòng, cột còn ≤ 14 dòng):

```
    D ← TRỘN(D, L[i], ∪)             ▷ trộn lần lượt
        ▷ bằng nhau: số lần + 1
        ▷ chỉ ở L[i]: số lần 1
        ▷ chỉ ở D: giữ số lần
```

- **$T$:** định nghĩa trên trang ("Đầu vào: $q$ danh sách đảo, tổng độ dài $T$", thêm 3 chữ, bù bằng cách rút "Đầu ra:" thành "định danh có trong ≥ $k$ danh sách"). Nếu không đủ chỗ, ghi bằng nhãn "T = 6: tổng độ dài" trên hình `s05-06`.
- **Ứng dụng:** đổi "$k=q$: quá ít tài liệu; $k=1$: quá nhiều." thành "Máy tìm kiếm: $k=q$ trả quá ít, $k=1$ quá nhiều." Câu mới thêm khoảng 2 chữ, nên cần rút một chữ ở chỗ khác.

### `s05-06` ▶: ba từ khóa, $k=2$

- **Hình mỗi lớp 2–3 có hai hàng** (`kofq-count-run`):
  - trên là $D$; mỗi ô ghi định danh, số lần vẽ bằng chấm ở chân ô (1 chấm, 2 chấm);
  - dưới là $L[i]$;
  - cung so sánh đánh số ①②, rồi ①②③, nối hai hàng;
  - ô vừa được cộng viền đậm, nhãn "+1";
  - phần tử được nối thêm mà không so (định danh 3 ở lần trộn thứ nhất) mang nhãn "phần còn lại", như hình `merge-run` của `s04-03`.

  Khi đó "2 phép so", "3 phép so" đếm được trên hình. Lớp 4 nhìn số chấm $\ge2$ là đọc ra kết quả, tự nhiên hơn đọc số trong ngoặc.
- **Tách cận thành từng số hạng của tổng**, bằng công thức hiển thị:
  $$T=6,\ q=3\colon\ \underbrace{4}_{i=2}+\underbrace{6}_{i=3}=10\ \ \ge\ \ 2+3=5$$
- **Đổi chú giải (1)** (cùng số chữ): "(1) lần thứ $i$: $D$ tới $(i-1)T/q$, $L[i]$ dài $T/q$". Giả thiết cùng dài đã nằm trong cách viết này.
- **Mốc cho $q=32$**, viết trong công thức hiển thị: "$\approx16{,}5\,T$, so với $T$ khi mỗi định danh xét một lần".
- **Trường hợp rẻ $k=q$:** nếu còn chỗ thì thêm vào công thức hiển thị, không thì để ở ghi chú diễn giả: "$k=q$: giao từ danh sách ngắn nhất, $D$ không dài thêm".

### `s05-07`: bài tập

- Thêm một câu trỏ tới cải tiến tiếp theo (khoảng 14 chữ, trang lên khoảng 58/60): "Tiếp theo, Bài tập 12.15: trộn bằng cấu trúc heap, mỗi định danh xét một lần." Câu này đóng vòng cải tiến mà không đưa K-TRONG-Q lên phần giảng.

## 5. Thứ tự ưu tiên khi sửa

1. **`s05-04`:** tiêu đề thành câu ý tưởng; hình có ba thẻ tài liệu và nhãn "đọc ngược"; ba truy vấn viết thành lời gọi TRỘN.
2. **Làm rõ 10 000 và 313**, nói rõ chi phí bitmap không phụ thuộc số bản ghi khớp. Ba việc: công thức hiển thị ở `s05-01` và `s05-02`; chuyển $64m<n_r$ sang `s05-04` với hai ví dụ ngược chiều; định nghĩa $n_A$ và $m$.
3. **`s05-06`:** cung so sánh và chấm số lần trên hình; tách cận thành $4+6$; mốc $T$ cho $16{,}5\,T$. Câu trỏ tới Bài tập 12.15 đặt ở `s05-07`.
4. **Listing:** chú thích $B_{null}$ và $E$ ở `s05-02`; ba nhánh ở `s05-05`; định nghĩa $T$.
5. **Ứng dụng và khối:** nửa dòng ứng dụng (`s05-00` hoặc `s05-05`); nhãn "Singh · khối 3" và nhãn "12 bit: 1 từ máy" trên hình.

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d3e7583` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Mình đã đọc xong storyboard, nhận xét trước và các mục liên quan trong ghi chú. Dưới đây là báo cáo.

# Rà soát storyboard mạch 6 "Tổng kết", Bài 08, bản sau vòng 1 (`lec08-s06-00` … `s06-06`)

## Kể lại như sinh viên

*Mình chỉ đọc mục "Mặt trang" của bảy trang và hình H17 (`hai-trang-thai-slide.svg`).*

### 1. Ý đồ của phần này

Phần này trả lời câu hỏi "đọc mỗi bộ một lần thì giữ gì?" cho hai việc: đo tỷ lệ lặp và lọc thư. Lý do phải chọn là dữ liệu lớn hơn rất nhiều so với chỗ được phép giữ. Theo H17, dòng có $3\cdot10^9$ bộ mà mẫu chỉ được $\le10^8$ bộ; danh sách địa chỉ $S$ từ 20 GB mà mảng chỉ có 1 GB. Mạch đi theo thứ tự: đáp số (`s06-01`), rồi bảng các cách lấy mẫu xếp theo chuỗi "từng bộ, theo khóa, ngưỡng giảm, hồ chứa" (`s06-02`), rồi bảng bộ lọc Bloom với hai thủ tục chọn tham số (`s06-03`), rồi một bài vận dụng (`s06-04`) và câu tự kiểm tra (`s06-05`).

- **Kể lại được:** câu hỏi, hai việc, cỡ dữ liệu so với cỡ trạng thái, thứ tự của mạch.
- **Không rút ra được từ trang chiếu (`s06-01`):** vì sao giữ "trọn khóa" thì tỷ lệ lặp đo được là đúng. Câu trả lời "có điều kiện" mà mạch tự đặt ra cũng không hiện ở `s06-01`: mặt trang chỉ ghi tên cấu trúc ("ngưỡng giảm dần, khóa người dùng", "Bloom, $k=6$"). Nó không nói giữ gì (trọn khóa / chỉ bit), không nói được bảo đảm gì (không loại nhầm thư hợp lệ), và không nói phải trả giá gì.
- **Chưa rõ (H17):** nhãn "3,3·10⁶ người" không cho biết đây là số người được giữ trọn, cũng không cho biết là trên tổng bao nhiêu người.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng, các bước bằng lời | Vì sao giải được vấn đề | Khác phương pháp trước ở đâu |
|---|---|---|---|
| Khuôn ba thủ tục, GIÁ-TRỊ-LỚN-NHẤT | **Không rút ra được từ trang chiếu** (`s06-00`, `s06-05`). Tên chỉ có ở keys và ở câu 3 tự kiểm tra; ba thủ tục là gì và bất biến là gì đều không có trên trang nào của mạch. | — | — |
| Lấy mẫu từng bộ | Gặp mỗi bộ thì tung đồng xu, giữ với xác suất $\eta$. | Không giải được: "lệch: $1/29$ thay $1/2$". Mình đoán $1/2$ là tỷ lệ thật, $1/29$ là tỷ lệ đo trên mẫu. Ai có các số này (An) và vì sao lệch (truy vấn lặp phải được giữ cả hai lần) thì **không rút ra được** (`s06-02`). | Là điểm xuất phát. |
| LẤY-MẪU-THEO-KHÓA | Lấy khóa của bộ, băm ra một trong $b$ thùng, giữ khi số thùng nhỏ hơn $a$. | "$h$ cố định" và "trọn khóa" cho mình đoán ra: cùng khóa thì cùng thùng, nên mọi bộ của một người cùng được giữ hoặc cùng bị bỏ. Nhưng xác suất mỗi khóa có mặt ($a/b$, giống nhau với mọi khóa) **không có trên mặt trang** (`s06-02`); chỉ ngầm có trong $ar/b$. | Quyết định theo khóa, không theo từng bộ. Giới hạn ghi rõ: "cỡ tăng theo $r$". |
| LẤY-MẪU-NGƯỠNG-GIẢM | Giữ khi giá trị băm $\le\tau$; khi mẫu vượt kho $G$ thì "hạ $\tau$". | "$\le G$" cho thấy ngân sách được giữ. Hạ $\tau$ bao nhiêu, bộ nào bị bỏ (cả thùng có giá trị băm lớn nhất), và vì sao bỏ như vậy vẫn trọn khóa thì **không rút ra được** (`s06-02`). | Sửa đúng giới hạn "cỡ tăng theo $r$" của hàng trên. Cái giá "An $1/3$, Bình $1/2$" thì mình đọc được số nhưng không hiểu nghĩa: trang không nói An có nhiều bộ hơn Bình, cũng không nói hàng trên cho mọi khóa cùng một xác suất. **Không rút ra được** (`s06-02`). |
| HỒ-CHỨA | Có $s$ ô. Với bộ thứ $r$, rút đều một số $j$ từ 1 đến $r$; nếu $j\le s$ thì bộ mới thay ô $j$, không thì bỏ. | Mỗi bộ có mặt với xác suất $s/r$, cỡ mẫu luôn là $s$ ô. Mình kể được. | "không trọn khóa". Bảng xếp hồ chứa ngay sau ngưỡng giảm như một cải tiến tiếp theo, nhưng hồ chứa phục vụ một câu hỏi khác (câu hỏi theo từng bộ). Điều này chỉ lộ ra ở lời giải hàng 2 của `s06-04`. Trong `s06-02`, **không rút ra được**. |
| XÂY-BLOOM, KIỂM-TRA-BLOOM | Xây: mỗi khóa bật $k$ bit. Kiểm tra: nếu $k$ bit của khóa hỏi đều bằng 1 thì cho qua, không thì loại. | Bit chỉ được bật, không bao giờ xóa, nên khóa trong tập luôn thấy đủ $k$ bit 1, tức không âm giả. Kể được. | Bài toán khác. Vì sao 8 bit mỗi địa chỉ buộc phải chấp nhận sai, và vì sao chọn sai về phía dương giả, **không rút ra được** (`s06-03`). |
| CHỌN-K | So hai số nguyên kề $k^*$. | $k^*=\beta\ln2$ là chỗ nửa mảng là bit 1: trực giác này kể được. Vì sao chỉ cần so hai số ($p$ giảm rồi tăng) và so đại lượng nào ($p$ tại hai số đó) thì **không rút ra được** (`s06-03`). | Cải tiến của XÂY-BLOOM: chọn $k$ thay vì cho sẵn. Giới hạn dẫn tới cải tiến ("dương giả đổi theo $k$") không ghi. |
| ĐỊNH-CỠ-BLOOM | Làm tròn $\beta^*$ lên, chọn $k$, kiểm lại. | Kể được ba bước. Kiểm lại mà chưa đạt thì làm gì (tăng $\beta$ rồi chọn lại) thì **không rút ra được** (`s06-03`). | Đi ngược lại: cho trước tỷ lệ $p_0$, tìm cỡ mảng. |

### 3. Từng công thức

- **$\eta r$, $ar/b$, $\le G$, $s$ ô** (cột bộ nhớ, `s06-02`): đọc được là cỡ mẫu. $\eta$ là xác suất giữ (từ cột "Giữ khi"), $a$ trong $b$ thùng được giữ, $G$ là kho. Hai chỗ thiếu: $r$ không được nhắc là số bộ đã đọc; $ar/b$ là kỳ vọng còn $\le G$ là chặn chắc chắn, nhưng trang không phân biệt hai loại này. Hiểu được một phần.
- **$h(\kappa)<a$, $h(\kappa)\le\tau$:** $\kappa$ là khóa thì mình phải tự nhớ; $\tau$ đọc được là ngưỡng nhờ chữ "hạ". Hiểu được.
- **$s/r$:** xác suất mỗi bộ có mặt trong hồ. Hiểu được.
- **$(1-e^{-k/\beta})^k$** (`s06-03`): **không rút ra được.** Trang không nói $1-e^{-k/\beta}$ là tỷ lệ bit 1, cũng không nói mũ $k$ là "cả $k$ bit đều phải là 1". Trang cũng không nói đây là xấp xỉ (cận dưới) của xác suất dương giả thật.
- **$k^*=\beta\ln2$:** "nửa mảng bit 1" cho đúng ý nghĩa. Hiểu được.
- **$\beta^*=\ln(1/p_0)/(\ln2)^2$** (`s06-03`): **không rút ra được** từng thành phần làm gì: $\ln(1/p_0)$ lớn khi $p_0$ nhỏ, $(\ln2)^2$ đến từ $k^*$. Mình chỉ áp được công thức như hộp đen.
- **Hàng 3 của `s06-04`:** làm lại được bằng máy tính nếu chép công thức từ `s06-03`. Nhưng mặt trang chỉ ghi kết quả ($6{,}24$; $4{,}85$), không ghi phép thay số ($\ln20/(\ln2)^2$; $7\ln2$). Các bước cũng không mang tên *làm tròn lên*, *chọn k*, *kiểm lại* như ô ĐỊNH-CỠ-BLOOM ở `s06-03`. Mình phải tự ghép bước tính với thủ tục.

**Kết luận phần kể lại:** so với bản trước, mạch đã kể được cơ chế của hồ chứa, Bloom và mẫu theo khóa, và thấy được chuỗi cải tiến ở bài toán 1. Còn năm chỗ cần sửa trước hết:

1. Hàng ngưỡng giảm dần: bỏ thùng nào khi vượt kho, và nghĩa của "An $1/3$, Bình $1/2$".
2. "Mỗi khóa $a/b$" ở hàng mẫu theo khóa (không có nó thì không thấy giới hạn của hàng ngưỡng giảm).
3. Ý nghĩa thành phần của $p(k)$ và $\beta^*$.
4. `s06-01` chưa nói giữ gì và được bảo đảm gì.
5. Khuôn ba thủ tục không có trên mặt trang nào.

---

## Đề xuất của vòng trước: đã làm gì, làm tốt đến đâu

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| A1: thứ tự mới | **Đã làm, tốt.** `s06-01` (vấn đề trung tâm) đứng đầu, rồi bảng bài toán 1, bảng bài toán 2, câu hỏi tổng hợp, tự kiểm tra, tài liệu. | Đúng hướng: đáp số trước, chi tiết sau. |
| A2: lead, keys `s06-00` | **Đã làm, tốt.** Lead "trọn khóa, từng bộ hay chỉ bit" khớp cả hồ chứa lẫn Bloom; keys có khuôn ba thủ tục và định cỡ. | Lead đặt ra ba câu trả lời "trọn khóa / từng bộ / chỉ bit", nhưng `s06-01` không dùng lại ba cụm này (xem B1). |
| A3: `s06-01`, H17 | **Làm một phần.** Câu hỏi trung tâm đã lên mặt trang ("**Câu hỏi:** đọc một lần, giữ gì?"); $0{,}021611$ xuống ghi chú; H17 vẽ lại ba tầng với số tra đĩa. Phần chưa làm: câu "không thư hợp lệ nào bị loại" bị bỏ; hai dòng chữ chỉ còn tên cấu trúc. | Hình tốt hơn hẳn. Nhưng mặt trang không còn nói gì về bảo đảm, nên chưa thành câu trả lời "có điều kiện". Nhãn "3,3·10⁶ người" mơ hồ. |
| A4: bảng bài toán lấy mẫu | **Làm phần lớn.** Có cột "Giữ khi", cột giới hạn, cột bộ nhớ; hàng xếp theo chuỗi cải tiến; dùng tên thủ tục viết hoa trùng listing (tốt hơn A4). Bốn chỗ lệch khỏi A4: (a) mất "$a/b$" ở hàng theo khóa; (b) "bỏ thùng lớn nhất" thành "hạ $\tau$"; (c) "khóa nhiều bộ ít có mặt" thành hai con số trơn; (d) dòng "Ký hiệu:" bị bỏ, dù mục Quyết định ghi "nhắc ký hiệu (NT9)", và mất luôn chi phí thời gian. | Việc của sinh viên "$r$ gấp đôi" rất tốt: nối thẳng về câu hỏi trung tâm. Ba chỗ (a)–(c) chính là ba chỗ sinh viên kể lại không được. |
| A5: bảng bài toán lọc | **Làm phần lớn.** Có hàng CHỌN-K và ĐỊNH-CỠ-BLOOM; "nửa mảng bit 1" là trực giác hay (A5 không có); có "Ký hiệu: $\beta$". Lệch: hàng dương giả gộp vào hàng 1, $p(k)\le q^k\le p_{FP}$ thành "≈"; "phi tiêu" chung ô với "không xóa bit"; mất "cùng $h_i$ tất định"; mất số $\beta=8$, $k=6$; tính chất của bài toán 2 vẫn ở ghi chú (quyết định có lý do). | Bảng gọn hơn, nhưng chuỗi cải tiến không hiện ra như ở `s06-02` vì cột "Bảo đảm" không có "giới hạn". |
| A6: `s06-04` | **Đã làm đủ.** Câu ôn 4 với ba bước hiện dần, $G$ vào hàng 1, có "truy vấn nhiều người gõ dễ bị bỏ". Số đúng: mình tính lại được $\ln20/0{,}48045\approx6{,}235$, $p(4)\approx0{,}03591$, $p(5)\approx0{,}03467$. | Tốt nhất mạch. Chỉ thiếu tên bước và phép thay số (B4). |
| A7: `s06-05` | **Làm theo phương án phụ.** Câu 3 thành GIÁ-TRỊ-LỚN-NHẤT (ý 4 của A7). Câu "gỡ địa chỉ" không dùng vì trùng Bài tập 08.6. | Lý do hợp lý. Nhưng câu 3 không có chỗ dựa nào trên mặt trang mạch 6 (B6). |
| A8: `s06-06` | **Đã làm.** Danh sách bài trên lớp chỉ ở ghi chú; danh sách về nhà khớp với mục 0 điểm 9 (08.1, 08.3, 08.5 và 08.8–08.18 trừ phần recitation). | Ổn. |
| Vấn đề lớn 2 vòng trước ("khóa nhiều bộ ít có mặt") | `s06-04` đã sửa; `s06-02` chỉ sửa bằng số, chưa có lời. | Xem B2. |

---

## Kiểm trình tự NT-DSFA-14

Mạch tổng kết không đi lại mười bước; mình kiểm xem bản tổng kết có phản chiếu đủ các bước của mạch 1–5 không.

| # | Bước | Chỗ lệch còn lại | Trang |
|---|---|---|---|
| 1 | Bài toán | Đã có câu hỏi trung tâm. Câu trả lời ở `s06-01` là tên cấu trúc, chưa phải "giữ gì" (trọn khóa / chỉ bit) như lead của `s06-00`. | `s06-01` |
| 2 | Ví dụ | Không lệch: H17 dùng số của Tình huống 08.1, 08.2; `s06-04` có ví dụ tính mới. | — |
| 3 | Ứng dụng | Không lệch. Hệ thống thật chỉ xuất hiện như tài liệu ở `s06-06`; `s06-01` dùng bối cảnh của chính bài toán, không giới thiệu lại ứng dụng. | — |
| 4 | Tính chất của bài toán | Bài toán 1 có hàng "từng bộ: lệch". Bài toán 2 vẫn thiếu tính chất "8 bit không đủ để luôn đúng, nên chọn sai một phía". Storyboard đã quyết đưa ý này xuống ghi chú vì trần 60; lựa chọn này có ý thức nhưng làm hụt ý "vì sao chấp nhận dương giả". | `s06-03` |
| 5 | Ý tưởng | Cột "Giữ khi / Làm gì" đã có. Thiếu ý cốt lõi của ngưỡng giảm (bỏ trọn thùng có giá trị băm lớn nhất). | `s06-02` |
| 6 | Mã giả có tên, ví dụ chạy tay | Tên thủ tục chính đủ. Hàng 3 `s06-04` là ví dụ tính tay nhưng các bước không mang tên bước của ĐỊNH-CỠ-BLOOM; thiếu nhánh "chưa đạt: tăng $\beta$". | `s06-03`, `s06-04` |
| 7 | Cài đặt | Không có trên mạch tổng kết, chấp nhận được. Cột "Giả thiết không được bỏ" mang được ý cài đặt ("$h$ cố định" dùng chung mọi máy, "cùng $h_i$"), nhưng "cùng $h_i$ tất định" đã rơi khỏi `s06-03`. | `s06-03` |
| 8 | Đánh giá | Bất biến không gọi tên. Ô "Giữ khi" của ngưỡng giảm thực chất là bất biến $W=\{h\le\tau\}$; $s/r$ là bất biến của hồ chứa. Cột bộ nhớ trộn kỳ vọng ($\eta r$, $ar/b$) với chặn chắc chắn ($\le G$, $s$) mà không phân biệt. Thời gian mỗi phần tử ($O(\log G)$ khấu hao, 1 rút) mất ở `s06-02`. Ngược lại, `s06-03` hàng 1 có thời gian ($k$ phép băm) mà thiếu bộ nhớ ($n=\beta m$ bit). | `s06-02`, `s06-03` |
| 9 | Cải tiến | Bài toán 1: chuỗi hiện qua cột giới hạn, nhưng hồ chứa bị xếp như cải tiến của ngưỡng giảm trong khi nó trả lời câu hỏi khác. Bài toán 2: chuỗi "dương giả đổi theo $k$, nên chọn $k$; cho $p_0$, nên định cỡ" không hiện. Kết luận chung của mạch 3 ("dưới kho cố định, không cách nào vừa trọn khóa vừa cùng xác suất") không có trên mặt trang. | `s06-02`, `s06-03` |
| 10 | Bài tập cuối mạch | `s06-04` tốt. `s06-05` để đáp án ở ghi chú (NT15 cho phép); câu 1 và 2 tự kiểm được nhờ hai bảng, câu 3 thì không. | `s06-05` |
| — | Thứ tự trong mạch | Đã đúng. Chỉ có tiêu đề "Bảng tổng kết (tiếp)" che mất việc `s06-03` là một bài toán khác (B3). | `s06-02`, `s06-03` |

---

## Đề xuất theo trang

Mọi đề xuất giữ nguyên 7 trang của mạch 6; phần giảng vẫn 72 trang (NT-DSFA-16). Số đếm dưới đây là ước tính theo quy tắc ở mục 2 của `storyboard-chung.md`: trong ô bảng chỉ tính từ có chữ cái, nên KaTeX trong ô không tốn số đếm; tiêu đề không tính. Người dựng deck đo lại bằng `deck_lint.py`.

### B1. `s06-01`: chuyển câu hỏi lên tiêu đề, dùng chỗ trống cho "giữ gì" và "bảo đảm gì"

- **Tiêu đề:** "Vấn đề trung tâm: đọc một lần, giữ gì?" Bỏ dòng "**Câu hỏi:** …" trên thân trang, tiết kiệm khoảng 7.
- **Hai dòng mới**, dùng lại ba cụm của lead `s06-00`:
  - "Tỷ lệ lặp: giữ trọn khóa người dùng, ngưỡng giảm dần." (khoảng 11)
  - "Lọc thư: chỉ giữ bit (Bloom, $k=6$); không loại nhầm." (khoảng 10)
- **Dòng khẳng định:** "Trạng thái nhỏ hơn dữ liệu từ 20 lần." (9; đổi "ít nhất" thành "từ"). Tổng khoảng 30, đúng trần.
- **H17, tầng 3 cột trái:** đổi "3,3·10⁶ người" thành "giữ trọn: 1/30 số người" (4 âm tiết; $3{,}3\cdot10^6/10^8\approx1/30$, Tình huống 08.1). Tầng 3 hai cột khi đó song song: trái là "phần người được đo đúng", phải là "phần thư phải tra đĩa". Vẫn đủ 7 nhãn.
- **Hiệu quả:** sinh viên đọc được cả ba vế của câu trả lời: giữ gì, nhỏ cỡ nào, được bảo đảm gì.

### B2. `s06-02`: sửa ba ô sinh viên kể lại không được; tên cột ánh xạ vào khuôn ba thủ tục

- **Tiêu đề:** "Tổng kết: lấy mẫu theo đơn vị thống kê". Tiêu đề vẫn khớp mẫu `CAP60_TITLE` "Tổng kết…" như `s06-04`, và cho sinh viên biết bảng trả lời bài toán nào.
- **Đổi tên cột** (không tốn số đếm): "Giữ khi" thành "Cập nhật"; "Bộ nhớ" thành "Trạng thái"; "Bảo đảm, giới hạn" giữ nguyên, đóng vai "trả lời được gì". Cách này đưa khuôn ba thủ tục (mục tiêu 1) lên mặt trang mà không thêm chữ, và làm câu 3 của `s06-05` có chỗ dựa.
- **Hàng LẤY-MẪU-THEO-KHÓA, cột bảo đảm:** "trọn khóa, mỗi khóa $a/b$; cỡ tăng theo $r$" (+2). Có "$a/b$ cho mọi khóa" thì hàng dưới mới hiện ra là "khác xác suất".
- **Hàng LẤY-MẪU-NGƯỠNG-GIẢM:**
  - cột cập nhật: "$h(\kappa)\le\tau$; vượt $G$: bỏ thùng lớn nhất" (+2);
  - cột bảo đảm: "trọn khóa; An (3 bộ) $1/3$, Bình (1 bộ) $1/2$" (+2). Con số giờ có nghĩa: khóa nhiều bộ ít có mặt.
- **Hàng HỒ-CHỨA:** kẻ đường phân cách đậm phía trên hàng và tô nền nhạt ô tên, kèm nhãn trong ô "HỒ-CHỨA (theo bộ)" (+2). Sinh viên thấy đây là lời giải cho câu hỏi khác, không phải bậc tiếp của chuỗi.
- **Hàng "từng bộ":** "lệch: An $1/29$ thay $1/2$" (+1).
- **Cột trạng thái** (KaTeX trong ô, không tốn): "$\mathbb E=\eta r$", "$\mathbb E=ar/b$", "$\le G$ luôn", "$s$ ô luôn". Cách ghi này tách kỳ vọng khỏi chặn chắc chắn (bước 8).
- **Bù số đếm** (56 + 9 = 65, cần bớt khoảng 5):
  - tiêu đề cột "Giả thiết không được bỏ" thành "Không được bỏ" (−2), vì lead `s06-00` đã nói "giả thiết";
  - "trong $b$ thùng" thành "trên $b$" (−1);
  - bỏ "Bình (1 bộ) $1/2$", chỉ giữ "An (3 bộ) $1/3$ < $a/b$" nếu vẫn vượt (−2).
- **Chi phí thời gian** ($O(\log G)$ khấu hao): nếu còn chỗ thì đặt bằng KaTeX trong ô trạng thái, ví dụ "$\le G$ · $O(\log G)$"; không thì để ghi chú diễn giả.

### B3. `s06-03`: hiện chuỗi cải tiến và nghĩa của hai công thức

- **Tiêu đề:** "Tổng kết: lọc thành viên" (thay "Bảng tổng kết (tiếp)").
- **Hàng 1, cột bảo đảm** (KaTeX, không tốn): "không âm giả; dương giả $\approx\bigl(\underbrace{1-e^{-k/\beta}}_{\text{tỷ lệ bit 1}}\bigr)^{k}$; $\beta=8,k=6$: $0{,}0216$". Ngoặc dưới trả lời ý 3; con số nối với `s06-01`.
- **Hàng 1, cột giả thiết:** "không xóa bit, cùng $h_i$; ≈: phi tiêu" (+1). Giả thiết của "không âm giả" tách khỏi giả thiết của "≈".
- **Hàng 1, cột chi phí:** "$n=\beta m$ bit; $\le k$ băm" (0). Có bộ nhớ, đúng với câu hỏi trung tâm.
- **Hàng CHỌN-K:**
  - cột làm gì: "so $p(\lfloor k^*\rfloor)$, $p(\lceil k^*\rceil)$" (0);
  - cột bảo đảm thêm "$p$ giảm rồi tăng" (+4), lý do chỉ cần so hai số;
  - cột chi phí: "$\beta=8$: $k=6$" (0).
- **Hàng ĐỊNH-CỠ-BLOOM, cột làm gì:** "làm tròn $\beta^*$ lên, chọn $k$, kiểm lại; chưa đạt: $\beta+1$" (+2). Có nhánh lặp của Thuật toán 08.32.
- **Bù số đếm** (58 + 7 = 65): đổi tiêu đề cột "Giả thiết không được bỏ" thành "Không được bỏ" (−2); hàng 3 cột giả thiết "xấp xỉ chuẩn" thành "như trên" (−1); "Ký hiệu: $\beta=n/m$ bit mỗi khóa." thành "$\beta=n/m$: bit mỗi khóa." (−2). Nếu vẫn vượt, bỏ "chưa đạt: $\beta+1$" và để ý này ở ghi chú diễn giả.
- **Ý "giảm $p_0$ mười lần thêm khoảng 4,8 bit"** cho $\beta^*$: đặt ở ghi chú diễn giả nếu không còn chỗ. Ưu tiên ngoặc dưới của $p(k)$ trước.

### B4. `s06-04`: gọi tên bước, ghi phép thay số

- **Ba fragment của hàng 3:**
  - "*làm tròn lên:* $\beta^*=\ln20/(\ln2)^2\approx6{,}24$, nên $\beta=7$";
  - "*chọn k:* $k^*=7\ln2\approx4{,}85$; $p(4)\approx0{,}0359$, $p(5)\approx0{,}0347$, nên $k=5$";
  - "*kiểm lại:* $0{,}0347\le0{,}05$: $n=\beta m=7\cdot10^6$ bit".
- **Số đếm:** khoảng +6. Bù bằng cách rút câu hỏi chung thành "**Câu hỏi:** chọn khóa, cấu trúc, tham số." (−4) và "truy vấn nhiều người gõ dễ bị bỏ" thành "truy vấn nhiều người dễ bị bỏ" (−1).
- **Ô "Yêu cầu":** đo lại theo `CELL6`. "số người gõ mỗi truy vấn, kho $G$" có 7 từ có chữ cái. Đề xuất "người gõ mỗi truy vấn, kho $G$" (6).
- **Hàng 2:** "trung vị độ dài, 1 000 ô" thành "trung vị độ dài, kho $1\,000$". Chữ "ô" là từ riêng của hồ chứa và lộ trước đáp án.

### B5. `s06-00`

Không cần sửa.

### B6. `s06-05`

- Giữ ba câu.
- Sau B2, câu 3 có chỗ dựa: các cột "Cập nhật / Trạng thái" là khuôn ba thủ tục.
- Ghi chú diễn giả của câu 3 nên nối bất biến $M=\max$ với hai bất biến tương ứng trên `s06-02`: $W=\{h\le\tau\}$ và xác suất có mặt $s/r$.

### B7. `s06-06`

Không cần sửa.

### Trực quan hóa ngoài H17

- NT-DSFA-16 c không cho fragment ở `s06-02`, `s06-03`, nên chuỗi cải tiến phải hiện bằng định dạng tĩnh.
- Ô "giới hạn" của mỗi hàng tô nền nhạt, viền trên của hàng kế in đậm, để mắt đi từ giới hạn sang hàng dưới. Không dùng "→" giữa hai cụm chữ (NT18).
- Với tham số có màu cố định ($a$, $\tau$ `term-a`; $s$ `term-d`; $k$ `term-c`), giữ màu trong hai bảng và trong `s06-04`. Đây là biểu diễn thứ hai của cùng đại lượng, nên đúng NT32.

---

## Ngân sách trang

- Không đề xuất nào thêm trang: mạch 6 vẫn 7 trang, phần giảng vẫn 72 trang.
- Ba trang đang sát trần: `s06-01` (30/30), `s06-02` (56/60), `s06-03` (58/60). Mỗi phần thêm ở B1–B4 đều đã kèm chỗ bớt.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

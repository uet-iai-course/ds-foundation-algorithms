# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `2615e9b` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 4,0; Mạch dẫn dắt 5,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 5,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 5,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 6 "Tổng kết", Bài 08 (`lec08-s06-00` … `s06-06`)

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến (H17) của bảy trang mạch 6.*

### 1. Ý đồ của phần này

Phần này gom lại cả bài. Từ lead của `s06-00`, tôi đoán bài này nói về cách chọn khóa và cấu trúc theo câu hỏi, và nhắc rằng giả thiết của mỗi cấu trúc không được bỏ. `s06-03` cho tôi hai việc: đo tỷ lệ lặp, và lọc thư với 8 bit mỗi địa chỉ.

- **Vì sao cần giải quyết:** không rút ra được từ trang chiếu (`s06-00`, `s06-03`). Trang có tiêu đề "Vấn đề trung tâm" nhưng không nêu câu hỏi trung tâm, tức "mỗi bộ chỉ đọc một lần thì giữ trạng thái nào". Trang cũng không nói vì sao không giữ được cả dòng. Số $3\cdot10^9$ bộ và "từ 20 GB" chỉ có trên nhãn của H17. Câu khẳng định của H17 ("trạng thái nhỏ hơn dữ liệu từ 20 lần") không nằm trong mục "Mặt trang".
- **Đi từ đâu tới đâu:** không rút ra được từ trang chiếu (`s06-01`, `s06-02`). Hai bảng đặt các phương pháp ngang hàng nhau. Tôi không thấy phương pháp nào sửa giới hạn nào của phương pháp trước.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng, các bước bằng lời | Vì sao giải được vấn đề | Khác phương pháp trước ở đâu |
|---|---|---|---|
| Khuôn ba thủ tục, GIÁ-TRỊ-LỚN-NHẤT (mạch 1) | Không rút ra được từ trang chiếu: mạch 6 không nhắc tới nó. Mục tiêu 1 không có trang tổng kết nào. | — | — |
| Lấy mẫu từng bộ | `s06-01` chỉ ghi "giữ độc lập, $\eta<1$" và một công thức. Từ đó tôi đoán: giữ mỗi bộ độc lập với xác suất $\eta$. | Đây là lời giải sai. Nhưng trang không nêu tỷ lệ thật để so ($\mu_2/(\mu_1+\mu_2)$, hay $1/2$ của An), nên tôi không biết "lệch" là lệch so với gì. **Không rút ra được** (`s06-01`). | — |
| Mẫu theo khóa | Không rút ra được từ trang chiếu (`s06-01`, `s06-02`). Trang chỉ ghi "1 phép băm, 1 phép so", không nói băm cái gì, so với cái gì, khi nào giữ. Quy tắc "giữ khi $h(\kappa)<a$" không có trên mặt trang. | Tôi đọc được "trọn khóa, $a/b$", nhưng không giải thích được vì sao trọn khóa thì đo đúng tỷ lệ lặp. | Không rút ra được. |
| Ngưỡng giảm dần | Không rút ra được từ trang chiếu (`s06-02`). Trang không nói khi vượt $G$ thì bỏ bộ nào, ngưỡng đổi ra sao. | "Trọn khóa, $\le G$ bộ": tôi đoán nó giữ được ngân sách. | Trang không nói mẫu theo khóa vượt kho vì cỡ mẫu tăng theo $r$, nên tôi không thấy lý do cần cải tiến. Trang cũng không nêu cái giá phải trả: khóa nhiều bộ ít có mặt hơn. |
| Hồ chứa | Không rút ra được từ trang chiếu (`s06-01`, `s06-02`): "$j$ đều", "1 phép rút, $\le1$ phép ghi" không cho biết rút $j$ trong khoảng nào, lúc nào thay ô nào. | "$s/r$ mỗi bộ, $s$ bộ": tôi đoán mẫu có cỡ cố định, mỗi bộ có cơ hội như nhau. | `s06-05` câu 2 hỏi vì sao hồ chứa không đo được tỷ lệ lặp, nhưng không trang nào nói hồ chứa không giữ trọn khóa. |
| Bộ lọc Bloom (XÂY, KIỂM-TRA) | Không rút ra được từ trang chiếu (`s06-01`, `s06-02`). "$\le k$ phép băm, đọc bit" không nói xây là bật $k$ bit, và chỉ cho qua khi cả $k$ bit đều bằng 1. | "Không âm giả; $p_{FP}\le$ cận trên": tôi hiểu nó không loại nhầm. Còn "cận trên" là gì thì **không rút ra được** (`s06-01`, `s06-02`). | Trang không nói vì sao phải chấp nhận dương giả: 8 bit không đủ để trả lời đúng mọi truy vấn. |
| Chọn số hàm băm (CHỌN-K) | `s06-01`: $k^*=\beta\ln2$. Tên CHỌN-K và cách làm tròn $k^*$ thành số nguyên **không rút ra được** (`s06-01`, `s06-02`). | — | — |
| ĐỊNH-CỠ-BLOOM | Không rút ra được từ trang chiếu. Tên thủ tục chỉ xuất hiện trong câu hỏi `s06-05` câu 3. Công thức $\beta^*=\ln(1/p_0)/(\ln2)^2$ không có trong bảng nào, nên tôi không tự giải được hàng 3 của `s06-04` ($\beta=10$, $k=7$, 1,25 GB). | — | — |

### 3. Từng công thức

- **$\eta\mu_2/(\mu_1+(2-\eta)\mu_2)$** (`s06-01`): không rút ra được từ trang chiếu. Trang không nhắc $\mu_1$, $\mu_2$, $\eta$ đo gì; lần định nghĩa gần nhất là `s02-02`, cách khoảng 50 trang. Trang cũng không có giá trị thật để so.
- **$a/b$, $ar/b$** (`s06-01`, `s06-02`): không rút ra được. Trang không nhắc $a$ là số thùng được giữ, $b$ là số thùng. Vì vậy tôi không đọc được "$ar/b$ tăng theo $r$", tức đúng lý do phải cải tiến.
- **$\lvert W\rvert\le G$:** hiểu được: mẫu không vượt ngân sách.
- **$s/r$:** tôi đoán được đây là xác suất mỗi bộ có mặt trong hồ $s$ ô. Nhưng $s/r$ giảm khi $r$ tăng nghĩa là gì thì trang không nói.
- **$p(k)\le p_{FP}\le$ cận trên:** không rút ra được. $p(k)$ là gì, "cận trên" là gì, $q^k$ ở giữa đâu, đều không có trên trang.
- **$k^*=\beta\ln2$, $p(k^*)=2^{-k^*}$:** không rút ra được. $\beta$ không được nhắc là số bit mỗi khóa. Ý trực quan "tại $k^*$ nửa mảng là bit 1" cũng không có.
- **$p_{FP}\le0{,}021611$** (`s06-03`): tôi đọc được con số, nhưng không biết nó có ý nghĩa gì cho máy chủ thư. Trang không nói khoảng 21 600 trên $10^6$ thư lạ phải tra đĩa thay cho $10^6$.

**Kết luận của phần kể lại:** đọc riêng mạch 6, sinh viên không kể lại được cách bất kỳ thuật toán nào chạy, và không đọc được thành phần của công thức nào. Mạch 6 đang là danh sách kết quả cho người đã thuộc bài, chưa phải bản tổng kết giúp sinh viên tự dựng lại bài. Ba thứ cần sửa trước hết:

- quy tắc "giữ khi…" hay "làm gì" của từng thủ tục;
- nhắc ký hiệu;
- chuỗi giới hạn dẫn tới cải tiến.

---

## Ba vấn đề lớn

1. **Hai bảng chồng nhau mà vẫn thiếu cơ chế** (`s06-01`, `s06-02`).
   - Bốn cấu trúc lặp lại bảo đảm ở cả hai bảng: $a/b$, trọn khóa, $\le G$, $s/r$, không âm giả.
   - Không bảng nào có cột "giữ khi / làm gì", cũng không có cột "bộ nhớ". Bộ nhớ lại chính là câu hỏi trung tâm (giữ trạng thái nào).
2. **Sai lệch với ghi chú.** Bảng của ghi chú (Tóm tắt chương) ghi ở ngưỡng giảm dần "khóa nhiều bộ ít có mặt hơn". `s06-02` bỏ mất ý này. Lời giải câu ôn 1 của ghi chú ("truy vấn được nhiều người gõ dễ bị bỏ hơn") cũng không có ở `s06-04`. Đây là điều kiện của câu trả lời; `s06-03` tự đặt mục tiêu trả lời "có điều kiện" mà lại không nêu nó.
3. **Câu hỏi tổng hợp chủ yếu bắt nhớ lại** (`s06-04`).
   - Hàng 1 trùng đúng việc của sinh viên ở `s06-02`.
   - Hàng 3 là Ví dụ 08.18 đã giải ở mạch 5 và đã nhắc ở liên kết 5 → 6.
   - Bài vận dụng mới thật ($m=10^6$, $p_0=0{,}05$) lại nằm ở `s06-05`, đáp án chỉ ở ghi chú diễn giả.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 là mạch tổng kết, không phải mạch thuật toán. Vì vậy tôi kiểm xem bản tổng kết có phản chiếu đủ các bước của mạch 1–5 không, và thứ tự trong mạch có hợp lý không.

| # | Bước NT-DSFA-14 | Chỗ lệch | Trang |
|---|---|---|---|
| 1 | Bài toán (bước 1) | Câu hỏi trung tâm không có trên mặt trang. Bài toán 0 (mô hình dòng một lượt, khuôn ba thủ tục, GIÁ-TRỊ-LỚN-NHẤT) vắng khỏi mạch 6, dù `s06-00` ghi "Mục tiêu: cả sáu". Mục tiêu 1 không có trang tổng kết nào. | `s06-00`, `s06-03` |
| 2 | Ứng dụng (bước 3) | Không lệch. Các hệ thống chỉ xuất hiện như tài liệu ở `s06-06`, không giới thiệu lại. Tình huống 08.1, 08.2 ở `s06-03` là bài toán của bài, không phải ứng dụng mới. | — |
| 3 | Tính chất của bài toán (bước 4) | Bài toán 1 có Mệnh đề 08.6 ở `s06-01`, nhưng cột "Giả thiết không được bỏ" không hợp với một kết quả phủ định: bỏ "$\eta<1$" ($\eta=1$) thì hết lệch, không có gì "hỏng". Tính chất của bài toán 2 (§4.1: 8 bit mỗi địa chỉ không trả lời đúng được mọi truy vấn, nên phải chấp nhận dương giả) không xuất hiện. | `s06-01` |
| 4 | Mã giả, hàm con có tên (bước 6) | `s06-02` nêu tên thủ tục của bài toán 1 và XÂY/KIỂM-TRA-BLOOM. CHỌN-K và ĐỊNH-CỠ-BLOOM, hai thủ tục cải tiến của bài toán 2, không có hàng. ĐỊNH-CỠ-BLOOM chỉ lộ ra trong câu hỏi `s06-05`. | `s06-02`, `s06-05` |
| 5 | Đánh giá: bất biến (bước 8) | Không bảng nào nêu bất biến. Các bất biến cần có: ngưỡng giảm dần giữ $W=\{x_i: h\le\tau\}$, $\lvert W\rvert\le G$; hồ chứa giữ xác suất có mặt $s/r$ sau mỗi bước; Bloom có bit chỉ bật, không tắt. | `s06-01`, `s06-02` |
| 6 | Đánh giá: bộ nhớ, tốt/xấu/trung bình (bước 8) | Cột "Chi phí" chỉ có thời gian mỗi phần tử. Thiếu bộ nhớ: mẫu theo khóa có kỳ vọng $ar/b$, không chặn trên; ngưỡng giảm dần $\le G$; hồ chứa $s$ ô; Bloom $n$ bit. Thiếu phân biệt khấu hao với xấu nhất (một lần HẠ-NGƯỠNG có thể bỏ nhiều bộ). Thiếu tổng số lần ghi của hồ chứa (Mệnh đề 08.19, khoảng $s(1+\ln(r/s))$) và chi phí xây Bloom $km$. | `s06-02` |
| 7 | Cải tiến lặp lại từ ý tưởng (bước 9) | Chuỗi "giới hạn rồi cải tiến" không hiện: từng bộ lệch; theo khóa thì cỡ tăng theo $r$; ngưỡng giảm dần giữ trọn khóa nhưng khóa nhiều bộ ít có mặt; hồ chứa cùng xác suất nhưng không trọn khóa; Bloom với $k$ hàm, rồi chọn $k$, rồi định cỡ. Bảng xếp các thuật toán ngang hàng nhau. | `s06-01`, `s06-02` |
| 8 | Ví dụ chạy tay (bước 6) | Phần mở đầu mạch gọi `s06-04` là "ví dụ tính tay của mạch", nhưng trang chỉ ghi đáp số ($\beta=10$, $k=7$, 1,25 GB), không ghi các bước làm tròn $\beta^*$, chọn $k$, kiểm lại. | `s06-04` |
| 9 | Bài tập cuối mạch (bước 10) | Các mạch 2–5 đặt "Lời giải:" trên mặt trang. `s06-05` để đáp án ở ghi chú diễn giả (NT15 cho phép), nên sinh viên xem lại deck không tự kiểm được. Câu 3 ở đây là câu vận dụng mới duy nhất của mạch. | `s06-05` |
| 10 | Thứ tự trong mạch | Bảng giả thiết (`s06-01`) đứng trước bảng "câu hỏi nào dùng cấu trúc nào" (`s06-02`), và câu trả lời cho vấn đề trung tâm (`s06-03`) đứng sau cả hai bảng. Sinh viên đọc phần chi tiết trước khi thấy bức tranh chung. | `s06-01`…`s06-03` |

---

## Đề xuất theo trang

Mọi đề xuất giữ nguyên 7 trang của mạch 6. Tổng phần giảng vẫn là 72 trang (NT-DSFA-16). Nhóm A: hai bảng xếp lại theo bài toán. Nhóm B: sửa hình H17 và các câu hỏi.

### A1. Thứ tự mới, không đổi số trang

`s06-00` → `s06-03` (vấn đề trung tâm và đáp số) → `s06-01'` (bài toán lấy mẫu) → `s06-02'` (bài toán lọc) → `s06-04` → `s06-05` → `s06-06`.

- **Lý do:** sinh viên nhận lại câu hỏi ở `s01-05` và đáp số trước. Sau đó mỗi bảng kể lại một cột của sơ đồ chương: bài toán 1 ở cột trái, bài toán 2 ở cột phải.
- **Đổi mã trang** theo thứ tự mới thuộc quyền điều phối viên. Ở đây tôi giữ mã cũ để dễ đối chiếu.

### A2. `s06-00`: sửa lead và keys

- **Lead hiện tại** ("Câu hỏi chọn khóa, khóa chọn cấu trúc") không đúng với bài toán lọc và với câu hỏi theo từng bộ của hồ chứa, vì cả hai không có bước chọn khóa. Đề xuất: "Câu hỏi quyết định giữ gì: trọn khóa, từng bộ, hay chỉ bit; giả thiết không được bỏ." (khoảng 17 âm tiết).
- **keys:** "khuôn ba thủ tục · mẫu theo khóa · ngưỡng giảm dần · hồ chứa · bộ lọc Bloom · chọn $k$ và định cỡ". Thêm khuôn ba thủ tục là để phủ mục tiêu 1.

### A3. `s06-03`: đặt câu hỏi trung tâm vào tiêu đề, đưa hệ quả thực tế lên mặt trang, vẽ lại H17

**Tiêu đề** (không tính số đếm): "Vấn đề trung tâm: đọc một lần, giữ trạng thái nào?"

**Mặt trang** (khoảng 28 trên trần 30):

- "Tỷ lệ lặp: mẫu theo người dùng, giữ $\le10^8$ trong $3\cdot10^9$ bộ; khoảng $3{,}3\cdot10^6$ người được giữ trọn." (Tình huống 08.1)
- "Lọc thư: 1 GB, $k=6$; khoảng 21 600 trên $10^6$ thư lạ phải tra đĩa; không thư hợp lệ nào bị loại." (Tình huống 08.2)

Câu khẳng định của hình nằm ở tiêu đề hình (xem dưới), nên mặt trang đã có đủ khẳng định theo NT25. Con số $0{,}021611$ chuyển vào ghi chú diễn giả.

**Hình H17' (vẽ lại `hai-trang-thai-slide.svg`)** gồm hai cột song song, mỗi cột ba tầng đọc từ trên xuống, tổng 7 nhãn, mỗi nhãn ≤ 5 âm tiết:

- **Cột trái "tỷ lệ lặp":**
  - thanh dài "dòng: 3·10⁹ bộ";
  - thanh ngắn tô nền `term-a` "mẫu: ≤ 10⁸";
  - chú thích dưới "≈ 3,3·10⁶ người".
- **Cột phải "lọc thư":**
  - thanh dài "S: từ 20 GB";
  - thanh ngắn "mảng: 1 GB";
  - dưới là hai chấm so sánh "tra đĩa: 10⁶" (nét đứt, gạch chéo) và "≈ 21 600" (viền đậm).
- **Tiêu đề hình** (là dòng khẳng định, được đếm): "Trạng thái nhỏ hơn dữ liệu từ 20 lần."

Hình mới cho thấy cả cái phải giữ lẫn cái nhận được. H17 hiện chỉ có hai cặp thanh, nên việc của sinh viên ("đọc tỷ lệ") quá mỏng.

### A4. `s06-01'` "Bảng tổng kết": bài toán lấy mẫu, mỗi hàng kể đủ một thuật toán

Thay bảng `Kết quả | Giả thiết | Công thức` bằng bảng `Cách giữ | Giữ khi | Bảo đảm, giới hạn | Giả thiết | Bộ nhớ · thời gian`. Hàng xếp theo chuỗi cải tiến; ô "giới hạn" của hàng trên là lý do có hàng dưới.

| Cách giữ | Giữ khi | Bảo đảm, giới hạn | Giả thiết | Bộ nhớ · thời gian |
|---|---|---|---|---|
| từng bộ | rút trúng, xác suất $\eta$ | lệch: An $1/29$ thay $1/2$ | — | $\eta r$ bộ · 1 rút |
| theo khóa | $h(\kappa)<a$ | trọn khóa, $a/b$; cỡ tăng theo $r$ | $h$ cố định, đều | $ar/b$ bộ · 1 băm, 1 so |
| ngưỡng giảm | $h(\kappa)\le\tau$; vượt $G$: bỏ thùng lớn nhất | trọn khóa; khóa nhiều bộ ít có mặt | $h$ cố định | $\le G$ bộ · $O(\log G)$ khấu hao |
| hồ chứa | rút $j\le r$; $j\le s$: thay ô $j$ | $s/r$ mỗi bộ; không trọn khóa | $j$ đều, độc lập | $s$ ô · 1 rút, $\le1$ ghi |

- **Dòng dưới bảng:** "Ký hiệu: $\eta$ xác suất giữ bộ; $a$ trong $b$ thùng được giữ; $G$ ngân sách; $s$ số ô." Dòng này đáp ứng NT9 vì ký hiệu đã quá năm trang chưa nhắc.
- **Công thức $\eta\mu_2/(\mu_1+(2-\eta)\mu_2)$** chuyển vào ghi chú diễn giả. Trên mặt trang, ví dụ số $1/29$ thay $1/2$ nói được nhiều hơn với sinh viên.
- **Việc của sinh viên:** "Khi $r$ tăng gấp đôi, bộ nhớ hàng nào đổi?" Đáp: theo khóa tăng gấp đôi, hai hàng sau đứng yên. Câu này nối thẳng về câu hỏi trung tâm.
- **Số đếm ước tính:** khoảng 55 trên trần 60. Nếu vượt, rút gọn ô "Giữ khi" của hồ chứa thành "rút $j$; $j\le s$: thay".

### A5. `s06-02'` "Bảng tổng kết (tiếp)": bài toán lọc, có cả hai cải tiến

Dùng bảng `Thủ tục | Làm gì | Bảo đảm | Giả thiết | Chi phí`:

| Thủ tục | Làm gì | Bảo đảm | Giả thiết | Chi phí |
|---|---|---|---|---|
| XÂY-BLOOM, KIỂM-TRA-BLOOM | bật $k$ bit; cho qua khi đủ $k$ bit 1 | không âm giả | không xóa bit; cùng $h_i$ tất định | $n$ bit; $\le k$ băm mỗi thư |
| (dương giả) | — | $p(k)\le q^k\le p_{FP}$ | phi tiêu | $\beta=8$, $k=6$: $p_{FP}\approx0{,}0216$ |
| CHỌN-K | so hai số nguyên kề $k^*$ | $k^*=\beta\ln2$, $p=2^{-k^*}$ | $k$ thực, xấp xỉ chuẩn | — |
| ĐỊNH-CỠ-BLOOM | làm tròn $\beta^*$ lên, chọn $k$, kiểm lại | $\beta^*=\ln(1/p_0)/(\ln2)^2$ | xấp xỉ chuẩn | $p_0=0{,}01$: 10 bit mỗi khóa |

- **Dòng dưới bảng:** "Ký hiệu: $\beta=n/m$ bit mỗi khóa; $p(k)$ xấp xỉ chuẩn. Bỏ giả thiết 'không xóa bit': gỡ 1 000 địa chỉ làm khoảng 4 500 địa chỉ hợp lệ bị loại."
  - Ví dụ gỡ địa chỉ là Tình huống 08.3, mà bảng mạch có liệt kê nhưng storyboard chưa dùng. Nó là ví dụ mẫu cho việc "điều gì hỏng khi bỏ giả thiết", giúp sinh viên làm được việc mà `s06-01` hiện giao.
- **Thêm một ô nếu còn chỗ:** tính chất của bài toán 2, "8 bit mỗi địa chỉ không đủ để luôn đúng", đặt ở hàng dương giả. Ô này khép bước 4 của NT-DSFA-14.
- **Quyết định ở storyboard ("$k$ nguyên ở ghi chú diễn giả") vẫn giữ được:** hàng CHỌN-K ghi "$k$ thực" đúng theo Định lý 08.28. Hàng ĐỊNH-CỠ-BLOOM mới là chỗ $k$ nguyên xuất hiện, đúng với Thuật toán 08.32.

### A6. `s06-04`: câu hỏi tổng hợp thành bài vận dụng thật, có các bước tính hiện dần

**Câu hỏi:** "chọn khóa, cấu trúc và tham số cho mỗi yêu cầu." Bỏ "kho cố định" khỏi câu chung vì hàng Bloom không có kho cố định; đưa $G$ vào hàng 1.

| Yêu cầu (≤ 6 chữ, đứng sẵn) | Lời giải (fragment theo hàng) |
|---|---|
| số người gõ mỗi truy vấn, kho $G$ | khóa: truy vấn; ngưỡng giảm dần; truy vấn nhiều người gõ dễ bị bỏ |
| trung vị độ dài truy vấn, 1 000 ô | không cần khóa: câu hỏi theo từng bộ; hồ chứa $s=1\,000$ |
| lọc $10^6$ khóa, $p_0=0{,}05$ | lượt 1: $\beta^*\approx6{,}24$, nên $\beta=7$; lượt 2: $k^*\approx4{,}85$, $p(4)\approx0{,}0359$, $p(5)\approx0{,}0347$, nên $k=5$; lượt 3: $0{,}0347\le0{,}05$, $n=7\cdot10^6$ bit, khoảng 0,875 MB |

- **Số liệu hàng 3:** lấy từ lời giải câu ôn 4 của ghi chú. Tôi đã tính lại: $\ln20/0{,}48045\approx6{,}235$; $p(5)=(1-e^{-5/7})^5\approx0{,}0347$.
- **Hàng 3 hiện tại** (Ví dụ 08.18, 1,25 GB) chuyển sang ghi chú diễn giả, làm ví dụ đối chiếu. Đúng là 1,25 GB: $10^{10}$ bit = $1{,}25\cdot10^9$ byte.
- **Fragment:** năm lượt (hàng 1, hàng 2, ba bước của hàng 3) thay cho ba lượt. Mọi lượt chỉ thêm, không ẩn, vẫn theo NT-DSFA-16 c. Sau đó `s06-04` mới đúng là "ví dụ tính tay của mạch".
- **Việc của sinh viên ở `s06-02` cũ** (chọn hàng cho câu "số người gõ mỗi truy vấn") đã được thay ở A4, để không giải trước hàng 1 của trang này.

### A7. `s06-05`: thay câu 3 vì câu cũ đã lên `s06-04`

1. Giữ: "Bộ lọc cho qua một địa chỉ: kết luận được gì?"
2. Giữ: "Vì sao hồ chứa không đo được tỷ lệ lặp?" Sau A4, hàng hồ chứa ghi "không trọn khóa", nên sinh viên có chỗ dựa để trả lời.
3. Mới: "Gỡ một địa chỉ bằng cách xóa $k$ bit của nó: giả thiết nào bị bỏ, hậu quả gì?" Đáp án ở ghi chú diễn giả (Định lý 08.25, giả thiết 1; Tình huống 08.3).
4. Thêm nếu còn chỗ (39 + khoảng 10, trần 40 vì tiêu đề trang không thuộc `CAP60_TITLE`): "Phép cập nhật của GIÁ-TRỊ-LỚN-NHẤT giữ bất biến nào?" Câu này phủ mục tiêu 1. Nếu vượt trần, đưa ý này vào keys của `s06-00` như ở A2.

### A8. `s06-06`

Không cần sửa nội dung. Phần ghi trong ngoặc (các bài làm trên lớp) nằm ngoài dấu ngoặc kép. Nếu đó là chữ trên mặt trang thì sẽ vượt trần 60; người dựng deck cần làm rõ.

---

## Ngân sách trang

Mọi đề xuất trên không thêm trang: mạch 6 vẫn 7 trang, phần giảng vẫn 72 trang.

**Phương án tùy chọn:** nếu muốn có một trang riêng cho "Bản đồ hai bài toán", tức sơ đồ hai cột của ghi chú vẽ lại với nhãn ≤ 5 âm tiết và mỗi mũi tên mang nhãn giới hạn ("lệch", "vượt kho", "không trọn khóa", "chọn k", "định cỡ"), thì phải **gộp `s06-05` vào ghi chú diễn giả của `s06-04`** để lấy chỗ. Cái giá phải trả là mất trang tự kiểm tra mà NT15 yêu cầu. Tôi không khuyên làm vậy: A4 và A5 đã cho thấy chuỗi cải tiến qua thứ tự hàng và cột "giới hạn", nên không cần trang mới.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6 |
| Hiểu trực quan thuật toán | 4 |
| Mạch dẫn dắt | 5,5 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 5,5 |

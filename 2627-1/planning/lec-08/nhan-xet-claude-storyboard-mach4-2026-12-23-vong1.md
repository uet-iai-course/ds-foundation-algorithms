# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Lọc thành viên: bộ lọc Bloom", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `9ecd293` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Lọc thành viên: bộ lọc Bloom", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 4 — Lọc thành viên: bộ lọc Bloom (Bài 08)

Tôi đã đọc `storyboard-mach.md`, phần chung trong `storyboard-chung.md` và §1.4, §4 của `ghi-chu.md`. Tôi không ghi tệp nào.

---

## Kể lại như sinh viên

*(Đóng vai sinh viên học lần đầu. Chỉ dựa vào mục "Mặt trang" và hình dự kiến.)*

### 1. Ý đồ của mạch

Một thư đến mang địa chỉ $y$. Bộ lọc phải quyết định "loại" hay "cho qua" mà mỗi địa chỉ chỉ được 8 bit bộ nhớ. Hình H10 có ô "tra đĩa", nên em đoán danh sách thật $S$ nằm trên đĩa và tra đĩa thì tốn. Mạch đi theo thứ tự: không trạng thái nhỏ nào trả lời đúng hết, nên chọn chỉ được sai ở câu "cho qua". Sau đó dựng bộ lọc Bloom, chạy tay trên mảng 11 bit, chứng minh bộ lọc không loại nhầm, rồi tính xác suất cho qua nhầm.

- $S$ lớn cỡ nào, vì sao chỉ có 8 bit, $m$ và $n$ bằng bao nhiêu: **không rút ra được từ trang chiếu** (`s04-00`, `s04-01`). Em phải nhớ lại `s01-13`, cách khoảng 30 trang và 50 phút.
- Lead của `s04-00` nói "Bit 0 là bằng chứng vắng mặt" trước khi em biết bit nào và mảng nào. Câu này nêu kết luận trước câu hỏi.

### 2. Từng phương pháp

**a) Lập luận đếm (`s04-01`)**
- *Ý tưởng:* số tập $S$ nhiều hơn số trạng thái $n$ bit, nên phải có câu trả lời sai.
- *Từng bước:* đếm số tập $S$, đếm số trạng thái ($2^n$), thấy số tập lớn hơn, rồi kết luận "có truy vấn bị trả lời sai".
- Bước giữa "hai tập khác nhau phải chung một trạng thái, nên với một $y$ thuộc tập này mà không thuộc tập kia, câu trả lời sai ở một trong hai tập": **không rút ra được từ trang chiếu** (`s04-01`). Số tập $S$ cụ thể (khoảng $2^{1{,}3\cdot10^{11}}$ so với $2^{8\cdot10^9}$) cũng không có trên trang.
- *Vì sao chọn sai phía "cho qua":* đọc H10, em thấy thư được cho qua còn qua bước tra đĩa, nên đĩa sửa được lỗi. Thư bị loại thì không ai kiểm lại. Ý này rút ra được, dù chữ "thư hợp lệ bị mất" không có trên trang.

**b) Bộ lọc một hàm băm**
- Bảng mạch ghi "ý tưởng một rồi $k$ hàm băm", nhưng trên mặt trang **không có** bước này (`s04-02`). Lập luận "$10^9$ khóa đặt tối đa $1/8$ số bit, nên khóa lạ lọt không quá $1/8$" đã bị chuyển xuống ghi chú diễn giả. Vì vậy "tại sao cần $k$ bit thay cho 1 bit": **không rút ra được từ trang chiếu** (`s04-02`).

**c) Bộ lọc Bloom: XÂY-BLOOM và KIỂM-TRA-BLOOM (`s04-02`, `s04-04`–`s04-06`)**
- *Ý tưởng:* mỗi khóa của $S$ bật $k$ bit trong mảng. Khóa hỏi đọc $k$ bit của nó, gặp một bit 0 thì chắc chắn vắng mặt.
- *Xây:* đặt cả mảng về 0. Với mỗi khóa, băm ra $k$ vị trí và đặt từng vị trí thành 1. Bit đã là 1 thì giữ nguyên.
- *Kiểm tra:* lần lượt băm ra vị trí, đọc bit. Gặp bit 0 thì trả "loại" ngay. Đọc đủ $k$ bit đều là 1 thì "cho qua".
- *Vì sao giải được bài toán:* mọi khóa của $S$ đã bật đủ bit của mình, nên khóa thuộc $S$ không bao giờ gặp bit 0. Em ghép được ý này từ lead và định nghĩa, nhưng không có câu nào nói thẳng như vậy.
- *Khác cách trước:* cách trước là tra đĩa cho mỗi thư (H10). Bloom chỉ đọc vài bit trong bộ nhớ. So sánh với chỉ mục băm của Bài 01 ("thùng là một bit, không lưu khóa") chỉ nằm ở mục "Việc của sinh viên": **không rút ra được từ trang chiếu** (`s04-02`).
- *Chạy tay:*
  - Câu "$h_1$, $h_2$: chữ số nhị phân ở vị trí lẻ, chẵn; lấy dư cho 11" không cho em biết đánh số từ đâu và ghép các chữ số thế nào. Vì vậy tự tính $h_1(25)=5$: **không rút ra được từ trang chiếu** (`s04-05`). Em chỉ chép được kết quả "(5, 2)" trên nhãn hình.
  - Vì sao 29 lọt dù không thuộc $S$: bit 7 do 159 và 585 đặt, bit 2 do 25 đặt. Ý này là khẳng định của H12 trong kế hoạch hình, nhưng **không có trên mặt trang `s04-06`**. Em chỉ dò ra được nếu lật lại các lớp của `s04-05`.
  - Câu hỏi "loại, đúng hay dương giả?" trộn quyết định của bộ lọc với việc đánh giá đúng sai, nên em không rõ phải chọn giữa những gì (`s04-06`).
  - Việc ở `s04-03` ("đặt khóa 29 và 118 vào ô bảng 2×2") không làm được lúc đó, vì kết quả của 29 phải đến `s04-06` mới có.

**d) Mô hình phi tiêu và ba mức xác suất (`s04-09`–`s04-11`)**
- *Ý tưởng:* coi mỗi giá trị băm như một phi tiêu ném đều vào $n$ bia, để tính tỷ lệ bit 1 và xác suất một khóa lạ lọt.
- Câu nối "khóa lạ lọt khi cả $k$ lần đọc đều trúng bit 1, nên cần biết tỷ lệ bit 1" để giải thích vì sao lúc này cần xác suất: **không rút ra được từ trang chiếu** (`s04-09`).
- Vì sao có ba mức và mỗi mức dùng làm gì: chỉ đến dòng cuối `s04-11` em mới biết $p(k)$ "đủ để định cỡ". Còn vì sao xác suất thật lại lớn hơn $q^k$: **không rút ra được trực quan từ trang chiếu** (`s04-10`). Dòng "Mảng đầy lọt nhiều hơn" không giải thích chiều của bất đẳng thức.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Thiếu gì |
|---|---|---|
| Số tập $S$ vượt $2^n$ (`s04-01`) | $2^n$ là số mảng $n$ bit khác nhau | Không có số tập $S$, không có bước "hai tập chung trạng thái" |
| Bảng chi phí (`s04-07`) | Khởi tạo ghi $n$ bit. Mỗi khóa trong $m$ khóa băm $k$ lần và đặt $k$ bit. Kiểm tra đọc tối đa $k$ bit | Không có trường hợp tốt nhất (dừng ở bit đầu tiên) |
| $\Pr[B[c]=0]=(1-1/n)^{km}$ (`s04-09`) | (1) là xác suất một phi tiêu tránh bia $c$. (2) là số phi tiêu. Các phi tiêu độc lập nên nhân lại: bit $c$ còn 0 khi mọi phi tiêu đều tránh nó. $q$ là phần bù, tức tỷ lệ bit 1 kỳ vọng | $\mathbb E[X]=nq\approx4{,}79$, con số mà việc của sinh viên đòi so sánh: **không có trên trang** |
| $p(k)\le q^k\le p_{FP}=\mathbb E[(X/n)^k]$ (`s04-10`) | (2): coi $k$ bit độc lập, mỗi bit là 1 với xác suất $q$ | (3): $X/n$ là xác suất một lần đọc trúng bit 1, mũ $k$ là trúng cả $k$ lần, kỳ vọng là trung bình trên các mảng. Ý này chỉ có ở `s04-11` bước 1, nên **không rút ra được tại `s04-10`**. (1): "xấp xỉ" của cái gì, $e^{-km/n}$ từ đâu ra, đến `s04-11` bước 3 mới có. Em kiểm được $0{,}4355^2\approx0{,}1897$ nhưng **không kiểm được $0{,}1951$** |
| Hai cận $0{,}021577\le p_{FP}\le0{,}021611$ (`s04-11`) | Cận dưới là $p(k)$; khoảng cách giữa hai cận rất nhỏ | Công thức cận trên không có trên trang. $k=6$ từ đâu ra (mạch 5 mới chọn). "$3\cdot10^{-5}$" chính là $k/(2\sqrt n)$ nhưng trang không nói |

**Kết luận của phần kể lại:** em kể lại được cơ chế xây và kiểm tra. Em không kể lại được trọn vẹn ý đồ (thiếu phần nhắc bài toán), lý do dùng $k$ bit, cách băm trong ví dụ, nguồn gốc của dương giả, và ý nghĩa của ba mức xác suất.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-13`–`s01-15`) | **Đúng quy tắc**: ứng dụng nêu một lần ở mạch 1, mạch 4 không lặp. H10 nói về vai trò bộ lọc nhưng dùng để lập luận, không nêu tên hệ thống, nên không tính là lặp ứng dụng. Có điều mạch 4 không nhắc lại bài toán và ví dụ, mà khoảng cách tới mạch 1 là khoảng 30 trang. |
| 4. Tính chất, có chứng minh | `s04-01` | Vị trí đúng. **Lệch 1:** hình H10 dùng "có bit 0 / mọi bit 1", "k bit", tức cơ chế của bước 5, nên lộ ý tưởng trước. **Lệch 2:** chứng minh thiếu bước "hai tập chung trạng thái". |
| (tiếp) Gọi tên hai loại lỗi | `s04-03` | **Lệch thứ tự:** "chọn phía sai" là ngôn ngữ của bước 4, nhưng dương giả và âm giả được gọi tên sau định nghĩa Bloom. |
| 5. Ý tưởng | `s04-02` | **Lệch:** bỏ bước ý tưởng một hàm băm, mâu thuẫn với bảng mạch ("ý tưởng một rồi $k$ hàm băm"). Ý tưởng nhảy thẳng tới $k$ bit, không có bước tiến hóa. |
| 6. Mã giả và chạy tay | `s04-04`, `s04-05`, `s04-06` | Đạt: hàm con có tên và được gọi lại (BĂM-K, ĐẶT-BIT, ĐỌC-BIT); chạy tay ngay sau mã giả; hiện dần theo lượt bấm. Lỗi nhỏ: BĂM-K thiếu chữ "lần lượt", trong khi cận "$\le k$ phép băm" và việc dừng sớm dựa vào đó. |
| 7. Cài đặt | `s04-07` | Không có đoạn mã (đạt). Mục đích ghi "hai điểm cài đặt" nhưng mặt trang chỉ có một. |
| 8. Đánh giá | `s04-07`–`s04-11` | **Lệch 1:** chi phí (`s04-07`) đứng trước bất biến và tính đúng (`s04-08`). **Lệch 2:** không có dòng "Bất biến:" (bit chỉ đổi từ 0 sang 1). **Lệch 3:** thiếu tốt nhất / xấu nhất / trung bình của phép kiểm tra. Phần xác suất dương giả là đánh giá độ chính xác, đặt đúng chỗ. |
| 9. Cải tiến | mạch 5 | Bảng mạch chuyển sang mạch 5 theo vòng rút gọn, chấp nhận được. Nhưng mạch 4 không có câu chuyển tiếp trên mặt trang (so sánh $k=1$ với $k=2$). `s04-11` lại dùng $k=6$ của mạch 5 trước khi mạch 5 chọn ra con số này. |
| 10. Bài tập cuối mạch | `s04-12` | Vị trí đúng. Lời giải (b) bỏ khóa 29 dù đề có hỏi. |

---

## Đề xuất theo trang

Ưu tiên theo những chỗ "không rút ra được" ở trên. Không đề xuất thêm trang nào.

### `lec08-s04-00`
- Đổi lead thành câu nhắc lại bài toán (trang tiêu đề không tính số đếm): "Thư đến: địa chỉ gửi có trong $S$ ($10^9$ địa chỉ) không, khi bộ nhớ chỉ đủ 8 bit mỗi địa chỉ?"
- Đưa câu "Bit 0 là bằng chứng vắng mặt" xuống `s04-02`, nơi có hình để giải thích nó.

### `lec08-s04-01` (sửa trước hết)
- **Thêm công thức hiển thị** (không tính số đếm): $\binom{N}{m}\ge(N/m)^m\approx2^{1{,}3\cdot10^{11}}\gg2^{n}=2^{8\cdot10^9}$, với $N=2^{160}$.
- **Thay dòng "Đếm:"** bằng: "Hai tập $S\ne S'$ chung một trạng thái: với $y\in S\setminus S'$, một trong hai câu trả lời sai." Khoảng 15 token; cộng dòng "Loại phải luôn đúng…" là khoảng 23, dưới trần 30.
- **Vẽ lại H10 cho khỏi lộ cơ chế.** Thành phần:
  - ô "địa chỉ y" đi vào hộp "bộ lọc (1 GB)";
  - nhánh trái "loại" dừng luôn, nhãn đỏ nét đứt "y ∈ S: mất thư";
  - nhánh phải "cho qua" đi vào hộp "tra đĩa", nhãn "đĩa sửa sai".
  - Bỏ hẳn "có bit 0", "mọi bit 1", "k bit". Tổng 7 nhãn, mỗi nhãn ≤ 5 âm tiết.

### `lec08-s04-03`
- **Chuyển lên ngay sau `s04-01`** (trước `s04-02`). Không tốn thêm trang. Phải cập nhật trang xuất hiện đầu tiên của "false positive / false negative" trong bảng thuật ngữ.
- Thêm cột "ai sửa": âm giả — "không ai: thư mất"; dương giả — "tra đĩa".
- Đổi việc của sinh viên thành câu làm được tại chỗ: "Trên H10, loại lỗi nào không có bước sửa?"

### `lec08-s04-02`
- Đưa ý một hàm băm trở lại mặt trang, viết ngắn: "$k=1$: $\le1/8$ số bit là 1, khóa lạ lọt $\le1/8$." Khoảng 9 token.
- Để giữ trần 30, chuyển khẳng định của hình lên tiêu đề, ví dụ: "Bit 0 chứng minh vắng mặt; $k$ bit chắn chặt hơn" (11 âm tiết). Nếu NT16 bắt buộc tiêu đề phải là cụm danh từ thì dùng: "Bộ lọc Bloom: khóa lạ chỉ lọt khi cả $k$ bit là 1".
- **Vẽ lại H20 với hai khóa** $v_1, v_2\in S$, mỗi khóa một kiểu gạch nền:
  - $y_1$ đọc các bit, có một bit 0: nhãn "y₁: có bit 0" và "loại";
  - $y_2\notin S$ đọc các bit, một phần do $v_1$ đặt và một phần do $v_2$ đặt: nhãn "y₂: đều là 1", "cho qua", "dương giả".
  - Bỏ nhãn $h_1..h_k$ trên mũi tên. Tổng 7 nhãn.
  - Hình hiện tại chỉ có một khóa nên không cho thấy dương giả sinh ra từ đâu. Đây là hình quan trọng nhất của mạch.

### `lec08-s04-04`
- Sửa dòng BĂM-K thành `BĂM-K(v): trả lần lượt h₁(v), …, hₖ(v)`, đúng như ghi chú, để giải thích được việc dừng sớm.

### `lec08-s04-05`
- **H11 lớp 0** thêm dải "cách băm" (cho sinh viên tự tính trước lượt 1):
  - hàng chữ số `1 1 0 0 1` của 25;
  - dưới mỗi chữ số là số vị trí 5 4 3 2 1;
  - vị trí lẻ nền nhạt nhãn "lẻ", vị trí chẵn viền nhãn "chẵn".
- **Lớp 1** hiện "lẻ: 101₂ = 5", "chẵn: 10₂ = 2".
- **Lớp 2** ghi "1011₂ = 11 → 0" để thấy bước lấy dư cho 11.
- Mỗi bit 1 tô theo kiểu gạch của khóa đã đặt nó, kèm chú giải ba khóa. Bit 7 chia đôi giữa 159 và 585.
- Kiểu gạch này dùng lại ở H12 và ở `s04-12`, thành sợi dây hình ảnh xuyên suốt mạch.

### `lec08-s04-06`
- **Đưa khẳng định của H12 lên mặt trang.** Hiện nó chỉ có trong kế hoạch hình. Gộp vào lời giải: "**Lời giải:** 29 cho qua, $29\notin S$: dương giả; bit 7 của 159, bit 2 của 25."
- Sửa câu hỏi: "**Câu hỏi:** 29 đọc bit 7 và 2: bộ lọc trả gì; đúng hay dương giả?"
- H12 lớp 0 thêm cột "∈ S?" với "không / không / có" (đáp án đúng của Ví dụ 08.4), để sinh viên đối chiếu từng hàng.

### `lec08-s04-07`
- Đặt "Lưu ý" lên trước bảng chi phí. Thêm lưu ý thứ hai mà mục đích đã hứa: "**Lưu ý:** BĂM-K trả lần lượt; gặp bit 0 thì không băm tiếp."
- Tách hàng "kiểm tra" trong bảng thành hai hàng:
  - tốt nhất: 1 phép băm, 1 phép đọc (bit đầu tiên là 0);
  - xấu nhất: $k$ phép băm, $k$ phép đọc ($y\in S$ hoặc dương giả).
- Đổi việc của sinh viên sang $k=2$ thay cho $k=6$ (con số $k=6$ thuộc mạch 5).
- **Hai việc nằm ngoài ghi chú, cần bổ sung vào ghi chú trước (P1):**
  - Trường hợp trung bình với $y\notin S$: khoảng $1+q+\dots+q^{k-1}$ phép đọc. Với mảng 11 bit, $k=2$, là khoảng 1,44.
  - Mã trong ghi chú dùng `[0]*n`, tức một danh sách số nguyên, nên không đạt "bộ nhớ $n$ bit". Điểm cài đặt "nén 8 bit một byte" nên có trên trang hoặc trong ghi chú diễn giả.

### `lec08-s04-08`
- Đánh số đủ bốn giả thiết như ghi chú: (1) không xóa bit; (2) cùng hàm, cùng mảng; (3) hàm tất định; (4) xây xong trước truy vấn. Trang hiện ghép (2) với (3) và bỏ mất "cùng mảng", trong khi việc của sinh viên lại đòi ghép từng giả thiết với một bước chứng minh.
- Gắn tag "theo (4)", "theo (1)", "theo (2), (3)" vào bước chứng minh.
- Thêm "**Bất biến:** bit đã là 1 giữ là 1." Dòng này bù cho lệch 2 của bước 8.
- Trang đang ở 47/50. Để có chỗ, rút gọn hai bước chứng minh và đo lại.

### `lec08-s04-09`
- Tiêu đề dạng câu hỏi để nêu động cơ: "Mô hình phi tiêu: bao nhiêu bit thành 1?"
- Thêm vào dòng thay số (công thức hiển thị, không tính số đếm): $\mathbb E[X]=n\tB q\approx11\cdot0{,}4355\approx4{,}79$. Việc của sinh viên cần đúng con số này.

### `lec08-s04-10` (sửa trước hết: thêm hình, không thêm trang)
Thêm hình mới **H14′** thay cho H14 đã bỏ. Hình cho thấy *vì sao* có thứ tự ba mức, không chỉ liệt kê ba mức.

- **Trục:** trục ngang "X: số bit 1" từ 2 đến 7; trục dọc "lọt: (X/11)²" từ 0 đến 0,32.
- **Đường cong:** lồi, $z=(X/11)^2$.
- **Bốn chấm trên đường cong**, cỡ chấm tỷ lệ với xác suất của từng $X$ (6 phi tiêu vào 11 bia, tính bằng $\binom{11}{j}S(6,j)\,j!/11^6$):

  | $X$ | Xác suất $\Pr[X]$ | $(X/11)^2$ |
  |---|---|---|
  | 3 | 5,0% | 0,074 |
  | 4 | 29,1% | 0,132 |
  | 5 | 46,9% | 0,207 |
  | 6 | 18,8% | 0,298 |

  Phần còn lại, $X\le2$, chỉ khoảng 0,2%.
- **Vạch đứng** nét đứt tại $\mathbb E[X]\approx4{,}79$, cắt đường cong ở $q^2\approx0{,}190$.
- **Vạch ngang** tại $p_{FP}\approx0{,}195$, chính là trung bình có trọng số của các chấm.
- Chấm $X=5$ viền đậm: mảng thật của ví dụ.
- **Nhãn** (7): "X = 3: 5%", "X = 4: 29%", "X = 5: 47%", "X = 6: 19%", "q² ≈ 0,190", "p_FP ≈ 0,195", "mảng ví dụ".
- **Khẳng định trên trang:** "**Trực quan.** Mảng nhiều bit 1 kéo trung bình lên trên $q^2$."
- **Hạ số chữ xuống trần 30:** chuyển "khi $k=1$, $q=p_{FP}$" xuống ghi chú diễn giả; rút gọn giả thiết thành "phi tiêu; $k$ vị trí của $y$ đều, độc lập".
- Tôi đã kiểm: $\mathbb E[X^2]=41\,817\,391/1\,771\,561\approx23{,}6048$, khớp Ví dụ 08.16. Bảng phân bố của $X$ cần ghi vào mục 9 của storyboard (hoặc vào ghi chú) cho đúng P1.

### `lec08-s04-11`
- Bước 1 rút gọn thành "như hình trang trước", vì hình đã chở ý này.
- Thêm công thức cận trên hiển thị: $p_{FP}\le\bigl(1-e^{-km/(n-1)}\bigr)^k+\dfrac{k}{2\sqrt n}$.
- Bước 4 viết lại: "*Cận trên:* $X$ ít lệch khỏi $nq$ ($\operatorname{Var}X\le n/4$), nên $p_{FP}$ vượt $q^k$ không quá $k/(2\sqrt n)$."
- **Thay $k=6$ bằng $k=2$** (Ví dụ 08.15): $0{,}048929\le p_{FP}\le0{,}048941$, khoảng cách khoảng $1{,}1\cdot10^{-5}=2/(2\sqrt{8\cdot10^9})$. Thêm dòng đối chiếu $n=11$: $0{,}1768\le p_{FP}\le0{,}505$ (tôi tự tính, cần ghi vào mục 9). Hai dòng cạnh nhau cho thấy "cận trên chỉ sát khi $n$ lớn", và mạch không tham chiếu trước tới mạch 5.

### `lec08-s04-12`
- Lời giải đủ ba câu: "(a) `00100100010`. (b) 585: âm giả; 29: loại, đúng. (c) Không xóa bit: bit 7 cũng của 585."
- Nếu vượt trần 40, chuyển lý do ở (c) xuống ghi chú diễn giả, nhưng phải giữ phần 29 vì đề có hỏi.
- Lưu ý: theo NT-DSFA-16 c, trang này không được dùng fragment, nên lời giải hiện cùng lúc với đề. Đây là rủi ro sư phạm, không phải lỗi của storyboard.

---

## Ngân sách trang (NT-DSFA-16)

- Không đề xuất thêm trang. Mạch 4 giữ 13 trang, phần giảng giữ 72.
- `s04-03` chỉ đổi chỗ.
- H14′ đặt trên `s04-10`, nên trang này đổi trần từ 40 sang 30 và phải rút chữ như trên. Số hình của mạch tăng từ 5 lên 6.
- **Phương án thay thế**, nếu tác giả muốn H14′ có trang riêng: gộp `s04-03` vào `s04-01` (bảng 2×2 thay cho H10, trang thành trang chữ trần 40, phải rút dòng "Đếm:"), dùng trang được giải phóng cho H14′. Phương án này mất hình vai trò hệ thống H10, nên tôi không khuyên dùng.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

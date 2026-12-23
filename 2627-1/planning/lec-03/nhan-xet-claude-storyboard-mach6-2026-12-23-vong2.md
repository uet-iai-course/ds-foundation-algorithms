# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 6 "Tổng kết", Bài 03 (PageRank), bản sau chỉnh sửa

Mã trang viết tắt: `s06-01` là `lec03-s06-01`. Mạch 6 có đúng một hình dự kiến, `mot-ty-trang-slide.svg` ở `s06-03`.

---

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" của `s06-00` … `s06-07` và hình ở `s06-03`.*

### 1. Ý đồ của phần này

"Câu hỏi là chấm điểm và tính điểm cho một tỷ trang (`s06-03`). Phần chấm điểm đi từ phép lặp lũy thừa, qua bù nút cụt, tới PageRank có điểm cố định duy nhất và sai số giảm theo $2\beta^t$ (`s06-01`). Phần tính đi từ một vòng MapReduce, qua $k^2$ khối, tới hàng khối. Hàng khối cho mỗi tác vụ $3{,}3\cdot10^9$ byte, dưới vạch bộ nhớ, và cần 118 vòng, tổng $1{,}4\cdot10^{12}$ byte (`s06-02`, hình `s06-03`)."

So với lần trước, sinh viên đã kể được hướng đi "từ đâu tới đâu", vì hai bảng giờ xếp theo bài toán và có đủ các hàng. Còn ba chỗ hở:

- **Chấm điểm theo cái gì, và vì sao một máy không đủ:** không rút ra được từ trang chiếu (`s06-03`). Câu "chấm, tính điểm một tỷ trang thế nào?" mất hai vế của câu hỏi trung tâm: "chỉ từ liên kết" và "khi một máy không giữ nổi". Hình có thanh MapReduce vượt vạch, nên vế thứ hai đoán được. Vế thứ nhất thì không.
- **Điểm PageRank nghĩa là gì** (tỉ lệ thời gian người lướt ở trang): không rút ra được từ trang chiếu (`s06-01`, `s06-03`).
- **Vì sao chọn $k=5$:** không rút ra được từ trang chiếu (`s06-03`). Hình có năm thanh dưới vạch, nhưng không có phép tính $k\ge4{,}1$.

### 2. Từng phương pháp

| Phương pháp | Sinh viên kể được | Không rút ra được từ trang chiếu |
|---|---|---|
| Vòng chia điểm | Tổng điểm giữ nguyên nếu mọi trang có liên kết ra (`s06-01`, bảng kết quả, hàng 1). | Mỗi trang **chia đều** điểm cho các trang nó trỏ tới; $M_0$ là gì (`s06-01`). |
| Phép lặp lũy thừa | Có ngưỡng $\tau$, trần $K$; $2n+m$ phép toán mỗi vòng; hỏng khi có nút cụt, bẫy, chu kỳ (`s06-01`). | Các bước lặp làm gì; hỏng **ra sao** (rò về 0, bẫy hút hết, dao động) (`s06-01`). |
| Bù nút cụt | Sửa được tổng 1; bẫy, chu kỳ còn hỏng; $4n+m$ (`s06-01`). | Cách bù: điểm nút cụt chia đều cho $n$ trang (`s06-01`). `s06-06` câu 1 chỉ gợi tên "phần bù". |
| PageRank | Điểm cố định duy nhất khi $0<\beta<1$, sai số $\le2\beta^t$, dừng an toàn theo $\tau$ (`s06-01`). | Ý tưởng "xác suất $1-\beta$ nhảy tới trang bất kỳ"; vì sao điều đó chữa bẫy và dao động; giới hạn "bẫy vẫn giữ 64%" (`s06-01`). |
| Một vòng MapReduce | Map phát $(i,0)$ và $(i,r_j/d_j)$; Reduce trả $\beta z+c$; cần cặp khởi tạo và bậc toàn cục (`s06-02`). **Đây là hàng kể được tốt nhất.** | Combine (nguồn của số $16n$); $\phi$ là gì; $q$ là gì (`s06-02`). |
| $k^2$ khối | Bộ nhớ chia $k$; $H$ từ $12n$ tới $12kn$ (`s06-02`). | Khối là gì, một tác vụ giữ gì; cái giá "đọc $r$ $k$ lần" (`s06-02`). Cái giá này chỉ có ở dòng kết luận `s06-05`, trên bốn trang. |
| Hàng khối | Bộ nhớ như $k^2$ khối, $H=12n$ (`s06-02`); $k=5$ thì năm thanh dưới vạch (`s06-03`). | Một tác vụ cộng xong cả một hàng khối nên mỗi trang chỉ gửi một cặp; **cái giá: chỉ $k$ tác vụ thay cho $k^2$** (`s06-02`). Không có cái giá này, sinh viên kết luận hàng khối hơn $k^2$ khối về mọi mặt. |

### 3. Từng công thức

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $\sum_i(M_0r)_i=\sum_jr_j$ (`s06-01`) | Một vòng không làm mất điểm. | $M_0$ là gì. |
| $F(r)=\beta\bar Mr+(1-\beta)u$ (`s06-01`) | Hai phần có trọng số $\beta$ và $1-\beta$. | $\bar M$, $u$, và mỗi phần ứng với hành vi nào của người lướt. |
| sai số $\le2\beta^t$ (`s06-01`), "118 vòng" (`s06-03`) | Mỗi vòng sai số nhân với $\beta$. Có $\beta=0{,}85$ và $10^{-8}$ thì tự kiểm được 118. | Số 2 đo gì (khoảng cách $\ell_1$ lớn nhất giữa hai phân phối). |
| $\lVert r^{t+1}-r^*\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$, $\tau\le(1-\beta)\varepsilon/\beta$ (`s06-01`) | Thay $\Delta_t\le\tau$ vào thì được sai số $\le\varepsilon$. | $\Delta_t$ đo gì (độ thay đổi giữa hai vòng, đo được khi chạy). |
| $16n+B_{\text{buf}}$, $16n/k+B_{\text{buf}}$ (`s06-02`) | Chia $k$ thì bộ nhớ chia $k$. | $16n$ là hai véc-tơ, 8 byte mỗi số; $B_{\text{buf}}$ là bộ đệm. |
| $H=12q$, $12n\le H\le12kn$ (`s06-02`) | $H$ là "byte vào Reduce" (`s06-00`, dòng khóa). | 12 byte mỗi cặp; $q$ là số cặp; vì sao cận trên là $k$ lần. |
| $I=S_{\text{blocks}}+32k$, $H\le12\min(4k,12)$ (`s06-04`) | $32k=8n\cdot k$, suy ra được từ dòng kết luận `s06-05`. | $R$, $S_{\text{blocks}}$, $I$ là gì; số 12 trong $\min$ là $n+m$. |
| $1{,}4\cdot10^{12}$ (`s06-03`) | Bằng $118\times1{,}2\cdot10^{10}$, nhân từ nhãn hình. | — |

**Kết luận phần kể lại.** Bản này kể được *hướng đi* và *các con số*. Sinh viên chưa kể được *ý tưởng một câu* của bù nút cụt, bước dịch chuyển, $k^2$ khối và hàng khối. Sinh viên cũng chưa kể được *cái giá* của hai cách chia khối. Cần sửa trước, theo thứ tự:

1. `s06-02`: thêm "một tác vụ làm gì" và "đổi lại".
2. `s06-01`: thêm "làm gì mỗi vòng".
3. `s06-03`: hình có lớp cho phần chấm điểm và số vòng; câu hỏi đủ hai vế.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất (trang) | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Chia lại hai bảng theo bài toán (`s06-01`, `s06-02`) | **Đã làm, tốt** | Mỗi trang là một bài toán, đọc từ trên xuống đúng thứ tự thuật toán chính rồi cải tiến. Vẫn giữ hai bảng kết quả và thuật toán theo P4. |
| 2 | Thêm hàng $k^2$ khối, tách bù nút cụt thành hàng riêng | **Đã làm, tốt** | Cận $12n\le H\le12kn$ đúng (mỗi trang có ít nhất cặp khởi tạo). Đây là một dạng "tốt nhất – xấu nhất". |
| 3 | Bỏ "MĐ 03.4(c)", "TL 03.21" | **Đã làm, tốt** | Thay bằng công thức và câu "Map phát …; Reduce trả $\beta z+c$". Rất có ích. |
| 4 | Cột "Còn hỏng / Đổi lại" | **Làm một phần** | `s06-01` nhét "hỏng: …" vào cột "Bảo đảm" (lạ tên cột, nhưng có thông tin). `s06-02` không có gì: thiếu "$16n>B_{\max}$", "đọc $r$ $k$ lần", "chỉ $k$ tác vụ". |
| 5 | Cột "Làm gì", bỏ cột "Đầu vào" | **Chưa làm** | Cột "Đầu vào" ($G,\tau,K$; "$k^2$ khối, $r_b$") vẫn chiếm chỗ mà không giúp kể lại. |
| 6 | Điều kiện $\tau$ không đặt ở cột giả thiết | **Chưa làm, lại thêm lặp** | $\tau\le(1-\beta)\varepsilon/\beta$ xuất hiện hai lần trên `s06-01`: ở bảng kết quả và ở cột "Bảo đảm" của hàng PageRank. |
| 7 | Viết $\phi$ bằng chữ; thêm $B_{\max}$ vào "Mô hình" (`s06-02`) | **Chưa làm** | Trên cùng một hàng, cột giả thiết ghi "$\phi$ chỉ ở Reduce", cột công thức ghi "$\beta z+c$". $\phi$ không được định nghĩa ở mạch 6. |
| 8 | Ghi rõ chữ câu hỏi, bỏ phương án dự phòng (`s06-03`) | **Đã làm, cách viết chưa tốt** | "chấm, tính điểm một tỷ trang thế nào?" gãy cú pháp và mất "chỉ từ liên kết". |
| 9 | Dòng 1 thêm nghĩa trực quan; dòng 2 nêu cả "mọi đồ thị" lẫn "dừng theo $\tau$ sớm hơn" (`s06-03`) | **Chưa làm** | Trang ở 29/30 nên không thêm chữ được. Phải chuyển sang hình (xem đề xuất). |
| 10 | Dòng 3 thêm tổng byte (`s06-03`) | **Đã làm, đúng** | $118\cdot1{,}2\cdot10^{10}\approx1{,}4\cdot10^{12}$. |
| 11 | Hình `mot-ty-trang-slide.svg` ba lớp theo ba fragment (`s06-03`) | **Làm một phần** | Có hình cùng thang với `s04-10`, có nhãn $k$, $H$, "× 118 vòng". Nhưng hình chỉ một lớp, chỉ minh họa phần "tính". Dòng 1 (chấm điểm) hiện ra mà hình đã lộ hết số byte. Thiếu "$k\ge4{,}1$". |
| 12 | Đề bài tập: nối $k=2$ với Ví dụ 03.15, gợi ý tổng quát, thay "so với các mệnh đề" (`s06-04`) | **Từ chối** (giữ như `exercises.md`, #74) | Lý do giữ nguyên đề là hợp lý. Nhưng có thể thêm một dòng ngoài đề mà không sửa đề (xem đề xuất). |
| 13 | Sửa câu sai về $I$ (`s06-05`) | **Đã sửa, đúng** | "đọc $r$ thêm $8n$ mỗi đơn vị $k$" khớp: $8kn$ = 32, 64, 128. Nhưng câu mới bỏ mất ý chính của bài: $H$ của $k^2$ khối tăng 48 → 96 → 144. |
| 14 | Hình lưới $k=1,2,4$ (`s06-05`) | **Từ chối, không nêu lý do** | Trang ở 26/40. Có hình thì trần 30, vẫn vừa. Đây là hình đáng có nhất của mạch. |
| 15 | Fragment từng hàng (`s06-05`); sửa câu phạm vi fragment ở đầu mạch | **Đã làm** | Câu đầu mạch đã ghi đủ ba trang có fragment. |
| 16 | Đổi câu 3 tự kiểm tra (`s06-06`) | **Làm một phần, chấp nhận được** | Câu 3 giờ ôn mạch 3 (đáp án 138 vòng), hết trùng `s06-03`. Phần tổng $H$ bị bỏ vì trần 40. |
| 17 | Câu ôn cho mạch 2 | **Chưa làm** | Vẫn không có câu nào hỏi phép lặp hỏng ra sao. |
| 18 | Lead `s06-00` nói cả hai phần | **Đã làm** | Viết số bằng chữ ("một trăm mười tám vòng") lệch với mọi trang khác. Nên viết "118 vòng". |
| 19 | Số đo được (21 vòng; dừng theo $\tau$ sớm hơn 118), cái giá của hàng khối | **Chưa làm** | Xem mục trình tự, bước 8. |
| 20 | `s06-07` | **Đã làm thêm** | Bảng đủ 03.1–03.12, hai liên kết, Google Search Central. Tốt. |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không phải đi đủ mười bước. Nó phải phản ánh đúng chuỗi *bài toán → thuật toán chính → đánh giá → hạn chế → cải tiến* của mạch 2–5 và có bài tập cuối mạch.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Bước 5 (ý tưởng) vắng trong bảng tổng kết.** Không thuật toán nào có ý tưởng một câu. Riêng một vòng MapReduce có câu "Map phát …; Reduce trả …" ở bảng kết quả. | `s06-01`, `s06-02` | lớn |
| 2 | **Bước 9 (hạn chế dẫn tới cải tiến) chỉ có ở bài toán xếp hạng.** Bài toán tính một vòng không có dòng nào nói vì sao bỏ MapReduce ($16n>B_{\max}$), vì sao bỏ $k^2$ khối ($H$ tới $k$ lần), và hàng khối trả giá gì. | `s06-02` | lớn |
| 3 | **Bước 8 (đánh giá) thiếu cái giá thời gian và đầu vào Map.** Ghi chú (Tóm tắt chương) nói rõ chia khối "đọc véc-tơ $k$ lần", hàng khối "ít tác vụ hơn". Bảng `s06-02` không có $I$ và không có số tác vụ. Cột "Chi phí một vòng" thực ra là bộ nhớ một tác vụ cộng $H$: tên cột sai nghĩa so với cùng cột ở `s06-01` (phép toán). | `s06-02` | vừa |
| 4 | **Bước 8, trường hợp thực tế:** chỉ có cận xấu nhất 118 vòng. Thiếu "dừng theo $\tau\approx1{,}76\cdot10^{-9}$ thường sớm hơn". Bốn trang dừng sau 21 vòng so với cận 86. | `s06-03` | vừa |
| 5 | **Bước 8, bất biến:** "giữ tổng 1" có mặt nhưng không gọi là bất biến. Bất biến của cách chia khối ("mỗi cạnh nằm trong đúng một khối") vắng; nó là lý do "bậc toàn cục" đứng ở cột giả thiết. Giả thiết "$\delta$ tính trước" cũng vắng. | `s06-01`, `s06-02` | nhỏ |
| 6 | **Thứ tự trên `s06-03`:** fragment hiện "chấm điểm → số vòng → byte", nhưng hình hiện đủ ngay từ đầu, chỉ về byte. Hình đi trước lời. | `s06-03` | vừa |
| 7 | **Bước 10 (bài tập):** có, với lời giải. Bài chỉ ôn mạch 5. `s06-06` ôn mạch 3 và 4. Mạch 2 không có câu ôn nào. | `s06-04`–`s06-06` | nhỏ |
| 8 | Ứng dụng không nêu lại; $\beta=0{,}85$ không kèm tên hệ thống: **đạt**. Không có đoạn mã, không có mã giả mới: **đạt**. | — | đạt |
| 9 | Hạn chế cuối của PageRank (dịch chuyển dùng phân phối đều $u$; bẫy vẫn giữ 64%) không có mặt, nên dòng "Bài 04: PageRank theo chủ đề." không có lý do. | `s06-01`, `s06-07` | nhỏ |

---

## Đề xuất theo trang

### `s06-02`: đổi cột để sinh viên kể được "một tác vụ làm gì" và "đổi lại gì" (ưu tiên 1)

Giữ bảng kết quả (đạt). Bảng thuật toán bỏ cột "Đầu vào", đổi tên cột chi phí, thêm hai cột:

`Thuật toán | Một tác vụ làm gì | Bộ nhớ tác vụ; $H$ | Đổi lại`

- một vòng MapReduce | gửi phần điểm theo cạnh, Combine cộng | $16n+B_{\text{buf}}$; $H=12q$ | $16n$ vượt $B_{\max}$
- $k^2$ khối | giữ một đoạn nguồn, một đoạn đích | $16n/k+B_{\text{buf}}$; $12n\le H\le12kn$ | đọc $r$ $k$ lần
- hàng khối | cộng xong một hàng khối | $16n/k+B_{\text{buf}}$; $H=12n$ | đọc $r$ $k$ lần; chỉ $k$ tác vụ

Các thay đổi đi kèm:

- Dòng "Mô hình:" thêm "giả sử $B_{\max}=4\cdot10^9$".
- Thay "$\phi$ chỉ ở Reduce" bằng "$\beta z+c$ chỉ ở Reduce". Cách viết này nối thẳng với cột công thức.
- Số đếm hiện 58/60. Bỏ cột "Đầu vào" và các ô "như trên" để lấy chỗ. Mỗi ô "làm gì" và "đổi lại" tối đa 6 từ. Người dựng trang đo lại bằng `deck_lint.py`.

### `s06-01`: thêm "làm gì mỗi vòng", bỏ chỗ lặp

Bảng thuật toán: thay cột "Đầu vào" bằng cột `Làm gì mỗi vòng` và đổi tên cột "Bảo đảm" thành `Bảo đảm; còn hỏng`:

- lặp lũy thừa | mỗi trang chia đều điểm cho đích | $\Delta=0$: điểm cố định; hỏng: rò, hút, dao động | $2n+m$
- bù nút cụt | thêm: điểm nút cụt chia đều $n$ trang | tổng 1; bẫy, chu kỳ còn hỏng | $4n+m$
- PageRank | $1-\beta$: nhảy tới trang bất kỳ | duy nhất; bẫy vẫn giữ 64% | $4n+m$

Ô "sai số $\le\varepsilon$ khi $\tau=\ldots$" bỏ, vì hàng 3 bảng kết quả đã nói. Chỗ này bù số đếm cho cột mới. Chữ "64%" nối sang dòng Bài 04 ở `s06-07`.

### `s06-03`: hình ba lớp theo ba fragment, câu hỏi đủ hai vế

- **Câu hỏi:** "một tỷ trang: chấm điểm chỉ từ liên kết thế nào, tính thế nào khi một máy không giữ nổi?"
- Để bù số đếm (29/30), ba dòng trả lời rút về khung ngắn, vì số đã nằm trên hình:
  - "Chấm: PageRank, duy nhất khi $0<\beta<1$."
  - "Số vòng: 118 cho $10^{-8}$."
  - "Tính: hàng khối, $k=5$."
- **Hình `mot-ty-trang-slide.svg` thành `figure.handrun-stack`, ba lớp**, mỗi lớp hiện cùng một dòng trả lời. Nhãn ≤ 5 âm tiết:
  - *Lớp 1 (chấm điểm):* ô nhỏ bên trái, đồ thị bốn trang theo bố cục `graph-pages.svg`. Dưới mỗi nút một thanh điểm PageRank $\beta=4/5$: A $9/28$, B, C, D cùng $19/84$. Một mũi tên đứt từ C ra ngoài, nhãn "1 − β: nhảy". Nhãn chung "tỷ lệ thời gian".
  - *Lớp 2 (số vòng):* ô giữa, thu nhỏ từ `co-l1-slide.svg`. Đường $2\cdot0{,}85^t$ trên trục log, vạch ngang $10^{-8}$, giao điểm "118". Thêm nhãn "đủ mọi đồ thị" và một chấm sớm hơn với nhãn "dừng theo τ".
  - *Lớp 3 (tính):* ô phải, như bản hiện có: năm thanh $3{,}3\cdot10^9$ dưới vạch "B_max giả sử" ở $4\cdot10^9$, thanh MapReduce $1{,}6\cdot10^{10}$ viền đứt vượt vạch. Thêm ba lưới $5\times5$ tí hon dưới chân, tô phần một tác vụ giữ: "cả ma trận", "một ô", "một hàng". Ba lưới này nối thẳng với cột "Một tác vụ làm gì" ở `s06-02`. Thêm nhãn "k ≥ 4,1", "H = 1,2·10¹⁰", "× 118 vòng", "1,4·10¹² byte".
- Phần chữ do hình mang được xóa khỏi mặt trang (NT30). Hình mỗi lớp chỉ thêm, không ẩn.

### `s06-05`: thêm hình lưới (vừa trần), sửa câu kết luận

- **Hình `luoi-k-1-2-4-slide.svg`:**
  - Ba ô vuông $4\times4$ cạnh nhau: hàng là đích A–D, cột là nguồn A–D, tám chấm là tám cạnh, vị trí như `luoi-khoi-slide.svg`.
  - Lưới chia khối lần lượt $1\times1$, $2\times2$, $4\times4$.
  - Các chấm cùng nguồn trong một khối nối bằng một ngoặc: mỗi ngoặc là một bản ghi.
  - Dưới mỗi ô ghi "R = 4 · q = 4", "R = 7 · q = 8", "R = 8 · q = 12".
  - Mỗi ô lưới hiện cùng hàng bảng của nó.
- Số đếm 26 ≤ 30 nên trang vẫn vừa trần khi có hình.
- **Câu kết luận:** "Tăng $k$: bộ nhớ chia $k$; đọc $r$ thêm $8n$ mỗi đơn vị $k$; $H$ của $k^2$ khối 48, 96, 144; hàng khối giữ 48." Câu này giữ chỗ đã sửa đúng và trả lại ý so sánh hai cách, là mục đích của bài.

### `s06-04`: không sửa đề, thêm một dòng nối

- Giữ nguyên đề và gợi ý theo `exercises.md`.
- Thêm một dòng "**Nhắc lại:** $k=2$ là bốn khối của mạch 5; $12=n+m$." (khoảng 10 từ; số đếm 47/60 còn chỗ).
- Dòng này giải quyết hai việc: thời lượng (lớp chỉ tính $k=1$ và $k=4$ trong 8 phút) và nghĩa của số 12.

### `s06-06`: câu ôn cho mạch 2

Thay câu 2 bằng câu ôn mạch 2: "Bẫy C, không dịch chuyển: điểm C sau nhiều vòng tiến về đâu?" (đáp án 1). Lý do: câu 2 hiện có (cặp khởi tạo) đã được nhắc ở cột giả thiết của `s06-02`. Nếu muốn giữ câu cặp khởi tạo, đổi câu 1 sang dạng mạch 2: "C cụt, không bù: tổng điểm sau ba vòng?" (đáp án $19/48$). Số đếm phải giữ ≤ 40.

### `s06-00`, `s06-07`

- `s06-00`: viết "118 vòng" bằng số và đếm lại âm tiết.
- `s06-07`: đổi dòng cuối thành "Bài 04: PageRank theo chủ đề, đổi phân phối dịch chuyển đều." Như vậy Bài 04 có lý do, nối với hạn chế ở `s06-01`.

---

## Số trang (trần 72, NT-DSFA-16)

| Đề xuất | Thay đổi số trang |
|---|---|
| Đổi cột `s06-01`, `s06-02` | 0 |
| Hình ba lớp `s06-03` | 0 |
| Hình lưới và câu kết luận `s06-05` | 0 |
| Dòng nhắc lại `s06-04`, đổi câu `s06-06`, sửa `s06-00` và `s06-07` | 0 |

Mạch 6 giữ **8 trang**, phần giảng giữ **70/72**. Không đề xuất thêm trang nào, nên không phải gộp hay bỏ trang.

---

## Chấm điểm

Bản sửa giải quyết tốt phần cấu trúc: hai bảng theo bài toán, đủ hàng cải tiến, công thức thay mã số, tổng byte, hình ở `s06-03`, lời giải đúng. Ba tiêu chí bị giới hạn dưới 9:

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán:** phần kể lại còn hở ở ý tưởng của bù nút cụt, bước dịch chuyển, $k^2$ khối, hàng khối, và ở câu hỏi trung tâm.
- **Liên kết ví dụ–toán:** ý 3 còn thiếu nghĩa của $\bar M$, $u$, $\Delta_t$, $16n$, $12q$, $R$.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

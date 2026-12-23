# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Bù nút cụt và bước dịch chuyển", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard — Bài 03, Mạch 3 "Bù nút cụt và bước dịch chuyển"

Tôi đã đọc `storyboard-mach.md`, `storyboard-chung.md` (mục 0–5) và §2.4, §3 của `ghi-chu.md`. Tôi đã tính lại mọi số trên mặt trang và đều khớp với ghi chú. Phần 6 có vài số mới do tôi tự tính tay để dùng cho hình đề xuất; tác giả cần chạy lại bằng gói mã trước khi đưa lên trang.

---

## 1. Kể lại như sinh viên

*(Đóng vai sinh viên học lần đầu, chỉ đọc "Mặt trang" và hình dự kiến.)*

### 1.1. Ý đồ của phần này

Em hiểu là mạch này sửa phép lặp lũy thừa của mạch 2 bằng hai cách, để đồ thị nào cũng có đúng một điểm cố định và biết trước phải chạy bao nhiêu vòng (`s03-00`). Mạch đi theo thứ tự: chia đều điểm ở nút cụt; thấy cách đó chưa xử lý được bẫy và chu kỳ (`s03-05`); thêm bước dịch chuyển; chứng minh phép lặp hội tụ trên mọi đồ thị với tốc độ $\beta^t$; cuối cùng chọn ngưỡng dừng từ độ thay đổi đo được.

- **Vì sao phải sửa nút cụt:** không rút ra được từ trang chiếu (`s03-00`, `s03-01`). Hai trang này không nhắc lại rằng ở biến thể C cụt tổng điểm giảm $1\to3/4\to13/24\to19/48$. Chữ "rò điểm" chỉ có ở dòng **Mục đích** của `s03-01` (không lên mặt trang) và ở kết luận của `s03-05`. Con số $13/24$ chỉ xuất hiện trong "Việc của sinh viên" của `s03-03`.
- Bẫy và chu kỳ chỉ xuất hiện lần đầu ở lời giải `s03-05`, tức là sau khi cải tiến 1 đã xong.

### 1.2. Từng phương pháp

**(a) Bù nút cụt (`s03-01` … `s03-05`)**
- *Ý tưởng:* người lướt đứng ở nút cụt thì chọn đều một trang, nên điểm ở nút cụt được chia đều chứ không mất.
- *Các bước:* cộng điểm của mọi nút cụt thành $\delta$; chia điểm theo liên kết như mạch 2; cộng thêm $\delta/n$ cho mọi trang.
- *Vì sao giải được:* tổng điểm luôn bằng 1 (dòng cuối `s03-03`). Lý do chung "$\bar M$ ngẫu nhiên theo cột nên giữ phân phối" (`s03-04`) thì em phải tự nhớ lại mạch 2; trang không nói "cột tổng 1 nghĩa là điểm chỉ đổi chỗ, không mất đi". Con số "$4n+m$ phép toán" lấy từ đâu thì **không rút ra được từ trang chiếu** (`s03-02`, `s03-04`).
- *Khác mạch 2:* chỉ thêm bước tổng nút cụt và bước bù; LẶP-LŨY-THỪA giữ nguyên. Cách này không sửa được bẫy C và đồ thị đường vì hai đồ thị đó không có nút cụt (`s03-05`).

**(b) Bước dịch chuyển, tức PageRank (`s03-06` … `s03-09`)**
- *Ý tưởng:* mỗi bước, với xác suất $1-\beta$, người lướt nhảy tới một trang bất kỳ, nên không bị kẹt mãi trong bẫy.
- *Các bước:* tính $\delta$; chia điểm được $z$; tính phần chung $c$; nhân $z$ với $\beta$ rồi cộng $c$.
- *Vì sao giải được bẫy:* trang nào cũng nhận ít nhất $(1-\beta)/n$ (`s03-07`).
- *Vì sao giải được chu kỳ (đồ thị đường):* **không rút ra được từ trang chiếu** (`s03-06`, `s03-10`). Dòng Mục đích của `s03-06` hứa giải thích nhưng mặt trang chỉ nói về bẫy. `s03-10` chỉ có $r^1$ và $r^*$, em không thấy $\Delta$ hết dao động. Em chỉ biết điều đó nhờ Định lý ở `s03-11`.
- *Vì sao phần bù (2) lại nhân $\beta$:* em đoán được từ câu "với xác suất $\beta$: đi như phép bù" (`s03-06`), nhưng cụm "đi như phép bù" mơ hồ, em từng tưởng là nhảy đều.
- *Vì sao trung bình $1/(1-\beta)=5$ bước:* **không rút ra được** (`s03-06`).
- *Khác phép bù:* có thêm $\beta$ và phần $(1-\beta)/n$. Chuyện "$\beta=1$ thì trở lại đúng phép bù" **không có trên trang** (`s03-07`, `s03-08`).
- *Ví dụ chạy tay `s03-09`:* đồ thị bốn trang không có nút cụt, bẫy hay chu kỳ, nên em **không thấy cải tiến sửa được gì** ngay trong ví dụ. Em chỉ thấy A giảm từ $3/8$ xuống $7/20$. Hình `ba-phan-f-slide.svg` có phần bù cao 0, nên ba màu không bao giờ cùng hiện.

**(c) Định lý co (`s03-11`, `s03-12`)**
- *Ý tưởng:* sau mỗi vòng, khoảng cách giữa hai véc-tơ còn không quá $\beta$ lần khoảng cách cũ. Vì thế chỉ có một điểm cố định, và sai số nhỏ dần theo $\beta^t$.
- Câu "Trực quan" ở `s03-11` ("thu khoảng cách … ít nhất $\beta$ lần") làm em hiểu thành *chia* cho $\beta$, tức là sai chiều.
- *Vì sao co thì điểm cố định duy nhất:* gạch "Duy nhất" ở `s03-12` đi qua $(\mathrm I-\beta\bar M)v=0$. Em đọc được ký hiệu nhưng không nối được với hình ảnh "hai điểm tiến lại gần nhau".
- *Vì sao cần $\beta<1$, chuyện gì xảy ra khi $\beta=1$:* **không rút ra được** (`s03-12`).
- *Vì sao cận là $2\beta^t$, số 2 ở đâu ra:* **không rút ra được** (`s03-11`, `s03-12`).
- *Vì sao $r^*$ không âm:* `s03-12` chỉ chứng minh tổng bằng 1. **Không rút ra được.**

**(d) Ngưỡng dừng (`s03-13`)**
- *Ý tưởng:* đổi $\Delta_t$ đo được khi chạy thành cận sai số, rồi chọn $\tau=\varepsilon/4$ khi $\beta=4/5$.
- *Vì sao hệ số là $\beta/(1-\beta)$:* **không rút ra được** (`s03-13`). Nhãn "(1) hệ số" không cho em biết gì.
- Câu "chạy thật 21 vòng, cận 86" không cho em biết 21 là số vòng đo được trên đồ thị nào.

### 1.3. Từng công thức chính

| Công thức (trang) | Em kể lại được | Chỗ hổng |
|---|---|---|
| $\delta=\sum_{j\in\mathcal D}r_j$ (`s03-01`) | tổng điểm đang nằm ở các nút cụt | — |
| $\bar M=M_0+u\mathbf 1_{\mathcal D}^{\mathsf T}$ (`s03-01`) | cột của nút cụt đổi thành $u$, cột khác giữ nguyên (nhờ hình `ma-tran-bu`) | phép nhân ngoài $u\mathbf 1^{\mathsf T}$ không được giải thích, nhưng lời diễn giải bên cạnh đủ dùng |
| $\bar Mr=(1)\,M_0r+(2)\,\delta u$ (`s03-01`) | (1) điểm đi theo liên kết; (2) điểm nút cụt chia đều | — |
| $F(r)_i=(1)+(2)+(3)$ (`s03-07`) | (1) theo liên kết, nhân $\beta$; (2) phần bù; (3) phần dịch chuyển, bằng nhau ở mọi trang | vì sao (2) nhân $\beta$ (xem 1.2b); ví dụ thay số có (2) bằng 0 |
| $F(r)=\beta\bar Mr+(1-\beta)u$ (`s03-10`) | trộn: $\beta$ phần đi như phép bù, $1-\beta$ phần chia đều | trang không nói vì sao tổng bằng 1 ($\beta\cdot1+(1-\beta)\cdot1$); em chỉ thấy ví dụ $3/5+1/5+1/5$ |
| $\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1$ (`s03-11`) | sau một vòng, khoảng cách còn không quá $\beta$ lần | hình `co-l1` chỉ vẽ cận sai số, không vẽ hai véc-tơ tiến lại gần nhau |
| $\lVert r^t-r^*\rVert_1\le(1)\beta^t\,(2)\lVert r^0-r^*\rVert_1\le2\beta^t$ (`s03-11`) | (1) co sau $t$ vòng; (2) sai số ban đầu | **"$\le2$" không rút ra được** |
| $\lVert r^{t+1}-r^*\rVert_1\le(1)\tfrac{\beta}{1-\beta}\,(2)\Delta_t$ (`s03-13`) | (2) đo được khi chạy | **(1) không rút ra được**, nhãn "hệ số" rỗng nghĩa |
| $\tau=(1-\beta)\varepsilon/\beta$ (`s03-13`) | đổi vế từ công thức trên | — |
| $1/(1-\beta)=5$ (`s03-06`) | số bước trung bình trước lần dịch chuyển đầu | **lý do không rút ra được** |
| $4n+m$ (`s03-02`, `s03-04`, `s03-08`) | chi phí một vòng | **cách tách thành từng phần không rút ra được** |

---

## 2. Chỗ cần sửa trước hết

Đây là những chỗ sinh viên không tự kể lại được. Mỗi đề xuất ghi kèm số chữ để giữ trần.

1. **Vấn đề không được nhắc lại ở đầu mạch (`s03-01`).** Thêm một dòng đầu: "Mạch 2, C cụt: tổng $1\to\tfrac34\to\tfrac{13}{24}$; điểm ở C mất mỗi vòng." (≈ 10 chữ). Để bù chữ, bỏ câu "Trực quan." vì hình đã mang ý đó. Hình `ma-tran-bu-slide.svg` thêm một dải nhỏ phía trên: đồ thị C cụt với mũi tên đứt từ C đi ra "hư không", nhãn "mất 1/4"; bên cạnh là bốn mũi tên đứt từ C tới A, B, C, D, nhãn "1/16 mỗi trang". Có thể lấy ý từ `model-dead-redistribute.svg` của ghi chú. Ma trận ở dưới giữ như cũ.
2. **Ví dụ không cho thấy cải tiến sửa được gì (`s03-07`, `s03-09`, `s03-10`).** Đề xuất ở mục 4, các trang `s03-07` và `s03-10`: dùng biến thể C cụt để ba phần của $F$ cùng khác 0, và vẽ "trước / sau" trên ba đồ thị hỏng.
3. **Không thấy vì sao dịch chuyển phá chu kỳ (`s03-06`, `s03-10`).** Trên đồ thị đường ba trang với $\beta=4/5$, có đúng $\Delta_t=\tfrac8{15}(\tfrac45)^t$, tức $8/15,\ 32/75,\ 128/375,\ldots$, thay cho "$2/3$ mãi" (số kiểm ở mục 6). Đưa dãy này lên hình ở `s03-10`.
4. **Hệ số $\beta/(1-\beta)$ (`s03-13`).** Đổi nhãn "(1) hệ số" thành "(1) $\beta+\beta^2+\cdots$" (nhãn nằm trong KaTeX, không tốn chữ). Thêm một dòng Trực quan: "Mỗi bước sau ngắn hơn bước trước $\beta$ lần; cộng hết lại không quá $(\beta+\beta^2+\cdots)\Delta_t$." (≈ 14 chữ). Bù bằng cách rút dòng Kết luận còn "mọi đồ thị: một PageRank; 118 vòng khi $\beta=0{,}85$", và bỏ "86" ở dòng trên vì `s03-11` đã nêu.
5. **Số 2 trong $2\beta^t$, tính không âm của $r^*$, vai trò của $\beta<1$ (`s03-12`).** Thay gạch "Duy nhất" bằng lập luận ngắn và trực quan hơn: "*Duy nhất:* hai điểm cố định $r^*,s^*$ cho $\lVert r^*-s^*\rVert_1\le\beta\lVert r^*-s^*\rVert_1$, nên trùng nhau." Thêm hai mẩu:
   - "*Cận 2:* hai phân phối cách nhau không quá $1+1$";
   - nối vào gạch Tốc độ: "$r^t\ge0$ và $r^t\to r^*$, nên $r^*\ge0$".

   Thêm phản ví dụ $\beta=1$ trên đồ thị đường: $u\mapsto r^1\mapsto u$, khoảng cách giữ nguyên $2/3$, không co. Để giữ trần 50, bỏ "(Bổ đề 03.14)" và rút gọn gạch Co.
6. **Tách $4n+m$ (`s03-02`).** Thêm: "So với $2n+m$ của mạch 2: thêm $n$ cho tổng nút cụt, $n$ cho bù." (≈ 14 chữ; trang đang 22/40).
7. **$1/(1-\beta)$ (`s03-06`).** Viết "mỗi bước có xác suất $\tfrac15$ dịch chuyển, nên trung bình 5 bước". Bỏ câu "đánh thuế" khỏi mặt trang (chuyển xuống ghi chú diễn giả) để giữ trần 30.

---

## 3. Kiểm trình tự NT-DSFA-14

Trình tự tổng thể đúng. Cải tiến 1 đi: ý tưởng `s03-01` → mã giả `s03-02` → chạy tay `s03-03` → đánh giá `s03-04` → giới hạn `s03-05`. Cải tiến 2 đi: ý tưởng `s03-06`, `s03-07` → mã giả `s03-08` → chạy tay `s03-09` → đánh giá `s03-10` … `s03-13`. Không có đoạn mã trên trang chiếu. Ứng dụng không nhắc lại ngoài mạch 1, đúng quy tắc. Các chỗ lệch:

| # | Chỗ lệch | Trang | Đề xuất |
|---|---|---|---|
| L1 | **Không có bài tập cuối mạch.** Bài 03.2 chỉ nằm ở bảng "Bài tập về nhà", trong khi mạch 2 (03.1) và mạch 5 (03.3) đều có | sau `s03-13` | Thêm trang đề Bài tập 03.2 (nhóm trang liên kết đôi một và trang X). Bài này có nút cụt X và dùng tính duy nhất, nên dùng được cả hai cải tiến. Trang lấy từ việc gộp `s03-05` vào `s03-06` (mục 5) |
| L2 | **Cải tiến 2 không đi vòng rút gọn.** Phần đánh giá dài bốn trang (`s03-10` … `s03-13`) gồm định lý và ý tưởng chứng minh, vượt mức "ý tưởng, mã giả, độ phức tạp" | `s03-10` … `s03-13` | Nội dung này cần giữ, vì "bao nhiêu vòng" chính là độ phức tạp và trả lời câu hỏi của mạch. Nhưng phải **ghi rõ là ngoại lệ** ở đầu mạch và ở mục 0 điểm 3 của `storyboard-chung.md`. Có thể coi PAGERANK là thuật toán đích của bài, đi vòng đầy đủ trừ bước cài đặt |
| L3 | **Đánh giá thiếu "cách giữ" bất biến.** Bất biến "$r^t$ là phân phối" chỉ được nêu, không nói vì sao giữ được | `s03-04`, `s03-10` | `s03-04`: "cột của $\bar M$ tổng 1: điểm chỉ đổi chỗ, không mất". `s03-10`: "tổng $F(r)=\beta\cdot1+(1-\beta)\cdot1=1$" |
| L4 | **Thiếu tốt nhất / xấu nhất / thực tế cho số vòng** | `s03-11`, `s03-13` | Đưa vào hình `co-l1` (mục 4): tốt nhất là 1 vòng khi mọi trang là nút cụt (đã có ở việc của `s03-08`); xấu nhất là đồ thị đường, đạt **đúng** cận $\beta^t\lVert r^0-r^*\rVert_1$; bốn trang co $0{,}4$ lần mỗi vòng |
| L5 | **Thiếu tổng chi phí và giới hạn mở mạch 4.** Trang không có dòng "số vòng × chi phí một vòng" hay "$n=10^9$: hai véc-tơ $1{,}6\cdot10^{10}$ byte, $10^{10}$ cạnh mỗi vòng, tới 118 vòng" (liên kết 3 → 4, NT13). Bộ nhớ của MỘT-VÒNG-BÙ cũng không được nêu | `s03-13` | Nếu `s04-00` hay `s04-01` chưa mang câu này thì đặt nó ở `s03-13` thay cho dòng Kết luận lặp số 118 |
| L6 | **Chạy tay chưa hiện từng bước.** Mỗi lượt bấm hiện một hàng gồm cả ba bước, nên lượt đầu không cho thấy từng dòng của listing | `s03-03`, `s03-09` | Vòng $t=1$ chia thành ba lượt bấm theo nhãn bước (*tổng nút cụt*, *chia điểm*, *bù* hoặc *phần chung*); các vòng sau mỗi vòng một lượt (mục 4) |
| L7 | **Lời giải câu hỏi của mạch chiếm một trang riêng nhưng chỉ lặp lại số của `s02-11`** | `s03-05` | Gộp vào đầu `s03-06` để nối liền "vấn đề còn lại" với "cách sửa" (mục 5) |

---

## 4. Góp ý theo trang (góc nhìn sinh viên)

**`s03-00`.** Giữ nguyên.

**`s03-01`.** Xem mục 2, điểm 1. "Việc của sinh viên" vừa sức.

**`s03-02`.**
- Thêm cách tách $4n+m$ (mục 2, điểm 6).
- Đặt LẶP-LŨY-THỪA của mạch 2 thành một dải "Nhắc lại:" thật hẹp (tên thủ tục và dòng *chia điểm* tô viền đậm), để sinh viên thấy chỗ được thay mà không phải lật lại `s02-05`.
- Việc "chỉ dòng khác" quá dễ. Đổi thành: "Bỏ dòng 3 thì trên C cụt, vòng đầu cho tổng bao nhiêu?" (đáp án $3/4$).

**`s03-03` ▶.** Số đúng. Đề xuất cho chuỗi lượt bấm và các lớp `bu-c-cut-run`:

| Lượt | Bảng | Lớp hình |
|---|---|---|
| 0 | dữ kiện | bốn cột $1/4$, nhãn "tổng 1" |
| 1 | ô $\delta=1/4$ | cột C viền đậm, nhãn "δ = 1/4" |
| 2 | ô *chia điểm* ($1/8$; $5/24$) | các cột hạ xuống; khung đứt "tổng 3/4: mất" |
| 3 | ô *bù* ($+1/16$) | mũ "bù" chồng lên mỗi cột; nhãn "tổng 1" |
| 4 | hàng $t=2$ | thêm cột vòng 2 |
| 5 | hàng $t=3$ | thêm cột vòng 3 |
| 6 | dòng cuối | — |

- Thêm "bóng mờ" tổng không bù ($3/4$, $13/24$, $19/48$) cạnh tổng 1 để cái được sửa hiện ra bằng mắt.
- Dòng cuối thêm "vì cột của $\bar M$ tổng 1".

**`s03-04`.** Câu hỏi tốt, các phương án nhiễu hợp lý. Thêm hình nhỏ biến thể bẫy C, có khuyên C→C. Storyboard đã gợi ý điều này; nên đặt là bắt buộc. Nếu số chữ vượt trần 30 thì chuyển dòng "4n+m" sang `s03-02`, nơi đã có.

**`s03-05` → gộp vào `s03-06`** (mục 5). Dùng thêm một bảng "tình trạng" ba ô: "C cụt: đã sửa · bẫy C: chưa · đường: chưa". Ở `s03-10`, bảng này đổi thành ba ô "đã sửa". Hai bảng giống nhau giúp sinh viên theo được mạch.

**`s03-06`.**
- Viết lại câu đầu: "Với xác suất $\beta$: theo một liên kết chọn đều (ở nút cụt: chọn đều một trang). Với xác suất $1-\beta$: dịch chuyển tới một trang chọn đều." Bỏ cụm "đi như phép bù".
- Định nghĩa "$\beta$: hệ số đi theo liên kết" ngay ở trang này, vì $\beta$ đã được dùng ở đây.
- **Hình `dich-chuyen-slide.svg` vẽ trên biến thể bẫy C**, không vẽ trên đồ thị chung chung. Người lướt đứng ở C có hai nhánh: "β: ở lại C" (khuyên) và "1 − β: trang bất kỳ" (bốn mũi tên đứt tới A, B, C, D). Dưới đó là dải năm bước, nhãn "trung bình 5 bước".
- Thêm một dải nhỏ cho đồ thị đường: "B · A/C · B · A/C" đứt nhịp ở một lần dịch chuyển, nhãn "hết nhịp chẵn lẻ". Hình này trả lời câu "vì sao phá chu kỳ".

**`s03-07`.**
- **Dòng thay số dùng biến thể C cụt** (cũng là dữ liệu của Ví dụ 03.10): "C cụt, $r=u$: A: $\tfrac45\cdot\tfrac18+\tfrac45\cdot\tfrac14\cdot\tfrac14+\tfrac1{20}=\tfrac1{10}+\tfrac1{20}+\tfrac1{20}=\tfrac15$". Ba phần đều khác 0, nên ba màu đều có nghĩa.
- Hình `ba-phan-f-slide.svg` làm hai nhóm cột chồng:
  - **bốn trang**: phần bù bằng 0;
  - **C cụt**: mỗi cột có $\beta(M_0u)_i$ màu `term-a` ($1/10$, $1/6$, $1/6$, $1/6$), phần bù màu `term-b` ($1/20$ mỗi cột), phần dịch chuyển màu `term-c` ($1/20$ mỗi cột); tổng cột "1/5", "4/15".
- Dòng thay số bốn trang chuyển sang `s03-09`, nơi đã có. Ví dụ của mạch (NT23) vẫn là Ví dụ 03.9/03.10.
- Đổi dòng Trực quan thành: "**Trực quan.** $F(r)=\beta\bar Mr+(1-\beta)u$: trộn người lướt của phép bù với người nhảy đều; mỗi trang **nhận** ít nhất $(1-\beta)/n$." Dạng ma trận là công thức hiển thị nên không tốn chữ. Cũng sửa câu "giữ ít nhất", vì `storyboard-chung.md` và `storyboard-mach.md` đang viết hai cách khác nhau.

**`s03-08`.**
- Thêm "$\beta=1$: trở lại MỘT-VÒNG-BÙ." (≈ 6 chữ; trang 26/40). Đây là chỗ nối hai cải tiến.
- Viền đậm dòng 3–4 của MỘT-VÒNG-DỊCH-CHUYỂN, là chỗ khác MỘT-VÒNG-BÙ.
- Đổi việc "chỉ dòng tính phần chung" (đã có nhãn ▷ sẵn) thành "dòng 3 gộp phần nào của $F$ ở `s03-07`?" (đáp án (2) + (3)).

**`s03-09` ▶.** Số đúng. Vòng 1 chia ba lượt bấm, mỗi lượt đổi lớp hình:
- *chia điểm*: cột $3/8$, $5/24$;
- *nhân $\beta$*: cột co lại $4/5$, khoảng trống nhãn "thu 1/5";
- *phần chung*: mũ $1/20$ trên mỗi cột, nhãn "chia đều".

Đây là "đánh thuế" thể hiện bằng hình. Hàng $t=1$ ghi rõ "$\Delta_0=\tfrac15>\tau$: tiếp".

**`s03-10`.**
- Bỏ cột $r^1$. Ở C cụt, $r^1=(1/5,4/15,4/15,4/15)$ trùng giới hạn của phép bù ở `s03-03`, trong khi $r^*$ lại khác, nên sinh viên dễ tưởng $r^1$ là đáp số.
- Đổi trang thành trang có hình: ba ô nhỏ "trước / sau" cùng thang, kèm bảng tình trạng "đã sửa" ở trên.

| Ô | Không dịch chuyển (mạch 2) | Có dịch chuyển, $\beta=4/5$ |
|---|---|---|
| C cụt: tổng điểm | $3/4$, $13/24$, $19/48$ | $1,\ 1,\ 1$ |
| bẫy C: điểm của C | $0{,}46$; $0{,}60$; $0{,}71$ → 1 | $0{,}42$; $0{,}51$; $0{,}57$ → $95/148\approx0{,}64$ |
| đường: $\Delta_t$ | $2/3$ mãi | $0{,}53$; $0{,}43$; $0{,}34$ (giảm $4/5$ mỗi vòng) |

- Mệnh đề rút gọn: "$F$ giữ phân phối: tổng $=\beta\cdot1+(1-\beta)\cdot1$". Ước ≈ 27 chữ, dưới trần 30 khi có hình.
- Đổi việc của sinh viên thành "tính $r^1_{\mathrm C}$ của bẫy C" (đáp án $5/12$).

**`s03-11`.**
- Sửa dòng Trực quan: "Mỗi vòng, khoảng cách tới $r^*$ còn không quá $\tfrac45$ khoảng cách cũ."
- Thiết kế lại `co-l1-slide.svg` trên trục log "sai số", gồm:
  - đường cận $2\cdot0{,}8^t$;
  - đồ thị đường ba trang $\tfrac8{27}\cdot0{,}8^t$: song song với cận, nhãn "đạt đúng cận";
  - bốn trang $\tfrac17\cdot0{,}4^t$: dốc hơn, chấm $4/175$ ở $t=2$;
  - đường ngang $10^{-8}$ và giao điểm "86 vòng".

  Một hình vừa minh họa "co", vừa cho xấu nhất và thực tế (L4).
- Nếu cần hình ảnh trực tiếp của "co", thêm hai bộ ba cột của đồ thị đường xuất phát từ $u$ và từ $(0,1,0)$; khoảng cách $\tfrac43\to\tfrac{16}{15}\to\tfrac{64}{75}$, nhãn "× 4/5".
- Việc của sinh viên đang có sẵn đáp số trên trang (86). Đổi sang $\varepsilon=10^{-6}$ (đáp án 66 vòng).

**`s03-12`.** Xem mục 2, điểm 5. Việc "chỉ bước dùng $\beta<1$" tốt; thêm "và nếu $\beta=1$?".

**`s03-13`.**
- Xem mục 2, điểm 4.
- Viết rõ "bốn trang, dừng theo $\Delta\le\varepsilon/4$: 21 vòng; cận cho mọi đồ thị: 86".
- Việc của sinh viên đang có đáp số trên trang. Đổi thành $\beta=0{,}9$, $\varepsilon=10^{-6}$ (đáp án $\tau\approx1{,}11\cdot10^{-7}$, theo câu tự kiểm tra 2 của ghi chú).
- Xem L5 về liên kết sang mạch 4.

---

## 5. Ngân sách trang (trần 72, NT-DSFA-16)

| Đề xuất | Trang thêm | Trang gộp hoặc bỏ | Số trang mạch 3 |
|---|---|---|---|
| Bài tập 03.2 cuối mạch (L1) | +1 (đề, sau `s03-13`) | **gộp `s03-05` vào `s03-06`**: trang ý tưởng mở bằng "**Lời giải:** (B). Bẫy C không có nút cụt, $\bar M=M_0$: C vẫn tới $205/288$." Hình bẫy C ở `s03-06` vừa cho thấy lời giải, vừa cho thấy cách sửa; ý "đường vẫn $\Delta=2/3$" nằm ở dải nhỏ của hình. Câu "đánh thuế" xuống ghi chú diễn giả | 14 → 14 |
| Mọi đề xuất khác (hình, dòng chữ, lượt bấm) | 0 | — | không đổi |

Phần giảng vẫn 70/72 trang.

**Rủi ro:** `s03-06` sau khi gộp ước khoảng 30 chữ, sát trần trang có hình, nên phải đo bằng `deck_lint.py`. Nếu vượt, phương án dự phòng là dùng 1 trang dư trong trần 72 (70 → 71) và giữ `s03-05`. Phương án này không có trang gộp đi kèm nên cần tác giả quyết.

---

## 6. Số liệu mới đề xuất (tôi tự tính tay; cần chạy lại bằng gói mã)

**Đồ thị đường ba trang, $\beta=4/5$:**
- $r^1=(1/5,3/5,1/5)$, $r^2=(23/75,29/75,23/75)$.
- $r^0-r^*=\tfrac1{27}(2,-4,2)$ là véc-tơ riêng của $M_0$ ứng với $-1$, nên $\lVert r^t-r^*\rVert_1=\tfrac8{27}(0{,}8)^t$ **đúng bằng** cận $\beta^t\lVert r^0-r^*\rVert_1$, và $\Delta_t=\tfrac8{15}(0{,}8)^t$: $8/15$, $32/75$, $128/375$.
- Khoảng cách giữa hai lần chạy từ $u$ và từ $(0,1,0)$: $4/3\to16/15$.

**Bốn trang:**
- $r^0-r^*=(-\tfrac1{14},\tfrac1{42},\tfrac1{42},\tfrac1{42})$ là véc-tơ riêng ứng với $-1/2$, nên $\lVert r^t-r^*\rVert_1=\tfrac17(0{,}4)^t$: $1/7$, $2/35$, $4/175$. Khớp với $4/175$ của ghi chú.

**Bẫy C, điểm của C:**
- Có dịch chuyển: $5/12$, $51/100$, $2543/4500\approx0{,}565$, giới hạn $95/148$.
- Không dịch chuyển: $11/24$, $29/48$, $205/288$.

**C cụt, $F(u)$:** theo liên kết $(1/10,1/6,1/6,1/6)$, bù $1/20$, dịch chuyển $1/20$; tổng $(1/5,4/15,4/15,4/15)$.

**Số vòng:** $2\cdot0{,}8^t\le10^{-6}$ khi $t\ge65{,}02$, tức 66 vòng.

---

## 7. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại có nhiều chỗ "không rút ra được": vấn đề rò điểm ở đầu mạch, vì sao dịch chuyển phá chu kỳ, $1/(1-\beta)$. "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa đủ: "$\le2$", $\beta/(1-\beta)$, $4n+m$.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Claude CLI (thay Codex): mạch 3 "Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 18 trang (lec09-s03-00, lec09-s03-01, lec09-s03-02, lec09-s03-03, lec09-s03-04, lec09-s03-05, lec09-s03-06, lec09-s03-07, lec09-s03-08, lec09-s03-09, lec09-s03-10, lec09-s03-11, lec09-s03-12, lec09-s03-13, lec09-s03-14, lec09-s03-15, lec09-s03-16, lec09-s03-17).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Gộp ước lượng, biến AMS và phác thảo Count-Min" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 18 trang của phần này, đúng thứ tự trình chiếu (lec09-s03-00, lec09-s03-01, lec09-s03-02, lec09-s03-03, lec09-s03-04, lec09-s03-05, lec09-s03-06, lec09-s03-07, lec09-s03-08, lec09-s03-09, lec09-s03-10, lec09-s03-11, lec09-s03-12, lec09-s03-13, lec09-s03-14, lec09-s03-15, lec09-s03-16, lec09-s03-17), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 3 (lec09-s03), bản sau chỉnh sửa: nhận xét

**Tóm tắt.** Bản này mới sửa một phần nhỏ so với nhận xét lần trước. Ba chỗ đã được bổ sung:
- s03-01 nói ra kết luận "lấy trung bình nhiều bản thì tiến về 33".
- s03-03 thêm giá trị thật 4 và trung bình thuần 6,33.
- s03-10 thêm quy tắc vào hồ chứa.

Những thay đổi về cấu trúc thì chưa làm: chưa có trang cài đặt, chưa có bất biến, chưa gộp hay bỏ trang, mã giả gộp ước lượng chưa gọi FM, s03-10 chưa có mã giả, chưa có hình chữ L. Các lỗi trình tự NT-DSFA-14 vì vậy gần như còn nguyên. Riêng ví dụ s03-03 sau khi thêm số lại tự chống lại luận điểm của mình rõ hơn trước: trung vị thô của sáu số vẫn là 4, đúng bằng $d$, trong khi cách gộp cho 5.

---

## Kể lại như sinh viên

Tôi đóng vai sinh viên đã học mạch 1–2. Tôi đã biết FM, $R$, $2^R$, ngưỡng hai phía với $\lambda$, dòng mười lăm phần tử, $F_2=59$, hai dòng 910 và 8 110, và năm ước lượng 4, 2, 8, 16, 4 ở s02-12.

### 1. Ý đồ của phần này

Một bản Flajolet–Martin cho kết quả rất thô (với $d=4$ có thể ra 2, 8 hay 16) và luôn là lũy thừa của 2. Phần này chạy nhiều bản rồi gộp lại để thu hẹp sai số (s03-00 → s03-05). Sau đó phần này trả lời hai câu hỏi còn lại của mạch 1: mức lặp $F_2$ bằng biến AMS (s03-06 → s03-10), và tần suất $f_u$ của từng phần tử bằng phác thảo Count-Min (s03-11 → s03-17).

Có ba điều tôi không kể được:
- Vì sao ba chủ đề nằm chung một mạch. Tôi đoán sợi chỉ chung là "nhiều bản ngẫu nhiên độc lập, gộp bằng trung vị, trung bình hay cực tiểu", nhưng trang không nói ra: **không rút ra được từ trang chiếu (s03-00)**.
- AMS dùng vào việc gì trong hệ thống thật: không trang nào nói. Lỗi này thuộc bảng ứng dụng s01-10, nằm ngoài phạm vi mạch này.
- Gộp ước lượng có dùng cho AMS hay không: **không rút ra được từ trang chiếu (s03-07, s03-09)**.

### 2. Từng phương pháp

**a) Gộp ước lượng: trung vị của các trung bình nhóm (s03-01 → s03-03)**
- *Ý tưởng:* lấy trung bình trong từng nhóm nhỏ, rồi lấy trung vị giữa các nhóm.
- *Các bước:* có $q$ ước lượng, chia thành $g$ nhóm liên tiếp, mỗi nhóm $n=q/g$ giá trị. Tính trung bình từng nhóm, sắp các trung bình tăng dần, trả về giá trị đứng giữa.
- *Vì sao giải được:* trung bình của rất nhiều bản FM tiến về 33 chứ không về 1, vì bị giá trị lớn hiếm gặp kéo lên (s03-01, nay đã nói ra). Trung vị thì luôn là lũy thừa của 2 nên có thể sai ít nhất 28% (trục số 256 / 400 / 512). Gộp theo hai tầng thì giá trị 16 chỉ làm hỏng một nhóm và trung vị bỏ nhóm đó. Nhóm (2, 8) cho 5, một số không còn là lũy thừa của 2.
- *Khác FM:* dùng nhiều hàm băm và có hai tầng gộp.
- **Không rút ra được từ trang chiếu:**
  - s03-02: $q$ ước lượng ra đời thế nào. Mã giả nhận sẵn $Y[1..q]$, không gọi CẬP-NHẬT-FM hay ƯỚC-LƯỢNG-FM. Tôi chỉ đoán được từ dòng chú thích chi phí.
  - s03-02, s03-03: chọn cỡ nhóm $n$ thế nào. Vì sao trung bình của 2 giá trị không bị "kéo" như trung bình của 6 giá trị.
  - s03-03: tự tính thì trung vị thô của 2, 4, 4, 4, 8, 16 là 4, đúng bằng $d$, còn gộp cho 5, sai 25%. Trang đặt "trung bình thuần 6,33" cạnh "gộp cho 5" nhưng bỏ qua đối thủ mạnh nhất. Tôi kết luận ngược với ý trang: trung vị thô tốt hơn.
  - s03-01: vì sao mỗi mức góp như nhau. Tự nhân thì thấy $2^\ell\cdot2^{-(\ell+1)}=\tfrac12$, nhưng trang không chỉ ra, không vẽ, và không chú thích số hạng $2^L\cdot2^{-L}$.

**b) Mẹo trung vị (s03-04, s03-05)**
- *Ý tưởng:* trung vị chỉ ra ngoài khoảng tốt khi ít nhất một nửa số giá trị cùng ra ngoài.
- *Lập luận:* đếm số cách chọn nửa số chỉ số, nhân xác suất vì các giá trị độc lập. Xác suất giảm theo hàm mũ của $g$. Nếu các giá trị trùng nhau thì không giảm. Câu "M ngoài khoảng G kéo theo $g_0$ giá trị cũng ngoài G" nay viết chung cho cả hai phía, đủ để kể lại.
- **Không rút ra được:** hệ quả ở s03-04 áp cho $q$ ước lượng FM riêng lẻ, tức nhóm cỡ 1. Thuật toán ở s03-02 với nhóm cỡ $n>1$ được bảo đảm gì thì không có (s03-04).

**c) Biến AMS khi biết độ dài dòng (s03-06 → s03-09)**
- *Ý tưởng:* chọn ngẫu nhiên một vị trí, đếm phần tử ở đó xuất hiện bao nhiêu lần từ vị trí ấy về sau, rồi phóng lên thành ước lượng $F_2$.
- *Các bước:*
  1. Trước khi đọc dòng, rút $s$ vị trí đều.
  2. Đọc từng phần tử. Trước hết mọi biến đang theo dõi phần tử này tăng đếm 1.
  3. Sau đó, nếu đây là vị trí đã rút thì mở biến mới với đếm 1. Tăng trước rồi mới mở để không đếm đôi.
  4. Hết dòng, mỗi biến báo $r(2v-1)$, lấy trung bình các biến.
- *Vì sao đúng:* các vị trí của $u$ cho các số lẻ $1,3,\ldots,2f_u-1$, cộng lại được $f_u^2$. Nhân $r$ để bù xác suất chọn $1/r$. Ví dụ: 25 + 16 + 9 + 9 = 59.
- *Khác FM:* lấy mẫu vị trí thay vì băm, đo $F_2$ thay vì $F_0$, không chệch, gộp bằng trung bình.
- **Không rút ra được:**
  - s03-09: con số $\sqrt{1\,304}$ ở đâu ra, và vì sao 100 biến cho 6%. Tôi đoán quy luật $1/\sqrt s$ nhưng trang không nói.
  - s03-06: vì sao $v=4$ trong khi hình chỉ có 3 cung. Trang không ghi "kể cả vị trí $I$".
  - s03-07, s03-09: vì sao AMS không dùng trung vị của trung bình vừa học.

**d) Biến AMS khi chưa biết độ dài (s03-10)**
- *Ý tưởng:* giữ $s$ vị trí trong một "hồ chứa", sao cho lúc nào chúng cũng là mẫu đều của các vị trí đã qua.
- *Các bước (nay kể được một phần):* phần tử thứ $r$ được nhận vào với xác suất $s/r$. Nếu được nhận, nó thay một ô chọn đều và ô đó thành $(x_r,1)$. Các ô còn lại vẫn tăng đếm như trước.
- **Không rút ra được (s03-10):**
  - $s$ phần tử đầu thì sao ($s/r>1$).
  - Vì sao mỗi vị trí ở lại với xác suất đúng $s/r$: trang khẳng định nhưng không chỉ ra.
  - Lúc truy vấn dùng $r$ nào.
  - Chi phí bao nhiêu.
  - Không có mã giả, không có ví dụ.
- *Phần $F_p$:* nhờ đẳng thức $2v-1=v^2-(v-1)^2$, tôi đoán được rằng tổng theo các vị trí của $u$ triệt tiêu dần, còn $f_u^p$.

**e) Phác thảo Count-Min (s03-11 → s03-17)**
- *Ý tưởng:* các phần tử dùng chung bộ đếm. Ô của $u$ bằng tần suất thật cộng nhiễu, nên lấy ô nhỏ nhất.
- *Các bước:* bảng $t$ hàng × $m$ ô, mỗi hàng một hàm băm. Khi phần tử đến, cộng 1 vào ô được trỏ tới ở mỗi hàng. Khi hỏi về $u$, đọc ô của $u$ ở từng hàng và trả số nhỏ nhất.
- *Vì sao giải được:* ô chỉ được cộng nên không bao giờ thấp hơn $f_u$. Muốn thừa nhiều thì mọi hàng phải cùng bị nhiễu nhiều. Mỗi hàng chỉ có xác suất ≤ 1/2, các hàng độc lập nên còn ≤ $2^{-t}$.
- *Khác trước:* trả lời cho từng phần tử, chỉ sai một phía, gộp bằng cực tiểu.
- **Không rút ra được:**
  - s03-11: nhìn riêng hình thì tôi không thấy dải sáu ô là một hàng của bảng, cột chồng là ô tô đậm được phóng to, và ai chung ô với $u$. Nhãn "nhiễu" nằm ngang vạch nét đứt $f_u\le78$, dễ đọc thành "nhiễu = 78".
  - s03-15: vì sao cần hai tham số $\kappa$ và $\varepsilon$ thay vì một tỉ lệ.

### 3. Các công thức chính

| Công thức (trang) | Kể lại từng thành phần | Chỗ không rút ra được |
|---|---|---|
| $\mathbb E[2^R]=\sum2^\ell 2^{-(\ell+1)}+2^L2^{-L}=L/2+1$; $\tfrac1q\sum2^{R_j}\to33\ne1$ (s03-01) | (1) giá trị ước lượng; (2) xác suất đuôi dài đúng $\ell$. Kỳ vọng là 33 khi $d=1$, nên trung bình nhiều bản tiến về 33 | Số hạng $2^L2^{-L}$ (băm toàn 0) không được chú thích. "Mỗi mức góp 1/2" không được nói (s03-01) |
| $\Pr[M\notin G]\le\binom{g}{g_0}\eta^{g_0}\le(4\eta)^{g/2}$ (s03-04/05) | (1) số cách chọn nửa số chỉ số; (2) các giá trị đó cùng ra ngoài | Đủ. Bước $\eta^{g_0}\le\eta^{g/2}$ phải tự suy |
| $G=(d/\lambda,\lambda d)$, $\eta=1/\lambda+e^{-\lambda/2}$; $0{,}573^{10,5}\approx0{,}0029$ (s03-04) | (1) cao quá, (2) thấp quá $\lambda$ lần, lấy từ s02-09 | Đủ, nhưng chỉ cho nhóm cỡ 1 (s03-04) |
| $X=r(2v_I-1)$ (s03-07) | $r$ bù xác suất $1/r$; $v_I$ là số lần ở hậu tố | Đủ |
| $\mathbb E[X]=\sum_u\sum_{v=1}^{f_u}(2v-1)=F_2$ (s03-09) | Gom các vị trí theo phần tử; 9+7+5+3+1 … = 59 | Đủ. Con số $\sqrt{1\,304}$, 61%, 6%: **không rút ra được (s03-09)** |
| Vào hồ với xác suất $s/r$, ở lại với xác suất $s/r$ (s03-10) | Xác suất nhận phần tử mới; xác suất một vị trí còn trong hồ | Vì sao ở lại đúng $s/r$: **không rút ra được (s03-10)** |
| $\mathbb E[r(v_I^p-(v_I-1)^p)]=F_p$ (s03-10) | Hiệu hai lũy thừa liên tiếp, tổng theo các vị trí triệt tiêu dần | Tạm đủ |
| $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ (s03-12) | Tần suất cộng nhiễu va chạm; lấy ô ít nhiễu nhất | Đủ |
| $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$, $\Pr[\ldots]\le2^{-t}\le\delta$ (s03-15) | $r/\kappa$ là mức của phần tử chiếm $1/\kappa$ dòng; $\varepsilon$ là phần được sai; thêm một hàng thì cận giảm một nửa | Vì sao hai tham số (s03-15) |
| $\mathbb E[Z_j]\le r/m$, $\Pr[Z_j\ge2r/m]\le\tfrac12$, tích theo hàng (s03-16) | Markov với ngưỡng gấp đôi kỳ vọng; hệ số 2 trong $m$ đến từ đây; ví dụ $r/m=5$ còn $Z=3$ | Vì sao phổ dụng cho $\mathbb E[Z_j]\le r/m$: trang không viết $Z_j$ là tổng tần suất của các phần tử trùng ô (s03-16) |

**Những chỗ cần sửa trước hết:**
1. s03-03: ví dụ cho thấy cách gộp thua trung vị thô.
2. s03-10: chưa kể lại được đầy đủ AMS khi chưa biết độ dài.
3. s03-02/04: mã giả không nối với FM; bảo đảm không phủ nhóm cỡ $n>1$.
4. s03-09: con số 61% treo lơ lửng.
5. s03-16: bước $\mathbb E[Z_j]\le r/m$.

---

## Đối chiếu với nhận xét lần trước

| # | Đề xuất trước | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | s03-10: mã giả MỞ-BIẾN-HỒ-CHỨA, lý do $s/r$, chi phí, ví dụ | **Một phần** | Đã thêm quy tắc: vào với xác suất $s/r$, thay ô đều, thành $(x_r,1)$. Còn thiếu mã giả, lý do, chi phí, ví dụ. Trang vẫn trống hơn một nửa |
| 2 | s03-01: nói kết luận, biểu đồ đóng góp, chú thích $2^L2^{-L}$ | **Một phần** | Dòng $\tfrac1q\sum2^{R_j}\to33\ne1$ làm rõ chữ "bị kéo". Chưa có hình cho thấy vì sao bị kéo |
| 3 | s03-03: so sánh ba cách, thêm kịch bản $d=400$ | **Một phần, chưa đạt** | Thêm "thật: 4", "một hàm: 2 … 16", trung bình thuần 6,33. Thiếu trung vị thô 4, nên phép so sánh nay thấy rõ hơn và nghiêng về phía bất lợi cho cách gộp |
| 4 | s03-02/04: mã giả gọi FM, câu ý tưởng bỏ $\lambda$, ghi chú nhóm cỡ 1 | **Chưa làm** | |
| 5 | Gộp s03-04 với s03-05, thêm hình năm chấm | **Chưa làm** | Câu đầu s03-05 nay viết chung cho hai phía, đủ để kể lại |
| 6 | s03-09: hình dải chữ L, công thức phương sai; bỏ "Trực quan" trùng ở s03-07 | **Chưa làm** | |
| 7 | s03-11: vẽ bảng thật, sửa nhãn "nhiễu"; bỏ s03-12 | **Chưa làm** | |
| 8 | Trang cài đặt, bất biến, chi phí cho AMS | **Chưa làm** | |
| 9 | Trang cài đặt Count-Min, tốt nhất/xấu nhất, cập nhật bảo thủ | **Chưa làm** | |
| 10 | s03-14: lưới cột chồng ở lượt bấm cuối | **Chưa làm** | |
| 11 | s03-15: giải nghĩa $\kappa,\varepsilon$ bằng số; s03-16: phân tách $Z_j$ | **Chưa làm** | s03-16 có dòng "Bảng 2×3, a: $r/m$ là 5, thực tế $Z_1,Z_2$ bằng 3", nối tốt với ví dụ, nhưng chưa phải phân tách $Z_j$ |
| 12 | s03-17: câu hỏi phụ, gắn nhãn chuyển tiếp | **Chưa làm** | Dòng "Đếm cả dòng: $f_a=5$; 8 vị trí cuối: 3" vẫn lạc chỗ |
| 13 | s03-00: nói ra sợi chỉ chung | **Chưa làm** | |
| 14 | Ký hiệu $d$; gạch dưới ở s03-08 | **Chưa làm** | Trong ảnh s03-08, chỉ số 3, 8, 13 vẫn tụt dòng |

---

## Đối chiếu trình tự NT-DSFA-14 (bản hiện tại)

Vai trò từng phần trong mạch:
- **Gộp ước lượng** là cải tiến của FM: đi vòng rút gọn.
- **AMS** và **Count-Min** là thuật toán chính (mục tiêu ở s01-03): phải đi đủ vòng.
- **AMS chưa biết $r$** là cải tiến: đi vòng rút gọn.

| Bước | Gộp ước lượng (rút gọn) | AMS (đủ vòng) | AMS chưa biết $r$ (rút gọn) | Count-Min (đủ vòng) |
|---|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | Mạch 1–2 ✓ | Nhắc lại ở s03-06 ✓; ứng dụng $F_2$ thiếu ở s01-10 (ngoài phạm vi) | — | s03-11 ✓; Redis CMS ở s01-10 ✓ |
| Tính chất bài toán | s03-01 ✓ | **Thiếu:** đếm đúng $F_2$ tốn bao nhiêu | — | "$f_u$ đúng cần $d$ bộ đếm", không có lập luận |
| Ý tưởng | **Lệch:** câu ý tưởng ở s03-02 dựa vào $\lambda$ của bổ đề hai trang sau | s03-06 ✓ (nhưng $X$ và "Trực quan" nằm ở trang mã giả s03-07) | Một câu ✓ | s03-11 ✓; **lệch:** s03-12 chen định nghĩa phổ dụng vào trước mã giả |
| Mã giả, hàm con, gọi lại | **Lệch:** không gọi CẬP-NHẬT-FM, ƯỚC-LƯỢNG-FM | s03-07 ✓ | **Thiếu** | s03-13 ✓ |
| Chạy tay ngay sau, hiện dần | s03-03 ✓ về hình thức; **sai về nội dung** (xem trên) | s03-08 ✓, 8 lượt bấm | **Thiếu** | s03-14 ✓; nhảy từ $r=5$ sang $15$ mà không báo |
| Cài đặt | — | **Thiếu.** Mạch 2 (s02-07) và mạch 4 (s04-07) đều có trang này | — | **Thiếu** |
| Bất biến | — | **Thiếu**, dù s06-04 lại tổng kết "$v$: số lần $x_I$ từ $I$" như đã dạy | — | **Thiếu**, dù s06-04 tổng kết "ô $\ge f_u$; chỉ cộng" |
| Thời gian, bộ nhớ; tốt nhất/xấu nhất/trung bình | Chỉ chi phí cập nhật; thiếu chi phí truy vấn (tính $g$ trung bình, sắp $g$ số) | Chú thích "$s$ cặp, ≤ 2s phép so"; **thiếu** các trường hợp | **Thiếu** | "$mt$ bộ đếm, $t$ phép băm" ✓; **thiếu** chi phí truy vấn, tốt nhất, xấu nhất |
| Tính đúng | s03-04/05, chỉ cho nhóm cỡ 1 | s03-09 ✓; phương sai chỉ là con số | Khẳng định, không lý do | s03-15/16 ✓ |
| Cải tiến | — | s03-10 | — | **Không có** |
| Bài tập cuối mạch | — | (có ở mạch 7) | — | s03-17 ✓; **lệch:** lời giải hiện cùng lúc với câu hỏi, không có lượt bấm; dòng cuối lạc chỗ |

---

## Góp ý theo trang (ưu tiên giảm dần)

**1. s03-03 và s03-02: ví dụ phải cho thấy đúng lợi ích đã hứa** (không thêm trang)
- Giữ sáu ước lượng 4, 4, 2, 8, 16, 4. Thêm một dòng ngay dưới hình: "trung vị thô 4: đúng vì $d=4=2^2$ tình cờ là lũy thừa của 2".
- Thêm hàng thứ hai, hiện ở lượt bấm 4, cùng kiểu hình, với $d=400$ giả định:
  - Sáu ước lượng 256, 512 │ 512, 256 │ 512, 2 048.
  - Trung bình nhóm là 384, 384, 1 280. Ô 1 280 bị gạch. Trung vị **384, sai 4%**.
  - Ba thẻ so sánh bên phải: trung bình thuần 683 (sai 71%, bị 2 048 kéo); trung vị thô 512 (sai 28%, kẹt ở lũy thừa của 2, chính là trục số của s03-01); gộp 384.
- Câu ý tưởng ở s03-02 bỏ $\lambda$, viết lại: "Trung bình trong nhóm: thoát lũy thừa của 2; trung vị giữa nhóm: bỏ nhóm hỏng".
- Mã giả s03-02 thêm phần đầu có gọi lại:
  - GỘP-FM(x₁, x₂, …; h₁..h_q; g): khi $x$ đến thì R_k ← CẬP-NHẬT-FM(R_k, x) với k = 1..q.
  - Khi có truy vấn: Y[k] ← ƯỚC-LƯỢNG-FM(R_k), rồi trả GỘP-ƯỚC-LƯỢNG(Y; g).
  - Chú thích chi phí truy vấn: $q$ phép cộng và sắp $g$ số.

**2. s03-10: hoàn tất vòng rút gọn của cải tiến** (trang còn trống hơn một nửa)
- Mã giả ngắn, gọi lại TĂNG-ĐẾM của s03-07: `MỞ-BIẾN-HỒ-CHỨA(V, r, x): nếu r ≤ s: V[r] ← (x,1); ngược lại với xác suất s/r: chọn j đều trong 1..s, V[j] ← (x,1)`. Thân vòng lặp là TĂNG-ĐẾM rồi MỞ-BIẾN-HỒ-CHỨA. Truy vấn trả trung bình $r(2v-1)$ với $r$ hiện tại.
- Một dòng lý do: vị trí $i$ vào với xác suất $s/i$. Ở mỗi bước $k>i$ nó bị thay với xác suất $\tfrac sk\cdot\tfrac1s=\tfrac1k$. Tích $\tfrac si\cdot\tfrac{i}{i+1}\cdots\tfrac{r-1}{r}=\tfrac sr$, nên $I$ luôn đều trên $\{1..r\}$.
- Một dòng chi phí: $s$ cặp; mỗi phần tử một lần rút ngẫu nhiên cộng TĂNG-ĐẾM.
- Bảng chạy tay hiện dần, $s=1$, dòng mười lăm phần tử, ghi rõ "giả sử rút được":
  - $r=1$: a vào chắc chắn, ô là (a, 1).
  - $r=6$: a vào với xác suất 1/6, ô thành (a, 1).
  - $r=9$: ô thành (a, 2).
  - $r=13$: a vào với xác suất 1/13, ô thành (a, 1).
  - $r=14$: ô thành (a, 2). Ước lượng $15\cdot3=45$.

**3. Thêm trang "Cài đặt và chi phí: AMS" ngay sau s03-08** (+1 trang)
- Bảng băm từ phần tử tới danh sách biến đang theo dõi, để TĂNG-ĐẾM không phải quét cả $V$. Rút trước rồi sắp các $I_j$ để MỞ-BIẾN tốn $O(1)$.
- Mỗi biến tốn $\lceil\log_2|\mathcal U|\rceil+\lceil\log_2(r+1)\rceil$ bit.
- **Bất biến:** sau bước $i$, $v_j$ bằng số lần $x_{I_j}$ xuất hiện trong $x_{I_j..i}$. Khởi tạo khi mở biến. Duy trì nhờ tăng trước rồi mới mở. Kiểm tra trên s03-08: (c, 3) ứng với các vị trí 3, 7, 12.
- Tốt nhất và xấu nhất:
  - Thời gian: $O(1)$ khi không biến nào theo dõi $x_i$; $O(s)$ khi mọi biến cùng theo dõi một phần tử.
  - Sai số: dòng không lặp cho mọi $X=r=F_2$, phương sai 0. Dòng lặp nhiều cho lệch chuẩn cỡ $F_2$ (61% ở dòng mười lăm phần tử).
- Dòng nối cả mạch: "Lấy trung bình $s$ biến làm giảm phương sai; lấy trung vị của các trung bình nhóm (s03-02) cho xác suất sai có cận." Đây mới là chỗ trung vị của trung bình phát huy đúng vai trò, vì AMS không chệch nhưng phương sai lớn. Câu này trả lời luôn câu hỏi ở mục 2c.

**4. s03-09: thay chuỗi tổng bằng hình và giải thích 61%**
- Hình vuông 5×5 của a chia thành năm dải chữ L có diện tích 9, 7, 5, 3, 1. Mỗi dải nối bằng mũi tên tới vị trí 1, 6, 9, 13, 14 trên dòng. Cạnh đó là các hình vuông 4×4 (b), 3×3 (c), 3×3 (d), dùng lại phép ẩn dụ "diện tích = $F_2$" của s01-09.
- Chú thích: "chọn một vị trí đều tức là chọn một dải đều; nhân $r$ thì kỳ vọng bằng tổng diện tích".
- Dòng cuối: "$\mathbb E[X^2]=r\sum(2v-1)^2=15\cdot319$, nên $\mathrm{Var}=4\,785-59^2=1\,304$. Lấy trung bình $s$ biến thì lệch chuẩn chia cho $\sqrt s$: $s=3$ cho ≈ 21, nên 55 ở s03-08 lệch 4 là bình thường; $s=100$ cho 6%."
- Chuyển công thức $X$ và dòng "Trực quan" từ s03-07 sang s03-06, nơi còn chỗ. Khi đó s03-06 chứa trọn ý tưởng và s03-07 chỉ còn mã giả, đúng thứ tự.

**5. s03-01: vẽ "trung bình bị kéo"**
- Thêm biểu đồ cột nhỏ phía trên trục số 256 / 512: trục ngang là giá trị $2^R$ (1, 2, 4, …, $2^{63}$, thang log). Cột xám là xác suất 1/2, 1/4, …, giảm dần. Cột màu là "giá trị × xác suất", phẳng ở mức 1/2 qua cả 64 mức.
- Chú thích: "mức hiếm $2^{40}$ góp ngang mức 1. Có 64 mức, mỗi mức góp 1/2, cộng thêm 1 (băm toàn 0, $\rho=L$) thành 33."

**6. s03-11 và s03-12: gộp thành một trang** (−1 trang)
- Hình: thêm mũi tên "phóng to" từ ô tô đậm của mỗi dải sáu ô lên cột chồng. Ghi "hàng 1, 2, 3; $m=6$ ô".
- Cho $f_u$ một số cụ thể, ví dụ 60, để nhiễu là 44, 18, 30. Chia phần nhiễu thành khúc màu theo từng phần tử va chạm.
- Chuyển chữ "nhiễu" vào trong vùng gạch chéo, tránh trùng với vạch $f_u\le78$.
- Đưa công thức $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ vào chú thích dưới hình.
- Định nghĩa họ băm phổ dụng chuyển sang trang cài đặt Count-Min (mục 7). **Bỏ s03-12.**

**7. Thêm trang "Cài đặt và chi phí: Count-Min" ngay sau s03-14** (+1 trang)
- Định nghĩa họ phổ dụng kèm một họ cụ thể: $h_j(x)=((\alpha_jx+\beta_j)\bmod p)\bmod m$, hạt giống độc lập cho mỗi hàng. Dùng chung một hàm thì thêm hàng vô ích (s06-05).
- Bộ đếm rộng $\lceil\log_2(r+1)\rceil$ bit. Hai phác thảo cùng hàm băm gộp được bằng cộng từng ô.
- **Bất biến** "$A_j[h_j(u)]\ge f_u$": khởi tạo $0=f_u$; duy trì vì $u$ đến thì cả $t$ ô của $u$ cùng tăng.
- Chi phí: cập nhật và truy vấn mỗi lần $t$ phép băm.
- Sai số: tốt nhất là 0 khi có một hàng không va chạm (b, c, d ở s03-14); xấu nhất $\widehat f_u$ lên tới $r$; trung bình $\mathbb E[Z_j]\le r/m$.

**8. Thêm trang "Cải tiến: cập nhật bảo thủ" sau trang bảo đảm Count-Min** (+1 trang; ưu tiên thấp nhất trong các trang thêm)
- Ý tưởng: ô đã cao hơn ước lượng mới thì đã chứa nhiễu, không cần tăng thêm.
- Mã giả: `CẬP-NHẬT-BẢO-THỦ(x): e ← TRUY-VẤN-CM(x) + 1; với j = 1..t: Aⱼ[hⱼ(x)] ← max(Aⱼ[hⱼ(x)], e)`.
- Chi phí: như cũ, $2t$ lần đọc ô. Bất biến $\ge f_u$ vẫn giữ. Đổi lại, không còn gộp hai phác thảo bằng cộng từng ô được.
- Chạy lại ví dụ $2\times3$, hiện dần:
  - $r=3$, c: $A_2[1]$ giữ 1 (bản gốc lên 2).
  - $r=5$, d: $A_1[0]$ giữ 1 (bản gốc lên 2).
  - Cuối dòng: $A_1=[5,4,3]$, $A_2=[3,5,4]$, nên $\widehat f_{\mathrm a}=5$ thay cho 8; b, c, d vẫn đúng.

**9. Gộp s03-04 và s03-05** (−1 trang)
- Lượt bấm 1: bổ đề.
- Lượt bấm 2: năm chấm $W_1..W_5$ trên trục log, khoảng $G$ tô nền. Khi $M$ rơi ra ngoài thì ba chấm cùng phía được viền đỏ. Đi kèm dòng $\binom g{g_0}\eta^{g_0}\le2^g\eta^{g/2}$.
- Lượt bấm 3: hệ quả, kèm ghi chú "nhóm cỡ 1 ($g=q=21$). Nhóm cỡ $n>1$ cần thêm cận phương sai của trung bình nhóm, không chứng minh ở đây".
- Bỏ dòng "Bỏ độc lập…" vì đã có ở s06-05.

**10. Gộp s03-15 và s03-16 thành "Bảo đảm của Count-Min và ý tưởng chứng minh"** (−1 trang)
- Lượt bấm 0: định lý, kèm một dòng giải nghĩa bằng số: "$\kappa=100$: phần tử chiếm ≥ 1% dòng; $\varepsilon=0{,}1$: sai không quá 10% của mức đó".
- Lượt bấm 1: $Z_j=\sum_{u'\ne u}f_{u'}[h_j(u')=h_j(u)]$; mỗi số hạng có kỳ vọng $\le f_{u'}/m$, nên $\mathbb E[Z_j]\le r/m$. Ví dụ: $r/m=5$, thực tế $Z=3$.
- Lượt bấm 2: Markov.
- Lượt bấm 3: tích theo hàng.
- Bỏ dòng "Trực quan" vì chú thích "(1) mọi hàng cùng thất bại" đã nói đủ.
- Nếu trang quá dày, giữ hai trang riêng và bỏ trang cải tiến ở mục 8.

**11. s03-14:** thêm một hàng "6–14 │ a c d a b d c a a │ (lược)" trước hàng 15, như cách s02-06 ghi "6–15". Ở lượt bấm cuối, thay hai mảng bằng lưới $2\times3$ có cột chồng màu theo phần tử, ví dụ ô (1, 0) = a(5) + d(3). Khi đó "nhiễu từ d, c" và "b, c, d đúng" nhìn thấy được ngay trên hình.

**12. s03-17:**
- Lời giải hiện ở lượt bấm 1.
- Thêm câu hỏi phụ ở lượt bấm 2: "$r=10^9$: được sai $10^6$ lượt. Ước lượng $\widehat f_u=500$ có tin được không?" Câu này cho thấy Count-Min chỉ có ích cho phần tử lớn.
- Đổi dòng cuối thành chuyển tiếp có nhãn: "Chuyển tiếp: Count-Min cho $f_{\mathrm a}=5$ trên cả dòng; 'a trong 8 vị trí cuối' (= 3, s01-06) cần nhớ vị trí, xem mạch 4."

**13. s03-00:** phụ đề nói ra sợi chỉ chung: "Nhiều bản ngẫu nhiên độc lập, mỗi đại lượng một cách gộp: trung vị của trung bình cho $F_0$, trung bình cho $F_2$, cực tiểu cho $f_u$."

**14. Chi tiết nhỏ:**
- s03-06: ghi "$v=4$, kể cả vị trí $I$".
- s03-08: thay dòng TeX gạch dưới bằng dòng ô vuông như s03-06, ô 3, 8, 13 viền đậm.
- s03-10: viết "$\min(1,s/r)$".
- s03-11: "$f_u$ đúng cần $d$ bộ đếm" đổi thành "mỗi phần tử khác nhau một bộ đếm", tránh nhầm với phần tử d của s03-14.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang, đúng bằng trần**. Mạch 7 là bài tập trên lớp nên không tính.

| Thay đổi | Số trang |
|---|---|
| Gộp s03-04 với s03-05 (mục 9) | −1 |
| Bỏ s03-12: công thức vào s03-11, định nghĩa vào trang cài đặt Count-Min (mục 6) | −1 |
| Gộp s03-15 với s03-16 (mục 10) | −1 |
| Thêm "Cài đặt và chi phí: AMS" sau s03-08 (mục 3) | +1 |
| Thêm "Cài đặt và chi phí: Count-Min" sau s03-14 (mục 7) | +1 |
| Thêm "Cải tiến: cập nhật bảo thủ" (mục 8) | +1 |
| s03-00/01/02/03/06/07/08/09/10/11/14/17 sửa tại chỗ | 0 |
| **Mạch 3 sau sửa** | **18 trang, tổng vẫn 72** |

Ghi chú ngoài phạm vi:
- Bảng s01-10 không có dòng ứng dụng nào cho $F_2$.
- s06-02 ghi "21 hàm, lệch quá 8 lần ≤ 0,0029" cạnh "trung bình nhóm, trung vị", trong khi cận này chỉ chứng minh cho nhóm cỡ 1.

---

## Chấm điểm

Tôi giữ nguyên các điểm so với lần trước:
- Ba bổ sung (s03-01, s03-03, s03-10) có giúp, nhưng s03-10 vẫn không kể lại được trọn.
- Ví dụ s03-03 vẫn nghiêng về phía bất lợi cho cách gộp.
- Các lỗi trình tự (cài đặt, bất biến, ý tưởng đặt trước bổ đề, định nghĩa chen trước mã giả) còn nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

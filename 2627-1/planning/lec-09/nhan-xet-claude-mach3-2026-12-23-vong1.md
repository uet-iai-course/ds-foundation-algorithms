# Nhận xét của Claude CLI (thay Codex): mạch 3 "Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 18 trang (lec09-s03-00, lec09-s03-01, lec09-s03-02, lec09-s03-03, lec09-s03-04, lec09-s03-05, lec09-s03-06, lec09-s03-07, lec09-s03-08, lec09-s03-09, lec09-s03-10, lec09-s03-11, lec09-s03-12, lec09-s03-13, lec09-s03-14, lec09-s03-15, lec09-s03-16, lec09-s03-17).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Gộp ước lượng, biến AMS và phác thảo Count-Min" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/3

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
# Mạch 3 (lec09-s03): góp ý trình bày từ góc nhìn sinh viên

## Kể lại như sinh viên

Phần này tôi kể lại chỉ từ ảnh và chữ trên mặt trang. Tôi coi như mình đã học mạch 1–2: đã biết FM, $R$, $2^R$, ngưỡng hai phía với $\lambda$, dòng mười lăm phần tử và $F_2=59$. Chỗ nào trang không đủ để kể, tôi ghi **không rút ra được từ trang chiếu**.

### 1. Ý đồ của phần này

Một bản Flajolet–Martin cho ước lượng rất thô: với $d=4$ mà ra 2, 8 hay 16, và kết quả luôn là lũy thừa của 2. Phần này chạy nhiều bản độc lập rồi gộp lại cho sai số hẹp hơn (lec09-s03-00 → s03-05). Sau đó phần này chuyển sang hai câu hỏi đếm còn lại của mạch 1: mức lặp $F_2$ được ước lượng bằng biến AMS (s03-06 → s03-10), tần suất $f_u$ của từng phần tử được ước lượng bằng phác thảo Count-Min (s03-11 → s03-17). Phần kết thúc bằng bài chọn tham số Count-Min.

Chỗ tôi không kể được: vì sao ba chủ đề này nằm chung một mạch. Tôi đoán sợi chỉ chung là "nhiều bản ngẫu nhiên độc lập, gộp bằng trung vị, trung bình hoặc cực tiểu". Trang s03-00 chỉ ngầm gợi ý điều này, không trang nào nói ra.

### 2. Từng phương pháp

**a) Gộp ước lượng: trung vị của các trung bình nhóm (s03-01 → s03-03)**
- *Ý tưởng:* lấy trung bình trong từng nhóm nhỏ ước lượng, rồi lấy trung vị giữa các nhóm.
- *Các bước:* có $q$ ước lượng $Y_1,\dots,Y_q$. Chia chúng thành $g$ nhóm liên tiếp, mỗi nhóm $n=q/g$ ước lượng. Lấy trung bình từng nhóm, sắp các trung bình tăng dần, trả về giá trị đứng giữa. Việc $q$ ước lượng đến từ $q$ bản FM chạy song song trên cùng một dòng thì tôi chỉ suy ra được từ dòng chú thích "q lần CẬP-NHẬT-FM mỗi phần tử" (s03-02). Mã giả không gọi FM.
- *Vì sao giải được:* một giá trị quá lớn như 16 chỉ làm hỏng một nhóm và trung vị bỏ nhóm đó. Lấy trung bình thì sinh ra giá trị như 5, không còn bị kẹt ở lũy thừa của 2.
- *Khác trước:* FM dùng một hàm băm. Ở đây dùng nhiều hàm và có hai tầng gộp.
- **Không rút ra được từ trang chiếu:**
  - s03-01: vì sao "trung bình bị kéo" là vấn đề. Trang chỉ tính $\mathbb E[2^R]=33$ khi $d=1$. Trang không nói ra kết luận: lấy trung bình rất nhiều bản FM thì kết quả tiến về 33 chứ không về 1.
  - s03-02, s03-03: cỡ nhóm $n$ chọn bằng bao nhiêu, và vì sao trung bình trong nhóm nhỏ lại không bị kéo như trung bình cả $q$ ước lượng.
  - s03-03: tự tính thì trung vị thô của sáu giá trị 2, 4, 4, 4, 8, 16 là 4, đúng bằng $d$. Gộp nhóm lại cho 5, tệ hơn. Trang không giải thích.

**b) Mẹo trung vị (s03-04, s03-05)**
- *Ý tưởng:* trung vị chỉ rơi ra ngoài khoảng tốt khi ít nhất một nửa số giá trị cùng rơi ra ngoài.
- *Lập luận:* mỗi giá trị ra ngoài với xác suất nhỏ và các giá trị độc lập. Vì vậy xác suất để nửa số giá trị cùng ra ngoài giảm theo hàm mũ khi tăng số giá trị. Nếu các giá trị trùng nhau thì không giảm.
- **Không rút ra được:**
  - s03-04: hệ quả áp bổ đề trực tiếp cho $q$ ước lượng FM, tức nhóm cỡ 1. Bảo đảm cho thuật toán trung bình nhóm ở s03-02 không có. Tôi không biết thuật toán có nhóm cỡ $n>1$ được bảo đảm gì.
  - s03-05: chứng minh chỉ xét trường hợp $M$ ở bên trái $G$. Phía phải và việc cộng hai phía tôi phải tự đoán.

**c) Biến AMS khi biết độ dài dòng (s03-06 → s03-09)**
- *Ý tưởng:* chọn ngẫu nhiên một vị trí, đếm phần tử ở đó xuất hiện bao nhiêu lần từ vị trí đó về sau, rồi phóng lên thành ước lượng $F_2$.
- *Các bước:*
  1. Trước khi đọc dòng, rút $s$ vị trí đều.
  2. Đọc từng phần tử. Trước hết, mọi biến đang theo dõi phần tử này tăng đếm thêm 1.
  3. Sau đó, nếu vị trí hiện tại là vị trí đã rút thì mở biến mới với đếm 1. Làm theo thứ tự này để không đếm đôi.
  4. Hết dòng, mỗi biến báo $r(2v-1)$, rồi lấy trung bình các biến.
- *Vì sao đúng:* các vị trí của $u$ cho các số lẻ $1,3,\dots,2f_u-1$, cộng lại được $f_u^2$. Mỗi vị trí được chọn với xác suất $1/r$ nên nhân thêm $r$. Trung bình đúng bằng $F_2$, ví dụ $59$ ở s03-09.
- *Khác FM:* lấy mẫu vị trí thay vì băm, ước lượng $F_2$ thay vì $F_0$, và không chệch. Cách gộp là trung bình, không phải trung vị.
- **Không rút ra được:**
  - s03-09: con số 61% từ đâu ra, và cần bao nhiêu biến để đạt sai số cho trước. "100 biến: 6%" gợi ý quy luật $1/\sqrt s$ nhưng trang không nói.
  - s03-07: vì sao AMS không dùng cách gộp trung vị của trung bình vừa học.

**d) Biến AMS khi chưa biết độ dài (s03-10)**
- *Ý tưởng:* giữ các vị trí được chọn "như hồ chứa $s$ ô".
- *Các bước:* **không rút ra được từ trang chiếu (s03-10).** Hồ chứa chưa được dạy ở mạch nào trước. Trang không nói phần tử thứ $r$ được nhận với xác suất bao nhiêu, ô $j$ được chọn thế nào, và vì sao mỗi vị trí ở lại với xác suất $s/r$.
- *Phần mở rộng $F_p$:* nhờ gợi ý $2v-1=v^2-(v-1)^2$, tôi đoán được rằng tổng theo các vị trí của $u$ triệt tiêu dần, còn lại $f_u^p$.

**e) Phác thảo Count-Min (s03-11 → s03-17)**
- *Ý tưởng:* các phần tử dùng chung bộ đếm. Mỗi ô của $u$ là tần suất thật cộng nhiễu, nên lấy ô nhỏ nhất.
- *Các bước:* bảng có $t$ hàng, mỗi hàng $m$ ô và một hàm băm riêng. Khi một phần tử đến, ở mỗi hàng cộng 1 vào ô mà hàm băm chỉ tới. Khi hỏi về $u$, đọc ô của $u$ ở từng hàng và trả về số nhỏ nhất.
- *Vì sao giải được:* ô chỉ được cộng nên không bao giờ nhỏ hơn $f_u$. Phần dư là của những phần tử khác trùng ô. Muốn ước lượng thừa nhiều thì mọi hàng phải cùng bị nhiễu nhiều, và vì các hàng độc lập nên điều đó hiếm.
- *Khác trước:* trả lời cho từng phần tử, sai một phía, gộp bằng cực tiểu. So với đếm đúng: dùng $mt$ ô thay cho $d$ bộ đếm.
- *Chỗ yếu:* nhìn riêng hình s03-11, tôi không thấy được đây là ba hàng của một bảng và ai chung ô với ai. Tôi chỉ hiểu điều này nhờ bảng chạy tay ở s03-14.

### 3. Các công thức chính

| Công thức (trang) | Kể lại từng thành phần | Chỗ không rút ra được |
|---|---|---|
| $\mathbb E[2^R]=\sum 2^\ell\cdot2^{-(\ell+1)}+2^L2^{-L}=L/2+1$ (s03-01) | (1) giá trị ước lượng khi đuôi dài $\ell$; (2) xác suất đuôi dài đúng $\ell$; cộng lại ra kỳ vọng, 33 khi $L=64$ dù $d=1$ | Số hạng $2^L\cdot2^{-L}$ không được chú thích. Phải nhớ lại ĐỘ-DÀI-ĐUÔI($0^L$)$=L$ ở mạch 2. Ý then chốt "mỗi mức góp đúng 1/2 vào trung bình" không được nói (s03-01) |
| $\Pr[M\notin G]\le(4\eta)^{g/2}$ (s03-04, s03-05) | $\eta$: xác suất một giá trị ra ngoài $G$; $\binom{g}{g_0}$: số cách chọn nửa số giá trị cùng ra ngoài; $\eta^{g_0}$: chúng cùng ra ngoài; $\binom{g}{g_0}\le 2^g$ cho ra số 4 | Đủ để kể lại, trừ phía phải của $G$ (s03-05) |
| $G=(d/\lambda,\lambda d)$, $\eta=1/\lambda+e^{-\lambda/2}$ (s03-04) | (1) xác suất cao quá $\lambda$ lần, (2) xác suất thấp quá $\lambda$ lần, lấy từ ngưỡng hai phía của mạch 2 | Đủ |
| $X=r(2v_I-1)$ (s03-07) | $r$ bù xác suất chọn $1/r$; $v_I$: số lần xuất hiện ở hậu tố; $2v-1$: số lẻ để các vị trí của $u$ cộng thành $f_u^2$ | Đủ |
| $\mathbb E[X]=\sum_u\sum_{v=1}^{f_u}(2v-1)=F_2$ (s03-09) | Gom các vị trí theo phần tử; $9+7+5+3+1=25$… tổng 59 | Đủ. Con số 61% thì không rút ra được |
| $\mathbb E[r(v_I^p-(v_I-1)^p)]=F_p$ (s03-10) | Hiệu hai lũy thừa liên tiếp, tổng theo các vị trí của $u$ còn lại $f_u^p$ | Tạm đủ nhờ dòng "vì $2v-1=\dots$" |
| $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ (s03-12) | Ô gồm tần suất thật và nhiễu va chạm; lấy min để ít nhiễu nhất | Đủ |
| $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$, $\Pr[\widehat f_u\ge f_u+\varepsilon r/\kappa]\le2^{-t}$ (s03-15) | $r/\kappa$: mức của phần tử chiếm $1/\kappa$ dòng; $\varepsilon$: tỉ lệ được sai của mức đó; mỗi hàng thêm vào làm cận giảm một nửa | Vì sao cần hai tham số $\kappa$, $\varepsilon$ thay vì một tỉ lệ duy nhất (s03-15) |
| $\mathbb E[Z_j]\le r/m$, $\Pr[Z_j\ge2r/m]\le1/2$ (s03-16) | Markov với ngưỡng gấp đôi kỳ vọng; hệ số 2 trong $m$ đến từ đây | Bước "phổ dụng cho $\mathbb E[Z_j]\le r/m$": trang không viết $Z_j$ là tổng tần suất của các phần tử khác trùng ô (s03-16) |

**Những chỗ cần sửa trước hết:**
1. s03-10: không kể lại được AMS khi chưa biết độ dài.
2. s03-02/03/04: bảo đảm và cỡ nhóm của "trung bình nhóm" không có; ví dụ $d=4$ phản tác dụng.
3. s03-01: thiếu câu kết "trung bình nhiều bản → 33".
4. s03-09: con số 61% treo lơ lửng.
5. s03-16: bước $\mathbb E[Z_j]\le r/m$.

---

## Đối chiếu trình tự NT-DSFA-14

Vai trò từng phần trong mạch:
- **Gộp ước lượng** là cải tiến của FM, chỉ cần đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp.
- **AMS** và **Count-Min** là thuật toán chính (có trong mục tiêu ở s01-03), phải đi đủ vòng.
- **AMS chưa biết $r$** là cải tiến, đi vòng rút gọn.

| Bước chuẩn | Gộp ước lượng (rút gọn) | AMS (đủ vòng) | AMS chưa biết $r$ (rút gọn) | Count-Min (đủ vòng) |
|---|---|---|---|---|
| Bài toán / ví dụ / ứng dụng | Có ở mạch 1–2 ✓ | Nhắc lại ở s03-06 ✓. Ứng dụng của $F_2$ **không có** trong bảng s01-10 (lỗi thuộc mạch 1) | — | Nhắc lại ở s03-11 ✓; ứng dụng Redis CMS ở s01-10 ✓ |
| Tính chất bài toán | Lý do cần cải tiến: s03-01 ✓ | **Thiếu** cận dưới hay lý do đếm đúng tốn kém cho $F_2$ | — | "$f_u$ đúng cần $d$ bộ đếm" (s03-11), không có lập luận |
| Ý tưởng | **Lệch:** chỉ một dòng ở đầu s03-02, lại dùng $\lambda$ và "hiếm lệch" của bổ đề hai trang sau | s03-06 ✓ | Một câu ở s03-10 | s03-11 ✓; s03-12 trộn định nghĩa với ý tưởng |
| Mã giả có hàm con, có gọi lại | s03-02 có hàm con. **Lệch:** không gọi CẬP-NHẬT-FM hay ƯỚC-LƯỢNG-FM, không thấy $q$ bản chạy song song | s03-07 ✓ | **Thiếu mã giả** | s03-13 ✓ |
| Chạy tay ngay sau, hiện dần | s03-03 ✓ hiện dần. **Lệch về nội dung:** ví dụ không cho thấy lợi ích đã nêu | s03-08 ✓, 8 lượt bấm | **Thiếu** | s03-14 ✓, 7 lượt bấm (bỏ qua $r=6..14$) |
| Cài đặt | — | **Thiếu** (chỉ có chú thích trong mã) | — | **Thiếu** |
| Đánh giá: bất biến | — | **Thiếu** bất biến "$v_j$ = số lần $x_{I_j}$ trong $x_{I_j..i}$" | — | Đẳng thức $f_u+Z_j$ ở s03-12 chưa được gọi là bất biến, thiếu khởi tạo và duy trì |
| Đánh giá: tính đúng | Mẹo trung vị s03-04/05 ✓, nhưng chỉ cho nhóm cỡ 1 | Không chệch s03-09 ✓; phương sai chỉ là con số | Một câu "kỳ vọng vẫn là $F_2$" | s03-15/16 ✓ |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | Chú thích "q lần, 7q bit" ✓; thiếu chi phí sắp trung vị | Chỉ "s cặp; ≤ 2s phép so"; **thiếu** các trường hợp | **Thiếu** độ phức tạp | "$mt$ bộ đếm, $t$ phép băm" ✓; **thiếu** tốt nhất (không va chạm) và xấu nhất ($\widehat f_u$ tới $r$) |
| Cải tiến | — | s03-10 | — | **Không có** (ví dụ cập nhật bảo thủ) |
| Bài tập cuối mạch | — | — | — | s03-17 ✓; dòng cuối lạc chỗ |

Các chỗ lệch thứ tự cụ thể:
- **s03-02 đi trước s03-04:** câu ý tưởng "Trung vị: hiếm lệch quá $\lambda$ lần" dựa vào bổ đề chưa được phát biểu.
- **s03-12 đặt định nghĩa họ băm phổ dụng trước mã giả.** Định nghĩa này chỉ cần cho định lý ở s03-15. Đặt sớm làm đứt mạch từ ý tưởng (s03-11) sang mã giả (s03-13).
- **s03-07 gom quá nhiều thứ:** công thức $X$ (ý tưởng), dòng "Trực quan" (thực chất là lập luận tính đúng, lặp lại ở s03-09) và mã giả cùng một trang.
- **s03-17, dòng "Đếm cả dòng: $f_a=5$; 8 vị trí cuối: 3":** không liên quan tới câu hỏi chọn tham số. Đây là câu chuyển sang DGIM nhưng không ghi là chuyển tiếp.

---

## Góp ý theo trang (ưu tiên giảm dần)

**1. s03-10: viết lại thành trang cải tiến rút gọn đúng chuẩn.** Trang hiện còn nửa trống, đủ chỗ.
- Thay hai câu hiện có bằng mã giả ngắn có tên hàm, gọi lại TĂNG-ĐẾM của s03-07:
  `MỞ-BIẾN-HỒ-CHỨA(V, r, x): nếu r ≤ s: V[r] ← (x,1); ngược lại, với xác suất s/r: chọn j đều trong {1..s}, V[j] ← (x,1)`.
- Thêm một dòng lý do: vị trí $i$ được nhận với xác suất $s/i$. Mỗi bước sau đó nó sống sót với xác suất $1-1/k$. Tích các xác suất triệt tiêu dần, còn lại $s/r$.
- Thêm một dòng chi phí: $s$ cặp, $O(1)$ phép rút ngẫu nhiên mỗi phần tử.
- Hình hiện dần, dùng lại dòng mười lăm phần tử với $s=1$: ở $r=13$ phần tử a được nhận với xác suất $1/13$; sau đó bộ đếm của a thành 2.
- Phần $F_p$ giữ nguyên ở cuối trang.

**2. s03-01: nói ra kết luận "trung bình bị kéo" và vẽ nó.**
- Thêm một biểu đồ cột nhỏ cạnh công thức. Trục ngang là giá trị $2^R$ theo thang log: 1, 2, 4, …, $2^{64}$. Cột cao là xác suất: 1/2, 1/4, 1/8, … Trên mỗi cột ghi "giá trị × xác suất = 1/2".
- Chú thích: "64 mức, mỗi mức góp 1/2, cộng thêm 1 → 33. Trung bình nhiều bản FM tiến về 33, không về 1."
- Chú thích số hạng $2^L\cdot2^{-L}$ là "băm toàn 0".
- Giữ trục số $d=400$ / 256 / 512. Hình này rất tốt.

**3. s03-03: ví dụ phải cho thấy đúng lợi ích đã hứa.**
- Giữ sáu ước lượng 4, 4, 2, 8, 16, 4 để nối với mạch 2.
- Thêm lượt bấm thứ tư với ba cột so sánh: trung bình thuần 6,33 (bị kéo); trung vị thô 4 (đúng vì $4=2^2$ tình cờ); trung vị của trung bình nhóm 5.
- Thêm một dòng nối về s03-01: "nếu $d=400$ và sáu bản cho 256, 512, 512, 256, 512, 256 thì trung vị thô kẹt ở 256 hoặc 512 (sai ≥ 28%); trung bình nhóm cho 384, 384, 384 → 384, sai 4%."
- Như vậy sinh viên thấy cả hai tác dụng: bỏ được giá trị ngoại lai và thoát lũy thừa của 2.

**4. s03-02 và s03-04: khớp mã giả với bảo đảm.**
- Mã giả: thêm hàm gọi lại `với k = 1..q: Y[k] ← ƯỚC-LƯỢNG-FM(R_k)`, với $R_k$ được cập nhật bằng CẬP-NHẬT-FM của hàm băm $h_k$, để thấy $q$ bản FM chạy song song trên cùng dòng.
- Câu ý tưởng ở đầu trang bỏ "$\lambda$". Viết: "Trung vị bỏ nhóm hỏng; trung bình trong nhóm cho số không phải lũy thừa của 2."
- s03-04: thêm một dòng "Hệ quả ứng với nhóm cỡ 1 ($g=q=21$). Nhóm cỡ $n>1$ thoát lũy thừa của 2 nhưng cần cận phương sai (HyperLogLog làm việc này), không chứng minh ở đây." Như vậy con số 21 hàm ở s06-03 khớp với mã giả.

**5. Gộp s03-04 và s03-05 thành một trang** (giải phóng một trang cho đề xuất 8).
- Lượt bấm 1: bổ đề.
- Lượt bấm 2: hình năm chấm $W_1..W_5$ trên trục log, khoảng $G$ tô nền. Khi $M$ rơi trái $G$ thì ba chấm bên trái được viền đỏ. Chú thích sửa thành "ra **ngoài** $G$" để phủ cả hai phía. Đi kèm dòng $\binom{g}{g_0}\eta^{g_0}\le(4\eta)^{g/2}$.
- Lượt bấm 3: hệ quả rút về một dòng số: $\lambda=8$, $\eta\approx0{,}143$, $q=21$ → 0,0029.
- Bỏ dòng "Bỏ độc lập…" vì đã có ở s06-05.

**6. s03-09: thay chuỗi tổng bằng hình các dải chữ L, nối với hình vuông diện tích ở s01-09.**
- Hình vuông $5\times5$ của a được chia thành năm dải hình chữ L có diện tích 9, 7, 5, 3, 1. Mỗi dải gắn mũi tên về vị trí 1, 6, 9, 13, 14 của a trên dòng.
- Cạnh đó là các hình vuông 4×4 (b), 3×3 (c), 3×3 (d).
- Chú thích: "chọn một vị trí đều = chọn một dải chữ L đều; nhân $r$ → kỳ vọng = tổng diện tích = $F_2$."
- Dòng 61%: thêm "$\mathrm{Var}[X]=\frac1r\sum r^2(2v-1)^2-F_2^2$; ở đây $\sqrt{1\,304}\approx36\approx61\%$ của 59; $s$ biến chia độ lệch chuẩn cho $\sqrt s$: $s=100$ → 6%."
- Bỏ dòng "Trực quan" ở s03-07 vì trùng nội dung. Chỗ trống dành cho chú thích công thức $X$.

**7. s03-11: vẽ bảng thật rồi "phóng to" các ô.**
- Bên trái: bảng $3\times6$, ô của $u$ ở mỗi hàng tô đậm. Các phần tử khác có ô trùng được tô màu riêng: hàng 1 trùng với ba phần tử, hàng 2 với một phần tử, …
- Bên phải: ba cột chồng như hiện tại, phần nhiễu chia khúc theo màu từng phần tử va chạm.
- Sửa nhãn "nhiễu": hiện nhãn đặt ngang vạch nét đứt $f_u\le78$, dễ đọc nhầm vạch đó là mức nhiễu.
- Gộp công thức $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ của s03-12 vào chú thích dưới hình.
- Chuyển định nghĩa họ băm phổ dụng sang đầu s03-15, nơi định lý cần nó. **s03-12 bị bỏ.**

**8. Thêm trang "Cài đặt và chi phí: AMS" ngay sau s03-08.**
- Bảng phần tử → danh sách biến đang theo dõi, để TĂNG-ĐẾM tốn $O(1)$ trung bình. Nếu duyệt cả $V$ thì xấu nhất $O(s)$ mỗi phần tử.
- Rút trước và sắp tăng các $I_j$.
- Mỗi biến tốn $\lceil\log_2|\mathcal U|\rceil+\lceil\log_2(r+1)\rceil$ bit.
- Bất biến: "sau bước $i$, $v_j$ = số lần $x_{I_j}$ trong $x_{I_j},\dots,x_i$". Khởi tạo khi mở biến; duy trì nhờ tăng trước rồi mới mở. Kiểm tra trên bảng s03-08: (c, 3) ứng với các vị trí 3, 7, 12.
- Một dòng nối: "muốn xác suất sai có cận thì gộp các biến AMS bằng trung vị của trung bình (s03-02)". Câu này nối ba phần của mạch với nhau.

**9. Thêm trang "Cài đặt Count-Min: điểm cần lưu ý" ngay sau s03-14.**
- Chọn $h_j(x)=((\alpha_jx+\beta_j)\bmod p)\bmod m$, hạt giống mỗi hàng độc lập. Nếu dùng chung một hàm cho mọi hàng thì thêm hàng không giúp gì (đã có ở s06-05).
- Bộ đếm rộng $\lceil\log_2(r+1)\rceil$ bit.
- Gộp hai phác thảo cùng hàm băm bằng cộng từng ô.
- Tốt nhất: có một hàng không va chạm thì trả đúng, như b, c, d ở s03-14. Xấu nhất: mọi hàng trùng ô với phần tử lớn, $\widehat f_u$ tới $r$.
- Cải tiến rút gọn, một dòng ý tưởng và một dòng mã giả: cập nhật bảo thủ, chỉ tăng những ô đang bằng giá trị nhỏ nhất. Cùng bộ nhớ, nhiễu nhỏ hơn.

**10. s03-14:** ở lượt bấm cuối, thêm hình lưới $2\times3$ với mỗi ô là cột chồng màu theo phần tử. Ví dụ hàng 1, ô 0 = a(5) + d(3). Như vậy câu "nhiễu từ d, c" và "b, c, d đúng" hiện ra ngay trên hình.

**11. s03-15 và s03-16.**
- s03-15: giải thích $\kappa$, $\varepsilon$ bằng số: "$\kappa=100$: phần tử chiếm ≥ 1% dòng; $\varepsilon=0{,}1$: sai không quá 10% của mức 1% đó." Thêm một thanh dài $r$ với đoạn $r/\kappa$ và dải sai $\varepsilon r/\kappa$.
- s03-16: thêm một dòng trước Markov: "$Z_j=\sum_{u'\ne u}f_{u'}\cdot[h_j(u')=h_j(u)]$, mỗi số hạng có kỳ vọng $\le f_{u'}/m$ → $\mathbb E[Z_j]\le r/m$."

**12. s03-17:**
- Thêm câu hỏi phụ ở lượt bấm 2: "$r=10^9$: sai cho phép $10^6$ lượt. Ước lượng $f_u=500$ có tin được không?" Câu hỏi này cho thấy Count-Min chỉ hữu ích cho phần tử lớn.
- Đổi dòng cuối thành chuyển tiếp có nhãn: "Chuyển tiếp: Count-Min trả $f_\mathrm a=5$ cho cả dòng; 'a trong 8 vị trí cuối' (= 3, s01-06) cần cấu trúc nhớ vị trí → mạch 4."

**13. s03-00:** nói ra sợi chỉ chung trong dòng phụ đề: "Nhiều bản ngẫu nhiên độc lập, gộp đúng cách: trung vị của trung bình cho $F_0$, trung bình cho $F_2$, cực tiểu cho $f_u$."

**14. Ký hiệu.**
- $d$ vừa là số phần tử phân biệt vừa là tên phần tử d. Ở s03-11, "$f_u$ đúng cần $d$ bộ đếm" đứng gần bảng có phần tử d (s03-14). Nên in tên phần tử bằng chữ đứng, có nền ô, như ở s03-06.
- s03-08: gạch dưới các vị trí 3, 8, 13 trên dòng chữ TeX quá mảnh, chỉ số bị lệch dòng. Nên dùng lại hình dòng ô vuông của s03-06, ô 3, 8, 13 viền đậm.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang, đúng bằng trần** (tôi coi mạch 7 là bài tập trên lớp, không tính vào phần giảng). Mọi trang thêm phải được bù:

| Thay đổi | Số trang |
|---|---|
| Thêm trang "Cài đặt và chi phí: AMS" (đề xuất 8) | +1 |
| Gộp s03-04 với s03-05 (đề xuất 5) | −1 |
| Thêm trang "Cài đặt Count-Min" (đề xuất 9) | +1 |
| Bỏ s03-12: công thức vào s03-11, định nghĩa vào s03-15 (đề xuất 7) | −1 |
| s03-10 viết lại, s03-01/03/09/14/16/17 sửa tại chỗ | 0 |
| **Mạch 3 sau sửa** | **18 trang, tổng vẫn 72** |

Ghi chú ngoài phạm vi: bảng ứng dụng s01-10 không có dòng nào cho $F_2$ (ví dụ ước lượng kích thước phép nối hay độ lệch tải). Vì vậy sinh viên không biết AMS dùng ở đâu trong hệ thống thật. Nên thêm một dòng ở s01-10, không thêm ở mạch 3.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

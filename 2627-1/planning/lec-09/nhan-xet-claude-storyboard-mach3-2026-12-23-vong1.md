# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `022f7c2` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 3, Bài 09: gộp ước lượng, biến AMS và phác thảo Count-Min (đọc theo góc nhìn sinh viên)

Phạm vi: 18 trang, từ `lec09-s03-00` tới `lec09-s03-17`. Bài rà dựa trên `storyboard-mach.md`, đối chiếu với `storyboard-chung.md` và ghi chú §3 (`ghi-chu.md`, dòng 505–982).

---

## 1. Kể lại như sinh viên

Phần này chỉ dùng chữ trong mục "Mặt trang" và hình dự kiến. Ghi chú diễn giả không được dùng.

### 1.1 Ý đồ của mạch

Ở mạch trước, một hàm băm cho một ước lượng thô của số phần tử phân biệt. Mạch này làm ba việc. Thứ nhất, nó gộp nhiều hàm băm để ước lượng chụm hơn: trung bình trong từng nhóm, rồi lấy trung vị (`s03-00`). Thứ hai, nó dựng biến AMS để đo mức lặp $F_2$, vì hai dòng cùng $F_0=11$ có thể có $F_2$ là 910 hay 8 110 (`s03-06`). Thứ ba, nó dựng phác thảo Count-Min để ước lượng tần suất từng phần tử mà không cần $d$ bộ đếm (`s03-11`).

Chỗ không kể lại được: vì sao phải gộp. Trên mặt trang của mạch 3 không có kết quả của mạch 2 nói rằng một hàm băm chỉ cho lũy thừa của 2. Cũng không có số liệu cho thấy ba hàm khác trên cùng dòng cho 2, 8, 16 khi $d=4$. **Không rút ra được từ trang chiếu (`s03-01`)**: sinh viên thấy ngay "trung bình bị kéo" mà không biết vấn đề ban đầu cần giải là gì.

### 1.2 Từng phương pháp

**a) Gộp ước lượng (GỘP-ƯỚC-LƯỢNG)**

- *Ý tưởng một câu:* chia các ước lượng thành nhóm, lấy trung bình mỗi nhóm, rồi lấy trung vị của các trung bình nhóm (`s03-02`).
- *Các bước:*
  1. Có $q$ ước lượng từ $q$ hàm băm độc lập.
  2. Chia chúng thành $g$ nhóm liền nhau bằng nhau, $g$ lẻ.
  3. Lấy trung bình mỗi nhóm.
  4. Sắp $g$ trung bình tăng dần và trả số đứng giữa.

  Với sáu số 4, 4, 2, 8, 16, 4 và $g=3$: các trung bình nhóm là 4, 5, 10, trung vị là 5 (`s03-03`).
- *Vì sao giải được vấn đề.* Từ `s03-01` sinh viên biết hai khuyết tật. Trung bình bị giá trị hiếm kéo: kỳ vọng là 33 thay cho 1. Trung vị bị kẹt ở lũy thừa của 2: sai ít nhất 28% khi $d=400$.
  - Khuyết tật "bị kéo" được chữa: `s03-03` nói "16 chỉ làm hỏng một nhóm; trung vị bỏ qua nhóm đó".
  - Khuyết tật "bị kẹt" thì **không rút ra được từ trang chiếu (`s03-02`, `s03-03`)**. Không trang nào nói trung bình trong nhóm không còn là lũy thừa của 2. Sinh viên phải tự để ý rằng 5 không phải lũy thừa của 2.
  - Sinh viên dễ thắc mắc thêm: riêng $h^{(1)}$ đã cho đúng 4, sao gộp lại ra 5, kém hơn? Trang không trả lời. Ý cần nói là gộp không phụ thuộc may rủi của một hàm, vì sáu hàm riêng lẻ trải từ 2 tới 16.
- *Khác phương pháp trước:* Flajolet–Martin dùng một hàm băm. Ở đây là nhiều hàm độc lập, gộp theo hai tầng.

**b) Mẹo trung vị (bảo đảm cho phép gộp)**

- *Ý tưởng:* trung vị chỉ hỏng khi quá nửa số giá trị hỏng (`s03-04`, dòng "Trực quan.").
- *Lập luận:* nếu trung vị nằm bên trái khoảng tốt thì nó và mọi giá trị đứng trước nó cũng nằm bên trái, tức ít nhất một nửa. Cận hợp trên các cách chọn nửa đó. Độc lập cho phép nhân các xác suất (`s03-05`).
- *Chỗ không kể lại được:*
  - Ở Hệ quả, khoảng tốt $G$ là gì, $\lambda$ đo gì, và $\eta=1/\lambda+e^{-\lambda/2}$ lấy từ đâu (hai phía của Định lý 09.11). **Không rút ra được từ trang chiếu (`s03-04`).**
  - Hệ quả phát biểu cho trung vị **thuần** của các $Y_j$, ứng với $g=q$. Đó chính là phép gộp mà `s03-01` vừa chê là bị kẹt. Trang không nói cận vẫn đúng cho trung bình nhóm, cũng không giải thích vì sao bị kẹt sai 28% mà vẫn "trong 8 lần". **Không rút ra được từ trang chiếu (`s03-04`).** Sinh viên sẽ hỏi: thế bảo đảm này là của thuật toán nào?
  - Bộ nhớ của phép gộp (21 hàm, 147 bit) có ở bảng mạch nhưng không có trên mặt trang nào của mạch 3.

**c) Biến AMS (AMS-BIẾT-ĐỘ-DÀI)**

- *Ý tưởng một câu:* chọn ngẫu nhiên một vị trí, rồi đếm phần tử ở vị trí đó xuất hiện bao nhiêu lần từ đó về sau (`s03-06`, hình H9).
- *Các bước:*
  1. Rút trước $s$ vị trí.
  2. Đọc dòng. Với mỗi phần tử, trước tiên tăng bộ đếm của các biến đang giữ phần tử đó. Sau đó, nếu vị trí hiện tại là vị trí đã rút, mở một biến mới với bộ đếm 1.
  3. Hết dòng, mỗi biến cho $r(2v-1)$; trả trung bình của chúng (`s03-07`).

  Trên dòng mười lăm phần tử với ba vị trí 3, 8, 13 được 75, 45, 45. Trung bình là 55, còn $F_2$ thật là 59 (`s03-08`).
- *Vì sao giải được vấn đề.* `s03-09` cho $\mathbb E[X]=F_2$. Sinh viên kể lại được ba bước:
  1. Mỗi vị trí được chọn với xác suất $1/r$, khử thừa số $r$.
  2. Các vị trí của $u$ có bộ đếm $f_u,\ldots,1$.
  3. Tổng các số lẻ $1+3+\cdots$ bằng $f_u^2$.
- *Chỗ không kể lại được:*
  - Vì sao công thức là $2v-1$ và có thừa số $r$, ngay ở trang mã giả. **Không rút ra được từ trang chiếu (`s03-07`)**: lý do chỉ xuất hiện hai trang sau.
  - Vì sao chỉ đếm từ $I$ về sau mà không đếm cả dòng. **Không rút ra được (`s03-06`)**: đây chỉ là câu hỏi cho sinh viên.
  - Vì sao *tăng đếm* phải chạy trước *mở biến*. **Không rút ra được (`s03-07`)**: câu trả lời chỉ ở ghi chú diễn giả.
  - Phương sai $1\,304$ có nghĩa là tốt hay xấu, và cần bao nhiêu biến. **Không rút ra được (`s03-09`).**
- *Biến thể chưa biết $r$ (`s03-10`):* giữ $s$ vị trí như hồ chứa, nên kỳ vọng vẫn đúng. Nhưng khi một vị trí mới thay chỗ thì biến cũ bị làm gì, bộ đếm có đặt lại về 1 không? **Không rút ra được (`s03-10`).** Công thức $F_p$ thì sinh viên không biết từ đâu ra, vì thiếu đẳng thức $2v-1=v^2-(v-1)^2$. **Không rút ra được (`s03-10`).**
- *Khác phương pháp trước:* Flajolet–Martin băm **phần tử** để đếm số phần tử khác nhau. AMS lấy mẫu **vị trí** và đếm phần lặp lại, nên phần tử lặp nhiều có tiếng nói lớn hơn.

**d) Phác thảo Count-Min**

- *Ý tưởng một câu:* nhiều phần tử dùng chung một ô đếm. Mỗi ô của $u$ không nhỏ hơn $f_u$, nên lấy ô nhỏ nhất (`s03-11`, hình H10: 104, 78, 90 cho $f_u\le78$).
- *Các bước:*
  1. Lập bảng $t$ hàng × $m$ ô, tất cả bằng 0.
  2. Mỗi phần tử đến thì cộng 1 vào ô của nó ở mỗi hàng.
  3. Khi hỏi về $u$, trả ô nhỏ nhất trong $t$ ô của $u$ (`s03-13`).

  Trên bảng $2\times3$, $\widehat f_{\mathrm a}=8$ trong khi thật là 5, vì $\mathrm a$ chung ô với $\mathrm d$ ở hàng 1 và với $\mathrm c$ ở hàng 2 (`s03-14`).
- *Vì sao giải được vấn đề.* Bộ nhớ là $mt$ thay cho $d$. Ước lượng không bao giờ thấp. Thêm một hàng thì xác suất thừa nhiều giảm một nửa (`s03-15`), vì mỗi hàng chỉ thừa nhiều với xác suất ≤ 1/2 theo Markov và các hàng độc lập (`s03-16`).
- *Chỗ không kể lại được:*
  - Hình H10 chỉ có ba con số. Nó không cho thấy ô là $f_u$ cộng phần của các phần tử khác. Chỉ khi đọc tới công thức ở `s03-12` thì "cận trên" mới có lý do.
  - Hàng cuối $[8,4,3]$, $[3,8,4]$ của `s03-14` từ đâu ra: dòng nhảy từ $r=5$ sang $r=15$. Sinh viên chỉ tự suy ra được ô của $\mathrm a$. **Không rút ra được (`s03-14`).**
  - $\kappa$ và $\varepsilon$ mỗi số đo gì, và vì sao cần hai tham số cho một lượng $\varepsilon r/\kappa$. **Không rút ra được (`s03-15`).**
  - Vì sao tính đều của hàm băm không đủ, phải dùng họ phổ dụng. **Không rút ra được (`s03-12`).**
- *Khác phương pháp trước:* AMS lấy mẫu vị trí để đo một con số chung $F_2$, sai cả hai phía. Count-Min băm phần tử vào các bộ đếm chung để trả lời cho **từng** phần tử, và sai một phía (chỉ thừa).

### 1.3 Từng công thức chính

| Công thức | Trang | Sinh viên kể lại bằng lời | Thiếu gì |
|---|---|---|---|
| $\mathbb E[2^R]=\sum 2^\ell\cdot2^{-(\ell+1)}+2^L2^{-L}=L/2+1$ | `s03-01` | Mỗi độ dài đuôi $\ell$ cho ước lượng $2^\ell$ với xác suất $2^{-(\ell+1)}$; cộng lại được kỳ vọng. | Công thức không có nhãn. Trang không nói **mỗi số hạng bằng 1/2**, tức đuôi hiếm góp ngang đuôi thường, mà đó là lý do trung bình bị kéo. $L$ không được nhắc lại. **Không rút ra được (`s03-01`).** |
| $\Pr[M\notin G]\le\binom g{g_0}\eta^{g_0}\le(4\eta)^{g/2}$ | `s03-04`, `s03-05` | Số cách chọn nửa số giá trị, nhân xác suất để cả nửa đó cùng hỏng. Cận chỉ có ích khi $4\eta<1$. | Đủ. |
| $\eta=1/\lambda+e^{-\lambda/2}$ | `s03-04` | — | Hai số hạng là hai phía (cao, thấp) của Định lý 09.11; $\lambda$ là hệ số sai cho phép. **Không rút ra được (`s03-04`).** |
| $X=r(2v_I-1)$ | `s03-07` | $r$ là độ dài dòng, $v_I$ là số lần ở hậu tố (có chú giải). | Vì sao là $2v-1$ chứ không phải $v$ hay $v^2$. **Không rút ra được tại trang này.** |
| $\mathbb E[X]=\sum_u\sum_{v=1}^{f_u}(2v-1)=F_2$ | `s03-09` | Các vị trí của $u$ có bộ đếm $f_u,\ldots,1$; các số lẻ cộng thành bình phương. | Dòng thay số liệt kê 15 số theo vị trí, không theo phần tử, nên không thấy được bước "nhóm theo phần tử". |
| Phương sai $1\,304/s$ | `s03-09` | — | Con số không có thang so sánh. **Không rút ra được.** |
| $\mathbb E[r(v^p-(v-1)^p)]=F_p$ | `s03-10` | — | Thiếu cầu nối $2v-1=v^2-(v-1)^2$. **Không rút ra được.** |
| $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ | `s03-12` | Ô gồm tần suất thật cộng nhiễu va chạm; lấy ô ít nhiễu nhất. | Đủ. |
| $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$, $\Pr[\widehat f_u\ge f_u+\varepsilon r/\kappa]\le2^{-t}$ | `s03-15` | $t$ hàng thì xác suất giảm theo $2^{-t}$. Vế $m$ suy được từ `s03-16` ($2r/m\le\varepsilon r/\kappa$). | Nghĩa riêng của $\kappa$ và của $\varepsilon$. **Không rút ra được (`s03-15`).** |
| $\Pr[Z_j\ge2r/m]\le1/2$; tích trên các hàng | `s03-16` | Theo Markov, mỗi hàng thừa gấp đôi kỳ vọng với xác suất ≤ 1/2; muốn ước lượng thừa thì mọi hàng phải cùng thừa. | Đủ. Nên thêm dòng thay số $\mathbb E[Z_j]\le10/3$, thực tế là 3. |

### 1.4 Những chỗ cần sửa trước hết

Theo mức ảnh hưởng tới việc kể lại:

1. **`s03-04`**: Hệ quả nói về trung vị thuần, không nói về thuật toán vừa viết. Không có $G$, không rõ $\eta$ và $\lambda$.
2. **`s03-01`, `s03-02`**: thiếu cầu nối từ mạch 2 (2, 8, 16) và thiếu ý tưởng "vì sao gộp hai tầng chữa được cả hai khuyết tật".
3. **`s03-06`, `s03-07`**: vì sao đếm hậu tố, và vì sao dùng $2v-1$.
4. **`s03-15`**: nghĩa của $\kappa$ và $\varepsilon$.
5. **`s03-14`**, **`s03-08`**: bảng vết thiếu bức tranh tổng thể. `s03-14` không cho biết ô nào chứa phần tử nào; `s03-08` không cho thấy toàn bộ dòng.
6. **`s03-09`**, **`s03-10`**: phương sai không có nghĩa cụ thể; biến thể chưa biết $r$ thiếu các bước; công thức $F_p$ thiếu cầu nối.

---

## 2. Kiểm trình tự NT-DSFA-14

Theo quy tắc, mạch 3 gồm một cải tiến và hai thuật toán phụ, tất cả đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Storyboard giữ thêm chạy tay và định lý chính. Như vậy là đủ hơn mức tối thiểu, chấp nhận được vì vẫn trong trần trang.

| Bước | GỘP-ƯỚC-LƯỢNG | Biến AMS | Count-Min |
|---|---|---|---|
| Giới hạn mở bước | `s03-01` (thiếu 2, 8, 16) | `s03-06` "Nhắc lại" | `s03-11` "Nhắc lại" |
| Ý tưởng | chỉ một dòng "làm gì" ở `s03-02`; lý do chỉ có ở `s03-03`, sau mã giả | `s03-06`: có "làm gì", thiếu lý do vì sao đo được bình phương | `s03-11` |
| (định nghĩa) | — | — | `s03-12`: định nghĩa họ phổ dụng đặt **trước** mã giả |
| Mã giả có hàm con | `s03-02` ✓ | `s03-07` ✓ | `s03-13` ✓ |
| Chạy tay ngay sau, hiện dần | `s03-03` ✓ | `s03-08` ✓ | `s03-14` ✓ |
| Đánh giá: tính đúng | `s03-04`, `s03-05` (cho $g=q$) | `s03-09` ✓ | `s03-15`, `s03-16` ✓ |
| Độ phức tạp | thời gian ✓ (`s03-02`); **bộ nhớ thiếu** | có, nhưng nằm ở trang biến thể `s03-10` | ✓ (`s03-13`) |
| Cải tiến | — | `s03-10`: chưa biết $r$, **không có các bước** | — |
| Bài tập cuối mạch | — | — | `s03-17` (Bài tập 09.4) ✓ |
| Ứng dụng | không có ✓ | không có ✓ | không có ✓. Redis có ở `s01-12`; Nhận xét 09.28 để ở ghi chú diễn giả. |

**Danh sách chỗ lệch:**

- **L1, `s03-01`.** Giới hạn mở cải tiến không dẫn kết quả kế thừa từ mạch 2. Bảng mạch ghi đầu vào là "ba hàm băm khác cho 2, 8, 16 khi $d=4$", nhưng câu này không có trên mặt trang.
- **L2, `s03-02` và `s03-03`.** Ý tưởng không đứng thành bước trước mã giả. Phần "vì sao" (trung bình trong nhóm thoát lũy thừa của 2; giá trị lớn chỉ hỏng một nhóm) chỉ hiện một nửa, lại ở trang chạy tay sau mã giả.
- **L3, `s03-04`.** Phần đánh giá không khớp thuật toán vừa viết. Hệ quả 09.16 là cho $g=q$. Câu của ghi chú (dòng 640) về trường hợp nhóm nhiều hơn một ước lượng không lên mặt trang.
- **L4, `s03-02`.** Thiếu bộ nhớ của cải tiến: $q\lceil\log_2(L+2)\rceil$ bit, tức 147 bit với 21 hàm. Bước đánh giá chỉ có thời gian.
- **L5, `s03-06` và `s03-07`.** Ý tưởng của AMS chưa đủ trước mã giả. Công thức $X$ xuất hiện ở trang mã giả mà không có lý do; lý do $2v-1$ chỉ xuất hiện ở bước đánh giá (`s03-09`).
- **L6, `s03-10`.** Cải tiến "chưa biết $r$" không có các bước. Quy tắc vòng rút gọn đòi mã giả hoặc ít nhất các bước bằng lời: thay biến thứ $j$ bằng $(x_r,1)$, *tăng đếm* trước khi mở hay thay. Trang còn trộn ba việc: biến thể, mở rộng $F_p$, và chi phí của thuật toán gốc.
- **L7, `s03-10`.** Chi phí của AMS-BIẾT-ĐỘ-DÀI nằm dưới tiêu đề "khi chưa biết độ dài dòng". Hai thuật toán kia đều ghi chi phí ngay sau `<pre>` ở trang mã giả.
- **L8, `s03-12`.** Định nghĩa họ băm phổ dụng chỉ phục vụ bước đánh giá (Bổ đề 09.26), nhưng lại chen giữa ý tưởng (`s03-11`) và mã giả (`s03-13`).
- **L9, đánh giá của thuật toán phụ.** Bất biến (bộ đếm của biến mở ở $I$ bằng số lần $x_I$ trong $x_I..x_i$; ô $A_j[a]$ bằng tổng tần suất) chỉ có ở ghi chú diễn giả. Vòng rút gọn không bắt buộc, nhưng "việc của sinh viên" ở `s03-07` lại hỏi đúng điểm này mà mặt trang không có câu trả lời.
- **L10, `s03-15` và `s03-17`.** Việc của sinh viên ở `s03-15` (tính $m$, $t$) trùng loại với bài tập cuối mạch `s03-17`, chỉ đổi số. Bước "bài tập cuối mạch" mất tác dụng kiểm tra.

---

## 3. Đề xuất theo trang

### 3.1 Cải tiến: gộp ước lượng

**`s03-01` → tách thành `s03-01a` và `s03-01b`** (dùng trang giải phóng ở §5).

- **`s03-01a`, "Trung bình bị giá trị hiếm kéo".**
  - Dòng "**Nhắc lại:** ba hàm băm khác trên dòng mười lăm phần tử cho 2, 8, 16; $d=4$." Dòng này sửa L1.
  - Công thức Mệnh đề giữ nguyên, thêm nhãn: $\underbrace{2^\ell}_{(1)}\cdot\underbrace{2^{-(\ell+1)}}_{(2)}$ với chú giải "(1) ước lượng · (2) xác suất đuôi đúng $\ell$". Thêm câu "$L$ bit của giá trị băm" để nhắc lại $L$.
  - Câu "$L=64$: kỳ vọng 33 thay cho 1; trung bình nhiều $Y_j$ tiến về 33."
  - **Hình H7a (mới):** hai dãy cột chung trục $\ell=0,1,2,\ldots,63,64$, có dấu ngắt trục giữa 6 và 62. Dãy trên là xác suất, cột giảm nửa mỗi bậc (0,5; 0,25; …). Dãy dưới là phần góp vào kỳ vọng: mọi cột cao bằng nhau 1/2, riêng cột $\ell=64$ cao 1, viền đậm. Nhãn: "xác suất", "góp 1/2", "ℓ = 64: góp 1", "tổng 33".
  - Khẳng định của hình: "Đuôi hiếm góp ngang đuôi thường: kỳ vọng 33."
- **`s03-01b`, "Trung vị bị kẹt; gộp hai phép".**
  - Hình H7 giữ nguyên.
  - Khẳng định giữ nguyên.
  - Thêm câu ý tưởng (sửa L2): "Trung bình trong nhóm thoát lũy thừa của 2; trung vị giữa các nhóm bỏ nhóm bị kéo."
  - Số đếm ước chừng 28/30, cần đo lại.

**`s03-02`.**
- Thêm vào dòng chi phí sau `<pre>`: "Bộ nhớ: $q$ lần Flajolet–Martin; 21 hàm, 147 bit." Dòng này sửa L4.
- Nếu vượt 40, rút dòng ý tưởng ở đầu trang, vì ý tưởng đã sang `s03-01b`.

**`s03-03`.**
- Hình H8 thêm một ngoặc trên sáu ô, nhãn "một hàm: 2 … 16". Ô kết quả 5 thêm nhãn "không là 2^k".
- Khẳng định cuối viết lại thành "16 chỉ làm hỏng một nhóm; trung vị bỏ qua nhóm đó; kết quả 5 không là lũy thừa của 2."
- Mục đích: trả lời thắc mắc "sao gộp lại kém $h^{(1)}$", và cho thấy cả hai khuyết tật được chữa trên cùng một ví dụ.

**`s03-04`** (sửa L3; đây là chỗ quan trọng nhất của phần gộp).
- Gắn nhãn cho $\eta$: $\eta=\underbrace{1/\lambda}_{(1)}+\underbrace{e^{-\lambda/2}}_{(2)}$, chú giải "(1) cao quá $\lambda$ lần · (2) thấp quá $\lambda$ lần". Đặt $G=(d/\lambda,\lambda d)$ ngay trong dòng Hệ quả.
- Thêm một dòng "**Lưu ý:** cận viết cho trung vị thuần ($g=q$); với nhóm, cùng cận khi mỗi trung bình nhóm ra ngoài $G$ với xác suất $\le\eta$."
- Câu này cũng giải được mâu thuẫn bề ngoài với `s03-01b`. Trung vị thuần vẫn sai được 28% nhưng hiếm khi sai quá 8 lần. Mẹo trung vị cho **độ tin cậy**, trung bình nhóm cho **độ mịn**.
- Đổi việc của sinh viên: tính cận với $q=11$ (đáp số $\approx0{,}047$, theo Bài tập 09.3b). Với $q=21$ thì đáp số đã in sẵn trên trang.
- Nếu vượt 40: rút giả thiết Bổ đề còn "$W_\gamma$ độc lập, $g$ lẻ, mỗi $W_\gamma\notin G$ với xác suất $\le\eta$", vì "$G$ là khoảng" đã nói ở `s03-05`.

**`s03-05`.**
- Hình nhỏ (tùy chọn): trục số có khoảng $G$ tô nhạt, năm chấm đã sắp, chấm thứ ba là $M$ viền đậm nằm trái $G$, ngoặc dưới ba chấm đầu nhãn "3 = g₀ giá trị ngoài". Nhãn: "G", "M", "3 giá trị ngoài".
- Hình này chở bước 1 của chứng minh và trả lời luôn câu "bước nào dùng $G$ là khoảng". Thêm hình thì trần hạ về 30, nên dòng đầu phải chuyển thành khẳng định của hình.

### 3.2 Biến AMS

**`s03-06`.**
- Đổi dòng Nhắc lại thành "Hai dòng cùng $F_0=11$, Flajolet–Martin không phân biệt; $F_2$ là 910 và 8 110."
- Giữ "vì sao không đếm vị trí 1" làm câu hỏi. Lý do (khi tới vị trí $I$, phần trước đã trôi qua; đếm cả dòng thì kỳ vọng là 103 chứ không phải 59) đặt ở dòng chú thích dưới hình, hoặc ở `s03-09`.

**`s03-07`** (sửa L5, L7, L9).
- Đổi dòng Trực quan thành "**Trực quan.** Các vị trí của $u$ cho $2v-1=1,3,\ldots,2f_u-1$; cộng lại được $f_u^2$." Dòng này nói đúng lý do chọn $2v-1$, ngay ở trang mã giả.
- Thêm sau `<pre>` dòng "Bộ nhớ $s$ cặp; mỗi phần tử $\le2s$ phép so." (chuyển từ `s03-10`).
- Nếu còn chỗ: "**Lưu ý:** *tăng đếm* trước *mở biến*: biến mới không đếm vị trí của nó hai lần."
- Số đếm hiện khoảng 31. Phải đo lại; nếu vượt 40, dòng Lưu ý chuyển sang `s03-10`, nơi ghi chú cũng nhắc quy tắc này.

**`s03-08`.**
- Thêm toàn bộ dòng trong **một** biểu thức KaTeX (tính 1 token): $\mathrm{a\,b\,\underline c\,b\,d\,a\,c\,\underline d\,a\,b\,d\,c\,\underline a\,a\,b}$, gạch dưới ba vị trí đã rút. Không có dòng này, sinh viên không hiểu vì sao bảng nhảy từ 3 sang 7.
- Thêm cột "bước" với chữ *mở biến* / *tăng đếm*, như bảng của ghi chú. Hiện bảng chỉ phân biệt hai loại bước bằng kiểu viền.

**`s03-09`.**
- Viết lại dòng thay số theo phần tử. Đây là bước "nhóm theo phần tử" của chứng minh, thấy được bằng mắt:
  $\underbrace{9+7+5+3+1}_{\mathrm a:\ 25=5^2}+\underbrace{7+5+3+1}_{\mathrm b:\ 16}+\underbrace{5+3+1}_{\mathrm c:\ 9}+\underbrace{5+3+1}_{\mathrm d:\ 9}=59$
  Công thức hiển thị nên không tốn số đếm. Việc của sinh viên đổi thành "ghép 15 số theo phần tử".
- Đổi dòng phương sai thành "Một biến: độ lệch chuẩn ≈ 36, tức 61% của $F_2$; $s=100$ biến: còn ≈ 6%." (√1 304 ≈ 36,1; 36,1/√100 ≈ 3,6.)
- Tùy chọn, nếu rút được chữ: hình "số lẻ xếp thành hình vuông". Năm lớp chữ L chứa 9, 7, 5, 3, 1 (các vị trí 1, 6, 9, 13, 14 của $\mathrm a$) ghép thành ô vuông 5×5, bên cạnh là ô 4×4 ($\mathrm b$) và hai ô 3×3. Nhãn: "a: 25", "b: 16", "c: 9", "d: 9", "tổng 59".

**`s03-10`** (sửa L6).
- Thay hai dòng đầu bằng các bước: "Chưa biết $r$: phần tử thứ $r\le s$ mở biến thứ $r$; với $r>s$, rút như hồ chứa, trúng ô $j$ thì thay biến $j$ bằng $(x_r,1)$; *tăng đếm* luôn chạy trước."
- Hệ quả thêm cầu nối "vì $2v-1=v^2-(v-1)^2$".
- Dòng chi phí đã sang `s03-07`, đủ chỗ cho phần trên (trần 40).

### 3.3 Count-Min

**`s03-11`: vẽ lại H10.**
- Ba hàng ô. Ô của $u$ ở mỗi hàng là một **cột chồng**: phần đáy cùng chiều cao ở cả ba hàng, gạch chéo, nhãn "f_u" một lần; phần trên mỗi hàng một chiều cao, nền nhạt, nhãn "nhiễu" một lần. Đỉnh cột ghi 104, 78, 90.
- Một vạch nét đứt ngang ở 78, nhãn "f_u ≤ 78".
- Bỏ ba nhãn h₁..h₃ để giữ ≤ 7 nhãn. Mũi tên vẫn có, không nhãn.
- Kết quả: "ô = tần suất + phần dùng chung" thấy được ngay ở trang ý tưởng.
- Thêm cầu nối vào dòng Nhắc lại: "$F_2$ không cho biết phần tử nào lặp; $f_u$ chính xác cần $d$ bộ đếm."

**`s03-12`: bỏ trang** (sửa L8), chuyển nội dung đi:
- Công thức $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ cùng chú giải và dòng Trực quan chuyển sang **`s03-13`**, giống cách `s03-07` đặt công thức $X$ trên trang mã giả. Bỏ dòng "Mỗi hàng cộng một ô; lấy ô nhỏ nhất." vì công thức đã nói. Thêm "$t$ hàng" vào dòng Ký hiệu. Ước chừng 33/40, cần đo lại.
- Định nghĩa họ phổ dụng chuyển sang **`s03-16`**, ngay trước "Phổ dụng cho $\mathbb E[Z_j]\le r/m$", là chỗ duy nhất dùng tới nó. Thêm nửa câu lý do: "đều chưa đủ: một ô chung ngẫu nhiên cho mọi phần tử vẫn đều." `s03-15` ghi thuật ngữ kèm tiếng Anh ở giả thiết định lý. Câu hỏi "vì sao hàm hằng không phổ dụng" chuyển sang `s03-16`. Trần 50; ước chừng 47, cần đo lại.

**`s03-14`.**
- Hàng $r=15$ ghi thành phần của ô ngay trong ô bảng: $A_1=[\mathrm a{+}\mathrm d,\ \mathrm b,\ \mathrm c]=[8,4,3]$ và $A_2=[\mathrm d,\ \mathrm a{+}\mathrm c,\ \mathrm b]=[3,8,4]$. Dòng này thay cho dòng ánh xạ $h_1,h_2$ dài ở đầu trang: thành phần ô đã chứa ánh xạ.
- Lời giải thêm: "$\mathrm b,\mathrm c,\mathrm d$ đúng: mỗi phần tử có một hàng không va chạm." Câu này cho thấy phép lấy cực tiểu có tác dụng chứ không chỉ cho thấy chỗ thừa.

**`s03-15`** (sửa chỗ không kể lại được về $\kappa$, $\varepsilon$, và L10).
- Thay dòng "$\kappa=1\,000$, $\varepsilon=0{,}5$: sai cho phép $0{,}0005\,r$" bằng "**Diễn giải:** $r/\kappa$ là mức của phần tử chiếm $1/\kappa$ dòng; $\varepsilon$ là phần của mức đó được phép sai; sai tính theo $r$, phần tử hiếm có thể bị ước gấp nhiều lần."
- Việc của sinh viên đổi thành so bộ nhớ: với $\kappa=1\,000$, $\varepsilon=0{,}5$, $\delta=0{,}01$ thì $mt=4\,000\cdot7=28\,000$ bộ đếm, so với $10^6$ bộ đếm của lời giải chính xác. Như vậy không trùng Bài tập 09.4.
- Cần đo lại; nếu vượt 40, rút "Dòng cố định" ở giả thiết.

**`s03-16`.** Thêm dòng thay số: "Bảng $2\times3$: với $\mathrm a$, $\mathbb E[Z_j]\le10/3$; thực tế $Z_1=Z_2=3$." Nối ví dụ chính của mạch với bổ đề.

**`s03-17`.** Giữ nguyên.

---

## 4. Tóm tắt hình đề xuất

| Mã | Trang | Thay đổi | Thành phần, số liệu, nhãn |
|---|---|---|---|
| H7a (mới) | `s03-01a` | thêm | Hai dãy cột theo $\ell$ (0…6, ngắt trục, 62…64): xác suất giảm nửa; phần góp phẳng 1/2, cột 64 bằng 1 (viền đậm). Nhãn "xác suất", "góp 1/2", "ℓ = 64: góp 1", "tổng 33". |
| H7 | `s03-01b` | giữ | Như cũ. |
| H8 | `s03-03` | thêm 2 nhãn | Ngoặc "một hàm: 2 … 16" trên sáu ô; ô 5 thêm "không là 2^k". |
| Hình trung vị (tùy chọn) | `s03-05` | thêm | Trục số, $G$ tô nhạt, năm chấm, $M$ viền đậm bên trái $G$, ngoặc "3 giá trị ngoài". |
| Hình vuông số lẻ (tùy chọn) | `s03-09` | thêm | Lớp chữ L 9, 7, 5, 3, 1 thành 5×5 ($\mathrm a$); ô 4×4 ($\mathrm b$), hai ô 3×3. Nhãn "a: 25", "b: 16", "c: 9", "d: 9", "tổng 59". |
| H10 | `s03-11` | vẽ lại | Ba cột chồng $f_u$ (gạch chéo, bằng nhau) + nhiễu (khác nhau): 104, 78, 90; vạch nét đứt "f_u ≤ 78"; nhãn "f_u", "nhiễu". |

Nếu dùng hai hình tùy chọn thì mục 0.11 và mục 5 của `storyboard-chung.md` phải cập nhật số hình và số trang có hình.

---

## 5. Cân đối số trang (trần 72, NT-DSFA-16)

| Thao tác | Trang | Thay đổi |
|---|---|---|
| Bỏ `s03-12`; công thức sang `s03-13`, định nghĩa họ phổ dụng sang `s03-16` | `s03-12` | −1 |
| Tách `s03-01` thành `s03-01a` (trung bình bị kéo) và `s03-01b` (trung vị bị kẹt và ý tưởng gộp) | `s03-01` | +1 |
| Mọi đề xuất khác sửa trong trang | — | 0 |

Mạch 3 vẫn 18 trang, phần giảng vẫn 71/72. Nếu tác giả không tách `s03-01`, trang giải phóng trả về cho deck (70). Khi đó câu ý tưởng gộp phải chen vào `s03-01` cũ (trần 30) hoặc `s03-02` (trần 40); khả năng vượt trần là cao.

---

## 6. Kiểm số liệu

Tôi đã tính lại các số và tất cả khớp ghi chú:

- $\mathbb E[2^R]=33$ với $L=64$.
- $112/400=28\%$.
- $38/6\approx6{,}33$; các trung bình nhóm 4, 5, 10.
- $\eta(8)=0{,}125+e^{-4}\approx0{,}1433$; $4\eta\approx0{,}573$; $0{,}573^{10{,}5}\approx0{,}0029$.
- $v_6=4$.
- Dãy $2v_i-1$ cộng lại bằng 59. Theo phần tử: 25 + 16 + 9 + 9.
- Phương sai: $15\cdot319-59^2=1\,304$.
- Các ước lượng AMS 75, 45, 45; trung bình 55.
- Bảng $2\times3$ ở cả năm bước và hàng cuối $[8,4,3]$, $[3,8,4]$.
- Bài tập 09.4: $m=2\,000$, $t=7$, $mt=14\,000$, sai cho phép $0{,}001\,r$.

Số mới trong đề xuất:

- $\kappa=1\,000$, $\varepsilon=0{,}5$, $\delta=0{,}01$: $m=4\,000$, $mt=28\,000$.
- Độ lệch chuẩn ≈ 36,1 (61%); với $s=100$ là ≈ 3,6 (≈ 6%).
- $q=11$: cận ≈ 0,047.

Mọi số đếm chữ trong đề xuất là ước chừng; người dựng deck cần đo lại bằng `deck_lint.py`.

---

## 7. Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì phần Kể lại còn nhiều chỗ "không rút ra được": `s03-01`, `s03-02`, `s03-04`, `s03-06`, `s03-07`, `s03-10`, `s03-14`, `s03-15`. "Liên kết ví dụ–toán" dưới 9 vì ý 3 thiếu nghĩa của $\eta$, $\kappa$, $\varepsilon$, phương sai và cầu nối của $F_p$.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

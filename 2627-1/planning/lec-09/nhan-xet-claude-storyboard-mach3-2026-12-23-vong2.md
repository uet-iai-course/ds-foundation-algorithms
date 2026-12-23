# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 3, Bài 09 (bản sau chỉnh sửa): gộp ước lượng, biến AMS và phác thảo Count-Min

Phạm vi: 18 trang, từ `lec09-s03-00` tới `lec09-s03-17` (dưới đây viết tắt `s03-xx`). Báo cáo đối chiếu `storyboard-mach.md` với `nhan-xet-truoc.md`, `storyboard-chung.md` và ghi chú §3 (`ghi-chu.md`, dòng 505–982).

---

## 1. Kể lại như sinh viên

Phần này chỉ dùng mục "Mặt trang" và hình dự kiến, không dùng ghi chú diễn giả.

### 1.1 Ý đồ của mạch

Ở mạch trước, một hàm băm cho một ước lượng thô của số phần tử phân biệt $d$. Ước lượng đó luôn là lũy thừa của 2. Mạch này làm ba việc:
- Gộp nhiều hàm băm để ước lượng $d$ chụm hơn: trung bình trong nhóm, rồi lấy trung vị (`s03-01` tới `s03-05`).
- Dựng biến AMS để đo mức lặp $F_2$, vì hai dòng cùng $F_0=11$ có thể có $F_2$ là 910 hay 8 110 (`s03-06`).
- Dựng phác thảo Count-Min để ước lượng tần suất từng phần tử mà không cần $d$ bộ đếm (`s03-11`).

Mạch đi từ "một hàm băm chưa đủ" tới đủ ba đại lượng $F_0$, $F_2$, $f_u$ của bài toán đếm trên toàn dòng, và kết thúc bằng việc chọn tham số cho Count-Min.

Chỗ chưa kể lại được trọn: vì sao phải gộp. Dữ kiện "một hàm cho 2, 8, 16 khi $d=4$" chỉ có trong dòng keys của trang tiêu đề `s03-00`, ở dạng cụm từ khóa trơ, không thành câu. Trang `s03-01` mở thẳng bằng Mệnh đề cho $d=1$. Đến `s03-03`, sinh viên mới thấy ngoặc "một hàm: 2 … 16". **Rút ra được một phần (`s03-00`, `s03-01`).**

### 1.2 Từng phương pháp

**a) Gộp ước lượng (GỘP-ƯỚC-LƯỢNG)**
- *Ý tưởng một câu.* Trang `s03-02` viết: "Trung bình nhóm thoát lũy thừa của 2; trung vị bỏ nhóm lệch." So với bản trước, ý tưởng đã đứng trước mã giả.
- *Các bước.* Có $q$ ước lượng từ $q$ hàm băm độc lập. Chia chúng thành $g$ nhóm liền nhau bằng nhau, $g$ lẻ. Lấy trung bình mỗi nhóm. Sắp các trung bình tăng dần và trả số đứng giữa. Trên sáu số 4, 4, 2, 8, 16, 4: các trung bình nhóm là 4, 5, 10, trung vị là 5. Ngoặc "một hàm: 2 … 16" cho thấy từng hàm riêng lẻ dao động mạnh. Nhãn "không là 2^k" cho thấy kết quả đã thoát lũy thừa của 2 (`s03-03`).
- *Vì sao giải được vấn đề.* `s03-01` nêu hai khuyết tật: trung bình bị kéo (kỳ vọng 33 khi $d=1$) và trung vị bị kẹt (sai ≥ 28% khi $d=400$). `s03-03` cho thấy phép gộp chữa cả hai trên cùng một ví dụ. Phần này giờ kể lại được.
- *Bảo đảm (mẹo trung vị, `s03-04`, `s03-05`).* Sinh viên kể lại được Bổ đề và chứng minh: trung vị chỉ ra ngoài khoảng tốt khi ít nhất một nửa giá trị cũng ra ngoài; cận hợp trên các cách chọn nửa đó; độc lập cho phép nhân. Còn ba chỗ hở:
  - Hệ quả không nói $M$ là trung vị của những gì. Kết luận $\Pr[M\notin G]\le(4\eta)^{q/2}$ cũng không được viết ra; sinh viên phải tự thay $g=q$ vào Bổ đề.
  - $\eta=1/\lambda+e^{-\lambda/2}$ lấy từ đâu (phía cao, phía thấp của định lý mạch 2), và $\lambda$ là "lệch quá $\lambda$ lần". **Không rút ra được từ trang chiếu (`s03-04`).**
  - Bảo đảm này là của trung vị thuần ($g=q$), đúng phép gộp mà `s03-01` vừa chê là bị kẹt. Trang không nói cận vẫn đúng cho trung bình nhóm, cũng không giải thích vì sao trung vị bị kẹt sai 28% mà vẫn được bảo đảm "trong 8 lần". **Không rút ra được từ trang chiếu (`s03-04`).**
- *Chi phí.* Không trang nào của mạch 3 nêu bộ nhớ hay thời gian của phép gộp (21 hàm, 147 bit; $q$ phép cộng, sắp $g$ số). **Không rút ra được từ trang chiếu (`s03-02`, `s03-04`).**
- *Khác phương pháp trước.* Flajolet–Martin dùng một hàm băm. Ở đây là nhiều hàm độc lập, gộp theo hai tầng.

**b) Biến AMS (AMS-BIẾT-ĐỘ-DÀI)**
- *Ý tưởng một câu.* Chọn ngẫu nhiên một vị trí, rồi đếm phần tử ở đó xuất hiện bao nhiêu lần từ vị trí ấy về sau (`s03-06`, H9: $I=6$, $v=4$, $f_{\mathrm a}=5$).
- *Các bước.* Rút trước $s$ vị trí. Đọc dòng; ở mỗi phần tử, trước hết tăng bộ đếm của mọi biến đang giữ phần tử đó, rồi mở biến mới $(x,1)$ nếu vị trí hiện tại đã được rút. Hết dòng, mỗi biến cho $r(2v-1)$; trả trung bình (`s03-07`). Trang `s03-08` cho toàn bộ dòng với ba vị trí 3, 8, 13 gạch dưới và cột "bước". Ba ước lượng là 75, 45, 45; trung bình 55, còn $F_2=59$.
- *Vì sao giải được vấn đề.* Dòng Trực quan ở `s03-07` cho biết các vị trí của $u$ đóng góp $1,3,\ldots,2f_u-1$, cộng lại được $f_u^2$. `s03-09` ghép mười lăm số theo phần tử: 25 + 16 + 9 + 9 = 59. Một biến lệch chuẩn khoảng 61%, 100 biến còn khoảng 6%. Phần này giờ kể lại được.
- *Chỗ hở:*
  - Vì sao *tăng đếm* phải chạy trước *mở biến*. Việc của sinh viên ở `s03-07` hỏi đúng điểm này. Sinh viên giỏi có thể tự suy ra từ hàng $i=3$ của `s03-08`, nhưng mặt trang không nói. **Rút ra được một phần (`s03-07`).**
  - Vì sao chỉ đếm hậu tố mà không đếm cả dòng. Câu trả lời (kỳ vọng thành 103 chứ không phải 59) không có trên trang nào. **Rút ra được một phần (`s03-06`).**
  - Bộ nhớ và thời gian của AMS: **không rút ra được từ trang chiếu**. Bản trước có dòng chi phí ở `s03-10`. Bản này đã xóa dòng đó nhưng không chuyển sang `s03-07`.
- *Biến thể chưa biết $r$ (`s03-10`).* Giữ $s$ vị trí như hồ chứa; trúng ô $j$ thì biến $j$ đặt lại thành $(x_r,1)$; mỗi vị trí ở lại với xác suất $s/r$, nên kỳ vọng vẫn là $F_2$. Đẳng thức $2v-1=v^2-(v-1)^2$ dẫn sang $F_p$. Phần này kể lại được. Còn thiếu hai bước: $s$ phần tử đầu tiên mở thẳng $s$ biến, và *tăng đếm* vẫn chạy trước khi thay biến.
- *Khác phương pháp trước.* Flajolet–Martin băm phần tử để đếm số phần tử khác nhau. AMS lấy mẫu vị trí, nên phần tử lặp nhiều có tiếng nói lớn hơn.

**c) Phác thảo Count-Min**
- *Ý tưởng một câu.* Nhiều phần tử dùng chung một ô. Mỗi ô của $u$ bằng $f_u$ cộng phần nhiễu, nên ô nhỏ nhất là cận trên tốt nhất. Hình H10 vẽ lại thành ba cột chồng có đáy $f_u$ bằng nhau và đỉnh 104, 78, 90, nên nhìn ra ngay.
- *Các bước.* Lập bảng $t$ hàng × $m$ ô, tất cả bằng 0. Mỗi phần tử đến thì cộng 1 vào ô của nó ở mỗi hàng. Khi được hỏi về $u$, trả ô nhỏ nhất (`s03-13`; chi phí $mt$ bộ đếm, $t$ phép băm). Trên bảng $2\times3$, hàng cuối ghi thành phần từng ô, $[\mathrm a{+}\mathrm d,\mathrm b,\mathrm c]=[8,4,3]$, nên sinh viên tự kiểm được. $\widehat f_{\mathrm a}=8=5+3$; $\mathrm b,\mathrm c,\mathrm d$ đúng vì mỗi phần tử có một hàng không va chạm (`s03-14`).
- *Vì sao giải được vấn đề.* Ước lượng không bao giờ thấp. Theo Markov, mỗi hàng thừa quá $2r/m$ với xác suất ≤ 1/2; muốn thừa thì mọi hàng phải cùng thất bại, và các hàng độc lập (`s03-15`, `s03-16`). $r/\kappa$ và $\varepsilon$ giờ đã có nghĩa trên mặt trang.
- *Chỗ hở:* vì sao "đều" chưa đủ mà phải dùng họ phổ dụng. Trang `s03-12` định nghĩa họ phổ dụng nhưng không nêu lý do. **Không rút ra được từ trang chiếu (`s03-12`)**; đây là chỗ nhỏ.
- *Khác phương pháp trước.* AMS cho một con số chung $F_2$, sai cả hai phía. Count-Min trả lời cho từng phần tử và chỉ sai một phía (thừa).

### 1.3 Từng công thức chính

| Công thức | Trang | Sinh viên kể lại bằng lời | Còn thiếu |
|---|---|---|---|
| $\mathbb E[2^R]=\sum2^\ell\cdot2^{-(\ell+1)}+2^L2^{-L}=L/2+1$ | `s03-01` | (1) là ước lượng khi đuôi dài $\ell$, (2) là xác suất của đuôi đó. Mỗi tích bằng 1/2, nên kỳ vọng tăng theo $L$: 33 khi chỉ có một phần tử. | Không nhắc $L$ là số bit băm; chấp nhận được vì $L$ có từ `s02-04`. |
| $\Pr[M\notin G]\le\binom g{g_0}\eta^{g_0}\le(4\eta)^{g/2}$ | `s03-04`, `s03-05` | Số cách chọn nửa số giá trị, nhân xác suất cả nửa đó cùng ra ngoài. | Đủ. |
| $G=(d/\lambda,\lambda d)$, $\eta=1/\lambda+e^{-\lambda/2}$ | `s03-04` | $G$ là khoảng "không lệch quá $\lambda$ lần". | Hai số hạng của $\eta$ là phía cao và phía thấp của định lý mạch 2. **Không rút ra được (`s03-04`).** |
| $X=r(2v_I-1)$ | `s03-07` | $v$ là số lần ở hậu tố; $2v-1$ cho các số lẻ cộng thành $f_u^2$. | Thừa số $r$ bù xác suất $1/r$ chỉ được giải thích ở `s03-09`; chấp nhận được. |
| $\mathbb E[X]=\sum_u\sum_v(2v-1)=F_2$ | `s03-09` | Dòng thay số đã ghép theo phần tử: 25 + 16 + 9 + 9. | Đủ. |
| 61%, 6% | `s03-09` | Độ lệch của một biến và của 100 biến. | Đủ. |
| $\mathbb E[r(v^p-(v-1)^p)]=F_p$ | `s03-10` | Có cầu nối $2v-1=v^2-(v-1)^2$. | Đủ. |
| $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ | `s03-12` | Ô bằng tần suất cộng nhiễu va chạm. | Đủ. |
| $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$, $\Pr[\cdot]\le2^{-t}$ | `s03-15` | $r/\kappa$ là mức của phần tử chiếm $1/\kappa$ dòng; $\varepsilon$ là phần được sai của mức đó; mỗi hàng thêm vào làm xác suất giảm một nửa. | Đủ. |
| $\Pr[Z_j\ge2r/m]\le1/2$; tích trên các hàng | `s03-16` | Có dòng thay số $r/m=5$, thực tế 3. | Đủ. Thứ tự dòng thay số cần sửa (§4). |

Ý 3 làm được gần đủ. Chỉ còn hở $\eta$ và $\lambda$ ở `s03-04`.

### 1.4 Những chỗ cần sửa trước hết

1. **`s03-04`.** Bảo đảm không khớp thuật toán vừa viết: Hệ quả nói về trung vị thuần, không về trung bình nhóm. Nghĩa của $\eta$ và $\lambda$ chưa có, và $M$ chưa được gọi tên. Lỗi này nặng nhất và còn y như bản trước.
2. **`s03-02`, `s03-07`.** Mất toàn bộ dòng chi phí của GỘP-ƯỚC-LƯỢNG và của AMS. Đây là chỗ thụt lùi so với bản trước.
3. **`s03-00`, `s03-01`.** Cầu nối "một hàm cho 2, 8, 16" chưa thành câu.
4. **`s03-07`.** Lý do *tăng đếm* trước *mở biến* chưa có trên mặt trang.
5. **`s03-15`, `s03-16`, `s03-14`.** Một số điểm nhất quán và thứ tự, liệt kê ở §4.

---

## 2. Đề xuất của lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| `s03-01` | Nhắc lại 2, 8, 16 | **Một phần** | Chỉ đưa vào keys của `s03-00`, không thành câu, nên sinh viên đọc mà không hiểu. |
| `s03-01` | Nhãn (1)(2) cho công thức Mệnh đề | **Đã làm, tốt** | Chú giải đúng; kết hợp với dòng "L=64: 33, d=1" là đủ thấy trung bình bị kéo. |
| `s03-01` | Tách thành 01a/01b, thêm H7a | Không làm | Chấp nhận được: câu ý tưởng đã chuyển sang `s03-02` nên không cần trang thứ hai. |
| `s03-02` | Câu ý tưởng trước mã giả | **Đã làm, tốt** | Sửa được L2. |
| `s03-02` | Dòng bộ nhớ (147 bit) | **Không làm; thụt lùi** | Bản trước có thời gian, bản này mất cả thời gian lẫn bộ nhớ. |
| `s03-03` | Ngoặc "một hàm: 2 … 16", nhãn "không là 2^k", viết lại khẳng định | **Đã làm, tốt** | Trả lời được thắc mắc "sao gộp lại kém $h^{(1)}$". |
| `s03-04` | $G$ trong dòng Hệ quả | **Đã làm** | |
| `s03-04` | Nhãn cho $\eta$, dòng Lưu ý $g=q$ / nhóm, đổi việc sang $q=11$ | **Không làm** | Lỗi nặng nhất còn nguyên; việc của sinh viên vẫn hỏi đúng con số đã in sẵn (0,0029). |
| `s03-05` | Hình trung vị (tùy chọn) | Không làm | Tùy chọn, chấp nhận được. |
| `s03-06` | Nhắc lại "Flajolet–Martin không phân biệt" | **Một phần** | "Cùng $F_0$" đã ngầm nói điều đó; con số 103 chưa có ở đâu. |
| `s03-07` | Dòng Trực quan về $2v-1$ | **Đã làm, tốt** | Sửa được L5. |
| `s03-07` | Dòng chi phí, Lưu ý *tăng đếm* trước | **Không làm** | Chi phí đã bị xóa khỏi `s03-10` mà không chuyển sang đây, nên mất hẳn (thụt lùi). |
| `s03-08` | Cả dòng gạch dưới, cột "bước" | **Đã làm, tốt** | Thiếu số vị trí trên dòng (§4). |
| `s03-09` | Dòng thay số ghép theo phần tử; phương sai thành 61% / 6% | **Đã làm, tốt** | Việc của sinh viên ("cộng mười lăm số") chưa đổi, nay thừa vì đáp số đã in. |
| `s03-10` | Các bước của biến thể, cầu nối $F_p$ | **Đã làm phần lớn** | Thiếu "$s$ phần tử đầu mở thẳng $s$ biến" và "*tăng đếm* vẫn trước". |
| `s03-11` | Vẽ lại H10 thành cột chồng | **Đã làm, tốt** | Đây là cải thiện trực quan lớn nhất của bản này. Cầu nối "$F_2$ không chỉ ra phần tử nào lặp" chưa thêm. |
| `s03-12` | Bỏ trang, chuyển nội dung đi | Không làm | L8 còn, nhưng là lệch nhẹ (§3). |
| `s03-14` | Ghi thành phần ô ở hàng cuối; câu "$\mathrm b,\mathrm c,\mathrm d$ đúng" | **Đã làm, tốt** | Chưa ghi rõ câu cuối thuộc fragment nào (§4). |
| `s03-15` | Nghĩa của $\kappa$, $\varepsilon$ | **Đã làm, tốt** | |
| `s03-15` | Đổi việc của sinh viên (tránh trùng Bài tập 09.4) | **Không làm** | L10 còn. Thêm một lỗi mới: trường "Quyết định" nói có "dòng thay số" nhưng mặt trang không có dòng nào. |
| `s03-16` | Dòng thay số từ bảng $2\times3$ | **Đã làm** | Dòng này chen giữa câu dẫn "Markov cho mỗi hàng:" và công thức mà câu ấy dẫn tới. |

Tóm lại: các đề xuất về trực quan (H8, H10, `s03-08`, `s03-09`, `s03-14`) làm tốt. Các đề xuất về khớp giữa định lý và thuật toán (`s03-04`) và về chi phí thì chưa làm, và phần chi phí còn thụt lùi.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 3 gồm một cải tiến và hai thuật toán phụ, nên đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Storyboard giữ thêm chạy tay và định lý chính; chấp nhận được vì vẫn trong trần trang.

| Bước | GỘP-ƯỚC-LƯỢNG | Biến AMS | Count-Min |
|---|---|---|---|
| Giới hạn mở bước | `s03-01` (thiếu câu 2, 8, 16) | `s03-06` ✓ | `s03-11` ✓ |
| Ý tưởng | `s03-02`, dòng đầu ✓ | `s03-06` + Trực quan ở `s03-07` ✓ | `s03-11` ✓ |
| Định nghĩa | — | — | `s03-12`, đứng giữa ý tưởng và mã giả |
| Mã giả có hàm con | `s03-02` ✓ | `s03-07` ✓ | `s03-13` ✓ |
| Chạy tay ngay sau, hiện dần | `s03-03` ✓ | `s03-08` ✓ | `s03-14` ✓ |
| Đánh giá: tính đúng | `s03-04`, `s03-05` (cho $g=q$) | `s03-09` ✓ | `s03-15`, `s03-16` ✓ |
| Độ phức tạp | **không có** | **không có** | `s03-13` ✓ |
| Cải tiến | — | `s03-10` (các bước bằng lời, gần đủ) | — |
| Bài tập cuối mạch | — | — | `s03-17` ✓ |
| Ứng dụng | không có ✓ | không có ✓ | không có ✓ (Redis ở `s01-10`) |

**Chỗ lệch còn lại:**

- **L1 (`s03-01`), còn một phần.** Kết quả kế thừa từ mạch 2 chỉ nằm trong keys.
- **L3 (`s03-04`), còn nguyên.** Đánh giá không khớp thuật toán vừa viết: Hệ quả 09.16 là cho $g=q$. Câu của ghi chú (dòng 640) về nhóm nhiều hơn một ước lượng chưa lên mặt trang.
- **L4′ (`s03-02`), nặng hơn bản trước.** Cải tiến không có độ phức tạp nào. Vòng rút gọn bắt buộc bước này.
- **L7′ (`s03-07`, `s03-10`), thụt lùi.** Thuật toán phụ AMS mất bước độ phức tạp. Trường "Mục đích" của `s03-10` vẫn ghi "nêu … chi phí", tức storyboard tự mâu thuẫn.
- **L8 (`s03-12`), lệch nhẹ.** Định nghĩa 09.23 (bảng, ô, ước lượng) có thể xem là phần của ý tưởng nên đứng trước mã giả được. Còn họ băm phổ dụng chỉ phục vụ bước đánh giá; câu hỏi "vì sao hàm hằng không phổ dụng" cũng thuộc về `s03-16`.
- **L9 (`s03-07`).** Đây là điểm cài đặt mà việc của sinh viên hỏi tới, nhưng mặt trang không có câu trả lời.
- **L10 (`s03-15`).** Việc của sinh viên cùng loại với bài tập cuối mạch, chỉ đổi số.
- **Không nhất quán với `storyboard-chung.md`.**
  - Mục 4 của tệp chung vẫn ghi Trực quan của `s03-07` là "Phần tử lặp nhiều dễ được chọn, bộ đếm lớn", và dòng thay số của `s03-09` theo vị trí.
  - Bảng mạch ghi đầu ra "21 hàm, 147 bit" nhưng con số này không có trên mặt trang nào.
  - Cả ba chỗ cần đồng bộ.

---

## 4. Đề xuất theo trang

Mọi đề xuất dưới đây sửa ngay trong trang; mạch 3 giữ 18 trang. Số đếm là ước chừng, cần đo lại bằng `deck_lint.py`.

### Gộp ước lượng

**`s03-00`.**
- Viết lại lead thành một câu chứa cầu nối: "Một hàm băm cho 2, 8 hay 16 khi $d=4$; gộp nhiều hàm thu hẹp sai số, rồi đo mức lặp và tần suất." Trang tiêu đề không tính số đếm.
- Nếu lead có trần âm tiết, bỏ vế "rồi đo mức lặp và tần suất", vì keys đã có biến AMS và Count-Min.
- Bỏ "2, 8, 16 với $d=4$" khỏi keys.

**`s03-02`.**
- Thêm dòng sau `<pre>`: "Chi phí: $q$ lần Flajolet–Martin ($q=21$: 147 bit); truy vấn $q$ phép cộng, sắp $g$ số."
- Rút dòng Đầu vào thành "$Y_1,\ldots,Y_q$ độc lập; $g$ lẻ, chia hết $q$" để giữ ≤ 40.
- Việc của sinh viên ($g=1$, $g=q$) rất tốt vì nối thẳng với hai khuyết tật ở `s03-01`. Nên giữ, vì nó chuẩn bị cho dòng Lưu ý ở `s03-04`.

**`s03-04`** (ưu tiên số 1). Đề xuất mặt trang:
- "**Bổ đề.** $W_1,\ldots,W_g$ độc lập, $g$ lẻ; mỗi $W_\gamma$ ra ngoài khoảng $G$ với xác suất $\le\eta$:" Công thức hiển thị giữ nguyên.
- "**Hệ quả.** $W$ là $q$ ước lượng Flajolet–Martin, $M$ là trung vị của chúng, $\lambda\ge6$:"
- Công thức hiển thị: $G=(d/\lambda,\lambda d),\quad \eta=\underbrace{1/\lambda}_{(1)}+\underbrace{e^{-\lambda/2}}_{(2)}<\tfrac14,\quad \Pr[M\notin G]\le(4\eta)^{q/2}$
- Chú giải: "(1) cao quá $\lambda$ lần · (2) thấp quá $\lambda$ lần."
- Dòng thay số (công thức hiển thị): $\lambda=8,\ q=21:\ (0{,}573)^{10{,}5}\approx0{,}0029$
- "**Lưu ý:** trung bình nhóm cùng cận, với $g$ thay $q$, khi mỗi nhóm ra ngoài $G$ với xác suất $\le\eta$. Trung vị cho độ tin cậy, trung bình nhóm cho độ mịn."
- Bỏ dòng Trực quan nếu vượt 40, vì `s03-05` đã chở ý "quá nửa hỏng".
- Việc của sinh viên đổi thành "tính cận với $q=11$" (≈ 0,047).
- Nếu vẫn vượt 40, xem phương án đổi trang ở §6.

**`s03-05`.** Giữ nguyên. Có thể thêm vào dòng đầu "… bên trái hoặc bên phải, vì $G$ là khoảng", để việc của sinh viên trả lời được ngay trên trang (trần 50).

### Biến AMS

**`s03-07`.**
- Thêm một dòng chú thích vào cột trái của `<pre>`, ngay dưới `MỞ-BIẾN(...)`: `▷ tăng trước mở: biến mới không tự đếm hai lần`. Cột trái lên 9 dòng, vẫn ≤ 14; chữ trong `<pre>` không tính số đếm.
- Vì đáp số đã nằm trong mã, đổi việc của sinh viên thành: "Đổi thứ tự hai lời gọi: biến mở ở vị trí 3 kết thúc với bộ đếm bao nhiêu?" Đáp số $(\mathrm c,4)$, $X=105$ thay cho 75.
- Thêm dòng chi phí sau `<pre>`: "Chi phí: $s$ cặp (phần tử, bộ đếm); $\le2s$ phép so mỗi phần tử."
- Nếu vượt 40, đặt dòng chi phí làm dòng đầu `s03-10` và đổi tiêu đề `s03-10` thành "Biến AMS: chi phí và khi chưa biết độ dài dòng". Khi đó đưa vế $\mathbb E[r(v^p-(v-1)^p)]=F_p$ của Hệ quả ra công thức hiển thị để giữ ≤ 40.

**`s03-08`.**
- Đánh số vị trí ngay trên dòng, trong cùng một biểu thức KaTeX (vẫn tính 1 token): $\underset{1}{\mathrm a}\,\underset{2}{\mathrm b}\,\underset{3}{\underline{\mathrm c}}\cdots\underset{15}{\mathrm b}$.
- Có số vị trí, sinh viên dò được các hàng $i=7,11,12,14$ mà không phải đếm tay.

**`s03-09`.**
- Việc của sinh viên đổi thành: "Nếu bộ đếm là $f_{x_I}$ của cả dòng, kỳ vọng bằng bao nhiêu?" Đáp số $2F_2-F_1=103\ne59$.
- Câu này đồng thời trả lời câu hỏi "vì sao vị trí 1 không được đếm" của `s03-06`, nên khép được chỗ hở đó.

**`s03-10`.** Viết lại dòng đầu thành: "Chưa biết $r$: $s$ phần tử đầu mở $s$ biến; về sau rút như hồ chứa, trúng ô $j$ thì biến $j$ thành $(x_r,1)$; *tăng đếm* vẫn chạy trước."

### Count-Min

**`s03-11`.**
- Đổi dòng Nhắc lại thành "$F_2$ không chỉ ra phần tử nào lặp; $f_u$ đúng cần $d$ bộ đếm."
- Đo lại vì trần của trang có hình là 30. Nếu vượt, bỏ "các phần tử dùng chung ô" ở dòng thứ hai, vì hình H10 đã nói ý đó.

**`s03-12`.**
- Thêm nửa câu lý do sau định nghĩa: "đều chưa đủ: một ô ngẫu nhiên chung cho mọi phần tử vẫn đều."
- Hoặc chuyển dòng định nghĩa họ phổ dụng sang `s03-16` (xem §6).

**`s03-14`.**
- Ghi rõ dòng "$\mathrm b,\mathrm c,\mathrm d$ đúng: có hàng không va chạm" thuộc fragment 7, cùng dòng "Lời giải:". Nếu dòng này đứng sẵn từ đầu, nó lộ đáp án.
- Ở hàng 15, viền đậm hai ô của $\mathrm a$ (ô 0 của $A_1$, ô 1 của $A_2$). Như vậy bước *lấy cực tiểu* nhìn thấy được trước khi đọc lời giải.

**`s03-15`.**
- Việc của sinh viên đổi thành: "Bảng $2\times3$ có $r=15$, $m=3$: $2r/m$ bằng bao nhiêu, $\widehat f_{\mathrm a}=8$ có vượt $f_{\mathrm a}+2r/m$ không?" Đáp số 10; $8<15$. Ví dụ chính của mạch nối thẳng với định lý và không còn trùng Bài tập 09.4.
- Sửa trường "Quyết định": hoặc bỏ câu về dòng thay số, hoặc thêm dòng thay số hiển thị $\kappa=1\,000,\ \varepsilon=0{,}5:\ \varepsilon r/\kappa=0{,}0005\,r$.

**`s03-16`.**
- Chuyển dòng "Bảng $2\times3$, $\mathrm a$: …" xuống ngay sau công thức $\Pr[Z_j\ge2r/m]\le\tfrac12$, để câu dẫn "Markov cho mỗi hàng:" đứng liền công thức nó dẫn.
- Nối dài dòng đó: "… thực tế $Z_1=Z_2=3$, dưới ngưỡng $2r/m=10$: không hàng nào thất bại."

**`s03-17`.** Giữ nguyên.

---

## 5. Hình đề xuất

| Mã | Trang | Thay đổi | Thành phần, số liệu, chú thích |
|---|---|---|---|
| H8 | `s03-03` | giữ | Bản đã sửa đạt yêu cầu. |
| H10 | `s03-11` | giữ | Bản đã sửa đạt yêu cầu. |
| Dải vị trí | `s03-08` | thêm trong KaTeX, không phải SVG | Mười lăm chữ $\mathrm a\ldots\mathrm b$, chỉ số 1–15 dưới mỗi chữ, gạch dưới 3, 8, 13. |
| Ô của $\mathrm a$ | `s03-14` | thêm kiểu viền trong bảng | Hàng 15: hai ô "8" của $\mathrm a$ viền đậm, thêm nhãn chữ "ô của a" (không chỉ dùng màu). |
| Hình trung vị (tùy chọn) | trang Hệ quả, nếu dùng phương án §6 | thêm | Trục số log, khoảng $G=(d/8,8d)$ tô nhạt. Năm chấm đã sắp, chấm giữa $M$ viền đậm nằm trái $G$; ngoặc dưới ba chấm đầu, nhãn "3 giá trị ngoài". Nhãn: "G", "M", "3 giá trị ngoài". Hình chở bước 1 của chứng minh. |

---

## 6. Cân đối số trang (trần 72)

| Phương án | Thao tác | Thay đổi |
|---|---|---|
| A (khuyến nghị) | Mọi sửa đổi ở §4 làm trong trang | 0; mạch 3 vẫn 18 trang, phần giảng 72/72 |
| B (khi `s03-04` vượt 40) | **Gộp `s03-12` vào `s03-13`:** công thức $A_j=f_u+Z_j$, chú giải và Trực quan lên đầu trang listing (giống cách `s03-07` đặt $X$); bỏ dòng "Mỗi hàng cộng một ô; lấy ô nhỏ nhất." **Chuyển định nghĩa họ phổ dụng sang `s03-16`**, ngay trước "Phổ dụng cho …" (trần 50, cần đo lại) | −1 |
| B | **Tách `s03-04`:** Bổ đề cùng chứng minh (`s03-04`, `s03-05`), rồi trang mới "Mẹo trung vị cho phép gộp" (Hệ quả, $\eta$ có nhãn, Lưu ý về nhóm, 147 bit, hình trung vị tùy chọn) | +1 |
| B, tổng | | 0; vẫn 18 trang |

Phương án B còn sửa luôn L8, vì định nghĩa phổ dụng về đúng chỗ nó được dùng.

---

## 7. Kiểm số liệu

Tôi đã tính lại các số mới hay đã sửa, tất cả khớp ghi chú:
- $38/6\approx6{,}33$; các trung bình nhóm 4, 5, 10.
- $4\eta\approx0{,}573$; $0{,}573^{10{,}5}\approx0{,}0029$; với $q=11$ là $\approx0{,}047$.
- Ghép theo phần tử: 25 + 16 + 9 + 9 = 59.
- $\sqrt{1\,304}\approx36{,}1$, tức 61% của 59; với 100 biến là 3,6, tức ≈ 6%.
- Ước lượng AMS 75, 45, 45. Đổi thứ tự hai lời gọi thì biến 1 thành $(\mathrm c,4)$, $X=105$.
- Bảng $2\times3$ hàng cuối: $[5{+}3,4,3]$, $[3,5{+}3,4]$.
- $r/m=5$, $2r/m=10$; $(r-f_{\mathrm a})/m=10/3$.
- Bài tập 09.4: $m=2\,000$, $t=7$, $mt=14\,000$.

---

## 8. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9: phần Kể lại vẫn còn chỗ "không rút ra được" ở `s03-04` (bảo đảm của thuật toán nào, $\eta$, $\lambda$) và ở chi phí (`s03-02`, `s03-07`). Cầu nối ở `s03-01` mới rút ra được một phần. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn hở $\eta$, $\lambda$. So với bản trước, phần trực quan tiến bộ rõ (H8, H10, `s03-08`, `s03-09`, `s03-14`, `s03-15`). Phần "từ lý thuyết đến thuật toán" tiến chậm, vì `s03-04` còn nguyên lỗi và chi phí bị mất.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

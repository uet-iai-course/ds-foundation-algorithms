# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Hàm băm thay hoán vị và chia nhóm hàng", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Hàm băm thay hoán vị và chia nhóm hàng", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard mạch 5 (vòng 3): Hàm băm thay hoán vị và chia nhóm hàng, Bài 05

Nhận xét trước dùng số trang cũ. Bản này đã bỏ trang cài đặt cũ và thêm trang `s05-13`, nên số trang đổi như sau: cũ 07 → mới 06, 08 → 07, 09 → 08, 10 → 09, 11 → 10, 12 → 11, 13 → 12. Mọi mã trang dưới đây là **số mới**, viết tắt `s05-kk` cho `lec05-s05-kk`.

## 0. Tóm tắt

Vòng sửa này làm được phần lớn những gì nhận xét trước yêu cầu, và làm tốt:
- **Lead `s05-00` và hình H13 ở `s05-01`:** đã có giá của hoán vị và cái lợi của hàm băm.
- **H14 ở `s05-03`:** vẽ bằng số thật, đủ ba khả năng "giảm / so, giữ / không xét".
- **Bảng vết `s05-05`:** chuyển sang dạng lưới, có ký hiệu riêng cho ô giảm và ô so mà giữ, và có hàng đổi giá trị về phần tử.
- **Bất biến `s05-06`:** đã khép với định nghĩa.
- **H16 ở `s05-09`:** không còn lộ chữ ký của $S_2$, $S_3$.
- **`s05-13` và H26 (mới):** trang cải tiến chia nhóm theo giá trị băm theo phương án đầy đủ.
- **`s05-14`:** cột "Không chệch khi" hết mâu thuẫn với listing.

Còn bốn lỗ hổng lớn:
1. **`s05-13` thiếu giả thiết bắt buộc.** Trang bỏ giả thiết "$f$ chọn đều trong mọi song ánh", trong khi chính bảng "Kết quả chính" của phần chung (mục 4.3) ghi đây là giả thiết không được bỏ. Dải dưới của H26 cũng chưa cho thấy vì sao *mỗi* nhóm cho xác suất trùng bằng $s$.
2. **`s05-08` (điều kiện gcd) vẫn đứng sau trang chi phí** và vẫn ghi là "cải tiến". Dòng Lưu ý còn mất "120 hoán vị", nên con số $13/20$ lại khó hiểu.
3. **`s05-07` thiếu công thức tổng.** Mặt trang không có $nC+nR'+nL$, không có dòng thay số 36/56, cũng không nói vì sao ma trận đầy đủ tốn thêm $RC$. Phần chung (mục 4.2) lại hứa dòng thay số ở đúng trang này.
4. **Cải tiến 2 không có độ phức tạp trong vòng của nó** (`s05-09` … `s05-12`). Vì vậy câu "chi phí không đổi" ở `s05-13` không có mốc để so.

---

## 1. Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-15`.*

### 1.1 Ý đồ của phần này

Mạch 4 dùng hoán vị để tính chữ ký. Nhưng một hoán vị của $2^{32}$ mã tốn $1{,}7\cdot10^{10}$ byte, và cách làm đó đọc dữ liệu lệch thứ tự lưu (`s05-00`). Mạch 5 thay hoán vị bằng hàm băm hàng chỉ cần lưu hai hệ số, và tính chữ ký trong một lượt đọc theo hàng, giữ số nhỏ nhất (`s05-01` … `s05-07`). Sau đó mạch bớt $n$ hàm băm xuống còn một bằng cách chia hàng thành $n$ nhóm. Chia theo mã hàng thì ước lượng bị chệch, nên mạch sửa bằng cách chia theo giá trị băm (`s05-09` … `s05-13`), rồi đặt ba cách cạnh nhau (`s05-14`).

**Kể được.** Chỉ có một chỗ phải tự đoán: vì sao "đọc lệch thứ tự lưu" là xấu. Tôi đoán từ cụm "quét một lượt" trong lead, vì trang không nhắc bài toán 2 đòi một lượt đọc.

### 1.2 Từng phương pháp

**(a) Hàm băm hàng thay hoán vị (`s05-01`, `s05-02`)**
- *Ý tưởng:* một song ánh $f_i$ xếp các hàng theo giá trị băm tăng dần, nên nó cho một hoán vị. Hàng có giá trị băm nhỏ nhất trong cột chính là MinHash theo hoán vị đó.
- *Cách làm:* băm mỗi hàng. Trong mỗi cột, lấy giá trị nhỏ nhất trên các hàng có ô 1. Với $S_1$ và $f_1$, giá trị đó là $f_1(\mathrm a)$, nên a là MinHash.
- *Vì sao giải được vấn đề:* chỉ cần lưu $\alpha,\beta$ thay cho $R$ số (ô góc của H13). Vì $f_i$ là song ánh, hai ô trùng nhau đúng khi hai MinHash trùng nhau, nên tỷ lệ trùng vẫn là $\widehat s$. Đặt dải "mạch 4: $\pi_1$" cạnh dải của $f_1$, tôi kiểm được bằng mắt rằng hai thứ tự giống nhau.
- *Khác cách trước:* không lưu cả dãy hoán vị, chỉ lưu hai hệ số.
- **Không rút ra được từ trang chiếu:**
  - `s05-01`: dòng "Việc của sinh viên" vẫn là "sắp năm hàng theo $f_1$", mà hình đã vẽ sẵn thứ tự của $f_1$. Dải $f_2$ để trống, nhưng không ai giao cho tôi điền nó.
  - `s05-01`, `s05-02`: $f_i$ phải được chọn *ngẫu nhiên* để thứ tự nó sinh ra ngẫu nhiên như $\pi$ của mạch 4. Ý này chỉ hiện muộn, ở `s05-08` (dòng $13/20$) và `s05-14` ("$f_i$ cảm sinh hoán vị đều").
  - $\alpha$, $\beta$ là gì: tôi phải đoán từ $(r+1)\bmod5$ và $(3r+1)\bmod5$. Dạng $(\alpha r+\beta)\bmod R$ chỉ xuất hiện ở `s05-08`.

**(b) TÍNH-CHỮ-KÝ với CẬP-NHẬT-HÀNG (`s05-03` … `s05-07`)**
- *Ý tưởng:* phép lấy min không phụ thuộc thứ tự, nên đọc mỗi hàng một lần, băm hàng đó một lần, rồi giữ số nhỏ hơn ở các cột có ô 1.
- *Cách chạy:*
  1. Đặt mọi ô bằng vô cực.
  2. Với mỗi hàng: tính véc-tơ $n$ giá trị băm. Với mỗi cột có ô 1 ở hàng đó, so từng tọa độ: số mới nhỏ hơn thì ghi đè, không thì giữ. Cột không có ô 1 thì không xét.
  3. Hết dữ liệu thì trả $\mathrm{SIG}$.

  H14 cho tôi thấy đủ ba trường hợp trên hàng c, và bảng lưới `s05-05` cho thấy từng ô đổi ra sao qua năm hàng.
- *Vì sao đúng:* bất biến nói mỗi ô là min trên các hàng đã đọc. Cột ngoài $K(r)$ không đổi vì hàng $r$ không có ô 1 ở cột đó. Hết dữ liệu thì ô đúng bằng định nghĩa, với mọi thứ tự đọc.
- *Khác cách trước:* đọc theo thứ tự lưu chứ không theo hoán vị, và giữ min chứ không dừng ở phần tử đầu tiên.
- **Không rút ra được từ trang chiếu:**
  - `s05-04`: vì sao không khởi tạo bằng 0. Dòng "khởi tạo 0 cho mọi $\widehat s=1$" chỉ cho kết luận. Mắt xích "không giá trị băm nào nhỏ hơn 0, nên mọi ô giữ 0" vẫn thiếu.
  - `s05-07`: tổng chi phí là bao nhiêu (tôi phải tự nhân hai cột của bảng), vì sao ma trận đầy đủ tốn thêm $RC$, và bốn tập ra bao nhiêu thao tác. Đề bài bảo tôi "đếm cho bốn tập" mà trang không có số để đối chiếu.
  - `s05-05`: chữ ký cuối cùng gồm những số nào. Ô ngoài $K(r)$ để trống, nên tôi phải dò ngược từng cột lên hàng gần nhất có số. Hàng "chữ ký mạch 4" đổi về phần tử ngay, bỏ qua bước *trả chữ ký*.

**(c) Điều kiện $\gcd(\alpha,R)=1$ (`s05-08`)**
- *Kể được:* phát biểu; hai chiều của ý tưởng chứng minh; ví dụ $\alpha=2$, $R=4$ cho $f(2)=f(0)$; và hậu quả: hai hàng cùng giá trị thì hai ô trùng dù MinHash khác.
- **Không rút ra được từ trang chiếu:**
  - "20 hàm mod 5: $S_1,S_4$ trùng $13/20\ne2/3$" đếm cái gì, và vì sao lệch. Bản trước còn ghi "không phải 120 hoán vị", bản này bỏ mất ý đó.
  - Với $R=2^{32}$ thì chọn $\alpha$ thế nào. Ghi chú có câu "$\alpha$ lẻ, đúng lựa chọn của datasketch", nhưng trang không có.
- Trang đứng giữa trang chi phí và trang "băm mỗi hàng $n$ lần". Tôi không nối được nó với chữ "song ánh" ở `s05-01`, `s05-02`, vốn đứng trước sáu trang.

**(d) TÍNH-CHỮ-KÝ-THEO-NHÓM với ƯỚC-LƯỢNG-BỎ-VÔ-CỰC (`s05-09` … `s05-12`)**
- *Ý tưởng:* dùng một hàm băm và $n$ nhóm hàng liên tiếp. Tọa độ $i$ là MinHash của phần tập nằm trong nhóm $i$.
- *Cách chạy:* với mỗi hàng, tìm nhóm của nó, băm một lần, rồi giữ số nhỏ hơn ở *một* tọa độ của các cột có ô 1. Khi ước lượng, bỏ những tọa độ mà cả hai cột đều vô cực, rồi đếm tỷ lệ trùng.
- *Vì sao giải được vấn đề:* mỗi hàng băm một lần thay vì $n$ lần (`s05-09`, dòng 1).
- *Vì sao bỏ $\infty$:* kể được nhờ dòng $S_4=\{7\}$ ở `s05-11`. Đếm cả $\infty$ cho $1/2$, trong khi SIM bằng 0.
- *Vì sao chệch:* kể được nhờ bảng ở `s05-12`. Kỳ vọng chia đều cho các nhóm, mỗi nhóm một phiếu; còn SIM cân theo cỡ hợp của từng nhóm.
- **Không rút ra được từ trang chiếu:**
  - Ở `s05-09` … `s05-12`, chi phí của thuật toán này là bao nhiêu. Con số $nC+R'+L$ chỉ có ở `s05-14`.
  - "Nhóm rỗng" (nhãn H16 ở `s05-09`) và "nhóm $i$ không rỗng" (`s05-12`): nhóm nào cũng có bốn hàng, nên tôi không hiểu "rỗng" là gì. Thực ra ý là *tập* không có hàng nào trong nhóm.
  - "Thứ tự cảm sinh trên nhóm đều" (`s05-12`) nghĩa là gì.
  - Thuật toán có tính đúng $\mathrm{SIG}$ của "Đầu ra" không. Trang tiêu đề "Tính đúng" ở `s05-12` chỉ có xác suất trùng, không có ý (a).

**(e) Chia nhóm theo giá trị băm (`s05-13`)**
- *Ý tưởng:* hàng vào nhóm nào là do giá trị băm của nó quyết định, không do mã hàng. Vì thế mỗi nhóm chứa một phần ngẫu nhiên của hợp.
- *Cách làm:* chỉ thay một dòng *chọn nhóm*.
- *Vì sao giải được vấn đề:* dải trên của H26 cho thấy chia theo mã hàng thì nhóm 1 chỉ có phần tử Y, nên luôn "khác", và trung bình là $1/3$. Dải dưới cho thấy chia theo giá trị thì phần tử rơi ngẫu nhiên vào hai nhóm, trung bình $1/2$, bằng SIM.
- *Khác cách trước:* cùng chi phí, nhưng ước lượng không chệch.
- **Không rút ra được từ trang chiếu ở `s05-13`:**
  - Vì sao *mỗi* hộp của dải dưới cho xác suất trùng $2/4$. Hình chỉ ghi "trung bình 1/2".
  - Kết quả cần $f$ ngẫu nhiên đều trên mọi song ánh. Không có giả thiết này trên trang, tôi sẽ tưởng hàm affine của `s05-08` dùng được, trong khi `s05-08` vừa cho thấy họ affine lệch.
  - Vì sao "cận $1/(2\sqrt n)$ không áp dụng".
  - "Chi phí không đổi" là so với con số nào.
  - Ước lượng không chệch nhờ bỏ tọa độ rỗng: trang không nhắc ƯỚC-LƯỢNG-BỎ-VÔ-CỰC.

### 1.3 Công thức chính

| Công thức (trang) | Kể lại từng thành phần |
|---|---|
| $\mathrm{SIG}(i,c)=\min\{f_i(r):M(r,c)=1\}$, $\min\varnothing=+\infty$ (`s05-02`) | (1) giá trị băm của từng hàng; (2) chỉ lấy các hàng có ô 1 ở cột $c$; lấy số nhỏ nhất; cột rỗng cho vô cực. **Kể được.** Dòng thay số thiếu "$=1$". |
| Song ánh: ô trùng ⇔ MinHash trùng (`s05-02`) | Song ánh nên mỗi giá trị chỉ ứng với một hàng; hai ô bằng nhau tức là hai MinHash cùng một hàng. **Kể được.** |
| Bất biến $\min\{f_i(r):r\in P,\ c\in K(r)\}$ (`s05-06`) | Mỗi ô là min trên các hàng đã đọc có ô 1 ở cột $c$. Khởi tạo, duy trì, kết thúc đều kể được. Riêng "$\min(\cdot,f_i(r))$" phải đoán rằng dấu chấm là "ô cũ". |
| Bảng chi phí `Lần × Mỗi lần` (`s05-07`) | $nC$: khởi tạo từng ô; $R'$ hàng, mỗi hàng $n$ phép băm; $L$ ô 1, mỗi ô $n$ phép so; bộ nhớ $nC+n$. **Không rút ra được** tổng, số cho bốn tập, và lý do của "thêm $RC$". |
| $f$ affine song ánh ⇔ $\gcd(\alpha,R)=1$ (`s05-08`) | Kể được cả hai chiều. **$13/20$ đếm gì và vì sao lệch $2/3$: không rút ra được.** |
| $\lvert\{i\in J:a_i=b_i\}\rvert/\lvert J\rvert$ (`s05-10`) | $J$: các tọa độ có ít nhất một giá trị hữu hạn; tử số đếm tọa độ trùng. **Kể được** nhờ dòng $S_4$ ở `s05-11`. |
| $\Pr[\mathrm{SIG}(i,c)=\mathrm{SIG}(i,c')]=\mathrm{SIM}(S^{(i)},T^{(i)})$ (`s05-12`) | Xác suất trùng ở tọa độ $i$ bằng Jaccard của hai phần tập trong nhóm $i$. Kể được, nhưng vế trái viết theo cột $c,c'$ còn vế phải viết theo tập $S,T$. |
| "Kỳ vọng: trung bình" và "SIM: theo cỡ hợp" (`s05-12`) | Mỗi nhóm một phiếu, hay cân theo số phần tử của hợp. **Kể được**, đủ ba hàng. |
| $\mathbb E[\widehat s]=s$ khi chia theo $\lfloor f(r)/m\rfloor$ (`s05-13`) | Kể được ý "phần ngẫu nhiên của hợp". **Không rút ra được** giả thiết của kết quả và xác suất của từng nhóm. |
| $nC+nR'+nL$, $nC+R'+L$ (`s05-14`) | Kể được nhờ dòng "Trực quan.": mỗi ô 1 cập nhật một tọa độ thay vì $n$. Nhưng công thức chỉ có ở trang so sánh. |

### 1.4 Thứ tự cần sửa trước hết

1. `s05-13`: thiếu giả thiết $f$ đều; dải dưới của H26 chưa có xác suất của từng nhóm; câu "chi phí không đổi" không có mốc.
2. `s05-07`: thiếu tổng, dòng thay số và lý do của $RC$ (đã hứa ở phần chung, mục 4.2).
3. `s05-08`: sai chỗ, dòng Lưu ý bỏ lửng, thiếu "$\alpha$ lẻ".
4. `s05-01`: việc của sinh viên lệch với hình; thiếu ý "$f_i$ chọn ngẫu nhiên".
5. `s05-10`, `s05-12`, `s05-09`: chi phí và tính đúng của cải tiến 2; chữ "rỗng" dùng hai nghĩa; "thứ tự đều" không được giải thích.
6. `s05-05`, `s05-04`: thiếu hàng *trả chữ ký*; Lưu ý khởi tạo 0 thiếu mắt xích.

---

## 2. Đối chiếu với nhận xét trước

| # | Đề xuất trước | Trang (số mới) | Trạng thái | Đánh giá |
|---|---|---|---|---|
| 1 | Lead nêu $1{,}7\cdot10^{10}$ byte và "đọc lệch thứ tự lưu" | `s05-00` | **đã làm, tốt** | Đúng câu đề xuất, 21 âm tiết. |
| 2 | H13: dải "mạch 4", ô góc, "a trước d", dải $f_2$ để trống; đổi việc của sinh viên | `s05-01` | **một phần lớn** | Hình làm đủ. "Việc của sinh viên" vẫn là sắp theo $f_1$ (đã vẽ sẵn). Phần chung (mục 5, H13) vẫn ghi nhãn "đúng $\pi_2$" cho dải để trống. |
| 3 | "$\min(1,4)=1=f_1(\mathrm a)$"; nối với $\widehat s$; chuyển "Trực quan." | `s05-02` | **gần đủ** | Đã nối với $\widehat s$ và đã chuyển dòng Trực quan. Dòng thay số ghi "$\min(1,4)$ là $f_1(\mathrm a)$", thiếu "$=1$". |
| 4 | Chuyển trang gcd lên sau `s05-02`; ý tưởng chứng minh; hậu quả; dòng Lưu ý | `s05-08` | **nội dung: đã làm; vị trí: chưa** | Đủ hai chiều chứng minh và hậu quả. Vẫn đứng sau chi phí, vẫn ghi "bước 9, cải tiến". Dòng Lưu ý **mất "120 hoán vị"**, kém hơn bản trước. |
| 5 | H14 bằng số thật ở hàng c; "Nhắc lại: $K(r)$" | `s05-03` | **đã làm, tốt** | Số đúng: trước $(1,1),(\infty,\infty),(2,4),(1,1)$, $v=(3,2)$. Còn thiếu nhãn hàng $f_1$/$f_2$ và nhãn "sau a, b" cho lưới "trước". |
| 6 | Lưu ý khởi tạo 0 ở listing; đổi chỗ hai cột | `s05-04` | **một phần** | Có dòng Lưu ý nhưng thiếu mắt xích "không giá trị nào nhỏ hơn 0". Cột trái vẫn là CẬP-NHẬT-HÀNG. |
| 7b | Fragment đổi về phần tử | `s05-05` | **đã làm, tốt** | a/d, c/c, e/d, a/d: đúng. |
| 7c | Bảng lưới hai tầng, hàng khởi tạo, phân biệt "giảm" và "so mà giữ" | `s05-05` | **đã làm, tốt** | Tôi kiểm cả năm hàng, đều đúng. Còn thiếu hàng *trả chữ ký* và nhãn tầng. |
| 8 | Bỏ trang cài đặt, gộp vào listing | (cũ `s05-06`) | **đã làm** | Giải phóng một trang cho `s05-13`. |
| 9 | Khép bất biến ("= định nghĩa", "vì $r$ không có ô 1") | `s05-06` | **đã làm, tốt** | Hệ quả chia khối không còn trên mặt trang, chấp nhận được nếu ghi chú diễn giả giữ ý này. |
| 10 | "$L$ ô 1"; bộ nhớ; lý do của $RC$; 36/56; số phép so như nhau với mọi thứ tự | `s05-07` | **một phần** | Đã có $L$, bộ nhớ, "mọi thứ tự". Chưa có 36/56 và lý do của $RC$; mặt trang cũng không có tổng. |
| 11 | H16 không lộ chữ ký; "MinHash nhỏ"; dòng 2 | `s05-09` | **đã làm, tốt** | Nhãn "nhóm rỗng" cần đổi (mục 4.6). |
| 12 | Listing gọi CẬP-NHẬT-HÀNG; thêm dòng chi phí | `s05-10` | **chưa** | Không gọi lại hàm con là hợp lý, vì listing phải chép từ Thuật toán 05.29 của ghi chú. Dòng chi phí thì không vướng gì mà vẫn chưa có. |
| 13 | "Ba tập mới"; "nhóm rỗng ở cả hai không phải phần tử chung" | `s05-11` | **một phần** | Có "ba tập mới". Câu lý do chưa có. |
| 14a | Hàng $S_2,S_3$ thêm "$=1/2$" | `s05-12` | **đã làm** | — |
| 14b | Trang cải tiến chia theo giá trị băm, có H26 | `s05-13` | **đã làm (phương án đầy đủ), chưa trọn** | Bố cục và H26 tốt. Thiếu giả thiết $f$ đều, xác suất của từng hộp, và mốc cho "chi phí không đổi". |
| 14c | Điều kiện $S^{(i)}\cup T^{(i)}\ne\varnothing$ | `s05-12` | **một phần** | Viết thành "nhóm $i$ không rỗng", mơ hồ. |
| 15 | Tách cột byte và cột thao tác | `s05-14` | **một phần** | Cột "Không chệch khi" đã sửa. Cột "Kho" vẫn trộn byte với số phép băm. |
| 16 | Bài tập: thứ tự cảm sinh, đổi về phần tử | `s05-15` | **đã làm, tốt** | "c, b, a, e, d" và "a, c, b, c" đều đúng. |
| — | "Thứ tự trong nhóm đều" nghĩa là gì | `s05-12` | **chưa** | — |

Tổng: khoảng 10 đề xuất làm tốt, 6 làm một phần, 2 chưa làm.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 5 có cải tiến 1 (TÍNH-CHỮ-KÝ, vòng gần đầy đủ) và cải tiến 2 (THEO-NHÓM, vòng rút gọn), cộng cải tiến của cải tiến 2 (`s05-13`).

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| T1 | Trình tự bước 5 → 4 → 5: `s05-01` ghi là ý tưởng, nhưng nội dung là *tính chất* (song ánh cảm sinh hoán vị, MinHash là hàng có $f$ nhỏ nhất). Sửa nhãn thành bước 4 là hết lệch. | `s05-01` | thấp |
| T2 | Trang gcd là tính chất của đầu vào. Nó là điều kiện để `s05-01`, `s05-02` đúng, cộng một điểm cài đặt ($\alpha$ lẻ). Thế mà nó ghi "bước 9, cải tiến" và chen giữa chi phí (`s05-07`, kết bằng $nR'$ phép băm) với giới hạn mở cải tiến 2 (`s05-09`, "băm mỗi hàng $n$ lần"), làm đứt mạch "chi phí → giới hạn → cải tiến". | `s05-08` | **trung bình–cao** |
| T3 | Bước 7 (cài đặt) chỉ có một dòng "Lưu ý", và nội dung dòng đó là tính đúng (khởi tạo 0), không phải cài đặt. Điểm cài đặt thật của ghi chú ($\alpha$ lẻ khi $R=2^{32}$) không có trên mặt trang. | `s05-04` | thấp |
| T4 | Đánh giá cải tiến 1: tốt nhất / xấu nhất mới có nửa câu ("$nL$ phép so mọi thứ tự"); chưa nói chỉ số phép gán đổi theo dữ liệu. Thiếu tổng và dòng thay số. | `s05-07` | trung bình |
| T5 | Vòng rút gọn của cải tiến 2 thiếu độ phức tạp. Con số này chỉ có ở bảng so sánh `s05-14`. | `s05-09` … `s05-12` | trung bình |
| T6 | Tính đúng của cải tiến 2 (Mệnh đề 05.30(a): đúng từng nhóm) không có trên trang "Tính đúng". | `s05-12` | thấp |
| T7 | `s05-13` ghi "bước 10". Bước 10 là bài tập; cải tiến là bước 9. | `s05-13` | thấp |
| T8 | Vòng rút gọn của `s05-13` có ý tưởng, mã giả (một dòng thay) và chi phí, nhưng thiếu giả thiết của tính chất. | `s05-13` | **cao** |
| T9 | Listing cải tiến 2 không gọi lại CẬP-NHẬT-HÀNG. Đó là vì ghi chú cũng không gọi; xem đề xuất làm nổi hai dòng khác ở 4.5. | `s05-10` | thấp |
| T10 | Bài tập cuối mạch chỉ luyện cải tiến 1. Bài 05.6 (chia nhóm) nằm ở bài tập về nhà. Chấp nhận được. | `s05-15` | thấp |
| ✓ | Mỗi listing có chạy tay ngay sau, hiện dần từng hàng (`s05-04` → `s05-05`, `s05-10` → `s05-11`). Có bất biến và cách giữ (`s05-06`). Giới hạn mở cải tiến 2 nằm đúng chỗ (`s05-09`, dòng 1). Không lặp ứng dụng của mạch 1. Không có đoạn mã. | — | đạt |

---

## 4. Đề xuất theo trang (theo thứ tự ưu tiên)

Số đếm ghi dưới đây là ước lượng; người viết deck cần đo lại bằng `deck_lint.py`.

### 4.1 `s05-13`: giả thiết, cơ chế và xác suất của từng hộp (sửa T7, T8)

**Mặt trang**, thay ba dòng hiện có:
- "Thay *chọn nhóm* bằng $i\leftarrow\lfloor f(r)/m\rfloor+1$; cùng chi phí $nC+R'+L$."
- "**Mệnh đề.** Nếu $f$ chọn đều trong mọi song ánh và bỏ tọa độ rỗng, min của mỗi nhóm bốc đều từ cả hợp: $\mathbb E[\widehat s]=s$."
- Dòng "Cận $1/(2\sqrt n)$ …" chuyển sang ghi chú diễn giả, kèm lý do: các tọa độ dùng chung một $f$ nên không độc lập. Nếu còn chỗ thì giữ trên trang dạng "Một $f$ cho mọi tọa độ: không dùng cận $1/(2\sqrt n)$."

Số đếm: khoảng 28–30 khi bỏ dòng cận (trần 30 vì trang có hình). Mục "Mạch / bước" sửa thành "bước 9".

**H26, dải dưới:**
- Trong mỗi hộp, vẽ sẵn hai chỗ trống "?" cho phần tử rơi vào, và một ô "nhỏ nhất" viền đậm.
- Dưới mỗi hộp ghi nhãn "X: 2 trên 4" (4 âm tiết). Đây là ý cốt lõi: hộp nào cũng trùng với xác suất $x/(x+y)=2/4$, vì phần tử nhỏ nhất bốc đều từ *cả* hợp.
- Giữ "trung bình 1/2", "bằng SIM" ở bên phải.
- Đặt dải dưới ngay dưới dải trên, cột "phiếu" thẳng hàng, để mắt so được "0 | 2/3" với "2/4 | 2/4".

### 4.2 `s05-08`: chuyển chỗ và viết đủ dòng Lưu ý (sửa T2, T3)

**Vị trí:** đặt ngay sau `s05-02`, trước trang ý tưởng quét hàng. Mục "Mạch / bước" ghi "bước 4, tính chất của đầu vào". Khi đó chuỗi bước 4 liền một khối: `s05-01` (tính chất), `s05-02` (định nghĩa), trang gcd. Chi phí `s05-07` cũng nối thẳng sang giới hạn ở `s05-09`.

Việc chuyển kéo theo đánh số lại `s05-03` … `s05-08`, và phải sửa các chỗ dẫn tới chúng trong phần chung: câu hỏi trọng tâm, câu hỏi của mạch, mục 3 và mục 4. Nếu tác giả không muốn đánh số lại, ít nhất phải sửa nhãn "cải tiến".

**Mặt trang:** dòng Lưu ý viết lại thành:
> "**Lưu ý:** họ mod 5 có 20 hàm, ít hơn 120 hoán vị: $S_1,S_4$ trùng ở 13 hàm, $13/20\ne2/3$."

Số đếm khoảng 51 so với trần 50, nên rút một chữ ở dòng chứng minh: "buộc $R$ chia hết…" thành "$R\mid\alpha(r-r')$".

**Điểm cài đặt:** chuyển sang dòng Lưu ý của trang listing (4.7).

### 4.3 `s05-07`: tổng, dòng thay số, lý do của $RC$ (sửa T4; phần chung, mục 4.2)

- Bảng thêm cột "Đóng góp" ($nC$, $nR'$, $nL$) và hàng cuối "*tổng*" | | | $nC+nR'+nL$. Cột "Lần" của hàng cuối ghi "$L$ ô 1".
- Thay hai dòng cuối bằng:
  > "Bốn tập: $8+10+18=36$. Ma trận đầy đủ đọc thêm $RC=20$ ô để lập $K(r)$: $56$."
  >
  > "Mọi thứ tự: đúng $nL$ phép so, chỉ số phép gán đổi; bộ nhớ $nC+n$."
- Số đếm khoảng 42 so với trần 40. Để bù, rút "**Mô hình:** băm, so, gán: một phép." thành "**Mô hình:** mỗi băm, so, gán một phép", hoặc bỏ "$\mathrm{SIG}$, $v$". Đo lại.

### 4.4 `s05-01`: việc của sinh viên và tính ngẫu nhiên

- **Việc của sinh viên:** "đọc cột $f_2$, viết thứ tự cảm sinh vào dải trống, so với $\pi_2$".
- **Mặt trang**, nối vào dòng 1: "… song ánh $f_i$ chọn ngẫu nhiên cho một hoán vị ngẫu nhiên." (khoảng +3)
- **Thuật ngữ tiếng Anh** ở lần đầu trên mặt trang (VP-DSFA-10): "hàm băm hàng (row hash function)" ở trang này. Nếu vượt 30 thì đặt "(bijection)" ở `s05-02`.
- **H13:** bỏ nhãn "đúng $\pi_2$" (dải để trống). Sửa luôn hàng H13 ở mục 5 của phần chung.

### 4.5 `s05-10`: chi phí và tính đúng của cải tiến 2 (sửa T5, T6, T9)

- Dòng "Đầu ra" thêm: "… ; đúng nhờ bất biến của TÍNH-CHỮ-KÝ trên từng nhóm."
- Dòng mới ngoài `<pre>`: "Chi phí $nC+R'+L$; bộ nhớ $nC$." Số đếm khoảng 29 + 12 ≈ 41, trần 40, nên rút "*Chọn nhóm:* …" thành "Nhóm $i$: hàng $(i-1)m..im-1$."
- **Cho thấy hai dòng khác TÍNH-CHỮ-KÝ mà không đổi listing:** viền nhạt hai dòng `i ← ⌊r/m⌋ + 1` và `v ← f(r)`, kèm nhãn lề "khác TÍNH-CHỮ-KÝ". Nếu khung `pre` không cho tô thì ghi ý này vào ghi chú diễn giả.

### 4.6 `s05-09`, `s05-12`: thống nhất chữ "rỗng", giải thích "thứ tự đều"

- **`s05-09`, H16:** đổi nhãn "nhóm rỗng" thành "không ô 1" (3 âm tiết), vì nhóm 1 có bốn hàng; chỉ $S_1$ không có hàng nào trong đó.
- **`s05-12`, câu Mệnh đề:** viết lại thành
  > "**Mệnh đề.** Nếu $f$ đơn ánh và xếp các hàng của nhóm theo thứ tự ngẫu nhiên đều, $S^{(i)}\cup T^{(i)}\ne\varnothing$, thì"
- **Công thức hiển thị:** viết theo tập như ghi chú: $\Pr[\mathrm{SIG}(i,S)=\mathrm{SIG}(i,T)]=\mathrm{SIM}(S^{(i)},T^{(i)})$.
- Số đếm giữ khoảng 49–50.

### 4.7 `s05-04`: dòng Lưu ý mang điểm cài đặt

> "**Lưu ý:** $R=2^{32}$: chọn $\alpha$ lẻ để $f_i$ song ánh. Khởi tạo 0 thì không $f_i(r)$ nào nhỏ hơn, mọi ô giữ 0, mọi $\widehat s=1$."

Số đếm khoảng 28 + 14 ≈ 42; rút về 40 bằng cách bỏ "để $f_i$ song ánh". Dòng này cần trang gcd đứng trước (4.2).

Nên đặt TÍNH-CHỮ-KÝ ở cột trái: sinh viên đọc lời gọi trước, rồi mới đọc định nghĩa hàm con.

### 4.8 `s05-05`: hàng *trả chữ ký* và nhãn tầng

- **Trước hàng "chữ ký mạch 4"**, thêm hàng fragment "*trả chữ ký*" | | | $1,0$ | $3,2$ | $0,0$ | $1,0$. Sinh viên thấy $\mathrm{SIG}$ đầy đủ một lần, đúng nhãn bước của listing.
- **Hàng "chữ ký mạch 4":** đổi nhãn thành "đổi về phần tử (tra cột $v$)". Cột $v$ đã cho giá trị băm của từng hàng, nên sinh viên tự tra được, ví dụ $1\to\mathrm a$, $0\to\mathrm e$.
- **Đầu cột $S_c$:** ghi chú "trên $f_1$, dưới $f_2$".
- Số đếm khoảng 33, trần 40.

### 4.9 `s05-02`: thay số đủ, việc không lộ đáp án

- "Cột $S_1$, $f_1$: $\min(1,4)=1=f_1(\mathrm a)$; a là MinHash."
- **Việc của sinh viên:** tính $\mathrm{SIG}(2,1)$. Đáp án là $\min(1,0)=0=f_2(\mathrm d)$, MinHash d theo $\pi_2$. Lời giải ở ghi chú diễn giả.

### 4.10 `s05-14`: tách đơn vị

- Thay cột "Kho" bằng hai cột:
  - "Bộ nhớ phụ": $4{,}4\cdot10^{12}$ byte | $nC+n$ số | $nC$ số;
  - "Thao tác cả kho": "tới $nRC$" | $1{,}1\cdot10^{12}$ băm, $1{,}3\cdot10^{13}$ so | $4{,}3\cdot10^9$ băm, $5\cdot10^{10}$ so.
- Bù số đếm bằng cách bỏ "(cận trên)" ở đầu cột. Trần 60.

### 4.11 Sửa nhỏ

- **`s05-03`:** lưu ý cho người vẽ: lưới "trước" thêm nhãn "sau a, b"; nhãn hàng "$f_1$", "$f_2$".
- **`s05-06`:** viết "$\min(\text{ô cũ},f_i(r))$" thay cho "$\min(\cdot,f_i(r))$". Hệ quả chia khối (dùng ở lời giải 05.17 của recitation) để trong ghi chú diễn giả.
- **`s05-11`:** dòng $S_4$ nối thêm "nhóm không ô 1 ở cả hai không phải phần tử chung", nếu số đếm cho phép (35/40).
- **`s05-00`:** keys thêm "chia theo giá trị băm".

---

## 5. Đồng bộ với phần chung (`storyboard-chung.md`)

| Chỗ | Lệch | Sửa |
|---|---|---|
| Mục 4.2, hàng $nC+nR'+nL$ | Hứa dòng thay số 36/56 ở `s05-07`; mặt trang không có. | Thực hiện 4.3. |
| Mục 4.2, hàng $\mathrm{SIG}$ | Dòng thay số "$\min(1,4)=1$"; mặt trang thiếu "$=1$". | Thực hiện 4.9. |
| Mục 4.3, Mệnh đề 05.31 | "$f$ đều trong mọi song ánh" là giả thiết không được bỏ; `s05-13` bỏ nó. | Thực hiện 4.1. |
| Mục 5, H13 | Còn nhãn "đúng $\pi_2$" cho dải để trống. | Bỏ nhãn. |
| Mục 5, H16 | Vừa liệt kê đủ ba chữ ký, vừa ghi "ô chữ ký $S_2$, $S_3$ để trống"; nhãn "nhóm rỗng". | Bỏ phần cũ; đổi nhãn (4.6). |
| Mục 3, thuật ngữ | "song ánh" ghi lần đầu ở `s05-08`, nhưng đã có ở `s05-00`, `s05-01`. "Giá trị canh (sentinel)" ghi ở `s05-02` mà không có trên mặt trang nào. Không trang nào của mạch có tiếng Anh trong ngoặc. | Đặt "(row hash function)", "(bijection)" ở `s05-01`, `s05-02`; bỏ "giá trị canh" khỏi bảng hoặc đưa vào `s05-04`. |
| Nếu thực hiện 4.2 | Đánh số lại `s05-03` … `s05-08`. | Sửa mục 0 (quyết định 8), mục 1 (câu hỏi trọng tâm mạch 5), mục 3, mục 4.1, mục 4.3. |

---

## 6. Cân đối trang (trần 72, NT-DSFA-16)

Không đề xuất nào thêm trang:
- Mạch 5 giữ 16 trang, phần giảng giữ 72.
- Đề xuất 4.2 chỉ đổi chỗ một trang.
- Các trang tăng chữ (`s05-04`, `s05-05`, `s05-07`, `s05-08`, `s05-10`, `s05-13`) đều có chỗ rút ghi ở mục 4.
- H26 sửa trong tệp hình hiện có; số hình không đổi.

---

## 7. Chấm điểm

Mục Kể lại làm được nhiều hơn hẳn bản trước. Đã kể được: giá của hoán vị, cái lợi của hàm băm, ba khả năng khi quét một hàng, vết chạy tay từng ô, bất biến khép với định nghĩa, lý do bỏ $\infty$, nguồn gốc độ chệch, và ý "chia theo giá trị băm".

Vẫn còn những chỗ không rút ra được từ trang chiếu:
- `s05-01`: $f_i$ phải chọn ngẫu nhiên;
- `s05-07`: tổng chi phí và lý do của $RC$;
- `s05-08`: $13/20$ đếm gì;
- `s05-12`: chi phí của cải tiến 2 và ý "rỗng";
- `s05-13`: giả thiết và xác suất của từng nhóm.

Vì vậy hai tiêu chí đầu chưa đạt 9. Ở ý 3, ba công thức chưa kể đủ (chi phí ở `s05-07`, $13/20$, $\mathbb E[\widehat s]=s$), nên "Liên kết ví dụ–toán" cũng dưới 9.

Trực quan hóa tăng rõ: H13, H14, H16 vẽ lại, có H26, và bảng lưới ở `s05-05`. "Mạch dẫn dắt" bị kéo xuống vì trang gcd vẫn chen giữa chi phí và giới hạn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

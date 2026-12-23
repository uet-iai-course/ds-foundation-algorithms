# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia khối và gộp theo hàng khối", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `9ecd293` cộng thay đổi chưa commit; 12 trang (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chia khối và gộp theo hàng khối" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/5

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 5: “Chia khối và gộp theo hàng khối” (lec03-s05-00 → lec03-s05-11)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–4 và chỉ đọc ảnh cùng chữ trên 12 trang.)*

### 1. Ý đồ của phần này

Cuối mạch 4 (s04-10), một tác vụ MapReduce phải giữ cả véc-tơ điểm $r$ lẫn mảng tổng. Với một tỷ trang, phần này cần 16 tỷ byte, trong khi máy được giả sử chỉ có 4 tỷ. Mạch 5 chia tập trang thành $k$ đoạn để mỗi tác vụ chỉ giữ một phần điểm nguồn và một phần tổng đích. Cách thứ nhất là $k^2$ khối, mỗi khối một tác vụ. Cách này vừa bộ nhớ nhưng gửi tới Reduce tới $k$ cặp cho mỗi trang. Cách thứ hai cho một tác vụ đọc cả hàng khối, nên mỗi trang chỉ còn một cặp ($H=12n$). Đổi lại, số tác vụ chạy song song ít hơn. Ý đồ này **rút ra được** từ lec03-s05-00, s05-01, s05-06 và s05-10.

### 2. Các phương pháp

**(a) Một vòng theo $k^2$ khối** (s05-01 → s05-05)
- *Ý tưởng một câu:* cắt ma trận liên kết thành lưới $k\times k$; tác vụ $(a,b)$ chỉ đọc điểm của đoạn nguồn $V_b$ và chỉ cộng tổng cho đoạn đích $V_a$.
- *Từng bước:*
  1. Tính tổng điểm ở nút cụt, rồi tính phần chung $c$.
  2. Chạy $k^2$ tác vụ Map. Mỗi tác vụ duyệt các bản ghi trong khối của mình, gửi điểm nguồn chia bậc ra tới từng đích. Tác vụ ở khối chéo còn gửi thêm cặp khởi tạo “0” cho mỗi trang trong đoạn.
  3. Combine cộng các cặp cùng khóa trong một tác vụ.
  4. Reduce cộng các cặp của mỗi trang rồi tính “$\beta$ nhân tổng cộng $c$”.
- *Vì sao giải được:* mỗi tác vụ chỉ giữ $1/k$ véc-tơ điểm và $1/k$ mảng tổng, nên bộ nhớ chia $k$. Chọn $k=5$ cho ra 3,3 tỷ byte, dưới mức giả sử.
- *Khác MapReduce mạch 4:* chia cả phía đích chứ không chỉ chia phía nguồn. Mỗi đoạn điểm bị đọc $k$ lần. Mỗi trang có thể nhận tới $k$ cặp ở Reduce.
- *Chỗ không kể lại được:*
  - Đầu vào có $L$ bên cạnh các khối, nhưng không trang nào nói vì sao vẫn cần $L$. Tôi chỉ đoán ra từ gợi ý ở s05-11 (“C không có bản ghi trong khối nào”) rằng nút cụt biến mất khỏi các khối, nên phải lấy $\delta$ từ nơi khác. **Không rút ra được từ trang chiếu (lec03-s05-02).**
  - Các khối được lập từ $L$ thế nào, bao giờ lập, lập một lần hay mỗi vòng. **Không rút ra được từ trang chiếu (lec03-s05-02, s05-03).**
  - Vì sao cặp khởi tạo đặt ở khối chéo mà không ở khối khác. Tôi chỉ đoán được “mỗi hàng có đúng một khối chéo”. **Không rút ra được từ trang chiếu (lec03-s05-02, s05-05).**

**(b) Một vòng theo hàng khối** (s05-06 → s05-09)
- *Ý tưởng một câu:* một tác vụ ôm cả hàng khối $a$. Nó giữ nguyên mảng tổng của đoạn đích $V_a$ suốt thời gian chạy, lần lượt thay các đoạn điểm nguồn $r_1,\dots,r_k$, nên cộng xong tổng ngay tại chỗ.
- *Từng bước:*
  1. Tính $\delta$ và $c$.
  2. Mỗi hàng khối chạy một tác vụ. Tác vụ đặt tổng về 0, rồi lần lượt đọc đoạn điểm thứ 1, 2, …, $k$ (đoạn mới đè đoạn cũ) cùng khối tương ứng, cộng “điểm nguồn chia bậc” vào tổng của đích.
  3. Hết hàng, tác vụ tự tính “$\beta$ nhân tổng cộng $c$” và gửi đúng một cặp cho mỗi trang.
  4. Reduce chỉ ghép các cặp thành véc-tơ mới.
- *Vì sao giải được:* bộ nhớ vẫn là $16n/k$ như cách $k^2$ khối. Mỗi trang chỉ đi qua mạng một cặp, nên $H=12n$, giảm 5 lần so với cận $6\cdot10^{10}$ khi $k=5$.
- *Khác $k^2$ khối:* chỉ có $k$ tác vụ. Phép hoàn tất chuyển từ Reduce sang Map. Không cần Combine và không cần cặp khởi tạo.
- *Chỗ không kể lại được:*
  - Mạch 4 (s04-07) dặn “$\phi$ chỉ ở Reduce, Combine áp $\phi$ thì sai”. Vậy vì sao ở đây Map được áp $\beta z+c$? Tôi phải tự suy từ dòng “hết hàng: $z_i=(M_0r)_i$” ở s05-09, và các trang không nối hai chỗ với nhau. **Không rút ra được trọn vẹn (lec03-s05-07, s05-09).**
  - Vì sao gom theo **hàng** mà không theo **cột**. **Không rút ra được từ trang chiếu (lec03-s05-06).**
  - “Ít song song hơn” tốn bao nhiêu thời gian. Không có con số nào cho một tỷ trang. **Không rút ra được từ trang chiếu (lec03-s05-10).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| $z_a=\sum_b M_{ab}r_b$ (s05-01) | Tổng của nhóm trang đích $a$ bằng phần đóng góp của từng nhóm nguồn $b$ cộng lại. Mỗi phần đóng góp là khối $M_{ab}$ nhân với điểm của nhóm nguồn đó. Hình minh họa: A $=1/8$ (từ M11) $+1/4$ (từ M12). | Phần lớn được. Tuy vậy, $z_a$ và $r_b$ là *đoạn véc-tơ* chưa được nói ra ($r_b$ chỉ xuất hiện ở s05-02). $M_{ab}$ được định nghĩa là “cạnh”, nhưng công thức lại dùng nó như ma trận có giá trị $1/d_j$. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (s05-05) | (1) đoạn điểm $8n/k$ cộng đoạn tổng $8n/k$; (2) bộ đệm. | $B_{\text{buf}}$ là đệm gì, vì sao bằng $10^8$, vì sao mạch 4 (s04-09) không có mà s05-10 lại cộng vào MapReduce: **không rút ra được từ trang chiếu (lec03-s05-05)**. |
| $S_{\text{blocks}}=8R+4m$ (s05-05) | $R$ là số bản ghi, mỗi bản ghi tốn 8 byte, mỗi cạnh 4 byte. | Vì sao 8 byte (mã nguồn + bậc) trong khi $S_{\text{adj}}=4(n+m)$ chỉ tính 4 byte mỗi bản ghi: **không rút ra được từ trang chiếu (lec03-s05-05)**. Con số $R=7$ của ví dụ cũng phải tự đếm trên s05-03. |
| $I=S_{\text{blocks}}+8kn$ (s05-05) | Đọc mọi khối, cộng thêm việc mỗi đoạn điểm bị đọc $k$ lần ($k\cdot8n$). | Được, nhờ dòng “Trực quan” ở s05-05. |
| $H=12q$, $q\le\min(kn,n+m)$ (s05-05, s05-10) | Mỗi cặp 12 byte. Một trang nhận nhiều nhất một cặp từ mỗi khối trong hàng của nó ($k$ cặp), và không quá số cạnh cộng cặp khởi tạo. | Được, nhờ s05-04 (“8 cặp $=k\cdot n$ … ít nhất $n$”). |
| Bất biến hàng khối (s05-09) | Sau khi đọc $b$ đoạn đầu, tổng của mỗi đích đã chứa đúng phần điểm từ các nguồn trong $b$ đoạn đó. Đọc thêm một khối thì thêm đúng phần của đoạn mới. | Được. Bước khởi tạo ($b=0$, tổng bằng 0) không ghi rõ. |
| Phép toán $n+n+m+n=3n+m$ (s05-09) | Lần lượt: dòng 1 (tổng nút cụt), dòng 4 (đặt 0), dòng 7 (mỗi cạnh), dòng 8 (hoàn tất). | Tự đọc được. Nhưng mạch 3 báo $4n+m$ cho cùng phép tính, nên tôi không biết vì sao ở đây ít hơn $n$. **Không rút ra được từ trang chiếu (lec03-s05-09).** |

**Tóm lại:** kể lại được ý đồ và cách hai thuật toán chạy, nhờ cùng một ví dụ bốn trang và các con số khớp với mạch 3 và 4 ($7/20$, $13/60$). Các chỗ hụt cần sửa trước: $B_{\text{buf}}$ và $8R$ (s05-05); $\delta$ khi nút cụt vắng khỏi các khối (s05-02); vì sao hoàn tất được đưa vào Map (s05-07); vì sao chọn hàng chứ không chọn cột (s05-06); cái giá “ít song song” (s05-10).

---

## Kiểm trình tự trình bày (NT-DSFA-14)

**Cách đọc vai trò của mạch.** Bài toán 2 (s01-11) yêu cầu mỗi tác vụ giữ không quá $B_{\max}<16n$. Thuật toán mạch 4 vi phạm điều kiện này (s04-10). Như vậy mạch 5 là hai vòng **cải tiến** của mạch 4, và nên bắt đầu lại từ ý tưởng. Mạch 5 đã bắt đầu từ ý tưởng, đúng tinh thần. Tuy vậy, hàng khối là thuật toán duy nhất thỏa mọi giả thiết của bài toán 2, và Tổng kết (s06-00, s06-03) chốt “tính một tỷ trang bằng hàng khối”. Vì thế tôi đề nghị coi **$k^2$ khối là bước trung gian, chạy vòng rút gọn**, còn **hàng khối là thuật toán chốt, chạy đủ vòng ở các bước mới**.

| Bước | $k^2$ khối | Hàng khối | Nhận xét |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | — | — | Đúng quy tắc: không nêu lại ứng dụng. s05-00 nối với s04-10 nhưng không nhắc rằng ràng buộc $B_{\max}$ nằm ở bài toán s01-11. |
| Tính chất bài toán | — | — | Thiếu một tính chất ngắn và có ích: **$H\ge12n$** (mỗi trang ít nhất một cặp). Có nó thì thấy ngay hàng khối đạt cận dưới. |
| Ý tưởng | s05-01 | s05-06 | Tốt. s05-06 thiếu đối chứng “vì sao không theo cột”. |
| Mã giả, hàm con có tên | s05-02 | s05-07 | **Lệch:** (1) không có hàm con lập khối (LẬP-KHỐI), dù đây là bước bắt buộc; (2) s05-07 viết thân Map liền một khối, không đặt tên kiểu MAP-HÀNG-KHỐI, khác với s05-02 có MAP-KHỐI; Reduce ở dòng 9 cũng không có tên; (3) s05-07 thiếu **Đầu ra**; (4) cả hai trang gọi TỔNG-NÚT-CỤT(L, r) mà tham số hình thức lại là “khối”. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03 (lập khối), s05-04 (chạy) | s05-08 | **Lệch:** s05-03 là ví dụ *lập dữ liệu* chen giữa mã giả và trang chạy tay thật (s05-04). Với một cải tiến rút gọn, hai trang ví dụ là thừa. Hình ở s05-08 chỉ cho thấy trạng thái cuối; nếu các [Hình] không tách lượt thì trạng thái sau $r_1$ không hiện riêng. |
| Cài đặt (lưu ý) | không có | **không có** | **Lệch** với thuật toán chốt. Các điểm mới chỉ có ở cách chia khối: nút cụt không có bản ghi, lưu khối theo hàng, chỉ số trong đoạn, cân tải, ghi $r$ thành $k$ đoạn. Hiện các điểm này hoặc vắng, hoặc chỉ nằm trong gợi ý bài tập (s05-11). |
| Đánh giá: bất biến và cách giữ | s05-05 (một dòng) | s05-09 | Với rút gọn thì đủ. Ở hàng khối, bất biến chưa tách thành ba bước khởi tạo, duy trì, kết thúc như s02-08 và s04-08 đã làm. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s05-05 có $B$, $I$, $H$ nhưng không có số phép toán | s05-09 | **Lệch:** hàng khối không có tốt nhất, xấu nhất cho thời gian Map: cân bằng thì $m/k$ cạnh mỗi tác vụ, lệch hẳn thì $m$. Cận $12n\le H\le12kn$ của $k^2$ khối chỉ hiện ở s05-10, không có ở s05-05. Số $3n+m$ lệch cách đếm $4n+m$ của mạch 3. |
| Cải tiến từ ý tưởng | s05-06 | — | Đúng. |
| So sánh | s05-10 | | Tốt, nhưng bảng dày và hiện một lần. |
| Bài tập cuối mạch | s05-11 | | Có, nhưng chỉ luyện *lập khối*. Mục tiêu “Tính bộ nhớ, byte một vòng khi chia khối” (s01-03) và chính hàng khối không được luyện ở cuối mạch; Bài tập 03.12(b) của mục 5 lại nằm ở s06-04. |
| Số liệu, hình hiện dần | | | s05-01, s05-05, s05-06, s05-09 và s05-10 không có lượt bấm. Hai bảng dày ở s05-05 và s05-10 hiện cùng lúc. |

---

## Vấn đề theo trang và đề xuất

### lec03-s05-00
- Nên thêm một câu hỏi dẫn: “Mỗi tác vụ chỉ giữ được $1/k$ véc-tơ điểm **và** $1/k$ mảng tổng. Chia thế nào, và trả giá ở đâu: byte đọc $I$, byte qua mạng $H$, hay độ song song?” Câu này cho sinh viên ba thước đo để theo dõi suốt mạch.

### lec03-s05-01
- **Định nghĩa lẫn hai nghĩa.** $M_{ab}$ được định nghĩa là “cạnh”, rồi lại được nhân với $r_b$. Đề xuất viết: “$M_{ab}$: phần của $M_0$ ở các hàng $V_a$, các cột $V_b$; ta lưu nó bằng các cạnh từ $V_b$ tới $V_a$. $r_b$, $z_a$: các đoạn của $r$ và của mảng tổng.”
- **Nhãn đặt trong ô dễ đọc nhầm.** Các nhãn “M₁₁: 2”, “M₂₁: 3” nằm ngay trong ô của ma trận (ô (A,A), ô (C,B)). Sinh viên dễ tưởng đó là giá trị của ô. Nên đưa nhãn số cạnh ra ngoài lưới, đặt ở góc của từng khối, ví dụ “M₁₁ · 2 cạnh”, và để các ô trống ở trạng thái trống.
- **Thêm phép đếm byte vào hình** để “bộ nhớ chia $k$” thành con số nhìn thấy được: dải dọc giữ 2 điểm và 4 tổng, tức 6 số; khối M₂₁ giữ 2 điểm và 2 tổng, tức 4 số, đúng bằng $16n/k=32$ byte. Bên dưới đặt hai thanh ngang cùng thang: “$16n$ = 64 byte (MapReduce)” và “$16n/k$ = 32 byte (một khối)”.
- **Hiện dần:** (1) lưới và ma trận; (2) dải dọc kèm “6 số”; (3) khối M₂₁ kèm “4 số”; (4) phép cộng $1/8+1/4$ của hàng A.

### lec03-s05-02
- Ghi chú vì sao cần $L$: “nút cụt không có bản ghi trong khối nào, nên $\delta$ đọc từ các bản ghi bậc 0 của $L$”. Hoặc đổi đầu vào thành “danh sách nút cụt”.
- Thêm hàm con **LẬP-KHỐI(L, $V_1..V_k$)**, chạy một lần trước mọi vòng: “mỗi bản ghi $(j,d_j,\text{đích})$ của $L$ tách thành $k$ bản ghi theo đoạn của đích, giữ nguyên $d_j$”. Dòng “bậc toàn đồ thị” chính là ý nghĩa của câu hỏi ở s05-03, nên đặt nó ngay trong mã giả.
- Thêm chú thích cho dòng 1 của MAP-KHỐI: “mỗi trang đúng một cặp $(i,0)$; mỗi hàng $a$ có đúng một khối chéo”.

### lec03-s05-03 và lec03-s05-04: gộp thành một trang chạy tay
- Hai trang này dùng chung một lưới 2×2. s05-03 cho thấy *bản ghi*, s05-04 cho thấy *cặp phát ra*, nhưng các thẻ ở s05-04 chỉ ghi chữ cái (“A +”, “B”), không ghi giá trị. Ký hiệu “+” và viền đứt của thẻ D cũng không có chú giải trên trang.
- **Hình đề xuất cho trang gộp** “Ví dụ: một vòng theo $k^2$ khối trên bốn trang”, với $r=u$, $\beta=4/5$, $c=1/20$:
  - Trái: lưới 2×2, mỗi khối là một hộp ghi các bản ghi, ví dụ M₁₁: (A, [?], [B]) và (B, 2, [A]).
  - Giữa: cạnh mỗi khối là các thẻ đã gộp, **có ghi giá trị**: M₁₁ → “A: 0+1/8”, “B: 0+1/12”; M₂₂ → “C: 0+1/8”, “D: 0” (viền đứt). Chú giải: “0+ : đã gộp cặp khởi tạo”, “viền đứt: chỉ có cặp khởi tạo”.
  - Phải: bốn hộp Reduce, A “1/8+1/4 = 3/8 → 7/20”, B, C, D “1/12+1/8 = 5/24 → 13/60”.
  - **Lượt bấm:** (1) câu hỏi, ô bậc của A trong M₁₁ hiện “?”; (2) lời giải “3: bậc toàn đồ thị; ghi 1 thì A gửi B 1/4 thay vì 1/12”; (3)–(6) lần lượt từng khối sáng lên và phát thẻ; (7) mũi tên tới Reduce cùng phép hoàn tất; (8) “8 cặp $=kn$, nhiều nhất; ít nhất $n$”.
- Bỏ bảng chữ “Gửi sau Combine” vì giá trị đã nằm trên thẻ. Gộp hai trang được **một trang trống** để dùng ở dưới.
- Nếu giữ nguyên hai trang: ở s05-03, ô “3” của M₁₁ không được hiện trước lượt 5, nếu không thì hình lộ đáp án.

### lec03-s05-05
- Đổi tiêu đề thành “Tính đúng và chi phí: một vòng theo khối”, vì phần lớn trang là chi phí.
- Giải nghĩa ngay trên trang: “$B_{\text{buf}}$: đệm đọc khối và đệm Combine, giả sử $10^8$”; “8 byte mỗi bản ghi = mã nguồn 4 + bậc 4. Bản ghi khối không còn xếp một bản ghi mỗi nguồn theo thứ tự, nên phải ghi mã nguồn”. Ví dụ bốn trang: $R=2+2+2+1=7$.
- Ở hàng “chọn $k$” cho bốn trang, ghi “$k=2$ (chọn để minh họa; công thức cho phép $k=1$)”. Hiện tại sinh viên thế số vào công thức sẽ ra $k=1$.
- Thêm cận cho $H$: tốt nhất $12n$ (mọi cạnh nằm trong khối chéo), xấu nhất $12kn$. Có thể thêm số phép toán.
- Cho bảng hiện dần theo hàng: chọn $k$ → $S$ → $I$ → $H$.

### lec03-s05-06
- **Thêm ô thứ ba: “cột khối?”**, mờ, có dấu sai. Tác vụ giữ cố định $r_b$ nhưng phải cộng tổng cho mọi đích, tức lại cần $8n$ byte. Nếu muốn tránh thì phải gửi tổng dở dang sau mỗi khối, và $H$ quay về như $k^2$ khối. Đối chứng này trả lời câu “vì sao theo hàng”.
- Thêm một lưới 2×2 nhỏ, tô hàng 1 (M₁₁, M₁₂) thành một hộp “tác vụ hàng 1”, để nối với lưới đã quen ở s05-01 và s05-03.

### lec03-s05-07
- Thêm **Đầu ra**: $n$ cặp $(i,F(r)_i)$. Tách thân Map thành **MAP-HÀNG-KHỐI**($a$, $M_{a1..ak}$, $r_1..r_k$) và đặt tên cho Reduce (ví dụ GHÉP-VÉC-TƠ).
- Thêm một dòng nối với mạch 4: “Ở s04-07, Combine áp $\phi$ thì sai vì tổng còn dở. Ở đây $z_i$ đã đủ cả $k$ khối của hàng, nên áp $\beta z_i+c$ đúng một lần.”

### lec03-s05-08
- Hình hộp bộ nhớ hiện dần thành hai trạng thái. (1) Sau $r_1$: ô r ghi “$r_1$ = (1/4, 1/4) của A, B”, ô z ghi “1/8, 1/12”, kèm nhãn “B→A: 1/8; A→B: 1/12”. (2) Sau $r_2$: $r_2$ đè $r_1$, z thành “3/8, 5/24”, kèm nhãn “C→A: 1/4; D→B: 1/8”. Nếu bốn [Hình] đã tách lượt thì chỉ cần thêm nhãn cạnh.
- Câu “hàng khối nặng nhất 4 cạnh, khối nặng nhất 3” nên nói rõ nghĩa: “tác vụ chậm nhất xử lý 4 cạnh, thay vì 3”.

### lec03-s05-09
- Đổi bất biến thành bảng ba bước như s02-08 và s04-08: khởi tạo ($b=0$, tổng bằng 0), duy trì (đọc $M_{ab}$ thì cộng mỗi cạnh từ $V_b$ đúng một lần), kết thúc ($b=k$ thì $z_i=(M_0r)_i$, nên áp $\phi$ được).
- Thêm tốt nhất, xấu nhất cho thời gian Map: $m/k$ cạnh mỗi tác vụ khi cân bằng, $m$ khi mọi cạnh đổ vào một đoạn. Với một tỷ trang, $k=5$: cỡ $2\cdot10^9$ cạnh mỗi tác vụ.
- Giải thích vì sao $3n+m$ khác $4n+m$ của mạch 3, hoặc đếm thống nhất.

### Trang mới (dùng trang được giải phóng khi gộp s05-03 với s05-04): “Cài đặt: chia khối”
Bảng hai cột *Điểm | Lưu ý, kèm số liệu ví dụ*:
1. **Bậc toàn đồ thị trong mọi bản ghi khối.** Lấy từ câu hỏi ở s05-03: nếu ghi 1, A gửi B $1/4$ thay vì $1/12$.
2. **Nút cụt không có bản ghi khối.** $\delta$ lấy từ danh sách bậc 0. Với C cụt, thiếu danh sách này thì $c=1/20$ thay vì $1/10$, khớp con số đã gặp ở s04-07.
3. **Lưu khối theo hàng.** $M_{a1},\dots,M_{ak}$ nằm liền nhau, tác vụ đọc tuần tự; $r$ lưu thành $k$ tệp đoạn.
4. **Chỉ số trong đoạn.** Mảng tổng có $n/k$ ô, đánh chỉ số $i$ trừ vị trí đầu đoạn.
5. **Cân tải.** Chia đoạn theo số *cạnh vào* thay vì số trang thì thời gian đều hơn, nhưng đoạn nào nhiều trang sẽ làm $B_{\text{task}}$ không còn đều.

### lec03-s05-10
- Cho bảng hiện dần theo hàng, hoặc theo cột từ trái sang phải.
- Hàng “một tỷ trang” đang trộn hai đại lượng: cột MapReduce nói về bộ nhớ, hai cột còn lại nói về $H$. Nên tách thành hai hàng: “vừa $B_{\max}$?” (không / có / có) và “$H$”.
- Hình thanh: hiện không thấy trục. Cần ghi rõ “thang log” và các vạch $10^{10}$, $10^{11}$. Nhãn gạch chéo “không vừa bộ nhớ” phải chú thích là do $B_{\text{task}}$, không phải do $H$.
- Thêm một hàng “việc của tác vụ nặng nhất, cân bằng, một tỷ trang”: $k^2$ khối khoảng $m/k^2=4\cdot10^8$ cạnh, hàng khối khoảng $m/k=2\cdot10^9$ cạnh. Có hàng này thì “ít song song hơn” mới có số.
- Thêm “$12n$ là cận dưới của $H$”.

### lec03-s05-11
- Mở rộng Bài tập 03.3 thêm câu (b): “Chạy tác vụ hàng 1 với $r=u$, $\beta=4/5$. $\delta$ lấy từ đâu?” Đáp án $F_{\mathrm A}=\tfrac45\cdot\tfrac18+\tfrac1{10}=\tfrac15$ và $F_{\mathrm B}=\tfrac45\cdot\tfrac5{24}+\tfrac1{10}=\tfrac4{15}$ khớp đúng s03-06. Sinh viên tự kiểm được, và luyện luôn điểm về nút cụt.
- Ghi chú ngoài phạm vi chấm: Bài tập 03.12(b), luyện $I$ và $H$ theo $k$, thuộc mục 5 nhưng đang đặt ở s06-04. Có thể cân nhắc chuyển về cuối mạch 5.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, mạch 1–6 có 12 + 13 + 14 + 12 + 12 + 8 = 71 trang; mạch 7 là bài tập trên lớp. Đề xuất **giữ nguyên 12 trang** cho mạch 5:

| Thứ tự mới | Nội dung | Nguồn |
|---|---|---|
| 1 | Tiêu đề, câu hỏi dẫn | s05-00 |
| 2 | Ý tưởng $k^2$ khối, ma trận kèm phép đếm byte | s05-01 |
| 3 | Mã giả $k^2$ khối (thêm LẬP-KHỐI) | s05-02 |
| 4 | Chạy tay $k^2$ khối | **gộp s05-03 với s05-04** (−1 trang) |
| 5 | Tính đúng và chi phí $k^2$ khối | s05-05 |
| 6 | Ý tưởng hàng khối, thêm ô “cột khối?” | s05-06 |
| 7 | Mã giả hàng khối | s05-07 |
| 8 | Chạy tay hàng khối | s05-08 |
| 9 | Tính đúng và chi phí hàng khối (tốt nhất, xấu nhất) | s05-09 |
| 10 | **Cài đặt: chia khối** | **trang mới** (+1 trang) |
| 11 | So sánh ba cách | s05-10 |
| 12 | Bài tập 03.3 (a), (b) | s05-11 |

Tổng số trang không đổi, nên trần 72 trang vẫn được giữ.

---

## Chấm điểm

Ý đồ của mạch kể lại được, nhưng còn các chỗ hụt ở s05-02, s05-05 và s05-07. Ý 3 (công thức) chưa làm được đầy đủ do $B_{\text{buf}}$ và $8R$. Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

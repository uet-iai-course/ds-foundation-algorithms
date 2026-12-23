# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chia khối và gộp theo hàng khối", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chia khối và gộp theo hàng khối", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Đã đọc xong storyboard mạch 5, phần chung và §4–§5 của ghi chú, và đã kiểm lại mọi số liệu. Báo cáo đầy đủ ở dưới.

# Rà soát storyboard mạch 5 — Chia khối và gộp theo hàng khối (Bài 03)

Trong báo cáo, mã `s05-xx` là viết tắt của `lec03-s05-xx`.

---

## A. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-11`.)*

### 1. Ý đồ của phần này

Phần này giải tiếp bài toán tính một vòng PageRank trên đồ thị rất lớn. Mình hiểu là một tác vụ Map không giữ nổi cả véc-tơ điểm. Vì vậy các trang được chia thành $k$ đoạn, ma trận được cắt thành $k\times k$ khối, mỗi tác vụ chỉ giữ một phần véc-tơ. Sau đó các khối cùng hàng được gộp vào một tác vụ để bớt byte gửi tới Reduce. Phần này đi từ một vòng MapReduce của mạch trước, qua cách chia $k^2$ khối, tới cách một tác vụ cho mỗi hàng khối. Cuối cùng ba cách được so sánh và cách hàng khối với $k=5$ được chọn cho một tỷ trang.

Chỗ không kể lại được:

- **Vì sao một tác vụ không giữ nổi $r$: không rút ra được từ trang chiếu (`s05-00`, `s05-01`).** Mạch 5 không có trang nào nói tác vụ của mạch 4 cần $1{,}6\cdot10^{10}$ byte. $B_{\max}=4\cdot10^9$ xuất hiện lần đầu ở `s05-05` dưới dạng "Giả sử", sau hai thuật toán đã chạy xong. Số $1{,}6\cdot10^{10}$ chỉ nằm ẩn trong một phép chia.
- **Vì sao phải chia cả phía đích, tức các tổng, chứ không chỉ chia phía nguồn: không rút ra được từ trang chiếu (`s05-01`).** Câu "chỉ giữ $r_b$ và các tổng trên $V_a$" nêu kết quả mà không nêu lý do. Hiện tượng dải dọc gây đọc ghi lặp không được nhắc lại.
- **Câu hỏi của mạch** ("chia việc thế nào để mỗi tác vụ chỉ giữ một phần véc-tơ?") không xuất hiện thành câu hỏi trên mặt trang nào. `s05-00` chỉ có một câu khẳng định. Vì vậy ở `s05-10` mình không nhận ra đó là trang trả lời.

### 2. Các thuật toán

**(a) Một vòng theo khối, chia $k^2$ khối (`s05-01` … `s05-05`)**

- **Ý tưởng trong một câu:** cắt ma trận theo cả hàng (đích) lẫn cột (nguồn) thành $k^2$ khối, mỗi khối là một tác vụ, nên tác vụ chỉ cần đoạn điểm của nguồn và các tổng của đích.
- **Các bước, kể bằng lời:**
  1. Chia trang thành các đoạn. Ví dụ: đoạn 1 gồm A, B; đoạn 2 gồm C, D.
  2. Mỗi tác vụ nhận một khối và đoạn điểm của cột khối đó.
  3. Nếu khối nằm trên đường chéo, tác vụ phát một cặp "0" cho mỗi trang của đoạn.
  4. Với mỗi trang nguồn trong khối, tác vụ chia điểm của nó cho bậc rồi gửi phần đó tới từng đích trong khối.
  5. Combine cộng các phần cùng đích trong một tác vụ.
  6. Reduce cộng các phần từ mọi khối rồi tính $\beta z+c$.
- **Chỗ không kể lại được:** bước 1 của listing chỉ ghi "như MỘT-VÒNG-MAPREDUCE". Thứ tự tính $\delta$, tính $c$, rồi Combine và Reduce **không rút ra được từ trang chiếu (`s05-02`)** nếu mình không lật lại `s04-04`.
  - Bản ghi của một khối gồm những gì: **không rút ra được từ `s05-01`**. Định nghĩa không nói về biểu diễn khối. Mình chỉ đoán ra từ listing và bảng ở `s05-03`.
  - Vì sao cặp "0" là cần thiết: **không rút ra được** (`s05-02`, `s05-03`). Trong bảng, cột "Gửi sau Combine" đã nuốt mất số 0, chỉ còn $(\mathrm D,0)$ ở $M_{22}$ mà không có lời giải thích.
- **Vì sao giải được vấn đề:** tác vụ của khối $(a,b)$ chỉ giữ $r_b$ và tổng trên $V_a$, nên bộ nhớ chia $k$ (`s05-01`, `s05-04`).
- **Khác cách trước ở đâu:**
  - có $k^2$ tác vụ;
  - bản ghi chỉ chứa các đích trong đoạn hàng;
  - bậc ghi trong bản ghi là bậc toàn cục (mình học được nhờ câu hỏi ở `s05-03`);
  - cặp khởi tạo chỉ phát ở khối chéo;
  - mỗi đoạn $r_b$ bị đọc $k$ lần.

  Nhưng mình không biết đọc $k$ lần thì đắt hơn mạch 4 bao nhiêu. Trên bốn trang, $I$ tăng từ 112 lên 152, nhưng không trang nào đặt hai số này cạnh nhau (`s05-04`).

**(b) Một vòng theo hàng khối (`s05-06` … `s05-09`)**

- **Ý tưởng trong một câu:** một tác vụ nhận cả hàng khối $a$, giữ các tổng $z_a$ suốt tác vụ, lần lượt đọc từng đoạn $r_b$ cùng khối $M_{ab}$ và cộng dồn, rồi tự tính điểm cuối.
- **Các bước, kể bằng lời:**
  1. Tính tổng nút cụt và phần chung $c$.
  2. Mỗi hàng khối có một tác vụ, bắt đầu với các tổng bằng 0.
  3. Tác vụ đọc đoạn $r_1$ cùng khối $M_{a1}$ và cộng phần điểm vào tổng, rồi làm như vậy với $r_2$, $M_{a2}$, và cứ thế tới hết hàng.
  4. Tác vụ phát $\beta z_i+c$ cho mỗi trang của đoạn.
  5. Reduce chỉ ghép các cặp thành véc-tơ mới.
- **Vì sao giải được:** mỗi trang chỉ gửi một cặp tới Reduce, nên $H=12n$. Bộ nhớ vẫn là một đoạn $r_b$ cộng $z_a$ (rút ra từ dòng "Giả thiết" ở `s05-07`).
  - Lý do sâu hơn, rằng các khối cùng hàng có chung tập đích $V_a$ nên cộng dồn được ngay trong tác vụ, chỉ có trong hình. Câu chữ ở `s05-06` không nói ra. Phần này rút ra được một phần.
  - "Tổng bộ phận" (`s05-05`, `s05-06`) là gì: mình phải tự đoán đó là các giá trị trong cột "Gửi sau Combine" của `s05-03`.
- **Khác cách trước ở đâu:**
  - $k$ tác vụ thay cho $k^2$;
  - Combine thừa;
  - bước hoàn tất chuyển từ Reduce vào Map;
  - mỗi tác vụ nặng hơn: $4c_e$ so với $3c_e$, ở `s05-08`.
- **Chỗ không kể lại được:** `s05-08` chỉ chạy tác vụ hàng khối 1, nhưng $H=4\cdot12$ đếm cả cặp của tác vụ 2. Mình không thấy tác vụ 2 phát gì (`s05-08`).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $z_a=\sum_b M_{ab}r_b$ (`s05-01`) | Phần tổng của đoạn đích $a$ bằng tổng đóng góp của mọi khối trong hàng $a$, mỗi khối nhân với đoạn điểm của cột nó. | $z$ không được nhắc lại là "tổng chưa hoàn tất". Không có dòng thay số, chẳng hạn $z_1$: A nhận $\tfrac18$ từ $M_{11}$ và $\tfrac14$ từ $M_{12}$. Cách đọc "hàng = đích, cột = nguồn" **không rút ra được từ trang chiếu (`s05-01`)**. Bảng ở `s05-08` thực chất là dòng thay số của công thức này, nhưng không trang nào nối hai chỗ. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (`s05-04`) | (1) đoạn $r_b$ và các tổng, mỗi thứ $n/k$ số thực; (2) bộ đệm đọc khối. | Mình hiểu 16 là 8 + 8 byte nhờ mạch 4, còn mạch 5 không nói. Rút ra được một phần. |
| $S_{\text{blocks}}=8R+4m$ (`s05-04`) | — | $R$ là gì, vì sao 8 và 4: **không rút ra được từ trang chiếu (`s05-04`)**. Con số $R=7$ không xuất hiện ở đâu cả. |
| $I=S_{\text{blocks}}+8kn$ (`s05-04`) | Đọc mọi khối một lần, cộng mỗi đoạn $r_b$ bị $k$ tác vụ đọc (dòng "Trực quan"). | Thừa số $8kn$ lấy từ $k^2\cdot 8n/k$ thì phải tự suy ra. Rút ra được một phần. |
| $H=12q$, $q\le\min(kn,n+m)$ (`s05-04`) | Mỗi cặp 12 byte; mỗi trang nhận tối đa $k$ tổng bộ phận (`s05-05`). | $q$ là gì, vì sao còn có cận $n+m$, và vì sao $q=8$ trên bốn trang: **không rút ra được (`s05-04`)**. |
| $T_{\text{map}}\ge\max(W/P,w_{\max})$ (`s05-04`); $\max(W/P,c_e\max_a\sum_b m_{ab})$ (`s05-09`) | — | $W$, $P$, $w_{\max}$, $c_e$, $m_{ab}$ đều chưa được định nghĩa. Vì sao bốn máy cho $3c_e$: **không rút ra được (`s05-04`, `s05-09`)**. Mình chỉ đoán được nhờ con số "3" trong hình ở `s05-01`. |
| $k\ge1{,}6\cdot10^{10}/(3{,}9\cdot10^9)$ (`s05-05`) | Chọn $k$ nhỏ nhất sao cho bộ nhớ tác vụ vừa máy. | Bất đẳng thức $16n/k+B_{\text{buf}}\le B_{\max}$ chỉ nằm trong mục "Việc của sinh viên", không có trên mặt trang. Mình phải tự đoán $3{,}9\cdot10^9=B_{\max}-B_{\text{buf}}$. |
| $H=12n$ (`s05-06`, `s05-09`) | Mỗi trang một cặp 12 byte. | Kể lại được. |
| $\beta z_i+c$ (`s05-03`, `s05-07`) | Nhân tổng với $\beta$ rồi cộng phần chung; $c=\tfrac1{20}$. | Kể lại được. |

**Kết luận của phần kể lại:** kể lại được ý chính của hai thuật toán. Không kể lại được các ý sau:

- vì sao cần chia, và vì sao phải chia cả hai chiều;
- cách đọc khối: hàng là đích, cột là nguồn;
- vai trò của cặp khởi tạo;
- gần hết các ký hiệu chi phí ở `s05-04`.

---

## B. Những chỗ cần sửa trước hết

Các chỗ này rút ra từ phần A.

1. **Đặt vấn đề ngay khi vào mạch.**
   - Đổi `p.strand-lead` của `s05-00` thành một câu hỏi có số, chẳng hạn: "Một tác vụ cần $1{,}6\cdot10^{10}$ byte, máy chỉ cấp $4\cdot10^9$: chia việc thế nào?" Câu này cũng làm câu hỏi của mạch hiện lên mặt trang.
   - Sửa hình `luoi-khoi-slide.svg` của `s05-01` thành hình hai nửa, nói ở điểm 2.
2. **Hình ở `s05-01` phải cho thấy vì sao chia cả hai chiều** (hình mô tả ở mục D). Nửa trái là ma trận $4\times4$ với dải dọc của tác vụ 1 ở mạch 4: nguồn chỉ có A, B nhưng đích trải khắp bốn hàng. Nửa phải là lưới $2\times2$.
3. **Ghi "hàng = đích $a$, cột = nguồn $b$" trên hình**, và thêm một dòng thay số cho $z_a$.
4. **Định nghĩa biểu diễn khối ngay ở `s05-01`**: bản ghi $(j,d_j,\text{đích trong }V_a)$. Câu hỏi về bậc ở `s05-03` khi đó mới có chỗ bám.
5. **Bảng chạy tay ở `s05-03` phải để lộ cặp khởi tạo và phép gộp.** Viết $0+\tfrac18$, $\tfrac1{12}+\tfrac18$ như Ví dụ 03.15, thêm một hình chồng lớp cho thấy 8 cặp tới 4 khóa Reduce, mỗi khóa nhận 2 cặp. Đây cũng là chỗ lộ ra giới hạn mở cải tiến 2.
6. **Định nghĩa hoặc bỏ các ký hiệu $R$, $q$, $W$, $P$, $w_{\max}$, $c_e$, $m_{ab}$** ở `s05-04` và `s05-09`. Thay $T_{\text{map}}$ bằng một biểu đồ tải máy.

---

## C. Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 5 chỉ chứa hai **cải tiến**, nên theo quy tắc chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Storyboard làm nhiều hơn mức đó: có chạy tay và tính đúng. Như vậy là hợp lệ, vì chạy tay ngay sau mã giả là yêu cầu của bước 6. Bảng dưới so từng bước.

| Bước | Cải tiến 1 ($k^2$ khối) | Cải tiến 2 (hàng khối) | Nhận xét |
|---|---|---|---|
| Giới hạn mở cải tiến (nối từ mạch trước) | nằm ở `s04-10`, không nhắc lại | `s05-05` (câu cuối) | **Lệch nhẹ:** cải tiến 1 mở bằng định nghĩa, không có câu "vì sao" trên mặt trang. |
| Ý tưởng | `s05-01` (gộp với Đ 03.25) | `s05-06` | Ở `s05-01`, định nghĩa đứng trước còn ý tưởng chỉ là dòng cuối. Nên đảo lại: câu ý tưởng đứng trước, định nghĩa sau. |
| Mã giả đủ bước, hàm con có tên, có lời gọi | `s05-02` | `s05-07` | **Lệch:** dòng 1 của `s05-02` ghi "như MỘT-VÒNG-MAPREDUCE", không phải mã giả đủ bước. Không có lời gọi TỔNG-NÚT-CỤT, không tính $c$, không có lời gọi REDUCE-HOÀN-TẤT; nhãn *gộp*, *hoàn tất* vắng mặt, trong khi fragment ở `s05-03` lại gọi tên chúng. `s05-07` thì không có hàm con có tên: thân Map viết thẳng ở dòng 3–8. Ghi chú (TL 03.28) cũng viết như vậy, nên muốn tách hàm con thì phải sửa cả ghi chú. Cả hai listing đều có chữ ký `(các khối, r, β)` nhưng dùng $L$ (nit). |
| Chạy tay ngay sau mã giả, số và hình hiện dần | `s05-03` ▶ | `s05-08` ▶ | **Lệch:** cả hai trang ▶ chỉ hiện dần hàng bảng, không có hình chồng lớp. Mạch 2–4 đều có bộ `-run-k`, mạch 5 không có bộ nào. `s05-08` chỉ chạy một nửa ví dụ (tác vụ 1). |
| Đánh giá: tính đúng | `s05-04` (một dòng) | `s05-09` (một dòng) | Đạt. Ở `s05-09` có sẵn một bất biến tự nhiên mà chưa được dùng (mục D). |
| Đánh giá: thời gian, bộ nhớ, byte | `s05-04`, `s05-05` | `s05-09` | **Thiếu độ phức tạp tính toán**, là mục bắt buộc của vòng rút gọn: ghi chú có "$n+m$ cặp, $O(n+m)$" (TL 03.26) và "$3n+m$ phép toán" (TL 03.28), nhưng không lên trang nào. Sinh viên không biết chia khối không đổi khối lượng tính mà chỉ đổi cách phân phối. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | chỉ ẩn trong các bất đẳng thức | ẩn | **Thiếu.** Với $H$: tốt nhất $12n$, khi mỗi đích chỉ nhận cạnh từ một khối của hàng; xấu nhất $12\min(kn,n+m)$. Với $T_{\text{map}}$: tốt nhất $W/P$ khi tải chia đều, xấu nhất khi một khối gánh gần hết cạnh. |
| Cải tiến tiếp, lặp lại từ ý tưởng | `s05-05` → `s05-06` | — | Đạt. |
| So sánh, trả lời câu hỏi của mạch | `s05-10` | | Đạt về vị trí. Nội dung lệch, xem mục D. |
| Bài tập cuối mạch | `s05-11` | | Đạt. Chỉ có bài về cải tiến 1. |
| Ứng dụng | không có | | Đúng quy tắc: ứng dụng chỉ nêu ở mạch 1. |

---

## D. Góp ý theo trang

### `s05-00`
- Đổi lead thành câu hỏi của mạch, kèm số (điểm B1). Giữ dòng `strand-keys`.

### `s05-01` — Ý tưởng và định nghĩa
- **Thứ tự trên mặt trang:**
  1. Câu ý tưởng: "Tác vụ chỉ cần điểm của nguồn và tổng của đích; chia cả hai chiều thì cả hai phần cùng chia $k$."
  2. Định nghĩa đoạn, khối, hàng khối, kèm biểu diễn khối $(j,d_j,\text{đích trong }V_a)$.
  3. Công thức $z_a$, kèm dòng thay số "$z_1$: A nhận $\tfrac18$ ($M_{11}$) $+\ \tfrac14$ ($M_{12}$)".
- **Hình đề xuất, thay `luoi-khoi-slide.svg`:** hai nửa cùng một ma trận $M_0$ $4\times4$ của bốn trang. Hàng ghi "đích", cột ghi "nguồn", theo thứ tự A, B, C, D. Các ô khác 0 như sau:
  - hàng A: $\tfrac12$ (từ B), $1$ (từ C);
  - hàng B: $\tfrac13$ (từ A), $\tfrac12$ (từ D);
  - hàng C: $\tfrac13$ (từ A), $\tfrac12$ (từ D);
  - hàng D: $\tfrac13$ (từ A), $\tfrac12$ (từ B).

  *Nửa trái, nhãn "dải dọc":* hai cột A, B viền đậm, nhãn "đọc r₁"; bốn hàng đều tô nhạt, nhãn "tổng: cả 4 trang".
  *Nửa phải, nhãn "khối":* lưới $2\times2$ với các nhãn $M_{11}$ … $M_{22}$ và số cạnh 2, 2, 3, 1. Ô $M_{21}$ viền đậm, nhãn "đọc r₁, tổng C, D".

  Hình này nói đúng điều mà câu chữ hiện không nói: dải dọc chỉ chia được một phía, còn khối chia được cả hai phía. Mọi nhãn đều ≤ 5 âm tiết.
- **Số đếm:** trang đang ở 30/30. Để có chỗ cho dòng thay số, bỏ câu "Tác vụ của $M_{ab}$ chỉ giữ … bộ nhớ chia $k$", vì hình đã nói điều đó và `s05-04` nhắc lại. Rút gọn định nghĩa "hàng khối".
- Việc của sinh viên là "liệt kê cạnh của $M_{21}$". Việc này làm được khi hình có các ô số như trên; với hình hiện tại chỉ ghi số cạnh thì không.

### `s05-02` — Listing của cải tiến 1
Viết đủ bước để song song với `s05-07`, khoảng 11 dòng, vẫn dưới trần 14 dòng:
```
MỘT-VÒNG-THEO-KHỐI(L, các khối, r, β)
1  δ ← TỔNG-NÚT-CỤT(L, r)                 ▷ tổng nút cụt
2  c ← ((1 − β) + βδ)/n
3  mỗi khối (a, b), một tác vụ Map: MAP-KHỐI(a, b, M_ab, r_b)
4  Combine cộng các giá trị cùng khóa       ▷ gộp
5  mỗi khóa i: REDUCE-HOÀN-TẤT(i, L_i)    ▷ hoàn tất
MAP-KHỐI(a, b, M_ab, r_b)
1  nếu a = b: phát (i, 0), mọi i ∈ V_a      ▷ phát cặp
2  mỗi bản ghi (j, dⱼ, đích), mỗi đích i: phát (i, rⱼ/dⱼ)
```
Trên mặt trang, tô viền ba chỗ khác `s04-04`, kèm nhãn chữ: "k² tác vụ", "chỉ khối chéo", "đích trong V_a". Như vậy ý "khác cách trước ở đâu" hiện ra ngay trên listing.

### `s05-03` ▶ — Chạy tay $k^2$ khối (đề xuất tách thành hai trang)
- **Trang 1, "Ví dụ: lập bốn khối ▶":**
  - dữ kiện, câu hỏi về bậc (giữ nguyên);
  - bảng `Khối | Cạnh | Bản ghi`, mỗi fragment hiện một hàng;
  - fragment cuối là lời giải "bậc toàn đồ thị".

  Mẫu này giống cặp `s04-05`/`s04-06` của mạch 4.
- **Trang 2, "Ví dụ: phát cặp, gộp, hoàn tất ▶":** hình chồng lớp mới `khoi-bon-trang-run-0..5.svg`.
  - Lớp 0: lưới $2\times2$ như `s05-01`. Bên phải có bốn hộp Reduce "A", "B", "C", "D" để trống.
  - Lớp 1–4: mỗi lớp tô viền một khối, kèm nhãn chữ là tên khối (ví dụ "M₁₁"). Các thẻ cặp chạy sang hộp Reduce, ghi rõ phép gộp:
    - $M_{11}$ gửi "0 + 1/8" tới A và "0 + 1/12" tới B; thẻ "0" viền đứt, nhãn "khởi tạo";
    - $M_{12}$ gửi $\tfrac14$ tới A và $\tfrac18$ tới B;
    - $M_{21}$ gửi $\tfrac1{12}$ tới C và "1/12 + 1/8" tới D;
    - $M_{22}$ gửi "0 + 1/8" tới C và "0" tới D.
  - Lớp 5: mỗi hộp Reduce có đúng 2 thẻ, nhãn "8 cặp = kn". Hộp B ghi $\tfrac5{24}\to\tfrac{13}{60}$, hộp A ghi $\tfrac38\to\tfrac7{20}$.

  Bảng trên trang này còn hai cột `Khối | Gửi sau Combine` và viết đủ phép cộng như Ví dụ 03.15.
- **Lợi ích:** cặp khởi tạo hiện ra rõ, tổng bộ phận có hình hài cụ thể. Giới hạn "mỗi trang nhận $k$ tổng bộ phận" được *thấy* trên bốn trang trước khi gặp ở `s05-05` hay `s05-06`.
- **Nếu không tách trang:** trang có hình chỉ được 30 từ, mà trang hiện đã ở mức 34. Cần bỏ cột "Cạnh", vì hình đã vẽ các cạnh, và rút gọn dòng dữ kiện vì $V_1$, $V_2$ đã có trong hình.

### `s05-04` — Tính đúng và chi phí của cải tiến 1
- **Bỏ hoặc định nghĩa ký hiệu.**
  - Dòng $S_{\text{blocks}}$ ghi rõ: "$R$: số bản ghi khối, 7 ở `s05-03`; mỗi bản ghi 8 byte cho mã và bậc, 4 byte cho mỗi đích".
  - Thay hàng $T_{\text{map}}$ bằng một biểu đồ cột nhỏ "tải bốn máy": các cột 2, 2, 3, 1 cạnh, đường ngang đứt "trung bình 2" ($W/P$), cột 3 viền đậm "chậm nhất". Kết luận "$3c_e$; tăng tốc $8/3<4$".
  - Trang "Tính đúng:" giữ trần 50 kể cả khi có hình.
- **Thêm cột "Mạch 4"** (bốn trang, hai tác vụ): $B_{\text{task}}$ là $16n$ thay cho $16n/k$; $I$ là 112 thay cho 152; $H$ là 96 thay cho 96. Sinh viên thấy được cái giá "đọc $r$ $k$ lần" và thấy $H$ chưa giảm. Đó chính là lý do có cải tiến 2.
- **Thêm một hàng "Phép toán | $n+m$ cặp, như mạch 4"** để bù phần độ phức tạp còn thiếu.
- **Thêm một dòng tốt nhất/xấu nhất cho $H$:** "$12n$ khi mỗi đích nhận cạnh từ một khối; tới $12kn$ khi nhận từ đủ $k$ khối".

### `s05-05` — Một tỷ trang: chọn $k$ (đề xuất gộp vào `s05-04`)
- Đưa các số một tỷ trang thành cột thứ ba của bảng ở `s05-04`. Ô chỉ có số thì gần như không tính vào số đếm. Thêm một hàng "chọn $k$ | $16n/k+B_{\text{buf}}\le B_{\max}$ | $k=5$" và dòng "Giả sử $B_{\max}=4\cdot10^9$, $B_{\text{buf}}=10^8$ byte".
- Nhờ hàng này, bất đẳng thức đang nằm trong mục "Việc của sinh viên" được đưa lên mặt trang.
- Câu "mỗi trang nhận tới $k$ tổng bộ phận…" đã được hình ở trang 2 của `s05-03` thể hiện. Ở `s05-06` câu này chuyển thành nhãn hình (xem dưới).
- Cần đo lại `s05-04` bằng `deck_lint.py`. Nếu vượt 50, chuyển dòng "Giả sử" vào ghi chú diễn giả và dẫn tới `s04-10`, nơi $B_{\max}$ được giả sử lần đầu.

### `s05-06` — Ý tưởng cải tiến 2
- Câu lý do còn thiếu: "Các khối cùng hàng có chung đích $V_a$, nên cộng xong ngay trong tác vụ." Câu này thay cho "Đổi lại: $k$ tác vụ thay $k^2$", vì ý đó đã nằm ở `s05-08` và `s05-10`.
- Thêm vế bộ nhớ: "mỗi lúc chỉ một đoạn $r_b$: bộ nhớ vẫn $16n/k$". Nếu không có vế này, sinh viên dễ nghĩ tác vụ phải giữ cả $r$.
- **Hình `hang-khoi-slide.svg`, đề xuất:** hai nửa.
  - *Trái, nhãn "k² khối":* hộp Reduce A nhận 2 mũi tên, từ $M_{11}$ và $M_{12}$.
  - *Phải, nhãn "hàng khối":* hàng khối 1 viền đậm, nhãn "một tác vụ". Hộp bộ nhớ có hai ngăn: "z₁: giữ suốt" và "r_b: đổi lần lượt". Chỉ một mũi tên tới A.

### `s05-07` — Listing của cải tiến 2
- Tô viền, kèm nhãn chữ, các dòng khác `s05-02`:
  - dòng 3 "mỗi hàng khối";
  - dòng 7 "cộng tại chỗ";
  - dòng 8 "hoàn tất trong Map";
  - dòng 9 "Reduce chỉ ghép".
- Dòng 5 nên ghi "đọc r_b (thay r_{b−1})" để vế bộ nhớ hiện ra.
- Thêm chữ ký có $L$. Nếu muốn đúng "hàm con có tên", tách MAP-HÀNG-KHỐI ra, nhưng phải sửa cả TL 03.28 và tên hàm trong gói mã. Nếu không sửa được thì ghi rõ đây là ngoại lệ có chủ ý.

### `s05-08` ▶ — Chạy tay hàng khối
- **Hình chồng lớp mới `hang-khoi-run-0..3.svg`:** hộp "bộ nhớ tác vụ 1" có hai ngăn.
  - Lớp 1: ngăn $r$ ghi "r₁: A 1/4, B 1/4"; khối $M_{11}$ viền đậm, nhãn "M₁₁"; ngăn $z$ ghi "1/8, 1/12".
  - Lớp 2: ngăn $r$ đổi thành "r₂: C 1/4, D 1/4", nhãn "thay r₁"; khối $M_{12}$ viền đậm, nhãn "M₁₂"; ngăn $z$ ghi "3/8, 5/24".
  - Lớp 3: hai thẻ phát ra, $(\mathrm A,\tfrac7{20})$ và $(\mathrm B,\tfrac{13}{60})$. Thêm tác vụ 2 vẽ mờ, phát $(\mathrm C,\tfrac{13}{60})$ và $(\mathrm D,\tfrac{13}{60})$, nhãn "4 cặp" (so với "8 cặp" ở `s05-03`).
- Bảng hiện có chính là dòng thay số của $z_a=\sum_bM_{ab}r_b$. Ghi điều đó ra bằng nhãn cột "$z_1$ sau $M_{11}$", "$z_1$ sau $M_{11}+M_{12}$".
- Trang thành trang có hình nên trần là 30; trang đang ở 28, sát trần.

### `s05-09` — Tính đúng của cải tiến 2
- Thêm "**Bất biến:** sau khi đọc $r_1,\ldots,r_b$, $z_i$ bằng tổng phần điểm từ các nguồn trong $V_1\cup\dots\cup V_b$." Khi $b=k$ thì $z_i=(M_0r)_i$. Bảng ở `s05-08` chính là bất biến này chạy trên số liệu cụ thể. Dòng này nối trực giác với chứng minh gọn hơn câu hiện có.
- Bỏ dòng "Một tỷ trang, $k=5$…", vì `s05-10` lặp lại nguyên văn. Thay bằng "Phép toán: $3n+m$, như cách trước".
- Hàng $T_{\text{map}}$ dẫn lại biểu đồ tải: "hai máy, mỗi máy 4 cạnh: $4c_e$".

### `s05-10` — So sánh ba cách
- **Mâu thuẫn trong hình `h-ba-cach-slide.svg`:** nửa trên ghi "MapReduce 96", tức có Combine, còn nửa dưới ghi "không Combine $1{,}32\cdot10^{11}$". Bảng thì ghi $12q\le12(n+m)$, tức có Combine. Cần thống nhất một trong hai. Đề xuất dùng nhãn "MapReduce (có Combine)" và cận $1{,}32\cdot10^{11}$ cho cả bảng lẫn hình.
- **Thêm cột "một tỷ trang"** với ô MapReduce ghi "$1{,}6\cdot10^{10}$ > $B_{\max}$: không vừa", viền đậm. Hiện sinh viên phải tự tính mới biết vì sao cách 1 bị loại.
- **Thêm cột $I$.** Mục đích của trang ghi "bốn đại lượng" nhưng bảng chỉ có ba. Thiếu $I$ thì cách hàng khối trông như hơn hẳn trên mọi mặt, trừ độ song song.
- Đặt câu hỏi của mạch lên đầu trang ("Câu hỏi của mạch: …") để trang này hiện rõ là trang trả lời.

### `s05-11` — Bài tập
- Gợi ý hiện đang lộ một nửa lời giải. Có thể đổi thành câu hỏi gợi mở: "C vẫn cần cho bước nào?"
- Mạch không có bài nào cho cải tiến 2. Không cần thêm trang: đặt "Việc của sinh viên" ở `s05-08` là "lập bảng tác vụ hàng khối 2", lấy từ câu hỏi sau Ví dụ 03.16, và cho lời giải hiện ở fragment cuối.

---

## E. Ngân sách trang (trần 72, NT-DSFA-16)

| Thay đổi | Số trang |
|---|---|
| Tách `s05-03` thành "lập bốn khối" và "phát cặp, gộp, hoàn tất" | +1 |
| Gộp `s05-05` vào `s05-04` (cột "một tỷ trang"); câu giới hạn chuyển vào hình `s05-03`(2) và `s05-06` | −1 |
| Các hình chồng lớp mới, các cột và hàng thêm vào bảng, các dòng bất biến và độ phức tạp | 0 (trong trang cũ) |

Mạch 5 giữ nguyên 12 trang, phần giảng giữ 70/72. Hai hình mới là `khoi-bon-trang-run-*` và `hang-khoi-run-*`. Danh sách hình ở mục 5 của phần chung tăng từ 22 lên 24 hình, theo cách tính mỗi bộ lớp là một hình.

---

## F. Kiểm số liệu

Mọi số đều đã được tính lại và khớp ghi chú. Danh sách:

- số cạnh mỗi khối 2, 2, 3, 1;
- các cặp gửi ở `s05-03`;
- $\tfrac{13}{60}$; $\tfrac7{20}$ khi ghi bậc 1;
- $S_{\text{blocks}}=88$, $I=152$, $H=96$, $3c_e$;
- $k\approx4{,}10\to5$; $3{,}3\cdot10^9$; $I\le1{,}2\cdot10^{11}$; $H\le6\cdot10^{10}$;
- ở `s05-08`: $\tfrac38$, $\tfrac5{24}$, $H=48$, $4c_e$;
- $H=1{,}2\cdot10^{10}$.

Chỗ lệch duy nhất là nhãn Combine trong `h-ba-cach-slide.svg` (mục D, `s05-10`).

---

## G. Chấm điểm

Lý do ngắn gọn cho từng điểm:

- **Ý đồ của mạch:** phần kể lại hỏng ở "vì sao cần chia" và "vì sao chia hai chiều".
- **Hiểu trực quan thuật toán:** kể lại được các bước, nhưng listing `s05-02` không đủ bước và không trang ▶ nào có hình.
- **Mạch dẫn dắt:** chuỗi giới hạn → cải tiến chặt, chỉ thiếu điểm vào.
- **Trực quan hóa:** chỉ có 3 hình tĩnh, không hình nào trên trang chạy tay.
- **Liên kết ví dụ–toán:** ý 3 của phần kể lại không làm đủ, do thiếu ký hiệu ở `s05-04` và thiếu dòng thay số cho $z_a$.
- **Cân bằng trực giác–chứng minh:** các lý lẽ tính đúng gọn và đúng, nhưng chưa dùng bất biến, chưa có tốt nhất/xấu nhất.
- **Từ lý thuyết đến thuật toán:** công thức $z_a$ dẫn thẳng tới cả hai listing, nhưng mối nối không được nói ra.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

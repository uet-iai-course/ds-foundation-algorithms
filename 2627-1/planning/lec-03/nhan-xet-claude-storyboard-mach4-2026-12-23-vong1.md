# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Tính trên đồ thị lớn: một vòng MapReduce", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 4, Bài 03: "Tính trên đồ thị lớn: một vòng MapReduce" (`s04-00` … `s04-10`)

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `s04-00` … `s04-10` và ba hình dự kiến: `dung-luong-slide.svg`, `mapreduce-hai-tac-vu-run-0..3.svg`, `bo-nho-tac-vu-slide.svg`.)*

### 1.1 Ý đồ của phần này

Đồ thị web có một tỷ trang. Ma trận liên kết hầu như toàn ô 0, nên không lưu ở dạng đặc được. Phần này lưu đồ thị thành danh sách liên kết ra và tính một vòng PageRank bằng một công việc MapReduce, rồi đếm số byte mà vòng đó đọc và chuyển. Mạch đi từ cách lưu (`s04-01`, `s04-02`), qua thuật toán và một lần chạy tay trên bốn trang (`s04-03` … `s04-06`), đến tính đúng, chi phí và giới hạn: khi một máy không giữ nổi cả véc-tơ $r$ thì phải chia véc-tơ (`s04-10`).

- **Không rút ra được từ trang chiếu (`s04-00`, `s04-01`): vì sao phải dùng cụm máy.** Danh sách liên kết ra chỉ chiếm $4{,}4\cdot10^{10}$ byte và có thể đọc dần từ đĩa. Vì sao không chạy luôn vòng PageRank của mạch 3 trên một máy? Mạch 3 kết thúc bằng hai véc-tơ $1{,}6\cdot10^{10}$ byte, $10^{10}$ cạnh mỗi vòng và tới 118 vòng, nhưng không trang nào của mạch 4 nhắc lại điều đó.
- **Không rút ra được từ trang chiếu: câu hỏi của mạch.** Bảng mạch ghi câu hỏi "một vòng $F$ chạy bằng một công việc MapReduce thế nào?", nhưng câu này không có trên trang nào của mạch 4. `s04-00` chỉ có một câu khẳng định.

### 1.2 Từng phương pháp, thuật toán

**(a) Danh sách liên kết ra (`s04-01`, `s04-02`)**

- **Ý tưởng một câu:** mỗi trang nguồn giữ một bản ghi gồm bậc ra và các đích; giá trị của từng ô ma trận không cần lưu.
- **Làm gì:** liệt kê từng nguồn, ghi số liên kết ra, rồi ghi tên các trang nó trỏ tới. Trang không trỏ đi đâu vẫn có bản ghi, với bậc 0 và danh sách rỗng.
- **Vì sao giải được vấn đề:** chỉ lưu các ô khác 0, nên dung lượng tăng theo số cạnh chứ không theo $n^2$.
- **Không rút ra được từ `s04-01`:** vì sao chỉ cần bậc là đủ, tức mọi ô khác 0 của cột $j$ đều bằng $1/d_j$. Ý này đến muộn hai trang, ở cột "Lý do" của `s04-03`. Sinh viên được giao "dựng lại cột A của $M_0$" nhưng trên trang không có cột A, cũng không nhắc định nghĩa $M_0$.
- **Không rút ra được từ `s04-01`:** vì sao nút cụt vẫn phải giữ bản ghi. Lý do là bước tổng nút cụt cần đọc nó để tính $\delta$. Ý này không có ở trang nào trong mạch.
- **Khác cách trước ở đâu:** khác ma trận đặc của mạch 1 về số byte (`s04-02`).

**(b) MỘT-VÒNG-MAPREDUCE (`s04-03` … `s04-06`)**

- **Ý tưởng một câu:** mỗi bản ghi nguồn chia điểm của mình cho các đích thành các cặp mang khóa là trang đích; Reduce cộng các cặp cùng khóa rồi áp $\beta z+c$.
- **Làm gì, theo từng bước:**
  1. Đọc trước một lượt các trang cụt để biết phần chung $c$.
  2. Map đọc từng bản ghi. Nó phát một cặp "0" cho chính trang nguồn, và với mỗi đích phát phần điểm bằng điểm nguồn chia bậc.
  3. Trong mỗi tác vụ, Combine cộng các cặp cùng khóa.
  4. Các cặp được gom theo khóa về Reduce. Bước này chỉ thấy ở lớp 3 của hình, listing không có.
  5. Reduce cộng danh sách rồi nhân $\beta$, cộng $c$.
- **Vì sao giải được vấn đề:** mỗi tác vụ chỉ đọc một phần danh sách. Kết quả khớp $r^1$ của mạch 3 (`s04-06`). `s04-08` chứng minh điều này qua ba bước.
- **Khác Thuật toán 02.27 ở ba điểm** (`s04-03`): giá trị ô suy từ bậc; Reduce áp hàm hoàn tất; có cặp khởi tạo.
- **Không rút ra được từ trang chiếu (`s04-03`, `s04-05`, `s04-06`): vì sao cặp khởi tạo cần thiết.**
  - `s04-03` chỉ nói "trang không liên kết vào vẫn tới Reduce", không nói tới Reduce để làm gì (để nhận $c$).
  - Trong ví dụ bốn trang, trang nào cũng có liên kết vào, nên sinh viên không thấy được hậu quả khi bỏ cặp này.
  - Câu trả lời chỉ có một dòng ở cuối `s04-08`.
- **Không rút ra được từ trang chiếu (`s04-07`): vì sao $\delta$ và $c$ phải tính bằng một lượt riêng trước công việc.** Trang chỉ ghi "một lượt riêng", không nói rằng Reduce của một khóa không thấy được các nút cụt ở bản ghi khác.

**(c) Combine (`s04-03`, `s04-05`, `s04-07`)**

- **Ý tưởng:** cộng sớm trong từng tác vụ để gửi ít cặp hơn (12 cặp còn 8).
- **Vì sao được phép:** "Reduce có dạng $\phi(\bigoplus L)$". Sinh viên phải tự nhớ Mệnh đề 02.21. Phản ví dụ $\tfrac25$ thay cho $\tfrac7{20}$ ở `s04-07` giúp hiểu vì sao $\phi$ chỉ được áp ở Reduce. Đây là chỗ trực quan tốt.

**(d) Chia dải dọc và đọc ghi lặp (`s04-10`)**

- **Không rút ra được từ trang chiếu (`s04-10`).** Trang chỉ có câu "Chia dải dọc: tổng của Combine vẫn trải $n$ trang; đọc ghi lặp".
  - Sinh viên không biết dải dọc chia cái gì.
  - Không biết vì sao các tổng "trải $n$ trang".
  - Không biết đọc ghi lặp diễn ra thế nào.
  - Hình `bo-nho-tac-vu-slide.svg` chỉ có ba thanh byte, không minh họa cơ chế nào trong ba điều trên.

### 1.3 Từng công thức

- **$S_{\text{dense}}=8n^2$:** $n^2$ ô, mỗi ô là một số thực 8 byte. Kể lại được.
- **$S_{\text{adj}}=4(n+m)$:** có mâu thuẫn trên trang. Chú giải ghi "(1) mỗi bản ghi một bậc, một mã". Làm theo chú giải này thì mỗi bản ghi tốn 8 byte, tức $4(2n+m)=64$ byte cho bốn trang, không ra 48 byte như dòng thay số. Giả thiết "mã nguồn suy từ thứ tự bản ghi" (MĐ 03.19) không có trên trang. **Không rút ra được từ trang chiếu (`s04-02`).**
- **$\phi(z)=\beta z+c$, $c=((1-\beta)+\beta\delta)/n$** (`s04-03`, `s04-04`):
  - $z$ là tổng các phần điểm tới trang; $\beta$ là phần đi theo liên kết. Kể lại được.
  - **Không rút ra được trên mạch 4:** $c$ gồm phần dịch chuyển $(1-\beta)/n$ và phần bù $\beta\delta/n$. Ý này chỉ có ở `s03-07`.
- **$I=S_{\text{adj}}+8nP_{\text{Map}}$:** đọc danh sách một lần, và mỗi tác vụ đọc cả $r$. Kể lại được nhờ chú giải.
- **$H=12(n+m)$ "hay" $12q$:**
  - **Không rút ra được từ trang chiếu (`s04-09`):** vế nào ứng với trường hợp nào (không Combine hay có Combine); vì sao là $n+m$ (gồm $n$ cặp khởi tạo và $m$ cạnh); và $q$ nằm trong khoảng nào.
  - Chưa tách số 12 byte thành khóa 4 byte cộng giá trị 8 byte.
- **$B_{\text{task}}$: $8n$ khi không Combine, $16n$ khi có Combine:** **Không rút ra được từ trang chiếu (`s04-09`, `s04-10`).** Không trang nào nói Combine phải giữ một mảng tổng $n$ phần tử. Đây lại là con số mà kết luận của mạch dựa vào: "cần chia $r$ khi $16n>B_{\max}$".

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-10` … `s01-12`) | Đặt ở mạch 1 theo bố cục chung | Mạch 4 không nhắc lại đầu vào, đầu ra, giới hạn ($B_{\max}<16n$) và câu hỏi của mạch trên trang nào (`s04-00`). |
| Ứng dụng một lần ở mạch 1 | — | Không lặp ứng dụng | Dòng 4 của `s04-07` và "Kết luận: một vòng là một công việc" ở `s04-10` trùng ý nhau. Không vi phạm quy tắc, nhưng tốn chữ. Spark GraphX (Nhận xét 03.22) nên ở yên trong ghi chú diễn giả. |
| 4. Tính chất (có chứng minh) | `s04-01`, `s04-02` | Có MĐ 03.19 | Tính chất then chốt "mọi ô khác 0 của cột $j$ bằng $1/d_j$" (ghi chú §4.1) vắng ở `s04-01`, bị đẩy sang `s04-03`. Chú giải của `s04-02` sai (mục 1.3). Lý do nút cụt giữ bản ghi không có trên trang. `s04-02` lặp lại $S_{\text{dense}}=8\cdot10^{18}$ đã có ở `s01-10`. |
| 5. Ý tưởng | `s04-03` | Có, so với Thuật toán 02.27 | Không có câu ý tưởng gốc ("chia tại nguồn, cộng tại đích"), chỉ có bảng khác biệt. Ghi chú nêu ba khác biệt: giá trị từ bậc, cặp khởi tạo, $\delta$ tính trước. Storyboard thay $\delta$ bằng $\phi$, và ô Thuật toán 02.27 của hàng 3 để "—" thay vì "điền hàng vắng $z_i=0$". |
| 6. Mã giả đủ bước, hàm con có tên | `s04-04` | Có ba thủ tục, gọi lại TỔNG-NÚT-CỤT | Combine chỉ ghi "cộng cùng khóa", không thành thủ tục có tên, dù mục 0, điểm 4 của `storyboard-chung.md` liệt kê `combine_cong`. MỘT-VÒNG-MAPREDUCE không có dòng trả kết quả hay ghi $r'$. Bước gom theo khóa không có nhãn. |
| 6. Chạy tay ngay sau mã giả, hiện dần | `s04-05`, `s04-06` | Đúng vị trí, có fragment | Dòng 1–2 của listing (tổng nút cụt, $c$) không được chạy: $\delta=0$ và $c=\tfrac1{20}$ được cho sẵn như dữ kiện. Ví dụ không có trang nào thiếu liên kết vào, nên không thấy vai trò cặp khởi tạo. Câu hỏi NT33 có hai đáp án tùy có Combine hay không (mục 3). |
| 7. Cài đặt, không mã | `s04-07` | Đạt | Mục đích ghi "mỗi điểm một hậu quả có số", nhưng chỉ hàng 1 có số. |
| 8. Đánh giá: bất biến và cách giữ | `s04-08` | **Thiếu** | Không có dòng "Bất biến:". Bất biến tự nhiên có sẵn: tổng các giá trị mang khóa $i$, cộng trên mọi tác vụ, không đổi qua *phát cặp*, *gộp*, gom khóa. |
| 8. Thời gian, bộ nhớ | `s04-09` | Có byte ($I$, $H$, $B_{\text{task}}$) | **Thiếu thời gian.** Bảng chi phí phép toán của Thuật toán 03.21 ($n+m$ cặp, $n$ phép nhân–cộng) không lên trang. |
| 8. Tốt nhất, xấu nhất, trung bình | `s04-09` | **Thiếu** | Cận $n\le q\le n+m$ của MĐ 03.24(c) chính là trường hợp tốt nhất và xấu nhất của $H$, nhưng không có trên trang. Trường hợp trung bình không được nhắc. |
| 9. Cải tiến | mạch 5 | Đạt | Mục 3 dưới đây đề xuất cầu nối hình cho `s04-10`. |
| 10. Bài tập cuối mạch | — | **Thiếu trang** | Mạch 2 có `s02-12`, mạch 5 có `s05-11`, mạch 4 không có. Recitation ở mạch 7 và bảng bài tập về nhà không phải bài tập cuối mạch. |

---

## 3. Vấn đề và đề xuất theo trang

Thứ tự ưu tiên: trước hết là các chỗ "không rút ra được", rồi đến trình tự, cuối cùng là trực quan.

### `lec03-s04-00`: đặt câu hỏi của mạch lên trang

Thay `p.strand-lead` bằng câu hỏi của mạch kèm số kế thừa từ mạch 3, chẳng hạn: "Một tỷ trang, $10^{10}$ cạnh, tới 118 vòng: một vòng $F$ chạy trên cụm máy thế nào?". Câu này giải quyết khoảng trống "vì sao cần cụm máy" và lệch bước 1.

### `lec03-s04-01` (đề xuất gộp với `s04-02`, xem mục 4)

- **Đưa tính chất then chốt lên trang:** "Mọi ô khác 0 của cột $j$ bằng $1/d_j$: biết bậc và đích là dựng lại được cột."
- **Thêm một dòng thay số:** "Cột A của $M_0$: $\tfrac13$ ở hàng B, C, D; 0 ở hàng A". Như vậy việc "dựng lại cột A" của sinh viên có đáp án để đối chiếu.
- **Thêm một mệnh đề phụ cho bản ghi nút cụt:** "bản ghi $(j,0,[\,])$ giữ lại để tính $\delta$". Có thể thêm số của ghi chú: "bỏ bản ghi của C ở biến thể C cụt thì vòng đầu cho tổng $\tfrac45$".
- **Bỏ câu "Một tỷ trang: chỉ $10^{-8}$…"**, vì Ví dụ 03.4 đã dùng ở mạch 1 (`s01-10`).

### `lec03-s04-02`: sửa chú giải và nói rõ cái gì phải nằm trong bộ nhớ

- Sửa chú giải (1) thành "mỗi bản ghi một bậc (mã nguồn theo thứ tự)". Chép giả thiết của MĐ 03.19 vào dòng "**Mô hình:**".
- Hình `dung-luong-slide.svg` đặt vạch $B_{\max}=4\cdot10^9$, trong khi thanh danh sách $4{,}4\cdot10^{10}$ cũng vượt vạch. Sinh viên sẽ hỏi "vậy cũng không vừa?". Cần nhãn: "$L$: đọc dần từng phần" cạnh thanh danh sách, và "phải nằm trong bộ nhớ: $r$" cạnh vạch.

### `lec03-s04-03`: thêm câu ý tưởng và hình, khi đó bảng thành biểu diễn thứ hai

- **Tiêu đề dạng câu (10 âm tiết):** "Map chia điểm tại nguồn, Reduce cộng tại đích".
- **Hình mới `y-tuong-mapreduce-slide.svg`, dùng lại số của `s01-09`:**
  - *Bên trái:* hộp bản ghi "A · 3 · B, C, D" với nhãn "$r_{\mathrm A}=1/4$". Từ hộp tỏa ra ba mũi tên nhãn "1/12" tới ba thẻ cặp (B, 1/12), (C, 1/12), (D, 1/12). Thêm một thẻ (A, 0) viền đứt, nhãn "khởi tạo".
  - *Bên phải:* ô Reduce "khóa A" nhận ba thẻ: "0" (viền đứt), "1/8 từ B", "1/4 từ C". Dưới ô ghi "z = 3/8", mũi tên "×4/5 + 1/20" tới "7/20".
  - *Chú thích:* "chia tại nguồn, cộng tại đích" (6 âm tiết, tách hai nhãn nếu cần).
- **Bảng ba khác biệt:**
  - Hàng 3, cột Thuật toán 02.27: ghi "điền hàng vắng $z_i=0$" thay cho "—".
  - Cột lý do của hàng 3: "để nhận phần chung $c$".
- **Giữ trang trong trần 30 (trang có hình):** chuyển cột "Lý do" của hàng 1 và dòng "Nhắc lại" vào ghi chú diễn giả. Nếu thiếu chỗ, bỏ hẳn bảng: ba khác biệt đã nằm trong nhãn hình (ô "1/12 = r/d", thẻ khởi tạo, mũi tên φ). Lưu ý: hàng $\phi$ đổi sang hàng "$\delta$ tính trước" thì khớp ghi chú hơn, còn $\phi$ đã nằm sẵn trong hình.

### `lec03-s04-04`: đặt tên cho Combine

Thêm thủ tục `COMBINE-CỘNG(cặp)` gồm hai dòng: với mỗi $(i,x)$, $\text{tổng}[i]\leftarrow\text{tổng}[i]+x$ ▷ *gộp*; rồi phát mọi $(i,\text{tổng}[i])$. Dòng 5 của MỘT-VÒNG-MAPREDUCE gọi `Combine: COMBINE-CỘNG`.

- Cột phải tăng từ 7 lên khoảng 11 dòng, vẫn ≤ 14 nên đạt "Mật độ trang listing".
- Thêm dòng "4 trả $n$ cặp $(i,r'_i)$, ghi ra hệ thống tệp".
- Mảng "tổng" lộ ra ngay trong mã giả, nên con số $16n$ ở `s04-09` và `s04-10` có chỗ dựa.

### `lec03-s04-05`: chạy đủ các bước và sửa câu hỏi

- **Câu hỏi đang có hai đáp án đúng.** Không có Combine thì Reduce của A nhận đúng phương án (B) $[0,\tfrac18,\tfrac14]$. Sửa thành: "**Câu hỏi:** Có Combine, Reduce của A nhận danh sách nào?". Bốn phương án nhiễu giữ nguyên:
  - (B) bẫy người quên Combine;
  - (C) bẫy người gộp qua hai tác vụ;
  - (D) bẫy người áp $c$ sớm.
- **Thêm fragment *tổng nút cụt* trước *phát cặp*:** "không bản ghi bậc 0: $\delta=0$, $c=(\tfrac15+0)/4=\tfrac1{20}$". Như vậy dòng 1–2 của listing được chạy, không còn là dữ kiện cho sẵn.
- **Hình lớp 1:** cạnh mỗi bản ghi ghi phép chia "1/4 ÷ 3", "1/4 ÷ 2", "1/4 ÷ 1". Mọi cặp mang khóa A, ở cả hai tác vụ, có viền đậm và nhãn "khóa A" (không chỉ dùng màu), để sinh viên lần theo đúng câu hỏi.
- **Giữ trần 30:** bỏ dòng chữ "Tác vụ 1: bản ghi A, B; tác vụ 2: bản ghi C, D", vì lớp 0 của hình đã cho thấy điều này. Như vậy đủ chỗ cho fragment mới.

### `lec03-s04-06`: giữ hình gom khóa và thấy bất biến bằng số

- **Không bỏ lớp 3 của hình** (storyboard đang ghi "nếu chật, bỏ"). Đây là hình duy nhất cho thấy 8 cặp đi từ hai tác vụ về bốn ô Reduce, tức bước gom khóa mà listing không ghi. Nếu chật, rút bảng còn hai cột: Khóa | $\tfrac45z+\tfrac1{20}$, vì $L_i$ và $z$ đã ghi trong ô Reduce của hình.
- **Thêm một dòng cuối:** "Tổng: $\tfrac7{20}+3\cdot\tfrac{13}{60}=1$". Đây là phép kiểm mà sinh viên tự làm được.
- **Thêm một dòng nối sang bất biến:** "A: $0+\tfrac18+\tfrac14$ trước gộp $=\tfrac18+\tfrac14$ sau gộp $=\tfrac38$". Dòng này chuẩn bị cho "Bất biến:" ở `s04-08`.

### `lec03-s04-07`: mỗi điểm cần lưu ý một hậu quả có số

Hai hậu quả đề xuất dưới đây (hàng bậc ra và hàng $\delta$, $c$) đều tính trên đồ thị bốn trang; người viết deck kiểm lại bằng gói mã.

- **Hàng "bậc toàn đồ thị":** nếu các cạnh của A nằm ở hai phần và mỗi phần tự đếm bậc (2 và 1), A phát $\tfrac18,\tfrac18,\tfrac14$. Tổng phát đi là $\tfrac12$ thay cho $\tfrac14$, và tổng điểm mới thành $\tfrac65$.
- **Hàng "$\delta$, $c$":** dùng số của ghi chú §4.1. Ở biến thể C cụt, thiếu bản ghi $(\mathrm C,0,[\,])$ thì $\delta=0$ thay cho $\tfrac14$, $c=\tfrac1{20}$ thay cho $\tfrac1{10}$, và vòng đầu cho tổng $\tfrac45$.
- **Hàng 4** ("mỗi vòng một công việc…") trùng kết luận của `s04-10`. Nên giữ ở một chỗ, ưu tiên `s04-07`, và bỏ ở `s04-10`.

### `lec03-s04-08`: thêm "Bất biến:" và số của khóa A

- Thêm dòng: "**Bất biến:** tổng các giá trị mang khóa $i$, cộng trên mọi tác vụ, luôn bằng $(M_0r)_i$ qua *phát cặp*, *gộp*, gom khóa."
- Mỗi hàng của bảng ba bước thêm một ô số cho khóa A: $[0,\tfrac18,\tfrac14]$ → $[\tfrac18,\tfrac14]$ → $\tfrac38\mapsto\tfrac7{20}$.
- Hàng *hoàn tất* thêm "$\delta$ đọc mọi bản ghi bậc 0", đúng như bước cuối chứng minh MĐ 03.23.
- Lấy chỗ trong trần 50 bằng cách bỏ dòng cuối "Bỏ cặp khởi tạo…", vì ý đó đã là việc của sinh viên ở `s04-03`.

### `lec03-s04-09`: thời gian, trường hợp tốt nhất và xấu nhất, nguồn gốc của $16n$

- **Tách công thức $H$ theo trường hợp:**
  - "$\tD H=12(n+m)$ không Combine; $\tD H=12q$, $n\le q\le n+m$, có Combine";
  - chú giải "12 byte = khóa 4 + giá trị 8".
- **Thêm hàng tốt nhất / xấu nhất vào bảng, với bốn trang:**
  - một tác vụ đọc cả $L$: $q=n=4$, $H=48$;
  - bốn tác vụ, mỗi tác vụ một bản ghi: $q=12$, $H=144$, Combine không gộp được gì (câu tự kiểm tra 2 của ghi chú §4.4).
  - Trường hợp trung bình phụ thuộc cách chia $L$. Ghi rõ "trung bình: tùy cách chia $L$, ghi chú không phân tích" để không im lặng bỏ qua.
- **Thêm dòng thời gian:** "Thời gian: $n+m$ cặp phát, $n$ phép nhân–cộng ở Reduce, $O(n+m)$ mỗi vòng".
- **Hàng $B_{\text{task}}$:** ghi "$r$: $8n$; mảng tổng của Combine: $8n$".
- **Thêm số một tỷ trang:** $H=1{,}32\cdot10^{11}$ byte khi không Combine (ghi chú §4.4). Mạch 5 dùng số này ở `h-ba-cach-slide.svg`.

Trang không hình, trần 40, hiện ở 30, nên đủ chỗ khoảng 10 âm tiết thêm. Phần $O(n+m)$ có thể chuyển sang ghi chú diễn giả nếu đo vượt trần.

### `lec03-s04-10`: dùng chính lần chạy tay để giải thích vì sao chia dải dọc chưa đủ

Thay `bo-nho-tac-vu-slide.svg` bằng hình hai phần.

- **Phần trái, dùng lại số của `s04-05`:**
  - Tác vụ 1 chỉ đọc bản ghi A, B, nên véc-tơ $r$ vẽ 4 ô và chỉ ô $r_{\mathrm A}$, $r_{\mathrm B}$ viền đậm, nhãn "chỉ cần nửa $r$".
  - Nhưng mảng tổng của nó có đủ 4 ô A $\tfrac18$, B $\tfrac1{12}$, C $\tfrac1{12}$, D $\tfrac5{24}$, nhãn "tổng cho cả 4 trang".
  - Đây chính là "dải dọc": hai cột A, B của $M_0$. Sinh viên thấy tận mắt rằng đích trải trên mọi trang.
- **Phần phải:** giữ các thanh của một tỷ trang trên cùng một thang: "giữ $r$" $8\cdot10^9$, "có Combine" $1{,}6\cdot10^{10}$, vạch "$B_{\max}$" $4\cdot10^9$ nhãn "giả sử". Nếu gộp `s04-02` (mục 4) thì thêm thanh "danh sách" $4{,}4\cdot10^{10}$ với nhãn "đọc dần". Thêm một mũi tên nhỏ "tổng: đĩa ↔ bộ nhớ" nhãn "đọc ghi lặp".

Câu "Chia dải dọc…" trên trang khi đó chỉ cần nói kết quả, vì hình đã tả cơ chế.

### Trang mới `lec03-s04-11`: bài tập cuối mạch (bước 10)

- **Đề, chỉ đề:** câu tự kiểm tra 2 của ghi chú §4.4: "Bốn tác vụ, mỗi tác vụ một bản ghi: tính $I$ và $H$ có Combine". Có thể kèm câu 3: điểm của B khi Combine áp $\phi$.
- **Lời giải:** ở ghi chú diễn giả, hoặc ở bảng "Bài tập về nhà".
- Bài này nối thẳng với trường hợp xấu nhất $q=n+m$ ở `s04-09`.

---

## 4. Ngân sách trang (NT-DSFA-16, trần 72)

| Đề xuất | Trang thêm | Trang gộp hay bỏ | Số trang mạch 4 |
|---|---|---|---|
| Bài tập cuối mạch `s04-11` | +1 | **Gộp `s04-02` vào `s04-01`.** Giữ định nghĩa, bảng bốn bản ghi, công thức $S_{\text{adj}}=4(n+m)$ với chú giải đã sửa và dòng "Bốn trang: $4\cdot12=48$ byte". Bỏ câu $10^{-8}$ và $S_{\text{dense}}$ (đã có ở `s01-10`, mạch 1). Chuyển so sánh một tỷ trang và nhãn "đọc dần" sang hình mới của `s04-10`. Bỏ `dung-luong-slide.svg`. | 11 |
| Hình ý tưởng ở `s04-03`, hình hai phần ở `s04-10` | 0 | Thay trong trang. `s04-03` chuyển từ trần 40 sang 30, bằng cách bỏ cột "Lý do" của hàng 1 và dòng "Nhắc lại" vào ghi chú diễn giả. | — |

- Trang gộp `s04-01` ước khoảng 34 âm tiết, không có hình, trần 40. Việc dựng lại cột A viết bằng một dòng $…$, không cần hình.
- Tổng phần giảng giữ ở 70/72, recitation 11. Số hình mới của bài không đổi: bỏ `dung-luong-slide.svg`, thêm `y-tuong-mapreduce-slide.svg`, và thay nội dung `bo-nho-tac-vu-slide.svg`.

---

## 5. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại còn các chỗ "không rút ra được":

- vì sao cần cụm máy, và câu hỏi của mạch vắng mặt (`s04-00`, `s04-01`);
- vì sao cặp khởi tạo cần thiết, và vì sao $\delta$ tính trước (`s04-03` … `s04-07`);
- dải dọc (`s04-10`);
- nguồn gốc của $16n$ (`s04-09`, `s04-10`).

"Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa đủ:

- chú giải $S_{\text{adj}}$ mâu thuẫn với số 48;
- $H$ chưa tách trường hợp và chưa có cận của $q$;
- $c$ không được giải nghĩa trên mạch 4;
- $B_{\text{task}}$ không có lý do.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

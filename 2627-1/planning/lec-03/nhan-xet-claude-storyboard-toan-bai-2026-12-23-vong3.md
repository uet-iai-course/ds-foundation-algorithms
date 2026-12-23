# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 03, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard Bài 03 (toàn bài, vòng 3): PageRank, mô hình và tính toán

Mã trang viết gọn: `s02-04` nghĩa là `lec03-s02-04`. Báo cáo dựa trên các tệp sau:
- `storyboard-chung.md`;
- mặt trang và hình dự kiến trong `storyboard-cac-mach.md`;
- nhận xét vòng trước trong `nhan-xet-truoc.md`;
- đối chiếu với `ghi-chu.md`: §2.4 (dòng 500), MĐ 03.19 (dòng 916–924), bản ghi khối (dòng 1195), chi phí hàng khối (dòng 1237–1245) và câu hỏi ôn 3 (dòng 1507–1512).

Tôi tính lại bằng tay các số then chốt, và tất cả đều khớp:
- `s02-06`, gồm cả $683/2048$ và $\Delta=2^{-10}$ ở vòng 9;
- `s02-07`: ghi đè theo thứ tự D, C, B, A cho tổng $83/96$;
- `s03-03`, `s03-06` (tổng $1/5$ và $4/15$ của C cụt), `s03-08`, `s03-09` (ba $r^*$, $r^1_{\mathrm C}=5/12$);
- `s03-10`: 86, 118, $8/27$, $1/7$, $4/175$; đường "co đúng β" đúng là co đúng $\beta$, vì $M_0v=-v$ trên đồ thị đường;
- `s03-12`: 21 vòng;
- `s04-05`, `s04-06`, `s04-09` (112, 48, 96, 144), `s05-03`, `s05-04`, `s05-05` (88, 152, $k\ge4{,}1$), `s05-08`, `s06-03` ($9/28$, $19/84$), `s06-05`, `s06-06` (138).

Bản này không có lỗi toán. Có **một chỗ gán số dễ gây nhầm** ở `s04-07` (mục 1.2, phần (5)).

---

## 1. Kể lại như sinh viên

*(Chỉ dùng mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của phần này

Web có một tỷ trang và mười tỷ liên kết. Bài đặt hai việc:
- **Chấm điểm mỗi trang chỉ từ liên kết.** Lý do: chữ trong trang do chủ trang tự chép, còn liên kết vào do trang khác đặt (hai thẻ trên hình `s01-06`). Nhưng nếu chỉ đếm liên kết vào thì một cụm trang giả đẩy được X lên đầu (`s01-07`).
- **Tính được điểm đó khi một máy không giữ nổi hai véc-tơ điểm** (`s01-11`, `s01-12`).

Bài đi theo thứ tự:
1. quy tắc chia điểm một vòng;
2. lặp tới điểm cố định, rồi thấy phép lặp hỏng trên ba đồ thị;
3. sửa bằng bù nút cụt và bước dịch chuyển (PageRank), có số vòng biết trước;
4. viết một vòng thành một công việc MapReduce;
5. chia khối, rồi gộp theo hàng khối.

Câu hỏi ở `s01-05` và câu trả lời ba lớp ở `s06-03` khớp nhau.

Ý đồ kể lại được gần đủ. Còn một vết:
- **`s04-04` đối với `s01-11`: rút ra được một nửa.** `s01-11` đặt mô hình "mỗi tác vụ ≤ $B_{\max}$, ít hơn $16n$". Ngay sau đó, `s04-04` ghi "**Giả thiết:** mỗi tác vụ giữ cả $r$". Sinh viên phải chờ tới `s04-10` mới biết giả thiết này chỉ là bước đệm. Trước đó, sinh viên không biết mạch 4 đang giải bài toán nào.

### 1.2 Từng phương pháp

**(0) Đếm liên kết vào (phi ví dụ, `s01-07`)**
- Ý tưởng: điểm của trang là số liên kết trỏ tới nó.
- Cách chạy: đếm. Bốn trang đều có "vào: 2" nên đồng hạng; cụm trang giả đẩy X lên đầu.
- Hỏng vì liên kết nào cũng ngang giá. Kết luận của trang nêu đúng cách sửa.
- Kể lại được đầy đủ.

**(1) Vòng chia điểm (`s01-08` … `s01-10`)**
- Ý tưởng: mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
- Các bước: mỗi trang có $\tfrac14$; nguồn chia cho bậc ra ("chia tại nguồn"); đích cộng các phần nhận được ("cộng tại đích").
- Giải được vì C có một đích nên dồn hết cho A, và A lên hạng 1. Trang giả "không ai trỏ" thì không có gì để chia.
- Khác (0): giá trị của một liên kết tùy vào nguồn.
- Kể lại được đầy đủ. `s01-10` cho $\tfrac14\to\tfrac38\to\tfrac5{16}$ và kết luận "cần điểm mà một vòng giữ nguyên".

**(2) Phép lặp lũy thừa (`s02-04` … `s02-11`)**
- Ý tưởng: lặp vòng chia điểm từ điểm đều cho tới khi độ thay đổi dưới ngưỡng.
- Các bước: khởi tạo đều; MỘT-VÒNG ghi kết quả vào véc-tơ mới; đo độ thay đổi; thay véc-tơ; dừng khi đủ nhỏ hoặc hết $K$ vòng.
- Giải được vì độ lệch của A đổi dấu và giảm một nửa mỗi vòng (nhãn "lệch × (−1/2)"), nên dãy tới $(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$.
- Khác (1): có nhiều vòng và có tiêu chí dừng.
- Giới hạn: ba ô của `s02-11` thấy rõ ba hiện tượng. Ô đồ thị đường nay có đường đứt "r* có, không tới", nên sinh viên phân biệt được "không có điểm cố định" với "có mà không tới".
- Chỗ hụt nhỏ ở `s02-04`: câu "mỗi trang **giữ** phần nó nhận" có thể bị đọc thành "không chia đi". Ý cần nói là điểm của mỗi trang **bằng** tổng phần nó nhận.

**(3) Bù nút cụt (`s03-01` … `s03-04`)**
- Ý tưởng: ở nút cụt, người lướt chọn đều một trang, nên điểm không mất.
- Các bước: tính tổng điểm của các nút cụt; chia điểm như cũ; cộng phần chia đều vào mọi trang.
- Giải được vì tổng điểm giữ bằng 1. Bóng mờ $\tfrac34,\tfrac{13}{24},\tfrac{19}{48}$ cho thấy phần đã được cứu.
- Khác (2): chỉ thêm hai bước *tổng nút cụt* và *bù*.
- Kể lại được đầy đủ.

**(4) Bước dịch chuyển, PageRank (`s03-05` … `s03-12`)**
- Ý tưởng: với xác suất $\beta$ người lướt đi như phép bù; với xác suất $1-\beta$ nhảy tới một trang bất kỳ.
- Các bước: tổng nút cụt; chia điểm; tính phần chung $c$; điểm mới bằng $\beta$ nhân phần chia, cộng $c$. Hình `s03-08` diễn đạt bằng "nộp 1/5" rồi "chia đều 1/20", một hình ảnh tốt.
- Giải được vì:
  - mỗi trang nhận ít nhất $(1-\beta)/n$, nên bẫy không hút hết điểm;
  - hai hàng vị trí ở `s03-05` cho thấy cơ chế: sau một lần nhảy, B xuất hiện ở bước lẻ, nên nhịp chẵn lẻ mất;
  - `s03-09` là bằng chứng: điểm hội tụ trên cả ba đồ thị;
  - định lý co cho đúng một điểm cố định, và "≤ 2" nay đã có lý do.
- Khác (3): sửa được cả bẫy lẫn chu kỳ, và có số vòng biết trước.
- Kể lại được gần đủ. Hai chỗ hụt ở `s03-12`:
  - Dòng "**Kết luận:** $\beta=0{,}85$: 118 vòng theo cận $2\beta^t$" không ghi **sai số bao nhiêu**. Số $10^{-8}$ chỉ có trên hình của `s03-10`.
  - **Không rút ra được từ trang chiếu:** $\Delta_{t+k}\le\beta^k\Delta_t$ để làm gì. Công thức đứng trơ, không chú giải, không câu nào dùng tới nó.

**(5) Một vòng MapReduce (`s04-01` … `s04-11`)**
- Ý tưởng: như nhân ma trận–véc-tơ của Bài 02, nhưng có ba chỗ khác: đọc bản ghi; phát cặp khởi tạo; Reduce áp $\beta z+c$.
- Các bước: Map phát $(j,0)$ và $(i,r_j/d_j)$; Combine cộng các cặp cùng khóa trong một tác vụ; Reduce cộng rồi hoàn tất. Bộ lớp `s04-05`/`s04-06` nay hiện đủ ba bước gom, hoàn tất và số cuối.
- Giải được vì danh sách chỉ tốn $4(n+m)$ byte, và cặp khởi tạo bảo đảm mỗi trang nhận được $c$.
- Khác (2)–(4): cùng phép tính $F$, nhưng chạy trên cụm máy và đo bằng byte.
- Giới hạn: hình ở `s04-10` cho thấy tác vụ 1 chỉ cần nửa $r$ mà vẫn phải giữ tổng của cả 4 trang. Dòng Kết luận nay khớp với dòng Nhắc lại.
- **`s04-07`: không rút ra được từ trang chiếu.** Ô "bậc cục bộ: tổng $\tfrac65$" mất tình huống tạo ra nó: câu "bản ghi A chia hai phần" đã xuống ghi chú diễn giả. Thêm nữa, trong ghi chú, $\tfrac65$ là đáp án của **câu hỏi ôn 3**, tức tình huống "Combine áp $\phi$" (dòng 1507–1512). Tình huống đó lại chính là hàng 1 của bảng này. Con số đúng với cả hai tình huống, nhưng sinh viên đọc lại ghi chú sẽ gán $\tfrac65$ cho hàng 1.

**(6) Chia $k^2$ khối (`s05-01` … `s05-05`)**
- Ý tưởng: chia cả trang nguồn lẫn trang đích thành $k$ đoạn. Tác vụ của khối $M_{ab}$ chỉ giữ $r_b$ và tổng của $V_a$.
- Các bước: mỗi khối một tác vụ Map; khối chéo phát cặp khởi tạo; bản ghi khối ghi bậc toàn đồ thị; Combine và Reduce như (5).
- Giải được vì bộ nhớ chia cho $k$; với $k=5$ còn $3{,}3\cdot10^9$ byte. Bộ lớp `lap-khoi-run` ở `s05-03` nay cho thấy A nằm ở hai khối mà vẫn ghi bậc 3.
- Khác (5): có $k^2$ tác vụ; mỗi trang nhận tới $k$ tổng bộ phận.
- Kể lại được. Còn hai chỗ vướng:
  - **`s05-05`: không rút ra được từ trang chiếu** vì sao một bản ghi khối tốn 8 byte, trong khi bản ghi của `s04-02` chỉ tốn 4 byte cho phần đầu. Chú giải ở `s04-02` ghi "mã nguồn theo thứ tự", không nói rõ là *không lưu* mã nguồn. Trong khi đó bảng `s04-01` lại in mã nguồn $j$ trong bản ghi.
  - `s05-01` định nghĩa $M_{ab}$ là "các cạnh từ $V_b$ tới $V_a$", nhưng công thức $z_a=\sum_bM_{ab}r_b$ dùng $M_{ab}$ như một ma trận.

**(7) Hàng khối (`s05-06` … `s05-10`)**
- Ý tưởng: một tác vụ giữ $z_a$ suốt cả hàng và đọc lần lượt $r_1,\dots,r_k$.
- Các bước: đặt $z=0$; với mỗi $b$, đọc $r_b$ rồi cộng phần từ $M_{ab}$; cuối cùng phát $\beta z_i+c$.
- Giải được vì các tổng bộ phận được gộp ngay trong tác vụ, nên $H=12n$ (48 so với 96 byte).
- Khác (6): $k$ tác vụ thay cho $k^2$. `s05-09` nay ghi đúng "hàng khối nặng nhất", khớp với `s05-08`.
- **`s05-09`: không rút ra được từ trang chiếu** $3n+m$ đến từ đâu (vẫn như vòng trước).

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $z_i=\sum_{j\to i}r_j/d_j$ (`s01-09`) | Mỗi nguồn trỏ tới $i$ gửi điểm của nó chia cho bậc ra; $i$ cộng các phần lại | đủ |
| $(M_0)_{ij}=1/d_j$; $r^{t+1}=M_0r^t$ (`s02-01`, `s02-04`) | Cột $j$ ghi cách $j$ chia điểm; nhân với $r$ là một vòng | đủ |
| $\sum_i(M_0r)_i=\sum_jr_j$ (`s02-02`) | Mỗi cột có tổng 1 nên tổng điểm giữ nguyên; nhãn "(b)" chỉ đúng chỗ dùng giả thiết | đủ |
| $\Delta_t$ (`s02-05`, `s02-06`) | Tổng độ đổi của mọi trang; dưới $\tau$ thì dừng | đủ |
| $\bar Mr=M_0r+\delta u$ (`s03-01`) | Phần đi theo liên kết, cộng điểm của nút cụt chia đều | đủ |
| $F(r)_i$ ba phần (`s03-06`) | $\beta$ nhân phần liên kết, cộng $\beta$ nhân phần bù, cộng phần dịch chuyển chia đều | đủ |
| $F(r)=\beta\bar Mr+(1-\beta)u$ (`s03-09`) | Trộn hai phân phối theo tỷ lệ $\beta$ | đủ |
| $\lVert r^t-r^*\rVert_1\le\beta^t\cdot2$ (`s03-10`) | Mỗi vòng, khoảng cách co ít nhất $\beta$ lần; lúc đầu không quá $1+1$ | đủ. Câu Trực quan "còn không quá β lần" khó đọc |
| $\lVert r^{t+1}-r^*\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s03-12`) | Quãng còn lại tới $r^*$ không quá tổng các bước sau | đủ |
| $\Delta_{t+k}\le\beta^k\Delta_t$ (`s03-12`) | — | **không rút ra được** công thức dùng để làm gì |
| $S_{\text{adj}}=4(n+m)$ (`s04-02`) | Mỗi trang một bậc, mỗi cạnh một mã đích | gần đủ. "Mã nguồn theo thứ tự" mơ hồ |
| $I=S_{\text{adj}}+8nP_{\text{Map}}$; $H=12q$ (`s04-09`) | Đọc $L$ một lần, cộng mỗi tác vụ đọc $r$ một lần; mỗi cặp 12 byte | đủ (đã có 96 byte) |
| $z_a=\sum_bM_{ab}r_b$ (`s05-01`) | Tổng tới đoạn $a$ gom từ mọi khối trong hàng $a$ | gần đủ: $M_{ab}$ là tập cạnh hay ma trận |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$; $S_{\text{blocks}}=8R+4m$ (`s05-05`) | Một đoạn $r$ và các tổng, cộng bộ đệm | **không rút ra được** vì sao mỗi bản ghi khối tốn 8 byte |
| $3n+m$ (`s05-09`) | — | **không rút ra được** ba lần $n$ đến từ đâu |

**Tóm tắt các chỗ "không rút ra được từ trang chiếu":** `s04-07` (số $\tfrac65$), `s05-05` (8 byte mỗi bản ghi khối), `s05-09` ($3n+m$), `s03-12` (vai trò của $\Delta_{t+k}$; sai số ứng với 118 vòng). Rút ra được một nửa: `s04-04` (giả thiết tạm), `s02-04` (chữ "giữ").

---

## 2. Các đề xuất vòng trước: đã làm gì, tốt đến đâu

| Đề xuất vòng trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Đ-A: vì sao điểm cố định là điểm "đúng" | `s02-04`, `s01-10` | đã làm, cách khác | Không gắn nhãn "câu ở bìa" lên hình. Thay vào đó, Kết luận của `s01-10` nối luận điểm ở bìa với "điểm mà một vòng giữ nguyên". Đặt câu nối ở đây hợp lý hơn đề xuất cũ. Còn chữ "giữ" mơ hồ |
| Đ-B: chạy tay lập khối có hình | `s05-03` | đã làm tốt | Bộ lớp `lap-khoi-run-0..4`, bậc viền đậm, bỏ bảng, 30/30 |
| Đ-C: lý do "≤ 2", nhãn hình | `s03-10` | đã làm | Chú giải $\le\lVert r^0\rVert_1+\lVert r^*\rVert_1=2$ và nhãn "co đúng β" đều đúng |
| Đ-D: điểm cố định không tới được | `s02-11`, `s03-09` | đã làm tốt | Hai hình cùng bố cục nói "trước: không tới", "sau: tới r*" |
| Đ-E: cơ chế phá nhịp chẵn lẻ | `s03-05` | đã làm | Hai hàng vị trí là đủ. Nhưng hình nay có sáu thành phần (mục 5, Đ9) |
| Đ-F: sửa tám lỗi | nhiều trang | 7/8 tốt, 1 sinh chỗ hụt mới | `s05-09`, `s04-10`, `s01-12`, `s06-03`, `s02-07`, $L$ ở `s05-02` đều đã sửa. Ở `s04-07`, thêm "C cụt" là đúng, nhưng tình huống "A chia hai phần" xuống ghi chú diễn giả làm ô $\tfrac65$ mất nghĩa |
| Đ-G: mã giả gọi lại thật sự | `s02-05`, `s03-02`, `s03-07` | **chưa làm, không ghi lý do** | Mục 17 không có dòng nào cho đề xuất này. Xem mục 4 |
| Đ-H: bài tập cuối mạch 4 | `s04-11` | đã làm tốt | Dùng câu hỏi tự kiểm tra 2 thay cho 03.9(d). Đề này chính là trường hợp xấu nhất của Combine, nên có thể nối với `s04-09` (Đ8) |
| Đ-I: các sửa nhỏ | | 4/5 | Đã làm: hàng trung bình `s02-09`; 96 byte `s04-09`; "theo cận $2\beta^t$" `s03-12`; bảng mục 1. **Chưa làm:** đánh dấu giả thiết tạm ở `s04-04` |
| Đ-J: mô tả hình `s03-08` | `s03-08` | đã làm, tốt hơn đề xuất | Hình ảnh "nộp 1/5", "chia đều 1/20" dễ nhớ |
| Đ-M: bản đồ bài | — | bác bỏ (#83) | Chấp nhận được: liên kết mạch nay đã nằm trên mặt trang |

Nhìn chung: 9 trên 11 nhóm đề xuất đã làm, phần lớn làm tốt. Nhóm "thấy được" gần như đã xong. Vết còn lại tập trung ở hai chỗ: mã giả gọi lại (Đ-G) và vài con số mất ngữ cảnh khi chữ bị chuyển xuống ghi chú diễn giả để vừa trần.

---

## 3. Mạch truyện cả bài

### 3.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 → 4 → 5 → 6 → 7 đúng:
- cột "xếp hạng": mạch 2 → 3;
- cột "tính một vòng": mạch 4 → 5;
- mạch 3 phải đứng trước mạch 4, vì mạch 4 tính $F$ chứ không tính $M_0r$.

Không đề xuất đổi.

### 3.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Nhận xét |
|---|---|
| 1 | Câu hỏi nay phủ cả hai bài toán. Đầu ra rõ. `s01-10` mang hai thông điệp (ứng dụng, và "một vòng chưa đủ") mà tiêu đề chỉ nói thông điệp thứ nhất (Đ10) |
| 2 | Rõ: hội tụ trên bốn trang, hỏng trên ba đồ thị, có điều kiện đủ |
| 3 | Rõ. Dòng Kết luận ở `s03-12` thiếu sai số $10^{-8}$ (Đ4) |
| 4 | Trang trả lời đã sửa thành `s04-08`. Câu hỏi "một vòng $F$ chạy thế nào" được trả lời đủ. Nhưng mạch giải bài toán đã nới giả thiết, và mặt trang không báo điều đó trước `s04-10` (Đ5) |
| 5 | Rõ. `s05-10` quá tải (Đ9) |
| 6 | Câu hỏi và câu trả lời của vấn đề trung tâm khớp nhau. 8 trang trong 8 phút, có bài tổng hợp kèm lời giải: vẫn chật (điểm chờ tác giả số 3) |

### 3.3 Liên kết giữa các mạch

Cả năm liên kết đều có trên mặt trang:
- 1 → 2: Kết luận của `s01-10`;
- 2 → 3: `s02-11` và lead của `s03-00`;
- 3 → 4: lead của `s04-00`;
- 4 → 5: hình và Kết luận của `s04-10`, lead của `s05-00`;
- 5 → 6: Kết luận của `s05-10`.

Vết nối duy nhất còn lỏng là giả thiết ở `s04-04` (xem 1.1).

---

## 4. Kiểm trình tự NT-DSFA-14: mọi chỗ lệch

**Mạch 1 (bài toán → ví dụ → ứng dụng).** Cả hai bài toán đi đúng trình tự. Ứng dụng nêu đúng một lần cho mỗi bài toán (`s01-10`, `s01-12`); không mạch sau nào lặp lại ứng dụng. Có một chỗ lệch nhẹ:
- **`s01-10`:** dòng "A qua hai vòng" là phần tiếp của ví dụ, nhưng lại đứng sau hình ứng dụng. Thứ tự ví dụ → ứng dụng → quay lại ví dụ. Sửa bằng tiêu đề và thứ tự fragment (Đ10).

**Mạch 2 (thuật toán chính, vòng đầy đủ).** Đủ mười bước theo đúng thứ tự, có cả hàng trung bình ở `s02-09`. Một chỗ lệch:
- **`s02-05` (bước 6, "hàm con có tên, gọi lại"):** LẶP-LŨY-THỪA gọi cứng MỘT-VÒNG ở dòng 3. Đây là gốc của văn xuôi ở `s03-02` và `s03-07`. Hàm Python của gói đã có sẵn tham số hàm con: `lap_luy_thua(G, tau, K, mot_vong=mot_vong)` (ghi chú dòng 405). Vì vậy sửa listing sẽ làm nó **khớp mã hơn** chứ không lệch ghi chú.

**Mạch 3 (hai cải tiến).** Mỗi cải tiến đi: ý tưởng → listing → chạy tay → đánh giá. Phần vượt vòng rút gọn là ngoại lệ đã ghi ở mục 0 điểm 3 và mục 12. Lý do vững. Hai chỗ lệch:
- **`s03-02`, `s03-07`:** lời gọi lại vẫn viết bằng văn xuôi ("LẶP-LŨY-THỪA giữ nguyên; bước *chia điểm* gọi …"; "trả LẶP-LŨY-THỪA(…), chia điểm bằng …"). Sửa theo Đ7.
- **`s03-05`:** một trang gánh hai bước: lời giải giới hạn của cải tiến 1, và ý tưởng của cải tiến 2. Chấp nhận được, nhưng hình quá tải (Đ9).

**Mạch 4 (thuật toán chính, vòng đầy đủ).** Đủ các bước, kể cả bài tập (`s04-11`). Hai chỗ lệch:
- **`s04-09` (bước 8):** không trường hợp nào được gọi tên là "tốt nhất" hay "xấu nhất". Chúng chỉ ngầm trong "$n\le q\le n+m$". Trường hợp trung bình chỉ có ở ghi chú diễn giả. Sửa theo Đ8.
- **`s04-04`:** giả thiết "mỗi tác vụ giữ cả $r$" trái với mô hình của `s01-11`, mà không được đánh dấu là tạm (Đ5).

**Mạch 5 (hai cải tiến).** Thứ tự đúng. Ba chỗ lệch:
- **`s05-07`:** không tách MAP-HÀNG-KHỐI. Ngoại lệ này có lý do (TL 03.28 và gói mã viết một thủ tục), nên chấp nhận được.
- **`s05-05`:** tiêu đề "Tính đúng:" nhưng bốn phần năm trang là chi phí và chọn $k$. Đây là quyết định C2 của điều phối viên. Sinh viên vẫn sẽ chờ một chứng minh; ghi lại để tác giả xem.
- **`s05-09`:** chi phí $3n+m$ không có nguồn trên trang (Đ2).

**Mạch 6.** Không lệch trình tự.

---

## 5. Đề xuất, xếp theo ưu tiên

Phần giảng hiện có **71/72 trang**. Mọi đề xuất dưới đây giữ 71 trang, trừ Đ9b (tùy chọn, dùng trang thứ 72).

### Ưu tiên 1: để sinh viên tự kể lại được

**Đ1. `s04-07`, hàng "bậc ra": tình huống trên mặt trang, không chỉ con số.**
- Đổi ô thành "toàn đồ thị; A tách hai phần: gửi $\tfrac12$ thay $\tfrac14$". Cách viết này tránh dùng $\tfrac65$, con số ghi chú dành cho tình huống Combine áp $\phi$.
- Số đếm khoảng 39/40.

**Đ2. `s05-09`, hàng "phép toán": viết nguồn của $3n+m$ trong KaTeX.**
- Viết ô thành $\underbrace{n}_{1}+\underbrace{n}_{4}+\underbrace{m}_{7}+\underbrace{n}_{8}=3n+m$. Các số dưới ngoặc là số dòng của listing `s05-07`: tổng nút cụt, đặt 0, cộng, hoàn tất.
- KaTeX trong ô bảng không tính vào số đếm, nên trang giữ 50/50.
- Cách viết này song song với ô "$2n+m$: đặt 0, cộng mỗi cạnh, đo Δ" của `s02-09`.

**Đ3. `s04-02` và `s05-05`: chuyện mã nguồn.**
- `s04-02`: đổi chú giải (1) thành "mỗi trang một bậc; mã nguồn không lưu".
- `s05-05`: thêm "ghi mã nguồn" vào ô công thức của $S_{\text{blocks}}$. Bù chữ bằng cách rút câu đầu "mỗi khóa nhận các cặp như một vòng MapReduce" thành "cặp như một vòng MapReduce". Trang giữ 50/50.
- Sinh viên khi đó thấy được vì sao 4 byte mỗi bản ghi thành 8 byte: trong khối, thứ tự bản ghi không còn suy ra được nguồn.

**Đ4. `s03-12`: ghi sai số, nói vai trò của $\Delta_{t+k}$.**
- Kết luận: "$\beta=0{,}85$, sai số $10^{-8}$: 118 vòng theo cận $2\beta^t$" (+2 từ). Bù bằng cách rút "dừng ở vòng 21, cận cho 86" thành "dừng vòng 21; cận: 86" (−2 từ). Trang giữ 40/40.
- Công thức hiển thị: $\Delta_{t+k}\le\beta^k\Delta_t\ \ (\text{nên luôn dừng})$. Nếu tác giả không muốn chữ trong công thức thì bỏ hẳn công thức này: Hệ quả không cần nó.

**Đ5. `s04-04`: "**Giả thiết tạm:** mỗi tác vụ giữ cả $r$."**
- Thêm một từ, 23/40.
- Không cần nêu tên mạch, vì `s04-10` và `s05-00` đã làm nốt phần còn lại.

**Đ6. `s02-04`: "mỗi trang giữ phần nó nhận" → "điểm mỗi trang bằng phần nó nhận".**
- Thêm một từ, 30/30.

### Ưu tiên 2: trình tự

**Đ7. Mã giả gọi lại thật sự** (`s02-05`, `s03-02`, `s03-07`). Mọi dòng ≤ 40 ký tự.
- `s02-05`: chữ ký `LẶP-LŨY-THỪA(G, τ, K, VÒNG)`; dòng 3 `r' ← VÒNG(G, r)`. Dưới cột phải thêm dòng `gọi LẶP-LŨY-THỪA(G, τ, K, MỘT-VÒNG)`. Chữ ký này trùng hàm `lap_luy_thua` của gói.
- `s03-02`: thay câu ngoài `<pre>` bằng dòng `LẶP-LŨY-THỪA(G, τ, K, MỘT-VÒNG-BÙ)` trong `<pre>`. Số đếm giảm khoảng 12 từ, còn khoảng 15/40.
- `s03-07`: PAGERANK viết thành hai dòng:
  - `1 V ← MỘT-VÒNG-DỊCH-CHUYỂN với β` (32 ký tự);
  - `2 trả LẶP-LŨY-THỪA(G, τ, K, V)` (31 ký tự).

  Dòng "Nhắc lại" có thể bỏ.
- Thêm vào mục 13 một đề xuất sửa ghi chú: viết TL 03.6 với tham số hàm con, như mã của gói.

Khi đó sinh viên thấy bằng mắt rằng cả hai cải tiến chỉ là "đổi một đối số".

**Đ8. `s04-09`: gọi tên tốt nhất và xấu nhất.**
- Ô $H$ có Combine: "$12q$; tốt nhất $q=n$, xấu nhất $q=n+m$" (+4 từ, 60/60).
- Ghi chú diễn giả trỏ sang `s04-11`, vì đề ở đó chính là trường hợp xấu nhất.
- Trường hợp trung bình ("tùy cách chia $L$") giữ ở ghi chú diễn giả. Đây là chỗ lệch nhỏ còn lại; ghi vào mục 12.

### Ưu tiên 3: trực quan, giảm tải

**Đ9. Hai trang quá tải.**
- **`s05-10`:** bảng 8 hàng × 4 cột cộng một biểu đồ thanh.
  - Bỏ hàng "một tỷ trang": hình đã mang các số $H$ đó (NT30).
  - Bỏ hàng "phép toán": ba ô đều là $O(n+m)$, không phân biệt được ba cách.
  - Giảm khoảng 12 từ, còn khoảng 46.
  - Trang có hình mà đếm trên 30 thì cần ghi ngoại lệ `FIG30` như `s03-11` (mục 6).
- **`s03-05`:** hình có sáu thành phần: dải tình trạng, bẫy C, đồ thị đường, hai nhánh $\beta$, dải năm bước, hai hàng vị trí.
  - **(a)** Không thêm trang: bỏ dải năm bước, vì việc của sinh viên ($1/0{,}15$) đã hỏi đúng ý đó; giữ ba phần còn lại.
  - **(b)** Tùy chọn, dùng trang thứ 72 (72/72, hết chỗ dự phòng): tách thành hai trang. `s03-05` giữ "Lời giải: phép bù không sửa bẫy và chu kỳ", với dải tình trạng, bẫy C "bù = 0" và đồ thị đường "vẫn Δ = 2/3". Trang mới "Đôi khi người lướt dịch chuyển tới trang bất kỳ" mang hai nhánh $\beta$, $1-\beta$ và hai hàng vị trí; thêm nhãn "B ở bước lẻ" trên ô viền đậm.
  - Khuyên làm (a) trước. Chỉ làm (b) nếu bản vẽ ở 390 px đọc không được.

**Đ10. `s01-10`: tiêu đề nói đủ hai thông điệp.**
- Đổi tiêu đề thành "Ứng dụng của bài toán xếp hạng; một vòng chưa đủ".
- Đảo fragment: 0 là dòng hai vòng; 1 là Kết luận; 2 là hình ứng dụng. Như vậy ví dụ đi liền với ví dụ, và ứng dụng đóng trang.
- Số đếm không đổi.

**Đ11. Nhãn và câu chữ nhỏ.**
- `s03-10`, câu Trực quan: dùng câu của mục 4, "Mỗi vòng, khoảng cách tới $r^*$ nhân tối đa $\beta$" (−2 từ). Cân nhắc bỏ chấm "mọi trang cụt: 1 vòng" (trường hợp biên) để bớt rối một hình đã có bốn đường.
- `s05-01`: thêm nhãn hình "ô hàng a, cột b" cạnh $M_{21}$, để $M_{ab}$ vừa là tập cạnh vừa là một ô của $M_0$. Không thêm chữ trên trang.
- `s02-11`: "các độ dài chu trình nguyên tố cùng nhau" dễ bị đọc là "nguyên tố cùng nhau từng đôi". Ghi chú (dòng 500) viết "ước chung lớn nhất … bằng 1"; nên viết "ƯCLN độ dài các chu trình bằng 1".

### Cân đối trang

| Thay đổi | Trang | Số trang |
|---|---|---|
| Đ1–Đ8, Đ9a, Đ10, Đ11: thay chữ, nhãn, lớp hình hay dòng `<pre>` trên trang có sẵn | — | 0 |
| Đ9b (tùy chọn): tách `s03-05` | trang mới sau `s03-05` | +1 |
| **Tổng** | | **71/72, hoặc 72/72 nếu làm Đ9b** |

---

## 6. Sổ sách cần đồng bộ (không ảnh hưởng mặt trang)

- **Mục 0 điểm 5** liệt kê fragment ngoài trang ▶ nhưng thiếu `s01-10`. Mục 2 và mục 11 đã có trang này.
- **Bảng công thức trung tâm ở mục 4** còn dòng cũ:
  - câu Trực quan của `s01-09` (chưa có "cùng lúc"), `s03-10`, `s03-12`;
  - dòng thay số của `s04-09` ("từ 48 tới 144", trong khi trang nay ghi 48 và 96).
- **Trần `FIG30`:** `s03-11` có ngoại lệ. Nhưng các trang sau cũng có hình mà đếm trên 30 và không có ngoại lệ: `s03-13` (59), `s05-10` (58), `s07-03` (40; trường "Số đếm" tự ghi "40/60 (trang có hình, trần 30)") và `s07-08` (41). Câu "không trang nào vượt trần" ở mục 10 vì vậy chưa chắc đúng. Cần thêm các trang này vào bảng mục 11, hoặc nói rõ trần tiêu đề 60 đứng trên trần 30 của hình.
- **`s04-09`** tô `\tD` cho $H$, trong khi trên trang này $H$ chỉ có một biểu diễn. Mục 2 quy định chỉ tô khi trang có biểu diễn thứ hai; lý do "thanh $H$ ở trang sau" trái với quy tắc đó.
- **`s04-05`:** trường Hình ghi `mapreduce-hai-tac-vu-run-0..3.svg` "lớp 0–2" nhưng lại mô tả cả lớp 3. Mục 5 ghi `-run-0..5`.
- **Bảng mạch, mạch 4:** cột Chức năng ghi "bài tập; giới hạn bộ nhớ", ngược với thứ tự trang (`s04-10` rồi mới tới `s04-11`).

---

## 7. Điểm

Bản này tiến rõ ở phần "thấy được":
- `s05-03` có hình hiện dần;
- `s02-11` có $r^*$ "không tới";
- `s03-05` có cơ chế phá nhịp chẵn lẻ;
- `s04-06` có lớp hoàn tất;
- cả năm liên kết giữa các mạch đều nằm trên mặt trang.

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được": `s04-07`, `s05-05`, `s05-09`, `s03-12`; và hai chỗ rút ra được một nửa: `s04-04`, `s02-04`. Theo điều kiện chấm, "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" vì vậy chưa được 9.

"Mạch dẫn dắt" lên 9: mọi liên kết đã trên mặt trang, chỉ còn giả thiết tạm ở `s04-04`. "Từ lý thuyết đến thuật toán" giữ nguyên, vì mã giả gọi lại (Đ7) chưa chuyển động.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 03, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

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
# Rà soát storyboard Bài 03 — PageRank: mô hình và tính toán (toàn bài)

Mã trang viết gọn: `s02-04` là `lec03-s02-04`. Báo cáo dựa trên `storyboard-chung.md` (mục 0–5), mặt trang và hình dự kiến ở `storyboard-cac-mach.md`, và đối chiếu với `ghi-chu.md` (§1.1–§1.2, §2.4, §4.4, §5.1–§5.2, Nhận xét 03.7, 03.17, 03.22). Các số then chốt đã được tính lại bằng tay và đều khớp: `s02-06`, `s03-03`, `s03-09`, `s03-13`, `s04-05`/`s04-06`, `s04-09`, `s05-05`, `s05-08`, `s06-06`. Bản này không có lỗi số.

---

## 1. Kể lại như sinh viên

*(Phần này chỉ dùng mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của phần này

Web có khoảng một tỷ trang và mười tỷ liên kết. Cần chấm điểm mỗi trang chỉ từ các liên kết, vì đếm liên kết vào thì một cụm trang giả dễ đẩy điểm lên (`s01-07`). Cần tính được điểm đó khi một máy không giữ nổi dữ liệu (`s01-05`, `s01-11`). Bài đi qua các chặng: quy tắc chia điểm một vòng; lặp tới khi điểm thôi đổi (phép lặp lũy thừa); sửa để phép lặp chạy được trên mọi đồ thị (bù nút cụt, dịch chuyển, tức PageRank); viết một vòng thành một công việc MapReduce; rồi chia khối để mỗi tác vụ chỉ giữ một phần véc-tơ.

- **Chưa rút ra được từ trang chiếu (`s01-05`, `s06-03`):** câu hỏi trung tâm hỏi tính thế nào "khi một máy không giữ nổi ma trận $n\times n$". Câu trả lời ở `s06-03` lại nói về bộ nhớ $B_{\max}$ để giữ **véc-tơ điểm**. Ma trận đã được giải quyết ngay ở `s04-01` bằng danh sách liên kết ra. Vì vậy sinh viên không biết khó khăn thật của chặng tính toán là véc-tơ chứ không phải ma trận.
- **Chưa rút ra được từ trang chiếu (`s02-04`):** vì sao điểm cố định $r^*=M_0r^*$ là "điểm đúng" của trang. Câu luận điểm ở bìa ("quan trọng khi được trang quan trọng trỏ tới") là một định nghĩa tự quy chiếu, và điểm cố định chính là cách hiểu chính xác câu đó. Không trang nào nói ra điều này. Hình người lướt có cho thấy "$r^t$ là phân phối vị trí sau $t$ bước", nhưng không có dòng nào nói "điểm = tỉ lệ thời gian người lướt ở mỗi trang về lâu dài".

### 1.2 Từng phương pháp

**(0) Đếm liên kết vào (phi ví dụ, `s01-07`)**
- *Ý tưởng:* điểm của trang là số liên kết trỏ tới nó.
- *Chạy:* đếm. Bốn trang đều có 2 liên kết vào nên đồng hạng; trang X nhận $10^6$ liên kết từ trang giả.
- *Hỏng vì:* mọi liên kết ngang giá, nên trang giả cũng có giá như trang thật.
- Kể lại được đầy đủ.

**(1) Vòng chia điểm (`s01-08`, `s01-09`)**
- *Ý tưởng:* mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
- *Bước:* mỗi trang bắt đầu với $1/4$; nguồn chia điểm cho số đích; đích cộng các phần nhận được.
- *Giải được vì:* liên kết từ trang ít đích mang nhiều điểm hơn (C chuyển cả $1/4$ cho A), nên A lên đầu.
- *Khác (0):* giá trị liên kết phụ thuộc điểm và bậc ra của nguồn.
- Kể lại được.
- **Chưa rút ra được từ trang chiếu (`s01-09`, `s01-12`):** vì sao một vòng chưa đủ. Câu "vòng hai cho A $5/16$, điểm còn đổi" chỉ có ở bảng liên kết của storyboard chung, không có trên mặt trang.

**(2) Phép lặp lũy thừa (`s02-04` … `s02-11`)**
- *Ý tưởng:* lặp vòng chia điểm từ điểm đều cho tới khi tổng thay đổi đủ nhỏ.
- *Bước (LẶP-LŨY-THỪA, `s02-05`):* khởi tạo $r$ đều; mỗi vòng gọi MỘT-VÒNG tạo véc-tơ mới từ véc-tơ cũ; đo tổng chênh lệch; thay $r$; dừng khi chênh lệch dưới ngưỡng hoặc hết $K$ vòng.
- *Giải được vì:* trên bốn trang, chênh lệch giảm một nửa mỗi vòng ($1/4$, $1/8$, $1/16$) và dãy tiến tới $(1/3,2/9,2/9,2/9)$. Không cần giải hệ cỡ $10^{27}$ phép toán.
- *Khác (1):* lặp nhiều vòng và có tiêu chí dừng.
- *Giới hạn (`s02-10`, `s02-11`):* nút cụt làm rò điểm, bẫy hút hết điểm, đồ thị đường dao động.
- **Chưa rút ra được từ trang chiếu (`s02-11`):** vì sao đồ thị đường **liên thông, không nút cụt** mà vẫn dao động, và đồ thị cần điều kiện gì để phép lặp hội tụ. Trang chỉ ghi "$\Delta_t=2/3$ mọi $t$, dao động". Hình kết quả chỉ ghi "Δ = 2/3 mãi", không vẽ hai trạng thái luân phiên.

**(3) Bù nút cụt (`s03-01` … `s03-05`)**
- *Ý tưởng:* ở nút cụt, người lướt chọn đều một trang, nên điểm ở nút cụt được chia đều cho mọi trang thay vì mất.
- *Bước (MỘT-VÒNG-BÙ):* tính tổng điểm $\delta$ đang ở các nút cụt; chạy một vòng chia điểm như cũ; cộng $\delta/n$ vào mọi trang.
- *Giải được vì:* tổng điểm luôn bằng 1 (`s03-03`, hình có nhãn "tổng 1" ở mọi lớp).
- *Khác (2):* chỉ thêm dòng *bù*.
- *Giới hạn:* bẫy C không có nút cụt nên phép bù không làm gì (`s03-05`).
- Kể lại được đầy đủ.

**(4) Bước dịch chuyển, PageRank (`s03-06` … `s03-13`)**
- *Ý tưởng:* với xác suất $\beta$ người lướt đi như phép bù; với xác suất $1-\beta$ người lướt nhảy tới một trang bất kỳ.
- *Bước (MỘT-VÒNG-DỊCH-CHUYỂN):* tính tổng nút cụt; chia điểm; tính phần chung $c$; điểm mới bằng $\beta$ nhân phần chia điểm cộng $c$.
- *Giải được vì:* mỗi trang luôn giữ ít nhất $(1-\beta)/n$, nên bẫy không hút hết điểm. Định lý co cho đúng một điểm cố định và sai số giảm theo $\beta^t$; 86 hoặc 118 vòng là đủ.
- *Khác (3):* sửa được cả bẫy và chu kỳ, và có số vòng biết trước.
- **Chưa rút ra được từ trang chiếu (`s03-06`, `s03-10`):**
  - vì sao dịch chuyển chữa được **dao động** của đồ thị đường. `s03-06` chỉ nói "không kẹt trong bẫy"; `s03-10` chỉ cho $r^1$ và $r^*$, không có bằng chứng nào trên trang rằng dãy thôi dao động;
  - ở `s03-13`, "chạy thật 21 vòng" không nói chạy trên đồ thị nào.

**(5) Một vòng MapReduce (`s04-03` … `s04-10`)**
- *Ý tưởng:* như nhân ma trận–véc-tơ ở Bài 02, nhưng đọc bản ghi (nguồn, bậc, đích), và Reduce áp $\beta z+c$.
- *Bước:* Map đọc bản ghi của trang $j$, phát $(j,0)$ rồi phát $(i,r_j/d_j)$ cho mỗi đích; Combine cộng các cặp cùng khóa trong một tác vụ; Reduce cộng rồi áp hàm hoàn tất.
- *Giải được vì:* ma trận thưa ($10^{-8}$ ô khác 0) chỉ cần $4(n+m)$ byte; cặp khởi tạo bảo đảm trang không có liên kết vào vẫn có điểm $c$.
- *Khác (4):* cùng phép toán $F$, nhưng phân tán trên cụm máy và đo bằng byte.
- *Giới hạn:* mỗi tác vụ phải giữ cả $r$, tức $8\cdot10^9$ byte.
- **Chưa rút ra được từ trang chiếu:**
  - (`s04-09`) vì sao Combine làm bộ nhớ tác vụ tăng từ $8n$ lên $16n$;
  - (`s04-10`) "dải dọc" là gì và vì sao nó gây đọc ghi lặp. Trang nhắc thuật toán của Bài 02 mà không nhắc lại nó, và hình `bo-nho-tac-vu-slide.svg` chỉ có ba thanh bộ nhớ.

**(6) Chia $k^2$ khối (`s05-01` … `s05-05`)**
- *Ý tưởng:* chia cả trang nguồn lẫn trang đích thành $k$ đoạn; tác vụ của khối $M_{ab}$ chỉ giữ đoạn $r_b$ và các tổng của đoạn đích $V_a$.
- *Bước:* mỗi khối một tác vụ Map; khối chéo phát cặp khởi tạo; bản ghi ghi bậc toàn đồ thị; phần còn lại như (5).
- *Giải được vì:* bộ nhớ chia $k$; với $k=5$, $3{,}3\cdot10^9\le B_{\max}$.
- *Khác (5):* $k^2$ tác vụ; mỗi trang nhận tới $k$ tổng bộ phận, nên $H$ tới $12kn$.
- **Chưa rút ra được từ trang chiếu (`s05-04`):** $R$, $W$, $P$, $w_{\max}$, $c_e$ chưa được định nghĩa trên trang. Sinh viên không giải thích được dòng $T_{\text{map}}=3c_e$.

**(7) Một tác vụ cho mỗi hàng khối (`s05-06` … `s05-10`)**
- *Ý tưởng:* một tác vụ giữ các tổng $z_a$ suốt thời gian chạy và đọc lần lượt $r_1,M_{a1}$ đến $r_k,M_{ak}$.
- *Bước:* đặt $z=0$; với mỗi $b$, đọc đoạn $r_b$ rồi cộng các phần từ khối $M_{ab}$; cuối cùng phát $\beta z_i+c$.
- *Giải được vì:* các tổng bộ phận được gộp ngay trong tác vụ, nên $H=12n$ (48 so với 96 trên bốn trang).
- *Khác (6):* $k$ tác vụ thay cho $k^2$, nên kém song song hơn ($4c_e$ so với $3c_e$).
- Kể lại được, nhờ bảng `s05-08`.

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $z_i=\sum_{j\to i}r_j/d_j$ (`s01-09`) | Mỗi nguồn trỏ tới $i$ gửi điểm của nó chia cho số đích của nó; $i$ cộng các phần đó. | Đủ. |
| $(M_0)_{ij}=1/d_j$, $r^{t+1}=M_0r^t$ (`s02-01`, `s02-04`) | Cột $j$ ghi cách $j$ chia điểm; nhân ma trận với $r$ là một vòng chia điểm. | Đủ. |
| $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$ (`s02-04`) | Tổng độ đổi của mọi trang sau một vòng; dưới $\tau$ thì dừng. | Đủ. |
| $\bar Mr=M_0r+\delta u$ (`s03-01`) | Phần theo liên kết cộng phần điểm nút cụt chia đều. | Đủ. |
| $F(r)_i$ ba phần (`s03-07`) | Phần theo liên kết nhân $\beta$, cộng phần bù nhân $\beta$, cộng phần dịch chuyển. | Đủ; hình cột chồng tốt. |
| $\lVert r^t-r^*\rVert_1\le\beta^t\lVert r^0-r^*\rVert_1\le2\beta^t$ (`s03-11`) | Mỗi vòng sai số co lại ít nhất $\beta$ lần. | **Chưa rút ra được:** số 2 đến từ đâu (hai phân phối cách nhau tối đa 2 theo chuẩn $\ell_1$). |
| $\lVert r^{t+1}-r^*\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s03-13`) | Độ thay đổi đo được khi chạy cho một cận sai số. | **Chưa rút ra được:** vì sao hệ số là $\beta/(1-\beta)$. Trang không có dòng Trực quan (phần còn lại là chuỗi hình học $\beta+\beta^2+\dots$). |
| $S_{\text{dense}}=8n^2$, $S_{\text{adj}}=4(n+m)$ (`s04-02`) | Ma trận đặc lưu mọi ô; danh sách lưu mỗi trang một mã và một bậc, mỗi cạnh một mã. | Đủ. |
| $I=S_{\text{adj}}+8nP_{\text{Map}}$, $H=12q$ (`s04-09`) | Đọc danh sách một lần cộng việc mỗi tác vụ đọc cả $r$; mỗi cặp tới Reduce tốn 12 byte. | **Chưa rút ra được:** vì sao Combine nhân đôi bộ nhớ tác vụ. |
| $z_a=\sum_bM_{ab}r_b$ (`s05-01`) | Tổng tới đoạn đích $a$ là tổng phần đóng góp của mọi khối trong hàng $a$. | Đủ (hình lưới). |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (`s05-04`) | Một đoạn $r$ và các tổng của đoạn đích, cộng bộ đệm. | Đủ. |
| $S_{\text{blocks}}=8R+4m$, $I=S_{\text{blocks}}+8kn$, $T_{\text{map}}\ge\max(W/P,w_{\max})$ (`s05-04`) | — | **Chưa rút ra được:** $R$, $W$, $P$, $w_{\max}$ chưa định nghĩa trên trang. |

---

## 2. Nhận xét mạch truyện cả bài

### 2.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 → 4 → 5 → 6 → 7 đúng logic của ghi chú: cột "xếp hạng" là mạch 2 → 3, cột "tính một vòng" là mạch 4 → 5, và một vòng $F$ nối mạch 3 với mạch 4. Đặt mạch 3 trước mạch 4 là đúng, vì mạch 4 tính $F$ chứ không tính $M_0r$.

Sơ đồ hai cột của ghi chú (`note-cau-truc-bai-03.svg`) **không lên deck**. Đây là hình giúp sinh viên thấy cả bài nhiều nhất, và `s01-04` hiện chỉ là danh sách chữ.

### 2.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi | Đầu ra trên mặt trang | Nhận xét |
|---|---|---|---|
| 1 | điểm lấy từ liên kết thế nào | quy tắc chia điểm; $8\cdot10^{18}$ byte | Rõ. Thiếu câu mở sang mạch 2 trên mặt trang (xem 2.3). Đầu ra của bài toán 2 (`s01-10`) là $z$ "rồi điểm mới", nhưng "điểm mới" chưa được định nghĩa ở thời điểm đó. |
| 2 | lặp có cho phân phối không đổi không | hội tụ trên bốn trang; hỏng trên ba đồ thị | Rõ. Thiếu điều kiện đủ để hội tụ (ghi chú §2.4 có: liên thông mạnh, không nút cụt, ƯCLN độ dài chu trình bằng 1). |
| 3 | sửa thế nào để hội tụ trên mọi đồ thị | $F$, định lý co, 86 và 118 vòng | Rõ. Bằng chứng "hết dao động" chưa có trên trang. |
| 4 | một vòng $F$ chạy bằng MapReduce thế nào | listing, $I$, $H$, giới hạn $16n>B_{\max}$ | **Mâu thuẫn khung:** `s01-11` đã kết luận "hai véc-tơ vẫn quá một máy thường", vậy mà mạch 4 giả thiết mỗi tác vụ giữ cả $r$. Sinh viên sẽ hỏi "giải bài toán đã biết là không giải được để làm gì?". Cần nói rõ mạch 4 làm đúng một vòng khi $r$ vừa bộ nhớ, còn mạch 5 bỏ giả thiết đó. |
| 5 | chia việc để mỗi tác vụ chỉ giữ một phần véc-tơ | $k=5$, $H=1{,}2\cdot10^{10}$ | Rõ. `s05-10` so ba cách tốt. |
| 6 | trả lời câu hỏi trung tâm | ba dòng ở `s06-03` | Trả lời về véc-tơ, nhưng câu hỏi lại nói về ma trận (xem 1.1). |

### 2.3 Liên kết giữa các mạch: có trên mặt trang không?

- **1 → 2: không có.** "Vòng hai cho A $5/16$" chỉ có ở storyboard chung. `s01-12` kết bằng "một vòng là phép nhân ma trận–véc-tơ", không mở câu hỏi "lặp tới đâu".
- **2 → 3: có** (`s02-11` "Kết luận", lời dẫn `s03-00`).
- **3 → 4: không có.** `s03-13` kết về hội tụ. Ý "118 vòng × $10^{10}$ cạnh, hai véc-tơ $1{,}6\cdot10^{10}$ byte trên một máy" không xuất hiện ở cuối mạch 3 hay đầu mạch 4.
- **4 → 5: có** (`s04-10`).
- **5 → 6: có** (`s05-10`).

---

## 3. Kiểm trình tự NT-DSFA-14 (mọi chỗ lệch)

### Mạch 1 (bài toán → ví dụ → ứng dụng)

1. **`s01-12` (ứng dụng):** cột "Dùng gì" nêu tham số (`alpha`, `dampingFactor`, `resetProb`), mà $\beta$ chưa được định nghĩa (tới `s03-07` mới có). Sinh viên đọc bảng không hiểu. Bảng **không nói vai trò của thuật toán trong hệ thống**, dù ghi chú §1.1 có: máy tìm kiếm lọc các trang chứa từ truy vấn, rồi PageRank là một thành phần của điểm, bên cạnh độ khớp từ. Hàng "MMDS §5.2" là sách, không phải hệ thống thật.
2. **`s01-06`:** thiếu động lực "thư rác theo từ" (ghi chú §1.1), tức lý do dùng liên kết thay cho nội dung. Bước "bài toán" chưa nêu vì sao bài toán tồn tại.
3. **`s01-10`:** phần giới hạn "$B_{\max}<16n$" của ghi chú §1.2 bị bỏ. Ràng buộc chính của bài toán 2 tới `s04-10` mới xuất hiện ("Giả sử …").

### Mạch 2 (thuật toán chính, vòng đầy đủ)

4. **Tính chất có chứng minh (`s02-02`):** Mệnh đề 03.4(c) không có dòng lý do. Một dòng "đổi thứ tự tổng, mỗi cột tổng 1" là đủ, và cũng là chỗ sinh viên cần cho câu hỏi `s02-10`.
5. **Vị trí `s02-03`:** định nghĩa nút cụt và bẫy đứng trước ý tưởng nhưng tới `s02-10` mới dùng, cách bảy trang. Theo trình tự, đây là phần "đánh giá: giới hạn".
6. **Đánh giá: tốt nhất, xấu nhất, trung bình (`s02-09`):** không nói chi phí một vòng là $2n+m$ trong mọi trường hợp. Không nói số vòng: trên bốn trang thì $\lVert r^t-r^*\rVert_1=2^{-t}/6$ (ghi chú §2.4); trường hợp xấu nhất thì không hội tụ (đồ thị đường).
7. **Cài đặt (`s02-07`):** hàng "NetworkX báo lỗi sau `max_iter`" lặp lại phần ứng dụng ngoài mạch 1. Nên thay bằng một lưu ý cài đặt thuần, ví dụ kiểm tổng bằng 1 sau mỗi vòng để phát hiện rò.

### Mạch 3 (hai cải tiến, theo quy tắc chỉ đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp)

8. **Vòng của cải tiến 1 dài hơn vòng rút gọn:** `s03-03` (chạy tay) và `s03-04`/`s03-05` (đánh giá, câu hỏi) vượt khuôn rút gọn. Storyboard viện dẫn NT-DSFA-14 bước 6 và tiền lệ Bài 13. Đó là ngoại lệ có chủ ý, nhưng cần ghi thành ngoại lệ ở mục 12.
9. **Cải tiến 2 đi gần đủ vòng** (`s03-06` … `s03-13`: ý tưởng, định nghĩa, mã giả, chạy tay, ba đồ thị, định lý, chứng minh, hệ quả). Nội dung thì hợp lý, vì PageRank có dịch chuyển mới là đáp án thật của bài toán 1. Nhưng nó lệch quy tắc "cải tiến đi vòng rút gọn". Cần ghi rõ ở mục 0 điểm 3 rằng cải tiến 2 được đánh giá đầy đủ vì nó là kết quả cuối của bài toán 1.
10. **Mã giả "hàm con có tên, gọi lại" (`s03-02`, `s03-08`):** PAGERANK viết "LẶP-LŨY-THỪA(G, τ, K), bước chia điểm gọi MỘT-VÒNG-DỊCH-CHUYỂN". Đây là sửa thân hàm bằng lời, không phải một lời gọi.
11. **Thiếu bài tập cuối mạch:** Bài tập 03.2 chỉ có ở bảng "Bài tập về nhà".
12. **Chứng minh (`s03-12`):** định lý khẳng định $r^*$ là phân phối, nhưng ý tưởng chứng minh chỉ cho tổng bằng 1. Chưa có $r^*\ge0$. Bổ sung: $r^*=(1-\beta)\sum_k\beta^k\bar M^ku\ge0$, hoặc "giới hạn của dãy không âm".

### Mạch 4 (thuật toán chính, vòng đầy đủ)

13. **Ý tưởng (`s04-03`):** ý tưởng chỉ là bảng so sánh với TL 02.27, không có hình. Trang hình luồng đã bị bỏ (mục 12). Sinh viên chưa thấy cặp đi từ đâu tới đâu cho tới `s04-05`.
14. **Bất biến:** `s04-08` dùng ba bước tính đúng theo nhãn, chấp nhận được. Riêng hàng "gộp" chỉ viện dẫn Mệnh đề 02.21 mà không nói lại điều kiện bằng lời.
15. **Tốt nhất, xấu nhất (`s04-09`):** có khoảng $12n\le H\le12(n+m)$ qua $q$, nhưng không gọi tên khi nào đạt mỗi đầu, ví dụ phân hoạch tốt so với mỗi tác vụ một bản ghi.
16. **Thiếu bài tập cuối mạch:** storyboard dồn sang recitation và bài về nhà.

### Mạch 5 (hai cải tiến)

17. **Vòng dài hơn rút gọn:** `s05-03` và `s05-08` (chạy tay) cùng `s05-04` và `s05-09` (đánh giá đầy đủ) vượt khuôn rút gọn. `s05-03` mang câu hỏi của mạch nên hợp lý. `s05-08` mang số trả giá $4c_e$ so với $3c_e$, nên cũng có ích, nhưng cần ghi thành ngoại lệ.
18. **Chạy tay không có hình hiện dần (`s05-03`, `s05-08`):** quy tắc yêu cầu số liệu **và hình** hiện dần theo lượt bấm. Hai trang này chỉ có bảng. Ngoài ra `s02-06`, `s03-03` và `s04-06` đều ghi "nếu vượt thì bỏ hình", nghĩa là chạy tay có nguy cơ mất hình.
19. **Mã giả (`s05-02`):** "như MỘT-VÒNG-MAPREDUCE, với $k^2$ tác vụ Map" là văn xuôi. Hàm MAP trong MỘT-VÒNG-MAPREDUCE đang được viết cứng, không có tham số để truyền MAP-KHỐI. Ở `s05-07`, thân vòng lặp theo hàng khối viết thẳng trong hàm, không thành hàm con có tên.
20. **Bất biến của hàng khối (`s05-09`):** thiếu, trong khi đó chính là lý do thuật toán đúng: "sau khi đọc $b$ đoạn, $z_i$ bằng tổng phần từ $M_{a1},\ldots,M_{ab}$".
21. **`s05-04`:** dòng $T_{\text{map}}$ dùng ký hiệu chưa định nghĩa (xem 1.3).

### Mạch 6

22. **`s06-04`, `s06-05`:** bài tổng hợp có lời giải đầy đủ trong khoảng 2 phút (mạch 6 có 8 phút cho 8 trang) là không thực tế. Kế hoạch gốc đặt bài này ở recitation.
23. **`s06-02`:** bảng thuật toán thiếu hàng "$k^2$ khối", không khớp so sánh ba cách ở `s05-10`.

---

## 4. Đề xuất, xếp theo mức ưu tiên

### Ưu tiên 1: những chỗ sinh viên chưa kể lại được

**Đ1. `s02-04`: nói vì sao cần điểm cố định.** Thêm dòng "**Trực quan.** $r^*_i$ là tỉ lệ thời gian người lướt ở trang $i$ về lâu dài; $r^*=M_0r^*$ nghĩa là điểm mỗi trang bằng phần nó nhận từ các trang trỏ tới, đúng câu ở bìa." Để giữ trần 30, bỏ dòng "Lặp tới khi $\Delta_t\le\tau$", vì listing `s02-05` đã có bước *dừng*. Bổ sung hình `nguoi-luot-slide.svg`: dưới dải cột $r^t$ thêm cột thứ ba "về lâu dài" cao $(1/3,2/9,2/9,2/9)$, nhãn "r*".

**Đ2. `s02-11`: làm dao động thấy được, và nêu điều kiện hội tụ.** Đổi `ba-do-thi-hong-ket-qua-slide.svg` thành ba ô hình nhỏ cùng thang, mỗi ô có bốn nhóm cột $t=0..3$:
- C cụt: cột thấp dần, nhãn tổng "1 → 3/4 → 13/24 → 19/48";
- bẫy C: cột C cao dần tới "205/288";
- đường ba trang: hai trạng thái luân phiên $(1/3,1/3,1/3)$ và $(1/6,2/3,1/6)$, nhãn "lặp lại".

Thêm vào dòng Kết luận: "đủ để hội tụ: liên thông mạnh, không nút cụt, không chu kỳ chẵn lẻ" (ghi chú §2.4, Blum và cộng sự). Nếu vượt trần, rút cột "Ba vòng" của bảng vì hình đã mang số.

**Đ3. `s03-10`: bằng chứng dịch chuyển chữa dao động.** Thay cột $r^1$ bằng cột "$\Delta_t$ ba vòng đầu", và đặt một hình "trước/sau" cùng bố cục Đ2. Với đồ thị đường, $\beta=4/5$, ba vòng đầu là $\Delta_0=8/15$, $\Delta_1=32/75$, … (giảm theo hệ số $4/5$), so với $2/3$ không đổi ở mạch 2. Các số này tôi đã tính tay: $r^1=(1/5,3/5,1/5)$, $r^2=(23/75,29/75,23/75)$. Người viết deck cần kiểm lại bằng `mot_vong_dich_chuyen`. Không thêm trang. Trang này đủ điều kiện tô màu nếu muốn, vì hình là biểu diễn thứ hai.

**Đ4. `s03-11`, `s03-13`: chú giải hai cận.**
- `s03-11`: đổi chú giải (2) thành "sai số ban đầu, ≤ 2 vì hai phân phối cách nhau tối đa 2".
- `s03-13`: thêm dòng "**Trực quan.** Các bước sau còn đổi tối đa $\Delta_t(\beta+\beta^2+\dots)$"; sửa "chạy thật 21 vòng" thành "bốn trang: chạy thật 21 vòng".
- `s03-13`: thêm câu nối sang mạch 4: "Một tỷ trang: 118 vòng, mỗi vòng $10^{10}$ cạnh, hai véc-tơ $1{,}6\cdot10^{10}$ byte." Để giữ trần 40, thay dòng Kết luận bằng câu này, vì "mọi đồ thị một điểm cố định" đã có ở `s03-11`.

**Đ5. `s04-09`, `s04-10`: cơ chế bộ nhớ.**
- `s04-09`: thêm vào hàng $B_{\text{task}}$ dòng chú "Combine giữ một tổng cho mỗi đích: thêm $8n$".
- `s04-10`: thay câu "Chia dải dọc…" bằng hình nhỏ ghép vào `bo-nho-tac-vu-slide.svg`. Hình gồm ma trận bốn trang, một dải cột (cột A, B) viền đậm, các mũi tên từ dải tới **mọi** hàng đích, nhãn "dải dọc: r nhỏ, tổng vẫn n". Câu chữ còn lại: "**Nhắc lại:** dải dọc (Bài 02) chỉ chia $r$, không chia các tổng."

**Đ6. `s05-04`: dọn ký hiệu.** Bỏ hàng $T_{\text{map}}$ khỏi bảng. Thay bằng câu dựa vào hình `luoi-khoi-slide.svg` (đã ghi số cạnh 2, 2, 3, 1): "Bốn máy: khối nặng nhất ($M_{21}$, 3 cạnh) quyết định thời gian, $3c_e$." Định nghĩa $R$ ngay trong bảng ("$R$: số bản ghi khối"). Phần cận tổng quát $\max(W/P,w_{\max})$ để ở ghi chú diễn giả.

**Đ7. `s01-05`, `s01-10`, `s04-04`: sửa khung bài toán 2.**
- `s01-05`: "… khi một máy không giữ nổi ma trận $n\times n$, và một tác vụ không giữ nổi cả véc-tơ điểm?"
- `s01-10`: thêm vào Mô hình "giả sử bộ nhớ một tác vụ nhỏ hơn hai véc-tơ ($16n$ byte)". Đổi Đầu ra thành "một vòng của quy tắc xếp hạng; mạch 3 thêm hai hằng số".
- `s04-04` hoặc `s04-03`: thêm "**Giả thiết:** mỗi tác vụ giữ cả $r$, đúng khi $n$ cỡ $10^8$; mạch 5 bỏ giả thiết này."

**Đ8. `s01-09`: câu nối sang mạch 2.** Thay dòng Trực quan "tổng vẫn bằng 1" (công thức đã đủ cho ý đó) bằng "Vòng hai cho A $5/16$: điểm còn đổi. Lặp tới đâu?"

### Ưu tiên 2: trình tự và mã giả

**Đ9. Mã giả có hàm con thật sự (`s02-05`, `s03-02`, `s03-08`, `s04-04`, `s05-02`, `s05-07`).**
- Viết LẶP-LŨY-THỪA($G$, $\tau$, $K$, VÒNG), dòng 3 là `r' ← VÒNG(G, r)`.
- PAGERANK($G$, $\beta$, $\tau$, $K$) chỉ có một dòng: `trả LẶP-LŨY-THỪA(G, τ, K, r ↦ MỘT-VÒNG-DỊCH-CHUYỂN(G, r, β))`.
- `s03-02` ghi "LẶP-LŨY-THỪA($G$, $\tau$, $K$, MỘT-VÒNG-BÙ)".
- Tương tự, MỘT-VÒNG-MAPREDUCE($L$, $r$, $\beta$, MAP); MỘT-VÒNG-THEO-KHỐI gọi nó với MAP-KHỐI.
- `s05-07` tách thân dòng 4–8 thành MAP-HÀNG-KHỐI($a$, …).

Mỗi listing vẫn dưới 14 dòng mỗi cột. Khi đó sinh viên thấy cả bốn cải tiến là "thay một hàm con".

**Đ10. Dời `s02-03` xuống ngay trước `s02-10`.** Thứ tự mới: `s02-01`, `s02-02`, `s02-04` … `s02-09`, `s02-03`, `s02-10`, `s02-11`, `s02-12`. Định nghĩa đứng sát chỗ dùng, và hình biến thể ở `s02-03` dẫn thẳng vào câu hỏi. Không đổi số trang.

**Đ11. `s02-02`:** thêm vào sau (c) dòng "vì $\sum_i(M_0r)_i=\sum_jr_j\sum_i(M_0)_{ij}$". Để giữ trần 40, chuyển dòng thuật ngữ "ngẫu nhiên theo cột / dưới ngẫu nhiên" sang `s03-04`, nơi khái niệm này được dùng ("$\bar M$ ngẫu nhiên theo cột").

**Đ12. `s02-09`:** thêm hàng "mọi trường hợp: $2n+m$ mỗi vòng; số vòng: bốn trang sai số $2^{-t}/6$, đồ thị đường không dừng". Để giữ trần 40, bỏ "$1{,}2\cdot10^{10}$ phép toán", con số này có lại ở `s03-13` (Đ4).

**Đ13. `s05-09`:** thêm "**Bất biến:** sau khi đọc $r_1,\ldots,r_b$, $z_i$ bằng tổng các phần từ $M_{a1},\ldots,M_{ab}$". Trang đang ở 40/50 nên còn chỗ.

**Đ14. Ứng dụng chỉ ở mạch 1 (`s01-12`, `s02-07`).**
- Đổi cột "Dùng gì" thành "Vai trò":
  - Google Search: "điểm không phụ thuộc truy vấn, cộng với độ khớp từ";
  - NetworkX, Neo4j: "tính PageRank trên một máy";
  - Spark GraphX: "mỗi vòng một lượt trên cụm".
- Bỏ tên tham số khỏi bảng. Thay hàng MMDS bằng ý "một lần tính trên web cần khoảng 50 phép nhân" gắn vào hàng Google.
- Ở `s03-07` thêm "thường chọn $\beta=0{,}85$", không nêu tên hệ thống.
- `s02-07`: thay hàng NetworkX bằng "kiểm tổng bằng 1 sau mỗi vòng: tổng giảm là dấu hiệu nút cụt".

### Ưu tiên 3: trực quan hóa

**Đ15. `s01-04`: bản đồ bài.** Thay danh sách chữ bằng hình hai cột (bản `-slide` của `note-cau-truc-bai-03.svg`):
- cột trái "Xếp hạng": ô "2. Lặp lũy thừa", mũi tên "hỏng: cụt, bẫy, chu kỳ", ô "3. Bù và dịch chuyển";
- cột phải "Tính trên cụm": ô "4. MapReduce", mũi tên "r quá lớn", ô "5. Chia khối";
- mũi tên ngang "một vòng F" từ ô 3 sang ô 4.

Mỗi ô là liên kết `#/N`. Dùng lại hình này, thu nhỏ và tô ô hiện tại, trên các trang tiêu đề `s02-00` … `s05-00`. Không thêm trang.

**Đ16. Chạy tay có hình hiện dần (`s05-03`, `s05-08`).**
- `s05-03`: bộ lớp `bon-khoi-run-0..4.svg` vẽ trên lưới $2\times2$ của `luoi-khoi-slide.svg`. Lớp $k$ tô viền đậm khối thứ $k$, mũi tên từ đoạn $r_b$ (cột) vào đoạn $z_a$ (hàng), nhãn cặp gửi, ví dụ "(A, 1/8)", "(B, 1/12)" cho $M_{11}$. Lớp cuối: ô "B: 1/12 + 1/8".
- `s05-08`: bộ lớp `hang-khoi-run-0..2.svg`, gồm hàng khối 1 viền đậm, "con trỏ" ở $M_{11}$ rồi ở $M_{12}$, ô $z_{\mathrm A}$ đổi "1/8 → 3/8" và $z_{\mathrm B}$ đổi "1/12 → 5/24".

Bảng của mỗi trang rút về cột "Gửi sau Combine" để giữ trần 30. Bỏ dòng "nếu vượt thì bỏ hình" ở `s02-06`, `s03-03`, `s04-06`: khi vượt thì rút chữ, không rút hình.

**Đ17. `s04-03`: hình luồng cho ý tưởng.** Một hình nhỏ gồm bản ghi "(A, 3, [B, C, D])", ba cặp "(B, 1/12)", "(C, 1/12)", "(D, 1/12)" và cặp đứt "(A, 0)" nhãn "khởi tạo", ô Combine "cộng", ô Reduce "βz + c". Để giữ trần 30, bảng so sánh rút còn hai hàng (bỏ hàng 1, chuyển vào hình bằng nhãn "bậc trong bản ghi").

### Cân đối trang (trần 72, hiện có 70)

| Thay đổi | Trang | Số trang |
|---|---|---|
| Chuyển Bài tập 03.12(b) (`s06-04`, `s06-05`) về recitation như kế hoạch gốc; recitation 11 → 13 (trần 14); bớt thời gian 03.7 từ 18 xuống 14 phút để có chỗ | `s06-04`, `s06-05` | −2 |
| Gộp `s03-04` và `s03-05` thành một trang ▶ "Bù trên biến thể bẫy C": chạy MỘT-VÒNG-BÙ ba vòng ($\delta=0$, C có $11/24$, $29/48$, $205/288$), câu hỏi trên mặt trang, lời giải ở fragment cuối, như mạch 4 và 5 | `s03-04`+`s03-05` | −1 |
| Thêm bài tập cuối mạch 3: đề 03.2 (đang ở bảng về nhà) | `s03-14` mới | +1 |
| Thêm bài tập cuối mạch 4: đề 03.9(d) (mục tiêu 6, đang chỉ ở bảng về nhà); recitation giữ 03.9(a)–(c) | `s04-11` mới | +1 |
| **Tổng** | | **70 − 3 + 2 = 69 ≤ 72** |

Mọi đề xuất khác (Đ1–Đ17) thay chữ hoặc hình trên trang có sẵn, không thêm trang. Mạch 6 còn 6 trang và khoảng 6 phút. Nếu cần chỗ cho Đ16, còn dư 3 trang so với trần.

---

## 5. Điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ từ mặt trang và hình dự kiến. Vì vậy ba tiêu chí bị chặn dưới 9: Ý đồ của mạch (`s01-05`, `s02-04`), Hiểu trực quan thuật toán (`s02-11`, `s03-06`/`s03-10`, `s04-09`, `s04-10`, `s05-04`) và Liên kết ví dụ–toán (`s03-11`, `s03-13`, `s04-09`, `s05-04`).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

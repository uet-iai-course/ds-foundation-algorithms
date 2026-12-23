# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `8954d7a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Tính trên đồ thị lớn: một vòng MapReduce", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc storyboard mạch 4, nhận xét trước, phần chung và §1.2, §4 của ghi chú, rồi đối chiếu các số. Báo cáo ở dưới.

---

# Nhận xét storyboard mạch 4, Bài 03: "Tính trên đồ thị lớn: một vòng MapReduce" (`s04-00` … `s04-11`), bản sau chỉnh sửa vòng 2

Mã trang viết gọn: `s04-xx` nghĩa là `lec03-s04-xx`.

## 1. Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và các hình dự kiến: `dung-luong-slide.svg`, `y-tuong-mapreduce-slide.svg`, `mapreduce-hai-tac-vu-run-0..5.svg`, `bo-nho-tac-vu-slide.svg`.*

### 1.1 Ý đồ

Web có một tỷ trang, mười tỷ cạnh, và PageRank cần tới 118 vòng. Phần này cho mỗi vòng chạy bằng một công việc MapReduce trên danh sách liên kết ra.

Mạch đi theo thứ tự sau:
1. cách lưu gọn và dung lượng (`s04-01`, `s04-02`);
2. ý tưởng so với nhân ma trận–véc-tơ của Bài 02, mã giả, chạy tay hai tác vụ (`s04-03` … `s04-06`);
3. các điểm dễ sai, tính đúng, chi phí;
4. kết thúc ở chỗ mỗi tác vụ phải giữ cả $r$ lẫn mảng tổng, vượt $B_{\max}$, nên phải chia tiếp (`s04-10`), rồi bài tập (`s04-11`).

Hai chỗ còn hổng:
- **Không rút ra được từ trang chiếu (`s04-00`, `s04-02`): vì sao phải chia việc cho nhiều máy.** Hình `s04-02` ghi "L: đọc dần" và "véc-tơ r: giữ trong bộ nhớ". Sinh viên đọc ra rằng một máy đọc dần $L$ và giữ $r$ là đủ, vậy MapReduce để làm gì? Lead chỉ khẳng định "mỗi vòng chạy bằng một công việc MapReduce".
- **Không rút ra được từ trang chiếu (`s04-00`, `s04-04`): mạch đi từ một giả thiết tạm.** Ở `s01-12` sinh viên đã thấy hai véc-tơ vượt vạch $B_{\max}$. Mạch 4 lại giả thiết "mỗi tác vụ giữ cả $r$" (`s04-04`) mà không nói đó là giả thiết tạm, sẽ bị bỏ ở `s04-10`. Câu hỏi của mạch ("một vòng $F$ chạy bằng một công việc MapReduce thế nào?") vẫn chưa có trên trang nào.

### 1.2 Từng phương pháp, thuật toán

**(a) Danh sách liên kết ra (`s04-01`, `s04-02`)**
- *Ý tưởng:* mỗi nguồn một bản ghi gồm bậc ra và các đích. Ô khác 0 của cột $j$ luôn bằng $1/d_j$, nên không cần lưu giá trị.
- *Làm gì:* từ bản ghi "A, 3, B C D", sinh viên dựng được cột A: một phần ba ở hàng B, C, D và 0 ở hàng A.
- *Vì sao giải được:* chỗ lưu tăng theo số trang cộng số cạnh, không theo bình phương số trang. Trên hình là $4{,}4\cdot10^{10}$ so với $8\cdot10^{18}$.
- *Khác ma trận đặc:* chỉ lưu đích, giá trị suy từ bậc.
- Nút cụt có bản ghi rỗng: sinh viên chỉ biết ý này ở `s04-07` ("giữ $(j,0,[\,])$; C cụt thiếu nó…"). Đủ để kể lại, dù đến muộn.

**(b) MỘT-VÒNG-MAPREDUCE (`s04-03` … `s04-06`)**
- *Ý tưởng:* chia điểm tại nguồn, cộng tại đích. Map phát (đích, phần điểm), Reduce cộng rồi áp "nhân β cộng c".
- *Từng bước:*
  1. Một lượt riêng tính tổng điểm của nút cụt rồi tính phần chung. Trên bốn trang không có nút cụt, nên $\delta=0$, $c=\tfrac1{20}$.
  2. Mỗi bản ghi phát một cặp 0 cho chính nguồn, và cho mỗi đích một cặp mang điểm nguồn chia bậc. Các nhãn "1/4 ÷ 3", "÷ 2", "÷ 1" cho thấy từng phần điểm ra từ đâu.
  3. Trong mỗi tác vụ, Combine cộng các cặp cùng khóa: 7 và 5 cặp còn 4 và 4.
  4. Các cặp cùng khóa từ hai tác vụ về một hộp Reduce (lớp *gom theo khóa*, mới). A nhận $\tfrac18$ và $\tfrac14$.
  5. Reduce cộng được $\tfrac38$, nhân $\tfrac45$ rồi cộng $\tfrac1{20}$, ra $\tfrac7{20}$. Tổng bốn trang bằng 1, trùng $r^1$ ở mạch 3.
- *Khác Thuật toán 02.27:* đọc bản ghi thay cho phần tử; Reduce áp hàm hoàn tất; cặp khởi tạo thay cho bước điền hàng vắng.
- Còn ba chỗ hổng:
  - **Không rút ra được (`s04-03`): vì sao $\delta$ phải tính trước công việc.** Nhãn hình "δ tính trước" cho biết *rằng*, không cho biết *vì sao*: Reduce của khóa A chỉ thấy các cặp của A, không thấy bản ghi nút cụt của trang khác.
  - **Không rút ra được (`s04-03`, `s04-08`): bỏ cặp khởi tạo thì hỏng ở đâu.** Nhãn "luôn tới Reduce" có, nhưng không trang nào nói Reduce chỉ được gọi cho khóa có cặp, và bốn trang đều có liên kết vào. Việc của sinh viên ở `s04-03` ("trang không có liên kết vào…") vì vậy không có chỗ dựa trên trang.
  - **Một phần (`s04-03`):** ba thẻ 0, 1/8, 1/4 vào Reduce A không ghi nguồn ("từ B", "từ C"). Sinh viên chỉ giải mã được ở `s04-05`. Thẻ cũng không ghi "chưa Combine", nên dễ lẫn với câu hỏi ở `s04-05`, nơi phương án (B) chính là danh sách này.

**(c) Combine (`s04-04`, `s04-05`, `s04-07`, `s04-09`)**
- Cộng sớm trong tác vụ để gửi ít cặp hơn (12 còn 8). Đúng vì tổng mỗi khóa không đổi (`s04-08`).
- Nếu Combine áp cả hàm hoàn tất thì A nhận $\tfrac25$, vì $c$ bị cộng hai lần. Cái giá là thêm mảng tổng, bộ nhớ từ $8n$ lên $16n$.
- Kể lại được, nhưng mảng tổng chỉ xuất hiện ở dòng "Trực quan." của `s04-09`. Mã giả không có thủ tục nào cho thấy nó.

**(d) Bậc toàn đồ thị (`s04-07`)**
- **Không rút ra được (`s04-07`): "bậc cục bộ: tổng $\tfrac65$".** Với một bản ghi cho mỗi nguồn, sinh viên không hình dung được bậc cục bộ sinh ra thế nào. Kịch bản (cạnh của A tách thành hai phần, bậc 2 và 1) không có trên trang. Quyết định #11 ghi "nguồn của tổng $\tfrac65$", nhưng mặt trang không có.

**(e) Giới hạn và dải dọc (`s04-10`)**
- Kể lại được nhờ hình trái. Tác vụ 1 là dải dọc cột A, B và chỉ cần nửa $r$, nhưng mảng tổng vẫn đủ bốn ô. Khi mảng tổng không vừa bộ nhớ thì phải đọc ghi lặp với đĩa.
- Một chỗ lệch logic nhỏ: trên hình, thanh "giữ r" $8\cdot10^9$ đã vượt $B_{\max}$, và riêng mảng tổng cũng là $8n$. Vậy điều kiện đúng là "mảng tổng $8n>B_{\max}$", không phải "$16n>B_{\max}$" (xem §3).

### 1.3 Từng công thức

| Công thức | Kể lại từ mặt trang |
|---|---|
| $S_{\text{dense}}=8n^2$ | $n^2$ ô, mỗi ô 8 byte. Được. |
| $S_{\text{adj}}=4(n+m)$ | (1) mỗi bản ghi một bậc, mã nguồn suy từ thứ tự; (2) mỗi cạnh một mã đích. Bốn trang: 48 byte. Được. |
| $c=((1-\beta)+\beta\delta)/n$ (`s04-04` dòng 2) | **Một phần.** Nhãn "▷ phần chung" nối được với `s03-07`, và `s04-05` cho $c=\tfrac1{20}$ khi $\delta=0$. Mạch 4 không nói $(1-\beta)/n$ là phần dịch chuyển và $\beta\delta/n$ là phần bù; sinh viên phải nhớ lại mạch 3. Chấp nhận được. |
| $\phi(z)=\beta z+c$ | $z$ là tổng phần điểm tới; nhân β cho phần đi theo liên kết rồi cộng phần chung. Được (hình `s04-03`, bảng `s04-06`). |
| Bất biến "tổng khóa $i$ trên mọi tác vụ $=(M_0r)_i$" | Được, có số ở khóa D ($\tfrac1{12}+\tfrac18=\tfrac5{24}$). Vai trò của số 0 (cặp khởi tạo) trong chứng minh thì chưa (1.2 b). |
| $I=S_{\text{adj}}+8nP_{\text{Map}}$ | Đọc $L$ một lần, mỗi tác vụ đọc cả $r$. Hai tác vụ: 112. Được. |
| $H=12(n+m)$ / $12q$, $n\le q\le n+m$ | $n+m$ khớp "12 cặp" ở `s04-06`; cận của $q$ khớp 48, 96, 144. **Thiếu:** 12 byte vì sao (khóa 4 + giá trị 8); sinh viên phải tự ghép với dòng Mô hình của `s04-02`. |
| $B_{\text{task}}$: $8n$ / $16n$ | $r$, rồi thêm mảng tổng. Được. |
| "$c=\tfrac1{20}$ thay $\tfrac1{10}$" (`s04-07`) | Kiểm được từ dòng 2 của listing với C cụt, $\delta=\tfrac14$. Được. |
| "tổng $\tfrac65$" (`s04-07`) | **Không rút ra được từ trang chiếu.** |

## 2. Đối chiếu với nhận xét trước

| # | Đề xuất trước | Trang | Tình trạng | Đánh giá |
|---|---|---|---|---|
| 1 | Lead thành câu hỏi, nêu vì sao cần cụm máy | `s04-00` | **Chưa làm** | Lead giữ nguyên, không ghi lý do từ chối. Đây vẫn là gốc của khoảng trống ở 1.1. |
| 2–3 | "Ô khác 0 bằng $1/d_j$"; bỏ câu $10^{-8}$ | `s04-01` | Tốt | |
| 4 | Kịch bản C cụt cho hậu quả thiếu bản ghi nút cụt | `s04-07` | **Tốt** | "C cụt thiếu nó: $c=\tfrac1{20}$ thay $\tfrac1{10}$" đúng số và kiểm được. |
| 5 | Chú giải $S_{\text{adj}}$ | `s04-02` | Tốt | |
| 6 | Thanh thứ ba "véc-tơ r" | `s04-02` | **Làm, nhưng sinh lỗi mới** | Nhãn "giữ trong bộ nhớ" trên thanh $8\cdot10^9$ mâu thuẫn với vạch $B_{\max}=4\cdot10^9$ mà sinh viên đã thấy ở `s01-12` (§3). |
| 7 | "Chia tại nguồn, cộng tại đích" | `s04-03` | **Tốt** | Thành nhãn hình, đúng ý. |
| 8 | Thẻ vào Reduce A | `s04-03` | **Phần lớn** | Có ba thẻ 0, 1/8, 1/4. Thiếu "từ B", "từ C" và "chưa Combine". |
| 10 | Khác biệt "$\delta$ tính trước" | `s04-03` | **Một phần** | Thành nhãn hình (hợp lý vì trần 30), nhưng chỉ nói *rằng*, không nói *vì sao*. |
| 11 | Thủ tục COMBINE-CỘNG có tên | `s04-04` | **Chưa làm, không ghi lý do** | Vẫn lệch "hàm con có tên". Mục 0 điểm 4 và bảng mục 4 vẫn liệt kê `combine_cong` cho `s04-04`. |
| 12 | Câu hỏi một đáp án | `s04-05` | Tốt | Bốn phương án là bốn lỗi khác nhau: không Combine, gộp xuyên tác vụ, cộng $c$ sớm. |
| 13 | Lý do $\delta=0$ | `s04-05` | **Tốt** | Nhãn "không nút cụt". |
| 14 | Nhãn phép chia đủ bốn nguồn | `s04-05` | **Tốt** | "÷ 1" của C giải thích được $\tfrac14$ của đáp án. |
| 15 | Lớp hình "gom theo khóa" | `s04-06` | **Làm, kèm lỗi mới** | Lớp 4 đúng ý. Lớp 5 (thêm ngoài đề xuất) lộ điểm của D trước khi sinh viên tự tính, và lặp đúng nội dung bảng (§3). |
| 17 | Kịch bản cho hai hậu quả có số | `s04-07` | **Một nửa** | C cụt có. Tổng $\tfrac65$ vẫn không có kịch bản, dù cột Quyết định ghi đã thêm. |
| 17b | Việc: điểm B khi Combine áp $\phi$ | `s04-07` | Tốt | $\tfrac7{60}+\tfrac3{20}=\tfrac4{15}$, đúng. |
| 19–20 | Bất biến; "$\delta$ đọc mọi bản ghi bậc 0"; việc kiểm khóa D | `s04-08` | **Tốt** | Ba hàng giờ là ba bước của chứng minh. |
| 21 | 96 của lần chạy tay | `s04-09` | **Tốt** | |
| 22 | 12 = 4 + 8; trường hợp trung bình | `s04-09` | **Một phần** | Trung bình ghi ở ghi chú diễn giả (sinh viên không thấy). 12 = 4 + 8 chưa làm. |
| 23 | Kết luận khớp Nhắc lại; nhãn dải dọc, đọc ghi lặp; tách $H$ | `s04-10` | **Tốt** | Thay đổi tốt nhất của vòng này. Còn điều kiện $16n$ hay $8n$ (§3). |
| 24 | Trang bài tập cuối mạch | `s04-11` | **Làm** | Bước 10 đã đạt. Đề chép nguyên câu ghi chú (rủi ro NOTECOPY); ý "vì sao Combine không gộp được" có trong việc của sinh viên nhưng không có trên trang. |

## 3. Vấn đề và đề xuất theo trang

Thứ tự ưu tiên: chỗ "không rút ra được", rồi lỗi mới do sửa, rồi trực quan. Mọi đề xuất sửa trong trang, không thêm trang.

### `s04-00`: lead thành câu hỏi, nói rõ giả thiết tạm (đề xuất #1, chưa làm)
- Thay lead bằng: "Mười tỷ cạnh, tới một trăm mười tám vòng: chia mỗi vòng cho nhiều máy thế nào, nếu mỗi máy giữ được véc-tơ điểm?" (khoảng 25 âm tiết, số viết bằng chữ, không công thức).
- Câu này làm ba việc: đặt câu hỏi của mạch lên trang; nói lý do cần nhiều máy (khối lượng cạnh nhân số vòng); báo trước giả thiết mà `s04-10` sẽ bỏ. Sinh viên khi đó kể được ý đồ "trước hết chia cạnh, tạm giữ cả $r$; cuối mạch thấy giả thiết đó vỡ".
- Nếu tác giả giữ lead cũ, ghi lý do ở mục 12.

### `s04-02`: sửa nhãn để không mâu thuẫn với `s01-12`
- Thanh "véc-tơ r" $8\cdot10^9$: đổi "giữ trong bộ nhớ" thành **"giả thiết: giữ cả r"** (5 âm tiết). Sinh viên đã thấy vạch $B_{\max}$ ở `s01-12`; chữ "giả thiết" báo rằng đây là điều `s04-10` sẽ xét lại.
- Thanh "danh sách": đổi "L: đọc dần" thành **"L: chia, đọc dần"** (4 âm tiết). Thêm chữ "chia" để hình không gợi ý một máy là đủ.
- Không đổi chữ trên mặt trang (28/30).

### `s04-03`: cho thấy vì sao $\delta$ tính trước; bảng không để ô trống
- **Hình `y-tuong-mapreduce-slide.svg`:**
  - Thay nhãn "δ tính trước" bằng một hộp nhỏ góc trên trái, đứng trước phía Map, nhãn **"lượt trước Map"**. Trong hộp ghi "δ = 0 → c = 1/20", mũi tên nối tới ô "+ 1/20" của Reduce.
  - Trên ô Reduce khóa A thêm nhãn **"chỉ thấy khóa A"** (4 âm tiết). Hai nhãn này đủ để sinh viên tự nói: Reduce A không thấy nút cụt của trang khác, nên $\delta$ phải có trước.
  - Ba thẻ vào Reduce A ghi nguồn: "0" viền đứt, **"1/8 · từ B"**, **"1/4 · từ C"**. Đầu ô ghi **"chưa Combine"**, để sau này sinh viên hiểu vì sao phương án (B) của `s04-05` sai.
- **Bảng:** hàng 1 có ô "Lý do" trống, trông như chưa viết xong, và làm mất mối nối với `s04-01`. Điền **"giá trị từ $d_j$"** (+4). Bù chữ để giữ 29/30:
  - tiêu đề cột "Một vòng PageRank" thành "PageRank" (−2);
  - hàng 3 "nhận phần chung $c$" thành "nhận $c$" (−2).

### `s04-04`: đặt tên Combine (đề xuất #11, lần hai)
- Cột phải thêm (11 dòng ≤ 14, mỗi dòng ≤ 40 ký tự):
  ```
  COMBINE-CỘNG(cặp)
  1 mỗi (i, x): cộng x vào tổng[i]  ▷ gộp
  2 phát mọi (i, tổng[i])
  ```
  Dòng 5 cột trái đổi thành "Combine: COMBINE-CỘNG".
- Lợi ích:
  - đạt "hàm con có tên" của NT-DSFA-14;
  - trùng `combine_cong` của gói mã;
  - mảng tổng lộ ra trong mã giả, nên $16n$ ở `s04-09` và mảng tổng bốn ô ở `s04-10` có chỗ dựa.
- Thuật toán 03.21 của ghi chú không đặt tên Combine, nên ghi ở mục 12: "tên lấy từ hàm `combine_cong` (§4.3)". Nếu giữ nguyên listing, cũng phải ghi lý do ở mục 12 và bỏ `combine_cong` khỏi hàng `s04-04` của bảng mục 4.

### `s04-06`: bỏ (hay tách) lớp 5; sửa mô tả fragment 0
- **Lớp 5 "hoàn tất"** cho cả bốn hộp hiện cùng hàng A (fragment 1). Kết quả:
  - điểm $\tfrac{13}{60}$ của D lộ ra trước khi sinh viên làm việc "tính điểm D từ $[\tfrac5{24},0]$";
  - hình và bảng mang cùng một chuỗi số (trái ý NT30), trên một trang vốn chật (hình nhỏ, bảng bốn hàng, hai dòng).
- Đề xuất: **bỏ lớp 5**. Hình chỉ lo đường đi của cặp (lớp 4: mỗi hộp Reduce ghi danh sách $L_i$, hộp A viền đậm "khóa A: 2 cặp"); bảng lo phép tính. Nếu muốn giữ, tách lớp 5 thành bốn lớp con, mỗi lớp đi cùng hàng bảng của khóa đó.
- Fragment 0 ghi "lớp 4 (gom theo khóa, cột $L_i$)". Hàng bảng là `<tr class="fragment">`, nên cột $L_i$ không thể hiện trước hàng của nó. Sửa thành "fragment 0: lớp 4 (danh sách $L_i$ trên hình)".

### `s04-07`: kịch bản cho tổng $\tfrac65$
- Hàng "bậc ra": "toàn đồ thị; bậc cục bộ (A tách 2 và 1): tổng $\tfrac65$". Trong ô bảng chỉ tính từ có chữ cái, nên chỉ thêm "A", "tách", "và" (+3) → 41/40.
- Bù một chữ: hàng 4 "một công việc, ghi $r$ ra tệp" thành "một công việc, ghi $r$" (−2) → 39/40.
- Kiểm số: A chia $\tfrac14$ cho bậc 2 và bậc 1 thì phát $\tfrac18+\tfrac18+\tfrac14=\tfrac12$. Tổng $z$ thành $\tfrac54$, và $\tfrac45\cdot\tfrac54+4\cdot\tfrac1{20}=\tfrac65$. Đúng.
- Ghi chú diễn giả nói thêm: bậc cục bộ xuất hiện khi chia cạnh của một nguồn ra nhiều phần, như các khối của mạch 5. Câu này mở đường cho "bậc toàn cục trong bản ghi khối".

### `s04-08`: hình bất biến, không thêm chữ
Trang ở 50/50 nên không thêm chữ. Đề xuất hình mới `bat-bien-slide.svg`, nửa phải trang (nhãn ≤ 5 âm tiết nên không tính số đếm), làm biểu diễn thứ hai của bảng:
- **Ba cột** trùng ba hàng bảng: "phát cặp", "gộp", "Reduce".
- **Hàng khóa A:**
  - cột 1: thẻ "0", "1/8" (tác vụ 1) và "1/4" (tác vụ 2);
  - cột 2: "1/8" | "1/4";
  - cột 3: "3/8".
  - Một dải ngang chạy suốt ba cột ghi **"tổng giữ 3/8"**.
- **Hàng mờ "trang X: không ai trỏ"**:
  - cả ba cột chỉ có thẻ "(X, 0)" viền đứt, rồi "vẫn nhận c";
  - nhánh gạch chéo "bỏ (X, 0)" → "không gọi Reduce".
- Hàng này trả lời câu tự kiểm tra 1 của ghi chú (bước nào của chứng minh dùng cặp khởi tạo) và cho việc ở `s04-03` một chỗ dựa. Việc của sinh viên vẫn là khóa D, nên hình không lộ đáp án.
- Danh mục hình mục 5 tăng một (33 → 34); không thêm trang.

### `s04-09`: tách 12 byte; ghi nhận trường hợp trung bình
- Dòng Mô hình: "cặp 12 byte" thành **"cặp: khóa 4, giá trị 8 byte"** (+4 → 60/60). Sinh viên kể được 12 từ đâu, khớp mô hình byte của `s04-02`.
- Trường hợp trung bình: chỉ có ở ghi chú diễn giả, mà ghi chú cũng không phân tích. Hoặc ghi rõ ở mục 12 là lệch bước 8 có chủ ý, hoặc nếu bỏ phương án 12 = 4 + 8 thì thêm "$q$ tùy cách chia $L$" vào dòng Mô hình (+4).
- Ghi chú nhỏ: MĐ 03.24 có $+B_{\text{buf}}$, bảng bỏ đi. `s05-05` lại có $B_{\text{buf}}$. Một câu ở ghi chú diễn giả là đủ.

### `s04-10`: điều kiện đúng; nhãn cho thanh $H$; thống nhất bước
- **Kết luận:** "khi $16n>B_{\max}$, chia cả $r$ lẫn các tổng" chưa chặt. Dải dọc chỉ chia $r$, nên điều làm nó thất bại là riêng mảng tổng $8n$ vượt $B_{\max}$. Trên hình, thanh "giữ r" $8\cdot10^9$ đã vượt vạch. Sửa thành: "**Kết luận:** mảng tổng $8n>B_{\max}$: chia cả $r$ lẫn các tổng." (+1 → 28/30).
- **Hình phải:** thanh "H không Combine" thêm nhãn **"nếu bỏ Combine"** (4 âm tiết). Sinh viên đọc được lựa chọn còn lại: bỏ Combine thì hết mảng tổng, nhưng $1{,}32\cdot10^{11}$ byte đi qua mạng mỗi vòng.
- Trường "Bước" ghi "trả lời câu hỏi của mạch", trong khi bảng mạch ghi trang trả lời là `s04-08`. Đổi thành "giới hạn, mở mạch 5".

### `s04-11`: đề không chép nguyên văn, nêu đủ câu hỏi
- Đề hiện là câu tự kiểm tra 2 chép nguyên (hơn 8 từ), dễ bị `deck_lint` bắt NOTECOPY. Viết lại: "**Câu hỏi:** bốn tác vụ Map, mỗi tác vụ đọc đúng một bản ghi của bốn trang. Tính $I$, $H$ có Combine; vì sao Combine không gộp được cặp nào?" (dưới trần 60).
- Đáp án ở ghi chú diễn giả: 176 và 144 byte, $q=12$, trùng cận trên $q=n+m$ của `s04-09`.

## 4. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đạt? | Chỗ lệch còn lại |
|---|---|---|---|
| 1–3 Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-11`, `s01-12`) | Đạt; ứng dụng nêu một lần, mạch 4 không lặp tên hệ thống | `s04-00` chưa đặt câu hỏi của mạch |
| 4 Tính chất (có chứng minh) | `s04-01`, `s04-02` | Đạt | "Nút cụt giữ bản ghi" (Đ 03.18) nằm ở bước 7 (`s04-07`); chấp nhận được vì đã có kịch bản C cụt |
| 5 Ý tưởng, so với thuật toán đã biết | `s04-03` | Gần đạt | Lý do "$\delta$ tính trước" chưa có; ô lý do hàng 1 trống |
| 6 Mã giả, hàm con có tên, gọi lại | `s04-04` | **Lệch** | TỔNG-NÚT-CỤT gọi lại mạch 3 (tốt); Combine chưa có tên |
| 6 Chạy tay ngay sau, hiện dần | `s04-05`, `s04-06` | Đạt | Lớp 5 lộ kết quả trước lượt bấm của khóa đó |
| 7 Cài đặt, không mã | `s04-07` | Gần đạt | Tổng $\tfrac65$ thiếu kịch bản |
| 8 Bất biến và cách giữ | `s04-08` | Đạt | Vai trò của cặp khởi tạo trong chứng minh chưa thấy được (đề xuất hình) |
| 8 Thời gian, bộ nhớ | `s04-09` | Đạt | |
| 8 Tốt nhất, xấu nhất, trung bình | `s04-09`, `s04-11` | Gần đạt | Trung bình chỉ ở ghi chú diễn giả; ghi ở mục 12 nếu giữ |
| 8 Giới hạn | `s04-10` | Đạt | Điều kiện $16n$ nên là $8n$ cho mảng tổng |
| 9 Cải tiến | mạch 5 | Đạt (vòng rút gọn theo ngoại lệ #9 đã ghi) | |
| 10 Bài tập cuối mạch | `s04-11` | **Đạt** (mới) | Đề cần viết lại; trang bài tập đứng giữa cầu nối `s04-10` → `s05-00`, nên lead `s05-00` phải nhắc lại $B_{\max}$ |

**Trần trang (NT-DSFA-16):** phần giảng 71/72. Không đề xuất nào thêm trang; đề xuất duy nhất thêm hình là `bat-bien-slide.svg` ở `s04-08`.

## 5. Tóm tắt

Vòng này sửa được nhiều chỗ:
- bước gom theo khóa có hình;
- nhãn phép chia đủ bốn nguồn;
- thẻ vào Reduce A;
- kịch bản C cụt;
- dòng Bất biến có số;
- 96 byte trên bảng chi phí;
- `s04-10` kết luận khớp, có dải dọc và đọc ghi lặp;
- có trang bài tập cuối mạch.

Các chỗ còn chặn việc sinh viên tự kể lại:
1. vì sao cần nhiều máy, và việc "giữ cả $r$" chỉ là giả thiết tạm (`s04-00`, `s04-02`);
2. vì sao $\delta$ phải tính trước (`s04-03`);
3. bỏ cặp khởi tạo thì hỏng ở đâu (`s04-03`, `s04-08`);
4. nguồn của tổng $\tfrac65$ (`s04-07`).

Lỗi mới do chỉnh sửa:
- nhãn "giữ trong bộ nhớ" mâu thuẫn với `s01-12`;
- lớp 5 ở `s04-06` lộ đáp án.

Còn lại: Combine chưa có tên (`s04-04`); điều kiện $16n$ hay $8n$ (`s04-10`); 12 = 4 + 8 (`s04-09`).

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại còn chỗ "không rút ra được" ở `s04-00`, `s04-02`, `s04-03`, `s04-07`, `s04-08`. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn thiếu tổng $\tfrac65$ và nguồn gốc 12 byte.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

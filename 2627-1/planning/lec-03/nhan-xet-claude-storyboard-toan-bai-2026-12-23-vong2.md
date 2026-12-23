# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát storyboard Bài 03 (toàn bài, vòng 2): PageRank, mô hình và tính toán

Mã trang viết gọn: `s02-04` là `lec03-s02-04`. Báo cáo dựa trên `storyboard-chung.md`, mặt trang và hình dự kiến ở `storyboard-cac-mach.md`, nhận xét vòng trước ở `nhan-xet-truoc.md`, và đối chiếu với `ghi-chu.md` (§1.1–§1.2, §2.4, §4.4).

Tôi tính lại bằng tay các số then chốt, và chúng đều khớp: `s02-06` (cả $683/2048$ ở vòng 9), `s03-03`, `s03-08`, `s03-09` (đồ thị đường $7/27$, $13/27$), `s03-10` (66, 86, 118, $4/175$), `s03-12` (21 vòng), `s04-05`/`s04-06`, `s04-09`, `s05-04`, `s05-05`, `s05-08`, `s06-03`, `s06-06`. Bản này có **một lỗi nội dung mới** ở `s05-09` (mục 4.1).

---

## 1. Kể lại như sinh viên

*(Chỉ dùng mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của phần này

Web có một tỷ trang, mười tỷ liên kết. Cần chấm điểm mỗi trang chỉ từ liên kết, vì đếm liên kết vào thì một cụm trang giả đẩy X lên đầu (`s01-07`). Cần tính được điểm đó khi một máy không giữ nổi đồ thị và hai véc-tơ điểm (`s01-05`, `s01-12`).

Bài đi qua các chặng sau:
- quy tắc chia điểm một vòng;
- lặp tới điểm cố định (phép lặp lũy thừa), rồi thấy nó hỏng trên ba đồ thị;
- sửa bằng bù nút cụt và dịch chuyển (PageRank), có số vòng biết trước;
- viết một vòng thành một công việc MapReduce;
- chia khối, rồi gộp theo hàng khối, để mỗi tác vụ chỉ giữ một phần véc-tơ.

Lần này câu hỏi trung tâm (`s01-05`) và câu trả lời (`s06-03`) nói cùng một chuyện: đồ thị và véc-tơ. Lỗi lệch khung của vòng trước đã hết.

Các chỗ còn hụt:
- **`s01-06`: không rút ra được từ trang chiếu.** Vì sao chấm "chỉ từ liên kết", không từ nội dung trang? Lý do thư rác theo từ đã xuống ghi chú diễn giả. Sinh viên chỉ thấy lý do bỏ *đếm* liên kết, không thấy lý do dùng liên kết.
- **`s02-04`: rút ra được một nửa.** Nhãn hình "về lâu dài: tỷ lệ thời gian" cho cách đọc theo người lướt. Nhưng không chỗ nào nói $r^*=M_0r^*$ chính là câu ở bìa: "quan trọng khi được trang quan trọng trỏ tới", tức điểm mỗi trang bằng phần nó nhận. Sinh viên biết *phải* tìm điểm cố định, nhưng chưa biết vì sao đó là điểm "đúng".
- **`s01-11` so với `s04-04`.** `s01-11` đặt $B_{\max}<16n$ vào mô hình bài toán 2. `s04-04` lại giả thiết mỗi tác vụ giữ cả $r$. Sinh viên sẽ hỏi mạch 4 giải bài toán nào. Trang không nói "mạch 5 bỏ giả thiết này".

### 1.2 Từng phương pháp

**(0) Đếm liên kết vào (phi ví dụ, `s01-07`)**
- Ý tưởng: điểm là số liên kết trỏ tới trang.
- Cách chạy: đếm. Bốn trang đều "vào: 2" nên đồng hạng; cụm $10^6$ trang giả đẩy X lên đầu.
- Hỏng vì: liên kết ngang giá. Kết luận của trang nêu đúng chỗ cần sửa: phần liên kết mang phải tùy điểm và bậc ra của nguồn.
- Kể lại được đầy đủ.

**(1) Vòng chia điểm (`s01-08` … `s01-10`)**
- Ý tưởng: mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
- Các bước: mỗi trang có $1/4$; nguồn chia cho số đích ("chia tại nguồn"); đích cộng các phần nhận được ("cộng tại đích").
- Giải được vì: C chỉ có một đích nên dồn cả $1/4$ cho A, và A lên đầu.
- Khác (0): giá trị một liên kết phụ thuộc nguồn.
- Một vòng chưa đủ: `s01-10` ghi "A: $\tfrac14\to\tfrac38\to\tfrac5{16}$; cần điểm mà một vòng giữ nguyên".
- Kể lại được đầy đủ.

**(2) Phép lặp lũy thừa (`s02-04` … `s02-11`)**
- Ý tưởng: lặp vòng chia điểm từ điểm đều tới khi tổng thay đổi dưới ngưỡng.
- Các bước:
  1. khởi tạo đều;
  2. MỘT-VÒNG ghi vào véc-tơ mới;
  3. đo độ thay đổi;
  4. thay véc-tơ;
  5. dừng khi độ thay đổi đủ nhỏ hoặc hết $K$ vòng.
- Giải được vì: trên bốn trang, độ lệch của A đổi dấu và giảm một nửa mỗi vòng (nhãn "lệch × (−1/2)"), và dãy tiến tới $(1/3,2/9,2/9,2/9)$.
- Khác (1): lặp nhiều vòng và có tiêu chí dừng.
- Giới hạn: nút cụt làm rò điểm, bẫy hút hết điểm, đồ thị đường luân phiên. Hình ba ô ở `s02-11` thấy rõ cả ba, và trang có điều kiện đủ để hội tụ.
- **`s02-11`: không rút ra được từ trang chiếu.** Đồ thị đường *có* điểm cố định $(1/4,1/2,1/4)$ nhưng phép lặp không tới được. Số này chỉ có ở trường "Việc của sinh viên", không có trên hình. Thiếu nó, sinh viên không phân biệt được "không có điểm cố định" với "có mà không tới".

**(3) Bù nút cụt (`s03-01` … `s03-04`)**
- Ý tưởng: ở nút cụt người lướt chọn đều một trang, nên điểm của nút cụt được chia đều thay vì mất.
- Các bước: tính tổng điểm nút cụt; chia điểm như cũ; cộng phần chia đều vào mọi trang.
- Giải được vì: tổng giữ bằng 1. Bóng mờ $\tfrac34$, $\tfrac{13}{24}$, $\tfrac{19}{48}$ ở `s03-03` cho thấy phần đã được cứu.
- Khác (2): chỉ thêm hai dòng *tổng nút cụt* và *bù*.
- Giới hạn: bẫy C không có nút cụt nên phép bù không làm gì (lời giải ở `s03-05`).
- Kể lại được đầy đủ.

**(4) Bước dịch chuyển, PageRank (`s03-05` … `s03-12`)**
- Ý tưởng: với xác suất $\beta$ đi theo liên kết như phép bù; với xác suất $1-\beta$ nhảy tới một trang bất kỳ.
- Các bước: tổng nút cụt; chia điểm; tính phần chung $c$; điểm mới là $\beta$ nhân phần chia cộng $c$.
- Giải được vì: mỗi trang nhận ít nhất $(1-\beta)/n$, nên bẫy không hút hết điểm. Hình trước/sau ở `s03-09` cho thấy độ thay đổi trên đồ thị đường giảm $0{,}53$, $0{,}43$, $0{,}34$. Định lý co cho đúng một điểm cố định; hệ quả cho ngưỡng dừng.
- Khác (3): sửa cả bẫy lẫn chu kỳ, và có số vòng biết trước.
- Kể lại được gần đủ. Hai chỗ hụt:
  - **`s03-05`: không rút ra được từ trang chiếu.** Vì sao dịch chuyển xóa nhịp chẵn lẻ? Trang chỉ có nhãn "hết nhịp chẵn lẻ". Bằng chứng ở `s03-09` có, cơ chế thì không.
  - **`s03-10`:** nhãn "đạt đúng cận" gắn với đường $\tfrac8{27}0{,}8^t$, mà đường này nằm *dưới* đường cận $2\cdot0{,}8^t$ đang vẽ. Sinh viên sẽ thấy hình mâu thuẫn với nhãn.

**(5) Một vòng MapReduce (`s04-01` … `s04-10`)**
- Ý tưởng: như nhân ma trận–véc-tơ của Bài 02, nhưng đọc bản ghi (nguồn, bậc, đích), phát thêm cặp khởi tạo, và Reduce áp $\beta z+c$.
- Các bước: Map phát $(j,0)$ rồi $(i,r_j/d_j)$ cho mỗi đích; Combine cộng các cặp cùng khóa trong một tác vụ; Reduce cộng rồi hoàn tất. Hình `s04-03` và bộ lớp `s04-05` cho thấy cặp đi từ đâu tới đâu.
- Giải được vì: danh sách chỉ cần $4(n+m)$ byte; cặp khởi tạo bảo đảm mọi trang có ít nhất $c$.
- Khác (2)–(4): cùng phép tính $F$, nhưng trên cụm máy và đo bằng byte.
- Giới hạn: `s04-10` cho thấy tác vụ 1 chỉ đọc nửa $r$ mà vẫn cần mảng tổng cho cả 4 trang. Đây là hình tốt nhất của mạch.
- **`s04-10`: mâu thuẫn trên trang.** Dòng "Nhắc lại" nói dải dọc *chia $r$* mà không đủ. Dòng "Kết luận" lại ghi "cần chia $r$". Sinh viên rút ra hai điều trái nhau.

**(6) Chia $k^2$ khối (`s05-01` … `s05-05`)**
- Ý tưởng: chia cả trang nguồn lẫn trang đích thành $k$ đoạn; tác vụ của khối $M_{ab}$ chỉ giữ $r_b$ và các tổng của $V_a$.
- Các bước: mỗi khối một tác vụ Map; khối chéo phát cặp khởi tạo; bản ghi ghi bậc toàn đồ thị; Combine và Reduce như (5).
- Giải được vì: bộ nhớ chia cho $k$, và $k=5$ cho $3{,}3\cdot10^9$ byte.
- Khác (5): có $k^2$ tác vụ; mỗi trang nhận tới $k$ tổng bộ phận.
- Kể lại được. Riêng `s05-03` (chạy tay lập khối) không có hình, nên sinh viên phải tự dựng lại lưới của `s05-01` trong đầu để thấy vì sao A ghi bậc 3.

**(7) Hàng khối (`s05-06` … `s05-10`)**
- Ý tưởng: một tác vụ giữ $z_a$ suốt hàng và đọc lần lượt $r_1,\dots,r_k$.
- Các bước: đặt $z=0$; với mỗi $b$, đọc $r_b$ rồi cộng các phần từ $M_{ab}$; cuối cùng phát $\beta z_i+c$.
- Giải được vì: tổng bộ phận được gộp ngay trong tác vụ, nên $H=12n$ (48 so với 96 byte trên bốn trang).
- Khác (6): $k$ tác vụ thay cho $k^2$; tác vụ nặng nhất có 4 cạnh thay vì 3.
- **`s05-09`: ghi sai.** Hàng "thời gian Map | khối nặng nhất của hàng" sai: một tác vụ xử lý cả hàng, nên thời gian theo *hàng khối nặng nhất*. `s05-08` ghi đúng ("hàng nặng nhất 4 cạnh"), nên hai trang mâu thuẫn nhau.

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $z_i=\sum_{j\to i}r_j/d_j$ (`s01-09`) | Mỗi nguồn trỏ tới $i$ gửi điểm của nó chia cho số đích; $i$ cộng các phần đó | đủ |
| $(M_0)_{ij}=1/d_j$; $r^{t+1}=M_0r^t$ (`s02-01`, `s02-04`) | Cột $j$ ghi cách $j$ chia điểm; nhân với $r$ là một vòng | đủ |
| $\sum_i(M_0r)_i=\sum_jr_j$ (`s02-02`) | Mỗi cột tổng 1 nên tổng điểm giữ nguyên | đủ (mới thêm) |
| $\Delta_t$ (`s02-05`, `s02-06`) | Tổng độ đổi của mọi trang; dưới $\tau$ thì dừng | đủ |
| $\bar Mr=M_0r+\delta u$ (`s03-01`) | Phần theo liên kết cộng điểm nút cụt chia đều | đủ |
| $F(r)_i$ ba phần (`s03-06`) | $\beta$ nhân phần liên kết, cộng $\beta$ nhân phần bù, cộng phần dịch chuyển chia đều | đủ |
| $F(r)=\beta\bar Mr+(1-\beta)u$, tổng $\beta+(1-\beta)$ (`s03-09`) | Hai phần đều là phân phối, trộn theo tỷ lệ $\beta$ | đủ |
| $\lVert r^t-r^*\rVert_1\le\beta^t\cdot(\le2)$ (`s03-10`) | Mỗi vòng sai số co lại ít nhất $\beta$ lần | **Không rút ra được từ trang chiếu:** vì sao sai số ban đầu tối đa 2. Hình còn mâu thuẫn với nhãn "đạt đúng cận" |
| $\lVert r^{t+1}-r^*\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s03-12`) | Các bước sau còn đi tối đa $\Delta_t(\beta+\beta^2+\cdots)$ | gần đủ. "Phần dịch" khó hiểu; nên viết "quãng còn lại" |
| $S_{\text{dense}}$, $S_{\text{adj}}$ (`s04-02`) | Ma trận lưu mọi ô; danh sách lưu mỗi trang một bậc, mỗi cạnh một mã | đủ |
| $I=S_{\text{adj}}+8nP_{\text{Map}}$; $H=12(n+m)$ hay $12q$ (`s04-09`) | Đọc danh sách một lần cộng mỗi tác vụ đọc $r$; mỗi cặp 12 byte (mã 4 + số 8) | đủ. Bảng lại không có số 96 byte của lần chạy tay hai tác vụ |
| $z_a=\sum_bM_{ab}r_b$ (`s05-01`) | Tổng tới đoạn đích $a$ gom từ mọi khối trong hàng $a$ | đủ |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$; $S_{\text{blocks}}=8R+4m$; $I=S_{\text{blocks}}+8kn$ (`s05-05`) | Một đoạn $r$ và các tổng, cộng đệm; mỗi bản ghi khối 8 byte; mỗi $r_b$ đọc $k$ lần | đủ (đã định nghĩa $R$) |
| $3n+m$ (`s05-09`) | — | **Không rút ra được từ trang chiếu:** ba lần $n$ đến từ đâu |

---

## 2. Các đề xuất vòng trước: đã làm gì, tốt đến đâu

| Đề xuất | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Đ1: vì sao cần điểm cố định | `s02-04` | một phần | Có dòng $r^*$ và nhãn hình "về lâu dài: tỷ lệ thời gian". Chưa nối với câu ở bìa |
| Đ2: làm dao động thấy được, nêu điều kiện hội tụ | `s02-11` | đã làm tốt | Hình ba ô thay bảng, nhãn "lệch × (−1)" song song với "lệch × (−1/2)" của `s02-06`. Còn thiếu $r^*$ trên ô đường |
| Đ3: bằng chứng dịch chuyển chữa dao động | `s03-09` | đã làm tốt | Hình trước/sau cùng bố cục với `s02-11`, độ thay đổi $0{,}53$, $0{,}43$, $0{,}34$ |
| Đ4: chú giải hai cận; câu nối sang mạch 4 | `s03-10`, `s03-12`, `s04-00` | phần lớn | Đã thêm Trực quan, "bốn trang: 21 vòng"; câu nối đặt ở lead `s04-00` là chỗ hợp lý. Nhãn "≤ 2" chưa có lý do |
| Đ5: cơ chế bộ nhớ của Combine, dải dọc | `s04-09`, `s04-10` | đã làm, tốt hơn đề xuất | Hình tác vụ 1 "chỉ cần nửa r", "tổng cho cả 4 trang" rất đắt. Dòng Kết luận còn lệch (mục 1.2) |
| Đ6: dọn ký hiệu $T_{\text{map}}$ | `s05-05` | đã làm | Đã định nghĩa $R$, bỏ $W$, $P$, $w_{\max}$. Nhưng `s05-09` sinh lỗi mới về thời gian Map |
| Đ7: sửa khung bài toán 2 | `s01-05`, `s01-11`, `s04-04` | phần lớn | Câu hỏi trung tâm và $B_{\max}<16n$ đã sửa; có "Giả thiết" ở `s04-04`. Thiếu "mạch 5 bỏ giả thiết này" |
| Đ8: câu nối 1 → 2 | `s01-10` | đã làm | Dòng Kết luận $\tfrac14\to\tfrac38\to\tfrac5{16}$ tốt |
| Đ9: mã giả có hàm con thật sự | `s02-05`, `s03-02`, `s03-07`, `s05-07` | chưa đạt | PAGERANK vẫn là văn xuôi "chia điểm bằng …"; `s03-02` vừa nói "LẶP-LŨY-THỪA giữ nguyên" vừa đổi hàm gọi bên trong; `s05-07` không có hàm con có tên. Riêng `s05-02` đủ năm bước |
| Đ10: dời `s02-03` | — | bác bỏ | Chấp nhận được: bước 4 (tính chất) đúng đứng trước ý tưởng |
| Đ11: chứng minh 03.4(c) | `s02-02` | đã làm tốt | |
| Đ12: đủ trường hợp chi phí | `s02-09` | đã làm | Không có trường hợp trung bình (mục 4) |
| Đ13: bất biến hàng khối | `s05-09` | đã làm tốt | |
| Đ14: ứng dụng chỉ ở mạch 1 | `s01-10`, `s01-12`, `s02-07` | phần lớn | Bỏ tên tham số, bỏ NetworkX ở `s02-07`. Vai trò NetworkX, Neo4j chưa nêu; GraphX bị gán nhầm số "50 lần" (mục 4) |
| Đ15: bản đồ hai cột | — | bác bỏ (NT11, NT12) | Lý do chỉ áp cho `s01-04`; còn chỗ khác để đặt (Đ-M ở mục 5) |
| Đ16: chạy tay có hình hiện dần | `s05-04`, `s05-08` | đã làm 2/3 | `s05-03` vẫn không có hình; đã bỏ "nếu vượt thì bỏ hình" |
| Đ17: hình luồng cho ý tưởng | `s04-03` | đã làm tốt | |
| Cân đối trang | — | một phần | Đã thêm bài tập mạch 3 (`s03-13`). 03.12(b) vẫn ở Tổng kết. Mạch 4 vẫn không có bài tập, trong khi còn dư 2 trang so với trần |

Nhìn chung: 12 trên 17 đề xuất đã làm và làm tốt. Nhóm "thấy được" (Đ2, Đ3, Đ5, Đ17) tiến rõ nhất. Nhóm "mã giả có hàm con" (Đ9) gần như chưa chuyển động.

---

## 3. Mạch truyện cả bài

### 3.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 → 4 → 5 → 6 → 7 đúng logic hai cột của ghi chú:
- cột "xếp hạng": mạch 2 → 3;
- cột "tính một vòng": mạch 4 → 5;
- một vòng $F$ nối mạch 3 với mạch 4.

Đặt mạch 3 trước mạch 4 là đúng, vì mạch 4 tính $F$ chứ không tính $M_0r$. Không đề xuất đổi.

### 3.2 Câu hỏi và đầu ra của từng mạch (bảng mục 1)

| Mạch | Nhận xét |
|---|---|
| 1 | Câu hỏi "điểm thế nào lấy từ liên kết?" chỉ phủ bài toán 1, trong khi mạch 1 đặt cả bài toán 2 (`s01-11`, `s01-12`). Đề nghị: "… và vì sao một máy không đủ?", trả lời ở dòng "Chỉ lưu cạnh; hai véc-tơ vẫn vượt $B_{\max}$" của `s01-12`. Đầu ra bài toán 2 ở `s01-11` là "$z$ của một vòng chia điểm", nhưng mạch 4 trả $F(r)$. Thêm "(mạch 3 thêm bù, dịch chuyển)" vào Đầu ra (+5 từ, 36 → 41/40), nên đổi chữ "cụm máy chạy MapReduce" thành "cụm MapReduce" |
| 2 | Rõ: hội tụ trên bốn trang, hỏng trên ba đồ thị, có điều kiện đủ |
| 3 | Rõ. Dòng "Kết luận: … 118 vòng đủ" ở `s03-12` lấy từ cận $2\beta^t$ của `s03-10`, không từ Hệ quả đang ở trên trang. Nên ghi "theo cận $2\beta^t$" (+3 từ, 39/40) |
| 4 | Bảng ghi trang trả lời là `s04-10`. Nhưng câu hỏi "một vòng $F$ chạy bằng một công việc MapReduce thế nào?" được trả lời ở `s04-04` và `s04-08`; `s04-10` là giới hạn mở mạch 5. Nên sửa cột trả lời thành `s04-08` |
| 5 | Rõ; `s05-10` so ba cách tốt |
| 6 | Câu hỏi và câu trả lời của vấn đề trung tâm giờ khớp nhau |

### 3.3 Liên kết giữa các mạch: có trên mặt trang không?

| Liên kết | Có không | Ở đâu |
|---|---|---|
| 1 → 2 | có (mới) | dòng Kết luận của `s01-10` |
| 2 → 3 | có | `s02-11`, lead của `s03-00` |
| 3 → 4 | có (mới) | lead của `s04-00`, mang 118 vòng |
| 4 → 5 | có | hình và Kết luận của `s04-10`, lead của `s05-00` |
| 5 → 6 | có | `s05-10` |

Cả năm liên kết đã lên mặt trang, đây là tiến bộ lớn nhất của vòng này.

Còn một vết nối lỏng: `s01-11`/`s01-12` đã nói hai véc-tơ vượt $B_{\max}$, rồi mạch 4 lại giả thiết điều ngược lại. Ba chữ "(mạch 5 bỏ)" sau dòng Giả thiết ở `s04-04` (22/40) là đủ.

---

## 4. Kiểm trình tự NT-DSFA-14: mọi chỗ lệch

### 4.1 Lỗi và chỗ mơ hồ cần sửa trước

1. **`s05-09`:** "thời gian Map | khối nặng nhất của hàng" sai, phải là "hàng khối nặng nhất". Mâu thuẫn với `s05-08`.
2. **`s04-10`:** Kết luận "cần chia $r$" trái với dòng Nhắc lại ngay trên nó (dải dọc chia $r$ mà không đủ). Sửa thành "**Kết luận:** chia cả $r$ lẫn tổng khi $16n>B_{\max}$" (+2 từ, 30/30).
3. **`s03-10`:** nhãn "đạt đúng cận" trên đường $\tfrac8{27}0{,}8^t$ không chạm đường cận $2\cdot0{,}8^t$. Đổi nhãn thành "co đúng β" (3 âm tiết).
4. **`s01-12`:** "Spark GraphX nhân cỡ 50 lần trên cụm" gán nhầm. Theo ghi chú §1.2, "cỡ 50 phép nhân" là số của MMDS cho PageRank trên web, không phải của GraphX. Hơn nữa "nhân" chưa nói nhân gì.
5. **`s06-03`:** "$1{,}4\cdot10^{12}$ byte cho 118 vòng" chỉ là $H$, không phải mọi byte. Đổi thành "Hàng khối: $H$ cả bài $1{,}4\cdot10^{12}$ byte" (cùng số từ).
6. **`s05-02`, `s05-07`:** dòng 1 gọi TỔNG-NÚT-CỤT($L$, $r$), nhưng $L$ không có trong chữ ký hay dòng Đầu vào. Nếu giữ chữ ký như ghi chú (#66), thêm "$L$ trên đĩa" vào dòng Đầu vào.
7. **`s04-07`:** "thiếu thì $c=\tfrac1{20}$ thay $\tfrac1{10}$" chỉ đúng trên biến thể C cụt, mà trang không nói đồ thị nào. Trên bốn trang không có nút cụt. Thêm "C cụt:" và rút "ghi $r$ ra tệp cho vòng sau" thành "ghi $r$ cho vòng sau" để giữ 40/40.
8. **`s02-07`:** "ghi đè cho tổng $83/96$" không tính lại được vì thiếu thứ tự ghi (D, C, B, A).

### 4.2 Mạch 1 (bài toán → ví dụ → ứng dụng)

Trình tự đúng cho cả hai bài toán: `s01-06` → `s01-07`…`s01-09` → `s01-10`, rồi `s01-11` → `s01-12`. Ứng dụng nêu đúng một lần cho mỗi bài toán, không lặp ở mạch sau.

Chỗ lệch:
- **`s01-06` (bước 1):** bài toán thiếu lý do tồn tại (thư rác theo từ). Không cần thêm chữ: đặt hai nhãn hình ≤ 5 âm tiết cạnh đồ thị bốn trang, "tự chép từ: dễ lừa" và "liên kết: trang khác đặt".
- **`s01-10` (bước 3):**
  - "xếp theo điểm liên kết" làm sinh viên tưởng máy tìm kiếm chỉ dùng PageRank. Ghi chú §1.1 nói PageRank là *một thành phần* của điểm, bên cạnh độ khớp từ. Sửa nhãn ô thứ ba của hình thành "điểm + độ khớp".
  - Hộp "NetworkX, Neo4j" không có vai trò. Thêm nhãn "tính trên một máy".
  - Hai việc này không tăng số đếm.

### 4.3 Mạch 2 (thuật toán chính, vòng đầy đủ)

Đủ các bước, đúng thứ tự: tính chất `s02-01`–`s02-03` → ý tưởng `s02-04` → listing `s02-05` → chạy tay `s02-06` → cài đặt `s02-07` → tính đúng `s02-08` → chi phí `s02-09` → giới hạn `s02-10`/`s02-11` → bài tập `s02-12`.

Chỗ lệch:
- **Mã giả (`s02-05`):** LẶP-LŨY-THỪA($G$, $\tau$, $K$) gọi cứng MỘT-VÒNG ở dòng 3, nên không thể "gọi lại" với hàm con khác. Đây là gốc của lỗi ở `s03-02` và `s03-07`.
- **Đánh giá (`s02-09`):** không có dòng "trung bình". Với phép lặp này, trường hợp trung bình không có cận chung. Nên ghi một ô "trung bình | tùy đồ thị, không có cận chung" thay vì bỏ trống bước. Trang đang 38/60 nên còn chỗ.

### 4.4 Mạch 3 (hai cải tiến)

Mỗi cải tiến đi: ý tưởng → listing → chạy tay → đánh giá. Phần dịch chuyển có thêm định lý, chứng minh, hệ quả. Ngoại lệ vượt vòng rút gọn đã ghi ở mục 0 điểm 3 và mục 12. Lý do vững với cải tiến 2, vì PageRank là đáp án cuối của bài toán 1. Bài tập cuối mạch có (`s03-13`).

Chỗ lệch còn lại là **hàm con gọi lại** (`s03-02`, `s03-07`): "LẶP-LŨY-THỪA giữ nguyên; bước *chia điểm* gọi MỘT-VÒNG-BÙ" và "trả LẶP-LŨY-THỪA($G$, $\tau$, $K$), chia điểm bằng …" đều là sửa thân hàm bằng lời. Sửa như sau:
- `s02-05`: chữ ký LẶP-LŨY-THỪA($G$, $\tau$, $K$, VÒNG), dòng 3 `r' ← VÒNG(G, r)`. Thêm dòng gọi `LẶP-LŨY-THỪA(G, τ, K, MỘT-VÒNG)` trong `<pre>`.
- `s03-02`: thay câu ngoài `<pre>` bằng dòng `LẶP-LŨY-THỪA(G, τ, K, MỘT-VÒNG-BÙ)` trong `<pre>`. Số đếm giảm khoảng 12.
- `s03-07`: PAGERANK hai dòng, mỗi dòng ≤ 40 ký tự:
  - `1 V ← MỘT-VÒNG-DỊCH-CHUYỂN với β`
  - `2 trả LẶP-LŨY-THỪA(G, τ, K, V)`

Khi đó sinh viên thấy hai cải tiến đều chỉ là "thay một hàm con", đúng ý của ghi chú.

### 4.5 Mạch 4 (thuật toán chính, vòng đầy đủ)

Đủ các bước từ tính chất tới giới hạn.

Chỗ lệch:
- **Thiếu bài tập cuối mạch (bước 10).** Lý do ghi ở mục 12 ("không có trang bỏ hợp lệ") không đứng: phần giảng có 70 trang, trần là 72. Đề nghị thêm `s04-11` "Bài tập: một vòng MapReduce trên ba trang", đề 03.9(d), lấy từ bảng về nhà của `s06-07`. Tổng thành **71/72**, không cần gộp hay bỏ trang. Thời gian: lấy 1 phút từ `s04-07`.
- **Chạy tay (`s04-06`):** hình chỉ giữ nguyên lớp 3, không hiện thêm gì khi bước *hoàn tất* chạy. Thêm lớp 4 trên `mapreduce-hai-tac-vu-run`: bốn ô Reduce, mỗi ô "z" → "×4/5 + 1/20" → số cuối, nối với hình `s04-03`.
- **Chi phí (`s04-09`):** hàng "bốn trang, $H$" ghi 48 (một tác vụ) và 144 (bốn tác vụ), nhưng không có 96 của chính lần chạy tay hai tác vụ. Đổi ô thành "48 (một tác vụ), 96 (`s04-05`), 144 (bốn)". Số đếm giữ nguyên vì ô bảng chỉ tính từ có chữ cái.

### 4.6 Mạch 5 (hai cải tiến)

Thứ tự đúng: ý tưởng → listing → chạy tay → đánh giá, cho cả hai cải tiến, rồi so sánh và bài tập.

Chỗ lệch:
- **`s05-03` (chạy tay, bước 6):** không có hình hiện dần, trái quy tắc "số liệu và hình hiện dần" và trái mục 2 của chính storyboard. Đề xuất ở Đ-B (mục 5).
- **`s05-07` (hàm con có tên):** thân dòng 4–8 nên thành MAP-HÀNG-KHỐI($a$, $M_{a1..ak}$, $r$), đối xứng với MAP-KHỐI của `s05-02`. Listing một cột thành khoảng 12 dòng, vẫn ≤ 14.
- **`s05-05`:** tiêu đề "Tính đúng:" mà bốn phần năm trang là chi phí và chọn $k$. Tiêu đề đang được dùng để lấy trần 50. Sinh viên đọc tiêu đề sẽ chờ một chứng minh. Nên để tác giả quyết.

### 4.7 Mạch 6

- **`s06-04`, `s06-05`:** bài tổng hợp có lời giải trong 8 phút cho 8 trang vẫn quá chật (điểm chờ tác giả số 3).

---

## 5. Đề xuất, xếp theo ưu tiên

### Ưu tiên 1: để sinh viên tự kể lại được

**Đ-A. `s02-04`: nói vì sao điểm cố định là điểm "đúng".**
- Thay "bốn trang: $r^*=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$" bằng "mỗi trang giữ đúng phần nó nhận". Hình đã có đường đứt ở $\tfrac13$, $\tfrac29$.
- Thêm nhãn hình "câu ở bìa" cạnh nhãn "r*".
- Số đếm khoảng 30/30; cần `deck_lint.py` đo lại.

**Đ-B. `s05-03`: chạy tay lập khối có hình.**
- Bộ lớp mới `lap-khoi-run-0..4.svg`, dựng trên lưới $2\times2$ của `luoi-khoi-slide.svg`:
  - lớp 0: lưới trống, trục "nguồn: A B | C D", "đích: A B | C D";
  - lớp $k$: tô viền khối thứ $k$, vẽ các cạnh của khối thành mũi tên từ cột nguồn tới hàng đích;
  - ở $M_{11}$: thêm hai mũi tên đứt từ A ra ngoài khối, nhãn "2 đích ngoài khối", "bậc vẫn 3". Đây là lời giải câu hỏi của mạch, thấy bằng mắt.
- Để về trần 30: bỏ cột "Cạnh" của bảng (hình mang cạnh) và dòng "$k=2$: $V_1=\ldots$" (thành nhãn trục). Ước 39 → khoảng 29.
- Không thêm trang; thêm một hình (tổng 31 hình).

**Đ-C. `s03-10`: lý do của "≤ 2" và nhãn hình.**
- Đổi chú giải dưới ngoặc trong công thức hiển thị thành $\le\lVert r^0\rVert_1+\lVert r^*\rVert_1=2$. Công thức hiển thị không tính vào số đếm.
- Đổi nhãn "đạt đúng cận" thành "co đúng β".

**Đ-D. `s02-11`: điểm cố định không tới được.**
- Trên ô "đường ba trang", vẽ đường đứt $r^*=(\tfrac14,\tfrac12,\tfrac14)$, nhãn "r* có, không tới".
- Trên `s03-09`, ô đường của hình trước/sau dùng lại đường đứt này, kèm $r^*=(\tfrac7{27},\tfrac{13}{27},\tfrac7{27})$. Hai hình nói cùng một câu: trước thì không tới, sau thì tới.

**Đ-E. `s03-05`: cơ chế phá nhịp chẵn lẻ.**
- Ở dải đồ thị đường, thay nhãn "hết nhịp chẵn lẻ" bằng hai cột nhỏ "bước chẵn" / "bước lẻ". Trước dịch chuyển, người lướt chỉ ở B (chẵn) hoặc A, C (lẻ). Sau dịch chuyển, cả ba trang đều có mặt ở mọi bước.
- Nhãn "nhảy: mọi trang". Không thêm chữ trên trang.

**Đ-F. Sửa các lỗi ở mục 4.1** (`s05-09`, `s04-10`, `s01-12`, `s06-03`, `s04-07`, `s02-07`, $L$). Với `s01-12`:
- đổi thành "**Ứng dụng:** Spark GraphX lặp PageRank trên cụm." (giảm 3 từ, còn 24/30);
- chuyển "cỡ 50 vòng" thành nhãn trên thanh "hai véc-tơ" của hình, dạng "× 50 vòng".

### Ưu tiên 2: trình tự

**Đ-G. Mã giả gọi lại thật sự** (`s02-05`, `s03-02`, `s03-07`, `s05-07`): như mục 4.4 và 4.6. Chữ ngoài `<pre>` của `s03-02` và `s03-07` giảm.

**Đ-H. Bài tập cuối mạch 4:** thêm `s04-11` (03.9(d)). Tổng **71/72**. Không gộp hay bỏ trang nào.

**Đ-I.** Thêm ô "trung bình" ở `s02-09`; thêm 96 vào hàng bốn trang ở `s04-09`; thêm "(mạch 5 bỏ)" vào `s04-04`; ghi "theo cận $2\beta^t$" ở `s03-12`; sửa bảng mục 1 (câu hỏi mạch 1, trang trả lời mạch 4).

### Ưu tiên 3: trực quan hóa

**Đ-J. `s03-08`: mô tả hình chạy tay đủ để vẽ.**

Mặt trang chỉ ghi tên tệp. Đề nghị:
- bốn cột điểm mỗi vòng;
- đáy mỗi cột là dải viền đứt cao $c=\tfrac1{20}$, nhãn "phần chung";
- trên đáy là phần "β z";
- lớp *tổng nút cụt*: nhãn "δ = 0";
- lớp *chia điểm*: số $z$;
- lớp *phần chung*: dải đáy hiện ra;
- lớp cuối: "Δ = 2/25 ≤ τ: dừng".

Không dùng màu `term-*` vì đây là trang chạy tay.

**Đ-M. Bản đồ bài (tùy chọn, không thêm trang).**

Lý do bác bỏ Đ15 (NT11, NT12) chỉ áp cho trang "Nội dung". Có thể đặt hình hai cột thu nhỏ (cột "xếp hạng": 2 → 3; cột "tính một vòng": 4 → 5; mũi tên ngang "một vòng F") lên `s01-11`, đúng chỗ bài toán thứ hai xuất hiện.

Cái giá: `s01-11` đang 36/40 và thành trần 30, nên phải rút dòng Mô hình còn "cụm MapReduce; mỗi tác vụ $\le B_{\max}<16n$ byte; đếm $I$, $H$". Nếu tác giả thấy chật thì bỏ qua đề xuất này.

### Cân đối trang

| Thay đổi | Trang | Số trang |
|---|---|---|
| Bài tập cuối mạch 4, đề 03.9(d) | `s04-11` mới | +1 |
| Mọi đề xuất khác: thay chữ, nhãn hoặc lớp hình trên trang có sẵn | — | 0 |
| **Tổng** | | **70 + 1 = 71 ≤ 72** |

---

## 6. Điểm

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu":
- ý đồ: `s01-06` (vì sao dùng liên kết), `s02-04` (vì sao điểm cố định là điểm đúng);
- thuật toán: `s02-11`, `s03-05`, `s04-10`, `s05-09`;
- công thức: "≤ 2" ở `s03-10`, $3n+m$ ở `s05-09`.

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa được 9, dù đã tăng rõ so với vòng trước. Tiêu chí "Cân bằng trực giác–chứng minh" được 9: đã có chứng minh 03.4(c), bất biến ở cả ba thuật toán chính, bốn bước ý tưởng chứng minh có $r^*\ge0$, và mỗi công thức trung tâm có dòng Trực quan.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
Tôi đã đọc storyboard mạch 2, phần chung và các mục §1.2–§2.4 của ghi chú. Báo cáo dưới đây.

# Rà storyboard mạch 2 — Tìm bản ghi theo khóa trên đĩa và B+-Tree (Bài 12)

## Kể lại như sinh viên

*(Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s02-00` … `s02-18`.)*

### 1. Ý đồ của phần này

Bảng nằm trên đĩa. Mỗi lần nhảy tới một chỗ mới trên đĩa tốn khoảng 4 ms, trong khi đọc thêm một khối liền kề chỉ tốn 0,1 ms. Vì vậy muốn tìm nhanh một bản ghi theo khóa (một giá trị hay một khoảng) thì phải giảm số lần nhảy, không chỉ giảm số khối đọc (`s02-01`). Mạch đi từ hai cách đơn giản là quét và tìm nhị phân, sang chỉ mục nhiều mức (mỗi mức đọc 1 khối), thấy chỉ mục đó hỏng dần khi tệp nhận bản ghi mới, rồi tới B+-Tree: tìm một khóa, tìm một khoảng, chèn có tách nút, và đếm chi phí.

**Không rút ra được từ trang chiếu:**
- **`s02-00`, `s02-01`:** cần nhanh tới mức nào. Mục tiêu 10 ms mỗi truy vấn (100 truy vấn mỗi giây) của mạch 1 không xuất hiện lại. Vì vậy tôi không biết 20,5 ms ở `s02-15` là đủ hay chưa.
- **`s02-00`:** "bốn tính chất" là gì. Dòng dẫn có nói tới, nhưng không trang nào liệt kê đủ bốn tính chất. Tôi gom được ba từ tiêu đề `s02-01`, `s02-04`, `s02-05`. Tính chất thứ hai ("tệp xếp theo khóa") chỉ nằm trong một câu của `s02-02`.
- **`s02-17`, `s02-18`:** mạch dừng ở đâu và còn thiếu gì. Không có câu nào nói B+-Tree vẫn đọc 5 khối cho một khóa, nên chưa thấy lý do để học mạch sau.

### 2. Từng phương pháp

**QUÉT (`s02-02`)**
- *Ý tưởng:* đọc lần lượt mọi khối liền nhau và kiểm từng bản ghi.
- *Các bước:* nhảy tới khối 1 một lần, đọc lần lượt từng khối, xuất bản ghi khớp, dừng sớm nếu tìm theo khóa chính và đã gặp.
- *Vì sao giải được:* luôn đúng.
- **Không rút ra được từ trang chiếu (`s02-02`, `s02-03`):**
  - QUÉT tốn bao nhiêu. Tôi phải tự đoán "44 ms liền nhau" ở `s02-01` chính là QUÉT trên `takes`.
  - Câu ý tưởng của QUÉT. Câu đầu `s02-02` chỉ nói về tệp xếp theo khóa.

**TÌM-NHỊ-PHÂN-KHỐI (`s02-02`, `s02-03`)**
- *Ý tưởng:* đọc khối giữa, so khóa cần tìm với khóa nhỏ nhất và lớn nhất của khối đó, rồi bỏ cả nửa không thể chứa nó.
- *Các bước:* giữ đoạn $[lo,hi]$. Đọc khối giữa. Nếu $v$ nằm trong khoảng khóa của khối thì tìm trong khối. Nếu nhỏ hơn thì dời $hi$, nếu lớn hơn thì dời $lo$. Bảng vết ba vòng giúp tôi chạy lại được.
- *Khác QUÉT:* đọc ít khối hơn (3 so với 4; 9 so với 400).
- **Không rút ra được từ trang chiếu (`s02-03`):**
  - Vì sao mỗi lần đọc tốn trọn một lần nhảy, 4,1 ms. Lý do: chỉ biết khối kế sau khi so xong khối vừa đọc.
  - Trên 4 khối, tìm nhị phân chậm hơn quét (12,3 ms so với 4,4 ms). Trang không đặt hai số này cạnh nhau.
  - Vì sao công thức dùng "401" ($\lceil\log_2401\rceil$) trong khi dòng trên dùng $\lfloor\log_24\rfloor+1$.
  - Cách bất biến được giữ ("mỗi lần thu hẹp chỉ bỏ khối không thể chứa $v$"). Ý này chỉ nằm trong mô tả fragment, không nằm trên mặt trang.

**Chỉ mục thưa, chỉ mục nhiều mức (`s02-04`)**
- *Ý tưởng:* lập bảng (khóa đầu khối, số khối), rồi lại lập bảng trên bảng đó, cho tới khi vừa một khối. Mỗi mức đọc 1 khối, và mỗi lần đọc chọn được 1 trong 100 nhánh thay cho 1 trong 2.
- **Không rút ra được từ trang chiếu (`s02-04`):**
  - Quy tắc chọn mục: lấy mục có khóa lớn nhất không vượt $v$. Tôi chỉ đoán được từ ví dụ 58583 → (45565, 3) trên hình.
  - "10 001" ở đâu ra.
  - 12,3 ms ở đây có liên quan gì tới 12,3 ms của tìm nhị phân trên 4 khối ở `s02-03` không. Hai số trùng nhau nhưng không liên quan.

**Khối tràn (`s02-05`)**
- Khối 2 đầy nên 32222 bị đặt ở cuối tệp. Tìm nó phải theo con trỏ, tốn thêm 4,1 ms. Chèn nhiều lần thì phải tổ chức lại tệp.
- **Không rút ra được từ trang chiếu (`s02-05`):** TÌM-NHỊ-PHÂN-KHỐI đúng như listing ở `s02-02` cho kết quả gì với 32222. Listing không theo con trỏ, nên nó trả "không có", tức là sai. Nhưng nhãn "không thấy" đã bị bỏ khỏi hình, nên tôi không biết thuật toán sai hay chỉ chậm.

**B+-Tree: cấu trúc (`s02-06`, `s02-07`)**
- *Ý tưởng:* chỉ mục nhiều mức có nút đầy từ một nửa, nút quá đầy thì tách, các lá nối thành chuỗi.
- **Không rút ra được từ trang chiếu (`s02-06`):**
  - Vì sao chỉ đòi nút đầy từ một nửa. Lý do: chừa chỗ cho phép chèn, mà vẫn giữ ít nhất $\lceil n/2\rceil$ nhánh nên cây vẫn thấp.
  - Tách nút thay cho khối tràn của `s02-05` như thế nào.
  - Mỗi ý của B+-Tree dùng tính chất nào.
  - Vì sao làm được cây theo `name` khi tệp xếp theo `ID`. Lý do: lá chứa đủ mọi tên, mỗi tên trỏ tới bản ghi của nó.

**CHỌN-CON, TÌM-LÁ, TÌM, TÌM-KHOẢNG (`s02-08`, `s02-09`)**
- Kể lại được đầy đủ. Ở mỗi nút, so tên với các khóa và đi vào cây con duy nhất có thể chứa tên đó. Tới lá thì tìm trong lá. Với một khoảng, xuống lá chứa cận dưới rồi đi dọc chuỗi lá tới khi vượt cận trên.
- *Khác chỉ mục nhiều mức:* chuỗi lá phục vụ truy vấn khoảng. Điều này suy được.

**CHÈN, TÁCH-LÁ, CHÈN-VÀO-CHA, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (`s02-10` … `s02-12`)**
- Kể lại được ở mức "lá thừa thì tách, chép khóa đầu của lá mới lên cha; cha thừa thì tách, chuyển khóa giữa lên trên". Ví dụ Lamport cho thấy Kim được chép lên còn Gold được chuyển lên.
- **Không rút ra được từ trang chiếu (`s02-12`):**
  - Cây ở lớp 0 khác cây `s02-06` ở đâu. Có nút [Califieri | Einstein | Gold] và lá [Adams, Brandt] mà tôi không thấy chúng xuất hiện từ đâu.
  - Cây sau khi chèn Lamport trông thế nào. Hình chỉ là các khung chú thích quanh cây cũ, không có cây kết quả.

**Cận chiều cao (`s02-17`)**
- Kể được: trừ gốc, mỗi nút trong chia ít nhất $\lceil n/2\rceil$ nhánh, nên số mức chỉ tăng theo log.
- **Không rút ra được từ trang chiếu (`s02-17`):**
  - Bước "> $\delta^{h_i-1}$" trong chuỗi bất đẳng thức.
  - Vì sao định lý cần $n\ge4$ trong khi định nghĩa ở `s02-07` cho $n\ge3$.

### 3. Từng công thức chính

**$b\,t_T+S\,t_S$ (`s02-01`)**
- $b$ là số khối truyền, nhân với giá mỗi lần truyền. $S$ là số lần nhảy, nhân với giá mỗi lần nhảy.
- Liền nhau thì $S=1$, rải rác thì $S=400$. Kể được.

**$\lfloor\log_2b_r\rfloor+1$ lần đọc (`s02-03`)**
- Đây là số lần chia đôi đoạn, mỗi lần một khối giá $t_S+t_T$. Kể được một phần.
- **Không rút ra được từ trang chiếu (`s02-03`):** vì sao dòng `takes` lại viết $\lceil\log_2401\rceil$.

**$\lceil\log_210\,001\rceil\cdot4{,}1$ so với $3\cdot4{,}1$ (`s02-04`)**
- Vế phải là một khối mỗi mức, đọc được từ hình.
- **Không rút ra được từ trang chiếu (`s02-04`):** vế trái là tìm nhị phân trên 10 000 khối chỉ mục dày, nên mới có số 10 001.

**$(h_i+1)(t_S+t_T)$ (`s02-15`)**
- $h_i$ nút trên đường đi cộng 1 khối bản ghi, mỗi lần đọc một nhảy và một truyền. Kể được nhờ bảng chi phí.
- **Không rút ra được từ trang chiếu (`s02-15`):**
  - Vì sao $n=20$, khi `s02-04` vừa nói một khối chứa 100 mục.
  - 10 000 là gì. $n_r$ của `takes` không có trên trang.
  - Vì sao được giả sử "ba mức trên nằm trong bộ đệm".

**$h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút (`s02-16`)**
- (1) là đường xuống lá đầu, (2) là số lá giữa (mỗi lá giữa chứa ít nhất nửa lá khóa khớp), (3) là lá cuối. Kể được.
- **Không rút ra được từ trang chiếu (`s02-16`):**
  - "3" trong $3+2+1$ ứng với nút nào trên hình `s02-09`.
  - $(4+m)\cdot4{,}1\le44$ sinh ra từ đâu: 4 nút cộng $m$ bản ghi rải rác, khi mọi khóa khớp nằm trên một lá.

**"Đọc $h_i$, ghi nhiều nhất $2h_i+1$" (`s02-14`)**
- **Không rút ra được từ trang chiếu (`s02-14`):** vì sao $2h_i+1$, và ví dụ Lamport ghi mấy nút.

**$\lceil n/2\rceil$, $\lceil(n-1)/2\rceil$, $t=\lceil(n+1)/2\rceil$ (`s02-14`)**
- Đây là số khóa hay số con của hai nửa sau khi tách.
- Muốn biết vì sao hai nửa hợp lệ, tôi phải lật về bảng `s02-07`. Kể được một phần.

**$h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (`s02-17`)**
- Cơ số là số nhánh tối thiểu, $N$ là số khóa. Kể được ý.
- Bước chứng minh thì không (xem mục 2).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | Mạch 2 không nhắc lại bài toán 1 hay mục tiêu 10 ms. Khi B+-Tree xuất hiện (`s02-06`) cũng không nhắc vai trò của nó trong hệ thật. **Lệch nhẹ.** |
| 4. Tính chất | `s02-01` … `s02-05` | (a) Trong bước 4 có cả listing, chạy tay, bất biến và chi phí của TÌM-NHỊ-PHÂN-KHỐI, tức là trộn bước 6 và bước 8 vào bước 4 (storyboard đã khai ở mục 12). (b) `s02-04` đưa vào định nghĩa chỉ mục thưa và chỉ mục nhiều mức, thực chất là một cấu trúc trung gian, không phải một tính chất. (c) Bốn tính chất không được tổng hợp ở trang nào. |
| Thuật toán phụ, vòng rút gọn | `s02-02`, `s02-03`, `s02-04` | **QUÉT thiếu** câu ý tưởng và chi phí tường minh $t_S+b_r\,t_T$. **TÌM-NHỊ-PHÂN-KHỐI thừa** so với vòng rút gọn (có chạy tay và bất biến), chấp nhận được vì nó là mốc so sánh. **Chỉ mục nhiều mức thiếu** quy tắc tra hay mã giả. Ít nhất cần một câu "chọn mục có khóa lớn nhất ≤ $v$", vì đó chính là CHỌN-CON về sau. |
| 5. Ý tưởng | `s02-06`, `s02-07` | Câu ý tưởng nằm trên trang có tiêu đề "Ví dụ" và đi sau ví dụ cây. Ý tưởng không được gắn với bốn tính chất (Mục đích có ghi nhưng mặt trang không có). |
| 6. Mã giả và chạy tay | `s02-08`→`s02-09`; `s02-10`, `s02-11`→`s02-12` | Đúng trình tự. Thiếu hai thứ: trạng thái sau Adams không được chỉ ra; cây kết quả sau Lamport không được vẽ. |
| 7. Cài đặt | `s02-13` | Đạt. |
| 8. Đánh giá | `s02-14` … `s02-17` | (a) **Tham chiếu tới trước:** `s02-15` dùng $h_i\le\lceil\log_{10}10\,000\rceil$ của ĐL 12.19, nhưng định lý tới `s02-17` mới phát biểu. (b) Tính đúng của phép chèn (`s02-14`) đứng trước tính đúng của phép tìm (`s02-15`). (c) Bất biến của phép tìm có trên trang, nhưng cách giữ nó (qua CHỌN-CON và tính chất khoảng) thì không. (d) Thiếu tốt nhất, xấu nhất, trung bình (truy vấn điểm luôn đọc đúng $h_i$ nút; chèn từ $h_i$ đọc và 1 ghi tới $2h_i+1$ ghi). (e) Thiếu bộ nhớ (nút đầy từ một nửa; số nút trong $\le10\,101$ theo NX 12.20). (f) Không có dòng gộp độ phức tạp $(h_i+1)\le\lceil\log_{\lceil n/2\rceil}N\rceil+1$. |
| 9. Cải tiến | — | Cải tiến dời sang mạch 3 là hợp lệ, nhưng không trang nào của mạch 2 nêu giới hạn để mở mạch 3 (5 khối, 20,5 ms, so với mục tiêu). |
| 10. Bài tập | `s02-18` | Đạt. |

---

## Vấn đề và đề xuất (xếp theo mức ưu tiên)

### A. Sửa trước: chỗ sinh viên không kể lại được

1. **`s02-15` và `s02-17`: tham chiếu tới trước.** Đưa `s02-17` (cận chiều cao) lên ngay sau `s02-13`. Thứ tự đánh giá đề xuất:
   - `s02-14` mới: tính đúng của phép tìm (bất biến và cách giữ);
   - `s02-15` mới: cận chiều cao;
   - `s02-16` mới: chi phí truy vấn điểm;
   - `s02-17` mới: chi phí truy vấn khoảng;
   - `s02-18` mới: tính đúng và chi phí của phép chèn.

   Bài tập lùi thành `s02-19` nếu tách được dòng bất biến ra khỏi `s02-15`. Nếu không thì giữ 19 trang bằng cách gộp: chuyển dòng "Bất biến:" của phép tìm lên `s02-09` (fragment cuối) và thêm vế "CHỌN-CON giữ bất biến vì tính chất khoảng".

2. **`s02-06`: nối ý tưởng với bốn tính chất.** Thêm một bảng nhỏ (trần 30 cho trang có hình là sát; có thể bỏ dòng "12 tên…"), hoặc đặt bảng này ở trang tiêu đề `s02-00` dưới dạng dải bốn ô:

   | Tính chất | B+-Tree dùng nó thế nào |
   |---|---|
   | định vị đắt | mỗi nút một khối, ít mức |
   | tệp xếp theo khóa | khóa trong nút xếp tăng, chọn đúng một con |
   | khối chứa nhiều mục | khoảng 100 nhánh mỗi lần đọc |
   | tệp thay đổi | nút nửa đầy, tách thay khối tràn |

   Thêm một câu đối chiếu với `s02-05`: "Lá đầy thì tách đôi, không có khối tràn."

3. **`s02-05`: khôi phục khẳng định "TÌM-NHỊ-PHÂN-KHỐI trả 'không có'".** Ghi chú NX 12.8 viết: "Thuật toán 12.6 dừng ở khối 2 và báo không có; phép tìm đúng phải theo con trỏ". Quyết định bỏ nhãn "không thấy" làm mặt trang lệch với ghi chú và làm mất lý do cần cấu trúc mới.
   - Nhãn đường nét đứt: "TÌM-NHỊ-PHÂN-KHỐI: không có". Dùng tên thủ tục thay cho "12.6", vì số hiệu ghi chú không phải tên sinh viên thấy ở listing.
   - Nhãn đường nét liền: "theo con trỏ: +1 khối".

4. **`s02-12`: hai trạng thái bị khuất.**
   - **Lớp 0:** viền nhạt hai chỗ đổi so với `s02-06` (lá [Adams, Brandt], [Califieri, Crick] và khóa Califieri ở cha), nhãn "sau Adams: tách lá, chép Califieri". Không cần vẽ thêm cây.
   - **Cây kết quả:** đưa cây sau Lamport (gốc [Gold | Mozart]; ba nút trong [Califieri | Einstein], [Kim], [Srinivasan]; bảy lá) sang trang tính đúng của phép chèn (`s02-14` hiện tại, đang không có hình). Bảng "Thủ tục | Chia | Giữ" khi đó được kiểm ngay trên cây này: hai lá mới 2 và 2 khóa, hai nút trong 3 và 2 con, gốc 3 con. Cách này đồng thời giảm nguy cơ R1 vì không cần chen cây kết quả vào `s02-12`.
   - **Nhãn "thừa 1":** ở lượt 2 ("lá tạm 4 khóa, thừa 1") và lượt 4 ("cha tạm 5 con, thừa 1"), để gieo trước bất biến "nút đang xét thừa nhiều nhất một khóa hay một con trỏ".

5. **`s02-03`: một công thức cận, ba con số so sánh.**
   - Viết dòng `takes` là $\lfloor\log_2400\rfloor+1=8+1=9$, bỏ 401.
   - Dòng đầu thêm "> 4,4 ms của quét" để thấy hai chiều: trên 4 khối tìm nhị phân chậm hơn, trên 400 khối nhanh hơn.
   - Dòng bất biến thêm vế giữ: "mỗi lần thu hẹp chỉ bỏ khối không thể chứa $v$".
   - Ô "Bước" của bảng vết ghi cả phép so: "$v>$ Kmax: $lo\leftarrow3$", giống bảng của ghi chú. Hiện phép so chỉ có trong mô tả fragment.

6. **`s02-02`: hoàn tất vòng rút gọn của QUÉT.** Thêm vào câu đầu: "QUÉT đọc liền mọi khối: $t_S+b_r\,t_T$, 44 ms trên `takes`; TÌM-NHỊ-PHÂN-KHỐI dùng thứ tự khóa để bỏ nửa đoạn."

7. **`s02-04`: số liệu gây nhầm.**
   - Ghi rõ vế trái "tìm nhị phân trên 10 000 khối chỉ mục dày" (đây là nguồn của 10 001).
   - Đổi cách viết vế phải để 12,3 ms không bị đọc nhầm thành số của tìm nhị phân trên 4 khối, ví dụ thêm nhãn "3 mức".
   - Thêm câu quy tắc: "Chọn mục có khóa lớn nhất không vượt $v$". Sau đó ở `s02-08` thêm chú thích "CHỌN-CON: cùng quy tắc ở mỗi nút".

8. **`s02-15` (hay trang chi phí truy vấn điểm sau khi đổi thứ tự): nguồn của các số.**
   - Ghi "$n_r=10\,000$ bản ghi; bậc $n=20$ (giả định của ví dụ)", để sinh viên không đối chiếu sai với "100 mục mỗi khối".
   - Cho giả thiết bộ đệm một lý do: "nút trong ít, $\le1+n+n^2$" (NX 12.20).

9. **`s02-16`: nối công thức với hình chạy tay.**
   - Viết vế thay số theo nhãn a–d của `s02-09`: "(1) đường a: 3 nút; (2) lá c: 1 ≤ 2; (3) lá d: 1".
   - Thêm câu cho dòng $(4+m)$: "không phân cụm, khóa khớp trên 1 lá: 4 nút + $m$ bản ghi rải rác, so với quét 44 ms".
   - Nối ngược về `s02-01`: $m$ bản ghi rải rác chính là kịch bản 1 640 ms thu nhỏ.

10. **`s02-14` (trang chèn): thay số cho chi phí chèn.** "Lamport: đọc 3, ghi 5 (2 lá, 2 nút trong, gốc) $\le2\cdot3+1=7$." Thêm cột "Cho phép, $n=4$" vào bảng "Thủ tục | Chia | Giữ" (lá 2–3 khóa, nút trong 2–4 con), để sinh viên không phải lật về `s02-07`.

11. **`s02-17`: hoàn thiện bước chứng minh.** Thay dòng $\delta$ bằng dòng thay số $n=4$ khớp hình: "$N\ge2\cdot2^{h_i-2}\cdot2=2^{h_i}$: 4, 8, 16". Ghi một vế ngắn "cần $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$, đúng khi $n\ge4$", để giải thích chỗ lệch $n\ge3$ của định nghĩa.

### B. Bổ sung bước đánh giá và lối sang mạch 3

12. **Tốt nhất, xấu nhất, bộ nhớ.** Một dòng trên trang chi phí truy vấn điểm: "Mọi truy vấn điểm đọc đúng $h_i$ nút: tốt nhất bằng xấu nhất." Một dòng trên trang chèn: "Tốt nhất: $h_i$ đọc, 1 ghi; xấu nhất: $2h_i+1$ ghi, cây cao thêm 1." Bộ nhớ: "mỗi nút đầy ít nhất nửa: chỉ mục chiếm không quá khoảng 2 lần mức tối thiểu" (diễn đạt lại từ định nghĩa độ đầy, không đưa số mới).

13. **Giới hạn để mở mạch 3.** Đặt ở cuối trang chi phí truy vấn điểm, hoặc ở fragment cuối nếu trang đó thành trang có hình: "Truy vấn điểm vẫn đọc $h_i+1=5$ khối, 20,5 ms, chưa đạt 10 ms khi bộ đệm rỗng."

14. **Ứng dụng.** Một dòng trên `s02-10`: "Hệ quản trị tạo B+-Tree trên khóa chính và tra nó ở mỗi lần chèn để kiểm không trùng." Dòng này giải thích luôn giả thiết "$v$ chưa có" của CHÈN.

### C. Nhất quán giữa hai tệp storyboard

- **`s02-01`:** tiêu đề "40 lần truyền", mặt trang "41 lần truyền liền", tỉ số mục tiêu 37. Đề xuất đặt tiêu đề "Một lần đọc ngẫu nhiên tốn bằng 41 lần truyền liền" (khớp §2.1) và dành 37 cho tỉ số cả tệp. Bảng công thức ở phần chung (mục 4) cũng ghi "Trực quan … 40 lần", trong khi mặt trang mạch 2 không có dòng "Trực quan." nào.
- **`s02-03`:** phần chung mục 5 liệt kê hình `binary-search-run-0..3.svg` ("mới"), còn storyboard mạch ghi "Hình: không". Đề xuất dùng hình: hàng bốn khối với ngoặc $[lo,hi]$ thu dần $[1,4]\to[3,4]\to[4,4]$, khối giữa viền đậm, Kmin và Kmax ghi dưới khối. Lớp 0 có thể kế thừa bố cục của `s01-07` để nối với mạch 1. Bảng vết khi đó rút còn ba cột (Vòng, mid, Bước), và hai dòng chi phí chuyển xuống ghi chú hay sang trang khác để giữ trần 30.
- **`s02-12`:** phần chung tả lớp hình là "một hàng trạng thái bên dưới", storyboard mạch tả là "khung chú thích quanh cây, không vẽ lại cây". Cần chọn một. Đề xuất chọn hàng trạng thái bên dưới (lá tạm, hai lá, cha tạm, hai nút trong, gốc), mỗi ô một nhãn thủ tục: dễ đọc theo thứ tự hơn, và cây gốc không bị che.

### D. Hình đề xuất thêm

- **Trang chi phí truy vấn điểm, thanh "đích đến".** Bốn thanh ngang cùng tỉ lệ cho một truy vấn trên `takes`:
  - QUÉT 44 ms;
  - TÌM-NHỊ-PHÂN-KHỐI 36,9 ms;
  - B+-Tree, bộ đệm rỗng, 20,5 ms;
  - B+-Tree, ba mức trên trong bộ đệm, 8,2 ms.

  Thêm một vạch dọc nét đứt "mục tiêu 10 ms". Mỗi thanh chia hai màu: phần định vị (term-b) và phần truyền (term-a). Đây là câu trả lời của mạch, hiện chưa có hình nào thể hiện.
- **`s02-06`, hai hình nhỏ cạnh nhau** (nếu bỏ khung phóng): trái là chỉ mục nhiều mức tĩnh có khối tràn (thu nhỏ từ `s02-05`), phải là B+-Tree với một lá vừa tách. Nhãn "tràn: +1 lần nhảy" đối với "tách: vẫn 1 khối mỗi mức".

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 6,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard Mạch 1 "Mở đầu", Bài 03

## Kể lại như sinh viên

*Phần này chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s01-01` … `s01-12`.*

### 1. Ý đồ của phần này

Đồ thị web có một tỷ trang và khoảng mười tỷ liên kết. Phần này đặt hai câu hỏi. Thứ nhất, chấm điểm từng trang chỉ dựa vào liên kết thế nào. Thứ hai, tính điểm thế nào khi một máy không giữ nổi dữ liệu (`s01-05`). Phần đi từ cách ngây thơ là đếm liên kết vào. Cách này hỏng, nên chuyển sang quy tắc "chia điểm" trên đồ thị bốn trang. Sau đó phần cho thấy lưu ma trận cho một tỷ trang là không thể, và kết bằng các hệ thống thật dùng hai bài toán.

Chỗ sinh viên không kể được:
- **Vì sao chỉ dùng liên kết mà không dùng nội dung trang:** không rút ra được từ trang chiếu (`s01-05`, `s01-06`). Ghi chú mở bằng thư rác theo từ (chép "movie" hàng nghìn lần, chữ trùng màu nền), nhưng ví dụ này không lên trang nào.
- **"Ma trận $n\times n$" ở `s01-05` là ma trận gì:** không rút ra được từ trang chiếu (`s01-05`, `s01-11`). Cả mạch không có ma trận nào. Ma trận liên kết chỉ xuất hiện ở `s02-01`.
- **Sau một vòng chia điểm thì đã có đáp án chưa:** không rút ra được từ trang chiếu (`s01-09`, `s01-12`). Không trang nào nói $(3/8,5/24,5/24,5/24)$ là đáp số hay chỉ là một bước. Cũng không trang nào nói lặp thêm thì điểm còn đổi (A thành $5/16$). Đây là nhịp nối 1 → 2 đã ghi ở `storyboard-chung.md`, nhưng mạch 1 không đưa nó lên mặt trang.

### 2. Các phương pháp xuất hiện

**(a) Đếm liên kết vào** (`s01-07`)
- *Ý tưởng:* trang nào được nhiều trang trỏ tới thì quan trọng.
- *Từng bước:* đếm số mũi tên đi vào mỗi trang, chia cho tổng số mũi tên, rồi xếp theo số đó.
- *Vì sao không giải được:* bốn trang đều có hai liên kết vào nên đồng hạng. Một cụm một triệu trang giả có thể đẩy trang X lên đầu.
- *Chỗ thiếu:* sinh viên thấy cách này hỏng, nhưng không thấy nó bỏ qua điều gì. Trên đồ thị có sẵn chi tiết đó: C chỉ trỏ tới A, còn B chia sự chú ý cho A và D. Không rút ra được từ trang chiếu (`s01-07`). Dòng "Kết luận" chỉ nói điểm phụ thuộc *điểm* của nguồn, không nói tới *số đích* của nguồn.

**(b) Quy tắc chia điểm, một vòng** (`s01-08`, `s01-09`)
- *Ý tưởng:* mỗi trang chia đều điểm của mình cho các trang nó trỏ tới. Điểm mới của một trang là tổng các phần nó nhận.
- *Từng bước:* mọi trang bắt đầu với $1/4$. A có ba đích nên gửi $1/12$ qua mỗi mũi tên. B và D gửi $1/8$ qua mỗi mũi tên. C gửi cả $1/4$ cho A. Rồi mỗi trang cộng các phần nhận: A được $3/8$, ba trang còn lại mỗi trang $5/24$. Tổng vẫn bằng 1.
- *Vì sao giải được:* A đứng đầu, nên bốn trang không còn đồng hạng.
- *Chỗ không kể được:*
  - Vì sao A đứng đầu, tức mũi tên C → A mang gấp đôi B → A: không rút ra được (`s01-09` chỉ ghi số).
  - Vì sao tổng vẫn bằng 1: không rút ra được (`s01-09`).
  - Mọi trang phải dùng điểm *cũ* cùng lúc (tính đồng bộ): không rút ra được. Một sinh viên tính lần lượt A, B, C, D và dùng ngay điểm vừa tính sẽ được tổng $9/8$.
- *Khác (a) ở đâu:* liên kết không còn ngang giá. Giá trị của nó tùy vào điểm của nguồn và số đích của nguồn. Ý thứ hai chỉ hiện ngầm trong phép chia.

**(c) "Chỉ lưu các cạnh"** (`s01-11`)
- Đây chưa phải phương pháp mà chỉ là kết luận: ma trận đặc cần $8\cdot10^{18}$ byte nhưng chỉ $10^{-8}$ số ô khác 0, nên chỉ lưu các cạnh.
- Lưu cạnh dưới dạng gì, lớn cỡ nào: không rút ra được. Mạch 4 sẽ trả lời, nên chấp nhận được.
- Vì sao hai véc-tơ $1{,}6\cdot10^{10}$ byte "quá một máy thường": không rút ra được từ trang chiếu (`s01-10`, `s01-11`). 16 GB vừa một máy tính xách tay khá. Ghi chú định nghĩa bài toán 2 bằng giới hạn $B_{\max}<16n$, nhưng giới hạn này không lên trang.

### 3. Các công thức chính

- **$z_i=\sum_{j\to i}r_j/d_j$** (`s01-09`):
  - $r_j$ là điểm của nguồn, $d_j$ là số đích của nguồn (có nhãn). Thương $r_j/d_j$ là phần qua một mũi tên.
  - Dấu tổng trên $j\to i$ cộng mọi phần đổ về $i$. Sinh viên ghép được nhờ dòng "Trực quan: chia tại nguồn, cộng tại đích", dù dấu tổng không có nhãn.
  - Dòng thay số $z_{\mathrm A}=\tfrac{1/4}{2}+\tfrac{1/4}{1}$ không ghi số hạng nào từ B, số hạng nào từ C. Sinh viên phải tự dò lại hình.
  - Kể lại được, với một lỗ: $r$ là điểm cũ, đọc mà không ghi đè (`s01-09`).
- **$8n^2$** (`s01-11`): "$n^2$" là số ô thì kể được. "8" là 8 byte một số thực thì không rút ra được từ trang chiếu (`s01-11`).
- **$16n$** (`s01-11`): hai véc-tơ nhân với 8 byte. Lại thiếu "8 byte một số".
- **$m/n^2$** (`s01-11`): tỉ lệ ô khác 0. Mỗi cạnh ứng với một ô khác 0 của ma trận nào? Không rút ra được, vì ma trận chưa được định nghĩa. Trong bảng, số này nằm ở cột "Byte" dù không phải số byte.
- **$I$, $H$** (`s01-02`, `s01-10`): byte vào Map và vào Reduce, nhắc lại từ Bài 02. Kể được.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ phải đi bước 1–3 (bài toán, ví dụ, ứng dụng) cho hai bài toán. Các bước 4–10 thuộc mạch 2–5. Các chỗ lệch:

| # | Trang | Lệch | Mức |
|---|---|---|---|
| L1 | `s01-10` → `s01-12` | **Ứng dụng của bài toán 1 bị tách khỏi bài toán 1.** Thứ tự hiện tại là bài toán 1, ví dụ 1, bài toán 2, ví dụ 2, rồi ứng dụng chung. Trình tự đúng là bài toán 1, ví dụ 1, *ứng dụng 1*, rồi mới tới bài toán 2. | chính |
| L2 | `s01-12` | **Phát biểu tính chất trước khi lập.** Dòng "Kết luận: một vòng là một phép nhân ma trận–véc-tơ" là Mệnh đề 03.4, tức bước 4 (tính chất) của mạch 2, có chứng minh ở đó. Ở mạch 1 chưa có ma trận nào. | chính |
| L3 | `s01-12` | **Ứng dụng dùng nội dung của cải tiến.** Các tham số `alpha`, `dampingFactor` 0,85 và `resetProb` là hệ số $\beta$ của bước dịch chuyển (mạch 3, cải tiến). Sinh viên gặp "0,85" mà không biết nó là gì. Cột "Dùng gì" liệt kê tham số, không nêu *vai trò* của thuật toán trong hệ thống. | chính |
| L4 | `s01-12` | **Hàng "MMDS §5.2" là sách, không phải hệ thống thật.** Ý "cỡ 50 phép nhân" là của máy tìm kiếm web và nên ghi như vậy. | phụ |
| L5 | `s01-06`, `s01-09` | **Bài toán 1 thiếu tiêu chí cho đầu ra.** `s01-06` chỉ đòi $r\ge0$, $\sum r_i=1$. Véc-tơ đều $1/4$ thỏa cả hai, và ghi chú có nói điều này, nhưng trang thì không. Ví dụ `s01-08`/`s01-09` cho một vòng, không cho "đầu ra mong muốn" của bài toán, cũng không có dòng thứ tự "A đứng đầu, B, C, D đồng hạng" như ghi chú. Bài toán chỉ thành rõ khi nói: cần điểm mà một vòng chia điểm giữ nguyên. | chính |
| L6 | `s01-10` | **Đầu ra của bài toán 2 dùng khái niệm của mạch 3.** "rồi điểm mới" ám chỉ $\beta z+c$, chưa có. Phần "Mô hình" bỏ đúng giới hạn tạo ra bài toán ($B_{\max}<16n$, ghi chú §1.2). | chính |
| L7 | `s01-08`/`s01-09` | **Ý tưởng của thuật toán chính đặt sẵn ở bước "ví dụ".** Quy tắc chia điểm (Đ 03.2) là ý tưởng của phép lặp lũy thừa. Ghi chú cũng đặt ở §1.1 nên chấp nhận được, với điều kiện mạch 2 không kể lại như ý tưởng mới mà mở bằng tính chất (ma trận liên kết). Cần ghi rõ quyết định này ở mục 12. | ghi nhận |
| L8 | `s01-09` | **Ví dụ tính tay hiện số, nhưng hình hiện một lần.** Fragment chỉ áp cho ba khối chữ. Hình `chia-diem-ket-qua-slide.svg` hiện toàn bộ cả hai pha "chia" và "cộng". Mạch 1 không có mã giả nên không vi phạm "chạy tay sau mã giả", nhưng làm lệch tinh thần "số liệu và hình hiện dần". | phụ |
| L9 | `s01-12` / storyboard chung mục 0.9 | **Câu hỏi của mạch được trả lời bằng chính nó.** "Điểm thế nào lấy từ liên kết?" được trả lời ở `s01-12` bằng "điểm lấy từ liên kết". Câu trả lời thật nằm ở `s01-09`. | phụ |

Không thấy lệch khác ở mạch 1: không có trang mã, không có đánh giá hay cải tiến đặt sai chỗ.

---

## Góp ý theo trang, từ góc nhìn sinh viên

### `s01-05` Vấn đề trung tâm
- **Vấn đề:** "khi một máy không giữ nổi ma trận $n\times n$" nhắc tới một ma trận chưa ai thấy.
- **Đề xuất:** đổi thành "khi một máy không giữ nổi đồ thị và các véc-tơ điểm". Số từ gần như không đổi (35, trần 40). Ma trận để mạch 2 giới thiệu.

### `s01-06` Bài toán xếp hạng
- **Vấn đề:** thiếu động cơ "vì sao dùng liên kết" (L5) và thiếu lý do "tổng bằng 1".
- **Đề xuất:**
  - Bỏ dòng liệt kê cạnh. Storyboard đã cho phép bỏ vì hình mang đủ cạnh, nên được khoảng 10 từ.
  - Thêm một dòng: "Xếp theo từ trong trang dễ bị lừa: chép từ khóa, chữ trùng màu nền. Liên kết do trang *khác* đặt."
  - Đổi đầu ra thành "véc-tơ điểm $r$ (đọc như phân phối), …".
  - Số từ vẫn ≤ 30.

### `s01-07` Đếm liên kết vào
- **Vấn đề:**
  - "bốn trang đồng hạng $1/4$" bỏ qua bước chia tổng 8.
  - "Kết luận" chỉ có một trong hai yếu tố.
  - Sinh viên không thấy đếm liên kết vào *bỏ qua* điều gì.
- **Đề xuất mặt trang (≤ 30 từ):**
  - "Bậc vào (in-degree) đều là 2; chia tổng 8: mỗi trang $1/4$, đúng véc-tơ đều."
  - "Cụm thao túng (spam farm) $10^6$ trang giả trỏ tới X: X có bậc vào $10^6$."
  - "**Kết luận:** giá trị một liên kết cần theo điểm của nguồn và số đích của nguồn."
- **Hình đề xuất** (sửa `lien-ket-vao-slide.svg`):
  - Nửa trái là đồ thị bốn trang. Tô đậm hai cạnh vào A: B → A có nhãn "B chia đôi", C → A có nhãn "C dồn hết". Mỗi nút ghi "vào: 2".
  - Nửa phải giữ nguyên: X với các nút xám, nhãn "10⁶ trang giả".
  - Fragment hai lượt (mạch mở đầu được phép): lượt 1 nửa trái, lượt 2 nửa phải. Hai lỗi tách thành hai nhịp.
- **Lưu ý trung thực:** không nên hàm ý rằng PageRank miễn nhiễm cụm thao túng. MMDS §5.4 cho thấy cụm thao túng vẫn khuếch đại được PageRank. Câu của ghi chú, "một trang khó tự nâng điểm", là cách nói đúng mức. Ghi chú diễn giả có thể nêu: theo quy tắc chia điểm, trang giả không được ai trỏ tới nhận 0 sau một vòng.

### `s01-08` Câu hỏi
- **Vấn đề:** hình đặt "?" trên cạnh ra của B và C, còn cạnh A → C, A → D và các cạnh của D không ghi gì. Sinh viên sẽ hỏi vì sao chọn B và C.
- **Đề xuất:** mọi cạnh đều mang "?" mờ, riêng A → B viền đậm. Bốn phương án hiện tại tốt:
  - (B) $1/8$ là chia theo bậc vào của đích. Ghi chú nêu đúng cách sai này.
  - (C) $1/16$ là chia cho $n$.
  - (D) $1/4$ là không chia.

### `s01-09` Lời giải, trang trọng tâm của mạch
- **Vấn đề:** thiếu điểm then chốt "C → A nặng gấp đôi B → A", thiếu tính đồng bộ và thiếu thứ tự kết quả. Hình tĩnh (L8). Việc "tính $z_{\mathrm B}$" của sinh viên vô nghĩa khi $z_{\mathrm B}$ hiện cùng lúc với công thức.
- **Đề xuất mặt trang:**
  - **Fragment 1:** "**Lời giải:** (A) $1/12$: A trỏ 3 trang. (B) chia theo bậc vào của B, cách này trả lại đồng hạng."
  - **Fragment 2:**
    - Công thức có nhãn như cũ.
    - Dòng thay số có chú thích dưới từng số hạng: $z_{\mathrm A}=\underbrace{\tfrac{1/4}{2}}_{\text{từ B}}+\underbrace{\tfrac{1/4}{1}}_{\text{từ C}}=\tfrac38$.
    - Lời giảng dừng để lớp tính $z_{\mathrm B}$.
  - **Fragment 3:** "$z_{\mathrm B}=z_{\mathrm C}=z_{\mathrm D}=\tfrac5{24}$: A đứng đầu, B, C, D đồng hạng."
  - **Fragment 4:** "**Trực quan.** Mọi trang dùng điểm cũ; mỗi trang chia hết điểm nên tổng vẫn 1."
  - Đưa "chia tại nguồn", "cộng tại đích" thành nhãn hình (≤ 5 âm tiết, không tính từ) để giữ trần 30.
- **Hình đề xuất** (`chia-diem-ket-qua-run-0..2.svg`, `figure.handrun-stack`):
  - *Lớp 0:* bốn nút, mỗi nút "1/4".
  - *Lớp 1, nhãn "chia tại nguồn":* tám cạnh ghi phần mang theo: A → · "1/12", B → · "1/8", C → A "1/4", D → · "1/8". Hai cạnh vào A viền đậm, cạnh C → A có nhãn "× 2".
  - *Lớp 2, nhãn "cộng tại đích":* mỗi nút ghi điểm mới (A "3/8", B, C, D "5/24"). Góc phải có cụm bốn cột nhỏ "trước" (bốn cột $1/4$) và "sau" ($3/8$ và ba cột $5/24$), nhãn "tổng 1".
  - Cụm cột dùng chung ngôn ngữ hình với `lap-bon-trang-run` ở `s02-06`, để sinh viên nhận ra ngay rằng mạch 2 chỉ lặp lại hình này.

### `s01-10` Bài toán tính một vòng trên đồ thị lớn
- **Vấn đề:** L6.
- **Đề xuất:**
  - "**Đầu ra:** véc-tơ $z$ của một vòng chia điểm." Bỏ "rồi điểm mới".
  - "**Mô hình:** cụm máy, MapReduce; mỗi tác vụ giữ không quá $B_{\max}$ byte, $B_{\max}<16n$; đếm byte $I$, $H$."
  - Bỏ lặp $n=10^9$, $m\approx10^{10}$ đã có ở `s01-05`, ghi "đồ thị một tỷ trang" theo quy ước ví dụ xuyên suốt.

### `s01-11` Ma trận đặc của một tỷ trang
- **Vấn đề:**
  - "8" không giải thích.
  - Cột "Byte" chứa tỉ lệ $10^{-8}$.
  - "quá một máy thường" không có căn cứ.
  - Không có hình, dù đây là chỗ một hình cảm nhận độ thưa đáng giá hơn bảng.
- **Đề xuất mặt trang:**
  - Một dòng "**Giả thiết:** một số thực 8 byte."
  - Bảng hai cột `Đại lượng | Byte`: ma trận đặc $8\cdot10^{18}$; hai véc-tơ $1{,}6\cdot10^{10}$; bộ nhớ một tác vụ (giả sử) $4\cdot10^9$. Số $4\cdot10^9$ trùng giả định của mạch 4–5, nên cả bài dùng một số.
  - Tỉ lệ ô khác 0 bỏ khỏi bảng, đưa vào kết luận: "**Kết luận:** chỉ $10^{-8}$ số ô khác 0, nên chỉ lưu cạnh; hai véc-tơ vẫn vượt một tác vụ."
- **Hình đề xuất** (thay bảng, trần 30):
  - Trái là lưới $4\times4$ "ai trỏ tới ai" của đồ thị bốn trang, 8 ô chấm đen (một nửa số ô), cột là nguồn, hàng là đích, không ghi giá trị. Lưới này chuẩn bị cho `s02-01`.
  - Phải là ba thanh ngang trên trục log byte: "ma trận đặc" $8\cdot10^{18}$, "hai véc-tơ" $1{,}6\cdot10^{10}$, vạch dọc đứt "một tác vụ (giả sử)" $4\cdot10^9$.
  - Chú thích dưới lưới: "bốn trang: 8/16 ô; một tỷ trang: 1 ô trên $10^8$."
  - Hình này trả lời luôn câu "ma trận $n\times n$ là gì" ở `s01-05`.
  - Cần phân biệt với `dung-luong-slide.svg` ở `s04-02`: hình đó so ma trận đặc với *danh sách liên kết ra*, còn hình này so ma trận đặc với *véc-tơ và bộ nhớ một tác vụ*.

### `s01-12` Ứng dụng
- **Vấn đề:** L1–L4, L9.
- **Đề xuất:** tách thành hai trang theo cấu trúc ở mục kế tiếp. Cột thứ ba đổi thành "Vai trò của thuật toán".

---

## Đề xuất cấu trúc lại: vẫn 12 trang, phần giảng giữ 70/72

| Vị trí | Trang | Nội dung | Ước số từ |
|---|---|---|---|
| 1–5 | `s01-01` … `s01-05` | khung NT11 (sửa `s01-05` như trên) | như cũ |
| 6 | `s01-06` | Bài toán 1 (thêm động cơ thư rác theo từ, bỏ dòng cạnh) | ≤ 30 |
| 7 | `s01-07` | Phi ví dụ, hai fragment, hình sửa | ≤ 30 |
| 8 | `s01-08` | Câu hỏi | 30 |
| 9 | `s01-09` | Lời giải, bốn fragment, hình ba lớp | ≤ 30 |
| 10 | **`s01-10` mới: Ứng dụng của bài toán xếp hạng** | Xem chi tiết dưới bảng. | ≤ 30 |
| 11 | `s01-11` (cũ `s01-10`) | Bài toán 2, có $B_{\max}$ | ≤ 40 |
| 12 | **`s01-12` mới: Ví dụ và ứng dụng của bài toán 2** | cũ `s01-11` có hình, cộng một dòng "**Ứng dụng:** Spark GraphX tính mỗi vòng một lượt trên cụm; máy tìm kiếm web cần cỡ 50 vòng mỗi lần tính." Kết luận: "mạch 4–5 chia một vòng cho nhiều tác vụ." | ≤ 30 (có hình). Nếu đo vượt, bỏ dòng "Giả thiết" và để "8 byte" thành nhãn trục hình. |

**Chi tiết trang 10 (`s01-10` mới):**
- Hình đường ống ngang ba ô: "truy vấn", "trang có từ", "xếp theo điểm". Ô cuối có hai mũi tên vào, "PageRank" và "vị trí từ" (MMDS §5.1.6, ghi chú §1.1).
- Hai dòng ứng dụng: Google Search dùng PageRank là một tín hiệu trong các hệ thống xếp hạng lõi; NetworkX và Neo4j xếp hạng nút của đồ thị trong bộ nhớ hay trong cơ sở dữ liệu đồ thị.
- **Kết luận:** "một vòng đổi điểm (A: $\tfrac14\to\tfrac38\to\tfrac5{16}$); cần điểm mà một vòng giữ nguyên."
- Câu kết luận này vừa hoàn tất bài toán (L5) vừa là nhịp nối 1 → 2.

**Ngân sách trang:**
- Không thêm trang. Trang ứng dụng chung `s01-12` được tách thành hai nửa:
  - nửa "bài toán 1" thành trang 10 mới;
  - nửa "bài toán 2" *gộp* vào trang ví dụ ma trận đặc (cũ `s01-11`), thành trang 12.
- Mạch 1 vẫn 12 trang, phần giảng vẫn 70 trên trần 72.
- Mỗi bài toán có đúng một lần ứng dụng.
- Tham số `alpha`, `dampingFactor`, `resetProb` rời khỏi mạch 1. Giá trị 0,85 chỉ nêu như giá trị thường gặp của $\beta$ khi $\beta$ được định nghĩa ở `s03-07`, không lặp tên hệ thống, để không tính là ứng dụng lần hai.

**Sửa nhỏ ở `storyboard-chung.md`:**
- Bảng thuật ngữ ghi "ma trận đặc" lần đầu ở `s01-10`, thực tế là `s01-11` (theo cấu trúc mới là `s01-12`).
- Mục 0.9 và bảng mạch: trang trả lời câu hỏi của mạch 1 nên là `s01-09` (quy tắc) và `s01-10` mới (kết luận), không phải "điểm lấy từ liên kết".

---

## Thứ tự ưu tiên sửa

1. **`s01-09`:** thêm C → A gấp đôi B → A, tính đồng bộ, thứ tự kết quả, và hình ba lớp. Đây là chỗ duy nhất sinh viên thấy thuật toán chạy.
2. **`s01-12` cũ:** tách theo L1, bỏ L2 và L3. Kết mạch bằng "một vòng đổi điểm, cần điểm không đổi".
3. **`s01-10` cũ:** thêm $B_{\max}<16n$, bỏ "rồi điểm mới".
4. **`s01-11` cũ:** thêm "8 byte", sửa cột Byte, thay bảng bằng hình lưới và thanh log.
5. **`s01-05`, `s01-06`, `s01-07`:** động cơ thư rác theo từ, bỏ "ma trận $n\times n$", kết luận nêu hai yếu tố.

---

## Chấm điểm

Storyboard chung miễn cho mạch 1 ba tiêu chí: Hiểu trực quan thuật toán, Trực quan hóa, và Từ lý thuyết đến thuật toán. Theo yêu cầu, tôi vẫn chấm cả bảy tiêu chí. Hai tiêu chí đầu dưới 9 vì mục Kể lại có các chỗ "không rút ra được" (ở ý 1 và ý 2). Liên kết ví dụ–toán dưới 9 vì ý 3 chưa đủ: thiếu "8 byte" và ma trận chưa được định nghĩa.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

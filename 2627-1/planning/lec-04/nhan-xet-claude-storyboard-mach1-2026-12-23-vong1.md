# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard Mạch 1 — Mở đầu, Bài 04 (`s01-01` … `s01-12`)

## Kể lại như sinh viên

*Tôi là sinh viên mới học phần này. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của 12 trang.*

### 1. Ý đồ của phần này

Bài 03 cho mỗi trang một điểm PageRank chung cho mọi người. Bài này hỏi liên kết còn cho được những điểm nào khác, và tốn bao nhiêu phép toán, bao nhiêu byte (`s01-05`). Có ba lý do cần điểm khác:
- người tìm "jaguar" về xe và người tìm về động vật cần hai thứ tự khác nhau (`s01-06`);
- chỉ một bình luận trên trang C đã đưa trang Y của người dựng rác lên đầu, gấp 3 lần A (`s01-09`);
- trang danh mục cần một điểm riêng cho vai trò dẫn đường (`s01-10`).

Mạch đi từ PageRank của Bài 03 (`s01-02`) tới ba bài toán, mỗi bài có một ví dụ, rồi tới một bảng ứng dụng (`s01-12`).

Có hai chỗ tôi **không rút ra được từ trang chiếu**:
- (`s01-01`, `s01-04`) Bìa hứa "ba cách xếp hạng mới". Trang Nội dung lại có năm mạch nội dung: theo chủ đề, ghép, TrustRank, khối lượng rác, HITS. Tôi không biết cách nào ứng với bài toán nào. Tôi cũng không biết "đổi nơi dịch chuyển" giải bài toán rác như thế nào.
- (`s01-04`, `s01-05`) Không trang nào cho thấy vì sao lại đi theo thứ tự chủ đề, rồi rác, rồi hai vai trò, và các bài toán nối với nhau ra sao.

### 2. Các phương pháp xuất hiện

**PageRank của Bài 03 (`s01-02`)**
- Ý tưởng: lặp $F$ bắt đầu từ $u$ cho tới điểm cố định duy nhất $r^*$.
- Từng bước làm gì: **không rút ra được từ trang chiếu (`s01-02`)**. Trang chỉ có công thức. Trang không nói $\beta$, $\bar M$, $u$ là gì, cũng không nói vì sao mỗi vòng tốn $4n+\ell$ phép toán.

**Lưu một véc-tơ cho mỗi người dùng (`s01-06`)**
- Ý tưởng: mỗi người giữ sẵn một thứ tự riêng.
- Vì sao hỏng: tốn $8\cdot10^{18}$ byte.
- Điều tôi không biết: véc-tơ đó chứa gì và tính bằng cách nào. Trang chỉ ghi "$8n$ byte cho mỗi người". Chỗ này **không rút ra được (`s01-06`)**.

**PageRank theo chủ đề (`s01-07`)**
- Tôi chỉ thấy kết quả: "dịch chuyển về S" nâng B, D lên 0,281 và hạ C xuống 0,181.
- Nếu nhớ Bài 03, tôi đoán được: người lướt nhảy ngẫu nhiên vào S thay vì vào trang bất kỳ.
- Khác PageRank ở đâu: chỉ khác nơi nhảy tới. Tôi đoán được điều này nhờ bìa ("đổi nơi dịch chuyển").
- **Không rút ra được (`s01-07`)**:
  - vì sao A vẫn 0,257 dù A không thuộc S;
  - vì sao C giảm;
  - "cao gần S" trong Đầu ra của `s01-06` nghĩa là gì;
  - S là tập *trang* hay tập *chủ đề*. Tên "tập chủ đề" dễ khiến tôi hiểu S = {xe, động vật}.

**Cụm thao túng (`s01-08`, `s01-09`)**
- Ý tưởng: người dựng rác tạo các trang trỏ qua lại với một trang đích.
- Tôi thấy kết quả: Y đứng đầu với 0,310.
- **Không rút ra được (`s01-08`, `s01-09`)**: vì sao vài trang trỏ qua lại lại thắng được A, trong khi A nhận liên kết từ B và C. Điểm đi vòng Y → P → Y không được nói ra. Phần điểm dịch chuyển mà mỗi trang hỗ trợ nhận rồi đẩy về Y cũng không được nói ra.
- **Không rút ra được (`s01-08`)**: ba vùng "không thể tác động / có thể tác động / trang sở hữu" ứng với loại trang nào ngoài đời, và ứng với trang nào trong đồ thị bảy trang.

**Phát hiện rác: TrustRank, khối lượng rác (`s01-03`, `s01-04`, `s01-12`)**
- Chỉ có tên. **Không rút ra được (`s01-08`, `s01-12`)**:
  - đầu vào của bài toán là gì. Trang không nhắc tới một tập trang tốt đã kiểm;
  - TrustRank và khối lượng rác là gì, mà bảng ứng dụng đã ghi là "điểm dùng".

**HITS, một lượt (`s01-10`, `s01-11`)**
- Ý tưởng: mỗi trang có hai điểm, điểm này định nghĩa bằng điểm kia.
- Từng bước, đọc từ tiêu đề hàng của bảng:
  - uy tín = số liên kết vào;
  - trung tâm = tổng uy tín của các trang mình trỏ tới. A được 2+2+2 = 6.
- **Không rút ra được (`s01-11`)**:
  - vì sao uy tín lại bằng *số liên kết vào*. Cần biết mọi điểm trung tâm bắt đầu bằng 1, nhưng trang không ghi;
  - hai điểm "định nghĩa vòng" thì bắt đầu từ đâu;
  - (6, 3, 1, 4, 0) đã là đáp số hay mới là lượt đầu.
- **Không rút ra được (`s01-10`)**: PageRank thua ở chỗ nào. Trang không có câu nào so với PageRank.

**SALSA (`s01-12`)**: chỉ có tên.

### 3. Các công thức chính

- **$F(r)=\beta\bar Mr+(1-\beta)u$ (`s01-02`)**: **không rút ra được**. Trang không nói số hạng nào là "đi theo liên kết", số hạng nào là "nhảy ngẫu nhiên". Trang cũng không nói số hạng nào sẽ bị đổi trong bài này. Đây là chỗ nặng nhất, vì luận điểm của bìa nằm đúng ở số hạng $(1-\beta)u$.
- **$4n+\ell$ (`s01-02`)**: **không rút ra được** $4n$ đếm gì. Có thể chấp nhận, vì đây là nhắc lại.
- **$10^9\cdot8\cdot10^9$ (`s01-06`)**: kể lại được: số người × 8 byte × số trang. Chỉ thiếu câu "mỗi người một véc-tơ điểm, mỗi trang một số".
- **$r^*_{\mathrm Y}=\tfrac45(\tfrac12\cdot\tfrac{19}{203}+2\cdot\tfrac{31}{203})+\tfrac1{35}$ (`s01-09`)**: **không rút ra được**. Không có nhãn nào cho biết:
  - $\tfrac12$ là vì C có hai liên kết ra;
  - $\tfrac{19}{203}$ là điểm của C;
  - $2\cdot\tfrac{31}{203}$ là P₁, P₂ trả toàn bộ điểm về Y;
  - $\tfrac1{35}=(1-\beta)/n$ là phần nhảy ngẫu nhiên;
  - cả dòng là phép kiểm điểm cố định: thế điểm vào vế phải thì ra lại đúng điểm của Y.
- **Công thức bằng lời ở `s01-11`**: hàng "trung tâm" kể lại được. Hàng "uy tín" thì không, vì thiếu giá trị ban đầu.

---

## Những chỗ cần sửa trước hết

Thứ tự theo mức ảnh hưởng tới việc sinh viên tự kể lại được:

1. **`s01-09`**: công thức thế số không có nhãn. Sau lời giải, hình cũng không hiện số. Đây là ví dụ chính của mạch mà sinh viên không đọc ra được.
2. **`s01-02`**: $F$ không có nhãn từng số hạng. Luận điểm "đổi nơi dịch chuyển" của bìa không gắn vào số hạng nào.
3. **`s01-06`**: S là tập trang hay tập chủ đề chưa rõ. Thiếu câu nối giữa "thứ tự riêng" và "véc-tơ $8n$ byte". Mật độ chữ vượt trần (xem mục Lỗi nhất quán).
4. **`s01-08`**: bài toán thiếu Đầu vào (tập trang tốt $T$) và giới hạn tài nguyên. Ba vùng không có ví dụ đời thực.
5. **`s01-10`, `s01-11`**: thiếu điểm xuất phát, thiếu câu so với PageRank. Không ghi rõ (6, 3, 1, 4, 0) mới là lượt đầu.
6. **`s01-04`, `s01-05`**: không có sơ đồ cho thấy mạch đi từ đâu tới đâu.
7. **`s01-12`**: bảng chỉ có tên hệ thống, không nói thuật toán làm gì trong hệ thống. Bảng dùng tên thuật toán chưa học. Hàng Google Search có trong mục 0.7 của storyboard chung nhưng mặt trang lại thiếu.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ gánh bước 1–3 (bài toán, ví dụ, ứng dụng) cho ba bài toán. Bước 4–10 nằm ở mạch 2–6.

| Bài toán | Bước 1: bài toán (đầu vào, đầu ra, giới hạn) | Bước 2: ví dụ | Bước 3: ứng dụng |
|---|---|---|---|
| Theo chủ đề | `s01-06`: có đầu vào và đầu ra. Giới hạn chỉ có dạng phép tính $8\cdot10^{18}$, không gắn nhãn. "Cao gần S" mơ hồ | `s01-07`: đưa luôn **kết quả của thuật toán chính** và câu "dịch chuyển về S" là **ý tưởng (bước 5) đưa lên trước** | `s01-12`, sau hai bài toán khác |
| Liên kết rác | `s01-08`: **thiếu Đầu vào** (tập $T$), **thiếu giới hạn**. Đầu ra khác ghi chú §1.2 (ghi chú: "một điểm mà trang sở hữu không nâng được, cùng thứ tự rà soát") | `s01-09`: cho thấy mối đe dọa, tốt. Thiếu "đầu ra mong muốn" trên chính ví dụ này | `s01-12`, sau bài toán thứ ba |
| Hai vai trò | `s01-10`: **thiếu Đầu vào và giới hạn**. Ghi chú có: đồ thị con theo truy vấn; hai lượt duyệt danh sách liên kết mỗi vòng | `s01-11`: thực ra là **một lượt của thuật toán** (bước 6) đưa lên trước, không ghi đó là lượt đầu | `s01-12`, ngay sau ví dụ: đúng vị trí |

**Các chỗ lệch:**

1. **Bước 1 thiếu thành phần** ở `s01-08` và `s01-10`. Ở `s01-06`, giới hạn có nhưng không gắn nhãn.
   - Hậu quả: câu hỏi trung tâm `s01-05` hỏi "bao nhiêu phép toán và byte", nhưng chỉ bài toán 1 có con số.
   - Thiếu đầu vào $T$ còn khiến TrustRank ở mạch 4 xuất hiện mà không có gốc từ mạch 1.
2. **Bước 2 đưa trước kết quả hay ý tưởng của bước 5–6** ở `s01-07` và `s01-11`.
   - Có thể chấp nhận nếu mặt trang nói rõ: "điểm cần có, cách tính ở mạch 2" và "lượt đầu; lặp tiếp ở mạch 6". Hiện mặt trang chưa nói.
   - Riêng `s01-11`: kết quả cuối cùng $h^*\approx(1;0{,}358;0;0{,}717;0)$ cho C điểm 0, còn lượt đầu cho C điểm 1. Sinh viên sẽ lấy nhầm (6, 3, 1, 4, 0) làm đáp số.
3. **Bước 3 gom ở cuối mạch** (`s01-12`). Mỗi bài toán vẫn được nêu ứng dụng đúng một lần, nhưng ứng dụng của bài toán 1 cách ví dụ của nó tới năm trang.
   - Khuyến nghị giữ một bảng, vì tách thành ba trang tốn thêm hai trang, vượt ngân sách. Nên ghi việc gom bảng là quyết định có chủ ý ở mục 0 của storyboard chung.
   - Cách thay thế nếu muốn đúng trình tự hơn: mỗi trang ví dụ (`s01-07`, `s01-09`, `s01-11`) thêm một dòng "Trong hệ thống thật: …" và bỏ `s01-12`. Cách này không đổi tổng số trang. Nhưng cả ba trang ví dụ đều đã sát trần chữ, nên không khuyến nghị.
4. **Cột "Điểm dùng" của `s01-12` gọi tên TrustRank, khối lượng rác, SALSA trước khi chúng được dạy.** Ứng dụng nên nói *thuật toán làm gì trong hệ thống*, không nên dùng tên thuật toán.
5. **Bước 10 (bài tập cuối mạch)**: không bắt buộc với mạch chỉ gánh bước 1–3. Ba "Câu hỏi tự kiểm tra" cuối §1 của ghi chú hợp làm phiếu phát tay hoặc ghi chú diễn giả. Tôi **không đề xuất thêm trang**.
6. *Ngoài phạm vi mạch 1, ghi lại để rà sau.* Theo bảng mạch của storyboard chung, mạch 3 và mạch 5 (cải tiến) có thêm tính chất, phản ví dụ hoặc chạy tay, vượt vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Cần xem tác giả có chấp nhận không.

---

## Góp ý theo trang

Số đếm ước theo cách đếm âm tiết của `deck_lint.py`. Đếm lại `s01-05` ra 38, khớp con số 37 trong storyboard. Mọi bản nháp dưới đây cần đo lại bằng `deck_lint.py`.

### `s01-01` — Bìa
- Luận điểm "ba cách xếp hạng mới" không khớp với năm mạch nội dung. Đề xuất: "Đổi nơi dịch chuyển hoặc tách hai vai trò của trang để giải ba bài toán xếp hạng mới." (khoảng 19 âm tiết).

### `s01-02` — Tiên quyết
- Đưa $F$ thành công thức hiển thị. Chữ trong công thức hiển thị không tính vào số đếm, nên thêm nhãn dưới từng số hạng không làm tăng số đếm:
  $F(r)=\underbrace{\beta\bar Mr}_{\text{đi theo liên kết}}+\underbrace{(1-\beta)u}_{\text{nhảy tới trang bất kỳ}}$
- Thêm một dòng nối với luận điểm: "Bài này đổi số hạng thứ hai (mạch 2, 4) hoặc tách điểm làm hai (mạch 6)." Đây là chỗ đặt luận điểm của bìa vào công thức.
- Để bù chữ, bỏ "$m$ trang hỗ trợ, $k$ chủ đề" khỏi dòng Ký hiệu. Hai khái niệm này chưa có nghĩa với sinh viên lúc này; nên giới thiệu ở `s01-08` và ở mạch 3. Chỉ giữ "$\ell$ là số liên kết (Bài 03 viết $m$)" và "$\beta=4/5$". Ước khoảng 36/40.

### `s01-04` / `s01-05` — Nội dung, Vấn đề trung tâm
- **Thêm hình sơ đồ cấu trúc chương lên `s01-05`.** Làm bản `-slide` từ hình `note-cau-truc-chuong-04.svg` sẵn có trong ghi chú; số hình mới lên 13. Mô tả hình:
  - Trên cùng: một ô "PageRank chung (Bài 03): một điểm cho mọi người".
  - Bên dưới là ba cột:
    - "Theo chủ đề", biểu tượng hai đỉnh B, D viền đôi;
    - "Chống rác", biểu tượng cụm ba đỉnh trong khung nét đứt;
    - "Hai vai trò", biểu tượng một đỉnh trỏ tới ba đỉnh.
  - Hàng bên trái ghi "bài toán / thuật toán chính / cải tiến". Các ô ghi số mạch: 1 → 2 → 3; 1 → 4 → 5; 1 → 6.
  - Một mũi tên ngang nhãn "dùng lại" từ ô mạch 2 sang ô mạch 4.
  - Dải chú thích dưới cột 1–2: "đổi nơi dịch chuyển"; dưới cột 3: "tách hai điểm". Mọi nhãn ≤ 5 âm tiết.
  - Hình trả lời ngay hai chỗ "không rút ra được" ở ý 1 của mục Kể lại.
- Rút câu hỏi xuống khoảng 27 âm tiết để vừa trần trang có hình 30: "**Câu hỏi:** ngoài một điểm PageRank chung, liên kết còn cho điểm nào, trên $10^9$ trang, $10^{10}$ liên kết, với bao nhiêu phép toán và byte?" Ba hướng "chủ đề, rác, danh mục" đã nằm trong hình.

### `s01-06` — Bài toán theo chủ đề
- Mặt trang hiện tại khoảng **51 âm tiết** (trần 40), không phải 30 như storyboard ghi.
- Bản nháp khoảng 40 âm tiết:
  - "Tìm "jaguar" về xe: trang về xe phải lên trước."
  - "**Đầu vào:** đồ thị; tập chủ đề (topic set) $S$: các trang về chủ đề."
  - "**Đầu ra:** điểm cao cho $S$ và trang $S$ trỏ tới."
  - "Mỗi người một véc-tơ điểm $8n$ byte; $10^9$ người:" rồi công thức hiển thị.
- Câu "các trang về chủ đề" gỡ nhầm lẫn S là tập trang. "Trang $S$ trỏ tới" thay cho "gần S", nối với A ở `s01-07`.

### `s01-07` — Ví dụ theo chủ đề
- Đặt hai nhóm cột như **"đang có" và "cần có"**, không đặt như kết quả thuật toán:
  - nhóm trái: "PageRank chung";
  - nhóm phải: "cần có, S = {B, D}" kèm chú thích nhỏ "tính ở mạch 2".
- Thêm vào biểu đồ:
  - một mũi tên ngang ở mức 0,226 cho thấy B, C, D đồng hạng ở bên trái;
  - một nhãn trên cột A bên phải: "A ∉ S, nhưng B trỏ tới A". Ghi chú §1.1 có đúng ý này. Nó giải thích "trang S trỏ tới" trong Đầu ra.
- Mặt trang, khoảng 25 âm tiết:
  - "PageRank chung: B, C, D cùng 0,226."
  - "Người quan tâm B, D cần B, D vượt C; A vẫn cao vì B trỏ tới A."

### `s01-08` — Bài toán liên kết rác
- Hiện tại khoảng **34 âm tiết** (trần 30): 28 âm tiết chữ cộng 6 của nhãn hình.
- Chuyển "liên kết rác (link spam)" và "cụm thao túng (spam farm)" lên tiêu đề; tiêu đề không tính.
- Mặt trang:
  - "**Đầu vào:** đồ thị; tập nhỏ $T$ trang đã kiểm là tốt."
  - "**Đầu ra:** trang có điểm chủ yếu nhờ liên kết rác."
  - "Người kiểm xem được ít trang; cụm thêm trang tùy ý."
  - Khoảng 32 âm tiết; bỏ "đồ thị;" thì còn 30.
- Bỏ nhãn "đóng góp từ ngoài vào đích". Đó là đại lượng $x$ của mạch 4.
- Trong hình, mỗi vùng thêm ví dụ ≤ 5 âm tiết: "phần lớn Web", "blog, diễn đàn", "trang tự dựng". Thêm 2–3 đỉnh viền đôi nhãn "đã kiểm" trong vùng không tác động được. Các đỉnh này chính là $T$.

### `s01-09` — Ví dụ cụm thao túng (ví dụ chính của mạch)

**Hình nền**: giữ đồ thị bảy trang không ghi điểm, để câu hỏi dự đoán còn ý nghĩa. Thêm **ba dải nền nhạt** giống `s01-08`:
- A, B, D trong dải "không tác động";
- C trong dải "tác động được", có biểu tượng bình luận;
- Y, P₁, P₂ trong dải "sở hữu".

Sinh viên sẽ thấy ví dụ là một trường hợp của hình bài toán.

**Các lượt bấm** (fragment chỉ thêm, đúng quy ước):
- **Lượt 1**: "**Lời giải:** Y với 0,310, gấp 3 A (0,103)." Đồng thời hiện một lớp hình chồng: mỗi đỉnh có một thanh ngang ngắn ghi điểm. Thanh của Y dài nhất, thanh của A bằng một phần ba thanh của Y.
- **Lượt 2**: công thức hiển thị, mỗi số hạng có nhãn bên dưới:
  - $\tfrac12\cdot\tfrac{19}{203}$: "nửa điểm C";
  - $2\cdot\tfrac{31}{203}$: "P₁, P₂ trả hết";
  - $\tfrac1{35}$: "nhảy ngẫu nhiên";
  - nhãn chung: "kiểm điểm cố định".

  Lớp hình chồng tô ba cạnh C → Y, P₁ → Y, P₂ → Y. Cạnh C → Y ghi "½", hai cạnh còn lại ghi "toàn bộ".
- **Lượt 3**: "Điểm Y sang P₁, P₂ rồi quay về Y." (9 âm tiết). Lớp hình chồng thêm mũi tên vòng cong quanh cụm.

**Bù chữ**: bỏ "với $\beta=4/5$" (`s01-02` đã ghi chung) và rút lời giải. Tổng khoảng 30 âm tiết; nhãn trong công thức hiển thị không tính.

### `s01-10` — Bài toán hai vai trò
- Hiện tại khoảng **31 âm tiết** (trần 30).
- Mặt trang:
  - "PageRank gộp hai vai trò vào một số."
  - "**Đầu vào:** đồ thị con của một truy vấn."
  - "**Đầu ra:** mỗi trang điểm trung tâm (hub) và điểm uy tín (authority)."
  - Khoảng 30 âm tiết.
- Chuyển định nghĩa qua lại vào hình:
  - **hai** trang danh mục ("Khoa", "Phòng đào tạo") cùng trỏ tới ba trang học phần;
  - nhãn dưới cột trái "trỏ tới uy tín", dưới cột phải "được trung tâm trỏ";
  - một trang học phần được cả hai danh mục trỏ tới, viền đậm hơn.

  Hình hiện tại chỉ có một danh mục, nên không thể hiện được "được nhiều trang trung tâm trỏ tới".

### `s01-11` — Ví dụ năm trang
- Hiện tại khoảng **35 âm tiết** (trần 30). Mục 0.9 của storyboard chung nói chỉ để "một dòng kết quả", nhưng trang có cả bảng. Tôi khuyến nghị **giữ bảng**, vì đó là phần trực quan nhất.
- Bảng có thêm một hàng đầu "trung tâm ban đầu | 1 1 1 1 1". Mỗi hàng là một lượt bấm. Fragment ở mạch mở đầu được phép theo NT-DSFA-16(c).
  - **Lượt 1**: hàng "trung tâm ban đầu".
  - **Lượt 2**: hàng "uy tín: cộng trung tâm trỏ vào". Hình chồng ghi số cạnh vào cạnh mỗi đỉnh.
  - **Lượt 3**: hàng "trung tâm: cộng uy tín được trỏ". Hình chồng tô ba cạnh ra của A, mỗi cạnh ghi "2".
- Đưa kết luận vào nhãn hình, không đưa lên chữ: A nhãn "trung tâm nhất"; B, C, D nhãn "uy tín nhất"; nhãn chung "lượt đầu". Tổng khoảng 26 âm tiết.
- Ghi chú diễn giả nhắc: ở mạch 6, sau khi lặp, C về 0.

### `s01-12` — Ứng dụng
- Đổi tên cột thành `Bài toán | Hệ thống thật | Thuật toán làm gì trong đó`. Bỏ NetworkX vì đó là thư viện, không phải hệ thống; nên nêu ở các trang cài đặt `s02-07`, `s06-07`. Các hàng:
  - **Theo chủ đề**: Twitter WTF tìm "vòng tin cậy" quanh một người dùng; Pinterest Pixie tìm ghim gần các ghim của truy vấn.
  - **Liên kết rác**:
    - Google Search yêu cầu gắn `ugc` cho liên kết trong bình luận. Hàng này nối thẳng với "bình luận trên C" ở `s01-09` và có trong mục 0.7 của storyboard chung.
    - Thử nghiệm trên AltaVista 2003 (31 triệu website): xếp site theo độ tin cậy lan từ trang đã kiểm.
    - Thử nghiệm trên Yahoo! 2004 (73,3 triệu máy chủ): tìm máy chủ có điểm chủ yếu từ rác.
    - Nên ghi là "thử nghiệm trên", vì ghi chú viết "được đánh giá trên", không khẳng định hai hệ thống đã triển khai.
  - **Hai vai trò**: Twitter WTF, bước 2, chọn tài khoản để gợi ý theo dõi bằng SALSA, "họ hàng của HITS".
- WTF có mặt ở cả hàng 1 và hàng 3. Đây là dịp nói *vai trò trong hệ thống*: nối hai ô WTF bằng một dòng chú thích "bước 1 rồi bước 2 của cùng một hệ gợi ý".
- Bảng đang ở trần 40. Bỏ NetworkX giải phóng chỗ cho cột vai trò. Cần đo lại.

---

## Ngân sách trang

- **Không thêm trang nào.** Mạch 1 giữ 12 trang, phần giảng giữ 71/72.
- Mọi đề xuất là sửa tại chỗ: một hình mới (sơ đồ cấu trúc ở `s01-05`), các lớp hình chồng theo lượt bấm ở `s01-09` và `s01-11`, sửa hình `s01-08` và `s01-10`.
- Ba câu hỏi tự kiểm tra của §1 đưa vào ghi chú diễn giả hoặc phiếu phát tay, không chiếm trang.

## Lỗi nhất quán phụ

- **Số đếm ghi sai** ở `s01-06` (khoảng 51 so với 30 ghi trong storyboard, trần 40), `s01-08` (khoảng 34, trần 30), `s01-10` (khoảng 31), `s01-11` (khoảng 35, trần 30). Cần đo lại cả mạch. Trung vị của deck có thể vượt 30.
- **Bảng thuật ngữ**: "trang đích; trang hỗ trợ" ghi lần đầu ở `s04-01`, nhưng `s01-08` đã dùng cả hai. Cần đặt tiếng Anh (target page; supporting page) ở `s01-08`.
- **Thứ tự thuật ngữ**: "PageRank cá nhân hóa" lên mặt trang lần đầu ở `s01-12`, trước "PageRank theo chủ đề" (`s02-01`). Sinh viên gặp thuật ngữ phụ trước thuật ngữ chính.
- Lời giới thiệu mạch nói "chỉ `s01-09` dùng fragment". Nếu nhận đề xuất ở `s01-11`, cần sửa câu này và mục 2 "Fragment" của storyboard chung.
- **Thiếu hàng Google Search**: mục 0.7 của storyboard chung có nhưng mặt trang `s01-12` không có.

---

## Chấm điểm

Storyboard chung ghi "mạch 1 miễn ba tiêu chí", nhưng theo yêu cầu, tôi vẫn chấm đủ bảy tiêu chí. Mục Kể lại có nhiều chỗ "không rút ra được", nên không tiêu chí nào đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |

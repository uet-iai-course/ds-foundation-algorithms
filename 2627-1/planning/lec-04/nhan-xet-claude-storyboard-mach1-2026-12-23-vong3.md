# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 9,0; Hiểu trực quan thuật toán 9,0; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 1 "— Mở đầu", Bài 04 (bản sau chỉnh sửa, vòng 3)

Mã trang viết tắt: `s01-xx` là `lec04-s01-xx`.

Tôi kiểm lại bằng tay các số trên mặt trang so với ghi chú §1:
- **Đồ thị bốn trang:** $r^*_v=(9/35;\,59/210;\,19/105;\,59/210)$, tổng bằng 1, làm tròn ra 0,257; 0,281; 0,181; 0,281.
- **Đồ thị bảy trang:** điểm là $3/29$, $19/203$, $9/29$, $31/203$, làm tròn ra 0,103; 0,094; 0,310; 0,153. Y gấp đúng 3 lần A.
- **Dòng thế số của `s01-09`:** $\tfrac45\cdot\tfrac{143}{406}+\tfrac1{35}=\tfrac{630}{2030}=\tfrac9{29}$, đúng.
- **Bảng HITS:** uy tín (1, 2, 2, 2, 1), trung tâm (6, 3, 1, 4, 0), đúng.
- **Số đếm:** tôi đếm tay `s01-02` được 39, khớp storyboard. Tôi không chạy `deck_lint.py`.

---

## Kể lại như sinh viên

*Tôi là sinh viên lần đầu học phần này. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của 12 trang.*

### 1. Ý đồ của phần này

Bài 03 cho mỗi trang một điểm PageRank. Điểm ấy là điểm cố định của $F$, gồm phần đi theo liên kết (1) và phần dịch chuyển đều (2) (`s01-02`). Bài này hỏi: ngoài điểm chung ấy, liên kết còn cho những điểm xếp hạng nào (`s01-05`). Trang này tách câu hỏi thành ba câu con: điểm theo chủ đề, điểm chống rác, hai điểm cho mỗi trang. Ba câu ứng với ba trường hợp mà một điểm chung không xử lý được:
- người tìm «jaguar» về xe cần trang về xe lên trước, nhưng lưu mỗi người một véc-tơ 8 GB thì tốn $8\cdot10^{18}$ byte (`s01-06`);
- một bình luận trên C cùng hai trang tự dựng đưa Y lên đầu, gấp 3 lần A (`s01-09`);
- trang danh mục cần điểm riêng cho vai trò "trỏ tới trang tốt", mà PageRank gộp hai vai trò làm một (`s01-10`).

Phần này đi từ PageRank chung, qua ba bài toán, mỗi bài một ví dụ có số, tới một bảng hệ thống thật (`s01-12`). Bản đồ `s01-04` cho thấy hướng giải:
- hai bài đầu "đổi nơi dịch chuyển", bài thứ ba "tách hai vai trò";
- TrustRank "dùng lại" PageRank theo chủ đề.

Tôi kể được đoạn này. Riêng ý "bài này đổi số hạng (2)" tôi phải tự ghép từ ba trang: luận điểm ở bìa, chú thích "(2) dịch chuyển đều" ở `s01-02` và nhãn mũi tên ở `s01-04`. Không trang nào nói thẳng ý này. Sinh viên đọc kỹ thì ghép được, sinh viên đọc lướt thì dễ bỏ qua.

### 2. Các phương pháp xuất hiện

**PageRank của Bài 03 (`s01-02`)**
- Ý tưởng: điểm của trang là điểm không đổi khi đưa qua $F$.
- Từng bước: mỗi vòng, chuyển phần $\beta=4/5$ của điểm theo liên kết, chia đều phần còn lại cho mọi trang, rồi lặp tới khi điểm không đổi.
- Kể lại được.

**Cách làm thô của bài toán theo chủ đề: lưu mỗi người một véc-tơ (`s01-06`)**
- Mỗi người giữ một véc-tơ điểm 8 GB, như một véc-tơ PageRank chung. Nhân với $10^9$ người ra $8\cdot10^{18}$ byte, quá lớn.
- Kể lại được. Ngoặc "8 GB" cho tôi mốc so sánh.

**PageRank theo chủ đề, xem trước (`s01-07`)**
- Ý tưởng: giữ phần đi theo liên kết, nhưng chỉ dịch chuyển về B, D. Tôi đọc ý này từ tiêu đề và nhãn "về S = {B, D}".
- Kết quả trên hình: B, D lên 0,281 và vượt C (0,181). Đường nét đứt cho thấy trước đó B, C, D cùng 0,226.
- Vì sao C giảm: nhãn "ngoài S" cho biết C không còn nhận phần dịch chuyển.
- Vì sao A vẫn cao: nhãn "B trỏ tới A".
- Khác PageRank ở đâu: chỉ khác nơi đến của bước dịch chuyển.
- Tôi không tự tính được các số của nhóm cột phải. Trang này chỉ là xem trước, nên chấp nhận được.

**PageRank đều trên cụm thao túng (`s01-08`, `s01-09`)**
- Ý tưởng: người dựng rác có một trang đích và các trang hỗ trợ trỏ qua lại với nó, rồi xin một liên kết từ trang cho phép bình luận.
- Từng bước, theo ba lượt bấm:
  - lượt 1: thanh điểm cho thấy Y 0,310, gấp ba A;
  - lượt 2: Y nhận nửa điểm của C (cạnh "½", C ghi 19/203) và toàn bộ điểm của P₁, P₂ (mỗi trang 31/203);
  - lượt 3: mỗi trang Y, P₁, P₂ còn hứng 1/35 từ bước dịch chuyển, và điểm của P₁, P₂ quay về Y.
- Vì sao Y thắng: cụm hứng phần dịch chuyển của ba trang cộng nửa điểm của C, rồi dồn hết về Y.
- Từ đây tôi đoán được vì sao "đổi nơi dịch chuyển" về tập $T$ (`s01-08`) làm cụm mất nguồn điểm này. Lần trước chỗ này không rút ra được, nay đã được.
- Chỗ dễ đọc sai: mũi tên "1/35" chỉ vẽ vào ba trang của cụm. Tôi suýt hiểu rằng chỉ cụm mới nhận phần dịch chuyển. Phải nhìn nhãn $(1-\beta)/n$ trong công thức mới thấy mọi trang đều nhận 1/35.

**HITS, một vòng (`s01-10`, `s01-11`)**
- Ý tưởng: mỗi trang có hai điểm. Trang trung tâm trỏ tới trang uy tín; trang uy tín được trang trung tâm trỏ tới.
- Từng bước, theo ba hàng bảng:
  - mọi trang có điểm trung tâm 1;
  - lượt uy tín: mỗi trang cộng điểm trung tâm của các trang trỏ vào, ở vòng này đúng bằng số liên kết vào;
  - lượt trung tâm: mỗi trang cộng điểm uy tín của các trang nó trỏ tới, nên A được 2 + 2 + 2 = 6.
- Vì sao giải được bài toán: tách "dẫn tới trang tốt" khỏi "là trang tốt".
- Khác PageRank ở đâu: hai điểm thay vì một, và mỗi vòng duyệt liên kết hai lần.
- Hai chỗ chưa trọn:
  - "PageRank gộp hai vai trò" thì hỏng ở đâu cụ thể? Trang chỉ nêu, không cho thấy hậu quả.
  - Trên hình, số ở góc trên bên trái và số ở góc trên bên phải mỗi đỉnh không có nhãn. Tôi phải nhìn bảng mới biết số nào là trung tâm, số nào là uy tín.

### 3. Các công thức chính

- **$F(r)=\beta\bar Mr+(1-\beta)u$ (`s01-02`):** kể lại được.
  - (1) chuyển phần $\beta=4/5$ điểm theo liên kết.
  - (2) chia đều phần còn lại cho mọi trang.
  - Tổng hai phần là điểm vòng sau; $r^*$ là điểm không đổi qua $F$.
- **$10^9\cdot8n=10^9\cdot8\cdot10^9=8\cdot10^{18}$ byte (`s01-06`):** kể lại được: số người nhân 8 GB mỗi véc-tơ.
- **Hàng Y (`s01-09`):** kể lại được. Đây là phép **kiểm**: thế điểm đã có vào vế phải và ra lại điểm của Y.
  - $\tfrac45$ là phần đi theo liên kết.
  - $\tfrac12 r^*_{\mathrm C}$ ứng với cạnh "½".
  - $r^*_{\mathrm{P_1}}+r^*_{\mathrm{P_2}}$ ứng với cạnh "toàn bộ".
  - $\tfrac1{35}=(1-\beta)/n$ ứng với mũi tên lớp 3.
  - Phân số trên lớp 2 trùng phân số trong dòng thế số.
  - Còn một bước tôi phải tự làm: đổi $9/29$ ra 0,310 để khớp thanh của Y.
- **Hai hàng HITS (`s01-11`):** kể lại được.

**Đánh giá phần kể lại:** cả ba ý làm được chỉ từ mục "Mặt trang" và hình dự kiến. Trong phạm vi ba ý, không còn chỗ nào hoàn toàn không rút ra được. Các chỗ yếu là chỗ phải ghép hay dễ đọc sai:
- `s01-02`: số hạng nào sẽ đổi;
- `s01-09`: mũi tên 1/35 chỉ vẽ vào cụm;
- `s01-11`: số trên hình không có nhãn.

Ngoài phạm vi ba ý, tôi **không rút ra được từ trang chiếu (`s01-12`)**: Pixie và WTF là hệ thống gì, "ghim" là gì.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Dòng "Kiểm hàng Y của $r^*=F(r^*)$:" | `s01-09` | Đã làm, tốt | Gọi đúng tên phép kiểm. |
| Phân số 19/203, 31/203 cạnh đỉnh nguồn ở lớp 2 | `s01-09` | Đã làm, tốt | Hình và công thức nay khớp nhau. |
| Mũi tên dịch chuyển "1/35" vào cụm ở lớp 3 | `s01-09` | Đã làm, khá | Đọc được nguồn điểm thêm của cụm. Nhưng chỉ vẽ vào cụm nên dễ đọc sai (xem điểm 3 bên dưới). |
| Bố cục: hình nửa trên, công thức nửa dưới | `s01-09` | Đã làm | |
| Ghi `data-fragment-index` | `s01-09`, `s01-11` | Đã làm | Mỗi trang đúng 3 lượt bấm. |
| Đưa "(2) bài này đổi" lên mặt trang, bù bằng cách bỏ $\delta(r)$ | `s01-02` | **Chưa làm (lần thứ hai)** | Mục Chức năng vẫn nói ý này, mặt trang vẫn không. Dòng Quyết định không ghi lý do không nhận. |
| Nhãn "cần có" thành "về S = {B, D}", thêm nhãn "ngoài S" | `s01-07` | Đã làm, tốt | Tiêu đề "dịch chuyển về B và D" đỡ cho chữ "về". Bảng hình mục 5 của storyboard chung (dòng 138) vẫn ghi "cần có". |
| Ba câu hỏi con | `s01-05` | Đã làm, tốt | Lời lẽ trùng bảng mạch, tốt hơn bản tôi đề xuất. |
| Nhãn "liên kết rác (link spam)" trên mũi tên | `s01-08` | **Một phần, có lùi bước** | Có nhãn tiếng Việt, nhưng "(link spam)" bị đưa xuống ghi chú diễn giả. Tiếng Anh không còn ở đâu trên mặt trang, trái VP-DSFA-10 và trái bảng thuật ngữ mục 3 (ghi trang đầu là `s01-08`). |
| Đầu ra có "thứ tự rà soát"; tiêu đề theo §1.2 | `s01-08` | Đã làm, tốt | |
| "tách hai vai trò" thống nhất | `s01-04` | Đã làm | |
| Chụp thử cột trái 40 % ở 1280 × 720 | `s01-04` | Chưa ghi | Cột trái tám mục cộng dòng "Đọc trước", có nguy cơ tràn. |
| Tiêu đề "theo chủ đề", mốc 8 GB, "véc-tơ điểm" | `s01-06` | Đã làm, tốt | |
| Thêm "(xe hay báo đốm?)" (không bắt buộc) | `s01-06` | Không làm | Chấp nhận được, vì trang đang ở 38/40. |
| Đầu vào "các trang liên quan tới một truy vấn" | `s01-10` | Đã làm | |
| Nhãn "vòng 1", tên lượt trên hàng bảng | `s01-11` | Đã làm, tốt | Bảng hình mục 5 (dòng 142) vẫn ghi "lượt đầu". |
| Cột Vai trò nói hệ thống làm gì | `s01-12` | Một phần | Hàng Google và hàng WTF tốt hơn. Hàng Pixie lại chỉ tả cơ chế ("đi ngẫu nhiên, quay về ghim"), không nói vai trò. Tên hệ thống bị rút còn "Pixie", "WTF", không có tên công ty. |
| Bỏ "đầu ra" khỏi Việc của sinh viên | `s01-12` | Đã làm | |
| Thêm trường "Ghi chú diễn giả (tóm tắt)" | cả mạch | **Chưa làm** | Mục 6 của storyboard chung đòi trường này cho mỗi trang. |
| Ghi miễn trừ bài tập cuối mạch 1 | mục 0.10 / mục 12 | Không thấy | Mục 0.10 vẫn chỉ liệt kê mạch 2–6, không ghi lý do miễn cho mạch 1. |

Tóm lại: khoảng 80 % đề xuất đã vào storyboard. Toàn bộ nhóm sửa `s01-09` làm tốt, và đây là cải thiện lớn nhất của vòng này: ví dụ chính của mạch giờ tự giải thích được. Còn lại ba việc: một chỗ chưa làm hai vòng liền (`s01-02`), một chỗ lùi bước (`s01-08`, tiếng Anh) và một việc quy trình (ghi chú diễn giả).

---

## Những chỗ cần sửa trước hết

1. **`s01-02`: nói thẳng số hạng nào sẽ đổi.**
   - Chú thích đổi thành: "(1) theo liên kết; (2) dịch chuyển đều, sẽ đổi nơi đến." Thêm 4 đơn vị, trang lên 43.
   - Bù chữ: bỏ "$\delta(r)$ tổng điểm nút cụt;" khỏi dòng Ký hiệu, bớt 5 đơn vị, trang còn 38/40. $\delta$ chỉ cần ở `s02-01`, nơi số hạng bù nút cụt có nhãn riêng.
   - Viết "sẽ đổi nơi đến", không viết "bài này đổi", vì HITS không đổi (2) mà bỏ hẳn bước dịch chuyển.
   - Sửa theo: Việc của sinh viên của `s01-02` và câu cuối mục 3 của storyboard chung.
   - Nếu tác giả giữ $\delta(r)$, ghi lý do vào dòng Quyết định. Khi đó phải tìm 4 đơn vị bù ở chỗ khác.

2. **`s01-08`: trả tiếng Anh "link spam" về mặt trang.**
   - Cách rẻ nhất là ghi vào tiêu đề, vì tiêu đề không tính số đếm: "Bài toán: liên kết rác (link spam) và cụm thao túng".
   - Cách khác: nhãn mũi tên "liên kết rác (link spam)", 5 âm tiết, không tính số đếm.
   - Hai cách đều giữ trang ở 29/30.

3. **`s01-09`: hai nét để không đọc sai lớp 3 và khớp số.**
   - Lớp 3: vẽ thêm bốn mũi tên mờ "1/35" vào A, B, C, D, không tô. Ba mũi tên vào cụm giữ đậm, nhãn chung đổi thành "cụm hứng 3/35" (4 âm tiết).
   - Sinh viên khi đó thấy mọi trang đều nhận phần dịch chuyển như nhau, và cụm thắng nhờ chiếm 3 trong 7 trang rồi dồn về Y. Đây đúng là chỗ TrustRank sẽ cắt.
   - Công thức: thêm "$\approx0{,}310$" sau $\tfrac9{29}$ ở dòng thế số. Công thức hiển thị không tính số đếm. Phép kiểm khép lại đúng con số trên thanh Y.

4. **`s01-12`: cho sinh viên biết hệ thống là gì và làm gì.**
   - Tên đầy đủ: "Pinterest Pixie", "Google Search", "Twitter WTF". Thêm 3 đơn vị, trang lên 39/40.
   - Chữ "WTF" đứng một mình trên trang dễ gây cười lạc đề trong lớp.
   - Hàng Pixie, cột Vai trò: "gợi ý, quay về ảnh gốc" (6 chữ, đạt `CELL6`). Ô này có cả vai trò (gợi ý) lẫn cầu nối tới bài toán: "quay về ảnh gốc" ứng với "dịch chuyển về S".
   - Thay "ghim" bằng "ảnh", vì sinh viên chưa biết "ghim" là gì. "Ghim (pin)" để ở ghi chú diễn giả.

5. **`s01-11`: ghi nhãn cho số trên hình.**
   - Thêm chú giải góc hình: "góc trái: trung tâm" và "góc phải: uy tín" (mỗi nhãn 4 âm tiết).
   - Thêm cạnh chú giải lớp 2: "= số cạnh vào" (4 âm tiết). Nhãn này giải thích vì sao vòng đầu uy tín trùng số liên kết vào.
   - Trang đang ở 30/30, nên mọi thêm thắt phải là nhãn hình ≤ 5 âm tiết.

6. **`s01-10`: cho thấy hậu quả của "gộp hai vai trò".**
   - Thêm nhãn cạnh hai trang danh mục: "ít nội dung riêng" (5 âm tiết).
   - Đặt cạnh nhãn chân cột "trỏ tới uy tín", sinh viên kể được: trang danh mục quý ở chỗ dẫn đường, nhưng một điểm PageRank (đo việc "được trỏ tới") không ghi nhận giá trị ấy.
   - Không tốn số đếm.

7. **Cả mạch: thêm trường "Ghi chú diễn giả (tóm tắt)" cho 12 trang.**
   - Nhiều quyết định của vòng này đẩy ý xuống ghi chú diễn giả, mà người dựng deck không có chỗ đọc:
     - "link spam" (nếu không nhận điểm 2);
     - "mỗi véc-tơ một lần lặp trên cả đồ thị" và nghĩa kép của «jaguar» (`s01-06`);
     - "A còn nhận trọn điểm của C" (`s01-07`);
     - C có bậc ra 2 (`s01-09`);
     - "C về 0 sau khi lặp" (`s01-11`);
     - nguồn ba hệ thống, `ugc`, SALSA, AltaVista, Yahoo! (`s01-12`);
     - câu trả lời từng phần (`s01-05`);
     - ba câu hỏi tự kiểm tra cuối §1.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 gánh bước 1–3 cho ba bài toán. Bước 4–10 nằm ở mạch 2–6, và bản đồ `s01-04` thể hiện đúng cách chia này: mạch 2, 4, 6 là thuật toán chính, mạch 3, 5 là cải tiến.

| Bài toán | Bước 1: bài toán | Bước 2: ví dụ | Bước 3: ứng dụng |
|---|---|---|---|
| Theo chủ đề | `s01-06`: có đầu vào, đầu ra, giới hạn bộ nhớ. Thiếu nửa "thời gian" của giới hạn. | `s01-07` | `s01-12`, cách năm trang |
| Liên kết rác | `s01-08`: đủ ba phần. Đầu vào không nêu đồ thị. | `s01-09`, đồng thời là cách làm thô thất bại (PageRank đều). Tốt. | `s01-12`, cách ba trang |
| Hai vai trò | `s01-10`: đủ ba phần | `s01-11` | `s01-12`, ngay sau |

Mỗi bài toán có đúng một ứng dụng, đạt yêu cầu "nêu một lần".

**Các chỗ lệch trình tự:**

1. **Bước 3 gom ở cuối mạch (`s01-12`)**, không đứng ngay sau ví dụ của bài toán 1 và 2.
   - Đã ghi là quyết định T8 (mục 0.7, mục 12). Tôi chấp nhận: tách ba trang ứng dụng thì thành 73/72.
   - Chèn một dòng ứng dụng vào trang bài toán cũng không được, vì `s01-06` đang ở 38/40, `s01-08` ở 29/30, `s01-10` ở 28/30.
2. **Bước 2 lộ trước bước 5 ở `s01-07`.** Tiêu đề "dịch chuyển về B và D" và nhãn "về S" nêu sẵn ý tưởng của mạch 2, nhóm cột phải là đầu ra của thuật toán chính.
   - Trang làm theo đúng thứ tự §1.1 của ghi chú, nơi Định nghĩa 04.1 đứng ngay sau Ví dụ 04.1. Chấp nhận được như một phần xem trước.
   - Dòng Quyết định chưa ghi đây là lệch có chủ ý. Nên ghi vào mục 12.
3. **Bước 2 lộ trước bước 6 ở `s01-11`.** Hàng bảng mang sẵn tên hai thủ tục LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM của listing mạch 6, trước bước ý tưởng.
   - Chấp nhận được, vì đó là Ví dụ 04.3 của ghi chú.
   - Rủi ro: trang chạy tay `s06-05` lặp lại đúng các số 1, 2, 2, 2, 1 và 6, 3, 1, 4, 0. Đề xuất `s06-05` mở bằng một nhãn gọi lại ví dụ hai vai trò, để phần mới chỉ là phép chia chuẩn hóa. Việc này sửa ở mạch 6, không tốn trang.
4. **Bước 10 (bài tập cuối mạch) không có**, và không có dòng miễn trừ.
   - Đề xuất ghi vào mục 0.10 và mục 12: "mạch giới thiệu chỉ gánh bước 1–3; ba câu hỏi tự kiểm tra cuối §1 đưa vào ghi chú diễn giả của `s01-07`, `s01-09`, `s01-11`."
   - Không thêm trang.
5. **Bước 1 thiếu nhỏ.**
   - `s01-06` không có nửa "mỗi véc-tơ một lần lặp trên cả đồ thị" (đã đo 47 > 40). Chấp nhận được, vì `s01-02` đã nêu chi phí mỗi vòng $4n+\ell$. Nên ghi ý này vào ghi chú diễn giả.
   - `s01-08` không nêu đồ thị trong Đầu vào. Chấp nhận được.
6. **Luận điểm bìa nêu trước ý tưởng của cả ba bài toán.** Đó là chức năng của luận điểm theo NT11, không tính là lệch.
7. **Thuật toán phụ và cải tiến:** mạch 1 không có. Hàng "cải tiến" của bản đồ ứng đúng mạch 3 và mạch 5. Không có lệch trong phạm vi mạch này.

---

## Góp ý thêm theo trang

- **`s01-04`:** ghi kết quả chụp thử 1280 × 720 vào dòng Quyết định. Nếu cột trái tràn, đổi tỷ lệ cột thành 45/55 và nâng cỡ chữ viewBox lên khoảng 32 để hình vẫn đạt ≥ 22 px.
- **`s01-05`:** có thể đánh số ba câu hỏi con 1–2–3 theo thứ tự ba cột của bản đồ. Sinh viên sẽ thấy ngay mỗi câu hỏi ứng với cột nào. Không tốn số đếm.
- **`s01-06`:** nếu muốn thêm nghĩa kép của «jaguar», chỉ thêm được khi bớt chỗ khác (trang 38/40), và không được thành hai câu ngoài hộp (PARA2). Tôi để nó ở ghi chú diễn giả.
- **`s01-07`:** không cần vẽ mũi tên dịch chuyển trên đồ thị bốn trang. Vẽ thì lấn hình `bon-trang-dich-chuyen-slide.svg` của `s02-03`, nơi ý tưởng thật sự được giảng.

## Ngân sách trang

- **Không thêm trang.** Mạch 1 giữ 12 trang; phần giảng giữ 71/72.
- Mọi đề xuất là sửa tại chỗ:
  - chữ, đã cân số đếm: `s01-02` (38/40), `s01-08` (tiêu đề, 29/30), `s01-12` (39/40);
  - nhãn hình ≤ 5 âm tiết, không tính số đếm: `s01-09`, `s01-10`, `s01-11`;
  - công thức hiển thị: `s01-09`;
  - ghi chép: trường ghi chú diễn giả, mục 0.10, mục 12.

## Lỗi nhất quán với storyboard chung

- **Mục 5, dòng 138:** nhóm cột phải vẫn ghi "cần có, S = {B, D}". Mặt trang `s01-07` đã đổi thành "về S = {B, D}".
- **Mục 5, dòng 142:** vẫn ghi lớp "lượt đầu". Hình đã đổi thành "vòng 1".
- **Mục 0.7:** tên cột là "Vai trò trong hệ thống", hàng Google ghi "chính sách liên kết rác". `s01-12` ghi "Vai trò" và "nhãn riêng: liên kết bình luận".
- **Mục 3:** dòng "liên kết rác | link spam | `s01-08`" mâu thuẫn với việc bỏ tiếng Anh khỏi mặt trang `s01-08`.
- **Mục 3, câu cuối:** "$\delta(r)$ có ở dòng Ký hiệu của `s01-02`". Sửa câu này nếu nhận đề xuất 1.
- **`s01-02`:** mục Chức năng nói "số hạng (2) là chỗ bài này đổi", nhưng mặt trang không nói. Đây là lần thứ hai chỗ này lệch.

---

## Chấm điểm

Vòng này tiến rõ ở đúng chỗ yếu nhất trước đây là ví dụ chính `s01-09`: phép kiểm có tên, hình và công thức khớp phân số, nguồn điểm thêm của cụm đã vẽ ra. Cùng với ba câu hỏi con ở `s01-05` và nhãn "ngoài S" ở `s01-07`, mục Kể lại như sinh viên làm được cả ba ý chỉ từ mục "Mặt trang" và hình. Vì vậy ba tiêu chí có điều kiện đạt mức 9.

Không tiêu chí nào lên trên 9, vì còn:
- `s01-02` phải ghép ba trang mới hiểu số hạng nào đổi;
- lớp 3 của `s01-09` dễ đọc sai;
- số trên hình `s01-11` không có nhãn;
- `s01-12` dùng tên hệ thống khó hiểu và hàng Pixie chỉ tả cơ chế, không nói vai trò;
- trường ghi chú diễn giả còn thiếu.

"Từ lý thuyết đến thuật toán" ở 8,5, vì bước 3 (vai trò của thuật toán trong hệ thống thật) chưa rõ và bước 10 chưa có miễn trừ.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 9 |
| Hiểu trực quan thuật toán | 9 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |

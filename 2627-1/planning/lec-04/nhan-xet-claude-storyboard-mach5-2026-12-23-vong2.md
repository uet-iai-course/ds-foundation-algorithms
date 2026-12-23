# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Khối lượng rác", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Khối lượng rác", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 5 "Khối lượng rác", Bài 04 (bản sau chỉnh sửa)

Phạm vi: tám trang `lec04-s05-00` đến `lec04-s05-07`. Dưới đây viết gọn là `s05-xx`. Đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và ghi chú §4.4, §5, Tình huống 04.2 và 04.3. Mọi số trên mặt trang đã được tính lại theo ghi chú và đều đúng: $s$ của bảy trang, $43/81$, $7/5$, $203/145$, $\rho_{\mathrm Y}=74/261\approx0{,}284$, $s$ mới khi $T=\{\mathrm C\}$.

---

## 1. Kể lại như sinh viên

Tôi chỉ đọc mục "Mặt trang" và hình dự kiến.

### 1.1 Ý đồ của phần này

Ở mạch trước, ngưỡng TrustRank 0,16 bắt được cụm Y, P₁, P₂, nhưng bắt luôn A và C (`s05-01`). TrustRank thấp có hai lý do: trang ở xa T, hoặc trang là rác. Chỉ một con số thì không tách được hai lý do này (`s05-00`). Mạch này đặt TrustRank cạnh PageRank của chính trang, định nghĩa *khối lượng rác*, chạy thử trên đồ thị bảy trang và thấy ngưỡng 0 bắt đúng cụm (`s05-04`, `s05-05`). Sau đó mạch chỉ ra chỗ hỏng: tập tin cậy chứa một trang có bình luận (`s05-06`).

Hai chỗ còn hở:
- Ở `s05-01`, A và C là **trang tốt** chưa được nói ra. Mặt trang chỉ viết "bắt … cả A, C". Phải đến `s05-05` mới có chữ "bắt nhầm".
- **Tập tin cậy gồm những trang nào** thì không rút ra được từ trang chiếu (`s05-01`, `s05-04`, `s05-05`). Không trang nào của mạch ghi $T=\{\mathrm B,\mathrm D\}$. Chỉ `s05-06` ghi $T=\{\mathrm C\}$, và đó lại là trường hợp *sai*.

### 1.2 Phương pháp và thuật toán

**(a) Ngưỡng TrustRank (phương pháp trước, nhắc ở `s05-01`).** Trang có TrustRank dưới 0,16 bị đánh dấu. Tôi kể lại được.

**(b) KHỐI-LƯỢNG-RÁC (`s05-01` đến `s05-05`).**
- *Ý tưởng trong một câu:* đặt TrustRank cạnh PageRank của chính trang. Trang có phần lớn PageRank không đến từ tập tin cậy thì bị nghi.
- *Từng bước bằng lời:*
  1. tính PageRank của mọi trang;
  2. tính TrustRank với tập tin cậy, dùng cùng hệ số β;
  3. với mỗi trang, chia TrustRank cho PageRank, lấy 1 trừ đi, rồi trả danh sách;
  4. đánh dấu các trang có giá trị dương.
- *Vì sao giải được vấn đề:* kể được nhờ hình cột ở `s05-01`. Cả hai cột của A và C đều thấp, nên so với chính nó thì trang không "thiếu" tin cậy. Y có PageRank cao hơn hẳn TrustRank, và khoảng hở 0,164 được ghi "không đến từ T". Có một chỗ vướng: nhãn "xa T". Ở `s05-06` có hình đồ thị bảy trang, và tôi thấy A, C chỉ cách B, D một liên kết, nên không hiểu vì sao gọi là "xa".
- *Vì sao B, D có $s=-1{,}47$, tức TrustRank gấp khoảng 2,5 lần PageRank:* không rút ra được từ trang chiếu (`s05-01`, `s05-04`). Lý do là mặt trang không cho biết B, D là tập tin cậy.
- *Khác phương pháp trước ở đâu:*
  - phải thêm một phép lặp PageRank (`s05-03`);
  - ngưỡng đặt trên một tỷ lệ chứ không trên điểm tuyệt đối;
  - ngưỡng 0 có nghĩa là "TrustRank nhỏ hơn PageRank". Tôi chỉ suy ra điều này khi tự biến đổi công thức. Trang chiếu không nói ra.

**(c) Khi giả thiết bị vi phạm (`s05-06`).** Tôi kể được kết quả. Khi $T=\{\mathrm C\}$ và C có bình luận trỏ tới Y, Y có TrustRank cao nhất (0,284), nên $s_{\mathrm Y}$ chỉ còn 0,09. B, D thành hai trang bị nghi nhất (0,41). Còn hai chỗ chưa kể được:
- Giả thiết "cách ly gần đúng" **nghĩa là gì** thì không rút ra được từ trang chiếu (`s05-06`). Mặt trang chỉ có tên giả thiết.
- Vì sao B, D bị nghi nhất thì tôi chỉ đoán được. Mặt trang không có TrustRank của B, D, và hình cũng không chỉ đường tin cậy đi từ C tới B, D.

### 1.3 Các công thức chính

- **$s_i=\dfrac{r^*_i-\rho_i}{r^*_i}=1-\rho_i/r^*_i$ (`s05-02`)**
  - Tử (1) là phần PageRank không đến từ T. Mẫu (2) là toàn bộ PageRank. Thương là tỷ lệ của phần "không đến từ T" trong PageRank.
  - Dòng thế số cho Y: lấy $0{,}310-0{,}146$ chia $0{,}310$, được khoảng $0{,}53$. Kể lại được.
  - "Trực quan" cho biết $s<0$ khi trang nhận nhiều tin cậy hơn PageRank của nó. Nhưng **vì sao "phần đến từ T" lại vượt cả toàn bộ PageRank** thì không rút ra được từ trang chiếu (`s05-02`). Ý còn thiếu: TrustRank dồn toàn bộ phần dịch chuyển vào T, nên các trang ở gần T nhận nhiều hơn PageRank của chúng.
  - **$s$ gần 1 nghĩa là nghi vấn**: bản này đã bỏ ý này khỏi mặt trang `s05-02`. Hệ quả nêu ở mục 4.
- **Chi phí $K(4n+\ell)+K(5n+\ell)+n+n$ (`s05-03`)**
  - Ba nhãn gắn đúng với ba bước của listing, kể được.
  - Vì sao số hạng (2) có thêm $+n$ thì không rút ra được từ trang chiếu (`s05-03`). Đó là bước lập $v_T$, nằm bên trong TRUSTRANK.
- **Mệnh đề: $s_i\le1$, $\sum_ir^*_is_i=0$ (`s05-05`)**
  - Tôi kể được hệ quả: có trang dương thì phải có trang âm, nên các trang tốt mang dấu âm.
  - Vì sao tổng có trọng số bằng 0 và vì sao $s_i\le1$ thì không rút ra được từ trang chiếu (`s05-05`). Mặt trang không có chứng minh, dù chứng minh chỉ dài một dòng.
- **Dòng mẫu của A trong chạy tay (`s05-04`)**: $\tfrac{21}{145}\cdot\tfrac{29}{3}=\tfrac75$, rồi $s_{\mathrm A}=-\tfrac25$. Kể lại được.

### 1.4 Những chỗ cần sửa trước hết

1. $T=\{\mathrm B,\mathrm D\}$ không có trên mặt trang (`s05-01`, `s05-04`).
2. Vì sao $\rho$ có thể lớn hơn $r^*$, và $s$ gần 1 nghĩa là gì (`s05-02`).
3. Chứng minh một dòng của Mệnh đề 04.21 (`s05-05`).
4. Nghĩa của giả thiết cách ly gần đúng và đường tin cậy tới B, D (`s05-06`).
5. Nhãn "xa T" trên hình cột dễ mâu thuẫn với đồ thị (`s05-01`).

---

## 2. Các đề xuất lần trước đã được thực hiện ra sao

| Đề xuất lần trước | Trang | Thực hiện | Đánh giá |
|---|---|---|---|
| Lời dẫn nêu hai lý do TrustRank thấp; sửa `strand-keys` | `s05-00` | Có, dùng nguyên câu đề xuất | Tốt |
| Thêm trang ý tưởng với hình cột PageRank/TrustRank | `s05-01` | Có | **Tốt nhất trong lần sửa này.** Khoảng hở 0,164 ở Y mang nhãn "không đến từ T", trùng chữ với nhãn (1) của công thức ở `s05-02`, nên ví dụ và toán nối thẳng vào nhau. Còn thiếu hai điều: nhãn "nhận thêm từ T" ở A, C (không làm), và câu cơ chế trên mặt trang (đã chuyển thành nhãn hình, chấp nhận được) |
| Gộp định nghĩa với listing để bù trang | `s05-02`, `s05-03` | Không gộp. Trang thêm được bù bằng phép gộp ở mạch 2 (#34) | Chấp nhận được: deck vẫn 71/72 trang, và định nghĩa có trang riêng nên thoáng hơn |
| Gọi tên $r^*$, $\rho$; nhãn tử "phần không đến từ T", mẫu "toàn bộ PageRank" | `s05-02` | Có | Tốt. Nhãn cũ "phần nhờ tin cậy" từng gây hiểu sai, nay đã hết |
| Dòng thế số thập phân kèm $43/81$ | `s05-02` | Có | Tốt |
| "Trực quan": $s$ gần 1 thì nghi vấn; $s$ âm thì… | `s05-02` | **Một nửa.** Chỉ giữ vế $s<0$ | Thiếu vế "gần 1 thì nghi vấn", dẫn tới mâu thuẫn với lời giải Bài tập 04.4 (mục 4) |
| Chuyển dòng chi phí sang trang đánh giá | `s05-03` | Bác bỏ (#77); thay bằng nhãn theo bước | Hợp lý: nhãn (1), (2), (3) ghép thẳng với ba bước của listing |
| Chuyển vị bảng chạy tay, mỗi bước một fragment | `s05-04` | Có. Gộp còn năm cột, bỏ hàng $\rho/r^*$ | Tốt về cấu trúc, vì ba fragment khớp ba bước của listing. Nhưng hai hàng $r^*$ và $\rho$ ghi bằng phân số, nên khó so với hình cột ngay trước đó (mục 4) |
| Câu hỏi rút gọn; "B, D" thay cho "B = D" | `s05-04` | Có | Tốt |
| Hình hai trục ngưỡng thay hình dùng lại | `s05-05` | Có | Tốt. Cần sửa chỗ nhãn A, Y chồng nhau (mục 4) |
| Đưa Mệnh đề 04.21 lên trang, kèm vế "vì…" | `s05-05` | **Một nửa.** Có phát biểu, bỏ chứng minh | Lệch bước "tính chất (có chứng minh nếu có)" |
| Ví dụ khác β xuống ghi chú diễn giả | `s05-05` | Có | Tốt; nay khớp §4 của phần chung |
| Tên giả thiết và $\rho_{\mathrm Y}$ lên mặt trang | `s05-06` | Có tên giả thiết và $\rho_{\mathrm Y}$; không ghi $\rho_{\mathrm B}$ | Còn thiếu nghĩa của giả thiết và lý do B, D bị nghi |
| Nhãn hình "$s$ cũ / $s$ mới" | `s05-06` | Có, và **sửa đúng** $s$ cũ của B, D là $-1{,}47$ (báo cáo trước ghi nhầm 0,47) | Tốt |
| Thông tin nguồn số liệu cho bài tập | `s05-07` | Ghi thẳng $r^*$ (#81) thay cho dòng nguồn | Tốt hơn đề xuất cũ và đúng NT-DSFA-8 |
| Cập nhật phần chung (§3, §4, §5, §0) | chung | Có | Khớp: Mệnh đề 04.21 ở `s05-05`; Nhận xét 04.22 chỉ ở ghi chú diễn giả; hai hình mới có trong §5 |

Tóm lại, năm điểm yếu lớn của bản trước đều đã được xử lý: thiếu ý tưởng, nhãn công thức sai nghĩa, chạy tay không theo bước, đánh giá không có hình, và chỗ lệch với phần chung. Phần còn lại chủ yếu là những ý đã bị cắt bớt: vế "gần 1", chứng minh của Mệnh đề, nghĩa của giả thiết.

---

## 3. Đối chiếu trình tự NT-DSFA-14 (cải tiến, vòng rút gọn)

| Bước | Trang | Đánh giá |
|---|---|---|
| Mở từ giới hạn của thuật toán chính ("lặp lại từ ý tưởng") | `s05-00`, `s05-01` | Đạt |
| Ý tưởng | `s05-01` | Đạt, có hình |
| Định nghĩa (công thức trung tâm) | `s05-02` | Đạt |
| Mã giả có hàm con tên riêng, gọi lại PAGERANK và TRUSTRANK | `s05-03` | Đạt |
| Độ phức tạp | `s05-03`, cùng trang listing | **Lệch nhẹ, chấp nhận được.** Trong trình tự đầy đủ, chi phí thuộc bước đánh giá, sau chạy tay. Ở vòng rút gọn (ý tưởng, mã giả, độ phức tạp), đặt chi phí cạnh listing vẫn giữ được chạy tay ngay sau mã giả. Hệ quả: trang đánh giá `s05-05` không nhắc chi phí. Không cần sửa |
| Chạy tay ngay sau mã giả, số liệu hiện dần | `s05-04` ▶ | Đạt: ba fragment theo ba bước, lời giải ở fragment cuối. Không có hình hiện dần, nhưng trang sau có hình, nên chấp nhận được |
| Tính chất có chứng minh | `s05-05` | **Lệch.** Mệnh đề 04.21 có phát biểu nhưng không có chứng minh, dù chứng minh chỉ một dòng và đặt được trong công thức hiển thị (không tính vào số đếm) |
| Đánh giá (bất biến; thời gian, bộ nhớ; tốt nhất, xấu nhất) | `s05-05`, `s05-06` | Đạt ở mức vòng rút gọn. $\sum r^*s=0$ đóng vai một phép kiểm. Chi phí ghi theo $K$ là cận xấu nhất nhưng không nói rõ là cận; nhắc ở ghi chú diễn giả là đủ |
| Giả thiết không được bỏ | `s05-06` | Đạt về vị trí, thiếu nội dung (mục 4) |
| Cài đặt | không có | Đúng: vòng rút gọn không có trang cài đặt |
| Ứng dụng | không lặp | Đúng: ứng dụng đã ở mạch 1; Tình huống 04.3 dùng làm giả thiết, không làm ứng dụng |
| Bài tập cuối mạch | `s05-07` | Đạt |

Mạch này dài hơn mức tối thiểu của vòng rút gọn: có thêm định nghĩa, chạy tay, đánh giá và giả thiết. Phần thêm đều có lý do (NT23, NT33) và không vượt trần trang.

---

## 4. Vấn đề và đề xuất theo trang (xếp theo mức ưu tiên)

### Ưu tiên 1: ghi tập tin cậy lên mặt trang (`s05-01`, `s05-04`)

- **Vấn đề:** cả mạch không có $T=\{\mathrm B,\mathrm D\}$. Vì vậy sinh viên không giải thích được vì sao cột TrustRank của B, D cao vọt (0,231), vì sao $s_{\mathrm{B}}=-1{,}47$, và vì sao `s05-06` gọi các giá trị đó là "$s$ cũ".
- **Đề xuất:**
  - `s05-01`, trên hình: nhóm cột "B, D" có viền đôi và nhãn "tập T", cùng kiểu với C ở `s05-06`. Nhãn hình không tính vào số đếm.
  - `s05-04`: câu hỏi đổi thành "**Câu hỏi:** với $T=\{\mathrm B,\mathrm D\}$, ngưỡng $s_i>0$ bắt: …". Số đếm tăng 2, thành 39/40.

### Ưu tiên 2: nghĩa của $s$ và mâu thuẫn với bài tập (`s05-02`, `s05-07`)

- **Vấn đề:**
  - Bản này bỏ vế "$s$ gần 1 thì nghi vấn". Cả mạch chỉ còn quy tắc "ngưỡng 0" (`s05-00` khóa "ngưỡng 0", `s05-04`, `s05-05`).
  - Với Bài tập 04.4 (`s05-07`), sinh viên áp ngưỡng 0 sẽ đánh dấu A (0,162), C (0,302) và D (0,050). Lời giải ở ghi chú lại kết luận "cả bốn giá trị gần 0 hơn gần 1, nên không trang nào nghi vấn". Sinh viên làm đúng theo trang chiếu mà vẫn ra kết luận ngược lời giải.
  - Lý do $\rho$ có thể lớn hơn $r^*$ cũng chưa có trên mặt trang.
- **Đề xuất `s05-02`:** thay dòng "Trực quan" bằng "**Trực quan.** $s_i$ gần 1: nghi vấn; $s_i<0$: TrustRank vượt PageRank." Dòng mới khoảng 11 đơn vị, dòng cũ khoảng 13, nên tổng còn khoảng 36/40. Câu này ăn khớp với hình cột vừa xem: cột gạch chéo cao hơn cột xám thì $s$ âm.
- **Đề xuất `s05-05`:** dòng đầu viết thành "Trên đồ thị bảy trang, ngưỡng $s_i>0$ đánh dấu đúng Y, P₁, P₂; …". Như vậy rõ ràng 0 là ngưỡng của ví dụ, không phải quy tắc chung. Nếu số đếm vượt 30, bỏ vế "A, C không còn bị bắt nhầm", vì hình đã có nhãn "hết bắt nhầm".
- **Ghi chú diễn giả `s05-07`:** nói rõ rằng với bốn giá trị này, ngưỡng 0 đánh dấu ba trang, nhưng cả bốn đều xa 1.

### Ưu tiên 3: hình cột ở `s05-01`

- **Nhãn "xa T, cả hai thấp" trên A, C.** Trên đồ thị (hình `s05-06`), A nhận liên kết thẳng từ B và C nhận liên kết thẳng từ D, nên chữ "xa" dễ bị bắt bẻ. Đề xuất đổi thành "ngoài T, cả hai thấp" (5 âm tiết). Câu "bỏ được yếu tố khoảng cách" trên mặt trang vẫn giữ theo ghi chú.
- **Thêm nhãn "nhận thêm từ T"** (4 âm tiết) ở chỗ cột TrustRank của A vượt cột PageRank. Đây là hình ảnh của câu "Trực quan" ở `s05-02` và giải thích dấu âm trước khi sinh viên gặp nó trong bảng chạy tay.
- **Đường ngưỡng 0,16 cắt ngang cả cột PageRank.** Cột PageRank của P₁, P₂ (0,153) nằm sát dưới vạch, nên sinh viên dễ đọc nhầm là PageRank cũng bị áp ngưỡng. Đề xuất: chỉ năm cột gạch chéo dưới ngưỡng được viền đậm, kèm nhãn trên vạch "ngưỡng TrustRank". Cột xám không có viền.
- **Mặt trang, dòng 1:** "… và bắt nhầm cả A, C" (thêm 1 đơn vị, thành 27/30). Như vậy A, C là trang tốt ngay từ trang ý tưởng.

### Ưu tiên 4: chứng minh Mệnh đề 04.21 và cân bằng trên hình (`s05-05`)

- **Thêm một công thức hiển thị** ngay dưới dòng Mệnh đề. Công thức hiển thị không tính vào số đếm, nên số đếm giữ 27/30.
  $$s_i=1-\frac{\rho_i}{r^*_i}\le1,\qquad \sum_ir^*_is_i=\sum_i\big(r^*_i-\rho_i\big)=\underbrace{1}_{\text{PageRank}}-\underbrace{1}_{\text{TrustRank}}=0$$
  Sinh viên kể lại được: tổng PageRank và tổng TrustRank đều bằng 1, nên phần dư của cụm phải bằng phần thiếu của các trang tốt.
- **Tùy chọn, nếu ghi chú diễn giả còn chỗ:** cân bằng bằng số, lấy thẳng từ hình cột ở `s05-01`. Tổng các khoảng hở ở cụm là $0{,}164+2\cdot0{,}095\approx0{,}35$. Tổng các phần vượt ở trang tốt là $0{,}042+2\cdot0{,}137+0{,}037\approx0{,}35$.
- **Hình `hai-truc-nguong-slide.svg`:**
  - A (0,145) và Y (0,146) trên trục trên cách nhau khoảng 4 px. Nếu không xử lý, hai nhãn đè lên nhau, mà đây lại chính là khẳng định của hình. Đề xuất: nhãn A đặt trên trục, nhãn Y đặt dưới trục, hai chấm dời ngang một chút kèm đường dẫn ngắn, thêm nhãn "gần như bằng" (4 âm tiết).
  - Trục trên vẽ cùng tỷ lệ và cùng vị trí ngưỡng với `trustrank-truc-so-slide.svg` của `s04-10`, để sinh viên nhận ra đó là hình cũ.
  - Vùng "bị đánh dấu" trên hai trục nằm ở hai phía ngược nhau: bên trái 0,16 ở trục trên, bên phải 0 ở trục dưới. Đề xuất tô vùng này bằng cùng một kiểu gạch trên cả hai trục, thay cho ngoặc. Khi đó đường nét đậm của A, C đi từ vùng gạch xuống vùng trắng, và chữ "hết bắt nhầm" nhìn thấy được ngay.

### Ưu tiên 5: bảng chạy tay (`s05-04`)

- **Vấn đề 1:** hai hàng $r^*$ và $\rho$ ghi bằng phân số (19/203, 67/290, 38/261, 76/1305). Trong khi đó hình cột ngay trước và hình hai trục ngay sau đều dùng số thập phân. Sinh viên phải tự đổi để nhận ra cùng một bộ số, và khó so $67/290$ với $19/203$ để dự đoán dấu trước khi hàng *so sánh* hiện ra.
- **Vấn đề 2:** việc được giao (tính tỷ số của C) cho đúng $7/5$, trùng với dòng mẫu của A. Sinh viên không thu được gì mới.
- **Đề xuất:**
  - Hai hàng $r^*$, $\rho$ ghi số thập phân ba chữ số, đúng như trên hình cột. Số trong ô bảng không tính vào số đếm.
  - Dòng mẫu của A giữ phân số đúng, trong công thức hiển thị, để vẫn có phép tính chính xác.
  - Việc của sinh viên đổi thành: "sau hàng *TrustRank*, so hai hàng theo từng cột và đoán dấu của $s$: $\rho<r^*$ thì $s>0$". Đây là trực giác chính của mạch, và sinh viên chọn được phương án của câu hỏi mà không phải tính.
  - Nếu muốn giữ phân số để tránh lệch làm tròn (0,231/0,094 cho −1,46, khác −1,47), cần nói rõ hàng *so sánh* tính từ giá trị đúng.
- **Nhỏ:** đặt một ngoặc hay viền đậm "cụm" trên hai cột Y và "P₁, P₂", cùng kiểu với ngoặc ở `s05-01`.

### Ưu tiên 6: giả thiết bị vi phạm (`s05-06`)

Mặt trang đang ở 27/30, nên mọi bổ sung đặt trên nhãn hình (≤ 5 âm tiết, không tính vào số đếm).
- **Nghĩa của giả thiết:** cạnh C → Y mang nhãn "trỏ tới rác" (4 âm tiết). Nhãn "bình luận" chuyển xuống đỉnh C thành "có bình luận". Khi đọc cùng dòng "Giả thiết: cách ly gần đúng; $T=\{\mathrm C\}$ vi phạm", sinh viên hiểu được giả thiết là "trang tốt không trỏ tới rác".
- **Vì sao B, D bị nghi nhất:** tô đậm đường C → A → B và A → D, nhãn "tin cậy qua A" (4 âm tiết). Sinh viên thấy được tin cậy phải đi hai bước, chia ba ở A, nên TrustRank của B, D nhỏ so với PageRank của chúng (0,094). Đề xuất này giữ được quyết định không ghi $\rho$ của trang khác lên mặt trang.
- **Nhỏ:** "$s$ mới" của Y (0,09) và của P₁, P₂ (0,26) vẫn dương. Có thể thêm nhãn "vẫn bắt, yếu" ở cụm để sinh viên thấy cụm chưa bị bỏ sót hẳn, chỉ bị xếp sau B, D.

### Ưu tiên 7: listing và chi phí (`s05-03`)

- **Nhãn chi phí:** đổi nhãn (2) thành "(2) TrustRank, kể lập $v_T$". Nếu vượt 6 âm tiết, ghi ý này ở ghi chú diễn giả.
- **Việc của sinh viên:** "ghép số hạng với bước" nay quá dễ, vì nhãn đã ghép sẵn. Đề xuất đổi thành câu hỏi miệng lấy từ Tình huống 04.2: "thử hai tập T thì tốn bao nhiêu, khi PageRank không phụ thuộc T?" Đáp án là $K(4n+\ell)+2\big(K(5n+\ell)+2n\big)$. Câu này mang được điểm thực hành "PageRank chỉ tính một lần" mà không thêm chữ lên trang.

### Các trang còn lại

- **`s05-02`, việc của sinh viên:** "tính $s_{\mathrm Y}$" trùng đúng dòng thế số trên trang. Đề xuất cho sinh viên tính $s$ của P₁ từ hình cột, $1-0{,}058/0{,}153\approx0{,}62$. Không chọn A, vì $s_{\mathrm A}$ sẽ lộ đáp án câu hỏi ở `s05-04`.
- **`s05-07`:** thêm "trên đồ thị bốn trang" vào dòng câu hỏi (trần 60, còn chỗ).
- **`s05-00`:** đạt, giữ nguyên.

### Ngân sách trang

Không đề xuất nào thêm trang. Mọi bổ sung đều thuộc một trong ba loại: nhãn hình (không tính vào số đếm), công thức hiển thị (không tính), hoặc thay chữ với số đếm tương đương. Mạch 5 giữ 8 trang và 12 phút, deck giữ 71/72. Số đếm sau sửa ước như sau: `s05-01` 27/30, `s05-02` khoảng 36/40, `s05-04` khoảng 39/40, `s05-05` từ 27 đến 30/30, `s05-06` 27/30. Phần chung không cần đổi, trừ mô tả hai hình ở §5 nếu nhận các nhãn mới.

---

## 5. Chấm điểm

Lý do không có tiêu chí nào đạt 9:
- **Ý đồ của mạch** và **Hiểu trực quan thuật toán:** mục Kể lại còn chỗ không rút ra được từ trang chiếu. Tập $T$ vắng mặt (`s05-01`, `s05-04`); chưa rõ vì sao $\rho>r^*$ (`s05-02`); giả thiết chưa có nghĩa (`s05-06`).
- **Liên kết ví dụ–toán:** ý 3 chưa đủ, vì thiếu chứng minh của Mệnh đề và lý do của $+n$.

So với bản trước, mọi tiêu chí đều tăng rõ, nhờ trang ý tưởng có hình cột, hình hai trục và bảng chạy tay theo bước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

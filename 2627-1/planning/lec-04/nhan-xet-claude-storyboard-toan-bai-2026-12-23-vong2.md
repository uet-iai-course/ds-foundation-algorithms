# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 04, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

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
# Nhận xét storyboard Bài 04, vòng 2: kế hoạch chung và mạch truyện cả bài

**Tóm tắt.** Bản sửa giải quyết phần lớn nhận xét vòng trước. Các liên kết giữa mạch giờ nằm ngay trên mặt trang, không chỉ trong bảng mạch:
- `s02-00` nói rõ cần tính điểm mà không lưu sẵn véc-tơ cho mỗi người;
- hình ba phương án ở `s03-01` có ô "?" được điền ở `s03-07`;
- `s04-04` định nghĩa TrustRank là PageRank theo chủ đề;
- mạch 5 mở bằng trang ý tưởng có hình cột (`s05-01`);
- bản đồ chương xuất hiện ở `s01-04` và được dùng lại ở `s07-03`.

Ba trang chạy tay đã có hình. `s04-06` (đồ thị bảy trang tô dần theo vòng) là trang trực quan nhất bài.

Còn bốn chỗ sinh viên chưa tự kể lại được:
1. Phản ví dụ bù nút cụt (`s03-03`, `s03-04`) vẫn dài hai trang, tách khỏi mạch chính, và cơ chế hỏng không đọc ra được từ trang.
2. Mặt trang chưa nói vì sao ngưỡng TrustRank không thể tách Y khỏi A (`s04-10`).
3. Hai trang thiếu hình đúng chỗ sinh viên cần: `s06-05` (vòng 1 của HITS) và dòng thế số ở `s02-01`.
4. Bước đánh giá chưa nói cận sai số dùng để làm gì (`s02-07`, `s02-08`), và chưa nêu trường hợp tốt nhất, xấu nhất, trung bình ở `s02-09`, `s04-08`, `s06-10`.

---

## 1. Kể lại như sinh viên (chỉ từ "Mặt trang" và hình dự kiến)

### 1.1 Ý đồ của phần này

PageRank của Bài 03 cho mỗi trang một điểm chung, và điểm đó không đáp ứng ba nhu cầu:
- người tìm «jaguar» về xe cần trang về xe lên trước (B, D phải vượt C), nhưng lưu một véc-tơ cho mỗi người tốn $8\cdot10^{18}$ byte (`s01-06`, `s01-07`);
- chỉ một bình luận trên trang C đủ để cụm Y, P₁, P₂ đưa Y lên đầu, gấp 3 lần A (`s01-09`);
- trang danh mục và trang học phần cần hai điểm khác nhau, trong khi PageRank gộp hai vai trò làm một (`s01-10`).

Bài đi từ phép lặp của Bài 03. Đổi nơi dịch chuyển thì được PageRank theo chủ đề, TrustRank và khối lượng rác; tách thành hai điểm thì được HITS. Cuối bài, bản đồ chương có thêm lớp trả lời, chọn phương pháp theo đầu ra và nêu giả thiết phải giữ (`s01-04`, `s07-03`).

Sinh viên kể lại được ý này đầy đủ, nhờ bản đồ ở `s01-04`. Chỗ yếu duy nhất: câu hỏi trung tâm ở `s01-05` trừu tượng ("còn cho những điểm xếp hạng nào?"). Sinh viên phải nhìn sang bản đồ mới biết có ba câu hỏi con.

### 1.2 Từng phương pháp

**PageRank theo chủ đề (mạch 2)**
- *Ý tưởng:* giữ phép lặp của Bài 03 nhưng cho người lướt nhảy về các trang của $S$, thay vì về mọi trang.
- *Từng bước:* bắt đầu với điểm dồn hết vào $S$. Mỗi vòng:
  1. cộng điểm đang nằm ở nút cụt;
  2. mỗi trang chia điểm đều cho các trang nó trỏ tới;
  3. mọi trang nhận phần bù nút cụt như nhau;
  4. riêng các trang của $S$ nhận thêm phần dịch chuyển.

  Sau đó đo tổng thay đổi và dừng khi đủ nhỏ.
- *Vì sao giải được:* ngay từ vòng 1, B hơn C đúng $\tfrac1{10}$ (`s02-05`), và kết quả không cần lưu trước cho từng người.
- *Khác Bài 03:* chỉ khác dòng dịch chuyển và bước khởi tạo (`s02-03`, khung "khác Bài 03" ở `s02-04`).
- *Chỗ thiếu:*
  - Dòng thế số hàng B ở `s02-01` dùng các hệ số $\tfrac13$, $\tfrac12$ và các phân số $\tfrac9{35}$, $\tfrac{59}{210}$. Trang không có đồ thị, còn `s01-07` chỉ ghi số thập phân. **Không rút ra được từ trang chiếu (`s02-01`).**
  - Thuật toán dừng khi $\Delta\le\tau$, nên khi dừng sai số còn bao nhiêu? `s02-07` chỉ xét trường hợp $\Delta=0$, còn `s02-08` cho cận mà không nói dùng cận vào việc gì. **Không rút ra được từ trang chiếu (`s02-07`, `s02-08`).**

**Ghép véc-tơ chủ đề tính trước (mạch 3)**
- *Ý tưởng:* tính trước một véc-tơ cho mỗi chủ đề; mỗi truy vấn chỉ mang $k$ trọng số và lấy tổng có trọng số của các véc-tơ đó.
- *Từng bước:* pha tính trước chạy PageRank theo chủ đề một lần cho mỗi chủ đề và lưu lại. Khi có truy vấn, mỗi trang ứng viên (trang chứa từ truy vấn) cộng các điểm đã lưu theo trọng số, rồi xếp giảm dần.
- *Vì sao đúng:* điểm theo chủ đề tuyến tính theo nơi nhảy về, vì "mọi nhóm người lướt cùng liên kết" (`s03-02`).
- *Khác mạch 2:* không lặp khi có truy vấn. Chi phí giảm từ $1{,}3\cdot10^{12}$ xuống $31\,000$ phép toán, đổi lại chỉ ghép được các phân phối trộn từ $k$ chủ đề (`s03-07`).
- *Chỗ thiếu:*
  - `s03-03` ghi "bỏ cạnh C → A" mà không nói việc này làm C thành nút cụt.
  - Trang không giải thích "bù nút cụt theo $v$" nghĩa là gì: điểm của nút cụt quay về chủ đề đang tính, thay vì chia đều cho mọi trang.
  - $\beta=\tfrac12$ là lần duy nhất trong bài lệch khỏi $\tfrac45$, và không có lý do trên trang.
  - `s03-04` viết "Bước «$\bar M$ chung» hỏng", nhưng chuỗi chứng minh ở `s03-02` không gắn nhãn bước nào là "$\bar M$ chung".
  - Trang không nói vì sao người cài đặt phải quan tâm tới cách bù nút cụt.

  **Không rút ra được từ trang chiếu (`s03-03`, `s03-04`).**

**TrustRank (mạch 4)**
- *Ý tưởng:* chạy PageRank theo chủ đề với tập chủ đề là các trang người kiểm đã xác nhận tốt. Cụm không nhận dịch chuyển, nên tin cậy chỉ vào cụm qua cạnh bình luận.
- *Từng bước:* lập phân phối đều trên $T$ rồi gọi lại thủ tục của mạch 2. Tin cậy lan một liên kết mỗi vòng: B, D có điểm ở vòng 0; A, C ở vòng 1; Y ở vòng 2; P₁, P₂ ở vòng 3 (`s04-06`).
- *Vì sao giải được:*
  - hai phần ba điểm của Y đến từ dịch chuyển (thanh phân rã ở `s04-02`);
  - TrustRank gạch bỏ cả hai số hạng dịch chuyển, chỉ còn phần đến từ ngoài (`s04-09`);
  - $y_\rho$ không chứa $m$, nên thêm trang hỗ trợ không giúp gì.
- *Khác mạch 2:* chỉ khác phân phối $v$ (`s04-05`).
- *Chỗ thiếu:*
  - Hệ số khuếch đại $1/(1-\beta^2)$ có nhãn "giữ β²" trên hình `s04-01`, nhưng sinh viên không thấy vì sao "giữ $\beta^2$ mỗi vòng" lại thành nhân $25/9\approx2{,}8$. Dòng thế số ghi thẳng $\tfrac{190}{1827}$, giấu mất phép nhân. **Không rút ra được từ trang chiếu (`s04-02`).**
  - Trên hình `s04-06`, nhãn cạnh C → Y là "½·⅕" $=\tfrac1{10}$, trong khi bảng ghi $\rho^2_{\mathrm Y}=\tfrac2{25}$. Nhãn thiếu hệ số $\beta$, nên sinh viên đối chiếu hình với bảng sẽ không khớp.

**Khối lượng rác (mạch 5)**
- *Ý tưởng:* so TrustRank với PageRank của chính trang. Trang xa $T$ có cả hai điểm cùng thấp; trang trong cụm có PageRank cao hơn TrustRank nhiều (`s05-01`).
- *Từng bước:* chạy PageRank, chạy TrustRank với cùng $\beta$, rồi với mỗi trang lấy 1 trừ tỷ số TrustRank trên PageRank. Trang có kết quả dương thì bị đánh dấu.
- *Vì sao giải được:* A, C có $s=-0{,}40$, còn Y, P₁, P₂ có $s>0$. Khi chuyển từ trục TrustRank sang trục khối lượng rác, A, C sang phía an toàn (`s05-04`, `s05-05`).
- *Khác mạch 4:* dùng hai điểm thay một, và ngưỡng cố định 0 thay ngưỡng 0,16 chọn tay.
- *Chỗ thiếu:*
  - Hình cột `s05-01` chưa nói "cột TrustRank thấp hơn cột PageRank" chính là "$s>0$". Sinh viên phải tự nối hình này với định nghĩa ở trang sau.
  - Vì sao $\sum_ir^*_is_i=0$, và vì sao có trang dương thì phải có trang âm. **Không rút ra được từ trang chiếu (`s05-05`).**

**HITS (mạch 6)**
- *Ý tưởng:* mỗi trang có hai điểm định nghĩa lẫn nhau. Thuật toán lặp hai lượt cộng xen kẽ, mỗi lượt chia cho số lớn nhất.
- *Từng bước:* mọi trang bắt đầu với điểm trung tâm 1. Lượt uy tín: mỗi trang cộng điểm trung tâm của các trang trỏ tới nó, rồi chuẩn hóa. Lượt trung tâm: mỗi trang cộng điểm uy tín của các trang nó trỏ tới, rồi chuẩn hóa. Dừng khi thay đổi lớn nhất đủ nhỏ.
- *Vì sao phải chia:* không chia thì điểm tăng 6, 29, 139 (`s06-01`).
- *Khác PageRank:* có hai véc-tơ, chuyển nguyên điểm thay vì chia theo bậc ra, chuẩn hóa theo số lớn nhất (`s06-03`). Bản chất là phép lặp lũy thừa trên $LL^{\mathsf T}$, nên tốc độ hội tụ do $\lambda_2/\lambda_1$ quyết định (`s06-08` đến `s06-10`).
- *Lời giải câu hỏi về C:* "chưa chia thì $h_{\mathrm C}$ luôn bằng 1, còn $h_{\mathrm A}$ tăng". Lời giải này khớp với dãy ở `s06-01`. Câu hỏi của mạch 6 rất tốt.
- *Chỗ thiếu:* để tính hàng *lượt uy tín* ở `s06-05` cần biết trang nào trỏ tới trang nào, nhưng trang không có hình. Hình gần nhất ở `s06-01`, cách bốn trang. **Không rút ra được từ trang chiếu (`s06-05`).**

### 1.3 Công thức chính

| Công thức (trang) | Kể lại được | Chỗ thiếu |
|---|---|---|
| $F$ (`s01-02`) | (1) điểm đi theo liên kết; (2) dịch chuyển đều | — |
| $F_v$ (`s02-01`) | (1) theo liên kết; (2) điểm nút cụt chia đều; (3) dịch chuyển chỉ về $S$; kết quả là điểm vòng sau | các hệ số trong dòng thế số cần đồ thị (đã nêu ở 1.2) |
| Giữ phân phối (`s02-02`) | tổng phần liên kết bằng 1, tổng $v$ bằng 1, nên tổng mới bằng 1; vì vậy khởi tạo bằng $v$ | — |
| Cận sai số $\tfrac{\beta}{1-\beta}\Delta_t$ (`s02-08`) | (1) hệ số 4; (2) $\Delta_t$ đo được sau mỗi vòng | dòng Trực quan giải thích hệ số $\beta$, không giải thích $\beta/(1-\beta)$; không nói $\Delta_1=\tfrac4{25}$ nằm ở hàng nào của bảng chạy tay; không nói "dừng ở $\Delta\le\tau$ thì sai số $\le4\tau$" |
| $K_\varepsilon$ (`s02-09`) | số vòng cho sai số $10^{-8}$ | mặt trang không nói công thức này giải từ $2\beta^t\le\varepsilon$ |
| Tính tuyến tính (`s03-02`) | vế trái: điểm của dịch chuyển trộn; vế phải: tổng có trọng số các véc-tơ tính trước | — |
| Hai phương trình của cụm (`s04-01`) | đọc từ ba loại mũi tên: $x$ từ ngoài, $\beta y/m$, $\beta p$, $b$ | — |
| $y$ (`s04-02`) | (2), (3) là dịch chuyển, chiếm 0,206 trên thanh | (1) "khuếch đại": không thấy hệ số $25/9$ |
| $y_\rho$ (`s04-09`) | hai số hạng dịch chuyển bị gạch, còn phần từ ngoài được khuếch đại, không có $m$ | — |
| $s_i$ (`s05-02`) | tỷ lệ PageRank không do $T$ giải thích; âm khi trang được tin cậy hơn PageRank của nó | nhãn (1) "phần không đến từ T" lại âm ở bốn trang tốt: một "phần" thì khó âm |
| $\sum_ir^*_is_i=0$ (`s05-05`) | phát biểu | lý do (xem 1.2) |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$ (`s06-02`) | (1), (2), (3) đủ | $a^*$ xuất hiện trước khi chạy, không rõ nguồn (chấp nhận được với vai trò "kiểm") |
| Khai triển $(LL^{\mathsf T})^t\mathbf 1/\lambda_1^t$ (`s06-09`) | (1) phần còn lại; (2) co về 0 | $\gamma_i$ không được gọi tên (nhỏ) |
| Chi phí $5n+\ell$, $K(9n+2\ell)+2n$, $8n+2\ell$ | cộng từ bảng bước | — |

---

## 2. Đề xuất vòng trước: đã làm gì, làm tốt đến đâu

Mã trang vòng trước đã đổi; bảng dưới ghi mã mới.

| Đề xuất vòng trước | Trạng thái | Đánh giá |
|---|---|---|
| Hình đồ thị trên các trang ▶ | phần lớn | `s04-06` tốt nhất bài (năm lớp hiện cùng hàng bảng); `s06-06` hình H2 bốn lớp, nhãn cạnh ra đúng số; `s02-05` có H1 nhỏ với trọng số cạnh nhưng **hình đứng yên**. Chưa làm: `s06-05`, `s02-01`. |
| Thế kẹt hai giới hạn ở `s03-01` | đã làm tốt | Hình ba cột, ô "?" được điền ở `s03-07`: vòng khép đẹp. |
| Trang ý tưởng mạch 5 | đã làm (`s05-01`) | Hình cột thay biểu đồ phân tán, đọc được. Còn thiếu nhãn nối với ngưỡng $s>0$. |
| Sửa chú giải $s_i$ | đã làm | Dòng Trực quan nêu $s<0$. Nhãn (1) còn lệch nghĩa. |
| Câu ngưỡng ở `s04-10` | một phần | Đã đủ P₁, P₂, thống nhất với `s05-01`. Chưa nêu điểm mấu chốt $\rho_{\mathrm Y}=0{,}146>\rho_{\mathrm A}=0{,}145$. |
| Mạch 1: $T$ ở `s01-08`, "PageRank gộp" ở `s01-10`, bản đồ ở `s01-04` | đã làm tốt | Bản đồ được dùng lại ở `s07-03`, nên mở và kết bài cùng một hình. |
| Cột "Vai trò trong hệ thống" ở `s01-12` | một phần | Đổi tên cột, bỏ NetworkX. Ô vai trò vẫn chưa nói thuật toán làm gì trong hệ thống (mục 3.1). |
| Bộ nhớ và số vòng ở `s02-09` | đã làm | Có bộ nhớ, 86 vòng, 21 vòng. Hàng "số vòng xấu nhất \| $K$" khó hiểu; tốt nhất và trung bình chưa có nhãn. Dòng "hai cận" không làm. |
| Bất biến TrustRank | đã làm, vượt đề xuất | Trang riêng `s04-08` cộng dòng "Đúng, hội tụ như Thuật toán 04.4" ở `s04-05`. |
| "HITS là lặp lũy thừa" | đã làm, đặt sai chỗ | Câu này nằm ở ý *kết thúc* của bất biến (`s06-08`), mà đó không phải là kết luận khi vòng lặp dừng. |
| TÍNH-TRƯỚC có tên | làm theo cách khác | Vòng không tên (T4, chờ sửa ghi chú). Chấp nhận được. |
| Hình hai nhánh ở `s02-01` | làm theo cách khác | H1 tô màu ở `s02-03`, hai công thức đặt cạnh nhau: tốt hơn đề xuất. Nhưng `s02-01` vẫn không có hình. |
| Hình cụm ở `s04-01`, đồ thị tin cậy ở `s04-04`, công thức gạch ở `s04-09` | đã làm tốt | Mạch 4 giờ trực quan nhất bài. |
| Vòng $\beta^2$ và dãy $x,\beta^2x,\dots$ ở `s04-02` | một phần | Có nhãn "giữ β²" và thêm thanh phân rã (tốt). Hệ số khuếch đại vẫn chưa thấy được. |
| Câu hỏi mạch 2 chuyển sang ▶; câu hỏi mạch 6 về C | đã làm tốt | Cả hai nhắm đúng hiểu nhầm. |
| Câu hỏi mạch 3 chuyển sang ▶ `s03-06`; gộp `s03-03`, `s03-04` | không làm | Vẫn hai trang, đồ thị khác, $\beta$ khác, không hình. |
| Câu hỏi trung tâm `s01-05` tách ba dòng | không làm | Chọn chép đúng câu của ghi chú. Bản đồ `s01-04` bù được một phần. |
| Lỗi nhỏ | 3/5 | Đã bỏ câu "$v$ không là phân phối", sửa liên kết 2 → 4, thống nhất `s04-10`/`s05-01`. Còn $\beta=\tfrac12$ chưa có lý do, và `s07-03` trộn đơn vị. |

**Một điểm ghi chép lệch:** §16, dòng #41 ghi đã làm "Với $\tau>0$ và $\Delta\le\tau$", nhưng mặt trang `s02-07` lại viết "*kết thúc:* $\Delta=0$ cho $r=F_v(r)$", và mục Quyết định của trang ghi "bỏ «$\Delta\le\tau>0$»". Cần thống nhất (xem đề xuất 4).

---

## 3. Mạch truyện cả bài

### 3.1 Thứ tự, câu hỏi, đầu ra, liên kết

- **Thứ tự 1 → 8:** đúng, nên giữ. Sau bản sửa, bảng mạch ghi đúng liên kết 2 → 4. Mạch 3 là nhánh rẽ, và bản đồ `s01-04` thể hiện điều này bằng mũi tên "dùng lại" từ ô mạch 2 sang ô mạch 4.
- **Liên kết trên mặt trang:**
  - 1 → 2 qua `s02-00`;
  - 2 → 3 qua `s02-09` ("Mỗi $v$ mới: $1{,}3\cdot10^{12}$") và `s03-01`;
  - 2 → 4 qua `s04-04`, `s04-05`;
  - 4 → 5 qua `s04-10`, `s05-00`, `s05-01`;
  - 5 → 6 chỉ nối ngầm: dãy $(6,3,1,4,0)$ ở `s06-01` là kết quả của `s01-11`.

  Nên thêm ba chữ "như lượt đầu" trước dãy ở `s06-01` (dưới trần 30).
- **4 → 5 chưa sắc:** `s04-10` chỉ nói ngưỡng 0,16 bắt nhầm A, C. Sinh viên sẽ nghĩ hạ ngưỡng xuống là xong. Đề xuất ở mục 4, ý 5.
- **Câu hỏi của mạch:** mạch 1, 2, 4, 5, 6 tốt. Mạch 3 vẫn đặt câu hỏi trên một nhánh phụ: phản ví dụ dùng đồ thị khác và $\beta$ khác. Câu hỏi đáng hỏi nhất của mạch 3 lại là kết quả bất ngờ ở `s03-06`: A đứng đầu khi trộn dù không đứng đầu ở chủ đề nào. Hiện kết quả này chỉ là một fragment khẳng định.
- **Ứng dụng (`s01-12`):** nêu một lần cho mỗi bài toán ở mạch 1, đúng yêu cầu. Nhưng cột vai trò chưa nói thuật toán làm gì trong hệ thống:
  - "chính sách liên kết rác" là chính sách, không phải vai trò của một thuật toán;
  - "chọn tài khoản để gợi ý" không cho thấy hai vai trò trung tâm và uy tín.

  Viết lại theo ghi chú §1.1–1.3:
  - Pixie: "đi bộ ngẫu nhiên khởi động lại từ ghim của truy vấn";
  - Google Search: "gắn nhãn `ugc` cho liên kết trên trang tác động được". Câu này nối với vùng giữa của hình ba vùng ở `s01-08` và với dòng "Trang có bình luận … không vào T" ở `s05-06`. Trên mặt trang chỉ ghi "nhãn ugc" bằng chữ thường, không định danh mã;
  - WTF: "vòng tin cậy là trung tâm; tài khoản họ theo dõi là uy tín, được gợi ý".

  Trang đang ở 38/40, nên rút tên hệ thống trong bảng thành "Pixie", "Google", "WTF" và đo lại.

### 3.2 Kiểm trình tự NT-DSFA-14: mọi chỗ lệch

| Mạch | Đúng trình tự | Lệch |
|---|---|---|
| 1 | bài toán → ví dụ (×3) → ứng dụng một bảng | (a) Ứng dụng gom sau cả ba ví dụ (T8, có lý do, đúng yêu cầu "nêu một lần ở mạch 1"); nội dung cột vai trò yếu (3.1). (b) Giới hạn ở `s01-06` chỉ nêu bộ nhớ, bỏ vế "mỗi véc-tơ cần một lần lặp trên cả đồ thị" của ghi chú §1.1, chính là vế thứ hai của thế kẹt ở `s03-01`. |
| 2 (chính) | định nghĩa → tính chất có chứng minh → ý tưởng → mã giả → ▶ → cài đặt → bất biến → hội tụ → chi phí → bài tập | (a) Hình ở ▶ `s02-05` **không hiện dần**: số hiện theo lượt bấm, hình thì không. (b) Ý *kết thúc* (`s02-07`) xét $\Delta=0$, không xét điều kiện dừng thật. (c) Tốt nhất, trung bình không có nhãn; "xấu nhất \| $K$" lẫn giới hạn người dùng đặt với cận lý thuyết. |
| 3 (cải tiến, vòng rút gọn) | ý tưởng → tính chất → mã giả → ▶ → chi phí → bài tập | (a) **Vòng rút gọn dài 8 trang nội dung**; phản ví dụ chiếm hai trang (`s03-03`, `s03-04`). (b) Pha tính trước là vòng không tên (T4). (c) Câu hỏi của mạch nằm trên nhánh phụ. |
| 4 (chính) | tính chất (cụm, khuếch đại, điểm 0) có chứng minh → ý tưởng → mã giả → ▶ → cài đặt → đánh giá → chất lượng đầu ra → bài tập | (a) Trên mặt trang `s04-08` không có nhãn tốt nhất, xấu nhất, trung bình; chỉ mục Chức năng của storyboard nhắc tới. (b) Nhãn cạnh ở ▶ `s04-06` thiếu hệ số $\beta$. |
| 5 (cải tiến) | ý tưởng có hình → định nghĩa → mã giả cùng chi phí → ▶ → đánh giá → giả thiết → bài tập | (a) Mệnh đề 04.21 ở `s05-05` không có chứng minh một dòng, dù chứng minh chỉ là $1-1=0$. (b) ▶ `s05-04` không có hình (chấp nhận được: hình hai trục ở trang kế). |
| 6 (chính) | tính chất → định nghĩa → ý tưởng → mã giả → ▶▶ → cài đặt → bất biến → giới hạn → chi phí, tốc độ → bài tập | (a) **▶ `s06-05` không có hình**, trái yêu cầu "hình hiện dần". (b) Ý *kết thúc* ở `s06-08` là câu "HITS là lặp lũy thừa", không phải kết luận khi dừng. (c) Tốt nhất, xấu nhất chưa có nhãn, dù đã có đủ số. (d) Không có cải tiến (đã ghi rõ: tốc độ hội tụ để ở mục Đọc thêm). |
| 7, 8 | khung NT15, NT-DSFA-10 | `s07-03` trộn đơn vị: tổng $2{,}50\cdot10^{12}$ phép toán ở cột 2 cạnh "$8n+2\ell$ mỗi vòng" ở cột 3. |

---

## 4. Đề xuất (theo mức giúp sinh viên tự kể lại)

**Ưu tiên 1: chỗ "không rút ra được"**

1. **Gộp `s03-03` và `s03-04` thành một trang "Bù nút cụt phải chia đều" (−1 trang).** Nội dung trang mới:
   - *Hình nhỏ:* đồ thị bốn trang bỏ cạnh C → A; C viền nét đứt, nhãn "nút cụt". Hai cụm mũi tên từ C: nét liền tới cả bốn trang, nhãn "chia đều"; nét chấm chỉ về trang của chủ đề, nhãn "theo v".
   - *Bảng:* giữ nguyên bảng đối chứng, ô "?" điền sẵn $\tfrac{18}{47}$ đặt cạnh $\tfrac3{10}$.
   - *Hai dòng chữ:* "Bù theo $v$: điểm của C quay về chủ đề đang tính, nên phần bù đổi theo $v$." và "**Kết luận:** cùng $\beta$, bù nút cụt chia đều."
   - *Ở `s03-02`:* gắn nhãn "$\bar M$ chung" dưới $\beta\bar Mr^*_{v_q}$ trong chuỗi chứng minh. Chữ trong công thức hiển thị không tính vào số đếm.
   - *$\beta=\tfrac12$:* ghi lý do ngắn trên mặt trang, lấy từ ghi chú diễn giả, hoặc để một nhãn "β = ½" trên hình.
2. **Câu hỏi mạch 3 chuyển sang ▶ `s03-06`:** "Trang nào đứng đầu khi trộn? (a) C, đầu $R[1]$; (b) B, D, đầu $R[2]$; (c) A." Hiểu nhầm nhắm tới: trộn thì trang đứng đầu một chủ đề sẽ thắng. Câu này thay fragment khẳng định "A không đứng đầu …", nên số đếm gần như không đổi so với 38/40; đo lại.
3. **`s06-05`: thêm `hinh-5-18-slide.svg` nhỏ có lớp hiện dần,** dùng lại ba lớp của `s01-11` cộng một lớp nhãn "÷2", "÷3" cạnh hàng chuẩn hóa. Để về trần 30 cần bớt khoảng 9 đơn vị:
   - chuyển hàng *đo thay đổi* sang `s06-06`, đặt cạnh $\Delta_1$ thành dòng "$\Delta_0=1$ (E), $\Delta_1=\tfrac{23}{174}$";
   - rút nhãn hàng còn *uy tín*, *chuẩn hóa*, *trung tâm*;
   - đo lại sau khi sửa.
4. **`s02-07` và `s02-08`: nói cận dùng để làm gì.**
   - Ý *kết thúc* ở `s02-07`: "dừng khi $\Delta\le\tau$; theo định lý ở trang sau, sai số $\le4\tau$".
   - Dòng thế số ở `s02-08`: "$\Delta_1=\tfrac4{25}$ (hàng $t=2$ của bảng chạy tay)". Thêm một dòng: "Ví dụ dừng ở $\Delta=\tfrac8{125}$: sai số $\le\tfrac{32}{125}$."

   Cả hai thay đổi đều nằm trong công thức hiển thị hoặc thay câu cũ, không thêm trang.
5. **`s04-10`: thay dòng 2 bằng "Y có $0{,}146$, A có $0{,}145$: ngưỡng nào bắt Y cũng bắt A."** Trục số đã có sẵn, chỉ cần một mũi tên ngắn giữa A và Y, nhãn "sát nhau". Câu này cho mạch 5 lý do mở đầu sắc nét.
6. **`s04-02`: cho thấy hệ số khuếch đại.**
   - Viết số hạng (1) là $\tfrac{38}{1015}\cdot\tfrac{25}9=\tfrac{190}{1827}$.
   - Sửa nhãn vòng trên hình `s04-01` thành "giữ β² = 0,64".
   - Thêm cạnh thanh phân rã một dải ba cột giảm dần $x$, $0{,}64x$, $0{,}41x$, nhãn "tổng ≈ 2,8x". Chữ hiện ở 28/30, nên nhãn hình phải ≤ 5 âm tiết.
7. **`s04-06`:** sửa nhãn cạnh thành "⅘·½·⅕" và "⅘·½·2/25" để khớp bảng.
8. **`s02-01`:** chuyển dòng thế số hàng B sang `s02-03`, ngay dưới hình H1 có trọng số $\tfrac13$, $\tfrac12$ trên cạnh. `s02-01` giữ định nghĩa và dòng Trực quan. Như vậy `s02-01` còn khoảng 30 đơn vị, `s02-03` không tăng số đếm (công thức hiển thị).

**Ưu tiên 2: trực quan và trình tự**

9. **▶ `s02-05`: cho hình hiện dần** như `s04-06`. Mỗi lớp ghi $r^t$ cạnh bốn đỉnh và hiện cùng hàng bảng; lớp vòng 1 tô hai mũi tên "1/10" vào B, D. Nhãn số không tính vào số đếm.
10. **`s05-01`:** thêm nhãn "TrustRank dưới PageRank: s > 0" trên nhóm Y và P, và nhãn "TrustRank trên PageRank: s < 0" trên A, C. Hai nhãn này nối hình với định nghĩa ở `s05-02`. Nhãn (1) ở `s05-02` đổi thành "PageRank vượt TrustRank".
11. **`s05-05`:** thêm công thức hiển thị $\sum_ir^*_is_i=\sum_i(r^*_i-\rho_i)=1-1=0$.
12. **Tốt nhất, xấu nhất, trung bình** (mỗi trang một dòng, thay hàng cũ):
    - `s02-09`: "mỗi vòng như nhau; xấu nhất 86 vòng (mọi $v$); ví dụ 21; tốt nhất 1 vòng khi $r^0=r^*_v$";
    - `s04-08`: như `s02-09`, ví dụ 74;
    - `s06-10`: "nhanh khi $\lambda_2\ll\lambda_1$; không về một giới hạn khi $\lambda_1=\lambda_2$".
13. **`s06-08`:** sửa ý *kết thúc* thành "khi dừng, $h=N((LL^{\mathsf T})^t\mathbf 1)$: phép lặp lũy thừa trên $LL^{\mathsf T}$; giới hạn ở trang sau".
14. **`s01-05`:** dưới hộp câu hỏi, thêm ba dòng ngắn: "theo sở thích người dùng?", "cụm thao túng không nâng được?", "hai điểm: danh mục và nội dung?". Trang lên khoảng 35/40 và khớp ba cột của `s07-03`.
15. **`s01-12`:** viết lại cột vai trò như ở 3.1.
16. **`s07-03`:** cột 2 và cột 3 dùng cùng đơn vị "mỗi vòng": "$9n+2\ell$ mỗi vòng" và "$8n+2\ell$ mỗi vòng". Không ghi hai tổng, để câu tự kiểm tra 3 ở `s07-05` còn phải tính.

**Ngân sách trang**

| Thay đổi | Trang |
|---|---|
| Gộp `s03-03` và `s03-04` (đề xuất 1) | −1 |
| Mọi đề xuất khác: sửa trên trang sẵn có | 0 |
| **Tổng** | **71 → 70** (trần 72) |

---

## 5. Chấm điểm

Mục Kể lại còn sáu chỗ "không rút ra được": `s02-01`, `s02-07`/`s02-08`, `s03-03`/`s03-04`, `s04-02`, `s05-05`, `s06-05`. Ý đồ của mạch 3 (vì sao có phản ví dụ) là một trong số đó, nên "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9. Ý 3 còn thiếu ở cận sai số, hệ số khuếch đại và $\sum r^*s=0$, nên "Liên kết ví dụ–toán" cũng dưới 9. So với vòng trước, mọi tiêu chí đều tăng, rõ nhất ở trực quan hóa và mạch dẫn dắt.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9,0 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard Mạch 1 "Mở đầu", Bài 03 (bản sau chỉnh sửa lần hai)

Phạm vi: các trang `lec03-s01-01` … `lec03-s01-12` trong `storyboard-mach.md`, đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md` §1–§1.2. Dưới đây viết tắt mã trang thành `s01-kk`.

---

## Kể lại như sinh viên

*Chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s01-01` … `s01-12`.*

### 1. Ý đồ của phần này

Web có khoảng một tỷ trang và mười tỷ liên kết. Mạch này đặt hai câu hỏi (`s01-05`). Thứ nhất, chấm điểm mỗi trang chỉ từ các liên kết thế nào. Lý do chọn liên kết nằm ở hai thẻ của `s01-06`: chữ trong trang do chủ trang tự viết, còn liên kết vào do trang khác đặt. Thứ hai, tính các điểm đó thế nào khi một máy không giữ nổi đồ thị và các véc-tơ điểm.

Mạch đi theo thứ tự sau:
- Phát biểu bài toán (`s01-06`).
- Thử cách đếm liên kết vào và thấy nó hỏng (`s01-07`).
- Đặt quy tắc chia điểm, chạy một vòng (`s01-08`, `s01-09`).
- Ứng dụng trong máy tìm kiếm. Vòng hai cho thấy điểm còn đổi, nên cần tìm điểm mà một vòng giữ nguyên (`s01-10`).
- Bài toán thứ hai: tính một vòng trên cụm máy, mỗi tác vụ có bộ nhớ giới hạn. Số liệu cho thấy ma trận đặc không lưu nổi, còn hai véc-tơ điểm vẫn vượt bộ nhớ một tác vụ (`s01-11`, `s01-12`).

Kể được gần đủ. Còn một chỗ hụt:
- Hai thẻ ở `s01-06` không ghi bên nào bị loại, bên nào được chọn. Sinh viên phải tự suy ra "chủ trang tự chép" nghĩa là dễ gian lận.

### 2. Các phương pháp xuất hiện

**(a) Đếm liên kết vào** (`s01-07`)
- *Ý tưởng:* trang nhận nhiều liên kết thì quan trọng.
- *Từng bước:* đếm số mũi tên vào mỗi trang, rồi xếp theo số đó.
- *Vì sao hỏng:* trên hình, bốn trang đều "vào: 2", nên đồng hạng. Một cụm một triệu trang giả cùng trỏ tới X thì đẩy X lên đầu.
- *Bỏ qua điều gì:* kể được. Liên kết B → A "chia đôi", còn C → A "dồn hết". Dòng kết luận nêu luôn quy tắc: liên kết mang điểm nguồn chia cho bậc ra nguồn.

**(b) Quy tắc chia điểm, một vòng** (`s01-08`, `s01-09`)
- *Ý tưởng:* mỗi trang chia đều điểm của mình cho các trang nó trỏ tới. Điểm mới của một trang là tổng các phần nó nhận.
- *Từng bước:*
  - Mỗi trang có 1/4 (lớp 0).
  - Mọi trang chia điểm tại nguồn (lớp 1): A trỏ ba trang nên gửi 1/12 qua mỗi mũi tên. B và D gửi 1/8. C gửi cả 1/4 cho A, gấp đôi phần B gửi cho A.
  - Mọi trang cộng phần nhận tại đích (lớp 2, lớp 3): A được 3/8, còn B, C, D mỗi trang 5/24.
  - Mọi trang chia cùng lúc và chia hết điểm cũ, nên tổng vẫn bằng 1.
- *Vì sao giải được vấn đề:*
  - Hết đồng hạng: kể được. Hình ghi A "hạng 1", còn B, C, D "đồng hạng".
  - Cụm thao túng: chỉ kể được ở mức trực giác. Trang giả "không ai trỏ". Theo luận điểm ở bìa, trang không được ai trỏ tới thì không quan trọng, nên liên kết của nó mang ít điểm. Không trang nào cho thấy điều này bằng số.
- *Khác (a) ở đâu:* kể được. Các liên kết không còn ngang giá nhau.
- *Vì sao phải "cùng lúc":* trang nói là cùng lúc, nhưng không nói vì sao điều đó quan trọng. Ở mạch mở đầu, chỗ này chấp nhận được.

**(c) Vòng hai** (`s01-10`)
- Kể được: điểm của A đi 1/4 → 3/8 → 5/16, vẫn còn đổi.
- Kết luận nối với luận điểm ở bìa: điểm "quan trọng khi được trang quan trọng trỏ tới" phải là điểm mà một vòng giữ nguyên.
- Chỗ hụt: sinh viên đang xem đường ống của máy tìm kiếm thì chuyển ngay sang "A qua hai vòng". Trang không nói máy tìm kiếm cần gì ở điểm này để nối hai ý.

**(d) Tính một vòng trên cụm máy** (`s01-11`, `s01-12`)
- *Mô hình:* nhiều tác vụ, mỗi tác vụ giữ không quá $B_{\max}$ byte, ít hơn hai véc-tơ điểm. Chi phí đo bằng $I$ và $H$. Kể được.
- *Bằng số:* lưu cả bảng $n\times n$ cần $8\cdot10^{18}$ byte, trong khi chỉ $10^{-8}$ số ô khác 0. Vì vậy chỉ lưu cạnh. Kể được.
- Còn ba chỗ hụt:
  - **"cỡ 50 vòng" là vòng của cái gì, ai cần ngần ấy vòng:** không rút ra được từ trang chiếu (`s01-12`). Nhãn này gắn trên thanh "hai véc-tơ", tức thanh đo byte. Đọc cùng dòng "Spark GraphX lặp PageRank trên cụm", sinh viên sẽ hiểu là GraphX chạy 50 vòng. Đó lại đúng là lỗi gán nguồn mà lần trước đã sửa ở phần chữ.
  - **Mỗi ô 8 byte để ghi gì:** chỉ kể được một phần (`s01-12`). Lưới ghi "ô tô: có cạnh", tức mỗi ô chỉ là có hoặc không. Trục lại ghi "8 byte mỗi số". Sinh viên không thấy vì sao mỗi ô có/không cần tới 8 byte.
  - **"Chỉ lưu cạnh" thì đồ thị có vừa bộ nhớ không:** chỉ kể được một phần (`s01-12`). Chữ "vẫn" trong "hai véc-tơ vẫn vượt" ngầm nói phần cạnh đã ổn. Nhưng `s01-05` vừa nói một máy không giữ nổi đồ thị. Thanh "các cạnh" đã bỏ, nên không còn gì giải thích vì sao phần cạnh không gây vấn đề: nó được đọc dần.

### 3. Các công thức chính

- **$z_i=\sum_{j\to i}r_j/d_j$** (`s01-09`):
  - (1) là điểm nguồn, (2) là bậc ra nguồn. Thương của chúng là phần đi qua một mũi tên, và lớp "chia tại nguồn" cho thấy đúng phần này.
  - Dấu tổng ứng với lớp "cộng tại đích".
  - $z$ là "điểm mới" theo nhãn ở lớp 3.
  - Dòng thay số $z_{\mathrm A}$ có nhãn B, C dưới từng số hạng.
  - Kể được đủ. Điểm yếu nhỏ: nhãn "điểm mới" chỉ hiện ở fragment 3, nên ở fragment 1–2 chữ $z$ chưa có tên.
- **$8n^2$** (`s01-12`): "8/16" trên lưới bốn trang cho thấy có $n^2$ ô. Cùng với "8 byte mỗi số" và con số $8\cdot10^{18}$, kể được.
- **$16n$** (`s01-11`, `s01-12`): $16n$ là hai véc-tơ điểm, đọc được ở `s01-11`. Còn 16 = 2 × 8 byte thì phải sang `s01-12` mới thấy. Kể được, nhưng phải xem qua hai trang.
- **$m/n^2$** (`s01-12`): kể được.
- **$I$, $H$** (`s01-02`, `s01-11`): kể được.

**Tổng hợp:** còn một chỗ "không rút ra được" (`s01-12`, "cỡ 50 vòng") và ba chỗ chỉ kể được một phần (`s01-06` hai thẻ, `s01-12` ô 8 byte, `s01-12` "chỉ lưu cạnh"). Riêng ý 3 thì kể được đủ.

---

## Đề xuất của lần trước đã thực hiện thế nào

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Tách $z_{\mathrm B}$ ra lớp 3 và fragment riêng | `s01-09` | Đã làm | Tốt. Việc "tính $z_{\mathrm B}$" của sinh viên nay có chỗ dừng |
| Nhãn "gấp đôi" trên C → A | `s01-09` | Đã làm | Tốt |
| Nhãn "hạng 1", "đồng hạng"; bỏ "dòng thứ tự" | `s01-09` | Đã làm, **có lỗi mới** | "hạng 1" đặt ở lớp 2, khi B, C, D chưa có điểm. Ở bước đó chưa thể biết A đứng đầu (xem góp ý) |
| Trực quan có "cùng lúc" | `s01-09` | Đã làm | Tốt |
| Nhãn "điểm mới" | `s01-09` | Đã làm, khác chỗ đề xuất | Nằm ở lớp 3 thay vì lớp 2, nên ở fragment 1–2 $z$ chưa có tên |
| Cụm cột trước/sau "tổng 1" (tùy chọn) | `s01-09` | Không làm | Chấp nhận. Có thể thay bằng một nhãn "tổng: 1" |
| Thẻ "chữ trong trang / liên kết vào" | `s01-06` | Đã làm | Chưa đủ. Thiếu dấu ✗/✓; "tự chép" hiểu được theo hai cách |
| Kết luận "liên kết mang điểm nguồn chia cho bậc ra nguồn" | `s01-07` | Đã làm | Tốt |
| Nhãn "giả: không ai trỏ" | `s01-07` | Đã làm | Tốt ở mức trực giác |
| Giữ nhãn "ra: 3", "ra: 2" | `s01-08` | Đã làm | Tốt |
| Bỏ dòng lặp đường ống | `s01-10` | Đã làm | Tốt |
| Kết luận nối luận điểm ở bìa | `s01-10` | Đã làm | Tốt |
| $\tfrac5{16}$ hiện bằng fragment | `s01-10` | Đã làm | Tốt |
| Hai mũi tên vào ô xếp hạng; vai trò của hai hộp hệ thống | `s01-10` | Đã làm | Tốt ("độ khớp từ" thay "vị trí từ", vẫn đúng ý) |
| $16n$ là hai véc-tơ điểm | `s01-11` | Đã làm | Tốt. Sửa được T5 |
| Sửa câu "GraphX … 50" | `s01-12` | Phần chữ: đã làm. **Phần hình: lỗi quay lại** | Nhãn "cỡ 50 vòng" trên thanh véc-tơ đặt cạnh dòng GraphX. Mục 0, điểm 8 của `storyboard-chung.md` vẫn ghi "Spark GraphX, cỡ 50 phép nhân" |
| Nhãn trục lưới | `s01-12` | Đã làm | Tốt. Nhưng "có cạnh" mâu thuẫn với "8 byte mỗi số" |
| Mũi tên "n × n ô" từ lưới sang thanh | `s01-12` | Không làm | Dòng "bốn trang 8/16" bù được phần lớn |
| Bỏ thanh "các cạnh" | `s01-12` | Đã làm | Sửa được T4. Đổi lại, "chỉ lưu cạnh" mất chỗ dựa (cần thêm "đọc dần") |
| "kiểm lại" thay "tính" | `s01-12` | Đã làm | Tốt |
| Thêm `s01-10` vào danh sách fragment ngoài trang ▶ | chung §2 | Đã làm ở §2 | Mục 0, điểm 5 chưa cập nhật (xem dưới) |
| Hiểu nhầm của phương án (B) ở ghi chú diễn giả | `s01-08` | **Không kiểm được** | Storyboard mạch 1 không có trường "Ghi chú diễn giả" (xem dưới) |

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ đi ba bước đầu cho hai bài toán, và khung lớn đã đúng:
- Bài toán 1: `s01-06` (bài toán) → `s01-07` … `s01-09` (ví dụ) → `s01-10` (ứng dụng).
- Bài toán 2: `s01-11` (bài toán) → `s01-12` (ví dụ và ứng dụng gộp một trang).

Mỗi bài toán có đúng một lần ứng dụng. Mạch không có mã, không có phần đánh giá hay cải tiến đặt sai chỗ.

| # | Trang | Chỗ lệch | Mức |
|---|---|---|---|
| T1 | `s01-08`, `s01-09` | Ý tưởng của thuật toán chính (quy tắc chia điểm, Đ 03.2) đặt ở bước ví dụ. Đây là quyết định đã ghi (#22). Mạch 2 phải mở bằng tính chất (ma trận liên kết) và không trình bày lại quy tắc như một ý tưởng mới. | ghi nhận |
| T2 | `s01-10` | Trang ứng dụng còn mang phần nối dài của ví dụ (vòng hai) và tiêu chí của đầu ra ("điểm mà một vòng giữ nguyên"), vốn gần với bước 4 (tính chất). Fragment đã tách rõ, nhưng chưa có câu nối từ hệ thống thật sang vòng hai. | phụ |
| T3 | `s01-06` | Đầu ra "véc-tơ điểm $r$, một phân phối" chưa nói *phân phối nào*. Tiêu chí chỉ có ở `s01-10`, nên bài toán 1 được phát biểu trọn sau bước ứng dụng. Ghi chú cũng làm vậy. Chấp nhận, vì mạch 1 cố ý dựng tiêu chí dần. | ghi nhận |
| T4 | `s01-12` | "Chỉ lưu cạnh" chạm vào tính chất của bài toán 2 (bước 4, `s04-01`, `s04-02`). Chạm như vậy là cần để kết luận "hai véc-tơ vẫn vượt" có nghĩa, nhưng nên nói gọn "đọc dần" chứ không đưa số. | phụ |
| T5 | `s01-12` | "Cỡ 50 vòng" là số liệu thực tế của phép lặp (bài toán 1) mà gắn vào thanh dung lượng của bài toán 2, không nói vai trò. Bước 3 đòi nêu *vai trò của thuật toán trong hệ thống thật*: ở đây là mỗi vòng chạy một lượt trên cụm, cỡ 50 lượt. Vai trò này chưa hiện ra. | phụ |
| T6 | cả mạch | Không có bài tập cuối mạch. Hợp lệ, vì mạch 1 không có vòng thuật toán. Câu hỏi NT33 (`s01-08`) đã có. Không đề xuất thêm trang, vì phần giảng đã ở 71/72. | ghi nhận |

---

## Góp ý theo trang, từ góc nhìn sinh viên

Mọi đề xuất dưới đây giữ nguyên 12 trang (phần giảng 71/72), không thêm hay bỏ trang nào. Số đếm là ước lượng theo cách đếm ở mục 2 của `storyboard-chung.md`; nhãn hình ≤ 5 âm tiết không tính.

### `lec03-s01-06`: cho hai thẻ một phán quyết
- **Vấn đề:** hai thẻ đặt cạnh nhau, nhưng không ghi bên nào bị loại. Chữ "tự chép" có thể hiểu là "tự sao chép trang".
- **Đề xuất cho hình `bon-trang-slide.svg`:**
  - Thẻ trái: nền xám, gạch chéo, dấu ✗, dòng trên "chữ trong trang", dòng dưới "chủ trang tự viết".
  - Thẻ phải: viền đậm, dấu ✓, dòng trên "liên kết vào", dòng dưới "trang khác đặt".
  - Đặt hai thẻ trong một dải phía trên đồ thị, mũi tên từ thẻ ✓ chỉ xuống đồ thị.
- Số đếm không đổi (28/30).

### `lec03-s01-07`: để việc "đếm bậc vào" còn là việc của sinh viên
- **Vấn đề:** ở fragment 0, nửa trái đã hiện sẵn "vào: 2" trên mỗi nút. Sinh viên không còn gì để đếm.
- **Đề xuất fragment:**
  - Mặt trang ban đầu: đồ thị bốn trang không nhãn, để sinh viên đếm.
  - Fragment 0: nhãn "vào: 2", "chia đôi", "dồn hết" cùng dòng 1.
  - Fragment 1: nửa phải cùng dòng 2.
  - Fragment 2: dòng Kết luận.
- Như vậy sinh viên thấy cả hai thất bại trước khi gặp quy tắc. Đây vẫn là fragment ở mạch mở đầu, hợp NT-DSFA-16 c.
- **Ghi chú diễn giả:** giữ lưu ý trung thực rằng sau khi thêm bước dịch chuyển (mạch 3), mỗi trang giả có ít nhất $(1-\beta)/n$, nên cụm thao túng vẫn nâng được X (MMDS §5.4). Nếu không, sinh viên sẽ tin rằng quy tắc chia điểm "chống được" cụm thao túng.

### `lec03-s01-09`: sửa nhãn đặt sai bước
- **"hạng 1" đặt quá sớm.** Ở lớp 2, B, C, D chưa có điểm, nên chưa thể biết A đứng đầu. Chuyển "hạng 1" sang lớp 3, cùng lúc với "đồng hạng".
- **Gắn tên cho $z$ từ lúc công thức hiện.** Đưa "điểm mới" lên lớp 2, cạnh A "3/8". Lớp 3 dùng lại nhãn đó cho B, C, D.
- **Nối công thức với tên lớp.** Đề mục của lớp 1 ghi "chia tại nguồn: $r_j/d_j$". Đề mục của lớp 2 ghi "cộng tại đích: $\Sigma$". Sinh viên sẽ thấy hai phần của công thức là hai thao tác trên hình. Đây là nhãn hình, không tốn chữ.
- **Tùy chọn:** ở lớp 3, thêm một nhãn nhỏ góc dưới "tổng: 1", cho dòng Trực quan một chỗ tựa trên hình.

### `lec03-s01-10`: thêm câu nối từ hệ thống sang vòng hai
- **Vấn đề:** sinh viên đang xem đường ống truy vấn thì gặp ngay "A qua hai vòng", không rõ hai ý liên quan gì.
- **Đề xuất hình:** trên mũi tên "PageRank" vào ô xếp hạng, thêm nhãn "không theo truy vấn". Nhãn này nói vai trò: điểm chỉ lấy từ liên kết, nên tính trước cho mọi trang. Nó cũng mở đường sang `s01-11`: phải tính cho cả một tỷ trang.
- **Đề xuất chữ:** sửa dòng 1 thành "A qua hai vòng: $\tfrac14\to\tfrac38\to\tfrac5{16}$, còn đổi." Thêm hai từ, ước 26/30. Hai chữ "còn đổi" làm câu kết luận đứng sau trở nên tất yếu.

### `lec03-s01-12`: sửa hình, không thêm trang
- **Bỏ nhãn "cỡ 50 vòng" khỏi thanh "hai véc-tơ"**, đưa vào dòng ứng dụng với đúng nguồn: "**Ứng dụng:** Spark GraphX lặp PageRank trên cụm; web cần cỡ 50 vòng." Dòng này nêu đúng vai trò: một vòng là một lượt chạy trên cụm, và phải chạy cỡ 50 lượt.
- **Giữ trần 30:** rút dòng 1 thành "Ô khác 0: tỷ trang $10^{-8}$." và đưa "8/16" thành chú thích dưới lưới ("8/16 ô").
- **Sửa mâu thuẫn ô và byte:** đổi chú thích lưới thành "ô tô: số khác 0", và nhãn trục thành "8 byte mỗi ô". Khi đó dòng chữ "Ô khác 0", lưới và thanh $8\cdot10^{18}$ dùng cùng một đơn vị.
- **Cho "chỉ lưu cạnh" một lý do:** viết "Chỉ lưu cạnh, đọc dần; hai véc-tơ vẫn vượt $B_{\max}$." Chỉ thêm hai từ, không đưa lại thanh "các cạnh", không lấn sang `s04-02`.
- **Nối về `s01-11`:** thanh "hai véc-tơ" ghi "$16n$" cạnh $1{,}6\cdot10^{10}$.
- **Số đếm sau sửa:** khoảng 6 + 13 + 10 = 29/30.

### Đồng bộ với `storyboard-chung.md` và trường còn thiếu
- **Mục 0, điểm 5:** vẫn ghi fragment ngoài trang ▶ ở mạch 1 chỉ có `s01-07`, `s01-09`. Cần thêm `s01-10` cho khớp mục 2.
- **Mục 0, điểm 8:** câu "Spark GraphX, cỡ 50 phép nhân" gộp hai nguồn khác nhau. Người dựng deck có thể dựng lại lỗi gán nguồn từ câu này. Nên viết "Spark GraphX; web cần cỡ 50 vòng (MMDS)".
- **Mục 4, bảng công thức trung tâm:** ô Trực quan của `s01-09` vẫn là bản cũ ("Mỗi trang chia hết điểm cũ của nó"). Mặt trang nay là "Mọi trang cùng lúc chia hết điểm cũ: tổng vẫn 1."
- **Mục 5, dòng `chia-diem-ket-qua-run-0..3.svg`:** cập nhật theo việc chuyển "hạng 1" và "điểm mới".
- **Trường "Ghi chú diễn giả":** mục 6 đòi mỗi trang có tóm tắt ghi chú diễn giả kèm nguồn, nhưng 12 trang mạch 1 không có trường này. Ba ý đã chuyển xuống ghi chú diễn giả theo các vòng trước nên không kiểm được:
  - ví dụ "movie" của thư rác theo từ;
  - lưu ý về cụm thao túng sau khi có bước dịch chuyển;
  - hiểu nhầm của phương án (B), tức chia theo bậc vào.
  Nên thêm trường này, ít nhất cho `s01-06`, `s01-07`, `s01-08`.
- **Ánh xạ mục tiêu (`s01-06`):** trang này ghi Mục tiêu 1 ("Lập ma trận liên kết"), nhưng không có ma trận nào. Nên ghi "—" hay Mục tiêu 2.
- **Ngoài phạm vi, chỉ ghi để mạch sau xử lý:** "cỡ 50 vòng" ở mạch 1 sẽ đứng cạnh "86 vòng", "118 vòng" ở `s03-10`. Ghi chú diễn giả của `s03-10` nên nói rằng 86 và 118 là cận cho trường hợp xấu nhất, còn 50 là số vòng thường gặp trên web.

---

## Thứ tự ưu tiên sửa

1. **`s01-12`:** chuyển "cỡ 50 vòng" vào dòng ứng dụng, ghi rõ là số của web. Sửa "ô tô: số khác 0" và "8 byte mỗi ô". Thêm "đọc dần" và "$16n$". Đây là chỗ "không rút ra được" duy nhất còn lại, và có rủi ro sai nguồn.
2. **`s01-09`:** chuyển "hạng 1" sang lớp 3, "điểm mới" sang lớp 2. Thêm đề mục lớp "chia tại nguồn: $r_j/d_j$" và "cộng tại đích: $\Sigma$".
3. **`s01-06`:** thêm dấu ✗/✓ cho hai thẻ, đổi "tự chép" thành "tự viết".
4. **`s01-10`:** thêm nhãn "không theo truy vấn" trên mũi tên PageRank và hai chữ "còn đổi" ở dòng 1.
5. **`s01-07`:** đồ thị trơn lúc đầu, kết luận ở fragment riêng.
6. **`storyboard-chung.md`:** sửa mục 0 (điểm 5, điểm 8), mục 4 và mục 5. Thêm trường "Ghi chú diễn giả" cho các trang mạch 1.

---

## Chấm điểm

So với vòng trước, bản này tiến bộ rõ. Hầu hết đề xuất đã được làm đúng ý:
- `s01-09` nay là một lần chạy tay hiện dần đầy đủ.
- `s01-10` nối được luận điểm ở bìa với tiêu chí "giữ nguyên".
- `s01-11` giải nghĩa được $16n$.

Ý 3 của mục Kể lại làm được đủ, nên "Liên kết ví dụ–toán" đạt 9. Mục Kể lại vẫn còn một chỗ "không rút ra được" (`s01-12`, "cỡ 50 vòng") và ba chỗ chỉ kể được một phần (`s01-06`, `s01-12` ô 8 byte, `s01-12` "chỉ lưu cạnh"). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |

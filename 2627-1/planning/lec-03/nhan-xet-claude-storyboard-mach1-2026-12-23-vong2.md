# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard Mạch 1 "Mở đầu", Bài 03 (bản sau chỉnh sửa)

## Kể lại như sinh viên

*Chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s01-01` … `s01-12`.*

### 1. Ý đồ của phần này

Web có khoảng một tỷ trang và mười tỷ liên kết. Mạch này hỏi hai câu (`s01-05`). Thứ nhất, chấm điểm mỗi trang chỉ dựa vào liên kết thế nào. Thứ hai, tính các điểm đó thế nào khi một máy không giữ nổi đồ thị và các véc-tơ điểm.

Mạch đi theo trình tự sau:
- Phát biểu bài toán xếp hạng trên đồ thị bốn trang (`s01-06`).
- Đếm liên kết vào: cách này hỏng (`s01-07`).
- Quy tắc "chia điểm", chạy một vòng (`s01-08`, `s01-09`).
- Ứng dụng trong máy tìm kiếm. Tới đây sinh viên thấy một vòng chưa đủ, vì điểm còn đổi, và cần tìm điểm mà một vòng giữ nguyên (`s01-10`).
- Bài toán thứ hai: tính một vòng trên cụm máy, mỗi tác vụ có bộ nhớ giới hạn (`s01-11`).
- Số liệu: ma trận đặc lớn tới mức không lưu nổi, nên chỉ lưu cạnh. Dù vậy hai véc-tơ điểm vẫn vượt bộ nhớ một tác vụ (`s01-12`).

Có hai chỗ sinh viên không kể được:
- **Vì sao chỉ dùng liên kết mà không dùng chữ trong trang:** không rút ra được từ trang chiếu (`s01-05`, `s01-06`). Ý thư rác theo từ đã chuyển hẳn xuống ghi chú diễn giả. Câu luận điểm ở bìa nói *cái gì* quan trọng, nhưng không nói vì sao không dùng nội dung trang.
- **Vì sao điểm cần tìm phải là điểm mà một vòng giữ nguyên:** sinh viên chỉ đoán được (`s01-10`). Trang không nối kết luận này với luận điểm ở `s01-01`, vốn là một định nghĩa vòng tròn ("quan trọng khi được trang quan trọng trỏ tới"). Sinh viên dễ hỏi: "sao không dừng sau một vòng, hay sau mười vòng?"

### 2. Các phương pháp xuất hiện

**(a) Đếm liên kết vào** (`s01-07`)
- *Ý tưởng:* trang có nhiều liên kết vào thì quan trọng.
- *Từng bước:* đếm mũi tên vào mỗi trang, rồi xếp theo số đó.
- *Vì sao hỏng:* trên hình, mỗi trang có "vào: 2", nên bốn trang đồng hạng. Một cụm $10^6$ trang giả trỏ tới X thì đẩy X lên đầu.
- *Bỏ qua điều gì:* kể được. Hình ghi B → A "chia đôi" và C → A "dồn hết", còn dòng kết luận nêu đủ hai yếu tố: điểm nguồn và bậc ra nguồn. Đây là chỗ đã cải thiện rõ so với bản trước.

**(b) Quy tắc chia điểm, một vòng** (`s01-08`, `s01-09`)
- *Ý tưởng:* mỗi trang chia đều điểm của mình cho các trang nó trỏ tới. Điểm mới của một trang là tổng các phần nó nhận.
- *Từng bước:*
  - Mọi trang có $\tfrac14$ (lớp 0).
  - Mỗi trang chia điểm tại nguồn (lớp 1): A gửi $\tfrac1{12}$ qua mỗi mũi tên vì A trỏ 3 trang; B và D gửi $\tfrac18$; C gửi cả $\tfrac14$ cho A.
  - Mỗi trang cộng các phần nhận tại đích (lớp 2): A được $\tfrac38$, ba trang còn lại mỗi trang $\tfrac5{24}$.
  - Mỗi trang chia hết điểm cũ của mình, nên tổng vẫn bằng 1.
- *Vì sao giải được vấn đề:*
  - Hết đồng hạng: kể được từ các con số. Nhưng mặt trang không có dòng nói "A đứng đầu; B, C, D đồng hạng". Danh sách fragment nhắc tới "dòng thứ tự", còn mục Mặt trang lại không có dòng này. Phần xếp hạng không rút ra được từ trang chiếu (`s01-09`); sinh viên phải tự so các phân số.
  - Chống cụm thao túng: không rút ra được từ trang chiếu (`s01-07`, `s01-09`). `s01-07` nêu cụm thao túng như một lỗi, nhưng không trang nào cho thấy quy tắc mới làm gì với các trang giả (chúng không được ai trỏ tới, nên không có điểm để chia).
- *Tính đồng bộ (mọi trang dùng điểm cũ cùng lúc):* chỉ suy được một phần, từ hai chữ "điểm cũ" trong dòng Trực quan.
- *Khác (a) ở đâu:* kể được. Một liên kết không còn ngang giá; nó mang điểm của nguồn chia cho bậc ra của nguồn (`s01-07` kết luận, `s01-09` chú giải).

**(c) Lặp thêm một vòng** (`s01-10`)
- Kể được: A đi từ $\tfrac14$ lên $\tfrac38$ rồi $\tfrac5{16}$, nên điểm còn đổi.
- Cách tìm điểm không đổi để sang mạch 2. Như vậy là đúng.

**(d) Tính một vòng trên cụm máy, chỉ lưu cạnh** (`s01-11`, `s01-12`)
- *Mô hình:* nhiều tác vụ, mỗi tác vụ giữ tối đa $B_{\max}$ byte; chi phí đo bằng $I$, $H$. Kể được.
- *Bằng số:* ma trận đặc $8\cdot10^{18}$ byte, trong khi chỉ $10^{-8}$ số ô khác 0, nên chỉ lưu cạnh. Kể được.
- Hai chỗ không kể được:
  - **Lưới $4\times4$ là gì:** hàng và cột là gì, ô tô nghĩa là gì, đều không rút ra được từ trang chiếu (`s01-12`). Mạch 1 chưa định nghĩa ma trận nào, mà lưới lại không có nhãn trục.
  - **Thanh "các cạnh" lớn bao nhiêu, và vì sao nó nằm trên vạch $B_{\max}$ mà không ai lo:** không rút ra được từ trang chiếu (`s01-12`). Thanh không ghi số và không có nhãn "đọc dần". Dòng chữ lại chỉ nói "hai véc-tơ vẫn vượt $B_{\max}$".

### 3. Các công thức chính

- **$z_i=\sum_{j\to i}r_j/d_j$** (`s01-09`):
  - (1) $r_j$ là điểm của nguồn; (2) $d_j$ là bậc ra của nguồn. Thương của chúng là phần đi qua một mũi tên.
  - Dấu tổng không có nhãn, nhưng lớp hình "cộng tại đích" gánh được ý này.
  - Dòng thay số có nhãn B và C dưới từng số hạng, nên sinh viên dò lại được trên hình.
  - $z$ là "điểm mới" thì chỉ suy ra được, trên trang không có nhãn nào nói vậy.
  - Kể lại được gần đủ.
- **$8n^2$** (`s01-12`):
  - "8 byte mỗi số" ở trục và $8\cdot10^{18}$ trên thanh: kể được.
  - "$n^2$ ô" thì sinh viên phải tự suy từ lưới $4\times4$, mà lưới không có nhãn và không có mũi tên nối sang thanh "ma trận đặc". Kể được một phần.
- **$16n$** (`s01-11`, `s01-12`):
  - Ở `s01-11`, "$B_{\max}<16n$" đứng một mình. $16n$ ở đây là gì: không rút ra được từ trang chiếu (`s01-11`).
  - Sang `s01-12`, sinh viên mới ghép được: thanh "hai véc-tơ" $1{,}6\cdot10^{10}$ cộng "8 byte mỗi số". Kể được, nhưng phải nhìn qua hai trang.
- **$m/n^2$** (`s01-12`): "bốn trang 8/16, tỷ trang $10^{-8}$". Kể được.
- **$I$, $H$** (`s01-02`, `s01-11`): kể được.

---

## Đề xuất của lần trước đã thực hiện thế nào

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Bỏ "ma trận $n\times n$" ở câu hỏi trung tâm | `s01-05` | Đã làm | Tốt |
| Bỏ dòng liệt kê cạnh | `s01-06` | Đã làm | Tốt |
| Động cơ "thư rác theo từ" lên mặt trang | `s01-06` | **Không làm**, chuyển xuống ghi chú diễn giả | Ý 1 vẫn hụt |
| Kết luận nêu cả hai yếu tố | `s01-07` | Đã làm | Lời còn nén ("mang phần tùy điểm…") |
| Hình "chia đôi"/"dồn hết", hai fragment | `s01-07` | Đã làm | Tốt |
| Mọi cạnh mang "?", A → B viền đậm | `s01-08` | Đã làm | Tốt |
| Nhãn B, C dưới số hạng thay số | `s01-09` | Đã làm | Tốt |
| C → A nặng gấp đôi B → A | `s01-09` | **Một phần** | Hình ghi "'× 2' trên C → A không có". Câu này hiểu được theo hai cách; nếu nhãn bị bỏ thì phải ghi lý do |
| Tính đồng bộ | `s01-09` | **Một phần** | Chỉ có hai chữ "điểm cũ" |
| Dòng thứ tự "A đứng đầu, B, C, D đồng hạng" | `s01-09` | **Chưa**. Danh sách fragment có nhắc dòng này nhưng mục Mặt trang không có | Mâu thuẫn trong storyboard |
| Tách $z_{\mathrm B}$ ra fragment riêng | `s01-09` | **Chưa** | Lời giải $z_{\mathrm B}$ hiện cùng lúc với $z_{\mathrm A}$, nên việc "tính $z_{\mathrm B}$" của sinh viên mất tác dụng |
| Hình ba lớp chia/cộng | `s01-09` | Đã làm | Tốt. Cụm cột "trước/sau, tổng 1" chưa làm |
| Tách ứng dụng của bài toán 1 (L1) | `s01-10` | Đã làm | Tốt; trình tự bài toán → ví dụ → ứng dụng nay đúng |
| Bỏ "một vòng là phép nhân ma trận–véc-tơ" (L2) | `s01-12` | Đã làm | Tốt |
| Bỏ tham số `alpha`, `dampingFactor`, `resetProb` (L3) | `s01-12` | Đã làm | Tốt |
| "MMDS" không phải hệ thống (L4) | `s01-12` | Đã làm, **nhưng sinh lỗi mới** | "Spark GraphX nhân cỡ 50 lần": con số 50 là của PageRank trên web (MMDS §5.2). GraphX lặp tới khi điểm đổi ít hơn một dung sai (ghi chú §1.2) |
| Kết luận "một vòng đổi điểm, cần điểm giữ nguyên" (L5) | `s01-10` | Đã làm | Tốt, nhưng $\tfrac5{16}$ hiện sẵn trên trang (xem dưới) |
| Bài toán 2: thêm $B_{\max}<16n$, bỏ "rồi điểm mới" (L6) | `s01-11` | Đã làm | $16n$ chưa có lời giải nghĩa |
| "8 byte", tỉ lệ rời cột Byte, thay bảng bằng hình | `s01-12` | Đã làm | Lưới chưa có nhãn trục; thanh "các cạnh" mới thêm nhưng không ghi số |
| Đường ống có hai đầu vào "PageRank" và "vị trí từ" | `s01-10` | Chưa | Hai hộp hệ thống không ghi vai trò |
| Sửa `storyboard-chung.md` (thuật ngữ, mục 0.9) | — | Đã làm | Tốt |

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ đi ba bước đầu (bài toán, ví dụ, ứng dụng) cho hai bài toán. Khung lớn nay đã đúng:
- Bài toán 1: `s01-06` → `s01-07`…`s01-09` → `s01-10`.
- Bài toán 2: `s01-11` → `s01-12` (ví dụ và ứng dụng gộp một trang).

Mỗi bài toán có đúng một lần ứng dụng. Các chỗ còn lệch:

| # | Trang | Lệch | Mức |
|---|---|---|---|
| T1 | `s01-08`, `s01-09` | Ý tưởng của thuật toán chính (quy tắc chia điểm, Đ 03.2) đặt ở bước "ví dụ". Quyết định này đã ghi (#22), và mạch 2 mở bằng tính chất. | ghi nhận |
| T2 | `s01-10` | Trang ứng dụng còn chứa thêm phần ví dụ (vòng hai, $\tfrac5{16}$) và tiêu chí của đầu ra ("cần điểm mà một vòng giữ nguyên"). Bài toán 1 chỉ được phát biểu trọn sau bước ứng dụng. Chấp nhận được nếu coi đây là nhịp nối sang mạch 2, nhưng phần vòng hai nên hiện bằng fragment. | phụ |
| T3 | `s01-06`, `s01-09` | Đầu ra bỏ "thứ tự theo điểm giảm", và `s01-09` cũng không có dòng thứ tự. Một bài toán *xếp hạng* mà trên mặt trang không có thứ hạng nào. | phụ |
| T4 | `s01-12` | Thanh "các cạnh" chạm trước tính chất của bài toán 2 (dung lượng danh sách liên kết ra, bước 4, `s04-02`, hình `dung-luong-slide.svg`). Thanh lại không ghi số, nên vừa lặp ý của `s04-02` vừa không giải thích được gì. | phụ |
| T5 | `s01-11` | Ràng buộc $16n$ đứng trước ví dụ giải thích nó (`s01-12`). | phụ |

Không thấy mã, đánh giá hay cải tiến đặt sai chỗ.

---

## Góp ý theo trang, từ góc nhìn sinh viên

Mọi đề xuất dưới đây giữ 12 trang (phần giảng 70/72). Nhãn hình ≤ 5 âm tiết không tính vào số đếm (mục 2 của storyboard chung). Số từ ghi là ước lượng; người viết deck đo lại bằng `deck_lint.py`.

### `lec03-s01-06`: thêm động cơ bằng hình, không thêm chữ
- **Vấn đề:** sinh viên không biết vì sao chỉ dùng liên kết.
- **Đề xuất:** thêm một dải nhỏ phía trên đồ thị của `bon-trang-slide.svg`, gồm hai thẻ:
  - thẻ xám, gạch chéo: "chữ trong trang" / "chủ trang tự chép";
  - thẻ đậm, dấu ✓: "liên kết vào" / "trang khác đặt".
- Mỗi nhãn ≤ 5 âm tiết, nên số đếm giữ 28/30. Ví dụ "movie" chép trùng màu nền để ở ghi chú diễn giả.

### `lec03-s01-07`: viết lại dòng kết luận và thêm một nhãn hình
- **Kết luận:** đổi thành "**Kết luận:** liên kết mang điểm nguồn chia cho bậc ra nguồn." Số từ không đổi, và câu nói thẳng $r_j/d_j$ bằng lời.
- **Hình, nửa phải:** thêm nhãn "giả: không ai trỏ" trên cụm $10^6$ trang. Sang `s01-09`, sinh viên sẽ tự suy ra rằng trang giả không có điểm để chia. Ghi chú diễn giả giữ lưu ý trung thực: cụm thao túng vẫn khuếch đại được PageRank (MMDS §5.4).

### `lec03-s01-08`
- Nên giữ nhãn "ra: 3", "ra: 2"… như ở `s01-06`, cho thống nhất hình. Phương án (B) $\tfrac18$ vẫn là bẫy, vì sinh viên đếm được hai mũi tên vào B.

### `lec03-s01-09`: trang trọng tâm, cần sửa trước
- **Tách $z_{\mathrm B}$ khỏi $z_{\mathrm A}$.** Thêm lớp `chia-diem-ket-qua-run-3.svg`. Công thức hiển thị không tính vào số đếm, nên tách không tốn chữ. Fragment như sau:
  - 0: lời giải, cùng lớp 0 là ảnh nền.
  - 1: công thức có nhãn và lớp 1 "chia tại nguồn". Lớp này tô đậm hai cạnh vào A, B → A "1/8" và C → A "1/4", kèm nhãn "gấp đôi" cạnh C → A.
  - 2: dòng $z_{\mathrm A}$ và lớp 2. Lớp 2 chỉ ghi A "3/8".
  - 3: dòng $z_{\mathrm B}=z_{\mathrm C}=z_{\mathrm D}=\tfrac5{24}$, lớp 3 và dòng Trực quan. Lớp 3 ghi B, C, D "5/24", nhãn "hạng 1" ở A và "đồng hạng" ở B, C, D.
- **Thứ hạng do hình mang.** Hai nhãn "hạng 1", "đồng hạng" sửa được T3 mà không tốn chữ. Bỏ cụm "dòng thứ tự" khỏi mô tả fragment 3, hoặc ghi rõ là nhãn hình.
- **Tính đồng bộ.** Dòng Trực quan đổi thành "**Trực quan.** Mọi trang cùng lúc chia hết điểm cũ: tổng vẫn 1." Số từ không đổi.
- **Nhãn cho $z$.** Thêm nhãn "điểm mới" cạnh A ở lớp 2.
- **Tùy chọn.** Ở góc lớp 3, thêm cụm bốn cột "trước" ($\tfrac14$ ×4) và "sau" ($\tfrac38$, $\tfrac5{24}$ ×3), nhãn "tổng 1". Cụm này cùng ngôn ngữ hình với `lap-bon-trang-run` ở `s02-06`.
- **Hiểu nhầm của phương án (B).** Ý "chia theo bậc vào thì lại đồng hạng" nối thẳng về `s01-07`. Nên có ít nhất trong ghi chú diễn giả.

### `lec03-s01-10`
- **Dòng chữ lặp hình (NT30).** "Máy tìm kiếm: trang chứa từ của truy vấn, xếp theo điểm liên kết" lặp đúng đường ống ba ô của hình. Bỏ dòng này, được khoảng 13 từ.
- **Dùng chỗ trống cho kết luận** (ước ≤ 30): "**Kết luận:** A: $\tfrac14\to\tfrac38\to\tfrac5{16}$, điểm còn đổi. Điểm 'được trang quan trọng trỏ tới' phải tự khớp: cần điểm mà một vòng giữ nguyên." Câu này nối với luận điểm ở bìa và trả lời câu hỏi "vì sao phải giữ nguyên".
- **Thêm fragment** để $\tfrac5{16}$ chỉ hiện sau khi lớp đã tính. NT-DSFA-16 c cho phép fragment ở mạch mở đầu. Cần thêm `s01-10` vào danh sách "Fragment ngoài trang ▶" ở mục 2 của storyboard chung.
- **Hình:**
  - Ô "xếp theo điểm" nhận hai mũi tên vào: "PageRank" và "vị trí từ".
  - Hộp "Google Search" thêm nhãn "một tín hiệu".
  - Hộp "NetworkX, Neo4j" thêm nhãn "xếp hạng nút".
  - Như vậy vai trò của thuật toán trong hệ thống hiện ra ngay trên hình.

### `lec03-s01-11`
- Đổi thành "mỗi tác vụ giữ không quá $B_{\max}$ byte, ít hơn hai véc-tơ điểm ($16n$)". Ước 39/40. Cách viết này sửa được T5.

### `lec03-s01-12`
- **Sửa lỗi gán nguồn:** "**Ứng dụng:** Spark GraphX chạy các vòng trên cụm; web cần cỡ 50 vòng." Để giữ trần 30, rút dòng đầu còn "Ô khác 0: tỷ trang $10^{-8}$" và đưa "8/16 ô" thành chú thích dưới lưới.
- **Nhãn cho lưới:**
  - "cột: nguồn", "hàng: đích", "ô tô: có cạnh".
  - Một mũi tên từ lưới sang thanh "ma trận đặc", nhãn "n × n ô".
  - Lưới này cũng chuẩn bị cho `s02-01`.
- **Thanh "các cạnh":** nên bỏ (sửa T4). Phần so dung lượng để `s04-02`. Nếu giữ, phải ghi số và nhãn "đọc dần".
- **Việc của sinh viên:** đổi "tính" thành "kiểm lại", vì mọi số đã nằm trên thanh. Một cách khác là cho số trên các thanh hiện bằng fragment.
- **Nối sang mạch 2:** mạch 1 kết thúc ở bài toán 2, còn mạch 2 quay về bài toán 1. Lead của `s02-00` nên nhắc lại "cần điểm mà một vòng giữ nguyên (`s01-10`)". Không cần thêm trang.

---

## Thứ tự ưu tiên sửa

1. **`s01-09`:** tách $z_{\mathrm B}$ ra lớp và fragment riêng. Thêm nhãn "hạng 1"/"đồng hạng" và "gấp đôi". Đổi dòng Trực quan để có "cùng lúc". Sửa câu mô tả hình về "× 2" và "dòng thứ tự".
2. **`s01-12`:** sửa "GraphX nhân cỡ 50 lần", vì đây là lỗi nội dung. Thêm nhãn trục cho lưới. Bỏ thanh "các cạnh" hoặc ghi số cho nó.
3. **`s01-10`:** bỏ dòng lặp hình. Kết luận nối với luận điểm ở bìa. Cho $\tfrac5{16}$ hiện bằng fragment. Ghi vai trò lên hai hộp hệ thống.
4. **`s01-06`, `s01-07`:** thêm thẻ "chữ trong trang / liên kết vào" vào hình `s01-06`. Viết lại kết luận `s01-07`. Thêm nhãn "giả: không ai trỏ".
5. **`s01-11`:** ghi $16n$ là hai véc-tơ điểm.

---

## Chấm điểm

Bản này tiến bộ rõ: trình tự bài toán → ví dụ → ứng dụng nay đúng cho cả hai bài toán, hình chạy tay có lớp, và các khái niệm của mạch sau đã rời khỏi mạch 1. Dù vậy, mục Kể lại vẫn còn các chỗ "không rút ra được từ trang chiếu":
- Ý 1: động cơ dùng liên kết (`s01-05`, `s01-06`).
- Ý 2: chống cụm thao túng (`s01-07`, `s01-09`), dòng thứ tự (`s01-09`), lưới và thanh "các cạnh" (`s01-12`).
- Ý 3: nghĩa của $16n$ tại `s01-11`.

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa được từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |

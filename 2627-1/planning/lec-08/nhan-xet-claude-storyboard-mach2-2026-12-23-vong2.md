# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `701f9c4` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 2, Bài 08 (bản đã sửa): "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa"

Mã trang viết tắt: `s02-xx` là `lec08-s02-xx`. Tôi đã tính lại mọi số trên mặt trang theo ghi chú và không thấy số sai:
- $1/100$, $18/100$, $\tfrac{0{,}01}{0{,}29}=\tfrac1{29}$;
- $1{,}6\cdot10^9$ byte;
- $\omega\in\{3,4,5\}$;
- dãy $W$ sau từng bước $\{1\},\{1\},\{1,3\},\{1,3,4\},\{1,3,4,5\}$;
- hàng $\lvert W_5\rvert$ theo $\omega$ là $2,1,1,4,3,3,4,4,1,2$, tổng 25, trung bình 2,5;
- $\tfrac{0{,}1\cdot10}{10+19}=\tfrac1{29}$.

---

## 1. Kể lại như sinh viên

*Chỉ dùng mục "Mặt trang", hình H4 và H5.*

### 1.1. Ý đồ của mạch

"Trang trước cho thấy nếu tung đồng xu riêng cho từng bộ thì hai bộ 'đồ thị' của An thường bị tách: mẫu thấy 'đồ thị' một lần, trông như không lặp. Tỷ lệ lặp đo được vì thế lệch xa con số thật $1/2$. Mạch này tìm cách giữ khoảng $a/b$ dữ liệu mà thống kê theo người dùng vẫn đúng. Mạch đi từ chỗ lệch đó, qua bảng nhãn quá tốn chỗ, tới hàm băm chọn một lần trước dòng và ngưỡng $a$. Sau đó là thuật toán, chạy tay, tính đúng, chi phí và một bài tập về chọn sai khóa."

So với bản trước, sinh viên kể được nhiều hơn rõ rệt: H4 có "An thật: 1/2" và "trông không lặp", dòng thay số có "$<\tfrac12$", lượt 6 của `s02-08` khép câu hỏi bằng "đúng tỷ lệ thật". Còn ba chỗ hụt:

- **Không rút ra được từ trang chiếu (`s02-03`):** vì sao *quyết định theo khóa* là cách đúng. Bản sửa thêm nửa đầu của Nhận xét 08.7 ("khóa có mặt giữ đủ bộ thì thống kê đúng") nhưng lại bỏ mất nửa sau ("quyết định chỉ nhìn khóa thì mẫu trọn khóa"). Ý này nay chỉ còn ở tiêu đề "Đơn vị lấy mẫu là khóa". Sang `s02-04`, sinh viên gặp ngay "Người mới: rút…" mà không biết vì sao phải rút một lần cho mỗi người.
- **Không rút ra được từ trang chiếu (`s02-04`):** vì sao bảng nhãn bị loại.
  - "$10^8$ người: $1{,}6\cdot10^9$ byte, vượt bộ nhớ": vượt bộ nhớ nào? Giới hạn "ngoài mẫu chỉ có bộ nhớ cỡ hằng" (Định nghĩa 08.4) không có trên trang nào của mạch 2. Laptop của sinh viên có 16 GB, nên 1,6 GB trông không đáng ngại.
  - Con số 16 byte mỗi hàng cũng không có, nên sinh viên không tự tính lại được $1{,}6\cdot10^9$, dù "Việc của sinh viên" yêu cầu đúng phép tính này.
- **Không rút ra được từ trang chiếu (`s02-04`, `s02-05`):** câu nối "hàm băm *tính lại* nhãn thay vì *tra* bảng". Mục đích của `s02-04` có ý này, mặt trang thì không. Nhãn cột "$\omega=3$ (bảng nhãn)" ở `s02-05` chỉ giúp được một phần.

### 1.2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Từng bước bằng lời | Vì sao giải được vấn đề | Khác cách trước |
|---|---|---|---|---|
| **Lấy mẫu từng bộ** (`s02-01`, `s02-02`) | Mỗi bộ tung một đồng xu riêng. | Bộ đến thì giữ với xác suất 1/10, độc lập với các bộ khác. | **Không giải được.** Cặp "đồ thị" bị tách (18/100) nhiều hơn hẳn được giữ đủ (1/100), nên đo ra 1/29 thay 1/2. **Kể được đủ.** | Điểm xuất phát. |
| **Bảng nhãn** (`s02-04`) | Mỗi người rút một lần, các bộ sau dùng lại nhãn. | Gặp người mới thì rút số 0..9, ghi "giữ" nếu ra 0; bộ sau của người cũ thì tra bảng (cột "Bộ sau: $r=3,4$: tra bảng"). **Kể được.** | Ba bộ của An cùng nhãn nên mẫu trọn người. Vì sao cách này vẫn hỏng: **không rút ra được** (xem 1.1). | Quyết định theo người, không theo bộ; đổi lại phải lưu một hàng cho mỗi người. |
| **Họ hàm băm $h_\omega$** (`s02-05`) | Thay việc tra bảng bằng việc tính lại một hàm chọn trước. | Rút $\omega$ một lần; mỗi người nhận thùng (mã + $\omega$) mod 10. Bảng mười cột cho thấy mỗi hàng có đúng một số 0, và cột $\omega=3$ trùng bảng nhãn. **Kể được**, đây là chỗ cải thiện lớn nhất của bản sửa. | Xác suất 1/10 đọc được trên mỗi hàng. **Chỉ suy ra được, trang không nói:** $\omega$ đã rút thì cố định, nên mọi bộ của An cùng thùng, cùng quyết định. Trang cũng không nói $\omega$ rút *đều* và rút *trước dòng*. | Không lưu gì theo người; ngẫu nhiên nằm ở lúc chọn hàm (tiêu đề nói rõ). |
| **Mẫu theo khóa, ngưỡng $a$** (`s02-06`–`s02-08`) | Giữ mọi bộ có thùng của khóa nhỏ hơn $a$. | Trích khóa, băm ra thùng, so với $a$, nhỏ hơn thì ghi vào $W$. Bảng vết cho thấy $W$ lớn dần. **Kể được.** | Cùng khóa thì cùng thùng nên trọn khóa; $a$ thùng trên $b$ cho tỷ lệ $a/b$ ($b$ nay đã có trên `s02-06`). **Không rút ra được từ trang chiếu (`s02-08`):** vì sao An lặp $1/2$ trong $W_5$. Bảng vết không có cột truy vấn, nên sinh viên không thấy $W_5$ chứa "đồ thị" hai lần và "đệ quy" một lần. | Tổng quát "bằng 0" (1/10) thành mọi tỷ lệ $a/b$; tăng $a$ chỉ thêm khóa (H5). |

### 1.3. Từng công thức

- **`s02-02`, Mệnh đề 08.6.**
  - (1) là số truy vấn còn đủ hai lần, (2) là truy vấn gõ một lần, (3) là cặp bị tách; khớp với hai lá "một lần" của H4. Dòng thay số kết bằng "$<\tfrac12$". **Kể được.**
  - Nhãn "(2) một lần" dễ đọc thành "thấy một lần", tức gộp cả (3).
  - **Không rút ra được từ trang chiếu:** dạng giữa nhận được khi chia tử và mẫu cho $\eta$; vì sao bất đẳng thức đúng với mọi $\eta<1$; vế phải $\mu_2/(\mu_1+\mu_2)$ là "tỷ lệ thật" (chỉ đoán được nhờ "$<\tfrac12$").
- **`s02-06`, Định nghĩa 08.8.** (1) là thùng của khóa, (2) là số thùng giữ trên $b$ thùng; với H5, "bộ vào mẫu khi thùng của khóa nằm dưới ngoặc". **Kể được.** Một chỗ dễ nhầm: lời giải ($\omega$ chạy, khóa cố định) nhìn bảng `s02-05`, còn H5 ($\omega$ cố định, khóa chạy) nhìn theo chiều ngược lại. Trang không nói hai cách nhìn này khác nhau.
- **`s02-10`, bất biến và xác suất.**
  - Tổng trên $a$ thùng được giữ, mỗi thùng $1/b$ vì $h(\kappa)$ đều; "như hàng của bảng $h_\omega$". **Kể được.**
  - **Chỉ suy ra được nhờ listing:** bất biến được giữ vì thuật toán không xóa bộ cũ. Trang tính đúng không nói điều này.
  - Bảng $h_\omega$ nằm cách đó năm trang (`s02-05`), nên sinh viên phải nhớ lại.
- **`s02-11`, $\mathbb E\lvert W_r\rvert=ar/b$.** Cộng $r$ kỳ vọng $a/b$, không cần độc lập; trung bình hàng $\lvert W_5\rvert$ bằng 2,5, khớp công thức. **Kể được.** **Không rút ra được từ trang chiếu:** vì sao một lần chạy chỉ cho 1–2 hoặc 3–4 mà không bao giờ cho 2,5 (ba bộ của An vào hay ra cùng lúc).
- **`s02-12`.** Công thức viết đủ dạng ký hiệu rồi mới thay số, nên $0{,}1=\eta$ và $1{,}9=2-\eta$ đọc được. Cầu nối "hai khóa băm độc lập nên đây chính là lấy mẫu từng bộ với $\eta=a/b$" phải tự ghép, nhưng ghép được từ đề và câu "hai bộ là hai khóa". **Gần đủ.**

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Nhãn H4 "An thật: 1/2", "trông không lặp" | `s02-01` | **Đã làm** | Tốt. Sinh viên có đích để so ngay ở trang đầu mạch. |
| Tách chú giải thành ba số hạng; sửa giả thiết $\mu_1\ge0$, $0<\eta<1$; dòng thay số kết "$<\tfrac12$"; đổi dòng "Trực quan." | `s02-02` | **Đã làm** | Tốt. "Cặp bị tách làm lệch" đúng trọng tâm. Nhãn (2) cần rõ hơn ("vốn gõ một lần"). Vế phải chưa có nhãn "tỷ lệ thật". |
| Chứng minh Mệnh đề 08.6 lên trang, hoặc đồng bộ `storyboard-chung.md` §4 | `s02-02` | **Chọn nhánh dự phòng** | Bảng "Kết quả chính" ở §4 đã khớp. Bước "có chứng minh" của NT-DSFA-14 vẫn chưa có trên trang (mục 3). |
| Thêm nửa đầu Nhận xét 08.7 | `s02-03` | **Làm nhưng thay thế, không thêm** | Có nửa đầu thì lại mất nửa sau. Đây là chỗ thụt lùi duy nhất của bản sửa (1.1). Việc của sinh viên đã đổi sang chuẩn bị Bài tập 08.2: tốt. |
| Hình H22 "lưu" và "tính lại" | `s02-04` | **Không làm**, thay bằng bảng trạng thái ba hàng | Bảng trạng thái đủ để kể bước tra bảng. Lý do loại bảng (giới hạn bộ nhớ cỡ hằng, 16 byte mỗi hàng, tra ở mỗi bộ) và câu nối sang hàm băm vẫn chưa có. |
| Bảng mười cột $\omega=0..9$, đường chéo số 0, cột $\omega=3$ ghi "bảng nhãn" | `s02-05` | **Đã làm** | Rất tốt: biến "đều theo phép chọn hàm" thành điều nhìn thấy được. Còn thiếu "cột cố định: mọi bộ của An cùng thùng". Phương án nhiễu $\{3\}$ được giữ lại; nó là đáp án của $a=1$ nên vẫn là nhiễu tốt. |
| Đưa $b$ lên trang | `s02-06` | **Đã làm** | Đủ. |
| Vẽ H5 với $\omega=9$ để khỏi lộ đáp án chạy tay | `s02-06` | **Không làm** | H5 vẫn vẽ $\omega=3$ với $a=1,5,8$, nên việc "đoán giữ hay bỏ" ở `s02-08` và câu "tính $a=1$, $a=8$" đều đã có đáp án sẵn trên hình. |
| Cột $W$ sau bước; lượt *trả lời* khép câu hỏi; $a=1$, $a=8$ chuyển thành việc của sinh viên | `s02-08` | **Đã làm** | Tốt. Thiếu cột truy vấn, nên "An lặp 1/2" không kiểm được trên trang. |
| *Khởi tạo* $W_0=\varnothing$; "đều trên $b$ thùng"; dòng thay số; dòng "Trực quan." | `s02-10` | **Đã làm** | Tốt, đúng trần 50. Thiếu "không xóa bộ cũ", tức cách giữ bất biến. |
| "Không xóa bộ cũ" | `s02-10` | **Không làm** | Xem mục 4. |
| Một dòng chi phí thay bảng; "không cần độc lập"; hàng $\lvert W_5\rvert$ theo $\omega$; "Trực quan. Trung bình 2,5; 1 đến 4" | `s02-11` | **Đã làm** | Tốt nhất trong các sửa: nối kỳ vọng với chính họ hàm của mạch. |
| Bộ nhớ ngoài mẫu; xấu nhất $\lvert W_r\rvert=r$; số $3\cdot10^9$ cho việc của sinh viên | `s02-11` | **Không làm** | Bước đánh giá vẫn thiếu bộ nhớ và trường hợp xấu nhất. |
| Keys "1/29 thay 1/2" | `s02-00` | Không làm | Nhỏ. |
| Đầu vào có $b$ và miền $\{0..b-1\}$ của $h$ | `s02-07` | Không làm | Listing chưa khớp Thuật toán 08.9. |
| "Hạt giống (vai của $\omega$)"; điểm "<" so với "≤" | `s02-09` | Không làm | "Hạt giống" vẫn là từ lạ trên trang. |
| Lời giải nêu "băm độc lập nên đúng là lấy mẫu từng bộ, $\eta=0{,}1$"; công thức viết đủ | `s02-12` | **Một phần** | Công thức đủ; cầu nối với giả thiết của Mệnh đề 08.6 còn ngắn. |
| Sửa trường "Mạch / bước" của `s02-11` (bước 9) | `s02-11` | Không làm | Mặt trang không có giới hạn mở mạch 3. |

Thêm một chỗ lệch giữa hai tệp. Bảng "Công thức trung tâm" ở `storyboard-chung.md` §4 vẫn ghi bản cũ:
- `s02-02`: hai nhãn, và "Trực quan. $\eta\to1$: hết lệch.";
- `s02-10`: "Trực quan. Giữ $a$ trong $b$ thùng đều nhau.";
- `s02-11`: "Cỡ mẫu tỷ lệ với $r$".

Mục "Câu hỏi trọng tâm của mạch" ở §1 ghi trả lời ở `s02-10`, `s02-11`, nhưng câu khép trên mặt trang nay nằm ở lượt 6 của `s02-08`. Cần sửa cả hai chỗ cho khớp.

---

## 3. Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Chỗ lệch còn lại |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 | Đúng quy định: ứng dụng nêu một lần ở mạch 1, mạch 2 không nhắc lại. **T1 (nhẹ):** mạch 2 nhắc đích $1/2$ (H4) nhưng không nhắc giới hạn "bộ nhớ ngoài mẫu cỡ hằng" của bài toán. Thiếu giới hạn này thì bước ý tưởng (`s02-04`) mất lý do. |
| Tính chất, có chứng minh | `s02-01`–`s02-03` | **T2:** chứng minh Mệnh đề 08.6, kết quả chính của bước này, vẫn chỉ ở ghi chú diễn giả. Hai tệp storyboard đã khớp nhau nhưng vẫn lệch "có chứng minh nếu có". **T3:** `s02-03` thiếu nửa "quyết định chỉ nhìn khóa thì trọn khóa", đúng là tính chất mà lời giải cần có. |
| Ý tưởng | `s02-04`–`s02-06` | **T4:** bảng nhãn là lời giải trực tiếp nhưng mới có chi phí bộ nhớ, chưa có giới hạn bị vi phạm và chi phí tra mỗi bộ. **T5:** tính chất "$h$ cố định thì cùng khóa cùng quyết định" chưa có chữ ở bước ý tưởng, chỉ ở `s02-10`. |
| Mã giả có hàm con có tên, được gọi lại | `s02-07` | Đúng: TRÍCH-KHÓA, SO-NGƯỠNG được gọi. **T6:** đầu vào thiếu $b$ và miền của $h$. |
| Chạy tay ngay sau, hiện dần | `s02-08` ▶ | Đúng vị trí. **T7:** H5 ở `s02-06` đã lộ đáp án của cả ba ngưỡng. **T8:** mỗi lượt hiện cả hàng, gồm khóa, $h$ và quyết định, nên sinh viên không có lúc nào để đoán trước. Thiếu cột truy vấn để kiểm "An lặp 1/2". |
| Cài đặt, không mã | `s02-09` | Không có mã: đúng quy tắc. **T9:** "hạt giống" không nối với $\omega$; thiếu điểm "<" so với "≤" (Bài tập 08.3). |
| Đánh giá | `s02-10`, `s02-11` | **T10:** bất biến có khởi tạo nhưng thiếu cách giữ ("không xóa bộ cũ"). **T11:** không có bộ nhớ. **T12:** có trung bình và độ phân tán trên ví dụ, nhưng không có xấu nhất ($\lvert W_r\rvert=r$) hay tốt nhất ($0$); cũng không có câu "thời gian như nhau ở mọi trường hợp". |
| Cải tiến | mạch 3 | Hợp lệ. **T13:** trường "bước 9" của `s02-11` không ứng với gì trên mặt trang; sửa trường này hoặc để `s03-01` (H6) đảm nhận rõ ràng. |
| Bài tập cuối mạch | `s02-12` | Đúng vị trí. Lời giải nên nêu đủ bước "băm độc lập nên $\eta=a/b$". |
| Thuật toán phụ, vòng rút gọn | — | Lấy mẫu từng bộ và bảng nhãn đóng vai lời giải đơn giản ở bước tính chất và ý tưởng, nên không cần listing. Riêng bảng nhãn nên có đủ "độ phức tạp" (bộ nhớ và thời gian tra) để so được với hàm băm (T4). |

**Ngân sách trang.** Mọi đề xuất dưới đây sửa tại chỗ. Mạch 2 giữ 13 trang, phần giảng giữ 72. Số đếm là ước lượng; người dựng cần đo lại bằng `deck_lint.py`.

---

## 4. Đề xuất theo trang

### Ưu tiên 1: để sinh viên tự kể được vì sao và cách chạy

**`s02-03`: khôi phục nửa đã mất (T3).**
- Mặt trang:
  - "Quyết định chỉ nhìn khóa: mẫu trọn khóa." (khoảng 8)
  - "Khóa có mặt giữ đủ bộ: thống kê của khóa đúng." (giữ nguyên)
  - bảng giữ nguyên, rút "lần gõ lại" thành "gõ lại".
- Số đếm khoảng 38/40.
- Hai dòng đặt theo thứ tự nhân quả, không nối bằng "→" (NT18). Sinh viên đọc được chuỗi: chỉ nhìn khóa, nên trọn khóa, nên thống kê đúng. Từ đó `s02-04` mở bằng câu hỏi tự nhiên: làm sao chỉ nhìn khóa?

**`s02-04`: nêu giới hạn bị vi phạm và câu nối sang hàm băm (T1, T4).**
- Dòng 1: "Người mới: rút $\{0..9\}$, giữ khi là 0; người cũ: tra bảng." Bỏ cột "Bộ sau" vì dòng này đã nói.
- Bảng `Người | Số rút | Nhãn`: ba hàng, cộng một hàng cuối "⋮" nền xám. Bên phải bảng là ngoặc đứng nhãn "$10^8$ hàng". Hình ảnh bảng dài ra theo số người giúp sinh viên thấy vấn đề trước khi đọc con số.
- Dòng 2: "$1{,}6\cdot10^9$ byte (16 byte mỗi hàng), tra ở mỗi bộ; giới hạn: bộ nhớ cỡ hằng."
- Dòng 3: "Hàm băm: tính lại nhãn, không lưu hàng."
- Số đếm khoảng 40. Nếu vượt, bỏ "(16 byte mỗi hàng)" và chuyển số 16 sang việc của sinh viên.

**`s02-05`: nói thành chữ điều cột cố định cho thấy (T5).**
- Sửa dòng công thức họ hàm thành "… rút $\omega$ đều, một lần, trước dòng."
- Thêm ngay dưới bảng: "$\omega$ cố định: mọi bộ của An cùng thùng."
- Hai cách đọc bảng nên có hai kiểu tô khác nhau:
  - đọc theo hàng là xác suất: đường chéo số 0 viền đậm, như hiện nay;
  - đọc theo cột là trọn khóa: cột $\omega=3$ nền nhạt, như hiện nay.
- Số đếm khoảng 39/40.

**`s02-06`: tách hình ra khỏi phần chạy tay (T7).**
- Vẽ H5 với $\omega=9$: Chi ở thùng 0, Bình ở thùng 3, An ở thùng 6. Ba ngoặc $a=1,5,8$:
  - $a=1$ giữ Chi;
  - $a=5$ giữ Chi và Bình;
  - $a=8$ giữ cả ba.
- Lợi ích:
  - H5 cho thấy An *bị bỏ trọn* ở hai ngưỡng đầu, còn `s02-08` ($\omega=3$) cho thấy An *được giữ trọn*: hai mặt của "trọn khóa".
  - Phần chạy tay không còn bị lộ đáp án.
  - Cột $\omega=9$ có trong bảng ba cột của ghi chú. Hình lệch `note-thung-va-nguong.svg`, nên cần ghi vào mục 12.
- Đổi lời giải sang cách đọc bảng, cho cùng chiều nhìn với câu hỏi: "**Lời giải:** hàng An có 0, 1, 2 ở $\omega=3,4,5$; $b=10$: xác suất $3/10$."
- Thêm một nhãn nhỏ trên H5: "ω = 9 cố định". Nhãn này báo cho sinh viên rằng hình nhìn theo chiều khóa, còn lời giải nhìn theo chiều $\omega$.

**`s02-08`: cho sinh viên đoán được và kiểm được (T8).**
- Đổi cột "Khóa" thành cột "Bộ": (**An**, “đồ thị”), (**Bình**, “lọc”), (**An**, “đệ quy”), (**An**, “đồ thị”), (**Chi**, “lọc”), khóa in đậm. Phần in đậm chính là kết quả của *trích khóa*.
- Hai cột $r$ và "Bộ" đứng sẵn, vì dòng đã biết. Mỗi lượt bấm hiện ba ô $h(\kappa)$, $a=5$, $W$ của một hàng (`td.fragment` cùng `data-fragment-index`). Nhờ vậy sinh viên nhìn khóa và đoán "giữ" hay "bỏ" trước khi bấm.
- Ba ô $h=0$ của An dùng chung một kiểu viền nét đứt, để thấy cùng khóa thì cùng số.
- Lượt 6 giữ nguyên. Nay sinh viên tự kiểm được: $W_5$ chứa hàng 1, 3, 4, tức "đồ thị" hai lần và "đệ quy" một lần, nên tỷ lệ lặp là $1/2$.
- Số đếm khoảng 36/40.

### Ưu tiên 2: đủ bước đánh giá

**`s02-10` (T10).**
- Bước 1: "*Ghi vào mẫu:* thêm $x_r$ đúng khi $h(\kappa(x_r))<a$; không xóa bộ cũ." Đổi "khi và chỉ khi" thành "đúng khi" để bù chữ.
- Thay "Trực quan. Như hàng của bảng $h_\omega$." bằng một hàng bảng ngay dưới dòng thay số:

  | $\omega$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | An | 7 | 8 | 9 | **0** | **1** | **2** | 3 | 4 | 5 | 6 |

  Ba ô dưới 3 có nền nhạt, rồi "**Trực quan.** Ba ô dưới 3 trong mười."
- Lợi ích:
  - Số trong ô không tính vào số đếm.
  - Hợp rời của $a$ biến cố hiện thành ba ô đếm được, khớp $3\cdot\tfrac1{10}$.
  - Sinh viên không phải nhớ bảng cách năm trang (NT9).
- Số đếm khoảng 50; đo lại.

**`s02-11` (T11, T12; thêm "vì sao").**
- Thêm hàng "An" vào bảng $\omega$, đánh ✓ ở $\omega=3..7$. Ký hiệu không có chữ nên không tính vào số đếm. Các cột có An tô nền nhạt.
- Nhìn bảng, sinh viên thấy hai điều:
  - An có mặt ở 5 trên 10 hàm, đúng $a/b$;
  - có An thì $\lvert W_5\rvert$ là 3–4, không An thì 1–2, nên không lần chạy nào cho 2,5.
- Cột $\omega=3$ (lần chạy của `s02-08`, cho 4) viền đậm.
- Dòng mô hình: "**Mô hình:** mỗi bộ 1 băm, 1 so, ≤ 1 ghi, mọi trường hợp; ngoài mẫu: $h$, $a$, $b$."
- Chú giải nối thêm: "…, không cần độc lập; xấu nhất $r$."
- Dòng trực quan: "**Trực quan.** Có An: 3–4 bộ; không An: 1–2; trung bình 2,5."
- Bỏ việc "cỡ mẫu sau một tháng" vì trang không có $3\cdot10^9$ và `s03-01` (H6) đã làm phép tính đó. Hoặc sửa trường "bước 9" (T13).
- Số đếm khoảng 40–42. Nếu vượt, rút "mọi trường hợp" thành "luôn vậy".

### Ưu tiên 3: chỉnh nhỏ

- **`s02-02`:**
  - Chú giải: "(1) mỗi cặp giữ đủ · (2) mỗi truy vấn đơn · (3) mỗi cặp bị tách". Chữ "mỗi" cho thấy công thức là tổng theo từng truy vấn, tức ý chứng minh bằng tuyến tính của kỳ vọng, một phần của T2.
  - Bù chữ bằng cách rút "Giữ từng bộ độc lập với $\eta\in(0,1)$:" thành "Giữ độc lập, $\eta\in(0,1)$:".
  - Số hạng (3) và số $0{,}18$ trong dòng thay số dùng cùng nền nhạt với hai lá "một lần" của H4. Sinh viên sẽ thấy phần gây lệch là cùng một thứ trên cây và trong công thức.
- **`s02-07`:** "**Đầu vào:** dòng bộ; $b$ thùng; $h$ vào $\{0..b-1\}$, chọn trước dòng; ngưỡng $a$." (khoảng 24)
- **`s02-09`:**
  - Dòng 1: "Hạt giống của $h$ (vai của $\omega$): rút một lần, dùng chung mọi máy."
  - Thêm dòng 4: "SO-NGƯỠNG dùng <: ≤ nhận $a+1$ thùng."
  - Số đếm khoảng 38.
- **`s02-12`:** "**Lời giải:** mỗi bộ một khóa, băm độc lập: lấy mẫu từng bộ, $\eta=a/b=0{,}1$:" rồi công thức như hiện nay, kết "thay $1/2$". Số đếm khoảng 35.
- **`s02-00`:** keys thêm "$1/29$ thay $1/2$", để trang tiêu đề nêu vấn đề chứ không chỉ nêu lời giải.
- **Đồng bộ `storyboard-chung.md`:** bảng "Công thức trung tâm" §4 (ba hàng `s02-02`, `s02-10`, `s02-11`) và trang trả lời câu hỏi mạch 2 ở §1 (thêm `s02-08`).

---

## 5. Tóm tắt

**Đã tốt lên rõ:**
- bảng mười cột ở `s02-05`;
- H4 có đích $1/2$;
- bảng vết có $W$ và câu khép câu hỏi ở `s02-08`;
- bảng $\lvert W_5\rvert$ theo $\omega$ ở `s02-11`;
- giả thiết và chú giải của Mệnh đề 08.6.

Phần lớn đề xuất ưu tiên 1–3 lần trước đã được làm.

**Còn phải sửa trước hết:**
1. `s02-03` mất nửa "quyết định chỉ nhìn khóa thì trọn khóa".
2. `s02-04` chưa nêu giới hạn bộ nhớ cỡ hằng và câu nối sang hàm băm.
3. H5 vẫn lộ đáp án chạy tay; bảng vết thiếu truy vấn và không cho sinh viên đoán trước.
4. Bước đánh giá thiếu cách giữ bất biến, bộ nhớ và trường hợp xấu nhất.

Mạch vẫn chỉ có hai hình. Các đề xuất trên dùng bảng có tô làm hình (số trong ô không tính vào số đếm), nên không tốn trần chữ.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

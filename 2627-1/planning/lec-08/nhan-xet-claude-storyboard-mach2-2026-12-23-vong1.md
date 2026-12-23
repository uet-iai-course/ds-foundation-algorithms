# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `9ecd293` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà storyboard mạch 2, Bài 08: "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa"

Báo cáo này dựa trên ba tệp: `storyboard-mach.md` (13 trang, `s02-00`–`s02-12`), `storyboard-chung.md` (bảng mạch, quy ước, mục 4–5) và `ghi-chu.md` §1.4–§2.4. Tôi đã tính lại mọi số trên mặt trang theo ghi chú và không thấy số sai:
- $1/100$, $18/100$, $1/29$;
- $1{,}6\cdot10^9$ byte;
- $\omega\in\{3,4,5\}$;
- $\lvert W_5\rvert=3,4,5$;
- $2{,}5$;
- $0{,}1\cdot10/(10+1{,}9\cdot10)=1/29$.

---

## 1. Kể lại như sinh viên

*Chỉ dùng mục "Mặt trang" và hình dự kiến (H4, H5). Chỗ nào không kể được thì ghi rõ.*

### 1.1. Ý đồ của mạch

"Mạch này muốn lấy một mẫu cỡ khoảng 1/10 của dòng truy vấn mà vẫn đo đúng thống kê theo người dùng, như tỷ lệ lặp. Cách giữ từng bộ một cách độc lập làm tách cặp 'đồ thị' của An nên đo sai. Vì vậy quyết định phải theo khóa (người dùng). Bảng nhãn làm được việc đó nhưng tốn một hàng cho mỗi người. Hàm băm chọn trước dòng thay được bảng. Mạch đi từ đó tới thuật toán, chạy tay, tính đúng, chi phí và một bài tập về chọn sai khóa."

Những chỗ còn hụt:
- **Không rút ra được từ trang chiếu (`s02-01`, `s02-02`):** tỷ lệ lặp thật của An là $1/2$. Không trang nào của mạch 2 ghi số này, nên sinh viên thấy $1/29$ mà không có gì để so.
- **Không rút ra được từ trang chiếu (`s02-01`):** vì sao "thấy một lần" là hỏng. Câu "trong mẫu, 'đồ thị' trông như truy vấn không lặp" không có trên trang.
- **Không rút ra được từ trang chiếu (`s02-04`):** giới hạn của bài toán là bộ nhớ ngoài mẫu cỡ hằng, không có bảng theo khóa. Thiếu câu này thì 1,6 GB trông không đáng ngại; laptop của sinh viên có 16 GB.
- **Không rút ra được từ trang chiếu (`s02-10`, `s02-11`):** câu kết của mạch, tức tỷ lệ lặp của An tính trên mẫu bằng đúng $1/2$. Câu hỏi của mạch "Giữ bộ nào để thống kê theo người dùng đúng?" vì thế không được trả lời bằng chữ trên trang nào.
- **Không rút ra được từ trang chiếu (`s02-11`):** một lần chạy có thể lệch xa kỳ vọng (Ví dụ 08.7). Mục đích của trang có nêu điều này nhưng mặt trang thì không.

### 1.2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Từng bước, bằng lời | Vì sao giải được vấn đề | Khác phương pháp trước ở đâu |
|---|---|---|---|---|
| **Lấy mẫu từng bộ** (`s02-01`, `s02-02`) | Tung một đồng xu riêng cho mỗi bộ. | Bộ đến; giữ với xác suất 1/10, bỏ với 9/10; mỗi bộ tung riêng. | **Không giải được.** Hai bộ "đồ thị" thường chỉ còn một (18/100 so với 1/100). | Là điểm xuất phát. |
| **Bảng nhãn** (`s02-04`) | Mỗi người rút một lần, các bộ sau dùng lại nhãn. | Gặp người mới thì rút số trong 0..9 và ghi "giữ" nếu bằng 0. **Không rút ra được từ trang chiếu:** bước "gặp lại người cũ thì tra bảng" không có. Bảng chỉ có ba hàng, một hàng mỗi người, không có $r=3,4$. | Ba bộ của An cùng nhãn nên trọn người. Sinh viên phải tự suy ra điều này, vì bước tra bảng không hiện. | Quyết định theo người, không theo bộ. Đổi lại bảng lớn theo số người. |
| **Hàm băm $h_\omega$** (`s02-05`) | Thay việc tra bảng bằng việc tính lại một hàm. | Rút $\omega$ một lần; mỗi bộ tính (mã + $\omega$) mod 10. | **Không rút ra được từ trang chiếu**, cả ba ý sau: (a) cột $\omega=3$ cho đúng 0, 7, 4 của bảng nhãn, tức cùng mẫu mà không lưu hàng nào; (b) mỗi hàng đi qua cả mười thùng khi $\omega$ chạy, nên xác suất là 1/10; (c) $\omega$ cố định thì ba bộ của An cùng thùng. Trang chỉ có công thức, bảng ba cột và câu hỏi. | Không cần bộ nhớ theo khóa. Ngẫu nhiên nằm ở lúc chọn hàm, không ở từng bộ. |
| **Mẫu theo khóa, ngưỡng $a$** (`s02-06`, `s02-07`) | Giữ mọi bộ có thùng của khóa nhỏ hơn $a$. | Lấy khóa, băm ra thùng, so với $a$, ghi vào mẫu nếu nhỏ hơn. H5 cho thấy ngoặc dài chứa ngoặc ngắn. | Cùng khóa thì cùng thùng nên trọn khóa; $a$ thùng trên mười cho tỷ lệ $a/10$. **Không rút ra được từ trang chiếu (`s02-06`, `s02-07`):** ký hiệu $b$ và câu "$a$ thùng trên $b$ cho tỷ lệ $a/b$". Tiêu đề ghi "$a/b$" nhưng $b$ không xuất hiện trên trang nào trước `s02-10`. | Tổng quát "bằng 0" (1/10) thành mọi tỷ lệ $a/b$. |

### 1.3. Từng công thức

- **`s02-02`, Mệnh đề 08.6.**
  - Số hạng (1) $\eta^2\mu_2$ là số truy vấn lặp kỳ vọng còn đủ hai lần trong mẫu. Sinh viên khớp được với lá $1/100$ của H4.
  - Số hạng (2) gộp hai nguồn rất khác nhau: $\eta\mu_1$ là truy vấn vốn gõ một lần ("đệ quy"), còn $2\eta(1-\eta)\mu_2$ là cặp bị tách (hai lá $9/100$). **Không rút ra được từ trang chiếu:** chú giải chỉ ghi "(2) một lần", nên sinh viên không thấy rằng chính phần cặp bị tách gây lệch.
  - **Không rút ra được từ trang chiếu:** vế trái là "tỷ lệ lặp đo trên mẫu" (tỷ số hai số đếm kỳ vọng), vế phải $\mu_2/(\mu_1+\mu_2)$ là "tỷ lệ thật"; dòng thay số cũng không có $1/2$ để so.
  - Dạng giữa $\eta\mu_2/(\mu_1+(2-\eta)\mu_2)$ nhận được khi chia tử và mẫu cho $\eta$; trang không nói vậy.
- **`s02-06`, Định nghĩa 08.8.** (1) là thùng của khóa, (2) là số thùng được giữ. Với H5, sinh viên kể được: "bộ nằm trong mẫu khi thùng của người đó nằm dưới ngoặc". Còn thiếu $b$, như đã nêu ở 1.2.
- **`s02-10`, xác suất $a/b$.** Tổng trên $a$ thùng được giữ, mỗi thùng $1/b$; kể được. **Không rút ra được từ trang chiếu:** vì sao mỗi thùng có xác suất $1/b$. Trang không nhắc lại tính đều của họ hàm và không chỉ về bảng $h_\omega$.
- **`s02-11`, $\mathbb E\lvert W_r\rvert=ar/b$.** Cộng $r$ bộ, mỗi bộ có kỳ vọng $a/b$; kể được. **Không rút ra được từ trang chiếu:** (a) công thức vẫn đúng dù ba bộ của An phụ thuộc hoàn toàn nhau (tuyến tính kỳ vọng không cần độc lập); (b) lần chạy ở `s02-08` cho 4, không cho 2,5.
- **`s02-12`.** Trong $0{,}1\cdot10/(10+1{,}9\cdot10)$: $0{,}1=\eta$, $1{,}9=2-\eta$. **Không rút ra được từ trang chiếu:** các con số này ứng với ký hiệu nào, và vì sao khóa (người dùng, thời điểm) đưa bài về đúng giả thiết của Mệnh đề 08.6.

---

## 2. Đối chiếu trình tự tác giả (NT-DSFA-14)

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-11`–`s01-15`) | Đúng quy định: ứng dụng nêu một lần ở mạch 1. | **L1.** Mạch 2 không nhắc lại đích của bài toán: tỷ lệ lặp $1/2$; trọn khóa với xác suất $a/b$; bộ nhớ ngoài mẫu cỡ hằng. `s02-01` mở thẳng bằng lời giải đơn giản. |
| Tính chất, có chứng minh | `s02-01`–`s02-03` | Có tính chất và có ví dụ số. | **L2.** Mệnh đề 08.6 là kết quả chính của bước này, nhưng chứng minh bị chuyển hết sang ghi chú diễn giả (`s02-02`, mục Quyết định). Điều này trái với "có chứng minh nếu có", và trái với bảng "Kết quả chính" ở `storyboard-chung.md` §4, nơi ghi "dòng 'Chứng minh.' trên trang". Hai tệp đang mâu thuẫn. **L3.** `s02-03` chỉ có nửa sau của Nhận xét 08.7 (quyết định theo khóa thì trọn khóa), thiếu nửa đầu (trọn khóa thì thống kê theo khóa đúng). Thiếu nửa đầu thì trang không nói được vì sao trọn khóa lại là tính chất cần có. |
| Ý tưởng | `s02-04`–`s02-06` | Thứ tự hợp lý: bảng nhãn, rồi hàm băm, rồi ngưỡng. | **L4.** Hai tính chất làm nên ý tưởng chưa có trên trang ý tưởng: $h$ cố định thì cùng khóa cùng quyết định; $h(\kappa)$ đều theo phép chọn thì xác suất là $a/b$. Chúng chỉ xuất hiện ở bước đánh giá (`s02-10`). **L5.** Bảng nhãn đóng vai cách giải trực tiếp nhưng chỉ có chi phí bộ nhớ. Thời gian (tra bảng ở mỗi bộ; đưa bảng ra đĩa thì không kịp) không có. |
| Mã giả, rồi chạy tay ngay sau | `s02-07`, `s02-08` ▶ | Đúng vị trí; có hai thủ tục con có tên được gọi lại; fragment theo lượt. | **L6.** Phần đầu vào của listing thiếu $b$ và miền giá trị của $h$. **L7.** Bảng chạy tay không có cột trạng thái $W$, nên không thấy $W$ lớn dần. Bước *trả lời* chỉ báo $\lvert W_5\rvert$, không tính thống kê như listing ghi ("tính trên W"). **L8.** H5 ở `s02-06` đã vẽ kết quả của cả ba ngưỡng $a=1,5,8$ trên đúng dữ liệu $h_3$, trước listing, nên phần chạy tay và việc của sinh viên ("tính $a=1$, $a=8$") bị lộ đáp án. |
| Cài đặt | `s02-09` | Không có mã; đúng quy tắc. | **L9.** "Hạt giống" chưa từng được giới thiệu trên mặt trang. Trang không nối nó với $\omega$. Thiếu điểm dễ sai có trong ghi chú: dùng "<" chứ không "≤" (Bài tập 08.3). |
| Đánh giá | `s02-10`, `s02-11` | Có bất biến, thời gian và cỡ mẫu kỳ vọng. | **L10.** Bất biến thiếu bước *khởi tạo* ($W_0=\varnothing$) và thiếu ý "không xóa bộ cũ", vốn là cách bất biến được giữ. **L11.** Không có bộ nhớ (ngoài mẫu chỉ có tham số của $h$, $a$, $b$). **L12.** Không có tốt nhất, xấu nhất, trung bình: chỉ có kỳ vọng. Thiếu "xấu nhất $\lvert W_r\rvert=r$" và độ lệch của một lần chạy (Ví dụ 08.7). **L13.** Việc của sinh viên ở `s02-11` cần số $3\cdot10^9$ bộ/tháng, nhưng số này không có trên trang. |
| Cải tiến | mạch 3 | Hợp lệ, vì cải tiến được tách thành mạch riêng. | `s02-11` ghi "bước 9 (giới hạn mở mạch 3)" nhưng mặt trang không có giới hạn đó. Phần này chấp nhận được nếu `s03-01` (H6) đảm nhận; nên sửa trường "Mạch / bước" cho khớp. |
| Bài tập cuối mạch | `s02-12` | Đúng vị trí; bài chọn hay vì nối lại Mệnh đề 08.6. | **L14.** Lời giải bỏ qua bước suy luận: khác thời điểm nên khác khóa; khóa băm độc lập nên đúng là lấy mẫu từng bộ với $\eta=1/10$. |

**Ngân sách trang.** Mạch 2 giữ nguyên 13 trang và phần giảng giữ nguyên 72. Mọi đề xuất dưới đây sửa tại chỗ, không thêm trang. Số đếm là ước lượng; người dựng cần đo lại bằng `deck_lint.py`.

---

## 3. Đề xuất theo trang, xếp theo mức ưu tiên

### Ưu tiên 1: để sinh viên kể lại được ý tưởng

**`s02-04`: biến bảng nhãn thành hình so sánh "lưu" và "tính lại" (sửa L5 và nửa đầu của 1.2).**
- **Hình mới H22 `bang-nhan-va-bam-slide.svg`:**
  - Trên cùng là dải năm bộ $r=1..5$ (An, Bình, An, An, Chi), dùng lại cách vẽ của H2.
  - Nửa trái, nhãn "bảng nhãn":
    - bảng ba hàng An 0 giữ, Bình 7 bỏ, Chi 4 bỏ;
    - mũi tên từ bộ $r=3$ và $r=4$ về hàng An, nhãn "tra lại";
    - dưới bảng là dấu "⋮" và nhãn "10⁸ hàng".
  - Nửa phải, nhãn "hàm băm h":
    - một hộp $h$ nhận "An", trả "0" ở cả ba lần;
    - nhãn "không lưu hàng".
  - Phần tô: hàng An và ba mũi tên của An viền đậm.
- **Mặt trang** (trang có hình, trần 30):
  - "Người mới: rút một số trong $\{0..9\}$; giữ khi số là 0."
  - "$10^8$ người × 16 byte: $1{,}6\cdot10^9$ byte, vượt bộ nhớ cỡ hằng."
  - Khẳng định của hình: "$h$(An) = 0, $h$(Bình) = 7, $h$(Chi) = 4: cùng nhãn, không lưu hàng."
  - Bảng chữ cũ chuyển vào hình, nên số đếm khoảng 28–30.

**`s02-05`: thay bảng ba cột bằng bảng đủ mười cột $\omega=0..9$ (sửa L4).**

| Người (mã) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| An (7) | 7 | 8 | 9 | **0** | 1 | 2 | 3 | 4 | 5 | 6 |
| Bình (4) | 4 | 5 | 6 | 7 | 8 | 9 | **0** | 1 | 2 | 3 |
| Chi (1) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | **0** |

- Mỗi số 0 có viền đậm. Đường chéo các số 0 cho thấy mỗi hàng có đúng một số 0 trong mười ô, tức thùng đều theo phép chọn $\omega$.
- Cột $\omega=3$ có nền nhạt và nhãn đầu cột "= bảng nhãn", nối thẳng với `s02-04`.
- Số trong ô không tính vào số đếm. Chỉ thêm một dòng: "Mỗi hàng: đúng một số 0. Cột cố định: ba bộ của An cùng thùng." (khoảng 13 từ). Bù lại bằng cách bỏ phương án nhiễu "$\{3\}$" trong câu hỏi, giữ "$\{0,1,2\}$ hay $\{3,4,5\}$". Số đếm khoảng 40–42; nếu vượt, rút gọn "rút đều một lần trước dòng" thành "rút một lần, trước dòng".
- Bảng này dùng lại được ở `s02-06` (hàng An, tô ba ô $<3$ để giải câu hỏi), ở `s02-10` (chỉ về như ví dụ của giả thiết đều) và ở `s02-11` (xem dưới).

**`s02-06`: đưa $b$ lên trang (sửa phần $b$ của 1.2).**
- Chú giải đổi thành "(1) thùng của khóa · (2) số thùng giữ, trên $b$ thùng".
- Lời giải thêm "$a=3$, $b=10$".
- **Tùy chọn để sửa L8:** vẽ H5 với $\omega=9$ (An 6, Bình 3, Chi 0; cột này có trong bảng của ghi chú) thay cho $\omega=3$.
  - Lợi ích: H5 cho thấy An **bị bỏ trọn** ở $a=1$ và $a=5$, còn phần chạy tay ($\omega=3$) cho thấy An **được giữ trọn**. Hai mặt của "trọn khóa" nằm trên hai dữ liệu, và phần chạy tay không còn bị lộ.
  - Rủi ro: hình lệch với hình `note-thung-va-nguong.svg` của ghi chú, nên cần ghi vào mục 12 của storyboard.

### Ưu tiên 2: đóng câu hỏi của mạch và mở rõ vấn đề

**`s02-01`: nhắc lại đích (sửa L1) bằng nhãn hình, không tốn số đếm.**
- Thêm vào H4 một ô góc "An thật: 1/2".
- Thêm dưới hai lá "một lần" nhãn "trông không lặp" (4 âm tiết).
- Hai nhãn này cho sinh viên biết vì sao "thấy một lần" là hỏng.

**`s02-02`: tách chú giải và ghi tên hai vế (sửa phần 1.3).**
- Chú giải mới: "(1) còn đủ hai lần · (2) gõ một lần · (3) cặp bị tách", với (3) ứng với hai lá $9/100$ của H4.
- Thêm underbrace "tỷ lệ thật" dưới vế phải. Dòng thay số kết bằng $=\tfrac1{29}<\tfrac12$.
- Thay "Trực quan. $\eta\to1$: hết lệch." bằng "Trực quan. $\eta$ nhỏ: cặp gần như luôn bị tách." Câu này nói đúng tình huống $\eta=1/10$; ý $\eta\to1$ chuyển sang ghi chú diễn giả.
- **Về chứng minh (L2):** thêm "Chứng minh. Mỗi truy vấn đóng góp như một cây ở trang trước; cộng kỳ vọng." (khoảng 13 từ). Bù lại bằng cách rút câu giả thiết thành "$\mu_1\ge0$ truy vấn gõ một lần, $\mu_2>0$ gõ hai lần, không quá hai." Câu này đồng thời sửa lệch giả thiết: storyboard ghi "$\mu_1,\mu_2>0$" và "$\eta<1$", còn ghi chú ghi $\mu_1\ge0$ và $0<\eta<1$. Nếu vẫn vượt 40, giữ chứng minh trong ghi chú diễn giả nhưng phải **sửa `storyboard-chung.md` §4** cho khớp.

**`s02-03`: thêm nửa đầu của Nhận xét 08.7 (sửa L3).**
- Dòng 1: "Mẫu trọn khóa: thống kê của mỗi khóa có mặt tính đúng."
- Dòng 2: "Quyết định chỉ theo khóa thì mẫu trọn khóa."
- Rút gọn ô bảng ("tỷ lệ lặp", "số người gõ", "số lần gõ lại", "cặp") để giữ dưới 40.
- Đổi việc của sinh viên thành "Khóa (người dùng, thời điểm) giữ đúng thống kê nào?" để chuẩn bị cho `s02-12`. Việc cũ ("chọn khóa") không còn nghĩa vì bảng đã cho sẵn đáp án.

**`s02-08`: chạy tay có trạng thái và trả lời đúng câu hỏi (sửa L7).**
- Cột mới: `r | trích khóa | h(κ) | so ngưỡng (a = 5) | W sau bước`, với cột cuối $\{1\}$, $\{1\}$, $\{1,3\}$, $\{1,3,4\}$, $\{1,3,4,5\}$; ô số không tính vào số đếm.
- Ba hàng An dùng chung một nền nhạt, để thấy cùng $h$ thì cùng quyết định.
- Lượt 6 (*trả lời*): "*trả lời*: $W_5$ có “đồ thị” hai lần, “đệ quy” một lần; An lặp $1/2$, đúng tỷ lệ thật."
- Câu "$a=1$ cho 3 bộ, $a=8$ cho 5 bộ" chuyển thành việc của sinh viên. Số đếm khoảng 30.
- Đây là chỗ khép câu hỏi "giữ bộ nào để thống kê đúng" bằng chính con số $1/2$ đặt cạnh $1/29$ của `s02-02`.

### Ưu tiên 3: đánh giá đủ ba trường hợp

**`s02-10` (sửa L10).**
- Thêm bước đầu: "*Khởi tạo:* $W_0=\varnothing$."
- Bước 1 đổi thành "*Ghi vào mẫu:* thêm $x_r$ đúng khi $h(\kappa(x_r))<a$; không xóa bộ cũ."
- Bước 2 rút thành "*Trọn khóa:* $h$ cố định: cùng khóa, cùng kết quả so."
- Bước 3 thêm "*Xác suất:* $h(\kappa)$ đều trên $b$ thùng (như mỗi hàng của bảng $h_\omega$)", để sinh viên làm được việc "chỉ bước dùng $h(\kappa)$ đều".
- Số đếm khoảng 50–52, trần 50. Nếu vượt, bỏ dòng "Trực quan." và dùng cụm "như mỗi hàng của bảng $h_\omega$" làm trực quan.

**`s02-11` (sửa L11–L13).**
- Thay bảng ba hàng chi phí, vốn lặp lại listing, bằng một dòng: "Mỗi bộ: 1 phép đọc, 1 phép băm, 1 phép so, tối đa 1 phép ghi, ở mọi trường hợp; ngoài mẫu chỉ lưu hạt giống, $a$, $b$."
- Giữ công thức kỳ vọng và chú giải. Thêm "Tuyến tính kỳ vọng: không cần các bộ độc lập."
- Thêm **một hàng bảng** dưới bảng mười cột của `s02-05`, tức cỡ mẫu trên năm bộ với $a=5$ theo từng $\omega$:

  | $\omega$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | $\lvert W_5\rvert$ | 2 | 1 | 1 | 4 | 3 | 3 | 4 | 4 | 1 | 2 |

  Trung bình là $25/10=2{,}5$, khớp $ar/b$. Không lần chạy nào cho 2,5, vì ba bộ của An đi cùng nhau. Bảng này tính lại từ họ $h_\omega$ của ghi chú; cần ghi vào mục 9 của storyboard.
- Thêm "Xấu nhất: $\lvert W_r\rvert=r$ khi mọi khóa dưới ngưỡng." Đổi dòng "Trực quan." thành "Trực quan. Kỳ vọng 2,5; một lần chạy cho từ 1 đến 4."
- Việc của sinh viên đổi thành "lấy trung bình hàng $\lvert W_5\rvert$ và so với $ar/b$", dùng số có trên trang.
- Số đếm khoảng 40; đo lại.

### Ưu tiên 4: chỉnh nhỏ

- **`s02-00`:** keys thêm "$1/29$ thay $1/2$", để trang tiêu đề nói được vấn đề chứ không chỉ nói lời giải.
- **`s02-07`:** đầu vào đổi thành "dòng bộ; $b$ thùng; $h$ vào $\{0..b-1\}$, chọn trước dòng; ngưỡng $a$."
- **`s02-09`:** dòng 1 đổi thành "Hạt giống của $h$ (vai của $\omega$): rút một lần, dùng chung mọi máy." Thêm dòng 4 "SO-NGƯỠNG dùng '<': '≤' nhận $a+1$ thùng." (nguồn: Bài tập 08.3). Số đếm khoảng 37.
- **`s02-12`:** lời giải đổi thành "Khác thời điểm nên khác khóa; băm độc lập: đúng lấy mẫu từng bộ, $\eta=0{,}1$." Công thức hiển thị viết đủ $\dfrac{\eta\mu_2}{\mu_1+(2-\eta)\mu_2}=\dfrac{0{,}1\cdot10}{10+1{,}9\cdot10}=\dfrac1{29}$. Số đếm khoảng 38.
- **Đồng bộ hai tệp:** bảng "Kết quả chính" ở `storyboard-chung.md` §4 ghi Hệ quả 08.12 có "một dòng 'Chứng minh.'", nhưng mặt trang `s02-11` không có dòng này. Câu "Tuyến tính kỳ vọng…" đề xuất ở trên lấp chỗ đó.

---

## 4. Tóm tắt

**Điểm mạnh:**
- Một bộ dữ liệu năm bộ đi xuyên suốt mạch.
- Chuỗi lấy mẫu từng bộ, bảng nhãn, hàm băm, ngưỡng đúng logic của ghi chú.
- Listing có hàm con có tên, và phần chạy tay đi ngay sau listing.
- Bài tập 08.2 nối lại đúng Mệnh đề 08.6.

**Điểm yếu chính:**
- Trang không ghi con số $1/2$, nên không có gì để so với $1/29$.
- Hai tính chất của hàm băm (cố định cho trọn khóa; đều cho xác suất $a/b$) không có ở bước ý tưởng.
- Mạch không khép câu hỏi của chính nó trên mặt trang.
- Bước đánh giá thiếu bộ nhớ và các trường hợp xấu nhất, độ lệch.
- Chỉ có hai hình; ý tưởng trung tâm (`s02-04`, `s02-05`) chưa có hình nào.

Các sửa đề xuất đều làm tại chỗ, không thêm trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |

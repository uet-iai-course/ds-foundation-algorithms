# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Lấy mẫu theo đơn vị thống kê: mẫu theo khóa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 2, Bài 08 (bản sau vòng sửa thứ hai): "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa"

Mã trang viết tắt: `s02-xx` là `lec08-s02-xx`.

**Kiểm số.** Tôi tính lại mọi số trên mặt trang theo ghi chú và không thấy số sai:
- $0{,}01/(0{,}01+0{,}1+0{,}18)=1/29$; $10^8\cdot16=1{,}6\cdot10^9$ byte.
- Bảng mười cột $h_\omega$ ở `s02-05` khớp từng ô. H5 với $\omega=9$ cho Chi 0, Bình 3, An 6.
- Dãy $W$ ở `s02-08` là $\{1\},\{1\},\{1,3\},\{1,3,4\},\{1,3,4,5\}$.
- Hàng $\lvert W_5\rvert$ theo $\omega$ là $2,1,1,4,3,3,4,4,1,2$ (tổng 25). An có mặt đúng ở $\omega=3..7$.
- $0{,}1\cdot10/(10+19)=1/29$.

---

## 1. Kể lại như sinh viên

*Chỉ dùng tiêu đề, mục "Mặt trang", hình H4 và H5.*

### 1.1. Ý đồ của mạch

"Bài toán là giữ khoảng $1/10$ dòng truy vấn mà tỷ lệ lặp của từng người vẫn đo đúng. Trang đầu mạch cho thấy nếu tung đồng xu riêng cho từng bộ thì hai lần gõ “đồ thị” của An hay bị tách. Mẫu khi đó thấy “đồ thị” một lần, trông như không lặp, và đo ra $1/29$ thay cho $1/2$. Mạch đi từ chỗ lệch đó tới điều kiện "quyết định chỉ nhìn khóa thì mẫu trọn khóa". Sau đó mạch thử bảng nhãn (đúng nhưng quá lớn), rồi thay nó bằng một hàm băm rút một lần trước dòng cùng một ngưỡng $a$. Phần còn lại là thuật toán, chạy tay, các điểm cài đặt, tính đúng, cỡ mẫu và một bài tập về chọn sai khóa."

Bản này kể được nhiều hơn bản trước. Tiêu đề `s02-03` nay mang nửa nhân quả "quyết định chỉ nhìn khóa thì trọn khóa", tiêu đề `s02-04` mang câu nối "hàm băm tính lại nhãn", và lead `s02-00` gói cả mạch trong một câu. Còn một chỗ hụt ở ý đồ:

- **Không rút ra được từ trang chiếu (`s02-04`):** vì sao bảng nhãn bị loại. Trang chỉ ghi "$1{,}6\cdot10^9$ byte, vượt bộ nhớ". Sinh viên có laptop 16 GB sẽ thấy 1,6 GB không đáng ngại. Lý do thật thì không trang nào của mạch 2 nhắc: bài toán chỉ cho bộ nhớ cỡ hằng ngoài mẫu, không có bảng theo khóa, và bảng ra đĩa thì không kịp tra cho mỗi bộ. Con số 16 byte mỗi hàng cũng không có, nên sinh viên không làm được "Việc của sinh viên" (tính cỡ bảng).

### 1.2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Từng bước bằng lời | Vì sao giải (hay không giải) được | Khác cách trước |
|---|---|---|---|---|
| **Lấy mẫu từng bộ** (`s02-01`, `s02-02`) | Mỗi bộ tung một đồng xu riêng. | Bộ đến thì giữ với xác suất 1/10, độc lập với các bộ khác. | **Không giải được.** Hai bộ "đồ thị" bị tách (18/100) thường hơn được giữ đủ (1/100), nên đo ra 1/29 < 1/2. **Kể đủ.** | Điểm xuất phát. |
| **Bảng nhãn** (`s02-04`) | Mỗi người rút một lần; các bộ sau của người đó dùng lại nhãn. | Gặp người mới thì rút một số 0..9, giữ nếu ra 0; người cũ thì tra bảng. Bảng dài thêm một hàng cho mỗi người (ngoặc $10^8$). **Kể được.** | Ba bộ của An cùng nhãn, nên mẫu trọn người. Vì sao vẫn hỏng: **không rút ra được** (xem 1.1). | Quyết định theo người, không theo bộ; đổi lại phải lưu một hàng cho mỗi người. |
| **Họ hàm băm $h_\omega$** (`s02-05`) | Tính lại nhãn bằng một hàm chọn trước, thay cho tra bảng. | Rút $\omega$ đều một lần. Thùng của mỗi người là (mã + $\omega$) mod 10. Mỗi hàng có đúng một số 0, nên xác suất là 1/10. Cột $\omega=3$ trùng bảng nhãn. **Kể được.** | "Cột cố định: An cùng thùng" nay có chữ trên trang. Nhưng bảng xếp theo *người*, không theo *bộ*, nên "An cùng thùng" chưa nói rõ là *ba bộ của An* cùng thùng. | Không lưu gì theo người; ngẫu nhiên chỉ nằm ở lúc chọn hàm. |
| **Mẫu theo khóa, ngưỡng $a$** (`s02-06`–`s02-08`) | Giữ mọi bộ có thùng của khóa nhỏ hơn $a$. | Lấy khóa, băm ra thùng, so với $a$, nhỏ hơn thì ghi vào $W$; $W$ lớn dần theo bảng vết. **Kể được.** | Cùng khóa thì cùng thùng nên trọn khóa; $a$ trên $b$ thùng cho tỷ lệ $a/b$; H5 ($\omega=9$) cho thấy An bị *bỏ trọn*. **Không rút ra được từ trang chiếu (`s02-08`):** vì sao "An lặp 1/2" trong $W_5$. Bảng vết chỉ ghi khóa, không ghi truy vấn, nên không thấy $W_5$ có "đồ thị" hai lần và "đệ quy" một lần. | Tổng quát "giữ khi bằng 0" (1/10) thành mọi tỷ lệ $a/b$; tăng $a$ chỉ thêm khóa. |

Thêm một chỗ ở `s02-08`: cột $h$ hiện *cùng lúc* với ô "giữ/bỏ". Muốn đoán trước khi bấm, sinh viên phải nhớ cột $\omega=3$ của `s02-05` (cách ba trang) hoặc nhớ mã An 7, Bình 4, Chi 1, mà cả hai đều không có trên trang.

### 1.3. Từng công thức

- **`s02-02`, Mệnh đề 08.6.**
  - **Kể được:** (1) mỗi cặp giữ đủ, (2) mỗi truy vấn đơn, (3) mỗi cặp bị tách. Chữ "mỗi" cho thấy đây là tổng theo từng truy vấn. Dòng thay số khớp hai lá "một lần" của H4 và kết bằng "$<\tfrac12$".
  - **Không rút ra được từ trang chiếu:**
    - vì sao bất đẳng thức đúng với *mọi* $\eta<1$, chứ không chỉ $\eta=1/10$;
    - dạng giữa có được bằng cách chia tử và mẫu cho $\eta$;
    - vế phải là "tỷ lệ thật". Điều này chỉ đoán được nhờ $1/2$ của dòng thay số.
- **`s02-05`, $h_\omega(c)=(c+\omega)\bmod10$.** $c$ là mã của người, $\omega$ rút một lần. **Kể được.** Có điều $c$ sẽ đổi nghĩa thành chỉ số thùng ở `s02-10` (xem mục 3, N1).
- **`s02-06`, Định nghĩa 08.8.** (1) là thùng của khóa, (2) là số thùng được giữ trên $b$ thùng; với H5, bộ vào mẫu khi thùng của khóa nằm dưới ngoặc. **Kể được.** Nhãn "ω = 9 cố định" phân biệt được hai cách nhìn: hình thì $\omega$ cố định, khóa chạy; lời giải thì khóa cố định, $\omega$ chạy.
- **`s02-10`, bất biến và xác suất.**
  - **Kể được:** tổng trên $a$ thùng được giữ, mỗi thùng $1/b$; hàng An với ba ô dưới 3 nền nhạt cho $3/10$, ngay trên trang.
  - **Không rút ra được từ trang chiếu:** vì sao $W$ vẫn đúng *sau mỗi bộ*, tức thuật toán không xóa bộ cũ và đây là quy nạp theo $r$. Bước 1 chỉ nói bộ mới được thêm khi nào.
- **`s02-11`, $\mathbb E\lvert W_r\rvert=ar/b$.**
  - **Kể được:**
    - cộng $r$ kỳ vọng $a/b$;
    - trung bình của hàng $\lvert W_5\rvert$ bằng 2,5;
    - có An thì 3–4 bộ, không An thì 1–2, nên không lần chạy nào cho 2,5;
    - xấu nhất là $r$.
  - **Chỉ suy ra được:** ba bộ của An vào hay ra cùng lúc, tức các số hạng *không độc lập*, mà vẫn được cộng kỳ vọng. Sinh viên dễ hỏi "cộng thế có được không?". Trang không nói "không cần độc lập".
- **`s02-12`.** Công thức đủ dạng ký hiệu rồi mới thay số. "Mỗi bộ một khóa" cùng "khóa băm độc lập" ở đề ghép được thành lấy mẫu từng bộ với $\eta=0{,}1$. **Gần đủ.** Thiếu câu so với tỷ lệ thật $1/2$ và bài học "thời điểm tách một người thành nhiều khóa".

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Khôi phục "quyết định chỉ nhìn khóa: mẫu trọn khóa" | `s02-03` | **Đã làm, qua tiêu đề** | Tốt. Sinh viên đọc được chuỗi tiêu đề → dòng 1 → bảng. Nhãn bảng "người gõ" vẫn khó hiểu (xem 5.8). |
| Bỏ cột "Bộ sau"; ba hàng + "⋮" nền xám + ngoặc $10^8$ | `s02-04` | **Đã làm** | Tốt: bảng dài ra theo số người là thấy được. |
| 16 byte mỗi hàng, tra ở mỗi bộ, giới hạn bộ nhớ cỡ hằng | `s02-04` | **Không làm** | Chỗ hụt chính còn lại của ý đồ (1.1). "Vượt bộ nhớ" còn nêu sai lý do (mục 3, N4). |
| "Hàm băm: tính lại nhãn, không lưu hàng" | `s02-04` | **Đã làm, qua tiêu đề** | Đủ. |
| "rút $\omega$ đều, một lần, trước dòng" | `s02-05` | **Một phần** | Thiếu "trước dòng", nhưng lead `s02-00` và đầu vào `s02-07` có ý này. |
| "$\omega$ cố định: mọi bộ của An cùng thùng"; hai kiểu tô | `s02-05` | **Đã làm, rút gọn** | "Cột cố định: An cùng thùng" mất chữ "mọi bộ", tức đúng phần nối với trọn khóa. |
| H5 vẽ với $\omega=9$, nhãn "ω = 9 cố định"; lời giải đọc theo bảng | `s02-06` | **Đã làm** | Rất tốt. Chạy tay không còn bị lộ đáp án, và H5 cho thấy mặt "bỏ trọn" của trọn khóa. |
| Cột "Bộ" có truy vấn | `s02-08` | **Không làm** | "An lặp 1/2" vẫn không kiểm được trên trang. |
| $r$, Khóa đứng sẵn; `td.fragment`; viền nét đứt ba ô $h=0$ của An | `s02-08` | **Đã làm** | Tốt, nhưng $h$ hiện cùng quyết định nên chưa đoán trước được thật sự (1.2). |
| "không xóa bộ cũ" | `s02-10` | **Không làm** (vòng thứ ba) | Bước "bất biến và cách giữ" vẫn thiếu nửa "cách giữ". |
| Hàng An, ba ô dưới 3 nền nhạt, "Trực quan. Ba ô dưới 3 trong mười." | `s02-10` | **Đã làm** | Rất tốt: hợp rời của $a$ biến cố thành ba ô đếm được. |
| Hàng An ✓; cột $\omega=3$ viền đậm; "xấu nhất $r$"; dòng trực quan | `s02-11` | **Đã làm** | Tốt nhất mạch. Nối kỳ vọng với chính họ hàm của mạch. |
| "mọi trường hợp"; "không cần độc lập" | `s02-11` | **Không làm** | Xem 5.5. |
| Bỏ việc "cỡ mẫu sau một tháng" hoặc sửa trường "bước 9" | `s02-11` | **Không làm** | Việc của sinh viên vẫn cần số $3\cdot10^9$, mà số này không có trên trang. |
| Chú giải ba số hạng có "mỗi"; rút dòng giả thiết | `s02-02` | **Đã làm** | Tốt. |
| (3) và $0{,}18$ cùng nền nhạt với hai lá H4 | `s02-02` | **Một phần** | Có ở đặc tả H4 (`storyboard-chung.md` §5), nhưng mục "Mặt trang" của `s02-02` không ghi phần tô này. |
| Đầu vào có $b$, miền $h$, "chọn trước dòng" | `s02-07` | **Đã làm** | Khớp Thuật toán 08.9. |
| "Hạt giống (vai của $\omega$)" | `s02-09` | **Đã làm** | "Hạt giống $\omega$ của $h$ … thay bảng $1{,}6\cdot10^9$ byte" khép được vòng từ `s02-04`. |
| Điểm "<" so với "≤" | `s02-09` | Không làm | Nhỏ: đã có ở Bài tập 08.3 về nhà. |
| Lời giải "băm độc lập: $\eta=a/b$", kết "thay $1/2$" | `s02-12` | **Không làm** | Xem 5.7. |
| Keys có "$1/29$ thay $1/2$" | `s02-00` | **Đã làm** | Đủ. |
| Đồng bộ `storyboard-chung.md` §4 | chung | **Đã làm** | Ba hàng `s02-02`, `s02-10`, `s02-11` đã khớp. |
| Đồng bộ §1 (trang trả lời mạch 2, thêm `s02-08`) | chung | **Không làm** | Vẫn ghi `s02-10`, `s02-11`. |

---

## 3. Chỗ mới phát sinh và chỗ lệch giữa các tệp

- **N1 (`s02-05`, `s02-10`): ký hiệu $c$ hai nghĩa.**
  - Ở `s02-05`, $c$ là mã của người: $h_\omega(c)=(c+\omega)\bmod10$. Ở `s02-10`, $c$ là chỉ số thùng: $\sum_{c=0}^{a-1}\Pr_h[h(\kappa)=c]$. Sinh viên lật lại `s02-05` sẽ đọc tổng thành "cộng theo mã người".
  - Công thức ở `s02-05` cũng lệch chính trường "Quyết định" của trang đó ("viết bằng chữ HTML") và lệch `storyboard-chung.md` §2: "$h_\omega$(tên) = (mã + $\omega$) mod 10 (chữ ngoài KaTeX, NT26)".
- **N2 (`s02-06`): dòng thay số chỉ ghi ở tệp chung.** Bảng "Công thức trung tâm" §4 ghi dòng thay số "$\omega=9$, $a=5$: Chi $0<5$, Bình $3<5$ giữ; An $6\ge5$ bỏ". Mặt trang `s02-06` không có dòng này; ở đó H5 làm thay. Trang đã chạm trần 30, nên chỉ cần ghi rõ ở `s02-06` rằng ngoặc $a=5$ của H5 là dòng thay số, để hai tệp khớp.
- **N3 (`s02-02`): phần tô ghi ở một phía.** Đặc tả H4 hứa "(3) và $0{,}18$ cùng nền nhạt", nhưng mặt trang `s02-02` không có dòng "hình thức" nào. Người dựng làm theo mục 6 sẽ bỏ sót.
- **N4 (`s02-04`): "vượt bộ nhớ" nêu sai lý do.** Theo ghi chú, bảng nhãn bị loại vì số hàng tăng theo số người, trái giới hạn "ngoài mẫu cỡ hằng, không bảng theo khóa" (Định nghĩa 08.4), và bảng ra đĩa thì không kịp tra cho mỗi bộ. Lý do không phải là 1,6 GB quá lớn so với RAM.
- **N5 (`s02-09`): việc của sinh viên ở điểm 3 chưa có đáp rõ.** Đề bài là "nêu phần nào của tính đúng bị mất". Với "Khóa nhiều thành phần: băm cả cặp", băm riêng một thành phần không làm hỏng trọn khóa (mẫu thô hơn vẫn trọn cặp). Cái đổi là đơn vị lấy mẫu và xác suất của từng cặp. Sinh viên sẽ bí.
- **N6 (`s02-01`, nhỏ):** việc "cộng hai lá một lần" có đáp $18/100$ in sẵn ở dòng 2 ngay cạnh.

---

## 4. Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Chỗ lệch còn lại |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-11`–`s01-15`) | Đúng quy định: ứng dụng nêu một lần ở mạch 1. **T1:** mạch 2 nhắc đích $1/2$ nhưng không nhắc giới hạn "ngoài mẫu cỡ hằng" của bài toán, nên bước ý tưởng (`s02-04`) mất lý do (N4). |
| Tính chất, có chứng minh | `s02-01`–`s02-03` | **T2:** chứng minh Mệnh đề 08.6, kết quả chính của bước này, vẫn chỉ ở ghi chú diễn giả: lệch "có chứng minh nếu có". Phần tuyến tính kỳ vọng nay đọc được qua chữ "mỗi"; phần so sánh với tỷ lệ thật thì chưa. Nửa "trọn khóa" của Nhận xét 08.7 nay có ở tiêu đề: đạt. |
| Ý tưởng | `s02-04`–`s02-06` | **T3:** lời giải trực tiếp (bảng nhãn) chưa có đủ "độ phức tạp" để so: thiếu 16 byte mỗi hàng, tra ở mỗi bộ, giới hạn bị vi phạm. **T4:** câu "ba bộ của An cùng thùng" mới ở dạng "An cùng thùng". |
| Mã giả, hàm con có tên, được gọi lại | `s02-07` | Đạt: TRÍCH-KHÓA, SO-NGƯỠNG được gọi; đầu vào đủ. Nhỏ: thiếu nhánh "không thì: bỏ $x_r$", trong khi ghi chú có và bảng vết dùng chữ "bỏ". |
| Chạy tay ngay sau, hiện dần | `s02-08` ▶ | Đúng vị trí, đúng tên bước. **T5:** chưa có truy vấn, nên lượt *trả lời* không kiểm được; $h$ hiện cùng quyết định nên khó đoán trước. Việc "$a=1$, $a=8$" không có chữ trên trang. |
| Cài đặt, không mã | `s02-09` | Đạt, không có mã. N5 ở điểm 3. |
| Đánh giá | `s02-10`, `s02-11` | **T6:** bất biến có khởi tạo nhưng thiếu cách giữ ("không xóa bộ cũ", quy nạp). **T7:** chưa nói thời gian như nhau ở mọi trường hợp; bộ nhớ ngoài mẫu có liệt kê ($h$, $a$, $b$) nhưng không có chữ "cỡ hằng" để khép lại `s02-04`; có xấu nhất ($r$) và trung bình, tốt nhất ($0$) không cần thêm. |
| Cải tiến | mạch 3 | Hợp lệ. **T8:** trường "bước 9 (giới hạn mở mạch 3)" của `s02-11` không ứng với gì trên mặt trang, còn việc "một tháng" thì thiếu dữ liệu. |
| Bài tập cuối mạch | `s02-12` | Đúng vị trí. Lời giải nên khép bằng so sánh với $1/2$. |
| Thuật toán phụ, vòng rút gọn | — | Lấy mẫu từng bộ và bảng nhãn là lời giải đơn giản ở bước tính chất và ý tưởng, không cần listing. Riêng bảng nhãn cần đủ chi phí (T3). |

**Ngân sách trang.** Mọi đề xuất dưới đây sửa tại chỗ: mạch 2 giữ 13 trang, phần giảng giữ 72. Số đếm là ước lượng; cần đo lại bằng `deck_lint.py`.

---

## 5. Đề xuất theo trang

### Ưu tiên 1: để sinh viên tự kể được vì sao và cách chạy

**5.1. `s02-04`: nêu đúng giới hạn bị vi phạm (T1, T3, N4).** Thay dòng cuối bằng hai dòng:
- "$10^8$ người, 16 byte mỗi hàng: $1{,}6\cdot10^9$ byte, tra ở mỗi bộ."
- "**Nhắc lại:** ngoài mẫu, bộ nhớ cỡ hằng." (nhãn "Nhắc lại:" được phép)

Số đếm khoảng 37/40. Ngoặc $10^8$ cạnh bảng và dòng "Nhắc lại" cùng cho thấy: vấn đề không phải 1,6 GB to hay nhỏ, mà là bảng dài theo số người. Sinh viên tự tính được $10^8\cdot16$.

**5.2. `s02-08`: cho sinh viên đoán được và kiểm được (T5).**
- Đổi cột "Khóa" thành cột "Bộ": (**An**, “đồ thị”), (**Bình**, “lọc”), (**An**, “đệ quy”), (**An**, “đồ thị”), (**Chi**, “lọc”). Khóa in đậm là kết quả của *trích khóa*.
- Cho cột $h$ **đứng sẵn** cùng $r$ và "Bộ". Ba ô $h=0$ của An viền nét đứt ngay từ đầu, nên "cùng khóa, cùng thùng" thấy được trước mọi lượt bấm. Mỗi lượt chỉ hiện hai ô "$a=5$" và "$W$ sau bước" (*so ngưỡng*, *ghi vào mẫu*). Sinh viên so $h$ với 5 và đoán, đúng phép quyết định của SO-NGƯỠNG.
- Lượt 6 giữ nguyên. Nay sinh viên tự đọc được $W_5$ gồm hàng 1, 3, 4: “đồ thị” hai lần, “đệ quy” một lần, nên tỷ lệ lặp là $1/2$.
- Số đếm khoảng 36/40, vì cột "Bộ" thêm khoảng 8 từ có chữ. Nếu muốn chữ hóa việc "$a=1$, $a=8$", thêm "$a=1$, $a=8$: $\lvert W_5\rvert$?" (khoảng 3).

**5.3. `s02-10`: đủ "cách giữ" bất biến mà không vượt trần 50 (T6).**
- Bước 1: "*Ghi vào mẫu:* thêm $x_r$ khi so đúng; không xóa bộ cũ." (+4)
- Bù lại:
  - bước 3 rút thành "*Xác suất:* $h(\kappa)$ đều:" (−3), vì chú giải (2) "mỗi thùng $1/b$" đã nói số thùng;
  - chú giải (1) thành "$a$ thùng giữ" (−1).
- Số đếm giữ khoảng 49/50. Sinh viên đọc được chuỗi quy nạp: rỗng lúc đầu; mỗi bước chỉ thêm đúng bộ qua phép so và không xóa gì, nên đẳng thức đúng sau mỗi bộ.

**5.4. `s02-02`: đưa phần so sánh của chứng minh lên trang, không tốn chữ (T2, N3).**
- Trang mới có hai công thức hiển thị; thêm công thức thứ ba (vẫn ≤ 3, không tính vào số đếm), ngay dưới công thức chính:
  $\eta(\mu_1+\mu_2)<\mu_1+(2-\eta)\mu_2\iff0<(1-\eta)(\mu_1+2\mu_2)$.
- Sinh viên thấy vì sao lệch ở *mọi* $\eta<1$, và vì sao hết lệch khi $\eta\to1$. Phần tuyến tính kỳ vọng đã có qua chữ "mỗi" của chú giải. Dòng chia cho $\eta$ để ở ghi chú diễn giả.
- Thêm dòng hình thức: "số hạng (3) và $0{,}18$ nền nhạt, cùng nền với hai lá 'một lần' của H4", để khớp đặc tả H4.

### Ưu tiên 2: chữ trên trang khớp ý và khớp ký hiệu

**5.5. `s02-05`: sửa N1 và T4.**
- Viết công thức họ hàm bằng chữ HTML như `storyboard-chung.md` §2: "h<sub>ω</sub>(tên) = (mã + ω) mod 10; rút ω đều, một lần, trước dòng." Bỏ $c$, để `s02-10` dùng $c$ cho thùng mà không đụng nghĩa.
- Đổi "Cột cố định: An cùng thùng." thành "ω cố định: ba bộ của An cùng thùng."
- Số đếm khoảng 34/40.

**5.6. `s02-11`: cho sinh viên lý do được cộng kỳ vọng; khép trường bước (T7, T8).**
- Chú giải: "$ar/b$: cộng $r$ kỳ vọng $a/b$, không cần độc lập; xấu nhất $r$" (+4). Hàng ✓ của An ngay dưới cho thấy ba bộ phụ thuộc hoàn toàn mà trung bình vẫn là 2,5.
- Bù: dòng trực quan rút thành "**Trực quan.** Có An: 3–4 bộ; không: 1–2." (−3), vì 2,5 đã ở dòng thay số.
- Số đếm khoảng 39/40.
- Bỏ việc "cỡ mẫu sau một tháng" khỏi "Việc của sinh viên" và xóa "bước 9" khỏi trường "Mạch / bước", vì `s03-01` (H6) làm phép tính đó. Nếu muốn giữ, phải có số $3\cdot10^9$ trên trang; trang không còn chỗ.

**5.7. `s02-12`: khép bài tập về đích của mạch.**
- "**Lời giải:** mỗi bộ một khóa, băm độc lập: đúng là lấy mẫu từng bộ, $\eta=a/b=0{,}1$:", rồi công thức như hiện nay.
- Thêm một dòng sau công thức: "Thay $1/2$: thời điểm tách một người thành nhiều khóa."
- Số đếm khoảng 40/40. Nếu vượt, bỏ "đúng là".

### Ưu tiên 3: trực quan hóa và chỉnh nhỏ

**5.8. `s02-03`: thêm một cây đối chứng với H4 (tùy chọn, không thêm trang).** Mạch hiện chỉ có hai hình.
- Đề xuất hình H22 `cay-theo-khoa-slide.svg`: cây *một* tầng cùng kiểu vẽ với H4.
  - Gốc "An: ba bộ".
  - Hai nhánh "giữ 1/10" và "bỏ 9/10".
  - Hai lá "hai lần: 1/10" và "vắng: 9/10".
  - Ô chú thích nét đứt ở chỗ H4 có hai lá "một lần", nhãn "không lá một lần".
- Khẳng định của hình là dòng 1 hiện có. Cây trực tiếp cho thấy quyết định theo khóa xóa đúng nhánh gây lệch của `s02-01`.
- Trang thành trang có hình (trần 30, đang 30). Để có chỗ, rút dòng 1 thành "Khóa có mặt thì đủ bộ: thống kê đúng." (−2) và đổi ô "người gõ" thành "số người gõ" (+1).
- Cần cập nhật bảng hình ở `storyboard-chung.md` §5 (22 trang có hình; mạch 2 ba hình).

**5.9. Chỉnh nhỏ.**
- **`s02-07`:** thêm dòng "không thì: bỏ xᵣ ▷ so ngưỡng" vào listing (10 dòng, ≤ 14), để chữ "bỏ" của bảng vết có chỗ trong mã giả.
- **`s02-09`:** điểm 3 nêu hệ quả: "Khóa nhiều thành phần: băm cả cặp; băm một phần là đổi đơn vị mẫu." (khoảng 37). Hoặc đổi "Việc của sinh viên" của điểm này thành "nêu khóa mà mẫu thực sự trọn".
- **`s02-01`:** đổi việc của sinh viên thành "đọc trên cây vì sao hai lá 'một lần' trông không lặp", vì phép cộng đã có đáp ở dòng 2.
- **`s02-06`:** ghi ở trường "Hình" rằng ngoặc $a=5$ của H5 là dòng thay số của Định nghĩa 08.8 (N2).
- **Đồng bộ `storyboard-chung.md`:**
  - §1: trang trả lời mạch 2 thêm `s02-08` (lượt 6);
  - §2: nếu giữ $c$ thì sửa cho khớp, nhưng tôi khuyên theo 5.5;
  - §5: thêm H22 nếu nhận 5.8.

---

## 6. Tóm tắt

**Bản sửa đã tốt lên ở:**
- H5 vẽ lại với $\omega=9$ (hết lộ đáp án);
- nửa nhân quả của Nhận xét 08.7 lên tiêu đề `s02-03`;
- hàng An trên `s02-10` và `s02-11`;
- đầu vào đủ ở listing;
- "hạt giống $\omega$ … thay bảng $1{,}6\cdot10^9$ byte" khép vòng từ `s02-04`;
- bảng công thức trung tâm ở tệp chung đã khớp.

**Còn phải sửa trước hết:**
1. `s02-04` vẫn chưa nêu giới hạn "ngoài mẫu cỡ hằng" và 16 byte mỗi hàng; "vượt bộ nhớ" còn nêu sai lý do.
2. `s02-08` thiếu truy vấn, nên câu khép "An lặp 1/2" không kiểm được; nên để $h$ đứng sẵn cho sinh viên đoán.
3. `s02-10` vẫn thiếu "không xóa bộ cũ", đến nay là vòng thứ ba.
4. Chứng minh Mệnh đề 08.6 chưa có phần so sánh trên trang. Sửa được bằng một công thức hiển thị, không tốn chữ.
5. Ký hiệu $c$ hai nghĩa (`s02-05`, `s02-10`), lệch quyết định của chính trang và tệp chung.

Phần Kể lại vẫn còn bốn chỗ "không rút ra được" (`s02-04`, `s02-08`, `s02-02`, `s02-10`), nên hai tiêu chí đầu và "Liên kết ví dụ–toán" chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

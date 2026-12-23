# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `1985b98` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 1 "Mở đầu", Bài 08, bản sau chỉnh sửa (`lec08-s01-01` … `s01-15`)

Trong báo cáo, mã trang viết tắt `s01-xx`, tức `lec08-s01-xx`. Số đếm trích từ storyboard; mọi đề xuất cần đo lại bằng `deck_lint.py`.

---

## 1. Kể lại như sinh viên

*Tôi là sinh viên học phần này lần đầu. Tôi chỉ đọc mục "Mặt trang" và các hình H1, H2, H3.*

### 1.1 Ý đồ của phần này

Dữ liệu đến thành một dòng rất lớn, cỡ 3,5 TB mỗi ngày (nhãn H1). Mỗi bản ghi chỉ đọc được một lần, nên phải chọn trước một "trạng thái" vài từ để giữ lại, và chỉ trả lời từ trạng thái đó. Phần này bắt đầu bằng ba câu hỏi trên dòng cảm biến: số lớn nhất, trung bình, trung bình 24 số cuối. Cả ba đều trả lời đúng với vài số. Từ đó phần này dựng khuôn "khởi tạo, cập nhật, trả lời" và cách đếm chi phí. Sau đó nó đặt hai bài toán: lấy mẫu sao cho đo đúng tỷ lệ lặp của từng người dùng, và lọc thư với 8 bit cho mỗi địa chỉ. Cuối cùng là các hệ thống thật dùng chúng.

**Không rút ra được từ trang chiếu (`s01-10` → `s01-11`):** vì sao hai bài toán cuối không giải được bằng vài số như ba câu hỏi cảm biến. `s01-10` kết thúc bằng bảng ba câu hỏi, sai số đều 0, rồi `s01-11` chuyển sang bài toán mới mà không có câu hay hàng nào nối hai trang. Tôi đoán được là "khó hơn", nhưng không biết khó ở đâu: không biết trước truy vấn nào sẽ lặp lại, và danh sách $S$ không thu nhỏ được mà không sai.

### 1.2 Các phương pháp, thuật toán

**a) Trạng thái do câu hỏi quyết định (`s01-06`)**
- *Ý tưởng:* mỗi câu hỏi cần giữ một phần riêng của lịch sử.
- *Kể lại:* câu hỏi số lớn nhất giữ $M$, câu hỏi trung bình giữ tổng và số đếm, câu hỏi trung bình 24 số cuối giữ 24 số. Hàng cuối cho thấy nếu chỉ giữ $M$, $T$, $r$ thì câu hỏi "số thứ ba" không còn câu trả lời. Phần này tôi kể lại được.
- *Chỗ hở nhỏ:* tôi không hiểu vì sao ô "24 số cuối" cũng ra $27/8$. Tôi phải tự nghĩ ra rằng mới có 8 số. Ký hiệu $r$ xuất hiện ở đây mà chưa được giải thích.

**b) Mô hình dòng một lượt (`s01-07`, H1)**
- *Ý tưởng:* chỉ giữ một trạng thái nhỏ trong bộ nhớ làm việc; phần tử mới cùng trạng thái cũ đi qua "cập nhật"; "trả lời" chỉ đọc trạng thái.
- *Kể lại:* trên H1, dải dòng chạy tràn khung còn hộp trạng thái rất nhỏ ("vài từ"). Kho lưu trữ có bản sao, nhưng mũi tên từ kho sang "trả lời" bị gạch. Tôi kể lại được, và thấy được vì sao cách này giải quyết vấn đề dòng quá lớn.
- *Khác các bài trước:* dữ liệu không đọc lại được (nhãn "không đọc lại"). H1 không có bước "khởi tạo", nên tôi chỉ nối được hai trong ba thủ tục của `s01-08` với hình.

**c) GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`)**
- *Ý tưởng:* so số mới với $M$ và giữ số lớn hơn. Ba thủ tục này là khuôn chung của bài (dòng đầu `s01-08`, đã thêm).
- *Từng bước:* đầu tiên $M$ là âm vô cùng. Mỗi số đến thì so với $M$, lớn hơn thì thay. Khi có truy vấn thì trả $M$. Trên bảng vết, $M$ đổi ở $r=1,2,4$; sau 8 số, $M=7$ và tám số đo đã bỏ.
- *Vì sao đúng:* dòng "Bất biến" nói sau mỗi số, $M$ là số lớn nhất đã qua, và giữ được vì mỗi lượt chỉ so số mới với $M$. Tôi kể lại được trọn vẹn.
- *Chỗ hở nhỏ:* bảng vết không có bước *khởi tạo* ($M=-\infty$, $T=0$). Tôi phải tự đọc nó từ listing.

**d) Trung bình chạy song song (`s01-09`):** cộng dồn vào $T$, khi được hỏi trả $T/r$. Tôi kể lại được.

**e) Chi phí (`s01-10`)**
- Tôi kể được bộ nhớ: 1 từ, 2 từ, và "24 ô; tổng, vị trí, đếm".
- **Không rút ra được từ trang chiếu (`s01-10`):**
  - Định nghĩa chi phí có những đại lượng nào. Trang yêu cầu tôi "đếm bốn đại lượng cho câu hỏi tổng mọi số", nhưng bảng chỉ có ba cột (bộ nhớ, phép, sai số). Không có "lượt đọc", không có yêu cầu "không tăng theo $r$".
  - "4 phép" của hàng 24 số cuối là những phép nào.

**f) Lấy mẫu từng bộ (`s01-02`, `s01-12`):** giữ mỗi bản ghi độc lập với xác suất 1/10. Câu hỏi ở `s01-12` nói rõ "giữ từng bộ với 1/10", nên tôi nối được với công thức ở `s01-02`. *Vì sao hỏng:* mẫu có $r=1,3$ mà thiếu $r=4$ thì tỷ lệ lặp của An thành 0, vì "đồ thị" chỉ còn một lần. Tôi kể lại được.

**g) Bài toán 1: lấy mẫu theo đơn vị thống kê (`s01-11`, H2, `s01-12`)**
- Kể lại được: khóa là người dùng; mỗi bộ phải giữ hay bỏ ngay khi đến; ngoài mẫu chỉ có bộ nhớ cỡ hằng. Tỷ lệ $a/b$ ứng với "chỉ lưu 1/10" của hình.
- **Không rút ra được từ trang chiếu (`s01-11`, `s01-12`):**
  - Nhãn "trọn khóa: đủ ba bộ" chỉ nói một vế. Vế "hoặc không bộ nào của An" không có trên trang. Tôi có thể hiểu nhầm là mẫu phải luôn chứa An.
  - Tiêu đề `s01-12` là "đầu ra đúng trên năm bộ", nhưng trang chỉ cho một mẫu **sai**. Một mẫu đúng trông thế nào thì không trang nào cho thấy.

**h) Bài toán 2: lọc thành viên (`s01-13`, H3, `s01-14`)**
- Kể lại được: 1 GB là $8\cdot10^9$ bit, chia cho $10^9$ địa chỉ thì được 8 bit mỗi địa chỉ, trong khi một địa chỉ cần 160 bit. Thư được "cho qua" thì mới phải tra đĩa. Theo `s01-14`, cho qua nhầm chỉ làm tra đĩa thừa, còn loại nhầm thì mất thư. Từ "cho qua càng ít $y\notin S$ càng tốt" tôi hiểu rằng chỉ được sai một kiểu.
- *Chỗ hở nhỏ:*
  - Trang không nói $S$ là **danh sách địa chỉ được phép nhận thư** (`s01-13`).
  - $S=\{25,159,585\}$ là số chứ không phải địa chỉ, và trang không nói đây là địa chỉ đã thay bằng số (`s01-14`).
  - Bảng không nói kiểu sai nào được phép, kiểu nào bị cấm. Tôi phải tự suy ra (`s01-14`).

**i) Ứng dụng (`s01-15`)**
- Kể lại được: OpenTelemetry lấy mẫu theo mã vết, giữ hay bỏ cả vết. Cassandra và RocksDB giữ một bộ lọc cho mỗi tệp; bộ lọc báo khóa vắng thì không đọc tệp.
- **Không rút ra được từ trang chiếu (`s01-15`):**
  - "Mẫu cỡ cố định" (Dropwizard) là bài toán gì. Trước đó chỉ có hai bài toán, đây là bài toán thứ ba chưa được định nghĩa.
  - "Vết" ở đây là gì. Tôi vừa gặp "vết chạy" ở `s01-09`, nên dễ hiểu nhầm.
  - Vì sao quyết định theo mã vết lại quan trọng, tức mọi máy cùng quyết định giống nhau. Đây chính là vai "trọn khóa" trong hệ thống thật, nhưng trang không nói ra.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hở |
|---|---|---|
| $\frac{\mu_2}{10\mu_1+19\mu_2}<\frac{\mu_2}{\mu_1+\mu_2}$ (`s01-02`) | $\mu_1$, $\mu_2$ đếm số truy vấn gõ một lần và hai lần. Vế (2) là tỷ lệ lặp, tức phần truy vấn được gõ lại. Vế (1) là tỷ số đo trên mẫu 1/10. Thay số cho $1/29<1/2$: mẫu đo thấp hơn thật. | Hệ số 10 và 19 từ đâu ra thì không rút ra được, nhưng chấp nhận được vì đây là phần nhắc lại và mạch 2 sẽ chứng minh. "Kỳ vọng tuyến tính" là cách nói lạ. |
| Bất biến $M=\max\{x_1,\ldots,x_r\}$ (`s01-09`) | $M$ luôn là số lớn nhất đã qua. Bất biến giữ được vì mỗi lượt so số mới với $M$. Tôi kiểm được trên từng hàng. | Không có. |
| $T/r=27/8$ (`s01-06`, `s01-09`) | Tổng chia cho số phần tử đã đến. | Chưa nói $r$ là gì ở `s01-06`. |
| "24 ô; tổng, vị trí, đếm", 4 phép (`s01-10`) | 24 ô chứa 24 số, cộng ba từ phụ. | "4 phép": **không rút ra được**. |
| "mỗi khóa có mặt với $a/b$" (`s01-11`) | Mỗi người dùng vào mẫu với cùng xác suất, ở ví dụ là 1/10 (nhãn H2). | Vì sao viết $a/b$ mà không viết một số: không rút ra được, nhưng chấp nhận được vì mạch 2 giải thích. |
| 8 bit mỗi địa chỉ (`s01-13`) | $8\cdot10^9$ bit chia cho $10^9$ địa chỉ, so với 160 bit cần để lưu một địa chỉ. | Không có. |

**Những chỗ cần sửa trước hết:**
1. Câu nối "vì sao hai bài toán cần trạng thái khác" (`s01-10`).
2. Bốn đại lượng chi phí (`s01-10`).
3. Vế "hoặc vắng hẳn" của trọn khóa, và một mẫu đúng (`s01-11`, `s01-12`).
4. Dropwizard và từ "vết" (`s01-15`).

---

## 2. Đối chiếu với nhận xét lần trước

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s01-02` | Gắn nhãn hai vế, thêm dòng thay số | **Đã làm** | Tốt. Dùng nhãn (1), (2) kèm `.formula-legend` gọn hơn `\text{}` trong `\underbrace`. Tỷ lệ lặp có nghĩa ngay ở lần đầu xuất hiện. |
| `s01-02` | "Nhắc lại (Ví dụ 01.4):" | Chưa làm | Nhẹ. Việc của sinh viên "tính lại $1/29$" nay thành chép số, vì $1/29$ đã in trên trang (xem đề xuất ở mục 4). |
| `s01-05` | Tách nhãn "Mô hình:" và "Câu hỏi:" | **Đã làm** | Tốt. |
| `s01-06` | Dòng quy mô 3,5 TB | Chuyển sang nhãn H1 | Hợp lý: con số đứng cạnh dải dòng tràn khung nên nói được nhiều hơn. |
| `s01-06` | Hàng đối chứng "số thứ ba" | **Đã làm** | Tốt. Ý "câu hỏi không tính được từ trạng thái thì không có câu trả lời" đã hiện trên trang. |
| `s01-06` | Thêm "(mới 8 số)" vào ô $27/8$ | Chưa làm | Còn hở nhỏ. |
| `s01-06`, `s01-14` | Giải quyết mâu thuẫn giữa "điền trước khi xem" và quy định không fragment | **Chưa giải quyết** | Storyboard chung §2 vẫn chỉ cho fragment ở `s01-12`, còn hai trang này vẫn giao "điền cột … trước khi xem". |
| `s01-07` | Dòng tràn mép, nhãn "3,5 TB/ngày", "vài từ", hộp trạng thái nhỏ | **Đã làm** | Tốt, đây là cải tiến trực quan lớn nhất của bản này. Nhưng H1 nay có 8 phần tử có nhãn ("bộ nhớ làm việc" ở mục 5 cộng 7 nhãn ở `s01-07`), vượt trần 7. |
| `s01-07` | Định nghĩa 08.1 thành ba dòng nêu vai từng thành phần; "M, T, r" trong hộp | Chưa làm | Chấp nhận được, vì H1 đã cho thấy vai của cập nhật và trả lời. Riêng bước khởi tạo không có trên hình. |
| `s01-08` | Dòng ý tưởng và câu "khuôn chung" | **Đã làm** | Tốt: một câu nêu cả ý tưởng lẫn vai khuôn. Ý "ứng với ba hộp của hình trước" chưa có. |
| `s01-09` | Nêu cách giữ bất biến | **Đã làm** | Tốt. |
| `s01-09` | Tô cột "đến rồi đi" và cột "trạng thái"; ngoặc "8 số: không giữ" và "3 từ: giữ" | Một phần | Có câu "tám số đo đã bỏ" nhưng chưa có hình thức trực quan nào cho ý đó. |
| `s01-10` | Thêm lượt đọc, "không tăng theo $r$" | **Chưa làm** | Vẫn ba trên bốn đại lượng, trong khi Mục đích và Việc của sinh viên đều nói "bốn". |
| `s01-10` | "24 ô; tổng, vị trí, đếm" | **Đã làm** | Tốt. |
| `s01-10` | Hàng "?" cho hai bài toán (câu nối) | **Chưa làm** | Đây là chỗ hở lớn nhất còn lại của mạch. |
| `s01-10` | Dòng tốt nhất và xấu nhất (số phép gán) | Chưa làm | Không bắt buộc với vòng rút gọn; có thể đưa vào ghi chú diễn giả. |
| `s01-11` | Ba nhãn H2: khóa, trọn khóa, 1/10 | **Đã làm** | Tốt, định nghĩa đã gắn vào hình. Nhưng chưa gộp trục "r = 1 … 5", nên H2 có 11 phần tử có nhãn, vượt trần 7. Nhãn "trọn khóa" chỉ nói một vế. |
| `s01-11` | Thay "không bảng theo khóa" | **Đã làm** | Tốt ("ngoài mẫu, bộ nhớ cỡ hằng"). |
| `s01-12` | Câu hỏi nêu "giữ từng bộ với 1/10" | **Đã làm** | Tốt, đã nối với `s01-02`. |
| `s01-12` | Cột "Mẫu đúng" | Chưa làm | Tiêu đề hứa "đầu ra đúng" nhưng trang không cho thấy. |
| `s01-13` | Nhãn $10^9$, $8\cdot10^9$ bit, 160 bit; "(địa chỉ)" | **Đã làm** | Tốt, căn cứ của 8 bit đã kể lại được. Nhưng H3 nay có 8 phần tử có nhãn. |
| `s01-14` | Cột "Nếu trả sai" | **Đã làm** | Tốt. Cột chưa ghi kiểu sai nào được phép, kiểu nào bị cấm. |
| `s01-15` | Làm lại cột, bỏ máy tìm kiếm, bỏ $s$ | **Đã làm** | Tốt. Còn ba chỗ: Dropwizard vẫn gắn nhãn "mẫu cỡ cố định" như một bài toán; từ "vết"; ý "mọi máy cùng quyết định". |
| `s01-15` | Ghi ngoại lệ trình tự và bài tập cuối mạch vào Quyết định | Chưa làm | Quyết định chỉ ghi "một bảng cho hai bài toán". |

**Tóm lại:** phần chữ quanh công thức và hình đã sửa tốt (`s01-02`, `s01-07`, `s01-08`, `s01-11`, `s01-13`, `s01-15`). Các đề xuất ở `s01-10`, tức câu nối và bốn đại lượng, chưa được làm, nên ý đồ của mạch vẫn đứt đúng ở chỗ cũ.

---

## 3. Kiểm trình tự NT-DSFA-14

| Đoạn | Trình tự hiện có | Chỗ lệch | Mức |
|---|---|---|---|
| Khung NT11 | `s01-01` đến `s01-05` | Đạt. | — |
| Thuật toán phụ GIÁ-TRỊ-LỚN-NHẤT (vòng rút gọn) | bài toán và ví dụ `s01-06` → mô hình `s01-07` → ý tưởng và mã giả `s01-08` → chạy tay `s01-09` → chi phí `s01-10` | (1) Ý tưởng, mã giả có hàm con có tên và được gọi lại, chạy tay ngay sau, hiện dần: đạt. (2) Chạy tay **thiếu bước *khởi tạo***: 9 fragment chỉ gồm 8 lượt *cập nhật* và 1 lượt *trả lời*, nên KHỞI-TẠO có tên trong listing mà không được "gọi" trên vết. (3) Đánh giá: bộ nhớ và thời gian có; lượt đọc và "không tăng theo $r$" thiếu, dù Mục đích nói bốn đại lượng. Tốt nhất và xấu nhất không bắt buộc với vòng rút gọn. | vừa |
| Chuyển sang hai bài toán | `s01-10` → `s01-11` | **Thiếu bước nối**: không có tính chất hay câu nào cho thấy cách làm cũ (trạng thái cỡ hằng, đúng tuyệt đối) không áp dụng được. | cao |
| Bài toán 1 (lấy mẫu) | bài toán `s01-11` → ví dụ `s01-12` → *(bài toán 2 chen vào)* → ứng dụng `s01-15` → tính chất ở mạch 2 | (1) Ứng dụng của bài toán 1 đứng sau bài toán 2. Lần trước đã chấp nhận vì một bảng chung giúp so sánh, nhưng **chưa ghi vào Quyết định**. (2) Câu hỏi ở `s01-12` là một tính chất (lấy mẫu từng bộ hỏng), tức nội dung bước 4, đặt sớm. Chấp nhận được vì đây là câu hỏi của mạch và nối thẳng với $1/29$ ở `s01-02`. (3) Ví dụ chưa cho thấy đầu ra đúng. | vừa |
| Bài toán 2 (lọc) | bài toán `s01-13` → ví dụ `s01-14` → ứng dụng `s01-15` → tính chất ở mạch 4 | Đúng thứ tự. | — |
| Ứng dụng một lần cho mỗi bài toán | OpenTelemetry (bài toán 1); Cassandra, RocksDB (bài toán 2); Dropwizard | Dropwizard là ứng dụng của **biến thể** mẫu cỡ cố định (Định nghĩa 08.15, mạch 3). Ghi chú §1.4 nói rõ yêu cầu này "không thuộc Định nghĩa 08.4". Trên trang, nó hiện như một bài toán thứ ba chưa định nghĩa. Nên gắn nhãn là biến thể (đề xuất ở mục 4). | vừa |
| Bài tập cuối mạch | không có | Lệch. Bài tập 08.1 chỉ có ở dòng bài tập về nhà. Chấp nhận được với mạch mở đầu, vì `s01-12` đóng vai luyện tập, nhưng cần ghi thành ngoại lệ trong Quyết định của `s01-15`. | thấp |

---

## 4. Đề xuất theo trang

### Ưu tiên 1: để sinh viên tự kể lại được

**`s01-10`: biến trang thành câu nối sang hai bài toán.** Trang đang ở 40/40 nên phải bù chữ:
- **Cắt chữ trong ô:** đổi tiêu đề cột thành "Phép mỗi phần tử" và ô chỉ ghi số ($1$, $2$, $4$). Ô chỉ có số không tính, nên bớt khoảng 5 từ.
- **Thêm cột "Lượt đọc"**, các ô ghi $1$ (thêm 2 từ ở tiêu đề cột). Như vậy đủ bốn đại lượng, và việc "đếm bốn đại lượng cho tổng mọi số" làm được.
- **Thêm một hàng để dấu hỏi:** `tỷ lệ lặp; lọc thư | ? | ? | 1 | ?` (thêm khoảng 5 từ). Hàng này cho thấy ngay rằng hai câu hỏi của bài chưa có trạng thái nào trả lời. `s06` có thể dùng lại hàng này khi đã điền.
- **Rút dòng "Mô hình:"** còn "bộ nhớ đếm từ máy (machine word); thời gian đếm phép" (bớt 1–2 từ).
- **Đổi tiêu đề**, phần không tính vào số đếm, thành khẳng định: "Chi phí: ba câu hỏi cảm biến chỉ cần vài từ". Chữ "vài từ" lặp lại nhãn H1; hàng "?" ngay dưới tạo tương phản.
- "Không tăng theo $r$" và nghĩa của 4 phép (trừ số cũ, cộng số mới, ghi đè, tăng vị trí) để ở ghi chú diễn giả.

**`s01-11`: nói đủ hai vế của trọn khóa.** Trang đang ở 30/30:
- Đổi Đầu ra thành "**Đầu ra:** mỗi khóa đủ mọi bộ hoặc vắng, có mặt với $a/b$" (thêm 2 từ). Nhãn H2 "trọn khóa: đủ ba bộ" vẫn mang thuật ngữ.
- Bù bằng cách rút dòng Mô hình thành "**Mô hình:** một lượt; ngoài mẫu, vài từ" (bớt 2 từ, lặp lại nhãn H1).
- Gộp năm nhãn "r = 1" … "r = 5" thành một trục "r = 1 … 5". H2 khi đó còn đúng 7 phần tử có nhãn: trục, "cùng truy vấn", "giữ hay bỏ?", "An: 1/2", "khóa: người dùng", "trọn khóa: đủ ba bộ", "chỉ lưu 1/10".

**`s01-12`: cho thấy một mẫu đúng.** Trang đang ở 39/40. Đổi dòng "Lời giải:" thành "**Lời giải:** $0$; “đồ thị” chỉ còn một lần. Mẫu đúng: đủ $r=1,3,4$ hoặc không có An." (thêm khoảng 7 từ). Bù bằng cách:
- rút câu hỏi còn "**Câu hỏi:** giữ từng bộ với $1/10$ cho $r=1,3$, thiếu $r=4$. Tỷ lệ lặp của An?" (bớt khoảng 5 từ; ba phương án đọc miệng hoặc để ở ghi chú diễn giả);
- bỏ hàng "Bình, Chi", vì câu hỏi không dùng (bớt 2 từ).

Kết quả: trang trả đúng lời tiêu đề hứa, và vế "hoặc vắng" của trọn khóa có ví dụ cụ thể.

**`s01-15`: ba sửa trong bảng.** Trang đang ở 40/40:
- **Hàng OpenTelemetry:** ô khóa ghi "mã vết (trace) của yêu cầu"; ô quyết định ghi "giữ hay bỏ cả vết, mọi máy như nhau". Sinh viên nối được "cả vết" với trọn khóa, và hết nhầm với "vết chạy" của `s01-09`.
- **Hàng Dropwizard:** ô bài toán ghi "biến thể: mẫu cỡ cố định (Mục 3)", ô khóa ghi "mỗi số đo". Cách khác là bỏ hàng này khỏi mặt trang và chuyển sang ghi chú diễn giả, để đúng "mỗi bài toán một ứng dụng". Tôi khuyến nghị giữ hàng với nhãn "biến thể", vì nó báo trước mạch 3 và cho thấy đơn vị thống kê thay đổi theo câu hỏi.
- **Bù chữ:** ô Cassandra rút còn "khóa của tệp" và "vắng: bỏ qua tệp".
- **Quyết định:** ghi thêm hai ngoại lệ trình tự: ứng dụng của bài toán 1 đặt sau bài toán 2 vì cần một bảng so sánh, và mạch mở đầu không có bài tập cuối mạch (Bài tập 08.1 ở `s06-06`).

**`s01-06` và `s01-14`: giải quyết mâu thuẫn với việc của sinh viên.** Có hai cách:
- (a) Xin tác giả cho NT-DSFA-16 c áp dụng fragment cho cả `s01-06` (cột "Sau 8 số") và `s01-14` (cột "Đầu ra đúng"), rồi sửa §2 của storyboard chung.
- (b) Đổi việc của sinh viên thành "đoán trước khi giảng viên đọc cột".

Tôi khuyến nghị (a): đây là hai trang duy nhất của mạch mà việc của sinh viên dựa vào việc che rồi hiện, và NT-DSFA-16 c đã cho phép fragment ở mạch mở đầu.

### Ưu tiên 2: để trực quan và chặt hơn

**`s01-06`.**
- Ô $27/8$ của hàng 24 số cuối ghi "$27/8$ (mới 8 số)" (thêm 2 từ).
- Dòng đầu thêm "; $r$: số đã đến" (thêm 3 từ). Trang lên khoảng 35/40.

**`s01-07` (H1).** Gộp "trạng thái" và "vài từ" thành một nhãn "trạng thái: vài từ" (5 âm tiết). H1 về lại 7 phần tử có nhãn.

**`s01-09`.**
- Thêm **fragment 0 *khởi tạo***: dòng "Song song: …" đổi thành "*khởi tạo*: $M=-\infty$, $T=0$; song song $T\leftarrow T+x_r$" và hiện ở lượt đầu. Không thêm hàng, nên giữ trần 8 hàng; KHỞI-TẠO được "gọi" trên vết.
- Ở lượt *trả lời*, thêm một lớp phủ (chỉ thêm, đúng quy ước fragment):
  - ngoặc trên cột $x_r$, nền xám, nhãn "8 số: đã bỏ";
  - ngoặc trên cột $M$, $T$, viền đậm, nhãn "trạng thái: 3 từ" (tính cả $r$).

  Đây là hình ảnh trực quan nhất cho câu "trạng thái thay cho lịch sử".

**`s01-13` (H3).**
- Gộp "bộ nhớ: 1 GB" và "8·10⁹ bit" thành một nhãn "1 GB = 8·10⁹ bit". H3 về lại 7 phần tử có nhãn.
- Đầu vào đổi thành "danh sách cho phép $S$, $m$ khóa (địa chỉ); dòng truy vấn $y$" (thêm khoảng 2 từ, lên 28/30).

**`s01-14`.**
- Ô cột "Nếu trả sai" ghi "tra đĩa thừa: được" và "mất thư: cấm" (thêm 2 từ).
- Dòng dữ kiện thêm "(địa chỉ thay bằng số)" (thêm 4 từ, lên khoảng 36/40).

Sai một phía khi đó hiện ngay trên bảng và nối lại luận đề ở bìa.

**`s01-02`.**
- Đổi việc của sinh viên, vì $1/29$ đã in trên trang: "tính tỷ số trên mẫu khi $\mu_1=0$, $\mu_2=10$". Đáp số là $1/19$ so với 1: dù mọi truy vấn đều lặp, mẫu vẫn đo ra rất thấp.
- Nit: "kỳ vọng tuyến tính" nên đổi thành "kỳ vọng của tổng bằng tổng kỳ vọng" nếu còn chỗ, hoặc "tuyến tính của kỳ vọng".

---

## 5. Ngân sách trang và đồng bộ với storyboard chung

- **Không đề xuất thêm trang.** Mạch 1 vẫn 15 trang, phần giảng vẫn 72 trang (trần NT-DSFA-16). Mỗi đề xuất thêm chữ đã kèm chỗ bù ở cùng trang. `s01-10`, `s01-11`, `s01-12`, `s01-15` đang sát trần, cần đo lại sau khi sửa.
- **Chỗ lệch giữa storyboard chung và mặt trang:**
  - §0 mục 7 vẫn ghi "máy tìm kiếm của MMDS §4.2.1" trong bảng ứng dụng, trong khi `s01-15` đã bỏ hàng này.
  - §3 ghi "từ máy | `s01-08`", nhưng mặt trang `s01-08` không còn từ này; tiếng Anh "machine word" nay ở `s01-10`.
  - §3 ghi "dòng Ký hiệu ở `s01-02` nêu điều này" (về $B$ là số thùng ở Bài 01 và mảng bit ở bài này), nhưng mặt trang chỉ có "$b$ số thùng". Nên thêm "(Bài 01: $B$)" hoặc sửa câu ở §3.
  - §2 "Fragment ngoài trang ▶" phải sửa nếu chọn cách (a) ở mục 4.
  - Số phần tử có nhãn của H1, H2, H3 trong bảng hình ở §5 cần cập nhật sau khi gộp nhãn.

---

## 6. Chấm điểm

Lý do không có tiêu chí nào đạt 9:
- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** dưới 9 vì mục Kể lại còn các chỗ "không rút ra được": câu nối ở `s01-10` sang `s01-11`, bốn đại lượng chi phí ở `s01-10`, vế "hoặc vắng" của trọn khóa và mẫu đúng ở `s01-11`/`s01-12`, Dropwizard và "vết" ở `s01-15`.
- **Liên kết ví dụ–toán** dưới 9 vì ý 3 còn hở ở "4 phép" của `s01-10`.

So với lần trước, điểm tăng ở mọi tiêu chí nhờ các sửa ở `s01-02`, `s01-07`, `s01-08`, `s01-09`, `s01-11`, `s01-13`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

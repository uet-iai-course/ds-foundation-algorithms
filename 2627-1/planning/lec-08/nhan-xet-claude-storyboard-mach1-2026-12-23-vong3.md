# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 1 "Mở đầu", Bài 08, bản sau chỉnh sửa (vòng 3)

Báo cáo viết tắt mã trang `lec08-s01-xx` thành `s01-xx`. Số đếm lấy từ storyboard. Mọi số đếm ước lượng trong đề xuất cần đo lại bằng `deck_lint.py`.

---

## 1. Kể lại như sinh viên

*Tôi là sinh viên học phần này lần đầu. Tôi chỉ đọc mục "Mặt trang" và các hình H1, H2, H3.*

### 1.1 Ý đồ của phần này

Dữ liệu đến thành một dòng quá lớn để lưu, cỡ 3,5 TB mỗi ngày (H1). Mỗi phần tử chỉ đọc được một lần, nên trước khi dòng bắt đầu phải chọn một "trạng thái" vài từ, và chỉ trả lời từ trạng thái đó.

Phần này bắt đầu từ ba câu hỏi trên dòng cảm biến. Mỗi câu chỉ cần giữ vài số mà vẫn trả lời đúng tuyệt đối. Từ đó phần này dựng khuôn khởi tạo, cập nhật, trả lời và đếm chi phí theo bốn cột. Hàng "?" ở `s01-10` cho thấy hai yêu cầu của bài, đo tỷ lệ lặp và lọc thư, chưa có trạng thái cỡ hằng. Sau đó phần này phát biểu hai bài toán, cho ví dụ đầu ra đúng và nêu các hệ thống thật dùng chúng.

Vì sao hai bài toán không làm được bằng vài số? Tôi ghép được câu trả lời từ hai trang sau. Ở H2, bộ $r=1$ phải giữ hay bỏ trước khi biết $r=4$ lặp lại. Ở H3, mỗi địa chỉ chỉ có 8 bit trong khi lưu một địa chỉ cần 160 bit. Riêng `s01-10` thì chỉ khẳng định "thì không" ở tiêu đề, không nói vì sao. Tôi kể lại được, nhưng phải tự ghép.

### 1.2 Các phương pháp, thuật toán

**a) Trạng thái do câu hỏi quyết định (`s01-06`)**
- *Ý tưởng:* mỗi câu hỏi giữ đúng phần lịch sử nó cần.
- *Kể lại:* câu hỏi số lớn nhất giữ $M$. Câu hỏi trung bình giữ tổng $T$ và số đếm. Câu hỏi trung bình 24 số cuối giữ 24 số. Nếu chỉ giữ $M$, $T$, $r$ thì câu hỏi "số thứ ba" không còn câu trả lời (ô viền đậm). Bốn lượt bấm cho tôi tự điền trước. Phần này tôi kể lại được.
- *Chỗ hở nhỏ:*
  - Tôi không hiểu vì sao ô "24 số cuối" cũng ra $27/8$. Tôi phải tự nhận ra rằng mới có 8 số.
  - $r$ chưa được giải thích.
  - Tôi dễ cãi rằng số thứ ba vẫn còn trong 24 số cuối. Hàng này có ghi "chỉ $M$, $T$, $r$", nhưng chỉ ai đọc kỹ mới thấy.

**b) Mô hình dòng một lượt (`s01-07`, H1)**
- *Ý tưởng:* phần tử mới cùng trạng thái cũ đi qua "cập nhật". "Trả lời" chỉ đọc trạng thái. Kho lưu trữ không được đọc lại.
- *Kể lại:* dải dòng tràn mép khung, còn hộp trạng thái thì nhỏ và có nhãn "vài từ". Mũi tên từ kho sang "trả lời" bị gạch. Tôi giải thích được vì sao đọc lại kho thì không còn là thuật toán một lượt.
- *Chỗ hở nhỏ:* Định nghĩa 08.1 và H1 đều không có **trạng thái ban đầu**. Tôi chỉ gặp nó khi `s01-08` viết KHỞI-TẠO.

**c) GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`)**
- *Ý tưởng:* so số mới với $M$, giữ số lớn hơn. Ba thủ tục là khuôn chung của bài.
- *Từng bước:* lượt đầu hiện *khởi tạo*: $M$ là âm vô cùng, $T=0$. Mỗi lượt sau hiện một hàng: số mới so với $M$, lớn hơn thì thay. Ô đổi có viền đậm ở $r=1,2,4$. Lượt cuối hiện *trả lời*: $M=7$, trung bình $3{,}375$. Cột $x_r$ chuyển nền xám (đã bỏ), cột $M$, $T$ có viền đậm.
- *Vì sao đúng:* theo dòng "Bất biến", sau mỗi số $M$ là số lớn nhất đã qua. Bất biến giữ được vì mỗi lượt so số mới với $M$.
- Tôi kể lại trọn vẹn, có cả bước khởi tạo, và thấy được "trạng thái thay cho lịch sử".

**d) Trung bình chạy song song (`s01-09`):** cộng dồn vào $T$, khi được hỏi thì trả $T/r$. Tôi kể lại được.

**e) Chi phí (`s01-10`)**
- Kể lại được: bốn đại lượng là bốn cột (bộ nhớ, phép mỗi phần tử, lượt đọc, sai số). Tôi đếm được cho câu hỏi "tổng mọi số" là 1, 1, 1, 0. Hàng "tỷ lệ lặp, lọc thư" có dấu "?" ở ba cột, nhưng lượt đọc vẫn là 1. Tôi hiểu rằng giới hạn một lượt không đổi, còn bộ nhớ và sai số thì chưa biết.
- **Không rút ra được từ trang chiếu (`s01-10`):**
  - Ô "$24+3$": ba từ thêm là gì. Bản trước ghi "tổng, vị trí, đếm", bản này đã mất.
  - "4 phép" của hàng 24 số cuối là những phép nào.
  - Mỗi đại lượng phải thỏa yêu cầu gì, ví dụ "không tăng theo $r$".

**f) Lấy mẫu từng bộ (`s01-02`, `s01-12`):** giữ mỗi bản ghi độc lập với xác suất $1/10$. Nó hỏng vì có thể giữ $r=1$, $r=3$ mà bỏ $r=4$; khi đó tỷ lệ lặp của An thành $0$.
- **Không rút ra được từ trang chiếu (`s01-12`):** trên trang này không thấy bộ $r=1$ và $r=4$ cùng là "đồ thị". Bảng chỉ ghi "$r=1,3,4$". Tôi phải nhớ lại H2 ở trang trước. Nếu không nhớ, tôi đoán $1/2$ hoặc $1/3$.

**g) Bài toán 1: lấy mẫu theo đơn vị thống kê (`s01-11`, H2, `s01-12`)**
- Kể lại được:
  - khóa là người dùng;
  - mỗi bộ phải giữ hay bỏ ngay khi đến;
  - đầu ra là mỗi khóa có đủ mọi bộ hoặc vắng hẳn (dòng "Đầu ra" và nhãn "trọn khóa: ba hoặc không");
  - dòng "Lời giải" ở `s01-12` cho thấy hai mẫu đúng.
- *Chỗ hở nhỏ:* "có mặt với $a/b$" là xác suất hay là tỷ lệ số khóa? Tôi đoán là xác suất nhờ nhãn "chỉ lưu 1/10". $a$ đứng riêng thì chưa có nghĩa. Chấp nhận được, vì mạch 2 sẽ giải thích.

**h) Bài toán 2: lọc thành viên (`s01-13`, H3, `s01-14`)**
- Kể lại được:
  - $8\cdot10^9$ bit chia cho $10^9$ địa chỉ là 8 bit mỗi địa chỉ, trong khi một địa chỉ cần 160 bit;
  - chỉ thư được cho qua mới tra đĩa;
  - cho qua nhầm thì "tra đĩa: được", loại nhầm thì "mất thư: cấm". Đây là sai một phía, khớp luận đề ở bìa.
- *Chỗ hở nhỏ:*
  - $S$ là danh sách **cho phép** hay danh sách chặn? Tôi chỉ suy ra gián tiếp từ "mất thư: cấm" (`s01-13`).
  - $S=\{25,159,585\}$ là số, không phải địa chỉ (`s01-14`).
  - Tôi không tự thấy tỷ lệ 20 : 1 của hai cột chính là 160 : 8.

**i) Ứng dụng (`s01-15`)**
- Kể lại được: OpenTelemetry giữ hay bỏ cả vết theo mã vết, như nhau trên mọi máy.
- **Không rút ra được từ trang chiếu (`s01-15`):**
  - "Mẫu đúng $s$ bộ" (Dropwizard) là bài toán gì, và $s$ là gì. Trước đó chỉ có hai bài toán.
  - "Khóa tệp" và "vắng: bỏ tệp": tôi đọc thành "khóa (lock) tệp" và "xóa tệp".
  - "Như nhau mọi máy" chính là trọn khóa trong hệ thống thật, nhưng trang không nói ra. "Vết" vẫn dễ nhầm với "vết chạy" ở `s01-09`.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hở |
|---|---|---|
| $\frac{\mu_2}{10\mu_1+19\mu_2}<\frac{\mu_2}{\mu_1+\mu_2}$ (`s01-02`) | $\mu_1$, $\mu_2$ đếm số truy vấn gõ một lần và hai lần. Vế (2) là tỷ lệ lặp thật, vế (1) là tỷ số đo trên mẫu $1/10$. Thay số: $1/29<1/2$, mẫu đo thấp hơn thật. | Hệ số 10 và 19 từ đâu ra thì không biết. Chấp nhận được, vì đây là phần nhắc lại Bài 01. |
| Bất biến $M=\max\{x_1,\ldots,x_r\}$ (`s01-09`) | $M$ luôn là số lớn nhất đã qua. Bất biến giữ được vì mỗi lượt chỉ so số mới với $M$. Tôi kiểm được trên từng hàng. | Không có. |
| $T/r=27/8$ (`s01-06`, `s01-09`) | Tổng chia cho số phần tử đã đến. | $r$ chưa được giải thích ở `s01-06`. |
| Bảng chi phí $1,2,24+3$; $1,2,4$ (`s01-10`) | Bộ nhớ là số từ của trạng thái, phép là việc cho mỗi số đến. | "$+3$" và "$4$": **không rút ra được**. |
| "có mặt với $a/b$" (`s01-11`) | Mỗi người dùng vào mẫu với cùng một tỷ lệ, ở ví dụ là $1/10$. | Phải đoán đây là xác suất. |
| 8 bit mỗi địa chỉ (`s01-13`) | $8\cdot10^9$ bit chia cho $10^9$ địa chỉ, so với 160 bit để lưu một địa chỉ. | Không có. |

**Những chỗ cần sửa trước hết:**
1. Bảng ứng dụng `s01-15`: Dropwizard và $s$; "bỏ tệp"; ý trọn khóa của "như nhau mọi máy".
2. Ô "$24+3$" của `s01-10`. Bản trước đã sửa đúng, bản này làm mất.
3. Nội dung ba bộ của An phải nằm ngay trên `s01-12`.

---

## 2. Đối chiếu với nhận xét lần trước

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s01-10` | Hàng "?" làm câu nối sang hai bài toán | **Đã làm** | Tốt. Tiêu đề mới "Ba câu hỏi đủ trạng thái cỡ hằng; hai bài toán sau thì không" còn tốt hơn đề xuất. Chỗ đứt lớn nhất của vòng trước đã nối. |
| `s01-10` | Cột "Lượt đọc", ô chỉ ghi số | **Đã làm** | Tốt. Đủ bốn đại lượng, việc "đếm cho tổng mọi số" làm được. |
| `s01-10` | Giữ "24 ô; tổng, vị trí, đếm" | **Lùi lại** | Ô thành "$24+3$" để lấy chỗ, nên nghĩa của $+3$ mất. |
| `s01-10` | Rút dòng "Mô hình:" | Chưa làm | Không cần nữa, trang còn 36/40. |
| `s01-11` | Đầu ra đủ hai vế; "vài từ"; gộp trục $r$; nhãn H2 "ba hoặc không" | **Đã làm** | Tốt. H2 còn đúng 7 nhãn, trọn khóa có đủ hai vế. |
| `s01-12` | Dòng "Lời giải" có mẫu đúng; bỏ hàng Bình, Chi | **Đã làm** | Tốt, trang đã trả lời đúng tiêu đề. Ý "“đồ thị” chỉ còn một lần" chưa có, và nội dung các bộ không có trên trang. |
| `s01-15` | OpenTelemetry: "cả vết, mọi máy như nhau" | **Đã làm** một phần | Có ý "mọi máy", nhưng chưa nối với trọn khóa. "Vết" chưa có nghĩa. |
| `s01-15` | Dropwizard gắn nhãn biến thể (hoặc bỏ) | **Chưa làm** | Ô ghi "mẫu đúng $s$ bộ": vẫn là bài toán thứ ba chưa định nghĩa, và $s$ quay lại dù vòng trước đã bỏ. |
| `s01-15` | Cassandra: "khóa của tệp", "vắng: bỏ qua tệp" | **Làm lệch** | "Khóa tệp", "bỏ tệp" còn dễ đọc sai hơn bản cũ. |
| `s01-15` | Ghi ngoại lệ trình tự vào Quyết định | Chưa làm | — |
| `s01-06`, `s01-14` | Giải quyết mâu thuẫn "điền trước khi xem" (cách a: fragment) | **Đã làm** ở storyboard mạch | Tốt: `s01-06` bốn lượt, `s01-14` ba lượt, ô then chốt có viền đậm. Nhưng storyboard chung §0 mục 5 và §2 vẫn ghi "Không trang nào khác dùng fragment". |
| `s01-06` | "(mới 8 số)", "$r$: số đã đến" | Chưa làm | Còn hở nhỏ. |
| `s01-07` | Gộp "trạng thái: vài từ" (H1 về 7 nhãn) | Đã làm ở §5 | Trường "Hình" của `s01-07` vẫn liệt kê hai nhãn riêng. Hai chỗ chưa khớp. |
| `s01-09` | Fragment 0 *khởi tạo*; lớp phủ cột bỏ, cột giữ | **Đã làm** | Tốt, KHỞI-TẠO đã được "gọi" trên vết. Lớp phủ không có chữ riêng; dòng *trả lời* mang chữ "tám số đã bỏ" nhưng không có chữ cho cột giữ (xem mục 4). |
| `s01-13` | Gộp "1 GB = 8·10⁹ bit"; "danh sách cho phép" | Gộp nhãn đã làm ở §5; "cho phép" chưa | Trường "Hình" của `s01-13` vẫn ghi hai nhãn riêng. |
| `s01-14` | "được" và "cấm" trong cột sai | **Đã làm** | Tốt, sai một phía nay hiện ngay trên bảng. "(địa chỉ thay bằng số)" chưa có. |
| `s01-02` | Đổi việc của sinh viên sang $\mu_1=0$, $\mu_2=10$ | **Đã làm** | Đúng: $10/190=1/19$ so với $1$. |
| `s01-02` | Thay "kỳ vọng tuyến tính" | Bỏ hẳn dòng | Chấp nhận được, nhưng Mục đích vẫn ghi "nhắc ba kết quả (… kỳ vọng của tổng)" trong khi mặt trang chỉ còn hai. |
| Chung §0, §3 | Bỏ "máy tìm kiếm" khỏi bảng ứng dụng; "từ máy" ở `s01-10`; ghi chú về $B$ | **Đã làm** | Tốt. |

**Tóm lại:** chỗ yếu chính của vòng trước, câu nối và bốn đại lượng ở `s01-10`, đã được sửa tốt. Hai trang có việc "điền trước" nay có fragment, nên sinh viên đoán được thật. Phần còn lại tập trung ở bảng ứng dụng `s01-15`. Ngoài ra có một chỗ lùi lại ở `s01-10` và vài trường "Hình" chưa đồng bộ với §5.

---

## 3. Kiểm trình tự NT-DSFA-14

| Đoạn | Trình tự hiện có | Chỗ lệch | Mức |
|---|---|---|---|
| Khung NT11 | `s01-01` đến `s01-05` | Đạt. | — |
| Thuật toán phụ GIÁ-TRỊ-LỚN-NHẤT (vòng rút gọn) | bài toán và ví dụ `s01-06` → mô hình `s01-07` → ý tưởng và mã giả `s01-08` → chạy tay `s01-09` (bất biến và cách giữ) → chi phí `s01-10` | Đạt đủ: hàm con có tên, được gọi lại, chạy tay ngay sau mã giả, có lượt *khởi tạo*. Bất biến nằm ở trang chạy tay thay vì trang đánh giá; chấp nhận được với vòng rút gọn. Không cần trang cài đặt hay tốt nhất, xấu nhất. | — |
| Chuyển sang hai bài toán | `s01-10` → `s01-11` | Đã có cầu nối (tiêu đề và hàng "?"). Lý do nằm ở hai trang sau. | thấp |
| Bài toán 1 | bài toán `s01-11` → ví dụ `s01-12` → *(bài toán 2 chen vào)* → ứng dụng `s01-15` | (1) Ứng dụng của bài toán 1 đứng sau bài toán 2, trong khi ghi chú đặt OpenTelemetry ngay sau Định nghĩa 08.4. Một bảng chung có lý do (so khóa với tập $S$), nhưng **vẫn chưa ghi ngoại lệ vào Quyết định**. (2) Câu hỏi ở `s01-12` (lấy mẫu từng bộ hỏng) đúng là Diễn giải của Ví dụ 08.3 trong ghi chú, nên không lệch. | vừa |
| Bài toán 2 | bài toán `s01-13` → ví dụ `s01-14` → ứng dụng `s01-15` | Đúng thứ tự. | — |
| Ứng dụng một lần cho mỗi bài toán | OpenTelemetry (bài toán 1), Cassandra và RocksDB (bài toán 2), **Dropwizard** | Dropwizard là ứng dụng của yêu cầu "đúng $s$ bộ". Ghi chú §1.4 nói rõ yêu cầu này không thuộc Định nghĩa 08.4. Trong storyboard nó là cải tiến 2 (Định nghĩa 08.15, mạch 3), mà cải tiến đi vòng rút gọn nên không cần bước ứng dụng. Trên trang, nó hiện thành bài toán thứ ba có ứng dụng riêng. | vừa |
| Bài tập cuối mạch | không có | Bài tập 08.1 (trạng thái của phương sai, ghi chú §1.4) là bài tập tự nhiên cho thuật toán phụ, nhưng chỉ nằm ở dòng bài tập về nhà. Chưa ghi ngoại lệ. | thấp |

---

## 4. Đề xuất theo trang

### Ưu tiên 1: để sinh viên tự kể lại được

**`s01-15`: làm lại bảng, bỏ hàng Dropwizard khỏi mặt trang.**
- Bỏ hàng Dropwizard và chuyển câu về `UniformReservoir` sang ghi chú diễn giả của trang này, như một biến thể sẽ học ở mạch 3. Lý do: cải tiến không cần bước ứng dụng, đúng quy định "mỗi bài toán một ứng dụng", và gỡ được $s$ chưa định nghĩa.
- Bảng mới `Hệ thống | Bài toán | Khóa hay tập $S$ | Quyết định`:
  - OpenTelemetry | lấy mẫu | mã vết (trace) của một yêu cầu | cả vết hoặc không, mọi máy như nhau
  - Cassandra, RocksDB | lọc | các khóa trong một tệp | vắng: không đọc tệp
- Ước khoảng 39/40.
- "Cả vết hoặc không" lặp đúng chữ "ba hoặc không" của H2, nên sinh viên tự nhận ra trọn khóa. "Không đọc tệp" hết nhầm với xóa tệp. "Của một yêu cầu" phân biệt với "vết chạy".
- Việc của sinh viên ("xếp hệ thống vào bài toán, chỉ khóa hay $S$") đang có sẵn đáp án trên bảng. Nên cho hai cột giữa hiện theo lượt (`td.fragment`, mỗi lượt một hàng), như `s01-06` và `s01-14`. Việc này cần điều phối viên cho phép theo NT-DSFA-16 c.
- **Quyết định:** ghi hai ngoại lệ. Ứng dụng của bài toán 1 đặt sau bài toán 2 để có một bảng so sánh. Mạch mở đầu không có bài tập cuối mạch; Bài tập 08.1 ở `s06-06`.

**`s01-10`: lấy lại nghĩa của "$+3$".**
- Ô bộ nhớ của hàng 24 số cuối ghi "24 số; tổng, vị trí, đếm", thêm khoảng 4 từ, thành khoảng 40/40.
- Nếu `deck_lint.py` báo 41, đổi nhãn hàng "tỷ lệ lặp, lọc thư" thành "hai bài toán".
- "4 phép" (trừ số cũ, cộng số mới, ghi đè, tăng vị trí) để ở ghi chú diễn giả.
- Đổi việc của sinh viên thành "vì sao ô Bộ nhớ của hàng cuối không thể là vài từ?". Việc "tổng mọi số" chỉ lặp lại hàng trung bình, còn việc mới hướng sinh viên sang `s01-11`, `s01-13`. Mặt trang không tốn thêm chữ.
- Tô hàng "?" bằng nền nhạt và viền đậm. Mắt sinh viên dừng đúng ở hàng làm cầu nối.

**`s01-12`: đưa ba bộ của An lên trang, dạng ✓/✗.**
- Bảng `Mẫu | r=1 “đồ thị” | r=3 “đệ quy” | r=4 “đồ thị” | Tỷ lệ lặp | Đúng?`:
  - đủ ba | ✓ | ✓ | ✓ | $1/2$ | ✓
  - thiếu một | ✓ | ✓ | ✗ | ? | ✗
  - vắng An | ✗ | ✗ | ✗ | — | ✓
- Câu hỏi: "**Câu hỏi:** hàng giữa: giữ từng bộ với $1/10$. Tỷ lệ lặp?"
- Lời giải (fragment): "**Lời giải:** $0$: “đồ thị” chỉ còn một lần." Có thể cho cột "Đúng?" hiện cùng lượt với lời giải.
- Ước khoảng 40. Ký hiệu ✓/✗ và ô chỉ có số không tính. Nếu vượt, đổi "vắng An" thành "vắng".
- Kết quả: hai đầu ra đúng và một đầu ra sai nằm cạnh nhau. Sinh viên thấy ngay hai cột "đồ thị" bị tách. Tiêu đề nên đổi thành "Ví dụ: mẫu đúng có đủ ba bộ của An hoặc không bộ nào".

### Ưu tiên 2: để trực quan và chặt hơn

**`s01-09`.**
- Dòng *trả lời* đổi thành "*trả lời*: $M=7$, $T/r=3{,}375$; giữ $M$, $T$, $r$; bỏ tám số." Thêm 3 từ, khoảng 33/40.
- Lớp phủ khi đó có chữ cho cả hai phần: cột xám là "bỏ", cột viền đậm là "giữ". Đúng quy ước §2 "kèm nhãn chữ, không chỉ màu".

**`s01-07`.**
- Định nghĩa đổi thành "… trạng thái ban đầu, phép cập nhật, phép trả lời". Thêm 2 từ, 29/30. KHỞI-TẠO ở `s01-08` khi đó có chỗ dựa.
- Sửa trường "Hình" cho khớp §5: một nhãn "trạng thái: vài từ".

**`s01-06`.**
- Ô $27/8$ của hàng 24 số cuối ghi "$27/8$ (mới 8 số)".
- Dòng đầu thêm "; $r$: số đã đến".
- Tổng khoảng 36/40.
- Ghi chú diễn giả nói thêm rằng 24 số cuối vẫn còn số thứ ba cho tới $r=26$. Đó là lý do hàng cuối ghi "chỉ $M$, $T$, $r$".

**`s01-13`.**
- Đầu vào đổi thành "danh sách cho phép $S$ gồm $m$ khóa (địa chỉ); …". Thêm 2 từ, 28/30.
- Sửa trường "Hình" theo §5: một nhãn "1 GB = 8·10⁹ bit".
- Việc của sinh viên đang lộ đáp án ở tiêu đề "8 bit". Đổi thành: "vì sao hai cột lệch 20 : 1?". Đáp án: $10^9\cdot160$ bit là 20 GB, tức 160 : 8. Sinh viên tự nối hình với hai con số.

**`s01-14`.** Dòng dữ kiện thêm "(địa chỉ thay bằng số)". Thêm 4 từ, khoảng 34/40.

**`s01-02`.** Sửa Mục đích còn hai kết quả nhắc lại (Ví dụ 01.4, hàm băm). "Kỳ vọng của tổng" để nhắc ở `s02-02`, nơi dùng nó.

---

## 5. Ngân sách trang và đồng bộ với storyboard chung

- **Không đề xuất thêm trang.** Mạch 1 vẫn 15 trang, phần giảng vẫn 72. Mọi đề xuất thêm chữ đã kèm ước lượng trong trần của chính trang đó. Bỏ hàng Dropwizard còn giải phóng chữ cho `s01-15`.
- **Chỗ lệch cần sửa:**
  - Storyboard chung §0 mục 5 và §2 ("Fragment ngoài trang ▶") vẫn chỉ có `s01-12`, `s06-04`. Cần thêm `s01-06`, `s01-14`, và `s01-15` nếu nhận đề xuất ở mục 4.
  - Trường "Hình" của `s01-07` (H1) và `s01-13` (H3) còn liệt kê nhãn trước khi gộp, chưa khớp bảng hình §5.
  - Bảng ứng dụng ở §0 mục 7 còn ghi Dropwizard. Cần sửa nếu hàng này chuyển xuống ghi chú diễn giả.
  - Mục đích `s01-10` ghi "ba câu hỏi của `s01-06`", trong khi `s01-06` nay có bốn hàng, nên sửa thành "ba câu hỏi đầu".

---

## 6. Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** chưa được 9: mục Kể lại còn chỗ "không rút ra được" ở `s01-15` (bài toán "đúng $s$ bộ", "bỏ tệp"), ở `s01-10` ("$+3$", "4 phép") và ở `s01-12` (phải lật lại H2).
- **Liên kết ví dụ–toán** chưa được 9: ý 3 còn hở ở bảng chi phí `s01-10`.
- Tăng so với lần trước nhờ câu nối ở `s01-10`, trọn khóa đủ hai vế, mẫu đúng ở `s01-12`, lượt *khởi tạo* trên vết và fragment cho các việc "điền trước".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 9 |

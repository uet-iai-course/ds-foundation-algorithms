# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Hàm Combine và trạng thái gộp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Hàm Combine và trạng thái gộp", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 3 "Hàm Combine và trạng thái gộp" (bản sau chỉnh sửa, `lec02-s03-00` … `s03-09`)

Mã trang bên dưới viết gọn là `s03-xx`. Số đếm chữ là ước lượng bằng tay theo quy ước ở mục 2 của `storyboard-chung.md`. Tôi chưa chạy `chk-sb-dem.py`.

---

## 1. Kể lại như sinh viên

*Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến.*

### 1.1 Ý đồ của mạch

Ở mạch trước, đếm từ gửi một cặp (từ, 1) cho mỗi lần một từ xuất hiện. Máy 1 vì thế gửi (mèo, 1) hai lần. Mạch này cho tác vụ Map gộp trước các cặp cùng khóa (hàm Combine), nên hai văn bản chỉ gửi 4 cặp thay cho 5 mà đầu ra vẫn như cũ. Nửa sau chỉ ra rằng Combine không dùng tùy tiện được: nếu mỗi tác vụ gửi trung bình cục bộ thì Reduce ra 6 thay cho 5. Cách sửa là gửi cặp (tổng, số lượng) và chỉ chia ở bước cuối.

Kể được ý đồ, với hai chỗ hổng:
- **"Trạng thái gộp", khái niệm chung trong tên mạch và trong keys của `s03-00`, là gì:** không rút ra được từ trang chiếu (`s03-00`, `s03-07`). Mặt trang chỉ có một trường hợp riêng: "$(s,c)$ là trạng thái gộp: tổng, số phần tử."
- Lead của `s03-00` ("…; trung bình cục bộ thì sai") cho biết trước đáp án câu hỏi của mạch ở `s03-06`. Đọc lead xong, tôi biết ngay (A) sai.

### 1.2 Các phương pháp, thuật toán

**(a) Hàm Combine, thủ tục CHẠY-MAP-CÓ-COMBINE (`s03-01` … `s03-05`)**
- *Ý tưởng:* gộp các cặp cùng khóa ngay trong tác vụ Map, trước khi gửi.
- *Từng bước:*
  - chạy Map như cũ;
  - với mỗi khóa, gom các giá trị của khóa đó *trong tác vụ này*;
  - gọi COMBINE một lần cho mỗi khóa (với đếm từ, COMBINE là REDUCE-CỘNG);
  - nối các cặp COMBINE phát rồi gửi đi.

  Trên hai văn bản: tác vụ 1 gửi (mèo,2) (chó,1); tác vụ 2 không gộp được gì; Reduce vẫn nhận chó: [1,1] từ hai tác vụ; 5 cặp còn 4.
- *Vì sao giải được:* số cặp qua mạng giảm. Nó nằm giữa "số khóa ở từng tác vụ" và "số cặp Map phát" (`s03-05`).
- *Vì sao kết quả không đổi (`s03-04`):* nếu Reduce "gộp hết rồi áp $\phi$" và Combine thay các giá trị bằng tổng gộp của chúng, thì tổng gộp của mọi giá trị đang chờ gửi không đổi, nên Reduce phát như cũ. Còn bốn chỗ hổng:
  - **Vì sao một lần Combine giữ nguyên tổng gộp (bước Duy trì):** không rút ra được từ trang chiếu (`s03-04`). Ô bảng chỉ ghi "thay bằng $\oplus$". Lý do (gộp theo nhóm bất kỳ vẫn cùng kết quả, Bổ đề 02.7 của mạch 2) không được nhắc.
  - **$W_\kappa$ là giá trị chờ gửi ở một tác vụ hay ở mọi tác vụ:** không rút ra được từ trang chiếu (`s03-04`). Nếu hiểu là một tác vụ thì bất biến sai với chó: tác vụ 1 có $W=[1]$, tổng 1, còn $\bigoplus L_{\text{chó}}=2$. Hàng ví dụ "mèo" nằm trọn ở một tác vụ nên không gỡ được nhầm lẫn này.
  - **Định nghĩa ở `s03-01` nói Combine "được gọi 0, 1 hay nhiều lần", dòng dưới listing `s03-02` nói "đúng một lần gọi". Cái nào đúng:** không rút ra được từ trang chiếu (`s03-01`, `s03-02`). Ý "mã giả chọn một cách gọi, hệ thống thật có thể gọi khác" không có trên mặt trang.
  - **$L$ trong "Combine phát $\bigoplus L$" là cả danh sách hay một phần:** không rút ra được từ trang chiếu (`s03-04`). Hai dòng Giả thiết dùng chung chữ $L$.
- *Khác cách trước:* có thêm một bước nằm giữa Map và gửi, và bước này chỉ thấy cặp của tác vụ mình. Dải năm bước của hình `s03-01` và nhãn «từ hai tác vụ» ở `s03-03` cho thấy rõ điều này.

**(b) Combine gửi trung bình cục bộ, cách sai (`s03-06`, `s03-07`)**
- *Ý tưởng:* mỗi tác vụ gửi trung bình của các số nó giữ.
- *Từng bước:* tác vụ 1 gửi 3, tác vụ 2 gửi 9, Reduce lấy trung bình được 6, trong khi đúng là 5.
- *Hai chỗ không kể được:*
  - **Reduce làm gì với các giá trị nhận được:** không rút ra được từ trang chiếu (`s03-06`). Câu hỏi chỉ hỏi "Reduce trả?". Đến lời giải $(3+9)/2$ ở `s03-07` mới biết Reduce lấy trung bình.
  - **Cách này vi phạm giả thiết nào của `s03-04`:** không rút ra được từ trang chiếu (`s03-06`, `s03-07`). Chỉ có nhãn hình «mất số lượng».

**(c) Trạng thái tổng–số lượng: MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH (`s03-07` … `s03-09`)**
- *Ý tưởng:* gửi cặp (tổng, số lượng) thay cho trung bình; phép chia để Reduce làm.
- *Từng bước:*
  - Map biến mỗi số thành "trạng thái của một số" (số đó, 1);
  - Combine cộng tổng với tổng, số lượng với số lượng: (6,2) và (9,1);
  - Reduce cộng tiếp được (15,3), rồi chia ra 5.

  Chia khác, [2] | [4,9], cũng ra (15,3).
- *Vì sao đúng:* `s03-07` nói "$\oplus$ cộng từng thành phần nên kết hợp, giao hoán", và `s03-09` nói "mọi cách chia cho $\mu=5$". **Câu nối "vì vậy thỏa giả thiết của `s03-04`, nên đúng với mọi cách hệ thống gọi Combine":** không rút ra được từ trang chiếu (`s03-07`, `s03-09`).
- **Vì sao Map phải phát $(a_i,1)$ mà không phát $a_i$** (hệ thống có thể bỏ qua Combine, khi đó Reduce nhận thẳng đầu ra Map): không rút ra được từ trang chiếu (`s03-08`). Chú thích "trạng thái của một số" mới cho biết *là gì*, chưa cho biết *vì sao cần*.
- *Khác cách (b):* giá trị gửi đi là một cặp chứ không phải một số, và phép chia dời về Reduce.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được |
|---|---|---|
| $\bigoplus W_\kappa=\bigoplus L_\kappa$ (`s03-04`) | $W_\kappa$ là các giá trị chờ gửi, gộp lại bằng gộp danh sách gốc; với mèo: [1,1] thành [2], phát 2. | $L_\kappa$ không được nhắc lại nghĩa: nó xuất hiện từ `s02-02`, hơn năm trang trước (NT9). $W_\kappa$ thiếu vế "qua mọi tác vụ". Lý do bước Duy trì không có. Kết thúc chỉ ghi "Reduce nhận $W_\kappa$", chưa ghi "phát $\phi(\bigoplus L_\kappa)$ như cũ". |
| Reduce phát $\phi(\bigoplus L)$ (`s03-04`) | Reduce gộp cả danh sách rồi áp $\phi$; ở đếm từ $\phi$ để nguyên. | $\phi$ dùng để làm gì trong trường hợp chung: phải đợi `s03-07` ($\phi=s/c$) mới hiểu. Trên `s03-04` thiếu một chữ "bước cuối". |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s03-05`) | (1) số khóa ở từng tác vụ, (2) số cặp Map phát; bảng có $5$, $m$, $\lvert Z\rvert$. "Combine không gộp qua hai tác vụ" giải thích vì sao có cận dưới. | Trên hai văn bản, cận dưới 4 đạt khi nào: bảng không có hàng này, phải nhớ lại `s03-03`. Hàng nào tốt nhất, hàng nào xấu nhất: bảng không gắn nhãn. Combine tốn thêm bao nhiêu phép cộng: không có. |
| $(s,c)\oplus(s',c')=(s+s',c+c')$, $\phi(s,c)=s/c$ (`s03-07`) | Đủ: $s$ cộng dồn tổng, $c$ cộng dồn số phần tử, $\phi$ chia một lần ở cuối; $(6,2)\oplus(9,1)=(15,3)$, $\phi=5$. | — |
| $\frac{3+9}{2}=6\ne5$ (`s03-07`) | Đủ. | — |
| Không Combine $H=n$; có Combine $H\le m$; $n-1$ phép $\oplus$, một phép chia (`s03-08`) | Mọi số chung khóa $\kappa_0$ (`s03-06`) nên mỗi tác vụ gửi tối đa một cặp. | Vì sao "$\le$" mà không "$=$" (có tác vụ không giữ số nào). Đây là chỗ nhỏ. |

### 1.4 Tóm lại

So với bản trước, sinh viên kể được nhiều hơn rõ rệt. Bài toán trung bình đã có Đầu vào, Đầu ra. $\phi$ đã xuất hiện. Giả thiết "gọi mấy lần cũng được" đã lên mặt trang. Bảng ba bước có hàng thay số. Hai chỗ còn chặn việc kể lại *vì sao đúng*:
1. `s03-04`: $W_\kappa$ mơ hồ giữa một tác vụ và mọi tác vụ, thiếu lý do của bước Duy trì, và mâu thuẫn bề ngoài giữa "0, 1, nhiều lần" và "đúng một lần" (`s03-01`/`s03-02`);
2. `s03-07`/`s03-09`: thiếu câu nối "trạng thái tổng–số lượng thỏa giả thiết tính đúng của Combine". Kèm theo là khái niệm chung "trạng thái gộp" và lý do Map phát $(a_i,1)$ (`s03-08`).

---

## 2. Đề xuất lần trước: đã làm gì, tốt đến đâu

| # | Đề xuất (trang) | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Lead thành câu hỏi (`s03-00`) | **Làm khác đề xuất** | Đã có số "4 cặp thay 5", khớp dòng dẫn NT12 ở bảng mạch. Nhưng vế "trung bình cục bộ thì sai" lộ đáp án câu hỏi `s03-06`. |
| 2 | Dòng giới hạn có số (`s03-01`) | **Làm** | "Máy 1 gửi (mèo, 1) hai lần." Câu cụ thể, đúng NT13. Chưa nói đó là chi phí $H$, và dùng "Máy 1" trong khi định nghĩa ngay dưới nói "tác vụ Map". |
| 3 | Vế "0, 1 hay nhiều lần" trong định nghĩa (`s03-01`) | **Làm tốt** | Nhưng tạo ra mâu thuẫn bề ngoài với "đúng một lần" ở `s03-02` mà chưa trang nào gỡ. |
| 4 | Lý do được phép gộp trước (`s03-01`) | **Chưa làm** | Bổ đề 02.7(c) không được nhắc ở trang nào của mạch, kể cả `s03-04`, nơi bước Duy trì cần nó. |
| 5 | Vẽ lại hình, dải năm bước, «6 cặp còn 2» (`s03-01`) | **Làm** | Mô tả hình chưa liệt kê đủ thành phần. Bảng hình chỉ ghi "(the, 1) lặp", mà nếu chỉ có một khóa thì 6 cặp phải còn 1, không phải 2. Cần ghi rõ cặp thứ hai. Việc giữ "the" có lý do (không lộ chạy tay), chấp nhận được. |
| 6 | "COMBINE là REDUCE-CỘNG"; chú thích "chỉ các cặp của tác vụ p" (`s03-02`) | **Làm tốt** | |
| 7 | Sửa nghĩa cột, tô "chó: [1,1]", dòng $H$ (`s03-03`) | **Làm một phần** | Đã có tô chó với nhãn «từ hai tác vụ» và dòng $H$. Tiêu đề cột hai nghĩa ("Map phát hay Reduce gom", "Gửi đi hay phát") khó đọc. Bước gom theo khóa ở dòng 3 của listing (mèo: [1,1]) không có trên bảng, nên chạy tay chưa lần theo đủ các dòng của mã giả. |
| 8 | Định nghĩa $\phi$, đổi $M_\kappa$ thành $W_\kappa$, bảng ba bước có hàng mèo, giả thiết "gọi mấy lần" (`s03-04`) | **Làm phần lớn** | $W_\kappa$ đã thay, bảng đã có, giả thiết đã lên. Nhưng: $\phi$ chỉ có "(đồng nhất ở đếm từ)", thiếu "bước cuối"; mất vế "qua mọi tác vụ"; hàng mèo không thử được chỗ khó (khóa nằm ở hai tác vụ). |
| 9 | Trường hợp đạt hai cận, tốt nhất, xấu nhất, Trực quan mới (`s03-05`) | **Làm một phần** | Bảng có $5$, $m$, $\lvert Z\rvert$ nhưng không gắn nhãn tốt nhất, xấu nhất. Thiếu hàng "Combine đủ ở hai tác vụ: 4", tức cận dưới mà thuật toán đạt. Thời gian (phép cộng thêm ở Map) không lên mặt trang. Hình hai thanh bị bỏ, có ghi quyết định. |
| 10 | Phát biểu bài toán trung bình (`s03-06`) | **Làm tốt** | "Đầu vào:", "Đầu ra:", bảng hai tác vụ. Câu hỏi vẫn chưa nói Reduce làm gì. |
| 11 | Câu nối giả thiết, khái niệm chung "trạng thái gộp", hình cán cân (`s03-07`) | **Làm một phần** | Có "kết hợp, giao hoán" nhưng chưa có "nên đủ giả thiết tính đúng". Không có định nghĩa chung. Hình giữ dạng hai nhánh. |
| 12 | Dòng gọi, chú thích MAP, dòng chi phí (`s03-08`) | **Làm tốt** | Dòng gọi khớp ghi chú, không đặt tên thủ tục mới, hợp lý. Chưa có lý do Map phát $(a_i,1)$. |
| 13 | Fragment "chia khác" (`s03-09`) | **Làm tốt** | Biến chạy tay thành bằng chứng trên số. |
| 14 | Trang bài tập cuối mạch, bù bằng gộp `s03-08` với `s03-09` | **Không làm, ghi ngoại lệ** | Bài tập của mạch là recitation 02.6, 02.7 (mục 12). Vẫn là một chỗ lệch bước 10, xem mục 3. |

Kết luận: 13/14 đề xuất đã được xử lý, ít nhất một phần. Phần còn lại gom về hai chủ đề: (i) *vì sao đúng* trên `s03-04` và câu nối từ trạng thái gộp về đó; (ii) độ trực quan, vì mạch vẫn chỉ có hai hình trên chín trang nội dung.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Lượt (a): Combine | Lượt (b): trạng thái tổng–số lượng | Lệch |
|---|---|---|---|
| Bài toán, ví dụ | kế thừa đếm từ, hai văn bản | `s03-06`: Đầu vào, Đầu ra, ví dụ $[2,4]\,|\,[9]$ | Đúng. |
| Ứng dụng | ở mạch 1 | trung bình không phải một trong ba bài toán | Đúng quy tắc "một lần ở mạch 1". Không cần trang mới. |
| Giới hạn mở vòng | `s03-01` dòng mở | `s03-06` câu hỏi | Đúng. Riêng lead `s03-00` lộ đáp án lượt (b). |
| Tính chất làm nền | "gộp theo nhóm bất kỳ cho cùng kết quả" (mạch 2) **không có** | "trung bình của trung bình ≠ trung bình" thể hiện qua câu hỏi | **Lệch nhẹ ở (a):** ý tưởng và bước Duy trì dùng tính chất này mà không nêu. |
| Ý tưởng | `s03-01` | `s03-07` | `s03-07` có dòng thay số $(6,2)\oplus(9,1)=(15,3)$, $\phi=5$, cộng hình nhánh đúng, tức đưa trọn kết quả chạy tay `s03-09` *trước* mã giả. **Lệch nhẹ.** |
| Mã giả, hàm con có tên, gọi lại | `s03-02` (gọi CHẠY-MAP; lời gọi từ CÔNG-VIỆC-MAPREDUCE ở dòng chữ) | `s03-08` (dòng gọi CÔNG-VIỆC-MAPREDUCE, chú thích Combine) | Đúng. |
| Chạy tay ngay sau, fragment | `s03-03` | `s03-09` | Đúng thứ tự. Hai điểm lệch quy ước mục 2: cột "Tác vụ"/"Bước" ghi "Map 1", "Map, tác vụ 1" chứ không gọi theo tên thủ tục; `s03-03` không có bước gom theo khóa (dòng 3). |
| Cài đặt | ghi chú diễn giả `s03-05` | ghi chú diễn giả `s03-08` | Vòng rút gọn không bắt buộc. Giả thiết "0, 1, nhiều lần" đã lên mặt trang. Đúng. |
| Đánh giá: tính đúng | `s03-04` (bất biến) | chỉ "mọi cách chia cho $\mu=5$" (`s03-09`); lý do ở ghi chú diễn giả | **Lệch ở (b):** Hệ quả 02.25 không có câu nối trên mặt trang. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | $H$ có hai cận, ba trường hợp; **thiếu thời gian** (phép cộng ở Map), bộ nhớ, nhãn tốt nhất/xấu nhất | $H=n$, $H\le m$, $n-1$ phép $\oplus$ (`s03-08`) | **Lệch ở (a)**. Ở (b), dòng chi phí nằm trên trang listing, *trước* chạy tay: lệch thứ tự nhẹ, chấp nhận được vì vòng rút gọn gộp mã giả với độ phức tạp. |
| Bài tập cuối mạch | — | — | **Lệch bước 10**, đã ghi ngoại lệ (recitation 02.6, 02.7). Xem mục 5 về cách giảm lệch mà không thêm trang. |

---

## 4. Góp ý theo trang (còn cần sửa)

### `s03-00`: lead không lộ đáp án
Đề xuất (17 âm tiết): "Gộp trước ở tác vụ Map: 4 cặp thay 5. Trung bình cộng gộp trước được không?" Câu này giữ số kế thừa (NT12) và để câu hỏi `s03-06` còn nguyên giá trị.

### `s03-01`: thống nhất từ và ghi đủ hình
- Dòng mở: "Tác vụ Map 1 gửi (mèo, 1) hai lần." Câu này thống nhất với định nghĩa ngay dưới. Nếu `s02-08` dùng "máy 1" thì sửa cả hai cho cùng một từ.
- Mô tả hình `combine-y-tuong-slide.svg` cần ghi đủ thành phần để sinh viên tự đếm được «6 cặp còn 2»:
  - khung "tác vụ Map" gồm bốn thẻ (the, 1) và hai thẻ (a, 1);
  - hộp "Combine" viền đậm;
  - ra (the, 4) và (a, 2);
  - mũi tên «gửi đi» mang nhãn «6 cặp còn 2»;
  - dải năm ô «Map · Combine · gửi · nhóm · Reduce», ô Combine tô viền.

### `s03-02`: gỡ mâu thuẫn "0, 1, nhiều lần" với "một lần"
Thay dòng dưới listing (≈ 25 lên ≈ 33 từ, trần 40):
"Mã giả chọn cách gọn nhất: mỗi khóa của $Z_p$ một lần gọi. Hệ thống thật có thể gọi khác."

### `s03-03`: chạy tay lần theo đủ dòng của listing
- **Bảng:** đổi tiêu đề theo dòng mã giả để bỏ các cột hai nghĩa. Ba cột cho hàng Map: "Map phát (dòng 1) | Gom theo khóa (dòng 3) | Gửi đi (dòng 4)".
  - Map 1: "(mèo,1) (chó,1) (mèo,1)" | "mèo: [1,1]; chó: [1]" | "(mèo,2) (chó,1)".
  - Map 2: tương tự, cột giữa "chó: [1]; chim: [1]".
  - Hàng Reduce giữ "mèo: [2]; chó: [1,1]; chim: [1]" ở cột giữa và "(mèo,2) (chó,2) (chim,1)" ở cột cuối. Đặt tên hàng là "Reduce gom | phát".
  - Ô cột đầu gọi theo tên thủ tục: "CHẠY-MAP-CÓ-COMBINE, tác vụ 1".
  - Số đếm thêm khoảng 4 từ. Tiêu đề cột ngắn hơn bù lại, nên vẫn khoảng ≤ 40. Cần đo lại.
- **Tùy chọn, trực quan hơn, không thêm trang:** thay bảng bằng `figure.handrun-stack` bốn lớp, dựa trên hình ghi chú `note-combine-dem-tu.svg`:
  - lớp 1: Map 1 có ba thẻ, hai thẻ mèo viền đậm, ngoặc gộp thành (mèo, 2), nhãn «gộp mèo»;
  - lớp 2: Map 2 có (chó,1), (chim,1) không đổi, nhãn «không gộp»;
  - lớp 3: mũi tên theo $h$: mèo và chim về «Reduce 0», hai thẻ chó từ hai tác vụ về «Reduce 1», tô viền, nhãn «từ hai tác vụ»;
  - lớp 4: đầu ra (mèo,2) (chim,1) | (chó,2), bộ đếm «5 cặp còn 4».

  Mặt trang chỉ còn dòng $H$, khoảng 10 từ. Chi phí: thêm 4 tệp SVG (28 lên 32 tệp), không đổi số trang.

### `s03-04`: làm rõ bất biến (ưu tiên cao nhất)
- **Giả thiết 1:** "$\oplus$ kết hợp, giao hoán; Reduce phát $\phi(\bigoplus L)$, $\phi$ là bước cuối." Chuyển "(đồng nhất ở đếm từ)" vào ô bảng, xem dưới.
- **Giả thiết 2:** "Mỗi lần gọi, Combine thay *một phần* $L$ đang chờ gửi bằng $\bigoplus L$; gọi mấy lần cũng được."
- **Bất biến:** "$W_\kappa$: giá trị của $\kappa$ chờ gửi *ở mọi tác vụ*; khác rỗng, $\bigoplus W_\kappa=\bigoplus L_\kappa$ ($L_\kappa$: danh sách Reduce nhận khi không Combine)." Vế trong ngoặc là lời nhắc NT9.
- **Bảng:** thêm hàng "chó" (khóa nằm ở hai tác vụ), giữ hàng mèo. Ô bảng chỉ tính từ có chữ cái nên tốn ít số đếm.

  | | Khởi tạo | Duy trì (một lần gọi) | Kết thúc |
  |---|---|---|---|
  | chung | hoán vị $L_\kappa$ | gộp một phần: tổng không đổi | Reduce phát $\phi(\bigoplus L_\kappa)$ |
  | mèo | $[1,1]$ ở tác vụ 1 | $[2]$ | phát $2$ |
  | chó | $[1]$, $[1]$ ở hai tác vụ | không đổi | nhận $[1,1]$, phát $2$ |

  Ô "gộp một phần: tổng không đổi" đưa tính chất của mạch 2 vào đúng chỗ nó được dùng. Đây là chỗ lệch "tính chất làm nền" ở mục 3. Hàng chó cho thấy $W_\kappa$ là tập *qua mọi tác vụ*.
- **Số đếm:** đang 49/50. Phần chữ thêm ở ba dòng trên khoảng +12 từ. Bù bằng cách bỏ "(φ đồng nhất ở đếm từ)" (đã có "phát 2" trong bảng) và rút "Reduce nhận $W_\kappa$" thành ô bảng. Nếu đo vẫn vượt, chuyển vế "($L_\kappa$: …)" sang ghi chú diễn giả, chứ không bỏ hàng chó.

### `s03-05`: gắn nhãn trường hợp, thêm thời gian
Thay bảng bằng bảng sau. Ô bảng chỉ tính từ có chữ cái.

| Trường hợp | $\tB H$ | Cộng thêm ở Map |
|---|---|---|
| $d_1,d_2$: Combine đủ | 4 | 1 |
| $d_1,d_2$: tác vụ 1 bỏ Combine | 5 | 0 |
| tốt nhất: mỗi tác vụ một từ | $m$ | $\lvert Z\rvert-m$ |
| xấu nhất: không từ lặp | $\lvert Z\rvert$ | 0 |

- Cột thứ ba là bước "thời gian" còn thiếu: Combine giảm $H$ bao nhiêu thì Map làm thêm bấy nhiêu phép cộng. Sinh viên thấy được đánh đổi.
- Hàng đầu nối thẳng với `s03-03`. Hàng thứ hai giữ ý "0 lần gọi".
- Số đếm ước thêm 5–6 từ, lên khoảng 42. Bù bằng cách rút `.formula-legend` thành "(1) khóa ở tác vụ $p$; (2) cặp Map phát" (giữ nguyên) và rút "Trực quan." thành "**Trực quan.** Mỗi khóa ở mỗi tác vụ còn một cặp." (cùng độ dài, nhưng giải thích trực tiếp cận dưới).
- Nếu vẫn vượt 40, bỏ hàng "tác vụ 1 bỏ Combine". Ý "0 lần gọi" đã có ở `s03-01` và `s03-04`.

### `s03-06`: nói Reduce làm gì; đổi phương án nhiễu
- Hộp câu hỏi: "**Câu hỏi:** Combine dùng chính Reduce, lấy trung bình. Reduce trả? (A) 5 (B) 6 (C) 4". Số từ tương đương bản cũ.
- Đổi (C) 4,25 thành **(C) 4**, tức $(3+9)/3$. Hiểu nhầm: "chia cho số phần tử gốc", nhưng Reduce không biết $n=3$. Phương án này sát lỗi thật của sinh viên hơn 4,25, vốn chỉ ra khi gộp theo thứ tự $((4+9)/2+2)/2$, mà dữ kiện của câu hỏi không gợi tới. Nó cũng dẫn thẳng tới ý tưởng ở `s03-07`: phải mang số lượng theo.

### `s03-07`: nối về giả thiết, không lộ chạy tay
- Đổi dòng thay số (vẫn giữ NT31) thành phép gộp *cục bộ*: "$(2,1)\oplus(4,1)=(6,2)$, $\phi(6,2)=3$." Dòng này cho thấy 3 chính là $\phi$ áp quá sớm. Cách sai gửi $\phi$, cách đúng gửi trạng thái. Nó cũng để phép tính $(6,2)\oplus(9,1)$ lại cho `s03-09`.
- Trực quan (≈ +3 từ, tổng ≈ 29/30): "**Trực quan.** $\oplus$ cộng từng thành phần nên kết hợp, giao hoán: đủ giả thiết tính đúng của Combine."
- Khái niệm chung "trạng thái gộp": sửa dòng chú giải thành "$(s,c)$ là trạng thái gộp: gộp bằng $\oplus$, $\phi$ ra kết quả." Câu này đúng cho mọi trạng thái gộp, không chỉ tổng–số lượng.
- Hình `trang-thai-slide.svg`:
  - nhánh sai: hai thẻ 2, 4 nhập thành thẻ 3, dưới thẻ 3 là dấu «×2» bị gạch, nhãn «mất số lượng»; 3 và 9 ra 6, viền đứt, nhãn «sai»;
  - nhánh đúng: thẻ $(6,2)$ rộng gấp đôi thẻ $(9,1)$ (độ rộng tỷ lệ với $c$), gộp thành $(15,3)$, rồi «chia ở cuối», ra 5;
  - độ rộng thẻ cho thấy bằng mắt rằng trung bình đúng là trung bình *có trọng số*.

### `s03-08`: lý do Map phát $(a_i,1)$
- Thêm một dòng dưới listing (≈ +8 từ, 38/40): "Combine có thể không chạy: Reduce nhận thẳng $(a_i,1)$, nên Map phải phát trạng thái."
- Nhỏ: "Đầu vào: $n\ge1$" và "Trường hợp biên: $n=0$" đứng cạnh nhau dễ gây thắc mắc. Có thể sửa thành "Trường hợp biên: dãy rỗng không có nhóm, đầu ra rỗng." để nói về dữ liệu thật chứ không về đầu vào đã loại.

### `s03-09`: chạy tay thành bằng chứng có lý do
- Cột "Bước" gọi theo tên thủ tục (quy ước fragment ở mục 2): MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, kèm tác vụ.
- Hàng Reduce: thêm "nhận 2 cặp" để kiểm tra $H=2=m$ của `s03-08`.
- Fragment 6 đặt thành câu hỏi nhỏ rồi trả lời ngay: "Chia $[2]\,|\,[4,9]$: Combine phát gì? $(2,1)$, $(13,2)$, vẫn $(15,3)$." Sinh viên tự làm một bước trước khi thấy kết quả. Đây là phần bù nhẹ cho việc thiếu trang bài tập.
- Fragment 7 (≈ +6 từ, tổng ≈ 38/40): "Đủ giả thiết tính đúng của Combine: mọi cách chia, mọi cách gọi cho $\mu=5$." Đây là câu nối Hệ quả 02.25 mà mặt trang đang thiếu.

---

## 5. Cân đối trang (trần 72, NT-DSFA-16)

| Đề xuất | Thêm trang | Ghi chú |
|---|---|---|
| Mọi sửa ở mục 4 | 0 | Đều trong trang sẵn có. Hình xếp lớp `s03-03` (tùy chọn) chỉ thêm tệp SVG. |
| Bài tập cuối mạch | 0 | Không đề xuất trang mới: các cặp trang có thể gộp (`s03-02`+`s03-03`, `s03-08`+`s03-09`) đều vượt trần 40 khi cộng chữ, nên ngoại lệ "recitation 02.6, 02.7" ở mục 12 là chấp nhận được. Để giảm lệch, dùng fragment 6 dạng câu hỏi ở `s03-09` (mục 4) và nêu tên hai bài recitation trong ghi chú diễn giả `s03-09`. |

Mạch 3 giữ 10 trang, phần giảng giữ 72.

---

## 6. Thứ tự ưu tiên

1. `s03-04`: $W_\kappa$ "ở mọi tác vụ", "một phần $L$", ô Duy trì "gộp một phần: tổng không đổi", hàng chó, $\phi$ "bước cuối".
2. `s03-02`: dòng gỡ mâu thuẫn "một lần" với "0, 1, nhiều lần".
3. `s03-07`, `s03-09`: câu nối "đủ giả thiết tính đúng của Combine"; dòng thay số cục bộ $\phi(6,2)=3$; khái niệm chung trạng thái gộp.
4. `s03-00`, `s03-06`: lead không lộ đáp án; câu hỏi nói Reduce lấy trung bình; phương án (C) 4.
5. `s03-03`: cột "gom theo khóa (dòng 3)", tên thủ tục; tùy chọn hình xếp lớp.
6. `s03-05`: nhãn tốt nhất, xấu nhất, hàng "Combine đủ: 4", cột phép cộng thêm ở Map.
7. `s03-08`: lý do Map phát $(a_i,1)$; `s03-01`: thống nhất "tác vụ", mô tả hình đủ thành phần.

---

## 7. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9 vì mục Kể lại còn chỗ "không rút ra được" (trạng thái gộp chung; $W_\kappa$; một lần hay nhiều lần; câu nối tính đúng ở lượt (b)). "Liên kết ví dụ–toán" chưa đạt 9 vì ý 3 chưa đủ ở bất biến và ở cận của $H$.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

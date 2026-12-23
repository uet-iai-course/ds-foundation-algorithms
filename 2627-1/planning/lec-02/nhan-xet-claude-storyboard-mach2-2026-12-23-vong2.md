# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Đếm từ bằng MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Đếm từ bằng MapReduce", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét lần 2: storyboard mạch 2 "Đếm từ bằng MapReduce" (`lec02-s02-00` … `lec02-s02-11`)

Báo cáo gọi trang bằng mã ngắn `s02-kk`, ứng với `lec02-s02-kk`.

**Tóm tắt.** Bản sửa làm gần hết đề xuất lần trước, và phần lớn làm tốt. Lead mang được vấn đề kế thừa. Bổ đề đã lên mặt trang. Trang ý tưởng gộp có hình kể được luồng. Listing có lời gọi lại hàm con. Trang chạy tay không lộ đáp án. Hàng 3 của bảng tính đúng đã sửa đúng lập luận. Phần chính của thuật toán giờ kể lại được trọn vẹn.

Còn ba lỗ hổng lớn:
1. **Mâu thuẫn trên mặt trang.** `s02-04` ghi "Map không cộng trước". Hình `s02-09` lại cho "pha Map ra 3, 7, 14". Câu "Map không cộng trước" là do lần sửa này thêm vào, nên mâu thuẫn này mới lộ rõ ở bản sửa.
2. **Bổ đề 02.7 bị treo.** Sau `s02-01`, không trang nào dùng bổ đề trên mặt trang. Ở bảng tính đúng `s02-07`, giả thiết "Reduce không phụ thuộc thứ tự" đã rơi mất khi sửa hàng 3.
3. **Công thức $T_P$ vẫn chưa kể lại được.** Chú giải vẫn chỉ ghi "pha Map; pha Reduce". Đề xuất giải thích "$-1$" chưa được làm.

---

## 1. Kể lại như sinh viên

*Tôi là sinh viên mới học học phần này. Tôi chỉ đọc mục "Mặt trang" và phần mô tả hình dự kiến của 12 trang.*

### 1.1 Ý đồ của mạch

Ở mạch 1, mỗi máy chỉ thấy phần văn bản của mình, nên không máy nào tự có số đếm 2 của "chó". Muốn đếm một từ thì phải gom các số hạng của từ đó về một chỗ rồi cộng (`s02-00`). Mạch đi từ một tính chất của phép gộp: phép gộp kết hợp và giao hoán thì chia và gộp theo thứ tự nào cũng ra cùng kết quả (`s02-01`). Tiếp theo là ý tưởng ba pha Map, nhóm theo khóa, Reduce cùng hàm phân phối (`s02-02`), mã giả (`s02-03`, `s02-04`) và chạy tay trên hai văn bản (`s02-05`). Mạch kết thúc bằng cài đặt, tính đúng, chi phí truyền thông, thời gian pha, lệch tải và một bài tập (`s02-06` … `s02-11`).

- Lý do không gom cả kho về một máy chỉ có ở mạch 1, không được nhắc trong mạch này. Cách làm này chấp nhận được vì bước 1–3 thuộc mạch 1.
- **Vai trò của tính chất `s02-01` đối với thuật toán: không rút ra được từ trang chiếu (`s02-01`, `s02-04`, `s02-07`).** Tôi không biết bổ đề được dùng ở bước nào.

### 1.2 Các phương pháp và thuật toán

**(a) Gộp tổng bộ phận, Bổ đề (`s02-01`)**
- *Ý tưởng:* phép gộp kết hợp và giao hoán thì có thể chia các số cho nhiều máy, mỗi máy gộp phần của mình rồi gộp các kết quả, theo thứ tự nào cũng được.
- *Cách làm, theo hình:* ba máy giữ (2, 1), (4, 3), (9, 5) và tính ra 3, 7, 14. Gộp ba tổng này theo hai thứ tự khác nhau đều ra 24. Nếu một số có bản sao thì tổng thành 26.
- *Vì sao đúng:* hai đẳng thức trong bảng cho phép đổi cách nhóm và đổi chỗ.
  - **Vì sao hai đẳng thức đó dẫn tới "mọi cách chia, mọi thứ tự": không rút ra được từ trang chiếu (`s02-01`).** Ý chứng minh chỉ có ở ghi chú diễn giả.
- **Phản ví dụ trung bình "6 hay 4,25, đúng 5" lấy trung bình của những số nào: không rút ra được từ trang chiếu (`s02-01`).** Trang không ghi dãy 2, 4, 9.
- *Ô «bản sao: 26»:* tôi hiểu đó là tổng bị sai, nhưng **trang không nói thành lời rằng đây là một điều kiện ("mỗi số hạng góp đúng một lần") (`s02-01`).**

**(b) CÔNG-VIỆC-MAPREDUCE với MAP-ĐẾM-TỪ và REDUCE-CỘNG (`s02-02` … `s02-05`)**
- *Ý tưởng:* Map biến mỗi lần xuất hiện của một từ thành cặp (từ, 1). Hệ thống gom mọi cặp cùng từ về một chỗ. Reduce cộng các số 1 đó.
- *Các bước, theo lần chạy tay `s02-05`:*
  1. Chia đầu vào: máy 1 giữ "mèo chó mèo", máy 2 giữ "chó chim".
  2. Chạy Map: hai máy phát tổng cộng 5 cặp.
  3. Phân phối và nhóm: $h$ gửi mèo và chim tới tác vụ 0, chó tới tác vụ 1. Hai cặp chó từ hai máy gặp nhau thành [1, 1].
  4. Chạy Reduce: mỗi khóa được gọi một lần, ra mèo 2, chim 1, chó 2. REDUCE chạy 3 lần, không phải 2 lần (số tác vụ) hay 5 lần (số cặp).
- *Vì sao giải được vấn đề:* "cùng khóa, cùng đích" (hình `s02-02`). Nhờ vậy có một chỗ thấy đủ các số hạng của từ "chó".
- *Phần người viết và phần hệ thống:* rút ra được. Hình `s02-02` có nhãn «người viết», «hệ thống», và dòng dưới listing `s02-03` nói rõ.
- *Lời gọi cụ thể cho đếm từ:* rút ra được từ dòng "Diễn giải" ở `s02-04`.
- *Khác (a) ở đâu:* ở (a) mỗi máy cộng trước, còn ở đây "Map không cộng trước; mọi phép cộng ở Reduce" (`s02-04`).
  - **Vì sao chọn không cộng trước, và thứ tự các số 1 trong $L_\kappa$ có quan trọng không: không rút ra được từ trang chiếu (`s02-04`).** Phải tới `s02-08` mới có câu "máy 1 gửi (mèo, 1) hai lần", nhưng câu đó không nói đây là chỗ sẽ cải tiến.
- **$L_\kappa$ là gì khi đọc ở `s02-02`: không rút ra được từ trang chiếu (`s02-02`).** Ký hiệu xuất hiện trong dòng "Reducer: … $(\kappa,L_\kappa)$" nhưng không có lời giải thích, và trong hình cũng không có nhãn danh sách.

**(c) Hàm phân phối $h$ (`s02-02`, `s02-06`)**
- *Ý tưởng:* $h$ chọn tác vụ Reduce cho mỗi khóa. Vì $h$ là hàm, cùng khóa luôn về cùng đích. Một tác vụ có thể chạy nhiều reducer.
- **$h$ có dạng gì, và "CRC-32" liên quan gì tới $h$: không rút ra được từ trang chiếu (`s02-02`, `s02-06`).** Tôi không biết CRC-32 là một hàm băm được lấy dư cho $r$. Câu "$h$ là tham số" cũng không nói vì sao phải là tham số.

**(d) Tính đúng (`s02-07`)**
- Ba hàng của bảng tôi kể lại được:
  - mỗi vị trí nằm trong một đoạn, nên mỗi cặp được phát đúng một lần;
  - $h$ là hàm, nên mỗi khóa về một tác vụ;
  - mỗi khóa nằm trong một nhóm, nên REDUCE được gọi một lần cho mỗi khóa.
- **Từ "trên đủ $L_\kappa$" làm sao ra "đếm từ phát $(w,c(w))$": không rút ra được từ trang chiếu (`s02-07`).** Trang thiếu hai mắt xích: $L_w$ gồm $c(w)$ số 1, và cộng theo thứ tự nào cũng ra cùng tổng (Bổ đề).

**(e) Thời gian pha và cộng $n$ số trên $P$ máy (`s02-09`, `s02-10`)**
- *Ý tưởng:* một pha xong khi máy chậm nhất xong. Thêm máy thì pha Map ngắn lại, pha Reduce dài ra, và hai pha cân bằng tại $P=\sqrt n$.
- *Cách làm:* hình bốn thanh 1, 1, 1, 5 cho pha dài 5. Sáu số trên ba máy cho $T_3=3\tau$, so với $T_1=5\tau$.
  - **Vì sao $T_3$ là $3\tau$ (gồm $1\tau$ pha Map và $2\tau$ pha Reduce) và vì sao $T_1$ là $5\tau$: không rút ra được từ trang chiếu (`s02-09`).** Hình không có nhãn thời gian và không có thanh "một máy".
- **Mô hình này có phải đếm từ không: không rút ra được từ trang chiếu, và còn mâu thuẫn (`s02-04` với `s02-09`).** `s02-04` nói Map không cộng, nhưng hình `s02-09` cho Map cộng ra 3, 7, 14.
- **Lệch tải ảnh hưởng tới $T_P$ ra sao: không rút ra được từ trang chiếu (`s02-10`).** Trang chỉ ghi "reducer từ nhiều nhất cộng $c(w^\ast)-1$ lần". Trang không nói rằng thêm máy cũng không làm pha Reduce ngắn hơn mức đó.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $(x\oplus y)\oplus z=x\oplus(y\oplus z)$; $x\oplus y=y\oplus x$ (`s02-01`) | Đẳng thức đầu: đổi cách nhóm không đổi kết quả. Đẳng thức sau: đổi chỗ hai phần tử không đổi kết quả. | Từ hai đẳng thức suy ra bổ đề thế nào: **không rút ra được (`s02-01`)**. Số liệu của phản ví dụ trung bình: **không rút ra được (`s02-01`)**. |
| $\tA I=\sum_i\ell_i$, $\tB H=\sum_i\ell_i$, dòng thay số 5, 5, $C=10$ (`s02-08`) | $\ell_i$ là số từ của văn bản $i$. $I$ là số từ đọc vào. $H$ là số cặp gửi đi, mỗi từ một cặp. | Trang không viết $C=I+H$; tôi phải tự đoán từ "$C=5+5$". Thiếu nhỏ. |
| $T_P=(n/P-1+P-1)\tau$ (`s02-10`) | $\tau$ là thời gian một phép cộng. Phần (1) là pha Map, phần (2) là pha Reduce. Bảng $n=16$ cho thấy hai pha đổi chỗ cho nhau, và $T_P$ nhỏ nhất tại $P=4$. | Vì sao là $n/P-1$ và $P-1$ (cộng $k$ số cần $k-1$ phép), và giả thiết chia đều: **không rút ra được (`s02-10`)**. |
| $S_P=T_1/T_P$ (`s02-10`, đầu hàng của bảng) | Số lần nhanh hơn so với một máy. | Không thiếu. |
| $c(w^\ast)-1$ (`s02-10`) | Số phép cộng của reducer có từ xuất hiện nhiều nhất. | Đây là cận dưới của pha Reduce: **không rút ra được (`s02-10`)**. |
| $I=n$, $H=n$, $C=2n$ (`s02-11`) | Mỗi bản ghi được đọc một lần và phát một cặp. | Không thiếu. |

**Các trang cần sửa trước:**
- `s02-04` và `s02-09`: gỡ mâu thuẫn "Map không cộng" với "pha Map ra 3, 7, 14";
- `s02-07` và `s02-04`: nối Bổ đề vào thuật toán;
- `s02-10`: giải thích "$-1$" và hậu quả của lệch tải;
- `s02-01`: số liệu của phản ví dụ, ý chứng minh;
- `s02-02`: nghĩa của $L_\kappa$.

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trang | Đã làm? | Mức độ |
|---|---|---|---|
| Lead mang vấn đề kế thừa ("không máy nào… số đếm 2 của chó; mỗi từ là một tổng riêng…") | `s02-00` | Có, đúng nguyên văn | Tốt. Sinh viên kể được vấn đề ngay từ trang tiêu đề mạch. |
| Phát biểu Bổ đề trên mặt trang; đưa hai đẳng thức vào công thức | `s02-01` | Có (bảng hai tính chất cùng dòng "Bổ đề") | Khá. Câu bổ đề thiếu vế "khi đó", nên không nối với bảng phía trên. Không có giả thiết "mỗi số hạng một lần". |
| Ô «bản sao: 26» trong hình | `s02-01` | Có | Nửa vời. Chỉ có nhãn, không ra thành chữ một điều kiện. |
| Ý chứng minh ở ghi chú diễn giả; nói rõ thuật toán dùng phần (b) ở REDUCE-CỘNG | `s02-01` | Ý chứng minh: có (ghi chú diễn giả). Nối sang REDUCE-CỘNG: **không** | Chỗ nối là thứ sinh viên cần nhất, nhưng không có trên mặt trang nào. |
| Gộp `s02-02` + `s02-03` thành một trang ý tưởng có hình mới | `s02-02` | Có | Tốt: có dải "một máy", nhãn «người viết»/«hệ thống», đường của chó, «cùng khóa, cùng đích». Thiếu: "$h$ thường là băm lấy dư $r$" và nghĩa của $L_\kappa$. |
| Sửa "Việc của sinh viên" cho khớp hình | `s02-02` | Có | Tốt. |
| Dòng "người lập trình viết MAP, REDUCE; hệ thống làm phần còn lại" | `s02-03` | Có | Tốt. |
| Dòng "Diễn giải" gọi lại hàm con; "Map không cộng trước" | `s02-04` | Có | Tốt về NT-DSFA-14 bước 6. Câu "Map không cộng trước" lại làm lộ mâu thuẫn với `s02-09` (mục 4). |
| Chạy tay: không lộ đáp án, nhãn dòng listing, nhãn «5 cặp» | `s02-05` | Có, cả ba | Rất tốt. Đây là trang mạnh nhất của mạch. |
| Cài đặt: mỗi điểm nêu hậu quả | `s02-06` | Phần lớn | Điểm 1 thiếu hậu quả cụ thể ("mèo đếm 1"). Điểm 2 mất lý do "để vết chạy dùng $h$ của ví dụ", và CRC-32 không được giới thiệu là hàm băm. |
| Bảng tính đúng: sửa hàng 3, gọi tên bất biến, thêm hệ quả | `s02-07` | Có (hàng 3 đúng; cột "Bất biến"; Hệ quả ở dòng Kết luận) | Khá. Bị **thụt lùi**: giả thiết "REDUCE không phụ thuộc thứ tự của $L$", có trong đề xuất lần trước, đã biến mất. Thiếu nó thì bước tới $(w,c(w))$ không còn đủ lý lẽ. Cột phản ví dụ chuyển sang ghi chú diễn giả vì trần 50; chấp nhận được. |
| Nhắc nghĩa $I$, $H$; dòng thay số; móc sang mạch 3 | `s02-08` | Có | Tốt. Còn thiếu $C=I+H$ trong dòng `aligned`. |
| Tách trang thời gian pha | `s02-09`, `s02-10` | Có | Tách đúng. Hình `s02-09` bỏ thanh "một máy $5\tau$" và nhãn «mỗi máy cộng»/«một máy cộng» đã đề xuất, nên $T_1$, $T_3$ không đọc ra được từ hình. |
| Chú giải "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng"; dòng "Mô hình: $n$ số chia đều…" | `s02-10` | **Không** | Đây là lỗ hổng chính của ý 3 trong phần kể lại. |
| Thêm hai hàng pha Map, pha Reduce vào bảng $n=16$ | `s02-10` | Có | Tốt. Dòng "Trực quan" giờ đọc được ngay trên bảng. |
| Lệch tải lên mặt trang; đưa "lệch tải (skew)" vào bảng thuật ngữ | `s02-10` | Có | Khá. Câu chỉ đếm số phép cộng, không nói hậu quả lên thời gian pha. |
| Bộ nhớ ở ghi chú diễn giả | `s02-10` | Không thấy trong storyboard | Bước 8 vẫn thiếu bộ nhớ. |
| Dừng trước "Lời giải" của bài tập | `s02-11` | Có (ghi ở mục Quyết định) | Tốt. |
| Cân đối: −1 (gộp) +1 (tách) | cả mạch | Có, vẫn 12 trang | Đúng trần 72. |

---

## 3. Đối chiếu với trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | Lead `s02-00` mang số kế thừa (số đếm 2 của chó). Mạch 2 không lặp ứng dụng. | Không lệch. |
| 4. Tính chất, có chứng minh | `s02-01` | Có bảng định nghĩa, bổ đề, phản ví dụ, ô bản sao. | **Lệch.** (i) Chứng minh có trong ghi chú bài giảng nhưng mặt trang không có cả ý chứng minh. Hình có thể mang ý này mà không tốn số đếm (mục 4). (ii) Tính chất không được gọi lại ở bước 6 và bước 8, nên không thấy "thuật toán dựa vào tính chất". |
| 5. Ý tưởng | `s02-02` | Có hình luồng, người viết/hệ thống, $h$. | Lệch nhẹ. $L_\kappa$ chưa được giới thiệu; $h$ chưa có dạng. |
| 6. Mã giả đủ bước, hàm con có tên, gọi lại | `s02-03`, `s02-04` | Có đủ sáu hàm và dòng "Diễn giải" chứa lời gọi. | Không lệch. "Đầu vào" chưa nhắc nghĩa $m$, $r$ (NT9; định nghĩa ở `s01-02`, cách hơn năm trang). |
| 6. Chạy tay ngay sau mã giả, hiện theo lượt bấm | `s02-05` | Bốn lớp, mỗi lớp mang dòng listing; lời giải ở fragment 5. | Không lệch. |
| 7. Cài đặt (không mã) | `s02-06` | Có ba điểm, có hậu quả. | Không lệch về vị trí; chỉ còn hai chỗ nói chưa đủ (mục 4). |
| 8. Bất biến và cách giữ | `s02-07` | Bảng "Bước · Dùng · Bất biến" có ba hàng. | **Lệch:** thiếu bước "REDUCE-CỘNG trên $L_w$ dùng Bổ đề", nên Hệ quả 02.14 không có cơ sở trên mặt trang. |
| 8. Thời gian, bộ nhớ | `s02-08` … `s02-10` | Có chi phí truyền thông. Thời gian tính cho "cộng $n$ số", trong đó Map cộng trước. | **Lệch:** thời gian được đánh giá cho một mô hình khác thuật toán chính, vì Map của đếm từ không cộng. Số phép cộng của thuật toán chính ($\sum\ell_i-\lvert\mathcal W\rvert$, bảng chi phí TT 02.11) không có. Bộ nhớ không có ở đâu. |
| 8. Tốt nhất, xấu nhất, trung bình | `s02-10` | Tải đều là tốt nhất; lệch tải là xấu nhất (một câu). | **Lệch:** câu xấu nhất không nêu hậu quả lên $T_P$. Không có trường hợp trung bình. Ghi chú bài giảng có ý "giao khóa ngẫu nhiên làm $T_u$ gần nhau" (NX 02.18), nên đặt ở ghi chú diễn giả. |
| 9. Cải tiến | mạch 3 | Móc nối "máy 1 gửi (mèo, 1) hai lần" ở `s02-08`. | Không lệch. |
| 10. Bài tập cuối mạch | `s02-11` | Bài tập 02.1, có lời giải. | Không lệch. |

---

## 4. Góp ý theo trang

### `s02-01`: cho bổ đề một ý chứng minh bằng hình, ghi rõ số liệu của phản ví dụ
- **Hình `cong-sau-so-slide.svg`:** thêm một dải mảnh dưới cùng, đọc từ trái sang phải. Dải này đưa ý chứng minh lên mặt trang mà không tốn số đếm, vì nhãn trong hình ≤ 5 âm tiết không được tính:
  1. ô «đổi chỗ kề»: hai tổng 3, 7 đổi chỗ thành 7, 3, kèm dấu bằng;
  2. ô «đổi nhóm»: (3 + 7) + 14 và 3 + (7 + 14), cả hai ra 24;
  3. ô hiện có «bản sao: 26», thêm nhãn thứ hai «mỗi số một lần».
- **Câu bổ đề:** "**Bổ đề.** Khi đó mọi cách chia, mọi thứ tự gộp: cùng kết quả." Chữ "Khi đó" nối câu với bảng phía trên.
- **Phản ví dụ:** "Trung bình 2, 4, 9 không kết hợp: 6 hay 4,25." Ba số 2, 4, 9 là ba số đầu của dãy trên hình. Bỏ "đúng 5" để giữ số đếm. Số đếm khoảng 30–31; nếu vượt, bỏ "Khi đó" vì vế này đã có trong hình.

### `s02-02`: cho $L_\kappa$ một nhãn
- Trong hình, tại reducer của chó ở tác vụ 1, thêm nhãn «$L_\kappa$: [1, 1]». Nhãn này giới thiệu $L_\kappa$ đúng chỗ, mà không lộ số lần gọi REDUCE với cả ba từ.
- Tách dải trên thành bốn nhãn rời: «một máy», «tách từ», «sắp xếp», «đếm». Nhãn gộp «một máy: tách từ, sắp xếp, đếm» dài 7 âm tiết, vượt quy ước ≤ 5.
- Các khóa xám trong tác vụ 0 giữ tên $\kappa_2$, $\kappa_3$ và vẽ hai hộp reducer riêng. Hình vẫn cho thấy "một tác vụ, nhiều reducer" mà không trả lời trước câu hỏi của `s02-05`.

### `s02-03`: nhắc nghĩa $m$, $r$ (NT9)
- Đổi dòng đầu vào thành "**Đầu vào:** dãy cặp $X$; hàm MAP, REDUCE; $m$ tác vụ Map, $r$ tác vụ Reduce; hàm phân phối $h$." Số đếm khoảng 36, dưới trần 40.

### `s02-04`: gỡ mâu thuẫn và nối Bổ đề vào thuật toán
- Thay dòng thứ hai bằng: "Map không cộng trước (mạch 3 sẽ cộng); Reduce cộng $L_w$ theo thứ tự bất kỳ, nhờ Bổ đề."
- Thêm vế "$L$ khác rỗng" vào dòng trường hợp biên: "**Trường hợp biên:** văn bản rỗng không phát cặp; từ vắng không có nhóm." REDUCE-CỘNG lấy "phần tử đầu của $L$", nên cần nói vì sao $L$ không bao giờ rỗng. Số đếm khoảng 37.

### `s02-05`: chạy tay (giữ nguyên, thêm một nhãn kiểm)
- Lớp 4 thêm nhãn «khớp mạch 1» cạnh dãy $Y$. Nhãn này nối lần chạy với đầu ra (mèo, 2), (chó, 2), (chim, 1) của Ví dụ 02.2, đúng bước "Kiểm tra lại" của ghi chú.

### `s02-06`: hoàn tất hậu quả
- "Map trả dãy; tập gộp hai (mèo, 1) làm một, mèo đếm 1."
- "$h$ là tham số để chạy lại vết của ví dụ; mặc định băm CRC-32 lấy dư $r$." Số đếm khoảng 40. Nếu vượt, rút "để chạy lại vết của ví dụ" xuống ghi chú diễn giả, nhưng giữ chữ "băm".

### `s02-07`: thêm hàng thứ tư dùng Bổ đề
- **Bảng đề xuất** (ô bảng chỉ tính từ có chữ cái; mỗi ô ≤ 6 chữ):

  | Bước | Dùng | Bất biến |
  |---|---|---|
  | *chạy Map* | mỗi vị trí một đoạn | mỗi từ đúng một cặp |
  | *phân phối* | $h$ là hàm | $L_w$ đủ $c(w)$ số 1 |
  | *chạy Reduce* | khóa ở một nhóm | một lần gọi mỗi khóa |
  | *cộng $L_w$* | Bổ đề: thứ tự tùy ý | ra đúng $c(w)$ |

- Dòng kết luận rút gọn: "**Kết luận:** mỗi từ đúng một cặp $(w,c(w))$." Số đếm gần như không đổi so với bản hiện tại, khoảng 50. Hàng 4 làm Bổ đề `s02-01` thành một bước của chứng minh. Hàng 2 đổi "khóa về một tác vụ" thành "$L_w$ đủ $c(w)$ số 1", là điều kiện mà hàng 4 cần.
- Ghi chú diễn giả giữ ba phản ví dụ (mèo 4; chó tách đôi; lấy phần tử đầu ra mèo 1), mỗi phản ví dụ ứng với một hàng.

### `s02-08`: một dòng hiển thị
- Dòng `aligned` thành $\tA I=3+2=5$ / $\tB H=5$ / $C=\tA I+\tB H=10$. Công thức hiển thị không tính số đếm.
- Tùy chọn: thêm "Reduce cộng $5-3=2$ lần." (số phép cộng $\sum\ell_i-\lvert\mathcal W\rvert$ của TT 02.11). Đây là thời gian của chính thuật toán chính. Số đếm khoảng 37.

### `s02-09`: cho hình đọc được $T_1$, $T_3$ và nói rõ đây là mô hình
- **Hình `thoi-gian-pha-slide.svg`, nửa dưới**, có trục thời gian đơn vị $\tau$:
  - pha Map: ba thanh song song, mỗi thanh dài $1\tau$, ra 3, 7, 14; nhãn «Map cộng tại máy»;
  - pha Reduce: một máy làm hai phép cộng, ra 10 rồi 24; thanh dài $2\tau$;
  - bên cạnh là một thanh "một máy" dài $5\tau$, nhãn «6 số, 5 lần cộng».

  Nhãn «Map cộng tại máy» báo cho sinh viên rằng đây là mô hình một tổng như ở `s02-01`, khác với Map của đếm từ.
- **Mặt trang:** chuyển định nghĩa mức tăng tốc từ đầu hàng bảng `s02-10` sang đây. Dòng mô hình thành: "**Mô hình:** mỗi phép cộng $\tau$; pha xong khi máy chậm nhất xong; $T_P$ cộng các pha; mức tăng tốc (speedup) $S_P=T_1/T_P$." Số đếm khoảng 29, dưới trần 30. Cần sửa bảng thuật ngữ mục 3 của storyboard chung: "mức tăng tốc" xuất hiện lần đầu ở `s02-09`.

### `s02-10`: giải thích "$-1$", đặt đếm từ vào bảng để lệch tải hiện ra
- **Chú giải:** "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng." Chú giải này giải thích hai số hạng "$-1$" (cộng $k$ số cần $k-1$ phép), và hình `s02-09` đã minh họa điều đó.
- **Bảng $n=16$:**
  - đầu hàng cuối rút còn $S_P$, vì định nghĩa đã chuyển sang `s02-09`;
  - thêm một hàng **"Map không cộng"**: 15, 15, 15, 15, 15. Khi Map không cộng trước, như ở đếm từ của mạch này, reducer của một từ xuất hiện 16 lần cộng 15 lần ở mọi $P$. Hàng này suy trực tiếp từ Nhận xét 02.18 với $c(w^\ast)=16$;
  - tô viền cột $P=4$, kèm nhãn chữ.
- **Câu lệch tải:** "**Nhận xét.** Lệch tải (skew): pha Reduce không dưới $(c(w^\ast)-1)\tau$, dù thêm máy."
- Hàng mới và câu lệch tải cho sinh viên thấy ba điều trên cùng một bảng: thuật toán của mạch này không tăng tốc được phần cộng; Map cộng trước là chỗ cần cải tiến (mạch 3); trường hợp xấu nhất mà bước 8 đòi.
- Số đếm: 36 − 5 (đầu hàng $S_P$) + 3 (hàng mới) + 4 (chú giải) ≈ 38, dưới trần 40.
- **Ghi chú diễn giả:**
  - bộ nhớ: reducer nhận $c(w)$ giá trị, REDUCE-CỘNG chỉ giữ một biến tổng;
  - trường hợp trung bình: giao khóa ngẫu nhiên cho nhiều tác vụ làm các $T_u$ gần nhau hơn (NX 02.18).

### `s02-11`: giữ nguyên
- Gợi ý "lặp lại lý do của `s02-08`" đặt trong ghi chú diễn giả.

---

## 5. Cân đối số trang (trần 72, NT-DSFA-16)

Mọi đề xuất đều sửa tại chỗ: **không thêm, không bỏ trang**. Mạch 2 giữ 12 trang, phần giảng giữ 72 trang. Các trang đang sát trần số đếm và cách bù:

| Trang | Thêm | Bù bằng |
|---|---|---|
| `s02-01` | 3 số 2, 4, 9; "Khi đó" | bỏ "đúng 5"; ý chứng minh nằm trong hình, không tính số đếm |
| `s02-07` | hàng 4 | dòng Kết luận rút gọn |
| `s02-09` | định nghĩa $S_P$ | nhãn τ nằm trong hình, không tính số đếm |
| `s02-10` | hàng "Map không cộng", chú giải | đầu hàng $S_P$ rút gọn |

Thời lượng 25 phút không đổi.

---

## 6. Thứ tự ưu tiên sửa

1. `s02-04`, `s02-09`, `s02-10`: gỡ mâu thuẫn "Map không cộng" với "pha Map ra 3, 7, 14". Thêm hàng "Map không cộng" và chú giải "$-1$".
2. `s02-07`: thêm hàng 4 dùng Bổ đề và sửa hàng 2 thành "$L_w$ đủ $c(w)$ số 1".
3. `s02-01`: dải ý chứng minh trong hình, nhãn «mỗi số một lần», số liệu của phản ví dụ.
4. `s02-02`, `s02-03`, `s02-06`: nhãn $L_\kappa$, nhắc nghĩa $m$ và $r$, "$h$ là băm".
5. `s02-08`, `s02-05`: $C=I+H$ trong dòng thay số; nhãn «khớp mạch 1».

---

## 7. Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9, vì phần kể lại còn bốn chỗ "không rút ra được": vai trò của Bổ đề, mâu thuẫn Map cộng hay không, ý nghĩa của "$-1$", và hậu quả của lệch tải. "Liên kết ví dụ–toán" chưa được 9, vì ý 3 chưa kể lại đầy đủ được $T_P$ và bổ đề.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

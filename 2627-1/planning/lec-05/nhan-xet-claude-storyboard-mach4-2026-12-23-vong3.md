# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Ước lượng Jaccard: chữ ký MinHash", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Ước lượng Jaccard: chữ ký MinHash", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard mạch 4, nhận xét trước, phần chung và §1.2, §4 của ghi chú. Dưới đây là báo cáo.

# Nhận xét bản sửa (vòng 3) storyboard mạch 4: Ước lượng Jaccard bằng chữ ký MinHash, Bài 05

*Mã trang viết gọn: `s04-xx` là `lec05-s04-xx`.*

**Nhận xét chung.** Bản này sửa đúng hai chỗ nặng nhất của vòng trước:
- Lead `s04-00` nay nói vì sao cần chữ ký: so một cặp tốn $n$ phép so thay cho $10^5$.
- `s04-12` có hàng "so một cặp".

Ngoài ra bản này đã định nghĩa được $R$, $U$ và "lưu theo hàng" bằng nhãn của H9, `s04-02` có việc làm thật cho sinh viên (cặp $S_1,S_3$), `s04-08` có ví dụ $(\mathrm a,\mathrm b)$, $(\mathrm b,\mathrm a)$, và H12 tô màu đúng nghĩa X, Y.

Còn ba nhóm việc:
1. **Hai chỗ thụt lùi.**
   - `s04-04` mất câu "một hoán vị chỉ cho trùng hay khác", nên trang không còn nói vì sao cần $n$ hoán vị.
   - Chú giải (1) ở `s04-11` viết "xác suất trùng $s$" ngay dưới $s(1-s)$. Sinh viên sẽ hiểu nhầm rằng $s(1-s)$ là xác suất trùng.
2. **Nhóm trực quan hóa gần như chưa làm.** Mạch vẫn chỉ có 4 hình trên 13 trang nội dung. Hai trang chạy tay chỉ có bảng. `s04-11` và `s04-12` không có hình.
3. **Trình tự.** Bất biến vẫn nằm ở trang listing. Listing vẫn đặt cột ngược luồng gọi. Giữa chạy tay và định lý không có câu nối.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-13`.)*

### 1.1 Ý đồ của phần này

So hai tập mã tốn tới $10^5$ phép so. Nếu thay mỗi tập bằng một chữ ký $n$ phần tử thì so một cặp chỉ tốn $n$ phép so, miễn là tỷ lệ tọa độ trùng ước lượng được Jaccard (`s04-00`). Phần này đi qua các bước sau:
- ma trận 0–1 của bốn tập, ba loại hàng X, Y, Z và công thức $x/(x+y)$;
- ý tưởng ghi phần tử đứng đầu theo một thứ tự ngẫu nhiên;
- định nghĩa, mã giả ba thủ tục và chạy tay với hai hoán vị;
- định lý "xác suất trùng bằng Jaccard", sai số giảm theo $\sqrt n$;
- chi phí, và giới hạn: một hoán vị của $2^{32}$ mã quá lớn để lưu.

Có hai chỗ chưa kể được:
- **Chữ ký phải đạt những gì:** *không rút ra được từ trang chiếu* (`s04-00`). Trang chỉ cho biết là "ước lượng Jaccard" và có "sai số theo $n$" (dòng keys). Không trang nào nhắc lại hai yêu cầu: kỳ vọng bằng SIM, phương sai giảm khi $n$ tăng.
- **Vì sao "đọc lệch thứ tự lưu" là giới hạn:** *không rút ra được từ trang chiếu* (`s04-12`). H9 có nhãn "lưu theo hàng". Nhưng mạch không nói bài toán đòi đọc dữ liệu trong một lượt theo hàng, nên sinh viên không biết đọc nhảy cóc thì hỏng ở đâu.

### 1.2 Các thuật toán

**MINHASH**
- *Ý tưởng:* theo một thứ tự cho trước, lấy phần tử đầu tiên của tập.
- *Từng bước:* đi lần lượt theo thứ tự. Gặp phần tử đầu tiên thuộc tập thì trả phần tử đó. Đi hết mà không gặp thì trả vô cực.
- *Vì sao giải được vấn đề:* kể được từ `s04-02` và `s04-03`.
  - Phần tử đứng đầu hợp là "một hàng bốc đều" từ hợp.
  - Hai tập trùng khi phần tử đó là hàng X, và xác suất bốc trúng hàng X là $x/(x+y)$.
  - H11 cho thấy cả trường hợp trùng (cặp $S_1,S_4$: b, e loại Z bị bỏ qua, a loại X đứng đầu) lẫn trường hợp khác (cặp $S_3,S_4$: b loại Y đứng đầu).
- *Bất biến:* `s04-05` ghi "phần tử đã duyệt không thuộc $S$, nên phần tử trả về đứng đầu $S$". Kể lại được bất biến và hệ quả của nó. Vì sao bất biến được giữ (chỉ đi tiếp khi $u\notin S$) thì phải tự đọc từ listing, mặt trang không nói.
- *Vì sao trả $+\infty$:* `s04-04` cho quy ước, `s04-10` có "hai tập rỗng trùng". Vì sao trùng như vậy là sai (Jaccard của hai tập rỗng không xác định): *không rút ra được từ trang chiếu* (`s04-10`).

**CHỮ-KÝ-HOÁN-VỊ**
- *Ý tưởng:* chạy MINHASH với $n$ hoán vị cho mỗi tập, ghi kết quả thành chữ ký.
- *Từng bước:* với mỗi tập và mỗi hoán vị, gọi MINHASH, ghi vào ô. Trả ma trận $n\times C$.
- *Vì sao cần nhiều hoán vị:* chỉ kể được nửa. `s04-04` bây giờ chỉ ghi "$n$ hoán vị cho chữ ký". Sinh viên phải ghép dòng "$n=2$: $\widehat s\in\{0,1/2,1\}$" (`s04-04`) với dòng "Cùng một $\pi$ dùng $n$ lần: $\widehat s\in\{0,1\}$" (`s04-11`) mới đoán ra là một hoán vị chỉ cho trùng hay khác. *Không rút ra được từ trang chiếu* ở `s04-04`.
- *Vì sao các hoán vị phải độc lập:* *không rút ra được từ trang chiếu* (`s04-11`). Trang ghi $\widehat s\in\{0,1\}$ khi dùng chung một hoán vị, nhưng không nói hệ quả là phương sai không giảm.

**ƯỚC-LƯỢNG-JACCARD**
- *Ý tưởng:* đếm số tọa độ hai chữ ký trùng nhau, chia cho $n$.
- *Từng bước:* so từng tọa độ, đếm số trùng, chia cho $n$. Trong thủ tục này $n$ không được gán.
- *Vì sao so theo tọa độ:* `s04-08` nay cho ví dụ $(\mathrm a,\mathrm b)$, $(\mathrm b,\mathrm a)$ cho $\widehat s=0$, nên sinh viên thấy được quy tắc. Lý do của quy tắc (tọa độ $i$ chỉ so hai kết quả của cùng một $\pi_i$): *không rút ra được từ trang chiếu* (`s04-08`).

**Khác phương pháp trước ở đâu.** Mạch trước so trực tiếp hai tập, tốn $10^5$ phép so. Mạch này so hai chữ ký, tốn $n$ phép so. Kể được từ `s04-00` và hàng "so một cặp" của `s04-12`.

**Vì sao ước lượng đúng.** Kể được từ H12:
- ba nhánh a, d, c, mỗi nhánh 40 hoán vị;
- "đổi chỗ a, c" ghép hai nhánh một–một, nên hai nhánh bằng nhau;
- hai nhánh X trùng, ra $80/120=2/3$.

Đọc riêng `s04-10` thì bước *Xác suất* ("Đổi chỗ: …") vẫn quá gọn. Nó chỉ hiểu được khi đọc liền với `s04-09`.

**Chạy tay.** Kể được đủ từ `s04-06` và `s04-07`. Cột SIM ghi phép tính, đối chiếu được với `s04-02`. Ước lượng $\widehat s(S_1,S_4)=1$ khác $2/3$ vì với $n=2$, $\widehat s$ chỉ nhận ba giá trị. Thiếu câu dẫn từ "ước lượng lệch" sang "vậy trung bình có đúng không?" (`s04-07` → `s04-09`).

### 1.3 Các công thức

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $M(r,c)$, $K(r)$, $L$ (`s04-01`) | ô 1 khi phần tử thuộc tập; $K(r)$ là các tập chứa phần tử; $R=5$, $U$, "lưu theo hàng" (nhãn hình) | $K(r)$, $L$ dùng làm gì trong mạch 4: không trang nào dùng lại (`s04-01`) |
| $\mathrm{SIM}=x/(x+y)$ (`s04-02`) | $x$: số hàng giao; $y$: số hàng chỉ một tập có; ngoặc "hợp: $x+y$"; hàng Z không tính; thay số $2/3$ | — |
| $h_\pi(S)=\arg\min\operatorname{rank}_\pi(u)$ (`s04-04`) | hạng là vị trí trong dãy (H11 có số hạng 1..5); MinHash là phần tử hạng nhỏ nhất | — |
| $\widehat s=\frac1n\sum\mathbf 1[\cdot]$ (`s04-04`) | (1) bằng 1 khi tọa độ trùng; tỷ lệ tọa độ trùng; $n=2$ cho ba giá trị | vì sao một hoán vị là chưa đủ (`s04-04`, thụt lùi) |
| $\Pr[h_\pi(S)=h_\pi(T)]=\mathrm{SIM}$ (`s04-09`) | (1) MinHash trùng; (2) Jaccard; H12 cho $80/120$ và lý do đổi chỗ | $120=5!$ phải tự ghép với nhãn "$R=5$" của `s04-01` (nhỏ) |
| $\mathbb E[\widehat s]=s$ (`s04-11`) | trung bình ước lượng bằng Jaccard | lý do: mỗi tọa độ trùng với xác suất $s$ theo định lý vừa chứng minh (`s04-11`) |
| $\operatorname{Var}=s(1-s)/n\le1/(4n)$, căn $\le1/(2\sqrt n)$ (`s04-11`) | chia cho $n$; $1/32=1/(2\sqrt{256})$; gấp bốn $n$ thì sai số giảm nửa | $s(1-s)$ là gì: chú giải ghi "xác suất trùng $s$", dễ đọc thành "$s(1-s)$ là xác suất trùng". Vì sao lớn nhất $1/4$. Vì sao dùng chung một $\pi$ thì phương sai không giảm (`s04-11`) |
| $nC$, $nRC$, $n$, $nR$, $1{,}7\cdot10^{10}$ byte (`s04-12`) | $nC$ lời gọi, mỗi lời gọi tới $R$ phép kiểm tra; so một cặp $n$; lưu $n$ hoán vị | khi nào xảy ra tốt nhất, xấu nhất; số 15 của cột "Chạy tay" không có ở `s04-06`; bộ nhớ chữ ký $nC$; "4 byte" để ra $1{,}7\cdot10^{10}$ (`s04-12`) |

**Kết luận phần kể lại.**
- Ý 1 nay kể được phần "vì sao". Còn thiếu "chữ ký phải đạt gì" và "đọc một lượt".
- Ý 2 kể được ba thủ tục và tính đúng. Còn hở ở lý do cần $n$ hoán vị độc lập (`s04-04`, `s04-11`).
- Ý 3 hỏng ở `s04-11` (kỳ vọng, phương sai) và `s04-12` (tốt nhất/xấu nhất, 4 byte).

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất trước (trang) | Trạng thái | Nhận xét |
|---|---|---|
| Lead nêu lý do $10^5$ so với $n$ (`s04-00`) | Đã làm, tốt | Câu hơi dồn ("tốn $n$ thay $10^5$ phép so"). Keys chưa có "chi phí" (nhỏ). |
| Nhãn $R=5$, $U$, "lưu theo hàng" trên H9 (`s04-01`) | Đã làm | Giải được ký hiệu $R$ cho `s04-05`, `s04-09`, `s04-12`. |
| Bỏ dòng $K(r)$, chuyển sang mạch 5 (`s04-01`) | Chưa làm | "Việc của sinh viên" vẫn là "đọc $K(r)$", trong khi cột $K(r)$ của H9 đã in sẵn đáp án. |
| Gộp `s04-01` vào `s04-02` | Chưa làm | Chấp nhận được, vì `s04-12` đã nhét được hàng "so một cặp" mà không cần tách trang. |
| Việc của `s04-02` đổi sang cặp $S_1,S_3$ | Đã làm, tốt | H10 chỉ vẽ $S_1$, $S_4$, nên sinh viên phải lật lại H9 để xem $S_3$ (mục 4). |
| Câu nối "đầu hợp = bốc đều" (`s04-03`) | Đã làm, câu khó đọc | Phần chêm "một hàng bốc đều" đặt giữa câu làm câu khó hiểu. |
| Số hạng 1..5 trên H11 | Đã làm | `rank` ở `s04-04` nay có hình. |
| Nhãn "đầu hợp: bốc đều" trên H11 | Chưa làm | Nhỏ. |
| Việc của `s04-03`: cặp $S_2,S_4$ | Đã làm | — |
| Rút câu "Định nghĩa." (`s04-04`) | Đã làm | — |
| "Một hoán vị chỉ cho trùng hay khác" (`s04-04`) | **Thụt lùi** | Câu đã có ở vòng trước, nay bị bỏ khi rút gọn. |
| Chú giải $\mathbf 1[\cdot]$ (`s04-04`) | Đã làm | Có cả dòng thay số $n=2$, nên tô `\tD{n}` có lý. Nhưng dòng này lại là đáp án của "Việc của sinh viên" cùng trang. |
| Đổi cột listing; gán $n$ (`s04-05`) | Chưa làm | — |
| "Đầu vào" có $R$ (`s04-05`) | Đã làm | — |
| Bất biến viết rõ, chuyển sang trang đánh giá | Một phần | Câu đã có hệ quả, nhưng chưa nói cách giữ và vẫn ở bước 6. |
| "15 phép kiểm tra", ma trận $2\times4$, hình H11-run (`s04-06`) | Chưa làm | Vì vậy số 15 ở `s04-12` không có gốc trên mặt trang. |
| Câu chuyển sang định lý (`s04-07`) | Chưa làm | — |
| Hàng $S_1,S_2$; $S_2,S_3$ (`s04-07`) | Chưa làm | Nhỏ. |
| Ví dụ $(\mathrm a,\mathrm b)$, $(\mathrm b,\mathrm a)$; "ghép theo chỉ số" (`s04-08`) | Đã làm, tốt | Việc của `s04-04` đã chuyển sang trang này. |
| Hàng "$n$ hoán vị sinh độc lập" (`s04-08`) | Chưa làm | — |
| Thay "Trực quan." (`s04-09`) | Một phần | Câu đã đổi nhưng vẫn cùng ý với `s04-03`, chưa nói "X chiếm $x$ trong $x+y$". |
| H12 tô `\tA`/`\tB` | Đã làm | — |
| Bước 3 có lý do đổi chỗ (`s04-10`) | Một phần | Đã thêm "cộng trên giao". "Đổi chỗ:" vẫn quá gọn. |
| Hai phản ví dụ ở "Lưu ý:" (`s04-10`) | Một phần | Cả hai đã có, nhưng thiếu phần so: "$0\ne1/4$", "Jaccard không xác định". |
| Chú giải (1) đủ nghĩa (`s04-11`) | **Làm nhưng sai nghĩa** | Xem mục 4. |
| "Phương sai không giảm" (`s04-11`) | Chưa làm | — |
| Hình H18 (`s04-11`) | Chưa làm | — |
| Hàng "so một cặp" (`s04-12`) | Đã làm, tốt | Chỗ thiếu nặng nhất của vòng trước đã được lấp. |
| Cột "Chạy tay" (`s04-12`) | Đã làm | Cho cảm giác về trường hợp trung bình (15 nằm giữa 8 và 40). |
| Bộ nhớ chữ ký $nC$; 4 byte; khi nào tốt/xấu nhất (`s04-12`) | Chưa làm | — |
| Tách `s04-12`, hình H19 | Chưa làm | Không còn bắt buộc, xem mục 6. |
| Câu (c) và tập giá trị $n=3$ (`s04-13`) | Đã làm | — |

**Tổng:** khoảng 15 đề xuất đã làm, 6 làm một phần, 10 chưa làm, 2 thụt lùi.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1; lead `s04-00` | Đúng quy tắc: ứng dụng chỉ nêu ở mạch 1, mạch 4 không lặp. Lead đã nhắc chi phí. **Lệch nhẹ:** không trang nào nhắc lại yêu cầu đầu ra (kỳ vọng bằng SIM, phương sai giảm theo $n$) và giới hạn "đọc một lượt theo hàng". Vì vậy `s04-11` và `s04-12` không có chuẩn để đối chiếu. |
| Tính chất (có chứng minh) | `s04-01`, `s04-02` | Đạt; hai đẳng thức giao, hợp hiện trên H10. **Lệch:** $K(r)$, $L$ là đối tượng của mạch 5, nhưng được định nghĩa và giao làm việc ở đây. |
| Ý tưởng | `s04-03`, `s04-04` | Đạt. **Thiếu** câu "một hoán vị chỉ cho trùng hay khác" để dẫn sang $n$ hoán vị (`s04-04`). **Cần kiểm:** tiêu đề `s04-03` bắt đầu bằng "Ý tưởng:", trong khi quy ước văn phong ghi "không nhãn 'Ý tưởng'; bước ý tưởng là câu thường hay tiêu đề dạng câu". |
| Mã giả đủ bước, hàm con có tên, gọi lại | `s04-05` | Ba thủ tục có tên, CHỮ-KÝ-HOÁN-VỊ gọi MINHASH. **Lệch:** cột trái đặt ƯỚC-LƯỢNG-JACCARD trước CHỮ-KÝ-HOÁN-VỊ, ngược luồng gọi và ngược thứ tự chạy tay `s04-06` → `s04-07`. $n$ không được gán trong ƯỚC-LƯỢNG-JACCARD. |
| Chạy tay ngay sau, số liệu và hình hiện dần | `s04-06`, `s04-07` | Số liệu hiện dần theo đúng tên bước. **Lệch:** không có hình hiện dần. Quy tắc đòi "số liệu và hình", và H11 đã có sẵn ngôn ngữ hình phù hợp mà không được dùng lại. |
| Cài đặt (không mã) | `s04-08` | Đạt. Thiếu điểm "sinh $n$ hoán vị độc lập, không dùng lại", là điểm nối thẳng sang `s04-11`. |
| Đánh giá: bất biến và cách giữ | `s04-05` | **Lệch chỗ** (bước 6 thay vì bước 8) và **thiếu** cách giữ. |
| Đánh giá: tính đúng | `s04-09`, `s04-10` | Đạt. **Thiếu** câu dẫn từ `s04-07` ("lệch, vậy trung bình có đúng?"). Cài đặt `s04-08` chen giữa nên sinh viên tới định lý mà không biết vì sao cần nó. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s04-11`, `s04-12` | Đã có thủ tục phụ ("so một cặp") và cột tốt nhất, xấu nhất. **Thiếu:** khi nào xảy ra tốt nhất và xấu nhất; trường hợp trung bình chỉ có số chạy tay, không có câu định tính (ghi chú: "tập lớn dừng sớm, tập nhỏ duyệt gần hết $\pi$"); bộ nhớ chữ ký $nC$. |
| Cải tiến | mạch 5 | Đúng chỗ. Câu giới hạn ở `s04-12` chưa có chuẩn "một lượt" để so. |
| Bài tập cuối mạch | `s04-13` | Đạt. Câu hỏi có nhãn (c) nhưng không có (a), (b). |
| Vòng rút gọn của thủ tục phụ | MINHASH, ƯỚC-LƯỢNG-JACCARD | Đủ ý tưởng (`s04-03`, `s04-04`), mã giả (`s04-05`) và độ phức tạp (`s04-12`). |

---

## 4. Góp ý theo trang (theo mức ưu tiên)

### Ưu tiên 1: các chỗ "không rút ra được" và chỗ thụt lùi

**`s04-04`: khôi phục lý do cần $n$ hoán vị, bỏ chỗ cho sẵn đáp án (đang 38/40)**
- Câu dẫn chữ ký viết lại: "Một hoán vị chỉ cho trùng hay khác; $n$ hoán vị cho chữ ký và tỷ lệ:". Câu mới thêm khoảng 1 token so với câu cũ.
- Giữ dòng "$n=2$: $\widehat s\in\{0,1/2,1\}$" trong chú giải, vì nó là biểu diễn thứ hai của $n$ (cho phép tô `\tD`).
- Đổi "Việc của sinh viên" thành "với $n=3$, $\widehat s$ nhận những giá trị nào?". Đáp án nằm ở dòng (c) của `s04-13`, nên bài tập cuối mạch nối ngược về trang này.

**`s04-11`: sửa chú giải sai nghĩa, thêm lý do của kỳ vọng**
- Chú giải: "(1) phương sai một tọa độ (trùng hay khác), lớn nhất $1/4$ khi $s=1/2$; (2) số hoán vị độc lập."
- Thêm dòng: "Mỗi tọa độ trùng với xác suất $s$ (định lý trên), nên trung bình là $s$."
- Dòng dùng chung hoán vị: "Cùng một $\pi$ dùng $n$ lần: $\widehat s\in\{0,1\}$, phương sai không giảm."
- Khi viết số, không dùng $\sigma$ cho độ lệch chuẩn: $\sigma(S)$ đã là chữ ký. Giữ chữ "độ lệch chuẩn" như hiện nay.
- Sửa xong, trang vượt 40. Cách thu gọn đi cùng hình H18 (mục 5): chuyển dòng thay số và câu "Trực quan." thành nhãn hình. Trang còn khoảng 28–30, vừa trần 30 của trang có hình.

**`s04-12`: nói rõ khi nào tốt nhất, xấu nhất, và đủ số để ra $1{,}7\cdot10^{10}$ (đang 39/40)**
- Câu cuối: "Một hoán vị: $2^{32}$ mã × 4 byte $\approx1{,}7\cdot10^{10}$ byte; đọc theo $\pi$, không theo hàng lưu." Câu này thay cụm khó hiểu "đọc lệch thứ tự lưu".
- Hàng bộ nhớ: "bộ nhớ | $nR+nC$ | $10+8$ | $nR+nC$". Cộng thêm bộ nhớ chữ ký.
- Câu tốt nhất và xấu nhất: "Tốt nhất: đầu mỗi $\pi$ thuộc tập; xấu nhất: tập một phần tử đứng cuối."
- Trang sẽ vượt 40 khoảng 10–12 token. Nếu vượt, chuyển hẳn câu giới hạn sang lead `s05-00`, vì bảng mạch đã ghi "hoán vị $1{,}7\cdot10^{10}$ byte, đọc không theo hàng" là Đầu vào của mạch 5. Người viết đo lại.

**`s04-05`: bất biến có cách giữ, listing theo luồng gọi (đang 40/40)**
- Viết lại cùng độ dài (khoảng 17–19 token): "**Bất biến:** mọi $\pi_{<j}\notin S$, giữ vì chỉ đi tiếp khi $u\notin S$; nên $u$ trả về có hạng nhỏ nhất."
- Câu này vẫn đứng ở bước 6, lệch so với quy tắc. Lý do là `s04-12` hết chỗ. Đây là lệch có chủ ý, cần ghi vào mục 12 của storyboard.
- Đổi cột:
  - cột trái: MINHASH và CHỮ-KÝ-HOÁN-VỊ, 10–11 dòng;
  - cột phải: ƯỚC-LƯỢNG-JACCARD, thêm dòng đầu "n ← độ dài σ(S)".
- Chữ trong `<pre>` không tính vào số đếm, nên đổi cột không làm tăng số đếm.

**`s04-07`: câu dẫn sang định lý (đang 29/40)**
- "**Lời giải:** (C); với $n=2$, $\widehat s$ chỉ nhận $0$, $1/2$, $1$. Trung bình trên mọi hoán vị có bằng SIM?" Trang lên khoảng 35.
- Nếu còn chỗ, thêm hàng "$S_1,S_2$; $S_2,S_3$ | không | $0$ | $0$". Hàng này cho thấy hai tập rời nhau không bao giờ trùng, chuẩn bị cho bước 2 của `s04-10`.

**`s04-01`: bỏ việc đã có đáp án sẵn**
- "Việc của sinh viên" đổi thành "đếm ô 1 của cột $S_3$, so với nhãn quy mô". Một phương án khác là bỏ hẳn dòng $K(r)$ khỏi mặt trang, như đề xuất vòng trước.
- Sửa định nghĩa: "$M(r,c)=1$ khi *phần tử của* hàng $r$ thuộc $S_c$". Hàng không thuộc tập; phần tử của hàng mới thuộc tập.

### Ưu tiên 2: trực quan hóa

**`s04-06`: chạy tay bằng hình hiện dần (đề xuất H11-run, mục 5)**
- Nếu chưa vẽ được hình, tối thiểu cần ba việc:
  - in đậm phần tử cuối của mỗi ô "Theo $\pi_i$";
  - thêm "tổng 15 phép kiểm tra" vào dòng *ghi chữ ký* (khoảng +4 token, trang lên 31/40);
  - fragment cuối hiện ma trận chữ ký $2\times4$ (hàng $\pi_1$: a, c, e, a; hàng $\pi_2$: d, c, d, d), khớp "Đầu ra $n\times C$" của listing.

**`s04-02`: cho sinh viên nhìn thấy $S_3$ ngay trên trang**
- H10 vẽ cả bốn cột, cột $S_1$, $S_4$ khung đậm kèm nhãn X/Y/Z. Cột $S_2$, $S_3$ để nhạt.
- Sinh viên phân loại cặp $S_1,S_3$ ngay trên cùng hình, không phải lật lại `s04-01`.

### Ưu tiên 3: nhất quán, câu chữ

- `s04-03`, câu 2: "Hai tập trùng khi phần tử đầu của hợp là hàng X; phần tử đó như một hàng bốc đều từ hợp." Câu không còn phần chêm ở giữa.
- `s04-03`, tiêu đề: kiểm với quy ước văn phong. Có thể dùng tiêu đề dạng câu "Ghi phần tử đứng đầu theo thứ tự ngẫu nhiên" (11 âm tiết).
- `s04-09`, "Trực quan.": nếu còn một token thì nối "… như nhau, nên X thắng $x$ trong $x+y$ lần".
- `s04-10`:
  - bước 3 viết "*Xác suất.* Đổi chỗ như a, c: mỗi phần tử hợp đứng đầu với xác suất $1/(x+y)$; cộng trên giao." Không ghi "H12" trên mặt trang (VP8, mã nội bộ);
  - "Lưu ý:" thêm "$0\ne1/4$";
  - trang đang 49/50, người viết đo lại.
- `s04-08`: thêm hàng "$n$ hoán vị | sinh độc lập, không dùng lại" nếu trang còn chỗ (đang 25/40, đủ chỗ).
- `s04-13`: ghi nhãn (a), (b) trong câu hỏi cho khớp với (c).
- `s04-00`: "chữ ký $n$ số" trong khi chữ ký của ví dụ là chữ cái (a, d). Có thể viết "$n$ phần tử", hoặc để nguyên nếu tác giả chủ ý nghĩ tới mã 4 byte.

---

## 5. Hình đề xuất

**H11-run (mới, chồng lớp): `minhash-chay-tay-slide.svg` + `-run-1..5.svg`** (`s04-06`)
- *Lớp 0:* hai dải đặt chồng, cùng ngôn ngữ hình với H11.
  - Dải "$\pi_1$": năm cột e, a, b, c, d. Dải "$\pi_2$": năm cột d, a, c, e, b.
  - Trên mỗi cột có số hạng 1..5.
  - Bốn hàng $S_1..S_4$, chấm ở phần tử thuộc tập.
- *Lớp 1–4:* mỗi lớp là một tập (một hàng bảng cũ, tức hai lời gọi MINHASH).
  - Nền nhạt phủ các ô đã quét từ trái tới chấm đầu tiên; chấm đầu viền đậm.
  - Nhãn số ô đã kiểm tra: $S_1$ "2 + 1", $S_2$ "4 + 3", $S_3$ "1 + 1", $S_4$ "2 + 1".
  - Ở $S_2$ thêm nhãn "tập nhỏ: quét dài". Nhãn này chuẩn bị cho câu xấu nhất của `s04-12`.
- *Lớp 5:* bên phải hiện ma trận chữ ký $2\times4$ (a, c, e, a / d, c, d, d), nhãn "15 kiểm tra", "đầu ra $n\times C$".
- *Khẳng định trên trang:* dòng *ghi chữ ký*. Bảng có thể rút bớt, trang còn dưới 30.
- Phải cập nhật mục 0.11 và mục 5 của phần chung: thêm một hình, thêm 5 tệp lớp; trang ▶ `s04-06` không còn là "chỉ bảng".

**H18 (mới): `sai-so-theo-n-slide.svg`** (`s04-11`, loại so sánh)
- Trục ngang $n$ theo thang log từ 1 tới 1 000; trục dọc "độ lệch chuẩn" từ 0 tới 0,5.
- Ba đường:
  - đường liền "$s=2/3$": $\sqrt{(2/9)/n}$, có chấm tại $n=2$ (0,33, nhãn "chạy tay"), $n=3$ (0,27, nhãn "bài tập"), $n=256$ (0,029);
  - đường đứt "cận $1/(2\sqrt n)$", có chấm tại $n=256$ ($1/32$) và $n=625$ (0,02);
  - đường ngang chấm chấm ở 0,47, nhãn "cùng một $\pi$". Đây là biểu diễn trực tiếp của câu "phương sai không giảm".
- Ngoặc giữa $n=256$ và $n=1\,024$, nhãn "gấp bốn: nửa".
- Mọi nhãn ≤ 5 âm tiết. Không ghi tên thư viện (ứng dụng chỉ nêu ở mạch 1).
- Ghi chú chỉ có các số $1/32$, $0{,}029$, $0{,}02$. Các giá trị $0{,}33$, $0{,}27$, $0{,}47$, $1/64$ phải tính lại và ghi ở mục 9 của storyboard (P1).
- Phương án khác là biểu đồ cột phân phối $\widehat s$ theo đề xuất vòng trước. Đường cong dễ đọc hơn và cho thấy được cả trường hợp dùng chung một hoán vị.

**H10 bổ sung** (`s04-02`): bốn cột, cột $S_2$, $S_3$ nhạt, như mục 4.

**H11 bổ sung** (`s04-03`): nhãn "đầu hợp: bốc đều" cạnh dải cặp $S_1,S_4$.

---

## 6. Cân đối trang (trần 72; mạch 4 giữ 14 trang)

| Thay đổi | Trang bị gộp hay bỏ | Số trang mạch 4 |
|---|---|---|
| Sửa chữ ở `s04-00`, `s04-01`, `s04-03`, `s04-04`, `s04-05`, `s04-07`, `s04-08`, `s04-09`, `s04-10`, `s04-11`, `s04-12`, `s04-13` | không thêm trang | 14 |
| Thêm H11-run (`s04-06`), H18 (`s04-11`); bổ sung H10, H11 | không thêm trang; mạch 4 lên 6 hình | 14 |
| Nếu `s04-12` vẫn vượt 40: chuyển câu giới hạn sang lead `s05-00` | không thêm trang | 14 |

Phần giảng giữ 72 trang. Không đề xuất tách `s04-12` nữa: bản sửa đã đưa được hàng "so một cặp" vào trong một trang, và phương án chuyển câu giới hạn sang `s05-00` rẻ hơn gộp `s04-01` với `s04-02`.

**Cần đo lại:**
- `s04-04` ≤ 40;
- `s04-06` ≤ 30 nếu có hình, ≤ 40 nếu không;
- `s04-07` ≤ 40;
- `s04-10` ≤ 50;
- `s04-11` ≤ 30 sau khi thêm H18;
- `s04-12` ≤ 40;
- lead `s05-00` nếu nhận câu giới hạn.

---

## 7. Chấm điểm

Phần kể lại vẫn chưa làm đủ được chỉ từ mặt trang:
- Ý 1 thiếu "chữ ký phải đạt gì" và "đọc một lượt".
- Ý 2 hở ở lý do cần $n$ hoán vị độc lập (`s04-04` thụt lùi, `s04-11`).
- Ý 3 hỏng ở `s04-11` và `s04-12`.

Vì vậy ba tiêu chí có điều kiện đều dưới 9. Điểm tăng so với vòng trước ở các tiêu chí mà lead, hàng "so một cặp", nhãn $R$/$U$ và ví dụ $(\mathrm a,\mathrm b)$ đã sửa. "Trực quan hóa" giữ nguyên vì không có hình mới.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

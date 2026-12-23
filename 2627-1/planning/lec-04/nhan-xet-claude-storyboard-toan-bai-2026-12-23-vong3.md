# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `d7c7cd0` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 04, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard Bài 04, vòng 3: kế hoạch chung và mạch truyện cả bài

**Tóm tắt.** Bản sửa làm được phần lớn đề xuất vòng 2.
- Hai trang chạy tay đã có hình hiện dần theo lượt bấm: `s02-05` (ba lớp) và `s06-05` (năm lớp).
- Ý *kết thúc* ở `s02-07` nay xét đúng điều kiện dừng $\Delta\le\tau$.
- `s04-10` nói thẳng: ngưỡng nào bắt Y thì cũng bắt A, C.
- `s05-05` có chứng minh $1-1=0$.
- `s01-05` có ba câu hỏi con.
- `s07-03` bỏ được nhãn trộn đơn vị.

Mạch dẫn dắt và phần trực quan hóa giờ đạt mức tốt. Còn năm việc cần sửa trước:
1. **Chỉ số của $\Delta$ không thống nhất** giữa `s02-05`, `s04-06` và `s02-08`. Riêng `s04-06` đổi quy ước ngay trong một bảng.
2. **Phản ví dụ của mạch 3 vẫn chiếm hai trang, không có hình** (`s03-03`, `s03-04`). Nhãn "$\bar M$ chung" ở `s03-04` không khớp nhãn "$\forall q$" ở `s03-02`.
3. **Hai hệ số chưa thấy được nguồn gốc:** $\beta/(1-\beta)$ ở `s02-08` và $1/(1-\beta^2)$ ở `s04-02`.
4. **$\lambda_2=2$ ở `s06-09` xuất hiện mà không có đường suy ra.**
5. **Kế hoạch chung lệch mặt trang:** câu hỏi mạch 4 ("gấp đôi" so với "tăng được"), và hình của `s06-01`.

Mã trang trong báo cáo viết tắt theo storyboard: `s02-05` là `lec04-s02-05`.

---

## 1. Kể lại như sinh viên (chỉ từ "Mặt trang" và hình dự kiến)

### 1.1 Ý đồ của phần này

PageRank của Bài 03 cho mỗi trang một điểm chung. Điểm đó không đáp ứng ba nhu cầu (`s01-05`: "Điểm theo chủ đề? Điểm chống rác? Hai điểm mỗi trang?"):
- Người tìm «jaguar» về xe cần B, D (trang về xe) vượt C, nhưng lưu một véc-tơ cho mỗi người dùng tốn $8\cdot10^{18}$ byte (`s01-06`, `s01-07`).
- Chỉ một bình luận trên C đủ để cụm Y, P₁, P₂ đẩy Y lên đầu, gấp 3 lần A (`s01-09`).
- Trang danh mục và trang học phần cần hai điểm khác nhau (`s01-10`, `s01-11`).

Bài đi từ phép lặp của Bài 03. Đổi nơi dịch chuyển thì được PageRank theo chủ đề, rồi TrustRank và khối lượng rác. Tách hai vai trò thì được HITS. Cuối bài, bản đồ chương (`s01-04`, `s07-03`) nêu lý do cần từng bài toán, ý tưởng của từng phương pháp và giả thiết phải giữ.

**Kể lại được đầy đủ.** Nhờ ba câu hỏi con, câu hỏi trung tâm không còn trừu tượng.

### 1.2 Từng phương pháp

**PageRank theo chủ đề (mạch 2)**
- *Ý tưởng:* giữ phép lặp của Bài 03 nhưng cho người lướt nhảy về các trang của $S$ thay vì về mọi trang (`s02-01`, `s02-03`).
- *Từng bước:* khởi tạo điểm dồn đều vào $S$. Mỗi vòng:
  1. cộng điểm đang nằm ở nút cụt;
  2. mỗi trang chia điểm đều theo liên kết ra;
  3. mọi trang nhận phần bù như nhau;
  4. riêng trang của $S$ nhận thêm phần dịch chuyển.

  Sau mỗi vòng đo tổng thay đổi, dừng khi đủ nhỏ (`s02-04`).
- *Vì sao giải được:* B và C có cùng nguồn vào (A và D), nên B luôn hơn C đúng $\tfrac1{10}$, là phần dịch chuyển. Lớp 3 của hình ở `s02-05` cho thấy điều này: nhãn "cùng nguồn vào" và "B hơn 1/10". Đây là chỗ trực quan rất tốt.
- *Khác Bài 03:* chỉ khác dòng *dịch chuyển* và dòng khởi tạo (hai khung ở `s02-04`, hai công thức chồng ở `s02-03`).
- *Dừng thì sai số bao nhiêu:* $\le4\tau$ (`s02-07`, `s02-08`). Đã rút ra được.
- *Chỗ còn vướng:*
  - Ở `s02-05`, cột thay đổi là $\lVert r^t-r^{t-1}\rVert_1$, nên hàng $t=2$ ghi $\tfrac4{25}$. Còn `s02-08` gọi số này là $\Delta_1$, theo listing ($\Delta$ của vòng $t$ là $\lVert r^{t+1}-r^t\rVert$). Sinh viên phải tự dời chỉ số đi một hàng. **Không rút ra được từ trang chiếu (`s02-08`): $\Delta_1$ nằm ở đâu trong bảng.**
  - Dòng thế số ở `s02-01` đã có nhãn $\mathrm A\to\mathrm B$, $\mathrm D\to\mathrm B$. Sinh viên đoán được $\tfrac13$ là chia cho bậc ra của A, nhưng đồ thị chỉ xuất hiện ở trang sau. Chấp nhận được.

**Ghép véc-tơ chủ đề tính trước (mạch 3)**
- *Ý tưởng:* tính trước một véc-tơ cho mỗi chủ đề. Mỗi truy vấn chỉ mang $k$ trọng số và lấy tổng có trọng số (`s03-01`).
- *Từng bước:* pha tính trước chạy PageRank theo chủ đề một lần cho mỗi chủ đề, cùng $\beta$, bù nút cụt chia đều. Khi có truy vấn, mỗi trang ứng viên cộng các điểm đã lưu theo trọng số, rồi xếp giảm dần (`s03-05`, hình hai pha).
- *Vì sao đúng:* các nhóm người lướt đi chung liên kết, chỉ khác nơi nhảy về. Gộp các nhóm thì được điểm của phân phối trộn (hình nhóm người lướt ở `s03-02`, thanh A $=\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}$).
- *Khác mạch 2:* không lặp khi có truy vấn. Chi phí giảm từ $1{,}3\cdot10^{12}$ xuống $31\,000$ phép toán, đổi lại chỉ ghép được phân phối trộn từ $k$ chủ đề (`s03-07`, ô "?" được điền).
- *Phản ví dụ:* nay đọc được nhiều hơn vòng trước. `s03-03` ghi "nên C cụt"; `s03-04` ghi "trộn thì người kẹt nhảy theo $v$, nửa sang A". Còn ba chỗ:
  - Trang không nói "bù theo $v$" là gì trước khi hỏi. Sinh viên chỉ thấy tên hàng "theo $v$" trong bảng.
  - `s03-04` viết bước «$\bar M$ chung» hỏng, còn chuỗi ở `s03-02` gắn nhãn số hạng đó là "$\forall q$". Sinh viên không biết hai nhãn cùng chỉ một bước.
  - $\beta=\tfrac12$ vẫn không có lý do.

  **Không rút ra được từ trang chiếu (`s03-03`, `s03-04`): bước nào của chứng minh hỏng, và vì sao đổi $\beta$.**

**TrustRank (mạch 4)**
- *Ý tưởng:* PageRank theo chủ đề với $S=T$ là các trang đã kiểm. Cụm không nhận dịch chuyển, nên tin cậy chỉ vào cụm qua "cửa duy nhất" C → Y (`s04-04`).
- *Từng bước:* lập $v_T$ đều trên $T$, gọi lại PAGERANK-THEO-CHỦ-ĐỀ (`s04-05`). Tin cậy lan một liên kết mỗi vòng: B, D ở vòng 0; A, C ở vòng 1; Y ở vòng 2; P₁, P₂ ở vòng 3 (`s04-06`). Nhãn cạnh "×⅘·½" nay khớp $\rho^2_{\mathrm Y}=\tfrac2{25}$.
- *Vì sao giải được:*
  - hai phần ba điểm của Y đến từ dịch chuyển (thanh phân rã ở `s04-02`);
  - TrustRank gạch hai số hạng đó (`s04-09`);
  - $y_\rho$ không chứa $m$.
- *Giới hạn:* $\rho_{\mathrm Y}$ và $\rho_{\mathrm A}$ sát nhau, nên ngưỡng nào bắt Y cũng bắt A, C (`s04-10`). Đây là lý do sắc nét để mở mạch 5.
- *Chỗ còn vướng:* thanh ở `s04-02` cho thấy $x=0{,}037$ được nhân $\tfrac{25}9$. Hình `s04-01` có cung "giữ β²". Nhưng không trang nào nối hai thứ đó: điểm đi một vòng trong cụm thì giữ lại $\beta^2=0{,}64$, nên tổng là $x+0{,}64x+0{,}41x+\dots=x/(1-\beta^2)$. **Không rút ra được từ trang chiếu (`s04-01`, `s04-02`): vì sao hệ số là $1/(1-\beta^2)$.**

**Khối lượng rác (mạch 5)**
- *Ý tưởng:* so TrustRank với PageRank của chính trang. Trang ngoài $T$ có cả hai cột cùng thấp; trang trong cụm có PageRank vượt TrustRank nhiều (`s05-01`).
- *Từng bước:* chạy PageRank, chạy TrustRank cùng $\beta$, rồi với mỗi trang lấy 1 trừ tỷ số TrustRank/PageRank. Đánh dấu trang có $s>0$ (`s05-03`, `s05-04`).
- *Vì sao giải được:* A, C có $s=-0{,}40$, còn Y, P₁, P₂ có $s>0$. Trên hình hai trục ở `s05-05`, A và Y sát nhau ở trục trên nhưng xa nhau ở trục dưới. Chứng minh $\sum_ir^*_is_i=1-1=0$ đã lên trang.
- *Khác mạch 4:* dùng hai điểm thay một; ngưỡng cố định 0 thay ngưỡng chọn tay.
- *Giả thiết:* $T=\{\mathrm C\}$ vi phạm cách ly, nên B, D thành trang bị nghi nhất (`s05-06`).
- *Chỗ còn vướng (nhỏ):* nhãn (1) của $s_i$ ở `s05-02` là "phần không đến từ T", nhưng số này âm ở bốn trang tốt. Hình `s05-01` có nhãn "nhận thêm từ T" ở A, đủ để sinh viên tự gỡ.

**HITS (mạch 6)**
- *Ý tưởng:* mỗi trang có hai điểm, định nghĩa lẫn nhau. Thuật toán lặp hai lượt cộng xen kẽ, mỗi lượt chia cho số lớn nhất (`s06-02`, `s06-03`).
- *Từng bước:* mọi trang bắt đầu với điểm trung tâm 1.
  - Lượt uy tín: mỗi trang cộng điểm trung tâm của các trang trỏ tới nó (hình `s06-05`, lớp 1: "nhận: số cạnh vào"), rồi chia 2.
  - Lượt trung tâm: mỗi trang cộng điểm uy tín của các trang nó trỏ tới (lớp 3: "+1, +1, +1" vào A), rồi chia 3.
  - Dừng khi thay đổi lớn nhất đủ nhỏ.
- *Vì sao phải chia:* không chia thì điểm tăng 6, 29, 139 (`s06-01`).
- *Khác PageRank:* có hai véc-tơ, chuyển nguyên điểm thay vì chia theo bậc ra, và chuẩn hóa theo số lớn nhất. Bản chất là lặp lũy thừa trên $LL^{\mathsf T}$, nên tốc độ do $\lambda_2/\lambda_1$ quyết định (`s06-08` đến `s06-10`).
- *Chỗ còn vướng:* `s06-09` ghi "$\lambda_2=2$" sau phương trình $\nu^2-5\nu+1=0$, mà phương trình này chỉ cho $4{,}791$ và $0{,}209$. **Không rút ra được từ trang chiếu (`s06-09`): số 2 đến từ đâu.** Hình `s06-10` lại dựa vào tỷ số $\lambda_2/\lambda_1\approx0{,}42$.

### 1.3 Công thức chính

| Công thức (trang) | Kể lại được | Chỗ thiếu |
|---|---|---|
| $F$ (`s01-02`) | (1) theo liên kết; (2) dịch chuyển đều | — |
| $F_v$ (`s02-01`) | (1) theo liên kết; (2) bù nút cụt; (3) dịch chuyển chỉ về $S$; dòng thế số có nhãn cạnh | — |
| Giữ phân phối (`s02-02`) | (1)+(2) cho $\beta$, (3) cho $1-\beta$, tổng 1; vì vậy khởi tạo $r^0=v$ | — |
| Cận $\frac{\beta}{1-\beta}\Delta_t$ (`s02-08`) | (2) đo được mỗi vòng; dừng ở $\Delta\le\tau$ thì sai số $\le4\tau$ | (1) "hệ số phóng đại": dòng Trực quan chỉ giải thích $\beta^t$, không giải thích vì sao là $\beta+\beta^2+\dots=\beta/(1-\beta)$; $\Delta_1$ lệch một hàng so với bảng ▶ |
| $K_\varepsilon$ (`s02-09`) | giải từ $2\beta^K\le\varepsilon$, ra 86 | 86 (cận bảo đảm) và 21 (dừng theo $\Delta$) đứng cạnh nhau mà không nói khác nhau ở đâu |
| Tính tuyến tính (`s03-02`) | vế trái là điểm của dịch chuyển trộn, vế phải là tổng có trọng số; số hạng $\forall q$ chung, số hạng $\times w_q$ trộn | nhãn $\forall q$ không trùng tên «$\bar M$ chung» ở `s03-04` |
| Hai phương trình cụm (`s04-01`) | đọc từ ba loại mũi tên $x$, $\beta y/m$, $\beta p$, $b$ | — |
| $y$ (`s04-02`) | (2), (3) là dịch chuyển, chiếm 0,206; (1) là $x$ nhân $\tfrac{25}9$ | vì sao $\tfrac{25}9=1/(1-\beta^2)$ (xem 1.2) |
| $y_\rho$ (`s04-09`) | hai số hạng dịch chuyển bị gạch; còn phần từ ngoài, không chứa $m$; $x_\rho>x$ vì $\rho_{\mathrm C}>r^*_{\mathrm C}$ | — |
| $s_i$ (`s05-02`) | tỷ lệ PageRank không do $T$ giải thích; gần 1 thì nghi; âm khi TrustRank vượt PageRank | nhãn (1) "phần…" lệch nghĩa khi âm (nhỏ) |
| $\sum_ir^*_is_i=0$ (`s05-05`) | tổng của $r^*-\rho$ bằng $1-1$ | — |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$ (`s06-02`) | (1), (2), (3) đủ; phép kiểm $La^*\to h^*$ | — |
| Bất biến $h^t=N((LL^{\mathsf T})^th^0)$ (`s06-08`) | duy trì nhờ $N(cz)=N(z)$; tổng hàng của $LL^{\mathsf T}$ ra $(6,3,1,4,0)$, khớp `s06-01` | ý *kết thúc* không nói khi dừng thì có gì |
| Khai triển $(\lambda_i/\lambda_1)^t$ (`s06-09`) | (2) còn lại, (3) co về 0 | nguồn của $\lambda_2=2$ |
| Chi phí $5n+\ell$, $c(2k-1)$, $K(9n+2\ell)+2n$, $8n+2\ell$ | cộng từ bảng bước | — |

**Kết luận phần Kể lại:** ý 1 làm được đầy đủ. Ý 2 làm được cho cả năm phương pháp, trừ cơ chế của phản ví dụ mạch 3. Ý 3 còn bốn chỗ: `s02-08` (hệ số và chỉ số $\Delta$), `s03-04` (nhãn bước hỏng), `s04-02` ($1/(1-\beta^2)$) và `s06-09` ($\lambda_2$).

---

## 2. Đề xuất vòng trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất vòng 2 | Trạng thái | Đánh giá |
|---|---|---|---|
| 1 | Gộp `s03-03` và `s03-04`; nhãn "$\bar M$ chung" ở `s03-02`; lý do $\beta=\tfrac12$ | **không làm** (chỉ sửa chữ) | Thêm được "nên C cụt" và câu cơ chế "người kẹt nhảy theo $v$". Vẫn hai trang, không hình, nhãn $\forall q$ không khớp, $\beta=\tfrac12$ không có lý do. |
| 2 | Câu hỏi mạch 3 chuyển sang ▶ `s03-06` | **không làm** | Kết quả bất ngờ "A đứng đầu khi trộn" vẫn là một fragment khẳng định. |
| 3 | Hình hiện dần ở ▶ `s06-05` | **đã làm tốt** | Năm lớp đi cùng hàng bảng, hàng *đo thay đổi* chuyển sang `s06-06`. Nhãn "nhận: số cạnh vào" giúp sinh viên tự đếm. |
| 4 | `s02-07`, `s02-08`: cận dùng để làm gì | **phần lớn** | *Kết thúc* xét $\Delta\le\tau$ và cho cận; `s02-08` có "$\Rightarrow4\tau$". Chưa ghi $\Delta_1$ nằm ở hàng nào; xem đề xuất 1 ở mục 4. |
| 5 | `s04-10`: Y sát A | **đã làm tốt** | "Ngưỡng nào bắt Y cũng bắt A, C" cộng nhãn "sát nhau". Không ghi "0,001" vì hiệu thật là 0,0008, đúng. |
| 6 | `s04-02`: thấy hệ số khuếch đại | **một phần** | Số hạng (1) viết $\tfrac{38}{1015}\cdot\tfrac{25}9$; trên thanh có mốc "x: 0,037" và "×25/9". Chưa có "giữ β² = 0,64" và dãy giảm dần, nên mới thấy *bao nhiêu*, chưa thấy *vì sao*. |
| 7 | Nhãn cạnh ▶ `s04-06` | **đã làm** | "×⅘·½" hiện trước hàng dùng nó, đúng tinh thần chạy tay. |
| 8 | Dòng thế số `s02-01` sang `s02-03` | **làm theo cách khác** | Giữ ở `s02-01` và thêm nhãn cạnh dưới từng số hạng. Đủ dùng. |
| 9 | Hình ▶ `s02-05` hiện dần | **đã làm tốt** | Ba lớp đi cùng fragment 1, 2, 5. Lớp 3 ("cùng nguồn vào", "B hơn 1/10") là hình hay nhất của mạch 2. |
| 10 | Nhãn $s>0$ / $s<0$ trên `s05-01`; đổi nhãn (1) ở `s05-02` | **một phần** | Có "không đến từ T", "nhận thêm từ T", "tập T". Trên hình chưa có chữ "$s>0$"; nhãn (1) chưa đổi. |
| 11 | Chứng minh một dòng ở `s05-05` | **đã làm** | — |
| 12 | Tốt nhất, xấu nhất, trung bình | **một phần** | `s02-09` có "tốt nhất 1", "xấu nhất $K$", "bốn trang … 21" nhưng không có nhãn "thường gặp"; $K$ (giới hạn người dùng đặt) và 86 (cận bảo đảm) vẫn tách rời. `s04-08` thiếu tốt nhất. `s06-10` chỉ có nhãn hình "λ₂ gần λ₁: chậm". |
| 13 | Ý *kết thúc* ở `s06-08` | **một phần** | Thêm "không lập $LL^{\mathsf T}$", nhưng câu vẫn không nói khi vòng lặp dừng thì $h$ là gì. |
| 14 | Ba câu hỏi con ở `s01-05` | **đã làm** | Rút gọn còn ba dòng ngắn, khớp ba cột bản đồ. |
| 15 | Cột vai trò `s01-12` | **một phần** | Pixie đã tốt ("đi ngẫu nhiên, quay về ghim"). Hàng Google "nhãn riêng: liên kết bình luận" chưa nói nhãn đó đánh dấu gì. Hàng WTF chưa thấy vai trò trung tâm. |
| 16 | `s07-03` cùng đơn vị | **đã làm, vượt đề xuất** | Bỏ nhãn chi phí, thêm nhãn "vì sao cần" và nhãn ý tưởng. Hình kết bài giờ tóm lại được cả bài. |
| — | "Như lượt đầu" ở `s06-01` | **đã làm** | "Lặp như vòng 1, không chia". |

---

## 3. Mạch truyện cả bài

### 3.1 Thứ tự, câu hỏi, đầu ra, liên kết

- **Thứ tự 1 → 8:** đúng, nên giữ. Mạch 3 là nhánh rẽ của mạch 2; mũi tên "dùng lại" trên bản đồ nối mạch 2 sang mạch 4.
- **Liên kết trên mặt trang:**
  - 1 → 2 qua `s02-00`;
  - 2 → 3 qua `s02-09` ("Mỗi truy vấn: $1{,}3\cdot10^{12}$") và `s03-01`;
  - 2 → 4 qua `s04-04`, `s04-05`;
  - 4 → 5 qua `s04-10` và `s05-01`, nay sắc nét.

  **5 → 6 vẫn chỉ nối ngầm:** câu dẫn `s06-00` nói hai vai trò nhưng không nói vì sao ba phương pháp trước chưa đủ. Đề xuất 9 ở mục 4 xử lý chỗ này.
- **Câu hỏi của mạch:**
  - Mạch 1, 2, 5, 6 tốt. Mạch 2 và 6 nhắm đúng hiểu nhầm ("quên nhân $\beta$", "trỏ tới một trang thì còn điểm").
  - Mạch 4 đổi thành "cách nào tăng được $y_\rho$". Phương án (b) "xin liên kết D → Y" cho sinh viên thấy TrustRank chỉ vững khi trang tin cậy không trỏ vào cụm, tức giả thiết của `s05-06`. Lời giải ở `s04-10` có thể nói thêm ý này (đề xuất 12).
  - Mạch 3 vẫn hỏi trên nhánh phụ: đồ thị khác, $\beta$ khác.
- **Đầu ra từng mạch** trong bảng mạch khớp mặt trang, trừ hàng 4 (mục 3.3).
- **Ứng dụng:** nêu một lần ở `s01-12` cho ba bài toán, đúng yêu cầu. Nội dung hàng Google và WTF còn yếu (đề xuất 10).

### 3.2 Kiểm trình tự NT-DSFA-14: mọi chỗ lệch

| Mạch | Trình tự đúng | Lệch |
|---|---|---|
| 1 | bài toán → ví dụ (×3) → ứng dụng một bảng | (a) Ứng dụng gom sau cả ba ví dụ (T8); chấp nhận được vì yêu cầu là "nêu một lần ở mạch 1". (b) Vế "mỗi véc-tơ cần một lần lặp trên cả đồ thị" vẫn không ở `s01-06`; hình ba phương án ở `s03-01` bù lại. |
| 2 (chính) | định nghĩa → tính chất có chứng minh → ý tưởng → mã giả (hàm con có tên, gọi lại MỘT-VÒNG, TỔNG-NÚT-CỤT, ĐỘ-THAY-ĐỔI) → ▶ có hình hiện dần → cài đặt → bất biến → hội tụ → chi phí → bài tập | (a) Hàng $t=2$, $t=3$ của ▶ `s02-05` không có lớp hình. Nhỏ: hai hàng này chỉ lặp lại phép tính. (b) Tốt nhất / xấu nhất / thường gặp chưa có nhãn rõ; $K$ và 86 tách rời (`s02-09`). (c) Chỉ số $\Delta$ lệch giữa ▶ và `s02-08`. |
| 3 (cải tiến, vòng rút gọn) | ý tưởng → tính chất → mã giả → ▶ → chi phí → bài tập | (a) **Vòng rút gọn dài 8 trang nội dung**, trong đó hai trang là phản ví dụ (`s03-03`, `s03-04`). (b) Pha tính trước là vòng không tên (T4, chờ tác giả). (c) ▶ `s03-06` không có hình. Chấp nhận được với vòng rút gọn, nhưng câu hỏi của mạch nên chuyển về đây. |
| 4 (chính) | tính chất (cụm, khuếch đại, điểm 0) → ý tưởng gộp định nghĩa → mã giả gọi lại PAGERANK-THEO-CHỦ-ĐỀ → ▶ hình năm lớp → cài đặt → đánh giá → chất lượng đầu ra → bài tập | (a) `s04-08` thiếu tốt nhất. (b) ▶ `s04-06` đổi quy ước chỉ số $\Delta$ giữa hàng 0–3 (thay đổi *tới* vòng sau) và hàng 74 (thay đổi *từ* vòng trước). |
| 5 (cải tiến) | ý tưởng có hình → định nghĩa → mã giả cùng chi phí → ▶ → đánh giá có chứng minh → giả thiết → bài tập | ▶ `s05-04` không có hình. Chấp nhận được: trang đã 39/40, và hình hai trục ở ngay trang sau. |
| 6 (chính) | tính chất → định nghĩa → ý tưởng → mã giả bốn hàm con → ▶▶ có hình hiện dần → cài đặt → bất biến → giới hạn → chi phí, tốc độ → bài tập | (a) Ý *kết thúc* ở `s06-08` chưa phải kết luận khi dừng. (b) `s06-09`: $\lambda_2=2$ không có đường suy ra. (c) Tốt nhất, xấu nhất chỉ nằm ở nhãn hình `s06-10`. (d) Không có cải tiến (đã ghi rõ: Đọc thêm). |
| 7 | khung NT15 | Câu hỏi trung tâm ở `s07-03` ("liên kết cho những điểm nào ngoài PageRank chung?") khác chữ với `s01-05`. Hàng "ghép véc-tơ" ở `s07-01` và ô đáy cột ở `s07-03` viết "bù theo $u$", còn `s03-04` viết "chia đều". |

### 3.3 Kế hoạch chung lệch mặt trang

1. **Câu hỏi mạch 4.** Mục 0 điểm 8 và cột cuối hàng 4 của bảng mạch ghi "cách nào gấp đôi $y_\rho$". Mục 8 ghi phương án (b) "thêm liên kết từ trang gần $T$". Mặt trang `s04-09` lại là "cách nào tăng được $y_\rho$", phương án (b) "xin liên kết D → Y". Cần sửa ba chỗ trong kế hoạch.
2. **Mục 5, bảng hình:** `hinh-5-18-slide.svg` ghi dùng ở `s01-11` và `s06-01`, nhưng `s06-01` nay dùng `hinh-5-18-hang-cot-slide.svg`.
3. **Câu hỏi trung tâm** không có trong mục 0 hay mục 1 của kế hoạch chung. Nên thêm một dòng chép đúng câu hỏi và ba câu con, để kế hoạch đọc độc lập được.
4. **§16, dòng #87** vẫn ghi "▶ `s06-05` … không hình". §17 đã thay, nhưng nên đánh dấu dòng cũ là đã thay.

---

## 4. Đề xuất (theo mức giúp sinh viên tự kể lại)

**Ưu tiên 1: chỗ "không rút ra được"**

1. **Thống nhất chỉ số $\Delta$ (`s02-05`, `s04-06`, `s02-08`).** Dùng một quy ước cho mọi bảng chạy tay: hàng $t$ ghi $\lVert r^t-r^{t-1}\rVert_1$, trùng hàng "dừng".
   - `s02-05`: giữ nguyên số; tiêu đề cột ghi $\Delta_{t-1}$, một đơn vị KaTeX.
   - `s04-06`: dời cột xuống một hàng: hàng 0 "—", hàng 1 $\tfrac45$, hàng 2 $\tfrac4{25}$, hàng 3 $\tfrac{16}{125}$, hàng 74 $\Delta_{73}<10^{-8}$. Bỏ $\tfrac{176}{1875}$. Tôi đã kiểm lại $\lVert\rho^3-\rho^2\rVert_1=\tfrac{48}{375}=\tfrac{16}{125}$ từ các hàng của bảng.
   - `s02-08`: dưới $\tfrac4{25}$ của dòng thế số thêm `\underbrace` có nhãn "$\Delta_1$, hàng $t=2$". Công thức hiển thị không tính vào số đếm.
2. **Mạch 3: một trang phản ví dụ có hình, câu hỏi chuyển sang ▶ (−1 trang).**
   - *Gộp `s03-03` và `s03-04`* thành trang "Bù nút cụt phải chia đều", không còn câu hỏi.
     - Hình nhỏ: đồ thị bốn trang bỏ C → A, C viền nét đứt, nhãn "C cụt", góc hình "β = ½". Từ C có hai cụm mũi tên: nét liền tới cả bốn trang, nhãn "chia đều"; nét chấm chỉ về trang của chủ đề, nhãn "theo v", có thêm nhãn "nửa sang A" ở mũi tên chấm vào A.
     - Bảng đối chứng giữ nguyên, ô "?" điền sẵn $\tfrac{18}{47}$, viền đậm cạnh $\tfrac3{10}$.
     - Hai dòng chữ: "Trộn hai chủ đề, điểm của A:" và "**Kết luận:** cùng $\beta$, bù nút cụt chia đều."
     - Ước khoảng 24–28/30; cần đo lại.
   - *`s03-02`:* đổi nhãn `\underbrace` từ "$\forall q$" thành "$\bar M$ chung", để `s03-04` (hay trang gộp) gọi đúng tên bước.
   - *▶ `s03-06`:* đổi fragment khẳng định thành câu hỏi của mạch: "**Câu hỏi:** trang nào đứng đầu khi trộn? (a) C, đầu $R[1]$; (b) B, D, đầu $R[2]$; (c) A." Lời giải ở fragment *xếp hạng*. Hiểu nhầm nhắm tới: trộn thì trang đứng đầu một chủ đề thắng. Cập nhật mục 0 điểm 8 và mục 8.
   - *$\beta=\tfrac12$:* nhãn "β = ½" trên hình là đủ. Lý do (cho phân số gọn) để ở ghi chú diễn giả.
3. **`s04-02`: cho thấy vì sao nhân $\tfrac{25}9$.**
   - Viết số hạng (1) trong công thức hiển thị thành $\frac{x}{1-\beta^2}=x+\beta^2x+\beta^4x+\dots$, gắn nhãn "mỗi vòng giữ $\beta^2$".
   - Trên thanh, chia đoạn (1) thành các khúc giảm dần 0,037 | 0,024 | 0,015 | … (tổng 0,104).
   - Đổi nhãn cung ở `s04-01` thành "giữ β² = 0,64".

   Mọi nhãn ≤ 5 âm tiết; chữ trên trang không đổi (28/30).
4. **`s02-08`: giải thích hệ số (1).** Thêm vào công thức hiển thị $\frac{\beta}{1-\beta}=\beta+\beta^2+\dots$. Đổi legend (1) thành "cộng các vòng sau", cùng độ dài với nhãn cũ.
5. **`s06-09`: nguồn của $\lambda_2$.** Nối vào công thức hiển thị: "khối A, B, D có vết 7, hai nghiệm trên cộng lại 5, nên $\lambda_2=7-5=2$; hàng C cho 1, hàng E cho 0". Tôi đã kiểm: khối $\begin{pmatrix}3&1&2\\1&2&0\\2&0&2\end{pmatrix}$ có vết 7 và hai trị riêng $4{,}791$, $0{,}209$. Chữ trong công thức không tính; trang giữ 39/40.

**Ưu tiên 2: trực quan, trình tự, liên kết**

6. **`s02-09` và `s04-08`: ba trường hợp có nhãn.** Thay hàng cũ, không thêm chữ:
   - `s02-09`: "tốt nhất | 1"; "xấu nhất, bảo đảm $\varepsilon$ | 86"; "thường gặp, bốn trang | 20–23 (B, D: 21)". Bỏ hàng "xấu nhất | $K$", vì $K$ đã ở Đầu vào.
   - `s04-08`: gộp thành một hàng "Số vòng | tốt nhất 1; ví dụ 74; xấu nhất 86".
7. **`s06-08`: ý *kết thúc*.** Thay bằng "*kết thúc:* $h$ là bước $t$ của lặp lũy thừa trên $LL^{\mathsf T}$, chưa phải giới hạn." Trang đang 40/40, nên chuyển "không lập $LL^{\mathsf T}$" xuống ghi chú diễn giả.
8. **`s06-05`: nối với `s01-11` và với $N(cz)=N(z)$.** Lớp 4 thêm nhãn "$h^1=(6,3,1,4,0)/6$", như `s06-06` đã ghi $h^2=\tfrac1{29}(29,12,1,20,0)$. Sinh viên sẽ thấy ngay chuẩn hóa không đổi hướng véc-tơ, đúng bước duy trì ở `s06-08`.
9. **`s06-00`: liên kết 5 → 6.** Câu dẫn mới: "Ba phương pháp trước cho mỗi trang một điểm; trang danh mục cần hai: trung tâm và uy tín." (19 âm tiết).
10. **`s01-12`: ô vai trò** (≤ 6 chữ):
    - Google: "nhãn: liên kết người dùng đăng". Câu này nối với vùng "tác động được" của `s01-08` và với `s05-06`.
    - WTF: "trung tâm: vòng tin cậy". Ghi chú §1.3 gọi vòng tin cậy là bên trỏ đi, tài khoản được gợi ý là bên uy tín.

    Đo lại; hiện 36/40.
11. **`s05-02`:** đổi legend (1) thành "PageRank trừ TrustRank", nhãn này đúng cả khi âm. Trên `s05-01`, cạnh nhãn "không đến từ T" ở Y thêm "s > 0".
12. **`s04-10`:** nếu đo cho phép, nối lời giải với giả thiết: "(b): $y_\rho$ chỉ tăng theo $x_\rho$; T phải không trỏ vào cụm." Nếu vượt 30, đặt vế sau thành nhãn hình trên trục số.
13. **Thống nhất chữ:** `s07-01` và `s07-03` viết "bù chia đều" thay "bù theo $u$". `s07-03` chép đúng câu hỏi trung tâm của `s01-05`.
14. **Kế hoạch chung:** sửa bốn chỗ ở mục 3.3.

**Ngân sách trang**

| Thay đổi | Trang |
|---|---|
| Gộp `s03-03` và `s03-04` thành một trang có hình (đề xuất 2) | −1 |
| Mọi đề xuất khác: sửa trên trang sẵn có, chữ thêm nằm trong công thức hiển thị hoặc nhãn hình ≤ 5 âm tiết | 0 |
| **Tổng** | **71 → 70** (trần 72) |

Mạch 3 còn 8 trang. Trang được dùng lại cho câu hỏi là ▶ `s03-06`, có fragment, nên không cần trang lời giải riêng.

---

## 5. Chấm điểm

Mục Kể lại làm được đầy đủ ý 1, và ý 2 cho cả năm phương pháp. Còn hai loại chỗ thiếu:
- *Cơ chế phản ví dụ của mạch 3* (`s03-03`, `s03-04`) và cách đọc $\Delta$ trên hai bảng chạy tay. Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9.
- *Ý 3:* còn thiếu ở $\beta/(1-\beta)$, $1/(1-\beta^2)$ và $\lambda_2$, nên "Liên kết ví dụ–toán" dưới 9.

So với vòng 2:
- "Mạch dẫn dắt" lên nhờ `s01-05`, `s04-10` và `s07-03`.
- "Trực quan hóa" lên nhờ hình hiện dần ở `s02-05` và `s06-05`.
- "Hiểu trực quan thuật toán" tăng nửa điểm.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9,0 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Bù nút cụt và bước dịch chuyển", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 3 "Bù nút cụt và bước dịch chuyển", Bài 03 (bản sau chỉnh sửa vòng 2)

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md` (báo cáo vòng 2), `storyboard-chung.md` và §2.4, §3 của `ghi-chu.md`. Mã trang viết tắt `s03-xx` cho `lec03-s03-xx`.

Tôi đã tính lại mọi số trên mặt trang và trong mô tả hình:
- bảng `s03-03`: $\delta$, $r_{\mathrm A}$, $r_{\mathrm B}$, $\Delta=\tfrac18,\tfrac1{32},\tfrac1{128}$;
- bảng `s03-08`: $z$, $r$, $\Delta=\tfrac15,\tfrac2{25}$;
- cột chồng của `s03-06`: $\tfrac1{10}+\tfrac1{20}+\tfrac1{20}=\tfrac15$ và $\tfrac16+\tfrac1{10}=\tfrac4{15}$;
- cột C của bẫy C ở `s03-09`: $0{,}42$; $0{,}51$; $0{,}565$;
- dãy $\Delta_t$ của đồ thị đường: $\tfrac8{15}\cdot0{,}8^t$;
- sai số của đồ thị đường $\tfrac8{27}\cdot0{,}8^t$ (véc-tơ lệch $(1,-2,1)$ là véc-tơ riêng ứng với $-1$) và của bốn trang $\tfrac17\cdot0{,}4^t$, bằng $\tfrac4{175}$ ở vòng 2;
- hai lần chạy ở `s03-11`: khoảng cách $\tfrac43\to\tfrac{16}{15}\to\tfrac{64}{75}$; với $\beta=1$ khoảng cách giữ $\tfrac43$;
- các số vòng 66, 86, 118 và $\tau\approx1{,}11\cdot10^{-7}$.

**Tất cả đều đúng.**

---

## 1. Kể lại như sinh viên

*(Đóng vai sinh viên học lần đầu, chỉ đọc "Mặt trang" và hình dự kiến.)*

### 1.1. Ý đồ của phần này

Ở mạch 2, phép lặp hỏng trên ba đồ thị:
- trên C cụt, mỗi vòng mất điểm (hình `s03-01`: "mạch 2: mất 1/4");
- trên bẫy C, C hút gần hết điểm ("C: 205/288");
- trên đồ thị đường, phép lặp dao động mãi ("vẫn Δ = 2/3").

Lead `s03-00` và dải tình trạng ba ô ở `s03-05` cho em thấy cả ba chỗ hỏng. Mạch này sửa bằng hai thay đổi trong cách đi của người lướt: ở nút cụt thì chọn đều một trang, và thỉnh thoảng dịch chuyển tới một trang bất kỳ. Sau đó mạch chứng minh mọi đồ thị có một điểm cố định, và cho biết trước phải chạy bao nhiêu vòng.

**Kể lại được.** Chỗ hở nhỏ: lead viết "có *một* điểm cố định". Chữ "đúng một", tức tính duy nhất, chỉ xuất hiện ở `s03-10`.

### 1.2. Từng phương pháp

**(a) Bù nút cụt (`s03-01` … `s03-04`): kể lại được đầy đủ.**
- *Ý tưởng:* người lướt ở nút cụt chọn đều một trang, nên điểm ở nút cụt được chia đều thay vì mất (câu Trực quan mới, dải hình "1/16 mỗi trang").
- *Các bước:* gom điểm các nút cụt thành $\delta$; chia điểm theo liên kết như mạch 2; cộng $\delta/n$ cho mọi trang.
- *Vì sao giải được:* mọi cột của $\bar M$ tổng 1, nên tổng luôn bằng 1. Bóng mờ $\tfrac34,\tfrac{13}{24},\tfrac{19}{48}$ cho thấy nếu không bù thì mất bao nhiêu. Nhãn "Δ ÷ 4 mỗi vòng" cho em tin dãy có giới hạn.
- *Khác mạch 2:* chỉ thay hàm con; mỗi vòng thêm $2n$ phép toán.
- Chỗ vướng nhỏ ở `s03-03`: lớp *chia điểm* ghi "tổng 3/4: mất". Em suýt đọc thành "mất 3/4", trong khi `s03-01` ghi "mất 1/4". Bóng mờ ở vòng 2, 3 là tổng của *lần chạy không bù*, không phải tổng sau bước *chia điểm* của lần chạy có bù (bằng $\tfrac{35}{48}$ ở vòng 2). Nếu hình không ghi nhãn "không bù", em dễ lẫn hai thứ này.

**(b) Bước dịch chuyển, tức PageRank (`s03-05` … `s03-09`)**
- *Ý tưởng:* với xác suất $1-\beta$, người lướt nhảy tới một trang chọn đều, nên không kẹt mãi trong bẫy, cũng không giữ mãi một nhịp.
- *Các bước (`s03-07`):* tính $\delta$; chia điểm được $z$; tính phần chung $c$, gồm phần (2) và phần (3) của $F$; nhân $z$ với $\beta$ rồi cộng $c$. Việc "dòng 3 gộp những phần nào của $F$" giúp em nối listing với công thức có màu.
- *Vì sao phá bẫy:* mỗi trang nhận ít nhất $(1-\beta)/n$; dải năm ô "mỗi bước: 1/5", "≈ 1 lần mỗi 5 bước". **Nhưng con số $1/5$ lấy từ đâu thì không rút ra được từ trang chiếu (`s03-05`):** trang và hình không ghi $\beta=\tfrac45$. Giá trị này chỉ xuất hiện ở `s03-06`.
- *Vì sao phá chu kỳ:* hai hàng vị trí "B A B C B A" và "B A B **B** A B". Em tự thấy được B rơi vào bước lẻ sau lần nhảy, nhưng phải tự đánh số bước. Hình chưa có hàng chỉ số bước 0–5 và chưa có nhãn "B: bước chẵn" / "B: cả bước lẻ".
- *"Sửa bẫy" nghĩa là gì:* nhãn "C vẫn cao nhất", "A, B, D > 0" ở `s03-09` trả lời được. Kể lại được.
- *Khác phép bù:* "$\beta=1$: trở lại MỘT-VÒNG-BÙ". Kể lại được.
- *Chạy tay `s03-08`:* làm theo được. Lớp "nộp 1/5", "chia đều 1/20", "7/20: về gần 1/4" cho em hình ảnh đánh thuế. Có một chỗ: ô "$\tfrac3{10}+\tfrac1{20}$" không cho thấy $\tfrac3{10}=\tfrac45\cdot\tfrac38$. Em phải tự đoán phép nhân với $\beta$.
- *Chỗ dễ hiểu sai (`s03-06`, `s03-03`, `s03-09`):* tổng trên đỉnh cột C cụt ở `s03-06` là "1/5", "4/15". Bộ số này trùng giới hạn của phép bù ở `s03-03`, $(\tfrac15,\tfrac4{15},\tfrac4{15},\tfrac4{15})$. Thế mà `s03-09` lại cho $r^*=(\tfrac5{24},\tfrac{19}{72},\dots)$. Em sẽ hỏi: "$F$ tới $r^*$ sau một vòng à? Sao $r^*$ lại khác?" Không trang nào nói đây là trùng hợp và đó chỉ là $r^1$.

**(c) Định lý co (`s03-10`, `s03-11`)**
- *Ý tưởng:* mỗi vòng, khoảng cách tới $r^*$ còn không quá $\beta$ lần. Hình hai lần chạy ($\tfrac43\to\tfrac{16}{15}\to\tfrac{64}{75}$, hàng mờ "β = 1: không co") cho em nghĩa của chữ "co". Kể lại được.
- *Số 2:* "$\le\lVert r^0\rVert_1+\lVert r^*\rVert_1=2$". Kể lại được (mỗi phân phối có chuẩn 1).
- *Có nghiệm:* hệ $(\mathrm I-\beta\bar M)r=(1-\beta)u$, ma trận vuông khả nghịch. Kể lại được, dù bước "$v=\beta\bar Mv$" bị nhảy qua.
- *Vì sao $\bar M\ge0$, cột tổng 1 kéo theo $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$ khi $v$ có cả thành phần âm lẫn dương:* **không rút ra được từ trang chiếu (`s03-11`).** Chú giải (1) chỉ nêu điều kiện, không nêu cơ chế (chia hết, trái dấu thì triệt nhau).
- *Gạch "Phân phối, tốc độ":* gạch dùng "$r^t\to r^*$" trước, rồi mới viết bất đẳng thức chứng minh điều đó. Em đọc thấy như lập luận vòng.
- *Hình `co-l1`:* ba đường "co đúng β" (xấu nhất), "× 0,4: nhanh hơn", "r² chạy tay" đã rõ. Nhưng chấm "mọi trang cụt: 1 vòng" đặt trên trục log của *sai số*, mà sai số trong trường hợp đó bằng 0, không vẽ được trên thang log. Em không hiểu chấm ấy đo gì.

**(d) Ngưỡng dừng (`s03-12`)**
- Hệ số $\tfrac{\beta}{1-\beta}=\beta+\beta^2+\cdots$ và câu Trực quan "quãng tới $r^*$ không quá tổng các bước sau": kể lại được.
- *Vì sao $\Delta_{t+k}\le\beta^k\Delta_t$:* công thức có trên trang, nhưng **lý do không rút ra được (`s03-12`)**. Trang không nói mỗi bước là khoảng cách giữa hai điểm liền nhau, và $F$ co khoảng cách đó.
- *"Dừng ở vòng 21, cận cho 86" và "118 vòng":* với sai số $\varepsilon$ bằng bao nhiêu thì **không rút ra được (`s03-12`).** Trang không ghi $\varepsilon=10^{-8}$; vạch $10^{-8}$ chỉ có ở hình `s03-10`.
- *Tổng thời gian của PAGERANK:* em phải tự ghép "118 vòng" ở `s03-12` với "$4n+m$" ở `s03-07`.

### 1.3. Từng công thức chính

| Công thức (trang) | Em kể lại được | Chỗ hổng |
|---|---|---|
| $\delta=\sum_{j\in\mathcal D}r_j$; $\bar M=M_0+u\mathbf 1_{\mathcal D}^{\mathsf T}$ (`s03-01`) | tổng điểm ở nút cụt; cột nút cụt đổi thành $u$ (hình ma trận) | — |
| $\bar Mr=(1)\,M_0r+(2)\,\delta u$ (`s03-01`) | (1) đi theo liên kết; (2) điểm nút cụt chia đều | — |
| $4n+m$ (`s03-02`, `s03-07`) | $2n+m$ của mạch 2, cộng $n$ cho tổng nút cụt và $n$ cho bù | — |
| $F(r)_i=(1)+(2)+(3)$ (`s03-06`) | (1) theo liên kết, nhân $\beta$; (2) bù, nằm trong nhánh $\beta$; (3) dịch chuyển, như nhau ở mọi trang | tổng "1/5, 4/15" trùng giới hạn của phép bù, dễ hiểu sai |
| $c=((1-\beta)+\beta\delta)/n$ (`s03-07`) | gộp (2) và (3) | — |
| $F(r)=\beta\bar Mr+(1-\beta)u$, tổng $\beta\cdot1+(1-\beta)\cdot1$ (`s03-09`) | trộn người lướt có bù với người nhảy đều; tổng bằng 1 | — |
| "mỗi bước 1/5, ≈ 1 lần mỗi 5 bước" (`s03-05`) | tần suất nhảy $1-\beta$, nên khoảng cách trung bình giữa hai lần nhảy là $1/(1-\beta)$ | **$\beta=\tfrac45$ không có trên trang** |
| $\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1$ (`s03-10`) | sau một vòng, khoảng cách còn không quá $\beta$ lần; hình hai lần chạy | — |
| $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$ (`s03-11`) | điều kiện $\bar M\ge0$, cột tổng 1 | **cơ chế không rút ra được** |
| $\lVert r^t-r^*\rVert_1\le\beta^t\cdot2$ (`s03-10`) | co $t$ lần; số 2 là tổng hai chuẩn | — |
| $\lVert r^{t+1}-r^*\rVert_1\le\tfrac{\beta}{1-\beta}\Delta_t$ (`s03-12`) | (1) $\beta+\beta^2+\cdots$; (2) đo được | **vì sao $\Delta_{t+k}\le\beta^k\Delta_t$ không rút ra được** |
| $\tau=(1-\beta)\varepsilon/\beta$ (`s03-12`) | đổi vế công thức trên | **"21", "86", "118" ứng với $\varepsilon$ nào: không có trên trang** |

---

## 2. Đề xuất vòng 2: đã làm gì và tốt đến đâu

| Đề xuất (`nhan-xet-truoc.md`) | Trang | Đã làm | Đánh giá |
|---|---|---|---|
| §3.1 Lead nêu ba chỗ hỏng; dải tình trạng; ô "vẫn Δ = 2/3" | `s03-00`, `s03-05`, `s03-09` | **Làm đủ** | Tốt; giờ sinh viên nêu được ý đồ. Lead nên viết "đúng một" |
| §3.2 "5 bước": nhãn "mỗi bước: 1/5", dải năm ô, việc $\beta=0{,}85$ | `s03-05` | **Làm đủ** | Tốt; thiếu nhãn $\beta=\tfrac45$ (mục 3, điểm 1) |
| §3.3 Hai hàng vị trí phá nhịp chẵn lẻ | `s03-05` | **Làm phần chính.** Hai dãy vị trí đúng | Thiếu hàng chỉ số bước và hai nhãn chẵn/lẻ; hình `s03-05` thành quá tải (mục 3, điểm 1) |
| §3.4 `co-l1`: sửa nhãn, đường $0{,}85$, chấm $r^2$, trường hợp tốt nhất, lý do số 2 | `s03-10` | **Làm đủ.** Số 2 viết thành $\lVert r^0\rVert_1+\lVert r^*\rVert_1$, tốt hơn đề xuất "1+1" | Chấm "mọi trang cụt" đặt sai trục (mục 3, điểm 4) |
| §3.5 Hình hai lần chạy; dòng hệ $(\mathrm I-\beta\bar M)r$; cơ chế $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$ | `s03-11` | **Hai trên ba.** Hình và hàng "β = 1" có; dòng Có nghiệm có | Hình chỉ ghi khoảng cách, chưa vẽ hai véc-tơ và đường đứt $r^*$; cơ chế "trái dấu thì triệt" chưa có (mục 3, điểm 2) |
| §3.6 Mắt xích Hệ quả: công thức $\Delta_{t+k}$, Trực quan, dòng bốn trang có $\tau$ | `s03-12` | **Một phần.** Công thức và Trực quan có | Công thức không kèm lý do; $\varepsilon=10^{-8}$ vẫn vắng (mục 3, điểm 3) |
| §3.7 Mô tả lớp hình hai trang ▶ | `s03-03`, `s03-08` | **Làm đủ** | Lớp "nộp 1/5" ở `s03-08` tốt; hai nhãn nhỏ ở `s03-03` cần sửa (mục 5) |
| D4 Nhãn *đo thay đổi* cho ô $\Delta$ | `s03-03`, `s03-08` | **Làm** (nhãn kép) | Đạt |
| D5 Dòng Nhắc lại LẶP-LŨY-THỪA | `s03-07` | **Làm**, 38/40 | Đạt |
| D7 "118 vòng × $(4n+m)$" | `s03-12` | **Không làm** | Đây vẫn là chỗ lệch bước đánh giá (mục 4) |
| §5 `s03-01`: câu Trực quan người lướt; việc "C và D cùng cụt" | `s03-01` | **Làm** | Tốt; việc giờ có đáp án không in sẵn |
| §5 `s03-04`: ghi chú diễn giả trỏ lại hình | `s03-04` | Làm (#51) | Đạt |
| §5 `s03-05`: "không cụt: bù = 0" | `s03-05` | Làm | Tốt. Nên thêm "tới 1" sau "205/288" (mục 5) |
| §5 `s03-06`: tổng trên đỉnh cột C cụt | `s03-06` | Làm | Làm lộ ra một trùng hợp gây hiểu sai (mục 3, điểm 5) |
| §5 `s03-07`: việc "dòng 3 gộp những phần nào" | `s03-07` | Làm | Tốt |
| §5 `s03-09`: "C vẫn cao nhất; A, B, D > 0" | `s03-09` | Làm | Tốt |
| §5 `s03-10`: câu Trực quan "còn không quá β lần" | `s03-10` | Làm | Tốt |
| §5 `s03-11`: hai đáp án ở ghi chú diễn giả; hàng "β = 1" | `s03-11` | Làm | Tốt |
| §5 `s03-13`: nhãn "X: nút cụt" | `s03-13` | Làm | Tốt |

**Tóm lại:** gần hết đề xuất vòng 2 đã thực hiện, phần lớn làm tốt. Lead và dải tình trạng làm ý đồ của mạch rõ hẳn. Hình hai lần chạy cho chữ "co" một hình ảnh. Hai bộ lớp ▶ đã có nội dung. Còn bốn chỗ chưa tới nơi:
- cơ chế của $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$;
- lý do của $\Delta_{t+k}\le\beta^k\Delta_t$;
- giá trị $\varepsilon$ ở `s03-12`;
- tổng thời gian.

Có thêm hai chỗ mới phát sinh từ chính các sửa đổi: hình `s03-05` quá tải, và chấm "mọi trang cụt" ở `s03-10`.

---

## 3. Chỗ cần sửa trước hết

Mỗi điểm ứng với một chỗ "không rút ra được" hoặc dễ hiểu sai ở mục 1. Không điểm nào thêm trang.

1. **`s03-05`: hình quá tải, thiếu $\beta$, thiếu chỉ số bước.** Hình hiện có sáu mảng: dải tình trạng, bẫy C, đồ thị đường nhỏ, nhánh của C, dải năm ô, đồ thị đường với hai hàng vị trí. Ở chiều rộng 390 px khó giữ chữ ≥ 16 px.
   - Bỏ ô đồ thị đường nhỏ bên trái. Chuyển nhãn "vẫn Δ = 2/3" lên đồ thị đường bên phải, cạnh hàng không nhảy. Dải tình trạng đã ghi "đường: chưa".
   - Thêm thẻ "β = 4/5" trên nhánh của C (4 âm tiết), để "mỗi bước: 1/5" có nguồn gốc.
   - Hai hàng vị trí: thêm hàng chỉ số "bước 0 1 2 3 4 5". Hàng trên nhãn "B: bước chẵn", hàng dưới nhãn "B: cả bước lẻ", cùng tia nhảy đứt ở bước 3. Nhãn chung giữ "hết nhịp chẵn lẻ".
   - Số đếm không đổi (27/30), vì mọi nhãn ≤ 5 âm tiết.

2. **`s03-11`: cơ chế "không giãn" và hình hai lần chạy.**
   - Trong `co-hai-lan-chay-slide.svg`, vẽ hai véc-tơ thành ba cột mỗi vòng, không chỉ khoảng cách:
     - lần chạy $x$: $(\tfrac23,0,\tfrac13)\to(\tfrac1{15},\tfrac{13}{15},\tfrac1{15})\to\cdots$;
     - lần chạy $y$: $(0,\tfrac23,\tfrac13)\to(\tfrac13,\tfrac13,\tfrac13)\to\cdots$;
     - đường đứt $r^*=(\tfrac7{27},\tfrac{13}{27},\tfrac7{27})$ nhãn "cả hai tới đây" (vòng 2 đã đề xuất, chưa có).
   - Thêm ô nhỏ góc hình "vì sao không giãn", trên đồ thị đường:
     - một đơn vị điểm ở A ($+1$) và một ở C ($-1$), tức $v=(1,0,-1)$;
     - sau một lần chia điểm cả hai đổ vào B, $+1-1=0$;
     - nhãn "chia hết", "trái dấu: triệt", "2 → 0".
   - Ô này cho thấy: điểm của mỗi trang chia hết cho các đích nên không tăng; hai phần trái dấu gặp nhau thì triệt nên chỉ giảm. Đó là cơ chế của chú giải (1). Nhãn hình ≤ 5 âm tiết, trang giữ 48/50.
   - Đảo gạch cuối thành "*Tốc độ, phân phối:* $\lVert r^{t+1}-r^*\rVert_1\le\beta\lVert r^t-r^*\rVert_1$, quy nạp; mọi $r^t$ là phân phối (MĐ) và $r^t\to r^*$, nên $r^*$ là phân phối." Số đếm gần như giữ nguyên; hết cảm giác lập luận vòng.

3. **`s03-12`: lý do của $\Delta_{t+k}\le\beta^k\Delta_t$, giá trị $\varepsilon$, tổng thời gian (trang 40/40).**
   - Thay công thức hiển thị bằng $\Delta_{t+1}=\lVert F(r^{t+1})-F(r^t)\rVert_1\le\beta\,\Delta_t$. Công thức tự nói lý do (co áp cho hai điểm liền nhau) và không tính số đếm.
   - Đưa $\tau$ thành công thức hiển thị $\tau=\tfrac{1-\beta}{\beta}\varepsilon\ \Rightarrow\ \lVert r-r^*\rVert_1\le\varepsilon$, bớt khoảng 5 chữ.
   - Dòng số liệu: "Bốn trang, $\varepsilon=10^{-8}$, $\tau=\varepsilon/4$: dừng ở vòng 21; cận: 86." Thêm $\varepsilon$, bỏ "cho".
   - Kết luận: "**Kết luận:** $\beta=0{,}85$: tới 118 vòng, mỗi vòng $4n+m$." Dòng này gộp số vòng với chi phí một vòng thành thời gian của PAGERANK (D7 vòng 2).
   - Ước tính 37–39/40; đo lại bằng `deck_lint.py`.

4. **`s03-10`: chấm "mọi trang cụt: 1 vòng" đặt sai trục.** Trục tung là sai số $\lVert r^t-r^*\rVert_1$. Khi mọi trang là nút cụt thì $r^0=u=r^*$, sai số bằng 0, không có điểm trên thang log.
   - Chuyển thành thẻ ngoài khung đồ thị: "tốt nhất: 1 vòng" kèm hình nhỏ bốn nút không cạnh.
   - Ba đường còn lại thêm nhãn bậc: "xấu nhất" cho đường của đồ thị đường, "thường gặp" cho đường bốn trang.
   - Như vậy bước đánh giá có đủ tốt nhất / xấu nhất / thường gặp trên một hình. Nhãn hình không tính số đếm (29/30).

5. **`s03-06` và `s03-09`: trùng hợp $r^1=(\tfrac15,\tfrac4{15},\dots)$ trên C cụt.**
   - Ở `s03-06`, đặt tên nhóm cột C cụt là "C cụt: vòng 1" (nhãn hình).
   - Ở ô C cụt của `truoc-sau-slide.svg` (`s03-09`), thêm nhãn "r* ≠ giới hạn bù" (5 âm tiết) cạnh đường đứt $r^*=(\tfrac5{24},\tfrac{19}{72},\dots)$.
   - Ghi chú diễn giả `s03-09` nói rõ: $F(u)$ trùng giới hạn của phép bù chỉ là trùng hợp; phần dịch chuyển kéo $r^*$ về gần $\tfrac14$ thêm. Hai trang giữ số đếm.

---

## 4. Kiểm trình tự NT-DSFA-14

Trình tự tổng thể đúng:
- **Cải tiến 1:** vấn đề (dải "mất 1/4") và ý tưởng `s03-01` → mã giả `s03-02` → chạy tay `s03-03` ngay sau → đánh giá `s03-04` (bất biến cột tổng 1; chi phí ở `s03-02`).
- **Cải tiến 2,** lặp lại từ ý tưởng: lời giải và ý tưởng `s03-05`, định nghĩa `s03-06` → mã giả `s03-07` → chạy tay `s03-08` ngay sau → đánh giá `s03-09` … `s03-12`.
- **Bài tập cuối mạch** `s03-13`.
- Không có đoạn mã trên trang chiếu; ứng dụng không nhắc lại. Chạy tay hiện dần theo nhãn bước, fragment chỉ thêm. Hàm con có tên; hàm gọi có dòng Nhắc lại.

Các chỗ còn lệch:

| # | Chỗ lệch | Trang | Mức | Đề xuất |
|---|---|---|---|---|
| D1 | **Đánh giá thời gian chưa ghép.** Chi phí một vòng ($4n+m$) và số vòng (86, 118) nằm ở hai trang; thời gian của PAGERANK không xuất hiện ở đâu | `s03-07`, `s03-12` | cần sửa | Mục 3, điểm 3 (dòng Kết luận) |
| D2 | **Tốt nhất / xấu nhất / thường gặp chưa gọi tên;** trường hợp tốt nhất đặt sai trục | `s03-10` | cần sửa | Mục 3, điểm 4 |
| D3 | **Độ phức tạp đặt ở trang mã giả,** trước chạy tay | `s03-02`, `s03-07` | chấp nhận | Vòng rút gọn ghép "mã giả, độ phức tạp". Nên ghi một dòng vào mục 12 cho nhất quán |
| D4 | **Cải tiến 2 đi quá vòng rút gọn** (tính chất, định lý, chứng minh) | `s03-09` … `s03-12` | đã ghi ngoại lệ | Đạt (đầu mạch, `storyboard-chung.md` §0.3) |
| D5 | **Câu hỏi của mạch** ("sửa thế nào để hội tụ trên mọi đồ thị?") không đứng thành câu hỏi; trả lời nằm ở tiêu đề `s03-10` chứ không ở `s03-12` như bảng mạch ghi | `s03-00`, `s03-10`, `s03-12` | nhẹ | Sửa cột "Câu hỏi của mạch / trang trả lời" của bảng mạch thành `s03-10` (tiêu đề), `s03-12` (số vòng); hoặc ghi câu hỏi vào ghi chú diễn giả `s03-00` |
| D6 | **Trường hợp trung bình** không có | `s03-10` | chấp nhận | Với phép lặp này, "trung bình" không có nghĩa rõ. Ý "trên web 50–75 vòng" (MMDS) có thể vào ghi chú diễn giả `s03-12` |
| D7 | **`storyboard-chung.md` chưa đồng bộ với trang** | §4 bảng công thức trung tâm, §4 bảng listing | cần sửa | Xem mục 5, gạch cuối |

---

## 5. Góp ý khác theo trang (góc nhìn sinh viên)

- **`s03-00`.** Lead: "có đúng một điểm cố định" (21 âm tiết). Tính duy nhất là một nửa của kết quả chính.
- **`s03-03`.**
  - Đổi nhãn lớp *chia điểm* "tổng 3/4: mất" thành "còn 3/4", cho cùng chiều với "mất 1/4" của `s03-01`.
  - Bóng mờ mang nhãn "không bù" một lần.
  - Còn 10 chữ dư (20/30), có thể thêm vào dòng cuối "kiểm: $\delta=\tfrac4{15}$, A: $\tfrac2{15}+\tfrac1{15}=\tfrac15$" để sinh viên tự tin vào giới hạn, không chỉ nhận nó.
- **`s03-05`.** Nhãn "C: 205/288" thành "C: 205/288, tới 1". Câu hỏi hỏi "về lâu dài", còn $\tfrac{205}{288}$ chỉ là vòng 3.
- **`s03-08`.**
  - Đổi tiêu đề cột "$r_{\mathrm A}$; $r_{\mathrm B}=\dots$" thành "$\beta z+c$: A; B = C = D". Ô vòng 1 viết "$\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac7{20}$", để thấy rõ phép nhân với $\beta$ của dòng 4 trong listing. Trang đang 10/30 nên còn nhiều chỗ.
  - Nhãn lớp 3 "nộp 1/5" nên thành "giữ 4/5, nộp 1/5", và hộp quỹ "1/5 ÷ 4 = 1/20". Như vậy rõ là nộp $\tfrac15$ *điểm của mình*, không phải nộp $\tfrac15$ tuyệt đối.
  - Hàng 1 trùng dòng thay số của `s03-06`. Có thể chấp nhận (NT23), nhưng ghi chú diễn giả nên nói "vòng 1 đã tính ở trang trước", để giảng viên đi nhanh qua lượt 1–3.
- **`s03-09`.** Ở ô đồ thị đường, thêm nhãn "× 4/5 mỗi vòng" cạnh dãy $0{,}53$; $0{,}43$; $0{,}34$. Nhãn này báo trước Định lý co ở trang sau, và nối với đường "co đúng β" của `s03-10`.
- **`s03-10`.**
  - Đường $2\cdot0{,}85^t$ nên có nhãn "0,85: thường dùng". Nếu không, sinh viên không biết vì sao `s03-12` chọn $0{,}85$.
  - Đây là giá trị tham số, không phải ứng dụng, nên không trái quy tắc "ứng dụng chỉ ở mạch 1"; tên tham số vẫn chỉ ở ghi chú diễn giả.
- **`s03-11`.** Gạch Có nghiệm: nếu còn chỗ (48/50), chèn "$v=\beta\bar Mv$ nên" trước "$\lVert v\rVert_1\le\beta\lVert v\rVert_1$" (+2, thành 50/50).
- **`storyboard-chung.md` §4** đang lệch với trang. Người dựng deck có thể lấy nhầm:
  - Trực quan của `s03-01`, `s03-10`, `s03-12` còn là bản cũ: "Điểm nút cụt được chia đều, không mất"; "nhân tối đa β"; "Phần dịch còn lại …";
  - chú giải `s03-10` còn "≤ 2";
  - bảng listing ghi `s03-07` 25/40, trang ghi 38/40;
  - dòng thay số của `s03-12` có $\varepsilon=10^{-8}$ nhưng mặt trang không có.

---

## 6. Ngân sách trang (trần 72, NT-DSFA-16)

Báo cáo **không đề xuất thêm trang**. Mạch 3 giữ 14 trang; phần giảng giữ 71/72. Ước tính số đếm sau khi sửa (đo lại bằng `deck_lint.py`):

| Trang | Hiện tại | Sau đề xuất | Ghi chú |
|---|---|---|---|
| `s03-00` | 0 (lead 20 âm tiết) | 0 (21 âm tiết) | "đúng một" |
| `s03-03` | 20/30 | ~27/30 | thêm dòng kiểm giới hạn (tùy chọn) |
| `s03-05` | 27/30 | 27/30 | chỉ sửa hình; bớt một mảng hình |
| `s03-08` | 10/30 | ~14/30 | tiêu đề cột, ô vòng 1 |
| `s03-10` | 29/30 | 29/30 | chỉ sửa hình |
| `s03-11` | 48/50 | 48–50/50 | ô "trái dấu: triệt" trong hình; đảo gạch cuối; chèn "$v=\beta\bar Mv$" tùy chọn |
| `s03-12` | 40/40 | ~37–39/40 | $\tau$ thành công thức hiển thị; thêm $\varepsilon$; Kết luận ghép $4n+m$ |

Không thêm tệp hình mới. Chỉ sửa nội dung của `dich-chuyen-slide.svg`, `co-l1-slide.svg`, `co-hai-lan-chay-slide.svg`, `ba-phan-f-slide.svg`, `truoc-sau-slide.svg`, `bu-c-cut-run-*`, `pagerank-bon-trang-run-*`. Tôi đã tính tay các số mới ($F(x^0)=(\tfrac1{15},\tfrac{13}{15},\tfrac1{15})$, $F(y^0)=u$, $v=(1,0,-1)\mapsto0$); cần chạy lại bằng `diem_co_dinh.py`.

---

## 7. Chấm điểm

Bản này tiến bộ rõ:
- lead và dải tình trạng làm ý đồ của mạch đọc được ngay;
- hai cải tiến kể lại được bằng lời từ trang chiếu;
- hình hai lần chạy cho định lý co một hình ảnh;
- hai bộ lớp ▶ đã có nội dung.

Hai tiêu chí đầu vẫn ở 8,5 theo quy tắc chấm: mục Kể lại còn bốn chỗ "không rút ra được":
- `s03-05`: $\beta=\tfrac45$;
- `s03-11`: cơ chế $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$;
- `s03-12`: lý do của $\Delta_{t+k}\le\beta^k\Delta_t$;
- `s03-12`: giá trị $\varepsilon$.

Các chỗ này đều nhỏ, sửa được không tốn trang. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn hở ở chính các công thức đó và ở trùng hợp $r^1$ trên C cụt. "Trực quan hóa" bị trừ vì hình `s03-05` quá tải và chấm sai trục ở `s03-10`. "Từ lý thuyết đến thuật toán" bị trừ vì thời gian của PAGERANK chưa ghép (số vòng × chi phí một vòng). Sửa năm điểm ở mục 3 thì cả bảy tiêu chí có thể đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Phát hiện liên kết rác: TrustRank", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Phát hiện liên kết rác: TrustRank", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 4 (bản sau chỉnh sửa): Phát hiện liên kết rác, TrustRank

Tôi đã đọc mạch 4 trong `storyboard-mach.md`, nhận xét lần trước trong `nhan-xet-truoc.md`, phần chung trong `storyboard-chung.md`, và §1.2, §2.4, §4 của `ghi-chu.md`. Báo cáo không ghi ra tệp nào. Mã trang viết gọn `s04-xx`, tức `lec04-s04-xx`.

---

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-11`.)*

### 1. Ý đồ của phần này

Người làm rác dựng một cụm: trang đích Y và hai trang hỗ trợ P₁, P₂ trỏ qua lại với nhau, rồi chèn một liên kết bình luận từ C vào Y. Phần này phân tích điểm của Y và thấy hai điều. Thứ nhất, cụm nhân phần điểm từ ngoài vào lên. Thứ hai, khoảng hai phần ba điểm của Y (0,206 trên 0,310) đến từ bước dịch chuyển rơi vào cụm. Phần này cũng thấy một trang không tới được từ nơi dịch chuyển thì có điểm 0. Từ hai điều đó sinh ra TrustRank: chỉ dịch chuyển về các trang người kiểm đã xác nhận, rồi lan tin cậy theo liên kết. Sau đó phần này chạy tay TrustRank, đánh giá chi phí, cho thấy thêm trang hỗ trợ không còn giúp Y, và kết ở giới hạn: một ngưỡng bắt được Y thì bắt nhầm cả A, C. Đó là cầu sang khối lượng rác.

**Vì sao cần giải quyết?** Chỉ rút ra được một phần, và rút ra muộn. Ở `s04-02`, sinh viên thấy "Y: 0,310" nhưng không biết đó là điểm **cao nhất** đồ thị, gấp 3 lần A. Điều này chỉ lộ ra ở hàng "PageRank" của bảng chạy tay `s04-06`, tức trang thứ sáu của mạch. Phần "vì sao cần" ở đầu mạch thì không rút ra được từ trang chiếu (`s04-00`, `s04-01`, `s04-02`).

### 2. Các phương pháp xuất hiện

**(a) PageRank đều áp lên cụm, dùng làm đối chứng (`s04-01`, `s04-02`)**
- *Ý tưởng:* viết phương trình điểm của trang đích và trang hỗ trợ bằng cách đọc mũi tên trên hình, rồi giải ra $y$.
- *Từng bước:*
  - Y nhận ba dòng điểm: $x$ từ C, $\beta p$ từ mỗi trang hỗ trợ, và $b$ từ dịch chuyển.
  - Mỗi trang hỗ trợ nhận $\beta y/m$ từ Y, cộng $b$.
  - Điểm đi vòng Y → P → Y giữ lại phần $\beta^2$, nên được cộng dồn nhiều lần.
- *Vì sao là vấn đề:* thanh phân rã cho thấy hai phần ba điểm của Y đến từ dịch chuyển, và số hạng (2) có $m$.
- *Chỗ trống:*
  - Không rút ra được từ trang chiếu (`s04-02`) rằng **cụm khuếch đại bao nhiêu lần**. Tiêu đề trang là "Hệ số khuếch đại", nhưng không chỗ nào ghi $1/(1-\beta^2)=25/9\approx2{,}8$. Cũng không thấy $x\approx0{,}037$ biến thành $0{,}104$.
  - Câu "Trực quan." chỉ nói tỷ lệ hai phần ba. Nó không nói **vì sao phần dịch chuyển bị lợi dụng được**: phần (2) tăng theo $m$, và người làm rác tạo thêm trang hỗ trợ không tốn gì. Sinh viên phải tự nối $m$ trong công thức với ý này.

**(b) PageRank theo chủ đề, dịch chuyển về B, D, khi giả sử bỏ C → Y (`s04-03`)**
- *Ý tưởng:* trang không tới được từ nơi dịch chuyển thì có điểm 0.
- *Vì sao:* có dòng lý do "Vùng không có lối ra và nhận mọi dịch chuyển". Sinh viên vẫn phải tự suy ra bước cuối: tổng điểm bằng 1 nằm trọn trong vùng, nên ngoài vùng còn 0. Rút được, nhưng thiếu mắt xích cuối.
- *Khác (a):* rút được nhờ thẻ "dịch chuyển đều: 0,206" cạnh Y, cùng con số với ngoặc "dịch chuyển: 0,206" ở `s04-02`. Đây là móc nối tốt.
- *Chỗ trống:*
  - Cạnh C → Y bị gạch nhưng không có chữ nói đây là **giả sử** bỏ cạnh. Sinh viên có thể hiểu nhầm là TrustRank xóa cạnh (`s04-03`).
  - Vì sao mệnh đề cần điều kiện "không có nút cụt": không rút ra được ở `s04-03`. Phải đến `s04-07` mới có ví dụ 0,120.

**(c) TrustRank (`s04-04` … `s04-08`)**
- *Ý tưởng một câu:* lấy từ tiêu đề `s04-04`. Chỉ dịch chuyển về các trang đã kiểm, và tin cậy lan theo liên kết.
- *Từng bước:*
  1. Đặt $1/|T|$ trên mỗi trang của $T$, 0 ở trang khác.
  2. Gọi lại PageRank theo chủ đề.
  3. Mỗi vòng, mỗi trang chia điểm đều cho các trang nó trỏ tới, nhân $\tfrac45$.
  4. B, D được cộng thêm $\tfrac1{10}$.
  5. Tin cậy tiến một liên kết mỗi vòng: Y có điểm từ vòng 2, P₁ từ vòng 3.

  Phần lớn các bước rút được từ `s04-05` và `s04-06`.
- *Chỗ trống:*
  - **Nhãn cạnh sai hệ số** (`s04-06`). Nhãn C → Y là "½·⅕" = 1/10, nhưng $\rho^2_{\mathrm Y}=2/25$. Nhãn Y → P₁ là "½·2/25" = 1/25, nhưng $\rho^3_{\mathrm{P_1}}=4/125$. Cả hai thiếu thừa số $\tfrac45$. Sinh viên làm theo nhãn sẽ tính ra số khác bảng.
  - **Khi nào dừng:** không rút ra được (`s04-06`). Bảng nhảy từ vòng 3 sang "giới hạn". Cột $\Delta_t$ có, nhưng không có $\tau$ và không có số vòng. Con số 74 nằm ở `s04-08`, cách hai trang.
  - **Việc của sinh viên không làm được đúng lúc** (`s04-06`). Việc ghi "tính $\rho^2_{\mathrm Y}$ từ nhãn cạnh C → Y trước khi hàng 2 hiện". Nhưng nhãn đó lại hiện **cùng** hàng 2.
  - Bên trong PAGERANK-THEO-CHỦ-ĐỀ làm gì (chia điểm, bù nút cụt, dịch chuyển, đo thay đổi): phải nhớ lại `s02-04`. Trang `s04-05` chỉ ghi "như Thuật toán 04.4". Đây là số hiệu của ghi chú, không phải tên sinh viên thấy trên listing.
- *Vì sao giải được:* rút được từ `s04-09`. Công thức chồng gạch hai số hạng dịch chuyển, mũi tên ghi "$b=0$", và $y_\rho$ không còn $m$.
- *Khác PageRank:* chỉ khác $v$ (`s04-05`, trường hợp biên $T=V$). Rút được.
- **Chỗ trống quan trọng nhất của (c):** `s04-02` nói phần "từ ngoài" của Y là 0,104. TrustRank bỏ hai phần dịch chuyển, vậy mà Y vẫn được **0,146 > 0,104**. Không rút ra được từ trang chiếu (`s04-09`). Lý do là C gần $T$ nên $\rho_{\mathrm C}=0{,}131$, lớn hơn $r^*_{\mathrm C}=0{,}094$, kéo theo $x_\rho>x$. Trên trang không có con số nào của C.

**(d) Quy tắc ngưỡng (`s04-10`)**
- Rút được từ trục số: ngưỡng 0,16 bắt Y, P₁, P₂ và cả A, C. Trục số còn cho thấy Y nằm trên A, C.
- *Chỗ trống:*
  - **Vì sao A, C thấp:** trang ghi "do xa T". Nhưng ở hình `s04-04`, A và C chỉ cách B, D đúng một liên kết. Sinh viên sẽ thấy câu chữ mâu thuẫn với hình. Lý do thật rút được từ ghi chú §4.4 nhưng không từ trang chiếu (`s04-10`): A, C cũng không nhận dịch chuyển, trong khi cụm vẫn nhân $x_\rho$ lên $25/9$ lần. Vì thế Y vươn lên ngang A.
  - Kết luận tổng quát "**mọi** ngưỡng bắt được Y đều bắt A, C" không có trên trang. Sinh viên chỉ suy ra được nếu tự đọc khoảng cách 0,146 và 0,145 trên trục số.

### 3. Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $x=\sum_{j\in J}\beta r^*_j/d_j$ (`s04-01`) | điểm các trang ngoài $J$ gửi vào trang đích: mỗi trang chia PageRank cho số liên kết ra rồi giữ phần $\beta$. Có dòng "Ký hiệu" cho $J$, còn $d_j$ đã có ở `s01-02` | — |
| $b=(1-\beta)/n$ (`s04-01`) | phần dịch chuyển mỗi trang nhận như nhau: mũi tên chấm $b$ vào cả ba trang | — |
| $p=\beta y/m+b$ (`s04-01`) | mũi tên Y → P nhãn $\beta y/m$, cộng mũi tên $b$ | — |
| $y=x+\beta mp+b$ (`s04-01`) | ba loại mũi tên khác nét, trùng màu với ba số hạng | — |
| $y=(x+\beta mb+b)/(1-\beta^2)$ (`s04-01`) | cung "giữ β²" giải thích mẫu số | bước trung gian $y=x+\beta^2y+\dots$ không hiện, nên sinh viên không thấy $\beta^2 y$ chính là cung vòng (`s04-01`). Lỗi nhẹ |
| Hệ quả, ba số hạng (`s04-02`) | (1) từ ngoài, (2) dịch chuyển vào trang hỗ trợ và tăng theo $m$, (3) dịch chuyển vào trang đích; thanh phân rã khớp từng số hạng | **giá trị hệ số khuếch đại** $25/9$, và vì sao (2) có dạng $\frac{\beta}{1+\beta}\cdot\frac mn$ (`s04-02`) |
| Mệnh đề 04.14 (`s04-03`) | kết luận và gần đủ lý do | điều kiện "không nút cụt" để làm gì (`s04-03`; có ở `s04-07`) |
| $\rho=r^*_{v_T}$, $v_T$ (`s04-04`) | PageRank theo chủ đề với dịch chuyển đều trên $T$ | — |
| Bảng chạy tay, $\Delta_t$ (`s04-06`) | mỗi hàng là một vòng; $\Delta_t$ giảm dần | hệ số $\tfrac45$ trên nhãn cạnh; quy tắc dừng (`s04-06`) |
| $n+K(5n+\ell)$, $16n$, $K_\varepsilon=86$ (`s04-08`) | $n$ phép gán cộng $K$ vòng; 86 là chặn trên cho mọi $T$, thực tế 74 | nội dung của $5n+\ell$ phải nhớ lại từ mạch 2; chấp nhận được. Tốt nhất, xấu nhất, trung bình không được gọi tên (`s04-08`) |
| $y_\rho=x_\rho/(1-\beta^2)$, $p_\rho=\beta y_\rho/m$ (`s04-09`) | phần dịch chuyển vào cụm bằng 0 nên hai số hạng bị gạch; không còn $m$ | **vì sao $x_\rho>x$** và vì sao $y_\rho=0{,}146$ lớn hơn phần (1) $=0{,}104$ của PageRank (`s04-09`) |

**Kết luận phần kể lại.** So với lần trước, sinh viên kể được nhiều hơn hẳn: ba nguồn điểm, phần dịch chuyển, lý do của Mệnh đề 04.14, đường tin cậy, hình hiện dần. Còn năm chỗ cần sửa trước hết:
1. Vì sao đây là vấn đề, ở đầu mạch (`s04-00`, `s04-02`).
2. Giá trị hệ số khuếch đại (`s04-02`).
3. Nhãn cạnh thiếu $\tfrac45$, quy tắc dừng, và thời điểm hiện nhãn trong chạy tay (`s04-06`).
4. $x_\rho$ khác $x$ (`s04-09`).
5. Lý do A, C bị bắt nhầm (`s04-04`, `s04-10`).

---

## Đề xuất lần trước: đã thực hiện đến đâu

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| P1. `s04-00`: đưa vấn đề (Y 0,310, gấp 3 lần A) vào câu dẫn | **Chưa làm** | Câu dẫn đã sửa (#59) nhưng vẫn chưa nêu vấn đề. Con số 0,310 xuất hiện ở `s04-02` mà không nói là cao nhất. Hàng PageRank ở `s04-06` bù lại một phần, nhưng quá muộn. |
| P2. Gộp `s04-01` cũ với `s04-02` cũ, hình mang ba điều kiện | **Làm tốt** | Hình `cum-ba-nguon-slide.svg` đủ các phần: mũi tên $\beta y/m$, mũi tên gạch chéo "không có", nhãn "không lối ra", cung "giữ β²", ba loại nét. Mỗi phương trình đọc được từ hình. Đây là trang mạnh nhất của mạch. |
| P3. Chú thích nói rõ (2), (3) là dịch chuyển; thêm thanh phân rã | **Làm tốt** | Có chú thích, có thanh 0,104 / 0,127 / 0,079, có ngoặc "dịch chuyển: 0,206", có câu "Trực quan." và tô màu khớp. Còn thiếu giá trị hệ số khuếch đại (xem đề xuất 2 bên dưới). |
| P4. `s04-03`: lý do, nhãn hình, đối chứng dịch chuyển đều | **Làm phần lớn** | Có dòng lý do, nhãn "tới được từ B, D", "không lối ra", thẻ 0,206. Dòng lý do thiếu vế cuối "giữ trọn tổng 1". Cạnh bị gạch chưa có nhãn "giả sử bỏ". Bảng đối chứng thu lại thành một thẻ; chấp nhận được. |
| P5. `s04-04`: hình bảy trang, rút gọn định nghĩa | **Làm tốt** | Có đường tin cậy, "cửa duy nhất", "có bình luận". Nhãn "không nhận dịch chuyển" chỉ đặt trên cụm, dễ gây hiểu nhầm rằng A, C có nhận (xem đề xuất 4). |
| P6. `s04-05`: bỏ chi phí, thêm tính đúng, đặt "▷ lan tin cậy" đúng dòng | **Làm, nhưng sinh lỗi mới** | Ghép chú thích vào dòng `trả` làm dòng dài 54 ký tự, vượt trần 40 ký tự mỗi dòng của mục 0.4 và mục 2 phần chung. "Thuật toán 04.4" xuất hiện hai lần trên trang, trong khi phần chung cho phép số hiệu kết quả tối đa một lần mỗi trang. |
| P7. `s04-06`: hình hiện dần, dòng dịch chuyển, hàng PageRank, dòng dừng | **Làm phần lớn, có lỗi số** | Có hình năm lớp, dòng *dịch chuyển*, hàng PageRank, cột gộp B, D. Nhãn cạnh thiếu $\tfrac45$. Dòng *dừng* chuyển xuống ghi chú diễn giả, nên trên trang không có bước dừng. |
| P8. Trang Cài đặt và trang Đánh giá mới (đổi lấy phép gộp ở P2) | **Làm tốt** | Cài đặt có $T\ne\varnothing$ và đường rò 0,120. Đánh giá có bất biến, thời gian, bộ nhớ, số vòng, người kiểm. Tốt nhất, xấu nhất, trung bình mới chỉ ghi ở trường Chức năng, chưa lên mặt trang. |
| P9. `s04-09`: thêm dòng chứng minh, đổi câu hỏi | **Làm, cách khác và tốt hơn** | Công thức chồng có gạch, mũi tên "$b=0$", là chứng minh trực quan gọn hơn một dòng chữ. Câu hỏi ba phương án vẫn trả lời được chỉ bằng cách dò công thức ngay trên nó. Chữ "gấp đôi" chưa được kiểm bằng số. |
| P10. `s04-10`: tổng quát hóa giới hạn của ngưỡng | **Làm một phần** | Có câu "xa T hoặc là rác". Thiếu câu "ngưỡng nào bắt Y cũng bắt A, C", và lý do "xa T" mâu thuẫn với hình (xem phần kể lại, mục (d)). |

Tổng số trang của mạch giữ 12, deck giữ 71 trang trên trần 72. Phép đổi "gộp `s04-01` cũ với `s04-02` cũ để lấy trang Đánh giá" đã được ghi rõ.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-08`, `s01-09`, `s01-12`) | **Đúng quy tắc:** ứng dụng không nhắc lại trong mạch 4. **Lệch nhẹ (còn từ lần trước):** mạch không gọi lại kết quả của ví dụ bài toán (Y đứng đầu, gấp 3 lần A) ở đầu mạch. |
| 4. Tính chất, có chứng minh | `s04-01`, `s04-02`, `s04-03` | Mệnh đề 04.12 được chứng minh bằng cách đọc phương trình từ hình: tốt. Hệ quả 04.13 là phép thế đại số, bỏ qua được. Mệnh đề 04.14 có lý do một dòng. **Lệch nhỏ:** Mệnh đề 04.14 là tính chất của PageRank theo chủ đề, tức của công cụ, không phải của bài toán. Nó đóng vai cầu sang ý tưởng; chấp nhận được. |
| 5. Ý tưởng | `s04-04` | Gộp với định nghĩa, và tiêu đề dạng câu là câu ý tưởng: chấp nhận được. Câu nối "cụm mất (2), (3)" chưa có trên trang hay trên hình; hiện chỉ ngầm qua nhãn "không nhận dịch chuyển". |
| 6. Mã giả | `s04-05` | Có hàm con tên PAGERANK-THEO-CHỦ-ĐỀ, gọi lại đúng. **Lệch quy ước:** dòng 54 ký tự (trần 40); "Thuật toán 04.4" hai lần. Dòng "Đúng, hội tụ…" thuộc bước 8 nhưng đặt trên trang listing. Một dòng kế thừa thì chấp nhận được, vì trang Đánh giá đã đầy (38/40). |
| 6'. Chạy tay ngay sau mã giả, số và hình hiện dần | `s04-06` ▶ | Đúng vị trí, có bảng và hình cùng hiện theo lượt. **Lệch:** thiếu bước *dừng* trên mặt trang; nhãn cạnh sai hệ số; nhãn cần cho việc của sinh viên hiện quá muộn. |
| 7. Cài đặt, không mã | `s04-07` | Đúng. Ý thứ hai nêu hậu quả (rò 0,120) nhưng không nêu cách xử lý (xem đề xuất 7). |
| 8. Đánh giá: bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s04-08`, `s04-09`, `s04-10` | Đủ mục chính. **Lệch nhỏ:** "tốt nhất, xấu nhất, trung bình" không được gọi tên trên mặt trang. Bất biến về khoảng cách chỉ ở nhãn hình `s04-06` (theo T5); chấp nhận được. |
| 9. Cải tiến | mạch 5 | Đúng. `s04-10` dẫn sang mạch 5. |
| 10. Bài tập cuối mạch | `s04-11` | Đúng: chỉ có đề, không dòng nguồn. |

---

## Vấn đề và đề xuất theo trang

Các đề xuất dưới đây **không thêm trang nào**. Phần lớn đi vào công thức hiển thị hay nhãn hình ≤ 5 âm tiết, là những chỗ phần chung không tính vào số đếm.

### Đề xuất 1. `s04-00` và `s04-02`: nói rõ vấn đề ngay đầu mạch
- **Câu dẫn** (một câu, khoảng 16 âm tiết, không vi phạm PARA2): "Cụm ba trang đưa Y lên đầu PageRank: cần điểm mà cụm không nâng được." Ý "lan ra từ trang đã kiểm" đã có ở `strand-keys`.
- **Hình `thanh-phan-ra-y-slide.svg`:** thêm dưới thanh của Y một thanh mờ ngắn "A: 0,103", nhãn "trang tốt cao nhất". Sinh viên thấy ngay Y gấp 3 lần A mà không tốn số đếm.

### Đề xuất 2. `s04-02`: cho thấy hệ số khuếch đại bằng số và bằng hình
- **Dòng thế số**, để số hạng đầu lộ hệ số:
  $$\underbrace{\tfrac{38}{1015}\cdot\tfrac{25}{9}}_{x\,\times\,\text{khuếch đại}}+\tfrac8{63}+\tfrac5{63}=\tfrac9{29}$$
  Công thức hiển thị không tính số đếm.
- **Hình:** trong đoạn (1) vạch một mốc "x: 0,037", có mũi tên tới đầu đoạn 0,104, nhãn "×25/9".
- **Hình:** dưới đoạn (2) thêm nhãn "tăng theo m". Nhãn này nói ra lý do người làm rác lợi dụng được phần dịch chuyển, thứ mà câu "Trực quan." hiện chưa nói.
- **Tùy chọn:** thêm một dòng hiển thị $\frac{\beta mb}{1-\beta^2}=\frac{\beta}{1+\beta}\cdot\frac mn$ để (2) không đứng trơ trọi. Trang đã 28/30 nhưng công thức hiển thị không tính.

### Đề xuất 3. `s04-01` và `s04-03`: nối nốt các mắt xích nhỏ
- **`s04-01`:** chèn dòng trung gian $y=\tB x+\beta^2y+\beta\tD m\tA b+\tA b$ trước nghiệm, để $\beta^2y$ khớp với cung "giữ β²" trên hình.
- **`s04-03`, hình:**
  - cạnh C → Y bị gạch thêm nhãn "giả sử bỏ";
  - viền vùng A–D thêm nhãn "giữ trọn tổng 1". Đó là vế cuối của lý do; đặt trên hình thì không vượt trần 30.
- **`s04-03`, ghi chú diễn giả:** báo trước rằng điều kiện "không nút cụt" sẽ trở lại ở trang Cài đặt.

### Đề xuất 4. `s04-04`: hình phải cho thấy A, C cũng không nhận dịch chuyển
- Vẽ mũi tên chấm "dịch chuyển" **chỉ** vào B, D.
- Thay nhãn cụm "không nhận dịch chuyển" bằng "mất (2), (3)". Nhãn mới móc thẳng vào chú thích của `s04-02`, và không còn ngụ ý rằng A, C có nhận dịch chuyển.
- C thêm nhãn "ngoài T", cạnh "có bình luận". Lý do C không được vào $T$ (ghi chú §4.2) khi đó hiện trên hình.
- Chuẩn bị trước cho `s04-10`: A, C mất dịch chuyển giống cụm, nên điểm thấp.

### Đề xuất 5. `s04-05`: sửa listing theo trần ký tự và tên gọi
Đưa chú thích bước lên dòng riêng, theo nhãn bước của ghi chú:

```
TRUSTRANK(G, T, β, τ, K)
  ▷ tập tin cậy
  với mọi trang i:
    vᵢ ← 1/|T| nếu i ∈ T, 0 nếu không
  ▷ lan tin cậy
  trả PAGERANK-THEO-CHỦ-ĐỀ(G,β,v,τ,K)
```

- Mọi dòng của listing trên đều ≤ 40 ký tự.
- **Mặt trang:** thay "Thuật toán 04.4" bằng PAGERANK-THEO-CHỦ-ĐỀ ở cả "Đầu vào" lẫn dòng "Đúng, hội tụ…". Đây là tên sinh viên đã thấy ở `s02-04`, và trang không còn dùng số hiệu hai lần.
- **Tùy chọn:** thêm cột phải (chữ trong `<pre>` không tính số đếm) chép gọn vòng ngoài của PAGERANK-THEO-CHỦ-ĐỀ: *khởi tạo*, *một vòng*, *đo thay đổi*, *dừng*, tối đa khoảng 8 dòng. Đánh dấu dòng dịch chuyển "$(1-\beta)v_i$: chỉ T khác 0". Sinh viên khi đó kể lại được từng bước mà không phải lật về mạch 2. Cần khớp đúng tên với `s02-04`.

### Đề xuất 6. `s04-06` ▶: sửa nhãn, sửa thời điểm hiện, thêm bước dừng
- **Hình hiện dần**, đổi nhãn thành hệ số cố định của cạnh, hiện **trước** hàng dùng đến nó:
  - lớp hàng 0: tô B, D; mũi tên nét chấm "+1/10" vào B, D, giống mũi tên dịch chuyển ở hình bốn trang của mạch 2. Không dùng màu `term-a`, theo quy ước fragment;
  - lớp hàng 1: tô A, C; nhãn cạnh C → Y "×⅘·½". Sinh viên tính được $\rho^2_{\mathrm Y}=\tfrac45\cdot\tfrac12\cdot\tfrac15=\tfrac2{25}$ **trước** khi hàng 2 hiện, đúng với việc ghi trong storyboard;
  - lớp hàng 2: tô Y; nhãn cạnh Y → P₁ "×⅘·½";
  - lớp hàng 3: tô P₁, P₂;
  - lớp giới hạn: giữ "một liên kết mỗi vòng".
- **Bảng:** đổi nhãn hàng "giới hạn" thành "74 (dừng)", ô $\Delta$ ghi "$<10^{-8}$". Bước *dừng* khi đó có trên trang mà chỉ thêm khoảng 1 vào số đếm. Kiểm lại bằng gói mã rằng ba chữ số thập phân ở vòng 74 trùng giới hạn.
- **Hàng PageRank:** in đậm cặp 0,310 và 0,146 của cột Y.
- **Số đếm:** nếu mũi tên "+1/10" đã ở trên hình, có thể bỏ dòng chữ "*dịch chuyển*: …" để giữ ≤ 30.

### Đề xuất 7. `s04-07`: nói rõ cơ chế rò
- **Ý hai:** "Nút cụt: phần bù chia đều cho mọi trang, kể cả cụm; bỏ C → Y và C → A, Y vẫn được 0,120." Khoảng 39/40.
- **Cách xử lý:** sinh viên sẽ hỏi "vậy làm gì?". Ghi chú §4 chưa có câu trả lời. Ghi chú §3 (đoạn về NetworkX) có quy tắc bù theo $v$, nhưng §4 không áp nó cho TrustRank. Nếu tác giả muốn nêu, cần bổ sung vào §4.3 của ghi chú trước (ghi chú là chuẩn), rồi mới đưa lên trang hay ghi chú diễn giả.

### Đề xuất 8. `s04-08`: gọi tên ba trường hợp
- Đổi hàng "Số vòng" thành "Xấu nhất / ví dụ | $K_\varepsilon=86$ mọi $T$ / 74 vòng". Bỏ ngoặc $(\beta,\varepsilon)$ và chuyển nó xuống ghi chú diễn giả.
- Ô Thời gian: "$n+K(5n+\ell)$ (thêm $n$)". Việc "so với PageRank theo chủ đề" của sinh viên khi đó làm được trên trang.
- Đo lại bằng `dem.py`. Nếu vượt 40, chuyển hàng "Bộ nhớ" sang dạng gọn "$16n$ byte, cộng $v_T$".

### Đề xuất 9. `s04-09`: cho thấy vì sao $x_\rho>x$, sửa câu hỏi
- **Công thức hiển thị** (không tính số đếm):
  $$x_\rho=\tfrac45\cdot\tfrac12\cdot\underbrace{\tfrac{19}{145}}_{\rho_{\mathrm C}\,\approx\,0{,}131}=\tfrac{38}{725}\;>\;x=\tfrac{38}{1015}\ \ (r^*_{\mathrm C}\approx0{,}094)$$
  Công thức này trả lời câu "TrustRank bỏ dịch chuyển mà sao Y vẫn 0,146 > 0,104?". C ở gần $T$ nên nhận nhiều tin cậy hơn PageRank đều.
- **Câu hỏi:** bỏ "gấp đôi", vì chưa có số kiểm. Viết lại: "**Câu hỏi:** người dựng cụm muốn tăng $y_\rho$; cách nào có tác dụng?"
  - (a) thêm 1000 trang hỗ trợ;
  - (b) xin một liên kết D → Y;
  - (c) cả hai như nhau.

  Phương án (b) cụ thể làm lộ ra giả thiết cách ly. Nếu muốn giữ "gấp đôi", tính lại $\rho$ của đồ thị có thêm D → Y bằng gói mã. Ước nhanh, liên kết này góp khoảng $\tfrac45\cdot0{,}231/3\approx0{,}062$ vào $x_\rho$, nhưng $\rho_{\mathrm D}$ cũng sẽ đổi.

### Đề xuất 10. `s04-10`: thay lý do "xa T" bằng lý do đúng với hình
Mặt trang (khoảng 28/30):
- "**Lời giải:** (b); $y_\rho$ chỉ tăng theo $x_\rho$."
- "Ngưỡng nào bắt Y cũng bắt A, C: Y vẫn được khuếch đại."
- "TrustRank thấp: ít tin cậy, hay là rác?"

Hình trục số: thêm ngoặc nhỏ giữa A (0,145) và Y (0,146), nhãn "hơn 0,001". A, C giữ nhãn "bắt nhầm".

Ghi chú diễn giả nói đủ chuỗi lý do: A, C ngoài $T$ nên không nhận dịch chuyển; cụm vẫn nhân $x_\rho$ lên $25/9$ lần; hai điều đó đẩy Y lên ngang A. Ý câu cuối của ghi chú ("xa $T$ hay là rác") vẫn còn, nhưng không còn chữ "xa", vốn mâu thuẫn với hình `s04-04`.

### Cập nhật phần chung khi sửa
- Mục 0.4 và mục 2 (trần 40 ký tự mỗi dòng): `s04-05` sau sửa đã khớp, không cần ngoại lệ.
- Mục 5: ghi thêm các nhãn mới của `thanh-phan-ra-y-slide.svg` ("A: 0,103", "×25/9", "tăng theo m"), `cat-lien-ket-slide.svg` ("giả sử bỏ", "giữ trọn tổng 1"), `tin-cay-bay-trang-slide.svg` ("mất (2), (3)", "ngoài T"), và các lớp mới của `tin-cay-hien-dan-slide.svg`.

---

## Chấm điểm

Các bản sửa đã làm phần lớn những gì lần trước yêu cầu, và làm tốt. Hình ba nguồn điểm, thanh phân rã và hình hiện dần biến định nghĩa và chứng minh thành thứ nhìn thấy được. Chưa tiêu chí nào đạt 9. Lý do: mục Kể lại còn chỗ không rút ra được từ trang chiếu, gồm vì sao cần ở đầu mạch, giá trị hệ số khuếch đại, nhãn cạnh thiếu $\tfrac45$, bước dừng, $x_\rho$ khác $x$, và lý do A, C bị bắt nhầm.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

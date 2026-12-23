# Nhận xét của Claude CLI (thay Codex): mạch 5 "Khối lượng rác", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 8 trang (lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03, lec04-s05-04, lec04-s05-05, lec04-s05-06, lec04-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Khối lượng rác" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03, lec04-s05-04, lec04-s05-05, lec04-s05-06, lec04-s05-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 5 "Khối lượng rác" (lec04-s05-00 … lec04-s05-07)

## Kết luận nhanh

**Trên 8 ảnh chụp và trong `mach.md`, chưa đề xuất nào của lần trước được thực hiện.** Chữ, công thức, hình và các lượt bấm của 8 trang khớp với bản đã nhận xét. Bằng chứng:

- lec04-s05-00 vẫn ghi "TrustRank thấp vì trang ở xa T".
- lec04-s05-01 vẫn ghi "bỏ được yếu tố khoảng cách" và vẫn có nhãn "s > 0" trên cột Y.
- lec04-s05-02 vẫn có dòng 43/81.
- lec04-s05-03 vẫn ghi "Đầu vào: như TrustRank" và câu cụt "phép toán, tối đa".
- lec04-s05-04 vẫn không có hình.
- lec04-s05-05 vẫn không có dải bảo toàn.
- lec04-s05-06 vẫn ghi "vẫn bắt, yếu".
- lec04-s05-07 vẫn không nhắc Bài tập 04.3.

Có hai chỗ có thể là sửa một phần. Nhận xét trước không mô tả đủ để tôi chắc hai chỗ này là mới:
- Tiêu đề lec04-s05-05 có vế "Trên đồ thị bảy trang, …". Vế này khớp nửa đầu đề xuất 5.
- lec04-s05-07 có dòng cho sẵn $r^*$ của đồ thị bốn trang.

**Việc cần làm trước:** kiểm tra xem bản sửa đã được build và chụp lại chưa. Nếu ảnh đúng là bản hiện tại thì mọi vấn đề cũ vẫn còn nguyên. Phần dưới viết lại các vấn đề đó và chia đề xuất thành hai gói, để làm từng bước dễ hơn: gói A chỉ sửa chữ, gói B sửa hình.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ của 8 trang, cộng những gì đã học ở mạch 1–4.)*

### 1. Ý đồ của phần này

Mạch 4 kết thúc ở chỗ: ngưỡng TrustRank nào bắt được Y thì cũng bắt luôn hai trang tốt A, C. Người kiểm vì thế phải rà nhầm. Phần này muốn tách trang *vốn ít điểm* khỏi trang có điểm *không do tập tin cậy bảo chứng*. Cách làm là đặt TrustRank cạnh PageRank của chính trang đó. Mạch đi theo thứ tự: biểu đồ cột đôi → định nghĩa $s$ → thuật toán gọi lại hai hàm → bảng ví dụ → mệnh đề và hình hai trục → phản ví dụ $T=\{\mathrm C\}$ → bài tập.

**Không rút ra được từ trang chiếu (lec04-s05-00, lec04-s05-01):** vì sao lý do là "ở xa T", và "bỏ được yếu tố khoảng cách" nghĩa là gì.
- Hình không vẽ khoảng cách nào.
- Theo đồ thị đã học, A và C chỉ cách T một bước (B → A, D → C). Y cách hai bước, vậy mà $\rho_{\mathrm Y}=0{,}146>\rho_{\mathrm C}=0{,}131$.
- Trên lec04-s05-06, B và D ở xa C và bị nghi nhất. Tức là khoảng cách vẫn ảnh hưởng tới $s$.

Từ hình, sinh viên rút ra được một lý do khác: A, C có PageRank nhỏ sẵn (0,103 và 0,094), và TrustRank của chúng còn *cao hơn* PageRank. Trang không gọi tên lý do này.

### 2. Thuật toán KHỐI-LƯỢNG-RÁC

- **Ý tưởng (một câu):** đo xem bao nhiêu phần PageRank của một trang không có tập tin cậy đứng sau.
- **Các bước:**
  1. Tính PageRank thường.
  2. Tính TrustRank với cùng hệ số β, dịch chuyển chỉ về các trang trong T.
  3. Với mỗi trang, lấy TrustRank chia PageRank, rồi lấy 1 trừ đi kết quả đó.
  4. Trang có $s$ dương lớn là trang đáng nghi. Trang có $s$ âm là trang được T "cho thêm".
- **Vì sao giải được vấn đề:** A, C có PageRank thấp, TrustRank cũng thấp, nên tỷ số không nhỏ và $s$ âm. Y có PageRank cao nhưng TrustRank thấp, nên $s$ dương.
- **Khác TrustRank ở đâu:** không xét mức điểm tuyệt đối mà xét tỷ lệ so với chính trang. Đổi lại phải chạy hai lần phép lặp.

**Không rút ra được từ trang chiếu:**
- **Vì sao Y có khoảng hở lớn** (lec04-s05-01, lec04-s05-02). Trang chỉ ghi "không đến từ T". Không trang nào nhắc lại rằng PageRank của Y gồm ba phần: 0,104 từ ngoài, 0,127 và 0,079 từ dịch chuyển (lec04-s04-02). TrustRank xóa đúng hai phần sau. Thiếu cầu nối này, sinh viên không giải thích được $s_{\mathrm Y}$.
- **Dùng ngưỡng nào** (lec04-s05-02, lec04-s05-04, lec04-s05-05). lec04-s05-02 và thân lec04-s05-05 nói "nghi vấn khi $s_i$ gần 1". Nhưng rác thật trong ví dụ chỉ có $s_{\mathrm Y}=0{,}53$. Nếu theo quy tắc "gần 1" thì Y *không* bị nghi. Ngược lại, câu hỏi lec04-s05-04 và tiêu đề lec04-s05-05 dùng ngưỡng $s>0$. Sinh viên nhận về hai quy tắc trái nhau.
- **Dùng $s$ để làm gì** (lec04-s05-03). Bài toán ở lec04-s01-08 cần *thứ tự rà soát*, còn mã giả chỉ trả về véc-tơ $s$.
- **24n byte gồm những gì; câu "phép toán, tối đa" muốn nói gì** (lec04-s05-03).
- **Vì sao B, D thành nghi nhất và $s_{\mathrm Y}$ tụt từ 0,53 xuống 0,09 khi $T=\{\mathrm C\}$** (lec04-s05-06). Trang chỉ nêu kết quả. Sinh viên tự thấy được "C trong T trỏ thẳng vào Y", nhưng không thấy cơ chế.

### 3. Các công thức chính

- **$s_i=(r^*_i-\rho_i)/r^*_i$** (lec04-s05-02):
  - (1) là phần PageRank mà TrustRank không giải thích được. Hình lec04-s05-01 gọi phần này là "không đến từ T".
  - (2) là toàn bộ PageRank, dùng để chuẩn hóa, nhờ đó so được trang lớn với trang nhỏ.
  - Kể lại được. *Vì sao gọi là "khối lượng" thì không rút ra được từ trang chiếu (lec04-s05-02).*
- **$s_{\mathrm Y}=43/81$; $\rho_{\mathrm A}/r^*_{\mathrm A}=7/5$** (lec04-s05-02, lec04-s05-04): kể lại được. Ví dụ: A nhận TrustRank gấp 1,4 lần PageRank, nên $s_{\mathrm A}=-0{,}4$.
- **$K(4n+\ell)+K(5n+\ell)+n+n$** (lec04-s05-03): ba khối là PageRank, TrustRank và phép so sánh, kể lại được. *"24n byte" thì không rút ra được từ trang chiếu.*
- **Mệnh đề $s_i\le1$, $\sum_ir^*_is_i=0$** (lec04-s05-05):
  - Chứng minh theo được: tổng các tử số là 1 − 1. Lý do $s_i\le1$ là $\rho_i\ge0$; trang không ghi nhưng sinh viên tự suy được.
  - *Không rút ra được từ trang chiếu:* ý nghĩa của tổng có trọng số $r^*$. Đó là: phần điểm cụm "thừa" so với TrustRank bằng đúng phần trang tốt "được thêm", cả hai cùng 0,354.
  - *Cũng không rút ra được:* điều kiện $r^*_i>0$. Điều kiện này cần cho phép chia và cho câu "luôn có trang $s_i>0$".

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Bằng chứng trên bản hiện tại |
|---|---|---|---|
| 1. Bỏ cách đóng khung "khoảng cách"; biểu đồ hiện dần, cột Y tách ba khúc; bỏ nhãn "s > 0" | lec04-s05-00, lec04-s05-01 | **Chưa làm** | Câu dẫn và dòng 2 giữ nguyên. Nhãn "s > 0" vẫn đặt cạnh Y. Trang không có lượt bấm nào. Cột Y vẫn là một khối xám. |
| 2. Phân rã $s_{\mathrm Y}$ nối với mạch 4; dòng "thêm trang hỗ trợ thì $s_{\mathrm Y}\to1$"; khái niệm "khối lượng tuyệt đối" | lec04-s05-02 | **Chưa làm** | Vẫn là dòng $1-\frac{38/261}{9/29}=\frac{43}{81}$, lặp lại 0,53 ngay bên trái. |
| 3. Đầu vào tường minh; đầu ra thứ tự rà soát; sửa câu chi phí; lưu ý trang có $r^*$ nhỏ | lec04-s05-03 | **Chưa làm** | Vẫn "Đầu vào: như TrustRank", "Đầu ra: véc-tơ s", "phép toán, tối đa; bộ nhớ 24n byte". |
| 4. Đồ thị thu nhỏ hiện dần; đổi câu hỏi sang thứ tự rà soát | lec04-s05-04 | **Chưa làm** | Chỉ có bảng. Câu hỏi vẫn dùng ngưỡng $s_i>0$. |
| 5. Tiêu đề hai vế; $r^*_i>0$; dải bảo toàn 0,354 = 0,354 | lec04-s05-05 | **Có thể làm một phần** | Tiêu đề có vế "Trên đồ thị bảy trang". Vế "nhưng $s>0$ luôn bắt ít nhất một trang" chưa có. $r^*_i>0$ và dải bảo toàn chưa có. |
| 6. Nói rõ giả thiết; hai phép tính giải thích $s_{\mathrm Y}$, $s_{\mathrm B}$; dời nhãn; đổi khung "vẫn bắt, yếu" | lec04-s05-06 | **Chưa làm** | Ba dòng chữ và hình giữ nguyên. Nhãn "tin cậy qua A" vẫn nằm trên cạnh mảnh B → A, trong khi dòng tin cậy là các cạnh đậm A → B, A → D. |
| 7. Nhắc dùng ρ của Bài tập 04.3; hỏi "đồ thị không có cụm: ai có $s>0$?" | lec04-s05-07 | **Chưa làm** (có dòng $r^*$, không rõ có phải mới thêm) | Dòng $r^*$ giúp ích. Lời nhắc dùng ρ của 04.3 và câu gợi ý chưa có. |

---

## Nhận xét từng trang (bản hiện tại)

| Mã trang | Giữ lại | Cần sửa |
|---|---|---|
| lec04-s05-00 | Câu dẫn nêu đúng xung đột: hai lý do khiến TrustRank thấp. | "ở xa T" không khớp số liệu (xem mục Kể lại, ý 1). |
| lec04-s05-01 | Biểu đồ cột đôi; nhãn "nhận thêm từ T" và "không đến từ T". | (a) Câu "bỏ được yếu tố khoảng cách". (b) "s > 0" xuất hiện trước định nghĩa và làm lộ đáp án lec04-s05-04. (c) Không có lượt bấm. (d) Cột Y chưa cho thấy *phần nào* bị TrustRank xóa. |
| lec04-s05-02 | Công thức có ngoặc chú thích. $s_{\mathrm P_1}\approx ?$ để sinh viên tự tính. | Dòng 43/81 không thêm hiểu biết. Câu "$s_i$ gần 1: nghi vấn" mâu thuẫn với chính $s_{\mathrm Y}=0{,}53$. |
| lec04-s05-03 | Mã giả gọi PAGERANK, TRUSTRANK theo tên. Chú thích ▷ trùng tên hàng bảng ở trang ví dụ. Có trường hợp biên $T=V$. | Đầu vào phải lần ngược hai trang. Đầu ra lệch bài toán. Câu chi phí bị cụt. Bộ nhớ thiếu "cộng $v_T$" (lec04-s04-08 ghi "16n, cộng $v_T$"). |
| lec04-s05-04 | Ba hàng bảng hiện theo ba bước mã giả. Có câu hỏi. | Không có hình hiện dần. Hai hàng đầu đã xuất hiện đủ ở lec04-s05-01. Ngưỡng $s>0$ bị chính lec04-s05-05 và lec04-s05-07 phủ nhận. |
| lec04-s05-05 | Hình hai trục ngược chiều, đoạn nối bắt chéo, "hết bắt nhầm". Đây là hình tốt nhất của mạch. | Tiêu đề khẳng định, trong khi dòng thân cảnh báo ngược lại bằng chữ nhỏ. Thiếu $r^*_i>0$. Σ r*s = 0 chưa có minh họa bằng số. |
| lec04-s05-06 | Phản ví dụ hay. Hai lớp số s cũ / s mới. Bài học "trang có bình luận không vào T" không lặp lại phần ứng dụng. | Chưa có cơ chế. Có một chi tiết đắt bị bỏ qua: $\rho_{\mathrm Y}=0{,}284$ *lớn hơn cả* $\rho_{\mathrm C}=0{,}255$, tức rác được tin hơn chính trang tin cậy, nhờ hệ số khuếch đại 25/9. Khung "vẫn bắt, yếu" sai với ngưỡng $s>0$, vì B, D (0,41) đứng trước cả cụm. |
| lec04-s05-07 | Đồ thị bốn trang *không có cụm*, nên kiểm đúng Mệnh đề. | Theo tôi tính, $s\approx(0{,}16;\,-0{,}58;\,0{,}30;\,0{,}05)$. Ba trên bốn trang có $s>0$. Sinh viên áp quy tắc "$s>0$" của lec04-s05-04 sẽ đánh dấu A, C, D. Nếu trang không nói rõ quy tắc, bài tập thành bẫy chứ không thành bài học. |

---

## Trình tự NT-DSFA-14

Theo bản đồ ở lec04-s07-01, khối lượng rác là **cải tiến** của TrustRank, nên đi **vòng rút gọn**: ý tưởng → mã giả → độ phức tạp. Ví dụ, tính chất và bài tập là phần thêm.

| Bước | Trang | Lệch |
|---|---|---|
| Bài toán | lec04-s05-00, lec04-s05-01 | Đóng khung bằng "khoảng cách", không khớp số liệu. |
| Ví dụ | lec04-s05-01 | Đúng. |
| Ứng dụng | — | Đúng quy định: chỉ nêu một lần ở lec04-s01-12. |
| Ý tưởng | lec04-s05-02 | **Lệch:** ý tưởng được nêu thẳng bằng định nghĩa. Thiếu một câu ý tưởng bằng lời và cầu nối với cơ chế khuếch đại ở mạch 4. |
| Mã giả | lec04-s05-03 | **Lệch:** đầu ra không khớp đầu ra của bài toán (thứ tự rà soát). |
| Ví dụ chạy tay ngay sau mã giả | lec04-s05-04 | Đúng vị trí, số liệu hiện dần. **Lệch:** không có hình hiện dần. |
| Độ phức tạp | lec04-s05-03 | Có thời gian và bộ nhớ. Câu bị cụt; bộ nhớ thiếu $v_T$. Nằm cùng trang mã giả nên không cắt ngang ví dụ; chấp nhận được. |
| Tính chất (có chứng minh) | lec04-s05-05 | **Lệch vị trí và nội dung:** tính chất đứng *sau* một ví dụ dùng ngưỡng $s>0$, trong khi chính nó cho thấy ngưỡng đó luôn bắt ai đó. Nếu giữ ở đây thì nên ghi rõ đây là "bảo đảm của đầu ra" (phần đánh giá), và ví dụ phải đổi sang thứ tự rà soát. |
| Cài đặt | — | Vòng rút gọn không bắt buộc. Nên có một dòng về trang có $r^*$ nhỏ (đề xuất A4). |
| Giả thiết hoặc trường hợp xấu | lec04-s05-06 | Có, nhưng thiếu cơ chế. |
| Bài tập | lec04-s05-07 | Có. Mâu thuẫn ngưỡng làm bài tập dễ gây hiểu sai. |

---

## Đề xuất

Đề xuất chia hai gói. **Gói A chỉ sửa chữ** và xử lý mọi chỗ "không rút ra được" quan trọng nhất. **Gói B sửa hình.** Không đề xuất nào thêm trang.

### Gói A: sửa chữ

**A1. lec04-s05-00.** Thay câu dẫn bằng:
> "TrustRank thấp vì trang vốn ít điểm, hay vì điểm của trang không do T bảo chứng? So với PageRank của chính trang để tách hai lý do."

**A2. lec04-s05-01.**
- Dòng 2 đổi thành: "Chia cho PageRank của chính trang: hỏi phần điểm nào có T bảo chứng."
- Xóa nhãn "s > 0" cạnh Y, giữ nhãn "không đến từ T".

**A3. lec04-s05-02.** Thay dòng $1-\frac{38/261}{9/29}=\frac{43}{81}$ bằng phân rã nối với mạch 4:

$$s_{\mathrm Y}=1-\underbrace{\frac{\rho_{\mathrm C}}{r^*_{\mathrm C}}}_{1{,}4}\cdot\underbrace{\frac{0{,}104}{0{,}310}}_{\text{phần từ ngoài}}\approx1-0{,}47=0{,}53$$

- Chú thích hai ngoặc: "cửa vào C được tin bao nhiêu" và "phần điểm của Y đến từ ngoài cụm (lec04-s04-02)".
- Công thức này đúng vì $y_\rho=x_\rho/(1-\beta^2)$, $x_\rho/x=\rho_{\mathrm C}/r^*_{\mathrm C}$, và C là trang ngoài duy nhất trỏ vào Y.
- Đổi dòng **Trực quan** thành:
  > "TrustRank xóa phần dịch chuyển vào cụm. Thêm trang hỗ trợ chỉ làm tăng $r^*_{\mathrm Y}$, nên $s_{\mathrm Y}\to1$. Ở đây $m=2$ nên mới 0,53."

  Câu này gỡ mâu thuẫn "gần 1" so với 0,53.
- Một vế ngắn: "$r^*_i-\rho_i$: khối lượng (tuyệt đối); $s_i$: khối lượng tương đối."

**A4. lec04-s05-03.**
- Đầu vào: "$G$, $T\ne\varnothing$, $\beta$, $\tau$, $K$".
- Đầu ra: "$s$ và các trang theo $s$ giảm dần (thứ tự rà soát)".
- Thêm dòng mã giả: `trả s và các trang theo s giảm dần ▷ thứ tự rà soát`.
- Sửa câu chi phí thành câu trọn:
  > "Tối đa $K(9n+2\ell)+2n$ phép toán, cộng $n\log n$ nếu xếp; bộ nhớ $24n$ byte ($r^*$, $\rho$, $\rho'$) cộng $v_T$."
- Một dòng **Lưu ý cài đặt**, không phải đoạn mã:
  > "Chỉ tin $s$ ở trang có $r^*$ đủ lớn: sai số dừng tới $4\tau$ (lec04-s02-08), có thể vượt $r^*_i$ của trang nhỏ."

**A5. lec04-s05-04.** Đổi câu hỏi:
> "Rà theo $s$ giảm dần: bao nhiêu trang tốt bị rà trước khi xong cụm? (a) 0; (b) 1; (c) 2."

- Lời giải: "(a). Rà theo TrustRank tăng dần thì C, A chen trước Y: 2 trang."
- Câu hỏi này khớp đầu ra của bài toán và không cần ngưỡng.

**A6. lec04-s05-05.**
- Tiêu đề: "Ở đây $s>0$ tách đúng cụm, nhưng $s>0$ luôn bắt ít nhất một trang".
- Thêm vào chứng minh: "$r^*_i\ge(1-\beta)/n>0$ nhờ dịch chuyển đều."

**A7. lec04-s05-06.** Thay hai dòng đầu bằng:
> "Giả thiết cách ly gần đúng: trang trong T không trỏ vào cụm. $T=\{\mathrm C\}$ vi phạm vì C → Y."
> "Cửa C được tin gấp $\rho_{\mathrm C}/r^*_{\mathrm C}\approx2{,}73$ lần, nên $s_{\mathrm Y}=1-2{,}73\cdot0{,}335\approx0{,}09$; $\rho_{\mathrm Y}=0{,}284>\rho_{\mathrm C}=0{,}255$ nhờ hệ số khuếch đại 25/9. B, D cách C hai bước: $\rho_{\mathrm B}=0{,}055<r^*_{\mathrm B}=0{,}094$, nên $s_{\mathrm B}=0{,}41$."

Cùng một phân rã ở A3 giải thích được cả lúc thuật toán đúng lẫn lúc sai.

**A8. lec04-s05-07.** Thêm hai dòng:
> "Dùng $\rho$ của Bài tập 04.3."
> "Đồ thị không có cụm: trang nào có $s>0$? Trang nào gần 1?"

### Gói B: sửa hình

**B1. lec04-s05-01, ba lượt bấm.**
1. Chỉ hiện cột PageRank. Cột Y tách ba khúc theo đúng mẫu tô ở lec04-s04-02:
   - gạch chéo 0,104 "từ ngoài";
   - chấm 0,127 "dịch chuyển vào hỗ trợ";
   - nền nhạt 0,079 "dịch chuyển vào đích".
2. Hiện cột TrustRank. Mỗi khoảng hở tô một màu:
   - đỏ cho phần PageRank vượt TrustRank: Y 0,164; P₁, P₂ mỗi trang 0,095;
   - xanh cho phần TrustRank vượt PageRank: B, D mỗi trang 0,137; A 0,042; C 0,037.
3. Hiện đường ngưỡng 0,16 và một dải dưới trục: "rà theo TrustRank tăng dần: P₁, P₂, **C, A**, Y". C, A viền đỏ.

Tác dụng: sinh viên tự thấy khúc dịch chuyển của Y, khoảng 2/3 cột, là phần TrustRank xóa đi.

**B2. lec04-s05-04.** Bên phải bảng đặt đồ thị bảy trang thu nhỏ, cùng bố cục với lec04-s05-06. Ba lượt bấm khớp ba hàng bảng:
1. Một cột xám $r^*$ cạnh mỗi đỉnh.
2. Thêm cột gạch $\rho$.
3. Tô đỉnh theo $s$: đỏ đậm P₁, P₂ (0,62); đỏ Y (0,53); xanh nhạt A, C (−0,40); xanh đậm B, D (−1,47).

**B3. lec04-s05-05.** Phía trên hình hai trục, thêm hai thanh ngang dài bằng nhau:
- thanh đỏ: "Y 0,164 + P₁, P₂ 0,190 = 0,354";
- thanh xanh: "B, D 0,275 + A 0,041 + C 0,037 = 0,354";
- nhãn: "TrustRank dồn cho trang tốt đúng bằng phần cụm bị xóa ⇔ $\sum_ir^*_is_i=0$".

Dải này thay cho dòng chữ "s ≠ 0 thì luôn có…", vì hình đã nói thay câu đó.

**B4. lec04-s05-06.**
- Dời nhãn "tin cậy qua A" sang hai cạnh đậm A → B, A → D.
- Đổi khung "vẫn bắt, yếu" thành: "xếp theo $s$: B, D (0,41) trước P₁, P₂ (0,26), Y (0,09)".

---

## Ngân sách trang (NT-DSFA-16)

Đếm phần giảng mạch 1–7 từ `cac-mach-khac.md` cộng 8 trang này: 12 + 11 + 9 + 12 + 8 + 12 + 8 = 72 trang nếu tính cả trang bìa lec04-s01-01 và trang tài liệu lec04-s07-07, 71 nếu bỏ trang bìa. Dù tính cách nào cũng **không còn chỗ thêm trang**.

Mọi đề xuất trên đặt trong 8 trang hiện có:
- A3 *thay* dòng 43/81.
- B3 *thay* dòng chữ trên lec04-s05-05.
- A4 làm lec04-s05-03 chật hơn. Nếu cần, bỏ dòng "Trường hợp biên" để lấy chỗ; ý này đã có ở lec04-s04-05.

---

## Kiểm tra số liệu

Tôi tính lại từ đầu với β = 4/5, mọi số trên trang đều đúng:
- **TrustRank với $T=\{\mathrm B,\mathrm D\}$:** $\rho=(\mathrm A\ 21/145;\ \mathrm B,\mathrm D\ 67/290;\ \mathrm C\ 19/145;\ \mathrm Y\ 38/261;\ \mathrm P\ 0{,}058)$, tổng bằng 1.
- **Khối lượng rác:** $s_{\mathrm B}=1-\frac{67\cdot203}{290\cdot19}\approx-1{,}47$; $s_{\mathrm A}=s_{\mathrm C}=-2/5$; $s_{\mathrm Y}=43/81$; $s_{\mathrm P}\approx0{,}62$.
- **Bảo toàn:** tổng khoảng hở dương 0,354 bằng tổng khoảng hở âm 0,354.
- **Phân rã ở A3:** $1-1{,}4\cdot0{,}335\approx0{,}53$, và với $T=\{\mathrm C\}$ là $1-2{,}73\cdot0{,}335\approx0{,}09$. Cả hai khớp số trên lec04-s05-06.
- **Bài tập 04.4:** $\rho\approx(0{,}269;\,0{,}358;\,0{,}158;\,0{,}215)$, nên $s\approx(0{,}16;\,-0{,}58;\,0{,}30;\,0{,}05)$. $r^*$ cho trên trang đúng.

## Chấm điểm

Mặt trang không đổi so với lần trước, nên điểm giữ nguyên. Mục Kể lại vẫn còn các chỗ "không rút ra được" ở lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03 và lec04-s05-06, nên "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể đạt 9. Ý 3 còn thiếu ý nghĩa của $\sum r^*s=0$, nên "Liên kết ví dụ–toán" cũng chưa thể đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

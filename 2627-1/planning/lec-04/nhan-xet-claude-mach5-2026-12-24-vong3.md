# Nhận xét của Claude CLI (thay Codex): mạch 5 "Khối lượng rác", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 8 trang (lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03, lec04-s05-04, lec04-s05-05, lec04-s05-06, lec04-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong2.md`.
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

**So với bản đã nhận xét trong `nhan-xet-truoc.md`, chỉ có trang lec04-s05-00 thay đổi.**

- Ở lec04-s05-00, câu dẫn cũ "TrustRank thấp vì trang ở xa T" đã được thay bằng một dòng từ khóa: "yếu tố khoảng cách · khối lượng rác · ngưỡng khối lượng rác · cùng hệ số đi theo liên kết · cách ly gần đúng".
  - Trang bìa của các mạch 2, 4, 6, 7, 8 cũng là dòng từ khóa. Vì vậy nhiều khả năng đây là thay đổi khuôn chung của cả bài, không phải sửa theo đề xuất A1.
  - Từ khóa đầu tiên vẫn là "yếu tố khoảng cách". Cách đóng khung bị phê ở lần trước vẫn còn.
- 7 trang còn lại không đổi:
  - lec04-s05-01 vẫn có câu "bỏ được yếu tố khoảng cách" và nhãn "s > 0" cạnh cột Y; trang vẫn không có lượt bấm.
  - lec04-s05-02 vẫn có dòng 43/81.
  - lec04-s05-03 vẫn ghi "Đầu vào: như TrustRank", và vẫn có câu cụt "phép toán, tối đa".
  - lec04-s05-04 vẫn chưa có hình.
  - lec04-s05-05 vẫn chưa có dải bảo toàn và chưa có điều kiện $r^*_i>0$.
  - lec04-s05-06 vẫn có khung "vẫn bắt, yếu". Nhãn "tin cậy qua A" vẫn nằm trên cạnh mảnh B → A.
  - lec04-s05-07 vẫn không nhắc Bài tập 04.3.

**Đây là vòng thứ hai liên tiếp mà mặt trang gần như không đổi.** Việc cần làm trước hết là kiểm tra quy trình: sửa nguồn → build → chụp lại. Nếu quy trình đúng mà trang vẫn không đổi, có thể các đề xuất trước quá lớn để làm một lần. Vì vậy phần Đề xuất dưới đây được xếp theo thứ tự ưu tiên, và mỗi mục ghi rõ thay dòng nào bằng dòng nào.

**Một điểm mới so với lần trước.** Chính số liệu của mạch cho thấy khối lượng rác **không** bỏ được khoảng cách tới T.

- Trên bảng lec04-s05-04, $s$ tăng đúng theo số bước tính từ T: trong T −1,47; cách một bước (A, C) −0,40; cách hai bước (Y) 0,53; cách ba bước (P) 0,62.
- Trên lec04-s05-06, B và D cách C hai bước, và chúng bị nghi nhất.
- Cái mà phép chia cho PageRank bỏ được là **độ phổ biến**, tức PageRank vốn có của trang. A, C bị bắt nhầm ở mạch 4 không phải vì xa T: chúng chỉ cách T một bước, gần hơn Y. Chúng bị bắt nhầm vì PageRank vốn nhỏ.

Hai trang lec04-s05-00 và lec04-s05-01 cần đổi lời theo hướng này. Trang lec04-s05-06 nên nói thẳng giới hạn đó.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ của 8 trang, cộng những gì đã học ở mạch 1–4.)*

### 1. Ý đồ của phần này

- **Vấn đề:** mạch 4 dừng ở chỗ ngưỡng TrustRank nào bắt được Y cũng bắt luôn hai trang tốt A, C (lec04-s04-10). Người kiểm phải rà nhầm.
- **Hướng giải:** phần này tách hai loại trang có TrustRank thấp: trang vốn ít điểm, và trang có điểm cao mà T không bảo chứng. Cách làm là đặt TrustRank cạnh PageRank của chính trang đó, rồi đo bằng khối lượng rác $s$.
- **Lộ trình:** biểu đồ cột đôi → định nghĩa $s$ → thuật toán gọi lại PAGERANK và TRUSTRANK → bảng chạy tay → mệnh đề và hình hai trục → trường hợp hỏng khi $T=\{\mathrm C\}$ → bài tập.

**Không rút ra được từ trang chiếu (lec04-s05-00, lec04-s05-01):** "yếu tố khoảng cách" là gì, và vì sao chia cho PageRank lại bỏ được nó.
- Hình không vẽ khoảng cách nào.
- Trên đồ thị đã học (lec04-s01-09), A, C chỉ cách T một bước, Y cách hai bước, vậy mà $\rho_{\mathrm Y}=0{,}146>\rho_{\mathrm C}=0{,}131$.
- Sau khi chia, $s$ vẫn tăng theo số bước (lec04-s05-04).

Từ hình, sinh viên chỉ rút ra được một lý do *khác*: A, C có PageRank nhỏ sẵn (0,103 và 0,094), và TrustRank của chúng còn cao hơn PageRank. Trang không gọi tên lý do này.

### 2. Thuật toán KHỐI-LƯỢNG-RÁC

- **Ý tưởng (một câu):** đo xem bao nhiêu phần PageRank của một trang không có tập tin cậy đứng sau.
- **Các bước:**
  1. Tính PageRank thường.
  2. Tính TrustRank với cùng hệ số β; dịch chuyển chỉ về các trang trong T.
  3. Với mỗi trang, chia TrustRank cho PageRank, rồi lấy 1 trừ kết quả.
  4. Trang có $s$ dương lớn là trang đáng nghi. Trang có $s$ âm là trang được T "cho thêm".
- **Vì sao giải được vấn đề:**
  - A, C có TrustRank thấp nhưng PageRank còn thấp hơn, nên tỷ số lớn hơn 1 và $s$ âm.
  - Y có PageRank cao mà TrustRank chưa tới một nửa, nên $s$ dương.
- **Khác TrustRank ở đâu:** không xét điểm tuyệt đối mà xét tỷ lệ so với chính trang. Đổi lại phải chạy phép lặp hai lần.

**Không rút ra được từ trang chiếu:**
- **Vì sao khoảng hở của Y lớn** (lec04-s05-01, lec04-s05-02).
  - Trang chỉ ghi "không đến từ T".
  - Không trang nào nhắc lại rằng PageRank của Y gồm ba phần: 0,104 từ ngoài, 0,127 và 0,079 từ dịch chuyển (lec04-s04-02). TrustRank xóa đúng hai phần sau.
  - Trang cũng không nói rằng $\rho_{\mathrm Y}$ đúng bằng 1,4 × 0,104, với 1,4 là mức tin của cửa C. Thiếu cầu nối này, sinh viên không giải thích được con số 0,53.
- **Dùng ngưỡng nào** (lec04-s05-02, lec04-s05-04, lec04-s05-05).
  - lec04-s05-02 và thân lec04-s05-05 nói "nghi vấn khi $s_i$ gần 1". Theo quy tắc này thì Y (0,53) không bị nghi.
  - Câu hỏi ở lec04-s05-04 và tiêu đề lec04-s05-05 lại dùng ngưỡng $s>0$.
  - Thân lec04-s05-05 thì nói $s>0$ có thể bắt trang tốt.
  - Sinh viên nhận về ba thông điệp không khớp nhau.
- **Dùng $s$ để làm gì** (lec04-s05-03). Bài toán ở lec04-s01-08 đòi *thứ tự rà soát*, còn mã giả chỉ trả về véc-tơ $s$.
- **"24n byte" gồm những gì, và câu "phép toán, tối đa" muốn nói gì** (lec04-s05-03).
- **Vì sao khi $T=\{\mathrm C\}$ thì B, D nghi nhất và $s_{\mathrm Y}$ tụt từ 0,53 xuống 0,09** (lec04-s05-06). Trang chỉ nêu kết quả. Sinh viên thấy được "C trỏ thẳng vào Y" nhưng không thấy cơ chế. Họ cũng không biết bài học về B, D là gì.
- **Bài tập muốn kết luận theo quy tắc nào** (lec04-s05-07). Đồ thị bốn trang không có cụm.
  - Theo quy tắc $s>0$, ba trang A, C, D bị đánh dấu.
  - Theo quy tắc "gần 1", không trang nào bị đánh dấu.

### 3. Các công thức chính

- **$s_i=(r^*_i-\rho_i)/r^*_i$** (lec04-s05-02): kể lại được.
  - (1) là phần PageRank mà T không bảo chứng; hình lec04-s05-01 gọi phần này là "không đến từ T".
  - (2) chuẩn hóa theo chính trang, nhờ đó so được trang lớn với trang nhỏ.
  - *Vì sao gọi là "khối lượng" thì không rút ra được từ trang chiếu (lec04-s05-02).*
- **$s_{\mathrm Y}=1-\frac{38/261}{9/29}=43/81$** (lec04-s05-02): kể lại được. Sinh viên khớp được 38/261 với lec04-s04-09 và 9/29 với lec04-s01-09. Nhưng dòng này chỉ lặp lại 0,53 ở dạng phân số, không thêm hiểu biết gì.
- **$\rho_{\mathrm A}/r^*_{\mathrm A}=7/5$, $s_{\mathrm A}=s_{\mathrm C}=-2/5$** (lec04-s05-04): kể lại được. A nhận TrustRank gấp 1,4 lần PageRank.
- **$K(4n+\ell)+K(5n+\ell)+n+n$** (lec04-s05-03): ba khối là PageRank, TrustRank (kể cả lập $v_T$) và bước so sánh; kể lại được. *Phần "24n byte" thì không rút ra được từ trang chiếu.*
- **Mệnh đề $s_i\le1$, $\sum_ir^*_is_i=0$** (lec04-s05-05):
  - Theo được chứng minh: tổng các tử số bằng 1 − 1. Lý do $s_i\le1$ là $\rho_i\ge0$; trang không ghi, nhưng sinh viên tự suy ra được.
  - *Không rút ra được từ trang chiếu:* tổng có trọng số $r^*$ nói lên điều gì. Ý nghĩa là: phần PageRank "thừa" của cụm (0,354) đúng bằng phần TrustRank "được thêm" của trang tốt (0,354).
  - *Cũng không rút ra được:* điều kiện $r^*_i>0$. Điều kiện này cần cho phép chia và cho câu "luôn có trang $s_i>0$".

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Bằng chứng trên bản hiện tại |
|---|---|---|---|
| A1. Câu dẫn: "ít điểm sẵn hay không được T bảo chứng?" | lec04-s05-00 | **Đổi, nhưng không theo đề xuất** | Câu "ở xa T" bị thay bằng dòng từ khóa, có lẽ do khuôn chung. "Yếu tố khoảng cách" vẫn là từ khóa đầu. Câu hỏi tách hai lý do không xuất hiện. |
| A2. Đổi dòng 2; bỏ nhãn "s > 0" | lec04-s05-01 | Chưa làm | Cả hai giữ nguyên. |
| A3. Phân rã $s_{\mathrm Y}$; sửa dòng Trực quan; khối lượng tuyệt đối và tương đối | lec04-s05-02 | Chưa làm | Dòng 43/81 và câu "gần 1: nghi vấn" giữ nguyên. |
| A4. Đầu vào tường minh; đầu ra thứ tự rà soát; câu chi phí trọn vẹn; lưu ý $r^*$ nhỏ | lec04-s05-03 | Chưa làm | Chữ giữ nguyên. |
| A5. Câu hỏi theo thứ tự rà soát | lec04-s05-04 | Chưa làm | Vẫn hỏi theo ngưỡng $s_i>0$. |
| A6. Tiêu đề hai vế; $r^*_i>0$ | lec04-s05-05 | Chưa làm | Tiêu đề chỉ có vế đầu, đã có từ bản trước. |
| A7. Nói rõ giả thiết; nêu cơ chế $s_{\mathrm Y}$, $s_{\mathrm B}$ | lec04-s05-06 | Chưa làm | Ba dòng giữ nguyên. |
| A8. Dùng ρ của 04.3; câu gợi ý "đồ thị không có cụm" | lec04-s05-07 | Chưa làm | Chỉ có dòng $r^*$, đã có từ bản trước. |
| B1. Cột Y tách ba khúc; hiện dần; dải thứ tự rà | lec04-s05-01 | Chưa làm | Hình giữ nguyên, không có lượt bấm. |
| B2. Đồ thị thu nhỏ hiện dần | lec04-s05-04 | Chưa làm | Chỉ có bảng. |
| B3. Dải bảo toàn 0,354 = 0,354 | lec04-s05-05 | Chưa làm | Hình hai trục giữ nguyên. |
| B4. Dời nhãn "tin cậy qua A"; đổi khung "vẫn bắt, yếu" | lec04-s05-06 | Chưa làm | Hình giữ nguyên. |

---

## Nhận xét từng trang (bản hiện tại)

| Mã trang | Giữ lại | Cần sửa |
|---|---|---|
| lec04-s05-00 | Dòng từ khóa có "cùng hệ số đi theo liên kết" và "cách ly gần đúng", báo trước hai giả thiết. | "Yếu tố khoảng cách" hứa một lời giải thích mà mạch không đưa ra, và ngược với số liệu. "Ngưỡng khối lượng rác" hứa một ngưỡng mà mạch nêu ba cách khác nhau. Bài toán (lec04-s01-08) cần "thứ tự rà soát". |
| lec04-s05-01 | Tiêu đề hay. Biểu đồ cột đôi; nhãn "nhận thêm từ T" và "không đến từ T". | (a) Câu "bỏ được yếu tố khoảng cách". (b) Nhãn "s > 0" xuất hiện trước định nghĩa và làm lộ đáp án lec04-s05-04. (c) Không có lượt bấm. (d) Cột Y không cho thấy phần nào bị TrustRank xóa. |
| lec04-s05-02 | Công thức có ngoặc chú thích. $s_{\mathrm P_1}\approx ?$ để sinh viên tự tính. | Dòng 43/81 không thêm hiểu biết. Câu "$s_i$ gần 1: nghi vấn" mâu thuẫn với $s_{\mathrm Y}=0{,}53$ của chính trang. |
| lec04-s05-03 | Gọi PAGERANK, TRUSTRANK theo tên. Chú thích ▷ trùng tên hàng bảng ở lec04-s05-04. Có trường hợp biên $T=V$. | Đầu vào phải lần ngược hai trang (TrustRank → PageRank theo chủ đề). Đầu ra lệch bài toán. Câu chi phí bị cụt. Bộ nhớ thiếu "cộng $v_T$". Không nêu số vòng (tốt nhất 1, xấu nhất $K$), trong khi lec04-s04-08 có nêu. |
| lec04-s05-04 | Ba hàng bảng hiện theo ba bước của mã giả. Khung "cụm". Có câu hỏi. | Không có hình hiện dần. Hai hàng đầu đã có đủ ở lec04-s05-01, nên chỉ hàng $s$ là mới. Ngưỡng $s>0$ bị chính lec04-s05-05 và lec04-s05-07 phủ nhận. |
| lec04-s05-05 | Hình hai trục ngược chiều, đoạn nối bắt chéo, "hết bắt nhầm". Đây là hình tốt nhất của mạch. | Tiêu đề khẳng định, còn thân trang cảnh báo ngược lại bằng chữ nhỏ. Thiếu $r^*_i>0$. $\sum r^*s=0$ chưa có minh họa bằng số. |
| lec04-s05-06 | Phản ví dụ hay. Hai lớp số s cũ / s mới. Câu "trang có bình luận không vào T" khớp ứng dụng ở lec04-s01-12 (nhãn ugc) mà không lặp lại phần ứng dụng. | (a) Chưa có cơ chế. (b) Bỏ qua chi tiết đắt: $\rho_{\mathrm Y}=0{,}284>\rho_{\mathrm C}=0{,}255$, tức rác được tin hơn chính trang tin cậy. (c) Khung "vẫn bắt, yếu" che mất việc B, D (0,41) đứng trước cả cụm khi xếp theo $s$. (d) Nhãn "tin cậy qua A" nằm trên cạnh mảnh B → A, trong khi đường tin cậy là các cạnh đậm A → B, A → D. (e) Chưa rút bài học thứ hai: T một trang thì trang tốt ở xa T cũng có $s>0$. |
| lec04-s05-07 | Đồ thị bốn trang không có cụm, kiểm đúng Mệnh đề. Có $r^*$ cho sẵn. | Kết quả là $s\approx(0{,}16;\,-0{,}58;\,0{,}30;\,0{,}05)$. Nếu trang không nói quy tắc kết luận, bài tập thành bẫy. Không nhắc dùng ρ của Bài tập 04.3 (lec04-s04-11). |

---

## Trình tự NT-DSFA-14

Theo bản đồ ở lec04-s07-01, khối lượng rác nằm ở hàng **cải tiến** của cột TrustRank. Vì vậy nó đi **vòng rút gọn**: ý tưởng → mã giả → độ phức tạp. Ví dụ, tính chất, trường hợp hỏng và bài tập là phần thêm, chấp nhận được trong 8 trang.

| Bước | Trang | Lệch |
|---|---|---|
| Bài toán | lec04-s05-00, lec04-s05-01 | **Lệch nội dung:** đóng khung bằng "khoảng cách"; số liệu của chính mạch nói ngược lại. |
| Ví dụ mở đầu | lec04-s05-01 | Đúng. Nên hiện dần. |
| Ứng dụng | — | Đúng quy định: chỉ nêu một lần ở lec04-s01-12. |
| Ý tưởng | lec04-s05-02 | **Lệch:** ý tưởng được nêu thẳng bằng định nghĩa, không có câu ý tưởng bằng lời, không nối với cơ chế khuếch đại ở mạch 4. |
| Mã giả, có hàm con gọi lại | lec04-s05-03 | Gọi lại đúng. **Lệch:** đầu ra không khớp đầu ra bài toán (thứ tự rà soát). |
| Ví dụ chạy tay ngay sau mã giả | lec04-s05-04 | Đúng vị trí; số liệu hiện dần. **Lệch:** không có hình hiện dần. |
| Độ phức tạp | lec04-s05-03 | Có thời gian và bộ nhớ. Câu bị cụt; thiếu $v_T$; thiếu tốt nhất / xấu nhất (số vòng). |
| Tính chất (có chứng minh) | lec04-s05-05 | **Lệch vị trí:** tính chất đứng sau một ví dụ dùng ngưỡng $s>0$, trong khi chính nó cho thấy ngưỡng đó luôn bắt ai đó. Nếu giữ chỗ này, nên đặt tên là "bảo đảm của đầu ra" (phần đánh giá). |
| Cài đặt | — | Không bắt buộc ở vòng rút gọn. Nên có một dòng về trang có $r^*$ nhỏ. |
| Giả thiết, trường hợp hỏng | lec04-s05-06 | Có. Thiếu cơ chế. |
| Bài tập cuối mạch | lec04-s05-07 | Đúng vị trí. Thiếu quy tắc kết luận. |

---

## Đề xuất (xếp theo ưu tiên, không thêm trang)

### Bước 1: chỉ sửa chữ, gỡ các chỗ "không rút ra được"

Làm xong bước này thì mục Kể lại gần như đầy đủ.

**1. Một quy tắc duy nhất cho cả mạch.** Quy tắc: "Rà theo $s$ giảm dần. $s>0$ là điều kiện cần, không đủ. $s$ càng gần 1 càng nghi." Áp vào bốn chỗ:
- lec04-s05-02: dòng Trực quan.
- lec04-s05-04: câu hỏi.
- lec04-s05-05: tiêu đề.
- lec04-s05-07: dòng gợi ý.

**2. lec04-s05-00.** Đổi dòng từ khóa thành:
> "độ phổ biến · khối lượng rác · thứ tự rà soát · cùng hệ số đi theo liên kết · cách ly gần đúng"

**3. lec04-s05-01.**
- Thay dòng 2 bằng:
  > "A, C thấp vì PageRank vốn nhỏ; TrustRank còn cao hơn PageRank. Y: TrustRank chưa bằng nửa PageRank. Chia cho PageRank của chính trang để tách hai trường hợp."
- Xóa nhãn "s > 0" cạnh Y.

**4. lec04-s05-02.**
- Thay dòng 43/81 bằng một dòng nối với mạch 4:
  $$\rho_{\mathrm Y}=\underbrace{1{,}4}_{\rho_{\mathrm C}/r^*_{\mathrm C}}\times\underbrace{0{,}104}_{\text{phần từ ngoài của }r^*_{\mathrm Y}}\approx0{,}146$$
  Chú thích: "TrustRank giữ phần từ ngoài, nhân theo mức tin của cửa C; xóa 0,206 dịch chuyển (lec04-s04-02)."
  - Đẳng thức này đúng chính xác: $\tfrac{190}{1827}\cdot\tfrac75=\tfrac{38}{261}$.
- Thay dòng Trực quan bằng:
  > "$s_i<0$: T bảo chứng nhiều hơn PageRank. $s_i>0$: một phần PageRank không có T đứng sau. Thêm trang hỗ trợ chỉ tăng $r^*_{\mathrm Y}$, không tăng $\rho_{\mathrm Y}$, nên $s_{\mathrm Y}\to1$; ở đây $m=2$ nên mới 0,53."

**5. lec04-s05-03.**
- Đầu vào: "$G$, tập tin cậy $T\ne\varnothing$, $\beta$, $\tau$, $K$."
- Đầu ra: "$s$ và các trang theo $s$ giảm dần (thứ tự rà soát)."
- Đổi dòng cuối mã giả thành: `trả s và các trang theo s giảm dần ▷ thứ tự rà soát`.
- Sửa câu chi phí thành câu trọn:
  > "Tối đa $K(9n+2\ell)+2n$ phép toán, cộng $n\log n$ nếu xếp; mỗi lần gọi dừng sớm nhất sau 1 vòng. Bộ nhớ $24n$ byte ($r^*$, $\rho$, véc-tơ vòng trước) cộng $v_T$."
- Để lấy chỗ, bỏ ba ngoặc (1)(2)(3) dưới công thức chi phí. Chú thích ▷ của mã giả đã gọi tên ba khối.

**6. lec04-s05-04.** Đổi câu hỏi thành:
> "Rà theo $s$ giảm dần: bao nhiêu trang tốt bị rà trước khi xong cụm? (a) 0; (b) 1; (c) 2."

Lời giải:
> "(a). Rà theo TrustRank tăng dần thì C, A chen trước Y: 2 trang."

**7. lec04-s05-05.**
- Tiêu đề:
  > "Ở đây $s>0$ tách đúng cụm, nhưng $s>0$ luôn bắt ít nhất một trang."
- Thêm vào chứng minh:
  > "$r^*_i\ge(1-\beta)/n>0$ nhờ dịch chuyển đều."

**8. lec04-s05-06.**
- Thay dòng 2 bằng hai dòng:
  > "C trỏ vào Y: $\rho_{\mathrm Y}=2{,}73\times0{,}104=0{,}284$, lớn hơn cả $\rho_{\mathrm C}=0{,}255$; $s_{\mathrm Y}$ còn 0,09."
  > "B, D cách C hai bước: $\rho_{\mathrm B}=0{,}055<r^*_{\mathrm B}=0{,}094$, nên $s_{\mathrm B}=0{,}41$. Chia cho PageRank không xóa được khoảng cách tới T."
  - Cùng một phân rã ở mục 4 giải thích được cả lúc thuật toán đúng lẫn lúc sai.
- Dòng 3 đổi thành:
  > "Trang có bình luận không vào T; T cần trải rộng."

**9. lec04-s05-07.** Thêm hai dòng:
> "Dùng $\rho$ của Bài tập 04.3."
> "Đồ thị không có cụm: những trang nào có $s>0$? Trang nào gần 1?"

Câu trả lời mong đợi khớp lec04-s07-03: C có $s=0{,}30$ nhưng là trang tốt.

**10. Tùy chọn.** Ở dòng "Trường hợp biên" của lec04-s05-03, thêm vế:
> "khác β thì $T=V$ vẫn cho $s\ne0$"

Lý do: lec04-s07-03 dẫn "$s_{\mathrm A}=\tfrac1{28}$" như kiến thức đã học, nhưng mạch 5 chưa hề nêu. Đây cũng là chỗ duy nhất giải thích từ khóa "cùng hệ số đi theo liên kết".

### Bước 2: sửa hình

**B1. lec04-s05-01: ba lượt bấm.**
1. Chỉ hiện cột PageRank. Cột Y tách ba khúc, cùng mẫu tô với lec04-s04-02: gạch chéo 0,104 "từ ngoài"; chấm 0,127 "dịch chuyển vào hỗ trợ"; nền nhạt 0,079 "dịch chuyển vào đích".
2. Hiện cột TrustRank và tô khoảng hở:
   - đỏ cho phần PageRank vượt TrustRank: Y 0,164; P₁, P₂ mỗi trang 0,095;
   - xanh cho phần TrustRank vượt PageRank: B, D mỗi trang 0,137; A 0,042; C 0,037.
3. Hiện đường ngưỡng 0,16 và một dải dưới trục: "rà theo TrustRank tăng dần: P₁, P₂, **C, A**, Y". C, A viền đỏ.

Sinh viên sẽ tự thấy cột TrustRank của Y cao gần bằng khúc gạch chéo, khoảng 1,4 lần. Khúc dịch chuyển, chiếm hai phần ba cột, bị xóa sạch.

**B2. lec04-s05-04: đồ thị thu nhỏ hiện dần.**
- Bên phải bảng đặt đồ thị bảy trang thu nhỏ, cùng bố cục với lec04-s05-06. Ba lượt bấm khớp ba hàng bảng:
  1. Một cột xám $r^*$ cạnh mỗi đỉnh.
  2. Thêm cột gạch $\rho$.
  3. Tô đỉnh theo $s$: đỏ đậm P₁, P₂ (0,62); đỏ Y (0,53); xanh nhạt A, C (−0,40); xanh đậm B, D (−1,47).
- Ghi số bước từ T cạnh mỗi nhóm đỉnh: 0, 1, 2, 3. Chi tiết này chuẩn bị cho bài học ở lec04-s05-06.

**B3. lec04-s05-05: dải bảo toàn.** Phía trên hình hai trục, đặt hai thanh ngang dài bằng nhau:
- thanh đỏ: "Y 0,164 + P₁, P₂ 0,190 = 0,354";
- thanh xanh: "B, D 0,275 + A 0,042 + C 0,037 = 0,354";
- nhãn: "phần cụm bị xóa = phần trang tốt được thêm ⇔ $\sum_ir^*_is_i=0$".

Dải này thay cho dòng chữ "s ≠ 0 thì luôn có …".

**B4. lec04-s05-06.**
- Dời nhãn "tin cậy qua A" sang hai cạnh đậm A → B, A → D.
- Đổi khung "vẫn bắt, yếu" thành:
  > "xếp theo $s$: B, D (0,41) trước P₁, P₂ (0,26), Y (0,09)"

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng gồm mạch 1–7: 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang**, đúng trần. Mạch 8 là bài tập trên lớp nên không tính. **Không còn chỗ thêm trang.** Mọi đề xuất trên nằm trong 8 trang hiện có:
- mục 4 *thay* dòng 43/81;
- mục 5 lấy chỗ bằng cách bỏ ba ngoặc chú thích công thức chi phí;
- B3 *thay* dòng chữ trên lec04-s05-05;
- mục 8 *thay* dòng 2 của lec04-s05-06.

---

## Kiểm tra số liệu

Tôi tính lại với β = 4/5. **Mọi số trên trang đều đúng.**

- **$T=\{\mathrm B,\mathrm D\}$:**
  - $\rho=$ (A 21/145; B, D 67/290; C 19/145; Y 38/261; P 0,058); tổng bằng 1.
  - $s$ = (B, D −1,47; A, C −2/5; Y 43/81 ≈ 0,53; P 0,62).
- **Bảo toàn:** tổng khoảng hở dương 0,164 + 2 × 0,094 ≈ 0,354, bằng tổng khoảng hở âm 2 × 0,137 + 0,041 + 0,037 ≈ 0,354.
- **$T=\{\mathrm C\}$:**
  - Lời giải đóng: $\rho_{\mathrm C}=37/145\approx0{,}255$, $\rho_{\mathrm A}=18/145\approx0{,}124$, $\rho_{\mathrm B}=\rho_{\mathrm D}=8/145\approx0{,}055$, $\rho_{\mathrm Y}\approx0{,}284$, $\rho_{\mathrm P}\approx0{,}113$.
  - $s$ = (A −0,20; B, D 0,41; C −1,73; Y 0,09; P 0,26). Khớp hình lec04-s05-06.
  - Phân rã: $\rho_{\mathrm Y}=(\rho_{\mathrm C}/r^*_{\mathrm C})\times0{,}104$ cho 1,4 × 0,104 = 0,146 khi $T=\{\mathrm B,\mathrm D\}$, và 2,73 × 0,104 = 0,284 khi $T=\{\mathrm C\}$.
- **Bài tập 04.4:**
  - $\rho\approx(0{,}269;\,0{,}358;\,0{,}158;\,0{,}215)$, nên $s\approx(0{,}16;\,-0{,}58;\,0{,}30;\,0{,}05)$.
  - $r^*$ cho trên trang đúng, và khớp "C (0,30)" ở lec04-s07-03.

---

## Chấm điểm

Mặt trang gần như không đổi so với lần trước. Thay đổi duy nhất ở lec04-s05-00 bỏ được một câu sai, nhưng vẫn giữ từ khóa sai và không thêm câu hỏi dẫn, nên điểm giữ nguyên.

- Mục Kể lại còn chỗ "không rút ra được" ở lec04-s05-00, lec04-s05-01, lec04-s05-02, lec04-s05-03, lec04-s05-06 và lec04-s05-07. Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể đạt 9.
- Ý 3 còn thiếu ý nghĩa của $\sum r^*s=0$ và điều kiện $r^*_i>0$. Vì vậy "Liên kết ví dụ–toán" chưa thể đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

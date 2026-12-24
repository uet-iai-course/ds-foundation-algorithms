# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia dải véc-tơ", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 5 trang (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chia dải véc-tơ" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 5 trang của phần này, đúng thứ tự trình chiếu (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Đã đọc xong 5 ảnh, `mach.md`, nhận xét trước và các mạch khác. Báo cáo ở dưới.

# Nhận xét bản sửa mạch 5 «Chia dải véc-tơ» (lec02-s05-00 … lec02-s05-04)

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở nhân theo hàng, mỗi tác vụ Map đọc cả $v$, dù khối $A_{11}$ chỉ dùng $v_1, v_2$; hai ô $v_3, v_4$ bị gạch và ghi «đọc thừa» (lec02-s05-01). Khi $v$ có $10^{12}$ số thì $v$ nặng 8 TB, mà một máy chỉ có 64 GB. Phần này cắt cột của $A$ thành $\beta$ dải và cắt $v$ ở đúng chỗ đó, để mỗi tác vụ chỉ giữ một đoạn; muốn vậy cần $\beta\ge125$. Trình tự của phần: chỗ yếu của nhân theo hàng → ý tưởng dải → mã giả → chạy tay với $\beta=2$ → chi phí. Ở phần chi phí, lượng đọc $I$ và bộ nhớ giảm, còn $H$ thì tăng.

- Nhãn mới «theo hàng: cả v» giúp sinh viên biết mốc so sánh là thuật toán nào. Đây là điểm tiến bộ so với lần trước.
- **Không rút ra được từ trang chiếu (lec02-s05-00, lec02-s05-01):** vì sao lại là $10^{12}$ (PageRank, lec02-s01-11). Trang cũng không nói rằng nhân theo hàng đặt giả thiết «$v$ vừa bộ nhớ» (lec02-s04-03), nên khi $v$ cần 8 TB thì thuật toán đó **không chạy được**. Sinh viên thấy «8 TB» và «64 GB» cạnh nhau, nhưng phải tự suy ra kết luận đó.
- Hai động cơ, đọc thừa và vượt bộ nhớ, hiện cùng lúc trên một trang. Sinh viên dễ gộp chúng thành một ý mơ hồ.

### 2. Từng phương pháp

**Mốc so sánh: theo hàng (lec02-s05-01).** Kể lại được: một tác vụ có bốn mũi tên tới bốn ô $v$, hai mũi tên trong đó là đọc thừa.

**CHIA-DẢI (lec02-s05-02)**
- Ý tưởng: gom các cột liền nhau thành $\beta$ dải rộng $N/\beta$ cột, rồi cắt $v$ ở cùng chỗ.
- Các bước:
  1. Với mỗi số thứ tự dải, lấy các bản ghi có cột thuộc dải đó.
  2. Lấy các thành phần $v$ cùng số dải.
  3. Trả về từng cặp (phần ma trận, đoạn $v$).
- Vì sao giải được vấn đề: cột $j$ và $v_j$ được tính số dải bằng cùng một công thức, nên luôn rơi vào cùng một dải.
- **Không rút ra được từ trang chiếu (lec02-s05-02):** vì sao bước này không bị tính vào $I$, dù nó phải đọc cả $A$ lẫn $v$. Chú thích «▷ $I$ chỉ đếm số tác vụ Map đọc» chỉ nêu *quy ước*, không nêu *lý do* (chẳng hạn dữ liệu đã lưu sẵn theo dải). Chú thích này còn đọc được theo hai nghĩa: «đếm các *số* mà tác vụ đọc» hoặc «đếm *số tác vụ*».

**NHÂN-THEO-DẢI (lec02-s05-02)**
- Ý tưởng: giữ nguyên nhân theo hàng; chỉ khác ở chỗ mỗi tác vụ Map nằm trọn trong một dải và chỉ đọc đoạn $v$ của dải đó.
- Các bước:
  1. Chia dải.
  2. Ở mọi dải cùng lúc, chia bản ghi của dải cho $m_\delta$ tác vụ.
  3. Mỗi tác vụ nhân bản ghi với $v_j$ lấy từ đoạn của dải, rồi Combine theo hàng.
  4. Gửi các cặp theo khóa hàng; Reduce cộng.
  5. Hàng nào vắng thì điền 0.
- Vì sao đúng: các cặp phát ra giống như khi nhân theo hàng.
- Khác nhân theo hàng:
  - mỗi tác vụ đọc $N/\beta$ số $v$ thay vì $N$;
  - một hàng nhận cặp từ nhiều dải. Hình lec02-s05-03 cho thấy điều này: $(4,3)$, $(4,8)$ và $L_4$ được viền đậm, kèm nhãn «từ hai dải».
- Nay ví dụ đã ghi rõ $m_1=m_2=2$. Tuy vậy, **không rút ra được từ trang chiếu (lec02-s05-02):** nói chung nên chọn $m_\delta$ thế nào.
- **Không rút ra được từ trang chiếu (lec02-s05-02):**
  - $X_p$, $Z_p$ được đánh số lại từ 1 trong mỗi dải, nên «mọi $Z_p$» ở dòng 5 bị trùng tên giữa các dải;
  - ở dòng 6, $z$ không được lượng hóa.
- Mã giả không có dòng **Đầu ra**.

### 3. Các công thức

**$10^{12}\cdot8\,\mathrm B=8\,\mathrm{TB}$; $8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}\iff\beta\ge125$ (lec02-s05-01)**
- Kể lại được: số thành phần nhân cỡ một số cho ra cỡ của $v$. Chia cho $\beta$ được cỡ một đoạn, và đoạn đó phải vừa một máy (hình: một ô tách ra đi vào hộp «một máy 64 GB»).
- **Không rút ra được từ trang chiếu (lec02-s05-01, lec02-s05-04):** nên lấy $\beta$ nào trong các giá trị $\ge125$. Bảng ở s05-04 gợi ý rằng $\beta$ tăng thì $H$ tăng, nhưng không trang nào kết luận «chọn $\beta$ nhỏ nhất vừa bộ nhớ». Câu tự kiểm tra ở lec02-s08-05 ($\beta=10$) đòi đúng suy luận này.

**$\lceil j\beta/N\rceil=\delta$ (lec02-s05-02)**
- Kể lại được, nhờ chú thích «dải rộng $N/\beta$ cột» và phép thử $\lceil3\cdot2/4\rceil=2$ dưới cột 3 ở s05-03.
- Dạng $\lceil j/(N/\beta)\rceil$ sẽ khớp trực tiếp với lời chú thích hơn.

**$I=n+m\cdot N/\beta$ (lec02-s05-04)**
- Kể lại được: mọi bản ghi được đọc một lần (1), và mỗi tác vụ (2) đọc thêm một đoạn $v$ (3).
- Trang không đặt công thức này cạnh $n+mN$ của lec02-s04-06, để thấy chỉ số hạng thứ hai bị chia cho $\beta$.

**$I=16+4\cdot2=24$ (lec02-s05-03)**
- Kể lại được. Mỗi hộp tác vụ ghi «4 bản ghi» và một đoạn hai số, nên sinh viên tự cộng ra $4\times(4+2)$.

**Bảng (lec02-s05-04)**
- Cột Bộ nhớ $=N/\beta$: kể lại được.
- Cột $H$: nay có «ở ví dụ $H=4\beta$», nên kể lại được rằng mỗi hàng gửi một cặp cho mỗi dải.
- **Không rút ra được từ trang chiếu (lec02-s05-04):**
  - vì sao Combine không gộp được các cặp đó (lý do là Combine không gộp qua tác vụ, s03-05);
  - vì sao mỗi $\beta$ đi với đúng một cách chia «hàng / khối 2×2 / cột». Sinh viên nào nhớ ba lưới ở s04-06 thì đoán được, nhưng trang không vẽ lại và không trỏ về đó.

**$C=2n+mN/\beta=40$ (lec02-s05-04)**
- Phép tính kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-04):**
  - đề của Bài tập 02.3: chỉ có «(không Combine). Lời giải:»;
  - lý do $H=n$ khi không có Combine (mỗi bản ghi phát một cặp, s02-11).

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s05-00 | Câu dẫn nối giả thiết s04-03 và PageRank s01-11 | **Chưa** | Phụ đề giữ nguyên. |
| s05-01 | Nhãn mốc «trước» → «theo hàng» | **Đã, tốt** | «theo hàng: cả v» vừa gọi tên thuật toán vừa nêu chỗ yếu, gọn hơn đề xuất. |
| s05-01 | Ba lượt bấm (trước → sau → 8 TB) | **Chưa** | `mach.md` không có ⟨bấm⟩ nào. |
| s05-01 | Bỏ nhãn «giữ 2 số» khỏi đường cắt; vẽ $A_{11}$ ở panel dải | **Chưa** | Nhãn vẫn đè lên vạch đậm giữa hai dải. |
| s05-01 | «mỗi đoạn 64 GB»; dòng «chọn $\beta$ nhỏ nhất» | **Chưa** | |
| s05-02 | Giả thiết lưu theo dải; dòng Đầu ra | **Một phần** | Có chú thích «$I$ chỉ đếm số tác vụ Map đọc», nhưng đó là quy ước, chưa phải giả thiết, và đọc được hai nghĩa. Vẫn thiếu Đầu ra. |
| s05-02 | $\lceil j/(N/\beta)\rceil$ kèm chú thích bề rộng | **Một phần** | Có chú thích «dải rộng $N/\beta$ cột»; công thức vẫn viết $\lceil j\beta/N\rceil$. |
| s05-02 | $X_{\delta,p}$, $Z_{\delta,p}$; dòng 6 song song theo $z$ | **Chưa** | |
| s05-02 | MAP-TÍCH với bảng $j\mapsto v_j$ của dải, trỏ về Lưu ý s04-03 | **Chưa** | |
| s05-02 | «Đúng vì…» trỏ về bất biến s04-05 | **Chưa** | |
| s05-03 | Ghi $m_1, m_2$ | **Đã, tốt** | «$\beta=2$, $m_1=2$, $m_2=2$». |
| s05-03 | Ghi $v^{(1)}=(1,2)$, $v^{(2)}=(3,4)$ và hàng chỉ số cột | **Chưa** | Trên ảnh, đầu ma trận và các hộp tác vụ vẫn chỉ ghi «1, 2», «3, 4». Vì $v_j=j$ nên dễ đọc nhầm thành chỉ số cột. |
| s05-03 | Tô màu tác vụ theo dải; ngoặc dải 1 / dải 2; $L_4$ hai màu | **Một phần** | Trên ảnh, nền $A_{12}$, $A_{22}$ chỉ hơi ngả lục so với $A_{11}$, $A_{21}$, quá nhạt để thấy trên máy chiếu. Chưa có ngoặc dải. $L_4$ chỉ viền đậm, chưa tô hai màu. Viền đậm $(4,3)$, $(4,8)$, $L_4$ là một bổ sung tốt. |
| s05-03 | Nhãn số đọc mỗi tác vụ, so với 32 | **Một phần** | Mỗi hộp ghi «4 bản ghi» và đoạn $v$. Nhãn «đọc đoạn» vẫn còn; chưa có «$4\times6=24$; theo hàng 32». |
| s05-04 | Bỏ hai cột hằng | **Đã, tốt** | Bảng gọn, chỉ còn ba cột biến đổi. |
| s05-04 | Nối câu Trực quan với cột $H$ | **Đã, phần lớn** | «ở ví dụ $H=4\beta$». Còn thiếu vế «dù có Combine». Chữ «Hàng ở cả $\beta$ dải» kém chính xác hơn «hàng *có bản ghi* ở cả $\beta$ dải» của bản trước. |
| s05-04 | Lưới thu nhỏ cho từng cách chia | **Chưa** | |
| s05-04 | Dòng kết luận chọn $\beta$; thời gian $n$ phép nhân; nhãn tốt nhất / xấu nhất | **Chưa** | |
| s05-04 | Đề Bài tập 02.3; lời giải sau lượt bấm | **Chưa** | |

**Tổng kết:** 4 đề xuất đã làm trọn (nhãn theo hàng, $m_\delta$, bỏ cột hằng, $H=4\beta$), 4 đề xuất làm một phần, khoảng 11 đề xuất chưa làm. Các chỗ đã sửa đều đúng hướng và không gây lỗi mới, trừ chú thích về $I$ (đọc được hai nghĩa).

Nhóm chưa sửa vẫn là nhóm quyết định việc sinh viên tự kể lại được:
- lý do theo hàng không chạy được với $N=10^{12}$;
- lý do $I$ không tính bước CHIA-DẢI;
- cách chọn $\beta$;
- đề bài tập;
- màu theo dải ở hình chạy tay.

---

## Đối chiếu trình tự NT-DSFA-14

Chia dải là cải tiến của nhân theo hàng, nên đi vòng rút gọn: ý tưởng → mã giả (kèm chạy tay) → độ phức tạp → bài tập cuối mạch.

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-09, s01-11) | Đúng quy tắc «ứng dụng nêu một lần». **Lệch nhỏ:** mạch này dùng $10^{12}$ mà không trỏ về PageRank ở s01-11, nên con số trông như từ trên trời rơi xuống. |
| Ý tưởng | s05-01 | Đúng vị trí. **Lệch:** không hiện dần theo lượt bấm; hai động cơ hiện cùng lúc. |
| Mã giả, hàm con có tên, gọi lại | s05-02 | CHIA-DẢI có tên và được gọi lại; dùng lại CHIA-ĐẦU-VÀO, CHẠY-MAP-CÓ-COMBINE, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE. **Lệch:** thiếu Đầu ra; MAP-TÍCH đổi hành vi chỉ bằng chú thích; dòng 6 có $z$ không lượng hóa; chỉ số $p$ trùng giữa các dải. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03 | Đạt: bốn lớp hình, nhãn «dòng 1», «dòng 2–3»… khớp mã giả, lời giải ở lượt bấm 5. |
| Cài đặt | không có | Vòng rút gọn cho phép bỏ. Riêng «$A$, $v$ lưu sẵn theo dải» là điều kiện để công thức $I$ đúng, nên phải xuất hiện, ít nhất ở dòng Giả thiết. |
| Tính đúng | s05-02, dòng cuối | Một câu, đặt trước ví dụ: chấp nhận được với vòng rút gọn. Nên trỏ về bất biến s04-05. |
| Độ phức tạp | s05-04 | Có $I$, $H$, bộ nhớ. **Lệch:** thiếu thời gian ($n$ phép nhân); không gắn nhãn tốt nhất / xấu nhất (s04-06 có gắn); không rút ra cách chọn $\beta$. |
| Bài tập cuối mạch | s05-04 | **Lệch:** chung trang với chi phí, không có đề, lời giải hiện ngay không qua lượt bấm. |

**Trần 72 trang:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đã chạm trần. Mọi đề xuất dưới đây giữ nguyên 5 trang, chỉ đổi nội dung trên trang và thêm lượt bấm.

---

## Còn cần sửa, theo thứ tự ưu tiên

### lec02-s05-00: phụ đề nêu vấn đề, không thêm dòng

Thay chuỗi từ khóa bằng:

> «Theo hàng giả thiết $v$ vừa bộ nhớ (s04-03); PageRank có $N\approx10^{12}$ (s01-11): $v$ cần 8 TB, một máy 64 GB.»

Câu này gỡ cả hai chỗ «không rút ra được» ở ý 1. Chuỗi từ khóa có thể giữ lại ở dòng nhỏ bên dưới.

### lec02-s05-01: hiện dần, và cho thấy cùng một tác vụ trước và sau khi cắt

1. **Ba lượt bấm:**
   - Lượt 1: panel «theo hàng: cả v» kèm nhãn «đọc thừa».
   - Lượt 2: panel «chia dải» kèm hai câu bên phải («Bản ghi cột $j$ chỉ nhân với $v_j$», «Chia cột…»).
   - Lượt 3: thanh 8 TB kèm ba dòng công thức.

   Như vậy hai động cơ, đọc thừa rồi vượt bộ nhớ, đến lần lượt.
2. **Vẽ lại khung $A_{11}$ trong dải 1 ở panel «chia dải».**
   - Khung đậm như bên trái, nhưng chỉ có *một* mũi tên tới ô $(v_1,v_2)$.
   - Nhãn ngay dưới ô $(v_1, v_2)$, màu lam của dải 1: «đọc 2 số thay 4».
   - Bỏ hộp «giữ 2 số» đang đè lên đường cắt.

   Khi đó sinh viên thấy cùng một tác vụ trước và sau khi cắt, và thấy rằng một dải có chỗ cho nhiều tác vụ. Đây chính là điều s05-03 cần, vì dải 1 gồm $A_{11}$ và $A_{21}$.
3. **Thanh 125 đoạn:** ghi dưới ô tách ra «1 đoạn = 64 GB». Thêm một dòng dưới công thức: «chọn $\beta$ nhỏ nhất: $\beta=125$ (vì sao: s05-04)».

### lec02-s05-02: giả thiết lưu trữ, chỉ số, và làm nổi chỗ khác theo hàng

1. **Giả thiết:** thay chú thích «▷ $I$ chỉ đếm số tác vụ Map đọc» bằng câu ở dòng Giả thiết:
   > «$A$, $v$ lưu sẵn theo dải, mỗi đoạn $v$ một tệp; CHIA-DẢI chỉ chọn tệp, không đọc thêm. Mỗi tác vụ Map giữ được $N/\beta$ số.»

   Thêm dòng «**Đầu ra:** $y=Av$», như ở s04-03.
2. **CHIA-DẢI:** gộp dòng 2–3 thành «$X^{(\delta)}$, $v^{(\delta)}$ ← bản ghi, thành phần có $\lceil j/(N/\beta)\rceil=\delta$ ▷ dải rộng $N/\beta$ cột». Dòng tiết kiệm được dùng cho Đầu ra.
3. **NHÂN-THEO-DẢI:**
   - Đổi $X_p$, $Z_p$ thành $X_{\delta,p}$, $Z_{\delta,p}$; dòng 5 ghi «mọi $Z_{\delta,p}$».
   - Dòng 6 viết thành «song song với $z=0,\ldots,r-1$: $Y_z$ ← CHẠY-REDUCE(…)», rồi «$Y$ ← nối $Y_0,\ldots$».
   - Chú thích dòng 4: «▷ MAP-TÍCH tra bảng $j\mapsto v_j$ chỉ chứa $v^{(\delta)}$ (Lưu ý s04-03)».
4. **Làm nổi phần khác biệt:**
   - Tô nền xám nhạt cho dòng 5–8, kèm nhãn bên lề «như theo hàng (s04-03)».
   - Dòng 1–4 giữ nền đậm, vì đó là toàn bộ phần mới.

   Sinh viên nhìn một lần là biết cải tiến nằm ở đâu.
5. **Câu tính đúng:**
   > «Cột $j$ và $v_j$ cùng dải $\lceil j/(N/\beta)\rceil$, nên mỗi $a_{ij}v_j$ vẫn phát một lần với khóa $i$: bất biến s04-05 giữ nguyên.»

### lec02-s05-03: tách nghĩa «giá trị $v$» khỏi «chỉ số cột», và cho thấy màu dải

1. **Đầu ma trận:**
   - Thêm hàng nhỏ «cột 1 2 | 3 4».
   - Ô trên đổi thành «$v^{(1)}=(1,2)$ | $v^{(2)}=(3,4)$».
   - Trong các hộp tác vụ cũng ghi «$v^{(1)}$», «$v^{(2)}$» thay cho «(1, 2)», «(3, 4)».
2. **Màu dải đủ đậm:**
   - Nền $A_{11}$, $A_{21}$ và các cặp sau Combine của chúng dùng màu lam rõ; $A_{12}$, $A_{22}$ dùng màu lục rõ, cùng màu hai dải ở s05-01.
   - Thêm ngoặc dọc «dải 1», «dải 2» bên trái cột chia đầu vào.
   - Trong $L_4=[\,3,\ 8\,]$, số 3 màu lam, số 8 màu lục. Nhãn «từ hai dải» khi đó được thấy bằng màu, không chỉ bằng chữ.
3. **Nối hình với câu hỏi:**
   - Mỗi hộp tác vụ ghi «4 + 2 = 6 số».
   - Thay nhãn «đọc đoạn» bằng «$4\times6=24$; theo hàng $4\times8=32$».

   Đáp án (B) và phương án nhiễu (A) khi đó đọc được ngay trên hình.
4. **Nhãn dưới cột Map:** «8 cặp, $y$ như s04-04: chia dải chỉ đổi lượng đọc».
5. **Bố cục:** thu hộp Câu hỏi về một dòng. Hiện hộp này chiếm gần 40% chiều cao trang, làm hình chạy tay, phần chính của trang, bị ép xuống đáy.

### lec02-s05-04: kết luận chọn $\beta$, và tách bài tập bằng lượt bấm

1. **Đặt cạnh công thức cũ:** viết $I=n+m\cdot N/\beta$ và ghi nhỏ bên cạnh «theo hàng: $n+mN$». Nhãn (1)(2)(3) giữ nguyên.
2. **Bảng:**
   - Cột đầu đổi thành lưới 4×4 thu nhỏ, có vạch dải đậm và bốn phần tô theo màu dải: $\beta=1$ không vạch, chia theo hàng; $\beta=2$ một vạch, khối 2×2; $\beta=4$ ba vạch, chia theo cột.
   - Thêm nhãn «tốt nhất $H$» ở dòng $\beta=1$ và «xấu nhất $H$, tốt nhất $I$, bộ nhớ» ở dòng $\beta=4$, như s04-06.
3. **Trực quan, kèm kết luận:**
   > «Hàng có bản ghi ở cả $\beta$ dải gửi $\ge\beta$ cặp dù có Combine (Combine không gộp qua tác vụ, s03-05); ở ví dụ $H=4\beta$. $\beta$ tăng: $I$, bộ nhớ giảm, $H$ tăng ⇒ chọn $\beta$ nhỏ nhất vừa bộ nhớ.»

   Thêm «Thời gian: $n$ phép nhân, như theo hàng.»
4. **Bài tập 02.3:**
   - Ghi đề: «Không Combine: tính $C$ theo $n, m, N, \beta$; thử với ví dụ.»
   - Lời giải hiện sau một lượt bấm, gồm một dòng: $C=(n+mN/\beta)+n=2n+mN/\beta=32+8=40$ (không Combine: mỗi bản ghi một cặp, $H=n$).
   - Thêm một nhận xét ngắn: «bằng $C=40$ của theo hàng có Combine (s04-06)». Nhận xét này cho sinh viên thấy rằng chia dải đổi được lượng đọc lấy lượng gửi.
   - Chỗ trống cho các dòng thêm lấy từ việc rút hai dòng công thức $C$ về một dòng.

---

## Chấm điểm

So với lần trước, bản này tiến bộ ở chỗ gọi tên mốc «theo hàng», ghi $m_\delta$, thêm $H=4\beta$, gọn bảng, và viền đậm đường đi của hàng 4 trong hình chạy tay. Nhờ vậy bốn tiêu chí nhích lên nửa điểm.

Các chỗ «không rút ra được» quan trọng nhất vẫn còn: vì sao theo hàng không chạy được với $N=10^{12}$, vì sao $I$ không tính CHIA-DẢI, cách chọn $\beta$, đề bài tập. Ý 1 và ý 2 của mục Kể lại chưa làm được đầy đủ chỉ từ mặt trang, nên «Ý đồ của mạch» và «Hiểu trực quan thuật toán» dưới 9. Ý 3 cũng chưa đầy đủ (chọn $\beta$, Combine không gộp qua dải, đề bài tập), nên «Liên kết ví dụ–toán» dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

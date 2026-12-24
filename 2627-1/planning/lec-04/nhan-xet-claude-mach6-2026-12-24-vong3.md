# Nhận xét của Claude CLI (thay Codex): mạch 6 "Xếp hạng theo hai vai trò: HITS", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 12 trang (lec04-s06-00, lec04-s06-01, lec04-s06-02, lec04-s06-03, lec04-s06-04, lec04-s06-05, lec04-s06-06, lec04-s06-07, lec04-s06-08, lec04-s06-09, lec04-s06-10, lec04-s06-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xếp hạng theo hai vai trò: HITS" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s06-00, lec04-s06-01, lec04-s06-02, lec04-s06-03, lec04-s06-04, lec04-s06-05, lec04-s06-06, lec04-s06-07, lec04-s06-08, lec04-s06-09, lec04-s06-10, lec04-s06-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 6 (bản chỉnh sửa lần này): Xếp hạng theo hai vai trò: HITS (lec04-s06-00 … lec04-s06-11)

## Tóm tắt

Bản này chỉ sửa ba chỗ so với bản đã nhận xét trong `nhan-xet-truoc.md`:

- **lec04-s06-00:** phụ đề đổi thành danh sách từ khóa.
- **lec04-s06-01:** có tiêu đề mới; nhãn dãy số đổi từ "$h$:" thành "$(LL^{\mathsf T})^t\mathbf 1$:".
- **lec04-s06-04:** đầu vào ghi "$G$: các trang của truy vấn".

Các đề xuất ưu tiên 1–4 của lần trước đều chưa làm: chứng minh Mệnh đề, giả thiết của Định lý, trang cải tiến, dọn hình chạy tay, lý do trong bảng so sánh. Trong ba chỗ sửa, một chỗ giải quyết đúng vấn đề đã nêu (s06-04). Một chỗ thay vấn đề cũ bằng vấn đề mới (s06-01). Một chỗ làm mất câu nêu động cơ (s06-00), dù khớp với kiểu trang mở đầu của các mạch khác. Vì vậy điểm gần như giữ nguyên.

---

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ của 12 trang mạch 6, cộng với những gì đã học ở mạch 1–5.)*

### 1. Ý đồ của phần này

Mỗi trang cần hai điểm: điểm **trung tâm** $h$ đo xem trang trỏ tới những trang tốt nào, điểm **uy tín** $a$ đo xem trang được những trang tốt nào trỏ tới. Hai điểm tính từ nhau, nên phải lặp. Nếu lặp mà không chia thì số tăng mãi nhưng tỷ số ổn định dần, nên chỉ cần giữ tỷ số bằng cách chia cho phần tử lớn nhất. Mạch đi theo thứ tự: ma trận kề và lặp không chia → định nghĩa có chuẩn hóa, nghiệm là véc-tơ riêng của $LL^{\mathsf T}$ → so với PageRank → mã giả → chạy tay hai vòng → cài đặt → bất biến → giới hạn → chi phí → bài tập.

- **Vì sao cần hai điểm, vì sao một điểm PageRank không đủ:** không rút ra được từ trang chiếu (lec04-s06-00, s06-01). Phụ đề s06-00 giờ chỉ là danh sách từ khóa. Câu "trung tâm tốt trỏ tới uy tín tốt, và ngược lại" chỉ có ở lec04-s01-10. Sinh viên phải tự nhớ lại mạch 1, vì mạch 6 không nhắc.
- **HITS chạy trên đồ thị nào:** đã rút ra được. s06-04 ghi "các trang của truy vấn", khớp với s01-10.

### 2. Các phương pháp

**(a) Lặp không chia (lec04-s06-01)**
- *Ý tưởng:* cộng điểm qua liên kết, không chia, lặp nhiều vòng.
- *Kết quả trên trang:* $h_{\mathrm A}$ tăng 6 → 29 → 139. Tỷ số $h_{\mathrm B}/h_{\mathrm A}$ dừng ở 0,358, tỷ số $h_{\mathrm D}/h_{\mathrm A}$ dừng ở 0,717.
- **Các số $(6,3,1,4,0)$ tính thế nào, và vì sao một vòng hai lượt lại là "nhân với $LL^{\mathsf T}$":** không rút ra được từ trang chiếu (lec04-s06-01).
  - Nhãn mới $(LL^{\mathsf T})^t\mathbf 1$ dùng $LL^{\mathsf T}$ trước khi nó được giải thích. Lý do có ở dòng 3 của s06-02; ma trận có ở s06-08.
  - Trang không dẫn chiếu tới bảng vòng 1 của lec04-s01-11, nơi $(6,3,1,4,0)$ đã được tính bằng tay.
  - Sinh viên đọc tới đây chỉ biết $L$. Họ không tự tính lại được dãy số.

**(b) HITS (lec04-s06-02 … s06-06)**
- *Ý tưởng:* làm như (a), nhưng sau mỗi lượt chia cho số lớn nhất để chỉ giữ tỷ số.
- *Từng bước:*
  1. Mọi trang có trung tâm 1.
  2. Lượt uy tín: mỗi liên kết đẩy nguyên điểm trung tâm của trang nguồn sang uy tín của trang đích. Sau đó chia cho số lớn nhất.
  3. Lượt trung tâm: mỗi trang cộng uy tín của các trang nó trỏ tới. Lại chia cho số lớn nhất.
  4. Đo thay đổi lớn nhất của $h$. Nếu không quá ngưỡng thì dừng.
- *Vì sao giải được vấn đề:* trang trỏ tới nhiều trang uy tín thì có trung tâm cao, và ngược lại. Hình s06-03 cho thấy cụ thể: D góp vào $h_{\mathrm A}$ hai lần, qua hai đích chung B và C.
  - Định nghĩa có hai nghiệm: cụm A, B, D với $\mu\approx4{,}791$, và cặp C–E với $\mu=1$. Lặp từ $\mathbf 1$ thì được nghiệm có $\mu$ lớn nhất (s06-02).
  - **$\mu$ là số gì, vì sao nghiệm có $\mu$ lớn "thắng":** không rút ra được từ trang chiếu (lec04-s06-02). Dòng "Trực quan" chỉ nêu kết quả, không nêu lý do. Trang không nói $\mu$ chính là hệ số $h_{\mathrm A}$ tăng mỗi vòng (6 → 29 → 139, tức ×4,83, ×4,79), dù số liệu đã có sẵn ở s06-01.
- *Khác PageRank (bảng s06-03):* có hai véc-tơ; điểm qua cạnh nguyên vẹn; chia cho phần tử lớn nhất; không có dịch chuyển.
  - **Vì sao không chia theo bậc ra, vì sao bỏ dịch chuyển, và bỏ thì mất gì:** không rút ra được từ trang chiếu (lec04-s06-03).
- *Chạy tay:* bảng ở s06-05 và s06-06 kể lại được trọn hai vòng.
  - Hình cuối s06-05 thì không tự đọc được. A mang hai ô "1" và "3". C mang ba số "1/2", "2", "h = 1/6" cùng nhãn "+1/2". Hai ô "÷2", "÷3" lơ lửng.
  - Hình s06-06 trộn thời điểm: nhãn $h$ là $h^1$, nhãn $a$ là $a^2$, ô "h = 1/29" là $h^2$.
- *Vì sao $h_{\mathrm C}\to0$:* kể được phần lớn nhờ "C → E: hệ số 1" và dãy $1/6, 1/29, 1/139$. Câu "C, E nhân 1" vẫn dễ hiểu lầm thành "điểm của E cũng nhân 1".

**(c) HITS là lặp lũy thừa trên $LL^{\mathsf T}$ (lec04-s06-08, s06-09)**
- *Ý tưởng:* hai lượt gộp lại thành một lần nhân với $LL^{\mathsf T}$ rồi chuẩn hóa.
- *Từng bước:* tách véc-tơ 1 theo các véc-tơ riêng. Mỗi vòng, phần thứ $i$ nhân với $\lambda_i$. Chia cho $\lambda_1^t$ thì chỉ phần thứ nhất còn lại.
- **Vì sao tách được, vì sao phần thứ nhất khác 0, vì sao các phần khác co về 0 (cần $0\le\lambda_i<\lambda_1$):** không rút ra được từ trang chiếu (lec04-s06-09).
- **Vì sao Mệnh đề "CHUẨN-HÓA-MAX chia cho số dương" đúng:** không rút ra được từ trang chiếu (lec04-s06-08).
- **Ý "kết thúc: lặp lũy thừa trên $LL^{\mathsf T}$" cho biết gì khi thuật toán dừng:** không rút ra được từ trang chiếu (lec04-s06-08).

**(d) Trường hợp biên A→B, C→D (lec04-s06-09)**
- **Nghĩa của "↦", vì sao B, D về 0, vì sao tỷ số A:C giữ nguyên, và sửa thế nào:** không rút ra được từ trang chiếu (lec04-s06-09).

**(e) Chi phí (lec04-s06-10)**
- Kể được: mỗi vòng $8n+2\ell$ phép toán, bộ nhớ $24n$ byte, sai số mỗi vòng nhân khoảng 0,41.
- **"Δ không cho cận" nghĩa là gì; số vòng xấu nhất là bao nhiêu:** không rút ra được từ trang chiếu (lec04-s06-10).

### 3. Các công thức chính

| Công thức (trang) | Kể bằng lời | Trạng thái |
|---|---|---|
| $L_{ij}=1$ khi $i\to j$ (s06-01) | Hàng $i$ là các đích của $i$; cột $j$ là các nguồn của $j$ | Kể được. **Hàng dùng cho lượt trung tâm, cột dùng cho lượt uy tín: trang không nói ra (s06-01)** |
| $(LL^{\mathsf T})^t\mathbf 1$ và hai dãy tỷ số (s06-01) | Trung tâm không chia sau $t$ vòng; tỷ số ổn định | **Một phần.** $LL^{\mathsf T}$ chưa được giải thích: không rút ra được (s06-01) |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$, $N(z)=z/\max_iz_i$ (s06-02) | (1) cộng $h$ của các trang nguồn; (2) cộng $a$ của các trang đích; (3) chia cho số lớn nhất | Kể được |
| $N(cz)=N(z)$ (s06-02) | Nhân cả véc-tơ với một số dương thì kết quả chuẩn hóa không đổi; nhờ vậy gộp được hai lần $N$ | Kể được |
| $LL^{\mathsf T}h=\mu h$ và hai cặp nghiệm (s06-02) | Nghiệm là véc-tơ riêng | **Một phần.** $\mu$ đo gì: không rút ra được (s06-02). Ký hiệu $\mu$ trùng với biến trong CHUẨN-HÓA-MAX (s06-04); s06-09 lại dùng $\nu$, $\lambda$ |
| $\Delta=\max_i\lvert h'_i-h_i\rvert$ (s06-04, s06-06) | Thay đổi lớn nhất của một trang giữa hai vòng | Kể được |
| $h^t=N((LL^{\mathsf T})^th^0)$ và các ô của $LL^{\mathsf T}$ (s06-08) | Ô (1) = số đích chung của A, D; ô (2) = bậc ra của A | Kể được. Đây là chỗ nối ngược về s06-01 |
| $\mathbf 1=\sum\gamma_i\psi_i$, các phần (1), (2), (3) (s06-09) | Phần của $\psi_i$ trong véc-tơ 1; phần giữ lại; phần co về 0 | Kể được nghĩa từng phần. **Giả thiết làm phép tách đúng: không rút ra được (s06-09)** |
| Hàng A, $\nu^2-5\nu+1=0$, $\lambda_2=2$ (s06-09) | Thế $h_{\mathrm B}$, $h_{\mathrm D}$ vào hàng A | **Một phần.** Trang không ghi $h_{\mathrm B}$, $h_{\mathrm D}$ lấy từ hàng B, D. Vì sao 2 là trị riêng lớn thứ hai (các trị riêng còn lại 1; 0,209; 0 không được liệt kê): không rút ra được |
| $(1,1,1,1)\mapsto(1,0,1,0)$ (s06-09) | — | **Không rút ra được (s06-09)** |
| $K(8n+2\ell)$; sai số nhân khoảng $\lambda_2/\lambda_1$ (s06-10) | $K$ vòng, mỗi vòng $8n+2\ell$; sai số mỗi vòng co khoảng 0,41 lần | Kể được. **"Δ không cho cận": không rút ra được (s06-10)** |

Tôi đã kiểm lại toàn bộ số liệu và tất cả đều đúng:
- $(LL^{\mathsf T})^3\mathbf 1=(139,53,1,98,0)$;
- $h^*$ và $a^*$, với $a^*_{\mathrm A}=0{,}358/1{,}717=0{,}209$;
- véc-tơ riêng $(0,-2,0,1,0)$ ứng với $\lambda=2$;
- sai số 0,167 (C), 0,056 (B), 0,023 (B);
- dừng ở vòng 7 với $\Delta_7\approx0{,}00098\le10^{-3}$.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Hiện trạng | Mức thực hiện |
|---|---|---|
| **Ưu tiên 1, s06-08:** chứng minh một dòng cho Mệnh đề; viết lại ý "kết thúc" | Không đổi | **Chưa** |
| **Ưu tiên 1, s06-09:** dòng giả thiết (đối xứng, $\lambda_i\ge0$, $\gamma_1>0$); "hàng B, D cho…"; liệt kê trị riêng; nối $1/(\lambda_1-2)=0{,}358$ về s06-01 | Không đổi | **Chưa.** Chỗ nối 0,358 là liên kết ví dụ–toán giá trị nhất của mạch, vẫn chưa nói ra |
| **Ưu tiên 1, ký hiệu:** đổi $\mu$ thành $\lambda$ ở s06-02; thêm "tích hai số chia" ở s06-06 | Không đổi | **Chưa** |
| **Ưu tiên 2:** trang cải tiến HITS có dịch chuyển, gộp s06-08 với s06-09 để có chỗ | Không có | **Chưa.** Vẫn là chỗ lệch trình tự lớn nhất |
| **Ưu tiên 3, s06-01:** đổi "$h$:" thành "trung tâm không chia, lặp như vòng 1 (lec04-s01-11)"; thêm dòng hàng/cột | Nhãn đổi thành "$(LL^{\mathsf T})^t\mathbf 1$:" | **Làm khác đề xuất, chưa đạt.** Hết lỗi dùng $h$ trước định nghĩa, nhưng giờ dùng $LL^{\mathsf T}$ trước khi giải thích. Hai dòng dưới vẫn ghi $h_{\mathrm B}/h_{\mathrm A}$. Chưa dẫn chiếu s01-11, chưa có dòng hàng/cột |
| **Ưu tiên 3, s06-05:** mỗi đỉnh hai ô cố định; bỏ "÷2", "÷3"; đưa $\Delta_0$ vào bảng | Không đổi | **Chưa** |
| **Ưu tiên 3, s06-06:** nhãn ghi rõ thời điểm; tách màu hai nhãn "+1"; chữa chỉ số $i$ đè lên số 23; viết lại lời giải | Không đổi. Chỉ số $i$ dưới "max" vẫn đè lên "23" | **Chưa** |
| **Ưu tiên 3, màu:** mỗi lượt một màu trên mọi trang | Vẫn ba quy ước khác nhau: s06-01 nét đôi là "cột B"; s06-03 xanh/xanh lục; s06-05, s06-06 nâu và nét đôi | **Chưa** |
| **Ưu tiên 4, s06-02:** hình hai cụm; câu "Trực quan" có lý do; ghi $\lambda=\max_i(LL^{\mathsf T}h)_i$ | Không đổi | **Chưa** |
| **Ưu tiên 4, s06-03:** lý do trong bảng; nhãn "$h_{\mathrm D}$ góp vào $h_{\mathrm A}$ 2 lần" | Không đổi | **Chưa** |
| **Ưu tiên 5, s06-04:** đầu vào là đồ thị các trang của truy vấn | "$G$: các trang của truy vấn, ít nhất một liên kết" | **Đạt.** Khớp s01-10. Còn thiếu chú thích LƯỢT-UY-TÍN = (1), LƯỢT-TRUNG-TÂM = (2) của s06-02 |
| **Ưu tiên 5, s06-10:** hàng xấu nhất; diễn giải "Δ không cho cận"; nhãn trang trên cột; nói rõ $n$, $\ell$ của đồ thị con | Không đổi | **Chưa** |
| **Ưu tiên 5, s06-07:** thêm hai ý cài đặt | Không đổi, trang vẫn trống hơn nửa | **Chưa** |
| **Nhỏ, s06-00:** thêm vế "trung tâm tốt trỏ tới uy tín tốt" vào phụ đề | Phụ đề cũ ("trang danh mục dẫn đường tốt nhưng ít nội dung…") bị thay bằng danh sách từ khóa | **Ngược hướng.** Khớp kiểu s02-00 … s05-00, nhưng mạch 6 mất câu nêu động cơ duy nhất. Cần bù ở s06-01 (xem đề xuất) |
| **Nhỏ, s06-01:** đổi "tỷ số dừng dần" thành "ổn định dần" | Không đổi | **Chưa** |

---

## Lệch trình tự NT-DSFA-14

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | Có ở mạch 1 (s01-10, s01-11, s01-12). Mạch 6 không nhắc lại ứng dụng, đúng quy tắc | Không lệch. Nhưng mạch 6 giờ không còn câu nào nhắc lại bài toán (s06-00) |
| Tính chất của bài toán, có chứng minh | s06-02: nghiệm là véc-tơ riêng, chứng minh một dòng; có hai nghiệm | Lệch nhẹ. Các số $h^*$, $a^*$ dùng ở s06-02 nhưng đến s06-09 mới tính. $LL^{\mathsf T}$ xuất hiện ở s06-01 trước khi tính chất này giải thích nó |
| Ý tưởng | s06-01 (giữ tỷ số) và s06-03 (hai lượt, chia cho max), bị s06-02 chen giữa | Lệch nhẹ: ý tưởng bị tách làm hai |
| Mã giả, hàm con có tên, gọi lại | s06-04, bốn hàm con | Đạt |
| Chạy tay ngay sau mã giả, hiện dần | s06-05, s06-06, có lượt bấm | Đạt. Hình ở trạng thái cuối vẫn rối |
| Cài đặt, không có mã | s06-07, ba ý | Đạt, nhưng mỏng |
| Đánh giá: bất biến và cách giữ | s06-08 | **Lệch:** Mệnh đề không có chứng minh; ý "kết thúc" không nói khi dừng thì có gì |
| Đánh giá: thời gian, bộ nhớ | s06-10 | Đạt |
| Đánh giá: tốt nhất, xấu nhất, trung bình | Có "tốt nhất 1; năm trang: 7" | **Lệch:** thiếu xấu nhất và trung bình. "Tốt nhất 1" không kèm ví dụ đồ thị |
| Cải tiến, vòng rút gọn | Không có | **Lệch:** trường hợp biên ở s06-09 nêu đúng vấn đề cần cải tiến rồi bỏ lửng |
| Bài tập cuối mạch | s06-11, có hình | Đạt |

---

## Vấn đề và đề xuất (theo mức ưu tiên)

### Ưu tiên 1: cho $\lambda_1$ hiện ra ngay từ ví dụ, nối s06-01, s06-02 và s06-06 bằng một con số

Với sinh viên, chỗ hổng lớn nhất là $\mu$ ở s06-02: một chữ cái từ đâu ra. Thật ra con số này đã có sẵn trên s06-01: $29/6\approx4{,}83$, $139/29\approx4{,}79$. Lời giải ở s06-06 và trang cài đặt s06-07 cũng đã nói "A nhân gần 4,8".

**lec04-s06-01**
- Thêm dòng nhắc lại ngay dưới tiêu đề, để bù cho phụ đề đã mất ở s06-00: "Nhắc lại (lec04-s01-10, s01-11): trung tâm tốt trỏ tới uy tín tốt, và ngược lại; vòng 1 cho trung tâm $(6,3,1,4,0)$."
- Thay ba dòng công thức bằng một bảng nhỏ, hiện dần theo cột:

| vòng $t$ | 1 | 2 | 3 | giới hạn |
|---|---|---|---|---|
| $h_{\mathrm A},h_{\mathrm B},h_{\mathrm C},h_{\mathrm D}$ không chia | 6, 3, 1, 4 | 29, 12, 1, 20 | 139, 53, 1, 98 | — |
| $h_{\mathrm A}$ tăng | ×6 | ×4,83 | ×4,79 | $\lambda_1\approx4{,}791$ |
| $h_{\mathrm B}/h_{\mathrm A}$ | 0,50 | 0,41 | 0,38 | 0,358 |
| $h_{\mathrm D}/h_{\mathrm A}$ | 0,67 | 0,69 | 0,71 | 0,717 |

  - Nhãn hàng đầu ghi "lượt uy tín rồi lượt trung tâm, không chia", thay cho "$(LL^{\mathsf T})^t\mathbf 1$".
  - Không thêm hàng $h_{\mathrm C}/h_{\mathrm A}$, để khỏi lộ đáp án câu hỏi ở s06-05.
  - Đổi "dừng dần" thành "ổn định dần".
- Dưới hình, thêm một dòng: "hàng $i$: đích của $i$, dùng cho lượt trung tâm; cột $j$: nguồn của $j$, dùng cho lượt uy tín".

**lec04-s06-02**
- Đổi $\mu$ thành $\lambda$, vì $\mu$ đã là biến trong CHUẨN-HÓA-MAX ở s06-04.
- Ghi cạnh dấu ⟹: "$\lambda$ = hệ số trang lớn nhất tăng mỗi vòng khi không chia (lec04-s06-01)".
- Đổi "Trực quan" thành: "Cụm A, B, D tăng ×4,79 mỗi vòng, cặp C–E chỉ ×1. Sau khi chia cho số lớn nhất, cặp C–E co về 0, nên lặp từ $\mathbf 1$ được cặp có $\lambda$ lớn nhất."
- Thêm hình nhỏ: đồ thị năm trang, cụm A, B, D tô một màu với nhãn "×4,79 mỗi vòng", cặp C→E tô màu khác với nhãn "×1". Lấy chỗ bằng cách chuyển $N(cz)=N(z)$ lên cùng dòng với $N(z)$.

**lec04-s06-06**, dưới dòng $\Delta_1$: "tích hai số chia của một vòng: $2\cdot3=6$; $\tfrac53\cdot\tfrac{29}{10}=\tfrac{29}6\approx4{,}83$; dần về $\lambda_1$". Như vậy trị riêng mọc ra từ chính bảng chạy tay. Lý do: ở điểm dừng, $L^{\mathsf T}h=c_a a$ và $La=c_h h$, nên $LL^{\mathsf T}h=c_ac_h h$.

### Ưu tiên 2: lấp các lỗ chứng minh (lec04-s06-08, s06-09)

Các đề xuất này giữ nguyên từ lần trước vì chưa làm.

**lec04-s06-08**
- Chứng minh Mệnh đề trong một dòng: "Có cạnh $i\to j$ và $h^0_i=1>0$. Nếu $h_i>0$ thì $a_j\ge h_i>0$, rồi $h'_i\ge a_j>0$; cạnh ấy giữ $h_i>0$ ở mọi vòng."
- Viết lại ý "kết thúc": "dừng ở vòng $t$: trả $h^t=N((LL^{\mathsf T})^t\mathbf 1)$, tức $t$ bước lặp lũy thừa; hội tụ ở trang sau".

**lec04-s06-09**
- Thêm dòng giả thiết ngay dưới Định lý: "$LL^{\mathsf T}$ đối xứng nên các $\psi_i$ trực chuẩn và tách được $\mathbf 1$. Vì $h^{\mathsf T}LL^{\mathsf T}h=\lVert L^{\mathsf T}h\rVert^2\ge0$ nên $\lambda_i\ge0$, do đó (3) co về 0. Vì $\psi_1\ge0$, $\psi_1\ne0$ nên $\gamma_1=\langle\mathbf 1,\psi_1\rangle>0$."
- Thêm "hàng B, D cho $h_{\mathrm B}$, $h_{\mathrm D}$; thế vào hàng A".
- Thêm dòng liệt kê: "trị riêng: khối A, B, D cho 4,791; 2; 0,209; khối C cho 1; khối E cho 0".
- Thêm dòng nối: "$h_{\mathrm B}/h_{\mathrm A}=1/(\lambda_1-2)=0{,}358$, $h_{\mathrm D}/h_{\mathrm A}=2/(\lambda_1-2)=0{,}717$: đúng cột giới hạn ở lec04-s06-01".

### Ưu tiên 3: thêm cải tiến rút gọn, lấy trường hợp biên làm điểm xuất phát (trang mới, xem ngân sách)

Tiêu đề đề xuất: *Cải tiến: thêm dịch chuyển để giới hạn không tùy $h^0$*. Trang này khớp với câu mở đầu của bài ở lec04-s01-01 ("đổi nơi dịch chuyển hoặc tách hai vai trò"): cải tiến ghép lại hai ý đó.

- **Vấn đề:** chuyển trường hợp biên từ s06-09 sang đây.
  - Vẽ hình bốn trang A→B, C→D, kèm $LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$.
  - Chú thích: B, D không trỏ đi đâu nên $h=0$; A, C mỗi vòng nhân 1 nên giữ nguyên tỷ số ban đầu.
  - Ghi rõ "$h^0\ \mapsto$ giới hạn".
- **Ý tưởng:** mỗi trang thêm một liên kết yếu $\varepsilon$ tới mọi trang, tức "dịch chuyển" mà bảng s06-03 ghi "không". Khi đó mọi ô của $L_\varepsilon L_\varepsilon^{\mathsf T}$ đều dương, nên $\lambda_1$ đơn. Cách làm này gần với randomized HITS của Ng, Zheng, Jordan (2001).
- **Mã giả rút gọn:**
  - LƯỢT-UY-TÍN-ε(G, h, ε): a ← LƯỢT-UY-TÍN(G, h); S ← Σᵢ hᵢ; aⱼ ← aⱼ + εS với mọi j.
  - LƯỢT-TRUNG-TÂM-ε làm tương tự.
  - HITS-ε là HITS với hai lời gọi được thay.
- **Số liệu** (tôi đã kiểm tra với $\varepsilon=0{,}1$): $\lambda_1\approx1{,}534$, $\lambda_2=1$. Cả $(1,1,1,1)$ và $(1,1,\tfrac12,1)$ đều về $h^*\approx(1;\,0{,}193;\,1;\,0{,}193)$.
- **Hình:** hai cột "không ε" và "ε = 0,1", mỗi cột có hai thanh ứng với hai khởi tạo. Cột trái ra hai kết quả khác nhau, cột phải ra cùng một kết quả.
- **Chi phí:** mỗi lượt thêm $2n$, một vòng thành $12n+2\ell$; bộ nhớ vẫn $24n$ byte. Cái giá: thứ hạng bị kéo nhẹ về đều.
- Ngoài phạm vi chấm: nếu thêm trang này, ô "cải tiến" của cột HITS ở s07-01 và tài liệu tham khảo ở s07-07 cần một dòng tương ứng.

### Ưu tiên 4: dọn hình chạy tay và thống nhất ký hiệu (lec04-s06-01, s06-05, s06-06)

**lec04-s06-05**
- Mỗi đỉnh có hai ô cố định: ô $a$ dưới đỉnh, ô $h$ trên đỉnh.
- Mỗi lượt bấm ghi đè số trong ô và gạch số cũ, ví dụ ở C: "a: 2 → 1", "h: 1/2 → 1/6".
- Bỏ hai ô "÷2", "÷3" lơ lửng, vì phép chia đã có trong bảng.
- Đưa "$\Delta_0=1$ ở E" thành hàng thứ năm của bảng, cùng kiểu với $\Delta_1$ ở s06-06.

**lec04-s06-06**
- Nhãn ghi rõ thời điểm: "$h^1=\ldots$", "$a^2=\ldots$". Tại C viết "$h$: 1/6 → 1/29" thay cho ô "h = 1/29" rời.
- Hai nhãn "+1" gần cạnh A→B thuộc hai lượt khác nhau: "+1" cạnh ô 5/3 thuộc lượt uy tín, "+1" cạnh ô 29/10 thuộc lượt trung tâm. Hai nhãn cần hai màu khác nhau.
- Viết $\max_i$ trên cùng dòng, để chỉ số $i$ không đè lên số 23.
- Viết lại lời giải: "C chỉ trỏ E, E chỉ được C trỏ: không chia thì $h_{\mathrm C}$ luôn bằng 1, còn $h_{\mathrm A}$ = 6, 29, 139; nên $h_{\mathrm C}=1/6, 1/29, 1/139\to0$."

**Màu, trên mọi trang:** lượt uy tín xanh liền, lượt trung tâm xanh lục nét đứt, như s06-03. Bỏ màu nâu ở s06-05, s06-06. Ở s06-01, bỏ nét đôi cho "cột B" và dùng nền tô như ô bảng.

### Ưu tiên 5: chi phí đọc được bằng số của ví dụ (lec04-s06-10)

- **Hàng "số vòng":**
  - Ghi "tốt nhất 1 (khi $LL^{\mathsf T}\mathbf 1$ tỷ lệ với $\mathbf 1$, ví dụ vòng A→B→A)".
  - Ghi "xấu nhất: không có cận theo $n$; số vòng ≈ ln(sai số đầu/τ)/ln(λ₁/λ₂); λ₁ kép thì kết quả tùy $h^0$".
  - Ghi "trung bình: không có phân phối đầu vào tự nhiên; tùy phổ".
  - Trên ví dụ, $0{,}056\cdot0{,}417^{t-2}\le10^{-3}$ cho $t=7$, khớp với "năm trang: 7". Sinh viên thấy công thức dự đoán đúng số vòng đã chạy.
- **Diễn giải "Δ không cho cận" bằng số:**
  - Đặt cột $\Delta_t$ cạnh mỗi cột sai số: vòng 3 có $\Delta=0{,}033$, sai số $0{,}023$; vòng 7 có $\Delta=0{,}00098$, sai số $0{,}0007$.
  - Chú thích: "sai số ≈ $\tfrac{q}{1-q}\Delta$ với $q=\lambda_2/\lambda_1$: ở đây $0{,}71\Delta$; nếu $q=0{,}99$ thì $\approx99\Delta$. Khác PageRank (lec04-s02-08): $q$ không biết trước."
- Thêm nhãn trang mang sai số trên từng cột: C, B, B.

### Ưu tiên 6: lý do trong bảng so sánh, và trang cài đặt (lec04-s06-03, s06-07, s06-04)

**lec04-s06-03**
- Hàng "qua cạnh": thêm "không chia: trỏ tới nhiều trang tốt thì phải tốt hơn".
- Hàng "dịch chuyển: không": thêm "→ trường hợp biên, cải tiến".
- Đổi nhãn thành "$h_{\mathrm D}$ góp vào $h_{\mathrm A}$ 2 lần".

**lec04-s06-07:** thêm hai ý.
- "Giữ $h$ cũ đến khi tính xong Δ."
- "Bộ nhớ $24n$ byte = ba véc-tơ $h$, $h'$, $a$; danh sách cạnh tính riêng."

**lec04-s06-04:** chú thích LƯỢT-UY-TÍN = (1) $L^{\mathsf T}h$, LƯỢT-TRUNG-TÂM = (2) $La$ của s06-02.

---

## Ngân sách trang (NT-DSFA-16, trần 72)

Đếm theo `cac-mach-khac.md`, mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang, đúng bằng trần**. Mạch 8 là bài tập trên lớp nên không tính. Mọi đề xuất trên giữ mạch 6 ở 12 trang. Chỉ trang cải tiến cần chỗ, và chỗ ấy lấy từ việc gộp hai trang:

| Mới | Nội dung | Nguồn |
|---|---|---|
| s06-00 … s06-07 | Như hiện tại, sửa tại chỗ theo ưu tiên 1, 4, 6 | sửa |
| s06-08 | **Tính đúng và giới hạn** | **gộp lec04-s06-08 với s06-09** |
| s06-09 | Chi phí, có hàng xấu nhất và cột Δ | lec04-s06-10, sửa |
| s06-10 | **Cải tiến: HITS có dịch chuyển**, mở đầu bằng trường hợp biên | **mới, dùng chỗ do gộp s06-08 với s06-09** |
| s06-11 | Bài tập | giữ |

Bố cục trang gộp:
- **Cột trái:** Mệnh đề kèm chứng minh một dòng; bất biến (ba ý).
- **Cột phải:**
  - khối $\begin{pmatrix}3&1&2\\1&2&0\\2&0&2\end{pmatrix}$ cho A, B, D, kèm "C: 1, E: 0" và hai chú thích (1), (2);
  - dòng $LL^{\mathsf T}\mathbf 1=(6,3,1,4,0)$;
  - ba dòng tính $\nu$ cùng danh sách trị riêng.
- **Đáy trang:** Định lý 04.28, dòng tách $\mathbf 1=\sum\gamma_i\psi_i$, dòng giả thiết.
- **Bỏ:** dòng $(LL^{\mathsf T})^2\mathbf 1$, vì bảng mới ở s06-01 đã có. Trường hợp biên chuyển sang trang cải tiến.

Nếu trang gộp quá dày: chuyển việc giải $\nu$ trên đồ thị năm trang thành gợi ý mẫu cho câu (b) của s06-11. Không lấy chỗ bằng cách bỏ s06-07, vì bước cài đặt là bắt buộc.

---

## Chấm điểm

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ chỉ từ mặt trang. Còn thiếu:
- lý do cần hai điểm, nay mất hẳn khỏi s06-00;
- cách ra các số ở s06-01;
- nghĩa của $\mu$;
- giả thiết của Định lý và chứng minh Mệnh đề;
- lý do $\lambda_2=2$;
- trường hợp biên;
- "Δ không cho cận".

Vì vậy ba tiêu chí có điều kiện đều dưới 9.

So với bản trước:
- s06-04 tiến một bước: đầu vào đã khớp bài toán ở mạch 1.
- s06-01 đổi lỗi này lấy lỗi khác: hết dùng $h$ trước định nghĩa, nhưng giờ dùng $LL^{\mathsf T}$ trước khi giải thích.
- s06-00 mất câu nêu động cơ.
- Các phần còn lại không đổi.

Điểm giữ nguyên như lần trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

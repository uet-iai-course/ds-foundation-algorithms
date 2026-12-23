# Nhận xét của Claude CLI (thay Codex): mạch 6 "Xếp hạng theo hai vai trò: HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 12 trang (lec04-s06-00, lec04-s06-01, lec04-s06-02, lec04-s06-03, lec04-s06-04, lec04-s06-05, lec04-s06-06, lec04-s06-07, lec04-s06-08, lec04-s06-09, lec04-s06-10, lec04-s06-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong1.md`.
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
# Nhận xét mạch 6 (bản sau chỉnh sửa): Xếp hạng theo hai vai trò: HITS (lec04-s06-00 … lec04-s06-11)

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ của 12 trang mạch 6, cộng với những gì đã học ở mạch 1–5.)*

### 1. Ý đồ của phần này

Trang danh mục dẫn đường tốt nhưng có ít nội dung. Vì vậy mỗi trang cần hai điểm: điểm **trung tâm** $h$ đo trang đó dẫn tới đâu, và điểm **uy tín** $a$ đo trang đó được những trang nào trỏ tới. Hai điểm tính từ nhau nên phải lặp. Nếu lặp mà không chia thì các số tăng mãi, nhưng tỷ số giữa chúng ổn định dần. Vì thế ta chỉ giữ tỷ số bằng cách chia cho phần tử lớn nhất. Mạch đi theo trình tự: ma trận kề và lặp không chia → định nghĩa có chuẩn hóa, nghiệm là véc-tơ riêng của $LL^{\mathsf T}$, có hai nghiệm → so với PageRank → mã giả → chạy tay hai vòng → cài đặt → bất biến (lặp lũy thừa) → giới hạn → chi phí → bài tập.

- **Vì sao một điểm PageRank không đủ cho trang danh mục:** chỉ rút ra được một phần (lec04-s06-00). Phụ đề nói "nên mỗi trang cần hai điểm", nhưng không nói PageRank làm sai ở đâu. Câu "trung tâm tốt trỏ tới uy tín tốt, và ngược lại" chỉ có ở lec04-s01-10.
- **HITS chạy trên đồ thị nào (cả Web hay đồ thị các trang của một truy vấn):** không rút ra được từ trang chiếu (lec04-s06-04, s06-10). Đầu vào chỉ ghi "$G$ có ít nhất một liên kết".

### 2. Các phương pháp

**(a) Lặp không chia (lec04-s06-01)**
- *Ý tưởng:* cộng điểm qua liên kết mà không chia, lặp nhiều vòng.
- *Từng bước:* mọi trang có trung tâm 1. Mỗi trang cộng trung tâm của các trang trỏ tới nó để ra uy tín. Mỗi trang cộng uy tín của các trang nó trỏ tới để ra trung tâm mới. Lặp lại.
- *Kết quả:* $h_{\mathrm A}$ tăng 6 → 29 → 139, còn hai tỷ số $h_{\mathrm B}/h_{\mathrm A}$ và $h_{\mathrm D}/h_{\mathrm A}$ dừng ở 0,358 và 0,717. Câu chốt "nên chỉ cần giữ tỷ số" đã có trên trang.
- **Các số $(6,3,1,4,0)$ được tính ra sao:** không rút ra được từ trang chiếu (lec04-s06-01). Trang dùng $h$ trước khi định nghĩa và không nhắc rằng đây là vòng 1 của lec04-s01-11. Sinh viên chỉ kể lại được nếu còn nhớ mạch 1.

**(b) HITS (lec04-s06-02 … s06-06)**
- *Ý tưởng:* làm như (a), nhưng sau mỗi lượt chia cho số lớn nhất để trang đứng đầu luôn có điểm 1.
- *Từng bước:*
  1. Mọi trang có trung tâm 1.
  2. Lượt uy tín: mỗi liên kết đẩy nguyên điểm trung tâm của trang nguồn sang uy tín của trang đích. Sau đó chia cho số lớn nhất.
  3. Lượt trung tâm: mỗi trang cộng uy tín của các trang nó trỏ tới. Lại chia cho số lớn nhất.
  4. Đo thay đổi lớn nhất của $h$. Nếu không vượt ngưỡng thì dừng.
- *Vì sao giải được vấn đề:* trang trỏ tới nhiều trang uy tín thì thành trung tâm, và ngược lại.
  - Trên ví dụ có hai cặp nghiệm: cụm A, B, D với $\mu\approx4{,}791$, và cặp C–E với $\mu=1$. Lặp từ $h=\mathbf 1$ thì được cặp có $\mu$ lớn nhất (lec04-s06-02).
  - Hình ở lec04-s06-03 giải thích rõ: D góp vào trung tâm của A hai lần, qua hai đích chung B và C.
- *Khác PageRank (bảng lec04-s06-03):*
  - có hai véc-tơ thay vì một;
  - điểm đi qua cạnh nguyên vẹn, không chia cho bậc ra;
  - chia cho phần tử lớn nhất thay vì giữ tổng bằng 1;
  - không có dịch chuyển.
  - **Vì sao không chia theo bậc ra và vì sao bỏ dịch chuyển:** không rút ra được từ trang chiếu (lec04-s06-03).
- *Chạy tay:* kể lại được trọn hai vòng. Vòng 1 kết thúc ở $\Delta_0=1$ (ở E), vòng 2 ở $\Delta_1\approx0{,}13$ (ở C).
- *Vì sao $h_{\mathrm C}$ giảm dần về 0:* kể được phần lớn.
  - Nhãn "C → E: hệ số 1" cùng lời giải "không chia, C, E nhân 1, A nhân gần 4,8" và dãy $1/6, 1/29, 1/139$ cho thấy cặp C–E chỉ nuôi nhau với hệ số 1, còn A tăng gần 4,8 lần mỗi vòng.
  - Lý do C–E có hệ số 1 (C chỉ trỏ E, E chỉ được C trỏ) thì sinh viên phải tự nhìn ra từ hình.

**(c) HITS là lặp lũy thừa trên $LL^{\mathsf T}$ (lec04-s06-08, s06-09)**
- *Ý tưởng:* hai lượt gộp lại đúng bằng một lần nhân với $LL^{\mathsf T}$ rồi chuẩn hóa. Vì vậy $h$ hội tụ về véc-tơ riêng của trị riêng lớn nhất.
- *Từng bước:*
  1. Tách véc-tơ toàn 1 thành các phần theo véc-tơ riêng.
  2. Mỗi vòng, phần thứ $i$ bị nhân với $\lambda_i$.
  3. Chia cho $\lambda_1^t$ thì chỉ phần thứ nhất được giữ lại, các phần khác co về 0.
- **Vì sao tách được véc-tơ 1, vì sao phần thứ nhất khác 0, vì sao $(\lambda_i/\lambda_1)^t$ co về 0 (cần $0\le\lambda_i<\lambda_1$):** không rút ra được từ trang chiếu (lec04-s06-09).
- **Vì sao "Mệnh đề: CHUẨN-HÓA-MAX chia cho số dương" đúng:** không rút ra được từ trang chiếu (lec04-s06-08).

**(d) Trường hợp biên A→B, C→D (lec04-s06-09)**
- **Ký hiệu "↦" nghĩa là gì, vì sao B, D về 0, vì sao tỷ số A:C giữ nguyên, và làm gì để sửa:** không rút ra được từ trang chiếu (lec04-s06-09). Vấn đề được nêu rồi bỏ lửng, mạch không có phần cải tiến.

### 3. Các công thức chính

| Công thức (trang) | Kể bằng lời | Trạng thái |
|---|---|---|
| $L_{ij}=1$ khi $i\to j$ (s06-01) | Hàng $i$: các trang mà $i$ trỏ tới. Cột $j$: các trang trỏ tới $j$. Hình tô "hàng A", "cột B" | Kể được. **Hàng dùng cho lượt trung tâm, cột dùng cho lượt uy tín: trang không nói ra (s06-01)** |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$, $N(z)=z/\max_i z_i$ (s06-02) | (1) uy tín = cộng $h$ của các trang nguồn; (2) trung tâm = cộng $a$ của các trang đích; (3) chia cho số lớn nhất | Kể được |
| $N(cz)=N(z)$ (s06-02) | Nhân cả véc-tơ với một số dương thì kết quả chuẩn hóa không đổi. Được dùng ngay ở dòng dưới để gộp hai lần $N$ | Kể được (trang không ghi chỗ nào dùng nó, nhưng đặt liền kề nên đoán được) |
| $LL^{\mathsf T}h=\mu h$ (s06-02) | Nghiệm là véc-tơ riêng của $LL^{\mathsf T}$ | Một phần. **$\mu$ là số nào (bằng $\max_i(LL^{\mathsf T}h)_i$, cũng bằng tích hai số chia của một vòng): không rút ra được từ trang chiếu (s06-02).** Thêm nữa, $\mu$ ở đây trùng ký hiệu với $\mu$ trong CHUẨN-HÓA-MAX (s06-04), còn s06-09 lại dùng $\nu$ và $\lambda$ |
| $h^*$, $a^*$ và nghiệm $\mu=1$ (s06-02) | Hai cặp nghiệm trên cùng đồ thị | Kể được. Các số $0{,}358$, $0{,}717$ từ đâu ra thì phải chờ đến s06-09 |
| $\Delta=\max_i\lvert h'_i-h_i\rvert$ (s06-04, s06-05, s06-06) | Thay đổi lớn nhất của một trang giữa hai vòng | Kể được |
| $h^t=N((LL^{\mathsf T})^th^0)$ và các ô của $LL^{\mathsf T}$ (s06-08) | Sau $t$ vòng, trung tâm = véc-tơ 1 nhân $t$ lần với $LL^{\mathsf T}$ rồi chuẩn hóa. Ô (1) = số đích chung của A, D; ô (2) = bậc ra của A; $LL^{\mathsf T}\mathbf 1=(6,3,1,4,0)$ khớp s06-01 | Kể được |
| $\mathbf 1=\sum\gamma_i\psi_i$ và các phần (1), (2), (3) (s06-09) | Phần của $\psi_i$ trong véc-tơ 1; phần giữ lại; phần co về 0 | Kể được nghĩa của từng phần. **Giả thiết làm phép tách đúng: không rút ra được từ trang chiếu (s06-09)** (xem 2c) |
| Hàng A, $\nu^2-5\nu+1=0$, $\lambda_1\approx4{,}791$, $\lambda_2=2$ (s06-09) | Thế $h_{\mathrm B}$, $h_{\mathrm D}$ vào hàng A | Gần đủ. **Hai biểu thức $h_{\mathrm B}$, $h_{\mathrm D}$ lấy từ hàng B và hàng D: trang không ghi. Vì sao $2$ là trị riêng lớn thứ hai (các trị riêng còn lại $1$, $0{,}209$, $0$ không được liệt kê): không rút ra được (s06-09)** |
| $(1,1,1,1)\mapsto(1,0,1,0)$ (s06-09) | — | **Không rút ra được từ trang chiếu (s06-09)** |
| $K(8n+2\ell)$; sai số nhân khoảng $\lambda_2/\lambda_1$ (s06-10) | $K$ vòng, mỗi vòng $8n+2\ell$ phép toán; mỗi vòng sai số co khoảng 0,41 lần (cột 2 → cột 3) | Kể được. **"Δ không cho cận": không rút ra được từ trang chiếu (s06-10)** |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Hiện trạng | Mức thực hiện |
|---|---|---|
| **Ưu tiên 1 (s06-02):** bỏ $\lim(a^t,h^t)$; thêm tính chất "nghiệm là véc-tơ riêng"; nêu hai nghiệm; chốt "HITS chọn nghiệm của trị riêng lớn nhất" | Đã bỏ $\lim$. Có đủ chuỗi $h=N(LN(L^{\mathsf T}h))=N(LL^{\mathsf T}h)\Rightarrow LL^{\mathsf T}h=\mu h$. Có hai nghiệm $\mu\approx4{,}791$ và $\mu=1$. Có dòng "Lặp từ $h=\mathbf 1$ lấy cặp có $\mu$ lớn nhất" | **Tốt.** Lỗi nặng nhất của bản trước đã hết. Còn thiếu: hình khoanh hai nghiệm trên đồ thị (trang toàn công thức, 6 dòng dày); nghĩa của $\mu$; kiểm nghiệm hai chiều |
| **Ưu tiên 2:** phụ đề s06-00 nhắc hai vai trò; câu chốt "giữ tỷ số" ở s06-01; dẫn chiếu vòng 1 của s01-11 | Phụ đề mới: "Trang danh mục dẫn đường tốt nhưng ít nội dung, nên mỗi trang cần hai điểm". Có câu "nên chỉ cần giữ tỷ số" | **Khá.** Còn thiếu lý do vì sao một điểm không đủ và dẫn chiếu tới s01-11. Chữ "tỷ số dừng dần" nghe gượng; nên viết "ổn định dần" |
| **Ưu tiên 3 (s06-03):** hình dùng A, D, B, C; ghi "$h_{\mathrm D}$ góp 2 lần"; thêm hàng "dịch chuyển" và lý do không chia theo bậc ra | Hình mới đúng như đề xuất: lượt uy tín xanh liền, lượt trung tâm xanh lục nét đứt, dải nền D → B, C → A, nhãn "đích chung". Bảng có thêm hàng dịch chuyển | **Tốt.** Hình này là điểm sáng của bản sửa. Còn thiếu lý do trong bảng; nhãn "$h_{\mathrm D}$ góp 2 lần" chưa nói góp vào đâu |
| **Ưu tiên 4a (s06-05):** mỗi đỉnh hai ô $a$, $h$ cố định | Chưa làm. A vẫn mang "1" và "3"; C mang "2", "1/2" và "h = 1/6"; hai ô "÷2", "÷3" vẫn lơ lửng | **Chưa** |
| **Ưu tiên 4b (s06-06):** nhãn theo đỉnh; lý do C–E; ký hiệu "uy tín nhất" khác nét đứt của E | Mỗi đỉnh có nhãn "h = …, a = …". "Uy tín nhất" là vòng chấm màu cam. Có nhãn "C → E: hệ số 1" và lời giải "C, E nhân 1, A nhân gần 4,8" | **Khá.** Nhưng nhãn trộn thời điểm: $h$ là $h^1$ còn $a$ là $a^2$, và C mang thêm ô "h = 1/29" ($h^2$). Kết quả là C có hai giá trị $h$ |
| **Ưu tiên 4c:** thêm $\Delta_0$ vào vòng 1 | Có ô "Δ₀ = 1 ở E" trong hình s06-05. Hàng đầu s06-06 chỉ còn $h^1$ | **Đạt.** Nhưng $\Delta_0$ nằm trong hình, còn $\Delta_1$ ở s06-06 nằm dưới bảng: hai trang không cùng cách trình bày |
| **Ưu tiên 4d:** một màu cho mỗi lượt trên mọi trang; nét đôi không mang hai nghĩa | s06-03 dùng xanh/xanh lục; s06-05, s06-06 dùng nâu đậm và nét đôi. Nét đôi vẫn nghĩa là "cột B" ở s06-01 và "lượt trung tâm" ở s06-05 | **Chưa** |
| **Ưu tiên 5 (s06-08, s06-09):** chứng minh Mệnh đề; giả thiết của Định lý; đổi nhãn (2); thay mẹo vết bằng phương trình hàng A; liệt kê trị riêng các khối; nối về s06-01 | Đã đổi nhãn "(2) phần giữ lại". Mẹo vết đã được thay bằng 4 dòng từ hàng A, có $\lambda_2=2$ cùng véc-tơ riêng. Ô của $LL^{\mathsf T}$ có hai chú thích | **Một nửa.** Mệnh đề vẫn chưa có chứng minh. Định lý vẫn thiếu giả thiết đối xứng, nửa xác định dương và $\gamma_1>0$. Không nêu khối C cho 1, khối E cho 0. Không nói $1/(\lambda_1-2)=0{,}358$ chính là tỷ số đã thấy ở s06-01 |
| **Ưu tiên 6 (s06-10):** số vòng tốt nhất, ví dụ, xấu nhất; diễn giải "Δ không cho cận"; nói rõ $n$, $\ell$ là của đồ thị con | Có "tốt nhất 1; năm trang: 7" và chú thích "λ₂ gần λ₁: chậm" | **Một phần.** Còn thiếu dòng xấu nhất. "Δ không cho cận" giữ nguyên. Chưa nói $n$, $\ell$ của đồ thị nào |
| **Ưu tiên 7 (s06-07):** thêm "tràn số" và "chia cho tổng" | Đã thêm cả hai | **Đạt.** Nhưng trang vẫn trống quá nửa. Chưa ghi chú mã giả khớp với (1), (2) |
| **Ưu tiên 8:** cải tiến rút gọn (HITS có dịch chuyển), gộp s06-08 với s06-09 để có chỗ | Không làm | **Chưa.** Đây vẫn là chỗ lệch trình tự lớn nhất |
| Nhỏ (s06-11): thêm hình đồ thị bốn trang | Đã thêm, đúng cạnh như s01-07, có ghi "khởi tạo h⁰ = 1" | **Đạt** |

---

## Điểm mạnh của bản sửa

- **Định nghĩa không còn sai về tính duy nhất (lec04-s06-02).** Sinh viên thấy ngay trên ví dụ rằng định nghĩa có hai nghiệm, và rằng phép lặp từ $\mathbf 1$ chọn nghiệm lớn. Câu hỏi ở s06-05 ("$h_{\mathrm C}$ qua các vòng") nhờ vậy có chỗ dựa lý thuyết.
- **Hình ý tưởng (lec04-s06-03) dùng đúng số của ví dụ.** Hình báo trước ô $(LL^{\mathsf T})_{\mathrm{AD}}=2$, nên chú thích "(1) đích chung của A, D" ở s06-08 trở thành lời nhắc lại chứ không phải điều mới.
- **Một bộ số đi suốt mạch:** $(6,3,1,4,0)\to(29,12,1,20,0)\to(139,53,1,98,0)$ xuất hiện ở s06-01, s06-05, s06-06 (dãy $1/6, 1/29, 1/139$) và s06-08 ($LL^{\mathsf T}\mathbf 1$). Tôi đã kiểm tra: hàng A của $LL^{\mathsf T}$ nhân với $(29,12,1,20,0)$ cho $87+12+40=139$. Các sai số trên biểu đồ s06-10 cũng đúng: 0,167 (C), 0,056 (B), 0,023 (B), và $0{,}023/0{,}056\approx0{,}41\approx2/4{,}791$.
- **$\lambda_1$ giờ tính được bằng tay (lec04-s06-09).** Bốn dòng từ hàng A thay cho mẹo vết khó hiểu.

---

## Lệch trình tự NT-DSFA-14

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | Có ở mạch 1 (s01-10, s01-11, s01-12); mạch 6 không nhắc lại ứng dụng, đúng quy tắc | Không lệch. Đầu vào ở s06-04 ("$G$ có ít nhất một liên kết") không khớp với đầu vào bài toán ở s01-10 ("các trang liên quan tới một truy vấn") |
| Tính chất của bài toán, có chứng minh | s06-02: nghiệm là véc-tơ riêng (chứng minh một dòng), có hai nghiệm | Đã đúng chỗ. Lệch nhẹ: số $h^*$ được dùng trước khi tính (tính ở s06-09) |
| Ý tưởng | s06-01 (giữ tỷ số) và s06-03 (hai lượt, chia cho max) | Lệch nhẹ: ý tưởng bị tách làm hai, s06-01 còn dùng $h$ trước định nghĩa |
| Mã giả, hàm con có tên và được gọi lại | s06-04: bốn hàm con | Đạt |
| Chạy tay ngay sau mã giả, hiện dần | s06-05, s06-06 | Đạt. Hình cuối s06-05 vẫn rối |
| Cài đặt, không có mã | s06-07, ba ý | Đạt, nhưng mỏng |
| Đánh giá: bất biến và cách giữ | s06-08 | **Lệch:** Mệnh đề không có chứng minh. Ý "kết thúc" chỉ ghi "lặp lũy thừa trên $LL^{\mathsf T}$", không nói khi dừng thì có gì |
| Đánh giá: thời gian, bộ nhớ | s06-10 | Đạt |
| Đánh giá: tốt nhất, xấu nhất, trung bình | Có tốt nhất 1, ví dụ 7 | **Lệch:** thiếu xấu nhất (không có cận theo $n$, tùy $\lambda_2/\lambda_1$; $\lambda_1$ kép thì kết quả tùy $h^0$) |
| Cải tiến, vòng rút gọn | Không có | **Lệch:** trường hợp biên ở s06-09 nêu đúng vấn đề cần cải tiến rồi bỏ lửng |
| Bài tập cuối mạch | s06-11 | Đạt |

---

## Vấn đề còn lại và đề xuất (theo mức ưu tiên)

### Ưu tiên 1: lấp các lỗ chứng minh ở tính đúng và giới hạn (lec04-s06-08, s06-09)

- **lec04-s06-08, Mệnh đề:** thêm một dòng chứng minh.
  > Luôn có trang $i$ có liên kết ra với $h_i>0$. Lúc đầu $h^0=\mathbf 1$ và $\ell\ge1$. Nếu $i\to j$ và $h_i>0$ thì $a_j\ge h_i>0$, rồi $h'_i\ge a_j>0$.
- **lec04-s06-08, ý "kết thúc":** viết lại thành "dừng ở vòng $t$: trả $h^t=N((LL^{\mathsf T})^t\mathbf 1)$, tức $t$ bước lặp lũy thừa; hội tụ ở trang sau".
- **lec04-s06-09, Định lý:** thêm một dòng giả thiết ngay dưới.
  > $LL^{\mathsf T}$ đối xứng nên các $\psi_i$ trực chuẩn và tách được $\mathbf 1$. Có $h^{\mathsf T}LL^{\mathsf T}h=\lVert L^{\mathsf T}h\rVert^2\ge0$ nên mọi $\lambda_i\ge0$, do đó (3) co về 0. $\gamma_1=\langle\mathbf 1,\psi_1\rangle>0$ vì $\psi_1\ge0$, $\psi_1\ne0$.
- **lec04-s06-09, khối trị riêng:**
  - Ghi "hàng B, D cho $h_{\mathrm B}$, $h_{\mathrm D}$; thế vào hàng A".
  - Thêm dòng liệt kê: "trị riêng: khối A, B, D cho $4{,}791;\ 2;\ 0{,}209$; khối C cho 1; khối E cho 0". Có dòng này thì sinh viên mới thấy vì sao $\lambda_2=2$.
  - Thêm dòng nối về s06-01: "$h_{\mathrm B}/h_{\mathrm A}=1/(\lambda_1-2)=0{,}358$, $h_{\mathrm D}/h_{\mathrm A}=2/(\lambda_1-2)=0{,}717$: đúng hai tỷ số ở lec04-s06-01". Đây là mối nối ví dụ–toán đắt giá nhất của mạch, số liệu đã có sẵn nhưng chưa được nói ra.
- **Thống nhất ký hiệu (lec04-s06-02, s06-04, s06-09):**
  - Ở s06-02 đổi $\mu$ thành $\lambda$, vì $\mu$ đã là biến của CHUẨN-HÓA-MAX ở s06-04.
  - Giữ $\nu$ cho ẩn của phương trình ở s06-09.
  - Thêm một nhận xét trực quan ở cuối s06-06: "tích hai số chia của một vòng: $2\cdot3=6$; $\tfrac53\cdot\tfrac{29}{10}=\tfrac{29}6\approx4{,}83$; dần về $\lambda_1\approx4{,}791$". Lý do: ở điểm dừng, $L^{\mathsf T}h=\mu_a a$ và $La=\mu_h h$, nên $LL^{\mathsf T}h=\mu_a\mu_h h$. Sinh viên sẽ thấy trị riêng "mọc" ra từ chính bảng chạy tay.

### Ưu tiên 2: thêm cải tiến rút gọn, dùng trường hợp biên làm điểm xuất phát (trang mới, xem ngân sách)

Tiêu đề: *Cải tiến: thêm dịch chuyển để giới hạn không tùy $h^0$*.

- **Vấn đề:** chuyển trường hợp biên từ s06-09 sang đây và giải thích rõ.
  - Đồ thị A→B, C→D có $LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$.
  - B, D không trỏ đi đâu nên trung tâm bằng 0.
  - A và C mỗi vòng chỉ nhân 1, nên giữ nguyên tỷ số ban đầu.
  - Ghi rõ "$h^0\mapsto$ giới hạn".
- **Ý tưởng:** đưa lại hàng "dịch chuyển" mà bảng s06-03 ghi "không".
  - Cộng $\varepsilon$ vào mọi ô của $L$. Khi đó mọi ô của $L_\varepsilon L_\varepsilon^{\mathsf T}$ đều dương, nên $\lambda_1$ đơn.
  - Đây là tinh thần "randomized HITS" của Ng, Zheng, Jordan (2001).
- **Mã giả rút gọn:**
  - LƯỢT-UY-TÍN-ε(G, h, ε): a ← LƯỢT-UY-TÍN(G, h); S ← Σᵢ hᵢ; aⱼ ← aⱼ + εS với mọi j.
  - LƯỢT-TRUNG-TÂM-ε làm tương tự.
  - HITS-ε là HITS với hai lời gọi được thay.
- **Số liệu** (tôi đã kiểm tra với $\varepsilon=0{,}1$):
  - $\lambda_1\approx1{,}534$, $\lambda_2=1$.
  - Cả $(1,1,1,1)$ và $(1,1,\tfrac12,1)$ đều về $h^*\approx(1;\,0{,}193;\,1;\,0{,}193)$, với $0{,}193$ là nghiệm của $x^2+5x-1=0$.
- **Hình:** hai cột "không $\varepsilon$" và "$\varepsilon=0{,}1$". Mỗi cột có hai thanh ứng với hai khởi tạo. Cột trái cho hai kết quả khác nhau, cột phải cho cùng một kết quả.
- **Chi phí:** mỗi lượt thêm $2n$, nên một vòng là $12n+2\ell$; bộ nhớ vẫn $24n$ byte. Cái giá: thứ hạng bị kéo nhẹ về đều.

### Ưu tiên 3: dọn hình chạy tay và thống nhất ký hiệu hình (lec04-s06-01, s06-05, s06-06)

- **lec04-s06-05:** mỗi đỉnh có hai ô cố định: ô $a$ dưới đỉnh, ô $h$ trên đỉnh.
  - Mỗi lượt bấm cập nhật số trong ô và gạch số cũ, ví dụ "a: 2 → 1".
  - Bỏ hai ô "÷2", "÷3" lơ lửng; phép chia đã có trong bảng.
  - Đưa $\Delta_0=1$ (ở E) vào thành hàng thứ 5 của bảng, cùng kiểu với s06-06.
- **lec04-s06-06:** nhãn ghi rõ thời điểm.
  - Viết "$h^1=1/6\to h^2=1/29$" tại C, thay cho hai ô $h$ rời nhau.
  - Viết $a^2$ thay cho $a$.
  - Hai nhãn "+1" trên cạnh A→B (một của lượt uy tín, một của lượt trung tâm) phải có màu khác nhau.
- **Màu của hai lượt:** dùng đúng bảng màu của s06-03 trên mọi trang: lượt uy tín xanh liền, lượt trung tâm xanh lục nét đứt.
  - Bỏ nét đôi cho "cột B" ở s06-01; dùng nền tô như ô bảng.
  - Bỏ màu nâu của lượt uy tín ở s06-05, s06-06.
- **lec04-s06-06, công thức $\Delta_1$:** chỉ số $i$ dưới "max" đè lên số 23 của phân số. Viết $\max_i$ trên cùng dòng hoặc đổi sang $\tfrac{23}{174}$ cỡ nhỏ.
- **lec04-s06-06, lời giải:** đổi "C, E nhân 1" (dễ hiểu thành "E cũng nhân 1") thành: "C chỉ trỏ E, E chỉ được C trỏ: $h_{\mathrm C}$ không chia luôn bằng 1, còn $h_{\mathrm A}$ = 6, 29, 139, nên $h_{\mathrm C}$ = 1/6, 1/29, 1/139, mỗi vòng nhân khoảng $1/4{,}8\approx0{,}21$".
- **lec04-s06-01:**
  - Đổi "$h$:" thành "trung tâm không chia, lặp như vòng 1 (lec04-s01-11):".
  - Thêm một dòng dưới hình: "hàng $i$: đích của $i$, dùng cho lượt trung tâm; cột $j$: nguồn của $j$, dùng cho lượt uy tín".

### Ưu tiên 4: cho định nghĩa một hình và một lý do (lec04-s06-02, s06-03)

- **lec04-s06-02:** trang đang có 6 dòng công thức liền nhau.
  - Chuyển $N(cz)=N(z)$ lên cùng dòng với $N(z)$ để lấy chỗ.
  - Thêm một hình nhỏ: đồ thị năm trang, cụm A, B, D tô một màu với nhãn "$\lambda\approx4{,}79$: nuôi nhau mạnh", cặp C→E tô màu khác với nhãn "$\lambda=1$".
  - Đổi "Trực quan" thành câu có lý do: "cụm nuôi nhau mạnh hơn sẽ lấn át sau nhiều vòng, nên lặp từ $\mathbf 1$ lấy cặp có $\lambda$ lớn nhất (Định lý 04.28)".
  - Ghi "$\lambda=\max_i(LL^{\mathsf T}h)_i$" cạnh dấu ⟹.
- **lec04-s06-03:**
  - Hàng "qua cạnh": thêm "không chia: trung tâm trỏ tới nhiều trang tốt thì phải tốt hơn".
  - Hàng "dịch chuyển: không" gắn thêm "→ trường hợp biên, cải tiến".
  - Nhãn "$h_{\mathrm D}$ góp 2 lần" đổi thành "$h_{\mathrm D}$ góp vào $h_{\mathrm A}$ 2 lần".

### Ưu tiên 5: chi phí và cài đặt (lec04-s06-10, s06-07, s06-04)

- **lec04-s06-10:**
  - Thêm hàng "xấu nhất: không có cận theo $n$; số vòng $\approx\ln(1/\tau)/\ln(\lambda_1/\lambda_2)$; $\lambda_1=\lambda_2$ thì kết quả tùy $h^0$".
  - Thay "Δ không cho cận" bằng: "khác PageRank ($\frac{\beta}{1-\beta}\Delta_t$, lec04-s02-08): hệ số co $\lambda_2/\lambda_1$ không biết trước, nên Δ nhỏ chưa chắc sai số nhỏ".
  - Thêm nhãn trang mang sai số trên từng cột: C, B, B.
- **lec04-s06-04 và s06-10:** sửa đầu vào thành "$G$: đồ thị các trang liên quan tới truy vấn (lec04-s01-10), có ít nhất một liên kết". Khi đó $n$, $\ell$ ở s06-10 là cỡ của đồ thị con, nên HITS chạy được ngay lúc hỏi.
- **lec04-s06-07:** điền chỗ trống bằng hai ý.
  - "Giữ $h$ cũ đến khi tính xong Δ."
  - "$a$ trả về tính từ $h$ cũ; nếu cần cặp khớp, tính thêm một lượt uy tín."
  - Có thể bỏ căn giữa theo chiều dọc để trang không hụt nửa trên.
- **lec04-s06-04:** chú thích hai hàm con: LƯỢT-UY-TÍN = $L^{\mathsf T}h$ (ô 1), LƯỢT-TRUNG-TÂM = $La$ (ô 2) của s06-02.

### Nhỏ

- **lec04-s06-00:** phụ đề thêm vế "…; trung tâm tốt trỏ tới uy tín tốt, và ngược lại".
- **lec04-s06-01:** đổi "tỷ số dừng dần" thành "tỷ số ổn định dần".

---

## Ngân sách trang (NT-DSFA-16, trần 72)

Đếm theo `cac-mach-khac.md`: mạch 1–7 hiện có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang, đúng bằng trần** (mạch 8 là bài tập trên lớp). Vì vậy trang cải tiến chỉ có thể thêm khi gộp hai trang của mạch 6. Kế hoạch giữ 12 trang:

| Mới | Nội dung | Nguồn |
|---|---|---|
| s06-00 … s06-07 | Như hiện tại, sửa theo ưu tiên 3–5 | sửa |
| s06-08 | **Tính đúng và giới hạn** | **gộp lec04-s06-08 với s06-09** (chi tiết bên dưới) |
| s06-09 | Chi phí, thêm dòng xấu nhất | lec04-s06-10, sửa |
| s06-10 | **Cải tiến: HITS có dịch chuyển** (có trường hợp biên) | **mới, dùng chỗ trống do gộp lec04-s06-08 với s06-09** |
| s06-11 | Bài tập | giữ |

Bố cục trang gộp s06-08:

- **Cột trái:** Mệnh đề với chứng minh một dòng; bất biến (ba ý).
- **Cột phải:**
  - $LL^{\mathsf T}$ thu gọn thành khối A, B, D $\begin{pmatrix}3&1&2\\1&2&0\\2&0&2\end{pmatrix}$ kèm "C: 1, E: 0", giữ hai chú thích (1), (2);
  - dòng $LL^{\mathsf T}\mathbf 1=(6,3,1,4,0)$;
  - hai dòng $\nu$ và danh sách trị riêng.
- **Đáy trang:** Định lý 04.28 và dòng tách $\mathbf 1=\sum\gamma_i\psi_i$, có dòng giả thiết.
- **Bỏ** dòng $(LL^{\mathsf T})^2\mathbf 1=(29,12,1,20,0)$ vì đã có ở s06-01.

Nếu trang gộp quá dày, có hai cách:

1. Chuyển dòng nối tỷ số $1/(\lambda_1-2)=0{,}358$ thành một câu ở s06-01 ("giới hạn 0,358 sẽ tính được ở trang tính đúng").
2. Chuyển việc giải $\nu$ trên đồ thị năm trang thành mẫu cho câu (b) của bài tập s06-11.

Không nên lấy chỗ bằng cách bỏ s06-07: bước cài đặt là bắt buộc trong trình tự.

---

## Chấm điểm

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ chỉ từ mặt trang. Còn thiếu: lý do một điểm không đủ, đồ thị đầu vào, nghĩa của $\mu$, giả thiết của Định lý, lý do $\lambda_2=2$, trường hợp biên và "Δ không cho cận". Vì vậy ba tiêu chí có điều kiện đều dưới 9. So với bản trước, bản sửa tiến rõ ở định nghĩa (s06-02), hình ý tưởng (s06-03), lời giải chạy tay (s06-06) và cách tính $\lambda_1$ (s06-09). Còn thiếu cải tiến, chứng minh Mệnh đề, và hình s06-05 vẫn rối.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

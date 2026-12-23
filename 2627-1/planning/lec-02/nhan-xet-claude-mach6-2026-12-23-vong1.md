# Nhận xét của Claude CLI (thay Codex): mạch 6 "Nhân hai ma trận theo ô", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 7 trang (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 6,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhân hai ma trận theo ô" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/6

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 6 — Nhân hai ma trận theo ô (lec02-s06-00 … lec02-s06-06)

Tôi đọc 7 ảnh trong `trang/`, đối chiếu công thức trong `mach.md` và dùng `cac-mach-khac.md` để biết sinh viên đã học gì ở các mạch trước. Ảnh lec02-s06-03 chỉ chụp lớp cuối (chạy Reduce), nên các lớp Map và nhóm tôi đọc theo mô tả hình trong `mach.md`.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Bài toán là nhân hai ma trận vuông A, B cấp N bằng MapReduce. Ở mạch 4, mỗi bản ghi chỉ góp vào một ô y_i. Ở đây mỗi phần tử a_ij góp vào N ô của tích. Vì vậy phải chọn khóa là ô (i,k) và gửi mỗi phần tử tới N ô. Phần này đi theo thứ tự: nhận xét "mỗi phần tử góp vào N ô", rồi mã giả một công việc, chạy tay 2×2, tính đúng, và cuối cùng là chi phí qua hai đại lượng mới ρ, q, kết thúc bằng C = 2N² + 2N³.

- **Không rút ra được từ trang chiếu (lec02-s06-00, lec02-s06-01):** vì sao không làm như mạch 4, tức là cho Map đọc cả B vào bộ nhớ rồi tự nhân a_ij·b_jk. Trang chỉ nói "a_ij, b_jk ở hai bản ghi, chỉ gặp ở Reduce" (lec02-s06-02), và câu này nằm sau mã giả. Trong mạch 6 không có chữ nào nói B không vừa bộ nhớ. Thông tin này chỉ có ở bảng lec02-s01-11 của mạch 1.
- **Không rút ra được từ trang chiếu (lec02-s06-05):** đo ρ và q để làm gì. Trang định nghĩa hai đại lượng nhưng không nói vì sao cần chúng. Lý do (đổi q lấy ρ) chỉ xuất hiện ở mạch 7.

### 2. Thuật toán: nhân hai ma trận bằng một công việc (nhân theo ô)

- **Ý tưởng trong một câu:** mỗi ô (i,k) của tích có một reducer riêng. Mọi phần tử của hàng i của A và cột k của B được gửi tới reducer đó.
- **Kể bằng lời từng bước:**
  1. Map đọc một bản ghi. Nếu nó là phần tử của A ở hàng i, cột j, Map phát N bản sao tới các ô (i,1), …, (i,N). Mỗi bản sao kèm nhãn "A" và chỉ số j.
  2. Nếu bản ghi là phần tử của B ở hàng j, cột k, Map phát N bản sao tới các ô (1,k), …, (N,k), kèm nhãn "B" và j.
  3. Hệ thống gom các bản sao theo ô.
  4. Reducer của ô (i,k) nhận 2N giá trị theo thứ tự lộn xộn. Nó nhờ nhãn để xếp chúng vào hai dãy a′, b′ theo j, nhân từng cặp cùng j rồi cộng lại.
- **Vì sao giải được vấn đề:** ô (i,k) chỉ cần đúng hàng i của A và cột k của B. Map gửi mỗi a_ij tới mọi ô của hàng i và mỗi b_jk tới mọi ô của cột k, nên reducer nhận đủ, không thiếu, không thừa.
- **Khác nhân theo hàng (mạch 4) ở đâu:**
  - Map không nhân, chỉ chép giá trị.
  - Mỗi bản ghi phát N cặp thay vì 1.
  - Khóa là một cặp chỉ số.
  - Không có Combine.
- **Không rút ra được từ trang chiếu (lec02-s06-02):**
  - Vì sao "không Combine". Mạch 3 đã dạy rằng Combine dùng được khi Reduce có dạng φ(⊕L), nhưng trang không chỉ ra Reduce ở đây không có dạng ấy.
  - Với ma trận thưa, nếu cả hàng i của A lẫn cột k của B đều rỗng thì ô (i,k) không có reducer, và không có bước "điền ô vắng" như mạch 4. Trong khi đó đầu ra hứa đủ "N² ô".

### 3. Các công thức chính

- **(AB)_ik = Σ_j a_ij·b_jk** (lec02-s06-01). Ô (i,k) cộng N tích; tích thứ j lấy phần tử j của hàng i của A nhân phần tử j của cột k của B. Từ đây thấy ngay a_ij xuất hiện ở mọi ô của hàng i. Kể lại được.
- **"Mỗi ô nhận 4 = 2N giá trị; mỗi phần tử ở 2 = N ô"** (lec02-s06-03, bấm 5). Đây là con số đếm trên hình chạy tay. Kể lại được, nhưng trang không nối hai số này với tên q, ρ ở trang sau.
- **Thời gian: N³ phép nhân trên N² reducer; tốt nhất bằng xấu nhất** (lec02-s06-04). Có N² reducer, mỗi reducer làm N phép nhân.
  - **Không rút ra được từ trang chiếu:** "thời gian" ở đây là tổng công hay là thời gian pha T_P đã dạy ở lec02-s02-09; và vì sao tốt nhất bằng xấu nhất.
- **H = ρ·|𝓘|** (lec02-s06-05). H là số cặp gửi qua mạng, bằng số bản sao mỗi bản ghi (ρ) nhân số bản ghi đầu vào.
  - **Không rút ra được từ trang chiếu:** 𝓘 là gì. Ký hiệu chưa được định nghĩa ở đâu; sinh viên phải đoán là tập bản ghi đầu vào.
- **q = 2N** (cột q trong bảng lec02-s06-05). Đây là số giá trị nhiều nhất một reducer phải giữ. Kể lại được.
- **"Trực quan: mỗi giá trị qua mạng dùng cho 1 phép nhân"** (lec02-s06-05). Sinh viên phải tự làm phép tính 2N³ bản sao chia cho N³ phép nhân, mỗi phép cần 2 thừa số. Phép tính này không có trên trang.
- **C = I + H = 2N² + 2N³; H gấp N lần I** (lec02-s06-06). Đọc vào 2N² bản ghi, gửi đi 2N³ cặp. Kể lại được.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 là thuật toán đầu tiên của bài toán 3; mạch 7 là cải tiến. Vì vậy mạch 6 phải đi đủ vòng.

| Bước | Trang hiện tại | Nhận xét |
|---|---|---|
| Bài toán | lec02-s01-10 (mạch 1); lec02-s06-02 có đầu vào/đầu ra | Đạt |
| Ví dụ | lec02-s06-01 | Lặp gần nguyên lời giải lec02-s01-10 (b₂₁ = 7 tới (1,1), (2,1)), thêm rất ít thông tin |
| Ứng dụng | lec02-s01-11 (MLlib), một lần ở mạch 1 | Đạt; không cần thêm |
| Tính chất (có chứng minh) | lec02-s06-01: "a_ij có ở N ô hàng i" | Đạt một nửa. Thiếu tính chất quyết định: tích a_ij·b_jk cần hai bản ghi, B không vừa bộ nhớ nên Map không nhân được |
| Ý tưởng | Một dòng "Khóa là ô (i,k)" ở lec02-s06-01; lý do "chỉ gặp ở Reduce" ở lec02-s06-02 | **Lệch:** một phần ý tưởng nằm sau mã giả. Không có hình cho ý tưởng. Không so sánh với khóa khác (j, (i,j)) như lec02-s04-01 đã làm |
| Mã giả | lec02-s06-02 | Đủ hàm con có tên, gọi lại CÔNG-VIỆC-MAPREDUCE. Thiếu bước điền ô vắng hoặc giả thiết "ma trận đặc" |
| Chạy tay ngay sau mã giả | lec02-s06-03, 4 lớp, có ghi dòng mã giả | Đạt về vị trí và cách hiện dần |
| Cài đặt | Hai dòng "Lưu ý" ở lec02-s06-02 | **Lệch:** đặt trước ví dụ và không có trang riêng. Thiếu các điểm: Map cần biết N; ma trận thưa và ô vắng; vì sao không Combine; tải đều giữa các reducer |
| Đánh giá: bất biến và cách giữ | lec02-s06-04 | Có bất biến, nhưng phần "cách giữ" chỉ ba dòng chữ. Không dùng dạng bảng Bước \| Dùng \| Bất biến như lec02-s02-07 và lec02-s04-05 |
| Đánh giá: thời gian | lec02-s06-04 | Chỉ có tổng số phép nhân. Không có thời gian pha, không tính phép cộng. "Tốt nhất bằng xấu nhất" không có lý do; trường hợp trung bình không được nêu |
| Đánh giá: bộ nhớ | lec02-s06-05 (q = 2N) | Có q của reducer; thiếu bộ nhớ của Map |
| Cải tiến | Mạch 7 | Hợp lệ vì cải tiến có mạch riêng. Nhưng lec02-s06-05 thiếu một câu nối kiểu "q = 2000 còn dư bộ nhớ", nên chưa thấy vì sao phải cải tiến |
| Bài tập cuối mạch | lec02-s06-06 | Đúng vị trí. Nhưng quá dễ (chỉ cộng hai cột đã có ở trang trước), lời giải hiện ngay, và không ghi số bài 02.4 dù lec02-s08-06 có liệt kê |

**Các lệch khác:**
- **Hai tên cho cùng một thuật toán.** Tiêu đề mạch và lec02-s06-06 gọi là "nhân theo ô"; lec02-s06-02/04/06 gọi là "nhân bằng một công việc". Sang mạch 7, "một công việc" lại chỉ cả họ thuật toán: cận dưới "cho một công việc" (lec02-s07-04) và nhóm hàng–cột cũng chỉ là một công việc. Sinh viên sẽ lẫn hai nghĩa.
- **Bố cục "vẽ phẳng" chưa được giới thiệu.** Mạch 7 dùng bố cục A bên trái, B phía trên, AB ở giữa (lec02-s07-01, s07-04, s07-05), nhưng mạch 6 chưa từng giới thiệu nó. Đây chính là chỗ nên dựng bố cục này.

---

## Vấn đề theo trang

- **lec02-s06-00:** Câu dẫn nêu hệ quả ("góp vào N ô") nhưng không nêu nguyên nhân (B không vừa bộ nhớ nên Map không nhân được).
- **lec02-s06-01:**
  - Toàn trang là phương trình. Hai số đóng khung 2 và 7 cùng một kiểu khung, nên không thấy được "2 đi dọc hàng, 7 đi dọc cột".
  - Thiếu ô (AB)₂₂, nên lưới tích không hiện đủ.
  - Câu hỏi "Map phát mấy cặp" được trả lời ở tận lec02-s06-03.
- **lec02-s06-02:**
  - Đầu vào X không ghi dạng cặp (khóa, bản ghi), trong khi mạch 4 có ghi.
  - Map dùng N như biến toàn cục.
  - Chú thích "ma trận thưa" xuất hiện nhưng các công thức chi phí lại giả thiết ma trận đặc.
  - Chỉ số dưới Unicode hiển thị rời trong khung mã ("a ᵢ ⱼ"), khó đọc.
- **lec02-s06-03:**
  - Ở reducer (1,1) và (1,2), các bộ của A là (A,1,1) và (A,2,2): chỉ số j trùng với giá trị (a₁₁ = 1, a₁₂ = 2), nên sinh viên không biết trường nào là j.
  - Danh sách L được cố ý xáo thứ tự nhưng không có nhãn giải thích.
  - Dòng bấm 5 ("4 = 2N", "2 = N") chưa gắn tên q, ρ.
- **lec02-s06-04:** Hơn nửa trang để trống, không có hình. "Tốt nhất bằng xấu nhất" không có lý do. Không nhắc đến chuyện không lệch tải, trong khi đây là điểm đối lập đáng giá với lệch tải ở lec02-s02-10.
- **lec02-s06-05:**
  - 𝓘 chưa định nghĩa.
  - Định nghĩa q "số giá trị lớn nhất nhận vào bộ nhớ" dễ hiểu nhầm thành "giá trị lớn nhất". Nên viết: số giá trị nhiều nhất một reducer nhận.
  - Dòng cấp 1000 chưa cho thấy cái giá thật: H gấp 1000 lần đầu vào, trong khi q = 2000 số, bộ nhớ còn dư rất nhiều.
- **lec02-s06-06:** Phép tính là cộng 8 + 16 đã có sẵn ở bảng trang trước. Lời giải hiện ngay cùng câu hỏi.

---

## Đề xuất: giữ nguyên 7 trang

Cách đếm của tôi: mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng trần NT-DSFA-16**. Vì vậy mọi đề xuất dưới đây chỉ đổi nội dung hoặc gộp trang, không làm tăng tổng số trang.

| Trang | Hiện tại | Đề xuất |
|---|---|---|
| lec02-s06-00 | Tiêu đề | Giữ; sửa câu dẫn |
| lec02-s06-01 | Lặp ví dụ lec02-s01-10 | **Thay nội dung:** tính chất và ý tưởng, có hình vẽ phẳng |
| lec02-s06-02 | Mã giả | Giữ; sửa nhỏ |
| lec02-s06-03 | Chạy tay | Giữ; sửa nhãn, nhận câu hỏi chuyển từ s06-01 |
| lec02-s06-04 | Tính đúng | **Thay bằng Cài đặt.** Phần tính đúng chuyển xuống s06-05 |
| lec02-s06-05 | Chi phí | **Gộp tính đúng (s06-04 cũ) + chi phí + C (s06-06 cũ)** thành trang Đánh giá |
| lec02-s06-06 | Bài tập C | **Thay bằng bài tập mới.** Kết quả C cũ thành câu (a) và cột C ở s06-05 |

### lec02-s06-00 — sửa câu dẫn

> "Nhân theo hàng: Map tự nhân a_ij·v_j vì v nằm trong bộ nhớ. Với hai ma trận, B không vừa bộ nhớ: a_ij và b_jk chỉ gặp nhau ở Reduce, và mỗi phần tử phải tới N ô."

Đổi tên thuật toán thống nhất thành **NHÂN-THEO-Ô** (ở lec02-s06-02, s06-04, s06-06). Cụm "một công việc" chỉ dùng cho cả họ thuật toán ở mạch 7.

### lec02-s06-01 — "Ý tưởng: khóa là ô, mỗi phần tử tới N ô"

Hình vẽ phẳng, N = 2, hiện dần:

- **Bố cục nền:**
  - B (5 6 / 7 8) đặt phía trên; A (1 2 / 3 4) đặt bên trái.
  - Ở giữa là lưới AB 2×2 còn trống, mỗi ô ghi nhỏ "reducer (i,k)".
  - Chỉ số hàng 1–2 đặt cạnh A, chỉ số cột 1–2 đặt trên B.
- **Bấm 1:** a₁₂ = 2 tô màu cam. Hai mũi tên ngang chạy tới ô (1,1) và (1,2), nhãn "dọc hàng 1: N = 2 bản sao".
- **Bấm 2:** b₂₁ = 7 tô màu lam. Hai mũi tên dọc chạy tới ô (1,1) và (2,1), nhãn "dọc cột 1: N = 2 bản sao".
- **Bấm 3:** tô nhạt dải hàng 1 của A và dải cột 1 của B thành hình chữ thập; ô (1,1) nằm ở giao điểm. Trong ô ghi "1·5 + 2·7 = 19", nhãn "chỉ ở đây 2 và 7 gặp nhau".
- **Bấm 4:** câu hỏi theo mẫu lec02-s04-01: *"Khóa nào để một reducer tính trọn (AB)₁₁? (A) j (B) (i,k) (C) (i,j)"*.
- **Bấm 5:** lời giải (B). Thêm hai dòng giải thích: "khóa j gom được mọi tích a_ij·b_jk của j, nhưng mỗi ô còn phải cộng qua j, tức cần công việc thứ hai (mạch 7)" và "khóa (i,j) không ghép được gì".

Chữ dưới hình, gồm tính chất kèm chứng minh một dòng và lý do của ý tưởng (chuyển từ lec02-s06-02 lên):

> "a_ij là thừa số trong số hạng j của (AB)_ik với mọi k, nên ô (i,k) cần trọn hàng i của A và cột k của B. Map không nhân được vì a_ij, b_jk ở hai bản ghi và B không vừa bộ nhớ."

Tô màu như vậy sẽ được mạch 7 dùng lại ngay (lec02-s07-01 chỉ cần gom các ô thành khối). Phần ví dụ lặp lại lec02-s01-10 được bỏ.

### lec02-s06-02 — mã giả

- Ghi rõ X là dãy cặp (khóa, (A, i, j, a_ij)) hoặc (khóa, (B, j, k, b_jk)), và Map nhận N.
- Thêm một trong hai:
  - dòng "điền ô vắng bằng 0" sau khi gọi công việc, giống NHÂN-MA-TRẬN-VÉC-TƠ ở mạch 4;
  - hoặc giả thiết "A, B đặc: mỗi ma trận N² bản ghi" trên dòng Đầu vào.
- Bỏ dòng "a_ij, b_jk ở hai bản ghi, chỉ gặp ở Reduce" (đã chuyển lên s06-01).
- Giữ "Lưu ý: giá trị mang tên ma trận và j", vì dòng này gắn trực tiếp với dòng 1–2 của REDUCE.

### lec02-s06-03 — chạy tay

- Đưa câu hỏi "N = 2: Map phát mấy cặp?" lên đầu trang (cùng mẫu với lec02-s05-03). Lời giải vẫn hiện ở lớp Map, nơi có nhãn 16 cặp.
- Viết bộ giá trị là **(A, j=1, 1)** hoặc tô chỉ số j bằng màu khác. Nếu không, (A,1,1) và (A,2,2) không phân biệt được j với giá trị.
- Lớp Map dùng chính bố cục vẽ phẳng của s06-01: 8 phần tử, mỗi phần tử 2 mũi tên.
- Lớp nhóm thêm nhãn "thứ tự đến tùy ý: (B,2,7) tới trước (A,1,1)", trỏ về dòng Lưu ý ở s06-02.
- Dòng bấm 5 đổi thành: "Mỗi ô nhận 4 = 2N giá trị (**q**); mỗi phần tử tới 2 = N ô (**ρ**); 8 × 2 = 16 = **H**". Như vậy ví dụ nối thẳng với ký hiệu ở trang đánh giá.

### lec02-s06-04 — "Cài đặt: điểm cần lưu ý" (trang mới, không có mã)

Bốn dòng:

1. **Thông tin Map cần:** N là tham số cấu hình, mọi tác vụ Map đều phải biết. Bộ nhớ của Map là O(1).
2. **Ma trận thưa:** chỉ phát bản ghi khác 0; H = N·(số phần tử khác 0). Ô mà cả hàng i và cột k đều rỗng thì không có reducer, phải điền 0.
3. **Không Combine:** Reduce phải ghép cặp theo j trước khi cộng, nên không có dạng φ(⊕L) ở lec02-s03-04. Hai giá trị cùng khóa trong một tác vụ Map là a_ij và a_ij′, không gộp được.
4. **Phân phối:** có N² khóa, mỗi khóa đúng 2N giá trị. Băm theo cả cặp (i,k) cho tải đều, không lệch tải như từ phổ biến ở lec02-s02-10. Reducer giữ a′, b′ dưới dạng bảng j ↦ giá trị (như bảng j ↦ v_j ở lec02-s04-03).

### lec02-s06-05 — "Đánh giá: tính đúng, thời gian, chi phí"

Gộp s06-04 cũ, s06-05 cũ và phần C của s06-06 cũ. Trang chia hai cột, hiện dần.

**Bấm 1 — cột trái, bảng bất biến** cùng mẫu lec02-s02-07:

| Bước | Dùng | Bất biến | Ví dụ ô (1,1) |
|---|---|---|---|
| Map | dòng 2, 4: k và i chạy 1..N | a_ij có ở mọi ô (i,·); b_jk có ở mọi ô (·,k) | 2 tới (1,1), (1,2) |
| Phân phối | h là hàm | L_(i,k) đủ hàng i, cột k, không thừa, ở một reducer | L có 4 giá trị |
| Reduce dòng 1–2 | nhãn (A/B, j) | a′_j = a_ij, b′_j = b_jk với mọi thứ tự đến | a′ = (1,2), b′ = (5,7) |
| Reduce dòng 3 | Bổ đề lec02-s02-01 | ra (AB)_ik | 5 + 14 = 19 |

**Bấm 2 — thời gian**, theo mô hình lec02-s02-09:
- Pha Map: 2N³/m lần phát mỗi tác vụ.
- Pha Reduce: mỗi reducer N phép nhân và N − 1 phép cộng.
- Với ma trận đặc, số phép tính không phụ thuộc giá trị phần tử, nên tốt nhất, xấu nhất và trung bình như nhau. Với ma trận thưa, số phép tính tỷ lệ với số phần tử khác 0.

**Bấm 3 — cột phải, chi phí:**
- Định nghĩa: "𝓘: tập bản ghi đầu vào"; ρ = H/|𝓘|; q = số giá trị nhiều nhất một reducer nhận.
- Bảng hiện có thêm cột C:

| | ρ | q | I | H | C |
|---|---|---|---|---|---|
| cấp 2 | 2 | 4 | 8 | 16 | 24 |
| cấp 1000 | 1000 | 2000 | 2·10⁶ | 2·10⁹ | ≈ 2·10⁹ |

- Hình nhỏ: hai thanh trên trục log, I = 2·10⁶ và H = 2·10⁹, nhãn "×N = ×1000". Bên cạnh là hộp bộ nhớ reducer: q = 2000 số chiếm một góc rất nhỏ, nhãn "bộ nhớ còn dư: mạch 7 đổi q lấy ρ".

**Trực quan:** ghi đủ phép tính "2N³ bản sao ÷ (N³ phép nhân × 2 thừa số) = 1: mỗi giá trị gửi đi dùng cho đúng 1 phép nhân".

### lec02-s06-06 — "Bài tập 02.4: nhân theo ô cho ma trận chữ nhật"

**Câu hỏi:** A cỡ N₁×N₂, B cỡ N₂×N₃.
- (a) Sửa MAP-NHÂN-BẢN; tính ρ của bản ghi A và của bản ghi B, q, H, C. Kiểm lại với N₁ = N₂ = N₃ = N.
- (b) Với N₃ = 1 (B là véc-tơ v), so H với nhân theo hàng ở mạch 4.

**Lời giải** (hiện sau một lần bấm):
- (a) Bản ghi A phát N₃ cặp, bản ghi B phát N₁ cặp; q = 2N₂; H = 2N₁N₂N₃; C = N₁N₂ + N₂N₃ + 2N₁N₂N₃. Khi cả ba bằng N thì C = 2N² + 2N³ (đúng kết quả cũ).
- (b) H = 2N₁N₂, gấp đôi n = N₁N₂ của nhân theo hàng không Combine. Lý do: v_j bị gửi qua mạng N₁ lần thay vì được đọc vào bộ nhớ của Map.

Bài này nối mạch 6 với mạch 4 và cùng dạng với lec02-s04-07.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

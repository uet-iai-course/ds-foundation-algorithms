# Nhận xét của Claude CLI (thay Codex): mạch 6 "Nhân hai ma trận theo ô", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 7 trang (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 6,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhân hai ma trận theo ô" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản chỉnh sửa: mạch 6 "Nhân hai ma trận theo ô" (lec02-s06-00 … lec02-s06-06)

## 0. Kết luận chính: chưa thấy chỗ nào được sửa

Tôi đã đọc 7 ảnh trong `trang/`, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Bản hiện tại **trùng khớp với bản đã nhận xét lần trước**, cả ảnh lẫn chữ trên trang. Mọi chi tiết mà nhận xét trước trích dẫn vẫn còn nguyên:

- Hai số đóng khung 2 và 7 cùng một kiểu khung (lec02-s06-01).
- Dòng "a_ij, b_jk ở hai bản ghi, chỉ gặp ở Reduce" vẫn nằm sau mã giả (lec02-s06-02).
- Bộ (A,1,1), (A,2,2) vẫn chưa phân biệt được j với giá trị (lec02-s06-03).
- Trang tính đúng vẫn chỉ có 4 dòng và trống hơn nửa (lec02-s06-04).
- 𝓘 vẫn chưa được định nghĩa; định nghĩa q vẫn là "số giá trị lớn nhất…" (lec02-s06-05).
- Bài tập vẫn chưa đánh số và lời giải vẫn hiện ngay (lec02-s06-06).

Có hai khả năng: phần sửa chưa được làm, hoặc ảnh và `mach.md` được xuất từ bản dựng cũ. **Nên kiểm lại khâu xuất trang trước**. Nếu đã sửa trong nguồn thì báo cáo này đang chấm bản cũ.

Các phần dưới đây nhận xét đúng những gì đang có trên mặt trang. Tôi cũng chỉnh lại một số đề xuất của lần trước cho gọn hơn.

---

## 1. Đối chiếu từng đề xuất của lần trước

| # | Đề xuất lần trước | Trang | Trạng thái | Bằng chứng trên trang hiện tại |
|---|---|---|---|---|
| 1 | Câu dẫn nêu nguyên nhân: B không vừa bộ nhớ nên Map không tự nhân được | s06-00 | **Chưa** | Vẫn là "Mỗi phần tử góp vào N ô; khi mỗi ô có reducer riêng, nó được gửi N lần" |
| 2 | Thống nhất tên NHÂN-THEO-Ô; "một công việc" chỉ dùng cho cả họ thuật toán | s06-02, 04, 06 | **Chưa** | Tiêu đề vẫn là "Nhân hai ma trận bằng một công việc", "Tính đúng: nhân bằng một công việc", "…của nhân bằng một công việc"; hàm vẫn tên NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC |
| 3 | Thay ví dụ lặp lại s01-10 bằng trang tính chất + ý tưởng, có hình vẽ phẳng và câu hỏi chọn khóa | s06-01 | **Chưa** | Vẫn là khối 5 phương trình, chưa có hình, chưa có câu hỏi chọn khóa |
| 4a | X ghi dạng cặp; Map nhận N | s06-02 | **Chưa** | "Đầu vào: bản ghi của A, B"; MAP-NHÂN-BẢN vẫn dùng N như biến toàn cục |
| 4b | Thêm bước điền ô vắng, hoặc giả thiết "A, B đặc" | s06-02 | **Chưa** | Đầu ra vẫn hứa "N² ô" trong khi chú thích "ma trận thưa" vẫn còn |
| 4c | Chuyển "chỉ gặp ở Reduce" lên trước mã giả | s06-02 | **Chưa** | Vẫn ở cột phải, sau mã giả |
| 5a | Đưa câu hỏi "Map phát mấy cặp?" lên đầu trang chạy tay | s06-03 | **Chưa** | Câu hỏi vẫn ở s06-01, lời giải ở s06-03 |
| 5b | Ghi rõ j trong bộ giá trị, ví dụ (A, j=1, 1) | s06-03 | **Chưa** | Vẫn là (A,1,1), (A,2,2) |
| 5c | Lớp Map dùng bố cục vẽ phẳng; thêm nhãn "thứ tự đến tùy ý" | s06-03 | **Chưa** | Theo mô tả hình, A và B vẫn xếp chồng ở góc trái; không có nhãn thứ tự |
| 5d | Dòng bấm 5 gắn tên q, ρ, H | s06-03 | **Chưa** | Vẫn là "Mỗi ô nhận 4 = 2N giá trị; mỗi phần tử ở 2 = N ô." |
| 6 | Thêm trang/khối Cài đặt (Map cần N, ma trận thưa, vì sao không Combine, phân phối đều) | s06-04 | **Chưa** | Không có |
| 7a | Bảng bất biến Bước \| Dùng \| Bất biến \| Ví dụ (theo mẫu s02-07, s04-05) | s06-04 | **Chưa** | Vẫn là 3 dòng chữ |
| 7b | Thời gian theo pha (mô hình s02-09); nêu lý do tốt nhất = xấu nhất = trung bình | s06-04 | **Chưa** | Vẫn là "N³ phép nhân trên N² reducer; tốt nhất bằng xấu nhất" |
| 7c | Định nghĩa 𝓘; viết lại q; thêm cột C; làm rõ cái giá ở cấp 1000; viết đủ phép tính của "Trực quan" | s06-05 | **Chưa** | Không đổi chữ nào |
| 8 | Bài tập mới có số 02.4, lời giải hiện sau một lần bấm | s06-06 | **Chưa** | Vẫn là cộng 8 + 16 đã có ở trang trước, không số bài, không lượt bấm |
| — | Giữ "Lưu ý: giá trị mang tên ma trận và j" | s06-02 | Giữ (đúng như đề xuất) | — |

**Tỷ lệ thực hiện: 0/15.** Vì vậy các vấn đề cũ vẫn còn nguyên. Mục 2–5 đánh giá lại từ đầu. Mục 6 đưa ra phương án sửa, chỉnh lại phương án của lần trước ở những chỗ tôi thấy quá tải.

---

## 2. Kể lại như sinh viên (chỉ từ mặt trang)

### 2.1 Ý đồ của phần này

Bài toán 3 ở mạch 1 là nhân hai ma trận A, B cấp N. Khác với nhân ma trận–véc-tơ, ở đây mỗi phần tử a_ij góp vào N ô của tích chứ không chỉ một ô. Vì vậy phần này cho mỗi ô (i,k) một reducer riêng và gửi mỗi phần tử tới N ô. Sau đó phần này viết mã giả, chạy tay ví dụ 2×2 ra AB = [19 22; 43 50], nêu tính đúng, rồi đo giá: mỗi phần tử được gửi N lần, H = 2N³, gấp N lần lượng đọc vào I = 2N².

- **Không rút ra được từ trang chiếu (lec02-s06-00, lec02-s06-01):** vì sao không làm như mạch 4, tức là cho Map đọc B vào bộ nhớ rồi tự nhân a_ij·b_jk. Mạch 6 không có chữ nào nói B không vừa bộ nhớ; ý này chỉ có ở bảng lec02-s01-11. Câu "a_ij, b_jk ở hai bản ghi, chỉ gặp ở Reduce" nằm sau mã giả (lec02-s06-02) và cũng không giải thích vì sao Map không giữ được B.
- **Không rút ra được từ trang chiếu (lec02-s06-05):** định nghĩa ρ và q để làm gì, và vì sao "H gấp N lần I" là điều đáng lo. Mạch 6 dừng ở một con số, không nêu điều gì được phép đổi. Lý do đổi q lấy ρ chỉ có ở lec02-s07-00 và lec02-s07-01.

### 2.2 Thuật toán: nhân theo ô (trên trang gọi là "nhân bằng một công việc")

- **Ý tưởng trong một câu:** mỗi ô (i,k) của tích là một khóa; mọi phần tử của hàng i của A và cột k của B được chép tới khóa đó để reducer tính một tích vô hướng.
- **Kể bằng lời từng bước:**
  1. Map đọc một bản ghi. Nếu đó là một phần tử của A ở hàng i, cột j, Map chép nó ra N bản, gửi tới mọi ô của hàng i. Mỗi bản kèm nhãn "A" và chỉ số j.
  2. Nếu đó là một phần tử của B ở hàng j, cột k, Map chép nó ra N bản, gửi tới mọi ô của cột k, kèm nhãn "B" và j.
  3. Hệ thống gom các bản sao theo ô. Mỗi ô nhận 2N giá trị theo thứ tự lộn xộn.
  4. Reducer dùng nhãn để xếp giá trị vào hai dãy a′, b′ theo j, nhân từng cặp cùng j rồi cộng lại.
- **Vì sao giải được vấn đề:** ô (i,k) cần đúng hàng i của A và cột k của B. Map gửi a_ij tới mọi ô hàng i và b_jk tới mọi ô cột k, nên reducer có đủ thừa số. Kể lại được nhờ hình reducer trên lec02-s06-03 và dòng "Bất biến" trên lec02-s06-04.
- **Khác nhân theo hàng (mạch 4):**
  - Map không nhân, chỉ chép.
  - Mỗi bản ghi phát N cặp thay vì 1.
  - Khóa là một cặp chỉ số.
  - Không có Combine.
  - Không có bản sao v trong bộ nhớ Map.
- **Không rút ra được từ trang chiếu:**
  - (lec02-s06-02) Vì sao "không Combine". Theo lec02-s03-04, Combine cần Reduce có dạng φ(⊕L); trang không chỉ ra Reduce ở đây không có dạng ấy.
  - (lec02-s06-02) Với ma trận thưa, ô mà cả hàng i của A lẫn cột k của B đều rỗng thì không có reducer, nên đầu ra không đủ N² ô như đã hứa. Mạch 4 có bước "điền hàng vắng", ở đây không có.
  - (lec02-s06-03) Trong bộ (A,1,1) ở reducer (1,1), đâu là j, đâu là giá trị. Ở hàng 1 của A, j trùng với giá trị (a₁₁ = 1, a₁₂ = 2), nên phải dò bảng a′ bên cạnh mới đoán ra.

### 2.3 Các công thức chính

| Công thức | Kể bằng lời | Trạng thái |
|---|---|---|
| (AB)_ik = Σ_j a_ij b_jk (s06-01) | Ô (i,k) cộng N tích; tích thứ j lấy phần tử j của hàng i của A nhân phần tử j của cột k của B. Ba dòng ví dụ cho thấy số 2 có mặt ở (1,1), (1,2) và số 7 ở (1,1), (2,1) | Kể lại được |
| "4 = 2N giá trị; 2 = N ô" (s06-03, bấm 5) | Đếm trên hình: mỗi reducer có 4 thẻ; mỗi phần tử xuất hiện ở 2 reducer | Kể lại được, nhưng chưa nối với tên q, ρ ở s06-05 |
| "N³ phép nhân trên N² reducer; tốt nhất bằng xấu nhất" (s06-04) | N² reducer, mỗi reducer N phép nhân | **Không rút ra được từ trang chiếu (lec02-s06-04):** đây là tổng công hay thời gian pha T_P (lec02-s02-09); các phép cộng ở đâu; vì sao tốt nhất bằng xấu nhất; trung bình thì sao |
| q, ρ (s06-05) | q: số giá trị một reducer phải giữ (2N); ρ: số cặp mỗi bản ghi phát (N) | Đọc được, nhưng "số giá trị lớn nhất" dễ hiểu thành "giá trị lớn nhất". **Không rút ra được từ trang chiếu:** vì sao q lấy "lớn nhất", khi ở đây mọi reducer đều nhận đúng 2N |
| H = ρ·\|𝓘\| (s06-05) | Số cặp gửi qua mạng bằng số bản sao mỗi bản ghi nhân số bản ghi | **Không rút ra được từ trang chiếu (lec02-s06-05):** 𝓘 là gì. Tiêu đề cột "I = \|𝓘\|" chỉ cho biết I là kích thước của nó |
| "Mỗi giá trị qua mạng dùng cho 1 phép nhân" (s06-05) | — | **Không rút ra được từ trang chiếu (lec02-s06-05):** phép tính 2N³ bản sao ÷ (N³ phép nhân × 2 thừa số) = 1 không có trên trang |
| C = I + H = 2N² + 2N³; H gấp N lần I (s06-06) | Đọc 2N² số, gửi 2N³ cặp; ở cấp 2 là 8 + 16 = 24 | Kể lại được (theo định nghĩa C ở lec02-s02-08) |

**Kết quả:** ý 1 và ý 2 làm được phần cơ chế, nhưng không kể được *vì sao phải làm vậy* và *vì sao phải đo ρ, q*. Ý 3 còn 3 chỗ trống (𝓘, thời gian, "Trực quan").

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 6 là thuật toán đầu tiên của bài toán 3, nên phải đi đủ vòng. Mạch 7 là cải tiến.

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec02-s01-10; đầu vào/đầu ra ở s06-02 | Đạt |
| Ví dụ | s06-01 | Đạt nhưng lặp gần nguyên lec02-s01-10 (cùng A, B, cùng ô 7 đóng khung, cùng (AB)₁₁, (AB)₂₁). Thông tin mới duy nhất là a₁₂ = 2 tới (1,1), (1,2). Thiếu (AB)₂₂ nên lưới tích không đủ |
| Ứng dụng | lec02-s01-11 (MLlib), một lần ở mạch 1 | Đạt; không cần thêm |
| Tính chất (có chứng minh) | s06-01: "a_ij có ở N ô hàng i" | **Thiếu một nửa:** chỉ chứng minh bằng ví dụ. Thiếu hai tính chất quyết định: (i) ô (i,k) cần **và chỉ cần** hàng i, cột k; (ii) hai thừa số ở hai bản ghi và B không vừa bộ nhớ Map, nên chỉ gặp được ở Reduce |
| Ý tưởng | Một dòng "Khóa là ô (i,k)" ở s06-01 | **Lệch:** lý do của ý tưởng nằm ở s06-02, sau mã giả. Không có hình. Không so với các khóa khác (j, (i,j)) như lec02-s04-01/02 đã làm |
| Mã giả | s06-02 | Có hàm con có tên, có gọi lại CÔNG-VIỆC-MAPREDUCE. Còn thiếu: X chưa ghi dạng cặp; N không được truyền vào Map; không có bước ghép kết quả hay điền ô vắng (khác mạch 4); tên hàm lệch tên mạch |
| Chạy tay ngay sau mã giả | s06-03, 4 lớp, ghi dòng mã giả ("REDUCE dòng 1–3") | Đạt về vị trí và cách hiện dần. Câu hỏi đặt ở trang cách đó hai trang |
| Cài đặt | Hai dòng "Lưu ý" ở s06-02 | **Lệch:** đặt trước ví dụ, thiếu các điểm chính (Map cần N; ô vắng khi thưa; vì sao không Combine; tải đều) |
| Đánh giá: bất biến và cách giữ | s06-04 | Có câu bất biến nhưng không có bảng "Bước \| Dùng \| Bất biến" như s02-07, s04-05. Không chỉ ra hàm phân phối h và Bổ đề lec02-s02-01 được dùng ở đâu |
| Đánh giá: thời gian | s06-04 | Chỉ có tổng phép nhân. Không có thời gian pha (s02-09), không tính phép cộng. "Tốt nhất bằng xấu nhất" không có lý do; trung bình không được nêu |
| Đánh giá: bộ nhớ | s06-05 (q = 2N) | Có bộ nhớ reducer; thiếu bộ nhớ Map (O(1), đối lập với N ở mạch 4) |
| Cải tiến | Mạch 7 | Hợp lệ. Câu nối có ở lec02-s07-00/01 ("cho phép q = 2·10⁴") nhưng mạch 6 không tự kết bằng mâu thuẫn "q nhỏ mà H khổng lồ" |
| Bài tập cuối mạch | s06-06 | Đúng vị trí, nhưng quá dễ (cộng hai số có sẵn ở s06-05), lời giải hiện ngay, không có số bài. lec02-s08-06 ghi mục 6 có **02.4 (trên lớp)**, mà mạch 9 (bài tập trên lớp) không có 02.4. Vậy bài trên lớp duy nhất của mục 6 chính là trang này, và nó đang quá nhẹ |

**Các lệch khác:**
- **Hai nghĩa của "một công việc".** Mạch 6 dùng cụm này làm tên thuật toán. Mạch 7 dùng nó cho cả họ thuật toán ("cận dưới cho một công việc", lec02-s07-04; bảng s07-09 ghi "một công việc (g = N)"). Mạch 8 lại gọi là "theo ô". Sinh viên gặp ba cách gọi cho cùng một thứ.
- **Bố cục vẽ phẳng chưa được dựng ở mạch 6.** Mạch 7 dùng ngay (s07-01, s07-04, s07-05) như thể sinh viên đã quen, mạch 8 cũng dùng lại (s08-01 ô 3). Mạch 6 là chỗ tự nhiên để giới thiệu bố cục này.

---

## 4. Vấn đề theo trang (bản hiện tại)

- **lec02-s06-00:** câu dẫn nêu hệ quả ("được gửi N lần") nhưng không nêu nguyên nhân (thừa số ở hai bản ghi, B không vừa bộ nhớ).
- **lec02-s06-01:**
  - Toàn trang là phương trình. Khung quanh 2 và 7 cùng kiểu nên không thấy "2 đi dọc hàng, 7 đi dọc cột".
  - Thiếu (AB)₂₂.
  - Câu hỏi đặt trước mã giả, trả lời ở s06-03.
- **lec02-s06-02:**
  - Chỉ số dưới Unicode trong khung mã hiển thị rời ("a ᵢ ⱼ", "Σ ⱼ a'ⱼ·b'ⱼ"), rõ trên ảnh.
  - Đầu ra "N² ô của AB" không khớp với việc REDUCE chỉ phát các cặp ((i,k), giá trị).
  - Chú thích "ma trận thưa" mâu thuẫn với các công thức chi phí, vốn giả thiết ma trận đặc.
- **lec02-s06-03:**
  - Bộ (A,1,1), (A,2,2) không phân biệt được j với giá trị.
  - L bị xáo thứ tự có chủ ý nhưng không có nhãn nói điều đó.
  - Dòng bấm 5 chưa gắn tên q, ρ.
  - *Điểm mạnh nên giữ:* bốn reducer có bảng a′/b′/tích, ô tổng đóng khung, ngoặc "= AB", nhãn "REDUCE dòng 1–3".
- **lec02-s06-04:**
  - Hơn nửa trang trống, không hình, không bảng.
  - "Tốt nhất bằng xấu nhất" không có lý do.
  - Bỏ lỡ một điểm đối lập đáng giá: mọi khóa nhận đúng 2N giá trị, nên **không lệch tải**, khác hẳn từ phổ biến ở lec02-s02-10.
- **lec02-s06-05:**
  - 𝓘 chưa định nghĩa.
  - Định nghĩa q dễ đọc nhầm.
  - Dòng cấp 1000 chưa cho thấy cái giá thật.
  - "Trực quan" thiếu phép tính.
  - *Điểm mạnh nên giữ:* màu ký hiệu (I cam, H lam, ρ tím, q xanh lục) nhất quán với mạch 7.
- **lec02-s06-06:** bài quá nhẹ; không có lượt bấm trước lời giải; không có số 02.4.

---

## 5. Lượng trang

Mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng trần NT-DSFA-16**. Tôi coi mạch 9 (bài tập trên lớp) nằm ngoài phần giảng. Vì vậy mọi đề xuất dưới đây **giữ nguyên 7 trang**: chỉ thay nội dung hoặc gộp, không thêm trang.

---

## 6. Đề xuất (ưu tiên theo mức giúp sinh viên tự kể lại được)

### Phương án 7 trang

Phương án lần trước dồn bảng bất biến, thời gian, định nghĩa, bảng chi phí và hình vào một trang s06-05, như vậy quá tải. Tôi đề nghị chia lại:

| Trang | Hiện tại | Đề xuất |
|---|---|---|
| s06-00 | Tiêu đề | Giữ; sửa câu dẫn |
| s06-01 | Ví dụ lặp lại s01-10 | **Tính chất và ý tưởng**, hình vẽ phẳng, câu hỏi chọn khóa |
| s06-02 | Mã giả | Giữ; sửa nhỏ |
| s06-03 | Chạy tay | Giữ hình; sửa nhãn; nhận câu hỏi "Map phát mấy cặp" |
| s06-04 | Tính đúng (4 dòng) | **Cài đặt và tính đúng**: nửa trên 3 điểm cài đặt, nửa dưới bảng bất biến. Dùng phần trang đang trống |
| s06-05 | Chi phí | **Thời gian, bộ nhớ, chi phí**: thời gian theo pha, q, ρ, H, C, cái giá ở cấp 1000 |
| s06-06 | Bài tập cộng 8 + 16 | **Bài tập 02.4** mới. Kết quả C cũ chuyển thành cột C ở s06-05 |

### P1. lec02-s06-00 và lec02-s06-01: đưa nguyên nhân và ý tưởng lên trước mã giả

**Câu dẫn s06-00:**
> "Theo hàng, Map tự nhân a_ij·v_j vì v nằm trong bộ nhớ. Với hai ma trận, B không vừa bộ nhớ: a_ij và b_jk chỉ gặp nhau ở reducer, nên mỗi phần tử phải tới N ô."

**s06-01, tiêu đề "Ý tưởng: khóa là ô, mỗi phần tử tới N ô".** Hình vẽ phẳng, N = 2, hiện dần:

- **Nền:**
  - B = [5 6; 7 8] phía trên, A = [1 2; 3 4] bên trái.
  - Ở giữa là lưới AB 2×2 còn trống, mỗi ô ghi nhỏ "reducer (i,k)".
  - Chỉ số hàng 1–2 cạnh A, chỉ số cột 1–2 trên B.
- **Bấm 1:** a₁₂ = 2 tô cam. Hai mũi tên ngang màu cam tới (1,1) và (1,2), nhãn "hàng 1: N = 2 bản".
- **Bấm 2:** b₂₁ = 7 tô lam. Hai mũi tên dọc màu lam tới (1,1) và (2,1), nhãn "cột 1: N = 2 bản".
- **Bấm 3:** dải hàng 1 của A và cột 1 của B tô nhạt thành hình chữ thập, giao nhau ở ô (1,1).
  - Trong ô ghi "1·5 + 2·7 = 19".
  - Nhãn: "2 và 7 ở hai bản ghi; B không vừa bộ nhớ Map, nên chỉ gặp ở đây".
  - Ba ô còn lại hiện 22, 43, 50, để có đủ (AB)₂₂.
- **Bấm 4:** câu hỏi theo mẫu lec02-s04-01: *"Khóa nào để một reducer tính trọn (AB)₁₁? (A) j (B) (i,k) (C) (i,j)"*.
- **Bấm 5:** lời giải (B), kèm hai dòng:
  - "Khóa j: reducer có mọi tích của j, nhưng còn phải cộng qua j bằng một công việc nữa (mạch 7)."
  - "Khóa (i,j): không ghép được gì."
- **Chữ dưới hình** (tính chất kèm chứng minh một dòng):
  > "a_ij là thừa số của số hạng j trong (AB)_ik với mọi k, và (AB)_ik không dùng phần tử nào khác. Vậy ô (i,k) cần và chỉ cần hàng i của A, cột k của B."
- **Bỏ:** khối 5 phương trình lặp lec02-s01-10.

Hình này mạch 7 dùng lại được ngay: lec02-s07-01 chỉ cần gom các ô thành khối.

### P2. lec02-s06-05: nói rõ đo ρ, q để làm gì, và cái giá ở cấp 1000

- **Định nghĩa:**
  - "𝓘: tập bản ghi đầu vào, I = |𝓘| = 2N²".
  - "q: số giá trị **nhiều nhất** mà một reducer nhận". Thêm một dòng nói vì sao lấy max: bộ nhớ phải đủ cho reducer nặng nhất.
  - "ρ = H/I: số bản sao trung bình mỗi bản ghi".
- **Thời gian** (chuyển từ s06-04, theo mô hình lec02-s02-09):
  - Mỗi reducer làm N phép nhân và N − 1 phép cộng. Với r = N² tác vụ Reduce, pha Reduce mất (2N − 1)τ.
  - Tổng công là N³ phép nhân và N²(N − 1) phép cộng, bằng đúng một máy: song song không tốn thêm phép tính, cái giá nằm ở truyền thông.
  - Ma trận đặc: số vòng lặp chỉ phụ thuộc N, không phụ thuộc giá trị, nên tốt nhất = xấu nhất = trung bình.
- **Bảng:** giữ hai dòng hiện có, thêm cột C (24 và ≈ 2·10⁹). Bỏ được trang s06-06 cũ.
- **Hình nhỏ bên phải, hai thanh:**
  - Thanh "đọc vào: 2·10⁶ số × 8 B = 16 MB" và thanh "qua mạng: 2·10⁹ cặp × 8 B ≥ 16 GB", nhãn "×N = ×1000". Thanh thứ hai vẽ gãy trục, hoặc ghi rõ "không theo tỷ lệ".
  - Dưới đó là hộp "bộ nhớ một máy 64 GB" (con số của lec02-s05-01). Trong hộp có một chấm nhỏ "q = 2000 số ≈ 16 KB", nhãn "dùng chưa tới một phần triệu: mạch 7 đổi q lấy ρ".
- **Trực quan** viết đủ phép tính: "2N³ bản sao ÷ (N³ phép nhân × 2 thừa số) = 1". Như vậy lec02-s07-03 ("N/g phép nhân") đọc ra ngay là trường hợp tổng quát của dòng này.

### P3. lec02-s06-03: sửa nhãn để đọc được hình

- Đưa câu hỏi "N = 2: Map phát mấy cặp? (A) 8 (B) 16 (C) 4" lên đầu trang, theo mẫu lec02-s05-03. Lời giải vẫn hiện ở lớp Map.
- Viết thẻ thành **(A, j=1: 1)**, hoặc ghi j bằng số mũ nhỏ màu xám. Thẻ A tô cam, thẻ B tô lam (cùng màu với s06-01).
- Lớp Map dùng bố cục vẽ phẳng của s06-01: 8 phần tử, mỗi phần tử 2 mũi tên. Hai phần tử đã quen (2 và 7) viền đậm.
- Lớp nhóm thêm nhãn "thứ tự đến tùy ý", trỏ về dòng Lưu ý ở s06-02.
- Dòng bấm 5 đổi thành:
  > "Mỗi ô nhận 4 = 2N giá trị (**q**); mỗi phần tử tới 2 = N ô (**ρ**); 8 × 2 = 16 cặp (**H**)."

### P4. lec02-s06-04: "Cài đặt và tính đúng"

**Nửa trên, cài đặt (3 dòng, không có mã):**
1. **Map cần N** làm tham số; bộ nhớ Map O(1). Khác mạch 4, nơi mỗi tác vụ giữ cả v.
2. **Không Combine:** trong một tác vụ Map, hai giá trị cùng khóa (i,k) là hai thừa số chưa ghép cặp, cộng chúng lại là sai. REDUCE không có dạng φ(⊕L) ở lec02-s03-04.
3. **Tải đều:** N² khóa, khóa nào cũng nhận đúng 2N giá trị, nên không lệch tải như từ phổ biến ở lec02-s02-10. Reducer giữ a′, b′ dạng bảng j ↦ giá trị, như bảng j ↦ v_j ở lec02-s04-03.

**Nửa dưới, bảng bất biến** (mẫu lec02-s02-07), cạnh đó một hình chữ thập thu nhỏ của ô (1,1) lấy từ s06-01:

| Bước | Dùng | Bất biến | Ô (1,1) |
|---|---|---|---|
| Map | dòng 2, 4: k, i chạy 1..N | a_ij ở mọi ô (i,·); b_jk ở mọi ô (·,k) | 2 → (1,1), (1,2) |
| Phân phối | h là hàm | L_(i,k) có đủ hàng i, cột k, ở một reducer | L có 4 thẻ |
| Reduce dòng 1–2 | nhãn (A/B, j) | a′_j = a_ij, b′_j = b_jk với mọi thứ tự đến | a′ = (1, 2), b′ = (5, 7) |
| Reduce dòng 3 | Bổ đề lec02-s02-01 | ra (AB)_ik | 5 + 14 = 19 |

### P5. lec02-s06-02: sửa nhỏ mã giả

- Đổi tên thành **NHÂN-THEO-Ô**, và đổi các tiêu đề s06-02, s06-04, s06-06 theo. Cụm "một công việc" để dành cho mạch 7.
- Đầu vào ghi "X: cặp (khóa, (A, i, j, a_ij)) hoặc (khóa, (B, j, k, b_jk))". Thêm **Giả thiết: A, B đặc, mỗi ma trận N² bản ghi**. Cách này rẻ hơn thêm bước điền ô vắng, và khớp với mọi công thức chi phí. Chú thích "ma trận thưa" chuyển sang bài tập (P6).
- Chuyển dòng "a_ij, b_jk ở hai bản ghi, chỉ gặp ở Reduce" lên s06-01 (đã có trong hình ở bấm 3). Chỗ trống dành cho dòng "Map cần N".
- Thay chỉ số dưới Unicode trong khung mã bằng chữ thường (a_ij hoặc "a[i,j]") để không bị rời ký tự.

### P6. lec02-s06-06: Bài tập 02.4 có thật sự phải nghĩ

Đây là bài trên lớp duy nhất của mục 6 (lec02-s08-06). Tôi đề nghị dùng ma trận thưa, vì nó nối được ba thứ: chú thích "thưa" trong mã giả, chữ "nhiều nhất" trong định nghĩa q, và lệch tải ở mạch 2.

- **Câu hỏi:** A có n_A phần tử khác 0, B có n_B phần tử khác 0; Map chỉ phát bản ghi khác 0.
  - (a) Tính I, H, C. Kiểm lại khi A, B đặc.
  - (b) Nếu hàng 1 của A đầy (N phần tử) còn mỗi hàng khác chỉ có 1 phần tử, q bằng bao nhiêu (theo N và số phần tử khác 0 nhiều nhất của một cột của B)? Reducer nào nặng nhất, và vì sao đó là lệch tải?
  - (c) Ô nào không có reducer? Cần thêm bước gì vào NHÂN-THEO-Ô?
- **Lời giải**, hiện sau một lần bấm:
  - (a) I = n_A + n_B; H = N(n_A + n_B); C = (N + 1)(n_A + n_B). Khi đặc: C = 2N² + 2N³, đúng kết quả cũ.
  - (b) Các reducer hàng 1 nhận N giá trị từ A, cộng số phần tử khác 0 của cột của mình. q đạt ở cột dày nhất của B; các hàng khác nhận ít hơn nhiều, đó là lệch tải.
  - (c) Ô mà hàng i và cột k đều rỗng không có reducer; cần điền 0 như "điền hàng vắng" ở lec02-s04-03.
- Đánh số **Bài tập 02.4** trên tiêu đề.

Nếu tác giả muốn giữ dạng ma trận chữ nhật như lần trước đề xuất (cùng dạng với lec02-s04-07), thì cũng được. Điều cốt lõi là bài phải bắt sinh viên dùng lại ρ, q, H cho một tình huống mới, chứ không chỉ cộng hai số có sẵn.

---

## 7. Chấm điểm

Mặt trang không đổi so với lần trước, nên điểm giữ nguyên.

- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể ≥ 9: chưa kể lại được vì sao Map không nhân được, và vì sao phải đo ρ, q.
- "Liên kết ví dụ–toán" chưa thể ≥ 9: ý 3 còn trống ở 𝓘, thời gian và "Trực quan".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 7 "Nhóm hàng–cột và khối vuông", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 11 trang (lec02-s07-00, lec02-s07-01, lec02-s07-02, lec02-s07-03, lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-07, lec02-s07-08, lec02-s07-09, lec02-s07-10).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhóm hàng–cột và khối vuông" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/7

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec02-s07-00, lec02-s07-01, lec02-s07-02, lec02-s07-03, lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-07, lec02-s07-08, lec02-s07-09, lec02-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 7: Nhóm hàng–cột và khối vuông (lec02-s07-00 … lec02-s07-10)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 11 trang, cùng những gì đã học ở mạch 1–6.)*

### 1. Ý đồ của phần này

Ở mạch 6, nhân theo ô gửi mỗi phần tử tới N reducer. Với N = 1000, lượng gửi là H = 2·10⁹ cặp (lec02-s07-00, lec02-s07-01). Phần này cho mỗi reducer nhận nhiều giá trị hơn và tính cả một khối của tích, nhờ vậy mỗi phần tử chỉ cần ít bản sao hơn. Sau đó trang chứng minh rằng với cỡ reducer q, không công việc đơn nào gửi ít hơn 4N⁴/q, và nhóm hàng–cột đạt đúng mức này. Cuối cùng, trang phá giả thiết "mỗi reducer tính trọn ô" bằng cách dùng hai công việc với khối vuông, gửi ít hơn mức đó khi q < 8N²/9.

Có chỗ không rút ra được từ trang chiếu (lec02-s07-01): con số "cho phép q = 2·10⁴" từ đâu ra, và bài toán con là gì. Tôi đoán đây là giới hạn bộ nhớ của một reducer, và nhiệm vụ là "cho trước q, làm H nhỏ nhất". Nhưng trang không nói như vậy, nên tôi không biết vì sao phải đánh đổi q lấy H.

### 2. Các phương pháp

**(a) Nhân theo nhóm hàng–cột** (lec02-s07-01 → lec02-s07-03)
- *Ý tưởng trong một câu:* chia hàng của A thành g nhóm và cột của B thành g nhóm; mỗi reducer nhận trọn một nhóm hàng và một nhóm cột rồi tính cả khối (N/g)×(N/g) của AB.
- *Từng bước:* Map lấy phần tử a ở hàng i, tìm nhóm của hàng đó, rồi gửi a tới g reducer có cùng nhóm hàng (mỗi nhóm cột một reducer). Phần tử b ở cột k được gửi tới g reducer có cùng nhóm cột. Mỗi reducer xét từng ô trong khối của nó, gom hàng i và cột k, rồi gọi lại hàm tích vô hướng của mạch 6.
- *Vì sao giải được vấn đề:* mỗi phần tử chỉ có g bản sao thay vì N (ví dụ 2 thay 4). Đổi lại, mỗi reducer nhận 16 giá trị thay vì 8.
- *Khác nhân theo ô ở đâu:* khóa là khối chứ không phải ô; lấy g = N thì quay về nhân theo ô.
- Tôi kể lại được phần này. Chỉ có hai chỗ nhỏ: không rõ vì sao giá trị nay phải mang thêm chỉ số i (lec02-s07-02), và ô "4 ô riêng: 32" chỉ đoán được nghĩa (lec02-s07-01).

**(b) Lập luận cận dưới cho một công việc** (lec02-s07-04)
- *Ý tưởng:* một reducer có q_ω giá trị chỉ tính được các ô mà nó có trọn hàng và trọn cột. Có s hàng và t cột thì tốn N(s+t) giá trị và phủ được st ô, nhiều nhất khi s = t. Muốn phủ đủ N² ô thì tổng lượng nhận phải lớn.
- *Từng bước:* giới hạn số ô mỗi reducer phủ được theo q_ω, cộng lại phải ít nhất N², rồi suy ra cận cho ρ.
- Không rút ra được từ trang chiếu (lec02-s07-04):
  - Vì sao "phần hàng: bỏ". Giả thiết "mỗi ô do một reducer tính trọn" chỉ xuất hiện ở trang sau (lec02-s07-05).
  - ω là gì: tôi đoán là một reducer.
  - Vì sao từ Σq_ω² ≥ 4N⁴ suy ra ρ ≥ 2N²/q. Bước này chỉ được giải ở lec02-s07-10.

**(c) Hai công việc với khối vuông** (lec02-s07-05 → lec02-s07-08)
- *Ý tưởng trong một câu:* chia thêm chỉ số j thành g nhóm; mỗi reducer chỉ nhận một khối vuông của A và một khối vuông của B, tính tổng bộ phận, rồi công việc thứ hai cộng các tổng bộ phận của từng ô.
- *Từng bước:* Map gửi a_ij tới g reducer cùng nhóm hàng của i và cùng nhóm của j (mỗi nhóm cột k một reducer); b_jk tương tự. Reduce của công việc 1 nhân các cặp có chung j trong nhóm và phát một tổng bộ phận cho mỗi ô. Công việc 2 giữ nguyên các cặp, gom theo ô, rồi cộng g tổng bộ phận.
- *Khác (a) ở đâu:* khóa có ba thành phần, có g³ reducer, mỗi reducer nhận 2(N/g)² thay vì 2N²/g, và phải trả thêm lượng gửi của công việc 2.
- *Vì sao gửi ít hơn:* không rút ra được từ trang chiếu (lec02-s07-05). Trang chỉ nói "reducer chỉ tính tổng bộ phận", tức là nêu điều được nới ra chứ không nói vì sao nới ra thì tiết kiệm. Phải ghép dòng "Trực quan" ở lec02-s07-03 (mỗi giá trị dùng cho q/(2N) phép nhân) với lec02-s07-08 (√(q/2) phép nhân) thì mới thấy: cùng bộ nhớ, khối vuông dùng mỗi giá trị nhiều lần hơn.
- *Ví dụ 2×2* (lec02-s07-07): bảng tôi kể lại được. Câu cuối "phải so cùng q" thì không rút ra được kết luận (lec02-s07-07): bên nào tốt hơn, và tốt hơn ở q bao nhiêu?

### 3. Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được? |
|---|---|---|
| γ(i) = ⌈ig/N⌉ (s07-02) | số thứ tự nhóm của hàng i | được (kiểm với hình s07-01) |
| q = (N/g)N + (N/g)N (s07-03) | các hàng trọn của nhóm hàng trong A, cộng các cột trọn của nhóm cột trong B | được |
| ρ = g, H = ρ·2N² = 4N⁴/q (s07-03) | mỗi bản ghi có g bản sao; tất cả 2N² bản ghi; viết theo q thì q tăng gấp đôi, H giảm một nửa | được |
| st ≤ ((s+t)/2)² ≤ q_ω²/(4N²) (s07-04) | số ô một reducer phủ được bị chặn bởi bình phương lượng nó nhận | được nhờ hình 4 ô so với 3 ô; lý do "trọn hàng" thì không (s07-04) |
| Σq_ω = H = 2N²ρ (s07-04) | tổng lượng nhận bằng tổng lượng gửi | được |
| Σq_ω²/(4N²) ≥ N² ⟹ ρ ≥ 2N²/q (s07-04) | các reducer phải phủ hết các ô | bước ⟹ cuối không rút ra được tại s07-04 |
| x_{iĵk} = Σ_{γ(j)=ĵ} a_ij b_jk, (AB)_ik = Σ_ĵ x_{iĵk} (s07-05) | tổng bộ phận trên một nhóm j; cộng tất cả các nhóm thì ra ô | được |
| q = 2(N/g)², H₁+H₂ = 2N²g + N²g = 3√2N³/√q (s07-08) | hai khối vuông; g bản sao cộng g tổng bộ phận cho mỗi ô | được; "thêm (2)" khó hiểu |
| tỉ số (2√2/3)·N/√q > 1 ⟺ q < 8N²/9 (s07-09) | hai công việc thắng ở bên trái giao điểm | được |
| **H₁ = 2N³/u, u = q/2N, u = √(q/2)** (trục đồ thị s07-09) | — | **không rút ra được từ trang chiếu (lec02-s07-09)**: u chưa được định nghĩa; H₁ ở đây khác H₁ (lượng gửi của công việc 1) ở s07-07/08; đường nét đứt vẽ H₁+H₂ |
| Bảng 128 / 96 (s07-09) | — | **không rút ra được (lec02-s07-09)**: bảng không ghi N = 4, q = 8; tiêu đề nói "ba thuật toán" mà bảng chỉ có hai dòng |

**Những chỗ cần sửa trước hết** (theo mục trên):
1. Bài toán con và nguồn gốc của q (s07-01).
2. Giả thiết "mỗi ô do một reducer tính trọn" phải nằm ở trang cận dưới (s07-04).
3. Lý do khối vuông gửi ít hơn khi cùng q (s07-05).
4. Kết luận treo "phải so cùng q" (s07-07).
5. Đại lượng u, nhãn trục H₁ và bảng thiếu N, q (s07-09).

---

## Kiểm trình tự NT-DSFA-14

Vai trò của mạch: bài toán nhân hai ma trận và ứng dụng đã nêu ở lec02-s01-10 và s01-11 (MLlib), thuật toán chính đi đủ vòng ở mạch 6. Mạch 7 gồm **một tính chất của bài toán** (cận dưới) và **hai cải tiến**. Cải tiến chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.

| Bước theo NT-DSFA-14 | Trang | Nhận xét | Lệch? |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-10, s01-11; s07-00 | Ứng dụng không nhắc lại, đúng quy tắc. Bài toán con "cho q, làm H nhỏ nhất" thì không được phát biểu. | **Lệch nhẹ**: thiếu phát biểu bài toán con (s07-01) |
| Tính chất của bài toán (có chứng minh) | s07-04 | Cận dưới là tính chất của bài toán "một công việc, reducer cỡ q", nhưng lại đứng **sau** ý tưởng, mã giả và ví dụ của nhóm hàng–cột. | **Lệch**: theo trình tự phải đứng trước ý tưởng. Cũng thiếu dòng "Giả thiết". |
| Cải tiến 1: ý tưởng | s07-01 | Tốt | — |
| Cải tiến 1: mã giả có hàm con đặt tên, gọi lại | s07-02 | Tốt: REDUCE-KHỐI gọi lại REDUCE-TÍCH-VÔ-HƯỚNG | — |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s07-03 | Có 4 lượt bấm | — |
| Cải tiến 1: độ phức tạp | s07-02 (dòng cuối), s07-03 (bấm 3–4) | Công thức tổng quát g = 2N²/q, H = 4N⁴/q được rút ra ngay trên trang ví dụ, nên đánh giá trộn vào chạy tay | **Lệch nhẹ** |
| Cải tiến 2: ý tưởng | s07-05 | Có "cái gì" mà thiếu "vì sao" | — |
| Cải tiến 2: mã giả | s07-06 | Hàm con đặt tên, gọi lại REDUCE-KHỐI và REDUCE-CỘNG. Nhưng ở cột phải, Map đứng sau Reduce. | Nhỏ: thứ tự đọc |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s07-07 | Có 4 lượt bấm; câu kết luận treo | — |
| Cải tiến 2: độ phức tạp | s07-08 | Đủ thời gian (g³ reducer, N³ phép nhân, N²(g−1) phép cộng ở s07-06), bộ nhớ q và H | — |
| So sánh | s07-09 | Ngoài khung trình tự, nhưng cần thiết. Hiện có lỗi nhãn và thiếu dữ liệu. | — |
| Bài tập cuối mạch | s07-10 | Có, nhưng **lời giải hiện cùng lúc với câu hỏi** (trang không có lượt bấm nào) | **Lệch**: lời giải phải hiện ở lượt bấm sau |
| Cài đặt | — | Vòng rút gọn không bắt buộc. Không có đoạn mã trên trang, đúng quy tắc. | — |

---

## Vấn đề và đề xuất theo trang

**lec02-s07-01**
- *Vấn đề:* dòng "cho phép q = 2·10⁴" không cho biết q là gì và vì sao bị giới hạn. Hai phần tử chỉ ghi "a", "b", trong khi s07-03 gọi là a₁₂, b₂₃. Ô "4 ô riêng: 32" khó hiểu.
- *Đề xuất:*
  - Thay dòng đầu bằng: **"Bài toán: mỗi reducer nhận tối đa q giá trị (bộ nhớ). Chọn cách chia để H nhỏ nhất. Theo ô: q = 2N, H = 2·10⁹ ở N = 1000. Nếu được q = 2·10⁴ thì sao?"**
  - Đổi nhãn thành a₁₂, b₂₃.
  - Biến ô "4 ô riêng: 32" thành một hình nhỏ đặt cạnh: bốn ô (1,3), (1,4), (2,3), (2,4), mỗi ô có một dải hàng và một dải cột riêng ghi "8". Ngoặc chung ghi "theo ô: 4 reducer × 8 = 32", đặt cạnh hộp "nhóm: 1 reducer, 8 + 8 = 16". Nhờ vậy sinh viên thấy hai ô cùng hàng dùng chung một hàng của A.

**lec02-s07-02**
- Thêm chú thích "▷ giữ i: một reducer nhận nhiều hàng". Sinh viên đã quen giá trị (A, j, a_ij) ở mạch 6, nên cần lý do cho chỉ số i mới.
- Ghi một ví dụ cho γ ở dòng Đầu vào: "N = 4, g = 2: γ(3) = 2".

**lec02-s07-03**
- Đặt tên cho đại lượng ở dòng Trực quan: **"u = số phép nhân mà mỗi giá trị gửi đi được dùng; H = 2N³/u (N³ phép nhân, mỗi phép cần 2 giá trị)"**. Đây là sợi chỉ nối s07-03, s07-08 và s07-09.
- Tách dòng tổng quát "g = 2N²/q, H = 4N⁴/q" thành một lượt bấm riêng có nhãn **"Tổng quát"**, để phần chạy tay chỉ chứa số: ρ = 2, q = 16, H = 64.

**lec02-s07-04**
- *Vấn đề chính:* thiếu giả thiết, chưa định nghĩa ω, và bước ⟹ cuối là một bước nhảy.
- *Đề xuất:*
  - Thêm hộp **"Giả thiết: một công việc; mỗi ô (i,k) do đúng một reducer tính trọn"**.
  - Đổi nhãn "phần hàng: bỏ" thành "phần hàng: không tính trọn ô nào, nên vô ích".
  - Định nghĩa ω ngay dòng 2: "reducer ω nhận q_ω ≤ q giá trị".
  - Gắn nhãn "Bài tập 02.5, cuối mạch" vào mũi tên ⟹ ρ ≥ 2N²/q.
  - Thêm một dòng nối sang thuật toán: **"Lớn nhất khi s = t = N/g: chính là khối của nhóm hàng–cột"**.
- Chuyển trang này lên ngay sau s07-01 (xem phần sắp lại trình tự bên dưới).

**lec02-s07-05**
- *Vấn đề:* trang không trả lời được câu "vì sao gửi ít hơn".
- *Đề xuất:* thêm vào hình một **ô so sánh cùng ngân sách q = 8 (N = 4)**:
  - Bên trái, "một công việc, q = 8": một reducer có 1 hàng của A (4 số) và 1 cột của B (4 số), tô 1 ô, ghi "1 ô, 4 phép nhân, u = 1".
  - Bên phải, "khối vuông, q = 8": reducer (1,2,1) đang có trên hình, khối 2×2 của A và 2×2 của B, ghi "4 tổng bộ phận, 8 phép nhân, u = 2".
  - Chú thích: "cùng 8 giá trị, gấp đôi phép nhân; cái giá là công việc 2 cộng tổng bộ phận".
- Đổi nhãn "4 tổng bộ phận" thành "reducer (1,2,1) phát 4 tổng bộ phận, mỗi ô của khối (1,1) một tổng".
- Đổi nhãn "nhóm thêm j" thành "chia thêm j: cột của A, hàng của B".

**lec02-s07-06**
- Đổi chỗ hai cột: MAP-KHỐI-VUÔNG đặt trước REDUCE-TỔNG-BỘ-PHẬN, để đọc theo thứ tự chạy Map → Reduce → công việc 2.
- Hiện "mỗi ô phát ((i,k), x_iĵk)" thành một dòng có đánh số chứ không để trong chú thích. Đây là điểm khác cốt lõi so với REDUCE-KHỐI.

**lec02-s07-07**
- Thêm sau "mỗi khối một phần tử": "reducer (i,j,k) giữ a_ij, b_jk: q = 2(N/g)² = 2".
- Thay câu kết treo bằng: **"Theo ô cần q ≥ 2N = 4; ở q = 2 chỉ hai công việc chạy được. So cùng q: xem s07-09 (N = 4, q = 8: 96 so với 128)."**
- Điểm tốt nên giữ: ví dụ dùng lại 19, 22, 43, 50 của mạch 1 và 6.

**lec02-s07-08**
- Đổi "thêm (2)" thành "cộng thêm N²g tổng bộ phận của công việc 2".
- Đặt hai giá trị u cạnh nhau: "một công việc u = q/(2N); hai công việc u = √(q/2)". Như vậy sinh viên tự đoán được đáp án trước khi sang s07-09.

**lec02-s07-09**
- **Nhãn trục tung sai nghĩa:** "H₁ = 2N³/u" mâu thuẫn với H₁ (lượng gửi của công việc 1) ở s07-07/08, mà đường nét đứt lại vẽ H₁+H₂.
  - Đổi trục thành "H (cặp gửi)".
  - Chú giải đường liền: "một công việc: 2N³/u = 4N⁴/q".
  - Chú giải đường nét đứt: "hai công việc: 2N³/u + N²g = 3√2N³/√q".
- Bảng: thêm tiêu đề "N = 4, q = 8" và một dòng "nhóm hàng–cột: q = 8 buộc g = 4, trùng theo ô". Khi đó "ba thuật toán" khớp với tiêu đề.
- Vẽ một mũi tên câu chuyện trên đồ thị, đi qua ba điểm: theo ô (2·10³; 2·10⁹) → nhóm ở q = 2·10⁴ (2·10⁸, đạt cận) → hai công việc (3·10⁷). Ba điểm này khép lại câu mở đầu ở s07-00.
- Đổi nhãn vùng tô "ngoài tầm một việc" thành "dưới cận: một công việc không tới được", in đậm hơn.

**lec02-s07-10**
- Cho lời giải hiện ở ⟨bấm 1⟩.
- Sửa dấu chấm bị rớt xuống dòng riêng sau câu hỏi.

---

## Đề xuất sắp lại trình tự (số trang không đổi)

| Thứ tự mới | Trang | Vai trò |
|---|---|---|
| 1 | s07-00 | tiêu đề |
| 2 | s07-01 | bài toán con: cho q, làm H nhỏ nhất; hình theo ô so với khối |
| 3 | **s07-04** | tính chất: cận dưới, kèm giả thiết; "s = t" dẫn tới ý tưởng |
| 4 | s07-02 | mã giả nhóm hàng–cột |
| 5 | s07-03 | chạy tay và chi phí; H = 64 = cận ở q = 16 |
| 6 | s07-05 | phá giả thiết: khối vuông, so cùng q = 8 |
| 7 | s07-06 | mã giả hai công việc |
| 8 | s07-07 | chạy tay hai công việc |
| 9 | s07-08 | chi phí hai công việc |
| 10 | s07-09 | so sánh ba thuật toán |
| 11 | s07-10 | bài tập (Bài tập 02.5) |

Lý do: thứ tự này đúng chuỗi "tính chất → ý tưởng". Phần "lớn nhất khi s = t" của chứng minh trở thành ý tưởng nhóm hàng–cột. Hộp "Giả thiết" của cận dưới trở thành chỗ để s07-05 phá đi.

**Trần 72 trang (NT-DSFA-16):** mọi đề xuất trên chỉ sửa nội dung trong 11 trang hiện có hoặc đổi chỗ. Không thêm trang, không cần gộp hay bỏ trang nào.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

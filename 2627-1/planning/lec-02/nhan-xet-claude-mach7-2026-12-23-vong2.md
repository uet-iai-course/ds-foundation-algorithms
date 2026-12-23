# Nhận xét của Claude CLI (thay Codex): mạch 7 "Nhóm hàng–cột và khối vuông", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 11 trang (lec02-s07-00, lec02-s07-01, lec02-s07-02, lec02-s07-03, lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-07, lec02-s07-08, lec02-s07-09, lec02-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhóm hàng–cột và khối vuông" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sửa mạch 7 “Nhóm hàng–cột và khối vuông” (lec02-s07-00 … lec02-s07-10)

Bản này chỉ sửa ít so với nhận xét trước. Đề xuất ở lec02-s07-09 được làm khá nhiều. Bốn trong năm chỗ được xếp “cần sửa trước hết” vẫn còn nguyên hoặc chỉ sửa một phần. Mình không có bản cũ, nên mình xét “đã làm hay chưa” bằng cách so mô tả bản cũ trong `nhan-xet-truoc.md` với 11 ảnh hiện tại.

---

## Kể lại như sinh viên

*(Mình chỉ dùng ảnh và chữ trên 11 trang, cộng những gì đã học ở mạch 1–6: q là “số giá trị lớn nhất nhận vào bộ nhớ”, ρ là số cặp mỗi bản ghi, H = ρ·|𝓘|, và ví dụ A = [1 2; 3 4], B = [5 6; 7 8].)*

### 1. Ý đồ của phần này

Ở mạch 6, nhân theo ô gửi mỗi phần tử tới N reducer. Ở cấp N = 1000, cách này gửi H = 2·10⁹ cặp, và mỗi reducer chỉ nhận q = 2N giá trị (lec02-s07-00, lec02-s07-01). Phần này hỏi: nếu reducer được nhận nhiều hơn, ví dụ q = 2·10⁴, thì gửi được bao nhiêu? Trước hết, gom hàng và cột thành nhóm để một reducer tính cả một khối, khi đó H = 4N⁴/q. Sau đó chứng minh không công việc đơn nào làm tốt hơn. Cuối cùng, bỏ yêu cầu “reducer tính trọn ô” bằng hai công việc với khối vuông; cách này thắng khi q < 8N²/9.

- Từ mạch 6, mình đoán được q là giới hạn bộ nhớ. Nhưng **không rút ra được từ trang chiếu (lec02-s07-01)** hai điều: bài toán con là gì (“cho trước q, làm H nhỏ nhất”), và vì sao chọn con số “cho phép q = 2·10⁴”. Chữ “cho phép” không nói ai cho phép, cũng không nói đổi được gì.

### 2. Các phương pháp

**(a) Nhân theo nhóm hàng–cột** (lec02-s07-01 → lec02-s07-03)
- *Ý tưởng:* chia N hàng của A thành g nhóm và N cột của B thành g nhóm. Mỗi reducer nhận trọn một nhóm hàng và một nhóm cột, rồi tính cả khối (N/g)×(N/g) của AB.
- *Từng bước:*
  - Map đọc một phần tử a ở hàng i, tìm nhóm của hàng đó, rồi gửi bản sao tới g reducer có nhóm hàng ấy, mỗi nhóm cột một reducer.
  - Phần tử b ở cột k được gửi tới g reducer có nhóm cột của k.
  - Mỗi reducer duyệt từng ô trong khối của mình, gom hàng i và cột k, rồi gọi lại hàm tích vô hướng của mạch 6.
- *Vì sao giải được vấn đề:* mỗi phần tử chỉ có g bản sao thay vì N (ở hình: 2 thay cho 4). Đổi lại, reducer nhận 8 + 8 = 16 giá trị thay vì 8.
- *Khác nhân theo ô:* khóa là một khối chứ không phải một ô. Lấy g = N thì quay về nhân theo ô.
- *Kể được.* Còn ba chỗ phải đoán:
  - Ô “4 ô riêng: 32” (lec02-s07-01): mình đoán là “4 reducer theo ô × 8 = 32”, nhưng trang không viết như vậy.
  - Hai phần tử chỉ ghi “a”, “b” (lec02-s07-01), trong khi lec02-s07-03 gọi chúng là a₁₂, b₂₃.
  - Không biết vì sao giá trị nay mang thêm chỉ số i (lec02-s07-02). Ở mạch 6, giá trị chỉ mang (A, j, a).

**(b) Cận dưới cho một công việc** (lec02-s07-04)
- *Ý tưởng:* một reducer chỉ tính được các ô mà nó có trọn hàng và trọn cột. Có s hàng và t cột thì tốn N(s + t) giá trị nhưng chỉ phủ được st ô, nhiều nhất khi s = t. Muốn phủ hết N² ô thì tổng lượng gửi phải lớn.
- *Từng bước:*
  - Chặn số ô một reducer phủ được theo lượng nó nhận.
  - Cộng trên mọi reducer: tổng số ô phủ được phải ít nhất N².
  - Suy ra ρ ≥ 2N²/q.
  - Ở N = 1000, q = 2·10⁴: ρ ≥ 100, và nhóm hàng–cột với g = 100 đạt đúng cận.
- **Không rút ra được từ trang chiếu (lec02-s07-04):**
  - *Vì sao ô phải được tính trọn ở một reducer.* Dòng 1 chỉ nói “ô (i,k) cần đủ hàng i, cột k”, không nói “ở cùng một reducer”. Điều này chỉ được nói ra ở trang sau (lec02-s07-05).
  - *ω là gì.* Mình đoán ω là một reducer.
  - *Bước ⟹ cuối,* từ Σq_ω² ≥ 4N⁴ sang ρ ≥ 2N²/q. Bước này chỉ được giải ở lec02-s07-10, và trang này không trỏ tới đó.
  - *Vì sao nhóm hàng–cột đạt cận* về mặt cấu trúc: s = t = N/g chính là khối của nhóm. Trang chỉ cho con số g = 100.

**(c) Hai công việc với khối vuông** (lec02-s07-05 → lec02-s07-08)
- *Ý tưởng:* chia thêm chỉ số j thành g nhóm. Mỗi reducer chỉ nhận một khối vuông của A và một khối vuông của B, rồi tính tổng bộ phận. Công việc thứ hai cộng g tổng bộ phận của mỗi ô.
- *Từng bước:*
  - Map gửi a_ij tới g reducer có cùng nhóm của i và cùng nhóm của j, mỗi nhóm cột một reducer. b_jk được gửi tương tự.
  - Reduce của công việc 1 gọi lại REDUCE-KHỐI, nhưng danh sách chỉ có các j trong một nhóm, nên mỗi ô ra một tổng bộ phận.
  - Công việc 2 giữ nguyên các cặp, gom theo ô rồi cộng.
- *Khác (a):* khóa có ba thành phần và có g³ reducer. Mỗi reducer nhận 2(N/g)² giá trị thay vì 2N²/g, nhưng phải trả thêm lượng gửi của công việc 2.
- *Vì sao gửi ít hơn:* **không rút ra được từ trang chiếu (lec02-s07-05).** Trang chỉ nói “ở đây reducer chỉ tính tổng bộ phận”, tức là nêu cái gì được nới ra, mà không nói vì sao nới ra thì tiết kiệm. Mình phải tự ghép hai dòng “Trực quan”: lec02-s07-03 cho q/(2N) phép nhân mỗi giá trị, lec02-s07-08 cho √(q/2). Rồi phải sang đồ thị lec02-s07-09 mới thấy kết quả.
- *Ví dụ 2×2* (lec02-s07-07): bảng kể lại được, và ô viền 2·7 = 14 nối đúng với dòng MAP của a₁₂, b₂₁. Câu cuối đưa ra 16 + 8 = 24 ở q = 2 so với 16 của theo ô ở q = 4. Nhìn số, mình nghĩ ngay là hai công việc tệ hơn. Trang không nói ai thắng khi so cùng q, cũng không nói vì sao ở q = 2 không so được. **Không rút ra được kết luận (lec02-s07-07).**

### 3. Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được? |
|---|---|---|
| γ(i) = ⌈ig/N⌉ (s07-02) | số thứ tự nhóm chứa hàng i | được (đối chiếu với hình s07-01) |
| q = (N/g)N + (N/g)N = 16 (s07-03) | các hàng trọn của nhóm hàng trong A, cộng các cột trọn của nhóm cột trong B | được |
| ρ = g, H = ρ·2N² = 4N⁴/q = 64 (s07-03) | mỗi phần tử có g bản sao, nhân với 2N² phần tử; viết theo q thì q gấp đôi làm H còn một nửa | được |
| “mỗi giá trị dùng cho N/g = q/(2N) phép nhân” (s07-03) | một giá trị gửi đi được dùng bao nhiêu lần | được, nhưng đại lượng này chưa có tên (sau này là u ở s07-09) |
| st ≤ ((s+t)/2)² ≤ q_ω²/(4N²) (s07-04) | số ô một reducer phủ được bị chặn bởi bình phương lượng nó nhận | được, nhờ ô phụ “4 ô so với 3 ô” |
| Σq_ω = H = 2N²ρ (s07-04) | tổng lượng các reducer nhận bằng tổng lượng gửi | được |
| Σq_ω²/(4N²) ≥ N² ⟹ … ⟹ ρ ≥ 2N²/q (s07-04) | các reducer phải phủ hết N² ô | **bước ⟹ cuối: không rút ra được tại s07-04** |
| x_{iĵk} = Σ_{γ(j)=ĵ} a_ij b_jk; (AB)_ik = Σ_ĵ x_{iĵk} (s07-05) | tổng bộ phận trên một nhóm j; cộng mọi nhóm thì ra ô | được (có ví dụ x_{12̂1} = a₁₃b₃₁ + a₁₄b₄₁) |
| q = 2(N/g)², g = N√(2/q) (s07-08) | hai khối vuông; đảo lại để tìm g theo q | được |
| H₁ + H₂ = 2N²g + N²g = 3√2N³/√q (s07-08) | (1) mỗi phần tử có g bản sao; (2) mỗi ô có g tổng bộ phận đi qua công việc 2 | được; nhưng “thêm (2)” trong dòng Trực quan thì khó hiểu |
| H = 2N³/u, u = q/2N; H = 3N³/u, u = √(q/2) (đồ thị s07-09) | — | **không rút ra được từ trang chiếu (s07-09):** u chưa được định nghĩa ở trang nào; không có lời giải thích vì sao H·u = 2N³ (N³ phép nhân, mỗi phép cần hai giá trị) |
| (4N⁴/q)/(3√2N³/√q) > 1 ⟺ q < 8N²/9 (s07-09) | hai công việc thắng ở bên trái giao điểm | được |
| 4N⁴ ≤ Σq_ω² ≤ q·Σq_ω = q·2N²ρ (s07-10) | mỗi q_ω không vượt q, nên tổng bình phương ≤ q nhân tổng | được |

**Những chỗ cần sửa trước hết** (giống lần trước, vì chưa được sửa):
1. Bài toán con và nguồn gốc của q (s07-01).
2. Giả thiết “cùng một reducer” và ω (s07-04).
3. Vì sao khối vuông gửi ít hơn khi cùng q (s07-05).
4. Kết luận ví dụ 2×2 có thể khiến sinh viên hiểu ngược (s07-07).
5. Đại lượng u chưa có tên (s07-03, s07-08, s07-09).

---

## Đối chiếu với nhận xét trước

| # | Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Phát biểu bài toán “mỗi reducer nhận tối đa q (bộ nhớ); chọn cách chia để H nhỏ nhất” | s07-01 | **Chưa làm** | Dòng đầu vẫn là “Theo ô: …; cho phép q = 2·10⁴.” |
| 2 | Nhãn a₁₂, b₂₃ trong hình | s07-01 | **Chưa làm** | Vẫn là “a”, “b”. |
| 3 | Thay “4 ô riêng: 32” bằng hình so sánh nhỏ | s07-01 | **Chưa làm** | Hộp nét đứt vẫn như cũ. |
| 4 | Chú thích “▷ giữ i” | s07-02 | **Chưa làm** | |
| 5 | Ví dụ γ(3) = 2 | s07-02 | **Chưa làm** | |
| 6 | Đặt tên u cho “số phép nhân mỗi giá trị” | s07-03 | **Chưa làm** | u xuất hiện lần đầu ở đồ thị s07-09 mà không có định nghĩa. Lỗi này nay rõ hơn, vì đồ thị dựa hẳn vào u. |
| 7 | Tách “Tổng quát” (g = 2N²/q, H = 4N⁴/q) thành lượt bấm riêng | s07-03 | **Chưa làm** | Lượt bấm 3 vẫn gộp số cụ thể với công thức tổng quát. |
| 8 | Hộp “Giả thiết: một công việc; mỗi ô do đúng một reducer tính trọn” | s07-04 | **Một phần** | Dòng 1 “Ô (i,k) cần đủ hàng i, cột k” và tiêu đề “một công việc” có nói gần đúng ý này. Nhưng thiếu cụm then chốt “ở cùng một reducer”, nên chưa thấy được đây là giả thiết mà s07-05 sẽ bỏ đi. |
| 9 | Giải thích “phần hàng: bỏ” | s07-04 | **Chưa làm** | |
| 10 | Định nghĩa ω | s07-04 | **Chưa làm** | |
| 11 | Gắn nhãn “Bài tập 02.5” vào bước ⟹ cuối | s07-04 | **Chưa làm** | |
| 12 | Nối “s = t = N/g” với khối của nhóm hàng–cột | s07-04 | **Một phần** | Có “nhóm hàng–cột, g = 100, đạt cận”, tức là có số liệu, nhưng chưa có mối nối về cấu trúc. |
| 13 | Đưa s07-04 lên ngay sau s07-01 | — | **Chưa làm** | |
| 14 | Ô so sánh cùng q = 8: một công việc 1 ô, 4 phép nhân; khối vuông 4 tổng bộ phận, 8 phép nhân | s07-05 | **Chưa làm** | Đây là chỗ thiếu lớn nhất về “vì sao”. |
| 15–16 | Nhãn “4 tổng bộ phận”, “nhóm thêm j” | s07-05 | **Chưa làm** | |
| 17 | Đọc Map trước Reduce | s07-06 | **Chưa làm** | Thứ tự đọc trái sang phải vẫn là REDUCE-TỔNG-BỘ-PHẬN (cột trái) rồi mới đến MAP-KHỐI-VUÔNG (cột phải). |
| 18 | “mỗi ô phát ((i,k), x_iĵk)” thành dòng có đánh số | s07-06 | **Chưa làm** | Vẫn nằm trong chú thích ▷. |
| 19 | Ghi “reducer (i,j,k) giữ a_ij, b_jk: q = 2” | s07-07 | **Một phần** | Chỉ có “ở q = 2” trong câu cuối. |
| 20 | Thay câu kết treo | s07-07 | **Một phần, chưa tốt** | Đã có số (16 + 8 ở q = 2; 16 ở q = 4). Nhưng con số 24 > 16 dễ gây hiểu ngược. Câu không nói một công việc không chạy được ở q = 2, và không trỏ sang s07-09. |
| 21 | Thay “thêm (2)” bằng lời rõ | s07-08 | **Chưa làm** | |
| 22 | Đặt hai giá trị u cạnh nhau | s07-08 | **Chưa làm** | |
| 23 | Sửa nhãn H₁ trên đồ thị | s07-09 | **Đã làm (tốt)** | Trục tung là H; đường liền ghi “một công việc, H = 2N³/u”; nét đứt ghi “hai công việc, H = 3N³/u”. Không còn mâu thuẫn với H₁ ở s07-07/08. Hai công thức đều đúng. |
| 24 | Bảng thêm “N = 4, q = 8”, khớp “ba thuật toán” | s07-09 | **Phần lớn đã làm** | Có tiêu đề N = 4, q = 8 và dòng “một công việc (g = N)”. Nhưng chưa nói rõ rằng nhóm hàng–cột ở q = 8 trùng với theo ô, nên “ba” thuật toán vẫn chỉ hiện ra hai dòng. |
| 25 | Mũi tên câu chuyện 2·10⁹ → 2·10⁸ → 3·10⁷ | s07-09 | **Chưa làm** | Có ba điểm nhưng không có mũi tên nối, và điểm theo ô không ghi 2·10⁹. |
| 26 | Đổi nhãn vùng “ngoài tầm một việc” | s07-09 | **Chưa làm** | Chữ vẫn nhạt và nghiêng, khó thấy. |
| 27 | Cho lời giải bài tập hiện ở ⟨bấm 1⟩ | s07-10 | **Chưa làm** | Lời giải vẫn hiện cùng lúc với câu hỏi. |
| 28 | Sửa dấu chấm rớt xuống dòng riêng | s07-10 | **Chưa làm** | Vẫn thấy rõ trên ảnh. |

Ngoài các đề xuất trên, s07-09 có dòng “Giả thiết: so H; I của công việc 2 không tính”. Dòng này tốt và đúng tinh thần NT-DSFA-14.

**Tổng hợp:** 2 đề xuất đã làm (hoặc phần lớn), 5 làm một phần, 21 chưa làm. Đề xuất được làm tốt nhất là sửa nhãn đồ thị ở s07-09. Trong 5 chỗ xếp “cần sửa trước hết”, chỉ chỗ thứ 5 (s07-09) được xử lý phần lớn. Riêng u thì được dùng nhiều hơn mà vẫn chưa được định nghĩa.

---

## Kiểm trình tự NT-DSFA-14

Vai trò của mạch: bài toán nhân hai ma trận và ứng dụng (MLlib) đã nêu ở lec02-s01-11; nhân theo ô đã đi đủ vòng ở mạch 6. Mạch 7 gồm một **tính chất của bài toán** (cận dưới) và **hai cải tiến**, nên chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.

| Bước | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán (bài toán con “cho q, làm H nhỏ nhất”) | s07-01 | Không được phát biểu; chỉ có “cho phép q = 2·10⁴” | **Lệch** |
| Ví dụ | s07-01 (N = 4, g = 2) | Tốt: hình có số liệu cụ thể | — |
| Ứng dụng | s01-11 | Không nhắc lại, đúng quy tắc | — |
| Tính chất của bài toán (có chứng minh) | s07-04 | Đứng **sau** ý tưởng, mã giả và ví dụ của nhóm hàng–cột; thiếu giả thiết rõ ràng; bước cuối được đẩy sang s07-10 mà không có lời trỏ | **Lệch** (vị trí và giả thiết) |
| Cải tiến 1: ý tưởng | s07-01 | Tốt | — |
| Cải tiến 1: mã giả có hàm con đặt tên, gọi lại | s07-02 | Tốt: REDUCE-KHỐI gọi lại REDUCE-TÍCH-VÔ-HƯỚNG; có dòng tính đúng “Ô (i,k) ở reducer (γ(i),γ(k))” | — |
| Cải tiến 1: chạy tay ngay sau mã giả, hiện dần | s07-03 | 4 lượt bấm | — |
| Cải tiến 1: độ phức tạp | s07-02 (dòng cuối), s07-03 (bấm 3–4) | Công thức tổng quát nằm lẫn trong trang chạy tay | **Lệch nhẹ** |
| Cải tiến 2: ý tưởng | s07-05 | Nói “cái gì” mà thiếu “vì sao” | **Lệch nhẹ** (ý tưởng chưa trọn) |
| Cải tiến 2: mã giả | s07-06 | Hàm con đặt tên, gọi lại REDUCE-KHỐI; thứ tự đọc là Reduce trước Map | Nhỏ |
| Cải tiến 2: chạy tay | s07-07 | 4 lượt bấm; câu kết dễ gây hiểu ngược | — |
| Cải tiến 2: độ phức tạp | s07-06 (dòng cuối), s07-08 | Đủ: g³ reducer, N³ phép nhân, N²(g − 1) phép cộng, q và H | — |
| So sánh | s07-08 (câu hỏi), s07-09 | Ngoài khung trình tự nhưng cần thiết; nhãn đồ thị đã sửa | — |
| Bài tập cuối mạch | s07-10 | Có, nhưng lời giải hiện cùng câu hỏi | **Lệch** |
| Cài đặt | — | Vòng rút gọn không bắt buộc; không có đoạn mã trên trang, đúng quy tắc | — |
| Hiện dần | s07-04 | Trang chứng minh dày nhất mạch, có hình và năm dòng biến đổi, mà hiện một lần | Nên sửa |

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: để sinh viên tự kể lại được “vì sao”

**lec02-s07-05: cho thấy vì sao khối vuông gửi ít hơn.** Thêm một dải hình ở dưới, có tiêu đề **“Cùng q = 8 (N = 4)”**, gồm hai ô đặt cạnh nhau:
- *Trái: “một công việc”.* Lưới 4×4 của AB. Dải hàng 1 của A (4 số, màu cam) và dải cột 1 của B (4 số, màu lam) giao nhau ở đúng một ô tô đậm. Chú thích: “8 giá trị → 1 ô, 4 phép nhân, u = 0,5 mỗi giá trị”.
- *Phải: “khối vuông”.* Chính reducer (1,2,1) đang có trên hình: khối 2×2 của A và khối 2×2 của B, giao nhau thành 4 ô có nét đứt. Chú thích: “8 giá trị → 4 tổng bộ phận, 8 phép nhân, u = 1”.
- *Câu chung:* “Cùng bộ nhớ, mỗi giá trị dùng gấp đôi; cái giá là công việc 2 phải cộng các tổng bộ phận.”

Không cần thêm trang: thu hình chính lại khoảng 20%, vì phần bên phải của trang còn chỗ trống.

**lec02-s07-03, s07-08, s07-09: đặt tên u ở nơi nó xuất hiện lần đầu.** Mạch 6 (s06-05) đã có dòng “Trực quan. Mỗi giá trị qua mạng dùng cho 1 phép nhân”, nên sợi chỉ đã có sẵn, chỉ thiếu tên.
- Dòng Trực quan ở s07-03 thành: **“u = số phép nhân mỗi giá trị gửi đi dùng được = N/g = q/(2N). Có N³ phép nhân, mỗi phép cần 2 giá trị, nên H = 2N³/u.”**
- Dòng Trực quan ở s07-08 thành: **“u = N/g = √(q/2); H = 2N³/u (công việc 1) + N³/u (công việc 2: N²g = N³/u tổng bộ phận) = 3N³/u.”**
- Khi đó các nhãn đồ thị ở s07-09 đọc được ngay, không phải tự ghép.

**lec02-s07-04: giả thiết, ω, lời trỏ, và hiện dần.**
- Sửa dòng 1 thành: **“Giả thiết: một công việc; ô (i,k) do một reducer tính trọn, nên reducer đó phải có đủ hàng i và cột k.”**
- Sửa dòng 2 thành: “Reducer ω nhận q_ω ≤ q giá trị; …”
- Nhãn “phần hàng: bỏ” thành “phần hàng: không tính trọn ô nào”.
- Gắn nhãn nhỏ dưới bất đẳng thức đầu: “Bài tập 02.8 (mạch 9)”; dưới mũi tên ⟹ cuối: “Bài tập 02.5 (cuối mạch)”.
- Thêm vào ô phụ “lớn nhất khi s = t” một dòng: “s = t = N/g: đúng khối của nhóm hàng–cột”.
- Hiện dần theo 5 lượt bấm:
  1. Hình và dòng 1.
  2. Dòng 2 cùng hộp “tổng ≤ q_ω”.
  3. Ô phụ 4 ô / 3 ô và bất đẳng thức st.
  4. Hai dòng tổng.
  5. Bước ⟹ và dòng N = 1000.

**lec02-s07-07: sửa câu kết để không gây hiểu ngược.** Thay bằng: **“Ở q = 2, một công việc không chạy được (phải có trọn hàng và cột: q ≥ 2N = 4); hai công việc gửi 16 + 8 = 24. So cùng q thì xem s07-09: N = 4, q = 8 cho 96 so với 128.”**
- Thêm một dòng nhỏ ở đầu trang: “A = [1 2; 3 4], B = [5 6; 7 8] (mạch 6)”, để các tích 1·5, 2·7 có nguồn ngay trên trang.

**lec02-s07-01: phát biểu bài toán con.** Thay dòng đầu bằng:
> **“Bài toán: reducer chứa tối đa q giá trị. Chọn cách chia để H nhỏ nhất. Theo ô: q = 2N, H = 2·10⁹ ở N = 1000. Nếu máy chứa được q = 2·10⁴ thì sao?”**

Ngoài ra:
- Đổi nhãn “a”, “b” thành a₁₂, b₂₃.
- Thay hộp “4 ô riêng: 32” bằng một so sánh hai cột ngay dưới hộp “8 + 8 = 16”: “theo ô: 4 reducer × 8 = 32” và “nhóm: 1 reducer, 16”. Hai cột có cùng chiều rộng, để sinh viên thấy ngay 16 < 32 là do hai ô cùng hàng dùng chung một hàng của A.

### Ưu tiên 2: trình bày và trình tự

- **lec02-s07-02:** thêm chú thích “▷ giữ i: một reducer nhận nhiều hàng” cạnh dòng “phát”. Thêm vào dòng Đầu vào: “N = 4, g = 2: γ(3) = 2”.
- **lec02-s07-03:** tách lượt bấm 3 làm hai:
  - lượt 3: phần chạy tay, chỉ có số (ρ = 2, q = 16, H = 64);
  - lượt 4, nhãn **“Tổng quát”**: g = 2N²/q, H = 4N⁴/q, cùng dòng u.
- **lec02-s07-06:** đổi chỗ để MAP-KHỐI-VUÔNG đứng đầu cột trái, ngay dưới hàm điều phối, còn REDUCE-TỔNG-BỘ-PHẬN và MAP-ĐỒNG-NHẤT sang cột phải. Đưa “mỗi ô phát ((i,k), x_iĵk)” thành dòng 2 có đánh số. Đây là chỗ khác cốt lõi so với REDUCE-KHỐI.
- **lec02-s07-08:** thêm một dòng số liệu để khép câu chuyện ở s07-00: “N = 1000, q = 2·10⁴: g = 10, H = 3·10⁷ (nhóm: 2·10⁸; theo ô: 2·10⁹)”.
- **lec02-s07-09:**
  - Ghi “2·10⁹” cạnh điểm theo ô.
  - Vẽ mũi tên cong nối ba điểm 2·10⁹ → 2·10⁸ → 3·10⁷, nhãn “÷10, ÷7”.
  - Nhãn đường liền thành “một công việc (nhóm hàng–cột) = cận dưới”.
  - Nhãn vùng tô thành “dưới cận: một công việc không tới được”, chữ đậm hơn.
  - Thêm vào bảng dòng “nhóm hàng–cột: q = 8 buộc g = 4 = N, trùng theo ô”, để khớp với tiêu đề “ba thuật toán”.
- **lec02-s07-10:** cho lời giải và phần kiểm số hiện ở ⟨bấm 1⟩; sửa dấu chấm rớt dòng.

### Sắp lại trình tự (số trang không đổi)

Mình giữ đề xuất của lần trước: đưa **s07-04 lên ngay sau s07-01**. Thứ tự mới:

s07-00 → s07-01 (bài toán, ví dụ) → **s07-04** (tính chất: cận dưới) → s07-02 → s07-03 → s07-05 → s07-06 → s07-07 → s07-08 → s07-09 → s07-10.

Lý do:
- Đúng chuỗi “tính chất → ý tưởng” của NT-DSFA-14.
- “Lớn nhất khi s = t” trở thành chính ý tưởng nhóm hàng–cột.
- Câu mở đầu ở s07-05 (“Cận dưới cần reducer tính trọn ô…”) vẫn làm cầu nối tốt, vì giả thiết đã được ghi rõ hai trang trước đó.

**Trần 72 trang (NT-DSFA-16):** mọi đề xuất trên chỉ sửa nội dung trong 11 trang hiện có hoặc đổi chỗ. Không thêm trang, nên không cần gộp hay bỏ trang nào.

---

## Chấm điểm

Điểm gần như không đổi so với lần trước. Các sửa đổi ở s07-09 có ích, nhưng những chỗ sinh viên chưa tự kể lại được vẫn còn (s07-01, s07-04, s07-05, s07-07, u). Mục Kể lại như sinh viên chưa làm đầy đủ được chỉ từ mặt trang, nên “Ý đồ của mạch”, “Hiểu trực quan thuật toán” và “Liên kết ví dụ–toán” chưa thể từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

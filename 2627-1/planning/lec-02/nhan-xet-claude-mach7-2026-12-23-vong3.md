# Nhận xét của Claude CLI (thay Codex): mạch 7 "Nhóm hàng–cột và khối vuông", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 11 trang (lec02-s07-00, lec02-s07-01, lec02-s07-02, lec02-s07-03, lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-07, lec02-s07-08, lec02-s07-09, lec02-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa lần 3, mạch 7 “Nhóm hàng–cột và khối vuông” (lec02-s07-00 … lec02-s07-10)

Bản này có tiến bộ thật ở bốn chỗ nhận xét trước xếp “cần sửa trước hết”:
- bài toán con ở lec02-s07-01 đã được phát biểu;
- giả thiết “ở cùng reducer” và ký hiệu ω ở lec02-s07-04 đã có;
- câu kết lec02-s07-07 không còn dễ hiểu ngược;
- u đã có tên ở lec02-s07-08.

Chỗ yếu lớn nhất vẫn còn nguyên: lec02-s07-05 nói khối vuông nới điều kiện gì, nhưng không cho thấy vì sao nới ra thì gửi ít hơn. Ngoài ra còn khoảng 15 đề xuất nhỏ chưa làm.

Mình xét “đã làm hay chưa” bằng cách so mô tả bản cũ trong `nhan-xet-truoc.md` với 11 ảnh hiện tại.

---

## Kể lại như sinh viên

*(Mình chỉ dùng ảnh và chữ trên 11 trang, cộng những gì đã học ở mạch 1–6. Từ mạch 6 mình đã biết: q là số giá trị tối đa mỗi reducer nhận, ρ là số cặp mỗi bản ghi, H = ρ·I, nhân theo ô có H = 2N³, và câu “N³ phép nhân, mỗi phép hai giá trị gửi riêng”. Ví dụ đã học là A = [1 2; 3 4], B = [5 6; 7 8].)*

### 1. Ý đồ của phần này

- **Vấn đề:** nhân theo ô bắt mỗi reducer chỉ nhận q = 2N giá trị, và gửi tới 2·10⁹ cặp ở N = 1000. Phần này đặt bài toán: reducer nhận được tới q giá trị, chọn cách gửi để H nhỏ nhất (lec02-s07-01).
- **Hướng đi của phần:**
  - gom hàng, cột thành nhóm để một reducer tính cả một khối, được H = 4N⁴/q;
  - chứng minh không công việc đơn nào, với reducer tính trọn ô, làm tốt hơn;
  - bỏ yêu cầu “tính trọn ô” bằng hai công việc với khối vuông, được H = 3√2N³/√q, thắng khi q < 8N²/9.
- **Kể được.** Một chỗ nhỏ: “cho phép q = 2·10⁴” (lec02-s07-01) không nói ai cho phép. Mình hiểu là “giả sử máy chứa được 2·10⁴ giá trị”, nhưng đó là mình đoán.

### 2. Các phương pháp

**(a) Nhân theo nhóm hàng–cột** (lec02-s07-01 → lec02-s07-03)

- *Ý tưởng:* chia N hàng của A và N cột của B thành g nhóm. Mỗi reducer nhận trọn một nhóm hàng và một nhóm cột, rồi tính cả một khối (N/g)×(N/g) của AB.
- *Từng bước:*
  - Map xem phần tử của A nằm ở hàng nào, tìm nhóm của hàng đó, rồi gửi một bản sao tới mỗi reducer cùng nhóm hàng, tức g reducer.
  - Phần tử của B được gửi tương tự theo nhóm cột.
  - Mỗi reducer duyệt từng ô trong khối của mình, nhặt ra hàng i và cột k, rồi gọi lại hàm tích vô hướng của mạch 6.
- *Vì sao giải được:* mỗi phần tử có g bản sao thay vì N. Reducer nhận nhiều hơn (16 thay vì 8), nhưng hai ô cùng hàng dùng chung một hàng của A.
- *Khác nhân theo ô:* khóa là một khối, không phải một ô. Lấy g = N thì quay về nhân theo ô.
- *Kể được.* Còn ba chỗ phải đoán:
  - Hình chỉ ghi “a”, “b”, trong khi lec02-s07-03 gọi chúng là a₁₂, b₂₃ (lec02-s07-01).
  - Hộp “4 ô riêng: 32”: mình đoán là 4 reducer theo ô × 8 = 32 (lec02-s07-01).
  - Không biết vì sao giá trị nay mang thêm i, trong khi ở mạch 6 giá trị chỉ mang (A, j, a) (lec02-s07-02).

**(b) Cận dưới cho một công việc** (lec02-s07-04)

- *Ý tưởng:* ô (i,k) chỉ tính được ở reducer có đủ hàng i và cột k. Có s hàng và t cột thì reducer tốn N(s+t) giá trị nhưng chỉ phủ được st ô, nhiều nhất khi s = t. Muốn phủ hết N² ô thì tổng lượng gửi phải lớn.
- *Từng bước:*
  - chặn số ô một reducer phủ được bằng bình phương lượng nó nhận;
  - cộng trên mọi reducer, tổng đó phải ít nhất N²;
  - suy ra ρ ≥ 2N²/q;
  - ở N = 1000, q = 2·10⁴: ρ ≥ 100, và nhóm với g = 100 đạt đúng cận.
- *Nay kể được* giả thiết “ở cùng reducer” và nghĩa của ω (cả hai đã có trên trang).
- **Không rút ra được từ trang chiếu (lec02-s07-04):**
  - *Bước ⟹ cuối,* từ Σq_ω² ≥ 4N⁴ sang ρ ≥ 2N²/q. Bước này được giải ở lec02-s07-10, nhưng lec02-s07-04 không trỏ tới đó. Ngồi ở trang này, sinh viên tưởng bước đó hiển nhiên.
  - *Vì sao nhóm hàng–cột đạt cận về cấu trúc:* trường hợp s = t = N/g chính là khối của nhóm. Trang chỉ cho con số g = 100.
  - *“phần hàng: bỏ”:* mình suy ra được từ dòng 1 rằng phần hàng không tính trọn ô nào. Nhưng nhãn không nói phần đó vẫn chiếm chỗ trong q_ω, mà đây mới là lý do bất đẳng thức vẫn đúng.

**(c) Hai công việc với khối vuông** (lec02-s07-05 → lec02-s07-08)

- *Ý tưởng:* chia thêm chỉ số j thành g nhóm. Mỗi reducer chỉ nhận một khối vuông của A và một khối vuông của B, rồi tính tổng bộ phận. Công việc 2 cộng g tổng bộ phận của mỗi ô.
- *Từng bước:*
  - Map gửi a_ij tới g reducer cùng nhóm i và cùng nhóm j, mỗi nhóm k một reducer. b_jk được gửi tương tự.
  - Reduce của công việc 1 gọi lại REDUCE-KHỐI. Vì danh sách chỉ có các j trong một nhóm, mỗi ô chỉ ra một tổng bộ phận.
  - Công việc 2 giữ nguyên cặp, gom theo ô rồi cộng.
- *Khác (a):* khóa có ba thành phần, có g³ reducer. Mỗi reducer nhận 2(N/g)² giá trị thay vì 2N²/g, nhưng phải trả thêm lượng gửi của công việc 2.
- *Vì sao gửi ít hơn khi cùng q:* **không rút ra được từ trang chiếu (lec02-s07-05).** Câu đầu trang nói đúng cái gì được nới ra (“reducer chỉ tính tổng bộ phận”) nhưng không nói vì sao nới thì lợi. Muốn tự trả lời, mình phải:
  - lấy u = q/(2N) từ lec02-s07-03;
  - lấy u = N/g ở lec02-s07-08, rồi tự đổi ra √(q/2) bằng g = N√(2/q);
  - tự so hai giá trị.

  Trang lec02-s07-07 chỉ cho kết quả “96 so với 128”, không cho lý do.
- *Ví dụ 2×2* (lec02-s07-07): kể được. Ô viền 2·7 = 14 nối với dòng MAP của a₁₂, b₂₁. Câu kết nay đúng hướng: theo ô cần q ≥ 4, còn cùng q = 8 thì 96 so với 128. Nhưng câu không nói số nào thuộc thuật toán nào. Các thừa số 1, 5, 2, 7 cũng không có nguồn trên trang.

### 3. Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được? |
|---|---|---|
| γ(i) = ⌈ig/N⌉ (s07-02) | số thứ tự nhóm chứa hàng i | được, nhờ nhãn nhóm hàng 1 (hàng 1–2) ở hình s07-01 |
| q = (N/g)N + (N/g)N = 16 (s07-03) | các hàng trọn của nhóm hàng cộng các cột trọn của nhóm cột | được |
| ρ = g; g = 2N²/q; H = ρ·2N² = 4N⁴/q = 64 (s07-03) | mỗi phần tử có g bản sao; viết theo q thì q gấp đôi làm H còn nửa | được (số cụ thể và tổng quát vẫn hiện chung một lượt) |
| “Mỗi giá trị gửi đi dùng cho N/g = q/(2N) phép nhân” (s07-03) | một giá trị gửi đi được dùng bao nhiêu lần | được, nhưng chưa mang tên u |
| st ≤ ((s+t)/2)² ≤ q_ω²/(4N²) (s07-04) | số ô một reducer phủ được bị chặn bởi lượng nó nhận | được, nhờ ô phụ “4 ô so với 3 ô” |
| Σq_ω = H = 2N²ρ; Σq_ω²/(4N²) ≥ N² (s07-04) | tổng lượng nhận bằng tổng lượng gửi; các reducer phải phủ đủ N² ô | được |
| Σq_ω² ≥ 4N⁴ ⟹ ρ ≥ 2N²/q (s07-04) | — | **không rút ra được tại s07-04**; được ở s07-10, nhưng không có lời trỏ |
| x_{iĵk} = Σ_{γ(j)=ĵ} a_ij b_jk; (AB)_ik = Σ_ĵ x_{iĵk} (s07-05) | tổng trên một nhóm j; cộng mọi nhóm thì ra ô | được (có ví dụ x_{12̂1}) |
| q = 2(N/g)², g = N√(2/q) (s07-08) | hai khối vuông; đảo lại để tìm g theo q | được |
| H₁ + H₂ = 2N²g + N²g = 3√2N³/√q (s07-08) | (1) mỗi phần tử có g bản sao; (2) mỗi ô có g tổng bộ phận đi qua công việc 2 | được |
| u = N/g (s07-08) | số phép nhân mỗi giá trị | được |
| H = 2N³/u, u = q/2N; H = 3N³/u, u = √(q/2) (đồ thị s07-09) | — | **chỉ rút ra được bằng đại số** (thay u vào 4N⁴/q và 3gN²). Ý nghĩa “N³ phép nhân × 2 giá trị ÷ số lần dùng u”, và vì sao hai công việc là 3 chứ không phải 2, **không rút ra được từ trang chiếu (s07-08, s07-09)** |
| (4N⁴/q)/(3√2N³/√q) > 1 ⟺ q < 8N²/9 (s07-09) | hai công việc thắng ở bên trái giao điểm | được |
| 4N⁴ ≤ Σq_ω² ≤ q·Σq_ω = q·2N²ρ (s07-10) | mỗi q_ω ≤ q, nên tổng bình phương ≤ q nhân tổng | được |

**Những chỗ cần sửa trước hết:**
1. Vì sao khối vuông gửi ít hơn khi cùng q (s07-05, s07-08).
2. Ý nghĩa của H = 2N³/u và 3N³/u (s07-03, s07-08, s07-09).
3. Lời trỏ “Bài tập 02.5” và mối nối s = t = N/g (s07-04).

---

## Đối chiếu với nhận xét trước

| # | Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Phát biểu bài toán con | s07-01 | **Đã làm (tốt)** | “Reducer nhận tới q giá trị: chọn cách gửi để H nhỏ nhất.” Ngắn và đúng. Chỉ còn chữ “cho phép” mơ hồ. |
| 2 | Nhãn a₁₂, b₂₃ trong hình | s07-01 | **Chưa làm** | Ảnh vẫn ghi “a”, “b” (bản mô tả trong `mach.md` nói a₁₂, nhưng ảnh thì không). |
| 3 | Thay “4 ô riêng: 32” | s07-01 | **Chưa làm** | |
| 4 | Chú thích “▷ giữ i” | s07-02 | **Chưa làm** | |
| 5 | Ví dụ γ(3) = 2 | s07-02 | **Chưa làm** | |
| 6 | Đặt tên u ở s07-03 | s07-03 | **Một phần** | u có tên ở s07-08, nhưng s07-03, nơi đại lượng này xuất hiện lần đầu, vẫn chưa gọi là u. |
| 7 | Tách “Tổng quát” thành lượt bấm riêng | s07-03 | **Chưa làm** | |
| 8 | Giả thiết “cùng một reducer” | s07-04 | **Đã làm (tốt)** | Dòng 1: “… ở cùng reducer”. Câu đầu s07-05 (“Cận dưới cần reducer tính trọn ô…”) nay khớp. |
| 9 | Giải thích “phần hàng: bỏ” | s07-04 | **Chưa làm** | |
| 10 | Định nghĩa ω | s07-04 | **Đã làm** | “Reducer ω nhận q_ω ≤ q giá trị.” |
| 11 | Nhãn “Bài tập 02.5” cạnh bước ⟹ cuối | s07-04 | **Chưa làm** | |
| 12 | Nối s = t = N/g với khối của nhóm | s07-04 | **Chưa làm** | Vẫn chỉ có “g = 100, đạt cận”. |
| 13 | Đưa s07-04 lên sau s07-01 | — | **Chưa làm** | |
| 14 | Ô so sánh cùng q = 8 ở s07-05 | s07-05 | **Chưa làm** | Vẫn là chỗ thiếu lớn nhất. *Đính chính đề xuất cũ:* ô “một công việc” khi đó ghi “u = 0,5”, sai với định nghĩa của chính bài (s07-08: u = N/g; đồ thị: theo ô u = 1). Số đúng là theo ô u = 1, khối vuông u = 2 (xem đề xuất bên dưới). |
| 15–16 | Nhãn “4 tổng bộ phận”, “nhóm thêm j” | s07-05 | **Đã có** | Cả hai nhãn đều trên ảnh. |
| 17 | Đọc Map trước Reduce | s07-06 | **Chưa làm** | REDUCE-TỔNG-BỘ-PHẬN vẫn ở cột trái, đọc trước MAP-KHỐI-VUÔNG. |
| 18 | “mỗi ô phát …” thành dòng có đánh số | s07-06 | **Chưa làm** | |
| 19 | Ghi rõ q = 2 ở ví dụ 2×2 | s07-07 | **Đã làm** | “mỗi khối một phần tử” và “ở q = 2”. |
| 20 | Sửa câu kết dễ hiểu ngược | s07-07 | **Phần lớn đã làm** | Đã nói theo ô cần q ≥ 4, và đã so cùng q = 8. Còn thiếu: ghi số nào thuộc thuật toán nào, và lời trỏ sang s07-09. |
| 21 | Bỏ “thêm (2)” khó hiểu | s07-08 | **Đã làm, nhưng mất ý** | Câu mới “Mỗi giá trị dùng cho u = N/g phép nhân” rõ hơn. Nhưng nay không còn chỗ nào giải thích vì sao hệ số là 3N³/u. |
| 22 | Đặt hai giá trị u cạnh nhau | s07-08 | **Một phần** | Hai giá trị u chỉ đứng cạnh nhau trên đồ thị s07-09, không có so sánh bằng lời. |
| 23 | Sửa nhãn H₁ trên đồ thị | s07-09 | **Đã làm (giữ tốt)** | |
| 24 | Bảng khớp tiêu đề “ba thuật toán” | s07-09 | **Một phần** | Vẫn hai dòng; không nói nhóm hàng–cột ở q = 8 trùng theo ô. |
| 25 | Mũi tên 2·10⁹ → 2·10⁸ → 3·10⁷ | s07-09 | **Chưa làm** | Điểm theo ô vẫn không ghi 2·10⁹. |
| 26 | Nhãn vùng “ngoài tầm một việc” | s07-09 | **Chưa làm** | Chữ vẫn nghiêng, nhạt. |
| 27 | Lời giải bài tập hiện ở ⟨bấm 1⟩ | s07-10 | **Chưa làm** | |
| 28 | Dấu chấm rớt dòng | s07-10 | **Chưa làm** | Vẫn thấy dấu “.” đứng riêng dưới câu hỏi. |
| — | Hiện dần s07-04 theo 5 lượt bấm | s07-04 | **Chưa làm** | |
| — | Dòng N = 1000 ở s07-08 | s07-08 | **Chưa làm** | Số 3·10⁷ chỉ có trên đồ thị. |

**Tổng hợp:**
- Đã làm tốt hoặc phần lớn: 7 đề xuất (#1, 8, 10, 15–16, 19, 20, 23).
- Làm một phần hoặc làm nhưng mất ý: 4 (#6, 21, 22, 24).
- Chưa làm: khoảng 15.

Các sửa đổi trúng đúng những chỗ sinh viên vướng ở phần **ý đồ** và **cận dưới**. Phần **vì sao khối vuông tốt hơn** thì chưa được đụng tới.

---

## Kiểm trình tự NT-DSFA-14

Bài toán nhân hai ma trận và ứng dụng (MLlib: nhân theo khối con) đã nêu ở lec02-s01-11; nhân theo ô đã đi đủ vòng ở mạch 6. Mạch 7 gồm **một tính chất của bài toán** (cận dưới) và **hai cải tiến**, nên chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp. Phần chạy tay là phần thêm, và có ích.

| Bước | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán (bài toán con) | s07-01 | Đã phát biểu | — |
| Ví dụ | s07-01 | Hình N = 4, g = 2 | — |
| Ứng dụng | s01-11 | Không nhắc lại, đúng quy tắc | — |
| Tính chất (cận dưới, có chứng minh) | s07-04 | Đứng **sau** ý tưởng, mã giả, chạy tay của nhóm hàng–cột; bước cuối được đẩy sang s07-10 mà không có lời trỏ | **Lệch** (vị trí) |
| Cải tiến 1: ý tưởng | s07-01 | Tốt | — |
| Cải tiến 1: mã giả, hàm con có tên, gọi lại | s07-02 | REDUCE-KHỐI gọi lại REDUCE-TÍCH-VÔ-HƯỚNG; có dòng tính đúng “Ô (i,k) ở reducer (γ(i),γ(k))” | — |
| Cải tiến 1: chạy tay ngay sau, hiện dần | s07-03 | 4 lượt bấm | — |
| Cải tiến 1: độ phức tạp | s07-02 (dòng cuối), s07-03 (bấm 3–4) | Công thức tổng quát nằm lẫn trong lượt bấm số liệu của trang chạy tay | **Lệch nhẹ** |
| Cải tiến 2: ý tưởng | s07-05 | Có “cái gì”, thiếu “vì sao” | **Lệch** (ý tưởng chưa trọn) |
| Cải tiến 2: mã giả | s07-06 | Gọi lại REDUCE-KHỐI, REDUCE-CỘNG; Reduce đứng trước Map; không có dòng tính đúng như s07-02 | Nhỏ |
| Cải tiến 2: chạy tay | s07-07 | 4 lượt bấm | — |
| Cải tiến 2: độ phức tạp | s07-06 (dòng cuối), s07-08 | Đủ: g³ reducer, N³ phép nhân, N²(g − 1) phép cộng, q, H | — |
| So sánh | s07-08 → s07-09 | Câu hỏi ở s07-08, lời giải ở s07-09; có dòng giả thiết “I của công việc 2 không tính” | — |
| Bài tập cuối mạch | s07-10 | Có, nhưng lời giải hiện cùng câu hỏi | **Lệch** (hiện dần) |
| Cài đặt | — | Vòng rút gọn không bắt buộc; không có đoạn mã, đúng quy tắc | — |
| Hiện dần | s07-01, s07-04, s07-05, s07-08 | Không có lượt bấm. s07-04 là trang dày nhất (hình, ô phụ, năm dòng biến đổi) mà hiện một lần | **Lệch** ở s07-04 |

**Trần trang (NT-DSFA-16):** đếm từ `cac-mach-khac.md` cộng mạch này, mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng trần**. Vì vậy mọi đề xuất dưới đây chỉ sửa trong trang hiện có hoặc đổi chỗ trang, không thêm trang.

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: để sinh viên tự kể được “vì sao”

**lec02-s07-05: cho thấy khối vuông dùng mỗi giá trị nhiều lần hơn.** Dưới hình hiện có (góc trái dưới còn trống), thêm một dải hai ô cạnh nhau, tiêu đề **“Cùng q = 8 (N = 4)”**:

- *Ô trái “một công việc (theo ô)”:* lưới AB 4×4 thu nhỏ. Dải hàng 1 của A (4 ô cam) và dải cột 1 của B (4 ô lam) giao nhau ở đúng một ô tô đậm. Chú thích: **“8 giá trị → 1 ô, 4 phép nhân; mỗi giá trị dùng 1 lần (u = 1)”**.
- *Ô phải “khối vuông”:* chính reducer (1,2,1), gồm khối 2×2 của A và khối 2×2 của B, giao thành 4 ô nét đứt. Chú thích: **“8 giá trị → 4 tổng bộ phận, 8 phép nhân; mỗi giá trị dùng 2 lần (u = 2)”**.
- *Câu chung:* **“Cùng bộ nhớ, mỗi giá trị dùng gấp đôi; giá phải trả: công việc 2 cộng các tổng bộ phận.”**

Phương án thay thế, trực quan hơn nhưng tốn công vẽ hơn: vẽ khối lập phương N×N×N gồm các phép nhân (i, j, k). Mặt trái là A (i–j), mặt trên là B (j–k). Reducer một công việc là một *thanh* s×N×t, phải trọn chiều j. Reducer khối vuông là một *khối* (N/g)³. Hai vật cùng “bóng” 8 ô trên hai mặt, nhưng thể tích (số phép nhân) là 4 so với 8. Hình này giải thích luôn tên “khối vuông”.

**lec02-s07-03 và s07-08: đặt tên u từ đầu và nói rõ nghĩa của H = 2N³/u.**

- s07-03, dòng Trực quan, thành: **“u = N/g = q/(2N): số phép nhân mỗi giá trị gửi đi dùng được. N³ phép nhân, mỗi phép cần 2 giá trị, mỗi giá trị dùng u lần: H = 2N³/u.”** Câu này nối thẳng với câu “N³ phép nhân, mỗi phép hai giá trị gửi riêng” ở s06-05, tức trường hợp u = 1.
- s07-08, dòng Trực quan, thành: **“u = N/g = √(q/2), lớn hơn q/(2N) của nhóm khi q < 2N². Công việc 1: 2N³/u; công việc 2: N²g = N³/u tổng bộ phận. Cộng lại: H = 3N³/u.”** Với dòng này, các nhãn đồ thị s07-09 đọc được ngay, và câu hỏi ở s07-08 có sẵn manh mối: u lớn hơn, nhưng phải trả thêm phần N³/u.

**lec02-s07-04: lời trỏ, mối nối, hiện dần.**

- Dưới mũi tên ⟹ cuối, thêm nhãn nhỏ **“Bài tập 02.5, cuối mạch”**. Dưới bất đẳng thức st, thêm **“Bài tập 02.8”**, cho khớp với s09-12.
- Trong ô phụ, dưới “lớn nhất khi s = t”, thêm **“s = t = N/g: đúng khối của nhóm hàng–cột”**.
- Đổi “phần hàng: bỏ” thành **“phần hàng: không tính trọn ô nào, vẫn chiếm q_ω”**.
- Đổi hộp “tổng ≤ q_ω” thành **“sN + tN ≤ q_ω”** và đặt sát hai ngoặc sN, tN.
- Hiện dần theo 5 lượt bấm:
  1. hình và dòng 1;
  2. dòng 2 cùng hộp sN + tN;
  3. ô phụ và bất đẳng thức st;
  4. hai dòng tổng;
  5. bước ⟹ và dòng N = 1000.

**lec02-s07-01: ba sửa nhỏ trên hình.**

- Đổi nhãn “a”, “b” thành **a₁₂**, **b₂₃**, cho khớp với s07-03.
- Đổi “cho phép q = 2·10⁴” thành **“nếu reducer chứa được q = 2·10⁴ thì sao?”**.
- Đổi hộp “4 ô riêng: 32” thành **“theo ô: 4 reducer × 8 = 32”**, đặt ngay dưới “8 + 8 = 16”, để thấy 16 < 32 vì hai ô cùng hàng dùng chung hàng của A.

### Ưu tiên 2: trình bày và trình tự

- **lec02-s07-02:**
  - thêm chú thích “▷ giữ i: một reducer nhận nhiều hàng” cạnh dòng “phát” của A;
  - thêm vào dòng Đầu vào “N = 4, g = 2: γ(3) = 2”.
- **lec02-s07-03:** tách lượt bấm 3 làm hai:
  - lượt 3: số của ví dụ (ρ = 2, q = 16, H = 64);
  - lượt 4, nhãn **“Tổng quát”**: g = 2N²/q, H = 4N⁴/q, cùng dòng u.
- **lec02-s07-06:**
  - đưa MAP-KHỐI-VUÔNG lên đầu cột trái, ngay dưới hàm điều phối; chuyển REDUCE-TỔNG-BỘ-PHẬN và MAP-ĐỒNG-NHẤT sang cột phải;
  - đưa “mỗi ô phát ((i,k), x_iĵk)” thành dòng 2 có đánh số;
  - thêm dòng tính đúng, đối xứng với s07-02: **“Ô (i,k): mỗi ĵ một tổng bộ phận ở reducer (γ(i), ĵ, γ(k)); công việc 2 cộng đủ g số.”**
- **lec02-s07-07:**
  - thêm dòng nhỏ “A = [1 2; 3 4], B = [5 6; 7 8] (mạch 6)”;
  - sửa câu kết thành: **“… cùng N = 4, q = 8: hai công việc 96 < một công việc 128 (đồ thị trang sau).”**
- **lec02-s07-09:**
  - ghi “2·10⁹” cạnh điểm theo ô; vẽ mũi tên nối ba điểm 2·10⁹ → 2·10⁸ → 3·10⁷, kèm nhãn “÷10”, “÷7”;
  - đổi nhãn đường liền thành **“một công việc: nhóm hàng–cột = cận dưới”**;
  - đổi nhãn vùng thành **“dưới cận: một công việc không tới được”**, chữ đứng, đậm hơn;
  - thêm vào bảng dòng **“nhóm hàng–cột: q = 8 buộc g = 4 = N, trùng theo ô”**, và ghi H của hai công việc thành **“64 + 32 = 96”**, để khớp với (1), (2) ở s07-08 và với s08-01.
- **lec02-s07-10:** cho lời giải và phần kiểm số hiện ở ⟨bấm 1⟩; sửa dấu chấm rớt dòng.

### Sắp lại trình tự (số trang không đổi)

Đưa **s07-04 lên ngay sau s07-01**:

s07-00 → s07-01 (bài toán, ví dụ) → **s07-04** (tính chất: cận dưới) → s07-02 → s07-03 → s07-05 → … → s07-10.

Khi đổi chỗ, sửa dòng cuối s07-04 thành **“lớn nhất khi s = t = N/g: chia hàng, cột thành g nhóm bằng nhau (trang sau); N = 1000, q = 2·10⁴: ρ ≥ 100”**. Như vậy “s = t” trở thành chính ý tưởng của nhóm hàng–cột, đúng chuỗi “tính chất → ý tưởng”. Câu đầu s07-05 vẫn làm cầu nối tốt.

Không thêm trang. Phần giảng giữ 72 trang, đúng trần.

---

## Chấm điểm

So với lần trước, phần ý đồ và phần cận dưới đã kể lại được gần trọn chỉ từ mặt trang. Nhưng vẫn còn những chỗ “không rút ra được từ trang chiếu”:
- vì sao khối vuông gửi ít hơn (s07-05);
- ý nghĩa của H = 2N³/u và 3N³/u (s07-08, s07-09);
- bước cuối của cận dưới tại s07-04.

Vì vậy mục Kể lại như sinh viên chưa đầy đủ, và ba tiêu chí có điều kiện chưa lên được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Claude CLI (thay Codex): mạch 1 "Dòng dữ liệu: đếm, mômen và cửa sổ", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec09-s01-01, lec09-s01-02, lec09-s01-03, lec09-s01-04, lec09-s01-05, lec09-s01-06, lec09-s01-07, lec09-s01-08, lec09-s01-09, lec09-s01-10, lec09-s01-11, lec09-s01-12, lec09-s01-13).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Dòng dữ liệu: đếm, mômen và cửa sổ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/1

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec09-s01-01, lec09-s01-02, lec09-s01-03, lec09-s01-04, lec09-s01-05, lec09-s01-06, lec09-s01-07, lec09-s01-08, lec09-s01-09, lec09-s01-10, lec09-s01-11, lec09-s01-12, lec09-s01-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 1 — "Dòng dữ liệu: đếm, mômen và cửa sổ" (lec09-s01-01 → lec09-s01-13)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ dựa vào chữ và hình trên 13 trang.*

### 1. Ý đồ của phần này

Dữ liệu đến thành dòng rất dài, ví dụ các yêu cầu web, mỗi yêu cầu mang một địa chỉ IP. Ta muốn trả lời các câu hỏi đếm: có bao nhiêu IP khác nhau, mỗi IP gửi bao nhiêu yêu cầu, và mỗi IP gửi bao nhiêu yêu cầu trong 10⁹ yêu cầu cuối. Đếm đúng thì tốn bộ nhớ lớn: 512 MiB, hoặc 125 MB cho mỗi IP (lec09-s01-05). Vì vậy câu hỏi là: nhớ ít hơn nhiều thì sai bao nhiêu? Phần này đi từ bảng chi phí đếm đúng, sang một dòng 15 phần tử với bốn câu hỏi, rồi định nghĩa tần suất và mômen. Sau đó nó đặc tả hai bài toán. Bài toán "đếm trên toàn dòng" có ví dụ là hai dòng cùng d nhưng khác F₂, và có trang ứng dụng. Bài toán "đếm bit 1 trong cửa sổ trượt" có ví dụ là cửa sổ 8 bit trên dòng bit của a, và cũng có trang ứng dụng.

Những chỗ tôi **không rút ra được từ trang chiếu**:
- **lec09-s01-05**: Ba hàng của bảng ứng với đại lượng nào thì không thấy. Chỉ đến lec09-s06-02 mới biết hàng 1 là F₀, hàng 2 là f_u, hàng 3 là y_k. Trang cũng không cho biết "ít hơn nhiều" là cỡ nào: KB, hay vài trăm bit?
- **lec09-s01-06 / lec09-s01-08**: Không biết vì sao phải tính "tổng bình phương số lần" (F₂). Câu này không ứng với yêu cầu nào trên lec09-s01-05. Trang ứng dụng lec09-s01-10 cũng không có hàng nào cho F₂.
- **lec09-s01-08**: "Sai quá mức cho trước" thì "mức" là gì: sai tuyệt đối, sai tương đối hay lệch bao nhiêu lần? "Xác suất ≤ δ" thì xác suất lấy theo cái gì: theo dữ liệu hay theo phép chọn ngẫu nhiên của thuật toán?
- **lec09-s01-11**: Bài toán cửa sổ có xác suất thất bại δ như bài toán toàn dòng không? Tôi không biết bảo đảm ở đây là chắc chắn hay chỉ có xác suất. Đến lec09-s06-01 mới đọc được chữ "chắc chắn".

### 2. Các phương pháp xuất hiện

Mạch 1 chưa có thuật toán chính. Các phương pháp ở đây là những cách đếm đúng dùng làm mốc, cùng tên vài cấu trúc gần đúng.

| Phương pháp (trang) | Ý tưởng / cách chạy kể bằng lời | Vì sao giải được / khác cách trước | Chỗ hổng |
|---|---|---|---|
| Vectơ 2³² bit (lec09-s01-05, s01-08) | Mỗi địa chỉ IPv4 có một bit. Gặp IP nào thì bật bit của IP đó. Cuối cùng đếm số bit đã bật. | Đếm đúng F₀ dù dòng dài bao nhiêu. | Cách dùng bit không ghi trên trang. Sinh viên phải tự biết IPv4 có 2³² địa chỉ. |
| Bảng băm d phần tử (lec09-s01-08) | Lưu mọi phần tử đã gặp, cuối cùng đếm kích thước bảng. | Tốn bộ nhớ theo d thay vì theo cả vũ trụ. | Chi phí tính bằng bit không ghi, nên không so được với 2³² bit. |
| Một bộ đếm 30 bit mỗi IP (lec09-s01-05) | Gặp IP nào thì cộng 1 vào bộ đếm của IP đó. | Đếm đúng f_u. | **Không rút ra được** vì sao đủ 30 bit (độ dài dòng không ghi) và tổng bộ nhớ cho mọi IP là bao nhiêu. |
| Nhớ 10⁹ bit mỗi IP (lec09-s01-05) | Nhớ từng vị trí trong cửa sổ có phải IP này không. Khi trượt thì bỏ bit cũ nhất, thêm bit mới. | Biết bit nào rời cửa sổ. | Trên lec09-s01-05, **không rút ra được** vì sao cần nhớ vị trí. Lý do chỉ hiện ra ở lec09-s01-12. |
| Bộ đếm tổng (lec09-s01-12) | Chỉ cộng mỗi khi gặp bit 1. | Sai trên cửa sổ: khi bit 9 rời đi, y₈ giảm từ 3 xuống 2 mà tổng vẫn là 5. | Kể lại được. Đây là trang có tính phản ví dụ tốt nhất mạch. |
| Flink ProcessWindowFunction / AggregateFunction (lec09-s01-13) | Cách thứ nhất lưu mỗi phần tử 86 400 lần. Cách thứ hai giữ một giá trị cho mỗi cửa sổ, tức 86 400 giá trị. | Cho thấy đếm đúng trên cửa sổ trượt rất tốn. | **Không rút ra được**: 86 400 = số giây trong một ngày = số cửa sổ chồng nhau chứa cùng một phần tử. Cũng không rõ 86 400 tính cho mỗi khóa hay cho toàn hệ. |
| HyperLogLog, HLL++, Count-Min (lec09-s01-10) | Chỉ có tên. HyperLogLog được mô tả là "mỗi nhóm giá trị băm một Flajolet–Martin". | Không biết chúng tiết kiệm bao nhiêu, sai bao nhiêu. | **Không rút ra được** vai trò bằng số. Tên Flajolet–Martin chưa được dạy. |
| Trọng số giảm theo tuổi (lec09-s01-13) | Dữ liệu càng cũ càng nhẹ. | Khác cửa sổ trượt chỗ nào thì không thấy. | **Không rút ra được** quan hệ với bài toán đếm bit 1. Bài toán này chưa được đặc tả ở mạch 1. |

### 3. Các công thức chính

- **⌈log₂(r+1)⌉ bit (lec09-s01-02)**: số bit cần để ghi mọi số từ 0 đến r. Kể lại được, nhưng trang không cho thấy nó dẫn tới con số "30 bit" ở lec09-s01-05.
- **Cận hợp, nhân xác suất, Markov (lec09-s01-02)**: đọc được ký hiệu. **Không rút ra được** mỗi công thức dùng vào việc gì và dùng ở đâu. Thêm nữa, đẳng thức Pr[A∩B] = Pr[A]Pr[B] được viết như luôn đúng, thiếu điều kiện "A, B độc lập".
- **F_p = Σ_u f_u^p (lec09-s01-07)**: (1) f_u đếm số vị trí mang u. (2) Bậc p quyết định phần tử lặp nhiều nặng tới đâu. Tổng chạy trên mọi u trong vũ trụ. Bảng nối rất tốt với dòng 15 phần tử: 4, 15, 59. Dòng "phần của a: 1/4, 5/15, 25/59" cho thấy bậc cao làm nổi phần tử lặp. **Không rút ra được** vì sao quy ước 0⁰ = 0. Lý do là để phần tử không xuất hiện không bị tính vào F₀, nhưng trang không nói.
- **F₂ = 10² + 10·9² = 910, F₂ = 90² + 10·1² = 8 110 (lec09-s01-09)**: mỗi phần tử là một hình vuông có cạnh bằng tần suất. Số hình là F₀, bề rộng là F₁, diện tích là F₂. Kể lại được trọn vẹn. **Không rút ra được** vì sao người dùng cần tách hai dòng này.
- **ŷ_k, y_k (lec09-s01-11)**: y_k là số bit 1 trong k vị trí cuối, ŷ_k là ước lượng của nó. "Sai tương đối chặn trước" không có công thức, chẳng hạn |ŷ_k − y_k| ≤ ε·y_k.

## Kiểm trình tự NT-DSFA-14

| Bước | Toàn dòng | Cửa sổ | Nhận xét |
|---|---|---|---|
| Bài toán | lec09-s01-08 | lec09-s01-11 | Có, nhưng trang toàn dòng gộp ba đại lượng (F₀, F₂, f_u) |
| Ví dụ | lec09-s01-06 (trước bài toán), lec09-s01-09 (chỉ F₂) | lec09-s01-12 | Ví dụ minh họa giá trị đúng, không minh họa đầu ra gần đúng |
| Ứng dụng | lec09-s01-10 | lec09-s01-13 | Mỗi bài toán nêu đúng một lần ✓. Nội dung có lệch (xem dưới) |
| Tính chất | để sang lec09-s02-01/02 | để sang lec09-s04-01 | Vẫn đứng sau ứng dụng, chấp nhận được |
| Bài tập cuối mạch | — | — | **Thiếu** |

Các chỗ lệch:
1. **lec09-s01-02** đặt các công cụ xác suất trước khi có bài toán, và không gắn với chỗ dùng. Thực ra công cụ chỉ dùng ở lec09-s02-10 (cận hợp, độc lập) và lec09-s03-16 (Markov). Trang này cũng thiếu điều kiện độc lập.
2. **lec09-s01-06** là ví dụ nhưng đứng trước định nghĩa (lec09-s01-07) và bài toán (lec09-s01-08). Có thể giữ nếu đổi vai thành "vấn đề thu nhỏ" và nối rõ với lec09-s01-05.
3. **lec09-s01-08 → s01-09 → s01-10**: chu trình bài toán → ví dụ → ứng dụng không khớp cho từng đại lượng. F₂ có ví dụ (s01-09) nhưng không có ứng dụng. F₀ và f_u có ứng dụng nhưng chỉ được ví dụ bằng một con số trên lec09-s01-06.
4. **lec09-s01-09 và lec09-s01-12** là ví dụ của *đại lượng*, chưa phải ví dụ của *bài toán*. Không trang nào cho thấy một đầu ra gần đúng "đạt" trông ra sao, hay δ nghĩa là gì trên số liệu.
5. **lec09-s01-13** chưa nêu vai trò của thuật toán đếm cửa sổ gần đúng trong một hệ thống thật. Hai hàng Flink nói về *chi phí của đếm đúng*, tức là động cơ hay tính chất, không phải ứng dụng. Hàng "nhân Linux" là ứng dụng của cửa sổ suy giảm (mạch 5), một bài toán chưa được đặc tả, trong khi lec09-s01-03 hứa "hai bài toán". Cột "Cửa sổ" ghi "tải trung bình" và cột "Cách làm" lẫn chi phí với phương pháp nên không cùng loại.
6. **Thiếu bài tập cuối mạch.** Mạch 2–5 đều có (s02-12, s03-17, s04-12, s05-07), riêng mạch 1 không có.

## Đề xuất (theo thứ tự ưu tiên)

**Ngân sách trang.** Đếm từ tệp: mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang**, đã chạm trần NT-DSFA-16 (mạch 7 là bài tập trên lớp). Đề xuất dưới đây chỉ thêm **một** trang (bài tập cuối mạch) và **bỏ lec09-s01-02** để bù. Mọi thay đổi khác làm ngay trên trang có sẵn.

1. **lec09-s01-05 — làm "lời hứa" có hình, khép vòng với lec09-s06-01.**
   - Thay bảng chữ bằng hình thanh trên trục log (bit), cùng kiểu với lec09-s06-01.
   - Ba hàng:
     - IPv4 khác nhau: thanh 2³² bit.
     - Lượt của mỗi IP: thanh "tới 2³² × 30 bit ≈ 15 GiB nếu mọi IP xuất hiện", chú thích "30 bit = ⌈log₂(10⁹+1)⌉, dòng 10⁹ yêu cầu". Dòng này lấy từ lec09-s01-02.
     - 10⁹ lượt cuối: thanh 10⁹ bit mỗi IP, chú thích "nhớ từng vị trí: xem trang 12".
   - Mỗi hàng có một thanh mờ ghi "?" cho cấu trúc gần đúng. Lec09-s06-01 sẽ điền 147 bit / 14 000 ô / 2 130 bit.
   - Thêm cột nhỏ "đại lượng" hiện dần: F₀, f_u, y_k.

2. **lec09-s01-06 — làm cho cả bốn câu hỏi đều có hình.**
   - Bấm 1: tô bốn phần tử bằng bốn màu, đáp số = số màu = 4.
   - Bấm 2: viền các ô a (như hiện nay).
   - Bấm 3: bên phải hiện bốn hình vuông 5×5, 4×4, 3×3, 3×3 xếp trên đường đáy, ghi "diện tích 59". Hình này báo trước ẩn dụ ở lec09-s01-09.
   - Bấm 4: ngoặc 8 vị trí cuối.
   - Gắn nhãn mờ "↔ hàng 1 / 2 / 3 trang trước" cạnh câu 1, 2, 4.
   - Cạnh câu 3 ghi một dòng động cơ: "đo mức dồn: 15 lần một phần tử cho 225, mười lăm phần tử khác nhau cho 15".

3. **lec09-s01-07** — thêm vế giải thích quy ước: "0⁰ = 0: phần tử không xuất hiện không được đếm vào F₀". Thêm dòng cuối: "Câu 1, 2, 3 của trang 6 là F₀, f_a, F₂."

4. **lec09-s01-08 — nói rõ "mức" và "δ" bằng hình.**
   - Hình: trục số quanh giá trị đúng d = 4 của dòng 15 phần tử, có một dải chấp nhận được tô màu.
   - Trên trục là 100 chấm, mỗi chấm là một lần chạy với một hàm băm khác nhau. Có một chấm rơi ra ngoài dải, chú thích "δ = 0,01: tối đa 1 lần trong 100 ra ngoài; dòng cố định, ngẫu nhiên nằm ở hàm băm thuật toán tự chọn".
   - Thêm hai dòng về dạng sai: "F₀: không lệch quá λ lần; f_u: không thừa quá một phần nhỏ của r". Ghi chú: "chi tiết ở mạch 2, 3".

5. **lec09-s01-09 — biến thành ví dụ của bài toán, không chỉ của đại lượng.**
   - Thêm một dải dưới hình: hai khoảng ±10% là [819; 1 001] và [7 299; 8 921] không chồng nhau, chú thích "ước lượng gần đúng vẫn tách được hai dòng".
   - Thêm một câu nối với IP: "dòng phải: một IP chiếm 90% yêu cầu, dấu hiệu tấn công hoặc khóa nóng".

6. **lec09-s01-10 — thêm vai trò bằng số và thêm hàng F₂.**
   - Thêm cột "Bộ nhớ, sai số". Ví dụ cho Redis HyperLogLog: khoảng 12 KB mỗi khóa, sai chuẩn khoảng 0,81% (tác giả nên đối chiếu với tài liệu Redis).
   - Thêm hàng F₂: "kích thước tự nối (self-join), đo độ lệch khóa trong tối ưu truy vấn / giám sát mạng". Nên ghi rõ đây là ứng dụng nghiên cứu (Alon–Gibbons–Matias–Szegedy) nếu không có sản phẩm phổ biến.
   - Câu HyperLogLog nên có mốc trỏ: "PFMERGE gộp hai ngày = lấy max, xem mạch 2".

7. **lec09-s01-11** — thêm công thức |ŷ_k − y_k| ≤ ε·y_k và một dòng so sánh: "Khác bài toán toàn dòng: không có δ, bảo đảm chắc chắn." Nếu mạch 5 được xem là biến thể (vòng rút gọn) của bài toán cửa sổ, ghi thêm: "Biến thể: trọng số giảm theo tuổi thay cho biên cứng (mạch 5)."

8. **lec09-s01-12** — thêm hai lượt bấm:
   - Bấm 4: "Đầu ra chấp nhận với sai 50%: ŷ₈ ∈ [1,5; 4,5] khi y₈ = 3."
   - Bấm 5, nêu mâu thuẫn để dẫn sang DGIM: "Nhớ vị trí mọi bit 1 tốn tới N bit; muốn ít hơn nhiều thì chỉ nhớ vị trí *thô*", kèm mốc trỏ sang lec09-s04-01/02.

9. **lec09-s01-13 — sửa bảng ứng dụng.**
   - Dồn hai hàng Flink thành một hàng "chi phí đếm đúng", chú thích "1 ngày = 86 400 giây: mỗi phần tử thuộc 86 400 cửa sổ chồng nhau". Có thể thêm hình nhỏ: ba khung lệch nhau 1 giây phủ cùng một phần tử.
   - Thêm một hàng về vai trò của đếm cửa sổ gần đúng: giới hạn tốc độ (rate limiting) theo cửa sổ trượt, đếm lượt của một IP trong một phút hay một giờ cuối. Có thể nêu cách Cloudflare công bố xấp xỉ cửa sổ trượt bằng hai bộ đếm; tác giả nên kiểm nguồn.
   - Giữ hàng Linux nhưng ghi rõ "cửa sổ suy giảm, mạch 5".
   - Đổi tiêu đề cột cho nhất quán: Hệ thống | Đếm gì trong cửa sổ | Đếm đúng tốn / cách gần đúng.

10. **Bỏ lec09-s01-02, thêm "Bài tập: đặt tên đại lượng" vào cuối mạch (sau lec09-s01-13).**
    - Nội dung lec09-s01-02 chuyển đi: dòng ⌈log₂(r+1)⌉ sang lec09-s01-05; ký hiệu dòng trên 𝒰 sang lec09-s01-07; cận hợp và độc lập (có ghi điều kiện) thành dòng "Nhắc lại" trên lec09-s02-10; Markov sang lec09-s03-16.
    - Trang bài tập mới: "Cửa hàng trực tuyến: (i) số sản phẩm khác nhau bán hôm nay; (ii) số lần bán sản phẩm X từ đầu năm; (iii) số lần bán X trong 1 giờ cuối. Mỗi câu là F₀, f_u hay y_k; toàn dòng hay cửa sổ; đếm đúng tốn bao nhiêu?"
    - Ngữ cảnh khác IP nên không trùng lec09-s06-02, và chỉ cần kiến thức mạch 1.

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,0 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

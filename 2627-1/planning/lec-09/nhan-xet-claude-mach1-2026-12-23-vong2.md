# Nhận xét của Claude CLI (thay Codex): mạch 1 "Dòng dữ liệu: đếm, mômen và cửa sổ", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 13 trang (lec09-s01-01, lec09-s01-02, lec09-s01-03, lec09-s01-04, lec09-s01-05, lec09-s01-06, lec09-s01-07, lec09-s01-08, lec09-s01-09, lec09-s01-10, lec09-s01-11, lec09-s01-12, lec09-s01-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Dòng dữ liệu: đếm, mômen và cửa sổ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét mạch 1, bản sau chỉnh sửa: "Dòng dữ liệu: đếm, mômen và cửa sổ" (lec09-s01-01 → lec09-s01-13)

## Kể lại như sinh viên

*Tôi là sinh viên lần đầu học phần này và chỉ dựa vào chữ và hình trên 13 trang.*

### 1. Ý đồ của phần này

Dữ liệu đến thành một dòng rất dài, ví dụ các yêu cầu web, mỗi yêu cầu mang một địa chỉ IP. Ta muốn biết ba điều. Có bao nhiêu IP khác nhau (F₀)? Một IP gửi bao nhiêu yêu cầu (f_u)? Một IP gửi bao nhiêu yêu cầu trong 10⁹ yêu cầu cuối (y_k)? Đếm đúng thì tốn: 512 MiB, một bộ đếm 30 bit cho mỗi IP, và 125 MB cho mỗi IP (lec09-s01-05). Vì vậy câu hỏi của cả bài là: nếu nhớ ít hơn nhiều thì sai bao nhiêu?

Phần này đi theo thứ tự sau:
- Bảng chi phí đếm đúng (lec09-s01-05).
- Dòng 15 phần tử với bốn câu hỏi (lec09-s01-06).
- Định nghĩa tần suất và mômen (lec09-s01-07).
- Bài toán thứ nhất, đếm trên toàn dòng (lec09-s01-08), với ví dụ (lec09-s01-09) và ứng dụng (lec09-s01-10).
- Bài toán thứ hai, đếm bit 1 trong cửa sổ trượt (lec09-s01-11), với ví dụ (lec09-s01-12) và ứng dụng (lec09-s01-13).

Những chỗ tôi **không rút ra được từ trang chiếu**:
- **lec09-s01-05**:
  - Tôi không biết vì sao đủ 30 bit. Trang không nói dòng dài bao nhiêu, nên tôi không áp được công thức ⌈log₂(r+1)⌉ ở lec09-s01-02.
  - "Mỗi IP một bộ đếm 30 bit" nghe rất rẻ. Trang không nhân lên thành tổng cho mọi IP, nên tôi không thấy hàng này tốn ở đâu.
  - Hàng 3 chỉ ghi "trong 10⁹ yêu cầu cuối". Đọc riêng hàng này thì đáp số là 10⁹. Phải tự hiểu là "yêu cầu của một IP trong 10⁹ yêu cầu cuối".
  - Tôi không biết "ít hơn nhiều" là cỡ nào.
- **lec09-s01-06, lec09-s01-08, lec09-s01-09**: Tôi không biết vì sao cần F₂.
  - Trang ghi "mức dồn" và "chỉ F₂ tách hai dòng". Nhưng tách hai dòng để làm gì thì không có.
  - lec09-s01-05 không có hàng F₂. lec09-s01-10 cũng không có ứng dụng nào của F₂.
- **lec09-s01-08**: Trang ghi "lệch quá λ lần, thừa quá một lượng". Tôi không biết dạng sai nào dùng cho đại lượng nào trong F₀, F₂, f_u. Tôi cũng không biết "một lượng" lớn cỡ nào, và δ trông ra sao trên số liệu.
- **lec09-s01-11**: Tôi không biết bảo đảm ở đây là chắc chắn hay chỉ đúng với xác suất ≥ 1 − δ như ở lec09-s01-08.
- **lec09-s01-10**: Cấu trúc gần đúng tiết kiệm được bao nhiêu và sai bao nhiêu thì không có. "HyperLogLog: mỗi nhóm giá trị băm một Flajolet–Martin" dùng một tên chưa được dạy.
- **lec09-s01-13**:
  - Trang không cho thấy thuật toán cửa sổ *gần đúng* làm gì trong hệ thống thật.
  - Tôi không biết AggregateFunction làm gì.
  - Hàng "nhân Linux · suy giảm theo tuổi · một truy hồi" không liên quan gì tới việc đếm bit 1. Tôi cũng không biết "truy hồi" là gì.

### 2. Các phương pháp xuất hiện

Mạch 1 chưa có thuật toán chính. Các phương pháp ở đây là những cách đếm đúng dùng làm mốc, cùng tên một số cấu trúc gần đúng.

| Phương pháp (trang) | Ý tưởng và cách chạy, kể bằng lời | Vì sao giải được, khác cách trước ở đâu | Chỗ hổng |
|---|---|---|---|
| Vectơ 2³² bit (lec09-s01-05) | Mỗi địa chỉ IPv4 có một bit. Gặp IP nào thì bật bit của IP đó. Cuối cùng đếm số bit đã bật. | Đếm đúng F₀ dù dòng dài bao nhiêu. | Cách dùng bit không ghi trên trang, tôi phải đoán từ con số 2³². |
| Bộ đếm cho mỗi IP (lec09-s01-05) | Gặp IP nào thì cộng 1 vào bộ đếm của IP đó. | Đếm đúng f_u. | **Không rút ra được** vì sao là 30 bit và tổng bộ nhớ là bao nhiêu. |
| Nhớ 10⁹ bit cho mỗi IP (lec09-s01-05, s01-12) | Đổi dòng thành dòng bit (a ↦ 1). Nhớ từng bit trong cửa sổ. Khi cửa sổ trượt thì bỏ bit cũ nhất. | Biết được bit nào rời cửa sổ. | Kể lại được nhờ lec09-s01-12. |
| Bộ đếm tổng (lec09-s01-12) | Gặp bit 1 thì cộng 1. | Sai trên cửa sổ: bit 9 rời đi thì y₈ giảm từ 3 xuống 2, mà tổng vẫn là 5. | Kể lại được. Đây là trang làm tốt nhất của mạch. |
| Flink ProcessWindowFunction / AggregateFunction (lec09-s01-13) | Một ngày có 86 400 giây, nên có 86 400 cửa sổ chồng nhau. Cách thứ nhất lưu một bản của mỗi phần tử trong mỗi cửa sổ. Cách thứ hai giữ một giá trị cho mỗi cửa sổ. | Cho thấy đếm đúng trên cửa sổ trượt rất tốn. | Nay đã hiểu được con số 86 400. **Không rút ra được** AggregateFunction làm gì, và 86 400 tính cho mỗi khóa hay cho toàn hệ. |
| HyperLogLog, HLL++, Count-Min (lec09-s01-10) | Chỉ có tên. | — | **Không rút ra được** nó tiết kiệm bao nhiêu và sai bao nhiêu. |
| Suy giảm theo tuổi (lec09-s01-13) | — | — | **Không rút ra được**. Bài toán này chưa được đặc tả ở mạch 1. |

### 3. Các công thức chính

- **⌈log₂(r+1)⌉ bit (lec09-s01-02)**: số bit cần để ghi mọi số từ 0 đến r. Kể lại được, nhưng trang không cho thấy công thức này dẫn tới con số "30 bit" ở lec09-s01-05.
- **Cận hợp, xác suất của A∩B, Markov (lec09-s01-02)**: nay đã có điều kiện "A, B độc lập". Nhưng **không rút ra được** mỗi công thức dùng vào việc gì.
- **F_p = Σ_u f_u^p (lec09-s01-07)**: kể lại được trọn vẹn.
  - (1) f_u đếm số vị trí mang u. (2) Bậc p quyết định phần tử lặp nhiều nặng tới đâu.
  - Quy ước 0⁰ = 0 có lý do: phần tử không xuất hiện thì góp 0, nên F₀ = d và F₁ = r.
  - Bảng cho 4, 15, 59. Phần của a là 1/4, 5/15, 25/59, tăng theo bậc.
- **910 và 8 110 (lec09-s01-09)**: mỗi phần tử là một hình vuông có cạnh bằng tần suất. Số hình là F₀, bề rộng là F₁, diện tích là F₂. Kể lại được. Tách hai dòng để làm gì thì **không rút ra được**.
- **Bảo đảm của bài toán toàn dòng (lec09-s01-08)**: λ là hệ số lệch, δ là xác suất thất bại, ngẫu nhiên nằm ở thuật toán. "Một lượng" có cỡ bao nhiêu, và dạng sai nào ứng với F₂, thì **không rút ra được**.
- **|ŷ_k − y_k| ≤ ε·y_k (lec09-s01-11)**: sai tuyệt đối không quá một phần ε của đáp số đúng. Kể lại được. Nhưng trang không có số ε nào, và không nói bảo đảm là chắc chắn hay có xác suất.

---

## Đề xuất lần trước đã thực hiện đến đâu

| # | Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|---|
| 1 | lec09-s01-05: vẽ thanh trên trục log, cột đại lượng, chú thích 30 bit, thanh "?" | **Một phần**: chỉ thêm cột *Đại lượng* | Cột F₀ / f_u / y_k sửa đúng lỗi ánh xạ lớn nhất của lần trước. Phần còn lại vẫn thiếu: hàng 2 vẫn gây hiểu lầm, chưa có thước đo cho "ít hơn nhiều", và trang chưa đối xứng với lec09-s06-01. Ở lec09-s06-01, hàng 2 ghi "tới 2³² bộ đếm", khác cách ghi ở lec09-s01-05. |
| 2 | lec09-s01-06: hình cho cả bốn câu hỏi, nhãn nối với các hàng ở s01-05, động cơ của F₂ | **Một phần nhỏ**: thêm "(mức dồn)" và dòng "Câu cuối cần vị trí." | "Câu cuối cần vị trí" là câu dẫn tốt sang lec09-s01-12. Nhưng "mức dồn" chỉ là một cái tên, chưa phải lý do. Câu 1 và câu 3 vẫn chỉ là con số, chưa có hình. |
| 3 | lec09-s01-07: lý do của 0⁰ = 0; nối các câu ở trang 6 với F₀, f_a, F₂ | **Đã làm phần lớn** | Câu "u không gặp góp 0, nên F₀ = d; F₁ = r" làm tốt. Cột a được viền đậm, nên có gợi ý thị giác nối với các ô a ở s01-06. Chưa có dòng ánh xạ câu ↔ đại lượng. |
| 4 | lec09-s01-08: hình về dải chấp nhận và δ; ghi rõ dạng sai | **Một phần**: thêm λ và câu "Ngẫu nhiên ở thuật toán." | Đúng hướng. Còn thiếu hình, thiếu ánh xạ từ đại lượng sang dạng sai, và "một lượng" vẫn mơ hồ. Lỗi mới: trang hứa bảo đảm λ/δ cho F₂, trong khi mạch 3 chỉ chứng minh AMS *không chệch* (lec09-s03-09, s06-02). |
| 5 | lec09-s01-09: thêm dải ±10% và câu nối với IP | **Chưa làm** | — |
| 6 | lec09-s01-10: cột bộ nhớ và sai số, hàng F₂, trỏ sang mạch 2 | **Chưa làm** | — |
| 7 | lec09-s01-11: công thức sai, câu "chắc chắn, không có δ", biến thể suy giảm | **Một phần**: thêm công thức | Công thức |ŷ_k − y_k| ≤ ε·y_k làm tốt. Chưa có câu so sánh với δ, chưa có biến thể suy giảm. |
| 8 | lec09-s01-12: lượt bấm 4 (đầu ra chấp nhận được) và 5 (nhớ vị trí thô) | **Chưa làm** | Hình ba hàng r = 15, 16, 17 vẫn rất tốt. |
| 9 | lec09-s01-13: dồn hai hàng Flink, thêm vai trò của đếm cửa sổ gần đúng, gắn nhãn hàng Linux | **Một phần**: thêm chú thích 86 400 và đổi tiêu đề cột | Con số 86 400 nay đã hiểu được. Vấn đề chính vẫn còn: trang nói về chi phí đếm đúng, không nói về ứng dụng. Hàng Linux vẫn lạc chỗ, và ô "một truy hồi" không trả lời cột "Đếm đúng tốn". |
| 10 | Bỏ lec09-s01-02, thêm bài tập cuối mạch | **Chưa làm**, chỉ sửa điều kiện độc lập trên lec09-s01-02 | Mạch 1 vẫn là mạch duy nhất không có bài tập. |

**Tóm lại:** đã sửa các lỗi chữ và ký hiệu: cột đại lượng, quy ước 0⁰, điều kiện độc lập, công thức ε, chú thích 86 400. Gần như mọi đề xuất về **hình** và **số liệu cho bảo đảm** thì chưa làm (đề xuất 1, 2, 4, 5, 6, 8). Đây chính là những chỗ sinh viên vẫn không tự kể lại được.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ là mạch mở đầu. Với nó, trình tự cần có là: bài toán → ví dụ → ứng dụng, cho mỗi bài toán, rồi bài tập cuối mạch. Tính chất của bài toán (cận dưới của đếm đúng) được chứng minh ở lec09-s02-01/02 và lec09-s04-01. Các trang đó đứng sau ứng dụng, nên vẫn đúng thứ tự.

| Bước | Toàn dòng | Cửa sổ | Nhận xét |
|---|---|---|---|
| Bài toán | lec09-s01-08 | lec09-s01-11 | Toàn dòng gộp ba đại lượng với ba kiểu bảo đảm khác nhau. |
| Ví dụ | lec09-s01-06 (trước bài toán), lec09-s01-09 (chỉ F₂) | lec09-s01-12 | Ví dụ cho giá trị *đúng*, chưa cho thấy đầu ra *gần đúng* nào được chấp nhận. |
| Ứng dụng | lec09-s01-10 | lec09-s01-13 | Mỗi bài toán có một trang ✓, nhưng nội dung còn lệch (xem dưới). |
| Bài tập cuối mạch | — | — | **Thiếu** |

Các chỗ lệch:
1. **lec09-s01-02** đặt công cụ xác suất trước bài toán và không gắn với chỗ dùng. Các công cụ này chỉ dùng ở lec09-s02-10 và lec09-s03-16.
2. **lec09-s01-06** là ví dụ nhưng đứng trước định nghĩa (s01-07) và bài toán (s01-08). Có thể chấp nhận nếu xem trang này là "vấn đề thu nhỏ". Khi đó cần nhãn nối mỗi câu hỏi với một hàng của lec09-s01-05.
3. **F₂ thiếu một mắt xích.** F₂ có ở bài toán (s01-08) và ví dụ (s01-09), nhưng không có ở vấn đề trung tâm (s01-05) hay ứng dụng (s01-10). Bảo đảm hứa cho F₂ ở s01-08 cũng không khớp với điều mạch 3 chứng minh.
4. **lec09-s01-09 và s01-12** là ví dụ của *đại lượng*, chưa phải ví dụ của *bài toán*. Không trang nào cho thấy với λ, δ hay ε cụ thể thì một đầu ra "đạt" trông ra sao.
5. **lec09-s01-13** chưa nêu vai trò của thuật toán cửa sổ *gần đúng* trong hệ thống thật. Hai hàng Flink nói về chi phí đếm đúng, tức là động cơ. Hàng Linux là ứng dụng của cửa sổ suy giảm, mà bài toán đó chưa được đặc tả ở mạch 1.
   - Theo quy tắc "ứng dụng nêu một lần cho mỗi bài toán ở mạch 1", bài toán phần tử phổ biến (lec09-s05-03) chưa có ứng dụng ở đâu.
   - Cách sửa: đặc tả nó thành biến thể của bài toán cửa sổ trên lec09-s01-11. Điều này cũng khớp với lec09-s01-04, nơi mạch 5 nằm dưới nhóm "Trong cửa sổ", và với lời hứa "hai bài toán" ở lec09-s01-03.
6. **Thiếu bài tập cuối mạch.** Các mạch 2–5 đều có bài tập (s02-12, s03-17, s04-12, s05-07).

---

## Đề xuất còn lại (theo thứ tự ưu tiên)

**Ngân sách trang.** Mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = 72 trang, đã chạm trần NT-DSFA-16. Chỉ đề xuất **thêm một trang** (bài tập) và **bỏ lec09-s01-02** để bù. Mọi sửa khác làm trên các trang có sẵn.

1. **lec09-s01-08: cho bảo đảm một hình, và sửa lời hứa cho F₂.** Đây là lỗ hổng lớn nhất còn lại. Trang đang trống hơn một nửa nên có chỗ cho hình.
   - Thêm bảng ba hàng *Đại lượng | Dạng sai | Ví dụ trên dòng 15 phần tử*:
     - F₀ = 4: lệch quá λ lần, xác suất ≤ δ.
     - f_a = 5: chỉ thừa, không thiếu; thừa quá một phần của r với xác suất ≤ δ (mạch 3).
     - F₂ = 59: **không chệch**, tức trung bình nhiều lần chạy bằng 59. Ghi như vậy cho khớp với lec09-s03-09.
   - Hình: trục log từ 1 tới 32, vạch d = 4, dải mở (1; 16) ứng với λ = 4 tô xanh.
     - Năm chấm 4, 2, 8, 16, 4 là năm lần chạy với năm hàm băm. Đây là số liệu sinh viên sẽ gặp ở lec09-s02-12.
     - Chấm 16 nằm đúng mép nên ở ngoài dải, tô đỏ.
     - Chú thích: "dòng cố định; mỗi chấm một lần rút hàm băm; δ là tỉ lệ chấm đỏ khi chạy rất nhiều lần".
2. **lec09-s01-05: dùng lại hình của lec09-s06-01, để vòng mở đầu và tổng kết khép kín.**
   - Ba khung chung một trục log, đúng như lec09-s06-01, nhưng thanh của cấu trúc gần đúng để mờ và ghi "?".
   - Hàng 2 sửa thành "tới 2³² bộ đếm × 30 bit ≈ 15 GiB", chú thích "30 = ⌈log₂(10⁹+1)⌉, dòng 10⁹ yêu cầu". Như vậy lec09-s01-02 không cần nữa cho dòng này.
   - Hàng 3 ghi đủ "yêu cầu *của một IP* trong 10⁹ yêu cầu cuối".
3. **lec09-s01-06: hình cho bốn câu và động cơ của F₂.**
   - Bấm 1: tô bốn phần tử bằng bốn màu, số màu là 4.
   - Bấm 3: bên phải hiện bốn hình vuông cạnh 5, 4, 3, 3, ghi "diện tích 25 + 16 + 9 + 9 = 59". Hình này báo trước ẩn dụ hình vuông ở lec09-s01-09.
   - Cạnh các câu 1, 2, 4 ghi nhãn mờ "↔ hàng 1 / 2 / 3 trang trước". Cạnh câu 3 ghi "mới: đo mức dồn".
4. **lec09-s01-09 và s01-10: trả lời câu hỏi "F₂ để làm gì".**
   - Dưới hình ở s01-09 thêm một dải: khoảng ±10% của hai dòng là [819; 1 001] và [7 299; 8 921], không chồng nhau, chú thích "ước lượng gần đúng vẫn tách được hai dòng".
   - Thêm câu "dòng phải: một IP chiếm 90% yêu cầu, dấu hiệu tấn công hay khóa nóng".
   - Ở s01-10 thêm hàng F₂: ước lượng kích thước tự nối, hay độ lệch khóa, trong tối ưu truy vấn. Nếu không có sản phẩm phổ biến thì ghi rõ nguồn là bài báo AMS. Tác giả nên kiểm nguồn.
5. **lec09-s01-10: vai trò bằng số.**
   - Thêm cột "Nhớ · sai". Ví dụ: Redis HyperLogLog khoảng 12 KB mỗi khóa, sai chuẩn khoảng 0,81%, so với 512 MiB nếu đếm đúng. Tác giả nên đối chiếu tài liệu Redis.
   - Ghi mốc trỏ "Flajolet–Martin: mạch 2; Count-Min: mạch 3" và "PFMERGE: lấy max, xem lec09-s02-08".
6. **lec09-s01-11 và s01-12: số hóa ε và bắc cầu sang DGIM.**
   - s01-11 thêm hai dòng:
     - "Bảo đảm chắc chắn, không có δ (khác trang 8)".
     - "Biến thể: trọng số giảm theo tuổi thay cho biên cứng (mạch 5)".
   - s01-12 thêm hai lượt bấm:
     - Bấm 4: "ε = 1/2: chấp nhận ŷ₈ ∈ [1,5; 4,5] ở r = 15, 16 và ŷ₈ ∈ [1; 3] ở r = 17".
     - Bấm 5: "Nhớ mọi vị trí tốn N bit; muốn ít hơn nhiều thì nhớ vị trí *thô*", trỏ sang lec09-s04-02.
7. **lec09-s01-13: đổi trang chi phí thành trang ứng dụng.**
   - Dồn hai hàng Flink thành một hàng "chi phí đếm đúng". Có thể vẽ một hình nhỏ: ba khung lệch nhau 1 giây cùng phủ một phần tử.
   - Thêm hàng về vai trò của đếm cửa sổ gần đúng, ví dụ giới hạn tốc độ theo cửa sổ trượt: đếm lượt của một IP trong một phút cuối. Một số hệ thống xấp xỉ việc này bằng hai bộ đếm cửa sổ cố định mà không có bảo đảm sai. DGIM cho bảo đảm ≤ 50% với ≤ 2 130 bit. Tác giả nên kiểm nguồn.
   - Hàng Linux giữ lại nhưng ghi "cửa sổ suy giảm (mạch 5): đếm đúng chỉ cần một số", để ô "một truy hồi" có nghĩa.
8. **Bỏ lec09-s01-02, thêm trang "Bài tập: đặt tên đại lượng và đọc bảo đảm" vào cuối mạch (sau lec09-s01-13).**
   - Nội dung của lec09-s01-02 chuyển đi:
     - Công thức log sang lec09-s01-05 (đề xuất 2).
     - Ký hiệu dòng trên 𝒰 sang lec09-s01-07.
     - Cận hợp và độc lập sang dòng "Nhắc lại" trên lec09-s02-10.
     - Markov sang lec09-s03-16.
   - Câu hỏi của trang bài tập mới:
     - (i) Với cửa hàng trực tuyến: số sản phẩm khác nhau bán hôm nay, số lần bán sản phẩm X từ đầu năm, số lần bán X trong 1 giờ cuối. Mỗi câu là F₀, f_u hay y_k?
     - (ii) d = 4, λ = 4, năm lần chạy cho 4, 2, 8, 16, 4. Bao nhiêu lần đạt?
   - Lời giải hiện ở lượt bấm.

Nhỏ: trên lec09-s01-10 chữ "CMS . QUERY" có khoảng trắng quanh dấu chấm. Đơn vị MiB/MB nên thống nhất trên lec09-s01-05 và s06-01.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,0 |

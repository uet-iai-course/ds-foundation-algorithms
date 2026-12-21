# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 12 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-21-gd2-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục băm" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 4 "Chỉ mục băm" (Bài 12)

Tôi đã đọc 12 ảnh trong `trang/` theo đúng thứ tự, đọc công thức trong `mach.md`, đối chiếu với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này.

**Số liệu trên trang đều đúng.** Tôi đã tính lại các phần sau:
- **Băm tĩnh:** tổng chữ số mod 8 của cả 12 mã đều đúng (76766 → 0, …, 58583 và 98345 → 5).
- **Bảng đăng ký học:** 480 thùng, 20,8 bản ghi mỗi thùng, 208,3 bản ghi khi bảng tăng, 9 khối, 36,9 ms.
- **Băm mở rộng:** tôi chạy lại 12 lần chèn theo thứ tự Srinivasan, Wu, Mozart, Einstein, El Said, Gold, Katz, Califieri, Singh, Crick, Brandt, Kim. Vị trí bản ghi, g, g_j, bit dùng để tách, thùng tràn của Brandt và hai tổng 4+1+1+1+1 = 8, 2+2+1+1+1+1 = 8 đều khớp.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Mạch 1 đặt ngưỡng: mỗi truy vấn tối đa 10 ms, tức tối đa 2 khối rời. B+-Tree 4 mức trên `takes` phải đọc 5 khối (20,5 ms). Phần này hỏi: có tính thẳng ra khối chứa khóa để chỉ đọc 1 khối được không?

Phần này đi qua ba bước:
1. **Băm tĩnh** đọc 1 khối khi thùng không tràn. Nhưng số thùng cố định: khi bảng tăng gấp 10, thùng tải trung bình có chuỗi 9 khối (36,9 ms). Muốn thêm thùng thì phải băm lại, tức đọc và ghi mọi khối.
2. **Băm mở rộng** tra một bảng địa chỉ nằm trong bộ nhớ bằng g bit đầu của mã băm, và chỉ tách thùng đầy.
3. **Chứng minh** ba bất biến, để biết tra bảng luôn tới đúng thùng.

**Chỗ hổng về ý đồ:** Băm mở rộng có thật sự đưa `takes` 100 000 bản ghi về 1 khối không? Bảng địa chỉ khi đó lớn bao nhiêu, có vừa bộ nhớ không? **Không rút ra được từ trang chiếu** (`lec12-s04-08`). Dòng "Music: 4,1 ms < 36,9 ms" so một lần tra trên bảng 12 giảng viên với chi phí băm tĩnh của `takes` 100 000 bản ghi. Hai con số thuộc hai bảng khác nhau, nên em không kết luận được gì cho `takes`.

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh: tra cứu và chèn (`lec12-s04-01`)

- **Ý tưởng.** Tính số thùng thẳng từ khóa, rồi chỉ đọc thùng đó.
- **Cách chạy.**
  1. Cộng các chữ số của mã, lấy dư khi chia cho 8, được số thùng.
  2. Đọc thùng đó. Một thùng là một khối, chứa 2 bản ghi.
  3. Nếu thùng có thùng tràn nối phía sau thì đọc tiếp cả chuỗi.
  4. Khi chèn: thùng còn chỗ thì đặt vào. Thùng đầy thì nối thùng tràn (① 58583). Thùng tràn còn chỗ thì đặt vào đó (② 98345).
- **Vì sao giải được vấn đề.** Địa chỉ được tính trong bộ nhớ, không phải đi qua các mức cây, nên 22222 chỉ tốn 1 khối, 4,1 ms.
- **Khác B+-Tree ở đâu.** Không cần đường đi từ gốc xuống lá.
- **Chỗ còn vướng.** Bảng ở trang này là bảng giảng viên, tra theo mã. Mã là khóa chính, mà ở `lec12-s02-05b` em học "tìm trong khối rồi dừng". Vậy vì sao gặp 15151 ngay ở khối chính rồi mà vẫn phải đọc tiếp xuống thùng tràn? Câu "Tra cứu lấy mọi bản ghi khớp" chỉ nêu quy ước, không giải thích vì sao bỏ tính duy nhất của khóa. **Không rút ra được từ trang chiếu** (`lec12-s04-01`).

#### B. Băm tĩnh có dự phòng (`lec12-s04-02`)

- **Ý tưởng.** Cấp sẵn thêm 20% số thùng để bảng có chỗ tăng.
- **Cách chạy.**
  1. 10 000/25 = 400 thùng tối thiểu. Nhân 1,2 được 480 thùng.
  2. Ban đầu mỗi thùng nhận trung bình khoảng 21 bản ghi, chưa tới 25.
  3. Bảng tăng lên 100 000 bản ghi mà vẫn 480 thùng, nên thùng tải trung bình nhận khoảng 208 bản ghi, tức 9 khối.
  4. Đọc cả chuỗi 9 khối mất 36,9 ms, vượt 10 ms.
- **Vì sao chỉ giúp một thời gian.** Số thùng cố định, nên dữ liệu tăng thêm chỉ còn chỗ trong chuỗi tràn.
- **Rõ hơn vòng trước.** Câu kết "băm lại cả tệp phải đọc, ghi mọi khối" cho em biết vì sao không cứ thế tăng số thùng. Em kể lại được lý do theo nghĩa định tính. Em chưa biết băm lại tốn cỡ bao nhiêu so với một lần tách thùng, nhưng đây không còn là chỗ hổng.

#### C. Băm mở rộng: tra cứu (`lec12-s04-03`, `lec12-s04-08`, `lec12-s04-08b`)

- **Ý tưởng.** Một bảng địa chỉ nằm trong bộ nhớ, tra bằng g bit đầu của mã băm. Nhiều dòng của bảng có thể cùng trỏ một thùng.
- **Cách chạy.**
  1. Lấy g bit đầu của mã băm (mã cho sẵn). Ví dụ Music `0011` với g = 3 cho mục `001`.
  2. Theo con trỏ tới thùng và đọc 1 khối.
  3. Đối chiếu khoa thật của từng bản ghi. Crick cùng thùng nhưng khác khoa nên bị bỏ ("bỏ Crick").
  4. Nếu thùng có thùng tràn thì đọc tiếp. Comp. Sci. đọc 2 khối, 8,2 ms.
- **Vì sao giải được vấn đề.** Bảng ở vùng "bộ nhớ", thùng ở vùng "đĩa", nên mỗi lần tra chỉ tốn 1 khối khi thùng không tràn.
- **Khác băm tĩnh ở đâu.** Có thêm một tầng con trỏ. Nhờ tầng này, số thùng tăng được mà không phải băm lại cả tệp.

#### D. Băm mở rộng: chèn (`lec12-s04-05` → `lec12-s04-08b`)

- **Ý tưởng.** Khi thùng đầy, chỉ tách thùng đó theo bit kế tiếp. Nếu chỉ một dòng của bảng trỏ tới thùng thì phải nhân đôi bảng trước, để có dòng cho thùng mới.
- **Cách chạy (theo lưu đồ).**
  1. Tra bảng tìm thùng của v.
  2. Thùng còn chỗ thì chèn (El Said, Califieri, Singh, Crick).
  3. Thùng đầy, và mọi bản ghi trong thùng cùng v trùng toàn bộ mã băm, thì nối thùng tràn. Ví dụ Brandt: ba bản ghi Comp. Sci. cùng mã 32 bit.
  4. Nếu mã chưa trùng hết, so độ sâu. Bằng nhau nghĩa là "1 mục", nên phải nhân đôi bảng: mỗi dòng cũ thành hai dòng cùng trỏ thùng cũ. Einstein đi qua 1 → 2 → 1 mục.
  5. Tách: thêm một thùng, chia các dòng và bản ghi theo bit thứ g_j + 1, độ sâu thùng tăng 1. Katz tách theo bit 3. Kim tách theo bit 2, dù bảng dùng 3 bit.
  6. Thử lại từ bước 1. Khung "sau tách, thử lại" ở `lec12-s04-06` cho thấy Einstein được tra lại và vào mục 10.
- **Vì sao giải được vấn đề.** Chỉ thùng quá đông bị tách. Chuỗi tràn chỉ xuất hiện khi không còn bit nào phân biệt được các bản ghi.
- **Khác băm tĩnh ở đâu.** Số thùng tăng theo dữ liệu, và tăng đúng chỗ cần.
- **Chỗ hổng.**
  - **Hai độ sâu (`lec12-s04-04`).** Trang nay có dòng "[Mozart]: g_j = g = 1 → g_j = 1 < g = 2". Nhưng lúc đọc trang này em chưa từng thấy một bảng có g = 2. Em đọc được các con số, nhưng không hình dung được "1 bit xác định thùng, 2 bit tra bảng" trông ra sao. Vì sao cần hai con số thì **không rút ra được từ trang chiếu tại `lec12-s04-04`**. Em chỉ hiểu khi tới `lec12-s04-06`.
  - **Trạng thái trước Kim (`lec12-s04-08b`).** Thùng [Mozart, Crick] độ sâu 1 có 4 dòng trỏ tới, nhưng trạng thái này không được vẽ; em phải suy ngược từ "4 mục chia đôi" và tổng 2 + 2. Có một ca đáng chú ý: tách theo bit 2 thì cả Mozart lẫn Crick đều ở lại 00x, thùng mới rỗng, rồi Kim mới vào thùng mới sau khi thử lại. Trang không nói ra ca này (`lec12-s04-08b`).

#### E. Ý tưởng chứng minh bất biến (`lec12-s04-09`)

- **Ý tưởng.** Ba điều kiện (I1)–(I3) đúng lúc khởi tạo, và mọi thao tác chèn, nối tràn, nhân đôi, tách đều giữ chúng.
- **Cách chạy.**
  1. Khởi tạo: 1 thùng, 2⁰ = 1 dòng.
  2. Chèn và nối tràn không đổi các dòng của bảng, bản ghi mới đúng tiền tố.
  3. Nhân đôi: số dòng của mỗi thùng gấp đôi, g_j giữ nguyên.
  4. Tách: chỉ xảy ra khi g_j < g, nên g_j + 1 vẫn ≤ g. Số dòng chia đôi thành "nửa đầu" và "nửa sau", bản ghi chia theo "cùng bit".
- **Chỗ hổng.**
  - Hình cho thấy "2 mục liền nhau" trong một ví dụ. Vì sao các dòng của một thùng vẫn liên tiếp sau mọi lần nhân đôi hay tách thì **không rút ra được từ trang chiếu** (`lec12-s04-09`).
  - Câu kết "theo (I3), (I2), tra h(v) tới thùng chứa v" bỏ qua bước giữa. Em phải tự nối: v mang tiền tố của thùng, nên dòng tra bằng g bit đầu của h(v) cũng bắt đầu bằng tiền tố đó, nên trỏ đúng thùng.

### 1.3. Các công thức chính

| Trang | Công thức | Kể bằng lời |
|---|---|---|
| `lec12-s04-01` | h(98345) = 29 mod 8 = 5 | Cộng chữ số được một con số, chia 8 lấy dư được số thùng. |
| `lec12-s04-01` | 1·(4 + 0,1) = 4,1 ms | Đọc 1 khối rời: một lần định vị cộng một lần truyền (mạch 2). |
| `lec12-s04-01` | (1 + c)(4 + 0,1) = 8,2 ms | Khối chính cộng c khối tràn, mỗi khối một lần đọc rời. Đúng cho 98345. Theo khóa chính thì 15151 chỉ cần 1 khối, nhưng trang không nói (xem A). |
| `lec12-s04-02` | n_B = (n_r/f_r)(1 + d) = 480 | Số khối tối thiểu, cộng thêm 20% dự phòng. |
| `lec12-s04-02` | 10 000/480 ≈ 20,8 < 25 | Tải trung bình mỗi thùng nhỏ hơn sức chứa, nên ban đầu đa số thùng chưa tràn. |
| `lec12-s04-02` | ⌈208,3/25⌉ = 9 = 1 + 8 | Thùng tải trung bình cần 9 khối: 1 khối chính và 8 khối tràn. |
| `lec12-s04-02` | 9(4 + 0,1) = 36,9 ms > 10 ms | Đọc cả chuỗi 9 khối rời; vượt ngưỡng. |
| `lec12-s04-04` | Mozart: g_j = g = 1 → g_j = 1 < g = 2 | Nhân đôi làm g tăng, còn thùng chưa tách giữ độ sâu cũ. Ý nghĩa hình học **chưa có ở trang này**. |
| `lec12-s04-05` | g ← g + 1; g_j ← g_j + 1 | Nhân đôi: bảng nhìn thêm 1 bit. Tách: thùng nhìn thêm 1 bit. |
| `lec12-s04-06` | 1 → 2 → 1 | Số dòng trỏ tới thùng nhận Einstein: trước, sau nhân đôi, sau tách. |
| `lec12-s04-04b` | (I1)–(I3) | Thùng không nhìn nhiều bit hơn bảng. Có g − g_j bit tự do sau tiền tố, nên có 2^(g−g_j) dòng trỏ tới thùng. Bản ghi của thùng mang đúng tiền tố đó. |
| `lec12-s04-04b` | Mozart: 1 → 2 → 4 | g tăng, g_j của Mozart giữ 1, nên số dòng trỏ tới Mozart gấp đôi mỗi lần. |
| `lec12-s04-04b` | g_j = g ⇒ 1; g_j < g ⇒ ≥ 2 | Một dòng thì phải nhân đôi rồi mới tách được. Từ hai dòng trở lên thì chia luôn các dòng sẵn có. |
| `lec12-s04-08` | 2^(3−2) = 2 → 2^(3−3) = 1; 4+1+1+1+1 = 8 | Thùng Srinivasan có 2 dòng; tách xong mỗi thùng con 1 dòng. Số dòng của 5 thùng cộng lại đủ 8 dòng của bảng. |
| `lec12-s04-08` | Music: 4,1 ms < 36,9 ms | 4,1 ms là một lần đọc 1 khối trên bảng 12 người; 36,9 ms là băm tĩnh trên `takes` 100 000 bản ghi. **Hai bảng khác nhau, phép so không kết luận được gì cho `takes`: không rút ra được từ trang chiếu.** |
| `lec12-s04-08b` | Kim → 010: 0**0**11 \| 0**1**00; 2 + 2 + 1+1+1+1 = 8 | Bit 2 tách Mozart khỏi Kim; 4 dòng của thùng cũ chia đôi. Thùng tràn không có dòng riêng trong bảng. |
| `lec12-s04-09` | g_j < g ⇒ g_j + 1 ≤ g; (3), (4) | Tách không làm g_j vượt g, nên giữ (I1). Nhân đôi gấp đôi số dòng, tách chia đôi số dòng, nên giữ số dòng trong (I2). Tính "liên tiếp" chưa được giải thích. |

**Tóm tắt chỗ "không rút ra được từ trang chiếu":**
- `lec12-s04-01`: đọc cả chuỗi dù khóa là duy nhất.
- `lec12-s04-08`: chưa đóng lại câu hỏi về `takes`; phép so Music với 36,9 ms không cùng bảng.
- `lec12-s04-04`: chưa thấy được vì sao cần hai độ sâu.
- `lec12-s04-08b`: thiếu trạng thái trước Kim và lần tách mà thùng mới rỗng.
- `lec12-s04-09`: thiếu lý do cho tính liên tiếp và bước suy ra tính đúng.

---

## 2. Đối chiếu với các đề xuất lần trước

### 2.1. Đã thực hiện, toàn phần hoặc một phần

| Đề xuất | Trang | Đánh giá |
|---|---|---|
| Nói vì sao không tăng số thùng rồi băm lại (Ưu tiên 3a) | `lec12-s04-02` | **Khá.** Câu kết "băm lại cả tệp phải đọc, ghi mọi khối" đủ để sinh viên kể lại lý do. Chưa có vế đối chiếu "băm mở rộng: tách một thùng, sửa bảng trong bộ nhớ", nên `lec12-s04-03` vẫn chưa được giới thiệu như lời giải cho đúng điểm yếu này. |
| Đóng mạch bằng `takes` 100 000 (Ưu tiên 3b) | `lec12-s04-08` | **Có cố gắng nhưng chưa đạt, và gây hiểu lầm.** Dòng "Music: 4,1 ms < 36,9 ms" so bảng 12 người với `takes` 100 000. Trang chưa nói g, số dòng, kích thước bảng địa chỉ cho `takes`. Dòng này lại đặt giữa phần lời giải Katz, nên làm loãng trang. |
| Cách nhẹ cho trang hai độ sâu: thêm ví dụ Mozart (Ưu tiên 2) | `lec12-s04-04` | **Một nửa.** Đã có dòng "Nhân đôi: g tăng, thùng chưa tách giữ g_j" và ví dụ Mozart 1 → 1 < 2. Nhưng trang không được chuyển xuống sau Einstein và cũng không có hình, nên ví dụ nói về trạng thái sinh viên chưa thấy. |

### 2.2. Chưa thực hiện

| Đề xuất | Trang | Tình trạng |
|---|---|---|
| Gỡ mâu thuẫn khóa chính và "đọc cả chuỗi" (Ưu tiên 1) | `lec12-s04-01` | Chưa làm. Chữ và hình giữ nguyên. |
| Hình hai độ sâu | `lec12-s04-04` | Chưa làm, đến nay là vòng thứ tư. Khoảng nửa trang vẫn để trống. |
| Viết lại (I2) theo tiền tố; câu kết của chứng minh (Ưu tiên 4) | `lec12-s04-04b`, `lec12-s04-09` | Chưa làm. |
| Khung "trước Kim" (Ưu tiên 5) | `lec12-s04-08b` | Chưa làm. Trang có khoanh bit 2 trong hình và trong công thức, nhưng không có khung trạng thái trước khi tách. |
| "Mã 32 bit, hiện 4 bit đầu"; "…nếu các mã còn khác ở bit đó"; tiêu đề "ba lần chèn đầu" | `lec12-s04-03` | Chưa làm. |
| Phóng lưu đồ, ghi tên ví dụ dưới mỗi nhánh | `lec12-s04-05` | Chưa làm. Ô "1 mục: nhân đôi" có ích, nhưng các nhánh vẫn chưa gắn ví dụ. |
| "Đầy trước khi chèn?" | `lec12-s04-06` | Chưa làm. Ô "không" của El Said nay được viền, nhưng tiêu đề cột vẫn là "Đầy". |
| Câu dẫn đường trước bốn đáp án Katz | `lec12-s04-07` | Chưa làm. |
| Hỏi "dừng được chưa?" trên đường tra Comp. Sci. | `lec12-s04-08b` | Chưa làm. |

**Nhận định chung.** Vòng này sửa ít và chỉ sửa bằng chữ: một câu về băm lại, một dòng Music, một dòng Mozart. Những chỗ cần hình mới vẫn để nguyên: `lec12-s04-04`, trạng thái trước Kim, và ca tra không thấy ở `lec12-s04-01`. Dòng "Music: 4,1 ms < 36,9 ms" còn tạo thêm một chỗ khó hiểu mới.

---

## 3. Những điều cần sửa trước hết

### Ưu tiên 1: Gỡ mâu thuẫn "đọc cả chuỗi" với khóa chính (`lec12-s04-01`, kéo theo `lec12-s04-02`)

Lý do thật sự buộc phải đọc hết chuỗi khi khóa là duy nhất là **tra một khóa không có**. Phần này lại có sẵn một ca khóa không duy nhất rất tự nhiên ở cuối mạch: đường tra Comp. Sci. ở `lec12-s04-08b`.

**Hình đề xuất cho `lec12-s04-01`.** Giữ tám thùng và chia ba lượt bấm:
1. **22222.** Đường tới thùng 2, nhãn "gặp, dừng · 1 khối · 4,1 ms".
2. **15151.** Đường tới thùng 5, khoanh 15151 ở khối chính, đường xuống thùng tràn vẽ mờ. Nhãn "mã duy nhất: gặp là dừng · 1 khối".
3. **98345 và 50000.** 50000 vẽ nét đứt; 5+0+0+0+0 = 5, nên cũng vào thùng 5.
   - 98345: khối chính không có, xuống thùng tràn thì gặp. 2 khối, 8,2 ms.
   - 50000: đọc khối chính, đọc thùng tràn, không thấy. Nhãn "chỉ biết *không có* khi đã đọc cả chuỗi". 2 khối, 8,2 ms.

**Đổi dòng chữ:** "Khóa duy nhất: gặp là dừng. Không có, hoặc khóa không duy nhất: đọc cả chuỗi."

**Sửa `lec12-s04-02` cho khớp.** Thay "thùng tải trung bình, đọc cả chuỗi" bằng hai dòng:
- "Tra không thấy: đọc cả 9 khối, 36,9 ms."
- "Tra thấy, trung bình: khoảng (1 + 9)/2 = 5 khối, 20,5 ms."

Cả hai đều vượt 10 ms, nên kết luận giữ nguyên mà không còn dựa vào quy ước khó tin. Con số 20,5 ms còn trùng với B+-Tree 4 mức ở `lec12-s04-00`. Vậy băm tĩnh quá tải còn chậm ngang chính cách mà nó muốn thay thế.

### Ưu tiên 2: Thay dòng "Music: 4,1 ms < 36,9 ms" bằng lời đóng mạch đúng cho `takes` (`lec12-s04-08` → cuối `lec12-s04-08b` hoặc một trang mới "Quay lại `takes`")

Bỏ dòng Music khỏi trang Katz, để trang đó chỉ nói về phép tách. Thêm một khối đóng mạch đặt sau `lec12-s04-08b`.

**Phép tính:**
- `takes` 100 000 bản ghi, 25 bản ghi một khối, nên cần ít nhất 4 000 thùng.
- Nếu các thùng tách khá đều thì 2^g ≥ 4 000, tức g = 12, bảng có 4 096 dòng.
- Với con trỏ 8 byte, bảng khoảng 32 KB, nằm trong bộ nhớ.
- Nếu thùng tách lệch thì g lớn hơn. Ngay cả g = 20 (khoảng 1 triệu dòng) cũng chỉ khoảng 8 MB.
- Tra một khóa: 1 khối, 4,1 ms < 10 ms.

**Hình:** hai thanh ngang cùng tỉ lệ, đúng phong cách `lec12-s01-04b`:
- "băm tĩnh, 480 thùng: 9 khối, 36,9 ms";
- "băm mở rộng, g = 12: 1 khối, 4,1 ms".

Vẽ vạch nét đứt 10 ms. Thanh thứ nhất chia 9 đoạn định vị xanh lam, mỗi đoạn kèm một mẩu truyền đỏ gạch.

**Câu chốt:** "Tăng 10 lần dữ liệu: băm tĩnh dài chuỗi, băm mở rộng thêm thùng."

Khối này cũng giải thích sẵn nhãn "băm: bảng trong bộ nhớ" ở `lec12-s06-03`.

**Vế đối chiếu cho `lec12-s04-03`** (nối với câu kết mới của `lec12-s04-02`): "Băm tĩnh: thêm thùng thì băm lại cả tệp. Băm mở rộng: thêm thùng thì tách một thùng đầy (đọc 1, ghi 2 khối) và sửa bảng trong bộ nhớ."

### Ưu tiên 3: Cho trang hai độ sâu một hình, hoặc chuyển trang (`lec12-s04-04`)

Dòng Mozart vừa thêm đúng hướng, nhưng cần một hình để sinh viên nhìn thấy nó. Dùng trạng thái "sau tách" của Einstein:
- **Bảng.** Cột trái bốn dòng `00`, `01`, `10`, `11`, khung tím "g = 2". Trên cột ghi "2 bit chọn 1 trong 4 dòng".
- **Thùng Mozart.** Dòng `00` và `01` cùng trỏ thùng [Mozart 0011], ô xanh lục "1". Viền xanh lục quanh bit đầu "0" của cả hai dòng, nhãn "1 bit đủ nhận ra thùng". Bit thứ hai tô nhạt, nhãn "tự do".
- **Hai thùng còn lại.** [Wu, Einstein] ứng với `10` và [Srinivasan] ứng với `11`, mỗi thùng ô "2", mỗi thùng một dòng.
- **Câu chốt:** "4 dòng, 3 thùng: g đếm bit của bảng, g_j đếm bit của thùng. g_j < g thì nhiều dòng trỏ chung một thùng."

Nếu không muốn vẽ thêm, chuyển `lec12-s04-04` xuống ngay sau `lec12-s04-06`. Khi đó dòng Mozart gọi tên đúng điều sinh viên vừa thấy ở khung 3. Ô "độ sâu bằng nhau?" trong lưu đồ thì tạm hiểu qua nhãn "1 mục" (có thể thêm "g_j = g").

### Ưu tiên 4: Diễn biến Kim, có lượt bấm (`lec12-s04-08b`)

Thêm khung nhỏ "trước Kim" ở lượt bấm đầu:
- Bốn dòng `000`–`011` trỏ thùng đầy [Mozart 0011, Crick 0010], ô độ sâu "1". Kim 0100 nét đứt, mũi tên vào `010`.
- Khoanh bit 2 của ba mã: 0**0**11, 0**0**10, 0**1**00.

Lượt bấm hai chuyển sang trạng thái cuối, kèm nhãn: "tách theo bit 2: Mozart, Crick cùng sang 00x; thùng 01x mới tạo còn rỗng; thử lại: Kim vào 01x".

Câu hỏi phụ: "Nếu Kim có mã 0001?" Trả lời: tách theo bit 2 không chia được ai; thử lại, thùng 00x có độ sâu 2 < 3, nên tách tiếp theo bit 3. Câu hỏi này cho thấy mũi tên "thử lại" có thể quay vòng nhiều lần.

### Ưu tiên 5: Viết (I2) theo tiền tố để "liên tiếp" thành hệ quả (`lec12-s04-04b`, `lec12-s04-09`)

**(I2) mới:** "Dòng trỏ tới thùng j là **đúng những dòng bắt đầu bằng tiền tố p_j** (g_j bit). Có 2^(g−g_j) dòng như vậy, liền nhau theo thứ tự nhị phân."

**Phần chứng minh ở `lec12-s04-09`** khi đó còn ba dòng:
- (3) nhân đôi: dòng p thành p0 và p1, vẫn bắt đầu bằng p_j.
- (4) tách: các dòng có tiền tố p_j chia thành p_j0 (nửa đầu) và p_j1 (nửa sau); bản ghi chia theo cùng bit.
- Kết luận: v ở thùng j ⇒ h(v) bắt đầu bằng p_j (I3) ⇒ dòng tra bằng g bit đầu của h(v) bắt đầu bằng p_j ⇒ dòng đó trỏ tới j (I2).

Hình hiện có ở `lec12-s04-09` ("2 mục liền nhau", "nửa đầu", "nửa sau", "cùng bit") đã khớp với cách viết này. Chỉ cần thêm nhãn "tiền tố 1" trên ô (3) và "tiền tố 10 | 11" trên ô (4).

**Hình cho `lec12-s04-04b`.** Ba khung nhỏ cho thùng Mozart: dòng `0`; rồi `00`, `01`; rồi `000`–`011`. Bit "0" viền xanh lục, các bit còn lại vẽ thành `*` tím. Dưới mỗi khung ghi lần lượt "0 / 1 / 2 bit tự do: 1 / 2 / 4 dòng".

---

## 4. Góp ý thêm theo trang

- **Toàn mạch: thiếu lượt bấm.** `mach.md` không có dấu ⟨bấm⟩ nào, nên mọi trang hiện hết một lần. Ba trang nên chia lượt bấm:
  - `lec12-s04-06`: khung trước, khung nhân đôi, khung tách rồi thử lại, sau đó bảng ba dòng.
  - `lec12-s04-08`: phép tách Katz trước, đường tra Music sau.
  - `lec12-s04-08b`: trạng thái trước Kim, sau Kim, rồi ba đường tra.

  Như vậy sinh viên đi cùng nhịp thuật toán.
- **`lec12-s04-00`.** Thêm hai đường nhỏ có đánh số: B+-Tree ①–⑤ (20,5 ms) và băm ① (4,1 ms), kèm vạch 10 ms.
- **`lec12-s04-03`.**
  - Ghi "mã băm 32 bit, hiện 4 bit đầu", để chữ "32 bit" ở `lec12-s04-08b` không xuất hiện đột ngột.
  - Sửa câu thành "Thùng đầy thì dùng thêm một bit để chia đôi, nếu các mã còn khác ở bit đó".
  - Tiêu đề nói "ba lần chèn đầu" nhưng hình chỉ có trước và sau Mozart. Đổi tiêu đề thành "chèn Mozart", hoặc ghi dưới khung trái "Srinivasan, Wu vào thùng rỗng".
- **`lec12-s04-05`.** Phóng lưu đồ lên khoảng 2/3 chiều ngang. Dưới mỗi nhánh ghi tên ví dụ:
  - còn chỗ: El Said;
  - trùng hết: Brandt;
  - nhân đôi rồi tách: Einstein, Gold;
  - chỉ tách: Katz, Kim.

  Câu chốt: "Nhân đôi tạo thêm địa chỉ; tách tạo thêm chỗ chứa." Phần chữ bên trái nên thêm bước 3 "thử lại từ tra bảng", để khớp với mũi tên đậm.
- **`lec12-s04-06`.** Đổi tiêu đề cột "Đầy" thành "Đầy trước khi chèn?". Với Gold, nên thêm dãy số dòng tương tự Einstein: "thùng nhận Gold: 1 → 2 → 1", vì `lec12-s04-07` đòi sinh viên đọc ngay bảng 8 dòng.
- **`lec12-s04-07`.** Trước bốn đáp án, thêm bốn câu dẫn theo đúng lưu đồ:
  1. Katz tra dòng nào?
  2. Thùng còn chỗ không?
  3. Mã có trùng hết không?
  4. Mấy dòng trỏ tới thùng?
- **`lec12-s04-08b`.** Trên đường Comp. Sci., sau khối đầu, thêm câu "đã thấy Srinivasan, Katz; dừng được chưa? Chưa: khoa không duy nhất". Câu này ghép đôi với ca "mã duy nhất: gặp là dừng" của Ưu tiên 1.

---

## 5. Kết luận

Dữ liệu 12 giảng viên vẫn là điểm mạnh nhất của mạch: đủ để chạy qua mọi nhánh của thuật toán, và mọi con số đều đúng. Vòng này có hai sửa đúng hướng:
- câu "băm lại cả tệp phải đọc, ghi mọi khối" ở `lec12-s04-02`;
- dòng Mozart ở `lec12-s04-04`.

Còn bốn nhóm chỗ hổng chưa được động tới hoặc sửa chưa tới:
1. **Mâu thuẫn khóa chính** (`lec12-s04-01`).
2. **Lời đóng mạch cho `takes`.** Dòng Music ở `lec12-s04-08` so hai bảng khác nhau, cần thay bằng phép tính đúng cho `takes`.
3. **Thiếu hình ở hai chỗ then chốt:** trang hai độ sâu (`lec12-s04-04`) và diễn biến Kim (`lec12-s04-08b`).
4. **Tính liên tiếp và bước kết luận của chứng minh** (`lec12-s04-09`).

Phần Kể lại vẫn còn những chỗ "không rút ra được từ trang chiếu", và ý 3 còn vướng ở `lec12-s04-08`. Vì vậy ba tiêu chí có điều kiện chưa thể đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 9,0 |

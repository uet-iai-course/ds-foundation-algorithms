# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 12 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach4-2026-12-21-gd2-vong1.md`.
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
# Nhận xét sau chỉnh sửa: Mạch 4 "Chỉ mục băm" (Bài 12)

Báo cáo dựa trên 12 ảnh trong `trang/`. Tôi dùng `mach.md` để đọc công thức, `cac-mach-khac.md` để biết sinh viên đã học gì, và `nhan-xet-truoc.md` để đối chiếu. Tôi đã kiểm lại toàn bộ dữ liệu trên trang:
- Băm tĩnh: tổng chữ số mod 8 của cả 12 mã, và thứ tự chèn 58583 rồi 98345 vào thùng 5.
- Băm mở rộng: thứ tự chèn Srinivasan, Wu, Mozart, Einstein, El Said, Gold, Katz, Califieri, Singh, Crick, Brandt, Kim.

Mọi vị trí bản ghi, độ sâu, số mục và bit tách trên hình đều đúng.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở đầu bài, mỗi truy vấn chỉ được tối đa 10 ms, tức đọc tối đa 2 khối rời. B+-Tree 4 mức của `takes` đọc 5 khối (20,5 ms). Phần này hỏi: với truy vấn tìm đúng một khóa, có thể tính ra ngay khối cần đọc thay vì đi từ gốc xuống lá không. Bài đi từ băm tĩnh (1 khối khi thùng không tràn, nhưng số thùng cố định nên chuỗi tràn dài theo bảng) sang băm mở rộng (thùng nào đầy thì tách riêng thùng đó). Cuối cùng bài chứng minh rằng sau mọi lần chèn, tra bảng vẫn dẫn tới đúng thùng.

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh: tra cứu và chèn (`lec12-s04-01`)

- **Ý tưởng.** Tính số hiệu thùng thẳng từ khóa rồi đọc đúng khối đó.
- **Cách chạy.**
  1. Cộng các chữ số của mã giảng viên, lấy dư khi chia cho 8, được số thùng.
  2. Đọc thùng đó (1 thùng = 1 khối).
  3. Nếu thùng có nối thùng tràn thì đọc tiếp thùng tràn.
  4. Khi chèn: tính thùng. Còn chỗ thì đặt vào. Đầy thì nối thùng tràn (58583). Thùng tràn còn chỗ thì đặt vào đó (98345).
- **Vì sao giải được vấn đề.** Địa chỉ được tính trong bộ nhớ, nên 22222 chỉ tốn 1 khối (4,1 ms), dưới mức 10 ms.
- **Khác B+-Tree ở đâu.** Không phải so khóa qua từng mức cây.
- **Chỗ hổng.** 15151 nằm ngay trong khối chính của thùng 5, ID là khóa chính (đã học ở `lec12-s02-04`). Vậy vì sao vẫn tính 2 khối như 98345? Nhãn "đọc cả chuỗi" chỉ nêu quy ước, không nêu lý do: **không rút ra được từ trang chiếu** (`lec12-s04-01`).

#### B. Băm tĩnh có dự phòng (`lec12-s04-02`)

- **Ý tưởng.** Cấp sẵn thêm 20% số thùng để dữ liệu có chỗ tăng.
- **Cách chạy.**
  1. Lấy số bản ghi chia cho số bản ghi một khối, được 400 thùng tối thiểu.
  2. Nhân thêm 1,2, được 480 thùng.
  3. Ban đầu mỗi thùng nhận trung bình khoảng 21 bản ghi, chưa tới 25.
  4. Bảng tăng gấp mười nhưng số thùng giữ nguyên, nên mỗi thùng gánh khoảng 208 bản ghi, cần 9 khối.
- **Vì sao chỉ giúp một thời gian.** Số thùng chính không đổi, nên phần dữ liệu tăng thêm chỉ có thể nằm trong chuỗi tràn.
- **Chỗ hổng.** 36,9 ms là thời gian của lần tìm nào: đọc hết chuỗi của một thùng có tải bằng trung bình, hay một lần tìm thành công trung bình? Mọi thùng có đều tải như vậy không? **Không rút ra được từ trang chiếu** (`lec12-s04-02`).

#### C. Băm mở rộng: tra cứu (`lec12-s04-03`, `lec12-s04-08`, `lec12-s04-08b`)

- **Ý tưởng.** Thêm một bảng địa chỉ nằm trong bộ nhớ, tra bằng g bit đầu của mã băm. Nhiều mục có thể cùng trỏ một thùng.
- **Cách chạy.**
  1. Băm khoa. Mã băm là dữ liệu cho sẵn, hình chỉ hiện 4 bit đầu.
  2. Lấy g bit đầu, ví dụ Music `0011…` với g = 3 lấy `001`.
  3. Theo con trỏ của mục đó tới thùng và đọc 1 khối.
  4. Đối chiếu khoa của từng bản ghi trong thùng. Crick cùng thùng nhưng khác khoa nên bị bỏ ("bỏ Crick").
  5. Nếu thùng có thùng tràn thì đọc tiếp. Comp. Sci. đọc 2 khối để lấy cả Brandt.
- **Khác băm tĩnh ở đâu.** Có thêm một tầng con trỏ. Nhờ tầng này có thể đổi đường dẫn tới một nhóm bản ghi mà không động tới các nhóm khác.

#### D. Băm mở rộng: chèn (`lec12-s04-05` tới `lec12-s04-08b`)

- **Ý tưởng.** Khi thùng đầy, nếu các mã băm còn phân biệt được thì tách đôi riêng thùng đó theo bit kế tiếp; nếu chỉ một mục trỏ tới thùng thì nhân đôi bảng trước.
- **Cách chạy (theo lưu đồ).**
  1. Tra bảng tìm thùng của v.
  2. Còn chỗ thì chèn (El Said, Califieri, Singh, Crick).
  3. Hết chỗ mà mọi bản ghi trong thùng và v trùng toàn bộ mã băm thì nối thùng tràn (Brandt).
  4. Nếu không trùng hết, hỏi hai độ sâu có bằng nhau không. Bằng nhau nghĩa là chỉ 1 mục trỏ tới thùng, nên phải nhân đôi bảng: mỗi mục cũ thành hai mục cùng trỏ thùng cũ, bản ghi không di chuyển (Einstein, Gold).
  5. Tách: thêm một thùng, chia cả mục lẫn bản ghi theo bit thứ g_j + 1, hai thùng con tăng độ sâu thêm 1. Katz tách theo bit 3; Kim tách theo bit 2 dù bảng đang dùng 3 bit.
  6. Thử lại từ bước 1.
- **Vì sao giải được vấn đề.** Chỉ thùng quá đông bị tách. Thùng Mozart đứng yên qua ba lần bảng nhân đôi. Chuỗi tràn chỉ xuất hiện khi không bit nào phân biệt được các bản ghi.
- **Khác băm tĩnh ở đâu.** Số thùng tăng theo dữ liệu và tăng đúng chỗ cần.
- **Chỗ hổng.**
  - Mũi tên "thử lại" để làm gì: tình huống tách xong mà v vẫn chưa vào được không có ví dụ nào. **Không rút ra được từ trang chiếu** (`lec12-s04-05`).
  - Khi tách một thùng đã có chuỗi tràn, các bản ghi trong chuỗi xử lý ra sao: **không rút ra được từ trang chiếu** (`lec12-s04-05`).
  - Trạng thái ngay trước khi chèn Kim (thùng [Mozart, Crick] độ sâu 1, 4 mục trỏ tới) không được vẽ; em phải suy ngược. Dãy "Califieri → 110, Singh → 101, …" có phải thứ tự chèn không: **không rút ra được từ trang chiếu** (`lec12-s04-08b`).

#### E. Ý tưởng chứng minh bất biến (`lec12-s04-09`)

- **Ý tưởng.** Ba điều kiện đúng lúc khởi tạo, và ba thao tác (chèn hoặc nối tràn, nhân đôi, tách) đều giữ chúng.
- **Cách chạy.**
  1. Lúc khởi tạo chỉ có một thùng, 2^0 = 1 mục.
  2. Chèn và nối tràn không đổi mục.
  3. Nhân đôi gấp đôi số mục của mỗi thùng.
  4. Tách chia đôi số mục và chia bản ghi theo cùng một bit.
- **Chỗ hổng.**
  - Vì sao các mục của một thùng vẫn liên tiếp sau khi nhân đôi hay tách.
  - Từ (I1)–(I3) suy ra "tra bảng tới thùng chứa bản ghi" bằng bước nào.

  Hai điểm này **không rút ra được từ trang chiếu** một cách đầy đủ (`lec12-s04-09`). Hình chỉ cho thấy chúng đúng trên ví dụ Einstein.

### 1.3. Các công thức chính

| Trang | Công thức | Kể bằng lời |
|---|---|---|
| `lec12-s04-01` | h(98345) = 29 mod 8 = 5 | Tổng chữ số là "dấu vân tay" của mã. Chia cho 8 thùng lấy dư được số thùng cần đọc. |
| `lec12-s04-01` | 1·(4 + 0,1) = 4,1 ms | Một khối thì tốn một lần định vị (4 ms) và một lần truyền (0,1 ms), như ở mạch 2. |
| `lec12-s04-01` | (1 + c)(4 + 0,1) = 8,2 ms | Số 1 là khối chính, c là số thùng tràn; mỗi khối rời tốn 4,1 ms. **Phạm vi áp dụng cho 15151: không rút ra được từ trang chiếu.** |
| `lec12-s04-02` | n_B = (n_r / f_r)(1 + d) = 480 | Số khối tối thiểu cộng 20% dự phòng. |
| `lec12-s04-02` | 10 000/480 ≈ 20,8 < 25 | Tải trung bình mỗi thùng nhỏ hơn sức chứa. |
| `lec12-s04-02` | ⌈208,3/25⌉ = 9 = 1 + 8 | Tải trung bình mới chia sức chứa, làm tròn lên: 1 khối chính và 8 khối tràn. |
| `lec12-s04-02` | 9(4 + 0,1) = 36,9 ms | Đọc 9 khối rời; vượt 10 ms. **Đây là chi phí của lần tìm nào: không rút ra được.** |
| `lec12-s04-05` | g ← g + 1; g_j ← g_j + 1 | Nhân đôi thì bảng nhìn thêm một bit. Tách thì thùng nhìn thêm một bit. |
| `lec12-s04-06` | 1 → 2 → 1 | Số mục trỏ tới thùng nhận Einstein: trước nhân đôi, sau nhân đôi, sau tách. Đây là số con trỏ, không phải số bản ghi. |
| `lec12-s04-04b` | g_j ≤ g; 2^(g − g_j) mục liên tiếp; tiền tố chung | Thùng không cần nhiều bit hơn bảng; số mục trỏ tới thùng; bản ghi mang đúng tiền tố của thùng. **Vì sao số mũ là g − g_j: không rút ra được tại trang này.** Tới `lec12-s04-08` mới có nhãn "2 bit tự do". |
| `lec12-s04-04b` | Mozart: 1 → 2 → 4 | g tăng 1, 2, 3, còn g_j của Mozart đứng ở 1, nên số mục trỏ tới Mozart gấp đôi mỗi lần. |
| `lec12-s04-04b` | g_j = g ⇒ 1; g_j < g ⇒ ≥ 2 | Một mục thì phải nhân đôi trước khi tách; từ hai mục trở lên thì chia luôn các mục sẵn có. |
| `lec12-s04-08` | 2^(3−2) = 2 → 2^(3−3) = 1; 4 + 1 + 1 + 1 + 1 = 8 | Thùng cũ có 2 mục, tách xong mỗi thùng con 1 mục. Cộng mục của 5 thùng được đủ 8 dòng. |
| `lec12-s04-08b` | 2 + 2 + 1 + 1 + 1 + 1 = 8 | 4 mục của Mozart chia đôi cho [Mozart, Crick] và [Kim]. Thùng tràn không có mục riêng. |
| `lec12-s04-09` | g_j < g ⇒ g_j + 1 ≤ g; (3); (4) | Tách không làm g_j vượt g; nhân đôi gấp đôi số mục; tách chia đôi số mục. |

**Tóm tắt các chỗ hổng:** `lec12-s04-01` (15151), `lec12-s04-02` (phạm vi 36,9 ms), `lec12-s04-04` (vì sao cần hai độ sâu), `lec12-s04-04b` (số mũ), `lec12-s04-05` (thử lại, chuỗi tràn khi tách), `lec12-s04-08b` (trạng thái trước Kim, thứ tự chèn), `lec12-s04-09` (tính liên tiếp, bước suy ra tính đúng).

---

## 2. Đối chiếu với các đề xuất lần trước

### 2.1. Đã thực hiện, và thực hiện tốt

| Đề xuất | Trang | Đánh giá |
|---|---|---|
| Tra **Music** trên bảng cuối, cho thấy cần đối chiếu khóa thật | `lec12-s04-08b` | **Rất tốt.** Có ba đường tra Music, Physics, Comp. Sci. với 1, 1, 2 khối. Nhãn "bỏ Crick" đặt cạnh thùng, bit 4 khác nhau thấy được (0011 và 0010). Đây là bổ sung đáng giá nhất của vòng này: sinh viên thấy bảng địa chỉ chỉ đưa tới *thùng ứng viên*. |
| Sửa đầu vào đường tra từ Mozart thành Music | `lec12-s04-08` | **Tốt.** Khóa băm và bản ghi kết quả đã tách bạch. |
| Đồng bộ chữ với điều kiện trong lưu đồ | `lec12-s04-05` | **Tốt.** Bước 1 nay ghi "băm chưa trùng hết, g_j = g", nên không còn xử lý sai Brandt. Bước 2 ghi rõ "theo bit g_j + 1", khớp với "Kim: tách theo bit 2". Ô lưu đồ "1 mục: nhân đôi" nối quyết định với số mục. |
| Khoanh bit tách trong lần chèn Katz | `lec12-s04-08` | **Tốt.** Bit 3 của El Said, Srinivasan, Katz được viền. |
| Khoanh bit 3 khi chèn Gold | `lec12-s04-06` | **Một phần.** Bit đã được khoanh trong hàng kết quả của bảng, nhưng chưa có khung hình riêng. |
| Mở đầu nói rõ đang so với `takes`; sửa "bảng lớn thì tách" | `lec12-s04-00` | **Tốt.** Nay ghi "B+-Tree 4 mức của takes đọc 5" và "tách đôi thùng đầy". |
| Bỏ đánh số kép "1. (I1)" | `lec12-s04-04b` | Đã làm. |
| Nói rõ bản ghi trong chuỗi tràn cũng đúng tiền tố | `lec12-s04-09` | **Một phần.** Có dòng "Chèn, nối tràn: không đổi mục; bản ghi đúng tiền tố". |

### 2.2. Chưa thực hiện, vẫn là chỗ hổng chính

| Đề xuất (ưu tiên cũ) | Trang | Tình trạng |
|---|---|---|
| Ưu tiên 1: 15151 phải là 1 khối, hoặc giải thích "đọc cả chuỗi" | `lec12-s04-01` | **Chưa đổi.** Hình và công thức vẫn gộp 15151 với 98345. |
| Ưu tiên 2: hình hai độ sâu ở trang định nghĩa | `lec12-s04-04` | **Chưa làm.** Trang vẫn chỉ có hai dòng chữ, khoảng trắng chiếm hơn nửa trang. |
| Ưu tiên 3: khung "trước Kim" và biến thể X cần tách hai lần | `lec12-s04-08b` | **Một phần.** Đã có nhãn "mới tách", bit 2 được khoanh, câu "tách theo bit 2". Chưa có trạng thái trước Kim, chưa có ví dụ thử lại. |
| Ưu tiên 4: phóng lưu đồ, gắn tên ví dụ vào từng nhánh | `lec12-s04-05` | **Chưa làm.** |
| Ưu tiên 5: đếm bit tự do *trước* khi ra công thức 2^(g − g_j); ba khung Mozart | `lec12-s04-04b` | **Chưa làm.** "2 bit tự do" vẫn chỉ ở `lec12-s04-08`. |
| Câu hỏi "Thùng 4 còn trống, sao không đặt 98345 vào?" | `lec12-s04-01` | Chưa làm. |
| Hình chuỗi 9 khối, chữ "ước lượng" | `lec12-s04-02` | Chưa làm. |
| Cho thấy đủ ba lần chèn đầu; câu "dùng thêm một bit *nếu mã còn phân biệt được*" | `lec12-s04-03` | Chưa làm. Nhãn "4 bit đầu, cho sẵn" đã có. |
| Câu hỏi dẫn đường trước khi chọn đáp án Katz | `lec12-s04-07` | Chưa làm. |
| Ghi chi phí ms cạnh đường tra; hỏi "đã thấy 2 Comp. Sci., dừng được chưa?" | `lec12-s04-08b` | Chưa làm. |
| Câu lập luận về tính liên tiếp và bước suy ra tính đúng | `lec12-s04-09` | Chưa làm. |
| Thống nhất màu: g tím, g_j xanh lục | `lec12-s04-06` | **Chưa.** Ô "g = 1", "g = 2" và ô độ sâu ở trang này vẫn viền đen. Các trang `lec12-s04-03`, `07`, `08`, `08b`, `09` đã dùng tím/xanh lục. |

**Nhận định chung.** Vòng này sửa đúng những chỗ "sai hoặc dễ hiểu sai" ít tốn công: đầu vào Music, điều kiện trong chữ của lưu đồ, đối chiếu khóa ở bảng cuối. Ba việc cần thêm hình (hai độ sâu, trạng thái trước Kim, 15151) chưa được làm. Đó cũng là ba chỗ còn khiến phần Kể lại phải ghi "không rút ra được".

---

## 3. Những điều cần sửa trước hết

### Ưu tiên 1: Sửa chi phí 15151 và cho "đọc cả chuỗi" một lý do nhìn thấy được (`lec12-s04-01`, `lec12-s04-02`)

Đây vẫn là chỗ dễ làm sinh viên hiểu sai nhất: em vừa học ID là duy nhất mà hình lại bảo đọc tiếp. Có một cách giữ được nhãn "đọc cả chuỗi" mà vẫn đúng: thêm **một lần tìm không thấy**.

**Hình đề xuất cho `lec12-s04-01`.** Giữ tám thùng, chia thành ba lượt bấm, mỗi lượt chỉ vẽ đậm một đường:

1. **22222.** Mũi tên tới thùng 2, khoanh 22222, nhãn "gặp, dừng", ghi 1 khối, 4,1 ms.
2. **15151.** Mũi tên tới thùng 5, khoanh 15151 trong khối chính, đường xuống thùng tràn làm mờ. Nhãn "ID duy nhất: gặp là dừng", ghi 1 khối, 4,1 ms.
3. **98345 và 11111.** Cả hai băm vào thùng 5, vì 1+1+1+1+1 = 5.
   - 98345: khối chính không có, xuống thùng tràn, gặp. Ghi 2 khối, 8,2 ms.
   - 11111 (nét đứt, không có trong bảng): đọc khối chính, rồi thùng tràn, vẫn không thấy, trả "không có". Ghi 2 khối, 8,2 ms. Nhãn "chỉ biết *không có* khi đã **đọc cả chuỗi**".

Đặt câu hỏi cạnh hình: "15151 và 98345 cùng vào thùng 5, vì sao số khối khác nhau?". Đổi dòng công thức cuối thành "98345 hoặc không có: (1 + c)(4 + 0,1) = 8,2 ms". Cách này nối với `lec12-s03-01b`, nơi sinh viên đã thấy khối tràn bị sót dẫn tới trả lời sai "không có".

**Bổ sung cho `lec12-s04-02`.** Ghi rõ phạm vi của 36,9 ms bằng hai thanh thời gian cùng tỉ lệ, có vạch nét đứt ở 10 ms:
- Thanh "đọc cả chuỗi (không có, hoặc bản ghi ở khối cuối)": 9 khối, 36,9 ms.
- Thanh "tìm thấy, trung bình": khoảng 4,7 khối, khoảng 19 ms. Cách tính: 8 khối đầy 25 bản ghi và khối thứ 9 chứa khoảng 8 bản ghi; trung bình số khối phải đọc là (25·(1+…+8) + 8,3·9)/208,3 ≈ 4,7.

Chú thích: "cả hai đều vượt 10 ms". Thêm một dòng nối mạch: "36,9 ms bằng đúng tìm nhị phân 9 lần đọc ở mạch 2; khoảng 19 ms xấp xỉ B+-Tree 4 mức (20,5 ms)". Câu kết: **"Băm tĩnh quá tải chậm ngang những cách ta muốn thay thế."** Sinh viên sẽ thấy vì sao phải chuyển sang băm mở rộng.

### Ưu tiên 2: Trang định nghĩa hai độ sâu phải có hình (`lec12-s04-04`)

Lúc đọc định nghĩa, sinh viên mới chỉ thấy g = g_j (0 = 0, rồi 1 = 1). Hiện trang trống hơn nửa.

**Hình đề xuất.** Dùng lại trạng thái "sau tách" của Einstein, đúng hình khung 3 ở `lec12-s04-06`:
- Bên trái là bốn mục 00, 01, 10, 11, khung "g = 2" màu tím.
- Bên phải là ba thùng: Mozart (00 và 01 cùng trỏ, ô độ sâu xanh lục "1"), [Wu, Einstein] (10, độ sâu 2), [Srinivasan] (11, độ sâu 2).
- Trên hai mục 00, 01: tô tím cả hai bit, nhãn "2 bit để chọn 1 trong 4 dòng". Ngoặc xanh lục ôm riêng bit đầu "0", nhãn "1 bit đủ nhận ra thùng Mozart".
- Câu chốt dưới hình: **"4 dòng địa chỉ, 3 thùng: hai dòng có thể trỏ chung một thùng."**

Nếu không muốn lặp hình, có thể chuyển `lec12-s04-04` xuống ngay sau `lec12-s04-06`. Khi đó định nghĩa gọi tên đúng điều vừa thấy.

### Ưu tiên 3: Tách diễn biến Kim khỏi trạng thái cuối, thêm một ví dụ "thử lại" (`lec12-s04-08b`, `lec12-s04-05`)

Trang `lec12-s04-08b` đang làm năm việc cùng lúc. Đề xuất dùng hai lượt bấm.

**Lượt 1: trước Kim.** Giữ nguyên bố cục bảng 8 dòng.
- Bốn mục 000–011 cùng trỏ thùng đầy [Mozart 0011, Crick 0010], ô độ sâu "1".
- Kim 0100 nét đứt chờ ngoài bảng, mũi tên tra vào 010.
- Ghi g = 3, g_j = 1. Hỏi: "Tách theo bit thứ mấy: bit 2 (ngay sau tiền tố của thùng) hay bit 3 (bit cuối của mục đang tra)?"
- Khoanh bit 2 của ba mã: 0**0**11, 0**0**10, 0**1**00.

**Lượt 2: trạng thái cuối** như hiện tại.
- Thêm "4,1 ms", "4,1 ms", "8,2 ms" cạnh ba nhãn "1 khối / 1 khối / 2 khối".
- Thêm dấu hỏi trên đường Comp. Sci. sau thùng đầu: "đã thấy 2 người Comp. Sci., dừng được chưa?". Câu hỏi này là cặp đối xứng với 15151 ở Ưu tiên 1: khóa duy nhất thì dừng, điều kiện bằng thì đọc hết.
- Đổi danh sách bên trái thành bảng "Thứ tự chèn sau Katz" gồm hai cột *mục* và *bước*: Califieri 110 chèn; Singh 101 chèn; Crick 001 chèn; Brandt 111 nối tràn; Kim 010 tách. Mỗi bản ghi khi đó ứng với một nhánh lưu đồ.

**Ví dụ "thử lại"** (câu hỏi phụ, cùng khung trước Kim). "Nếu thay Kim bằng X có mã 0001 thì sao?"
1. Tách lần 1 theo bit 2: cả ba mã đều có bit 2 bằng 0. Thùng 00 vẫn [Mozart, Crick] và vẫn đầy, thùng 01 rỗng, X vẫn chờ.
2. Thử lại: X tra 000, gặp thùng độ sâu 2 < 3, tách theo bit 3. Được 000: [X], 001: [Mozart, Crick], còn 010 và 011 trỏ thùng rỗng.

Không cần nhân đôi lần nào. Ví dụ này giải thích được mũi tên đậm "thử lại" ở `lec12-s04-05`. Ở lưu đồ, ghi chú cạnh ô tách: "chia cả bản ghi trong chuỗi tràn".

### Ưu tiên 4: Đếm bit tự do trước khi ra công thức (`lec12-s04-04b`)

Trang bất biến hiện không có hình, còn lời giải thích số mũ lại nằm hai trang sau. Đề xuất thêm ba khung nhỏ, thùng Mozart giữ cùng vị trí:
- Sau Mozart: mục `0`.
- Sau Einstein: `00`, `01`.
- Sau Gold: `000` tới `011`.

Ở mỗi khung, bit đầu "0" viền xanh lục là "cố định", các bit còn lại là dấu `*` tím "tự do". Dưới khung ghi 3 − 1 = 2 bit tự do, nên 2² = 4 mục. Dãy "Mozart: 1 → 2 → 4" đặt ngay dưới ba khung, kèm câu hỏi: "Mozart có bị chép thành 4 bản ghi không? Vậy cái gì tăng gấp 4?".

Viết lại dòng "Trực quan" cho rõ chủ ngữ: "Giữ nguyên g, tách một thùng: mỗi thùng con nhận một nửa số mục của thùng cũ."

---

## 4. Góp ý thêm theo trang

- **`lec12-s04-00`.** Thêm hai đường nhỏ có đánh số: B+-Tree ①–⑤ (20,5 ms), băm ① (4,1 ms), và vạch 10 ms. Chữ hiện tại đúng nhưng chưa thành hình.
- **`lec12-s04-01`.** Ngoài Ưu tiên 1, thêm câu hỏi "Thùng 4 trống, sao không đặt 98345 vào đó?" (lần tra sau vẫn tính ra 5). Câu này chuẩn bị cho bất biến (I3) và câu hỏi dẫn sang băm mở rộng: "tạo thêm chỗ cho riêng thùng quá đông mà vẫn tra đúng".
- **`lec12-s04-03`.**
  - Đổi "Thùng đầy thì dùng thêm một bit để chia đôi" thành "…nếu các mã còn phân biệt được".
  - Ghi "mã băm 32 bit, hiện 4 bit đầu", để chữ "32 bit" ở `lec12-s04-08b` không xuất hiện đột ngột.
  - Tiêu đề nói "ba lần chèn đầu" nhưng hình chỉ có trước và sau Mozart. Thêm một lượt bấm Srinivasan, rồi Wu vào thùng rỗng, hoặc đổi tiêu đề.
- **`lec12-s04-05`.** Phóng lưu đồ chiếm khoảng 2/3 chiều ngang, rút "Đầu vào/Đầu ra" về một dòng. Gắn tên ví dụ dưới mỗi nhánh: El Said (còn chỗ), Brandt (trùng hết), Einstein, Gold (nhân đôi rồi tách), Katz, Kim (chỉ tách). Câu chốt: **"Nhân đôi tạo thêm địa chỉ; tách tạo thêm nơi chứa."** Chữ "băm chưa trùng hết" hơi tắt; nên viết "mã băm chưa trùng hết".
- **`lec12-s04-06`.** Đổi màu ô g và ô độ sâu sang tím và xanh lục cho khớp các trang khác. Đổi tiêu đề cột "Đầy" thành "Đầy trước khi chèn?". Nếu còn chỗ, thêm ba khung nhỏ cho Gold (4 mục, 3 thùng; rồi 8 mục, 3 thùng; rồi 8 mục, 4 thùng), vì trang sau đòi sinh viên đọc ngay bảng 8 dòng.
- **`lec12-s04-07`.** Trước bốn đáp án, thêm bốn câu dẫn theo đúng thứ tự lưu đồ:
  1. Katz tra mục nào?
  2. Thùng còn chỗ không?
  3. Mã có trùng hết không?
  4. Mấy mục trỏ tới thùng?
- **`lec12-s04-08`.** Đường tra Music trên trang "chèn Katz" vẫn kéo mắt khỏi phép tách. Cho đường này hiện ở lượt bấm sau, kèm dòng "8 mục · 5 thùng · 7 bản ghi".
- **`lec12-s04-09`.** Thêm ba câu ngắn cạnh hình:
  - **(3) nhân đôi:** "mục p sinh p0, p1 kề nhau, cùng trỏ thùng cũ, nên vẫn liên tiếp".
  - **(4) tách:** "trước khi tách luôn có g_j < g (bằng nhau thì đã nhân đôi). Các mục chung tiền tố xếp liền theo thứ tự nhị phân; chia theo bit kế tiếp được nửa đầu (bit 0) và nửa sau (bit 1), mỗi nửa vẫn liên tiếp".
  - **Kết luận:** "bản ghi v mang tiền tố của thùng chứa nó (I3); mục tra bằng g bit đầu của h(v) cũng mang tiền tố ấy nên trỏ đúng thùng đó (I2); vậy tra bảng luôn tới thùng, hoặc chuỗi tràn, chứa v".

---

## 5. Kết luận

Vòng này có ba cải thiện thực chất:
- Đường tra Music với nhãn "bỏ Crick" (`lec12-s04-08b`).
- Điều kiện "băm chưa trùng hết" và "bit g_j + 1" được đưa vào phần chữ của thuật toán (`lec12-s04-05`).
- Đầu vào đường tra đổi thành khóa Music (`lec12-s04-08`).

Dữ liệu xuyên suốt vẫn là điểm mạnh nhất: 12 giảng viên đủ để minh họa mọi nhánh của thuật toán.

Ba chỗ hổng lớn vẫn còn đúng như vòng trước:
1. Chi phí 15151 và phạm vi của 36,9 ms.
2. Trang hai độ sâu không có hình.
3. Lần chèn Kim chỉ có kết quả, chưa có diễn biến, và mũi tên "thử lại" chưa có ví dụ.

Vì phần Kể lại còn các chỗ "không rút ra được từ trang chiếu" ở `lec12-s04-01`, `02`, `04`, `04b`, `05`, `08b`, `09`, ba tiêu chí có điều kiện chưa thể đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 9,0 |

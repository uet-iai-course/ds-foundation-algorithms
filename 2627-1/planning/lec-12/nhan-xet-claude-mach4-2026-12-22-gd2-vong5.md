# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chỉ mục băm", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `0df0fbf`; 12 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-21-gd2-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 9,0; Mạch dẫn dắt 8,5; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc lần lượt 12 ảnh trong `trang/`, đọc công thức trong `mach.md`, đối chiếu với `nhan-xet-truoc.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này.

**Kiểm lại số liệu: không thấy sai sót.**
- **Băm tĩnh:** tổng chữ số mod 8 của cả 12 mã ở `lec12-s04-01` đều đúng. Ví dụ 76766 → 32 → 0; 58583 và 98345 → 29 → 5.
- **Bảng đăng ký học:** 480 thùng; 20,8 bản ghi mỗi thùng; 208,3 bản ghi mỗi thùng khi bảng tăng; ⌈208,3/25⌉ = 9 khối; 36,9 ms.
- **Băm mở rộng:** tôi chạy lại 12 lần chèn theo thứ tự Srinivasan, Wu, Mozart, Einstein, El Said, Gold, Katz, Califieri, Singh, Crick, Brandt, Kim. Các điểm sau đều khớp:
  - Gold tách theo bit 3, ra 100: [Einstein, Gold] và 101: [Wu].
  - Katz tách theo bit 3; El Said sang 110.
  - Brandt nối thùng tràn.
  - Kim tách theo bit 2: Mozart và Crick cùng ở lại 00x, thùng 01x mới tạo còn rỗng, thử lại thì Kim vào 01x.
  - Hai tổng 4+1+1+1+1 = 8 và 2+2+1+1+1+1 = 8.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Mạch 1 đặt ngưỡng 10 ms mỗi truy vấn, tức tối đa 2 khối rời. B+-Tree 4 mức trên `takes` đọc 5 khối. Phần này hỏi: có tính thẳng ra khối chứa khóa để chỉ đọc 1 khối không?

Phần này đi qua ba bước:
1. **Băm tĩnh** làm được việc đó khi thùng không tràn. Nhưng số thùng cố định, nên bảng tăng gấp 10 thì chuỗi tràn dài 9 khối. Muốn thêm thùng thì phải băm lại cả tệp.
2. **Băm mở rộng** dùng một bảng địa chỉ trong bộ nhớ và chỉ tách thùng đầy.
3. **Chứng minh** ba bất biến, để biết tra bảng luôn tới đúng thùng.

**Chỗ hổng về ý đồ.** Dòng cuối "`takes`: 4,1 < 36,9 ms" ở `lec12-s04-09` khẳng định băm mở rộng đưa `takes` về 1 khối. Nhưng trang không cho biết `takes` 100 000 bản ghi cần bao nhiêu thùng, g bằng bao nhiêu, bảng địa chỉ lớn bao nhiêu, có vừa bộ nhớ không, và vì sao không có chuỗi tràn. **Không rút ra được từ trang chiếu** (`lec12-s04-09`). Em nhắc lại được câu kết, nhưng không tự giải thích được.

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh: tra cứu và chèn (`lec12-s04-01`)

- **Ý tưởng:** tính số thùng thẳng từ khóa, rồi chỉ đọc thùng đó.
- **Cách chạy:**
  1. Cộng các chữ số của mã, chia 8 lấy dư, được số thùng.
  2. Đọc thùng đó, một khối.
  3. Chưa thấy thì đọc tiếp xuống thùng tràn.
  4. Khi chèn mà thùng đầy thì nối thùng tràn (① 58583). Thùng tràn còn chỗ thì đặt vào đó (② 98345).
- **Vì sao giải được vấn đề:** địa chỉ tính trong bộ nhớ, không phải đi qua các mức cây. Tìm 22222 chỉ tốn 1 khối, 4,1 ms.
- **Khác B+-Tree ở đâu:** không có đường đi từ gốc xuống lá.
- **Đã rõ hơn vòng trước.** Câu "Khóa không có hay khóa lặp: phải đọc cả chuỗi" giải thích được khi nào phải đọc hết chuỗi.
- **Còn vướng nhẹ.**
  - Nhãn "đọc cả chuỗi" vẫn gắn vào đường tìm 98345, một khóa có thật và duy nhất. Em dễ hiểu nhầm là lần tìm nào cũng đọc hết chuỗi.
  - Trên hình không có ca "khóa không có".
  - Bảng ở trang này tra theo mã, mã không lặp. Vậy "khóa lặp" ứng với ví dụ nào, trang không chỉ ra.

#### B. Băm tĩnh có dự phòng (`lec12-s04-02`)

- **Ý tưởng:** cấp sẵn thêm 20% số thùng.
- **Cách chạy:** 10 000/25 = 400 khối; nhân 1,2 được 480 thùng.
  - Ban đầu mỗi thùng nhận khoảng 21 bản ghi, chưa tới 25.
  - Bảng tăng lên 100 000 bản ghi mà vẫn 480 thùng: thùng tải trung bình có khoảng 208 bản ghi, tức 9 khối.
  - Tra một khóa không có phải đọc cả 9 khối, 36,9 ms.
- **Vì sao chỉ giúp một thời gian:** số thùng không đổi, nên dữ liệu thêm vào chỉ còn chỗ trong chuỗi tràn. Muốn thêm thùng thì phải băm lại, tức đọc và ghi mọi khối.
- **Khớp với trang trước:** chữ "tra khóa không có" nay ăn khớp với câu mới ở `lec12-s04-01`.

#### C. Băm mở rộng: tra cứu (`lec12-s04-03`, `lec12-s04-08`, `lec12-s04-08b`)

- **Ý tưởng:** một bảng địa chỉ trong bộ nhớ, tra bằng g bit đầu của mã băm. Nhiều mục có thể cùng trỏ một thùng.
- **Cách chạy:**
  1. Lấy g bit đầu của mã. Ví dụ Music 0011 với g = 3 cho mục 001.
  2. Theo con trỏ tới thùng, đọc 1 khối, 4,1 ms.
  3. Thùng có tràn thì đọc tiếp. Comp. Sci. đọc 2 khối, 8,2 ms.
- **Vì sao giải được vấn đề:** hình `lec12-s04-08` chia hai vùng "bộ nhớ" (bảng) và "đĩa" (thùng). Vậy chỉ thùng tốn khối đọc.
- **Khác băm tĩnh ở đâu:** có thêm một tầng con trỏ. Nhờ tầng này, số thùng tăng được mà không phải băm lại cả tệp.
- **Còn vướng:**
  - Nhãn "bỏ Crick" đặt cạnh thùng [Mozart, Crick] (`lec12-s04-08b`). Em có thể đọc thành "xóa Crick khỏi thùng" thay vì "tra Music thì loại Crick vì khác khoa".
  - Vì sao đổi từ băm theo mã sang băm theo khoa, trang không nói (`lec12-s04-03`).

#### D. Băm mở rộng: chèn (`lec12-s04-05` → `lec12-s04-08b`)

- **Ý tưởng:** thùng đầy thì chỉ tách thùng đó theo bit kế tiếp. Nếu chỉ một mục trỏ tới thùng thì phải nhân đôi bảng trước, để có mục cho thùng mới.
- **Cách chạy (theo lưu đồ):**
  1. Tra bảng.
  2. Thùng còn chỗ thì chèn (El Said, Califieri, Singh, Crick).
  3. Thùng đầy, và cả thùng lẫn v trùng mọi bit băm, thì nối thùng tràn (Brandt).
  4. Nếu không, xét độ sâu. g_j = g nghĩa là chỉ "1 mục" trỏ tới thùng, nên phải nhân đôi bảng; Einstein đi qua 1 → 2 → 1 mục.
  5. Tách: thêm một thùng, chia các mục và bản ghi theo bit g_j + 1, độ sâu thùng tăng 1.
  6. Thử lại từ bước 1.
- **Hai ca đáng chú ý:**
  - Katz: g_j < g, nên chỉ tách theo bit 3, không nhân đôi.
  - Kim: khung "trước Kim" cho thấy 4 mục 000–011 trỏ thùng [Mozart, Crick] độ sâu 1. Tách theo bit 2 thì thùng mới rỗng, thử lại thì Kim vào thùng mới. **Vòng trước còn thiếu, nay đã có.**
- **Vì sao giải được vấn đề:** chỉ thùng quá đông bị tách. Chuỗi tràn chỉ xuất hiện khi không còn bit nào phân biệt được các bản ghi.
- **Khác băm tĩnh ở đâu:** số thùng tăng theo dữ liệu, và tăng đúng chỗ cần.
- **Hai độ sâu (`lec12-s04-04`), nay có hình.** Bảng 4 mục có hai thùng. Viền xanh ở bit đầu là "1 bit chọn thùng"; bit thứ hai tô nhạt là "bit tự do". Em nhìn thấy được vì sao 2 mục cùng trỏ một thùng.
  - **Còn vướng:** dòng "g_j = g = 1 → g_j = 1 < g = 2" có mũi tên nhưng không nói sự kiện gì làm g tăng. Hình cũng không ghi "sau khi nhân đôi". Ở trang này em chưa học nhân đôi; hai trang sau (`lec12-s04-06`) em mới hiểu.

#### E. Chứng minh bất biến (`lec12-s04-04b`, `lec12-s04-09`)

- **Ý tưởng:** (I1)–(I3) đúng lúc khởi tạo và được giữ qua mọi thao tác chèn, nối tràn, nhân đôi, tách.
- **Cách chạy:**
  1. Khởi tạo: g = 0, một thùng, một mục.
  2. Chèn và nối tràn không đổi mục.
  3. Nhân đôi: mục "1" thành "10, 11", hai mục liền nhau, vẫn tiền tố 1, g_j giữ nguyên.
  4. Tách: chỉ xảy ra khi g_j < g, nên g_j + 1 ≤ g. Các mục chia "nửa đầu" (tiền tố 10) và "nửa sau" (tiền tố 11); bản ghi chia theo "cùng bit".
- **Đã rõ hơn vòng trước:** nhãn "tiền tố 1", "tiền tố 10", "tiền tố 11" giúp em thấy tính liên tiếp là hệ quả của tiền tố chung.
- **Còn vướng:**
  - Câu kết "theo (I3), (I2), tra h(v) tới thùng chứa v" vẫn bỏ bước giữa. Em phải tự nối: v mang tiền tố của thùng, nên mục tra bằng g bit đầu cũng mang tiền tố đó. Rồi em phải hiểu (I2) là "mọi mục có tiền tố đó đều trỏ tới thùng". Cách viết hiện tại, "nhận … mục … chung tiền tố", không nói thẳng điều này.
  - Chữ "nhận" mơ hồ: em phải đoán nghĩa là "được trỏ tới".

### 1.3. Các công thức chính

| Trang | Công thức | Kể bằng lời |
|---|---|---|
| `lec12-s04-01` | h(98345) = 29 mod 8 = 5 | Cộng chữ số rồi lấy dư khi chia 8, được số thùng. |
| `lec12-s04-01` | 1·(4 + 0,1) = 4,1 ms | Đọc 1 khối rời: một lần định vị cộng một lần truyền. |
| `lec12-s04-01` | (1 + c)(4 + 0,1) = 8,2 ms | Khối chính cộng c khối tràn, mỗi khối một lần đọc rời. |
| `lec12-s04-02` | n_B = (n_r/f_r)(1 + d) = 480 | Số khối tối thiểu, cộng thêm 20% dự phòng. |
| `lec12-s04-02` | 10 000/480 ≈ 20,8 < 25 | Tải trung bình mỗi thùng còn dưới sức chứa một khối. |
| `lec12-s04-02` | ⌈208,3/25⌉ = 9 = 1 + 8 | Khi bảng tăng, thùng tải trung bình cần 1 khối chính và 8 khối tràn. |
| `lec12-s04-02` | 9(4 + 0,1) = 36,9 ms > 10 ms | Tra khóa không có phải đọc cả 9 khối rời, nên vượt ngưỡng. |
| `lec12-s04-04` | g_j = g = 1 → g_j = 1 < g = 2 | Bảng nhìn 2 bit, thùng Mozart chỉ cần 1 bit. Hình cho thấy 2 mục trỏ chung thùng. **Sự kiện gây ra mũi tên (nhân đôi) không có trên trang này.** |
| `lec12-s04-05` | g ← g + 1; g_j ← g_j + 1 | Nhân đôi: bảng nhìn thêm 1 bit. Tách: thùng nhìn thêm 1 bit. |
| `lec12-s04-06` | 1 → 2 → 1 | Số mục trỏ tới thùng nhận Einstein: trước, sau nhân đôi, sau tách. |
| `lec12-s04-04b` | (I1)–(I3); 2^(g−g_j) | Có g − g_j bit tự do sau tiền tố, nên có 2^(g−g_j) mục trỏ tới thùng. |
| `lec12-s04-04b` | Mozart: 1 → 2 → 4 | g tăng từ 1 tới 3, g_j của Mozart giữ 1, nên số mục gấp đôi mỗi lần. Khớp với 4 mũi tên vào Mozart ở `lec12-s04-07`. |
| `lec12-s04-04b` | g_j = g ⇒ 1; g_j < g ⇒ ≥ 2 | Một mục thì phải nhân đôi trước khi tách; từ hai mục trở lên thì chia luôn các mục sẵn có. |
| `lec12-s04-08` | 2^(3−2) = 2 → 2^(3−3) = 1; 4+1+1+1+1 = 8 | Thùng Srinivasan có 2 mục; tách xong mỗi thùng con 1 mục. Cộng lại đủ 8 mục. |
| `lec12-s04-08b` | 0**0**11 \| 0**1**00; 2+2+1+1+1+1 = 8 | Bit 2 tách Mozart khỏi Kim; 4 mục của thùng cũ chia đôi. Thùng tràn không có mục riêng. |
| `lec12-s04-09` | 2^(0−0) = 1; g_j < g ⇒ g_j + 1 ≤ g; (3); (4) | Khởi tạo đúng; tách không làm g_j vượt g; nhân đôi gấp đôi số mục; tách chia đôi số mục. |
| `lec12-s04-09` | `takes`: 4,1 < 36,9 ms | 4,1 ms là 1 khối; 36,9 ms là băm tĩnh quá tải. Vì sao băm mở rộng trên `takes` đạt 1 khối (bao nhiêu thùng, g bao nhiêu, bảng có vừa bộ nhớ không, vì sao không tràn) thì **không rút ra được từ trang chiếu**. Dòng này lại đặt giữa phần chứng minh, không liên quan tới các bất biến. |

**Những chỗ "không rút ra được từ trang chiếu":**
- `lec12-s04-09`: căn cứ cho dòng `takes` 4,1 < 36,9 ms. Đây là chỗ hổng chính, vì nó đóng ý đồ của cả mạch.
- `lec12-s04-04`: sự kiện làm g tăng từ 1 lên 2. Chỗ này nhẹ, vì hai trang sau đã giải quyết.

---

## 2. Đối chiếu với các đề xuất lần trước

### 2.1. Đã thực hiện

| Đề xuất lần trước | Trang | Mức thực hiện, đánh giá |
|---|---|---|
| Hình cho trang hai độ sâu (Ưu tiên 3) | `lec12-s04-04` | **Tốt.** Hình có bảng 4 mục, chú thích "2 bit tra bảng", và hai lớp tô "1 bit chọn thùng" / "bit tự do". Đây là thay đổi giá trị nhất vòng này. Chỉ còn thiếu nhãn trạng thái: hình là "ngay sau nhân đôi, lúc chèn Einstein". |
| Khung "trước Kim" (Ưu tiên 4) | `lec12-s04-08b` | **Tốt.** Khung trước Kim có 4 mục 000–011 trỏ thùng [Mozart, Crick] độ sâu 1, Kim 0100 nét đứt. Có thêm nhãn "mới tách: rỗng / thử lại: Kim". Ca thùng mới rỗng nay đã nói ra. Câu hỏi phụ "nếu Kim là 0001?" chưa có, nhưng không bắt buộc. |
| Bỏ dòng "Music: 4,1 < 36,9" khỏi trang Katz (Ưu tiên 2) | `lec12-s04-08` | **Một nửa.** Trang Katz nay chỉ nói về phép tách, gọn hơn. Nhưng dòng `takes` 4,1 < 36,9 chỉ được chuyển sang trang chứng minh `lec12-s04-09`, vẫn không có phép tính cho `takes`, và đặt sai chỗ. |
| Gỡ mâu thuẫn "đọc cả chuỗi" với khóa chính (Ưu tiên 1) | `lec12-s04-01`, `lec12-s04-02` | **Khá, bằng chữ.** Câu "Khóa không có hay khóa lặp: phải đọc cả chuỗi" và chữ "tra khóa không có" ở `lec12-s04-02` gỡ được mâu thuẫn. Hình thì chưa sửa: nhãn "đọc cả chuỗi" vẫn gắn vào lần tìm 98345, và không có ca khóa vắng mặt. |
| Viết (I2) theo tiền tố; nhãn tiền tố ở hình chứng minh (Ưu tiên 5) | `lec12-s04-09`, `lec12-s04-04b` | **Một nửa.** Hình `lec12-s04-09` đã có "tiền tố 1 / 10 / 11". Nhưng (I2) ở `lec12-s04-04b` vẫn viết "nhận … mục liên tiếp, chung tiền tố", và câu kết chứng minh vẫn bỏ bước giữa. |

### 2.2. Chưa thực hiện

| Đề xuất | Trang |
|---|---|
| Phép tính đóng mạch cho `takes` (số thùng, g, kích thước bảng) và hai thanh so sánh | `lec12-s04-08b` hoặc trang mới |
| Vế đối chiếu "băm lại cả tệp ↔ tách một thùng, sửa bảng trong bộ nhớ"; ghi "mã 32 bit, hiện 4 bit đầu"; đổi tiêu đề "ba lần chèn đầu" | `lec12-s04-03` |
| Ghi tên ví dụ dưới mỗi nhánh lưu đồ; thêm "thử lại" vào phần chữ | `lec12-s04-05` |
| Đổi tiêu đề cột "Đầy" thành "Đầy trước khi chèn?"; thêm dãy 1 → 2 → 1 cho Gold | `lec12-s04-06` |
| Hình ba khung Mozart 1 / 2 / 4 mục | `lec12-s04-04b` |
| Câu dẫn đường trước bốn đáp án | `lec12-s04-07` |
| Câu "dừng được chưa?" trên đường tra Comp. Sci. | `lec12-s04-08b` |
| Chia lượt bấm. `mach.md` vẫn không có dấu ⟨bấm⟩ nào. | toàn mạch |

**Nhận định chung.** Vòng này sửa đúng những chỗ cần hình: hai độ sâu và diễn biến Kim. Đó là hai chỗ hổng lớn về trực quan của vòng trước, nay đã được gỡ. Chỗ hổng còn lại nằm ở ý đồ: mạch mở bằng `takes` nhưng chưa đóng lại bằng một phép tính cho `takes`. Ngoài ra còn nhiều sửa nhỏ về chữ chưa làm.

---

## 3. Những điều cần sửa trước hết

### Ưu tiên 1: Đóng mạch bằng phép tính cho `takes`

Gỡ dòng "`takes`: 4,1 < 36,9 ms" khỏi `lec12-s04-09`, để trang chứng minh chỉ nói về bất biến. Thêm một trang mới **"Quay lại `takes`"** ngay sau `lec12-s04-08b`, hoặc một khối cuối `lec12-s04-08b`.

**Nội dung:**
- **Giả thiết:** băm theo khóa chính của `takes`, nên các mã băm 32 bit khác nhau, và nhánh "trùng mọi bit" (thùng tràn) không xảy ra.
- **Số thùng:** 100 000/25 = 4 000 khối là tối thiểu. Thùng sau khi tách thường đầy từ một nửa trở lên, nên có cỡ 4 000–8 000 thùng.
- **Kích thước bảng:** g cỡ 12–13, tức 4 096–8 192 mục. Với con trỏ 8 byte, bảng cỡ 32–64 KB, vừa bộ nhớ. Ghi rõ đây là ước lượng khi các thùng tách khá đều.
- **Chi phí:**
  - Tra một khóa: 1 khối, 4,1 ms < 10 ms.
  - Chèn mà phải tách: đọc 1 khối, ghi 2 khối, sửa bảng trong bộ nhớ.
  - Băm tĩnh muốn thêm thùng thì phải băm lại cả tệp: đọc và ghi mọi khối.

**Hình đề xuất:** hai thanh ngang cùng tỉ lệ, theo phong cách `lec12-s01-04b`.
- "Băm tĩnh, 480 thùng: 9 khối, 36,9 ms": 9 đoạn định vị xanh lam, mỗi đoạn kèm một mẩu truyền đỏ gạch.
- "Băm mở rộng, g ≈ 12: 1 khối, 4,1 ms".
- Vạch nét đứt ở 10 ms.

**Câu chốt:** "Dữ liệu tăng 10 lần: băm tĩnh kéo dài chuỗi tràn, băm mở rộng thêm thùng và mục." Trang này cũng giải thích sẵn nhãn "băm, không tràn: 1 khối" và "bảng trong bộ nhớ" ở `lec12-s06-03b`, `lec12-s06-02`.

### Ưu tiên 2: Hình `lec12-s04-01` khớp với câu mới

- Đổi nhãn trên mũi tên từ thùng 5 xuống thùng tràn thành **"chưa thấy: đọc tiếp"**.
- Thêm một lần tìm nét đứt: **50000** (5+0+0+0+0 = 5, vào thùng 5). Đọc khối chính, đọc thùng tràn, không thấy. Nhãn: "không có: chỉ biết khi đã đọc hết chuỗi · 2 khối · 8,2 ms".
- Thêm một dòng nhỏ: "Khóa lặp: gặp ở băm theo khoa (Comp. Sci., `lec12-s04-08b`)". Câu "khóa lặp" khi đó có ví dụ, và lựa chọn băm theo khoa ở `lec12-s04-03` có lý do.

### Ưu tiên 3: Nối `lec12-s04-02` → `lec12-s04-03` và gọi tên sự kiện ở `lec12-s04-04`

- **`lec12-s04-03`:**
  - Thêm câu đầu trang: "Băm tĩnh thêm thùng thì băm lại cả tệp; băm mở rộng thêm thùng thì chỉ tách thùng đầy và sửa bảng trong bộ nhớ."
  - Thêm câu: "Băm theo khoa: 12 giảng viên, khoa lặp lại, mã băm 32 bit, hình chỉ hiện 4 bit đầu."
  - Đổi tiêu đề thành "chèn Mozart". Nếu giữ tiêu đề cũ thì ghi dưới khung trái "Srinivasan, Wu vào thùng rỗng".
  - Ô độ sâu xanh lục xuất hiện trước định nghĩa. Thêm chú thích "ô xanh: độ sâu cục bộ (trang sau)", hoặc để ô này hiện ở lượt bấm sau.
- **`lec12-s04-04`:**
  - Trên hình ghi "ngay sau khi nhân đôi bảng (lúc chèn Einstein, `lec12-s04-06`)".
  - Trên mũi tên của công thức Mozart ghi chữ nhỏ "nhân đôi": g_j = g = 1 →(nhân đôi) g_j = 1 < g = 2.
  - Thêm câu chốt: "g đếm bit của bảng, g_j đếm bit của thùng; g_j < g thì nhiều mục trỏ chung một thùng."

### Ưu tiên 4: (I2) theo tiền tố và câu kết chứng minh (`lec12-s04-04b`, `lec12-s04-09`)

- **(I2) mới:** "Thùng j được trỏ bởi **đúng những mục bắt đầu bằng tiền tố p_j** (g_j bit): có 2^(g−g_j) mục như vậy, liền nhau theo thứ tự nhị phân."
- **Hình nhỏ cho `lec12-s04-04b`:** ba khung thùng Mozart.
  - Mục `0`.
  - Mục `00`, `01`.
  - Mục `000`–`011`.

  Bit "0" viền xanh lục, các bit sau tô nhạt. Dưới mỗi khung ghi "0 / 1 / 2 bit tự do: 1 / 2 / 4 mục". Trang hiện chỉ có chữ, trong khi dãy 1 → 2 → 4 là chỗ dễ vẽ nhất.
- **Câu kết ở `lec12-s04-09`:** viết thành chuỗi ba bước.
  - v ở thùng j, nên h(v) bắt đầu bằng p_j (I3).
  - Vậy g bit đầu của h(v) bắt đầu bằng p_j.
  - Theo (I2), mục đó trỏ tới j.
- **Giả thiết:** đổi "chỉ chèn" thành "Giả thiết: chỉ chèn, không xóa".

### Ưu tiên 5: Lượt bấm cho ba trang diễn biến

`mach.md` vẫn không có ⟨bấm⟩ nào, nên mọi trang hiện hết trong một lần.
- **`lec12-s04-06`:** khung trước → khung nhân đôi → khung tách, thử lại → bảng ba dòng.
- **`lec12-s04-08`:** phép tách Katz trước, đường tra Music sau.
- **`lec12-s04-08b`:** đây là trang dày nhất. Chia bốn lượt:
  1. Bốn lần chèn dễ: Califieri, Singh, Crick, Brandt.
  2. Khung trước Kim.
  3. Trạng thái sau Kim.
  4. Ba đường tra kèm số khối.

---

## 4. Góp ý thêm theo trang

- **`lec12-s04-05`:**
  - Dưới mỗi nhánh lưu đồ ghi tên ví dụ: còn chỗ là El Said; trùng hết là Brandt; nhân đôi rồi tách là Einstein, Gold; chỉ tách là Katz, Kim.
  - Đổi ô "độ sâu bằng nhau?" thành "g_j = g?".
  - Phần chữ thêm bước 3 "thử lại từ tra bảng", cho khớp mũi tên đậm.
  - Lưu đồ còn nhỏ so với nửa trang trống bên dưới; nên phóng to.
- **`lec12-s04-06`:**
  - Đổi tiêu đề cột thành "Đầy trước khi chèn?".
  - Dòng Gold nên có dãy "thùng nhận Gold: 1 → 2 → 1", vì trang sau đòi sinh viên đọc ngay bảng 8 mục.
- **`lec12-s04-07`:** trước bốn đáp án, thêm bốn câu dẫn theo lưu đồ:
  1. Katz tra mục nào?
  2. Thùng còn chỗ không?
  3. Mã có trùng hết không?
  4. Mấy mục trỏ tới thùng?
- **`lec12-s04-08b`:**
  - Đổi nhãn "bỏ Crick" thành "tra Music: bỏ Crick (khác khoa)" và đặt sát đường tra Music, để không bị đọc thành phép xóa.
  - Trên đường Comp. Sci., sau khối đầu, ghi "đã thấy Srinivasan, Katz; dừng được chưa? Chưa: khoa lặp". Câu này ghép với "khóa lặp" ở `lec12-s04-01`.
- **`lec12-s04-00`:** có thể thêm hai đường nhỏ cùng tỉ lệ:
  - B+-Tree ①–⑤, 20,5 ms;
  - băm ①, 4,1 ms;
  - kèm vạch 10 ms.

  Trang mở và trang đóng mới (Ưu tiên 1) khi đó soi chiếu nhau.

---

## 5. Kết luận

Vòng này gỡ được hai chỗ hổng lớn nhất về trực quan:
- Hình hai độ sâu ở `lec12-s04-04` cho thấy "2 bit tra bảng, 1 bit chọn thùng, 1 bit tự do".
- Khung "trước Kim" ở `lec12-s04-08b` làm rõ ca tách mà thùng mới rỗng.

Mâu thuẫn "đọc cả chuỗi" ở `lec12-s04-01` cũng đã được gỡ bằng chữ. Đến nay sinh viên kể lại được trọn thuật toán băm mở rộng, cả tra cứu lẫn chèn, chỉ từ mặt trang.

Chỗ còn thiếu chủ yếu là **lời đóng mạch cho `takes`**. Mạch mở bằng câu hỏi về `takes`, nhưng kết thúc bằng một dòng 4,1 < 36,9 ms không có căn cứ, lại đặt trong trang chứng minh. Vì phần Kể lại còn chỗ "không rút ra được" ở ý đồ và ở ý 3 (`lec12-s04-09`), hai tiêu chí "Ý đồ của mạch" và "Liên kết ví dụ–toán" chưa đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 9,0 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 9,0 |

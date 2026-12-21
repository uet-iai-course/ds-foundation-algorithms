# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chỉ mục băm", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fe77637`; 12 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-22-gd2-vong5.md`.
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

**Kiểm lại số liệu: không thấy sai.**
- **Băm tĩnh:** tổng chữ số mod 8 của cả 12 mã ở `lec12-s04-01` đều đúng. Ví dụ 76766 → 32 → 0; 58583 và 98345 → 29 → 5.
- **Bảng đăng ký học** (`lec12-s04-02`): 480 thùng; 20,8 bản ghi mỗi thùng; khi bảng tăng là 208,3 bản ghi mỗi thùng, ⌈208,3/25⌉ = 9 khối, 36,9 ms. Các số này đúng.
- **Băm mở rộng:** tôi chạy lại 12 lần chèn. Các bước nhân đôi và tách của Einstein, Gold, Katz, Kim đều đúng. Brandt nối thùng tràn đúng. Hai tổng 4+1+1+1+1 = 8 và 2+2+1+1+1+1 = 8 đúng. Ba đường tra Music, Physics, Comp. Sci. đúng.
- **Phép tính mới ở `lec12-s04-09`:** 100 000/25 = 4 000, và 2¹² = 4 096 ≥ 4 000 nên g ≥ 12. Phép tính đúng.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Mạch 1 đặt ngưỡng 10 ms cho mỗi truy vấn, tức đọc tối đa 2 khối rời. Mạch 3 cho thấy B+-Tree 4 mức trên `takes` phải đọc 5 khối. Phần này hỏi: có cách nào tính thẳng ra khối chứa khóa để chỉ đọc 1 khối không? Mạch đi qua ba bước:
1. **Băm tĩnh** làm được việc đó khi thùng chưa tràn. Nhưng số thùng cố định: bảng tăng 10 lần thì chuỗi tràn dài 9 khối, còn muốn thêm thùng thì phải băm lại cả tệp.
2. **Băm mở rộng** dùng một bảng địa chỉ trong bộ nhớ và chỉ tách thùng đầy.
3. **Chứng minh** ba bất biến, để biết tra bảng luôn tới đúng thùng. Cuối cùng, mạch quay lại `takes`: g ≥ 12, không tràn, 4,1 ms.

**Chỗ hổng về ý đồ (`lec12-s04-09`), đã hẹp lại nhưng chưa kín:**
- **Vì sao 2^g ≥ 4 000:** **không rút ra được từ trang chiếu.** Em đoán là "mỗi thùng cần ít nhất một mục". Nhưng trang không nói số thùng tối thiểu là 4 000, cũng không nói tổng số mục bằng 2^g (chính là tổng 4+1+1+1+1 = 8 = 2³ ở `lec12-s04-08`).
- **Vì sao c = 0, tức `takes` không có thùng tràn:** **không rút ra được từ trang chiếu.** Trang không nhắc rằng tra theo khóa chính thì mã băm khác nhau, nên nhánh "trùng mọi bit" của lưu đồ không xảy ra.
- **Bảng 4 096 mục có vừa bộ nhớ không:** **không rút ra được từ trang chiếu.**
- **Số 36,9 ms:** em đã gặp 36,9 ms hai lần. Ở mạch 2 và `lec12-s03-07` nó là thời gian tìm nhị phân, ở `lec12-s04-02` là băm tĩnh quá tải. Trang không ghi 36,9 ở đây là cái nào.
- **Vị trí:** khối `takes` nằm dưới hình "(4) tách" trên trang chứng minh, không có tiêu đề. Em đọc nó như một phần của chứng minh.

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh: tra cứu và chèn (`lec12-s04-01`)

- **Ý tưởng:** từ khóa tính thẳng ra số thùng, rồi chỉ đọc thùng đó.
- **Cách chạy:**
  1. Cộng các chữ số của mã, chia 8 lấy dư, được số thùng.
  2. Đọc thùng đó, tốn 1 khối.
  3. Chưa thấy thì theo mũi tên "chưa thấy: đọc tiếp" xuống thùng tràn.
  4. Khi chèn mà thùng đầy thì nối thùng tràn (① 58583). Thùng tràn còn chỗ thì đặt vào đó (② 98345).
- **Vì sao giải được vấn đề:** địa chỉ được tính ra, không phải đi từ gốc xuống lá. Tìm 22222 chỉ tốn 1 khối, 4,1 ms.
- **Khác B+-Tree ở đâu:** không có các mức chỉ mục.
- **Đã rõ hơn vòng trước:** nhãn mới "chưa thấy: đọc tiếp" khớp với câu "Khóa không có hay khóa lặp: phải đọc cả chuỗi". Mâu thuẫn cũ, khi một khóa có thật lại bị gắn nhãn "đọc cả chuỗi", đã hết.
- **Còn vướng nhẹ:** trên hình không có ca khóa vắng mặt. Bảng tra theo mã, mà mã không lặp, nên "khóa lặp" chưa có ví dụ nào trên trang.

#### B. Băm tĩnh có dự phòng (`lec12-s04-02`)

- **Ý tưởng:** cấp sẵn thêm 20% số thùng.
- **Cách chạy:** 400 khối nhân 1,2 được 480 thùng; ban đầu mỗi thùng chứa khoảng 21 bản ghi.
- **Khi bảng tăng lên 100 000 bản ghi** mà vẫn 480 thùng:
  - thùng tải trung bình có khoảng 208 bản ghi, tức 9 khối;
  - tra một khóa không có phải đọc cả 9 khối, mất 36,9 ms.
- **Vì sao chỉ giúp một thời gian:** số thùng không đổi, nên dữ liệu mới chỉ còn chỗ trong chuỗi tràn. Muốn thêm thùng thì phải băm lại, tức đọc và ghi mọi khối.

#### C. Băm mở rộng: tra cứu (`lec12-s04-03`, `lec12-s04-08`, `lec12-s04-08b`)

- **Ý tưởng:** một bảng địa chỉ trong bộ nhớ, tra bằng g bit đầu của mã băm. Nhiều mục có thể trỏ chung một thùng.
- **Cách chạy:**
  1. Lấy g bit đầu. Ví dụ Music 0011 với g = 3 cho mục 001.
  2. Theo con trỏ tới thùng, đọc 1 khối, 4,1 ms.
  3. Có thùng tràn thì đọc tiếp. Comp. Sci. đọc 2 khối, 8,2 ms.
- **Vì sao giải được vấn đề:** hình `lec12-s04-08` chia hai vùng "bộ nhớ" (bảng) và "đĩa" (thùng). Vậy chỉ việc đọc thùng mới tốn khối.
- **Khác băm tĩnh ở đâu:** có thêm một tầng con trỏ. Nhờ tầng này, số thùng tăng được mà không phải băm lại cả tệp.
- **Còn vướng:**
  - Nhãn "bỏ Crick" (`lec12-s04-08b`) dễ đọc thành "xóa Crick khỏi thùng".
  - Trang không nói vì sao đổi từ băm theo mã sang băm theo khoa (`lec12-s04-03`).

#### D. Băm mở rộng: chèn (`lec12-s04-05` → `lec12-s04-08b`)

- **Ý tưởng:** thùng đầy thì chỉ tách thùng đó theo bit kế tiếp. Nếu chỉ có 1 mục trỏ tới thùng thì phải nhân đôi bảng trước, để thùng mới có mục.
- **Cách chạy theo lưu đồ:**
  1. Tra bảng.
  2. Thùng còn chỗ thì chèn.
  3. Thùng đầy, và cả thùng lẫn v trùng mọi bit băm, thì nối thùng tràn (Brandt).
  4. Nếu không, so độ sâu. Bằng nhau thì chỉ có 1 mục trỏ tới thùng, nên nhân đôi bảng.
  5. Tách: thêm một thùng, chia mục và bản ghi theo bit g_j + 1.
  6. Thử lại từ đầu.
- **Ví dụ:**
  - Einstein, Gold: nhân đôi rồi tách.
  - Katz: chỉ tách.
  - Kim: chỉ tách, thùng mới rỗng, thử lại thì Kim vào thùng mới (khung "trước Kim").
- **Hai độ sâu (`lec12-s04-04`):** nay hình ghi "sau nhân đôi, trước Einstein". Em hiểu: bảng nhìn 2 bit, thùng Mozart chỉ cần 1 bit, bit còn lại tự do, nên 2 mục trỏ chung một thùng.
  - **Vướng nhẹ:** chữ "nhân đôi" xuất hiện ở đây trước khi được định nghĩa ở `lec12-s04-05`. Em vẫn đoán được nhờ `lec12-s04-03`, nơi g tăng từ 0 lên 1.
- **Vì sao giải được vấn đề:** chỉ thùng quá đông mới bị tách. Thùng tràn chỉ xuất hiện khi không còn bit nào phân biệt được các bản ghi.

#### E. Chứng minh bất biến (`lec12-s04-04b`, `lec12-s04-09`)

- **Ý tưởng:** (I1)–(I3) đúng lúc khởi tạo và được giữ qua chèn, nối tràn, nhân đôi, tách.
- **Cách chạy:**
  1. Khởi tạo: 1 mục, 1 thùng.
  2. Chèn và nối tràn không đổi mục nào.
  3. Nhân đôi: mục "1" thành hai mục liền nhau "10, 11", cùng tiền tố 1.
  4. Tách: chỉ xảy ra khi g_j < g, nên g_j + 1 vẫn ≤ g. Các mục chia "nửa đầu / nửa sau", bản ghi chia theo "cùng bit".
- **Kể lại được, nhưng em phải tự nối:** câu kết "theo (I3), (I2), tra h(v) tới thùng chứa v" bỏ bước giữa. (I2) chỉ nói thùng j "nhận" 2^(g−g_j) mục chung tiền tố. Trang không nói thẳng rằng mọi mục mang tiền tố đó đều trỏ tới j, mà đây chính là điều cần để tra đúng.

### 1.3. Các công thức chính

| Trang | Công thức | Kể bằng lời |
|---|---|---|
| `lec12-s04-01` | h(98345) = 29 mod 8 = 5 | Cộng chữ số, lấy dư khi chia 8, được số thùng. |
| `lec12-s04-01` | 1·(4 + 0,1); (1 + c)(4 + 0,1) | Mỗi khối rời tốn một lần định vị (4 ms) và một lần truyền (0,1 ms). c là số khối tràn phải đọc thêm. |
| `lec12-s04-02` | n_B = (n_r/f_r)(1 + d) = 480 | Số khối tối thiểu, cộng 20% dự phòng. |
| `lec12-s04-02` | ⌈208,3/25⌉ = 9 = 1 + 8; 36,9 > 10 | Thùng tải trung bình cần 1 khối chính và 8 khối tràn. Tra khóa vắng phải đọc cả 9 khối, vượt ngưỡng. |
| `lec12-s04-04` | g_j = g = 1 → g_j = 1 < g = 2 | Sau nhân đôi, bảng nhìn 2 bit, thùng Mozart vẫn 1 bit. Hình đã ghi "sau nhân đôi", nhưng mũi tên trong công thức chưa có nhãn. |
| `lec12-s04-05` | g ← g+1; g_j ← g_j+1 | Nhân đôi: bảng nhìn thêm 1 bit. Tách: thùng nhìn thêm 1 bit. |
| `lec12-s04-06` | 1 → 2 → 1 | Số mục trỏ tới thùng nhận Einstein: trước, sau nhân đôi, sau tách. |
| `lec12-s04-04b` | 2^(g−g_j); Mozart 1 → 2 → 4 | g − g_j bit tự do sau tiền tố, nên có 2^(g−g_j) mục trỏ tới thùng. |
| `lec12-s04-08`, `lec12-s04-08b` | 4+1+1+1+1 = 8; 2+2+1+1+1+1 = 8 | Cộng số mục của mọi thùng thì được đúng 2^g. |
| `lec12-s04-09` | 2^(0−0) = 1; g_j+1 ≤ g; (3); (4) | Khởi tạo đúng; tách không làm g_j vượt g; nhân đôi gấp đôi số mục mỗi thùng, tách chia đôi số mục. |
| `lec12-s04-09` | `takes`: 100 000/25 = 4 000 | Cần ít nhất 4 000 khối. Còn "4 000 khối" nghĩa là "ít nhất 4 000 thùng" thì trang không nói. |
| `lec12-s04-09` | 2^g ≥ 4 000 ⇒ g ≥ 12 | **Không rút ra được từ trang chiếu:** vì sao số mục phải ≥ số thùng (mỗi thùng ≥ 1 mục, tổng mục = 2^g). |
| `lec12-s04-09` | c = 0: 4,1 < 36,9 ms | **Không rút ra được từ trang chiếu:** vì sao c = 0, và 36,9 là của phương pháp nào. |

**Các chỗ "không rút ra được từ trang chiếu":** cả ba nằm ở `lec12-s04-09`, đều thuộc khối đóng mạch `takes`:
1. Bước từ 4 000 khối sang 2^g ≥ 4 000.
2. Lý do c = 0.
3. Nhãn của 36,9 ms, và kích thước bảng.

---

## 2. Đối chiếu với các đề xuất lần trước

### 2.1. Đã thực hiện

| Đề xuất | Trang | Mức thực hiện |
|---|---|---|
| Đóng mạch bằng phép tính cho `takes` (Ưu tiên 1) | `lec12-s04-09` | **Một phần.** Đã có phép tính số khối, g ≥ 12 và c = 0, nên dòng "4,1 < 36,9" nay có căn cứ một nửa. Còn thiếu: lý do của 2^g ≥ 4 000 và của c = 0, kích thước bảng, nhãn của 36,9. Khối này vẫn nằm trên trang chứng minh chứ không có trang riêng, và chưa có hình so sánh. |
| Nhãn "chưa thấy: đọc tiếp" (Ưu tiên 2) | `lec12-s04-01` | **Tốt.** Hình nay khớp với câu "Khóa không có hay khóa lặp". |
| Ghi trạng thái lên hình hai độ sâu (Ưu tiên 3) | `lec12-s04-04` | **Tốt.** Hình có nhãn "sau nhân đôi, trước Einstein". |

### 2.2. Chưa thực hiện

| Đề xuất | Trang |
|---|---|
| Ca tìm khóa vắng (50000) trên hình; chỉ ra ví dụ "khóa lặp" | `lec12-s04-01` |
| Câu đối chiếu "băm lại cả tệp ↔ tách một thùng"; đổi tiêu đề "ba lần chèn đầu"; chú thích ô độ sâu xanh lục | `lec12-s04-03` |
| Nhãn "nhân đôi" trên mũi tên; câu chốt "g đếm bit của bảng, g_j đếm bit của thùng" | `lec12-s04-04` |
| (I2) viết theo tiền tố; hình ba khung Mozart 1/2/4 mục | `lec12-s04-04b` |
| Câu kết chứng minh viết thành ba bước; ghi "Giả thiết: chỉ chèn, không xóa" | `lec12-s04-09` |
| Tên ví dụ dưới các nhánh lưu đồ; "g_j = g?"; "thử lại" trong phần chữ | `lec12-s04-05` |
| Cột "Đầy trước khi chèn?"; dãy 1 → 2 → 1 cho Gold | `lec12-s04-06` |
| Câu dẫn đường trước bốn đáp án | `lec12-s04-07` |
| "tra Music: bỏ Crick (khác khoa)"; "dừng được chưa?" trên đường Comp. Sci. | `lec12-s04-08b` |
| Lượt bấm: `mach.md` vẫn không có dấu ⟨bấm⟩ nào | toàn mạch |

**Nhận định chung.** Vòng này làm đúng hướng ưu tiên số 1: mạch nay có câu trả lời cho `takes`. Nhưng phép tính còn ở dạng ba dòng kết quả, chưa có lý do, nên sinh viên chép lại được mà không tự giải thích được. Các sửa nhỏ về chữ ở những trang khác hầu như chưa làm.

---

## 3. Những điều cần sửa trước hết

### Ưu tiên 1: Tách khối `takes` thành trang "Quay lại `takes`" và viết đủ lý do

Gỡ khối `takes` khỏi `lec12-s04-09`, để trang chứng minh chỉ nói về bất biến. Đặt khối này thành trang riêng ngay sau `lec12-s04-08b`, hoặc sau `lec12-s04-09`, tiêu đề **"Quay lại `takes`: 100 000 bản ghi, 1 khối"**. Nội dung là bốn dòng lý do, mỗi dòng một lượt bấm:

1. **Số thùng:** "Mỗi thùng một khối, tối đa 25 bản ghi: 100 000/25 = 4 000, nên cần ít nhất 4 000 thùng."
2. **Số mục:** "Mỗi thùng có ít nhất 1 mục (I2), và tổng số mục là 2^g, như 4+1+1+1+1 = 8 = 2³ ở `lec12-s04-08`. Vậy 2^g ≥ 4 000, g ≥ 12."
3. **Không tràn:** "Tra theo khóa chính của `takes`: mã băm 32 bit khác nhau, nên nhánh 'trùng mọi bit' của lưu đồ `lec12-s04-05` không xảy ra, c = 0."
4. **Chi phí:** "Bảng 2¹² = 4 096 mục × 8 byte ≈ 32 KB, nằm trong bộ nhớ. Tra 1 khối: 4,1 ms ≤ 10 ms. Băm tĩnh 480 thùng: 9 khối, 36,9 ms." Ghi rõ "ước lượng khi các thùng tách khá đều".

**Hình đề xuất:** hai thanh ngang cùng tỉ lệ, theo phong cách `lec12-s01-04b` và `lec12-s06-03b`.
- Thanh trên ghi "băm tĩnh, 480 thùng": 9 đoạn định vị xanh lam, mỗi đoạn kèm một mẩu truyền đỏ gạch, tổng 36,9 ms.
- Thanh dưới ghi "băm mở rộng, g ≥ 12": 1 đoạn, 4,1 ms.
- Vạch nét đứt ở 10 ms.
- Bên phải, một ô "bảng 4 096 mục: bộ nhớ" và một ô "thùng: đĩa", giống cách chia vùng ở `lec12-s04-08`.

**Câu chốt:** "Dữ liệu tăng 10 lần: băm tĩnh kéo dài chuỗi tràn, băm mở rộng thêm thùng và thêm mục."

Trang này cũng giải thích sẵn nhãn "băm, không tràn: 1 khối" ở `lec12-s06-03b`, và "bảng trong bộ nhớ, không tràn" ở `lec12-s06-02`.

### Ưu tiên 2: (I2) theo tiền tố và câu kết chứng minh (`lec12-s04-04b`, `lec12-s04-09`)

- **(I2) viết lại:** "Thùng j được trỏ bởi **đúng những mục bắt đầu bằng tiền tố p_j** (g_j bit): có 2^(g−g_j) mục như vậy, liền nhau." Cách viết này cũng khớp với chữ "trỏ tới" ở `lec12-s06-01`.
- **Câu kết `lec12-s04-09`:** viết thành ba bước.
  - v ở thùng j, nên h(v) bắt đầu bằng p_j (I3).
  - Vậy g bit đầu của h(v) cũng bắt đầu bằng p_j.
  - Theo (I2), mục đó trỏ tới j.
- **Giả thiết:** viết "Giả thiết: chỉ chèn, không xóa".
- **Hình nhỏ cho `lec12-s04-04b`:** ba khung của thùng Mozart, lần lượt với các mục `0`; `00, 01`; `000–011`.
  - Bit "0" viền xanh lục, các bit sau tô nhạt.
  - Dưới mỗi khung ghi "0 / 1 / 2 bit tự do: 1 / 2 / 4 mục".
  - Trang hiện chỉ có chữ, trong khi dãy 1 → 2 → 4 là chỗ dễ vẽ nhất mạch.

### Ưu tiên 3: Ca khóa vắng và khóa lặp ở `lec12-s04-01`

- Thêm một lần tìm nét đứt: **50000** (5+0+0+0+0 = 5, vào thùng 5). Đọc khối chính, đọc thùng tràn, không thấy. Nhãn: "không có: chỉ biết khi đọc hết chuỗi · 2 khối · 8,2 ms".
- Thêm một dòng nhỏ: "Khóa lặp: gặp khi băm theo khoa (Comp. Sci., `lec12-s04-08b`)". Dòng này cũng cho lý do chọn băm theo khoa ở `lec12-s04-03`.

### Ưu tiên 4: Nối `lec12-s04-02` → `lec12-s04-03` → `lec12-s04-04`

- **`lec12-s04-03`:**
  - Câu đầu trang: "Băm tĩnh thêm thùng thì băm lại cả tệp; băm mở rộng chỉ tách thùng đầy và sửa bảng trong bộ nhớ."
  - Đổi tiêu đề thành "chèn Mozart".
  - Thêm chú thích "ô xanh: độ sâu cục bộ (trang sau)".
- **`lec12-s04-04`:**
  - Ghi chữ nhỏ "nhân đôi" trên mũi tên: g_j = g = 1 →(nhân đôi) g_j = 1 < g = 2.
  - Thêm câu chốt: "g đếm bit của bảng, g_j đếm bit của thùng; g_j < g thì nhiều mục trỏ chung một thùng."

### Ưu tiên 5: Lượt bấm

`mach.md` vẫn không có dấu ⟨bấm⟩ nào, nên mọi trang hiện hết trong một lần.
- **`lec12-s04-06`:** khung trước → khung nhân đôi → khung tách, thử lại → bảng ba dòng.
- **`lec12-s04-08b`:**
  1. Bốn lần chèn dễ.
  2. Khung "trước Kim".
  3. Trạng thái sau Kim.
  4. Ba đường tra.
- **`lec12-s04-09`:** khởi tạo → (3) nhân đôi → (4) tách → kết luận. Nếu giữ khối `takes` trên trang này thì nó phải là lượt bấm cuối và có tiêu đề riêng.

---

## 4. Góp ý thêm theo trang

- **`lec12-s04-05`:**
  - Dưới mỗi nhánh lưu đồ ghi tên ví dụ: còn chỗ (El Said); trùng hết (Brandt); nhân đôi rồi tách (Einstein, Gold); chỉ tách (Katz, Kim).
  - Đổi ô "độ sâu bằng nhau?" thành "g_j = g?".
  - Thêm bước 3 "thử lại" vào phần chữ.
  - Lưu đồ còn nhỏ; nên phóng to.
- **`lec12-s04-06`:**
  - Đổi tiêu đề cột thành "Đầy trước khi chèn?".
  - Thêm "thùng nhận Gold: 1 → 2 → 1", vì trang sau đòi sinh viên đọc ngay bảng 8 mục.
- **`lec12-s04-07`:** trước bốn đáp án, thêm bốn câu dẫn theo lưu đồ:
  1. Katz tra mục nào?
  2. Thùng còn chỗ không?
  3. Mã có trùng hết không?
  4. Mấy mục trỏ tới thùng?
- **`lec12-s04-08b`:**
  - Đổi "bỏ Crick" thành "tra Music: bỏ Crick (khác khoa)" và đặt sát đường tra Music.
  - Trên đường Comp. Sci., sau khối đầu, ghi "đã thấy Srinivasan, Katz; dừng chưa? Chưa: khoa lặp".
- **`lec12-s04-00`:** thêm hai đường nhỏ cùng tỉ lệ (B+-Tree ①–⑤, 20,5 ms; băm ①, 4,1 ms) và vạch 10 ms, để trang mở soi chiếu với trang đóng ở Ưu tiên 1.

---

## 5. Kết luận

Vòng này có ba thay đổi trúng đích:
- Mạch đã có lời đóng cho `takes`: g ≥ 12, c = 0, 4,1 ms.
- Hình `lec12-s04-01` khớp với câu về khóa vắng và khóa lặp.
- Hình hai độ sâu ở `lec12-s04-04` có nhãn trạng thái.

Đến nay sinh viên kể lại được trọn băm tĩnh và băm mở rộng, cả tra cứu lẫn chèn, chỉ từ mặt trang. Chỗ hổng còn lại tập trung ở khối `takes` (`lec12-s04-09`), có kết quả mà chưa có lý do:
- vì sao 2^g ≥ số thùng;
- vì sao c = 0;
- 36,9 là của phương pháp nào;
- bảng lớn bao nhiêu.

Khối này lại đặt trong trang chứng minh. Vì ý 1 và ý 3 của phần Kể lại còn chỗ "không rút ra được", "Ý đồ của mạch" và "Liên kết ví dụ–toán" chưa đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 9,0 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 9,0 |

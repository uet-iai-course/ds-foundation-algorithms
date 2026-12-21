# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chỉ mục băm", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 12 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06, lec12-s04-04b, lec12-s04-07, lec12-s04-08, lec12-s04-08b, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-21-gd2-vong2.md`.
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
# Nhận xét vòng sau chỉnh sửa: Mạch 4 "Chỉ mục băm" (Bài 12)

Tôi đã đọc đủ 12 ảnh trong `trang/`, đọc công thức trong `mach.md` và đối chiếu với `nhan-xet-truoc.md`. Để biết sinh viên đã học gì trước phần này, tôi dùng `cac-mach-khac.md`.

Tôi đã tính lại toàn bộ số liệu trên trang và không thấy lỗi:
- **Băm tĩnh:** tổng chữ số mod 8 của cả 12 mã đều đúng. Thứ tự 15151, 33456 rồi 58583, 98345 vào thùng 5 khớp với thứ tự mã tăng dần.
- **Băm mở rộng:** tôi chạy lại 12 lần chèn theo thứ tự Srinivasan, Wu, Mozart, Einstein, El Said, Gold, Katz, Califieri, Singh, Crick, Brandt, Kim. Vị trí bản ghi, độ sâu, số mục, bit tách và các tổng 4+1+1+1+1 = 8, 2+2+1+1+1+1 = 8 đều đúng.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở đầu bài, mỗi truy vấn chỉ được tối đa 10 ms, tức tối đa 2 khối rời. B+-Tree 4 mức trên `takes` phải đọc 5 khối (20,5 ms). Phần này hỏi: có tính thẳng ra khối chứa khóa được không, để chỉ đọc 1 khối? Bài đi theo ba bước:
1. Băm tĩnh đọc 1 khối khi thùng không tràn. Nhưng số thùng cố định, nên khi bảng tăng gấp 10 thì chuỗi tràn dài 9 khối (36,9 ms).
2. Băm mở rộng tách riêng thùng đầy và tra một bảng địa chỉ nằm trong bộ nhớ, nên vẫn đọc 1 khối.
3. Cuối cùng là chứng minh: sau mọi lần chèn, tra bảng vẫn tới đúng thùng.

**Hai chỗ hổng về ý đồ:**
- Vì sao không đơn giản là tăng số thùng rồi băm lại cả bảng? **Không rút ra được từ trang chiếu** (`lec12-s04-02` → `lec12-s04-03`).
- Băm mở rộng có thật sự đưa `takes` 100 000 bản ghi về 1 khối, 4,1 ms không? Bảng địa chỉ lớn cỡ nào, có vừa bộ nhớ không? Mạch không quay lại con số 36,9 ms. **Không rút ra được từ trang chiếu** (toàn mạch, chỗ thiếu nằm sau `lec12-s04-08b`).

### 1.2. Các phương pháp và thuật toán

#### A. Băm tĩnh: tra cứu và chèn (`lec12-s04-01`)

- **Ý tưởng.** Tính số thùng thẳng từ khóa, rồi đọc đúng khối đó.
- **Cách chạy.**
  1. Cộng các chữ số của mã, lấy dư khi chia cho 8, được số thùng.
  2. Đọc thùng đó (1 thùng = 1 khối, chứa 2 bản ghi).
  3. Thùng có nối thùng tràn thì đọc tiếp, vì "tra cứu lấy mọi bản ghi khớp".
  4. Khi chèn: thùng còn chỗ thì đặt vào. Thùng đầy thì nối thùng tràn (①: 58583). Thùng tràn còn chỗ thì đặt vào đó (②: 98345).
- **Vì sao giải được vấn đề.** Địa chỉ được tính trong bộ nhớ, nên 22222 chỉ tốn 1 khối, 4,1 ms < 10 ms.
- **Khác B+-Tree ở đâu.** Không phải đi qua các mức cây.
- **Chỗ còn vướng.** Nay trang đã có lý do cho việc đọc cả chuỗi: phép tra lấy mọi bản ghi khớp. Nhưng lý do này mâu thuẫn với điều em đã học:
  - Ở `lec12-s01-04b`, truy vấn tìm theo khóa chính.
  - Tìm nhị phân ở `lec12-s02-05b` thì "tìm trong khối rồi dừng".
  - ID là duy nhất, vậy vì sao gặp 15151 ngay ở khối chính mà băm vẫn đọc tiếp? Trang chỉ nêu quy ước, không giải thích vì sao bỏ tính duy nhất.

  Em kể lại được quy tắc nhưng chưa tin quy tắc đó (`lec12-s04-01`).

#### B. Băm tĩnh có dự phòng (`lec12-s04-02`)

- **Ý tưởng.** Cấp sẵn thêm 20% số thùng để bảng có chỗ tăng.
- **Cách chạy.**
  1. 10 000/25 = 400 thùng tối thiểu. Nhân 1,2 được 480 thùng.
  2. Ban đầu mỗi thùng nhận trung bình khoảng 21 bản ghi, chưa tới 25.
  3. Bảng tăng lên 100 000 bản ghi nhưng vẫn 480 thùng, nên một thùng tải trung bình nhận khoảng 208 bản ghi, tức 9 khối.
  4. Đọc cả chuỗi 9 khối mất 36,9 ms.
- **Vì sao chỉ giúp một thời gian.** Số thùng cố định, nên phần dữ liệu tăng thêm chỉ có chỗ trong chuỗi tràn.
- **Đã rõ hơn vòng trước.** Dòng "thùng tải trung bình, đọc cả chuỗi" cho biết 36,9 ms là chi phí của lần tra nào.

#### C. Băm mở rộng: tra cứu (`lec12-s04-03`, `lec12-s04-08`, `lec12-s04-08b`)

- **Ý tưởng.** Một bảng địa chỉ nằm trong bộ nhớ, tra bằng g bit đầu của mã băm. Nhiều mục có thể cùng trỏ một thùng.
- **Cách chạy.**
  1. Lấy g bit đầu của mã băm (cho sẵn), ví dụ Music `0011` với g = 3 lấy `001`.
  2. Theo con trỏ tới thùng và đọc 1 khối.
  3. Đối chiếu khoa thật của từng bản ghi: Crick cùng thùng nhưng khác khoa nên bị bỏ ("bỏ Crick").
  4. Thùng có thùng tràn thì đọc tiếp. Comp. Sci. đọc 2 khối, 8,2 ms.
- **Vì sao giải được vấn đề.** Bảng ở vùng "bộ nhớ", thùng ở vùng "đĩa" (`lec12-s04-08`). Mỗi lần tra chỉ tốn 1 khối khi thùng không tràn (4,1 ms ở `lec12-s04-08b`).
- **Khác băm tĩnh ở đâu.** Có thêm một tầng con trỏ. Nhờ tầng này, số thùng tăng được mà không phải băm lại.

#### D. Băm mở rộng: chèn (`lec12-s04-05` tới `lec12-s04-08b`)

- **Ý tưởng.** Khi thùng đầy, tách riêng thùng đó theo bit kế tiếp. Nếu chỉ một mục trỏ tới thùng thì phải nhân đôi bảng trước để có mục cho thùng mới.
- **Cách chạy (theo lưu đồ).**
  1. Tra bảng tìm thùng của v.
  2. Thùng còn chỗ thì chèn (El Said, Califieri, Singh, Crick).
  3. Thùng đầy, và mọi bản ghi trong thùng cùng v trùng toàn bộ mã băm, thì nối thùng tràn (Brandt: ba bản ghi Comp. Sci. cùng mã 32 bit).
  4. Nếu không trùng hết, so g_j với g. Bằng nhau nghĩa là chỉ 1 mục trỏ tới thùng, nên nhân đôi bảng: mỗi mục cũ thành hai mục cùng trỏ thùng cũ (Einstein: 1 → 2 mục).
  5. Tách: thêm một thùng, chia mục và bản ghi theo bit thứ g_j + 1, độ sâu thùng tăng 1. Katz tách theo bit 3; Kim tách theo bit 2 dù bảng dùng 3 bit.
  6. Thử lại từ bước 1. Khung "sau tách, thử lại" ở `lec12-s04-06` cho thấy Einstein được tra lại và vào thùng 10.
- **Vì sao giải được vấn đề.** Chỉ thùng quá đông bị tách. Chuỗi tràn chỉ xuất hiện khi không bit nào phân biệt được các bản ghi.
- **Khác băm tĩnh ở đâu.** Số thùng tăng theo dữ liệu và tăng đúng chỗ cần.
- **Chỗ hổng.**
  - Lúc đọc định nghĩa hai độ sâu, em mới chỉ thấy g_j = g (0 = 0 rồi 1 = 1). Vì sao cần hai con số và g_j < g trông ra sao thì **không rút ra được từ trang chiếu** tại `lec12-s04-04`. Tới `lec12-s04-06` em mới thấy thùng Mozart độ sâu 1 trong bảng g = 2.
  - Trạng thái ngay trước khi chèn Kim (thùng [Mozart, Crick] độ sâu 1, 4 mục trỏ tới) không được vẽ; em phải suy ngược từ "4 mục chia đôi" và tổng 2 + 2.
  - Sau khi tách theo bit 2, cả Mozart lẫn Crick đều ở lại thùng 00x và thùng mới rỗng. Đây là một lần tách lệch, nhưng trang không nói ra (`lec12-s04-08b`).

#### E. Ý tưởng chứng minh bất biến (`lec12-s04-09`)

- **Ý tưởng.** Ba điều kiện (I1)–(I3) đúng lúc khởi tạo, và mọi thao tác (chèn, nối tràn, nhân đôi, tách) đều giữ chúng.
- **Cách chạy.**
  1. Khởi tạo: 1 thùng, 2⁰ = 1 mục.
  2. Chèn và nối tràn không đổi mục; bản ghi mới đúng tiền tố.
  3. Nhân đôi: số mục của mỗi thùng gấp đôi, g_j giữ nguyên.
  4. Tách: chỉ xảy ra khi g_j < g, nên g_j + 1 vẫn ≤ g. Số mục chia đôi, bản ghi chia theo cùng bit (hình Einstein "theo bit 2", "cùng bit").
- **Chỗ hổng.**
  - Vì sao các mục của một thùng vẫn **liên tiếp** sau khi nhân đôi hay tách: **không rút ra được từ trang chiếu** (`lec12-s04-09`).
  - Câu kết "theo (I3), (I2), tra h(v) tới thùng chứa v" bỏ qua bước giữa. Em phải tự nối: v mang tiền tố của thùng; mục tra bằng g bit đầu của h(v) cũng bắt đầu bằng tiền tố đó, nên trỏ đúng thùng.

### 1.3. Các công thức chính

| Trang | Công thức | Kể bằng lời |
|---|---|---|
| `lec12-s04-01` | h(98345) = 29 mod 8 = 5 | Cộng chữ số thành một con số, chia 8 lấy dư được số thùng. |
| `lec12-s04-01` | 1·(4 + 0,1) = 4,1 ms | Đọc 1 khối rời: 1 lần định vị cộng 1 lần truyền (mạch 2). |
| `lec12-s04-01` | (1 + c)(4 + 0,1) = 8,2 ms | 1 khối chính cộng c khối tràn, mỗi khối là một lần đọc rời. Áp cho 15151 thì đúng theo quy tắc "lấy mọi bản ghi khớp", nhưng mâu thuẫn với khóa chính (xem 1.2.A). |
| `lec12-s04-02` | n_B = (n_r/f_r)(1 + d) = 480 | Số khối tối thiểu nhân thêm 20% dự phòng. |
| `lec12-s04-02` | 10 000/480 ≈ 20,8 < 25 | Tải trung bình mỗi thùng nhỏ hơn sức chứa, nên ban đầu đa số thùng chưa tràn. |
| `lec12-s04-02` | ⌈208,3/25⌉ = 9 = 1 + 8 | Thùng tải trung bình cần 9 khối: 1 khối chính và 8 khối tràn. |
| `lec12-s04-02` | 9(4 + 0,1) = 36,9 ms > 10 ms | Đọc cả chuỗi 9 khối rời của thùng tải trung bình; vượt ngưỡng. |
| `lec12-s04-05` | g ← g + 1; g_j ← g_j + 1 | Nhân đôi: bảng nhìn thêm 1 bit. Tách: thùng nhìn thêm 1 bit. |
| `lec12-s04-06` | 1 → 2 → 1 | Số mục trỏ tới thùng nhận Einstein: trước, sau nhân đôi, sau tách. Đây là số con trỏ, không phải số bản ghi. |
| `lec12-s04-04b` | g_j ≤ g; 2^(g−g_j) mục liên tiếp chung g_j bit đầu; bản ghi mang tiền tố | Thùng không nhìn nhiều bit hơn bảng. Có g − g_j bit sau tiền tố được tự do, nên 2^(g−g_j) mục trỏ tới thùng. Bản ghi của thùng đúng tiền tố đó. |
| `lec12-s04-04b` | Mozart: 2^(1−1) = 1 → 2^(2−1) = 2 → 2^(3−1) = 4 | g tăng, g_j của Mozart giữ 1, nên số mục trỏ tới Mozart gấp đôi mỗi lần. |
| `lec12-s04-04b` | g_j = g ⇒ 1; g_j < g ⇒ ≥ 2 | Một mục thì phải nhân đôi rồi mới tách được; từ hai mục trở lên thì chia luôn các mục sẵn có. |
| `lec12-s04-08` | 2^(3−2) = 2 → 2^(3−3) = 1; 4+1+1+1+1 = 8 = 2³ | Thùng Srinivasan có 2 mục, tách xong mỗi thùng con 1 mục. Mục của 5 thùng cộng lại đủ 8 dòng bảng. |
| `lec12-s04-08b` | 2+2+1+1+1+1 = 8 = 2³ | 4 mục của thùng Mozart chia đôi cho [Mozart, Crick] và [Kim]. Thùng tràn không có mục riêng. |
| `lec12-s04-09` | g_j < g ⇒ g_j + 1 ≤ g; (3) 2^((g+1)−g_j) = 2·2^(g−g_j); (4) 2^(g−(g_j+1)) = ½·2^(g−g_j) | Tách không làm g_j vượt g (giữ I1). Nhân đôi gấp đôi số mục, tách chia đôi số mục (giữ số mục trong I2). |

Ý 3 gần như kể lại được đủ. Phần còn thiếu nằm ở dòng 15151 (`lec12-s04-01`) và chữ "liên tiếp" trong (I2) (`lec12-s04-04b`, `lec12-s04-09`).

**Tóm tắt các chỗ hổng:**
- `lec12-s04-02`/`03`: vì sao không băm lại toàn bộ.
- Toàn mạch: thiếu lời đóng lại với `takes` 100 000.
- `lec12-s04-01`: 15151 và khóa chính.
- `lec12-s04-04`: vì sao cần hai độ sâu.
- `lec12-s04-08b`: trạng thái trước Kim, lần tách lệch.
- `lec12-s04-09`: tính liên tiếp và bước suy ra tính đúng.

---

## 2. Đối chiếu với các đề xuất lần trước

### 2.1. Đã thực hiện

| Đề xuất | Trang | Đánh giá |
|---|---|---|
| Ghi phạm vi của 36,9 ms | `lec12-s04-02` | **Tốt.** "Thùng tải trung bình, đọc cả chuỗi" trả lời đúng câu hỏi lần trước. Chưa có hình chuỗi 9 khối và chưa nói 36,9 ms trùng với tìm nhị phân ở mạch 2. |
| Cho "đọc cả chuỗi" một lý do | `lec12-s04-01` | **Một phần.** Có câu "Tra cứu lấy mọi bản ghi khớp". Quy tắc đã rõ, nhưng xung đột với khóa chính chưa được gỡ (xem Ưu tiên 1). |
| Đếm bit tự do để giải thích số mũ | `lec12-s04-04b` | **Khá.** Dòng "Trực quan. g − g_j bit sau tiền tố tự do" và dãy Mozart 1 → 2 → 4 đã ở ngay trang bất biến. Vẫn chưa có hình; nhãn "2 bit tự do" chỉ có ở `lec12-s04-08`. |
| Thống nhất màu g tím, g_j xanh lục | `lec12-s04-06` | **Tốt.** Cả ba khung đã đúng màu, khớp các trang khác. |
| Ghi chi phí ms cạnh đường tra | `lec12-s04-08b` | **Tốt.** "1 khối, 4,1 ms / 1 khối, 4,1 ms / 2 khối, 8,2 ms" nằm ngay trên ba đường tra. |
| Nói rõ danh sách bên trái là thứ tự chèn | `lec12-s04-08b` | **Tốt.** Có tiêu đề "Thứ tự chèn sau Katz". |
| "băm chưa trùng hết" thành "giá trị băm chưa trùng hết" | `lec12-s04-05` | Đã làm. |
| Giải thích mũi tên "thử lại" | `lec12-s04-06`, `lec12-s04-09` | **Đạt qua ví dụ.** Khung "sau tách, thử lại" và mũi tên nét đứt "thử lại" của Einstein cho thấy v được tra lại sau khi tách. Chưa có ca phải tách hai lần, nhưng đây không còn là chỗ hổng chính. |

### 2.2. Chưa thực hiện

| Đề xuất | Trang | Tình trạng |
|---|---|---|
| Hình hai độ sâu ở trang định nghĩa | `lec12-s04-04` | **Chưa làm, vòng thứ ba.** Trang vẫn chỉ có hai dòng chữ; khoảng 2/3 diện tích để trống. |
| Khung "trước Kim" | `lec12-s04-08b` | Chưa làm. |
| Lý do cho tính liên tiếp; bước suy ra tính đúng | `lec12-s04-09` | Chưa làm. |
| Phóng lưu đồ, ghi tên ví dụ dưới mỗi nhánh | `lec12-s04-05` | Chưa làm. Lưu đồ vẫn chiếm khoảng nửa chiều ngang, chữ nhỏ. |
| Câu dẫn đường trước 4 đáp án Katz | `lec12-s04-07` | Chưa làm. |
| "…nếu mã còn phân biệt được"; "mã 32 bit, hiện 4 bit đầu"; tiêu đề "ba lần chèn đầu" | `lec12-s04-03` | Chưa làm. Chữ "32 bit" vẫn xuất hiện đột ngột ở `lec12-s04-08b`. |
| Đổi cột "Đầy" thành "Đầy trước khi chèn?" | `lec12-s04-06` | Chưa làm. |

**Nhận định chung.** Vòng này làm tốt các sửa nhỏ về chữ và nhãn: phạm vi 36,9 ms, màu, ms, thứ tự chèn, trực quan cho số mũ. Các sửa cần vẽ hình mới, nhất là `lec12-s04-04` và trạng thái trước Kim, vẫn chưa làm. Lần đọc này tôi thấy thêm một chỗ hổng về ý đồ mà vòng trước bỏ sót: mạch không đóng lại vấn đề của `takes`.

---

## 3. Những điều cần sửa trước hết

### Ưu tiên 1: Gỡ mâu thuẫn "đọc cả chuỗi" với khóa chính bằng một lần tra không thấy (`lec12-s04-01`)

Câu "Tra cứu lấy mọi bản ghi khớp" làm quy tắc rõ ràng. Nhưng đi kèm 15151, một ID duy nhất nằm ngay khối chính, nó lại dạy ngược với `lec12-s02-05b`. Lý do thật sự buộc phải đọc cả chuỗi khi khóa là duy nhất là **tra một khóa không có**.

**Hình đề xuất.** Giữ tám thùng và chia thành ba lượt bấm:
1. **22222.** Mũi tên tới thùng 2, ghi "gặp, dừng · 1 khối · 4,1 ms".
2. **15151.** Mũi tên tới thùng 5. Khoanh 15151 ở khối chính, đường xuống thùng tràn vẽ mờ. Ghi "ID duy nhất: gặp là dừng · 1 khối · 4,1 ms".
3. **98345 và 50000.** 50000 không có trong bảng, vẽ nét đứt; 5+0+0+0+0 = 5, cùng vào thùng 5.
   - 98345: khối chính không có, xuống thùng tràn thì gặp. 2 khối, 8,2 ms.
   - 50000: đọc khối chính rồi thùng tràn, không thấy. Nhãn: "chỉ biết *không có* khi đã **đọc cả chuỗi**". 2 khối, 8,2 ms.

**Đổi chữ và công thức.**
- Đổi dòng chữ thành: "Khóa duy nhất: gặp là dừng; không có, hoặc khóa không duy nhất: đọc cả chuỗi."
- Đổi công thức cuối thành "98345, 50000: (1 + c)(4 + 0,1) = 8,2 ms".

**Lợi ích.**
- 36,9 ms ở `lec12-s04-02` thành chi phí của lần tra không thấy, hoặc xấu nhất, trên thùng tải trung bình.
- Đường tra Comp. Sci. ở `lec12-s04-08b` trở thành ca "khóa không duy nhất" tự nhiên. Sinh viên thấy cặp đối xứng: ID thì dừng sớm, khoa thì phải đọc hết.
- Ca này nối với `lec12-s03-01b`, nơi sinh viên đã thấy kết quả sai "không có" vì sót khối tràn.

### Ưu tiên 2: Trang hai độ sâu phải có hình, hoặc chuyển xuống sau Einstein (`lec12-s04-04`)

Đây là chỗ hổng ba vòng liền.

**Hình đề xuất.** Dùng trạng thái "sau tách" của Einstein (khung 3 ở `lec12-s04-06`):
- **Bảng.** Bên trái là bốn mục 00, 01, 10, 11, khung tím "g = 2". Trên cột mục ghi "2 bit để chọn 1 trong 4 dòng".
- **Thùng Mozart.** Hai mục 00, 01 trỏ chung thùng [Mozart 0011], ô xanh lục "1". Ngoặc xanh lục ôm riêng bit đầu "0" của cả hai mục, nhãn "1 bit đủ nhận ra thùng này". Bit thứ hai tô nhạt, nhãn "bit tự do".
- **Hai thùng còn lại.** [Wu, Einstein] (mục 10) và [Srinivasan] (mục 11), mỗi thùng ô xanh lục "2".
- **Câu chốt:** "4 dòng địa chỉ, 3 thùng: g đếm bit của bảng, g_j đếm bit của thùng; g_j < g thì nhiều dòng trỏ chung một thùng."

Cách nhẹ hơn: chuyển `lec12-s04-04` xuống ngay sau `lec12-s04-06` và thêm một dòng "ví dụ: Mozart g_j = 1, bảng g = 2". Như vậy định nghĩa gọi tên đúng điều sinh viên vừa thấy, và câu hỏi "độ sâu bằng nhau?" ở lưu đồ không còn treo lơ lửng.

### Ưu tiên 3: Nối hai đầu của ý đồ (`lec12-s04-02`/`lec12-s04-03` và sau `lec12-s04-08b`)

**(a) Câu bắc cầu ở cuối `lec12-s04-02` hoặc đầu `lec12-s04-03`:** "Sao không tăng lên 4 800 thùng rồi băm lại?"

Gợi ý một thanh thời gian ước lượng theo đúng mô hình mạch 2: băm lại phải đọc mọi khối, khoảng 480 · 9 = 4 320 khối rời, tức 4 320 · 4,1 ≈ 17,7 s. Trong lúc đó bảng ngừng phục vụ, khoảng 1 770 truy vấn phải chờ. So với một lần tách thùng: ghi 2 khối và sửa bảng trong bộ nhớ.

Chốt: **"Băm mở rộng tăng số thùng từng thùng một, không băm lại cả bảng."**

**(b) Lời đóng mạch sau `lec12-s04-08b`, hoặc thêm một dòng ở `lec12-s04-09`:** "`takes` 100 000 bản ghi, 25 bản ghi một khối: cần ít nhất 4 000 thùng, nên 2^g ≥ 4 000, g ≥ 12. Bảng có ít nhất 4 096 con trỏ, khoảng 32 KB với con trỏ 8 byte, vừa bộ nhớ. Tra 1 khối, 4,1 ms < 10 ms, thay cho 36,9 ms của băm tĩnh."

Thêm hai thanh cùng tỉ lệ (36,9 ms và 4,1 ms) với vạch 10 ms để khớp phong cách `lec12-s01-04b`. Dòng này cũng giải thích sẵn nhãn "băm: bảng trong bộ nhớ" ở `lec12-s06-03`.

### Ưu tiên 4: Viết lại (I2) để "liên tiếp" không phải điều cần chứng minh riêng (`lec12-s04-04b`, `lec12-s04-09`)

**Diễn đạt đề xuất cho (I2):** "Mục trỏ tới thùng j là **đúng những mục bắt đầu bằng tiền tố p_j** (g_j bit). Có 2^(g−g_j) mục như vậy, nằm liền nhau trong thứ tự nhị phân."

Khi đó tính liên tiếp và số mục đều là hệ quả, và phần chứng minh ở `lec12-s04-09` gọn lại thành ba dòng:
- **(3) nhân đôi:** "mục p thành p0, p1; mục cũ có tiền tố p_j thì mục mới cũng có."
- **(4) tách:** "các mục có tiền tố p_j chia thành p_j0 (nửa đầu) và p_j1 (nửa sau); bản ghi chia theo cùng bit, nên (I3) vẫn đúng."
- **Kết luận:** "v nằm ở thùng j ⇒ h(v) bắt đầu bằng p_j (I3) ⇒ mục tra bằng g bit đầu của h(v) cũng bắt đầu bằng p_j ⇒ trỏ tới j (I2)."

**Hình đề xuất cho `lec12-s04-04b`.** Ba khung nhỏ, thùng Mozart cố định một vị trí:
- Sau Mozart: mục `0`.
- Sau Einstein: `00`, `01`.
- Sau Gold: `000` tới `011`.

Ở mỗi khung, bit "0" viền xanh lục là phần cố định, các bit còn lại vẽ thành `*` tím là phần tự do. Dưới mỗi khung ghi lần lượt "0 bit tự do: 1 mục", "1 bit tự do: 2 mục", "2 bit tự do: 4 mục". Đặt dãy Mozart 1 → 2 → 4 ngay dưới ba khung.

### Ưu tiên 5: Cho thấy diễn biến Kim, kể cả lần tách lệch (`lec12-s04-08b`)

Thêm một khung nhỏ "trước Kim" ở lượt bấm đầu:
- Bốn mục 000–011 trỏ thùng đầy [Mozart 0011, Crick 0010], ô độ sâu "1".
- Kim 0100 nét đứt chờ ngoài bảng, mũi tên tra vào 010.
- Khoanh bit 2 của ba mã: 0**0**11, 0**0**10, 0**1**00.
- Nhãn: "tách theo bit 2: Mozart, Crick cùng sang 00x, thùng 01x rỗng; thử lại: Kim vào 01x."

Câu hỏi phụ: "Nếu Kim có mã 0001 thì sao?" Trả lời: tách theo bit 2 không tách được ai; thử lại, thùng 00x độ sâu 2 < 3, tách tiếp theo bit 3. Câu hỏi này cho thấy mũi tên "thử lại" có thể quay vòng nhiều lần.

---

## 4. Góp ý thêm theo trang

- **`lec12-s04-00`.** Có thể thêm hai đường nhỏ có đánh số: B+-Tree ①–⑤ (20,5 ms) và băm ① (4,1 ms), kèm vạch 10 ms.
- **`lec12-s04-02`.** Ghi chú "36,9 ms = đúng 9 lần đọc của tìm nhị phân ở mạch 2". Câu kết: "băm tĩnh quá tải chậm ngang cách ta muốn thay thế".
- **`lec12-s04-03`.**
  - Ghi "mã băm 32 bit, hiện 4 bit đầu".
  - Sửa câu "Thùng đầy thì dùng thêm một bit để chia đôi" thành "…nếu các mã còn khác nhau ở bit đó".
  - Tiêu đề nói "ba lần chèn đầu" mà hình chỉ có trước và sau Mozart. Thêm một khung nhỏ "Srinivasan, Wu vào thùng rỗng, g = 0", hoặc đổi tiêu đề.
- **`lec12-s04-05`.** Phóng lưu đồ lên khoảng 2/3 chiều ngang. Ghi tên ví dụ dưới mỗi nhánh:
  - Còn chỗ: El Said.
  - Trùng hết: Brandt.
  - Nhân đôi rồi tách: Einstein, Gold.
  - Chỉ tách: Katz, Kim.

  Câu chốt: **"Nhân đôi tạo thêm địa chỉ; tách tạo thêm nơi chứa."**
- **`lec12-s04-06`.** Đổi tiêu đề cột "Đầy" thành "Đầy trước khi chèn?". Nếu còn chỗ, thêm ba khung nhỏ cho Gold (4 mục, 3 thùng → 8 mục, 3 thùng → 8 mục, 4 thùng), vì trang `lec12-s04-07` đòi sinh viên đọc ngay bảng 8 dòng.
- **`lec12-s04-07`.** Trước bốn đáp án, thêm bốn câu dẫn theo thứ tự lưu đồ:
  1. Katz tra mục nào?
  2. Thùng còn chỗ không?
  3. Mã có trùng hết không?
  4. Mấy mục trỏ tới thùng?
- **`lec12-s04-08`.** Cho đường tra Music hiện ở lượt bấm sau phép tách, để mắt sinh viên không rời khỏi lần chèn Katz.
- **`lec12-s04-08b`.** Thêm dấu hỏi trên đường Comp. Sci. sau khối đầu: "đã thấy Srinivasan, Katz; dừng được chưa?". Câu này nối với Ưu tiên 1.

---

## 5. Kết luận

Vòng này có năm sửa đúng hướng:
- Ghi rõ phạm vi của 36,9 ms (`lec12-s04-02`).
- Giải thích số mũ g − g_j bằng bit tự do (`lec12-s04-04b`).
- Thống nhất màu (`lec12-s04-06`).
- Thêm chi phí ms trên ba đường tra (`lec12-s04-08b`).
- Ghi rõ thứ tự chèn (`lec12-s04-08b`).

Dữ liệu 12 giảng viên vẫn là điểm mạnh nhất: đủ để chạy qua mọi nhánh của thuật toán, và mọi con số đều đúng.

Còn lại ba loại chỗ hổng:
1. **Ý đồ chưa khép.** Chưa nói vì sao không băm lại toàn bộ, và chưa quay lại con số của `takes`.
2. **Thiếu hình ở hai chỗ then chốt.** Trang định nghĩa hai độ sâu (`lec12-s04-04`) và diễn biến Kim (`lec12-s04-08b`).
3. **Lý do "đọc cả chuỗi" vẫn vướng khóa chính** (`lec12-s04-01`), còn chứng minh bỏ qua tính liên tiếp (`lec12-s04-09`).

Vì phần Kể lại vẫn còn những chỗ "không rút ra được từ trang chiếu", ba tiêu chí có điều kiện chưa thể đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 9,0 |
